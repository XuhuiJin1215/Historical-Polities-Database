"""S340 — S3-G16-B5: the Sotho-Tswana and the Venda (R1). The planned adds of S335 (C036, the Basotho kingdom of Moshoeshoe; C029, the Pedi
kingdom); the tests of C020 (the Tlokwa of Mmanthatisi and Sekonyela; the Venda kingdom) and C027 (the Tswana kingdoms: the Ngwato, Tawana,
Kwena, Ngwaketse, Rolong and Tlhaping); C025 (the other Sotho-Tswana chiefdoms and the Lobedu) recorded; Basutoland, British Bechuanaland and the
Bechuanaland Protectorate as administrations (W10). Standards v1.63 (R1: F1 applies to the southern African chiefdoms, F3 alone; the S322 R4 a
reading of protection treaties). The coordinates of place.kwabulawayo (S339) entered by hand.
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen "South
African Traditional States" and "Botswana Traditional States" (read 2026-11-30).
PROPOSED 2026-11-30 (S340). Report notes/sessions/2026-11-30-S340-G16-B5.md. Templates: changes/S339_G16_B4.py, changes/S338_G16_B3.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of the Basotho kingdom (C036, add): 'a' c. 1822, when Moshoeshoe gathered the refugees of the Difaqane under him at Butha-Buthe
     (enwiki: king from 1822); nominal start 1820 (chief of the Bamokoteli) | 'b' 1824, the move to Thaba Bosiu (-2 years).
  D2 The Orange River Sovereignty (1848-1854): 'a' not acted on inside the kingdom (the Resident's border lines were defeated at Viervoet, 1851,
     and Berea, 1852): one span c. 1822-1868, ending with the proclamation of 12 March 1868; nominal end none | 'b' a gap 1848-1852 (+1 span,
     +1 phase).
  D3 The Pedi kingdom (C029, add): 'a' two spans, c. 1780-1826 and c. 1828-1879: the Ndebele overthrew the Maroteng (c. 1826) and Sekwati's
     people sheltered with the Venda for some years before he rebuilt the paramountcy at Phiring (Delius: the polity from 1828) | 'b' one span
     c. 1780-1879 (-1 span).
  D4 The end of the Pedi kingdom: 'a' 1879, Sekhukhune's defeat and capture (2 December 1879); the peace of Botshabelo (February 1877) and the
     British annexation of the Transvaal (April 1877) were not acted on in Bopedi, which fought on; nominal end 1882 | 'b' end 1877 (-2 years,
     -1 phase boundary).
  D5 The Venda kingdom (C020, test): 'a' the Ramabulana kingdom of Makhado and Mphephu passes (F3: the subordinate mahosi of western
     Soutpansberg held from 1864 to 1898; I4: Tregardt's journal 1836, the Schoemansdal Boers, the Berlin missionaries) and is added for
     1864-1898; the Singo state of Dzata (c. 1700-c. 1780) is `i4` | 'b' start c. 1836, Ramabulana's seizure of the kingship (+28 years,
     +1 phase, +2 rows).
  D6 The Tlokwa of Mmanthatisi and Sekonyela (C020, test): 'a' `filter` (a refugee and raiding chiefdom of the Mfecane that held no conquered
     chiefdoms as dependants for about 25 years; R1 a) | 'b' added for c. 1824-1853 at Marabeng and Jwalaboholo (+1 polity, +2 phases, +2 rows).
  D7 The Ngwato kingdom (C027, test): 'a' passes (F3: the Kalanga, Birwa and Tswapong chiefdoms held as subjects from Sekgoma I) and is added
     for c. 1835-1885; Sechele's backing of Macheng (1857) and Sekgoma (1858) was aid to rival heirs of the house, who then ruled by the
     Ngwato kgotla (no Kwena governor, tribute or war-service followed) | 'b' a dependency gap 1857-1859 (+1 span).
  D8 The Tawana kingdom (C027, test): 'a' passes (F3: the Yei, Mbukushu, Subiya and Herero of Ngamiland held as subjects from Letsholathebe I)
     and is added for c. 1840-1894: Ngamiland was put in the protectorate by the British and German governments (1890) but British officials
     first came in 1894 | 'b' end 1890 (-4 years).
  D9 The end of the Ngwato kingdom: 'a' 1885: the protectorate proclaimed after Warren's expedition was acted on at once (Warren's treaties
     with Khama, the Bechuanaland Police on the frontier; S322 R4 a) | 'b' 1891, when the High Commissioner took over the administration and
     appointed officials (+6 years).
  D10 The Kwena and Ngwaketse kingdoms (C027, test): 'a' `filter`: they held subject desert-dwellers and led alliances, but held no other
     chiefdoms as dependants for about 25 years (the Ngwaketse split 1817-1857 and the Kwena 1827-1853) | 'b' each added to 1885 (+2 polities,
     about +5 phases, +8 rows).
  D11 The Lobedu and the other Sotho-Tswana chiefdoms (C025): 'a' the Lobedu queenship `i4` (no two successive queens in a record of their
     time in the sources read) and the other chiefdoms `filter` | 'b' both `defer` to the Stage 3 close.
Run from the repo root:  python changes/S340_G16_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S340')
DATE = '2026-11-30'
W = 'enwiki'
GBR = 'P00859'
TAG = ('S3-G16-B5 (S340): ', 'S3-G16-B5（S340）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    BAW=('enwiki_basotho_g16b5', 'English Wikipedia, "Moshoeshoe I", "History of Lesotho", "Basutoland", "Thaba Bosiu", "Free State–Basotho Wars", '
         '"Battle of Berea" (read through the API in the built-in browser, S340)', 'https://en.wikipedia.org/wiki/Moshoeshoe_I',
         'Moshoeshoe (c. 1786 - 11 March 1870) succeeded his father as chief of the Bamokoteli in 1820, settled at Butha-Buthe and "became the '
         'first and ultimately longest-serving King of Lesotho in 1822"; moved to Thaba Bosiu (July 1824); the Paris missionaries from 1833; the '
         'Napier Treaty (1843); Smith\'s agreement of 1848 on British paramount authority north of the Orange (the Orange River Sovereignty); Warden '
         'beaten at Viervoet (30 June 1851); Berea (20 December 1852); the Tlokwa of Sekonyela crushed at Khoro-e-Betloa (November 1853); the '
         'Free State wars 1858, 1865-1868, the Treaty of Thaba Bosiu (1866); the proclamation of 12 March 1868 that made the Basotho British '
         'subjects; annexed to the Cape (1871), a crown colony again from 18 March 1884; Lesotho independent 4 October 1966.'),
    PDW=('enwiki_pedi_g16b5', 'English Wikipedia, "Pedi people", "Sekhukhune", "Sekwati", "Mampuru II" (built-in browser, S340)',
         'https://en.wikipedia.org/wiki/Pedi_people',
         'The Pedi paramountcy formed in the late 18th century by bringing neighbouring chiefdoms under the Maroteng; Thulare (c. 1780-1820; died '
         '1824 in "Sekwati"), capital Manganeng on the Steelpoort; about 1826 Mzilikazi\'s Ndebele overthrew the Pedi regime and killed several of '
         'Thulare\'s sons; Sekwati returned, chose Phiring and reunited the chiefdoms, then moved to Thaba Mosega; Potgieter\'s siege (1852); the '
         'Steelpoort border with Lydenburg (1857); Sekhukhune I 21 September 1861 - 13 August 1882; the ZAR declared war 16 May 1876 and was '
         'beaten (2 August 1876); peace signed at Botshabelo 16 February 1877; the British annexation of the Transvaal (12 April 1877); Wolseley\'s '
         'assault, Sekhukhune captured 2 December 1879, imprisoned in Pretoria; released under the Pretoria Convention (1881), killed by Mampuru '
         'at Manoge (13 August 1882); chiefs of subordinate kgoro took their principal wives from the ruling house.'),
    VNW=('enwiki_venda_g16b5', 'English Wikipedia, "Venda kingdom", "Makhado", "Dzata", "Venda people" (built-in browser, S340)',
         'https://en.wikipedia.org/wiki/Venda_kingdom',
         'The Singo state of Dzata (late 17th century to c. 1780), known from tradition; after its fragmentation the Ramabulana, Tshivhase and '
         'Mphaphuli dynasties; Ramavhoya and Ramabulana (c. 1830), Tregardt (1836); Schoemansdal (1848); Ramabulana died 1864, Makhado installed '
         'by the makhadzi and khosimunene, capital Luatame, the ZAR recognised Davhana; the Boers driven from Schoemansdal (1867); Makhado '
         'recognised British governance up to the Limpopo (1877) but kept de facto sovereignty, refused ZAR taxes, "defined the size of his state '
         'by the many subordinate rulers", subjugated Tshivhase and Mphaphuli mahosi (1881-1883); the Land Commission\'s core of 15,420 km2; '
         'Makhado died 1895, Maemu installed then driven out, Mphephu installed; the ZAR invasion of 1898, Mphephu fled to the BSAC territory.'),
    TSW=('enwiki_tswana_g16b5', 'English Wikipedia, "Ngwato tribe", "Khama III", "Sekgoma I", "Sechele I", "Kwena clan", "Bangwaketse", "Makaba II", '
         '"Gaseitsiwe", "Batawana people", "Bechuanaland Protectorate", "British Bechuanaland" (built-in browser, S340)',
         'https://en.wikipedia.org/wiki/Bechuanaland_Protectorate',
         'Ngwato: ruled a majority Kalanga population with the Basarwa, Birwa and Tswapong; Sekgoma I kgosi c. 1834-1857, 1858-1866, 1873-1875; '
         'Macheng installed with Sechele\'s backing (1857) and overthrew Sekgoma (1866); the Tswapong of Lerala "a tributary of the Ngwato"; Khama '
         'III extended Ngwato power "over a host of subject peoples", king from 1875 (Serowe war). Kwena: Sechele (1812-1892) ruled half the '
         'Kwena from c. 1831, reunited them, Kolobeng and Livingstone (1847); Dimawe (1852). Ngwaketse: Makaba II (c. 1790-1824) a raiding state, '
         'held the Mmanaana Kgatla 1820-1824; the split after 1824; Gaseitsiwe reunited them (1853-1857). Tawana: left the Ngwato c. 1790-1800 '
         'for Lake Ngami; driven out by the Kololo (c. 1825), Mogalakwe\'s return. Protectorate established 31 March 1885 after Warren\'s treaties; '
         'the local rulers left in power, British administration "limited to the police force"; on 9 May 1891 the High Commissioner took over '
         'and "the de facto independence of Bechuanaland ended"; Ngamiland added 30 June 1890, British officials first there in 1894. British '
         'Bechuanaland a crown colony 30 September 1885 - 16 November 1895.'),
    TLW=('enwiki_tlokwa_lobedu_g16b5', 'English Wikipedia, "Mmanthatisi", "Tlôkwa people", "Rain Queen", "Lobedu people" (built-in browser, S340)',
         'https://en.wikipedia.org/wiki/Mmanthatisi',
         'Mmanthatisi regent for Sekonyela from 1813 to 1824; the Tlokwa driven west by the Hlubi and Ngwane (1822), raided the highveld with up to '
         '35,000-40,000 followers; Sekonyela at Marabeng and Jwalaboholo until Moshoeshoe crushed him (1853). The Lobedu queens (Modjadji I '
         'c. 1800-1854) receive "wives" from the households of subject chiefs; Krige and Krige (1943).'),
    WSBW=('worldstatesmen_botswana_native', 'WorldStatesmen, "Botswana Traditional States" (Botswana_native.html), read 2026-11-30 (S340)',
          'https://www.worldstatesmen.org/Botswana_native.html',
          'The eight principal tribes. baNgwato: Kgari 1817-1828, Sedimo regent 1828-1833, Khama II 1833-1835, Sekgoma I 1835-1857, Matsheng '
          '1857-1859, Sekgoma 1859-1866, Matsheng 1866-1872, Kgama III 1872-1873, Sekgoma 1873-1875, Kgama III 1875-21 Feb 1923. baTawana: Tawana '
          'I 1795-1820, Moremi I 1820-1828, Sedumedi (acting) 1828-1840, Mogalakwe (acting) 1840-1847, Letsholathebe I 1847-1874, Meno (acting) '
          '1875-1876, Dithapo (acting) 1876, Moremi II 1876-4 Nov 1890, Dithapo (acting) 1890-1891, Sekgoma (acting) 1891-1906. baKwena split '
          '1827-1853 (Setshele I 1831-1892). baNgwaketse split 1817-1857 (Gaseitsiwe 1857-1889). Every tribe: "23 Mar 1885 British protectorate".'),
    WSB=('worldstatesmen_south_africa_bantu', '', '', ''),
    PDI=('pedi_independent_g16b5', 'Independent extracts on the Pedi: P. Delius, The Pedi polity under Sekwati and Sekhukune, 1828-1880 (PhD, SOAS, 1980; '
         'abstract: the polity "from 1828 ... until its defeat in November of 1879"); South African History Online, "Pedi & Anglo-Pedi Wars '
         '1876-1879"; Encyclopedia.com, "Pedi"; Journal of African History 10 (1969), "The fall of the Bapedi of the north-eastern Transvaal" '
         '(the assault of 28 November 1879) (search extracts, 2026-11-30)', 'https://soas-repository.worktribe.com/output/385539/the-pedi-polity-under-sekwati-and-sekhukune-1828-1880',
         'Thulare established an empire with its capital at Manganeng by 1800; about 1826 Mzilikazi\'s Ndebele overthrew the Pedi regime; '
         'Sekwati returned and, from Phiring, "became paramount chief over an accretion of chiefdoms"; the subordinate chiefs took their principal '
         'wives from the ruling dynasty; the battle of 28 November - 2 December 1879.'),
    BAI=('basotho_independent_g16b5', 'Independent extracts on the Basotho: Britannica, "Lesotho: the Sotho kingdom (1824-69)"; South African History Online, '
         '"King Moshoeshoe I", "Basotho", "The Boer Republics and the Basotho kingdom" (search extracts, 2026-11-30)',
         'https://www.britannica.com/place/Lesotho/The-Sotho-kingdom-1824-69',
         'In 1824 Moshoeshoe occupied Thaba Bosiu, "the defensive centre from which he incorporated many other individuals, lineages, and chiefdoms '
         'into what became the kingdom of the Sotho"; the Paris missionaries at Thaba Bosiu in 1833; the Napier Treaty recognised most of the '
         'territory he claimed, including land of the Rolong, Taung, Kora and Tlokoa; Smith\'s proclamation of 1848.'),
    VNI=('venda_independent_g16b5', 'Independent extracts on the Venda: M. H. Nemudzivhadi, The attempts by Makhado to revive the Venda Kingdom, 1864-1895 '
         '(MA, Potchefstroom; NWU repository) and The conflict between Mphephu and the South African Republic, 1895-1899 (MA, UNISA, 1977); '
         'J. Tempelhoff and H. Nemudzivhadi, "Riding the storm of change" (New Contree 45, 1999); L. F. Braun, "The returns of the king" (JSAS 39, '
         '2013) (search extracts, 2026-11-30)', 'https://repository.nwu.ac.za/handle/10394/1002',
         'The war of succession between Ramabulana and Ramavhoya coincided with Tregardt (1836) and Potgieter (1848); Makhado compelled the Boers to '
         'evacuate Schoemansdal (1867), "forges unity" 1883-1888; Luatame burnt on 16 November 1898 and Mphephu crossed the Limpopo.'),
    TSI=('tswana_independent_g16b5', 'Independent extracts on the Tswana states: T. Tlou, A history of Ngamiland, 1750-1906: the formation of an African '
         'state (Gaborone, 1985; catalogue note: the Batawana, BaMbukushu, BaYei and BaSarwa); the Journal of African History article on taxation in '
         'the Bechuanaland Protectorate ("the other groups under Tswana overrule were treated as subordinate or subject tribes paying tribute"); '
         'J. B. Gewald, "Herero refugees and patronage politics in Ngamiland" (JAH 43, 2002) (search extracts, 2026-11-30)',
         'https://glottolog.org/resource/reference/id/98755',
         'The Tawana broke away from the Ngwato by c. 1795 and settled at Lake Ngami; subordinate or subject tribes paying tribute under Tswana '
         'overrule; the Herero refugees in Ngamiland after 1890.'),
    SHR=('sahris_kwabulawayo', 'SAHRIS site records (South African Heritage Resources Agency) and Whitelaw, "A survey of Bulawayo, Shaka\'s capital" '
         '(Southern African Field Archaeology, 1994) (search extracts, 2026-11-30)', 'https://www.sahris.org.za/node/41165',
         'Shaka\'s military kraal Bulawayo II "about 32 kilometres north of Eshowe", on the Eshowe-Empangeni road above the Mhlatuze valley.'))
for k, (sid, cit, url, note) in S.items():
    if cit:
        d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (8 Wikidata requests); the S339 place given coordinates
d.set_term('places', 'place.kwabulawayo', source=X2(W, SHR), lat='-28.6', lon='31.5',
           reason='fetch_wikidata.py found no coordinates for Q4987234: the site of Bulawayo II about 32 km north of Eshowe (SAHRIS), rounded')
d.add_term('titles', source=PDW, id='title.kgoshi', en='Kgoshi', zh='科希', note_en='The Pedi king ("lord"; Northern Sotho kgoši, the Tswana kgosi); kept untranslated (A.4)',
           note_zh='佩迪国王之称（“主”；北索托语kgoši，茨瓦纳语kgosi）；保留原称（A.4）', gender='m')
d.add_term('titles', source=TSW, id='title.kgosi', en='Kgosi', zh='科西', note_en='The Tswana king or chief of a morafe ("lord"); kept untranslated (A.4)',
           note_zh='茨瓦纳莫拉费之国王或酋长（“主”）；保留原称（A.4）', gender='m')
d.add_term('titles', source=VNW, id='title.thovhele', en='Thovhele', zh='托韦莱', note_en='The Venda king (also khosikhulu, "great chief"); kept untranslated (A.4)',
           note_zh='文达国王之称（亦称“霍西库卢”，即“大酋长”）；保留原称（A.4）', gender='m')
d.add_term('ethnic_groups', source=PDW, id='eth.pedi', en='Pedi', zh='佩迪', parent='eth.sotho', note_en='The Northern Sotho people of the Maroteng paramountcy between the Olifants and the Steelpoort',
           note_zh='奥利凡茨河与斯蒂尔普特河间马罗滕最高酋长国之北索托民族', level='people')
d.request_wikidata('ethnic_groups', 'eth.pedi', 'Pedi people')
d.add_term('ethnic_groups', source=VNW, id='eth.venda', en='Venda', zh='文达', parent='eth.bantu', note_en='The people of the Soutpansberg, of Shona and Sotho origins, under the Singo dynasties',
           note_zh='苏特潘斯山之民，源出绍纳与索托，受辛戈诸王系统治', level='people')
d.request_wikidata('ethnic_groups', 'eth.venda', 'Venda people')
d.add_term('languages', source=PDW, id='lang.northern_sotho', en='Northern Sotho (Sepedi)', zh='北索托语（佩迪语）', parent='lang.bantu', note_en='The Sotho-Tswana language of the Pedi',
           note_zh='佩迪人之索托—茨瓦纳语言', level='language', iso639_3='nso', glottocode='nort3233')
d.request_wikidata('languages', 'lang.northern_sotho', 'Northern Sotho')
d.add_term('languages', source=TSW, id='lang.tswana', en='Tswana (Setswana)', zh='茨瓦纳语', parent='lang.bantu', note_en='The Sotho-Tswana language of the Tswana merafe',
           note_zh='茨瓦纳诸莫拉费之索托—茨瓦纳语言', level='language', iso639_3='tsn', glottocode='tswa1253')
d.request_wikidata('languages', 'lang.tswana', 'Tswana language')
d.add_term('languages', source=VNW, id='lang.venda', en='Venda (Tshivenda)', zh='文达语', parent='lang.bantu', note_en='The language of the Venda, between Shona and Sotho',
           note_zh='文达人之语言，介于绍纳语与索托语之间', level='language', iso639_3='ven', glottocode='vend1245')
d.request_wikidata('languages', 'lang.venda', 'Venda language')
for src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (BAW, 'place.thaba_bosiu', 'Thaba Bosiu', '塔巴博修', 'Moshoeshoe\'s mountain stronghold from July 1824', '1824年7月起莫舒舒之山寨', 'Thaba Bosiu', '塔巴博修', 'LSO', 'Thaba Bosiu'),
        (TSW, 'place.shoshong', 'Shoshong', '绍雄', 'The Ngwato capital under Sekgoma I and Khama III, to 1889', '塞戈马一世与卡马三世时之恩瓦托都城，至1889年', 'Shoshong', '绍雄', 'BWA', 'Shoshong'),
        (TSW, 'place.toteng', 'Toteng', '托腾', 'The Tawana town by Lake Ngami under Letsholathebe I', '莱措拉泰贝一世时恩加米湖畔之塔瓦纳城', 'Toteng', '托腾', 'BWA', 'Toteng')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n + 1 > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. new polities: Basotho (C036, D1-D2), Pedi (C029, D3-D4), Venda (C020, D5), Ngwato (C027, D7, D9), Tawana (C027, D8)
SRC = {}
BASRC = X2(W, BAW, BAI)
BAS = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Basotho Kingdom', name_zh='巴索托王国', qualifier_en='1822–1868',
                               qualifier_zh='1822—1868年', founder_en='Moshoeshoe I', founder_zh='莫舒舒一世', present_day_codes='LSO;ZAF'),
    spans=[dict(start=1822, end=1868, start_precision=CA, end_precision=XA, certainty=PB, source=BASRC, note_en=TAG[0] +
        'The kingdom of Moshoeshoe I in the Caledon valley and the Maloti, planned as an add in S335 (C036, an S41 candidate) under R1 a. D1 a: the '
        'start is set at c. 1822, when Moshoeshoe, chief of the Bamokoteli from 1820, gathered the Bakoena, Bafokeng, Zizi and other refugees of '
        'the Difaqane under him at Butha-Buthe (enwiki: king from 1822); from Thaba Bosiu (July 1824) he "incorporated many other individuals, '
        'lineages, and chiefdoms" (Britannica) and held the Phuthi of Morosi, the Taung of Moletsane and others as dependants for well over 25 '
        'years (F3). Nominal start: 1820 (Moshoeshoe chief of the Bamokoteli; D1 b: 1824). He drove off the Ndebele (1831) and the Kora and Griqua '
        'raiders, invited the Paris missionaries (1833) and made the Napier Treaty with the Cape (1843). D2 a: Smith\'s proclamation of the Orange '
        'River Sovereignty (1848) claimed British paramount authority north of the Orange, but its Resident\'s attempts to draw borders and take '
        'cattle were defeated at Viervoet (1851) and Berea (1852), and the king kept his own wars and succession (S322 R4 a; D2 b: a gap '
        '1848-1852). The Free State wars (1858, 1865-1868) cost the kingdom most of its arable land (Treaty of Thaba Bosiu, 1866). Ends on 12 March '
        '1868, when High Commissioner Wodehouse, at Moshoeshoe\'s request, proclaimed the Basotho British subjects and their country British '
        'territory (Basutoland, A0785). Nominal end: none (Moshoeshoe and his successors reigned on as paramount chiefs under the British; the '
        'Kingdom of Lesotho, P01211, is the kingdom restored in 1966, after 98 years, §3.3). Evidence tier A (I4 v1.24): the Paris missionaries '
        'wrote at Thaba Bosiu from 1833, before the midpoint 1845.',
        note_zh=TAG[1] + '莫舒舒一世于卡利登河谷与马洛蒂山之王国，S335依R1 a计划增补（C036，S41候选）。D1 a：起始定于约1822年，时1820年起为巴莫科泰利酋长之莫舒舒于布塔—布泰聚合巴科埃纳、'
        '巴福肯、齐齐等迪法卡内难民（英文维基：1822年起为王）；自塔巴博修（1824年7月）起“吸纳众多个人、世系与酋邦”（大英百科），以莫罗西之普蒂人、莫莱察内之塔翁人等为附庸远逾25年（F3）。名义起始：'
        '1820年（莫舒舒为巴莫科泰利酋长；D1 b：1824年）。其击退恩德贝莱人（1831年）与科拉、格里夸袭掠者，邀巴黎传教士（1833年），并与开普订纳皮尔条约（1843年）。D2 a：史密斯宣布之奥兰治河主权地'
        '（1848年）主张英国对奥兰治河以北之最高权威，然其驻扎官划界与索牛之举于菲尔福特（1851年）与贝雷亚（1852年）受挫，国王保有自主战争与继承（S322 R4 a；D2 b：1848—1852年中断）。自由邦诸战'
        '（1858年、1865—1868年）使王国失去大部可耕地（1866年塔巴博修条约）。止于1868年3月12日：高级专员沃德豪斯应莫舒舒之请宣布巴索托人为英国臣民、其地为英国领土（巴苏陀兰，A0785）。名义终止：无'
        '（莫舒舒及其继任者于英国治下以最高酋长在位；莱索托王国P01211为1966年复立之王国，相隔98年，§3.3）。证据等级A（I4 v1.24）：巴黎传教士自1833年起于塔巴博修记述，在中点1845年之前。')],
    phases=[P(1822, 1831, 'Butha-Buthe and Thaba Bosiu', '布塔—布泰与塔巴博修',
              'From the gathering at Butha-Buthe (c. 1822): the Tlokwa siege, the move to Thaba Bosiu (1824), the refugees and chiefdoms incorporated, '
              'until the Ndebele attack (c. 1831).',
              '自布塔—布泰聚众（约1822年）起：特洛夸人之围，迁塔巴博修（1824年），吸纳难民与酋邦，至恩德贝莱来攻（约1831年）止。',
              short=('the gathering of the refugees at the two mountain strongholds', '两山寨聚合难民之时')),
            P(1831, 1848, 'Missions and the Napier Treaty', '传教与纳皮尔条约',
              'From the Ndebele repulse (c. 1831): the Kora raids, the Paris mission (1833), Morija and the Sesotho books, horses and guns, the Boer '
              'trekkers in the Caledon valley, the Napier Treaty (1843), until the Orange River Sovereignty (1848).',
              '自击退恩德贝莱（约1831年）起：科拉人之袭掠，巴黎传教团（1833年），莫里亚与索托语书籍，马匹与火枪，卡利登河谷之布尔移民，纳皮尔条约（1843年），至奥兰治河主权地（1848年）止。'),
            P(1848, 1854, 'The Orange River Sovereignty', '奥兰治河主权地',
              'From Smith\'s proclamation (1848): Warden\'s border lines, Viervoet (1851), Berea (1852), the defeat of Sekonyela (1853), until the '
              'British withdrawal (1854).', '自史密斯之宣告（1848年）起：沃登之界线，菲尔福特（1851年），贝雷亚（1852年），击败塞孔耶拉（1853年），至英国撤离（1854年）止。',
              short=('the British claim of paramountcy, which the king defeated', '国王所挫败之英国最高权主张')),
            P(1854, 1868, 'The Free State wars', '自由邦诸战',
              'From the Bloemfontein Convention (1854): the border raids, Senekal\'s War (1858), the Seqiti War and the siege of Thaba Bosiu (1865), the '
              'Treaty of Thaba Bosiu (1866), until the British proclamation (1868).',
              '自布隆方丹公约（1854年）起：边境袭掠，塞内卡尔之战（1858年），塞基蒂之战与塔巴博修之围（1865年），塔巴博修条约（1866年），至英国宣告（1868年）止。')],
    ratings={}, source=BASRC, reason_en='S335 C036 planned add: the Basotho Kingdom, c. 1822–1868')

PDSRC = X2(W, PDW, WSB, PDI)
PED = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='B', name_en='Pedi Kingdom', name_zh='佩迪王国',
                               founder_en='Thulare', founder_zh='图拉雷', present_day_codes='ZAF'),
    spans=[dict(start=1780, end=1826, start_precision=CA, end_precision=CA, certainty=PB, source=PDSRC, note_en=TAG[0] +
        'The paramountcy of the Maroteng house over the Pedi and the neighbouring Northern Sotho chiefdoms between the Olifants and the Steelpoort '
        '(Bopedi, the "Marota Empire"), planned as an add in S335 (C029) under R1 a. The start is set at c. 1780, when Thulare brought the '
        'neighbouring chiefdoms under the Maroteng and ruled from Manganeng on the Steelpoort, with influence west to the Rustenburg country: other '
        'chiefdoms held as dependants for well over 25 years (F3), their chiefs taking their principal wives from the ruling house. Traditional '
        '(nominal) start: c. 1650 (the Maroteng settled south of the Steelpoort). After Thulare\'s death (1824) his sons fought for the succession '
        'and the Ndwandwe raided; D3 a: about 1826 Mzilikazi\'s Ndebele overthrew the Pedi regime and killed Malekutu, Phetedi and other sons of '
        'Thulare, and the Pedi scattered (D3 b: one span). Ends c. 1826. Evidence tier B (I4 v1.24): the first contemporary records read are the '
        'Ohrigstad Boers\' dealings with Sekwati (1845), within 25 years of the midpoint 1831, and Thulare and his sons are known from the '
        'traditions collected by Merensky, Winter and Hunt (borderline, decided as tradition).',
        note_zh=TAG[1] + '马罗滕王室对奥利凡茨河与斯蒂尔普特河间佩迪及邻近北索托诸酋邦之最高酋长国（博佩迪，“马罗塔帝国”），S335依R1 a计划增补（C029）。起始定于约1780年，时图拉雷使邻近诸酋邦归附'
        '马罗滕，都斯蒂尔普特河畔之曼加嫩，影响西及勒斯滕堡一带：以他酋邦为附庸远逾25年（F3），其酋长自王室娶正妻。传统（名义）起始：约1650年（马罗滕人定居斯蒂尔普特河以南）。图拉雷卒（1824年）'
        '后诸子争位，恩德万德韦人来袭；D3 a：约1826年姆齐利卡齐之恩德贝莱人推翻佩迪政权，杀马莱库图、佩泰迪等图拉雷诸子，佩迪人四散（D3 b：单一时段）。止于约1826年。证据等级B（I4 v1.24）：所读最早'
        '同时代记载为奥里赫斯塔德布尔人与塞夸蒂之往来（1845年），距中点1831年不足25年，图拉雷及其诸子据梅伦斯基、温特与亨特所辑传说而知（临界，判为传说）。'),
           dict(start=1828, end=1879, start_precision=CA, end_precision=XA, certainty=PB, source=PDSRC, note_en=
        'After a gap (c. 1826-1828: the Pedi scattered after the Ndebele conquest; Sekwati and his followers sheltered with the Venda chiefdom of '
        'Ramapulana), Sekwati, a surviving son of Thulare, returned, chose the mountain stronghold of Phiring and "became paramount chief over an '
        'accretion of chiefdoms" (SAHO; Delius dates the polity from 1828; same house after about 2 years). He survived the Ndebele, Zulu and Swazi '
        'raids and Potgieter\'s siege (1852), moved to Thaba Mosega and agreed the Steelpoort as the border with Lydenburg (1857). Sekhukhune I '
        'seized the succession from Mampuru (1861), armed his regiments with guns bought with migrant wages and defeated the South African Republic '
        '(1876). D4 a: the peace signed at Botshabelo (16 February 1877) and the British annexation of the Transvaal (April 1877) were not acted on '
        'in Bopedi: Sekhukhune paid no tax and beat three British attacks (1878-1879) (D4 b: end 1877). Ends in 1879: Wolseley\'s British, Boer and '
        'Swazi army stormed Tsate (28 November - 2 December 1879) and Sekhukhune was captured and imprisoned in Pretoria. Nominal end: 1882 '
        '(Sekhukhune, released under the Pretoria Convention in 1881, lived at Manoge until Mampuru killed him; the Pedi kingship reigns on).',
        note_zh='经中断（约1826—1828年：恩德贝莱征服后佩迪人四散；塞夸蒂及其从者避居文达人拉马普拉纳酋邦）后，图拉雷幸存之子塞夸蒂返回，择山寨菲林，“成为诸多酋邦之最高酋长”（SAHO；德利乌斯自'
        '1828年计此政体；约2年后同王室）。其历经恩德贝莱、祖鲁与斯威士之袭掠及波特希特之围（1852年），迁塔巴莫塞加，并与莱登堡议定以斯蒂尔普特河为界（1857年）。塞库库内一世自马姆普鲁手中夺得继承'
        '（1861年），以劳工工资购枪武装团营，并击败南非共和国（1876年）。D4 a：博察贝洛所签和约（1877年2月16日）与英国吞并德兰士瓦（1877年4月）均未在博佩迪施行：塞库库内不纳税，并三败英军'
        '（1878—1879年）（D4 b：止于1877年）。止于1879年：沃尔斯利之英、布尔与斯威士联军攻陷察特（1879年11月28日至12月2日），塞库库内被俘，囚于比勒陀利亚。名义终止：1882年（塞库库内依比勒陀利亚'
        '公约于1881年获释，居马诺赫，至为马姆普鲁所杀；佩迪王位延续至今）。')],
    phases=[P(1780, 1824, 'Thulare', '图拉雷',
              'From Thulare\'s rise (c. 1780): the chiefdoms brought under the Maroteng, Manganeng on the Steelpoort, the raids west to the '
              'Rustenburg country, until his death (1824).', '自图拉雷崛起（约1780年）起：诸酋邦归附马罗滕，斯蒂尔普特河畔之曼加嫩，西掠至勒斯滕堡一带，至其卒（1824年）止。'),
            P(1824, 1826, 'Succession war and the Ndebele conquest', '继承之争与恩德贝莱征服',
              'From Thulare\'s death (1824): Malekutu and Phetedi against their brothers, the Ndwandwe raid, until Mzilikazi\'s conquest (c. 1826).',
              '自图拉雷卒（1824年）起：马莱库图与佩泰迪与诸兄弟相争，恩德万德韦人来袭，至姆齐利卡齐之征服（约1826年）止。',
              short=('the succession war that ended in the Ndebele conquest', '终于恩德贝莱征服之继承战争')),
            P(1828, 1852, 'Sekwati\'s restoration', '塞夸蒂之复兴',
              'From Sekwati\'s return (c. 1828): Phiring, the chiefdoms gathered again, the Ndebele, Zulu and Swazi raids, the Boers at Ohrigstad '
              '(1845) and Lydenburg, until Potgieter\'s siege (1852).',
              '自塞夸蒂返回（约1828年）起：菲林，重聚诸酋邦，恩德贝莱、祖鲁与斯威士之袭掠，奥里赫斯塔德（1845年）与莱登堡之布尔人，至波特希特之围（1852年）止。'),
            P(1852, 1861, 'Sekwati at Thaba Mosega', '塞夸蒂于塔巴莫塞加',
              'From Potgieter\'s siege of Phiring (1852): the move to Thaba Mosega, the Steelpoort border (1857), the Berlin missionaries, until '
              'Sekwati\'s death (1861).', '自波特希特围菲林（1852年）起：迁塔巴莫塞加，斯蒂尔普特河界（1857年），柏林传教士，至塞夸蒂卒（1861年）止。',
              short=('the last years of Sekwati after the Boer siege', '布尔之围后塞夸蒂之末年')),
            P(1861, 1879, 'Sekhukhune I', '塞库库内一世',
              'From Sekhukhune\'s seizure of the succession (1861): the guns, the expulsion of the converts, the Swazi attack, the war with the South '
              'African Republic (1876), the British wars, until his capture (1879).',
              '自塞库库内夺得继承（1861年）起：火枪，驱逐皈依者，斯威士之攻，与南非共和国之战（1876年），对英诸战，至其被俘（1879年）止。')],
    ratings={}, source=PDSRC, reason_en='S335 C029 planned add: the Pedi Kingdom, c. 1780–1826 and c. 1828–1879')

VNSRC = X2(W, VNW, WSB, VNI)
VEN = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Venda Kingdom', name_zh='文达王国', founder_en='', founder_zh='',
                               present_day_codes='ZAF', enwiki='Venda kingdom', wikidata='Q138007363'),
    spans=[dict(start=1864, end=1898, start_precision=YR, end_precision=XA, certainty=PB, source=VNSRC, note_en=TAG[0] +
        'The Venda kingdom of the Ramabulana branch of the Singo dynasty in western Soutpansberg, tested in G16 B5 (S335 C020) under R1 a. D5 a: it '
        'passes F3 from Makhado, whom the makhadzi and the khosimunene installed after Ramabulana\'s death (1864): he ruled from Luatame through '
        'many subordinate mahosi, by whom he "defined the size of his state", forced the Boers out of Schoemansdal (1867), drew in Tshivhase and '
        'Mphaphuli chiefs in the drought of 1881-1883 and backed Makwarela in Ha-Mphaphuli (1891); and I4: Tregardt\'s journal (1836) names '
        'Ramavhoya and Ramabulana, and Makhado is in the Boer and Berlin mission records. The ZAR\'s recognition of his brother Davhana (1864) '
        'and Makhado\'s acknowledgement of British rule to the Limpopo (1877, with a payment the Venda counted as tribute) left him his own '
        'succession, wars and courts. Nominal start: c. 1700 (the Singo kings of Dzata, recorded `i4`, X1504; D5 b: start c. 1836 at '
        'Ramabulana). After Makhado\'s death (1895) the mahosi drove out Maemu and installed Mphephu, who refused the ZAR\'s boundaries and taxes. '
        'Ends in 1898: the ZAR invaded Ha-Ramabulana, Luatame was burnt (16 November 1898) and Mphephu fled across the Limpopo. Nominal end: none '
        '(Mphephu returned under the British, 1901 and 1904, as a chief; the Ramabulana kingship reigns on; the Venda homeland of 1979 is '
        'recorded with the homelands in B8). Evidence tier A (I4 v1.24): the Boer and missionary records of Makhado from 1864 are before the '
        'midpoint 1881.',
        note_zh=TAG[1] + '辛戈王朝拉马布拉纳支于苏特潘斯山西部之文达王国，于G16 B5依R1 a检验（S335 C020）。D5 a：自马卡多起符合F3：拉马布拉纳卒（1864年）后由马卡兹与霍西穆内内立之，都卢阿塔梅，'
        '经众多从属之马霍西统治，“以从属统治者之多寡界定其国”，逐布尔人出舍曼斯达尔（1867年），于1881—1883年旱灾中收服奇瓦塞与姆帕普利诸酋长，并于哈姆帕普利支持马夸雷拉（1891年）；亦符合I4：'
        '特雷加特日记（1836年）记有拉马沃亚与拉马布拉纳，马卡多见于布尔人与柏林传教团记载。南非共和国承认其兄达瓦纳（1864年）与马卡多承认英国统治至林波波河（1877年，所付款项文达人视为贡赋），'
        '均未夺其自主继承、战争与司法。名义起始：约1700年（扎塔之辛戈诸王，录为`i4`，X1504；D5 b：起始约1836年，拉马布拉纳）。马卡多卒（1895年）后，诸马霍西逐马埃穆而立姆佩普，后者拒南非共和国之'
        '划界与赋税。止于1898年：南非共和国入侵哈拉马布拉纳，焚卢阿塔梅（1898年11月16日），姆佩普逃过林波波河。名义终止：无（姆佩普于英国治下以酋长身份返回，1901年与1904年；拉马布拉纳王位延续至今；'
        '1979年文达黑人家园于B8与诸家园同录）。证据等级A（I4 v1.24）：1864年起布尔人与传教士关于马卡多之记载在中点1881年之前。')],
    phases=[P(1864, 1895, 'Makhado', '马卡多',
              'From Makhado\'s installation (1864): Luatame, the war that drove the Boers from Schoemansdal (1867), the Gaza and Swazi attacks repelled, '
              'the British commissioners (1877), the drought and the eastern chiefs, until his death (1895).',
              '自马卡多即位（1864年）起：卢阿塔梅，逐布尔人出舍曼斯达尔之战（1867年），击退加扎与斯威士之攻，英国专员（1877年），旱灾与东部诸酋，至其卒（1895年）止。'),
            P(1895, 1898, 'Mphephu and the Boer invasion', '姆佩普与布尔入侵',
              'From Makhado\'s death (1895): Maemu\'s installation and expulsion, Mphephu, the drought and rinderpest, the refusal of the ZAR\'s '
              'boundaries, until the invasion (1898).', '自马卡多卒（1895年）起：马埃穆之即位与被逐，姆佩普，旱灾与牛瘟，拒南非共和国之划界，至入侵（1898年）止。',
              short=('the last years before the Boer conquest', '布尔征服前之末年'))],
    ratings={}, source=VNSRC, reason_en='S335 C020 tested and passing (W12; D5 a): the Venda Kingdom, 1864–1898')

TSSRC = X2(W, TSW, WSBW, TSI)
NGW = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Ngwato Kingdom', name_zh='恩瓦托王国', founder_en='', founder_zh='',
                               present_day_codes='BWA;ZWE'),
    spans=[dict(start=1835, end=1885, start_precision=CA, end_precision=YR, certainty=PB, source=TSSRC, note_en=TAG[0] +
        'The kingdom of the BamaNgwato at Shoshong, tested in G16 B5 (S335 C027) under R1 a. D7 a: it passes F3 from Sekgoma I (kgosi c. 1835, '
        'WorldStatesmen; c. 1834, enwiki), under whom the Ngwato ruled the Kalanga, Birwa and Tswapong chiefdoms as subjects and tributaries (the '
        'Tswapong of Lerala "a tributary of the Ngwato") for well over 25 years, and I4: the missionaries and hunters met Sekgoma at Shoshong from '
        'the 1840s and named his successors. Nominal start: c. 1780 (the Ngwato settled in their permanent territory, WorldStatesmen; Kgari, '
        '1817-1828, died fighting the Kalanga). Sechele of the Kwena backed the rival heirs Macheng (1857) and Sekgoma (1858) with men, but each '
        'then ruled through the Ngwato kgotla, without a Kwena governor, tribute or service in the Kwena wars (D7 b: a dependency gap 1857-1859). '
        'Khama III, baptised in 1860, overthrew Macheng (1872) and his father (1875), made Christianity the state religion and extended Ngwato '
        'power "over a host of subject peoples". D9 a: ends in 1885 under the S322 R4 a reading: after Warren\'s expedition, whose treaties Khama '
        'accepted, Britain proclaimed the protectorate (March 1885) and took over its foreign relations, with the Bechuanaland Police on its '
        'frontiers (D9 b: 1891, when the High Commissioner took over the administration). Nominal end: none (the Ngwato kgosi reigned on under '
        'the protectorate; Seretse Khama was kgosi before he became the first president of Botswana, P01212). Evidence tier A (I4 v1.24): the '
        'records of the 1840s are before the midpoint 1860.',
        note_zh=TAG[1] + '绍雄之巴马恩瓦托王国，于G16 B5依R1 a检验（S335 C027）。D7 a：自塞戈马一世（WorldStatesmen作约1835年为科西；英文维基作约1834年）起符合F3，其时恩瓦托以卡兰加、比尔瓦与'
        '茨瓦蓬诸酋邦为臣民与纳贡者（莱拉拉之茨瓦蓬人“为恩瓦托之纳贡者”）远逾25年；亦符合I4：19世纪40年代起传教士与猎人于绍雄见塞戈马，并记其继任者。名义起始：约1780年（恩瓦托定居其永久领地，'
        'WorldStatesmen；卡加里，1817—1828年，战卡兰加人而死）。奎纳之塞谢莱以兵助对立继承人马琼（1857年）与塞戈马（1858年），然二人皆经恩瓦托议事会（科特拉）施政，无奎纳总督、贡赋或从征（D7 b：'
        '1857—1859年附庸中断）。1860年受洗之卡马三世推翻马琼（1872年）与其父（1875年），立基督教为国教，并将恩瓦托权力“扩及诸多臣属民族”。D9 a：依S322 R4 a解读止于1885年：沃伦远征后，卡马接受其'
        '诸约，英国宣布保护地（1885年3月），接管其对外关系，贝专纳警察驻其边境（D9 b：1891年，高级专员接管行政）。名义终止：无（恩瓦托科西于保护地下在位；塞雷茨·卡马先为科西，后为博茨瓦纳首任总统，'
        'P01212）。证据等级A（I4 v1.24）：19世纪40年代之记载在中点1860年之前。')],
    phases=[P(1835, 1857, 'Sekgoma I at Shoshong', '塞戈马一世于绍雄',
              'From Sekgoma I\'s accession (c. 1835): Shoshong, the Kalanga and Birwa subjects, the Ndebele raids, the hunting and ivory trade opened '
              'by Livingstone\'s road (1849), until Macheng\'s return (1857).',
              '自塞戈马一世即位（约1835年）起：绍雄，卡兰加与比尔瓦臣民，恩德贝莱之袭掠，利文斯敦之路（1849年）开启之狩猎与象牙贸易，至马琼归来（1857年）止。'),
            P(1857, 1875, 'The contested chieftainship', '争立之酋长位',
              'From Macheng\'s return (1857): Sekgoma restored with Kwena men (1858), the Hermannsburg mission, the Tswapong expedition, Khama\'s '
              'conversion, the civil war of 1866, until Khama\'s seizure of power (1875).',
              '自马琼归来（1857年）起：塞戈马借奎纳兵复位（1858年），赫尔曼斯堡传教团，茨瓦蓬之役，卡马皈依，1866年内战，至卡马掌权（1875年）止。'),
            P(1875, 1885, 'Khama III', '卡马三世',
              'From Khama\'s victory (1875): the Christian kingship, the ban on liquor, the Ndebele frontier, the Boer and Griqua threats, until the '
              'protectorate (1885).', '自卡马获胜（1875年）起：基督教王权，禁酒，恩德贝莱边境，布尔与格里夸之威胁，至保护地（1885年）止。')],
    ratings={}, source=TSSRC, reason_en='S335 C027 tested and passing (W12; D7 a): the Ngwato Kingdom, c. 1835–1885')

TAW = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Tawana Kingdom', name_zh='塔瓦纳王国', founder_en='', founder_zh='',
                               present_day_codes='BWA'),
    spans=[dict(start=1840, end=1894, start_precision=CA, end_precision=YR, certainty=PB, source=TSSRC, note_en=TAG[0] +
        'The kingdom of the Batawana at Lake Ngami and the Okavango (Ngamiland), tested in G16 B5 (S335 C027) under R1 a. D8 a: it passes F3 from '
        'the return to Lake Ngami under the regent Mogalakwe (c. 1840) and Letsholathebe I (1847-1874), under whom the Tawana ruled the Yei, '
        'Mbukushu, Subiya, Sarwa and later the Herero of Ngamiland as subject and tributary groups (Tlou) for well over 25 years, and I4: '
        'Livingstone met Letsholathebe at the lake (1849), and Andersson and the traders named Moremi II. Nominal start: c. 1795 (Tawana\'s '
        'secession from the Ngwato, WorldStatesmen). Before c. 1840 the Kololo of Sebetwane had driven the Tawana from the lake and taken their '
        'chief captive (c. 1825-1835). Moremi II defeated the Ndebele (1884). D8 a: the British and German governments put Ngamiland inside the '
        'protectorate (30 June 1890), but no British officer came until 1894, and the regent Sekgoma Letsholathebe ruled alone; ends in 1894 under '
        'the S322 R4 a reading, when the protectorate\'s officials first acted in Ngamiland (D8 b: 1890). Nominal end: none (the Tawana kgosi '
        'reigned on under the protectorate; the British deposed Sekgoma in 1906). Evidence tier A (I4 v1.24): Livingstone\'s record (1849) is '
        'before the midpoint 1867.',
        note_zh=TAG[1] + '恩加米湖与奥卡万戈（恩加米兰）之巴塔瓦纳王国，于G16 B5依R1 a检验（S335 C027）。D8 a：自摄政莫加拉夸率众返回恩加米湖（约1840年）及莱措拉泰贝一世（1847—1874年）起符合F3，'
        '其时塔瓦纳以恩加米兰之耶伊、姆布库舒、苏比亚、萨尔瓦及后来之赫雷罗为臣属与纳贡群体（特洛）远逾25年；亦符合I4：利文斯敦于湖畔见莱措拉泰贝（1849年），安德松与商人记有莫雷米二世。名义起始：约'
        '1795年（塔瓦纳自恩瓦托分立，WorldStatesmen）。约1840年以前，塞贝特瓦内之科洛洛人曾逐塔瓦纳人离湖并俘其酋长（约1825—1835年）。莫雷米二世击败恩德贝莱人（1884年）。D8 a：英德两国政府将恩加'
        '米兰划入保护地（1890年6月30日），然英国官员至1894年方至，摄政塞戈马·莱措拉泰贝独自统治；依S322 R4 a解读止于1894年，时保护地官员首次于恩加米兰施治（D8 b：1890年）。名义终止：无（塔瓦纳科西'
        '于保护地下在位；英国于1906年废黜塞戈马）。证据等级A（I4 v1.24）：利文斯敦之记载（1849年）在中点1867年之前。')],
    phases=[P(1840, 1874, 'Letsholathebe I at Lake Ngami', '莱措拉泰贝一世于恩加米湖',
              'From the return to the lake (c. 1840): Mogalakwe\'s regency, Letsholathebe I (1847), Livingstone (1849), the subject Yei and Mbukushu, '
              'the ivory and cattle trade, until his death (1874).',
              '自返回湖畔（约1840年）起：莫加拉夸摄政，莱措拉泰贝一世（1847年），利文斯敦（1849年），臣属之耶伊与姆布库舒，象牙与牛之贸易，至其卒（1874年）止。'),
            P(1874, 1894, 'Moremi II and the regency', '莫雷米二世与摄政',
              'From Letsholathebe\'s death (1874): Meno\'s regency, Moremi II (1876), the victory over the Ndebele (1884), the protectorate claim '
              '(1890), Sekgoma\'s regency, until the British officials (1894).',
              '自莱措拉泰贝卒（1874年）起：梅诺摄政，莫雷米二世（1876年），击败恩德贝莱（1884年），保护地之主张（1890年），塞戈马摄政，至英国官员到来（1894年）止。')],
    ratings={}, source=TSSRC, reason_en='S335 C027 tested and passing (W12; D8 a): the Tawana Kingdom, c. 1840–1894')
NEWP = [BAS, PED, VEN, NGW, TAW]
SRC.update({BAS: BASRC, PED: PDSRC, VEN: VNSRC, NGW: TSSRC, TAW: TSSRC})
assert NEWP == ['P02386', 'P02387', 'P02388', 'P02389', 'P02390'], NEWP   # the records name them
d.add_relation(TAW, NGW, 'split_from', start=1840, certainty=PB, source=TSSRC,
               note_en='The Tawana left the Ngwato under Tawana, son of Mathiba, about 1795 (WorldStatesmen; Tlou); the relation is dated from the start of the Tawana Kingdom (c. 1840)',
               note_zh='塔瓦纳人约1795年随马蒂巴之子塔瓦纳离开恩瓦托（WorldStatesmen；特洛）；本关系自塔瓦纳王国起始（约1840年）起计')

# ------------------------------------------------------------------ 2. RULERS (a source on every row)
N_ADD = 0
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
MR, KS, KG, TV, RG = 'title.morena', 'title.kgoshi', 'title.kgosi', 'title.thovhele', 'title.regent'

# --- Basotho: enwiki against Britannica and SAHO (WorldStatesmen's Lesotho page begins with the colony)
add(BAS, 'Moshoeshoe I', '莫舒舒一世', 1822, 1868, CT, 'King from 1822 (enwiki; chief of the Bamokoteli from 1820, SAHO); the row ends with the polity (12 March 1868); paramount chief under the British to his death, 11 March 1870',
    '1822年起为王（英文维基；1820年起为巴莫科泰利酋长，SAHO）；本行止于政体终止（1868年3月12日）；于英国治下为最高酋长，至1870年3月11日卒', MR, sp=CA, alt_name_en='Moshesh', alt_name_zh='莫舍什')

# --- Pedi: enwiki against WorldStatesmen (baPedi)
add(PED, 'Thulare', '图拉雷', 1780, 1824, DP, 'c. 1780-1820 in "Pedi people", "1790? - 1824" in WorldStatesmen; died 1824 ("Sekwati"); also Madile',
    '《佩迪人》作约1780—1820年，WorldStatesmen作“1790?—1824年”；1824年卒（《塞夸蒂》）；又名马迪莱', KS, sp=CA, alt_name_en='Thulare I', alt_name_zh='图拉雷一世')
add(PED, 'Malekutu', '马莱库图', 1824, 1825, PB, 'Eldest son of Thulare, 1824-1825 (WorldStatesmen); killed in the wars that followed (enwiki "Sekwati")',
    '图拉雷长子，1824—1825年（WorldStatesmen）；死于其后之战乱（英文维基《塞夸蒂》）', KS, alt_name_en='Malekutu I', alt_name_zh='马莱库图一世')
add(PED, 'Makgeru', '马克格鲁', 1824, 1825, PB, 'Son of Thulare, rival ruler 1824-1825 (WorldStatesmen)', '图拉雷之子，1824—1825年为对立统治者（WorldStatesmen）', KS, role='rival_claimant')
add(PED, 'Phetedi', '佩泰迪', 1825, 1826, PB, 'Son of Thulare, 1825-1826 (WorldStatesmen "Phethedi"); killed in Mzilikazi\'s conquest (enwiki "Sekwati")',
    '图拉雷之子，1825—1826年（WorldStatesmen作“Phethedi”）；死于姆齐利卡齐之征服（英文维基《塞夸蒂》）', KS, ep=CA)
add(PED, 'Mothodi', '莫托迪', 1825, 1826, PB, 'Son of Morwamotshe, rival ruler 1825-1826 (WorldStatesmen)', '莫尔瓦莫切之子，1825—1826年为对立统治者（WorldStatesmen）', KS, ep=CA, role='rival_claimant')
add(PED, 'Sekwati I', '塞夸蒂一世', 1828, 1861, CT, 'From his return to Phiring (1827 in WorldStatesmen; c. 1824 as successor in enwiki; Delius from 1828); the row starts with the second span; died 20 September 1861',
    '自返回菲林（WorldStatesmen作1827年；英文维基作约1824年继位；德利乌斯自1828年）；本行始于第二时段；1861年9月20日卒', KS, sp=CA)
add(PED, 'Sekhukhune I', '塞库库内一世', 1861, 1879, CT, '21 September 1861 (enwiki; Mampuru briefly in 1861 in WorldStatesmen) - captured 2 December 1879; released 1881, killed 13 August 1882',
    '1861年9月21日（英文维基；WorldStatesmen记马姆普鲁于1861年短暂在位）至1879年12月2日被俘；1881年获释，1882年8月13日遇害', KS, alt_name_en='Matsebe', alt_name_zh='马策贝')

# --- Venda: enwiki against WorldStatesmen (vhaVenda) and Nemudzivhadi
add(VEN, 'Makhado', '马卡多', 1864, 1895, CT, 'Installed 1864 at Ramabulana\'s death over his brother Davhana, whom the ZAR recognised; died 3 September 1895 (enwiki; WorldStatesmen 1864-1895)',
    '1864年拉马布拉纳卒后即位，胜过南非共和国所承认之其兄达瓦纳；1895年9月3日卒（英文维基；WorldStatesmen 1864—1895年）', TV, alt_name_en='Makhado wa Ramavhoya', alt_name_zh='马卡多·瓦·拉马沃亚')
add(VEN, 'Maemu', '马埃穆', 1895, 1895, PB, 'Installed by his mother\'s party after Makhado\'s death and driven out by the mahosi (enwiki; WorldStatesmen 1895-1896)',
    '马卡多卒后由其母一派所立，为诸马霍西所逐（英文维基；WorldStatesmen 1895—1896年）', TV, alt_name_en='Maemu Malise', alt_name_zh='马埃穆·马利塞')
add(VEN, 'Mphephu', '姆佩普', 1895, 1898, CT, 'Installed by the mahosi (1895 in enwiki and Nemudzivhadi; 1896 in WorldStatesmen); fled after the burning of Luatame (16 November 1898); returned under the British, died 1924',
    '由诸马霍西拥立（英文维基与内穆济瓦迪作1895年；WorldStatesmen作1896年）；卢阿塔梅被焚（1898年11月16日）后出逃；英国治下返回，1924年卒', TV, alt_name_en='Mphephu Alilali Tshilamulela', alt_name_zh='姆佩普·阿利拉利·奇拉穆莱拉')

# --- Ngwato: enwiki against WorldStatesmen (baNgwato)
add(NGW, 'Sekgoma I', '塞戈马一世', 1835, 1857, CT, 'c. 1834 (enwiki) or 1835 (WorldStatesmen), after Khama II; stepped down on Macheng\'s return (1857)', '约1834年（英文维基）或1835年（WorldStatesmen），继卡马二世；马琼归来时退位（1857年）', KG, sp=CA)
add(NGW, 'Macheng', '马琼', 1857, 1859, DP, 'The heir freed from the Ndebele and brought back with Sechele\'s backing (1857); overthrown by Sekgoma with Kwena men (1858 in enwiki, 1859 in WorldStatesmen "Matsheng")',
    '自恩德贝莱获释、借塞谢莱之助归来之继承人（1857年）；为借奎纳兵之塞戈马推翻（英文维基作1858年，WorldStatesmen作1859年，“Matsheng”）', KG, alt_name_en='Matsheng', alt_name_zh='马琼')
add(NGW, 'Sekgoma I', '塞戈马一世', 1859, 1866, DP, 'Second reign (1858 in enwiki, 1859 in WorldStatesmen); removed by Macheng in the civil war of 1866', '第二次在位（英文维基作1858年，WorldStatesmen作1859年）；1866年内战中为马琼所废', KG)
add(NGW, 'Macheng', '马琼', 1866, 1872, CT, 'Second reign 1866-1872 (WorldStatesmen); overthrown by Khama (1872)', '第二次在位1866—1872年（WorldStatesmen）；为卡马推翻（1872年）', KG, alt_name_en='Matsheng', alt_name_zh='马琼')
add(NGW, 'Khama III', '卡马三世', 1872, 1873, CT, 'First reign 1872-1873 (WorldStatesmen); restored his father (1873)', '第一次在位1872—1873年（WorldStatesmen）；使其父复位（1873年）', KG, alt_name_en='Kgama III', alt_name_zh='卡马三世')
add(NGW, 'Sekgoma I', '塞戈马一世', 1873, 1875, CT, 'Third reign 1873-1875; overthrown by Khama in the Serowe war; died 1883', '第三次在位1873—1875年；于塞罗韦之战中为卡马推翻；1883年卒', KG)
add(NGW, 'Khama III', '卡马三世', 1875, 1885, CT, 'From 1875 (enwiki and WorldStatesmen); the row ends with the polity (1885); kgosi under the protectorate to his death, 21 February 1923',
    '自1875年（英文维基与WorldStatesmen）；本行止于政体终止（1885年）；于保护地下为科西，至1923年2月21日卒', KG, alt_name_en='Kgama III', alt_name_zh='卡马三世')

# --- Tawana: WorldStatesmen (baTawana) against enwiki and Tlou
add(TAW, 'Mogalakwe', '莫加拉夸', 1840, 1847, PB, 'Acting 1840-1847 (WorldStatesmen); led the escape from the Kololo back to Lake Ngami (enwiki "Batawana people")',
    '1840—1847年代理（WorldStatesmen）；率众自科洛洛人处逃回恩加米湖（英文维基《巴塔瓦纳人》）', RG, sp=CA, role='regent')
add(TAW, 'Letsholathebe I', '莱措拉泰贝一世', 1847, 1874, CT, '1847-1874 (WorldStatesmen); met Livingstone at Lake Ngami (1849)', '1847—1874年（WorldStatesmen）；于恩加米湖见利文斯敦（1849年）', KG, alt_name_en='Lechulatebe', alt_name_zh='莱丘拉泰贝')
add(TAW, 'Meno', '梅诺', 1875, 1876, PB, 'Acting 1875-1876 (WorldStatesmen)', '1875—1876年代理（WorldStatesmen）', RG, role='regent')
add(TAW, 'Moremi II', '莫雷米二世', 1876, 1890, CT, '1876 - 4 November 1890 (WorldStatesmen); beat the Ndebele (1884)', '1876年至1890年11月4日（WorldStatesmen）；击败恩德贝莱人（1884年）', KG)
add(TAW, 'Dithapo', '迪塔波', 1890, 1891, PB, 'Acting 1890-1891 (WorldStatesmen; also briefly in 1876)', '1890—1891年代理（WorldStatesmen；1876年亦曾短暂代理）', RG, role='regent')
add(TAW, 'Sekgoma Letsholathebe', '塞戈马·莱措拉泰贝', 1891, 1894, CT, 'Acting from 1891 (WorldStatesmen: "pretends to be kgosikgolo"); the row ends with the polity (1894); deposed by the British, 1906',
    '1891年起代理（WorldStatesmen：“自称最高科西”）；本行止于政体终止（1894年）；1906年为英国所废', RG, role='regent')

# ------------------------------------------------------------------ 3. attributes (§7): dated rows (split at gaps, V10)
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
ATR = 'rel.african_traditional'
AT = {
    BAS: [('language', 'lang.sotho', 'official', 'Sesotho (Southern Sotho), written by the Paris missionaries from 1837', '塞索托语（南索托语），巴黎传教士自1837年起书写', CT),
          ('religion', ATR, 'official', 'The ancestors (balimo), the diviners and the initiation schools; the Paris mission from 1833', '祖灵（巴利莫）、占卜者与成年礼学校；1833年起巴黎传教团', PB),
          ('ethnic_group', 'eth.sotho', 'ruling', 'The Bakoena house of Moshoeshoe over the incorporated Sotho, Nguni and Tlokwa refugees', '莫舒舒之巴科埃纳王室，统驭被吸纳之索托、恩古尼与特洛夸难民', CT)],
    PED: [('language', 'lang.northern_sotho', 'official', 'Sepedi (Northern Sotho)', '佩迪语（北索托语）', CT),
          ('religion', ATR, 'official', 'The royal ancestors and rain-making; the Berlin mission expelled (1864)', '王家祖灵与祈雨；柏林传教团被逐（1864年）', PB),
          ('ethnic_group', 'eth.pedi', 'ruling', 'The Maroteng house over the subordinate Northern Sotho chiefdoms (kgoro)', '马罗滕王室，统驭从属之北索托诸酋邦（科罗）', CT)],
    VEN: [('language', 'lang.venda', 'official', 'Tshivenda', '奇文达语', CT),
          ('religion', ATR, 'official', 'The royal ancestors, the makhadzi\'s rites and the sacred places of the Singo', '王家祖灵、马卡兹之仪式与辛戈之圣地', PB),
          ('ethnic_group', 'eth.venda', 'ruling', 'The Ramabulana Singo over the mahosi of western Soutpansberg', '拉马布拉纳辛戈王室，统驭苏特潘斯山西部之马霍西', CT)],
    NGW: [('language', 'lang.tswana', 'official', 'Setswana (Sengwato)', '茨瓦纳语（恩瓦托方言）', CT),
          ('ethnic_group', 'eth.tswana', 'ruling', 'The BamaNgwato royal house and kgotla', '巴马恩瓦托王室与议事会', CT)],
    TAW: [('language', 'lang.tswana', 'official', 'Setswana', '茨瓦纳语', CT),
          ('religion', ATR, 'official', 'The ancestors and the initiation regiments; the LMS from the 1870s', '祖灵与成年团营；19世纪70年代起伦敦传道会', PB),
          ('ethnic_group', 'eth.tswana', 'ruling', 'The Batawana royal house over the subject Yei, Mbukushu, Subiya and Sarwa', '巴塔瓦纳王室，统驭臣属之耶伊、姆布库舒、苏比亚与萨尔瓦', CT)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
A(NGW, 'religion', ATR, 'official', 1835, 1875, 'The ancestors, rain-making and the bogwera initiation', '祖灵、祈雨与博圭拉成年礼', sp=CA)
A(NGW, 'religion', 'rel.protestantism', 'official', 1875, 1885, 'Khama III\'s Christian kingship with the London Missionary Society; bogwera abolished', '卡马三世与伦敦传道会之基督教王权；废博圭拉成年礼', cert=CT)
A(NGW, 'ethnic_group', 'eth.kalanga', 'majority', 1835, 1885, 'The Kalanga subjects, with the Birwa, Tswapong and Sarwa ("a majority Bakalanga population", enwiki)', '卡兰加臣民，及比尔瓦、茨瓦蓬与萨尔瓦（英文维基：“多数为巴卡兰加人口”）', sp=CA)
for pid_, nen, nzh in [(BAS, 'Morena e moholo (great king) with the pitso and the royal sons over the wards; dependent chiefs of other peoples', '大王（莫雷纳·莫霍洛）与皮措议会及统治诸区之王子；他族之附庸酋长'),
                       (PED, 'Kgoshi of the Maroteng with the council; subordinate chiefs bound by marriage to the ruling house', '马罗滕之科希与议会；以婚姻系于王室之从属酋长'),
                       (VEN, 'Thovhele with the makhadzi and khosimunene and the subordinate mahosi', '托韦莱与马卡兹、霍西穆内内及从属之马霍西'),
                       (NGW, 'Kgosi with the kgotla and the age regiments (mephato)', '科西与议事会（科特拉）及年龄团营（梅帕托）'),
                       (TAW, 'Kgosi with the kgotla and the age regiments; regents during minorities', '科西与议事会及年龄团营；君幼时由摄政')]:
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(BAS, 'capital', 'place.thaba_bosiu', 'seat', 1824, 1868, 'Thaba Bosiu, from July 1824', '塔巴博修，自1824年7月', cert=CT)
A(NGW, 'capital', 'place.shoshong', 'seat', 1840, 1885, 'Shoshong, the Ngwato capital until the move to Phalatswe (1889)', '绍雄，恩瓦托之都，至1889年迁帕拉茨韦', sp=CA)
A(TAW, 'capital', 'place.toteng', 'seat', 1847, 1883, 'Toteng by Lake Ngami under Letsholathebe I and Moremi II, before the move to Tsau', '莱措拉泰贝一世与莫雷米二世时恩加米湖畔之托腾，后迁曹', cert=PB, sp=CA, ep=CA)

# ------------------------------------------------------------------ 4. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (BAS, 'alternative', 'Lesotho', '莱索托', 1822, 1868, 'The Sotho name of the country, "land of the Sotho"', '其地之索托语名，“索托人之地”'),
        (BAS, 'alternative', 'Basutoland', '巴苏陀兰', 1843, 1868, 'The English name in the treaties from 1843', '1843年起条约中之英语名'),
        (PED, 'alternative', 'Bopedi', '博佩迪', 1780, 1879, 'The country of the Pedi', '佩迪人之地'),
        (PED, 'historiographic', 'Marota Empire', '马罗塔帝国', 1780, 1879, 'The name of the Maroteng paramountcy in Pedi tradition and enwiki', '佩迪传说与英文维基对马罗滕最高酋长国之称'),
        (VEN, 'alternative', 'Ha-Ramabulana', '哈拉马布拉纳', 1864, 1898, 'The country of the Ramabulana (enwiki)', '拉马布拉纳之地（英文维基）'),
        (NGW, 'alternative', 'Bamangwato', '巴曼瓦托', 1835, 1885, 'The kingdom by the people\'s name, the usual English form', '以民族名称王国，通行之英语形式'),
        (TAW, 'alternative', 'Ngamiland', '恩加米兰', 1840, 1894, 'The country of Lake Ngami (WorldStatesmen)', '恩加米湖之地（WorldStatesmen）')]:
    for a_, b_, _, _ in spans_of(pid_):
        if a_ <= e and s <= b_:
            d.add_name(pid_, typ, en, zh, start=max(s, a_), end=min(e, b_), source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 5. measures (§7b): one row per phase (areas in thousand km²; no Cliopatria layer before 1966)
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    BAS: [(8, 1828, 'Butha-Buthe and Thaba Bosiu with the upper Caledon valley', '布塔—布泰与塔巴博修连同卡利登河上游', 0.03, 1828, *NF),
          (25, 1840, 'the Caledon valley and the Maloti foothills', '卡利登河谷与马洛蒂山麓', 0.08, 1840, *NF),
          (35, 1851, 'the lands claimed under the Napier Treaty, west of the Caledon', '纳皮尔条约所主张之卡利登河以西诸地', 0.1, 1851, *NF),
          (30, 1862, 'before the losses of the Treaty of Thaba Bosiu (Lesotho today 30,355 km²)', '塔巴博修条约失地之前（今莱索托30,355平方公里）', 0.125, 1862, 'about 125,000 in 1875 (enwiki)', '1875年约12.5万（英文维基）')],
    PED: [(30, 1800, 'from the Steelpoort to the Rustenburg country under Thulare', '图拉雷时自斯蒂尔普特河至勒斯滕堡一带', 0.05, 1800, *NF),
          (20, 1825, 'the Steelpoort and Olifants valleys', '斯蒂尔普特河与奥利凡茨河谷', 0.04, 1825, *NF),
          (10, 1835, 'Phiring and the Leolo mountains', '菲林与莱奥洛山', 0.03, 1835, *NF),
          (14, 1853, 'Bopedi east of the Steelpoort border', '斯蒂尔普特界以东之博佩迪', 0.06, 1853, *NF),
          (15, 1870, 'Bopedi under Sekhukhune', '塞库库内时之博佩迪', 0.07, 1870, *NF)],
    VEN: [(15.4, 1880, 'the core counted by the ZAR Land Commission, 15,420 km² (enwiki)', '南非共和国土地委员会所计之核心区，15,420平方公里（英文维基）', 0.05, 1880, *NF),
          (12, 1896, 'Ha-Ramabulana after the eastern chiefs fell away', '东部诸酋脱离后之哈拉马布拉纳', 0.04, 1896, *NF)],
    NGW: [(40, 1845, 'Shoshong with the Kalanga and Birwa country', '绍雄连同卡兰加与比尔瓦之地', 0.03, 1845, *NF),
          (60, 1865, 'from the Shashe to the Kalahari border', '自沙谢河至喀拉哈里边缘', 0.04, 1865, *NF),
          (90, 1880, 'Khama\'s country from the Limpopo to the Makgadikgadi', '卡马之地自林波波河至马卡迪卡迪', 0.05, 1880, *NF)],
    TAW: [(40, 1855, 'Lake Ngami and the lower Okavango', '恩加米湖与奥卡万戈下游', 0.02, 1855, *NF),
          (60, 1885, 'Ngamiland with the Okavango delta and panhandle', '恩加米兰连同奥卡万戈三角洲与狭长地带', 0.03, 1885, *NF)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in NEWP:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v[:8], asrc=SRC[pid_])
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 6. events (§4a): starts and ends, phase boundaries
ST_, EN_, PH_ = 'start', 'end', 'phase'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
CAx = dict(start_precision=CA, end_precision=CA)
ev('Moshoeshoe\'s move to Thaba Bosiu', '莫舒舒迁塔巴博修', 'evt.unification', 1824, 1824, [(BAS, 'party', '')],
   'After the Tlokwa besieged Butha-Buthe, Moshoeshoe led his people south to the Qiloane plateau (July 1824), renamed Thaba Bosiu, where he gathered the refugees of the Difaqane.',
   '特洛夸人围布塔—布泰后，莫舒舒率众南迁至基洛阿内高原（1824年7月），更名塔巴博修，于此聚合迪法卡内难民。', BASRC)
ev('Ndebele attack on Thaba Bosiu', '恩德贝莱攻塔巴博修', 'evt.battle', 1831, 1831, [(BAS, 'party', PH_)],
   'Mzilikazi\'s Ndebele attacked Thaba Bosiu (1830 or 1831) and were driven off; as they withdrew Moshoeshoe sent them a gift of cattle, and they did not return.',
   '姆齐利卡齐之恩德贝莱人攻塔巴博修（1830或1831年），被击退；其撤走时莫舒舒赠之以牛，此后不复来。', BASRC, **CAx)
ev('Napier Treaty', '纳皮尔条约', 'evt.treaty', 1843, 1843, [(BAS, 'party', '')],
   'Governor Napier of the Cape recognised Moshoeshoe as an ally and his rule over much of the land he claimed, with an annual grant, in return for keeping order on the frontier against the trekkers (1843).',
   '开普总督纳皮尔承认莫舒舒为盟友及其对所主张大部土地之统治，并年予津贴，以换其维持边境秩序、防范移民（1843年）。', BASRC)
ev('Proclamation of the Orange River Sovereignty', '奥兰治河主权地之宣告', 'evt.annexation', 1848, 1848, [(BAS, 'affected', PH_)],
   'Sir Harry Smith proclaimed British sovereignty between the Orange and the Vaal (3 February 1848) after agreements with Moshoeshoe and other chiefs, who were to keep their traditional rights; the Resident\'s border lines were resisted.',
   '哈里·史密斯与莫舒舒等酋长订约后宣布奥兰治河与瓦尔河间为英国主权（1848年2月3日），诸酋保留传统权利；驻扎官之界线遭抵制。', BASRC)
ev('Battle of Viervoet', '菲尔福特之战', 'evt.battle', 1851, 1851, [(BAS, 'party', '')],
   'Warden\'s force of British, Boer and African troops, sent to seize cattle from the Taung, was defeated by a Basotho-Taung army at Viervoet (30 June 1851).',
   '沃登率英、布尔与非洲兵往取塔翁人之牛，于菲尔福特为巴索托—塔翁联军所败（1851年6月30日）。', BASRC)
ev('Battle of Berea', '贝雷亚之战', 'evt.battle', 1852, 1852, [(BAS, 'party', '')],
   'Cathcart\'s punitive expedition was checked on the Berea plateau (20 December 1852); Moshoeshoe sued for peace on favourable terms.',
   '卡思卡特之讨伐军于贝雷亚高原受阻（1852年12月20日）；莫舒舒以有利条件求和。', BASRC, wikidata='Q29026955')
ev('Basotho conquest of the Tlokwa', '巴索托征服特洛夸', 'evt.invasion', 1853, 1853, [(BAS, 'party', '')],
   'The Basotho army defeated Sekonyela\'s Tlokwa and their Kora allies at Khoro-e-Betloa and took Jwalaboholo (November 1853); the Tlokwa scattered or joined the Basotho.',
   '巴索托军于霍罗埃贝特洛阿击败塞孔耶拉之特洛夸人及其科拉盟友，攻取朱瓦拉博霍洛（1853年11月）；特洛夸人或散或归附巴索托。', X2(BASRC, TLW))
ev('Bloemfontein Convention', '布隆方丹公约', 'evt.treaty', 1854, 1854, [(BAS, 'affected', PH_)],
   'Britain gave up the Orange River Sovereignty to the Boers (23 February 1854), who formed the Orange Free State; the Basotho border was left undefined.',
   '英国将奥兰治河主权地交予布尔人（1854年2月23日），后者建奥兰治自由邦；巴索托之边界未定。', BASRC)
ev('Free State–Basotho Wars', '自由邦—巴索托战争', 'evt.war', 1858, 1868, [(BAS, 'party', '')],
   'Wars of the Orange Free State with the Basotho over the Caledon lands: Senekal\'s War (1858), the Seqiti War and the siege of Thaba Bosiu (1865), the Treaty of Thaba Bosiu (1866) and the scorched-earth campaign of 1867-1868, ended by the British proclamation.',
   '奥兰治自由邦与巴索托争夺卡利登诸地之战：塞内卡尔之战（1858年），塞基蒂之战与塔巴博修之围（1865年），塔巴博修条约（1866年）及1867—1868年之焦土战役，终于英国之宣告。', BASRC, wikidata='Q950121')
ev('Proclamation of Basutoland', '巴苏陀兰之宣告', 'evt.annexation', 1868, 1868, [(BAS, 'affected', EN_)],
   'At Moshoeshoe\'s request, High Commissioner Wodehouse proclaimed the Basotho British subjects and their country British territory (12 March 1868) and stopped the Free State\'s ammunition; the Convention of Aliwal North (1869) fixed the borders.',
   '应莫舒舒之请，高级专员沃德豪斯宣布巴索托人为英国臣民、其地为英国领土（1868年3月12日），并断自由邦之弹药；阿利瓦尔诺斯公约（1869年）划定边界。', BASRC)
ev('Ndebele conquest of the Pedi', '恩德贝莱征服佩迪', 'evt.invasion', 1826, 1826, [(PED, 'affected', EN_)],
   'Mzilikazi\'s Ndebele overthrew the Pedi regime in the succession troubles after Thulare\'s death and killed several of his sons; the survivors fled with Sekwati.',
   '图拉雷卒后继承纷乱之际，姆齐利卡齐之恩德贝莱人推翻佩迪政权，杀其数子；幸存者随塞夸蒂出逃。', PDSRC, **CAx)
ev('Sekwati\'s return to Phiring', '塞夸蒂返回菲林', 'evt.restoration', 1828, 1828, [(PED, 'party', ST_)],
   'Sekwati came back from the Venda country with his followers, chose the stronghold of Phiring and rebuilt the paramountcy over the scattered chiefdoms.',
   '塞夸蒂率从者自文达之地返回，择菲林山寨，重建对四散诸酋邦之最高酋长权。', PDSRC, **CAx)
ev('Potgieter\'s siege of Phiring', '波特希特围菲林', 'evt.siege', 1852, 1852, [(PED, 'party', PH_)],
   'Hendrik Potgieter\'s Boer commando besieged Sekwati\'s stronghold for twenty-four days and left with the Pedi cattle; Sekwati moved to Thaba Mosega.',
   '亨德里克·波特希特之布尔突击队围塞夸蒂山寨二十四日，掠佩迪之牛而去；塞夸蒂迁塔巴莫塞加。', PDSRC)
ev('First Sekhukhune War', '第一次塞库库内战争', 'evt.war', 1876, 1877, [(PED, 'party', '')],
   'President Burgers of the South African Republic declared war on the Pedi (16 May 1876); the Swazi stormed Dinkwanyane\'s settlement, but the Boer attack on Tsate failed (2 August 1876) and the Lydenburg volunteers raided until the peace of Botshabelo (16 February 1877).',
   '南非共和国总统布格斯对佩迪宣战（1876年5月16日）；斯威士人攻破丁夸尼亚内之聚落，然布尔人攻察特失利（1876年8月2日），莱登堡志愿军袭掠至博察贝洛和约（1877年2月16日）。', PDSRC)
ev('Second Sekhukhune War', '第二次塞库库内战争', 'evt.war', 1878, 1879, [(PED, 'party', EN_)],
   'After the British annexation of the Transvaal, Sekhukhune refused the fine and taxes and beat three British attacks (1878-1879); Wolseley\'s army of British troops, Boers and some 10,000 Swazi stormed Tsate (28 November - 2 December 1879) and captured him.',
   '英国吞并德兰士瓦后，塞库库内拒纳罚款与赋税，三败英军（1878—1879年）；沃尔斯利率英军、布尔人与约万名斯威士人攻陷察特（1879年11月28日至12月2日）并俘之。', PDSRC)
ev('Venda–Boer war of 1865–1867', '1865—1867年文达—布尔战争', 'evt.war', 1865, 1867, [(VEN, 'party', '')],
   'After a Boer and Davhana raid killed the makhadzi and some ninety people (1865), Makhado\'s Venda drove the Boers back to Schoemansdal, which they abandoned (1867) before the khosimunene\'s forces destroyed it.',
   '布尔人与达瓦纳之袭杀马卡兹等约九十人（1865年）后，马卡多之文达人逼布尔人退守舍曼斯达尔，后者于1867年弃城，霍西穆内内之军遂毁之。', VNSRC)
ev('Venda succession after Makhado', '马卡多后之文达继承', 'evt.succession', 1895, 1895, [(VEN, 'affected', PH_)],
   'Makhado died, allegedly poisoned (3 September 1895); his principal wife\'s party installed Maemu, but the senior mahosi and the makhadzi recalled Mphephu and drove Maemu to the ZAR.',
   '马卡多卒，传为中毒（1895年9月3日）；其正妻一派立马埃穆，然资深马霍西与马卡兹召回姆佩普，逐马埃穆投南非共和国。', VNSRC)
ev('Boer invasion of Venda (1898)', '布尔入侵文达（1898年）', 'evt.invasion', 1898, 1898, [(VEN, 'affected', EN_)],
   'The South African Republic invaded Ha-Ramabulana with artillery; Luatame was dynamited and burnt (16 November 1898), Mphephu crossed the Limpopo to the BSAC territory, and the ZAR made Sinthumule "king".',
   '南非共和国携炮兵入侵哈拉马布拉纳；卢阿塔梅遭炸毁焚烧（1898年11月16日），姆佩普渡林波波河投英国南非公司之地，南非共和国立辛图穆莱为“王”。', VNSRC)
ev('Ngwato succession wars', '恩瓦托继承之战', 'evt.succession', 1857, 1875, [(NGW, 'affected', '')],
   'The return of the heir Macheng (1857), Sekgoma\'s restoration with Kwena men, the civil war of 1866 over Khama\'s Christianity, Khama\'s coup against Macheng (1872) and his war with his father, ending in Khama\'s rule (1875).',
   '继承人马琼归来（1857年），塞戈马借奎纳兵复位，1866年因卡马之基督教而起之内战，卡马推翻马琼（1872年）及与其父之战，终于卡马统治（1875年）。', TSSRC)
ev('Bechuanaland Expedition', '贝专纳远征', 'evt.invasion', 1884, 1885, [(NGW, 'affected', EN_)],
   'Sir Charles Warren\'s force of 4,000 men drove out the Boer republics of Stellaland and Goshen, made treaties with Khama, Sechele and Gaseitsiwe and announced the protectorate (March 1885).',
   '查尔斯·沃伦率四千人逐斯泰拉兰与歌珊两布尔共和国，与卡马、塞谢莱与加塞伊齐韦订约，并宣布保护地（1885年3月）。', TSSRC, wikidata='Q15378647')
ev('Death of Letsholathebe I', '莱措拉泰贝一世之死', 'evt.succession', 1874, 1874, [(TAW, 'affected', PH_)],
   'Letsholathebe I died (1874); Meno and Dithapo acted until Moremi II was installed (1876).',
   '莱措拉泰贝一世卒（1874年）；梅诺与迪塔波代理，至莫雷米二世即位（1876年）。', TSSRC)
ev('Extension of the Bechuanaland Protectorate to Ngamiland', '贝专纳保护地扩及恩加米兰', 'evt.annexation', 1890, 1890, [(TAW, 'affected', '')],
   'Britain extended the protectorate north to the Chobe (30 June 1890), recognised by Germany the next day in the Heligoland-Zanzibar Treaty; no British officer came to Ngamiland until 1894.',
   '英国将保护地北扩至乔贝河（1890年6月30日），次日德国于赫尔戈兰—桑给巴尔条约中承认之；英国官员至1894年方至恩加米兰。', TSSRC)
ev('British administration in Ngamiland', '英国于恩加米兰施治', 'evt.annexation', 1894, 1894, [(TAW, 'affected', EN_)],
   'The protectorate\'s officials first came to Ngamiland (1894), dealing with the regent Sekgoma Letsholathebe; a reserve was created in 1899 and the British deposed Sekgoma in 1906.',
   '保护地官员首至恩加米兰（1894年），与摄政塞戈马·莱措拉泰贝交涉；1899年设保留地，1906年英国废黜塞戈马。', TSSRC)

# ------------------------------------------------------------------ 7. records (exclusions.csv): C020 (Tlokwa, the Singo state), C027 (Kwena, Ngwaketse), C025
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S340)', reason_zh=rzh + '（S340）'))
X('Tlokwa of Mmanthatisi and Sekonyela (c. 1813–1853)', '曼塔蒂西与塞孔耶拉之特洛夸（约1813—1853年）', 1813, 1853, CA, YR, 'filter', BAS, X2(W, TLW, WSB, BAW),
  'Tested (S335 C020; S340 D6 a) under R1 a. Mmanthatisi, regent for Sekonyela from 1813, led the Tlokwa west in the Mfecane (1822) with a '
  'following of up to 35,000-40,000 that raided the highveld as the "Mantatees"; Sekonyela (from 1824) held Marabeng and Jwalaboholo, fought '
  'Moshoeshoe and was backed by the British Resident, until the Basotho crushed him (November 1853). A refugee and raiding chiefdom that took '
  'in followers and cattle but held no conquered chiefdoms as dependants for about 25 years (F3; the R1 note on the Mfecane). Under D6 b it '
  'would be added for c. 1824-1853',
  '已检验（S335 C020；S340 D6 a），依R1 a。1813年起为塞孔耶拉摄政之曼塔蒂西于姆菲卡尼中率特洛夸人西迁（1822年），从者多达3.5万至4万，以“曼塔蒂人”袭掠高原；塞孔耶拉（1824年起）据马拉本与朱瓦拉博霍洛，'
  '与莫舒舒交战，得英国驻扎官支持，至巴索托人击溃之（1853年11月）。为收纳从者与牛畜之难民与袭掠酋邦，未以被征服酋邦为附庸约25年（F3；R1关于姆菲卡尼之说明）。依D6 b则增补为约1824—1853年')
X('Singo state of Dzata (c. 1700–c. 1780)', '扎塔之辛戈国（约1700—约1780年）', 1700, 1780, CA, CA, 'i4', VEN, X2(W, VNW, WSB, VNI),
  'Tested with the Venda kingdom (S335 C020; S340 D5 a). The Singo, a Rozvi dynastic branch, settled Dzata in the Nzhelele valley in the late '
  '17th century and under Dambanyika and Thohoyandou subdued the Soutpansberg dynasties; the state fractured in a succession war and Dzata was '
  'abandoned between 1750 and 1800 (Hanisch: the 1750s). Its kings are known only from Singo traditions, which telescope reigns (Loubser), and '
  'archaeology: no ruler is named in a record of his time (I4). The Ramabulana kingdom of Makhado (1864-1898) is added (P02388)',
  '与文达王国同检验（S335 C020；S340 D5 a）。罗兹维王族一支之辛戈人于17世纪末定居恩泽莱莱河谷之扎塔，在丹班伊卡与托霍扬杜治下征服苏特潘斯山诸王系；国家于继承战争中分裂，扎塔于1750至1800年间废弃'
  '（哈尼施：18世纪50年代）。其诸王仅见于压缩年代之辛戈传说（劳布瑟）与考古：无统治者见于其当时记载（I4）。马卡多之拉马布拉纳王国（1864—1898年）已增补（P02388）')
X('Kwena kingdom of Sechele (c. 1770–1885)', '塞谢莱之奎纳王国（约1770—1885年）', 1770, 1885, CA, YR, 'filter', NGW, X2(W, TSW, WSBW, TSI),
  'Tested (S335 C027; S340 D10 a) under R1 a. The Kwena of Motswasele and Sechele split into three segments (1827-1853); Sechele, from c. 1831, '
  'reunited them at Kolobeng and Dithubaruba, led a coalition of the Kwena, Kaa, Lete and Tlokwa at Dimawe (1852) and backed the Ngwato heirs '
  'Macheng and Sekgoma (1857-1858). The sources read show subject desert-dwellers (Kgalagadi and Sarwa) paying tribute and alliances, but no '
  'other chiefdoms held as dependants for about 25 years (F3). Under D10 b the Kwena would be added to the protectorate (1885)',
  '已检验（S335 C027；S340 D10 a），依R1 a。莫茨瓦塞莱与塞谢莱之奎纳人分为三部（1827—1853年）；塞谢莱自约1831年起于科洛本与迪图巴鲁巴重聚之，于迪马韦率奎纳、卡阿、莱泰与特洛夸联军（1852年），'
  '并助恩瓦托继承人马琼与塞戈马（1857—1858年）。所读资料显示纳贡之荒漠居民（卡拉加迪与萨尔瓦）与联盟，然无他酋邦被据为附庸约25年（F3）。依D10 b则增补至保护地（1885年）')
X('Ngwaketse kingdom of Makaba II and Gaseitsiwe (c. 1790–1885)', '马卡巴二世与加塞伊齐韦之恩瓦凯策王国（约1790—1885年）', 1790, 1885, CA, YR, 'filter', NGW, X2(W, TSW, WSBW, TSI),
  'Tested (S335 C027; S340 D10 a) under R1 a. Makaba II (c. 1790-1824) made the Ngwaketse "the strongest tribe among its neighbours" by cattle '
  'raids on the Kwena, Rolong and Tlhaping, held the Mmanaana Kgatla only from 1820 to 1824 and was killed by the Kololo; the Ngwaketse split '
  'into two segments (1817-1857) until Gaseitsiwe reunited them, and the Mmanaana Kgatla came under them again only late in the century. No '
  'chiefdoms held as dependants for about 25 years (F3). Under D10 b the Ngwaketse would be added to 1885',
  '已检验（S335 C027；S340 D10 a），依R1 a。马卡巴二世（约1790—1824年）以掠奎纳、罗隆与特拉平之牛使恩瓦凯策成为“邻族中最强”，仅于1820至1824年控制姆马纳纳卡特拉人，后为科洛洛人所杀；恩瓦凯策分为'
  '两部（1817—1857年），至加塞伊齐韦重聚，姆马纳纳卡特拉人至19世纪后期方再归附。无酋邦被据为附庸约25年（F3）。依D10 b则增补至1885年')
X('Lobedu queenship of the Modjadji (c. 1800–1894)', '莫贾吉之洛贝杜女王国（约1800—1894年）', 1800, 1894, CA, YR, 'i4', PED, X2(W, TLW, WSB),
  'Recorded (S335 C025; S340 D11 a). The Lobedu rain-queens of the north-eastern escarpment (Maselekwane, Modjadji I, c. 1800-1854; Masalanabo, '
  'Modjadji II, 1854-1894) received "wives" from the households of subject chiefs and tribute for rain, and Makhado sought their support '
  '(1864); the ZAR subdued them in the war of 1894. The sources read give no two successive queens in a record of their time: Modjadji I is '
  'known from tradition and the Krige ethnography (1943) (I4). Under D11 b the Lobedu would be deferred to the Stage 3 close',
  '已记录（S335 C025；S340 D11 a）。东北陡崖之洛贝杜求雨女王（马塞莱夸内，莫贾吉一世，约1800—1854年；马萨拉纳博，莫贾吉二世，1854—1894年）接受臣属酋长家族所献之“妻”与求雨之贡，马卡多曾求其支持'
  '（1864年）；南非共和国于1894年之战中征服之。所读资料无两位相继女王见于其当时记载：莫贾吉一世仅见于传说与克里格之民族志（1943年）（I4）。依D11 b则延至第三阶段收尾')
X('Other Sotho-Tswana and Northern chiefdoms (the Rolong and Tlhaping lines; the Hurutshe, Kgatla, Lete, Fokeng, Tlokwa of Botswana, Taung and Phuthi; the Ndzundza Ndebele, the Hananwa and the Tshivhase and Mphaphuli Venda; c. 1750–1900)',
  '其他索托—茨瓦纳与北部酋邦（罗隆与特拉平诸支；胡鲁策、卡特拉、莱泰、福肯、博茨瓦纳之特洛夸、塔翁与普蒂；恩祖恩扎恩德贝莱、哈纳瓦及奇瓦塞与姆帕普利文达；约1750—1900年）', 1750, 1900, CA, YR, 'filter', BAS,
  X2(W, WSB, WSBW, TSW, VNW, BAW),
  'Recorded (S335 C025; S340 D11 a) under R1 a: chiefdoms of one people and country that held no other chiefdoms as dependants for about 25 '
  'years (F3). WorldStatesmen\'s South African and Botswana pages divide the Rolong into four lines (Ratlou, Tshidi, Seleka, Rapulana) and the '
  'Tlhaping into several from before 1800; the Taung of Moletsane and the Phuthi of Morosi were Moshoeshoe\'s dependants; the Ndzundza Ndebele '
  'of Nyabela, the Hananwa of Blouberg and the eastern Venda of Tshivhase and Mphaphuli kept their own chiefs until the ZAR wars of 1883-1898. '
  'Many have dated chiefs in the Boer, Cape and missionary records. Under D11 b they would be deferred to the Stage 3 close',
  '依R1 a记录（S335 C025；S340 D11 a）：一族一地、未以他酋邦为附庸约25年之酋邦（F3）。WorldStatesmen之南非与博茨瓦纳页将罗隆分为四支（拉特卢、奇迪、塞莱卡、拉普拉纳），特拉平自1800年前分为数支；'
  '莫莱察内之塔翁与莫罗西之普蒂为莫舒舒之附庸；尼亚贝拉之恩祖恩扎恩德贝莱、布卢贝格之哈纳瓦及奇瓦塞与姆帕普利之东部文达各保其酋长，至1883—1898年南非共和国诸战。其中多有见于布尔、开普与传教士'
  '记载之有年代酋长。依D11 b则延至第三阶段收尾')
assert XS == ['X1503', 'X1504', 'X1505', 'X1506', 'X1507', 'X1508'], XS   # the span notes name X1504

# ------------------------------------------------------------------ 8. administrations (W10): Basutoland, British Bechuanaland, the Bechuanaland Protectorate
AD = []
AD.append(d.add_administration(name_en='Basutoland (1868–1966)', name_zh='巴苏陀兰（1868—1966年）', type='colony', start=1868, end=1966,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='LSO', wikidata='Q2340665', certainty=CT, source=X2(W, BAW),
    note_en='W10 (S340; S335 C046): the territory of the Basotho Kingdom (P02386, ends 1868) proclaimed British on 12 March 1868 and governed by '
            'the High Commissioner; annexed to the Cape Colony (1871-1884, the Gun War of 1880-1881), then a crown colony under a Resident '
            'Commissioner who ruled through the paramount chief and the national council (1903); independent as the Kingdom of Lesotho (P01211) on '
            '4 October 1966.',
    note_zh='W10（S340；S335 C046）：巴索托王国（P02386，止于1868年）之地，1868年3月12日宣布为英国领土，由高级专员治理；1871—1884年并入开普殖民地（1880—1881年枪械战争），其后为王室殖民地，由驻扎专员'
            '经最高酋长与国民议会（1903年）施治；1966年10月4日以莱索托王国（P01211）独立。'))
AD.append(d.add_administration(name_en='British Bechuanaland (1885–1895)', name_zh='英属贝专纳兰（1885—1895年）', type='colony', start=1885, end=1895,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZAF', wikidata='Q4530733', certainty=CT, source=X2(W, TSW),
    note_en='W10 (S340): the crown colony constituted on 30 September 1885 over the Tswana country south of the Molopo (the Rolong and Tlhaping '
            'chiefdoms, X1508) and the Boer republics of Stellaland and Goshen after Warren\'s expedition, administered from Vryburg and Mafeking; '
            'annexed to the Cape Colony on 16 November 1895.',
    note_zh='W10（S340）：沃伦远征后，于1885年9月30日对莫洛波河以南之茨瓦纳地区（罗隆与特拉平诸酋邦，X1508）及斯泰拉兰与歌珊两布尔共和国所设之王室殖民地，由弗雷堡与马弗京治理；1895年11月16日'
            '并入开普殖民地。'))
AD.append(d.add_administration(name_en='Bechuanaland Protectorate (1885–1966)', name_zh='贝专纳保护地（1885—1966年）', type='protectorate', start=1885, end=1966,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='BWA', wikidata='Q747314', certainty=CT, source=X2(W, TSW, WSBW),
    note_en='W10 (S340): the British protectorate announced by Warren in March 1885 (31 March in enwiki; 23 March in WorldStatesmen) over the Tswana '
            'country north of the Molopo, the Ngwato Kingdom (P02389, ends 1885), the Kwena and Ngwaketse (X1505, X1506) and the lesser merafe, '
            'to 22° S; at first the rulers were left in power beside a police force, and from 9 May 1891 the High Commissioner appointed '
            'officials; extended to Ngamiland on 30 June 1890 (the Tawana Kingdom, P02390, ends 1894, when its officials first came there); '
            'administered from Mafeking; the eight tribal reserves from 1899; independent as the Republic of Botswana (P01212) on 30 September 1966.',
    note_zh='W10（S340）：沃伦于1885年3月（英文维基作3月31日；WorldStatesmen作3月23日）对莫洛波河以北茨瓦纳地区宣布之英国保护地，含恩瓦托王国（P02389，止于1885年）、奎纳与恩瓦凯策（X1505、X1506）'
            '及诸小莫拉费，至南纬22度；初时诸统治者留任，旁设警察，1891年5月9日起高级专员任命官员；1890年6月30日扩及恩加米兰（塔瓦纳王国P02390止于1894年，时其官员首至该地）；由马弗京治理；1899年起'
            '八部落保留地；1966年9月30日以博茨瓦纳共和国（P01212）独立。'))
assert AD == ['A0785', 'A0786', 'A0787'], AD   # the span note of the Basotho Kingdom names A0785

# ------------------------------------------------------------------ 9. flags (§7c): none attested in the sources read (see the flag check)
# ------------------------------------------------------------------ 10. Cliopatria: no layer before "Lesotho" (1967–) and "Republic of Botswana" (1967–); no crosswalk rows

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
CATTLE = g('C', 'Cattle, sorghum and maize; tribute in cattle.', '牛、高粱与玉米；以牛纳贡。')
SPEAR = g('C', 'Iron spears and hide shields; few firearms.', '铁矛与皮盾；火器稀少。')
GUNS = g('C', 'Horses and muskets bought or captured.', '购得或缴获之马匹与火枪。')
ANCES = g('C', 'Ancestor cults, diviners and initiation schools.', '祖先崇拜、占卜者与成年礼学校。')
HOMES = g('C', 'Wards of commoners and clients under chiefs.', '诸酋之下平民与依附者之聚落。')
SUBJ = g('D', 'Subject peoples held as serfs and tributaries.', '臣属民族被役为农奴与纳贡者。')
RT = {
  BAS: [CC(CATTLE, g('C', 'Held the fortress against the Tlokwa and Ndebele.', '据山寨抵御特洛夸与恩德贝莱。'), ANCES, SPEAR, g('B', 'Refugee chiefdoms incorporated under one king.', '难民诸酋邦归于一王。'), HOMES),
        CC(g('B', 'Grain surpluses sold; cattle and horses multiplied.', '余粮出售；牛马蕃息。'), g('C', 'Repelled Kora and Griqua raiders.', '击退科拉与格里夸袭掠者。'), g('B', 'Paris mission; Sesotho put in writing.', '巴黎传教团；塞索托语书面化。'), GUNS,
           g('B', 'Moshoeshoe\'s diplomacy won the Napier Treaty.', '莫舒舒之外交赢得纳皮尔条约。'), HOMES),
        CC(g('B', 'Grain trade with the Free State farms.', '与自由邦农场之粮食贸易。'), g('B', 'Defeated Warden and checked Cathcart.', '败沃登，阻卡思卡特。'), g('C', 'Missions and schools spread.', '传教站与学校推广。'), GUNS,
           g('B', 'King and council held off a British claim.', '国王与议会挡住英国之主张。'), HOMES),
        CC(g('C', 'Arable land lost; famine in 1867.', '失可耕地；1867年饥荒。'), g('C', 'Won 1858; lost the later Free State wars.', '1858年获胜；后战自由邦失利。'), g('C', 'Missions burnt by the Boers.', '传教站为布尔人所焚。'), GUNS,
           g('C', 'Sons\' houses gained power; protection sought.', '诸子之宅坐大；寻求保护。'), HOMES)],
  PED: [CC(g('C', 'Cattle, grain and iron; tribute from chiefdoms.', '牛、谷与铁；诸酋邦之贡。'), g('B', 'Raids west to the Rustenburg country.', '西掠至勒斯滕堡一带。'), ANCES, SPEAR, g('B', 'Paramountcy bound by royal marriages.', '以王室婚姻维系之最高酋长权。'), HOMES),
        CC(L('herds lost in the raids.', '畜群于袭掠中丧失。'), g('D', 'Overrun by the Ndwandwe and Ndebele.', '为恩德万德韦与恩德贝莱所蹂躏。'), ANCES, SPEAR, g('D', 'Succession war among Thulare\'s sons.', '图拉雷诸子之继承战争。'), HOMES),
        CC(g('C', 'Rebuilt herds by raiding.', '以袭掠重建畜群。'), g('C', 'Survived Ndebele, Zulu and Swazi raids.', '历经恩德贝莱、祖鲁与斯威士之袭掠。'), ANCES, SPEAR, g('C', 'Sekwati regathered the chiefdoms.', '塞夸蒂重聚诸酋邦。'), HOMES),
        CC(g('C', 'Cattle and labour migration begins.', '牛与劳工迁移之始。'), g('C', 'Held Phiring against Potgieter.', '于菲林抵御波特希特。'), g('C', 'Berlin missionaries admitted (1861).', '接纳柏林传教士（1861年）。'), SPEAR,
           g('C', 'Border treaty with Lydenburg (1857).', '与莱登堡之边界条约（1857年）。'), HOMES),
        CC(g('B', 'Migrant wages bought guns and cattle.', '劳工工资购枪与牛。'), g('B', 'Defeated the South African Republic (1876).', '击败南非共和国（1876年）。'), ANCES, g('B', 'Regiments armed with breech-loaders.', '团营配备后膛枪。'),
           g('C', 'Strong paramountcy; converts expelled.', '强固之最高酋长权；驱逐皈依者。'), HOMES)],
  VEN: [CC(g('C', 'Cattle, ivory and mountain cultivation.', '牛、象牙与山地耕作。'), g('B', 'Drove the Boers out of Schoemansdal.', '逐布尔人出舍曼斯达尔。'), ANCES, g('C', 'Walled hill towns with gun loops.', '设枪眼之石墙山城。'),
           g('B', 'Makhado extended rule over many mahosi.', '马卡多统辖众多马霍西。'), HOMES),
        CC(g('D', 'Drought, locusts and rinderpest.', '旱灾、蝗灾与牛瘟。'), g('D', 'Overrun by the ZAR\'s artillery.', '为南非共和国炮兵所破。'), ANCES, g('C', 'Walled hill towns with gun loops.', '设枪眼之石墙山城。'),
           g('C', 'Contested succession; mahosi installed Mphephu.', '继承之争；马霍西立姆佩普。'), HOMES)],
  NGW: [CC(g('B', 'Ivory and ostrich-feather trade at Shoshong.', '绍雄之象牙与鸵鸟羽贸易。'), g('C', 'Raided by the Ndebele; held the Kalanga.', '遭恩德贝莱袭掠；据卡兰加。'), ANCES, SPEAR, g('C', 'Kgosi and kgotla over subject peoples.', '科西与议事会统驭臣属民族。'), SUBJ),
        CC(g('B', 'Hunting and trading boom at Shoshong.', '绍雄之狩猎与贸易繁荣。'), g('C', 'Civil wars; Kwena intervention.', '内战；奎纳干预。'), g('C', 'Hermannsburg and LMS missions.', '赫尔曼斯堡与伦敦传道会之传教团。'), GUNS,
           g('D', 'Four changes of ruler in civil wars.', '内战中四易其主。'), SUBJ),
        CC(g('B', 'Wagons, ploughs and the trade road.', '牛车、犁与商道。'), g('C', 'Held the Ndebele frontier.', '守恩德贝莱边境。'), g('B', 'Christian kingship and LMS schools.', '基督教王权与伦敦传道会学校。'), g('C', 'Ploughs and wagons introduced.', '引入犁与牛车。'),
           g('B', 'Khama\'s strong centralised rule.', '卡马强固之集权统治。'), SUBJ)],
  TAW: [CC(g('B', 'Ivory and cattle trade at Lake Ngami.', '恩加米湖之象牙与牛贸易。'), g('C', 'Rebuilt after the Kololo; raided neighbours.', '科洛洛之后重建；袭掠邻族。'), ANCES, GUNS, g('C', 'Kgosi and kgotla over subject groups.', '科西与议事会统驭臣属群体。'), SUBJ),
        CC(g('C', 'Ivory, cattle and the Okavango trade.', '象牙、牛与奥卡万戈之贸易。'), g('B', 'Defeated the Ndebele invasion (1884).', '击败恩德贝莱入侵（1884年）。'), g('C', 'LMS teachers at the court.', '宫廷中之伦敦传道会教师。'), GUNS,
           g('C', 'Regency and a disputed succession.', '摄政与继承之争。'), SUBJ)]}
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
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in NEWP:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in NEWP:
    print(pid_, d.label(pid_), 'spans:', [(s['start'], s['end']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))],
          'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in NEWP})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
