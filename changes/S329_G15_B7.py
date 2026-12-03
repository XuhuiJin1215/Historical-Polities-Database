"""S329 — S3-G15-B7: the Tanzanian interior, Malawi and the Mozambique interior. Maravi (P00704) and the Gaza Empire (P00968) re-phased and their
ruler lists checked; the tests of S322 C052 (the hegemonies of the interior), C047 (the Chagga and Pare kingdoms), C061 (the Ngoni conquest
states), C059 (the Lake Malawi states), C020 (the Maravi successors and the Tumbuka), C060 (the Zambezi warlord states) and C049 (the Tsonga
kingdoms of Delagoa Bay); the other chiefdoms of the interior recorded (C048); the British Central Africa Protectorate and Nyasaland, Tanganyika
Territory and the Mozambique and Niassa company territories as administrations (W10). Standards v1.62 (R2: the chiefdoms of the Tanzanian
interior F3 alone, F3 read as a gate as in S123 D2 a; R4: a protection treaty ends a state in the year the protecting power first acted on it).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen
"Tanganyika Traditional Polities", "Malawi Traditional polities", "Mozambique traditional states" and "Mozambique", read 2026-11-30.
PROPOSED 2026-11-30 (S329). Report notes/sessions/2026-11-30-S329-G15-B7.md. Templates: changes/S328_G15_B6.py, changes/S327_G15_B5.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Maravi: 'a' c. 1600 – c. 1868, from Kalonga Muzura (the first Kalonga named in records of his time, 1608) to the death of Sosola, the last
     Kalonga; traditional (nominal) start c. 1480 | 'b' keep c. 1480 – 1891 (+1 phase; the protectorate as the end).
  D2 The end of the Gaza Empire (R4): 'a' 1895, the Portuguese conquest (Coolela, Chaimite): the vassalage treaties of 1 December 1861 and
     12 October 1885 were never acted on in a way the king obeyed | 'b' 1885, the Act of Vassalage with a Portuguese agent at the court.
  D3 The hegemonies of the interior (C052, R2 F3): 'a' the Hehe Kingdom (c. 1860–1896), the Shambaa Kingdom (c. 1730–1895) and Kiwele (1871–
     1895) added; Urambo, Unyanyembe and Usangu recorded `filter` | 'b' Kiwele recorded `filter` (24 years of hegemony, under "about 25").
  D4 The end of the Hehe Kingdom: 'a' 1896, Prince's station at Iringa and the division of Uhehe under Merere and Mpangile, rulers the
     Germans installed (V1) | 'b' 1894, the storming of Kalenga | 'c' 1898, Mkwawa's death.
  D5 The start of the Shambaa Kingdom: 'a' c. 1730 at Mbegha, the founder | 'b' 1815, the first dated reign (Kimweri ye Nyumbai).
  D6 The Ngoni conquest states (C061): 'a' the Jere Ngoni Kingdom (1835–1904, from the crossing of the Zambezi) and the Maseko Ngoni Kingdom
     (c. 1835–1896) added; the Gwangwara of Songea `defer` | 'b' the Jere kingdom from c. 1855 (M'mbelwa's settlement in Mzimba).
  D7 The other tests: 'a' X1449–X1461 as listed in the report (filter, i4, defer) | 'b' see the report.
Run from the repo root:  python changes/S329_G15_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S329')
DATE = '2026-11-30'
W = 'enwiki'
MAR, GAZ = 'P00704', 'P00968'
UK, GER, POR = 'P00859', 'P01035', 'P00528'
TAG = ('S3-G15-B7 (S329): ', 'S3-G15-B7（S329）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    MRW=('enwiki_maravi_g15b7', 'English Wikipedia, "Maravi" (built-in browser, through the API, S329)', 'https://en.wikipedia.org/wiki/Maravi',
         'The Maravi confederacy of the Phiri Kalongas from at least the early 15th century to the mid-19th century; Muzura "revered in Portuguese '
         'records", aided the Portuguese against Gatsi Rusere\'s rivals in 1608, received Bocarro in 1616, defeated Lundu with Portuguese help in '
         '1622, allied with Kapararidze in 1629 and failed at Quelimane, "died in the 1640s"; the system of succession broke down in the 18th '
         'century (Mkhwima, Khute, Mchepera of the Mwale clan, Kampini of the Mbewe clan); Mankhamba abandoned late in the 18th or early in the 19th '
         'century; the Maseko Ngoni arrived about 1837; Sosola, the last Kalonga, killed by Mnanula "towards the end of the 1860s": "This saw the end '
         'of the position of Kalonga"; Lundu killed by Kololo chiefs in 1864; the Chewa Royal Establishment of Undi claims the continuation.'),
    WMW=('worldstatesmen_malawi_native', 'WorldStatesmen, "Malawi Traditional polities" (Malawi_native.html), read 2026-11-30 (S329)',
         'https://www.worldstatesmen.org/Malawi_native.html',
         'Maravi: "bf.1700 Maravi state established"; rulers (title Karonga): Mcepera Mwale, Mcocoma Phiri (= Mkunkhuntha), Kampini Mbewe (to 18..), '
         '1860? Sosola Kalimakudzulu Phiri. Nkamanga: c.1795 Mlowoka; Cikulamayembe Gonapamuhanya ... Mkuwayira to 1855, interregnum, Mujuma to 1880. '
         'Jere (Qeko) dynasty (title Inkosi ya makosi): c.1815–1848 Zwangendaba, 1848 Ntabeni regent, Mgayi regent, Gwaza Jere regent to 1857, '
         '1857–1891 Mmbelwa I, 1891–1896 Mwamba regent, 1896–1915 Cimtunga, 1915–1928 vacant. Maseko (Gomani) dynasty: c.1815–1832 Ngwana, 1832–1835 '
         'regents, 1835–1860 Maseko Mputa, 1860–1878 Cidiaonga regent; 1879 divided between the lines of Mputa and Cidiaonga; Mputa line 1878–1891 '
         'Cikusi, 1891 – 27 Oct 1896 Gomani I, 1896–1921 Mambeya Moyo regent, 1921 – 12 May 1954 Philip Gomani II (in exile from 1953), 1966 Willard '
         'Gomani III; Cidiaonga line 1879–1891 Cifisi, 1891–1899 Kachindamoto I Dzinthenga.'),
    GZW=('enwiki_gaza_g15b7', 'English Wikipedia, "Gaza Empire", "Soshangane", "Mawewe", "Mzila", "Gungunhana", "Portuguese conquest of the Gaza '
         'Empire", "Battle of Coolela" (built-in browser, S329)', 'https://en.wikipedia.org/wiki/Gaza_Empire',
         'Gaza Empire 1824–1895; monarchs Soshangane 1824–1858, Mawewe 1858–1861, Mzila 1861–1884, Ngungunhane 1884–1895. Soshangane ruled the Gaza '
         'state "from 1825 until his death in 1858" (Liesegang counts 37 years, 1821–1858); Gaza defeated Shaka\'s army (1828), destroyed the fort at '
         'Lourenço Marques (October 1833), Inhambane (3 November 1834) and Sofala (October 1836); the Portuguese embassy of August 1840 refused; Mawewe '
         'drove out Mzila, who returned with Portuguese and Boer help; treaty of 1 December 1861 "in which it stated that Mzila was a Portuguese '
         'subject"; Mzila "the undisputed ruler" from 1864, his capital at Mossurize, his warriors raided Sofala and Inhambane despite the treaty; '
         'Mzila died in August 1884; Gungunhana moved his capital to Manjacaze, granted the BSAC a concession (October 1890), was defeated in 1895 '
         'and captured at Chaimite on 28 December 1895.'),
    GZX=('gaza_independent_g15b7', 'Gaza independent sources: WorldStatesmen, "Mozambique traditional states" (amaGaza) and "Mozambique" (company '
         'territories); "Terms of Gungunhana\'s Vassalage to the Portuguese Crown" (ARDHI treaty collection, University of Nebraska–Lincoln); D. L. '
         'Wheeler, "Gungunyane the Negotiator: A Study in African Diplomacy" (Journal of African History 9, 1968), Cambridge Core abstract and the '
         'extract reproduced at ngonipeople.com (search extracts, 2026-11-30)', 'https://ardhi.unl.edu/item/ardhi.treaty.00025.html',
         'amaGaza: 1825 Sotshangane establishes a polity; 28 Dec 1895 state extinguished by the Portuguese colonial government, rebellion to 20 Jul '
         '1897; rulers 1825 – 11 Oct 1858 Manukozi Sotshangane, 11 Oct 1858 Mawewe (1st time), Mzila (1st time), Mawewe (2nd time) to 1862, 1862 – Aug '
         '1884 Mzila (2nd time), Aug 1884 – 28 Dec 1895 Ngungunyane. The deed of vassalage: the chief "swears vassalage to the King of Portugal and '
         'of obedience to the Laws and Orders transmitted to him"; Wheeler: by the treaty of 12 October 1885 he was to permit a Portuguese agent to '
         'live near him; he later told the resident Almeida "that the agreement was useless and only a Portuguese trick to obtain his lands".'),
    HHW=('enwiki_hehe_g15b7', 'English Wikipedia, "Hehe Chiefdom", "Chief Mkwawa", "Hehe people", "Sangu people", "Lugalo" (built-in browser, S329)',
         'https://en.wikipedia.org/wiki/Hehe_Chiefdom',
         'Hehe Chiefdom "existed as an independent state until 1894"; Munyigumba began the unification around 1860, subjugated the clans of Udongwe, '
         'Milanzi and Bkalinga, defeated the Wakinamanga (c. 1867), attacked the Sangu and dethroned Merere (1875), died 1879; Mwamubambe\'s '
         'usurpation, Mkwawa\'s victory at Usawila (1880), his headquarters at Kalenga; Lugalo (17 August 1891); Kalenga stormed on 30 October '
         '1894, Schele "made no attempt to establish a permanent presence"; in September 1896 Prince established a station at Iringa and divided '
         'the kingdom: Merere installed in the west (10 December 1896), Mkwawa\'s brother Mpangile in the east (24 December); Mkwawa died 19 July '
         '1898.'),
    HHX=('hehe_independent', 'Hehe independent sources: A. Redmayne, "Mkwawa and the Hehe Wars" (Journal of African History 9, 1968) and The '
         'Wahehe People of Tanganyika (D.Phil. thesis, Oxford 1964), abstracts (African Union library; Oxford Research Archive); WorldStatesmen, '
         '"Tanganyika Traditional Polities" (Uhehe) (search extracts and page, 2026-11-30)', 'https://library.au.int/fr/node/258903',
         'Little is known before the mid-19th century, "when chief Munyigumba of Ng\'uluhe extended his rule over the other chiefdoms of the '
         'Usungwa highlands and central plateau of Uhehe"; by his death (c. 1878) he had won victories over Utemikwila, Usangu and Ungoni; by 1883 '
         '"Mkwawa was the unchallenged ruler of his father\'s lands"; the Germans captured Kalenga on 30 October 1894; Mkwawa killed himself on 19 '
         'June 1898 (Redmayne). WorldStatesmen: Uhehe (title Mtwa) 1860–1879 Munyigumba, 1879 – 19 Jul 1898 Mkwawa; Mpangile "Sultani" Dec 1896 – 21 '
         'Feb 1897.'),
    SHW=('enwiki_shambaa_g15b7', 'English Wikipedia, "Shambaa Kingdom", "Kimweri ye Nyumbai", "Kilindi dynasty", "Vugha" (built-in browser, S329)',
         'https://en.wikipedia.org/wiki/Shambaa_Kingdom',
         'The Kilindi ruled "for more than 232 years" until 1962; Mbegha founder (first half of the 18th century, Kilindi dynasty), Bughe, Maua or '
         'Limo, Kinyashi Muanga Ike (killed fighting the Zigua); Kimweri ye Nyumbai c. 1815–1862, who by 1835 controlled the coast below the '
         'Usambaras and installed his sons in place of most of the local chiefs; Krapf at Vugha in 1848 and 1852; after 1862 Shekulwavu against '
         'Semboja of Mazinde, Vugha burned; the Rebellion of Kiva (1869), Bonde independent; Semboja with Abushiri (1888); a German station at '
         'Mazinde (1890–1895); Semboja died March 1895, the Germans hanged Mputa at Mazinde and installed Kinyashi, "after Mputa\'s execution, the '
         'Shambaa lost control over their political destiny".'),
    SHX=('shambaa_independent', 'Shambaa independent sources: S. Feierman, Concepts of Sovereignty among the Shambaa (D.Phil. thesis, Oxford 1972), '
         'contents (Oxford Research Archive), and the review of Feierman, The Shambaa Kingdom (1974) in Utafiti (MSU library); WorldStatesmen, '
         '"Tanganyika Traditional Polities" (Shambalai) (search extracts and page, 2026-11-30)',
         'https://ora.ox.ac.uk/objects/uuid:e69589ef-2304-4590-962c-8b8b1384417b',
         'Feierman\'s tables of the relationships between Kimweri ye Nyumbai and the governors of the chiefdoms at his accession; "by the time '
         'Kimweri ye Nyumbai died in 1862, the Shambaa Kingdom had been virtually decentralised". WorldStatesmen (title Simbamwene): Mbegha, Bughe, '
         'Maua, Kinyangi Muanga Ike to 1815, 1815–1862 Kimweri I ya Nyumbai, 1862–1869 Shekulwavu, 1869–1870 Kinyashi, 1870 Kimweri II Maguvu, '
         '1870–1890 Mputa I, 1890 Semboja, 1890 – 30 Apr 1895 Mputa I, 1895–1902 Kinyashi.'),
    KWX=('kiwele_independent', 'Kiwele: A. Shorter, "Nyungu-ya-Mawe and the \'Empire of the Ruga-rugas\'" (Journal of African History 9, 1968), '
         'Cambridge Core extract and African Union library abstract; WorldStatesmen, "Tanganyika Traditional Polities" (Kiwele, Unyanyembe, "Unyamwezi") '
         '(search extracts and page, 2026-11-30)', 'https://doi.org/10.1017/S0021853700008859',
         'War-leaders "created new hegemonies over the smaller, traditional units"; Nyungu, Mirambo\'s "exact contemporary (both died in 1884)", '
         '"created a polity which outlasted his own lifetime by more than a decade", conquering most of the 20,000 square miles of Ukimbu and part of '
         'southern Unyamwezi and holding it through vatwale governors; "When the Germans dismantled Nyungu\'s hegemony in 1895 ...". WorldStatesmen: '
         'Kiwele (title Ntemi) 1871–1884 Nyungu ya Mawe, 1884–1893 Mgalula I (f), 1893–1924 Msavila (f); "Unyamwezi" 1871 – Dec 1884 Mirambo, Dec '
         '1884–1888 Panda Caro, 1888–1898 Katumagoto; Unyanyembe from 1727.'),
    TZW=('enwiki_tanzania_interior_g15b7', 'English Wikipedia, "Unyanyembe", "Mirambo", "Nyamwezi people", "Unyamwezi", "Chagga states", "Kibosho", '
         '"Ugweno", "Pare people", "Sangu people" (built-in browser, S329)', 'https://en.wikipedia.org/wiki/Unyanyembe',
         'Unyanyembe "perhaps the most powerful" Nyamwezi kingdom, controlling Tabora; Fundikira, Mnywasela, Mkasiwa (from 1860), Isike (from 1875); '
         'war with Urambo 1871–1884; Mirambo king 1860–1884, "united most of northern Unyamwezi in an alliance under his leadership", chiefdoms joining '
         'him kept their rulers while paying tribute; the Chagga states each under its own mangi; Ugweno the Suya state of the North Pare mountains; '
         'the Sangu under Merere I and II, driven from Utengule by the Hehe.'),
    NGW=('enwiki_ngoni_g15b7', 'English Wikipedia, "Jere Ngoni Kingdom" (← Zwangendaba), "Ngoni people", "Ngoni Kingdom", "Tumbuka Kingdom", '
         '"Karonga War" (built-in browser, S329)', 'https://en.wikipedia.org/wiki/Jere_Ngoni_Kingdom',
         'Zwangendaba led the Jere north after Zwide\'s defeat (c. 1819), crossed the Zambezi in 1835, massacred many Tonga in 1840 and died on the '
         'Ufipa plateau in the late 1840s; the Jere split amid civil war over the succession and M\'mbelwa led the largest contingent to Mzimba c. '
         '1850 (c. 1855 in "Karonga War"); "The Northern Ngoni accepted British rule in 1904"; Zwangendaba\'s following and the Maseko Ngoni created '
         'seven Ngoni kingdoms; the Maseko Ngoni arrived among the Chewa about 1837 ("Maravi").'),
    NGX=('ngoni_independent', 'Ngoni independent sources: B. Pachai, "Ngoni Politics and Diplomacy, 1848–1904" (1970), and the account of Sharpe and '
         'the Northern Ngoni, both reproduced at ngonipeople.com; P. H. Gulliver, "Political evolution in the Songea Ngoni chiefdoms, 1850–1905" '
         '(BSOAS), Cambridge Core extract; Redmond, A political history of the Songea Ngoni (SOAS thesis, 1972), record (search extracts, 2026-11-30)',
         'https://www.ngonipeople.com/2010/08/ngoni-politics-and-diplomacy-1848-1904.html',
         'The Northern Ngoni of Mzimba "remained independent of formal administrative strictures until 1904"; Laws met Mombera (M\'mbelwa) in 1879; '
         'in 1882 Chikusi\'s Maseko invaded the Shire Highlands and Lowlands; the Maseko reached Songea in the 1840s and the Njelu and Mshope '
         '(Gwangwara) in the 1850s, each under its own nkosi; Mharule of Njelu died in 1889, Chabruma of Mshope led the Maji Maji rising there.'),
    MWW=('enwiki_lake_malawi_g15b7', 'English Wikipedia, "Jumbes of Nkhotakota", "Nkhotakota", "Mlozi bin Kazbadema", "Karonga War", "Kololo people", '
         '"Makanjira", "Chikulamayembe dynasty", "Tumbuka Kingdom", "British Central Africa Protectorate" (built-in browser, S329)',
         'https://en.wikipedia.org/wiki/Jumbes_of_Nkhotakota',
         'Salim bin Abdallah settled at Nkhotakota around 1840 and called himself Sultan of Marimba with allegiance to Zanzibar; Livingstone\'s treaty '
         'with the Jumbe (1864); Johnston attacked the last Jumbe in 1894; Mlozi declared himself sultan near Karonga (1879), fought the African Lakes '
         'Company (1887–1889) and was executed in 1895; Livingstone\'s Kololo became chiefs in the Shire valley; Johnston attacked the Yao chiefs from '
         'August 1891; the Chikulamayembe from c. 1805, the state collapsed under the Ngoni by the 1870s; revived 1907 from a manuscript that '
         '"exaggerated the precolonial kingdom\'s extent".'),
    ZMW=('enwiki_zambezi_g15b7', 'English Wikipedia, "Manuel António de Sousa", "Prazo", "Chikunda", "Tembe Kingdom" (built-in browser, S329)',
         'https://en.wikipedia.org/wiki/Chikunda',
         'Five families along the middle Zambezi (da Cruz, Caetano Pereira, Vas dos Anjos, Ferrão, Alves da Silva), joined by de Sousa in the 1860s, '
         'formed "in effect small independent states, giving at best token allegiance to the Portuguese crown"; the da Cruz of Massangano defeated '
         'the expeditions of 1867–1869; Sousa (Gouveia) chief captain of Manica and Quiteve from 1863, lord of Manica c. 1874, killed in Barue in '
         '1892; Macanga "transformed into the anti-Portuguese Macanga Kingdom" under Choutama and Chissaka. Tembe: a list from Sikuke c. 1692 in '
         '18-year steps to Makasana 1800–1854, Noziyingile 1854–1886, Zambili regent 1886–1894, Ngwanase 1894–1928.'),
    ZMX=('zambezi_independent', 'Zambezi prazos: M. D. D. Newitt and P. S. Garlake, "The \'Aringa\' at Massangano" (Journal of African History 8, '
         '1967), abstract (African Union library) and Cambridge Core extract; A. Isaacman, "The Massingire rising of 1884" (JAH), extract; the USP '
         'thesis "Guerra de Massangano" (2019), abstract (search extracts, 2026-11-30)', 'https://library.au.int/%E2%80%98aringa%E2%80%99-massangano-5',
         'The aringa of Massangano was destroyed in 1888 after "nine expeditions"; in 1882 the Portuguese annexed Massingire after the deposition of '
         'the Vas dos Anjos chief; the war against Bonga, lord of the prazo of Massangano, 1867–1889.'),
    ADW=('enwiki_admin_g15b7', 'English Wikipedia, "British Central Africa Protectorate", "Nyasaland", "Tanganyika Territory", "Mozambique Company", '
         '"Niassa Company" (built-in browser, S329); WorldStatesmen "Mozambique" (company territories), read 2026-11-30',
         'https://en.wikipedia.org/wiki/British_Central_Africa_Protectorate',
         'BCA proclaimed 1889 and ratified in May 1891, renamed Nyasaland 1907, in the Federation of Rhodesia and Nyasaland 1953–1963, independent as '
         'Malawi 6 July 1964; Tanganyika Territory under military occupation from 1916, League of Nations mandate from 20 July 1922, trust territory '
         'from 1946, independent 9 December 1961. WorldStatesmen: the Companhia de Moçambique confirmed by royal decree 31 Jul 1891 with full '
         'administrative jurisdiction over Manica and Sofala, to 18 Jul 1942; the Companhia do Niassa confirmed 9 Mar 1893, Cabo Delgado and Niassa '
         'transferred Oct 1894, charter revoked 27 Oct 1929.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms
for tid, en, zh, nen, nzh, g, src in [
        ('title.nkosi', 'Nkosi', '恩科西', 'The king of a Nguni state (inkosi; inkosi ya makosi, "king of kings", for the Ngoni paramounts); kept untranslated (A.4)',
         '恩古尼国家之王（因科西；恩戈尼最高首领称因科西亚马科西，即“万王之王”）；不译（A.4）', 'm', X2(GZW, NGW)),
        ('title.mtwa', 'Mtwa', '姆特瓦', 'The king of the Hehe (mutwa); kept untranslated (A.4)', '赫赫之王（穆特瓦）；不译（A.4）', 'm', HHW),
        ('title.simba_mwene', 'Simba Mwene', '辛巴姆韦内', 'The king of the Shambaa, "Lion King" (Simbamwene); kept untranslated (A.4)',
         '尚巴阿之王，意为“狮王”（辛巴姆韦内）；不译（A.4）', 'm', SHW),
        ('title.ntemi', 'Ntemi', '恩泰米', 'The chief of a Nyamwezi, Sukuma or Kimbu chiefdom (mtemi); held by women and men; kept untranslated (A.4)',
         '尼亚姆韦齐、苏库马或金布酋邦之首领（姆泰米）；男女皆可担任；不译（A.4）', 'n', KWX)]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g)
for tab, tid, en, zh, parent, nen, nzh, lvl, wiki, src in [
        ('languages', 'lang.hehe', 'Hehe', '赫赫语', 'lang.bantu', 'The Bantu language of Uhehe', '乌赫赫之班图语', 'language', 'Hehe language', HHW),
        ('languages', 'lang.shambala', 'Shambala', '尚巴拉语', 'lang.bantu', 'The Bantu language of the Usambara mountains', '乌桑巴拉山区之班图语', 'language', 'Shambala language', SHW),
        ('languages', 'lang.kimbu', 'Kimbu', '金布语', 'lang.bantu', 'The Bantu language of Ukimbu', '乌金布之班图语', 'language', 'Kimbu language', KWX),
        ('languages', 'lang.tumbuka', 'Tumbuka', '通布卡语', 'lang.bantu', 'The Bantu language of northern Malawi', '马拉维北部之班图语', 'language', 'Tumbuka language', NGW),
        ('ethnic_groups', 'eth.hehe', 'Hehe', '赫赫人', 'eth.bantu', 'The people of Uhehe in the southern highlands of Tanzania', '坦桑尼亚南部高地乌赫赫之民', 'people', 'Hehe people', HHW),
        ('ethnic_groups', 'eth.shambaa', 'Shambaa', '尚巴阿人', 'eth.bantu', 'The people of the Usambara mountains', '乌桑巴拉山区之民', 'people', 'Shambaa people', SHW),
        ('ethnic_groups', 'eth.kimbu', 'Kimbu', '金布人', 'eth.bantu', 'The people of Ukimbu, south of Unyamwezi', '乌尼亚姆韦齐以南乌金布之民', 'people', 'Kimbu people', KWX),
        ('ethnic_groups', 'eth.tumbuka', 'Tumbuka', '通布卡人', 'eth.bantu', 'The people of northern Malawi and eastern Zambia', '马拉维北部与赞比亚东部之民', 'people', 'Tumbuka people', NGW),
        ('ethnic_groups', 'eth.tsonga', 'Tsonga', '聪加人', 'eth.bantu', 'The Tsonga (Ronga, Tswa, Changana) peoples of southern Mozambique', '莫桑比克南部之聪加（龙加、茨瓦、尚加纳）诸民族', 'people', 'Tsonga people', GZW)]:
    d.add_term(tab, source=src, id=tid, en=en, zh=zh, parent=parent, note_en=nen, note_zh=nzh, level=lvl)
    d.request_wikidata(tab, tid, wiki)
PLACES = [('place.mossurize', 'Mossurize', '莫苏里泽', 'Mzila\'s capital north of the Save. Point entered by its district (no enwiki article for the site)',
           '萨韦河以北姆齐拉之都。以所在之区定点（该地无英文维基专条）', 'Mossurize District', '莫苏里泽区', 'MOZ', '~Mossurize District', GZW),
          ('place.kalenga', 'Kalenga', '卡伦加', 'Mkwawa\'s fortified capital west of Iringa', '伊林加以西姆夸瓦之设防都城', 'Kalenga', '卡伦加', 'TZA', 'Kalenga', HHW),
          ('place.vugha', 'Vugha', '武加', 'The royal capital of the Kilindi kings in the Usambara mountains', '乌桑巴拉山中基林迪诸王之王都', 'Vugha', '武加', 'TZA', 'Vugha', SHW),
          ('place.mazinde', 'Mazinde', '马津德', 'Semboja\'s seat on the caravan road below the Usambaras', '乌桑巴拉山下商路上森博贾之驻地', 'Mazinde', '马津德', 'TZA', 'Mazinde', SHW)]
for pid_, en, zh, nen, nzh, men, mzh, cc, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', pid_, wiki)

SRC = {MAR: X2(W, MRW, WMW), GAZ: X2(W, GZW, GZX)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [MAR, GAZ]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polities (D3 a, D6 a)
HHSRC = X2(W, HHW, HHX)
HEH = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Hehe Kingdom', name_zh='赫赫王国', founder_en='Munyigumba',
                               founder_zh='蒙伊贡巴', present_day_codes='TZA', enwiki='Hehe Chiefdom', wikidata='Q140365631'),
    spans=[dict(start=1860, end=1896, start_precision=CA, end_precision=YR, certainty=DP, source=HHSRC, note_en=TAG[0] +
        'The kingdom of the Muyinga mtwa of Ng\'uluhe in the southern highlands of Tanzania, tested in S322 (C052). Munyigumba extended his rule over '
        'the other chiefdoms of the Usungwa highlands and the central plateau of Uhehe by conquest and marriage, using the regiments and tactics the '
        'Sangu had taken from the Ngoni; he drove the Sangu from Utengule (1875) and fought the Ngoni; Mkwawa, after defeating the usurper '
        'Mwamubambe (1880), ruled from Kalenga and raided from Ugogo to the Rufiji. It held the conquered chiefdoms of Uhehe and tributaries beyond '
        'for over thirty years, so it passes R2 (F3, read as a gate). Traditional (nominal) start: c. 1860 (Munyigumba\'s unification, the stored '
        'start; the Muyinga chiefs of Ng\'uluhe before him are known only from genealogy). The Hehe destroyed Zelewski\'s column at Lugalo (17 August '
        '1891) and the Germans stormed Kalenga (30 October 1894) but withdrew. Ends (D4 a) in 1896, when Prince set up the station at Iringa '
        '(September) and divided Uhehe between the Sangu chief Merere (10 December) and Mkwawa\'s brother Mpangile (24 December), rulers the Germans '
        'installed (V1); Mkwawa fought on until his death (19 July 1898; 19 June in Redmayne). No protection treaty was concluded. Nominal end: 1962 '
        '(Mkwawa\'s son Sapi reigned from 1926 and Adam Sapi Mkwawa until the chiefdoms were abolished). Evidence tier B (I4 v1.24): the first '
        'contemporary account read names Mkwawa in 1883 (Giraud), within 25 years of the midpoint 1878, and Munyigumba\'s reign is known from '
        'tradition (borderline, decided as tradition).',
        note_zh=TAG[1] + '坦桑尼亚南部高地恩古卢赫之穆因加家族姆特瓦之王国，S322（C052）检验。蒙伊贡巴以征服与联姻将其统治扩及乌松瓜高地与乌赫赫中央高原之诸酋邦，用桑古人取自恩戈尼之军团与'
        '战法；逐桑古人出乌滕古莱（1875年）并与恩戈尼交战；姆夸瓦败篡位者姆瓦穆班贝（1880年）后据卡伦加，袭掠自乌戈戈至鲁菲吉河。据有乌赫赫所征服之诸酋邦及境外纳贡者三十余年，故符合R2'
        '（F3，作门槛解读）。传统（名义）起始：约1860年（蒙伊贡巴之统一，即所存起始；此前恩古卢赫之穆因加诸首领仅见于世系）。赫赫人于卢加洛歼灭泽列夫斯基之纵队（1891年8月17日），德军攻陷'
        '卡伦加（1894年10月30日）而后撤。依D4 a止于1896年：普林斯设伊林加站（9月），将乌赫赫分予桑古首领梅雷雷（12月10日）与姆夸瓦之弟姆潘吉莱（12月24日），二者皆德国所立之统治者（V1）；'
        '姆夸瓦抗战至卒（1898年7月19日；雷德梅恩作6月19日）。未订保护条约。名义终止：1962年（姆夸瓦之子萨皮自1926年在位，亚当·萨皮·姆夸瓦在位至诸酋邦被废）。证据等级B（I4 v1.24）：'
        '所读最早同时代记载于1883年（吉罗）载姆夸瓦，距中点1878年不足25年，蒙伊贡巴之在位见于传说（临界，按传说判定）。')],
    phases=[P(1860, 1879, 'Munyigumba\'s unification of Uhehe', '蒙伊贡巴统一乌赫赫',
              'From Munyigumba\'s first conquests (c. 1860): the clans of Udongwe, Milanzi and Bkalinga subdued, the Wakinamanga expelled (c. 1867), '
              'Merere\'s Sangu driven from Utengule (1875) and the Ngoni repelled (1878), until Munyigumba\'s death (1879).',
              '自蒙伊贡巴初次征服（约1860年）起：征服乌东圭、米兰齐与布卡林加诸氏族，逐瓦基纳曼加人（约1867年），逐梅雷雷之桑古人出乌滕古莱（1875年），击退恩戈尼人（1878年），至蒙伊贡巴卒'
              '（1879年）止。'),
            P(1879, 1891, 'Mkwawa\'s conquests', '姆夸瓦之征服',
              'From Munyigumba\'s death (1879): Mwamubambe\'s usurpation and Mkwawa\'s victories at Usawila (1880) and Luvaha (1883), the capital at '
              'Kalenga, the peace with the Ngoni dividing the Bena (1881), raids on Ugogo, the Sagara, the Sangu and the Konde, until the German '
              'expedition (1891).',
              '自蒙伊贡巴卒（1879年）起：姆瓦穆班贝之篡位与姆夸瓦于乌萨维拉（1880年）及卢瓦哈（1883年）之胜，都于卡伦加，与恩戈尼议和而分贝纳之地（1881年），袭掠乌戈戈、萨加拉、桑古与孔德，'
              '至德国远征（1891年）止。'),
            P(1891, 1896, 'The war with Germany', '对德战争',
              'From the destruction of Zelewski\'s column at Lugalo (17 August 1891): the raids on the German stations at Kilosa and Kisaki, the '
              'storming of Kalenga (30 October 1894), until Prince\'s station at Iringa and the division of Uhehe (1896) (D4 a).',
              '自于卢加洛歼灭泽列夫斯基之纵队（1891年8月17日）起：袭掠德国基洛萨与基萨基站，卡伦加被攻陷（1894年10月30日），至普林斯设伊林加站与瓜分乌赫赫（1896年）止（D4 a）。',
              short=('five years from Lugalo to the division of Uhehe', '自卢加洛至瓜分乌赫赫五年'))],
    ratings={}, source=HHSRC, reason_en='S322 C052 tested (S329 D3 a): the Hehe Kingdom, c. 1860–1896')

SHSRC = X2(W, SHW, SHX)
SHA = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Shambaa Kingdom', name_zh='尚巴阿王国', founder_en='Mbegha',
                               founder_zh='姆贝加', present_day_codes='TZA', enwiki='Shambaa Kingdom', wikidata='Q132452177'),
    spans=[dict(start=1730, end=1895, start_precision=CA, end_precision=XA, certainty=DP, source=SHSRC, note_en=TAG[0] +
        'The kingdom of the Kilindi simba mwene in the Usambara mountains, ruled from Vugha, tested in S322 (C052). Mbegha, a hunter from Ngulu, '
        'was accepted as king by Vugha and Bumbuli and conquered the Hea of Ubii; Bughe absorbed the Nango; Kinyashi conquered the Bondei and fought '
        'the Zigua; Kimweri ye Nyumbai (c. 1815–1862) installed his sons in place of most of the local chiefs of Usambara, Bonde and Pare and by '
        '1835 took tribute from the coast between Tanga and Pangani, so it passes R2 (F3, read as a gate). Start c. 1730 (D5 a). Traditional '
        '(nominal) start: c. 1730 (Mbegha, in the first half of the 18th century, the Kilindi having reigned "for more than 232 years" to 1962; the '
        'stored start is this traditional date). After Kimweri\'s death the kingdom split: Semboja of Mazinde burned Vugha and from 1869 made and '
        'unmade its kings, and the Rebellion of Kiva freed Bonde. The Germans set up a station at Mazinde (1890) but left Usambara to itself; no '
        'protection treaty was acted on. Ends in 1895, when after Semboja\'s death the Germans took his arms, hanged King Mputa at Mazinde (30 April '
        '1895) and installed Kinyashi, a ruler of their choice (V1). Nominal end: 1962 (the Kilindi kings reigned under German and British rule '
        'until the chiefdoms were abolished). Evidence tier B (I4 v1.24): first contemporary record 1848 (Krapf at Vugha), after the midpoint 1812.',
        note_zh=TAG[1] + '乌桑巴拉山中基林迪家族辛巴姆韦内之王国，都于武加，S322（C052）检验。来自恩古卢之猎人姆贝加为武加与本布利奉为王，征服乌比伊之赫阿人；布格吸纳南戈人；基尼亚希征服邦代人'
        '并与齐瓜人交战；基姆韦里·耶·纽姆拜（约1815—1862年）以其诸子取代乌桑巴拉、邦代与帕雷之多数地方首领，并于1835年前向坦噶至潘加尼之沿海收贡，故符合R2（F3，作门槛解读）。起始约1730年'
        '（D5 a）。传统（名义）起始：约1730年（姆贝加，18世纪上半叶，基林迪家族统治至1962年“逾232年”；所存起始即此传统年代）。基姆韦里卒后王国分裂：马津德之森博贾焚武加，自1869年废立其王，'
        '基瓦起事使邦代自立。德国人设马津德站（1890年），然置乌桑巴拉于不顾；无已施行之保护条约。止于1895年：森博贾卒后，德国人收其军械，于马津德绞死国王姆普塔（1895年4月30日），立基尼亚希为'
        '其所择之统治者（V1）。名义终止：1962年（基林迪诸王于德国与英国统治下在位至诸酋邦被废）。证据等级B（I4 v1.24）：最早同时代记载为1848年（克拉普夫至武加），在中点1812年之后。')],
    phases=[P(1730, 1815, 'Mbegha to Kinyashi', '姆贝加至基尼亚希',
              'From Mbegha (c. 1730): the alliance of Vugha and Bumbuli, the conquest of the Hea, Bughe\'s absorption of the Nango, the disputed '
              'succession of Maua or Limo, Kinyashi Muanga Ike\'s conquest of the Bondei and his death fighting the Zigua, until Kimweri\'s accession '
              '(c. 1815).',
              '自姆贝加（约1730年）起：武加与本布利之联盟，征服赫阿人，布格吸纳南戈人，马瓦或利莫之继位之争，基尼亚希·穆安加·伊克征服邦代人并战死于齐瓜，至基姆韦里即位（约1815年）止。'),
            P(1815, 1862, 'Kimweri ye Nyumbai', '基姆韦里·耶·纽姆拜',
              'From Kimweri ye Nyumbai\'s accession (c. 1815): his sons over the chiefdoms, tribute from the coast between Tanga and Pangani (by 1835), '
              'Krapf\'s visits (1848, 1852), the caravan trade through the plains, until his death (1862).',
              '自基姆韦里·耶·纽姆拜即位（约1815年）起：其诸子治诸酋邦，向坦噶至潘加尼之沿海收贡（1835年前），克拉普夫来访（1848、1852年），平原之商队贸易，至其卒（1862年）止。'),
            P(1862, 1869, 'The war of succession', '继承之战',
              'From Kimweri\'s death (1862): the reign of his grandson Shekulwavu, his quarrel with his uncle Semboja of Mazinde, the burning of Vugha '
              'and Shekulwavu\'s death, until the Rebellion of Kiva (1869).',
              '自基姆韦里卒（1862年）起：其孙谢库卢瓦武在位，与其叔马津德之森博贾交恶，武加被焚，谢库卢瓦武身死，至基瓦起事（1869年）止。',
              short=('seven years of civil war after Kimweri\'s death', '基姆韦里卒后七年内战')),
            P(1869, 1895, 'Semboja\'s ascendancy', '森博贾之专权',
              'From the Rebellion of Kiva (1869): Bonde lost, Semboja at Mazinde making and unmaking the kings at Vugha, the slave and ivory trade '
              'with Pangani, Semboja\'s support for Abushiri (1888), the German station at Mazinde (1890), until Semboja\'s death and Mputa\'s '
              'execution (1895).',
              '自基瓦起事（1869年）起：失邦代，森博贾据马津德废立武加之王，与潘加尼之奴隶与象牙贸易，森博贾支持阿布希里（1888年），德国马津德站（1890年），至森博贾卒与姆普塔被处决（1895年）止。')],
    ratings={}, source=SHSRC, reason_en='S322 C052 tested (S329 D3 a, D5 a): the Shambaa Kingdom, c. 1730–1895')

KWSRC = X2(W, TZW, KWX)
KIW = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Kiwele', name_zh='基韦莱', founder_en='Nyungu ya Mawe',
                               founder_zh='纽古·亚·马韦', present_day_codes='TZA', enwiki='', wikidata=''),
    spans=[dict(start=1871, end=1895, start_precision=YR, end_precision=YR, certainty=DP, source=KWSRC, note_en=TAG[0] +
        'The hegemony of Nyungu ya Mawe over Ukimbu, "the Empire of the Ruga-rugas", tested in S322 (C052). Nyungu, a prince of the Unyanyembe line '
        'and Mirambo\'s exact contemporary, seized Kiwele in 1871 and with his ruga-ruga conquered most of the twenty thousand square miles of Ukimbu '
        'and part of southern Unyamwezi, governing the provinces through vatwale whom he appointed. The polity "outlasted his own lifetime by more '
        'than a decade" under his daughter Mgalula and Msavila: 24 years of hold over other chiefdoms, read as "about 25" under R2 (F3, read as a '
        'gate) (D3 a; Mirambo\'s hegemony of 13 years is below it). Traditional (nominal) start: 1871 (the stored start; Kiwele\'s list counts its '
        'chiefs from Nyungu). Ends in 1895, when the Germans dismantled the hegemony (Shorter). Nominal end: 1962 (Msavila and her successors '
        'reigned as chiefs of Kiwele under German and British rule until the chiefdoms were abolished). Evidence tier B (I4 v1.24): the first '
        'contemporary records read are German, after the midpoint 1883; no enwiki article (Shorter and WorldStatesmen).',
        note_zh=TAG[1] + '纽古·亚·马韦对乌金布之霸权，即“鲁加鲁加帝国”，S322（C052）检验。纽古为乌尼安延贝王族之王子，与米兰博同时，1871年夺基韦莱，以其鲁加鲁加征服乌金布约两万平方英里之大部'
        '及乌尼亚姆韦齐南部一部，以其所委任之瓦特瓦莱治理诸省。该政体于其女姆加卢拉与姆萨维拉治下“比其本人多存十余年”：据有他酋邦24年，依R2按“约25年”解读（F3，作门槛解读）（D3 a；米兰博13年'
        '之霸权不及此）。传统（名义）起始：1871年（即所存起始；基韦莱王表自纽古起计其首领）。止于1895年：德国人瓦解其霸权（肖特）。名义终止：1962年（姆萨维拉及其继任者于德国与英国统治下任基韦莱'
        '首领，至诸酋邦被废）。证据等级B（I4 v1.24）：所读最早同时代记载为德国记载，在中点1883年之后；无英文维基条目（肖特与WorldStatesmen）。')],
    phases=[P(1871, 1884, 'Nyungu ya Mawe', '纽古·亚·马韦',
              'From Nyungu\'s seizure of Kiwele (1871): the conquest of the Kimbu chiefdoms by his ruga-ruga, the vatwale governors and the ivory of '
              'Ukimbu, his early alliance with Mirambo and the wars with Unyanyembe, until his death (1884).',
              '自纽古夺基韦莱（1871年）起：其鲁加鲁加征服金布诸酋邦，瓦特瓦莱长官与乌金布之象牙，早年与米兰博结盟及与乌尼安延贝之战，至其卒（1884年）止。'),
            P(1884, 1895, 'Mgalula and Msavila', '姆加卢拉与姆萨维拉',
              'From Nyungu\'s death (1884): the hegemony held by his daughter Mgalula and then Msavila through the vatwale, until the Germans '
              'dismantled it (1895).',
              '自纽古卒（1884年）起：其女姆加卢拉及后继之姆萨维拉经瓦特瓦莱维持霸权，至德国人瓦解之（1895年）止。')],
    ratings={}, source=KWSRC, reason_en='S322 C052 tested (S329 D3 a): Kiwele (Nyungu ya Mawe\'s hegemony), 1871–1895')

NGSRC = X2(W, NGW, WMW, NGX)
JER = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Jere Ngoni Kingdom', name_zh='杰雷恩戈尼王国', founder_en='Zwangendaba',
                               founder_zh='兹万根达巴', present_day_codes='MWI;TZA;ZMB', enwiki='Jere Ngoni Kingdom', wikidata='Q124842584'),
    spans=[dict(start=1835, end=1904, start_precision=YR, end_precision=YR, certainty=DP, source=NGSRC, note_en=TAG[0] +
        'The kingdom of the Jere inkosi ya makosi, tested in S322 (C061): Zwangendaba\'s Ngoni, who used Zulu warfare to conquer and incorporate the '
        'Tonga, Chewa and Tumbuka, and after his death the kingdom of M\'mbelwa on the Mzimba plateau, which took the Tumbuka and Tonga lands from '
        'the Chikulamayembe. It passes I1–I4 tested singly (the Ngoni states are outside the chiefdom systems of R2). Start 1835 (D6 a), when '
        'Zwangendaba\'s party crossed the Zambezi; before that it was a migrating army on the Zimbabwean plateau. Nominal start: c. 1819 '
        '(Zwangendaba led the Jere north after Zwide\'s defeat at the Mhlatuze). Zwangendaba died on the Ufipa plateau in the late 1840s; the Jere '
        'split in a civil war over the succession, Mpezeni, the Gwangwara and the Tuta going their own ways, and the regents brought the main body to '
        'Mzimba, where M\'mbelwa was installed (1857). No protection treaty; the Northern Ngoni "remained independent of formal administrative '
        'strictures until 1904", when they accepted British administration: the end. Nominal end: 1915 (Cimtunga reigned under the protectorate '
        'until he was deposed and exiled; the paramountcy, vacant to 1928, continues). Evidence tier B (I4 v1.24): the first contemporary record '
        'read naming its king is Laws\'s meeting with M\'mbelwa (1879), within 25 years of the midpoint 1869, and the reigns before are tradition '
        '(borderline, decided as tradition).',
        note_zh=TAG[1] + '杰雷因科西亚马科西之王国，S322（C061）检验：兹万根达巴之恩戈尼人，以祖鲁战法征服并吸纳汤加、切瓦与通布卡人，其卒后为姆姆贝尔瓦于姆津巴高原之王国，自奇库拉马耶姆贝取通布卡'
        '与汤加之地。单独检验符合I1—I4（恩戈尼诸国在R2之酋邦体系之外）。起始1835年（D6 a）：兹万根达巴一行渡赞比西河；此前为津巴布韦高原上迁徙之军。名义起始：约1819年（兹维德败于姆赫拉图泽后，'
        '兹万根达巴率杰雷人北行）。兹万根达巴于19世纪40年代末卒于菲帕高原；杰雷人因继承内战而分裂，姆佩泽尼、瓜恩瓜拉与图塔各行其道，摄政率主体至姆津巴，于彼立姆姆贝尔瓦（1857年）。无保护条约；'
        '北恩戈尼“至1904年未受正式行政约束”，是年接受英国管理：本时段终止。名义终止：1915年（齐姆通加于保护地下在位至被废黜流放；最高首领之位空缺至1928年，今仍存）。证据等级B（I4 v1.24）：'
        '所读载其王之最早同时代记载为劳斯会见姆姆贝尔瓦（1879年），距中点1869年不足25年，此前诸王为传说（临界，按传说判定）。')],
    phases=[P(1835, 1848, 'Zwangendaba north of the Zambezi', '兹万根达巴于赞比西河以北',
              'From the crossing of the Zambezi (1835): the march north through the Chewa and Tumbuka lands, the massacre of the Tonga (1840), the '
              'settlement at Mapupo on the Ufipa plateau, until Zwangendaba\'s death (c. 1848).',
              '自渡赞比西河（1835年）起：经切瓦与通布卡之地北行，屠戮汤加人（1840年），定居菲帕高原之马普波，至兹万根达巴卒（约1848年）止。'),
            P(1848, 1857, 'The regency and the division', '摄政与分裂',
              'From Zwangendaba\'s death (c. 1848): the regents Ntabeni, Mgayi and Gwaza Jere, the civil war over the succession and the departure of '
              'Mpezeni, the Gwangwara and the Tuta, the move to the Mzimba plateau, until M\'mbelwa\'s installation (1857).',
              '自兹万根达巴卒（约1848年）起：摄政恩塔贝尼、姆加伊与瓜扎·杰雷，继承内战与姆佩泽尼、瓜恩瓜拉及图塔之离去，迁至姆津巴高原，至立姆姆贝尔瓦（1857年）止。',
              short=('nine years between Zwangendaba\'s death and M\'mbelwa\'s installation', '自兹万根达巴卒至立姆姆贝尔瓦九年')),
            P(1857, 1891, 'M\'mbelwa I', '姆姆贝尔瓦一世',
              'From M\'mbelwa\'s installation (1857): the conquest of the Tumbuka and Tonga lands and the end of the Chikulamayembe state, raids on the '
              'lakeshore, the Livingstonia missionaries (from 1879), until his death (1891).',
              '自立姆姆贝尔瓦（1857年）起：征服通布卡与汤加之地并终结奇库拉马耶姆贝之国，袭掠湖岸，利文斯敦尼亚传教士（1879年起），至其卒（1891年）止。'),
            P(1891, 1904, 'Mwamba\'s regency and Cimtunga', '姆万巴摄政与齐姆通加',
              'From M\'mbelwa\'s death (1891): the regency of Mwamba, the Tumbuka risings (1891, 1897), Cimtunga\'s accession (1896), until the Northern '
              'Ngoni accepted British administration (1904).',
              '自姆姆贝尔瓦卒（1891年）起：姆万巴摄政，通布卡人起事（1891、1897年），齐姆通加即位（1896年），至北恩戈尼接受英国管理（1904年）止。')],
    ratings={}, source=NGSRC, reason_en='S322 C061 tested (S329 D6 a): the Jere Ngoni Kingdom, 1835–1904')

MSSRC = X2(W, NGW, MRW, WMW, NGX)
MAS = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Maseko Ngoni Kingdom', name_zh='马塞科恩戈尼王国', founder_en='Maseko Mputa',
                               founder_zh='马塞科·姆普塔', present_day_codes='MWI;MOZ;TZA', enwiki='', wikidata=''),
    spans=[dict(start=1835, end=1896, start_precision=CA, end_precision=XA, certainty=DP, source=MSSRC, note_en=TAG[0] +
        'The kingdom of the Maseko (Gomani) Ngoni, separate from the Jere, tested in S322 (C061): under Mputa the Maseko crossed the Zambezi and '
        'raided the Chewa (about 1837), settled near Songea (1840s), were driven back by the Gwangwara and settled at Domwe in the Kirk Range above '
        'the Shire, from where they raided the Chewa, Yao and Kololo lands (1882). It passes I1–I4 tested singly (the Ngoni states are outside the '
        'chiefdom systems of R2). Start c. 1835, Mputa\'s accession. Nominal start: c. 1815 (Ngwana led the Maseko north from the Swazi borderlands). '
        'In 1879 the house divided between the lines of Mputa (Cikusi, then Gomani) and of the regent Cidiaonga (Cifisi, then Kachindamoto), a '
        'division within the reigning house entered as rival claimants (S284 R3 a). No protection treaty was acted on; ends when British forces '
        'attacked Gomani I and he was shot (27 October 1896). Nominal end: 1954 (the Gomani paramounts reigned under the protectorate, after a '
        'regency to 1921, until Philip Gomani II, deposed in 1953 for opposing the Federation, died in exile; the title was restored in 1966). '
        'Evidence tier B (I4 v1.24): the first contemporary records read are the missionaries\' of the 1870s–1880s, around the midpoint 1865, and '
        'the reigns before are tradition (borderline, decided as tradition); no enwiki article (WorldStatesmen and Pachai).',
        note_zh=TAG[1] + '马塞科（戈马尼）恩戈尼之王国，与杰雷有别，S322（C061）检验：马塞科人于姆普塔治下渡赞比西河袭掠切瓦人（约1837年），定居松盖阿附近（19世纪40年代），为瓜恩瓜拉所逐，'
        '定居希雷河上方柯克山脉之多姆韦，自彼袭掠切瓦、姚与科洛洛之地（1882年）。单独检验符合I1—I4（恩戈尼诸国在R2之酋邦体系之外）。起始约1835年，姆普塔即位。名义起始：约1815年（恩瓜纳率'
        '马塞科人自斯威士边境北行）。1879年王族分为姆普塔一系（齐库西，后为戈马尼）与摄政齐迪奥恩加一系（齐菲西，后为卡钦达莫托），为王族内部之分立，以敌对继位者录之（S284 R3 a）。无已施行之'
        '保护条约；英军进攻戈马尼一世并将其射杀（1896年10月27日）而止。名义终止：1954年（戈马尼最高首领于保护地下在位，经摄政至1921年，至1953年因反对联邦被废之菲利普·戈马尼二世卒于流放；'
        '1966年复其号）。证据等级B（I4 v1.24）：所读最早同时代记载为19世纪70—80年代传教士之记载，约在中点1865年，此前诸王为传说（临界，按传说判定）；无英文维基条目（WorldStatesmen与帕查伊）。')],
    phases=[P(1835, 1860, 'Mputa and the march north', '姆普塔与北行',
              'From Mputa\'s accession (c. 1835): the crossing of the Zambezi and the raids on the Chewa (about 1837), the settlement near Songea in '
              'the 1840s, until Mputa\'s death (1860).',
              '自姆普塔即位（约1835年）起：渡赞比西河与袭掠切瓦人（约1837年），19世纪40年代定居松盖阿附近，至姆普塔卒（1860年）止。'),
            P(1860, 1878, 'Cidiaonga\'s regency', '齐迪奥恩加摄政',
              'From Mputa\'s death (1860): the regency of Cidiaonga, the defeat by the Gwangwara and the retreat south across the Rovuma, the '
              'settlement at Domwe in the Kirk Range, until Cikusi\'s accession (1878).',
              '自姆普塔卒（1860年）起：齐迪奥恩加摄政，败于瓜恩瓜拉并南退越鲁伍马河，定居柯克山脉之多姆韦，至齐库西即位（1878年）止。'),
            P(1878, 1891, 'Cikusi and the division of the house', '齐库西与王族之分立',
              'From Cikusi\'s accession (1878): the division between the lines of Mputa and Cidiaonga (1879), the raids into the Shire Highlands and '
              'Lowlands (1882), the Blantyre missionaries, until Cikusi\'s death (1891).',
              '自齐库西即位（1878年）起：姆普塔与齐迪奥恩加两系分立（1879年），袭掠希雷高地与低地（1882年），布兰太尔传教士，至齐库西卒（1891年）止。'),
            P(1891, 1896, 'Gomani I', '戈马尼一世',
              'From Gomani I\'s accession (1891): the rivalry with Kachindamoto, the protectorate\'s advance into the Kirk Range, until Gomani was shot '
              'by British forces (27 October 1896).',
              '自戈马尼一世即位（1891年）起：与卡钦达莫托之争，保护地向柯克山脉推进，至戈马尼为英军射杀（1896年10月27日）止。',
              short=('five years from Cikusi\'s death to the British attack', '自齐库西卒至英军进攻五年'))],
    ratings={}, source=MSSRC, reason_en='S322 C061 tested (S329 D6 a): the Maseko Ngoni Kingdom, c. 1835–1896')
NEWP = [HEH, SHA, KIW, JER, MAS]
SRC.update({HEH: HHSRC, SHA: SHSRC, KIW: KWSRC, JER: NGSRC, MAS: MSSRC})

# ------------------------------------------------------------------ 3. re-phasing (§1a) and spans of the two polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(MAR, source=SRC[MAR], enwiki='Maravi', wikidata='Q1292987', founder_en='Muzura', founder_zh='穆祖拉')
SP(MAR, 1, 1600, 1868, CA, CA, DP,
   'The confederacy of the Phiri Kalongas south-west of Lake Malawi, whose relatives ruled tributary polities (Undi at Mano, Kanyenda, Mkanda, '
   'Mwase, Lundu on the Shire) and sent ivory as tribute. Start c. 1600 (D1 a): Muzura is the first Kalonga named in records of his own time '
   '(Portuguese reports of 1608; Bocarro, 1616); the earlier Kalongas, from Chinkhole, are tradition. Traditional (nominal) start: c. 1480 (the '
   'Phiri settlement at Mankhamba from at least the mid-15th century and the first Kalonga Chinkhole of tradition). Muzura conquered Lundu '
   '(1622) and was "very powerful" in 1635; in the 18th century the succession broke down, Undi lost the choice of Kalongas to the Banda '
   'counsellors, chiefs broke away and Mankhamba was abandoned; from the early 19th century the Yao and, from about 1837, the Maseko Ngoni '
   'raided the Chewa. Ends (D1 a) with Sosola, the last Kalonga, killed by Mnanula towards the end of the 1860s: "This saw the end of the '
   'position of Kalonga"; the British protectorate (1891) came over independent Chewa, Yao and Ngoni chiefdoms. The Kalonga title did not '
   'survive him (the Chewa paramountcy of Undi in Zambia claims the Kalonga institution). Evidence tier A (I4 v1.24): first contemporary record '
   '1608 (Portuguese reports of Muzura\'s alliance; Bocarro, 1616).',
   '菲里家族卡隆加于马拉维湖西南之联盟，其亲属治纳贡诸政体（马诺之温迪、坎延达、姆坎达、姆瓦塞、希雷河之伦杜），以象牙纳贡。起始约1600年（D1 a）：穆祖拉为同时代记载所载之首位卡隆加（1608年'
   '葡萄牙记载；博卡罗，1616年）；自钦科莱以下之早期卡隆加属传说。传统（名义）起始：约1480年（菲里人至迟15世纪中叶居曼坎巴，及传说之首位卡隆加钦科莱）。穆祖拉征服伦杜（1622年），1635年'
   '“极强”；18世纪继承制度瓦解，温迪择立卡隆加之权落于班达氏族顾问，诸首领离析，曼坎巴被弃；19世纪初起姚人、约1837年起马塞科恩戈尼袭掠切瓦人。依D1 a止于末代卡隆加索索拉，19世纪60年代末'
   '为姆纳努拉所杀：“卡隆加之位由此而终”；英国保护地（1891年）所及者为独立之切瓦、姚与恩戈尼诸酋邦。卡隆加之号未传其后（赞比亚温迪之切瓦最高首领自称承卡隆加之制）。证据等级A（I4 v1.24）：'
   '最早同时代记载为1608年（葡萄牙关于穆祖拉结盟之记载；博卡罗，1616年）。')

d.set_polity(GAZ, source=SRC[GAZ], enwiki='Gaza Empire', wikidata='Q3780537', present_day_codes='MOZ;ZWE')
SP(GAZ, 1, 1825, 1895, YR, XA, PB,
   'The Nguni kingdom of Soshangane and his successors between the Limpopo and the Zambezi, which conquered and incorporated the Tsonga, Ndau, '
   'Chopi and Shona and took tribute from the Portuguese posts. Start 1825 (WorldStatesmen; "from 1825" in enwiki\'s "Soshangane"), when '
   'Soshangane established himself north of the Nkomati. Nominal start: c. 1821 (Soshangane\'s break with the Ndwandwe, from which Liesegang '
   'counts his 37-year reign). Gaza sacked Lourenço Marques (1833), Inhambane (1834) and Sofala (1836) and refused a Portuguese treaty (1840). '
   'Two treaties of vassalage were not acted on in a way the king obeyed (R4; D2 a): by the treaty of 1 December 1861 Mzila, raised with '
   'Portuguese and Boer help, was declared a Portuguese subject, but his warriors raided Sofala and Inhambane; by the Act of Vassalage of 12 '
   'October 1885 Gungunhana\'s envoys accepted a Portuguese agent at the court, but he called it "useless and only a Portuguese trick", granted '
   'the British South Africa Company a concession (1890) and kept his own war and diplomacy. Ends with the Portuguese conquest: Coolela (7 '
   'November 1895) and Gungunhana\'s capture at Chaimite (28 December 1895); his general Maguigana fought on to July 1897. The royal '
   'house lived on only in exile and in South Africa, with no throne recognised after the conquest. Evidence tier A (I4 v1.24): first contemporary record '
   '1833 (the Portuguese reports of the attack on Lourenço Marques).',
   '索尚加内及其继任者于林波波河与赞比西河之间之恩古尼王国，征服并吸纳聪加、恩道、乔皮与绍纳诸族，并向葡萄牙诸站收贡。起始1825年（WorldStatesmen；英文维基《索尚加内》作“1825年起”），'
   '索尚加内定居恩科马蒂河以北。名义起始：约1821年（索尚加内脱离恩德万德韦，利泽冈据此计其在位37年）。加扎劫掠洛伦索马贵斯（1833年）、伊尼扬巴内（1834年）与索法拉（1836年），并拒葡萄牙'
   '之约（1840年）。两项附庸条约均未以国王所服从之方式施行（R4；D2 a）：依1861年12月1日之约，借葡萄牙人与布尔人之助即位之姆齐拉被宣布为葡萄牙臣民，然其战士袭掠索法拉与伊尼扬巴内；依'
   '1885年10月12日之附庸文书，贡贡哈纳之使者接受葡萄牙代理人驻宫廷，然其斥之为“无用，不过葡萄牙人夺其土地之诡计”，向英国南非公司授予特许权（1890年），自主战和与外交。止于葡萄牙征服：'
   '科奥莱拉之战（1895年11月7日）与贡贡哈纳于沙伊米特被俘（1895年12月28日）；其将马吉加纳抗战至1897年7月。王族仅于流亡与南非延续，征服之后无公认之王位。证据等级A（I4 v1.24）：'
   '最早同时代记载为1833年（葡萄牙关于攻击洛伦索马贵斯之记载）。')

PH = {}
PH[MAR] = d.rephase(MAR, [
    P(1600, 1650, 'Kalonga Muzura', '卡隆加穆祖拉',
      'From Muzura\'s first appearance in the Portuguese records (c. 1600; 1608): his alliance against Gatsi Rusere\'s rivals, Bocarro\'s visit '
      '(1616), the conquest of Lundu (1622), the alliance with Kapararidze and the failed attack on Quelimane (1629), until his death (c. 1650).',
      '自穆祖拉首见于葡萄牙记载（约1600年；1608年）起：其助葡人抗加齐·鲁塞雷之敌，博卡罗来访（1616年），征服伦杜（1622年），与卡帕拉里泽结盟并攻克利马内未果（1629年），至其卒（约1650年）止。'),
    P(1650, 1837, 'The confederacy of Mankhamba and its breakdown', '曼坎巴之联盟及其瓦解',
      'From Muzura\'s death (c. 1650): the Kalonga at Mankhamba with Undi at Mano choosing his successors, the tributary polities of Kanyenda, '
      'Mkanda and Mwase and the ivory tribute; from the 18th century the Banda counsellors\' hold on the succession, Kalongas of other clans '
      '(Mchepera, Kampini), Undi\'s attempts to install his own line, Khute\'s flight and the split of the state, the abandonment of Mankhamba and '
      'the famine of the 1820s, until the Maseko Ngoni came (c. 1837).',
      '自穆祖拉卒（约1650年）起：卡隆加居曼坎巴，马诺之温迪择立其继任者，坎延达、姆坎达与姆瓦塞诸纳贡政体与象牙贡赋；18世纪起班达氏族顾问把持继承，他氏族之卡隆加（姆切佩拉、坎皮尼），'
      '温迪欲立其本系，库特出奔与国家分裂，曼坎巴被弃与19世纪20年代之饥荒，至马塞科恩戈尼到来（约1837年）止。',
      long_=('no Kalonga between Muzura and Kampini is known by year, so the confederacy and its breakdown are not divided', '穆祖拉与坎皮尼之间无可系年之卡隆加，故联盟及其瓦解不再分段')),
    P(1837, 1868, 'The Yao and Ngoni raids and the last Kalonga', '姚人与恩戈尼之袭掠及末代卡隆加',
      'From the arrival of the Maseko Ngoni (c. 1837): the Yao slave raids, Sosola\'s seizure of the title from Kampini with Yao help (c. 1860), '
      'Mponda\'s Yao, until Sosola was killed by Mnanula (c. 1868) (D1 a).',
      '自马塞科恩戈尼到来（约1837年）起：姚人掠奴，索索拉借姚人之助自坎皮尼夺其号（约1860年），蓬达之姚人，至索索拉为姆纳努拉所杀（约1868年）止（D1 a）。')],
    source=SRC[MAR], reason='S329: re-cut under §1a; span c. 1600 – c. 1868 (D1 a)')
PH[GAZ] = d.rephase(GAZ, [
    P(1825, 1836, 'Soshangane\'s conquests', '索尚加内之征服',
      'From Soshangane\'s settlement north of the Nkomati (1825): the defeat of Shaka\'s army (1828), the sack of Lourenço Marques (1833) and '
      'Inhambane (1834), the defeat of Nxaba and the sack of Sofala (1835–1836).',
      '自索尚加内定居恩科马蒂河以北（1825年）起：败沙卡之军（1828年），劫掠洛伦索马贵斯（1833年）与伊尼扬巴内（1834年），败恩沙巴并劫掠索法拉（1835—1836年）。'),
    P(1836, 1858, 'Soshangane\'s empire', '索尚加内之帝国',
      'From the defeat of Nxaba (1836): the years at Musapa, the return to Bileni and the capital near Chaimite, the Portuguese embassy refused '
      '(1840), tribute from the Portuguese posts, until Soshangane\'s death (11 October 1858).',
      '自败恩沙巴（1836年）起：居穆萨帕之年，返比莱尼并都于沙伊米特附近，拒葡萄牙使团（1840年），向葡萄牙诸站收贡，至索尚加内卒（1858年10月11日）止。'),
    P(1858, 1862, 'The war of succession', '继承之战',
      'From Soshangane\'s death (1858): Mawewe\'s accession and the flight of Mzila to the Transvaal (1859), the Portuguese and Boer alliance '
      '(1861), the treaty of 1 December 1861 and Mzila\'s victories, until Mawewe\'s final defeat (1862).',
      '自索尚加内卒（1858年）起：马韦韦即位与姆齐拉出奔德兰士瓦（1859年），葡萄牙与布尔人之联盟（1861年），1861年12月1日之约与姆齐拉之胜，至马韦韦终败（1862年）止。',
      short=('four years of succession war', '四年继承之战')),
    P(1862, 1884, 'Mzila at Mossurize', '姆齐拉于莫苏里泽',
      'From Mzila\'s victory (1862): his capital at Mossurize north of the Save, the raids on Sofala and Inhambane, his pledge at Lourenço Marques '
      '(1882) and Cardoso\'s embassy (1883), until his death (August 1884).',
      '自姆齐拉获胜（1862年）起：都于萨韦河以北之莫苏里泽，袭掠索法拉与伊尼扬巴内，于洛伦索马贵斯效忠（1882年）与卡多索之使团（1883年），至其卒（1884年8月）止。'),
    P(1884, 1895, 'Gungunhana', '贡贡哈纳',
      'From Gungunhana\'s accession (August 1884): the Act of Vassalage (1885), the move to Manjacaze (1889), the concession to the British South '
      'Africa Company (1890), the Anglo-Portuguese treaty (1891), the Tsonga revolt (1894), until Coolela and his capture at Chaimite (28 December '
      '1895) (D2 a).',
      '自贡贡哈纳即位（1884年8月）起：附庸文书（1885年），迁都曼雅卡泽（1889年），向英国南非公司授予特许权（1890年），英葡条约（1891年），聪加人起事（1894年），至科奥莱拉之战与其于沙伊米特'
      '被俘（1895年12月28日）止（D2 a）。')],
    source=SRC[GAZ], reason='S329: re-cut under §1a; start 1825, end 1895 kept under R4 (D2 a)')

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
KL, NK, MT, SM, NT, RGT, CHF = 'title.kalonga', 'title.nkosi', 'title.mtwa', 'title.simba_mwene', 'title.ntemi', 'title.regent_shezheng', 'title.chieftain'

# --- Maravi: enwiki's narrative and WorldStatesmen's undated list of Karongas
chk(MAR, 'R014022', 1600, 1650, PB, 'Muzura, first named in the Portuguese reports of 1608 (Bocarro\'s visit 1616, conquest of Lundu 1622, "very powerful" in 1635); '
    'died in the 1640s (enwiki); not in WorldStatesmen\'s short list', '穆祖拉，首见于1608年葡萄牙记载（1616年博卡罗来访，1622年征服伦杜，1635年“极强”）；卒于17世纪40年代（英文维基）；'
    'WorldStatesmen简表未载', KL, sp=CA, ep=CA)
add(MAR, 'Kampini Mbewe', '坎皮尼·姆贝韦', '', 1860, DP, 'Kalonga of the Mbewe clan, held illegitimate because not of the Phiri; deposed by Sosola with Yao help (enwiki; WorldStatesmen "Kampini Mbewe, .... – 18..")',
    '姆贝韦氏族之卡隆加，因非菲里氏族而被视为不合法；为索索拉借姚人之助所废（英文维基；WorldStatesmen“坎皮尼·姆贝韦，……—18..”）', KL, sp=UN, ep=CA)
add(MAR, 'Sosola', '索索拉', 1860, 1868, DP, 'Sosola Kalimakudzulu Phiri, the last Kalonga, a Phiri descendant of Nyangu; from c. 1860 ("1860?", WorldStatesmen); killed by Mnanula '
    '"towards the end of the 1860s" (enwiki)', '索索拉·卡利马库祖卢·菲里，末代卡隆加，菲里氏族之尼扬古后裔；约1860年起（WorldStatesmen“1860?”）；19世纪60年代末为姆纳努拉所杀（英文维基）',
    KL, sp=CA, ep=CA, alt_name_en='Sosola Kalimakudzulu Phiri', alt_name_zh='索索拉·卡利马库祖卢·菲里')

# --- Gaza: enwiki's list against WorldStatesmen
chk(GAZ, 'R017356', 1825, 1858, PB, 'Soshangane (Manukosi); 1825 – 11 October 1858 (WorldStatesmen); 1824–1858 in enwiki\'s list; 1821–1858 in Liesegang',
    '索尚加内（马努科西）；1825年—1858年10月11日（WorldStatesmen）；英文维基王表作1824—1858年；利泽冈作1821—1858年', NK, ep=XA, alt_name_en='Manukosi', alt_name_zh='马努科西')
chk(GAZ, 'R017357', 1858, 1862, DP, 'Mawewe, from 11 October 1858; driven out by Mzila with Portuguese and Boer help (1861); to 1861 in enwiki\'s list, 1862 in WorldStatesmen, '
    'which records two reigns divided by Mzila\'s first', '马韦韦，1858年10月11日起；姆齐拉借葡萄牙人与布尔人之助逐之（1861年）；英文维基王表作至1861年，WorldStatesmen作至1862年，并以姆齐拉首次在位分其两次在位',
    NK, sp=XA)
add(GAZ, 'Mzila', '姆齐拉', 1859, 1862, DP, 'Rival of Mawewe after Soshangane\'s death: fled to the Transvaal (1859), returned with Portuguese and Boer help and won at Moamba '
    'and in the Maputo valley (November–December 1861); "Mzila (1st time)" in WorldStatesmen', '索尚加内卒后马韦韦之对手：出奔德兰士瓦（1859年），借葡萄牙人与布尔人之助返回，'
    '于莫安巴与马普托河谷获胜（1861年11—12月）；WorldStatesmen作“姆齐拉（第一次）”', NK, role='rival_claimant')
chk(GAZ, 'R017358', 1862, 1884, PB, 'Mzila, from his final victory (1862 in WorldStatesmen; 1861 in enwiki\'s list; "undisputed ruler" from 1864) to his death (August 1884)',
    '姆齐拉，自最终获胜（WorldStatesmen作1862年；英文维基王表作1861年；1864年起“无可争议之统治者”）至其卒（1884年8月）', NK, ep=XA)
chk(GAZ, 'R017359', 1884, 1895, CT, 'Ngungunyane (Gungunhana), August 1884 – 28 December 1895, captured at Chaimite and exiled to the Azores (died 1906)',
    '恩贡贡亚内（贡贡哈纳），1884年8月—1895年12月28日，于沙伊米特被俘，流放亚速尔群岛（1906年卒）', NK, sp=XA, ep=XA,
    name_en='Gungunhana', name_zh='贡贡哈纳', alt_name_en='Ngungunyane; Mdungazwe', alt_name_zh='恩贡贡亚内；姆东加兹韦')

# --- Hehe: enwiki "Hehe Chiefdom" and WorldStatesmen (Uhehe)
add(HEH, 'Munyigumba', '蒙伊贡巴', 1860, 1879, PB, 'Munyigumba Mwamuyinga of Ng\'uluhe, unifier of the Hehe; 1860–1879 (WorldStatesmen; "around 1860" in enwiki; died c. 1878 in Redmayne)',
    '恩古卢赫之蒙伊贡巴·姆瓦穆因加，赫赫之统一者；1860—1879年（WorldStatesmen；英文维基作“约1860年”；雷德梅恩作约1878年卒）', MT, sp=CA)
add(HEH, 'Mwamubambe', '姆瓦穆班贝', 1879, 1880, DP, 'Subordinate ruler under Munyigumba who usurped the chiefship, killed Munyigumba\'s younger brother and drove out Mkwawa; '
    'defeated at Usawila (1880), killed at Luvaha (1883) (enwiki; Redmayne)', '蒙伊贡巴治下之从属统治者，篡夺首领之位，杀蒙伊贡巴之弟并逐姆夸瓦；败于乌萨维拉（1880年），死于卢瓦哈（1883年）'
    '（英文维基；雷德梅恩）', MT, role='rival_claimant')
add(HEH, 'Mkwawa', '姆夸瓦', 1879, 1896, PB, 'Mkwavinyika Munyigumba Mwamuyinga, son of Munyigumba; 1879 – 19 July 1898 (WorldStatesmen); "the unchallenged ruler" by 1883 (Redmayne); '
    'to the end of the span (1896, D4 a); died 19 July 1898 (19 June in Redmayne)', '姆夸维尼卡·蒙伊贡巴·姆瓦穆因加，蒙伊贡巴之子；1879年—1898年7月19日（WorldStatesmen）；'
    '1883年前已为“无可争议之统治者”（雷德梅恩）；至本时段末（1896年，D4 a）；1898年7月19日卒（雷德梅恩作6月19日）', MT, alt_name_en='Mkwavinyika', alt_name_zh='姆夸维尼卡')

# --- Shambaa: enwiki "Shambaa Kingdom" and "Kimweri ye Nyumbai" against WorldStatesmen (Shambalai); the reigns before Kimweri undated
add(SHA, 'Mbegha', '姆贝加', 1730, '', DP, 'Founder of the Kilindi dynasty, a hunter from Ngulu accepted as king by Vugha and Bumbuli; first half of the 18th century '
    '(enwiki); undated in WorldStatesmen. His son Bughe, who made Vugha the capital, and the disputed Maua or Limo followed', '基林迪王朝之开创者，来自恩古卢之猎人，为武加与本布利奉为王；'
    '18世纪上半叶（英文维基）；WorldStatesmen无年代。其子布格以武加为都，其后为有争议之马瓦或利莫', SM, sp=CA, ep=UN)
add(SHA, 'Kinyashi Muanga Ike', '基尼亚希·穆安加·伊克', '', 1815, DP, 'Son of Bughe and father of Kimweri; conquered the Bondei and the Zigua lowlands and died fighting the '
    'Zigua; to 1815 (WorldStatesmen "Kinyangi Muanga Ike")', '布格之子，基姆韦里之父；征服邦代人与齐瓜低地，战死于齐瓜；至1815年（WorldStatesmen作“基尼扬吉·穆安加·伊克”）', SM, sp=UN, ep=CA,
    alt_name_en='Kinyangi Muanga Ike', alt_name_zh='基尼扬吉·穆安加·伊克')
add(SHA, 'Kimweri ye Nyumbai', '基姆韦里·耶·纽姆拜', 1815, 1862, PB, 'c. 1815–1862 (enwiki "between around 1815 and 1862"; WorldStatesmen 1815–1862); set his sons over the '
    'chiefdoms; Krapf visited him in 1848 and 1852', '约1815—1862年（英文维基“约1815年至1862年”；WorldStatesmen 1815—1862年）；以其诸子治诸酋邦；克拉普夫于1848与1852年来访', SM, sp=CA,
    alt_name_en='Kimweri I', alt_name_zh='基姆韦里一世')
add(SHA, 'Shekulwavu', '谢库卢瓦武', 1862, 1869, PB, 'Grandson of Kimweri, king at Vugha after the heir Mnkande died; killed after Semboja burned Vugha; 1862–1869 (WorldStatesmen)',
    '基姆韦里之孙，继承人姆恩坎德卒后为武加之王；森博贾焚武加后被杀；1862—1869年（WorldStatesmen）', SM)
add(SHA, 'Semboja', '森博贾', 1869, 1895, PB, 'Son of Kimweri and chief of Mazinde, who made and unmade the kings at Vugha after Shekulwavu\'s death and held the military power '
    '(enwiki); king himself in 1890 (WorldStatesmen); died March 1895', '基姆韦里之子，马津德首领，谢库卢瓦武卒后废立武加之王并握兵权（英文维基）；1890年自为王（WorldStatesmen）；1895年3月卒',
    CHF, ep=XA, role='effective_ruler', alt_name_en='Shemboja', alt_name_zh='谢姆博贾')
add(SHA, 'Kinyashi', '基尼亚希', 1869, 1870, DP, 'King at Vugha 1869–1870 (WorldStatesmen); enwiki names Chanyeghea as raised after Shekulwavu\'s death with the Bondei',
    '1869—1870年为武加之王（WorldStatesmen）；英文维基谓谢库卢瓦武卒后与邦代人共立者为查涅格亚', SM)
add(SHA, 'Kimweri Maguvu', '基姆韦里·马古武', 1870, 1870, DP, 'Kimweri II Maguvu, king at Vugha in 1870 (WorldStatesmen); enwiki names "his son Kimweri, the king at Vugha" '
    'under Semboja in 1890–1895', '基姆韦里二世·马古武，1870年为武加之王（WorldStatesmen）；英文维基谓1890—1895年森博贾治下“其子基姆韦里为武加之王”', SM,
    alt_name_en='Kimweri II', alt_name_zh='基姆韦里二世')
add(SHA, 'Mputa', '姆普塔', 1870, 1895, DP, 'Mputa I, son of Semboja, king at Vugha 1870–1890 and 1890 – 30 April 1895 (WorldStatesmen); in enwiki king after Semboja\'s death '
    'until the Germans hanged him at Mazinde (1895)', '姆普塔一世，森博贾之子，1870—1890年与1890年—1895年4月30日为武加之王（WorldStatesmen）；英文维基谓森博贾卒后为王，至德国人于马津德绞死之'
    '（1895年）', SM, ep=XA, alt_name_en='Mputa I', alt_name_zh='姆普塔一世')

# --- Kiwele: WorldStatesmen (Kiwele) and Shorter; no enwiki article
add(KIW, 'Nyungu ya Mawe', '纽古·亚·马韦', 1871, 1884, PB, '1871–1884 (WorldStatesmen); died 1884, the same year as Mirambo (Shorter)', '1871—1884年（WorldStatesmen）；1884年卒，与米兰博同年（肖特）', NT)
add(KIW, 'Mgalula', '姆加卢拉', 1884, 1893, DP, 'Daughter of Nyungu; 1884–1893 (WorldStatesmen "Mgalula I (f)"); held the hegemony after his death (Shorter)',
    '纽古之女；1884—1893年（WorldStatesmen“姆加卢拉一世（女）”）；其卒后维持霸权（肖特）', NT, alt_name_en='Mgalula I', alt_name_zh='姆加卢拉一世')
add(KIW, 'Msavila', '姆萨维拉', 1893, 1895, DP, 'From 1893 (WorldStatesmen "Msavila (f)", to 1924); to the end of the span (1895), when the Germans dismantled the hegemony',
    '1893年起（WorldStatesmen“姆萨维拉（女）”，至1924年）；至本时段末（1895年），德国人瓦解其霸权', NT)

# --- Jere Ngoni: enwiki and WorldStatesmen (Jere or Qeko dynasty)
add(JER, 'Zwangendaba', '兹万根达巴', 1835, 1848, PB, 'Zwangendaba Hlatshwayo (Gumbi); paramount from c. 1815 (WorldStatesmen); from the crossing of the Zambezi (1835) to his death '
    'on the Ufipa plateau (1848 in WorldStatesmen; "late 1840s" in enwiki)', '兹万根达巴·赫拉茨瓦约（贡比）；约1815年起为最高首领（WorldStatesmen）；自渡赞比西河（1835年）至卒于菲帕高原'
    '（WorldStatesmen作1848年；英文维基作“19世纪40年代末”）', NK, ep=CA)
add(JER, 'Ntabeni', '恩塔贝尼', 1848, '', DP, 'Regent from 1848 (WorldStatesmen); followed by the regent Mgayi, whose years are not known', '1848年起摄政（WorldStatesmen）；其后为摄政姆加伊，年代无考',
    RGT, ep=UN, role='regent')
add(JER, 'Gwaza Jere', '瓜扎·杰雷', '', 1857, DP, 'Regent to 1857 (WorldStatesmen), who brought the main body to Mzimba and installed M\'mbelwa', '摄政至1857年（WorldStatesmen），率主体至姆津巴并立姆姆贝尔瓦',
    RGT, sp=UN, role='regent')
add(JER, 'M\'mbelwa I', '姆姆贝尔瓦一世', 1857, 1891, PB, 'Son of Zwangendaba ("Mombera" in the missionaries\' writings); 1857–1891 (WorldStatesmen); met Laws in 1879',
    '兹万根达巴之子（传教士著作作“蒙贝拉”）；1857—1891年（WorldStatesmen）；1879年会见劳斯', NK, alt_name_en='Mombera', alt_name_zh='蒙贝拉')
add(JER, 'Mwamba', '姆万巴', 1891, 1896, PB, 'Regent 1891–1896 (WorldStatesmen)', '摄政，1891—1896年（WorldStatesmen）', RGT, role='regent')
add(JER, 'Cimtunga', '齐姆通加', 1896, 1904, PB, 'From 1896 (WorldStatesmen, to 1915); to the end of the span (1904); deposed and exiled by the protectorate in 1915',
    '1896年起（WorldStatesmen，至1915年）；至本时段末（1904年）；1915年为保护地所废并流放', NK, alt_name_en='Chimtunga', alt_name_zh='奇姆通加')

# --- Maseko Ngoni: WorldStatesmen (Maseko or Gomani dynasty) and Pachai
add(MAS, 'Maseko Mputa', '马塞科·姆普塔', 1835, 1860, DP, '1835–1860 (WorldStatesmen), after the regents who followed Ngwana (d. 1832)', '1835—1860年（WorldStatesmen），继恩瓜纳（1832年卒）后之摄政之后',
    NK, sp=CA, alt_name_en='Mputa Maseko', alt_name_zh='姆普塔·马塞科')
add(MAS, 'Cidiaonga', '齐迪奥恩加', 1860, 1878, DP, 'Regent 1860–1878 (WorldStatesmen); founder of the line that divided from Mputa\'s in 1879', '摄政，1860—1878年（WorldStatesmen）；1879年与姆普塔一系分立之一系之祖',
    RGT, role='regent', alt_name_en='Chidiaonga', alt_name_zh='奇迪奥恩加')
add(MAS, 'Cikusi', '齐库西', 1878, 1891, PB, 'Mputa\'s son; 1878–1891 (WorldStatesmen); his people invaded the Shire Highlands and Lowlands in 1882 (Pachai)',
    '姆普塔之子；1878—1891年（WorldStatesmen）；其众于1882年侵入希雷高地与低地（帕查伊）', NK, alt_name_en='Chikusi', alt_name_zh='奇库西')
add(MAS, 'Cifisi', '齐菲西', 1879, 1891, DP, 'Head of the Cidiaonga line after the division of 1879 (WorldStatesmen, 1879–1891)', '1879年分立后齐迪奥恩加一系之首（WorldStatesmen，1879—1891年）',
    NK, role='rival_claimant', alt_name_en='Chifisi', alt_name_zh='奇菲西')
add(MAS, 'Gomani I', '戈马尼一世', 1891, 1896, PB, '1891 – 27 October 1896 (WorldStatesmen), shot by British forces', '1891年—1896年10月27日（WorldStatesmen），为英军射杀', NK, ep=XA)
add(MAS, 'Kachindamoto I', '卡钦达莫托一世', 1891, 1896, DP, 'Kachindamoto I Dzinthenga, head of the Cidiaonga line 1891–1899 (WorldStatesmen); to the end of the span (1896)',
    '卡钦达莫托一世·津滕加，齐迪奥恩加一系之首，1891—1899年（WorldStatesmen）；至本时段末（1896年）', NK, role='rival_claimant', alt_name_en='Kachindamoto I Dzinthenga', alt_name_zh='卡钦达莫托一世·津滕加')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {MAR: [(1600, 1868, CA, CA)], GAZ: [(1825, 1895, YR, XA)], HEH: [(1860, 1896, CA, YR)], SHA: [(1730, 1895, CA, XA)], KIW: [(1871, 1895, YR, YR)],
         JER: [(1835, 1904, YR, YR)], MAS: [(1835, 1896, CA, XA)]}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in SPANS[pid_]:
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
AT = {
    MAR: [('language', 'lang.chewa', 'predominant', 'Chewa (Nyanja)', '切瓦语（尼扬贾语）', CT), ('religion', 'rel.chewa_traditional_religion', 'official', 'The Mlira cult of the first Kalonga, the Makewana\'s rain shrine and the nyau', '首位卡隆加之姆利拉崇拜、马凯瓦纳之祈雨神祠与尼奥', PB),
          ('ethnic_group', 'eth.chewa', 'ruling', 'The Phiri clan of the Kalongas among the Chewa', '切瓦人中卡隆加之菲里氏族', CT)],
    GAZ: [('language', 'lang.zulu', 'official', 'The Nguni speech of the court and regiments, imposed on the conquered', '宫廷与军团之恩古尼语，强加于被征服者', PB),
          ('language', 'lang.tsonga', 'major', 'Tsonga, spoken by most subjects south of the Save', '聪加语，萨韦河以南多数臣民所操', PB),
          ('religion', 'rel.african_traditional', 'official', 'The royal ancestor cults of the Nxumalo and the first-fruits rites', '恩苏马洛王族之祖先崇拜与初果仪式', PB),
          ('ethnic_group', 'eth.nguni', 'ruling', 'The Nguni of the Nxumalo house and the regiments', '恩苏马洛家族与军团之恩古尼人', CT), ('ethnic_group', 'eth.tsonga', 'major', 'The Tsonga subjects', '聪加臣民', PB)],
    HEH: [('language', 'lang.hehe', 'predominant', 'Hehe', '赫赫语', CT), ('religion', 'rel.african_traditional', 'official', 'The ancestor cults of the Muyinga chiefs', '穆因加首领之祖先崇拜', PB),
          ('ethnic_group', 'eth.hehe', 'ruling', 'The Hehe under the Muyinga house of Ng\'uluhe', '恩古卢赫穆因加家族治下之赫赫人', CT)],
    SHA: [('language', 'lang.shambala', 'predominant', 'Shambala', '尚巴拉语', CT), ('religion', 'rel.african_traditional', 'official', 'The kings\' rain magic and the ancestor sacrifices (kilulumo)', '诸王之祈雨术与祖先献祭（基卢卢莫）', PB),
          ('ethnic_group', 'eth.shambaa', 'ruling', 'The Kilindi royal clan among the Shambaa', '尚巴阿人中之基林迪王族', CT)],
    KIW: [('language', 'lang.kimbu', 'predominant', 'Kimbu', '金布语', PB), ('religion', 'rel.african_traditional', 'official', 'The chiefly cults of the Kimbu and Nyamwezi ntemi', '金布与尼亚姆韦齐恩泰米之首领崇拜', PB),
          ('ethnic_group', 'eth.nyamwezi', 'ruling', 'Nyungu\'s line from the Unyanyembe royal house', '出自乌尼安延贝王族之纽古一系', PB), ('ethnic_group', 'eth.kimbu', 'majority', 'The Kimbu of the conquered chiefdoms', '被征服诸酋邦之金布人', PB)],
    JER: [('language', 'lang.zulu', 'official', 'The Ngoni speech (a Zulu dialect) of the court and regiments', '宫廷与军团之恩戈尼语（祖鲁语方言）', PB), ('language', 'lang.tumbuka', 'major', 'Tumbuka, which later replaced Ngoni speech', '通布卡语，后取代恩戈尼语', PB),
          ('religion', 'rel.african_traditional', 'official', 'The Ngoni royal ancestor cults and the first-fruits rites', '恩戈尼王室祖先崇拜与初果仪式', PB),
          ('ethnic_group', 'eth.nguni', 'ruling', 'The Jere Ngoni aristocracy', '杰雷恩戈尼贵族', CT), ('ethnic_group', 'eth.tumbuka', 'majority', 'The incorporated Tumbuka, Tonga and Chewa', '被吸纳之通布卡、汤加与切瓦人', PB)],
    MAS: [('language', 'lang.zulu', 'official', 'The Ngoni speech (a Zulu dialect) of the court and regiments', '宫廷与军团之恩戈尼语（祖鲁语方言）', PB), ('language', 'lang.chewa', 'major', 'Chewa, spoken by most subjects', '切瓦语，多数臣民所操', PB),
          ('religion', 'rel.african_traditional', 'official', 'The Ngoni royal ancestor cults', '恩戈尼王室祖先崇拜', PB),
          ('ethnic_group', 'eth.nguni', 'ruling', 'The Maseko Ngoni aristocracy', '马塞科恩戈尼贵族', CT), ('ethnic_group', 'eth.chewa', 'majority', 'The incorporated Chewa', '被吸纳之切瓦人', PB)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
for pid_, nen, nzh in [(MAR, 'Kalongas chosen from Nyangu\'s descendants with the Banda counsellors, over relatives ruling tributary polities', '由班达顾问自尼扬古后裔择立之卡隆加，统辖其亲属所治之纳贡政体'),
                       (GAZ, 'Nkosi with the Nguni regiments and appointed izinduna over conquered chiefs', '恩科西与恩古尼军团，并以委任之因杜纳治被征服诸首领'),
                       (HEH, 'Mtwa with the regiments and subordinate chiefs of the conquered chiefdoms', '姆特瓦与军团，并以从属首领治所征服之诸酋邦'),
                       (KIW, 'Ntemi with the ruga-ruga and appointed vatwale governors of the provinces', '恩泰米与鲁加鲁加，并以委任之瓦特瓦莱长官治诸省'),
                       (JER, 'Inkosi ya makosi with the regiments and the subordinate heads of the segments', '因科西亚马科西与军团及各支之从属首领'),
                       (MAS, 'Inkosi ya makosi with the regiments and village heads', '因科西亚马科西与军团及村落首领')]:
    s, e, sp, ep = SPANS[pid_][0]
    A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(SHA, 'government_type', 'gov.mon', '', 1730, 1869, 'Simba mwene at Vugha with his sons and kinsmen over the chiefdoms', '武加之辛巴姆韦内，以其诸子与族人治诸酋邦', cert=PB, sp=CA)
A(SHA, 'government_type', 'gov.mon.dual', '', 1869, 1895, 'Semboja at Mazinde made and unmade the kings at Vugha and held the arms and the trade', '马津德之森博贾废立武加之王，握军械与贸易',
  cert=PB, ep=XA)
A(GAZ, 'capital', 'place.mossurize', 'seat', 1862, 1884, 'Mossurize, Mzila\'s capital north of the Save (enwiki "Gungunhana")', '莫苏里泽，萨韦河以北姆齐拉之都（英文维基《贡贡哈纳》）', cert=PB)
A(GAZ, 'capital', 'place.manjacaze', 'seat', 1889, 1895, 'Manjacaze (Mandlakazi), Gungunhana\'s capital from 1889', '曼雅卡泽（曼德拉卡齐），1889年起贡贡哈纳之都', cert=PB)
A(HEH, 'capital', 'place.kalenga', 'seat', 1880, 1894, 'Kalenga, Mkwawa\'s headquarters from 1880 until the Germans stormed it (30 October 1894)', '卡伦加，1880年起姆夸瓦之大本营，至德军攻陷（1894年10月30日）', cert=PB)
A(SHA, 'capital', 'place.vugha', 'seat', 1730, 1895, 'Vugha, the royal capital from Bughe\'s reign', '武加，布格在位起之王都', cert=PB, sp=CA, ep=XA)
A(SHA, 'capital', 'place.mazinde', 'secondary', 1869, 1895, 'Mazinde, Semboja\'s seat on the caravan road', '马津德，商路上森博贾之驻地', cert=PB, ep=XA)
A(MAR, 'capital', 'place.mankhamba', 'seat', 1600, 1800, 'Mankhamba, the Kalonga\'s capital until it was abandoned late in the 18th or early in the 19th century', '曼坎巴，卡隆加之都，至18世纪末或19世纪初被弃',
  cert=DP, sp=CA, ep=CA)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MAR, 'alternative', 'Maravi Empire', '马拉维帝国', 1600, 1868, 'enwiki', '英文维基'),
        (MAR, 'alternative', 'Malawi', '马拉维', 1600, 1868, 'The Chewa name from which the Portuguese "Maravi" derives ("flames")', '葡萄牙语“马拉维”所自之切瓦名称（意为“火焰”）'),
        (GAZ, 'alternative', 'amaGaza', '阿马加扎', 1825, 1895, 'After Soshangane\'s grandfather Gaza (WorldStatesmen)', '以索尚加内之祖父加扎名之（WorldStatesmen）'),
        (GAZ, 'alternative', 'Gazaland', '加扎兰', 1825, 1895, 'The English name of its lands', '其地之英文名'),
        (HEH, 'alternative', 'Uhehe', '乌赫赫', 1860, 1896, 'The country of the Hehe', '赫赫人之国'),
        (HEH, 'alternative', 'Hehe Chiefdom', '赫赫酋邦', 1860, 1896, 'enwiki', '英文维基'),
        (SHA, 'alternative', 'Kingdom of Usambara', '乌桑巴拉王国', 1730, 1895, 'enwiki', '英文维基'),
        (SHA, 'alternative', 'Shambaai', '尚巴阿伊', 1730, 1895, 'The Shambaa name of their homeland', '尚巴阿人对其故土之称'),
        (KIW, 'alternative', 'Empire of the Ruga-rugas', '鲁加鲁加帝国', 1871, 1895, 'Shorter\'s title for Nyungu\'s hegemony', '肖特对纽古霸权之称'),
        (KIW, 'alternative', 'Ukimbu', '乌金布', 1871, 1895, 'The Kimbu country it held', '其所据之金布之地'),
        (JER, 'alternative', 'Northern Ngoni', '北恩戈尼', 1857, 1904, 'The Ngoni of M\'mbelwa in Mzimba', '姆津巴姆姆贝尔瓦之恩戈尼人'),
        (JER, 'alternative', 'Kingdom of M\'mbelwa', '姆姆贝尔瓦王国', 1857, 1904, 'After its king', '以其王名之'),
        (MAS, 'alternative', 'Gomani Ngoni', '戈马尼恩戈尼', 1891, 1896, 'After its paramount line', '以其最高首领一系名之')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²); no usable Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no usable Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无可用图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
SAME = ('the same', '疆土同前')
MEAS = {
    MAR: [(150, 1625, 'from the Luangwa to the Zambezi and Lake Malawi under Muzura', '穆祖拉时自卢安瓜河至赞比西河与马拉维湖', 1, 1625, *NF),
          (120, 1720, 'the Kalonga\'s lands with the tributary polities, shrinking after the breakaways', '卡隆加之地连同纳贡政体，离析后渐缩', 0.8, 1720, *NF),
          (15, 1850, 'the remnant south-west of the lake', '湖西南之残余', 0.15, 1850, *NF)],
    GAZ: [(60, 1830, 'the lands between the Nkomati and the Limpopo', '恩科马蒂河与林波波河之间之地', 0.3, 1830, *NF),
          (150, 1850, 'from the Nkomati to the Save and beyond', '自恩科马蒂河至萨韦河以北', 0.6, 1850, *NF),
          (150, 1860, *SAME, 0.6, 1860, *NF),
          (250, 1870, 'from the Limpopo to the Zambezi at its height', '鼎盛时自林波波河至赞比西河', 1, 1870, *NF),
          (200, 1890, 'without the lands north of the Pungwe', '不含蓬圭河以北之地', 1, 1890, *NF)],
    HEH: [(20, 1870, 'the Usungwa highlands and central Uhehe', '乌松瓜高地与乌赫赫中部', 0.1, 1870, *NF),
          (40, 1885, 'Uhehe with the conquests of Mkwawa', '乌赫赫连同姆夸瓦之征服', 0.15, 1885, *NF),
          (40, 1893, *SAME, 0.15, 1893, *NF)],
    SHA: [(4, 1770, 'the western Usambara mountains', '乌桑巴拉山西部', 0.05, 1770, *NF),
          (15, 1840, 'Usambara, Bonde and the coast below', '乌桑巴拉、邦代及其下之海岸', 0.2, 1840, *NF),
          (8, 1865, 'west Usambara in the civil war', '内战中之西乌桑巴拉', 0.12, 1865, *NF),
          (8, 1880, 'west Usambara without Bonde', '不含邦代之西乌桑巴拉', 0.12, 1880, *NF)],
    KIW: [(50, 1878, 'most of Ukimbu ("20,000 square miles", Shorter)', '乌金布之大部（肖特“两万平方英里”）', 0.05, 1878, *NF),
          (50, 1890, *SAME, 0.05, 1890, *NF)],
    JER: [(30, 1840, 'the lands raided west of Lake Malawi', '马拉维湖以西所袭掠之地', 0.03, 1840, *NF),
          (20, 1852, 'the main body between Ufipa and Mzimba', '菲帕与姆津巴之间之主体', 0.03, 1852, *NF),
          (25, 1870, 'the Mzimba plateau with the Tumbuka and Tonga lands', '姆津巴高原连同通布卡与汤加之地', 0.15, 1870, *NF),
          (25, 1898, *SAME, 0.15, 1898, *NF)],
    MAS: [(15, 1850, 'the lands raided north of the Zambezi and near Songea', '赞比西河以北与松盖阿附近所袭掠之地', 0.03, 1850, *NF),
          (10, 1870, 'Domwe and the Kirk Range', '多姆韦与柯克山脉', 0.05, 1870, *NF),
          (10, 1885, *SAME, 0.08, 1885, *NF),
          (8, 1893, 'the Mputa line\'s lands after the division', '分立后姆普塔一系之地', 0.08, 1893, *NF)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v, asrc=SRC[pid_]); OURS.add(sid)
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
ev('Muzura\'s conquest of Lundu', '穆祖拉征服伦杜', 'evt.invasion', 1622, 1622, [(MAR, 'party', '')],
   'Kalonga Muzura, with Portuguese help, defeated Lundu, the Maravi king of the Shire valley allied with the Zimba, and became the undisputed ruler of the region.',
   '卡隆加穆祖拉借葡萄牙人之助击败与津巴人结盟之希雷河谷马拉维王伦杜，成为该地区无可争议之统治者。', SRC[MAR], start_precision=YR, end_precision=YR)
ev('Death of Kalonga Muzura', '卡隆加穆祖拉之死', 'evt.succession', 1650, 1650, [(MAR, 'affected', PH_)],
   'Muzura, the Kalonga revered in the Portuguese records, died in the 1640s; the Kalongas after him are not known by name and year, and in the next century the Banda counsellors took the choice of his successors from Undi.',
   '葡萄牙记载所推崇之卡隆加穆祖拉卒于17世纪40年代；其后之卡隆加无可考之名与年，下一世纪班达氏族顾问自温迪手中夺得择立其继任者之权。', SRC[MAR], certainty=DP, start_precision=CA, end_precision=CA)
ev('Maseko Ngoni invasion of the Chewa lands', '马塞科恩戈尼入侵切瓦之地', 'evt.invasion', 1837, 1837, [(MAR, 'affected', PH_), (MAS, 'party', '')],
   'The Maseko Ngoni under Mputa crossed the Zambezi from Mozambique and raided the Chewa (around 1837), adding to the Yao slave raids that broke up the Kalonga\'s remaining authority.',
   '马塞科恩戈尼于姆普塔治下自莫桑比克渡赞比西河袭掠切瓦人（约1837年），与姚人掠奴共使卡隆加残余之权威瓦解。', X2(SRC[MAR], NGW), certainty=DP, start_precision=CA, end_precision=CA)
ev('Death of Kalonga Sosola', '卡隆加索索拉之死', 'evt.war', 1868, 1868, [(MAR, 'affected', EN_)],
   'War between the last Kalonga, Sosola, and his former Yao ally Mnanula ended with Sosola shot dead; Mnanula took the name Pemba, and the position of Kalonga ended (towards the end of the 1860s).',
   '末代卡隆加索索拉与其前姚人盟友姆纳努拉交战，索索拉中弹身死；姆纳努拉改名彭巴，卡隆加之位遂终（19世纪60年代末）。', SRC[MAR], certainty=DP, start_precision=CA, end_precision=CA)
ev('Gaza defeat of Shaka\'s army (1828)', '加扎击败沙卡之军（1828年）', 'evt.battle', 1828, 1828, [(GAZ, 'party', '')],
   'An army sent by Shaka under Dingane and Mhlangana against Soshangane, weakened by hunger and malaria, was driven off, most traditions placing the battle at Bileni; it confirmed Gaza\'s independence.',
   '沙卡遣丁冈与姆赫兰加纳率军攻索尚加内，饥饿与疟疾困之，为其所逐，多数传说定战于比莱尼；此役确立加扎之独立。', SRC[GAZ], start_precision=YR, end_precision=YR)
ev('Gaza sack of Lourenço Marques (1833)', '加扎劫掠洛伦索马贵斯（1833年）', 'evt.invasion', 1833, 1833, [(GAZ, 'party', ''), (POR, 'affected', '')],
   'Gaza warriors forced the Portuguese garrison of the fort at Lourenço Marques to flee to Shefina island (22–27 October 1833) and destroyed the fort (28 October); Inhambane fell the next year.',
   '加扎战士迫洛伦索马贵斯要塞之葡萄牙守军逃往谢菲纳岛（1833年10月22—27日），并毁其要塞（10月28日）；翌年伊尼扬巴内陷落。', SRC[GAZ], certainty=CT)
ev('Gaza sack of Sofala (1836)', '加扎劫掠索法拉（1836年）', 'evt.invasion', 1836, 1836, [(GAZ, 'party', PH_), (POR, 'affected', '')],
   'After driving out his rival Nxaba, who had ruled the Sofala hinterland since 1825, Soshangane\'s warriors attacked the Portuguese at Sofala (October 1836); the Gaza then held the lands to the Save and beyond.',
   '索尚加内逐其自1825年据索法拉腹地之对手恩沙巴后，其战士进攻索法拉之葡萄牙人（1836年10月）；此后加扎据有至萨韦河及其以北之地。', SRC[GAZ], start_precision=YR, end_precision=YR)
ev('Gaza war of succession (1858–1862)', '加扎继承之战（1858—1862年）', 'evt.succession', 1858, 1862, [(GAZ, 'affected', PH_)],
   'After Soshangane\'s death Mawewe drove out his brother Mzila, who returned with Portuguese and Boer help, won at Moamba and in the Maputo valley (November–December 1861) and drove Mawewe into Swaziland.',
   '索尚加内卒后，马韦韦逐其弟姆齐拉；后者借葡萄牙人与布尔人之助返回，于莫安巴与马普托河谷获胜（1861年11—12月），逐马韦韦入斯威士兰。', SRC[GAZ], start_precision=XA, end_precision=YR)
ev('Portuguese treaty with Mzila (1861)', '葡萄牙与姆齐拉之约（1861年）', 'evt.treaty', 1861, 1861, [(GAZ, 'party', ''), (POR, 'party', '')],
   'By a treaty signed at Lourenço Marques on 1 December 1861 Mzila was declared a Portuguese subject in return for arms; his warriors later raided Sofala and Inhambane regardless.',
   '依1861年12月1日于洛伦索马贵斯所签之约，姆齐拉以受械为条件被宣布为葡萄牙臣民；其战士其后仍袭掠索法拉与伊尼扬巴内。', SRC[GAZ], certainty=CT)
ev('Gungunhana\'s Act of Vassalage (1885)', '贡贡哈纳之附庸文书（1885年）', 'evt.treaty', 1885, 1885, [(GAZ, 'party', ''), (POR, 'party', '')],
   'Two envoys of Gungunhana signed in Lisbon (12 October 1885) a deed swearing vassalage to the King of Portugal, obedience to the governor-general and acceptance of a Portuguese agent at the court; the king later called it useless.',
   '贡贡哈纳之二使于里斯本签署文书（1885年10月12日），誓为葡萄牙国王之附庸，服从总督，并接受葡萄牙代理人驻宫廷；国王后斥之为无用。', X2(SRC[GAZ]), certainty=CT)
ev('Gungunhana\'s concession to the British South Africa Company', '贡贡哈纳授予英国南非公司之特许权', 'evt.treaty', 1890, 1890, [(GAZ, 'party', '')],
   'Gungunhana granted the British South Africa Company a mining and railway concession (October 1890) for a yearly subsidy and 1,000 rifles; the 1891 partition left Gaza in the Portuguese sphere.',
   '贡贡哈纳以年金与千支步枪为代价，向英国南非公司授予矿业与铁路特许权（1890年10月）；1891年之瓜分仍将加扎划入葡萄牙势力范围。', SRC[GAZ], certainty=CT)
ev('Battle of Coolela', '科奥莱拉之战', 'evt.battle', 1895, 1895, [(GAZ, 'party', ''), (POR, 'party', '')],
   'A Portuguese column defeated Gungunhana\'s army at Coolela near Manjacaze (7 November 1895) and burned the capital.',
   '葡萄牙纵队于曼雅卡泽附近之科奥莱拉击败贡贡哈纳之军（1895年11月7日），焚其都城。', SRC[GAZ], certainty=CT, wikidata='Q969625')
ev('Portuguese conquest of the Gaza Empire', '葡萄牙征服加扎帝国', 'evt.invasion', 1895, 1895, [(GAZ, 'affected', EN_), (POR, 'party', '')],
   'Mouzinho de Albuquerque captured Gungunhana at Chaimite (28 December 1895) and sent him into exile; the Portuguese declared the Gaza state extinguished, and his general Maguigana fought on until July 1897.',
   '穆津霍·德·阿尔布开克于沙伊米特俘贡贡哈纳（1895年12月28日）并将其流放；葡萄牙宣布加扎国已亡，其将马吉加纳抗战至1897年7月。', SRC[GAZ], certainty=CT, wikidata='Q133886445')
ev('Hehe conquest of Usangu (1875)', '赫赫征服乌桑古（1875年）', 'evt.invasion', 1875, 1875, [(HEH, 'party', '')],
   'Munyigumba attacked the Sangu, dethroned Merere II and drove him from his capital Utengule; Merere returned and repelled the Hehe in 1877 but never recovered Utengule while Munyigumba and Mkwawa lived.',
   '蒙伊贡巴攻桑古人，废梅雷雷二世并逐之出其都乌滕古莱；梅雷雷返回并于1877年击退赫赫人，然蒙伊贡巴与姆夸瓦在世时终未复乌滕古莱。', SRC[HEH], start_precision=YR, end_precision=YR)
ev('Battle of Usawila', '乌萨维拉之战', 'evt.succession', 1880, 1880, [(HEH, 'affected', '')],
   'Mkwawa rallied the Hehe chiefs and defeated the usurper Mwamubambe at Usawila, taking his father\'s place and moving to Kalenga.',
   '姆夸瓦聚赫赫诸首领于乌萨维拉击败篡位者姆瓦穆班贝，继其父位并迁至卡伦加。', SRC[HEH], start_precision=YR, end_precision=YR)
ev('Battle of Lugalo', '卢加洛之战', 'evt.battle', 1891, 1891, [(HEH, 'party', PH_), (GER, 'party', '')],
   'A Hehe force of several thousand under Mkwawa\'s brother Mpangile ambushed Zelewski\'s column at Lugalo (17 August 1891), killing Zelewski and about eighty per cent of his African troops.',
   '姆夸瓦之弟姆潘吉莱率数千赫赫人于卢加洛伏击泽列夫斯基之纵队（1891年8月17日），杀泽列夫斯基及其约八成非洲士兵。', X2(SRC[HEH]), certainty=CT)
ev('Storming of Kalenga', '攻陷卡伦加', 'evt.siege', 1894, 1894, [(HEH, 'affected', ''), (GER, 'party', '')],
   'Governor von Schele\'s expedition, with Tom Prince leading the assault, stormed Mkwawa\'s fortress at Kalenga (30 October 1894); Mkwawa escaped and the Germans withdrew to the coast.',
   '总督冯·舍勒之远征军由汤姆·普林斯率攻，攻陷姆夸瓦之卡伦加堡（1894年10月30日）；姆夸瓦脱走，德军撤回海岸。', SRC[HEH], certainty=CT)
ev('German partition of Uhehe', '德国瓜分乌赫赫', 'evt.partition', 1896, 1896, [(HEH, 'affected', EN_), (GER, 'party', '')],
   'Prince established a station at Iringa (September 1896) and divided Uhehe: the Sangu chief Merere was installed in the west (10 December) and Mkwawa\'s brother Mpangile in the east (24 December).',
   '普林斯设伊林加站（1896年9月），瓜分乌赫赫：西部立桑古首领梅雷雷（12月10日），东部立姆夸瓦之弟姆潘吉莱（12月24日）。', SRC[HEH], certainty=CT, start_precision=YR, end_precision=YR)
ev('Shambaa war of succession (1862–1869)', '尚巴阿继承之战（1862—1869年）', 'evt.succession', 1862, 1869, [(SHA, 'affected', PH_)],
   'After Kimweri ye Nyumbai\'s death his grandson Shekulwavu quarrelled with his uncle Semboja of Mazinde, who raised Taita warriors, burned Vugha and brought about Shekulwavu\'s death.',
   '基姆韦里·耶·纽姆拜卒后，其孙谢库卢瓦武与其叔马津德之森博贾交恶；后者募泰塔战士焚武加，致谢库卢瓦武身死。', SRC[SHA], start_precision=YR, end_precision=YR)
ev('Rebellion of Kiva', '基瓦起事', 'evt.revolt', 1869, 1869, [(SHA, 'affected', PH_)],
   'The Bondei rose against their Kilindi rulers after Shekulwavu\'s death and killed the Kilindi they found in east Usambara and Bonde; Bonde kept its independence.',
   '谢库卢瓦武卒后邦代人起而反抗基林迪统治者，杀其于东乌桑巴拉与邦代所获之基林迪人；邦代自此独立。', SRC[SHA], start_precision=YR, end_precision=YR)
ev('Abushiri revolt', '阿布希里起事', 'evt.revolt', 1888, 1889, [(SHA, 'party', ''), (GER, 'party', '')],
   'The coastal rising led by Abushiri against the German East Africa Company (1888–1889); Semboja of Mazinde sided with it and seized the loads of Meyer and Baumann, then kept out of the war after its defeat.',
   '阿布希里领导之沿海起事，反抗德国东非公司（1888—1889年）；马津德之森博贾附之，扣迈尔与鲍曼之货，其败后则避战。', SRC[SHA], wikidata='Q481590', start_precision=YR, end_precision=YR)
ev('Execution of Mputa at Mazinde', '姆普塔于马津德被处决', 'evt.annexation', 1895, 1895, [(SHA, 'affected', EN_), (GER, 'party', '')],
   'After Semboja\'s death (March 1895) the Germans confiscated his arms and hanged King Mputa at Mazinde before the Kilindi chiefs (30 April 1895), then installed Kinyashi of the east Usambara line.',
   '森博贾卒（1895年3月）后，德国人收其军械，于基林迪诸首领前在马津德绞死国王姆普塔（1895年4月30日），继立东乌桑巴拉一系之基尼亚希。', SRC[SHA], certainty=CT)
ev('Nyungu ya Mawe\'s conquest of Ukimbu', '纽古·亚·马韦征服乌金布', 'evt.invasion', 1871, 1880, [(KIW, 'party', ST_)],
   'From his seizure of Kiwele (1871) Nyungu\'s ruga-ruga conquered most of the Kimbu chiefdoms and part of southern Unyamwezi, placing them under his vatwale governors.',
   '自夺基韦莱（1871年）起，纽古之鲁加鲁加征服金布诸酋邦之大部与乌尼亚姆韦齐南部一部，置于其瓦特瓦莱长官之下。', SRC[KIW], certainty=DP, start_precision=YR, end_precision=CA)
ev('German overthrow of Kiwele', '德国推翻基韦莱', 'evt.invasion', 1895, 1895, [(KIW, 'affected', EN_), (GER, 'party', '')],
   'German forces dismantled the hegemony of Nyungu\'s successors over Ukimbu (1895), leaving the Kimbu chiefdoms separate under German rule.',
   '德军瓦解纽古继任者对乌金布之霸权（1895年），金布诸酋邦于德国统治下各自分立。', SRC[KIW], start_precision=YR, end_precision=YR)
ev('Zwangendaba\'s crossing of the Zambezi', '兹万根达巴渡赞比西河', 'evt.invasion', 1835, 1835, [(JER, 'party', ST_)],
   'Zwangendaba\'s Ngoni crossed the Zambezi (1835, dated in tradition by a solar eclipse), leaving a party under Nyamazana on the Zimbabwean plateau.',
   '兹万根达巴之恩戈尼人渡赞比西河（1835年，传说以日食定其年），留尼亚马扎纳一部于津巴布韦高原。', SRC[JER], start_precision=YR, end_precision=YR)
ev('Jere Ngoni succession war', '杰雷恩戈尼继承之战', 'evt.succession', 1848, 1857, [(JER, 'affected', PH_)],
   'After Zwangendaba\'s death the Jere split in a civil war over the succession: Mpezeni, the Gwangwara and the Tuta went their own ways and the regents brought the main body to Mzimba, where M\'mbelwa was installed (1857).',
   '兹万根达巴卒后杰雷人因继承内战而分裂：姆佩泽尼、瓜恩瓜拉与图塔各行其道，摄政率主体至姆津巴，于彼立姆姆贝尔瓦（1857年）。', SRC[JER], certainty=DP, start_precision=CA, end_precision=YR)
ev('Death of M\'mbelwa I and the regency of Mwamba', '姆姆贝尔瓦一世之死与姆万巴摄政', 'evt.succession', 1891, 1891, [(JER, 'affected', PH_)],
   'M\'mbelwa I died in 1891 and Mwamba ruled as regent until Cimtunga\'s accession (1896); the Tumbuka rose against the Ngoni in the same year.',
   '姆姆贝尔瓦一世于1891年卒，姆万巴摄政至齐姆通加即位（1896年）；同年通布卡人起而反抗恩戈尼人。', SRC[JER], start_precision=YR, end_precision=YR)
ev('Northern Ngoni acceptance of British administration', '北恩戈尼接受英国管理', 'evt.annexation', 1904, 1904, [(JER, 'affected', EN_), (UK, 'party', '')],
   'The Northern Ngoni of Mzimba, the last people of the protectorate outside its administration, accepted British rule in 1904 under an arrangement negotiated with Sharpe.',
   '姆津巴之北恩戈尼为保护地内最后处于其管理之外者，于1904年依与夏普商定之安排接受英国统治。', SRC[JER], start_precision=YR, end_precision=YR)
ev('Gwangwara defeat of the Maseko Ngoni', '瓜恩瓜拉击败马塞科恩戈尼', 'evt.battle', 1860, 1860, [(MAS, 'affected', PH_)],
   'The Gwangwara Ngoni under Zulu Gama, moving east from Ufipa to Songea, defeated the Maseko (around 1860), who withdrew south and settled in the Kirk Range above the Shire under the regent Cidiaonga.',
   '祖鲁·加马所率之瓜恩瓜拉恩戈尼自菲帕东迁松盖阿，击败马塞科人（约1860年）；后者南撤，于摄政齐迪奥恩加治下定居希雷河上方之柯克山脉。', SRC[MAS], certainty=DP, start_precision=CA, end_precision=CA)
ev('Division of the Maseko Ngoni', '马塞科恩戈尼之分立', 'evt.succession', 1879, 1879, [(MAS, 'affected', '')],
   'After Cidiaonga\'s regency the Maseko divided between the line of Mputa under Cikusi and the line of Cidiaonga under Cifisi (1879).',
   '齐迪奥恩加摄政之后，马塞科人分为齐库西所领之姆普塔一系与齐菲西所领之齐迪奥恩加一系（1879年）。', SRC[MAS], start_precision=YR, end_precision=YR)
ev('Death of Gomani I', '戈马尼一世之死', 'evt.invasion', 1896, 1896, [(MAS, 'affected', EN_), (UK, 'party', '')],
   'Forces of the British Central Africa Protectorate attacked Gomani I, who had resisted its authority, and shot him (27 October 1896); a regent ruled his people under the protectorate.',
   '英属中非保护地之军攻抗拒其权威之戈马尼一世并将其射杀（1896年10月27日）；其民由摄政于保护地下治理。', SRC[MAS], certainty=CT)

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests of C020, C047, C049, C052, C059, C060, C061 and the record of C048 (D3 a, D6 a, D7 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.east_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S329)', reason_zh=rzh + '（S329）'))
X('Urambo under Mirambo (1871–1884)', '米兰博治下之乌兰博（1871—1884年）', 1871, 1884, YR, YR, 'filter', KIW, X2(W, TZW, KWX),
  'Below F3 under R2 a (S322 C052; S329 D3 a). Mirambo, ntemi of Urambo from 1860, built with his ruga-ruga a hegemony over many Nyamwezi chiefdoms '
  'from 1871, chiefdoms that joined him keeping their rulers while paying tribute, and fought Unyanyembe and the Arabs of Tabora to his death '
  '(December 1884); "this \'empire\' broke up shortly after his death". Thirteen years of hold over other chiefdoms is below "about 25"; Urambo '
  'itself under Panda Caro and Katumagoto (1884–1898) held no others',
  '依R2 a不符F3（S322 C052；S329 D3 a）。米兰博自1860年为乌兰博之恩泰米，1871年起以其鲁加鲁加建立对诸多尼亚姆韦齐酋邦之霸权，归附之酋邦纳贡而保留其统治者，与乌尼安延贝及塔波拉之阿拉伯人交战'
  '至卒（1884年12月）；“此‘帝国’于其卒后不久瓦解”。据有他酋邦十三年，不及“约25年”；潘达·卡罗与卡图马戈托治下之乌兰博（1884—1898年）未据他国')
X('Kingdom of Unyanyembe (c. 1727–1893)', '乌尼安延贝王国（约1727—1893年）', 1727, 1893, CA, YR, 'filter', KIW, X2(W, TZW, KWX),
  'Below F3 under R2 a (S322 C052; S329 D3 a). The Nyamwezi kingdom of Tabora, "perhaps the most powerful" of the Nyamwezi chiefdoms through the '
  'Arab trading town and its ties with Zanzibar (Fundikira, Mnywasela, Mkasiwa, Isike), but no source read shows it holding other chiefdoms as '
  'dependants for about 25 years: its wars were succession struggles backed by the traders and the war with Mirambo (1871–1884). Isike died '
  'fighting the Germans (11 January 1893)',
  '依R2 a不符F3（S322 C052；S329 D3 a）。塔波拉之尼亚姆韦齐王国，凭阿拉伯商镇及其与桑给巴尔之联系为诸尼亚姆韦齐酋邦中“或为最强者”（丰迪基拉、姆尼瓦塞拉、姆卡西瓦、伊西克），然所读资料未见其以他'
  '酋邦为附庸约25年：其战事为商人所支持之继承之争及与米兰博之战（1871—1884年）。伊西克抗德而死（1893年1月11日）')
X('Usangu under the Merere (c. 1834–1893)', '梅雷雷治下之乌桑古（约1834—1893年）', 1834, 1893, CA, YR, 'filter', HEH, X2(W, TZW, HHX),
  'Below F3 under R2 a (S322 C052; S329 D3 a). The Sangu, organised as a military force in the 1830s on the Ngoni model, raided the southern '
  'highlands under Merere I and II, but no source read shows them holding other chiefdoms as dependants for about 25 years; the Hehe drove '
  'Merere from Utengule (1875) and the Germans restored Merere III there (1896)',
  '依R2 a不符F3（S322 C052；S329 D3 a）。桑古人于19世纪30年代仿恩戈尼组成军事力量，于梅雷雷一世与二世治下袭掠南部高地，然所读资料未见其以他酋邦为附庸约25年；赫赫人逐梅雷雷出乌滕古莱'
  '（1875年），德国人于彼复立梅雷雷三世（1896年）')
X('Chagga and Pare kingdoms (c. 1700–1900)', '查加与帕雷诸王国（约1700—1900年）', 1700, 1900, CA, CA, 'filter', SHA, X2(W, TZW, KWX),
  'Below F3 under R2 a (S322 C047; S329 D7 a): the some thirty Chagga mangi-ates of Kilimanjaro (Machame, Kibosho, Kilema, Kirua, Marangu, Mamba, '
  'Moshi, Mwika and the others) and the Pare states (Ugweno and its offshoot Usangi, Mbaga, Suji). Rindi of Moshi (1860–1891, with an '
  'interruption) and Sina of Kibosho (c. 1872–1897) won wide influence by trade, alliances and raids, but neither held other mangi-ates as '
  'dependants for about 25 years in the sources read; Ugweno\'s paramountcy over North Pare split in the late 18th century',
  '依R2 a不符F3（S322 C047；S329 D7 a）：乞力马扎罗山约三十个查加曼吉国（马切梅、基博肖、基莱马、基鲁阿、马朗古、曼巴、莫希、姆维卡等）与帕雷诸国（乌圭诺及其分支乌桑吉、姆巴加、苏吉）。'
  '莫希之林迪（1860—1891年，中有间断）与基博肖之西纳（约1872—1897年）以贸易、结盟与袭掠扩张影响，然所读资料未见其以他曼吉国为附庸约25年；乌圭诺对北帕雷之最高权于18世纪末分裂')
X('Other chiefdoms of the Tanzanian interior (c. 1700–1900)', '坦桑尼亚内陆其他酋邦（约1700—1900年）', 1700, 1900, CA, CA, 'filter', KIW, X2(W, TZW, KWX),
  'Below F3 under R2 a (S322 C048; S329 D7 a): the "over 150" Nyamwezi chiefdoms, the Sukuma, Kimbu, Gogo, Bena, Fipa (Nkansi and Lyangalile), '
  'Nyiha, Safwa and Luguru chiefdoms, each under its own ntemi or mwene; those held by Mirambo, Nyungu or the Hehe were dependants, not holders',
  '依R2 a不符F3（S322 C048；S329 D7 a）：“逾150个”尼亚姆韦齐酋邦，苏库马、金布、戈戈、贝纳、菲帕（恩坎西与利扬加利莱）、尼哈、萨夫瓦与卢古鲁诸酋邦，各有其恩泰米或姆韦内；为米兰博、纽古或'
  '赫赫所据者为附庸，非据他国者')
X('Maravi successor kingdoms (Lundu, Undi, Kaphiti, Mwase, Mkanda, Kanyenda; c. 1600–1890)', '马拉维继承诸王国（伦杜、温迪、卡皮提、姆瓦塞、姆坎达、坎延达；约1600—1890年）', 1600, 1890, CA, CA,
  'i4', MAR, X2(W, MRW, WMW),
  'Tested on I1 and I4 (S322 C020; S329 D7 a). Lundu on the lower Shire (allied with the Zimba in the 1590s, defeated by Muzura in 1622, the last '
  'Lundu killed by Kololo chiefs in 1864) and Undi at Mano (who chose the Kalongas until the 18th century) are named in Portuguese records, but '
  'only by their positional titles: in the sources read no record of their time names two successive holders, and neither has a dated list in '
  'enwiki or WorldStatesmen. Kaphiti, Mwase, Mkanda and Kanyenda were tributary polities of the Kalonga known from tradition. The Chewa '
  'paramountcy of Undi in Zambia (Kulamba) and the lower Shire belong to G16 and B11 for the colonial period',
  '依I1与I4检验（S322 C020；S329 D7 a）。希雷河下游之伦杜（16世纪90年代与津巴人结盟，1622年败于穆祖拉，末代伦杜于1864年为科洛洛首领所杀）与马诺之温迪（至18世纪择立卡隆加）见于葡萄牙记载，'
  '然仅以其承袭之号：所读资料中无同时代记载载其两位相继之持号者，二者于英文维基与WorldStatesmen皆无有年代之王表。卡皮提、姆瓦塞、姆坎达与坎延达为卡隆加之纳贡政体，见于传说。赞比亚温迪之切瓦'
  '最高首领（库兰巴）与希雷河下游之殖民时期属G16与B11')
X('Tumbuka kingdoms (M\'nyanjagha and the Chikulamayembe; c. 1400–1870s)', '通布卡诸王国（姆尼扬贾加与奇库拉马耶姆贝；约1400—19世纪70年代）', 1400, 1875, CE, CA, 'i4', JER, X2(W, MWW, WMW),
  'Tested on I4 (S322 C020; S329 D7 a). The M\'nyanjagha kingdom is tradition only; the Chikulamayembe dynasty of the Balowoka traders at Bolero '
  '(from c. 1805; Mlowoka c. 1795 in WorldStatesmen) ruled the Nkhamanga plain until the Jere Ngoni conquest (by the 1870s). No contemporary '
  'record before the conquest names its rulers: WorldStatesmen dates none before Mkuwayira (to 1855), the first records are the missionaries\' '
  'after the conquest, and the colonial revival of 1907 rested on a manuscript that "exaggerated the precolonial kingdom\'s extent"',
  '依I4检验（S322 C020；S329 D7 a）。姆尼扬贾加王国仅见于传说；波莱罗之巴洛沃卡商人所建之奇库拉马耶姆贝王朝（约1805年起；WorldStatesmen作约1795年姆洛沃卡）统治恩卡曼加平原，至杰雷恩戈尼'
  '征服（19世纪70年代前）。征服前无同时代记载载其统治者：WorldStatesmen于姆库瓦伊拉（至1855年）以前无年代，最早记载为征服后传教士之记载，1907年之殖民复立依据一份“夸大前殖民王国疆域”之手稿')
X('Mlozi\'s sultanate at Karonga (1879–1895)', '卡龙加之姆洛齐苏丹国（1879—1895年）', 1879, 1895, YR, YR, 'i4', JER, X2(W, MWW),
  'Tested on I1–I4 (S322 C059; S329 D7 a). Mlozi bin Kazbadema, agent of the Swahili ivory traders of the Luangwa, built stockades near Karonga '
  '(1879), called himself sultan, fought the African Lakes Company and the Ngonde (the Karonga War, 1887–1889) and was executed by the protectorate '
  '(1895). One ruler in records of his time before the end, as Wanga (X1448) and Witu (X1439)',
  '依I1—I4检验（S322 C059；S329 D7 a）。卢安瓜之斯瓦希里象牙商人之代理人姆洛齐·本·卡兹巴德马于卡龙加附近筑寨（1879年），自称苏丹，与非洲湖泊公司及恩贡德人交战（卡龙加战争，1887—1889年），'
  '为保护地处决（1895年）。终止前仅一位见于同时代记载之统治者，如万加（X1448）与维图（X1439）')
X('Gouveia\'s lordship of Gorongosa and Manica (c. 1863–1892)', '古韦亚之戈龙戈萨与马尼卡领地（约1863—1892年）', 1863, 1892, CA, YR, 'i4', GAZ, X2(W, ZMW),
  'Tested on I1 and I4 (S322 C060; S329 D7 a). Manuel António de Sousa (Gouveia), a Goan settler, built a lordship of aringas and elephant-hunter '
  'armies in Gorongosa after Soshangane\'s death, became chief captain of Manica and Quiteve for Portugal (1863) and lord of Manica (c. 1874), '
  'married into the Barue royal house and was killed reconquering Barue (1892). He held a Portuguese commission and served its campaigns (I1), '
  'and his lordship had one ruler before its end (I4), as Mlozi',
  '依I1与I4检验（S322 C060；S329 D7 a）。果阿移民曼努埃尔·安东尼奥·德·索萨（古韦亚）于索尚加内卒后在戈龙戈萨以寨堡与猎象人军队建立领地，为葡萄牙任马尼卡与基特韦首席长官（1863年），'
  '约1874年为马尼卡领主，与巴鲁埃王室联姻，于重征巴鲁埃时被杀（1892年）。其受葡萄牙委任并为其征战（I1），其领地终止前仅一位统治者（I4），如姆洛齐')
X('Zambezi prazo states (the da Cruz of Massangano, the Pereira of Makanga, the Vas dos Anjos of Massingire; c. 1840–1902)', '赞比西普拉佐诸国（马桑加诺之达克鲁斯、马坎加之佩雷拉、马辛吉雷之瓦斯·多斯·安若斯；约1840—1902年）',
  1840, 1902, CA, YR, 'defer', GAZ, X2(W, ZMW, ZMX),
  'Tested (S322 C060; S329 D7 a), not decided: the Afro-Goan families of the middle and lower Zambezi formed "in effect small independent states, '
  'giving at best token allegiance to the Portuguese crown"; the da Cruz (Bonga) destroyed the expeditions of 1867–1869 and held Massangano '
  'until 1888, Makanga became "the anti-Portuguese Macanga Kingdom" under Choutama and Chissaka, and Massingire was annexed after its chief\'s '
  'deposition (1882). Whether their Portuguese titles and leases were investiture (I1, V1) and who ruled when cannot be settled from the sources '
  'read (no article or dated list in enwiki or WorldStatesmen). To be decided in G16 with the Shona kingdoms of the Mutapa world (Barue, Teve, '
  'Manyika), whose wars with these houses are in the same studies (Newitt, Isaacman)',
  '已检验（S322 C060；S329 D7 a），未决：赞比西河中下游之非裔果阿家族形成“事实上之独立小国，对葡萄牙王室至多仅表面效忠”；达克鲁斯家族（邦加）歼灭1867—1869年诸远征军，据马桑加诺至1888年，马坎加'
  '于绍塔马与奇萨卡治下成为“反葡之马坎加王国”，马辛吉雷于其首领被废后被吞并（1882年）。其葡萄牙头衔与租约是否为册封（I1、V1）及何人何时在位，所读资料无法确定（英文维基与WorldStatesmen无条目'
  '或有年代之王表）。待G16与穆塔帕世界之绍纳诸国（巴鲁埃、特韦、马尼卡）一并决定，其与此诸家族之战见于同一研究（纽伊特、艾萨克曼）')
X('Lake Malawi states (the Jumbes of Nkhotakota; the Yao chiefs Mataka, Makanjira and Mponda; the Kololo chiefs of the Shire; c. 1840–1899)',
  '马拉维湖诸国（恩科塔科塔之琼贝；姚族首领马塔卡、马坎吉拉与蓬达；希雷河之科洛洛首领；约1840—1899年）', 1840, 1899, CA, YR, 'defer', JER, X2(W, MWW),
  'Tested (S322 C059; S329 D7 a), not decided: the Jumbes ruled Nkhotakota from about 1840 through Chewa chiefs, as Sultan of Marimba with '
  'allegiance to Zanzibar, until Johnston attacked the last Jumbe (1894); the Yao chiefs raided the Chewa and fought the protectorate (1891–1896); '
  'Livingstone\'s Kololo made themselves chiefs in the lower Shire (from 1864). The sources read give no dated list of any of these lines (no '
  'WorldStatesmen entry; enwiki names only the first Jumbe), so neither I4 nor F1 (whether the Yao chiefdoms form a system) can be settled. To be '
  'decided at the Stage 3 close (deferred records, V40), with Johnston\'s and the missionaries\' records',
  '已检验（S322 C059；S329 D7 a），未决：琼贝约自1840年起经切瓦首领统治恩科塔科塔，以效忠桑给巴尔之马林巴苏丹自居，至约翰斯顿进攻末代琼贝（1894年）；姚族首领袭掠切瓦人并与保护地交战（1891—'
  '1896年）；利文斯敦之科洛洛人于希雷河下游自立为首领（1864年起）。所读资料无其任一系有年代之王表（WorldStatesmen无条目；英文维基仅载首位琼贝），故I4与F1（姚族酋邦是否成体系）皆无法确定。'
  '待第三阶段收尾时（暂缓记录，V40）依约翰斯顿与传教士之记载决定')
X('Gwangwara (Songea) Ngoni kingdoms of Njelu and Mshope (c. 1858–1897)', '瓜恩瓜拉（松盖阿）恩戈尼之恩杰卢与姆肖佩王国（约1858—1897年）', 1858, 1897, CA, YR, 'defer', JER, X2(W, NGW, NGX),
  'Tested (S322 C061; S329 D6 a), not decided: Zwangendaba\'s lieutenants Zulu Gama and Mbonani Tawete led the Gwangwara east to Songea, drove '
  'out the Maseko (c. 1860) and formed two kingdoms, Njelu and Mshope, each under its own nkosi (Mharule of Njelu died 1889; Chabruma of Mshope led '
  'the Maji Maji rising there). They pass I1 tested singly, but the sources read give no dated list (no article in enwiki, no WorldStatesmen '
  'entry), so I4 and the start cannot be settled. To be decided at the Stage 3 close (deferred records, V40), with Gulliver, Ebner and Redmond',
  '已检验（S322 C061；S329 D6 a），未决：兹万根达巴之部将祖鲁·加马与姆博纳尼·塔韦特率瓜恩瓜拉东至松盖阿，逐马塞科人（约1860年），成恩杰卢与姆肖佩二国，各有其恩科西（恩杰卢之姆哈鲁莱1889年卒；'
  '姆肖佩之查布鲁马领导当地之马及马及起义）。单独检验符合I1，然所读资料无有年代之王表（英文维基无条目，WorldStatesmen无记载），故I4与起始无法确定。待第三阶段收尾时（暂缓记录，V40）依格利弗、'
  '埃布纳与雷德蒙德决定')
X('Tembe (Mabudu-Tembe) kingdom of Delagoa Bay (c. 1692–1895)', '德拉瓜湾之滕贝（马布杜—滕贝）王国（约1692—1895年）', 1692, 1895, CA, YR, 'defer', GAZ, X2(W, ZMW),
  'Tested (S322 C049; S329 D7 a), not decided here: the Tembe and their Mabudu branch ruled from Delagoa Bay to Lake St Lucia, tributary to the '
  'Gaza at times (tribute is no failure), and their later kings (Makasana, Noziyingile, the regent Zambili, Ngwanase) are in records of their '
  'time; enwiki\'s list is dated in 18-year steps before 1800. The kingdom lay on both sides of the boundary of 1875 and its later capitals and '
  'treaties (Zambili\'s with Britain, the annexation of Amatongaland in 1895) are in Maputaland. To be decided in G16 with the Tsonga lands of '
  'KwaZulu-Natal that S322 handed there, where WorldStatesmen\'s South African pages and the Natal records are read',
  '已检验（S322 C049；S329 D7 a），此处未决：滕贝人及其马布杜支自德拉瓜湾统治至圣卢西亚湖，时向加扎纳贡（纳贡不构成不符），其后期诸王（马卡萨纳、诺齐因吉莱、摄政赞比利、恩瓦纳塞）见于同时代记载；'
  '英文维基王表于1800年以前以18年为一代推算。该王国跨1875年之分界两侧，其后期都城与条约（赞比利与英国之约，1895年并阿马通加兰）在马普塔兰。待G16与S322移交彼处之夸祖鲁—纳塔尔聪加之地一并决定，'
  '彼时读WorldStatesmen南非诸页与纳塔尔记载')

# ------------------------------------------------------------------ 10. relations: none new

# ------------------------------------------------------------------ 11. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='British Central Africa Protectorate and Nyasaland (1891–1964)', name_zh='英属中非保护地与尼亚萨兰（1891—1964年）',
    type='protectorate', start=1891, end=1964, start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='MWI',
    wikidata='Q1649306', certainty=CT, source=X2(W, ADW),
    note_en='W10 (S329): the British protectorate proclaimed over the Shire Highlands (1889) and ratified in May 1891 (British Central Africa '
            'Protectorate), renamed Nyasaland (1907), part of the Federation of Rhodesia and Nyasaland (1953–1963), to independence as Malawi (6 July '
            '1964). Johnston\'s forces fought the Yao chiefs and Mlozi (1891–1896) and killed Gomani I (1896); the Jere Ngoni accepted its '
            'administration in 1904. The Maseko (to 1896) and Jere (to 1904) Ngoni kingdoms end in it.',
    note_zh='W10（S329）：英国保护地，1889年对希雷高地宣布，1891年5月批准（英属中非保护地），1907年改称尼亚萨兰，1953—1963年属罗得西亚与尼亚萨兰联邦，至以马拉维之名独立（1964年7月6日）。'
            '约翰斯顿之军与姚族首领及姆洛齐交战（1891—1896年），杀戈马尼一世（1896年）；杰雷恩戈尼于1904年接受其管理。马塞科（至1896年）与杰雷（至1904年）恩戈尼王国终于其中。'))
AD.append(d.add_administration(name_en='Tanganyika Territory (1916–1961)', name_zh='坦噶尼喀领地（1916—1961年）',
    type='mandate', start=1916, end=1961, start_precision=YR, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='TZA',
    wikidata='Q158725', certainty=CT, source=X2(W, ADW),
    note_en='W10 (S329): the British military occupation of German East Africa (from 1916), the League of Nations mandate (20 July 1922; the name '
            'from 1920) and the United Nations trust territory (from 1946), to independence (9 December 1961); the chiefs ruled as native '
            'authorities from 1926. German East Africa before it is A0751; independent Tanganyika is P01179.',
    note_zh='W10（S329）：英国对德属东非之军事占领（1916年起），国际联盟委任统治（1922年7月20日；1920年起用此名）与联合国托管领土（1946年起），至独立（1961年12月9日）；1926年起诸首领'
            '为土著当局。此前之德属东非为A0751；独立之坦噶尼喀为P01179。'))
AD.append(d.add_administration(name_en='Mozambique Company territory of Manica and Sofala (1891–1942)', name_zh='莫桑比克公司之马尼卡与索法拉领地（1891—1942年）',
    type='colony', start=1891, end=1942, start_precision=XA, end_precision=XA, admin_polity_ids=f'{POR};P01059', native_polity_id='', present_day_codes='MOZ',
    wikidata='Q1121236', certainty=CT, source=X2(W, ADW),
    note_en='W10 (S329): the Companhia de Moçambique, a chartered company confirmed by royal decree (31 July 1891) with full administrative and '
            'economic jurisdiction over Manica and Sofala, capital Beira, until its charter ended (18 July 1942). It lay within Portuguese '
            'Mozambique (A0747); the lands of the Gaza Empire north of the Save and Gouveia\'s former lordship came under it.',
    note_zh='W10（S329）：莫桑比克公司，经王室法令确认（1891年7月31日）之特许公司，对马尼卡与索法拉拥有全部行政与经济管辖权，都于贝拉，至其特许状终止（1942年7月18日）。位于葡属莫桑比克'
            '（A0747）之内；萨韦河以北之加扎帝国旧地与古韦亚之旧领地归其管辖。'))
AD.append(d.add_administration(name_en='Niassa Company territories of Cabo Delgado and Niassa (1894–1929)', name_zh='尼亚萨公司之德尔加杜角与尼亚萨领地（1894—1929年）',
    type='colony', start=1894, end=1929, start_precision=XA, end_precision=XA, admin_polity_ids=f'{POR};P01059', native_polity_id='', present_day_codes='MOZ',
    wikidata='Q429312', certainty=CT, source=X2(W, ADW),
    note_en='W10 (S329): the Companhia do Niassa, confirmed by royal decree (9 March 1893), which took over the administration of Cabo Delgado and '
            'Niassa (October 1894), with headquarters at Ibo and then Porto Amélia, until its charter was revoked (27 October 1929). It lay within '
            'Portuguese Mozambique (A0747); the Yao chiefs east of Lake Malawi fell under it.',
    note_zh='W10（S329）：尼亚萨公司，经王室法令确认（1893年3月9日），接管德尔加杜角与尼亚萨之行政（1894年10月），驻伊博，后驻阿梅利亚港，至其特许状被撤销（1929年10月27日）。位于葡属'
            '莫桑比克（A0747）之内；马拉维湖以东之姚族首领归其管辖。'))

# ------------------------------------------------------------------ 12. flags (§7c): none attested (see s329_flag_check.py)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TRAD = L('oral tradition only.', '仅有口述传说。')
IRON = g('C', 'Ironworking and hoe farming.', '冶铁与锄耕。')
SPIRIT = g('C', 'Ancestor cults and rain shrines.', '祖先崇拜与祈雨神祠。')
CATTLE = g('C', 'Cattle raiding and tribute in kind.', '掠牛与实物贡赋。')
REGIM = g('B', 'Age-regiments on the Zulu model.', '仿祖鲁之年龄军团。')
RAIDS = g('D', 'Raids, captives and slaving.', '袭掠、掳人与掠奴。')
CHIEFS = g('C', 'King with appointed and subject chiefs.', '国王与委任及臣服之首领。')
RT = {
  MAR: [CC(g('B', 'Ivory, iron tools and cloth traded to the Zambezi.', '象牙、铁器与布匹销往赞比西河。'), g('B', 'Conquered Lundu; alliance and war with the Portuguese.', '征服伦杜；与葡萄牙人或盟或战。'),
           g('C', 'Mlira cult of the Kalongas; Makewana\'s shrine.', '卡隆加之姆利拉崇拜；马凯瓦纳神祠。'), IRON, g('B', 'Kalonga over tributary polities of his kin.', '卡隆加统辖其亲属之纳贡政体。'), ORDY),
        CC(g('C', 'Ivory tribute and iron trade; later direct sales by chiefs.', '象牙贡赋与铁器贸易；后诸首领直接出售。'), g('D', 'Breakaways and succession wars.', '离析与继承之战。'), SPIRIT, IRON,
           g('D', 'Succession broke down; capital abandoned.', '继承制度瓦解；都城被弃。'), ORDY),
        CC(g('D', 'Slave raids devastated Chewa villages.', '掠奴摧残切瓦村落。'), g('D', 'Unable to stop Yao and Ngoni raids.', '无力阻止姚人与恩戈尼之袭掠。'), SPIRIT, IRON,
           g('D', 'Title seized by force; last Kalonga killed.', '武力夺号；末代卡隆加被杀。'), RAIDS)],
  GAZ: [CC(CATTLE, g('A', 'Defeated Shaka\'s army; sacked three Portuguese posts.', '败沙卡之军；劫掠葡萄牙三站。'), TRAD, IRON, g('C', 'Nkosi with regiments over conquered chiefs.', '恩科西以军团治被征服首领。'), RAIDS),
        CC(g('C', 'Tribute from Portuguese posts and subject chiefs.', '向葡萄牙诸站与臣服首领收贡。'), g('B', 'Regiments held the land from the Nkomati to the Save.', '军团据有恩科马蒂河至萨韦河。'), SPIRIT, IRON,
           g('B', 'Conquered youths drafted into Nguni regiments.', '被征服青年编入恩古尼军团。'), g('D', 'Forced assimilation; slave trading.', '强制同化；奴隶贸易。')),
        CC(CATTLE, g('D', 'Civil war between Mawewe and Mzila.', '马韦韦与姆齐拉之内战。'), SPIRIT, IRON, g('D', 'Succession war with foreign help.', '借外援之继承战争。'), RAIDS),
        CC(g('C', 'Ivory and tribute; raids on Sofala and Inhambane.', '象牙与贡赋；袭掠索法拉与伊尼扬巴内。'), g('B', 'Largest extent from the Limpopo to the Zambezi.', '疆域最广，自林波波河至赞比西河。'), SPIRIT, IRON,
           g('B', 'Mzila\'s tours kept control of the provinces.', '姆齐拉巡行以控诸省。'), RAIDS),
        CC(g('C', 'Migrant labour to the mines; concessions sold.', '向矿区输出劳工；出售特许权。'), g('C', 'Played powers off; defeated at Coolela.', '周旋列强；败于科奥莱拉。'), SPIRIT,
           g('C', 'Rifles from the BSAC concession.', '自英国南非公司特许所得步枪。'), g('B', 'Diplomacy with Portugal and Britain.', '与葡萄牙及英国周旋。'), g('D', 'Revolts of subject peoples; famine.', '臣属民族起事；饥荒。'))],
  HEH: [CC(CATTLE, g('B', 'Unified Uhehe by conquest; drove out the Sangu.', '以征服统一乌赫赫；逐桑古人。'), TRAD, IRON, g('C', 'Unification by conquest and marriage.', '以征服与联姻统一。'), RAIDS),
        CC(CATTLE, g('A', 'Regiments raided from Ugogo to the Rufiji.', '军团袭掠自乌戈戈至鲁菲吉河。'), SPIRIT, IRON, g('B', 'Mkwawa centralised rule at Kalenga.', '姆夸瓦集权于卡伦加。'), RAIDS),
        CC(g('D', 'War devastated Uhehe.', '战争摧残乌赫赫。'), g('A', 'Destroyed a German column at Lugalo.', '于卢加洛歼灭德国纵队。'), SPIRIT,
           g('C', 'Walled fortress at Kalenga.', '卡伦加之城墙要塞。'), g('C', 'Mkwawa held the chiefs in war.', '姆夸瓦于战中统摄诸首领。'), g('D', 'Scorched earth and famine.', '焦土与饥荒。'))],
  SHA: [CC(g('C', 'Banana gardens and irrigation in the mountains.', '山中香蕉园与灌溉。'), g('C', 'Conquered the Hea and the Bondei.', '征服赫阿人与邦代人。'), TRAD, IRON,
           g('C', 'King\'s alliances with the lineages.', '国王与诸世系之联盟。'), ORDY),
        CC(g('B', 'Tribute from the coast and the caravan trade.', '沿海贡赋与商队贸易。'), g('C', 'Held Usambara, Bonde and the coast.', '据有乌桑巴拉、邦代与海岸。'),
           g('C', 'Rain magic and royal judicial powers.', '祈雨术与王室司法权。'), IRON, g('B', 'Sons installed over the chiefdoms.', '以诸子治诸酋邦。'), ORDY),
        CC(g('C', 'Trade shifted to the plains.', '贸易移至平原。'), g('D', 'Civil war; Vugha burned.', '内战；武加被焚。'), SPIRIT, IRON, g('D', 'Kingdom split between rival kin.', '王国为敌对族人所分。'), RAIDS),
        CC(g('C', 'Slave and ivory trade through Pangani.', '经潘加尼之奴隶与象牙贸易。'), g('C', 'Semboja\'s guns; Bonde lost.', '森博贾之枪；失邦代。'), SPIRIT,
           g('C', 'Firearms acquired at Mazinde.', '于马津德获取火器。'), g('D', 'Kings made and unmade from Mazinde.', '自马津德废立国王。'), RAIDS)],
  KIW: [CC(g('B', 'Ivory of Ukimbu exploited by the ruga-ruga.', '鲁加鲁加开发乌金布之象牙。'), g('B', 'Ruga-ruga conquered most of Ukimbu.', '鲁加鲁加征服乌金布之大部。'), TRAD,
           g('C', 'Firearms in a professional army.', '职业军队装备火器。'), g('B', 'Appointed vatwale governed the provinces.', '委任瓦特瓦莱治理诸省。'), RAIDS),
        CC(g('C', 'Ivory and tribute from the provinces.', '诸省之象牙与贡赋。'), g('C', 'Held the provinces after Nyungu.', '纽古之后保有诸省。'), SPIRIT, IRON,
           g('B', 'Hegemony outlasted its founder.', '霸权延续于开创者身后。'), ORDY)],
  JER: [CC(CATTLE, g('A', 'Ngoni regiments conquered from the Zambezi to Ufipa.', '恩戈尼军团自赞比西河征服至菲帕。'), TRAD, IRON, g('C', 'Zwangendaba over the regiments.', '兹万根达巴统领军团。'), RAIDS),
        CC(CATTLE, g('D', 'Civil war and the division of the Jere.', '内战与杰雷之分裂。'), SPIRIT, IRON, g('D', 'Regents and contested succession.', '摄政与继承之争。'), RAIDS),
        CC(CATTLE, REGIM, SPIRIT, IRON, g('B', 'Conquered peoples incorporated as Ngoni.', '被征服民族被吸纳为恩戈尼人。'), RAIDS),
        CC(CATTLE, g('C', 'Put down Tumbuka risings.', '平定通布卡人起事。'), g('B', 'Livingstonia schools and literacy.', '利文斯敦尼亚学校与识字。'), IRON, g('C', 'Regency, then Cimtunga.', '摄政，后为齐姆通加。'), ORDY)],
  MAS: [CC(CATTLE, REGIM, TRAD, IRON, CHIEFS, RAIDS),
        CC(CATTLE, g('D', 'Defeated by the Gwangwara and driven south.', '败于瓜恩瓜拉并被逐南下。'), SPIRIT, IRON, g('C', 'Regent ruled for the heir.', '摄政代嗣君治理。'), RAIDS),
        CC(CATTLE, g('B', 'Raided the Shire Highlands and Lowlands (1882).', '袭掠希雷高地与低地（1882年）。'), SPIRIT, IRON, g('D', 'House divided into rival lines.', '王族分为敌对两系。'), RAIDS),
        CC(CATTLE, g('D', 'Defeated; king shot by British forces.', '战败；国王为英军射杀。'), SPIRIT, IRON, g('D', 'Rival lines and the protectorate\'s advance.', '敌对两系与保护地之推进。'), ORDY)]}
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
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
