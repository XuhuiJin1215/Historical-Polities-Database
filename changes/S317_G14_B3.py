"""S317 — S3-G14-B3: Cameroon and the Gulf of Guinea coast — the Kingdom of Bamum (P00684) re-phased and its ruler list checked; the
Grassfields kingdoms tested by F3 (R2 a): Nso', Kom, Bafut and Bali-Nyonga added (D2 a), Mankon, Bandjoun and Bangangté and the other chiefdoms
recorded `filter`; the Sultanate of Rey Bouba added (D4 a); the Duala kingdoms of Bell and Akwa added (D5 a), the Duala sublineage towns recorded;
the Kingdom of Orungu added (D6 a); the Mpongwe kingdoms, the Benga rulers of Corisco and the Bubi paramountcy of Bioko recorded (D7 a);
German Kamerun, the British Cameroons and French Cameroun as administrations (W10; Mandara after 1902 inside Kamerun). Standards v1.61.
Every ruler row checked against the English Wikipedia ("List of rulers of the Bamum", "Kingdom of Bamum", "Ibrahim Njoya", "Nso people", "Bafut,
Cameroon", "Fon of Bafut", "Bafut Wars", "Kom people (Cameroon)", "Bali Nyonga", "Mankon", "Sultanate of Rey Bouba", "Adamawa Wars", "Duala
people", "List of rulers of the Duala", "Kingdom of Orungu") and an independent list: WorldStatesmen "Cameroon traditional states" (Bamoun, Nso,
Kom, Bafut, Bali-Nyonga, Mankon, Bandjoun, Bangangte, Rey Bouba, Bonanjo, Bonaku, Bonebela), "Gabon" (Orungu, Mpongwe, Olamba) and "Equatorial
Guinea traditional states" (Bubi, Corisco), read 2026-11-29; independent extracts: Chilver and Kaberry on Kom and on the Nso'–German encounters,
Nkwi on Kom, Chem-Langhee on Nso', Chilver on the Zintgraff–Galega treaty, Études africaines on the German arrival at Foumban, Ngam on the
Kom–German war, Britannica "Gabon: History", the History Files (Orungu, Mpongwe), Aranzadi and Sundiata on the Bubi; frwiki "Royaume de Bandjoun",
"Lamidat de Rey-Bouba", "Royaume Orungu". Cliopatria v0.21 has no layer for any of them.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, administrations and ratings (rubric v2.1).
No flags (§7c: none attested as a state flag in the sources read).
PROPOSED 2026-11-29 (S317). Report notes/sessions/2026-11-29-S317-G14-B3.md. Templates: changes/S316_G14_B2.py, changes/S315_G14_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of Bamum: 'a' keep 1902 (the first German party reached Foumban on 6 July 1902 and Njoya received it and accepted German authority;
     Bamum made no war of its own afterwards and recovered Nsangou's head only through the German Bansso expedition of 1906) | 'b' 1906 (the first
     war the Germans conducted with Bamum's warriors).
  D2 The Grassfields kingdoms by F3 (S314 C024): 'a' Nso', Kom, Bafut and Bali-Nyonga pass (held neighbouring chiefdoms as tributaries or vassals
     for about 25 years: Chilver and Kaberry, Nkwi, Chem-Langhee, Chilver on Bali); Mankon, Bandjoun and Bangangté recorded `filter` | 'b' Bandjoun
     also passes ("nombre d'États voisins furent soumis et annexés", frwiki), added c. 1725–1904.
  D3 The end of Bali-Nyonga: 'a' 1891 (the treaty of 23 August 1891 with Zintgraff, by which Galega surrendered the powers of war and execution
     to the Germans, after the German-led attack on Mankon in January) | 'b' 1889 (Zintgraff's station of Baliburg, January 1889).
  D4 The Sultanate of Rey Bouba (S314 C032): 'a' a polity 1837–1901 (Bouba Ndjidda defeated Yola's sieges of 1836–1837 and kept the succession
     and his own wars; tribute to Yola to 1901 is no failure) | 'b' recorded `i5_v1` with the Adamawa lamidates (X1286).
  D5 The Duala kingdoms (S314 C026): 'a' two polities: the kingdom of Bell, c. 1788–1884, and the kingdom of Akwa, 1814–1884, each ending with
     the German treaty of 12 July 1884 and the German intervention of December 1884 (R4 a) | 'b' one Duala polity c. 1788–1884, Akwa recorded as
     a member lineage.
  D6 The end of Orungu (S314 C027): 'a' 1873 (Ntchengue's treaty granting France a post on Orungu territory, after which the kingdom
     disintegrated) | 'b' 1862 (the treaty of cession of Cape Lopez and Nazareth).
  D7 The Bubi of Bioko (S314 C037): 'a' recorded `i1`: the "kingdom of Riabba" under Moka (1875–1899) and Sás Ebuera (1899–1904) is not shown
     to have been a common government acting externally for the Bubi districts (WorldStatesmen: "no state structure"; Aranzadi 2018) | 'b' added
     1875–1904 (Sundiata 1994: "the rise of the Bubi polity").
Run from the repo root:  python changes/S317_G14_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S317')
DATE = '2026-11-29'
W = 'enwiki'
BAM = 'P00684'
SOK, GER, UK = 'P00922', 'P01035', 'P00859'
FR2, FR3, FR4, FR5 = 'P01008', 'P01033', 'P01115', 'P01157'
CMR = 'P01169'
TAG = ('S3-G14-B3 (S317): ', 'S3-G14-B3（S317）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA = 'circa', 'floruit', 'unknown', 'exact'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    BMW=('enwiki_bamum_g14b3', 'English Wikipedia, "Kingdom of Bamum", "List of rulers of the Bamum", "Ibrahim Njoya" (read through the API in the built-in '
         'browser, S317)', 'https://en.wikipedia.org/wiki/Kingdom_of_Bamum',
         'Bamum founded by Nchare, a Tikar prince who crushed some 18 rulers, at Foumban (Mfomben); ten kings between the founder and Kuotu, none a conqueror; '
         'Mbuembue (Mbouombouo) the first to expand, repelled the Fulani under Hamman Sambo in the 1820s with a trench round the capital; 10,000–12,000 people '
         'at the end of the 18th century; after him Mbetnkom, the boy Mbienkuo (killed), then Ngouoh, the court leader and a slave of Bamileke origin, who was '
         'later driven out; Nsangou, Mbuembue\'s grandson; war with Nso\', Nsangou killed and his head taken; Njapdunke regent; Njoya ruled from about 1883/1886 '
         'to 1931, regent until 1895 (Njoya article: Nsangu died fighting Nso\' in 1888); Njoya\'s script; the 1906 German expedition against Nso\' with '
         'Njoya\'s warriors recovered the head; Fumban taken by the British in December 1915; Njoya deposed by the French 1923. List: Nchare Yen 1394–1418 to '
         'Nsangou 1865–1889 (= the legacy dates), Ngoungoure 1865 (thirty minutes), Ibrahim Njoya 1889–1931 (incorporated into Kamerun 14 July 1884).'),
    GFW=('enwiki_grassfields_g14b3', 'English Wikipedia, "Nso people", "Bafut, Cameroon", "Fon of Bafut", "Bafut Wars", "Kom people (Cameroon)", "Bali '
         'Nyonga", "Mankon", "Bandjoun", "Bangangté", "Western High Plateau"; frwiki "Royaume de Bandjoun", "Bangangté" (built-in browser, S317)',
         'https://en.wikipedia.org/wiki/Nso_people',
         'Nso\': dynasty from the Tikar of Kimi (Ngonnso\'), capital Kimbo (Kumbo); the Fon with seven Vibai and the Ngwerong; subordinate fons of Oku, Mbiame, '
         'Nseh, Nkar, Gwan and others "once leaders of independent tribes"; first German contact January 1902 (von Pavel), later hostilities and surrender. '
         'Bafut: fondom from Firloo; Zintgraff 1889; the Battle of Mankon (31 January 1891) by a German-led Bali force; German raids 1901, 1904–1905 and 1907, '
         'Abumbi I exiled to Douala for a year and reinstated under German rule; the "most powerful of the traditional kingdoms of the Grassfields"; semi-'
         'autonomous villages under atangchuo. Kom: capital Laikom, over 43 villages, the Kwifoyn. Bali Nyonga: Chamba Leko founded by Gawolbe. Mankon: an '
         'amalgamation of about five groups; Fomukong 1799–1866, Angwafo II 1866–1919; defeated 1901. Bandjoun (frwiki): founded in the 16th century by '
         'Notchweghom; "nombre d\'États voisins furent soumis et annexés" to Fotso II. Bangangté: six second-degree chiefdoms in the district (a modern '
         'classification).'),
    CSW=('enwiki_cameroon_coast_g14b3', 'English Wikipedia, "Sultanate of Rey Bouba", "Adamawa Wars", "Duala people", "List of rulers of the Duala", '
         '"Ndumbe Lobe Bell", "Kingdom of Orungu", "Mpongwe people", "Bubi people", "Bioko", "Malabo Lopelo Melaka", "Kamerun", "British Cameroons", '
         '"French Cameroon", "Southern Cameroons"; frwiki "Lamidat de Rey-Bouba", "Royaume Orungu" (built-in browser, S317)',
         'https://en.wikipedia.org/wiki/Sultanate_of_Rey_Bouba',
         'Rey Bouba: founded 1798/1804 by Bouba Ndjidda (1798–1866), Adama\'s banner; sought Sokoto\'s recognition of independence, refused, Adamawa retook it: '
         'two wars and sieges (1836, 1837), Jidda defeated them and became autonomous, tribute to Yola until 1901; Bouba Jirum c. 1866–1899, Mal Hamadou '
         '1899–1901; the Germans bombarded and took Rei Buba, Hamadou fled, Bouba Djama installed (Adamawa Wars). Duala: Doo a Makongo (King George, fl. '
         '1788–90), Bele a Doo, Bebe a Bele, Lobe a Bebe (young in 1842; d. 1858), Ndumbe Lobe Bell c. 1858–1897; Akwa (Ngando a Kwa) claimed equal standing '
         'in 1814 (Jackson, as in Austen and Derrick), d. 1846; Mpondo a Ngando; Dika a Mpondo in power 1879; Bell and Akwa signed anti-slave-trade treaties '
         '10 June 1840 and 7 May 1841; Nachtigal\'s treaties with Akwa, Bell and Deido July 1884; Lock Priso\'s rising December 1884. Orungu: a kingdom from '
         'about 1700 at Cape Lopez, about 20 clans, the agamwinboni; Renwombi-Mpolo, Rogombé-Mpolo "Pass-all", Ombango-Rogombe renounced the slave trade 1853; '
         'treaty of cession 1 June 1862; 1873 Ntchengué\'s treaty granted France a post (frwiki: comptoir); kingship abolished 1927. Mpongwe: four clans each '
         'under an oga; Denis treaty, Louis\'s village Fort d\'Aumale (1843), Glass after a bombardment (1845). Bubi: Bamöumá and Bahítáari dynasties, Moka '
         '1875–1899, Sás Ebuera 1899–1904 (arrested 1903/04). Kamerun 1884–1916; British Cameroons 1916–1961; French Cameroun 1916–1960.'),
    WSG=('worldstatesmen_cameroon_gabon_g14b3', 'WorldStatesmen, "Cameroon traditional states" (Bamoun, Nso, Kom, Bafut, Bali-Nyonga, Mankon, Bandjoun, '
         'Bangangte, Rey Bouba, Bonanjo, Bonaku, Bonebela), "Gabon" (Orungu, Mpongwe, Olamba), "Equatorial Guinea traditional states" (Bubi, Cabo San '
         'Juan/Corisco) (built-in browser, S317)', 'https://www.worldstatesmen.org/Cameroon_native.html',
         'Bamoun: Koutou 1672–1757, Mbouombouo 1757–1814, Ngbetnkom 1814–1817, Mbeikuo 1817–1818, Ngouhouo 1818–1863, Ngoungoure (f) 1863, Nsangou 1863–1889, '
         'Njoya 1889–1918 with Njapudunke (f) regent 1889–1895. Nso: Sango I c. 1665 – c. 1680, regency 1680–1700, Yiir 1700–1720, Ndzefon 1720–17.., Sango '
         'II 17..–1800, Sehm I 1800–1840, Taamanjo 1840–1875, Sehm II 1875–1907. Kom: c. 1755 established, Njinabo c. 1755–1785, Kumanbong 1785–1805 (Ekwu '
         'usurper six months, 1785), Nkuo 1805–1825, Nkwain 1825–1840, Tufoyn 1840–1855, Kemeng 1855–1865, Yuh I 1865–1912; German protectorate 1900. Bafut: '
         'five undated fons, Ngwa Abi-Fu 1708–1752, Tumfong 1752–1799, Achirimbi I c. 1852 – c. 1884, Abumbi I c. 1884 – Aug 1932. Bali-Nyonga: Gawolbe c. '
         '1790, Nyonga (f) d. c. 1830, Nyongpasi Fonyonga I 1830–1851, Galega I 1851–1901. Mankon: Angwa\'fo I to 1799, Fomukong 1799–1866, Angwa\'fo II '
         '1866–1919. Bandjoun: Kaptue 1725–1775, Kamga I 1775–1825, Fotso I 1825–1875, Fotso II 1875–1925. Bangangte: Ngami 1665–1701 … Nya II 1840–1885. '
         'Rey Bouba: founded 1804; Yerima Bouba Ndjida 1804–1840 and 1845–1850, Bouba Yerima Sayhou 1840–1845, Bouba Djiroum 1850–1899, Mallam Soule '
         '1899–1901, Bouba Djamma 1906–1945. Bonanjo (Douala) founded 1792: Bell I 1792–1812, Bell II Lobe Bebe 1812–1858, Bell III Ndoumb\'a Lobe 1858–1897; '
         'Bonaku (Akwa): Akwa I 1814–1846, Akwa II Dikongué Jan 1847–1852, Akwa III Mpondo 8 Mar 1852 – Aug 1878, Dika Mpondo Nov 1878–1907; Bonebela founded '
         '1794; German protectorate 12 Jul 1884. Orungu: founded before 1700, French protectorate 1873; Reto Ndongo c. 1700 – c. 1730 … Reombi Mpolo '
         '1790–1810, Ogul\'Issogwe (Rogombe "Mpolo", Pasol) 1810–1840, Ombango Rogombe 1840–1862, Ndebulia-Rogombe 1862–1865, Ncege (Ntchengue) 1865–1882. '
         'Mpongwe: French protectorate 9 Feb 1839, Denis I c. 1839–1876; Olamba (Glass): French protectorate July 1845. Bubi: "no state structure, but a '
         'supreme chief"; Möókáta (Moka) 1875 – 23 Feb 1899, Sás Ebuera (usurper) to 3 Jul 1904. Corisco: Banye Bonkoro I to 1846 after four undated rulers.'),
    IND=('cameroon_coast_independent_g14b3', 'Chilver and Kaberry, "The Kingdom of Kom in West Cameroon" (Taylor & Francis abstract); Nkwi, Kfaang and its '
         'technologies (Leiden 2011); Chem-Langhee, "The transfer of power and authority in Nto\' Ngkar" and Chilver and Kaberry on the first Nso\'–German '
         'encounters (Project MUSE excerpts); "Genetic evidence and the early history of Nso\'" (ora.ox.ac.uk); Chilver, "German administration" (Paideuma, '
         'mambila.info); AJCR (ajol.info) on the treaty of 23 August 1891; University of Pretoria thesis on Bali-Nyonga; Études africaines (OpenEdition) and '
         'an IfZ oral-history interview on the German arrival at Foumban (1902); Ngam, "The 1904–5 Kom–German war" (IJRISS); Encyclopaedia Britannica, '
         '"Gabon: History"; the History Files (Orungu, Mpongwe, Olamba); Aranzadi, "Leyendas e historias sobre el reino de Riabba" and "Historias '
         'claretianas sobre el rey Moka" (Ayer 109, 2018); IRD on Bouba Ndjidda and Adama (search extracts, S317)',
         'https://www.taylorfrancis.com/chapters/edit/10.4324/9780429491641-5/kingdom-kom-west-cameroon-chilver-kaberry',
         'Independent: "During the nineteenth century five kingdoms with Tikar- or Ndobo-derived dynasties — Nso, Kom, Bafut, Bum, and Ndu — extended their '
         'boundaries by incorporating and making tributary neighbouring village chiefdoms" (Chilver and Kaberry); by the end of the 19th century Kom had 42 '
         'villages and ten "vassal states" (Nkwi); the conquered chiefdoms of Nso\' "remained in their original sites, retained their hereditary dynasties" '
         'under the Fon\'s paramountcy (Chem-Langhee); Nso\' "in effect a small empire" by the 19th century (ORA); the Bansso punitive expedition April–June '
         '1906 (Chilver and Kaberry); Galega "formally surrendered powers of execution and war-making to the Germans" by the 1891 treaty (Chilver) of 23 '
         'August 1891 (AJCR); Bali-Kontan, the Baku and the Kenyang incorporated under Fonyonga I (UP thesis); no direct contact with Europeans until the '
         'German arrival at Fumban in 1902 (Études africaines), on 6 July 1902 (IfZ interview); the Kom–German war of 1904–1905 (Ngam); Orungu a French '
         'protectorate 1873 (History Files); Bouba Ndjidda "had not recognised Adama\'s authority" (IRD extract); the kingdom of Riabba largely elaborated by '
         'colonizers (Aranzadi), against Sundiata, "The rise of the Bubi polity, c. 1840–1910" (IJAHS 1994, as cited).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
for f_, wiki in [
        (dict(id='place.kumbo', en='Kumbo (Kimbo\')', zh='昆博（金博）', note_en='Capital of the Nso\' kingdom from the late 18th century', note_zh='18世纪末起为恩索王国都城',
              modern_en='Kumbo', modern_zh='昆博', country='CMR'), 'Kumbo'),
        (dict(id='place.laikom', en='Laikom', zh='莱科姆', note_en='Seat of the Fon of Kom', note_zh='科姆丰之驻地',
              modern_en='Laikom', modern_zh='莱科姆', country='CMR'), 'Laikom'),
        (dict(id='place.bafut', en='Bafut', zh='巴富特', note_en='Seat of the Fon of Bafut', note_zh='巴富特丰之驻地',
              modern_en='Bafut, Cameroon', modern_zh='喀麦隆巴富特', country='CMR'), 'Bafut, Cameroon'),
        (dict(id='place.bali_nyonga', en='Bali-Nyonga', zh='巴利—尼翁加', note_en='Seat of the Fo\'o of Bali-Nyonga (Ntanfoang)', note_zh='巴利—尼翁加之福奥驻地（恩坦丰）',
              modern_en='Bali, Cameroon', modern_zh='喀麦隆巴利', country='CMR'), 'Bali, Cameroon'),
        (dict(id='place.rey_bouba', en='Rey Bouba', zh='雷布巴', note_en='Walled capital of the lamidos of Rey Bouba on the Mayo Rey', note_zh='马约雷河畔雷布巴拉米多之筑城都城',
              modern_en='Rey Bouba', modern_zh='雷布巴', country='CMR'), 'Rey Bouba'),
        (dict(id='place.douala', en='Douala', zh='杜阿拉', note_en='The Duala towns on the Wouri estuary (Bell, Akwa, Deido); Kamerunstadt under the Germans', note_zh='武里河口之杜阿拉诸镇（贝尔、阿夸、代多）；德治时称喀麦隆城',
              modern_en='Douala', modern_zh='杜阿拉', country='CMR'), 'Douala'),
        (dict(id='place.sangatanga', en='Sangatanga', zh='桑加坦加', note_en='Royal seat and slaving port of the Orungu kings on the Cape Lopez peninsula; the point is that of Port-Gentil (approximate)', note_zh='洛佩斯角半岛奥伦古诸王之王都与贩奴港；坐标取让蒂尔港（近似）',
              modern_en='Cape Lopez (near Port-Gentil)', modern_zh='洛佩斯角（近让蒂尔港）', country='GAB'), '~Port-Gentil')]:
    d.add_term('places', source=GFW if f_['id'] in ('place.kumbo', 'place.laikom', 'place.bafut', 'place.bali_nyonga') else CSW, **f_)
    d.request_wikidata('places', f_['id'], wiki)
for vid, en, zh, par, iso, wiki in [('lang.lamnso', 'Lamnso\'', '兰恩索语', 'lang.atlantic_congo', 'lns', 'Nso language'),
                                    ('lang.kom_cameroon', 'Kom (Itangikom)', '科姆语', 'lang.atlantic_congo', 'bkm', 'Kom language (Cameroon)'),
                                    ('lang.fut', 'Bafut (Fut)', '巴富特语', 'lang.atlantic_congo', 'bfd', 'Fut language'),
                                    ('lang.mungaka', 'Mungaka (Ngaʼka)', '蒙加卡语', 'lang.atlantic_congo', 'mhk', 'Ngaʼka language'),
                                    ('lang.duala', 'Duala', '杜阿拉语', 'lang.bantu', 'dua', 'Duala language'),
                                    ('lang.myene', 'Myene', '米耶内语', 'lang.bantu', 'mye', 'Myene language')]:
    d.add_term('languages', source=GFW if par == 'lang.atlantic_congo' else CSW, id=vid, en=en, zh=zh, parent=par, level='language', iso639_3=iso)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, par, wiki in [('eth.nso', 'Nso\'', '恩索', 'eth.atlantic_congo_peoples', 'Nso people'),
                               ('eth.kom_cameroon', 'Kom', '科姆', 'eth.atlantic_congo_peoples', 'Kom people (Cameroon)'),
                               ('eth.bafut', 'Bafut', '巴富特', 'eth.atlantic_congo_peoples', 'Bafut people'),
                               ('eth.chamba', 'Chamba', '昌巴', 'eth.atlantic_congo_peoples', 'Chamba people'),
                               ('eth.duala', 'Duala', '杜阿拉', 'eth.bantu', 'Duala people'),
                               ('eth.myene', 'Myene', '米耶内', 'eth.bantu', 'Myene people')]:
    d.add_term('ethnic_groups', source=GFW if par != 'eth.bantu' else CSW, id=vid, en=en, zh=zh, parent=par, level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)
for tid, en, zh, nen, nzh in [('title.fon', 'Fon', '丰', 'Ruler of a Grassfields kingdom of western Cameroon (Nso\', Kom, Bafut; Fo\'o in Bali-Nyonga); kept untranslated (A.4)', '喀麦隆西部草原区王国之统治者（恩索、科姆、巴富特；巴利—尼翁加称福奥）；保留原称（A.4）'),
                              ('title.lamido', 'Lamido', '拉米多', 'Fulani ruler of a lamidate of Adamawa (Rey Bouba); kept untranslated (A.4)', '阿达马瓦拉米达国之富拉尼统治者（雷布巴）；保留原称（A.4）'),
                              ('title.agamwinboni', 'Agamwinboni', '阿加姆温博尼', 'King of the Orungu at Cape Lopez; kept untranslated (A.4)', '洛佩斯角奥伦古人之王；保留原称（A.4）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m', source=GFW if tid == 'title.fon' else CSW)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


SRC_BAM = ';'.join((W, BMW, WSG, IND))

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == BAM]:
    d.delete_attribute(BAM, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
d.delete_measure(BAM, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
d.delete_rating(BAM, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. Bamum: label and span (D1 a)
d.set_polity(BAM, source=SRC_BAM, enwiki='Kingdom of Bamum', wikidata='Q1629505', evidence_tier='B', present_day_codes='CMR')
assert [(s['start'], s['end']) for s in d.spans(BAM)] == [('1394', '1902')]
d.set_span(BAM, 1, start=1394, end=1902, start_precision=CA, end_precision=XA, certainty=DP, source=SRC_BAM,
           note_en=TAG[0] + 'The kingdom of the mfons at Foumban (Mfomben) in the eastern Grassfields. Counted from c. 1394, the founding in tradition by Nchare '
           'Yen, a Tikar prince who is said to have crushed some 18 rulers (the reign dates before the 19th century are reconstructions; WorldStatesmen dates '
           'Koutou from 1672, the list from 1682). The ten kings between the founder and Koutou are remembered for nothing special; Mbuembue (Mbouombouo, '
           '1757–1814) first expanded the kingdom, "with blood and black iron", and in the 1820s the trench round Foumban stopped the Fulani horsemen of Hamman '
           'Sambo. After him the succession was disputed: Mbetnkom, the boy Mbienkuo (killed by his court), and Ngouhouo, the leader of the court and not of '
           'Mbuembue\'s house, until his overthrow and the accession of Nsangou, a grandson of Mbuembue; the conquered chiefdoms were absorbed and their people '
           'resettled (Chem-Langhee), so Bamum is the Grassfields kingdom kept in the data under R2 a. Nsangou fell in the war with Nso\' (1888 or 1889) and his '
           'head was carried off; his widow Njapdunke ruled as regent for Njoya until about 1895. D1 a: ends when the first German party reached Foumban (6 July '
           '1902) and Njoya received it and accepted German authority (R4 a; the 1884 entry into Kamerun was a claim without an act at Foumban); Bamum made no '
           'war of its own afterwards and regained Nsangou\'s head only through the German Bansso expedition of 1906. Nominal end: 1923 (Njoya deposed by the '
           'French; exiled 1931; the sultanate continues as a traditional office). Evidence tier B (I4 v1.24): first contemporary record 1902 (the German reports '
           'from Foumban), after the midpoint (1648); Njoya\'s history in the Bamum script dates from the same years.',
           note_zh=TAG[1] + '东部草原区丰班（姆丰本）之姆丰王国。自约1394年起算，传说提卡尔王子恩查雷·延于是年立国，据称击败约十八位统治者（19世纪以前之王年为重建；WorldStatesmen'
           '定库图始于1672年，列表作1682年）。开国者与库图之间十王无事可述；姆布翁布奥（1757—1814年）首度扩张王国，誓以“鲜血与黑铁”划界，1820年代丰班环城壕沟阻挡哈曼·桑博之富拉尼'
           '骑兵。其后继承纷争：姆贝特科姆，幼主姆贝库奥（为廷臣所杀），以及非姆布翁布奥家族之廷臣首领恩古乌奥，至其被逐、姆布翁布奥之孙恩桑古即位；被征服酋邦遭吞并、其民被迁徙'
           '（谢姆-朗盖），故巴穆姆依R2 a为数据中保留之草原区王国。恩桑古战死于与恩索之战（1888或1889年），首级被携去；其遗孀恩贾普敦凯为恩乔亚摄政至约1895年。D1 a：德国首支队伍抵达'
           '丰班（1902年7月6日），恩乔亚接待并接受德国权威而止（R4 a；1884年并入喀麦隆仅为主张，未在丰班有所行动）；此后巴穆姆不再自主交战，恩桑古首级亦仅借1906年德国班索远征方得'
           '收回。名义终止：1923年（恩乔亚为法国所废；1931年流放；苏丹国作为传统职位延续）。证据等级B（I4 v1.24）：最早同时代记载为1902年（德方自丰班之报告），在中点（1648年）之后；'
           '恩乔亚以巴穆姆文字所撰史书亦成于同时。')


# ------------------------------------------------------------------ 3. new polities
def ADD(fields, spans, phases, src, reason, codes, region='reg.central_africa'):
    f = dict(region_id=region, present_day_codes=codes)
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


SRC_GF = ';'.join((W, GFW, WSG, IND))
SRC_CS = ';'.join((W, CSW, WSG, IND))

NSO = ADD(dict(name_en='Kingdom of Nso\'', name_zh='恩索王国', founder_en='', founder_zh='', evidence_tier='B'),
    [SP(1665, 1906, CA, XA, DP, SRC_GF,
        'The Nso\' kingdom of the Bamenda Grassfields, its capital Kimbo\' (Kumbo) from the late 18th century (S314 C024; R2 a; D2 a). The dynasty traces '
        'itself to Ngonnso\', a Tikar princess of Kimi, sister in tradition of Bamum\'s founder; it is counted from Sango I (c. 1665), the first fon with dates '
        'in the list (WorldStatesmen; the dates before the 19th century are reconstructions). The Fon ruled with the seven Vibai and the Ngwerong society, '
        'which enthroned him. F3 met: by the 19th century Nso\' was "in effect a small empire" (ORA) and one of the five kingdoms that made neighbouring '
        'chiefdoms tributary (Chilver and Kaberry); the conquered chiefdoms (Nkar, Nseh, Gwan and others) kept their sites and dynasties under the Fon\'s '
        'paramountcy, and Oku and Mbiame were fraternal chiefdoms (Chem-Langhee). Nso\' killed Nsangou of Bamum in war (1888/89). Ends with the German '
        'punitive expedition of April–June 1906 (the "big German war"), after which the Fon submitted and supplied labour and tax. Traditional (nominal) start: '
        'c. 1394 (Ngonnso\'\'s founding, 14th century in tradition). Nominal end: 1907 (Sehm II died under German rule; the Fon of Nso\' remains a traditional '
        'ruler). Evidence tier B (I4 v1.24): first contemporary record 1902 (von Pavel\'s expedition at Kimbo\'), after the midpoint (1786).',
        '巴门达草原区之恩索王国，18世纪末起都金博（昆博）（S314 C024；R2 a；D2 a）。王朝溯源于基米之提卡尔公主恩贡索（传说为巴穆姆开国者之姊妹）；自桑戈一世（约1665年）起算，'
        '其为王表中首位有年代之丰（WorldStatesmen；19世纪以前年代为重建）。丰与七位维拜及恩圭荣会社共治，后者主持其即位。符合F3：至19世纪恩索“实为一小帝国”（牛津ORA），'
        '为使邻近酋邦纳贡之五王国之一（奇尔弗与卡伯里）；被征服酋邦（恩卡尔、恩塞、关等）保留其原址与王系，奉丰为宗主，奥库与姆比亚梅为兄弟酋邦（谢姆-朗盖）。恩索于战中杀巴穆姆'
        '之恩桑古（1888/89年）。以1906年4—6月德国惩罚远征（“德国大战”）而止，此后丰降服并提供劳力与税赋。传统（名义）起始：约1394年（恩贡索立国，传说为14世纪）。名义终止：1907年'
        '（塞姆二世卒于德国统治下；恩索丰至今为传统统治者）。证据等级B（I4 v1.24）：最早同时代记载为1902年（冯·帕维尔远征至金博），在中点（1786年）之后。')],
    [P(1665, 1800, 'Early fons from Sango I', '自桑戈一世起之早期诸丰',
       'From Sango I (c. 1665): the regency, Yiir and Ndzefon, the move to Kimbo\' and the absorption of the Nkar lands, until Sehm I (1800).',
       '自桑戈一世（约1665年）起：摄政，伊尔与恩泽丰，迁都金博并吞并恩卡尔之地，至塞姆一世（1800年）止。'),
     P(1800, 1875, 'Sehm I and Taamanjo', '塞姆一世与塔曼乔',
       'From Sehm I (1800): the paramountcy over the subordinate chiefdoms, wars with Bamum and the Fulani raiders, until Sehm II (1875).',
       '自塞姆一世（1800年）起：对附属酋邦之宗主权，与巴穆姆及富拉尼劫掠者之战，至塞姆二世（1875年）止。'),
     P(1875, 1906, 'Reign of Sehm II', '塞姆二世之治',
       'From Sehm II\'s accession (1875): the war in which Nsangou of Bamum fell (1888/89), the first Germans (1902), until the Bansso expedition (1906).',
       '自塞姆二世即位（1875年）起：巴穆姆之恩桑古战死之战（1888/89年），首批德国人（1902年），至班索远征（1906年）止。')],
    SRC_GF, 'S314 C024 tested by F3, passed (D2 a, W12): the Kingdom of Nso\', c. 1665–1906', 'CMR')

KOM = ADD(dict(name_en='Kingdom of Kom', name_zh='科姆王国', founder_en='Jinabo I', founder_zh='吉纳博一世', evidence_tier='B'),
    [SP(1755, 1905, CA, XA, DP, SRC_GF,
        'The matrilineal kingdom of Kom in the mountains of the Bamenda Grassfields, its capital Laikom (S314 C024; R2 a; D2 a). Counted from Jinabo I '
        '(c. 1755), the first fon, after the migration from Babessi in tradition (WorldStatesmen: Kom established c. 1755; Nkwi: founded about the mid-18th '
        'century). The Fon ruled with the Kwifoyn, the executive society. F3 met: in the 19th century Kom "fought with and displaced most of her neighbours" '
        'and by its end held 42 villages and ten "vassal states" (Nkwi); Kom is one of the five kingdoms that made neighbouring chiefdoms tributary (Chilver '
        'and Kaberry), the second largest fondom after Nso\'. Ends with the Kom–German war of 1904–1905 and the German post in Kom, after which Yuh I reigned '
        'under German rule. Nominal end: 1912 (Yuh I died; the Fon of Kom remains a traditional ruler). Evidence tier B (I4 v1.24): first contemporary record '
        '1904–1905 (the German reports of the war of the post in "Bekom"), after the midpoint (1830).',
        '巴门达草原区山地之母系科姆王国，都莱科姆（S314 C024；R2 a；D2 a）。自吉纳博一世（约1755年）起算，传说其自巴贝西迁来后为首位丰（WorldStatesmen：约1755年建国；恩奎：约'
        '18世纪中叶建立）。丰与执行会社奎丰共治。符合F3：19世纪科姆“与多数邻邦交战并驱逐之”，至世纪末领42村及十个“附庸国”（恩奎）；为使邻近酋邦纳贡之五王国之一（奇尔弗与卡伯里），'
        '为仅次于恩索之第二大丰国。以1904—1905年科姆—德国战争及德国于科姆设哨而止，此后尤一世于德国统治下在位。名义终止：1912年（尤一世卒；科姆丰至今为传统统治者）。'
        '证据等级B（I4 v1.24）：最早同时代记载为1904—1905年（德方关于“贝科姆”哨所之战之报告），在中点（1830年）之后。')],
    [P(1755, 1825, 'Founding fons at Laikom', '莱科姆之开国诸丰',
       'From Jinabo I (c. 1755): the three founding compounds, royal settlements at Abuh, Njinikom, Yang and Alim, until Nkwain (1825).',
       '自吉纳博一世（约1755年）起：三个开国宅院，王族于阿布、恩吉尼科姆、扬与阿利姆建立聚落，至恩奎因（1825年）止。'),
     P(1825, 1865, 'Expansion in the Belo valley', '贝洛河谷之扩张',
       'From Nkwain (1825): the wars that displaced the neighbours of the Belo valley, Tufoyn and Kemeng, until Yuh I (1865).',
       '自恩奎因（1825年）起：驱逐贝洛河谷邻邦之战，图丰与凯孟，至尤一世（1865年）止。'),
     P(1865, 1905, 'Reign of Yuh I', '尤一世之治',
       'From Yuh I\'s accession (1865): Kom at its height with 42 villages and ten vassal states, until the Kom–German war (1904–1905).',
       '自尤一世即位（1865年）起：科姆极盛，领42村及十附庸国，至科姆—德国战争（1904—1905年）止。')],
    SRC_GF, 'S314 C024 tested by F3, passed (D2 a, W12): the Kingdom of Kom, c. 1755–1905', 'CMR')

BAF = ADD(dict(name_en='Kingdom of Bafut', name_zh='巴富特王国', founder_en='', founder_zh='', evidence_tier='B'),
    [SP(1708, 1907, CA, XA, DP, SRC_GF,
        'The Bafut kingdom of the western Grassfields north-west of Bamenda (S314 C024; R2 a; D2 a). Counted from Ngwa Abi-Fu (1708), the first fon with '
        'dates (WorldStatesmen); five earlier fons from Firloo, who built the old palace at Mbebeli after the migration from the Tikari or Ndobo country, '
        'are tradition. The Fon controlled external relations and made laws with the kingmakers\' council, the Kwifor. F3 met: Bafut is one of the five '
        'kingdoms that made neighbouring chiefdoms tributary in the 19th century (Chilver and Kaberry), its semi-autonomous villages under their own atangchuo, '
        'and the "most powerful of the traditional kingdoms of the Grassfields" (enwiki). Bafut received Zintgraff warily (1889), joined Mankon to defeat '
        'the German-led Bali force (31 January 1891) and fought the Bafut Wars: German raids in 1901, 1904–1905 and 1907, at the end of which Abumbi I was '
        'exiled to Douala for a year and, no proxy being accepted, reinstated under German rule (V1). Ends 1907. Traditional (nominal) start: c. 1600 (Firloo, '
        'the first fon, "at least 400 years ago"). Nominal end: 1932 (Abumbi I died; the Fon of Bafut remains a traditional ruler). Evidence tier B (I4 v1.24): '
        'first contemporary record 1889 (Zintgraff), after the midpoint (1808).',
        '巴门达西北西部草原区之巴富特王国（S314 C024；R2 a；D2 a）。自恩瓦·阿比-富（1708年）起算，其为首位有年代之丰（WorldStatesmen）；自菲尔卢起之前五位丰（自提卡里或恩多博'
        '迁来后建姆贝贝利旧宫）为传说。丰掌对外关系并与拥立者会议奎福尔共同立法。符合F3：巴富特为19世纪使邻近酋邦纳贡之五王国之一（奇尔弗与卡伯里），其半自治村落各由阿坦丘治理，'
        '为“草原区最强大之传统王国”（英文维基）。巴富特对津特格拉夫持戒心（1889年），联合曼孔击败德国人率领之巴利军（1891年1月31日），并进行巴富特战争：德国于1901、1904—1905与1907年'
        '劫掠，终使阿本比一世流放杜阿拉一年，因无傀儡可立而于德国统治下复位（V1）。止于1907年。传统（名义）起始：约1600年（首位丰菲尔卢，“至少四百年前”）。名义终止：1932年（阿本比一世卒；'
        '巴富特丰至今为传统统治者）。证据等级B（I4 v1.24）：最早同时代记载为1889年（津特格拉夫），在中点（1808年）之后。')],
    [P(1708, 1852, 'Ngwa Abi-Fu, Tumfong and their successors', '恩瓦·阿比-富、通丰及其后继者',
       'From Ngwa Abi-Fu (1708): the palace moved from Mbebeli, the villages of the ridge and the lower Menchum, fons not dated after Tumfong (1799), until Achirimbi I (c. 1852).',
       '自恩瓦·阿比-富（1708年）起：王宫自姆贝贝利迁出，山脊与门丘姆河下游诸村，通丰（1799年）之后诸丰无年代，至阿奇林比一世（约1852年）止。'),
     P(1852, 1884, 'Reign of Achirimbi I', '阿奇林比一世之治',
       'From Achirimbi I (c. 1852): the tributary chiefdoms of the western Grassfields, rivalry with Bali-Nyonga, until Abumbi I (c. 1884).',
       '自阿奇林比一世（约1852年）起：西部草原区之纳贡酋邦，与巴利—尼翁加之竞争，至阿本比一世（约1884年）止。'),
     P(1884, 1907, 'Abumbi I and the Bafut Wars', '阿本比一世与巴富特战争',
       'From Abumbi I\'s accession (c. 1884): Zintgraff (1889), the Battle of Mankon (1891), the German raids of 1901–1907, until the Fon\'s exile (1907).',
       '自阿本比一世即位（约1884年）起：津特格拉夫（1889年），曼孔之战（1891年），1901—1907年德国劫掠，至丰被流放（1907年）止。')],
    SRC_GF, 'S314 C024 tested by F3, passed (D2 a, W12): the Kingdom of Bafut, 1708–1907', 'CMR')

BAL = ADD(dict(name_en='Kingdom of Bali-Nyonga', name_zh='巴利—尼翁加王国', founder_en='Nyongpasi Fonyonga I', founder_zh='尼翁帕西·福尼翁加一世', evidence_tier='B'),
    [SP(1850, 1891, CA, XA, PB, SRC_GF,
        'The Chamba kingdom of Bali-Nyonga in the Bamenda Grassfields (S314 C024; R2 a; D2 a). The Bali-Chamba, horsemen from the Adamawa plateau, split '
        'into several bands after the death of their leader Gawolbe; the band of the queen Nyonga and her son Nyongpasi Fonyonga I settled on the present '
        'site about 1850, subjugated Bali-Kontan and incorporated the Baku and the Kenyang (UP thesis). F3 met: under Galega I (1851–1901) Bali-Nyonga '
        'conquered many of the independent Widekum villages around it (Chilver and Kaberry) and fielded some 6,000 soldiers. Zintgraff reached Bali on 16 '
        'January 1889 and founded the station of Baliburg; a German-led Bali force attacked Mankon (31 January 1891); D3 a: ends with the treaty of 23 August '
        '1891, by which Galega "formally surrendered powers of execution and war-making to the Germans" in return for suzerainty over the surrounding peoples '
        '(Chilver), R4 a. Nominal start: c. 1830 (Fonyonga I\'s leadership of the band after Nyonga\'s death). Nominal end: 1901 (Galega I died under German '
        'rule; the Fon of Bali-Nyonga remains a traditional ruler). Evidence tier B (I4 v1.24): first contemporary record 1889 (Zintgraff), after the midpoint '
        '(1870).',
        '巴门达草原区昌巴人之巴利—尼翁加王国（S314 C024；R2 a；D2 a）。来自阿达马瓦高原之巴利—昌巴骑手于其首领加沃尔贝死后分为数部；女王尼翁加与其子尼翁帕西·福尼翁加一世'
        '一部约1850年定居今址，征服巴利—孔坦并吸纳巴库与肯扬人（比勒陀利亚大学论文）。符合F3：加莱加一世（1851—1901年）时巴利—尼翁加征服周围许多独立之维德昆村落（奇尔弗与卡伯里），'
        '拥兵约六千。津特格拉夫于1889年1月16日抵巴利并建巴利堡站；德国人率领之巴利军进攻曼孔（1891年1月31日）；D3 a：以1891年8月23日条约而止，据之加莱加“正式将处决与作战之权交予'
        '德国人”，以换取对周围诸族之宗主权（奇尔弗），R4 a。名义起始：约1830年（尼翁加死后福尼翁加一世领其部众）。名义终止：1901年（加莱加一世卒于德国统治下；巴利—尼翁加丰至今为'
        '传统统治者）。证据等级B（I4 v1.24）：最早同时代记载为1889年（津特格拉夫），在中点（1870年）之后。')],
    [P(1850, 1891, 'Settlement and Galega\'s conquests', '定居与加莱加之征服',
       'From the settlement at Bali (c. 1850): Bali-Kontan, the Baku and the Kenyang incorporated, Galega I\'s wars on the Widekum villages, Zintgraff and Baliburg (1889), the attack on Mankon, until the treaty of 23 August 1891.',
       '自定居巴利（约1850年）起：吸纳巴利—孔坦、巴库与肯扬人，加莱加一世对维德昆村落之战，津特格拉夫与巴利堡（1889年），进攻曼孔，至1891年8月23日条约止。')],
    SRC_GF, 'S314 C024 tested by F3, passed (D2 a, D3 a, W12): the Kingdom of Bali-Nyonga, c. 1850–1891', 'CMR')

RBB = ADD(dict(name_en='Sultanate of Rey Bouba', name_zh='雷布巴苏丹国', founder_en='Bouba Ndjidda', founder_zh='布巴·恩吉达', evidence_tier='B',
               enwiki='Sultanate of Rey Bouba'),
    [SP(1837, 1901, CA, XA, PB, SRC_CS,
        'The Fulani lamidate of Rey Bouba on the upper Benue, south of Garoua (S314 C032; D4 a). Bouba Ndjidda, whose Yillaga Fulani took Rey (1798/1804), '
        'held a banner from Modibbo Adama of Yola and so began as a member of the Adamawa emirate under the Sokoto flag (X1286); he did not recognise Adama\'s '
        'authority (IRD), asked Sokoto to recognise his independence and, refused, withstood the wars and sieges of his capital by Yola (1836 and 1837) and '
        'defeated them: counted from 1837 as a breakaway (S297 R1 a: its own war for about a year). The lamidos kept their own succession (Sayhou\'s failed coup '
        'about 1860; Bouba Jirum c. 1866) and their own wars on the Mbum, the Baya and Nguew, making Rey Bouba larger than Belgium and one of the three strongest '
        'states of Adamawa; tribute to Yola until 1901 is no failure. Ends when the Germans bombarded and took Rey (1901), Mal Hamadou fled, and the Germans '
        'installed Bouba Djama (V1). Nominal start: 1798 (Bouba Ndjidda at Rey; 1804 in WorldStatesmen). Nominal end: 1945 (Bouba Djama, under German and '
        'French rule; the lamidate continues as a traditional office). Evidence tier B (I4 v1.24): the first contemporary record I can name is the German '
        'expeditions of the 1890s (general knowledge: Uechtritz and Passarge, 1893, not read this session), after the midpoint (1869).',
        '贝努埃河上游加鲁阿以南之雷布巴富拉尼拉米达国（S314 C032；D4 a）。布巴·恩吉达之伊拉加富拉尼人取雷城（1798/1804年），受约拉之莫迪博·阿达马授旗，故初为索科托旗下阿达马瓦'
        '酋长国之成员（X1286）；其不承认阿达马之权威（IRD），请索科托承认其独立，遭拒后抵御约拉之战争及对其都城之围攻（1836与1837年）并击败之：依分离（S297 R1 a：自主交战约一年）自1837年'
        '起算。诸拉米多保有自身继承（约1860年赛胡政变未遂；约1866年布巴·吉鲁姆）及对姆布姆、巴亚与恩格乌之战争，使雷布巴大于比利时，为阿达马瓦三强之一；至1901年向约拉纳贡不构成不符。'
        '德国炮击并攻取雷城（1901年），马勒·哈马杜出逃，德国立布巴·贾马（V1）而止。名义起始：1798年（布巴·恩吉达据雷城；WorldStatesmen作1804年）。名义终止：1945年（布巴·贾马，'
        '历德国与法国统治；拉米达国作为传统职位延续）。证据等级B（I4 v1.24）：我能举出之最早同时代记载为1890年代德国远征（一般知识：1893年于赫特里茨与帕萨格，本次未读），'
        '在中点（1869年）之后。')],
    [P(1837, 1866, 'Bouba Ndjidda\'s autonomy', '布巴·恩吉达之自主',
       'From the defeat of Yola\'s sieges (1837): the conquests of Béré, Mayo Njarendi, Balda and Wouro-Mayo, the founding of Tcholliré, Sayhou\'s failed coup, until Bouba Ndjidda\'s death (c. 1866).',
       '自击败约拉之围攻（1837年）起：征服贝雷、马约恩贾伦迪、巴尔达与乌罗马约，建乔利雷，赛胡政变未遂，至布巴·恩吉达之死（约1866年）止。'),
     P(1866, 1899, 'Reign of Bouba Jirum', '布巴·吉鲁姆之治',
       'From Bouba Jirum\'s accession (c. 1866): the princes\' conspiracy put down, wars on Nguew and the Baya of Mbéré, Tcholliré completed, until his assassination by his sons (1899).',
       '自布巴·吉鲁姆即位（约1866年）起：平定诸王子之阴谋，对恩格乌与姆贝雷巴亚人之战，乔利雷建成，至其为诸子所弑（1899年）止。'),
     P(1899, 1901, 'Mal Hamadou and the German conquest', '马勒·哈马杜与德国征服',
       'From Bouba Jirum\'s death (1899): Mal Hamadou\'s short reign, until the German capture of Rey (1901).',
       '自布巴·吉鲁姆之死（1899年）起：马勒·哈马杜之短暂统治，至德国攻取雷城（1901年）止。',
       short=('the last two years before the German capture of Rey', '德国攻取雷城前之最后两年'))],
    SRC_CS, 'S314 C032 tested, passed (D4 a, W12): the Sultanate of Rey Bouba, 1837–1901', 'CMR;TCD;CAF')

BEL = ADD(dict(name_en='Kingdom of Bell', qualifier_en='Duala', name_zh='贝尔王国', qualifier_zh='杜阿拉', founder_en='', founder_zh='', evidence_tier='A'),
    [SP(1788, 1884, CA, XA, PB, SRC_CS,
        'The kingdom of the Bell (Bonanjo, Bonadoo) lineage of the Duala on the Wouri estuary (S314 C026; D5 a). The Duala, middlemen of the Cameroons '
        'river trade from the 16th century, had a senior chief by European accounts; Monneba (fl. c. 1630, in Dutch sources) is the only ruler named in the '
        'first century and a half of contact. Counted from Doo a Makongo ("King George"), the senior chief of the 1780s (fl. 1788–90 in British traders\' '
        'accounts, Austen and Derrick), and his son Bele a Doo, the eponymous King Bell, whose line founded Bonanjo (1792, WorldStatesmen). In 1814 Ngando '
        'a Kwa of the Bonambela line claimed equal standing as King Akwa (a polity from 1814); the Bell kings signed the British anti-slave-trade treaties '
        '(1841) and Ndumbe Lobe Bell (from 1858) the German treaty of 12 July 1884 with Nachtigal. Ends in 1884 (R4 a): the German navy suppressed Lock '
        'Priso\'s rising against the treaty (December 1884) and Germany governed Kamerunstadt from 1885. Nominal end: 1897 (Ndumbe Lobe Bell died; the Bell '
        'kings continued as paramount chiefs under Germany and France). Evidence tier A (I4 v1.24): first contemporary record 1788–90 (the British traders\' '
        'accounts of King George), within the first half (midpoint 1836).',
        '武里河口杜阿拉人贝尔（博南乔、博纳杜）支系之王国（S314 C026；D5 a）。杜阿拉人自16世纪为喀麦隆河贸易之中间商，据欧洲记载有一位首席酋长；莫内巴（约1630年，见于荷兰'
        '资料）为接触最初一百五十年间唯一有名之统治者。自1780年代首席酋长多·阿·马孔戈（“乔治王”，英国商人记载1788—90年，奥斯汀与德里克）及其子、贝尔王之名祖贝勒·阿·多起算，'
        '其支系建博南乔（1792年，WorldStatesmen）。1814年博南贝拉支系之恩甘多·阿·夸自称阿夸王，要求平等地位（1814年起为政体）；贝尔诸王签署英国禁奴条约（1841年），恩敦贝·洛贝·'
        '贝尔（1858年起）于1884年7月12日与纳赫蒂加尔签订德国条约。止于1884年（R4 a）：德国海军镇压洛克·普里索反条约之起事（1884年12月），1885年起德国治理喀麦隆城。'
        '名义终止：1897年（恩敦贝·洛贝·贝尔卒；贝尔诸王于德、法治下续为最高酋长）。证据等级A（I4 v1.24）：最早同时代记载为1788—90年（英国商人关于乔治王之记载），'
        '在前半期内（中点1836年）。')],
    [P(1788, 1814, 'Senior chiefs of the Duala', '杜阿拉首席酋长',
       'From King George (fl. 1788): Bele a Doo, the founding of Bonanjo (1792), the Atlantic trade of the Wouri, until the Akwa claim (1814).',
       '自乔治王（1788年）起：贝勒·阿·多，建博南乔（1792年），武里河之大西洋贸易，至阿夸自立（1814年）止。'),
     P(1814, 1858, 'Bell beside Akwa', '与阿夸并立之贝尔',
       'From the Akwa claim (1814): rivalry with Akwa, the British treaties (1841), Saker\'s mission (1845), until Lobe a Bebe\'s death (1858).',
       '自阿夸自立（1814年）起：与阿夸之竞争，英国条约（1841年），萨克传教（1845年），至洛贝·阿·贝贝之死（1858年）止。'),
     P(1858, 1884, 'Reign of Ndumbe Lobe Bell', '恩敦贝·洛贝·贝尔之治',
       'From Ndumbe Lobe\'s accession (1858): the German, French and Spanish traders, the request for British annexation (1881), until the German treaty and the war of December 1884.',
       '自恩敦贝·洛贝即位（1858年）起：德、法、西商人，请求英国兼并（1881年），至德国条约与1884年12月之战止。')],
    SRC_CS, 'S314 C026 tested, passed (D5 a, W12): the Duala kingdom of Bell, c. 1788–1884', 'CMR')

AKW = ADD(dict(name_en='Kingdom of Akwa', qualifier_en='Duala', name_zh='阿夸王国', qualifier_zh='杜阿拉', founder_en='Ngando a Kwa', founder_zh='恩甘多·阿·夸', evidence_tier='A'),
    [SP(1814, 1884, CA, XA, PB, SRC_CS,
        'The kingdom of the Akwa (Bonambela, Bonaku) lineage of the Duala on the Wouri estuary (S314 C026; D5 a). Ngando a Kwa claimed the Bonambela '
        'succession and equal standing with King Bell (1814 by the British trader Jackson, a date Austen and Derrick caution against; WorldStatesmen 1814), '
        'and the Akwa kings ruled their town and its trade apart from Bell: they were the first to sign an anti-slave-trade treaty with Britain (10 June 1840), '
        'asked for British annexation (1879) and signed the German treaty of 12 July 1884. Ends in 1884 with Bell (R4 a). Nominal end: 1916 (Dika Mpondo Akwa, '
        'imprisoned by the Germans and the French; the Akwa line continues as paramount chiefs). Evidence tier A (I4 v1.24): first contemporary record 1814 '
        '(Jackson), within the first half (midpoint 1849).',
        '武里河口杜阿拉人阿夸（博南贝拉、博纳库）支系之王国（S314 C026；D5 a）。恩甘多·阿·夸要求博南贝拉之继承并与贝尔王平等（英国商人杰克逊记为1814年，奥斯汀与德里克提醒勿过信；'
        'WorldStatesmen作1814年），阿夸诸王独立于贝尔治理其城镇与贸易：首先与英国签订禁奴条约（1840年6月10日），请求英国兼并（1879年），并签订1884年7月12日德国条约。与贝尔同止于1884年'
        '（R4 a）。名义终止：1916年（迪卡·姆蓬多·阿夸为德、法两国所囚；阿夸支系续为最高酋长）。证据等级A（I4 v1.24）：最早同时代记载为1814年（杰克逊），在前半期内（中点1849年）。')],
    [P(1814, 1852, 'Akwa I and Akwa II', '阿夸一世与阿夸二世',
       'From Ngando a Kwa\'s claim (1814): Akwa town beside Bell, the treaty with Britain (1840), Akwa II Dikongué, until Mpondo a Ngando (1852).',
       '自恩甘多·阿·夸自立（1814年）起：与贝尔并立之阿夸镇，与英国订约（1840年），阿夸二世迪孔盖，至姆蓬多·阿·恩甘多（1852年）止。'),
     P(1852, 1884, 'Akwa III and Dika Mpondo', '阿夸三世与迪卡·姆蓬多',
       'From Mpondo a Ngando\'s accession (1852): the missions and the new traders, the request for British annexation (1879), until the German treaty (1884).',
       '自姆蓬多·阿·恩甘多即位（1852年）起：传教与新来商人，请求英国兼并（1879年），至德国条约（1884年）止。')],
    SRC_CS, 'S314 C026 tested, passed (D5 a, W12): the Duala kingdom of Akwa, 1814–1884', 'CMR')

ORU = ADD(dict(name_en='Kingdom of Orungu', name_zh='奥伦古王国', founder_en='Reto Ndongo', founder_zh='雷托·恩东戈', evidence_tier='B',
               enwiki='Kingdom of Orungu', wikidata='Q4337218'),
    [SP(1700, 1873, CA, XA, PB, SRC_CS,
        'The Myene-speaking kingdom of the Orungu at Cape Lopez and the Ogooué delta, its seat Sangatanga (S314 C027; D6 a). About twenty clans, one of them '
        'royal, formed a kingdom under a single agamwinboni around 1700, with offices borrowed from Loango; the king taxed the traffic of the Nazareth and São '
        'Mexias channels and brokered the trade with European shipping. Under Renwombi-Mpolo and Rogombé-Mpolo ("Pass-all") Cape Lopez became the main slave '
        'outlet of the northern Gabon coast (c. 1760–1850). Ombango-Rogombe renounced the slave trade (1853) and his successor ceded Cape Lopez and Nazareth '
        'to France by the treaty of 1 June 1862, which France did not act on at Cape Lopez; D6 a: ends with Ntchengue\'s treaty of 1873 granting France a post '
        'on Orungu territory, after which the kingdom disintegrated (R4 a; enwiki, frwiki; WorldStatesmen and the History Files: French protectorate 1873). '
        'Nominal end: 1927 (the kingship abolished by the colonial government). Evidence tier B (I4 v1.24): the first contemporary record naming a king in the '
        'sources read is of Rogombé-Mpolo ("Pass-all", early 19th century), after the midpoint (1786); European ships traded at Cape Lopez from the 16th century.',
        '洛佩斯角与奥果韦河三角洲之奥伦古人米耶内语王国，驻桑加坦加（S314 C027；D6 a）。约二十氏族（其一为王族）约1700年于单一阿加姆温博尼之下组成王国，官制借自洛安果；国王对'
        '拿撒勒与圣梅希亚斯水道之往来征税，并经营与欧洲船只之贸易。伦翁比-姆波洛与罗贡贝-姆波洛（“帕斯奥尔”）时洛佩斯角成为加蓬北部海岸之主要奴隶输出港（约1760—1850年）。'
        '翁班戈-罗贡贝放弃奴隶贸易（1853年），其继任者依1862年6月1日条约将洛佩斯角与拿撒勒割让法国，法国未在洛佩斯角据以行事；D6 a：以1873年恩琴盖准许法国于奥伦古境内设站之条约'
        '而止，此后王国瓦解（R4 a；英文维基、法文维基；WorldStatesmen与History Files：1873年为法国保护国）。名义终止：1927年（殖民政府废除王位）。证据等级B（I4 v1.24）：所读资料中首位'
        '见于同时代记载之国王为罗贡贝-姆波洛（“帕斯奥尔”，19世纪初），在中点（1786年）之后；16世纪起欧洲船只即在洛佩斯角贸易。')],
    [P(1700, 1790, 'Founding kings at Cape Lopez', '洛佩斯角之开国诸王',
       'From the union of the clans under one king (c. 1700): the ivory and dyewood trade, the first slave exports (from the 1760s), until Renwombi-Mpolo (1790).',
       '自诸氏族统一于一王之下（约1700年）起：象牙与染料木贸易，首批奴隶输出（1760年代起），至伦翁比-姆波洛（1790年）止。'),
     P(1790, 1840, 'Renwombi-Mpolo and Pass-all', '伦翁比-姆波洛与帕斯奥尔',
       'From Renwombi-Mpolo (1790): royal authority centred at Sangatanga, the slave trade at its height with the Fernan Vaz supply, until Rogombé-Mpolo\'s death (1840).',
       '自伦翁比-姆波洛（1790年）起：王权集中于桑加坦加，费尔南瓦斯供奴下之奴隶贸易极盛，至罗贡贝-姆波洛之死（1840年）止。'),
     P(1840, 1862, 'Ombango-Rogombe', '翁班戈-罗贡贝',
       'From Ombango-Rogombe (1840): the contraband trade to Brazil, the renunciation of the slave trade (1853), until the treaty of cession (1862).',
       '自翁班戈-罗贡贝（1840年）起：向巴西之走私贸易，放弃奴隶贸易（1853年），至割让条约（1862年）止。'),
     P(1862, 1873, 'Cession and the French post', '割让与法国设站',
       'From the treaty of cession (1862): Ndebulia-Rogombe and Ntchengue, the end of slaving revenue, until the treaty granting France a post (1873).',
       '自割让条约（1862年）起：恩德布利亚-罗贡贝与恩琴盖，奴隶贸易收入断绝，至准许法国设站之条约（1873年）止。')],
    SRC_CS, 'S314 C027 tested, passed (D6 a, W12): the Kingdom of Orungu, c. 1700–1873', 'GAB')

ALL_NEW = [NSO, KOM, BAF, BAL, RBB, BEL, AKW, ORU]
ALL = [BAM] + ALL_NEW
SRC = {BAM: SRC_BAM, NSO: SRC_GF, KOM: SRC_GF, BAF: SRC_GF, BAL: SRC_GF, RBB: SRC_CS, BEL: SRC_CS, AKW: SRC_CS, ORU: SRC_CS}
for p_ in ALL_NEW:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 4. re-phasing Bamum (§1a)
d.rephase(BAM, [
    P(1394, 1757, 'Early mfons at Foumban', '丰班之早期诸姆丰',
      'From Nchare Yen\'s founding (c. 1394): the Mben absorbed and their language adopted, nine kings remembered for nothing special, Koutou, until Mbuembue (1757).',
      '自恩查雷·延立国（约1394年）起：吸纳姆本人并采其语言，九王无事可述，库图，至姆布翁布奥（1757年）止。',
      long_=('the traditional reigns before the first conquests', '首次征服以前之传统诸王')),
    P(1757, 1814, 'Mbuembue\'s conquests', '姆布翁布奥之征服',
      'From Mbuembue\'s accession (1757): the first expansion "with blood and black iron", the conquered chiefdoms absorbed and resettled, until his death (1814).',
      '自姆布翁布奥即位（1757年）起：以“鲜血与黑铁”首度扩张，被征服酋邦遭吞并与迁徙，至其死（1814年）止。'),
    P(1814, 1865, 'Disputed successions and Ngouhouo', '继承纷争与恩古乌奥',
      'From Mbuembue\'s death (1814): Mbetnkom, the boy Mbienkuo, the court leader Ngouhouo, the Fulani repulsed at the trench of Foumban (1820s), until Nsangou (1865).',
      '自姆布翁布奥之死（1814年）起：姆贝特科姆，幼主姆贝库奥，廷臣首领恩古乌奥，于丰班壕沟击退富拉尼人（1820年代），至恩桑古（1865年）止。'),
    P(1865, 1889, 'Reign of Nsangou', '恩桑古之治',
      'From Nsangou\'s accession (1865): the restoration of Mbuembue\'s line, the war with Nso\', until Nsangou\'s death in battle (1888/89).',
      '自恩桑古即位（1865年）起：恢复姆布翁布奥世系，与恩索之战，至恩桑古战死（1888/89年）止。'),
    P(1889, 1902, 'Njapdunke\'s regency and Njoya', '恩贾普敦凯摄政与恩乔亚',
      'From Nsangou\'s death (1889): Njapdunke\'s regency to about 1895, Njoya\'s rule and his script (1895–1900), until the Germans at Foumban (1902).',
      '自恩桑古之死（1889年）起：恩贾普敦凯摄政至约1895年，恩乔亚之治及其文字（1895—1900年），至德国人抵丰班（1902年）止。')],
    source=SRC_BAM, reason='S3-G14-B3: re-phased by reigns and the expansion (§1a)')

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

# --- Bamum: enwiki "List of rulers of the Bamum" (= the legacy dates); WorldStatesmen from Koutou (1672)
MF = 'title.mfon'
NOWS = ('enwiki list {0}; not in WorldStatesmen, which begins with Koutou; a reconstruction from the tradition', '英文维基列表作{1}；WorldStatesmen自库图始列，未载；据传说重建')
for rid, s, e, ytxt, ztxt in [('R013839', 1418, 1461, '1418–1461', '1418—1461年'), ('R013840', 1461, 1498, '1461–1498', '1461—1498年'),
                              ('R013841', 1498, 1519, '1498–1519', '1498—1519年'), ('R013842', 1519, 1544, '1519–1544', '1519—1544年'),
                              ('R013843', 1544, 1568, '1544–1568', '1544—1568年'), ('R013844', 1568, 1590, '1568–1590', '1568—1590年'),
                              ('R013845', 1590, 1629, '1590–1629', '1590—1629年'), ('R013846', 1629, 1682, '1629–1682', '1629—1682年')]:
    chk(BAM, rid, s, e, DP, NOWS[0].format(ytxt), NOWS[1].format(ytxt, ztxt), MF)
chk(BAM, 'R013838', 1394, 1418, DP, 'enwiki list 1394–1418; the founder of tradition, a Tikar prince who crushed some 18 rulers; not in WorldStatesmen (founding 1394 only)',
    '英文维基列表作1394—1418年；传说中之开国者，击败约十八位统治者之提卡尔王子；WorldStatesmen仅载1394年立国', MF)
chk(BAM, 'R013847', 1682, 1757, DP, 'enwiki list 1682–1757; WorldStatesmen 1672–1757 (the first fon it dates)', '英文维基列表作1682—1757年；WorldStatesmen作1672—1757年（其首位有年代之丰）', MF, ep=XA)
chk(BAM, 'R013848', 1757, 1814, PB, 'enwiki list and WorldStatesmen 1757–1814; the first conqueror; repelled the Fulani (1820s in the enwiki text, which conflicts with his dates)',
    '英文维基列表与WorldStatesmen作1757—1814年；首位征服者；击退富拉尼人（英文维基正文作1820年代，与其年代相抵）', MF, sp=XA, ep=XA)
chk(BAM, 'R013849', 1814, 1817, PB, 'enwiki list and WorldStatesmen 1814–1817 (Mbetnkom in the enwiki text); killed in a hunting exercise', '英文维基列表与WorldStatesmen作1814—1817年（英文维基正文作姆贝特科姆）；死于狩猎操练', MF, sp=XA, ep=XA)
chk(BAM, 'R013850', 1817, 1818, PB, 'enwiki list and WorldStatesmen 1817–1818; a boy killed by his court', '英文维基列表与WorldStatesmen作1817—1818年；为廷臣所杀之幼主', MF, sp=XA, ep=XA)
chk(BAM, 'R013851', 1818, 1865, DP, 'enwiki list 1818–1865; WorldStatesmen 1818–1863; the leader of the court, not of Mbuembue\'s house, later driven out (enwiki text)',
    '英文维基列表作1818—1865年；WorldStatesmen作1818—1863年；廷臣首领，非姆布翁布奥家族，后被逐（英文维基正文）', MF, sp=XA)
chk(BAM, 'R013852', 1865, 1889, DP, 'enwiki list 1865–1889; WorldStatesmen 1863–1889; killed in the war with Nso\' (1888 in "Ibrahim Njoya"); Ngoungoure\'s thirty minutes (1865) not entered',
    '英文维基列表作1865—1889年；WorldStatesmen作1863—1889年；战死于与恩索之战（《易卜拉欣·恩乔亚》作1888年）；恩贡古雷三十分钟之统治（1865年）不录入', MF, ep=XA)
chk(BAM, 'R013853', 1889, 1902, PB, 'enwiki list and WorldStatesmen from 1889 ("Ibrahim Njoya": 1886 or 1887); under his mother\'s regency to about 1895; reigned on under German and French rule until deposed (1923; died 1933); the row ends with the polity (1902)',
    '英文维基列表与WorldStatesmen作1889年起（《易卜拉欣·恩乔亚》作1886或1887年）；约1895年前由其母摄政；此后于德、法治下续位至被废（1923年；1933年卒）；本行止于政体终止（1902年）', MF, sp=XA, ep=XA)
add(BAM, 'Njapdunke', '恩贾普敦凯', 1889, 1895, PB, 'WorldStatesmen regent 1889–1895 (Njapudunke); "Ibrahim Njoya": Njoya\'s mother, regent until he came of age (1895); the "Kingdom of Bamum" text has her rule with her lover and be removed',
    'WorldStatesmen作1889—1895年摄政（恩贾普敦凯）；《易卜拉欣·恩乔亚》：恩乔亚之母，摄政至其成年（1895年）；《巴穆姆王国》正文谓其与情人共治后被废', 'title.queen_regent', sp=XA, role='regent')

# --- Nso': WorldStatesmen "Nso (Nsaw)"; enwiki "Nso people" (no list)
FN = 'title.fon'
add(NSO, 'Sango I', '桑戈一世', 1665, 1680, DP, 'WorldStatesmen c. 1665 – c. 1680, followed by a regency (1680–1700); the first fon dated in the list', 'WorldStatesmen作约1665年—约1680年，其后摄政（1680—1700年）；王表中首位有年代之丰', FN)
add(NSO, 'Yiir', '伊尔', 1700, 1720, DP, 'WorldStatesmen 1700–1720', 'WorldStatesmen作1700—1720年', FN)
add(NSO, 'Ndzefon', '恩泽丰', 1720, '', DP, 'WorldStatesmen from 1720, end unknown', 'WorldStatesmen作1720年起，终年不详', FN, ep=UN)
add(NSO, 'Sango II', '桑戈二世', '', 1800, DP, 'WorldStatesmen to 1800, start unknown', 'WorldStatesmen作至1800年，起年不详', FN, sp=UN)
add(NSO, 'Sehm I', '塞姆一世', 1800, 1840, DP, 'WorldStatesmen 1800–1840 (Seembum I)', 'WorldStatesmen作1800—1840年（塞姆布姆一世）', FN)
add(NSO, 'Taamanjo', '塔曼乔', 1840, 1875, DP, 'WorldStatesmen 1840–1875 (Tar Manjong)', 'WorldStatesmen作1840—1875年（塔尔·曼琼）', FN)
add(NSO, 'Sehm II', '塞姆二世', 1875, 1906, PB, 'WorldStatesmen 1875–1907 (Kimforkir Kee Cison Sehm II); the fon of the war with Bamum and of the German expedition (1906); the row ends with the polity',
    'WorldStatesmen作1875—1907年（金福基尔·凯·西松·塞姆二世）；与巴穆姆之战及德国远征（1906年）时之丰；本行止于政体终止', FN, ep=XA)

# --- Kom: WorldStatesmen "Kom"; Nkwi (Jinabo I the first fon)
for en, zh, s, e, cert, nen, nzh, sp, ep in [
        ('Jinabo I', '吉纳博一世', 1755, 1785, DP, 'WorldStatesmen c. 1755–1785 (Njinabo); Nkwi: the first Fon of Kom, son of Nandong', 'WorldStatesmen作约1755—1785年（恩吉纳博）；恩奎：科姆首位丰，南东之子', CA, CA),
        ('Kumanbong', '库曼邦', 1785, 1805, DP, 'WorldStatesmen 1785–1805; the usurper Ekwu\'s six months (1785) not entered separately', 'WorldStatesmen作1785—1805年；篡位者埃库之六个月（1785年）不另录', CA, CA),
        ('Nkuo', '恩库奥', 1805, 1825, DP, 'WorldStatesmen 1805–1825', 'WorldStatesmen作1805—1825年', CA, CA),
        ('Nkwain', '恩奎因', 1825, 1840, DP, 'WorldStatesmen 1825–1840', 'WorldStatesmen作1825—1840年', CA, CA),
        ('Tufoyn', '图丰', 1840, 1855, DP, 'WorldStatesmen 1840–1855', 'WorldStatesmen作1840—1855年', CA, CA),
        ('Kemeng', '凯孟', 1855, 1865, DP, 'WorldStatesmen 1855–1865', 'WorldStatesmen作1855—1865年', CA, CA),
        ('Yuh I', '尤一世', 1865, 1905, PB, 'WorldStatesmen 1865–1912 (b. c. 1853); the fon of the Kom–German war (1904–1905); the row ends with the polity', 'WorldStatesmen作1865—1912年（约生于1853年）；科姆—德国战争（1904—1905年）时之丰；本行止于政体终止', CA, XA)]:
    add(KOM, en, zh, s, e, cert, nen, nzh, FN, sp=sp, ep=ep)

# --- Bafut: WorldStatesmen "Bafut"; enwiki "Fon of Bafut", "Bafut Wars"
add(BAF, 'Ngwa Abi-Fu', '恩瓦·阿比-富', 1708, 1752, DP, 'WorldStatesmen 1708–1752 (Sulem); the sixth fon after Firloo', 'WorldStatesmen作1708—1752年（苏莱姆）；菲尔卢之后第六位丰', FN, sp=XA, ep=XA)
add(BAF, 'Tumfong', '通丰', 1752, 1799, DP, 'WorldStatesmen 1752–1799 (Njwabi)', 'WorldStatesmen作1752—1799年（恩瓦比）', FN, sp=XA, ep=XA)
add(BAF, 'Achirimbi I', '阿奇林比一世', 1852, 1884, DP, 'WorldStatesmen c. 1852 – c. 1884; other lists 1799–1852 or to c. 1884 (enwiki tables); fons between 1799 and 1852 not known',
    'WorldStatesmen作约1852年—约1884年；他表作1799—1852年或至约1884年（英文维基表格）；1799至1852年间之丰不详', FN)
add(BAF, 'Abumbi I', '阿本比一世', 1884, 1907, PB, 'WorldStatesmen c. 1884 – August 1932 (or from 1852 in other lists); received Zintgraff (1889); exiled by the Germans to Douala for a year (1907) and reinstated; the row ends with the polity',
    'WorldStatesmen作约1884年—1932年8月（他表或作1852年起）；接待津特格拉夫（1889年）；为德国流放杜阿拉一年（1907年）后复位；本行止于政体终止', FN, ep=XA)

# --- Bali-Nyonga: WorldStatesmen "Bali-Nyonga"; Chilver and Kaberry; UP thesis
add(BAL, 'Nyongpasi Fonyonga I', '尼翁帕西·福尼翁加一世', 1850, 1851, PB, 'WorldStatesmen 1830–1851; settled the band at Bali and subjugated Bali-Kontan, dying a year later (UP thesis); the row starts with the polity (c. 1850)',
    'WorldStatesmen作1830—1851年；率部定居巴利并征服巴利—孔坦，一年后卒（比勒陀利亚大学论文）；本行始于政体起始（约1850年）', FN, ep=XA)
add(BAL, 'Galega I', '加莱加一世', 1851, 1891, CT, 'WorldStatesmen 1851–1901; Chilver and Kaberry: founded the chiefdom c. 1850 and had conquered many neighbours by 1889; signed the treaty with Zintgraff (23 August 1891); the row ends with the polity',
    'WorldStatesmen作1851—1901年；奇尔弗与卡伯里：约1850年建酋邦，至1889年已征服众多邻邦；与津特格拉夫订约（1891年8月23日）；本行止于政体终止', FN, sp=XA, ep=XA)

# --- Rey Bouba: enwiki "Sultanate of Rey Bouba" (its list); WorldStatesmen "Rey Bouba"
LM = 'title.lamido'
add(RBB, 'Bouba Ndjidda', '布巴·恩吉达', 1837, 1866, DP, 'enwiki 1798–1866; WorldStatesmen 1804–1840 and 1845–1850 with Bouba Yerima Sayhou between (1840–1845); enwiki: Sayhou\'s coup about 1860 failed; the row starts with the polity (1837)',
    '英文维基作1798—1866年；WorldStatesmen作1804—1840与1845—1850年，其间为布巴·耶里马·赛胡（1840—1845年）；英文维基：赛胡约1860年政变未遂；本行始于政体起始（1837年）', LM, sp=XA)
add(RBB, 'Bouba Jirum', '布巴·吉鲁姆', 1866, 1899, DP, 'enwiki c. 1866–1899; WorldStatesmen 1850–1899 (Bouba Djiroum); assassinated by his sons', '英文维基作约1866—1899年；WorldStatesmen作1850—1899年（布巴·吉鲁姆）；为诸子所弑', LM, ep=XA)
add(RBB, 'Mal Hamadou', '马勒·哈马杜', 1899, 1901, PB, 'enwiki 1899–1901; WorldStatesmen 1899–1901 (Mallam Soule); fled when the Germans took Rey ("Adamawa Wars")', '英文维基作1899—1901年；WorldStatesmen作1899—1901年（马拉姆·苏莱）；德国攻取雷城时出逃（《阿达马瓦战争》）', LM, sp=XA, ep=XA)

# --- Bell: enwiki "List of rulers of the Duala" (after Austen and Derrick); WorldStatesmen "Bonanjo (Douala)"
KG = 'title.king'
add(BEL, 'Doo a Makongo', '多·阿·马孔戈', 1788, 1792, PB, 'enwiki: "Joss or George", senior chief, flourished 1788–90 (Austen and Derrick); not in WorldStatesmen, which begins with Bell I (1792)',
    '英文维基：“乔斯或乔治”，首席酋长，活跃于1788—90年（奥斯汀与德里克）；WorldStatesmen自贝尔一世（1792年）始列，未载', KG, sp=FL, alt_name_en='King George', alt_name_zh='乔治王')
add(BEL, 'Bele a Doo', '贝勒·阿·多', 1792, 1812, DP, 'WorldStatesmen 1792–1812 ("Bell I Bébé Belle", b. 1768); enwiki: the eponymous King Bell, born c. 1750, chosen as his father\'s successor, followed by Bebe a Bele before Lobe a Bebe (a generation WorldStatesmen does not have)',
    'WorldStatesmen作1792—1812年（“贝尔一世贝贝·贝勒”，生于1768年）；英文维基：贝尔王之名祖，约生于1750年，被选为其父继承人，其后为贝贝·阿·贝勒，再为洛贝·阿·贝贝（WorldStatesmen缺此一代）', KG, alt_name_en='Bell I', alt_name_zh='贝尔一世')
add(BEL, 'Lobe a Bebe', '洛贝·阿·贝贝', 1812, 1858, DP, 'WorldStatesmen 1812–1858 (b. 1778); enwiki: "young in 1842", died 1858; signed the British treaty (1841)',
    'WorldStatesmen作1812—1858年（生于1778年）；英文维基：“1842年尚年轻”，1858年卒；签署英国条约（1841年）', KG, ep=XA, alt_name_en='Bell II', alt_name_zh='贝尔二世')
add(BEL, 'Ndumbe Lobe Bell', '恩敦贝·洛贝·贝尔', 1858, 1884, CT, 'enwiki c. 1858–1897; WorldStatesmen 1858–1897 (Bell III); signed the German treaty (12 July 1884); the row ends with the polity',
    '英文维基作约1858—1897年；WorldStatesmen作1858—1897年（贝尔三世）；签署德国条约（1884年7月12日）；本行止于政体终止', KG, ep=XA)
# --- Akwa: enwiki "List of rulers of the Duala"; WorldStatesmen "Bonaku (Akwa)"
add(AKW, 'Ngando a Kwa', '恩甘多·阿·夸', 1814, 1846, PB, 'enwiki 1814(?)–1846, flourished 1814 (Jackson); WorldStatesmen 1814–1846 (b. 1777)', '英文维基作1814（？）—1846年，1814年活跃（杰克逊）；WorldStatesmen作1814—1846年（生于1777年）', KG, ep=XA, alt_name_en='Akwa I', alt_name_zh='阿夸一世')
add(AKW, 'Dikongué ma Ngando', '迪孔盖·马·恩甘多', 1847, 1852, PB, 'WorldStatesmen January 1847 – 1852; not in the enwiki list, which omits several brief reigns', 'WorldStatesmen作1847年1月—1852年；英文维基列表未载（其略去数位短暂在位者）', KG, sp=XA, ep=XA, alt_name_en='Akwa II', alt_name_zh='阿夸二世')
add(AKW, 'Mpondo a Ngando', '姆蓬多·阿·恩甘多', 1852, 1878, PB, 'WorldStatesmen 8 March 1852 – August 1878; enwiki: mid-19th century', 'WorldStatesmen作1852年3月8日—1878年8月；英文维基：19世纪中叶', KG, sp=XA, ep=XA, alt_name_en='Akwa III', alt_name_zh='阿夸三世')
add(AKW, 'Dika Mpondo Akwa', '迪卡·姆蓬多·阿夸', 1878, 1884, CT, 'WorldStatesmen November 1878 – 1907; enwiki: in power by 1879; signed the German treaty (1884); the row ends with the polity',
    'WorldStatesmen作1878年11月—1907年；英文维基：1879年已在位；签署德国条约（1884年）；本行止于政体终止', KG, sp=XA, ep=XA)

# --- Orungu: WorldStatesmen "Orungu"; enwiki "Kingdom of Orungu" and its list; the History Files
AG = 'title.agamwinboni'
for en, zh, s, e, cert, nen, nzh, sp, ep in [
        ('Reto Ndongo', '雷托·恩东戈', 1700, 1730, DP, 'WorldStatesmen and the History Files c. 1700 – c. 1730 (b. c. 1670)', 'WorldStatesmen与History Files作约1700年—约1730年（约生于1670年）', CA, CA),
        ('Ndebulia Mbura', '恩德布利亚·姆布拉', 1730, '', DP, 'WorldStatesmen from c. 1730, end unknown', 'WorldStatesmen作约1730年起，终年不详', CA, UN),
        ('Renjangue Ndongo', '伦让盖·恩东戈', '', 1750, DP, 'WorldStatesmen to c. 1750, start unknown; Renkondje (c. 1750, a short reign) not entered', 'WorldStatesmen作至约1750年，起年不详；伦孔杰（约1750年，在位短暂）不录入', UN, CA),
        ('Ngwerangu\'Iwono', '恩圭兰古·伊沃诺', 1750, 1790, DP, 'WorldStatesmen c. 1750–1790; Ndombe (1790, a short reign) not entered', 'WorldStatesmen作约1750—1790年；恩东贝（1790年，在位短暂）不录入', CA, XA),
        ('Renwombi-Mpolo', '伦翁比-姆波洛', 1790, 1810, PB, 'WorldStatesmen 1790–1810 (Reombi "Mpolo"); enwiki: late 18th century, consolidated Orungu paramountcy and centred royal authority at Sangatanga', 'WorldStatesmen作1790—1810年（雷翁比“姆波洛”）；英文维基：18世纪末，巩固奥伦古之宗主权，王权集中于桑加坦加', XA, XA),
        ('Rogombé-Mpolo', '罗贡贝-姆波洛', 1810, 1840, PB, 'WorldStatesmen 1810–1840 (Ogul\'Issogwe, Pasol); enwiki c. 1810–1840, "Pass-all" to European traders', 'WorldStatesmen作1810—1840年（奥古尔伊索圭，帕索尔）；英文维基作约1810—1840年，欧洲商人称“帕斯奥尔”', XA, XA),
        ('Ombango-Rogombe', '翁班戈-罗贡贝', 1840, 1862, PB, 'WorldStatesmen 1840–1862 (Pascal); enwiki: fl. 1853, renounced the slave trade', 'WorldStatesmen作1840—1862年（帕斯卡尔）；英文维基：1853年在位，放弃奴隶贸易', XA, XA),
        ('Ndebulia-Rogombe', '恩德布利亚-罗贡贝', 1862, 1865, PB, 'WorldStatesmen and the enwiki list 1862–1865; the treaty of cession (1862)', 'WorldStatesmen与英文维基列表作1862—1865年；割让条约（1862年）', XA, XA),
        ('Ntchengue', '恩琴盖', 1865, 1873, PB, 'WorldStatesmen and the enwiki list 1865–1882 (Ncege, Ranyonyuna); signed the treaty granting France a post (1873); the row ends with the polity', 'WorldStatesmen与英文维基列表作1865—1882年（恩采盖，拉尼奥纽纳）；签署准许法国设站之条约（1873年）；本行止于政体终止', XA, XA)]:
    add(ORU, en, zh, s, e, cert, nen, nzh, AG, sp=sp, ep=ep, **({'alt_name_en': 'Pass-all', 'alt_name_zh': '帕斯奥尔'} if en == 'Rogombé-Mpolo' else {}))


# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=CA, ep=XA):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Bamum
A(BAM, 'government_type', 'gov.mon', '', 1394, 1902, 'Mfons with the palace societies (ngiri for princes, mitngu for all) and retainers recruited from twins and the sons of princesses', '姆丰与宫廷会社（王子之恩吉里、众人之米特恩古）及自双胞胎与公主之子中招募之侍从', cert=CT)
A(BAM, 'language', 'lang.bamum', 'official', 1394, 1902, 'Bamum (Shüpamom), the language of the conquered Mben adopted by the Tikar founders; written in Njoya\'s script from about 1900', '巴穆姆语，提卡尔开国者所采被征服之姆本人语言；约1900年起以恩乔亚文字书写', cert=CT)
A(BAM, 'ethnic_group', 'eth.bamum', 'ruling', 1394, 1902, 'The Bamum (Mbum) with a Tikar-descended royal house', '巴穆姆人，王族为提卡尔后裔', cert=CT)
A(BAM, 'religion', 'rel.bamum_religion', 'official', 1394, 1902, 'The royal ancestor cult and the palace societies; Njoya\'s turn to Islam is dated 1897 or 1916 in the sources read', '王室祖先崇拜与宫廷会社；恩乔亚皈依伊斯兰之年，所读资料作1897或1916年', cert=CT)
A(BAM, 'capital', 'place.foumban', 'seat', 1394, 1902, 'Foumban (Mfomben), walled and ditched against the Fulani', '丰班（姆丰本），筑墙挖壕以防富拉尼人', cert=CT)
# the Grassfields kingdoms
for pid_, s, e, lang, eth, cap, gnote, lnote, enote, cnote in [
        (NSO, 1665, 1906, 'lang.lamnso', 'eth.nso', 'place.kumbo', ('The Fon with the seven Vibai, the Ngwerong (which enthrones him) and the princes\' Ngiri; subordinate fons under his paramountcy', '丰与七位维拜、拥立之恩圭荣及王子之恩吉里；附属诸丰奉其为宗主'),
         ('Lamnso\'', '兰恩索语'), ('The Nso\', with the subordinate Nkar, Nseh, Gwan, Oku and Mbiame', '恩索人，及附属之恩卡尔、恩塞、关、奥库与姆比亚梅'), ('Kimbo\' (Kumbo), the capital from the late 18th century', '金博（昆博），18世纪末起为都')),
        (KOM, 1755, 1905, 'lang.kom_cameroon', 'eth.kom_cameroon', 'place.laikom', ('The Fon with the Kwifoyn, the executive society, and the council of elders (nchidoh); matrilineal succession', '丰与执行会社奎丰及长老会议（恩奇多）；母系继承'),
         ('Kom (Itangikom)', '科姆语'), ('The Kom, with the vassal chiefdoms of the Belo valley', '科姆人，及贝洛河谷之附庸酋邦'), ('Laikom', '莱科姆')),
        (BAF, 1708, 1907, 'lang.fut', 'eth.bafut', 'place.bafut', ('The Fon with the Kwifor council of kingmakers, the queen mother (Mamfor) and the atangchuo of the villages', '丰与拥立者会议奎福尔、王太后（马姆福尔）及诸村之阿坦丘'),
         ('Bafut (Fut)', '巴富特语'), ('The Bafut of the Mumala\'a, the ridge and the lower villages', '穆马拉、山脊与下方诸村之巴富特人'), ('Bafut, the palace moved from Mbebeli', '巴富特，王宫自姆贝贝利迁来')),
        (BAL, 1850, 1891, 'lang.mungaka', 'eth.chamba', 'place.bali_nyonga', ('The Fo\'o with the Chamba war-lords and the incorporated sub-chiefs', '福奥与昌巴军事首领及被吸纳之副酋长'),
         ('Mungaka, the language of the court', '蒙加卡语，宫廷语言'), ('The Bali-Chamba with the incorporated Bali-Kontan, Baku and Kenyang', '巴利—昌巴人，及被吸纳之巴利—孔坦、巴库与肯扬人'), ('Bali-Nyonga (Ntanfoang)', '巴利—尼翁加（恩坦丰）'))]:
    A(pid_, 'government_type', 'gov.mon', '', s, e, *gnote, cert=CT)
    A(pid_, 'language', lang, 'official', s, e, *lnote, cert=CT)
    A(pid_, 'ethnic_group', eth, 'ruling', s, e, *enote, cert=CT)
    A(pid_, 'religion', 'rel.african_traditional', 'official', s, e, 'The royal ancestor cult and the regulatory societies', '王室祖先崇拜与规约会社', cert=CT)
    A(pid_, 'capital', cap, 'seat', s, e, *cnote)
# Rey Bouba
A(RBB, 'government_type', 'gov.mon', '', 1837, 1901, 'The lamido with the council of dignitaries (faada) under the Wadjiri, and tax collectors (dogaris) over the economic zones', '拉米多与瓦吉里所领之显贵会议（法达），及各经济区之收税官（多加里）', cert=CT)
A(RBB, 'language', 'lang.fula', 'official', 1837, 1901, 'Fulfulde of the ruling Fulani; Hausa titles at court', '统治者富拉尼人之富拉语；宫廷用豪萨称号', cert=CT)
A(RBB, 'ethnic_group', 'eth.fula', 'ruling', 1837, 1901, 'The Yillaga Fulani over the Mbum, Dii, Laka, Baya and other "Kirdi" peoples', '伊拉加富拉尼人统治姆布姆、迪伊、拉卡、巴亚等“基尔迪”诸族', cert=CT)
A(RBB, 'religion', 'rel.sunni_islam', 'official', 1837, 1901, 'Islam of the Fulani jihad; the subject peoples largely of traditional religion', '富拉尼圣战之伊斯兰；属民多奉传统宗教', cert=CT)
A(RBB, 'capital', 'place.rey_bouba', 'seat', 1837, 1901, 'Rey, the walled palace town on the Mayo Rey (built 1805–1808)', '马约雷河畔之筑城王宫城镇雷城（1805—1808年建）', cert=CT)
# Bell and Akwa
for pid_, s, e, gn in [(BEL, 1788, 1884, ('A king of the Bell lineage, senior among the Duala lineage heads, with the trading headmen', '贝尔支系之王，为杜阿拉诸支系首领之长，及经商头人')),
                       (AKW, 1814, 1884, ('A king of the Akwa lineage over Akwa town and its traders', '阿夸支系之王，统治阿夸镇及其商人'))]:
    A(pid_, 'government_type', 'gov.mon', '', s, e, *gn)
    A(pid_, 'language', 'lang.duala', 'official', s, e, 'Duala; Pidgin English in the trade from the 19th century', '杜阿拉语；19世纪起贸易用皮钦英语', cert=CT)
    A(pid_, 'ethnic_group', 'eth.duala', 'ruling', s, e, 'The Duala, with slave settlements', '杜阿拉人，及奴隶聚落', cert=CT)
    A(pid_, 'religion', 'rel.african_traditional', 'official', s, e, 'Ancestor and water-spirit cults; Baptist missions from 1845', '祖先与水灵崇拜；1845年起浸信会传教')
    A(pid_, 'capital', 'place.douala', 'seat', s, e, 'Bell town (Bonanjo) on the Wouri' if pid_ == BEL else 'Akwa town on the Wouri', '武里河畔贝尔镇（博南乔）' if pid_ == BEL else '武里河畔阿夸镇', cert=CT)
# Orungu
A(ORU, 'government_type', 'gov.mon', '', 1700, 1873, 'The agamwinboni chosen from the royal clan by the elders of about twenty clans; offices on the Loango pattern', '由约二十氏族长老自王族中选出之阿加姆温博尼；官制仿洛安果', cert=CT)
A(ORU, 'language', 'lang.myene', 'official', 1700, 1873, 'Orungu, a Myene language', '奥伦古语，米耶内语之一', cert=CT)
A(ORU, 'ethnic_group', 'eth.myene', 'ruling', 1700, 1873, 'The Orungu, a Myene-speaking people, about 5,000 under direct rule in the early 19th century', '奥伦古人，操米耶内语，19世纪初直辖约五千人', cert=CT)
A(ORU, 'religion', 'rel.african_traditional', 'official', 1700, 1873, 'Ancestor veneration and water spirits of the delta; hostile to the missions', '祖先崇拜与三角洲水灵；敌视传教', cert=CT)
A(ORU, 'capital', 'place.sangatanga', 'seat', 1700, 1873, 'Sangatanga on the Cape Lopez peninsula', '洛佩斯角半岛之桑加坦加')

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (BAM, 'alternative', 'Kingdom of Bamoun', '巴蒙王国', 1394, 1902, 'The French form (royaume bamoun)', '法文名'),
        (BAM, 'alternative', 'Mum', '姆姆', 1394, 1902, 'The people\'s own name', '其民族自称'),
        (NSO, 'alternative', 'Nsaw', '恩索', 1665, 1906, 'The colonial spelling (Bansso in German)', '殖民时期拼法（德文作班索）'),
        (KOM, 'alternative', 'Bikom', '比科姆', 1755, 1905, 'The German name (Bekom)', '德文名（贝科姆）'),
        (BAL, 'alternative', 'Bali', '巴利', 1850, 1891, 'The short name in the German records', '德文记载中之简称'),
        (RBB, 'alternative', 'Lamidate of Rey Bouba', '雷布巴拉米达国', 1837, 1901, 'The French lamidat de Rey-Bouba', '法文名'),
        (RBB, 'alternative', 'Bouba Ndjidda', '布巴·恩吉达', 1837, 1901, 'The state named after its founder', '以其开国者命名之国名'),
        (BEL, 'alternative', 'Bonanjo', '博南乔', 1792, 1884, 'The Bell lineage\'s town', '贝尔支系之城镇'),
        (AKW, 'alternative', 'Bonaku', '博纳库', 1814, 1884, 'The Akwa lineage\'s town', '阿夸支系之城镇'),
        (ORU, 'alternative', 'Cape Lopez', '洛佩斯角', 1700, 1873, 'The European name for the kingdom and its port', '欧洲人对该国及其港口之称')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W):
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', asrc, DP, pen, pzh)
GRS = ('the Grassfields, about 20–40 per km²; no census before the German counts', '草原区，每平方公里约20—40人；德国统计前无普查')
COA = ('the estuary towns; no census', '河口诸镇；无普查')
MEAS = {
    BAM: [E(2, 1600, 'Foumban and the Mben country around it', '丰班及其周围之姆本人地区', 0.01, 1600, *GRS),
          E(5, 1790, 'after Mbuembue\'s first conquests', '姆布翁布奥初次征服之后', 0.012, 1790, '10,000–12,000 at the end of the 18th century (enwiki)', '18世纪末1万—1.2万人（英文维基）'),
          E(6, 1840, 'the kingdom inside its trench and the conquered lands', '壕沟内之王国及被征服之地', 0.03, 1840, *GRS),
          E(7, 1880, 'the plateau between the Mbam and the Noun', '姆巴姆河与农河之间之高原', 0.05, 1880, *GRS),
          E(7.5, 1900, 'the Bamum country (the department is about 7.7 thousand km² today; the legacy figure 15)', '巴穆姆地区（今省约7.7千平方公里；旧有数字15）', 0.07, 1900, *GRS)],
    NSO: [E(0.6, 1700, 'the first Nso\' settlements before Kimbo\'', '迁金博前之最初恩索聚落', 0.01, 1700, *GRS),
          E(1.5, 1850, 'Nso\' with its subordinate chiefdoms', '恩索及其附属酋邦', 0.03, 1850, *GRS),
          E(2.3, 1890, 'Nso\' with Oku and Mbiame, about the area of the Bui Division (2.6 thousand km²)', '恩索连同奥库与姆比亚梅，约当布伊省面积（2.6千平方公里）', 0.05, 1890, *GRS)],
    KOM: [E(0.4, 1790, 'Laikom and the first royal settlements', '莱科姆及最初王族聚落', 0.008, 1790, *GRS),
          E(0.8, 1845, 'Kom after the wars in the Belo valley', '贝洛河谷诸战后之科姆', 0.015, 1845, *GRS),
          E(1.2, 1890, '42 villages and ten vassal states, about three quarters of the Boyo Division', '42村及十附庸国，约当博约省四分之三', 0.03, 1890, *GRS)],
    BAF: [E(0.2, 1750, 'the palace and the villages of the ridge', '王宫与山脊诸村', 0.005, 1750, *GRS),
          E(0.3, 1870, 'Bafut with its tributary chiefdoms', '巴富特及其纳贡酋邦', 0.01, 1870, *GRS),
          E(0.4, 1895, 'the fondom of about 340 km² with its dependants', '约340平方公里之丰国连同其附属', 0.02, 1895, *GRS)],
    BAL: [E(1, 1880, 'Bali-Nyonga with the conquered Widekum villages', '巴利—尼翁加连同被征服之维德昆村落', 0.03, 1880, 'about 6,000 soldiers in 1889 (Zintgraff, as cited in AJCR)', '1889年约六千兵（津特格拉夫，据AJCR）')],
    RBB: [E(25, 1850, 'Rey Bouba with the conquered Mbum lands of Béré, Balda and Wouro-Mayo', '雷布巴连同被征服之贝雷、巴尔达与乌罗马约姆布姆人之地', 0.06, 1850, 'no figure; the lamidate about 55,000 today (frwiki)', '无数字；今拉米达国约5.5万人（法文维基）'),
          E(31, 1880, '"larger than modern-day Belgium" (enwiki)', '“大于今比利时”（英文维基）', 0.08, 1880, 'no figure; slave raids depopulated the frontier', '无数字；劫奴使边区人口减少'),
          E(31, 1900, 'the same lands', '疆土同前', 0.07, 1900, 'no figure', '无数字')],
    BEL: [E(0.1, 1800, 'the Duala towns and their river trade', '杜阿拉诸镇及其河上贸易', 0.01, 1800, *COA),
          E(0.1, 1840, 'Bell town and the Bonaberi and Joss towns', '贝尔镇及博纳贝里与乔斯镇', 0.008, 1840, *COA),
          E(0.1, 1870, 'Bell town and the Bonaberi and Joss towns', '贝尔镇及博纳贝里与乔斯镇', 0.008, 1870, 'the Duala numbered perhaps 15–20,000 in all (enwiki, 1930s)', '杜阿拉人总数或1.5万—2万（英文维基，1930年代）')],
    AKW: [E(0.08, 1830, 'Akwa town and its creeks', '阿夸镇及其溪流', 0.007, 1830, *COA),
          E(0.08, 1870, 'Akwa town and the Deido town', '阿夸镇及代多镇', 0.008, 1870, *COA)],
    ORU: [E(3, 1750, 'the Cape Lopez peninsula and the channels of the Ogooué delta', '洛佩斯角半岛及奥果韦河三角洲水道', 0.004, 1750, 'no figure', '无数字'),
          E(4, 1820, 'the delta with the Fernan Vaz trade', '三角洲连同费尔南瓦斯贸易', 0.005, 1820, 'about 5,000 under direct rule (enwiki)', '直辖约五千人（英文维基）'),
          E(4, 1850, 'the same lands', '疆土同前', 0.005, 1850, 'about 5,000 under direct rule (enwiki)', '直辖约五千人（英文维基）'),
          E(3, 1868, 'the delta after the cession of Cape Lopez', '割让洛佩斯角后之三角洲', 0.004, 1868, 'decline after the slave trade', '奴隶贸易后之衰落')]}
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
ev('Bamum–Nso\' war', '巴穆姆—恩索之战', 'evt.war', 1888, 1889, [(BAM, 'party', PH_), (NSO, 'party', '')],
   'War between Bamum and Nso\' in which the mfon Nsangou was killed and his head carried off to Nso\' (1888 in "Ibrahim Njoya"; 1889 in the list); his widow Njapdunke became regent.',
   '巴穆姆与恩索之战，姆丰恩桑古战死，首级被携往恩索（《易卜拉欣·恩乔亚》作1888年；列表作1889年）；其遗孀恩贾普敦凯摄政。', X2(SRC_BAM, SRC_GF), certainty=DP)
ev('German arrival at Foumban', '德国人抵丰班', 'evt.annexation', 1902, 1902, [(BAM, 'affected', EN_), (GER, 'party', '')],
   'The first German party (Sandrock, Ramsay and Habisch, from the Bamenda station) reached Foumban on 6 July 1902; Njoya restrained his warriors, received them and accepted German authority, and Bamum entered the effective rule of Kamerun.',
   '德国首支队伍（桑德罗克、拉姆齐与哈比施，来自巴门达站）于1902年7月6日抵丰班；恩乔亚约束其战士，接待之并接受德国权威，巴穆姆进入喀麦隆之实际统治。', SRC_BAM, start_month='7', start_day='6', **XEX)
ev('Bansso expedition', '班索远征', 'evt.invasion', 1906, 1906, [(NSO, 'affected', EN_), (GER, 'party', '')],
   'German punitive expedition against Nso\' (April–June 1906), joined by warriors of Njoya of Bamum, which defeated the Nso\', recovered the head of Nsangou and imposed labour and tax on the Fon.',
   '德国对恩索之惩罚远征（1906年4—6月），巴穆姆恩乔亚之战士随行，击败恩索人，收回恩桑古首级，并向丰课以劳役与税赋。', SRC_GF, start_month='4', **XEX)
ev('Kom–German war', '科姆—德国战争', 'evt.war', 1904, 1905, [(KOM, 'party', EN_), (GER, 'party', '')],
   'War between the kingdom of Kom and the German Schutztruppe (1904–1905), after which a German post stood in Kom and the Fon Yuh I ruled under German authority.',
   '科姆王国与德国保护军之战（1904—1905年），此后德国于科姆设哨，丰尤一世于德国权威下统治。', SRC_GF)
ev('Bafut Wars', '巴富特战争', 'evt.war', 1901, 1907, [(BAF, 'party', EN_), (GER, 'party', '')],
   'German raids on Bafut in 1901, 1904–1905 and 1907, with troops of neighbouring fondoms, ending with the exile of the Fon Abumbi I to Douala for a year and his reinstatement under German rule.',
   '德国于1901、1904—1905与1907年会同邻近丰国之军劫掠巴富特，终使丰阿本比一世流放杜阿拉一年，后于德国统治下复位。', SRC_GF)
ev('Battle of Mankon', '曼孔之战', 'evt.battle', 1891, 1891, [(BAF, 'party', ''), (BAL, 'party', ''), (GER, 'party', '')],
   'A Bali-Nyonga force led by Zintgraff burnt Mankon (31 January 1891) to avenge two of his messengers killed on the way to Bafut; on its return the warriors of Mankon and Bafut inflicted heavy losses on it.',
   '津特格拉夫率领之巴利—尼翁加军焚曼孔（1891年1月31日），以报其往巴富特途中被杀之两名信使之仇；回师时曼孔与巴富特战士予以重创。', SRC_GF, start_month='1', start_day='31', **XEX)
ev('Zintgraff–Galega treaty', '津特格拉夫—加莱加条约', 'evt.treaty', 1891, 1891, [(BAL, 'party', EN_), (GER, 'party', '')],
   'Treaty of protection signed by Eugen Zintgraff for the German government and Galega I of Bali-Nyonga (23 August 1891): Galega surrendered the powers of execution and war-making to the Germans in return for suzerainty over the surrounding peoples, 1,000 rifles and the drilling of his soldiers.',
   '尤金·津特格拉夫代表德国政府与巴利—尼翁加之加莱加一世签订之保护条约（1891年8月23日）：加莱加将处决与作战之权交予德国人，换取对周围诸族之宗主权、一千支步枪及其兵士之操练。', SRC_GF, start_month='8', start_day='23', **XEX)
ev('Wars of Rey Bouba with Yola', '雷布巴与约拉之战', 'evt.war', 1836, 1837, [(RBB, 'party', ST_), (SOK, 'party', '')],
   'After Sokoto refused to recognise Bouba Ndjidda\'s independence, the forces of the Adamawa emirate at Yola besieged Rey Bouba in 1836 and 1837; Ndjidda defeated them and kept his autonomy, paying tribute to Yola.',
   '索科托拒绝承认布巴·恩吉达独立后，约拉之阿达马瓦酋长国军于1836与1837年围攻雷布巴；恩吉达击败之并保有自主，向约拉纳贡。', SRC_CS)
ev('German capture of Rey Bouba', '德国攻取雷布巴', 'evt.invasion', 1901, 1901, [(RBB, 'affected', EN_), (GER, 'party', '')],
   'In the German conquest of Adamawa a column bombarded and took Rey; the lamido Mal Hamadou fled, and the Germans installed Bouba Djama in his place.',
   '德国征服阿达马瓦时，一支纵队炮击并攻取雷城；拉米多马勒·哈马杜出逃，德国立布巴·贾马代之。', SRC_CS)
ev('Akwa claim to equal standing', '阿夸要求平等地位', 'evt.partition', 1814, 1814, [(AKW, 'party', ST_), (BEL, 'affected', PH_)],
   'Ngando a Kwa claimed the succession of the Bonambela lineage and equal standing with King Bell (1814, after the trader Jackson), dividing the Duala between the Bell and Akwa kings.',
   '恩甘多·阿·夸要求博南贝拉支系之继承及与贝尔王平等之地位（1814年，据商人杰克逊），杜阿拉人由是分属贝尔与阿夸二王。', SRC_CS, certainty=DP)
ev('Anglo-Duala anti-slave-trade treaties', '英国—杜阿拉禁奴条约', 'evt.treaty', 1840, 1841, [(AKW, 'party', ''), (BEL, 'party', ''), (UK, 'party', '')],
   'King Akwa (10 June 1840) and King Bell (7 May 1841) signed treaties with Britain abolishing the slave trade in return for annual gifts of goods.',
   '阿夸王（1840年6月10日）与贝尔王（1841年5月7日）与英国订约废除奴隶贸易，换取每年之货物馈赠。', SRC_CS, **XEX)
ev('German–Duala treaty', '德国—杜阿拉条约', 'evt.treaty', 1884, 1884, [(BEL, 'party', EN_), (AKW, 'party', EN_), (GER, 'party', '')],
   'Treaty of 12 July 1884 between Gustav Nachtigal for Germany and the Duala kings Bell and Akwa (and the Deido chief), placing the Cameroon estuary under German protection; the German navy put down Lock Priso\'s rising against it in December 1884.',
   '1884年7月12日德国之古斯塔夫·纳赫蒂加尔与杜阿拉贝尔、阿夸二王（及代多酋长）所订条约，置喀麦隆河口于德国保护之下；德国海军于1884年12月镇压洛克·普里索之反条约起事。', SRC_CS, start_month='7', start_day='12', **XEX)
ev('Orungu renunciation of the slave trade', '奥伦古放弃奴隶贸易', 'evt.treaty', 1853, 1853, [(ORU, 'party', ''), (FR2, 'party', '')],
   'King Ombango-Rogombe renounced the slave trade in an agreement with the French naval authorities at Libreville (1853); the trade moved upstream and continued illicitly into the 1870s.',
   '国王翁班戈-罗贡贝与利伯维尔之法国海军当局约定放弃奴隶贸易（1853年）；贸易移往上游，非法延续至1870年代。', SRC_CS, **XEX)
ev('Treaty of Cape Lopez', '洛佩斯角条约', 'evt.treaty', 1862, 1862, [(ORU, 'party', PH_), (FR2, 'party', '')],
   'Treaty of cession of 1 June 1862 by which the rulers of Cape Lopez ceded Cape Lopez and Nazareth to France.',
   '1862年6月1日割让条约，洛佩斯角统治者据之将洛佩斯角与拿撒勒割让法国。', SRC_CS, start_month='6', start_day='1', **XEX)
ev('Franco-Orungu treaty of 1873', '1873年法国—奥伦古条约', 'evt.treaty', 1873, 1873, [(ORU, 'party', EN_), (FR3, 'party', '')],
   'King Ntchengue signed a treaty granting France a post on Orungu territory (1873), recorded as a French protectorate over the "Orongous"; the kingdom disintegrated afterwards.',
   '国王恩琴盖签约准许法国于奥伦古境内设站（1873年），记为法国对“奥龙古”之保护；此后王国瓦解。', SRC_CS, **XEX)

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
def X(**kw):
    XS.append(d.add_exclusion(**kw))
X(name_en='Mankon, Bandjoun and Bangangté (c. 1665–1904)', name_zh='曼孔、班准与班甘特（约1665—1904年）', start=1665, end=1904, start_precision=CA, end_precision=XA,
  region_id='reg.central_africa', outcome='filter', related_polity_id=BAF, source=';'.join((W, GFW, WSG, IND)),
  reason_en='Tested by F3 (S314 C024; R2 a; D2 a): Mankon, an amalgamation of about five groups, fought beside Bafut against the Germans (1891) and was '
            'defeated in 1901, but no source read shows it holding other chiefdoms as dependants; Bandjoun subdued and annexed neighbouring chiefdoms of '
            'the Bamileke plateau (frwiki), absorbing them into its own lands (about 1,170 km²), and WorldStatesmen dates its fons in schematic 50-year '
            'reigns (Kaptue 1725–1775 to Fotso II 1875–1925); Bangangté\'s six second-degree chiefdoms are a modern classification. None held other '
            'chiefdoms as dependants or ruled well beyond its own hills for about 25 years in the sources read (`filter`; D2 b would add Bandjoun) (S317)',
  reason_zh='依F3检验（S314 C024；R2 a；D2 a）：曼孔为约五群体之合并，1891年与巴富特同抗德国，1901年战败，然所读资料未见其以他酋邦为附属；班准征服并吞并巴米累克高原之邻近酋邦'
            '（法文维基），并入其本土（约1170平方公里），WorldStatesmen以每代五十年之模式为其诸丰系年（卡普图埃1725—1775年至福佐二世1875—1925年）；班甘特之六个二级酋邦为现代分类。'
            '所读资料中三者皆未以他酋邦为附属或统治远超本地山岭之领土约二十五年（`filter`；D2 b将增补班准）（S317）')
X(name_en='Other Grassfields, Tikar and Bamileke chiefdoms (c. 1700–1902)', name_zh='其他草原区、提卡尔与巴米累克酋邦（约1700—1902年）', start=1700, end=1902, start_precision=CA, end_precision=XA,
  region_id='reg.central_africa', outcome='filter', related_polity_id=BAM, source=';'.join((W, GFW, WSG, IND)),
  reason_en='R2 a (S314 C025): about 100 Bamileke and 70 Bamenda and Tikar chiefdoms (WorldStatesmen lists some 140: Aghem, Babungo, Bali-Kumbat, Bambui, '
            'Bamendankwe, Bum, Mbot, Ndu, Oku, Bankim, Bafang, Bafoussam, Batcham, Bafou and others) that held no other chiefdoms as dependants for about 25 '
            'years in the sources read, under F1 with F3 alone. Bum and Ndu are named by Chilver and Kaberry among the five kingdoms that made neighbouring '
            'chiefdoms tributary in the 19th century, but Bum (about 5,000 people in 1953) was "content after its first period of expansion" and neither has a '
            'dated succession before the Germans in the sources read (S317)',
  reason_zh='R2 a（S314 C025）：约100个巴米累克酋邦与70个巴门达、提卡尔酋邦（WorldStatesmen列约140个：阿格姆、巴本戈、巴利—昆巴特、班布伊、巴门丹奎、布姆、姆博特、恩杜、奥库、'
            '班金、巴方、巴富萨姆、巴查姆、巴富等），所读资料中均未以他酋邦为附属约二十五年，依F1仅用F3。奇尔弗与卡伯里将布姆与恩杜列入19世纪使邻近酋邦纳贡之五王国，然布姆（1953年'
            '约五千人）“首期扩张后即知足”，两者于所读资料中在德国人到来前皆无有年代之继承（S317）')
X(name_en='Mpongwe kingdoms of the Gabon estuary (Asiga, Agulamba, Agekaza-Quaben and Agekaza-Glass, c. 1700–1845)', name_zh='加蓬河口之姆蓬圭诸王国（阿西加、阿古兰巴、阿格卡扎—夸本与阿格卡扎—格拉斯，约1700—1845年）',
  start=1700, end=1845, start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i4', related_polity_id=ORU, source=';'.join((W, CSW, WSG, IND)),
  reason_en='Tested on I1 and I4 (S314 C027; R4 a): about two dozen Mpongwe clans, four of them pre-eminent, each under an oga whom Europeans called king, '
            'with largely oligarchic clan leadership; the lists begin with the kings who signed the French treaties: Denis (Rapontchombo) of the Asiga (9 '
            'February 1839), Louis of the Agekaza-Quaben, whose village became Fort d\'Aumale (1843), and Glass of the Agekaza-Glass, who submitted after a '
            'bombardment (1845; Olamba "Glasstown" in WorldStatesmen). No succession of two dated rulers before the French acts (I4) (S317)',
  reason_zh='依I1与I4检验（S314 C027；R4 a）：约二十余姆蓬圭氏族，其中四族居首，各由欧洲人称为王之奥加统领，氏族领导多为寡头；王表始于签署法国条约之诸王：阿西加之德尼'
            '（拉蓬琼博，1839年2月9日），阿格卡扎—夸本之路易（其村成为奥马勒堡，1843年），阿格卡扎—格拉斯之格拉斯（遭炮击后降服，1845年；WorldStatesmen作奥兰巴“格拉斯镇”）。'
            '法国行动以前无两位有年代之相继统治者（I4）（S317）')
X(name_en='Duala sublineage towns: Deido (Bonebela), Joss (Bonapriso) and Hickory (Bonaberi) (c. 1790–1884)', name_zh='杜阿拉诸分支城镇：代多（博内贝拉）、乔斯（博纳普里索）与希科里（博纳贝里）（约1790—1884年）',
  start=1790, end=1884, start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i5_v3', related_polity_id=BEL, source=';'.join((W, CSW, WSG)),
  reason_en='Tested on V3 (S314 C026; D5 a): the towns of the sublineages of the Akwa (Deido) and Bell (Joss, Hickory) lineages under chiefs or princes, '
            'whom the Europeans distinguished from the kings of Bell and Akwa; the British treaties of 1840–1841 were signed by the two kings, and the Deido and '
            'Joss chiefs signed the German treaty of 1884 beside them. Lock Priso of Hickory refused the treaty and rose in December 1884, when Germany had '
            'already taken over the estuary. Not shown making war or treaties of their own before 1884 (`i5_v3`) (S317)',
  reason_zh='依V3检验（S314 C026；D5 a）：阿夸（代多）与贝尔（乔斯、希科里）支系分支之城镇，由酋长或王子统领，欧洲人以之别于贝尔与阿夸二王；1840—1841年英国条约由二王签署，'
            '代多与乔斯酋长于1884年与二王同签德国条约。希科里之洛克·普里索拒约并于1884年12月起事，时德国已接管河口。1884年以前未见其自主交战或订约（`i5_v3`）（S317）')
X(name_en='Bubi paramountcy of Bioko ("kingdom of Riabba", c. 1840–1904)', name_zh='比奥科之布比最高酋长（“里亚巴王国”，约1840—1904年）', start=1840, end=1904, start_precision=CA,
  end_precision=XA, region_id='reg.central_africa', outcome='i1', related_polity_id='P01219', source=';'.join((W, CSW, WSG, IND)),
  reason_en='Tested on I1 (S314 C037; D7 a): the Bubi of Fernando Po were divided into districts and clans often at war, under chiefs (motuku); Moka '
            '(Möókáta, 1875–1899) at Riabba, called king by the Spanish and the Claretian missionaries, and the usurper Sás Ebuera (1899–1904), whom Spain '
            'arrested in 1903/04, were supreme chiefs, but WorldStatesmen notes that the Bubi "had no state structure", and Aranzadi (2018) argues from the '
            'Spanish archives that the centralised kingdom of Riabba was elaborated by Fernandinian and Spanish colonisers more than by the Bubi themselves '
            '(against Sundiata 1994); no common government acting for the Bubi districts in war or treaty is shown (I1; D7 b would add it, 1875–1904) (S317)',
  reason_zh='依I1检验（S314 C037；D7 a）：费尔南多波之布比人分为常相攻战之地区与氏族，由酋长（莫图库）统领；里亚巴之莫卡（1875—1899年，西班牙人与克拉雷特传教士称之为王）及篡位者'
            '萨斯·埃布埃拉（1899—1904年，1903/04年为西班牙所捕）为最高酋长，然WorldStatesmen谓布比人“无国家结构”，阿兰萨迪（2018年）据西班牙档案论集中之里亚巴王国多为费尔南多人与'
            '西班牙殖民者所建构（与松迪亚塔1994年相反）；未见代表布比诸地区交战或订约之共同政府（I1；D7 b将增补，1875—1904年）（S317）')
X(name_en='Benga rulers of Cabo San Juan and Corisco (c. 1800–1910)', name_zh='圣胡安角与科里斯科之本加统治者（约1800—1910年）', start=1800, end=1910, start_precision=CA, end_precision=XA,
  region_id='reg.central_africa', outcome='i4', related_polity_id='P01219', source=';'.join((W, CSW, WSG)),
  reason_en='Tested on I4 (S314 C037): the Benga "kingdom" founded before 1800 at Cabo San Juan, its seat moved to Corisco about 1840 and split in 1858; '
            'WorldStatesmen lists four undated rulers before Banye Bonkoro I (to 1846), who accepted Spanish sovereignty with Lerena\'s expedition (1843); the '
            'dated rulers after 1846 reigned under Spain (WorldStatesmen: "almost all the dates … tentative"). No succession of two dated rulers before the '
            'Spanish act (I4) (S317)',
  reason_zh='依I4检验（S314 C037）：1800年前建于圣胡安角之本加“王国”，约1840年驻地迁科里斯科，1858年分裂；WorldStatesmen列班耶·邦科罗一世（至1846年）以前四位无年代统治者，'
            '其随莱雷纳远征（1843年）接受西班牙主权；1846年后有年代之统治者皆在西班牙治下（WorldStatesmen：“几乎所有年代……皆为暂定”）。西班牙行动以前无两位有年代之相继统治者（I4）（S317）')

# ------------------------------------------------------------------ 11. relations
d.add_relation(RBB, SOK, 'split_from', start='1837', certainty=PB, source=SRC_CS,
               note_en='A lamidate under Adama\'s banner until it defeated Yola\'s sieges (1836–1837)', note_zh='击败约拉之围攻（1836—1837年）前为阿达马旗下之拉米达国')
d.add_relation(RBB, SOK, 'vassal_of', start='1837', end='1901', certainty=DP, source=SRC_CS,
               note_en='Tribute to Yola, the capital of Adamawa within the Sokoto Caliphate, until 1901; own succession and wars', note_zh='至1901年向索科托哈里发国阿达马瓦之都约拉纳贡；自有继承与战争')
d.add_relation(AKW, BEL, 'split_from', start='1814', certainty=DP, source=SRC_CS,
               note_en='Ngando a Kwa\'s claim to the Bonambela succession and equal standing with King Bell (1814)', note_zh='恩甘多·阿·夸要求博南贝拉之继承及与贝尔王平等（1814年）')

# ------------------------------------------------------------------ 12. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='German Kamerun (1884–1916)', name_zh='德属喀麦隆（1884—1916年）', type='protectorate', start=1884, end=1916,
    admin_polity_ids=GER, present_day_codes='CMR;NGA;TCD;CAF;GAB;COG', wikidata='Q668294', certainty=CT, source=';'.join((W, CSW, BMW, GFW)),
    note_en='W10 (S317): the German protectorate from the treaties with the Duala kings (12 July 1884), governed from Kamerunstadt and from 1901 Buea; it took '
            'in Bali-Nyonga by treaty (1891), Bafut (1901–1907), Rey Bouba and Adamawa (1901), Bamum (1902), Mandara (1902), Kom (1905) and Nso\' (1906), and '
            'New Cameroon from French Equatorial Africa (1911–1916); conquered by British, French and Belgian forces in the Kamerun campaign (1914–1916; '
            'Mora surrendered February 1916)',
    note_zh='W10（S317）：自与杜阿拉诸王所订条约（1884年7月12日）起之德国保护地，治于喀麦隆城，1901年起治于布埃亚；依条约纳入巴利—尼翁加（1891年），并纳入巴富特（1901—1907年）、'
            '雷布巴与阿达马瓦（1901年）、巴穆姆（1902年）、曼达拉（1902年）、科姆（1905年）与恩索（1906年），并得法属赤道非洲之新喀麦隆（1911—1916年）；于喀麦隆战役（1914—1916年；'
            '莫拉1916年2月投降）中为英、法、比军所征服'))
AD.append(d.add_administration(name_en='British Cameroons (1916–1961)', name_zh='英属喀麦隆（1916—1961年）', type='mandate', start=1916, end=1961,
    admin_polity_ids=UK, present_day_codes='CMR;NGA', wikidata='Q1028835', certainty=CT, source=';'.join((W, CSW)),
    note_en='W10 (S317; carried from G13): the British share of Kamerun (Milner–Simon agreement, 1919), a League of Nations mandate (1922) and UN trust '
            'territory (1946) administered with Nigeria as the Northern and Southern Cameroons; it held Bafut, Bali-Nyonga, Kom, Nso\' and part of Mandara, '
            'ruled through native authorities. After the plebiscites of February 1961 the Northern Cameroons joined Nigeria (1 June 1961) and the Southern '
            'Cameroons the Federal Republic of Cameroon (1 October 1961), where West Cameroon was a federated state to 1972 (X1372)',
    note_zh='W10（S317；承自G13）：喀麦隆之英国部分（米尔纳—西蒙协定，1919年），国际联盟委任统治地（1922年）与联合国托管地（1946年），作为北、南喀麦隆与尼日利亚一并管理；'
            '辖巴富特、巴利—尼翁加、科姆、恩索及曼达拉一部，经土著当局统治。1961年2月公民投票后，北喀麦隆并入尼日利亚（1961年6月1日），南喀麦隆加入喀麦隆联邦共和国（1961年10月1日），'
            '西喀麦隆为其联邦州至1972年（X1372）'))
AD.append(d.add_administration(name_en='French Cameroun (1916–1960)', name_zh='法属喀麦隆（1916—1960年）', type='mandate', start=1916, end=1960,
    admin_polity_ids=';'.join((FR3, FR4, FR5)), present_day_codes='CMR', wikidata='Q1028848', certainty=CT, source=';'.join((W, CSW)),
    note_en='W10 (S317): the French share of Kamerun, a League of Nations mandate (1922) and UN trust territory (1946), with Bamum, the Bamileke chiefdoms, '
            'Rey Bouba, the Duala and most of Mandara; Free French from August 1940; autonomous State of Cameroon (1957–1959), until independence as the '
            'Republic of Cameroon (1 January 1960; P01169)',
    note_zh='W10（S317）：喀麦隆之法国部分，国际联盟委任统治地（1922年）与联合国托管地（1946年），辖巴穆姆、巴米累克诸酋邦、雷布巴、杜阿拉人及曼达拉大部；1940年8月起归自由法国；'
            '喀麦隆自治邦（1957—1959年），至以喀麦隆共和国独立（1960年1月1日；P01169）止'))

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
GTE = g('C', 'Grassfields farming, iron-working and raffia; no wheel or writing.', '草原区农耕、冶铁与酒椰；无轮无文字。')
GEC = g('C', 'Farming, smithing and trade in salt, iron, beads and cloth.', '农耕、锻冶及盐、铁、珠与布之贸易。')
GSO = g('C', 'Royals, title-holders, commoners and some slaves.', '王族、有封号者、平民与少数奴隶。')
GCU = g('C', 'Palace art, masks and regulatory societies.', '宫廷艺术、面具与规约会社。')
SAH = g('C', 'Fulani cavalry, iron and farming of the savanna.', '富拉尼骑兵、冶铁与稀树草原农耕。')
CTE = g('C', 'Canoes, iron and European trade goods; no writing of their own.', '独木舟、铁器与欧洲货物；无自有文字。')
SLV = g('D', 'A slaving society; slaves sold to the Atlantic trade.', '劫奴社会；奴隶售与大西洋贸易。')
RT = {
  BAM: [CC(L('farming among the Mben.', '姆本人之农耕。'), L('no conquests remembered.', '无征服可述。'), L('oral tradition and the royal societies.', '口述传统与王室会社。'), GTE,
           L('mfons with palace societies.', '姆丰与宫廷会社。'), GSO),
        CC(GEC, g('B', 'Mbuembue conquered and absorbed neighbouring chiefdoms.', '姆布翁布奥征服并吞并邻近酋邦。'), GCU, GTE,
           g('C', 'Conquered chiefdoms absorbed under the mfon.', '被征服酋邦并入姆丰治下。'), g('C', 'Conquered peoples resettled and enserfed.', '被征服者遭迁徙与农奴化。')),
        CC(GEC, g('C', 'The Foumban trench stopped the Fulani horsemen.', '丰班壕沟阻挡富拉尼骑兵。'), GCU, g('C', 'A trench and walls round Foumban.', '丰班环城壕沟与城墙。'),
           g('D', 'Murdered kings and a usurping court leader.', '弑君与篡位之廷臣首领。'), GSO),
        CC(GEC, g('C', 'War with Nso\'; the mfon killed in battle.', '与恩索交战；姆丰战死。'), GCU, GTE, g('C', 'Mbuembue\'s line restored under Nsangou.', '恩桑古时恢复姆布翁布奥世系。'), GSO),
        CC(GEC, g('C', 'No wars of its own; defence of Foumban.', '无自主战争；守卫丰班。'), g('A', 'Njoya invented the Bamum script and wrote the kingdom\'s history.', '恩乔亚创制巴穆姆文字并撰王国史。'),
           g('B', 'An indigenous writing system and royal crafts.', '本土文字系统与王室工艺。'), g('B', 'A regency, then Njoya\'s reforms of the court.', '摄政，其后恩乔亚之宫廷改革。'), GSO)],
  NSO: [CC(GEC, L('local wars of settlement.', '定居之地方战争。'), GCU, GTE, L('the Fon with the Vibai and the Ngwerong.', '丰与维拜及恩圭荣。'), GSO),
        CC(GEC, g('B', 'Subordinated neighbouring chiefdoms; fought Bamum and the Fulani.', '使邻近酋邦附属；与巴穆姆及富拉尼交战。'), GCU, GTE,
           g('B', 'A paramountcy over chiefdoms that kept their dynasties.', '对保留王系之酋邦行宗主权。'), GSO),
        CC(GEC, g('B', 'Killed the mfon of Bamum (1888/89); resisted the Germans.', '杀巴穆姆姆丰（1888/89年）；抵抗德国人。'), GCU, GTE,
           g('B', 'The largest Grassfields fondom with its paramountcy.', '草原区最大丰国及其宗主权。'), GSO)],
  KOM: [CC(GEC, L('settlement wars from Laikom.', '莱科姆之定居战争。'), GCU, GTE, L('the Fon with the Kwifoyn.', '丰与奎丰。'), GSO),
        CC(GEC, g('C', 'Displaced the neighbours of the Belo valley.', '驱逐贝洛河谷之邻邦。'), GCU, GTE, g('C', 'The Fon and Kwifoyn over new villages.', '丰与奎丰治理新村。'), GSO),
        CC(GEC, g('B', 'Ten vassal states; fought the Germans in 1904–1905.', '十附庸国；1904—1905年抗德。'), GCU, GTE,
           g('C', 'Forty-two villages and vassals under the Fon.', '丰治下之四十二村及附庸。'), GSO)],
  BAF: [CC(GEC, L('local wars; fons not dated after 1799.', '地方战争；1799年后诸丰无年代。'), GCU, GTE, L('the Fon with the Kwifor.', '丰与奎福尔。'), GSO),
        CC(GEC, g('C', 'Neighbouring chiefdoms made tributary.', '使邻近酋邦纳贡。'), GCU, GTE, g('C', 'The Fon over tributary villages under atangchuo.', '丰治理由阿坦丘统领之纳贡诸村。'), GSO),
        CC(GEC, g('B', 'Beat the German-led force at Mankon (1891); resisted to 1907.', '于曼孔击败德国人率领之军（1891年）；抵抗至1907年。'), GCU, GTE,
           g('C', 'The Fon controlled external relations; atangchuo in the villages.', '丰掌对外关系；诸村有阿坦丘。'), GSO)],
  BAL: [CC(g('C', 'Farming and raiding; labour agreements with the coast from 1889.', '农耕与劫掠；1889年起与沿海之劳工协议。'), g('B', 'Conquered many Widekum villages; some 6,000 soldiers.', '征服众多维德昆村落；兵约六千。'), GCU, GTE,
           g('C', 'Chamba war-lords and incorporated sub-chiefs.', '昌巴军事首领与被吸纳之副酋长。'), GSO)],
  RBB: [CC(g('C', 'Cattle, slaves and farming on slave plantations (dumde).', '牛、奴隶及奴隶种植园（敦德）之农耕。'), g('B', 'Defeated Yola\'s sieges; conquered the Mbum lands.', '击败约拉之围攻；征服姆布姆人之地。'),
           g('C', 'A Muslim court with a white standard and silver drum.', '有白旗与银鼓之穆斯林宫廷。'), SAH, g('C', 'The lamido with the faada and tax collectors.', '拉米多与法达及收税官。'), SLV),
        CC(g('C', 'Slaves to the Sokoto markets; tribute from the conquered.', '向索科托市场输奴；被征服者纳贡。'), g('B', 'One of the three strongest states of Adamawa.', '阿达马瓦三强之一。'),
           g('C', 'A Muslim court; the walled palace of Rey.', '穆斯林宫廷；雷城筑墙王宫。'), SAH, g('C', 'Princes\' conspiracies put down; a centralised court.', '平定王子阴谋；集权之朝廷。'), SLV),
        CC(g('C', 'The same economy under war.', '战时之同样经济。'), g('D', 'Taken by the Germans after a bombardment.', '遭炮击后为德国所取。'), ORDY, SAH, g('D', 'A parricide succession and flight.', '弑父继位与出逃。'), SLV)],
  BEL: [CC(g('B', 'Middlemen of the Cameroons river trade with European ships.', '与欧洲船只交易之喀麦隆河中间商。'), L('canoe warfare among the towns.', '诸镇间之独木舟战争。'), ORDY, CTE,
           g('C', 'A senior chief among the Duala lineage heads.', '杜阿拉诸支系首领中之首席酋长。'), SLV),
        CC(g('B', 'Palm oil and ivory for European goods; British treaties.', '以棕榈油与象牙换欧洲货物；英国条约。'), g('C', 'Rivalry and fights with Akwa.', '与阿夸之竞争与冲突。'),
           g('C', 'Baptist missions and the first Duala writing.', '浸信会传教与首批杜阿拉文字。'), CTE, g('C', 'A king with traders as advisers.', '以商人为顾问之王。'), g('C', 'Free traders, dependants and slave settlements.', '自由商人、依附者与奴隶聚落。')),
        CC(g('B', 'Duala hegemony over the Wouri trade; new German and French traders.', '杜阿拉人垄断武里河贸易；德、法新商人。'), g('C', 'The Duala War among the lineages.', '诸支系之杜阿拉战争。'),
           g('C', 'Missions and schools; a literate class emerging.', '传教与学校；识字阶层兴起。'), CTE, g('C', 'Bell\'s authority contested by his people.', '贝尔之权威遭其民挑战。'), g('C', 'Tensions between rich traders and the poor.', '富商与贫民之紧张。'))],
  AKW: [CC(g('B', 'Middlemen of the river trade; the first British treaty (1840).', '河上贸易之中间商；首份英国条约（1840年）。'), g('C', 'Rivalry with Bell.', '与贝尔之竞争。'), ORDY, CTE,
           g('C', 'A king over Akwa town and its traders.', '统治阿夸镇及其商人之王。'), SLV),
        CC(g('B', 'Palm oil and ivory trade; the most powerful Duala king.', '棕榈油与象牙贸易；最强之杜阿拉王。'), g('C', 'Rivalry with Bell and the Deido chiefs.', '与贝尔及代多酋长之竞争。'),
           g('C', 'Missions and schools.', '传教与学校。'), CTE, g('C', 'A king who sought British annexation (1879).', '请求英国兼并之王（1879年）。'), g('C', 'Free traders, dependants and slaves.', '自由商人、依附者与奴隶。'))],
  ORU: [CC(g('C', 'Ivory, dyewood and beeswax for European goods.', '以象牙、染料木与蜂蜡换欧洲货物。'), ORDY, ORDY, CTE, g('C', 'A king chosen by the clan elders.', '由氏族长老选出之王。'), GSO),
        CC(g('B', 'The main slave outlet of the northern Gabon coast; river tolls.', '加蓬北部海岸主要奴隶输出港；河道通行税。'), ORDY, ORDY, CTE,
           g('C', 'Royal authority centred at Sangatanga.', '王权集中于桑加坦加。'), SLV),
        CC(g('C', 'Contraband slaving to Brazil, then renounced (1853).', '向巴西走私奴隶，后放弃（1853年）。'), ORDY, ORDY, CTE, g('C', 'A king treating with the French at Libreville.', '与利伯维尔法国人交涉之王。'), SLV),
        CC(g('D', 'The fiscal base lost with the slave trade.', '随奴隶贸易而失财政基础。'), ORDY, ORDY, CTE, g('D', 'The kingdom disintegrating after the cession.', '割让后王国瓦解。'), GSO)]}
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
