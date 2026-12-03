"""S344 — S3-G16-B9: modern Zambia, Rhodesia, Zimbabwe and Angola (re-phased by government type); the Rhodesian company, colony and federation
administrations; the G16 close. The Republic of Zambia (P01201), Rhodesia (P01204), the Republic of Rhodesia (P01227), the Republic of Zimbabwe
(P01280), the People's Republic of Angola (P01254) and the Republic of Angola (P01331) re-phased and their ruler lists checked; Company rule in
Southern Rhodesia, the self-governing colony of 1923–1965, the Federation of Rhodesia and Nyasaland (from G15) and Southern Rhodesia under the British
governor (1979–1980) as administrations (W10; S335 C046).
Standards v1.63 (S309 D1: prime ministers by the dismissal test pending the Stage 3 close; S334 D2 a: one-party and communist phases from the legal
monopoly or the party congress; the S328 labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen "Zambia",
"Zimbabwe" (with Southern Rhodesia, Rhodesia and the Federation) and "Angola", read 2026-12-01; office changes after June 2026 checked by web search.
PROPOSED 2026-12-01 (S344). Report notes/sessions/2026-12-01-S344-G16-B9.md. Templates: changes/S343_G16_B8.py, changes/S334_G15_B11.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Rhodesia 1965–1970: 'a' the Queen kept as nominal monarch (`disputed`): the 1965 constitution made Elizabeth II Queen of Rhodesia with an Officer
     Administering the Government; WorldStatesmen: "Government carried on in the name of the non-consenting Queen"; gov.mon.realm (the formal form) |
     'b' the Queen's row deleted (−1 row): the Officer Administering the Government as head of the state.
  D2 Zimbabwe 2009–2013: 'a' gov.rep.semi_presidential, premier-presidential, Tsvangirai entered as prime minister (+1 row): Amendment No. 19 shared
     executive authority between the president, the prime minister and the cabinet under the Global Political Agreement (as Kenya's grand coalition,
     S332 D1 a) | 'b' gov.rep.presidential, president only (no row for Tsvangirai).
  D3 Angola 1975–1977: 'a' gov.party from independence and gov.party.communist from the MPLA's First Congress (December 1977), as Mozambique (S334 D2 a)
     | 'b' gov.party.communist from 1975 (enwiki "a one-party Marxist-Leninist state"): −1 phase.
  D4 Angola 1991–1992: 'a' gov.provisional: the MPLA's monopoly ended (opposition parties legal March 1991, Law 12/91 of May 1991) and the Bicesse
     Accords set a transition to elections; the head of the transitional government only (the prime minister of July 1991 not entered; the MPLA row ends
     1991) | 'b' gov.party.communist to the end of the People's Republic (−1 phase; the MPLA row to 1992).
Run from the repo root:  python changes/S344_G16_B9.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S344')
DATE = '2026-12-01'
W = 'enwiki'
ZMB, RHO, RRH, ZWE, PRA, AGO = 'P01201', 'P01204', 'P01227', 'P01280', 'P01254', 'P01331'
UK, RSA, MTH = 'P00859', 'P01181', 'P00993'
TAG = ('S3-G16-B9 (S344): ', 'S3-G16-B9（S344）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    ZMW=('enwiki_zambia_g16b9', 'English Wikipedia, "Zambia", "History of Zambia", "Politics of Zambia", "President of Zambia", "Prime Minister of Zambia", "Kenneth '
         'Kaunda", "United National Independence Party", "2026 Zambian general election", "Demographics of Zambia" (UN table), "Flag of Zambia" (built-in browser, '
         'through the API, S344)', 'https://en.wikipedia.org/wiki/Zambia',
         'Independence as a republic 24 October 1964; "a one-party state under the United National Independence Party (UNIP) from 8 December 1972 until multi-party '
         'democracy was re-introduced on 4 December 1990, leading to landmark elections on 1 November 1991"; "The constitution promulgated on 25 August 1973 '
         'abrogated the original 1964 independence constitution"; presidents Kaunda 24 October 1964 – 2 November 1991, Chiluba to 2 January 2002, Mwanawasa to 19 '
         'August 2008 (died), Banda (acting 19 August – 2 November 2008) to 23 September 2011, Sata to 28 October 2014 (died), Scott (acting) to 25 January 2015, '
         'Lungu to 24 August 2021, Hichilema from 24 August 2021 ("Hichilema II" from 2026); prime ministers 25 August 1973 – 31 August 1991: Chona to 27 May 1975, '
         'Mudenda to 20 July 1977, Chona to 15 June 1978, Lisulo to 18 February 1981, Mundia to 24 April 1985, Musokotwane to 15 March 1989, Masheke to 31 August '
         '1991 ("Post abolished"); the election of 13 August 2026: "Hichilema won the election in the first round with 60.49% of the vote"; area 752,614 km²; '
         'the census of 2022 19,610,769; UN mid-year series 1950–2023; Bemba 21%, Tonga 13.6%, Chewa 7.4%, Lozi 5.7% (2010).'),
    WSZ=('worldstatesmen_zambia_g16b9', 'WorldStatesmen, "Zambia" (Zambia.html), read 2026-12-01 (S344)', 'https://www.worldstatesmen.org/Zambia.html',
         '"1 Aug 1953 - 31 Dec 1963 Part of the Federation of Rhodesia and Nyasaland"; "24 Oct 1964 Republic of Zambia, independence from U.K."; presidents Kaunda 24 '
         'Oct 1964 – 2 Nov 1991 (UNIP), Chiluba 2 Nov 1991 – 2 Jan 2002 (MMD), Mwanawasa 2 Jan 2002 – 19 Aug 2008, "29 Jun 2008 - 23 Sep 2011 Rupiah Bwezani Banda '
         '(acting [for Mwanawasa to 19 Aug 2008] to 2 Nov 2008)", Sata 23 Sep 2011 – 28 Oct 2014, "28 Oct 2014 - 25 Jan 2015 Guy Lindsay Scott (acting)", Lungu 25 '
         'Jan 2015 – 24 Aug 2021, Hichilema from 24 Aug 2021 (UPND); prime ministers as enwiki, "24 Oct 1964 - 25 Aug 1973 Post abolished", "31 Aug 1991 - Post '
         'abolished"; the flags of 24 Oct 1964 – 1996 and of 1996.'),
    ZMX=('zambia_independent_g16b9', 'Zambia independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Zambia '
         '(1964–present)"; *The Press* (Christchurch), 15 December 1972 (Papers Past); Supreme Court of Zambia, judgment of 10 July 1991 (ZambiaLII); US State '
         'Department, Country Report on Human Rights Practices for 1990 (ecoi.net); Britannica, "Zambia: Government and society"; news of 2026 (AP via ABC News, '
         'Al Jazeera, AllAfrica, SABC, Club of Mozambique, 1–2 September 2026) (search extracts, 2026-12-01)',
         'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/zambia-1964-present',
         '"The UNIP headed by President Kaunda was declared the country\'s sole legal political party by the National Assembly on December 8, 1972"; "the National '
         'Assembly legalized the formation of political parties on December 4, 1990" (UCA); "President Kaunda has signed into law a bill making Zambia a one-party '
         'State" (The Press, 15 December 1972); "On December 17, 1990, Act No. 20 of that year was signed by the President, thereby ushering in ... the '
         'reintroduction ... " of multiparty politics (Supreme Court); "Hichilema was sworn in today, September 1, 2026, at the National Heroes Stadium in Lusaka" '
         '(AllAfrica), his rival Mundubile held on treason charges (AP).'),
    RHW=('enwiki_rhodesia_g16b9', 'English Wikipedia, "Rhodesia", "Rhodesia\'s Unilateral Declaration of Independence", "Rhodesia (1964–1965)", "President of Rhodesia", '
         '"Prime Minister of Rhodesia", "Internal Settlement", "Zimbabwe Rhodesia", "Lancaster House Agreement", "Southern Rhodesia", "Company rule in Rhodesia", '
         '"Federation of Rhodesia and Nyasaland", "Flag of Rhodesia" (built-in browser, through the API, S344)', 'https://en.wikipedia.org/wiki/Rhodesia',
         'The Unilateral Declaration of Independence of 11 November 1965; "In a referendum in 1969, white voters approved a new constitution and the establishment of '
         'a republic, thereby severing Rhodesia\'s last links with the British Crown, duly declared in March 1970"; officers administering the government and '
         'presidents: Dupont (acting) 17 November – 16 December 1965, Dupont to 2 March 1970, Dupont (acting) to 16 April 1970, Dupont to 31 December 1975 '
         '(resigned), Everard (acting) 31 December 1975 – 14 January 1976 (14 days), Wrathall to 31 August 1978 (died), Everard (acting) to 1 November 1978, '
         'Pithey (acting) to 5 March 1979, Everard (acting) to 1 June 1979; the Internal Settlement of 3 March 1978; Zimbabwe Rhodesia from 1 June 1979 under '
         'Muzorewa; "The Federation was established on 1 August 1953" (to 31 December 1963); the BSAC\'s administration "began with the Pioneer Column\'s march '
         'north-east to Mashonaland in 1890" and lasted to 1923; "the territory was annexed by the United Kingdom on 12 September 1923. Shortly after annexation, on '
         '1 October 1923, the first constitution for the new Colony of Southern Rhodesia came into" force.'),
    WSR=('worldstatesmen_zimbabwe_g16b9', 'WorldStatesmen, "Zimbabwe" (Zimbabwe.html: Mashonaland, Matabeleland, Southern Rhodesia, Rhodesia, Zimbabwe-Rhodesia, the '
         'Federation of Rhodesia and Nyasaland, Zimbabwe), read 2026-12-01 (S344)', 'https://www.worldstatesmen.org/Zimbabwe.html',
         '"29 Oct 1889 - 1 Oct 1923 Under British South Africa Company (BSAC) administration"; "13 Sep 1890 ... raises the Union Jack flag on the kopje over Fort '
         'Salisbury and claims Mashonaland for U.K."; "1 Oct 1923 British Colony of Southern Rhodesia (with self-government)"; "1 Aug 1953 - 31 Dec 1963 Part of the '
         'Federation of Rhodesia and Nyasaland"; "11 Nov 1965 Southern Rhodesia became an independent state under the name of Rhodesia (not recognized by U.K.)"; '
         '"2 Mar 1970 Rhodesia becomes a republic"; "1 Jun 1979 Zimbabwe Rhodesia"; "12 Dec 1979 - 17 Apr 1980 Southern Rhodesia ..., return to U.K. colonial status"; '
         '"Queen 11 Nov 1965 - 2 Mar 1970 Government carried on in the name of the non-consenting Queen of the United Kingdom"; "The Queen did not accept the legality '
         'of the existence of Rhodesia as a polity"; Dupont 17 Nov 1965 – 1 Mar 1970 (acting to 20 Dec 1965); presidents as enwiki ("1 Jan 1976 - 14 Jan 1976 Henry '
         'Breedon Everard (1st time) (acting)"); Gumede 1 Jun – 12 Dec 1979; governor Soames 12 Dec 1979 – 17 Apr 1980; prime ministers Smith 11 Nov 1965 – 1 Jun '
         '1979, Muzorewa 1 Jun – 12 Dec 1979; Zimbabwe: presidents Banana 18 Apr 1980 – 31 Dec 1987, Mugabe 31 Dec 1987 – 21 Nov 2017, "Phelekezela Report Mphoko '
         '(acting) (absent, did not take office)", Mnangagwa from 24 Nov 2017; prime ministers Mugabe 18 Apr 1980 – 31 Dec 1987, "31 Dec 1987 - 11 Feb 2009 Post '
         'abolished", Tsvangirai 11 Feb 2009 – 11 Sep 2013; the Rhodesian flags of 11 Nov 1965, 11 Nov 1968 and 2 Sep 1979.'),
    ZWW=('enwiki_zimbabwe_g16b9', 'English Wikipedia, "Zimbabwe", "Politics of Zimbabwe", "President of Zimbabwe", "Prime Minister of Zimbabwe", "Government of National '
         'Unity (Zimbabwe)", "2008–2009 Zimbabwean political negotiations", "Constitution of Zimbabwe", "2017 Zimbabwean coup d\'état", "Demographics of Zimbabwe" '
         '(UN table, census of 2022), "Flag of Zimbabwe" (built-in browser, through the API, S344)', 'https://en.wikipedia.org/wiki/Zimbabwe',
         'Presidents Banana 18 April 1980 – 31 December 1987, Mugabe 31 December 1987 – 21 November 2017, Mphoko (acting, 3 days), Mnangagwa from 24 November 2017; '
         '"in 1987 the government revised the constitution and made the presidency an executive post. The prime minister\'s post was abolished"; "Mugabe remained '
         'president while Tsvangirai was sworn into the office of prime minister on 11 February 2009. Executive authority was shared between the president, the prime '
         'minister and the cabinet"; the office "again abolished by the 2013 Constitution"; area 390,757 km²; the census of 2022 15,178,957; "The majority people, '
         'the Shona, comprise 82%, while Ndebele make up 14% of the population" (2022 census); UN mid-year series 1950–2023.'),
    ZWX=('zimbabwe_independent_g16b9', 'Zimbabwe independent sources: IRIN (The New Humanitarian), "All you need to know about Amendment 19" (2008); Britannica, '
         '"Zimbabwe: 2008 elections and aftermath"; Veritas, Constitution of Zimbabwe Amendment (No. 19) Act, Act 1 of 2009 (in force 13 February 2009); news of 2026 '
         '(Al Jazeera 18 and 24 June 2026, AP via WTOP and ABC News, Africanews 7 July 2026, AllAfrica 7–8 July and 16 November 2026, IntelliNews 8 July 2026, Rio '
         'Times 21 October 2026) (search extracts, 2026-12-01)', 'https://www.britannica.com/place/Zimbabwe/2008-elections-and-aftermath',
         '"Executive powers will be divided between an office of the president, held by Mugabe, and a newly created prime ministerial position, held by Tsvangirai" '
         '(IRIN); "On February 11, 2009, Tsvangirai was sworn in as prime minister" (Britannica); "The Constitution of Zimbabwe (Amendment) Act (No. 3), 2026 '
         'gazetted as Act No. 6 of 2026, increases the presidential term of office from five to seven years and states that the amendment applies to the '
         'continuation in office of the incumbent President" (AllAfrica, 7 July 2026); it also hands the choice of president to Parliament and postpones the '
         'elections from 2028 to 2030 (AP; Rio Times, October 2026: Mnangagwa president).'),
    AOW=('enwiki_angola_g16b9', 'English Wikipedia, "Angola", "People\'s Republic of Angola", "Politics of Angola", "Constitution of Angola", "President of Angola", '
         '"Prime Minister of Angola", "MPLA", "Angolan Civil War", "Bicesse Accords", "1990s in Angola", "Demographics of Angola" (UN table), "Flag of Angola" '
         '(built-in browser, through the API, S344)', 'https://en.wikipedia.org/wiki/Angola',
         '"On 11 November 1975, Agostinho Neto, the leader of the MPLA, declared Angola\'s independence as the People\'s Republic of Angola a one-party '
         'Marxist-Leninist state"; "At its first congress in 1977, the MPLA adopted Marxism–Leninism as the party ideology. It added Partido do Trabalho (Labour '
         'Party) to its name"; MPLA-PT "from 1977 to 1990"; "The National Assembly passed law 12/91 in May 1991"; the Bicesse Accords of 31 May 1991; "In 1992, the '
         'People\'s Republic of Angola was constitutionally succeeded by the Republic of Angola"; the prime minister under the 1992 constitution "was appointed by the '
         'president ... could be dismissed by the president ... reported to the president"; the office "vacant between 1999 and 2002" and abolished in 2010; '
         '"Since the adoption of a new constitution in 2010, ... a presidential republic, whereby the President of Angola is both head of state and head of '
         'government"; area 1,246,700 km²; the census of 2014 (25,789,024) and of 2024 (36,604,681); "Ovimbundu 29%, Ambundu 27%, Bakongo 14%"; 71.15% speak '
         'Portuguese (2014); UN mid-year series 1950–2023.'),
    WAO=('worldstatesmen_angola_g16b9', 'WorldStatesmen, "Angola" (Angola.html), read 2026-12-01 (S344)', 'https://www.worldstatesmen.org/Angola.html',
         '"11 Nov 1975 People\'s Republic of Angola (República Popular de Angola), independence from Portugal"; "27 Aug 1992 Republic of Angola (República de Angola)"; '
         'presidents Neto 11 Nov 1975 – 10 Sep 1979, dos Santos 10 Sep 1979 – 26 Sep 2017 (acting to 21 Sep 1979), Lourenço from 26 Sep 2017; prime ministers Lopo '
         'do Nascimento 11 Nov 1975 – 9 Dec 1978, "9 Dec 1978 - 19 Jul 1991 Post abolished", França Van-Dúnem 19 Jul 1991 – 2 Dec 1992, Moco 2 Dec 1992 – 8 Jun 1996, '
         'França Van-Dúnem 8 Jun 1996 – 29 Jan 1999, "29 Jan 1999 - 6 Dec 2002 Vacant", Fernando da Piedade Dias dos Santos 6 Dec 2002 – 30 Sep 2008, Kassoma 30 Sep '
         '2008 – 5 Feb 2010, "5 Feb 2010 - Post abolished"; MPLA-PT "formerly Marxist-Leninist Communist Oct 1976-Dec 1990, state party Nov 1975-26 Mar 1991"; the '
         'flag adopted 11 Nov 1975.'),
    AOX=('angola_independent_g16b9', 'Angola independent sources: Britannica, "Angola: Government and society"; University of Central Arkansas, Dynamic Analysis of '
         'Dispute Management project, "Angola (1975–present)"; South African History Online, "Angolan Civil War (1975–2002): a timeline"; Refworld (US State '
         'Department chronology; the 1975 constitution); news of 2026 (Rio Times 21 October 2026, Africa24 8 November 2026, Ver Angola October 2026) (search '
         'extracts, 2026-12-01)', 'https://www.britannica.com/place/Angola/Government-and-society',
         '"The constitution of 1975 established a one-party state headed by a president who was also chairman of the MPLA, which declared itself a Marxist-Leninist '
         'vanguard party in 1977" (Britannica); "Dec 1990 MPLA Congress endorsed the creation of a free-market economy and multiparty system of government, and '
         'denounced communism"; "Mar 1991 Government legalized opposition parties" (Refworld); the peace agreement signed in Lisbon by dos Santos and Savimbi on 31 '
         'May 1991 (UCA, SAHO); "President João Lourenço is both head of state and head of government. There is no prime minister" (Rio Times, October 2026); '
         'Lourenço in his second and last term, the MPLA congress of 9–10 December 2026 ahead of the elections of August 2027.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'

# ------------------------------------------------------------------ vocabulary terms (2 Wikidata requests)
d.add_term('languages', source=ZMW, id='lang.tonga_zambia', en='Tonga (Zambia)', zh='汤加语（赞比亚）', parent='lang.bantu',
           note_en='ChiTonga, the Bantu language of the Tonga of southern Zambia and north-western Zimbabwe (not Tongan of Polynesia)',
           note_zh='奇汤加语，赞比亚南部与津巴布韦西北部汤加人之班图语言（非波利尼西亚之汤加语）', level='language', iso639_3='toi')
d.request_wikidata('languages', 'lang.tonga_zambia', 'Tonga language (Zambia and Zimbabwe)')
d.add_term('ethnic_groups', source=ZMW, id='eth.tonga_zambia', en='Tonga (Zambia)', zh='汤加人（赞比亚）', parent='eth.bantu',
           note_en='The Tonga (BaTonga) of the plateau and the Zambezi valley in southern Zambia and north-western Zimbabwe', note_zh='赞比亚南部高原与赞比西河谷及津巴布韦西北部之汤加人', level='people')
d.request_wikidata('ethnic_groups', 'eth.tonga_zambia', 'Tonga people (Zambia and Zimbabwe)')

SRC = {ZMB: X2(W, ZMW, WSZ, ZMX), RHO: X2(W, RHW, WSR), RRH: X2(W, RHW, WSR), ZWE: X2(W, ZWW, WSR, ZWX), PRA: X2(W, AOW, WAO, AOX), AGO: X2(W, AOW, WAO, AOX)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
ALL = [ZMB, RHO, RRH, ZWE, PRA, AGO]
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(ZMB, source=SRC[ZMB], enwiki='Zambia', wikidata='Q953')
SP(ZMB, 1, 1964, '', XA, '', CT,
   'The Republic of Zambia from independence (24 October 1964), when the protectorate of Northern Rhodesia ended (A0780), with Kenneth Kaunda as executive '
   'president. The stored start is independence (no earlier start is claimed: the Lozi, Bemba and Kazembe kingdoms are P00842, P02379 and P02339). Phases follow '
   'the government type and the governing party (A.3): Kaunda\'s multiparty First Republic; the one-party Second Republic of UNIP, from the constitutional '
   'amendment of December 1972 (the constitution of 25 August 1973) to the restoration of parties in December 1990; the transition to the elections of 31 October '
   '1991; Chiluba\'s MMD governments; Mwanawasa and Banda; the Patriotic Front governments of Sata, Scott and Lungu; and Hichilema\'s UPND government, re-elected '
   'on 13 August 2026. The state continues, so no end is recorded.',
   '赞比亚共和国，自独立（1964年10月24日）北罗得西亚保护地结束（A0780）起，肯尼思·卡翁达任行政总统。所存起始即独立（未有更早之起始：洛齐、本巴与卡曾贝王国为P00842、P02379与P02339）。阶段依政体与'
   '执政党划分（A.3）：卡翁达之多党第一共和国；1972年12月修宪（1973年8月25日宪法）起至1990年12月恢复政党之联合民族独立党一党第二共和国；至1991年10月31日选举之过渡；奇卢巴之多党民主运动政府；'
   '姆瓦纳瓦萨与班达；萨塔、斯科特与伦古之爱国阵线政府；以及2026年8月13日连任之希奇莱马之国家发展联合党政府。国家延续，故未记终止。')
# P01204: no enwiki or QID: "Rhodesia" (Q217169) covers 1965–1979 and goes to P01227 (S312a; as the Malawi realm, S334)
SP(RHO, 1, 1965, 1970, XA, XA, CT,
   'Rhodesia from the Unilateral Declaration of Independence by Ian Smith\'s Rhodesian Front government (11 November 1965): the former self-governing colony of '
   'Southern Rhodesia (A0804), recognised by no state and under UN sanctions, but in effective control of its territory, with its own government, army and revenue '
   '(I1). The 1965 constitution kept Elizabeth II as Queen of Rhodesia, represented by an Officer Administering the Government (Clifford Dupont), but she never '
   'consented and the British governor Gibbs stayed at Government House to 1969 (D1 a: her row kept as nominal and disputed). The stored start is the declaration '
   '(no earlier start is claimed: the colony of 1923–1965 is an administration). One phase. Ends with the republic (2 March 1970, R1) after the referendum of 20 '
   'June 1969, which continued the same state as P01227; no later end of the realm is recorded.',
   '罗得西亚，自伊恩·史密斯之罗得西亚阵线政府单方面宣布独立（1965年11月11日）起：原自治殖民地南罗得西亚（A0804），未获任何国家承认并受联合国制裁，然实际控制其领土，自有政府、军队与财政（I1）。'
   '1965年宪法仍奉伊丽莎白二世为罗得西亚女王，由署理政府长官（克利福德·杜邦）代表，然女王始终未同意，英国总督吉布斯留驻总督府至1969年（D1 a：保留其行为名义且有争议）。所存起始即宣布独立'
   '（未有更早之起始：1923—1965年之殖民地为治理区）。一个阶段。1969年6月20日公投后于1970年3月2日成立共和国而止（R1），同一国家延续为P01227；不另记王国其后之终止。')
d.set_polity(RRH, source=SRC[RRH], enwiki='Rhodesia', wikidata='Q217169')
SP(RRH, 1, 1970, 1979, XA, XA, CT,
   'The Republic of Rhodesia from 2 March 1970 (R1), still recognised by no state, with a ceremonial president and Ian Smith\'s Rhodesian Front government '
   'answerable to a Parliament elected on a qualified franchise that kept the white minority in power. The stored start is the republic (no earlier start is '
   'claimed: the realm of 1965–1970 is P01204). Phases follow the government (A.3): Smith\'s republic and the Bush War; the transitional government of the Internal '
   'Settlement (3 March 1978) with Muzorewa, Sithole and Chirau; and Zimbabwe Rhodesia under the constitution of 1 June 1979, with Abel Muzorewa as prime minister '
   'and Josiah Gumede as president. Ends when Zimbabwe Rhodesia reverted to British rule as the colony of Southern Rhodesia and Lord Soames arrived as governor (12 '
   'December 1979; A0806) under the Lancaster House talks (I2); the state did not live on: Zimbabwe (P01280) became independent on 18 April 1980.',
   '罗得西亚共和国，自1970年3月2日起（R1），仍未获任何国家承认，设礼仪性总统，伊恩·史密斯之罗得西亚阵线政府对以限制性选举权选出、维持白人少数掌权之议会负责。所存起始即共和（未有更早之起始：'
   '1965—1970年之王国为P01204）。阶段依政府划分（A.3）：史密斯之共和国与丛林战争；“内部解决”（1978年3月3日）下与穆佐雷瓦、西托莱及奇劳组成之过渡政府；以及1979年6月1日宪法下之津巴布韦-罗得西亚，'
   '阿贝尔·穆佐雷瓦任总理，乔赛亚·古梅德任总统。止于津巴布韦-罗得西亚依兰开斯特大厦会谈复归英国统治为南罗得西亚殖民地、索姆斯勋爵抵任总督（1979年12月12日；A0806）（I2）；国家未延续：'
   '津巴布韦（P01280）于1980年4月18日独立。')
d.set_polity(ZWE, source=SRC[ZWE], enwiki='Zimbabwe', wikidata='Q954')
SP(ZWE, 1, 1980, '', XA, '', CT,
   'The Republic of Zimbabwe from independence (18 April 1980) after the elections under the Lancaster House Agreement, when British rule over Southern Rhodesia '
   'ended (A0806). The stored start is independence (no earlier start is claimed: the Mutapa and Rozvi states are P00711 and P00844, the Rhodesian state P01204 and '
   'P01227). Phases follow the government type (A.3; D2 a): Mugabe\'s premiership under a ceremonial president; his executive presidency from 31 December 1987; '
   'the Government of National Unity with Morgan Tsvangirai as prime minister (11 February 2009 – 2013); Mugabe under the constitution of 2013; and Mnangagwa\'s '
   '"Second Republic" from the military intervention of November 2017, his term extended to 2030 by the amendment of July 2026. The state continues, so no end is '
   'recorded.',
   '津巴布韦共和国，自依兰开斯特大厦协议举行选举后独立（1980年4月18日）英国对南罗得西亚之统治结束（A0806）起。所存起始即独立（未有更早之起始：穆塔帕与罗兹维国家为P00711与P00844，罗得西亚国家为'
   'P01204与P01227）。阶段依政体划分（A.3；D2 a）：礼仪性总统下穆加贝之总理任期；1987年12月31日起其行政总统任期；摩根·茨万吉拉伊任总理之民族团结政府（2009年2月11日—2013年）；2013年宪法下之'
   '穆加贝；以及2017年11月军事干预后姆南加古瓦之“第二共和国”，2026年7月修宪将其任期延至2030年。国家延续，故未记终止。')
d.set_polity(PRA, source=SRC[PRA], enwiki='People\'s Republic of Angola', wikidata='Q2208280')
SP(PRA, 1, 1975, 1992, XA, XA, CT,
   'The People\'s Republic of Angola from the independence proclaimed by the MPLA in Luanda (11 November 1975), when Portuguese rule ended (A0776), recognised as '
   'the government of Angola while the war with UNITA and the FNLA went on (their rival proclamation and UNITA\'s administration at Jamba are records, S335 C030 and '
   'C051). The stored start is independence (no earlier start is claimed: Ndongo, Matamba, Kasanje and the Ovimbundu kingdoms are separate polities). Phases follow '
   'the government type (A.3; D3 a, D4 a): the MPLA state of independence; the Marxist-Leninist MPLA-Labour Party from its First Congress (December 1977) under Neto '
   'and, from 1979, dos Santos; and the transition under the Bicesse Accords after the MPLA\'s monopoly ended (1991). Ends with the constitutional revision of 1992 '
   '(approved 25 August, in force 16 September 1992), which renamed the state the Republic of Angola (P01331; v1.14); the same state continued, so no later end of '
   'the People\'s Republic is recorded.',
   '安哥拉人民共和国，自安人运于罗安达宣布独立（1975年11月11日）葡萄牙统治结束（A0776）起，在与安盟及安解阵之战争中获承认为安哥拉政府（其对立宣告与安盟之扬巴治理为记录，S335 C030与C051）。'
   '所存起始即独立（未有更早之起始：恩东戈、马坦巴、卡桑热与奥文本杜诸王国为另立之政体）。阶段依政体划分（A.3；D3 a，D4 a）：独立之安人运国家；自第一次代表大会（1977年12月）起马列主义之安人运—'
   '劳动党，先由内图、1979年起由多斯桑托斯领导；以及安人运垄断结束（1991年）后比塞斯协议下之过渡。止于1992年修宪（8月25日通过，9月16日生效）改国号为安哥拉共和国（P01331；v1.14）；同一国家延续，'
   '故不另记人民共和国其后之终止。')
d.set_polity(AGO, source=SRC[AGO], enwiki='Angola', wikidata='Q916')
SP(AGO, 1, 1992, '', XA, '', CT,
   'The Republic of Angola from the constitutional revision of 1992 (in force 16 September 1992; v1.14), the multiparty successor of the People\'s Republic '
   '(P01254). The stored start is the revision (no earlier start is claimed). Phases follow the government type (A.3): the renewed civil war after the elections '
   'of 29–30 September 1992 to Savimbi\'s death and the Luena Memorandum (2002), under the constitution of 1992 with a prime minister whom the president appointed '
   'and dismissed (president-parliamentary, president only; S309 D1); the peace and the oil boom (2002–2010); dos Santos under the constitution of 2010, which '
   'abolished the prime minister and made the head of the winning list president; and Lourenço from 2017, in his last term in November 2026. The state continues, '
   'so no end is recorded.',
   '安哥拉共和国，自1992年修宪（1992年9月16日生效；v1.14）起，为人民共和国（P01254）之多党继承者。所存起始即修宪（未有更早之起始）。阶段依政体划分（A.3）：1992年9月29—30日选举后再起之内战至'
   '萨文比之死与卢埃纳备忘录（2002年），其间依1992年宪法设由总统任免之总理（总统—议会制，仅录总统；S309 D1）；和平与石油繁荣（2002—2010年）；2010年宪法下之多斯桑托斯，该宪法废除总理并以'
   '获胜名单之首为总统；以及2017年起之洛伦索，2026年11月处于其最后任期。国家延续，故未记终止。')

PH = {}
PH[ZMB] = d.rephase(ZMB, [
    P(1964, 1972, 'Kaunda\'s First Republic', '卡翁达之第一共和国',
      'From independence (24 October 1964): the executive presidency and UNIP\'s majorities over the ANC (1964, 1968), Humanism and the Mulungushi reforms '
      'nationalising the copper mines (1968–1969), the Tazara railway and the Rhodesian border closure, the banning of Kapwepwe\'s UPP (February 1972), until the '
      'one-party amendment (December 1972).',
      '自独立（1964年10月24日）起：行政总统制与联合民族独立党对非洲人国民大会之多数（1964、1968年），人道主义与将铜矿国有化之穆隆古希改革（1968—1969年），坦赞铁路与关闭罗得西亚边境，取缔卡普韦普韦之'
      '联合进步党（1972年2月），至一党制修宪（1972年12月）止。', short=('the multiparty years before the one-party state', '一党制之前之多党年代')),
    P(1972, 1990, 'The one-party Second Republic', '一党制第二共和国',
      'From the amendment making UNIP the only legal party (passed 8 December, signed 13 December 1972) and the constitution of 25 August 1973 ("one-party '
      'participatory democracy"): Kaunda the sole candidate (1973, 1978, 1983, 1988), the copper slump and debt, the Rhodesian and South African raids, the food '
      'riots of 1986, the riots and Luchembe\'s attempted coup (June 1990), until the National Assembly legalised parties (4 December 1990; Act No. 20 in force 17 '
      'December 1990).',
      '自使联合民族独立党成为唯一合法政党之修宪（1972年12月8日通过，12月13日签署）与1973年8月25日宪法（“一党参与式民主”）起：卡翁达为唯一候选人（1973、1978、1983、1988年），铜价下跌与债务，罗得西亚与'
      '南非之袭击，1986年粮食骚乱，1990年6月骚乱与卢琴贝政变未遂，至国民议会使政党合法化（1990年12月4日；第20号法于1990年12月17日生效）止。'),
    P(1990, 1991, 'The return to multiparty politics', '回归多党政治',
      'From the restoration of parties (December 1990): the Movement for Multiparty Democracy, the constitution of 24 August 1991 abolishing the office of prime '
      'minister, the elections of 31 October 1991, until Chiluba\'s inauguration (2 November 1991).',
      '自恢复政党（1990年12月）起：多党民主运动，1991年8月24日宪法废除总理一职，1991年10月31日选举，至奇卢巴就职（1991年11月2日）止。',
      short=('the transition between the one-party state and the elections', '一党制与选举之间之过渡')),
    P(1991, 2002, 'Chiluba\'s MMD governments', '奇卢巴之多党民主运动政府',
      'From Chiluba\'s inauguration (2 November 1991): structural adjustment and the privatisation of the mines, the state of emergency of 1993, the amendment of '
      '1996 barring Kaunda, the attempted coup of 28 October 1997, the failed third-term bid, until Mwanawasa\'s inauguration (2 January 2002).',
      '自奇卢巴就职（1991年11月2日）起：结构调整与矿业私有化，1993年紧急状态，1996年修宪阻止卡翁达参选，1997年10月28日政变未遂，第三任期之企图失败，至姆瓦纳瓦萨就职（2002年1月2日）止。'),
    P(2002, 2011, 'Mwanawasa and Banda', '姆瓦纳瓦萨与班达',
      'From Mwanawasa\'s inauguration (2 January 2002): the anti-corruption campaign against Chiluba, debt relief and the copper boom, Mwanawasa\'s death (19 August '
      '2008) and Rupiah Banda\'s presidency, until the MMD lost the election of 20 September 2011.',
      '自姆瓦纳瓦萨就职（2002年1月2日）起：针对奇卢巴之反腐运动，债务减免与铜价繁荣，姆瓦纳瓦萨去世（2008年8月19日）与鲁皮亚·班达之总统任期，至多党民主运动于2011年9月20日选举中落败止。',
      short=('two MMD presidencies, one ended by death', '两任多党民主运动总统，其一卒于任上')),
    P(2011, 2021, 'The Patriotic Front governments', '爱国阵线政府',
      'From Sata\'s inauguration (23 September 2011): Sata\'s death (28 October 2014) and Guy Scott\'s interim, Lungu\'s presidency from 25 January 2015, the '
      'constitutional amendment of 2016, the disputed election of 2016 and Hichilema\'s detention (2017), the Eurobond default (November 2020), until the PF lost '
      'the election of 12 August 2021.',
      '自萨塔就职（2011年9月23日）起：萨塔去世（2014年10月28日）与盖伊·斯科特之过渡，2015年1月25日起伦古之总统任期，2016年修宪，2016年有争议之选举与希奇莱马被拘（2017年），欧洲债券违约（2020年11月），'
      '至爱国阵线于2021年8月12日选举中落败止。', short=('the PF\'s ten years in office', '爱国阵线执政十年')),
    P(2021, '', 'Hichilema\'s UPND government', '希奇莱马之国家发展联合党政府',
      'From Hichilema\'s inauguration (24 August 2021): the debt restructuring, the constitutional amendment of 2025, his re-election with 60.49% on 13 August 2026 '
      'amid the arrest of his rival Mundubile, and his second inauguration (1 September 2026); in office in November 2026.',
      '自希奇莱马就职（2021年8月24日）起：债务重组，2025年修宪，2026年8月13日在其对手蒙杜比莱被捕之际以60.49%连任，及其第二次就职（2026年9月1日）；2026年11月仍在任。',
      short=('the government of the present president', '现任总统之政府'))],
    source=SRC[ZMB], reason='S344: seven phases by government type and governing party')
PH[RHO] = d.rephase(RHO, [
    P(1965, 1970, 'The UDI realm', '单方面独立之王国',
      'From the Unilateral Declaration of Independence (11 November 1965): British and UN sanctions (mandatory from December 1966), the Tiger (1966) and Fearless '
      '(1968) talks, the first guerrilla actions of ZANU and ZAPU (Sinoia, April 1966), the new flag (11 November 1968), the referendum of 20 June 1969 on a republic, '
      'until the republic (2 March 1970).',
      '自单方面宣布独立（1965年11月11日）起：英国与联合国之制裁（1966年12月起为强制），“老虎号”（1966年）与“无畏号”（1968年）会谈，津巴布韦非洲民族联盟与津巴布韦非洲人民联盟之首批游击行动'
      '（锡诺亚，1966年4月），新国旗（1968年11月11日），1969年6月20日共和公投，至共和（1970年3月2日）止。', short=('the unrecognised realm between the declaration and the republic', '宣布独立与共和之间未获承认之王国'))],
    source=SRC[RHO], reason='S344: one phase')
PH[RRH] = d.rephase(RRH, [
    P(1970, 1978, 'Smith\'s republic', '史密斯之共和国',
      'From the republic (2 March 1970): the constitution of 1969 with separate African seats, the Pearce Commission (1972), the escalation of the Bush War from '
      'December 1972, Mozambique\'s independence and closed border (1975–1976), the Victoria Falls (1975) and Geneva (1976) talks, the Kissinger proposals, until '
      'the Internal Settlement (3 March 1978).',
      '自共和（1970年3月2日）起：1969年宪法设单独之非洲人议席，皮尔斯委员会（1972年），1972年12月起丛林战争升级，莫桑比克独立并关闭边境（1975—1976年），维多利亚瀑布（1975年）与日内瓦（1976年）会谈，'
      '基辛格方案，至“内部解决”（1978年3月3日）止。', short=('the republic under one prime minister before the Internal Settlement', '“内部解决”之前一位总理治下之共和国')),
    P(1978, 1979, 'The Internal Settlement', '内部解决',
      'From the Internal Settlement signed in Salisbury (3 March 1978): the transitional Executive Council of Smith, Muzorewa, Sithole and Chirau, the shooting down '
      'of the Viscount airliners (1978–1979), the raids on Zambia and Mozambique, the referendum of January 1979 and the elections of April 1979, until Zimbabwe '
      'Rhodesia (1 June 1979).',
      '自于索尔兹伯里签署“内部解决”（1978年3月3日）起：史密斯、穆佐雷瓦、西托莱与奇劳之过渡行政委员会，子爵式客机被击落（1978—1979年），袭击赞比亚与莫桑比克，1979年1月公投与1979年4月选举，'
      '至津巴布韦-罗得西亚（1979年6月1日）止。', short=('the transitional government before majority rule', '多数统治之前之过渡政府')),
    P(1979, 1979, 'Zimbabwe Rhodesia', '津巴布韦-罗得西亚',
      'From the constitution of 1 June 1979: Gumede president and Muzorewa\'s UANC government under a constitution that kept white control of the army, police and '
      'judiciary, recognised by no state; the Lancaster House talks (from 10 September 1979), until the return to British rule (12 December 1979).',
      '自1979年6月1日宪法起：古梅德为总统，穆佐雷瓦之非洲人国民委员会联合政府，宪法保留白人对军队、警察与司法之控制，未获任何国家承认；兰开斯特大厦会谈（1979年9月10日起），至复归英国统治'
      '（1979年12月12日）止。', short=('the six months of Muzorewa\'s government', '穆佐雷瓦政府之六个月'))],
    source=SRC[RRH], reason='S344: three phases by government')
PH[ZWE] = d.rephase(ZWE, [
    P(1980, 1987, 'Mugabe\'s premiership', '穆加贝之总理任期',
      'From independence (18 April 1980): Mugabe\'s ZANU-PF government under the ceremonial President Banana, reconciliation and the expansion of schools and clinics, '
      'the break with ZAPU and the Gukurahundi massacres in Matabeleland (1983–1987), the end of the reserved white seats (1987), the Unity Accord (22 December 1987), '
      'until the executive presidency (31 December 1987).',
      '自独立（1980年4月18日）起：礼仪性总统巴纳纳之下穆加贝之津巴布韦非洲民族联盟—爱国阵线政府，和解与学校、诊所之扩充，与津巴布韦非洲人民联盟决裂及马塔贝莱兰之古库拉洪迪屠杀（1983—1987年），'
      '取消白人保留议席（1987年），统一协议（1987年12月22日），至行政总统制（1987年12月31日）止。', short=('the parliamentary years under one prime minister', '一位总理治下之议会制年代')),
    P(1987, 2009, 'Mugabe\'s executive presidency', '穆加贝之行政总统任期',
      'From the executive presidency (31 December 1987): ZANU-PF dominance, structural adjustment, the war in the Congo (1998–2002), the rejected constitution and '
      'the fast-track land reform (2000), hyperinflation and the collapse of the Zimbabwe dollar, the disputed elections of 2002 and 2008, the Global Political '
      'Agreement (15 September 2008), until the Government of National Unity (11–13 February 2009).',
      '自行政总统制（1987年12月31日）起：津巴布韦非洲民族联盟—爱国阵线之主导，结构调整，刚果战争（1998—2002年），宪法草案遭否决与快速土地改革（2000年），恶性通胀与津元崩溃，2002与2008年'
      '有争议之选举，全面政治协议（2008年9月15日），至民族团结政府（2009年2月11—13日）止。'),
    P(2009, 2013, 'The Government of National Unity', '民族团结政府',
      'From Amendment No. 19 (in force 13 February 2009) and Tsvangirai\'s swearing-in as prime minister (11 February 2009): the inclusive government of ZANU-PF and '
      'the two MDC formations (D2 a), dollarisation and stabilisation, the COPAC constitution and the referendum of 16 March 2013, until the elections of 31 July '
      '2013 and the end of the office of prime minister (September 2013).',
      '自第19号修正案（2009年2月13日生效）与茨万吉拉伊宣誓就任总理（2009年2月11日）起：津巴布韦非洲民族联盟—爱国阵线与争取民主变革运动两派之包容性政府（D2 a），美元化与稳定，宪法特别委员会之宪法'
      '与2013年3月16日公投，至2013年7月31日选举及总理一职终止（2013年9月）止。', short=('the power-sharing government', '分权政府')),
    P(2013, 2017, 'Mugabe under the constitution of 2013', '2013年宪法下之穆加贝',
      'From the constitution of 2013 (in force 22 May 2013; fully from 22 August 2013) and Mugabe\'s re-election (31 July 2013): the ZANU-PF succession struggle '
      'between Mnangagwa and Grace Mugabe\'s G40, the cash shortages, the dismissal of Vice-President Mnangagwa (6 November 2017), until the army\'s intervention and '
      'Mugabe\'s resignation (14–21 November 2017).',
      '自2013年宪法（2013年5月22日生效；2013年8月22日全面生效）与穆加贝连任（2013年7月31日）起：姆南加古瓦与格雷丝·穆加贝之“40一代”派系之接班之争，现金短缺，解除副总统姆南加古瓦职务'
      '（2017年11月6日），至军队干预与穆加贝辞职（2017年11月14—21日）止。', short=('Mugabe\'s last term', '穆加贝之最后任期')),
    P(2017, '', 'Mnangagwa\'s Second Republic', '姆南加古瓦之第二共和国',
      'From Mnangagwa\'s inauguration (24 November 2017) after the military intervention: the elections of 2018 and 2023, the shootings of 1 August 2018, the ZiG '
      'currency (2024), the Constitution Amendment (No. 3) Act signed on 7 July 2026 extending the presidential and parliamentary terms to seven years, postponing '
      'the elections to 2030 and giving the choice of president to Parliament; in office in November 2026.',
      '自军事干预后姆南加古瓦就职（2017年11月24日）起：2018与2023年选举，2018年8月1日枪击事件，津元金币（2024年），2026年7月7日签署之第3号宪法修正案将总统与议会任期延至七年、选举推迟至2030年'
      '并由议会选举总统；2026年11月仍在任。', short=('the present president\'s government since the intervention of 2017', '2017年干预以来现任总统之政府'))],
    source=SRC[ZWE], reason='S344: five phases by government type and head of government')
PH[PRA] = d.rephase(PRA, [
    P(1975, 1977, 'The MPLA state of independence', '独立之安人运国家',
      'From independence (11 November 1975; D3 a): the MPLA the only legal party under the constitution of 1975, the Cuban troops and the defeat of the FNLA and the '
      'South African column (1975–1976), recognition by the OAU (February 1976), the Nitista coup attempt of 27 May 1977 and the purge, until the MPLA\'s First '
      'Congress (December 1977).',
      '自独立（1975年11月11日；D3 a）起：依1975年宪法安人运为唯一合法政党，古巴军队与击败安解阵及南非纵队（1975—1976年），非统组织承认（1976年2月），1977年5月27日尼托派政变未遂与清洗，至安人运第一次'
      '代表大会（1977年12月）止。', short=('the one-party state before the vanguard party', '先锋党之前之一党制国家')),
    P(1977, 1979, 'Neto\'s MPLA-Labour Party state', '内图之安人运—劳动党国家',
      'From the First Congress (December 1977), which made the MPLA the Marxist-Leninist MPLA-Labour Party: the abolition of the office of prime minister (9 December '
      '1978), the Shaba invasions, UNITA\'s war in the south and the South African raid on Cassinga (May 1978), until Neto\'s death in Moscow (10 September 1979).',
      '自第一次代表大会（1977年12月）使安人运成为马列主义之安人运—劳动党起：废除总理一职（1978年12月9日），沙巴入侵，安盟于南部之战争与南非袭击卡辛加（1978年5月），至内图卒于莫斯科（1979年9月10日）止。',
      short=('the communist state under its founder', '其创始人治下之共产主义国家')),
    P(1979, 1991, 'Dos Santos and the war', '多斯桑托斯与战争',
      'From dos Santos\'s succession (10 September 1979; confirmed 21 September): the war against UNITA with Cuban and Soviet support and South African invasions '
      '(Operation Protea, 1981), Cuito Cuanavale (1987–1988) and the New York Accords (22 December 1988), the Cuban withdrawal, the MPLA\'s Third Congress renouncing '
      'Marxism-Leninism (December 1990), until opposition parties were legalised (March 1991) and Law 12/91 (May 1991).',
      '自多斯桑托斯继任（1979年9月10日；9月21日确认）起：在古巴与苏联支持下对安盟之战争与南非之入侵（1981年普罗蒂亚行动），奎托夸纳瓦莱（1987—1988年）与纽约协议（1988年12月22日），古巴撤军，安人运'
      '第三次代表大会放弃马列主义（1990年12月），至反对党合法化（1991年3月）与第12/91号法（1991年5月）止。'),
    P(1991, 1992, 'The Bicesse transition', '比塞斯过渡',
      'From the end of the MPLA\'s monopoly and the Bicesse Accords (31 May 1991; D4 a): the ceasefire under UNAVEM II, the joint commission, França Van-Dúnem\'s '
      'government (from 19 July 1991), the registration of parties and the merging of the armies, until the constitutional revision renaming the state the Republic '
      'of Angola (August–September 1992).',
      '自安人运垄断结束与比塞斯协议（1991年5月31日；D4 a）起：联合国安哥拉核查团第二期监督下之停火，联合委员会，弗兰萨·范杜内姆政府（1991年7月19日起），政党登记与军队合并，至修宪改国号为安哥拉共和国'
      '（1992年8—9月）止。', short=('the transition to the elections of 1992', '至1992年选举之过渡'))],
    source=SRC[PRA], reason='S344: four phases by government type and head of state')
PH[AGO] = d.rephase(AGO, [
    P(1992, 2002, 'The renewed civil war', '再起之内战',
      'From the constitutional revision (September 1992) and the elections of 29–30 September 1992, which Savimbi rejected: the Halloween massacre and the return '
      'to war, the Lusaka Protocol (20 November 1994) and the unity government (1997), the war from December 1998, the prime minister\'s office vacant (1999–2002), '
      'until Savimbi was killed (22 February 2002) and the Luena Memorandum (4 April 2002).',
      '自修宪（1992年9月）与萨文比拒不承认之1992年9月29—30日选举起：“万圣节屠杀”与重启战争，卢萨卡议定书（1994年11月20日）与团结政府（1997年），1998年12月起之战争，总理一职空缺（1999—2002年），'
      '至萨文比被击毙（2002年2月22日）与卢埃纳备忘录（2002年4月4日）止。'),
    P(2002, 2010, 'Peace and the oil boom', '和平与石油繁荣',
      'From the Luena Memorandum (4 April 2002): UNITA\'s demobilisation, the oil boom and Chinese-financed reconstruction, the legislative elections of 5 September '
      '2008 (the MPLA 81.6%), until the constitution of 2010 (in force 5 February 2010).',
      '自卢埃纳备忘录（2002年4月4日）起：安盟复员，石油繁荣与中国融资之重建，2008年9月5日立法选举（安人运81.6%），至2010年宪法（2010年2月5日生效）止。', short=('the first years of peace', '和平之最初年代')),
    P(2010, 2017, 'Dos Santos under the constitution of 2010', '2010年宪法下之多斯桑托斯',
      'From the constitution of 2010 (5 February 2010), which abolished the prime minister and made the head of the winning party list president: dos Santos elected '
      'so in 2012, the oil slump of 2014–2016, until Lourenço\'s inauguration (26 September 2017).',
      '自2010年宪法（2010年2月5日）废除总理并以获胜政党名单之首为总统起：多斯桑托斯于2012年以此方式当选，2014—2016年油价暴跌，至洛伦索就职（2017年9月26日）止。',
      short=('the last years of dos Santos', '多斯桑托斯之最后年代')),
    P(2017, '', 'Lourenço\'s presidency', '洛伦索之总统任期',
      'From Lourenço\'s inauguration (26 September 2017): the campaign against the dos Santos family, his election as MPLA president (September 2018), the closest '
      'election in Angola\'s history (24 August 2022), the debt reduction; in his last term in November 2026, before the MPLA congress of December 2026 and the '
      'elections of 2027.',
      '自洛伦索就职（2017年9月26日）起：针对多斯桑托斯家族之运动，其当选安人运主席（2018年9月），安哥拉史上最接近之选举（2022年8月24日），债务削减；2026年11月处于其最后任期，其后为2026年12月之'
      '安人运代表大会与2027年选举。', short=('the present president\'s two terms', '现任总统之两个任期'))],
    source=SRC[AGO], reason='S344: four phases by government type and head of state')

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
PRES, PM, Q, OAG, MPLA = 'title.president', 'title.prime_minister', 'title.queen', 'title.officer_administering_the_government', 'title.president_of_the_mpla'
HG, GGR, MON, PL = 'head_of_government', 'governor_general', 'monarch', 'party_leader'
EP = ''   # an open end (in office)

# --- the Republic of Zambia (presidential: president only; one-party 1972–1990: party leader + president + prime minister)
for rid, s, e, act, nen, nzh, ext in [
        ('R021805', 1964, 1991, F, 'UNIP; executive president 24 October 1964 – 2 November 1991, head of state and government; president of UNIP, the sole legal party of 1972–1990, '
         'and the only candidate in 1973, 1978, 1983 and 1988 (his party office not entered separately: it made him the presidential candidate)',
         '联合民族独立党；行政总统，1964年10月24日—1991年11月2日，兼国家元首与政府首脑；1972—1990年唯一合法政党联合民族独立党主席，1973、1978、1983与1988年之唯一候选人（其党职不另录：党职即其总统候选资格）',
         dict(alt_name_en='Kenneth David Kaunda', alt_name_zh='肯尼思·戴维·卡翁达')),
        ('R021806', 1991, 2002, F, 'MMD; president 2 November 1991 – 2 January 2002', '多党民主运动；总统，1991年11月2日—2002年1月2日', dict(alt_name_en='Frederick Jacob Titus Chiluba', alt_name_zh='弗雷德里克·雅各布·泰特斯·奇卢巴')),
        ('R021807', 2002, 2008, F, 'MMD; president 2 January 2002 to his death (19 August 2008); incapacitated by a stroke from 29 June 2008 (WorldStatesmen: Banda acting from then)',
         '多党民主运动；总统，2002年1月2日至其去世（2008年8月19日）；2008年6月29日起因中风失能（WorldStatesmen：班达自此代理）', dict(alt_name_en='Levy Patrick Mwanawasa', alt_name_zh='利维·帕特里克·姆瓦纳瓦萨')),
        ('R021808', 2008, 2011, F, 'MMD; vice-president, acting president 19 August – 2 November 2008, elected in the by-election of 30 October 2008, president to 23 September 2011',
         '多党民主运动；副总统，2008年8月19日—11月2日代理总统，2008年10月30日补选当选，总统至2011年9月23日', dict(alt_name_en='Rupiah Bwezani Banda', alt_name_zh='鲁皮亚·布韦扎尼·班达')),
        ('R021809', 2011, 2014, F, 'PF; president 23 September 2011 to his death (28 October 2014)', '爱国阵线；总统，2011年9月23日至其去世（2014年10月28日）', dict(alt_name_en='Michael Chilufya Sata', alt_name_zh='迈克尔·奇卢菲亚·萨塔')),
        ('R021810', 2014, 2015, T, 'PF; vice-president, acting president 28 October 2014 – 25 January 2015 (89 days), ineligible to stand', '爱国阵线；副总统，2014年10月28日—2015年1月25日代理总统（89日），无资格参选',
         dict(alt_name_en='Guy Lindsay Scott', alt_name_zh='盖伊·林赛·斯科特')),
        ('R021811', 2015, 2021, F, 'PF; president 25 January 2015 – 24 August 2021 (Simbyakula acted for three days in March 2015, not entered)', '爱国阵线；总统，2015年1月25日—2021年8月24日（辛比亚库拉于2015年3月代理三日，不录）',
         dict(alt_name_en='Edgar Chagwa Lungu', alt_name_zh='埃德加·查格瓦·伦古')),
        ('R021812', 2021, EP, F, 'UPND; president from 24 August 2021, re-elected on 13 August 2026 (60.49%) and sworn in again on 1 September 2026; in office in November 2026 (news searches)',
         '国家发展联合党；2021年8月24日起任总统，2026年8月13日连任（60.49%），2026年9月1日再度宣誓；2026年11月仍在任（新闻检索）', {})]:
    chk(ZMB, rid, s, e, CT, nen, nzh, PRES, acting=act, **ext)
for en, zh, s, e, nen, nzh, ext in [
        ('Mainza Chona', '曼扎·乔纳', 1973, 1975, 'UNIP; prime minister of the one-party state 25 August 1973 – 27 May 1975 (first time), chairman of the commission on the one-party state (1972)',
         '联合民族独立党；一党制国家总理，1973年8月25日—1975年5月27日（第一次），1972年一党制国家委员会主席', dict(alt_name_en='Mainza Mathias Chona', alt_name_zh='曼扎·马蒂亚斯·乔纳')),
        ('Elijah Mudenda', '伊莱贾·穆登达', 1975, 1977, 'UNIP; prime minister 27 May 1975 – 20 July 1977', '联合民族独立党；总理，1975年5月27日—1977年7月20日', {}),
        ('Mainza Chona', '曼扎·乔纳', 1977, 1978, 'UNIP; prime minister 20 July 1977 – 15 June 1978 (second time)', '联合民族独立党；总理，1977年7月20日—1978年6月15日（第二次）', dict(alt_name_en='Mainza Mathias Chona', alt_name_zh='曼扎·马蒂亚斯·乔纳')),
        ('Daniel Lisulo', '丹尼尔·利苏洛', 1978, 1981, 'UNIP; prime minister 15 June 1978 – 18 February 1981', '联合民族独立党；总理，1978年6月15日—1981年2月18日', {}),
        ('Nalumino Mundia', '纳卢米诺·蒙迪亚', 1981, 1985, 'UNIP; prime minister 18 February 1981 – 24 April 1985', '联合民族独立党；总理，1981年2月18日—1985年4月24日', {}),
        ('Kebby Musokotwane', '凯比·穆索科特瓦内', 1985, 1989, 'UNIP; prime minister 24 April 1985 – 15 March 1989', '联合民族独立党；总理，1985年4月24日—1989年3月15日', {}),
        ('Malimba Masheke', '马林巴·马谢凯', 1989, 1991, 'UNIP; prime minister 15 March 1989 to the abolition of the office by the constitution of 1991 (31 August 1991), the row running into the '
         'transition after the restoration of parties', '联合民族独立党；总理，1989年3月15日至1991年宪法废除该职（1991年8月31日），本行延入恢复政党后之过渡期', {})]:
    add(ZMB, en, zh, s, e, CT, nen, nzh, PM, role=HG, **ext)

# --- Rhodesia (D1 a: the Queen as nominal monarch; the Officer Administering the Government; the prime minister)
chk(RHO, 'R021820', 1965, 1970, DP, 'Named Queen of Rhodesia by the constitution of 1965 and the government acted in her name, but she did not consent and did not accept the legality of '
    'the state (WorldStatesmen: "the non-consenting Queen"); nominal, 11 November 1965 – 2 March 1970 (D1 a)', '1965年宪法称其为罗得西亚女王，政府以其名义行事，然其未予同意，亦不承认该国之合法性（WorldStatesmen：'
    '“未同意之女王”）；名义上，1965年11月11日—1970年3月2日（D1 a）', Q, role=MON)
chk(RHO, 'R021821', 1965, 1970, CT, 'RF; Officer Administering the Government under the constitution of 1965, appointed by the Rhodesian government in place of the British governor, '
    '17 November 1965 (acting to 16 December 1965) – 2 March 1970', '罗得西亚阵线；依1965年宪法之署理政府长官，由罗得西亚政府取代英国总督而任命，1965年11月17日（至1965年12月16日为代理）—1970年3月2日',
    OAG, role=GGR, alt_name_en='Clifford Walter Dupont', alt_name_zh='克利福德·沃尔特·杜邦')
chk(RHO, 'R021822', 1965, 1970, CT, 'RF; prime minister of Southern Rhodesia from 13 April 1964, who declared independence on 11 November 1965; the row from the declaration to the republic',
    '罗得西亚阵线；1964年4月13日起任南罗得西亚总理，于1965年11月11日宣布独立；本行自宣布独立至共和', PM, role=HG, alt_name_en='Ian Douglas Smith', alt_name_zh='伊恩·道格拉斯·史密斯')

# --- the Republic of Rhodesia (parliamentary: ceremonial president + prime minister)
for rid, s, e, act, nen, nzh, ext in [
        ('R022014', 1970, 1975, F, 'RF; the first president, 2 March 1970 (acting to 16 April 1970) – 31 December 1975, resigned', '罗得西亚阵线；首任总统，1970年3月2日（至1970年4月16日为代理）—1975年12月31日辞职',
         dict(alt_name_en='Clifford Walter Dupont', alt_name_zh='克利福德·沃尔特·杜邦')),
        ('R022017', 1976, 1978, F, 'RF; president 14 January 1976 to his death (31 August 1978); Everard acted 31 December 1975 – 14 January 1976 (14 days; not entered)',
         '罗得西亚阵线；总统，1976年1月14日至其去世（1978年8月31日）；埃弗拉德于1975年12月31日—1976年1月14日代理（14日；不录）', dict(alt_name_en='John James Wrathall', alt_name_zh='约翰·詹姆斯·拉索尔')),
        ('R022018', 1978, 1978, T, 'RF; acting president 31 August – 1 November 1978 (second time)', '罗得西亚阵线；代理总统，1978年8月31日—11月1日（第二次）', dict(alt_name_en='Henry Breedon Everard', alt_name_zh='亨利·布里登·埃弗拉德')),
        ('R022019', 1978, 1979, T, 'RF; acting president 1 November 1978 – 5 March 1979', '罗得西亚阵线；代理总统，1978年11月1日—1979年3月5日', dict(alt_name_en='Jack William Pithey', alt_name_zh='杰克·威廉·皮西')),
        ('R022020', 1979, 1979, T, 'RF; acting president 5 March – 1 June 1979 (third time)', '罗得西亚阵线；代理总统，1979年3月5日—6月1日（第三次）', dict(alt_name_en='Henry Breedon Everard', alt_name_zh='亨利·布里登·埃弗拉德')),
        ('R023868', 1979, 1979, F, 'UANC; president of Zimbabwe Rhodesia 1 June – 12 December 1979, elected by Parliament', '非洲人国民委员会联合；津巴布韦-罗得西亚总统，1979年6月1日—12月12日，由议会选出', {})]:
    chk(RRH, rid, s, e, CT, nen, nzh, PRES, acting=act, **ext)
d.delete_ruler('R022016', reason='Everard acted 31 December 1975 – 14 January 1976, 14 days: under a month (A.3); noted on Wrathall\'s row', source=SRC[RRH]); N_DEL += 1
chk(RRH, 'R022015', 1970, 1979, CT, 'RF; prime minister from the republic (2 March 1970) to 1 June 1979; from 3 March 1978 a member of the transitional Executive Council of the Internal Settlement',
    '罗得西亚阵线；自共和（1970年3月2日）至1979年6月1日任总理；1978年3月3日起为“内部解决”过渡行政委员会成员', PM, role=HG, alt_name_en='Ian Douglas Smith', alt_name_zh='伊恩·道格拉斯·史密斯')
chk(RRH, 'R023869', 1979, 1979, CT, 'UANC; prime minister of Zimbabwe Rhodesia 1 June – 11/12 December 1979', '非洲人国民委员会联合；津巴布韦-罗得西亚总理，1979年6月1日—12月11/12日', PM, role=HG,
    alt_name_en='Abel Tendekayi Muzorewa', alt_name_zh='阿贝尔·腾德凯伊·穆佐雷瓦')

# --- the Republic of Zimbabwe (parliamentary 1980–1987; presidential; D2 a premier-presidential 2009–2013)
chk(ZWE, 'R022653', 1980, 1987, CT, 'ZANU-PF; ceremonial president 18 April 1980 – 31 December 1987, elected by Parliament (1980, 1986)', '津巴布韦非洲民族联盟—爱国阵线；礼仪性总统，1980年4月18日—1987年12月31日，由议会选出（1980、1986年）',
    PRES, alt_name_en='Canaan Sodindo Banana', alt_name_zh='卡南·索迪恩多·巴纳纳')
chk(ZWE, 'R022654', 1980, 1987, CT, 'ZANU-PF; prime minister 18 April 1980 – 31 December 1987, head of government', '津巴布韦非洲民族联盟—爱国阵线；总理，1980年4月18日—1987年12月31日，政府首脑', PM, role=HG,
    alt_name_en='Robert Gabriel Mugabe', alt_name_zh='罗伯特·加布里埃尔·穆加贝')
chk(ZWE, 'R022655', 1987, 2017, CT, 'ZANU-PF; executive president 31 December 1987 – 21 November 2017, resigned after the army\'s intervention; Mphoko\'s acting presidency (3 days, absent) not entered',
    '津巴布韦非洲民族联盟—爱国阵线；行政总统，1987年12月31日—2017年11月21日，军队干预后辞职；姆波科之代理总统（3日，未在国内）不录', PRES, alt_name_en='Robert Gabriel Mugabe', alt_name_zh='罗伯特·加布里埃尔·穆加贝')
chk(ZWE, 'R022656', 2017, EP, CT, 'ZANU-PF; president from 24 November 2017, elected 2018 and 2023; his term extended to 2030 by the Constitution Amendment (No. 3) Act of 7 July 2026; in office '
    'in November 2026 (news searches)', '津巴布韦非洲民族联盟—爱国阵线；2017年11月24日起任总统，2018与2023年当选；2026年7月7日第3号宪法修正案将其任期延至2030年；2026年11月仍在任（新闻检索）', PRES,
    alt_name_en='Emmerson Dambudzo Mnangagwa', alt_name_zh='埃默森·丹布佐·姆南加古瓦')
add(ZWE, 'Morgan Tsvangirai', '摩根·茨万吉拉伊', 2009, 2013, PB, 'MDC-T; prime minister of the Government of National Unity 11 February 2009 – 11 September 2013 under Amendment No. 19, sharing executive '
    'authority with the president and chairing the Council of Ministers (D2 a; `probable`: the sources read do not settle whether the president could dismiss him)',
    '争取民主变革运动—茨万吉拉伊派；民族团结政府总理，依第19号修正案，2009年2月11日—2013年9月11日，与总统共享行政权并主持部长理事会（D2 a；`probable`：所读资料未能确定总统能否将其免职）', PM, role=HG,
    alt_name_en='Morgan Richard Tsvangirai', alt_name_zh='摩根·理查德·茨万吉拉伊')

# --- the People's Republic of Angola (one-party / communist: party leader + president + prime minister; provisional 1991–1992: head only)
chk(PRA, 'R022272', 1975, 1979, CT, 'President of the MPLA (MPLA-PT from December 1977) to his death (10 September 1979); the constitution made the MPLA\'s president the president of the republic',
    '安人运主席（1977年12月起为安人运—劳动党）至其去世（1979年9月10日）；宪法规定安人运主席为共和国总统', MPLA, role=PL, alt_name_en='António Agostinho Neto', alt_name_zh='安东尼奥·阿戈什蒂纽·内图')
chk(PRA, 'R022273', 1975, 1979, CT, 'MPLA; president of the People\'s Republic 11 November 1975 to his death in Moscow (10 September 1979)', '安人运；人民共和国总统，1975年11月11日至卒于莫斯科（1979年9月10日）', PRES,
    alt_name_en='António Agostinho Neto', alt_name_zh='安东尼奥·阿戈什蒂纽·内图')
chk(PRA, 'R022274', 1979, 1991, CT, 'President of the MPLA-PT from September 1979; the row ends when the MPLA ceased to be the state party (opposition parties legal March 1991, Law 12/91 '
    'May 1991; D4 a); he led the MPLA to 2018', '1979年9月起任安人运—劳动党主席；本行止于安人运不再为国家政党（1991年3月反对党合法，1991年5月第12/91号法；D4 a）；其领导安人运至2018年', MPLA, role=PL,
    alt_name_en='José Eduardo dos Santos', alt_name_zh='若泽·爱德华多·多斯桑托斯')
chk(PRA, 'R022275', 1979, 1992, CT, 'MPLA-PT; acting president from 10 September, president from 21 September 1979 to the Republic (1992; continued in P01331); head of the transitional '
    'government of 1991–1992', '安人运—劳动党；1979年9月10日起代理总统，9月21日起任总统，至共和国（1992年；续见P01331）；1991—1992年过渡政府首脑', PRES, alt_name_en='José Eduardo dos Santos', alt_name_zh='若泽·爱德华多·多斯桑托斯')
add(PRA, 'Lopo do Nascimento', '洛波·多纳西门托', 1975, 1978, CT, 'MPLA; prime minister 11 November 1975 – 9 December 1978, when Neto abolished the office (head of government of the one-party and '
    'communist state); França Van-Dúnem, prime minister from 19 July 1991, falls in the transition of 1991–1992 and is not entered (D4 a)', '安人运；总理，1975年11月11日—1978年12月9日，内图废除该职（一党制与'
    '共产主义国家之政府首脑）；1991年7月19日起任总理之弗兰萨·范杜内姆属1991—1992年过渡期，不录（D4 a）', PM, role=HG, alt_name_en='Lopo Fortunato Ferreira do Nascimento', alt_name_zh='洛波·福尔图纳托·费雷拉·多纳西门托')

# --- the Republic of Angola (president-parliamentary 1992–2010 and presidential from 2010: president only)
chk(AGO, 'R023223', 1992, 2017, CT, 'MPLA; president from the Republic (1992) to 26 September 2017; head of government in fact throughout, the prime ministers of 1992–2010 appointed and '
    'dismissed by him (not entered, S309 D1); president of the MPLA to September 2018', '安人运；自共和国（1992年）至2017年9月26日任总统；始终为实际政府首脑，1992—2010年之总理由其任免（不录，S309 D1）；'
    '至2018年9月任安人运主席', PRES, alt_name_en='José Eduardo dos Santos', alt_name_zh='若泽·爱德华多·多斯桑托斯')
chk(AGO, 'R023224', 2017, EP, CT, 'MPLA; president from 26 September 2017, re-elected 2022; in his last term in November 2026 (news searches)', '安人运；2017年9月26日起任总统，2022年连任；2026年11月处于最后任期（新闻检索）',
    PRES, alt_name_en='João Manuel Gonçalves Lourenço', alt_name_zh='若昂·曼努埃尔·贡萨尔维斯·洛伦索')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {ZMB: (1964, '', XA, ''), RHO: (1965, 1970, XA, XA), RRH: (1970, 1979, XA, XA), ZWE: (1980, '', XA, ''), PRA: (1975, 1992, XA, XA), AGO: (1992, '', XA, '')}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        sp = SPANS[pid_][2] if str(s_) == str(SPANS[pid_][0]) else ''
        ep = SPANS[pid_][3] if str(e_) == str(SPANS[pid_][1]) else ''
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert, sp=sp, ep=ep)
# Zambia
AS(ZMB, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
AS(ZMB, 'language', 'lang.bemba', 'major', 'Bemba, the largest first language (about a third) and the lingua franca of the north and the Copperbelt', '本巴语，第一语言人数最多（约三分之一），北部与铜带省之通用语', PB)
AS(ZMB, 'language', 'lang.chewa', 'minor', 'Nyanja (Chewa), about a sixth, the lingua franca of Lusaka and the east', '尼昂加语（切瓦语），约六分之一，卢萨卡与东部之通用语', PB)
AS(ZMB, 'language', 'lang.tonga_zambia', 'minor', 'Tonga, about a tenth, in the south', '汤加语，约十分之一，在南部', PB)
AS(ZMB, 'ethnic_group', 'eth.bemba', 'major', 'Bemba, about a fifth to a third by census category (21% in 2010)', '本巴人，依人口普查类别约五分之一至三分之一（2010年21%）', PB)
AS(ZMB, 'ethnic_group', 'eth.tonga_zambia', 'minor', 'Tonga, about an eighth (13.6% in 2010)', '汤加人，约八分之一（2010年13.6%）', PB)
AS(ZMB, 'religion', 'rel.protestantism', 'majority', 'Protestants, about three-quarters (75.3% in 2010); Christians over nine-tenths in all, a "Christian nation" by the constitution from 1996 '
   '(the umbrella row left out: the bands of Christianity, Protestants and Catholics would sum past 100%, V23)', '新教徒，约四分之三（2010年75.3%）；基督徒合计逾十分之九，1996年起宪法定为“基督教国家”'
   '（不另录基督教总行：基督教、新教与天主教之分档合计将逾100%，V23）', PB)
AS(ZMB, 'religion', 'rel.catholicism', 'major', 'Catholics, about a fifth (20.2% in 2010)', '天主教徒，约五分之一（2010年20.2%）', PB)
AS(ZMB, 'capital', 'place.lusaka', 'seat', 'Lusaka', '卢萨卡', CT)
GT(ZMB, [(1964, 1972, 'gov.rep.presidential', CT, 'An executive president, head of state and government, with competing parties (A.3 president only)', '兼国家元首与政府首脑之行政总统，多党竞争（A.3仅录总统）'),
         (1972, 1990, 'gov.party', CT, 'UNIP the only legal party from December 1972 (constitution of 25 August 1973) to the legalisation of parties (4 December 1990)', '1972年12月起（1973年8月25日宪法）联合民族独立党为唯一合法政党，至政党合法化（1990年12月4日）'),
         (1990, '', 'gov.rep.presidential', CT, 'Multiparty presidential republic from the legalisation of parties; the office of prime minister abolished on 31 August 1991', '自政党合法化起之多党总统共和国；1991年8月31日废除总理一职')])
# Rhodesia (both polities)
for pid_ in (RHO, RRH):
    AS(pid_, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
    AS(pid_, 'language', 'lang.shona', 'majority', 'Shona, the first language of about seven-tenths', '绍纳语，约十分之七人口之第一语言', PB)
    AS(pid_, 'language', 'lang.northern_ndebele', 'major', 'Ndebele, about a fifth', '恩德贝莱语，约五分之一', PB)
    AS(pid_, 'ethnic_group', 'eth.shona', 'majority', 'Shona, over seven-tenths (WorldStatesmen)', '绍纳人，逾十分之七（WorldStatesmen）', PB)
    AS(pid_, 'ethnic_group', 'eth.northern_ndebele', 'major', 'Ndebele, a fifth to a quarter (WorldStatesmen); the white minority (about 4%) held power', '恩德贝莱人，五分之一至四分之一（WorldStatesmen）；白人少数（约4%）掌权', PB)
    AS(pid_, 'religion', 'rel.christianity', 'majority', 'Christians, about three-quarters (WorldStatesmen); traditional religion widespread beside it', '基督徒，约四分之三（WorldStatesmen）；传统宗教并存且广泛', PB)
    AS(pid_, 'capital', 'place.salisbury', 'seat', 'Salisbury', '索尔兹伯里', CT)
GT(RHO, [(1965, 1970, 'gov.mon.realm', DP, 'The formal form of the constitution of 1965: the Queen (not consenting), an Officer Administering the Government and a prime minister answerable to Parliament (D1 a)',
          '1965年宪法之形式：女王（未同意）、署理政府长官与对议会负责之总理（D1 a）')])
GT(RRH, [(1970, 1979, 'gov.rep.parliamentary', CT, 'A ceremonial president and a prime minister answerable to Parliament (the constitutions of 1969 and 1979)', '礼仪性总统与对议会负责之总理（1969与1979年宪法）')])
# Zimbabwe
AS(ZWE, 'language', 'lang.english', 'official', 'English, official (one of sixteen official languages from 2013)', '英语，官方语言（2013年起为十六种官方语言之一）', CT)
AS(ZWE, 'language', 'lang.shona', 'majority', 'Shona, the first language of about three-quarters', '绍纳语，约四分之三人口之第一语言', PB)
AS(ZWE, 'language', 'lang.northern_ndebele', 'minor', 'Ndebele, about a sixth', '恩德贝莱语，约六分之一', PB)
AS(ZWE, 'ethnic_group', 'eth.shona', 'majority', 'Shona, about three-quarters (82% in the census of 2022, at the band\'s edge)', '绍纳人，约四分之三（2022年人口普查82%，在分档边缘）', PB)
AS(ZWE, 'ethnic_group', 'eth.northern_ndebele', 'minor', 'Ndebele, about a seventh (14% in the census of 2022)', '恩德贝莱人，约七分之一（2022年人口普查14%）', PB)
AS(ZWE, 'religion', 'rel.christianity', 'predominant', 'Christians, about four-fifths or more (85% in 2022, Apostolic and Pentecostal churches the largest)', '基督徒，约五分之四以上（2022年85%，使徒教会与五旬节教会最多）', PB)
A(ZWE, 'capital', 'place.salisbury', 'seat', 1980, 1982, 'Salisbury, renamed Harare on 18 April 1982', '索尔兹伯里，1982年4月18日更名哈拉雷', cert=CT, sp=XA, ep=XA)
A(ZWE, 'capital', 'place.harare', 'seat', 1982, '', 'Harare (the former Salisbury) from 18 April 1982', '哈拉雷（原索尔兹伯里），1982年4月18日起', cert=CT, sp=XA)
GT(ZWE, [(1980, 1987, 'gov.rep.parliamentary', CT, 'The Lancaster House constitution: a ceremonial president and a prime minister answerable to Parliament', '兰开斯特大厦宪法：礼仪性总统与对议会负责之总理'),
         (1987, 2009, 'gov.rep.presidential', CT, 'An executive president, head of state and government, from 31 December 1987', '1987年12月31日起兼国家元首与政府首脑之行政总统'),
         (2009, 2013, 'gov.rep.semi_presidential', PB, 'Premier-presidential under Amendment No. 19: executive authority shared by the president, the prime minister and the cabinet under the Global '
          'Political Agreement (D2 a, as Kenya 2008–2013)', '第19号修正案下之总理—总统制：依全面政治协议由总统、总理与内阁共享行政权（D2 a，同肯尼亚2008—2013年）'),
         (2013, '', 'gov.rep.presidential', CT, 'The constitution of 2013: an executive president without a prime minister; from July 2026 chosen by Parliament (Amendment No. 3)', '2013年宪法：不设总理之行政总统；2026年7月起由议会选出（第3号修正案）')])
# Angola (both polities)
for pid_ in (PRA, AGO):
    AS(pid_, 'language', 'lang.portuguese', 'official', 'Portuguese, the official language and the first language of a growing share (71% speak it, 2014 census)', '葡萄牙语，官方语言，且为日益增多人口之第一语言（2014年人口普查71%使用）', CT)
    AS(pid_, 'language', 'lang.umbundu', 'major', 'Umbundu, the largest African language (about a quarter)', '翁本杜语，最大之非洲语言（约四分之一）', PB)
    AS(pid_, 'language', 'lang.mbundu', 'minor', 'Kimbundu, about a tenth', '金本杜语，约十分之一', PB)
    AS(pid_, 'ethnic_group', 'eth.ovimbundu', 'major', 'Ovimbundu, about three-tenths (29%; up to 37% in older estimates)', '奥文本杜人，约十分之三（29%；旧估计达37%）', PB)
    AS(pid_, 'ethnic_group', 'eth.mbundu', 'major', 'Ambundu, about a quarter (27%), the MPLA\'s heartland', '姆本杜人，约四分之一（27%），安人运之核心地区', PB)
    AS(pid_, 'ethnic_group', 'eth.kongo', 'minor', 'Bakongo, about a seventh (14%)', '巴刚果人，约七分之一（14%）', PB)
    AS(pid_, 'religion', 'rel.christianity', 'predominant', 'Christians, about nine-tenths', '基督徒，约十分之九', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Catholics, about two-fifths, the largest church', '天主教徒，约五分之二，最大教会', PB)
    AS(pid_, 'capital', 'place.luanda', 'seat', 'Luanda', '罗安达', CT)
GT(PRA, [(1975, 1977, 'gov.party', CT, 'The MPLA the only legal party under the constitution of 1975 (D3 a)', '依1975年宪法安人运为唯一合法政党（D3 a）'),
         (1977, 1991, 'gov.party.communist', CT, 'The Marxist-Leninist MPLA-Labour Party from its First Congress (December 1977) to the end of its monopoly (1991)', '自第一次代表大会（1977年12月）至其垄断结束（1991年）之马列主义安人运—劳动党'),
         (1991, 1992, 'gov.provisional', PB, 'The transition under the Bicesse Accords after the legalisation of parties, pending the elections and the new constitution (D4 a)', '政党合法化后比塞斯协议下之过渡，以待选举与新宪法（D4 a）')])
GT(AGO, [(1992, 2010, 'gov.rep.semi_presidential', PB, 'President-parliamentary under the constitution of 1992: a directly elected president with a prime minister whom he appointed and dismissed '
          '(the office vacant 1999–2002); A.3 president only (S309 D1)', '1992年宪法下之总统—议会制：直选总统，总理由其任免（1999—2002年空缺）；A.3仅录总统（S309 D1）'),
         (2010, '', 'gov.rep.presidential', CT, 'The constitution of 2010: the head of the winning list is president, head of state and government, without a prime minister', '2010年宪法：获胜名单之首为总统，兼国家元首与政府首脑，不设总理')])

# ------------------------------------------------------------------ 5. names and relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ZMB, 'official', 'Republic of Zambia', '赞比亚共和国', 1964, '', '', ''),
        (RHO, 'official', 'Rhodesia', '罗得西亚', 1965, 1970, 'The name taken by the colony in October 1964 and kept at the declaration', '殖民地于1964年10月所取之名，宣布独立时沿用'),
        (RRH, 'official', 'Republic of Rhodesia', '罗得西亚共和国', 1970, 1979, 'To 1 June 1979; then Zimbabwe Rhodesia', '至1979年6月1日；其后为津巴布韦-罗得西亚'),
        (ZWE, 'official', 'Republic of Zimbabwe', '津巴布韦共和国', 1980, '', 'WorldStatesmen gives "Zimbabwe" 1980–1991 and from 2013 as the formal style', 'WorldStatesmen以1980—1991年及2013年起之正式称谓为“Zimbabwe”'),
        (PRA, 'official', 'People\'s Republic of Angola', '安哥拉人民共和国', 1975, 1992, 'República Popular de Angola', '葡萄牙语作República Popular de Angola'),
        (AGO, 'official', 'Republic of Angola', '安哥拉共和国', 1992, '', 'República de Angola', '葡萄牙语作República de Angola')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, aen, azh, ac, p, py, pen, pzh, pm='published', pc=PB, am=None):
    return (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc, am)
UNP = lambda c, y, n: (f'UN mid-year estimate for {y}, {n} (enwiki "Demographics of {c}")', f'联合国{y}年年中估计，{n}（英文维基“{c}人口”）')
ZA = ('enwiki "Zambia": 752,614 km²; Cliopatria\'s "Zambia" 747.1', '英文维基“Zambia”：752,614平方公里；Cliopatria“Zambia”为747.1')
ZW = ('enwiki "Zimbabwe": 390,757 km²; Cliopatria\'s "Rhodesia" and "Republic of Zimbabwe" 392.8', '英文维基“Zimbabwe”：390,757平方公里；Cliopatria“Rhodesia”与“Republic of Zimbabwe”为392.8')
AN = ('enwiki "Angola": 1,246,700 km², with Cabinda; UNITA\'s zones counted with the state (S335 C051); Cliopatria\'s "People\'s Republic of Angola" 1,257.4',
      '英文维基“Angola”：1,246,700平方公里，含卡宾达；安盟控制区计入国家（S335 C051）；Cliopatria“People\'s Republic of Angola”为1,257.4')
MEAS = {
    ZMB: [M(752.614, 1970, *ZA, CT, 4.282, 1970, *UNP('Zambia', 1970, '4,282,000')), M(752.614, 1980, *ZA, CT, 5.72, 1980, *UNP('Zambia', 1980, '5,720,000')),
          M(752.614, 1991, *ZA, CT, 7.88, 1991, *UNP('Zambia', 1991, '7,880,000')), M(752.614, 2000, *ZA, CT, 9.891, 2000, *UNP('Zambia', 2000, '9,891,000')),
          M(752.614, 2010, *ZA, CT, 13.792, 2010, *UNP('Zambia', 2010, '13,792,000')), M(752.614, 2020, *ZA, CT, 19.059, 2020, *UNP('Zambia', 2020, '19,059,000')),
          M(752.614, 2022, *ZA, CT, 19.611, 2022, 'census of 2022, 19,610,769 (enwiki "Zambia")', '2022年人口普查，19,610,769（英文维基“Zambia”）', 'census', CT)],
    RHO: [M(390.757, 1968, *ZW, CT, 4.886, 1968, *UNP('Zimbabwe', 1968, '4,886,000'))],
    RRH: [M(390.757, 1975, *ZW, CT, 6.097, 1975, *UNP('Zimbabwe', 1975, '6,097,000')), M(390.757, 1978, *ZW, CT, 6.549, 1978, *UNP('Zimbabwe', 1978, '6,549,000')),
          M(390.757, 1979, *ZW, CT, 6.656, 1979, *UNP('Zimbabwe', 1979, '6,656,000'))],
    ZWE: [M(390.757, 1985, *ZW, CT, 8.691, 1985, *UNP('Zimbabwe', 1985, '8,691,000')), M(390.757, 2000, *ZW, CT, 11.835, 2000, *UNP('Zimbabwe', 2000, '11,835,000')),
          M(390.757, 2011, *ZW, CT, 13.026, 2011, *UNP('Zimbabwe', 2011, '13,026,000')), M(390.757, 2015, *ZW, CT, 14.155, 2015, *UNP('Zimbabwe', 2015, '14,155,000')),
          M(390.757, 2022, *ZW, CT, 15.179, 2022, 'census of 2022, 15,178,957 (enwiki "Demographics of Zimbabwe")', '2022年人口普查，15,178,957（英文维基“津巴布韦人口”）', 'census', CT)],
    PRA: [M(1246.7, 1976, *AN, CT, 7.267, 1976, *UNP('Angola', 1976, '7,267,000')), M(1246.7, 1978, *AN, CT, 7.772, 1978, *UNP('Angola', 1978, '7,772,000')),
          M(1246.7, 1985, *AN, CT, 9.971, 1985, *UNP('Angola', 1985, '9,971,000')), M(1246.7, 1991, *AN, CT, 12.229, 1991, *UNP('Angola', 1991, '12,229,000'))],
    AGO: [M(1246.7, 2000, *AN, CT, 16.394, 2000, *UNP('Angola', 2000, '16,394,000')), M(1246.7, 2008, *AN, CT, 21.692, 2008, *UNP('Angola', 2008, '21,692,000')),
          M(1246.7, 2014, *AN, CT, 25.789, 2014, 'census of 2014, 25,789,024 (enwiki "Demographics of Angola")', '2014年人口普查，25,789,024（英文维基“安哥拉人口”）', 'census', CT),
          M(1246.7, 2024, *AN, CT, 36.605, 2024, 'census of 2024, 36,604,681 (enwiki "Angola")', '2024年人口普查，36,604,681（英文维基“Angola”）', 'census', CT)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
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
# Zambia
ev('Independence of Zambia', '赞比亚独立', 'evt.independence', 1964, 1964, [(ZMB, 'party', ST_), (UK, 'party', '')],
   'Northern Rhodesia became independent as the Republic of Zambia on 24 October 1964, with Kenneth Kaunda as president.', '北罗得西亚于1964年10月24日以赞比亚共和国之名独立，肯尼思·卡翁达任总统。', SRC[ZMB])
ev('One-party state in Zambia', '赞比亚一党制国家', 'evt.constitution', 1972, 1973, [(ZMB, 'party', PH_)],
   'Parliament made UNIP the only legal party (8 December 1972; signed by Kaunda on 13 December); the constitution of 25 August 1973 established "one-party participatory democracy".',
   '议会使联合民族独立党成为唯一合法政党（1972年12月8日；卡翁达于12月13日签署）；1973年8月25日宪法确立“一党参与式民主”。', SRC[ZMB])
ev('1990 Zambian coup attempt', '1990年赞比亚政变未遂', 'evt.coup', 1990, 1990, [(ZMB, 'party', '')],
   'After the food riots of June 1990 Lieutenant Mwamba Luchembe announced Kaunda\'s overthrow on the radio (30 June 1990); the attempt failed within hours.',
   '1990年6月粮食骚乱后，姆旺巴·卢琴贝中尉在电台宣布推翻卡翁达（1990年6月30日）；数小时内即告失败。', SRC[ZMB])
ev('Restoration of multiparty politics in Zambia', '赞比亚恢复多党政治', 'evt.reform', 1990, 1990, [(ZMB, 'party', PH_)],
   'The National Assembly legalised political parties (4 December 1990; Act No. 20 in force 17 December 1990), ending UNIP\'s monopoly.', '国民议会使政党合法化（1990年12月4日；第20号法于1990年12月17日生效），结束联合民族独立党之垄断。', SRC[ZMB])
ev('Zambian general election of 1991', '1991年赞比亚大选', 'evt.election', 1991, 1991, [(ZMB, 'party', PH_)],
   'Frederick Chiluba of the MMD defeated Kaunda with 76% on 31 October 1991 and was inaugurated on 2 November 1991.', '多党民主运动之弗雷德里克·奇卢巴于1991年10月31日以76%击败卡翁达，于1991年11月2日就职。', SRC[ZMB])
ev('1997 Zambian coup attempt', '1997年赞比亚政变未遂', 'evt.coup', 1997, 1997, [(ZMB, 'party', '')],
   'Soldiers led by "Captain Solo" seized the radio station in Lusaka (28 October 1997) and were overpowered the same morning; a state of emergency followed.', '“索洛上尉”率士兵占领卢萨卡电台（1997年10月28日），当日上午即被制服；其后实行紧急状态。', SRC[ZMB])
ev('Zambian general election of 2001', '2001年赞比亚大选', 'evt.election', 2001, 2002, [(ZMB, 'party', PH_)],
   'Levy Mwanawasa of the MMD won a disputed plurality on 27 December 2001 and was inaugurated on 2 January 2002.', '多党民主运动之利维·姆瓦纳瓦萨于2001年12月27日以有争议之相对多数获胜，于2002年1月2日就职。', SRC[ZMB])
ev('Zambian general election of 2011', '2011年赞比亚大选', 'evt.election', 2011, 2011, [(ZMB, 'party', PH_)],
   'Michael Sata of the Patriotic Front defeated Rupiah Banda on 20 September 2011, ending twenty years of MMD rule.', '爱国阵线之迈克尔·萨塔于2011年9月20日击败鲁皮亚·班达，结束多党民主运动二十年之执政。', SRC[ZMB])
ev('Zambian general election of 2021', '2021年赞比亚大选', 'evt.election', 2021, 2021, [(ZMB, 'party', PH_)],
   'Hakainde Hichilema of the UPND defeated Edgar Lungu with 59% on 12 August 2021 and was inaugurated on 24 August 2021.', '国家发展联合党之哈凯恩德·希奇莱马于2021年8月12日以59%击败埃德加·伦古，于2021年8月24日就职。', SRC[ZMB])
ev('Zambian general election of 2026', '2026年赞比亚大选', 'evt.election', 2026, 2026, [(ZMB, 'party', '')],
   'Hichilema was re-elected with 60.49% on 13 August 2026; his rival Brian Mundubile was arrested during the count, and observers found the vote free but not fair. He was sworn in on 1 September 2026.',
   '希奇莱马于2026年8月13日以60.49%连任；其对手布赖恩·蒙杜比莱于计票期间被捕，观察员认为投票自由但不公平。其于2026年9月1日宣誓就职。', SRC[ZMB])
# Rhodesia
ev('Unilateral Declaration of Independence of Rhodesia', '罗得西亚单方面宣布独立', 'evt.independence', 1965, 1965, [(RHO, 'party', ST_), (UK, 'party', '')],
   'Ian Smith\'s cabinet declared Rhodesia independent on 11 November 1965 while professing loyalty to the Queen; Britain declared it illegal and the UN imposed sanctions (mandatory from 1966).',
   '伊恩·史密斯内阁于1965年11月11日宣布罗得西亚独立，同时宣称效忠女王；英国宣布其非法，联合国实施制裁（1966年起为强制）。', SRC[RHO])
ev('Rhodesian Bush War', '罗得西亚丛林战争', 'evt.war', 1964, 1979, [(RHO, 'party', ''), (RRH, 'party', '')],
   'The guerrilla war of ZANU\'s ZANLA and ZAPU\'s ZIPRA against the Rhodesian government (from 1964; intense from December 1972), with raids into Zambia and Mozambique, ended by the Lancaster House ceasefire (December 1979).',
   '津巴布韦非洲民族联盟之津巴布韦非洲民族解放军与津巴布韦非洲人民联盟之津巴布韦人民革命军对罗得西亚政府之游击战争（1964年起；1972年12月起激烈），并袭入赞比亚与莫桑比克，以兰开斯特大厦停火（1979年12月）告终。', SRC[RRH])
ev('Proclamation of the Republic of Rhodesia', '罗得西亚共和国宣告成立', 'evt.constitution', 1969, 1970, [(RHO, 'party', EN_), (RRH, 'party', ST_)],
   'White voters approved a republican constitution in the referendum of 20 June 1969 (61,130 to 14,327); Rhodesia became a republic on 2 March 1970.', '白人选民于1969年6月20日公投中批准共和宪法（61,130票对14,327票）；罗得西亚于1970年3月2日成为共和国。', SRC[RRH])
ev('Internal Settlement', '内部解决', 'evt.treaty', 1978, 1978, [(RRH, 'party', PH_)],
   'Smith signed an agreement with Muzorewa, Sithole and Chirau in Salisbury (3 March 1978) for majority rule with entrenched white safeguards, governed by a transitional Executive Council.',
   '史密斯于索尔兹伯里与穆佐雷瓦、西托莱及奇劳签署协议（1978年3月3日），实行保留白人保障之多数统治，由过渡行政委员会治理。', SRC[RRH])
ev('Zimbabwe Rhodesian general election of 1979', '1979年津巴布韦-罗得西亚大选', 'evt.election', 1979, 1979, [(RRH, 'party', PH_)],
   'Muzorewa\'s UANC won 51 of the 72 African seats in April 1979; the constitution of Zimbabwe Rhodesia took effect on 1 June 1979, with Muzorewa as prime minister.', '穆佐雷瓦之非洲人国民委员会联合于1979年4月赢得72个非洲人议席中之51席；津巴布韦-罗得西亚宪法于1979年6月1日生效，穆佐雷瓦任总理。', SRC[RRH])
ev('Lancaster House Agreement', '兰开斯特大厦协议', 'evt.treaty', 1979, 1979, [(RRH, 'party', EN_), (UK, 'party', '')],
   'At the conference in London (10 September – 15 December 1979) Zimbabwe Rhodesia agreed to return to British rule; Lord Soames arrived as governor on 12 December and the agreement was signed on 21 December 1979.',
   '在伦敦会议（1979年9月10日—12月15日）上津巴布韦-罗得西亚同意复归英国统治；索姆斯勋爵于12月12日抵任总督，协议于1979年12月21日签署。', SRC[RRH])
# Zimbabwe
ev('Independence of Zimbabwe', '津巴布韦独立', 'evt.independence', 1980, 1980, [(ZWE, 'party', ST_), (UK, 'party', '')],
   'After ZANU-PF won the elections of February 1980, Southern Rhodesia became independent as Zimbabwe on 18 April 1980, with Canaan Banana as president and Robert Mugabe as prime minister.',
   '津巴布韦非洲民族联盟—爱国阵线赢得1980年2月选举后，南罗得西亚于1980年4月18日以津巴布韦之名独立，卡南·巴纳纳任总统，罗伯特·穆加贝任总理。', SRC[ZWE])
ev('Gukurahundi', '古库拉洪迪', 'evt.mass_atrocity', 1983, 1987, [(ZWE, 'party', '')],
   'The army\'s Fifth Brigade killed thousands of Ndebele civilians in Matabeleland and the Midlands (1983–1987) during the campaign against ZAPU "dissidents".', '陆军第五旅于打击津巴布韦非洲人民联盟“异见者”期间在马塔贝莱兰与中部省杀害数以千计之恩德贝莱平民（1983—1987年）。', SRC[ZWE])
ev('Executive presidency of Zimbabwe', '津巴布韦行政总统制', 'evt.constitution', 1987, 1987, [(ZWE, 'party', PH_)],
   'After the Unity Accord merging ZAPU into ZANU-PF (22 December 1987), Amendment No. 7 abolished the office of prime minister and Mugabe became executive president (31 December 1987).',
   '统一协议将津巴布韦非洲人民联盟并入津巴布韦非洲民族联盟—爱国阵线（1987年12月22日）后，第7号修正案废除总理一职，穆加贝成为行政总统（1987年12月31日）。', SRC[ZWE])
ev('Fast-track land reform in Zimbabwe', '津巴布韦快速土地改革', 'evt.reform', 2000, 2002, [(ZWE, 'party', '')],
   'After the defeat of the government\'s draft constitution in February 2000, war veterans occupied white-owned farms and the government seized most commercial farmland (2000–2002), followed by economic collapse and hyperinflation.',
   '2000年2月政府宪法草案遭否决后，退伍军人占领白人农场，政府征收大部分商业农地（2000—2002年），其后经济崩溃，恶性通胀。', SRC[ZWE])
ev('Global Political Agreement', '全面政治协议', 'evt.treaty', 2008, 2009, [(ZWE, 'party', PH_)],
   'After the disputed elections of 2008, Mugabe, Tsvangirai and Mutambara signed a power-sharing agreement (15 September 2008); Amendment No. 19 took effect and Tsvangirai became prime minister (February 2009).',
   '2008年有争议之选举后，穆加贝、茨万吉拉伊与穆坦巴拉签署分权协议（2008年9月15日）；第19号修正案生效，茨万吉拉伊出任总理（2009年2月）。', SRC[ZWE])
ev('Constitution of Zimbabwe of 2013', '2013年津巴布韦宪法', 'evt.constitution', 2013, 2013, [(ZWE, 'party', PH_)],
   'Approved in the referendum of 16 March 2013 and in force from 22 May 2013, the constitution abolished the office of prime minister after the elections of 31 July 2013.', '经2013年3月16日公投通过，2013年5月22日生效，该宪法于2013年7月31日选举后废除总理一职。', SRC[ZWE])
ev('2017 Zimbabwean coup d\'état', '2017年津巴布韦政变', 'evt.coup', 2017, 2017, [(ZWE, 'party', PH_)],
   'The army under Constantino Chiwenga took control (14–15 November 2017) after Mugabe dismissed Mnangagwa; Mugabe resigned on 21 November and Mnangagwa was sworn in on 24 November 2017.',
   '穆加贝解除姆南加古瓦职务后，康斯坦丁诺·奇文加领导之军队控制局势（2017年11月14—15日）；穆加贝于11月21日辞职，姆南加古瓦于2017年11月24日宣誓就职。', SRC[ZWE])
ev('Constitution of Zimbabwe Amendment (No. 3) Act, 2026', '2026年津巴布韦宪法第3号修正案', 'evt.constitution', 2026, 2026, [(ZWE, 'party', '')],
   'Passed by Parliament in June 2026 and signed on 7 July 2026, it lengthened the presidential and parliamentary terms from five to seven years for the incumbents, postponed the elections from 2028 to 2030 and gave the choice of president to Parliament.',
   '议会于2026年6月通过、7月7日签署，将现任总统与议会之任期由五年延至七年，选举由2028年推迟至2030年，并由议会选举总统。', SRC[ZWE])
d.link_event('E07004', ZWE, 'party', source=SRC[ZWE]); d.link_event('E07004', AGO, 'party', source=SRC[AGO])
d.link_event('E07383', RRH, 'party', source=SRC[RRH]); d.link_event('E07383', ZWE, 'party', source=SRC[ZWE])
# Angola
ev('Independence of Angola', '安哥拉独立', 'evt.independence', 1975, 1975, [(PRA, 'party', ST_)],
   'Agostinho Neto proclaimed the People\'s Republic of Angola in Luanda on 11 November 1975, as the Portuguese left; UNITA and the FNLA proclaimed a rival republic at Huambo and Ambriz.',
   '葡萄牙人撤离之际，阿戈什蒂纽·内图于1975年11月11日在罗安达宣布成立安哥拉人民共和国；安盟与安解阵于万博与安布里什宣布成立对立之共和国。', SRC[PRA])
ev('Angolan Civil War', '安哥拉内战', 'evt.civil_war', 1975, 2002, [(PRA, 'party', ''), (AGO, 'party', '')],
   'The war of the MPLA government, backed by Cuba and the Soviet Union, against UNITA (and to 1978 the FNLA), backed by South Africa and the United States, interrupted by the Bicesse (1991–1992) and Lusaka (1994–1998) peace processes, until Savimbi\'s death (2002).',
   '古巴与苏联支持之安人运政府对南非与美国支持之安盟（及至1978年之安解阵）之战争，其间有比塞斯（1991—1992年）与卢萨卡（1994—1998年）和平进程，至萨文比之死（2002年）止。', SRC[AGO])
ev('Nitista coup attempt', '尼托派政变未遂', 'evt.coup', 1977, 1977, [(PRA, 'party', '')],
   'Supporters of the dismissed interior minister Nito Alves rose in Luanda (27 May 1977); Cuban troops put the rising down and thousands of suspected Nitistas were killed in the purge.', '被免职之内政部长尼托·阿尔维斯之支持者在罗安达起事（1977年5月27日）；古巴军队平定之，数以千计之嫌疑尼托派在清洗中被杀。', SRC[PRA])
ev('First Congress of the MPLA', '安人运第一次代表大会', 'evt.reform', 1977, 1977, [(PRA, 'party', PH_)],
   'The congress of December 1977 made the MPLA a Marxist-Leninist vanguard party, the MPLA-Labour Party (MPLA-PT).', '1977年12月之代表大会使安人运成为马列主义先锋党，即安人运—劳动党。', SRC[PRA])
ev('Death of Agostinho Neto', '阿戈什蒂纽·内图去世', 'evt.succession', 1979, 1979, [(PRA, 'party', PH_)],
   'Neto died in Moscow on 10 September 1979; José Eduardo dos Santos succeeded him as president of the MPLA-PT and of the republic (21 September 1979).', '内图于1979年9月10日卒于莫斯科；若泽·爱德华多·多斯桑托斯继任安人运—劳动党主席与共和国总统（1979年9月21日）。', SRC[PRA])
ev('Battle of Cuito Cuanavale', '奎托夸纳瓦莱战役', 'evt.battle', 1987, 1988, [(PRA, 'party', ''), (RSA, 'party', '')],
   'The Angolan and Cuban defence of Cuito Cuanavale against UNITA and the South African Defence Force (November 1987 – March 1988), followed by the Cuban advance in the south-west, led to the negotiations of 1988.',
   '安哥拉与古巴军队抵御安盟与南非国防军进攻、坚守奎托夸纳瓦莱（1987年11月—1988年3月），其后古巴军队推进西南，促成1988年之谈判。', SRC[PRA])
ev('New York Accords', '纽约协议', 'evt.treaty', 1988, 1988, [(PRA, 'party', ''), (RSA, 'party', '')],
   'Angola, Cuba and South Africa signed the accords on 22 December 1988: Namibia\'s independence under Resolution 435 and the withdrawal of the Cuban troops from Angola (completed May 1991).', '安哥拉、古巴与南非于1988年12月22日签署协议：依第435号决议实现纳米比亚独立，古巴军队撤出安哥拉（1991年5月完成）。', SRC[PRA])
ev('Bicesse Accords', '比塞斯协议', 'evt.treaty', 1991, 1991, [(PRA, 'party', PH_)],
   'Dos Santos and Savimbi signed the peace accords at Bicesse near Lisbon (31 May 1991): a ceasefire, a joint army and multiparty elections; opposition parties had been legalised (March 1991) and Law 12/91 (May 1991) made Angola a multiparty state.',
   '多斯桑托斯与萨文比于里斯本附近之比塞斯签署和平协议（1991年5月31日）：停火、联合军队与多党选举；反对党已合法化（1991年3月），第12/91号法（1991年5月）使安哥拉成为多党国家。', SRC[PRA])
ev('Angolan constitutional revision of 1992', '1992年安哥拉修宪', 'evt.constitution', 1992, 1992, [(PRA, 'party', EN_), (AGO, 'party', ST_)],
   'The People\'s Assembly approved the revision on 25 August 1992 (in force 16 September 1992): the Republic of Angola, a multiparty state with a directly elected president.', '人民议会于1992年8月25日通过修宪（1992年9月16日生效）：安哥拉共和国，直选总统之多党国家。', SRC[AGO])
ev('Angolan general election of 1992', '1992年安哥拉大选', 'evt.election', 1992, 1992, [(AGO, 'party', '')],
   'Dos Santos won 49.57% and Savimbi 40.6% on 29–30 September 1992; UNITA rejected the result, the run-off was never held and the war resumed (Halloween massacre, October–November 1992).', '1992年9月29—30日多斯桑托斯得49.57%，萨文比得40.6%；安盟拒绝结果，第二轮从未举行，战争重启（“万圣节屠杀”，1992年10—11月）。', SRC[AGO])
ev('Lusaka Protocol', '卢萨卡议定书', 'evt.treaty', 1994, 1994, [(AGO, 'party', '')],
   'The government and UNITA signed the protocol in Lusaka (20 November 1994); a unity government followed (1997), but the war resumed in December 1998.', '政府与安盟于卢萨卡签署议定书（1994年11月20日）；其后组成团结政府（1997年），然战争于1998年12月重启。', SRC[AGO])
ev('Luena Memorandum of Understanding', '卢埃纳谅解备忘录', 'evt.treaty', 2002, 2002, [(AGO, 'party', PH_)],
   'After Savimbi was killed in Moxico (22 February 2002), the army and UNITA signed the ceasefire memorandum at Luena (4 April 2002), ending the civil war.', '萨文比于莫希科被击毙（2002年2月22日）后，军队与安盟于卢埃纳签署停火备忘录（2002年4月4日），内战结束。', SRC[AGO])
ev('Constitution of Angola of 2010', '2010年安哥拉宪法', 'evt.constitution', 2010, 2010, [(AGO, 'party', PH_)],
   'The constitution in force from 5 February 2010 abolished the office of prime minister and the direct election of the president: the head of the list that wins the legislative election becomes president.', '2010年2月5日生效之宪法废除总理一职与总统直选：赢得立法选举之名单之首成为总统。', SRC[AGO])
ev('Angolan general election of 2017', '2017年安哥拉大选', 'evt.election', 2017, 2017, [(AGO, 'party', PH_)],
   'The MPLA won 61% on 23 August 2017 with João Lourenço at the head of its list; dos Santos stepped down and Lourenço was inaugurated on 26 September 2017.', '安人运于2017年8月23日以若昂·洛伦索为名单之首赢得61%；多斯桑托斯卸任，洛伦索于2017年9月26日就职。', SRC[AGO])
ev('Angolan general election of 2022', '2022年安哥拉大选', 'evt.election', 2022, 2022, [(AGO, 'party', '')],
   'The MPLA won 51% on 24 August 2022, its narrowest result, against UNITA\'s 44%; Lourenço began his second and last term on 15 September 2022.', '安人运于2022年8月24日以51%对安盟44%获胜，为其最微弱之结果；洛伦索于2022年9月15日开始其第二个亦即最后一个任期。', SRC[AGO])

# ------------------------------------------------------------------ 8. administrations (W10; S335 C046)
AD = []
AD.append(d.add_administration(name_en='Southern Rhodesia under the British South Africa Company (1890–1923)', name_zh='英国南非公司治下之南罗得西亚（1890—1923年）', type='protectorate', start=1890, end=1923,
    start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id=MTH, present_day_codes='ZWE', wikidata='Q5155572', certainty=CT, source=X2(W, RHW, WSR),
    note_en='W10 (S344; S335 C046): the chartered company\'s territory south of the Zambezi, from the Pioneer Column\'s flag at Fort Salisbury (13 September 1890), the British '
            'protectorate over Mashonaland and Matabeleland (9 May 1891), the conquest of Mthwakazi (1893–1894, P00993 ends 1894) and the risings of 1896–1897, united as Southern '
            'Rhodesia (1898–1901) under the company\'s administrators, until the referendum of 1922 and the annexation by the Crown (12 September 1923; responsible government from 1 '
            'October 1923, A0804). Counted with the United Kingdom.',
    note_zh='W10（S344；S335 C046）：特许公司于赞比西河以南之领地，自先锋纵队在索尔兹伯里堡升旗（1890年9月13日）、英国对马绍纳兰与马塔贝莱兰之保护（1891年5月9日）、征服姆特瓦卡兹（1893—1894年，P00993'
            '止于1894年）与1896—1897年起义，在公司行政长官治下合为南罗得西亚（1898—1901年），至1922年公投与王室兼并（1923年9月12日；1923年10月1日起实行责任政府，A0804）。计入英国。'))
AD.append(d.add_administration(name_en='Southern Rhodesia (self-governing colony, 1923–1965)', name_zh='南罗得西亚（自治殖民地，1923—1965年）', type='colony', start=1923, end=1965,
    start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='ZWE', wikidata='Q750583', certainty=CT, source=X2(W, RHW, WSR),
    note_en='W10 (S344; S335 C046): the self-governing colony from the constitution of 1 October 1923, with premiers and prime ministers (Coghlan, Moffat, Huggins, Todd, Whitehead, '
            'Field, Smith) answerable to a Parliament elected on a qualified, mostly white franchise, the governor holding reserved powers and Britain the foreign relations (I2 T1, as '
            'the dominions before the Statute of Westminster); part of the Federation of Rhodesia and Nyasaland (1953–1963, A0805); called Rhodesia from October 1964; until the '
            'Unilateral Declaration of Independence (11 November 1965), when Rhodesia (P01204) began. Counted with the United Kingdom.',
    note_zh='W10（S344；S335 C046）：自1923年10月1日宪法起之自治殖民地，总理（科格伦、莫法特、哈金斯、托德、怀特黑德、菲尔德、史密斯）对以资格限制、以白人为主之选举权选出之议会负责，总督保留权力，'
            '英国掌外交（I2 T1，同《威斯敏斯特法》之前之自治领）；1953—1963年属罗得西亚和尼亚萨兰联邦（A0805）；1964年10月起称罗得西亚；至单方面宣布独立（1965年11月11日），罗得西亚（P01204）自此开始。计入英国。'))
AD.append(d.add_administration(name_en='Federation of Rhodesia and Nyasaland (1953–1963)', name_zh='罗得西亚和尼亚萨兰联邦（1953—1963年）', type='colony', start=1953, end=1963,
    start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='ZWE;ZMB;MWI', wikidata='Q654342', certainty=CT, source=X2(W, RHW, WSR, WSZ),
    note_en='W10 (S344; carried from G15): the Central African Federation of the self-governing colony of Southern Rhodesia (A0804) and the protectorates of Northern Rhodesia (A0780) '
            'and Nyasaland (A0753), established on 1 August 1953 with a governor-general and federal prime ministers (Huggins, Welensky), their constitutional status "not affected"; '
            'Nyasaland\'s emergency of 1959 and the Monckton Commission, Nyasaland\'s and Northern Rhodesia\'s secession, dissolved on 31 December 1963. Overlaps the three '
            'administrations it federated; counted with the United Kingdom.',
    note_zh='W10（S344；自G15转入）：由自治殖民地南罗得西亚（A0804）与北罗得西亚（A0780）、尼亚萨兰（A0753）两保护地组成之中非联邦，1953年8月1日成立，设总督与联邦总理（哈金斯、韦伦斯基），'
            '各领地之宪制地位“不受影响”；1959年尼亚萨兰紧急状态与蒙克顿委员会，尼亚萨兰与北罗得西亚退出，1963年12月31日解散。与其所联合之三治理区重叠；计入英国。'))
AD.append(d.add_administration(name_en='Southern Rhodesia (British governor, 1979–1980)', name_zh='南罗得西亚（英国总督，1979—1980年）', type='colony', start=1979, end=1980,
    start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='ZWE', wikidata='', certainty=CT, source=X2(W, RHW, WSR),
    note_en='W10 (S344; S335 C046): the colony restored when Zimbabwe Rhodesia\'s Parliament voted to return to British rule and Lord Soames arrived as governor with full legislative '
            'and executive authority (12 December 1979), under the Lancaster House Agreement (21 December 1979), with the Commonwealth Monitoring Force and the elections of February '
            '1980, until independence as Zimbabwe (18 April 1980, P01280). Counted with the United Kingdom.',
    note_zh='W10（S344；S335 C046）：津巴布韦-罗得西亚议会表决复归英国统治、索姆斯勋爵以全部立法与行政权抵任总督（1979年12月12日）后恢复之殖民地，依兰开斯特大厦协议（1979年12月21日），英联邦监督部队与1980年2月选举，'
            '至以津巴布韦之名独立（1980年4月18日，P01280）。计入英国。'))

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21; the A7 screen, S335)
for pid_, name, rel_, q, nen, nzh in [
        (ZMB, 'Zambia', 'same', 'Q953', 'Layer 1967–2024 (747.1); the data has 1964– (date_check: start +3)', '图层1967—2024年（747.1）；本数据自1964年起（date_check：起始+3）'),
        (RHO, 'Rhodesia', 'part', 'Q217169', 'The layer 1967–1978 (392.8) covers this realm and the republic (P01227); this polity is 1965–1970 (date_check: start +2)',
         '图层1967—1978年（392.8）涵盖本王国与共和国（P01227）；本政体为1965—1970年（date_check：起始+2）'),
        (RRH, 'Rhodesia', 'part', 'Q217169', 'The layer 1967–1978 includes the realm\'s years (P01204); this polity is 1970–1979', '图层1967—1978年含王国之年份（P01204）；本政体为1970—1979年'),
        (RRH, 'Zimbabwe Rhodesia', 'part', 'Q890120', 'The layer 1979–1982 is this polity\'s last phase (1979) and runs on into Zimbabwe (date_check: end +3)', '图层1979—1982年为本政体最后阶段（1979年），并延入津巴布韦（date_check：终止+3）'),
        (ZWE, 'Republic of Zimbabwe', 'same', 'Q954', 'Layer 1983–2024 (392.8); the data has 1980– (date_check: start +3; the layer "Zimbabwe Rhodesia" covers 1979–1982)',
         '图层1983—2024年（392.8）；本数据自1980年起（date_check：起始+3；图层“Zimbabwe Rhodesia”涵盖1979—1982年）'),
        (PRA, 'People\'s Republic of Angola', 'part', 'Q916', 'The layer 1976–2024 (1,257.4) covers the People\'s Republic and the Republic; this polity is 1975–1992 (date_check: start +1)',
         '图层1976—2024年（1,257.4）涵盖人民共和国与共和国；本政体为1975—1992年（date_check：起始+1）'),
        (AGO, 'People\'s Republic of Angola', 'part', 'Q916', 'The layer 1976–2024 is mis-named for the Republic\'s years; this polity is from 1992', '图层1976—2024年于共和国年份名称有误；本政体自1992年起')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. flags (§7c): the national flags (Commons files checked through the enwiki API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (ZMB, 1964, 1996, 'Flag of Zambia (1964–1996).svg', 'Flag of Zambia', '赞比亚国旗', CT, 'Green with the eagle and the red, black and orange bars, adopted at independence (24 October 1964)', '绿底饰鹰及红、黑、橙三条，独立时采用（1964年10月24日）'),
        (ZMB, 1996, '', 'Flag of Zambia.svg', 'Flag of Zambia', '赞比亚国旗', CT, 'The same design in a brighter green, adopted in 1996 (WorldStatesmen)', '同一图案改用较亮之绿色，1996年采用（WorldStatesmen）'),
        (RHO, 1965, 1968, 'Flag of Rhodesia (1964–1968).svg', 'Flag of Rhodesia', '罗得西亚国旗', CT, 'The sky-blue ensign with the Union Jack and the arms, kept from the colony to 11 November 1968 (WorldStatesmen)', '饰英国国旗与纹章之天蓝色旗，沿用殖民地旗帜至1968年11月11日（WorldStatesmen）'),
        (RHO, 1968, 1970, 'Flag of Rhodesia (1968–1979).svg', 'Flag of Rhodesia', '罗得西亚国旗', CT, 'The green-white-green flag with the arms, from 11 November 1968', '饰纹章之绿白绿旗，1968年11月11日起'),
        (RRH, 1970, 1979, 'Flag of Rhodesia (1968–1979).svg', 'Flag of Rhodesia', '罗得西亚国旗', CT, 'The green-white-green flag of 1968, kept by the republic to 2 September 1979', '1968年之绿白绿旗，共和国沿用至1979年9月2日'),
        (RRH, 1979, 1979, 'Flag of Zimbabwe Rhodesia.svg', 'Flag of Zimbabwe Rhodesia', '津巴布韦-罗得西亚国旗', CT, 'The flag with the Zimbabwe Bird adopted on 2 September 1979, to 12 December 1979 (WorldStatesmen)', '饰津巴布韦鸟之国旗，1979年9月2日采用，至1979年12月12日（WorldStatesmen）'),
        (ZWE, 1980, '', 'Flag of Zimbabwe.svg', 'Flag of Zimbabwe', '津巴布韦国旗', CT, 'The seven stripes with the red star and the Zimbabwe Bird, adopted at independence (18 April 1980)', '饰红星与津巴布韦鸟之七条纹旗，独立时采用（1980年4月18日）'),
        (PRA, 1975, 1992, 'Flag of Angola.svg', 'Flag of Angola', '安哥拉国旗', CT, 'Red and black with the cog, machete and star, adopted at independence (11 November 1975)', '红黑两色饰齿轮、砍刀与星，独立时采用（1975年11月11日）'),
        (AGO, 1992, '', 'Flag of Angola.svg', 'Flag of Angola', '安哥拉国旗', CT, 'The flag of 1975, kept by the Republic (a new design proposed in 2003 was not adopted)', '1975年之国旗，共和国沿用（2003年提出之新图案未获采用）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
SMALL = g('C', 'Modest army for the region.', '在本地区属中等之军队。')
COP = g('C', 'Copper-export economy.', '铜出口经济。')
RTEC = g('C', 'Settler industry and farming techniques.', '移民之工业与农业技术。')
RMIL = g('B', 'Effective counter-insurgency forces.', '有效之反游击部队。')
WAR = g('D', 'War, displacement and famine.', '战争、流离与饥荒。')
RT = {
  ZMB: [CC(g('B', 'Copper boom and nationalisation.', '铜价繁荣与国有化。'), SMALL, OR, OR, g('C', 'Multiparty presidential rule.', '多党总统制统治。'), g('C', 'Schools and clinics expanded.', '学校与诊所扩充。')),
        CC(g('D', 'Copper slump, debt and shortages.', '铜价下跌、债务与短缺。'), SMALL, OR, OR, g('D', 'One-party state, detentions.', '一党制国家，拘押。'), g('D', 'Falling incomes; food riots.', '收入下降；粮食骚乱。')),
        CC(g('D', 'Debt crisis and adjustment.', '债务危机与调整。'), SMALL, OR, OR, g('C', 'Peaceful opening to parties.', '和平开放政党。'), POOR),
        CC(g('D', 'Privatisation and job losses.', '私有化与失业。'), SMALL, OR, OR, g('C', 'Electoral democracy with abuses.', '有滥权之选举民主。'), g('D', 'AIDS epidemic and poverty.', '艾滋病流行与贫困。')),
        CC(g('C', 'Copper boom and debt relief.', '铜价繁荣与债务减免。'), SMALL, OR, OR, g('C', 'Democracy; anti-corruption drive.', '民主；反腐运动。'), g('D', 'AIDS and rural poverty.', '艾滋病与农村贫困。')),
        CC(g('C', 'Growth then debt default.', '增长后债务违约。'), SMALL, OR, OR, g('C', 'Democracy eroded under Lungu.', '伦古治下民主受侵蚀。'), POOR),
        CC(g('C', 'Debt restructuring; mining investment.', '债务重组；矿业投资。'), SMALL, OR, OR, g('C', 'Elected; rival jailed in 2026.', '民选；2026年对手入狱。'), POOR)],
  RHO: [CC(g('C', 'Sanctions-busting diversification.', '规避制裁之多元化。'), RMIL, OR, RTEC, g('D', 'Unrecognised white-minority rule.', '未获承认之白人少数统治。'), g('D', 'Racial segregation of land and jobs.', '土地与职业之种族隔离。'))],
  RRH: [CC(g('C', 'Growth under sanctions, then decline.', '制裁下增长，其后衰退。'), RMIL, OR, RTEC, g('D', 'White-minority republic, emergency rule.', '白人少数共和国，紧急状态统治。'), g('D', 'Segregation; war in the countryside.', '隔离；农村战争。')),
        CC(g('D', 'War economy in decline.', '衰退之战争经济。'), RMIL, OR, RTEC, g('D', 'Internal settlement amid war.', '战争中之内部解决。'), WAR),
        CC(g('D', 'War economy in decline.', '衰退之战争经济。'), RMIL, OR, RTEC, g('D', 'Unrecognised majority government.', '未获承认之多数政府。'), WAR)],
  ZWE: [CC(g('B', 'Diversified farming and industry.', '多元之农业与工业。'), g('C', 'Integrated army; Gukurahundi.', '整合之军队；古库拉洪迪。'), OR, OR, g('C', 'Elected; massacres in Matabeleland.', '民选；马塔贝莱兰屠杀。'), g('B', 'Schools and clinics for all.', '普及学校与诊所。')),
        CC(g('D', 'Land seizures and hyperinflation.', '土地征收与恶性通胀。'), g('C', 'Congo intervention.', '干预刚果。'), OR, OR, g('D', 'Authoritarian one-party dominance.', '威权之一党独大。'), g('D', 'AIDS, emigration and hunger.', '艾滋病、移民与饥饿。')),
        CC(g('C', 'Dollarisation and recovery.', '美元化与复苏。'), SMALL, OR, OR, g('C', 'Power-sharing government.', '分权政府。'), POOR),
        CC(g('D', 'Cash shortages and stagnation.', '现金短缺与停滞。'), SMALL, OR, OR, g('D', 'Authoritarian rule, faction strife.', '威权统治，派系斗争。'), POOR),
        CC(g('D', 'Currency instability.', '货币不稳。'), SMALL, OR, OR, g('D', 'Military-backed rule; terms extended.', '军方支持之统治；任期延长。'), POOR)],
  PRA: [CC(g('D', 'Exodus of Portuguese settlers; collapse.', '葡萄牙移民外逃；崩溃。'), g('C', 'FAPLA with Cuban troops.', '人民武装力量与古巴军队。'), OR, OR, g('D', 'One-party rule and purge.', '一党统治与清洗。'), WAR),
        CC(g('C', 'Oil revenues from Cabinda.', '卡宾达之石油收入。'), g('B', 'Soviet-armed army with Cubans.', '苏联武装之军队与古巴军。'), OR, OR, g('D', 'Communist party-state.', '共产党国家。'), WAR),
        CC(g('C', 'Oil enclave; ruined farming.', '石油飞地；农业凋敝。'), g('B', 'Large army; Cuito Cuanavale.', '庞大军队；奎托夸纳瓦莱。'), OR, OR, g('D', 'Communist party-state at war.', '战争中之共产党国家。'), WAR),
        CC(g('C', 'Oil; market reforms begin.', '石油；市场改革开始。'), g('B', 'Large army demobilising.', '复员中之庞大军队。'), OR, OR, g('C', 'Transition to multiparty elections.', '向多党选举过渡。'), WAR)],
  AGO: [CC(g('C', 'Oil and diamonds funding war.', '石油与钻石支撑战争。'), g('B', 'Large army; Congo interventions.', '庞大军队；干预刚果。'), OR, OR, g('D', 'War and presidential dominance.', '战争与总统独大。'), WAR),
        CC(g('B', 'Oil boom, rapid growth.', '石油繁荣，快速增长。'), g('B', 'Large regional army.', '庞大之地区军队。'), OR, OR, g('D', 'Dominant party, corruption.', '一党独大，腐败。'), POOR),
        CC(g('B', 'Oil economy, then slump.', '石油经济，其后低迷。'), g('B', 'Large regional army.', '庞大之地区军队。'), OR, OR, g('D', 'Presidential dominance, corruption.', '总统独大，腐败。'), POOR),
        CC(g('C', 'Debt reduction, falling oil output.', '削减债务，石油产量下降。'), g('B', 'Large regional army.', '庞大之地区军队。'), OR, OR, g('C', 'Dominant party; narrow 2022 vote.', '一党独大；2022年险胜。'), POOR)]}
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', AD)
