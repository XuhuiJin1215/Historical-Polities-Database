"""S299 — S3-G13-B2: Songhai and the Niger bend, 1464–1901 — the Songhai Empire (P00731), the Sultanate of Agadez (P00698), the Dendi
Kingdom (added, S297 C045) and the Pashalik of Timbuktu (added, D2 a; S297 C046, carried from G12); pre-jihad Massina (C019), the Sahel
Tuareg confederations (C047, S284 R2 a) and the small Songhay kingdoms tested; the Kel Ajjer record X1240 re-read. Standards v1.60.
Every ruler row checked against the English Wikipedia articles ("Songhai Empire" § List of rulers, "Askiya dynasty", "Sonni dynasty",
"Dendi (province)", "Sultanate of Agadez" § List of sultans, "Pashalik of Timbuktu") and an independent list: the History Files "Songhai"
(Sonni and Askia), WorldStatesmen "Mali traditional states" (the pashas of Timbuktu, the ardos of Masina) and "Niger traditional states"
(the askias of Dendi, the sultans of Aïr), read 2026-11-24 (WorldStatesmen through the built-in browser; the pasha list parsed by
notes/scripts/s299_pashas.py from notes/fetch/s299_ws_pashas.json).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk (Cliopatria v0.21, cloned
2026-11-24) and ratings (rubric v2.1). No flags (none attested, §7c); no administrations (W10: the Niger bend passes from polity to polity;
the Saadi pashas of 1591–1612 governed a province of P00766).
PROPOSED 2026-11-24 (S299). Report notes/sessions/2026-11-24-S299-G13-B2.md. Templates: changes/S298_G13_B1.py, changes/S296_G12_B12.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of the Songhai Empire: 'a' 1464 kept (Sonni Ali's accession; the earlier Sonni of Kukiya are names without dates, the first
     two perhaps invented, and the year of independence from Mali is not recorded) | 'b' c. 1430 (enwiki infobox: independence from Mali in
     the 1430s), with Sulayman Dama's row and a first phase.
  D2 The Pashalik of Timbuktu: 'a' a polity 1612–1737: from the Arma's deposition of the Moroccan pasha (al-Tilimsani, 1612; Morocco gave
     up direct control 1618) to the Tuareg victory at Toya (1737), after which the Arma held only Timbuktu, the office stood vacant for years
     at a time and the pashalik became tributary (1787); v1.59 R1 a (the office that holds effective power, the garrison's own choice);
     nominal end 1833 | 'b' to 1833 (the last pasha), with a third phase and the 1737–1833 pashas.
  D3 The Iwellemmeden: 'a' deferred with the other Sahel confederations (no amenokal succession in the sources read, as X1240) |
     'b' added c. 1650–1903 with the five amenokals named in the sources (Karidenna, Kawa, Madidou, Lawey, Firhun).
  D4 The end of the Dendi Kingdom: 'a' 1901 (the French conquest; the division of c. 1805 is a phase, the askias of Gaya continuing the
     senior line, as enwiki and WorldStatesmen) | 'b' c. 1805 (the division among the sons of Samsu Beri ends the parent, S170).
Run from the repo root:  python changes/S299_G13_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S299')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
SG, AG, SAADI, GAO, HAM, ML = 'P00731', 'P00698', 'P00766', 'P00281', 'P00958', 'P00582'
TAG = ('S3-G13-B2 (S299): ', 'S3-G13-B2（S299）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, CE, UN, EX = 'circa', 'floruit', 'century', 'unknown', 'exact'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    NB=('enwiki_niger_bend_g13b2', 'English Wikipedia, "Songhai Empire" (History; List of rulers, rendered tables after Stewart 2005), "Askiya dynasty", '
        '"Sonni dynasty", "Battle of Tondibi", "Dendi (province)", "Sultanate of Agadez" (History; List of sultans), "Pashalik of Timbuktu", '
        '"Arma people", "Sultanate of Massina", "Iwellemmedan people", "Kel Adagh", "Kel Gres", "Kel Owey", "Kel Ayr", "Kel Ajjer" (read through the '
        'API in the built-in browser, S299)', 'https://en.wikipedia.org/wiki/Songhai_Empire',
        'Songhai: Sonni Ali 1464–1492, Timbuktu 1468, Djenné 1473, Askia Muhammad 1493 (Hunwick\'s Tarikh al-Sudan dates to 1529), Taghaza occupied '
        '1556–1557 and 1586, Tondibi 13 March 1591; infobox start c. 1430s, area 1,400,000 km² (Orum). Dendi: the askias of the Tarikh al-Sudan to '
        'c. 1655 (Lulami sacked 1639) and of the Tilho report from 1761; division into Gaya, Karimama and Madékali under Fodi Mayrumfa; French '
        'conquest 1901. Agadez: founded c. 1405 (Yunus), Songhai conquest 1500, Kebbi occupation, sultans from 1687 (Bovill). Pashalik: Arma '
        'pashas from 1612, Moroccan control relinquished 1618, Arma rule to 1737, Tuareg tributary 1787, 167 pashas to 1833.'),
    HS=('historyfiles_songhai', 'The History Files, king list "Songhai" (Sunni dynasty, Askia dynasty of Gao, Askias after 1591) (web fetch, S299)',
        'https://www.historyfiles.co.uk/KingListsAfrica/AfricaSonghai.htm',
        'The independent list for the Songhai rows: Sunni Ali Ber 1464–1492, Abu-Bakry Baro 1492–1493, Askia Mohammed I 1493–1528, Musa 1528–1531, '
        'Mohammad II Benkan 1531–1537, Isma\'il 1537–1539, Ishaq I 1539–1549, Daoud 1549–1582, al-Hajj 1582–1586, Mohammed III Bana 1586–1588, Ishaq II '
        '1588–1591; the earlier Sunni mostly undated (Sulayman Dama Dandi c. 1410–1440, Silman Dandi c. 1440–1464).'),
    WM=('worldstatesmen_mali_native', 'WorldStatesmen, "Mali traditional states": Timbuktu (pashas 1591–1833), Masina (ardos 1675–1824) (built-in browser, S299)',
        'https://www.worldstatesmen.org/Mali_native.html',
        'The independent list for the pashas of Timbuktu (day and month dates, terms numbered) and the pre-jihad ardos of Masina; its status lines '
        'give Timbuktu as part of Morocco 1591–1618 and under its suzerainty 1618–1670.'),
    WN=('worldstatesmen_niger_native', 'WorldStatesmen, "Niger traditional states": Songhay (askias of Dendi from c. 1700), Tera, Kokoro, Goruol, Dargol, the '
        'Berber Sultanate of Aïr (sultans from 1687) (built-in browser, S299)', 'https://www.worldstatesmen.org/Niger_native.html',
        'The independent list for the askias of Dendi from Hanga (c. 1700–1761) to Malla (1887–1901) and the sultans of Aïr from 1687 (the same '
        'succession as enwiki\'s, after Bovill); the Songhay break-off kingdoms with undated askias.'),
    RS=('rossi_agadez_chronicles', 'B. Rossi, "The Agadez Chronicles and Y Tarichi: a reinterpretation", History in Africa 43 (2016) (accepted manuscript, '
        'UCL Discovery; web fetch, S299)', 'https://discovery-pp.ucl.ac.uk/10139066/1/Rossi-Agadez%20Chronicles-6%20August%202015-accepted.pdf',
        'Independent source for Agadez: the chronicle list of the sultans from Yunus (1405); Askia Muhammad drove "Tilza" (Muhammad b. Abd ar-Rahman, '
        'the tenth sultan) from his sultanate in 1500–1501; Leo Africanus\'s tribute of 150,000 ducats; Muhammad al-Mubarak and his son Agabba conquer '
        'Ader at the end of the 17th century (Bello: victory over Kebbi 1674).'),
    EB=('ebsco_songhai_dissolves', 'EBSCO Research Starters, "Songhai Empire Dissolves" (search extract, S299)',
        'https://www.ebsco.com/research-starters/history/songhai-empire-dissolves',
        'In 1612 officers in Timbuktu overthrew the Marrakesh-appointed pasha and appointed their own (al-Tilimsani); the Arma bound local chiefs by '
        'treaties of allegiance or tribute. Independent source for the Pashalik\'s start.'),
    LU=('lugan_timbuktu_1737', 'B. Lugan, "Quand, à Tombouctou, la prière était dite au nom du sultan du Maroc", Le360 (10 June 2025) (search extract, S299)',
        'https://fr.le360.ma/politique/quand-a-tombouctou-la-priere-etait-dite-au-nom-du-sultan-du-maroc_RMMKWPKLXVFBXEX6ZAYVMA3VMY/',
        'In 1737 the pasha Ahmad al-Za\'ari marched against the Kel Tadmekket and was defeated; the Arma territory shrank to Timbuktu and its environs, '
        'the Tuareg occupied the town for some months, and in 1787 the pashalik became tributary to the Iwellemmeden. Independent source for the end.'),
    CH=('claudot_iwellemmeden_2003', 'H. Claudot-Hawad, "Iwellemmeden Kel Ataram", Encyclopédie berbère 25 (2003) 3822–3828 (OpenEdition, built-in browser, S299)',
        'https://journals.openedition.org/encyclopedieberbere/1458',
        'The Iwellemmeden after Richer (1924): victory over the Kel Tademekkat c. 1653, Karidenna c. 1690, the split of the Kel Denneg from Kawa\'s rule '
        'c. 1800 (or a century-long process), Madidou\'s agreement with Hourst (1896), Firhun\'s submission at Gao (23 January 1903) and rising (1916); '
        'no continuous list of the amenokals.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
HFS = 'historyfiles_sahel_kings'
SRC = {SG: ';'.join((W, NB, HS)), AG: ';'.join((W, NB, WN, RS))}

# ------------------------------------------------------------------ vocabulary terms
for f_ in [dict(id='lang.koyraboro_senni', en='Koyraboro Senni', zh='科伊拉博罗·森尼语', parent='lang.songhay', note_en='Eastern Songhay of Gao and the Niger downstream of Timbuktu',
                note_zh='加奥及廷巴克图以下尼日尔河流域之东桑海语', level='language', iso639_3='ses'),
           dict(id='lang.koyra_chiini', en='Koyra Chiini', zh='科伊拉·奇尼语', parent='lang.songhay', note_en='Western Songhay of Timbuktu and the Niger upstream to Djenné',
                note_zh='廷巴克图及上游至杰内之西桑海语', level='language', iso639_3='khq'),
           dict(id='lang.dendi', en='Dendi', zh='登迪语', parent='lang.songhay', note_en='Southern Songhay of the Dendi country (Gaya, Malanville, Kamba)',
                note_zh='登迪地区（加亚、马朗维尔、坎巴）之南桑海语', level='language', iso639_3='ddn')]:
    d.add_term('languages', source=W, **f_)
for f_ in [dict(id='place.timbuktu', en='Timbuktu', zh='廷巴克图', modern_en='Timbuktu', modern_zh='廷巴克图', country='MLI'),
           dict(id='place.tadaliza', en='Tadaliza', zh='塔达利扎', note_en='First seat of the sultans of Aïr, an archaeological site in the Aïr Mountains',
                note_zh='阿伊尔苏丹最早之驻地，今为阿伊尔山中之遗址', modern_en='Tadaliza', modern_zh='塔达利扎', country='NER'),
           dict(id='place.lulami', en='Lulami', zh='卢拉米', note_en='Seat of the askias of Dendi in the 17th century; site not located',
                note_zh='17世纪登迪阿斯基亚之驻地；遗址未定', modern_en='', modern_zh='', country='NER'),
           dict(id='place.gaya', en='Gaya', zh='加亚', modern_en='Gaya', modern_zh='加亚', country='NER')]:
    d.add_term('places', source=W, **f_)
d.add_term('ethnic_groups', id='eth.arma', en='Arma', zh='阿尔马人', note_en='Descendants of the Moroccan musketeers of 1591 in the Niger bend (Timbuktu, Djenné, Gao)',
           note_zh='1591年摩洛哥火枪兵在尼日尔河曲（廷巴克图、杰内、加奥）之后裔', level='people', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. polities, labels and spans (D1 a)
d.set_polity(SG, source=SRC[SG], enwiki='Songhai Empire', wikidata='Q202687', founder_en='Sonni Ali', founder_zh='桑尼·阿里', present_day_codes='MLI;NER;BFA;MRT;NGA')
d.set_polity(AG, source=SRC[AG], enwiki='Sultanate of Agadez', wikidata='Q1502813')
assert [(s['start'], s['end']) for s in d.spans(SG)] == [('1464', '1591')]
d.set_span(SG, 1, start_precision=EX, end_precision=EX, certainty=C, source=SRC[SG],
           note_en=TAG[0] + 'The Songhai Empire of Gao, from the accession of Sonni Ali (1464; D1 a): he took Timbuktu from the Tuareg (1468) and Djenné '
           '(1473) and made the Sonni kingdom of Kukiya the heir of Mali on the middle Niger. Askia Muhammad overthrew his son Sonni Baru (1493; the same '
           'state under a new house, R2 v1.11) and organised the provinces under appointed governors (the Kurmina-fari, the Dendi-fari, the balama; '
           'offices, X1260), reached Agadez (1500) and the salt of Taghaza. Ends with the Moroccan victory at Tondibi (13 March 1591) and the occupation '
           'of Gao, Timbuktu and Djenné; the Askiya line held out in Dendi (the Dendi Kingdom, 1591–1901). Evidence tier A (I4 v1.24): first contemporary '
           'records in the 1490s (al-Maghili\'s replies to Askia Muhammad, Leo Africanus 1510s). Traditional (nominal) start: c. 1430 (independence from '
           'Mali under the earlier Sonni of Kukiya, whose names the Tarikh al-Sudan lists without dates; enwiki infobox "c. 1430s").',
           note_zh=TAG[1] + '加奥之桑海帝国，始于桑尼·阿里即位（1464年；D1 a）：自图阿雷格人手中取廷巴克图（1468年）与杰内（1473年），使库基亚之桑尼王国成为马里在尼日尔河中游之继承者。'
           '阿斯基亚·穆罕默德推翻其子桑尼·巴鲁（1493年；同一国家、新王室，R2 v1.11），设委任长官治理诸省（库尔米纳法里、登迪法里、巴拉马；为官职，X1260），兵及阿加德兹（1500年）'
           '与塔加扎盐矿。1591年3月13日通迪比之战摩洛哥获胜并占领加奥、廷巴克图与杰内而止；阿斯基亚一系于登迪延续（登迪王国，1591—1901年）。证据等级A（I4 v1.24）：最早同时代记载为'
           '1490年代（马吉利答阿斯基亚·穆罕默德问，16世纪10年代之莱奥·阿非利加努斯）。传统（名义）起始：约1430年（库基亚早期桑尼氏摆脱马里而独立，《苏丹史》仅列其名而无年代；'
           '英文维基信息框作“约1430年代”）。')
assert [(s['start'], s['end']) for s in d.spans(AG)] == [('1405', '1500'), ('1591', '1906')]
d.set_span(AG, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRC[AG],
           note_en=TAG[0] + 'The Tuareg sultanate of Aïr: the confederations of the Aïr (the Itesen, Kel Ferwan, Kel Gress and others) chose Yunus, son of a '
           'Tuareg father and a slave mother and so neutral between them, as an arbiter of their disputes (c. 1405, oral tradition and the Agadez '
           'Chronicles); the seat moved from Tadaliza to the new town of Agadez (from c. 1430), a station of the caravan trade between Hausaland and the '
           'Fezzan. Ends with Askia Muhammad\'s campaign, which drove the sultan Tilza from his throne (1500–1501; Rossi after the Tarikh al-Sudan). '
           'Evidence tier A (I4 v1.24): first contemporary record c. 1493 (al-Suyuti\'s letter to the king of Agadez), before the midpoint.',
           note_zh=TAG[1] + '阿伊尔之图阿雷格苏丹国：阿伊尔诸部落联盟（伊特森、凯尔费尔万、凯尔格雷斯等）推举尤努斯为调停者（约1405年，口传及《阿加德兹编年史》）——其父为图阿雷格人、母为'
           '女奴，故于各派持中；驻地自塔达利扎迁至新建之阿加德兹（约1430年起），为豪萨地区与费赞之间商队贸易之站。阿斯基亚·穆罕默德出兵逐苏丹提勒扎下位（1500—1501年；罗西据《苏丹史》）'
           '而止。证据等级A（I4 v1.24）：最早同时代记载为约1493年（苏尤蒂致阿加德兹王书），在中点之前。')
d.set_span(AG, 2, end_precision=CI, certainty=PR, source=SRC[AG],
           note_en='After a dependency gap (1500–1591: the Songhai conquest and tribute, then the occupation by Kanta\'s Kebbi), the sultanate regained its '
           'independence with the fall of Songhai (1591); the enwiki infobox dates the break from Kebbi to the late 16th century, after Kanta\'s death and '
           'with Kano and Katsina backing a claimant, and no earlier date is recorded. ' + TAG[0] + 'The sultans of the 17th century are known from the '
           'chronicles only (not entered); Muhammad al-Mubarak and his son Agabba conquered Ader at the end of the century. The Kel Ewey, coming from the '
           'north, sacked Agadez (1740) and dominated the sultanate and the caravan trade; Barth found the town half-empty (1850). Ends with the French '
           'occupation of Agadez (1906, I2). Nominal end: 1960 (the sultans under French administration to Niger\'s independence; the sultan of Agadez '
           'remains a traditional ruler in Niger).',
           note_zh='经依附中断（1500—1591年：桑海征服并纳贡，继为坎塔之凯比所占）后，桑海覆亡（1591年）而苏丹国复独立；英文维基信息框定其脱离凯比于16世纪末（坎塔死后，卡诺与卡齐纳扶持一'
           '王位争夺者），更早之年代无载。' + TAG[1] + '17世纪诸苏丹仅见于编年史（不录）；穆罕默德·穆巴拉克及其子阿加巴于该世纪末征服阿德尔。自北方南下之凯尔埃维于1740年洗劫阿加德兹，'
           '控制苏丹国与商队贸易；巴尔特见其城半空（1850年）。1906年法国占领阿加德兹而止（I2）。名义终止：1960年（法国治下之苏丹至尼日尔独立；阿加德兹苏丹今仍为尼日尔传统统治者）。')

# --- new polities: the Dendi Kingdom (S297 C045) and the Pashalik of Timbuktu (D2 a)
DENDI_SRC = ';'.join((W, NB, WN))
PASH_SRC = ';'.join((W, NB, WM, EB, LU))
DENDI = d.add_polity(
    fields=dict(name_en='Dendi Kingdom', name_zh='登迪王国', region_id='reg.west_africa', present_day_codes='NER;BEN;NGA', founder_en='Nuh', founder_zh='努赫',
                evidence_tier='A', enwiki='Dendi (province)', wikidata='Q761103'),
    spans=[dict(start=1591, end=1901, start_precision=EX, end_precision=EX, certainty=PR, source=DENDI_SRC,
                note_en=TAG[0] + 'The kingdom of the Askiya line in Dendi (S297 C045), the easternmost province of the Songhai Empire on the Niger below Say: after '
                'Tondibi Ishaq II was deposed by his brother Muhammad Gao, whom the pasha Mahmud had killed, and Askia Nuh made Dendi the base of a war against '
                'the Moroccans (1591–1599). His successors ruled from Lulami (sacked by the pasha Mas\'ud in 1639), made peace with the pashas (1630) and fought '
                'over the succession; the Tarikh al-Sudan names them to c. 1655, and the Tilho report (1906–1909) gives the askias from Hanga (c. 1700–1761). '
                'Under Fodi Mayrumfa the kingdom divided into Gaya, Karimama and Madékali (c. 1805); the askias of Gaya continued the senior line (D4 a). '
                'Ends with the French conquest (1901). Evidence tier A (I4 v1.24): first contemporary record the Tarikh al-Sudan (c. 1655), within the first '
                'half. Nominal end: 1905 (Askia Igoumou under French rule).',
                note_zh=TAG[1] + '阿斯基亚一系于登迪之王国（S297 C045），登迪为桑海帝国最东之省，在萨伊以下尼日尔河畔：通迪比之战后伊斯哈克二世为其弟穆罕默德·加奥所废，后者为帕夏马哈茂德所杀；'
                '阿斯基亚努赫以登迪为抗击摩洛哥之根据地（1591—1599年）。其继任者以卢拉米为驻地（1639年为帕夏马苏德所洗劫），与帕夏议和（1630年），并屡有争位；《苏丹史》载其名至约1655年，'
                '蒂约报告（1906—1909年）载自汉加（约1700—1761年）以降诸阿斯基亚。福迪·马伊伦法时王国分为加亚、卡里马马与马德卡利（约1805年）；加亚之阿斯基亚延续嫡系（D4 a）。1901年法国征服'
                '而止。证据等级A（I4 v1.24）：最早同时代记载为《苏丹史》（约1655年），在前半期内。名义终止：1905年（法国治下之阿斯基亚伊古穆）。')],
    phases=[P(1591, 1639, 'The askias at Lulami', '卢拉米之阿斯基亚',
              'From the Moroccan conquest of Songhai (1591): Askia Nuh\'s war against the pashas, his deposition (1599), the Dendi-fari Bukar\'s campaign in '
              'Massina (1610), the peace with the pashas (1630), until the sack of Lulami by the pasha Mas\'ud (1639).',
              '自摩洛哥征服桑海（1591年）起：阿斯基亚努赫对帕夏之战，其被废（1599年），登迪法里布卡尔进兵马西纳（1610年），与帕夏议和（1630年），至帕夏马苏德洗劫卢拉米（1639年）止。'),
            P(1639, 1805, 'From the sack of Lulami to the division', '自卢拉米被劫至分裂',
              'From the sack of Lulami (1639): the pashas arbitrating the succession, the askias of the Tarikh al-Sudan to c. 1655, the undocumented later '
              '17th century, Hanga and his sons (1700–1798), until the division of the kingdom under Fodi Mayrumfa (c. 1805).',
              '自卢拉米被劫（1639年）起：帕夏裁决王位继承，《苏丹史》所载诸阿斯基亚至约1655年，记载阙如之17世纪后期，汉加及其诸子（1700—1798年），至福迪·马伊伦法时王国分裂（约1805年）止。',
              long_=('the Tarikh al-Sudan ends c. 1655 and no record dates a turning point until the division of the kingdom',
                     '《苏丹史》止于约1655年，此后至王国分裂并无记载可定转折之年')),
            P(1805, 1901, 'The askias of Gaya', '加亚之阿斯基亚',
              'From the division of the kingdom (c. 1805): the senior askias at Gaya beside the branches at Karimama and Madékali, Fulani and Zarma pressure, '
              'until the French conquest (1901).',
              '自王国分裂（约1805年）起：加亚之嫡系阿斯基亚与卡里马马、马德卡利之旁支并立，富拉尼与扎尔马之压力，至法国征服（1901年）止。')],
    ratings={}, source=DENDI_SRC, reason_en='S297 C045 add: the Askiya line in Dendi after Tondibi (R3: Songhai ends 1591)')
PASH = d.add_polity(
    fields=dict(name_en='Pashalik of Timbuktu', name_zh='廷巴克图帕夏国', region_id='reg.west_africa', present_day_codes='MLI',
                founder_en="'Ali ibn 'Abdallah al-Tilimsani", founder_zh='阿里·伊本·阿卜杜拉·提里姆萨尼', evidence_tier='A', enwiki='Pashalik of Timbuktu',
                wikidata='Q3360048'),
    spans=[dict(start=1612, end=1737, start_precision=CI, end_precision=EX, certainty=PR, source=PASH_SRC,
                note_en=TAG[0] + 'The pashalik of the Arma, the descendants of the Moroccan musketeers of 1591, at Timbuktu with garrisons at Djenné, Gao and the '
                'river ports (S297 C046, D2 a). Pashas sent from Marrakesh governed the conquest as a province of the Saadi sultanate (P00766) until the '
                'qa\'id \'Ali al-Tilimsani deposed the pasha and was proclaimed by the garrison (1612; WorldStatesmen 11 October 1611); Mulay Zidan gave up '
                'direct control (1618). From then the Arma chose the pasha among their factions (the Fasiyyin, Marrakshiyyin, Shraqa and Dar\'a) for over a '
                'century, with their own army, revenue and wars (Dendi, Massina, the Tuareg), while the Friday prayer named the Saadi and later the Alaouite '
                'sultans: under v1.59 R1 a the office that holds effective power is the garrison\'s own choice. Ends with the defeat of the pasha Ahmad '
                'al-Za\'ari by the Kel Tadmekket at Toya (1737): the Tuareg occupied the town, the Arma held only Timbuktu and its surroundings, the office '
                'stood vacant for years at a time from 1746, and in 1787 the pashalik became tributary to the Iwellemmeden. Evidence tier A (I4 v1.24): the '
                'Tarikh al-Sudan (to 1656) and the Tadhkirat al-Nisyan (c. 1750) are contemporary chronicles. Nominal end: 1833 (\'Uthman ibn Abu Bakr, the '
                'last pasha, under Massina).',
                note_zh=TAG[1] + '阿尔马人（1591年摩洛哥火枪兵之后裔）之帕夏国，以廷巴克图为驻地，驻军于杰内、加奥及沿河诸港（S297 C046，D2 a）。马拉喀什所遣帕夏以萨阿德苏丹国（P00766）'
                '之一省治理所征服之地，至卡伊德阿里·提里姆萨尼废黜帕夏并为驻军所拥立（1612年；WorldStatesmen作1611年10月11日）；穆莱·齐丹放弃直接控制（1618年）。此后阿尔马人于其诸派'
                '（法西因、马拉库希因、舍拉加与德拉）中推选帕夏逾一个世纪，自有军队、税收与战争（登迪、马西纳、图阿雷格），而聚礼宣讲仍奉萨阿德及其后阿拉维苏丹之名：依v1.59 R1 a，掌握实权之'
                '职位为驻军自行推选。1737年帕夏艾哈迈德·扎阿里于托亚为凯尔塔德梅凯特所败而止：图阿雷格人占据该城，阿尔马人仅保廷巴克图及其周边，1746年起帕夏之职屡年空缺，1787年帕夏国成为'
                '伊乌勒梅登之纳贡者。证据等级A（I4 v1.24）：《苏丹史》（至1656年）与《遗忘之忆》（约1750年）为同时代编年史。名义终止：1833年（末代帕夏奥斯曼·伊本·阿布·巴克尔，处马西纳'
                '治下）。')],
    phases=[P(1612, 1659, 'The Arma pashas under the Saadi khutba', '萨阿德宣讲下之阿尔马帕夏',
              'From the Arma\'s deposition of the Moroccan pasha (1612): Morocco\'s withdrawal (1618), the wars with Massina (1629, 1644) and Dendi (the peace '
              'of 1630, the sack of Lulami 1639), the Tarikh al-Sudan\'s account to 1656, until the end of the Saadi dynasty (1659).',
              '自阿尔马人废黜摩洛哥帕夏（1612年）起：摩洛哥撤离（1618年），与马西纳（1629、1644年）及登迪之战（1630年议和，1639年洗劫卢拉米），《苏丹史》之记载至1656年，至萨阿德王朝终结'
              '（1659年）止。'),
            P(1659, 1737, 'The Arma factions', '阿尔马诸派',
              'From the end of the Saadi dynasty (1659): pashas rotating among the factions every few months, the Alaouite mission that received allegiance '
              '(1671), the rise of the Iwellemmeden and the Kel Tadmekket, until the defeat at Toya (1737).',
              '自萨阿德王朝终结（1659年）起：帕夏于诸派之间数月一易，阿拉维使团受其效忠（1671年），伊乌勒梅登与凯尔塔德梅凯特之兴起，至托亚之败（1737年）止。')],
    ratings={}, source=PASH_SRC, reason_en='D2 a (S299): S297 C046 tested under v1.59 R1 a (the office that holds effective power)')
for p_ in (DENDI, PASH):
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
SRC[DENDI], SRC[PASH] = DENDI_SRC, PASH_SRC
ALL = (SG, AG, DENDI, PASH)
d.add_relation(SG, DENDI, 'succeeded_by', start='1591', certainty=PR, source=DENDI_SRC,
               note_en='The Askiya line continued in Dendi after the Moroccan conquest of Songhai', note_zh='摩洛哥征服桑海后阿斯基亚一系延续于登迪')
d.add_relation(PASH, SAADI, 'split_from', start='1612', certainty=PR, source=PASH_SRC,
               note_en='The Arma garrison deposed the pasha sent from Marrakesh and chose its own (1612); Morocco gave up direct control in 1618',
               note_zh='阿尔马驻军废黜马拉喀什所遣帕夏而自立（1612年）；摩洛哥于1618年放弃直接控制')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[SG] = d.rephase(SG, [
    P(1464, 1493, 'Sonni Ali and Sonni Baru', '桑尼·阿里与桑尼·巴鲁',
      'From Sonni Ali\'s accession (1464): the capture of Timbuktu from the Tuareg (1468) and of Djenné after a long siege (1473), wars on the Mossi, '
      'the Dogon and the Fulani, the river fleet and the dykes, until Askia Muhammad\'s seizure of power from Sonni Baru (1493).',
      '自桑尼·阿里即位（1464年）起：自图阿雷格人手中取廷巴克图（1468年），久围后取杰内（1473年），征莫西、多贡与富拉尼，内河舰队与堤坝，至阿斯基亚·穆罕默德自桑尼·巴鲁手中夺权'
      '（1493年）止。'),
    P(1493, 1529, 'Askia Muhammad I', '阿斯基亚·穆罕默德一世',
      'From Askia Muhammad\'s seizure of power (1493; Ph2 b, a new house): his pilgrimage (1496–1497) and the title of caliph, the provinces under the '
      'Kurmina-fari and the Dendi-fari, campaigns against the Mossi, Agadez (1500) and the Hausa states, Kanta\'s revolt in Kebbi, until his deposition '
      'by his son Musa (1529).',
      '自阿斯基亚·穆罕默德夺权（1493年；Ph2 b，新王室）起：其朝觐（1496—1497年）与哈里发之号，库尔米纳法里与登迪法里所辖诸省，征莫西、阿加德兹（1500年）与豪萨诸国，坎塔于凯比之叛，'
      '至其子穆萨废之（1529年）止。'),
    P(1529, 1549, 'The sons of Askia Muhammad', '阿斯基亚·穆罕默德诸子',
      'From Musa\'s deposition of his father (1529): the reigns of Musa, Muhammad Bonkana, Isma\'il and Ishaq I, the Saadi claim to Taghaza and Ishaq\'s '
      'raid on the Draa, until Dawud\'s accession (1549).',
      '自穆萨废其父（1529年）起：穆萨、穆罕默德·邦卡纳、伊斯玛仪与伊斯哈克一世相继在位，萨阿德索取塔加扎及伊斯哈克袭德拉河谷，至达乌德即位（1549年）止。'),
    P(1549, 1582, 'Askia Dawud', '阿斯基亚·达乌德',
      'From Dawud\'s accession (1549): the sack of the Malian capital as kanfari (1545) behind him, the Saadi occupation of Taghaza (1556–1557), gold '
      'sent to al-Mansur, scholarship at Timbuktu, until his death (1582).',
      '自达乌德即位（1549年）起：其任坎法里时已洗劫马里都城（1545年），萨阿德占塔加扎（1556—1557年），向曼苏尔献金，廷巴克图之学术，至其去世（1582年）止。'),
    P(1582, 1591, 'The succession wars and the Moroccan conquest', '继承之战与摩洛哥征服',
      'From Dawud\'s death (1582): the reigns of al-Hajj, Muhammad Bani and Ishaq II amid revolts of their brothers (the Balama al-Saddiq, 1588), the '
      'Moroccan occupation of Taghaza (1586), until the Battle of Tondibi (1591).',
      '自达乌德去世（1582年）起：哈吉、穆罕默德·巴尼与伊斯哈克二世在位，诸兄弟屡叛（巴拉马萨迪克，1588年），摩洛哥占塔加扎（1586年），至通迪比之战（1591年）止。',
      short=('the brothers\' wars after Dawud ended in the conquest; Ph3, a period of its own in the chronicles', '达乌德死后诸兄弟之争终于亡国；Ph3，编年史中自成一段'))],
    source=SRC[SG], reason='re-phased (§1a)')
PH[AG] = d.rephase(AG, [
    P(1405, 1500, 'The sultanate of Aïr', '阿伊尔苏丹国',
      'From the choice of Yunus as sultan (c. 1405): the seat at Tadaliza, then Agadez (from c. 1430), the caravan trade with Katsina and the Fezzan, '
      'al-Suyuti\'s letter (c. 1493), until Askia Muhammad\'s campaign against the sultan Tilza (1500).',
      '自推举尤努斯为苏丹（约1405年）起：驻塔达利扎，后迁阿加德兹（约1430年起），与卡齐纳及费赞之商队贸易，苏尤蒂之书信（约1493年），至阿斯基亚·穆罕默德讨伐苏丹提勒扎（1500年）止。'),
    P(1591, 1687, 'After the fall of Songhai', '桑海覆亡之后',
      'From the fall of Songhai (1591): the sultanate free of Kebbi, the decline of Agadez and its trade in the 17th century, until the accession of '
      'Agabba (1687).',
      '自桑海覆亡（1591年）起：苏丹国摆脱凯比，17世纪阿加德兹及其贸易之衰落，至阿加巴即位（1687年）止。'),
    P(1687, 1740, 'Agabba and the conquest of Ader', '阿加巴与征服阿德尔',
      'From the accession of Muhammad Agg-Abba (1687): the conquest of Ader from Kebbi and its rule through Lissawan sections, the Franciscan visit '
      '(1711), the disputed successions of 1721, until the Kel Ewey sack of Agadez (1740).',
      '自穆罕默德·阿格-阿巴即位（1687年）起：自凯比手中征服阿德尔并以利萨万诸部治之，方济各会士来访（1711年），1721年之争位，至凯尔埃维洗劫阿加德兹（1740年）止。'),
    P(1740, 1906, 'Under the Kel Ewey', '凯尔埃维主导时期',
      'From the Kel Ewey sack of Agadez (1740): sultans raised and deposed among the Aïr confederations, the Kel Ewey caravans to Ghat and Kano, Barth\'s '
      'visit (1850), the alternating sultans after 1853, until the French occupation of Agadez (1906).',
      '自凯尔埃维洗劫阿加德兹（1740年）起：苏丹于阿伊尔诸部落联盟之间立废，凯尔埃维商队往来加特与卡诺，巴尔特来访（1850年），1853年后苏丹交替，至法国占领阿加德兹（1906年）止。',
      long_=('the sultans of the 18th and 19th centuries are known by name and dates, but no record dates a turning point between the Kel Ewey conquest '
             'and the French', '18—19世纪之苏丹虽有名号与年代，然自凯尔埃维征服至法国之间并无记载可定转折之年'))],
    source=SRC[AG], reason='re-phased (§1a)')
PH[DENDI] = [x['phase_id'] for x in sorted(d.phases(DENDI), key=lambda p: int(p['start']))]
PH[PASH] = [x['phase_id'] for x in sorted(d.phases(PASH), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, sp=CI, ep=CI, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Songhai: 11 legacy rows (enwiki table after Stewart; "Askiya dynasty" after Hunwick's Tarikh al-Sudan; History Files)
assert len(d.rulers(SG)) == 11, len(d.rulers(SG))
SGR = [('R014470', 1464, 1492, EX, EX, C, 'enwiki table 1464 – 6 November 1492 (died); History Files 1464–1492; infobox 1464–1492', '英文维基表1464—1492年11月6日（卒）；History Files作1464—1492年；信息框1464—1492年',
        dict(name_en='Sonni Ali', name_zh='桑尼·阿里', alt_name_en='Sunni Ali Ber', alt_name_zh='桑尼·阿里·贝尔')),
       ('R014471', 1492, 1493, EX, EX, C, 'enwiki table 6 November 1492 – 1493; defeated by Muhammad (April 1493, "Sonni dynasty"); History Files 1492–1493 (Abu Bakr Baro)',
        '英文维基表1492年11月6日—1493年；为穆罕默德所败（1493年4月，《桑尼王朝》）；History Files作1492—1493年（阿布·巴克尔·巴罗）', dict(name_en='Sonni Baru', name_zh='桑尼·巴鲁', alt_name_en='Abu Bakr Dao', alt_name_zh='阿布·巴克尔·达奥')),
       ('R014472', 1493, 1529, EX, EX, C, 'Hunwick\'s Tarikh al-Sudan 1493–1529 ("Askiya dynasty"); enwiki table 3 March 1493 – 26 August 1528; History Files 1493–1528',
        '亨威克译《苏丹史》1493—1529年（《阿斯基亚王朝》）；英文维基表1493年3月3日—1528年8月26日；History Files作1493—1528年', dict(alt_name_en='Askia the Great', alt_name_zh='大阿斯基亚')),
       ('R014473', 1529, 1531, EX, EX, C, 'Tarikh al-Sudan 1529–1531; enwiki table 26 August 1528 – 12 April 1531; History Files 1528–1531 (assassinated)', '《苏丹史》1529—1531年；英文维基表1528年8月26日—1531年4月12日；History Files作1528—1531年（遇刺）', {}),
       ('R014474', 1531, 1537, EX, EX, C, 'Tarikh al-Sudan 1531–1537 (son of Umar Komadiakha); enwiki table 12 April 1531 – 22 April 1537; History Files 1531–1537 (deposed)', '《苏丹史》1531—1537年（欧麦尔·科马贾哈之子）；英文维基表1531年4月12日—1537年4月22日；History Files作1531—1537年（被废）', {}),
       ('R014475', 1537, 1539, EX, EX, C, 'Tarikh al-Sudan 1537–1539; enwiki table 22 April 1537 – 2 March 1539; History Files 1537–1539', '《苏丹史》1537—1539年；英文维基表1537年4月22日—1539年3月2日；History Files作1537—1539年', {}),
       ('R014476', 1539, 1549, EX, EX, C, 'Tarikh al-Sudan 1539–1549; enwiki table 1539 – 25 March 1549; History Files 1539–1549', '《苏丹史》1539—1549年；英文维基表1539—1549年3月25日；History Files作1539—1549年', {}),
       ('R014477', 1549, 1582, EX, EX, C, 'Tarikh al-Sudan 1549 – 1582 or 1583; enwiki table 25 March 1549 – August 1582; History Files 1549–1582', '《苏丹史》1549—1582或1583年；英文维基表1549年3月25日—1582年8月；History Files作1549—1582年', {}),
       ('R014478', 1582, 1586, EX, EX, C, 'Tarikh al-Sudan 1582–1586 (son of Dawud); enwiki table August 1582 – 15 December 1586; History Files 1582–1586', '《苏丹史》1582—1586年（达乌德之子）；英文维基表1582年8月—1586年12月15日；History Files作1582—1586年', {}),
       ('R014479', 1586, 1588, EX, EX, C, 'Tarikh al-Sudan 1586–1588; enwiki table 15 December 1586 – 9 April 1588; History Files 1586–1588', '《苏丹史》1586—1588年；英文维基表1586年12月15日—1588年4月9日；History Files作1586—1588年', {}),
       ('R014480', 1588, 1591, EX, EX, C, 'Tarikh al-Sudan 1588–1591; enwiki table 9 April 1588 – 14 April 1591 (deposed after Tondibi, died among the Gurma); History Files 1588–1591',
        '《苏丹史》1588—1591年；英文维基表1588年4月9日—1591年4月14日（通迪比之战后被废，卒于古尔马人中）；History Files作1588—1591年', {})]
for rid, s, e, sp, ep, cert, nen, nzh, kw in SGR:
    chk(SG, rid, s, e, cert, nen, nzh, sp=sp, ep=ep, **kw)

# --- Agadez: 23 legacy rows checked (enwiki = WorldStatesmen, after Bovill), 2 added
assert len(d.rulers(AG)) == 23, len(d.rulers(AG))
BV, BVZ = 'enwiki "Sultanate of Agadez" list (after Bovill 1933) and WorldStatesmen "Aïr"', '英文维基《阿加德兹苏丹国》表（据博维尔1933年）与WorldStatesmen“阿伊尔”'
chk(AG, 'R013945', 1405, 1405, DI, 'The first sultan, chosen c. 1405 (oral tradition; enwiki infobox "1405-?"); Rossi: the chronicle list begins with him; end unknown (the '
    'floruit year)', '首位苏丹，约1405年被推举（口传；英文维基信息框作“1405—?”）；罗西：编年史所列诸苏丹以其为首；止年不详（取在位可考年份）', sp=CI, ep=FL, name_en='Yunus', name_zh='尤努斯')
add(AG, 'Muhammad ibn Abd ar-Rahman', '穆罕默德·伊本·阿卜杜·拉赫曼', 1500, 1500, DI,
    'Tilza (Tilza Tanat), the tenth sultan of the chronicles, driven from his sultanate by Askia Muhammad in 1500–1501 (Rossi after the Tarikh al-Sudan); the '
    'floruit year', '提勒扎（提勒扎·塔纳特），编年史所列第十位苏丹，1500—1501年为阿斯基亚·穆罕默德逐下王位（罗西据《苏丹史》）；取在位可考年份', 'title.sultan', sp=FL, ep=FL,
    src=';'.join((W, NB, RS)), alt_name_en='Tilza', alt_name_zh='提勒扎')
AGR = [('R013946', 1687, 1721, PR, '1687–1721; Agabba, conqueror of Ader (Rossi)', '1687—1721年；阿加巴，阿德尔之征服者（罗西）'),
       ('R013947', 1721, 1721, PR, '1721 (first time)', '1721年（第一次）'), ('R013948', 1721, 1721, PR, '1721', '1721年'),
       ('R013949', 1721, 1721, PR, '1721 (second time)', '1721年（第二次）'), ('R013950', 1721, 1721, PR, '1721', '1721年'),
       ('R013951', 1721, 1722, PR, '1721–1722', '1721—1722年'), ('R013952', 1722, 1735, PR, '1722–1735', '1722—1735年'),
       ('R013953', 1735, 1739, PR, '1735–1739 (first time)', '1735—1739年（第一次）'), ('R013954', 1739, 1744, PR, '1739–1744', '1739—1744年'),
       ('R013955', 1744, 1759, PR, '1744–1759 (second time)', '1744—1759年（第二次）'), ('R013956', 1759, 1763, PR, '1759–1763', '1759—1763年'),
       ('R013957', 1763, 1768, PR, '1763–1768 (third time)', '1763—1768年（第三次）'), ('R013958', 1768, 1810, PR, '1768–1810', '1768—1810年'),
       ('R013959', 1810, 1815, PR, '1810–1815', '1810—1815年'), ('R013960', 1815, 1816, PR, '1815–1816', '1815—1816年'),
       ('R013961', 1816, 1821, PR, '1816–1821 (first time)', '1816—1821年（第一次）'), ('R013962', 1821, 1828, PR, '1821–1828', '1821—1828年'),
       ('R013963', 1828, 1835, PR, '1828–1835 (second time)', '1828—1835年（第二次）'),
       ('R013964', 1835, 1853, C, '1835–1853; the sultan of Barth\'s visit (1850), an outside dated record', '1835—1853年；巴尔特来访（1850年）时之苏丹，为外部有年代之记载')]
for rid, s, e, cert, en, zh in AGR:
    chk(AG, rid, s, e, cert, f'{BV} {en}', f'{BVZ}{zh}', sp=EX, ep=EX)
chk(AG, 'R013965', 1853, '', DI, f'{BV}: first reign from 1853; he and Muhammad al-Baqiri "Sufu" each reigned twice more, with Ibrahim ad-Dusuqi once, in an undated '
    'order until 1903; one row for his reigns (ad-Dusuqi\'s undated first reign is not entered: no year is known; he was restored by the French in 1907 and 1917)', f'{BVZ}：1853年起首次在位；此后与穆罕默德·巴基里“苏富”各再在位两次，易卜拉欣·杜苏基一次，次序无年代，至1903年；其数次在位合为一行（杜苏基首次在位无年可考，不录；法国于1907与1917年复立之）',
    sp=EX, ep=UN, name_en="Ahmad ar-Raffa' ibn Muhammad Guma", name_zh='艾哈迈德·拉法·本·穆罕默德·古马')
chk(AG, 'R013966', '', 1903, DI, f'{BV}: three reigns between 1853 and 1903, the last ending in 1903; one row for his reigns', f'{BVZ}：1853—1903年间三次在位，末次止于1903年；其数次在位合为一行',
    sp=UN, ep=EX)
chk(AG, 'R013967', 1903, 1906, PR, f'{BV} 1903 – 1 August 1907; end set at the French occupation (1906), after which he reigned under French administration',
    f'{BVZ}1903—1907年8月1日；止年取法国占领（1906年），其后在法国治下在位', sp=EX, ep=CI)

# --- Dendi (new): the Tarikh al-Sudan list ("Askiya dynasty") and the Tilho list from 1761 (enwiki "Dendi (province)", WorldStatesmen "Songhay")
TS, TSZ = 'enwiki "Askiya dynasty" § Dendi (Tarikh al-Sudan)', '英文维基《阿斯基亚王朝》登迪一节（《苏丹史》）'
TL, TLZ = 'enwiki "Askiya dynasty" (Tilho) and "Dendi (province)"; WorldStatesmen "Songhay"', '英文维基《阿斯基亚王朝》（蒂约）与《登迪（省）》；WorldStatesmen“桑海”'
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Muhammad Gao', '穆罕默德·加奥', 1591, 1592, EX, CI, PR, f'{TS} 1592; enwiki "Songhai Empire" table 14 April 1591 – 1591: deposed Ishaq II and was killed on the order of the pasha Mahmud',
         f'{TSZ}1592年；英文维基《桑海帝国》表1591年4月14日—1591年：废伊斯哈克二世，后为帕夏马哈茂德下令所杀'),
        ('Nuh I', '努赫一世', 1592, 1599, CI, EX, C, f'{TS} c. 1592–1599; led the war against the pashas and was deposed by his followers (1599)',
         f'{TSZ}约1592—1599年；领导对帕夏之战，1599年为部众所废'),
        ('Harun', '哈伦', 1599, 1612, EX, EX, PR, f'{TS} 1599–1612; enwiki "Songhai Empire" table 1599–1612', f'{TSZ}1599—1612年；英文维基《桑海帝国》表1599—1612年'),
        ('al-Amin', '阿明', 1612, 1618, EX, EX, PR, f'{TS} 1612–1618; enwiki "Songhai Empire" table 1612–1618', f'{TSZ}1612—1618年；英文维基《桑海帝国》表1612—1618年'),
        ('Dawud II', '达乌德二世', 1618, 1639, EX, EX, PR, f'{TS} 1618–1639 (son of Muhammad Bano); enwiki "Songhai Empire" table 1618–1635', f'{TSZ}1618—1639年（穆罕默德·巴诺之子）；英文维基《桑海帝国》表1618—1635年'),
        ("Isma'il", '伊斯玛仪', 1639, 1639, CI, CI, PR, f'{TS} c. 1639: deposed his brother with the pashas\' help, then deposed when he sent their troops back', f'{TSZ}约1639年：借帕夏之力废其兄，遣还其兵后被废'),
        ('Muhammad ibn Anasa', '穆罕默德·伊本·阿纳萨', 1639, 1639, EX, EX, DI, f'{TS} 1639: the ruler the pashas installed, removed by the Songhai', f'{TSZ}1639年：帕夏所立之君，为桑海人所逐'),
        ('Dawud III', '达乌德三世', 1639, 1655, EX, FL, DI, f'{TS} 1639– and again "in power c. 1655 when the Tarikh al-Sudan was written"; the six askias listed between (Muhammad Borgo to '
         'Isma\'il son of Sorko-ije) are undated and not entered (S49 rule 3)', f'{TSZ}1639年起，又“约1655年《苏丹史》成书时在位”；其间所列六位阿斯基亚（穆罕默德·博尔戈至索尔科-伊杰之子伊斯玛仪）无年代，'
         '依S49第3条不录'),
        ('Hanga', '汉加', 1700, 1761, CI, EX, DI, f'{TL} c. 1700–1761 (El Hadjj Hanga, who came from Gao to Dendi); the askias of c. 1655–1700 are not known', f'{TLZ}约1700—1761年（自加奥至登迪之哈吉·汉加）；约1655—1700年之阿斯基亚不详'),
        ('Samsu Beri', '萨姆苏·贝里', 1761, 1779, EX, EX, PR, f'{TL} 1761–1779', f'{TLZ}1761—1779年'),
        ('Hargani', '哈尔加尼', 1779, 1793, EX, EX, PR, f'{TL} 1779–1793', f'{TLZ}1779—1793年'),
        ('Fodi Mayrumfa', '福迪·马伊伦法', 1793, 1793, EX, EX, DI, 'enwiki "Dendi (province)" and WorldStatesmen: first reign 1793 (the Tilho list in "Askiya dynasty" has only his reign of 1798–1805)',
         '英文维基《登迪（省）》与WorldStatesmen：1793年首次在位（《阿斯基亚王朝》所引蒂约表仅载其1798—1805年之在位）'),
        ('Samsu Keyna', '萨姆苏·凯纳', 1793, 1798, EX, EX, PR, f'{TL} 1793–1798', f'{TLZ}1793—1798年'),
        ('Fodi Mayrumfa', '福迪·马伊伦法', 1798, 1805, EX, CI, PR, f'{TL} 1798–1805 (second reign); the kingdom divided into Gaya, Karimama and Madékali in his time', f'{TLZ}1798—1805年（第二次在位）；其时王国分为加亚、卡里马马与马德卡利'),
        ('Tomo', '托莫', 1805, 1823, CI, EX, PR, f'{TL} 1805–1823 (at Gaya)', f'{TLZ}1805—1823年（加亚）'),
        ('Bassaru Missi Ize', '巴萨鲁·米西·伊泽', 1823, 1842, EX, EX, PR, f'{TL} 1823–1842', f'{TLZ}1823—1842年'),
        ('Bumi', '布米', 1842, 1845, EX, EX, PR, f'{TL} 1842–1845 (also Askia Kodama Komi)', f'{TLZ}1842—1845年（又称阿斯基亚科达马·科米）'),
        ('Koyze Baba', '科伊泽·巴巴', 1845, 1864, EX, EX, PR, f'{TL} 1845–1864', f'{TLZ}1845—1864年'),
        ('Koyze Baba Baki', '科伊泽·巴巴·巴基', 1864, 1865, EX, EX, PR, f'{TL} 1864–1865', f'{TLZ}1864—1865年'),
        ('Wankoy', '万科伊', 1865, 1868, EX, EX, PR, f'{TL} 1865–1868', f'{TLZ}1865—1868年'),
        ('Biyo Birma', '比约·比尔马', 1868, 1882, EX, EX, PR, f'{TL} 1868–1882 (Bigo Farma in WorldStatesmen)', f'{TLZ}1868—1882年（WorldStatesmen作比戈·法尔马）'),
        ('Dauda', '道达', 1882, 1887, EX, EX, PR, f'{TL} 1882–1887', f'{TLZ}1882—1887年'),
        ('Malla', '马拉', 1887, 1901, EX, EX, PR, f'{TL} 1887–1901 (deposed by the French; Igoumou 1901–1905 under French rule is the nominal end)', f'{TLZ}1887—1901年（为法国所废；法国治下之伊古穆1901—1905年为名义终止）')]:
    add(DENDI, en, zh, s, e, cert, nen, nzh, 'title.askia', sp=sp, ep=ep)

# --- Pashalik (new): WorldStatesmen list 1612–1737 (127 terms of office), every term a row (full appointments, however short)
PASHAS = [  # WorldStatesmen "Timbuktu", 1612–1737, parsed by notes/scripts/s299_pashas.py (name_zh by its table)
    ('11 Oct 1611 - 13 Mar 1617', "'Ali bin 'Abdallah al-Tilimsani", '阿里·本·阿卜杜拉·提里姆萨尼', '', '', 1, 1611, 1617, 'exact', 'exact', ''),
    ('13 Mar 1617 - Jul 1618', "Ahmad bin Yusuf al-'Ilji", '艾哈迈德·本·优素福·伊勒吉', '', '', 1, 1617, 1618, 'exact', 'exact', ''),
    ('Jul 1618 - 17 Jan 1619', 'Haddu bin Yusuf al-Ajnasi', '哈杜·本·优素福·阿吉纳西', '', '', 1, 1618, 1619, 'exact', 'exact', ''),
    ('17 Jan 1619 - 4 Nov 1621', 'Muhammad bin Ahmad al-Massi', '穆罕默德·本·艾哈迈德·马西', '', '', 1, 1619, 1621, 'exact', 'exact', ''),
    ('29 Nov 1621 - 27 Jan 1622', "Hammu bin 'Ali al-Dar'i", '哈穆·本·阿里·德拉伊', '', '', 1, 1621, 1622, 'exact', 'exact', ''),
    ('29 Jan 1622 - 6 May 1627', 'Yusuf bin Umar al-Qasri', '优素福·本·欧麦尔·卡斯里', '', '', 1, 1622, 1627, 'exact', 'exact', ''),
    ('6 May 1627 - 8 May 1628', "Ibrahim bin 'Abd al-Karim al-Jarrari", '易卜拉欣·本·阿卜杜勒-卡里姆·贾拉里', '', '', 1, 1627, 1628, 'exact', 'exact', ''),
    ('8 May 1628 - 20 Jul 1632', "'Ali bin 'Abd al-Qadir", '阿里·本·阿卜杜勒-卡迪尔', '', '', 1, 1628, 1632, 'exact', 'exact', ''),
    ('20 Jul 1632 - 17 Oct 1632', "'Ali bin al-Mubarak al-Massi", '阿里·本·穆巴拉克·马西', '', '', 1, 1632, 1632, 'exact', 'exact', ''),
    ('17 Oct 1632 - Aug 1634', "Sa'ud al-Sharqi bin Ahmad 'Ajrud", '沙特·谢尔吉·本·艾哈迈德·阿杰鲁德', '', '', 1, 1632, 1634, 'exact', 'exact', ''),
    ('Aug 1634 - Jul 1635', "'Abd al-Rahman bin Ahmad al-Shiadami", '阿卜杜勒-拉赫曼·本·艾哈迈德·希亚达米', '', '', 1, 1634, 1635, 'exact', 'exact', ''),
    ('Jul 1635 - 22 Oct 1637', "Sa'id bin 'Ali Mahmudi", '赛义德·本·阿里·马哈茂迪', '', '', 1, 1635, 1637, 'exact', 'exact', ''),
    ('22 Oct 1637 - Apr 1643', "Mas'ud bin Mansur al-Za'ari", '马苏德·本·曼苏尔·扎阿里', '', '', 1, 1637, 1643, 'exact', 'exact', ''),
    ('Apr 1643 - 10 Nov 1646', 'Muhammad bin Muhammad bin Ustman', '穆罕默德·本·穆罕默德·本·奥斯曼', '', '', 1, 1643, 1646, 'exact', 'exact', ''),
    ('10 Nov 1646 - 14 Feb 1647', "Ahmad bin 'Ali al-Tilimsani", '艾哈迈德·本·阿里·提里姆萨尼', '', '', 1, 1646, 1647, 'exact', 'exact', ''),
    ('14 Feb 1647 - 24 Oct 1648', "Ahmad bin 'Abd al-Rahman al-Hayyuni", '艾哈迈德·本·阿卜杜勒-拉赫曼·海尤尼', '', '', 1, 1647, 1648, 'exact', 'exact', ''),
    ('24 Oct 1648 - 15 Oct 1651', 'Ahmad bin Muhammad al-Gharnati', '艾哈迈德·本·穆罕默德·格拉纳蒂', '', '', 1, 1648, 1651, 'exact', 'exact', ''),
    ('16 Oct 1651 - 18 Aug 1654', 'Ahmad bin Yusuf al-Ajnasi', '艾哈迈德·本·优素福·阿吉纳西', '', '', 1, 1651, 1654, 'exact', 'exact', ''),
    ('18 Aug 1654 - 15 May 1655', 'Muhammad bin Musa', '穆罕默德·本·穆萨', '', '', 1, 1654, 1655, 'exact', 'exact', ''),
    ('15 May 1655 - 26 Mar 1657', 'Muhammad bin Ahmad al-Shiadami', '穆罕默德·本·艾哈迈德·希亚达米', '', '', 1, 1655, 1657, 'exact', 'exact', ''),
    ('May 1657 - Aug 1660', 'Muhammad al-Haj al-Shatuki', '穆罕默德·哈吉·沙图基', "Qa'id Buya", '卡伊德·布亚', 1, 1657, 1660, 'exact', 'exact', ''),
    ('Aug 1660 (1 day)', "'Allal al-Harusi", '阿拉勒·哈鲁西', '', '', 1, 1660, 1660, 'exact', 'exact', '1 day'),
    ('Aug 1660 - Nov 1660', 'al-Haj al-Mukhtar bin al-Sharqi', '哈吉·穆赫塔尔·本·谢尔吉', '', '', 1, 1660, 1660, 'exact', 'exact', ''),
    ('Nov 1660 - Feb 1661', "Hammu bin 'Abdallah al-'Ilji", '哈穆·本·阿卜杜拉·伊勒吉', '', '', 1, 1660, 1661, 'exact', 'exact', ''),
    ('Feb 1661 - 3 Jan 1662', "'Ali bin 'Abdallah al-Faraji", '阿里·本·阿卜杜拉·法拉吉', '', '', 1, 1661, 1662, 'exact', 'exact', ''),
    ('3 Jan 1662 - 3 Apr 1662', "'Ali bin Muhammad al-Tazarkini", '阿里·本·穆罕默德·塔扎尔基尼', '', '', 1, 1662, 1662, 'exact', 'exact', ''),
    ('Dec 1662 - 28 Aug 1666', "'Ammar bin Ahmad 'Ajrud al-Sharqi", '阿马尔·本·艾哈迈德·阿杰鲁德·谢尔吉', '', '', 1, 1662, 1666, 'exact', 'exact', ''),
    ('28 Aug 1666 - 21 Mar 1667', 'Muhammad al-Haj al-Shatuki', '穆罕默德·哈吉·沙图基', "Qa'id Buya", '卡伊德·布亚', 2, 1666, 1667, 'exact', 'exact', ''),
    ('21 Mar 1667 - 19 Sep 1667', "Nasr bin 'Abdallah al-'Amashi al-Dar'i", '纳斯尔·本·阿卜杜拉·阿马希·德拉伊', '', '', 1, 1667, 1667, 'exact', 'exact', ''),
    ('28 Sep 1667 - 8 Oct 1668', "'Abd al-Rahman bin Sa'id al-Andalusi", '阿卜杜勒-拉赫曼·本·赛义德·安达卢西', '', '', 1, 1667, 1668, 'exact', 'exact', ''),
    ('8 Oct 1668 - 20 Aug 1669', "Nasr bin 'Ali al-Tilimsani", '纳斯尔·本·阿里·提里姆萨尼', '', '', 1, 1668, 1669, 'exact', 'exact', ''),
    ('6 Sep 1671 - 28 Feb 1672', 'Muhammad bin Ahmad al-Kuyhil al-Sharqi', '穆罕默德·本·艾哈迈德·库伊希勒·谢尔吉', '', '', 1, 1671, 1672, 'exact', 'exact', ''),
    ('28 Feb 1672 - 28 Aug 1673', "Muhammad bin al-Mubarak bin 'Ali al-Dar'i", '穆罕默德·本·穆巴拉克·本·阿里·德拉伊', '', '', 1, 1672, 1673, 'exact', 'exact', ''),
    ('3 Sep 1673 - 12 Oct 1673', "'Abd al-Rahman bin Muhammad Kirai 'Ajrud", '阿卜杜勒-拉赫曼·本·穆罕默德·基赖·阿杰鲁德', '', '', 1, 1673, 1673, 'exact', 'exact', ''),
    ('15 Oct 1673 - 10 Nov 1675', "'Ali bin Ibrahim al-Dar'i I", '阿里·本·易卜拉欣·德拉伊·一世', '', '', 1, 1673, 1675, 'exact', 'exact', ''),
    ('18 Nov 1675 - 23 Jun 1678', "Sa'id bin Umar al-Fasi", '赛义德·本·欧麦尔·法西', '', '', 1, 1675, 1678, 'exact', 'exact', ''),
    ('6 Aug 1678 - 22 Jun 1679', "'Abdallah bin Muhammad bin Hassu", '阿卜杜拉·本·穆罕默德·本·哈苏', '', '', 1, 1678, 1679, 'exact', 'exact', ''),
    ('22 Jun 1679 - 16 Aug 1680', "Dhu'l-Nun bin al-Haj al-Mukhtar", '祖·努恩·本·哈吉·穆赫塔尔', '', '', 1, 1679, 1680, 'exact', 'exact', ''),
    ('19 Aug 1680 - 22 Aug 1680', "Muhammad bin Ba Radwan al-'Ilji", '穆罕默德·本·巴·拉德万·伊勒吉', '', '', 1, 1680, 1680, 'exact', 'exact', ''),
    ('2 Sep 1680 - Aug 1681', "Yahya bin al-Mubarak bin 'Ali al-Dar'i", '叶海亚·本·穆巴拉克·本·阿里·德拉伊', '', '', 1, 1680, 1681, 'exact', 'exact', ''),
    ('Aug 1681 - Mar 1682', "Dhu'l-Nun al-Mukhtar al-Sharqi", '祖·努恩·穆赫塔尔·谢尔吉', '', '', 2, 1681, 1682, 'exact', 'exact', ''),
    ('26 Mar 1682 - Oct 1682', "Muhammad bin Shaykh 'Ali al-Dar'i", '穆罕默德·本·谢赫·阿里·德拉伊', '', '', 1, 1682, 1682, 'exact', 'exact', ''),
    ('Feb 1683 - Nov 1683', 'Ba-Haddu Salim al-Hassani', '巴哈杜·萨利姆·哈萨尼', '', '', 1, 1683, 1683, 'exact', 'exact', ''),
    ('Nov 1683 (3 days)', "al-Fa' Benkano al-Sharqi bin Muhammad al-Mudasani", '法·本卡诺·谢尔吉·本·穆罕默德·穆达萨尼', '', '', 1, 1683, 1683, 'exact', 'exact', '3 days'),
    ('20 Nov 1683 - May 1684', "Zenka 'Abd al-Rahman al-Fasi", '曾卡·阿卜杜勒-拉赫曼·法西', '', '', 1, 1683, 1684, 'exact', 'exact', ''),
    ('20 Jun 1684 - 13 Oct 1684', "Muhammad bin Ba Radwan al-'Ilji", '穆罕默德·本·巴·拉德万·伊勒吉', '', '', 2, 1684, 1684, 'exact', 'exact', ''),
    ('Oct 1684 - Oct 1685', "'Ali bin Humayd al-'Amri", '阿里·本·胡迈德·阿姆里', '', '', 1, 1684, 1685, 'exact', 'exact', ''),
    ('Nov 1685 - Mar 1686', "al-Mubarak bin Mansur al-Za'ari", '穆巴拉克·本·曼苏尔·扎阿里', '', '', 1, 1685, 1686, 'exact', 'exact', ''),
    ('Apr 1686 - Nov 1686', "Sa'ud Bokarna bin Muhammad bin 'Uthman", '沙特·博卡尔纳·本·穆罕默德·本·奥斯曼', '', '', 1, 1686, 1686, 'exact', 'exact', ''),
    ('17 Nov 1686 - Apr 1687', 'al-Hassan bin Mansur al-Munabbih', '哈桑·本·曼苏尔·穆纳比赫', '', '', 1, 1686, 1687, 'exact', 'exact', ''),
    ('1 May 1687 - Jan 1688', "'Abdallah bin Muhammad bin al-Qa'id Hassu al-Dar'i", '阿卜杜拉·本·穆罕默德·本·卡伊德·哈苏·德拉伊', '', '', 1, 1687, 1688, 'exact', 'exact', ''),
    ('Jan 1688 - 29 Apr 1688', "al-'Abbas bin Sa'id al-'Amri", '阿拔斯·本·赛义德·阿姆里', '', '', 1, 1688, 1688, 'exact', 'exact', ''),
    ('May 1688 - Nov 1689', "al-Mansur Sanibar bin Masud al-Za'ari", '曼苏尔·萨尼巴尔·本·马苏德·扎阿里', '', '', 1, 1688, 1689, 'exact', 'exact', ''),
    ('Nov 1689 - 14 Jul 1690', "Ahmad bin 'Ali al-Tazarkini", '艾哈迈德·本·阿里·塔扎尔基尼', '', '', 1, 1689, 1690, 'exact', 'exact', ''),
    ('14 Jul 1690 - Jan 1691', "Sa'ud Bokarna bin Muhammad bin 'Uthman", '沙特·博卡尔纳·本·穆罕默德·本·奥斯曼', '', '', 2, 1690, 1691, 'exact', 'exact', ''),
    ('13 Jan 1691 - 28 May 1691', 'Sanibar bin Muhammad Buya al-Shatuki', '萨尼巴尔·本·穆罕默德·布亚·沙图基', '', '', 1, 1691, 1691, 'exact', 'exact', ''),
    ('4 Dec 1691 - Nov 1692', "Ibrahim bin Hassu al-Dar'i", '易卜拉欣·本·哈苏·德拉伊', '', '', 1, 1691, 1692, 'exact', 'exact', ''),
    ('Dec 1692 - Jun 1693', 'Baba Sayyid bin Talib Ahmad al-Sharqi', '巴巴·赛义德·本·塔利卜·艾哈迈德·谢尔吉', '', '', 1, 1692, 1693, 'exact', 'exact', ''),
    ('Aug 1693 - Nov 1693', "al-Mubarak bin Mansur al-Za'ari", '穆巴拉克·本·曼苏尔·扎阿里', '', '', 2, 1693, 1693, 'exact', 'exact', ''),
    ('Dec 1693 - 21 Aug 1694', "Ibrahim bin Hassu al-Dar'i", '易卜拉欣·本·哈苏·德拉伊', '', '', 2, 1693, 1694, 'exact', 'exact', ''),
    ('Sep 1694 (13/17 days)', "Dhu'l-Nun al-Mukhtar al-Sharqi", '祖·努恩·穆赫塔尔·谢尔吉', '', '', 3, 1694, 1694, 'exact', 'exact', '13/17 days'),
    ('Nov 1694 - 16 Feb 1695', "Ahmad bin Ahmad bin 'Ali al-Tilimsani", '艾哈迈德·本·艾哈迈德·本·阿里·提里姆萨尼', '', '', 1, 1694, 1695, 'exact', 'exact', ''),
    ('16 Feb 1695 - Oct 1695', 'Sanibar bin Muhammad Buya al-Shatuki', '萨尼巴尔·本·穆罕默德·布亚·沙图基', '', '', 2, 1695, 1695, 'exact', 'exact', ''),
    ('Jan 1696 - May 1696', "'Abdallah bin Nasir al-A'mashi", '阿卜杜拉·本·纳西尔·阿马希', '', '', 1, 1696, 1696, 'exact', 'exact', ''),
    ('2 Jun 1696 - 6 Apr 1697', "Ahmad bin 'Ali al-Tazarkini", '艾哈迈德·本·阿里·塔扎尔基尼', '', '', 1, 1696, 1697, 'exact', 'exact', ''),
    ('15 Jun 1697 - Oct 1697', 'al-Mubarak bin Ahmad al-Mubarak', '穆巴拉克·本·艾哈迈德·穆巴拉克', '', '', 1, 1697, 1697, 'exact', 'exact', ''),
    ('Nov 1697 (4 days)', 'Muhammad bin Muhammad Sayyidi', '穆罕默德·本·穆罕默德·赛义迪', '', '', 1, 1697, 1697, 'exact', 'exact', '4 days'),
    ('Nov 1697 - Jun 1698', "'Ali bin Muhammad bin Shaykh 'Ali", '阿里·本·穆罕默德·本·谢赫·阿里', '', '', 1, 1697, 1698, 'exact', 'exact', ''),
    ('Jun 1698 - Aug 1698', 'Yahya bin Muhammad al-Fishtani', '叶海亚·本·穆罕默德·菲什塔尼', '', '', 1, 1698, 1698, 'exact', 'exact', ''),
    ('Aug 1698 - Oct 1698', "'Abdallah bin Nasir al-Tilimsani", '阿卜杜拉·本·纳西尔·提里姆萨尼', '', '', 1, 1698, 1698, 'exact', 'exact', ''),
    ('11 Sep 1698 - Jul 1700', "al-Mansur Sanibar bin Masud al-Za'ari", '曼苏尔·萨尼巴尔·本·马苏德·扎阿里', '', '', 2, 1698, 1700, 'exact', 'exact', ''),
    ('Sep 1700 - Mar 1701', "Ahmad bin 'Ali al-Tazarkini", '艾哈迈德·本·阿里·塔扎尔基尼', '', '', 2, 1700, 1701, 'exact', 'exact', ''),
    ('Jul 1701 - Sep 1701', "'Abdallah bin Nasir al-Tilimsani", '阿卜杜拉·本·纳西尔·提里姆萨尼', '', '', 2, 1701, 1701, 'exact', 'exact', ''),
    ('Oct 1701 - Jan 1702', "Yusuf bin 'Abdallah al-Dar'i", '优素福·本·阿卜杜拉·德拉伊', '', '', 1, 1701, 1702, 'exact', 'exact', ''),
    ('29 Mar 1702 - Jan 1703', "Muhammad bin Sa'id al-Fasi", '穆罕默德·本·赛义德·法西', '', '', 1, 1702, 1703, 'exact', 'exact', ''),
    ('May 1703 (20 days)', 'Ahmad bin Mansur al-Sharqi', '艾哈迈德·本·曼苏尔·谢尔吉', '', '', 1, 1703, 1703, 'exact', 'exact', '20 days'),
    ('May 1703 - Jul 1703', "'Ali bin al-Mubark al-Dar'i", '阿里·本·穆巴拉克·德拉伊', '', '', 1, 1703, 1703, 'exact', 'exact', ''),
    ('Aug 1703 - Oct 1703', "Santa'a bin Faris al-Fasi", '桑塔阿·本·法里斯·法西', '', '', 1, 1703, 1703, 'exact', 'exact', ''),
    ('Feb/Mar 1704 - 24 Jun 1704', 'Mami al-Tazarkini', '马米·塔扎尔基尼', '', '', 1, 1704, 1704, 'circa', 'exact', ''),
    ('9 Aug 1704 - 29 Aug 1704', 'Muhammad bin Sayyidi al-Fasi', '穆罕默德·本·赛义迪·法西', '', '', 1, 1704, 1704, 'exact', 'exact', ''),
    ('Oct 1704 - Jan 1705', 'Muhammad bin Muhammad Sayyidi', '穆罕默德·本·穆罕默德·赛义迪', '', '', 2, 1704, 1705, 'exact', 'exact', ''),
    ('Feb 1705 - Mar 1705', 'Yahya bin Muhammad al-Fishtani', '叶海亚·本·穆罕默德·菲什塔尼', '', '', 2, 1705, 1705, 'exact', 'exact', ''),
    ('Apr 1705 - Jun 1705', "'Abdallah bin Nasir al-Tilimsani", '阿卜杜拉·本·纳西尔·提里姆萨尼', '', '', 3, 1705, 1705, 'exact', 'exact', ''),
    ('Aug 1705 - Oct 1705', "Sa'id bin Bu Ziyyan al-Khabbazi", '赛义德·本·布·齐扬·哈巴齐', '', '', 1, 1705, 1705, 'exact', 'exact', ''),
    ('Oct 1705 - Mar 1707', "Mami bin 'Ali al-Tazarkini", '马米·本·阿里·塔扎尔基尼', '', '', 2, 1705, 1707, 'exact', 'exact', ''),
    ('Apr 1707 - Aug 1707', 'al-Mubarak bin Muhammad al-Gharnati', '穆巴拉克·本·穆罕默德·格拉纳蒂', '', '', 1, 1707, 1707, 'exact', 'exact', ''),
    ('Aug 1707 - 25 Nov 1707', "Nasr bin 'Abdallah al-A'mashi", '纳斯尔·本·阿卜杜拉·阿马希', '', '', 1, 1707, 1707, 'exact', 'exact', ''),
    ('26 Mar 1708 - 30 May 1708', "'Abdallah bin Nasir bin 'Ali bin 'Abdallah al-Tilimsani", '阿卜杜拉·本·纳西尔·本·阿里·本·阿卜杜拉·提里姆萨尼', '', '', 1, 1708, 1708, 'exact', 'exact', ''),
    ('Sep 1708 - Nov 1708', "'Ali bin Rahman al-Munabbih", '阿里·本·拉赫曼·穆纳比赫', '', '', 1, 1708, 1708, 'exact', 'exact', ''),
    ('7 Feb 1709 - 7 Jul 1709', 'Muhammad bin Ahmad al-Tazarkani', '穆罕默德·本·艾哈迈德·塔扎尔卡尼', '', '', 1, 1709, 1709, 'exact', 'exact', ''),
    ('Aug 1709 - 12 Apr 1710', "Ahmad Zenko bin al-Mubarak al-Dar'i", '艾哈迈德·曾科·本·穆巴拉克·德拉伊', '', '', 1, 1709, 1710, 'exact', 'exact', ''),
    ('Jul 1710 - Sep 1710', 'Yahya bin Muhammad al-Fishtani', '叶海亚·本·穆罕默德·菲什塔尼', '', '', 3, 1710, 1710, 'exact', 'exact', ''),
    ('Sep 1710 - Mar 1711', 'Ba-Bakribn bin Muhammad Sayyidi', '巴巴克尔·本·穆罕默德·赛义迪', '', '', 1, 1710, 1711, 'exact', 'exact', ''),
    ('Mar 1711 - Jun 1711', "Yusuf bin 'Abdallah al-Dar'i", '优素福·本·阿卜杜拉·德拉伊', '', '', 2, 1711, 1711, 'exact', 'exact', ''),
    ('Sep 1711 - Feb 1712', "'Abd al-Qadir bin 'Ali al-Tazarkani", '阿卜杜勒-卡迪尔·本·阿里·塔扎尔卡尼', '', '', 1, 1711, 1712, 'exact', 'exact', ''),
    ('Feb 1712 (4 days)', "'Abdallah al-Tilimsani", '阿卜杜拉·提里姆萨尼', '', '', 4, 1712, 1712, 'exact', 'exact', '4 days'),
    ('Feb 1712 - Apr 1712', "'Ali bin al-Mubarak al-Dar'i", '阿里·本·穆巴拉克·德拉伊', '', '', 1, 1712, 1712, 'exact', 'exact', ''),
    ('4 Jun 1712 - Sep 1712', "Mansur bin Masud al-Za'ari", '曼苏尔·本·马苏德·扎阿里', '', '', 1, 1712, 1712, 'exact', 'exact', ''),
    ('Jan 1713 - Apr 1713', "Mami bin 'Ali al-Tazarkini", '马米·本·阿里·塔扎尔基尼', '', '', 3, 1713, 1713, 'exact', 'exact', ''),
    ('May 1713 - Aug 1713', "'Ali bin Rahman al-Munabbih", '阿里·本·拉赫曼·穆纳比赫', '', '', 2, 1713, 1713, 'exact', 'exact', ''),
    ('Aug 1713 - Jan 1714', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 1, 1713, 1714, 'exact', 'exact', ''),
    ('Jan 1714 - Feb 1714', "'Ammar ibn Sa'ud Bokarna al-Sharqi", '阿马尔·伊本·沙特·博卡尔纳·谢尔吉', '', '', 1, 1714, 1714, 'exact', 'exact', ''),
    ('Feb 1714 - Aug 1714', "Ba-Haddu bin Yahya bin al-Mubarak al-Dar'i I", '巴哈杜·本·叶海亚·本·穆巴拉克·德拉伊·一世', '', '', 1, 1714, 1714, 'exact', 'exact', ''),
    ('Oct 1714 - Jan 1715', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 2, 1714, 1715, 'exact', 'exact', ''),
    ('Jan 1715 - Apr 1715', "Ba-Haddu bin Yahya bin al-Mubarak al-Dar'i I", '巴哈杜·本·叶海亚·本·穆巴拉克·德拉伊·一世', '', '', 2, 1715, 1715, 'exact', 'exact', ''),
    ('Aug 1715 - Oct 1715', 'Muhammad bin Ahmad al-Tazarkini', '穆罕默德·本·艾哈迈德·塔扎尔基尼', '', '', 1, 1715, 1715, 'exact', 'exact', ''),
    ('Jan 1716 - Mar 1716', "'Ali bin Muhammad bin Shaykh 'Ali al-Dar'i", '阿里·本·穆罕默德·本·谢赫·阿里·德拉伊', '', '', 1, 1716, 1716, 'exact', 'exact', ''),
    ('17 Mar 1716 - Jun 1716', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 3, 1716, 1716, 'exact', 'exact', ''),
    ('5 Jul 1716 - 14 Oct 1719', "Mansur bin Masud al-Za'ari", '曼苏尔·本·马苏德·扎阿里', '', '', 2, 1716, 1719, 'exact', 'exact', ''),
    ('14 Oct 1719 - 7 Oct 1721', "Ba-Haddu bin Yahya bin al-Mubarak al-Dar'i", '巴哈杜·本·叶海亚·本·穆巴拉克·德拉伊', '', '', 3, 1719, 1721, 'exact', 'exact', ''),
    ('Oct 1721 - Mar 1722', "'Abd al-Ghaffar al-Tazarkani", '阿卜杜勒-加法尔·塔扎尔卡尼', '', '', 1, 1721, 1722, 'exact', 'exact', ''),
    ('23 Mar 1722 - 14 Jul 1722', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 4, 1722, 1722, 'exact', 'exact', ''),
    ('13 Nov 1722 - 21 Mar 1723', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 5, 1722, 1723, 'exact', 'exact', ''),
    ('9 Jun 1726 - 18 Jul 1726', 'Mahmud bin Buya al-Shatuki', '马哈茂德·本·布亚·沙图基', '', '', 1, 1726, 1726, 'exact', 'exact', ''),
    ('12 Sep 1726 - Jan 1727', "'Abd al-Rahman bin Ahmad al-Tazarkani", '阿卜杜勒-拉赫曼·本·艾哈迈德·塔扎尔卡尼', '', '', 1, 1726, 1727, 'exact', 'exact', ''),
    ('Oct 1727 - 11 Nov 1727', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 6, 1727, 1727, 'exact', 'exact', ''),
    ('19 Nov 1727 - 29 Jun 1728', "Ba-Haddu bin Yahya bin al-Mubarak al-Dar'i", '巴哈杜·本·叶海亚·本·穆巴拉克·德拉伊', '', '', 4, 1727, 1728, 'exact', 'exact', ''),
    ('14 Jul 1728 - 11 Aug 1729', "Yusuf bin 'Abdallah al-Dar'i", '优素福·本·阿卜杜拉·德拉伊', '', '', 3, 1728, 1729, 'exact', 'exact', ''),
    ('19 Mar 1730 - Jul 1730', "'Abdallah bin al-Haj al-'Imrani", '阿卜杜拉·本·哈吉·伊姆拉尼', '', '', 7, 1730, 1730, 'exact', 'exact', ''),
    ('18 Sep 1732 - 3 Nov 1732', "Muhammad Bohhu bin Mansur al-Za'ari", '穆罕默德·博胡·本·曼苏尔·扎阿里', '', '', 1, 1732, 1732, 'exact', 'exact', ''),
    ('28 May 1733 - Jun 1733', 'al-Hassani bin Ahmad al-Tazarkani', '哈萨尼·本·艾哈迈德·塔扎尔卡尼', '', '', 1, 1733, 1733, 'exact', 'exact', ''),
    ('11 Nov 1733', "Muhammad bin Ruh bin al-Mubarak al-Dar'i", '穆罕默德·本·鲁赫·本·穆巴拉克·德拉伊', '', '', 1, 1733, 1733, 'exact', 'exact', ''),
    ('Nov 1734 - 23 Jan 1735', 'Muhammad bin Ahmad al-Tazarkani', '穆罕默德·本·艾哈迈德·塔扎尔卡尼', '', '', 1, 1734, 1735, 'exact', 'exact', ''),
    ('13 May 1735 - 2 Jul 1735', "Sa'id bin 'Ali al-Tazarkani", '赛义德·本·阿里·塔扎尔卡尼', '', '', 1, 1735, 1735, 'exact', 'exact', ''),
    ('16 Mar 1736 - 18 Jun 1736', "Ahmad bin Sanibar al-Za'ari", '艾哈迈德·本·萨尼巴尔·扎阿里', '', '', 1, 1736, 1736, 'exact', 'exact', ''),
    ('2 Jul 1736 - 3 Nov 1736', "Sa'id bin 'Ali al-Tazarkani", '赛义德·本·阿里·塔扎尔卡尼', '', '', 2, 1736, 1736, 'exact', 'exact', ''),
    ('9 Feb 1737 - 23 May 1737', "Ahmad bin Sanibar al-Za'ari", '艾哈迈德·本·萨尼巴尔·扎阿里', '', '', 2, 1737, 1737, 'exact', 'exact', '')]
assert len(PASHAS) == 127 and PASHAS[0][1].endswith('al-Tilimsani') and PASHAS[-1][7] == 1737
ORD = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh'}
ORDZ = {1: '一', 2: '二', 3: '三', 4: '四', 5: '五', 6: '六', 7: '七'}
KEY = {"'Ali bin 'Abdallah al-Tilimsani": ('the qa\'id who deposed the Moroccan pasha and was proclaimed by the garrison (enwiki; EBSCO 1612)', '废黜摩洛哥帕夏并为驻军所拥立之卡伊德（英文维基；EBSCO作1612年）'),
       "Mas'ud bin Mansur al-Za'ari": ('one of the few long-serving pashas named in enwiki (1637–1643); sacked Lulami in Dendi (1639)', '英文维基所举少数久任帕夏之一（1637—1643年）；洗劫登迪之卢拉米（1639年）'),
       "Ahmad bin Sanibar al-Za'ari": ('led the expedition against the Kel Tadmekket defeated at Toya (1737; Lugan)', '率军讨伐凯尔塔德梅凯特，败于托亚（1737年；吕冈）')}
for ws, name, name_zh, alt, altz, term_, s, e, sp, ep, days_ in PASHAS:
    if name.endswith('al-Tilimsani') and s == 1611:
        s, sp = 1612, CI
    term = f' ({ORD[term_]} term)' if term_ > 1 else ''
    termz = f'（第{ORDZ[term_]}次）' if term_ > 1 else ''
    days = f'; {days_}' if days_ else ''
    k = KEY.get(name)
    nen = f'WorldStatesmen "Timbuktu" {ws}{term}{days}' + (f'; {k[0]}' if k else '') + '; the pashas are named in the Tarikh al-Sudan and the Tadhkirat al-Nisyan'
    nzh = f'WorldStatesmen“廷巴克图”{ws}{termz}' + (f'；{k[1]}' if k else '') + '；诸帕夏见于《苏丹史》与《遗忘之忆》'
    add(PASH, name, name_zh, s, e, PR, nen, nzh, 'title.pasha', sp=sp, ep=ep, alt_name_en=alt, alt_name_zh=altz)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in (SG, AG):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
A(SG, 'government_type', 'gov.mon.absolute', '', 1464, 1591, 'The sonni and then the askia, ruling through appointed governors, ministers and a standing army; succession fought among brothers',
  '桑尼与其后之阿斯基亚，以委任长官、大臣与常备军施政；王位于兄弟间争夺', cert=C)
for sp_ in ((1405, 1500), (1591, 1906)):
    A(AG, 'government_type', 'gov.mon.elective', '', *sp_, 'A sultan chosen from one line by the Aïr confederations as their arbiter and war leader, often deposed and restored',
      '阿伊尔诸部落联盟于一系中推举苏丹为其调停者与战时首领，常被废立')
A(DENDI, 'government_type', 'gov.mon.absolute', '', 1591, 1901, 'The askia of the Askiya line with the old Songhai titles (the Dendi-fari, the hi-koy), succession fought among kin',
  '阿斯基亚一系之阿斯基亚，沿用桑海旧官号（登迪法里、海科伊），王位于亲族间争夺')
A(PASH, 'government_type', 'gov.military', '', 1612, 1737, 'The pasha chosen by the Arma garrison among its factions and deposed by it, with qa\'ids at Djenné and Gao',
  '帕夏由阿尔马驻军于其诸派中推选并废黜，杰内与加奥设卡伊德')
# religion
A(SG, 'religion', 'rel.sunni_islam', 'official', 1464, 1591, 'Muslim rulers; Sonni Ali kept the old Songhay cults beside Islam, Askia Muhammad imposed Islamic law and made the pilgrimage (al-Maghili)',
  '统治者为穆斯林；桑尼·阿里于伊斯兰外兼奉桑海旧俗，阿斯基亚·穆罕默德推行伊斯兰法并朝觐（马吉利）')
A(SG, 'religion', 'rel.songhay_religion', 'majority', 1464, 1591, 'Islam was nominal in the countryside, where the cults of Harakoy Dikko and Dongo continued; Muslims a dominant minority (enwiki)',
  '乡村伊斯兰流于名义，哈拉科伊·迪科与东戈之崇拜延续；穆斯林为居主导之少数（英文维基）', cert=DI)
for pid_, s, e, nen, nzh in [(AG, 1405, 1500, 'Sunni Islam of the sultans and of Agadez (al-Suyuti\'s and al-Maghili\'s correspondents)', '苏丹与阿加德兹之逊尼派伊斯兰（苏尤蒂与马吉利之通信者）'),
                             (AG, 1591, 1906, 'Sunni Islam of the sultans and the Tuareg confederations', '苏丹与图阿雷格诸部落联盟之逊尼派伊斯兰'),
                             (DENDI, 1591, 1901, 'The askias were Muslim; the Bori possession cult remained strong in Dendi (enwiki)', '诸阿斯基亚为穆斯林；登迪之博里附身崇拜仍盛（英文维基）'),
                             (PASH, 1612, 1737, 'Sunni Islam; the Friday prayer said in the name of the Saadi and later the Alaouite sultans', '逊尼派伊斯兰；聚礼宣讲奉萨阿德及其后阿拉维苏丹之名')]:
    A(pid_, 'religion', 'rel.sunni_islam', 'official', s, e, nen, nzh)
# language: the written language of administration; the spoken first language of the largest group
for pid_, s, e, cert, nen, nzh in [(SG, 1464, 1591, C, 'Arabic of the askias\' chancery, their correspondence with al-Maghili and al-Suyuti and the Timbuktu scholars', '阿斯基亚文书处、其与马吉利及苏尤蒂之通信及廷巴克图学者所用之阿拉伯语'),
                                   (AG, 1405, 1500, PR, 'Arabic of the chronicles and the sultans\' letters', '编年史与苏丹书信所用之阿拉伯语'),
                                   (AG, 1591, 1906, PR, 'Arabic of the Agadez Chronicles and the sultans\' letters', '《阿加德兹编年史》与苏丹书信所用之阿拉伯语'),
                                   (PASH, 1612, 1737, C, 'Arabic of the pashas and of the Tarikh al-Sudan and the Tadhkirat al-Nisyan', '帕夏及《苏丹史》《遗忘之忆》所用之阿拉伯语')]:
    A(pid_, 'language', 'lang.classical_arabic', 'official', s, e, nen, nzh, cert=cert)
A(SG, 'language', 'lang.koyraboro_senni', 'major', 1464, 1591, 'Songhay of Gao and the eastern Niger valley, beside Koyra Chiini at Timbuktu, Mande, Fula, Tuareg and Hausa (lang.songhay recoded, S298 §4)',
  '加奥及尼日尔河东段之桑海语，另有廷巴克图之科伊拉·奇尼语、曼德语、富拉语、图阿雷格语与豪萨语（lang.songhay改码，S298 §4）')
A(AG, 'language', 'lang.tuareg', 'majority', 1405, 1500, 'Tamajeq of the Aïr Tuareg; Hausa in the town of Agadez', '阿伊尔图阿雷格人之塔马热克语；阿加德兹城中通行豪萨语')
A(AG, 'language', 'lang.tuareg', 'majority', 1591, 1906, 'Tamajeq of the Aïr Tuareg; Hausa in the town of Agadez', '阿伊尔图阿雷格人之塔马热克语；阿加德兹城中通行豪萨语')
A(DENDI, 'language', 'lang.dendi', 'majority', 1591, 1901, 'Dendi, the Songhay of the Dendi people formed from the Songhai and the older Tyenga', '登迪语，桑海人与较早之奇延加人融合而成之登迪人之桑海语')
A(PASH, 'language', 'lang.koyra_chiini', 'majority', 1612, 1737, 'Koyra Chiini, the Songhay of Timbuktu and the upper river, spoken also by the Arma', '科伊拉·奇尼语，廷巴克图及上游之桑海语，阿尔马人亦操之')
# ethnic group of the ruling house
A(SG, 'ethnic_group', 'eth.songhai', 'ruling', 1464, 1591, 'The Sonni and Askiya houses of the Songhai', '桑海人之桑尼与阿斯基亚王室', cert=C)
A(AG, 'ethnic_group', 'eth.tuareg', 'ruling', 1405, 1500, 'Sultans of Tuareg descent married by custom to a slave woman (enwiki)', '图阿雷格血统之苏丹，依俗娶女奴为妻（英文维基）')
A(AG, 'ethnic_group', 'eth.tuareg', 'ruling', 1591, 1906, 'Sultans of Tuareg descent chosen by the Aïr confederations', '阿伊尔诸部落联盟所推之图阿雷格血统苏丹')
A(DENDI, 'ethnic_group', 'eth.songhai', 'ruling', 1591, 1901, 'The Askiya line of Songhai', '桑海之阿斯基亚一系', cert=C)
A(PASH, 'ethnic_group', 'eth.arma', 'ruling', 1612, 1737, 'The Arma, descendants of the Moroccan, Andalusi and renegade musketeers of 1591, intermarried with the Songhai', '阿尔马人，1591年摩洛哥、安达卢斯与皈依者火枪兵之后裔，与桑海人通婚', cert=C)
# capitals
for pid_, pl, s, e, nen, nzh, cert in [
        (SG, 'place.gao', 1464, 1591, 'Gao, the askias\' capital with its palace and the tomb of Askia Muhammad', '加奥，阿斯基亚之都，有王宫与阿斯基亚·穆罕默德陵', C),
        (AG, 'place.tadaliza', 1405, 1430, 'Tadaliza (then Tin Chaman) in the Aïr Mountains', '阿伊尔山中之塔达利扎（后为廷沙曼）', DI),
        (AG, 'place.agadez', 1430, 1500, 'Agadez, the seat from c. 1430 (Ilisawan, by tradition)', '阿加德兹，约1430年起为驻地（据传为伊利萨万所迁）', PR),
        (AG, 'place.agadez', 1591, 1906, 'Agadez, the sultan\'s palace beside the mosque', '阿加德兹，苏丹宫邻清真寺', C),
        (DENDI, 'place.lulami', 1591, 1639, 'Lulami, the askias\' seat in the Tarikh al-Sudan (site not located; sacked 1639)', '卢拉米，《苏丹史》所载阿斯基亚驻地（遗址未定；1639年被劫）', DI),
        (DENDI, 'place.gaya', 1805, 1901, 'Gaya, seat of the senior askias after the division (Tilho)', '加亚，分裂后嫡系阿斯基亚之驻地（蒂约）', PR),
        (PASH, 'place.timbuktu', 1612, 1737, 'Timbuktu, the pasha\'s seat in the kasbah', '廷巴克图，帕夏驻于城堡', C)]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)
# Gao (B1): lang.songhay recoded to Koyraboro Senni (S298 §4)
gr = next(x for x in d.t['polity_attributes'] if x['polity_id'] == GAO and x['attribute'] == 'language' and x['value_id'] == 'lang.songhay')
d.delete_attribute(GAO, 'language', 'lang.songhay', gr['role'], gr['start'], reason='recoded to the specific language (S298 §4)', source=W)
d.add_attribute(GAO, 'language', 'lang.koyraboro_senni', 'majority', start='850', end='1300', start_precision=CI, end_precision=CI, is_primary=gr['is_primary'],
                certainty=PR, note_en='Songhay of the Niger bend: Koyraboro Senni, the Songhay of Gao (recoded from the family term, S298 §4)',
                note_zh='尼日尔河曲之桑海语：加奥之科伊拉博罗·森尼语（由语系一级改码，S298 §4）', source=gr['source'])

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (SG, 'alternative', 'Songhay Empire', '桑海帝国', 1464, 1591, 'The spelling of Hunwick and the French literature', '亨威克及法文文献之拼写'),
        (SG, 'alternative', 'Kingdom of Gao', '加奥王国', 1464, 1591, 'Named after the capital (Kawkaw of the Arabic sources)', '以都城为名（阿拉伯史料之卡乌卡乌）'),
        (AG, 'alternative', 'Sultanate of Aïr', '阿伊尔苏丹国', 1405, 1500, 'The country of the sultanate', '苏丹国所在之地'),
        (AG, 'alternative', 'Sultanate of Aïr', '阿伊尔苏丹国', 1591, 1906, 'The country of the sultanate', '苏丹国所在之地'),
        (AG, 'alternative', 'Asben', '阿斯本', 1591, 1906, 'The Hausa name of Aïr', '阿伊尔之豪萨语名'),
        (DENDI, 'alternative', 'Dendiganda', '登迪甘达', 1591, 1901, 'The Songhay name of the country', '该地之桑海语名'),
        (DENDI, 'historiographic', 'Songhai of Dendi', '登迪之桑海', 1591, 1901, 'The remnant Songhai state (WorldStatesmen "Songhay")', '桑海残余国家（WorldStatesmen“桑海”）'),
        (PASH, 'alternative', 'Pashalik of Sudan', '苏丹帕夏国', 1612, 1737, 'Bashawiyat al-Sudan, the name in the chronicles', '编年史中之名“苏丹帕夏辖地”')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def GA(name, yrs_, xen='', xzh=''):
    return (f'Cliopatria "{name}" {yrs_}' + (f'; {xen}' if xen else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{xzh}' if xzh else ''))
DENS = ('the Niger valley and the Sahel, about 3–6 per km²; no published figure', '尼日尔河谷与萨赫勒，每平方公里约3—6人；无公开数字')
DES = ('the Aïr and its pastures, under 1 per km²; no published figure', '阿伊尔及其牧地，每平方公里不足1人；无公开数字')
MEAS = {}
MEAS[SG] = [(629.7, 1480, 'gis', CLIO, PR, *GA('Songhai Empire', '1475–1496', '250.1 for 1468–1474 before Djenné', '1468—1474年未取杰内时为25.01万'),
             2, 1480, 'estimate', W, DI, *DENS),
            (1400, 1520, 'published', W, PR, 'enwiki infobox: about 1,400,000 km² at its height (Orum); Cliopatria draws 629.7 for 1497–1563', '英文维基信息框：极盛时约140万平方公里（奥鲁姆）；Cliopatria 1497—1563年绘作62.97万',
             4, 1520, 'estimate', W, DI, 'about 3 per km² over the empire; no published figure', '全境每平方公里约3人；无公开数字'),
            (629.7, 1540, 'gis', CLIO, PR, *GA('Songhai Empire', '1497–1563'),
             2.5, 1540, 'estimate', W, DI, *DENS),
            (665.8, 1570, 'gis', CLIO, PR, *GA('Songhai Empire', '1564–1594'),
             2.5, 1570, 'estimate', W, DI, *DENS),
            (665.8, 1588, 'gis', CLIO, PR, *GA('Songhai Empire', '1564–1594'),
             2.5, 1588, 'estimate', W, DI, *DENS)]
MEAS[AG] = [(150, 1450, 'estimate', W, DI, 'the Aïr Mountains and the Tamesna pastures; no Cliopatria layer', '阿伊尔山与塔梅斯纳牧地；Cliopatria无图层',
             0.15, 1450, 'estimate', W, DI, *DES),
            (150, 1650, 'estimate', W, DI, 'the Aïr and the Tamesna; no Cliopatria layer', '阿伊尔与塔梅斯纳；Cliopatria无图层',
             0.1, 1650, 'estimate', W, DI, *DES),
            (200, 1700, 'estimate', W, DI, 'the Aïr with Ader conquered from Kebbi; no Cliopatria layer', '阿伊尔及自凯比所取之阿德尔；Cliopatria无图层',
             0.15, 1700, 'estimate', W, DI, *DES),
            (150, 1850, 'estimate', W, DI, 'the Aïr under the Kel Ewey (Barth); no Cliopatria layer', '凯尔埃维主导下之阿伊尔（巴尔特）；Cliopatria无图层',
             0.1, 1850, 'estimate', W, DI, *DES)]
MEAS[DENDI] = [(30, 1600, 'estimate', W, DI, 'the Niger valley from below Say to Gaya and Kamba; no Cliopatria layer (its "Songhai Empire" polygons of 1595–1608 are 0.1–0.14 thousand km²)',
                '自萨伊以下至加亚与坎巴之尼日尔河谷；Cliopatria无图层（其1595—1608年“桑海帝国”多边形仅0.01万—0.014万平方公里）',
                0.1, 1600, 'estimate', W, DI, *DENS),
               (30, 1700, 'estimate', W, DI, 'the Dendi country; no Cliopatria layer', '登迪地区；Cliopatria无图层',
                0.1, 1700, 'estimate', W, DI, *DENS),
               (20, 1850, 'estimate', W, DI, 'Gaya and its villages after the division; no Cliopatria layer', '分裂后之加亚及其村落；Cliopatria无图层',
                0.06, 1850, 'estimate', W, DI, *DENS)]
MEAS[PASH] = [(60, 1630, 'estimate', W, DI, 'the river from Djenné to Gao with Timbuktu and the kasbahs; Cliopatria draws the Saadi Sultanate over the Niger bend to 1608 and nothing after',
               '自杰内至加奥之河段，含廷巴克图与诸城堡；Cliopatria至1608年将尼日尔河曲绘入萨阿德苏丹国，其后无图层',
               0.3, 1630, 'estimate', W, DI, 'Timbuktu, Djenné, Gao and the river villages; no published figure', '廷巴克图、杰内、加奥与沿河村落；无公开数字'),
              (40, 1700, 'estimate', W, DI, 'Timbuktu to Djenné, Gao lost to the Tuareg towards 1770; no Cliopatria layer', '廷巴克图至杰内，加奥约1770年失于图阿雷格；Cliopatria无图层',
               0.2, 1700, 'estimate', W, DI, 'Timbuktu, Djenné and the river villages; no published figure', '廷巴克图、杰内与沿河村落；无公开数字')]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
ev('Accession of Sonni Ali', '桑尼·阿里即位', 'evt.succession', 1464, 1464, [(SG, 'party', ST_)],
   'Sonni Ali succeeded Sulayman Dama as ruler of the Songhai of Kukiya and Gao and began the conquests that made Songhai an empire.',
   '桑尼·阿里继苏莱曼·达马为库基亚与加奥之桑海君主，开启使桑海成为帝国之征服。', SRC[SG], start_precision=EX, end_precision=EX)
ev('Songhai capture of Timbuktu', '桑海攻取廷巴克图', 'evt.invasion', 1468, 1468, [(SG, 'party', '')],
   'Sonni Ali took Timbuktu from the Tuareg chief Akil, who fled with the scholars of Sankore to Walata (Tarikh al-Sudan).', '桑尼·阿里自图阿雷格首领阿基勒手中取廷巴克图，后者携桑科雷学者逃往瓦拉塔（《苏丹史》）。',
   SRC[SG], start_precision=EX, end_precision=EX, certainty=C)
ev('Songhai capture of Djenné', '桑海攻取杰内', 'evt.siege', 1473, 1473, [(SG, 'party', '')],
   'After a long siege Sonni Ali starved Djenné into surrender (1473; enwiki\'s introduction has 1475).', '桑尼·阿里久围杰内，迫其因饥而降（1473年；英文维基导言作1475年）。', SRC[SG])
ev('Askia Muhammad\'s seizure of power', '阿斯基亚·穆罕默德夺权', 'evt.coup', 1493, 1493, [(SG, 'party', PH_)],
   'Muhammad Ture, a general of Sonni Ali, defeated Sonni Baru at Anfao (April 1493) and took the title askia.', '桑尼·阿里之将穆罕默德·图雷于安法奥败桑尼·巴鲁（1493年4月），自号阿斯基亚。',
   SRC[SG], start_precision=EX, end_precision=EX, certainty=C)
ev('Pilgrimage of Askia Muhammad', '阿斯基亚·穆罕默德朝觐', 'evt.religious', 1496, 1497, [(SG, 'party', '')],
   'Askia Muhammad went to Mecca with 500 cavalry and 1,000 infantry and was invested by the sharif as caliph of the land of Takrur.',
   '阿斯基亚·穆罕默德率骑兵五百、步兵一千赴麦加，受谢里夫册为塔克鲁尔之地之哈里发。', SRC[SG], start_precision=EX, end_precision=EX, certainty=C)
ev('Songhai conquest of Agadez', '桑海征服阿加德兹', 'evt.invasion', 1500, 1501, [(SG, 'party', ''), (AG, 'affected', EN_)],
   'Askia Muhammad\'s campaign drove the sultan Tilza from Aïr and imposed Songhai rule and tribute (Tarikh al-Sudan; Leo Africanus\'s 150,000 ducats).',
   '阿斯基亚·穆罕默德出兵逐苏丹提勒扎出阿伊尔，施以桑海之统治与贡赋（《苏丹史》；莱奥·阿非利加努斯所记十五万杜卡特）。', ';'.join((W, NB, RS)))
ev('Deposition of Askia Muhammad', '阿斯基亚·穆罕默德被废', 'evt.coup', 1529, 1529, [(SG, 'party', PH_)],
   'The blind Askia Muhammad was deposed by his sons, who made Musa askia (Tarikh al-Sudan 1529; enwiki\'s table has August 1528).', '目盲之阿斯基亚·穆罕默德为诸子所废，诸子立穆萨为阿斯基亚（《苏丹史》1529年；英文维基表作1528年8月）。',
   SRC[SG], start_precision=EX, end_precision=EX)
ev('Saadi occupation of Taghaza', '萨阿德占领塔加扎', 'evt.invasion', 1556, 1557, [(SAADI, 'party', ''), (SG, 'affected', '')],
   'Troops of Mohammed al-Shaykh occupied the salt mines of Taghaza and killed Askia Dawud\'s official; the Tuareg moved the working to Taghaza al-Ghizlan.',
   '穆罕默德·谢赫之军占塔加扎盐矿，杀阿斯基亚·达乌德之官员；图阿雷格人将开采移往塔加扎·吉兹兰。', ';'.join((W, NB)), start_precision=EX, end_precision=EX)
ev('Songhai succession war (1582–1588)', '桑海继承之战（1582—1588年）', 'evt.civil_war', 1582, 1588, [(SG, 'party', PH_)],
   'After Dawud\'s death his sons fought for the throne: al-Hajj was deposed, and Muhammad Bani died marching against the balama al-Saddiq\'s revolt.',
   '达乌德死后诸子争位：哈吉被废，穆罕默德·巴尼于讨伐巴拉马萨迪克之叛途中死去。', SRC[SG], start_precision=EX, end_precision=EX)
d.link_event('E06198', SG, role='affected', marks=EN_, source=SRC[SG])
ev('Askiya resistance in Dendi', '登迪之阿斯基亚抵抗', 'evt.war', 1591, 1599, [(DENDI, 'party', ST_), (SAADI, 'affected', '')],
   'Askia Nuh made Dendi the base of a guerrilla war against the pashas Mahmud and Mansur until his followers deposed him (1599).', '阿斯基亚努赫以登迪为根据地，对帕夏马哈茂德与曼苏尔行游击之战，至1599年为部众所废。',
   DENDI_SRC, start_precision=EX, end_precision=EX)
ev('Peace between Dendi and the pashas', '登迪与帕夏议和', 'evt.treaty', 1630, 1630, [(DENDI, 'party', ''), (PASH, 'party', '')],
   'The askias of Dendi made peace with the Arma, who then intervened in their succession disputes (enwiki "Pashalik of Timbuktu").', '登迪之阿斯基亚与阿尔马人议和，此后阿尔马人干预其王位之争（英文维基《廷巴克图帕夏国》）。', PASH_SRC)
ev('Sack of Lulami', '洗劫卢拉米', 'evt.invasion', 1639, 1639, [(PASH, 'party', ''), (DENDI, 'affected', PH_)],
   'The pasha Mas\'ud sacked Lulami, the seat of Askia Isma\'il, and installed a ruler of his choice, soon removed by the Songhai (Tarikh al-Sudan).', '帕夏马苏德洗劫阿斯基亚伊斯玛仪之驻地卢拉米，并立其所选之君，旋为桑海人所逐（《苏丹史》）。',
   ';'.join((W, NB)), start_precision=EX, end_precision=EX)
ev('Division of Dendi', '登迪分裂', 'evt.partition', 1805, 1805, [(DENDI, 'affected', PH_)],
   'In the time of Fodi Mayrumfa the kingdom divided into the askiyates of Gaya, Karimama and Madékali; the senior line ruled at Gaya (Tilho).', '福迪·马伊伦法时王国分为加亚、卡里马马与马德卡利三阿斯基亚国；嫡系驻加亚（蒂约）。',
   DENDI_SRC, certainty=DI)
ev('French conquest of Dendi', '法国征服登迪', 'evt.annexation', 1901, 1901, [(DENDI, 'affected', EN_)],
   'The French deposed Askia Malla and placed Dendi in the Military Territory of Niger (enwiki; WorldStatesmen).', '法国废阿斯基亚马拉，将登迪划入尼日尔军事领地（英文维基；WorldStatesmen）。', DENDI_SRC)
ev('Choice of Yunus as sultan of Aïr', '推举尤努斯为阿伊尔苏丹', 'evt.succession', 1405, 1405, [(AG, 'party', ST_)],
   'The Aïr confederations chose Yunus, son of a Tuareg father and a slave mother, as sultan and arbiter of their disputes (oral tradition, Agadez Chronicles).',
   '阿伊尔诸部落联盟推举父为图阿雷格人、母为女奴之尤努斯为苏丹及其纷争之调停者（口传，《阿加德兹编年史》）。', SRC[AG], certainty=DI)
d.link_event('E06198', AG, role='affected', marks=ST_, note_en='The fall of Songhai ended its rule over Aïr', note_zh='桑海覆亡终结其对阿伊尔之统治', source=SRC[AG])
ev('Agadez conquest of Ader', '阿加德兹征服阿德尔', 'evt.annexation', 1690, 1700, [(AG, 'party', '')],
   'Agabba, son of the sultan Muhammad al-Mubarak, took Ader from its Kebbi kings and gave it to three Lissawan sections to administer (Rossi after the Agadez Chronicles; Bello dates a victory over Kebbi to 1674).',
   '苏丹穆罕默德·穆巴拉克之子阿加巴自凯比诸王手中取阿德尔，交利萨万三部治理（罗西据《阿加德兹编年史》；贝洛定其胜凯比于1674年）。', ';'.join((W, NB, RS)), certainty=DI)
ev('Kel Ewey sack of Agadez', '凯尔埃维洗劫阿加德兹', 'evt.invasion', 1740, 1740, [(AG, 'affected', PH_)],
   'The Kel Ewey moved south, destroyed Assodé, sacked Agadez, placed the sultanate under their control and drove the Kel Ayr south and west (enwiki "Kel Owey").',
   '凯尔埃维南下，毁阿索代，洗劫阿加德兹，控制苏丹国，并驱凯尔艾尔南迁西徙（英文维基《凯尔埃维》）。', SRC[AG])
ev('French occupation of Agadez', '法国占领阿加德兹', 'evt.annexation', 1906, 1906, [(AG, 'affected', EN_)],
   'French troops occupied Agadez and the sultanate came under French administration (enwiki).', '法军占领阿加德兹，苏丹国归法国管治（英文维基）。', SRC[AG])
ev('Arma deposition of the pasha (1612)', '阿尔马人废黜帕夏（1612年）', 'evt.coup', 1612, 1612, [(PASH, 'party', ST_), (SAADI, 'affected', '')],
   'The qa\'id \'Ali al-Tilimsani deposed the pasha sent from Marrakesh and was proclaimed pasha by the garrison without the sultan\'s authority.',
   '卡伊德阿里·提里姆萨尼废黜马拉喀什所遣帕夏，未经苏丹授权而为驻军拥立为帕夏。', PASH_SRC)
d.link_event('E06202', PASH, role='affected', marks=PH_, note_en='The khutba passed to the Alaouites, who received the Arma\'s allegiance in 1671',
             note_zh='聚礼宣讲改奉阿拉维，1671年受阿尔马人之效忠', source=PASH_SRC)
ev('Battle of Toya', '托亚之战', 'evt.battle', 1737, 1737, [(PASH, 'party', EN_)],
   'The pasha Ahmad al-Za\'ari marched against the Kel Tadmekket and was defeated and killed at Toya; the Tuareg occupied Timbuktu for some months (Lugan).',
   '帕夏艾哈迈德·扎阿里讨伐凯尔塔德梅凯特，败死于托亚；图阿雷格人占据廷巴克图数月（吕冈）。', PASH_SRC, start_precision=EX, end_precision=EX)

# ------------------------------------------------------------------ 8. records (exclusions.csv): S297 C019, C047; D3 a; the Timbuktu askias; X1240
XS = []
for nen, nzh, s, e, sp, ep, out, rel, ren, rzh, src in [
        ('Fulani Sultanate of Massina before the jihad (the Dikko ardos, c. 1400–1818)', '圣战前之富拉尼马西纳苏丹国（迪科家族阿尔多，约1400—1818年）', 1400, 1818, CI, EX, 'i5_v3', HAM,
         'Tested on V1–V3 (S297 C019): the ardo mawdo of the Dikko was a tributary of Mali, of Songhai (the Massina-mondyo collected its tribute), of the Arma '
         'pashas and from the early 18th century of Ségou; the Arma installed ardos of their choice (1599, 1644) and Ségou led its wars (1818). Hamadou-Amina II\'s '
         'resistance (1629–1644, and again to 1663) lasted under 25 years. WorldStatesmen dates the ardos only from 1675. Its wars and treaties were its '
         'overlords\' (V3) (S299)',
         '依V1—V3检验（S297 C019）：迪科家族之阿尔多·毛多先后为马里、桑海（马西纳蒙乔为其征贡）、阿尔马帕夏及18世纪初起塞古之纳贡者；阿尔马人曾立其所选之阿尔多（1599、1644年），塞古'
         '主其战事（1818年）。哈马杜-阿米纳二世之抗拒（1629—1644年，复至1663年）不足25年。WorldStatesmen仅载1675年以降之阿尔多。其战争与条约皆出于宗主（V3）（S299）', ';'.join((W, NB, WM))),
        ('Askias of Timbuktu under the pashas (1592–c. 1750)', '帕夏治下之廷巴克图阿斯基亚（1592—约1750年）', 1592, 1750, EX, CI, 'i5_v1', PASH,
         'The Askiya princes the Moroccans and then the Arma appointed at Timbuktu from Sulayman (1592) to Mahmud (from 1748), dated by the Tadhkirat al-Nisyan; '
         'the pashas chose and deposed them (V1), and they had no army or realm of their own (S299)',
         '摩洛哥人及其后阿尔马人自苏莱曼（1592年）至马哈茂德（1748年起）于廷巴克图所立之阿斯基亚王子，年代据《遗忘之忆》；帕夏立废之（V1），亦无自有之军队与领地（S299）', ';'.join((W, NB))),
        ('Songhay kingdoms of the Niger after 1591 (Tera, Kokoro, Goruol, Dargol, Wanzarbe, Ayerou, Gothèye, Sikié and others)', '1591年后尼日尔河之桑海诸小国（泰拉、科科罗、戈鲁奥勒、达尔戈勒、万扎尔贝、阿约鲁、戈泰耶、锡基耶等）',
         1591, 1900, CI, CI, 'i4', DENDI,
         'Small kingdoms of Askiya and Sonni princes in south-western Niger (enwiki "Songhai Empire"); WorldStatesmen lists their askias without dates before the '
         'late 19th century, so no succession of rulers can be dated (I4) (S299)', '尼日尔西南阿斯基亚与桑尼王子所建之小国（英文维基《桑海帝国》）；WorldStatesmen所列其诸阿斯基亚于19世纪末之前皆无年代，'
         '无从确定其历代统治者（I4）（S299）', ';'.join((W, NB, WN))),
        ('Iwellemmeden confederation (Kel Ataram and Kel Denneg, c. 1650–1903)', '伊乌勒梅登联盟（凯尔阿塔拉姆与凯尔登内格，约1650—1903年）', 1650, 1903, CI, EX, 'defer', PASH,
         'Tested under S284 R2 a (S297 C047; D3 a): the amenokal of the Kel Nan led the confederation in war and treaty, defeated the Kel Tadmekket (c. 1653), dominated '
         'the Niger bend from Timbuktu to Say (Timbuktu tributary from 1787 to 1826) and treated with France (Hourst 1896; submission at Gao, 23 January 1903); the Kel '
         'Denneg separated c. 1800. Only five amenokals are named in the sources read (Karidenna c. 1690, Kawa c. 1800, Madidou to 1899, Lawey, Firhun from 1903), '
         'with no continuous succession; tier B needs the list (Richer 1924, Grémont 2010): deferred, as the Kel Ajjer (X1240) (S299)',
         '依S284 R2 a检验（S297 C047；D3 a）：凯尔南部之阿梅诺卡尔率联盟征战议约，败凯尔塔德梅凯特（约1653年），称霸自廷巴克图至萨伊之尼日尔河曲（1787—1826年廷巴克图向其纳贡），并与法国订约'
         '（胡尔斯特1896年；1903年1月23日于加奥归顺）；凯尔登内格约1800年分立。所读史料仅载五位阿梅诺卡尔（卡里登纳约1690年、卡瓦约1800年、马迪杜至1899年、拉维、菲尔洪1903年起），继承'
         '并不连续；B级须有其表（里谢1924年、格雷蒙2010年）：暂缓，同凯尔阿杰尔（X1240）（S299）', ';'.join((W, NB, CH))),
        ('Kel Adagh confederation (Adrar des Ifoghas, to 1909)', '凯尔阿达格联盟（伊福加斯高原，至1909年）', 1700, 1909, CE, CI, 'defer', PASH,
         'Tested under S284 R2 a (S297 C047): the amenokal of the Kel Afella led the Kel Adagh, tributaries of the Iwellemmeden until the 19th century and allies of '
         'the French against them (1916); no succession of amenokals was found in the sources read: deferred (S299)',
         '依S284 R2 a检验（S297 C047）：凯尔阿费拉部之阿梅诺卡尔统领凯尔阿达格，19世纪前为伊乌勒梅登之纳贡者，1916年助法国攻之；所读史料未见其阿梅诺卡尔之继承：暂缓（S299）', ';'.join((W, NB, CH))),
        ('Confederations of the Aïr: Kel Ewey, Kel Gress and Kel Ayr (to 1917)', '阿伊尔诸部落联盟：凯尔埃维、凯尔格雷斯与凯尔艾尔（至1917年）', 1600, 1917, CE, CI, 'defer', AG,
         'Tested under S284 R2 a (S297 C047): the confederations that chose the sultan of Agadez; the Kel Ewey under their anastafidet dominated Aïr from 1740 and the '
         'Kel Gress moved south to Ader and Tahoua. Whether each acted for itself or through the sultan, and the succession of their chiefs, are not given in the '
         'sources read: deferred (S299)', '依S284 R2 a检验（S297 C047）：推举阿加德兹苏丹之诸部落联盟；凯尔埃维于其阿纳斯塔菲代特之下自1740年称雄阿伊尔，凯尔格雷斯南迁阿德尔与塔瓦。各联盟系自行'
         '其事抑或经苏丹行事，及其首领之继承，所读史料皆未载：暂缓（S299）', ';'.join((W, NB, RS)))]:
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              related_polity_id=rel, reason_en=ren, reason_zh=rzh, source=src))
x40 = d.exclusion('X1240')
d.set_exclusion('X1240', source=';'.join((x40['source'], NB, CH)), reason='re-read with the Sahel Tuareg material (S297, S299)',
                reason_en=x40['reason_en'] + '. Re-read in S3-G13-B2 (S299) with the Sahel confederations: the G13 sources (enwiki "Kel Ajjer", Claudot-Hawad on the '
                'Iwellemmeden) give no succession either; still deferred',
                reason_zh=x40['reason_zh'] + '。S3-G13-B2（S299）与萨赫勒诸联盟一并重读：G13所用史料（英文维基《凯尔阿杰尔》、克洛多-阿瓦德论伊乌勒梅登）亦无其继承；仍暂缓')

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags: none attested (§7c strict)
d.set_crosswalk(SG, 'Songhai Empire', relation='same', wikidata='Q202687', source=CLIO,
                note_en='Snapshots 1463–1594 (116.5, 250.1, 629.7, 665.8 thousand km²); the data has 1464–1591 (date_check: end +3); the 1595–1608 polygons (0.1 thousand km²) '
                'are a remnant not matched to the Dendi Kingdom', note_zh='快照1463—1594年（11.65万、25.01万、62.97万、66.58万平方公里）；本数据为1464—1591年（date_check：终止+3）；1595—1608年多边形'
                '（0.01万平方公里）为残余，未与登迪王国对应')

# ------------------------------------------------------------------ 10. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ST = g('C', 'Standard Sahelian iron, cavalry, river craft and earthen building of the period.', '当时萨赫勒通行之铁器、骑兵、河船与土坯建筑。')
ORDY = L('ordinary for the period.', '同期一般水平。')
RT = {
  SG: [CC(g('B', 'Seized the Timbuktu and Djenné trade and the gold routes of the middle Niger.', '夺取廷巴克图与杰内之贸易及尼日尔河中游之金路。'),
          g('A', 'Sonni Ali\'s cavalry and river fleet conquered the Niger bend from Djenné to Dendi.', '桑尼·阿里之骑兵与内河舰队征服自杰内至登迪之尼日尔河曲。'),
          g('C', 'Persecuted the Sankore scholars; Songhay cults at court.', '迫害桑科雷学者；朝廷奉桑海旧俗。'), g('B', 'Built dykes and canals and a river navy.', '修筑堤坝与渠道，建内河水师。'),
          g('C', 'Personal rule of a conqueror, little organisation of the conquests.', '征服者之个人统治，于所征之地少有建制。'), ORDY),
       CC(g('A', 'Controlled the trans-Saharan gold, salt and slave trade from Taghaza to the Hausa markets; unified weights and measures.', '掌控自塔加扎至豪萨市场之跨撒哈拉金、盐与奴隶贸易；统一度量衡。'),
          g('A', 'A professional standing army and fleet campaigned from the Mossi to Agadez and Hausaland.', '职业常备军与舰队征战自莫西至阿加德兹与豪萨地区。'),
          g('A', 'Timbuktu\'s Sankore scholarship flourished under the caliph askia and his court of jurists.', '哈里发阿斯基亚及其法学家朝廷之下，廷巴克图桑科雷学术繁盛。'), ST,
          g('A', 'Provinces under appointed governors, ministries of fleet, agriculture and treasury; Islamic courts.', '诸省由委任长官治理，设舰队、农业与财政诸职；伊斯兰法庭。'),
          g('B', 'Order and prosperous towns; a large servile labour force on royal estates.', '秩序与繁荣之城镇；王室庄园役使大量奴隶。')),
       CC(g('B', 'The trade system continued; the Saadi demanded the Taghaza salt.', '贸易体系延续；萨阿德索取塔加扎之盐。'),
          g('B', 'Held the empire and raided the Draa; civil strife among the princes.', '保全帝国并袭德拉河谷；王子间内乱。'),
          g('B', 'Timbuktu\'s schools continued.', '廷巴克图之学校延续。'), ST,
          g('C', 'Four askias in twenty years through coups and purges.', '二十年间四易阿斯基亚，政变与清洗不断。'), ORDY),
       CC(g('A', 'Peak of commerce and royal estates; gold sent to al-Mansur.', '商业与王室庄园之极盛；向曼苏尔献金。'),
          g('B', 'Sacked the Malian capital and campaigned against the Mossi; lost Taghaza.', '洗劫马里都城并征莫西；失塔加扎。'),
          g('A', 'Patron of Timbuktu\'s scholars and libraries; the Tarikh tradition began.', '廷巴克图学者与藏书之赞助者；编年史传统由此而起。'), ST,
          g('B', 'Stable administration under a long reign; a treasury and archives.', '长期统治下行政稳定；设府库与档案。'),
          g('B', 'Prosperity in the towns; slavery and caste occupations.', '城镇繁荣；奴隶制与世业种姓。')),
       CC(g('B', 'Trade disrupted by the loss of Taghaza and the civil wars.', '失塔加扎与内战扰乱贸易。'),
          g('C', 'A large army without firearms routed at Tondibi.', '无火器之大军溃于通迪比。'), g('B', 'Timbuktu scholarship continued until the conquest.', '廷巴克图学术延续至被征服。'), ST,
          g('C', 'Princes\' revolts and three askias in nine years.', '王子叛乱，九年三易阿斯基亚。'), ORDY)],
  AG: [CC(g('B', 'A caravan station between Katsina and the Fezzan; indigo dyeing.', '卡齐纳与费赞之间之商队站；靛蓝染业。'), L('confederation levies.', '部落联盟之征兵。'),
          g('C', 'A Muslim court in correspondence with Cairo scholars.', '与开罗学者通信之穆斯林朝廷。'), L('Saharan pastoral and oasis techniques.', '撒哈拉游牧与绿洲技术。'),
          g('C', 'A sultan arbitrating among the confederations.', '苏丹调停诸部落联盟之争。'), ORDY),
       CC(g('C', 'Agadez and its trade declined through the 17th century.', '17世纪阿加德兹及其贸易衰落。'), L('confederation levies.', '部落联盟之征兵。'),
          L('the Agadez Chronicles.', '《阿加德兹编年史》。'), L('Saharan pastoral and oasis techniques.', '撒哈拉游牧与绿洲技术。'),
          L('sultans known from the chronicles only.', '诸苏丹仅见于编年史。'), ORDY),
       CC(g('C', 'Salt and caravan trade with Hausaland.', '与豪萨地区之盐及商队贸易。'), g('B', 'Agabba conquered Ader from Kebbi.', '阿加巴自凯比手中征服阿德尔。'),
          g('C', 'The Agadez mosque and chronicles; a Franciscan visit.', '阿加德兹清真寺与编年史；方济各会士来访。'), L('Saharan pastoral and oasis techniques.', '撒哈拉游牧与绿洲技术。'),
          g('C', 'Ader ruled through Lissawan sections; disputed successions.', '以利萨万诸部治阿德尔；争位不断。'), ORDY),
       CC(g('B', 'The Kel Ewey azalai salt caravans and the Kano–Ghat route.', '凯尔埃维之阿扎莱盐队与卡诺—加特商路。'), g('C', 'Raids and wars among the confederations.', '诸部落联盟间之劫掠与战争。'),
          L('a reduced Muslim court.', '缩小之穆斯林朝廷。'), L('Saharan pastoral and oasis techniques.', '撒哈拉游牧与绿洲技术。'),
          g('D', 'Sultans raised and deposed by the confederations; a half-empty capital (Barth).', '苏丹为诸部落联盟所立废；都城半空（巴尔特）。'),
          g('C', 'A slave-worked oasis and caravan economy.', '役使奴隶之绿洲与商队经济。'))],
  DENDI: [CC(L('river farming and trade cut off from Gao.', '与加奥隔绝之河谷农业与贸易。'), g('B', 'Askia Nuh\'s guerrilla war held off the Moroccan musketeers.', '阿斯基亚努赫之游击战抵住摩洛哥火枪兵。'),
             L('the Songhay court tradition in exile.', '流亡中之桑海宫廷传统。'), ST, g('C', 'Askias deposed by their followers and by the pashas.', '阿斯基亚为部众及帕夏所废。'), ORDY),
          CC(L('river farming and the Hausa trade.', '河谷农业与豪萨贸易。'), L('defensive wars against the Fulani and Tuareg.', '抵御富拉尼与图阿雷格之战。'),
             L('the Bori cult beside Islam.', '伊斯兰之外之博里崇拜。'), ST, L('a court known from late genealogies.', '朝廷仅见于晚出之世系。'), ORDY),
          CC(L('river trade at the Niger crossing.', '尼日尔河渡口之河运贸易。'), L('raided by the Zarma and the Fulani.', '受扎尔马与富拉尼之袭扰。'),
             L('the Bori cult beside Islam.', '伊斯兰之外之博里崇拜。'), ST, g('D', 'Divided among three askias, with short reigns.', '分属三阿斯基亚，在位短促。'), ORDY)],
  PASH: [CC(g('B', 'Held the Timbuktu–Djenné trade and the river ports.', '据有廷巴克图—杰内贸易与沿河诸港。'), g('B', 'Arma musketeers held the Niger bend against Dendi and Massina.', '阿尔马火枪兵于尼日尔河曲抵御登迪与马西纳。'),
            g('B', 'The Tarikh al-Sudan and Tarikh al-Fattash written in Timbuktu.', '《苏丹史》与《研究者史》成书于廷巴克图。'), g('B', 'Firearms in the Sahel.', '萨赫勒之火器。'),
            g('C', 'Pashas elected and deposed by the garrison factions.', '帕夏由驻军诸派推选并废黜。'), g('C', 'Exactions on the towns and the scholars.', '对城镇与学者之勒索。')),
         CC(g('C', 'Trade declined with Tuareg raids.', '图阿雷格袭扰下贸易衰落。'), g('C', 'Lost ground to the Tuareg; defeated at Toya.', '失地于图阿雷格；托亚之败。'),
            g('C', 'The Tadhkirat al-Nisyan; Timbuktu\'s scholars continued.', '《遗忘之忆》；廷巴克图学者延续。'), ST,
            g('D', 'Over a hundred pashas, most for months; long vacancies.', '帕夏逾百，多仅数月；屡有长期空缺。'), g('C', 'Insecurity in the towns.', '城镇不靖。'))]}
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
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 11. nominal years asserted (V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1])
