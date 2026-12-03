"""S328 — S3-G15-B6: the Great Lakes kingdoms. The Buganda Kingdom (P00627), the Bunyoro-Kitara Kingdom (P00799), the Kingdom of Rwanda
(P00594) and the Kingdom of Burundi (P00850) re-phased and their ruler lists checked; the planned add of S322 (C028, the Kingdom of Nkore);
the tests of C019 (Karagwe, Toro, Kooki, Gisaka, Ndorwa, Bugesera), C040 (Wanga) and C056 (X1397, Kabare and Ngweshe, carried from G14); the
Haya, Zinza, Kerebe and Ha kingdoms (C037), the Busoga principalities (C046) and Mpororo and its successors (C039) recorded; the Uganda
Protectorate, German East Africa and Ruanda-Urundi as administrations (W10). Standards v1.62 (R2: the Great Lakes kingdoms F3 alone, F3 read
as a gate as in S123 D2 a; R4: protection treaties end a state in the year the protecting power first acted on them).
Every ruler row checked against the English Wikipedia (the polity articles and lists named in the sources below) and an independent list:
WorldStatesmen "Uganda", "Other Traditional States in Uganda", "Rwanda" and "Burundi", read 2026-11-30. Rwanda's reigns follow Vansina (2004,
the dated column of enwiki's list), with the Kagame chronology that WorldStatesmen and the legacy rows follow in the notes.
PROPOSED 2026-11-30 (S328). Report notes/sessions/2026-11-30-S328-G15-B6.md. Templates: changes/S327_G15_B5.py, changes/S326_G15_B4.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of Buganda: 'a' c. 1374, at Kimera, the third king of Kagwa's list, whom scholars since Johnston treat as the first real king;
     Kato Kintu and Chwa I deleted; traditional (nominal) start c. 1310 | 'b' c. 1310 as now (+2 rows).
  D2 The end of Buganda (R4): 'a' 1891, when Lugard, under the treaty of 26 December 1890 and with his garrison at Kampala, led the Ganda
     army against Kabalega (the protecting power conducted its war) | 'b' 1892, the battle of Mengo and Lugard's treaty of April 1892 |
     'c' 1894, the protectorate (as now).
  D3 Rwanda's start and chronology: 'a' c. 1650 at Ruganzu II Ndori, whom Vansina treats as the founder ("the so-called kings of the
     preceding era are purely imaginary"); the six kings dated 1458–1600 deleted; the reigns re-dated on Vansina's chronology (Gisanura
     c. 1700 – 1735 … Rwabugiri 1867–1895); traditional (nominal) start c. 1458 | 'b' keep 1458 and the Kagame dates (+1 phase, +6 rows).
  D4 The start of Nkore (C028): 'a' c. 1699 at Ntare IV Kitabanyoro, the first king dated alike in Stewart's list (enwiki) and WorldStatesmen
     and remembered for an event (driving out the Banyoro); traditional (nominal) start c. 1430 (Ruhinda) | 'b' 1839 at Mutambuka, the
     first king without a generation-count date (−2 phases, −8 rows).
  D5 The end of Nkore (R4): 'a' 1898, the British station at Mbarara (December 1898) whose officers the court obeyed | 'b' 1901, the Ankole
     Agreement | 'c' 1894, Mbaguta's treaty with Cunningham (never acted on before 1898).
  D6 The other tests: 'a' X1441–X1448 recorded (Karagwe, Toro, Kooki, the Haya–Zinza–Kerebe–Ha kingdoms, the Busoga principalities and
     Mpororo's successors `filter`; Gisaka, Ndorwa and Bugesera `i4`; Wanga `i4`) and X1397 (Kabare and Ngweshe) re-read as `filter` |
     'b' Karagwe added (c. 1820–1893: Ndagara and Rumanyika, read as holding the Haya kingdoms).
Run from the repo root:  python changes/S328_G15_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S328')
DATE = '2026-11-30'
W = 'enwiki'
BUG, BUN, RWA, BDI = 'P00627', 'P00799', 'P00594', 'P00850'
UK, GER, BEL, EGY, CFS = 'P00859', 'P01035', 'P00974', 'P00924', 'P02342'
TAG = ('S3-G15-B6 (S328): ', 'S3-G15-B6（S328）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    BGW=('enwiki_buganda_g15b6', 'English Wikipedia, "Buganda", "Kabaka of Buganda" (its list of kings), "Mwanga II of Buganda", "Muteesa I of Buganda", '
         '"Protectorate of Uganda", "Battle of Kampala Hill" (read through the API in the built-in browser, S328)', 'https://en.wikipedia.org/wiki/Kabaka_of_Buganda',
         'The list: Kato Kintu "early fourteenth century", Chwa I, Kimera c. 1374 – c. 1404 … Semakookiro c. 1797 – c. 1814, Kamaanya 1814–1832, Suuna II '
         '1832–1856, Muteesa I 1856–1884, Mwanga II 1884–1888 and 1889–1897, Kiweewa 1888, Kalema 1888–1889; Buganda "likely founded between the 12th '
         'and 14th centuries" as a small kingdom of three counties; Bunyoro invaded in the 16th century and killed Nakibinge; expansion under Kimbugwe, '
         'Kateregga and Mutebi, Buddu conquered and Kooki made a tributary; war canoes on the lake from the 1840s; Speke the first European (1862); on '
         '26 December 1890 Mwanga signed a treaty with Lugard granting powers to the IBEAC; the protectorate declared 18 June 1894.'),
    BGX=('ganda_kinglist_chronology', 'Ganda chronology: C. Wrigley, "The Kinglists of Buganda" (History in Africa) and D. Henige, "Reflections on Early '
         'Interlacustrine Chronology" (JAH 15, 1974); M. S. M. Kiwanuka, A History of Buganda (1971), as cited (Cambridge Core extracts, 2026-11-30)',
         'https://www.cambridge.org/core/journals/history-in-africa/article/kinglists-of-buganda/C5DB8686178333061DEBB63261662029',
         'Scholars have shortened Kagwa\'s list, "holding with Sir Harry Johnston that the first real king of Buganda was Kimera [K3] and relegating '
         'the first two of Kagwa\'s rulers, Kintu and Cwa, to a nebulous prehistory"; Speke gave the earliest written kinglist; the Biharwe eclipse '
         'and the alleged contemporaneity of Nakibinge, Olimi I of Bunyoro and Ntare Nyabugaro of Nkore are the anchors of the early chronology.'),
    LGX=('lugard_buganda_1890_1892', 'Lugard in Buganda, 1890–1892: Daily Monitor, "Lugard arrives armed and unannounced" and "The short but decisive '
         'battle for Mengo"; Hansard HC Deb 28 April 1892, "Fighting in Uganda"; Encyclopaedia Britannica (1911), "Uganda"; the Lugard papers, Bodleian '
         'MSS. Brit. Emp. s. 40 (catalogue) (search extracts, 2026-11-30)', 'https://api.parliament.uk/historic-hansard/commons/1892/apr/28/fighting-in-uganda',
         'Lugard presented his agreement to Mwanga on 26 December 1890 and built a fort at Kampala; in April 1891 he took the field against Kabalega '
         'with the Ganda forces and the Sudanese of Salim Bey, restored Kasagama in Toro and built forts along its border; on 24 January 1892 his '
         'Maxim decided the battle of Mengo, Mwanga fled to Bulingugwe and was restored under a new treaty (April 1892).'),
    WUG=('worldstatesmen_uganda', 'WorldStatesmen, "Uganda" (Uganda.html: Ankole, Buganda, Bunyoro-Kitara, Tooro) and "Other Traditional States in Uganda" '
         '(Uganda_native.html), read 2026-11-30 (S328)', 'https://www.worldstatesmen.org/Uganda.html',
         'Buganda: c. 1300 kingdom; 26 Dec 1890 an IBEAC protectorate; British protectorate 29 May 1893, effective 18 Jun 1894; kabakas dated from '
         'Mwanga I (1740–1741), Kamaanya 1814–1836, Suuna II 1836 – Oct 1856, Mutesa I Oct 1856 – 24 Oct 1884, Mwanga II 24 Oct 1884 – 10 Sep 1888, '
         'Kiwewa 10 Sep – 21 Oct 1888, Kalema 21 Oct 1888 – 5 Oct 1889, Mwanga II 5 Oct 1889 – 9 Aug 1897. Bunyoro: kings dated from Olimi III '
         '(1710–1731) to Kabalega (1869–1873 and 1873 – 3 Apr 1898), Kabigumire in rebellion 1869–1873; declared annexed to Egyptian Sudan 14 May '
         '1872; British protectorate 30 Jun 1896. Ankole: Nkore before 1447; Ntare IV Kitabanyoro c. 1699–1727, Macwa 1727 – c. 1755, Rwabirere from '
         'c. 1755, Karara, Karaiga, Kahaya I (d. 1775/83), Nyakashaija from 1783, Bwarenga, Rwebishengye to 1811, Kayungu from 1811, Gasyonga I to '
         '1839, Mutambuka 1839–1867, Ntare V 1867–1895, Kahitsi regent 1895–1897, Kahaya II 1897–1944; British protectorate 30 Jun 1896; Ankole '
         'formed 25 Oct 1901. Tooro: Kaboyo 1822; incorporated into Bunyoro 1880–1891; Kasagama from 14 Aug 1891. Kooki: c. 1740, originally '
         'subordinate to Bunyoro; incorporated into Buganda 18 Nov 1896. Mpororo split into six states 1752; the Busoga states.'),
    NYW=('enwiki_bunyoro_g15b6', 'English Wikipedia, "Bunyoro", "Omukama of Bunyoro" (its list), "Kabalega of Bunyoro", "Tooro Kingdom", "Kooki" (built-in '
         'browser, S328)', 'https://en.wikipedia.org/wiki/Omukama_of_Bunyoro',
         'The Babiito list: Rukidi late 15th century … Kyebambe II early 18th century, Olimi III c. 1710–1731, Duhaga 1731 – c. 1782, Olimi IV c. '
         '1782–1786, Nyamutukura Kyebambe III 1786–1835, Nyabongo II 1835–1848, Olimi V 1848–1852, Kyebambe IV 1852–1869, Kabalega 1869–1898; '
         'Bunyoro the greatest power of the region in the first one or two centuries of Biito rule; Buganda seized Kooki and Buddu late in the 18th '
         'century; Toro seceded in the 1830s (founded 1830 by Kaboyo, absorbed by Bunyoro 1876, independent again 1891); the British declared war '
         'on Bunyoro on 1 January 1894, Kabalega withdrew into Acholi, was captured on 9 April 1899 and exiled.'),
    RWW=('enwiki_rwanda_g15b6', 'English Wikipedia, "Kingdom of Rwanda", "List of kings of Rwanda" (its 14th–19th century table with the Vansina and '
         'Stewart columns), "Kigeli IV Rwabugiri", "Yuhi V Musinga" (built-in browser, S328)', 'https://en.wikipedia.org/wiki/List_of_kings_of_Rwanda',
         'Vansina (2004): Mibambwe II Gisanura c. 1700–1735, Yuhi III Mazimpaka 1735–1766, Rwaka 1766–1770, Cyilima II Rujugira 1770–1786, Kigeli III '
         'Ndabarasa 1786–1796, Mibambwe III Sentabyo 1796–1801, Yuhi IV Gahindiro 1801–1845, Mutara II Rwogera 1845–1867, Kigeli IV Rwabugiri 1867 – '
         'September 1895, Mibambwe IV Rutarindwa September 1895 – December 1896, Yuhi V Musinga from December 1896; Stewart (2006) dates the same '
         'kings c. 1600 (Ndori) to 1853 (Rwabugiri) in 24-year steps; Vansina regarded Ruganzu II Ndoli as the true founder; the Rucunshu coup of '
         'Kanjogera and her brother Kabare; Germany established a presence in 1897 with an alliance with the king.'),
    VNX=('vansina_nyiginya', 'J. Vansina, Antecedents to Modern Rwanda: The Nyiginya Kingdom (Madison 2004): table of contents (JSTOR, Project MUSE) and '
         'reviews by D. Schoenbrun (Africa Today) and S. Doyle (Leeds); Des Forges, Defeat Is the Only Bad News (2011), chapter excerpt (Project MUSE); '
         'the Mainz exhibition texts "Land der tausend Hügel" (2008) (search extracts, 2026-11-30)', 'https://www.jstor.org/stable/jj.36132600',
         '"Ruganzu Ndori founded the Nyiginya kingdom ... the so-called kings of the preceding era are purely imaginary"; the kingdom "arose in the '
         'second half of the seventeenth century" (Schoenbrun: c. 1650–1897); "No firm dates at all should be attributed to kings before Yuhi '
         'Mazimpaka"; in March 1897 Ramsay came to the royal residence with officers and 100 askaris and handed a "Schutzbrief" and the imperial flag '
         'to a stand-in king; German and Free State officers set up posts near Shangi in 1897 and 1898.'),
    WRB=('worldstatesmen_rwanda_burundi', 'WorldStatesmen, "Rwanda" (Rwanda.htm) and "Burundi" (Burundi.html), read 2026-11-30 (S328)',
         'https://www.worldstatesmen.org/Burundi.html',
         'Rwanda: German protectorate (claimed) Aug 1884; part of German East Africa 1 Jul 1890, "effective German control only since 1897"; kings '
         'c. 1600 Ruganzu II Ndoli … 1853 – Nov 1895 Kigeli IV Rwabugiri, Nov 1895 – Dec 1896 Mibambwe IV Rutarindwa, Dec 1896 – 12 Nov 1931 Yuhi V '
         'Musinga with a regency Dec 1896 – 1916 (Kabare, Kanyogera, Ruhinankiko). Burundi: c. 1680 kingdom founded; effective German control from '
         '1896–1897; military district of Usumbura 1899; "24 May 1903 Forced to recognize German authority"; kings Ntare III Rushatsi c. 1680 – c. '
         '1709 … Ntare IV Rutaganzwa Rugamba c. 1796 – c. 1850, Mwezi IV Gisabo c. 1850 – 21 Aug 1908 with Ndivarije regent c. 1852 – 185.'),
    BDW=('enwiki_burundi_g15b6', 'English Wikipedia, "Kingdom of Burundi", "List of kings of Burundi" (traditional and modern lists), "Mwezi IV of '
         'Burundi", "Kingdom of Bugesera" (built-in browser, S328)', 'https://en.wikipedia.org/wiki/Kingdom_of_Burundi',
         'Founded by Ntare I (r. c. 1680–1705), who unified the northern and southern centres, "the commonly accepted founding date is 1680"; the '
         'modern genealogy Ntare III Rushatsi c. 1680 – c. 1709 … Ntare IV c. 1796 – c. 1850, Mwezi IV c. 1850 – 21 August 1908; Ntare IV conquered '
         'smaller kingdoms and with Rwanda divided Bugesera; Mwezi IV came to power under the regency of his older brother and held only half the '
         'kingdom against the Batare; victory over Rumaliza\'s slavers (1884); a German post from 1896; von Beringe and Kilima forced Mwezi IV into '
         'full submission in the treaty of Ikiganda (1902–1903). Bugesera: "no reliable chronology or list of its kings can be established"; '
         'conquered and divided by Rwanda and Burundi around 1799.'),
    NKW=('enwiki_ankole_g15b6', 'English Wikipedia, "Ankole" (its list of abagabe after Stewart), "Kahaya II" (built-in browser, S328)',
         'https://en.wikipedia.org/wiki/Ankole',
         'Ruhinda "semi-legendary"; the list after Stewart: Ruhinda c. 1430–1446 … Ntare IV Kitabanyoro c. 1699–1727, Macwa c. 1727–1755, Rwabirere, '
         'Karara and Karaiga c. 1755–1783, Kahaya I, Nyakashaija and Bwarenga c. 1783–1811, Rwebishengye, Kayunga and Gasiyonga I c. 1811–1839, '
         'Mutambuka c. 1839–1867, Ntare V c. 1867–1895, Kahaya II 1895–1944; Ntare V\'s Bairu captains conquered much of Rwampara from Mpororo; '
         'Kigeli IV Rwabugiri overran Nkore and drove Ntare V to the Buganda border; the Ankole Agreement of 25 October 1901.'),
    NKX=('nkore_independent', 'Nkore history: Daily Monitor, "Rise and fall of the once powerful Nkore kingdom" (after H. F. Morris, A History of '
         'Ankole, 1962, and F. Lukyn Williams, Uganda Journal 1935) and "Two-century expansion of Ankole comes to a close"; M. Doornbos, Regalia Galore '
         '(Cambridge book part, "Succession: Nkore and the war of Igumira\'s eye"); S. R. Karugire, Nuwa Mbaguta (as cited) (search extracts, 2026-11-30)',
         'https://www.monitor.co.ug/uganda/magazines/people-power/rise-and-fall-of-the-once-powerful-nkore-kingdom-1709706',
         'Nkore was conquered once before, "for about three years around two centuries earlier by Bunyoro"; expansion under Kahaya I, Rwebishengye and '
         'Mutambuka; in 1891 Lugard\'s treaty with Ntare\'s envoy at Nyabushozi; Mbaguta signed a treaty with Cunningham on 29 August 1894; Kahaya II '
         'installed in 1895 with Mbaguta against Kahitsi; in December 1898 Macalister established a station at Mbarara; Nkore "succumbed to British '
         'domination between 1898 and 1901 without any armed resistance"; Buhweju, Igara and Buzimba recognised Ntare V as overlord.'),
    KGW=('enwiki_karagwe_wanga_g15b6', 'English Wikipedia, "Kingdom of Karagwe", "Wanga Kingdom", "List of rulers of Wanga" (built-in browser, S328)',
         'https://en.wikipedia.org/wiki/Kingdom_of_Karagwe',
         'Karagwe reached its apex in the 19th century under Ndagara (c. 1820–1853) and Rumanyika (1853/1855–1882); it drove out a Nyoro force under '
         'Ntare "the Nyoro-slayer"; the Ganda interfered in Karagwe and Ihangiro after c. 1800; its list is dated by generations before Ndagara. Wanga: '
         'founded in the 16th century by Nabongo Wanga; succession disputes and the secession of Wanga Mukulu under Kweyu (c. 1814); Netya (c. '
         '1760–1787) tried to bring the Wanga centres under his control; Mumia\'s power came from the British, who made him paramount chief.'),
    HYX=('haya_interlacustrine_independent', 'Interlacustrine kingdoms: P. Schmidt / core.ac.uk paper on the Haya kingdoms (the Hinda dynasty "split '
         'into a number of very disunited kingdoms"; Karagwe "often regarded as something of a senior entity"); D. W. Cohen, "A Survey of '
         'Interlacustrine Chronology" (JAH 11, 1970) (search extracts, 2026-11-30)', 'https://core.ac.uk/download/286040812.pdf',
         'All the Haya and Zinza rulers trace their origins to the semi-mythical Ruhinda; by the 19th century the Hinda kingdoms were disunited; '
         'Karagwe had reached a peak of power in the late middle 19th century before succession crises and cattle disease; a core chronology rests '
         'on the eclipse and carbon dates and the average generation.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms
d.add_term('titles', source=NKW, id='title.omugabe', en='Omugabe', zh='奥穆加贝', note_en='The king of Nkore (Ankole); plural abagabe (kept untranslated, A.4)',
           note_zh='恩科莱（安科莱）国王之称；复数阿巴加贝（不译，A.4）', gender='m')
d.add_term('languages', source=NKW, id='lang.nkore', en='Nkore (Runyankore)', zh='恩科莱语', parent='lang.bantu', note_en='The Bantu language of Nkore',
           note_zh='恩科莱之班图语', level='language')
d.request_wikidata('languages', 'lang.nkore', 'Nkore language')
d.add_term('ethnic_groups', source=NKW, id='eth.banyankole', en='Banyankole', zh='巴尼安科莱', parent='eth.bantu', note_en='The people of Nkore, Hima '
           'pastoralists and Iru cultivators', note_zh='恩科莱之民，含希马牧人与伊鲁农人', level='people')
d.request_wikidata('ethnic_groups', 'eth.banyankole', 'Nkole people')

SRC = {BUG: X2(W, BGW, BGX, WUG, LGX), BUN: X2(W, NYW, WUG), RWA: X2(W, RWW, VNX, WRB), BDI: X2(W, BDW, WRB)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [BUG, BUN, RWA, BDI]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polity: the Kingdom of Nkore (C028)
NKSRC = X2(W, NKW, NKX, WUG)
NKO = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Kingdom of Nkore', name_zh='恩科莱王国', founder_en='Ntare IV Kitabanyoro',
                               founder_zh='恩塔雷四世·基塔巴尼奥罗', present_day_codes='UGA', enwiki='Ankole', wikidata='Q538636'),
    spans=[dict(start=1699, end=1898, start_precision=CA, end_precision=XA, certainty=DP, source=NKSRC, note_en=TAG[0] +
        'The kingdom of the Hinda abagabe in the pastures east of Lake Edward, planned as an add in S322 (C028). Its kings ruled the Hima herders and '
        'Iru cultivators through the emitwe war-leaders; from the late 18th century they took land from Mpororo and Bunyoro, and Ntare V Rugingiza '
        'held Buhweju, Igara and Buzimba as vassals, so it passes R2 (F3, read as a gate). Start c. 1699 (D4 a): Ntare IV Kitabanyoro, "the '
        'Nyoro-slayer", who ended a Nyoro occupation of about three years, is the first king dated alike in Stewart\'s list (enwiki) and WorldStatesmen; '
        'the kings before him are dated by 28-year generations. Traditional (nominal) start: c. 1430 (Ruhinda, the semi-legendary founder). Lugard '
        'made a treaty with Ntare\'s envoy (1891) and Mbaguta one with Cunningham (29 August 1894), neither acted on; Kigeli IV Rwabugiri overran Nkore '
        'in his last years without holding it. Ends under R4 (D5 a) when the British set up their station at Mbarara (December 1898), whose officers '
        'directed the court\'s dealings with its neighbours. Nominal end: 1967 (the Ankole Agreement of 25 October 1901 made Nkore, enlarged by its '
        'neighbours, the kingdom of Ankole within the protectorate until the kingdoms were abolished). Evidence tier B (I4 v1.24): the first '
        'contemporary records are the travellers and agents of the 1880s–1890s (Stanley crossed Ankori in 1889; Lugard\'s treaty of 1891), after the '
        'midpoint 1798; the earlier reigns are tradition.',
        note_zh=TAG[1] + '爱德华湖以东草原上欣达家族阿巴加贝之王国，S322（C028）计划增补。其王经埃米特韦军事首领统治希马牧人与伊鲁农人；18世纪末起自姆波罗罗与布尼奥罗取地，恩塔雷五世·鲁金吉扎以'
        '布韦朱、伊加拉与布津巴为附庸，故符合R2（F3，作门槛解读）。起始约1699年（D4 a）：“尼奥罗克星”恩塔雷四世·基塔巴尼奥罗结束尼奥罗约三年之占领，为斯图尔特王表（英文维基）与'
        'WorldStatesmen年代一致之首位国王；其前诸王以每代28年推算。传统（名义）起始：约1430年（半传说之开创者鲁欣达）。卢加德与恩塔雷之使者订约（1891年），姆巴古塔与坎宁安订约（1894年8月'
        '29日），皆未施行；基加利四世鲁瓦布吉里晚年席卷恩科莱而未据守。依R4（D5 a）止于英国于姆巴拉拉设站（1898年12月），其官员主导宫廷与邻邦之往来。名义终止：1967年（1901年10月25日'
        '之安科莱协定使并入邻邦而扩大之恩科莱成为保护地内之安科莱王国，至诸王国被废）。证据等级B（I4 v1.24）：最早同时代记载为19世纪80—90年代之旅行者与代理人（斯坦利1889年经安科里；'
        '卢加德1891年之条约），在中点1798年之后；此前诸王为传说。')],
    phases=[P(1699, 1783, 'Ntare IV Kitabanyoro to Kahaya I', '恩塔雷四世·基塔巴尼奥罗至卡哈亚一世',
              'From Ntare IV\'s victory over the Banyoro (c. 1699): Macwa and the joint reigns of Rwabirere, Karara and Karaiga, until the death of Kahaya I, '
              'under whom Nkore\'s borders were first enlarged (c. 1783).',
              '自恩塔雷四世战胜巴尼奥罗人（约1699年）起：马奇瓦及鲁瓦比雷雷、卡拉拉与卡赖加之共治，至卡哈亚一世卒（约1783年）止，其时恩科莱疆界始得扩展。'),
            P(1783, 1839, 'Nyakashaija to Gasyonga I', '尼亚卡沙伊贾至加西翁加一世',
              'From Nyakashaija (c. 1783): the expansion continued under Rwebishengye into the lands of Mpororo and Bunyoro, the regency of Rwanga and the '
              'reign of Gasyonga I, until Mutambuka\'s accession (c. 1839).',
              '自尼亚卡沙伊贾（约1783年）起：鲁韦比申杰向姆波罗罗与布尼奥罗之地继续扩张，鲁万加摄政与加西翁加一世在位，至穆坦布卡即位（约1839年）止。'),
            P(1839, 1867, 'Mutambuka', '穆坦布卡',
              'From Mutambuka\'s accession (c. 1839): the long reign that carried Nkore\'s borders furthest before Ntare V, and Suuna II\'s raids from '
              'Buganda, until Mutambuka\'s death and the succession war (1867).',
              '自穆坦布卡即位（约1839年）起：恩塔雷五世以前疆域最广之长期在位，苏纳二世自布干达之袭掠，至穆坦布卡卒与继承之战（1867年）止。'),
            P(1867, 1898, 'Ntare V Rugingiza and Kahaya II', '恩塔雷五世·鲁金吉扎与卡哈亚二世',
              'From Ntare V\'s victory in the succession war (1867): Buganda\'s massacre of his rival\'s party at Kabula, Buhweju, Igara and Buzimba as '
              'vassals, Rwabugiri\'s invasion, the epidemics, Kahitsi\'s usurpation and Kahaya II\'s installation (1895), until the British station at '
              'Mbarara (1898) (D5 a).',
              '自恩塔雷五世于继承之战获胜（1867年）起：布干达于卡布拉屠戮其对手之党，布韦朱、伊加拉与布津巴为附庸，鲁瓦布吉里之入侵，疫病，卡希齐之篡位与卡哈亚二世即位（1895年），至英国'
              '于姆巴拉拉设站（1898年）止（D5 a）。')],
    ratings={}, source=NKSRC, reason_en='S322 C028 planned add: the Kingdom of Nkore, c. 1699–1898')
NEWP = [NKO]
SRC[NKO] = NKSRC

# ------------------------------------------------------------------ 3. re-phasing (§1a) and spans of the four polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(BUG, source=SRC[BUG], enwiki='Buganda', wikidata='Q473748', founder_en='Kimera', founder_zh='基梅拉')
SP(BUG, 1, 1374, 1891, CA, YR, DP,
   'The kingdom of the kabakas north-west of Lake Victoria, at first a small kingdom of Kyadondo, Busiro and Mawokota with clan heads of great '
   'power; Bunyoro\'s invasion killed Nakibinge in the 16th century, after which Kimbugwe, Kateregga and Mutebi began the conquests, Mawanda and '
   'Jjunju took Kyaggwe and Buddu and made Kooki a tributary, and appointed chiefs replaced the hereditary clan heads; from the 1840s its war '
   'canoes ruled the lake. It held conquered and tributary lands for long periods, so it passes R2 (F3). Start c. 1374 (D1 a): Kimera, the third '
   'king of Kagwa\'s list, is the first king scholars since Johnston accept as real; Kato Kintu and Chwa I are prehistory or myth (Wrigley). '
   'Traditional (nominal) start: c. 1310 (Kato Kintu in Kagwa\'s list). The reign dates before Kamaanya are reckoned back from the kinglist and '
   'the Biharwe eclipse. Mwanga II signed Lugard\'s treaty on 26 December 1890 (the Anglo-German agreement of 1 July 1890 had placed Buganda in '
   'the British sphere). Ends under R4 (D2 a) in 1891, when Lugard, with his garrison in the fort at Kampala, led the Ganda army with his Sudanese '
   'against Kabalega (April 1891): the protecting power conducted its war. Lugard\'s Maxim decided the battle of Mengo (24 January 1892), the '
   'Crown took over from the IBEAC (1 April 1893) and declared the protectorate (18 June 1894). Nominal end: 1967 (the kabakas reigned within the '
   'Uganda Protectorate and Uganda until the kingdom was abolished; restored as a cultural institution in 1993). Evidence tier B (I4 v1.24): first '
   'contemporary record 1862 (Speke and Grant at the court of Muteesa I; coastal traders had reached it in the 1840s), after the midpoint 1632.',
   '西北维多利亚湖畔卡巴卡之王国，初为基亚东多、布西罗与马沃科塔之小王国，氏族首领权势甚大；16世纪布尼奥罗入侵杀纳基宾格，此后金布圭、卡特雷加与穆特比始行征服，马万达与琼朱取基亚圭与'
   '布杜并以库基为纳贡国，委任酋长取代世袭氏族首领；19世纪40年代起其战舟称霸湖上。长期据有所征服与纳贡之地，故符合R2（F3）。起始约1374年（D1 a）：卡格瓦王表第三王基梅拉为约翰斯顿以来'
   '学者公认之首位真实国王；卡托·金图与奇瓦一世属史前或神话（里格利）。传统（名义）起始：约1310年（卡格瓦王表之卡托·金图）。卡马尼亚以前之在位年代据王表与比哈尔韦日食逆推。'
   '姆万加二世于1890年12月26日签署卢加德之条约（1890年7月1日英德协定已划布干达入英国势力范围）。依R4（D2 a）止于1891年：卢加德以坎帕拉堡之驻军，率干达军与其苏丹兵攻卡巴雷加'
   '（1891年4月）：保护国主其战事。卢加德之马克沁机枪决定门戈之战（1892年1月24日），王室接替英帝国东非公司（1893年4月1日）并宣布保护国（1894年6月18日）。名义终止：1967年（卡巴卡于'
   '乌干达保护地与乌干达境内在位至王国被废；1993年复为文化机构）。证据等级B（I4 v1.24）：最早同时代记载为1862年（斯皮克与格兰特抵穆特萨一世宫廷；沿海商人19世纪40年代已至），在中点'
   '1632年之后。')

d.set_polity(BUN, source=SRC[BUN], enwiki='Bunyoro', wikidata='Q889897')
SP(BUN, 1, 1500, 1894, CE, YR, DP,
   'The kingdom of the Babiito omukamas between Lake Albert and Lake Kyoga, founded by Rukidi Mpuga after the Chwezi of Kitara. Traditional (nominal) '
   'start: 16th century (Rukidi Mpuga\'s founding in the Babiito tradition, late 15th century in enwiki\'s list; the stored start is this '
   'traditional date, disputed, kept under S36). In its first one or two centuries it was the greatest power of the region, with Biito princes in Kiziba, northern Busoga '
   'and west of the Rwenzoris and the Alur and Acholi chiefs sending tribute, so it passes R2 (F3). Kings before Olimi III (c. 1710) are known '
   'only from the genealogy and are not entered (S36). Buganda took Buddu and Kooki late in the 18th century and Toro seceded under Kaboyo (c. '
   '1830). Baker proclaimed the annexation of Bunyoro to Egypt (14 May 1872) and was driven from Masindi; Kabalega rebuilt the kingdom with his '
   'Abarusura army and retook Toro. Ends with the British invasion: Colvile\'s expedition declared war on 1 January 1894, took the kingdom and '
   'drove Kabalega into Acholi, from where he fought on until his capture (9 April 1899); the British installed Kitahimbwa (1898, V1). Nominal end: '
   '1967 (the omukamas reigned within the Uganda Protectorate and Uganda until the kingdoms were abolished; restored as a cultural institution in '
   '1993). Evidence tier B (I4 v1.24): first contemporary record 1862 (Speke and Grant at the court of Kamurasi).',
   '巴比托家族奥穆卡马于艾伯特湖与基奥加湖之间之王国，由鲁基迪·姆普加继基塔拉之奇韦齐而建。传统（名义）起始：16世纪（巴比托传说中鲁基迪·姆普加立国，英文维基王表作15世纪末；所存起始即此传统年代，有争议，依S36保留）。立国后一二百年为本区最强之国，比托王子据基齐巴、布索加北部与鲁文佐里'
   '以西，阿卢尔与阿乔利酋长纳贡，故符合R2（F3）。奥利米三世（约1710年）以前诸王仅见于世系，未录（S36）。18世纪末布干达取布杜与库基，托罗于卡博约治下分离（约1830年）。贝克宣布布尼奥罗'
   '并入埃及（1872年5月14日），旋被逐出马辛迪；卡巴雷加以其阿巴鲁苏拉军重建王国并收复托罗。止于英国入侵：科尔维尔远征军于1894年1月1日宣战，取其国，逐卡巴雷加入阿乔利，后者自彼处抗战至'
   '被俘（1899年4月9日）；英国立基塔欣布瓦（1898年，V1）。名义终止：1967年（奥穆卡马于乌干达保护地与乌干达境内在位至诸王国被废；1993年复为文化机构）。证据等级B（I4 v1.24）：最早'
   '同时代记载为1862年（斯皮克与格兰特抵卡穆拉西宫廷）。')

d.set_polity(RWA, source=SRC[RWA], enwiki='Kingdom of Rwanda', wikidata='Q889884', founder_en='Ruganzu II Ndori', founder_zh='鲁甘祖二世·恩多里')
SP(RWA, 1, 1650, 1897, CA, YR, DP,
   'The Nyiginya kingdom of the abami in central Rwanda: Ruganzu II Ndori allied with local ritual kings, introduced the ubuhake clientship and '
   'built permanent hereditary armies; his successors subdued the outlying Hutu lineages and kingdoms, Rujugira fought Burundi and Ndabarasa took '
   'Ndorwa, Rwanda and Burundi divided Bugesera (c. 1799), Gisaka was annexed in the mid-19th century and Kigeli IV Rwabugiri conquered Bugoyi, '
   'Bwishaza and Kingogo and raided Nkore and Bushi. It held conquered kingdoms for long periods, so it passes R2 (F3). Start c. 1650 (D3 a): Vansina '
   'treats Ndori as the founder of the kingdom ("the so-called kings of the preceding era are purely imaginary"); the reigns follow his '
   'chronology, the legacy dates of Kagame and Stewart in the notes. Traditional (nominal) start: c. 1458 (Ruganzu I Bwimba, in the court '
   'chronology of Kagame). After Rwabugiri\'s death (1895) the Free State defeated Rutarindwa\'s army at Shangi (1896) and the Bega faction of the '
   'queen mother Kanjogera killed him in the Rucunshu coup (December 1896) and made her son Musinga king. Ends under R4: in March 1897 Ramsay '
   'handed the court a letter of protection and the imperial flag, and from then on German officers backed the regents against their opponents '
   '(the German claim of 1884 and the assignment to German East Africa in 1890 were not acted on before). Nominal end: 1961 (the abami reigned under '
   'German and Belgian rule until the monarchy was abolished on 28 January 1961). Evidence tier B (I4 v1.24): first contemporary record 1894 (Count '
   'von Götzen at Rwabugiri\'s court, the first European visit), after the midpoint 1773.',
   '卢旺达中部阿巴米之尼吉尼亚王国：鲁甘祖二世·恩多里与当地仪式性国王结盟，创乌布哈克依附制并建常设世袭军队；其继任者征服外围胡图世系与小国，鲁朱吉拉与布隆迪交战，恩达巴拉萨取恩多尔'
   '瓦，卢旺达与布隆迪瓜分布格塞拉（约1799年），19世纪中叶并吉萨卡，基加利四世鲁瓦布吉里征服布戈伊、布维沙扎与金戈戈并袭掠恩科莱与布希。长期据有所征服之王国，故符合R2（F3）。起始约'
   '1650年（D3 a）：范西纳以恩多里为王国开创者（“此前所谓诸王纯属虚构”）；在位年代依其年表，卡加梅与斯图尔特之旧年代见注。传统（名义）起始：约1458年（卡加梅宫廷年表之鲁甘祖一世·布温巴）。'
   '鲁瓦布吉里卒（1895年）后，自由邦于尚吉击败鲁塔林德瓦之军（1896年），王太后坎乔杰拉之贝加派于鲁昆舒政变杀之（1896年12月）并立其子穆辛加为王。依R4而止：1897年3月拉姆齐向宫廷交付'
   '保护书与帝国旗帜，此后德国军官支持摄政对抗其反对者（1884年德国之主张与1890年划入德属东非此前皆未施行）。名义终止：1961年（阿巴米于德国与比利时统治下在位，至1961年1月28日废除君主制）。'
   '证据等级B（I4 v1.24）：最早同时代记载为1894年（冯·格岑伯爵抵鲁瓦布吉里宫廷，欧洲人首访），在中点1773年之后。')

d.set_polity(BDI, source=SRC[BDI], enwiki='Kingdom of Burundi', wikidata='Q1192936')
SP(BDI, 1, 1680, 1903, CA, YR, DP,
   'The kingdom of the Ganwa abami, founded by Ntare Rushatsi, who unified the northern and southern centres and annexed neighbouring polities '
   '(c. 1680, the commonly accepted date, on the modern genealogy of two cycles of four reign-names). Traditional (nominal) start: c. 1530 '
   '(Ntare I Rushatsi Cambarantama in the traditional list of four cycles, not followed). The Bezi, Batare, Bataga and Bambutsa lineages of the Ganwa fought over the succession; Ntare IV Rutaganzwa Rugamba conquered '
   'smaller kingdoms and with Rwanda divided Bugesera, so it passes R2 (F3). Mwezi IV Gisabo, raised under his elder brother\'s regency, held half '
   'the kingdom against the Batare and defeated Rumaliza\'s slavers (1884). Assigned to German East Africa (1890) with a German post from 1896, '
   'it was not under a protection treaty; it ends when von Beringe\'s campaign forced Mwezi IV to accept German authority in the treaty of Kiganda '
   '(1903). Nominal end: 1962 (the abami reigned under German and Belgian rule; the restored kingdom of 1962–1966 is P01185). Evidence tier B (I4 '
   'v1.24): first contemporary record 1858 (Burton and Speke at Lake Tanganyika; Stanley and Livingstone at Usige, 1871), after the midpoint 1791.',
   '加恩瓦阿巴米之王国，由恩塔雷·鲁沙齐所建，其统一南北两中心并兼并邻近政体（约1680年，通行年代，从两轮四王号之现代世系）。传统（名义）起始：约1530年（四轮传统王表之恩塔雷一世·鲁沙齐·坎巴兰塔马，不采）。加恩瓦之贝齐、巴塔雷、巴塔加与'
   '班布察诸支争夺继承；恩塔雷四世·鲁塔甘兹瓦·鲁甘巴征服诸小国并与卢旺达瓜分布格塞拉，故符合R2（F3）。姆韦齐四世·吉萨博于其兄摄政下即位，与巴塔雷对峙而仅控半国，并击败鲁马利扎之奴隶贩子'
   '（1884年）。划入德属东非（1890年），1896年起有德国哨所，然无保护条约；冯·贝林格之征讨迫姆韦齐四世以基甘达条约接受德国权威（1903年）而止。名义终止：1962年（阿巴米于德国与比利时统治下'
   '在位；1962—1966年复国之王国为P01185）。证据等级B（I4 v1.24）：最早同时代记载为1858年（伯顿与斯皮克至坦噶尼喀湖；1871年斯坦利与利文斯敦至乌西盖），在中点1791年之后。')

PH = {}
PH[BUG] = d.rephase(BUG, [
    P(1374, 1494, 'Kimera to Kiyimba', '基梅拉至基因巴',
      'From Kimera (c. 1374): the small kingdom of Busiro, Kyadondo and Mawokota with powerful clan heads, Ttembo, the two reigns of Kiggala and '
      'Kiyimba, until Kayima\'s accession (c. 1494).',
      '自基梅拉（约1374年）起：布西罗、基亚东多与马沃科塔之小王国，氏族首领权重，滕博、基加拉两度在位与基因巴，至卡伊马即位（约1494年）止。'),
    P(1494, 1555, 'Kayima and Nakibinge', '卡伊马与纳基宾格',
      'From Kayima\'s accession (c. 1494): the wars with Bunyoro, Nakibinge killed by Olimi\'s invaders and the brief interregnum, until '
      'Mulondo\'s accession (c. 1555).',
      '自卡伊马即位（约1494年）起：与布尼奥罗之战，纳基宾格为奥利米之入侵者所杀与短暂空位，至穆隆多即位（约1555年）止。'),
    P(1555, 1644, 'Mulondo to Kimbugwe', '穆隆多至金布圭',
      'From Mulondo\'s accession (c. 1555): recovery after the Nyoro war under Jemba, Suuna I and Sekamaanya, Kimbugwe\'s first wars of '
      'expansion, until Kateregga\'s accession (c. 1644).',
      '自穆隆多即位（约1555年）起：杰姆巴、苏纳一世与塞卡马尼亚时自尼奥罗之战中恢复，金布圭之初次扩张之战，至卡特雷加即位（约1644年）止。'),
    P(1644, 1734, 'Kateregga to Ndawula', '卡特雷加至恩达武拉',
      'From Kateregga\'s accession (c. 1644): the conquests of Gomba, Butambala and parts of Singo, appointed chiefs over conquered lands, Juuko, '
      'Kayemba and Tebandeke, until Ndawula\'s death (c. 1734).',
      '自卡特雷加即位（约1644年）起：征服贡巴、布坦巴拉与辛戈部分地区，于所征服之地委任酋长，尤科、卡耶姆巴与特班德克，至恩达武拉卒（约1734年）止。'),
    P(1734, 1814, 'Mawanda to Semakookiro', '马万达至塞马库基罗',
      'From Kagulu and Mawanda (c. 1734): the conquest of Kyaggwe and Bulemezi, the princes\' wars, Jjunju\'s conquest of Buddu and the tributary '
      'Kooki, until Semakookiro\'s death (c. 1814).',
      '自卡古卢与马万达（约1734年）起：征服基亚圭与布莱梅齐，诸王子之战，琼朱征服布杜与纳贡之库基，至塞马库基罗卒（约1814年）止。'),
    P(1814, 1856, 'Kamaanya and Suuna II', '卡马尼亚与苏纳二世',
      'From Kamaanya\'s accession (1814): raids on Busoga and Nkore, the war canoes on the lake, the arrival of the coastal traders (1844), until '
      'Suuna II\'s death (1856).',
      '自卡马尼亚即位（1814年）起：袭掠布索加与恩科莱，湖上战舟，沿海商人之到来（1844年），至苏纳二世卒（1856年）止。'),
    P(1856, 1884, 'Muteesa I', '穆特萨一世',
      'From Muteesa I\'s accession (October 1856): Speke and Grant at his court (1862), Stanley (1875), the Protestant and Catholic missions '
      '(1877–1879) and Islam at court, until his death (24 October 1884).',
      '自穆特萨一世即位（1856年10月）起：斯皮克与格兰特至其宫廷（1862年），斯坦利（1875年），新教与天主教传教团（1877—1879年）与宫廷之伊斯兰教，至其卒（1884年10月24日）止。'),
    P(1884, 1891, 'Mwanga II and the wars of religion', '姆万加二世与宗教战争',
      'From Mwanga II\'s accession (24 October 1884): the killing of Bishop Hannington and the converts (1885–1886), his overthrow by the '
      'Christian and Muslim parties (1888), Kiweewa and Kalema, his return (1889) and Lugard\'s treaty, until Lugard led the Ganda army against '
      'Kabalega (1891) (D2 a).',
      '自姆万加二世即位（1884年10月24日）起：杀汉宁顿主教与诸皈依者（1885—1886年），为基督徒与穆斯林两派所逐（1888年），基韦瓦与卡莱马，其复位（1889年）与卢加德之条约，至卢加德率干达军攻'
      '卡巴雷加（1891年）止（D2 a）。', short=('seven years from Mwanga II\'s accession to the R4 end', '自姆万加二世即位至R4终止七年'))],
    source=SRC[BUG], reason='S328: re-cut under §1a by reigns and wars; start c. 1374 (D1 a), end 1891 (D2 a)')
PH[BUN] = d.rephase(BUN, [
    P(1500, 1710, 'Early Babiito kings', '早期巴比托诸王',
      'From the Babiito founding (16th century, tradition): Rukidi\'s successors, Olimi I\'s raids into Rwanda and Nkore at the time of the Biharwe '
      'eclipse and his war on Buganda, Bunyoro the greatest power of the region, until Olimi III\'s accession (c. 1710).',
      '自巴比托立国（16世纪，传说）起：鲁基迪之继任者，比哈尔韦日食时奥利米一世袭掠卢旺达与恩科莱及其攻布干达之战，布尼奥罗为本区最强之国，至奥利米三世即位（约1710年）止。',
      long_=('the kings before Olimi III are known only from the genealogy and are not entered (S36), so the phase is not divided', '奥利米三世以前诸王仅见于世系，未录（S36），故不再分段')),
    P(1710, 1786, 'Olimi III to Olimi IV', '奥利米三世至奥利米四世',
      'From Olimi III\'s accession (c. 1710): Duhaga\'s long reign, the loss of Buddu and Kooki to Buganda and Bwohe\'s breakaway Kooki, until '
      'Nyamutukura\'s accession (1786).',
      '自奥利米三世即位（约1710年）起：杜哈加之长期在位，布杜与库基失于布干达，布沃赫之库基自立，至尼亚穆图库拉即位（1786年）止。'),
    P(1786, 1852, 'Nyamutukura and the secession of Toro', '尼亚穆图库拉与托罗之分离',
      'From Nyamutukura Kyebambe III\'s accession (1786): Kaboyo\'s secession of Toro with the salt works (c. 1830), Nyabongo II and Olimi V, until '
      'Kamurasi\'s accession (1852).',
      '自尼亚穆图库拉·基耶班贝三世即位（1786年）起：卡博约携盐场以托罗分离（约1830年），尼亚邦戈二世与奥利米五世，至卡穆拉西即位（1852年）止。'),
    P(1852, 1869, 'Kamurasi', '卡穆拉西',
      'From Kamurasi Kyebambe IV\'s accession (1852): the ivory trade with the Khartoum traders, Speke and Grant (1862) and Baker (1864) at his '
      'court, until his death (1869).',
      '自卡穆拉西·基耶班贝四世即位（1852年）起：与喀土穆商人之象牙贸易，斯皮克与格兰特（1862年）及贝克（1864年）至其宫廷，至其卒（1869年）止。'),
    P(1869, 1894, 'Kabalega', '卡巴雷加',
      'From Kamurasi\'s death and the war of succession (1869): Kabalega\'s victory over Kabigumire, Baker\'s defeat at Masindi (1872), the '
      'Abarusura standing army, the reconquest of Toro, until the British invasion (1894).',
      '自卡穆拉西卒与继承之战（1869年）起：卡巴雷加胜卡比古米雷，贝克败于马辛迪（1872年），阿巴鲁苏拉常备军，收复托罗，至英国入侵（1894年）止。')],
    source=SRC[BUN], reason='S328: re-cut under §1a by reigns')
PH[RWA] = d.rephase(RWA, [
    P(1650, 1700, 'Ndori and the founding of the kingdom', '恩多里与立国',
      'From Ruganzu II Ndori (c. 1650): the coalition with the ritual kings, the ubuhake contract and the hereditary armies, the reigns grouped '
      'under Mutara Semugeshi and Kigeli Nyamuheshera, until Gisanura (c. 1700).',
      '自鲁甘祖二世·恩多里（约1650年）起：与仪式性国王之联盟，乌布哈克契约与世袭军队，归于穆塔拉·塞穆格希与基加利·尼亚穆赫谢拉名下之诸王，至吉萨努拉（约1700年）止。'),
    P(1700, 1770, 'Gisanura to Rwaka', '吉萨努拉至鲁瓦卡',
      'From Mibambwe II Gisanura (c. 1700): government from the court and the armies, the dealings with Bugesera and Burundi under Mazimpaka, '
      'Rwaka\'s reign, until Rujugira\'s accession (1770).',
      '自米班布韦二世·吉萨努拉（约1700年）起：宫廷与军队之治理，马津帕卡时与布格塞拉及布隆迪之往来，鲁瓦卡在位，至鲁朱吉拉即位（1770年）止。'),
    P(1770, 1796, 'Rujugira and Ndabarasa', '鲁朱吉拉与恩达巴拉萨',
      'From Cyilima II Rujugira\'s accession (1770): the wars with Burundi, Gisaka and Ndorwa, armies stationed on the frontiers, Kigeli III '
      'Ndabarasa\'s conquest of Ndorwa, until Sentabyo\'s accession (1796).',
      '自奇利马二世·鲁朱吉拉即位（1770年）起：与布隆迪、吉萨卡及恩多尔瓦之战，边境驻军，基加利三世·恩达巴拉萨征服恩多尔瓦，至森塔比奥即位（1796年）止。'),
    P(1796, 1867, 'Sentabyo, Gahindiro and Rwogera', '森塔比奥、加欣迪罗与鲁沃杰拉',
      'From Mibambwe III Sentabyo\'s accession (1796): the partition of Bugesera with Burundi, the rise of the great families under Gahindiro, the '
      'annexation of Gisaka under Rwogera, until Rwabugiri\'s accession (1867).',
      '自米班布韦三世·森塔比奥即位（1796年）起：与布隆迪瓜分布格塞拉，加欣迪罗时大家族之兴起，鲁沃杰拉时并吉萨卡，至鲁瓦布吉里即位（1867年）止。'),
    P(1867, 1895, 'Kigeli IV Rwabugiri', '基加利四世·鲁瓦布吉里',
      'From Rwabugiri\'s accession (1867): conscription and new standing armies, the conquests in the west and north, the redistribution of land and '
      'the uburetwa labour, campaigns against Nkore and Bushi, von Götzen\'s visit (1894), until his death (September 1895).',
      '自鲁瓦布吉里即位（1867年）起：征兵与新常备军，西部与北部之征服，土地再分配与乌布雷特瓦劳役，攻恩科莱与布希，冯·格岑来访（1894年），至其卒（1895年9月）止。'),
    P(1895, 1897, 'Rutarindwa and the Rucunshu coup', '鲁塔林德瓦与鲁昆舒政变',
      'From Rutarindwa\'s accession (September 1895): the defeat by the Free State at Shangi (1896), the Rucunshu coup and Musinga\'s accession under '
      'the regency of Kanjogera and Kabare (December 1896), until Ramsay\'s letter of protection (1897).',
      '自鲁塔林德瓦即位（1895年9月）起：尚吉败于自由邦（1896年），鲁昆舒政变与穆辛加于坎乔杰拉与卡巴雷摄政下即位（1896年12月），至拉姆齐之保护书（1897年）止。',
      short=('two years between Rwabugiri\'s death and the R4 end', '自鲁瓦布吉里卒至R4终止二年'))],
    source=SRC[RWA], reason='S328: re-cut under §1a by reigns on Vansina\'s chronology; start c. 1650 (D3 a)')
PH[BDI] = d.rephase(BDI, [
    P(1680, 1739, 'Ntare Rushatsi and Mwezi III', '恩塔雷·鲁沙齐与姆韦齐三世',
      'From Ntare Rushatsi (c. 1680): the unification of the northern and southern centres, the war with Bugesera at Mbuye, Mwezi III Ndagushimiye, '
      'until Mutaga III\'s accession (c. 1739).',
      '自恩塔雷·鲁沙齐（约1680年）起：南北两中心之统一，与布格塞拉战于姆布耶，姆韦齐三世·恩达古希米耶，至穆塔加三世即位（约1739年）止。'),
    P(1739, 1796, 'Mutaga III and Mwambutsa III', '穆塔加三世与姆万布察三世',
      'From Mutaga III Senyamwiza\'s accession (c. 1739): the Ganwa lineages and the wars with Rwanda, Mwambutsa III Serushambo, until Ntare IV\'s '
      'accession (c. 1796).',
      '自穆塔加三世·森亚姆维扎即位（约1739年）起：加恩瓦诸支与对卢旺达之战，姆万布察三世·塞鲁尚博，至恩塔雷四世即位（约1796年）止。'),
    P(1796, 1850, 'Ntare IV Rugamba', '恩塔雷四世·鲁甘巴',
      'From Ntare IV Rutaganzwa Rugamba\'s accession (c. 1796): the conquest of smaller kingdoms, the partition of Bugesera with Rwanda, lands taken '
      'in Buha, his sons of the Batare lineage set over the new lands, until his death (c. 1850).',
      '自恩塔雷四世·鲁塔甘兹瓦·鲁甘巴即位（约1796年）起：征服诸小国，与卢旺达瓜分布格塞拉，取布哈之地，以巴塔雷支诸子治新地，至其卒（约1850年）止。'),
    P(1850, 1903, 'Mwezi IV Gisabo', '姆韦齐四世·吉萨博',
      'From Mwezi IV Gisabo\'s accession (c. 1850): the regency of Ndivyariye, the struggle with the Batare, the Bezi fiefs, the victory over '
      'Rumaliza (1884), the German post and the risings of Maconco and Kilima, until the treaty of Kiganda (1903).',
      '自姆韦齐四世·吉萨博即位（约1850年）起：恩迪维亚里耶摄政，与巴塔雷之争，贝齐之封地，胜鲁马利扎（1884年），德国哨所与马孔科及基利马之起事，至基甘达条约（1903年）止。')],
    source=SRC[BDI], reason='S328: re-cut under §1a by reigns')


# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added and deleted (a source on every row)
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
def dele(pid_, rid, reason):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, source=SRC[pid_], reason='S328: ' + reason)
    N_DEL += 1
KA, OK, MW, OG, RGT = 'title.kabaka', 'title.omukama', 'title.mwami', 'title.omugabe', 'title.regent_shezheng'

# --- Buganda: enwiki's list (Kagwa's order with the reckoned dates) against WorldStatesmen (dated from 1740)
dele(BUG, 'R024250', 'Kato Kintu: before the span start (c. 1374); the founder of Kagwa\'s list, relegated with Chwa I to prehistory or myth by the scholars since Johnston (Wrigley) (D1 a)')
dele(BUG, 'R024251', 'Chwa I: before the span start (c. 1374); the second king of Kagwa\'s list, relegated to prehistory with Kato Kintu (D1 a)')
RK = (' (enwiki\'s list; reckoned from the kinglist and the eclipse anchors; WorldStatesmen gives no dates before 1740)', '（英文维基王表；据王表与日食定点推算；WorldStatesmen 1740年以前无年代）')
for rid, s, e, nen, nzh in [
        ('R013062', 1374, 1404, 'Kimera, the first king the scholars accept (D1 a)', '基梅拉，学者所公认之首位国王（D1 a）'),
        ('R013063', 1404, 1434, 'Ttembo', '滕博'), ('R013064', 1434, 1464, 'Kiggala, first reign', '基加拉，第一次在位'),
        ('R013065', 1464, 1484, 'Kiyimba', '基因巴'), ('R013066', 1484, 1494, 'Kiggala, second reign', '基加拉，第二次在位'),
        ('R013067', 1494, 1524, 'Kayima', '卡伊马'), ('R013068', 1524, 1554, 'Nakibinge, killed fighting the Nyoro invaders; a brief interregnum followed', '纳基宾格，抗尼奥罗入侵者而战死；其后短暂空位'),
        ('R013069', 1555, 1564, 'Mulondo', '穆隆多'), ('R013070', 1564, 1584, 'Jemba', '杰姆巴'), ('R013071', 1584, 1614, 'Suuna I', '苏纳一世'),
        ('R013072', 1614, 1634, 'Sekamaanya', '塞卡马尼亚'), ('R013073', 1634, 1644, 'Kimbugwe', '金布圭'), ('R013074', 1644, 1674, 'Kateregga', '卡特雷加'),
        ('R013075', 1674, 1680, 'Mutebi I', '穆特比一世'), ('R013076', 1680, 1690, 'Juuko', '尤科'), ('R013077', 1690, 1704, 'Kayemba', '卡耶姆巴'),
        ('R013078', 1704, 1724, 'Tebandeke', '特班德克'), ('R013079', 1724, 1734, 'Ndawula', '恩达武拉'), ('R013080', 1734, 1736, 'Kagulu', '卡古卢'),
        ('R013081', 1736, 1738, 'Kikulwe', '基库卢韦'), ('R013082', 1738, 1740, 'Mawanda', '马万达')]:
    chk(BUG, rid, s, e, DP, nen + RK[0], nzh + RK[1], KA, sp=CA, ep=CA)
WSB = (' (enwiki and WorldStatesmen agree)', '（英文维基与WorldStatesmen一致）')
chk(BUG, 'R013083', 1740, 1741, PB, '"Ndugwa I" in enwiki\'s list, Mwanga I in its navigation box and in WorldStatesmen' + WSB[0], '英文维基王表作“恩杜瓜一世”，其导航框与WorldStatesmen作姆万加一世' + WSB[1], KA, sp=CA, ep=CA,
    alt_name_en='Ndugwa I', alt_name_zh='恩杜瓜一世')
for rid, s, e, nen, nzh in [('R013084', 1741, 1750, 'Namuggala', '纳穆加拉'), ('R013085', 1750, 1780, 'Kyabaggu', '基亚巴古'),
                            ('R013086', 1780, 1797, 'Jjunju, conqueror of Buddu; WorldStatesmen to 1796', '琼朱，布杜之征服者；WorldStatesmen作至1796年'),
                            ('R013087', 1797, 1814, 'Semakookiro; WorldStatesmen from 1796', '塞马库基罗；WorldStatesmen作1796年起')]:
    chk(BUG, rid, s, e, PB, nen + WSB[0], nzh + WSB[1], KA, sp=CA, ep=CA)
chk(BUG, 'R013088', 1814, 1832, DP, 'Kamaanya; to 1836 in WorldStatesmen', '卡马尼亚；WorldStatesmen作至1836年', KA)
chk(BUG, 'R013089', 1832, 1856, DP, 'Suuna II; from 1836 in WorldStatesmen; died October 1856', '苏纳二世；WorldStatesmen作1836年起；1856年10月卒', KA)
chk(BUG, 'R013090', 1856, 1884, CT, 'Muteesa I, October 1856 – 24 October 1884 (WorldStatesmen)', '穆特萨一世，1856年10月—1884年10月24日（WorldStatesmen）', KA, ep=XA)
chk(BUG, 'R013091', 1884, 1888, CT, 'Mwanga II, first reign, 24 October 1884 – 10 September 1888, overthrown by the Christian and Muslim parties', '姆万加二世第一次在位，1884年10月24日—1888年9月10日，为基督徒与穆斯林两派所逐', KA, sp=XA, ep=XA)
chk(BUG, 'R013092', 1888, 1888, CT, 'Kiweewa, 10 September – 21 October 1888, the first-born prince raised by the coalition and deposed by the Muslims', '基韦瓦，1888年9月10日—10月21日，联盟所立之长子，为穆斯林所废', KA, sp=XA, ep=XA)
chk(BUG, 'R013093', 1888, 1889, CT, 'Kalema, 21 October 1888 – 5 October 1889, king of the Muslim party', '卡莱马，1888年10月21日—1889年10月5日，穆斯林派之王', KA, sp=XA, ep=XA)
chk(BUG, 'R013094', 1889, 1891, CT, 'Mwanga II, second reign from 5 October 1889; to the end of the span (1891, D2 a); deposed by the British 9 August 1897', '姆万加二世第二次在位，1889年10月5日起；至本时段末（1891年，D2 a）；1897年8月9日为英国所废', KA, sp=XA)

# --- Bunyoro: enwiki's list and WorldStatesmen agree from Olimi III
WSN = (' (enwiki and WorldStatesmen)', '（英文维基与WorldStatesmen）')
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R015492', 1710, 1731, CA, YR, PB, 'Olimi III Isansa', '奥利米三世·伊桑萨'),
        ('R015493', 1731, 1782, YR, CA, PB, 'Duhaga I Cwa Mujwiga', '杜哈加一世·奇瓦·穆朱维加'),
        ('R015494', 1782, 1786, CA, YR, PB, 'Olimi IV Kasoma', '奥利米四世·卡索马'),
        ('R015495', 1786, 1835, YR, YR, PB, 'Nyamutukura Kyebambe III; Toro seceded under his son Kaboyo', '尼亚穆图库拉·基耶班贝三世；托罗于其子卡博约治下分离'),
        ('R015496', 1835, 1848, YR, YR, PB, 'Nyabongo II Mugenyi', '尼亚邦戈二世·穆杰尼'),
        ('R015497', 1848, 1852, YR, YR, PB, 'Olimi V Rwakabale', '奥利米五世·鲁瓦卡巴莱'),
        ('R015498', 1852, 1869, YR, YR, CT, 'Kyebambe IV Kamurasi; met Speke and Grant (1862)', '基耶班贝四世·卡穆拉西；会见斯皮克与格兰特（1862年）'),
        ('R015499', 1869, 1894, YR, YR, PB, 'Cwa II Kabalega; from 1870 in enwiki\'s article; to the end of the span (1894); fought on from Acholi until his capture (9 April 1899)', '奇瓦二世·卡巴雷加；英文维基传记作1870年起；至本时段末（1894年）；自阿乔利抗战至被俘（1899年4月9日）')]:
    chk(BUN, rid, s, e, cert, nen + WSN[0], nzh + WSN[1], OK, sp=sp, ep=ep)
add(BUN, 'Kabigumire', '卡比古米雷', 1869, 1873, DP, 'Rival of Kabalega in the war of succession after Kamurasi\'s death ("in rebellion" 1869–1873, WorldStatesmen; the war ended early in Kabalega\'s reign in enwiki)',
    '卡穆拉西卒后继承之战中卡巴雷加之对手（WorldStatesmen作1869—1873年“叛乱”；英文维基谓战事于卡巴雷加在位初期结束）', OK, role='rival_claimant')

# --- Rwanda: Vansina's dates (enwiki); the legacy rows carry the Kagame–Stewart dates of WorldStatesmen
for rid, nm in [('R009908', 'Ruganzu I Bwimba'), ('R009909', 'Cyilima I Rugwe'), ('R009910', 'Kigeli I Mukobanya'), ('R009911', 'Mibambwe I Sekarongoro I Mutabazi'),
                ('R009912', 'Yuhi II Gahima II'), ('R009913', 'Ndahiro II Cyamatare')]:
    dele(RWA, rid, f'{nm}: a king of the court chronology before Ruganzu II Ndori, whom Vansina treats as imaginary; before the span start (c. 1650) (D3 a)')
VK = lambda k: (f' (Vansina 2004, through enwiki; Kagame/Stewart and WorldStatesmen {k})', f'（范西纳2004年，据英文维基；卡加梅/斯图尔特与WorldStatesmen作{k}）')
v = VK('c. 1600–1624'); chk(RWA, 'R009914', 1650, '', DP, 'Ruganzu II Ndori, founder of the Nyiginya kingdom; end of reign undated' + v[0], '鲁甘祖二世·恩多里，尼吉尼亚王国之开创者；在位终年无考' + v[1], MW, sp=CA, ep=UN)
v = VK('c. 1624–1648'); chk(RWA, 'R009915', 1675, 1675, DP, 'Mutara I Semugeshi, between Ndori and Gisanura, undated; Vansina reads the name as standing for two or three kings' + v[0], '穆塔拉一世·塞穆格希，介于恩多里与吉萨努拉之间，无年代；范西纳以此名或指二三位国王' + v[1], MW, sp=FL, ep=FL)
v = VK('c. 1648–1672'); chk(RWA, 'R009916', '', 1700, DP, 'Kigeli II Nyamuheshera; start of reign undated' + v[0], '基加利二世·尼亚穆赫谢拉；即位年无考' + v[1], MW, sp=UN, ep=CA)
for rid, s, e, sp, k, nen, nzh in [
        ('R009917', 1700, 1735, CA, 'c. 1672–1696', 'Mibambwe II Sekarongoro II Gisanura', '米班布韦二世·塞卡龙戈罗二世·吉萨努拉'),
        ('R009918', 1735, 1766, YR, 'c. 1696–1720', 'Yuhi III Mazimpaka', '尤希三世·马津帕卡'),
        ('R009919', 1766, 1770, YR, 'c. 1720–1744', 'Kalemera Rwaka Ntagara', '卡莱梅拉·鲁瓦卡·恩塔加拉'),
        ('R009920', 1770, 1786, YR, 'c. 1744–1768', 'Cyilima II Rujugira', '奇利马二世·鲁朱吉拉'),
        ('R009921', 1786, 1796, YR, 'c. 1768–1792', 'Kigeli III Ndabarasa', '基加利三世·恩达巴拉萨'),
        ('R009922', 1796, 1801, YR, 'c. 1792–1797', 'Mibambwe III Mutabazi II Sentabyo', '米班布韦三世·穆塔巴齐二世·森塔比奥'),
        ('R009923', 1801, 1845, YR, 'c. 1797–1830', 'Yuhi IV Gahindiro', '尤希四世·加欣迪罗'),
        ('R009924', 1845, 1867, YR, 'c. 1830–1853', 'Mutara II Rwogera', '穆塔拉二世·鲁沃杰拉')]:
    v = VK(k); chk(RWA, rid, s, e, DP, nen + v[0], nzh + v[1], MW, sp=sp)
v = VK('1853 – November 1895'); chk(RWA, 'R009925', 1867, 1895, DP, 'Kigeli IV Rwabugiri; died September 1895' + v[0], '基加利四世·鲁瓦布吉里；1895年9月卒' + v[1], MW, ep=XA)
chk(RWA, 'R009926', 1895, 1896, PB, 'Mibambwe IV Rutarindwa, September 1895 – December 1896 (enwiki; November 1895 in WorldStatesmen), killed in the Rucunshu coup', '米班布韦四世·鲁塔林德瓦，1895年9月—1896年12月（英文维基；WorldStatesmen作1895年11月起），死于鲁昆舒政变', MW, sp=XA, ep=XA)
chk(RWA, 'R009927', 1896, 1897, CT, 'Yuhi V Musinga, from December 1896 (enwiki and WorldStatesmen); to the end of the span (1897); deposed by the Belgians 12 November 1931', '尤希五世·穆辛加，1896年12月起（英文维基与WorldStatesmen）；至本时段末（1897年）；1931年11月12日为比利时所废', MW, sp=XA)
add(RWA, 'Kanjogera', '坎乔杰拉', 1896, 1897, PB, 'Queen mother (Nyirayuhi V), widow of Rwabugiri, regent for her son Musinga with her brother Kabare after the Rucunshu coup (WorldStatesmen: regency December 1896 – 1916); to the end of the span',
    '王太后（尼拉尤希五世），鲁瓦布吉里之遗孀，鲁昆舒政变后与其兄弟卡巴雷为其子穆辛加摄政（WorldStatesmen：摄政1896年12月—1916年）；至本时段末', RGT, sp=XA, role='regent', alt_name_en='Nyirayuhi V Kanjogera', alt_name_zh='尼拉尤希五世·坎乔杰拉')
add(RWA, 'Kabare', '卡巴雷', 1896, 1897, PB, 'Chief of the Bega clan, brother of Kanjogera, leader of the Rucunshu coup and regent with her (WorldStatesmen); to the end of the span',
    '贝加氏族之首，坎乔杰拉之兄弟，鲁昆舒政变之首领，与其同为摄政（WorldStatesmen）；至本时段末', RGT, sp=XA, role='regent')

# --- Burundi: the modern genealogy (enwiki) = WorldStatesmen
WSD = (' (the modern genealogy in enwiki and WorldStatesmen)', '（英文维基现代世系与WorldStatesmen）')
for rid, s, e, nen, nzh in [('R016086', 1680, 1709, 'Ntare III Rushatsi (Ntare I of the traditional cycles), founder', '恩塔雷三世·鲁沙齐（传统轮次之恩塔雷一世），开创者'),
                            ('R016087', 1709, 1739, 'Mwezi III Ndagushimiye', '姆韦齐三世·恩达古希米耶'),
                            ('R016088', 1739, 1767, 'Mutaga III Senyamwiza Mutamo', '穆塔加三世·森亚姆维扎·穆塔莫'),
                            ('R016089', 1767, 1796, 'Mwambutsa III Serushambo Butama (Mbariza)', '姆万布察三世·塞鲁尚博·布塔马（姆巴里扎）'),
                            ('R016090', 1796, 1850, 'Ntare IV Rutaganzwa Rugamba', '恩塔雷四世·鲁塔甘兹瓦·鲁甘巴')]:
    chk(BDI, rid, s, e, DP, nen + WSD[0], nzh + WSD[1], MW, sp=CA, ep=CA)
chk(BDI, 'R016091', 1850, 1903, PB, 'Mwezi IV Gisabo; 1852 in enwiki\'s "Kingdom of Burundi"; to the end of the span (1903); reigned under German rule until his death (21 August 1908)' + WSD[0],
    '姆韦齐四世·吉萨博；英文维基《布隆迪王国》作1852年；至本时段末（1903年）；德国统治下在位至卒（1908年8月21日）' + WSD[1], MW, sp=CA)
add(BDI, 'Ndivyariye', '恩迪维亚里耶', 1852, '', DP, 'Elder brother of Mwezi IV and regent in his minority ("Ndivarije, c.1852 – 185.", WorldStatesmen); his sons and grandsons later led revolts against Mwezi',
    '姆韦齐四世之兄，其年幼时之摄政（WorldStatesmen：“恩迪瓦里杰，约1852—185.”）；其子孙后屡起反抗姆韦齐', RGT, sp=CA, ep=UN, role='regent', alt_name_en='Ndivarije', alt_name_zh='恩迪瓦里杰')

# --- Nkore: Stewart's list (enwiki) and WorldStatesmen; reigns before Mutambuka by generation counts
WSK = (' (WorldStatesmen; Stewart\'s generation dates in enwiki)', '（WorldStatesmen；英文维基斯图尔特之世代年代）')
for en, zh, s, e, sp, ep, cert, nen, nzh, role in [
        ('Ntare IV Kitabanyoro', '恩塔雷四世·基塔巴尼奥罗', 1699, 1727, CA, YR, DP, '"The Nyoro-slayer", who ended the Nyoro occupation; c. 1699–1727 in both lists', '“尼奥罗克星”，结束尼奥罗之占领；两表皆作约1699—1727年', 'monarch'),
        ('Macwa', '马奇瓦', 1727, 1755, YR, CA, DP, 'c. 1727–1755 in both lists', '两表皆作约1727—1755年', 'monarch'),
        ('Rwabirere', '鲁瓦比雷雷', 1755, '', CA, UN, DP, 'From c. 1755; with Karara and Karaiga (Stewart: joint rulers of one generation, c. 1755–1783; their order and years are not known)', '约1755年起；与卡拉拉、卡赖加同代（斯图尔特：同代共治，约1755—1783年；其次序与年代无考）', 'monarch'),
        ('Kahaya I Nyamwanga', '卡哈亚一世·尼亚姆万加', '', 1783, UN, CA, DP, 'Died 1775 or 1783 (WorldStatesmen); first enlarged Nkore\'s borders (Morris)', '1775年或1783年卒（WorldStatesmen）；首拓恩科莱疆界（莫里斯）', 'monarch'),
        ('Nyakashaija', '尼亚卡沙伊贾', 1783, '', YR, UN, DP, 'From 1783; Bwarenga followed him (Stewart: Kahaya I, Nyakashaija and Bwarenga one generation, c. 1783–1811)', '1783年起；其后为布瓦伦加（斯图尔特：卡哈亚一世、尼亚卡沙伊贾与布瓦伦加同代，约1783—1811年）', 'monarch'),
        ('Rwebishengye', '鲁韦比申杰', '', 1811, UN, YR, DP, 'To 1811 (WorldStatesmen; Stewart c. 1811–1839); carried the expansion on (Morris)', '至1811年（WorldStatesmen；斯图尔特作约1811—1839年）；继续扩张（莫里斯）', 'monarch'),
        ('Kayungu', '卡雍古', 1811, '', YR, UN, DP, 'From 1811; the regent Rwanga followed (WorldStatesmen)', '1811年起；其后为摄政鲁万加（WorldStatesmen）', 'monarch'),
        ('Gasyonga I', '加西翁加一世', '', 1839, UN, YR, DP, 'Died 1839 (WorldStatesmen)', '1839年卒（WorldStatesmen）', 'monarch'),
        ('Mutambuka', '穆坦布卡', 1839, 1867, YR, YR, DP, 'Died 1867 (WorldStatesmen; 1870 in enwiki\'s "Buganda")', '1867年卒（WorldStatesmen；英文维基《布干达》作1870年）', 'monarch'),
        ('Ntare V Rugingiza', '恩塔雷五世·鲁金吉扎', 1867, 1895, YR, YR, PB, 'Won the succession war against Buganda\'s candidate; held Buhweju, Igara and Buzimba as vassals; died 1895', '于继承之战中胜布干达所支持者；以布韦朱、伊加拉与布津巴为附庸；1895年卒', 'monarch'),
        ('Kahitsi', '卡希齐', 1895, 1895, YR, YR, DP, 'Eria Kahitsi, son of Mutambuka, seized the throne at Ntare V\'s death and was driven out by Mbaguta\'s party (WorldStatesmen: regent 1895–1897)', '穆坦布卡之子埃里亚·卡希齐于恩塔雷五世卒时夺位，为姆巴古塔一派所逐（WorldStatesmen：摄政1895—1897年）', 'rival_claimant'),
        ('Kahaya II', '卡哈亚二世', 1895, 1898, YR, XA, PB, 'Installed by Mbaguta in 1895 (enwiki "Kahaya II"; 1897 in WorldStatesmen); to the end of the span (1898); omugabe of Ankole until 1944', '1895年由姆巴古塔所立（英文维基《卡哈亚二世》；WorldStatesmen作1897年）；至本时段末（1898年）；为安科莱之奥穆加贝至1944年', 'monarch')]:
    add(NKO, en, zh, s, e, cert, nen + WSK[0], nzh + WSK[1], OG, sp=sp, ep=ep, role=role)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {BUG: [(1374, 1891, CA, YR)], BUN: [(1500, 1894, CE, YR)], RWA: [(1650, 1897, CA, YR)], BDI: [(1680, 1903, CA, YR)], NKO: [(1699, 1898, CA, XA)]}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in SPANS[pid_]:
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
AT = {
    BUG: [('language', 'lang.luganda', 'predominant', 'Luganda', '卢干达语', CT), ('religion', 'rel.baganda_religion', 'official', 'The lubaale cults of the kabaka and the clans', '卡巴卡与诸氏族之卢巴莱崇拜', PB),
          ('ethnic_group', 'eth.baganda', 'ruling', 'The Baganda and their royal clan', '巴干达人及其王族', CT)],
    BUN: [('language', 'lang.nyoro', 'predominant', 'Runyoro', '尼奥罗语', CT), ('religion', 'rel.nyoro_religion', 'official', 'The Chwezi spirit cults (kubandwa)', '奇韦齐神灵崇拜（库班德瓦）', PB),
          ('ethnic_group', 'eth.nyoro', 'ruling', 'The Banyoro under the Babiito', '巴比托治下之巴尼奥罗人', CT)],
    RWA: [('language', 'lang.kinyarwanda', 'predominant', 'Kinyarwanda', '卢旺达语', CT), ('religion', 'rel.traditional_rwandan_religion', 'official', 'The cult of Imana, the royal rituals of the abiru and the kubandwa', '伊玛纳崇拜、阿比鲁之王室仪式与库班德瓦', PB),
          ('ethnic_group', 'eth.tutsi', 'ruling', 'The Nyiginya and the Tutsi lineages of the court', '尼吉尼亚家族与宫廷之图西世系', PB), ('ethnic_group', 'eth.hutu', 'majority', 'The Hutu cultivators, the majority', '胡图农人，占多数', PB)],
    BDI: [('language', 'lang.kirundi', 'predominant', 'Kirundi', '基隆迪语', CT), ('religion', 'rel.burundian_traditional_religion', 'official', 'The cult of Imana and the royal Muganuro festival', '伊玛纳崇拜与王室穆加努罗节', PB),
          ('ethnic_group', 'eth.ganwa', 'ruling', 'The Ganwa princely lineages', '加恩瓦王族诸支', CT), ('ethnic_group', 'eth.hutu', 'majority', 'The Hutu cultivators, the majority', '胡图农人，占多数', PB)],
    NKO: [('language', 'lang.nkore', 'predominant', 'Runyankore', '恩科莱语', CT), ('religion', 'rel.african_traditional', 'official', 'The cults of Wamara, Ruhinda and the royal drum Bagyendanwa', '瓦马拉、鲁欣达与王鼓巴詹丹瓦之崇拜', PB),
          ('ethnic_group', 'eth.banyankole', 'ruling', 'The Hinda royal clan among the Hima pastoralists', '希马牧人中之欣达王族', PB)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
for pid_, nen, nzh in [(BUG, 'Kabakas chosen among the princes, with the katikkiro and appointed chiefs (bakungu, batongole) beside the clan heads', '自诸王子中择立之卡巴卡，设卡蒂基罗与委任酋长（巴昆古、巴通戈莱），并有氏族首领'),
                       (BUN, 'Omukamas of the Babiito with territorial chiefs and, under Kabalega, the Abarusura standing army', '巴比托之奥穆卡马，设地方酋长，卡巴雷加时设阿巴鲁苏拉常备军'),
                       (RWA, 'Abami with the queen mother, the abiru ritualists and the chiefs of land, cattle and armies', '阿巴米与王太后、阿比鲁仪式官及土地、牛群与军队之酋长'),
                       (BDI, 'Abami ruling the centre directly, with Ganwa princes holding the outer provinces', '阿巴米直辖中心，加恩瓦王子据外省'),
                       (NKO, 'Abagabe with the emitwe war-leaders and the enganzi favourite', '阿巴加贝与埃米特韦军事首领及恩甘齐宠臣')]:
    s, e, sp, ep = SPANS[pid_][0]
    A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(BUN, 'capital', 'place.masindi', 'seat', 1850, 1872, 'Masindi, the royal enclosure of Kamurasi and of Kabalega until Baker\'s war (WorldStatesmen: Masindi c. 1850); the kings\' enclosures moved with each reign', '马辛迪，卡穆拉西与卡巴雷加之王宫至贝克之战（WorldStatesmen：约1850年马辛迪）；王宫随每代迁徙', cert=DP, sp=CA)
A(BUG, 'capital', 'place.mengo', 'seat', 1890, 1891, 'Mengo, Mwanga II\'s capital from 1890 (WorldStatesmen; Nabulagala 1882–1890 and earlier enclosures moved with each reign)', '门戈，1890年起姆万加二世之都（WorldStatesmen；1882—1890年为纳布拉加拉，此前王宫随每代迁徙）', cert=PB)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (BUG, 'alternative', 'Kingdom of Buganda', '布干达王国', 1374, 1891, 'enwiki', '英文维基'),
        (BUG, 'alternative', 'Uganda', '乌干达', 1856, 1891, 'The Swahili name used by Speke and Stanley', '斯皮克与斯坦利所用之斯瓦希里语名'),
        (BUN, 'alternative', 'Unyoro', '乌尼奥罗', 1852, 1894, 'The name used by the 19th-century travellers', '19世纪旅行者所用之名'),
        (BUN, 'alternative', 'Kitara', '基塔拉', 1500, 1894, 'The court name claimed from the Chwezi', '承自奇韦齐之宫廷名号'),
        (RWA, 'alternative', 'Nyiginya Kingdom', '尼吉尼亚王国', 1650, 1897, 'After its ruling clan (Vansina)', '以其统治氏族名之（范西纳）'),
        (RWA, 'alternative', 'Ruanda', '鲁安达', 1650, 1897, 'The German spelling', '德语拼法'),
        (BDI, 'alternative', 'Urundi', '乌隆迪', 1680, 1903, 'The Swahili and German name', '斯瓦希里语与德语之名'),
        (NKO, 'alternative', 'Ankole', '安科莱', 1699, 1898, 'The colonial name of the enlarged kingdom of 1901, used for Nkore in enwiki', '1901年扩大后王国之殖民地名称，英文维基以之称恩科莱'),
        (NKO, 'alternative', 'Ankori', '安科里', 1699, 1898, 'Stanley\'s spelling', '斯坦利之拼法')]:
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
    BUG: [(8, 1430, 'Busiro, Kyadondo and Mawokota', '布西罗、基亚东多与马沃科塔', 0.15, 1430, *NF),
          (10, 1525, 'the core counties with Busujju', '核心诸县连同布苏朱', 0.2, 1525, *NF),
          (12, 1600, 'the core counties and the first conquests', '核心诸县与初次征服之地', 0.25, 1600, *NF),
          (20, 1690, 'with Gomba, Butambala and southern Singo', '连同贡巴、布坦巴拉与南辛戈', 0.4, 1690, *NF),
          (35, 1780, 'with Kyaggwe, Bulemezi and Buddu', '连同基亚圭、布莱梅齐与布杜', 0.6, 1780, *NF),
          (45, 1835, 'the kingdom from the Nile to the Kagera', '自尼罗河至卡盖拉河之王国', 0.8, 1835, *NF),
          (50, 1870, 'the kingdom with its lake islands', '王国连同湖中诸岛', 1, 1870, 'travellers\' estimates of one to three million', '旅行者估计一百万至三百万'),
          (50, 1888, *SAME, 1, 1888, *NF)],
    BUN: [(80, 1600, 'the kingdom at its height in the 17th century (enwiki)', '17世纪鼎盛时之王国（英文维基）', 0.5, 1600, *NF),
          (60, 1750, 'without Buddu and the lands Buganda took', '不含布杜及布干达所取之地', 0.4, 1750, *NF),
          (45, 1820, 'without Kooki, and Toro breaking away', '不含库基，托罗正分离', 0.35, 1820, *NF),
          (35, 1860, 'without Toro', '不含托罗', 0.3, 1860, *NF),
          (40, 1880, 'with Toro retaken', '收复托罗', 0.35, 1880, *NF)],
    RWA: [(5, 1680, 'central Rwanda around Lake Muhazi and Nduga', '穆哈济湖周边与恩杜加之卢旺达中部', 0.15, 1680, *NF),
          (8, 1740, 'central and southern Rwanda', '卢旺达中部与南部', 0.25, 1740, *NF),
          (12, 1785, 'with Ndorwa and the eastern frontier armies', '连同恩多尔瓦与东部边防', 0.4, 1785, *NF),
          (18, 1830, 'with the share of Bugesera and Gisaka', '连同所分布格塞拉与吉萨卡', 0.8, 1830, *NF),
          (25, 1885, 'roughly the later Rwanda', '约当后来之卢旺达', 1.5, 1885, *NF),
          (25, 1896, *SAME, 1.5, 1896, *NF)],
    BDI: [(8, 1710, 'the united northern and southern centres', '统一后之南北两中心', 0.3, 1710, *NF),
          (12, 1770, 'the kingdom with the Ganwa provinces', '王国连同加恩瓦诸省', 0.5, 1770, *NF),
          (22, 1830, 'with Ntare IV\'s conquests and the share of Bugesera', '连同恩塔雷四世之征服与所分布格塞拉', 0.8, 1830, *NF),
          (27, 1880, 'roughly the later Burundi', '约当后来之布隆迪', 1, 1880, 'about one million c. 1890 (enwiki)', '约1890年约一百万（英文维基）')],
    NKO: [(6, 1740, 'Isingiro and the pastures south of Mbarara', '伊辛吉罗与姆巴拉拉以南之草原', 0.1, 1740, *NF),
          (10, 1810, 'with lands taken from Mpororo and Bunyoro', '连同自姆波罗罗与布尼奥罗所取之地', 0.15, 1810, *NF),
          (12, 1850, 'the kingdom under Mutambuka', '穆坦布卡时之王国', 0.2, 1850, *NF),
          (16, 1885, 'with Rwampara; the vassal kingdoms not counted', '连同鲁旺帕拉；附庸诸国不计', 0.25, 1885, *NF)]}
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
ev('Nyoro invasion of Buganda (16th century)', '尼奥罗入侵布干达（16世纪）', 'evt.invasion', 1554, 1554, [(BUG, 'affected', ''), (BUN, 'party', '')],
   'Bunyoro\'s armies under Olimi I invaded Buganda and killed Kabaka Nakibinge at Mulago; the Nyoro withdrew and Buganda kept its kings (Ganda tradition dates the death to c. 1554, Nyoro tradition before 1520).',
   '奥利米一世所率布尼奥罗军入侵布干达，于穆拉戈杀卡巴卡纳基宾格；尼奥罗人撤退，布干达保全其王统（干达传说定其死于约1554年，尼奥罗传说在1520年以前）。', X2(SRC[BUG], BGX), certainty=DP, start_precision=CA, end_precision=CA)
ev('Ganda conquest of Buddu', '干达征服布杜', 'evt.annexation', 1790, 1790, [(BUG, 'party', ''), (BUN, 'affected', '')],
   'Kabaka Jjunju took Buddu, the lands west of Lake Victoria, from Bunyoro late in the 18th century and made Kooki a tributary to reach the Karagwe market.',
   '卡巴卡琼朱于18世纪末自布尼奥罗取维多利亚湖以西之布杜，并以库基为纳贡国以通卡拉圭之市场。', X2(SRC[BUG], NYW), certainty=DP, start_precision=CA, end_precision=CA)
ev('Secession of Toro', '托罗之分离', 'evt.independence', 1830, 1830, [(BUN, 'affected', '')],
   'Kaboyo Olimi, eldest son of Omukama Nyamutukura, seceded with the province of Toro and its salt works and founded his own kingdom (1830 in enwiki; 1822 in WorldStatesmen).',
   '奥穆卡马尼亚穆图库拉之长子卡博约·奥利米携托罗省及其盐场分离，自立王国（英文维基作1830年；WorldStatesmen作1822年）。', SRC[BUN], certainty=DP, start_precision=CA, end_precision=CA)
ev('Battle of Masindi (1872)', '马辛迪之战（1872年）', 'evt.battle', 1872, 1872, [(BUN, 'party', ''), (EGY, 'party', '')],
   'Samuel Baker, having proclaimed the annexation of Bunyoro to Egypt at Masindi (14 May 1872), was attacked by Kabalega\'s forces (8 June 1872) and retreated to Patiko.',
   '塞缪尔·贝克于马辛迪宣布布尼奥罗并入埃及（1872年5月14日）后，遭卡巴雷加之军攻击（1872年6月8日），退往帕蒂科。', X2(SRC[BUN], WUG))
ev('Overthrow of Mwanga II (1888)', '姆万加二世之被逐（1888年）', 'evt.coup', 1888, 1888, [(BUG, 'affected', '')],
   'The Christian and Muslim parties drove Mwanga II from the capital (10 September 1888) and raised Kiweewa; the Muslims replaced him with Kalema (21 October 1888) until the Christians restored Mwanga (5 October 1889).',
   '基督徒与穆斯林两派将姆万加二世逐出都城（1888年9月10日）并立基韦瓦；穆斯林以卡莱马代之（1888年10月21日），至基督徒复立姆万加（1889年10月5日）。', X2(SRC[BUG], WUG), certainty=CT)
ev('Lugard\'s treaty with Mwanga II', '卢加德与姆万加二世之条约', 'evt.treaty', 1890, 1890, [(BUG, 'party', ''), (UK, 'party', '')],
   'Frederick Lugard of the Imperial British East Africa Company obtained Mwanga\'s signature to an agreement placing Buganda under the Company\'s protection and granting it powers over revenue, trade and justice (26 December 1890), and built a fort at Kampala.',
   '英帝国东非公司之弗雷德里克·卢加德取得姆万加签署协定，将布干达置于公司保护之下，并授以税收、贸易与司法之权（1890年12月26日），并于坎帕拉筑堡。', X2(SRC[BUG], LGX), certainty=CT)
ev('Lugard\'s campaign against Kabalega (1891)', '卢加德攻卡巴雷加之役（1891年）', 'evt.invasion', 1891, 1891, [(BUG, 'party', EN_), (BUN, 'affected', ''), (UK, 'party', '')],
   'Lugard led the Ganda army and his Sudanese against Kabalega from April 1891, fought the Nyoro on the Kanangalo, restored Kasagama in Toro (August 1891) and built a line of forts along its border.',
   '卢加德自1891年4月率干达军与其苏丹兵攻卡巴雷加，与尼奥罗人战于卡南加洛，复立卡萨加马于托罗（1891年8月），并沿其边境筑一线堡垒。', X2(SRC[BUG], LGX, WUG))
ev('Battle of Mengo (1892)', '门戈之战（1892年）', 'evt.battle', 1892, 1892, [(UK, 'party', '')],
   'Fighting between the Protestant and Catholic parties in Buganda was decided by Lugard\'s Maxim gun (24 January 1892); Mwanga fled to Bulingugwe and returned under a new treaty with the Company.',
   '布干达新教与天主教两派之战由卢加德之马克沁机枪决定（1892年1月24日）；姆万加逃往布林古圭，后依与公司之新约返回。', X2(SRC[BUG], LGX), wikidata='Q4871374', certainty=CT)
ev('British invasion of Bunyoro (1894)', '英国入侵布尼奥罗（1894年）', 'evt.invasion', 1894, 1899, [(BUN, 'affected', EN_), (UK, 'party', '')],
   'Colonel Colvile declared war on Bunyoro (1 January 1894) and with a Ganda army took the kingdom; Kabalega withdrew into Acholi and fought on until his capture with Mwanga (9 April 1899).',
   '科尔维尔上校对布尼奥罗宣战（1894年1月1日），率干达军取其国；卡巴雷加退入阿乔利，抗战至与姆万加一同被俘（1899年4月9日）。', X2(SRC[BUN], WUG), certainty=CT)
ev('Partition of Bugesera', '瓜分布格塞拉', 'evt.partition', 1799, 1799, [(RWA, 'party', ''), (BDI, 'party', '')],
   'After a drought, Ntare IV of Burundi defeated Bugesera and annexed its southern heartland while Rwandan herders and armies took the rest; the kingdom disappeared (around 1799).',
   '旱灾之后，布隆迪之恩塔雷四世击败布格塞拉并吞其南部腹地，卢旺达牧人与军队取其余；该王国遂亡（约1799年）。', X2(SRC[BDI], SRC[RWA]), certainty=DP, start_precision=CA, end_precision=CA)
ev('Battle of Rumonge (1884)', '鲁蒙格之战（1884年）', 'evt.battle', 1884, 1884, [(BDI, 'party', '')],
   'Mwezi IV led the Burundian army against the slave traders of Rumaliza on the Kivu–Tanganyika road and defeated them at Rumonge, ending their incursions into Burundi.',
   '姆韦齐四世率布隆迪军于基伍—坦噶尼喀道上抗鲁马利扎之奴隶贩子，败之于鲁蒙格，止其侵入布隆迪。', SRC[BDI], certainty=PB, start_precision=YR, end_precision=YR)
ev('Treaty of Kiganda', '基甘达条约', 'evt.treaty', 1903, 1903, [(BDI, 'affected', EN_), (GER, 'party', '')],
   'After Resident von Beringe\'s campaign with Kilima (1902–1903), Mwezi IV Gisabo submitted to German authority at Kiganda (June 1903; 24 May 1903 in WorldStatesmen); Germany recognised him as king.',
   '驻扎官冯·贝林格与基利马之征讨（1902—1903年）后，姆韦齐四世·吉萨博于基甘达臣服德国权威（1903年6月；WorldStatesmen作1903年5月24日）；德国承认其为国王。', SRC[BDI], certainty=CT)
ev('Battle of Shangi', '尚吉之战', 'evt.battle', 1896, 1896, [(RWA, 'party', ''), (CFS, 'party', '')],
   'A Congo Free State expedition advancing into south-western Rwanda defeated the army Mibambwe IV Rutarindwa sent against it at Shangi (1896); the Free State post was later withdrawn.',
   '刚果自由邦远征军进入卢旺达西南，于尚吉击败米班布韦四世·鲁塔林德瓦所遣之军（1896年）；自由邦哨所后撤回。', SRC[RWA], wikidata='Q134389533', start_precision=YR, end_precision=YR)
ev('Rucunshu coup', '鲁昆舒政变', 'evt.coup', 1896, 1896, [(RWA, 'affected', '')],
   'The Bega faction of the queen mother Kanjogera and her brother Kabare attacked Mibambwe IV Rutarindwa at Rucunshu (December 1896); he killed himself, and her son Musinga became king as Yuhi V.',
   '王太后坎乔杰拉及其兄弟卡巴雷之贝加派于鲁昆舒攻米班布韦四世·鲁塔林德瓦（1896年12月）；其自尽，坎乔杰拉之子穆辛加即位为尤希五世。', SRC[RWA], certainty=CT)
ev('Ramsay\'s letter of protection to Rwanda', '拉姆齐致卢旺达之保护书', 'evt.treaty', 1897, 1897, [(RWA, 'affected', EN_), (GER, 'party', '')],
   'Captain Hans Ramsay, chief of the Ujiji military district, came to the royal residence with officers and 100 askaris (March 1897) and handed a letter of protection and the imperial flag to a stand-in for the young Musinga.',
   '乌吉吉军区长官汉斯·拉姆齐上尉率军官与百名阿斯卡里兵至王宫（1897年3月），将保护书与帝国旗帜交予年幼穆辛加之替身。', X2(SRC[RWA], VNX), certainty=CT)
ev('Mbaguta\'s treaty with Cunningham', '姆巴古塔与坎宁安之条约', 'evt.treaty', 1894, 1894, [(NKO, 'party', ''), (UK, 'party', '')],
   'Major G. G. Cunningham, unable to see Ntare V, concluded a treaty of protection with his favourite Nuwa Mbaguta on the king\'s behalf (29 August 1894); no British officer was posted in Nkore before 1898.',
   '坎宁安少校未能谒见恩塔雷五世，乃与其宠臣努瓦·姆巴古塔代王订立保护条约（1894年8月29日）；1898年以前无英国官员驻恩科莱。', NKSRC, certainty=PB)
ev('British station at Mbarara', '英国姆巴拉拉站', 'evt.annexation', 1898, 1898, [(NKO, 'affected', EN_), (UK, 'party', '')],
   'R. J. D. Macalister established a British station at Mbarara (December 1898), from which the collectors directed Nkore\'s dealings with its neighbours until the Ankole Agreement (1901).',
   '麦卡利斯特于姆巴拉拉设英国站（1898年12月），收税官自此主导恩科莱与邻邦之往来，至安科莱协定（1901年）。', NKSRC, certainty=PB)
d.link_event('E07161', BUG, 'affected', note_en='The treaty\'s Anglo-German line placed Buganda in the British sphere', note_zh='该条约之英德分界将布干达划入英国势力范围', source=SRC[BUG])

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests of C019, C040, C056 and the records of C037, C039, C046 (D6 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.east_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S328)', reason_zh=rzh + '（S328）'))
X('Kingdom of Karagwe (c. 1450–1893)', '卡拉圭王国（约1450—1893年）', 1450, 1893, CA, YR, 'filter', RWA, X2(W, KGW, HYX),
  'Below F3 under R2 a (S322 C019; S328 D6 a). The Hinda kingdom between Rwanda and Lake Victoria was "often regarded as something of a senior '
  'entity" among the Haya kingdoms and peaked under Ndagara (c. 1820–1853) and Rumanyika (1853–1882) as a market on the caravan road, but no '
  'source read shows it holding the Haya kingdoms or others as dependants for about 25 years: Kiziba sought Buganda\'s help against the Hinda, '
  'Buganda intervened in Karagwe\'s own successions after c. 1800, and succession crises and cattle disease broke it before the Germans came. '
  'Its list is dated by generations before Ndagara. Adding Karagwe for c. 1820–1893 is the alternative (D6 b)',
  '依R2 a不符F3（S322 C019；S328 D6 a）。卢旺达与维多利亚湖之间之欣达王国于哈亚诸国中“常被视为某种居长者”，于恩达加拉（约1820—1853年）与鲁曼伊卡（1853—1882年）时作为商路市场而臻于鼎盛，'
  '然所读资料未见其以哈亚诸国或他国为附庸约25年：基齐巴求布干达助以抗欣达，约1800年后布干达干预卡拉圭本身之继承，德国人至前继承危机与牛疫已使之衰落。恩达加拉以前王表以世代推算。'
  '增补卡拉圭（约1820—1893年）为备选（D6 b）')
X('Kingdom of Toro (1830–1891)', '托罗王国（1830—1891年）', 1830, 1891, CA, XA, 'filter', BUN, X2(W, NYW, WUG),
  'Below F3 under R2 a (S322 C019; S328 D6 a). Kaboyo seceded from Bunyoro with Toro and its salt works (1830 in enwiki, 1822 in WorldStatesmen); '
  'no source read shows Toro holding other kingdoms as dependants, and from 1866 its kings followed each other in quick succession, set up and '
  'removed in the wars of Bunyoro and Buganda, until Kabalega annexed it (1876–1880). Lugard restored Kasagama (14 August 1891), a ruler installed '
  'by the Company (V1)',
  '依R2 a不符F3（S322 C019；S328 D6 a）。卡博约携托罗及其盐场脱离布尼奥罗（英文维基作1830年，WorldStatesmen作1822年）；所读资料未见托罗以他国为附庸，1866年起其王于布尼奥罗与布干达之战中'
  '迭为废立，至卡巴雷加并之（1876—1880年）。卢加德复立卡萨加马（1891年8月14日），为公司所立之统治者（V1）')
X('Kingdom of Kooki (c. 1740–1896)', '库基王国（约1740—1896年）', 1740, 1896, CA, YR, 'filter', BUG, X2(W, NYW, WUG),
  'Below F3 under R2 a (S322 C019; S328 D6 a). The kingdom founded by the Biito prince Bwohe, at first subordinate to Bunyoro, a tributary of '
  'Buganda from Jjunju\'s conquest of Buddu (tribute is no failure), held no other kingdom; it joined Buganda by the allegiance agreement of 18 '
  'November 1896',
  '依R2 a不符F3（S322 C019；S328 D6 a）。比托王子布沃赫所建之王国，初从属于布尼奥罗，琼朱征服布杜后为布干达之纳贡国（纳贡不构成不符），未据他国；1896年11月18日依效忠协定并入布干达')
X('Kingdoms of Gisaka, Ndorwa and Bugesera (c. 1500–1854)', '吉萨卡、恩多尔瓦与布格塞拉王国（约1500—1854年）', 1500, 1854, CA, CA, 'i4', RWA, X2(W, BDW, RWW, VNX),
  'Tested on I4 (S322 C019; S328 D6 a). The three kingdoms east and north of Rwanda are known from Rwandan court traditions: for Bugesera "no '
  'reliable chronology or list of its kings can be established" (enwiki), and Gisaka and Ndorwa have no article or dated list in enwiki or '
  'WorldStatesmen. No record names two successive rulers of any of them in their own time. Ndorwa fell to Kigeli III Ndabarasa (late 18th '
  'century), Bugesera was divided by Rwanda and Burundi (c. 1799) and Gisaka annexed by Rwanda in the mid-19th century',
  '依I4检验（S322 C019；S328 D6 a）。卢旺达东方与北方之三国见于卢旺达宫廷传说：布格塞拉“无法建立可靠之年表或王表”（英文维基），吉萨卡与恩多尔瓦于英文维基与WorldStatesmen皆无条目或有年代'
  '之王表。无同时代记载载其任一国之两位相继统治者。恩多尔瓦亡于基加利三世·恩达巴拉萨（18世纪末），布格塞拉为卢旺达与布隆迪所分（约1799年），吉萨卡于19世纪中叶为卢旺达所并')
X('Haya, Zinza, Kerebe and Ha kingdoms (c. 1600–1900)', '哈亚、津扎、克雷贝与哈诸王国（约1600—1900年）', 1600, 1900, CA, CA, 'filter', RWA, X2(W, KGW, HYX, WUG),
  'Below F3 under R2 a (S322 C037; S328 D6 a): Kiziba, Kyamutwara (divided into four c. 1800), Ihangiro, Kianja, Bugabo, Missenye, the Zinza kingdoms '
  'of Rusubi and Biharamulo, Ukerewe, and Heru, Buyungu, Muhambwe and the other Ha kingdoms each ruled its own country; by the 19th century the '
  'Hinda kingdoms were "very disunited", Buganda raided and arbitrated among the Haya, and Burundi annexed much of Buha. None held others as '
  'dependants for about 25 years in the sources read',
  '依R2 a不符F3（S322 C037；S328 D6 a）：基齐巴、基亚穆特瓦拉（约1800年分为四）、伊杭吉罗、基安贾、布加博、米森耶，津扎之鲁苏比与比哈拉穆洛，乌凯雷韦，以及赫鲁、布永古、穆汉布韦与其他'
  '哈族王国各治本境；至19世纪欣达诸国“极不团结”，布干达于哈亚诸国间袭掠与仲裁，布隆迪并布哈之大部。所读资料未见其任一国以他国为附庸约25年')
X('Busoga principalities (c. 1700–1906)', '布索加诸公国（约1700—1906年）', 1700, 1906, CA, YR, 'filter', BUG, X2(W, WUG),
  'Below F3 under R2 a (S322 C046; S328 D6 a): Bugabula, Bulamogi, Luuka, Bukooli, Bugweri, Bunya, Bukono, Kigulu, Busiki and the others each ruled '
  'a small country between the Nile and the Mpologoma, tributary to Buganda or Bunyoro and raided by Buganda from Kamaanya\'s time; the '
  'protectorate joined eleven of them in a loose confederation in 1906',
  '依R2 a不符F3（S322 C046；S328 D6 a）：布加布拉、布拉莫吉、卢卡、布库利、布圭里、布尼亚、布科诺、基古卢、布西基等各治尼罗河与姆波洛戈马河间之小邦，纳贡于布干达或布尼奥罗，自卡马尼亚时屡'
  '遭布干达袭掠；1906年保护地将其中十一国合为松散联盟')
X('Mpororo and its successor kingdoms (c. 1650–1901)', '姆波罗罗及其继承诸王国（约1650—1901年）', 1650, 1901, CA, YR, 'filter', NKO, X2(W, WUG, NKX),
  'Below F3 under R2 a (S322 C039; S328 D6 a): Mpororo, known only from tradition (two rulers named, Kamurari and Kahaya Rutindangyezi), split '
  'into six states (1752 in WorldStatesmen): Nshenyi, Rujumbura, Igara, Kajara, Obwera and Rukiga, which with Buhweju, Buzimba, Kitagwenda and '
  'Bunyaruguru each ruled its own hills; Ntare V of Nkore held Buhweju, Igara and Buzimba as vassals, and the British joined them to Ankole '
  '(1901–1914)',
  '依R2 a不符F3（S322 C039；S328 D6 a）：仅见于传说之姆波罗罗（所载统治者二人：卡穆拉里与卡哈亚·鲁廷丹杰齐）分为六国（WorldStatesmen作1752年）：恩谢尼、鲁朱姆布拉、伊加拉、卡贾拉、奥布韦拉'
  '与鲁基加，与布韦朱、布津巴、基塔圭恩达及布尼亚鲁古鲁各治其山地；恩科莱之恩塔雷五世以布韦朱、伊加拉与布津巴为附庸，英国并之入安科莱（1901—1914年）')
X('Wanga Kingdom (c. 1650–1894)', '万加王国（约1650—1894年）', 1650, 1894, CA, YR, 'i4', '', X2(W, KGW, WUG),
  'Tested on I1–I4 and under R4 (S322 C040; S328 D6 a): outside the interlacustrine system, so tested singly. The nabongos of the Wanga ruled a '
  'Luhya kingdom at Elureko (Mumias) whose clans the kings tried to bring under one rule (Netya, c. 1760–1787) and which split when Kweyu set up '
  'Wanga Mukulu (c. 1814); its kings are dated by generations, and the first contemporary records (the travellers Thomson, 1883, and Jackson, '
  '1889) come after Mumia\'s accession (1882) and before the Company\'s station at Mumias (1894), after which his power came from the British. One ruler in a record of his time '
  'before the end, as the Gadabuursi (X1431) and Witu (X1439)',
  '依I1—I4及R4检验（S322 C040；S328 D6 a）：在大湖体系之外，故单独检验。万加之纳邦戈于埃卢雷科（穆米亚斯）统治一卢希亚王国，诸王欲合其诸氏族于一统（内蒂亚，约1760—1787年），奎尤立'
  '上万加（约1814年）后分裂；其王以世代推算年代，最早之同时代记载（旅行者汤姆森1883年、杰克逊1889年）在穆米亚即位（1882年）之后、公司设穆米亚斯站（1894年）之前，此后其权力源于英国。终止前仅一位见于'
  '同时代记载之统治者，如加达布尔西（X1431）与维图（X1439）')
d.set_exclusion('X1397', source=X2(W, RWW, VNX, 'worldstatesmen_congo_zambia_g14b5'), outcome='filter', related_polity_id=RWA,
    reason_en='Re-read in G15 B6 under R2 a (S319 D5 a deferred it here; S322 C056; S328 D6 a). The Shi kingdoms of Bushi west of Lake Kivu are '
              'among the Kivu kingdoms that v1.62 counts in the interlacustrine system, so F3 applies: Kabare (from Nabushi XX Birhenjira, 1760) and '
              'Ngweshe (from Chirimwentale, c. 1850) each ruled its own country beside Kaziba, Nyangezi, Luhwinja and Burhinyi, and neither held '
              'other kingdoms as dependants for about 25 years in the sources read; Kigeli IV Rwabugiri\'s campaigns in Bushi (1880s–1895) were raids '
              'and tribute-taking, not a hold. Both pass I4, so they would be added under R2 b (S328)',
    reason_zh='于G15 B6依R2 a重新判读（S319 D5 a暂缓至此；S322 C056；S328 D6 a）。基伍湖以西布希之希人王国属v1.62计入大湖体系之基伍诸王国，故适用F3：卡巴雷（自1760年纳布希二十世比亨吉拉起）'
              '与恩圭舍（自约1850年奇里姆文塔莱起）与卡齐巴、尼扬盖齐、卢赫温贾及布尔欣伊并立，各治本境，所读资料未见其任一国以他国为附庸约25年；基加利四世鲁瓦布吉里征讨布希（1880年代至1895年）'
              '为袭掠与收贡，非据守。二国皆过I4，依R2 b则应增补（S328）',
    reason='S328 D6 a: deferred record decided under R2 a (F3)')

# ------------------------------------------------------------------ 10. relations: none new (the vassals of Nkore are records, not polities)

# ------------------------------------------------------------------ 11. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Uganda Protectorate (1894–1962)', name_zh='乌干达保护地（1894—1962年）',
    type='protectorate', start=1894, end=1962, start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='UGA',
    wikidata='Q1097943', certainty=CT, source=X2(W, BGW, WUG),
    note_en='W10 (S328): the British protectorate from its declaration over Buganda (18 June 1894; the IBEAC\'s administration under Lugard\'s treaty '
            'of 26 December 1890 and the provisional protectorate of 1 April 1893 before it), extended to Bunyoro, Toro, Ankole and Busoga (30 June – '
            '3 July 1896) and to the north, to independence (9 October 1962). Buganda (to 1891), Bunyoro (to 1894) and Nkore (to 1898) end under R4 '
            'or by conquest; the kingdoms of the Uganda Agreement (1900) and the Ankole Agreement (1901) reigned within it.',
    note_zh='W10（S328）：英国保护地，自对布干达宣布（1894年6月18日；此前为依1890年12月26日卢加德条约之英帝国东非公司管理与1893年4月1日之临时保护地），扩及布尼奥罗、托罗、安科莱与布索加'
            '（1896年6月30日—7月3日）及北部，至独立（1962年10月9日）。布干达（至1891年）、布尼奥罗（至1894年）与恩科莱（至1898年）依R4或因征服而止；乌干达协定（1900年）与安科莱协定'
            '（1901年）之诸王国于其内在位。'))
AD.append(d.add_administration(name_en='German East Africa (1885–1919)', name_zh='德属东非（1885—1919年）',
    type='colony', start=1885, end=1919, start_precision=XA, end_precision=XA, admin_polity_ids=GER, native_polity_id='', present_day_codes='TZA;RWA;BDI;MOZ',
    wikidata='Q153963', certainty=CT, source=X2(W, WRB),
    note_en='W10 (S328): the German protectorate from the imperial charter of the German East Africa Company (27 February 1885), under the Reich from '
            '1891, with the military districts of Ujiji and Usumbura for Rwanda and Burundi (1890s) and the residencies of Ruanda and Urundi (1907), '
            'until the Treaty of Versailles (1919); the Belgians occupied Rwanda and Burundi in 1916. Rwanda (to 1897) and Burundi (to 1903) end under '
            'R4 or by submission; the Tanzanian interior states are treated in B7.',
    note_zh='W10（S328）：德国保护地，始于德国东非公司之帝国特许状（1885年2月27日），1891年起归帝国管辖，以乌吉吉与乌松布拉军区辖卢旺达与布隆迪（19世纪90年代），1907年设卢安达与乌隆迪驻扎官'
            '辖区，至凡尔赛条约（1919年）；比利时人于1916年占领卢旺达与布隆迪。卢旺达（至1897年）与布隆迪（至1903年）依R4或因臣服而止；坦桑尼亚内陆诸国于B7处理。'))
AD.append(d.add_administration(name_en='Ruanda-Urundi (1916–1962)', name_zh='卢安达-乌隆迪（1916—1962年）',
    type='mandate', start=1916, end=1962, start_precision=XA, end_precision=XA, admin_polity_ids=BEL, native_polity_id='', present_day_codes='RWA;BDI',
    wikidata='Q590743', certainty=CT, source=X2(W, WRB),
    note_en='W10 (S328): Belgian occupation of Rwanda and Burundi (May–June 1916), the League of Nations mandate (20 July 1922) and the United Nations '
            'trust territory (13 December 1946), administered with the Belgian Congo from 1925, until independence (1 July 1962), with the abami '
            'reigning under it; Gisaka was briefly transferred to Tanganyika (1921–1924). The Kingdom of Burundi restored in 1962 is P01185.',
    note_zh='W10（S328）：比利时占领卢旺达与布隆迪（1916年5—6月），国际联盟委任统治（1922年7月20日）与联合国托管领土（1946年12月13日），1925年起与比属刚果合并管理，至独立（1962年7月1日），'
            '阿巴米于其下在位；吉萨卡曾短暂划归坦噶尼喀（1921—1924年）。1962年复国之布隆迪王国为P01185。'))

# ------------------------------------------------------------------ 12. flags (§7c): none attested (see s328_flag_check.py)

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
BANANA = g('C', 'Banana gardens, barkcloth and ironworking.', '香蕉园、树皮布与冶铁。')
CATTLE = g('C', 'Cattle pastoralism and hoe farming; tribute in kind.', '养牛与锄耕；实物贡赋。')
IRON = g('C', 'Ironworking and barkcloth.', '冶铁与树皮布。')
SPIRIT = g('C', 'Royal drums, shrines and spirit cults.', '王鼓、神祠与神灵崇拜。')
CLAN = g('C', 'King with clan heads and appointed chiefs.', '国王与氏族首领及委任酋长。')
CLIENT = g('D', 'Hereditary clientship binding cultivators to herders.', '世袭依附制使农人从属于牧人。')
RT = {
  BUG: [CC(BANANA, TRAD, TRAD, IRON, g('C', 'Small kingdom; clan heads powerful.', '小王国；氏族首领权重。'), ORDY),
        CC(BANANA, g('D', 'Kabaka killed in the Nyoro invasion.', '卡巴卡死于尼奥罗入侵。'), SPIRIT, IRON, CLAN, ORDY),
        CC(BANANA, g('C', 'Recovered and began small conquests.', '恢复并始行小规模征服。'), SPIRIT, IRON, CLAN, ORDY),
        CC(BANANA, g('B', 'Conquered Gomba, Butambala and Singo.', '征服贡巴、布坦巴拉与辛戈。'), SPIRIT, IRON,
           g('B', 'Appointed chiefs over conquered counties.', '于所征服诸县委任酋长。'), ORDY),
        CC(g('B', 'Buddu\'s iron and the Karagwe trade.', '布杜之铁与卡拉圭贸易。'), g('B', 'Took Kyaggwe and Buddu from Bunyoro.', '自布尼奥罗取基亚圭与布杜。'), SPIRIT, IRON,
           g('C', 'Princes\' wars weakened the throne.', '诸王子之战削弱王权。'), ORDY),
        CC(g('B', 'Ivory, cloth and guns through the coastal traders.', '经沿海商人之象牙、布匹与枪支贸易。'), g('B', 'War canoes ruled the lake; raids on Busoga.', '战舟称霸湖上；袭掠布索加。'),
           SPIRIT, g('B', 'Large war canoes and roads.', '大型战舟与道路。'), g('B', 'Appointed bakungu and batongole chiefs.', '委任巴昆古与巴通戈莱酋长。'),
           g('D', 'Slave raiding and royal executions.', '掠奴与王室处决。')),
        CC(g('B', 'Ivory and slave trade with the coast.', '与海岸之象牙与奴隶贸易。'), g('B', 'Large armies and canoe fleets; tribute from neighbours.', '大军与舟队；邻邦纳贡。'),
           g('B', 'Islam and the missions at court; Luganda letters.', '宫廷之伊斯兰教与传教团；卢干达文字。'), g('B', 'Planned capital with broad roads.', '规划之都城与宽阔道路。'),
           g('A', 'Centralised appointed chiefships; Europeans\' most organised native state.', '集权委任酋长制；欧洲人眼中最有组织之本土国家。'), g('D', 'Slave trade and mass executions.', '奴隶贸易与大规模处决。')),
        CC(g('C', 'Trade disrupted by the religious wars.', '宗教战争扰乱贸易。'), g('D', 'Civil wars; Lugard\'s Maxim.', '内战；卢加德之马克沁机枪。'),
           g('B', 'Christian and Muslim converts; first schools.', '基督徒与穆斯林皈依者；最早之学校。'), IRON, g('D', 'Kings deposed by religious parties.', '国王为宗教派别所废。'),
           g('D', 'Martyrdoms of the converts (1885–1886).', '皈依者殉难（1885—1886年）。'))],
  BUN: [CC(g('B', 'Salt of Kibiro and iron; tribute from the north.', '基比罗之盐与铁；北方之贡赋。'), g('B', 'Raids into Buganda, Nkore and Rwanda.', '袭掠布干达、恩科莱与卢旺达。'),
           g('C', 'Chwezi cults and royal tombs.', '奇韦齐崇拜与王陵。'), IRON, g('C', 'Biito princes over distant kingdoms.', '比托王子治远方诸国。'), ORDY),
        CC(g('C', 'Salt and iron trade.', '盐与铁之贸易。'), g('D', 'Lost Buddu and Kooki to Buganda.', '布杜与库基失于布干达。'), SPIRIT, IRON, CLAN, ORDY),
        CC(g('C', 'Salt works lost with Toro.', '托罗分离而失盐场。'), g('D', 'Toro seceded; Ganda raids.', '托罗分离；干达袭掠。'), SPIRIT, IRON,
           g('D', 'Succession disputes and secessions.', '继承纷争与分离。'), ORDY),
        CC(g('B', 'Ivory trade with the Khartoumers.', '与喀土穆商人之象牙贸易。'), g('C', 'Held off Buganda and the slavers.', '抵御布干达与奴隶贩子。'), SPIRIT, IRON, CLAN, ORDY),
        CC(g('B', 'Ivory, salt and guns; Kibiro trade.', '象牙、盐与枪支；基比罗贸易。'), g('B', 'Abarusura standing army; defeated Baker; retook Toro.', '阿巴鲁苏拉常备军；败贝克；收复托罗。'),
           SPIRIT, g('C', 'Firearms in a standing army.', '常备军装备火器。'), g('B', 'Kabalega centralised power through the army.', '卡巴雷加借军队集权。'), ORDY)],
  RWA: [CC(CATTLE, TRAD, g('C', 'Royal rituals of the abiru created under Ndori.', '恩多里时所创阿比鲁之王室仪式。'), IRON,
           g('B', 'Permanent hereditary armies and clientship.', '常设世袭军队与依附制。'), CLIENT),
        CC(CATTLE, g('C', 'Wars with Bugesera and Burundi.', '与布格塞拉及布隆迪之战。'), SPIRIT, IRON, g('B', 'Court government through armies and corporations.', '以军队与团体治国。'), CLIENT),
        CC(CATTLE, g('B', 'Frontier armies; conquest of Ndorwa.', '边防军；征服恩多尔瓦。'), g('B', 'Royal ideology recast under Rujugira.', '鲁朱吉拉时重塑王室意识形态。'), IRON,
           g('B', 'Chiefs of land, cattle and armies.', '土地、牛群与军队之酋长。'), CLIENT),
        CC(CATTLE, g('B', 'Took part of Bugesera and Gisaka.', '取布格塞拉与吉萨卡之一部。'), SPIRIT, IRON, g('C', 'Great families dominated the court.', '大家族把持宫廷。'), CLIENT),
        CC(g('C', 'Cattle, hoe farming and court tribute at Rubengera.', '牛、锄耕与鲁本杰拉之宫廷贡赋。'), g('A', 'Conscription and new standing armies; wide conquests.', '征兵与新常备军；广泛征服。'),
           SPIRIT, IRON, g('B', 'Provinces, districts and hills under appointed chiefs.', '委任酋长治理之省、区与山丘。'), g('D', 'Uburetwa forced labour imposed.', '强制推行乌布雷特瓦劳役。')),
        CC(CATTLE, g('D', 'Defeated at Shangi; coup and purges.', '败于尚吉；政变与清洗。'), SPIRIT, IRON, g('D', 'Coup; puppet king under regents.', '政变；摄政下之傀儡国王。'), CLIENT)],
  BDI: [CC(CATTLE, g('C', 'Unification wars; Bugesera repulsed.', '统一之战；击退布格塞拉。'), TRAD, IRON, g('C', 'Mwami with Ganwa princes.', '姆瓦米与加恩瓦王子。'), ORDY),
        CC(CATTLE, g('C', 'Wars with Rwanda.', '与卢旺达之战。'), SPIRIT, IRON, g('C', 'Decentralised Ganwa provinces.', '分权之加恩瓦诸省。'), ORDY),
        CC(CATTLE, g('B', 'Conquered smaller kingdoms; divided Bugesera.', '征服诸小国；瓜分布格塞拉。'), SPIRIT, IRON, g('C', 'Sons set over conquests.', '以诸子治所征之地。'), ORDY),
        CC(CATTLE, g('B', 'Repelled Rumaliza\'s slavers (1884).', '击退鲁马利扎之奴隶贩子（1884年）。'), g('B', 'Muganuro festival; drums and rituals.', '穆加努罗节；王鼓与仪式。'), IRON,
           g('D', 'Half the kingdom held by rival Batare.', '半国为敌对之巴塔雷所据。'), g('C', 'Kept out the slave trade.', '拒奴隶贸易于境外。'))],
  NKO: [CC(CATTLE, g('C', 'Drove out the Nyoro occupiers.', '逐尼奥罗占领者。'), TRAD, IRON, g('C', 'Mugabe with Hima chiefs.', '穆加贝与希马酋长。'), CLIENT),
        CC(CATTLE, g('C', 'Expansion into Mpororo and Bunyoro lands.', '向姆波罗罗与布尼奥罗之地扩张。'), g('C', 'Royal drum Bagyendanwa; ebyevugo poetry.', '王鼓巴詹丹瓦；埃比耶武戈诗歌。'), IRON,
           g('C', 'Mugabe with emitwe war-leaders.', '穆加贝与埃米特韦军事首领。'), CLIENT),
        CC(CATTLE, g('C', 'Widest borders; Ganda raids.', '疆域最广；干达袭掠。'), SPIRIT, IRON, g('C', 'Mugabe with emitwe war-leaders.', '穆加贝与埃米特韦军事首领。'), CLIENT),
        CC(g('C', 'Cattle losses to rinderpest.', '牛瘟致牛只损失。'), g('C', 'Vassals held; overrun by Rwanda.', '据有附庸；为卢旺达所席卷。'), SPIRIT, IRON,
           g('C', 'Succession war; Mbaguta\'s rise.', '继承之战；姆巴古塔崛起。'), CLIENT)]}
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
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
