"""S354 — S3-G18-B2: the Dominican Republic, Cuba, Jamaica and the Bahamas. The First, Second and Third Dominican Republics (P00998,
P01026, P01210), the Republic of Cuba (P01051) and the Socialist Republic (P01159), Jamaica (P01190) and the Commonwealth of the Bahamas
(P01242) re-phased by government type and their ruler lists checked; the Leeward and Windward Maroons of Jamaica added (the maroon-treaty
reading, v1.64 S345 R3 a); the Republic of Cuba in Arms and the Spanish maroons of 1655–1663 recorded; Spanish, French and US Santo Domingo,
Spanish and US Cuba, Spanish and US Puerto Rico, Spanish and British Jamaica and the British Bahamas as administrations (W10).
Standards v1.65 (R1 a, R2 a of S352; v1.64 R3 a; v1.57 I3 note; S217 R3 a; S309 D1; v1.14 (3); the S328 labels).
Every ruler row checked against the English Wikipedia ("List of presidents of the Dominican Republic", "List of heads of state of Cuba",
"List of prime ministers of Cuba", "First Secretary of the Communist Party of Cuba", "Governor-General of Jamaica", "Prime Minister of Jamaica",
"Governor-General of the Bahamas", "Prime Minister of the Bahamas") and an independent list: WorldStatesmen "Dominican Republic", "Cuba",
"Jamaica" (Jamaica.htm) and "Bahamas", read 2026-12-01; office changes after June 2026 checked by web search (Díaz-Canel and Marrero in office in
November 2026; Davis re-elected on 12 May 2026 and sworn in on 14 May; Allen governor-general of Jamaica in July 2026).
PROPOSED 2026-12-01 (S354). Report notes/sessions/2026-12-01-S354-G18-B2.md. Templates: changes/S353_G18_B1.py, changes/S351_G17_B6.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Leeward Maroons (S352 C011): 'a' added c. 1690–1740 (Cudjoe's Akan-style polity in the Cockpit Country; the treaty of 1 March 1739 read
     as a protection treaty, ending the polity in 1740 when the colony first acted on it, sending Cudjoe's forces against the Windward Maroons;
     nominal end 1796) | 'b' the end at the first recorded superintendent's order (1764: the governor gave Trelawny Town's badge to Lewis).
  D2 The Windward Maroons (C011): 'a' added c. 1720–1746, disputed (Nanny and Quao's shared leadership in the Blue Mountains; the treaty of
     1740; the superintendents replaced Quao at Crawford's Town c. 1746) | 'b' non_polity (no single government; −1 polity).
  D3 The Spanish maroons of Juan de Bolas and Juan de Serras (1655–1663): 'a' non_polity (bands acting for Spain, then the treaty of 1663) | 'b' —.
  D4 The Republic of Cuba in Arms (C022): 'a' i3 (no stable territory: "a civil authority accompanying the Liberation Army", v1.57) | 'b' added
     1895–1898 (+1 polity).
  D5 The First Dominican Republic (1844–1861): 'a' gov.auth (Santana's dictatorial powers under art. 210 of the constitution of 1844), one phase |
     'b' gov.rep.presidential.
  D6 Valverde's Cibao government (1857–1858): 'a' a rival_claimant row (22 July 1857 – 12 June 1858), then head of state to 27 July 1858 |
     'b' one head-of-state row from 1857.
  D7 The Second Dominican Republic: 'a' five phases (the Restoration government; the caudillo wars; the Blue governments; Heureaux; 1899–1916) |
     'b' three phases (−2).
  D8 The Third Republic, 1961–1966: 'a' four short phases by government type (the Council of State; Bosch; the Triumvirate; the civil war and
     García-Godoy) | 'b' one provisional phase (−3).
  D9 The civil war of 1965: 'a' Imbert's Government of National Reconstruction as head of state (disputed), Caamaño as rival claimant | 'b' both
     heads of state.
  D10 Effective rulers: 'a' Rafael Trujillo (1938–1942, 1952–1961), Ramfis Trujillo (1961) and Batista (1933–1939) entered as effective_ruler |
      'b' noted only (−4 rows).
  D11 Cuba 1940–1952 (S309 D1): 'a' semi-presidential, president-parliamentary (the president appointed and removed the prime minister):
      president only | 'b' premier-presidential (+9 prime-minister rows).
  D12 The Cuban revolution: 'a' the revolutionary government gov.auth 1959–1961, a communist state from 1961 (the socialist character proclaimed,
      the ORI) | 'b' communist from 1965 (the PCC).
  D13 Cuba 1976–2019: 'a' the presidents of the Council of Ministers entered as heads of government beside the head-of-state rows, Raúl Castro
      acting 2006–2008 | 'b' not entered (−4 rows).
  D14 The realms: 'a' Jamaica four phases, the Bahamas three, at the elections that changed the governing party for a decade or more | 'b' one
      phase each (−5).
  D15 Administrations (W10): 'a' thirteen rows (A0847–A0859) | 'b' —.
Run from the repo root:  python changes/S354_G18_B2.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S354')
DATE = '2026-12-01'
W = 'enwiki'
DR1, DR2, DR3, CU1, CU2, JAM, BAH = 'P00998', 'P01026', 'P01210', 'P01051', 'P01159', 'P01190', 'P01242'
OLD = (DR1, DR2, DR3, CU1, CU2, JAM, BAH)
CAS, FRR, FEM, GBR, USA, HAI, ENG, CWE, SR1, SPK = ('P00579', 'P00904', 'P00920', 'P00859', 'P00895', 'P00927', 'P00487', 'P01429', 'P01036',
                                                   'P01037')
TAG = ('S3-G18-B2 (S354): ', 'S3-G18-B2（S354）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.caribbean'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    DRW=('enwiki_dominican_g18b2', 'English Wikipedia, "List of presidents of the Dominican Republic", "First Dominican Republic", "Second Dominican '
         'Republic", "Third Dominican Republic", "Dominican Republic", "Spanish annexation of the Dominican Republic", "Military Government of Santo '
         'Domingo", "Captaincy General of Santo Domingo", "Era de Francia", "España Boba", "Flag of the Dominican Republic", "Demographics of the '
         'Dominican Republic" and the event articles named in the script (built-in browser, through the API, S354)',
         'https://en.wikipedia.org/wiki/List_of_presidents_of_the_Dominican_Republic',
         'The Central Government Junta 1 March – 14 November 1844; Santana 14 November 1844 – 4 August 1848, Jimenes, Santana "Jefe Supremo" (30 May – '
         '23 September 1849), Báez, Santana, Regla Mota (acting 2 January – 5 September 1855; 26 May – 8 October 1856), Báez; Valverde "Self-appointed '
         'president in Santiago de los Caballeros" 7 July 1857 – 31 August 1858; Santana 13 June 1858 – 18 March 1861; the Restoration governments of '
         'Salcedo (14 September 1863), Polanco, Rojas and Pimentel; every president, junta and council to 1916; Henríquez y Carvajal "Removed by the '
         'United States" 26 November 1916; Vicini Burgos interim 21 October 1922 – 12 July 1924; Vásquez to 3 March 1930; Trujillo 16 August 1930 – '
         '16 August 1938 and 18 May 1942 – 16 August 1952 with his puppet presidents; Balaguer to 31 December 1961; the Council of State; Bosch 27 '
         'February – 25 September 1963; the Triumvirate; the constitutionalist and loyalist governments of 1965; García-Godoy 3 September 1965 – 1 '
         'July 1966; the presidents to Abinader (16 August 2020 – incumbent, re-elected 2024); the population "approximately 230,000" in 1845 and '
         '280,000 in 1861; the Third Republic "from 12 July 1924 ... until 1 July 1966"; UN estimates 1950–2020.'),
    DRS=('worldstatesmen_dominican_g18b2', 'WorldStatesmen, "Dominican Republic" (Dominican_Republic.html), read 2026-12-01 (S354)',
         'https://www.worldstatesmen.org/Dominican_Republic.html',
         'Ryswick 20 September 1697; ceded to France 22 July 1795 (Spanish administration to 26 January 1801); Haitian occupation 26 January 1801 – 20 '
         'May 1802; French rule to 9 July 1809; the captaincy-general restored; independence 1 December 1821 – 9 February 1822; Haiti to 27 February '
         '1844; Spanish colony 18 March 1861 – 4 May 1865; the act of independence at Santiago 14 September 1863; "28 Mar 1905 - 2 Apr 1941 U.S. '
         'protectorate"; "5 May 1916 - 18 Sep 1924 U.S. occupation"; the Inter-American force 28 April 1965 – 21 September 1966; "De facto ruler '
         '(Generalisimo) 16 Aug 1930 - 30 May 1961 Rafael Leonidas Trujillo y Molina"; the heads of state with day dates, among them Valverde "in '
         'dissidence from 22 Jul 1857" and head 12 June – 27 July 1858, Gautier acting 27 March – 30 April 1889, Ruiz Tejada acting 16 April – 22 '
         'May 1970, Caamaño "in dissidence" 4 May – 3 September 1965 and Imbert 7 May – 30 August 1965; capitals (Ciudad Trujillo 8 January 1936 – 21 '
         'November 1961); ethnic groups (mixed 70.4%, 2014) and religions (Evangelical 50.2%, Roman Catholic 30.1%, 2023).'),
    CUW=('enwiki_cuba_g18b2', 'English Wikipedia, "List of heads of state of Cuba", "List of prime ministers of Cuba", "First Secretary of the Communist '
         'Party of Cuba", "Republic of Cuba (1902–1959)", "Republic of Cuba in Arms", "Cuba", "Military Government of Cuba", "Provisional Government '
         'of Cuba", "Captaincy General of Cuba", "Flag of Cuba", "Demographics of Cuba", "2026 United States fuel blockade on Cuba" and the event '
         'articles named in the script (built-in browser, through the API, S354)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Cuba',
         'Estrada Palma 20 May 1902 – 28 September 1906; the provisional governors Taft and Magoon to 28 January 1909; Gómez, Menocal, Zayas, Machado '
         '(20 May 1925 – 12 August 1933), Céspedes, the Pentarchy, Grau (10 September 1933 – 15 January 1934), Mendieta, Barnet, M. M. Gómez, Laredo '
         'Brú, Batista, Grau, Prío (to 10 March 1952), Batista (with Domingo del Castillo acting 14 August 1954 – 24 February 1955) to 1 January 1959; '
         'the prime ministers 1940–1959; the Republic "Presidential republic (1902–1940) Semi-presidential republic (1940–1959) Under a military '
         'dictatorship (1952–1959)"; Urrutia, Dorticós, Fidel Castro (2 December 1976 – 24 February 2008), Raúl Castro, Díaz-Canel (president from 10 '
         'October 2019, incumbent), Marrero prime minister from 21 December 2019; the first secretaries from 26 July 1961; the Republic in Arms "lacked '
         'control over stable territory" and "functioned as a civil authority accompanying the Liberation Army across the countryside"; the fuel '
         'blockade since January 2026; average population 1950–2025.'),
    CUS=('worldstatesmen_cuba_g18b2', 'WorldStatesmen, "Cuba" (Cuba.html), read 2026-12-01 (S354)', 'https://www.worldstatesmen.org/Cuba.html',
         'Spanish colony from August 1511; the British occupation of Havana 13 August 1762 – 8 July 1763; the Ten Years\' War 10 October 1868 – 28 May '
         '1878 ("this insurrection is referred to retrospectively as República de Cuba en armas"); the second war 24 February 1895 – 1 January 1899; '
         'the US Military Government 1 January 1899 – 20 May 1902; "20 May 1902 - 29 May 1934 U.S. protectorate"; the US occupation 29 September 1906 '
         '– 28 January 1909; "1 May 1961 Cuba declared a socialist republic"; "Commander-in-chief of the Revolutionary Army (de facto ruler) 5 Sep '
         '1933 - 6 Dec 1939 Rubén Fulgencio Batista y Zaldívar"; the presidents, premiers and first secretaries with day dates (Raúl Castro acting for '
         'Fidel Castro from 31 July 2006); ethnic groups (White 64.1%, 2012) and religions (Roman Catholic 52.9%, 2025).'),
    JBW=('enwiki_realms_g18b2', 'English Wikipedia, "Governor-General of Jamaica", "Prime Minister of Jamaica", "Governor-General of the Bahamas", '
         '"Prime Minister of the Bahamas", "Jamaica", "The Bahamas", "Colony of Jamaica", "Colony of Santiago", "British Bahamas", "Flag of Jamaica", '
         '"Flag of the Bahamas", "Demographics of Jamaica", "Demographics of the Bahamas" and the election articles named in the script (built-in '
         'browser, through the API, S354)', 'https://en.wikipedia.org/wiki/Prime_Minister_of_Jamaica',
         'Jamaica: the governors-general from Blackburne (6 August 1962) to Allen (26 February 2009, incumbent), Duffus and Zacca acting; the prime '
         'ministers from Bustamante (6 August 1962) to Holness (3 March 2016, incumbent; elected 2016, 2020, 2025). The Bahamas: the governors-general '
         'from Paul (10 July 1973) to Pratt (1 September 2023, incumbent), Cash, Taylor, Dumont acting before appointment and Adderley acting; the prime '
         'ministers from Pindling (10 July 1973) to Davis (17 September 2021, incumbent; elected 2021, 2026); the populations 1950–2020.'),
    JBS=('worldstatesmen_realms_g18b2', 'WorldStatesmen, "Jamaica" (Jamaica.htm; Jamaica.html is a 404) and "Bahamas" (Bahamas.html), read 2026-12-01 '
         '(S354)', 'https://www.worldstatesmen.org/Jamaica.htm',
         'Jamaica: Spanish colony 1510, English occupation 10 May 1655, Madrid 18 July 1670, crown colony 17 January 1866, the West Indies Federation, '
         'independence 6 August 1962; the governors-general (Steadman Fuller acting for Allen 16 December 2024 – 14 February 2025) and prime ministers '
         '(Sangster "acting for Bustamante" February 1964 – 22 February 1967); "1 Mar 1739 Limited self-government for Jamaican Leeward Maroons '
         'established by peace treaty with U.K. (and the Windward Maroons 23 Jun 1739)"; the colonels of Cudjoe\'s Town and Accompong ("Cudjoe ... '
         'leader from 1720"; Crankey and Muncko "appointed by British superintendent"). The Bahamas: the Eleutheran settlement 1647/48, the proprietary '
         'colony 1 November 1670, "1706 - 26 Jul 1718 Pirate rule", the crown colony 26 July 1718, the Spanish occupation 8 May 1782 – 19 April 1783, '
         'independence 10 July 1973; the governors-general and prime ministers (Cynthia Pratt acting for Christie 4 May – 22 June 2005).'),
    MRW=('enwiki_maroons_g18b2', 'English Wikipedia, "Jamaican Maroons", "Cudjoe", "Nanny of the Maroons", "Quao", "First Maroon War", "Accompong", '
         '"Cudjoe\'s Town (Trelawny Town)", "Crawford\'s Town", "Moore Town, Jamaica", "Juan de Bolas", "Nanny Town" (built-in browser, through the API, '
         'S354)', 'https://en.wikipedia.org/wiki/Jamaican_Maroons',
         'On 31 July 1690 a rising at Sutton\'s estate in Clarendon "led to the formation of Jamaica\'s most stable and best organized Maroon group. '
         'They established an Akan-style polity"; Cudjoe "became the undisputed leader of these western Maroons" in 1720; "By 1720, Nanny and Quao ... '
         'settled and controlled an area in the Blue Mountains"; Nanny Town taken by the militia in 1732 and 1734 but not held; the treaties of 1739 '
         'and 1740 ("to grant lands and to respect maroon autonomy"); Trelawny offered the Windward treaty "with support from Cudjoe and his forces"; '
         '"in about 1746, the white superintendents appointed by the British governors took control of Crawford\'s Town, and replaced Quao"; in 1764 '
         'Governor Elletson "instructed Superintendent John James to take the Trelawny Town badge of authority away from Accompong"; the Second Maroon '
         'War (1795–1796) and the deportation of Trelawny Town; de Bolas\'s treaty of 1663.'),
    BIX=('independent_g18b2', 'Independent sources (web search extracts and data files, 2026-12-01): Clio-Infra, Total Population (TotalPopulation_'
         'Compact.xlsx, built-in browser); McKee, Slavery & Abolition 39 (2017) and the Jamaica Act of 1739 (Slavery and Freedom Laws, UNB), via S352; '
         'Britannica, "Cuban Independence Movement", via S352; Prensa Latina, Rio Times and CubaHeadlines (November 2026) on Díaz-Canel; the Tribune, '
         'the Office of the Prime Minister (opm.gov.bs) and Al Jazeera (May 2026) on the Bahamian election; the Ministry of Foreign Affairs of '
         'Jamaica (July 2026) and the Jamaica Observer (April 2026) on the governor-general and the republic (S354)',
         'https://clio-infra.eu/Indicators/TotalPopulation.html',
         'Clio-Infra (thousands): Dominican Republic 1850 146, 1870 242, 1900 515, 1910 688, 1920 879, 1930 1,256; Cuba 1900 1,658, 1910 2,219, 1920 '
         '2,997, 1930 3,837, 1940 4,566; McKee: the 1739 treaty "acknowledged specified rights for Maroons, but did not grant sovereignty or '
         'independence"; Britannica: "By January 1896 rebel forces controlled most of the island" (the countryside); Davis sworn in for a second term on '
         '14 May 2026 after the PLP won 33 of 41 seats on 12 May; Allen governor-general "appointed ... on 26th February 2009" (MFAFT, July 2026); '
         'Díaz-Canel president of Cuba in November 2026.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(x for x in a if x).split(';')))
SRC = {DR1: X2(W, DRW, DRS, BIX), DR2: X2(W, DRW, DRS, BIX), DR3: X2(W, DRW, DRS, BIX), CU1: X2(W, CUW, CUS, BIX), CU2: X2(W, CUW, CUS, BIX),
       JAM: X2(W, JBW, JBS, BIX), BAH: X2(W, JBW, JBS, BIX)}
MSRC = X2(W, MRW, JBS, BIX)

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('titles', source=DRW, id='title.president_of_the_government_of_national_reconstruction', en='President of the Government of National '
           'Reconstruction', zh='国家重建政府主席', note_en='Head of the junta set up by the loyalist officers in the Dominican civil war (May–August 1965)',
           note_zh='多米尼加内战中效忠派军官所立执政团之首脑（1965年5—8月）', gender='n')
d.add_term('countries', source=CUW, id='PRI', en='Puerto Rico', zh='波多黎各', parent='', is_current='true',
           note_en='Unincorporated territory of the United States (ISO 3166 PRI), a Commonwealth since 1952', note_zh='美国之非建制领土（ISO 3166 PRI），1952年起为自由联邦')
for src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (DRW, 'place.santiago_de_los_caballeros', 'Santiago de los Caballeros', '圣地亚哥—德洛斯卡瓦列罗斯', 'Chief city of the Cibao; seat of the '
         'Restoration government (1863–1865)', '锡瓦奥之首府；复国政府驻地（1863—1865年）', 'Santiago de los Caballeros', '圣地亚哥—德洛斯卡瓦列罗斯', 'DOM',
         'Santiago de los Caballeros'),
        (MRW, 'place.cudjoes_town', 'Cudjoe\'s Town (Trelawny Town)', '卡乔镇（特里劳尼镇）', 'Town of the Leeward Maroons in the Cockpit Country, '
         'destroyed in 1796', '驾驶舱地带背风逃奴之镇，1796年被毁', 'Flagstaff, Saint James', '圣詹姆斯区弗拉格斯塔夫', 'JAM', 'Cudjoe\'s Town (Trelawny Town)'),
        (MRW, 'place.nanny_town', 'Nanny Town', '南妮镇', 'Town of the Windward Maroons in the Blue Mountains, taken by the militia in 1732 and 1734',
         '蓝山中向风逃奴之镇，1732年与1734年为民兵攻占', 'Portland Parish', '波特兰区', 'JAM', 'Nanny Town')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)
for tid, en, zh, nen, nzh, iso, req in [
        ('lang.jamaican_patois', 'Jamaican Patois', '牙买加克里奥尔语', 'The English-based creole spoken by nearly all Jamaicans', '几乎全体牙买加人所说之英语基础克里奥尔语',
         'jam', 'Jamaican Patois'),
        ('lang.bahamian_creole', 'Bahamian Creole', '巴哈马克里奥尔语', 'The English-based creole of the Bahamas', '巴哈马之英语基础克里奥尔语', '', 'Bahamian Creole'),
        ('lang.jamaican_maroon_creole', 'Jamaican Maroon Creole', '牙买加逃奴克里奥尔语', 'The creole of the Maroon towns (Kromanti), with an Akan element',
         '逃奴诸镇之克里奥尔语（克罗曼蒂语），含阿坎语成分', 'djk', 'Jamaican Maroon Creole')]:
    d.add_term('languages', source=X2(JBW, MRW), id=tid, en=en, zh=zh, parent='', note_en=nen, note_zh=nzh, level='language', iso639_3=iso)
    d.request_wikidata('languages', tid, req)
for tid, en, zh, nen, nzh, req in [
        ('eth.afro_jamaican', 'Afro-Jamaicans', '非洲裔牙买加人', 'Jamaicans of African descent (census category "Black")', '非洲后裔之牙买加人（人口普查类别“黑人”）',
         'Afro-Jamaicans'),
        ('eth.afro_bahamian', 'Afro-Bahamians', '非洲裔巴哈马人', 'Bahamians of African descent', '非洲后裔之巴哈马人', 'Afro-Bahamians')]:
    d.add_term('ethnic_groups', source=JBW, id=tid, en=en, zh=zh, parent='', note_en=nen, note_zh=nzh, level='people')
    d.request_wikidata('ethnic_groups', tid, req)


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    if nen.startswith('After a'):
        nen, nzh = nen + ' ' + TAG[0].rstrip(': ') + '.', nzh + TAG[1].rstrip('：') + '。'
    else:
        nen, nzh = TAG[0] + nen, TAG[1] + nzh
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=nen, note_zh=nzh, drop_phases=True)
PH = {}

# --- the First Dominican Republic (D5 a)
d.set_polity(DR1, source=SRC[DR1], enwiki='First Dominican Republic', wikidata='Q51545918')
SP(DR1, 1, 1844, 1861, XA, XA, CT,
   'Independence from Haiti proclaimed at the Puerta del Conde in Santo Domingo on 27 February 1844 by La Trinitaria (Duarte, Sánchez, Mella) and the '
   'conservatives of Bobadilla and Santana; the Central Government Junta ruled until the constitution of San Cristóbal (6 November 1844), whose '
   'article 210 gave President Pedro Santana dictatorial powers for the war (D5 a: gov.auth). The stored start is the proclamation (no earlier start '
   'is claimed: the Republic of Spanish Haiti of 1821 is recorded X0004, and the east was part of the Republic of Haiti 1822–1844, P00927). '
   'One phase: the war of independence against Haiti (1844–1856), the alternation of Santana and Báez, and the Cibao revolution of 1857–1858, '
   'whose government at Santiago is entered as a rival claimant (D6 a). Ends when Santana had the country annexed to Spain (18 March 1861) and '
   'became its captain-general (an administration, A0850). The republic did not live on: the Restoration government of 1863 founded the Second '
   'Republic (P01026), so no later end is recorded.',
   '1844年2月27日，“三位一体社”（杜阿尔特、桑切斯、梅利亚）与博瓦迪利亚及桑塔纳之保守派于圣多明各康德门宣布脱离海地独立；中央政府委员会执政至圣克里斯托瓦尔宪法（1844年11月6日），该宪法第210条'
   '授予总统佩德罗·桑塔纳战时独裁权力（D5 a：gov.auth）。所存起始即宣布独立（未有更早之起始：1821年西属海地共和国录为X0004，东部于1822—1844年属海地共和国，P00927）。一个阶段：对海地之独立'
   '战争（1844—1856年），桑塔纳与巴埃斯之轮替，及1857—1858年锡瓦奥革命，其圣地亚哥政府录为对立主张者（D6 a）。止于桑塔纳使国家并入西班牙（1861年3月18日）并任其都督（行政区，A0850）。共和国'
   '未延续：1863年复国政府建立第二共和国（P01026），故不另记其后之终止。')
PH[DR1] = d.rephase(DR1, [
    P(1844, 1861, 'The First Republic', '第一共和国',
      'From the proclamation of independence (1844): the constitution of San Cristóbal, the battles against Haiti, the presidencies of Santana and Báez, '
      'Spain\'s recognition (1855), the paper-money crisis and the Cibao revolution (1857–1858), until the annexation to Spain (18 March 1861).',
      '自宣布独立（1844年）起：圣克里斯托瓦尔宪法，抗击海地诸役，桑塔纳与巴埃斯之总统任期，西班牙承认（1855年），纸币危机与锡瓦奥革命（1857—1858年），至并入西班牙（1861年3月18日）止。')],
    source=SRC[DR1], reason='S354: one phase (D5 a)')

# --- the Second Dominican Republic (D7 a)
d.set_polity(DR2, source=SRC[DR2], enwiki='Second Dominican Republic', wikidata='Q6123742')
SP(DR2, 1, 1863, 1916, XA, XA, CT,
   'Counted from the Restoration government at Santiago de los Caballeros (act of independence, 14 September 1863), formed after the Grito de '
   'Capotillo (16 August 1863); it held the Cibao and fought the Restoration War until Spain annulled the annexation (3 March and 1 May 1865) and left '
   'Santo Domingo (11 July 1865) (S53: a founding regime counts from its first government holding territory; enwiki counts the Second Republic from '
   '1865). The stored start is that government (no earlier start is claimed: the First Republic, P00998, ended with the annexation). A new polity, '
   'not a continuation of the First Republic (§3.3 c4; restoration_of). Phases follow the government type (D7 a): the Restoration government; the '
   'wars of the Red and Blue caudillos and Báez\'s Six Years; the Blue governments of 1879–1887; Heureaux\'s dictatorship; and the governments '
   'after his assassination, with the US customs receivership from 1905 (a limit that passes I2, S352). Ends with the US occupation: Marines landed '
   'in May 1916 and the Military Government of Santo Domingo (29 November 1916) displaced the provisional president Francisco Henríquez y Carvajal '
   '(A0851). The republic resumed in 1924 as the Third Republic (P01210), so no later end of this polity is recorded.',
   '自圣地亚哥—德洛斯卡瓦列罗斯之复国政府（独立法案，1863年9月14日）起算，该政府成立于卡波蒂略呐喊（1863年8月16日）之后；其据锡瓦奥，进行复国战争，至西班牙废止兼并（1865年3月3日与5月1日）'
   '并撤离圣多明各（1865年7月11日）（S53：建国政权自其首个据有领土之政府起算；英文维基以1865年为第二共和国之始）。所存起始即该政府（未有更早之起始：第一共和国P00998止于兼并）。为新政体，'
   '非第一共和国之延续（§3.3 c4；restoration_of）。阶段依政体划分（D7 a）：复国政府；红蓝两党军阀之战与巴埃斯之“六年”；1879—1887年蓝党政府；厄鲁之独裁；及其遇刺后之诸政府，1905年起美国'
   '接管海关（为I2所容之限制，S352）。止于美国占领：海军陆战队于1916年5月登陆，圣多明各军政府（1916年11月29日）取代临时总统弗朗西斯科·恩里克斯-卡瓦哈尔（A0851）。共和国于1924年以第三'
   '共和国（P01210）恢复，故不另记本政体其后之终止。')
PH[DR2] = d.rephase(DR2, [
    P(1863, 1865, 'The Restoration government', '复国政府',
      'From the act of independence at Santiago (1863): the provisional presidents Salcedo, Polanco, Rojas and Pimentel, the guerrilla war against the '
      'Spanish army, until Spain\'s withdrawal (July 1865).', '自圣地亚哥独立法案（1863年）起：临时总统萨尔塞多、波兰科、罗哈斯与皮门特尔，对西班牙军之游击战，至西班牙撤军（1865年7月）止。',
      short=('the government of the Restoration War', '复国战争之政府')),
    P(1865, 1879, 'The caudillo wars and the Six Years', '军阀之战与“六年”',
      'From the Spanish withdrawal (1865): the risings of the Reds and Blues, Báez\'s Six Years (1868–1874) and his attempt to annex the country to the '
      'United States (1869–1870), González, Espaillat and the coups of 1876–1879, until Luperón\'s provisional government (1879).',
      '自西班牙撤军（1865年）起：红党与蓝党之起事，巴埃斯之“六年”（1868—1874年）及其谋求并入美国（1869—1870年），冈萨雷斯、埃斯派亚特与1876—1879年诸政变，至卢佩隆之临时政府（1879年）止。'),
    P(1879, 1887, 'The Blue governments', '蓝党政府',
      'From Luperón\'s provisional government (1879): the elected presidencies of Meriño, Heureaux and Billini, the sugar boom with Cuban planters, '
      'until Heureaux\'s second presidency (6 January 1887).', '自卢佩隆之临时政府（1879年）起：梅里尼奥、厄鲁与比利尼之民选总统任期，古巴种植园主带来之蔗糖繁荣，至厄鲁第二任（1887年1月6日）止。',
      short=('the Blue Party\'s constitutional presidencies', '蓝党之宪政总统任期')),
    P(1887, 1899, 'Heureaux\'s dictatorship', '厄鲁之独裁',
      'From Heureaux\'s second presidency (1887): the secret police and the loans from the Westendorp company and the San Domingo Improvement Company, '
      'the railways and sugar, until his assassination at Moca (26 July 1899).', '自厄鲁第二任（1887年）起：秘密警察与韦斯滕多普公司及圣多明各改良公司之贷款，铁路与蔗糖，至其于莫卡遇刺'
      '（1899年7月26日）止。'),
    P(1899, 1916, 'From Heureaux\'s death to the US occupation', '自厄鲁之死至美国占领',
      'From Heureaux\'s assassination (1899): the rivalry of the Jimenistas and Horacistas, the debt crisis and the US customs receivership (1905), '
      'Ramón Cáceres\'s presidency and assassination (1911), the civil wars of 1911–1914, until the US landing and the military government (1916).',
      '自厄鲁遇刺（1899年）起：希门尼斯派与奥拉西奥派之争，债务危机与美国接管海关（1905年），拉蒙·卡塞雷斯之总统任期及遇刺（1911年），1911—1914年内战，至美军登陆与军政府（1916年）止。')],
    source=SRC[DR2], reason='S354: five phases by government type (D7 a)')

# --- the Third Dominican Republic (D8 a)
d.set_polity(DR3, source=SRC[DR3], enwiki='Dominican Republic', wikidata='Q786')
SP(DR3, 1, 1924, '', XA, '', CT,
   'Founded on 12 July 1924, when Horacio Vásquez took office and the US military government ended (the last US troops left in September 1924; '
   'A0851). Nominal start: 1922 (provisional government of Juan Bautista Vicini Burgos from 21 October 1922 under the Hughes–Peynado plan, while US '
   'forces remained and the occupation continued). One republic (v1.9) through the Trujillo dictatorship (1930–1961), the Council of State (1962), '
   'Bosch\'s presidency and the coup of 1963, the civil war and the inter-American intervention of 1965–1966 (Dominican governments throughout, so no '
   'gap) and the constitutions of 1966 and 2010; enwiki\'s "Third Dominican Republic" ends in 1966, and some historians count a Fourth Republic from '
   '1966 while others, among them the Academia Dominicana de la Historia, see the Third Republic continuing (S57 D4), so the article "Dominican '
   'Republic" is linked. Phases follow the government type (A.3): Vásquez; Trujillo, with Trujillo as effective ruler under his puppet presidents '
   '(D10 a); four short phases for 1961–1966 (D8 a: the Council of State, Bosch, the Triumvirate, the civil war and García-Godoy, with Imbert\'s '
   'government as head of state and Caamaño as rival claimant, D9 a); Balaguer\'s Twelve Years; and the elected presidencies, divided at 1996 and '
   'at the constitution of 2010. Luis Abinader president since 2020, re-elected in 2024. The state continues, so no end is recorded.',
   '1924年7月12日奥拉西奥·巴斯克斯就职、美国军政府结束时建立（最后一批美军于1924年9月撤离；A0851）。名义起始：1922年（依休斯—佩纳多方案，胡安·包蒂斯塔·维奇尼·布尔戈斯自1922年10月21日'
   '起主持临时政府，其时美军仍驻，占领延续）。同一共和国（v1.9）历经特鲁希略独裁（1930—1961年）、国务委员会（1962年）、博什之总统任期与1963年政变、1965—1966年内战及美洲国家干预（始终为多米尼加'
   '政府，故无中断），以及1966年与2010年宪法；英文维基“Third Dominican Republic”止于1966年，部分史家自1966年起算第四共和国，另有史家（含多米尼加历史学院）视第三共和国延续（S57 D4），故链接'
   '“Dominican Republic”条目。阶段依政体划分（A.3）：巴斯克斯；特鲁希略，其傀儡总统在任时以特鲁希略为实际统治者（D10 a）；1961—1966年四个短阶段（D8 a：国务委员会、博什、三人执政、'
   '内战与加西亚-戈多伊，因贝尔特政府为国家元首，卡马尼奥为对立主张者，D9 a）；巴拉格尔之“十二年”；以及民选总统时期，以1996年及2010年宪法为界。路易斯·阿比纳德尔2020年起任总统，2024年连任。'
   '国家延续，故未记终止。')
PH[DR3] = d.rephase(DR3, [
    P(1924, 1930, 'Vásquez\'s presidency', '巴斯克斯之总统任期',
      'From the end of the occupation (1924): Vásquez\'s elected government, the public works and the extension of his term (1927), until the revolt '
      'of Estrella Ureña and Trujillo (February–March 1930).', '自占领结束（1924年）起：巴斯克斯之民选政府，公共工程与延长任期（1927年），至埃斯特雷利亚·乌雷尼亚与特鲁希略起事（1930年2—3月）止。',
      short=('the elected government between the occupation and Trujillo', '占领与特鲁希略之间之民选政府')),
    P(1930, 1961, 'The Era of Trujillo', '特鲁希略时代',
      'From the coup of 1930: Trujillo\'s Dominican Party, the renaming of the capital Ciudad Trujillo (1936), the Parsley massacre (1937), the '
      'Hull–Trujillo treaty ending the customs receivership (1940–1941), the puppet presidencies of Peynado, Troncoso and Héctor Trujillo, until his '
      'assassination (30 May 1961).', '自1930年政变起：特鲁希略之多米尼加党，首都更名特鲁希略城（1936年），欧芹大屠杀（1937年），结束海关接管之赫尔—特鲁希略条约（1940—1941年），佩纳多、'
      '特龙科索与埃克托尔·特鲁希略之傀儡总统任期，至其遇刺（1961年5月30日）止。'),
    P(1961, 1963, 'After Trujillo: the Council of State', '特鲁希略之后：国务委员会',
      'From Trujillo\'s assassination (1961): Balaguer\'s presidency under Ramfis Trujillo, the family\'s flight, the Council of State of Bonnelly and '
      'the election of December 1962, until Bosch took office (27 February 1963) (D8 a).', '自特鲁希略遇刺（1961年）起：拉姆菲斯·特鲁希略控制下之巴拉格尔总统任期，特鲁希略家族出逃，'
      '博内利之国务委员会与1962年12月选举，至博什就职（1963年2月27日）止（D8 a）。', short=('the provisional governments after Trujillo', '特鲁希略之后之临时政府')),
    P(1963, 1963, 'Bosch\'s presidency', '博什之总统任期',
      'From Bosch\'s inauguration (27 February 1963): the constitution of April 1963 and its land and labour provisions, until the military coup of 25 '
      'September 1963 (D8 a).', '自博什就职（1963年2月27日）起：1963年4月宪法及其土地与劳工条款，至1963年9月25日军事政变止（D8 a）。',
      short=('the first freely elected government, seven months', '首个自由选举之政府，七个月')),
    P(1963, 1965, 'The Triumvirate', '三人执政',
      'From the coup of 1963: the civilian Triumvirate installed by the army under de los Santos and Reid Cabral, the guerrilla of Manolo Tavárez '
      '(1963), austerity and contraband, until the constitutionalist rising of 24–25 April 1965 (D8 a).', '自1963年政变起：军方扶立之文人三人执政（德洛斯桑托斯与里德·卡夫拉尔主持），马诺洛·'
      '塔瓦雷斯之游击（1963年），紧缩与走私，至1965年4月24—25日护宪派起事止（D8 a）。', short=('the army-backed Triumvirate', '军方支持之三人执政')),
    P(1965, 1966, 'The civil war and García-Godoy', '内战与加西亚-戈多伊',
      'From the rising of April 1965: Caamaño\'s constitutionalist government and Imbert\'s Government of National Reconstruction, the US landing and the '
      'Inter-American Peace Force, García-Godoy\'s provisional government (September 1965), until Balaguer took office (1 July 1966) (D8 a, D9 a).',
      '自1965年4月起事起：卡马尼奥之护宪政府与因贝尔特之国家重建政府，美军登陆与美洲和平部队，加西亚-戈多伊之临时政府（1965年9月），至巴拉格尔就职（1966年7月1日）止（D8 a、D9 a）。',
      short=('the civil war and the provisional government', '内战与临时政府')),
    P(1966, 1978, 'Balaguer\'s Twelve Years', '巴拉格尔之“十二年”',
      'From Balaguer\'s inauguration (1966): the constitution of 1966, the repression of the left and Caamaño\'s landing (1973), the sugar and '
      'construction boom, until the election of 1978 and the transfer to Guzmán (16 August 1978).', '自巴拉格尔就职（1966年）起：1966年宪法，镇压左派与卡马尼奥登陆（1973年），'
      '蔗糖与建筑繁荣，至1978年选举及移交古斯曼（1978年8月16日）止。'),
    P(1978, 1996, 'The PRD governments and Balaguer\'s return', '革命党政府与巴拉格尔复出',
      'From the election of 1978: the PRD presidencies of Guzmán and Jorge Blanco, the riots of 1984, Balaguer\'s return (1986) and the disputed '
      'elections of 1990 and 1994, until the Pact for Democracy shortened his term (1996).', '自1978年选举起：革命党之古斯曼与豪尔赫·布兰科总统任期，1984年骚乱，巴拉格尔复出（1986年）'
      '与有争议之1990年、1994年选举，至《民主协定》缩短其任期（1996年）止。'),
    P(1996, 2010, 'The elected presidencies of 1996–2010', '1996—2010年民选总统任期',
      'From Fernández\'s inauguration (1996): the PLD and PRD alternation, the free-trade zones and tourism, the banking crisis of 2003, until the '
      'constitution of 26 January 2010.', '自费尔南德斯就职（1996年）起：解放党与革命党轮替，自由贸易区与旅游业，2003年银行危机，至2010年1月26日宪法止。'),
    P(2010, '', 'Under the constitution of 2010', '2010年宪法之下',
      'From the constitution of 2010: Fernández, Medina and the term reform of 2015, the PRM\'s victory and Abinader\'s presidencies (2020, 2024), '
      'and the constitutional reform of 2024 fixing the presidential term limit.', '自2010年宪法起：费尔南德斯、梅迪纳与2015年任期修宪，现代革命党获胜与阿比纳德尔之总统任期（2020年、2024年），'
      '以及2024年确定总统任期限制之修宪。')],
    source=SRC[DR3], reason='S354: ten phases by government type (D8 a)')

# --- the Republic of Cuba, 1902–1959 (D10 a, D11 a)
d.set_polity(CU1, source=SRC[CU1], enwiki='Republic of Cuba (1902–1959)', wikidata='Q14905932')
SP(CU1, 1, 1902, 1906, XA, XA, CT,
   'Republic inaugurated on 20 May 1902, when the US Military Government (1899–1902, A0854) handed over to President Tomás Estrada Palma; the '
   'constitution of 1901 carried the Platt Amendment (a limit, not control: I2 v1.22, S62). The stored start is the inauguration (no earlier start is '
   'claimed: the Republic of Cuba in Arms of 1868–1878 and 1895–1899 is recorded i3, D4 a). One phase. Ends 1906 (first span): Estrada Palma resigned '
   'after the August revolution and the United States set up a provisional government (29 September 1906).',
   '1902年5月20日美国军政府（1899—1902年，A0854）向总统托马斯·埃斯特拉达·帕尔马移交时成立；1901年宪法载有普拉特修正案（为限制而非控制：I2 v1.22，S62）。所存起始即就职（未有更早之起始：'
   '1868—1878年与1895—1899年古巴武装共和国录为i3，D4 a）。一个阶段。1906年止（第一段）：埃斯特拉达·帕尔马于八月革命后辞职，美国设立临时政府（1906年9月29日）。')
SP(CU1, 2, 1909, 1959, XA, XA, CT,
   'After a gap (1906–1909: the US Provisional Government of Cuba under Taft and Magoon, A0855, set up under the Platt Amendment after Estrada Palma '
   'resigned and Congress elected no successor), the same republic and the constitution of 1901 resumed with José Miguel Gómez, inaugurated on 28 '
   'January 1909 (§3.3). Phases follow the government type (A.3): the elected presidencies to 1925; Machado (the Machadato, a dictatorship after the '
   'extension of powers of 1927–1928); the revolution of 1933 and the presidents raised and removed by Batista\'s army, with Batista as effective '
   'ruler 1933–1939 (D10 a); the constitution of 1940, semi-presidential with a prime minister the president appointed and removed (president-'
   'parliamentary, D11 a); and Batista\'s military dictatorship after the coup of 10 March 1952. The Platt Amendment stood until 1934 (a limit; I2 '
   'apart from the 1906–1909 gap). Ends 1959: Batista fled on 1 January 1959 and the revolutionary government took power (P01159). The republic '
   'did not live on, so no later end is recorded.',
   '经中断（1906—1909年：埃斯特拉达·帕尔马辞职、国会未选出继任者后，美国依普拉特修正案设立之古巴临时政府，由塔夫脱与马贡主持，A0855）后，同一共和国与1901年宪法随何塞·米格尔·戈麦斯于1909年'
   '1月28日就职而恢复（§3.3）。阶段依政体划分（A.3）：至1925年之民选总统；马查多（“马查多时期”，1927—1928年延权后成为独裁）；1933年革命及由巴蒂斯塔军队拥立与罢黜之总统，1933—1939年以'
   '巴蒂斯塔为实际统治者（D10 a）；1940年宪法，半总统制，总理由总统任免（总统—议会制，D11 a）；以及1952年3月10日政变后巴蒂斯塔之军事独裁。普拉特修正案存续至1934年（为限制；除1906—1909年中断'
   '外合于I2）。1959年止：巴蒂斯塔于1959年1月1日出逃，革命政府掌权（P01159）。共和国未延续，故不另记其后之终止。')
PH[CU1] = d.rephase(CU1, [
    P(1902, 1906, 'Estrada Palma\'s presidency', '埃斯特拉达·帕尔马之总统任期',
      'From the inauguration of the republic (1902): the Platt Amendment and the Permanent Treaty (1903), the lease of Guantánamo, the reciprocity '
      'treaty, until the August revolution and the US intervention (September 1906).', '自共和国成立（1902年）起：普拉特修正案与《永久条约》（1903年），租借关塔那摩，互惠条约，至八月革命与美国干预'
      '（1906年9月）止。', short=('the whole first span, four years', '第一段之全部，四年')),
    P(1909, 1925, 'The elected presidencies of 1909–1925', '1909—1925年民选总统任期',
      'From Gómez\'s inauguration (1909): the Independent Party of Color and the massacre of 1912, Menocal\'s presidencies and the sugar boom of the '
      'Dance of the Millions (1920), the crash of 1920–1921 and Zayas, until Machado took office (20 May 1925).',
      '自戈麦斯就职（1909年）起：有色人种独立党与1912年屠杀，梅诺卡尔之总统任期与“百万之舞”蔗糖繁荣（1920年），1920—1921年崩盘与萨亚斯，至马查多就职（1925年5月20日）止。'),
    P(1925, 1933, 'The Machadato', '马查多时期',
      'From Machado\'s inauguration (1925): the public works and the Central Highway, the extension of powers and his unopposed re-election (1928), the '
      'Depression, the student and ABC opposition and the general strike, until his flight (12 August 1933).',
      '自马查多就职（1925年）起：公共工程与中央公路，延权与无对手连任（1928年），大萧条，学生与ABC之反对及总罢工，至其出逃（1933年8月12日）止。',
      short=('Machado\'s rule, an era of its own', '马查多之统治，自成一时代')),
    P(1933, 1940, 'The revolution of 1933 and Batista\'s army', '1933年革命与巴蒂斯塔之军队',
      'From Machado\'s fall (1933): the Sergeants\' Revolt (4 September), Grau\'s hundred days, the abrogation of the Platt Amendment (1934), the '
      'presidents made and unmade by Batista (D10 a), until the constitution of 1940 and Batista\'s election (10 October 1940).',
      '自马查多下台（1933年）起：中士起义（9月4日），格劳之“百日”，废除普拉特修正案（1934年），巴蒂斯塔所立所废之总统（D10 a），至1940年宪法与巴蒂斯塔当选（1940年10月10日）止。',
      short=('the army\'s rule after the revolution', '革命后之军方统治')),
    P(1940, 1952, 'Under the constitution of 1940', '1940年宪法之下',
      'From the constitution of 1940: Batista\'s elected presidency and the war, the Auténtico governments of Grau and Prío with their prime ministers '
      '(D11 a), the sugar prosperity and gangsterism, until Batista\'s coup (10 March 1952).', '自1940年宪法起：巴蒂斯塔之民选总统任期与战争，真正党格劳与普里奥政府及其总理（D11 a），'
      '蔗糖繁荣与帮派政治，至巴蒂斯塔政变（1952年3月10日）止。'),
    P(1952, 1959, 'Batista\'s dictatorship', '巴蒂斯塔之独裁',
      'From the coup of 1952: the suspension of the constitution, the attack on the Moncada Barracks (1953), the election of 1954, the casinos of '
      'Havana, the Sierra Maestra war of the 26th of July Movement, until Batista\'s flight (1 January 1959).',
      '自1952年政变起：中止宪法，攻打蒙卡达兵营（1953年），1954年选举，哈瓦那赌场，“七二六运动”之马埃斯特拉山战争，至巴蒂斯塔出逃（1959年1月1日）止。',
      short=('Batista\'s military dictatorship', '巴蒂斯塔之军事独裁'))],
    source=SRC[CU1], reason='S354: six phases by government type (D10 a, D11 a)')

# --- the Republic of Cuba since 1959 (D12 a, D13 a)
d.set_polity(CU2, source=SRC[CU2], enwiki='Cuba', wikidata='Q241')
SP(CU2, 1, 1959, '', XA, '', CT,
   'Revolutionary government from 1 January 1959 (presidents Urrutia, then Dorticós; Fidel Castro prime minister from February 1959). The revolution '
   'overthrew the state order of the First Republic (v1.9), and the founding regime built the communist party-state step by step (v1.14 (3)): the '
   'socialist character proclaimed (16 April 1961; "Cuba declared a socialist republic" 1 May 1961), the Integrated Revolutionary Organizations '
   '(July 1961), the Communist Party of Cuba (1965), the socialist constitution (1976); so the polity starts in 1959 and the later steps are phases '
   '(D12 a: a communist state from 1961). The stored start is the revolutionary government (no earlier start is claimed: the 26th of July Movement\'s '
   'zone of 1958 is recorded i3, S352). Phases: the revolutionary government; the revolutionary state under Fidel Castro as prime minister; the '
   'constitution of 1976; the Special Period after the loss of Soviet aid (1991); and Raúl Castro and Miguel Díaz-Canel, with the constitution of 2019 '
   'and the US fuel blockade of 2026. Díaz-Canel First Secretary since 2021 and president since 2018 (as President of the Council of State) and 2019; '
   'Manuel Marrero prime minister since 2019, both in office in November 2026. The state continues, so no end is recorded.',
   '1959年1月1日起为革命政府（总统乌鲁蒂亚，继为多蒂科斯；菲德尔·卡斯特罗1959年2月起任总理）。革命推翻第一共和国之国家秩序（v1.9），建国政权逐步建成共产党国家（v1.14 (3)）：宣布社会主义'
   '性质（1961年4月16日；1961年5月1日“古巴宣布为社会主义共和国”），革命统一组织（1961年7月），古巴共产党（1965年），社会主义宪法（1976年）；故政体始于1959年，其后诸步骤为阶段（D12 a：'
   '1961年起为共产主义国家）。所存起始即革命政府（未有更早之起始：1958年“七二六运动”之控制区录为i3，S352）。阶段：革命政府；菲德尔·卡斯特罗任总理之革命国家；1976年宪法；苏联援助断绝后之'
   '“特殊时期”（1991年）；以及劳尔·卡斯特罗与米格尔·迪亚斯-卡内尔，含2019年宪法与2026年美国燃料封锁。迪亚斯-卡内尔2021年起任第一书记，2018年（国务委员会主席）与2019年起任总统；曼努埃尔·'
   '马雷罗2019年起任总理，二人2026年11月均在任。国家延续，故未记终止。')
PH[CU2] = d.rephase(CU2, [
    P(1959, 1961, 'The revolutionary government', '革命政府',
      'From Batista\'s flight (1959): the Fundamental Law, the trials of the old regime, the agrarian reform, the nationalisations and the break with '
      'the United States, until the proclamation of the socialist character of the revolution (16 April 1961) (D12 a).',
      '自巴蒂斯塔出逃（1959年）起：《根本法》，审判旧政权，土地改革，国有化与同美国断交，至宣布革命之社会主义性质（1961年4月16日）止（D12 a）。',
      short=('the revolutionary government before the socialist proclamation', '宣布社会主义之前之革命政府')),
    P(1961, 1976, 'The revolutionary state of Fidel Castro', '菲德尔·卡斯特罗之革命国家',
      'From the proclamation of socialism and the Bay of Pigs (1961): the literacy campaign, the Missile Crisis (1962), the Communist Party (1965), the '
      'ten-million-ton harvest (1970), membership of Comecon (1972), until the constitution of 1976 (D12 a).',
      '自宣布社会主义与猪湾事件（1961年）起：扫盲运动，导弹危机（1962年），共产党（1965年），千万吨糖收（1970年），加入经互会（1972年），至1976年宪法止（D12 a）。'),
    P(1976, 1991, 'Under the constitution of 1976', '1976年宪法之下',
      'From the constitution of 1976: the National Assembly of People\'s Power and the Council of State, the wars in Angola and Ethiopia, the Mariel '
      'boatlift (1980), the Rectification campaign, until the end of Soviet aid (1991).', '自1976年宪法起：全国人民政权代表大会与国务委员会，安哥拉与埃塞俄比亚之战，马列尔偷渡潮（1980年），'
      '“纠偏”运动，至苏联援助终止（1991年）止。'),
    P(1991, 2008, 'The Special Period', '“特殊时期”',
      'From the loss of Soviet aid (1991): the collapse of output and food, the constitutional amendments of 1992, dollarisation and tourism, the rafter '
      'crisis (1994), the alliance with Venezuela (2000), until Raúl Castro succeeded his brother (24 February 2008).',
      '自失去苏联援助（1991年）起：产出与粮食崩溃，1992年修宪，美元化与旅游业，筏民危机（1994年），与委内瑞拉结盟（2000年），至劳尔·卡斯特罗继兄长之位（2008年2月24日）止。'),
    P(2008, '', 'Raúl Castro and Díaz-Canel', '劳尔·卡斯特罗与迪亚斯-卡内尔',
      'From Raúl Castro\'s succession (2008): the economic guidelines of 2011, the thaw with the United States (2014–2016), Díaz-Canel\'s presidency '
      '(2018), the constitution of 2019, the protests of 11 July 2021, the emigration of the 2020s and the US fuel blockade since January 2026.',
      '自劳尔·卡斯特罗继位（2008年）起：2011年经济纲要，与美国解冻（2014—2016年），迪亚斯-卡内尔之总统任期（2018年），2019年宪法，2021年7月11日抗议，2020年代之移民潮，及2026年1月以来'
      '美国之燃料封锁。')],
    source=SRC[CU2], reason='S354: five phases (D12 a)')

# --- Jamaica (D14 a)
d.set_polity(JAM, source=SRC[JAM], enwiki='Jamaica', wikidata='Q766')
SP(JAM, 1, 1962, '', XA, '', CT,
   'Independent on 6 August 1962 as a Commonwealth realm (Jamaica Independence Act 1962), after leaving the West Indies Federation by the '
   'referendum of 1961; the British colony is an administration (A0858). The stored start is independence (no earlier start is claimed: the Leeward '
   'and Windward Maroons of 1690–1746 are separate polities, D1 a, D2 a). A member of the union of the Commonwealth realms. Phases follow the governing '
   'party\'s long tenures, each boundary a general election (D14 a): the JLP governments after independence; Michael Manley\'s democratic socialism '
   'and Seaga\'s government; the PNP\'s eighteen years; and the governments since 2007. The republic proposed since 2022 has not been enacted. '
   'Governor-General Patrick Allen since 2009; Andrew Holness prime minister since 2016, re-elected in 2025. The state continues, so no end is '
   'recorded.',
   '1962年8月6日以英联邦王国身份独立（《1962年牙买加独立法》），此前经1961年公投退出西印度联邦；英国殖民地为行政区（A0858）。所存起始即独立（未有更早之起始：1690—1746年背风与向风逃奴为另立'
   '之政体，D1 a、D2 a）。为英联邦王国联合之成员。阶段依执政党之长期执政划分，各以大选为界（D14 a）：独立后之工党政府；迈克尔·曼利之民主社会主义与西加政府；人民民族党之十八年；以及2007年'
   '以来之诸政府。2022年以来所提共和尚未实施。总督帕特里克·艾伦2009年起在任；安德鲁·霍尔尼斯2016年起任总理，2025年连任。国家延续，故未记终止。')
PH[JAM] = d.rephase(JAM, [
    P(1962, 1972, 'The JLP governments after independence', '独立后之工党政府',
      'From independence (1962): Bustamante, Sangster and Shearer, the bauxite and tourism boom, the Rodney riots (1968), until the PNP won the '
      'election of 29 February 1972.', '自独立（1962年）起：布斯塔曼特、桑斯特与希勒，铝土矿与旅游业繁荣，罗德尼骚乱（1968年），至人民民族党赢得1972年2月29日大选止。'),
    P(1972, 1989, 'Manley and Seaga', '曼利与西加',
      'From the election of 1972: Michael Manley\'s democratic socialism, the bauxite levy and the ties with Cuba, the violence of the election of '
      '1980, Seaga\'s alliance with the United States and the IMF programmes, Hurricane Gilbert (1988), until the PNP won the election of 1989.',
      '自1972年大选起：迈克尔·曼利之民主社会主义，铝土矿税与对古巴之关系，1980年选举暴力，西加与美国结盟及国际货币基金组织计划，吉尔伯特飓风（1988年），至人民民族党赢得1989年大选止。'),
    P(1989, 2007, 'The PNP\'s eighteen years', '人民民族党之十八年',
      'From the election of 1989: Manley\'s return, Patterson\'s three terms and the financial crash of 1996–1997, the Tivoli and West Kingston '
      'violence, Simpson-Miller as the first woman prime minister (2006), until the JLP won the election of 2007.',
      '自1989年大选起：曼利复出，帕特森之三届任期与1996—1997年金融崩溃，蒂沃利与西金斯敦暴力，辛普森-米勒成为首位女总理（2006年），至工党赢得2007年大选止。'),
    P(2007, '', 'The governments since 2007', '2007年以来之诸政府',
      'From the election of 2007: Golding and the Tivoli incursion (2010), Simpson-Miller\'s second government, Holness\'s governments since 2016 and the '
      'debt reduction, the proposals for a republic, and Hurricane Melissa (October 2025).', '自2007年大选起：戈尔丁与蒂沃利行动（2010年），辛普森-米勒第二届政府，霍尔尼斯2016年以来之政府与'
      '减债，共和提案，及梅丽莎飓风（2025年10月）。')],
    source=SRC[JAM], reason='S354: four phases at the elections (D14 a)')

# --- the Commonwealth of the Bahamas (D14 a)
d.set_polity(BAH, source=SRC[BAH], enwiki='The Bahamas', wikidata='Q778')
SP(BAH, 1, 1973, '', XA, '', CT,
   'Independent on 10 July 1973 as a Commonwealth realm under Prime Minister Lynden Pindling, whose Progressive Liberal Party had governed the '
   'colony since 1967; the British colony is an administration (A0859). The stored start is independence (no earlier start is claimed). A member of '
   'the union of the Commonwealth realms. Phases follow the governing party\'s tenures, each boundary a general election (D14 a): Pindling\'s '
   'governments; Ingraham\'s first governments; and the governments since 2002, alternating between the PLP and the FNM until Philip Davis won a '
   'second consecutive term on 12 May 2026. Governor-General Cynthia Pratt since 2023. The state continues, so no end is recorded.',
   '1973年7月10日以英联邦王国身份独立，总理林登·平德林，其进步自由党自1967年起治理殖民地；英国殖民地为行政区（A0859）。所存起始即独立（未有更早之起始）。为英联邦王国联合之成员。阶段依执政党'
   '之执政划分，各以大选为界（D14 a）：平德林之政府；英格拉姆之首届诸政府；以及2002年以来进步自由党与自由民族运动轮替之诸政府，至菲利普·戴维斯于2026年5月12日赢得连任。总督辛西娅·普拉特'
   '2023年起在任。国家延续，故未记终止。')
PH[BAH] = d.rephase(BAH, [
    P(1973, 1992, 'Pindling\'s governments', '平德林之政府',
      'From independence (1973): the offshore banking and tourism of Nassau and Freeport, the drug-trafficking scandals and the commission of 1984, '
      'until the FNM won the election of 19 August 1992.', '自独立（1973年）起：拿骚与弗里波特之离岸金融与旅游业，贩毒丑闻与1984年调查委员会，至自由民族运动赢得1992年8月19日大选止。'),
    P(1992, 2002, 'Ingraham\'s first governments', '英格拉姆之首届诸政府',
      'From the election of 1992: Ingraham\'s privatisations and hotel investment, his re-election (1997), the constitutional referendum of 2002, until '
      'the PLP won the election of 2 May 2002.', '自1992年大选起：英格拉姆之私有化与酒店投资，其连任（1997年），2002年宪法公投，至进步自由党赢得2002年5月2日大选止。'),
    P(2002, '', 'The governments since 2002', '2002年以来之诸政府',
      'From the election of 2002: the alternation of Christie, Ingraham, Minnis and Davis, the referendums of 2013 and 2016, Hurricane Dorian (2019), '
      'and Davis\'s second consecutive term (May 2026).', '自2002年大选起：克里斯蒂、英格拉姆、明尼斯与戴维斯之轮替，2013年与2016年公投，多里安飓风（2019年），及戴维斯连任（2026年5月）。')],
    source=SRC[BAH], reason='S354: three phases at the elections (D14 a)')

# ------------------------------------------------------------------ 3. adds: the Leeward (D1 a) and Windward Maroons (D2 a)
def NEW(fields, spans, phases, src):
    return d.add_polity(fields=dict(region_id=REG, **fields), spans=spans, phases=phases, ratings={}, source=src)
def SPAN(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

LEE = NEW(dict(evidence_tier='A', name_en='Leeward Maroons', name_zh='背风逃奴', qualifier_en='Jamaica', qualifier_zh='牙买加', founder_en='Cudjoe',
               founder_zh='卡乔', present_day_codes='JAM', enwiki='', wikidata=''),
    [SPAN(1690, 1740, CA, XA, PB, MSRC,
        'The maroons of the Cockpit Country in western Jamaica, tested under the maroon reading (v1.64 S345 R3 a; the Kīngitanga reading, S147 R3 a; '
        'S352 C011; D1 a). A rising of some 400–500 enslaved Akan ("Coromantee") at Sutton\'s estate in Clarendon (31 July 1690) "led to the formation '
        'of Jamaica\'s most stable and best organized Maroon group. They established an Akan-style polity" (enwiki "Jamaican Maroons"), with its towns at '
        'Cudjoe\'s Town and Accompong; Cudjoe, by Accompong oral history the son of the rising\'s leader, "became the undisputed leader of these western '
        'Maroons" in 1720 (WorldStatesmen: "leader from 1720"). A ruler with his own captains, law and armed force held the interior where the colony\'s '
        'law did not run and fought the colony to a standstill in the First Maroon War (c. 1728–1739): I1, I3 and I4 are met; certainty probable (the '
        'leaders before Cudjoe are not named in records of their time). The stored start is the rising of 1690 (no earlier start is claimed). Governor '
        'Trelawny\'s treaty with Cudjoe (1 March 1739) gave 1,500 acres, freedom and Cudjoe\'s jurisdiction except over capital crimes, against the '
        'return of runaways, service against the colony\'s enemies and two resident white men; it is read as a protection treaty (S345 R3 a: "did not '
        'grant sovereignty or independence", McKee), ending the polity in the year the colony first acted on it: in 1740 Trelawny brought the Windward '
        'Maroons to terms "with support from Cudjoe and his forces" (enwiki "Crawford\'s Town"), so the colony conducted the polity\'s wars in fact (D1 '
        'b: 1764, when the governor had the superintendent give Trelawny Town\'s badge to Lewis). Nominal end: 1796 (Cudjoe\'s Town, then Trelawny '
        'Town, was destroyed and its people deported after the Second Maroon War; Accompong keeps its treaty lands and an elected colonel to the '
        'present). Evidence tier A (I4 v1.24): first contemporary record 1690 (the colony\'s reports of the Sutton rising). No article of its own in '
        'enwiki ("Jamaican Maroons" covers both groups; S312a).',
        '牙买加西部驾驶舱地带之逃奴，依逃奴解读检验（v1.64 S345 R3 a；基恩吉坦加解读，S147 R3 a；S352 C011；D1 a）。克拉伦登萨顿庄园约四五百名阿坎（“科罗曼蒂”）奴隶起事（1690年7月31日），'
        '“形成牙买加最稳定、组织最完善之逃奴群体，建立阿坎式政体”（英文维基“Jamaican Maroons”），以卡乔镇与阿康蓬为其镇；据阿康蓬口述传统为起事首领之子之卡乔，1720年“成为西部逃奴无可争议之'
        '领袖”（WorldStatesmen：“自1720年为首领”）。一名统治者以其将领、法度与武力据有殖民地法律不行之内陆，并于第一次逃奴战争（约1728—1739年）中与殖民地相持：合于I1、I3与I4；可信度为较可能'
        '（卡乔之前之首领无同时代记载之姓名）。所存起始即1690年起事（未有更早之起始）。特里劳尼总督与卡乔之条约（1739年3月1日）给予一千五百英亩土地、自由及除死罪外之管辖权，以交还逃奴、为殖民地'
        '御敌与两名白人常驻为条件；读作保护条约（S345 R3 a：“未授予主权或独立”，麦基），于殖民地首次据之行事之年终止政体：1740年特里劳尼“在卡乔及其部队支持下”迫使向风逃奴就范（英文维基'
        '“Crawford\'s Town”），故殖民地实际指挥该政体之战事（D1 b：1764年，总督令监管人将特里劳尼镇之权标交予刘易斯）。名义终止：1796年（卡乔镇即特里劳尼镇于第二次逃奴战争后被毁，其民被流放；'
        '阿康蓬保有条约土地与民选之上校至今）。证据等级A（I4 v1.24）：最早同时代记载为1690年（殖民地关于萨顿起事之报告）。英文维基无专条（“Jamaican Maroons”合述两群体；S312a）。')],
    [P(1690, 1740, 'Cudjoe\'s Maroons', '卡乔之逃奴',
       'From the Sutton rising (1690): the towns of the Cockpit Country, Cudjoe\'s leadership (1720), the raids and the First Maroon War, the treaty of '
       '1739, until Cudjoe\'s forces served the colony against the Windward Maroons (1740).', '自萨顿起事（1690年）起：驾驶舱地带诸镇，卡乔之领导（1720年），袭掠与第一次逃奴战争，1739年条约，'
       '至卡乔之部队为殖民地对付向风逃奴（1740年）止。')],
    MSRC)
WIN = NEW(dict(evidence_tier='A', name_en='Windward Maroons', name_zh='向风逃奴', qualifier_en='Jamaica', qualifier_zh='牙买加', founder_en='Nanny and Quao',
               founder_zh='南妮与夸奥', present_day_codes='JAM', enwiki='', wikidata=''),
    [SPAN(1720, 1746, CA, CA, DP, MSRC,
        'The maroons of the Blue Mountains in eastern Jamaica, tested under the maroon reading (v1.64 S345 R3 a; S352 C011; D2 a): runaways of the '
        'Spanish and English periods formed communities in the mountains, and "by 1720, Nanny and Quao ... settled and controlled an area in the Blue '
        'Mountains" around Nanny Town, which "shared the leadership" (enwiki "Nanny of the Maroons", "Quao") and fought most of the First Maroon War '
        '(c. 1728–1740); the militia took Nanny Town in 1732 and 1734 but could not hold it. Certainty disputed: the leadership was shared, and the '
        'Windward groups were "sometimes in allegiance and sometimes in competition" (D2 b: non_polity). The stored start is the settlement of about '
        '1720 (no earlier start is claimed: the earlier mountain communities are unrecorded as one group). Quao signed Trelawny\'s treaty (20 April '
        '1740 in enwiki; 23 June 1739 in WorldStatesmen), which gave land and freedom against the return of runaways and resident superintendents; '
        'Nanny refused to sign but accepted a land patent, and the two parted (Nanny to New Nanny Town, later Moore Town; Quao to Crawford\'s Town). The '
        'treaty is read as a protection treaty (S345 R3 a), ending the polity when the colony first acted on it: "in about 1746, the white '
        'superintendents appointed by the British governors took control of Crawford\'s Town, and replaced Quao" with Edward Crawford, a chief of the '
        'colony\'s choosing. The towns did not live on as one polity (Quao\'s rising of 1754 was put down), so no later end is recorded. Evidence tier A '
        '(I4 v1.24): first contemporary record 1720s (the colony\'s reports of the campaigns). No article of its own in enwiki (S312a).',
        '牙买加东部蓝山之逃奴，依逃奴解读检验（v1.64 S345 R3 a；S352 C011；D2 a）：西班牙与英国时期之逃奴于山中形成聚落，“至1720年，南妮与夸奥……于蓝山据有并控制一片地区”，以南妮镇为中心，'
        '二人“共同领导”（英文维基“Nanny of the Maroons”、“Quao”），并进行第一次逃奴战争之大部（约1728—1740年）；民兵于1732年与1734年攻占南妮镇，然不能守。可信度有争议：领导权为共享，且向风'
        '诸群体“时而结盟，时而竞争”（D2 b：non_polity）。所存起始为约1720年之定居（未有更早之起始：此前之山中聚落未作为一个群体见于记载）。夸奥签署特里劳尼之条约（英文维基作1740年4月20日；'
        'WorldStatesmen作1739年6月23日），以交还逃奴与监管人常驻换取土地与自由；南妮拒签然接受土地特许，二人分道（南妮往新南妮镇，即后之穆尔镇；夸奥往克劳福德镇）。条约读作保护条约（S345 R3 a），'
        '于殖民地首次据之行事时终止政体：“约1746年，英国总督任命之白人监管人控制克劳福德镇，以爱德华·克劳福德取代夸奥”，即殖民地自选之首领。诸镇未作为一个政体延续（夸奥1754年之起事被镇压），'
        '故不另记其后之终止。证据等级A（I4 v1.24）：最早同时代记载为1720年代（殖民地之征讨报告）。英文维基无专条（S312a）。')],
    [P(1720, 1746, 'Nanny and Quao', '南妮与夸奥',
       'From the settlement around Nanny Town (c. 1720): the First Maroon War, the militia\'s occupations of Nanny Town (1732, 1734), the treaty of 1740 '
       'and the parting of Nanny and Quao, until the superintendents replaced Quao (c. 1746).', '自南妮镇周边定居（约1720年）起：第一次逃奴战争，民兵占领南妮镇（1732年、1734年），1740年条约与南妮、'
       '夸奥分道，至监管人取代夸奥（约1746年）止。')],
    MSRC)
SRC.update({LEE: MSRC, WIN: MSRC})
NEWP = [LEE, WIN]
ALL = list(OLD) + NEWP

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = N_DEL = 0
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
                                    'December'], 1)}
def zd(s, year=None):
    s = s.strip()
    m = re.fullmatch(r'(?:c\. )?(?:([\d/]+) )?(?:([A-Z][a-z]+) ?)?(\d{4})?', s)
    assert m and (m.group(3) or year), s
    dd, mm, yy = m.groups()
    out = ('约' if s.startswith('c. ') else '') + f'{yy or year}年'
    if mm:
        out += f'{MON[mm]}月'
    if dd:
        out += f'{dd}日'
    return out
def zr(dr):
    if dr.endswith(' – present'):
        return zd(dr[:-len(' – present')]) + '至今'
    parts = dr.split(' – ')
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
TT = lambda t: next(x for x in d.t['vocab/titles'] if x['id'] == t)
def note(title, acting, dr, xen, xzh):
    en_, zh_ = TT(title)['en'], TT(title)['zh']
    if acting == T:
        en_, zh_ = 'Acting ' + en_[0].lower() + en_[1:], '代理' + zh_
    nen = f'{en_}, {dr}' + (f'; {xen}' if xen else '')
    nzh = f'{zh_}，{zr(dr)}' + (f'；{xzh}' if xzh else '')
    return nen, nzh
def chk(pid_, rid, s, e, acting, cert, title, dr, xen='', xzh='', role=None, sp=XA, ep=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, title_id=title, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, acting, cert, title, dr, xen='', xzh='', role='head_of_state', sp=XA, ep=XA, **f):
    global N_ADD
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def drop(rid, reason):
    global N_DEL
    d.delete_ruler(rid, reason=reason, source=W)
    N_DEL += 1
U1 = 'under a month, not entered (W1 acting rule)'
U1Z = '不足一个月，不录'
CNL = 'a council without one head, not entered'
CNLZ = '无单一首脑之委员会，不录'
PRES, PROV, INT, PM, GG = 'title.president', 'title.provisional_president', 'title.interim_president', 'title.prime_minister', 'title.governor_general'
PPG = 'title.president_of_the_provisional_government_linshizhengfuzongtong'
CGJ = 'title.president_of_the_central_governing_junta'

# --- the First Dominican Republic (enwiki "List of presidents of the Dominican Republic" against WorldStatesmen "Dominican Republic")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R018256', 1844, 1844, F, CT, CGJ, '1 March – 9 June 1844', 'after Sánchez\'s provisional junta (28 February – 1 March 1844, ' + U1 + '); ousted '
         '(WorldStatesmen to 5 June, then Caminero for four days, ' + U1 + ')', '继桑切斯之临时委员会（1844年2月28日—3月1日，' + U1Z + '）之后；被逐（WorldStatesmen作至6月5日，其后卡米内罗四日，' + U1Z + '）'),
        ('R018257', 1844, 1844, F, CT, CGJ, '9 June – 12 July 1844', 'the Trinitarios\' coup; ousted by Santana\'s army', '“三位一体社”之政变；为桑塔纳之军队所逐'),
        ('R018258', 1844, 1844, F, CT, CGJ, '12 July – 14 November 1844', 'also Supreme Chief (WorldStatesmen, from 13 July)', '兼最高首领（WorldStatesmen作7月13日起）'),
        ('R018259', 1844, 1848, F, CT, PRES, '14 November 1844 – 4 August 1848', 'elected under the constitution of San Cristóbal, with the dictatorial '
         'powers of its article 210; resigned (the Council of Secretaries of State to 8 September 1848, ' + CNL + ')', '依圣克里斯托瓦尔宪法当选，享其第210条之独裁权力；辞职（国务秘书会议至1848年9月8日，'
         + CNLZ + '）'),
        ('R018260', 1848, 1849, F, CT, PRES, '8 September 1848 – 29 May 1849', 'overthrown by Santana after the defeat at Las Carreras', '于拉斯卡雷拉斯战败后为桑塔纳所推翻'),
        ('R018261', 1849, 1849, F, CT, 'title.supreme_chief_of_the_republic', '30 May – 23 September 1849', 'the president-elect Santiago Espaillat '
         'declined the office', '当选总统圣地亚哥·埃斯派亚特拒不就任'),
        ('R018262', 1849, 1853, F, CT, PRES, '24 September 1849 – 15 February 1853', 'elected by Congress; completed his term', '国会选出；任满'),
        ('R018263', 1853, 1856, F, CT, PRES, '15 February 1853 – 26 May 1856', 'Spain recognised the republic (1855); resigned', '西班牙承认共和国（1855年）；辞职'),
        ('R018264', 1855, 1855, T, CT, PRES, '2 January – 5 September 1855', 'vice-president acting for Santana (enwiki)', '副总统代桑塔纳行事（英文维基）'),
        ('R018266', 1856, 1856, F, CT, PRES, '26 May – 8 October 1856', 'vice-president, president after Santana\'s resignation; resigned', '副总统，桑塔纳辞职后任总统；辞职'),
        ('R018267', 1856, 1858, F, CT, PRES, '8 October 1856 – 12 June 1858', 'besieged in Santo Domingo by the Cibao revolution from July 1857; capitulated',
         '自1857年7月被锡瓦奥革命围困于圣多明各；投降'),
        ('R018269', 1858, 1861, F, CT, PRES, '27 July 1858 – 18 March 1861', 'seized power from the Cibao government (WorldStatesmen; acting to 31 January '
         '1859; enwiki from 13 June 1858); proclaimed the annexation to Spain and became captain-general (A0850)', '自锡瓦奥政府夺权（WorldStatesmen；至1859年1月31日为代理；英文维基作1858年6月13日起）；'
         '宣布并入西班牙并任都督（A0850）')]:
    chk(DR1, rid, s, e, act, cert, title, dr, xen, xzh)
chk(DR1, 'R018268', 1857, 1858, F, DP, PPG, '22 July 1857 – 12 June 1858', 'president of the provisional government of the Cibao revolution at Santiago '
    'against Báez (WorldStatesmen; enwiki from 7 July 1857; D6 a)', '圣地亚哥锡瓦奥革命对抗巴埃斯之临时政府主席（WorldStatesmen；英文维基作1857年7月7日起；D6 a）', role='rival_claimant')
add(DR1, 'José Desiderio Valverde', '何塞·德西德里奥·巴尔韦德', 1858, 1858, F, PB, PRES, '12 June – 27 July 1858', 'head of the Cibao government after '
    'Báez\'s capitulation, until Santana took power (WorldStatesmen; D6 a)', '巴埃斯投降后为锡瓦奥政府首脑，至桑塔纳夺权（WorldStatesmen；D6 a）')
drop('R018265', 'the Santana row of 1855–1856 duplicates R018263 (Santana president 15 February 1853 – 26 May 1856; Regla Mota acting 2 January – '
     '5 September 1855, R018264), S354')

# --- the Second Dominican Republic
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R024187', 1863, 1864, F, CT, PPG, '14 September 1863 – 10 October 1864', 'President of the Restoration government at Santiago (provisional to '
         '24 August 1864, WorldStatesmen); deposed and shot', '圣地亚哥复国政府主席（至1864年8月24日为临时，WorldStatesmen）；被废黜并枪决'),
        ('R024188', 1864, 1865, F, CT, PPG, '10 October 1864 – 23 January 1865', 'deposed by his generals (their junta, 23–24 January 1865, ' + U1 + ')',
         '为其将领所废（将领委员会，1865年1月23—24日，' + U1Z + '）'),
        ('R024189', 1865, 1865, F, CT, PPG, '24 January – 24 March 1865', 'President of the Superior Governing Junta, then of the Sovereign National '
         'Convention (WorldStatesmen)', '最高执政委员会主席，继为主权国民大会主席（WorldStatesmen）'),
        ('R024190', 1865, 1865, F, CT, PRES, '25 March – 4 August 1865', 'President of the Restoration government (enwiki: provisional to 11 July 1865); '
         'ousted by Cabral', '复国政府主席（英文维基：至1865年7月11日为临时）；为卡夫拉尔所逐'),
        ('R018803', 1865, 1865, F, CT, 'title.protector_of_the_republic', '4 August – 15 November 1865', 'until the convention elected Báez (Pedro '
         'Guillermo\'s provisional government, 15 November – 8 December 1865, ' + U1 + ')', '至国民大会选出巴埃斯（佩德罗·吉列尔莫之临时政府，1865年11月15日—12月8日，' + U1Z + '）'),
        ('R018804', 1865, 1866, F, CT, PRES, '8 December 1865 – 29 May 1866', 'overthrown (the Triumvirate of Pimentel, Luperón and García, 29 May – 22 '
         'August 1866, ' + CNL + ')', '被推翻（皮门特尔、卢佩隆与加西亚之三人执政，1866年5月29日—8月22日，' + CNLZ + '）'),
        ('R018805', 1866, 1866, F, CT, INT, '22 August – 29 September 1866', 'Chief of Public Administration (WorldStatesmen)', '公共行政首脑（WorldStatesmen）'),
        ('R018806', 1866, 1868, F, CT, PRES, '29 September 1866 – 31 January 1868', 'the first president elected by direct suffrage; overthrown (Cáceres\'s '
         'thirteen days, ' + U1 + '; the Junta of Generals, 13 February – 2 May 1868, ' + CNL + ')', '首位直选总统；被推翻（卡塞雷斯之十三日，' + U1Z + '；将领委员会，1868年2月13日—5月2日，' + CNLZ + '）'),
        ('R018807', 1868, 1874, F, CT, PRES, '2 May 1868 – 2 January 1874', 'the Six Years; sought annexation to the United States; overthrown by the '
         'Revolution of 25 November 1873', '“六年”；谋求并入美国；为1873年11月25日革命所推翻'),
        ('R018808', 1874, 1874, F, CT, 'title.supreme_chief_zuigaoshouling', '2 January – 5 February 1874', 'Supreme Chief of the revolution (in dissidence '
         'from 25 November 1873); with Manuel Altagracia Cáceres in charge of the supreme power from 21 January (enwiki)', '革命之最高首领（自1873年11月25日'
         '起对立）；自1月21日与曼努埃尔·阿尔塔格拉西亚·卡塞雷斯共掌最高权力（英文维基）'),
        ('R018809', 1874, 1876, F, CT, PRES, '5 February 1874 – 23 February 1876', 'WorldStatesmen from 6 April 1874 and Supreme Chief 10 September 1874 – '
         '12 April 1875; resigned (the Council of Secretaries of State to 29 April 1876, ' + CNL + ')', 'WorldStatesmen作1874年4月6日起，1874年9月10日—1875年4月12日为最高首领；'
         '辞职（国务秘书会议至1876年4月29日，' + CNLZ + '）'),
        ('R018810', 1876, 1876, F, CT, PRES, '29 April – 5 October 1876', 'overthrown (the Superior Governing Junta, González and Marcos Cabral to 26 '
         'December 1876, ' + CNL + ' or ' + U1 + ')', '被推翻（最高执政委员会、冈萨雷斯与马科斯·卡夫拉尔至1876年12月26日，' + CNLZ + '或' + U1Z + '）'),
        ('R018811', 1876, 1878, F, CT, PRES, '27 December 1876 – 2 March 1878', 'provisional to 21 March 1877 (WorldStatesmen); overthrown', '至1877年3月21日为临时'
         '（WorldStatesmen）；被推翻'),
        ('R018813', 1878, 1878, F, CT, PROV, '5 March – 6 July 1878', 'President of the Provisional Government in Santo Domingo', '圣多明各临时政府主席'),
        ('R018812', 1878, 1878, F, CT, PRES, '6 July – 2 September 1878', 'overthrown (the chiefs of the revolution and Jacinto de Castro to 30 September, '
         + U1 + '; the Council of Secretaries of State to 27 February 1879, ' + CNL + ')', '被推翻（革命首领与哈辛托·德卡斯特罗至9月30日，' + U1Z + '；国务秘书会议至1879年2月27日，' + CNLZ + '）'),
        ('R018815', 1879, 1879, F, CT, PRES, '27 February – 6 December 1879', 'overthrown by Luperón\'s revolution', '为卢佩隆之革命所推翻'),
        ('R018816', 1879, 1880, F, CT, PPG, '6 December 1879 – 1 September 1880', 'President of the Provisional Government at Puerto Plata, in dissidence '
         'from 7 October 1879 (WorldStatesmen; enwiki from 6 October)', '普拉塔港临时政府主席，自1879年10月7日起对立（WorldStatesmen；英文维基作10月6日起）'),
        ('R018817', 1880, 1882, F, CT, PRES, '1 September 1880 – 1 September 1882', 'priest, later archbishop; completed his term', '神父，后任大主教；任满'),
        ('R018818', 1882, 1884, F, CT, PRES, '1 September 1882 – 1 September 1884', 'completed his term', '任满'),
        ('R018819', 1884, 1885, F, CT, PRES, '1 September 1884 – 16 May 1885', 'resigned', '辞职'),
        ('R018820', 1885, 1887, F, CT, PRES, '16 May 1885 – 6 January 1887', 'vice-president, president after Billini\'s resignation', '副总统，比利尼辞职后任总统'),
        ('R018821', 1887, 1899, F, CT, PRES, '6 January 1887 – 26 July 1899', 'dictator, re-elected 1888, 1892, 1896; assassinated at Moca', '独裁者，1888、1892、1896年'
         '连任；于莫卡遇刺'),
        ('R018822', 1899, 1899, F, CT, PRES, '26 July – 30 August 1899', 'vice-president; overthrown (the council and junta of 31 August – 4 September, '
         + U1 + ')', '副总统；被推翻（8月31日—9月4日之委员会与执政团，' + U1Z + '）'),
        ('R018823', 1899, 1899, F, CT, PPG, '4 September – 15 November 1899', 'in dissidence from 1 August 1899 (WorldStatesmen)', '自1899年8月1日起对立（WorldStatesmen）'),
        ('R018824', 1899, 1902, F, CT, PRES, '15 November 1899 – 2 May 1902', 'overthrown', '被推翻'),
        ('R018825', 1902, 1903, F, CT, PPG, '26 April 1902 – 23 April 1903', 'overthrown', '被推翻'),
        ('R018826', 1903, 1903, F, CT, PRES, '23 April – 24 November 1903', 'provisional to 1 August 1903, then elected; overthrown (enwiki from "23 March")',
         '至1903年8月1日为临时，继当选；被推翻（英文维基作“3月23日”起）'),
        ('R018827', 1903, 1905, F, CT, PRES, '24 November 1903 – 24 December 1905', 'provisional to 17 June 1904 (WorldStatesmen: in dissidence from 24 '
         'October 1903, provisional to 19 April 1904); fled the country', '至1904年6月17日为临时（WorldStatesmen：自1903年10月24日对立，至1904年4月19日为临时）；出逃'),
        ('R018828', 1905, 1911, F, CT, PRES, '29 December 1905 – 19 November 1911', 'vice-president acting for Morales to 12 January 1906, re-elected 1908; '
         'assassinated (the council to 5 December 1911, ' + U1 + ')', '副总统，至1906年1月12日代莫拉莱斯行事，1908年连任；遇刺（委员会至1911年12月5日，' + U1Z + '）'),
        ('R018829', 1911, 1912, F, CT, PRES, '5 December 1911 – 30 November 1912', 'interim, appointed by Congress, to 27 February 1912; resigned at the end '
         'of the civil war', '至1912年2月27日为国会任命之临时总统；内战结束时辞职'),
        ('R018830', 1912, 1913, F, CT, INT, '30 November 1912 – 13 April 1913', 'Archbishop of Santo Domingo, appointed by Congress; resigned', '圣多明各大主教，国会任命；辞职'),
        ('R018831', 1913, 1914, F, CT, PRES, '14 April 1913 – 27 August 1914', 'interim, appointed by Congress, to 15 June 1914; resigned at the end of the '
         'civil war of 1914', '至1914年6月15日为国会任命之临时总统；1914年内战结束时辞职'),
        ('R018832', 1914, 1914, F, CT, INT, '28 August – 5 December 1914', 'provisional (WorldStatesmen)', '临时（WorldStatesmen）'),
        ('R018833', 1914, 1916, F, CT, PRES, '5 December 1914 – 7 May 1916', 'resigned rather than accept US control (the Council of Secretaries of State to '
         '31 July 1916, ' + CNL + ')', '拒受美国控制而辞职（国务秘书会议至1916年7月31日，' + CNLZ + '）'),
        ('R024191', 1916, 1916, F, CT, PROV, '31 July – 29 November 1916', 'appointed by Congress; removed by the US military government (A0851)', '国会任命；为美国军政府所罢免（A0851）')]:
    chk(DR2, rid, s, e, act, cert, title, dr, xen, xzh)
chk(DR2, 'R018814', 1878, 1878, F, DP, 'title.president_of_pgnm', '1 March – 13 April 1878', 'in dissidence in the Cibao against Báez and the provisional '
    'government (WorldStatesmen; enwiki to 3 May)', '于锡瓦奥对抗巴埃斯与临时政府（WorldStatesmen；英文维基作至5月3日）', role='rival_claimant')
add(DR2, 'Manuel María Gautier', '曼努埃尔·玛丽亚·高蒂埃', 1889, 1889, T, PB, PRES, '27 March – 30 April 1889', 'acting for Heureaux (WorldStatesmen only)',
    '代厄鲁行事（仅见WorldStatesmen）')

# --- the Third Dominican Republic
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R020204', 1924, 1930, F, CT, PRES, '12 July 1924 – 3 March 1930', 'term extended by the constitution of 1927; overthrown (WorldStatesmen to 2 '
         'March)', '依1927年宪法延任；被推翻（WorldStatesmen作至3月2日）'),
        ('R020205', 1930, 1930, T, CT, PRES, '3 March – 16 August 1930', 'leader of the revolt with Trujillo; Peynado\'s interim of 22 April – 21 May 1930 '
         + U1, '与特鲁希略共同起事之领袖；佩纳多1930年4月22日—5月21日之临时' + U1Z),
        ('R020207', 1930, 1938, F, CT, PRES, '16 August 1930 – 16 August 1938', 'Generalissimo; re-elected 1934', '大元帅；1934年连任'),
        ('R020208', 1938, 1940, F, CT, PRES, '16 August 1938 – 7 March 1940', 'Trujillo\'s puppet president (D10 a); died in office', '特鲁希略之傀儡总统（D10 a）；卒于任上'),
        ('R020209', 1940, 1942, F, CT, PRES, '7 March 1940 – 18 May 1942', 'vice-president, president after Peynado\'s death; Trujillo\'s puppet', '副总统，佩纳多死后任总统；特鲁希略之傀儡'),
        ('R020210', 1942, 1952, F, CT, PRES, '18 May 1942 – 16 August 1952', 'acting to 16 August 1942 (WorldStatesmen); re-elected 1947', '至1942年8月16日为代理（WorldStatesmen）；'
         '1947年连任'),
        ('R020211', 1951, 1951, T, PB, PRES, '1 March – 1 October 1951', 'acting for his brother (enwiki; not in WorldStatesmen)', '代其兄行事（英文维基；WorldStatesmen无）'),
        ('R020213', 1952, 1960, F, CT, PRES, '16 August 1952 – 3 August 1960', 'Trujillo\'s brother and puppet (D10 a); resigned', '特鲁希略之弟与傀儡（D10 a）；辞职'),
        ('R020214', 1960, 1962, F, CT, PRES, '3 August 1960 – 16 January 1962', 'vice-president; Trujillo\'s puppet until 30 May 1961; president of the '
         'Council of State from 1 January 1962 (enwiki); ousted by the civic-military junta (16–18 January 1962, ' + U1 + ')', '副总统；至1961年5月30日为特鲁希略之傀儡；1962年1月1日起任'
         '国务委员会主席（英文维基）；为军民委员会所逐（1962年1月16—18日，' + U1Z + '）'),
        ('R020215', 1962, 1963, F, CT, 'title.president_of_the_council_of_state', '18 January 1962 – 27 February 1963', 'organised the election of December '
         '1962', '组织1962年12月选举'),
        ('R020216', 1963, 1963, F, CT, PRES, '27 February – 25 September 1963', 'elected on 20 December 1962; overthrown by the army (Viñas Román\'s junta, '
         + U1 + ')', '1962年12月20日当选；为军队所推翻（比尼亚斯·罗曼之执政团，' + U1Z + '）'),
        ('R020217', 1963, 1963, F, CT, 'title.president_of_the_triumvirate', '26 September – 23 December 1963', 'resigned (WorldStatesmen to 22 December)',
         '辞职（WorldStatesmen作至12月22日）'),
        ('R020218', 1963, 1965, F, CT, 'title.president_of_the_triumvirate', '23 December 1963 – 25 April 1965', 'deposed by the constitutionalist rising '
         '(Molina Ureña\'s two days and the loyalist military junta of 1–7 May 1965, ' + U1 + ')', '为护宪派起事所废（莫利纳·乌雷尼亚之两日与1965年5月1—7日效忠派军事执政团，' + U1Z + '）'),
        ('R020221', 1965, 1966, F, CT, INT, '3 September 1965 – 1 July 1966', 'provisional president under the Act of Reconciliation, mediated by the OAS',
         '依美洲国家组织调停之《和解法案》任临时总统'),
        ('R021881', 1966, 1978, F, CT, PRES, '1 July 1966 – 16 August 1978', 're-elected 1970 and 1974', '1970年与1974年连任'),
        ('R021882', 1978, 1982, F, CT, PRES, '16 August 1978 – 4 July 1982', 'took his own life in office', '在任自尽'),
        ('R021883', 1982, 1982, F, CT, PRES, '4 July – 16 August 1982', 'vice-president, completed Guzmán\'s term', '副总统，补足古斯曼之任期'),
        ('R021884', 1982, 1986, F, CT, PRES, '16 August 1982 – 16 August 1986', '', ''),
        ('R021885', 1986, 1996, F, CT, PRES, '16 August 1986 – 16 August 1996', 're-elected 1990 and 1994; the Pact for Democracy cut his last term to two '
         'years', '1990年与1994年连任；《民主协定》将其末任缩短为两年'),
        ('R021886', 1996, 2000, F, CT, PRES, '16 August 1996 – 16 August 2000', '', ''),
        ('R021887', 2000, 2004, F, CT, PRES, '16 August 2000 – 16 August 2004', '', ''),
        ('R021888', 2004, 2012, F, CT, PRES, '16 August 2004 – 16 August 2012', 're-elected 2008', '2008年连任'),
        ('R021889', 2012, 2020, F, CT, PRES, '16 August 2012 – 16 August 2020', 're-elected 2016', '2016年连任'),
        ('R021890', 2020, '', F, CT, PRES, '16 August 2020 – present', 're-elected 2024; in office in November 2026', '2024年连任；2026年11月在任')]:
    chk(DR3, rid, s, e, act, cert, title, dr, xen, xzh)
chk(DR3, 'R020220', 1965, 1965, F, DP, 'title.president_of_the_government_of_national_reconstruction', '7 May – 30 August 1965', 'the loyalist junta, '
    'backed by the United States and holding most of the country (D9 a); resigned', '效忠派执政团，获美国支持并据有国家大部（D9 a）；辞职')
chk(DR3, 'R020219', 1965, 1965, F, DP, PRES, '4 May – 3 September 1965', 'constitutional president chosen by the Congress of 1963, holding the old city of '
    'Santo Domingo (WorldStatesmen: "in dissidence"; D9 a); resigned under the Act of Reconciliation', '1963年国会推选之护宪总统，据圣多明各老城（WorldStatesmen：“对立”；D9 a）；'
    '依《和解法案》辞职', role='rival_claimant')
drop('R020212', 'the Trujillo row of 1951–1952 is part of R020210 (Trujillo president 18 May 1942 – 16 August 1952; Héctor Trujillo acting 1 March – 1 '
     'October 1951, R020211), S354')
add(DR3, 'Manuel Ramón Ruiz Tejada', '曼努埃尔·拉蒙·鲁伊斯·特哈达', 1970, 1970, T, PB, PRES, '16 April – 22 May 1970', 'acting for Balaguer during his '
    'campaign (WorldStatesmen only)', '巴拉格尔竞选期间代其行事（仅见WorldStatesmen）')
for en, zh, s, e, title, dr, xen, xzh, cert in [
        ('Rafael Trujillo', '拉斐尔·特鲁希略', 1938, 1942, 'title.generalissimo', '16 August 1938 – 18 May 1942', '"De facto ruler (Generalisimo) 16 Aug 1930 - '
         '30 May 1961" (WorldStatesmen) under the puppet presidents Peynado and Troncoso (D10 a)', '“1930年8月16日至1961年5月30日为实际统治者（大元帅）”（WorldStatesmen），佩纳多与特龙科索为'
         '傀儡总统（D10 a）', CT),
        ('Rafael Trujillo', '拉斐尔·特鲁希略', 1952, 1961, 'title.generalissimo', '16 August 1952 – 30 May 1961', 'de facto ruler under Héctor Trujillo and '
         'Balaguer (WorldStatesmen; D10 a); assassinated', '埃克托尔·特鲁希略与巴拉格尔在任时之实际统治者（WorldStatesmen；D10 a）；遇刺', CT),
        ('Ramfis Trujillo', '拉姆菲斯·特鲁希略', 1961, 1961, 'title.commander_in_chief_of_the_armed_forces', '30 May – 19 November 1961', 'his father\'s '
         'son and commander of the armed forces, who held power beside Balaguer until he left the country (enwiki "Third Dominican Republic" infobox; '
         'D10 a)', '其父之子与武装部队司令，于巴拉格尔之侧掌权至离国（英文维基“Third Dominican Republic”信息框；D10 a）', PB)]:
    add(DR3, en, zh, s, e, F, cert, title, dr, xen, xzh, role='effective_ruler')

# --- the Republic of Cuba, 1902–1959 (enwiki "List of heads of state of Cuba" against WorldStatesmen "Cuba")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R019436', 1902, 1906, F, CT, PRES, '20 May 1902 – 28 September 1906', 're-elected 1905; resigned after the August revolution', '1905年连任；八月革命后辞职'),
        ('R019438', 1909, 1913, F, CT, PRES, '28 January 1909 – 20 May 1913', 'elected 1908, after the US provisional government', '美国临时政府之后于1908年当选'),
        ('R019439', 1913, 1921, F, CT, PRES, '20 May 1913 – 20 May 1921', 're-elected 1916', '1916年连任'),
        ('R019440', 1921, 1925, F, CT, PRES, '20 May 1921 – 20 May 1925', '', ''),
        ('R019441', 1925, 1933, F, CT, PRES, '20 May 1925 – 12 August 1933', 'extended his term and was re-elected unopposed (1928); fled (WorldStatesmen to '
         '24 August); Herrera\'s day, Céspedes\'s 23 days and the Pentarchy\'s five days ' + U1, '延任并无对手连任（1928年）；出逃（WorldStatesmen作至8月24日）；埃雷拉一日、塞斯佩德斯二十三日与五人执政五日' + U1Z),
        ('R019442', 1933, 1934, F, CT, PRES, '10 September 1933 – 15 January 1934', 'President of the Provisional Revolutionary Government, raised by the '
         'students and the sergeants; forced out by Batista (Hevia\'s three days and Márquez Sterling\'s hours ' + U1 + ')', '临时革命政府总统，由学生与中士拥立；为巴蒂斯塔迫退'
         '（埃维亚三日与马克斯·斯特林数小时' + U1Z + '）'),
        ('R019443', 1934, 1935, F, CT, PROV, '18 January 1934 – 11 December 1935', 'installed by Batista\'s army (D10 a)', '由巴蒂斯塔之军队扶立（D10 a）'),
        ('R019444', 1935, 1936, F, CT, PROV, '11 December 1935 – 20 May 1936', 'acting to 13 December 1935, then provisional (WorldStatesmen)', '至1935年12月13日为代理，'
         '继为临时（WorldStatesmen）'),
        ('R019445', 1936, 1936, F, CT, PRES, '20 May – 24 December 1936', 'elected; impeached by Congress at Batista\'s instigation', '当选；在巴蒂斯塔策动下遭国会弹劾'),
        ('R019446', 1936, 1940, F, CT, PRES, '24 December 1936 – 10 October 1940', 'vice-president; the constituent assembly and the constitution of 1940',
         '副总统；制宪会议与1940年宪法'),
        ('R019447', 1940, 1944, F, CT, PRES, '10 October 1940 – 10 October 1944', 'elected under the constitution of 1940 (D11 a)', '依1940年宪法当选（D11 a）'),
        ('R019448', 1944, 1948, F, CT, PRES, '10 October 1944 – 10 October 1948', '', ''),
        ('R019449', 1948, 1952, F, CT, PRES, '10 October 1948 – 10 March 1952', 'overthrown by Batista\'s coup', '为巴蒂斯塔政变所推翻'),
        ('R019450', 1952, 1954, T, CT, PRES, '10 March 1952 – 14 August 1954', 'Chief of State after the coup (WorldStatesmen), acting president (enwiki); '
         'also prime minister 11 March – 4 April 1952', '政变后为国家元首（WorldStatesmen），代理总统（英文维基）；1952年3月11日—4月4日兼总理'),
        ('R019451', 1954, 1955, T, CT, PRES, '14 August 1954 – 24 February 1955', 'acting while Batista stood in the election of 1954', '巴蒂斯塔参加1954年选举期间代理'),
        ('R019452', 1955, 1959, F, CT, PRES, '24 February 1955 – 1 January 1959', 'elected unopposed (1954); fled (Piedra\'s hours on 1 January 1959 ' + U1 + ')',
         '无对手当选（1954年）；出逃（皮德拉于1959年1月1日之数小时' + U1Z + '）')]:
    chk(CU1, rid, s, e, act, cert, title, dr, xen, xzh)
add(CU1, 'Fulgencio Batista', '富尔亨西奥·巴蒂斯塔', 1933, 1939, F, CT, 'title.commander_in_chief_of_the_armed_forces', '5 September 1933 – 6 December 1939',
    '"Commander-in-chief of the Revolutionary Army (de facto ruler)" (WorldStatesmen) from the Sergeants\' Revolt, under Grau and the provisional '
    'presidents (D10 a); resigned to stand for the presidency', '自中士起义起为“革命军总司令（实际统治者）”（WorldStatesmen），格劳与诸临时总统在任时（D10 a）；为竞选总统而辞职',
    role='effective_ruler')

# --- the Republic of Cuba since 1959 (communist state from 1961: party leader + head of state + head of government, A.3)
for rid, s, e, act, cert, title, dr, xen, xzh, role in [
        ('R021431', 1959, 1959, F, CT, PRES, '2 January – 18 July 1959', 'named by the 26th of July Movement (WorldStatesmen from 1 January, to 17 July); '
         'resigned after Castro denounced him', '由“七二六运动”推立（WorldStatesmen作1月1日起、至7月17日）；为卡斯特罗谴责后辞职', None),
        ('R021432', 1959, 1959, F, CT, PM, '5 January – 13 February 1959', 'resigned in favour of Fidel Castro', '辞职让位菲德尔·卡斯特罗', None),
        ('R021433', 1959, 1976, F, CT, PRES, '18 July 1959 – 2 December 1976', 'member of the Popular Socialist Party, then of the ORI, PURSC and PCC',
         '人民社会党成员，继为革命统一组织、古巴社会主义革命统一党与古巴共产党成员', None),
        ('R021434', 1959, 1976, F, CT, PM, '16 February 1959 – 2 December 1976', 'Commander-in-Chief and Maximum Leader of the revolution (enwiki from 13 '
         'February)', '总司令与革命最高领袖（英文维基作2月13日起）', None),
        ('R021435', 1976, 2008, F, CT, 'title.president_of_the_council_of_state', '2 December 1976 – 24 February 2008', 'also President of the Council of '
         'Ministers (D13 a); handed his powers provisionally to Raúl Castro on 31 July 2006', '兼部长会议主席（D13 a）；2006年7月31日将权力暂交劳尔·卡斯特罗', None),
        ('R021436', 2008, 2018, F, CT, 'title.president_of_the_council_of_state', '24 February 2008 – 19 April 2018', 'elected by the National Assembly; two '
         'terms', '国民议会选出；两届', None),
        ('R021437', 2018, 2019, F, CT, 'title.president_of_the_council_of_state', '19 April 2018 – 10 October 2019', 'until the office of president was '
         'restored by the constitution of 2019', '至2019年宪法恢复总统职位', None),
        ('R021438', 2019, '', F, CT, PRES, '10 October 2019 – present', 'elected by the National Assembly, re-elected 2023; in office in November 2026', '国民议会选出，'
         '2023年连任；2026年11月在任', None),
        ('R021439', 2019, '', F, CT, PM, '21 December 2019 – present', 'the first prime minister since 1976; in office in November 2026', '1976年以来首位总理；'
         '2026年11月在任', None),
        ('R024193', 1961, 2011, F, CT, 'title.first_secretary_of_pcc', '26 July 1961 – 19 April 2011', 'First Secretary of the Integrated Revolutionary '
         'Organizations, of the PURSC (26 March 1962) and of the Communist Party of Cuba (3 October 1965); Raúl Castro acting from 31 July 2006 '
         '(WorldStatesmen)', '革命统一组织、古巴社会主义革命统一党（1962年3月26日）与古巴共产党（1965年10月3日）第一书记；2006年7月31日起由劳尔·卡斯特罗代理（WorldStatesmen）', None),
        ('R024194', 2011, 2021, F, CT, 'title.first_secretary_of_pcc', '19 April 2011 – 19 April 2021', 'retired at the 8th Congress', '于第八次代表大会退休', None),
        ('R024195', 2021, '', F, CT, 'title.first_secretary_of_pcc', '19 April 2021 – present', 'in office in November 2026', '2026年11月在任', None)]:
    chk(CU2, rid, s, e, act, cert, title, dr, xen, xzh, role=role)
for en, zh, s, e, act, title, dr, xen, xzh, role in [
        ('Fidel Castro', '菲德尔·卡斯特罗', 1976, 2008, F, 'title.president_of_the_council_of_ministers', '2 December 1976 – 24 February 2008', 'also President '
         'of the Council of State (D13 a; WorldStatesmen from 3 December)', '兼国务委员会主席（D13 a；WorldStatesmen作12月3日起）', 'head_of_government'),
        ('Raúl Castro', '劳尔·卡斯特罗', 2006, 2008, T, 'title.president_of_the_council_of_state', '31 July 2006 – 24 February 2008', 'acting for his brother '
         'after Fidel Castro\'s surgery (WorldStatesmen; D13 a); also acting First Secretary to 2011', '菲德尔·卡斯特罗手术后代其行事（WorldStatesmen；D13 a）；至2011年兼代理第一书记', 'head_of_state'),
        ('Raúl Castro', '劳尔·卡斯特罗', 2008, 2018, F, 'title.president_of_the_council_of_ministers', '24 February 2008 – 19 April 2018', 'also President '
         'of the Council of State (D13 a)', '兼国务委员会主席（D13 a）', 'head_of_government'),
        ('Miguel Díaz-Canel', '米格尔·迪亚斯-卡内尔', 2018, 2019, F, 'title.president_of_the_council_of_ministers', '19 April 2018 – 21 December 2019', 'also '
         'President of the Council of State, until the prime minister of the constitution of 2019 took office (D13 a)', '兼国务委员会主席，至2019年宪法所设总理就职（D13 a）', 'head_of_government')]:
    add(CU2, en, zh, s, e, act, CT, title, dr, xen, xzh, role=role)

# --- Jamaica (Commonwealth realm: monarch + governor-general + prime minister, A.3)
for rid, s, e, act, cert, title, dr, xen, xzh, role in [
        ('R021694', 1962, 2022, F, CT, 'title.queen', '6 August 1962 – 8 September 2022', 'Queen of Jamaica (styled so from 31 August 1962, WorldStatesmen)',
         '牙买加女王（WorldStatesmen：1962年8月31日起用此称号）', None),
        ('R021712', 2022, '', F, CT, 'title.king', '8 September 2022 – present', 'King of Jamaica', '牙买加国王', None),
        ('R021691', 1962, 1962, F, CT, GG, '6 August – 30 November 1962', 'the last colonial governor, governor-general at independence', '末任殖民地总督，独立时任总督', None),
        ('R021693', 1962, 1973, F, CT, GG, '1 December 1962 – 28 February 1973', 'the first Jamaican governor-general', '首位牙买加籍总督', None),
        ('R021698', 1973, 1973, T, CT, GG, '28 February – 27 June 1973', 'chief justice', '首席大法官', None),
        ('R021699', 1973, 1991, F, CT, GG, '27 June 1973 – 31 March 1991', '', '', None),
        ('R021702', 1991, 1991, T, CT, GG, '31 March – 1 August 1991', 'president of the Court of Appeal', '上诉法院院长', None),
        ('R021703', 1991, 2006, F, CT, GG, '1 August 1991 – 15 February 2006', '', '', None),
        ('R021706', 2006, 2009, F, CT, GG, '15 February 2006 – 26 February 2009', '', '', None),
        ('R021708', 2009, '', F, CT, GG, '26 February 2009 – present', 'in office in July 2026 (Ministry of Foreign Affairs of Jamaica)', '2026年7月在任（牙买加外交部）', None),
        ('R021692', 1962, 1967, F, CT, PM, '6 August 1962 – 23 February 1967', 'JLP; chief minister 1953–1955 and premier from April 1962; ill from 1964 '
         '(WorldStatesmen to 22 February)', '工党；1953—1955年任首席部长，1962年4月起任总理；1964年起患病（WorldStatesmen作至2月22日）', None),
        ('R021695', 1967, 1967, F, CT, PM, '23 February – 11 April 1967', 'JLP; won the election of 1967; died in office', '工党；赢得1967年大选；卒于任上', None),
        ('R021696', 1967, 1972, F, CT, PM, '11 April 1967 – 2 March 1972', 'JLP', '工党', None),
        ('R021697', 1972, 1980, F, CT, PM, '2 March 1972 – 1 November 1980', 'PNP; democratic socialism; re-elected 1976', '人民民族党；民主社会主义；1976年连任', None),
        ('R021700', 1980, 1989, F, CT, PM, '1 November 1980 – 10 February 1989', 'JLP; re-elected 1983 (boycotted by the PNP)', '工党；1983年连任（人民民族党抵制）', None),
        ('R021701', 1989, 1992, F, CT, PM, '10 February 1989 – 30 March 1992', 'PNP; resigned for his health', '人民民族党；因病辞职', None),
        ('R021704', 1992, 2006, F, CT, PM, '30 March 1992 – 30 March 2006', 'PNP; elected 1993, 1997, 2002', '人民民族党；1993、1997、2002年当选', None),
        ('R021705', 2006, 2007, F, CT, PM, '30 March 2006 – 11 September 2007', 'PNP; the first woman prime minister', '人民民族党；首位女总理', None),
        ('R021707', 2007, 2011, F, CT, PM, '11 September 2007 – 23 October 2011', 'JLP; resigned', '工党；辞职', None),
        ('R021709', 2011, 2012, F, CT, PM, '23 October 2011 – 5 January 2012', 'JLP', '工党', None),
        ('R021710', 2012, 2016, F, CT, PM, '5 January 2012 – 3 March 2016', 'PNP; won the election of 2011', '人民民族党；赢得2011年大选', None),
        ('R021711', 2016, '', F, CT, PM, '3 March 2016 – present', 'JLP; elected 2016, 2020 and 2025; in office in November 2026', '工党；2016、2020、2025年当选；2026年11月在任', None)]:
    chk(JAM, rid, s, e, act, cert, title, dr, xen, xzh, role=role)
add(JAM, 'Donald Sangster', '唐纳德·桑斯特', 1964, 1967, T, PB, PM, 'February 1964 – 23 February 1967', 'acting for the ailing Bustamante '
    '(WorldStatesmen)', '代患病之布斯塔曼特行事（WorldStatesmen）', role='head_of_government')
add(JAM, 'Steadman Fuller', '斯特德曼·富勒', 2024, 2025, T, PB, GG, '16 December 2024 – 14 February 2025', 'custos of Kingston, acting for Allen '
    '(WorldStatesmen); he read the Throne Speech of February 2025', '金斯敦监护官，代艾伦行事（WorldStatesmen）；宣读2025年2月御座致辞', role='governor_general')

# --- the Commonwealth of the Bahamas
for rid, s, e, act, cert, title, dr, xen, xzh, role in [
        ('R022147', 1973, 2022, F, CT, 'title.queen', '10 July 1973 – 8 September 2022', 'Queen of the Commonwealth of The Bahamas (styled so from 27 December '
         '1973, WorldStatesmen)', '巴哈马联邦女王（WorldStatesmen：1973年12月27日起用此称号）', None),
        ('R022164', 2022, '', F, CT, 'title.king', '8 September 2022 – present', 'King of the Commonwealth of The Bahamas', '巴哈马联邦国王', None),
        ('R022145', 1973, 1979, F, CT, GG, '1 August 1973 – 22 January 1979', 'incapacitated from 2 September 1976 (WorldStatesmen); died in office',
         '1976年9月2日起失能（WorldStatesmen）；卒于任上', None),
        ('R022148', 1979, 1988, F, CT, GG, '22 January 1979 – 25 June 1988', 'acting to 23 September 1979 (and for the incapacitated Butler from 2 September '
         '1976, WorldStatesmen)', '至1979年9月23日为代理（WorldStatesmen：自1976年9月2日起代失能之巴特勒）', None),
        ('R022149', 1988, 1992, F, CT, GG, '26 June 1988 – 1 January 1992', 'acting to 28 February 1991', '至1991年2月28日为代理', None),
        ('R022150', 1992, 1995, F, CT, GG, '2 January 1992 – 2 January 1995', '', '', None),
        ('R022152', 1995, 2001, F, CT, GG, '3 January 1995 – 13 November 2001', '', '', None),
        ('R022153', 2001, 2005, F, CT, GG, '13 November 2001 – 30 November 2005', 'acting to 1 January 2002; the first woman governor-general', '至2002年1月1日为代理；'
         '首位女总督', None),
        ('R022155', 2005, 2006, T, CT, GG, '1 December 2005 – 1 February 2006', '', '', None),
        ('R022156', 2006, 2010, F, CT, GG, '1 February 2006 – 14 April 2010', '', '', None),
        ('R022158', 2010, 2014, F, CT, GG, '14 April 2010 – 8 July 2014', '', '', None),
        ('R022160', 2014, 2019, F, CT, GG, '8 July 2014 – 28 June 2019', '', '', None),
        ('R022162', 2019, 2023, F, CT, GG, '28 June 2019 – 31 August 2023', '', '', None),
        ('R022165', 2023, '', F, CT, GG, '1 September 2023 – present', 'in office in November 2026', '2026年11月在任', None),
        ('R022146', 1973, 1992, F, CT, PM, '10 July 1973 – 21 August 1992', 'PLP; premier from 1967, prime minister from 1969; re-elected 1977, 1982, 1987',
         '进步自由党；1967年起任首席部长，1969年起任总理；1977、1982、1987年连任', None),
        ('R022151', 1992, 2002, F, CT, PM, '21 August 1992 – 3 May 2002', 'FNM; re-elected 1997', '自由民族运动；1997年连任', None),
        ('R022154', 2002, 2007, F, CT, PM, '3 May 2002 – 4 May 2007', 'PLP', '进步自由党', None),
        ('R022157', 2007, 2012, F, CT, PM, '4 May 2007 – 8 May 2012', 'FNM', '自由民族运动', None),
        ('R022159', 2012, 2017, F, CT, PM, '8 May 2012 – 11 May 2017', 'PLP', '进步自由党', None),
        ('R022161', 2017, 2021, F, CT, PM, '11 May 2017 – 17 September 2021', 'FNM', '自由民族运动', None),
        ('R022163', 2021, '', F, CT, PM, '17 September 2021 – present', 'PLP; re-elected on 12 May 2026 and sworn in on 14 May; in office in November 2026',
         '进步自由党；2026年5月12日连任，5月14日宣誓；2026年11月在任', None)]:
    chk(BAH, rid, s, e, act, cert, title, dr, xen, xzh, role=role)
add(BAH, 'John Paul', '约翰·保罗', 1973, 1973, F, CT, GG, '10 July – 31 July 1973', 'the last colonial governor, governor-general at independence', '末任殖民地总督，'
    '独立时任总督', role='governor_general')
add(BAH, 'Cynthia Pratt', '辛西娅·普拉特', 2005, 2005, T, PB, PM, '4 May – 22 June 2005', 'deputy prime minister, acting for Christie after his stroke '
    '(WorldStatesmen)', '副总理，克里斯蒂中风后代其行事（WorldStatesmen）', role='head_of_government')

# --- the added maroon polities
for pid_, en, zh, s, e, title, dr, xen, xzh, sp, ep, cert in [
        (LEE, 'Cudjoe', '卡乔', 1720, 1740, 'title.captain', '1720 – 1740', '"leader from 1720" (WorldStatesmen), after killing a rival for the leadership; '
         'signed the treaty of 1 March 1739 and remained colonel-in-chief of the Leeward Maroons under it to his death (c. 1764)',
         '“自1720年为首领”（WorldStatesmen），杀死争位之对手后继位；签署1739年3月1日条约，并依约任背风逃奴总上校至去世（约1764年）', XA, XA, PB),
        (WIN, 'Quao', '夸奥', 1720, 1746, 'title.captain', 'c. 1720 – c. 1746', 'shared the leadership with Nanny; signed the treaty of 1740; replaced by the '
         'superintendents at Crawford\'s Town', '与南妮共同领导；签署1740年条约；于克劳福德镇为监管人所撤换', CA, CA, PB),
        (WIN, 'Nanny', '南妮', 1720, 1740, 'title.leader', 'c. 1720 – 1740', 'Queen Nanny, spiritual and war leader of Nanny Town; refused to sign the treaty '
         'but accepted the land patent for New Nanny Town (Moore Town)', '“南妮女王”，南妮镇之精神与战争领袖；拒签条约然接受新南妮镇（穆尔镇）之土地特许', CA, XA, PB)]:
    add(pid_, en, zh, s, e, F, cert, title, dr, xen, xzh, role='head_of_state', sp=sp, ep=ep)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows (split at the gaps, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, share=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    extra = dict(share_pct=str(share[0]), share_year=str(share[1])) if share else {}
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **extra)
def spans_of(pid_):
    return [(int(s['start']), s['end'], s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, share=None):
    """One row per span, cut to [s, e]."""
    for s0, e0, sp0, ep0 in spans_of(pid_):
        e0i = int(e0) if e0 else 9999
        lo = max(s0, s) if s is not None else s0
        hi = min(e0i, e) if e is not None else e0i
        if lo >= hi and not (lo == hi == s0 == e0i):
            continue
        sp = sp0 if lo == s0 else ''
        ep = ep0 if hi == e0i else ''
        sh = share if share and lo <= share[1] <= hi else None
        A(pid_, attr, val, role, lo, '' if hi == 9999 else hi, nen, nzh, cert=cert, sp=sp, ep=ep, share=sh)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert)
DRP = (DR1, DR2, DR3)
for pid_ in DRP + (CU1, CU2):
    AS(pid_, 'language', 'lang.spanish', 'official', 'Spanish, the language of the constitutions, laws and administration', '西班牙语，宪法、法律与行政之语言', CT)
for pid_ in (DR1, DR2):
    AS(pid_, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state in the constitutions (enwiki infobox: Roman Catholic)',
       '天主教，诸宪法所定之国家宗教（英文维基信息框：罗马天主教）', PB)
AS(DR3, 'religion', 'rel.catholicism', 'majority', 'Catholics the large majority through the 20th century; the Concordat of 1954 gave the Church a '
   'privileged status', '天主教徒于20世纪为绝大多数；1954年政教协定赋予教会特殊地位', PB, e=2009)
AS(DR3, 'religion', 'rel.catholicism', 'major', 'Roman Catholics 30.1% in 2023 (WorldStatesmen); the shift to the Evangelical churches came in the '
   '2000s–2010s, so the stored change year (2010) is approximate', '2023年罗马天主教徒30.1%（WorldStatesmen）；转向福音派教会发生于2000—2010年代，故所存变化年份（2010年）为约数', PB,
   s=2010, share=(30.1, 2023))
AS(DR3, 'religion', 'rel.protestantism', 'majority', 'Evangelicals 50.2% in 2023 (WorldStatesmen), mostly Pentecostal; the change year is approximate',
   '2023年福音派50.2%（WorldStatesmen），多为五旬节派；变化年份为约数', PB, s=2010, share=(50.2, 2023))
AS(DR1, 'ethnic_group', 'eth.european', 'major', 'Whites about 100,000 of some 230,000 in 1845 (enwiki "Dominican Republic")', '1845年约二十三万人中白人约十万'
   '（英文维基“Dominican Republic”）', PB, share=(43.5, 1845))
AS(DR1, 'ethnic_group', 'eth.mulatto', 'major', 'Mulattoes about 90,000 in 1845 (enwiki)', '1845年穆拉托人约九万（英文维基）', PB, share=(39.1, 1845))
AS(DR1, 'ethnic_group', 'eth.african', 'minor', 'Blacks about 40,000 in 1845 (enwiki)', '1845年黑人约四万（英文维基）', PB, share=(17.4, 1845))
AS(DR2, 'ethnic_group', 'eth.mulatto', 'major', 'People of mixed descent, as in 1845 (no census before 1920)', '混血居民，同1845年（1920年前无人口普查）', PB)
AS(DR2, 'ethnic_group', 'eth.european', 'major', 'Whites, as in 1845 (no census before 1920)', '白人，同1845年（1920年前无人口普查）', PB)
AS(DR3, 'ethnic_group', 'eth.mestizo', 'majority', 'Mixed 70.4% in 2014 (mestizo or indio 58%, mulatto 12.4%; WorldStatesmen): the Dominican "indio" '
   'denotes mixed African and European descent', '2014年混血70.4%（混血或“印第安”58%，穆拉托12.4%；WorldStatesmen）：多米尼加之“indio”指非欧混血', PB, share=(70.4, 2014))
AS(DR3, 'ethnic_group', 'eth.african', 'minor', 'Black 15.8% in 2014 (WorldStatesmen)', '2014年黑人15.8%（WorldStatesmen）', PB, share=(15.8, 2014))
AS(DR3, 'ethnic_group', 'eth.european', 'minor', 'White 13.5% in 2014 (WorldStatesmen)', '2014年白人13.5%（WorldStatesmen）', PB, share=(13.5, 2014))
AS(DR1, 'capital', 'place.santo_domingo', 'seat', 'Santo Domingo; the Cibao government sat at Santiago in 1857–1858', '圣多明各；锡瓦奥政府1857—1858年驻圣地亚哥', CT)
AS(DR2, 'capital', 'place.santiago_de_los_caballeros', 'seat', 'Santiago de los Caballeros, seat of the Restoration government', '圣地亚哥—德洛斯卡瓦列罗斯，复国政府驻地', CT, e=1865)
AS(DR2, 'capital', 'place.santo_domingo', 'seat', 'Santo Domingo from the Spanish withdrawal', '西班牙撤离后为圣多明各', CT, s=1865)
AS(DR3, 'capital', 'place.santo_domingo', 'seat', 'Santo Domingo (WorldStatesmen: to 8 January 1936)', '圣多明各（WorldStatesmen：至1936年1月8日）', CT, e=1936)
AS(DR3, 'capital', 'place.ciudad_trujillo', 'seat', 'The capital renamed Ciudad Trujillo, 8 January 1936 – 21 November 1961 (WorldStatesmen)', '首都更名特鲁希略城，'
   '1936年1月8日—1961年11月21日（WorldStatesmen）', CT, s=1936, e=1961)
AS(DR3, 'capital', 'place.santo_domingo', 'seat', 'Santo Domingo again from 21 November 1961', '1961年11月21日起复称圣多明各', CT, s=1961)
AS(CU1, 'religion', 'rel.catholicism', 'majority', 'Catholicism the faith of most Cubans; Church and state separated by the constitution of 1901',
   '天主教为多数古巴人之信仰；1901年宪法实行政教分离', PB)
AS(CU1, 'ethnic_group', 'eth.european', 'majority', 'Whites the majority in the censuses of the republic; Spanish immigration of more than 750,000 in '
   '1899–1930 (enwiki "Demographics of Cuba")', '共和国诸次普查中白人居多数；1899—1930年西班牙移民逾七十五万（英文维基“Demographics of Cuba”）', PB)
AS(CU1, 'ethnic_group', 'eth.mulatto', 'major', 'People of mixed descent, the largest minority', '混血居民，最大之少数', PB)
AS(CU2, 'religion', 'rel.catholicism', 'majority', 'Roman Catholics 52.9% in 2025, Spiritists 17.2%, agnostics and atheists 21.5% (WorldStatesmen); '
   'practice was discouraged under the atheist state', '2025年罗马天主教徒52.9%，招魂派17.2%，不可知论者与无神论者21.5%（WorldStatesmen）；无神论国家时期宗教实践受抑', PB, share=(52.9, 2025))
AS(CU2, 'ethnic_group', 'eth.european', 'majority', 'White 64.1% in the census of 2012 (WorldStatesmen)', '2012年人口普查白人64.1%（WorldStatesmen）', CT, share=(64.1, 2012))
AS(CU2, 'ethnic_group', 'eth.mulatto', 'major', 'Mulatto or mixed 26.6% in 2012 (WorldStatesmen)', '2012年穆拉托或混血26.6%（WorldStatesmen）', CT, share=(26.6, 2012))
AS(CU2, 'ethnic_group', 'eth.african', 'small', 'Black 9.3% in 2012 (WorldStatesmen)', '2012年黑人9.3%（WorldStatesmen）', CT, share=(9.3, 2012))
AS(CU2, 'ideology', 'ideo.marxism_leninism', 'official', 'Marxism–Leninism, declared by Castro in December 1961 and made the state\'s ideology by the '
   'constitution of 1976 (D12 a)', '马克思列宁主义，卡斯特罗于1961年12月宣布，1976年宪法定为国家意识形态（D12 a）', CT, s=1961)
AS(CU2, 'ideology', 'ideo.state_atheism', 'official', 'An atheist state until the amendments of 1992 declared it secular', '无神论国家，至1992年修宪改称世俗国家', PB, s=1961, e=1992)
for pid_ in (CU1, CU2):
    AS(pid_, 'capital', 'place.havana', 'seat', 'Havana', '哈瓦那', CT)
for pid_, lang, nen, nzh, eth, share_e, enen, enzh, prot, rel_share, renen, renzh, cap in [
        (JAM, 'lang.jamaican_patois', 'Jamaican Patois, the first language of most Jamaicans (enwiki "Jamaica"); prevalence only', '牙买加克里奥尔语，多数牙买加人之'
         '第一语言（英文维基“Jamaica”）；仅为占比', 'eth.afro_jamaican', (92.1, 2011), 'Black 92.1% in the census of 2011 (WorldStatesmen)', '2011年人口普查黑人92.1%（WorldStatesmen）',
         'rel.protestantism', (64.8, 2011), 'Protestants 64.8% in 2011 (Seventh-day Adventists, Pentecostals, the Church of God, Baptists; WorldStatesmen)',
         '2011年新教徒64.8%（复临安息日会、五旬节派、上帝教会、浸信会；WorldStatesmen）', 'place.kingston'),
        (BAH, 'lang.bahamian_creole', 'Bahamian Creole, the vernacular of most Bahamians (enwiki "The Bahamas"); prevalence only', '巴哈马克里奥尔语，多数巴哈马人之'
         '日常语言（英文维基“The Bahamas”）；仅为占比', 'eth.afro_bahamian', (90.6, 2010), 'African descent 90.6% in 2010 (WorldStatesmen)', '2010年非洲裔90.6%（WorldStatesmen）',
         'rel.protestantism', (69.9, 2010), 'Protestants 69.9% in 2010 (Baptists 34.9%, Anglicans 13.7%; WorldStatesmen)', '2010年新教徒69.9%（浸信会34.9%，圣公会13.7%；'
         'WorldStatesmen）', 'place.nassau')]:
    AS(pid_, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
    AS(pid_, 'language', lang, 'predominant', nen, nzh, PB)
    AS(pid_, 'ethnic_group', eth, 'predominant', enen, enzh, CT, share=share_e)
    AS(pid_, 'religion', prot, 'majority', renen, renzh, CT, share=rel_share)
    AS(pid_, 'capital', cap, 'seat', {'place.kingston': 'Kingston', 'place.nassau': 'Nassau'}[cap], {'place.kingston': '金斯敦', 'place.nassau': '拿骚'}[cap], CT)
AS(BAH, 'religion', 'rel.catholicism', 'minor', 'Roman Catholics 12% in 2010 (WorldStatesmen)', '2010年罗马天主教徒12%（WorldStatesmen）', CT, share=(12, 2010))
for pid_, cap, cnen, cnzh in [(LEE, 'place.cudjoes_town', 'Cudjoe\'s Town in the Cockpit Country, with Accompong', '驾驶舱地带之卡乔镇，并阿康蓬'),
                              (WIN, 'place.nanny_town', 'Nanny Town in the Blue Mountains', '蓝山中之南妮镇')]:
    AS(pid_, 'language', 'lang.jamaican_maroon_creole', 'predominant', 'The Maroon creole (Kromanti), with an Akan element (enwiki "Jamaican Maroon Creole")',
       '逃奴克里奥尔语（克罗曼蒂语），含阿坎语成分（英文维基“Jamaican Maroon Creole”）', PB)
    AS(pid_, 'ethnic_group', 'eth.akan', 'ruling', 'Akan ("Coromantee") leaders and warriors' if pid_ == LEE else 'Akan leaders (Nanny, by Maroon tradition an '
       'Asante woman)', '阿坎（“科罗曼蒂”）首领与战士' if pid_ == LEE else '阿坎首领（依逃奴传统南妮为阿散蒂女性）', PB)
    AS(pid_, 'religion', 'rel.akan_religion', 'major', 'Akan-derived practices (the Kromanti play) beside Christianity learned on the estates',
       '源自阿坎之仪式（克罗曼蒂之舞）与庄园所习之基督教并存', PB)
    AS(pid_, 'capital', cap, 'seat', cnen, cnzh, PB)
GT(DR1, [(1844, 1861, 'gov.auth', PB, 'Caudillo presidents with the dictatorial powers of art. 210 of the constitution of 1844 (D5 a)', '享1844年宪法第210条独裁权力之军阀总统（D5 a）')])
GT(DR2, [(1863, 1865, 'gov.provisional', CT, 'The Restoration government of the war against Spain', '对西班牙战争中之复国政府'),
         (1865, 1879, 'gov.auth', PB, 'Caudillos of the Red and Blue parties raised by revolts', '由起事拥立之红党与蓝党军阀'),
         (1879, 1887, 'gov.rep.presidential', PB, 'Blue Party presidents elected for two-year terms', '任期两年之蓝党民选总统'),
         (1887, 1899, 'gov.personalist', CT, 'Heureaux\'s personal dictatorship', '厄鲁之个人独裁'),
         (1899, 1916, 'gov.auth', PB, 'Presidents raised and removed by the Jimenista and Horacista factions', '由希门尼斯派与奥拉西奥派拥立与推翻之总统')])
GT(DR3, [(1924, 1930, 'gov.rep.presidential', CT, 'An elected president under the constitution of 1924', '依1924年宪法之民选总统'),
         (1930, 1961, 'gov.personalist', CT, 'Trujillo\'s dictatorship, through himself or puppet presidents (D10 a)', '特鲁希略之独裁，亲任或借傀儡总统（D10 a）'),
         (1961, 1963, 'gov.provisional', CT, 'Balaguer under Ramfis Trujillo, then the Council of State (D8 a)', '拉姆菲斯·特鲁希略控制下之巴拉格尔，继为国务委员会（D8 a）'),
         (1963, 1963, 'gov.rep.presidential', CT, 'Bosch, the elected president (D8 a)', '民选总统博什（D8 a）'),
         (1963, 1965, 'gov.military', PB, 'A civilian Triumvirate installed and upheld by the army (D8 a)', '军方扶立并维持之文人三人执政（D8 a）'),
         (1965, 1966, 'gov.provisional', CT, 'Rival governments in the civil war, then García-Godoy\'s provisional government (D8 a, D9 a)', '内战中之对立政府，继为'
          '加西亚-戈多伊之临时政府（D8 a、D9 a）'),
         (1966, 1978, 'gov.auth', PB, 'Balaguer\'s elected presidency with repression of the opposition', '压制反对派之巴拉格尔民选总统任期'),
         (1978, '', 'gov.rep.presidential', CT, 'Elected presidents under the constitutions of 1966, 1994 and 2010', '依1966年、1994年与2010年宪法之民选总统')])
GT(CU1, [(1902, 1906, 'gov.rep.presidential', CT, 'An elected president under the constitution of 1901', '依1901年宪法之民选总统'),
         (1909, 1925, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1901', '依1901年宪法之民选总统'),
         (1925, 1933, 'gov.auth', PB, 'Machado, elected in 1924, ruling by the extension of powers and repression', '1924年当选之马查多，以延权与镇压统治'),
         (1933, 1940, 'gov.military', PB, 'Presidents made and unmade by Batista\'s army (D10 a)', '由巴蒂斯塔军队拥立与罢黜之总统（D10 a）'),
         (1940, 1952, 'gov.rep.semi_presidential', PB, 'Elected presidents with a prime minister they appointed and removed, responsible to Congress (president-'
          'parliamentary, D11 a)', '民选总统，其任免对国会负责之总理（总统—议会制，D11 a）'),
         (1952, 1959, 'gov.military', CT, 'Batista\'s military dictatorship after the coup of 1952', '1952年政变后巴蒂斯塔之军事独裁')])
GT(CU2, [(1959, 1961, 'gov.auth', PB, 'The revolutionary government of the 26th of July Movement under the Fundamental Law (D12 a)', '依《根本法》之“七二六运动”革命政府（D12 a）'),
         (1961, '', 'gov.party.communist', CT, 'A communist state: the ORI (1961), the PURSC (1962) and the Communist Party of Cuba (1965), whose leading role '
          'the constitution of 1976 wrote in (D12 a)', '共产主义国家：革命统一组织（1961年）、社会主义革命统一党（1962年）与古巴共产党（1965年），1976年宪法载明其领导地位（D12 a）')])
for pid_ in (JAM, BAH):
    GT(pid_, [(spans_of(pid_)[0][0], '', 'gov.mon.realm', CT, 'The King or Queen, a governor-general and a prime minister responsible to Parliament',
               '国王或女王、总督与对议会负责之总理')])
GT(LEE, [(1690, 1740, 'gov.mon', PB, 'A paramount captain with his captains and council, on the Akan model', '依阿坎模式之最高首领偕其将领与议事')])
GT(WIN, [(1720, 1746, 'gov.mon', DP, 'Leaders shared between Nanny and Quao, with their captains', '南妮与夸奥共同领导，偕其将领')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (DR1, 'historiographic', 'First Republic', '第一共和国', 1844, 1861, 'Primera República (enwiki "First Dominican Republic")', 'Primera República（英文维基'
         '“First Dominican Republic”）'),
        (DR2, 'historiographic', 'Second Republic', '第二共和国', 1863, 1916, 'Segunda República (enwiki "Second Dominican Republic", from 1865)', 'Segunda '
         'República（英文维基“Second Dominican Republic”，自1865年起）'),
        (DR3, 'historiographic', 'Third Republic', '第三共和国', 1924, 1966, 'Tercera República, 12 July 1924 – 1 July 1966 (enwiki "Third Dominican Republic")',
         'Tercera República，1924年7月12日—1966年7月1日（英文维基“Third Dominican Republic”）'),
        (JAM, 'official', 'Jamaica', '牙买加', 1962, '', 'The name in the constitution of 1962', '1962年宪法所定名称'),
        (LEE, 'alternative', 'Trelawny Town Maroons', '特里劳尼镇逃奴', 1690, 1740, 'Cudjoe\'s Town was renamed Trelawny Town after the treaty (enwiki)',
         '卡乔镇于条约后更名特里劳尼镇（英文维基）'),
        (WIN, 'alternative', 'Nanny Town Maroons', '南妮镇逃奴', 1720, 1746, 'After their principal town (enwiki "Nanny Town")', '得名于其主要城镇（英文维基“Nanny Town”）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh):
    return (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh)
def CL(name, y0, y1, a):
    return (f'Cliopatria\'s "{name}" layer for {y0}–{y1}, {a:,} km²', f'Cliopatria“{name}”{y0}—{y1}年图层，{a:,}平方公里')
def interp(tab, y):
    if y in tab:
        return tab[y]
    a = max(k for k in tab if k < y); b = min(k for k in tab if k > y)
    return tab[a] + (tab[b] - tab[a]) * (y - a) / (b - a)
CID = {1850: 146, 1870: 242, 1900: 515, 1910: 688, 1920: 879, 1930: 1256, 1940: 1674}
CIC = {1900: 1658, 1910: 2219, 1920: 2997, 1930: 3837, 1940: 4566}
UND = {1950: 2380, 1955: 2796, 1960: 3312, 1965: 3900, 1970: 4524, 1975: 5169, 1980: 5826, 1985: 6524, 1990: 7245, 1995: 7978, 2000: 8663, 2005: 9343,
       2010: 10017, 2015: 10528, 2020: 11107}
UNC = {1950: 5920, 1955: 6539, 1960: 7141, 1965: 7952, 1970: 8715, 1975: 9438, 1980: 9835, 1985: 10097, 1990: 10662, 1995: 10947, 2000: 11146,
       2005: 11218, 2010: 11168, 2015: 11239, 2020: 11182}
UNJ = {1962: 1679, 1965: 1760, 1970: 1869, 1975: 2012, 1980: 2132, 1985: 2297, 1990: 2365, 1995: 2462, 2000: 2582, 2005: 2682, 2010: 2741, 2015: 2793,
       2020: 2735}
UNB = {1973: 181, 1975: 189, 1980: 211, 1985: 235, 1990: 256, 1995: 280, 2000: 298, 2005: 328, 2010: 351, 2015: 374, 2020: 396}
def POP(tab, y, what_en, what_zh, page):
    """(value in millions, method, en, zh) from a series in thousands."""
    v = round(interp(tab, y) / 1000, 2 if interp(tab, y) >= 1000 else 3)
    if y in tab:
        return v, ('estimate' if what_en == 'Clio-Infra' else 'published'), f'{what_en} for {y}, {tab[y]:,} thousand{page}', f'{what_zh}{y}年{tab[y]:,}千{page}'
    a = max(k for k in tab if k < y); b = min(k for k in tab if k > y)
    return v, 'derived', (f'interpolated for {y} in the {what_en} series ({a}: {tab[a]:,}; {b}: {tab[b]:,} thousand){page}'), \
        f'据{what_zh}序列内插之{y}年数据（{a}年：{tab[a]:,}千；{b}年：{tab[b]:,}千）{page}'
def MP(a, ay, aname, ay0, ay1, area, tab, py, wen, wzh, page='', pc=PB, am='gis', ac=CT):
    p, pm, pen, pzh = POP(tab, py, wen, wzh, page)
    return M(a, ay, am, ac, *CL(aname, ay0, ay1, area), p, py, pm, pc, pen, pzh)
CI_, CIZ = 'Clio-Infra', 'Clio-Infra'
UN_, UNZ = 'UN estimate', '联合国估计'
AV_, AVZ = 'average population', '年均人口'
MEAS = {
    DR1: [M(52.668, 1850, 'gis', PB, *CL('Dominican Republic', 1846, 1860, 52668), 0.28, 1861, 'published', PB, 'about 280,000 at the annexation (enwiki '
            '"Spanish annexation of the Dominican Republic"); about 230,000 in 1845 (enwiki "Dominican Republic"); Clio-Infra gives 146 thousand for 1850',
            '兼并时约二十八万（英文维基“Spanish annexation of the Dominican Republic”）；1845年约二十三万（英文维基“Dominican Republic”）；Clio-Infra 1850年作146千')],
    DR2: [MP(52.668, 1865, 'Dominican Republic', 1865, 1915, 52668, CID, 1865, CI_, CIZ),
          MP(52.668, 1875, 'Dominican Republic', 1865, 1915, 52668, CID, 1879, CI_, CIZ),
          MP(52.668, 1885, 'Dominican Republic', 1865, 1915, 52668, CID, 1887, CI_, CIZ),
          MP(52.668, 1895, 'Dominican Republic', 1865, 1915, 52668, CID, 1899, CI_, CIZ),
          MP(52.668, 1910, 'Dominican Republic', 1865, 1915, 52668, CID, 1916, CI_, CIZ)],
    DR3: [MP(52.668, 1925, 'Dominican Republic', 1924, 2024, 52668, CID, 1930, CI_, CIZ),
          MP(52.668, 1950, 'Dominican Republic', 1924, 2024, 52668, UND, 1960, UN_, UNZ, ' (enwiki "Demographics of the Dominican Republic")', CT),
          MP(52.668, 1962, 'Dominican Republic', 1924, 2024, 52668, UND, 1962, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 1963, 'Dominican Republic', 1924, 2024, 52668, UND, 1963, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 1964, 'Dominican Republic', 1924, 2024, 52668, UND, 1965, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 1966, 'Dominican Republic', 1924, 2024, 52668, UND, 1966, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 1975, 'Dominican Republic', 1924, 2024, 52668, UND, 1978, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 1990, 'Dominican Republic', 1924, 2024, 52668, UND, 1996, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 2005, 'Dominican Republic', 1924, 2024, 52668, UND, 2010, UN_, UNZ, ' (enwiki)', CT),
          MP(52.668, 2020, 'Dominican Republic', 1924, 2024, 52668, UND, 2020, UN_, UNZ, ' (enwiki)', CT)],
    CU1: [MP(120.798, 1905, 'Republic of Cuba', 1905, 1907, 120798, CIC, 1905, CI_, CIZ),
          MP(120.798, 1915, 'Republic of Cuba', 1911, 1925, 120798, CIC, 1925, CI_, CIZ),
          MP(123.727, 1930, 'Republic of Cuba', 1926, 1957, 123727, CIC, 1933, CI_, CIZ),
          MP(123.727, 1936, 'Republic of Cuba', 1926, 1957, 123727, CIC, 1940, CI_, CIZ),
          MP(123.727, 1946, 'Republic of Cuba', 1926, 1957, 123727, UNC, 1952, AV_, AVZ, ' (enwiki "Demographics of Cuba")', CT),
          MP(123.727, 1955, 'Republic of Cuba', 1926, 1957, 123727, UNC, 1958, AV_, AVZ, ' (enwiki)', CT)],
    CU2: [MP(124.136, 1960, 'Communist Cuba', 1960, 2024, 124136, UNC, 1961, AV_, AVZ, ' (enwiki "Demographics of Cuba")', CT),
          MP(124.136, 1970, 'Communist Cuba', 1960, 2024, 124136, UNC, 1976, AV_, AVZ, ' (enwiki)', CT),
          MP(124.136, 1985, 'Communist Cuba', 1960, 2024, 124136, UNC, 1991, AV_, AVZ, ' (enwiki)', CT),
          MP(124.136, 2000, 'Communist Cuba', 1960, 2024, 124136, UNC, 2005, AV_, AVZ, ' (enwiki)', CT),
          MP(124.136, 2015, 'Communist Cuba', 1960, 2024, 124136, UNC, 2015, AV_, AVZ, ' (enwiki; 9.75 million in 2024 after the emigration of the '
             '2020s)', CT)],
    JAM: [MP(13.067, 1965, 'Jamaica', 1963, 2024, 13067, UNJ, 1972, UN_, UNZ, ' (enwiki "Demographics of Jamaica")', CT),
          MP(13.067, 1980, 'Jamaica', 1963, 2024, 13067, UNJ, 1989, UN_, UNZ, ' (enwiki)', CT),
          MP(13.067, 2000, 'Jamaica', 1963, 2024, 13067, UNJ, 2007, UN_, UNZ, ' (enwiki)', CT),
          MP(13.067, 2015, 'Jamaica', 1963, 2024, 13067, UNJ, 2015, UN_, UNZ, ' (enwiki)', CT)],
    BAH: [MP(19.132, 1980, 'Commonwealth of The Bahamas', 1973, 2024, 19132, UNB, 1992, AV_, AVZ, ' (enwiki "Demographics of the Bahamas")', CT),
          MP(19.132, 1995, 'Commonwealth of The Bahamas', 1973, 2024, 19132, UNB, 2002, AV_, AVZ, ' (enwiki)', CT),
          MP(19.132, 2015, 'Commonwealth of The Bahamas', 1973, 2024, 19132, UNB, 2020, AV_, AVZ, ' (enwiki)', CT)],
    LEE: [M(1, 1735, 'estimate', DP, 'rough: the part of the Cockpit Country held by the Leeward towns (no Cliopatria layer)', '粗略：背风诸镇所据之驾驶舱地带部分（无Cliopatria图层）',
            0.0006, 1739, 'estimate', DP, 'rough: Trelawny Town had 276 people in 1740 (enwiki "Cudjoe\'s Town"), Accompong a few hundred more',
            '粗略：特里劳尼镇1740年有276人（英文维基“Cudjoe\'s Town”），阿康蓬另有数百人')],
    WIN: [M(1.5, 1735, 'estimate', DP, 'rough: the Blue Mountain districts around Nanny Town (no Cliopatria layer)', '粗略：南妮镇周围之蓝山地区（无Cliopatria图层）',
            0.0003, 1740, 'estimate', DP, 'rough: a colonial census just after the treaty counted about 300 Windward Maroons (enwiki "Crawford\'s Town")',
            '粗略：条约后不久之殖民地统计约三百名向风逃奴（英文维基“Crawford\'s Town”）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e, (sid, s, e, ay)
        assert s <= py <= e, (sid, s, e, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)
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
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA if e != '' else '')
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
SD, SC, SJ = SRC[DR1], SRC[CU1], SRC[JAM]
# the Dominican Republic
ev('Dominican Declaration of Independence', '多米尼加独立宣言', 'evt.independence', 1844, 1844, [(DR1, 'party', ST_), (HAI, 'affected', '')],
   'La Trinitaria and the conservatives proclaimed independence from Haiti at the Puerta del Conde in Santo Domingo on 27 February 1844.', '“三位一体社”与保守派'
   '于1844年2月27日在圣多明各康德门宣布脱离海地独立。', SD, start_month=2, start_day=27)
ev('Constitution of San Cristóbal', '圣克里斯托瓦尔宪法', 'evt.constitution', 1844, 1844, [(DR1, 'party', '')],
   'The first Dominican constitution (6 November 1844); its article 210 gave President Santana dictatorial powers for the war.', '多米尼加首部宪法（1844年11月6日）；'
   '其第210条授予桑塔纳总统战时独裁权力。', SD)
ev('Cibao Revolution', '锡瓦奥革命', 'evt.civil_war', 1857, 1858, [(DR1, 'party', '')],
   'The tobacco growers of the Cibao rose against Báez\'s paper money (July 1857), set up a government at Santiago under Valverde and besieged Santo '
   'Domingo until Báez capitulated (June 1858); Santana then seized power.', '锡瓦奥烟农反抗巴埃斯之纸币（1857年7月），于圣地亚哥成立以巴尔韦德为首之政府，围攻圣多明各至巴埃斯投降'
   '（1858年6月）；桑塔纳随即夺权。', SD)
ev('Spanish annexation of the Dominican Republic', '西班牙兼并多米尼加共和国', 'evt.annexation', 1861, 1861, [(DR1, 'party', EN_), (CAS, 'party', '')],
   'Santana proclaimed the reincorporation into Spain on 18 March 1861 and became captain-general (A0850).', '桑塔纳于1861年3月18日宣布重新并入西班牙并任都督（A0850）。', SD,
   start_month=3, start_day=18, wikidata='Q16933273')
ev('Dominican Restoration War', '多米尼加复国战争', 'evt.war', 1863, 1865, [(DR2, 'party', ST_), (CAS, 'party', '')],
   'From the Grito de Capotillo (16 August 1863) and the act of independence at Santiago to Spain\'s annulment of the annexation (1865) and withdrawal.',
   '自卡波蒂略呐喊（1863年8月16日）与圣地亚哥独立法案至西班牙废止兼并（1865年）并撤军。', SD, wikidata='Q3815421')
ev('Six Years\' War', '六年战争', 'evt.civil_war', 1868, 1874, [(DR2, 'party', '')],
   'The Blue caudillos\' war against Báez\'s Six Years and his plan to annex the country to the United States, ended by the revolution of November 1873.',
   '蓝党军阀对抗巴埃斯之“六年”及其并入美国之计划，以1873年11月革命告终。', SD, wikidata='Q24204921')
ev('Assassination of Ulises Heureaux', '乌利塞斯·厄鲁遇刺', 'evt.assassination', 1899, 1899, [(DR2, 'party', PH_)],
   'The dictator was shot at Moca on 26 July 1899 by young conspirators of the Cibao.', '独裁者于1899年7月26日在莫卡为锡瓦奥青年密谋者枪杀。', SD, start_month=7, start_day=26)
ev('Dominican customs receivership', '多米尼加海关接管', 'evt.treaty', 1905, 1905, [(DR2, 'party', ''), (USA, 'party', '')],
   'The agreement of 1905 (treaty of 1907) placed the customs under a US receiver who paid the foreign creditors; WorldStatesmen counts a protectorate to '
   '1941 (a limit that passes I2, S352).', '1905年协议（1907年条约）将海关交美国接管人以偿外债；WorldStatesmen计为保护国至1941年（为I2所容之限制，S352）。', SD)
ev('United States occupation of the Dominican Republic', '美国占领多米尼加共和国', 'evt.invasion', 1916, 1916, [(DR2, 'affected', EN_), (USA, 'party', '')],
   'US Marines landed in May 1916 and Captain Knapp proclaimed the Military Government of Santo Domingo on 29 November 1916 (A0851).', '美国海军陆战队于1916年5月登陆，'
   '纳普上校于1916年11月29日宣布成立圣多明各军政府（A0851）。', SD, wikidata='Q1756207')
ev('End of the United States occupation of the Dominican Republic', '美国结束占领多米尼加共和国', 'evt.restoration', 1924, 1924, [(DR3, 'party', ST_), (USA, 'party', '')],
   'Horacio Vásquez took office on 12 July 1924 and the last US troops left in September.', '奥拉西奥·巴斯克斯于1924年7月12日就职，最后一批美军于9月撤离。', SD,
   start_month=7, start_day=12)
ev('1930 Dominican coup d\'état', '1930年多米尼加政变', 'evt.coup', 1930, 1930, [(DR3, 'party', PH_)],
   'Estrella Ureña\'s revolt with the army chief Trujillo forced Vásquez out (February–March 1930); Trujillo was elected president in May.', '埃斯特雷利亚·乌雷尼亚'
   '与军队首脑特鲁希略起事，迫使巴斯克斯下台（1930年2—3月）；特鲁希略于5月当选总统。', SD, wikidata='Q134429198')
ev('Assassination of Rafael Trujillo', '拉斐尔·特鲁希略遇刺', 'evt.assassination', 1961, 1961, [(DR3, 'party', PH_)],
   'Trujillo was ambushed and killed on the road to San Cristóbal on 30 May 1961.', '特鲁希略于1961年5月30日在前往圣克里斯托瓦尔途中遇伏身亡。', SD, start_month=5, start_day=30)
ev('1963 Dominican coup d\'état', '1963年多米尼加政变', 'evt.coup', 1963, 1963, [(DR3, 'party', PH_)],
   'The army deposed President Bosch on 25 September 1963 and installed a civilian Triumvirate.', '军队于1963年9月25日推翻博什总统，扶立文人三人执政。', SD,
   wikidata='Q110970039')
ev('Dominican Civil War', '多米尼加内战', 'evt.civil_war', 1965, 1965, [(DR3, 'party', PH_), (USA, 'party', '')],
   'The constitutionalist rising of 24 April 1965 for Bosch\'s return, the US landing (28 April) and the Inter-American Peace Force, ended by the Act of '
   'Reconciliation (31 August 1965).', '1965年4月24日要求博什复位之护宪派起事，美军登陆（4月28日）与美洲和平部队，以《和解法案》（1965年8月31日）告终。', SD, wikidata='Q955457')
ev('1966 Dominican Republic general election', '1966年多米尼加大选', 'evt.election', 1966, 1966, [(DR3, 'party', PH_)],
   'Balaguer defeated Bosch on 1 June 1966 and took office on 1 July.', '巴拉格尔于1966年6月1日击败博什，7月1日就职。', SD, wikidata='Q5290789')
ev('1978 Dominican Republic general election', '1978年多米尼加大选', 'evt.election', 1978, 1978, [(DR3, 'party', PH_)],
   'Guzmán of the PRD defeated Balaguer; under US pressure the count halted by the army was resumed, the first peaceful transfer of power.', '革命党之古斯曼击败巴拉格尔；'
   '在美国压力下被军队中止之计票得以恢复，为首次和平移交权力。', SD, wikidata='Q5290792')
ev('Constitution of the Dominican Republic (2010)', '多米尼加共和国宪法（2010年）', 'evt.constitution', 2010, 2010, [(DR3, 'party', PH_)],
   'The constitution proclaimed on 26 January 2010 created the Constitutional Court and redefined the state as social and democratic.', '2010年1月26日颁布之宪法'
   '设宪法法院，并将国家重新界定为社会与民主国家。', SD, start_month=1, start_day=26)
# Cuba
ev('End of the Military Government of Cuba', '美国结束对古巴之军政府', 'evt.independence', 1902, 1902, [(CU1, 'party', ST_), (USA, 'party', '')],
   'Governor Leonard Wood handed over to President Estrada Palma on 20 May 1902 (A0854).', '总督伦纳德·伍德于1902年5月20日向埃斯特拉达·帕尔马总统移交（A0854）。', SC,
   start_month=5, start_day=20)
ev('Second Occupation of Cuba', '第二次占领古巴', 'evt.invasion', 1906, 1909, [(CU1, 'affected', ''), (USA, 'party', '')],
   'After the August revolution and Estrada Palma\'s resignation, Taft and Magoon governed Cuba under the Platt Amendment (29 September 1906 – 28 January '
   '1909; A0855).', '八月革命与埃斯特拉达·帕尔马辞职后，塔夫脱与马贡依普拉特修正案治理古巴（1906年9月29日—1909年1月28日；A0855）。', SC, wikidata='Q3374989')
ev('Revolution of 1933 (Cuba)', '1933年革命（古巴）', 'evt.revolution', 1933, 1933, [(CU1, 'party', PH_)],
   'The general strike drove Machado out (12 August 1933) and the Sergeants\' Revolt of 4 September brought Grau and Batista to power.', '总罢工迫使马查多出走'
   '（1933年8月12日），9月4日中士起义使格劳与巴蒂斯塔掌权。', SC, wikidata='Q5492732')
ev('Constitution of Cuba (1940)', '古巴宪法（1940年）', 'evt.constitution', 1940, 1940, [(CU1, 'party', PH_)],
   'The constitution of 1940, with its social rights, a prime minister and a cabinet responsible to Congress, in force from 10 October 1940.', '1940年宪法，载有社会'
   '权利，设总理与对国会负责之内阁，1940年10月10日施行。', SC, wikidata='Q1790874')
ev('1952 Cuban coup d\'état', '1952年古巴政变', 'evt.coup', 1952, 1952, [(CU1, 'party', PH_)],
   'Batista seized power with the army on 10 March 1952, three months before the election.', '巴蒂斯塔于1952年3月10日借军队夺权，距选举三个月。', SC,
   start_month=3, start_day=10, wikidata='Q8964623')
ev('Attack on the Moncada Barracks', '攻打蒙卡达兵营', 'evt.battle', 1953, 1953, [(CU1, 'party', '')],
   'Fidel Castro\'s attack on the barracks at Santiago de Cuba on 26 July 1953 failed and gave his movement its name.', '菲德尔·卡斯特罗于1953年7月26日攻打古巴圣地亚哥兵营'
   '失败，其运动由此得名。', SC, start_month=7, start_day=26, wikidata='Q11211553')
ev('Cuban Revolution', '古巴革命', 'evt.revolution', 1953, 1959, [(CU1, 'affected', EN_), (CU2, 'party', ST_)],
   'From the Moncada attack to the guerrilla war of the Sierra Maestra and Batista\'s flight on 1 January 1959.', '自攻打蒙卡达至马埃斯特拉山游击战与巴蒂斯塔于1959年1月1日出逃。',
   SC, wikidata='Q11264')
ev('Bay of Pigs Invasion', '猪湾入侵', 'evt.invasion', 1961, 1961, [(CU2, 'party', PH_), (USA, 'party', '')],
   'On 16 April 1961 Castro proclaimed the socialist character of the revolution; the CIA-trained exile brigade that landed the next day was defeated '
   'within three days.', '1961年4月16日卡斯特罗宣布革命之社会主义性质；次日登陆之中央情报局训练之流亡旅于三日内被击败。', SC, start_month=4, start_day=17, wikidata='Q191721')
ev('Constitution of Cuba (1976)', '古巴宪法（1976年）', 'evt.constitution', 1976, 1976, [(CU2, 'party', PH_)],
   'The socialist constitution approved by referendum (February 1976) created the National Assembly of People\'s Power and the Council of State.',
   '经公投通过之社会主义宪法（1976年2月）设立全国人民政权代表大会与国务委员会。', SC)
ev('Special Period', '特殊时期', 'evt.economic_crisis', 1991, 2000, [(CU2, 'affected', PH_)],
   'The end of Soviet aid and trade (1991) cut output by about a third and brought hunger, blackouts and the rafter crisis of 1994.', '苏联援助与贸易终止（1991年）'
   '使产出减少约三分之一，带来饥饿、停电与1994年筏民危机。', SC, wikidata='Q2301116')
ev('Constitution of Cuba (2019)', '古巴宪法（2019年）', 'evt.constitution', 2019, 2019, [(CU2, 'party', '')],
   'The constitution approved by referendum on 24 February 2019 restored the offices of president and prime minister and kept the Communist Party\'s '
   'leading role.', '2019年2月24日经公投通过之宪法恢复总统与总理职位，保留共产党之领导地位。', SC)
ev('2021 Cuban protests', '2021年古巴抗议', 'evt.revolt', 2021, 2021, [(CU2, 'affected', '')],
   'Protests across the island on 11 July 2021 against shortages and blackouts; hundreds were imprisoned.', '2021年7月11日全岛抗议短缺与停电；数百人被囚。', SC,
   start_month=7, start_day=11, wikidata='Q107487626')
ev('2026 United States fuel blockade on Cuba', '2026年美国对古巴燃料封锁', 'evt.economic_crisis', 2026, '', [(CU2, 'affected', ''), (USA, 'party', '')],
   'After the US intervention in Venezuela cut its oil supply, the United States blocked fuel shipments to Cuba from early 2026; the island ran out of '
   'oil and diesel in May 2026 (enwiki).', '美国干预委内瑞拉切断其石油供应后，美国自2026年初封锁运往古巴之燃料；该岛于2026年5月耗尽石油与柴油（英文维基）。', SC, wikidata='Q138127874')
# Jamaica and the Bahamas
ev('Independence of Jamaica', '牙买加独立', 'evt.independence', 1962, 1962, [(JAM, 'party', ST_), (GBR, 'party', '')],
   'Jamaica became independent on 6 August 1962 under the Jamaica Independence Act 1962.', '牙买加依《1962年牙买加独立法》于1962年8月6日独立。', SJ, start_month=8,
   start_day=6, wikidata='Q17080530')
ev('1972 Jamaican general election', '1972年牙买加大选', 'evt.election', 1972, 1972, [(JAM, 'party', PH_)],
   'The PNP under Michael Manley won 37 of 53 seats on 29 February 1972.', '1972年2月29日迈克尔·曼利领导之人民民族党赢得53席中之37席。', SJ, wikidata='Q3587181')
ev('1980 Jamaican general election', '1980年牙买加大选', 'evt.election', 1980, 1980, [(JAM, 'party', '')],
   'Seaga\'s JLP defeated Manley on 30 October 1980 after a campaign in which some 800 people were killed.', '1980年10月30日西加之工党击败曼利，竞选期间约八百人遇害。', SJ)
ev('1989 Jamaican general election', '1989年牙买加大选', 'evt.election', 1989, 1989, [(JAM, 'party', PH_)],
   'Manley\'s PNP returned to power on 9 February 1989.', '1989年2月9日曼利之人民民族党重新执政。', SJ, wikidata='Q3587184')
ev('2007 Jamaican general election', '2007年牙买加大选', 'evt.election', 2007, 2007, [(JAM, 'party', PH_)],
   'Golding\'s JLP ended eighteen years of PNP government on 3 September 2007.', '2007年9月3日戈尔丁之工党结束人民民族党十八年之执政。', SJ, wikidata='Q3587189')
ev('Hurricane Melissa', '梅丽莎飓风', 'evt.natural_disaster', 2025, 2025, [(JAM, 'affected', ''), (CU2, 'affected', '')],
   'The category 5 hurricane struck western Jamaica on 28 October 2025 and eastern Cuba the next day.', '五级飓风于2025年10月28日袭击牙买加西部，次日袭击古巴东部。', SJ,
   wikidata='Q136548986')
ev('Independence of the Bahamas', '巴哈马独立', 'evt.independence', 1973, 1973, [(BAH, 'party', ST_), (GBR, 'party', '')],
   'The Bahamas became independent on 10 July 1973 under Prime Minister Pindling.', '巴哈马于1973年7月10日在平德林总理治下独立。', SRC[BAH], start_month=7, start_day=10)
ev('1992 Bahamian general election', '1992年巴哈马大选', 'evt.election', 1992, 1992, [(BAH, 'party', PH_)],
   'Ingraham\'s FNM ended Pindling\'s 25 years in power on 19 August 1992.', '1992年8月19日英格拉姆之自由民族运动结束平德林二十五年之执政。', SRC[BAH], wikidata='Q4842395')
ev('2002 Bahamian general election', '2002年巴哈马大选', 'evt.election', 2002, 2002, [(BAH, 'party', PH_)],
   'Christie\'s PLP won on 2 May 2002, opening a quarter-century in which no government won a second consecutive term until 2026.', '2002年5月2日克里斯蒂之进步自由党'
   '获胜，此后四分之一世纪无政府连任，直至2026年。', SRC[BAH], wikidata='Q4842397')
ev('Hurricane Dorian', '多里安飓风', 'evt.natural_disaster', 2019, 2019, [(BAH, 'affected', '')],
   'The category 5 hurricane stalled over Abaco and Grand Bahama on 1–3 September 2019, the worst disaster in the country\'s history.', '五级飓风于2019年9月1—3日'
   '滞留阿巴科与大巴哈马岛，为该国史上最严重之灾害。', SRC[BAH], wikidata='Q66764432')
ev('2026 Bahamian general election', '2026年巴哈马大选', 'evt.election', 2026, 2026, [(BAH, 'party', '')],
   'Davis\'s PLP won 33 of 41 seats in the snap election of 12 May 2026, the first consecutive victory since 1997.', '2026年5月12日提前大选中戴维斯之进步自由党赢得41席中之33席，'
   '为1997年以来首次连任。', SRC[BAH], start_month=5, start_day=12)
# the Maroons
ev('Sutton\'s Rebellion', '萨顿起事', 'evt.revolt', 1690, 1690, [(LEE, 'party', ST_), (ENG, 'affected', '')],
   'Some 400–500 enslaved Akan rose at Sutton\'s estate in Clarendon on 31 July 1690 and fled to the interior, forming the Leeward Maroons.', '约四五百名阿坎奴隶于1690年'
   '7月31日在克拉伦登萨顿庄园起事并逃入内陆，形成背风逃奴。', MSRC, start_month=7, start_day=31)
ev('First Maroon War', '第一次逃奴战争', 'evt.war', 1728, 1740, [(LEE, 'party', ''), (WIN, 'party', ''), (GBR, 'party', '')],
   'The colony\'s campaigns against the Windward and Leeward Maroons, with the taking of Nanny Town (1732, 1734), ended by the treaties of 1739 and 1740.',
   '殖民地对向风与背风逃奴之征讨，含攻占南妮镇（1732年、1734年），以1739年与1740年条约告终。', MSRC, start_precision=CA, wikidata='Q5453254')
ev('Treaty of 1739 with the Leeward Maroons', '1739年背风逃奴条约', 'evt.treaty', 1739, 1739, [(LEE, 'party', ''), (GBR, 'party', '')],
   'Guthrie signed Governor Trelawny\'s treaty with Cudjoe on 1 March 1739: land and freedom against the return of runaways and service for the colony.',
   '格思里于1739年3月1日与卡乔签署特里劳尼总督之条约：以交还逃奴与为殖民地效力换取土地与自由。', MSRC, start_month=3, start_day=1)
ev('Treaty of 1740 with the Windward Maroons', '1740年向风逃奴条约', 'evt.treaty', 1740, 1740, [(WIN, 'party', ''), (LEE, 'party', EN_), (GBR, 'party', '')],
   'Quao signed with Bennett on 20 April 1740 (WorldStatesmen: 23 June 1739); Trelawny pressed the Windward Maroons with Cudjoe\'s forces, the colony\'s '
   'first use of the Leeward treaty (D1 a).', '夸奥于1740年4月20日与贝内特签约（WorldStatesmen作1739年6月23日）；特里劳尼以卡乔之部队压迫向风逃奴，为殖民地首次运用背风条约（D1 a）。',
   MSRC, start_month=4, start_day=20)
ev('Superintendents\' takeover of Crawford\'s Town', '监管人接管克劳福德镇', 'evt.succession', 1746, 1746, [(WIN, 'party', EN_), (GBR, 'party', '')],
   'About 1746 the white superintendents appointed by the governor took control of Crawford\'s Town and replaced Quao with Edward Crawford.', '约1746年总督任命之白人'
   '监管人控制克劳福德镇，以爱德华·克劳福德取代夸奥。', MSRC, start_precision=CA, end_precision=CA, certainty=PB)

# ------------------------------------------------------------------ 9. relations
d.add_relation(JAM, GBR, 'split_from', start=1962, certainty=CT, source=SJ, note_en='Independence of Jamaica (6 August 1962)', note_zh='牙买加独立（1962年8月6日）')
d.add_relation(BAH, GBR, 'split_from', start=1973, certainty=CT, source=SRC[BAH], note_en='Independence of the Bahamas (10 July 1973)', note_zh='巴哈马独立（1973年7月10日）')

# ------------------------------------------------------------------ 10. records (exclusions.csv): D3 a, D4 a
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S354)', reason_zh=rzh + '（S354）'))
X('Republic of Cuba in Arms (1868 – 1878, 1895 – 1899)', '古巴武装共和国（1868—1878年、1895—1899年）', 1868, 1899, XA, XA, 'i3', CU1, X2(W, CUW, CUS, BIX),
  'Tested under I3 and the v1.57 note (S352 C022; S354 D4 a). Céspedes proclaimed independence at La Demajagua (10 October 1868); the Assembly of '
  'Guáimaro (10 April 1869) gave the republic a constitution, a president and a House of Representatives, and the Jimaguayú (1895) and La Yaya (1897) '
  'constitutions revived it, with presidents from Céspedes to Masó and the executive council of 1898–1899. It won recognition of belligerency from '
  'several Latin American states (1869) and its army held much of the countryside (by January 1896 "rebel forces controlled most of the island", '
  'Britannica), but Spain kept the towns, the railways and the fortified lines, and the republic "lacked control over stable territory" and '
  '"functioned as a civil authority accompanying the Liberation Army across the countryside" (enwiki): guerrilla zones that changed hands with the '
  'campaigns, not a frontier. The Pact of Zanjón (1878) ended the first war; the US military government took over in 1899 and the assembly dissolved '
  'itself (4 April 1899). Cliopatria\'s "Cuban Nationalists" layer (1895–1899) corresponds. Under D4 b the republic would be added for 1895–1898',
  '依I3与v1.57附注检验（S352 C022；S354 D4 a）。塞斯佩德斯于拉德马哈瓜宣布独立（1868年10月10日）；瓜伊马罗会议（1869年4月10日）予共和国宪法、总统与众议院，希马瓜尤（1895年）与拉亚亚'
  '（1897年）宪法使之复兴，总统自塞斯佩德斯至马索，并有1898—1899年之执行委员会。其获数个拉美国家承认为交战团体（1869年），其军队据有乡村大部（至1896年1月“起义军控制岛之大部”，大英百科），'
  '然西班牙保有城镇、铁路与防线，共和国“缺乏对稳定领土之控制”，“作为民政当局随解放军转战乡间”（英文维基）：为随战事易手之游击区，而非有边界之领土。《桑洪协定》（1878年）结束第一次战争；'
  '美国军政府于1899年接管，议会于1899年4月4日自行解散。Cliopatria“Cuban Nationalists”图层（1895—1899年）与之对应。依D4 b，共和国将作为1895—1898年之政体新增')
X('Spanish maroons of Jamaica under Juan de Bolas and Juan de Serras (1655 – 1663)', '胡安·德博拉斯与胡安·德塞拉斯治下之牙买加西班牙逃奴（1655—1663年）', 1655, 1663,
  XA, XA, 'non_polity', '', MSRC,
  'Tested under the maroon reading (S345 R3 a; S352 C011; S354 D3 a). When the English took Jamaica (1655) the slaves freed by the Spanish formed '
  'palenques under Juan de Bolas at Lluidas Vale and Juan de Serras in the west, which "were active on behalf of the Spanish" in the first years; de '
  'Bolas went over to the English (1660) and received land on settlers\' terms by the treaty of 1663, and de Serras\'s Karmahaly band withdrew into '
  'the Blue Mountains, where it merged into the later Windward groups. Bands under captains acting for Spain or allied to England, without a '
  'government of their own over a territory: not polities (the Windward and Leeward Maroons are tested separately, P02428–P02429)',
  '依逃奴解读检验（S345 R3 a；S352 C011；S354 D3 a）。英国人取得牙买加时（1655年），西班牙人释放之奴隶于卢伊达斯谷在胡安·德博拉斯、于西部在胡安·德塞拉斯治下结寨，最初数年“为西班牙人'
  '行事”；德博拉斯转投英国（1660年），依1663年条约以移民之条件获得土地，德塞拉斯之卡马哈利队伍退入蓝山，并入其后之向风诸群体。由为西班牙行事或与英国结盟之首领统率之队伍，无据有领土之自身'
  '政府：非政体（向风与背风逃奴另行检验，P02428—P02429）')

# ------------------------------------------------------------------ 11. administrations (W10; S352 C005, C017; D15 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Spanish Santo Domingo (1697–1795)', name_zh='西属圣多明各（1697—1795年）', type='colony', start=1697, end=1795, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='DOM', wikidata='Q2919465', source=X2(W, DRW, DRS),
    note_en='W10 (S354; S352 C005; D15 a): the eastern part of Hispaniola after the Treaty of Ryswick (20 September 1697), the Captaincy General of Santo '
    'Domingo with the Royal Audiencia; continues Spanish Hispaniola (A0842); the border with Saint-Domingue fixed by the Treaty of Aranjuez (1777); ceded '
    'to France by the Peace of Basel (22 July 1795).',
    note_zh='W10（S354；S352 C005；D15 a）：里斯维克条约（1697年9月20日）后伊斯帕尼奥拉东部，设王家检审法院之圣多明各都督府；承接西属伊斯帕尼奥拉（A0842）；与圣多明克之边界由阿兰胡埃斯'
    '条约（1777年）划定；依巴塞尔和约（1795年7月22日）割让法国。')
ADM(name_en='French Santo Domingo (1795–1809)', name_zh='法属圣多明各（1795—1809年）', type='colony', start=1795, end=1809, admin_polity_ids=X2(FRR, FEM),
    native_polity_id='', present_day_codes='DOM', wikidata='Q5502314', source=X2(W, DRW, DRS),
    note_en='W10 (S354; S352 C005): ceded by the Peace of Basel (22 July 1795), with the Spanish administration to 26 January 1801; Toussaint Louverture\'s '
    'occupation in the name of the French Republic (26 January 1801 – 20 May 1802; recorded i1, X1561); Ferrand\'s French rule (the Era de Francia) until '
    'the Criollo revolt and the British blockade forced the French out (9 July 1809).',
    note_zh='W10（S354；S352 C005）：依巴塞尔和约（1795年7月22日）割让，西班牙行政延至1801年1月26日；杜桑·卢维杜尔以法兰西共和国名义占领（1801年1月26日—1802年5月20日；录为i1，'
    'X1561）；费朗之法国统治（“法国时代”），至克里奥尔人起事与英国封锁迫使法军撤离（1809年7月9日）。')
ADM(name_en='Spanish Santo Domingo (1809–1821)', name_zh='西属圣多明各（1809—1821年）', type='colony', start=1809, end=1821, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='DOM', wikidata='Q31389', source=X2(W, DRW, DRS),
    note_en='W10 (S354; S352 C005): the España Boba, the restored captaincy-general from 9 July 1809, a province under the constitution of Cádiz '
    '(1812–1814, 1820), until Núñez de Cáceres proclaimed the Independent State of the Spanish Part of Haiti (1 December 1821; recorded X0004), taken by '
    'Haiti on 9 February 1822 (P00927).',
    note_zh='W10（S354；S352 C005）：“愚蠢西班牙”时期，1809年7月9日恢复之都督府，依加的斯宪法为省（1812—1814年、1820年），至努涅斯·德卡塞雷斯宣布“海地西班牙部分独立国”（1821年12月1日；'
    '录为X0004），1822年2月9日为海地所取（P00927）。')
ADM(name_en='Spanish annexation of the Dominican Republic (1861–1865)', name_zh='西班牙兼并多米尼加共和国（1861—1865年）', type='colony', start=1861, end=1865,
    admin_polity_ids=CAS, native_polity_id='', present_day_codes='DOM', wikidata='Q16933273', source=X2(W, DRW, DRS),
    note_en='W10 (S354; S352 C005): the captaincy-general proclaimed by Santana (18 March 1861) after the First Republic (P00998), its captains-general '
    'Santana, Rivero, Vargas and Gándara; from 14 September 1863 the Restoration government held the Cibao (P01026); Spain revoked the annexation (3 March '
    '– 1 May 1865) and left Santo Domingo on 11 July 1865.',
    note_zh='W10（S354；S352 C005）：第一共和国（P00998）之后桑塔纳宣布之都督府（1861年3月18日），都督桑塔纳、里韦罗、巴尔加斯与甘达拉；1863年9月14日起复国政府据锡瓦奥（P01026）；西班牙'
    '废止兼并（1865年3月3日—5月1日）并于1865年7月11日撤离圣多明各。')
ADM(name_en='Military Government of Santo Domingo (1916–1924)', name_zh='圣多明各军政府（1916—1924年）', type='military_occupation', start=1916, end=1924,
    admin_polity_ids=USA, native_polity_id='', present_day_codes='DOM', wikidata='Q1756207', source=X2(W, DRW, DRS),
    note_en='W10 (S354; S352 C017; D15 a): between the Second and Third Republics (P01026, P01210): US Marines from May 1916, the military governors Knapp, '
    'Snowden and Robison from 29 November 1916, the guerrilla of the eastern gavilleros, Vicini Burgos\'s provisional government under the Hughes–Peynado '
    'plan (21 October 1922; the nominal start of P01210), until Vásquez took office (12 July 1924) and the troops left (18 September 1924).',
    note_zh='W10（S354；S352 C017；D15 a）：第二与第三共和国（P01026、P01210）之间：1916年5月起美国海军陆战队，1916年11月29日起军事总督纳普、斯诺登与罗比森，东部“加维列罗”游击，依休斯—'
    '佩纳多方案之维奇尼·布尔戈斯临时政府（1922年10月21日；P01210之名义起始），至巴斯克斯就职（1924年7月12日）与撤军（1924年9月18日）。')
ADM(name_en='Spanish Cuba (1511–1898)', name_zh='西属古巴（1511—1898年）', type='colony', start=1511, end=1898, admin_polity_ids=X2(CAS, SR1, SPK), native_polity_id='',
    present_day_codes='CUB', wikidata='Q2039931', source=X2(W, CUW, CUS),
    note_en='W10 (S354; S352 C005): Velázquez\'s conquest (1511) and the governorship under Santo Domingo, the Captaincy General of Cuba (1607; separate from '
    '1777), the British occupation of Havana (13 August 1762 – 8 July 1763, not entered), the sugar and slave economy, the Ten Years\' War and the War of '
    'Independence (the Republic in Arms recorded i3, X1564), the autonomy of 1 January 1898, until Spain handed the island to the United States (1 January '
    '1899; the Treaty of Paris, 10 December 1898).',
    note_zh='W10（S354；S352 C005）：贝拉斯克斯之征服（1511年）与隶属圣多明各之总督辖区，古巴都督府（1607年；1777年独立设置），英国占领哈瓦那（1762年8月13日—1763年7月8日，不录），蔗糖与奴隶'
    '经济，十年战争与独立战争（武装共和国录为i3，X1564），1898年1月1日自治，至西班牙将该岛移交美国（1899年1月1日；巴黎条约，1898年12月10日）。')
ADM(name_en='Spanish Puerto Rico (1508–1898)', name_zh='西属波多黎各（1508—1898年）', type='colony', start=1508, end=1898, admin_polity_ids=X2(CAS, SR1, SPK),
    native_polity_id='', present_day_codes='PRI', wikidata='Q541745', source=X2(W, CUW),
    note_en='W10 (S354; S352 C005): Ponce de León\'s settlement (1508) and the conquest of the Taíno caciques (Boriquén recorded X1558), the Captaincy General '
    'of Puerto Rico (1582), the Grito de Lares (1868; recorded i3, X1556), the autonomous government of 1897–1898, until the US landing (25 July 1898) and '
    'the cession by the Treaty of Paris.',
    note_zh='W10（S354；S352 C005）：庞塞·德莱昂之定居（1508年）与征服泰诺酋长（博里肯录为X1558），波多黎各都督府（1582年），拉雷斯呐喊（1868年；录为i3，X1556），1897—1898年自治政府，至美军登陆'
    '（1898年7月25日）与依巴黎条约割让。')
ADM(name_en='Military Government of Cuba (1899–1902)', name_zh='古巴军政府（1899—1902年）', type='military_occupation', start=1899, end=1902, admin_polity_ids=USA,
    native_polity_id='', present_day_codes='CUB', wikidata='Q7891201', source=X2(W, CUW, CUS),
    note_en='W10 (S354; S352 C005): the US military governors Brooke and Wood from 1 January 1899, the constituent assembly and the constitution of 1901 '
    'with the Platt Amendment, until the handover to Estrada Palma (20 May 1902; P01051).',
    note_zh='W10（S354；S352 C005）：1899年1月1日起美国军事总督布鲁克与伍德，制宪会议与附普拉特修正案之1901年宪法，至向埃斯特拉达·帕尔马移交（1902年5月20日；P01051）。')
ADM(name_en='Provisional Government of Cuba (1906–1909)', name_zh='古巴临时政府（1906—1909年）', type='military_occupation', start=1906, end=1909, admin_polity_ids=USA,
    native_polity_id=CU1, present_day_codes='CUB', wikidata='Q3374989', source=X2(W, CUW, CUS),
    note_en='W10 (S354; S352 C017; D15 a): the gap of the Republic of Cuba (P01051): the provisional governors Taft (29 September 1906) and Magoon under the '
    'Platt Amendment, until Gómez took office (28 January 1909); the troops left on 31 March 1909.',
    note_zh='W10（S354；S352 C017；D15 a）：古巴共和国（P01051）之中断期：依普拉特修正案之临时总督塔夫脱（1906年9月29日）与马贡，至戈麦斯就职（1909年1月28日）；军队于1909年3月31日撤离。')
ADM(name_en='Puerto Rico under the United States (1898–)', name_zh='美国治下之波多黎各（1898年—）', type='colony', start=1898, end='', admin_polity_ids=USA,
    native_polity_id='', present_day_codes='PRI', wikidata='Q1183', source=X2(W, CUW), end_precision='',
    note_en='W10 (S354; S352 C005): the US military government (1898–1900), the Foraker Act (1900), citizenship by the Jones Act (1917), the Commonwealth '
    '(Estado Libre Asociado, 25 July 1952; recorded with the territories, X1552), an unincorporated territory of the United States to the present.',
    note_zh='W10（S354；S352 C005）：美国军政府（1898—1900年），福勒克法（1900年），琼斯法授予公民身份（1917年），自由联邦（1952年7月25日；与诸领土一并记录，X1552），至今为美国之非建制领土。')
ADM(name_en='Spanish Jamaica (1509–1655)', name_zh='西属牙买加（1509—1655年）', type='colony', start=1509, end=1655, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='JAM', wikidata='Q5148521', source=X2(W, JBW, JBS), start_precision=CA,
    note_en='W10 (S354; S352 C005): the Colony of Santiago, settled by Esquivel (1509–1510) under the Columbus family, with Sevilla la Nueva and Santiago '
    'de la Vega (Spanish Town, 1534) as capitals; the Taíno provinces recorded with the island peoples (X1550); taken by the English Western Design (10 '
    'May 1655).',
    note_zh='W10（S354；S352 C005）：圣地亚哥殖民地，埃斯基韦尔于哥伦布家族名下所建（1509—1510年），以新塞维利亚与拉维加之圣地亚哥（西班牙镇，1534年）为首府；泰诺诸区与岛屿诸民族一并记录'
    '（X1550）；为英国“西方计划”所取（1655年5月10日）。')
ADM(name_en='English and British Jamaica (1655–1962)', name_zh='英属牙买加（1655—1962年）', type='colony', start=1655, end=1962, admin_polity_ids=X2(CWE, ENG, GBR),
    native_polity_id='', present_day_codes='JAM', wikidata='Q2526023', source=X2(W, JBW, JBS),
    note_en='W10 (S354; S352 C005): the English conquest (May 1655) and the Treaty of Madrid (18 July 1670), Port Royal and the buccaneers, the sugar and '
    'slave economy, the Maroon polities in the interior to 1740 and 1746 (P02428, P02429), Tacky\'s War (1760), emancipation (1834–1838), the Morant Bay '
    'rebellion (1865) and the crown colony (17 January 1866), self-government (1944, 1953) and the West Indies Federation (1958–1962), until independence '
    '(6 August 1962; P01190).',
    note_zh='W10（S354；S352 C005）：英国征服（1655年5月）与马德里条约（1670年7月18日），皇家港与海盗，蔗糖与奴隶经济，内陆之逃奴政体至1740年与1746年（P02428、P02429），塔基之战（1760年），'
    '解放奴隶（1834—1838年），莫兰特湾起义（1865年）与直辖殖民地（1866年1月17日），自治（1944年、1953年）与西印度联邦（1958—1962年），至独立（1962年8月6日；P01190）。')
ADM(name_en='British Bahamas (1648–1973)', name_zh='英属巴哈马（1648—1973年）', type='colony', start=1648, end=1973, admin_polity_ids=X2(CWE, ENG, GBR),
    native_polity_id='', present_day_codes='BHS', wikidata='Q131612041', source=X2(W, JBW, JBS), start_precision=CA,
    note_en='W10 (S354; S352 C005): the Eleutheran Adventurers (1647–1648), the proprietary colony of the Carolina lords (1670), the pirates\' years '
    '(1706–1718; the "Republic of Pirates" recorded with the buccaneer communities, X1554), the crown colony (26 July 1718), the Spanish occupation (8 May '
    '1782 – 19 April 1783, not entered), the Loyalist settlement, self-government (1964), until independence (10 July 1973; P01242). The Lucayans are '
    'recorded with the island peoples (X1550).',
    note_zh='W10（S354；S352 C005）：伊柳塞拉冒险家（1647—1648年），卡罗来纳领主之业主殖民地（1670年），海盗时期（1706—1718年；“海盗共和国”与海盗群体一并记录，X1554），直辖殖民地（1718年'
    '7月26日），西班牙占领（1782年5月8日—1783年4月19日，不录），效忠派移民，自治（1964年），至独立（1973年7月10日；P01242）。卢卡亚人与岛屿诸民族一并记录（X1550）。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S352)
for pid_, name, rel_, q, nen, nzh in [
        (DR1, 'Dominican Republic', 'part', 'Q786', 'The layer\'s polygons 1846–1860 (52.7 thousand km²) are this polity (date_check: start +2, end −1)',
         '图层1846—1860年多边形（5.27万平方公里）为本政体（date_check：起始+2，终止−1）'),
        (DR2, 'Dominican Republic', 'part', 'Q786', 'The layer\'s polygons 1865–1915 are this polity (date_check: start +2, end −1)', '图层1865—1915年多边形为本政体'
         '（date_check：起始+2，终止−1）'),
        (DR3, 'Dominican Republic', 'part', 'Q786', 'The layer\'s polygons 1924–2024 are this polity', '图层1924—2024年多边形为本政体'),
        (CU1, 'Republic of Cuba', 'same', 'Q241', 'Layer 1905–1907, 1911–1959 (120.8–123.7 thousand km²; date_check: start +3, the resumption +2)',
         '图层1905—1907年、1911—1959年（12.08万—12.37万平方公里；date_check：起始+3，恢复+2）'),
        (CU2, 'Communist Cuba', 'same', 'Q241', 'Layer 1960–2024 (124.1 thousand km²; date_check: start +1)', '图层1960—2024年（12.41万平方公里；date_check：起始+1）'),
        (JAM, 'Jamaica', 'same', 'Q766', 'Layer 1963–2024 (13.1 thousand km²; date_check: start +1)', '图层1963—2024年（1.31万平方公里；date_check：起始+1）'),
        (BAH, 'Commonwealth of The Bahamas', 'same', 'Q778', 'Layer 1973–2024 (19.1 thousand km², with inshore waters)', '图层1973—2024年（1.91万平方公里，含近岸水域）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files listed on enwiki "Flag of …" and the infoboxes
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (DR1, 1844, 1861, 'Flag of the Dominican First Republic.svg', 'Flag of the Dominican Republic', '多米尼加共和国国旗', PB, 'The white cross over blue and red '
         'quarters of the republic (WorldStatesmen from 6 November 1844; the first flag of February 1844, "Flag of the Dominican Republic (1844).svg", '
         'flew for nine months and is not entered)', '共和国之白十字分隔蓝红四区旗（WorldStatesmen作1844年11月6日起；1844年2月之首面国旗“Flag of the Dominican Republic (1844).svg”仅用九个月，不录）'),
        (DR2, 1863, 1916, 'Flag of the Dominican First Republic.svg', 'Flag of the Dominican Republic', '多米尼加共和国国旗', PB, 'Re-adopted on 14 September 1863 '
         '(WorldStatesmen; enwiki "Second Dominican Republic" infobox)', '1863年9月14日重新采用（WorldStatesmen；英文维基“Second Dominican Republic”信息框）'),
        (DR3, 1924, '', 'Flag of the Dominican Republic.svg', 'Flag of the Dominican Republic', '多米尼加共和国国旗', CT, 'The flag with the arms of 1913 (enwiki '
         '"Flag of the Dominican Republic")', '附1913年国徽之国旗（英文维基“Flag of the Dominican Republic”）'),
        (CU1, 1902, 1906, 'Flag of Cuba (1902–1906).svg', 'Flag of Cuba', '古巴国旗', PB, 'The lone star with sky-blue stripes, before the decree of 24 April 1906 '
         'fixed the dark blue (enwiki "Flag of Cuba")', '天蓝条纹之孤星旗，1906年4月24日法令定为深蓝之前（英文维基“Flag of Cuba”）'),
        (CU1, 1909, 1959, 'Flag of Cuba.svg', 'Flag of Cuba', '古巴国旗', CT, 'The lone-star flag of 1849, official since 1902', '1849年之孤星旗，1902年起为官方国旗'),
        (CU2, 1959, '', 'Flag of Cuba.svg', 'Flag of Cuba', '古巴国旗', CT, 'The same flag after the revolution', '革命后沿用之同一旗帜'),
        (JAM, 1962, '', 'Flag of Jamaica.svg', 'Flag of Jamaica', '牙买加国旗', CT, 'The saltire flag raised on 6 August 1962', '1962年8月6日升起之交叉旗'),
        (BAH, 1973, '', 'Flag of the Bahamas.svg', 'Flag of the Bahamas', '巴哈马国旗', CT, 'The flag raised on 10 July 1973', '1973年7月10日升起之国旗')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
SMALL = g('C', 'Small army.', '小规模军队。')
ARMY = g('C', 'Army in power.', '军队掌权。')
WEST = g('C', 'Westminster cabinet government with regular elections.', '定期选举之威斯敏斯特内阁制。')
RT = {
  DR1: [CC(g('D', 'Tobacco and timber; paper money collapsed, 1857.', '烟草与木材；1857年纸币崩溃。'), g('B', 'Defeated four Haitian invasions, 1844–1856.', '击退海地四次入侵，1844—1856年。'),
           OR, OR, g('C', 'Caudillo alternation and civil war.', '军阀轮替与内战。'), OR)],
  DR2: [CC(g('D', 'War economy of the Cibao.', '锡瓦奥之战时经济。'), g('B', 'Drove out the Spanish army, 1865.', '1865年逐走西班牙军。'), OR, OR, g('C', 'Provisional juntas in war.', '战时临时委员会。'),
           g('D', 'War and yellow fever.', '战争与黄热病。')),
        CC(g('D', 'Ruined finances; Hartmont loan.', '财政破败；哈特蒙特贷款。'), g('C', 'Endless caudillo revolts.', '军阀起事不断。'), OR, OR, g('D', 'Twenty governments in fourteen years.', '十四年二十届政府。'), OR),
        CC(g('C', 'Sugar mills built by Cuban planters.', '古巴种植园主兴建糖厂。'), SMALL, OR, OR, g('C', 'Two-year terms kept by the Blue Party.', '蓝党遵守两年任期。'), OR),
        CC(g('C', 'Sugar and railways on foreign loans.', '借外债发展蔗糖与铁路。'), g('C', 'Standing army and secret police.', '常备军与秘密警察。'), OR,
           g('C', 'Railway and telegraph lines built.', '修建铁路与电报。'), g('C', 'Personal dictatorship.', '个人独裁。'), OR),
        CC(g('D', 'Default and customs receivership, 1905.', '违约与1905年海关接管。'), g('D', 'Civil wars; US landings.', '内战；美军登陆。'), OR, OR, g('D', 'Coups and civil wars.', '政变与内战。'), OR)],
  DR3: [CC(OR, SMALL, OR, OR, g('C', 'Elected president; term extended.', '民选总统；延长任期。'), OR),
        CC(g('B', 'Debt repaid; sugar and industry under state monopolies.', '还清外债；国家垄断下之蔗糖与工业。'), g('B', 'Largest army and air force in the Caribbean.', '加勒比最大之陆军与空军。'),
           OR, OR, g('B', 'Centralised state run through Trujillo.', '经由特鲁希略运行之集权国家。'), g('D', 'Terror and the Parsley massacre.', '恐怖统治与欧芹大屠杀。')),
        CC(OR, ARMY, OR, OR, g('C', 'Council of State organised free elections.', '国务委员会组织自由选举。'), OR),
        CC(OR, SMALL, OR, OR, g('C', 'First freely elected government, soon overthrown.', '首个自由选举之政府，旋被推翻。'), OR),
        CC(OR, ARMY, OR, OR, g('C', 'Army-backed civilian triumvirate.', '军方支持之文人三人执政。'), OR),
        CC(g('D', 'Civil war paralysed the capital.', '内战使首都瘫痪。'), g('D', 'Foreign intervention force.', '外国干预部队。'), OR, OR, g('D', 'Rival governments.', '对立政府。'),
           g('D', 'Street fighting in Santo Domingo.', '圣多明各巷战。')),
        CC(g('B', 'Rapid growth of the "Dominican miracle".', '“多米尼加奇迹”之高速增长。'), SMALL, OR, OR, g('C', 'Elected but repressive government.', '民选然镇压之政府。'), OR),
        CC(g('C', 'Debt crisis and the riots of 1984.', '债务危机与1984年骚乱。'), SMALL, g('B', 'Merengue spread across the Americas.', '梅伦格舞曲传遍美洲。'), OR,
           g('C', 'Elections, some disputed.', '选举，部分有争议。'), OR),
        CC(g('B', 'Among the fastest-growing economies of Latin America.', '拉美增长最快之经济体之一。'), SMALL, g('B', 'Bachata and baseball stars abroad.', '巴恰塔舞曲与海外棒球明星。'), OR,
           g('C', 'Regular alternation of parties.', '政党定期轮替。'), OR),
        CC(g('B', 'Tourism, free zones and steady growth.', '旅游业、自由区与持续增长。'), SMALL, g('B', 'Bachata and dembow worldwide.', '巴恰塔与登博风靡全球。'), OR,
           g('B', 'Constitutional Court; peaceful transfers, 2012, 2020.', '宪法法院；2012年、2020年和平移交。'), OR)],
  CU1: [CC(g('C', 'Sugar under the reciprocity treaty.', '互惠条约下之蔗糖。'), g('D', 'No army able to stop US intervention.', '无力阻止美国干预之军队。'), OR, OR,
           g('C', 'Elected government under the Platt Amendment.', '普拉特修正案下之民选政府。'), OR),
        CC(g('B', 'World\'s largest sugar exporter; Dance of the Millions.', '世界最大糖出口国；“百万之舞”。'), SMALL, OR, OR, g('C', 'Elected presidents; revolts of 1912 and 1917.', '民选总统；1912年与1917年起事。'),
           OR),
        CC(g('C', 'Central Highway; the Depression collapse.', '中央公路；大萧条崩溃。'), g('C', 'Army and police against the opposition.', '军警对付反对派。'),
           g('B', 'Son and Afro-Cuban music; the Minorista group.', '颂乐与非洲古巴音乐；少数派团体。'), OR, g('D', 'Dictatorship and terror, 1928–1933.', '1928—1933年独裁与恐怖。'), OR),
        CC(OR, ARMY, g('B', 'Rumba and son spread abroad.', '伦巴与颂乐传播海外。'), OR, g('C', 'Presidents made and unmade by Batista.', '巴蒂斯塔所立所废之总统。'), OR),
        CC(g('B', 'Among Latin America\'s highest incomes.', '拉美最高收入之列。'), SMALL, g('B', 'Mambo, cha-cha-chá; Lezama\'s Orígenes.', '曼波、恰恰；莱萨马之《起源》。'),
           g('B', 'Early television network, 1950.', '1950年早期电视网。'), g('C', 'Elections amid corruption and gang violence.', '腐败与帮派暴力中之选举。'),
           g('B', 'Social rights of the 1940 constitution.', '1940年宪法之社会权利。')),
        CC(g('B', 'Havana\'s tourism and sugar boom.', '哈瓦那之旅游与蔗糖繁荣。'), g('C', 'Army lost the guerrilla war.', '军队输掉游击战。'), g('B', 'Havana\'s music and nightlife.', '哈瓦那之音乐与夜生活。'),
           g('B', 'Colour television, 1958.', '1958年彩色电视。'), g('D', 'Military dictatorship and civil war.', '军事独裁与内战。'), OR)],
  CU2: [CC(g('D', 'Nationalisations and the flight of capital.', '国有化与资本外逃。'), g('B', 'Defeated the Bay of Pigs invasion.', '击败猪湾入侵。'),
           g('B', 'Film institute ICAIC; Casa de las Américas.', '古巴电影艺术与工业学院；美洲之家。'), OR, g('C', 'Revolutionary government by decree.', '以法令施政之革命政府。'),
           g('B', 'Agrarian and urban reforms.', '土地与城市改革。')),
        CC(g('D', 'Rationing; failed ten-million-ton harvest.', '配给制；千万吨糖收失败。'), g('B', 'Soviet-armed forces; Angola, 1975.', '苏式武装部队；1975年安哥拉。'),
           g('B', 'Nueva trova and Cuban cinema.', '新歌运动与古巴电影。'), OR, g('B', 'Party-state bureaucracy.', '党国官僚体系。'),
           g('B', 'Literacy campaign, 1961; free health care.', '1961年扫盲运动；免费医疗。')),
        CC(g('C', 'Soviet subsidies; Comecon trade.', '苏联补贴；经互会贸易。'), g('B', 'Expeditions to Angola and Ethiopia.', '远征安哥拉与埃塞俄比亚。'), g('B', 'Cinema, ballet and nueva trova.', '电影、芭蕾与新歌运动。'),
           g('B', 'Meningitis B vaccine, 1980s.', '1980年代乙型脑膜炎疫苗。'), g('B', 'Institutionalised party-state.', '制度化之党国。'), g('B', 'Life expectancy above 73.', '预期寿命逾73岁。')),
        CC(g('D', 'Output fell by about a third.', '产出下降约三分之一。'), g('C', 'Forces cut back after Soviet aid ended.', '苏援终止后裁减军力。'), g('B', 'Buena Vista Social Club; Cuban music abroad.', '乐士浮生录；古巴音乐走向海外。'),
           g('B', 'Biotechnology centres.', '生物技术中心。'), g('B', 'One-party rule held through the crisis.', '一党统治挺过危机。'), g('C', 'Hunger, then partial recovery.', '饥饿，继而部分恢复。')),
        CC(g('D', 'Blackouts and the fuel crisis of 2026.', '停电与2026年燃料危机。'), SMALL, g('B', 'Cuban music and art abroad.', '古巴音乐与艺术走向海外。'),
           g('C', 'Own COVID-19 vaccines; failing grid.', '自主新冠疫苗；电网衰败。'), g('C', 'Party rule; protests of 2021.', '党的统治；2021年抗议。'),
           g('D', 'Shortages and mass emigration.', '短缺与大规模移民。'))],
  JAM: [CC(g('B', 'Bauxite and tourism boom.', '铝土矿与旅游业繁荣。'), SMALL, g('B', 'Ska and rocksteady.', '斯卡与洛克斯代迪。'), OR, WEST, OR),
        CC(g('D', 'Decline and IMF programmes.', '经济衰退与国际货币基金组织计划。'), SMALL, g('A', 'Reggae and Bob Marley worldwide; Rastafari spread abroad.', '雷鬼与鲍勃·马利风靡全球；拉斯塔法里传播海外。'),
           OR, g('C', 'Political violence; some 800 killed, 1980.', '政治暴力；1980年约八百人遇害。'), OR),
        CC(g('C', 'Financial crash, 1996–1997.', '1996—1997年金融崩溃。'), SMALL, g('B', 'Dancehall spread abroad.', '舞厅雷鬼传播海外。'), OR, WEST, OR),
        CC(g('C', 'Debt halved; tourism growth.', '债务减半；旅游业增长。'), SMALL, g('B', 'Dancehall and world-class sprinting fame.', '舞厅雷鬼与短跑名声。'), OR, WEST, OR)],
  BAH: [CC(g('B', 'Offshore finance and tourism; high incomes.', '离岸金融与旅游业；高收入。'), SMALL, OR, OR, WEST, g('B', 'Among the highest incomes in the region.', '本地区最高收入之列。')),
        CC(g('B', 'Hotel investment and offshore banking.', '酒店投资与离岸银行。'), SMALL, OR, OR, WEST, g('B', 'High incomes; universal schooling.', '高收入；普及教育。')),
        CC(g('B', 'Tourism and financial services.', '旅游业与金融服务。'), SMALL, OR, OR, WEST, g('B', 'High incomes; Dorian recovery.', '高收入；多里安灾后恢复。'))],
  LEE: [CC(g('C', 'Provision grounds, hunting and raids.', '自耕地、狩猎与袭掠。'), g('B', 'Fought the colony to a standstill.', '与殖民地相持不下。'), g('C', 'Akan rites and the abeng horn.', '阿坎仪式与阿本号角。'),
           g('D', 'Captured firearms only.', '仅有缴获之火器。'), g('C', 'A captain with his officers.', '首领偕其军官。'), OR)],
  WIN: [CC(g('C', 'Provision grounds and trade at market towns.', '自耕地与集镇贸易。'), g('B', 'Repulsed and retook Nanny Town.', '击退并夺回南妮镇。'), g('C', 'Akan rites; Nanny\'s legend.', '阿坎仪式；南妮之传说。'),
           g('D', 'Captured firearms only.', '仅有缴获之火器。'), g('C', 'Shared leadership of Nanny and Quao.', '南妮与夸奥共同领导。'), OR)]}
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
    d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert NEWP == ['P02428', 'P02429'], NEWP
assert XS == ['X1564', 'X1565'], XS
assert AD == [f'A{n:04d}' for n in range(847, 860)], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r['ruler_id'], r['name_en'], r['start'], r['end']))
print(f'S354: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '+ 2 added; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', XS, '; administrations', AD[0], '–', AD[-1], '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
