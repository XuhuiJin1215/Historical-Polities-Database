"""S303 — S3-G13-B6: Futa Toro, the upper Senegal, the Gambia and the Moors — the Empire of Great Fulo (P00769, with Tenguella's Futa Kingi as
its first phase, S298 D3 a), the Imamate of Futa Toro (P00894), Kaabu (P00790), the Emirate of Trarza (P00833); the Kingdom of Bundu and the
Emirate of Brakna added (S297 C056, C052); Gajaaga and Khasso (C007), the Gambia kingdoms and Kasa (C023), the Saharan towns (C048), Adrar and
Tagant (C058), Fuladu and Mahmadu Lamine (C072), the Lebou republic of Cap-Vert and Shaikh Amadou Ba's movement (noticed in S302) tested.
Standards v1.60.
Every ruler row checked against the English Wikipedia ("Empire of Great Fulo" § List of Rulers; "Abdul Kader (almami)"; "Kaabu", "Kansala",
"Battle of Kansala"; "Emirate of Trarza" § List of rulers, after Stewart 2006; "Bundu (state)" § List of Almamis; "Emirate of Brakna"
§ List of Emirs) and an independent list: WorldStatesmen "Senegal Traditional States" (Fuuta Tooro, satigis from c. 1640 and almaamis
1776–1890 with month dates, after Robinson; Bundu from 1699) and "Mauritanian Traditional Polities" (Trarza from c. 1660, Brakna from
c. 1650, Adrar, Taganit), read 2026-11-25; the French Wikipedia ("Royaume du Fouta-Toro", "Kaabu", "Boundou"); for the ends and spans
Gomez, Pragmatism in the Age of Jihad (Cambridge), Barry, Senegambia and the Atlantic Slave Trade (Cambridge), the 1911 Britannica
("Bondu"), a REIM article on the conquest of Mauritania (UAM) and Seshat (Kaabu) by search extract.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations and ratings (rubric v2.1). No flags (none
attested, §7c: no infobox flag in any of the six articles); no administrations (W10: the French colonies of Senegal and Mauritania are
recorded X1264); no crosswalk (Cliopatria has no Senegambian or Mauritanian layer before 1960, A7).
PROPOSED 2026-11-25 (S303). Report notes/sessions/2026-11-25-S303-G13-B6.md. Templates: changes/S302_G13_B5.py, changes/S301_G13_B4.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of the Imamate of Futa Toro: 'a' 1890: after Faidherbe annexed Dimar, Toro and Damga (1859–1860) the electors of Central
     Futa went on choosing almamys, fought the French in 1862–1863 (peace of Moctar-Salam, 20 March 1863) and under Abdul Bokar Kan kept
     their own war and policy until the French campaign of 1890 ("State extinguished May 1890", WorldStatesmen); the protectorate over
     Bosseya (1877) was not acted on before the conquest (R3 a) | 'b' 1859 as now (the annexation; enwiki infobox "Disestablished 1859")
     | 'c' 1877 (the protectorate recognised by Abdul Bokar Kan).
  D2 The end of Bundu: 'a' 1858: Bokar Saada claimed the almamyship with French support (1855), won real control only with French arms
     after the siege of Médine (1857), and Bundu "came definitively under French control" by the treaty of 1858 (EB 1911; enwiki infobox
     1858): R3 a, the protecting power installed its ruler | 'b' 1887: Bokar Saada ruled as "undisputed sovereign" to 1885 (Gomez) and the
     French chose the almamys only after defeating Mahmadu Lamine (1887) | 'c' 1905 (incorporated into the colony of Senegal, 4 February).
  D3 The tested states that pass I1–I3 with a dated list or a datable succession — Gajaaga, Khasso, Niumi, Fuladu, the emirates of Adrar
     and Tagant, the Lebou republic of Cap-Vert: 'a' recorded `defer` and carried to the adds batch S3-G13-G1 (as S301 D6 a, S302 D6 a)
     | 'b' added now (+7 polities, ~20 phases, ~110 rows: over the W1 limits).
Run from the repo root:  python changes/S303_G13_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S303')
DATE = '2026-11-25'
W = 'enwiki'
GFU, FTO, KAA, TRA = 'P00769', 'P00894', 'P00790', 'P00833'
JOL, MAL, SON = 'P00661', 'P00582', 'P00731'
TAG = ('S3-G13-B6 (S303): ', 'S3-G13-B6（S303）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'
WSN = 'worldstatesmen_senegal_native'

# ------------------------------------------------------------------ sources (2026-11-25)
S = dict(
    SV=('enwiki_senegal_valley_g13b6', 'English Wikipedia, "Empire of Great Fulo", "Tenguella", "Koli Tenguella", "Futa Tooro", "Imamate of Futa Toro", "List of '
        'rulers of Futa Toro", "Abdul Kader (almami)", "Abdul Bokar Kan", "Sulayman Bal", "Kaabu", "Kansala", "Battle of Kansala", "Emirate of Trarza", '
        '"Emirate of Brakna", "Colonial Mauritania", "Xavier Coppolani", "Bundu (state)", "Gajaaga", "Khasso", "Kingdom of Niumi", "Badibu", "Kombo", "Kasa '
        'kingdom", "Fuladu", "Alfa Molo", "Mussa Moloh", "Mahmadu Lamine", "Shaikh Amadou Ba", "Lebu people", "Tagant Plateau", "Oualata", "Tichit", "Ouadane", '
        '"Chinguetti", "Kingdom of Diarra" (read through the API in the built-in browser, S303)',
        'https://en.wikipedia.org/wiki/Empire_of_Great_Fulo',
        'Great Fulo: Tenguella chief c. 1464, Futa Kingi in the lands of Diarra, killed by Amar Konjago of Songhai (1512); Koli Tenguella (1512–1537) re-took '
        'Futa Toro and Kingi; the satigi list from Koli to Sule Bubu Gayssiri; Sulayman Bal\'s revolution (1776). Futa Toro: Abdul Kader almamy 1776 – 26 April '
        '1806 (killed at Gouriki), captured at Bunxoy (1796); annexed by France 1859, Abdul Bokar Kan de facto ruler of upper Futa, protectorate over his '
        'province 1877, French campaign 1890, his death 4 August 1891. Kaabu: independence 1537 (Sama Koli), Kansala destroyed 13–24 May 1867 (Janke Waali). '
        'Trarza: Ahmad ibn Daman c. 1640, the Franco-Trarzan war of 1825, Jubuldu (1855), French protectorate 15 December 1902. Brakna: c. 1674 (Naghmash), '
        'treaty of December 1903 with a French resident. Bundu: Malick Sy 1690–1699, Maka Jiba restored the state 1731–1735, Amadi Gai almamy 1764, Bokar Saada '
        'with French support 1855–1857, the 1858 end in the infobox. The 1858 treaties "extended a French protectorate over Trarza and Brakna" (Colonial '
        'Mauritania, after the Library of Congress country study).'),
    FW=('frwiki_fouta_g13b6', 'French Wikipedia, "Royaume du Fouta-Toro", "Kaabu", "Boundou" (built-in browser, S303)',
        'https://fr.wikipedia.org/wiki/Royaume_du_Fouta-Toro',
        'Fouta-Toro: in 1859 Dimar was incorporated into the colony and the rest divided into three states; Damga annexed 1860; the revolt of 1862 under Amadu '
        'Cerno Demba Li, the French columns of 1862–1863 (Mbirboyan, Loumbel, Touldégal) and the peace of Moctar-Salam (20 March 1863), part of the country '
        'annexed. Kaabu (1537c–1867c): the six mansayas of Tiramakhan Traoré (Sâma, Patiana, Djimméra major; Manna, Toumanna, Kantora minor), the mansa-ba '
        'chosen in rotation from the three major mansayas.'),
    WM=('worldstatesmen_mauritania_native', 'WorldStatesmen, "Mauritanian Traditional Polities": Adrar, Brakna, Taganit, Trarza (built-in browser, S303)',
        'https://www.worldstatesmen.org/Mauritania_native.html',
        'The independent list: Trarza confederation c. 1640, emirs from Addi I (c. 1660), French protectorate 15 December 1902; Brakna confederation before 1600, '
        'emirs from Nurmash (c. 1650), Awlad Siyad from c. 1790, emir\'s authority de-recognised 18 October 1904; Taganit (Idaw Ish) c. 1580, emirs dated from '
        'c. 1730, French protectorate 1905; Adrar c. 1740, emirs from 18..–1828, French protectorate 9 January 1909.'),
    IS=('senegal_valley_independent_g13b6', 'M. A. Gomez, Pragmatism in the Age of Jihad: the Precolonial State of Bundu (Cambridge, ch. 9 and "Mamadu Lamine and the '
        'demise of Bundu"); B. Barry, Senegambia and the Atlantic Slave Trade (Cambridge, "Futa Jallon expansion into the Southern Rivers"); Encyclopaedia '
        'Britannica 1911, "Bondu"; "La conquête de la Mauritanie" (Revista de Estudios Internacionales Mediterráneos, UAM); Seshat polity 608 (Kaabu); '
        'Encyclopædia Universalis, "Toucouleur"; J. Suret-Canale in the Encyclopaedia Africana, "Koli Tenguella" (search extracts, S303)',
        'https://www.cambridge.org/core/books/pragmatism-in-the-age-of-jihad/age-of-bokar-saada/3F6E0BA0D6122682DBBBD837C381A7A5',
        'Independent sources: Bokar Saada "the undisputed sovereign over all of Bundu" from the peace of 1860 to 1885; Bundu\'s population about 15,000 in the '
        'late 1850s (Faidherbe\'s 100,000 "surely exaggerated"), 9,350–10,000 in 1887; Bondu "came definitively under French control" in 1858 (EB 1911); Futa '
        'Jallon\'s campaign against Kaabu and Forria culminating at Kansala in 1867 (Barry); Kaabu a confederation from the 15th century to 1867 (Seshat); the '
        'military conquest of the right bank of the Senegal began in 1902 with the occupation of Trarza, followed by Brakna, Tagant in 1905 (REIM); Koli '
        'Tenguella imposed his authority on Futa Toro (Universalis) and founded the Deniankobe dynasty, overthrown in 1776 (Suret-Canale).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
d.add_term('titles', id='title.eliman', en='Eliman', zh='伊利曼', note_en='Title of the first rulers of Bundu before the almamy title (1764), from al-imam',
           note_zh='本杜早期统治者之号（1764年改称阿尔马米前），源自al-imam', gender='m', source=W)
d.add_term('languages', id='lang.hassaniya', en='Hassaniya Arabic', zh='哈桑尼亚阿拉伯语', parent='lang.arabic', note_en='The Arabic of the Moors (bidan) of Mauritania and the western Sahara',
           note_zh='毛里塔尼亚及西撒哈拉摩尔人（比丹人）之阿拉伯语', level='language', iso639_3='mey', glottocode='hass1238', source=W)
for f_ in [dict(id='place.boulebane', en='Bulibani', zh='布利巴尼', note_en='Walled royal town of the almamys of Bundu (from c. 1818; earlier Koussan and Fatteconda)',
                note_zh='本杜阿尔马米之有墙王城（约1818年起；此前在库桑与法特孔达）', modern_en='Boulebane', modern_zh='布莱巴内', country='SEN'),
           dict(id='place.mederdra', en='Mederdra', zh='梅德尔德拉', note_en='Camp and later seat of the emirs of Trarza', note_zh='特拉尔扎埃米尔之营地，后为其驻地',
                modern_en='Mederdra', modern_zh='梅德尔德拉', country='MRT')]:
    d.add_term('places', source=W, **f_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {GFU: ';'.join((W, SV, WSN, IS)), FTO: ';'.join((W, SV, FW, WSN)), KAA: ';'.join((W, SV, FW, IS)), TRA: ';'.join((W, SV, WM, IS))}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in (GFU, FTO, KAA, TRA):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. labels and spans
d.set_polity(GFU, source=SRC[GFU], enwiki='Empire of Great Fulo', wikidata='Q1186858', evidence_tier='A', founder_en='Tenguella', founder_zh='滕盖拉',
             present_day_codes='SEN;MRT;MLI')
d.set_polity(FTO, source=SRC[FTO], enwiki='Imamate of Futa Toro', wikidata='Q861795', evidence_tier='A', founder_en='Sulayman Bal', founder_zh='苏莱曼·巴尔',
             present_day_codes='SEN;MRT')
d.set_polity(KAA, source=SRC[KAA], enwiki='Kaabu', wikidata='Q862478', evidence_tier='A', founder_en='Sama Koli', founder_zh='萨马·科利',
             present_day_codes='GNB;SEN;GMB')
d.set_polity(TRA, source=SRC[TRA], enwiki='Emirate of Trarza', wikidata='Q1812976', evidence_tier='A')

assert [(s['start'], s['end']) for s in d.spans(GFU)] == [('1512', '1776')]
d.set_span(GFU, 1, start=1464, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[GFU],
           note_en=TAG[0] + 'The Fula kingdom of the satigis of the Denianke house ("Great Fulo" in the Portuguese records), beginning with Futa Kingi (S298 D3 a): '
           'Tenguella, silatigi of the Yaalalbe, became chief about 1464 and, pushed by Jolof, led his people across the Senegal into the lands of Diarra; by 1490 '
           'he threatened Mali\'s routes to Kaabu and Bambuk, and the Portuguese sent embassies to him. Songhai killed him in Diarra (1512, Amar Konjago); his son '
           'Koli carried the war on without a break, took Futa Toro from Jolof\'s farbas (c. 1512–1526), re-took Kingi and fixed his capital at Tumbere-Jiinde. '
           'By 1600 the Denianke took tribute from Jolof, Waalo, Gajaaga, Diarra, Saloum, Namandirou and later Cayor; the power of the satigi, approved by the batu '
           'Fuuta, became loose and nominal by the mid-17th century. The Char Bouba war, succession wars, and the Trarza Moors (backed by Morocco) and the French '
           'made and unmade satigis in the 18th century. Ends with the Torodbe revolution of Sulayman Bal (1776; the last satigi, Sule Bubu Gayssiri, held out in '
           'western Futa and the Denianke kept local autonomy, enwiki "Abdul Kader (almami)"). Evidence tier A (I4 v1.24): first contemporary record the Portuguese '
           'embassies and reports of the 1490s, within the first half (midpoint 1620).',
           note_zh=TAG[1] + '德尼扬凯家族萨蒂吉之富拉王国（葡萄牙记载称“大富洛”），以富塔金吉为始（S298 D3 a）：亚拉尔贝氏之西拉蒂吉滕盖拉约1464年为首领，受沃洛夫所逼，率众渡塞内加尔河'
           '入迪亚拉之地；1490年前已威胁马里通往卡布与班布克之路，葡萄牙人遣使与之交好。桑海于迪亚拉杀之（1512年，阿马尔·孔贾戈）；其子科利不间断续战，自沃洛夫诸法尔巴手中夺富塔托罗'
           '（约1512—1526年），复取金吉，定都通贝雷-金德。1600年前德尼扬凯已向沃洛夫、瓦洛、加贾加、迪亚拉、萨卢姆、纳曼迪鲁收贡，后及卡约尔；萨蒂吉须经巴图富塔认可，至17世纪中叶权力已'
           '松弛而近于名义。18世纪沙尔布巴战争、争位战争，以及得摩洛哥支持之特拉尔扎摩尔人与法国人废立萨蒂吉。苏莱曼·巴尔之托罗德革命（1776年）而止（末代萨蒂吉苏莱·布布·盖西里据西富塔'
           '抵抗，德尼扬凯保有地方自治，英文维基《阿卜杜勒·卡德尔（阿尔马米）》）。证据等级A（I4 v1.24）：最早同时代记载为1490年代葡萄牙使节与报告，在前半期内（中点1620年）。')

assert [(s['start'], s['end']) for s in d.spans(FTO)] == [('1776', '1859')]
d.set_span(FTO, 1, end=1890, start_precision=EX, end_precision=EX, certainty=PR, source=SRC[FTO],
           note_en=TAG[0] + 'The Torodbe almamyate of Futa Toro on the middle Senegal: after Sulayman Bal\'s revolution the electors chose Abdul Kader Kan almamy (1776); he '
           'defeated the Brakna and the Trarza (1786), made the French stop buying Muslim slaves and pay duties (1785), was captured at Bunxoy (1796) and killed at '
           'Gouriki by Bundu and Kaarta (1806). Power then lay with a council of electors and the chiefs of the central provinces, who made and unmade almamys from '
           'the Li, Waan, Kan and other lineages. Faidherbe\'s treaties of 1859 annexed Dimar and set Toro and Damga apart (Damga annexed 1860; frwiki); Central Futa '
           'kept its elected almamy, rose under Amadu Cerno Demba Li and fought the French columns of 1862–1863 until the peace of Moctar-Salam (20 March 1863). The '
           'almamys became nominal beside the strongmen, above all Abdul Bokar Kan of Bosseya, who recognised a French protectorate over his province (1877) but '
           'kept his own war and alliances; cholera killed a quarter of the people (1868). Ends with the French campaign of 1890 against the last autonomous states '
           '(D1 a: "State extinguished May 1890", WorldStatesmen; the protectorate of 1877 not acted on before the conquest, R3 a); Abdul Bokar Kan fled and was killed '
           'in Mauritania (4 August 1891); the French named an almamy in October 1890. Evidence tier A (I4 v1.24): French records of Saint-Louis throughout.',
           note_zh=TAG[1] + '塞内加尔河中游富塔托罗之托罗德阿尔马米国：苏莱曼·巴尔革命后选王者推阿卜杜勒·卡德尔·坎为阿尔马米（1776年）；其败布拉克纳与特拉尔扎（1786年），令法国人停购穆斯林奴隶'
           '并纳税（1785年），于本霍伊被俘（1796年），于古里基为本杜与卡尔塔所杀（1806年）。此后权力归选王者议事会与中部诸省首领，自利、瓦恩、坎等家族中废立阿尔马米。费代尔布1859年诸条约兼并'
           '迪马尔并分出托罗与当加（当加1860年并入；法文维基）；中富塔仍选立阿尔马米，于阿马杜·切尔诺·登巴·利领导下起事，与1862—1863年法军诸纵队交战，至莫克塔尔-萨拉姆和约（1863年3月20日）。'
           '阿尔马米于诸强人旁渐成名义，尤以博塞亚之阿卜杜勒·博卡尔·坎为甚，其1877年承认法国对其省之保护，然仍自行征战结盟；1868年霍乱死者四分之一。1890年法军讨伐最后诸自主国家而止（D1 a：'
           '“国家于1890年5月消亡”，WorldStatesmen；1877年保护条约于征服前未付诸实施，R3 a）；阿卜杜勒·博卡尔·坎出逃，于毛里塔尼亚被杀（1891年8月4日）；法国于1890年10月任命阿尔马米。'
           '证据等级A（I4 v1.24）：全程有圣路易法国记载。')

assert [(s['start'], s['end']) for s in d.spans(KAA)] == [('1537', '1867')]
d.set_span(KAA, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[KAA],
           note_en=TAG[0] + 'The Mandinka confederation of the mansaba of Kaabu between the Gambia, the Casamance and the Geba: a western province of Mali from the 13th '
           'century (by tradition founded by Tiramakhan Traoré), independent by tradition under Sama Koli in 1537 as Mali\'s power was cut off by Koli Tenguella; '
           'the mansaba was chosen in rotation from the Nyancho of the three major provinces (Jimara, Sama, Pachana) by matrilineal descent, and crowned in the '
           'sacred grove of Kansala; the member kingdoms were ruled by their own mansas (I5 v1.12, recorded). Its wars fed the Atlantic slave trade of the 17th and '
           '18th centuries. From the 1770s the Futa Jallon almamyate waged jihad on it, and Fula revolts grew within. Ends with the fall of Kansala to Futa Jallon '
           'and Alfa Molo (13–24 May 1867): Janke Waali fired the powder stores (Barry: the campaign "culminating in the famous battle of Kansala in 1867"); the '
           'member kingdoms of the Gambia went their own way and Fuladu rose in the south (recorded). Evidence tier A (I4 v1.24): first contemporary record '
           'Portuguese reports of the "Farim Cabo" in the 16th century (Almada, 1594).',
           note_zh=TAG[1] + '冈比亚河、卡萨芒斯河与盖巴河之间卡布曼萨巴之曼丁卡联邦：13世纪起为马里西部行省（传说由蒂拉马汗·特拉奥雷所建），马里势力为科利·滕盖拉阻断，传说1537年萨马·'
           '科利时独立；曼萨巴依母系自三大省（吉马拉、萨马、帕查纳）之尼扬乔人中轮流推选，于坎萨拉圣林加冕；诸成员王国各由其曼萨治理（I5 v1.12，已记录）。其战争为17—18世纪大西洋奴隶'
           '贸易提供奴隶。1770年代起富塔贾隆阿尔马米国对之发动圣战，境内富拉人叛乱日增。坎萨拉为富塔贾隆与阿尔法·莫洛攻陷（1867年5月13—24日）而止：詹克·瓦利引爆火药库（巴里：战役“以'
           '1867年著名之坎萨拉之战为顶点”）；冈比亚诸成员王国各自为政，南部兴起富拉杜（已记录）。证据等级A（I4 v1.24）：最早同时代记载为16世纪葡萄牙关于“卡布法林”之记载（阿尔马达，1594年）。')

assert [(s['start'], s['end']) for s in d.spans(TRA)] == [('1640', '1902')]
d.set_span(TRA, 1, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[TRA],
           note_en=TAG[0] + 'The Hassani emirate of the Trarza on the right bank of the lower Senegal, founded about 1640 by Ahmad ibn Daman amid the last wars between '
           'the Berber zawaya and the Banu Hassan; after the Char Bouba war (1673–1677) the warrior lineages ruled the zawaya, who paid the horma. With Moroccan '
           'backing under Ali Sandura the emirs raided and made kings in Waalo, Cayor, Jolof and Futa Toro, taxed the gum trade of Saint-Louis and played the British '
           'at Portendick against the French. Abdul Kader of Futa Toro defeated them (1786); the French crushed Muhammad al-Habib in 1825 over his marriage to the '
           'heiress of Waalo, and in the war of 1855–1858 Faidherbe forced Trarza and Brakna back behind the river; the treaties of 1858 named a French protectorate '
           '(Colonial Mauritania) but the emirate was left undisturbed for forty years, its emirs murdering one another in the struggle for the Chemama (R3 a: not '
           'acted on). Ends with Coppolani\'s "peaceful penetration": the French protectorate of 15 December 1902 (WorldStatesmen) and the occupation of Trarza '
           'that opened the conquest of Mauritania (REIM; R3 a). The emirs continued under French rule (to the present as a traditional office). Evidence tier A '
           '(I4 v1.24): French records of Saint-Louis from the 17th century.',
           note_zh=TAG[1] + '塞内加尔河下游右岸特拉尔扎之哈桑尼埃米尔国，约1640年艾哈迈德·伊本·达曼建于柏柏尔扎瓦亚与巴努哈桑最后之战中；沙尔布巴战争（1673—1677年）后武士家族统治纳霍尔马'
           '税之扎瓦亚。阿里·桑杜拉时得摩洛哥支持，诸埃米尔劫掠并废立瓦洛、卡约尔、沃洛夫与富塔托罗之君，征圣路易树胶贸易之税，以波滕迪克之英国人牵制法国人。富塔托罗之阿卜杜勒·卡德尔'
           '败之（1786年）；1825年因穆罕默德·哈比卜娶瓦洛女继承人，法国击溃之；1855—1858年战争中费代尔布迫特拉尔扎与布拉克纳退守河北；1858年条约称法国保护（《殖民地毛里塔尼亚》），然四十年'
           '间埃米尔国未受干预，诸埃米尔为争谢马马相互残杀（R3 a：未付诸实施）。科波拉尼之“和平渗透”而止：1902年12月15日法国保护（WorldStatesmen）及占领特拉尔扎，开毛里塔尼亚征服之端'
           '（REIM；R3 a）。埃米尔在法国统治下延续（至今为传统职位）。证据等级A（I4 v1.24）：17世纪起有圣路易法国记载。')

# --- new polities: the Kingdom of Bundu (D2 a) and the Emirate of Brakna
BUN_SRC = ';'.join((W, SV, FW, WSN, IS))
BRA_SRC = ';'.join((W, SV, WM, IS))
BUN = d.add_polity(
    fields=dict(name_en='Kingdom of Bundu', name_zh='本杜王国', region_id='reg.west_africa', present_day_codes='SEN', founder_en='Malick Sy', founder_zh='马利克·西',
                evidence_tier='A', enwiki='Bundu (state)', wikidata='Q892272'),
    spans=[dict(start=1690, end=1858, start_precision=CI, end_precision=EX, certainty=PR, source=BUN_SRC,
                note_en=TAG[0] + 'The Fula Muslim state of the Sisibe between the Falémé and the upper Gambia (S297 C056): the Torodbe cleric Malick Sy, from near Podor, '
                'was given a village and then the thinly peopled land of Bundu by the tunka of Gajaaga (c. 1690) and made it a refuge under Islamic law; killed by '
                'Gajaaga (1699), he was followed by his son Bubu Malick, under whom Bundu was the strongest state of the upper Senegal (1716). An interregnum after '
                'his death was ended by Maka Jiba (1731–1735); his son Amadi Gai took the title almamy (1764). The Koussan and Bulibani branches contested the '
                'succession; the French built Bakel (1820) and Senudebou (1845). Saada Amadi\'s death (1851) brought civil war and al-Hajj Umar\'s takeover. Ends '
                'when Bokar Saada, who had claimed the almamyship with French support (1855), won real control with French arms after Umar\'s defeat at Médine '
                '(1857) and Bundu "came definitively under French control" (1858, EB 1911; D2 a, R3 a: the protecting power installed its ruler). Bokar Saada '
                'ruled as a French ally to 1885 (Gomez: "undisputed sovereign"); Mahmadu Lamine drove out the Sisibe (1886), the French restored them and chose the '
                'almamys from 1887; the last died in 1902 and Bundu was incorporated into the colony of Senegal (4 February 1905). Evidence tier A (I4 v1.24): '
                'French and English records from the 1690s.',
                note_zh=TAG[1] + '法莱梅河与冈比亚河上游之间西西贝氏之富拉穆斯林国家（S297 C056）：来自波多尔附近之托罗德学者马利克·西，获加贾加通卡先赐一村、后赐人烟稀少之本杜之地'
                '（约1690年），立为伊斯兰法之避难所；其为加贾加所杀（1699年）后，子布布·马利克继之，时本杜为塞内加尔河上游最强之国（1716年）。其死后之空位由马卡·吉巴结束（1731—1735年）；'
                '其子阿马迪·盖称阿尔马米（1764年）。库桑与布利巴尼两支争位；法国建巴克尔（1820年）与塞努德布（1845年）。萨达·阿马迪死（1851年）后内战，哈只乌马尔夺权。博卡尔·萨达曾借法国'
                '支持称阿尔马米（1855年），乌马尔败于梅迪纳（1857年）后方凭法国兵力掌实权，本杜“终归法国控制”（1858年，1911年不列颠百科；D2 a，R3 a：保护国扶立其君）而止。博卡尔·萨达作为'
                '法国盟友统治至1885年（戈麦斯：“无可争议之君主”）；马赫马杜·拉明逐西西贝氏（1886年），法国复之并自1887年起选定阿尔马米；末代卒于1902年，本杜并入塞内加尔殖民地（1905年2月4日）。'
                '证据等级A（I4 v1.24）：1690年代起有法英记载。')],
    phases=[P(1690, 1731, 'Malick Sy and Bubu Malick', '马利克·西与布布·马利克',
              'From Malick Sy\'s grant from Gajaaga (c. 1690): the refuge under Islamic law, Malick Sy killed by Gajaaga (1699), Bubu Malick\'s conquests, the '
              'interregnum after his death, until Maka Jiba (1731).',
              '自马利克·西获加贾加赐地（约1690年）起：伊斯兰法之避难所，马利克·西为加贾加所杀（1699年），布布·马利克之征服，其死后之空位，至马卡·吉巴（1731年）止。'),
            P(1731, 1764, 'Maka Jiba', '马卡·吉巴',
              'From Maka Jiba\'s restoration (1731): central authority rebuilt, the Moroccan and Moorish slave raids, until his death (1764).',
              '自马卡·吉巴重建（1731年）起：中央权力恢复，摩洛哥与摩尔人之掠奴，至其去世（1764年）止。'),
            P(1764, 1819, 'The first almamys', '早期诸阿尔马米',
              'From Amadi Gai\'s accession and the almamy title (1764): sharia law, the Bulibani and Koussan branches, Houghton and Park, Gouriki (1806), until Amadi '
              'Aissata\'s death (1819).',
              '自阿马迪·盖即位并称阿尔马米（1764年）起：沙里亚法，布利巴尼与库桑两支，霍顿与帕克，古里基之战（1806年），至阿马迪·艾萨塔去世（1819年）止。'),
            P(1819, 1851, 'Bundu and the French forts', '本杜与法国诸堡',
              'From Muusa Yero Malick (1819): the French at Bakel (1820) and Senudebou (1845), Saada Amadi\'s alliances against Kaarta, until his death (1851).',
              '自穆萨·耶罗·马利克（1819年）起：法国人至巴克尔（1820年）与塞努德布（1845年），萨达·阿马迪联合抗卡尔塔，至其去世（1851年）止。'),
            P(1851, 1858, 'Civil war, Umar and Bokar Saada', '内战、乌马尔与博卡尔·萨达',
              'From Saada Amadi\'s death (1851): the civil war of 1853–1854, al-Hajj Umar\'s takeover and the emigration east, Bokar Saada\'s claim with French support, '
              'until the French settlement (1858).',
              '自萨达·阿马迪去世（1851年）起：1853—1854年内战，哈只乌马尔夺权与东迁，博卡尔·萨达借法国支持争位，至法国之安排（1858年）止。',
              short=('the civil war and the Umarian years ended by the French installation of Bokar Saada', '以法国扶立博卡尔·萨达告终之内战与乌马尔时期'))],
    ratings={}, source=BUN_SRC, reason_en='S297 C056 add: the Kingdom of Bundu (D2 a, to 1858)')
BRA = d.add_polity(
    fields=dict(name_en='Emirate of Brakna', name_zh='布拉克纳埃米尔国', region_id='reg.west_africa', present_day_codes='MRT', founder_en='Naghmash ibn Amhammad',
                founder_zh='纳格马什·伊本·阿姆哈迈德', evidence_tier='A', enwiki='Emirate of Brakna', wikidata='Q12182516'),
    spans=[dict(start=1674, end=1903, start_precision=CI, end_precision=EX, certainty=DI, source=BRA_SRC,
                note_en=TAG[0] + 'The Hassani emirate of the Awlad Abdallah (the Brakna) on the right bank of the middle Senegal, east of Trarza (S297 C052): Naghmash ibn '
                'Amhammad took independence from the other Banu Hassan about 1674 (enwiki; Nurmash c. 1650 in WorldStatesmen), and his cousin Bakkar fought in the '
                'Char Bouba war, which left the Brakna and Trarza masters of the gum trade. The Brakna invaded Trarza (1719), drove the Awlad Mbarek to the Hodh and '
                'besieged the Idaw Ish in Tagant; the Awlad al-Sayyid (Siyad) took the emirate about 1766 and allied with Abdul Kader\'s revolution in Futa Toro. '
                'Allied with Trarza against Faidherbe (1855–1858), Brakna accepted the treaties of 1858 naming a French protectorate, not acted on (R3 a). Ends when '
                'Emir Ahmad wuld Sidi Ali signed a treaty accepting a French protectorate with a resident over its political, security and customs affairs '
                '(December 1903; R3 a); the French de-recognised the emir\'s authority on 18 October 1904 and restored it nominally in 1912 (WorldStatesmen). '
                'Evidence tier A (I4 v1.24): French records of Saint-Louis from the 17th century.',
                note_zh=TAG[1] + '塞内加尔河中游右岸、特拉尔扎以东之阿瓦拉德阿卜杜拉（布拉克纳）哈桑尼埃米尔国（S297 C052）：纳格马什·伊本·阿姆哈迈德约1674年脱离其余巴努哈桑而自立（英文'
                '维基；WorldStatesmen作纳尔马什约1650年），其堂兄弟巴卡尔参与沙尔布巴战争，战后布拉克纳与特拉尔扎掌控树胶贸易。布拉克纳侵特拉尔扎（1719年），逐阿瓦拉德姆巴雷克至胡德，围伊道'
                '伊什于塔甘特；约1766年阿瓦拉德赛义德（西亚德）得埃米尔位，与富塔托罗阿卜杜勒·卡德尔之革命结盟。与特拉尔扎联合抗费代尔布（1855—1858年），接受1858年称法国保护之条约，然未'
                '付诸实施（R3 a）。埃米尔艾哈迈德·瓦尔德·西迪·阿里签约接受法国保护并设驻扎官掌其政治、治安与关税（1903年12月；R3 a）而止；法国于1904年10月18日取消埃米尔之权，1912年名义恢复'
                '（WorldStatesmen）。证据等级A（I4 v1.24）：17世纪起有圣路易法国记载。')],
    phases=[P(1674, 1728, 'Naghmash and the founding of the emirate', '纳格马什与埃米尔国之建立',
              'From the independence of the Awlad Abdallah (c. 1674): Naghmash and Bakkar, the Char Bouba war, the alliance with Morocco, the invasion of Trarza '
              '(1719), until Ahmad ibn Haybah (1728).',
              '自阿瓦拉德阿卜杜拉自立（约1674年）起：纳格马什与巴卡尔，沙尔布巴战争，与摩洛哥结盟，侵特拉尔扎（1719年），至艾哈迈德·伊本·海巴（1728年）止。'),
            P(1728, 1766, 'Ahmad ibn Haybah', '艾哈迈德·伊本·海巴',
              'From Ahmad ibn Haybah (1728): the Awlad Mbarek driven to the Hodh, the siege of the Idaw Ish in Tagant, until the Awlad al-Sayyid took the emirate (1766).',
              '自艾哈迈德·伊本·海巴（1728年）起：逐阿瓦拉德姆巴雷克至胡德，围伊道伊什于塔甘特，至阿瓦拉德赛义德得埃米尔位（1766年）止。'),
            P(1766, 1858, 'The Awlad al-Sayyid', '阿瓦拉德赛义德',
              'From Muhammad wuld Mukhtar (1766): the alliance with Abdul Kader of Futa Toro, the long reign of Ahmad wuld Sidi Ali I, the divided emirate of the 1840s, '
              'the war with Faidherbe, until the treaty of 1858.',
              '自穆罕默德·瓦尔德·穆赫塔尔（1766年）起：与富塔托罗阿卜杜勒·卡德尔结盟，艾哈迈德·瓦尔德·西迪·阿里一世之久治，1840年代之分裂，与费代尔布之战，至1858年条约止。'),
            P(1858, 1903, 'Sidi Ali wuld Ahmad to Coppolani', '自西迪·阿里·瓦尔德·艾哈迈德至科波拉尼',
              'From Sidi Ali wuld Ahmad (December 1858): the gum trade under the 1858 rebate, wars over the Chemama, until the protectorate treaty with a French '
              'resident (December 1903).',
              '自西迪·阿里·瓦尔德·艾哈迈德（1858年12月）起：1858年回扣制下之树胶贸易，争夺谢马马之战，至设法国驻扎官之保护条约（1903年12月）止。')],
    ratings={}, source=BRA_SRC, reason_en='S297 C052 add: the Emirate of Brakna (to 1903)')
for p_ in (BUN, BRA):
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
SRC[BUN], SRC[BRA] = BUN_SRC, BRA_SRC
ALL = (GFU, FTO, KAA, TRA, BUN, BRA)

# relations (the legacy P00769 succeeded_by P00894, 1776, is kept)
d.add_relation(KAA, MAL, 'split_from', start='1537', certainty=DI, source=SRC[KAA], note_en='Independence of the western province by tradition',
               note_zh='依传说西部行省独立')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[GFU] = d.rephase(GFU, [
    P(1464, 1512, 'Tenguella\'s Futa Kingi', '滕盖拉之富塔金吉',
      'From Tenguella\'s chieftaincy and migration (c. 1464): Futa Kingi in the lands of Diarra, the war with Mali and the Portuguese embassies, Koli in Futa Jallon, '
      'until Tenguella\'s death at the hands of Songhai (1512).',
      '自滕盖拉为首领并迁徙（约1464年）起：迪亚拉之地之富塔金吉，与马里之战及葡萄牙使节，科利在富塔贾隆，至滕盖拉为桑海所杀（1512年）止。'),
    P(1512, 1603, 'Koli Tenguella and the Denianke conquests', '科利·滕盖拉与德尼扬凯之征服',
      'From Koli\'s accession (1512): the conquest of Futa Toro from Jolof\'s farbas, Kingi re-taken, Tumbere-Jiinde, Labba and Samba Laamu, tribute from Jolof, '
      'Waalo, Gajaaga and Saloum, until Sawa Laamu (1603).',
      '自科利即位（1512年）起：自沃洛夫诸法尔巴夺富塔托罗，复取金吉，通贝雷-金德，拉巴与桑巴·拉姆，向沃洛夫、瓦洛、加贾加与萨卢姆收贡，至萨瓦·拉姆（1603年）止。'),
    P(1603, 1669, 'Sawa Laamu and his son', '萨瓦·拉姆父子',
      'From Sawa Laamu (1603): Cayor among the tributaries, control of the Senegal mouth and the caravan routes, the satigi\'s hold loosening, until Siré Saawa Laamu '
      '(1669).', '自萨瓦·拉姆（1603年）起：卡约尔列为纳贡国，控制塞内加尔河口与商路，萨蒂吉之控制渐松，至西雷·萨瓦·拉姆（1669年）止。'),
    P(1669, 1724, 'Char Bouba and the succession wars', '沙尔布巴与争位战争',
      'From Siré Saawa Laamu (1669): the Char Bouba war and the Torodbe, the Denianke civil war, the Moroccan Ormans and the Trarza on the north bank, satigis in '
      'quick succession, until Samba Gelaajo Jeegi (1724).',
      '自西雷·萨瓦·拉姆（1669年）起：沙尔布巴战争与托罗德人，德尼扬凯内战，摩洛哥奥尔曼军与北岸之特拉尔扎，萨蒂吉更迭频繁，至桑巴·格拉乔·杰吉（1724年）止。'),
    P(1724, 1776, 'Under the Moors and the French', '摩尔人与法国人掌控下',
      'From Samba Gelaajo Jeegi (1724): satigis made by the Trarza and Saint-Louis, Moorish raids on the farmers, Sule Njaay, the Torodbe jihad from 1769, until '
      'the revolution (1776).',
      '自桑巴·格拉乔·杰吉（1724年）起：萨蒂吉由特拉尔扎与圣路易废立，摩尔人劫掠农民，苏莱·恩贾伊，1769年起托罗德圣战，至革命（1776年）止。')], source=SRC[GFU])
PH[FTO] = d.rephase(FTO, [
    P(1776, 1806, 'Abdul Kader Kan', '阿卜杜勒·卡德尔·坎',
      'From Abdul Kader\'s installation (1776): mosques and clerical administration, the victories over the Brakna and Trarza, the treaty with the French (1785), '
      'Bunxoy (1796), until his death at Gouriki (1806).',
      '自阿卜杜勒·卡德尔就任（1776年）起：清真寺与学者治理，胜布拉克纳与特拉尔扎，与法国订约（1785年），本霍伊之战（1796年），至其死于古里基（1806年）止。'),
    P(1806, 1859, 'The almamys of the electors', '选王者之阿尔马米',
      'From Muxtar Talla (1806): almamys made and unmade by the electors of the central provinces, Yusuf Sire Li and Mamadu Biran Waan many times, Hamme Ba\'s revolt '
      '(1828), al-Hajj Umar\'s recruitment, until Faidherbe\'s annexations (1859).',
      '自穆赫塔尔·塔拉（1806年）起：阿尔马米由中部诸省选王者废立，优素福·西雷·利与马马杜·比兰·瓦恩屡次在位，哈梅·巴之乱（1828年），哈只乌马尔之征募，至费代尔布兼并（1859年）止。'),
    P(1859, 1863, 'The annexations and the war with the French', '兼并与对法战争',
      'From Faidherbe\'s treaties (1859): Dimar annexed, Toro and Damga detached, Central Futa\'s revolt of 1862 and the French columns, until the peace of '
      'Moctar-Salam (20 March 1863).',
      '自费代尔布诸条约（1859年）起：迪马尔被兼并，托罗与当加分出，1862年中富塔起事与法军诸纵队，至莫克塔尔-萨拉姆和约（1863年3月20日）止。',
      short=('the annexations and the war they provoked, ended by the peace of Moctar-Salam', '兼并及其引发之战争，以莫克塔尔-萨拉姆和约告终')),
    P(1863, 1877, 'Abdul Bokar Kan and the reformers', '阿卜杜勒·博卡尔·坎与改革者',
      'From the peace of 1863: almamys chosen between long interregnums, Abdul Bokar Kan\'s rise in Bosseya, the cholera of 1868 and Shaikh Amadou Ba\'s movement, '
      'until the protectorate over Bosseya (1877).',
      '自1863年和约起：长期空位间选立阿尔马米，阿卜杜勒·博卡尔·坎于博塞亚崛起，1868年霍乱与谢赫阿马杜·巴之运动，至博塞亚保护（1877年）止。'),
    P(1877, 1890, 'The last almamys', '末代诸阿尔马米',
      'From the protectorate over Bosseya (1877): Abdul Bokar\'s wars and alliances with the Moors, the telegraph through Futa, almamys rarely chosen, until the '
      'French campaign (1890).',
      '自博塞亚保护（1877年）起：阿卜杜勒·博卡尔之征战及与摩尔人结盟，电报线穿越富塔，阿尔马米罕有选立，至法军讨伐（1890年）止。')], source=SRC[FTO])
PH[KAA] = d.rephase(KAA, [
    P(1537, 1776, 'The mansaba of Kansala', '坎萨拉之曼萨巴',
      'From the independence by tradition (1537): the confederation of the Nyancho, the Portuguese trade on the Gambia and Geba, the slave wars, until the jihad of '
      'the Futa Jallon almamyate (1776).',
      '自传说之独立（1537年）起：尼扬乔人之联邦，冈比亚河与盖巴河上之葡萄牙贸易，掠奴战争，至富塔贾隆阿尔马米国发动圣战（1776年）止。',
      long_=('the mansabas are not dated and no datable turning point is known before the jihad', '诸曼萨巴无年代，圣战之前无可定之转折')),
    P(1776, 1851, 'The jihad of Futa Jallon', '富塔贾隆之圣战',
      'From the Torodbe jihad of Futa Jallon (1776): the Fula of Kaabu oppressed as a fifth column, the end of the slave trade and heavier taxes, until the battle '
      'of Berekolong (1851).',
      '自富塔贾隆托罗德圣战（1776年）起：卡布富拉人被视为内应而受压，奴隶贸易终止与赋税加重，至贝雷科隆之战（1851年）止。'),
    P(1851, 1867, 'Berekolong to Kansala', '自贝雷科隆至坎萨拉',
      'From the battle of Berekolong (1851): Alfa Molo\'s Fula revolt in Firdu, the alliance with Futa Jallon, until the fall of Kansala (1867).',
      '自贝雷科隆之战（1851年）起：阿尔法·莫洛于菲尔杜发动富拉起义，与富塔贾隆结盟，至坎萨拉陷落（1867年）止。')], source=SRC[KAA])
PH[TRA] = d.rephase(TRA, [
    P(1640, 1703, 'Ahmad ibn Daman and Addi I', '艾哈迈德·伊本·达曼与阿迪一世',
      'From the founding (c. 1640): the wars of the Banu Hassan and the zawaya, the Char Bouba war (1673–1677), the horma, until Ali Sandura (1703).',
      '自建国（约1640年）起：巴努哈桑与扎瓦亚之战，沙尔布巴战争（1673—1677年），霍尔马税，至阿里·桑杜拉（1703年）止。'),
    P(1703, 1786, 'Ali Sandura and the Moroccan alliance', '阿里·桑杜拉与摩洛哥之盟',
      'From Ali Sandura (1703): Moroccan backing, the Brakna invasion (1719), the gum trade and the coutume of Saint-Louis, kings made in Waalo and Futa Toro, until '
      'the defeat by Abdul Kader (1786).',
      '自阿里·桑杜拉（1703年）起：摩洛哥支持，布拉克纳入侵（1719年），树胶贸易与圣路易之库图姆，于瓦洛与富塔托罗废立君主，至败于阿卜杜勒·卡德尔（1786年）止。'),
    P(1786, 1825, 'Addi II and the Umars', '阿迪二世与两乌马尔',
      'From Addi II (1786): the defeat by Futa Toro, the end of the slave trade and the rise of gum exports, Umar wuld Mukhtar\'s long reign, until the war with the '
      'French (1825).', '自阿迪二世（1786年）起：败于富塔托罗，奴隶贸易终止与树胶出口兴起，乌马尔·瓦尔德·穆赫塔尔之久治，至对法战争（1825年）止。'),
    P(1825, 1860, 'Muhammad al-Habib and the French wars', '穆罕默德·哈比卜与对法战争',
      'From the Franco-Trarzan war of 1825: Muhammad al-Habib\'s marriage to the heiress of Waalo (1833), Portendick, Jubuldu and the war of 1855–1858, the '
      'treaty of 1858, until his death (1860).',
      '自1825年法特战争起：穆罕默德·哈比卜娶瓦洛女继承人（1833年），波滕迪克，朱布尔杜之战与1855—1858年战争，1858年条约，至其去世（1860年）止。'),
    P(1860, 1902, 'The Chemama wars and Coppolani', '谢马马之战与科波拉尼',
      'From Sidi Mubayrika (1860): emirs murdered in succession, wars with Brakna over the Chemama, the arms trade of Saint-Louis, until Coppolani\'s protectorate '
      '(1902).', '自西迪·穆巴伊里卡（1860年）起：诸埃米尔相继被杀，与布拉克纳争谢马马，圣路易军火贸易，至科波拉尼之保护（1902年）止。')], source=SRC[TRA])

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CI, ep=CI, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'

# --- Great Fulo: 30 legacy rows (enwiki "Empire of Great Fulo" § List of Rulers, after Kane 2004); WorldStatesmen from c. 1640 (a different 18th-century
#     chronology, in the notes); Tenguella added (S298 D3 a)
GL, GLZ = 'enwiki', '英文维基'
add(GFU, 'Tenguella', '滕盖拉', 1464, 1512, DI, f'{GL} "Tenguella": chief of the Fula about 1464, founder of Futa Kingi, killed by Songhai in Diarra (1512); "Great Fulo" '
    'in the Portuguese records (S298 D3 a)', f'{GLZ}《滕盖拉》：约1464年为富拉首领，建富塔金吉，1512年于迪亚拉为桑海所杀；葡萄牙记载称“大富洛”（S298 D3 a）', 'title.satigi', ep=EX,
    alt_name_en='Tenguella Ba', alt_name_zh='滕盖拉·巴')
GF_ROWS = [
    ('R015040', 1512, 1537, CI, EX, PR, '; killed in a war against Bussa (1537); Tekrur: firm control 1526', '；与布萨交战时阵亡（1537年）；《塔克鲁尔》：1526年方稳固控制'),
    ('R015041', 1537, 1565, EX, EX, PR, '; Koli\'s brother', '；科利之弟'), ('R015042', 1565, 1567, EX, EX, PR, ' (Samba Laamu)', '（桑巴·拉姆）'),
    ('R015043', 1567, 1571, EX, EX, PR, '', ''), ('R015044', 1571, 1581, EX, EX, PR, '', ''), ('R015045', 1581, 1591, EX, EX, PR, ' (Yéro Jam)', '（耶罗·贾姆）'),
    ('R015046', 1591, 1602, EX, EX, PR, '', ''), ('R015047', 1603, 1640, EX, EX, PR, '; the satigi of the apex in enwiki', '；英文维基所称之极盛期萨蒂吉'),
    ('R015048', 1640, 1669, EX, EX, PR, f'; {WW} "Bokar Tabakali" c. 1640 – c. 1669', f'；{WWZ}作“博卡尔·塔巴卡利”约1640—约1669年'),
    ('R015049', 1669, 1702, EX, EX, PR, f'; the satigi of the Char Bouba war; {WW} "Sire Tabakali" c. 1669 – c. 1702', f'；沙尔布巴战争时之萨蒂吉；{WWZ}作“西雷·塔巴卡利”约1669—约1702年'),
    ('R015050', 1702, 1707, EX, EX, PR, f'; {WW} "Samba Bohi" c. 1702 – c. 1707', f'；{WWZ}作“桑巴·博希”约1702—约1707年'),
    ('R015051', 1707, 1709, EX, EX, PR, f'; {WW} "Samba Dundu" c. 1707 – c. 1709', f'；{WWZ}作“桑巴·敦杜”约1707—约1709年'),
    ('R015052', 1709, 1710, EX, EX, PR, f', first reign; {WW} c. 1709 – c. 1710', f'，第一次；{WWZ}作约1709—约1710年'),
    ('R015053', 1710, 1718, EX, EX, PR, f'; {WW} c. 1710 – c. 1718', f'；{WWZ}作约1710—约1718年'),
    ('R015054', 1718, 1723, EX, EX, DI, f', second reign; {WW} c. 1718 – c. 1721 and c. 1722 – c. 1723', f'，第二次；{WWZ}作约1718—约1721年与约1722—约1723年'),
    ('R015055', 1721, 1721, EX, EX, DI, f', first reign, inside Bubakar Sïré\'s second; {WW} c. 1721 – c. 1722', f'，第一次，在布巴卡尔·西雷第二次在位期间；{WWZ}作约1721—约1722年'),
    ('R015056', 1723, 1724, EX, EX, DI, f', second reign; {WW} c. 1723 – c. 1724', f'，第二次；{WWZ}作约1723—约1724年'),
    ('R015057', 1724, 1725, EX, EX, DI, f'; {WW} "Samba Sire Samba Lamu" c. 1724', f'；{WWZ}作“桑巴·西雷·桑巴·拉姆”约1724年'),
    ('R015058', 1724, 1730, EX, EX, DI, f', first reign; the ceddo war chief backed by the Trarza and the French, driven out in 1731 (enwiki); {WW} c. 1725 – c. 1726',
     f'，第一次；得特拉尔扎与法国支持之切多战将，1731年被逐（英文维基）；{WWZ}作约1725—约1726年'),
    ('R015059', 1730, 1733, EX, EX, DI, f', third reign; {WW} c. 1724 – c. 1725', f'，第三次；{WWZ}作约1724—约1725年'),
    ('R015060', 1731, 1732, EX, EX, DI, f', second reign, beside Bubu Musa; {WW} c. 1738 – c. 1741', f'，第二次，与布布·穆萨并立；{WWZ}作约1738—约1741年'),
    ('R015061', 1732, 1740, EX, EX, DI, f', first reign; {WW} c. 1726 – c. 1738', f'，第一次；{WWZ}作约1726—约1738年'),
    ('R015062', 1740, 1742, EX, EX, DI, ', third reign', '，第三次'),
    ('R015063', 1742, 1745, EX, EX, DI, f', second reign; {WW} c. 1741 – c. 1743', f'，第二次；{WWZ}作约1741—约1743年'),
    ('R015064', 1745, 1747, EX, EX, DI, f', first reign; {WW} "Sule Naji" c. 1743 – c. 1747', f'，第一次；{WWZ}作“苏莱·纳吉”约1743—约1747年'),
    ('R015065', 1747, 1749, EX, EX, PR, f'; {WW} c. 1747 – c. 1749', f'；{WWZ}作约1747—约1749年'),
    ('R015066', 1749, 1751, EX, EX, DI, f', second reign; {WW} c. 1749 – c. 1752', f'，第二次；{WWZ}作约1749—约1752年'),
    ('R015067', 1751, 1753, EX, EX, DI, f'; {WW} "Jaje Ule" c. 1752', f'；{WWZ}作“贾杰·乌莱”约1752年'),
    ('R015068', 1753, 1775, EX, EX, DI, f', third reign; {WW} c. 1752 – c. 1765, then Samba Bohi Konko (c. 1765–1772), Bokar Sule and Makhan Uru (1772), not entered',
     f'，第三次；{WWZ}作约1752—约1765年，其后为桑巴·博希·孔科（约1765—1772年）、博卡尔·苏莱与马坎·乌鲁（1772年），未录入'),
    ('R015069', 1775, 1776, EX, EX, PR, f'; enwiki 1775 – c. 1778: he held out in western Futa after the revolution and died by accident (enwiki "Abdul Kader (almami)"); {WW} "Sule Budu" 1772–1776',
     f'；英文维基作1775—约1778年：革命后据西富塔抵抗，意外身亡（英文维基《阿卜杜勒·卡德尔（阿尔马米）》）；{WWZ}作“苏莱·布杜”1772—1776年')]
for rid, s, e, sp, ep, cert, nen, nzh in GF_ROWS:
    chk(GFU, rid, s, e, cert, f'{GL} {s}–{e}{nen}', f'{GLZ}作{s}—{e}年{nzh}', 'title.satigi', sp=sp, ep=ep)

# --- Futa Toro: 60 legacy rows = WorldStatesmen (after Robinson) to 1859; enwiki confirms Abdul Kader 1776–1806 ("Abdul Kader (almami)"); D1 a: 24 added to 1890
def ft(rid, s, e, ws, wsz, cert=PR, sp=EX, ep=EX, role=None, **f):
    if role:
        f['role'] = role
    chk(FTO, rid, s, e, cert, f'{WW} {ws}', f'{WWZ}作{wsz}', 'title.almami', sp=sp, ep=ep, **f)
ft('R016489', 1776, 1796, '1776 – Jun/Jul 1806, interrupted by his captivity in Cayor after Bunxoy (1796); enwiki "Abdul Kader (almami)": inaugurated 1776, killed 26 April 1806',
   '1776年—1806年6/7月，因本霍伊之战后被囚卡约尔而中断（1796年）；英文维基《阿卜杜勒·卡德尔（阿尔马米）》：1776年就任，1806年4月26日被杀', cert=C)
ft('R016490', 1796, 1796, '1796 (a few months), first reign, elected during Abdul Kader\'s imprisonment in Cayor', '1796年（数月），第一次，阿卜杜勒·卡德尔被囚卡约尔期间选立')
ft('R016491', 1796, 1806, 'to Jun/Jul 1806; killed at Gouriki (enwiki)', '至1806年6/7月；死于古里基（英文维基）', cert=C)
FT_ROWS = [
    ('R016492', 1806, 1807, 'Jun/Jul 1806 – Apr/May 1807', '1806年6/7月—1807年4/5月'), ('R016493', 1807, 1808, 'Apr/May 1807 – 1808, second reign', '1807年4/5月—1808年，第二次'),
    ('R016494', 1808, 1810, '1808–1810, first reign', '1808—1810年，第一次'), ('R016495', 1810, 1812, '1810–1812; interregnum 1812 – March 1813', '1810—1812年；1812年—1813年3月空位'),
    ('R016496', 1813, 1814, 'March 1813 – 1814, second reign', '1813年3月—1814年，第二次'), ('R016497', 1815, 1816, '1815–1816', '1815—1816年'),
    ('R016498', 1816, 1816, '1816, third reign', '1816年，第三次'), ('R016499', 1816, 1817, '1816–1817, first reign', '1816—1817年，第一次'),
    ('R016500', 1817, 1817, 'February 1817 (months), fourth reign', '1817年2月（数月），第四次'), ('R016501', 1817, 1817, '1817 (a few months), first reign', '1817年（数月），第一次'),
    ('R016502', 1817, 1817, '1817', '1817年'), ('R016503', 1817, 1819, '1817–1819, fifth reign; interregnum 1819', '1817—1819年，第五次；1819年空位'),
    ('R016504', 1819, 1821, 'September 1819 – July 1821, second reign', '1819年9月—1821年7月，第二次'), ('R016505', 1821, 1822, 'July 1821 – July 1822, sixth reign', '1821年7月—1822年7月，第六次'),
    ('R016506', 1822, 1823, 'July 1822 – 8 February 1823; interregnum to August 1823', '1822年7月—1823年2月8日；空位至1823年8月'),
    ('R016507', 1823, 1825, 'August 1823 – 1825, seventh reign', '1823年8月—1825年，第七次'), ('R016508', 1825, 1826, '1825–1826', '1825—1826年'),
    ('R016509', 1826, 1826, '1826, eighth reign', '1826年，第八次'), ('R016510', 1826, 1827, '1826–1827; interregnum 1827', '1826—1827年；1827年空位'),
    ('R016511', 1827, 1827, '1827, ninth reign', '1827年，第九次'), ('R016512', 1827, 1829, '1827–1829', '1827—1829年'),
    ('R016513', 1829, 1831, '1829–1831, tenth reign; interregnum of several months 1831', '1829—1831年，第十次；1831年空位数月'),
    ('R016514', 1831, 1832, '1831–1832, third reign', '1831—1832年，第三次'), ('R016515', 1832, 1832, '1832', '1832年'),
    ('R016516', 1832, 1833, '1832–1833, first reign', '1832—1833年，第一次'), ('R016517', 1833, 1833, '1833, second reign', '1833年，第二次'),
    ('R016518', 1833, 1833, '1833, eleventh reign', '1833年，第十一次'), ('R016519', 1833, 1833, '1833, fourth reign', '1833年，第四次'),
    ('R016520', 1833, 1834, '1833–1834, twelfth reign', '1833—1834年，第十二次'), ('R016521', 1834, 1835, '1834–1835, fifth reign', '1834—1835年，第五次'),
    ('R016522', 1835, 1835, '1835, thirteenth reign', '1835年，第十三次'), ('R016523', 1835, 1836, '1835–1836, sixth reign; interregnum to November 1836', '1835—1836年，第六次；空位至1836年11月'),
    ('R016524', 1836, 1837, 'November 1836 – September 1837, first reign', '1836年11月—1837年9月，第一次'),
    ('R016525', 1837, 1838, 'September 1837 – October 1838, second reign', '1837年9月—1838年10月，第二次'),
    ('R016526', 1838, 1841, 'October 1838 – May 1841, second reign; interregnum May–June 1841', '1838年10月—1841年5月，第二次；1841年5—6月空位'),
    ('R016527', 1841, 1843, 'July 1841 – August 1843, first reign', '1841年7月—1843年8月，第一次'), ('R016528', 1843, 1843, 'August – October 1843', '1843年8—10月'),
    ('R016529', 1843, 1843, 'October – December 1843, second reign; interregnum to February 1844', '1843年10—12月，第二次；空位至1844年2月'),
    ('R016530', 1844, 1844, 'February – June 1844, third reign', '1844年2—6月，第三次'),
    ('R016531', 1844, 1846, 'June 1844 – February/March 1846, third reign; interregnum to 1847', '1844年6月—1846年2/3月，第三次；空位至1847年'),
    ('R016532', 1847, 1847, '1847, fourth reign', '1847年，第四次'), ('R016533', 1847, 1847, '1847 – December 1847, fourth reign; interregnum to February 1848', '1847年—1847年12月，第四次；空位至1848年2月'),
    ('R016534', 1848, 1848, 'February – May 1848, fifth reign; interregnum May–July 1848', '1848年2—5月，第五次；1848年5—7月空位'),
    ('R016535', 1848, 1848, 'July – October 1848, first reign; interregnum to January 1849', '1848年7—10月，第一次；空位至1849年1月'),
    ('R016536', 1849, 1850, 'January 1849 – September 1850, sixth reign', '1849年1月—1850年9月，第六次'),
    ('R016537', 1850, 1851, 'September 1850 – 11 January 1851 (died); interregnum to March 1851', '1850年9月—1851年1月11日（卒）；空位至1851年3月'),
    ('R016538', 1851, 1851, 'March – October 1851, second reign', '1851年3—10月，第二次'), ('R016539', 1851, 1852, 'October 1851 – October 1852, seventh reign', '1851年10月—1852年10月，第七次'),
    ('R016540', 1852, 1853, 'October 1852 – June 1853, first reign', '1852年10月—1853年6月，第一次'), ('R016541', 1853, 1854, 'June 1853 – April 1854, first reign', '1853年6月—1854年4月，第一次'),
    ('R016542', 1854, 1856, 'May 1854 – March 1856, eighth reign', '1854年5月—1856年3月，第八次'), ('R016543', 1856, 1856, 'April – August 1856, second reign', '1856年4—8月，第二次'),
    ('R016544', 1856, 1856, 'September – November 1856, second reign', '1856年9—11月，第二次'),
    ('R016545', 1856, 1858, 'November 1856 – July 1858, ninth reign; interregnum July 1858 – January 1859', '1856年11月—1858年7月，第九次；1858年7月—1859年1月空位'),
    ('R016547', 1859, 1859, 'February – September 1859', '1859年2—9月'),
    ('R016548', 1859, 1860, 'September 1859 – October 1860, tenth reign; interregnum to May 1861', '1859年9月—1860年10月，第十次；空位至1861年5月')]
for rid, s, e, ws, wsz in FT_ROWS:
    ft(rid, s, e, ws, wsz)
ft('R016546', 1857, 1857, 'September – October 1857, third time, "in rebellion" against Mamadu Biran Waan', '1857年9—10月，第三次，“叛立”以抗马马杜·比兰·瓦恩', role='rival_claimant')
for en, zh, s, e, ws, wsz in [
        ('Amadu Biran Waan', '阿马杜·比兰·瓦恩', 1861, 1861, 'May – August 1861 (died); interregnum to October 1861', '1861年5—8月（卒）；空位至1861年10月'),
        ('Eliman Bababe Mamudu Ba', '伊利曼·巴巴贝·马穆杜·巴', 1861, 1862, 'October 1861 – February 1862; interregnum to June 1862', '1861年10月—1862年2月；空位至1862年6月'),
        ('Amadu Cerno Demba Li', '阿马杜·切尔诺·登巴·利', 1862, 1863, 'June 1862 – March 1863, first reign; the leader of the revolt of 1862 (frwiki); then an interregnum, or Mustafa Ba again',
         '1862年6月—1863年3月，第一次；1862年起事之领袖（法文维基）；其后空位，或穆斯塔法·巴复立'),
        ('Mamadu Biran Waan', '马马杜·比兰·瓦恩', 1863, 1864, 'June 1863 – October 1864, eleventh reign', '1863年6月—1864年10月，第十一次'),
        ('Amadu Cerno Demba Li', '阿马杜·切尔诺·登巴·利', 1864, 1865, 'October 1864 – August 1865, second reign', '1864年10月—1865年8月，第二次'),
        ('Raasin Mamadu Sellin Talla', '拉辛·马马杜·塞林·塔拉', 1865, 1866, 'August 1865 – January 1866, first reign; interregnum to April 1866', '1865年8月—1866年1月，第一次；空位至1866年4月'),
        ('Cerno Barobe Hassan Baro', '切尔诺·巴罗贝·哈桑·巴罗', 1866, 1866, 'April – October 1866', '1866年4—10月'),
        ('Amadu Cerno Demba Li', '阿马杜·切尔诺·登巴·利', 1866, 1866, 'October – December 1866, third reign ("Amadu Cerno Demba Ki (2nd time)" in the list)', '1866年10—12月，第三次（王表作“阿马杜·切尔诺·登巴·基（第二次）”）'),
        ('Raasin Mamadu Sellin Talla', '拉辛·马马杜·塞林·塔拉', 1866, 1867, 'December 1866 – August 1867, second reign', '1866年12月—1867年8月，第二次'),
        ('Sada Ibraa Tapsir Baaba Waan', '萨达·易卜拉·塔普西尔·巴巴·瓦恩', 1867, 1868, 'August 1867 – June 1868, first reign; interregnum to December 1868', '1867年8月—1868年6月，第一次；空位至1868年12月'),
        ('Sada Ibraa Tapsir Baaba Waan', '萨达·易卜拉·塔普西尔·巴巴·瓦恩', 1868, 1870, 'December 1868 – December 1870, second reign', '1868年12月—1870年12月，第二次'),
        ('Mamadu Baal', '马马杜·巴尔', 1870, 1871, 'December 1870 – April 1871, first reign; interregnum to October 1871', '1870年12月—1871年4月，第一次；空位至1871年10月'),
        ('Sada Ibraa Tapsir Baaba Waan', '萨达·易卜拉·塔普西尔·巴巴·瓦恩', 1871, 1872, 'October 1871 – May 1872, third reign; interregnum to January 1873', '1871年10月—1872年5月，第三次；空位至1873年1月'),
        ('Mamadu Baal', '马马杜·巴尔', 1873, 1873, 'January – March 1873, second reign; interregnum to June 1873', '1873年1—3月，第二次；空位至1873年6月'),
        ('Malik Mamadu Cam', '马利克·马马杜·卡姆', 1873, 1874, 'June 1873 – May 1874; interregnum to June 1875', '1873年6月—1874年5月；空位至1875年6月'),
        ('Raasin Mamadu Sellin Talla', '拉辛·马马杜·塞林·塔拉', 1875, 1875, 'June – November 1875, third reign; interregnum to February 1876', '1875年6—11月，第三次；空位至1876年2月'),
        ('Njay Eli Baro', '恩贾伊·埃利·巴罗', 1876, 1877, 'February 1876 – July 1877, first reign', '1876年2月—1877年7月，第一次'),
        ('Mamadu Amadu Li', '马马杜·阿马杜·利', 1877, 1877, 'August – October 1877; interregnum to March 1878', '1877年8—10月；空位至1878年3月'),
        ('Njay Eli Baro', '恩贾伊·埃利·巴罗', 1878, 1879, 'April 1878 – July 1879, second reign; interregnum to October 1879', '1878年4月—1879年7月，第二次；空位至1879年10月'),
        ('Mamadu Lamin Li', '马马杜·拉明·利', 1879, 1880, 'October 1879 – October 1880; interregnum to April 1881', '1879年10月—1880年10月；空位至1881年4月'),
        ('Bubu Haba Li', '布布·哈巴·利', 1881, 1881, 'April – May 1881, first reign; interregnum to September 1883', '1881年4—5月，第一次；空位至1883年9月'),
        ('Njay Eli Baro', '恩贾伊·埃利·巴罗', 1883, 1883, 'September – November 1883, third reign', '1883年9—11月，第三次'),
        ('Bubu Haba Li', '布布·哈巴·利', 1884, 1884, 'January – March 1884, second reign; interregnum to April 1889', '1884年1—3月，第二次；空位至1889年4月'),
        ('Bubu Haba Li', '布布·哈巴·利', 1889, 1890, 'April 1889 – May 1890, third reign (died 1890); the French named Mamadu Mamudu almamy in October–November 1890, after the end (D1 a)',
         '1889年4月—1890年5月，第三次（卒于1890年）；法国于1890年10—11月任命马马杜·马穆杜为阿尔马米，在终止之后（D1 a）')]:
    add(FTO, en, zh, s, e, PR, f'{WW} {ws}', f'{WWZ}作{wsz}', 'title.almami', sp=EX, ep=EX)

# --- Kaabu: 3 legacy rows; the mansabas are not dated (enwiki: "47 mansas in succession" by tradition); Yangi Sayon not found in any source read (deleted)
chk(KAA, 'R015364', 1537, 1537, DI, 'enwiki "Kansala": "Sama Koli proclaimed independence in 1537"; infobox "Sama Koli (first)"; the end of his reign unknown',
    '英文维基《坎萨拉》：“萨马·科利于1537年宣布独立”；信息框“萨马·科利（首位）”；在位终年不详', 'title.mansaba', sp=CI, ep=FL, name_en='Sama Koli', name_zh='萨马·科利',
    alt_name_en='Sami Koli', alt_name_zh='萨米·科利')
chk(KAA, 'R015366', 1867, 1867, C, 'enwiki "Battle of Kansala": the mansaba who fired Kansala\'s powder stores (13–24 May 1867); the start of his reign unknown',
    '英文维基《坎萨拉之战》：引爆坎萨拉火药库之曼萨巴（1867年5月13—24日）；即位年不详', 'title.mansaba', sp=FL, ep=EX, alt_name_en='Dianke Walli', alt_name_zh='迪安凯·瓦利')
d.delete_ruler('R015365', reason='Yangi Sayon (1849): no mention in enwiki "Kaabu", "Kansala", "Battle of Kansala", frwiki "Kaabu" or the search extracts (§10: no source)',
               source=SRC[KAA])
N_DEL += 1

# --- Trarza: 16 legacy rows (= WorldStatesmen, after Stewart); enwiki § List of rulers (Stewart 2006) has fewer dates and another 18th-century order
TL, TLZ = 'enwiki', '英文维基'
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R015904', 1640, 1660, CI, CI, DI, f'{TL} c. 1640 – c. 1660; not in {WW} (the confederation founded c. 1640)', f'{TLZ}作约1640—约1660年；{WWZ}未载（联盟约1640年建立）'),
        ('R015905', 1660, 1703, CI, EX, PR, f'{WW} c. 1660 – 1703; {TL} the same', f'{WWZ}作约1660—1703年；{TLZ}同'),
        ('R015906', 1703, 1727, EX, EX, C, f'{WW} 1703–1727 (b. 1663, d. 1727); {TL} the same; killed in the war to recover his emirate from the Brakna ("Ali Shanzhura", enwiki "Emirate of Brakna")',
         f'{WWZ}作1703—1727年（生于1663年，卒于1727年）；{TLZ}同；于自布拉克纳收复其国之战中被杀（英文维基《布拉克纳埃米尔国》作“阿里·尚朱拉”）'),
        ('R015907', 1727, 1757, EX, EX, PR, f'{WW} 1727–1757 (d. 1757); {TL} 1727 – c. 1758', f'{WWZ}作1727—1757年（卒于1757年）；{TLZ}作1727—约1758年'),
        ('R015908', 1757, 1759, EX, EX, PR, f'{WW} 1757–1759; {TL} c. 1758 – ?', f'{WWZ}作1757—1759年；{TLZ}作约1758年—？'),
        ('R015909', 1759, 1786, EX, EX, DI, f'{WW} 1759–1786; {TL} undated, followed by Addi II, Mukhtar II, Muhammad II and Ali Kuri (killed by Abdul Kader of Futa Toro in 1786, enwiki "Abdul Kader (almami)")',
         f'{WWZ}作1759—1786年；{TLZ}无年代，其后为阿迪二世、穆赫塔尔二世、穆罕默德二世与阿里·库里（1786年为富塔托罗之阿卜杜勒·卡德尔所杀，英文维基《阿卜杜勒·卡德尔（阿尔马米）》）'),
        ('R015910', 1786, 1795, EX, EX, DI, f'{WW} 1786–1795; {TL} undated', f'{WWZ}作1786—1795年；{TLZ}无年代'),
        ('R015911', 1795, 1800, EX, EX, DI, f'{WW} 1795–1800 (d. 1800); {TL} "Umar Kumba II", after c. 1800', f'{WWZ}作1795—1800年（卒于1800年）；{TLZ}作“乌马尔·昆巴二世”，约1800年后'),
        ('R015912', 1800, 1829, EX, EX, DI, f'{WW} 1800–1829 (b. 1785, d. 1829), distinct from the preceding; {TL} "Umar III", to 1833', f'{WWZ}作1800—1829年（生于1785年，卒于1829年），与前者不同；{TLZ}作“乌马尔三世”，至1833年'),
        ('R015913', 1829, 1860, EX, EX, PR, f'{WW} 1829–1860 (d. 1860); {TL} 1833–1860; at war with the French in 1825 as the "new emir" (enwiki), so his accession is disputed',
         f'{WWZ}作1829—1860年（卒于1860年）；{TLZ}作1833—1860年；英文维基称其于1825年以“新埃米尔”与法国交战，故即位年有争议'),
        ('R015914', 1860, 1871, EX, EX, C, f'{WW} and {TL} 1860 – July 1871 (d. 1871)', f'{WWZ}与{TLZ}作1860年—1871年7月（卒于1871年）'),
        ('R015915', 1871, 1873, EX, EX, C, f'{WW} and {TL} July 1871 – 1873 (d. 1873)', f'{WWZ}与{TLZ}作1871年7月—1873年（卒于1873年）'),
        ('R015916', 1873, 1886, EX, EX, C, f'{WW} and {TL} 1873 – October 1886 (d. 1886); "Ely Ould Muhammad al-Habib" in enwiki', f'{WWZ}与{TLZ}作1873年—1886年10月（卒于1886年）；英文维基作“埃利·乌尔德·穆罕默德·哈比卜”'),
        ('R015917', 1886, 1886, EX, EX, C, f'{WW} and {TL} October – December 1886 (d. 1886)', f'{WWZ}与{TLZ}作1886年10—12月（卒于1886年）'),
        ('R015918', 1886, 1891, EX, EX, C, f'{WW} and {TL} December 1886 – 1891 (d. 1893)', f'{WWZ}与{TLZ}作1886年12月—1891年（卒于1893年）'),
        ('R015919', 1891, 1902, EX, EX, PR, f'{WW} 1891 – 18 April 1905 (d. 1905); {TL} 1891–1903; entered to the protectorate (December 1902), his reign under French rule in this note',
         f'{WWZ}作1891年—1905年4月18日（卒于1905年）；{TLZ}作1891—1903年；录至保护国（1902年12月），其在法国统治下之在位见此注')]:
    chk(TRA, rid, s, e, cert, nen, nzh, 'title.emir', sp=sp, ep=ep)

# --- Bundu (new): WorldStatesmen (from 1699) with enwiki "Bundu (state)" § List of Almamis in the notes
BL, BLZ = 'enwiki', '英文维基'
for en, zh, s, e, sp, ep, cert, title, nen, nzh, extra in [
        ('Malick Sy', '马利克·西', 1690, 1699, CI, EX, PR, 'title.eliman', f'{WW} 16.. – 1699 (Maalik Dawda Si); {BL} 1693–1699, infobox 1690–1699; killed by Gajaaga (1699)',
         f'{WWZ}作16..—1699年（马利克·达乌达·西）；{BLZ}作1693—1699年，信息框作1690—1699年；为加贾加所杀（1699年）', dict(alt_name_en='Maalik Dawda Si', alt_name_zh='马利克·达乌达·西')),
        ('Bubu Malick Sy', '布布·马利克·西', 1699, 1718, EX, CI, DI, 'title.eliman', f'{WW} 1699–1715; {BL} list 1700–1702 and 1719–1727, infobox 1699–1718; died between 1718 and 1727 (enwiki)',
         f'{WWZ}作1699—1715年；{BLZ}王表作1700—1702年与1719—1727年，信息框作1699—1718年；卒于1718至1727年间（英文维基）', {}),
        ('Tumaane Bubu Malick Sy', '图马内·布布·马利克·西', 1718, 1727, CI, CI, DI, 'title.eliman', f'{WW} 1715 – 17.., then vacant to 1731; {BL} "Tumaane Bohi" 1727–1731?, interregnum 1731–1735?',
         f'{WWZ}作1715—17..年，其后空位至1731年；{BLZ}作“图马内·博希”1727—1731年？，1731—1735年？空位', {}),
        ('Maka Jiba', '马卡·吉巴', 1731, 1764, EX, EX, PR, 'title.eliman', f'{WW} 1731–1764 (Maka Bubu Maalik Si); {BL} 1735–1764, restored the state between 1731 and 1735',
         f'{WWZ}作1731—1764年（马卡·布布·马利克·西）；{BLZ}作1735—1764年，于1731至1735年间重建国家', dict(alt_name_en='Maka Bubu Maalik Si', alt_name_zh='马卡·布布·马利克·西')),
        ('Samba Tumaane Sy', '桑巴·图马内·西', 1764, 1764, EX, EX, DI, 'title.eliman', f'{WW} 1764; not in {BL}', f'{WWZ}作1764年；{BLZ}未载', {}),
        ('Amadi Gai', '阿马迪·盖', 1764, 1786, EX, EX, PR, 'title.almami', f'{WW} eliman 1764 – 177., almaami 177. – 1786; {BL} 1764–1786, took the title almamy',
         f'{WWZ}作伊利曼1764—177.年、阿尔马米177.—1786年；{BLZ}作1764—1786年，称阿尔马米', dict(alt_name_en='Amadi Gay Si', alt_name_zh='阿马迪·盖·西')),
        ('Musa Gai', '穆萨·盖', 1786, 1790, EX, EX, C, 'title.almami', f'{WW} and {BL} 1786–1790', f'{WWZ}与{BLZ}作1786—1790年', {}),
        ('Sega Gai', '塞加·盖', 1790, 1797, EX, EX, C, 'title.almami', f'{WW} and {BL} 1790–1797', f'{WWZ}与{BLZ}作1790—1797年', {}),
        ('Amadi Pate Gai', '阿马迪·帕特·盖', 1797, 1799, EX, EX, DI, 'title.almami', f'{WW} 1797–1799; not in {BL}', f'{WWZ}作1797—1799年；{BLZ}未载', {}),
        ('Amadi Aissata', '阿马迪·艾萨塔', 1799, 1819, EX, EX, PR, 'title.almami', f'{WW} 1799 – 8 January 1819; {BL} 1797–1819; the almamy who shot Abdul Kader at Gouriki (1806, enwiki "Abdul Kader (almami)")',
         f'{WWZ}作1799年—1819年1月8日；{BLZ}作1797—1819年；于古里基射杀阿卜杜勒·卡德尔之阿尔马米（1806年，英文维基《阿卜杜勒·卡德尔（阿尔马米）》）', {}),
        ('Musa Yero Malick Aissata', '穆萨·耶罗·马利克·艾萨塔', 1819, 1826, EX, EX, C, 'title.almami', f'{WW} 20 January 1819 – 1826; {BL} 1819–1826', f'{WWZ}作1819年1月20日—1826年；{BLZ}作1819—1826年', {}),
        ('Tumaane Moodi', '图马内·莫迪', 1827, 1835, EX, EX, C, 'title.almami', f'{WW} and {BL} 1827–1835', f'{WWZ}与{BLZ}作1827—1835年', {}),
        ('Malick Kumba', '马利克·昆巴', 1835, 1837, EX, EX, C, 'title.almami', f'{WW} and {BL} 1835–1837', f'{WWZ}与{BLZ}作1835—1837年', {}),
        ('Saada Amadi Aissata', '萨达·阿马迪·艾萨塔', 1837, 1851, EX, EX, C, 'title.almami', f'{WW} and {BL} 1837–1851; allowed the French fort at Senudebou (1845)',
         f'{WWZ}与{BLZ}作1837—1851年；准法国于塞努德布建堡（1845年）', {}),
        ('Amadu Amadi Makumba', '阿马杜·阿马迪·马昆巴', 1852, 1853, EX, EX, C, 'title.almami', f'{WW} 1852 – September 1853; {BL} 1852–1853, then civil war 1853–1854',
         f'{WWZ}作1852年—1853年9月；{BLZ}作1852—1853年，其后1853—1854年内战', {}),
        ('Umar Saane', '乌马尔·萨内', 1853, 1857, EX, EX, DI, 'title.almami', f'{WW} 1853 – April 1857; {BL} 1854–1856', f'{WWZ}作1853年—1857年4月；{BLZ}作1854—1856年', {})]:
    add(BUN, en, zh, s, e, cert, nen, nzh, title, sp=sp, ep=ep, **extra)
add(BUN, 'Amadi Gai', '阿马迪·盖', 1854, 1856, DI, f'{WW} 1854–1856, "in rebellion" against Umar Saane; not in {BL}', f'{WWZ}作1854—1856年，“叛立”以抗乌马尔·萨内；{BLZ}未载', 'title.almami',
    sp=EX, ep=EX, role='rival_claimant')
add(BUN, 'Bokar Saada', '博卡尔·萨达', 1857, 1858, PR, f'{WW} 1857 – 10 December 1885, "in rebellion" from 18 February 1856; {BL} 1856–1885, claimed the title with French support in 1855; entered to the end of the state (D2 a), '
    'his reign as a French ally to 1885 in this note', f'{WWZ}作1857年—1885年12月10日，自1856年2月18日起“叛立”；{BLZ}作1856—1885年，1855年借法国支持称号；录至国家终止（D2 a），其作为法国盟友在位至1885年见此注',
    'title.almami', sp=EX, ep=EX)

# --- Brakna (new): WorldStatesmen (from c. 1650) with enwiki "Emirate of Brakna" § List of Emirs in the notes
RL, RLZ = 'enwiki', '英文维基'
for en, zh, s, e, sp, ep, cert, nen, nzh, extra in [
        ('Naghmash ibn Amhammad', '纳格马什·伊本·阿姆哈迈德', 1674, 1681, CI, EX, DI, f'{RL} 1674–1681; {WW} "Nurmash" c. 1650', f'{RLZ}作1674—1681年；{WWZ}作“纳尔马什”约1650年',
         dict(alt_name_en='Nurmash', alt_name_zh='纳尔马什')),
        ('Haybah ibn Naghmash', '海巴·伊本·纳格马什', 1681, '', EX, UN, DI, f'{RL} 1681 – ?; not in {WW}', f'{RLZ}作1681年—？；{WWZ}未载', {}),
        ('Amhammad ibn Haybah', '阿姆哈迈德·伊本·海巴', '', 1728, UN, EX, DI, f'{RL} "Amhammad I ibn Haybah" ? – 1728; {WW} "Muhammad al-Hiba" .... – 1728; invaded Trarza (1719)',
         f'{RLZ}作“阿姆哈迈德一世·伊本·海巴”？—1728年；{WWZ}作“穆罕默德·希巴”....—1728年；侵特拉尔扎（1719年）', dict(alt_name_en='Muhammad al-Hiba', alt_name_zh='穆罕默德·希巴')),
        ('Ahmad ibn Haybah', '艾哈迈德·伊本·海巴', 1728, 1762, EX, EX, PR, f'{WW} "Ahmad al-Hiba" 1728–1762; {RL} 1728–1761', f'{WWZ}作“艾哈迈德·希巴”1728—1762年；{RLZ}作1728—1761年',
         dict(alt_name_en='Ahmad al-Hiba', alt_name_zh='艾哈迈德·希巴')),
        ('al-Mukhtar ibn Aghrishi', '穆赫塔尔·伊本·阿格里希', 1762, 1766, EX, EX, DI, f'{RL} 1761–1766, of the Awlad al-Sayyid; {WW} "Ahmayda" 1762 – 17..', f'{RLZ}作1761—1766年，属阿瓦拉德赛义德；{WWZ}作“艾哈迈达”1762—17..年', {}),
        ('Muhammad wuld Mukhtar', '穆罕默德·瓦尔德·穆赫塔尔', 1766, 1800, EX, EX, DI, f'{WW} 1766–1800 (d. 1800); {RL} "Amhammad II ibn al-Mukhtar" 1766 – ?; then "Amhammad III" of the Awlad Naghmash to 1780 and the Awlad A\'le from 1780 in enwiki, the Awlad Siyad from c. 1790 in {WW}',
         f'{WWZ}作1766—1800年（卒于1800年）；{RLZ}作“阿姆哈迈德二世·伊本·穆赫塔尔”1766年—？；英文维基其后为阿瓦拉德纳格马什之“阿姆哈迈德三世”至1780年，1780年起为阿瓦拉德阿勒，{WWZ}作约1790年起为阿瓦拉德西亚德', {}),
        ('Sidi Ali wuld Mukhtar', '西迪·阿里·瓦尔德·穆赫塔尔', 1800, 1818, EX, EX, PR, f'{WW} 1800 – January 1818 (d. 1818); not in {RL}', f'{WWZ}作1800年—1818年1月（卒于1818年）；{RLZ}未载', {}),
        ('Ahmad wuld Sidi Ali I', '艾哈迈德·瓦尔德·西迪·阿里一世', 1818, 1841, EX, EX, PR, f'{WW} January 1818 – 1841 (d. 1841); {RL} "Ahmadou I ibn Sidi B\'kar" 1780–1851', f'{WWZ}作1818年1月—1841年（卒于1841年）；{RLZ}作“艾哈迈杜一世·伊本·西迪·布卡尔”1780—1851年', {}),
        ('Sidi Mukhtar wuld Sidi Muhammad', '西迪·穆赫塔尔·瓦尔德·西迪·穆罕默德', 1841, 1843, EX, EX, PR, f'{WW} 1841–1843 (d. 1893), later jointly with Muhammad al-Rajal; not in {RL}', f'{WWZ}作1841—1843年（卒于1893年），后与穆罕默德·拉贾勒共治；{RLZ}未载', {}),
        ('Muhammad al-Rajal wuld Mukhtar', '穆罕默德·拉贾勒·瓦尔德·穆赫塔尔', 1842, 1851, EX, EX, PR, f'{WW} 1842–1851, jointly at first; not in {RL}', f'{WWZ}作1842—1851年，初为共治；{RLZ}未载', {}),
        ('Sidi Muhammad wuld Muhammad', '西迪·穆罕默德·瓦尔德·穆罕默德', 1851, 1858, EX, EX, C, f'{WW} 1851 – December 1858 (d. 1858); {RL} "Amhammad IV" 1851–1858', f'{WWZ}作1851年—1858年12月（卒于1858年）；{RLZ}作“阿姆哈迈德四世”1851—1858年', {}),
        ('Sidi Ali wuld Ahmad', '西迪·阿里·瓦尔德·艾哈迈德', 1858, 1893, EX, EX, PR, f'{WW} December 1858 – 1893 (d. 1893); {RL} "Ahmadou II" 1858–1903', f'{WWZ}作1858年12月—1893年（卒于1893年）；{RLZ}作“艾哈迈杜二世”1858—1903年', {}),
        ('Ahmad wuld Sidi Ali II', '艾哈迈德·瓦尔德·西迪·阿里二世', 1893, 1903, EX, EX, PR, f'{WW} 1893 – December 1903; signed the protectorate treaty (enwiki "Ahmadu Ould Aala", December 1903); followed by Muhammad wuld Muhammad (December 1903 – 18 October 1904), after the end',
         f'{WWZ}作1893年—1903年12月；签保护条约（英文维基作“艾哈迈杜·乌尔德·阿拉”，1903年12月）；其后穆罕默德·瓦尔德·穆罕默德（1903年12月—1904年10月18日），在终止之后', {})]:
    add(BRA, en, zh, s, e, cert, nen, nzh, 'title.emir', sp=sp, ep=ep, **extra)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Great Fulo
A(GFU, 'government_type', 'gov.mon.elective', '', 1464, 1776, 'The silatigi, generally the oldest male of Tenguella\'s line, approved by the batu Fuuta, an assembly of nobles', '西拉蒂吉一般为滕盖拉一系最年长男子，须经贵族会议巴图富塔认可', cert=PR)
A(GFU, 'language', 'lang.fula', 'official', 1464, 1776, 'Pulaar', '普拉尔语', cert=C)
A(GFU, 'ethnic_group', 'eth.fula', 'ruling', 1464, 1776, 'The Denianke (Yaalalbe) Fula', '德尼扬凯（亚拉尔贝）富拉人', cert=C)
A(GFU, 'religion', 'rel.fula_religion', 'official', 1464, 1776, 'The Denianke ruled as non-Muslim monarchs over an increasingly Muslim people; Tenguella\'s faith syncretic (enwiki)', '德尼扬凯以非穆斯林君主统治日益伊斯兰化之民；滕盖拉之信仰为混融（英文维基）', cert=DI)
A(GFU, 'capital', 'place.tumbere_jiinde', 'seat', 1512, 1776, 'Tumbere-Jiinde, Koli\'s fixed capital; the mobile court moved often (Anyam-Godo in "Koli Tenguella")', '通贝雷-金德，科利所定之都；流动朝廷常迁（《科利·滕盖拉》作阿尼亚姆-戈多）', cert=DI)
# Futa Toro
A(FTO, 'government_type', 'gov.theocracy', '', 1776, 1890, 'The almamy elected from eligible clerical lineages by a council of electors (18 in the 19th century)', '阿尔马米由选王者议事会（19世纪为18人）于合格学者家族中推选', cert=C)
A(FTO, 'language', 'lang.arabic', 'official', 1776, 1890, 'Arabic for law and letters (enwiki infobox: "Arabic (official)")', '法律与文书用阿拉伯语（英文维基信息框：“阿拉伯语（官方）”）', cert=PR)
A(FTO, 'language', 'lang.fula', 'major', 1776, 1890, 'Pulaar, the language of the Haalpulaar\'en', '普拉尔语，哈尔普拉尔人之语言', cert=C)
A(FTO, 'ethnic_group', 'eth.fula', 'ruling', 1776, 1890, 'The Torodbe clerical lineages of the Toucouleur (Haalpulaar\'en)', '图库勒尔人（哈尔普拉尔人）之托罗德学者家族', cert=C)
A(FTO, 'religion', 'rel.sunni_islam', 'official', 1776, 1890, 'Maliki Sunni Islam', '马立克派逊尼伊斯兰', cert=C)
A(FTO, 'capital', 'place.orefonde', 'seat', 1776, 1890, 'Hore-Fonde (Orefonde) in Central Futa; Abdul Kader resided at Thilogne', '中富塔之奥雷丰德；阿卜杜勒·卡德尔居蒂洛涅', cert=DI)
# Kaabu
A(KAA, 'government_type', 'gov.mon.elective', '', 1537, 1867, 'The mansaba chosen in rotation from the Nyancho of the three major provinces by matrilineal descent', '曼萨巴依母系自三大省之尼扬乔人中轮流推选', cert=PR)
A(KAA, 'language', 'lang.mandinka', 'official', 1537, 1867, 'Mandinka, the language of the ruling class and of trade', '曼丁卡语，统治阶层与贸易之语言', cert=C)
A(KAA, 'ethnic_group', 'eth.mandinka', 'ruling', 1537, 1867, 'The Nyancho and Koring Mandinka nobility over a mixed Bainuk, Balanta, Jola and Fula population', '尼扬乔与科林曼丁卡贵族，治下为巴伊努克、巴兰塔、朱拉与富拉混居之民', cert=C)
A(KAA, 'religion', 'rel.mandinka_religion', 'official', 1537, 1867, 'An explicitly non-Islamic state; the shrine of the snake Tamba Dibi (enwiki)', '明确之非伊斯兰国家；蛇神坦巴·迪比之圣所（英文维基）', cert=C)
A(KAA, 'capital', 'place.kansala', 'seat', 1537, 1867, 'Kansala, founded by Mansa Sala Sane to replace Mampatim, the place of the sacred grove', '坎萨拉，曼萨萨拉·萨内建以代替曼帕廷，圣林之所在', cert=PR)
# Trarza
A(TRA, 'government_type', 'gov.mon', '', 1640, 1902, 'An emir of the Awlad Ahmad bin Daman over the Hassani warrior lineages and the tributary zawaya', '阿瓦拉德艾哈迈德·本·达曼之埃米尔统辖哈桑尼武士家族与纳贡之扎瓦亚', cert=PR)
A(TRA, 'language', 'lang.hassaniya', 'official', 1640, 1902, 'Hassaniya Arabic; Zenaga among the zawaya and Wolof in the south (enwiki infobox)', '哈桑尼亚阿拉伯语；扎瓦亚中兼用泽纳加语，南部用沃洛夫语（英文维基信息框）', cert=C)
A(TRA, 'ethnic_group', 'eth.arab', 'ruling', 1640, 1902, 'The Hassane warrior lineages claiming descent from the Banu Hassan', '自称巴努哈桑后裔之哈桑尼武士家族', cert=C)
A(TRA, 'religion', 'rel.sunni_islam', 'official', 1640, 1902, 'Maliki Sunni Islam, taught by the zawaya', '马立克派逊尼伊斯兰，由扎瓦亚传授', cert=C)
A(TRA, 'capital', 'place.mederdra', 'seat', 1640, 1902, 'The emir\'s camp; Mederdra and Rosso in the enwiki infobox', '埃米尔之营地；英文维基信息框作梅德尔德拉与罗索', cert=DI)
A(TRA, 'capital', 'place.rosso', 'secondary', 1640, 1902, 'Rosso on the Senegal, named with Mederdra in the enwiki infobox', '塞内加尔河畔之罗索，英文维基信息框与梅德尔德拉并列', cert=DI)
# Bundu
A(BUN, 'government_type', 'gov.theocracy', '', 1690, 1858, 'The eliman, from 1764 the almamy, of the Sisibe, chosen between the Koussan and Bulibani branches; sharia law (enwiki infobox: Theocracy)', '西西贝氏之伊利曼（1764年起称阿尔马米），于库桑与布利巴尼两支间选出；行沙里亚法（英文维基信息框：神权政体）', cert=PR)
A(BUN, 'language', 'lang.fula', 'official', 1690, 1858, 'Pulaar', '普拉尔语', cert=C)
A(BUN, 'ethnic_group', 'eth.fula', 'ruling', 1690, 1858, 'The Sisibe Torodbe, over Jakhanke, Soninke and Mandinka minorities', '西西贝托罗德人，治下有贾汉凯、索宁克与曼丁卡少数', cert=C)
A(BUN, 'religion', 'rel.sunni_islam', 'official', 1690, 1858, 'Sunni Islam, more secular than in Futa Toro (enwiki)', '逊尼伊斯兰，较富塔托罗世俗（英文维基）', cert=C)
A(BUN, 'capital', 'place.boulebane', 'seat', 1690, 1858, 'Koussan and Bulibani (enwiki infobox); Fatteconda in 1791–1795, Bulibani by 1818', '库桑与布利巴尼（英文维基信息框）；1791—1795年在法特孔达，1818年已在布利巴尼', cert=DI)
# Brakna
A(BRA, 'government_type', 'gov.mon', '', 1674, 1903, 'A hereditary emir of the Awlad Abdallah lineages (enwiki infobox: hereditary tribal monarchy)', '阿瓦拉德阿卜杜拉诸家族之世袭埃米尔（英文维基信息框：世袭部落君主制）', cert=PR)
A(BRA, 'language', 'lang.hassaniya', 'official', 1674, 1903, 'Hassaniya Arabic; Zenaga and Fula (enwiki infobox)', '哈桑尼亚阿拉伯语；兼用泽纳加语与富拉语（英文维基信息框）', cert=C)
A(BRA, 'ethnic_group', 'eth.arab', 'ruling', 1674, 1903, 'The Awlad Abdallah of the Banu Hassan', '巴努哈桑之阿瓦拉德阿卜杜拉', cert=C)
A(BRA, 'religion', 'rel.sunni_islam', 'official', 1674, 1903, 'Sunni Islam', '逊尼伊斯兰', cert=C)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (GFU, 'historiographic', 'Futa Kingi', '富塔金吉', 1464, 1512, 'Tenguella\'s state in the lands of Diarra (S298 D3 a)', '滕盖拉于迪亚拉之地所建之国（S298 D3 a）'),
        (GFU, 'alternative', 'Deeniyankobe', '德尼扬科贝', 1512, 1776, 'The Fula name, from Dena in Futa Jallon', '富拉语名，源自富塔贾隆之德纳'),
        (KAA, 'alternative', 'Gabu', '加布', 1537, 1867, 'The Portuguese and French spelling (also Ngabou)', '葡萄牙与法文拼写（亦作恩加布）'),
        (TRA, 'alternative', 'Trarza Moors', '特拉尔扎摩尔人', 1640, 1902, 'The European name of the confederation', '欧洲人对该联盟之称'),
        (BUN, 'alternative', 'Bondu', '邦杜', 1690, 1858, 'Also Bondou, Boundou', '亦作Bondou、Boundou'),
        (BRA, 'alternative', 'Awlad Abdallah', '阿瓦拉德阿卜杜拉', 1674, 1903, 'The lineage name of the Brakna', '布拉克纳之家族名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh):
    return (a, ay, 'estimate', W, DI, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', W, DI, pen, pzh)
VAL = ('the Senegal floodplain, densely farmed, about 8–12 per km² over the whole; no published figure', '塞内加尔河泛滥平原，耕作密集，全境每平方公里约8—12人；无公开数字')
SAV = ('the savanna of the upper Senegal and Gambia, about 3–6 per km²; no published figure', '塞内加尔河与冈比亚河上游草原，每平方公里约3—6人；无公开数字')
GUI = ('the Guinea savanna and rivers, about 6–8 per km²; no published figure', '几内亚草原与河流地区，每平方公里约6—8人；无公开数字')
NOM = ('nomadic and settled people of the Sahel, about 1 per km²; no published figure', '萨赫勒游牧与定居人口，每平方公里约1人；无公开数字')
OWN = ('the satigi\'s own lands; the tributaries not counted (§7b)', '萨蒂吉直辖之地；纳贡国不计（§7b）')
MEAS = {
    GFU: [E(25, 1490, 'Futa Kingi in the lands of Diarra and Guidimakha', '迪亚拉与吉迪马卡之地之富塔金吉', 0.08, 1490, *SAV),
          E(45, 1570, 'Futa Toro on both banks and Kingi, ' + OWN[0], '两岸之富塔托罗与金吉，' + OWN[1], 0.4, 1570, *VAL),
          E(42, 1630, 'Futa Toro, ' + OWN[0], '富塔托罗，' + OWN[1], 0.4, 1630, *VAL),
          E(38, 1700, 'Futa Toro, the north bank shrinking under the Moors', '富塔托罗，北岸因摩尔人而缩减', 0.35, 1700, *VAL),
          E(35, 1750, 'Futa Toro under Moorish domination', '摩尔人控制下之富塔托罗', 0.32, 1750, *VAL)],
    FTO: [E(40, 1790, 'Futa Toro from Dimar to Damga on both banks', '自迪马尔至当加两岸之富塔托罗', 0.4, 1790, *VAL),
          E(38, 1830, 'Futa Toro under the electors', '选王者治下之富塔托罗', 0.4, 1830, *VAL),
          E(22, 1861, 'Central Futa after the loss of Dimar, Toro and Damga', '失迪马尔、托罗与当加后之中富塔', 0.25, 1861, *VAL),
          E(20, 1870, 'Central Futa', '中富塔', 0.18, 1870, VAL[0] + '; a quarter died in the cholera of 1868 (enwiki)', VAL[1] + '；1868年霍乱死者四分之一（英文维基）'),
          E(18, 1885, 'Central Futa and Bosseya', '中富塔与博塞亚', 0.18, 1885, *VAL)],
    KAA: [E(60, 1650, 'the confederation from the Gambia to the Geba, members included (I5)', '自冈比亚河至盖巴河之联邦，含诸成员（I5）', 0.4, 1650, *GUI),
          E(55, 1810, 'Kaabu under the jihad of Futa Jallon', '富塔贾隆圣战下之卡布', 0.38, 1810, *GUI),
          E(40, 1860, 'Kaabu after Berekolong, the Fula provinces in revolt', '贝雷科隆之战后之卡布，富拉诸省叛乱', 0.3, 1860, *GUI)],
    TRA: [E(60, 1670, 'the Trarza pastures between the coast and the lower Senegal', '海岸与塞内加尔河下游间之特拉尔扎牧地', 0.05, 1670, *NOM),
          E(75, 1750, 'Trarza with the Chemama of the right bank', '含右岸谢马马之特拉尔扎', 0.07, 1750, *NOM),
          E(75, 1800, 'Trarza at the turn of the 19th century', '19世纪初之特拉尔扎', 0.07, 1800, *NOM),
          E(70, 1840, 'Trarza in the gum-trade era', '树胶贸易时期之特拉尔扎', 0.08, 1840, *NOM),
          E(68, 1880, 'Trarza north of the river after the treaties of 1858', '1858年条约后河北之特拉尔扎', 0.08, 1880, *NOM)],
    BUN: [E(10, 1710, 'Bundu between the Falémé and the upper Gambia', '法莱梅河与冈比亚河上游之间之本杜', 0.02, 1710, *SAV),
          E(14, 1750, 'Bundu with lands taken from Bambuk', '含自班布克所取之地之本杜', 0.03, 1750, *SAV),
          E(16, 1790, 'Bundu of the first almamys', '早期阿尔马米之本杜', 0.035, 1790, *SAV),
          E(16, 1830, 'Bundu of the French-fort era', '法国堡垒时期之本杜', 0.035, 1830, *SAV),
          (15, 1855, 'estimate', W, DI, 'Bundu in the civil war; no Cliopatria layer', '内战中之本杜；Cliopatria无图层',
           0.015, 1857, 'estimate', IS, PR, 'Gomez: "a more credible figure" about 15,000 in the late 1850s (Faidherbe\'s 100,000 "surely exaggerated")',
           '戈麦斯：1850年代末“更可信之数字”约15,000（费代尔布之10万“必属夸大”）')],
    BRA: [E(40, 1700, 'the Brakna pastures of the right bank of the middle Senegal', '塞内加尔河中游右岸之布拉克纳牧地', 0.04, 1700, *NOM),
          E(45, 1750, 'Brakna after driving the Awlad Mbarek to the Hodh', '逐阿瓦拉德姆巴雷克至胡德后之布拉克纳', 0.04, 1750, *NOM),
          E(45, 1820, 'Brakna under the Awlad al-Sayyid', '阿瓦拉德赛义德治下之布拉克纳', 0.05, 1820, *NOM),
          E(42, 1880, 'Brakna north of the river after the treaties of 1858', '1858年条约后河北之布拉克纳', 0.05, 1880, *NOM)]}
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# Great Fulo
ev('Tenguella\'s migration to Futa Kingi', '滕盖拉迁往富塔金吉', 'evt.invasion', 1464, 1464, [(GFU, 'party', ST_)],
   'Pushed by Jolof, Tenguella led the Yaalalbe and other Fula clans across the Senegal into the lands of Diarra and Guidimakha and founded Futa Kingi (c. 1464).',
   '受沃洛夫所逼，滕盖拉率亚拉尔贝等富拉诸氏渡塞内加尔河入迪亚拉与吉迪马卡之地，建富塔金吉（约1464年）。', SRC[GFU], certainty=DI)
ev('Death of Tenguella in Diarra', '滕盖拉死于迪亚拉', 'evt.battle', 1512, 1512, [(GFU, 'party', PH_), (SON, 'party', '')],
   'After Tenguella invaded Diarra (1511), Amar Konjago, brother of Askia Muhammad, marched two months through the desert and defeated and killed him (1512); his son Koli took the lead.',
   '滕盖拉侵迪亚拉（1511年）后，阿斯基亚·穆罕默德之弟阿马尔·孔贾戈穿越沙漠行军两月，败而杀之（1512年）；其子科利继领其众。', SRC[GFU])
ev('Torodbe revolution in Futa Toro', '富塔托罗托罗德革命', 'evt.revolution', 1769, 1776, [(GFU, 'affected', EN_), (FTO, 'party', ST_)],
   'The jihad of Sulayman Bal and the Torodbe clerics against the Denianke satigis and the Moorish raids (from 1769) overthrew the dynasty in 1776; Sulayman fell in battle and Abdul Kader Kan was installed as almamy.',
   '苏莱曼·巴尔与托罗德学者对德尼扬凯萨蒂吉及摩尔人劫掠之圣战（1769年起）于1776年推翻王朝；苏莱曼阵亡，阿卜杜勒·卡德尔·坎就任阿尔马米。', SRC[FTO], end_precision=EX)
d.link_event('E06496', GFU, 'party', source=SRC[GFU])
d.link_event('E06496', TRA, 'party', source=SRC[TRA])
# Futa Toro
ev('Battle of Gouriki', '古里基之战', 'evt.battle', 1806, 1806, [(FTO, 'party', PH_), (BUN, 'party', '')],
   'Bundu and Kaarta, with dissidents of Futa Toro, invaded and routed the almamy\'s army; Abdul Kader Kan was shot, reportedly by the almamy of Bundu, on his prayer mat (26 April 1806).',
   '本杜与卡尔塔联合富塔托罗异己入侵，击溃阿尔马米之军；据载阿卜杜勒·卡德尔·坎于礼拜毯上为本杜阿尔马米所射杀（1806年4月26日）。', SRC[FTO], start_precision=EX, end_precision=EX)
ev('Battle near Dagana (1786)', '达加纳附近之战（1786年）', 'evt.battle', 1786, 1786, [(FTO, 'party', ''), (TRA, 'affected', PH_), (BRA, 'party', '')],
   'Abdul Kader, allied with the Brakna, defeated the Trarza near Dagana and killed their emir, freeing Futa Toro from their raids and extortion (enwiki "Abdul Kader (almami)").',
   '阿卜杜勒·卡德尔与布拉克纳结盟，于达加纳附近败特拉尔扎并杀其埃米尔，使富塔托罗免于其劫掠勒索（英文维基《阿卜杜勒·卡德尔（阿尔马米）》）。', SRC[FTO])
ev('Faidherbe\'s annexations in Futa Toro', '费代尔布于富塔托罗之兼并', 'evt.annexation', 1859, 1860, [(FTO, 'affected', PH_)],
   'By the treaties of 1859 Dimar was incorporated into the colony of Senegal and Toro and Damga were detached from the almamy; Damga was annexed in 1860 (frwiki).',
   '依1859年诸条约，迪马尔并入塞内加尔殖民地，托罗与当加脱离阿尔马米；当加于1860年被兼并（法文维基）。', SRC[FTO])
ev('Franco-Futa war of 1862–1863', '1862—1863年法国—富塔战争', 'evt.war', 1862, 1863, [(FTO, 'party', '')],
   'Central Futa rose under Amadu Cerno Demba Li; French columns burned Mbolo and Orefonde (July 1862), won at Loumbel (22 September 1862), were checked at Touldégal (17 January 1863) and fought their way through Futa to Matam.',
   '中富塔于阿马杜·切尔诺·登巴·利领导下起事；法军纵队焚姆博洛与奥雷丰德（1862年7月），胜于卢姆贝尔（1862年9月22日），受挫于图尔代加尔（1863年1月17日），转战穿越富塔至马塔姆。', SRC[FTO], end_precision=EX)
ev('Peace of Moctar-Salam', '莫克塔尔-萨拉姆和约', 'evt.treaty', 1863, 1863, [(FTO, 'party', PH_)],
   'Futa Toro asked for peace, signed at Moctar-Salam on 20 March 1863; part of the country was annexed to the colony (frwiki).',
   '富塔托罗求和，于1863年3月20日在莫克塔尔-萨拉姆签约；部分国土并入殖民地（法文维基）。', SRC[FTO], start_precision=EX, end_precision=EX, certainty=C)
ev('Cholera epidemic of 1868 in Futa Toro', '1868年富塔托罗霍乱', 'evt.epidemic', 1868, 1868, [(FTO, 'affected', '')],
   'Cholera killed about a quarter of the people of Futa Toro and set off Shaikh Amadou Ba\'s messianic movement.',
   '霍乱致富塔托罗约四分之一人口死亡，引发谢赫阿马杜·巴之弥赛亚运动。', SRC[FTO], start_precision=EX, end_precision=EX)
ev('Protectorate over Bosseya', '博塞亚保护', 'evt.treaty', 1877, 1877, [(FTO, 'affected', PH_)],
   'Abdul Bokar Kan was forced to recognise a French protectorate over his province of Bosseya, yet kept fighting the French with his Fula and Wolof allies into the 1890s (enwiki "Abdul Bokar Kan").',
   '阿卜杜勒·博卡尔·坎被迫承认法国对其博塞亚省之保护，然直至1890年代仍与富拉及沃洛夫盟友对法作战（英文维基《阿卜杜勒·博卡尔·坎》）。', SRC[FTO])
ev('French conquest of Futa Toro (1890)', '法国征服富塔托罗（1890年）', 'evt.invasion', 1890, 1891, [(FTO, 'affected', EN_)],
   'The French campaign of 1890 against the last autonomous states drove out Abdul Bokar Kan, who was killed by Moors in Mauritania (4 August 1891); the French named an almamy in October 1890 and took full control.',
   '1890年法国讨伐最后诸自主国家，逐阿卜杜勒·博卡尔·坎，其于毛里塔尼亚为摩尔人所杀（1891年8月4日）；法国于1890年10月任命阿尔马米，全面控制该地。', SRC[FTO], start_precision=EX, end_precision=EX)
# Kaabu
ev('Independence of Kaabu', '卡布独立', 'evt.independence', 1537, 1537, [(KAA, 'party', ST_), (MAL, 'affected', '')],
   'As Mali\'s hold on its western provinces was cut by Koli Tenguella, Sama Koli proclaimed Kaabu\'s independence (1537, tradition) and the farim of Kaabu took the title mansaba.',
   '马里对西部诸省之控制为科利·滕盖拉所断，萨马·科利宣布卡布独立（1537年，传说），卡布法林改称曼萨巴。', SRC[KAA], certainty=DI)
ev('Futa Jallon jihad against Kaabu', '富塔贾隆对卡布之圣战', 'evt.war', 1776, 1867, [(KAA, 'affected', PH_)],
   'From the Torodbe almamyate\'s founding, Futa Jallon waged jihad on the non-Muslim Mandinka states, Kaabu above all, with the help of Fula of Kaabu itself, ending at Kansala.',
   '富塔贾隆自托罗德阿尔马米国建立起，对非穆斯林之曼丁卡诸国，首推卡布，发动圣战，得卡布境内富拉人之助，终于坎萨拉。', SRC[KAA], end_precision=EX, certainty=DI)
ev('Battle of Berekolong', '贝雷科隆之战', 'evt.battle', 1851, 1851, [(KAA, 'party', PH_)],
   'Kaabu repulsed a Fula army at its fort of Berekolong, one of several such victories before Kansala (enwiki "Battle of Kansala": Brooks thinks the Kansala story conflated with it).',
   '卡布于其贝雷科隆堡击退富拉军，为坎萨拉之前数次胜利之一（英文维基《坎萨拉之战》：布鲁克斯认为坎萨拉故事与之混淆）。', SRC[KAA], certainty=DI)
ev('Battle of Kansala', '坎萨拉之战', 'evt.siege', 1867, 1867, [(KAA, 'affected', EN_)],
   'Futa Jallon and Alfa Molo\'s Fula besieged Kansala for eleven days (13–24 May 1867); Mansaba Janke Waali opened the gates and fired the powder stores, destroying the town, its defenders and much of the attacking army.',
   '富塔贾隆与阿尔法·莫洛之富拉军围坎萨拉十一日（1867年5月13—24日）；曼萨巴詹克·瓦利开门引爆火药库，城池、守军与攻军大半俱毁。', SRC[KAA], wikidata='Q5887751', start_precision=EX, end_precision=EX)
# Trarza and Brakna
ev('Franco-Trarzan War of 1825', '1825年法特战争', 'evt.war', 1825, 1825, [(TRA, 'party', PH_)],
   'Over Muhammad al-Habib\'s pact with Waalo and his gum trade with the British, a French expeditionary force crushed the Trarza army and extended French influence north of the Senegal.',
   '因穆罕默德·哈比卜与瓦洛之约及其与英国人之树胶贸易，法国远征军击溃特拉尔扎军，将法国影响扩及塞内加尔河北。', SRC[TRA], start_precision=EX, end_precision=EX)
ev('Franco-Trarza war of 1855–1858', '1855—1858年法特战争', 'evt.war', 1855, 1858, [(TRA, 'party', ''), (BRA, 'party', '')],
   'Trarza, Brakna and Waalo resisted Faidherbe\'s forts; the Moors almost took Saint-Louis (1855) but were defeated at Jubuldu and north of the river, and accepted the river as the boundary.',
   '特拉尔扎、布拉克纳与瓦洛抵抗费代尔布之堡垒；摩尔人几取圣路易（1855年），然败于朱布尔杜及河北，接受以河为界。', SRC[TRA], start_precision=EX, end_precision=EX)
ev('Treaties of 1858 with Trarza and Brakna', '1858年与特拉尔扎及布拉克纳之条约', 'evt.treaty', 1858, 1858, [(TRA, 'party', ''), (BRA, 'party', PH_)],
   'The treaties ending the war named a French protectorate over Trarza and Brakna, replaced the coutume with a 3 percent rebate on gum and recognised French sovereignty over the north bank; not acted on for forty years (R3 a).',
   '结束战争之条约称法国保护特拉尔扎与布拉克纳，以树胶价值3%回扣取代库图姆，并承认法国对北岸之主权；四十年间未付诸实施（R3 a）。', SRC[TRA])
d.link_event('E06502', TRA, 'party', source=SRC[TRA])
ev('Coppolani\'s occupation of Trarza', '科波拉尼占领特拉尔扎', 'evt.invasion', 1902, 1903, [(TRA, 'affected', EN_)],
   'Coppolani\'s "peaceful penetration", backed by Shaykh Sidiya and Saad Bu and by troops, made Trarza a French protectorate (15 December 1902) and opened the conquest of the right bank (REIM).',
   '科波拉尼之“和平渗透”，得谢赫西迪亚与萨阿德·布及军队支持，使特拉尔扎成为法国保护国（1902年12月15日），开右岸征服之端（REIM）。', SRC[TRA], start_precision=EX, end_precision=EX)
ev('Independence of the Brakna', '布拉克纳自立', 'evt.independence', 1674, 1674, [(BRA, 'party', ST_)],
   'The Awlad Abdallah broke away from the rest of the Banu Hassan under Naghmash ibn Amhammad and formed the emirate of Brakna (c. 1674).',
   '阿瓦拉德阿卜杜拉于纳格马什·伊本·阿姆哈迈德领导下脱离其余巴努哈桑，建布拉克纳埃米尔国（约1674年）。', SRC[BRA], certainty=DI)
ev('Brakna protectorate treaty', '布拉克纳保护条约', 'evt.treaty', 1903, 1903, [(BRA, 'affected', EN_)],
   'Emir Ahmad wuld Sidi Ali signed a treaty accepting a French protectorate and a resident over political, security and customs affairs (December 1903).',
   '埃米尔艾哈迈德·瓦尔德·西迪·阿里签约接受法国保护及掌政治、治安与关税之驻扎官（1903年12月）。', SRC[BRA], start_precision=EX, end_precision=EX)
# Bundu
ev('Malick Sy\'s settlement in Bundu', '马利克·西定居本杜', 'evt.unification', 1690, 1690, [(BUN, 'party', ST_)],
   'The tunka of Gajaaga gave the Torodbe cleric Malick Sy a village and then the land of Bundu, which he settled with Muslim immigrants from Futa Toro and beyond (c. 1690).',
   '加贾加通卡赐托罗德学者马利克·西一村，后赐本杜之地，其以来自富塔托罗等地之穆斯林移民充实之（约1690年）。', SRC[BUN])
ev('Bundu civil war of 1851–1854', '1851—1854年本杜内战', 'evt.civil_war', 1851, 1854, [(BUN, 'party', PH_)],
   'At Saada Amadi\'s death the Sisibe branches fought over the succession; al-Hajj Umar took over the country with the support of people and aristocracy, and many Fulbe left for Nioro.',
   '萨达·阿马迪死后西西贝诸支争位；哈只乌马尔得民众与贵族支持夺取其国，众多富尔贝人迁往尼奥罗。', SRC[BUN], end_precision=EX)
ev('French settlement of Bundu (1858)', '法国对本杜之安排（1858年）', 'evt.treaty', 1858, 1858, [(BUN, 'affected', EN_)],
   'After Umar\'s defeat at Médine, Bokar Saada, almamy by French support, took control with French arms and Bundu "came definitively under French control" (EB 1911; D2 a).',
   '乌马尔败于梅迪纳后，借法国支持为阿尔马米之博卡尔·萨达凭法国兵力掌控全境，本杜“终归法国控制”（1911年不列颠百科；D2 a）。', SRC[BUN])

# ------------------------------------------------------------------ 9. records (exclusions.csv): S297 C007, C023, C048, C058, C072; S302 noticed; D3 a
XS = []
G1 = ('carried to the adds batch S3-G13-G1 after B11 (S303 D3 a)', '移交B11之后之增补批次S3-G13-G1（S303 D3 a）')
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Kingdom of Gajaaga (Galam) on the upper Senegal (before 1000–1858), with its provinces Gooy and Kamera', '塞内加尔河上游之加贾加王国（加拉姆，1000年以前—1858年）及其古伊与卡梅拉二省',
         1000, 1858, CE, EX, 'defer', BUN,
         'Tested on I4 and V1–V3 (S297 C007): the Soninke Bacili tunkas, tributary to Mali to 1506 and nominally to the Denianke, the strongest state of the upper '
         'Senegal in the mid-17th century, with French forts from 1700; the two tunkas of Gooy and Kamera competed for the throne (1833–1841) and the French treated '
         'with each (1844), a division within the reigning house (S284 R3 a); France annexed half of Gooy and protected the rest (1858). Passes I1–I3 with French '
         'records from the 17th century, but no dated tunka list was found (enwiki, WorldStatesmen): ' + G1[0],
         '依I4与V1—V3检验（S297 C007）：索宁克巴西利氏诸通卡，至1506年向马里纳贡，名义上臣属德尼扬凯，17世纪中叶为塞内加尔河上游最强之国，1700年起有法国堡垒；古伊与卡梅拉二通卡争位'
         '（1833—1841年），法国分别与之订约（1844年），属统治家族内部之分（S284 R3 a）；法国兼并古伊之半并保护其余（1858年）。具17世纪起之法国记载，符合I1—I3，然未见有年代之通卡王表'
         '（英文维基、WorldStatesmen）：' + G1[1], ';'.join((W, SV))),
        ('Kingdom of Khasso (Xaaso) at Médine and Kouniakary (c. 1681–1880)', '梅迪纳与库尼亚卡里之哈索王国（约1681—1880年）', 1681, 1880, CI, EX, 'defer', BUN,
         'Tested on I4 and V1–V3 (S297 C007): the Fula fankamala of Khasso, independent after Toumbifara (1681), the strongest state of the upper Senegal under Séga '
         'Doua and his brothers (to 1796), then split into five states (Dembaya the strongest); French protection over the "Khasso Confederation" with the fort of '
         'Médine (1855), French Sudan from 1880. Passes I1–I3 with a dated list from c. 1690 (WorldStatesmen); its fragmentation after 1796 and the end under R3 to '
         'be set: ' + G1[0],
         '依I4与V1—V3检验（S297 C007）：哈索之富拉凡卡马拉，通比法拉之战（1681年）后独立，塞加·杜阿及其兄弟时（至1796年）为塞内加尔河上游最强之国，其后分为五国（以登巴亚为最强）；'
         '法国以梅迪纳堡保护“哈索联盟”（1855年），1880年起属法属苏丹。具约1690年起有年代之王表（WorldStatesmen），符合I1—I3；1796年后之分裂及依R3之终止待定：' + G1[1], ';'.join((W, SV, WSN))),
        ('Kingdom of Niumi (Barra) at the mouth of the Gambia (15th century – 1897)', '冈比亚河口之纽米王国（巴拉，15世纪—1897年）', 1455, 1897, CE, EX, 'defer', KAA,
         'Tested on I4 and V1–V3 (S297 C023): the mansa of Niumi, recorded by Cadamosto (1455), chosen in rotation from seven towns of the Jamme, Maane and Sonko '
         'clans, tributary at times to the Serer and Wolof states; ceded the Ceded Mile (1826), fought the Barra War (1831–1832) and accepted a British protectorate '
         '(January 1897). Passes I1–I3 with a dated list from 1686 (enwiki "Kingdom of Niumi"): ' + G1[0],
         '依I4与V1—V3检验（S297 C023）：纽米曼萨，卡达莫斯托有载（1455年），由詹梅、马内与松科三氏七镇轮流推选，时向塞雷尔与沃洛夫诸国纳贡；割让“割让英里”（1826年），经巴拉战争'
         '（1831—1832年），接受英国保护（1897年1月）。具1686年起有年代之王表（英文维基《纽米王国》），符合I1—I3：' + G1[1], ';'.join((W, SV))),
        ('Mandinka kingdoms of the Gambia without a dated succession: Kombo, Wuli, Kiang and Badibu before the Rip (15th–19th centuries)', '无有年代继承之冈比亚曼丁卡诸王国：孔博、乌利、基昂与里普之前之巴迪布（15—19世纪）',
         1450, 1897, CE, EX, 'i4', KAA,
         'Tested on I4 (S297 C023): Kombo is named by Jobson (1621) and Coelho (1688), but its kings (Jatta and Bojang in rotation) are dated only from 1840; Wuli and '
         'Kiang have no enwiki article and no list; Badibu was in Saloum\'s orbit until Maba took it (1861; the Rip, X1301). No dated succession in the sources read '
         '(S303)',
         '依I4检验（S297 C023）：孔博见于乔布森（1621年）与科埃略（1688年），然其诸王（贾塔与博让二氏轮流）仅1840年起有年代；乌利与基昂无英文维基条目亦无王表；巴迪布在萨卢姆势力范围'
         '内，至马巴取之（1861年；里普，X1301）。所读资料中无有年代之继承（S303）', ';'.join((W, SV))),
        ('Member kingdoms of Kaabu (Jimara, Sama and Pachana; Kantora, Tumana, Mana and the later mansayas)', '卡布之成员王国（吉马拉、萨马与帕查纳；坎托拉、图马纳、马纳及后起诸曼萨亚）',
         1537, 1867, CI, EX, 'i5_v3', KAA,
         'Tested on V1–V3 (S297 C023; I5 v1.12): the mansayas each had a mansa and a tata, but the mansaba of Kansala, chosen in rotation from the three major '
         'mansayas, could raise their armies, and the mansa of Sankolé collected taxes for the whole; members of the confederation (S297 §4), not states of their own '
         'before 1867 (S303)',
         '依V1—V3检验（S297 C023；I5 v1.12）：诸曼萨亚各有曼萨与塔塔堡，然坎萨拉之曼萨巴由三大曼萨亚轮流推选，可调诸曼萨亚之军，桑科莱之曼萨为全境征税；为联邦之成员（S297 §4），'
         '1867年前非独立国家（S303）', ';'.join((W, SV, FW))),
        ('Kingdom of Kasa (Kasanga) on the lower Casamance (15th century – 1830)', '卡萨芒斯河下游之卡萨王国（卡桑加，15世纪—1830年）', 1450, 1830, CE, EX, 'i4', KAA,
         'Tested on I4 (S297 C023): the Mandinkised kingdom of the Bainuk at Brikama, holding the river trade with the Portuguese in the 15th–16th centuries; only '
         'Mansa Tamba (war with the lançados 1570–1590) is named and dated; a rump state until the Balanta destroyed Brikama (1830). No dated succession (S303)',
         '依I4检验（S297 C023）：布里卡马之曼丁卡化巴伊努克王国，15—16世纪掌与葡萄牙人之河上贸易；仅曼萨坦巴（与兰萨多斯交战1570—1590年）有名有年；残存至巴兰塔人毁布里卡马（1830年）。'
         '无有年代之继承（S303）', ';'.join((W, SV))),
        ('Kingdom of Fuladu of Alfa Molo and Musa Molo (1867–1903)', '阿尔法·莫洛与穆萨·莫洛之富拉杜王国（1867—1903年）', 1867, 1903, EX, EX, 'defer', KAA,
         'Tested on I1 and R3 (S297 C072): the Fula state founded on the ruins of Kaabu after Kansala, reorganised into five provinces with its capital at Ndorna '
         '(1874); Musa Molo, backed by the French in the succession, conquered Niani and Kantora, conceded half his taxes and a French resident at Hamdallaye, and led '
         '3,000 people into British territory when the French moved against him (May 1903). Passes I1–I3 (Alfa Molo, Bakari Demba, Musa Molo); its end under R3 '
         '(treaty 1883, resident) to be set: ' + G1[0],
         '依I1与R3检验（S297 C072）：坎萨拉之战后建于卡布废墟上之富拉国家，改组为五省，1874年定都恩多尔纳；穆萨·莫洛争位时得法国支持，征服尼亚尼与坎托拉，让出半数赋税并许法国驻扎官驻'
         '哈姆达拉耶，法国对之用兵时率3,000人入英国领地（1903年5月）。符合I1—I3（阿尔法·莫洛、巴卡里·登巴、穆萨·莫洛）；依R3之终止（1883年条约、驻扎官）待定：' + G1[1], ';'.join((W, SV))),
        ('Rising and state of Mahmadu Lamine Drame (1885–1887)', '马赫马杜·拉明·德拉梅之起事与政权（1885—1887年）', 1885, 1887, EX, EX, 'i3', BUN,
         'Tested on I3 (S297 C072): the Tijani marabout took Bulibani (February 1886), besieged Bakel (April 1886), killed the almamy of Bundu (July 1886) and '
         'reorganised his state at Diana, which the French burned (December 1886); driven to Toubakouta and killed by Musa Molo\'s men (9 December 1887). No stable '
         'territory held for about a year (S303)',
         '依I3检验（S297 C072）：此提加尼派马拉布特取布利巴尼（1886年2月），围巴克尔（1886年4月），杀本杜阿尔马米（1886年7月），于迪亚纳重组政权，为法国所焚（1886年12月）；退至图巴库塔，'
         '为穆萨·莫洛部众所杀（1887年12月9日）。未稳定控制领土约一年（S303）', ';'.join((W, SV, IS))),
        ('Emirate of Adrar (c. 1740–1909)', '阿德拉尔埃米尔国（约1740—1909年）', 1740, 1909, CI, EX, 'defer', TRA,
         'Tested on I1 and I4 (S297 C058): the Hassani emirate of the Adrar plateau (the Awlad Yahya bin Uthman), emirs dated from 18..–1828 (WorldStatesmen), the base '
         'of Shaykh Ma al-Aynin\'s resistance; Gouraud took Atar (1908) and received its submission (French protectorate 9 January 1909). No enwiki article ("Emirate '
         'of Adrar" redirects to "Colonial Mauritania"); passes I1–I3: ' + G1[0],
         '依I1与I4检验（S297 C058）：阿德拉尔高原之哈桑尼埃米尔国（阿瓦拉德叶海亚·本·奥斯曼），埃米尔自18..—1828年起有年代（WorldStatesmen），为谢赫马·艾宁抵抗之根据地；古罗取阿塔尔'
         '（1908年）并受其降（1909年1月9日法国保护）。无英文维基条目（“阿德拉尔埃米尔国”重定向至《殖民地毛里塔尼亚》）；符合I1—I3：' + G1[1], ';'.join((W, SV, WM))),
        ('Emirate of Tagant (the Idaw Ish, c. 1580–1905)', '塔甘特埃米尔国（伊道伊什，约1580—1905年）', 1580, 1905, CI, EX, 'defer', BRA,
         'Tested on I1 and I4 (S297 C058): the Idaw Ish confederation of the Tagant plateau, emirs dated from c. 1730 (WorldStatesmen), split into the Abakak and '
         'Shratit lineages (1820); besieged by the Brakna in the 18th century; French protectorate 1905 (Coppolani killed at Tidjikja). No enwiki article; passes I1–I3: '
         + G1[0],
         '依I1与I4检验（S297 C058）：塔甘特高原之伊道伊什联盟，埃米尔自约1730年起有年代（WorldStatesmen），1820年分为阿巴卡克与什拉提特二支；18世纪遭布拉克纳围攻；1905年法国保护'
         '（科波拉尼死于提吉克贾）。无英文维基条目；符合I1—I3：' + G1[1], ';'.join((W, SV, WM))),
        ('Saharan caravan towns of Mauritania (Oualata, Tichitt, Ouadane, Chinguetti) and the Awlad Mbarek of the Hodh (17th–19th centuries)', '毛里塔尼亚撒哈拉商队城镇（瓦拉塔、提希特、瓦丹、欣盖提）与胡德之阿瓦拉德姆巴雷克（17—19世纪）',
         1600, 1912, CE, EX, 'i5_v3', TRA,
         'Tested on I1 and V3 (S297 C048): towns of scholars and merchants under their own shaykhs and assemblies, tributary to the Hassani emirates (Adrar, Tagant, '
         'the Awlad Mbarek) and the Kunta; the Awlad Mbarek, driven to the Hodh by the Brakna, are named without a dated succession. No external action of their own '
         '(S303)',
         '依I1与V3检验（S297 C048）：由本地谢赫与会议治理之学者与商人城镇，向哈桑尼诸埃米尔国（阿德拉尔、塔甘特、阿瓦拉德姆巴雷克）及昆塔纳贡；为布拉克纳逐至胡德之阿瓦拉德姆巴雷克仅有其名，'
         '无有年代之继承。无自主对外行动（S303）', ';'.join((W, SV))),
        ('Lebou republic of Cap-Vert (c. 1790–1857)', '佛得角莱布共和国（约1790—1857年）', 1790, 1857, CI, EX, 'defer', None,
         'Tested on I1–I3 (noticed in S302): Dial Diop led the Lebou and the marabouts who had fled Cayor to declare independence (1790); after twenty years of war '
         'Cayor recognised it (1812) and Diop was proclaimed serigne; the serigne, the diaraf and two assemblies governed until the French occupied Dakar (1857). '
         'Passes I1–I3 by enwiki ("Lebu people"); its list of serignes to be found: ' + G1[0],
         '依I1—I3检验（S302所见）：迪亚尔·迪奥普率莱布人及自卡约尔逃来之马拉布特宣布独立（1790年）；经二十年战争卡约尔承认之（1812年），迪奥普被推为塞林；塞林、迪亚拉夫与两会议治理，'
         '至法国占领达喀尔（1857年）。依英文维基（《莱布人》）符合I1—I3；塞林名单待寻：' + G1[1], ';'.join((W, SV))),
        ('Shaikh Amadou Ba\'s Madiyankobe movement (1868–1875)', '谢赫阿马杜·巴之马迪扬科贝运动（1868—1875年）', 1868, 1875, EX, EX, 'i3', JOL,
         'Tested on I3 (noticed in S302): the Tijani mahdi of Futa Toro, exiled after the cholera of 1868, allied with Lat Dior at Mékhé (1869), moved through Futa and '
         'into Jolof (1870), where he made the buurba convert and ruled through him (S302: inside the Jolof Empire, P00661), and was killed after Samba Sadio (1875). '
         'Before Jolof a mobile following without territory held for about a year (S303)',
         '依I3检验（S302所见）：富塔托罗之提加尼派马赫迪，1868年霍乱后被逐，于梅凯与拉特·迪奥尔结盟（1869年），转经富塔入沃洛夫（1870年），迫布尔巴皈依并借其统治（S302：在沃洛夫帝国P00661内），'
         '桑巴萨迪奥之战后被杀（1875年）。入沃洛夫前为无领土之流动追随者，未控制领土约一年（S303）', ';'.join((W, SV)))]:
    kw = dict(related_polity_id=rel_) if rel_ else {}
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              reason_en=ren, reason_zh=rzh, source=src, **kw))

# ------------------------------------------------------------------ 10. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TE = g('C', 'Standard Sahelian iron, horses, cotton weaving and earthen building of the period.', '当时萨赫勒通行之铁器、马匹、棉织与土坯建筑。')
TF = g('C', 'Firearms bought from Europeans beside the standard Sahelian crafts.', '自欧洲人购入之火器，兼当时萨赫勒通行之工艺。')
TN = g('C', 'Camel and horse nomadism, tents and wells of the western Sahara.', '西撒哈拉之骆驼与马匹游牧、帐篷与水井。')
CAST = g('C', 'A stratified society of nobles, free men, castes and slaves.', '贵族、自由民、种姓与奴隶分层之社会。')
MOOR = g('C', 'Warrior, zawaya, tributary and slave ranks.', '武士、扎瓦亚、纳贡者与奴隶诸等级。')
ISL = g('C', 'Islamic scholarship of the region.', '区域通行之伊斯兰学术。')
RT = {
  GFU: [CC(L('pastoral and raiding economy.', '游牧与劫掠经济。'), g('B', 'A cavalry army that threatened Mali\'s western routes.', '威胁马里西部商路之骑兵。'), L('Tenguella\'s syncretic appeal.', '滕盖拉之混融号召。'), TE,
           L('a migrating chieftaincy.', '迁徙中之酋邦。'), ORDY),
        CC(g('B', 'Gold, hides and horses; tribute from many states.', '黄金、皮革与马匹；多国纳贡。'), g('A', 'Conquered Futa Toro and broke Jolof\'s hold on the valley.', '征服富塔托罗，打破沃洛夫对河谷之控制。'),
           g('C', 'Koli remembered in the oral epics.', '科利见于口传史诗。'), TE, g('C', 'A satigi approved by the batu Fuuta.', '经巴图富塔认可之萨蒂吉。'), CAST),
        CC(g('B', 'Control of the river mouth and caravan routes.', '控制河口与商路。'), g('B', 'Cayor added to the tributaries.', '卡约尔列为纳贡国。'), ORDY, TE,
           g('C', 'Royal control loose and decentralised.', '王权松弛而分散。'), CAST),
        CC(g('C', 'Atlantic trade disrupted by war.', '大西洋贸易为战乱所扰。'), g('C', 'Civil wars and the Char Bouba war.', '内战与沙尔布巴战争。'), g('C', 'The Torodbe clerics gaining ground.', '托罗德学者势力渐长。'), TF,
           g('D', 'No rule of succession; civil wars.', '无继承规则；内战。'), CAST),
        CC(g('C', 'Moorish raids on the farmers.', '摩尔人劫掠农民。'), g('D', 'Satigis made and unmade by the Moors.', '萨蒂吉由摩尔人废立。'), ORDY, TF,
           g('D', 'Satigis in bewildering succession.', '萨蒂吉更迭令人目眩。'), g('D', 'Farmers unprotected from raids.', '农民无以防御劫掠。'))],
  FTO: [CC(g('B', 'Duties imposed on the French river trade.', '对法国河上贸易征税。'), g('B', 'Defeated the Brakna and the Trarza.', '败布拉克纳与特拉尔扎。'),
           g('B', 'Mosques and a model for later jihads.', '清真寺与后世圣战之典范。'), TF, g('B', 'Clerical administration under an elected almamy.', '选任阿尔马米下之学者治理。'),
           g('B', 'Muslims protected from enslavement.', '穆斯林免于被奴役。')),
        CC(g('C', 'Floodplain farming and the gum trade.', '泛滥平原农耕与树胶贸易。'), g('C', 'Defensive wars with Bundu, Kaarta and the Moors.', '与本杜、卡尔塔及摩尔人之防御战。'), ISL, TF,
           g('D', 'Almamys made and unmade by the electors.', '阿尔马米由选王者废立。'), CAST),
        CC(g('C', 'Trade under French control on the river.', '河上贸易受法国控制。'), g('C', 'Checked a French column at Touldégal.', '于图尔代加尔挫法军一纵队。'), ISL, TF,
           g('D', 'Provinces lost to annexation.', '诸省因兼并而失。'), CAST),
        CC(g('C', 'Raids on caravans; cholera.', '劫掠商队；霍乱。'), g('C', 'Strongmen\'s wars.', '诸强人之战。'), g('C', 'Amadou Ba\'s revival movement.', '阿马杜·巴之复兴运动。'), TF,
           g('D', 'Long interregnums; nominal almamys.', '长期空位；名义阿尔马米。'), g('D', 'A quarter died of cholera; emigration east.', '四分之一死于霍乱；东迁。')),
        CC(g('C', 'Floodplain farming, emigration.', '泛滥平原农耕，人口外迁。'), g('C', 'Abdul Bokar\'s alliances with the Moors.', '阿卜杜勒·博卡尔与摩尔人结盟。'), ISL, TF,
           g('D', 'Almamys rarely chosen; power with the strongmen.', '阿尔马米罕选；权在强人。'), CAST)],
  KAA: [CC(g('B', 'Cloth currency, kola and the slave trade with the Portuguese.', '布币、可乐果与对葡萄牙人之奴隶贸易。'), g('B', 'Wars that supplied the Atlantic trade.', '为大西洋贸易提供奴隶之战争。'),
           g('B', 'Kora and griot traditions (tradition).', '科拉琴与格里奥传统（传说）。'), TF, g('C', 'A rotating mansaba over autonomous mansayas.', '轮流之曼萨巴统辖自治之诸曼萨亚。'), CAST),
        CC(g('C', 'The end of the slave trade; heavier taxes.', '奴隶贸易终止；赋税加重。'), g('C', 'Repulsed Fula armies at Berekolong.', '于贝雷科隆击退富拉军。'), ORDY, TF,
           g('C', 'Nyancho aristocracy squeezing peasants.', '尼扬乔贵族压榨农民。'), g('D', 'The Fula oppressed and extorted.', '富拉人受压迫勒索。')),
        CC(g('C', 'Trade disrupted by war.', '贸易为战乱所扰。'), g('D', 'Destroyed at Kansala.', '于坎萨拉覆灭。'), ORDY, TF, g('D', 'Provinces in revolt.', '诸省叛乱。'), g('D', 'Ethnic and religious civil war.', '族群与宗教内战。'))],
  TRA: [CC(L('pastoralism and the horma.', '游牧与霍尔马税。'), g('C', 'Won the Char Bouba war with the Brakna.', '与布拉克纳胜沙尔布巴战争。'), ISL, TN, g('C', 'An emir over warrior and zawaya lineages.', '埃米尔统辖武士与扎瓦亚家族。'), MOOR),
        CC(g('B', 'Taxes on the gum trade of Saint-Louis.', '征圣路易树胶贸易之税。'), g('B', 'Raided and made kings south of the river.', '劫掠并废立河南之君。'), ISL, TN, g('C', 'Moroccan backing; disputed successions.', '摩洛哥支持；继承多争。'), MOOR),
        CC(g('B', 'Gum exports rising after the slave trade.', '奴隶贸易后树胶出口上升。'), g('C', 'Defeated by Futa Toro (1786).', '败于富塔托罗（1786年）。'), ISL, TN, g('C', 'Long reigns of the Umars.', '两乌马尔久治。'), MOOR),
        CC(g('B', 'Gum exports doubled in the 1830s.', '1830年代树胶出口倍增。'), g('C', 'Crushed by the French in 1825 and 1855–1858.', '1825年与1855—1858年为法国击溃。'), ISL, TF,
           g('C', 'Muhammad al-Habib\'s long reign.', '穆罕默德·哈比卜之久治。'), MOOR),
        CC(g('C', 'Gum rebate and arms trade.', '树胶回扣与军火贸易。'), g('C', 'Wars over the Chemama.', '争夺谢马马之战。'), ISL, TF, g('D', 'Emirs murdered in succession.', '诸埃米尔相继被杀。'), MOOR)],
  BUN: [CC(L('farming and trade routes.', '农耕与商路。'), g('C', 'Expanded south at the Mandinka\'s expense.', '向南侵夺曼丁卡之地。'), g('B', 'A refuge for persecuted Muslim scholars.', '受迫害穆斯林学者之避难所。'), TE,
           g('C', 'An interregnum threatened the state.', '空位威胁国家。'), CAST),
        CC(g('C', 'Trade on the gold and slave routes.', '黄金与奴隶商路之贸易。'), g('C', 'Raided by Moroccans and Moors.', '遭摩洛哥人与摩尔人劫掠。'), ISL, TF, g('B', 'Central authority restored.', '中央权力恢复。'), CAST),
        CC(g('B', 'Fine horses, cotton and indigo; exactions on travellers.', '良马、棉花与靛蓝；勒索旅人。'), g('C', 'Killed Abdul Kader at Gouriki.', '于古里基杀阿卜杜勒·卡德尔。'), ISL, TF,
           g('C', 'Sharia law; branch rivalries.', '沙里亚法；诸支相争。'), CAST),
        CC(g('C', 'Trade with the French forts.', '与法国诸堡贸易。'), g('C', 'Alliances against Kaarta.', '联合抗卡尔塔。'), ISL, TF, g('C', 'Disputed successions.', '继承多争。'), CAST),
        CC(g('D', 'War and famine devastated the economy.', '战争与饥荒毁坏经济。'), g('D', 'Taken over by al-Hajj Umar.', '为哈只乌马尔所夺。'), ISL, TF, g('D', 'Civil war; a ruler made by the French.', '内战；君主由法国扶立。'),
           g('D', 'Mass emigration east.', '大规模东迁。'))],
  BRA: [CC(L('pastoralism and the gum trade.', '游牧与树胶贸易。'), g('B', 'Invaded Trarza (1719).', '侵特拉尔扎（1719年）。'), ISL, TN, g('C', 'An emir of the Awlad Abdallah.', '阿瓦拉德阿卜杜拉之埃米尔。'), MOOR),
        CC(g('C', 'The gum trade on the middle river.', '中游树胶贸易。'), g('B', 'Drove the Awlad Mbarek to the Hodh.', '逐阿瓦拉德姆巴雷克至胡德。'), ISL, TN, g('C', 'Emirs of the founding lineage.', '开国家族之埃米尔。'), MOOR),
        CC(g('C', 'Gum trade with Saint-Louis.', '与圣路易之树胶贸易。'), g('C', 'Allied with Futa Toro and Trarza.', '与富塔托罗及特拉尔扎结盟。'), ISL, TF, g('C', 'A divided emirate in the 1840s.', '1840年代埃米尔国分裂。'), MOOR),
        CC(g('C', 'Gum rebate after 1858.', '1858年后之树胶回扣。'), g('C', 'Wars over the Chemama.', '争夺谢马马之战。'), ISL, TF, g('C', 'Long reign of Sidi Ali.', '西迪·阿里之久治。'), MOOR)]}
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
