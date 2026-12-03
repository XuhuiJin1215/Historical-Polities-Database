"""S351 — S3-G17-B6: the Río de la Plata and Chile, and the G17 close. The United Provinces of the Río de la Plata (P00955), the
Argentine Confederation (P00977), the State of Buenos Aires (P01007), the Argentine Republic (P01022) and the Republic of Chile (P00959)
re-phased by government type and their ruler lists checked; the Federal League, the Confederation of Salinas Grandes and the Ranquel
cacicazgo of Leuvucó added; the provincial republics of 1820–1821, the Manzanas of Sayhueque, the Mapuche of Araucanía and the provinces
of the Río de la Plata recorded; the Governorate and Viceroyalty of the Río de la Plata, the Captaincy General of Chile, Spanish Chiloé and
the Falkland Islands as administrations (W10).
Standards v1.64 (S51: the declaration of independence starts a polity; S322 R5 a and S345 C024: a government that rules in the king's name
is a nominal start, and one that claims only a place in the nation is not a polity; R2 a: frontier peoples need a common ruler or standing
government; R4 a: the provinces of the independence unions are members; S309 D1; the S328 labels).
Every ruler row checked against the English Wikipedia ("List of heads of state of Argentina", "List of presidents of Chile" and the articles
named in the sources below) and an independent list: WorldStatesmen "Argentina", "Argentine Provinces 1820–1862" and "Chile", read
2026-12-01; office changes after June 2026 checked by web search (Argentina: Javier Milei in office; Chile: José Antonio Kast in office).
PROPOSED 2026-12-01 (S351). Report notes/sessions/2026-12-01-S351-G17-B6.md. Templates: changes/S350_G17_B5.py, changes/S349_G17_B4.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Supreme Directors before the declaration (Álvarez Thomas, Balcarce, 1815–1816): 'a' their rows deleted (the nominal years from 1810,
     S345 C024) | 'b' kept.
  D2 The governors of Buenos Aires of 1820–1826 (Sarratea, Ramos Mexía, Dorrego, Rodríguez, Las Heras): 'a' entered as heads, probable (they
     dealt for the provinces abroad; Las Heras charged with the national executive from 1825) | 'b' not entered (no ruler 1820–1825).
  D3 The Directory (1816–1820): 'a' gov.rep.presidential (a Supreme Director chosen by the Congress) | 'b' gov.provisional.
  D4 The league without a national executive (1820–1826, 1827–1831, 1831–1835): 'a' gov.rep, as the Swiss Confederation of 1803–1848 (P01431)
     | 'b' gov.provisional.
  D5 Rosas with the sum of public power (1835–1852): 'a' gov.personalist | 'b' gov.auth.
  D6 Mitre's national government after Pavón (1861–1862): 'a' a gov.provisional phase, Mitre entered as governor in charge of the national
     executive | 'b' no phase of its own (−1).
  D7 The Infamous Decade (1932–1943): 'a' gov.auth (the "patriotic fraud") | 'b' gov.rep.presidential.
  D8 Perón (1946–1955): 'a' one gov.auth phase | 'b' gov.rep.presidential 1946–1951 and gov.auth 1951–1955 (+1).
  D9 Argentina 1958–1966: 'a' one gov.rep.presidential phase (Peronism proscribed; Guido under military tutelage noted) | 'b' Guido a
     gov.military phase (+2).
  D10 O'Higgins's directorship (1818–1823): 'a' gov.personalist | 'b' gov.provisional.
  D11 Chile 1823–1831: 'a' gov.rep.presidential 1823–1829 and gov.provisional 1829–1831 (the civil war and the Conservative junta) | 'b' one
      gov.provisional phase (−1).
  D12 Chile 1831–1891: 'a' gov.rep.presidential, split at 1861 (the Conservative and Liberal republics) | 'b' gov.auth 1831–1861.
  D13 The "Parliamentary Republic" (1891–1924): 'a' gov.rep.presidential (no separate head of government; the cabinets' dependence on Congress
      noted) | 'b' gov.rep.parliamentary.
  D14 The civil war of 1891: 'a' Jorge Montt's row from the Junta of Iquique (14 April 1891), disputed until Balmaceda resigned | 'b' from
      31 August 1891.
  D15 Chile 1924–1932: 'a' four phases (military juntas; Alessandri and Figueroa; Ibáñez gov.personalist; the provisional governments and the
      Socialist Republic) | 'b' Ibáñez gov.military.
  D16 The military regime (1973–1990): 'a' gov.military, Pinochet as president of the junta and then president | 'b' gov.personalist.
  D17 The Federal League (S345 C031): 'a' added 1815–1820 (a protector, a congress and a territory outside the United Provinces) | 'b' i1
      under the S322 R5 a note.
  D18 The provincial republics of 1820–1821 (C034): 'a' i1 (they claimed a place in the nation, S322 R5 a) | 'b' deferred.
  D19 The Confederation of Salinas Grandes (C046): 'a' added 1841–1879 with "Nominal end: 1884" | 'b' stored end 1884.
  D20 The Ranquel of Leuvucó (C036): 'a' added c. 1836–1879 (the paramount caciques of Leuvucó) | 'b' non_polity.
  D21 The Manzanas of Sayhueque (C036): 'a' non_polity | 'b' added c. 1860–1885.
  D22 The Mapuche of Araucanía (C019, R2 a) and the provinces of the Río de la Plata (C035, R4 a): recorded non_polity and i5_v3 (settled by
      the rules) | —.
  D23 Administrations (W10): 'a' the Governorate and Viceroyalty of the Río de la Plata, the Captaincy General of Chile, Spanish Chiloé, the
      French, British and Spanish posts on the Falklands, the British Falkland Islands and the Argentine occupation of 1982; the Governorate
      of Patagonia not entered (a national territory, as S347 D10) | 'b' the Governorate of Patagonia entered (+1).
Run from the repo root:  python changes/S351_G17_B6.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S351')
DATE = '2026-12-01'
W = 'enwiki'
UPR, ACF, SBA, ARG, CHL = 'P00955', 'P00977', 'P01007', 'P01022', 'P00959'
OLD = (UPR, ACF, SBA, ARG, CHL)
CAS, POR, BRE, URY, PRY, BOL, PER, FRK, GBR, SWC = ('P00579', 'P00528', 'P00964', 'P00971', 'P00940', 'P00989', 'P00992', 'P00339', 'P00859',
                                                   'P01431')
TAG = ('S3-G17-B6 (S351): ', 'S3-G17-B6（S351）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.south_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    ARW=('enwiki_argentina_g17b6', 'English Wikipedia, "List of heads of state of Argentina", "Argentina", "United Provinces of the Río de la Plata", '
         '"Argentine Confederation", "State of Buenos Aires", "Demographics of Argentina", "Argentina census", "Flag of Argentina", "Federal League '
         '(1815–1820)", "Artigas flag", "Republic of Entre Ríos", "Republic of Tucumán", "Governorate of the Río de la Plata", "Viceroyalty of the Río de '
         'la Plata" and the event articles named in the script (built-in browser, through the API, S351)',
         'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Argentina',
         'The Supreme Directors (Álvarez Thomas 21 April 1815 – 16 April 1816, acting; Balcarce 16 April – 9 July 1816, interim; Pueyrredón 9 July 1816 – '
         '9 June 1819; Rondeau 9 June 1819 – 1 February 1820; Aguirre 1–11 February 1820), the governors of Buenos Aires (Sarratea 18 February – 6 March '
         'and 11 March – 2 May 1820; Ramos Mexía 2 May – 20 June 1820; Dorrego 29 June – 20 September 1820, interim; Rodríguez 20 September 1820 – 2 April '
         '1824; Las Heras 2 April 1824 – 7 February 1826), Rivadavia 8 February 1826 – 27 June 1827, López y Planes 7 July – 18 August 1827, the governors '
         'of Buenos Aires to Rosas ("Governor of Buenos Aires Province with the sum of public power", 7 March 1835 – 3 February 1852; "Supreme Chief of the '
         'Argentine Confederation" 1851), Urquiza (in charge of foreign relations 6 April 1852, Provisional Director 31 May 1852 – 5 March 1854), every '
         'president to "Javier Milei ... 10 December 2023 – Incumbent", the acting presidents (Paz 1865–1868, Figueroa Alcorta 1906, Castillo 1940–1942, '
         'Farrell 1944, Isabel Perón 1974) and the juntas; the estimates 1809 (609,200), 1825 (766,400), 1839 (926,300) and 1857 (1,299,600); the '
         'censuses 1869 (1,877,490) to 2022 (46,044,703); the 1855 census of the State of Buenos Aires (248,498); the Federal League "a short lived '
         'confederation of provinces" led by Artigas, 1815–1820; Ramírez "never really intended to declare an independent Entre Ríos"; the Republic '
         'of Tucumán "remained a political unit within the United Provinces"; the flags of 1816–2010.'),
    CLW=('enwiki_chile_g17b6', 'English Wikipedia, "List of presidents of Chile", "Chile", "Demographics of Chile", "Flag of Chile", "Old Fatherland", '
         '"Reconquest (Chile)", "Captaincy General of Chile", "Chilean Civil War of 1829–1830", "Chilean Civil War of 1891", "Ruido de sables", '
         '"Socialist Republic of Chile", "1973 Chilean coup d\'état" and the event articles named in the script (built-in browser, through the API, '
         'S351)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Chile',
         'The juntas of 1810–1814, the Reconquest (Osorio, Marcó del Pont), O\'Higgins 16 February 1817 – 28 January 1823, the junta of 1823 (Eyzaguirre '
         '28 January – 4 April 1823), Freire to 9 July 1826, the presidents, vice-presidents and juntas of 1826–1831, every president from Prieto (18 '
         'September 1831) to "José Antonio Kast ... 11 March 2026 – Incumbent (Term ends on 11 March 2030)", with the acting heads (Zañartu 1901, '
         'Figueroa 1910, Barros Borgoño 1925, Ibáñez 1927, Montero and Trucco 1931, Oyanedel 1932, Méndez 1941–1942, Duhalde 1946) and the juntas (1891, '
         '1924–1925, 1932, 1973); UN estimates 1950–2020.'),
    PPW=('enwiki_pampas_g17b6', 'English Wikipedia, "Calfucurá", "Conquest of the Desert", "Ranquel", "Yanquetruz", "Mapuche", "Mapuche religion", '
         '"Mapudungun", "Arauco War", "Occupation of Araucanía", "Kingdom of Araucanía and Patagonia", "Falkland Islands", "Falkland Islands sovereignty '
         'dispute", "Port Egmont", "Puerto Soledad", "British Re-occupation of the Falkland Islands (1833)", "1982 invasion of the Falkland Islands", '
         '"Falklands War" (built-in browser, through the API, S351)', 'https://en.wikipedia.org/wiki/Calfucur%C3%A1',
         'Calfucurá crossed to the Pampas about 1830, broke the Boroanos (1834), "settled in the Salinas Grandes area along with several other indigenous '
         'groups", "entered into diplomatic relations with both the State of Buenos Aires and the Argentine Confederation", attacked Bahía Blanca "with '
         '3,000 warriors" (1859) and the frontier towns with "6,000 followers" (1872), died 1873, succeeded by Manuel Namuncurá; the Ranquel "controlled '
         'two chiefdoms", Yanquetruz "succeeded around 1834 by Painé Guor"; the Conquest of the Desert 1878–1885; the Falklands: the French settlement '
         '(1764), Port Egmont (1766–1774), Puerto Soledad (1767–1811), the British return of 1833, the Argentine invasion of 2 April 1982 and the '
         'surrender of 14 June 1982.'),
    WSA=('worldstatesmen_argentina_g17b6', 'WorldStatesmen, "Argentina" (Argentina.html: the governors, viceroys, juntas, Supreme Directors and '
         'presidents; Patagonia 1835–1884) and "Argentina Provinces 1820–1862" (Argentine_Provinces.html: Buenos Aires, Entre Ríos, Tucumán), read '
         '2026-12-01 (S351)', 'https://www.worldstatesmen.org/Argentina.html',
         '"9 Jul 1816 Independence"; "16 Feb 1820 Collapse of the national government"; "16 Feb 1820 - 27 Jan 1825 No national authority"; Las Heras '
         '"Governor of Buenos Aires, exercising the National Executive Power" 27 Jan 1825 – 8 Feb 1826; "Governors of Buenos Aires, entrusted with the '
         'Foreign Relations"; "4 Jan 1831 Argentine Confederation"; "11 Sep 1852 - 3 Jun 1862 Buenos Aires in secession"; "12 Dec 1861 - 12 Apr 1862 No '
         'federal authority"; every president to "10 Dec 2023 - Javier Gerardo Milei"; the governors of Buenos Aires 1820–1862 (Rodríguez 5 Oct 1820 – '
         '9 May 1824, Las Heras 9 May 1824 – 8 Mar 1826, Obligado 24 Jul 1853 – 5 May 1857, Alsina 5 May 1857 – 8 Nov 1859, Mitre 3 May 1860 – 3 Jun '
         '1862); Entre Ríos: "29 Sep 1820 Republic of Entre Ríos (secession)", "28 Sep 1821 Province of Entre Ríos"; Tucumán: "also styled Republic of '
         'Tucumán ... 6 Sep 1820 - 28 Aug 1821"; Patagonia: "1835 Araucanized Indian tribes of the Pampas and Northern Patagonia establish a confederacy '
         'at Salinas Grandes", "Generals of Salinas Grandes confederation (title: Toqui)" Calfucura 1835–1873 and Namuncura 1873–1884, "Principal '
         'Caciques of Ranquel (title: Ulmen)" Paine Guer 1836–1844, Galvan (Calban) 1844–1858, Mariano Rosas 1858 – 18 Aug 1877, Epumer Rosas '
         '1877–1879, "21 Oct 1878 Governorate of Patagonia ... created", "1884 – 1885 Last of the Indian chiefs surrender".'),
    WSC=('worldstatesmen_chile_g17b6', 'WorldStatesmen, "Chile" (Chile.html: the governors, the juntas, the Supreme Directors and presidents; '
         'Araucanía; Chiloé), read 2026-12-01 (S351)', 'https://www.worldstatesmen.org/Chile.html',
         '"12 Feb 1541 Spanish found Santiago"; "18 Sep 1810 Municipal Council of Santiago establishes self-government loyal to Fernando VII"; "2 Oct '
         '1814 - 12 Feb 1817 Spanish reconquest"; "12 Feb 1818 Independence (dated 1 Jan 1818 in Concepción)"; O\'Higgins 16 Feb 1817 – 29 Jan 1823; '
         'Vicuña acting 15 Jul – 19 Oct 1827; the Governing Junta of the Province of Santiago 24 Dec 1829 – 17 Feb 1830; the "Government Junta ... in '
         'opposition at Iquique" 12 Apr 1891, Jorge Montt "president of government junta from 14 Apr 1891"; every president to "11 Mar 2026 - José '
         'Antonio Kast Rist"; Araucanía: the toqui "only a wartime position", the parliaments of Quilín (1641), Lonquilmo (1784) and Tapihue (1825), '
         'the "Pacification" completed 1 Jan 1883; Chiloé: "20 Aug 1767 ... a direct dependency of the Viceroyalty of Peru", "19 Jan 1826 Spanish '
         'royalist forces surrender".'),
    WSF=('worldstatesmen_falklands_g17b6', 'WorldStatesmen, "Falkland Islands" (Falklands.html), read 2026-12-01 (S351)',
         'https://www.worldstatesmen.org/Falklands.html',
         '"5 Apr 1764 French settlement on East Falkland (Fort St. Louis)"; "8 Jan 1766 British settlement on West Falkland (Port Egmont)"; "1 Apr 1767 '
         'French transfer their settlement to Spain (Puerto de Soledad)"; "20 May 1774 British garrison withdrawn"; "13 Feb 1811 Spanish garrison '
         'withdraws"; Vernet\'s grant (1826) and "10 Jun 1829 First public act claiming the islands by Province of Buenos Aires"; "3 Jan 1833 British '
         'remove the Argentine settlement"; "2 Jan 1842 British civil administration begun"; "2 Apr 1982 - 14 Jun 1982 Occupied by Argentina".'),
    XIN=('rio_de_la_plata_chile_independent_g17b6', 'Río de la Plata and Chile independent sources: Province of Santa Fe, "Censos históricos" (1869, 1914); '
         'Ministerio del Interior, "Evolución de la población por provincias 1914–2001" (INDEC data); INE Chile, "Retratos de nuestra identidad" (the '
         'censuses, 1813 823,685); Memoria Chilena, "Los censos de población en Chile" (1835 1,010,332; 1843 1,083,801; 1907–1940); Ratto (2008) and de '
         'Jong (História 13, 2008) on the Confederation of Salinas Grandes; Salomón Tarquini and the papers in aacademica.org and Revista Espacio Regional '
         'on the Ranquel treaties of 1854–1878; Vezub (CONICET) on Sayhueque\'s "Gobernación Indígena de las Manzanas"; La Nación and Infobae on '
         'Calfucurá; news of November 2026 (Forbes Argentina, Estadão, Demócrata) on Milei; BCN Chile and Santander on Kast (search extracts, 2026-12-01)',
         'https://www.memoriachilena.gob.cl/602/w3-article-31530.html',
         'Argentina: 1869 "1.877.490 habitantes", 1914 "7.885.237", 1947 15.893.827, 1960 20.013.793, 1970 23.364.431, 1980 27.947.446; Chile: 1813 '
         '823.685 (INE), 1835 "1.010.332 habitantes", 1843 1.083.801, 1907 3.231.022, 1920 3.720.235, 1930 4.287.445, 1940 5.023.539; Salinas Grandes: "a '
         'mediados del año 1841, el cacique logró conformar una" confederación (Ratto); "relevant native political forces in Argentina during half a '
         'century" (de Jong); "sellos y papelería correspondientes a la Confederación de Salinas Grandes" (La Nación); Ranquel: two lineages, Leuvucó '
         '(Painé, Calbán, Mariano Rosas, Epumer) and Poitagüe (Yanquetruz, Pichún Guala, Baigorrita), "cinco tratados de paz (1854, 1865, 1870, 1872 y '
         '1878)", Mansilla at "las tolderías del cacique principal Mariano Rosas, situadas en Leubucó" (1870); Manzanas: "an unfinished project, a '
         'pluri-ethnic confederation of caciques and relatives under the chiefdom of Saygüeque", which "se subordinó al gobierno nacional", surrender '
         'at Junín de los Andes, January 1885 (Vezub); "El presidente Javier Milei aseguró que será reelecto en las elecciones presidenciales de 2027" '
         '(17 November 2026); Kast "Presidente de la República, desde el 11 de marzo de 2026 a la fecha" (BCN).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {UPR: X2(W, ARW, WSA, XIN), ACF: X2(W, ARW, WSA, XIN), SBA: X2(W, ARW, WSA, XIN), ARG: X2(W, ARW, WSA, XIN), CHL: X2(W, CLW, WSC, XIN)}
PSRC = X2(W, PPW, WSA, XIN)

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('places', source=ARW, id='place.parana', en='Paraná', zh='巴拉那', note_en='Capital of the Argentine Confederation under Urquiza and Derqui '
           '(1853–1861), while Buenos Aires stood apart', note_zh='乌尔基萨与德尔基治下阿根廷邦联之首都（1853—1861年），时布宜诺斯艾利斯分立', modern_en='Paraná',
           modern_zh='巴拉那', country='ARG')
d.request_wikidata('places', 'place.parana', 'Paraná, Entre Ríos')
d.add_term('places', source=PPW, id='place.salinas_grandes', en='Salinas Grandes (Chilihué)', zh='萨利纳斯格兰德斯（奇利韦）', note_en='The salt flats of '
           'the central Pampas (La Pampa) where Calfucurá had his toldería at Chilihué; no article of its own: the point is that of Macachín, near the '
           'salt flats', note_zh='潘帕中部（拉潘帕）之盐沼，卡尔富库拉之营地设于奇利韦；无专条：坐标取盐沼附近之马卡钦', modern_en='Macachín, La Pampa',
           modern_zh='拉潘帕省马卡钦', country='ARG')
d.request_wikidata('places', 'place.salinas_grandes', '~Macachín')
d.add_term('places', source=PPW, id='place.purificacion', en='Purificación', zh='普里菲卡西翁', note_en='Artigas\'s headquarters on the Hervidero, on the '
           'Uruguay river above Paysandú (1815–1818); no article of its own: the point is that of Paysandú', note_zh='阿蒂加斯位于乌拉圭河畔派桑杜上游埃尔维德罗之'
           '大本营（1815—1818年）；无专条：坐标取派桑杜', modern_en='Paysandú', modern_zh='派桑杜', country='URY')
d.request_wikidata('places', 'place.purificacion', '~Paysandú')
d.add_term('ethnic_groups', source=PPW, id='eth.mapuche', en='Mapuche', zh='马普切人', parent='', note_en='The Mapudungun-speaking people of Araucanía '
           'and, from the 18th century, of the Pampas and northern Patagonia', note_zh='阿劳卡尼亚之马普切语民族，18世纪起亦居潘帕与北巴塔哥尼亚', level='people')
d.request_wikidata('ethnic_groups', 'eth.mapuche', 'Mapuche')
d.add_term('ethnic_groups', source=PPW, id='eth.ranquel', en='Ranquel', zh='兰克尔人', parent='eth.mapuche', note_en='The Rankülche of the Mamül Mapu '
           '(northern La Pampa and southern San Luis and Córdoba), of Pehuenche and Mapuche origin', note_zh='马穆尔马普（拉潘帕北部及圣路易斯、科尔多瓦南部）之兰丘切人，'
           '源出佩文切人与马普切人', level='people')
d.request_wikidata('ethnic_groups', 'eth.ranquel', 'Ranquel')
d.add_term('languages', source=PPW, id='lang.mapudungun', en='Mapudungun', zh='马普切语', parent='', note_en='The language of the Mapuche, spoken in '
           'Araucanía and, in the 19th century, across the Pampas', note_zh='马普切人之语言，通行于阿劳卡尼亚，19世纪亦通行于潘帕', level='language', iso639_3='arn')
d.request_wikidata('languages', 'lang.mapudungun', 'Mapudungun')
d.add_term('religions', source=PPW, id='rel.mapuche_religion', en='Mapuche religion', zh='马普切宗教', parent='rel.american_indigenous', note_en='Ngenechén '
           'and the ancestors, the machi and the ngillatun', note_zh='恩格内琴与祖灵，马奇（巫医）与恩吉亚屯祭典', level='tradition')
d.request_wikidata('religions', 'rel.mapuche_religion', 'Mapuche religion')
d.add_term('countries', source=PPW, id='FLK', en='Falkland Islands', zh='福克兰群岛（马尔维纳斯群岛）', parent='', is_current='true',
           note_en='British overseas territory (ISO 3166 FLK), claimed by Argentina as the Islas Malvinas', note_zh='英国海外领地（ISO 3166 FLK），阿根廷称马尔维纳斯群岛并主张主权')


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

d.set_polity(UPR, source=SRC[UPR], enwiki='United Provinces of the Río de la Plata', wikidata='Q738144')
SP(UPR, 1, 1816, 1831, XA, XA, CT,
   'Independence declared by the Congress of Tucumán (9 July 1816; S51). Nominal start: 1810 (the May Revolution of 25 May 1810: the juntas, '
   'triumvirates and, from 1814, Supreme Directors of Buenos Aires governed the provinces in Ferdinand VII\'s name until the declaration; S345 C024, '
   'D1 a). The national government dissolved after Cepeda (1 February 1820); the provinces then governed themselves under their governors and '
   'pacts, with the Governor of Buenos Aires dealing for them abroad (the Treaty of Pilar and the Quadrilateral Treaty, 1820–1822; the Ley '
   'Fundamental of 1825) and a national presidency only in 1826–1827 (S60 D5: kept as one polity; the provinces are members, R4 a, X1546). Phases '
   'follow the government type (A.3): the Directory (D3 a); the provinces under the governors of Buenos Aires (D2 a, D4 a); Rivadavia\'s presidency; '
   'the governors entrusted with the foreign relations. Ends with the Federal Pact (4 January 1831) that made the Argentine Confederation (P00977). '
   'The United Provinces did not live on in that form, so no later end is recorded.',
   '图库曼国会宣布独立（1816年7月9日；S51）。名义起始：1810年（1810年5月25日五月革命：布宜诺斯艾利斯之执政委员会、三人执政及1814年起之最高执政官以斐迪南七世之名治理诸省，'
   '至独立宣言止；S345 C024，D1 a）。全国政府于塞佩达之战（1820年2月1日）后解体；诸省各依省长与协约自治，由布宜诺斯艾利斯省长对外代表之（1820—1822年《皮拉尔条约》与《四边条约》；'
   '1825年《根本法》），仅1826—1827年有全国总统（S60 D5：作为一个政体保留；诸省为成员，R4 a，X1546）。阶段依政体划分（A.3）：督政时期（D3 a）；布宜诺斯艾利斯省长时期之诸省'
   '（D2 a，D4 a）；里瓦达维亚之总统任期；受托外交之省长时期。止于1831年1月4日《联邦条约》建立阿根廷邦联（P00977）。联合省未以此形式延续，故不另记其后之终止。')
PH = {}
PH[UPR] = d.rephase(UPR, [
    P(1816, 1820, 'The Directory', '督政时期',
      'From the declaration (1816): Pueyrredón\'s directorship, the Army of the Andes and the liberation of Chile (1817–1818), the centralist '
      'constitution of 1819, the war with the Federal League and the Portuguese in the Banda Oriental, until Rondeau\'s defeat at Cepeda (1 February '
      '1820) (D3 a).',
      '自独立宣言（1816年）起：普埃雷东之督政，安第斯军与解放智利（1817—1818年），1819年集权宪法，与联邦同盟之战及葡萄牙人据东岸，至隆多于塞佩达战败（1820年2月1日）止（D3 a）。',
      short=('the Supreme Directors after the declaration', '独立宣言后之最高执政官')),
    P(1820, 1826, 'The provinces under the governors of Buenos Aires', '布宜诺斯艾利斯省长时期之诸省',
      'From Cepeda (1820): the "Anarchy of the Year XX" and the Treaty of Pilar, Rodríguez\'s government and Rivadavia\'s reforms in Buenos Aires, the '
      'Quadrilateral Treaty (1822), the General Constituent Congress (1824) and the Ley Fundamental (1825), Las Heras charged with the national '
      'executive, until the Congress elected Rivadavia (8 February 1826) (D2 a, D4 a).',
      '自塞佩达之战（1820年）起：“二〇年无政府状态”与《皮拉尔条约》，罗德里格斯政府与里瓦达维亚在布宜诺斯艾利斯之改革，《四边条约》（1822年），制宪大会（1824年）与《根本法》（1825年），'
      '拉斯埃拉斯受托全国行政，至国会选出里瓦达维亚（1826年2月8日）止（D2 a，D4 a）。',
      short=('the provinces without a national executive', '无全国行政之诸省')),
    P(1826, 1827, 'Rivadavia\'s presidency', '里瓦达维亚之总统任期',
      'From Rivadavia\'s election (1826): the Cisplatine War with Brazil, the unitary constitution of 1826 rejected by the provinces, until his '
      'resignation (27 June 1827) and López y Planes\'s weeks.',
      '自里瓦达维亚当选（1826年）起：与巴西之西斯普拉丁战争，为诸省所拒之1826年单一制宪法，至其辞职（1827年6月27日）及洛佩斯·伊·普拉内斯之数周止。',
      short=('the only national presidency of the union', '联合省唯一之全国总统任期')),
    P(1827, 1831, 'The governors entrusted with the foreign relations', '受托外交之省长时期',
      'From Dorrego\'s election in Buenos Aires (1827): the peace with Brazil and Uruguay\'s independence (1828), Lavalle\'s coup and Dorrego\'s '
      'execution, the civil war, Rosas\'s first government (1829) and the Unitarian League of the Interior, until the Federal Pact (4 January 1831) '
      '(D4 a).',
      '自多雷戈当选布宜诺斯艾利斯省长（1827年）起：与巴西议和与乌拉圭独立（1828年），拉瓦列政变与多雷戈被处决，内战，罗萨斯首任政府（1829年）与内陆统一派同盟，至《联邦条约》'
      '（1831年1月4日）止（D4 a）。',
      short=('the governors of Buenos Aires before the Federal Pact', '《联邦条约》以前之布宜诺斯艾利斯省长'))],
    source=SRC[UPR], reason='S351: four phases by government type')

d.set_polity(ACF, source=SRC[ACF], enwiki='Argentine Confederation', wikidata='Q832554')
SP(ACF, 1, 1831, 1853, XA, XA, CT,
   'League of the Argentine provinces under the Federal Pact (4 January 1831), without a national government or constitution: the Governor of Buenos '
   'Aires conducted foreign relations and war for the Confederation (the provinces are members, R4 a, X1546). The stored start is the pact (no '
   'earlier start is claimed: the provinces of 1820–1831 belong to the United Provinces, P00955). Phases follow the government type (A.3): the '
   'governors under the Federal Pact (D4 a); Rosas with the sum of public power (D5 a); Urquiza\'s provisional directorship. Ends when the federal '
   'constitution (1 May 1853, promulgated 25 May) founded the Argentine Republic (P01022; R1, as Switzerland 1848; S58 D7); Buenos Aires had '
   'seceded in September 1852 (P01007). The Confederation\'s name stayed in official use under the constitution until 1860, but the state was the '
   'new federation, so no later end is recorded.',
   '依《联邦条约》（1831年1月4日）组成之阿根廷诸省联盟，无全国政府与宪法：布宜诺斯艾利斯省长代表邦联主持外交与战争（诸省为成员，R4 a，X1546）。所存起始即条约（未有更早之起始：'
   '1820—1831年之诸省属联合省，P00955）。阶段依政体划分（A.3）：《联邦条约》下之省长（D4 a）；握“全部公共权力”之罗萨斯（D5 a）；乌尔基萨之临时执政。止于联邦宪法（1853年5月1日通过，'
   '5月25日颁布）建立阿根廷共和国（P01022；R1，同瑞士1848年；S58 D7）；布宜诺斯艾利斯已于1852年9月分离（P01007）。邦联之名在宪法下沿用至1860年，然国家已为新联邦，故不另记其后之终止。')
PH[ACF] = d.rephase(ACF, [
    P(1831, 1835, 'The governors under the Federal Pact', '《联邦条约》下之省长时期',
      'From the Federal Pact (1831): the defeat of the Unitarian League, Rosas\'s first term, the Desert Campaign (1833–1834), the Revolution of the '
      'Restorers against Balcarce, Viamonte and Maza, and the murder of Quiroga, until the legislature gave Rosas the sum of public power (7 March '
      '1835) (D4 a).',
      '自《联邦条约》（1831年）起：击败统一派同盟，罗萨斯首任任期，荒漠征伐（1833—1834年），反对巴尔卡塞之“复辟者革命”，比亚蒙特与马萨，基罗加遇刺，至立法机关授罗萨斯以全部公共权力'
      '（1835年3月7日）止（D4 a）。',
      short=('the Confederation before Rosas\'s dictatorship', '罗萨斯独裁以前之邦联')),
    P(1835, 1852, 'Rosas with the sum of public power', '握全部公共权力之罗萨斯',
      'From Rosas\'s return (1835): the Mazorca and the plebiscite, the War of the Confederation (1837–1839), the French and Anglo-French blockades, the '
      'Uruguayan Civil War, the risings of the Unitarians and of Lavalle, Rosas named Supreme Chief of the Confederation (1851), until Urquiza\'s '
      'Grand Army defeated him at Caseros (3 February 1852) (D5 a).',
      '自罗萨斯复任（1835年）起：“马索卡”与公民投票，邦联战争（1837—1839年），法国及英法封锁，乌拉圭内战，统一派与拉瓦列之起事，罗萨斯受称邦联最高首领（1851年），至乌尔基萨之大军于'
      '卡塞罗斯击败之（1852年2月3日）止（D5 a）。'),
    P(1852, 1853, 'Urquiza\'s provisional directorship', '乌尔基萨之临时执政',
      'From Caseros (1852): López y Planes in Buenos Aires, the San Nicolás Agreement and Urquiza\'s provisional directorship (31 May 1852), the '
      'secession of Buenos Aires (11 September 1852), the Constituent Congress of Santa Fe, until the constitution was promulgated (25 May 1853).',
      '自卡塞罗斯之战（1852年）起：洛佩斯·伊·普拉内斯主政布宜诺斯艾利斯，《圣尼古拉斯协定》与乌尔基萨任临时执政（1852年5月31日），布宜诺斯艾利斯分离（1852年9月11日），'
      '圣菲制宪大会，至宪法颁布（1853年5月25日）止。',
      short=('the transition from Caseros to the constitution', '自卡塞罗斯之战至宪法之过渡'))],
    source=SRC[ACF], reason='S351: three phases by government type')

d.set_polity(SBA, source=SRC[SBA], enwiki='State of Buenos Aires', wikidata='Q6553448')
SP(SBA, 1, 1852, 1861, XA, XA, CT,
   'Buenos Aires seceded from the Confederation by the revolution of 11 September 1852 and governed itself as a state with its own constitution '
   '(12 April 1854), legislature, army, customs and flag. The stored start is the revolution (no earlier start is claimed: the province belonged '
   'to the Confederation, P00977). One phase. The Pact of San José de Flores (1859) and the reform of 1860 brought it under the federal '
   'constitution, but it seceded again (July 1861) and won at Pavón (17 September 1861), after which its governor Mitre took charge of the nation '
   '(12 December 1861; P01022): the stored end. Nominal end: 1862 (the province kept its own government until it was placed under the national '
   'government on 3 June 1862, WorldStatesmen).',
   '1852年9月11日革命后布宜诺斯艾利斯脱离邦联，以拥有本国宪法（1854年4月12日）、议会、军队、海关与旗帜之国家自治。所存起始即革命（未有更早之起始：该省属邦联，P00977）。一个阶段。'
   '1859年《圣何塞德弗洛雷斯条约》与1860年修宪使其受联邦宪法约束，然其再度分离（1861年7月）并于帕翁之战获胜（1861年9月17日），其后省长米特雷主持全国（1861年12月12日；P01022）：'
   '即所存终止。名义终止：1862年（该省保有自身政府，至1862年6月3日归全国政府管辖，WorldStatesmen）。')
PH[SBA] = d.rephase(SBA, [
    P(1852, 1861, 'The State of Buenos Aires', '布宜诺斯艾利斯国',
      'From the revolution of 11 September 1852: the siege of the city by Lagos (1852–1853), the constitution of 1854, the governments of Obligado and '
      'Alsina, Cepeda and the Pact of San José de Flores (1859), the reform of 1860, until Pavón and Mitre\'s national government (December 1861).',
      '自1852年9月11日革命起：拉戈斯围城（1852—1853年），1854年宪法，奥夫利加多与阿尔西纳之政府，塞佩达之战与《圣何塞德弗洛雷斯条约》（1859年），1860年修宪，至帕翁之战与米特雷之全国政府'
      '（1861年12月）止。',
      short=('the whole polity, nine years', '政体之全部，九年'))],
    source=SRC[SBA], reason='S351: one phase')

d.set_polity(ARG, source=SRC[ARG], enwiki='Argentina', wikidata='Q414')
SP(ARG, 1, 1853, '', XA, '', CT,
   'Federal republic founded by the constitution of 1853 (promulgated 25 May 1853), still in force (R1: a confederation of provinces became a '
   'federal state, as Switzerland 1848; S58 D7). The stored start is the constitution (no earlier start is claimed: the Confederation of 1831–1853 '
   'is P00977). Urquiza governed from Paraná while Buenos Aires stood apart (P01007); the reform of 1860 adopted the name Argentine Republic and '
   'after Pavón Mitre took charge of the nation (12 December 1861) and was elected president (12 October 1862) — the renaming and enlargement of '
   'the same federal state (v1.7; S52). Phases follow the government type (A.3): the Paraná Confederation; Mitre\'s provisional national '
   'government (D6 a); the historic presidencies; the conservative order; the Radical governments; Uriburu; the Infamous Decade (D7 a); the '
   'Revolution of \'43; Perón (D8 a); the Revolución Libertadora; 1958–1966 (D9 a); the Argentine Revolution; the Peronist return; the National '
   'Reorganization Process; and the democracy since 1983. Javier Milei president since 10 December 2023, in office in November 2026. The state '
   'continues, so no end is recorded.',
   '1853年宪法（1853年5月25日颁布，沿用至今）建立之联邦共和国（R1：诸省邦联转为联邦国家，同瑞士1848年；S58 D7）。所存起始即宪法（未有更早之起始：1831—1853年邦联为P00977）。'
   '乌尔基萨于巴拉那施政，时布宜诺斯艾利斯分立（P01007）；1860年修宪采用阿根廷共和国国号，帕翁之战后米特雷主持全国（1861年12月12日），并当选总统（1862年10月12日）——同一联邦国家之'
   '更名与扩大（v1.7；S52）。阶段依政体划分（A.3）：巴拉那邦联；米特雷之临时全国政府（D6 a）；历史性总统任期；保守秩序；激进党政府；乌里布鲁；“不光彩的十年”（D7 a）；四三年革命；'
   '庇隆（D8 a）；解放革命；1958—1966年（D9 a）；阿根廷革命；庇隆派回归；国家重组进程；及1983年以来之民主。2023年12月10日起总统哈维尔·米莱，2026年11月仍在任。国家延续，故未记终止。')
PH[ARG] = d.rephase(ARG, [
    P(1853, 1861, 'The Paraná Confederation', '巴拉那邦联',
      'From the constitution (1853): Urquiza\'s provisional directorship and presidency (1854–1860) from Paraná, the differential duties against Buenos '
      'Aires, Cepeda and the Pact of San José de Flores (1859), Derqui\'s presidency and the reform of 1860, until Pavón (17 September 1861) and '
      'Pedernera\'s resignation (12 December 1861).',
      '自宪法（1853年）起：乌尔基萨于巴拉那之临时执政与总统任期（1854—1860年），对布宜诺斯艾利斯之差别关税，塞佩达之战与《圣何塞德弗洛雷斯条约》（1859年），德尔基之总统任期与1860年修宪，'
      '至帕翁之战（1861年9月17日）与佩德内拉辞职（1861年12月12日）止。',
      short=('the federation without Buenos Aires', '无布宜诺斯艾利斯之联邦')),
    P(1861, 1862, 'Mitre\'s provisional national government', '米特雷之临时全国政府',
      'From Pedernera\'s resignation (1861): the provinces gave Mitre, Governor of Buenos Aires, the national executive and foreign relations, and '
      'Congress confirmed him (2 June 1862), until he was inaugurated president (12 October 1862) (D6 a).',
      '自佩德内拉辞职（1861年）起：诸省将全国行政与外交授予布宜诺斯艾利斯省长米特雷，国会确认之（1862年6月2日），至其就任总统（1862年10月12日）止（D6 a）。',
      short=('the interim between the Confederation and the united republic', '邦联与统一共和国之间之过渡')),
    P(1862, 1880, 'The historic presidencies', '历史性总统任期',
      'From Mitre\'s inauguration (1862): the War of the Triple Alliance (1864–1870), the risings of the montoneras, Sarmiento\'s schools, the census '
      'of 1869, Avellaneda and the first frontier campaigns, until the war of 1880 and the federalization of the city of Buenos Aires.',
      '自米特雷就职（1862年）起：三国同盟战争（1864—1870年），蒙托内拉起事，萨缅托之学校，1869年人口普查，阿韦利亚内达与首批边疆战役，至1880年战争与布宜诺斯艾利斯市联邦化止。'),
    P(1880, 1916, 'The conservative order', '保守秩序',
      'From Roca\'s inauguration (1880): the Conquest of the Desert and of the Chaco, the National Autonomist Party\'s rule through restricted and '
      'managed elections, the Revolution of the Park (1890) and the risings of 1893 and 1905, mass immigration and the export boom, the Sáenz Peña law '
      '(1912), until Yrigoyen\'s inauguration (12 October 1916).',
      '自罗卡就职（1880年）起：征服荒漠与查科，国家自治党借有限且受操控之选举统治，公园革命（1890年）与1893年、1905年起事，大规模移民与出口繁荣，萨恩斯·培尼亚法（1912年），'
      '至伊里戈延就职（1916年10月12日）止。'),
    P(1916, 1930, 'The Radical governments', '激进党政府',
      'From Yrigoyen\'s election under the Sáenz Peña law (1916): neutrality in the First World War, the Tragic Week (1919) and Patagonia Rebelde, '
      'Alvear, Yrigoyen\'s second term, until the coup of 6 September 1930.',
      '自伊里戈延依萨恩斯·培尼亚法当选（1916年）起：第一次世界大战中立，悲剧周（1919年）与“反叛的巴塔哥尼亚”，阿尔韦亚尔，伊里戈延第二任，至1930年9月6日政变止。'),
    P(1930, 1932, 'Uriburu\'s provisional government', '乌里布鲁之临时政府',
      'From the coup of 1930: the first military government, the corporatist project, the annulled Buenos Aires election of 1931, until the managed '
      'election of November 1931 and Justo\'s inauguration (20 February 1932).',
      '自1930年政变起：首个军政府，社团主义计划，被宣布无效之1931年布宜诺斯艾利斯选举，至1931年11月受操控之选举与胡斯托就职（1932年2月20日）止。',
      short=('the first military government', '首个军政府')),
    P(1932, 1943, 'The Infamous Decade', '“不光彩的十年”',
      'From Justo\'s inauguration (1932): the Concordancia\'s "patriotic fraud", the Roca–Runciman Treaty (1933), Ortiz and Castillo, neutrality in the '
      'Second World War, until the coup of 4 June 1943 (D7 a).',
      '自胡斯托就职（1932年）起：“协和”之“爱国舞弊”，罗卡—朗西曼条约（1933年），奥尔蒂斯与卡斯蒂略，第二次世界大战中立，至1943年6月4日政变止（D7 a）。'),
    P(1943, 1946, 'The Revolution of \'43', '四三年革命',
      'From the coup of 1943: Rawson, Ramírez and Farrell, the GOU, Perón at the Labour Secretariat, the declaration of war on the Axis (1945), 17 '
      'October 1945, until Perón\'s inauguration (4 June 1946).',
      '自1943年政变起：罗森、拉米雷斯与法雷尔，联合军官团，庇隆主掌劳工秘书处，对轴心国宣战（1945年），1945年10月17日，至庇隆就职（1946年6月4日）止。',
      short=('the military government of 1943–1946', '1943—1946年军政府')),
    P(1946, 1955, 'Perón', '庇隆',
      'From Perón\'s inauguration (1946): the Five-Year Plans, nationalisations and labour rights, women\'s suffrage (1947), the constitution of 1949 '
      'and his re-election (1951), the curbing of the press, the opposition and the courts, the conflict with the Church, until the Revolución '
      'Libertadora (16–21 September 1955) (D8 a).',
      '自庇隆就职（1946年）起：五年计划，国有化与劳工权利，妇女选举权（1947年），1949年宪法与其连任（1951年），压制报刊、反对派与法院，与教会冲突，至解放革命（1955年9月16—21日）止（D8 a）。',
      short=('Perón\'s first two governments', '庇隆之前两届政府')),
    P(1955, 1958, 'The Revolución Libertadora', '解放革命',
      'From the coup of 1955: Lonardi, Aramburu and Rojas, Peronism banned and the constitution of 1949 repealed, the executions of June 1956, the '
      'constituent convention of 1957, until Frondizi\'s inauguration (1 May 1958).',
      '自1955年政变起：洛纳尔迪、阿兰布鲁与罗哈斯，取缔庇隆主义并废除1949年宪法，1956年6月处决，1957年制宪大会，至弗朗迪西就职（1958年5月1日）止。',
      short=('the military government of 1955–1958', '1955—1958年军政府')),
    P(1958, 1966, 'The presidents of 1958–1966', '1958—1966年总统',
      'From Frondizi\'s inauguration (1958), elected with Peronist votes while Peronism stayed proscribed: developmentalism and the oil contracts, '
      'Frondizi\'s overthrow by the military (29 March 1962) and Guido\'s presidency under their tutelage, Illia\'s election (1963), until the coup of 28 '
      'June 1966 (D9 a).',
      '自弗朗迪西就职（1958年）起，其借庇隆派选票当选而庇隆主义仍遭禁：发展主义与石油合同，弗朗迪西为军方推翻（1962年3月29日）及吉多在其监护下之总统任期，伊利亚当选（1963年），'
      '至1966年6月28日政变止（D9 a）。',
      short=('the elected governments under the proscription', '禁令下之民选政府')),
    P(1966, 1973, 'The Argentine Revolution', '阿根廷革命',
      'From the coup of 1966: Onganía, the Night of the Long Batons, the Cordobazo (1969), the Montoneros, Levingston and Lanusse, the Great National '
      'Agreement, until Cámpora took office (25 May 1973).',
      '自1966年政变起：翁加尼亚，长棍之夜，科尔多瓦暴动（1969年），蒙托内罗斯，莱文斯顿与拉努塞，全国大协议，至坎波拉就职（1973年5月25日）止。',
      short=('the military government of 1966–1973', '1966—1973年军政府')),
    P(1973, 1976, 'The Peronist return', '庇隆派回归',
      'From Cámpora\'s inauguration (1973): Perón\'s return and third presidency, the Ezeiza massacre, Isabel Perón, López Rega and the Triple A, the '
      'Rodrigazo (1975), until the coup of 24 March 1976.',
      '自坎波拉就职（1973年）起：庇隆归国与第三任总统任期，埃塞萨屠杀，伊莎贝尔·庇隆、洛佩斯·雷加与“三A”，罗德里加索（1975年），至1976年3月24日政变止。',
      short=('the Peronist governments of 1973–1976', '1973—1976年庇隆派政府')),
    P(1976, 1983, 'The National Reorganization Process', '国家重组进程',
      'From the coup of 1976: the junta of the three commanders, the presidents it named, the Dirty War and the disappeared, the World Cup of 1978, '
      'the Beagle crisis, the debt crisis, the Falklands War (1982), until Alfonsín took office (10 December 1983).',
      '自1976年政变起：三军司令组成之军政府及其任命之总统，“肮脏战争”与失踪者，1978年世界杯，比格尔海峡危机，债务危机，马岛战争（1982年），至阿方辛就职（1983年12月10日）止。',
      short=('the last military government', '最后一届军政府')),
    P(1983, '', 'The democracy since 1983', '1983年以来之民主',
      'From Alfonsín\'s inauguration (1983): the trial of the juntas, hyperinflation, Menem and convertibility, the reform of 1994, the crisis of '
      '2001–2002, the Kirchners, Macri, Alberto Fernández, and Javier Milei since 10 December 2023; in office in November 2026.',
      '自阿方辛就职（1983年）起：审判军政府，恶性通胀，梅内姆与货币局制度，1994年修宪，2001—2002年危机，基什内尔夫妇，马克里，阿尔韦托·费尔南德斯，以及2023年12月10日起之哈维尔·米莱；'
      '2026年11月仍在任。')],
    source=SRC[ARG], reason='S351: fifteen phases by government type')

d.set_polity(CHL, source=SRC[CHL], enwiki='Chile', wikidata='Q298')
SP(CHL, 1, 1818, '', XA, '', CT,
   'Independence proclaimed by O\'Higgins\'s government (the act dated 1 January 1818, proclaimed 12 February 1818; S51), which had governed since '
   'Chacabuco (12 February 1817). Nominal start: 1810 (the junta of 18 September 1810 and the Patria Vieja governed in Ferdinand VII\'s name until '
   'the royalist reconquest after Rancagua, October 1814; S345 C024). Phases follow the government type (A.3): O\'Higgins\'s directorship (D10 a); '
   'the organization of the republic and the civil war of 1829–1830 (D11 a); the Conservative and Liberal republics (D12 a); the civil war of 1891 '
   'and the parliamentary era (D13 a, D14 a); the military juntas, Alessandri and Figueroa, Ibáñez and the provisional governments of 1931–1932 '
   '(D15 a); the presidential republic of 1932–1973; the military regime (D16 a); and the democracy since 1990. José Antonio Kast president since '
   '11 March 2026, in office in November 2026. The state continues, so no end is recorded.',
   '奥希金斯政府宣布独立（独立法案署1818年1月1日，1818年2月12日公布；S51），该政府自查卡布科大捷（1817年2月12日）起施政。名义起始：1810年（1810年9月18日之执政委员会与'
   '旧祖国时期以斐迪南七世之名施政，至兰卡瓜之战后保王派再征服，1814年10月；S345 C024）。阶段依政体划分（A.3）：奥希金斯之督政（D10 a）；共和国之组建与1829—1830年内战（D11 a）；'
   '保守共和国与自由共和国（D12 a）；1891年内战与议会时代（D13 a，D14 a）；军政府、亚历山德里与菲格罗亚、伊瓦涅斯及1931—1932年临时政府（D15 a）；1932—1973年总统制共和国；'
   '军政权（D16 a）；及1990年以来之民主。2026年3月11日起总统何塞·安东尼奥·卡斯特，2026年11月仍在任。国家延续，故未记终止。')
PH[CHL] = d.rephase(CHL, [
    P(1818, 1823, 'O\'Higgins\'s directorship', '奥希金斯之督政',
      'From the declaration (1818): Maipú (5 April 1818), the provisional constitutions of 1818 and 1822 with a senate the director named, the navy and '
      'the Liberating Expedition of Peru (1820), the war in the south, until O\'Higgins abdicated (28 January 1823) (D10 a).',
      '自独立宣言（1818年）起：迈普之战（1818年4月5日），1818年与1822年临时宪法及督政官所任命之参议院，海军与秘鲁解放远征（1820年），南方战事，至奥希金斯退位（1823年1月28日）止（D10 a）。',
      short=('the founding directorship', '建国督政')),
    P(1823, 1829, 'The organization of the republic', '共和国之组建',
      'From O\'Higgins\'s fall (1823): the junta, Freire\'s directorship and the conquest of Chiloé (1826), the federal laws of 1826, the first presidents '
      'and vice-presidents, Pinto and the liberal constitution of 1828, until the disputed election of 1829 and Pinto\'s resignation (2 November 1829) '
      '(D11 a).',
      '自奥希金斯下台（1823年）起：执政委员会，弗雷尔之督政与征服奇洛埃（1826年），1826年联邦法，首批总统与副总统，平托与1828年自由派宪法，至1829年争议选举与平托辞职（1829年11月2日）止'
      '（D11 a）。',
      short=('the liberal governments of the 1820s', '1820年代之自由派政府')),
    P(1829, 1831, 'The civil war of 1829–1830', '1829—1830年内战',
      'From the crisis of the election (1829): Vicuña\'s government, the Conservative junta of Santiago, Lircay (17 April 1830), Ruiz-Tagle, Ovalle and '
      'Errázuriz with Portales, until Prieto took office (18 September 1831) (D11 a).',
      '自选举危机（1829年）起：比库尼亚之政府，圣地亚哥保守派执政委员会，利尔凯之战（1830年4月17日），鲁伊斯—塔格莱、奥瓦列与埃拉苏里斯及波塔莱斯，至普列托就职（1831年9月18日）止（D11 a）。',
      short=('the civil war and the provisional governments', '内战与临时政府')),
    P(1831, 1861, 'The Conservative Republic', '保守共和国',
      'From Prieto\'s inauguration (1831): Portales and the constitution of 1833, presidents elected for two terms of five years in managed elections '
      'with emergency powers, the War of the Confederation (1836–1839), Bulnes, Montt and the risings of 1851 and 1859, until Pérez took office (18 '
      'September 1861) (D12 a).',
      '自普列托就职（1831年）起：波塔莱斯与1833年宪法，在受操控之选举中连任两届、每届五年并握紧急权力之总统，邦联战争（1836—1839年），布尔内斯，蒙特与1851年、1859年起事，'
      '至佩雷斯就职（1861年9月18日）止（D12 a）。'),
    P(1861, 1891, 'The Liberal Republic', '自由共和国',
      'From Pérez\'s inauguration (1861): the reforms limiting the presidency to one term (1871), the Chincha Islands War (1865–1866), the Occupation of '
      'Araucanía (1861–1883), the War of the Pacific (1879–1884) and the nitrate provinces, the lay laws, Balmaceda, until the civil war of 1891 (D12 a).',
      '自佩雷斯就职（1861年）起：限总统一届之改革（1871年），钦查群岛战争（1865—1866年），占领阿劳卡尼亚（1861—1883年），太平洋战争（1879—1884年）与硝石诸省，世俗化法律，巴尔马塞达，'
      '至1891年内战止（D12 a）。'),
    P(1891, 1924, 'The civil war of 1891 and the parliamentary era', '1891年内战与议会时代',
      'From the civil war of 1891 (January–August), with the Congressional junta at Iquique against Balmaceda (D14 a): Jorge Montt and his successors '
      'elected by indirect suffrage, ministries changed at the will of the congressional majorities ("rotativa"), the nitrate economy and the social '
      'question, the massacre of Santa María school (1907), until the sabre rattling and the military junta of September 1924 (D13 a).',
      '自1891年内战（1—8月）起，伊基克之国会执政委员会对抗巴尔马塞达（D14 a）：豪尔赫·蒙特及其继任者由间接选举产生，内阁随国会多数更替（“轮换”），硝石经济与社会问题，圣玛丽亚学校屠杀'
      '（1907年），至“军刀之声”与1924年9月军政府止（D13 a）。'),
    P(1924, 1925, 'The military juntas of 1924–1925', '1924—1925年军政府',
      'From the junta of 11 September 1924: Altamirano\'s junta, the junta of January 1925 under Dartnell and Bello Codesido, until Alessandri\'s return '
      '(20 March 1925) (D15 a).',
      '自1924年9月11日之军政府起：阿尔塔米拉诺之军政府，1925年1月达特内尔与贝略·科德西多之军政府，至亚历山德里复归（1925年3月20日）止（D15 a）。',
      short=('the military juntas', '军政府')),
    P(1925, 1927, 'Alessandri and Figueroa', '亚历山德里与菲格罗亚',
      'From Alessandri\'s return (1925): the constitution of 1925 and the separation of Church and state, Barros Borgoño, Figueroa\'s presidency under '
      'Ibáñez\'s pressure, until Figueroa resigned (10 May 1927) (D15 a).',
      '自亚历山德里复归（1925年）起：1925年宪法与政教分离，巴罗斯·博尔戈尼奥，伊瓦涅斯施压下之菲格罗亚总统任期，至菲格罗亚辞职（1927年5月10日）止（D15 a）。',
      short=('the constitutional presidents between the juntas and Ibáñez', '军政府与伊瓦涅斯之间之宪政总统')),
    P(1927, 1931, 'Ibáñez', '伊瓦涅斯',
      'From Ibáñez\'s accession (1927), elected unopposed: rule by decree, the opposition exiled, public works and the Carabineros, until the '
      'Depression and the strikes forced him out (26 July 1931) (D15 a).',
      '自伊瓦涅斯上台（1927年）起，其无对手当选：以法令统治，流放反对派，公共工程与宪兵队，至大萧条与罢工迫其下台（1931年7月26日）止（D15 a）。',
      short=('Ibáñez\'s dictatorship', '伊瓦涅斯之独裁')),
    P(1931, 1932, 'The provisional governments of 1931–1932', '1931—1932年临时政府',
      'From Ibáñez\'s fall (1931): Montero and Trucco, the naval mutiny, Montero\'s election, the Socialist Republic (4 June 1932) and Dávila, Blanche '
      'and Oyanedel, until Alessandri took office (24 December 1932) (D15 a).',
      '自伊瓦涅斯下台（1931年）起：蒙特罗与特鲁科，海军兵变，蒙特罗当选，社会主义共和国（1932年6月4日）与达维拉，布兰切与奥亚内德尔，至亚历山德里就职（1932年12月24日）止（D15 a）。',
      short=('the provisional governments and the Socialist Republic', '临时政府与社会主义共和国')),
    P(1932, 1973, 'The presidential republic of 1932–1973', '1932—1973年总统制共和国',
      'From Alessandri\'s inauguration (1932): the Popular Front (1938), CORFO, the law for the defence of democracy (1948–1958), Ibáñez\'s second '
      'presidency, Jorge Alessandri, Frei\'s agrarian reform and the Popular Unity of Allende, until the coup of 11 September 1973.',
      '自亚历山德里就职（1932年）起：人民阵线（1938年），生产促进公司，保卫民主法（1948—1958年），伊瓦涅斯第二任，豪尔赫·亚历山德里，弗雷之土地改革与阿连德之人民团结，'
      '至1973年9月11日政变止。'),
    P(1973, 1990, 'The military regime', '军政权',
      'From the coup of 1973: the Government Junta of the four commanders, Pinochet as Supreme Chief of the Nation (1974) and president, the DINA, the '
      'killings and disappearances, the "Chicago Boys", the constitution of 1980, the crisis of 1982, the plebiscite of 1988, until Aylwin took office '
      '(11 March 1990) (D16 a).',
      '自1973年政变起：四军种司令组成之政府军政府，皮诺切特任国家最高首领（1974年）与总统，国家情报局，杀戮与失踪，“芝加哥男孩”，1980年宪法，1982年危机，1988年公民投票，'
      '至艾尔文就职（1990年3月11日）止（D16 a）。'),
    P(1990, '', 'The democracy since 1990', '1990年以来之民主',
      'From Aylwin\'s inauguration (1990): the Concertación governments, the reforms of 2005, Piñera, Bachelet, the social outburst of 2019 and the '
      'rejected constitutions of 2022 and 2023, Boric, and José Antonio Kast since 11 March 2026; in office in November 2026.',
      '自艾尔文就职（1990年）起：“协同”联盟政府，2005年改革，皮涅拉，巴切莱特，2019年社会爆发与遭否决之2022年与2023年宪法草案，博里奇，以及2026年3月11日起之何塞·安东尼奥·卡斯特；'
      '2026年11月仍在任。')],
    source=SRC[CHL], reason='S351: thirteen phases by government type')

# ------------------------------------------------------------------ 3. adds: the Federal League (C031; D17 a), Salinas Grandes (C046; D19 a),
#                                                                         the Ranquel of Leuvucó (C036; D20 a)
FLSRC = X2(W, ARW, WSA, XIN)
FLG = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Federal League', name_zh='联邦同盟', qualifier_en='League of the Free Peoples',
                               qualifier_zh='自由人民同盟', founder_en='José Gervasio Artigas', founder_zh='何塞·赫瓦西奥·阿蒂加斯', present_day_codes='URY;ARG;BRA',
                               enwiki='Federal League (1815–1820)', wikidata='Q2625228'),
    spans=[dict(start=1815, end=1820, start_precision=XA, end_precision=XA, certainty=PB, source=FLSRC,
        note_en=TAG[0] + 'The Federal League or League of the Free Peoples (S345 C031; D17 a): Artigas, Protector of the Free Peoples, master of the '
        'Eastern Province after the Directory\'s troops left Montevideo (February 1815), led the Eastern Province, Entre Ríos, Corrientes, Santa Fe, '
        'Misiones and for a year Córdoba; the Congress of Oriente at Arroyo de la China (29 June 1815) acted for them, the League stayed out of the '
        'Congress of Tucumán and fought the Directory and, from 1816, the Portuguese invasion of the Banda Oriental. Tested under R4 a for the years it '
        'stood outside every union, it passes I1 and I3 (a common ruler who confirmed the provincial governors and commanded their forces, a seat at '
        'Purificación, about five years; Cliopatria "Federal League" 1814–1819); its aim of a confederal United Provinces does not make it a unit of '
        'the Directory\'s state (the S322 R5 a note covers governments that called themselves a unit of that state; probable). The stored start is '
        '1815 (no earlier start is claimed: in 1813–1814 the Eastern Province still sought a place in the Assembly of the Year XIII). Ends when the '
        'governors of Santa Fe and Entre Ríos, after Cepeda, made the Treaty of Pilar with Buenos Aires (23 February 1820) and Ramírez drove Artigas '
        'into Paraguay (September 1820); the provinces returned to the United Provinces (P00955) and the Eastern Province was held by Portugal (A0832). '
        'The League did not live on, so no later end is recorded.',
        note_zh=TAG[1] + '联邦同盟，又称自由人民同盟（S345 C031；D17 a）：自由人民保护人阿蒂加斯于督政府军撤离蒙得维的亚（1815年2月）后掌握东岸省，领导东岸省、恩特雷里奥斯、科连特斯、'
        '圣菲、米西奥内斯，并一度领导科尔多瓦；阿罗约德拉奇纳之东方大会（1815年6月29日）代表诸省行事，同盟未参加图库曼国会，与督政府交战，1816年起抗击葡萄牙入侵东岸。依R4 a就其处于'
        '一切联合之外之年份检验，通过I1与I3（共同统治者确认诸省省长并统领其军，驻普里菲卡西翁，约五年；Cliopatria“Federal League”1814—1819年）；其建立邦联制联合省之目标不使其成为督政府'
        '国家之单位（S322 R5 a仅适用于自称该国单位之政府；较可能）。所存起始为1815年（未有更早之起始：1813—1814年东岸省仍谋求于十三年大会中之席位）。止于塞佩达之战后圣菲与恩特雷里奥斯'
        '省长与布宜诺斯艾利斯订立《皮拉尔条约》（1820年2月23日），拉米雷斯将阿蒂加斯逐入巴拉圭（1820年9月）；诸省回归联合省（P00955），东岸省为葡萄牙所据（A0832）。同盟未延续，故不另记'
        '其后之终止。')],
    phases=[P(1815, 1820, 'Artigas\'s Federal League', '阿蒂加斯之联邦同盟',
              'From Artigas\'s mastery of Montevideo (1815): the Congress of Oriente, the land regulation of 1815, the war with the Directory, the '
              'Portuguese invasion and the fall of Montevideo (20 January 1817), Tacuarembó (January 1820), until the Treaty of Pilar and Artigas\'s '
              'exile (1820).',
              '自阿蒂加斯掌握蒙得维的亚（1815年）起：东方大会，1815年土地条例，与督政府之战，葡萄牙入侵与蒙得维的亚陷落（1817年1月20日），塔夸伦博之战（1820年1月），至《皮拉尔条约》'
              '与阿蒂加斯流亡（1820年）止。',
              short=('the whole polity, five years', '政体之全部，五年'))],
    ratings={}, source=FLSRC, reason_en='S351 D17 a: added (S345 C031)')
SRC[FLG] = FLSRC

SGSRC = PSRC
SGR = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Confederation of Salinas Grandes', name_zh='萨利纳斯格兰德斯联盟',
                               founder_en='Juan Calfucurá', founder_zh='胡安·卡尔富库拉', present_day_codes='ARG', enwiki='', wikidata=''),
    spans=[dict(start=1841, end=1879, start_precision=XA, end_precision=XA, certainty=PB, source=SGSRC,
        note_en=TAG[0] + 'The Confederation of Salinas Grandes (S345 C046; R2 a; D19 a): Calfucurá, a Mapuche lonko from Araucanía, broke the '
        'Boroano chiefs at Masallé (1834), settled at Salinas Grandes and by the middle of 1841 had formed a confederation of the Pampas groups under '
        'him (Ratto); as their general he installed and confirmed subordinate caciques, kept a seat at Chilihué with secretaries and a seal, received '
        'rations and treaties from Rosas, the Confederation and Buenos Aires, and raided the frontier (Bahía Blanca 1859, San Carlos 1872), and his son '
        'Manuel Namuncurá succeeded him in 1873 (I1, the Oceania reading: a paramount over several groups for about 25 years; I4: two successive rulers '
        'in Argentine records; de Jong). The stored start is 1841 (no earlier start is claimed: WorldStatesmen dates the confederacy to 1835, after '
        'Masallé). Ends when the Argentine columns took Carhué (1876) and Salinas Grandes and broke the Pampas groups in the campaigns of 1878–1879. '
        'Nominal end: 1884 (Namuncurá kept a following in the south until he surrendered at Fort Toro in 1884). No article of its own (enwiki "Calfucurá").',
        note_zh=TAG[1] + '萨利纳斯格兰德斯联盟（S345 C046；R2 a；D19 a）：来自阿劳卡尼亚之马普切首领卡尔富库拉于马萨列击溃博罗亚诺诸酋长（1834年），定居萨利纳斯格兰德斯，至1841年年中'
        '已将潘帕诸群体组成以其为首之联盟（拉托）；作为其“将军”，他任命并认可下属酋长，于奇利韦设驻地，有秘书与印信，接受罗萨斯、邦联与布宜诺斯艾利斯之配给与条约，并袭扰边疆（1859年'
        '布兰卡港，1872年圣卡洛斯），1873年其子曼努埃尔·纳蒙库拉继位（I1，大洋洲解读：一名最高统治者统辖若干群体约二十五年；I4：阿根廷记录中两代统治者；德容）。所存起始为1841年'
        '（未有更早之起始：WorldStatesmen将联盟定于马萨列之后之1835年）。止于阿根廷军攻取卡尔韦（1876年）与萨利纳斯格兰德斯，并于1878—1879年战役中瓦解潘帕诸群体。名义终止：1884年'
        '（纳蒙库拉于南方保有追随者，至1884年在托罗堡投降）。无专条（英文维基“Calfucurá”）。')],
    phases=[P(1841, 1879, 'Calfucurá and Namuncurá', '卡尔富库拉与纳蒙库拉',
              'From the confederation of 1841: Calfucurá\'s alliance with Rosas, the raids after Caseros and the treaties with the Confederation and '
              'Buenos Aires, Bahía Blanca (1859), San Carlos (1872), Namuncurá from 1873, the great raid of 1875, until the Conquest of the Desert took '
              'Salinas Grandes (1878–1879).',
              '自1841年组成联盟起：卡尔富库拉与罗萨斯结盟，卡塞罗斯之战后之袭扰及与邦联、布宜诺斯艾利斯之条约，布兰卡港（1859年），圣卡洛斯（1872年），1873年起之纳蒙库拉，1875年大袭击，'
              '至征服荒漠攻取萨利纳斯格兰德斯（1878—1879年）止。')],
    ratings={}, source=SGSRC, reason_en='S351 D19 a: added (S345 C046)')
SRC[SGR] = SGSRC

RQL = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Ranquel cacicazgo of Leuvucó', name_zh='莱武库之兰克尔酋长国',
                               founder_en='Painé', founder_zh='派内', present_day_codes='ARG', enwiki='', wikidata=''),
    spans=[dict(start=1836, end=1879, start_precision=CA, end_precision=XA, certainty=PB, source=PSRC,
        note_en=TAG[0] + 'The Ranquel cacicazgo of Leuvucó (S345 C036; R2 a; D20 a): after Rosas\'s campaign of 1833–1834 the Ranquel of the Mamül Mapu '
        'were led by two lineages, Painé\'s at Leuvucó and Yanquetruz\'s at Poitagüe; the principal caciques of Leuvucó — Painé (c. 1836–1844), Calbán '
        '(1844–1858), Mariano Rosas (1858–1877) and Epumer (1877–1879) — held the capitanejos of the smaller tolderías under them, kept a secretary, '
        'made the treaties of 1854, 1865, 1870, 1872 and 1878 with Argentina for the Ranquel, and in 1870 received Mansilla as "the principal cacique" '
        'with Baigorrita of Poitagüe beside him (I1, the Oceania reading: a paramount over several groups for about 40 years; I4: four successive '
        'rulers in Argentine records; WorldStatesmen "Principal Caciques of Ranquel"; probable, as the Poitagüe lineage kept its own caciques). The '
        'stored start is about 1836, Painé\'s succession (no earlier start is claimed: Yanquetruz\'s Ranquel of 1818–1836 were one group under him, the '
        'line that went on at Poitagüe). Ends with Racedo\'s and Roca\'s campaigns of 1878–1879, which took Leuvucó, captured Epumer and killed Baigorrita '
        '(July 1879). The Ranquel did not live on as a polity, so no later end is recorded. No article of its own (enwiki "Ranquel").',
        note_zh=TAG[1] + '莱武库之兰克尔酋长国（S345 C036；R2 a；D20 a）：罗萨斯1833—1834年战役后，马穆尔马普之兰克尔人由两支世系领导，派内一系居莱武库，扬克特鲁斯一系居波伊塔圭；'
        '莱武库之首席酋长——派内（约1836—1844年）、卡尔班（1844—1858年）、马里亚诺·罗萨斯（1858—1877年）与埃普默（1877—1879年）——统辖较小营地之小酋长，设有秘书，代表兰克尔人与阿根廷'
        '订立1854、1865、1870、1872与1878年条约，并于1870年以“首席酋长”身份接待曼西利亚，波伊塔圭之拜戈里塔陪同在侧（I1，大洋洲解读：一名最高统治者统辖若干群体约四十年；I4：阿根廷记录中'
        '四代统治者；WorldStatesmen“兰克尔首席酋长”；较可能，因波伊塔圭世系保有其自身酋长）。所存起始为约1836年派内继位（未有更早之起始：1818—1836年扬克特鲁斯治下之兰克尔人为一个群体，'
        '其世系延续于波伊塔圭）。止于拉塞多与罗卡1878—1879年之战役：攻取莱武库，俘获埃普默，杀死拜戈里塔（1879年7月）。兰克尔人未作为政体延续，故不另记其后之终止。无专条（英文维基“Ranquel”）。')],
    phases=[P(1836, 1879, 'The principal caciques of Leuvucó', '莱武库之首席酋长',
              'From Painé\'s succession (c. 1836): the raids on Córdoba, San Luis and Buenos Aires, the treaties of 1854 and 1865, Mariano Rosas and '
              'Mansilla\'s visit (1870), the treaty of 1872 and the Franciscan missions, until the campaigns of 1878–1879 took Leuvucó.',
              '自派内继位（约1836年）起：袭扰科尔多瓦、圣路易斯与布宜诺斯艾利斯，1854年与1865年条约，马里亚诺·罗萨斯与曼西利亚来访（1870年），1872年条约与方济各会传教团，'
              '至1878—1879年战役攻取莱武库止。')],
    ratings={}, source=PSRC, reason_en='S351 D20 a: added (S345 C036)')
SRC[RQL] = PSRC
NEW = (FLG, SGR, RQL)
ALL = OLD + NEW

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = N_DEL = 0
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
                                    'December'], 1)}
def zd(s, year=None):
    s = s.strip()
    m = re.fullmatch(r'([\d/]+) ([A-Z][a-z]+)/([\d/]+) ([A-Z][a-z]+)(?: (\d{4}))?', s)
    if m:
        d1, m1, d2, m2, yy = m.groups()
        return f'{yy or year}年{MON[m1]}月{d1}日/{MON[m2]}月{d2}日'
    m = re.fullmatch(r'(?:([\d/]+) )?(?:([A-Z][a-z]+) ?)?(\d{4})?', s)
    assert m and (m.group(3) or year), s
    dd, mm, yy = m.groups()
    out = f'{yy or year}年'
    if mm:
        out += f'{MON[mm]}月'
    if dd:
        out += f'{dd}日'
    return out
def zr(dr):
    parts = dr.split(' – ')
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
LAB = {'title.president': ('President', '总统'), 'title.provisional_president': ('Provisional president', '临时总统'),
       'title.supreme_director': ('Supreme Director', '最高执政官'), 'title.governor_of_buenos_aires': ('Governor of Buenos Aires', '布宜诺斯艾利斯省长'),
       'title.provisional_director_of_the_confederation': ('Provisional Director of the Confederation', '邦联临时执政'),
       'title.governor_shengzhang': ('Governor', '省长'),
       'title.president_of_government_junta_zhengfujunzhengfuzhuxi': ('President of the Government Junta', '政府军政府主席'),
       'title.president_of_government_junta': ('President of the Government Junta', '执政委员会主席'),
       'title.protector': ('Protector', '护国主'), 'title.paramount_chief': ('Paramount chief', '最高酋长')}
PRES, PROV, SD, GBA, PDIR, GOV, JUNM, JUNC, PROT, PCH = (
    'title.president', 'title.provisional_president', 'title.supreme_director', 'title.governor_of_buenos_aires',
    'title.provisional_director_of_the_confederation', 'title.governor_shengzhang', 'title.president_of_government_junta_zhengfujunzhengfuzhuxi',
    'title.president_of_government_junta', 'title.protector', 'title.paramount_chief')
def note(title, acting, dr, xen, xzh):
    en_, zh_ = LAB[title]
    if acting == T:
        en_, zh_ = 'Acting ' + en_[0].lower() + en_[1:], '代理' + zh_
    nen = f'{en_}, {dr}' + (f'; {xen}' if xen else '')
    nzh = f'{zh_}，{zr(dr)}' + (f'；{xzh}' if xzh else '')
    return nen, nzh
def chk(pid_, rid, s, e, acting, cert, title, dr, xen='', xzh='', role=None, sp=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=XA if e != '' else '', is_acting=acting,
                certainty=cert, title_id=title, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, acting, cert, title, dr, xen='', xzh='', role='head_of_state', sp=XA, ep=XA, **f):
    global N_ADD
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def drop(pid_, rid, why):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=why, source=SRC[pid_])
    N_DEL += 1
U1 = 'under a month, not entered (W1 acting rule)'
U1Z = '不足一个月，不录'

# --- United Provinces (enwiki "List of heads of state of Argentina" against WorldStatesmen "Argentina" and "Argentine Provinces")
drop(UPR, 'R017204', 'D1 a: Álvarez Thomas was acting Supreme Director 21 April 1815 – 16 April 1816 (WorldStatesmen from 6 May 1815), before the '
     'declaration of 9 July 1816 that starts the polity: the nominal years from 1810 (S345 C024)')
drop(UPR, 'R017205', 'D1 a: Balcarce was interim Supreme Director 16 April – 9 July 1816 (WorldStatesmen to 11 July, acting for Pueyrredón from 3 May), '
     'all but two days before the declaration that starts the polity; under a month inside it (W1)')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017206', 1816, 1819, F, CT, SD, '9 July 1816 – 9 June 1819', 'elected by the Congress of Tucumán on 3 May 1816; the Interim Governmental '
         'Commission acted for him until he arrived (WorldStatesmen from 29 July 1816)', '图库曼国会于1816年5月3日选出；其抵任前由临时政府委员会代行（WorldStatesmen作1816年7月29日起）'),
        ('R017207', 1819, 1820, F, CT, SD, '9 June 1819 – 1 February 1820', 'defeated at Cepeda (WorldStatesmen 10 June 1819 – 11 February 1820); Aguirre '
         '(1–11 February 1820) ' + U1, '于塞佩达战败（WorldStatesmen作1819年6月10日—1820年2月11日）；阿吉雷（1820年2月1—11日）' + U1Z)]:
    chk(UPR, rid, s, e, act, cert, title, dr, xen, xzh)
for en, zh, s, e, act, cert, title, dr, xen, xzh in [
        ('Manuel de Sarratea', '曼努埃尔·德萨拉特亚', 1820, 1820, F, PB, GBA, '12 March – 2 May 1820', 'provisional governor, who signed the Treaty of Pilar '
         'for Buenos Aires (23 February 1820) in his first weeks (18 February – 6 March); Balcarce (6–12 March) ' + U1 + '; with no national authority '
         'the governors of Buenos Aires dealt for the provinces (D2 a)', '临时省长，于其首任数周（2月18日—3月6日）代表布宜诺斯艾利斯签订《皮拉尔条约》（1820年2月23日）；'
         '巴尔卡塞（3月6—12日）' + U1Z + '；无全国权力期间由布宜诺斯艾利斯省长对外代表诸省（D2 a）'),
        ('Ildefonso Ramos Mexía', '伊尔德丰索·拉莫斯·梅希亚', 1820, 1820, F, PB, GBA, '2 May – 20 June 1820', 'acting to 7 June; Dolz, Soler and Alvear '
         '(20 June – 4 July) ' + U1 + ' (D2 a)', '至6月7日为代理；多尔斯、索莱尔与阿尔韦亚尔（6月20日—7月4日）' + U1Z + '（D2 a）'),
        ('Manuel Dorrego', '曼努埃尔·多雷戈', 1820, 1820, T, PB, GBA, '4 July – 28 September 1820', 'acting (enwiki 29 June – 20 September) (D2 a)',
         '代理（英文维基作6月29日—9月20日）（D2 a）'),
        ('Martín Rodríguez', '马丁·罗德里格斯', 1820, 1824, F, PB, GBA, '28 September 1820 – 9 May 1824', 'provisional to 3 April 1821 (Dolz\'s three days '
         'in October 1820 noted); signed the Treaty of Benegas and the Quadrilateral Treaty (enwiki 20 September 1820 – 2 April 1824) (D2 a)',
         '至1821年4月3日为临时（1820年10月多尔斯之三日另注）；签订《贝内加斯条约》与《四边条约》（英文维基作1820年9月20日—1824年4月2日）（D2 a）'),
        ('Juan Gregorio de Las Heras', '胡安·格雷戈里奥·德拉斯埃拉斯', 1824, 1826, F, PB, GBA, '9 May 1824 – 8 February 1826', 'charged by the Ley '
         'Fundamental with the national executive and foreign relations from 27 January 1825 (WorldStatesmen; enwiki 2 April 1824 – 7 February 1826) (D2 a)',
         '自1825年1月27日起依《根本法》受托全国行政与外交（WorldStatesmen；英文维基作1824年4月2日—1826年2月7日）（D2 a）')]:
    add(UPR, en, zh, s, e, act, cert, title, dr, xen, xzh)
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017208', 1826, 1827, F, CT, PRES, '8 February 1826 – 27 June 1827', 'elected by the General Constituent Congress; resigned (WorldStatesmen to 7 '
         'July 1827)', '由制宪大会选出；辞职（WorldStatesmen作至1827年7月7日）'),
        ('R017209', 1827, 1827, F, CT, PROV, '7 July – 18 August 1827', 'elected by the Congress to close it and call the election of a governor of Buenos '
         'Aires', '由国会选出，以结束国会并召集布宜诺斯艾利斯省长选举'),
        ('R017210', 1827, 1828, F, CT, GBA, '18 August 1827 – 1 December 1828', 'entrusted with the foreign relations by the provinces (WorldStatesmen from 13 '
         'August); overthrown by Lavalle and shot (13 December 1828)', '受诸省委托主持外交（WorldStatesmen作8月13日起）；为拉瓦列推翻并枪决（1828年12月13日）'),
        ('R017211', 1828, 1829, F, PB, GBA, '1 December 1828 – 26 June 1829', 'provisional, after his coup; resigned under siege (WorldStatesmen to 26 August '
         '1829); the provinces entrusted the foreign relations to Estanislao López of Santa Fe for part of 1829 (WorldStatesmen)', '政变后之临时省长；被围后辞职'
         '（WorldStatesmen作至1829年8月26日）；1829年间诸省一度将外交委托圣菲之埃斯塔尼斯劳·洛佩斯（WorldStatesmen）'),
        ('R017212', 1829, 1829, F, CT, GBA, '26 June – 6 December 1829', 'interim (WorldStatesmen 26 August – 8 December 1829)', '临时（WorldStatesmen作8月26日—'
         '12月8日）'),
        ('R017213', 1829, 1831, F, CT, GBA, '6 December 1829 – 4 January 1831', 'first term, with extraordinary powers; continues in the Argentine Confederation '
         '(P00977, R017649) (WorldStatesmen from 8 December 1829)', '首任，握非常权力；于阿根廷邦联延续（P00977，R017649）（WorldStatesmen作1829年12月8日起）')]:
    chk(UPR, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Argentine Confederation
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017649', 1831, 1832, F, CT, GBA, '4 January 1831 – 5 December 1832', 'entrusted with the foreign relations and war under the Federal Pact '
         '(WorldStatesmen to 17 December 1832)', '依《联邦条约》受托外交与战争（WorldStatesmen作至1832年12月17日）'),
        ('R017650', 1832, 1833, F, CT, GBA, '5 December 1832 – 4 November 1833', 'ousted by the Revolution of the Restorers', '为“复辟者革命”推翻'),
        ('R017651', 1833, 1834, F, CT, GBA, '4 November 1833 – 27 June 1834', 'interim (WorldStatesmen to 1 October 1834)', '临时（WorldStatesmen作至1834年10月1日）'),
        ('R017652', 1834, 1835, T, CT, GBA, '27 June 1834 – 7 March 1835', 'president of the legislature in charge (WorldStatesmen 1 October 1834 – 13 April '
         '1835)', '以议会议长身份代理（WorldStatesmen作1834年10月1日—1835年4月13日）'),
        ('R017653', 1835, 1852, F, CT, GBA, '7 March 1835 – 3 February 1852', 'with the sum of public power (D5 a); Supreme Chief of the Confederation from '
         '20 September 1851 (WorldStatesmen); defeated at Caseros (WorldStatesmen from 13 April 1835)', '握全部公共权力（D5 a）；1851年9月20日起为邦联最高首领（WorldStatesmen）；'
         '于卡塞罗斯战败（WorldStatesmen作1835年4月13日起）')]:
    chk(ACF, rid, s, e, act, cert, title, dr, xen, xzh)
add(ACF, 'Vicente López y Planes', '比森特·洛佩斯·伊·普拉内斯', 1852, 1852, F, PB, GBA, '3 February – 6 April 1852', 'provisional governor after Caseros, in '
    'charge of the Confederation\'s foreign relations until Urquiza took them (WorldStatesmen; governor to 26 July 1852 without national powers)',
    '卡塞罗斯之战后之临时省长，主持邦联外交至乌尔基萨接手（WorldStatesmen；其后至1852年7月26日为无全国权力之省长）')
chk(ACF, 'R017654', 1852, 1853, F, CT, PDIR, '6 April 1852 – 25 May 1853', 'Governor of Entre Ríos in charge of the foreign relations, Provisional Director '
    'from 31 May 1852 under the San Nicolás Agreement; continues under the constitution (P01022, R024202)', '以恩特雷里奥斯省长身份主持外交，1852年5月31日起依'
    '《圣尼古拉斯协定》任临时执政；于宪法下延续（P01022，R024202）')

# --- State of Buenos Aires (WorldStatesmen "Argentine Provinces": Buenos Aires)
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R018537', 1852, 1852, F, CT, GOV, '11 September – 31 October 1852', 'provisional, after the revolution of 11 September', '9月11日革命后之临时省长'),
        ('R018538', 1852, 1852, F, CT, GOV, '31 October – 7 December 1852', 'first time; resigned during Lagos\'s rising', '第一次；于拉戈斯起事期间辞职'),
        ('R018539', 1852, 1853, F, CT, GOV, '7 December 1852 – 28 June 1853', 'second time, provisional; the Council of Ministers (28 June – 24 July 1853) '
         + U1, '第二次，临时；部长会议（1853年6月28日—7月24日）' + U1Z),
        ('R018540', 1853, 1857, F, CT, GOV, '24 July 1853 – 5 May 1857', 'provisional to 13 October 1853, then elected under the constitution of 1854',
         '至1853年10月13日为临时，其后依1854年宪法当选'),
        ('R018541', 1857, 1859, F, CT, GOV, '5 May 1857 – 8 November 1859', 'second time; resigned after Cepeda', '第二次；塞佩达之战后辞职'),
        ('R018542', 1859, 1860, T, CT, GOV, '8 November 1859 – 3 May 1860', 'acting, under the Pact of San José de Flores', '代理，《圣何塞德弗洛雷斯条约》期间'),
        ('R018543', 1860, 1861, F, CT, GOV, '3 May 1860 – 12 December 1861', 'won at Pavón; from 12 December 1861 in charge of the nation (P01022); governor '
         'until 3 June 1862 (WorldStatesmen)', '赢得帕翁之战；1861年12月12日起主持全国（P01022）；任省长至1862年6月3日（WorldStatesmen）')]:
    chk(SBA, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Argentine Republic
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R024202', 1853, 1854, F, CT, PDIR, '25 May 1853 – 5 March 1854', 'under the constitution until the first president was inaugurated', '于宪法下任职，至首任总统就职'),
        ('R017655', 1854, 1860, F, CT, PRES, '5 March 1854 – 5 March 1860', 'the first constitutional president, from Paraná', '首任宪政总统，驻巴拉那'),
        ('R017656', 1860, 1861, F, CT, PRES, '5 March 1860 – 5 November 1861', 'resigned after Pavón', '帕翁之战后辞职'),
        ('R017657', 1861, 1861, T, CT, PRES, '5 November – 12 December 1861', 'vice-president, constitutional successor; declared the national government '
         'in abeyance', '副总统，依宪法继任；宣布全国政府中止')]:
    chk(ARG, rid, s, e, act, cert, title, dr, xen, xzh)
add(ARG, 'Bartolomé Mitre', '巴托洛梅·米特雷', 1861, 1862, F, PB, GBA, '12 December 1861 – 12 October 1862', 'Governor of Buenos Aires in charge of the '
    'national executive, given powers by the provinces and confirmed by Congress (2 June 1862); WorldStatesmen: "No federal authority" to 12 April '
    '1862 (D6 a)', '受诸省授权并经国会确认（1862年6月2日）主持全国行政之布宜诺斯艾利斯省长；WorldStatesmen：至1862年4月12日“无联邦权力”（D6 a）')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R018702', 1862, 1868, F, CT, PRES, '12 October 1862 – 12 October 1868', 'the first president of the united country; Marcos Paz acting while he '
         'commanded in the war', '统一国家之首任总统；其于战争中统兵期间由马科斯·帕斯代理'),
        ('R018703', 1868, 1874, F, CT, PRES, '12 October 1868 – 12 October 1874', '', ''),
        ('R018704', 1874, 1880, F, CT, PRES, '12 October 1874 – 12 October 1880', '', ''),
        ('R018705', 1880, 1886, F, CT, PRES, '12 October 1880 – 12 October 1886', 'first time', '第一次'),
        ('R018706', 1886, 1890, F, CT, PRES, '12 October 1886 – 6 August 1890', 'resigned after the Revolution of the Park', '公园革命后辞职'),
        ('R018707', 1890, 1892, F, CT, PRES, '6 August 1890 – 12 October 1892', 'vice-president, constitutional successor', '副总统，依宪法继任'),
        ('R018708', 1892, 1895, F, CT, PRES, '12 October 1892 – 22 January 1895', 'resigned', '辞职'),
        ('R018709', 1895, 1898, F, CT, PRES, '22 January 1895 – 12 October 1898', 'vice-president, constitutional successor', '副总统，依宪法继任'),
        ('R018710', 1898, 1904, F, CT, PRES, '12 October 1898 – 12 October 1904', 'second time', '第二次'),
        ('R018711', 1904, 1906, F, CT, PRES, '12 October 1904 – 12 March 1906', 'died in office', '在任去世'),
        ('R018712', 1906, 1910, F, CT, PRES, '25 January 1906 – 12 October 1910', 'acting during Quintana\'s illness, president from 12 March 1906',
         '昆塔纳病中代理，1906年3月12日起任总统'),
        ('R018713', 1910, 1914, F, CT, PRES, '12 October 1910 – 9 August 1914', 'died in office; de la Plaza acting for him from 6 October 1913 '
         '(WorldStatesmen)', '在任去世；1913年10月6日起由德拉普拉萨代理（WorldStatesmen）'),
        ('R018714', 1914, 1916, F, CT, PRES, '9 August 1914 – 12 October 1916', 'vice-president, constitutional successor', '副总统，依宪法继任'),
        ('R018715', 1916, 1922, F, CT, PRES, '12 October 1916 – 12 October 1922', 'first time; elected under the Sáenz Peña law', '第一次；依萨恩斯·培尼亚法当选'),
        ('R018716', 1922, 1928, F, CT, PRES, '12 October 1922 – 12 October 1928', '', ''),
        ('R018717', 1928, 1930, F, CT, PRES, '12 October 1928 – 6 September 1930', 'second time; overthrown; Martínez (5–6 September) ' + U1,
         '第二次；被推翻；马丁内斯（9月5—6日）' + U1Z),
        ('R018718', 1930, 1932, F, CT, PRES, '6 September 1930 – 20 February 1932', 'de facto, president of the Provisional Government after the coup',
         '事实上之元首，政变后任临时政府总统'),
        ('R018719', 1932, 1938, F, CT, PRES, '20 February 1932 – 20 February 1938', 'elected in the managed election of 1931 (D7 a)', '于1931年受操控之选举中当选（D7 a）'),
        ('R018720', 1938, 1942, F, CT, PRES, '20 February 1938 – 27 June 1942', 'ill from July 1940, resigned', '1940年7月起患病，辞职'),
        ('R018721', 1940, 1943, F, CT, PRES, '3 July 1940 – 4 June 1943', 'vice-president, acting for Ortiz to 27 June 1942 (WorldStatesmen from 12 August '
         '1940), then president; overthrown', '副总统，至1942年6月27日代理奥尔蒂斯（WorldStatesmen作1940年8月12日起），其后任总统；被推翻'),
        ('R018722', 1943, 1944, F, CT, PRES, '7 June 1943 – 9 March 1944', 'de facto, after the coup; Rawson (4–7 June 1943) ' + U1, '政变后之事实元首；'
         '罗森（1943年6月4—7日）' + U1Z),
        ('R018723', 1944, 1946, F, CT, PRES, '25 February 1944 – 4 June 1946', 'vice-president, acting for Ramírez to 9 March 1944, then de facto president',
         '副总统，至1944年3月9日代理拉米雷斯，其后为事实总统'),
        ('R018724', 1946, 1955, F, CT, PRES, '4 June 1946 – 21 September 1955', 'elected 1946 and 1951; overthrown (WorldStatesmen to 19 September) (D8 a)',
         '1946年与1951年当选；被推翻（WorldStatesmen作至9月19日）（D8 a）'),
        ('R018725', 1955, 1955, F, CT, PRES, '20 September – 13 November 1955', 'provisional president of the Revolución Libertadora; Molina\'s junta (19–22 '
         'September) ' + U1, '解放革命之临时总统；莫利纳之军政府（9月19—22日）' + U1Z),
        ('R018726', 1955, 1958, F, CT, PRES, '13 November 1955 – 1 May 1958', 'provisional, de facto', '临时，事实上之元首'),
        ('R018727', 1958, 1962, F, CT, PRES, '1 May 1958 – 29 March 1962', 'overthrown by the military (D9 a)', '为军方推翻（D9 a）'),
        ('R018728', 1962, 1963, F, CT, PRES, '29 March 1962 – 12 October 1963', 'provisional president of the Senate exercising the executive under '
         'military tutelage (D9 a)', '参议院临时议长于军方监护下行使行政权（D9 a）'),
        ('R018729', 1963, 1966, F, CT, PRES, '12 October 1963 – 28 June 1966', 'overthrown; the Junta of Commanders (28–29 June) ' + U1, '被推翻；'
         '三军司令委员会（6月28—29日）' + U1Z),
        ('R018730', 1966, 1970, F, CT, PRES, '29 June 1966 – 8 June 1970', 'named by the junta; removed by it; the junta (8–18 June 1970) ' + U1,
         '由军政府任命并为其撤换；军政府（1970年6月8—18日）' + U1Z),
        ('R018731', 1970, 1971, F, CT, PRES, '18 June 1970 – 23 March 1971', 'named by the junta (WorldStatesmen to 22 March)', '由军政府任命（WorldStatesmen作至3月22日）'),
        ('R018732', 1971, 1973, F, CT, PRES, '26 March 1971 – 25 May 1973', 'president of the junta from 22/23 March 1971, then president', '1971年3月22/23日起任'
         '军政府主席，其后任总统'),
        ('R018733', 1973, 1973, F, CT, PRES, '25 May – 13 July 1973', 'resigned to let Perón stand', '为让庇隆参选而辞职'),
        ('R018734', 1973, 1973, T, CT, PRES, '13 July – 12 October 1973', 'president of the Chamber of Deputies exercising the executive', '众议院议长行使行政权'),
        ('R018735', 1973, 1974, F, CT, PRES, '12 October 1973 – 1 July 1974', 'third time; died in office', '第三次；在任去世'),
        ('R018736', 1974, 1976, F, CT, PRES, '29 June 1974 – 24 March 1976', 'vice-president, acting for her husband to 1 July 1974, then president; Luder '
         'acting 13 September – 16 October 1975; overthrown', '副总统，至1974年7月1日代理其夫，其后任总统；卢德1975年9月13日—10月16日代理；被推翻'),
        ('R018737', 1976, 1981, F, CT, PRES, '29 March 1976 – 29 March 1981', 'named by the junta of the three commanders, which ruled from 24 March',
         '由3月24日起执政之三军司令军政府任命'),
        ('R018738', 1981, 1981, F, CT, PRES, '29 March – 11 December 1981', 'named by the junta and removed; Liendo (21 November – 11 December) and Lacoste '
         '(11–22 December) ' + U1, '由军政府任命并撤换；连多（11月21日—12月11日）与拉科斯特（12月11—22日）' + U1Z),
        ('R018739', 1981, 1982, F, CT, PRES, '22 December 1981 – 18 June 1982', 'removed after the Falklands War; Saint-Jean (18 June – 1 July) ' + U1,
         '马岛战争后被撤换；圣让（6月18日—7月1日）' + U1Z),
        ('R018740', 1982, 1983, F, CT, PRES, '1 July 1982 – 10 December 1983', 'named by the army; called the election of 1983', '由陆军任命；召集1983年选举'),
        ('R018741', 1983, 1989, F, CT, PRES, '10 December 1983 – 8 July 1989', 'handed over early', '提前交权'),
        ('R018742', 1989, 1999, F, CT, PRES, '8 July 1989 – 10 December 1999', 're-elected 1995', '1995年连任'),
        ('R018743', 1999, 2001, F, CT, PRES, '10 December 1999 – 21 December 2001', 'resigned in the crisis; Puerta, Rodríguez Saá and Camaño (21 December '
         '2001 – 2 January 2002) ' + U1, '于危机中辞职；普埃尔塔、罗德里格斯·萨阿与卡马尼奥（2001年12月21日—2002年1月2日）' + U1Z),
        ('R018744', 2002, 2003, F, CT, PRES, '2 January 2002 – 25 May 2003', 'elected by Congress for the rest of the term', '由国会选出以完成余下任期'),
        ('R018745', 2003, 2007, F, CT, PRES, '25 May 2003 – 10 December 2007', '', ''),
        ('R018746', 2007, 2015, F, CT, PRES, '10 December 2007 – 10 December 2015', 're-elected 2011; Boudou acting in October–November 2013', '2011年连任；'
         '2013年10—11月布杜代理'),
        ('R018747', 2015, 2019, F, CT, PRES, '10 December 2015 – 10 December 2019', 'Pinedo (some hours on 10 December 2015) ' + U1, '皮内多'
         '（2015年12月10日数小时）' + U1Z),
        ('R018748', 2019, 2023, F, CT, PRES, '10 December 2019 – 10 December 2023', '', ''),
        ('R018749', 2023, '', F, CT, PRES, '10 December 2023', 'elected in the run-off of 19 November 2023; in office in November 2026 (search, 2026-12-01)',
         '于2023年11月19日决选当选；2026年11月在任（检索，2026-12-01）')]:
    chk(ARG, rid, s, e, act, cert, title, dr, xen, xzh)
for en, zh, s, e, title, dr, xen, xzh in [
        ('Marcos Paz', '马科斯·帕斯', 1865, 1868, PRES, '12 June 1865 – 2 January 1868', 'vice-president, acting while Mitre commanded the allied armies in '
         'the war; died in office', '副总统，米特雷统率盟军作战期间代理；在任去世'),
        ('Ítalo Argentino Luder', '伊塔洛·阿根蒂诺·卢德', 1975, 1975, PRES, '13 September – 16 October 1975', 'provisional president of the Senate, acting '
         'during Isabel Perón\'s sick leave', '参议院临时议长，伊莎贝尔·庇隆病假期间代理'),
        ('Amado Boudou', '阿马多·布杜', 2013, 2013, PRES, '7 October – 18 November 2013', 'vice-president, acting during Cristina Fernández de Kirchner\'s '
         'medical leave (WorldStatesmen; the 20 days of January 2012 ' + U1 + ')', '副总统，克里斯蒂娜·费尔南德斯·德基什内尔病假期间代理（WorldStatesmen；2012年1月之20日'
         + U1Z + '）')]:
    add(ARG, en, zh, s, e, T, CT, title, dr, xen, xzh)

# --- Chile (enwiki "List of presidents of Chile" against WorldStatesmen "Chile")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017226', 1818, 1823, F, CT, SD, '12 February 1818 – 28 January 1823', 'Supreme Director from 16 February 1817 after Chacabuco; abdicated (D10 a)',
         '查卡布科之战后自1817年2月16日起任最高执政官；退位（D10 a）')]:
    chk(CHL, rid, s, e, act, cert, title, dr, xen, xzh)
add(CHL, 'Agustín Eyzaguirre', '阿古斯丁·埃伊萨吉雷', 1823, 1823, F, CT, JUNC, '29 January – 4 April 1823', 'presided over the junta that took over at '
    'O\'Higgins\'s abdication (with Infante and Errázuriz)', '主持奥希金斯退位后接管之执政委员会（与因方特、埃拉苏里斯同任）')
for rid, s, e, act, cert, title, dr, xen, xzh, extra in [
        ('R017227', 1823, 1826, F, CT, SD, '4 April 1823 – 9 July 1826', 'provisional to 21 August 1823; conquered Chiloé (1826)', '至1823年8月21日为临时；'
         '征服奇洛埃（1826年）', {}),
        ('R017228', 1826, 1826, F, CT, PRES, '9 July – 9 September 1826', 'the first president, elected by Congress; resigned', '首任总统，由国会选出；辞职', {}),
        ('R017229', 1826, 1827, T, CT, PRES, '9 September 1826 – 25 January 1827', 'vice-president, acting; resigned', '副总统，代理；辞职', {}),
        ('R017230', 1827, 1827, F, CT, PROV, '25 January – 8 May 1827', 'named by Congress after Campino\'s mutiny; resigned (WorldStatesmen to 6 May)',
         '坎皮诺兵变后由国会任命；辞职（WorldStatesmen作至5月6日）', {}),
        ('R017231', 1827, 1829, F, CT, PRES, '8 May 1827 – 2 November 1829', 'vice-president acting, elected president in 1829; Vicuña acting for him in 1827 '
         'and 16 September – 19 October 1829 (WorldStatesmen); resigned', '副总统代理，1829年当选总统；1827年及1829年9月16日—10月19日由比库尼亚代理（WorldStatesmen）；辞职', {}),
        ('R017232', 1827, 1827, T, CT, PRES, '15 July – 19 October 1827', 'president of the Senate, acting for the incapacitated Pinto (WorldStatesmen)',
         '参议院议长，代理患病之平托（WorldStatesmen）', {}),
        ('R017233', 1829, 1829, T, PB, PRES, '2 November – 7 December 1829', 'president of the Senate; deposed in Santiago on 7 November and restored the next '
         'day, then withdrew to Valparaíso, losing recognition (WorldStatesmen to 17 February 1830); Freire\'s junta of 7 November ' + U1, '参议院议长；'
         '11月7日在圣地亚哥被废、次日复位，其后退往瓦尔帕莱索并渐失承认（WorldStatesmen作至1830年2月17日）；弗雷尔11月7日之执政委员会' + U1Z, {}),
        ('R017234', 1829, 1830, F, CT, JUNC, '24 December 1829 – 18 February 1830', 'president of the Conservative junta of Santiago (D11 a)',
         '圣地亚哥保守派执政委员会主席（D11 a）', {}),
        ('R017235', 1830, 1830, F, CT, PROV, '18 February – 1 April 1830', 'named by the Congress of Plenipotentiaries; resigned', '由全权代表大会任命；辞职', {}),
        ('R017236', 1830, 1831, T, CT, PRES, '1 April 1830 – 8 March 1831', 'provisional vice-president; Lircay (17 April 1830) under his government (WorldStatesmen '
         'to 21 March 1831)', '临时副总统；其任内之利尔凯之战（1830年4月17日）（WorldStatesmen作至1831年3月21日）', {}),
        ('R017237', 1831, 1831, F, CT, PROV, '8 March – 18 September 1831', 'named by Congress', '由国会任命', {}),
        ('R017238', 1831, 1841, F, CT, PRES, '18 September 1831 – 18 September 1841', 'elected 1831 and 1836 (D12 a)', '1831年与1836年当选（D12 a）', {}),
        ('R017239', 1841, 1851, F, CT, PRES, '18 September 1841 – 18 September 1851', 'elected 1841 and 1846', '1841年与1846年当选', {}),
        ('R017240', 1851, 1861, F, CT, PRES, '18 September 1851 – 18 September 1861', 'elected 1851 and 1856; the risings of 1851 and 1859 (Gallo\'s '
         'government at Copiapó, January–April 1859, noted)', '1851年与1856年当选；1851年与1859年起事（加略之科皮亚波政府，1859年1—4月，另注）', {}),
        ('R017241', 1861, 1871, F, CT, PRES, '18 September 1861 – 18 September 1871', 'elected 1861 and 1866', '1861年与1866年当选', {}),
        ('R017242', 1871, 1876, F, CT, PRES, '18 September 1871 – 18 September 1876', '', '', {}),
        ('R017243', 1876, 1881, F, CT, PRES, '18 September 1876 – 18 September 1881', '', '', {}),
        ('R017244', 1881, 1886, F, CT, PRES, '18 September 1881 – 18 September 1886', '', '', {}),
        ('R017245', 1886, 1891, F, CT, PRES, '18 September 1886 – 29 August 1891', 'ruled without Congress\'s budget from 1 January 1891, rival to the junta '
         'at Iquique from April; resigned after Placilla; Baquedano (29–31 August) ' + U1, '自1891年1月1日起无国会预算而施政，4月起与伊基克执政委员会对立；普拉西利亚之战后辞职；'
         '巴克达诺（8月29—31日）' + U1Z, {}),
        ('R017246', 1891, 1896, F, CT, PRES, '14 April 1891 – 18 September 1896', 'president of the Congressional junta at Iquique, rival to Balmaceda until '
         '29 August 1891 (D14 a), then head of the executive and president from 26 December 1891', '伊基克国会执政委员会主席，至1891年8月29日与巴尔马塞达对立（D14 a），'
         '其后为行政首脑，1891年12月26日起任总统', {}),
        ('R017247', 1896, 1901, F, CT, PRES, '18 September 1896 – 12 July 1901', 'died in office', '在任去世', {}),
        ('R017248', 1901, 1906, F, CT, PRES, '18 September 1901 – 18 September 1906', '', '', {}),
        ('R017249', 1906, 1910, F, CT, PRES, '18 September 1906 – 16 August 1910', 'died in office; Fernández Albano (16 August – 6 September) ' + U1,
         '在任去世；费尔南德斯·阿尔巴诺（8月16日—9月6日）' + U1Z, {}),
        ('R017250', 1910, 1910, T, CT, PRES, '6 September – 23 December 1910', 'minister of justice acting as vice-president', '司法部长以副总统身份代理', {}),
        ('R017251', 1910, 1915, F, CT, PRES, '23 December 1910 – 23 December 1915', '', '', {}),
        ('R017252', 1915, 1920, F, CT, PRES, '23 December 1915 – 23 December 1920', '', '', {}),
        ('R017253', 1920, 1924, F, CT, PRES, '23 December 1920 – 11 September 1924', 'first time; left the country after the sabre rattling (WorldStatesmen to 9 '
         'September)', '第一次；“军刀之声”后出国（WorldStatesmen作至9月9日）', {}),
        ('R017254', 1924, 1925, F, CT, JUNM, '11 September 1924 – 23 January 1925', 'deposed by the officers of January 1925; Dartnell (23–27 January) ' + U1
         + ' (D15 a)', '为1925年1月军官所废；达特内尔（1月23—27日）' + U1Z + '（D15 a）', {}),
        ('R017255', 1925, 1925, F, CT, JUNC, '27 January – 20 March 1925', 'president of the junta that recalled Alessandri (enwiki to 12 March)',
         '召回亚历山德里之执政委员会主席（英文维基作至3月12日）', {}),
        ('R017256', 1925, 1925, F, CT, PRES, '20 March – 1 October 1925', 'second time; the constitution of 1925; resigned (enwiki from 12 March)', '第二次；'
         '1925年宪法；辞职（英文维基作3月12日起）', {}),
        ('R017257', 1925, 1925, T, CT, PRES, '1 October – 23 December 1925', 'minister of the interior acting as vice-president', '内政部长以副总统身份代理', {}),
        ('R017258', 1925, 1927, F, CT, PRES, '23 December 1925 – 10 May 1927', 'resigned under Ibáñez\'s pressure', '于伊瓦涅斯施压下辞职', {}),
        ('R017259', 1927, 1931, F, CT, PRES, '10 May 1927 – 26 July 1931', 'minister of the interior acting as vice-president (from 7 April for the absent '
         'Figueroa, WorldStatesmen), elected unopposed 22 May and president from 21 July 1927; resigned; Opaso (26–27 July) and Montero (27 July – 20 '
         'August) ' + U1 + ' (D15 a)', '内政部长以副总统身份代理（WorldStatesmen作4月7日起代理缺席之菲格罗亚），5月22日无对手当选，1927年7月21日起任总统；辞职；'
         '奥帕索（7月26—27日）与蒙特罗（7月27日—8月20日）' + U1Z + '（D15 a）', {}),
        ('R017261', 1931, 1931, T, CT, PRES, '20 August – 15 November 1931', 'minister of the interior acting as vice-president', '内政部长以副总统身份代理', {}),
        ('R017262', 1931, 1932, F, CT, PRES, '15 November 1931 – 4 June 1932', 'acting to 4 December, then elected; overthrown by the Socialist Republic; '
         'Puga\'s junta (4–16 June) ' + U1, '至12月4日为代理，其后当选；为社会主义共和国推翻；普加之军政府（6月4—16日）' + U1Z, {}),
        ('R017263', 1932, 1932, F, CT, JUNC, '16 June – 13 September 1932', 'president of the junta of the Socialist Republic, provisional president from 8 '
         'July; Blanche (13 September – 2 October) ' + U1, '社会主义共和国执政委员会主席，7月8日起任临时总统；布兰切（9月13日—10月2日）' + U1Z, {}),
        ('R017264', 1932, 1932, T, CT, PRES, '2 October – 24 December 1932', 'president of the Supreme Court acting as vice-president; held the election',
         '最高法院院长以副总统身份代理；主持选举', {}),
        ('R017265', 1932, 1938, F, CT, PRES, '24 December 1932 – 24 December 1938', 'third time', '第三次', {}),
        ('R017266', 1938, 1941, F, CT, PRES, '24 December 1938 – 25 November 1941', 'the Popular Front; died in office', '人民阵线；在任去世', {}),
        ('R017267', 1941, 1942, T, CT, PRES, '25 November 1941 – 2 April 1942', 'minister of the interior acting as vice-president', '内政部长以副总统身份代理', {}),
        ('R017268', 1942, 1946, F, CT, PRES, '2 April 1942 – 27 June 1946', 'on leave from 17 January 1946; died in office', '1946年1月17日起休假；在任去世', {}),
        ('R017269', 1946, 1946, T, CT, PRES, '17 January – 17 October 1946', 'minister of the interior acting for Ríos and, from 27 June, as vice-president '
         '(WorldStatesmen); Merino (3–13 August) and Iribarren (17 October – 3 November) ' + U1, '内政部长代理里奥斯，6月27日起以副总统身份代理（WorldStatesmen）；'
         '梅里诺（8月3—13日）与伊里瓦伦（10月17日—11月3日）' + U1Z, {}),
        ('R017270', 1946, 1952, F, CT, PRES, '3 November 1946 – 3 November 1952', '', '', {}),
        ('R017271', 1952, 1958, F, CT, PRES, '3 November 1952 – 3 November 1958', 'second time', '第二次', {}),
        ('R017272', 1958, 1964, F, CT, PRES, '3 November 1958 – 3 November 1964', '', '', {}),
        ('R017273', 1964, 1970, F, CT, PRES, '3 November 1964 – 3 November 1970', '', '', {}),
        ('R017274', 1970, 1973, F, CT, PRES, '3 November 1970 – 11 September 1973', 'died in the coup', '死于政变', {}),
        ('R017275', 1973, 1974, F, CT, JUNM, '11 September 1973 – 27 June 1974', 'president of the Government Junta of the four commanders (D16 a)',
         '四军种司令政府军政府主席（D16 a）', {}),
        ('R017276', 1974, 1990, F, CT, PRES, '27 June 1974 – 11 March 1990', 'Supreme Chief of the Nation, president from 17 December 1974; confirmed by the '
         'constitution of 1980; lost the plebiscite of 1988 (D16 a)', '国家最高首领，1974年12月17日起任总统；经1980年宪法确认；于1988年公民投票落败（D16 a）', {}),
        ('R017277', 1990, 1994, F, CT, PRES, '11 March 1990 – 11 March 1994', '', '', {}),
        ('R017278', 1994, 2000, F, CT, PRES, '11 March 1994 – 11 March 2000', '', '', {}),
        ('R017279', 2000, 2006, F, CT, PRES, '11 March 2000 – 11 March 2006', '', '', {}),
        ('R017280', 2006, 2010, F, CT, PRES, '11 March 2006 – 11 March 2010', 'first time', '第一次', {}),
        ('R017281', 2010, 2014, F, CT, PRES, '11 March 2010 – 11 March 2014', 'first time', '第一次', {}),
        ('R017282', 2014, 2018, F, CT, PRES, '11 March 2014 – 11 March 2018', 'second time', '第二次', {}),
        ('R017283', 2018, 2022, F, CT, PRES, '11 March 2018 – 11 March 2022', 'second time', '第二次', {}),
        ('R017284', 2022, 2026, F, CT, PRES, '11 March 2022 – 11 March 2026', '', '', {}),
        ('R017285', 2026, '', F, CT, PRES, '11 March 2026', 'elected in the run-off of 14 December 2025; in office in November 2026 (search, 2026-12-01)',
         '于2025年12月14日决选当选；2026年11月在任（检索，2026-12-01）', {})]:
    chk(CHL, rid, s, e, act, cert, title, dr, xen, xzh, **extra)
drop(CHL, 'R017260', 'Montero acted as vice-president 27 July – 20 August 1931 (24 days): under a month, not entered (W1); his second government '
     '(15 November 1931 – 4 June 1932) is R017262')
add(CHL, 'Aníbal Zañartu', '阿尼瓦尔·萨尼亚尔图', 1901, 1901, T, CT, PRES, '12 July – 18 September 1901', 'minister of the interior acting as vice-president '
    'after Errázuriz Echaurren\'s death', '埃拉苏里斯·埃乔伦去世后内政部长以副总统身份代理')

# --- new polities
add(FLG, 'José Gervasio Artigas', '何塞·赫瓦西奥·阿蒂加斯', 1815, 1820, F, PB, PROT, '29 June 1815 – 5 September 1820', 'Protector of the Free Peoples, '
    'confirmed by the Congress of Oriente (29 June 1815) and master of Montevideo from February 1815; crossed into Paraguay after his defeat by Ramírez',
    '自由人民保护人，经东方大会确认（1815年6月29日），1815年2月起掌握蒙得维的亚；为拉米雷斯所败后进入巴拉圭', role='head_of_state', ep=CA)
for en, zh, s, e, dr, xen, xzh, sp, ep, cert in [
        ('Juan Calfucurá', '胡安·卡尔富库拉', 1841, 1873, '1841 – 4 June 1873', 'general of the confederation (WorldStatesmen "Toqui" from 1835), at '
         'Chilihué; colonel of the Argentine army by Rosas\'s grant (1841); died after San Carlos', '联盟之“将军”（WorldStatesmen作1835年起之“托基”），驻奇利韦；'
         '受罗萨斯授予阿根廷陆军上校（1841年）；圣卡洛斯之战后去世', CA, XA, PB),
        ('Manuel Namuncurá', '曼努埃尔·纳蒙库拉', 1873, 1879, '4 June 1873 – 1879', 'son of Calfucurá, chosen by the caciques; led the raid of 1875; '
         'surrendered at Fort Toro in 1884 (the nominal end)', '卡尔富库拉之子，由诸酋长推举；领导1875年大袭击；1884年于托罗堡投降（名义终止）', XA, CA, PB)]:
    add(SGR, en, zh, s, e, F, cert, PCH, dr, xen, xzh, role='monarch', sp=sp, ep=ep)
for en, zh, s, e, dr, xen, xzh, sp, ep, cert in [
        ('Painé', '派内', 1836, 1844, '1836 – 1844', 'Painé Guor, principal cacique at Leuvucó (WorldStatesmen; about 1834 in enwiki "Ranquel")',
         '派内·瓜尔，莱武库首席酋长（WorldStatesmen；英文维基“Ranquel”作约1834年）', CA, CA, PB),
        ('Calbán', '卡尔班', 1844, 1858, '1844 – 1858', 'son of Painé (WorldStatesmen "Galvan"); made the treaty of 1854', '派内之子（WorldStatesmen作“Galvan”）；'
         '订立1854年条约', CA, CA, PB),
        ('Mariano Rosas', '马里亚诺·罗萨斯', 1858, 1877, '1858 – 18 August 1877', 'Panguitruz Guor, son of Painé, raised as a captive by Juan Manuel de Rosas; '
         'made the treaties of 1865, 1870 and 1872 and received Mansilla (1870)', '潘吉特鲁斯·瓜尔，派内之子，曾为胡安·曼努埃尔·德罗萨斯所俘并抚养；订立1865、1870与1872年条约，'
         '并接待曼西利亚（1870年）', CA, XA, CT),
        ('Epumer Rosas', '埃普默·罗萨斯', 1877, 1878, '18 August 1877 – 1878', 'brother of Mariano Rosas; made the treaty of 1878; captured by Racedo\'s column '
         '(WorldStatesmen to 1879)', '马里亚诺·罗萨斯之弟；订立1878年条约；为拉塞多纵队俘获（WorldStatesmen作至1879年）', XA, CA, PB)]:
    add(RQL, en, zh, s, e, F, cert, PCH, dr, xen, xzh, role='monarch', sp=sp, ep=ep)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {UPR: (1816, 1831, XA, XA), ACF: (1831, 1853, XA, XA), SBA: (1852, 1861, XA, XA), ARG: (1853, '', XA, ''), CHL: (1818, '', XA, ''),
         FLG: (1815, 1820, XA, XA), SGR: (1841, 1879, XA, XA), RQL: (1836, 1879, CA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None):
    s0, e0, sp0, ep0 = SPANS[pid_]
    s1 = s0 if s is None else s
    e1 = e0 if e is None else e
    A(pid_, attr, val, role, s1, e1, nen, nzh, cert=cert, sp=sp0 if str(s1) == str(s0) else '', ep=ep0 if str(e1) == str(e0) else '')
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
for pid_ in OLD + (FLG,):
    AS(pid_, 'language', 'lang.spanish', 'official', 'Spanish, the language of government', '西班牙语，政府之语言', CT)
for pid_ in (SGR, RQL):
    AS(pid_, 'language', 'lang.mapudungun', 'official', 'Mapudungun, the language of the toldos, the parliaments and the caciques\' secretaries\' interpreters '
       '(Spanish in the letters and treaties)', '马普切语，营地、议会与酋长秘书之通译所用语言（书信与条约用西班牙语）', PB)
    AS(pid_, 'religion', 'rel.mapuche_religion', 'official', 'Mapuche religion (Calfucurá\'s blue stone; the ngillatun); Franciscan missions among the Ranquel '
       'from the 1870s', '马普切宗教（卡尔富库拉之蓝石；恩吉亚屯祭典）；1870年代起方济各会在兰克尔人中传教', PB)
AS(SGR, 'ethnic_group', 'eth.mapuche', 'ruling', 'Mapuche from Araucanía, with the Boroanos, Pampas and Tehuelche groups of the confederation',
   '来自阿劳卡尼亚之马普切人，及联盟中之博罗亚诺、潘帕与特维尔切诸群体', PB)
AS(RQL, 'ethnic_group', 'eth.ranquel', 'ruling', 'The Ranquel (Rankülche) of the Mamül Mapu', '马穆尔马普之兰克尔人（兰丘切人）', CT)
for pid_ in (UPR, ACF, SBA, FLG):
    AS(pid_, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state in the statutes, regulations and constitutions of the time',
       '天主教，当时诸章程、条例与宪法所定之国家宗教', CT)
AS(ARG, 'religion', 'rel.catholicism', 'predominant', 'Catholicism: the federal government "supports" Catholic worship (constitution of 1853, article 2) and '
   'the president had to be Catholic until 1994, but it is not the state religion (enwiki "Religion in Argentina")', '天主教：联邦政府“支持”天主教崇拜（1853年宪法第2条），'
   '至1994年总统须为天主教徒，然非国教（英文维基“Religion in Argentina”）', CT, e=1990)
AS(ARG, 'religion', 'rel.catholicism', 'majority', 'Catholics 62.9% in the survey of 2019 (WorldStatesmen; estimates for 2020 "as low as 62" percent, enwiki)',
   '2019年调查天主教徒62.9%（WorldStatesmen；英文维基作2020年估计“低至62”%）', CT, s=1990)
AS(ARG, 'religion', 'rel.protestantism', 'minor', 'Protestants "gaining ground since the 1980s": about 9% in 2008 (enwiki) and Evangelicals 15.3% in 2019 '
   '(WorldStatesmen)', '新教徒“自1980年代起增长”：2008年约9%（英文维基），2019年福音派15.3%（WorldStatesmen）', PB, s=1990)
AS(CHL, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state until the constitution of 1925 "established the separation of '
   'church and state"', '天主教，为国家宗教，至1925年宪法“确立政教分离”', CT, e=1925)
AS(CHL, 'religion', 'rel.catholicism', 'majority', 'Catholics the majority after the separation; 53.7% of those aged 15 and over in the census of 2024 (enwiki '
   '"Religion in Chile")', '政教分离后天主教徒仍占多数；2024年人口普查十五岁以上者中53.7%（英文维基“Religion in Chile”）', CT, s=1925)
AS(CHL, 'religion', 'rel.protestantism', 'minor', 'Protestants, mostly Pentecostal and evangelical, 25.2% of those aged 15 and over in the census of 2024',
   '新教徒，多为五旬节派与福音派，2024年人口普查十五岁以上者中25.2%', CT, s=1990)
AS(CHL, 'ethnic_group', 'eth.indigena', 'small', 'Indigenous people about 5% in the census of 2002 (780,000; enwiki "Religion in Chile"), mostly Mapuche; '
   'prevalence only (S70 D9)', '2002年人口普查原住民约5%（780,000；英文维基“Religion in Chile”），多为马普切人；仅为占比（S70 D9）', CT, s=2002)
for pid_ in (UPR, ACF, SBA):
    AS(pid_, 'capital', 'place.buenos_aires', 'seat', 'Buenos Aires, the seat of the Directory, of the Congress of 1824–1827 and of the governor in charge of '
       'the foreign relations' if pid_ != SBA else 'Buenos Aires', '布宜诺斯艾利斯，督政府、1824—1827年国会及受托外交之省长所在地' if pid_ != SBA else '布宜诺斯艾利斯', CT)
AS(ARG, 'capital', 'place.parana', 'seat', 'Paraná, capital of the Confederation while Buenos Aires stood apart', '巴拉那，布宜诺斯艾利斯分立期间之邦联首都', CT, e=1861)
AS(ARG, 'capital', 'place.buenos_aires', 'seat', 'Buenos Aires, the seat of the national government from 1861 and the federal capital from 1880', '布宜诺斯艾利斯，'
   '1861年起为全国政府所在地，1880年起为联邦首都', CT, s=1861)
AS(CHL, 'capital', 'place.santiago', 'seat', 'Santiago (the Congress at Valparaíso since 1990)', '圣地亚哥（1990年起国会驻瓦尔帕莱索）', CT)
AS(FLG, 'capital', 'place.purificacion', 'seat', 'Purificación on the Hervidero, Artigas\'s headquarters (1815–1818); the League had no fixed capital',
   '埃尔维德罗河畔之普里菲卡西翁，阿蒂加斯之大本营（1815—1818年）；同盟无固定首都', PB, e=1818)
AS(SGR, 'capital', 'place.salinas_grandes', 'seat', 'Chilihué at Salinas Grandes, Calfucurá\'s toldería', '萨利纳斯格兰德斯之奇利韦，卡尔富库拉之营地', CT)
GT(UPR, [(1816, 1820, 'gov.rep.presidential', PB, 'A Supreme Director chosen by the Congress under the Provisional Regulation of 1817 and the constitution of '
          '1819 (D3 a)', '依1817年《临时条例》与1819年宪法由国会选出之最高执政官（D3 a）'),
         (1820, 1826, 'gov.rep', PB, 'A league of self-governing provinces without a national executive; the Governor of Buenos Aires in charge of the '
          'foreign relations (D4 a)', '无全国行政之自治诸省联盟；由布宜诺斯艾利斯省长主持外交（D4 a）'),
         (1826, 1827, 'gov.rep.presidential', CT, 'A president elected by the Congress', '由国会选出之总统'),
         (1827, 1831, 'gov.rep', PB, 'The provinces again without a national executive; the governors of Buenos Aires entrusted with the foreign relations (D4 a)',
          '诸省再度无全国行政；布宜诺斯艾利斯省长受托外交（D4 a）')])
GT(ACF, [(1831, 1835, 'gov.rep', PB, 'A league under the Federal Pact, with the Governor of Buenos Aires in charge of the foreign relations and war (D4 a)',
          '《联邦条约》下之联盟，由布宜诺斯艾利斯省长主持外交与战争（D4 a）'),
         (1835, 1852, 'gov.personalist', CT, 'Rosas with the sum of public power, renewed by plebiscite (D5 a)', '握全部公共权力并经公民投票延续之罗萨斯（D5 a）'),
         (1852, 1853, 'gov.provisional', CT, 'Urquiza as Provisional Director under the San Nicolás Agreement', '依《圣尼古拉斯协定》任临时执政之乌尔基萨')])
GT(SBA, [(1852, 1861, 'gov.rep.presidential', PB, 'A governor elected by the legislature under the constitution of 1854', '依1854年宪法由议会选出之省长')])
GT(ARG, [(1853, 1861, 'gov.rep.presidential', CT, 'The constitution of 1853: a president chosen by electors for six years', '1853年宪法：由选举人选出、任期六年之总统'),
         (1861, 1862, 'gov.provisional', CT, 'Mitre in charge of the national executive by delegation of the provinces (D6 a)', '受诸省委托主持全国行政之米特雷（D6 a）'),
         (1862, 1880, 'gov.rep.presidential', CT, 'Presidents chosen by electors under the constitution of 1853–1860', '依1853—1860年宪法由选举人选出之总统'),
         (1880, 1916, 'gov.rep.presidential', CT, 'Presidents of the National Autonomist Party chosen in restricted and managed elections', '于有限且受操控之选举中选出之'
          '国家自治党总统'),
         (1916, 1930, 'gov.rep.presidential', CT, 'Presidents elected under the Sáenz Peña law (secret and compulsory male suffrage)', '依萨恩斯·培尼亚法（秘密与强制男性选举）'
          '当选之总统'),
         (1930, 1932, 'gov.military', CT, 'Uriburu\'s provisional government after the coup', '政变后乌里布鲁之临时政府'),
         (1932, 1943, 'gov.auth', PB, 'The Concordancia\'s governments elected by "patriotic fraud" (D7 a)', '借“爱国舞弊”当选之“协和”政府（D7 a）'),
         (1943, 1946, 'gov.military', CT, 'The military presidents of the Revolution of \'43', '四三年革命之军人总统'),
         (1946, 1955, 'gov.auth', PB, 'Perón, elected in 1946 and 1951, with the press, the opposition and the courts curbed (D8 a)', '庇隆，1946年与1951年当选，'
          '压制报刊、反对派与法院（D8 a）'),
         (1955, 1958, 'gov.military', CT, 'The provisional presidents of the Revolución Libertadora', '解放革命之临时总统'),
         (1958, 1966, 'gov.rep.presidential', PB, 'Elected presidents with Peronism proscribed; Guido under military tutelage noted (D9 a)', '庇隆主义遭禁下之民选总统；'
          '吉多受军方监护另注（D9 a）'),
         (1966, 1973, 'gov.military', CT, 'Presidents named by the commanders of the Argentine Revolution', '阿根廷革命之司令所任命之总统'),
         (1973, 1976, 'gov.rep.presidential', CT, 'Elected Peronist presidents and their constitutional successors', '民选庇隆派总统及其宪法继任者'),
         (1976, 1983, 'gov.military', CT, 'The junta of the three commanders and the presidents it named', '三军司令军政府及其任命之总统'),
         (1983, '', 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1853 as reformed in 1994', '依1853年宪法（1994年修订）之民选总统')])
GT(CHL, [(1818, 1823, 'gov.personalist', PB, 'O\'Higgins\'s directorship under the provisional constitutions of 1818 and 1822 (D10 a)', '依1818年与1822年临时宪法之'
          '奥希金斯督政（D10 a）'),
         (1823, 1829, 'gov.rep.presidential', PB, 'Freire\'s directorship, then presidents and vice-presidents chosen by Congress or electors (D11 a)', '弗雷尔之督政，'
          '其后为国会或选举人选出之总统与副总统（D11 a）'),
         (1829, 1831, 'gov.provisional', CT, 'The civil war: Vicuña\'s government, the Conservative junta and the provisional presidents (D11 a)', '内战：比库尼亚之政府、'
          '保守派执政委员会与临时总统（D11 a）'),
         (1831, 1861, 'gov.rep.presidential', PB, 'Presidents elected for two terms under the constitution of 1833, with managed elections and emergency powers '
          '(D12 a)', '依1833年宪法连任两届之总统，选举受操控并握紧急权力（D12 a）'),
         (1861, 1891, 'gov.rep.presidential', CT, 'Liberal presidents; one term from 1871', '自由派总统；1871年起限一届'),
         (1891, 1924, 'gov.rep.presidential', PB, 'Presidents elected by indirect suffrage, with ministries dependent on the congressional majorities (D13 a)',
          '由间接选举产生之总统，内阁依赖国会多数（D13 a）'),
         (1924, 1925, 'gov.military', CT, 'The military juntas of 1924–1925 (D15 a)', '1924—1925年军政府（D15 a）'),
         (1925, 1927, 'gov.rep.presidential', CT, 'Alessandri and Figueroa under the constitution of 1925', '依1925年宪法之亚历山德里与菲格罗亚'),
         (1927, 1931, 'gov.personalist', PB, 'Ibáñez\'s rule by decree (D15 a)', '伊瓦涅斯以法令统治（D15 a）'),
         (1931, 1932, 'gov.provisional', CT, 'Vice-presidents, juntas and the Socialist Republic (D15 a)', '副总统、执政委员会与社会主义共和国（D15 a）'),
         (1932, 1973, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1925', '依1925年宪法之民选总统'),
         (1973, 1990, 'gov.military', CT, 'The Government Junta of the four commanders, with Pinochet as its president and head of state (D16 a)', '四军种司令组成之政府军政府，'
          '皮诺切特任其主席与国家元首（D16 a）'),
         (1990, '', 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1980 as amended', '依1980年宪法（经修正）之民选总统')])
GT(FLG, [(1815, 1820, 'gov.rep', PB, 'A league of provinces under the Protector, with their own governors and the Congress of Oriente', '保护人领导下之诸省同盟，'
          '各有省长，并有东方大会')])
GT(SGR, [(1841, 1879, 'gov.confed.tribal', PB, 'Calfucurá and Namuncurá as generals over the caciques of the confederation', '卡尔富库拉与纳蒙库拉以“将军”统辖联盟诸酋长')])
GT(RQL, [(1836, 1879, 'gov.confed.tribal', PB, 'The principal cacique of Leuvucó over the capitanejos, with the parliaments of the caciques', '莱武库首席酋长统辖小酋长，'
          '并有酋长议会')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (UPR, 'official', 'United Provinces in South America', '南美洲联合省', 1816, 1820, 'Provincias Unidas en Sud América, the style of the declaration of '
         'independence (WorldStatesmen)', 'Provincias Unidas en Sud América，独立宣言所用国号（WorldStatesmen）'),
        (ACF, 'official', 'Argentine Confederation', '阿根廷邦联', 1831, 1853, 'Confederación Argentina', 'Confederación Argentina'),
        (CHL, 'official', 'State of Chile', '智利国', 1818, 1826, 'Estado de Chile, until the style República de Chile (14 July 1826, WorldStatesmen)',
         'Estado de Chile，至1826年7月14日改称República de Chile（WorldStatesmen）'),
        (SGR, 'historiographic', 'Indigenous Confederation of Calfucurá', '卡尔富库拉之原住民联盟', 1841, 1879, '"Confederación Indígena del cacique '
         'Calfucurá", the name in Argentine historiography (de Jong)', '“卡尔富库拉酋长之原住民联盟”，阿根廷史学中之称谓（德容）')]:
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
IPA = lambda y, a, b: (f'interpolated for {y} between the estimates of {a} and {b} for the present Argentine territory (enwiki "Demographics of Argentina")',
                       f'据英文维基“Demographics of Argentina”{a}年与{b}年对今阿根廷境域之估计内插之{y}年数据')
IPC = lambda y, a, b: (f'interpolated for {y} between the censuses of {a} and {b}', f'据{a}年与{b}年人口普查内插之{y}年数据')
CEN = lambda y, n, src: (f'census of {y}, {n} ({src})', f'{y}年人口普查，{n}（{src}）')
UNA = lambda y, n: (f'UN estimate for {y}, {n} thousand (enwiki "Demographics of Argentina")', f'联合国{y}年估计{n}千（英文维基“Demographics of Argentina”）')
UNC = lambda y, n: (f'UN estimate for {y}, {n} thousand (enwiki "Demographics of Chile")', f'联合国{y}年估计{n}千（英文维基“Demographics of Chile”）')
RP1, RP2, RP3 = CL('Río de la Plata', 1815, 1819, 905299), CL('Río de la Plata', 1822, 1827, 1410485), CL('Río de la Plata', 1828, 1833, 1412550)
AC1, AC2, AC3 = CL('Argentine Confederation', 1834, 1835, 1412738), CL('Argentine Confederation', 1840, 1845, 1465133), CL('Argentine Confederation', 1846, 1852, 1464841)
AR = {y: CL('Argentine Republic', *y) for y in [(1853, 1856, 1357479), (1861, 1864, 1598670), (1870, 1879, 1715280), (1885, 1904, 2792642), (1905, 1935, 2792074),
                                                (1936, 1986, 2791809), (1987, 2024, 2791809)]}
AR[(1853, 1856, 1357479)] = (CL('Argentine Confederation', 1853, 1856, 1357479)[0] + ': the Confederation without Buenos Aires',
                             CL('Argentine Confederation', 1853, 1856, 1357479)[1] + '：不含布宜诺斯艾利斯之邦联')
CH = {y: CL('Republic of Chile', *y) for y in [(1820, 1821, 247191), (1822, 1827, 293908), (1828, 1833, 304738), (1834, 1865, 304736), (1885, 1904, 732309),
                                              (1905, 1923, 817885), (1924, 1925, 816916), (1926, 1928, 809985), (1929, 1938, 802641), (1939, 1972, 803611),
                                              (1973, 1989, 802641), (1991, 2024, 803611)]}
MEAS = {
    UPR: [M(905.299, 1817, 'gis', PB, *RP1, 0.58, 1817, 'estimate', DP, 'rough: about 680,000 interpolated for 1817 for the present Argentine territory '
            'between 609,200 (1809) and 766,400 (1825) (enwiki "Demographics of Argentina"), less about 100,000 in the provinces of the Federal League',
            '粗略：据英文维基“Demographics of Argentina”1809年609,200与1825年766,400内插今阿根廷境域1817年约680,000，减去联邦同盟诸省约100,000'),
          M(1410.485, 1825, 'gis', PB, *RP2, 0.766, 1825, 'estimate', PB, 'estimate for 1825 for the present Argentine territory, 766,400 (enwiki "Demographics '
            'of Argentina")', '今阿根廷境域1825年估计766,400（英文维基“Demographics of Argentina”）'),
          M(1410.485, 1826, 'gis', PB, *RP2, 0.778, 1826, 'estimate', PB, *IPA(1826, 1825, 1839)),
          M(1412.55, 1830, 'gis', PB, *RP3, 0.824, 1830, 'estimate', PB, *IPA(1830, 1825, 1839))],
    ACF: [M(1412.738, 1834, 'gis', PB, *AC1, 0.869, 1834, 'estimate', PB, *IPA(1834, 1825, 1839)),
          M(1465.133, 1840, 'gis', PB, *AC2, 0.926, 1839, 'estimate', PB, 'estimate for 1839 for the present Argentine territory, 926,300 (enwiki '
            '"Demographics of Argentina")', '今阿根廷境域1839年估计926,300（英文维基“Demographics of Argentina”）'),
          M(1464.841, 1852, 'gis', PB, *AC3, 1.196, 1852, 'estimate', DP, 'interpolated for 1852 between the estimates of 1839 and 1857 for the present '
            'Argentine territory (enwiki "Demographics of Argentina"); Buenos Aires seceded in September', '据英文维基“Demographics of Argentina”1839年与1857年对今阿根廷'
            '境域之估计内插之1852年数据；布宜诺斯艾利斯于9月分离')],
    SBA: [M(242.543, 1857, 'gis', PB, *CL('State of Buenos Aires', 1857, 1860, 242543), 0.248, 1855, 'census', PB, 'census of 17 October 1855, 248,498, of '
            'whom 71,438 in the city (enwiki "State of Buenos Aires")', '1855年10月17日人口普查248,498，其中城内71,438（英文维基“State of Buenos Aires”）')],
    ARG: [M(1357.479, 1855, 'gis', PB, *AR[(1853, 1856, 1357479)], 1.05, 1857, 'estimate', DP, 'rough: 1,299,600 for the present Argentine territory in 1857 '
            '(enwiki), less about 250,000 in the State of Buenos Aires', '粗略：今阿根廷境域1857年1,299,600（英文维基），减去布宜诺斯艾利斯国约250,000'),
          M(1598.67, 1862, 'gis', PB, *AR[(1861, 1864, 1598670)], 1.54, 1862, 'estimate', PB, 'interpolated for 1862 between the estimate of 1857 (1,299,600) '
            'and the census of 1869', '据1857年估计（1,299,600）与1869年人口普查内插之1862年数据'),
          M(1715.28, 1870, 'gis', PB, *AR[(1870, 1879, 1715280)], 1.877, 1869, 'census', CT, *CEN(1869, '1,877,490', 'Province of Santa Fe, "Censos '
            'históricos"; enwiki "Argentina census"')),
          M(2792.642, 1895, 'gis', PB, *AR[(1885, 1904, 2792642)], 4.045, 1895, 'census', CT, *CEN(1895, '4,044,911', 'enwiki "Argentina census"')),
          M(2792.074, 1920, 'gis', PB, *AR[(1905, 1935, 2792074)], 9.34, 1920, 'estimate', PB, *IPC(1920, 1914, 1947)),
          M(2792.074, 1931, 'gis', PB, *AR[(1905, 1935, 2792074)], 12.01, 1931, 'estimate', PB, *IPC(1931, 1914, 1947)),
          M(2791.809, 1940, 'gis', CT, *AR[(1936, 1986, 2791809)], 14.19, 1940, 'estimate', PB, *IPC(1940, 1914, 1947)),
          M(2791.809, 1945, 'gis', CT, *AR[(1936, 1986, 2791809)], 15.41, 1945, 'estimate', PB, *IPC(1945, 1914, 1947)),
          M(2791.809, 1947, 'gis', CT, *AR[(1936, 1986, 2791809)], 15.894, 1947, 'census', CT, *CEN(1947, '15,893,827', 'INDEC, Ministerio del Interior')),
          M(2791.809, 1956, 'gis', CT, *AR[(1936, 1986, 2791809)], 18.928, 1955, 'published', PB, *UNA(1955, '18,928')),
          M(2791.809, 1960, 'gis', CT, *AR[(1936, 1986, 2791809)], 20.014, 1960, 'census', CT, *CEN(1960, '20,013,793', 'INDEC, Ministerio del Interior')),
          M(2791.809, 1970, 'gis', CT, *AR[(1936, 1986, 2791809)], 23.364, 1970, 'census', CT, *CEN(1970, '23,364,431', 'INDEC, Ministerio del Interior')),
          M(2791.809, 1975, 'gis', CT, *AR[(1936, 1986, 2791809)], 26.049, 1975, 'published', PB, *UNA(1975, '26,049')),
          M(2791.809, 1980, 'gis', CT, *AR[(1936, 1986, 2791809)], 27.947, 1980, 'census', CT, *CEN(1980, '27,947,446', 'INDEC, Ministerio del Interior')),
          M(2791.809, 2022, 'gis', CT, *AR[(1987, 2024, 2791809)], 46.045, 2022, 'census', CT, *CEN(2022, '46,044,703', 'INDEC; enwiki "Argentina census"'))],
    CHL: [M(247.191, 1820, 'gis', PB, *CH[(1820, 1821, 247191)], 0.883, 1820, 'estimate', PB, 'interpolated for 1820 between the count of 1813 (823,685, INE) '
            'and the census of 1835 (1,010,332, INE)', '据1813年统计（823,685，国家统计局）与1835年人口普查（1,010,332，国家统计局）内插之1820年数据'),
          M(293.908, 1825, 'gis', PB, *CH[(1822, 1827, 293908)], 0.926, 1825, 'estimate', PB, *IPC(1825, 1813, 1835)),
          M(304.738, 1830, 'gis', PB, *CH[(1828, 1833, 304738)], 0.968, 1830, 'estimate', PB, *IPC(1830, 1813, 1835)),
          M(304.736, 1843, 'gis', PB, *CH[(1834, 1865, 304736)], 1.084, 1843, 'census', PB, *CEN(1843, '1,083,801', 'INE; Memoria Chilena')),
          M(732.309, 1885, 'gis', PB, *CH[(1885, 1904, 732309)], 2.507, 1885, 'census', PB, *CEN(1885, '2,507,005', 'INE')),
          M(817.885, 1907, 'gis', PB, *CH[(1905, 1923, 817885)], 3.231, 1907, 'census', CT, *CEN(1907, '3,231,022', 'Memoria Chilena; INE')),
          M(816.916, 1924, 'gis', PB, *CH[(1924, 1925, 816916)], 3.947, 1924, 'estimate', PB, *IPC(1924, 1920, 1930)),
          M(809.985, 1926, 'gis', PB, *CH[(1926, 1928, 809985)], 4.061, 1926, 'estimate', PB, *IPC(1926, 1920, 1930)),
          M(802.641, 1930, 'gis', PB, *CH[(1929, 1938, 802641)], 4.287, 1930, 'census', CT, *CEN(1930, '4,287,445', 'Memoria Chilena; INE')),
          M(802.641, 1932, 'gis', PB, *CH[(1929, 1938, 802641)], 4.435, 1932, 'estimate', PB, *IPC(1932, 1930, 1940)),
          M(803.611, 1960, 'gis', CT, *CH[(1939, 1972, 803611)], 7.374, 1960, 'census', CT, *CEN(1960, '7,374,115', 'INE')),
          M(802.641, 1980, 'gis', CT, *CH[(1973, 1989, 802641)], 11.234, 1980, 'published', PB, *UNC(1980, '11,234')),
          M(803.611, 2020, 'gis', CT, *CH[(1991, 2024, 803611)], 19.116, 2020, 'published', PB, *UNC(2020, '19,116'))],
    FLG: [M(604.581, 1816, 'gis', PB, *CL('Federal League', 1815, 1819, 604581), 0.16, 1816, 'estimate', DP, 'rough: the Eastern Province (some 60,000; '
            '74,000 in 1829), Entre Ríos, Corrientes, Santa Fe and Misiones, and Córdoba for 1815–1816', '粗略：东岸省（约60,000；1829年74,000）、恩特雷里奥斯、科连特斯、'
            '圣菲与米西奥内斯，及1815—1816年之科尔多瓦')],
    SGR: [M(100, 1860, 'estimate', DP, 'rough: the central Pampas between Salinas Grandes, Carhué and the Río Colorado (no Cliopatria layer)', '粗略：萨利纳斯格兰德斯、'
            '卡尔韦与科罗拉多河之间之潘帕中部（无Cliopatria图层）', 0.02, 1872, 'estimate', DP, 'rough: Calfucurá led "6,000 followers" in 1872 (enwiki), '
            'warriors with their families', '粗略：卡尔富库拉1872年率“6,000名追随者”（英文维基），连同其家眷')],
    RQL: [M(60, 1870, 'estimate', DP, 'rough: the Mamül Mapu of northern La Pampa and southern San Luis and Córdoba (no Cliopatria layer)', '粗略：拉潘帕北部及圣路易斯、'
            '科尔多瓦南部之马穆尔马普（无Cliopatria图层）', 0.006, 1870, 'estimate', DP, 'rough order of magnitude for the tolderías of Leuvucó in Mansilla\'s '
            'time; no count found', '曼西利亚时代莱武库诸营地之粗略量级；未见统计')]}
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
SA, SC, SF, SP_ = SRC[ARG], SRC[CHL], SRC[FLG], PSRC
# existing events linked
d.link_event('E07693', UPR, 'party', '', source=SA)          # Cisplatine War (1825–1828)
d.link_event('E07810', ACF, 'party', '', source=SA)          # War of the Confederation (1836–1839)
d.link_event('E07810', CHL, 'party', '', source=SC)
d.link_event('E07935', ACF, 'party', '', source=SA)          # Uruguayan Civil War (1839–1851)
d.link_event('E07702', ARG, 'party', '', source=SA)          # Paraguayan War (1864–1870)
d.link_event('E07817', CHL, 'party', '', source=SC)          # Chincha Islands War (1864–1866)
d.link_event('E07820', CHL, 'party', '', source=SC)          # War of the Pacific (1879–1884)
# the United Provinces and the Federal League
ev('Argentine War of Independence', '阿根廷独立战争', 'evt.war', 1810, 1818, [(UPR, 'party', ''), (CAS, 'party', '')],
   'From the May Revolution to the campaigns of the Army of the North, the Army of the Andes and Maipú (1818), against the royalists of Montevideo, Upper Peru '
   'and Chile.', '自五月革命至北方军与安第斯军之战役及迈普之战（1818年），对抗蒙得维的亚、上秘鲁与智利之保王派。', SA, wikidata='Q617409')
ev('Argentine Declaration of Independence', '阿根廷独立宣言', 'evt.independence', 1816, 1816, [(UPR, 'party', ST_), (CAS, 'affected', '')],
   'The Congress of Tucumán declared the United Provinces in South America independent on 9 July 1816.', '图库曼国会于1816年7月9日宣布南美洲联合省独立。', SA, wikidata='Q3248484')
ev('Crossing of the Andes', '翻越安第斯山', 'evt.invasion', 1817, 1817, [(UPR, 'party', ''), (CAS, 'party', '')],
   'San Martín\'s Army of the Andes crossed into Chile in January–February 1817 and won at Chacabuco (12 February 1817).', '圣马丁之安第斯军于1817年1—2月越山入智利，'
   '并于查卡布科获胜（1817年2月12日）。', SA, wikidata='Q968126')
ev('Argentine Constitution of 1819', '1819年阿根廷宪法', 'evt.constitution', 1819, 1819, [(UPR, 'party', '')],
   'The centralist constitution of 22 April 1819, rejected by the Litoral provinces.', '1819年4月22日之集权宪法，为沿河诸省所拒。', SA, wikidata='Q4789386')
ev('Congress of Oriente', '东方大会', 'evt.congress', 1815, 1815, [(FLG, 'party', ST_)],
   'The deputies of the Eastern Province, Entre Ríos, Corrientes, Santa Fe, Misiones and Córdoba met Artigas at Arroyo de la China (29 June 1815).',
   '东岸省、恩特雷里奥斯、科连特斯、圣菲、米西奥内斯与科尔多瓦之代表于阿罗约德拉奇纳与阿蒂加斯会商（1815年6月29日）。', SF)
ev('Portuguese conquest of the Banda Oriental', '葡萄牙征服东岸', 'evt.invasion', 1816, 1820, [(FLG, 'party', ''), (POR, 'party', '')],
   'Lecor\'s Luso-Brazilian army invaded in August 1816, took Montevideo (20 January 1817) and beat Artigas at Tacuarembó (22 January 1820).',
   '莱科尔之葡巴军于1816年8月入侵，攻取蒙得维的亚（1817年1月20日），并于塔夸伦博击败阿蒂加斯（1820年1月22日）。', SF, wikidata='Q2356791')
ev('Battle of Cepeda (1820)', '塞佩达之战（1820年）', 'evt.battle', 1820, 1820, [(UPR, 'party', PH_), (FLG, 'party', '')],
   'López and Ramírez beat the Directory\'s army under Rondeau (1 February 1820); the national government dissolved.', '洛佩斯与拉米雷斯击败隆多率领之督政府军'
   '（1820年2月1日）；全国政府解体。', SA, wikidata='Q1851266')
ev('Treaty of Pilar', '皮拉尔条约', 'evt.treaty', 1820, 1820, [(UPR, 'party', ''), (FLG, 'affected', EN_)],
   'Buenos Aires, Santa Fe and Entre Ríos made peace on federal lines (23 February 1820), against Artigas\'s orders.', '布宜诺斯艾利斯、圣菲与恩特雷里奥斯依联邦原则议和'
   '（1820年2月23日），违背阿蒂加斯之命令。', SA, wikidata='Q1519697')
ev('Quadrilateral Treaty', '四边条约', 'evt.treaty', 1822, 1822, [(UPR, 'party', '')],
   'Buenos Aires, Santa Fe, Entre Ríos and Corrientes made an alliance (25 January 1822).', '布宜诺斯艾利斯、圣菲、恩特雷里奥斯与科连特斯结盟（1822年1月25日）。', SA,
   wikidata='Q7268408')
ev('Election of Rivadavia', '里瓦达维亚当选', 'evt.election', 1826, 1826, [(UPR, 'party', PH_)],
   'The General Constituent Congress elected Bernardino Rivadavia president of the United Provinces (7–8 February 1826).', '制宪大会选举贝尔纳迪诺·里瓦达维亚为联合省总统'
   '（1826年2月7—8日）。', SA)
ev('Argentine Constitution of 1826', '1826年阿根廷宪法', 'evt.constitution', 1826, 1826, [(UPR, 'party', '')],
   'The unitary constitution of 24 December 1826, rejected by the provinces.', '1826年12月24日之单一制宪法，为诸省所拒。', SA, wikidata='Q5784579')
ev('Dorrego takes office in Buenos Aires', '多雷戈就任布宜诺斯艾利斯省长', 'evt.succession', 1827, 1827, [(UPR, 'party', PH_)],
   'After Rivadavia\'s resignation and the dissolution of the Congress, Dorrego became governor of Buenos Aires (August 1827) and the provinces entrusted '
   'him with the foreign relations.', '里瓦达维亚辞职与国会解散后，多雷戈任布宜诺斯艾利斯省长（1827年8月），诸省委托其主持外交。', SA)
ev('Lavalle\'s coup of 1828', '1828年拉瓦列政变', 'evt.coup', 1828, 1828, [(UPR, 'party', '')],
   'General Lavalle overthrew Dorrego (1 December 1828) and had him shot at Navarro (13 December).', '拉瓦列将军推翻多雷戈（1828年12月1日），并于纳瓦罗将其枪决'
   '（12月13日）。', SA)
ev('Unitarian League', '统一派同盟', 'evt.civil_war', 1830, 1831, [(UPR, 'party', ''), (ACF, 'party', '')],
   'General Paz\'s League of the Interior of nine provinces (1830), broken when Paz was captured (May 1831).', '帕斯将军之九省内陆同盟（1830年），帕斯被俘（1831年5月）后瓦解。',
   SA, wikidata='Q3832218')
ev('Federal Pact', '联邦条约', 'evt.treaty', 1831, 1831, [(UPR, 'party', EN_), (ACF, 'party', ST_)],
   'Buenos Aires, Santa Fe and Entre Ríos signed the Federal Pact (4 January 1831), which the other provinces joined: the Argentine Confederation.',
   '布宜诺斯艾利斯、圣菲与恩特雷里奥斯签订《联邦条约》（1831年1月4日），他省相继加入：阿根廷邦联。', SA, wikidata='Q3888700')
# the Argentine Confederation and the State of Buenos Aires
ev('Desert Campaign (1833–1834)', '荒漠征伐（1833—1834年）', 'evt.invasion', 1833, 1834, [(ACF, 'party', '')],
   'Rosas\'s campaign against the peoples of the Pampas south of Buenos Aires, Córdoba and Mendoza.', '罗萨斯对布宜诺斯艾利斯、科尔多瓦与门多萨以南潘帕诸民族之战役。', SA,
   wikidata='Q5452877')
ev('Revolution of the Restorers', '复辟者革命', 'evt.revolt', 1833, 1833, [(ACF, 'party', '')],
   'Rosas\'s partisans forced Governor Balcarce out of Buenos Aires (October–November 1833).', '罗萨斯之支持者迫使巴尔卡塞省长离开布宜诺斯艾利斯（1833年10—11月）。', SA,
   wikidata='Q7318720')
ev('Rosas given the sum of public power', '罗萨斯受全部公共权力', 'evt.reform', 1835, 1835, [(ACF, 'party', PH_)],
   'The legislature of Buenos Aires elected Rosas governor with the sum of public power (7 March 1835), confirmed by plebiscite; he took office on 13 April.',
   '布宜诺斯艾利斯议会选举罗萨斯为握全部公共权力之省长（1835年3月7日），经公民投票确认；4月13日就职。', SA)
ev('French blockade of the Río de la Plata', '法国封锁拉普拉塔河', 'evt.siege', 1838, 1840, [(ACF, 'party', ''), ('P00972', 'party', '')],
   'The French navy blockaded Buenos Aires from March 1838 until the Mackau–Arana treaty (October 1840).', '法国海军自1838年3月封锁布宜诺斯艾利斯，至马考—阿拉纳条约'
   '（1840年10月）止。', SA, wikidata='Q5502007')
ev('Anglo-French blockade of the Río de la Plata', '英法封锁拉普拉塔河', 'evt.siege', 1845, 1850, [(ACF, 'party', ''), (GBR, 'party', '')],
   'Britain and France blockaded Buenos Aires (1845–1850) in the Uruguayan Civil War; Vuelta de Obligado (20 November 1845).', '英法于乌拉圭内战中封锁布宜诺斯艾利斯'
   '（1845—1850年）；奥夫利加多湾之战（1845年11月20日）。', SA, wikidata='Q3944738')
ev('Battle of Caseros', '卡塞罗斯之战', 'evt.battle', 1852, 1852, [(ACF, 'party', PH_), (BRE, 'party', ''), (URY, 'party', '')],
   'Urquiza\'s Grand Army, with Brazil and Uruguay, defeated Rosas (3 February 1852).', '乌尔基萨之大军联合巴西与乌拉圭击败罗萨斯（1852年2月3日）。', SA, wikidata='Q616931')
ev('San Nicolás Agreement', '圣尼古拉斯协定', 'evt.treaty', 1852, 1852, [(ACF, 'party', '')],
   'The governors made Urquiza Provisional Director and called a constituent congress (31 May 1852).', '诸省长推举乌尔基萨为临时执政并召集制宪大会（1852年5月31日）。', SA,
   wikidata='Q7415018')
ev('Revolution of 11 September 1852', '1852年9月11日革命', 'evt.revolt', 1852, 1852, [(SBA, 'party', ST_), (ACF, 'affected', '')],
   'Buenos Aires rose against Urquiza and withdrew from the Confederation.', '布宜诺斯艾利斯起事反对乌尔基萨并退出邦联。', SA, wikidata='Q9068534')
ev('Argentine Constitution of 1853', '1853年阿根廷宪法', 'evt.constitution', 1853, 1853, [(ACF, 'party', EN_), (ARG, 'party', ST_)],
   'Adopted by the Constituent Congress of Santa Fe (1 May 1853) and promulgated by Urquiza (25 May 1853); reformed 1860, 1866, 1898, 1957 and 1994.',
   '圣菲制宪大会通过（1853年5月1日），乌尔基萨颁布（1853年5月25日）；1860、1866、1898、1957与1994年修订。', SA, wikidata='Q951582')
ev('Constitution of the State of Buenos Aires', '布宜诺斯艾利斯国宪法', 'evt.constitution', 1854, 1854, [(SBA, 'party', '')],
   'The constitution of 12 April 1854 made Buenos Aires a state with its own legislature and governor.', '1854年4月12日宪法使布宜诺斯艾利斯成为拥有本国议会与省长之国家。', SA)
ev('Battle of Cepeda (1859)', '塞佩达之战（1859年）', 'evt.battle', 1859, 1859, [(ARG, 'party', ''), (SBA, 'party', '')],
   'Urquiza beat Mitre\'s Buenos Aires army (23 October 1859).', '乌尔基萨击败米特雷之布宜诺斯艾利斯军（1859年10月23日）。', SA, wikidata='Q76914')
ev('Pact of San José de Flores', '圣何塞德弗洛雷斯条约', 'evt.treaty', 1859, 1859, [(ARG, 'party', ''), (SBA, 'party', '')],
   'Buenos Aires agreed to rejoin the Confederation after a review of the constitution (11 November 1859).', '布宜诺斯艾利斯同意于修订宪法后重返邦联（1859年11月11日）。',
   SA, wikidata='Q2840138')
ev('Battle of Pavón', '帕翁之战', 'evt.battle', 1861, 1861, [(ARG, 'party', PH_), (SBA, 'party', EN_)],
   'Mitre\'s Buenos Aires army held the field against Urquiza (17 September 1861); the national government dissolved in December.', '米特雷之布宜诺斯艾利斯军对乌尔基萨'
   '占据战场（1861年9月17日）；全国政府于12月解体。', SA, wikidata='Q832683')
# the Argentine Republic
ev('Inauguration of Mitre', '米特雷就职', 'evt.succession', 1862, 1862, [(ARG, 'party', PH_)],
   'Mitre, elected by the electors of all fourteen provinces, took office as president of the united republic (12 October 1862).', '米特雷由全部十四省之选举人选出，'
   '就任统一共和国总统（1862年10月12日）。', SA)
ev('Conquest of the Desert', '征服荒漠', 'evt.invasion', 1878, 1885, [(ARG, 'party', ''), (SGR, 'affected', EN_), (RQL, 'affected', EN_)],
   'The campaigns of Alsina\'s ditch and Roca\'s columns (1878–1879) and the Patagonian campaigns to the surrender of the last chiefs (1884–1885).',
   '阿尔西纳壕沟与罗卡诸纵队之战役（1878—1879年），及巴塔哥尼亚战役至末代酋长投降（1884—1885年）。', SA, wikidata='Q1348983')
ev('Inauguration of Roca', '罗卡就职', 'evt.succession', 1880, 1880, [(ARG, 'party', PH_)],
   'After the defeat of Buenos Aires in the war of June 1880 and the federalization of the city, Roca took office (12 October 1880).', '1880年6月战争中布宜诺斯艾利斯战败、'
   '该市联邦化之后，罗卡就职（1880年10月12日）。', SA)
ev('Revolution of the Park', '公园革命', 'evt.revolt', 1890, 1890, [(ARG, 'party', '')],
   'The Civic Union\'s rising in Buenos Aires (26–29 July 1890) failed but forced Juárez Celman out.', '公民联盟于布宜诺斯艾利斯起事（1890年7月26—29日）失败，然迫使胡亚雷斯·塞尔曼下台。',
   SA, wikidata='Q3294643')
ev('Sáenz Peña Law', '萨恩斯·培尼亚法', 'evt.reform', 1912, 1912, [(ARG, 'party', '')],
   'Universal, secret and compulsory male suffrage (law 8871 of 10 February 1912).', '普遍、秘密、强制之男性选举权（1912年2月10日第8871号法）。', SA, wikidata='Q2558418')
ev('Election of Yrigoyen', '伊里戈延当选', 'evt.election', 1916, 1916, [(ARG, 'party', PH_)],
   'The first presidential election under the Sáenz Peña law (2 April 1916) brought the Radical Civic Union to power.', '依萨恩斯·培尼亚法之首次总统选举（1916年4月2日）'
   '使激进公民联盟执政。', SA)
ev('1930 Argentine coup d\'état', '1930年阿根廷政变', 'evt.coup', 1930, 1930, [(ARG, 'party', PH_)],
   'General Uriburu overthrew Yrigoyen (6 September 1930).', '乌里布鲁将军推翻伊里戈延（1930年9月6日）。', SA, wikidata='Q4402025')
ev('Inauguration of Justo', '胡斯托就职', 'evt.succession', 1932, 1932, [(ARG, 'party', PH_)],
   'Justo, elected in November 1931 with the Radicals barred, took office (20 February 1932).', '胡斯托于激进党被禁之1931年11月选举中当选，就职（1932年2月20日）。', SA)
ev('1943 Argentine Revolution', '1943年阿根廷革命', 'evt.coup', 1943, 1943, [(ARG, 'party', PH_)],
   'The army overthrew Castillo (4 June 1943).', '军队推翻卡斯蒂略（1943年6月4日）。', SA, wikidata='Q4565209')
ev('Election of Perón', '庇隆当选', 'evt.election', 1946, 1946, [(ARG, 'party', PH_)],
   'Perón won the presidential election of 24 February 1946 and took office on 4 June.', '庇隆赢得1946年2月24日总统选举，6月4日就职。', SA)
ev('Argentine Constitution of 1949', '1949年阿根廷宪法', 'evt.constitution', 1949, 1949, [(ARG, 'party', '')],
   'Perón\'s constitution with social rights and immediate re-election, repealed in 1956.', '庇隆之宪法，载社会权利并许连任，1956年废除。', SA, wikidata='Q4789388')
ev('Revolución Libertadora', '解放革命', 'evt.coup', 1955, 1955, [(ARG, 'party', PH_)],
   'The armed forces overthrew Perón (16–21 September 1955).', '武装部队推翻庇隆（1955年9月16—21日）。', SA, wikidata='Q3042919')
ev('Inauguration of Frondizi', '弗朗迪西就职', 'evt.succession', 1958, 1958, [(ARG, 'party', PH_)],
   'Frondizi, elected in February 1958 with Peronist votes, took office (1 May 1958).', '弗朗迪西借庇隆派选票于1958年2月当选，就职（1958年5月1日）。', SA)
ev('Overthrow of Frondizi', '推翻弗朗迪西', 'evt.coup', 1962, 1962, [(ARG, 'party', '')],
   'The military removed Frondizi after the Peronist victories of March 1962; Guido succeeded under their tutelage (29 March 1962).', '1962年3月庇隆派胜选后军方撤换弗朗迪西；'
   '吉多在其监护下继任（1962年3月29日）。', SA)
ev('1966 Argentine coup d\'état', '1966年阿根廷政变', 'evt.coup', 1966, 1966, [(ARG, 'party', PH_)],
   'The commanders overthrew Illia (28 June 1966) and named Onganía: the Argentine Revolution.', '三军司令推翻伊利亚（1966年6月28日）并任命翁加尼亚：阿根廷革命。', SA)
ev('Cordobazo', '科尔多瓦暴动', 'evt.revolt', 1969, 1969, [(ARG, 'party', '')],
   'The workers\' and students\' rising in Córdoba (29–30 May 1969).', '科尔多瓦工人与学生之起事（1969年5月29—30日）。', SA, wikidata='Q2504044')
ev('Inauguration of Cámpora', '坎波拉就职', 'evt.succession', 1973, 1973, [(ARG, 'party', PH_)],
   'Cámpora, elected for the Peronist front in March 1973, took office (25 May 1973).', '坎波拉代表庇隆派阵线于1973年3月当选，就职（1973年5月25日）。', SA)
ev('1976 Argentine coup d\'état', '1976年阿根廷政变', 'evt.coup', 1976, 1976, [(ARG, 'party', PH_)],
   'The junta of Videla, Massera and Agosti overthrew Isabel Perón (24 March 1976).', '魏地拉、马塞拉与阿戈斯蒂之军政府推翻伊莎贝尔·庇隆（1976年3月24日）。', SA,
   wikidata='Q1048750')
ev('Dirty War', '肮脏战争', 'evt.mass_atrocity', 1974, 1983, [(ARG, 'party', '')],
   'State terrorism against the left and the guerrillas: tens of thousands disappeared (the CONADEP documented 8,961; human rights groups estimate up to '
   '30,000).', '针对左翼与游击队之国家恐怖：数以万计之人失踪（国家失踪人员委员会记录8,961人；人权团体估计多达30,000人）。', SA, wikidata='Q75984')
ev('Falklands War', '马岛战争', 'evt.war', 1982, 1982, [(ARG, 'party', ''), (GBR, 'party', '')],
   'Argentina occupied the Falklands (2 April 1982) and surrendered to the British task force (14 June 1982).', '阿根廷占领福克兰群岛（1982年4月2日），向英国特遣舰队投降'
   '（1982年6月14日）。', SA, wikidata='Q48249')
ev('1983 Argentine general election', '1983年阿根廷大选', 'evt.election', 1983, 1983, [(ARG, 'party', PH_)],
   'Alfonsín won the election of 30 October 1983 and took office on 10 December.', '阿方辛赢得1983年10月30日选举，12月10日就职。', SA, wikidata='Q16062345')
ev('1994 amendment of the Constitution of Argentina', '1994年阿根廷修宪', 'evt.constitution', 1994, 1994, [(ARG, 'party', '')],
   'Four-year terms with one re-election, direct election, the chief of the cabinet of ministers.', '四年任期得连任一次，直接选举，设内阁首席部长。', SA, wikidata='Q4589827')
ev('December 2001 riots in Argentina', '2001年12月阿根廷骚乱', 'evt.economic_crisis', 2001, 2002, [(ARG, 'party', '')],
   'The corralito, riots and De la Rúa\'s resignation; five presidents in two weeks; the default and the end of convertibility (January 2002).',
   '“小围栏”、骚乱与德拉鲁阿辞职；两周内五位总统；债务违约与货币局制度终结（2002年1月）。', SA, wikidata='Q5115965')
ev('2023 Argentine general election', '2023年阿根廷大选', 'evt.election', 2023, 2023, [(ARG, 'party', '')],
   'Javier Milei won the run-off of 19 November 2023.', '哈维尔·米莱赢得2023年11月19日决选。', SA, wikidata='Q83975277')
# Chile
ev('Chilean War of Independence', '智利独立战争', 'evt.war', 1810, 1826, [(CHL, 'party', ''), (CAS, 'party', '')],
   'From the junta of 1810 through the Patria Vieja, the Reconquest and the Army of the Andes to the conquest of Chiloé (January 1826).', '自1810年执政委员会，经旧祖国时期、'
   '再征服与安第斯军，至征服奇洛埃（1826年1月）。', SC, wikidata='Q1072889')
ev('Chilean Declaration of Independence', '智利独立宣言', 'evt.independence', 1818, 1818, [(CHL, 'party', ST_), (CAS, 'affected', '')],
   'The act of independence dated 1 January 1818 was proclaimed on 12 February 1818.', '署1818年1月1日之独立法案于1818年2月12日公布。', SC, wikidata='Q1657253')
ev('Battle of Maipú', '迈普之战', 'evt.battle', 1818, 1818, [(CHL, 'party', ''), (UPR, 'party', ''), (CAS, 'party', '')],
   'San Martín\'s Chilean and Argentine army destroyed Osorio\'s royalist army (5 April 1818).', '圣马丁之智利与阿根廷军歼灭奥索里奥之保王军（1818年4月5日）。', SC,
   wikidata='Q1073849')
ev('Abdication of O\'Higgins', '奥希金斯退位', 'evt.succession', 1823, 1823, [(CHL, 'party', PH_)],
   'Facing Freire\'s rising and the cabildo of Santiago, O\'Higgins abdicated (28 January 1823).', '面对弗雷尔起事与圣地亚哥市政会，奥希金斯退位（1823年1月28日）。', SC)
ev('Chilean Civil War of 1829–1830', '1829—1830年智利内战', 'evt.civil_war', 1829, 1830, [(CHL, 'party', PH_)],
   'The Conservatives (pelucones) and their allies rose against the Liberal government after the election of 1829 and won at Lircay.', '1829年选举后保守派（“假发派”）'
   '及其盟友起事反对自由派政府，于利尔凯获胜。', SC, wikidata='Q5098735')
ev('Battle of Lircay', '利尔凯之战', 'evt.battle', 1830, 1830, [(CHL, 'party', '')],
   'Prieto\'s Conservative army beat Freire (17 April 1830).', '普列托之保守派军队击败弗雷尔（1830年4月17日）。', SC, wikidata='Q2890782')
ev('Inauguration of Prieto', '普列托就职', 'evt.succession', 1831, 1831, [(CHL, 'party', PH_)],
   'José Joaquín Prieto, elected in 1831, took office (18 September 1831).', '何塞·华金·普列托于1831年当选，就职（1831年9月18日）。', SC)
ev('Chilean Constitution of 1833', '1833年智利宪法', 'evt.constitution', 1833, 1833, [(CHL, 'party', '')],
   'Portales\'s constitution of 25 May 1833: a strong president with two terms of five years; in force until 1925.', '波塔莱斯之1833年5月25日宪法：强势总统，连任两届、每届五年；'
   '施行至1925年。', SC, wikidata='Q5098739')
ev('1851 Chilean revolution', '1851年智利革命', 'evt.revolt', 1851, 1851, [(CHL, 'party', '')],
   'The Liberal risings against Montt\'s election, beaten at Loncomilla (8 December 1851).', '反对蒙特当选之自由派起事，于隆科米利亚败北（1851年12月8日）。', SC, wikidata='Q4554827')
ev('1859 Chilean revolution', '1859年智利革命', 'evt.revolt', 1859, 1859, [(CHL, 'party', '')],
   'Pedro León Gallo\'s rising at Copiapó, beaten at Cerro Grande (29 April 1859).', '佩德罗·莱昂·加略于科皮亚波起事，于塞罗格兰德败北（1859年4月29日）。', SC,
   wikidata='Q17086661')
ev('Inauguration of Pérez', '佩雷斯就职', 'evt.succession', 1861, 1861, [(CHL, 'party', PH_)],
   'José Joaquín Pérez took office (18 September 1861) and governed with the Liberal–Conservative fusion.', '何塞·华金·佩雷斯就职（1861年9月18日），与自由—保守联合派共治。', SC)
ev('Occupation of Araucanía', '占领阿劳卡尼亚', 'evt.invasion', 1861, 1883, [(CHL, 'party', '')],
   'Chile advanced from the Biobío to the Toltén and Villarrica (1 January 1883), with the Mapuche rising of 1881.', '智利自比奥比奥河推进至托尔滕河与比亚里卡（1883年1月1日），'
   '其间马普切人于1881年起事。', SC, wikidata='Q2422135')
ev('Chilean Civil War of 1891', '1891年智利内战', 'evt.civil_war', 1891, 1891, [(CHL, 'party', PH_)],
   'Congress and the navy against Balmaceda (January–August 1891); the junta at Iquique won at Concón and Placilla (August 1891).', '国会与海军对抗巴尔马塞达（1891年1—8月）；'
   '伊基克执政委员会于孔孔与普拉西利亚获胜（1891年8月）。', SC, wikidata='Q2704441')
ev('Ruido de sables', '军刀之声', 'evt.coup', 1924, 1924, [(CHL, 'party', PH_)],
   'Young officers rattled their sabres in the Senate (3 September 1924); Alessandri left and a military junta took over (11 September).', '青年军官于参议院中敲响军刀'
   '（1924年9月3日）；亚历山德里离去，军政府接管（9月11日）。', SC, wikidata='Q7396050')
ev('Chilean Constitution of 1925', '1925年智利宪法', 'evt.constitution', 1925, 1925, [(CHL, 'party', PH_)],
   'Approved by plebiscite (30 August 1925) after Alessandri\'s return: a presidential regime and the separation of Church and state.', '亚历山德里复归后经公投通过'
   '（1925年8月30日）：总统制与政教分离。', SC, wikidata='Q2995236')
ev('Ibáñez takes power', '伊瓦涅斯掌权', 'evt.succession', 1927, 1927, [(CHL, 'party', PH_)],
   'Figueroa resigned (10 May 1927) and Colonel Ibáñez, acting as vice-president, was elected unopposed (22 May 1927).', '菲格罗亚辞职（1927年5月10日），以副总统身份代理之伊瓦涅斯上校'
   '无对手当选（1927年5月22日）。', SC)
ev('Fall of Ibáñez', '伊瓦涅斯下台', 'evt.revolt', 1931, 1931, [(CHL, 'party', PH_)],
   'Strikes and protests in the Depression forced Ibáñez to resign (26 July 1931).', '大萧条中之罢工与抗议迫使伊瓦涅斯辞职（1931年7月26日）。', SC)
ev('Socialist Republic of Chile', '智利社会主义共和国', 'evt.coup', 1932, 1932, [(CHL, 'party', '')],
   'The coup of 4 June 1932 proclaimed a Socialist Republic, which lasted until September 1932.', '1932年6月4日政变宣布社会主义共和国，延续至1932年9月。', SC, wikidata='Q2022804')
ev('Inauguration of Alessandri (1932)', '亚历山德里就职（1932年）', 'evt.succession', 1932, 1932, [(CHL, 'party', PH_)],
   'Arturo Alessandri, elected in October 1932, took office for the third time (24 December 1932).', '阿图罗·亚历山德里于1932年10月当选，第三次就职（1932年12月24日）。', SC)
ev('1973 Chilean coup d\'état', '1973年智利政变', 'evt.coup', 1973, 1973, [(CHL, 'party', PH_)],
   'The armed forces overthrew Allende (11 September 1973).', '武装部队推翻阿连德（1973年9月11日）。', SC, wikidata='Q856670')
ev('Chilean Constitution of 1980', '1980年智利宪法', 'evt.constitution', 1980, 1980, [(CHL, 'party', '')],
   'The military regime\'s constitution, approved by plebiscite (11 September 1980), amended from 1989.', '军政权之宪法，经公投通过（1980年9月11日），1989年起修正。', SC,
   wikidata='Q1784770')
ev('1988 Chilean presidential referendum', '1988年智利总统公投', 'evt.election', 1988, 1988, [(CHL, 'party', '')],
   'Voters rejected Pinochet\'s new term (5 October 1988, "No" 56%).', '选民否决皮诺切特之新任期（1988年10月5日，“否”56%）。', SC, wikidata='Q3454843')
ev('Inauguration of Aylwin', '艾尔文就职', 'evt.succession', 1990, 1990, [(CHL, 'party', PH_)],
   'Patricio Aylwin, elected in December 1989, took office (11 March 1990).', '帕特里西奥·艾尔文于1989年12月当选，就职（1990年3月11日）。', SC)
ev('Estallido social', '社会爆发', 'evt.revolt', 2019, 2020, [(CHL, 'party', '')],
   'The protests of October 2019 led to the constitutional referendum of 2020.', '2019年10月之抗议导向2020年宪法公投。', SC, wikidata='Q71500435')
ev('2025 Chilean general election', '2025年智利大选', 'evt.election', 2025, 2025, [(CHL, 'party', '')],
   'José Antonio Kast won the run-off of 14 December 2025.', '何塞·安东尼奥·卡斯特赢得2025年12月14日决选。', SC, wikidata='Q114066111')
# the Pampas
ev('Formation of the Confederation of Salinas Grandes', '萨利纳斯格兰德斯联盟之形成', 'evt.unification', 1841, 1841, [(SGR, 'party', ST_)],
   'By the middle of 1841 Calfucurá had united the Pampas groups at Salinas Grandes under him; Rosas made him a colonel (Ratto).', '至1841年年中卡尔富库拉已将萨利纳斯格兰德斯之'
   '潘帕诸群体统一于其下；罗萨斯授其上校衔（拉托）。', SP_)
ev('Battle of San Carlos (1872)', '圣卡洛斯之战（1872年）', 'evt.battle', 1872, 1872, [(SGR, 'party', ''), (ARG, 'party', '')],
   'Rivas\'s army and the allied caciques beat Calfucurá near San Carlos de Bolívar (8 March 1872), after his great raid.', '里瓦斯之军与盟友酋长于圣卡洛斯—德玻利瓦尔附近击败'
   '大袭击后之卡尔富库拉（1872年3月8日）。', SP_)
ev('Succession of Painé at Leuvucó', '派内继位于莱武库', 'evt.succession', 1836, 1836, [(RQL, 'party', ST_)],
   'After Rosas\'s campaign Painé led the Ranquel of Leuvucó, while Yanquetruz\'s line held Poitagüe (WorldStatesmen 1836; enwiki about 1834).',
   '罗萨斯战役后派内领导莱武库之兰克尔人，扬克特鲁斯一系据有波伊塔圭（WorldStatesmen作1836年；英文维基作约1834年）。', SP_, start_precision=CA, certainty=PB)
ev('Ranquel peace treaty of 1872', '1872年兰克尔和约', 'evt.treaty', 1872, 1872, [(RQL, 'party', ''), (ARG, 'party', '')],
   'Mariano Rosas and Baigorrita made peace with the national government after Mansilla\'s mission (1870), against rations and missions.', '曼西利亚出使（1870年）后马里亚诺·罗萨斯与'
   '拜戈里塔与全国政府议和，以换取配给与传教团。', SP_)

# ------------------------------------------------------------------ 9. relations of the added polities
d.add_relation(FLG, UPR, 'merged_into', start=1820, certainty=PB, source=SF, note_en='Santa Fe, Entre Ríos and Corrientes rejoined the United Provinces by the '
               'Treaty of Pilar (1820)', note_zh='圣菲、恩特雷里奥斯与科连特斯依《皮拉尔条约》（1820年）重返联合省')

# ------------------------------------------------------------------ 10. records (exclusions.csv): C034, C035, C036, C019 (D18, D21, D22 a)
XS = []
def X(**k):
    XS.append(d.add_exclusion(**k))
X(name_en='Provincial republics of 1820–1821 (the Republic of Entre Ríos of Ramírez and the Republic of Tucumán of Aráoz)',
  name_zh='1820—1821年之省级共和国（拉米雷斯之恩特雷里奥斯共和国与阿劳斯之图库曼共和国）', start=1820, end=1821, start_precision=XA, end_precision=XA,
  region_id=REG, outcome='i1', related_polity_id=UPR, source=X2(W, ARW, WSA),
  reason_en='Tested under R4 a in B6 (S345 C034; D18 a): after Cepeda, Francisco Ramírez styled himself Supreme Chief of the Republic of Entre Ríos (29 '
            'September 1820 – his death, 10 July 1821; Corrientes and Misiones held) and Bernabé Aráoz Supreme President of the Republic of Tucumán (6 '
            'September 1820 – 28 August 1821, with Catamarca and Santiago del Estero). Neither claimed a state of its own: Ramírez wrote as "Governor of '
            'Entre Ríos ... Supreme Chief of the Republic of Entre Ríos, to the compatriots of Buenos Aires", "a provincial governor within the same nation", '
            'and the Republic of Tucumán "remained a political unit within the United Provinces" (enwiki; WorldStatesmen "Argentine Provinces"). Under the '
            'S322 R5 a note a government that claims only to be a unit of the state it seeks to restore or join is not a polity (i1, with the United '
            'Provinces, P00955). Under D18 b the record would be deferred to the Stage 3 close (S351)',
  reason_zh='于B6依R4 a检验（S345 C034；D18 a）：塞佩达之战后，弗朗西斯科·拉米雷斯自称恩特雷里奥斯共和国最高首领（1820年9月29日—其死于1821年7月10日；据有科连特斯与米西奥内斯），'
            '贝尔纳韦·阿劳斯自称图库曼共和国最高总统（1820年9月6日—1821年8月28日，含卡塔马卡与圣地亚哥—德尔埃斯特罗）。二者皆未主张自成一国：拉米雷斯以“恩特雷里奥斯省长……恩特雷里奥斯'
            '共和国最高首领，致布宜诺斯艾利斯同胞”署名，“同一国家内之省长”；图库曼共和国“仍为联合省内之一政治单位”（英文维基；WorldStatesmen“Argentine Provinces”）。依S322 R5 a，仅自称其欲'
            '恢复或加入之国家之单位之政府不构成政体（i1，归入联合省，P00955）。依D18 b，该记录将推迟至第三阶段收尾（S351）')
X(name_en='Provinces of the Río de la Plata in the United Provinces and the Argentine Confederation (1820–1853)', name_zh='拉普拉塔联合省与阿根廷邦联中之诸省（1820—1853年）',
  start=1820, end=1853, start_precision=XA, end_precision=XA, region_id=REG, outcome='i5_v3', related_polity_id=ACF, source=X2(W, ARW, WSA, XIN),
  reason_en='Recorded under R4 a (S345 C035; standards v1.64: the provinces of the independence unions are members; D22). After Cepeda the provinces — '
            'Buenos Aires, Córdoba, Santa Fe, Entre Ríos, Corrientes, Mendoza, San Juan, San Luis, Salta, Jujuy (from 1834), Tucumán, Santiago del Estero, '
            'Catamarca (from 1821) and La Rioja — governed themselves under governors and constitutions of their own and made some twenty pacts among '
            'themselves, but delegated their foreign relations and war to Buenos Aires (the Quadrilateral Treaty 1822, the Ley Fundamental 1825, the '
            'Federal Pact 1831), and their wars among themselves, with the Unitarian League of the Interior (1830–1831), were the union\'s civil wars '
            '(I5 v3, the Swiss-canton reading of S230 R4 a; WorldStatesmen "Argentine Provinces 1820–1862"). Members of the United Provinces (P00955) and '
            'of the Argentine Confederation (P00977). Chiaramonte\'s reading of the pacts as treaties of sovereign entities is the R4 b alternative',
  reason_zh='依R4 a记录（S345 C035；标准v1.64：独立联合中之诸省为成员；D22）。塞佩达之战后，诸省——布宜诺斯艾利斯、科尔多瓦、圣菲、恩特雷里奥斯、科连特斯、门多萨、圣胡安、圣路易斯、'
            '萨尔塔、胡胡伊（1834年起）、图库曼、圣地亚哥—德尔埃斯特罗、卡塔马卡（1821年起）与拉里奥哈——各依本省省长与宪法自治，彼此订立约二十项协约，然将外交与战争委托布宜诺斯艾利斯'
            '（1822年《四边条约》、1825年《根本法》、1831年《联邦条约》），其彼此之战争及内陆统一派同盟（1830—1831年）皆为联合之内战（I5 v3，S230 R4 a之瑞士州解读；WorldStatesmen'
            '“Argentine Provinces 1820–1862”）。为联合省（P00955）与阿根廷邦联（P00977）之成员。基亚拉蒙特将协约解为主权实体间条约之解读即R4 b之备选')
X(name_en='Manzanas of Valentín Sayhueque ("Gobernación Indígena de las Manzanas", c. 1860–1885)', name_zh='巴伦丁·赛韦克之曼萨纳斯（“曼萨纳斯原住民政府”，约1860—1885年）',
  start=1860, end=1885, start_precision=CA, end_precision=XA, region_id=REG, outcome='non_polity', related_polity_id=ARG, source=X2(W, PPW, WSA, XIN),
  reason_en='Tested under R2 a in B6 (S345 C036; D21 a). Valentín Sayhueque, son of Chocorí, led the Mapuche-Tehuelche "manzaneros" of the Limay and '
            'Nahuel Huapi, styled his toldos the "Gobernación Indígena de las Manzanas", kept a secretariat and listed the caciques and capitanejos '
            'subordinate to him (letter to the governor of Patagonia, 1880), allied with Argentina for rations until 1880, then resisted until he '
            'surrendered at Junín de los Andes (January 1885). The recent studies read it as "an unfinished project, a pluri-ethnic confederation of '
            'caciques and relatives under the chiefdom of Saygüeque" whose leading caciques Inacayal and Foyel pursued their own policy, and note that '
            'it "se subordinó al gobierno nacional" (Vezub, CONICET): no common ruler over the groups through subordinate chiefs he installed, nor '
            'standing institutions acting for them (I1; R2 a), so it is not a polity. Under D21 b it would be added c. 1860–1885 (S351)',
  reason_zh='于B6依R2 a检验（S345 C036；D21 a）。乔科里之子巴伦丁·赛韦克领导利迈河与纳韦尔瓦皮湖之马普切—特维尔切“曼萨纳人”，自称其营地为“曼萨纳斯原住民政府”，设秘书处，并开列从属于己之'
            '酋长与小酋长（1880年致巴塔哥尼亚总督函），至1880年与阿根廷结盟以换取配给，其后抵抗，至1885年1月于胡宁—德洛斯安第斯投降。近年研究将其解为“一项未完成之计划，赛韦克首领下诸酋长'
            '与亲属之多族群联盟”，其主要酋长伊纳卡亚尔与福耶尔奉行各自之政策，并指出其“从属于全国政府”（韦苏布，阿根廷国家科学技术研究理事会）：无经其任命之下属酋长统辖诸群体之共同统治者，'
            '亦无代表其行事之常设机构（I1；R2 a），故非政体。依D21 b，将以约1860—1885年添加（S351）')
X(name_en='Mapuche of Araucanía between the Biobío and the Toltén (1641–1883)', name_zh='比奥比奥河与托尔滕河之间阿劳卡尼亚之马普切人（1641—1883年）',
  start=1641, end=1883, start_precision=XA, end_precision=XA, region_id=REG, outcome='non_polity', related_polity_id=CHL, source=X2(W, PPW, WSC, XIN),
  reason_en='Recorded under R2 a (S345 C019; standards v1.64: frontier peoples need a common ruler or standing government; D22). After the rising of 1598 '
            'Spain held the Biobío and treated with the Mapuche in some thirty parlamentos (Quilín 1641, Negrete 1726 and 1793) and Chile at Tapihue '
            '(1825), until the Occupation of Araucanía (1861–1883). The Mapuche lived in lof under their lonko, grouped in rewe and ayllarewe and in war '
            'in the four butalmapu; the toqui was "only a wartime position" (WorldStatesmen "Chile": Araucanía), and the parlamentos were called by the '
            'governors, whose acts record vassalage ("agreed subordination", Machuca-Sierra and Gloël): no common ruler or standing government (I1), '
            'so not a polity. Orélie-Antoine\'s Kingdom of Araucanía and Patagonia (1860–1862) is recorded with the short-lived proclaimed governments '
            '(S345 C021, i3). Under R2 b it would have been added 1641–1883',
  reason_zh='依R2 a记录（S345 C019；标准v1.64：边疆民族须有共同统治者或常设政府；D22）。1598年起事后西班牙据守比奥比奥河，与马普切人举行约三十次议会（1641年基林，1726年与1793年'
            '内格雷特），智利于塔皮韦（1825年），至占领阿劳卡尼亚（1861—1883年）。马普切人居于各自首领（隆科）治下之世系群（洛夫），结为雷韦与艾利亚雷韦，战时分为四大区（布塔尔马普）；托基'
            '“仅为战时职位”（WorldStatesmen“Chile”：Araucanía），议会由总督召集，其文书载有臣属（“议定之从属”，马丘卡—谢拉与格洛埃尔）：无共同统治者或常设政府（I1），故非政体。'
            '奥雷利—安托万之阿劳卡尼亚与巴塔哥尼亚王国（1860—1862年）记入短暂之自封政府（S345 C021，i3）。依R2 b，将以1641—1883年添加')

# ------------------------------------------------------------------ 11. administrations (W10; S345 C013, C041; D23 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Governorate of the Río de la Plata (1536–1776)', name_zh='拉普拉塔总督辖区（1536—1776年）', type='colony', start=1536, end=1776, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='ARG;URY', wikidata='Q521271', source=X2(W, ARW, WSA),
    note_en='W10 (S351; S345 C013): Mendoza\'s Governorate of New Andalusia (2 February 1536), Buenos Aires abandoned in 1541 and refounded by Garay '
            '(1580), the Governorate of the Río de la Plata under the Viceroyalty of Peru (A0807) from 1542, Paraguay split off in 1617 (A0830), the '
            'Audiencia of Buenos Aires 1661–1671; ended when the Viceroyalty of the Río de la Plata was created (1 August 1776). The Governorate of '
            'Tucumán and the Cuyo towns (under Chile to 1776) are within it in this row. Counted with the Crown of Castile.',
    note_zh='W10（S351；S345 C013）：门多萨之新安达卢西亚总督辖区（1536年2月2日），布宜诺斯艾利斯1541年废弃、1580年加拉伊重建，1542年起隶秘鲁总督辖区（A0807）之拉普拉塔总督辖区，'
            '1617年分出巴拉圭（A0830），1661—1671年布宜诺斯艾利斯检审法院；止于拉普拉塔总督辖区设立（1776年8月1日）。图库曼总督辖区与库约诸城（1776年前隶智利）于本行中计入。计入卡斯蒂利亚王国。')
ADM(name_en='Viceroyalty of the Río de la Plata (1776–1810)', name_zh='拉普拉塔总督辖区（1776—1810年）', type='colony', start=1776, end=1810, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='ARG;URY;PRY;BOL', wikidata='Q210551', source=X2(W, ARW, WSA),
    note_en='W10 (S351; S345 C013): separated from Peru on 1 August 1776 with Buenos Aires, Paraguay, Upper Peru and the Banda Oriental (the intendancies '
            'from 1782), the British invasions of 1806–1807; ended by the May Revolution (25 May 1810), whose juntas are the nominal start of the United '
            'Provinces (P00955); Montevideo held out for the king until 1814 (A0831) and Upper Peru until 1825 (A0829). Counted with the Crown of Castile.',
    note_zh='W10（S351；S345 C013）：1776年8月1日自秘鲁分出，辖布宜诺斯艾利斯、巴拉圭、上秘鲁与东岸（1782年起设监政区），1806—1807年英国入侵；止于五月革命（1810年5月25日），'
            '其诸执政委员会为联合省（P00955）之名义起始；蒙得维的亚为国王坚守至1814年（A0831），上秘鲁至1825年（A0829）。计入卡斯蒂利亚王国。')
ADM(name_en='Captaincy General of Chile (1541–1818)', name_zh='智利都督府（1541—1818年）', type='colony', start=1541, end=1818, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='CHL;ARG', wikidata='Q763808', source=X2(W, CLW, WSC),
    note_en='W10 (S351; S345 C013): Valdivia\'s Santiago (12 February 1541), the Kingdom of Chile under the Viceroyalty of Peru (A0807) with the Audiencia of '
            'Santiago (1609) and Cuyo to 1776, the Biobío frontier with the Mapuche (X1548), separated from Peru in 1798; the junta of 18 September 1810 '
            'and the Patria Vieja ruled in Ferdinand VII\'s name (the nominal start of P00959), and the Reconquest restored the royal government (October '
            '1814 – February 1817); ended by the declaration of independence (12 February 1818); Valdivia was taken in 1820 and Chiloé held out to 1826 '
            '(A0836). Counted with the Crown of Castile.',
    note_zh='W10（S351；S345 C013）：瓦尔迪维亚之圣地亚哥（1541年2月12日），隶秘鲁总督辖区（A0807）之智利王国，设圣地亚哥检审法院（1609年），1776年前含库约，与马普切人之比奥比奥边疆（X1548），'
            '1798年自秘鲁分出；1810年9月18日执政委员会与旧祖国时期以斐迪南七世之名施政（P00959之名义起始），再征服恢复王室政府（1814年10月—1817年2月）；止于独立宣言（1818年2月12日）；'
            '瓦尔迪维亚于1820年攻取，奇洛埃坚守至1826年（A0836）。计入卡斯蒂利亚王国。')
ADM(name_en='Spanish Chiloé (1767–1826)', name_zh='西属奇洛埃（1767—1826年）', type='colony', start=1767, end=1826, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='CHL', wikidata='', source=X2(W, CLW, WSC),
    note_en='W10 (S351; S345 C013): the archipelago made a direct dependency of the Viceroyalty of Peru (20 August 1767) and an intendancy (1784), seat San '
            'Carlos de Ancud; the royalist refuge after 1817, which Quintanilla held until the Treaty of Tantauco annexed it to Chile (19 January 1826). '
            'No article of its own. Counted with the Crown of Castile.',
    note_zh='W10（S351；S345 C013）：该群岛于1767年8月20日成为秘鲁总督辖区之直辖属地，1784年设监政区，驻圣卡洛斯—德安库德；1817年后为保王派避难地，金蒂利亚坚守至《坦陶科条约》'
            '将其并入智利（1826年1月19日）。无专条。计入卡斯蒂利亚王国。')
ADM(name_en='French Port Saint-Louis (Falkland Islands, 1764–1767)', name_zh='法属圣路易港（福克兰群岛，1764—1767年）', type='colony', start=1764, end=1767,
    admin_polity_ids=FRK, native_polity_id='', present_day_codes='FLK', wikidata='', source=X2(W, PPW, WSF),
    note_en='W10 (S351; S345 C041): Bougainville\'s settlement on East Falkland (5 April 1764), handed to Spain (1 April 1767). Counted with the Kingdom of '
            'France.', note_zh='W10（S351；S345 C041）：布干维尔于东福克兰岛之定居点（1764年4月5日），移交西班牙（1767年4月1日）。计入法兰西王国。')
ADM(name_en='British Port Egmont (Falkland Islands, 1766–1774)', name_zh='英属埃格蒙特港（福克兰群岛，1766—1774年）', type='colony', start=1766, end=1774,
    admin_polity_ids=GBR, native_polity_id='', present_day_codes='FLK', wikidata='Q1013070', source=X2(W, PPW, WSF),
    note_en='W10 (S351; S345 C041): the British post on Saunders Island (8 January 1766), taken by Spain in 1770 and restored (1771), withdrawn on 20 May '
            '1774 with the claim kept. Counted with Great Britain.', note_zh='W10（S351；S345 C041）：英国于桑德斯岛之据点（1766年1月8日），1770年为西班牙攻取，1771年归还，'
            '1774年5月20日撤离而保留主张。计入大不列颠。')
ADM(name_en='Spanish Malvinas (1767–1811)', name_zh='西属马尔维纳斯（1767—1811年）', type='colony', start=1767, end=1811, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='FLK', wikidata='Q7258835', source=X2(W, PPW, WSF),
    note_en='W10 (S351; S345 C041): Puerto Soledad, taken over from the French (1 April 1767), under Buenos Aires and the Viceroyalty of the Río de la Plata '
            '(A0834); the garrison withdrew on 13 February 1811. Vernet\'s settlement at Port Louis under a Buenos Aires grant (1826; political and military '
            'commandancy 10 June 1829) belonged to the United Provinces (P00955) until the British removed it (3 January 1833). Counted with the Crown of '
            'Castile.', note_zh='W10（S351；S345 C041）：索莱达港，自法国接管（1767年4月1日），隶布宜诺斯艾利斯与拉普拉塔总督辖区（A0834）；驻军于1811年2月13日撤离。韦内特依'
            '布宜诺斯艾利斯授权于路易港之定居点（1826年；1829年6月10日设政治与军事司令部）属联合省（P00955），至英国于1833年1月3日将其撤除。计入卡斯蒂利亚王国。')
ADM(name_en='British Falkland Islands (1833–)', name_zh='英属福克兰群岛（1833年—）', type='colony', start=1833, end='', end_precision='', admin_polity_ids=GBR,
    native_polity_id='', present_day_codes='FLK', wikidata='Q9648', source=X2(W, PPW, WSF),
    note_en='W10 (S351; S345 C041): the British return (3 January 1833), civil administration from 2 January 1842, a crown colony (1892) and a British '
            'overseas territory; the dependencies of South Georgia and the Antarctic noted; the Argentine occupation of April–June 1982 is A0841. Claimed '
            'by Argentina. Counted with the United Kingdom.', note_zh='W10（S351；S345 C041）：英国重返（1833年1月3日），1842年1月2日起民政管理，1892年为直辖殖民地，今为英国海外领地；'
            '南乔治亚与南极属地另注；1982年4—6月阿根廷占领为A0841。阿根廷主张主权。计入英国。')
ADM(name_en='Argentine occupation of the Falkland Islands (1982)', name_zh='阿根廷占领福克兰群岛（1982年）', type='military_occupation', start=1982, end=1982,
    admin_polity_ids=ARG, native_polity_id='', present_day_codes='FLK', wikidata='Q2992361', source=X2(W, PPW, WSF),
    note_en='W10 (S351; D23 a): the invasion of 2 April 1982 and the Military Government of the Malvinas, South Georgia and South Sandwich Islands under '
            'General Menéndez, until the surrender at Stanley (14 June 1982).', note_zh='W10（S351；D23 a）：1982年4月2日入侵及梅嫩德斯将军之马尔维纳斯、南乔治亚与南桑威奇群岛军政府，'
            '至斯坦利投降（1982年6月14日）止。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S345)
for pid_, name, rel_, q, nen, nzh in [
        (UPR, 'Río de la Plata', 'same', 'Q738144', 'Layer 1811–1833 (1,677.6 → 905.3 in 1815–1819 without the Federal League → 1,412.6); the polity is 1816–1831 '
         'with the nominal start 1810 (date_check: start −5, end +2)', '图层1811—1833年（1,677.6→1815—1819年不含联邦同盟905.3→1,412.6）；本政体1816—1831年，名义起始1810年'
         '（date_check：起始−5，终止+2）'),
        (ACF, 'Argentine Confederation', 'same', 'Q832554', 'Layer 1834–1860 (1,412.7 → 1,465.1 → 1,357.5 without Buenos Aires from 1853); the polity is 1831–1853, '
         'the layer\'s years 1853–1860 belong to P01022 (date_check: start +3, end +7)', '图层1834—1860年（1,412.7→1,465.1→1853年起不含布宜诺斯艾利斯1,357.5）；本政体1831—1853年，'
         '图层1853—1860年属P01022（date_check：起始+3，终止+7）'),
        (SBA, 'State of Buenos Aires', 'same', 'Q6553448', 'Layer 1853–1860 (188.6 → 242.5) (date_check: start +1, end −1)', '图层1853—1860年（188.6→242.5）'
         '（date_check：起始+1，终止−1）'),
        (ARG, 'Argentine Republic', 'same', 'Q414', 'Layer 1861–2024 (1,598.7 → 2,791.8); the years 1853–1860 are in the "Argentine Confederation" layer '
         '(date_check: start +8)', '图层1861—2024年（1,598.7→2,791.8）；1853—1860年见“Argentine Confederation”图层（date_check：起始+8）'),
        (CHL, 'Republic of Chile', 'same', 'Q298', 'Layer 1812–1814 and 1820–2024 (225.5 → 803.6); the polity is 1818– with the nominal start 1810 (date_check: '
         'start −6, the Patria Vieja)', '图层1812—1814年与1820—2024年（225.5→803.6）；本政体自1818年起，名义起始1810年（date_check：起始−6，旧祖国时期）'),
        (FLG, 'Federal League', 'same', 'Q2625228', 'Layer 1814–1819 (288.9 → 604.6) (date_check: start −1, end −1)', '图层1814—1819年（288.9→604.6）'
         '（date_check：起始−1，终止−1）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): the national flags (Commons files listed on the enwiki flag pages)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (UPR, 1816, 1818, 'Flag of Argentina (civil).svg', 'Flag of the United Provinces', '联合省国旗', PB, 'Belgrano\'s light blue and white, the "temporary flag" '
         'of 1816–1818 (enwiki "Flag of Argentina")', '贝尔格拉诺之浅蓝与白色，1816—1818年之“临时国旗”（英文维基“Flag of Argentina”）'),
        (UPR, 1818, 1829, 'Flag of Argentina (1818–1819, 1820–1829, 1861–2010).svg', 'Flag of the United Provinces', '联合省国旗', PB, 'The light blue flag with '
         'the Sun of May of 25 February 1818 (WorldStatesmen); the darker heraldic blue of 1819–1820 noted', '1818年2月25日之饰五月太阳浅蓝旗（WorldStatesmen）；'
         '1819—1820年较深之纹章蓝另注'),
        (UPR, 1829, 1831, 'Flag of Liga Federal.svg', 'Federal flag', '联邦派旗帜', PB, 'The turquoise flag of the Federalists (1829–1835, enwiki)',
         '联邦派之青绿色旗（1829—1835年，英文维基）'),
        (ACF, 1831, 1836, 'Flag of Liga Federal.svg', 'Federal flag', '联邦派旗帜', PB, 'The turquoise flag (1829–1835, enwiki)', '青绿色旗（1829—1835年，英文维基）'),
        (ACF, 1836, 1852, 'Flag of Argentina (1840).svg', 'Flag of the Argentine Confederation', '阿根廷邦联国旗', CT, 'The dark blue flag with the red Sun and the '
         'Phrygian caps of Rosas\'s Confederation (enwiki: 1836–1852; WorldStatesmen "Rosas\' State Flag" 1833–1852)', '罗萨斯时期邦联之深蓝旗，饰红色太阳与弗里吉亚帽'
         '（英文维基：1836—1852年；WorldStatesmen：1833—1852年“罗萨斯之国旗”）'),
        (ACF, 1852, 1853, 'Flag of Argentina (1818–1819, 1820–1829, 1861–2010).svg', 'Flag of the Argentine Confederation', '阿根廷邦联国旗', CT, 'The light blue '
         'flag restored after Caseros (enwiki: the Confederation 1852–1861)', '卡塞罗斯之战后恢复之浅蓝旗（英文维基：1852—1861年之邦联）'),
        (SBA, 1852, 1861, 'Flag of the State of Buenos Aires (1852-1861).svg', 'Flag of the State of Buenos Aires', '布宜诺斯艾利斯国旗', CT, 'The light blue flag '
         'of the State of Buenos Aires (enwiki)', '布宜诺斯艾利斯国之浅蓝旗（英文维基）'),
        (ARG, 1853, 2010, 'Flag of Argentina (1818–1819, 1820–1829, 1861–2010).svg', 'Flag of Argentina', '阿根廷国旗', CT, 'The light blue and white with the Sun '
         'of May (the plain flag the civil flag) until the law of 2010', '饰五月太阳之浅蓝白旗（无日者为民用旗），至2010年法律'),
        (ARG, 2010, '', 'Flag of Argentina.svg', 'Flag of Argentina', '阿根廷国旗', CT, 'The flag with the Sun of May the only national flag from 16 November 2010 '
         '(WorldStatesmen)', '2010年11月16日起饰五月太阳之旗为唯一国旗（WorldStatesmen）'),
        (CHL, 1818, 1912, 'Flag of Chile (1818–1912).svg', 'Flag of Chile', '智利国旗', CT, 'The lone-star flag adopted on 18 October 1817 (enwiki "Flag of Chile", '
         '1818–1912)', '1817年10月18日采用之孤星旗（英文维基“Flag of Chile”，1818—1912年）'),
        (CHL, 1912, '', 'Flag of Chile.svg', 'Flag of Chile', '智利国旗', CT, 'The proportions and the star fixed in 1912', '1912年确定比例与星形'),
        (FLG, 1815, 1820, 'Flag of Artigas.svg', 'Flag of the Federal League', '联邦同盟旗', CT, 'Belgrano\'s colours crossed by a red band, the flag of the League '
         'of the Free Peoples (enwiki "Artigas flag")', '贝尔格拉诺之色彩斜贯红带，自由人民同盟之旗（英文维基“Artigas flag”）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
COUPS = g('D', 'Coups and civil wars.', '政变与内战。')
MILR = g('D', 'Military rule.', '军人统治。')
ARMY = g('C', 'Army in power.', '军队掌权。')
SMALL = g('C', 'Small army.', '小规模军队。')
ELECT = g('B', 'Elected governments.', '民选政府。')
OLIG = g('C', 'Oligarchic elections.', '寡头选举。')
CIVW = g('D', 'Civil war.', '内战。')
RT = {
  UPR: [CC(g('C', 'Free trade, war costs.', '自由贸易，战争耗费。'), g('A', 'Army of the Andes freed Chile.', '安第斯军解放智利。'), OR, OR,
           g('D', 'Directory collapsed in civil war.', '督政府于内战中瓦解。'), g('C', 'Slavery phased out slowly.', '奴隶制逐步废除。')),
        CC(g('B', 'Buenos Aires trade boom.', '布宜诺斯艾利斯贸易繁荣。'), SMALL, g('B', 'University of Buenos Aires, 1821.', '布宜诺斯艾利斯大学，1821年。'), OR,
           g('C', 'Provinces self-governing by pacts.', '诸省依协约自治。'), OR),
        CC(g('D', 'Brazilian blockade.', '巴西封锁。'), g('B', 'Won at Ituzaingó.', '于伊图萨因戈获胜。'), OR, OR, g('D', 'Constitution rejected; resigned.', '宪法遭拒；辞职。'), OR),
        CC(OR, SMALL, OR, OR, g('D', 'Coup, execution, civil war.', '政变、处决、内战。'), OR)],
  ACF: [CC(OR, g('C', 'Desert campaign.', '荒漠征伐。'), OR, OR, g('D', 'Coup of the Restorers.', '复辟者政变。'), OR),
        CC(g('C', 'Ranching exports under blockade.', '封锁下之牧业出口。'), g('B', 'Withstood French and British blockades.', '顶住法英封锁。'),
           g('D', 'Censorship; writers exiled.', '审查；作家流亡。'), OR, g('D', 'Dictatorship and Mazorca terror.', '独裁与马索卡恐怖。'), g('D', 'Political terror.', '政治恐怖。')),
        CC(OR, SMALL, OR, OR, g('C', 'Constituent congress.', '制宪大会。'), OR)],
  SBA: [CC(g('B', 'Port customs and wool boom.', '港口关税与羊毛繁荣。'), SMALL, g('B', 'Public schools, Colegio Nacional.', '公立学校，国立中学。'),
           g('B', 'First railway, gas lighting.', '首条铁路，煤气照明。'), g('C', 'Liberal constitution, narrow franchise.', '自由宪法，选举权狭窄。'), OR)],
  ARG: [CC(OR, g('C', 'Won Cepeda, lost Pavón.', '胜塞佩达，败帕翁。'), OR, OR, g('C', 'Federation without Buenos Aires.', '无布宜诺斯艾利斯之联邦。'), OR),
        CC(OR, SMALL, OR, OR, g('C', 'Provisional national government.', '临时全国政府。'), OR),
        CC(g('B', 'Wool, railways, immigration.', '羊毛、铁路、移民。'), g('B', 'Allied victory over Paraguay.', '同盟战胜巴拉圭。'), g('B', 'Sarmiento\'s schools.', '萨缅托之学校。'),
           g('B', 'Railways and telegraph.', '铁路与电报。'), OLIG, OR),
        CC(g('A', 'Export boom; among the richest economies.', '出口繁荣；跻身最富经济体。'), g('B', 'Conquered the Pampas and the Chaco.', '征服潘帕与查科。'),
           g('B', 'Free secular schooling, 1884.', '1884年免费世俗教育。'), g('B', 'Dense railway network.', '密集铁路网。'), OLIG,
           g('D', 'Indigenous peoples dispossessed.', '原住民遭剥夺。')),
        CC(g('B', 'Export prosperity.', '出口繁荣。'), SMALL, g('B', 'University Reform, 1918.', '1918年大学改革。'), g('B', 'State oil company YPF.', '国营石油公司YPF。'),
           ELECT, g('C', 'Tragic Week repression.', '悲剧周镇压。')),
        CC(g('D', 'Depression.', '大萧条。'), ARMY, OR, OR, MILR, OR),
        CC(g('C', 'Recovery, Roca–Runciman.', '复苏，罗卡—朗西曼条约。'), SMALL, OR, OR, g('D', 'Electoral fraud.', '选举舞弊。'), OR),
        CC(OR, ARMY, OR, OR, MILR, g('B', 'Labour statutes from Perón\'s secretariat.', '庇隆主掌劳工秘书处之劳工法规。')),
        CC(g('B', 'Industrialisation, then crisis.', '工业化，继而危机。'), SMALL, g('C', 'Press and universities curbed.', '压制报刊与大学。'), OR,
           g('D', 'Opposition and courts curbed.', '压制反对派与法院。'), g('A', 'Labour rights, welfare, women\'s vote.', '劳工权利、福利、妇女选举权。')),
        CC(OR, ARMY, OR, OR, MILR, g('D', 'Peronism banned; executions.', '取缔庇隆主义；处决。')),
        CC(g('B', 'Developmentalist growth.', '发展主义增长。'), SMALL, g('B', 'University and science boom.', '大学与科学繁荣。'), g('B', 'Oil self-sufficiency.', '石油自给。'),
           g('C', 'Elected, Peronism proscribed.', '民选，庇隆主义遭禁。'), OR),
        CC(g('B', 'Steady growth.', '稳定增长。'), ARMY, g('D', 'Night of the Long Batons.', '长棍之夜。'), OR, MILR, g('D', 'Repression, guerrilla war.', '镇压，游击战。')),
        CC(g('D', 'Inflation, the Rodrigazo.', '通胀，罗德里加索。'), SMALL, OR, OR, g('D', 'Political violence, Triple A.', '政治暴力，三A。'), g('D', 'Death squads.', '敢死队。')),
        CC(g('D', 'Debt and deindustrialisation.', '债务与去工业化。'), g('D', 'Lost the Falklands War.', '输掉马岛战争。'), g('D', 'Censorship.', '审查。'), OR, MILR,
           g('D', 'Thousands disappeared.', '数以千计之人失踪。')),
        CC(g('C', 'Hyperinflation and crises.', '恶性通胀与危机。'), SMALL, g('B', 'Free universities, culture.', '免费大学，文化。'), g('B', 'Nuclear and space sectors.', '核能与航天产业。'),
           g('B', 'Democracy with peaceful alternation.', '和平轮替之民主。'), g('B', 'Junta trials; rights reforms.', '审判军政府；权利改革。'))],
  CHL: [CC(OR, g('A', 'Won Maipú; navy freed Peru.', '赢得迈普之战；海军解放秘鲁。'), OR, OR, g('C', 'Personal directorship.', '个人督政。'), OR),
        CC(OR, g('B', 'Took Chiloé.', '攻取奇洛埃。'), OR, OR, g('D', 'Unstable governments.', '政府更迭频繁。'), g('B', 'Slavery abolished, 1823.', '1823年废除奴隶制。')),
        CC(OR, SMALL, OR, OR, CIVW, OR),
        CC(g('B', 'Silver, copper, wheat exports.', '白银、铜与小麦出口。'), g('B', 'Beat the Peru–Bolivian Confederation.', '击败秘鲁—玻利维亚邦联。'),
           g('B', 'University of Chile, 1842.', '1842年智利大学。'), g('B', 'First railway, 1851.', '1851年首条铁路。'), g('B', 'Stable constitutional order.', '稳定之宪政秩序。'), OR),
        CC(g('A', 'Nitrate wealth after the war.', '战后硝石财富。'), g('A', 'Won the War of the Pacific.', '赢得太平洋战争。'), g('B', 'Lay laws and schools.', '世俗化法律与学校。'),
           g('B', 'Railways and ports.', '铁路与港口。'), g('B', 'Constitutional alternation.', '宪政轮替。'), g('D', 'Mapuche lands seized.', '马普切人土地被夺。')),
        CC(g('B', 'Nitrate boom.', '硝石繁荣。'), SMALL, g('B', 'Schools and press.', '学校与报刊。'), g('B', 'Railways and ports.', '铁路与港口。'), OLIG,
           g('D', 'Santa María massacre.', '圣玛丽亚屠杀。')),
        CC(OR, ARMY, OR, OR, MILR, g('B', 'Labour laws of 1924.', '1924年劳工法。')),
        CC(OR, SMALL, OR, OR, g('C', 'New constitution under army pressure.', '军方压力下之新宪法。'), OR),
        CC(g('D', 'Boom, then Depression collapse.', '繁荣，继而大萧条崩溃。'), SMALL, OR, g('B', 'Public works.', '公共工程。'), g('D', 'Dictatorship by decree.', '以法令独裁。'), OR),
        CC(g('D', 'Worst-hit by the Depression.', '大萧条中受创最重。'), SMALL, OR, OR, COUPS, OR),
        CC(g('C', 'Import substitution, inflation.', '进口替代，通胀。'), SMALL, g('B', 'Nobel prizes of Mistral and Neruda.', '米斯特拉尔与聂鲁达获诺贝尔奖。'),
           g('B', 'CORFO industrialisation.', '生产促进公司工业化。'), ELECT, g('B', 'Agrarian reform and welfare.', '土地改革与福利。')),
        CC(g('B', 'Market reforms, 1982 crash.', '市场改革，1982年崩溃。'), ARMY, g('D', 'Censorship and exile.', '审查与流亡。'), OR, MILR,
           g('D', 'Killings and disappearances.', '杀戮与失踪。')),
        CC(g('B', 'Fast growth, high income.', '快速增长，高收入。'), SMALL, g('B', 'Universities and letters.', '大学与文学。'), g('B', 'Wide digital access.', '数字普及。'),
           g('A', 'Stable democracy, peaceful alternation.', '稳定民主，和平轮替。'), g('B', 'Poverty fell sharply.', '贫困大幅下降。'))],
  FLG: [CC(OR, g('C', 'Lost the Banda Oriental to Portugal.', '东岸为葡萄牙夺去。'), OR, OR, g('C', 'Confederal league under a protector.', '保护人领导下之邦联同盟。'),
           g('B', 'Land regulation of 1815.', '1815年土地条例。'))],
  SGR: [CC(g('C', 'Salt, cattle and ration trade.', '盐、牲畜与配给贸易。'), g('B', 'Held the frontier for decades.', '数十年间压制边疆。'), OR,
           g('D', 'No metal or firearms industry.', '无金属或火器工业。'), g('C', 'Paramount over many caciques.', '统辖众多酋长。'), OR)],
  RQL: [CC(OR, g('C', 'Raids and frontier war.', '袭扰与边疆战争。'), OR, g('D', 'No metal or firearms industry.', '无金属或火器工业。'),
           g('C', 'Principal cacique with parliaments.', '首席酋长与议会。'), OR)]}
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
for pid_ in NEW:
    d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert NEW == ('P02421', 'P02422', 'P02423'), NEW
assert XS == ['X1545', 'X1546', 'X1547', 'X1548'], XS
assert AD == ['A0833', 'A0834', 'A0835', 'A0836', 'A0837', 'A0838', 'A0839', 'A0840', 'A0841'], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S351: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '+ 3 added; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', XS, '; administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
