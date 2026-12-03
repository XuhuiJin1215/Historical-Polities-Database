"""S223 — S3-G07-B6: Muscovy and the Russian Empire, the Cossack Hetmanate, and the revolution and civil war, 1263–1922 (East Europe, sixth batch).
Legacy polities checked, re-phased and sourced: the Russian Empire with Muscovy (P00600), the Russian Socialist Federative Soviet Republic (P01068).
Adds (S217 screening): the Cossack Hetmanate (C086, R2 a; D1 a: second span under Doroshenko), the Russian State (C104, R3 a), the Ukrainian People's
Republic (C099; D2 a, D3 a).
Tests recorded: the Zaporozhian Sich (C073, D5), the Don Cossack Host (C074), the Right-Bank hetmans under Poland and Yurii Khmelnytsky's Ottoman
hetmanate (C088), the Don Republic and the Kuban People's Republic (C110), North Ingria and the Karelian governments (C120), the Far Eastern Republic
(C123, D4), the Provisional Priamurye Government and the Zemsky Krai (C125, D6). Parts: the Tushino camp and Wladyslaw (C081, rival-claimant rows of P00600);
the Arkhangelsk and North-Western governments (C106, parts of the Russian State).
PROPOSED 2026-11-19 (S223). Report notes/sessions/2026-11-19-S223-G07-B6.md. Template: changes/S222_G07_B5.py.
East Europe Rules R2 a (the Hetmanate to the Pereiaslav Articles of 1659) and R3 a (the Russian State a polity) decide this batch (standards v1.52).

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Doroshenko's Right-Bank hetmanate: 'a' a second span of the Cossack Hetmanate, 1666–1676 (an Ottoman protectorate on the Moldavian model from 1669 is
     investiture, as for Crimea; own army, revenue and wars) | 'b' recorded i5_v1 (the hetman held the sultan's sanjak-bey title; the hetmanate ends in 1659 only).
  D2 UPR start: 'a' 1917 (Third Universal, 20 November 1917: the Rada governed Ukraine and recognised no superior government) | 'b' 1918 (Fourth Universal).
  D3 UPR end: 'a' 1920 (the Directory's army and government left Ukrainian territory, November 1920) | 'b' 1921 (the Peace of Riga, 18 March 1921).
  D4 Far Eastern Republic (C123): 'a' recorded i2_t3 (created by the Russian party's Far Eastern Bureau, which controlled its foreign policy and army from the
     start) | 'b' a polity 1920–1921 (passes T3 until Krasnoshchekov's recall).
  D5 Zaporozhian Sich (C073): 'a' recorded i1 (a self-governing host on the Commonwealth's, the Hetmanate's and Russia's frontier, never proclaimed or
     recognised as a state) | 'b' a polity 1552–1648.
  D6 Provisional Priamurye Government (C125): 'a' recorded i3 (a regional government that proclaimed no state; the Zemsky Krai lasted four months)
     | 'b' a polity 1921–1922.

Run from the repo root:  python changes/S223_G07_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S223')
DATE = '2026-11-19'
W = 'enwiki'
R_ = 'ruwiki'
WR = 'enwiki;ruwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
RUS, RSF = 'P00600', 'P01068'
LEG = [RUS, RSF]
GH, LIT, OTT, PLC, POL, USSR, FIN, CRI, SIB, KAZ, SWE = ('P00573', 'P00584', 'P00621', 'P00804', 'P01075', 'P01087', 'P01069', 'P00718', 'P00736',
                                                       'P00716', 'P00432')
TAG = ('S3-G07-B6 (S223): ', 'S3-G07-B6（S223）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

(HF_RUS, BRIT_RUS, EOU_P59, EOU_P54, EOU_DOR, GRY_DOR, EOU_UNR, WS_RCW, BRIT_FER, EOU_SICH, KU_DON, JV_DON, CAM_DON, EOU_KHM) = (
    'historyfiles_russia', 'britannica_leaders_russia', 'eou_pereiaslav_articles_1659', 'eou_pereiaslav_treaty_1654', 'eou_doroshenko_buchach',
    'grygorieva_doroshenko', 'eou_ukrainian_national_republic', 'worldstatesmen_russia_civil_war', 'britannica_far_eastern_republic', 'eou_zaporozhian_sich',
    'kavkaz_uzel_don_host', 'jvolsu_don_external_1671', 'cam_exhibition_don_1918', 'eou_hadiach_hlukhiv')
for args in [
        (HF_RUS, 'The History Files, "European Kingdoms: Eastern Europe — Russia" (king list; read at historyfiles.co.uk)', 'https://www.historyfiles.co.uk/KingListsEurope/EasternRussia.htm', DATE,
         'Read through the web fetch tool: the rulers of Moscow from Daniel (1263–1303) and Yuri (1303–1325) through Ivan I (1325–1341), Simeon (1341–1353), Ivan II '
         '(1353–1359), Dmitry Donskoy (1359–1389), Vasily I (1389–1425), Vasily II with Yuri of Zvenigorod (1433, 1434), Vasily Kosoy (1434–1435) and Dmitry Shemyaka '
         '(1445–1446), Ivan III (1462–1505), Vasily III (1505–1533) and Ivan IV (1533–1547); the page notes that Moscow\'s early princes are not universally accepted.'),
        (BRIT_RUS, 'Encyclopaedia Britannica, "Russia: Leaders of Russia from 1276" (table; read through a search extract)', 'https://www.britannica.com/place/Russia/Leaders-of-Russia-from-1276', DATE,
         'Search extract: a chronological table of the princes and grand princes of Moscow (the Danilovich branch of the Rurikids), the tsars, the emperors and the '
         'later leaders of Russia from 1276.'),
        (EOU_P59, 'Encyclopedia of Ukraine, "Pereiaslav Articles of 1659" (read through a search extract)', 'https://www.encyclopediaofukraine.com/pages%5CP%5CE%5CPereiaslavArticlesof1659.htm', DATE,
         'Search extract: concluded in Pereiaslav in October 1659 by Hetman Yurii Khmelnytsky and A. Trubetskoi while a 40,000-man Muscovite army surrounded the town; the '
         'articles forbade Ukraine an independent foreign policy, international accords (particularly military alliances) and war on its neighbours without Moscow\'s '
         'prior consent, and gave Muscovite governors and garrisons the right to be stationed in its towns.'),
        (EOU_P54, 'Encyclopedia of Ukraine, "Pereiaslav Treaty of 1654" (Ohloblyn, 1993; read through a search extract)', 'https://www.encyclopediaofukraine.com/pages/P/E/PereiaslavTreatyof1654.htm', DATE,
         'Search extract: Ukraine became a protectorate of the tsar, who recognised the hetman and the Zaporozhian Host as the only representatives of the Hetman state; '
         'Ukraine, headed by a freely elected hetman, retained its independence and autonomy in both foreign and internal policy.'),
        (EOU_DOR, 'Encyclopedia of Ukraine, "Doroshenko, Petro" and "Buchach Peace Treaty" (read through search extracts)', 'https://www.encyclopediaofukraine.com/pages%5CD%5CO%5CDoroshenkoPetro.htm', DATE,
         'Search extracts: elected acting hetman by the Council of Officers in Chyhyryn in October 1665 and hetman of Right-Bank Ukraine in January 1666; the council of '
         'January 1668 backed an alliance with Turkey, the Korsun council of 10–12 March 1669 approved it and the sultan proclaimed it on 1 May 1669; by the Buchach '
         'treaty (1672) Poland surrendered Podilia and Cossack Ukraine to Turkey "as an independent protectorate"; Doroshenko abdicated in 1676.'),
        (GRY_DOR, 'T. Grygorieva, "Ottoman Protection of Cossack Ukraine under Hetman Petro Doroshenko: Between Legal Aspects and Actual Practice", in Brill (2020), ch. 10 (read through a search extract)',
         'https://chtyvo.org.ua/authors/Hryhorieva_Tetiana/Ottoman_Protection_of_Cossack_Ukraine_under_Hetman_Petro_Doroshenko_Between_Legal_Aspects_and_Actual.pdf', DATE,
         'Search extract: Cossack Ukraine under Doroshenko (1665–1676) accepted Ottoman protection; the berat issued in confirmation of the protection is analysed among the '
         'Ottoman instruments for binding tributaries, whose practice was more nuanced than the chancery language.'),
        (EOU_UNR, 'Encyclopedia of Ukraine, "Ukrainian National Republic", "Struggle for Independence (1917–20)", "Directory of the Ukrainian National Republic" and "Government-in-exile of the UNR" (read through search extracts)',
         'https://www.encyclopediaofukraine.com/pages%5CU%5CK%5CUkrainianNationalRepublic.htm', DATE,
         'Search extracts: proclaimed by the Third Universal on 20 November 1917, in federation with Russia until the Fourth Universal declared complete independence '
         '(25 January 1918, dated 22 January); renamed the Ukrainian State under Skoropadsky (29 April – 14 December 1918) and restored by the Directory (created 14 November '
         '1918); it existed on Ukrainian territory until 1920, when the head of the Directory and the government went into exile; the Directory was in Ukraine to 12 November 1920.'),
        (WS_RCW, 'WorldStatesmen.org, "Russian Civil War Polities" (read through a search extract)', 'https://worldstatesmen.org/Russia_war.html', DATE,
         'Search extract: the White central governments, 8 June 1918 – 16 November 1920; capitals Samara, Ufa (23 September – 9 October 1918), Omsk (9 October 1918 – 12 '
         'November 1919), Novo-Nikolayevsk, Nizhneudinsk (to 15 January 1920) and Sevastopol (11 April – 16 November 1920); the "Siberian" ruble.'),
        (BRIT_FER, 'Encyclopaedia Britannica, "Far Eastern Republic" (read through search extracts)', 'https://www.britannica.com/place/Far-Eastern-Republic', DATE,
         'Search extracts: a nominally independent state formed by Soviet Russia in eastern Siberia in 1920 and absorbed into the Soviet Union in 1922; Lenin ordered its '
         'creation, centred on Chita, as a buffer between Soviet and Japanese holdings.'),
        (EOU_SICH, 'Encyclopedia of Ukraine, "Zaporozhian Sich", "Zaporizhia, The" and "New Sich" (Zhukovsky, 1993; read through search extracts)', 'https://encyclopediaofukraine.com/pages%5CZ%5CA%5CZaporozhianSich.htm', DATE,
         'Search extracts: the military and political organisation of the Ukrainian Cossacks and their autonomous territory (about 80,000 km²) in southern Ukraine from '
         'the mid-16th century to 1775, governed by the Sich council and the elected kish otaman; the Sich was destroyed by a Russian force on 25 May 1709, the New '
         'Sich was founded in 1734 in Russian-ruled Ukraine and destroyed on 15–16 June 1775.'),
        (KU_DON, 'Caucasian Knot (kavkaz-uzel.eu), "Don Cossack Host" and "Azov sitting" (read through search extracts)', 'https://amp.eng.kavkaz-uzel.eu/articles/869', DATE,
         'Search extracts: the host enjoyed a high degree of autonomy and self-government until the early 18th century (the krug and an elected ataman), raided the '
         'Turkish coasts, took Azov (1637) and held it to 1642; after Bulavin\'s rising it was subordinated to the Military College (1721).'),
        (JV_DON, 'Article on the Don Host\'s external contacts, Vestnik of Volgograd State University, History series (hfrir.jvolsu.com; read through a search extract)', 'https://hfrir.jvolsu.com/index.php/ru/component/attachments/download/1671', DATE,
         'Search extract: the Don Host\'s right to independent external contacts was substantially restricted in 1671.'),
        (CAM_DON, 'Cambridge University Library exhibition "Revolution: the first Bolshevik year" (read through a search extract)', 'https://exhibitions.lib.cam.ac.uk/revolutionthefirstbolshevikyear/?p=167', DATE,
         'Search extract: in May 1918 the Don Cossacks declared their own independent republic under Ataman Petr Krasnov, who headed the Don Army until February 1919, '
         'when it joined the other anti-Bolshevik armies of South Russia in a united force under Denikin.'),
        (EOU_KHM, 'Encyclopedia of Ukraine, "Hadiach Treaty of 1658" and "Hlukhiv Articles" (read through search extracts)', 'https://www.encyclopediaofukraine.com/pages%5CH%5CA%5CHadiachTreatyof.htm', DATE,
         'Search extracts: under Hadiach the hetman was to remain faithful to the Crown and the duchy could not have diplomatic relations or alliances with foreign states; '
         'the terms were never implemented; the Hlukhiv Articles (1669) kept Muscovite voivodes in five towns and gave the hetman no right to foreign relations.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(),
               note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-19)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.saint_petersburg', 'Saint Petersburg', '圣彼得堡', 'Saint Petersburg', '圣彼得堡', 'RUS', '59.938', '30.309', 'Q656',
         'Founded by Peter I (1703), the capital from 1712 to 1918 (Petrograd from 1914)', '彼得一世所建（1703年），1712—1918年为首都（1914年起称彼得格勒）'),
        ('place.chyhyryn', 'Chyhyryn', '奇吉林', 'Chyhyryn', '奇吉林', 'UKR', '49.077', '32.649', 'Q161980',
         'The hetmans\' residence under Bohdan Khmelnytsky, Vyhovsky and Doroshenko', '博赫丹·赫梅利尼茨基、维霍夫斯基与多罗申科诸盖特曼之驻地'),
        ('place.omsk', 'Omsk', '鄂木斯克', 'Omsk', '鄂木斯克', 'RUS', '54.983', '73.367', 'Q898',
         'The seat of the Russian State\'s government (October 1918 – November 1919)', '俄罗斯国政府驻地（1918年10月—1919年11月）'),
        ('place.sevastopol', 'Sevastopol', '塞瓦斯托波尔', 'Sevastopol, Crimea', '克里米亚塞瓦斯托波尔', 'UKR', '44.605', '33.523', 'Q7525',
         'The seat of Wrangel\'s Government of South Russia (April – November 1920) (Crimea: Ukraine, occupied by Russia)', '弗兰格尔南俄政府驻地（1920年4—11月）（克里米亚：乌克兰领土，为俄罗斯占领）'),
        ('place.kamianets_podilskyi', 'Kamianets-Podilskyi', '卡缅涅茨-波多利斯基', 'Kamianets-Podilskyi', '卡缅涅茨-波多利斯基', 'UKR', '48.683', '26.583', 'Q193965',
         'The Directory\'s seat in the summer and autumn of 1919', '1919年夏秋督政府驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W,
               note_en=nen, note_zh=nzh)
d.set_term('places', 'place.moscow', lat='55.756', lon='37.618', wikidata='Q649', source=W, reason='coordinates and QID from the English Wikipedia API (S223)')
for tid, en, zh, nen, nzh, gen in [
        ('title.hetman', 'Hetman', '盖特曼', 'The elected head of the Zaporozhian Host and of the Cossack Hetmanate (Ukrainian het\'man)', '扎波罗热军团与哥萨克盖特曼国之民选首领', 'n'),
        ('title.supreme_ruler', 'Supreme Ruler', '最高执政', 'Verkhovny pravitel\': Kolchak\'s title as head of the Russian State (1918–1920)', '最高执政：高尔察克作为俄罗斯国元首之称号（1918—1920年）', 'n'),
        ('title.chairman_of_the_provisional_all_russian_government', 'Chairman of the Provisional All-Russian Government', '全俄临时政府主席',
         'The chairman of the Ufa Directory (September – November 1918)', '乌法督政府主席（1918年9—11月）', 'n'),
        ('title.commander_in_chief_south_russia', 'Commander-in-Chief of the Armed Forces of South Russia', '南俄武装力量总司令',
         'Denikin\'s office, to which Kolchak transferred the supreme power on 4 January 1920', '邓尼金之职位，高尔察克于1920年1月4日将最高权力移交于此', 'n'),
        ('title.ruler_of_south_russia', 'Ruler and Commander-in-Chief of South Russia', '南俄执政兼总司令',
         'Wrangel\'s title in the Crimea (April – November 1920)', '弗兰格尔在克里米亚之称号（1920年4—11月）', 'n'),
        ('title.chairman_of_the_central_rada', 'Chairman of the Central Rada', '中央拉达主席', 'The head of the Central Council of Ukraine (1917–1918)', '乌克兰中央拉达之首（1917—1918年）', 'n'),
        ('title.chairman_of_the_directorate', 'Chairman of the Directorate', '督政府主席', 'The head of the Directory of the Ukrainian People\'s Republic (1918–1920)', '乌克兰人民共和国督政府之首（1918—1920年）', 'n'),
        ('title.chairman_of_the_council_of_peoples_ministers', 'Chairman of the Council of People\'s Ministers', '人民部长会议主席',
         'The head of the government of the Ukrainian People\'s Republic (the General Secretariat to January 1918)', '乌克兰人民共和国政府首脑（1918年1月前称总书记处）', 'n')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gen, source=W)

# ------------------------------------------------------------------ 1. adds
# --- Cossack Hetmanate (C086; R2 a; D1 a)
HE1_EN = ('S217 C086. The state of the Zaporozhian Host (Viisko Zaporozke) in Dnieper Ukraine, ruled by an elected hetman with the general military council and the '
          'officers (starshyna), through regiments and companies that were both military and territorial units. Starts in 1648 with Bohdan Khmelnytsky\'s rising '
          'against the Commonwealth (Zhovti Vody and Korsun, May 1648); the Treaty of Zboriv (18 August 1649) recognised the hetman\'s rule over the palatinates of '
          'Kyiv, Bratslav and Chernihiv. The March Articles of 1654 (Pereiaslav) made the tsar its protector and limited its dealings with Poland and the Porte, but '
          'Khmelnytsky and Vyhovsky kept their own diplomacy with Sweden, Transylvania, Moldavia and the Crimea (R2 a: the text-and-practice clause of I2 keeps it; '
          'Encyclopedia of Ukraine). Vyhovsky concluded the Union of Hadiach with the Commonwealth (1658) and defeated the Muscovite army at Konotop (1659), but was '
          'overthrown. Ends in 1659: the Pereiaslav Articles of 27 October imposed on Yurii Khmelnytsky by a Muscovite army forbade the hetman foreign relations, '
          'alliances or war without the tsar\'s consent and placed Muscovite governors and garrisons in six towns, a text held on the Left Bank (R2 a: I2 T1; Encyclopedia '
          'of Ukraine). ' + T_A[0] + '1648–1649 (Khmelnytsky\'s letters and universals, the Polish records and the Treaty of Zboriv).')
HE1_ZH = ('S217 C086。第聂伯乌克兰之扎波罗热军团国家，由民选之盖特曼偕全军议事会与军官团（斯塔尔希纳）统治，以兼为军事与地方单位之团与百人队治理。1648年为始：博赫丹·赫梅利尼茨基起兵反共和国'
          '（黄水与科尔孙之战，1648年5月）；兹博里夫条约（1649年8月18日）承认盖特曼统治基辅、布拉茨拉夫与切尔尼戈夫三省。1654年三月条款（佩列亚斯拉夫）以沙皇为其保护者，限制其与波兰及高门之往来，'
          '然赫梅利尼茨基与维霍夫斯基仍自与瑞典、特兰西瓦尼亚、摩尔多瓦及克里米亚交往（R2 a：依I2之文本与实践条款维持其为政权；《乌克兰百科全书》）。维霍夫斯基与共和国缔结哈佳奇联盟（1658年），'
          '于科诺托普击败莫斯科军（1659年），然遭推翻。1659年终：莫斯科军迫尤里·赫梅利尼茨基接受之10月27日佩列亚斯拉夫条款，禁盖特曼未经沙皇同意对外交往、结盟或宣战，并于六城驻莫斯科督军与守军，'
          '此条款于左岸得到执行（R2 a：I2 T1；《乌克兰百科全书》）。' + T_A[1] + '1648—1649年（赫梅利尼茨基之书信与通令、波兰记载及兹博里夫条约）。')
HE2_EN = ('After a gap (1659–1666: the Left-Bank hetmans under the Pereiaslav Articles, and the Right Bank returned to the Commonwealth under Yurii Khmelnytsky and Pavlo '
          'Teteria by the Treaty of Slobodyshche, 1660), Petro Doroshenko, elected hetman of the Right Bank (acting October 1665, hetman January 1666), broke with the '
          'Crown (Brailov, winter 1666–1667), briefly united both banks (1668) and placed the Host under Ottoman protection on the model of Wallachia and Moldavia (Korsun '
          'council, 10–12 March 1669; proclaimed by the sultan on 1 May 1669, with the title of sanjak-bey for the hetman). D1 a: as for the Crimean Khanate, an overlord\'s '
          'confirmation of the polity\'s own choice is investiture (I5), and the hetman kept his army, revenue and wars (with Poland, the Left-Bank hetmans and the Zaporozhian '
          'rival hetmans Sukhoviy and Khanenko); the Buchach treaty (1672) gave Bratslav and southern Kyiv to "Cossack Ukraine" under Ottoman protection (Encyclopedia of '
          'Ukraine; Grygorieva). Ends in 1676: besieged in Chyhyryn by Samoilovych and Romodanovsky, Doroshenko surrendered and abdicated (19 September 1676); the Porte '
          'then installed Yurii Khmelnytsky (1677–1681), recorded under I5 V1.')
HE2_ZH = ('经中断（1659—1666年：左岸诸盖特曼受佩列亚斯拉夫条款约束，右岸依斯洛博德谢条约（1660年）于尤里·赫梅利尼茨基与帕夫洛·捷捷里亚治下归还共和国）后，彼得罗·多罗申科当选右岸盖特曼'
          '（1665年10月代理，1666年1月正式），与王室决裂（布拉伊洛夫，1666—1667年冬），一度统一两岸（1668年），并按瓦拉几亚与摩尔多瓦之模式将军团置于奥斯曼保护之下（科尔孙议事会，1669年3月10—12日；'
          '苏丹于1669年5月1日宣布，并授盖特曼以桑贾克贝伊称号）。D1 a：同克里米亚汗国，宗主对政权自身择立之确认属授职（I5），盖特曼保有其军队、财政与战争（与波兰、左岸诸盖特曼及扎波罗热'
          '对立盖特曼苏霍维伊与哈年科）；布恰奇条约（1672年）将布拉茨拉夫与基辅南部划予奥斯曼保护下之“哥萨克乌克兰”（《乌克兰百科全书》；格里戈里耶娃）。1676年终：多罗申科于奇吉林为萨莫伊洛维奇'
          '与罗莫达诺夫斯基所围，投降并退位（1676年9月19日）；高门随立尤里·赫梅利尼茨基（1677—1681年），依I5 V1记录。')
HE1_EN += ' Nominal end: 1764 (Catherine II abolished the hetmancy; the Left-Bank hetmans ruled under the tsar from 1659).'
HE1_ZH += '名义终止：1764年（叶卡捷琳娜二世废除盖特曼职位；1659年起左岸诸盖特曼在沙皇治下统治）。'
HET = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'UKR;RUS;BLR', 'name_en': 'Cossack Hetmanate', 'name_zh': '哥萨克盖特曼国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Cossack Hetmanate', 'wikidata': 'Q212439',
                           'founder_en': 'Bohdan Khmelnytsky', 'founder_zh': '博赫丹·赫梅利尼茨基'},
                   spans=[SP(1648, 1659, W + ';' + EOU_P54 + ';' + EOU_P59, HE1_EN, HE1_ZH),
                          SP(1666, 1676, W + ';' + EOU_DOR + ';' + GRY_DOR, HE2_EN, HE2_ZH, cert='disputed', tag=False)],
                   phases=[P(1648, 1654, 'Khmelnytsky\'s rising and Zboriv', '赫梅利尼茨基起义与兹博里夫',
                             'From the rising (1648): Zhovti Vody, Korsun and Pyliavtsi, the Treaty of Zboriv (1649), Berestechko and Bila Tserkva (1651), until the Pereiaslav agreement (1654).',
                             '自起义（1648年）起：黄水、科尔孙与皮利亚夫齐之战，兹博里夫条约（1649年），别列斯捷奇科与比拉采尔克瓦（1651年），至佩列亚斯拉夫协议（1654年）止。'),
                           P(1654, 1659, 'Under the tsar\'s protection', '沙皇保护之下',
                             'From the March Articles (1654): the war with the Commonwealth, the alliance with Sweden, Vyhovsky and Hadiach (1658), Konotop, until the Pereiaslav Articles (1659).',
                             '自三月条款（1654年）起：对共和国之战，与瑞典结盟，维霍夫斯基与哈佳奇（1658年），科诺托普之战，至佩列亚斯拉夫条款（1659年）止。'),
                           P(1666, 1676, 'Doroshenko\'s Right-Bank hetmanate', '多罗申科之右岸盖特曼国',
                             'From the break with the Crown (1666): the Ottoman protection (1669), the Buchach treaty (1672) and the Russian sieges of Chyhyryn, until Doroshenko\'s abdication (1676).',
                             '自与王室决裂（1666年）起：奥斯曼之保护（1669年），布恰奇条约（1672年）与俄军围奇吉林，至多罗申科退位（1676年）止。')],
                   ratings={}, source=W + ';' + EOU_P59, reason_en=TAG[0] + 'S217 C086 (R2 a; D1 a: second span 1666–1676)')

# --- Russian State (C104; R3 a)
RS_EN = ('S217 C104. The anti-Bolshevik Russian state proclaimed by the Act of the Ufa State Conference of 23 September 1918 ("On the formation of the all-Russian '
         'supreme power"), which set up the Provisional All-Russian Government (the Ufa Directory under Avksentiev) as "the sole bearer of the supreme power in the whole '
         'space of the Russian state" and dissolved the regional governments (Komuch, the Provisional Siberian Government; X0790). R3 a: a government that proclaimed its '
         'own state order and governed Siberia and the Urals with its own army, administration and currency (the "Siberian" ruble) for over a year (I3 case note v1.52). '
         'On 18 November 1918 the Council of Ministers in Omsk arrested the Directory and made Admiral Kolchak Supreme Ruler; Denikin, Miller and Yudenich recognised his '
         'supreme command (May–June 1919), so the Armed Forces of South Russia and the Northern and North-Western governments are its parts. After the loss of Omsk '
         '(November 1919) Kolchak transferred the supreme power to Denikin (4 January 1920) and was executed at Irkutsk (7 February); Wrangel succeeded Denikin in the '
         'Crimea (4 April 1920) as Ruler and Commander-in-Chief of South Russia. Ends in 1920 with the evacuation of the Crimea (16 November 1920) (enwiki; WorldStatesmen; '
         'some historians end the state with Kolchak\'s resignation). ' + T_A[0] + '1918 (the Ufa act, the Omsk decrees and the Allied correspondence).')
RS_ZH = ('S217 C104。依1918年9月23日乌法国务会议法令（《关于建立全俄最高政权》）宣告成立之反布尔什维克俄国，设全俄临时政府（阿夫克森齐耶夫之乌法督政府）为“俄国全境最高权力之唯一承担者”，'
         '并解散各地方政府（立宪会议委员会、西伯利亚临时政府；X0790）。R3 a：一自宣国家秩序、以自身之军队、行政与货币（“西伯利亚卢布”）治理西伯利亚与乌拉尔逾一年之政府（I3 v1.52案例注释）。'
         '1918年11月18日鄂木斯克部长会议逮捕督政府，立高尔察克海军上将为最高执政；邓尼金、米勒与尤登尼奇承认其最高统帅权（1919年5—6月），故南俄武装力量及北方与西北政府为其组成部分。'
         '失鄂木斯克（1919年11月）后，高尔察克将最高权力移交邓尼金（1920年1月4日），于伊尔库茨克被处决（2月7日）；弗兰格尔于克里米亚继邓尼金（1920年4月4日）为南俄执政兼总司令。'
         '1920年终：克里米亚撤离（1920年11月16日）（英文维基；WorldStatesmen；部分史家以高尔察克辞职为其终）。' + T_A[1] + '1918年（乌法法令、鄂木斯克诸令与协约国往来文书）。')
RST = d.add_polity(fields={'region_id': EE, 'region2_id': 'reg.north_asia', 'evidence_tier': 'A', 'present_day_codes': 'RUS;UKR;KAZ', 'name_en': 'Russian State',
                           'name_zh': '俄罗斯国', 'qualifier_en': '1918–1920', 'qualifier_zh': '1918—1920年', 'enwiki': 'Russian State (1918–1920)',
                           'wikidata': 'Q4398229', 'founder_en': 'Nikolai Avksentiev', 'founder_zh': '尼古拉·阿夫克森齐耶夫'},
                   spans=[SP(1918, 1920, W + ';' + WS_RCW, RS_EN, RS_ZH)],
                   phases=[P(1918, 1920, 'The Directory and Kolchak', '督政府与高尔察克',
                             'From the Ufa act (1918): the Directory, Kolchak\'s coup, the spring offensive of 1919 and Denikin\'s march on Moscow, until Kolchak\'s resignation (January 1920).',
                             '自乌法法令（1918年）起：督政府，高尔察克政变，1919年春季攻势与邓尼金进军莫斯科，至高尔察克辞职（1920年1月）止。'),
                           P(1920, 1920, 'Denikin and Wrangel in the south', '南方之邓尼金与弗兰格尔',
                             'From Kolchak\'s transfer of power (January 1920): Novorossiysk, Wrangel\'s Government of South Russia in the Crimea, until the evacuation (November 1920).',
                             '自高尔察克移交权力（1920年1月）起：新罗西斯克，弗兰格尔于克里米亚之南俄政府，至撤离（1920年11月）止。')],
                   ratings={}, source=W + ';' + WS_RCW, reason_en=TAG[0] + 'S217 C104 (R3 a)')

# --- Ukrainian People's Republic (C099; D2 a, D3 a)
UP_EN = ('S217 C099. The Ukrainian republic of the Central Rada and, from December 1918, of the Directory. Starts in 1917: the Third Universal of 20 November 1917 '
         'proclaimed the republic over nine governorates, still in federation with a future democratic Russia, while the Rada governed Kyiv with its General Secretariat '
         'and its own forces and recognised no government in Petrograd (D2 a); the Fourth Universal declared complete independence (dated 22 January 1918), and the '
         'republic signed the Treaty of Brest-Litovsk (9 February 1918). Kyiv was lost to the Bolsheviks for three weeks (February 1918) and the German-backed Hetman '
         'Skoropadsky ruled as the Ukrainian State from 29 April to 14 December 1918 (X0791), both under a year (§3.3a). The Directory, proclaimed on 14 November 1918, '
         'took Kyiv (December 1918), united with the West Ukrainian People\'s Republic (22 January 1919) and fought the Soviets, Denikin and Poland; from the end of 1919 '
         'its army waged the Winter Campaign in the enemy\'s rear and in 1920 returned with Poland (Treaty of Warsaw, April; Kyiv in May). Ends in 1920: the army and '
         'government left Ukrainian territory for internment in Poland (the Directory was in Ukraine to 12 November 1920) (D3 a; Encyclopedia of Ukraine). Nominal end: '
         '1921 (the Peace of Riga, 18 March, by which Poland recognised Soviet Ukraine; the government-in-exile continued). ' + T_A[0] + '1917 (the Universals and the '
         'Rada\'s laws).')
UP_ZH = ('S217 C099。中央拉达、1918年12月起督政府之乌克兰共和国。1917年为始：1917年11月20日第三次通令宣告建立共和国，辖九省，仍与未来之民主俄国结为联邦，而拉达以其总书记处与自身武装治理基辅，'
         '不承认彼得格勒任何政府（D2 a）；第四次通令宣布完全独立（署1918年1月22日），共和国签订布列斯特—立托夫斯克条约（1918年2月9日）。基辅一度失于布尔什维克三周（1918年2月），德国扶持之'
         '斯科罗帕茨基盖特曼以乌克兰国之名统治于1918年4月29日至12月14日（X0791），二者均不足一年（§3.3a）。督政府1918年11月14日宣告成立，取基辅（1918年12月），与西乌克兰人民共和国合并'
         '（1919年1月22日），与苏维埃、邓尼金及波兰交战；1919年底起其军于敌后进行冬季远征，1920年随波兰返回（华沙条约，4月；5月取基辅）。1920年终：军队与政府离开乌克兰领土，入波兰被拘'
         '（督政府在乌克兰至1920年11月12日）（D3 a；《乌克兰百科全书》）。名义终止：1921年（3月18日里加和约，波兰承认苏维埃乌克兰；流亡政府续存）。' + T_A[1] + '1917年（诸通令与拉达之法律）。')
UPR = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'UKR', 'name_en': 'Ukrainian People\'s Republic', 'name_zh': '乌克兰人民共和国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Ukrainian People\'s Republic', 'wikidata': 'Q243610',
                           'founder_en': 'Mykhailo Hrushevsky', 'founder_zh': '米哈伊洛·赫鲁舍夫斯基'},
                   spans=[SP(1917, 1920, W + ';' + EOU_UNR, UP_EN, UP_ZH)],
                   phases=[P(1917, 1918, 'The Central Rada', '中央拉达',
                             'From the Third Universal (1917): independence, the Soviet invasion, Brest-Litovsk and the German occupation, until Skoropadsky\'s coup (April 1918).',
                             '自第三次通令（1917年）起：独立，苏俄入侵，布列斯特—立托夫斯克与德国占领，至斯科罗帕茨基政变（1918年4月）止。'),
                           P(1918, 1920, 'The Directory', '督政府',
                             'From the Directory\'s rising (November 1918): the Act of Unity (1919), the wars with the Soviets, Denikin and Poland, the alliance with Poland (1920), until the internment (November 1920).',
                             '自督政府起事（1918年11月）起：统一法令（1919年），与苏维埃、邓尼金及波兰之战，与波兰结盟（1920年），至入波被拘（1920年11月）止。')],
                   ratings={}, source=W + ';' + EOU_UNR, reason_en=TAG[0] + 'S217 C099 (D2 a: from 1917; D3 a: to 1920)')
ADDS = [HET, RST, UPR]

# ------------------------------------------------------------------ 2. legacy polities: fields, spans and re-phasing
# --- Russian Empire with Muscovy (P00600)
d.set_polity(RUS, enwiki='Russian Empire', wikidata='Q34266', present_day_codes='RUS;UKR;BLR;MDA;EST;LVA;LTU;POL;FIN;GEO;ARM;AZE;TUR;KAZ', founder_en='Daniel of Moscow',
             founder_zh='莫斯科的丹尼尔', source=W)
RU_EN = ('The Muscovite and Russian monarchy: the Principality of Moscow from 1263, when Daniel, Alexander Nevsky\'s youngest son, received it as his patrimony '
         '(governed by his uncle\'s lieutenants until 1271; Daniel first attested 1282); grand princes of Vladimir from Ivan I (1331/1332) and grand principality from '
         '1389. Vassal of the Golden Horde until 1480 (tribute and the khan\'s yarlyk; I5: tribute alone does not end a polity). Ivan III and Vasily III gathered the Rus\' '
         'lands (Novgorod 1478, Tver 1485, Pskov 1510, Ryazan 1521); tsardom from Ivan IV\'s coronation (1547) and empire from Peter I\'s imperial title (1721), changes of '
         'title only (v1.19, S54 D10–D11). The Time of Troubles (1610–1613) is not a gap: the Council of All the Land and the national militia governed in the name of the '
         'state while the Poles held Moscow, and False Dmitry II and Wladyslaw are rival claimants (S217 C081). Ends 1917: Nicholas II abdicated on 15 March 1917 (N.S.) '
         'and Grand Duke Michael declined the throne the next day; the monarchy ended (R1). The Provisional Government (which proclaimed the Russian Republic on 14 '
         'September) governed until the October Revolution (7 November 1917); at about eight months it is not counted as a polity (I3; X0786) (enwiki; History Files; '
         'Britannica). ' + T_A[0] + '1282 (the chronicles on Daniel of Moscow).')
RU_ZH = ('莫斯科与俄罗斯君主国：1263年起之莫斯科公国，是年亚历山大·涅夫斯基幼子丹尼尔受之为世袭领地（1271年前由其叔父之代理人治理；丹尼尔首见于1282年）；自伊凡一世（1331/1332年）起兼弗拉基米尔大公，'
         '1389年起为大公国。至1480年为金帐汗国藩属（纳贡与汗之敕令；I5：纳贡本身不终止政权）。伊凡三世与瓦西里三世聚合罗斯诸地（诺夫哥罗德1478年、特维尔1485年、普斯科夫1510年、梁赞1521年）；'
         '伊凡四世加冕（1547年）称沙皇国，彼得一世称帝（1721年）称帝国，均仅改称号（v1.19，S54 D10—D11）。动乱时期（1610—1613年）不作中断：波兰人据莫斯科时，全国缙绅会议与国民军以国家名义治理，'
         '伪德米特里二世与瓦迪斯瓦夫为对立君主（S217 C081）。1917年终：尼古拉二世于1917年3月15日（新历）退位，米哈伊尔大公次日拒绝继位，君主制终结（R1）。临时政府（9月14日宣布俄罗斯共和国）'
         '执政至十月革命（1917年11月7日）；仅约八个月，不计为政权（I3；X0786）（英文维基；History Files；《不列颠百科全书》）。' + T_A[1] + '1282年（编年史所载莫斯科的丹尼尔）。')
SPN(RUS, 1, W + ';' + HF_RUS + ';' + BRIT_RUS, RU_EN, RU_ZH, start=1263, end=1917, start_precision='exact', end_precision='exact', certainty='probable')
rp(RUS, [P(1263, 1325, 'Daniel and Yury', '丹尼尔与尤里',
           'From Daniel\'s appanage (1263): Kolomna and Pereslavl won, Yury\'s struggle with Tver for the grand-princely yarlyk (1318–1322), until Yury\'s murder at the Horde (1325).',
           '自丹尼尔受封（1263年）起：取科洛姆纳与佩列斯拉夫尔，尤里与特维尔争夺大公敕令（1318—1322年），至尤里于汗廷被杀（1325年）止。'),
         P(1325, 1359, 'Ivan Kalita and his sons', '伊凡·卡利塔及其诸子',
           'From Ivan I (1325): the metropolitan\'s seat in Moscow (1325), the yarlyk for Vladimir (1331/1332), the Horde\'s tribute collected by Moscow, Simeon and Ivan II, until 1359.',
           '自伊凡一世（1325年）起：都主教驻莫斯科（1325年），获弗拉基米尔敕令（1331/1332年），由莫斯科征收汗国贡赋，西缅与伊凡二世，至1359年止。'),
         P(1359, 1425, 'Dmitry Donskoy and Vasily I', '德米特里·顿斯科伊与瓦西里一世',
           'From Dmitry\'s accession (1359): the stone Kremlin, the wars with Lithuania and Tver, Kulikovo (1380), the grand principality (1389) and Nizhny Novgorod (1392), until 1425.',
           '自德米特里即位（1359年）起：石砌克里姆林宫，对立陶宛与特维尔之战，库利科沃之战（1380年），大公国（1389年）与下诺夫哥罗德（1392年），至1425年止。'),
         P(1425, 1462, 'Vasily II and the dynastic war', '瓦西里二世与王朝内战',
           'From Vasily II\'s accession (1425): the war with Yury of Zvenigorod and his sons (1425–1453), captivity at Suzdal (1445), the autocephalous church (1448), until 1462.',
           '自瓦西里二世即位（1425年）起：与兹韦尼哥罗德的尤里及其诸子之战（1425—1453年），于苏兹达尔被俘（1445年），教会自主（1448年），至1462年止。'),
         P(1462, 1533, 'Ivan III and Vasily III', '伊凡三世与瓦西里三世',
           'From Ivan III (1462): Novgorod (1478), the Ugra (1480), Tver (1485), the Sudebnik (1497), the wars with Lithuania, Pskov (1510), Smolensk (1514), until Vasily III\'s death (1533).',
           '自伊凡三世（1462年）起：诺夫哥罗德（1478年），乌格拉河（1480年），特维尔（1485年），法典（1497年），对立陶宛诸战，普斯科夫（1510年），斯摩棱斯克（1514年），至瓦西里三世卒（1533年）止。'),
         P(1533, 1584, 'Ivan IV', '伊凡四世',
           'From Elena Glinskaya\'s regency (1533): the tsardom (1547), Kazan (1552) and Astrakhan (1556), the Livonian War, the oprichnina, the burning of Moscow (1571), Sibir (1582), until 1584.',
           '自叶连娜·格林斯卡娅摄政（1533年）起：沙皇国（1547年），喀山（1552年）与阿斯特拉罕（1556年），立窝尼亚战争，特辖制，莫斯科被焚（1571年），西伯利亚（1582年），至1584年止。'),
         P(1584, 1613, 'Feodor I, Godunov and the Troubles', '费奥多尔一世、戈东诺夫与动乱',
           'From Feodor I (1584): the patriarchate (1589), the end of the Rurikids (1598), Boris Godunov, the famine, the pretenders and the Polish occupation, until Michael\'s election (1613).',
           '自费奥多尔一世（1584年）起：牧首制（1589年），留里克王朝绝嗣（1598年），鲍里斯·戈东诺夫，饥荒，诸僭称者与波兰占领，至米哈伊尔当选（1613年）止。'),
         P(1613, 1682, 'The first Romanovs', '最初之罗曼诺夫诸帝',
           'From Michael\'s election (1613): Stolbovo and Deulino, the Ulozhenie (1649), the Pereiaslav agreement (1654), the war with Poland and Andrusovo (1667), the schism, Razin, until 1682.',
           '自米哈伊尔当选（1613年）起：斯托尔博沃与杰乌利诺，会典（1649年），佩列亚斯拉夫协议（1654年），对波兰之战与安德鲁索沃（1667年），教会分裂，拉辛，至1682年止。'),
         P(1682, 1725, 'Peter the Great', '彼得大帝',
           'From the Streltsy rising and Sophia\'s regency (1682): Nerchinsk (1689), Azov, the Great Northern War, Poltava (1709), St Petersburg, the colleges, the empire (1721), until 1725.',
           '自射击军起事与索菲亚摄政（1682年）起：尼布楚（1689年），亚速，大北方战争，波尔塔瓦（1709年），圣彼得堡，委员会制，帝国（1721年），至1725年止。'),
         P(1725, 1801, 'The empresses and Catherine II', '女皇时代与叶卡捷琳娜二世',
           'From Catherine I (1725): the palace coups, the Seven Years\' War, Catherine II\'s Turkish wars, the Crimea (1783) and the partitions of Poland (1772–1795), until Paul\'s murder (1801).',
           '自叶卡捷琳娜一世（1725年）起：宫廷政变，七年战争，叶卡捷琳娜二世之对土耳其诸战，克里米亚（1783年）与瓜分波兰（1772—1795年），至保罗遇刺（1801年）止。'),
         P(1801, 1855, 'Alexander I and Nicholas I', '亚历山大一世与尼古拉一世',
           'From Alexander I (1801): Finland (1809), Napoleon\'s invasion (1812) and Paris (1814), Congress Poland, the Decembrists (1825), the Caucasus, until the Crimean War (1853–1856) and 1855.',
           '自亚历山大一世（1801年）起：芬兰（1809年），拿破仑入侵（1812年）与入巴黎（1814年），波兰王国，十二月党人（1825年），高加索，至克里米亚战争（1853—1856年）与1855年止。'),
         P(1855, 1905, 'Reform and reaction', '改革与反动',
           'From Alexander II (1855): the emancipation of the serfs (1861), the zemstvos and courts, Central Asia, the war of 1877–1878, Alexander III, the Trans-Siberian railway, until 1905.',
           '自亚历山大二世（1855年）起：解放农奴（1861年），地方自治与司法改革，中亚，1877—1878年之战，亚历山大三世，西伯利亚铁路，至1905年止。'),
         P(1905, 1917, 'The Duma monarchy and the war', '杜马君主制与战争',
           'From the revolution of 1905: the October Manifesto and the Fundamental Laws (1906), the Duma, Stolypin\'s reforms, the First World War, until the February Revolution (1917).',
           '自1905年革命起：十月宣言与基本法（1906年），杜马，斯托雷平改革，第一次世界大战，至二月革命（1917年）止。')],
   src=W + ';' + BRIT_RUS)

# --- RSFSR (P01068)
d.set_polity(RSF, enwiki='Russian Soviet Federative Socialist Republic', wikidata='Q2184', present_day_codes='RUS;KAZ;UZB;TKM;KGZ;TJK', source=W)
RF_EN = ('Soviet Russia from the October Revolution (7 November 1917), when the Second Congress of Soviets set up the Council of People\'s Commissars under Lenin; '
         'Russian Soviet Republic from January 1918, Russian Socialist Federative Soviet Republic under the constitution of 10 July 1918, with the Turkestan ASSR (1918) and '
         'the Kirghiz (Kazakh) ASSR (1920). The Bolshevik regime that founded the state built the party-state (v1.14 (3)). Civil War 1918–1921 against the Russian '
         'State (from 1918) and the other White and national governments; the New Economic Policy from 1921. Ends 1922: with the Ukrainian and Byelorussian SSRs and the '
         'Transcaucasian SFSR it founded the Union of Soviet Socialist Republics (Treaty of 30 December 1922) and continued as a member republic (S52: a member ends when '
         'it joins a federal state). ' + T_A[0] + '1917 (the decrees of the Congress of Soviets and the Council of People\'s Commissars).')
RF_ZH = ('自十月革命（1917年11月7日）起之苏维埃俄国，第二次全俄苏维埃代表大会成立以列宁为首之人民委员会；1918年1月称俄罗斯苏维埃共和国，1918年7月10日宪法定名俄罗斯社会主义联邦苏维埃共和国，'
         '辖突厥斯坦自治共和国（1918年）与吉尔吉斯（哈萨克）自治共和国（1920年）。建国之布尔什维克政权建立党国体制（v1.14 (3)）。1918—1921年与俄罗斯国（1918年起）及其他白军与民族政府内战；'
         '1921年起行新经济政策。1922年终：与乌克兰、白俄罗斯两苏维埃社会主义共和国及外高加索苏维埃联邦社会主义共和国组成苏维埃社会主义共和国联盟（1922年12月30日条约），自身作为加盟共和国存续'
         '（S52：成员加入联邦国家即终）。' + T_A[1] + '1917年（苏维埃代表大会与人民委员会之法令）。')
SPN(RSF, 1, W, RF_EN, RF_ZH, start=1917, end=1922, start_precision='exact', end_precision='exact', certainty='probable')
rp(RSF, [P(1917, 1918, 'Revolution and Brest-Litovsk', '革命与布列斯特—立托夫斯克',
           'From the October Revolution (1917): the decrees on peace and land, the dispersal of the Constituent Assembly, the Treaty of Brest-Litovsk, until the constitution (July 1918).',
           '自十月革命（1917年）起：和平与土地法令，解散立宪会议，布列斯特—立托夫斯克条约，至宪法（1918年7月）止。'),
         P(1918, 1921, 'Civil war and war communism', '内战与战时共产主义',
           'From the constitution (1918): the Red Terror, war communism, the wars with the Russian State, the national republics and Poland, until the Kronstadt rising and the NEP (1921).',
           '自宪法（1918年）起：红色恐怖，战时共产主义，与俄罗斯国、诸民族共和国及波兰之战，至喀琅施塔得起义与新经济政策（1921年）止。'),
         P(1921, 1922, 'The New Economic Policy', '新经济政策',
           'From the NEP (1921): the Peace of Riga, the famine of 1921–1922, the end of the civil war in the Far East, until the Union Treaty (December 1922).',
           '自新经济政策（1921年）起：里加和约，1921—1922年饥荒，远东内战结束，至联盟条约（1922年12月）止。')],
   src=W)

# ------------------------------------------------------------------ 2b. names
NAMES = [(HET, 'official', 'Zaporozhian Host', '扎波罗热军团', '', '', W, 'The state\'s own name (Viisko Zaporozke); "Hetmanate" (Hetmanshchyna) is a 19th-century term (enwiki)', '国家自称（扎波罗热军团）；“盖特曼国”为19世纪之称（英文维基）'),
         (HET, 'alternative', 'Little Russia', '小俄罗斯', '', '', W, 'The name in the correspondence with Moscow (Malorossiya)', '与莫斯科往来文书中之称'),
         (RST, 'alternative', 'Omsk Government', '鄂木斯克政府', '1918', '1920', W, 'The Kolchak government at Omsk, its usual name in English', '鄂木斯克之高尔察克政府，英文常用之称'),
         (RST, 'alternative', 'Government of South Russia', '南俄政府', '1920', '1920', W, 'Wrangel\'s government in the Crimea (April – November 1920)', '弗兰格尔于克里米亚之政府（1920年4—11月）'),
         (UPR, 'alternative', 'Ukrainian National Republic', '乌克兰民族共和国', '', '', EOU_UNR, 'Ukrainska Narodnia Respublika, UNR (Encyclopedia of Ukraine)', '乌克兰民族共和国（《乌克兰百科全书》）')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
PR, GP, TS, EM, EF, RG, CM = ('title.prince_wanggong', 'title.grand_prince', 'title.tsar', 'title.emperor', 'title.empress_nvhuang', 'title.regent_shezheng',
                              'title.chairman_of_the_council_of_ministers_dachenhuiyizhuxi')

# --- Russian Empire with Muscovy (enwiki "List of Russian monarchs"; History Files to 1547; Britannica "Leaders of Russia from 1276")
LM = ('enwiki "List of Russian monarchs"; History Files', '英文维基“俄国君主列表”；History Files')
LT_ = ('enwiki "List of Russian monarchs"; Britannica', '英文维基“俄国君主列表”；《不列颠百科全书》')
MS, TSR = W + ';' + HF_RUS, W + ';' + BRIT_RUS
for rid, en, zh, s, e, title, kw, cert, xe, xz, src, lst, alt, altz in [
        ('R009956', 'Daniel', '丹尼尔', 1263, 1303, PR, {}, 'probable', 'Daniel Alexandrovich, given Moscow on his father\'s death (1263, the Book of Degrees); first attested 1282; died 5 March 1303', '丹尼尔·亚历山德罗维奇，父卒时受莫斯科（1263年，《品级书》）；1282年首见于记载；1303年3月5日卒', MS, LM, 'Daniel of Moscow', '莫斯科的丹尼尔'),
        ('R009957', 'Yury', '尤里·达尼洛维奇', 1303, 1325, PR, {}, 'probable', 'Yury Danilovich, also grand prince of Vladimir 1318–1322; killed at the Horde by Dmitry of Tver (1325)', '尤里·达尼洛维奇，1318—1322年兼弗拉基米尔大公；于汗廷为特维尔的德米特里所杀（1325年）', MS, LM, 'Yury of Moscow', '莫斯科的尤里'),
        ('R009958', 'Ivan I', '伊凡一世', 1325, 1340, GP, {}, 'probable', 'Ivan Kalita, grand prince of Vladimir from 1328 (with Alexander of Suzdal to 1331); History Files to 1341; died 31 March 1340', '伊凡·卡利塔，1328年起为弗拉基米尔大公（至1331年与苏兹达尔的亚历山大共治）；History Files作至1341年；1340年3月31日卒', MS, LM, 'Ivan Kalita', '伊凡·卡利塔'),
        ('R009959', 'Simeon', '西缅', 1340, 1353, GP, {}, 'probable', 'Simeon the Proud, "grand prince of all Rus\'"; died of the plague (27 April 1353)', '骄傲者西缅，“全罗斯大公”；死于瘟疫（1353年4月27日）', MS, LM, 'Simeon the Proud', '骄傲者西缅'),
        ('R009960', 'Ivan II', '伊凡二世', 1353, 1359, GP, {}, 'probable', 'Ivan the Fair; died 13 November 1359', '美男子伊凡；1359年11月13日卒', MS, LM, 'Ivan the Fair', '美男子伊凡'),
        ('R009961', 'Dmitry Donskoy', '德米特里·顿斯科伊', 1359, 1389, GP, {}, 'probable', 'grand prince of Vladimir from 1363 (Dmitry of Suzdal held the yarlyk 1360–1362); victor of Kulikovo (1380); died 19 May 1389', '1363年起为弗拉基米尔大公（苏兹达尔的德米特里1360—1362年持敕令）；库利科沃之战胜者（1380年）；1389年5月19日卒', MS, LM, '', ''),
        ('R009962', 'Vasily I', '瓦西里一世', 1389, 1425, GP, {}, 'probable', 'died 27 February 1425', '1425年2月27日卒', MS, LM, '', ''),
        ('R009963', 'Vasily II', '瓦西里二世', 1425, 1433, GP, {}, 'probable', 'under the regency of his mother Sophia of Lithuania; driven out by Yury of Zvenigorod (1433)', '其母立陶宛的索菲娅摄政；为兹韦尼哥罗德的尤里所逐（1433年）', MS, LM, 'Vasily the Dark', '盲者瓦西里'),
        ('R009964', 'Yury of Zvenigorod', '兹韦尼哥罗德的尤里', 1433, 1433, GP, {}, 'probable', 'first tenure at Moscow (spring 1433; History Files)', '首次据莫斯科（1433年春；History Files）', MS, LM, '', ''),
        ('R009965', 'Vasily II', '瓦西里二世', 1433, 1434, GP, {}, 'probable', 'restored (History Files)', '复位（History Files）', MS, LM, 'Vasily the Dark', '盲者瓦西里'),
        ('R009966', 'Yury of Zvenigorod', '兹韦尼哥罗德的尤里', 1434, 1434, GP, {}, 'probable', '31 March – 5 June 1434; died in Moscow', '1434年3月31日—6月5日；卒于莫斯科', MS, LM, '', ''),
        ('R009967', 'Vasily II', '瓦西里二世', 1435, 1445, GP, {}, 'probable', 'restored after Vasily Kosoy (1435); captured by the Kazan Tatars at Suzdal (7 July 1445) and ransomed', '瓦西里·科索伊之后复位（1435年）；于苏兹达尔为喀山鞑靼所俘（1445年7月7日），赎回', MS, LM, 'Vasily the Dark', '盲者瓦西里'),
        ('R009968', 'Dmitry Shemyaka', '德米特里·舍米亚卡', 1445, 1445, GP, {}, 'disputed', 'held Moscow during Vasily II\'s captivity (History Files 1445–1446; not in enwiki\'s list)', '于瓦西里二世被俘期间据莫斯科（History Files作1445—1446年；英文维基列表未载）', MS, LM, '', ''),
        ('R009969', 'Vasily II', '瓦西里二世', 1445, 1446, GP, {}, 'probable', 'returned from captivity; blinded by Shemyaka (February 1446)', '自被俘归来；为舍米亚卡刺瞎（1446年2月）', MS, LM, 'Vasily the Dark', '盲者瓦西里'),
        ('R009970', 'Dmitry Shemyaka', '德米特里·舍米亚卡', 1446, 1447, GP, {}, 'probable', '1446 – 26 March 1447', '1446年—1447年3月26日', MS, LM, '', ''),
        ('R009971', 'Vasily II', '瓦西里二世', 1447, 1462, GP, {}, 'probable', 'restored 27 February 1447; co-ruler his son Ivan from 1449; died 27 March 1462', '1447年2月27日复位；1449年起其子伊凡共治；1462年3月27日卒', MS, LM, 'Vasily the Dark', '盲者瓦西里'),
        ('R009972', 'Ivan III', '伊凡三世', 1462, 1505, GP, {}, 'probable', 'Ivan the Great, "sovereign of all Rus\'"; died 6 November 1505', '伊凡大帝，“全罗斯君主”；1505年11月6日卒', MS, LM, 'Ivan the Great', '伊凡大帝'),
        ('R009973', 'Vasily III', '瓦西里三世', 1505, 1533, GP, {}, 'probable', 'died 13 December 1533', '1533年12月13日卒', MS, LM, '', ''),
        ('R009974', 'Ivan IV', '伊凡四世', 1533, 1547, GP, {}, 'probable', 'grand prince from the age of three, under the regency of Elena Glinskaya (1533–1538) and the boyars; crowned tsar 16 January 1547', '三岁即大公位，叶连娜·格林斯卡娅（1533—1538年）与诸大贵族摄政；1547年1月16日加冕为沙皇', MS, LM, 'Ivan the Terrible', '伊凡雷帝'),
        ('R024252', 'Ivan IV', '伊凡四世', 1547, 1584, TS, {}, 'probable', 'tsar from his coronation (16 January 1547); in 1575–1576 he set up Simeon Bekbulatovich as nominal "grand prince of all Rus\'"; died 28 March 1584', '1547年1月16日加冕起为沙皇；1575—1576年立西缅·别克布拉托维奇为名义上之“全罗斯大公”；1584年3月28日卒', TSR, LT_, 'Ivan the Terrible', '伊凡雷帝'),
        ('R015405', 'Feodor I', '费奥多尔一世', 1584, 1598, TS, {}, 'probable', 'the last Rurikid tsar, with Boris Godunov as regent; died 17 January 1598 (his widow Irina was proclaimed for some weeks)', '留里克王朝末代沙皇，鲍里斯·戈东诺夫摄政；1598年1月17日卒（其遗孀伊琳娜被拥立数周）', TSR, LT_, '', ''),
        ('R015406', 'Boris Godunov', '鲍里斯·戈东诺夫', 1598, 1605, TS, {}, 'probable', 'elected by the Zemsky Sobor (21 February O.S. 1598); died 13 April O.S. 1605', '为缙绅会议所选（旧历1598年2月21日）；旧历1605年4月13日卒', TSR, LT_, '', ''),
        ('R015407', 'Feodor II', '费奥多尔二世', 1605, 1605, TS, {}, 'probable', 'April–June 1605; murdered by the pretender\'s partisans', '1605年4—6月；为僭称者之党羽所杀', TSR, LT_, '', ''),
        ('R015408', 'False Dmitry I', '伪德米特里一世', 1605, 1606, TS, {}, 'probable', 'June 1605 – 17 May O.S. 1606, the only pretender crowned in Moscow; killed in a boyar rising', '1605年6月—旧历1606年5月17日，唯一于莫斯科加冕之僭称者；于大贵族起事中被杀', TSR, LT_, '', ''),
        ('R015409', 'Vasily IV', '瓦西里四世', 1606, 1610, TS, {}, 'probable', 'Vasily Shuisky, proclaimed by his supporters; deposed by the boyars (17 July 1610)', '瓦西里·舒伊斯基，为其支持者所拥立；为大贵族所废（1610年7月17日）', TSR, LT_, 'Vasily Shuisky', '瓦西里·舒伊斯基'),
        ('R015410', 'Michael', '米哈伊尔', 1613, 1645, TS, {}, 'probable', 'elected by the Zemsky Sobor (21 February O.S. 1613), crowned 11 July O.S. 1613; his father Patriarch Filaret co-ruled as "great sovereign" (1619–1633); died 12 July 1645', '为缙绅会议所选（旧历1613年2月21日），旧历1613年7月11日加冕；其父菲拉列特牧首以“大君主”共治（1619—1633年）；1645年7月12日卒', TSR, LT_, 'Michael Romanov', '米哈伊尔·罗曼诺夫'),
        ('R015411', 'Alexis', '阿列克谢', 1645, 1676, TS, {}, 'probable', 'died 29 January 1676', '1676年1月29日卒', TSR, LT_, '', ''),
        ('R015412', 'Feodor III', '费奥多尔三世', 1676, 1682, TS, {}, 'probable', 'died 7 May 1682', '1682年5月7日卒', TSR, LT_, '', ''),
        ('R015413', 'Ivan V', '伊凡五世', 1682, 1696, TS, {}, 'probable', 'senior co-tsar with Peter I from 1682; died 8 February 1696', '1682年起与彼得一世并立之长沙皇；1696年2月8日卒', TSR, LT_, '', ''),
        ('R015414', 'Peter the Great', '彼得大帝', 1682, 1721, TS, {}, 'probable', 'co-tsar with Ivan V under Sophia\'s regency (1682–1689), sole tsar from 1696; emperor from 2 November 1721', '索菲亚摄政时与伊凡五世并立（1682—1689年），1696年起独为沙皇；1721年11月2日起称帝', TSR, LT_, 'Peter I', '彼得一世'),
        ('R024253', 'Peter the Great', '彼得大帝', 1721, 1725, EM, {}, 'probable', 'emperor from 2 November 1721; died 8 February 1725', '1721年11月2日起称帝；1725年2月8日卒', TSR, LT_, 'Peter I', '彼得一世'),
        ('R016281', 'Catherine I', '叶卡捷琳娜一世', 1725, 1727, EF, {}, 'probable', 'Peter I\'s widow, raised by the guards; died 17 May 1727', '彼得一世遗孀，为近卫军所立；1727年5月17日卒', TSR, LT_, '', ''),
        ('R016282', 'Peter II', '彼得二世', 1727, 1730, EM, {}, 'probable', 'grandson of Peter I; died 30 January 1730', '彼得一世之孙；1730年1月30日卒', TSR, LT_, '', ''),
        ('R016283', 'Anna', '安娜', 1730, 1740, EF, {}, 'probable', 'daughter of Ivan V; tore up the Supreme Privy Council\'s conditions; died 28 October 1740', '伊凡五世之女；撕毁最高枢密院之条件；1740年10月28日卒', TSR, LT_, '', ''),
        ('R016284', 'Ivan VI', '伊凡六世', 1740, 1741, EM, {}, 'probable', 'an infant, deposed by Elizabeth\'s coup (6 December 1741)', '幼主，为伊丽莎白政变所废（1741年12月6日）', TSR, LT_, '', ''),
        ('R016285', 'Elizabeth', '伊丽莎白', 1741, 1762, EF, {}, 'probable', 'daughter of Peter I; died 5 January 1762', '彼得一世之女；1762年1月5日卒', TSR, LT_, '', ''),
        ('R016286', 'Peter III', '彼得三世', 1762, 1762, EM, {}, 'probable', 'January–July 1762; deposed by his wife\'s coup', '1762年1—7月；为其妻之政变所废', TSR, LT_, '', ''),
        ('R016287', 'Catherine II', '叶卡捷琳娜二世', 1762, 1796, EF, {}, 'probable', 'Catherine the Great; died 17 November 1796', '叶卡捷琳娜大帝；1796年11月17日卒', TSR, LT_, 'Catherine the Great', '叶卡捷琳娜大帝'),
        ('R016288', 'Paul I', '保罗一世', 1796, 1801, EM, {}, 'probable', 'murdered 23 March 1801', '1801年3月23日遇刺', TSR, LT_, '', ''),
        ('R016289', 'Alexander I', '亚历山大一世', 1801, 1825, EM, {}, 'probable', 'also grand duke of Finland (1809) and king of Poland (1815); died 1 December 1825', '兼芬兰大公（1809年）与波兰国王（1815年）；1825年12月1日卒', TSR, LT_, '', ''),
        ('R016290', 'Nicholas I', '尼古拉一世', 1825, 1855, EM, {}, 'probable', 'died 2 March 1855', '1855年3月2日卒', TSR, LT_, '', ''),
        ('R016291', 'Alexander II', '亚历山大二世', 1855, 1881, EM, {}, 'probable', 'the Liberator; assassinated 13 March 1881', '解放者；1881年3月13日遇刺', TSR, LT_, '', ''),
        ('R016292', 'Alexander III', '亚历山大三世', 1881, 1894, EM, {}, 'probable', 'died 1 November 1894', '1894年11月1日卒', TSR, LT_, '', ''),
        ('R016293', 'Nicholas II', '尼古拉二世', 1894, 1917, EM, {}, 'probable', 'abdicated 15 March 1917; his brother Michael declined the throne the next day', '1917年3月15日退位；其弟米哈伊尔次日拒绝继位', TSR, LT_, '', '')]:
    R(RUS, rid, en, zh, s, e, title, **kw, cert=cert, src=src, lst=lst, x_en=xe, x_zh=xz, alt_en=alt, alt_zh=altz)
R(RUS, None, 'Vasily Kosoy', '瓦西里·科索伊', 1434, 1435, GP, cert='probable', src=MS, lst=LM, x_en='son of Yury of Zvenigorod, at Moscow from 5 June 1434 (History Files 1434–1435); blinded by Vasily II (1436)', x_zh='兹韦尼哥罗德的尤里之子，1434年6月5日起据莫斯科（History Files作1434—1435年）；为瓦西里二世刺瞎（1436年）')
R(RUS, None, 'Elena Glinskaya', '叶连娜·格林斯卡娅', 1533, 1538, RG, role='regent', src=W, lst=LM, x_en='mother of Ivan IV, regent until her death (3 April 1538)', x_zh='伊凡四世之母，摄政至卒（1538年4月3日）')
R(RUS, None, 'False Dmitry II', '伪德米特里二世', 1607, 1610, TS, role='rival_claimant', sp='circa', src=W, lst=('enwiki "False Dmitry II"', '英文维基“伪德米特里二世”'), x_en='the "Thief of Tushino", whose camp near Moscow (1608–1610) had its own boyar council and patriarch (S217 C081); killed at Kaluga (December 1610)', x_zh='“图希诺之贼”，其于莫斯科附近之营地（1608—1610年）自有大贵族会议与牧首（S217 C081）；于卡卢加被杀（1610年12月）')
R(RUS, None, 'Wladyslaw', '瓦迪斯瓦夫', 1610, 1612, TS, role='rival_claimant', cert='disputed', src=W, lst=LM, x_en='son of Sigismund III of Poland, elected tsar by the Seven Boyars (6 September 1610) and recognised while the Polish garrison held Moscow (to November 1612); never came to Russia; renounced the claim in 1634', x_zh='波兰西吉斯蒙德三世之子，为七大贵族推选为沙皇（1610年9月6日），于波兰守军据莫斯科期间（至1612年11月）获承认；从未至俄国；1634年放弃称号', alt_en='Wladyslaw IV Vasa', alt_zh='瓦迪斯瓦夫四世·瓦萨')
R(RUS, None, 'Sophia Alekseyevna', '索菲亚·阿列克谢耶芙娜', 1682, 1689, RG, role='regent', src=W, lst=('enwiki "Sophia Alekseyevna"', '英文维基“索菲亚·阿列克谢耶芙娜”'), x_en='regent for her brothers Ivan V and Peter I after the Streltsy rising (1682) until Peter\'s supporters overthrew her (September 1689)', x_zh='射击军起事（1682年）后为其弟伊凡五世与彼得一世摄政，至彼得之支持者将其推翻（1689年9月）')
R(RUS, None, 'Ernst Johann von Biron', '恩斯特·约翰·冯·比龙', 1740, 1740, RG, role='regent', src=W, lst=('enwiki "Ernst Johann von Biron"', '英文维基“恩斯特·约翰·冯·比龙”'), x_en='regent for Ivan VI from 28 October 1740 until Münnich arrested him (19 November 1740), under a month: noted, not counted as acting', x_zh='1740年10月28日起为伊凡六世摄政，至米尼希将其逮捕（1740年11月19日），不足一月')
R(RUS, None, 'Anna Leopoldovna', '安娜·利奥波多芙娜', 1740, 1741, RG, role='regent', src=W, lst=('enwiki "Anna Leopoldovna"', '英文维基“安娜·利奥波多芙娜”'), x_en='mother of Ivan VI, regent from November 1740 until Elizabeth\'s coup (6 December 1741)', x_zh='伊凡六世之母，1740年11月起摄政，至伊丽莎白政变（1741年12月6日）')
LPM = ('enwiki "List of heads of government of Russia"', '英文维基“俄国政府首脑列表”')
for en, zh, s, e, xe, xz in [('Sergei Witte', '谢尔盖·维特', 1905, 1906, '6 November 1905 – 5 May 1906, the first chairman under the October Manifesto', '1905年11月6日—1906年5月5日，十月宣言后首任主席'),
                             ('Ivan Goremykin', '伊万·戈列梅金', 1906, 1906, '5 May – 21 July 1906', '1906年5月5日—7月21日'),
                             ('Pyotr Stolypin', '彼得·斯托雷平', 1906, 1911, '21 July 1906 – 18 September 1911 (assassinated)', '1906年7月21日—1911年9月18日（遇刺）'),
                             ('Vladimir Kokovtsov', '弗拉基米尔·科科夫佐夫', 1911, 1914, '22 September 1911 – 12 February 1914', '1911年9月22日—1914年2月12日'),
                             ('Ivan Goremykin', '伊万·戈列梅金', 1914, 1916, 'second term, 12 February 1914 – 2 February 1916', '第二任，1914年2月12日—1916年2月2日'),
                             ('Boris Stürmer', '鲍里斯·施蒂默尔', 1916, 1916, '2 February – 23 November 1916', '1916年2月2日—11月23日'),
                             ('Alexander Trepov', '亚历山大·特列波夫', 1916, 1917, '23 November 1916 – 9 January 1917', '1916年11月23日—1917年1月9日'),
                             ('Nikolai Golitsyn', '尼古拉·戈利岑', 1917, 1917, '9 January – 12 March 1917, the last chairman', '1917年1月9日—3月12日，末任主席')]:
    R(RUS, None, en, zh, s, e, CM, role='head_of_government', src=W, lst=LPM, x_en=xe, x_zh=xz)

# --- RSFSR (enwiki "Chairman of the All-Russian Central Executive Committee", "Council of People's Commissars")
LRF = ('enwiki "List of heads of government of Russia"; "All-Russian Central Executive Committee"', '英文维基“俄国政府首脑列表”；“全俄中央执行委员会”')
R(RSF, 'R019760', 'Lev Kamenev', '列夫·加米涅夫', 1917, 1917, 'title.chairman_of_the_central_executive_committee', role='head_of_state', src=W, lst=LRF, x_en='chairman of the All-Russian Central Executive Committee, 9–21 November 1917', x_zh='全俄中央执行委员会主席，1917年11月9—21日')
R(RSF, 'R019761', 'Yakov Sverdlov', '雅科夫·斯维尔德洛夫', 1917, 1919, 'title.chairman_of_the_central_executive_committee', role='head_of_state', src=W, lst=LRF, x_en='21 November 1917 – 16 March 1919 (died); Mikhail Vladimirsky acted for two weeks', x_zh='1917年11月21日—1919年3月16日（卒）；米哈伊尔·弗拉基米尔斯基代理两周')
R(RSF, 'R019763', 'Mikhail Kalinin', '米哈伊尔·加里宁', 1919, 1922, 'title.chairman_of_the_central_executive_committee', role='head_of_state', src=W, lst=LRF, x_en='from 30 March 1919; continued after the Union Treaty', x_zh='1919年3月30日起；联盟条约后续任')
R(RSF, 'R019762', 'Vladimir Lenin', '弗拉基米尔·列宁', 1917, 1922, 'title.chairman_of_the_council_of_peoples_commissars', role='head_of_government', src=W, lst=LRF, x_en='chairman of the Council of People\'s Commissars from 8 November 1917, the party\'s leader; continued as head of the Union government', x_zh='1917年11月8日起任人民委员会主席，党之领袖；联盟成立后任联盟政府首脑')

# --- Cossack Hetmanate (enwiki "Hetman of Zaporizhian Host"; Encyclopedia of Ukraine)
LH = ('enwiki "Cossack Hetmanate", "Hetman of Zaporizhian Host"', '英文维基“哥萨克盖特曼国”“扎波罗热军团盖特曼”')
R(HET, None, 'Bohdan Khmelnytsky', '博赫丹·赫梅利尼茨基', 1648, 1657, 'title.hetman', role='head_of_state', sp='circa', src=W + ';' + EOU_P54, lst=LH, x_en='elected hetman at the Sich (January–February 1648); died 6 August 1657', x_zh='于谢契当选盖特曼（1648年1—2月）；1657年8月6日卒')
R(HET, None, 'Ivan Vyhovsky', '伊万·维霍夫斯基', 1657, 1659, 'title.hetman', role='head_of_state', src=W + ';' + EOU_KHM, lst=LH, x_en='general chancellor, elected by the officers\' council (1657) after Yurii Khmelnytsky\'s brief election; Hadiach (1658) and Konotop (1659); resigned after the Hermanivka council (September–October 1659)', x_zh='总文书，于尤里·赫梅利尼茨基短暂当选后为军官议事会所选（1657年）；哈佳奇（1658年）与科诺托普（1659年）；赫尔马尼夫卡议事会后辞职（1659年9—10月）')
R(HET, None, 'Yurii Khmelnytsky', '尤里·赫梅利尼茨基', 1659, 1659, 'title.hetman', role='head_of_state', src=W + ';' + EOU_P59, lst=LH, x_en='elected September 1659; signed the Pereiaslav Articles (27 October 1659), which end the polity; hetman under the tsar and then the Polish king to 1663', x_zh='1659年9月当选；签署佩列亚斯拉夫条款（1659年10月27日），政权由此而终；此后先后在沙皇与波兰国王下任盖特曼至1663年')
R(HET, None, 'Petro Doroshenko', '彼得罗·多罗申科', 1666, 1676, 'title.hetman', role='head_of_state', cert='disputed', src=W + ';' + EOU_DOR, lst=('enwiki "Petro Doroshenko"; Encyclopedia of Ukraine', '英文维基“彼得罗·多罗申科”；《乌克兰百科全书》'), x_en='acting hetman of the Right Bank from October 1665, hetman from January 1666; sanjak-bey by the sultan\'s proclamation (1 May 1669); abdicated 19 September 1676 (D1 a)', x_zh='1665年10月起任右岸代理盖特曼，1666年1月正式；依苏丹宣告为桑贾克贝伊（1669年5月1日）；1676年9月19日退位（D1 a）')

# --- Russian State (enwiki "Russian State (1918–1920)", "Supreme Ruler of Russia", "List of heads of government of Russia"; WorldStatesmen)
LRS = ('enwiki "Russian State (1918–1920)", "Supreme Ruler of Russia"; WorldStatesmen', '英文维基“俄罗斯国（1918—1920）”“俄国最高执政”；WorldStatesmen')
RSS = W + ';' + WS_RCW
R(RST, None, 'Nikolai Avksentiev', '尼古拉·阿夫克森齐耶夫', 1918, 1918, 'title.chairman_of_the_provisional_all_russian_government', role='head_of_state', src=RSS, lst=LRS, x_en='chairman of the Ufa Directory, 23 September – 18 November 1918 (arrested in the Omsk coup)', x_zh='乌法督政府主席，1918年9月23日—11月18日（于鄂木斯克政变中被捕）')
R(RST, None, 'Alexander Kolchak', '亚历山大·高尔察克', 1918, 1920, 'title.supreme_ruler', role='head_of_state', src=RSS, lst=LRS, x_en='Supreme Ruler from 18 November 1918; transferred the supreme power to Denikin on 4 January 1920; executed at Irkutsk 7 February 1920', x_zh='1918年11月18日起任最高执政；1920年1月4日将最高权力移交邓尼金；1920年2月7日于伊尔库茨克被处决')
R(RST, None, 'Anton Denikin', '安东·邓尼金', 1920, 1920, 'title.commander_in_chief_south_russia', role='head_of_state', src=RSS, lst=LRS, x_en='successor by Kolchak\'s decree of 4 January 1920, though he took neither the title nor the functions of Supreme Ruler; resigned 4 April 1920', x_zh='依高尔察克1920年1月4日之令为继任者，然未受最高执政之称号与职能；1920年4月4日辞职')
R(RST, None, 'Pyotr Wrangel', '彼得·弗兰格尔', 1920, 1920, 'title.ruler_of_south_russia', role='head_of_state', src=RSS, lst=LRS, x_en='4 April – 16 November 1920, the evacuation of the Crimea', x_zh='1920年4月4日—11月16日，克里米亚撤离')
R(RST, None, 'Pyotr Vologodsky', '彼得·沃洛戈茨基', 1918, 1919, 'title.chairman_of_the_council_of_ministers', role='head_of_government', src=W, lst=LPM, x_en='chairman of the All-Russian Council of Ministers, 4 November 1918 – 22 November 1919', x_zh='全俄部长会议主席，1918年11月4日—1919年11月22日')
R(RST, None, 'Viktor Pepelyayev', '维克托·佩佩利亚耶夫', 1919, 1920, 'title.chairman_of_the_council_of_ministers', role='head_of_government', src=W, lst=LPM, x_en='22 November 1919 – 4 January 1920; executed with Kolchak', x_zh='1919年11月22日—1920年1月4日；与高尔察克同被处决')
R(RST, None, 'Alexander Krivoshein', '亚历山大·克里沃舍因', 1920, 1920, 'title.chairman_of_the_council_of_ministers', role='head_of_government', src=W, lst=LPM, x_en='head of Wrangel\'s Government of South Russia, 19 August – 11 November 1920', x_zh='弗兰格尔南俄政府之首，1920年8月19日—11月11日')

# --- Ukrainian People's Republic (enwiki "List of presidents of Ukraine", "List of prime ministers of Ukraine"; Encyclopedia of Ukraine)
LUP = ('enwiki "List of presidents of Ukraine", "List of prime ministers of Ukraine"', '英文维基“乌克兰总统列表”“乌克兰总理列表”')
UPS = W + ';' + EOU_UNR
R(UPR, None, 'Mykhailo Hrushevsky', '米哈伊洛·赫鲁舍夫斯基', 1917, 1918, 'title.chairman_of_the_central_rada', role='head_of_state', src=UPS, lst=LUP, x_en='chairman of the Central Rada until the Hetman coup (29 April 1918)', x_zh='中央拉达主席，至盖特曼政变（1918年4月29日）')
R(UPR, None, 'Volodymyr Vynnychenko', '沃洛季米尔·温尼琴科', 1918, 1919, 'title.chairman_of_the_directorate', role='head_of_state', src=UPS, lst=LUP, x_en='chairman of the Directory from 14 November 1918 (in Kyiv from 19 December) until 10 February 1919; the Ukrainian State of Skoropadsky (April–December 1918) is X0791', x_zh='1918年11月14日起任督政府主席（12月19日入基辅），至1919年2月10日；斯科罗帕茨基之乌克兰国（1918年4—12月）见X0791')
R(UPR, None, 'Symon Petliura', '西蒙·彼得留拉', 1919, 1920, 'title.chairman_of_the_directorate', role='head_of_state', src=UPS, lst=LUP, x_en='chairman of the Directory and supreme otaman from 11 February 1919; in exile from November 1920 until his murder (25 May 1926)', x_zh='1919年2月11日起任督政府主席兼最高统领；1920年11月起流亡，至遇刺（1926年5月25日）')
for en, zh, s, e, xe, xz in [('Volodymyr Vynnychenko', '沃洛季米尔·温尼琴科', 1917, 1918, 'chairman of the General Secretariat (from June 1917) and of the Council of People\'s Ministers to 31 January 1918', '总书记处主席（1917年6月起）及人民部长会议主席，至1918年1月31日'),
                             ('Vsevolod Holubovych', '弗谢沃洛德·霍卢博维奇', 1918, 1918, '31 January – 29 April 1918; arrested by the German authorities', '1918年1月31日—4月29日；为德国当局逮捕'),
                             ('Volodymyr Chekhivsky', '沃洛季米尔·切希夫斯基', 1918, 1919, '26 December 1918 – 13 February 1919', '1918年12月26日—1919年2月13日'),
                             ('Serhiy Ostapenko', '谢尔希·奥斯塔片科', 1919, 1919, '13 February – 9 April 1919', '1919年2月13日—4月9日'),
                             ('Borys Martos', '鲍里斯·马尔托斯', 1919, 1919, '9 April – 27 August 1919', '1919年4月9日—8月27日'),
                             ('Isaak Mazepa', '伊萨克·马泽帕', 1919, 1920, '29 August 1919 – 6 May 1920', '1919年8月29日—1920年5月6日'),
                             ('Viacheslav Prokopovych', '维亚切斯拉夫·普罗科波维奇', 1920, 1920, '26 May 1920 – the internment (November 1920); Andriy Livytsky headed the government in exile from 18 November 1920', '1920年5月26日—入波被拘（1920年11月）；1920年11月18日起安德烈·利维茨基领流亡政府')]:
    R(UPR, None, en, zh, s, e, 'title.chairman_of_the_council_of_peoples_ministers', role='head_of_government', src=UPS, lst=LUP, x_en=xe, x_zh=xz)

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
T, F = 'true', 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W, sp='', ep=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s or a), min(b, e or b)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else F, nen, nzh, cert, src)
            first = False
# Russian Empire (government type changes only at phase starts, V24)
A(RUS, 'government_type', 'gov.mon.feudal', '', 0, 1462, T, 'Princes of the Danilovich house with the boyar council and appanages for the junior princes, under the Horde\'s yarlyk to 1480', '达尼洛维奇家族之公偕大贵族会议，幼支诸公有分封领，至1480年处汗国敕令之下', src=W)
A(RUS, 'government_type', 'gov.mon.absolute', '', 1462, 1905, F, 'Autocracy (samoderzhavie) of the grand prince, tsar and emperor, from Ivan III\'s "sovereign of all Rus\'" to the Fundamental Laws', '大公、沙皇与皇帝之专制，自伊凡三世之“全罗斯君主”至基本法', src=W + ';' + BRIT_RUS)
A(RUS, 'government_type', 'gov.mon.constitutional', '', 1905, 0, F, 'The October Manifesto (1905) and the Fundamental Laws of 1906 with the elected State Duma; the emperor kept the executive and a veto', '十月宣言（1905年）与1906年基本法，设民选国家杜马；皇帝保有行政权与否决权', src=W)
A(RUS, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Russian Orthodoxy: the metropolitan in Moscow from 1325, autocephaly (1448), the patriarchate (1589), the Holy Synod (1721)', '俄罗斯东正教：1325年起都主教驻莫斯科，自主教会（1448年），牧首制（1589年），神圣宗教会议（1721年）', src=W)
A(RUS, 'language', 'lang.old_east_slavic', 'official', 0, 1721, T, 'The Muscovite chancery language (Middle Russian)', '莫斯科之文书语言（中古俄语）', src=W)
A(RUS, 'language', 'lang.russian', 'official', 1721, 0, F, 'Modern Russian, the language of the empire\'s administration', '近代俄语，帝国行政语言', src=W)
A(RUS, 'language', 'lang.church_slavonic', 'liturgical', 0, 0, F, 'Church Slavonic, the language of the liturgy', '教会斯拉夫语，礼拜用语', src=W)
A(RUS, 'ethnic_group', 'eth.rus', 'ruling', 0, 1547, T, 'The Rus\' of the north-east (the Muscovite Russians)', '东北罗斯人（莫斯科俄罗斯人）', src=W)
A(RUS, 'ethnic_group', 'eth.russian', 'ruling', 1547, 0, F, 'Russians; in 1897 Great Russians were 44 per cent of the empire\'s population', '俄罗斯人；1897年大俄罗斯人占帝国人口44%', src=W)
A(RUS, 'capital', 'place.moscow', 'seat', 0, 1712, T, 'Moscow', '莫斯科', src=W)
A(RUS, 'capital', 'place.saint_petersburg', 'seat', 1712, 0, F, 'St Petersburg (Petrograd from 1914); the court was at Moscow in 1728–1730', '圣彼得堡（1914年起称彼得格勒）；1728—1730年宫廷在莫斯科', src=W)
# RSFSR
A(RSF, 'government_type', 'gov.party.communist', '', 0, 0, T, 'The soviet republic of the Bolshevik party (Russian Communist Party from 1918); the Left SRs left the government in 1918', '布尔什维克党（1918年起称俄国共产党）之苏维埃共和国；左派社会革命党1918年退出政府', src=W)
A(RSF, 'ideology', 'ideo.marxism_leninism', 'official', 0, 0, T, 'Bolshevism (Marxism as interpreted by Lenin)', '布尔什维主义（列宁所阐释之马克思主义）', src=W)
A(RSF, 'language', 'lang.russian', 'official', 0, 0, T, 'Russian', '俄语', src=W)
A(RSF, 'ethnic_group', 'eth.russian', 'ruling', 0, 0, T, 'Russians', '俄罗斯人', src=W)
A(RSF, 'capital', 'place.saint_petersburg', 'seat', 0, 1918, F, 'Petrograd, until the government moved to Moscow (March 1918)', '彼得格勒，至政府迁往莫斯科（1918年3月）', src=W)
A(RSF, 'capital', 'place.moscow', 'seat', 1918, 0, T, 'Moscow from 12 March 1918', '1918年3月12日起为莫斯科', src=W)
# Cossack Hetmanate
A(HET, 'government_type', 'gov.military', '', 0, 0, T, 'A Cossack stratocracy: the elected hetman with the general military council and the officers, the regiments serving as territorial units', '哥萨克军事政体：民选盖特曼偕全军议事会与军官团，诸团兼为地方单位', src=W)
A(HET, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Orthodoxy (the metropolitan of Kyiv)', '东正教（基辅都主教）', src=W)
A(HET, 'language', 'lang.ruthenian', 'official', 0, 0, T, 'Ruthenian, the chancery language of the universals', '鲁塞尼亚语，诸通令之文书语言', src=W)
A(HET, 'ethnic_group', 'eth.ukrainian', 'ruling', 0, 0, T, 'Ruthenian (Ukrainian) Cossacks', '鲁塞尼亚（乌克兰）哥萨克', src=W)
A(HET, 'capital', 'place.chyhyryn', 'seat', 0, 0, T, 'Chyhyryn, the hetmans\' residence', '奇吉林，盖特曼驻地', src=W)
# Russian State
A(RST, 'government_type', 'gov.military', '', 0, 0, T, 'The Supreme Ruler\'s military dictatorship with the Council of Ministers, after the Ufa Directory (September–November 1918)', '乌法督政府（1918年9—11月）之后，最高执政偕部长会议之军事独裁', src=W)
A(RST, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Russian Orthodoxy', '俄罗斯东正教', src=W)
A(RST, 'language', 'lang.russian', 'official', 0, 0, T, 'Russian', '俄语', src=W)
A(RST, 'ethnic_group', 'eth.russian', 'ruling', 0, 0, T, 'Russians', '俄罗斯人', src=W)
A(RST, 'capital', 'place.omsk', 'seat', 0, 1919, T, 'Ufa (September – October 1918), then Omsk to November 1919', '乌法（1918年9—10月），后为鄂木斯克至1919年11月', src=RSS)
A(RST, 'capital', 'place.sevastopol', 'seat', 1920, 0, F, 'Sevastopol (April – November 1920); Denikin\'s headquarters were at Yekaterinodar and Novorossiysk', '塞瓦斯托波尔（1920年4—11月）；邓尼金之司令部在叶卡捷琳诺达尔与新罗西斯克', src=RSS)
# Ukrainian People's Republic
A(UPR, 'government_type', 'gov.rep.parliamentary', '', 0, 1918, T, 'The Central Rada with its General Secretariat (Council of People\'s Ministers)', '中央拉达及其总书记处（人民部长会议）', src=UPS)
A(UPR, 'government_type', 'gov.rep.directorial', '', 1918, 0, F, 'The five-member Directory, from 1919 with powers concentrated in its head Petliura', '五人督政府，1919年起权力集中于其首脑彼得留拉', src=UPS)
A(UPR, 'religion', 'rel.eastern_orthodoxy', 'majority', 0, 0, T, 'Orthodoxy (the autocephaly law of 1 January 1919)', '东正教（1919年1月1日之自主教会法）', src=W)
A(UPR, 'language', 'lang.ukrainian', 'official', 0, 0, T, 'Ukrainian', '乌克兰语', src=W)
A(UPR, 'ethnic_group', 'eth.ukrainian', 'ruling', 0, 0, T, 'Ukrainians', '乌克兰人', src=W)
A(UPR, 'capital', 'place.kiev', 'seat', 0, 1919, T, 'Kyiv (lost February 1918, February 1919 and briefly retaken in May 1920)', '基辅（1918年2月、1919年2月失之，1920年5月一度收复）', src=W)
A(UPR, 'capital', 'place.kamianets_podilskyi', 'seat', 1919, 1919, F, 'Kamianets-Podilskyi (June – November 1919)', '卡缅涅茨-波多利斯基（1919年6—11月）', src=W)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def G(a, ay, p, name, yrs, aen='', azh='', pen=EPOP[0], pzh=EPOP[1], cert='probable', pm='estimate', pc='disputed', psrc=W):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, pm, psrc, pc, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh + pzh)
def E(a, ay, p, aen, azh, pen=EPOP[0], pzh=EPOP[1]):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'estimate', W, 'disputed', 'Area: estimate (order of magnitude): ' + aen + ' ' + pen, '面积：估计（数量级）：' + azh + pzh)
GPM, TOR, REM = 'Grand Principality of Moscow', 'Tsardom of Russia', 'Russian Empire'
MEAS = {
    RUS: [G(10.2, 1300, 0.3, GPM, '1294–1304'),
          G(51.3, 1340, 0.5, GPM, '1333–1343'),
          G(164.6, 1390, 1, GPM, '1375–1394'),
          G(317.7, 1445, 2, GPM, '1440–1449'),
          G(2139.3, 1500, 4, GPM, '1497–1501', 'With the Novgorod lands.', '含诺夫哥罗德诸地。'),
          G(3627.5, 1583, 6.5, TOR, '1582–1587', 'With Sibir after Yermak\'s conquest.', '含叶尔马克征服后之西伯利亚汗国。'),
          G(4906.1, 1605, 7, TOR, '1602–1608'),
          G(11524.1, 1655, 9, TOR, '1653–1658', 'With Siberia to the Pacific.', '含至太平洋之西伯利亚。'),
          G(13842, 1710, 15, TOR, '1709–1712', '', '', 'Population: estimate (the first revision of 1719 counted about 15.6 million).', '人口：估计（1719年首次人口登记约1,560万）。'),
          G(15314.5, 1765, 23, REM, '1763–1768', '', '', 'Population: estimate (the third revision of 1762–1767 counted about 23 million).', '人口：估计（1762—1767年第三次人口登记约2,300万）。'),
          G(17585, 1830, 50, REM, '1830–1833', 'With Finland, Congress Poland and Alaska.', '含芬兰、波兰王国与阿拉斯加。'),
          G(22339.1, 1897, 125.6, REM, '1895–1897', 'The Central Asian governorates-general are drawn with the empire.', '中亚诸总督区与帝国同绘。',
            'Population: the first general census (28 January 1897), 125.6 million.', '人口：首次全国普查（1897年1月28日），1.256亿。', pm='census', pc='probable'),
          G(22490.8, 1914, 170, REM, '1914', '', '', 'Population: estimate (about 170 million with Finland in 1914).', '人口：估计（1914年连芬兰约1.7亿）。')],
    RSF: [E(16000, 1918, 90, 'Soviet-held Russia between the October Revolution and the Czechoslovak rising (May 1918), without Ukraine, Finland, the Baltic and the Caucasus.', '十月革命至捷克斯洛伐克军团起事（1918年5月）间苏维埃所控之俄国，不含乌克兰、芬兰、波罗的海与高加索。'),
          E(14500, 1920, 85, 'the Soviet-held territory in mid-1920, after the defeat of Kolchak, without the Far Eastern Republic and the Crimea.', '1920年中苏维埃所控领土，高尔察克败后，不含远东共和国与克里米亚。'),
          E(18300, 1921, 88, 'the RSFSR in 1921–1922, derived from Cliopatria\'s USSR polygon of 1922 (21,206.5 thousand km²) less the other member republics and the Far Eastern Republic.', '1921—1922年之俄罗斯苏维埃联邦社会主义共和国，据Cliopatria 1922年苏联多边形（21,206.5千平方公里）减去其他加盟共和国与远东共和国推算。',
            'Population: estimate (the 1926 census counted 100.9 million in the RSFSR).', '人口：估计（1926年普查俄罗斯苏维埃联邦社会主义共和国1.009亿）。')],
    HET: [E(200, 1650, 1.6, 'the palatinates of Kyiv, Bratslav and Chernihiv under the Treaty of Zboriv.', '兹博里夫条约下之基辅、布拉茨拉夫与切尔尼戈夫三省。'),
          E(250, 1656, 1.4, 'both banks of the Dnieper with the Belarusian regiments (1655–1657).', '第聂伯河两岸连白俄罗斯诸团（1655—1657年）。'),
          E(80, 1670, 0.6, 'the Right Bank south of Kyiv (Bratslav and southern Kyiv palatinates).', '基辅以南之右岸（布拉茨拉夫与基辅南部诸省）。')],
    RST: [E(7000, 1919, 20, 'Siberia, the Urals and the Kazakh steppe under the Omsk government at its height (spring 1919), without the Armed Forces of South Russia\'s changing front.', '鄂木斯克政府鼎盛时（1919年春）所辖西伯利亚、乌拉尔与哈萨克草原，不含南俄武装力量变动之战线。'),
          E(60, 1920, 2, 'the Crimea and northern Taurida under Wrangel.', '弗兰格尔治下之克里米亚与北塔夫里达。')],
    UPR: [E(450, 1918, 26, 'the nine governorates claimed by the Third Universal, much of them held only in part.', '第三次通令所称九省，多仅部分控制。'),
          G(522.7, 1919, 12, 'Ukrainian People\'s Republic', '1919', 'The polygon draws the whole claimed territory; the Directory held far less (western Podolia in the summer of 1919).', '多边形绘全部主张领土；督政府实控远少于此（1919年夏为波多利亚西部）。', cert='disputed')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
GRADED = LEG + ADDS
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Daniel\'s appanage of Moscow', '丹尼尔受封莫斯科', 'evt.succession', 1263, 1263, [(RUS, 'party', 'start')],
     'On Alexander Nevsky\'s death Moscow passed to his youngest son Daniel as his patrimony (the Book of Degrees); the principality was governed by his uncle\'s lieutenants until 1271.', '亚历山大·涅夫斯基卒，莫斯科作为世袭领地归其幼子丹尼尔（《品级书》）；至1271年由其叔父之代理人治理。', {}),
    ('Transfer of the metropolitan see to Moscow', '都主教座迁莫斯科', 'evt.religious', 1325, 1325, [(RUS, 'party', 'phase')],
     'Metropolitan Peter settled in Moscow and was buried in the new Dormition church of the Kremlin (1326), making Moscow the seat of the Rus\' church.', '彼得都主教定居莫斯科，葬于克里姆林宫新建之圣母安息堂（1326年），莫斯科遂为罗斯教会之座。', {}),
    ('Muscovite War of Succession', '莫斯科继承战争', 'evt.civil_war', 1425, 1453, [(RUS, 'party', 'phase')],
     'Yury of Zvenigorod and his sons Vasily Kosoy and Dmitry Shemyaka fought Vasily II for the grand-princely throne; Vasily was blinded (1446) but won, and Shemyaka died at Novgorod (1453).', '兹韦尼哥罗德的尤里及其子瓦西里·科索伊与德米特里·舍米亚卡与瓦西里二世争夺大公位；瓦西里遭刺瞎（1446年）然终胜，舍米亚卡卒于诺夫哥罗德（1453年）。', {}),
    ('Accession of Ivan III', '伊凡三世即位', 'evt.succession', 1462, 1462, [(RUS, 'party', 'phase')],
     'Ivan III, co-ruler since 1449, succeeded Vasily II without a contest and took the style of sovereign of all Rus\'.', '自1449年起共治之伊凡三世无争继瓦西里二世，称全罗斯君主。', {}),
    ('Coronation of Ivan IV as tsar', '伊凡四世加冕为沙皇', 'evt.reform', 1547, 1547, [(RUS, 'party', '')],
     'Metropolitan Macarius crowned Ivan IV "tsar and grand prince of all Rus\'" in the Dormition Cathedral (16 January 1547).', '马卡里都主教于圣母安息大教堂为伊凡四世加冕为“全罗斯沙皇与大公”（1547年1月16日）。', {}),
    ('Regency of Elena Glinskaya', '叶连娜·格林斯卡娅摄政', 'evt.succession', 1533, 1538, [(RUS, 'party', 'phase')],
     'On Vasily III\'s death his widow ruled for the three-year-old Ivan IV, reformed the coinage (1535) and fought Lithuania (1534–1537), until her death (1538).', '瓦西里三世卒，其遗孀为三岁之伊凡四世摄政，改革币制（1535年），与立陶宛交战（1534—1537年），至其卒（1538年）。', {}),
    ('Livonian War', '立窝尼亚战争', 'evt.war', 1558, 1583, [(RUS, 'party', ''), (PLC, 'party', ''), (SWE, 'party', '')],
     'Ivan IV\'s war for Livonia against the Livonian Confederation, Poland–Lithuania and Sweden, lost at the truces of Yam-Zapolsky (1582) and Plussa (1583).', '伊凡四世为争立窝尼亚对立窝尼亚联盟、波兰—立陶宛与瑞典之战，以亚姆—扎波尔斯基（1582年）与普柳萨（1583年）停战失利告终。', {}),
    ('Oprichnina', '特辖制', 'evt.reform', 1565, 1572, [(RUS, 'party', '')],
     'Ivan IV divided the realm into his personal oprichnina, ruled by his oprichniki through terror (the sack of Novgorod, 1570), and the zemshchina, until he abolished it (1572).', '伊凡四世分国为其特辖区与普通区，特辖军以恐怖统治（1570年洗劫诺夫哥罗德），至1572年废除。', {}),
    ('Yermak\'s conquest of Sibir', '叶尔马克征服西伯利亚汗国', 'evt.invasion', 1582, 1582, [(RUS, 'party', ''), (SIB, 'affected', '')],
     'The Cossacks of Yermak, in the Stroganovs\' service, defeated Kuchum and took Isker (October 1582), beginning the Russian conquest of Siberia.', '受雇于斯特罗加诺夫家族之叶尔马克哥萨克击败库楚汗，取伊斯克尔（1582年10月），开启俄国征服西伯利亚。', {}),
    ('Time of Troubles', '动乱时期', 'evt.civil_war', 1598, 1613, [(RUS, 'party', ''), (PLC, 'party', ''), (SWE, 'party', '')],
     'The end of the Rurikids, the famine of 1601–1603, the pretenders, Bolotnikov\'s rising and the Polish and Swedish interventions, ended by the national militia and the election of Michael Romanov.', '留里克王朝绝嗣，1601—1603年饥荒，诸僭称者，博洛特尼科夫起义与波兰、瑞典之干涉，以国民军与米哈伊尔·罗曼诺夫当选告终。', {}),
    ('Polish occupation of Moscow', '波兰占领莫斯科', 'evt.invasion', 1610, 1612, [(RUS, 'affected', ''), (PLC, 'party', '')],
     'After Klushino (July 1610) the Seven Boyars admitted a Polish garrison to the Kremlin; the second national militia under Minin and Pozharsky forced it to surrender (November 1612).', '克卢希诺之战（1610年7月）后七大贵族纳波兰守军入克里姆林宫；米宁与波扎尔斯基之第二国民军迫其投降（1612年11月）。', {}),
    ('Election of Michael Romanov', '米哈伊尔·罗曼诺夫当选', 'evt.election', 1613, 1613, [(RUS, 'party', 'phase')],
     'The Zemsky Sobor elected the sixteen-year-old Michael Romanov tsar (21 February O.S. 1613).', '缙绅会议选十六岁之米哈伊尔·罗曼诺夫为沙皇（旧历1613年2月21日）。', {}),
    ('Khmelnytsky Uprising', '赫梅利尼茨基起义', 'evt.revolt', 1648, 1657, [(HET, 'party', 'start'), (PLC, 'party', '')],
     'Bohdan Khmelnytsky\'s Cossack and peasant rising, allied with the Crimean Tatars, destroyed the Crown armies at Zhovti Vody, Korsun and Pyliavtsi (1648) and founded the Hetmanate.', '博赫丹·赫梅利尼茨基之哥萨克与农民起义，联合克里米亚鞑靼，于黄水、科尔孙与皮利亚夫齐歼灭王军（1648年），建立盖特曼国。', {}),
    ('Treaty of Zboriv', '兹博里夫条约', 'evt.treaty', 1649, 1649, [(HET, 'party', ''), (PLC, 'party', '')],
     'King John Casimir recognised the hetman\'s rule over the palatinates of Kyiv, Bratslav and Chernihiv and a register of 40,000 Cossacks (18 August 1649).', '扬·卡齐米日国王承认盖特曼统治基辅、布拉茨拉夫与切尔尼戈夫三省及四万登记哥萨克（1649年8月18日）。', {}),
    ('Sobornoye Ulozheniye', '1649年会典', 'evt.constitution', 1649, 1649, [(RUS, 'party', '')],
     'The law code of Tsar Alexis, adopted by the Zemsky Sobor, bound the peasants to the land and remained Russia\'s code until 1832.', '阿列克谢沙皇之法典，经缙绅会议通过，将农民束缚于土地，沿用至1832年。', {}),
    ('Pereiaslav Agreement', '佩列亚斯拉夫协议', 'evt.treaty', 1654, 1654, [(HET, 'party', 'phase'), (RUS, 'party', '')],
     'The Pereiaslav council (January 1654) and the March Articles made the tsar the protector of the Hetmanate, which kept its elected hetman, army and in practice its diplomacy.', '佩列亚斯拉夫议事会（1654年1月）与三月条款以沙皇为盖特曼国之保护者，盖特曼国保有民选盖特曼、军队及实际上之外交。', dict(source='enwiki;' + EOU_P54)),
    ('Russo-Polish War (1654–1667)', '俄波战争（1654—1667年）', 'evt.war', 1654, 1667, [(RUS, 'party', ''), (PLC, 'party', ''), (HET, 'party', '')],
     'Tsar Alexis\'s war with the Commonwealth over Ukraine and Belarus, ended by the Truce of Andrusovo (1667), which gave Russia the Left Bank, Smolensk and Kyiv.', '阿列克谢沙皇与共和国争夺乌克兰与白俄罗斯之战，以安德鲁索沃停战（1667年）告终，俄国得左岸、斯摩棱斯克与基辅。', {}),
    ('Battle of Konotop', '科诺托普之战', 'evt.battle', 1659, 1659, [(HET, 'party', ''), (RUS, 'party', '')],
     'Hetman Vyhovsky and the Crimean khan routed Trubetskoi\'s Muscovite army (June–July 1659).', '维霍夫斯基盖特曼与克里米亚汗大败特鲁别茨科伊之莫斯科军（1659年6—7月）。', {}),
    ('Pereiaslav Articles of 1659', '1659年佩列亚斯拉夫条款', 'evt.treaty', 1659, 1659, [(HET, 'party', 'end'), (RUS, 'party', '')],
     'Imposed on Yurii Khmelnytsky by Trubetskoi\'s army (27 October 1659): no foreign relations, alliances or war without the tsar\'s consent, Muscovite garrisons in six towns (R2 a).', '特鲁别茨科伊之军强加于尤里·赫梅利尼茨基（1659年10月27日）：未经沙皇同意不得对外交往、结盟或宣战，六城驻莫斯科守军（R2 a）。', dict(source='enwiki;' + EOU_P59)),
    ('Korsun Council of 1669', '1669年科尔孙议事会', 'evt.treaty', 1669, 1669, [(HET, 'party', ''), (OTT, 'party', '')],
     'The general military council at Korsun (10–12 March 1669) approved the Ottoman protection of Doroshenko\'s Ukraine, proclaimed by Mehmed IV on 1 May 1669.', '科尔孙全军议事会（1669年3月10—12日）批准奥斯曼对多罗申科之乌克兰之保护，穆罕默德四世于1669年5月1日宣布。', dict(source='enwiki;' + EOU_DOR)),
    ('Treaty of Buchach', '布恰奇条约', 'evt.treaty', 1672, 1672, [(OTT, 'party', ''), (PLC, 'party', ''), (HET, 'affected', '')],
     'After the Ottoman conquest of Kamianets, Poland ceded Podolia to the Porte and recognised Doroshenko\'s Ukraine under Ottoman protection (18 October 1672); the Sejm refused to ratify it.', '奥斯曼取卡缅涅茨后，波兰割波多利亚予高门，并承认奥斯曼保护下之多罗申科乌克兰（1672年10月18日）；议会拒绝批准。', dict(source='enwiki;' + EOU_DOR)),
    ('Doroshenko\'s surrender at Chyhyryn', '多罗申科于奇吉林投降', 'evt.siege', 1676, 1676, [(HET, 'party', 'end'), (RUS, 'party', '')],
     'Besieged in Chyhyryn by Samoilovych\'s Cossacks and Romodanovsky\'s army, Doroshenko surrendered and laid down the hetman\'s mace (19 September 1676).', '多罗申科于奇吉林为萨莫伊洛维奇之哥萨克与罗莫达诺夫斯基之军所围，投降交出盖特曼权杖（1676年9月19日）。', dict(source='enwiki;' + EOU_DOR)),
    ('Moscow uprising of 1682', '1682年莫斯科起义', 'evt.revolt', 1682, 1682, [(RUS, 'party', 'phase')],
     'The Streltsy rising after Feodor III\'s death made Ivan V and Peter I joint tsars under the regency of their sister Sophia.', '费奥多尔三世卒后之射击军起义立伊凡五世与彼得一世为并立沙皇，由其姊索菲亚摄政。', {}),
    ('Great Northern War', '大北方战争', 'evt.war', 1700, 1721, [(RUS, 'party', ''), (SWE, 'party', ''), (PLC, 'party', '')],
     'Peter I\'s war with Charles XII of Sweden, lost at Narva (1700) and won at Poltava (1709); the Treaty of Nystad (1721) gave Russia Livonia, Estonia and Ingria.', '彼得一世与瑞典查理十二世之战，败于纳尔瓦（1700年），胜于波尔塔瓦（1709年）；尼斯塔德条约（1721年）使俄国得立窝尼亚、爱沙尼亚与英格里亚。', {}),
    ('Battle of Poltava', '波尔塔瓦之战', 'evt.battle', 1709, 1709, [(RUS, 'party', ''), (SWE, 'party', '')],
     'Peter I destroyed Charles XII\'s army, joined by Hetman Mazepa, at Poltava (8 July 1709).', '彼得一世于波尔塔瓦歼灭查理十二世与马泽帕盖特曼联军（1709年7月8日）。', {}),
    ('Proclamation of the Russian Empire', '俄罗斯帝国宣告', 'evt.reform', 1721, 1721, [(RUS, 'party', '')],
     'After the Treaty of Nystad the Senate gave Peter I the titles of Emperor of All Russia, Great and Father of the Fatherland (2 November 1721): a change of title only (v1.19).', '尼斯塔德条约后，元老院上彼得一世全俄罗斯皇帝、大帝与国父之号（1721年11月2日）：仅改称号（v1.19）。', {}),
    ('Coup of 1762', '1762年政变', 'evt.coup', 1762, 1762, [(RUS, 'party', '')],
     'The guards deposed Peter III and proclaimed his wife Catherine II (9 July 1762).', '近卫军废彼得三世，拥立其妻叶卡捷琳娜二世（1762年7月9日）。', {}),
    ('Pugachev\'s Rebellion', '普加乔夫起义', 'evt.revolt', 1773, 1775, [(RUS, 'party', '')],
     'The Cossack Yemelyan Pugachev, posing as Peter III, raised the Yaik Cossacks, Bashkirs and serfs of the Volga and Urals (X0781).', '哥萨克叶梅利扬·普加乔夫冒称彼得三世，发动亚伊克哥萨克、巴什基尔人与伏尔加、乌拉尔农奴起义（X0781）。', {}),
    ('Partitions of Poland', '瓜分波兰', 'evt.partition', 1772, 1795, [(RUS, 'party', ''), (PLC, 'affected', 'end')],
     'Russia, Prussia and Austria partitioned the Commonwealth in 1772, 1793 and 1795; Russia took Belarus, right-bank Ukraine, Lithuania and Courland.', '俄国、普鲁士与奥地利于1772、1793与1795年三次瓜分共和国；俄国得白俄罗斯、右岸乌克兰、立陶宛与库尔兰。', {}),
    ('Assassination of Paul I', '保罗一世遇刺', 'evt.assassination', 1801, 1801, [(RUS, 'party', 'phase')],
     'Officers murdered Paul I in the Mikhailovsky Castle (23 March 1801), and his son Alexander I succeeded.', '军官于米哈伊洛夫斯基城堡杀保罗一世（1801年3月23日），其子亚历山大一世继位。', {}),
    ('French invasion of Russia', '拿破仑入侵俄国', 'evt.invasion', 1812, 1812, [(RUS, 'party', '')],
     'Napoleon\'s Grande Armée invaded Russia (June 1812), fought Borodino and took Moscow, which burned, and was destroyed in the retreat; Russian troops entered Paris in 1814.', '拿破仑大军入侵俄国（1812年6月），战于博罗季诺，取莫斯科（城焚），撤退中覆灭；1814年俄军入巴黎。', {}),
    ('Decembrist revolt', '十二月党人起义', 'evt.revolt', 1825, 1825, [(RUS, 'party', '')],
     'Officers seeking a constitution refused the oath to Nicholas I on the Senate Square (26 December 1825) and were crushed.', '谋求宪法之军官于枢密院广场拒绝向尼古拉一世宣誓（1825年12月26日），遭镇压。', {}),
    ('Crimean War', '克里米亚战争', 'evt.war', 1853, 1856, [(RUS, 'party', ''), (OTT, 'party', '')],
     'Russia fought the Ottomans, Britain, France and Sardinia; the siege of Sevastopol (1854–1855) and the Treaty of Paris (1856) neutralised the Black Sea.', '俄国与奥斯曼、英国、法国及撒丁交战；塞瓦斯托波尔之围（1854—1855年），巴黎条约（1856年）使黑海中立化。', {}),
    ('Emancipation reform of 1861', '1861年农奴解放', 'evt.reform', 1861, 1861, [(RUS, 'party', '')],
     'Alexander II\'s manifesto of 3 March 1861 freed some 23 million serfs, followed by the zemstvo (1864), judicial (1864) and military (1874) reforms.', '亚历山大二世1861年3月3日宣言解放约2,300万农奴，继以地方自治（1864年）、司法（1864年）与军事（1874年）改革。', {}),
    ('Assassination of Alexander II', '亚历山大二世遇刺', 'evt.assassination', 1881, 1881, [(RUS, 'party', '')],
     'The People\'s Will killed Alexander II with bombs in St Petersburg (13 March 1881).', '民意党于圣彼得堡以炸弹杀亚历山大二世（1881年3月13日）。', {}),
    ('Russian Revolution of 1905', '1905年俄国革命', 'evt.revolution', 1905, 1907, [(RUS, 'party', 'phase')],
     'Bloody Sunday (22 January 1905), strikes, mutinies and risings forced the October Manifesto (30 October 1905) and the Fundamental Laws (1906); Stolypin\'s coup of June 1907 closed it.', '流血星期日（1905年1月22日）、罢工、兵变与起义迫成十月宣言（1905年10月30日）与基本法（1906年）；1907年6月斯托雷平政变结束之。', {}),
    ('Russia in the First World War', '俄国与第一次世界大战', 'evt.war', 1914, 1917, [(RUS, 'party', '')],
     'Russia fought Germany, Austria-Hungary and the Ottomans from August 1914; the losses of 1915 and the war\'s strain brought the February Revolution.', '俄国自1914年8月与德国、奥匈及奥斯曼交战；1915年之失利与战争重负引发二月革命。', {}),
    ('February Revolution', '二月革命', 'evt.revolution', 1917, 1917, [(RUS, 'party', 'end')],
     'Strikes and a mutiny of the Petrograd garrison (8–12 March 1917) led to Nicholas II\'s abdication (15 March) and the Provisional Government.', '彼得格勒罢工与卫戍部队兵变（1917年3月8—12日）导致尼古拉二世退位（3月15日）与临时政府成立。', {}),
    ('October Revolution', '十月革命', 'evt.revolution', 1917, 1917, [(RSF, 'party', 'start')],
     'The Bolsheviks\' Military Revolutionary Committee overthrew the Provisional Government (7 November 1917), and the Second Congress of Soviets set up the Council of People\'s Commissars.', '布尔什维克之军事革命委员会推翻临时政府（1917年11月7日），第二次苏维埃代表大会成立人民委员会。', {}),
    ('Third Universal of the Central Rada', '中央拉达第三次通令', 'evt.constitution', 1917, 1917, [(UPR, 'party', 'start')],
     'The Rada proclaimed the Ukrainian People\'s Republic over nine governorates, still in federation with a future democratic Russia (20 November 1917).', '拉达宣告建立辖九省之乌克兰人民共和国，仍与未来之民主俄国结为联邦（1917年11月20日）。', dict(source='enwiki;' + EOU_UNR)),
    ('Fourth Universal of the Central Rada', '中央拉达第四次通令', 'evt.independence', 1918, 1918, [(UPR, 'party', '')],
     'The Rada declared the Ukrainian People\'s Republic "independent, subject to no one, a free sovereign state" (dated 22 January 1918).', '拉达宣布乌克兰人民共和国为“独立、不从属于任何人之自由主权国家”（署1918年1月22日）。', dict(source='enwiki;' + EOU_UNR)),
    ('Treaty of Brest-Litovsk', '布列斯特—立托夫斯克条约', 'evt.treaty', 1918, 1918, [(RSF, 'party', ''), (UPR, 'party', '')],
     'The Central Powers made peace with the Ukrainian People\'s Republic (9 February 1918) and with Soviet Russia (3 March 1918), which gave up Finland, the Baltic, Poland and Ukraine.', '同盟国与乌克兰人民共和国（1918年2月9日）及苏维埃俄国（1918年3月3日）媾和，后者放弃芬兰、波罗的海、波兰与乌克兰。', {}),
    ('Constitution of the RSFSR (1918)', '俄罗斯苏维埃联邦社会主义共和国宪法（1918年）', 'evt.constitution', 1918, 1918, [(RSF, 'party', 'phase')],
     'The Fifth Congress of Soviets adopted the first Soviet constitution (10 July 1918), naming the Russian Socialist Federative Soviet Republic.', '第五次苏维埃代表大会通过首部苏维埃宪法（1918年7月10日），定名俄罗斯社会主义联邦苏维埃共和国。', {}),
    ('Hetman coup of 1918', '1918年盖特曼政变', 'evt.coup', 1918, 1918, [(UPR, 'affected', ''), ('', '', '')],
     'With German backing a congress of landowners proclaimed Pavlo Skoropadsky hetman and dispersed the Rada (29 April 1918); the Ukrainian State lasted to 14 December 1918 (X0791).', '在德国支持下，地主代表大会推斯科罗帕茨基为盖特曼，解散拉达（1918年4月29日）；乌克兰国存至1918年12月14日（X0791）。', {}),
    ('Anti-Hetman uprising', '反盖特曼起义', 'evt.revolt', 1918, 1918, [(UPR, 'party', 'phase')],
     'The Directory rose against Skoropadsky (14 November 1918), defeated his troops at Motovylivka and entered Kyiv (19 December 1918).', '督政府起兵反斯科罗帕茨基（1918年11月14日），于莫托维利夫卡击败其军，入基辅（1918年12月19日）。', dict(source='enwiki;' + EOU_UNR)),
    ('Russian Civil War', '俄国内战', 'evt.civil_war', 1917, 1922, [(RSF, 'party', ''), (RST, 'party', ''), (UPR, 'party', '')],
     'The war of the Soviet government against the White governments, the national republics and the peasant armies, and the Allied intervention, ending with the Red Army in Vladivostok (October 1922).', '苏维埃政府与诸白军政府、民族共和国及农民军之战与协约国干涉，以红军入海参崴（1922年10月）告终。', {}),
    ('Ufa State Conference', '乌法国务会议', 'evt.congress', 1918, 1918, [(RST, 'party', 'start')],
     'Delegates of Komuch, the Siberian and Ural governments, the Cossack hosts and the all-Russian parties set up the Provisional All-Russian Government (23 September 1918).', '立宪会议委员会、西伯利亚与乌拉尔政府、诸哥萨克军团及全俄政党代表设立全俄临时政府（1918年9月23日）。', dict(source='enwiki;' + WS_RCW)),
    ('Kolchak coup', '高尔察克政变', 'evt.coup', 1918, 1918, [(RST, 'party', '')],
     'Officers in Omsk arrested the socialist members of the Directory and the Council of Ministers made Admiral Kolchak Supreme Ruler (18 November 1918).', '鄂木斯克军官逮捕督政府中之社会主义者，部长会议立高尔察克海军上将为最高执政（1918年11月18日）。', {}),
    ('Kolchak\'s transfer of power to Denikin', '高尔察克移交权力于邓尼金', 'evt.succession', 1920, 1920, [(RST, 'party', 'phase')],
     'At Nizhneudinsk Kolchak resigned the supreme power in favour of Denikin (4 January 1920); he was handed to the Irkutsk Political Centre and shot (7 February 1920).', '高尔察克于下乌金斯克辞最高权力，交予邓尼金（1920年1月4日）；后被交予伊尔库茨克政治中心并枪决（1920年2月7日）。', {}),
    ('Perekop–Chongar operation and the evacuation of the Crimea', '彼列科普—琼加尔战役与克里米亚撤离', 'evt.battle', 1920, 1920, [(RST, 'party', 'end'), (RSF, 'party', '')],
     'After the Red Army broke through at Perekop, Wrangel evacuated about 146,000 soldiers and civilians to Constantinople (13–16 November 1920).', '红军突破彼列科普后，弗兰格尔将约14.6万军民撤往君士坦丁堡（1920年11月13—16日）。', dict(source='enwiki;' + WS_RCW)),
    ('Act Zluky', '统一法令', 'evt.unification', 1919, 1919, [(UPR, 'party', '')],
     'The Ukrainian People\'s Republic and the West Ukrainian People\'s Republic proclaimed their union on St Sophia Square in Kyiv (22 January 1919).', '乌克兰人民共和国与西乌克兰人民共和国于基辅圣索菲亚广场宣布合并（1919年1月22日）。', {}),
    ('Polish–Soviet War', '波苏战争', 'evt.war', 1919, 1921, [(RSF, 'party', ''), (POL, 'party', ''), (UPR, 'party', '')],
     'The war of Poland, allied with the UPR from April 1920, and Soviet Russia: Kyiv taken (May 1920), the battle of Warsaw (August 1920), ended by the Peace of Riga.', '波兰（1920年4月起与乌克兰人民共和国结盟）与苏维埃俄国之战：取基辅（1920年5月），华沙战役（1920年8月），以里加和约告终。', {}),
    ('Treaty of Warsaw (1920)', '华沙条约（1920年）', 'evt.treaty', 1920, 1920, [(UPR, 'party', ''), (POL, 'party', '')],
     'Petliura recognised the Polish border on the Zbruch in return for Polish recognition and a military alliance against Soviet Russia (21–24 April 1920).', '彼得留拉承认以兹布鲁奇河为波兰边界，换取波兰承认及对苏俄之军事同盟（1920年4月21—24日）。', {}),
    ('Defeat and internment of the UPR Army', '乌克兰人民共和国军队之败与被拘', 'evt.battle', 1920, 1920, [(UPR, 'party', 'end')],
     'Defeated by the Red Army, the UPR Army and government crossed the Zbruch into Polish-held Galicia and were interned (November 1920).', '为红军所败，乌克兰人民共和国军队与政府渡兹布鲁奇河入波兰所控之加利西亚，遭拘留（1920年11月）。', dict(source='enwiki;' + EOU_UNR)),
    ('New Economic Policy', '新经济政策', 'evt.reform', 1921, 1921, [(RSF, 'party', 'phase')],
     'After the Kronstadt rising the Tenth Party Congress replaced grain requisitioning with a tax in kind (March 1921), restoring private trade and small industry.', '喀琅施塔得起义后，第十次党代会以粮食税取代余粮征集制（1921年3月），恢复私营商业与小工业。', {}),
    ('Peace of Riga', '里加和约', 'evt.treaty', 1921, 1921, [(RSF, 'party', ''), (POL, 'party', '')],
     'Poland, Soviet Russia and Soviet Ukraine made peace and drew the border (18 March 1921); Poland recognised Soviet Ukraine and the UPR\'s government stayed in exile.', '波兰、苏维埃俄国与苏维埃乌克兰媾和并划定边界（1921年3月18日）；波兰承认苏维埃乌克兰，乌克兰人民共和国政府继续流亡。', {}),
    ('Treaty on the Creation of the USSR', '苏联成立条约', 'evt.unification', 1922, 1922, [(RSF, 'party', 'end'), (USSR, 'party', 'start')],
     'The RSFSR, the Ukrainian and Byelorussian SSRs and the Transcaucasian SFSR founded the Union of Soviet Socialist Republics (30 December 1922).', '俄罗斯苏维埃联邦社会主义共和国、乌克兰与白俄罗斯苏维埃社会主义共和国及外高加索苏维埃联邦社会主义共和国成立苏维埃社会主义共和国联盟（1922年12月30日）。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E00719', RUS, 'party', '', source=W)
d.link_event('E00694', RUS, 'party', '', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
X = lambda **k: d.add_exclusion(region_id=k.pop('region_id', EE), **k)
X(name_en='Zaporozhian Sich (the Lower Zaporozhian Host)', name_zh='扎波罗热谢契（下扎波罗热军团）', start=1552, end=1775, start_precision='circa', end_precision='exact',
  outcome='i1', related_polity_id=HET, source='enwiki;' + EOU_SICH + ';' + CLIO,
  reason_en='Tested (S217 C073; D5 a): the Cossack community below the Dnieper rapids, governed by the Sich council and an elected kish otaman over an autonomous territory '
            '(Encyclopedia of Ukraine), was a self-governing host on the frontier of the Commonwealth (to 1648; its raids on the Ottoman coasts broke the king\'s peace), then '
            'part of the Hetmanate, under joint Russian and Polish authority after Andrusovo (1667), under the Crimean khan at Oleshky (1711–1734) and under the Russian '
            'governor-general at the New Sich (1734–1775): it never proclaimed a state or was recognised as one, and its wars were fought within or beside its overlords\' '
            '(I1, I3). Cliopatria\'s "Zaporozhian Cossacks" (1662–1774) is crosswalked to the Hetmanate. Under D5 b it is added for 1552–1648 (S223)',
  reason_zh='经检验（S217 C073；D5 a）：第聂伯河险滩以下之哥萨克社群，由谢契议事会与民选之营地统领治理一自治地域（《乌克兰百科全书》），为共和国边疆之自治军团（至1648年；其袭掠奥斯曼沿岸违国王之和约），'
            '后属盖特曼国，安德鲁索沃（1667年）后归俄波共管，于奥列什基处克里米亚汗之下（1711—1734年），于新谢契处俄国总督之下（1734—1775年）：从未宣告建国或获承认为国家，其战争均在其宗主之战争之内或旁侧'
            '（I1，I3）。Cliopatria之“Zaporozhian Cossacks”（1662—1774年）对应盖特曼国。依D5 b则作为1552—1648年之政权增补（S223）')
X(name_en='Don Cossack Host (before 1671)', name_zh='顿河哥萨克军团（1671年前）', start=1552, end=1671, start_precision='circa', end_precision='exact', outcome='i1', related_polity_id=RUS,
  source='enwiki;' + KU_DON + ';' + JV_DON + ';' + CLIO,
  reason_en='Tested (S217 C074): a self-governing host with the krug and an elected ataman, which raided the Turkish coasts and held Azov (1637–1642), but was paid and '
            'supplied by the tsar (the annual zhalovanie), fought in his wars (Astrakhan 1556) and dealt with Moscow through the Ambassadorial Office; it proclaimed no '
            'state, and when it offered Azov to the tsar (1642) he refused and ordered its return (I1, I3). Its right to external contacts was restricted with the oath of 1671 '
            '(Caucasian Knot; Volgograd State University). Cliopatria draws "Don Cossacks" 1552–1641 (S223)',
  reason_zh='经检验（S217 C074）：设大会（克鲁格）与民选阿塔曼之自治军团，袭掠土耳其沿岸，据亚速（1637—1642年），然受沙皇之年俸与给养，随其出征（1556年阿斯特拉罕），经使节衙门与莫斯科往来；'
            '未宣告建国，其以亚速献沙皇（1642年）时沙皇拒受并令归还（I1，I3）。1671年宣誓后其对外交往之权受限（高加索结；伏尔加格勒国立大学）。Cliopatria绘“Don Cossacks”1552—1641年（S223）')
X(name_en='Right-Bank hetmans under the Polish crown (Yurii Khmelnytsky 1660–1663, Teteria, Khanenko)', name_zh='波兰王室治下之右岸诸盖特曼（尤里·赫梅利尼茨基1660—1663年、捷捷里亚、哈年科）', start=1660, end=1674,
  start_precision='exact', end_precision='exact', outcome='i1', related_polity_id=PLC, source='enwiki;' + EOU_KHM + ';' + EOU_DOR,
  reason_en='Tested (S217 C088; R2 a): after the Treaty of Slobodyshche (1660) the Right-Bank hetmans held their office from the king as a province of the Commonwealth '
            'on the terms of Hadiach, without foreign relations of their own (Encyclopedia of Ukraine: the duchy "could not have diplomatic relations or enter into '
            'alliances"); Mykhailo Khanenko (1669–1674) was the Crown\'s rival to Doroshenko. Doroshenko\'s hetmanate (1666–1676) is the second span of P02013 (D1 a) (S223)',
  reason_zh='经检验（S217 C088；R2 a）：斯洛博德谢条约（1660年）后，右岸诸盖特曼依哈佳奇条件以共和国一省之身份受职于国王，无自身之对外关系（《乌克兰百科全书》：公国“不得有外交关系或结盟”）；'
            '米哈伊洛·哈年科（1669—1674年）为王室扶持对抗多罗申科之人。多罗申科之盖特曼国（1666—1676年）为P02013之第二时段（D1 a）（S223）')
X(name_en='Yurii Khmelnytsky\'s Ottoman hetmanate (Principality of Sarmatia)', name_zh='尤里·赫梅利尼茨基之奥斯曼盖特曼国（萨尔马提亚公国）', start=1677, end=1681, start_precision='exact', end_precision='exact',
  outcome='i5_v1', related_polity_id=OTT, source='enwiki;' + EOU_DOR,
  reason_en='Tested (S217 C088): after Doroshenko\'s abdication the Porte brought Yurii Khmelnytsky from captivity and installed him as "Prince of Sarmatia and Little '
            'Russia" for the Chyhyryn campaigns (1677–1678), then removed him (1681): a ruler installed and replaced by the overlord (I5 V1; T3) (S223)',
  reason_zh='经检验（S217 C088）：多罗申科退位后，高门自囚中释出尤里·赫梅利尼茨基，立为“萨尔马提亚与小俄罗斯公”以进行奇吉林诸役（1677—1678年），后废之（1681年）：宗主所立所废之统治者（I5 V1；T3）（S223）')
X(name_en='Don Republic (All-Great Don Host, 1918–1919)', name_zh='顿河共和国（全大顿河军团，1918—1919年）', start=1918, end=1919, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=RST,
  source='enwiki;' + CAM_DON,
  reason_en='Tested (S217 C110; R3 a): proclaimed by the Krug for the Salvation of the Don (18 May 1918) under Ataman Krasnov, with German support; on 8 January 1919 '
            'Krasnov subordinated the Don Army to Denikin\'s Armed Forces of South Russia, which recognised Kolchak\'s supreme command: about eight months on its own (I3), '
            'then part of the Russian State (Cambridge University Library) (S223)',
  reason_zh='经检验（S217 C110；R3 a）：顿河救亡大会于克拉斯诺夫阿塔曼治下、在德国支持下宣告成立（1918年5月18日）；1919年1月8日克拉斯诺夫将顿河军隶属于承认高尔察克最高统帅权之邓尼金南俄武装力量：'
            '独立仅约八个月（I3），此后为俄罗斯国之一部（剑桥大学图书馆）（S223）')
X(name_en='Kuban People\'s Republic', name_zh='库班人民共和国', start=1918, end=1920, start_precision='exact', end_precision='exact', outcome='i1', related_polity_id=RST, source='enwiki',
  reason_en='Tested (S217 C110): proclaimed by the Kuban Rada (28 January 1918; independence 16 February), it lost Yekaterinodar to the Bolsheviks within weeks (March 1918) '
            'and returned only with Denikin\'s Volunteer Army (August 1918), which held the territory and did not obey it; Denikin dispersed the Rada and hanged one of its '
            'members (November 1919): the S147 R4 reading (forces that do not obey the proclaimed government) (I1) (S223)',
  reason_zh='经检验（S217 C110）：库班拉达宣告成立（1918年1月28日；2月16日独立），数周内即失叶卡捷琳诺达尔于布尔什维克（1918年3月），至邓尼金志愿军返回（1918年8月）方复归，而志愿军据有其地并不受其节制；'
            '邓尼金解散拉达并绞杀其一成员（1919年11月）：S147 R4之解读（不服从宣告政府之武装）（I1）（S223）')
X(name_en='Republic of North Ingria (Kirjasalo)', name_zh='北英格里亚共和国（基尔亚萨洛）', start=1919, end=1920, start_precision='exact', end_precision='exact', outcome='i2_t1', related_polity_id=FIN, source='enwiki',
  reason_en='Tested (S217 C120): proclaimed by Ingrian refugees at Rautu (9 July 1919) over about 30 km² and five villages (about 400 people), it was armed and supplied by '
            'Finland, whose government dismissed the regiment\'s commander for an offensive it had not approved, and it sought union with Finland, which gave up the '
            'claim at Tartu (October 1920): its war was decided by another state (I2 T1) (S223)',
  reason_zh='经检验（S217 C120）：英格里亚难民于劳图宣告成立（1919年7月9日），辖约30平方公里、五村（约400人），由芬兰武装与供给，芬兰政府因其团长未经批准发动攻势而将其解职，且其求并入芬兰，'
            '而芬兰于塔尔图（1920年10月）放弃此主张：其战争由他国决定（I2 T1）（S223）')
X(name_en='Karelian governments (Uhtua Republic, Olonets Government, the Karelian rising of 1921–1922)', name_zh='卡累利阿诸政府（乌赫图阿共和国、奥洛涅茨政府、1921—1922年卡累利阿起义）', start=1919, end=1922,
  start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=FIN, source='enwiki',
  reason_en='Tested (S217 C120): Finnish-backed governments in East Karelia, each holding land for months (Uhtua, July 1919 – March 1920; the Olonets Government, 1919; '
            'the Karelian United Government of the rising, November 1921 – February 1922) (I3) (S223)',
  reason_zh='经检验（S217 C120）：东卡累利阿之芬兰支持诸政府，各据地数月（乌赫图阿，1919年7月—1920年3月；奥洛涅茨政府，1919年；起义之卡累利阿联合政府，1921年11月—1922年2月）（I3）（S223）')
X(name_en='Far Eastern Republic', name_zh='远东共和国', start=1920, end=1922, start_precision='exact', end_precision='exact', outcome='i2_t3', related_polity_id=RSF, region_id='reg.north_asia',
  source='enwiki;ruwiki;' + BRIT_FER,
  reason_en='Tested (S217 C123; D4 a): "a nominally independent state formed by Soviet Russia" (Britannica) on Lenin\'s order; the Russian party created its Far Eastern Bureau '
            '(March 1920) and sent its members to Verkhneudinsk to organise the state, and the Bureau "fully controlled foreign policy and the army" (ruwiki), the People\'s '
            'Revolutionary Army being treated as one of Soviet Russia\'s armies; the bureau removed Krasnoshchekov (1921) and the republic merged into the RSFSR on 15 November '
            '1922. Unlike the S128 R5 and S176 R5 cases the patron held its foreign relations and forces from the foundation (T3 with T1–T2). Under D4 b it is added for '
            '1920–1921 (S223)',
  reason_zh='经检验（S217 C123；D4 a）：依列宁之令“由苏维埃俄国所建之名义独立国家”（《不列颠百科全书》）；俄共设其远东局（1920年3月）并遣其成员赴上乌金斯克组建国家，该局“完全掌控外交与军队”（俄文维基），'
            '人民革命军被视为苏俄军队之一；该局撤换克拉斯诺肖科夫（1921年），共和国于1922年11月15日并入俄罗斯苏维埃联邦社会主义共和国。与S128 R5及S176 R5之案例不同，宗主自建国起即掌其外交与武装'
            '（T3兼T1—T2）。依D4 b则作为1920—1921年之政权增补（S223）')
X(name_en='Provisional Priamurye Government and the Priamursky Zemsky Krai', name_zh='阿穆尔临时政府与阿穆尔地方边区', start=1921, end=1922, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=RST,
  region_id='reg.north_asia', source='enwiki;' + CLIO,
  reason_en='Tested (S217 C125; D6 a): the Merkulov brothers\' government set up by the Kappelite coup in Vladivostok (26 May 1921) behind the Japanese troops governed '
            'the southern Maritime province as a regional government and proclaimed no state; Diterikhs\' Zemsky Krai (from July 1922), which proclaimed a new state '
            'order, lasted four months until the Japanese withdrawal and the Red Army\'s entry (25 October 1922) (I3; R3 a). Cliopatria matched it to P01415 (wrong). Under '
            'D6 b it is added for 1921–1922 (S223)',
  reason_zh='经检验（S217 C125；D6 a）：卡佩尔派于海参崴政变（1921年5月26日）所立之梅尔库洛夫兄弟政府，在日军庇护下以地方政府身份治理滨海省南部，未宣告建国；迪捷里赫斯之地方边区（1922年7月起）虽宣告新国家秩序，'
            '然仅存四月，至日军撤离与红军入城（1922年10月25日）（I3；R3 a）。Cliopatria误配至P01415。依D6 b则作为1921—1922年之政权增补（S223）')

# ------------------------------------------------------------------ 8. administrations (W10): the years after each end
d.add_administration(name_en='Left-Bank Hetmanate under the tsar (1659–1764)', name_zh='沙皇治下之左岸盖特曼国（1659—1764年）', type='protectorate', start=1659, end=1764,
                     admin_polity_ids=RUS, native_polity_id=HET, present_day_codes='UKR;RUS', certainty='probable', source=W + ';' + EOU_P59,
                     note_en='The Left-Bank hetmans under the Pereiaslav (1659), Hlukhiv (1669) and later articles, with Muscovite governors and no foreign relations; the Little Russian College (1722–1727, 1764) and the abolition of the hetmancy (1764).',
                     note_zh='佩列亚斯拉夫（1659年）、赫卢希夫（1669年）及其后诸条款下之左岸诸盖特曼，驻莫斯科督军，无对外关系；小俄罗斯委员会（1722—1727年、1764年）与盖特曼职位之废除（1764年）。')
d.add_administration(name_en='Right-Bank Hetmanate under the Polish crown (1660–1666)', name_zh='波兰王室治下之右岸盖特曼国（1660—1666年）', type='client_state', start=1660, end=1666,
                     admin_polity_ids=PLC, native_polity_id=HET, present_day_codes='UKR', certainty='probable', source=W + ';' + EOU_KHM,
                     note_en='Yurii Khmelnytsky and Pavlo Teteria as the king\'s hetmans after the Treaty of Slobodyshche (1660), until Doroshenko\'s break with the Crown.',
                     note_zh='斯洛博德谢条约（1660年）后尤里·赫梅利尼茨基与帕夫洛·捷捷里亚为国王之盖特曼，至多罗申科与王室决裂。')
d.add_administration(name_en='Ottoman Right-Bank Ukraine (1676–1681)', name_zh='奥斯曼治下之右岸乌克兰（1676—1681年）', type='client_state', start=1676, end=1681,
                     admin_polity_ids=OTT, native_polity_id=HET, present_day_codes='UKR', certainty='probable', source=W + ';' + EOU_DOR,
                     note_en='Yurii Khmelnytsky installed by the Porte after Doroshenko\'s abdication, and the Ottoman administration of the Right Bank until the Treaty of Bakhchysarai (1681).',
                     note_zh='多罗申科退位后高门所立之尤里·赫梅利尼茨基，及奥斯曼对右岸之管治，至巴赫奇萨赖条约（1681年）。')

# ------------------------------------------------------------------ 9. relations
REL = [(HET, PLC, 'split_from', 1648, '', 'Khmelnytsky\'s rising in the Commonwealth\'s Ukrainian palatinates.', '赫梅利尼茨基于共和国乌克兰诸省起义。', 'probable'),
       (HET, RUS, 'vassal_of', 1654, 1659, 'The tsar\'s protection under the March Articles; the hetmans kept their own diplomacy in practice (R2 a).', '三月条款下之沙皇保护；诸盖特曼实际保有自身外交（R2 a）。', 'disputed'),
       (HET, OTT, 'vassal_of', 1669, 1676, 'Ottoman protection of Doroshenko\'s Ukraine on the Moldavian model (D1 a).', '按摩尔多瓦模式奥斯曼对多罗申科乌克兰之保护（D1 a）。', 'disputed'),
       (HET, RUS, 'merged_into', 1676, '', 'Doroshenko surrendered to the tsar\'s army; the Left-Bank Hetmanate under the tsar continued to 1764.', '多罗申科降于沙皇之军；沙皇治下之左岸盖特曼国存续至1764年。', 'probable'),
       (RST, RUS, 'claims_succession_of', '', '', 'It claimed to restore "the state unity and independence of Russia" (the Ufa act).', '其声称恢复“俄国之国家统一与独立”（乌法法令）。', 'probable'),
       (UPR, RUS, 'split_from', 1917, '', 'The Third Universal (20 November 1917) after the October Revolution.', '十月革命后之第三次通令（1917年11月20日）。', 'probable'),
       (UPR, RSF, 'merged_into', 1920, '', 'The Soviet conquest of Ukraine; the Ukrainian SSR (X0798) was created by the Russian party and Red Army.', '苏维埃征服乌克兰；乌克兰苏维埃社会主义共和国（X0798）由俄共与红军所建。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(RUS, 'Grand Principality of Moscow', 'same', 'Q170770', 'Snapshots 1294–1546 (10.2 up to 2,433.4 thousand km²); the data starts in 1263 (date_check: Cliopatria starts 31 years later)', '快照1294—1546年（10.2增至2,433.4千平方公里）；本数据始于1263年（date_check：Cliopatria晚31年起始）')
CW(RUS, 'Tsardom of Russia', 'same', 'Q186096', 'Snapshots 1547–1720 (2,433.4 up to 14,327.5 thousand km²)', '快照1547—1720年（2,433.4增至14,327.5千平方公里）')
CW(RUS, 'Russian Empire', 'same', 'Q34266', 'Snapshots 1721–1916 (14,451.6 up to 23,070.3 thousand km², with Alaska to 1867 and Central Asia)', '快照1721—1916年（14,451.6增至23,070.3千平方公里，含至1867年之阿拉斯加与中亚）')
CW(RUS, 'Russian Republic', 'part', 'Q139319', 'Snapshots 1917–1919; the 1917 snapshot is the Provisional Government (X0786), the 1918–1919 snapshots draw all former Russia (Soviet and White); only 1917 overlaps the data (S217 C103)', '快照1917—1919年；1917年快照为临时政府（X0786），1918—1919年快照绘全部前俄国（苏维埃与白军）；仅1917年与本数据重叠（S217 C103）')
CW(RSF, 'Republics of the Soviet Union', 'part', 'Q236036', 'One snapshot 1920–1921 (21,477.7 thousand km²) of the Soviet republics together', '1920—1921年一快照（21,477.7千平方公里），诸苏维埃共和国合绘')
CW(HET, 'Zaporozhian Cossacks', 'same', 'Q1076173', 'Snapshots 1662–1774 (121.1 down to 98.4 thousand km²), the Left-Bank Hetmanate and the Sich after the data\'s end (date_check: Cliopatria starts after the first span and runs to the nominal years)', '快照1662—1774年（121.1降至98.4千平方公里），为本数据终止后之左岸盖特曼国与谢契（date_check：Cliopatria始于第一时段之后并延至名义年份）')
CW(UPR, 'Ukrainian People\'s Republic', 'same', 'Q1508143', 'One snapshot 1919 (522.7 thousand km², the claimed territory); its Wikidata item differs from the enwiki article\'s (Q243610)', '1919年一快照（522.7千平方公里，主张领土）；其维基数据条目与英文维基条目（Q243610）不同')
FLAGS = [(RUS, 1705, 1858, 'Flag of Russia.svg', 'White-blue-red civil ensign', '白蓝红商船旗', 'official',
          'Peter I\'s ukase of 20 January O.S. 1705 made the white-blue-red tricolour the flag of all Russian merchant ships; it served as the civil flag of the state until 1858 (enwiki "Flag of Russia").',
          '彼得一世旧历1705年1月20日之令以白蓝红三色旗为全俄商船之旗；至1858年为国家之民用旗（英文维基“俄罗斯国旗”）。'),
         (RUS, 1858, 1896, 'Flag of the Russian Empire (black-yellow-white).svg', 'Black-yellow-white state flag', '黑黄白国旗', 'official',
          'Alexander II\'s decree of 11 June O.S. 1858 made the black-yellow-white tricolour, from the Romanov arms, the heraldic state flag; the white-blue-red was allowed on land for festivities from 1883 (enwiki).',
          '亚历山大二世旧历1858年6月11日之令以源自罗曼诺夫纹章之黑黄白三色旗为国家纹章旗；1883年起许陆上节庆用白蓝红旗（英文维基）。'),
         (RUS, 1896, 1917, 'Flag of Russia.svg', 'White-blue-red national flag', '白蓝红国旗', 'official',
          'The imperial order of 29 April 1896 named the white-blue-red tricolour the sole national flag (enwiki).', '1896年4月29日之帝国命令定白蓝红三色旗为唯一国旗（英文维基）。'),
         (RSF, 1918, 1922, 'Flag of the Russian Soviet Federative Socialist Republic (1918–1937).svg', 'Flag of the RSFSR', '俄罗斯苏维埃联邦社会主义共和国国旗', 'official',
          'The constitution of 10 July 1918 (art. 90): a red flag with the republic\'s initials in gold in the upper corner (enwiki "Flag of Russia").', '1918年7月10日宪法（第90条）：红旗，上角饰金色国名缩写（英文维基“俄罗斯国旗”）。'),
         (RST, 1918, 1920, 'Flag of Russia.svg', 'White-blue-red flag', '白蓝红旗', 'attested',
          'The white-blue-red tricolour was flown by the White governments throughout the civil war (enwiki "Flag of Russia"; WorldStatesmen).', '白蓝红三色旗为白军诸政府于整个内战期间所用（英文维基“俄罗斯国旗”；WorldStatesmen）。'),
         (UPR, 1918, 1920, 'Flag of the Ukrainian People\'s Republic.svg', 'Blue-yellow flag', '蓝黄旗', 'official',
          'The Central Rada\'s law of 22 March 1918 adopted the yellow-blue state flag; the Directory used it as blue over yellow (Commons description: "Flag of Ukrainian People Republic (1917—1921)").', '中央拉达1918年3月22日之法律定黄蓝国旗；督政府用为蓝上黄下（Commons描述：“乌克兰人民共和国国旗（1917—1921）”）。')]
for pid, s, e, f, en, zh, evd, nen, nzh in FLAGS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W + (';' + WS_RCW if pid == RST else ''), name_en=en, name_zh=zh,
               certainty='disputed' if pid == UPR else 'probable', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #20 Roman Empire
#     for the upper bound; the Golden Horde, Lithuania and the Rus' principalities (S218–S222) and the Ottoman and Qing empires for the regional and early-modern scale.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
CH = g('C', 'Church and monastic charity only.', '仅有教会与修道院之慈善。')
SERF = g('D', 'Serfdom bound most peasants to their lords.', '农奴制将多数农民束缚于领主。')
RT = {}
RT[RUS] = [CC(g('C', 'Small forest principality; tribute to the Horde.', '林地小公国；向汗国纳贡。'), g('C', 'Wars with Tver for the yarlyk.', '与特维尔争夺敕令之战。'), OC, TC,
              g('C', 'Prince with boyars under the khan.', '公偕大贵族处汗之下。'), CH),
           CC(g('B', 'Collected the Horde\'s tribute; Kalita\'s wealth.', '征收汗国贡赋；卡利塔之财富。'), g('C', 'Few wars; relied on the khan.', '少战；倚仗汗。'), g('B', 'Metropolitan seat; Kremlin churches.', '都主教座；克里姆林宫诸教堂。'), TC,
              g('B', 'Grand-princely yarlyk and tribute collection.', '大公敕令与贡赋征收。'), CH),
           CC(g('B', 'Growing lands and trade.', '领地与贸易增长。'), g('B', 'Victory at Kulikovo (1380).', '库利科沃之胜（1380年）。'), g('B', 'Sergius of Radonezh; Rublev\'s icons.', '拉多涅日的谢尔盖；鲁布廖夫之圣像。'), TC,
              g('B', 'Grand principality; senior line established.', '大公国；长支继承确立。'), CH),
           CC(g('C', 'War damage; Kazan raids.', '战乱破坏；喀山袭掠。'), g('C', 'Civil war; Vasily captured (1445).', '内战；瓦西里被俘（1445年）。'), OC, TC,
              g('C', 'Dynastic civil war.', '王朝内战。'), CH),
           CC(g('B', 'Novgorod\'s trade and land annexed.', '吞并诺夫哥罗德之贸易与土地。'), g('B', 'Ended the yoke; took Smolensk (1514).', '结束枷锁；取斯摩棱斯克（1514年）。'), g('B', 'The Kremlin rebuilt by Italian masters.', '意大利工匠重建克里姆林宫。'), TC,
              g('B', 'Sudebnik (1497); service nobility.', '法典（1497年）；服役贵族。'), CH),
           CC(g('B', 'Volga route won; White Sea trade with England.', '得伏尔加商路；与英国之白海贸易。'), g('B', 'Took Kazan and Astrakhan; lost Livonia.', '取喀山与阿斯特拉罕；失立窝尼亚。'), g('B', 'St Basil\'s; first printed book (1564).', '圣瓦西里大教堂；首部印刷书（1564年）。'), TC,
              g('B', 'Prikazy and the Zemsky Sobor; oprichnina terror.', '衙门与缙绅会议；特辖制恐怖。'), CH),
           CC(g('D', 'Famine of 1601–1603; devastation.', '1601—1603年饥荒；残破。'), g('D', 'Polish and Swedish occupation.', '波兰与瑞典占领。'), OC, TC,
              g('D', 'Pretenders and collapse of central rule.', '僭称者与中央统治崩溃。'), g('D', 'Famine killed perhaps a third.', '饥荒或致三分之一人口死亡。')),
           CC(g('B', 'Siberian furs; trade fairs.', '西伯利亚毛皮；集市贸易。'), g('B', 'Won the Left Bank and Kyiv (1667).', '得左岸与基辅（1667年）。'), g('B', 'Nikon\'s reforms; Kiev academy influence.', '尼康改革；基辅学院之影响。'), TC,
              g('B', 'Ulozhenie (1649); expanding prikazy.', '会典（1649年）；衙门扩张。'), SERF),
           CC(g('B', 'Manufactories, Urals metallurgy, Baltic ports.', '手工工场，乌拉尔冶金，波罗的海港口。'), g('A', 'Defeated Sweden at Poltava; new navy.', '于波尔塔瓦败瑞典；新海军。'), g('B', 'Academy of Sciences founded; westernisation.', '创科学院；西化。'), g('B', 'Western shipbuilding and artillery adopted.', '引入西方造船与火炮。'),
              g('A', 'Colleges, Senate, Table of Ranks.', '委员会、元老院与官秩表。'), SERF),
           CC(g('B', 'Iron exports; grain from the south.', '铁出口；南方谷物。'), g('A', 'Beat Prussia and the Ottomans; took the Crimea.', '败普鲁士与奥斯曼；取克里米亚。'), g('B', 'Lomonosov; Moscow University; the Hermitage.', '罗蒙诺索夫；莫斯科大学；艾尔米塔什。'), TC,
              g('B', 'Provincial reform (1775); charters.', '省制改革（1775年）；诸特许状。'), SERF),
           CC(g('B', 'Grain exports; slow industry.', '谷物出口；工业迟缓。'), g('A', 'Defeated Napoleon; troops in Paris (1814).', '击败拿破仑；入巴黎（1814年）。'), g('A', 'Pushkin, Lermontov, Gogol, Glinka.', '普希金、莱蒙托夫、果戈理、格林卡。'), TC,
              g('B', 'Ministries; Third Section police state.', '各部；第三厅警察国家。'), SERF),
           CC(g('B', 'Railways and industrialisation under Witte.', '维特时期之铁路与工业化。'), g('B', 'Won 1877–1878; conquered Central Asia.', '胜1877—1878年之战；征服中亚。'), g('A', 'Tolstoy, Dostoevsky, Tchaikovsky, Chekhov.', '托尔斯泰、陀思妥耶夫斯基、柴可夫斯基、契诃夫。'), g('B', 'Mendeleev; Trans-Siberian railway.', '门捷列夫；西伯利亚铁路。'),
              g('B', 'Zemstvos, courts and military reform.', '地方自治、司法与军事改革。'), g('C', 'Serfs freed; zemstvo schools and clinics.', '农奴获释；地方自治学校与诊所。')),
           CC(g('B', 'Fast industrial growth; war strain.', '工业快速增长；战争重负。'), g('C', 'Lost to Japan; defeats of 1915.', '败于日本；1915年失利。'), g('A', 'Silver Age; Stravinsky, Kandinsky, Diaghilev.', '白银时代；斯特拉文斯基、康定斯基、佳吉列夫。'), g('B', 'Aviation (Sikorsky); radio research.', '航空（西科尔斯基）；无线电研究。'),
              g('C', 'Duma monarchy; revolutionary unrest.', '杜马君主制；革命动荡。'), g('C', 'Worker insurance (1912); land reform.', '工人保险（1912年）；土地改革。'))]
RT[RSF] = [CC(g('D', 'Collapse of industry and money.', '工业与货币崩溃。'), g('D', 'Army dissolved; Brest-Litovsk losses.', '军队瓦解；布列斯特—立托夫斯克之失。'), OC, TC,
              g('C', 'Soviets and Sovnarkom; Cheka.', '苏维埃与人民委员会；契卡。'), g('C', 'Decrees on land and the eight-hour day.', '土地与八小时工作制法令。')),
           CC(g('D', 'War communism; requisitioning.', '战时共产主义；余粮征集。'), g('B', 'Red Army won the civil war.', '红军赢得内战。'), g('B', 'Revolutionary avant-garde.', '革命先锋派艺术。'), TC,
              g('B', 'One-party state; centralised control.', '一党制国家；集中控制。'), g('D', 'Famine, epidemics and terror.', '饥荒、瘟疫与恐怖。')),
           CC(g('C', 'NEP recovery begins.', '新经济政策下开始恢复。'), g('B', 'Reconquered the Caucasus and the Far East.', '收复高加索与远东。'), g('B', 'Avant-garde; literacy campaign.', '先锋派；扫盲运动。'), TC,
              g('B', 'Party-state consolidated.', '党国体制巩固。'), g('D', 'Famine of 1921–1922.', '1921—1922年饥荒。'))]
RT[HET] = [CC(g('C', 'War economy; grain and trade.', '战时经济；谷物与贸易。'), g('B', 'Destroyed Crown armies (1648).', '歼灭王军（1648年）。'), OC, TC,
              g('B', 'Regimental administration under the hetman.', '盖特曼下之团级行政。'), CH),
           CC(g('C', 'War damage.', '战争破坏。'), g('B', 'Victory at Konotop (1659).', '科诺托普之胜（1659年）。'), OC, TC,
              g('C', 'Officer rivalry; civil strife.', '军官纷争；内乱。'), CH),
           CC(g('D', 'Devastation of the Right Bank.', '右岸残破。'), g('C', 'Wars with Poland and the Left Bank.', '与波兰及左岸交战。'), OC, TC,
              g('C', 'Rival hetmans; Ottoman pressure.', '对立诸盖特曼；奥斯曼压力。'), CH)]
RT[RST] = [CC(g('C', 'Siberian railway economy; inflation.', '西伯利亚铁路经济；通胀。'), g('B', 'Spring offensive of 1919 reached the Volga.', '1919年春季攻势抵伏尔加河。'), OC, TC,
              g('C', 'Military dictatorship; weak civil rule.', '军事独裁；民政薄弱。'), g('D', 'Reprisals and epidemics.', '报复与瘟疫。')),
           CC(g('D', 'Crimea blockaded.', '克里米亚遭封锁。'), g('C', 'Held the Crimea; evacuated.', '据守克里米亚；撤离。'), OC, TC,
              g('C', 'Wrangel\'s land reform; military rule.', '弗兰格尔之土地改革；军事统治。'), g('D', 'Refugees and hunger.', '难民与饥饿。'))]
RT[UPR] = [CC(g('C', 'Grain economy; own currency (1917).', '谷物经济；自有货币（1917年）。'), g('D', 'Lost Kyiv to the Soviets (1918).', '失基辅于苏维埃（1918年）。'), g('B', 'Ukrainian national institutions.', '乌克兰民族机构。'), TC,
              g('C', 'Rada with General Secretariat.', '拉达与总书记处。'), OC),
           CC(g('D', 'War devastation and hyperinflation.', '战争破坏与恶性通胀。'), g('C', 'Fought on four fronts; lost.', '四面作战；失败。'), OC, TC,
              g('D', 'Directory driven from its capital.', '督政府被逐出首都。'), g('D', 'Pogroms, typhus and famine.', '大屠杀、斑疹伤寒与饥荒。'))]
RSRC = {RUS: W + ';' + BRIT_RUS, RSF: W, HET: W + ';' + EOU_P59, RST: W + ';' + WS_RCW, UPR: W + ';' + EOU_UNR}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
