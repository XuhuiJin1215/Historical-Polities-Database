"""S332 — S3-G15-B10a: modern Kenya, Uganda and Tanzania. Kenya (the realm, P01193), the Republic of Kenya (P01200), Uganda (the realm,
P01183), the Republic of Uganda (P01197), Tanganyika (the realm, P01179), the Republic of Tanganyika (P01184) and the United Republic of
Tanzania (P01202) re-phased by government type and their ruler lists checked; the Kingdom of Rwenzururu tested (S322 C075) and added;
the Imperial British East Africa Company's territory, the East Africa Protectorate and Kenya Colony as administrations (W10; S322 C064).
B10 was split at the start of this session (Xuhui, 2026-11-30: "Split B10a / B10b"): about 63 phases for the twelve polities of the plan
against the ~45-phase limit (W1); B10b takes Rwanda, Burundi, South Sudan and the Shilluk Kingdom with the Gbudwe and southern Sudanese
tests (the region's one re-plan). Standards v1.62 (R2; R4; S217 R3 a; S309 D1: prime ministers by the dismissal test pending the Stage 3
close; the v1.57 I3 note on proclaimed governments).
Every ruler row checked against the English Wikipedia (the rendered lists named in the sources below) and an independent list:
WorldStatesmen "Kenya", "Uganda" and "Tanzania", read 2026-11-30; office changes after June 2026 checked by web search.
PROPOSED 2026-11-30 (S332). Report notes/sessions/2026-11-30-S332-G15-B10a.md. Templates: changes/S331_G15_B9.py, changes/S321_G14_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Kenya's grand coalition (2008–2013): 'a' gov.rep.semi_presidential, premier-presidential (the National Accord and Reconciliation Act,
     s. 4: the prime minister's office "shall become vacant only if" he resigned, lost a vote of no confidence or the coalition dissolved),
     Raila Odinga entered as head of government | 'b' gov.rep.presidential kept (president only; −1 row).
  D2 Kenya 1969–1982: 'a' gov.rep.presidential to the amendment of June 1982 (KANU the sole party in fact from the KPU's ban of October 1969,
     the only legal party by law from June 1982 to December 1991) | 'b' gov.party from October 1969 (+1 phase, 1969).
  D3 Uganda 1969–1971: 'a' gov.party from the ban of the opposition parties (20 December 1969) | 'b' gov.rep.presidential to the coup (−1 phase).
  D4 Uganda under the NRM: 'a' gov.provisional 1986–1995 (Legal Notice No. 1 of 1986, party activity suspended on 10 March 1986), the
     "movement" system of the constitution of 1995 as gov.rep.presidential (candidates stood on "individual merit", Besigye against Museveni
     in 2001), multiparty from the referendum of 28 July 2005 | 'b' gov.party 1986–2005 (the Movement as the only organisation allowed to
     act politically): the phases of 1986 and 1995 joined (−1 phase), the provisional prime ministers (Kisekka, Adyebo, Musoke) kept.
  D5 Tanzania's one-party state (1965–1992): 'a' gov.party with the TANU and CCM party leaders (Nyerere to 1990, beside President Mwinyi
     1985–1990; Mwinyi 1990–1992) and the prime ministers of 1972–1992 as heads of government (as Djibouti, S331, and Madagascar, S330),
     though the prime minister was subordinate to the president | 'b' the prime ministers not entered (the president "the actual head of
     government"): −7 rows.
  D6 The Kingdom of Rwenzururu (S322 C075): 'a' added, 30 June 1962 – 15 August 1982, tier A, three phases, its omusinga and the two
     regents (the v1.57 I3 note: its government held the Rwenzori highlands above the plains, where Ugandan officials did not operate
     in ordinary times, from its seats at Buhikira–Bulemba and Kahindangoma) | 'b' recorded `i3` (guerrilla zones in the mountains, the
     Ugandan army's campaigns of 1963–1964).
Run from the repo root:  python changes/S332_G15_B10a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S332')
DATE = '2026-11-30'
W = 'enwiki'
KR, KEN, UR, UGA, TR, TGR, TZA = 'P01193', 'P01200', 'P01183', 'P01197', 'P01179', 'P01184', 'P01202'
UK, ZAN, BUG = 'P00859', 'P01014', 'P00627'
TAG = ('S3-G15-B10a (S332): ', 'S3-G15-B10a（S332）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    KEW=('enwiki_kenya_g15b10a', 'English Wikipedia, "Kenya", "Kenya (1963–1964)", "List of heads of state of Kenya" and "Prime Minister of Kenya" '
         '(rendered tables), "Politics of Kenya", "Kenya African National Union", "1982 Kenyan coup attempt", "2007–2008 Kenyan crisis", "National '
         'Accord and Reconciliation Act 2008", "Constitution of Kenya", "Demographics of Kenya" (UN table), "Flag of Kenya", "Kenya Colony", "East '
         'Africa Protectorate", "Imperial British East Africa Company" (built-in browser, through the API, S332)', 'https://en.wikipedia.org/wiki/Kenya',
         'Independence 12 December 1963 as a Commonwealth realm (Elizabeth II; Governor-General Malcolm MacDonald; Prime Minister Jomo Kenyatta from 1 '
         'June 1963); republic 12 December 1964; presidents Kenyatta 12 December 1964 – 22 August 1978 (died), Moi 22 August 1978 – 30 December 2002, '
         'Kibaki 30 December 2002 – 9 April 2013, Uhuru Kenyatta 9 April 2013 – 13 September 2022, Ruto from 13 September 2022; "No new opposition '
         'parties were formed after 1969, and KANU became the sole political party"; "In June 1982, the National Assembly amended the constitution, making '
         'Kenya officially a one-party state"; "in December 1991, parliament repealed the one-party section of the constitution"; Prime Minister Raila '
         'Odinga 17 April 2008 – 9 April 2013 under the National Accord ("The Prime Minister can be dismissed from office by majority vote of the '
         'Parliament"); the constitution of 2010 abolished the office from 2013 ("a purely presidential system"); area 580,367 km²; census of 2019 '
         '47,564,296; flag adopted 12 December 1963.'),
    WSK=('worldstatesmen_kenya_g15b10a', 'WorldStatesmen, "Kenya" (Kenya.htm), read 2026-11-30 (S332)', 'https://www.worldstatesmen.org/Kenya.htm',
         '15 Oct 1888 IBEAC; 1 Jul 1895 East Africa Protectorate; 23 Jul 1920 Colony of Kenya and the East Africa Protectorate, 29 Nov 1920 Colony and '
         'Protectorate of Kenya; 20 Oct 1952 – 10 Nov 1959 emergency; 1 Jun 1963 self-rule; 12 Dec 1963 independence; 12 Dec 1964 Republic of Kenya; '
         'Queen 12 Dec 1963 – 11 Dec 1964 ("Queen of Kenya" from 21 Apr 1964); Governor-General Malcolm MacDonald 12 Dec 1963 – 11 Dec 1964; presidents '
         'Kenyatta 12 Dec 1964 – 22 Aug 1978, Moi 22 Aug 1978 (acting to 14 Oct 1978) – 30 Dec 2002, Kibaki to 9 Apr 2013, Uhuru Kenyatta to 13 Sep 2022, '
         'Ruto from 13 Sep 2022; prime ministers Kenyatta 1 Jun 1963 – 12 Dec 1964, post abolished, Raila Odinga 17 Apr 2008 – 9 Apr 2013; Prime Cabinet '
         'Secretary Mudavadi from 27 Oct 2022; KANU "sole party from 1969, only legal party Jun 1982 – Dec 1991".'),
    KEX=('kenya_independent_g15b10a', 'Kenya independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, '
         '"Kenya (1963–present)"; the National Accord and Reconciliation Act, No. 4 of 2008 (Kenya Law, revised 2012; text at Mzalendo and the PA-X '
         'peace agreements database); news of 2026 (Kenyans.co.ke, Capital FM, Nation) (search extracts, 2026-11-30)',
         'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/kenya-1963-present/',
         'The KPU banned on 30 October 1969; the National Assembly "established a one-party political system" on 9 June 1982; the military rebellion of '
         '1 August 1982; on 20 December 1991 the constitution was amended to legalise opposition parties; the National Accord signed on 28 February '
         '2008, the coalition cabinet sworn in on 17 April 2008; the constitution approved by referendum on 4 August 2010 and signed on 27 August 2010 '
         '(UCA); Act No. 4 of 2008, s. 4(4): "The office of the Prime Minister and Deputy Prime Minister shall become vacant only if – (a) the holder of '
         'the office resigns ...; (b) the National Assembly passes a resolution which is supported by a majority vote ... that the Assembly has no '
         'confidence in the Prime Minister ...; or (c) the coalition is dissolved"; President Ruto gave the State of the Nation address on 18 November '
         '2026.'),
    UGW=('enwiki_uganda_g15b10a', 'English Wikipedia, "Uganda", "Uganda (1962–1963)", "List of heads of state of Uganda" and "Prime Minister of Uganda" '
         '(rendered tables), "Politics of Uganda", "Mengo Crisis", "Uganda People\'s Congress", "1971 Ugandan coup d\'état", "Uganda National Liberation '
         'Front", "Uganda–Tanzania War", "Ugandan Bush War", "1985 Ugandan coup d\'état", "National Resistance Movement", "2026 Ugandan general '
         'election", "Demographics of Uganda" (UN table), "Flag of Uganda", "Rwenzururu", "Rwenzururu movement", "Isaya Mukirania", "Charles Mumbere" '
         '(built-in browser, through the API, S332)', 'https://en.wikipedia.org/wiki/Uganda',
         'Independence 9 October 1962 (Elizabeth II; Governor-General Walter Coutts; Prime Minister Obote from 30 April 1962); "The position of '
         'governor-general ... was abolished in October 1963"; Mutesa II president 9 October 1963 – 1966; on 24 February 1966 Obote suspended him and in '
         'March abolished the offices of president and vice-president; Obote president 4 March / 15 April 1966 – 25 January 1971; "In 1967, a new '
         'constitution proclaimed Uganda a republic and abolished the traditional kingdoms"; Amin 25 January 1971 – 11 April 1979; Lule 13 April – 20 '
         'June 1979, Binaisa to 12 May 1980, Muwanga 12–22 May 1980, the Presidential Commission 22 May – 15 December 1980, Obote 17 December 1980 – 27 '
         'July 1985, Bazilio Olara-Okello 27–29 July 1985, Tito Okello 29 July 1985 – 26 January 1986, Museveni from 26 January 1986 (elected 1996–2026); '
         'prime ministers Obote to 15 April 1966, Allimadi 18 December 1980 – 27 July 1985, Muwanga 1–25 August 1985, Waligo to 26 January 1986, Kisekka '
         '30 January 1986 – 22 January 1991, Adyebo to 18 November 1994, Musoke to 5 April 1999, Nsibambi, Mbabazi, Rugunda, Nabbanja from 21 June 2021; '
         '"Political parties were banned from 1986 to 2006"; "Until a referendum in 2005, Uganda held elections on a non-party basis"; "The 1969 '
         'elections were cancelled and Obote became dictatorial"; election of 15 January 2026, Museveni announced the winner with 71.65%; area 241,038 '
         'km²; census of 2024 45,905,417; flag adopted 9 October 1962. Rwenzururu: "Isaya Mukirania (Kibanzanga I), declared independence from the Tooro '
         'Kingdom on 30 June 1962"; the guerrilla war, the Tooro massacres of 1963–1964 and the army\'s intervention; "Because the Rwenzururu remained in the '
         'mountains, Amin\'s government was not troubled" (the Monitor, cited); after 1979 the movement levied taxes in the lowlands; the settlement of 1982 '
         '("autonomy granted 13 August 1982"); Charles Mumbere installed after his father\'s death; the kingdom recognised by Uganda in 2008–2009.'),
    WSU=('worldstatesmen_uganda_g15b10a', 'WorldStatesmen, "Uganda" (Uganda.html; with Rwenzururu), read 2026-11-30 (S332)', 'https://www.worldstatesmen.org/Uganda.html',
         '18 Jun 1894 Protectorate of Uganda; 1 Mar 1962 self-government; 9 Oct 1962 independence; 9 Oct 1963 Sovereign State of Uganda; 15 Apr 1966 '
         'Uganda; 8 Sep 1967 Republic of Uganda, kingdoms abolished; 11 Apr 1979 – 1 Jul 1981 occupied by Tanzania; Queen 9 Oct 1962 – 8 Oct 1963 '
         '("Queen of Uganda" from 2 Nov 1962); Governor-General Coutts 9 Oct 1962 – 8 Oct 1963; presidents Mutesa II 9 Oct 1963 – 24 Feb 1966, Obote 24 '
         'Feb 1966 (acting head of state to 15 Apr 1966, then Executive President) – 25 Jan 1971, Amin 26 Jan 1971 – 13 Apr 1979 (fled 11 Apr), Lule, '
         'Binaisa, Muwanga 12–22 May 1980 ("chairman of Military Commission of the National Liberation Front"), the Presidential Commission 22 May – 15 '
         'Dec 1980 (Musoke, Nyamuchoncho, Wacha-Olwol), Obote 15 Dec 1980 – 27 Jul 1985, Bazilio Olara Okello 27–29 Jul 1985, Tito Okello 29 Jul 1985 – '
         '26 Jan 1986, Museveni from 26 Jan 1986; prime ministers as enwiki; UPC "only legal party 1966–1971"; NRM "1986–2005 \'no party democratic\'". '
         'Rwenzururu (capitals Buhikira–Bulemba 1962–1969, Kahindangoma 1969–1982): 30 Jun 1962 independence declared from Tooro, Nov 1962 from Uganda, '
         '15 Aug 1982 reversal; kings (Omusinga) Isaya Mukirania Kibanzanga I 30 Jun 1962 – 2 Sep 1966, Charles Wesley Mumbere 2 Sep 1966 – 15 Aug 1982 '
         '(crowned 19 Oct 1966), regents 2 Sep 1966 – 1972 Yohana Mwambalha Muhindo (to 1969) and Christine Mukirania; prime ministers (Omulerembera) '
         'Samwiri Mukirania 1965–1971, Yolamu Mulima 1972–1979, Yeremiya Muhongya 1979–1982; the kingdom restored 19 Oct 2007, recognised 19 Oct 2009.'),
    UGX=('uganda_independent_g15b10a', 'Uganda independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, '
         '"Uganda (1962–present)"; Human Rights Watch (1999 report, background); Janda, Political Parties: A Cross-National Survey (1980), Uganda; '
         'Tom Stacey, Tribe: The Hidden History of the Mountains of the Moon (2003; the reviews in New Vision and The EastAfrican); Titeca and '
         'Syahuka-Muhindo (University of Antwerp IOB discussion paper 2016/01); Christchurch Press (13 August 1980, Papers Past); Daily Monitor '
         '("Tracing ethnic conflicts in the Rwenzori"); news of 2026: Reuters, AP, BBC, Bernama/Anadolu, Daily Monitor, People Daily (12 May – 29 '
         'June 2026) (search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/uganda-1962-present',
         'Obote deposed President Mutesa on 2 March 1966; the constitution of 8 September 1967; "President Obote declared a state-of-emergency and '
         'banned opposition political parties on December 20, 1969"; the coup of 25 January 1971; the Military Commission of the UNLF deposed Binaisa '
         'on 10–11 May 1980 and "a six-member military commission headed by Paulo Muwanga took control of the government" (12 May 1980); Obote '
         'inaugurated 15 December 1980; the military council of 29 July 1985 suspended the constitution; the NRA took the government on 26 January 1986, '
         'Museveni sworn in on 29 January; "The government suspended political party activity on March 10, 1986"; the constitution adopted on 22 '
         'September 1995, in force on 8 October 1995; referendums of 29 June 2000 (movement) and 28 July 2005 (multiparty, 92.5%) (UCA); the UPC "was '
         'declared the only party in Uganda in Dec[ember 1969]" (Janda); Museveni sworn in for a seventh term on 12 May 2026, Prime Minister Nabbanja '
         'retained (26 May 2026); the Rwenzururu kingdom "founded in 1963 ... disbanded in 1982" (Titeca and Syahuka-Muhindo); in 1980 a visitor waited '
         'two days for the kingdom\'s permission to enter the mountains (Press).'),
    TZW=('enwiki_tanzania_g15b10a', 'English Wikipedia, "Tanzania", "Tanganyika (1961–1964)", "List of heads of state of Tanzania" (rendered tables), '
         '"Prime Minister of Tanzania", "Politics of Tanzania", "Julius Nyerere", "Ali Hassan Mwinyi", "Tanganyika African National Union", "Chama Cha '
         'Mapinduzi", "Zanzibar Revolution", "History of Tanzania", "Arusha Declaration", "2025 Tanzanian general election", "Samia Suluhu Hassan", '
         '"Demographics of Tanzania" (UN table), "Flag of Tanzania" (built-in browser, through the API, S332)', 'https://en.wikipedia.org/wiki/Tanzania',
         'Independence 9 December 1961 (Elizabeth II; Governor-General Turnbull; prime ministers Nyerere and Kawawa); republic 9 December 1962, '
         'Nyerere president; union with Zanzibar 26 April 1964, renamed the United Republic of Tanzania on 29 October 1964; "An interim constitution for '
         'the \'United Republic of Tanganyika and Zanzibar\' presented Nyerere as the country\'s president"; "In the September 1965 general election ... '
         'the one-party state meant that only TANU candidates could stand"; Nyerere "chair of [TANU] and of its successor, Chama Cha Mapinduzi, from '
         '1954 to 1990"; Mwinyi president 5 November 1985 – 23 November 1995 and CCM chairman "from 1990 to 1996"; the CCM formed on 5 February 1977, '
         '"From its formation in 1977 until 1992, it was the only legally permitted party", multiparty amendments of 1 July 1992; presidents Mkapa '
         '23 November 1995 – 21 December 2005, Kikwete to 5 November 2015, Magufuli to 17 March 2021 (died), Samia Suluhu Hassan from 19 March 2021, '
         're-elected 29 October 2025 after Chadema and ACT were barred, with hundreds killed in the protests; the prime minister "is subordinated to the '
         'president of Tanzania, who is the actual head of government"; area 947,303 km²; census of 2022 61,741,120; the flag "Adopted in 1964 to '
         'replace the individual flags of Tanganyika and Zanzibar".'),
    WST=('worldstatesmen_tanzania_g15b10a', 'WorldStatesmen, "Tanzania" (Tanzania.html; with Zanzibar), read 2026-11-30 (S332)',
         'https://www.worldstatesmen.org/Tanzania.html',
         '22 Jul 1920 Tanganyika Territory; 11 Dec 1946 trust territory; 9 Dec 1961 independence; Queen 9 Dec 1961 – 9 Dec 1962 ("Queen of Tanganyika" '
         'from 12 Jan 1962); Governor-General Turnbull 9 Dec 1961 – 9 Dec 1962; presidents Nyerere 9 Dec 1962 – 5 Nov 1985 (TANU; 1977 CCM), Mwinyi to '
         '23 Nov 1995, Mkapa to 21 Dec 2005, Kikwete to 5 Nov 2015, Magufuli to 17 Mar 2021, Samia Suluhu Hassan from 17 Mar 2021; prime ministers '
         'Nyerere 1 May 1961 – 22 Jan 1962, Kawawa 22 Jan – 9 Dec 1962, post abolished 9 Dec 1962 – 17 Feb 1972, Kawawa 17 Feb 1972 – 13 Feb 1977, Sokoine '
         '13 Feb 1977 – 7 Nov 1980, Msuya 7 Nov 1980 – 24 Feb 1983, Sokoine 24 Feb 1983 – 12 Apr 1984, Salim 24 Apr 1984 – 5 Nov 1985, Warioba 5 Nov 1985 – '
         '9 Nov 1990, Malecela 9 Nov 1990 – 7 Dec 1994, Msuya 7 Dec 1994 – 28 Nov 1995, Sumaye, Lowassa, Pinda, Majaliwa, Nchemba from 13 Nov 2025; TANU '
         '"1965–1977 only legal party in Tanganyika", CCM "1977 – 1 Jul 1992 only legal party"; Zanzibar: 10 Dec 1963 independent sultanate, 12 Jan '
         '1964 revolution, 26 Apr 1964 union.'),
    TZX=('tanzania_independent_g15b10a', 'Tanzania independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, '
         '"Tanzania (1961–present)" and "Zanzibar"; Encyclopaedia Britannica, "Tanzania: History"; news of 2025–2026: The Standard (Nairobi), AllAfrica, '
         'Capital FM, The Citizen, Africa Center Media Review (3 November 2025 – 6 November 2026) (search extracts, 2026-11-30)',
         'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/tanzania-1961-present/',
         'The interim constitution of July 1965 made Tanzania a one-party state with TANU on the mainland and the Afro-Shirazi Party in Zanzibar, the '
         'parties merged as the CCM on 5 February 1977, and the constitution was amended for multiparty politics in 1992 (UCA; Britannica); Samia '
         'Suluhu Hassan took the oath in Dodoma on 3 November 2025; the Chadema leader Tundu Lissu was sentenced in his treason trial in November 2026.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'

# ------------------------------------------------------------------ vocabulary terms
for tid, en, zh, nen, nzh, g, src in [
        ('title.president_of_tanu', 'President of TANU', '坦噶尼喀非洲民族联盟主席',
         'Leader of the Tanganyika African National Union (1954–1977), the only legal party of mainland Tanzania 1965–1977', '坦噶尼喀非洲民族联盟领导人（1954—1977年），1965—1977年为坦桑尼亚大陆唯一合法政党', 'n', X2(TZW, WST)),
        ('title.chairman_of_ccm', 'Chairman of CCM', '革命党主席',
         'Leader of the Chama Cha Mapinduzi, the ruling party of Tanzania from 1977 (the only legal party to 1992)', '坦桑尼亚革命党领导人，1977年起执政（至1992年为唯一合法政党）', 'n', X2(TZW, WST)),
        ('title.chairman_of_the_military_commission_uganda', 'Chairman of the Military Commission', '军事委员会主席',
         'Head of the Military Commission of the Uganda National Liberation Front, which held power from May to December 1980', '乌干达民族解放阵线军事委员会首脑，1980年5—12月掌权', 'n', X2(UGW, WSU, UGX)),
        ('title.omusinga', 'Omusinga', '奥穆辛加', 'Title of the king of Rwenzururu', '鲁文祖鲁鲁国王之称号', 'm', X2(UGW, WSU))]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g)
for vid, en, zh, parent, nen, nzh, lvl, wiki, src in [
        ('eth.luhya', 'Luhya', '卢希亚', 'eth.bantu', 'The Bantu peoples of western Kenya', '肯尼亚西部之班图诸民族', 'people', 'Luhya people', KEW),
        ('eth.kalenjin', 'Kalenjin', '卡伦金', 'eth.nilotic_peoples', 'The Southern Nilotic peoples of the Rift Valley of Kenya', '肯尼亚裂谷之南尼罗特诸民族', 'people', 'Kalenjin people', KEW),
        ('eth.luo', 'Luo', '卢奥', 'eth.nilotic_peoples', 'The Luo of the Lake Victoria basin in Kenya and Tanzania', '肯尼亚与坦桑尼亚维多利亚湖盆地之卢奥人', 'people', 'Luo people', KEW),
        ('eth.kamba', 'Kamba', '坎巴', 'eth.bantu', 'The Bantu people of Ukambani, eastern Kenya', '肯尼亚东部乌坎巴尼之班图民族', 'people', 'Kamba people', KEW),
        ('eth.sukuma', 'Sukuma', '苏库马', 'eth.bantu', 'The largest people of Tanzania, south of Lake Victoria', '坦桑尼亚最大民族，居维多利亚湖以南', 'people', 'Sukuma people', TZW),
        ('eth.konjo', 'Konjo', '孔乔', 'eth.bantu', 'The Bakonzo of the Rwenzori mountains', '鲁文佐里山区之巴孔佐人', 'people', 'Konjo people', UGW),
        ('eth.amba', 'Amba', '安巴', 'eth.bantu', 'The Baamba of Bwamba, west of the Rwenzori', '鲁文佐里山以西布万巴之巴安巴人', 'people', 'Amba people', UGW)]:
    d.add_term('ethnic_groups', source=src, id=vid, en=en, zh=zh, parent=parent, note_en=nen, note_zh=nzh, level=lvl)
    d.request_wikidata('ethnic_groups', vid, wiki)
d.add_term('languages', source=UGW, id='lang.konjo', en='Konjo', zh='孔乔语', parent='lang.bantu', note_en='The Bantu language of the Bakonzo (Lhukonzo)',
           note_zh='巴孔佐人之班图语言（卢孔佐语）', level='language', iso639_3='koo')
d.request_wikidata('languages', 'lang.konjo', 'Konjo language (Bantu)')

SRC = {KR: X2(W, KEW, WSK, KEX), KEN: X2(W, KEW, WSK, KEX), UR: X2(W, UGW, WSU, UGX), UGA: X2(W, UGW, WSU, UGX),
       TR: X2(W, TZW, WST, TZX), TGR: X2(W, TZW, WST, TZX), TZA: X2(W, TZW, WST, TZX)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [KR, KEN, UR, UGA, TR, TGR, TZA]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polity (D6 a): the Kingdom of Rwenzururu
RWSRC = X2(W, UGW, WSU, UGX)
RWZ = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='A', name_en='Kingdom of Rwenzururu', name_zh='鲁文祖鲁鲁王国',
                               founder_en='Isaya Mukirania', founder_zh='伊萨亚·穆基拉尼亚', present_day_codes='UGA', enwiki='Rwenzururu', wikidata='Q2795682'),
    spans=[dict(start=1962, end=1982, start_precision=XA, end_precision=XA, certainty=PB, source=RWSRC, note_en=TAG[0] +
        'The kingdom proclaimed by the Rwenzururu movement of the Bakonzo and Baamba of the Rwenzori mountains, tested under the v1.57 I3 note (S322 '
        'C075; D6 a). Isaya Mukirania, Peter Mupalia and Jeremiah Kawamara walked out of Tooro\'s Rukurato (13 March 1962); on 30 June 1962 the movement '
        'declared the Kingdom of Rwenzururu independent of Tooro, with Mukirania as omusinga, and in November 1962 independent of Uganda. The stored start '
        'is the proclamation (no earlier start is claimed: the ministerial report of 2005 found "no historical claim for a Rwenzururu kingdom"). Its '
        'government, with a prime minister (omulerembera) from 1965, ruled the highlands from Buhikira–Bulemba (1962–1969) and Kahindangoma (1969–1982), '
        'where the Ugandan and Tooro administrations did not operate in ordinary times after the campaigns of 1963–1964 (Amin\'s government left the '
        'mountains alone; in 1980 a visitor waited two days for the kingdom\'s permission to enter them), while the plains below stayed Ugandan (D6 a: a '
        'frontier, not guerrilla zones). After Amin\'s fall the movement came down into the lowlands and taxed them (1979–1982). Ends with the settlement '
        'with Obote\'s government, by which the kingdom renounced its independence for local autonomy and posts (15 August 1982). No later end is '
        'recorded: the omusinga\'s office was abolished in the settlement; the kingdom was revived in 2007 and recognised by Uganda in 2009 as a cultural '
        'institution within Uganda. Evidence tier A (I4 v1.24): contemporary records throughout.',
        note_zh=TAG[1] +
        '鲁文佐里山区巴孔佐人与巴安巴人之鲁文祖鲁鲁运动所宣布之王国，依v1.57之I3说明检验（S322 C075；D6 a）。伊萨亚·穆基拉尼亚、彼得·穆帕利亚与耶利米·卡瓦马拉退出托罗之鲁库拉托议会（1962年3月13日）；'
        '1962年6月30日运动宣布鲁文祖鲁鲁王国脱离托罗独立，以穆基拉尼亚为奥穆辛加，1962年11月又宣布脱离乌干达独立。所存起始即宣布本身（未有更早之起始：2005年部长报告称“鲁文祖鲁鲁王国无历史依据”）。'
        '其政府自1965年设首相（奥穆莱伦贝拉），自布希基拉—布莱姆巴（1962—1969年）与卡欣丹戈马（1969—1982年）统治高地；经1963—1964年之征讨后，乌干达与托罗之行政于平常时期不及于此'
        '（阿明政府未扰山区；1980年一名访客候两日始获王国准许入山），而山下平原仍属乌干达（D6 a：系边界，而非游击区）。阿明倒台后运动下山并向低地征税（1979—1982年）。'
        '止于与奥博特政府之和解，王国放弃独立以换取地方自治与职位（1982年8月15日）。不另记其后之终止：奥穆辛加之职于和解中废除；王国于2007年复兴，2009年获乌干达承认为境内之文化机构。'
        '证据等级A（I4 v1.24）：全程有同时代记载。')],
    phases=[P(1962, 1966, 'Isaya Mukirania\'s kingdom in the mountains', '伊萨亚·穆基拉尼亚之山中王国',
              'From the proclamation (30 June 1962): the break with Tooro and Uganda, the war in the Rwenzori and the massacres of 1963–1964 in the valleys, the '
              'Ugandan army\'s campaign, the kingdom\'s first prime minister (1965), until Isaya Mukirania\'s death (2 September 1966).',
              '自宣布建国（1962年6月30日）起：与托罗及乌干达决裂，鲁文佐里山之战与1963—1964年河谷之屠杀，乌干达军之征讨，王国首任首相（1965年），至伊萨亚·穆基拉尼亚卒（1966年9月2日）止。',
              short=('four years of the founder\'s reign', '创建者在位之四年')),
            P(1966, 1979, 'Mumbere and the regency', '蒙贝雷与摄政',
              'From the accession of Charles Wesley Mumbere, a boy of fourteen (crowned 19 October 1966), under regents to 1972: the seat moved to Kahindangoma '
              '(1969), the kingdoms of Uganda abolished (1967), Amin\'s years with the mountains left alone and Kasese made a district of its own, until Amin\'s fall '
              '(April 1979).', '自查尔斯·韦斯利·蒙贝雷以十四岁少年即位（1966年10月19日加冕）起，至1972年由摄政辅政：迁驻卡欣丹戈马（1969年），乌干达诸王国被废（1967年），阿明时期山区未受侵扰、'
              '卡塞塞设为独立之区，至阿明倒台（1979年4月）止。'),
            P(1979, 1982, 'Down from the mountains', '下山',
              'From the fall of Amin (April 1979): weapons taken from the retreating army, the kingdom\'s taxes and raids in the lowlands, its pressure on the '
              'election of 1980 in Kasese, until the settlement with Obote\'s government (15 August 1982).', '自阿明倒台（1979年4月）起：自撤退之军队夺取武器，王国于低地征税与袭扰，'
              '1980年卡塞塞选举中之胁迫，至与奥博特政府和解（1982年8月15日）止。',
              short=('three years in the lowlands before the settlement', '和解前于低地之三年'))],
    ratings={}, source=RWSRC, reason_en='S322 C075 tested (S332 D6 a): the Kingdom of Rwenzururu, 1962–1982')
NEWP = [RWZ]
SRC[RWZ] = RWSRC
d.add_relation(RWZ, UR, 'split_from', start='1962', certainty=PB, source=RWSRC,
               note_en='Declared independent of Tooro (30 June 1962) and of Uganda (November 1962)', note_zh='宣布脱离托罗（1962年6月30日）与乌干达（1962年11月）独立')

# ------------------------------------------------------------------ 3. spans and re-phasing of the seven polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

NO_START = ('The stored start is {} (no earlier start is claimed).', '所存起始即{}（未有更早之起始）。')
d.set_polity(KR, source=SRC[KR], enwiki='Kenya (1963–1964)', wikidata='Q6392538')
SP(KR, 1, 1963, 1964, XA, XA, CT,
   'Kenya as a Commonwealth realm, from independence (12 December 1963; the coastal strip of the Sultan of Zanzibar joined it the same day) to the '
   'republic (12 December 1964, R1): Elizabeth II as queen (styled Queen of Kenya from 21 April 1964), Governor-General Malcolm MacDonald and Jomo '
   'Kenyatta\'s KANU government; the Shifta war in the north-east began. The stored start is independence (no earlier start is claimed). Kenya lived on '
   'as the Republic of Kenya (P01200), so no later end is recorded for it. Evidence tier A (I4 v1.24).',
   '肯尼亚作为英联邦王国，自独立（1963年12月12日；桑给巴尔苏丹之沿海地带同日并入）至共和（1964年12月12日，R1）：伊丽莎白二世为女王（1964年4月21日起称肯尼亚女王），总督马尔科姆·麦克唐纳与乔莫·肯雅塔之'
   '肯尼亚非洲民族联盟政府；东北部希夫塔战争开始。所存起始即独立（未有更早之起始）。肯尼亚以肯尼亚共和国（P01200）延续，故不另记其后之终止。证据等级A（I4 v1.24）。')
d.set_polity(KEN, source=SRC[KEN], enwiki='Kenya', wikidata='Q114')
SP(KEN, 1, 1964, '', XA, '', CT,
   'The Republic of Kenya from 12 December 1964 (R1), Jomo Kenyatta its executive president (the prime minister\'s office abolished). The stored start is '
   'the republic (no earlier start is claimed). Phases follow the government type and the presidencies (A.3; D1 a, D2 a): Kenyatta\'s republic, KANU '
   'the sole party in fact after the ban of the KPU (October 1969); Moi\'s succession (1978); the one-party state by the amendment of June 1982 (section '
   '2A) and the coup attempt of 1 August 1982; multiparty politics from the repeal of December 1991; Kibaki\'s NARC victory (2002); the grand coalition '
   'after the crisis of 2007–2008, with a prime minister whom the president could not dismiss (2008–2013); the constitution of 2010, in force for the '
   'executive from the election of 2013, under Uhuru Kenyatta and William Ruto. The state continues, so no end is recorded.',
   '肯尼亚共和国，1964年12月12日起（R1），乔莫·肯雅塔为行政总统（总理之职废除）。所存起始即共和（未有更早之起始）。阶段依政体与总统任期划分（A.3；D1 a、D2 a）：肯雅塔之共和国，'
   '取缔肯尼亚人民联盟（1969年10月）后肯尼亚非洲民族联盟事实上为唯一政党；莫伊继任（1978年）；1982年6月修宪（第2A条）建立一党制及1982年8月1日政变未遂；1991年12月废除该条后之多党政治；'
   '齐贝吉之全国彩虹联盟获胜（2002年）；2007—2008年危机后之大联合政府，设总统不得免职之总理（2008—2013年）；2010年宪法，行政部分自2013年选举起施行，历乌胡鲁·肯雅塔与威廉·鲁托。国家延续，故未记终止。')
d.set_polity(UR, source=SRC[UR], enwiki='Uganda (1962–1963)', wikidata='Q7877575')
SP(UR, 1, 1962, 1963, XA, XA, CT,
   'Uganda as a Commonwealth realm, from independence (9 October 1962) with Buganda, Bunyoro, Tooro, Ankole and Busoga as federal states, to the '
   'constitutional amendment by which the Kabaka of Buganda, Mutesa II, became president of the "Sovereign State of Uganda" (9 October 1963, R1): '
   'Elizabeth II as queen (styled Queen of Uganda from 2 November 1962), Governor-General Walter Coutts and Milton Obote\'s UPC–Kabaka Yekka government. '
   'The stored start is independence (no earlier start is claimed). Uganda lived on as the republic (P01197), so no later end is recorded for it. '
   'Evidence tier A (I4 v1.24).',
   '乌干达作为英联邦王国，自独立（1962年10月9日，布干达、布尼奥罗、托罗、安科莱与布索加为联邦成员）至修宪以布干达卡巴卡穆特萨二世为“乌干达主权国”总统（1963年10月9日，R1）：伊丽莎白二世为女王'
   '（1962年11月2日起称乌干达女王），总督沃尔特·库茨与米尔顿·奥博特之乌干达人民大会—唯卡巴卡党政府。所存起始即独立（未有更早之起始）。乌干达以共和国（P01197）延续，故不另记其后之终止。证据等级A（I4 v1.24）。')
d.set_polity(UGA, source=SRC[UGA], enwiki='Uganda', wikidata='Q1036')
SP(UGA, 1, 1963, '', XA, '', CT,
   'The republic from 9 October 1963 (R1: the "Sovereign State of Uganda", the governor-general replaced by an elected president, the Kabaka of Buganda). '
   'The stored start is that change (no earlier start is claimed). Phases follow the government type (A.3; D3 a, D4 a): the parliamentary federation '
   'with Mutesa II as president and Obote as prime minister; Obote\'s seizure of power (February–April 1966), the attack on the Kabaka\'s palace and the '
   'constitution of 1967, which abolished the kingdoms; the UPC one-party state after the ban of 20 December 1969; Idi Amin\'s military rule from the '
   'coup of 25 January 1971 to the Tanzanian conquest (April 1979); the UNLF governments and the Military Commission (1979–1980); Obote\'s second '
   'presidency after the disputed election of December 1980 and the Bush War; the Okellos\' military council (July 1985 – January 1986); the NRM\'s '
   'interim government; the "movement" system of the constitution of 1995; and multiparty politics from the referendum of 2005, Museveni re-elected '
   'to 2026. The state continues, so no end is recorded.',
   '共和国，1963年10月9日起（R1：“乌干达主权国”，总督由选举产生之总统即布干达卡巴卡取代）。所存起始即此变更（未有更早之起始）。阶段依政体划分（A.3；D3 a、D4 a）：穆特萨二世任总统、奥博特任总理之议会制联邦；'
   '奥博特夺权（1966年2—4月）、攻打卡巴卡宫殿与1967年废除诸王国之宪法；1969年12月20日取缔反对党后之乌干达人民大会一党制国家；伊迪·阿明自1971年1月25日政变至坦桑尼亚征服（1979年4月）之军政；'
   '乌干达民族解放阵线诸政府与军事委员会（1979—1980年）；1980年12月有争议之选举后奥博特第二任总统与丛林战争；奥凯洛父子之军事委员会（1985年7月至1986年1月）；全国抵抗运动之临时政府；1995年宪法之“运动”制度；'
   '以及2005年公投起之多党政治，穆塞韦尼连任至2026年。国家延续，故未记终止。')
d.set_polity(TR, source=SRC[TR], enwiki='Tanganyika (1961–1964)', wikidata='Q431731')
SP(TR, 1, 1961, 1962, XA, XA, CT,
   'Tanganyika as a Commonwealth realm, from independence (9 December 1961; the UN trust territory, A0754) to the republic (9 December 1962, R1): '
   'Elizabeth II as queen (styled Queen of Tanganyika from 12 January 1962), Governor-General Richard Turnbull and the TANU governments of Julius '
   'Nyerere and, after his resignation (22 January 1962), Rashidi Kawawa. The stored start is independence (no earlier start is claimed). Tanganyika '
   'lived on as the republic (P01184), so no later end is recorded for it. The enwiki article covers 1961–1964; the republic carries no enwiki of its own. '
   'Evidence tier A (I4 v1.24).',
   '坦噶尼喀作为英联邦王国，自独立（1961年12月9日；联合国托管领土，A0754）至共和（1962年12月9日，R1）：伊丽莎白二世为女王（1962年1月12日起称坦噶尼喀女王），总督理查德·特恩布尔与朱利叶斯·尼雷尔及其辞职'
   '（1962年1月22日）后拉希迪·卡瓦瓦之坦噶尼喀非洲民族联盟政府。所存起始即独立（未有更早之起始）。坦噶尼喀以共和国（P01184）延续，故不另记其后之终止。英文维基条目涵盖1961—1964年；共和国不另设英文维基。'
   '证据等级A（I4 v1.24）。')
SP(TGR, 1, 1962, 1964, XA, XA, CT,
   'The Republic of Tanganyika within the Commonwealth (9 December 1962, R1), Julius Nyerere its executive president with Rashidi Kawawa as '
   'vice-president, TANU dominant in law and in fact (the one-party constitution followed only in 1965). The stored start is the republic (no earlier '
   'start is claimed). One phase: the army mutiny of January 1964, put down with British troops, and the Zanzibar Revolution (12 January 1964). Ends '
   'with the union with the People\'s Republic of Zanzibar (26 April 1964), a new state (as Yemen in 1990). The union (P01202) is a new polity, so no '
   'later end is recorded for this one.',
   '英联邦内之坦噶尼喀共和国（1962年12月9日，R1），朱利叶斯·尼雷尔为行政总统，拉希迪·卡瓦瓦为副总统，坦噶尼喀非洲民族联盟于法于实居主导（一党制宪法至1965年始立）。所存起始即共和（未有更早之起始）。'
   '一个阶段：1964年1月之军队哗变，借英军平定，以及桑给巴尔革命（1964年1月12日）。止于与桑给巴尔人民共和国合并（1964年4月26日），为新国家（如1990年之也门）。合并后之国家（P01202）为新政体，故本政体不另记其后之终止。')
d.set_polity(TZA, source=SRC[TZA], enwiki='Tanzania', wikidata='Q924')
SP(TZA, 1, 1964, '', XA, '', CT,
   'The union of Tanganyika and the People\'s Republic of Zanzibar (26 April 1964; X1412: the revolutionary republic lasted three months), a new state '
   'like Yemen in 1990, named the United Republic of Tanganyika and Zanzibar until 29 October 1964; Zanzibar keeps its own president and government '
   '(X1410). The stored start is the union (no earlier start is claimed). Phases follow the government type and the presidencies (A.3; D5 a): the union '
   'under the Articles of Union; the one-party state of the interim constitution of July 1965 (TANU on the mainland, the Afro-Shirazi Party in Zanzibar), '
   'the Arusha Declaration (1967); the Chama Cha Mapinduzi from 5 February 1977 and the war with Amin; Mwinyi\'s presidency under Nyerere\'s chairmanship '
   'of the party (to 1990); the multiparty amendments of 1 July 1992 and the elections from 1995 under Mkapa, Kikwete, Magufuli and Samia Suluhu Hassan, '
   'the election of 29 October 2025 held without the main opposition parties and its killings. The state continues, so no end is recorded.',
   '坦噶尼喀与桑给巴尔人民共和国之合并（1964年4月26日；X1412：革命共和国存续三月），为新国家，如1990年之也门，1964年10月29日前称坦噶尼喀和桑给巴尔联合共和国；桑给巴尔保有自身总统与政府（X1410）。'
   '所存起始即合并（未有更早之起始）。阶段依政体与总统任期划分（A.3；D5 a）：《联合条款》下之联合；1965年7月临时宪法之一党制国家（大陆为坦噶尼喀非洲民族联盟，桑给巴尔为非洲设拉子党），'
   '《阿鲁沙宣言》（1967年）；1977年2月5日起之革命党与对阿明之战；姆维尼任总统而尼雷尔任党主席（至1990年）；1992年7月1日多党修宪及1995年起之选举，历姆卡帕、基奎特、马古富力与萨米娅·苏卢胡·哈桑，'
   '2025年10月29日之选举未有主要反对党参加并伴随杀戮。国家延续，故未记终止。')

PH = {}
PH[KR] = d.rephase(KR, [
    P(1963, 1964, 'The Kenyan realm', '肯尼亚王国时期',
      'The whole polity: from independence (12 December 1963) under Elizabeth II, Governor-General MacDonald and Kenyatta\'s KANU government, KADU\'s dissolution '
      'into KANU (November 1964) and the Shifta war in the Northern Frontier District, until the republic (12 December 1964).',
      '整个政体：自独立（1963年12月12日）起，伊丽莎白二世、总督麦克唐纳与肯雅塔之肯尼亚非洲民族联盟政府，肯尼亚非洲民主联盟并入民族联盟（1964年11月）与北部边境区之希夫塔战争，至共和（1964年12月12日）止。',
      short=('the whole polity (Ph5)', '整个政体（Ph5）'))], source=SRC[KR], reason='S332: one phase (the realm, R1)')
PH[KEN] = d.rephase(KEN, [
    P(1964, 1978, 'Kenyatta\'s republic', '肯雅塔之共和国',
      'From the republic (12 December 1964): Kenyatta\'s executive presidency, the split with Oginga Odinga\'s KPU (1966), Mboya\'s murder and the ban of the KPU '
      'after the Kisumu riots (October 1969), KANU the sole party in fact, the end of the Shifta war (1967), until Kenyatta\'s death (22 August 1978) (D2 a).',
      '自共和（1964年12月12日）起：肯雅塔之行政总统任期，与奥金加·奥廷加之肯尼亚人民联盟分裂（1966年），姆博亚遇害及基苏木骚乱后取缔人民联盟（1969年10月），民族联盟事实上为唯一政党，'
      '希夫塔战争结束（1967年），至肯雅塔卒（1978年8月22日）止（D2 a）。'),
    P(1978, 1982, 'Moi\'s first years', '莫伊之初年',
      'From Daniel arap Moi\'s succession (22 August 1978, elected unopposed in October): the Nyayo philosophy, the release of detainees and then the turn against '
      'Oginga Odinga\'s plans for a new party, until the amendment that made Kenya a one-party state in law (9 June 1982).',
      '自丹尼尔·阿拉普·莫伊继任（1978年8月22日，10月无对手当选）起：“尼亚约”理念，释放被拘者，继而反对奥金加·奥廷加组建新党之计划，至修宪使肯尼亚依法成为一党制国家（1982年6月9日）止。',
      short=('four years before the one-party amendment', '一党制修宪前之四年')),
    P(1982, 1991, 'The one-party state', '一党制国家',
      'From the amendment of section 2A (9 June 1982): the air force\'s coup attempt (1 August 1982), the queue-voting election of 1988, the Saba Saba riots for '
      'multiparty politics (July 1990) and the suspension of aid, until the repeal of section 2A (December 1991).',
      '自第2A条修正案（1982年6月9日）起：空军政变未遂（1982年8月1日），1988年排队投票之选举，争取多党政治之“七七”骚乱（1990年7月）与援助中止，至废除第2A条（1991年12月）止。',
      short=('nine years of the one-party constitution', '一党制宪法之九年')),
    P(1991, 2002, 'Multiparty politics under Moi', '莫伊治下之多党政治',
      'From the repeal of section 2A (December 1991): the elections of 1992 and 1997 won by Moi against a divided opposition, the ethnic clashes in the Rift '
      'Valley, the bombing of the US embassy (1998), until the election of 27 December 2002.',
      '自废除第2A条（1991年12月）起：莫伊在反对派分裂下赢得1992与1997年选举，裂谷省族群冲突，美国大使馆爆炸案（1998年），至2002年12月27日选举止。'),
    P(2002, 2008, 'Kibaki\'s NARC government', '齐贝吉之全国彩虹联盟政府',
      'From Mwai Kibaki\'s inauguration (30 December 2002): free primary education, the rejected draft constitution (2005), the disputed election of 27 December '
      '2007 and the violence that killed over a thousand, until the National Accord and the coalition cabinet (17 April 2008).',
      '自姆瓦伊·齐贝吉就职（2002年12月30日）起：免费初等教育，宪法草案遭否决（2005年），2007年12月27日有争议之选举及致千余人死亡之暴力，至《国家和解协议》与联合内阁（2008年4月17日）止。',
      short=('five years of the first opposition government', '首届反对派政府之五年')),
    P(2008, 2013, 'The grand coalition', '大联合政府',
      'From the coalition cabinet with Raila Odinga as prime minister (17 April 2008): the Waki and Kriegler commissions, the constitution approved by '
      'referendum (4 August 2010) and promulgated on 27 August 2010, the intervention in Somalia (2011), until Uhuru Kenyatta\'s inauguration (9 April 2013) (D1 a).',
      '自以拉伊拉·奥廷加为总理之联合内阁（2008年4月17日）起：瓦基与克里格勒委员会，宪法经公投通过（2010年8月4日）并于2010年8月27日颁布，出兵索马里（2011年），至乌胡鲁·肯雅塔就职（2013年4月9日）止（D1 a）。',
      short=('five years of the power-sharing government', '分权政府之五年')),
    P(2013, 2022, 'Uhuru Kenyatta\'s presidency', '乌胡鲁·肯雅塔之总统任期',
      'From Uhuru Kenyatta\'s inauguration under the constitution of 2010 (9 April 2013): devolution to 47 counties, the ICC cases, the Westgate (2013) and '
      'Garissa (2015) attacks, the Supreme Court\'s annulment of the presidential election (1 September 2017), the handshake with Odinga (2018), until William '
      'Ruto\'s inauguration (13 September 2022).', '自乌胡鲁·肯雅塔依2010年宪法就职（2013年4月9日）起：向47个郡分权，国际刑事法院案件，西门（2013年）与加里萨（2015年）袭击，最高法院宣布总统选举无效'
      '（2017年9月1日），与奥廷加“握手”（2018年），至威廉·鲁托就职（2022年9月13日）止。',
      short=('nine years of the first presidency under the constitution of 2010', '2010年宪法下首个总统任期之九年')),
    P(2022, '', 'Ruto\'s presidency', '鲁托之总统任期',
      'From William Ruto\'s inauguration (13 September 2022): the Finance Bill protests and the storming of parliament (June 2024), Gachagua\'s impeachment '
      '(October 2024), the broad-based government with ODM ministers, Raila Odinga\'s death (October 2025), the approach to the election of 2027.',
      '自威廉·鲁托就职（2022年9月13日）起：财政法案抗议与冲击议会（2024年6月），弹劾加查瓜（2024年10月），吸纳橙色民主运动部长之“广泛基础”政府，拉伊拉·奥廷加卒（2025年10月），迈向2027年选举。',
      short=('four years of the present presidency', '现任总统任期之四年'))],
    source=SRC[KEN], reason='S332: re-cut by government type and presidencies (A.3; D1 a, D2 a)')
PH[UR] = d.rephase(UR, [
    P(1962, 1963, 'The Ugandan realm', '乌干达王国时期',
      'The whole polity: from independence (9 October 1962) under Elizabeth II, Governor-General Coutts and Obote\'s UPC–Kabaka Yekka government, with the '
      'federal kingdoms of the independence constitution, until the Kabaka became president (9 October 1963).',
      '整个政体：自独立（1962年10月9日）起，伊丽莎白二世、总督库茨与奥博特之乌干达人民大会—唯卡巴卡党政府，独立宪法所设诸联邦王国，至卡巴卡就任总统（1963年10月9日）止。',
      short=('the whole polity (Ph5)', '整个政体（Ph5）'))], source=SRC[UR], reason='S332: one phase (the realm, R1)')
PH[UGA] = d.rephase(UGA, [
    P(1963, 1966, 'The Kabaka\'s presidency', '卡巴卡任总统时期',
      'From the amendment that made Mutesa II president (9 October 1963): the parliamentary federation with Obote as prime minister, the referendum on the lost '
      'counties (November 1964), the UPC\'s split and the gold scandal, until Obote suspended the president and the constitution (22–24 February 1966).',
      '自修宪以穆特萨二世为总统（1963年10月9日）起：奥博特任总理之议会制联邦，失地诸县公投（1964年11月），乌干达人民大会分裂与黄金丑闻，至奥博特中止总统职权与宪法（1966年2月22—24日）止。',
      short=('three years of the parliamentary federation', '议会制联邦之三年')),
    P(1966, 1969, 'Obote\'s executive presidency', '奥博特之行政总统任期',
      'From Obote\'s seizure of power (February 1966) and the interim constitution of 15 April 1966: the attack on the Kabaka\'s palace (24 May 1966) and Mutesa\'s '
      'flight, the republican constitution of 8 September 1967 that abolished the kingdoms, the state of emergency in Buganda, until the attempt on Obote\'s life '
      '(19 December 1969).', '自奥博特夺权（1966年2月）与1966年4月15日之临时宪法起：攻打卡巴卡宫殿（1966年5月24日）与穆特萨出逃，1967年9月8日废除诸王国之共和宪法，布干达之紧急状态，'
      '至奥博特遇刺未遂（1969年12月19日）止。', short=('four years of Obote\'s first presidency before the ban', '取缔反对党前奥博特第一任期之四年')),
    P(1969, 1971, 'The UPC one-party state', '乌干达人民大会一党制国家',
      'From the ban of the opposition parties (20 December 1969): the Common Man\'s Charter and the "move to the left", the nationalisation decree of May 1970, '
      'the cancelled election, until Amin\'s coup (25 January 1971) (D3 a).', '自取缔反对党（1969年12月20日）起：《普通人宪章》与“左转”，1970年5月之国有化法令，取消之选举，至阿明政变（1971年1月25日）止（D3 a）。',
      short=('a year of single-party rule', '一年之一党统治')),
    P(1971, 1979, 'Amin\'s military rule', '阿明之军政',
      'From Idi Amin\'s coup (25 January 1971): rule by decree through the Defence Council, the expulsion of the Asians (1972), the killings of perhaps 300,000, '
      'the Entebbe raid (1976), the invasion of the Kagera salient and the Tanzanian counter-invasion, until the fall of Kampala (11 April 1979).',
      '自伊迪·阿明政变（1971年1月25日）起：经国防委员会以法令统治，驱逐亚裔（1972年），杀戮或达三十万人，恩德培突袭（1976年），入侵卡盖拉突出部与坦桑尼亚反攻，至坎帕拉陷落（1979年4月11日）止。',
      short=('eight years of military dictatorship', '八年军事独裁')),
    P(1979, 1980, 'The UNLF governments', '乌干达民族解放阵线诸政府',
      'From the UNLF\'s government in Kampala (13 April 1979) with the Tanzanian army in occupation: Lule ousted by the National Consultative Council (June 1979), '
      'Binaisa, the Military Commission\'s takeover under Paulo Muwanga (12 May 1980) and the Presidential Commission, until Obote took office after the '
      'disputed election (15 December 1980).', '自乌干达民族解放阵线于坎帕拉组建政府（1979年4月13日）、坦桑尼亚军队占领起：卢莱为全国协商委员会罢黜（1979年6月），比奈萨，保罗·穆万加领导之军事委员会接管'
      '（1980年5月12日）与总统委员会，至奥博特于有争议之选举后就职（1980年12月15日）止。', short=('twenty months of transitional governments', '二十个月之过渡政府')),
    P(1980, 1985, 'Obote\'s second presidency', '奥博特第二任总统',
      'From Obote\'s inauguration (15 December 1980): Allimadi as prime minister, the Bush War of the NRA and the Luweero killings, the withdrawal of the '
      'Tanzanian troops (1981–1982), the death of Oyite-Ojok (1983) and the army\'s divisions, until the coup of the Okellos (27 July 1985).',
      '自奥博特就职（1980年12月15日）起：阿利马迪任总理，全国抵抗军之丛林战争与卢韦罗屠杀，坦桑尼亚军队撤出（1981—1982年），奥伊特—奥乔克之死（1983年）与军中分裂，至奥凯洛父子政变（1985年7月27日）止。',
      short=('five years of the second Obote government', '奥博特第二届政府之五年')),
    P(1985, 1986, 'The Okello military council', '奥凯洛之军事委员会',
      'From the coup of Bazilio Olara-Okello (27 July 1985) and Tito Okello\'s Military Council (29 July 1985): the constitution suspended, the Nairobi peace talks '
      'with the NRA (December 1985), until the NRA took Kampala (26 January 1986).', '自巴齐利奥·奥拉拉—奥凯洛政变（1985年7月27日）与蒂托·奥凯洛之军事委员会（1985年7月29日）起：中止宪法，'
      '与全国抵抗军之内罗毕和谈（1985年12月），至全国抵抗军攻占坎帕拉（1986年1月26日）止。', short=('six months of military rule', '六个月之军政')),
    P(1986, 1995, 'The NRM\'s interim government', '全国抵抗运动之临时政府',
      'From the NRA\'s capture of Kampala and Museveni\'s oath (26–29 January 1986): Legal Notice No. 1 and the National Resistance Council, party activity suspended '
      '(10 March 1986), the war with the Holy Spirit Movement and the LRA in the north, the Odoki commission and the Constituent Assembly elected in 1994, until '
      'the constitution of 8 October 1995 (D4 a).', '自全国抵抗军攻占坎帕拉与穆塞韦尼宣誓（1986年1月26—29日）起：第1号法律公告与全国抵抗委员会，中止政党活动（1986年3月10日），北方对圣灵运动与圣灵抵抗军之战，'
      '奥多基委员会与1994年选出之制宪会议，至1995年10月8日宪法止（D4 a）。', short=('nine years of the interim government', '临时政府之九年')),
    P(1995, 2005, 'The Movement system', '“运动”制度',
      'From the constitution of 8 October 1995: elections on "individual merit" without party campaigns, Museveni elected in 1996 and against Besigye in 2001, '
      'the referendum of 29 June 2000 that kept the movement system, the war in Congo (1998–2003), the LRA\'s war in Acholi, until the referendum that restored '
      'multiparty politics (28 July 2005) (D4 a).', '自1995年10月8日宪法起：不经政党竞选、以“个人品行”参选之选举，穆塞韦尼于1996年当选、2001年击败贝西杰，2000年6月29日公投保留“运动”制度，刚果战争（1998—2003年），'
      '圣灵抵抗军于阿乔利之战，至恢复多党政治之公投（2005年7月28日）止（D4 a）。', short=('ten years of the no-party constitution', '无党派宪法之十年')),
    P(2005, '', 'Multiparty politics under Museveni', '穆塞韦尼治下之多党政治',
      'From the referendum of 28 July 2005 and the removal of the term limits (2005): the elections of 2006–2021 against Besigye and Bobi Wine, the age limit '
      'removed (2017), the oil fields of Lake Albert, the election of 15 January 2026 under an internet shutdown and Museveni\'s seventh oath (12 May 2026).',
      '自2005年7月28日公投与取消任期限制（2005年）起：2006—2021年对贝西杰与博比·瓦恩之选举，取消年龄限制（2017年），艾伯特湖油田，2026年1月15日断网下之选举与穆塞韦尼第七次宣誓（2026年5月12日）。')],
    source=SRC[UGA], reason='S332: re-cut by government type (A.3; D3 a, D4 a)')
PH[TR] = d.rephase(TR, [
    P(1961, 1962, 'The Tanganyikan realm', '坦噶尼喀王国时期',
      'The whole polity: from independence (9 December 1961) under Elizabeth II, Governor-General Turnbull and the TANU governments of Nyerere and Kawawa, the '
      'Africanisation of the civil service, until the republic (9 December 1962).', '整个政体：自独立（1961年12月9日）起，伊丽莎白二世、总督特恩布尔与尼雷尔及卡瓦瓦之坦噶尼喀非洲民族联盟政府，'
      '公务员非洲化，至共和（1962年12月9日）止。', short=('the whole polity (Ph5)', '整个政体（Ph5）'))], source=SRC[TR], reason='S332: one phase (the realm, R1)')
PH[TGR] = d.rephase(TGR, [
    P(1962, 1964, 'Nyerere\'s republic of Tanganyika', '尼雷尔之坦噶尼喀共和国',
      'The whole polity: from the republic (9 December 1962): Nyerere\'s executive presidency, the army mutiny of 20 January 1964 put down by British marines, '
      'the Zanzibar Revolution next door, until the union with Zanzibar (26 April 1964).', '整个政体：自共和（1962年12月9日）起：尼雷尔之行政总统任期，1964年1月20日军队哗变由英国海军陆战队平定，'
      '邻近之桑给巴尔革命，至与桑给巴尔合并（1964年4月26日）止。', short=('the whole polity (Ph5)', '整个政体（Ph5）'))], source=SRC[TGR], reason='S332: one phase')
PH[TZA] = d.rephase(TZA, [
    P(1964, 1965, 'The union before the one-party state', '一党制前之联合',
      'From the union (26 April 1964): the Articles of Union with Karume as first vice-president, the name Tanzania (29 October 1964), the break with West '
      'Germany over East Germany\'s mission in Zanzibar, until the interim constitution of July 1965.', '自合并（1964年4月26日）起：《联合条款》以卡鲁米为第一副总统，定名坦桑尼亚（1964年10月29日），'
      '因东德驻桑给巴尔使团而与西德交恶，至1965年7月临时宪法止。', short=('a year before the one-party constitution', '一党制宪法前之一年')),
    P(1965, 1977, 'The TANU one-party state', '坦噶尼喀非洲民族联盟一党制国家',
      'From the interim constitution of July 1965 (TANU on the mainland, the Afro-Shirazi Party in Zanzibar): the one-party election of September 1965, the Arusha '
      'Declaration and the nationalisations (1967), ujamaa villagisation, Karume\'s assassination (1972), Kawawa as prime minister (1972), the TAZARA railway, until '
      'the founding of the Chama Cha Mapinduzi (5 February 1977) (D5 a).', '自1965年7月临时宪法（大陆为坦噶尼喀非洲民族联盟，桑给巴尔为非洲设拉子党）起：1965年9月之一党选举，《阿鲁沙宣言》与国有化（1967年），'
      '乌贾马村庄化，卡鲁米遇刺（1972年），卡瓦瓦任总理（1972年），坦赞铁路，至革命党成立（1977年2月5日）止（D5 a）。'),
    P(1977, 1985, 'The CCM under Nyerere', '尼雷尔领导之革命党',
      'From the founding of the CCM (5 February 1977) and the permanent constitution of 1977: the war with Amin and the conquest of Uganda (1978–1979), the economic '
      'crisis and the IMF dispute, Sokoine\'s death (1984), until Nyerere handed the presidency to Mwinyi (5 November 1985).',
      '自革命党成立（1977年2月5日）与1977年永久宪法起：对阿明之战与征服乌干达（1978—1979年），经济危机与国际货币基金组织之争，索科伊内之死（1984年），至尼雷尔将总统职位交予姆维尼（1985年11月5日）止。',
      short=('eight years of Nyerere\'s last presidency', '尼雷尔最后总统任期之八年')),
    P(1985, 1992, 'Mwinyi\'s one-party years', '姆维尼之一党制年代',
      'From Mwinyi\'s inauguration (5 November 1985) with Nyerere as party chairman: the economic recovery programme with the IMF (1986), Nyerere\'s retirement '
      'from the chairmanship (1990), the Nyalali commission, until the multiparty amendments (1 July 1992) (D5 a).', '自姆维尼就职（1985年11月5日）、尼雷尔任党主席起：与国际货币基金组织之经济恢复计划'
      '（1986年），尼雷尔卸任主席（1990年），尼亚拉利委员会，至多党修宪（1992年7月1日）止（D5 a）。', short=('seven years of the one-party state under Mwinyi', '姆维尼治下一党制之七年')),
    P(1992, 1995, 'The transition to multiparty elections', '向多党选举过渡',
      'From the multiparty amendments (1 July 1992): the registration of the CUF, Chadema and the NCCR, the Zanzibar OIC affair (1993), until the first multiparty '
      'elections (29 October 1995).', '自多党修宪（1992年7月1日）起：公民联合阵线、民主发展党与全国建设与改革会议党登记，桑给巴尔加入伊斯兰会议组织风波（1993年），至首次多党选举（1995年10月29日）止。',
      short=('three years before the first multiparty elections', '首次多党选举前之三年')),
    P(1995, 2005, 'Mkapa\'s presidency', '姆卡帕之总统任期',
      'From Benjamin Mkapa\'s inauguration (23 November 1995): privatisation and debt relief, the disputed Zanzibar elections and the killings of January 2001 on '
      'Pemba, the move of parliament to Dodoma (1996), until Kikwete\'s inauguration (21 December 2005).', '自本杰明·姆卡帕就职（1995年11月23日）起：私有化与债务减免，桑给巴尔有争议之选举与2001年1月奔巴岛之杀戮，'
      '议会迁往多多马（1996年），至基奎特就职（2005年12月21日）止。'),
    P(2005, 2015, 'Kikwete\'s presidency', '基奎特之总统任期',
      'From Jakaya Kikwete\'s inauguration (21 December 2005): the Richmond scandal and Lowassa\'s resignation (2008), Zanzibar\'s government of national unity '
      '(2010), the gas finds, the stalled constitutional review, until Magufuli\'s inauguration (5 November 2015).', '自贾卡亚·基奎特就职（2005年12月21日）起：里士满丑闻与洛瓦萨辞职（2008年），'
      '桑给巴尔民族团结政府（2010年），天然气发现，停滞之修宪，至马古富力就职（2015年11月5日）止。'),
    P(2015, 2021, 'Magufuli\'s presidency', '马古富力之总统任期',
      'From John Magufuli\'s inauguration (5 November 2015): the anti-corruption drive, the ban on political rallies (2016), the move of the government to Dodoma, '
      'the denial of COVID-19, the election of 2020, until Magufuli\'s death (17 March 2021).', '自约翰·马古富力就职（2015年11月5日）起：反腐运动，禁止政治集会（2016年），政府迁往多多马，否认新冠疫情，'
      '2020年选举，至马古富力卒（2021年3月17日）止。', short=('six years of Magufuli\'s rule', '马古富力统治之六年')),
    P(2021, '', 'Samia Suluhu Hassan\'s presidency', '萨米娅·苏卢胡·哈桑之总统任期',
      'From Samia Suluhu Hassan\'s oath (19 March 2021): the "4R" opening, the rallies allowed again (2023), the arrest of Tundu Lissu and the exclusion of Chadema '
      'and ACT, the election of 29 October 2025 and the killing of hundreds of protesters, her oath of 3 November 2025 and the treason sentence of November 2026.',
      '自萨米娅·苏卢胡·哈桑宣誓（2021年3月19日）起：“4R”开放，重新允许集会（2023年），逮捕通杜·利苏并排除民主发展党与变革透明联盟，2025年10月29日之选举与数百名抗议者遇害，其2025年11月3日宣誓与2026年11月之叛国罪判决。',
      short=('five years of the present presidency', '现任总统任期之五年'))],
    source=SRC[TZA], reason='S332: re-cut by government type and presidencies (A.3; D5 a)')

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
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
PRES, PM, QU, GG = 'title.president', 'title.prime_minister', 'title.queen', 'title.governor_general'
HG, PL, GGR = 'head_of_government', 'party_leader', 'governor_general'

# --- Kenya (realm): enwiki against WorldStatesmen (A.3 Commonwealth realm: monarch + governor-general + prime minister)
chk(KR, 'R021731', 1963, 1964, CT, 'Queen of Kenya (so styled from 21 April 1964), 12 December 1963 – 12 December 1964 (enwiki; WorldStatesmen to 11 December)',
    '肯尼亚女王（1964年4月21日起如此称呼），1963年12月12日—1964年12月12日（英文维基；WorldStatesmen作12月11日）', QU, role='monarch')
chk(KR, 'R021732', 1963, 1964, CT, 'Governor-General 12 December 1963 – 12 December 1964; governor of the colony from 4 January 1963', '总督，1963年12月12日—1964年12月12日；1963年1月4日起任殖民地总督',
    GG, role=GGR)
chk(KR, 'R021733', 1963, 1964, CT, 'KANU; prime minister from 1 June 1963 (self-government), the row from independence to the republic (12 December 1964)',
    '肯尼亚非洲民族联盟；1963年6月1日（自治）起任总理，本行自独立至共和（1964年12月12日）', PM, role=HG)

# --- the Republic of Kenya: enwiki against WorldStatesmen; presidential (president only, A.3), the premier-presidential coalition (D1 a)
PRK = ('executive president, head of state and government (A.3 presidential)', '行政总统，兼国家元首与政府首脑（A.3总统制）')
chk(KEN, 'R021800', 1964, 1978, CT, 'KANU; ' + PRK[0] + ', 12 December 1964 – 22 August 1978, died in office; as KANU president he led the sole party in fact from 1969 (D2 a)',
    '肯尼亚非洲民族联盟；' + PRK[1] + '，1964年12月12日—1978年8月22日，卒于任上；作为民族联盟主席，自1969年起领导事实上之唯一政党（D2 a）', PRES)
chk(KEN, 'R021801', 1978, 2002, CT, 'KANU; ' + PRK[0] + ', 22 August 1978 (acting to 14 October; enwiki 8 November) – 30 December 2002; as KANU president he also led the only '
    'legal party in 1982–1991, so no separate party-leader row (A.3)', '肯尼亚非洲民族联盟；' + PRK[1] + '，1978年8月22日（至10月14日为代理；英文维基作11月8日）—2002年12月30日；作为民族联盟主席，'
    '亦为1982—1991年唯一合法政党之领导人，故不另列党领导人（A.3）', PRES, alt_name_en='Daniel Toroitich arap Moi', alt_name_zh='丹尼尔·托罗伊蒂奇·阿拉普·莫伊')
chk(KEN, 'R021802', 2002, 2013, CT, 'NARC, PNU from 2007; ' + PRK[0] + ', 30 December 2002 – 9 April 2013; re-elected in the disputed election of 27 December 2007; shared '
    'the executive with Prime Minister Odinga from 17 April 2008 (D1 a)', '全国彩虹联盟，2007年起民族团结党；' + PRK[1] + '，2002年12月30日—2013年4月9日；于2007年12月27日有争议之选举中连任；'
    '2008年4月17日起与奥廷加总理分享行政权（D1 a）', PRES, alt_name_en='Mwai Kibaki', alt_name_zh='姆瓦伊·齐贝吉')
chk(KEN, 'R021803', 2013, 2022, CT, 'TNA, Jubilee from 2016; ' + PRK[0] + ' under the constitution of 2010, 9 April 2013 – 13 September 2022; re-elected in the re-run of 26 October '
    '2017 after the Supreme Court annulled the August result', '全国联盟党，2016年起朱比利党；依2010年宪法之' + PRK[1] + '，2013年4月9日—2022年9月13日；最高法院宣布8月结果无效后于2017年10月26日重选中连任',
    PRES)
chk(KEN, 'R021804', 2022, '', CT, 'UDA; ' + PRK[0] + ', from 13 September 2022; the Prime Cabinet Secretary (Mudavadi, from 27 October 2022) is a minister, not entered; State of the Nation '
    'address on 18 November 2026', '统一民主联盟；' + PRK[1] + '，2022年9月13日起；内阁首席部长（穆达瓦迪，2022年10月27日起）为部长，不录；2026年11月18日发表国情咨文', PRES, ep=YR,
    alt_name_en='William Samoei Ruto', alt_name_zh='威廉·萨莫伊·鲁托')
add(KEN, 'Raila Odinga', '拉伊拉·奥廷加', 2008, 2013, CT, 'ODM; prime minister of the grand coalition under the National Accord and Reconciliation Act, 17 April 2008 – 9 April 2013; '
    'his office became vacant "only if" he resigned, lost a vote of no confidence in the National Assembly or the coalition dissolved (s. 4(4)): the president could '
    'not dismiss him, so he is entered as head of government (premier-presidential by the S309 D1 dismissal test; D1 a)', '橙色民主运动；依《国家协议与和解法》之大联合政府总理，'
    '2008年4月17日—2013年4月9日；其职位“仅于”辞职、国民议会不信任投票或联合解散时出缺（第4(4)条）：总统不得免其职，故作为政府首脑录入（依S309 D1免职标准为总理—总统制；D1 a）', PM, role=HG,
    alt_name_en='Raila Amolo Odinga', alt_name_zh='拉伊拉·阿莫洛·奥廷加')

# --- Uganda (realm): enwiki against WorldStatesmen (A.3 Commonwealth realm)
chk(UR, 'R021619', 1962, 1963, CT, 'Queen of Uganda (so styled from 2 November 1962), 9 October 1962 – 9 October 1963 (enwiki; WorldStatesmen to 8 October)',
    '乌干达女王（1962年11月2日起如此称呼），1962年10月9日—1963年10月9日（英文维基；WorldStatesmen作10月8日）', QU, role='monarch')
chk(UR, 'R021620', 1962, 1963, CT, 'Governor-General 9 October 1962 – 9 October 1963, when the office was abolished; governor of the protectorate from 18 November 1961',
    '总督，1962年10月9日—1963年10月9日，此职是日废除；1961年11月18日起任保护地总督', GG, role=GGR, name_en='Walter Coutts')
chk(UR, 'R021621', 1962, 1963, CT, 'UPC; prime minister from 30 April 1962, the row from independence to the change of 9 October 1963 (he stayed prime minister of the republic)',
    '乌干达人民大会；1962年4月30日起任总理，本行自独立至1963年10月9日之变更（其续任共和国总理）', PM, role=HG)

# --- the Republic of Uganda: enwiki against WorldStatesmen; by government type (A.3; D3 a, D4 a)
chk(UGA, 'R021782', 1963, 1966, CT, 'Kabaka of Buganda; president elected by the National Assembly, 9 October 1963 – 24 February 1966, when Obote suspended him (the office abolished on 2 '
    'March; enwiki ends his term at his flight after the attack of 24 May 1966); head of state of the parliamentary republic (A.3)', '布干达卡巴卡；由国民议会选出之总统，1963年10月9日—1966年2月24日，'
    '是日奥博特中止其职权（3月2日废除此职；英文维基以1966年5月24日遇袭后出逃为其任期之终）；议会制共和国之国家元首（A.3）', PRES, alt_name_en='Edward Mutesa II', alt_name_zh='爱德华·穆特萨二世')
chk(UGA, 'R021783', 1963, 1966, CT, 'UPC; prime minister answerable to the National Assembly from 9 October 1963 (in office since 30 April 1962) to 15 April 1966, when the office was '
    'abolished and he became executive president', '乌干达人民大会；1963年10月9日起任对国民议会负责之总理（1962年4月30日起在职），至1966年4月15日此职废除、其改任行政总统', PM, role=HG)
chk(UGA, 'R021784', 1966, 1971, CT, 'UPC; head of state from 24 February 1966 (WorldStatesmen; enwiki 4 March), executive president from 15 April 1966 to the coup of 25 January '
    '1971; as president of the UPC he led the only legal party from 20 December 1969, so no separate party-leader or head-of-government row (A.3; D3 a)', '乌干达人民大会；'
    '1966年2月24日（WorldStatesmen；英文维基作3月4日）起任国家元首，1966年4月15日起任行政总统，至1971年1月25日政变；作为乌干达人民大会主席，自1969年12月20日起领导唯一合法政党，故不另列党领导人或政府首脑（A.3；D3 a）',
    PRES, alt_name_en='Apollo Milton Obote', alt_name_zh='阿波罗·米尔顿·奥博特')
chk(UGA, 'R021785', 1971, 1979, CT, 'Military; military head of state from the coup of 25 January 1971, President from 12 March 1971 (field marshal, president for life from 1976), to '
    'the fall of Kampala (11 April 1979; WorldStatesmen 13 April); head of the military government and its Defence Council (A.3 military)', '军人；自1971年1月25日政变起任军事国家元首，'
    '1971年3月12日起称总统（陆军元帅，1976年起终身总统），至坎帕拉陷落（1979年4月11日；WorldStatesmen作4月13日）；军政府及其国防委员会之首脑（A.3军政）', PRES, alt_name_en='Idi Amin Dada', alt_name_zh='伊迪·阿明·达达')
chk(UGA, 'R021786', 1979, 1979, CT, 'UNLF; president proclaimed by the UNLF, 13 April – 20 June 1979 (68 days), removed by the National Consultative Council (gov.provisional, A.3)',
    '乌干达民族解放阵线；由该阵线宣布之总统，1979年4月13日—6月20日（68日），为全国协商委员会罢免（临时政府，A.3）', PRES, alt_name_en='Yusufu Lule', alt_name_zh='优素福·卢莱')
chk(UGA, 'R021787', 1979, 1980, CT, 'UNLF; president appointed by the National Consultative Council, 20 June 1979 – 12 May 1980, deposed by the Military Commission (gov.provisional, A.3)',
    '乌干达民族解放阵线；由全国协商委员会任命之总统，1979年6月20日—1980年5月12日，为军事委员会废黜（临时政府，A.3）', PRES)
chk(UGA, 'R021788', 1980, 1980, CT, 'UPC (UNLF); chairman of the Military Commission of the UNLF, which deposed Binaisa (10–12 May 1980) and held power to Obote\'s inauguration (15 '
    'December 1980); he acted as president for ten days (12–22 May), after which a Presidential Commission of three (Saulo Musoke, Polycarp Nyamuchoncho, Yoweri '
    'Hunter Wacha-Olwol) exercised the president\'s functions under the Military Commission: entered as effective ruler for the Commission\'s rule (A.3 any type; '
    'his ten days as president alone would be under a month); the Presidential Commission, a collective, is not entered', '乌干达人民大会（乌干达民族解放阵线）；该阵线军事委员会主席，'
    '委员会废黜比奈萨（1980年5月10—12日）并掌权至奥博特就职（1980年12月15日）；其代行总统十日（5月12—22日），此后由三人总统委员会（萨乌洛·穆索凯、波利卡普·尼亚穆琼乔、约韦里·亨特·瓦查—奥尔沃尔）'
    '在军事委员会之下行使总统职权：按委员会掌权期间作为实际统治者录入（A.3任何政体；其单独任总统之十日不足一月）；总统委员会为集体，不录', 'title.chairman_of_the_military_commission_uganda',
    role='effective_ruler', name_en='Paulo Muwanga')
chk(UGA, 'R021789', 1980, 1985, CT, 'UPC; executive president 15 December 1980 (WorldStatesmen; enwiki 17 December) – 27 July 1985, deposed; the prime minister Otema Allimadi '
    '(18 December 1980 – 27 July 1985) served under the executive president and is not entered (A.3 presidential)', '乌干达人民大会；行政总统，1980年12月15日（WorldStatesmen；英文维基作17日）—'
    '1985年7月27日，被废黜；总理奥特马·阿利马迪（1980年12月18日—1985年7月27日）从属于行政总统，不录（A.3总统制）', PRES, alt_name_en='Apollo Milton Obote', alt_name_zh='阿波罗·米尔顿·奥博特')
chk(UGA, 'R021790', 1985, 1986, CT, 'Military; chairman of the Military Council and head of state 29 July 1985 – 26 January 1986 (A.3 military); Bazilio Olara-Okello\'s two days '
    '(27–29 July) and the prime ministers Muwanga (24 days) and Waligo are not entered', '军人；军事委员会主席兼国家元首，1985年7月29日—1986年1月26日（A.3军政）；巴齐利奥·奥拉拉—奥凯洛之两日'
    '（7月27—29日）及总理穆万加（24日）与瓦利戈不录', 'title.chairman_of_the_military_council', name_en='Tito Okello', alt_name_en='Tito Okello Lutwa', alt_name_zh='蒂托·奥凯洛·卢特瓦')
chk(UGA, 'R021791', 1986, '', CT, 'NRM; president from the NRA\'s capture of Kampala (26 January 1986; sworn in 29 January), chairman of the National Resistance Council in the interim '
    'government (gov.provisional to 1995, D4 a); elected 1996 and 2001 without party campaigns and 2006–2026 in multiparty elections; sworn in for a seventh term on '
    '12 May 2026; the prime ministers after 1995 serve under the executive president and are not entered (A.3 presidential)', '全国抵抗运动；自全国抵抗军攻占坎帕拉（1986年1月26日；1月29日宣誓）起任总统，'
    '临时政府中兼全国抵抗委员会主席（至1995年为临时政府，D4 a）；1996与2001年于无政党竞选中当选，2006—2026年于多党选举中当选；2026年5月12日宣誓开始第七任期；1995年后之总理从属于行政总统，不录（A.3总统制）',
    PRES, ep=YR, alt_name_en='Yoweri Kaguta Museveni', alt_name_zh='约韦里·卡古塔·穆塞韦尼')
TPU = ('NRM; prime minister of the interim government (gov.provisional, A.3; entered as for the transitional prime ministers of Ethiopia and Madagascar, S330–S331)',
       '全国抵抗运动；临时政府总理（临时政府，A.3；比照埃塞俄比亚与马达加斯加之过渡期总理录入，S330—S331）')
add(UGA, 'Samson Kisekka', '萨姆森·基塞卡', 1986, 1991, CT, TPU[0] + '; 30 January 1986 – 22 January 1991', TPU[1] + '；1986年1月30日—1991年1月22日', PM, role=HG)
add(UGA, 'George Cosmas Adyebo', '乔治·科斯马斯·阿迪耶博', 1991, 1994, CT, TPU[0] + '; 22 January 1991 – 18 November 1994', TPU[1] + '；1991年1月22日—1994年11月18日', PM, role=HG)
add(UGA, 'Kintu Musoke', '金图·穆索凯', 1994, 1995, CT, TPU[0] + '; 18 November 1994 (in office to 5 April 1999), the row cut at the constitution of 8 October 1995, after which the '
    'prime minister serves under the executive president', TPU[1] + '；1994年11月18日（在职至1999年4月5日），本行截至1995年10月8日宪法，此后总理从属于行政总统', PM, role=HG)

# --- Tanganyika (realm): enwiki against WorldStatesmen (A.3 Commonwealth realm)
chk(TR, 'R021571', 1961, 1962, CT, 'Queen of Tanganyika (so styled from 12 January 1962), 9 December 1961 – 9 December 1962', '坦噶尼喀女王（1962年1月12日起如此称呼），1961年12月9日—1962年12月9日', QU, role='monarch')
chk(TR, 'R021572', 1961, 1962, CT, 'Governor-General 9 December 1961 – 9 December 1962; governor of the trust territory from 15 July 1958', '总督，1961年12月9日—1962年12月9日；1958年7月15日起任托管领土总督',
    GG, role=GGR)
chk(TR, 'R021573', 1961, 1962, CT, 'TANU; prime minister from 1 May 1961 (chief minister from 2 September 1960), the row from independence to his resignation (22 January 1962)',
    '坦噶尼喀非洲民族联盟；1961年5月1日起任总理（1960年9月2日起任首席部长），本行自独立至其辞职（1962年1月22日）', PM, role=HG)
chk(TR, 'R021574', 1962, 1962, CT, 'TANU; prime minister 22 January – 9 December 1962, when the office was abolished', '坦噶尼喀非洲民族联盟；总理，1962年1月22日—12月9日，此职是日废除', PM, role=HG,
    alt_name_en='Rashidi Mfaume Kawawa', alt_name_zh='拉希迪·姆法乌梅·卡瓦瓦')
# --- the Republic of Tanganyika
chk(TGR, 'R021622', 1962, 1964, CT, 'TANU; executive president 9 December 1962 – 26 April 1964 (the union), head of state and government (A.3 presidential); Kawawa vice-president',
    '坦噶尼喀非洲民族联盟；行政总统，1962年12月9日—1964年4月26日（合并），兼国家元首与政府首脑（A.3总统制）；卡瓦瓦任副总统', PRES, alt_name_en='Julius Kambarage Nyerere', alt_name_zh='朱利叶斯·坎巴拉吉·尼雷尔')

# --- the United Republic of Tanzania: enwiki against WorldStatesmen; the one-party state with party leaders and heads of government (A.3; D5 a), presidential after 1992
chk(TZA, 'R021813', 1964, 1985, CT, 'TANU, CCM from 1977; President of the United Republic from the union (26 April 1964) to 5 November 1985 (re-elected 1965–1980 in single-candidate '
    'votes); his party chairmanship is a separate row because it outlasted his presidency (to 1990)', '坦噶尼喀非洲民族联盟，1977年起革命党；自合并（1964年4月26日）起任联合共和国总统，至1985年11月5日'
    '（1965—1980年于单一候选人投票中连任）；其党主席另列一行，因其任期长于总统任期（至1990年）', PRES, alt_name_en='Julius Kambarage Nyerere', alt_name_zh='朱利叶斯·坎巴拉吉·尼雷尔')
chk(TZA, 'R021814', 1985, 1995, CT, 'CCM; president 5 November 1985 – 23 November 1995; chairman of the CCM from 1990 (next rows)', '革命党；总统，1985年11月5日—1995年11月23日；1990年起任革命党主席（见下）', PRES,
    alt_name_en='Ali Hassan Mwinyi', alt_name_zh='阿里·哈桑·姆维尼')
chk(TZA, 'R021815', 1995, 2005, CT, 'CCM; president 23 November 1995 – 21 December 2005, elected in the first multiparty elections (A.3 presidential: the prime ministers not entered)',
    '革命党；总统，1995年11月23日—2005年12月21日，于首次多党选举中当选（A.3总统制：总理不录）', PRES)
chk(TZA, 'R021816', 2005, 2015, CT, 'CCM; president 21 December 2005 – 5 November 2015', '革命党；总统，2005年12月21日—2015年11月5日', PRES)
chk(TZA, 'R021817', 2015, 2021, CT, 'CCM; president 5 November 2015 – 17 March 2021, died in office', '革命党；总统，2015年11月5日—2021年3月17日，卒于任上', PRES)
chk(TZA, 'R021818', 2021, '', CT, 'CCM; vice-president, president from 19 March 2021 (WorldStatesmen 17 March, Magufuli\'s death); re-elected on 29 October 2025 with the main opposition '
    'barred, sworn in on 3 November 2025; Prime Minister Mwigulu Nchemba from 13 November 2025 serves under the president, not entered', '革命党；副总统，2021年3月19日起任总统（WorldStatesmen作3月17日，'
    '即马古富力卒日）；2025年10月29日在主要反对党被禁下连任，2025年11月3日宣誓；2025年11月13日起之总理姆维古卢·恩琴巴从属于总统，不录', PRES, ep=YR)
OPT = ('the one-party state (A.3; D5 a)', '一党制国家（A.3；D5 a）')
add(TZA, 'Julius Nyerere', '朱利叶斯·尼雷尔', 1965, 1977, CT, 'President of TANU from its founding (7 July 1954), entered from the one-party interim constitution (July 1965) to the merger '
    'into the CCM (5 February 1977); party leader of ' + OPT[0] + '; the Afro-Shirazi Party ruled Zanzibar beside it (Karume, then Jumbe)', '自坦噶尼喀非洲民族联盟成立（1954年7月7日）起任主席，'
    '自一党制临时宪法（1965年7月）录入至并入革命党（1977年2月5日）；' + OPT[1] + '之党领导人；桑给巴尔另由非洲设拉子党执政（卡鲁米，后为琼布）', 'title.president_of_tanu', sp=YR, role=PL,
    alt_name_en='Julius Kambarage Nyerere', alt_name_zh='朱利叶斯·坎巴拉吉·尼雷尔')
add(TZA, 'Julius Nyerere', '朱利叶斯·尼雷尔', 1977, 1990, CT, 'Chairman of the CCM from its founding (5 February 1977) to 1990, five years beyond his presidency: party leader of '
    + OPT[0] + ' beside President Mwinyi in 1985–1990', '自革命党成立（1977年2月5日）起任主席至1990年，长于其总统任期五年：' + OPT[1] + '之党领导人，1985—1990年与姆维尼总统并立', 'title.chairman_of_ccm',
    ep=YR, role=PL, alt_name_en='Julius Kambarage Nyerere', alt_name_zh='朱利叶斯·坎巴拉吉·尼雷尔')
add(TZA, 'Ali Hassan Mwinyi', '阿里·哈桑·姆维尼', 1990, 1992, CT, 'Chairman of the CCM from 1990 (to 1996), the row cut at the multiparty amendments (1 July 1992): party leader of '
    + OPT[0], '1990年起任革命党主席（至1996年），本行截至多党修宪（1992年7月1日）：' + OPT[1] + '之党领导人', 'title.chairman_of_ccm', sp=YR, role=PL)
OPM = ('head of government of the one-party state (A.3; D5 a); the prime minister was "subordinated to the president" and led government business in the National Assembly',
       '一党制国家之政府首脑（A.3；D5 a）；总理“从属于总统”，于国民议会领导政府事务')
for en, zh, s, e, nen, nzh, ext in [
        ('Rashidi Kawawa', '拉希迪·卡瓦瓦', 1972, 1977, '17 February 1972 – 13 February 1977 (the office restored)', '1972年2月17日—1977年2月13日（此职恢复）', dict(alt_name_en='Rashidi Mfaume Kawawa', alt_name_zh='拉希迪·姆法乌梅·卡瓦瓦')),
        ('Edward Sokoine', '爱德华·索科伊内', 1977, 1980, '13 February 1977 – 7 November 1980 (first time)', '1977年2月13日—1980年11月7日（第一次）', dict(alt_name_en='Edward Moringe Sokoine', alt_name_zh='爱德华·莫林格·索科伊内')),
        ('Cleopa Msuya', '克利奥帕·姆苏亚', 1980, 1983, '7 November 1980 – 24 February 1983 (first time)', '1980年11月7日—1983年2月24日（第一次）', dict(alt_name_en='Cleopa David Msuya', alt_name_zh='克利奥帕·戴维·姆苏亚')),
        ('Edward Sokoine', '爱德华·索科伊内', 1983, 1984, '24 February 1983 – 12 April 1984 (second time), killed in a car crash', '1983年2月24日—1984年4月12日（第二次），死于车祸', dict(alt_name_en='Edward Moringe Sokoine', alt_name_zh='爱德华·莫林格·索科伊内')),
        ('Salim Ahmed Salim', '萨利姆·艾哈迈德·萨利姆', 1984, 1985, '24 April 1984 – 5 November 1985', '1984年4月24日—1985年11月5日', {}),
        ('Joseph Warioba', '约瑟夫·瓦廖巴', 1985, 1990, '5 November 1985 – 9 November 1990', '1985年11月5日—1990年11月9日', dict(alt_name_en='Joseph Sinde Warioba', alt_name_zh='约瑟夫·辛德·瓦廖巴')),
        ('John Malecela', '约翰·马莱切拉', 1990, 1992, '9 November 1990 (in office to 7 December 1994), the row cut at the multiparty amendments (1 July 1992)', '1990年11月9日（在职至1994年12月7日），本行截至多党修宪（1992年7月1日）', dict(alt_name_en='John Samuel Malecela', alt_name_zh='约翰·塞缪尔·马莱切拉'))]:
    add(TZA, en, zh, s, e, CT, OPM[0] + '; ' + nen, OPM[1] + '；' + nzh, PM, role=HG, **ext)

# --- Rwenzururu: WorldStatesmen ("Rwenzururu") against enwiki (D6 a); monarch and regents (A.3 monarchy)
add(RWZ, 'Isaya Mukirania', '伊萨亚·穆基拉尼亚', 1962, 1966, CT, 'Omusinga with the reign name Kibanzanga I, from the proclamation (30 June 1962) to his death (2 September 1966); a teacher, '
    'leader of the Bakonzo–Baamba movement', '奥穆辛加，王号基班赞加一世，自宣布建国（1962年6月30日）至其卒（1966年9月2日）；教师，巴孔佐—巴安巴运动领袖', 'title.omusinga', role='monarch',
    alt_name_en='Kibanzanga I', alt_name_zh='基班赞加一世')
add(RWZ, 'Charles Wesley Mumbere', '查尔斯·韦斯利·蒙贝雷', 1966, 1982, CT, 'Omusinga with the reign names Kibanzanga II Irema-Ngoma I, son of Isaya Mukirania, from his father\'s death (2 '
    'September 1966; crowned 19 October 1966, aged fourteen) to the settlement (15 August 1982); restored as a recognised cultural king in 2007–2009', '奥穆辛加，王号基班赞加二世·伊雷马—恩戈马一世，'
    '伊萨亚·穆基拉尼亚之子，自其父卒（1966年9月2日；1966年10月19日加冕，时年十四）至和解（1982年8月15日）；2007—2009年复位为获承认之文化国王', 'title.omusinga', role='monarch',
    alt_name_en='Irema-Ngoma I', alt_name_zh='伊雷马—恩戈马一世')
add(RWZ, 'Yohana Mwambalha Muhindo', '约哈纳·姆瓦姆巴尔哈·穆欣多', 1966, 1969, PB, 'Regent for the young Mumbere from 2 September 1966 until his death (1969); WorldStatesmen only, so probable',
    '自1966年9月2日起为年幼之蒙贝雷摄政，至其卒（1969年）；仅见于WorldStatesmen，故作可能', 'title.regent_shezheng', ep=YR, role='regent')
add(RWZ, 'Christine Mukirania', '克里斯蒂娜·穆基拉尼亚', 1966, 1972, PB, 'Regent for her son Mumbere, widow of Isaya Mukirania, 2 September 1966 – 1972; WorldStatesmen only, so probable',
    '为其子蒙贝雷摄政，伊萨亚·穆基拉尼亚之遗孀，1966年9月2日—1972年；仅见于WorldStatesmen，故作可能', 'title.regent_shezheng', ep=YR, role='regent')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {KR: (1963, 1964, XA, XA), KEN: (1964, '', XA, ''), UR: (1962, 1963, XA, XA), UGA: (1963, '', XA, ''), TR: (1961, 1962, XA, XA),
         TGR: (1962, 1964, XA, XA), TZA: (1964, '', XA, ''), RWZ: (1962, 1982, XA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
# Kenya
for pid_ in (KR, KEN):
    AS(pid_, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
    AS(pid_, 'language', 'lang.swahili', 'official', 'Swahili, the national language (official with English under the constitution of 2010)', '斯瓦希里语，国语（依2010年宪法与英语同为官方语言）', PB)
    AS(pid_, 'ethnic_group', 'eth.kikuyu', 'minor', 'Kikuyu, the largest people (about 17%)', '基库尤人，最大民族（约17%）', PB)
    AS(pid_, 'ethnic_group', 'eth.luhya', 'minor', 'Luhya (about 14%)', '卢希亚人（约14%）', PB)
    AS(pid_, 'ethnic_group', 'eth.kalenjin', 'minor', 'Kalenjin (about 13%); Moi and Ruto are Kalenjin', '卡伦金人（约13%）；莫伊与鲁托为卡伦金人', PB)
    AS(pid_, 'ethnic_group', 'eth.luo', 'minor', 'Luo (about 11%)', '卢奥人（约11%）', PB)
    AS(pid_, 'ethnic_group', 'eth.kamba', 'minor', 'Kamba (about 10%)', '坎巴人（约10%）', PB)
    AS(pid_, 'religion', 'rel.protestantism', 'majority', 'Protestant and other non-Catholic churches (about half the population)', '新教及其他非天主教会（约占人口之半）', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Catholics (about a fifth)', '天主教徒（约五分之一）', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'minor', 'Sunni Muslims, chiefly on the coast and in the north-east (about 11%)', '逊尼派穆斯林，主要在沿海与东北部（约11%）', PB)
    AS(pid_, 'capital', 'place.nairobi', 'seat', 'Nairobi', '内罗毕', CT)
A(KR, 'government_type', 'gov.mon.realm', '', 1963, 1964, 'A Commonwealth realm: Elizabeth II represented by a governor-general, the prime minister answerable to parliament', '英联邦王国：伊丽莎白二世由总督代表，总理对议会负责', cert=CT, sp=XA, ep=XA)
A(KEN, 'government_type', 'gov.rep.presidential', '', 1964, 1982, 'An executive president, head of state and government; KANU the sole party in fact from October 1969 (D2 a)', '行政总统兼国家元首与政府首脑；1969年10月起肯尼亚非洲民族联盟事实上为唯一政党（D2 a）', cert=PB, sp=XA)
A(KEN, 'government_type', 'gov.party', '', 1982, 1991, 'KANU the only legal party by section 2A of the constitution (June 1982 – December 1991)', '依宪法第2A条，肯尼亚非洲民族联盟为唯一合法政党（1982年6月—1991年12月）', cert=CT)
A(KEN, 'government_type', 'gov.rep.presidential', '', 1991, 2008, 'Multiparty presidential republic from the repeal of section 2A', '废除第2A条后之多党总统制共和国', cert=CT)
A(KEN, 'government_type', 'gov.rep.semi_presidential', '', 2008, 2013, 'Premier-presidential: the prime minister of the National Accord could be removed only by a no-confidence vote of the '
  'National Assembly, not by the president (A.3; S309 D1 dismissal test; D1 a) (the National Accord and Reconciliation Act, s. 4)', '总理—总统制：《国家协议》之总理仅能由国民议会不信任投票罢免，总统不得免职'
  '（A.3；S309 D1免职标准；D1 a）（《国家协议与和解法》第4条）', cert=PB)
A(KEN, 'government_type', 'gov.rep.presidential', '', 2013, '', 'The constitution of 2010: an executive president without a prime minister, with devolved counties', '2010年宪法：不设总理之行政总统，诸郡分权', cert=CT)
# Uganda
for pid_ in (UR, UGA):
    AS(pid_, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
    AS(pid_, 'language', 'lang.luganda', 'major', 'Luganda, the most widely spoken language as first or second language', '卢干达语，作为第一或第二语言使用最广', PB)
    AS(pid_, 'ethnic_group', 'eth.baganda', 'minor', 'Baganda, the largest people (about 16%)', '巴干达人，最大民族（约16%）', PB)
    AS(pid_, 'ethnic_group', 'eth.banyankole', 'minor', 'Banyankole (about 10%)', '巴尼安科莱人（约10%）', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Catholics (about 40%)', '天主教徒（约40%）', PB)
    AS(pid_, 'religion', 'rel.anglicanism', 'major', 'The Church of Uganda (Anglican, about a third)', '乌干达教会（圣公会，约三分之一）', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'minor', 'Sunni Muslims (about 14%)', '逊尼派穆斯林（约14%）', PB)
    AS(pid_, 'capital', 'place.kampala', 'seat', 'Kampala', '坎帕拉', CT)
A(UGA, 'language', 'lang.swahili', 'official', 2005, '', 'Swahili, the second official language from the constitutional amendment of 2005', '斯瓦希里语，自2005年修宪起为第二官方语言', cert=PB)
A(UR, 'government_type', 'gov.mon.realm', '', 1962, 1963, 'A Commonwealth realm with federal kingdoms: Elizabeth II represented by a governor-general, the prime minister answerable to parliament',
  '设联邦诸王国之英联邦王国：伊丽莎白二世由总督代表，总理对议会负责', cert=CT, sp=XA, ep=XA)
A(UGA, 'government_type', 'gov.rep.parliamentary', '', 1963, 1966, 'A parliamentary federation: the Kabaka of Buganda as president elected by the National Assembly, the prime minister answerable to it',
  '议会制联邦：布干达卡巴卡为国民议会选出之总统，总理对议会负责', cert=CT, sp=XA)
A(UGA, 'government_type', 'gov.rep.presidential', '', 1966, 1969, 'Obote\'s executive presidency (the interim constitution of April 1966 and the republican constitution of 1967)',
  '奥博特之行政总统制（1966年4月临时宪法与1967年共和宪法）', cert=CT)
A(UGA, 'government_type', 'gov.party', '', 1969, 1971, 'The UPC the only legal party after the ban of 20 December 1969 (D3 a)', '1969年12月20日取缔反对党后乌干达人民大会为唯一合法政党（D3 a）', cert=PB)
A(UGA, 'government_type', 'gov.military', '', 1971, 1979, 'Amin\'s military government ruling by decree through the Defence Council', '阿明之军政府，经国防委员会以法令统治', cert=CT)
A(UGA, 'government_type', 'gov.provisional', '', 1979, 1980, 'The UNLF\'s interim governments and the Military Commission under the Tanzanian occupation', '坦桑尼亚占领下乌干达民族解放阵线之临时政府与军事委员会', cert=CT)
A(UGA, 'government_type', 'gov.rep.presidential', '', 1980, 1985, 'Obote\'s second executive presidency under the restored constitution of 1967, with the UPC dominant', '依恢复之1967年宪法之奥博特第二行政总统制，乌干达人民大会居主导', cert=CT)
A(UGA, 'government_type', 'gov.military', '', 1985, 1986, 'The Military Council of the Okellos, the constitution suspended', '奥凯洛之军事委员会，宪法中止', cert=CT)
A(UGA, 'government_type', 'gov.provisional', '', 1986, 1995, 'The NRM\'s interim government under Legal Notice No. 1 of 1986, party activity suspended (D4 a)', '依1986年第1号法律公告之全国抵抗运动临时政府，中止政党活动（D4 a）', cert=PB)
A(UGA, 'government_type', 'gov.rep.presidential', '', 1995, '', 'The constitution of 1995: an executive president; the "movement" system without party campaigns to 2005, multiparty from the '
  'referendum of 28 July 2005 (D4 a)', '1995年宪法：行政总统；至2005年为不经政党竞选之“运动”制度，2005年7月28日公投后为多党制（D4 a）', cert=PB)
# Tanganyika and Tanzania
for pid_ in (TR, TGR, TZA):
    AS(pid_, 'language', 'lang.swahili', 'official', 'Swahili, the national language and the language of government', '斯瓦希里语，国语与政府语言', CT)
    AS(pid_, 'language', 'lang.english', 'official', 'English, official (courts, higher education)', '英语，官方语言（法院、高等教育）', CT)
    AS(pid_, 'ethnic_group', 'eth.sukuma', 'minor', 'Sukuma, the largest of some 120 peoples (about 16%)', '苏库马人，约120个民族中最大者（约16%）', PB)
    AS(pid_, 'religion', 'rel.christianity', 'majority', 'Christians (Catholic, Lutheran and Anglican; about 60%)', '基督徒（天主教、路德宗与圣公会；约60%）', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'major', 'Sunni Muslims (about a third; almost all of Zanzibar)', '逊尼派穆斯林（约三分之一；桑给巴尔几乎全体）', PB)
for pid_ in (TR, TGR):
    AS(pid_, 'capital', 'place.dar_es_salaam', 'seat', 'Dar es Salaam', '达累斯萨拉姆', CT)
A(TZA, 'capital', 'place.dar_es_salaam', 'seat', 1964, 1996, 'Dar es Salaam, the seat of government until parliament moved to Dodoma (1996); the main city and the seat of many ministries after',
  '达累斯萨拉姆，政府驻地至议会迁往多多马（1996年）；此后仍为最大城市与多数部委驻地', cert=CT, sp=XA)
A(TZA, 'capital', 'place.dodoma', 'official', 1996, '', 'Dodoma, the capital designated in 1973, seat of parliament from 1996 and of the presidency and ministries from 2016–2019', '多多马，1973年定为首都，1996年起为议会驻地，2016—2019年起总统府与各部迁驻', cert=PB, primary=F)
A(TR, 'government_type', 'gov.mon.realm', '', 1961, 1962, 'A Commonwealth realm: Elizabeth II represented by a governor-general, the prime minister answerable to parliament', '英联邦王国：伊丽莎白二世由总督代表，总理对议会负责', cert=CT, sp=XA, ep=XA)
A(TGR, 'government_type', 'gov.rep.presidential', '', 1962, 1964, 'An executive president, head of state and government (constitution of 1962), TANU dominant', '行政总统兼国家元首与政府首脑（1962年宪法），坦噶尼喀非洲民族联盟居主导', cert=CT, sp=XA, ep=XA)
A(TZA, 'government_type', 'gov.rep.presidential', '', 1964, 1965, 'An executive president under the Articles of Union, TANU and the ASP the parties of the two parts', '《联合条款》下之行政总统，坦噶尼喀非洲民族联盟与非洲设拉子党分属两部分', cert=CT, sp=XA)
A(TZA, 'government_type', 'gov.party', '', 1965, 1992, 'The one-party state of the interim constitution of 1965 (TANU and the ASP) and of the CCM from 1977, to the amendments of 1 July 1992 (D5 a)',
  '1965年临时宪法（坦噶尼喀非洲民族联盟与非洲设拉子党）及1977年起革命党之一党制国家，至1992年7月1日修宪（D5 a）', cert=CT)
A(TZA, 'government_type', 'gov.rep.presidential', '', 1992, '', 'Multiparty presidential republic; the president is head of state and government, the prime minister his leader of government business; '
  'the CCM dominant', '多党总统制共和国；总统兼国家元首与政府首脑，总理为其议会政府事务领导人；革命党居主导', cert=CT)
# Rwenzururu
AS(RWZ, 'language', 'lang.konjo', 'predominant', 'Lhukonzo, the language of the Bakonzo', '卢孔佐语，巴孔佐人之语言', CT)
AS(RWZ, 'ethnic_group', 'eth.konjo', 'majority', 'Bakonzo of the Rwenzori highlands', '鲁文佐里高地之巴孔佐人', CT)
AS(RWZ, 'ethnic_group', 'eth.amba', 'minor', 'Baamba of Bwamba, west of the range', '山脉以西布万巴之巴安巴人', PB)
AS(RWZ, 'religion', 'rel.christianity', 'majority', 'Christians (Anglican and Catholic missions); Isaya Mukirania was a mission-trained teacher', '基督徒（圣公会与天主教会）；伊萨亚·穆基拉尼亚为教会培养之教师', PB)
AS(RWZ, 'religion', 'rel.african_traditional', 'minor', 'The Konzo ancestral and mountain cults (the spirit Kitasamba of the Rwenzori)', '孔佐人之祖先与山神崇拜（鲁文佐里山之神基塔桑巴）', PB)
AS(RWZ, 'government_type', 'gov.mon', '', 'The omusinga with a government of ministers and a prime minister (omulerembera) from 1965, regents during the minority of Mumbere',
   '奥穆辛加，1965年起设大臣政府与首相（奥穆莱伦贝拉），蒙贝雷年幼时由摄政辅政', PB)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KEN, 'official', 'Jamhuri ya Kenya', '肯尼亚共和国（斯瓦希里语）', 1964, '', 'The Swahili official name', '斯瓦希里语正式名称'),
        (UGA, 'official', 'Sovereign State of Uganda', '乌干达主权国', 1963, 1966, 'The style from 9 October 1963 to 15 April 1966 (WorldStatesmen)', '1963年10月9日至1966年4月15日之称号（WorldStatesmen）'),
        (TZA, 'official', 'United Republic of Tanganyika and Zanzibar', '坦噶尼喀和桑给巴尔联合共和国', 1964, 1964, 'The name from the union (26 April) to 29 October 1964', '自合并（4月26日）至1964年10月29日之名称'),
        (TZA, 'official', 'Jamhuri ya Muungano wa Tanzania', '坦桑尼亚联合共和国（斯瓦希里语）', 1964, '', 'The Swahili official name', '斯瓦希里语正式名称'),
        (RWZ, 'official', 'Obusinga bwa Rwenzururu', '鲁文祖鲁鲁王国（孔佐语）', 1962, 1982, 'The kingdom\'s name in Lhukonzo', '王国之卢孔佐语名称'),
        (RWZ, 'alternative', 'Rwenzururu', '鲁文祖鲁鲁', 1962, 1982, 'The movement\'s and the region\'s name ("the land of snow")', '运动与地区之名（“雪之地”）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
UNP = lambda c, y: (f'UN estimate for {y} (enwiki "Demographics of {c}")', f'联合国{y}年估计（英文维基“{c}人口”）')
UNI = lambda c, y, a, b: (f'interpolated for {y} between the UN estimates for {a} and {b} (enwiki "Demographics of {c}")', f'按联合国{a}与{b}年估计插值至{y}年（英文维基“{c}人口”）')
def M(a, ay, aen, azh, ac, p, py, pen, pzh, pm='published', pc=PB):
    return (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc)
KA = ('enwiki "Kenya": 580,367 km²; Cliopatria\'s "Republic of Kenya" 584.8', '英文维基“Kenya”：580,367平方公里；Cliopatria“Republic of Kenya”为584.8')
UA = ('enwiki "Uganda": 241,038 km² with the lakes; Cliopatria\'s "Republic of Uganda" 210.0–210.3', '英文维基“Uganda”：连湖泊241,038平方公里；Cliopatria“Republic of Uganda”为210.0—210.3')
TA = ('enwiki "Tanzania": 947,303 km² with the lakes; Cliopatria\'s "Tanzania" 882.8–887.7', '英文维基“Tanzania”：连湖泊947,303平方公里；Cliopatria“Tanzania”为882.8—887.7')
TGA = ('Tanzania (947,303 km²) less Zanzibar and Pemba (about 2,650 km²)', '坦桑尼亚（947,303平方公里）减去桑给巴尔岛与奔巴岛（约2,650平方公里）')
TGP = lambda tot, y: (f'UN estimate for Tanzania in {y} ({tot:g} million, enwiki "Demographics of Tanzania") less about 0.33 million for Zanzibar (census of 1963, WorldStatesmen)',
                      f'联合国{y}年坦桑尼亚估计（{tot:g}百万，英文维基“坦桑尼亚人口”）减去桑给巴尔约0.33百万（1963年人口普查，WorldStatesmen）')
RA = ('rough estimate: the Rwenzori highlands of the later Kasese and Bundibugyo districts above the plains held by Uganda; no usable Cliopatria layer',
      '粗略估计：后来卡塞塞与本迪布焦两区乌干达所据平原以上之鲁文佐里高地；Cliopatria无可用图层')
RP = ('rough estimate of the Bakonzo and Baamba of the highlands (no separate census)', '高地巴孔佐人与巴安巴人之粗略估计（无单独人口普查）')
MEAS = {
    KR: [M(580.367, 1963, *KA, CT, 8.526, 1963, *UNP('Kenya', 1963))],
    KEN: [M(580.367, 1970, *KA, CT, 11.256, 1970, *UNP('Kenya', 1970)), M(580.367, 1980, *KA, CT, 15.894, 1980, *UNP('Kenya', 1980)),
          M(580.367, 1985, *KA, CT, 19.099, 1985, *UNP('Kenya', 1985)), M(580.367, 1995, *KA, CT, 26.512, 1995, *UNP('Kenya', 1995)),
          M(580.367, 2005, *KA, CT, 35.314, 2005, *UNP('Kenya', 2005)), M(580.367, 2010, *KA, CT, 40.95, 2010, *UNP('Kenya', 2010)),
          M(580.367, 2019, *KA, CT, 47.564296, 2019, 'census of 2019 (enwiki "Kenya")', '2019年人口普查（英文维基“Kenya”）', 'census', CT),
          M(580.367, 2023, *KA, CT, 55.339, 2023, *UNP('Kenya', 2023))],
    UR: [M(241.038, 1962, *UA, CT, 7.278, 1962, *UNI('Uganda', 1962, 1960, 1965), 'derived')],
    UGA: [M(241.038, 1965, *UA, CT, 8.014, 1965, *UNP('Uganda', 1965)), M(241.038, 1968, *UA, CT, 8.873, 1968, *UNI('Uganda', 1968, 1965, 1970), 'derived'),
          M(241.038, 1970, *UA, CT, 9.446, 1970, *UNP('Uganda', 1970)), M(241.038, 1975, *UA, CT, 10.827, 1975, *UNP('Uganda', 1975)),
          M(241.038, 1980, *UA, CT, 12.548, 1980, *UNP('Uganda', 1980)), M(241.038, 1985, *UA, CT, 14.631, 1985, *UNP('Uganda', 1985)),
          M(241.038, 1986, *UA, CT, 15.182, 1986, *UNI('Uganda', 1986, 1985, 1990), 'derived'), M(241.038, 1990, *UA, CT, 17.384, 1990, *UNP('Uganda', 1990)),
          M(241.038, 2000, *UA, CT, 23.758, 2000, *UNP('Uganda', 2000)),
          M(241.038, 2024, *UA, CT, 45.905417, 2024, 'census of 2024 (enwiki "Uganda")', '2024年人口普查（英文维基“Uganda”）', 'census', CT)],
    TR: [M(944.65, 1962, *TGA, PB, 10.3, 1962, *TGP(10.645, 1962), 'derived')],
    TGR: [M(944.65, 1963, *TGA, PB, 10.6, 1963, *TGP(10.96, 1963), 'derived')],
    TZA: [M(947.303, 1965, *TA, CT, 11.631, 1965, *UNP('Tanzania', 1965)), M(947.303, 1970, *TA, CT, 13.618, 1970, *UNP('Tanzania', 1970)),
          M(947.303, 1980, *TA, CT, 19.298, 1980, *UNP('Tanzania', 1980)), M(947.303, 1990, *TA, CT, 26.206, 1990, *UNP('Tanzania', 1990)),
          M(947.303, 1994, *TA, CT, 29.598, 1994, *UNP('Tanzania', 1994)), M(947.303, 2000, *TA, CT, 34.464, 2000, *UNP('Tanzania', 2000)),
          M(947.303, 2010, *TA, CT, 45.111, 2010, *UNP('Tanzania', 2010)), M(947.303, 2020, *TA, CT, 61.705, 2020, *UNP('Tanzania', 2020)),
          M(947.303, 2022, *TA, CT, 61.74112, 2022, 'census of 2022 (enwiki "Tanzania")', '2022年人口普查（英文维基“Tanzania”）', 'census', CT)],
    RWZ: [M(3, 1964, *RA, DP, 0.2, 1964, *RP, 'estimate', DP), M(3, 1970, *RA, DP, 0.25, 1970, *RP, 'estimate', DP), M(3, 1980, *RA, DP, 0.3, 1980, *RP, 'estimate', DP)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        am = 'estimate' if ac == DP else ('derived' if aen == TGA[0] else 'published')
        MS(sid, a, ay, am, SRC[pid_], ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)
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
# Kenya
ev('Independence of Kenya', '肯尼亚独立', 'evt.independence', 1963, 1963, [(KR, 'party', ST_), (UK, 'party', '')],
   'Kenya became independent on 12 December 1963 as a Commonwealth realm, with Jomo Kenyatta as prime minister; the Sultan of Zanzibar\'s coastal strip passed to it the same day.',
   '1963年12月12日肯尼亚作为英联邦王国独立，乔莫·肯雅塔任总理；桑给巴尔苏丹之沿海地带同日划归肯尼亚。', X2(SRC[KR], WSK))
ev('Proclamation of the Republic of Kenya', '肯尼亚共和国宣告成立', 'evt.constitution', 1964, 1964, [(KR, 'affected', EN_), (KEN, 'party', ST_)],
   'On 12 December 1964 Kenya became a republic within the Commonwealth; parliament elected Kenyatta its first president and the office of prime minister was abolished.',
   '1964年12月12日肯尼亚成为英联邦内之共和国；议会选举肯雅塔为首任总统，总理之职废除。', SRC[KEN])
ev('Ban of the Kenya People\'s Union', '取缔肯尼亚人民联盟', 'evt.reform', 1969, 1969, [(KEN, 'party', '')],
   'After Tom Mboya\'s murder and the shootings at Kisumu, the government banned Oginga Odinga\'s KPU (30 October 1969) and detained its leaders; no opposition party was formed again until 1991.',
   '汤姆·姆博亚遇害与基苏木枪击事件后，政府取缔奥金加·奥廷加之肯尼亚人民联盟（1969年10月30日）并拘押其领导人；至1991年再未组建反对党。', SRC[KEN])
ev('Kenyan one-party amendment of 1982', '1982年肯尼亚一党制修宪', 'evt.constitution', 1982, 1982, [(KEN, 'party', PH_)],
   'On 9 June 1982 the National Assembly inserted section 2A into the constitution, making KANU the only legal party.',
   '1982年6月9日国民议会于宪法中增入第2A条，使肯尼亚非洲民族联盟成为唯一合法政党。', SRC[KEN])
ev('1982 Kenyan coup attempt', '1982年肯尼亚政变未遂', 'evt.coup', 1982, 1982, [(KEN, 'party', '')],
   'Air force ranks seized the radio station in Nairobi on 1 August 1982; loyal army units put the attempt down within hours, about 200 people were killed and the air force was disbanded.',
   '1982年8月1日空军士兵占领内罗毕电台；效忠之陆军部队数小时内平定之，约200人死亡，空军遭解散。', SRC[KEN])
ev('Repeal of section 2A of the Kenyan constitution', '废除肯尼亚宪法第2A条', 'evt.constitution', 1991, 1991, [(KEN, 'party', PH_)],
   'Under domestic pressure and the donors\' suspension of aid, parliament repealed the one-party section in December 1991 (assent 20 December); multiparty elections followed in December 1992.',
   '在国内压力与援助国暂停援助之下，议会于1991年12月废除一党制条款（12月20日签署）；1992年12月举行多党选举。', SRC[KEN])
ev('Kenyan general election of 2002', '2002年肯尼亚大选', 'evt.election', 2002, 2002, [(KEN, 'party', '')],
   'In the election of 27 December 2002 Mwai Kibaki\'s National Rainbow Coalition defeated KANU\'s Uhuru Kenyatta, ending KANU\'s rule since independence.',
   '在2002年12月27日之选举中，姆瓦伊·齐贝吉之全国彩虹联盟击败肯尼亚非洲民族联盟之乌胡鲁·肯雅塔，结束该党自独立以来之统治。', SRC[KEN])
ev('2007–2008 Kenyan crisis', '2007—2008年肯尼亚危机', 'evt.civil_war', 2007, 2008, [(KEN, 'affected', '')],
   'After the disputed presidential election of 27 December 2007, violence between supporters of Kibaki and Raila Odinga killed over a thousand people and displaced hundreds of thousands until Kofi Annan\'s mediation.',
   '2007年12月27日有争议之总统选举后，齐贝吉与拉伊拉·奥廷加支持者间之暴力致千余人死亡、数十万人流离，至科菲·安南调停止。', SRC[KEN])
ev('National Accord of 2008', '2008年《国家协议》', 'evt.treaty', 2008, 2008, [(KEN, 'party', PH_)],
   'Kibaki and Odinga signed the National Accord on 28 February 2008; the National Accord and Reconciliation Act (20 March) created the prime minister\'s office, and the coalition cabinet was sworn in on 17 April 2008.',
   '齐贝吉与奥廷加于2008年2月28日签署《国家协议》；《国家协议与和解法》（3月20日）设总理之职，联合内阁于2008年4月17日宣誓就职。', X2(SRC[KEN], KEX))
ev('Constitution of Kenya (2010)', '肯尼亚宪法（2010年）', 'evt.constitution', 2010, 2010, [(KEN, 'party', '')],
   'Approved by 69% in the referendum of 4 August 2010 and promulgated on 27 August 2010, the constitution devolved power to 47 counties and abolished the prime minister\'s office from the election of 2013.',
   '2010年8月4日公投以69%通过，2010年8月27日颁布，宪法向47个郡分权，并自2013年选举起废除总理之职。', SRC[KEN])
ev('Kenyan general election of 2013', '2013年肯尼亚大选', 'evt.election', 2013, 2013, [(KEN, 'party', '')],
   'The first election under the constitution of 2010 (4 March 2013) made Uhuru Kenyatta president; he was inaugurated on 9 April 2013 and the grand coalition ended.',
   '2010年宪法下之首次选举（2013年3月4日）使乌胡鲁·肯雅塔当选总统；其于2013年4月9日就职，大联合政府结束。', SRC[KEN])
ev('Annulment of the 2017 Kenyan presidential election', '2017年肯尼亚总统选举被宣告无效', 'evt.election', 2017, 2017, [(KEN, 'party', '')],
   'On 1 September 2017 the Supreme Court annulled the presidential election of 8 August for irregularities, the first such ruling in Africa; Kenyatta won the re-run of 26 October, boycotted by Odinga.',
   '2017年9月1日最高法院以违规为由宣告8月8日总统选举无效，为非洲首例；肯雅塔赢得10月26日之重选，奥廷加抵制。', SRC[KEN])
ev('2024 Kenya Finance Bill protests', '2024年肯尼亚财政法案抗议', 'evt.revolt', 2024, 2024, [(KEN, 'affected', '')],
   'Youth-led protests against the tax increases of the Finance Bill culminated in the storming of parliament (25 June 2024); dozens were killed and Ruto withdrew the bill and dismissed his cabinet.',
   '青年主导之抗议反对财政法案加税，以冲击议会（2024年6月25日）为高潮；数十人遇害，鲁托撤回法案并解散内阁。', SRC[KEN], start_precision=YR, end_precision=YR)
# Uganda
ev('Independence of Uganda', '乌干达独立', 'evt.independence', 1962, 1962, [(UR, 'party', ST_), (UK, 'party', '')],
   'Uganda became independent on 9 October 1962 as a Commonwealth realm, with Buganda and the other kingdoms as federal states and Milton Obote as prime minister.',
   '1962年10月9日乌干达作为英联邦王国独立，布干达与其他王国为联邦成员，米尔顿·奥博特任总理。', SRC[UR])
ev('Uganda\'s change to an elected head of state (1963)', '乌干达改设选举产生之国家元首（1963年）', 'evt.constitution', 1963, 1963, [(UR, 'affected', EN_), (UGA, 'party', ST_)],
   'A constitutional amendment replaced the queen and the governor-general with a president elected by the National Assembly; Mutesa II, the Kabaka of Buganda, took office on 9 October 1963.',
   '修宪以国民议会选出之总统取代女王与总督；布干达卡巴卡穆特萨二世于1963年10月9日就职。', SRC[UGA])
ev('Mengo Crisis', '门戈危机', 'evt.coup', 1966, 1966, [(UGA, 'party', PH_)],
   'Obote arrested five ministers (22 February 1966), suspended President Mutesa and the constitution (24 February), made himself executive president under an interim constitution (15 April) and '
   'had Idi Amin storm the Kabaka\'s palace at Mengo (24 May 1966); Mutesa fled into exile.', '奥博特逮捕五名部长（1966年2月22日），中止穆特萨总统职权与宪法（2月24日），依临时宪法自任行政总统（4月15日），'
   '并命伊迪·阿明攻打门戈之卡巴卡宫殿（1966年5月24日）；穆特萨流亡。', SRC[UGA])
ev('Constitution of Uganda (1967)', '乌干达宪法（1967年）', 'evt.constitution', 1967, 1967, [(UGA, 'party', '')],
   'The republican constitution in force from 8 September 1967 abolished the kingdoms of Buganda, Bunyoro, Tooro and Ankole and the federal structure.',
   '1967年9月8日施行之共和宪法废除布干达、布尼奥罗、托罗与安科莱诸王国及联邦结构。', SRC[UGA])
ev('Ban of the Ugandan opposition parties (1969)', '乌干达取缔反对党（1969年）', 'evt.reform', 1969, 1969, [(UGA, 'party', PH_)],
   'After the attempt on Obote\'s life on 19 December 1969, the government declared a state of emergency and banned the opposition parties (20 December), leaving the UPC the only party.',
   '1969年12月19日奥博特遇刺未遂后，政府宣布紧急状态并取缔反对党（12月20日），乌干达人民大会成为唯一政党。', X2(SRC[UGA], UGX))
ev('1971 Ugandan coup d\'état', '1971年乌干达政变', 'evt.coup', 1971, 1971, [(UGA, 'party', '')],
   'While Obote was at the Commonwealth conference in Singapore, the army under Idi Amin seized power on 25 January 1971.',
   '奥博特出席新加坡英联邦会议期间，伊迪·阿明率军于1971年1月25日夺权。', SRC[UGA])
ev('Expulsion of Asians from Uganda', '乌干达驱逐亚裔', 'evt.mass_atrocity', 1972, 1972, [(UGA, 'party', '')],
   'Amin ordered the expulsion of the Asian minority in August 1972; some 80,000 people of South Asian origin left within ninety days and their businesses were seized.',
   '阿明于1972年8月下令驱逐亚裔少数族群；约八万南亚裔人士于九十日内离境，其产业被没收。', SRC[UGA])
ev('Uganda–Tanzania War', '乌干达—坦桑尼亚战争', 'evt.war', 1978, 1979, [(UGA, 'party', PH_), (TZA, 'party', ''), (RWZ, 'affected', PH_)],
   'Amin\'s invasion of the Kagera salient (October 1978) was answered by the Tanzanian army and Ugandan exiles, who took Kampala on 11 April 1979 and drove Amin into exile.',
   '阿明入侵卡盖拉突出部（1978年10月）遭坦桑尼亚军队与乌干达流亡者反击，后者于1979年4月11日攻占坎帕拉，阿明流亡。', X2(SRC[UGA], SRC[TZA]))
ev('Ugandan Military Commission\'s takeover (1980)', '乌干达军事委员会接管（1980年）', 'evt.coup', 1980, 1980, [(UGA, 'party', '')],
   'The Military Commission of the UNLF under Paulo Muwanga deposed President Binaisa on 10–12 May 1980 and ruled through a Presidential Commission until the December election.',
   '保罗·穆万加领导之乌干达民族解放阵线军事委员会于1980年5月10—12日废黜比奈萨总统，并经总统委员会统治至12月选举。', X2(SRC[UGA], UGX))
ev('Ugandan general election of 1980', '1980年乌干达大选', 'evt.election', 1980, 1980, [(UGA, 'party', '')],
   'The UPC won the disputed election of 10 December 1980 and Obote was inaugurated on 15 December; Museveni went to the bush and began the war of the NRA (February 1981).',
   '乌干达人民大会赢得1980年12月10日有争议之选举，奥博特于12月15日就职；穆塞韦尼进入丛林，展开全国抵抗军之战争（1981年2月）。', X2(SRC[UGA], UGX))
ev('Ugandan Bush War', '乌干达丛林战争', 'evt.civil_war', 1981, 1986, [(UGA, 'party', '')],
   'The guerrilla war of Museveni\'s National Resistance Army against the governments of Obote and the Okellos, chiefly in the Luweero Triangle, where the army\'s campaigns killed tens of thousands.',
   '穆塞韦尼之全国抵抗军对奥博特及奥凯洛政府之游击战，主要在卢韦罗三角区，政府军之征讨致数万人死亡。', SRC[UGA], start_precision=YR, end_precision=YR)
ev('1985 Ugandan coup d\'état', '1985年乌干达政变', 'evt.coup', 1985, 1985, [(UGA, 'party', '')],
   'Acholi officers under Bazilio Olara-Okello overthrew Obote on 27 July 1985; General Tito Okello headed the Military Council from 29 July.',
   '巴齐利奥·奥拉拉—奥凯洛率阿乔利军官于1985年7月27日推翻奥博特；蒂托·奥凯洛将军自7月29日起领导军事委员会。', SRC[UGA])
ev('NRA capture of Kampala (1986)', '全国抵抗军攻占坎帕拉（1986年）', 'evt.revolution', 1986, 1986, [(UGA, 'party', '')],
   'Breaking the Nairobi agreement, the NRA took Kampala on 26 January 1986; Yoweri Museveni was sworn in as president on 29 January.',
   '全国抵抗军撕毁内罗毕协议，于1986年1月26日攻占坎帕拉；约韦里·穆塞韦尼于1月29日宣誓就任总统。', X2(SRC[UGA], UGX))
ev('Constitution of Uganda (1995)', '乌干达宪法（1995年）', 'evt.constitution', 1995, 1995, [(UGA, 'party', PH_)],
   'Adopted by the Constituent Assembly on 22 September 1995 and in force on 8 October, the constitution kept the "movement" system of no-party elections pending a referendum.',
   '制宪会议于1995年9月22日通过、10月8日施行之宪法，在公投前保留无党派选举之“运动”制度。', X2(SRC[UGA], UGX))
ev('Ugandan multiparty referendum of 2005', '2005年乌干达多党制公投', 'evt.election', 2005, 2005, [(UGA, 'party', PH_)],
   'On 28 July 2005, 92.5% of the voters approved a return to multiparty politics; parliament had removed the presidential term limits earlier the same year.',
   '2005年7月28日，92.5%之选民赞成恢复多党政治；议会同年稍早取消总统任期限制。', X2(SRC[UGA], UGX))
ev('Ugandan general election of 2026', '2026年乌干达大选', 'evt.election', 2026, 2026, [(UGA, 'party', '')],
   'In the election of 15 January 2026, held under an internet shutdown with mass arrests of opposition supporters, Museveni was declared the winner with 71.65%; he was sworn in for a seventh term on 12 May 2026.',
   '在断网并大规模逮捕反对派支持者之下举行之2026年1月15日选举中，穆塞韦尼以71.65%被宣布获胜；其于2026年5月12日宣誓开始第七任期。', X2(SRC[UGA], UGX))
# Tanganyika and Tanzania
ev('Independence of Tanganyika', '坦噶尼喀独立', 'evt.independence', 1961, 1961, [(TR, 'party', ST_), (UK, 'party', '')],
   'The UN trust territory became independent as Tanganyika on 9 December 1961, a Commonwealth realm with Julius Nyerere as prime minister.',
   '联合国托管领土于1961年12月9日以坦噶尼喀之名独立，为英联邦王国，朱利叶斯·尼雷尔任总理。', SRC[TR])
ev('Proclamation of the Republic of Tanganyika', '坦噶尼喀共和国宣告成立', 'evt.constitution', 1962, 1962, [(TR, 'affected', EN_), (TGR, 'party', ST_)],
   'Tanganyika became a republic within the Commonwealth on 9 December 1962, with Nyerere, elected in November, as executive president.',
   '坦噶尼喀于1962年12月9日成为英联邦内之共和国，11月当选之尼雷尔任行政总统。', SRC[TGR])
ev('Tanganyika army mutiny of 1964', '1964年坦噶尼喀军队哗变', 'evt.revolt', 1964, 1964, [(TGR, 'affected', '')],
   'Soldiers of the Tanganyika Rifles mutinied on 20 January 1964 for pay and the removal of British officers; at Nyerere\'s request British commandos put the mutiny down (25 January).',
   '坦噶尼喀步枪团士兵于1964年1月20日为军饷与撤换英国军官而哗变；应尼雷尔之请英国突击队平定之（1月25日）。', SRC[TGR])
ev('Union of Tanganyika and Zanzibar', '坦噶尼喀与桑给巴尔合并', 'evt.unification', 1964, 1964, [(TGR, 'affected', EN_), (TZA, 'party', ST_)],
   'Nyerere and Abeid Karume signed the Articles of Union, in force on 26 April 1964, forming the United Republic of Tanganyika and Zanzibar, renamed Tanzania on 29 October 1964.',
   '尼雷尔与阿贝德·卡鲁米签署《联合条款》，1964年4月26日生效，组成坦噶尼喀和桑给巴尔联合共和国，1964年10月29日改称坦桑尼亚。', SRC[TZA])
ev('Interim Constitution of Tanzania (1965)', '坦桑尼亚临时宪法（1965年）', 'evt.constitution', 1965, 1965, [(TZA, 'party', PH_)],
   'The interim constitution of July 1965 made Tanzania a one-party state, with TANU on the mainland and the Afro-Shirazi Party in Zanzibar; the September election allowed only their candidates.',
   '1965年7月之临时宪法使坦桑尼亚成为一党制国家，大陆为坦噶尼喀非洲民族联盟，桑给巴尔为非洲设拉子党；9月选举仅许其候选人参选。', X2(SRC[TZA], TZX))
ev('Arusha Declaration', '《阿鲁沙宣言》', 'evt.reform', 1967, 1967, [(TZA, 'party', '')],
   'TANU\'s declaration of 5 February 1967 on socialism and self-reliance (ujamaa), followed by the nationalisation of banks and major firms and by villagisation.',
   '坦噶尼喀非洲民族联盟1967年2月5日关于社会主义与自力更生（乌贾马）之宣言，随后银行与大企业国有化并推行村庄化。', SRC[TZA])
ev('Founding of Chama Cha Mapinduzi', '革命党成立', 'evt.reform', 1977, 1977, [(TZA, 'party', PH_)],
   'TANU and the Afro-Shirazi Party merged on 5 February 1977 as the Chama Cha Mapinduzi, the only legal party of the whole union, under Nyerere\'s chairmanship; a permanent constitution followed in April 1977.',
   '坦噶尼喀非洲民族联盟与非洲设拉子党于1977年2月5日合并为革命党，成为全联合共和国唯一合法政党，由尼雷尔任主席；1977年4月颁布永久宪法。', SRC[TZA])
ev('Retirement of Julius Nyerere', '朱利叶斯·尼雷尔退休', 'evt.succession', 1985, 1985, [(TZA, 'party', '')],
   'Nyerere stepped down as president and Ali Hassan Mwinyi was inaugurated on 5 November 1985; Nyerere kept the chairmanship of the CCM until 1990.',
   '尼雷尔卸任总统，阿里·哈桑·姆维尼于1985年11月5日就职；尼雷尔保留革命党主席至1990年。', SRC[TZA])
ev('Tanzanian multiparty amendment of 1992', '1992年坦桑尼亚多党制修宪', 'evt.constitution', 1992, 1992, [(TZA, 'party', PH_)],
   'After the Nyalali commission, the National Assembly amended the constitution and the parties law, in force on 1 July 1992, to allow more than one party.',
   '经尼亚拉利委员会建议，国民议会修改宪法与政党法，1992年7月1日施行，允许多党。', SRC[TZA])
ev('Tanzanian general election of 1995', '1995年坦桑尼亚大选', 'evt.election', 1995, 1995, [(TZA, 'party', '')],
   'The first multiparty elections (29 October 1995) were won by the CCM and its candidate Benjamin Mkapa, inaugurated on 23 November 1995.',
   '首次多党选举（1995年10月29日）由革命党及其候选人本杰明·姆卡帕获胜，其于1995年11月23日就职。', SRC[TZA])
ev('Death of John Magufuli', '约翰·马古富力之死', 'evt.succession', 2021, 2021, [(TZA, 'party', '')],
   'President Magufuli died on 17 March 2021 after weeks out of public view; Vice-President Samia Suluhu Hassan was sworn in on 19 March, the first woman president.',
   '马古富力总统于2021年3月17日去世，此前数周未公开露面；副总统萨米娅·苏卢胡·哈桑于3月19日宣誓就职，为首位女总统。', SRC[TZA])
ev('Tanzanian general election of 2025', '2025年坦桑尼亚大选', 'evt.election', 2025, 2025, [(TZA, 'party', '')],
   'With Chadema and ACT barred, Samia Suluhu Hassan was declared re-elected in the election of 29 October 2025; security forces killed hundreds of protesters, and she was sworn in on 3 November 2025.',
   '在民主发展党与变革透明联盟被禁之下，萨米娅·苏卢胡·哈桑于2025年10月29日选举中被宣布连任；安全部队杀害数百名抗议者，其于2025年11月3日宣誓就职。', X2(SRC[TZA], TZX))
# Rwenzururu
ev('Rwenzururu declaration of independence', '鲁文祖鲁鲁宣布独立', 'evt.independence', 1962, 1962, [(RWZ, 'party', ST_), (UR, 'affected', '')],
   'On 30 June 1962 the Rwenzururu movement declared the Bakonzo and Baamba of the Rwenzori independent of Tooro as the Kingdom of Rwenzururu under Isaya Mukirania, and in November 1962 independent of Uganda.',
   '1962年6月30日鲁文祖鲁鲁运动宣布鲁文佐里之巴孔佐人与巴安巴人脱离托罗独立，建鲁文祖鲁鲁王国，以伊萨亚·穆基拉尼亚为王，1962年11月又宣布脱离乌干达独立。', RWSRC)
ev('Rwenzururu war of 1963–1964', '1963—1964年鲁文祖鲁鲁战争', 'evt.war', 1963, 1964, [(RWZ, 'party', ''), (UGA, 'party', '')],
   'Fighting between the Rwenzururu guerrillas and Tooro\'s forces brought massacres of Konjo and Amba in the valleys; the Ugandan army intervened and drove the movement into the high mountains.',
   '鲁文祖鲁鲁游击队与托罗武装之战致河谷中孔乔人与安巴人遭屠杀；乌干达军队介入，将运动驱入高山。', RWSRC, start_precision=YR, end_precision=YR)
ev('Rwenzururu settlement of 1982', '1982年鲁文祖鲁鲁和解', 'evt.treaty', 1982, 1982, [(RWZ, 'party', EN_), (UGA, 'party', '')],
   'Negotiated through Amon Bazira, the settlement with Obote\'s government (15 August 1982) ended the secession in exchange for local autonomy, posts for Bakonzo and Baamba, vehicles and scholarships.',
   '经阿蒙·巴齐拉斡旋，与奥博特政府之和解（1982年8月15日）以地方自治、巴孔佐人与巴安巴人之职位、车辆与奖学金为交换，结束分离。', RWSRC)
# existing events linked: none (no earlier event concerns these polities)

# ------------------------------------------------------------------ 9. records: none new (Rwenzururu passes, D6 a; the colonies and the insurgents are in X1409 and X1411)
XS = []

# ------------------------------------------------------------------ 10. relations: Rwenzururu split from Uganda (above); the successions of the seven are in the data

# ------------------------------------------------------------------ 11. administrations (W10)
ADS = X2(W, KEW, WSK)
AD = []
for nm, nz, typ, s_, e_, sp, ep, ids, nat, cc, q, cert, nen, nzh in [
        ('Imperial British East Africa Company territory (1888–1895)', '帝国英属东非公司领地（1888—1895年）', 'colony', 1888, 1895, XA, XA, UK, '', 'KEN', '', CT,
         'W10 (S332; S322 C064): the chartered company\'s administration of the coastal strip leased from the Sultan of Zanzibar (agreement of 24 May 1887, effective 15 October '
         '1888) and of the interior under its royal charter (3 September 1888), with Mombasa as its seat, the caravan route to Uganda and Lugard\'s treaty with Buganda (1890; '
         'A0750), until the company surrendered its charter and the East Africa Protectorate was proclaimed (1 July 1895).',
         'W10（S332；S322 C064）：特许公司对向桑给巴尔苏丹租借之沿海地带（1887年5月24日协议，1888年10月15日生效）及依皇家特许状（1888年9月3日）对内陆之治理，以蒙巴萨为驻地，通往乌干达之商路及'
         '卢加德与布干达之约（1890年；A0750），至公司交还特许状、宣布东非保护地（1895年7月1日）。'),
        ('East Africa Protectorate (1895–1920)', '东非保护地（1895—1920年）', 'protectorate', 1895, 1920, XA, XA, UK, '', 'KEN', 'Q876185', CT,
         'W10 (S332; S322 C064): the British protectorate proclaimed on 1 July 1895 over the IBEAC\'s territory, under commissioners and from 1907 governors, with the Uganda '
         'Railway (1896–1901), the Eastern Province of Uganda added (1 April 1902), the White Highlands settled and Nairobi the capital (1905), until it became the Colony and '
         'Protectorate of Kenya (23 July 1920).', 'W10（S332；S322 C064）：1895年7月1日于帝国英属东非公司领地上宣布之英国保护地，由专员、1907年起由总督治理，修建乌干达铁路（1896—1901年），'
         '并入乌干达东部省（1902年4月1日），白人高地移民与以内罗毕为首府（1905年），至改为肯尼亚殖民地与保护地（1920年7月23日）。'),
        ('Kenya Colony and Protectorate (1920–1963)', '肯尼亚殖民地与保护地（1920—1963年）', 'colony', 1920, 1963, XA, XA, UK, '', 'KEN', 'Q2538511', CT,
         'W10 (S332; S322 C064): the inland Colony of Kenya annexed on 23 July 1920 and the ten-mile coastal Protectorate of Kenya still under the Sultan of Zanzibar\'s '
         'sovereignty, governed together; Jubaland ceded to Italy (1924), the settler politics of the White Highlands, the Mau Mau rising and the emergency (1952–1959), '
         'self-government (1 June 1963), until independence (12 December 1963).', 'W10（S332；S322 C064）：1920年7月23日兼并之内陆肯尼亚殖民地与仍属桑给巴尔苏丹主权之十英里沿海肯尼亚保护地合并治理；'
         '朱巴兰割予意大利（1924年），白人高地之移民政治，茅茅起义与紧急状态（1952—1959年），自治（1963年6月1日），至独立（1963年12月12日）。')]:
    AD.append(d.add_administration(name_en=nm, name_zh=nz, type=typ, start=s_, end=e_, start_precision=sp, end_precision=ep, admin_polity_ids=ids,
                                   native_polity_id=nat, present_day_codes=cc, wikidata=q, certainty=cert, source=ADS, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 11b. Cliopatria crosswalk (v0.21, cloned 2026-11-30)
for pid_, name, rel_, q, nen, nzh in [
        (KR, 'Republic of Kenya', 'part', 'Q114', 'The single snapshot 1963–2024 (584.8 thousand km²) starts with the realm; this polity is 1963–1964', '单一快照1963—2024年（584.8千平方公里）始于王国时期；本政体为1963—1964年'),
        (KEN, 'Republic of Kenya', 'part', 'Q114', 'The snapshot 1963–2024 (584.8) includes the realm year; this polity is from 1964 (date_check: start −1)', '快照1963—2024年（584.8）含王国之一年；本政体自1964年起（date_check：起始−1）'),
        (UGA, 'Republic of Uganda', 'same', 'Q1036', 'Snapshots 1963–1972 (210.0), 1973–1995 (210.3), 1996–2024 (210.0); nothing for the realm of 1962–1963', '快照1963—1972年（210.0）、1973—1995年（210.3）、1996—2024年（210.0）；1962—1963年王国时期无图层'),
        (TR, 'Tanzania', 'part', 'Q924', 'The 1961–1962 snapshot (882.8) is the realm; the layer runs on through the republic and the union', '1961—1962年快照（882.8）即王国时期；图层延续至共和国与合并后'),
        (TGR, 'Tanzania', 'part', 'Q924', 'The 1963–1966 snapshot (882.8) covers the republic and the first union years', '1963—1966年快照（882.8）涵盖共和国与合并初年'),
        (TZA, 'Tanzania', 'part', 'Q924', 'Snapshots 1963–2024 (882.8–887.7) from Tanganyika\'s republic; "People\'s Republic of Zanzibar" (1963–1966, 4.3) is drawn separately to 1966 (date_check)',
         '快照1963—2024年（882.8—887.7）始于坦噶尼喀共和国；“桑给巴尔人民共和国”（1963—1966年，4.3）单独绘至1966年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11c. flags (§7c): the national flags (Commons files checked through the Commons API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (KR, 1963, 1964, 'Flag of Kenya.svg', 'Flag of Kenya', '肯尼亚国旗', CT, 'Black, red and green with white fimbriations and a Maasai shield and spears, adopted on 12 December 1963 (enwiki), after KANU\'s flag',
         '黑红绿三色加白边与马赛盾矛，1963年12月12日采用（英文维基），源于肯尼亚非洲民族联盟之旗'),
        (KEN, 1964, '', 'Flag of Kenya.svg', 'Flag of Kenya', '肯尼亚国旗', CT, 'The flag of 1963, kept', '沿用1963年之国旗'),
        (UR, 1962, 1963, 'Flag of Uganda.svg', 'Flag of Uganda', '乌干达国旗', CT, 'Black, yellow and red stripes with the grey crowned crane, adopted on 9 October 1962 (enwiki)', '黑黄红条纹加灰冠鹤，1962年10月9日采用（英文维基）'),
        (UGA, 1963, '', 'Flag of Uganda.svg', 'Flag of Uganda', '乌干达国旗', CT, 'The flag of 1962, kept', '沿用1962年之国旗'),
        (TR, 1961, 1962, 'Flag of Tanganyika (1961–1964).svg', 'Flag of Tanganyika', '坦噶尼喀国旗', CT, 'Green with a black horizontal band edged in yellow, adopted at independence (enwiki "Flag of Tanzania")',
         '绿底加黄边黑色横带，独立时采用（英文维基“Flag of Tanzania”）'),
        (TGR, 1962, 1964, 'Flag of Tanganyika (1961–1964).svg', 'Flag of Tanganyika', '坦噶尼喀国旗', CT, 'The flag of 1961, kept to the union', '沿用1961年之国旗至合并'),
        (TZA, 1964, '', 'Flag of Tanzania.svg', 'Flag of Tanzania', '坦桑尼亚国旗', CT, 'Green and blue divided by a yellow-edged black diagonal, "adopted in 1964 to replace the individual flags of Tanganyika and Zanzibar" (enwiki; 30 June 1964)',
         '绿蓝二色以黄边黑色斜带分隔，“1964年采用以取代坦噶尼喀与桑给巴尔各自之国旗”（英文维基；1964年6月30日）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
REP = g('D', 'Mass repression and killings.', '大规模镇压与杀戮。')
WAR = g('D', 'Civil war and insurgencies.', '内战与叛乱。')
KMIL = g('C', 'Small army; British defence ties.', '小规模军队；与英国之防务联系。')
RT = {
  KR: [CC(g('C', 'Settler farms and coffee; land transfers.', '移民农场与咖啡；土地转让。'), g('C', 'British-backed army; Shifta war began.', '英国支持之军队；希夫塔战争开始。'), OR, OR,
          g('C', 'Realm with a KANU government.', '肯尼亚非洲民族联盟执政之王国。'), POOR)],
  KEN: [CC(g('B', 'Steady growth; Africanised farming and tourism.', '稳定增长；农业非洲化与旅游业。'), KMIL, OR, OR, g('C', 'Presidential rule; opposition banned in 1969.', '总统统治；1969年取缔反对党。'), POOR),
        CC(g('C', 'Coffee boom then oil shock.', '咖啡繁荣继以石油冲击。'), KMIL, OR, OR, g('C', 'Moi consolidates power.', '莫伊巩固权力。'), POOR),
        CC(g('D', 'Stagnation and corruption.', '停滞与腐败。'), g('D', 'Air force coup attempt.', '空军政变未遂。'), OR, OR, g('D', 'One-party state; detentions.', '一党制国家；拘押。'), POOR),
        CC(g('D', 'Aid cuts and Goldenberg scandal.', '援助削减与金堡丑闻。'), KMIL, OR, OR, g('C', 'Multiparty elections under Moi.', '莫伊治下之多党选举。'), g('D', 'Ethnic clashes in the Rift Valley.', '裂谷省族群冲突。')),
        CC(g('B', 'Recovery; free primary education.', '复苏；免费初等教育。'), KMIL, OR, OR, g('D', 'Election crisis of 2007.', '2007年选举危机。'), g('D', 'Post-election killings and displacement.', '选举后之杀戮与流离。')),
        CC(g('B', 'Growth; mobile money.', '增长；移动支付。'), g('C', 'Intervened in Somalia (2011).', '出兵索马里（2011年）。'), OR, g('B', 'M-Pesa mobile banking spreads.', 'M-Pesa移动银行普及。'),
           g('B', 'New constitution with devolution.', '分权之新宪法。'), POOR),
        CC(g('B', 'Infrastructure and services growth.', '基础设施与服务业增长。'), g('C', 'Fought al-Shabaab; Westgate and Garissa attacks.', '对青年党作战；西门与加里萨袭击。'), OR, g('B', 'Regional tech and mobile hub.', '区域科技与移动通信中心。'),
           g('C', 'Devolved government; election annulled.', '分权政府；选举被宣告无效。'), POOR),
        CC(g('C', 'Debt pressure and tax protests.', '债务压力与税收抗议。'), g('C', 'Led the Haiti mission.', '领导海地维和任务。'), OR, g('B', 'Regional tech and mobile hub.', '区域科技与移动通信中心。'),
           g('C', 'Elected government; protests repressed.', '民选政府；镇压抗议。'), POOR)],
  UR: [CC(g('C', 'Coffee and cotton exports.', '咖啡与棉花出口。'), g('D', 'Small army of the protectorate.', '保护地遗留之小规模军队。'), OR, OR, g('C', 'Federal realm with kingdoms.', '设诸王国之联邦王国。'), POOR)],
  UGA: [CC(g('C', 'Coffee and cotton exports.', '咖啡与棉花出口。'), g('D', 'Small army; mutiny of 1964.', '小规模军队；1964年哗变。'), OR, OR, g('C', 'Parliamentary federation.', '议会制联邦。'), POOR),
        CC(g('C', 'Coffee exports; state controls.', '咖啡出口；国家管制。'), g('C', 'Army used against Buganda.', '军队用以对付布干达。'), OR, OR, g('D', 'Executive presidency by force.', '以武力建立行政总统制。'), POOR),
        CC(g('C', 'Nationalisation decree.', '国有化法令。'), OR, OR, OR, g('D', 'One-party emergency rule.', '一党制紧急统治。'), POOR),
        CC(g('D', 'Collapse after the Asians\' expulsion.', '驱逐亚裔后经济崩溃。'), g('D', 'Defeated by Tanzania.', '为坦桑尼亚所败。'), OR, OR, g('D', 'Personalised military terror.', '个人化之军事恐怖统治。'), REP),
        CC(g('D', 'Ruined economy; looting.', '经济残破；劫掠。'), g('D', 'Depended on Tanzanian troops.', '依赖坦桑尼亚军队。'), OR, OR, g('D', 'Unstable transitional regimes.', '不稳定之过渡政权。'), POOR),
        CC(g('D', 'IMF recovery undone by war.', '国际货币基金组织之复苏为战争所毁。'), g('D', 'Lost the Bush War.', '于丛林战争中失利。'), OR, OR, g('D', 'Rigged election; army abuses.', '操纵选举；军队暴行。'), REP),
        CC(g('D', 'Economic collapse.', '经济崩溃。'), g('D', 'Defeated by the NRA.', '为全国抵抗军所败。'), OR, OR, g('D', 'Military council.', '军事委员会。'), WAR),
        CC(g('C', 'Reconstruction and liberalisation.', '重建与自由化。'), g('C', 'Won the war; LRA insurgency in the north.', '赢得战争；北方圣灵抵抗军叛乱。'), OR, OR, g('C', 'Interim no-party government.', '临时无党派政府。'), g('D', 'AIDS epidemic and war in the north.', '艾滋病流行与北方战争。')),
        CC(g('B', 'Rapid growth and reforms.', '高速增长与改革。'), g('B', 'Major force in the Congo wars.', '刚果战争中之主要力量。'), OR, OR, g('C', 'No-party movement system.', '无党派之运动制度。'), g('D', 'LRA war and displacement in Acholi.', '阿乔利之圣灵抵抗军战争与流离。')),
        CC(g('C', 'Growth; Lake Albert oil.', '增长；艾伯特湖石油。'), g('B', 'Led AMISOM in Somalia.', '领导非盟驻索马里特派团。'), OR, OR, g('D', 'Dominant-party rule; repressed elections.', '一党独大；压制选举。'), POOR)],
  TR: [CC(g('D', 'Poor agrarian economy; sisal.', '贫穷之农业经济；剑麻。'), g('D', 'Small army under British officers.', '英国军官统率之小规模军队。'), OR, OR, g('C', 'Realm with a TANU government.', '坦噶尼喀非洲民族联盟执政之王国。'), POOR)],
  TGR: [CC(g('D', 'Poor agrarian economy; sisal.', '贫穷之农业经济；剑麻。'), g('D', 'Army mutiny of 1964.', '1964年军队哗变。'), OR, OR, g('C', 'Presidential rule; TANU dominant.', '总统统治；坦噶尼喀非洲民族联盟居主导。'), POOR)],
  TZA: [CC(g('D', 'Poor agrarian economy.', '贫穷之农业经济。'), OR, OR, OR, g('C', 'Union under the Articles of Union.', '《联合条款》下之联合。'), POOR),
        CC(g('D', 'Ujamaa villagisation; nationalisations.', '乌贾马村庄化；国有化。'), OR, g('B', 'Swahili as national language; literacy.', '以斯瓦希里语为国语；扫盲。'), OR, g('C', 'One-party state; stable.', '一党制国家；稳定。'), POOR),
        CC(g('D', 'Economic crisis and shortages.', '经济危机与短缺。'), g('B', 'Conquered Uganda and toppled Amin.', '征服乌干达，推翻阿明。'), g('B', 'Swahili as national language; literacy.', '以斯瓦希里语为国语；扫盲。'), OR, g('C', 'One-party state; stable.', '一党制国家；稳定。'), POOR),
        CC(g('C', 'IMF recovery programme.', '国际货币基金组织恢复计划。'), OR, OR, OR, g('C', 'One-party state; dual leadership.', '一党制国家；双重领导。'), POOR),
        CC(g('C', 'Liberalisation.', '自由化。'), OR, OR, OR, g('C', 'Transition to multiparty politics.', '向多党政治过渡。'), POOR),
        CC(g('C', 'Privatisation and debt relief.', '私有化与债务减免。'), OR, OR, OR, g('C', 'Dominant-party republic; Zanzibar violence.', '一党独大之共和国；桑给巴尔暴力。'), POOR),
        CC(g('B', 'Steady growth; gas finds.', '稳定增长；天然气发现。'), OR, OR, OR, g('C', 'Dominant-party republic.', '一党独大之共和国。'), POOR),
        CC(g('B', 'Growth; infrastructure drive.', '增长；基础设施建设。'), OR, OR, OR, g('D', 'Rallies banned; media closed.', '禁止集会；关闭媒体。'), POOR),
        CC(g('B', 'Growth; ports and railway.', '增长；港口与铁路。'), OR, OR, OR, g('D', 'Opposition barred; protesters killed.', '禁止反对党；杀害抗议者。'), POOR)],
  RWZ: [CC(g('D', 'Mountain subsistence farming.', '山区自给农业。'), g('D', 'Guerrillas driven into the mountains.', '游击队被逐入高山。'), OR, OR, g('C', 'King and council in the mountains.', '山中之国王与议事会。'), REP),
        CC(g('D', 'Mountain subsistence farming.', '山区自给农业。'), g('D', 'Spears and few guns.', '长矛与少量枪支。'), OR, OR, g('C', 'Regency for a boy king.', '为少年国王摄政。'), POOR),
        CC(g('D', 'Taxes on the lowlands.', '向低地征税。'), g('C', 'Armed with captured weapons.', '以缴获武器武装。'), OR, OR, g('C', 'Negotiated its own settlement.', '自行谈判和解。'), POOR)]}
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
