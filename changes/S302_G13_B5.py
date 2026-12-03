"""S302 — S3-G13-B5: the Wolof and Serer kingdoms — the Kingdom of Waalo (P00610), the Jolof Empire (P00661) and the Kingdom of Jolof
(P00796), the Kingdom of Cayor (P00795), the Kingdom of Saloum (P00754); the Kingdom of Baol and the Kingdom of Sine added (S297 C044,
C017); Bethio and Biffeche, Namandirou (C037) and the Rip of Maba Diakhou Bâ (C070) tested. Standards v1.60.
Every ruler row checked against the English Wikipedia lists ("Waalo" § Kings, "List of rulers of the Jolof Empire", "Cayor" § List of
rulers, all after Stewart; "Damel"; "Baol" § List of kings; "Maad Saloum"; "Maad a Sinig"), the French Wikipedia ("Royaume du Baol",
"Royaume du Saloum", "Royaume du Sine") and an independent list: WorldStatesmen "Senegal Traditional States" (Jolof from c. 1670, Kayor
from 1697, Bawol from 1790, Waalo from 1674, Sin from 1837, Saalum from 1787), read 2026-11-25; Britannica ("Wolof empire", "Jolof kingdom",
"Baol") by search extract; for the ends V. Faye on Saloum (FASTEF/UCAD), Sarr's "Histoire du Sine-Saloum" annexes (IRD) and a Dakar
thesis on the Sine (memoireonline) by search extract.
Spans, a merge, a gap, re-phasing, dated attributes, per-phase measures, events, names, a personal union, records, relations and
ratings (rubric v2.1). No flags (none attested, §7c: the Cayor infobox flag is "reconstructed"); no administrations (W10: the French
colony and protectorates of Senegal are recorded X1264); no crosswalk (Cliopatria has no Senegambian layer before 1960).
PROPOSED 2026-11-25 (S302). Report notes/sessions/2026-11-25-S302-G13-B5.md. Templates: changes/S301_G13_B4.py, changes/S286_G12_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Jolof Empire and the Kingdom of Jolof: 'a' one polity, c. 1360–1890 (safe_merge of P00796 into P00661): the same Buurba line,
     title and heartland before and after Danki; the empire lost its vassals, and territorial loss does not split (§3.2; labels never
     decide) | 'b' two polities as now (P00661 1360–1549, P00796 1549–1890; succeeded_by).
  D2 Cayor in the 1860s: 'a' a gap 1864–1868: the French restored their appointee Ma-Dyodyo after Loro (January 1864), deposed him and
     annexed Cayor in five provinces (6 March 1865); Lat Dior returned with his army (1868), beat the French at Mékhé (1869) and was
     recognised (1870–1871): a second span 1868–1882 (§3.3) | 'b' one span 1549–1882 as now, the French years inside it.
  D3 The end of Saloum: 'a' 1887: Guédel Mbodj asked for the protectorate signed at Nioro (11 May 1887) and the French drove the Rip
     marabouts out (R3 a: the year the power first acted) | 'b' 1867 as now (Maba's death; no French act that year) | 'c' 1898 (the
     administrative reorganisation of Sine-Saloum).
  D4 The end of Sine: 'a' 1891: Mbacké Ndeb went to Saint-Louis and signed the protectorate (15 September 1891) to get French support
     against his rival, and the Sine-Saloum circle had a French administrator from 1890 (R3 a) | 'b' 1898: the French divided Sine into
     cantons at Mbacké Ndeb's death and made Kumba Ndoffene Fa Ndeb superior chief.
  D5 The end of Baol: 'a' 1890: the French deposed Teigne Thié Yacine Dior Galo and installed Tanor Goñ Dieng (R3 a: the protectorate
     treaty of 1883 first acted on) | 'b' 1894 (Tanor's death, not replaced) | 'c' 1883 (the treaty year).
  D6 The Rip of Maba Diakhou Bâ (1861–1887): 'a' recorded `defer` and carried to the adds batch S3-G13-G1 (as S301 D6 a) | 'b' added now
     (+1 polity, ~2 phases, ~4 rows).
Run from the repo root:  python changes/S302_G13_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S302')
DATE = '2026-11-25'
W = 'enwiki'
WAA, JOL, JOK, CAY, SAL = 'P00610', 'P00661', 'P00796', 'P00795', 'P00754'
GFU, FTO = 'P00769', 'P00894'
TAG = ('S3-G13-B5 (S302): ', 'S3-G13-B5（S302）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'

# ------------------------------------------------------------------ sources (2026-11-25)
S = dict(
    SW=('enwiki_senegambia_g13b5', 'English Wikipedia, "Waalo", "Brak (title)", "Bethio", "Biffeche", "Jolof Empire", "Kingdom of Jolof", "List of rulers of the '
        'Jolof Empire" (after Stewart 2006), "Namandirou", "Alboury Ndiaye", "Cayor", "Damel", "Lat Jor", "Battle of Danki", "Baol", "Teigne", "Kingdom of Sine", '
        '"Maad a Sinig", "Ama Joof Gnilane Faye Joof", "Kumba Ndoffene Famak Joof", "Saloum", "Maad Saloum", "Maba Diakhou Bâ", "Badibu", "Char Bouba war", '
        '"Battle of Dioubouldou", "Battle of Samba Sadio", "Battle of Fandane-Thiouthioune", "Battle of Logandème" (read through the API in the built-in browser, S302)',
        'https://en.wikipedia.org/wiki/Jolof_Empire',
        'Waalo: 52 braks after Stewart from N\'Dya-N\'Dya (1186), Naatago Tany 1287, French conquest 1855 (Dioubouldou, 25 February 1855). Jolof: Ndiadiane '
        'Ndiaye c. 1360 (Fage, Oliver), Namandirou conquered c. 1460, Sine and Saloum broke away 1520, Leele Fuli Fak killed at Danki (1549); the Kingdom of Jolof '
        'to Dodds\'s column (May 1890) and the protectorate. Cayor: Danki 1549, Amari Ngone Sobel the first damel-teigne, Lat Sukaabe (1697), Ma-Dyodyo installed '
        'by the French (1861), Cayor annexed in five provinces, Lat Jor\'s return (1868), Mékhé (8 July 1869), recognition (15 July 1870, treaty early 1871), '
        'the railway war and Samba Laobe installed (1883). Baol: list from Niokhor (c. 1550) to Tanor Gogne (to 3 July 1894). Sine: Maysa Wali c. 1350–1370, '
        'Fandane-Thiouthioune (18 July 1867). Saloum: Mbegane Ndour c. 1494, the Maad Saloum list, Maba\'s Rip (1861–1867).'),
    FW=('frwiki_senegambia_g13b5', 'French Wikipedia, "Royaume du Baol", "Royaume du Saloum", "Royaume du Sine", "Royaume du Cayor", "Waalo" (built-in browser, S302)',
        'https://fr.wikipedia.org/wiki/Royaume_du_Baol',
        'Baol: Faidherbe\'s peace treaty with the teigne (1859), the French protectorate by treaty with Teigne Thiéyacine Fall (1883), his deposition (1890), '
        'Tanor Gogne Dieng\'s death (3 July 1894); the teignes from 1790 as WorldStatesmen. Saloum: the protectorate treaty signed at Nioro du Rip (11 May 1887); '
        'the kings with their reign lengths (Balé Ndoungou 28 years from 1823, Niawout 5 from 1871, Sadiouka 3 from 1876, Guédel 17 from 1879). Sine: '
        'capital Mbissel, then Diakhao; the kings as WorldStatesmen.'),
    WS=('worldstatesmen_senegal_native', 'WorldStatesmen, "Senegal Traditional States": Jolof, Kayor, Bawol, Waalo, Sin (Sine), Saalum (built-in browser, S302)',
        'https://www.worldstatesmen.org/Senegal_native.html',
        'The independent list: Jolof from c. 1670 (French protectorate 3 June 1890); Kayor from 1697 (in the French colony 6 March 1865 – 12 February 1871 and '
        'from 1883, extinguished 6 October 1886); Bawol from 1790 (extinguished 3 July 1894); Waalo from 1674 with day dates from 1827 (extinguished February '
        '1855); Sin undated before 1837 (Kumba Ndofen Famak 1853 – 23 August 1871); Saalum from 1787 (Ma Ba Jaxa almaami "in rebellion" 1864–1867).'),
    BS=('britannica_wolof_states', 'Encyclopaedia Britannica, "Wolof empire", "Jolof kingdom", "Baol" (search extracts, S302)',
        'https://www.britannica.com/place/Wolof-empire',
        'Independent source: the Wolof empire (fl. c. 1200–c. 1600) developed satellite states in the 14th century, the most important Cayor; in the 15th century '
        'it was a powerful empire with the tributary state of Sine-Saloum on its border; the Jolof kingdom "in the 16th century split into the competing Wolof '
        'states of Walo, Kajor, Baol, Sine, and Salum"; Baol a satellite state in the 14th century, whose rulers withstood European conquest until the French '
        'occupation of the mid-19th century.'),
    SC=('senegal_protectorates_sine_saloum', 'V. Faye, "Les Français et le Saloum (1785–1914): des relations controversées" (FASTEF/UCAD, PDF); A. Sarr, "Histoire du '
        'Sine-Saloum" (BIFAN 46, annexes; IRD PDF); "Fiscalité et domination coloniale: l\'exemple du Sine (1859–1940)" (Dakar thesis, memoireonline); H. O. Idowu, '
        '"The establishment of protectorate administration in Senegal, 1890–1904" (JHSN 1968) (search extracts, S302)',
        'https://fastef.ucad.sn/liens/LIEN13/article_VFaye.pdf',
        'Independent sources for the ends: Saloum "conquered by the French in 1887 at the request of his Bour, Guedel Mbodj", in three stages (protectorate 1887, '
        'ratification 1891, reorganisation 1898); Mbacké Ndeb, seeking French support against his rival, signed the Sine treaty at Saint-Louis on 15 September '
        '1891; a further treaty with Guédel Mbodj on 28 November 1891; in 1890 "the annexed province of Walo" was French direct administration.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
d.add_term('titles', id='title.teigne', en='Teigne', zh='泰尼耶', note_en='King of Baol (Serer teeñ)', note_zh='包尔之王（塞雷尔语teeñ）', gender='m', source=W)
d.add_term('titles', id='title.maad_a_sinig', en='Maad a Sinig', zh='锡内玛德', note_en='King of Sine', note_zh='锡内之王', gender='m', source=W)
for f_ in [dict(id='place.lambaye', en='Lambaye', zh='兰巴耶', note_en='Royal town of the teignes of Baol', note_zh='包尔泰尼耶之王城',
                modern_en='Lambaye', modern_zh='兰巴耶', country='SEN'),
           dict(id='place.diakhao', en='Diakhao', zh='贾豪', note_en='Royal town of the kings of Sine (earlier Mbissel)', note_zh='锡内诸王之王城（更早在姆比塞尔）',
                modern_en='Diakhao', modern_zh='贾豪', country='SEN'),
           dict(id='place.ndiourbel', en='Ndiourbel', zh='恩久尔贝尔', note_en='First royal seat of Waalo, on the north bank of the Senegal (location approximate)',
                note_zh='瓦洛最早之王居，在塞内加尔河北岸（位置大致）', modern_en='Ndiourbel (Guribel)', modern_zh='恩久尔贝尔（古里贝尔）', country='MRT')]:
    d.add_term('places', source=W, **f_)
d.set_term('places', 'place.mboul', source=SW, reason='Mboul, the damels\' town east of Tivaouane, is not Mboro on the coast (enwiki "Cayor")',
           modern_en='Mboul', modern_zh='姆布尔', note_en='Royal town of the damels of Cayor, founded by Amari Ngone Sobel Fall', note_zh='卡约尔达梅尔之王城，阿马里·恩戈内·索贝尔·法尔所建')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {WAA: ';'.join((W, SW, WS, BS)), JOL: ';'.join((W, SW, WS, BS)), CAY: ';'.join((W, SW, WS, BS)), SAL: ';'.join((W, SW, FW, WS, SC))}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below), D1 a: the Jolof merge
for pid_ in (WAA, JOL, JOK, CAY, SAL):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# edit_ops.merge() also re-joins touching union_members ranges of other polities (S286 §8); neither polity is in a union, so the table is
# restored after the merge and those log rows dropped (the S286 safe_merge).
def safe_merge(keep, absorb, **kw):
    um = [dict(r) for r in d.t['union_members']]
    assert not any(r['polity_id'] in (keep, absorb) for r in um), (keep, absorb, 'in a union')
    n0 = len(d.log)
    d.merge(keep, absorb, **kw)
    d.t['union_members'] = um
    d.log[n0:] = [e for e in d.log[n0:] if e['op'] != 'join_union_member']
    k = 0
    for e in d.log:
        if e['session'] == d.session:
            k += 1; e['seq'] = str(k)
    d.seq = k

assert [(s['start'], s['end']) for s in d.spans(JOL)] == [('1360', '1549')]
assert [(s['start'], s['end']) for s in d.spans(JOK)] == [('1549', '1890')]
assert len(d.rulers(JOL)) == 12 and len(d.rulers(JOK)) == 28
d.delete_relation(JOL, JOK, 'succeeded_by', '1549', reason='D1 a (S302): the empire and the rump kingdom are one polity', source=SRC[JOL])
safe_merge(JOL, JOK, reason_en='D1 a (S302): the Jolof Empire and the Kingdom of Jolof are one polity: after Danki (1549) the same Buurba line, title, electors '
           'and heartland continued at Warxox while the vassal kingdoms (Cayor, Baol, Waalo, Sine, Saloum) went their own way; territorial loss does not split '
           '(§3.2; Denmark 1814, the Netherlands 1839), and the two articles are a historiographic division',
           reason_zh='D1 a（S302）：沃洛夫帝国与沃洛夫王国为同一政体：丹基之战（1549年）后同一布尔巴世系、王号、选王者与腹地于瓦尔霍霍延续，诸附庸王国（卡约尔、包尔、瓦洛、锡内、'
           '萨卢姆）各自独立；领土丧失不构成分立（§3.2；1814年丹麦、1839年荷兰），两条目之分仅为史学划分', source=SRC[JOL])
d.join_spans(JOL, source=SRC[JOL], reason='D1 a: the merged polities touch at 1549')
assert [(s['start'], s['end']) for s in d.spans(JOL)] == [('1360', '1890')], d.spans(JOL)

# ------------------------------------------------------------------ 2. labels and spans
d.set_polity(WAA, source=SRC[WAA], enwiki='Waalo', wikidata='Q206279', evidence_tier='A', founder_en='Barka Mbodj', founder_zh='巴尔卡·姆博吉')
d.set_polity(JOL, source=SRC[JOL], enwiki='Jolof Empire', wikidata='Q760893', evidence_tier='A', founder_en='Ndiadiane Ndiaye', founder_zh='恩迪亚迪亚内·恩迪亚耶')
d.set_polity(CAY, source=SRC[CAY], enwiki='Cayor', wikidata='Q1052040', evidence_tier='A', founder_en='Amary Ngoné Sobel Fall', founder_zh='阿马里·恩戈内·索贝尔·法尔')
d.set_polity(SAL, source=SRC[SAL], enwiki='Saloum', wikidata='Q1471373', evidence_tier='A', present_day_codes='SEN;GMB')

assert [(s['start'], s['end']) for s in d.spans(WAA)] == [('1287', '1855')]
d.set_span(WAA, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[WAA],
           note_en=TAG[0] + 'The Wolof kingdom of the brak on the lower Senegal: by tradition Ndiadiane Ndiaye arbitrated among the lamanes of Waalo and his half-brother '
           'Barka Mbodj was the first brak (enwiki); Stewart\'s list gives 1287 for Naatago Tany, Boulègue dates the founding about 1300 and Fage the king list to the '
           'second half of the 14th century. A vassal of the Jolof Empire from c. 1350 with its own succession and government (the Rus model, S30), independent after '
           'Danki (1549), though the brak sent symbolic tribute to the Buurba until 1715. The French settled at the river mouth (1638) and at Saint-Louis (1659); the '
           'Char Bouba war of the marabouts (1673–1677) briefly overthrew the aristocracy, and Moroccan and Trarza pressure moved the capital south of the river. Waalo '
           'held the estuary and dominated Cayor in the mid-18th century until its defeat by Cayor (1765); civil wars, Moorish raids and the marriage of the lingeer '
           'Njembot Mbodj to the emir of Trarza (1833) followed, the lingeers Njembot Mbodj (1820–1846) and Ndaté Yalla (1846–1855) holding real power beside the braks. '
           'Ends with Faidherbe\'s conquest: the Waalo-Trarza army was routed at Dioubouldou (25 February 1855), Nder was burned and Waalo annexed to the colony of '
           'Senegal (X1264). Evidence tier A (I4 v1.24): first contemporary record the Portuguese coastal trade of the 15th–16th centuries, within the first half '
           '(midpoint 1571).',
           note_zh=TAG[1] + '塞内加尔河下游布拉克之沃洛夫王国：依传说，恩迪亚迪亚内·恩迪亚耶为瓦洛诸拉马内仲裁，其异父兄弟巴尔卡·姆博吉为首任布拉克（英文维基）；斯图尔特王表以纳塔戈·塔尼'
           '为1287年，布莱格定建国约在1300年，费奇则定王表始于14世纪下半叶。约1350年起为沃洛夫帝国附庸，自有继承与政府（罗斯模式，S30），丹基之战（1549年）后独立，然至1715年布拉克仍向布尔巴'
           '象征性纳贡。法国人定居河口（1638年）与圣路易（1659年）；马拉布特之沙尔布巴战争（1673—1677年）一度推翻贵族，摩洛哥与特拉尔扎之压力迫使都城迁至河南。18世纪中叶瓦洛控制河口并'
           '压制卡约尔，至为卡约尔所败（1765年）；其后内战、摩尔人劫掠，林盖尔恩琼博特·姆博吉嫁特拉尔扎埃米尔（1833年），林盖尔恩琼博特·姆博吉（1820—1846年）与恩达特·亚拉（1846—1855年）'
           '于诸布拉克之旁掌实权。费代尔布征服而止：瓦洛—特拉尔扎联军溃于迪乌布尔杜（1855年2月25日），恩代尔被焚，瓦洛并入塞内加尔殖民地（X1264）。证据等级A（I4 v1.24）：最早同时代记载为'
           '15—16世纪葡萄牙沿海贸易，在前半期内（中点1571年）。')
d.set_span(JOL, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[JOL],
           note_en=TAG[0] + 'The Wolof state of the Buurba Jolof, between the Senegal and the Ferlo (D1 a: the empire and the rump kingdom are one polity). The semi-legendary '
           'Ndiadiane Ndiaye is placed c. 1360 (Fage, Oliver; c. 1350 in Stewart), when Jolof left Mali\'s sphere; by tradition the rulers between the Senegal and the '
           'Gambia submitted to him, more likely Jolof grew by conquest. In the 15th century it was a powerful empire (Britannica) over the vassal kingdoms of Waalo, '
           'Cayor, Baol, Sine and Saloum, conquered Namandirou (c. 1460) and the Mandinka states of the north bank of the Gambia, and met the Portuguese; Buumi Jelen '
           'sought their help after the Buurba was murdered (1489). Futa Toro fell to Koli Tenguella (c. 1513), Sine and Saloum broke away (1520), and at Danki (1549) '
           'Cayor killed Buurba Leele Fuli Fak: the vassals became independent and Jolof, cut off from the coast, a rump kingdom that kept the imperial title and '
           'prestige (Britannica: the kingdom "split into the competing Wolof states of Walo, Kajor, Baol, Sine, and Salum"). Civil wars from Batal (1693) to the '
           'mid-18th century, Trarza raids and the rule of the bergel Makura Niang (to c. 1848), invasions by Maba Diakhou Bâ (1865) and Shaikh Amadou Ba (1870–1875) '
           'followed; Alboury Ndiaye restored royal power from 1875. Ends when Dodds\'s column took Yang-Yang (May 1890), Alboury withdrew east and the French '
           'installed a buurba under a protectorate (3 June 1890; WorldStatesmen): R3 a. Evidence tier A (I4 v1.24): first contemporary record the Portuguese of the '
           '1450s (Cadamosto), within the first half (midpoint 1625).',
           note_zh=TAG[1] + '塞内加尔河与费尔洛之间沃洛夫布尔巴之国（D1 a：帝国与残余王国为同一政体）。半传说之恩迪亚迪亚内·恩迪亚耶约在1360年（费奇、奥利弗；斯图尔特作约1350年），时'
           '沃洛夫脱离马里势力范围；传说塞内加尔河与冈比亚河间诸王自愿臣服，实则更可能以征服扩张。15世纪为强盛帝国（不列颠百科），统辖瓦洛、卡约尔、包尔、锡内与萨卢姆诸附庸王国，征服纳曼'
           '迪鲁（约1460年）与冈比亚河北岸之曼丁卡诸国，并与葡萄牙人接触；布尔巴被弑后布米热伦求助于葡萄牙人（1489年）。富塔托罗为科利·滕盖拉所夺（约1513年），锡内与萨卢姆脱离（1520年），'
           '丹基之战（1549年）卡约尔杀布尔巴莱莱·富利·法克：诸附庸独立，沃洛夫失出海之路而为残余王国，仍保帝号与威望（不列颠百科：王国“分裂为瓦洛、卡约尔、包尔、锡内与萨卢姆诸相争之沃洛夫'
           '国家”）。其后自巴塔尔之战（1693年）至18世纪中叶内战不断，特拉尔扎劫掠，贝尔盖尔马库拉·尼昂当政（至约1848年），马巴·迪亚胡·巴（1865年）与谢赫阿马杜·巴（1870—1875年）入侵；'
           '1875年起阿尔布里·恩迪亚耶重振王权。多兹之军取扬扬（1890年5月），阿尔布里东撤，法国立布尔巴并设保护国（1890年6月3日；WorldStatesmen）而止：R3 a。证据等级A（I4 v1.24）：最早同时代'
           '记载为1450年代之葡萄牙人（卡达莫斯托），在前半期内（中点1625年）。')

# --- D2 a: Cayor's gap 1864–1868
assert [(s['start'], s['end']) for s in d.spans(CAY)] == [('1549', '1882')]
d.set_span(CAY, 1, start_precision=EX, end_precision=EX, certainty=PR, source=SRC[CAY],
           note_en=TAG[0] + 'The Wolof kingdom of the damel, the largest of the states that broke from Jolof: Dece Fu Njogu\'s son Amari Ngone Sobel Fall, with his uncle '
           'Niokhor Ndiaye of Baol, killed the Buurba at Danki (1549), became damel and also teigne of Baol (the first damel-teigne), founded Mboul and repulsed Jolof\'s '
           'attempts at reconquest. The marabout war of the 1670s overthrew and killed damels; Lat Sukaabe Fall, teigne of Baol, took Cayor (1697), imposed the Geej '
           'matrilineage and armed a slave army with firearms; Cayor annexed Baol under Maysa Tende until 1756, warred with Waalo, Jolof and the Trarza, and Amari '
           'Ngone Ndela destroyed the Futa Toro army at Bunxoy. Faidherbe supported the marabouts of Ndiambour (1859); the French invaded and installed Ma-Dyodyo '
           '(May 1861), the nobility enthroned Lat Dior (1862), and after Loro (January 1864) the French restored Ma-Dyodyo, then deposed him and annexed Cayor in '
           'five provinces (6 March 1865; WorldStatesmen): the span ends 1864 (D2 a). Evidence tier A (I4 v1.24): Cadamosto recorded the title damel in the 1450s; '
           'Portuguese and French records from the 16th century.',
           note_zh=TAG[1] + '达梅尔之沃洛夫王国，脱离沃洛夫诸国中最大者：德切·富·恩焦古之子阿马里·恩戈内·索贝尔·法尔与其舅包尔之尼奥霍尔·恩迪亚耶于丹基杀布尔巴（1549年），为达梅尔并兼'
           '包尔泰尼耶（首位达梅尔-泰尼耶），建姆布尔，屡挫沃洛夫之反攻。1670年代马拉布特战争推翻并杀害达梅尔；包尔泰尼耶拉特·苏卡贝·法尔取卡约尔（1697年），立格吉母系，以火器武装奴隶军；'
           '迈萨·滕德时卡约尔兼并包尔至1756年，与瓦洛、沃洛夫及特拉尔扎交战，阿马里·恩戈内·恩德拉于本霍伊歼富塔托罗之军。费代尔布支持恩甘布尔之马拉布特（1859年）；法国入侵并立马迪奥迪奥'
           '（1861年5月），贵族拥立拉特·迪奥尔（1862年），洛罗之战（1864年1月）后法国复立马迪奥迪奥，旋废之并将卡约尔并为五省（1865年3月6日；WorldStatesmen）：第一时段止于1864年（D2 a）。'
           '证据等级A（I4 v1.24）：卡达莫斯托于1450年代记达梅尔之号；16世纪起有葡萄牙与法国记载。')
d.add_gap(CAY, last_year=1864, resume_year=1868, source=SRC[CAY],
          reason_en='D2 a (S302): the French restored their appointee Ma-Dyodyo (January 1864), deposed him and annexed Cayor (6 March 1865 – 12 February 1871, WorldStatesmen); '
          'Lat Dior returned with his army in 1868',
          reason_zh='D2 a（S302）：法国复立其所立之马迪奥迪奥（1864年1月），旋废之并兼并卡约尔（1865年3月6日—1871年2月12日，WorldStatesmen）；拉特·迪奥尔于1868年率军归国',
          note_en='After a gap (1864–1868: Cayor annexed to the colony of Senegal in five provinces under French-appointed chiefs, X1264), Lat Dior returned with his '
          'ceddo army (1868) after the death of Maba, allied with Shaikh Amadou Ba and beat the French at Mékhé (8 July 1869); the French recognised him as damel '
          '(15 July 1870) and confirmed it by treaty (early 1871; 12 February 1871, WorldStatesmen) (D2 a: the same kingdom and title, §3.3). ' + TAG[0] +
          'Lat Dior broke with Amadou Ba, helped the French destroy him at Samba Sadio (1875), held Baol (1873–1874) and opposed the Dakar–Saint-Louis railway '
          'from 1881. Ends when the French drove him out (December 1882) and the governor installed Amari Ngoné Fall (January 1883) and then Samba Laobe Fall, who '
          'reigned under their protection (R3 a: the treaty first acted on; V1). Nominal end: 1886 (Samba Laobe Fall killed at Tivaouane, 6 October 1886; Lat '
          'Dior killed at Dekhelé, December 1886; the provinces under Demba War Sall, president of the Cayor confederation, to 1902).',
          note_zh='经中断（1864—1868年：卡约尔并入塞内加尔殖民地为五省，由法国所委首领治理，X1264）后，马巴死后拉特·迪奥尔率其切多军归国（1868年），与谢赫阿马杜·巴结盟，于梅凯败法军'
          '（1869年7月8日）；法国承认其为达梅尔（1870年7月15日）并以条约确认（1871年初；WorldStatesmen作1871年2月12日）（D2 a：同一王国与王号，§3.3）。' + TAG[1] +
          '拉特·迪奥尔与阿马杜·巴决裂，助法国于桑巴萨迪奥歼之（1875年），据包尔（1873—1874年），1881年起反对达喀尔—圣路易铁路。法国逐之（1882年12月），总督立阿马里·恩戈内·法尔'
          '（1883年1月）及其后在其保护下在位之桑巴·拉奥贝·法尔而止（R3 a：条约首次付诸实施；V1）。名义终止：1886年（桑巴·拉奥贝·法尔于蒂瓦瓦内被杀，1886年10月6日；拉特·迪奥尔战死于'
          '德凯莱，1886年12月；诸省由卡约尔联盟主席登巴·瓦尔·萨尔治理至1902年）。')
d.set_span(CAY, 2, end_precision=EX, certainty=PR, source=SRC[CAY])
assert [(s['start'], s['end']) for s in d.spans(CAY)] == [('1549', '1864'), ('1868', '1882')], d.spans(CAY)

# --- D3 a: Saloum to 1887
assert [(s['start'], s['end']) for s in d.spans(SAL)] == [('1494', '1867')]
d.set_span(SAL, 1, end=1887, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[SAL],
           note_en=TAG[0] + 'The Serer kingdom of the Maad Saloum, between the Saloum and the Gambia: Mbegane Ndour, a Guelowar from Sine, defeated the marabout Ali '
           'Elibana at Njop in the salt country of Mbey (c. 1494; 1493 in the king list) and renamed it Kahone; Latmenge Dielene built a centralised state of '
           'provinces, and by 1566 Saloum reached the north bank of the Gambia and took tribute from Niumi and Niani; Portuguese sources call it Borçalo (Almada, '
           '1594). The salt trade and the Gambia ports made it one of the wealthiest states of the region; the French treaty of 1785, Faidherbe\'s expedition and '
           'the fort at Kaolack (1859) followed. Maba Diakhou Bâ\'s jihad from the Rip took most of Saloum (1861–1867), the French recognising him as almamy of '
           'Saloum (1864), while the Maad Fakha Fall held his court (§3.3a: no gap); Maba was killed in Sine (1867). Ends with the protectorate that Guédel Mbodj asked '
           'for against the Rip marabouts, signed at Nioro (11 May 1887), when the French drove out Saer Maty Bâ and began to rule Saloum (D3 a, R3 a: "conquered by '
           'the French in 1887 at the request of his Bour", Faye; ratified 1891, reorganised 1898). Nominal end: 1969 (death of the last Maad Saloum, Fode N\'Gouye '
           'Joof; the title restored as a traditional office in 2017). Evidence tier A (I4 v1.24): first contemporary record 16th century (Portuguese reports; '
           'Almada, 1594), within the first half (midpoint 1690).',
           note_zh=TAG[1] + '萨卢姆河与冈比亚河之间萨卢姆玛德之塞雷尔王国：来自锡内之盖洛瓦尔人姆贝甘·恩杜尔于姆贝伊盐区之恩乔普败马拉布特阿里·埃利巴纳（约1494年；王表作1493年），改名'
           '卡奥内；拉特门盖·迪耶伦建立分省之集权国家，至1566年萨卢姆达冈比亚河北岸，向纽米与尼亚尼收贡；葡萄牙史料称之为博尔萨洛（阿尔马达，1594年）。盐业与冈比亚河港口使其成为区域内最'
           '富之国之一；其后有1785年法国条约、费代尔布远征与考拉克要塞（1859年）。马巴·迪亚胡·巴自里普发动之圣战夺取萨卢姆大部（1861—1867年），法国承认其为萨卢姆阿尔马米（1864年），而玛德'
           '法卡·法尔仍维持朝廷（§3.3a：不算中断）；马巴战死于锡内（1867年）。盖德尔·姆博吉为抗里普马拉布特请求之保护条约于尼奥罗签订（1887年5月11日），法国逐萨埃尔·马蒂·巴并开始统治'
           '萨卢姆而止（D3 a，R3 a：“1887年应其布尔之请为法国所征服”，法耶；1891年批准，1898年改组）。名义终止：1969年（末代萨卢姆玛德福德·恩古耶·乔夫卒；2017年复为传统职位）。证据等级A'
           '（I4 v1.24）：最早同时代记载为16世纪（葡萄牙记载；阿尔马达，1594年），在前半期内（中点1690年）。')

# --- new polities: the Kingdom of Baol (D5 a) and the Kingdom of Sine (D4 a)
BAO_SRC = ';'.join((W, SW, FW, WS, BS))
SIN_SRC = ';'.join((W, SW, FW, WS, SC))
BAO = d.add_polity(
    fields=dict(name_en='Kingdom of Baol', name_zh='包尔王国', region_id='reg.west_africa', present_day_codes='SEN', founder_en='Amary Ngoné Sobel Fall',
                founder_zh='阿马里·恩戈内·索贝尔·法尔', evidence_tier='A', enwiki='Baol', wikidata='Q807068'),
    spans=[dict(start=1549, end=1890, start_precision=EX, end_precision=EX, certainty=PR, source=BAO_SRC,
                note_en=TAG[0] + 'The Wolof and Serer kingdom of the teigne between Cayor and Sine, with its royal town at Lambaye and ports at Portudal and Mbour (S297 C044): '
                'a satellite of the Wolof empire from the 14th century (Britannica), its teigne Niokhor Ndiaye helped his nephew Amari Ngone Sobel Fall win at Danki '
                '(1549), after which Baol was independent and Amari, at his uncle\'s death, the first damel-teigne. The two kingdoms were in personal union at times '
                '(U, §3.2) and often at war: Lat Sukaabe, teigne of Baol, took Cayor (1697); Cayor annexed Baol in the 18th century until it regained its independence '
                '(1756); Lat Dior held it in 1873–1874. Faidherbe\'s peace treaty (1859) allowed the French a fort at Saly, and the teigne Thié Yacine Dior Galo signed '
                'a protectorate treaty (1883). Ends when the French deposed him after the troubles of 1890 and installed Tanor Goñ Dieng, "entirely won over to the '
                'French" (frwiki; D5 a, R3 a: the treaty first acted on). Nominal end: 1894 (Tanor Goñ Dieng died on 3 July 1894 and was not replaced; Baol divided '
                'into two provinces). Evidence tier A (I4 v1.24): the Portuguese traded on its coast from the 15th century; Almada (1594) and the French records of '
                'the 17th century, within the first half (midpoint 1720).',
                note_zh=TAG[1] + '卡约尔与锡内之间泰尼耶之沃洛夫—塞雷尔王国，王城在兰巴耶，港口在波尔图达尔与姆布尔（S297 C044）：14世纪起为沃洛夫帝国之附属（不列颠百科），其泰尼耶'
                '尼奥霍尔·恩迪亚耶助其甥阿马里·恩戈内·索贝尔·法尔胜于丹基（1549年），此后包尔独立，其舅死后阿马里为首位达梅尔-泰尼耶。两国时以君合相连（§3.2）而屡相攻伐：包尔泰尼耶拉特·'
                '苏卡贝取卡约尔（1697年）；18世纪卡约尔兼并包尔，至其复独立（1756年）；拉特·迪奥尔于1873—1874年据之。费代尔布之和约（1859年）准法国于萨利建堡，泰尼耶蒂耶·亚辛·迪奥尔·'
                '加洛签保护条约（1883年）。1890年动乱后法国废之，立“完全倒向法国”之塔诺尔·戈尼·让而止（法文维基；D5 a，R3 a：条约首次付诸实施）。名义终止：1894年（塔诺尔·戈尼·让1894年'
                '7月3日卒，未再立；包尔分为两省）。证据等级A（I4 v1.24）：15世纪起葡萄牙人于其沿岸贸易；阿尔马达（1594年）与17世纪法国记载，在前半期内（中点1720年）。')],
    phases=[P(1549, 1593, 'Danki and the first damel-teigne', '丹基之战与首位达梅尔-泰尼耶',
              'From Danki (1549): Niokhor Ndiaye and his nephew Amari Ngone Sobel Fall, teigne and damel of Cayor at once, until Amari\'s death (1593).',
              '自丹基之战（1549年）起：尼奥霍尔·恩迪亚耶及其甥阿马里·恩戈内·索贝尔·法尔，后者兼卡约尔达梅尔，至阿马里去世（1593年）止。'),
            P(1593, 1697, 'The teignes of the 17th century', '17世纪诸泰尼耶',
              'From Mamalik Thioro (1593): the teignes of the Fall line at Lambaye, the horse trade of the coast, the marabout war, until Lat Sukaabe took Cayor (1697).',
              '自马马利克·蒂奥罗（1593年）起：兰巴耶法尔系诸泰尼耶，沿海马匹贸易，马拉布特战争，至拉特·苏卡贝取卡约尔（1697年）止。'),
            P(1697, 1756, 'Lat Sukaabe and the hegemony of Cayor', '拉特·苏卡贝与卡约尔之霸权',
              'From Lat Sukaabe\'s conquest of Cayor (1697): the damel-teigne\'s firearms and slave army, Baol at its greatest extent, then Cayor\'s annexation of Baol, '
              'until Baol regained its independence (1756).',
              '自拉特·苏卡贝征服卡约尔（1697年）起：达梅尔-泰尼耶之火器与奴隶军，包尔疆域极盛，其后为卡约尔所兼并，至包尔复独立（1756年）止。'),
            P(1756, 1809, 'Restored Baol', '复国之包尔',
              'From the restoration (1756): M\'Bissan N\'Della and Ma-Kodu Kumba, Amari Ngone Ndela Diaring as damel-teigne, Mbacké-Baol founded (1789), until the end of '
              'his second reign (1809).',
              '自复国（1756年）起：姆比桑·恩德拉与马科杜·昆巴，阿马里·恩戈内·恩德拉·贾林为达梅尔-泰尼耶，建姆巴凯-包尔（1789年），至其第二次在位结束（1809年）止。'),
            P(1809, 1859, 'The teignes of the early 19th century', '19世纪前期诸泰尼耶',
              'From Thié Yassin Dieng (1809): short and contested reigns, Biram Fatma and Maysa Tende Jor as damel-teignes, the groundnut trade, until Faidherbe\'s '
              'treaty (1859).',
              '自蒂耶·亚辛·让（1809年）起：诸王在位短促而多争，比拉姆·法特马与迈萨·滕德·迪奥尔为达梅尔-泰尼耶，花生贸易，至费代尔布条约（1859年）止。'),
            P(1859, 1890, 'Faidherbe\'s treaty to the deposition', '自费代尔布条约至废黜',
              'From the peace treaty with Faidherbe (1859): the war with Cayor over the Ndiambour revolt, Lat Dior\'s rule (1873–1874), the protectorate treaty (1883), '
              'until the French deposed Thié Yacine Dior Galo (1890).',
              '自与费代尔布议和（1859年）起：因恩甘布尔叛乱与卡约尔交战，拉特·迪奥尔之治（1873—1874年），保护条约（1883年），至法国废蒂耶·亚辛·迪奥尔·加洛（1890年）止。')],
    ratings={}, source=BAO_SRC, reason_en='S297 C044 add: the Kingdom of Baol (D5 a, to 1890)')
SIN = d.add_polity(
    fields=dict(name_en='Kingdom of Sine', name_zh='锡内王国', region_id='reg.west_africa', present_day_codes='SEN', founder_en='Maysa Wali Jaxateh Manneh',
                founder_zh='迈萨·瓦利·贾哈特·曼内', evidence_tier='A', enwiki='Kingdom of Sine', wikidata='Q862467'),
    spans=[dict(start=1350, end=1891, start_precision=CI, end_precision=EX, certainty=DI, source=SIN_SRC,
                note_en=TAG[0] + 'The Serer kingdom of the maad a sinig on the north bank of the Saloum delta (S297 C017): by Serer tradition Maysa Wali, of the Guelowar '
                'matrilineage driven from Kaabu, was elected and crowned by the council of lamanes (c. 1350–1370) and the Guelowar–Serer kings ruled from Mbissel and '
                'later Diakhao. A vassal of the Jolof Empire, as Britannica\'s "tributary state of Sine-Saloum" (Serer tradition denies any tribute), until Sine and '
                'Saloum broke away (1520). The Portuguese of the 15th century called it the kingdom of Barbaçim, from "Bur-ba-Sine". More than fifty kings were crowned '
                'between 1350 and 1969; they are dated only from c. 1825 (Ama Joof Gnilane Faye Joof). Kumba Ndoffene Famak Joof fought the French at Logandème (1859) '
                'and defeated and killed Maba Diakhou Bâ at Fandane-Thiouthioune (1867); succession wars followed his death (1871). Ends when Mbacké Ndeb, seeking French '
                'support against his rival, signed the protectorate treaty at Saint-Louis (15 September 1891), with a French administrator over the Sine-Saloum circle '
                'from 1890 (D4 a, R3 a). Nominal end: 1969 (death of the last Maad a Sinig, Mahecor Joof; the French made the kings superior chiefs of cantons from '
                '1898; the title restored as a traditional office in 2019). Evidence tier A (I4 v1.24): first contemporary record Cadamosto (1455), within the first '
                'half (midpoint 1620).',
                note_zh=TAG[1] + '萨卢姆三角洲北岸锡内玛德之塞雷尔王国（S297 C017）：依塞雷尔传说，自卡布被逐之盖洛瓦尔母系之迈萨·瓦利由拉马内议事会推选加冕（约1350—1370年），盖洛瓦尔—'
                '塞雷尔诸王先居姆比塞尔，后居贾豪。为沃洛夫帝国附庸，即不列颠百科所谓“锡内—萨卢姆纳贡国”（塞雷尔传说否认纳贡），至锡内与萨卢姆脱离（1520年）。15世纪葡萄牙人称之为巴尔巴辛'
                '王国，源自“布尔-巴-锡内”。1350年至1969年间加冕之王逾五十位，约1825年（阿马·乔夫·尼拉内·法耶·乔夫）起方有年代。昆巴·恩多费内·法马克·乔夫于洛甘代姆抗法（1859年），于凡丹—'
                '蒂乌蒂乌内败杀马巴·迪亚胡·巴（1867年）；其死后（1871年）继承战争不断。姆巴凯·恩德布为求法国支持对抗其对手，于圣路易签保护条约（1891年9月15日），而锡内—萨卢姆区自1890年已有'
                '法国行政官（D4 a，R3 a）。名义终止：1969年（末代锡内玛德马埃科尔·乔夫卒；1898年起法国以诸王为州之高级首领；2019年复为传统职位）。证据等级A（I4 v1.24）：最早同时代记载为卡达'
                '莫斯托（1455年），在前半期内（中点1620年）。')],
    phases=[P(1350, 1520, 'Maysa Wali and Jolof overlordship', '迈萨·瓦利与沃洛夫宗主权',
              'From Maysa Wali\'s coronation (c. 1350, tradition): the Guelowar–Serer kings at Mbissel, the council of lamanes, the Portuguese "Barbacins", until Sine '
              'and Saloum broke away from Jolof (1520).',
              '自迈萨·瓦利加冕（约1350年，传说）起：姆比塞尔之盖洛瓦尔—塞雷尔诸王，拉马内议事会，葡萄牙人所称“巴尔巴辛人”，至锡内与萨卢姆脱离沃洛夫（1520年）止。',
              long_=('the kings of this period are not dated', '此期诸王无年代')),
            P(1520, 1825, 'The independent Guelowar kingdom', '独立之盖洛瓦尔王国',
              'From the break with Jolof (1520): the undated Guelowar kings of the Joof and Faye houses, the move to Diakhao, Mbegane Ndour\'s line in Saloum, until the '
              'accession of Ama Joof Gnilane Faye Joof (c. 1825).',
              '自脱离沃洛夫（1520年）起：乔夫与法耶两家无年代之盖洛瓦尔诸王，迁都贾豪，萨卢姆之姆贝甘·恩杜尔一系，至阿马·乔夫·尼拉内·法耶·乔夫即位（约1825年）止。',
              long_=('no dated king or datable turning point is known before the 19th century', '19世纪以前无有年代之王或可定之转折')),
            P(1825, 1871, 'Ama Joof and Kumba Ndoffene Famak', '阿马·乔夫与昆巴·恩多费内·法马克',
              'From the coronation of Ama Joof Gnilane Faye Joof (c. 1825): the regency of Ama Kumba Mbodj, Kumba Ndoffene Famak\'s war with the French at Logandème (1859) '
              'and his victory over Maba (1867), until his death (23 August 1871).',
              '自阿马·乔夫·尼拉内·法耶·乔夫加冕（约1825年）起：阿马·昆巴·姆博吉摄政，昆巴·恩多费内·法马克于洛甘代姆抗法（1859年）并胜马巴（1867年），至其去世（1871年8月23日）止。'),
            P(1871, 1891, 'The succession wars and the protectorate', '继承战争与保护国',
              'From Kumba Ndoffene Famak\'s death (1871): seven kings in sixteen years, Amadi Baro killed by Mbacké Mak (1884), Mbacké Ndeb\'s accession (1887), until the '
              'treaty of Saint-Louis (1891).',
              '自昆巴·恩多费内·法马克去世（1871年）起：十六年间七王，阿马迪·巴罗为姆巴凯·马克所杀（1884年），姆巴凯·恩德布即位（1887年），至圣路易条约（1891年）止。')],
    ratings={}, source=SIN_SRC, reason_en='S297 C017 add: the Kingdom of Sine (D4 a, to 1891)')
for p_ in (BAO, SIN):
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
SRC[BAO], SRC[SIN] = BAO_SRC, SIN_SRC
ALL = (WAA, JOL, CAY, SAL, BAO, SIN)

# relations
d.delete_relation(SAL, JOL, 'vassal_of', '1494', reason='Saloum broke away with Sine in 1520 (enwiki "Jolof Empire"); enwiki "Saloum" says the kingdom was never part '
                  'of the empire: re-entered 1494–1520 as disputed', source=SRC[SAL])
d.add_relation(SAL, JOL, 'vassal_of', start='1494', end='1520', certainty=DI, source=SRC[SAL],
               note_en='Britannica: Sine-Saloum a tributary of the Wolof empire in the 15th century; enwiki "Saloum": the kingdom itself was never part of the empire',
               note_zh='不列颠百科：锡内—萨卢姆于15世纪为沃洛夫帝国之纳贡国；英文维基《萨卢姆》：王国本身从未属帝国')
d.add_relation(SIN, JOL, 'vassal_of', start='1350', end='1520', certainty=DI, source=SIN_SRC,
               note_en='Tribute recognised by Diouf and Britannica, denied by Serer tradition; Sine and Saloum broke away in 1520',
               note_zh='迪乌夫与不列颠百科承认其纳贡，塞雷尔传说否认；锡内与萨卢姆于1520年脱离')
d.add_relation(BAO, JOL, 'split_from', start='1549', source=BAO_SRC, note_en='Battle of Danki', note_zh='丹基之战')

# personal union of Cayor and Baol (§3.2): the damel-teignes named in both lists
U_CB = d.add_union('Cayor and Baol under the damel-teigne', '达梅尔-泰尼耶治下之卡约尔—包尔联合', [
    (CAY, 1560, 1593, 'Amari Ngone Sobel Fall', '阿马里·恩戈内·索贝尔·法尔'), (BAO, 1560, 1593, 'Amari Ngone Sobel Fall', '阿马里·恩戈内·索贝尔·法尔'),
    (CAY, 1697, 1719, 'Lat Sukaabe Fall', '拉特·苏卡贝·法尔'), (BAO, 1697, 1719, 'Lat Sukaabe Fall', '拉特·苏卡贝·法尔'),
    (CAY, 1787, 1809, 'Biram Fatim Penda and Amari Ngone Ndela', '比拉姆·法蒂姆·彭达与阿马里·恩戈内·恩德拉'),
    (BAO, 1787, 1809, 'Biram Fatim Penda and Amari Ngone Ndela', '比拉姆·法蒂姆·彭达与阿马里·恩戈内·恩德拉'),
    (CAY, 1825, 1832, 'Biram Fatma', '比拉姆·法特马'), (BAO, 1825, 1832, 'Biram Fatma', '比拉姆·法特马'),
    (CAY, 1842, 1854, 'Maysa Tende Jor', '迈萨·滕德·迪奥尔'), (BAO, 1842, 1854, 'Maysa Tende Jor', '迈萨·滕德·迪奥尔'),
    (CAY, 1860, 1860, 'Ma-Kodu Kumba Yande', '马科杜·昆巴·扬德'), (BAO, 1860, 1860, 'Ma-Kodu Kumba Yande', '马科杜·昆巴·扬德'),
    (CAY, 1873, 1874, 'Lat Dior', '拉特·迪奥尔'), (BAO, 1873, 1874, 'Lat Dior', '拉特·迪奥尔')], source=';'.join((W, SW, FW, WS)),
    note_en='The damel of Cayor elected or imposed as teigne of Baol: Amari Ngone Sobel Fall after his uncle\'s death, Lat Sukaabe, Biram Fatim Penda and Amari Ngone '
    'Ndela, Biram Fatma, Maysa Tende Jor, Ma-Kodu (1860) and Lat Dior; the two kingdoms kept their own electors and titles (§3.2). Years where the Cayor and Baol '
    'lists (enwiki, WorldStatesmen) agree; the "DT" marks of enwiki for Mamalik Thioro, Ma-Kodu Kumba (1719–1749) and Mawa are not confirmed by the Cayor lists',
    note_zh='卡约尔达梅尔被选或强立为包尔泰尼耶：其舅死后之阿马里·恩戈内·索贝尔·法尔、拉特·苏卡贝、比拉姆·法蒂姆·彭达与阿马里·恩戈内·恩德拉、比拉姆·法特马、迈萨·滕德·迪奥尔、马科杜'
    '（1860年）与拉特·迪奥尔；两国各保选王者与王号（§3.2）。年份取卡约尔与包尔王表（英文维基、WorldStatesmen）相合者；英文维基对马马利克·蒂奥罗、马科杜·昆巴（1719—1749年）与马瓦之'
    '“DT”标记，卡约尔王表未予印证')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[WAA] = d.rephase(WAA, [
    P(1287, 1350, 'The first braks', '早期诸布拉克',
      'From the traditional founding (1287, Stewart; c. 1300, Boulègue): Barka Mbodj\'s successors at Ndiourbel on the north bank, the three electors, until Jolof\'s '
      'overlordship (c. 1350).', '自传说之建国（1287年，斯图尔特；约1300年，布莱格）起：北岸恩久尔贝尔之巴尔卡·姆博吉后继诸王，三大选王者，至沃洛夫宗主权确立（约1350年）止。'),
    P(1350, 1549, 'Under Jolof overlordship', '沃洛夫宗主权下',
      'From the submission to the Buurba (c. 1350): braks of the Logar, Teedyek and Joos matrilineages, Buumi Jelen\'s alkaldes on the river, the Portuguese, until Danki '
      '(1549).', '自臣服布尔巴（约1350年）起：洛加尔、泰杰克与乔斯母系之诸布拉克，布米热伦于河上设关吏，葡萄牙人，至丹基之战（1549年）止。',
      long_=('the king list runs on without a datable turning point between the submission to Jolof and Danki', '自臣服沃洛夫至丹基，王表延续而无可定之转折')),
    P(1549, 1674, 'Independence and the French at the river mouth', '独立与河口之法国人',
      'From Danki (1549): braks of their own with symbolic tribute to the Buurba, the French at the river mouth (1638) and Saint-Louis (1659), the marabout war, until '
      'Nasr al-Din\'s death (1674).', '自丹基之战（1549年）起：自立之布拉克仅向布尔巴象征性纳贡，法国人至河口（1638年）与圣路易（1659年），马拉布特战争，至纳斯尔·丁去世（1674年）止。'),
    P(1674, 1765, 'The brak on the river', '布拉克称雄河上',
      'From the restoration after the marabout war (1674): the capital south of the river, Bethio\'s attempted secession (1724), the brak\'s hold on the estuary trade '
      'and over Cayor, until the defeat by Cayor (1765).',
      '自马拉布特战争后复辟（1674年）起：都城迁至河南，贝蒂奥图谋分立（1724年），布拉克控制河口贸易并压制卡约尔，至为卡约尔所败（1765年）止。'),
    P(1765, 1855, 'Civil wars, Trarza and the French', '内战、特拉尔扎与法国人',
      'From the defeat by Cayor (1765): civil wars and Moorish raids, the English slave exports of 1775, Dille Thiam\'s marabouts, the lingeers Njembot Mbodj and Ndaté '
      'Yalla and the Trarza marriage (1833), until Faidherbe\'s conquest (1855).',
      '自为卡约尔所败（1765年）起：内战与摩尔人劫掠，1775年英国人大批掳奴，迪勒·蒂亚姆之马拉布特，林盖尔恩琼博特·姆博吉与恩达特·亚拉及与特拉尔扎联姻（1833年），至费代尔布征服（1855年）止。')],
    source=SRC[WAA])
PH[JOL] = d.rephase(JOL, [
    P(1360, 1450, 'Ndiadiane Ndiaye and the making of the empire', '恩迪亚迪亚内·恩迪亚耶与帝国之形成',
      'From Ndiadiane Ndiaye (c. 1360): the confederacy of Wolof and Serer states under the Buurba, Jolof free of Mali, the vassal kingdoms from Waalo to Saloum, '
      'until the reign of N\'Dyelen Mbey Leeyti (c. 1450).', '自恩迪亚迪亚内·恩迪亚耶（约1360年）起：布尔巴统辖之沃洛夫与塞雷尔诸国联盟，沃洛夫脱离马里，自瓦洛至萨卢姆之附庸诸王国，'
      '至恩迪耶伦·姆贝伊·莱伊蒂之世（约1450年）止。'),
    P(1450, 1492, 'The conquests and the succession wars', '征服与争位之战',
      'From c. 1450: the conquest of Namandirou and the Gambia states, the Portuguese and their horses, the wars of five claimants, the murder of Birayma Kuran Kan '
      '(1489) and Jelen\'s embassy to Lisbon, until Bukaar Biye-Sungule (1492).',
      '自约1450年起：征服纳曼迪鲁与冈比亚诸国，葡萄牙人及其马匹，五位争位者之战，比拉伊马·库兰·坎被弑（1489年）与热伦出使里斯本，至布卡尔·比耶松古莱（1492年）止。'),
    P(1492, 1549, 'Bukaar Biye-Sungule and the break-up', '布卡尔·比耶松古莱与帝国瓦解',
      'From Bukaar Biye-Sungule (1492): an army of 100,000 foot and 10,000 horse, Futa Toro lost to Koli Tenguella (c. 1513), Sine and Saloum gone (1520), until Danki '
      '(1549).', '自布卡尔·比耶松古莱（1492年）起：步兵十万、骑兵一万，富塔托罗失于科利·滕盖拉（约1513年），锡内与萨卢姆脱离（1520年），至丹基之战（1549年）止。'),
    P(1549, 1693, 'The rump kingdom', '残余王国',
      'From Danki (1549): the regency of al-Buri Penda and Giran Buri Jeleen\'s civil war, nominal Denianke overlordship, failed wars to retake Cayor, Biram Penda '
      'Tabara against the marabouts of the 1670s, until Batal (1693).',
      '自丹基之战（1549年）起：布里·彭达摄政与吉兰·布里·耶伦之内战，丹尼扬克名义宗主权，收复卡约尔之战屡败，比拉姆·彭达·塔巴拉抗1670年代马拉布特，至巴塔尔之战（1693年）止。'),
    P(1693, 1763, 'The civil wars of the 18th century', '18世纪内战',
      'From Batal (1693): Bakar Penda Xole with the damel-teigne\'s army, Bakantam Ngaan, Alboury Jaxeer\'s move to Warxox, Bira Yamb Ndaw, the Buurba as damel of '
      'Cayor (1759–1760), until Mba Kompaas (1763).', '自巴塔尔之战（1693年）起：巴卡尔·彭达·霍莱借达梅尔-泰尼耶之军，巴坎坦·甘，阿尔布里·贾赫尔迁都瓦尔霍霍，比拉·扬布·恩道，'
      '布尔巴兼卡约尔达梅尔（1759—1760年），至姆巴·孔帕斯（1763年）止。'),
    P(1763, 1848, 'Trarza raids and the bergel', '特拉尔扎劫掠与贝尔盖尔',
      'From Mba Kompaas (1763): the Trarza raids and tribute (c. 1820), the war of the Futa Toro almamy against Cayor, the bergel Makura Niang ruling through the '
      'buurbas, until his death (c. 1848).', '自姆巴·孔帕斯（1763年）起：特拉尔扎之劫掠与纳贡（约1820年），富塔托罗阿尔马米攻卡约尔之战，贝尔盖尔马库拉·尼昂假诸布尔巴当政，至其去世'
      '（约1848年）止。'),
    P(1848, 1875, 'Succession wars, Maba and Amadou Ba', '争位之战、马巴与阿马杜·巴',
      'From c. 1848: the short reigns and foreign interventions, Maba Diakhou Bâ\'s invasion (1865) and the capital at Yang-Yang, Shaikh Amadou Ba\'s Islamisation of '
      'the state (1870–1875), until Samba Sadio (1875).', '自约1848年起：诸王在位短促与外部干预，马巴·迪亚胡·巴入侵（1865年）与迁都扬扬，谢赫阿马杜·巴使国家伊斯兰化（1870—1875年），'
      '至桑巴萨迪奥之战（1875年）止。'),
    P(1875, 1890, 'Alboury Ndiaye', '阿尔布里·恩迪亚耶',
      'From Samba Sadio (February 1875): Alboury Ndiaye\'s restored royal authority, the tata of Yang-Yang, the treaty of 1885 and the victory at Gile over Samba Laobe '
      '(1886), until Dodds\'s column (May 1890).', '自桑巴萨迪奥之战（1875年2月）起：阿尔布里·恩迪亚耶重振王权，扬扬之塔塔堡，1885年条约与基莱之战胜桑巴·拉奥贝（1886年），至多兹之军'
      '（1890年5月）止。')], source=SRC[JOL])
PH[CAY] = d.rephase(CAY, [
    P(1549, 1593, 'Amari Ngone Sobel Fall', '阿马里·恩戈内·索贝尔·法尔',
      'From Danki (1549): Amari Ngone Sobel Fall\'s new constitution and capital at Mboul, the personal union with Baol, the Jolof invasions repulsed, until his death '
      'after 44 years (1593).', '自丹基之战（1549年）起：阿马里·恩戈内·索贝尔·法尔之新制与新都姆布尔，与包尔之君合，屡挫沃洛夫入侵，至其在位44年后去世（1593年）止。'),
    P(1593, 1697, 'The Fall damels and the marabout war', '法尔系达梅尔与马拉布特战争',
      'From Samba Fall (1593): the damels of the Fall line, Yacine Bubu and the marabout Ndiaye Sall\'s revolt in the Tubenaan war (1670s), the Saloum invasion, '
      'until Lat Sukaabe (1697).', '自桑巴·法尔（1593年）起：法尔系诸达梅尔，亚辛·布布与马拉布特恩迪亚耶·萨尔于图贝南战争中起事（1670年代），萨卢姆入侵，至拉特·苏卡贝（1697年）止。'),
    P(1697, 1719, 'Lat Sukaabe', '拉特·苏卡贝',
      'From Lat Sukaabe\'s conquest (1697): the damel-teigne\'s centralised state and Geej matrilineage, the firearms army, the arrest of André Brüe, until his death '
      '(1719).', '自拉特·苏卡贝征服（1697年）起：达梅尔-泰尼耶之集权国家与格吉母系，火器军队，拘押安德烈·布吕，至其去世（1719年）止。'),
    P(1719, 1790, 'Maysa Tende and the succession wars', '迈萨·滕德与争位之战',
      'From Isa-Tende (1719): Baol annexed until 1756, the succession disputes of the 1750s, the wars with Waalo and Jolof and the Trarza tribute, the victory over '
      'Waalo (1765), until Amari Ngone Ndela (1790).', '自伊萨·滕德（1719年）起：兼并包尔至1756年，1750年代争位，与瓦洛及沃洛夫之战与对特拉尔扎纳贡，胜瓦洛（1765年），至阿马里·'
      '恩戈内·恩德拉（1790年）止。'),
    P(1790, 1855, 'Amari Ngone Ndela and the marabouts', '阿马里·恩戈内·恩德拉与马拉布特',
      'From Amari Ngone Ndela (1790): the defeat of Malamin Sarr\'s marabouts and of Futa Toro at Bunxoy, the Lebou secession on Cap-Vert, Biram Fatma and Maysa '
      'Tende Jor, until Birima Ngone Latir (1855).', '自阿马里·恩戈内·恩德拉（1790年）起：败马拉明·萨尔之马拉布特并于本霍伊败富塔托罗，佛得角莱布人分立，比拉姆·法特马与迈萨·滕德·'
      '迪奥尔，至比里马·恩戈内·拉蒂尔（1855年）止。'),
    P(1855, 1864, 'Faidherbe and the wars of the 1860s', '费代尔布与1860年代之战',
      'From Birima Ngone Latir (1855): the Ndiambour revolt backed by Faidherbe (1859), the railway treaty, the French invasion and Ma-Dyodyo (1861), Lat Dior\'s '
      'first reign and Ngolgol (1863), until Loro (January 1864).', '自比里马·恩戈内·拉蒂尔（1855年）起：费代尔布支持之恩甘布尔叛乱（1859年），铁路条约，法国入侵与马迪奥迪奥（1861年），'
      '拉特·迪奥尔首次在位与恩戈尔戈尔之战（1863年），至洛罗之战（1864年1月）止。',
      short=('the decade of war ended by the French annexation; the kingdom\'s last years before the gap', '以法国兼并告终之十年战争；中断前王国最后数年')),
    P(1868, 1882, 'Lat Dior', '拉特·迪奥尔',
      'From Lat Dior\'s return (1868): Mékhé (1869), recognition by the French (1870–1871), Samba Sadio (1875), Baol (1873–1874), the railway war from 1881, until his '
      'expulsion (December 1882).', '自拉特·迪奥尔归国（1868年）起：梅凯之战（1869年），法国承认（1870—1871年），桑巴萨迪奥之战（1875年），据包尔（1873—1874年），1881年起之铁路战争，'
      '至其被逐（1882年12月）止。')], source=SRC[CAY])
PH[SAL] = d.rephase(SAL, [
    P(1494, 1567, 'Mbegane Ndour and the unification', '姆贝甘·恩杜尔与统一',
      'From Mbegane Ndour\'s victory over Ali Elibana (c. 1494): Kahone, the Guelowar kings, Latmenge Dielene\'s provinces, the break with Jolof (1520), Lat Ciloor '
      'Bajaan on the Gambia, until Maléotane Diouf (1567).', '自姆贝甘·恩杜尔胜阿里·埃利巴纳（约1494年）起：卡奥内，盖洛瓦尔诸王，拉特门盖·迪耶伦之分省，脱离沃洛夫（1520年），拉特·'
      '奇洛尔·巴贾安至冈比亚河，至马莱奥塔内·乔夫（1567年）止。'),
    P(1567, 1689, 'Saloum on the Gambia', '冈比亚河上之萨卢姆',
      'From Maléotane Diouf (1567): tribute from Niumi and Niani, the ports of Kaur and Kassang, Almada\'s "Borçalo" (1594), the salt trade, until Amafal Fall (1689).',
      '自马莱奥塔内·乔夫（1567年）起：向纽米与尼亚尼收贡，考尔与卡桑诸港，阿尔马达之“博尔萨洛”（1594年），盐业贸易，至阿马法尔·法尔（1689年）止。'),
    P(1689, 1785, 'The Maad Saloum of the 18th century', '18世纪诸萨卢姆玛德',
      'From Amafal Fall (1689): the war with Cayor\'s marabouts, the Atlantic trade on the Gambia, short reigns of the 1760s and 1770s, until the trade treaty with '
      'France (1785).', '自阿马法尔·法尔（1689年）起：与卡约尔马拉布特之战，冈比亚河上之大西洋贸易，1760—1770年代诸王在位短促，至与法国订商约（1785年）止。'),
    P(1785, 1859, 'Between France and England', '介于法英之间',
      'From the French treaty (1785): English dominance of the Saloum market, the end of the slave trade and the power of the ceddo, Balé Ndoungou\'s long reign, '
      'until Faidherbe\'s expedition (1859).', '自法国条约（1785年）起：英国主导萨卢姆市场，奴隶贸易终止与切多势力，巴莱·东古之久治，至费代尔布远征（1859年）止。'),
    P(1859, 1887, 'Maba, the French and the protectorate', '马巴、法国人与保护国',
      'From Faidherbe\'s expedition and the fort at Kaolack (1859): Maba\'s jihad from the Rip (1861–1867), Fandane-Thiouthioune, Guédel Mbodj against Saer Maty, until '
      'the protectorate of Nioro (1887).', '自费代尔布远征与考拉克要塞（1859年）起：马巴自里普发动圣战（1861—1867年），凡丹—蒂乌蒂乌内之战，盖德尔·姆博吉抗萨埃尔·马蒂，至尼奥罗保护'
      '条约（1887年）止。')], source=SRC[SAL])

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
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

# --- Waalo: 44 legacy rows (enwiki "Waalo" after Stewart; WorldStatesmen from 1674); from 1780 WorldStatesmen's dates, Stewart's in the note
ST, STZ = 'enwiki (Stewart)', '英文维基（斯图尔特）'
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'
for rid, s, e in [('R023819', 1287, 1304), ('R023820', 1304, 1316), ('R023821', 1316, 1331), ('R023822', 1331, 1336), ('R023823', 1336, 1343),
                  ('R023824', 1343, 1348), ('R023825', 1348, 1355), ('R023826', 1355, 1367), ('R023827', 1367, 1380), ('R023828', 1380, 1381),
                  ('R023829', 1381, 1398), ('R023830', 1398, 1415), ('R023832', 1485, 1488), ('R023833', 1488, 1496), ('R023834', 1496, 1503),
                  ('R023835', 1503, 1508), ('R023836', 1508, 1519), ('R023837', 1519, 1531), ('R023838', 1531, 1542)]:
    chk(WAA, rid, s, e, DI, f'{ST} {s}–{e}', f'{STZ}作{s}—{e}年', 'title.brak')
chk(WAA, 'R023831', 1415, 1485, DI, f'{ST} 1415–1485, a reign of 70 years in the list', f'{STZ}作1415—1485年，王表中在位70年', 'title.brak')
chk(WAA, 'R023839', 1542, 1549, DI, f'{ST} 1542–1549; the brak at the time of Danki', f'{STZ}作1542—1549年；丹基之战时之布拉克', 'title.brak')
for rid, s, e, nen, nzh in [('R023840', 1549, 1552, '', ''), ('R023841', 1552, 1556, '', ''), ('R023842', 1556, 1563, '', ''), ('R023843', 1563, 1565, '', ''),
                            ('R023844', 1565, 1576, '', ''), ('R023845', 1576, 1640, '; a reign of 64 years in the list', '；王表中在位64年'),
                            ('R023846', 1640, 1674, '; the brak of the marabout war (enwiki)', '；马拉布特战争时之布拉克（英文维基）')]:
    chk(WAA, rid, s, e, DI, f'{ST} {s}–{e}{nen}', f'{STZ}作{s}—{e}年{nzh}', 'title.brak')
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R023847', 1674, 1708, EX, EX, PR, f'{ST} and {WW} 1674–1708', f'{STZ}与{WWZ}作1674—1708年'),
        ('R023848', 1708, 1733, EX, EX, PR, f'{ST} and {WW} 1708–1733', f'{STZ}与{WWZ}作1708—1733年'),
        ('R023849', 1733, 1734, EX, EX, PR, f'{ST} and {WW} 1733–1734 (Yerim Nadate Bubu)', f'{STZ}与{WWZ}作1733—1734年（耶里姆·纳达特·布布）'),
        ('R023850', 1734, 1735, EX, EX, PR, f'{ST} and {WW} 1734–1735', f'{STZ}与{WWZ}作1734—1735年'),
        ('R023851', 1735, 1735, EX, EX, DI, f'{ST} 1735, no. 41 in the list without an end; not in {WW}', f'{STZ}作1735年，王表第41位，无终年；{WWZ}未载'),
        ('R023852', 1735, 1736, EX, EX, PR, f'{ST} and {WW} 1735–1736 (Yerim Khode Fara Mboj)', f'{STZ}与{WWZ}作1735—1736年（耶里姆·霍德·法拉·姆博吉）'),
        ('R023853', 1736, 1780, EX, EX, PR, f'{ST} and {WW} 1736–1780 (Njak Xuri Yop)', f'{STZ}与{WWZ}作1736—1780年（恩贾克·胡里·约普）'),
        ('R023854', 1780, 1795, EX, CI, DI, f'{WW} 1780–1795?; {ST} 1780–1792', f'{WWZ}作1780—1795年？；{STZ}作1780—1792年'),
        ('R023855', 1795, 1805, CI, EX, DI, f'{WW} 1795–1805 (Njak Kumba Xuri Yay Mboj); {ST} 1792–1801', f'{WWZ}作1795—1805年（恩贾克·昆巴·胡里·亚伊·姆博吉）；{STZ}作1792—1801年'),
        ('R023856', 1805, 1810, EX, EX, DI, f'{WW} 1805–1810; {ST} 1801–1806', f'{WWZ}作1805—1810年；{STZ}作1801—1806年'),
        ('R023857', 1810, 1816, EX, EX, DI, f'{WW} 1810–1816 (Kuli Mbaaba Mboj); {ST} 1806–1812', f'{WWZ}作1810—1816年（库利·姆巴巴·姆博吉）；{STZ}作1806—1812年'),
        ('R023858', 1816, 1825, EX, EX, DI, f'{WW} 1816–1825 (Amar Faatim Mborso Mboj); {ST} 1812–1821; father of the lingeers Njembot Mbodj and Ndaté Yalla',
         f'{WWZ}作1816—1825年（阿马尔·法蒂姆·姆博尔索·姆博吉）；{STZ}作1812—1821年；林盖尔恩琼博特·姆博吉与恩达特·亚拉之父'),
        ('R023859', 1825, 1827, EX, EX, DI, f'{WW} 1825 – December 1827 (Yerim Mbañik Teg-Rella Mboj); {ST} 1821–1823', f'{WWZ}作1825年—1827年12月（耶里姆·姆巴尼克·泰格雷拉·姆博吉）；{STZ}作1821—1823年'),
        ('R023860', 1827, 1830, EX, EX, PR, f'{WW} December 1827 – 1830, first reign; {ST} one reign 1823–1837', f'{WWZ}作1827年12月—1830年，第一次；{STZ}作一次在位1823—1837年'),
        ('R023861', 1830, 1832, EX, EX, PR, f'{WW} 7 July 1830 – 1832 (Xerfi Xari Daaro), first reign; {ST} 1837–1840', f'{WWZ}作1830年7月7日—1832年（赫尔菲·哈里·达罗），第一次；{STZ}作1837—1840年'),
        ('R023862', 1840, 1855, EX, EX, C, f'{WW} November 1840 – February 1855 (Mö Mboj Maalik Mboj); {ST} 1840–1855; exiled after Dioubouldou',
         f'{WWZ}作1840年11月—1855年2月（默·姆博吉·马利克·姆博吉）；{STZ}作1840—1855年；迪乌布尔杜之战后被流放')]:
    chk(WAA, rid, s, e, cert, nen, nzh, 'title.brak', sp=sp, ep=ep)
for en, zh, s, e, nen, nzh in [
        ('Fara Penda Adam Sal', '法拉·彭达·亚当·萨尔', 1832, 1833, f'{WW} 1832–1833, second reign', f'{WWZ}作1832—1833年，第二次'),
        ('Kherfi Khari Daano', '赫尔菲·哈里·达诺', 1833, 1835, f'{WW} 21 July 1833 – 1835, second reign', f'{WWZ}作1833年7月21日—1835年，第二次'),
        ('Fara Penda Adam Sal', '法拉·彭达·亚当·萨尔', 1835, 1840, f'{WW} 1835 – 30 October 1840, third reign', f'{WWZ}作1835年—1840年10月30日，第三次')]:
    add(WAA, en, zh, s, e, PR, nen, nzh, 'title.brak', sp=EX, ep=EX)

# --- Jolof (D1 a): 12 + 28 legacy rows (enwiki "List of rulers of the Jolof Empire" after Stewart 2006; WorldStatesmen from c. 1670)
JL, JLZ = 'enwiki (Stewart)', '英文维基（斯图尔特）'
for rid, s, e, sp, ep, cert, nen, nzh, f in [
        ('R013478', 1360, 1370, CI, CI, DI, f'{JL} c. 1360 or c. 1350 – 1370; the semi-legendary founder, whose name means "catastrophe" in a Serer dialect', f'{JLZ}作约1360或约1350—1370年；半传说之开国者，其名于一种塞雷尔方言中意为“灾难”', dict(alt_name_en='Ndiadiane Ndiaye', alt_name_zh='恩迪亚迪亚内·恩迪亚耶')),
        ('R013479', 1370, 1390, CI, CI, DI, f'{JL} c. 1370–1390', f'{JLZ}作约1370—1390年', {}),
        ('R013480', 1390, 1420, CI, CI, DI, f'{JL} c. 1390–1420', f'{JLZ}作约1390—1420年', {}),
        ('R013481', 1420, 1440, CI, CI, DI, f'{JL} c. 1420–1440; Donelha credits Tyukuli N\'Diklam with the conquest of Namandirou (c. 1460, enwiki "Namandirou")', f'{JLZ}作约1420—1440年；多内利亚以纳曼迪鲁之征服（约1460年，英文维基《纳曼迪鲁》）归之于秋库利·恩迪克拉姆', {}),
        ('R013482', 1440, 1450, CI, CI, DI, f'{JL} c. 1440–1450', f'{JLZ}作约1440—1450年', {}),
        ('R013483', 1450, 1465, CI, CI, DI, f'{JL} c. 1450–1465', f'{JLZ}作约1450—1465年', {}),
        ('R013484', 1465, 1481, CI, CI, DI, f'{JL} c. 1465–1481; Biram Njeme Eler, who moved the capital to Thieung and took Namandirou and the Gambia states (enwiki)', f'{JLZ}作约1465—1481年；即比拉姆·恩杰梅·埃莱尔，迁都蒂昂并取纳曼迪鲁与冈比亚诸国（英文维基）', {}),
        ('R013485', 1481, 1488, CI, CI, DI, f'{JL} c. 1481–1488; won the succession war against Bokar Bige with Waalo\'s help', f'{JLZ}作约1481—1488年；得瓦洛之助胜博卡尔·比盖而继位', {}),
        ('R013486', 1488, 1489, CI, EX, DI, f'{JL} c. 1488–1492; deposed and murdered by the princes in 1489 (enwiki "Jolof Empire"; "Bur Birao" of the Portuguese), Buumi Jelen ruling in his name', f'{JLZ}作约1488—1492年；1489年为诸王子所废并杀（英文维基《沃洛夫帝国》；葡萄牙人所称“布尔·比拉奥”），布米热伦以其名义当政', {}),
        ('R013487', 1492, 1527, CI, CI, DI, f'{JL} c. 1492–1527', f'{JLZ}作约1492—1527年', {}),
        ('R013488', 1527, 1543, CI, CI, DI, f'{JL} c. 1527–1543', f'{JLZ}作约1527—1543年', {}),
        ('R013489', 1543, 1549, CI, EX, PR, f'{JL} c. 1543–1549; killed at Danki (1549)', f'{JLZ}作约1543—1549年；战死于丹基（1549年）', dict(alt_name_en='Léléfoulifak', alt_name_zh='莱莱富利法克')),
        ('R015446', 1549, 1566, CI, CI, DI, f'{JL} c. 1549–1566; the regent for Leele Fuli Fak\'s sons who kept the throne until Giran Buri Jeleen killed him (enwiki "Kingdom of Jolof")', f'{JLZ}作约1549—1566年；莱莱·富利·法克诸子之摄政，据位不还，至吉兰·布里·耶伦杀之（英文维基《沃洛夫王国》）', {}),
        ('R015447', 1566, 1597, CI, CI, DI, f'{JL} c. 1566–1597', f'{JLZ}作约1566—1597年', {}),
        ('R015448', 1597, 1605, CI, CI, DI, f'{JL} c. 1597–1605', f'{JLZ}作约1597—1605年', {}),
        ('R015449', 1605, 1649, CI, CI, DI, f'{JL} c. 1605–1649', f'{JLZ}作约1605—1649年', {}),
        ('R015450', 1649, 1670, CI, CI, DI, f'{JL} c. 1649–1670', f'{JLZ}作约1649—1670年', {}),
        ('R015451', 1670, 1711, CI, CI, PR, f'{JL} and {WW} c. 1670–c. 1711', f'{JLZ}与{WWZ}作约1670—约1711年', {}),
        ('R015452', 1711, 1721, CI, CI, PR, f'{JL} and {WW} c. 1711–c. 1721', f'{JLZ}与{WWZ}作约1711—约1721年', {}),
        ('R015453', 1721, 1740, CI, CI, PR, f'{JL} and {WW} c. 1721–c. 1740', f'{JLZ}与{WWZ}作约1721—约1740年', {}),
        ('R015454', 1740, 1748, CI, CI, PR, f'{JL} and {WW} c. 1740–c. 1748', f'{JLZ}与{WWZ}作约1740—约1748年', {}),
        ('R015455', 1748, 1750, CI, CI, PR, f'{JL} and {WW} c. 1748–c. 1750', f'{JLZ}与{WWZ}作约1748—约1750年', {}),
        ('R015456', 1750, 1755, CI, CI, PR, f'{JL} and {WW} c. 1750–c. 1755', f'{JLZ}与{WWZ}作约1750—约1755年', {}),
        ('R015457', 1755, 1763, CI, CI, DI, f'{JL} c. 1755–1763; {WW} c. 1755–1770?', f'{JLZ}作约1755—1763年；{WWZ}作约1755—1770年？', {}),
        ('R015458', 1763, 1800, CI, CI, DI, f'{JL} c. 1763–1800; {WW} 1770–1805 (Mba Kumpaas Njay)', f'{JLZ}作约1763—1800年；{WWZ}作1770—1805年（姆巴·昆帕斯·恩贾伊）', {}),
        ('R015459', 1800, 1818, CI, CI, DI, f'{JL} c. 1800–1818; {WW} 1805–1838; began paying tribute to the Trarza about 1820 (enwiki "Kingdom of Jolof")', f'{JLZ}作约1800—1818年；{WWZ}作1805—1838年；约1820年起向特拉尔扎纳贡（英文维基《沃洛夫王国》）', {}),
        ('R015460', 1818, 1838, CI, CI, DI, f'{JL} c. 1818–1838; {WW} 1838 only', f'{JLZ}作约1818—1838年；{WWZ}仅作1838年', {}),
        ('R015461', 1838, 1845, CI, EX, DI, f'{JL} c. 1838–1845; {WW} 1838–1851', f'{JLZ}作约1838—1845年；{WWZ}作1838—1851年', {}),
        ('R015462', 1845, 1847, EX, EX, DI, f'{JL} 1845–1847; {WW} 1851–1853', f'{JLZ}作1845—1847年；{WWZ}作1851—1853年', {}),
        ('R015463', 1847, 1849, EX, EX, DI, f'{JL} 1847–1849; {WW} 1853–1855', f'{JLZ}作1847—1849年；{WWZ}作1853—1855年', {}),
        ('R015464', 1849, 1849, EX, EX, DI, f'{JL} 1849; {WW} 1855; one of three buurbas of a year after the bergel Makura Niang\'s death', f'{JLZ}作1849年；{WWZ}作1855年；贝尔盖尔马库拉·尼昂死后一年之内三位布尔巴之一', {}),
        ('R015465', 1849, 1849, EX, EX, DI, f'{JL} 1849; {WW} 1855', f'{JLZ}作1849年；{WWZ}作1855年', {}),
        ('R015466', 1849, 1849, EX, EX, DI, f'{JL} 1849, followed by an interregnum (1849–1850); {WW} 1855', f'{JLZ}作1849年，其后空位（1849—1850年）；{WWZ}作1855年', {}),
        ('R015467', 1850, 1855, EX, EX, DI, f'{JL} 1850–1855; {WW} 1855', f'{JLZ}作1850—1855年；{WWZ}作1855年', {}),
        ('R015468', 1855, 1856, EX, EX, PR, f'{JL} 1855–1856; {WW} 1855', f'{JLZ}作1855—1856年；{WWZ}作1855年', {}),
        ('R015469', 1856, 1858, EX, EX, PR, f'{JL} 1856–1858; {WW} 1855–1858', f'{JLZ}作1856—1858年；{WWZ}作1855—1858年', {}),
        ('R015470', 1858, 1863, EX, EX, DI, f'{JL} 1858–1863; {WW} 1858–1862 as regent (Taanor Fatim Jeng)', f'{JLZ}作1858—1863年；{WWZ}作1858—1862年，为摄政（塔诺尔·法蒂姆·让）', {}),
        ('R015471', 1863, 1871, EX, EX, PR, f'{JL} 1863–1871; {WW} 1862–1871; driven into Bambuk by Maba (1865), moved the capital to Yang-Yang', f'{JLZ}作1863—1871年；{WWZ}作1862—1871年；为马巴逐至班布克（1865年），迁都扬扬', {}),
        ('R015472', 1871, 1875, EX, EX, DI, f'{JL} 1871–1875: Shaikh Amadou Ba of Futa Toro, who Islamised the state and took the title of buurba, killed at Samba Sadio (11 February 1875); not in {WW}', f'{JLZ}作1871—1875年：即富塔托罗之谢赫阿马杜·巴，使国家伊斯兰化并取布尔巴之号，战死于桑巴萨迪奥（1875年2月11日）；{WWZ}未载', dict(alt_name_en='Shaikh Amadou Ba', alt_name_zh='谢赫阿马杜·巴')),
        ('R015473', 1875, 1890, EX, EX, C, f'{JL} 1875 – May 1890; {WW} 1875 – 24 May 1890 (Al-Buuri Sènabu Njay); left for Futa Toro and Ségou, d. 1901 at Dosso', f'{JLZ}作1875年—1890年5月；{WWZ}作1875年—1890年5月24日（阿尔布里·塞纳布·恩贾伊）；赴富塔托罗与塞古，1901年卒于多索', dict(alt_name_en='Alboury Ndiaye', alt_name_zh='阿尔布里·恩迪亚耶'))]:
    chk(JOL, rid, s, e, cert, nen, nzh, 'title.bourba_jolof', sp=sp, ep=ep, **f)

# --- Cayor: 31 legacy rows (enwiki "Cayor" after Stewart; "Damel" after Boulègue for the 17th century; WorldStatesmen from 1697); 3 added; 1 deleted (D2 a)
CS, CSZ = 'enwiki "Cayor" (Stewart)', '英文维基《卡约尔》（斯图尔特）'
DM, DMZ = 'enwiki "Damel"', '英文维基《达梅尔》'
for rid, s, e, sp, ep, cert, nen, nzh, ren in [
        ('R015415', 1549, 1549, EX, EX, PR, f'{CS} 1549; acclaimed damel after Danki and killed when bulls stampeded at the celebrations (enwiki "Battle of Danki")', f'{CSZ}作1549年；丹基之战后被拥为达梅尔，庆典中为奔牛所杀（英文维基《丹基之战》）', None),
        ('R015416', 1549, 1593, EX, EX, PR, f'{CS} and {DM} 1549–1593; damel-teigne after his uncle\'s death (Baol c. 1560–1593)', f'{CSZ}与{DMZ}作1549—1593年；其舅死后为达梅尔-泰尼耶（包尔约1560—1593年）', ('Amary Ngoné Sobel Fall', '阿马里·恩戈内·索贝尔·法尔')),
        ('R015417', 1593, 1600, EX, CI, DI, f'{CS} and {DM} 1593–1600 (Massamba Tako)', f'{CSZ}与{DMZ}作1593—1600年（马桑巴·塔科）', None),
        ('R015418', 1600, 1610, CI, CI, DI, f'{CS} 1600–1610', f'{CSZ}作1600—1610年', None),
        ('R015419', 1610, 1640, CI, CI, DI, f'{CS} 1610–1640', f'{CSZ}作1610—1640年', None),
        ('R015420', 1640, 1647, CI, CI, DI, f'{CS} 1640–1647', f'{CSZ}作1640—1647年', None),
        ('R015421', 1647, 1664, CI, CI, DI, f'{CS} 1647–1664', f'{CSZ}作1647—1664年', None),
        ('R015422', 1664, 1681, CI, CI, DI, f'{CS} 1664–1681; {DM} ?–c. 1672 (Biram Yacine Bubu)', f'{CSZ}作1664—1681年；{DMZ}作？—约1672年（比拉姆·亚辛·布布）', None),
        ('R015423', 1681, 1683, CI, CI, DI, f'{CS} 1681–1683; {DM} c. 1672–1673 (Decce Maram Ngalgu), overthrown by Yacine Bubu and the marabout Ndiaye Sall', f'{CSZ}作1681—1683年；{DMZ}作约1672—1673年（德切·马拉姆·恩加尔古），为亚辛·布布与马拉布特恩迪亚耶·萨尔所推翻', None),
        ('R015424', 1683, 1684, CI, CI, DI, f'{CS} 1683–1684; {DM} 1673 (Ma Faly Gueye), killed by the marabouts six months after his accession', f'{CSZ}作1683—1684年；{DMZ}作1673年（马·法利·盖耶），即位六月后为马拉布特所杀', None),
        ('R015425', 1684, 1691, CI, CI, DI, f'{CS} 1684–1691; {DM} 1673–? (Makhourediah Jojo Juuf), brought in with Saloum\'s help against the marabouts', f'{CSZ}作1684—1691年；{DMZ}作1673—？年（马胡雷迪亚·乔乔·朱夫），借萨卢姆之助以抗马拉布特', None),
        ('R015426', 1691, 1693, CI, CI, DI, f'{CS} 1691–1693', f'{CSZ}作1691—1693年', None),
        ('R015427', 1693, 1693, CI, CI, DI, f'{CS} 1693', f'{CSZ}作1693年', None),
        ('R015428', 1693, 1697, CI, EX, DI, f'{CS} 1693–1697', f'{CSZ}作1693—1697年', None),
        ('R015429', 1697, 1719, EX, EX, C, f'{CS}, {DM} and {WW} 1697–1719; teigne of Baol who took Cayor', f'{CSZ}、{DMZ}与{WWZ}作1697—1719年；以包尔泰尼耶取卡约尔', None),
        ('R015430', 1719, 1748, EX, EX, C, f'{CS}, {DM} and {WW} 1719–1748; annexed Baol (enwiki "Cayor")', f'{CSZ}、{DMZ}与{WWZ}作1719—1748年；兼并包尔（英文维基《卡约尔》）', None),
        ('R015431', 1758, 1759, EX, EX, PR, f'{WW} and {DM} 1758–1759, second reign (Maissa Bigué Ngoné Fall); {CS} counts it as the first', f'{WWZ}与{DMZ}作1758—1759年，第二次（迈萨·比盖·恩戈内·法尔）；{CSZ}计为第一次', None),
        ('R015432', 1759, 1760, EX, EX, PR, f'{CS} and {WW} 1759–1760; the Buurba of Jolof ruling as damel (enwiki "Cayor")', f'{CSZ}与{WWZ}作1759—1760年；沃洛夫布尔巴兼任达梅尔（英文维基《卡约尔》）', None),
        ('R015433', 1760, 1763, EX, EX, DI, f'{CS} and {WW} 1760–1763 ("Isa Bige Nagone"), restored with Trarza help in return for tribute', f'{CSZ}与{WWZ}作1760—1763年（“伊萨·比盖·纳戈内”），借特拉尔扎之助复位，以纳贡为酬', None),
        ('R015434', 1763, 1766, EX, EX, C, f'{CS} and {WW} 1763–1766', f'{CSZ}与{WWZ}作1763—1766年', None),
        ('R015435', 1766, 1777, EX, EX, C, f'{CS} and {WW} 1766–1777', f'{CSZ}与{WWZ}作1766—1777年', None),
        ('R015436', 1777, 1790, EX, EX, C, f'{CS} and {WW} 1777–1790; teigne of Baol from 1787', f'{CSZ}与{WWZ}作1777—1790年；1787年起兼包尔泰尼耶', None),
        ('R015437', 1790, 1809, EX, EX, C, f'{CS} and {WW} 1790–1809 (Amari Ngone Ndèla Kumba Fal), also teigne of Baol; defeated the Futa Toro army at Bunxoy', f'{CSZ}与{WWZ}作1790—1809年（阿马里·恩戈内·恩德拉·昆巴·法尔），兼包尔泰尼耶；于本霍伊败富塔托罗之军', ('Amari Ngoné Ndella Kumba Fall', '阿马里·恩戈内·恩德拉·昆巴·法尔')),
        ('R015438', 1809, 1832, EX, EX, C, f'{CS} and {WW} 1809–1832 (Biram Fatma Cub Fal); teigne of Baol 1825–1832', f'{CSZ}与{WWZ}作1809—1832年（比拉姆·法特马·丘布·法尔）；1825—1832年兼包尔泰尼耶', None),
        ('R015439', 1832, 1855, EX, EX, C, f'{CS} and {WW} 1832–1855 (Maysa Tènde Jor Samba Fal); teigne of Baol 1842–1854', f'{CSZ}与{WWZ}作1832—1855年（迈萨·滕德·迪奥尔·桑巴·法尔）；1842—1854年兼包尔泰尼耶', None),
        ('R015440', 1855, 1859, EX, EX, DI, f'{CS} 1855–1859; {WW} 1855–1860 (Birima Ngone Latir Fal, d. 1860)', f'{CSZ}作1855—1859年；{WWZ}作1855—1860年（比里马·恩戈内·拉蒂尔·法尔，卒于1860年）', None),
        ('R015441', 1859, 1861, EX, EX, DI, f'{CS} 1859 – May 1861; {WW} 1860 – May 1861 (Ma-Kodu Kumba Yande Fal); also teigne of Baol in 1860', f'{CSZ}作1859年—1861年5月；{WWZ}作1860年—1861年5月（马科杜·昆巴·扬德·法尔）；1860年兼包尔泰尼耶', None),
        ('R015442', 1861, 1861, EX, EX, C, f'{CS} and {WW} May – 8 December 1861 (Ma-Jojo Jegeñ Kodu Fal); installed by the French and overthrown by the nobility', f'{CSZ}与{WWZ}作1861年5月—12月8日（马乔乔·耶根·科杜·法尔）；为法国所立，为贵族所推翻', None),
        ('R015443', 1862, 1864, EX, EX, C, f'{CS} and {WW} 1862 – January 1864, first reign; won at Ngolgol (December 1863), defeated at Loro', f'{CSZ}与{WWZ}作1862年—1864年1月，第一次；胜于恩戈尔戈尔（1863年12月），败于洛罗', None),
        ('R015445', 1868, 1882, EX, EX, C, f'{WW} 12 February 1871 – 1882, second reign; returned in 1868 and recognised by the French on 15 July 1870 (enwiki "Lat Jor"); driven out in December 1882; {CS} ends the reign in December 1872', f'{WWZ}作1871年2月12日—1882年，第二次；1868年归国，1870年7月15日为法国所承认（英文维基《拉特·乔尔》）；1882年12月被逐；{CSZ}以其在位止于1872年12月', None)]:
    chk(CAY, rid, s, e, cert, nen, nzh, 'title.damel_teigne' if rid == 'R015429' else 'title.damel', sp=sp, ep=ep)
    if ren:
        d.rename_ruler(rid, source=SRC[CAY], name_en=ren[0], name_zh=ren[1], reason='full name, distinguishing the two Amari Fall (enwiki "Cayor", "Baol"; WorldStatesmen)')
r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == 'R015444')
assert r_['name_en'] == 'Ma-Dyodyo Fall' and (r_['start'], r_['end']) == ('1864', '1868')
d.delete_ruler('R015444', reason='D2 a (S302): Ma-Dyodyo\'s second reign (January 1864 – 1868) as the French appointee falls in the gap; Cayor annexed 1865 (recorded X1264)', source=SRC[CAY])
for en, zh, s, e, cert, nen, nzh in [
        ('Maissa Bigué Ngoné Fall', '迈萨·比盖·恩戈内·法尔', 1748, 1749, PR, f'{WW} and {DM} 1748–1749, first reign ("Isa Bige"); the Stewart list (enwiki "Cayor") has a gap 1748–1758', f'{WWZ}与{DMZ}作1748—1749年，第一次（“伊萨·比盖”）；斯图尔特王表（英文维基《卡约尔》）1748—1758年空缺'),
        ('Ma-Bathio Samb', '马巴蒂奥·桑布', 1749, 1757, PR, f'{WW} and {DM} 1749–1757', f'{WWZ}与{DMZ}作1749—1757年'),
        ('Birima Kodu', '比里马·科杜', 1757, 1758, PR, f'{WW} and {DM} 1757–1758', f'{WWZ}与{DMZ}作1757—1758年')]:
    add(CAY, en, zh, s, e, cert, nen, nzh, 'title.damel', sp=EX, ep=EX)

# --- Baol (new): enwiki "Baol" § List of kings; WorldStatesmen and frwiki from 1790 (their dates entered, enwiki's in the note)
BE, BEZ = 'enwiki "Baol"', '英文维基《包尔》'
BW, BWZ = 'WorldStatesmen and frwiki', 'WorldStatesmen与法文维基'
for en, zh, aen, azh, s, e, sp, ep, cert, nen, nzh in [
        ('Niokhor Ndiaye', '尼奥霍尔·恩迪亚耶', 'Niokhor', '尼奥霍尔', 1549, 1560, EX, CI, DI, f'{BE} c. 1550–c. 1560; uncle of Amari Ngone Sobel Fall, who raised the army of Danki (enwiki "Battle of Danki"); the last Serer teigne (enwiki "Teigne")', f'{BEZ}作约1550—约1560年；阿马里·恩戈内·索贝尔·法尔之舅，为丹基之战募兵（英文维基《丹基之战》）；末代塞雷尔泰尼耶（英文维基《泰尼耶》）'),
        ('Amary Ngoné Sobel Fall', '阿马里·恩戈内·索贝尔·法尔', '', '', 1560, 1593, CI, EX, PR, f'{BE} c. 1560–1593, damel-teigne; damel of Cayor 1549–1593', f'{BEZ}作约1560—1593年，达梅尔-泰尼耶；1549—1593年为卡约尔达梅尔'),
        ('Mamalik Thioro', '马马利克·蒂奥罗', '', '', 1593, 1605, EX, CI, DI, f'{BE} 1593–c. 1605 (marked "DT?")', f'{BEZ}作1593—约1605年（标“DT？”）'),
        ('Lat Ndella Parar', '拉特·恩德拉·帕拉尔', '', '', 1605, 1620, CI, CI, DI, f'{BE} c. 1605–c. 1620', f'{BEZ}作约1605—约1620年'),
        ('Tié N\'Della', '蒂耶·恩德拉', '', '', 1620, 1665, CI, CI, DI, f'{BE} c. 1620–c. 1665', f'{BEZ}作约1620—约1665年'),
        ('Tié Kura', '蒂耶·库拉', '', '', 1665, 1669, CI, CI, DI, f'{BE}: a short reign, undated between c. 1665 and c. 1669', f'{BEZ}：在位短促，约1665至约1669年间，无确年'),
        ('M\'Bissan Kura', '姆比桑·库拉', '', '', 1665, 1669, CI, CI, DI, f'{BE}: a short reign, undated between c. 1665 and c. 1669', f'{BEZ}：在位短促，约1665至约1669年间，无确年'),
        ('Tiande', '蒂安德', '', '', 1665, 1669, CI, CI, DI, f'{BE}: a short reign, undated between c. 1665 and c. 1669', f'{BEZ}：在位短促，约1665至约1669年间，无确年'),
        ('M\'Bar', '姆巴尔', '', '', 1669, 1690, CI, CI, DI, f'{BE} c. 1669–c. 1690', f'{BEZ}作约1669—约1690年'),
        ('Tié Yaasin Demba', '蒂耶·亚辛·登巴', '', '', 1690, 1693, CI, CI, DI, f'{BE} c. 1690–c. 1693', f'{BEZ}作约1690—约1693年'),
        ('Tié Tieumbeul', '蒂耶·蒂乌姆贝尔', '', '', 1693, 1697, CI, EX, DI, f'{BE} c. 1693–1697; enwiki "Cayor" makes Lat Sukaabe teigne already in 1693', f'{BEZ}作约1693—1697年；英文维基《卡约尔》谓拉特·苏卡贝1693年已为泰尼耶'),
        ('Lat Sukaabe Fall', '拉特·苏卡贝·法尔', '', '', 1697, 1719, EX, EX, PR, f'{BE} 1697–1719, damel-teigne; damel of Cayor 1697–1719', f'{BEZ}作1697—1719年，达梅尔-泰尼耶；1697—1719年为卡约尔达梅尔'),
        ('Mali Kumba Dyaring', '马利·昆巴·贾林', '', '', 1719, 1719, EX, EX, DI, f'{BE} 1719; Lat Sukaabe deeded each kingdom to a separate son (enwiki)', f'{BEZ}作1719年；拉特·苏卡贝以两国分授二子（英文维基）'),
        ('Ma-Kodu Kumba', '马科杜·昆巴', '', '', 1719, 1749, EX, EX, DI, f'{BE} 1719–1749 (marked "DT"; the Cayor lists have Isa-Tende as damel 1719–1748, who annexed Baol)', f'{BEZ}作1719—1749年（标“DT”；卡约尔王表以兼并包尔之伊萨·滕德为1719—1748年之达梅尔）'),
        ('Mawa', '马瓦', '', '', 1749, 1752, EX, CI, DI, f'{BE} 1749–c. 1752 (marked "DT"); perhaps Ma-Bathio Samb, damel 1749–1757 ({WW} for Cayor)', f'{BEZ}作1749—约1752年（标“DT”）；或即1749—1757年之达梅尔马巴蒂奥·桑布（{WWZ}卡约尔表）'),
        ('M\'Bissan N\'Della', '姆比桑·恩德拉', '', '', 1752, 1758, CI, CI, DI, f'{BE} c. 1752–c. 1758; Baol regained its independence in 1756 (enwiki)', f'{BEZ}作约1752—约1758年；包尔于1756年复独立（英文维基）'),
        ('Ma-Kodu Kumba', '马科杜·昆巴', '', '', 1758, 1777, CI, EX, DI, f'{BE} c. 1758–1777, second reign; then vacant to 1778 (enwiki older version: to 1809)', f'{BEZ}作约1758—1777年，第二次；其后空位至1778年（英文维基旧版：至1809年）'),
        ('Amari Ngoné Ndella Diaring', '阿马里·恩戈内·恩德拉·贾林', '', '', 1778, 1787, EX, EX, DI, f'{BE} 1778–1787, first reign', f'{BEZ}作1778—1787年，第一次'),
        ('Biram Fatim Penda', '比拉姆·法蒂姆·彭达', '', '', 1787, 1790, EX, EX, PR, f'{BE} 1787–1790, damel-teigne; damel of Cayor 1777–1790', f'{BEZ}作1787—1790年，达梅尔-泰尼耶；1777—1790年为卡约尔达梅尔'),
        ('Amari Ngoné Ndella Diaring', '阿马里·恩戈内·恩德拉·贾林', 'Amari Ngoné Ndella Kumba Fall', '阿马里·恩戈内·恩德拉·昆巴·法尔', 1790, 1809, EX, EX, C, f'{BE} and {BW} 1790–1809, second reign, damel-teigne; granted the land of Mbacké-Baol (1789, frwiki)', f'{BEZ}与{BWZ}作1790—1809年，第二次，达梅尔-泰尼耶；赐地建姆巴凯-包尔（1789年，法文维基）'),
        ('Thié Yassin Dieng Fall', '蒂耶·亚辛·让·法尔', '', '', 1809, 1812, EX, EX, DI, f'{BW} 1809–1812 (Ce Yasin Jeng Fal); {BE} 1809–1815', f'{BWZ}作1809—1812年（切·亚辛·让·法尔）；{BEZ}作1809—1815年'),
        ('Thié Koumba Fatim Penda Fall', '蒂耶·昆巴·法蒂姆·彭达·法尔', '', '', 1812, 1815, EX, EX, DI, f'{BW} 1812–1815; not in {BE}', f'{BWZ}作1812—1815年；{BEZ}未载'),
        ('Amari Dior Borso Fall', '阿马里·迪奥尔·博尔索·法尔', 'Amadi Dyor', '阿马迪·迪奥尔', 1815, 1825, EX, EX, DI, f'{BW} 1815–1825; {BE} 1815–c. 1822', f'{BWZ}作1815—1825年；{BEZ}作1815—约1822年'),
        ('Birayma Fatma Thioub Fall', '比拉伊马·法特马·蒂乌布·法尔', '', '', 1825, 1832, EX, EX, PR, f'{BW} 1825–1832; {BE} c. 1822–1832, damel-teigne; damel of Cayor 1809–1832', f'{BWZ}作1825—1832年；{BEZ}作约1822—1832年，达梅尔-泰尼耶；1809—1832年为卡约尔达梅尔'),
        ('Macodou Coumba Yandé Fall', '马科杜·昆巴·扬德·法尔', '', '', 1832, 1832, EX, EX, PR, f'{BW} 1832, first reign', f'{BWZ}作1832年，第一次'),
        ('Lat Jegeñ Fall', '拉特·耶根·法尔', '', '', 1832, 1842, EX, EX, DI, f'{BW} 1832–1842; {BE} has Isa Tein-Dyor 1832–1855', f'{BWZ}作1832—1842年；{BEZ}作伊萨·滕迪奥尔1832—1855年'),
        ('Malik Kumba Jaring Xuja Fall', '马利克·昆巴·贾林·胡贾·法尔', '', '', 1842, 1842, EX, EX, PR, f'{BW} 1842', f'{BWZ}作1842年'),
        ('Meïssa Teinde Dior Fall', '梅萨·滕德·迪奥尔·法尔', 'Isa Tein-Dyor', '伊萨·滕迪奥尔', 1842, 1854, EX, EX, PR, f'{BW} 1842–1854; {BE} 1832–1855; damel of Cayor 1832–1855', f'{BWZ}作1842—1854年；{BEZ}作1832—1855年；1832—1855年为卡约尔达梅尔'),
        ('Thié Yassin Ngoné Jegeñ Fall', '蒂耶·亚辛·恩戈内·耶根·法尔', '', '', 1854, 1855, EX, EX, DI, f'{BW} 1854–1855, first reign; {BE} 1855–c. 1857 (Tié-Yaasin N\'Gone)', f'{BWZ}作1854—1855年，第一次；{BEZ}作1855—约1857年（蒂耶·亚辛·恩戈内）'),
        ('Macodou Coumba Yandé Fall', '马科杜·昆巴·扬德·法尔', '', '', 1855, 1856, EX, EX, DI, f'{BW} 1855–1856, second reign; {BE} c. 1857–1859 (Ma-Kodu Kodu Kumba); driven into exile (enwiki "Cayor")', f'{BWZ}作1855—1856年，第二次；{BEZ}作约1857—1859年（马科杜·科杜·昆巴）；被逐流亡（英文维基《卡约尔》）'),
        ('Thié Yassin Ngoné Jegeñ Fall', '蒂耶·亚辛·恩戈内·耶根·法尔', '', '', 1856, 1860, EX, EX, PR, f'{BW} 1856–1860, second reign; fought Cayor for the Ndiambour marabouts (enwiki "Cayor")', f'{BWZ}作1856—1860年，第二次；为恩甘布尔马拉布特攻卡约尔（英文维基《卡约尔》）'),
        ('Macodou Coumba Yandé Fall', '马科杜·昆巴·扬德·法尔', '', '', 1860, 1860, EX, EX, PR, f'{BW} 1860, third reign; reinstated by his son Birima Ngone Latir, left Baol to succeed him as damel', f'{BWZ}作1860年，第三次；为其子比里马·恩戈内·拉蒂尔所复立，旋离包尔继其子为达梅尔'),
        ('Thié Yassin Ngoné Jegeñ Fall', '蒂耶·亚辛·恩戈内·耶根·法尔', '', '', 1860, 1871, EX, EX, DI, f'{BW} 1860–1871, third reign; {BE} has Mali Kumba N\'Gone 1859–1862 and Tié-Yaasin Gallo 1862–1890', f'{BWZ}作1860—1871年，第三次；{BEZ}作马利·昆巴·恩戈内1859—1862年与蒂耶·亚辛·加洛1862—1890年'),
        ('Thié Yassin Dior Galo Gana Fall', '蒂耶·亚辛·迪奥尔·加洛·加纳·法尔', '', '', 1871, 1873, EX, EX, PR, f'{BW} 1871–1873, first reign', f'{BWZ}作1871—1873年，第一次'),
        ('Lat Dior Ngoné Latyr Diop', '拉特·迪奥尔·恩戈内·拉蒂尔·迪奥普', '', '', 1873, 1874, EX, EX, PR, f'{BW} 1873–1874; damel of Cayor', f'{BWZ}作1873—1874年；卡约尔达梅尔'),
        ('Thié Yassin Dior Galo Gana Fall', '蒂耶·亚辛·迪奥尔·加洛·加纳·法尔', '', '', 1874, 1890, EX, EX, PR, f'{BW} 1874–1890, second reign; signed the protectorate treaty (1883) and was deposed by the French (1890, frwiki); Tanor Goñ Dieng, installed after him (1890 – 3 July 1894), is not entered (D5 a)', f'{BWZ}作1874—1890年，第二次；签保护条约（1883年），为法国所废（1890年，法文维基）；其后所立之塔诺尔·戈尼·让（1890年—1894年7月3日）不录（D5 a）')]:
    kw = dict(alt_name_en=aen, alt_name_zh=azh) if aen else {}
    add(BAO, en, zh, s, e, cert, nen, nzh, 'title.teigne', sp=sp, ep=ep, **kw)

# --- Sine (new): enwiki "Maad a Sinig" and the king articles; WorldStatesmen and frwiki (dated from 1837)
SE, SEZ = 'enwiki', '英文维基'
SWF, SWFZ = 'WorldStatesmen and frwiki', 'WorldStatesmen与法文维基'
for en, zh, aen, azh, s, e, sp, ep, cert, nen, nzh in [
        ('Maysa Wali Jaxateh Manneh', '迈萨·瓦利·贾哈特·曼内', '', '', 1350, 1370, CI, CI, DI, f'{SE} and frwiki c. 1350–1370 (tradition, Gravrand); the first Guelowar king, crowned by Lamane Jame Ngom; the kings after him are undated until the 19th century ({SWF}, enwiki "Maad a Sinig") and are not entered', f'{SEZ}与法文维基作约1350—1370年（传说，格拉夫朗）；首位盖洛瓦尔王，由拉马内贾梅·恩戈姆加冕；其后诸王至19世纪无年代（{SWFZ}，英文维基《锡内玛德》），不录'),
        ('Ama Joof Gnilane Faye Joof', '阿马·乔夫·尼拉内·法耶·乔夫', 'Amajuf Ñilan Fay Juf', '阿马朱夫·尼兰·法伊·朱夫', 1825, 1853, CI, EX, DI, f'{SE} c. 1825–1853, crowned as a boy under the regent Ama Kumba Mbodj; {SWF} 1839–1853 after Amakumba Mboj (183.–1839)', f'{SEZ}作约1825—1853年，幼年加冕，由阿马·昆巴·姆博吉摄政；{SWFZ}作1839—1853年，前为阿马昆巴·姆博吉（183.—1839年）'),
        ('Kumba Ndoffene Famak Joof', '昆巴·恩多费内·法马克·乔夫', 'Coumba Ndoffène Famak Diouf', '昆巴·恩多费内·法马克·迪乌夫', 1853, 1871, EX, EX, C, f'{SE} and {SWF} 1853 – 23 August 1871; fought at Logandème (1859) and defeated Maba at Fandane-Thiouthioune (1867)', f'{SEZ}与{SWFZ}作1853年—1871年8月23日；战于洛甘代姆（1859年），于凡丹—蒂乌蒂乌内败马巴（1867年）'),
        ('Sanmoon Faye', '桑蒙·法耶', 'Sanu Mon Fay', '萨努·蒙·法伊', 1871, 1878, EX, EX, PR, f'{SWF} 1871–1878; Kumba Ndoffene Famak\'s heir-apparent (enwiki)', f'{SWFZ}作1871—1878年；昆巴·恩多费内·法马克之法定继承人（英文维基）'),
        ('Semou Mak Joof', '塞穆·马克·乔夫', 'Semu Mak Juf', '塞穆·马克·朱夫', 1878, 1881, EX, EX, PR, f'{SWF} 1878–1881', f'{SWFZ}作1878—1881年'),
        ('Amadi Baro Joof', '阿马迪·巴罗·乔夫', 'Amadi Baro Juf', '阿马迪·巴罗·朱夫', 1881, 1884, EX, EX, PR, f'{SWF} 1881–1884; killed by Mbacké Mak (1884; Dakar thesis on the Sine)', f'{SWFZ}作1881—1884年；为姆巴凯·马克所杀（1884年；达喀尔锡内论文）'),
        ('M\'Backeh Mak Kodu Njie', '姆巴克·马克·科杜·恩吉', 'Mbake Mak Kodu Njay', '姆巴凯·马克·科杜·恩贾伊', 1884, 1885, EX, EX, C, f'{SE} and {SWF} 1884–1885, first reign', f'{SEZ}与{SWFZ}作1884—1885年，第一次'),
        ('Jaligi Sira Joof', '贾利吉·西拉·乔夫', 'Jaligi Sira Juf', '贾利吉·西拉·朱夫', 1885, 1886, EX, EX, PR, f'{SWF} 1885–1886', f'{SWFZ}作1885—1886年'),
        ('M\'Backeh Mak Kodu Njie', '姆巴克·马克·科杜·恩吉', 'Mbake Mak Kodu Njay', '姆巴凯·马克·科杜·恩贾伊', 1886, 1886, EX, EX, PR, f'{SWF} 1886, second reign', f'{SWFZ}作1886年，第二次'),
        ('Niokhobaye Semou Joof', '尼奥霍巴耶·塞穆·乔夫', 'Ñoxobay Semu Juf', '尼奥霍拜·塞穆·朱夫', 1886, 1887, EX, EX, PR, f'{SWF} 1886–1887; revolted against Mbacké and was ousted by Mbacké Ndeb', f'{SWFZ}作1886—1887年；起而反姆巴凯，为姆巴凯·恩德布所逐'),
        ('Mbacké Ndeb Njie', '姆巴凯·恩德布·恩吉', 'Mbake Ndeb Njay', '姆巴凯·恩德布·恩贾伊', 1887, 1891, EX, EX, PR, f'{SWF} 1887–1898; entered to the protectorate treaty he signed at Saint-Louis (15 September 1891, D4 a); reigned under the protectorate until his death (1898)', f'{SWFZ}作1887—1898年；录至其于圣路易所签保护条约（1891年9月15日，D4 a）；保护国下在位至其去世（1898年）')]:
    kw = dict(alt_name_en=aen, alt_name_zh=azh) if aen else {}
    add(SIN, en, zh, s, e, cert, nen, nzh, 'title.maad_a_sinig', sp=sp, ep=ep, **kw)

# --- Saloum: 39 legacy rows (enwiki "Maad Saloum"; frwiki with reign lengths; WorldStatesmen from 1787); 3 added (D3 a: to 1887)
ML, MLZ = 'enwiki "Maad Saloum" and frwiki', '英文维基《萨卢姆玛德》与法文维基'
MW, MWZ = 'WorldStatesmen', 'WorldStatesmen'
pre = [('R014737', 1494, 1513, DI, 'c. 1494 (the list 1493) – 1513; defeated Ali Elibana and founded the kingdom', '约1494年（王表作1493年）—1513年；败阿里·埃利巴纳而立国'),
       ('R014738', 1513, 1520, DI, '1513–1520; poisoned by Latmenge Dielene (enwiki "Saloum")', '1513—1520年；为拉特门盖·迪耶伦所毒杀（英文维基《萨卢姆》）'),
       ('R014739', 1520, 1543, DI, '1520–1543', '1520—1543年'), ('R014740', 1543, 1547, DI, '1543–1547', '1543—1547年'),
       ('R014741', 1547, 1550, DI, '1547–1550', '1547—1550年'), ('R014742', 1550, 1559, DI, '1550–1559; completed the unification (Lat Ciloor Bajaan, enwiki "Saloum": by 1566)', '1550—1559年；完成统一（拉特·奇洛尔·巴贾安，英文维基《萨卢姆》：至1566年）'),
       ('R014743', 1559, 1567, DI, '1559–1567', '1559—1567年'), ('R014744', 1567, 1612, DI, '1567–1612 (45 years)', '1567—1612年（45年）'),
       ('R014745', 1612, 1614, PR, '1612–1614', '1612—1614年'), ('R014746', 1614, 1637, PR, '1614–1637', '1614—1637年'),
       ('R014747', 1637, 1639, PR, '1637–1639', '1637—1639年'), ('R014748', 1639, 1645, PR, '1639–1645', '1639—1645年'),
       ('R014749', 1645, 1654, PR, '1645–1654', '1645—1654年'), ('R014750', 1654, 1689, PR, '1654–1689 (35 years)', '1654—1689年（35年）'),
       ('R014751', 1689, 1689, PR, '1689 (six months)', '1689年（六月）'), ('R014752', 1690, 1696, PR, '1690–1696', '1690—1696年'),
       ('R014753', 1696, 1726, PR, '1696–1726', '1696—1726年'), ('R014754', 1726, 1730, PR, '1726–1730', '1726—1730年'),
       ('R014755', 1730, 1732, PR, '1730–1732', '1730—1732年'), ('R014756', 1732, 1734, PR, '1732–1734', '1732—1734年'),
       ('R014757', 1734, 1753, PR, '1734–1753', '1734—1753年'), ('R014758', 1753, 1760, PR, '1753–1760', '1753—1760年'),
       ('R014759', 1760, 1767, PR, '1760–1767', '1760—1767年'), ('R014760', 1767, 1769, PR, '1767–1769', '1767—1769年'),
       ('R014761', 1769, 1776, PR, '1769–1776', '1769—1776年'), ('R014762', 1776, 1778, PR, '1776–1778', '1776—1778年'),
       ('R014763', 1778, 1778, PR, '1778 (six months and ten days)', '1778年（六月又十日）'), ('R014764', 1778, 1787, PR, '1778–1787; signed the trade treaty with the French (1785, enwiki "Saloum")', '1778—1787年；与法国订商约（1785年，英文维基《萨卢姆》）')]
for rid, s, e, cert, nen, nzh in pre:
    chk(SAL, rid, s, e, cert, f'{ML} {nen}', f'{MLZ}作{nzh}', 'title.maad_saloum')
for rid, s, e, cert, nen, nzh in [
        ('R014765', 1787, 1803, PR, f'{ML} and {MW} 1787–1803 (frwiki: 12 years)', f'{MLZ}与{MWZ}作1787—1803年（法文维基：12年）'),
        ('R014766', 1803, 1810, C, f'{ML} and {MW} 1803–1810', f'{MLZ}与{MWZ}作1803—1810年'),
        ('R014767', 1810, 1817, C, f'{ML} and {MW} 1810–1817', f'{MLZ}与{MWZ}作1810—1817年'),
        ('R014768', 1817, 1823, C, f'{ML} and {MW} 1817–1823', f'{MLZ}与{MWZ}作1817—1823年'),
        ('R014769', 1823, 1823, C, f'{ML} and {MW} 1823 (one month)', f'{MLZ}与{MWZ}作1823年（一月）'),
        ('R014770', 1823, 1851, PR, f'frwiki and {MW} 1823–1851 (28 years); the enwiki table 1825–1853', f'法文维基与{MWZ}作1823—1851年（28年）；英文维基表作1825—1853年'),
        ('R014771', 1851, 1854, PR, f'frwiki and {MW} 1851–1854; the enwiki table 1853–1856', f'法文维基与{MWZ}作1851—1854年；英文维基表作1853—1856年'),
        ('R014772', 1854, 1854, C, f'{ML} and {MW} 1854 (sixteen days)', f'{MLZ}与{MWZ}作1854年（十六日）'),
        ('R014773', 1855, 1859, PR, f'frwiki 1855–1859; {MW} 1854–1859; the enwiki table 1856–1859', f'法文维基作1855—1859年；{MWZ}作1854—1859年；英文维基表作1856—1859年'),
        ('R014774', 1859, 1864, C, f'{ML} and {MW} 1859–1864; fought Maba', f'{MLZ}与{MWZ}作1859—1864年；与马巴交战'),
        ('R014775', 1864, 1871, C, f'{ML} and {MW} 1864–1871 (frwiki: 7 years); Maba almamy "in rebellion" 1864–1867 ({MW})', f'{MLZ}与{MWZ}作1864—1871年（法文维基：7年）；1864—1867年马巴为“叛乱中”之阿尔马米（{MWZ}）')]:
    chk(SAL, rid, s, e, cert, nen, nzh, 'title.maad_saloum', sp=EX, ep=EX)
for en, zh, s, e, cert, nen, nzh in [
        ('Niawout Mbodj', '尼亚武特·姆博吉', 1871, 1876, PR, f'frwiki and {MW} 1871–1876 (5 years); the enwiki table 1871–1874', f'法文维基与{MWZ}作1871—1876年（5年）；英文维基表作1871—1874年'),
        ('Sadiouka Mbodj', '萨迪乌卡·姆博吉', 1876, 1879, PR, f'frwiki and {MW} 1876–1879 (3 years); the enwiki table 1874–1879', f'法文维基与{MWZ}作1876—1879年（3年）；英文维基表作1874—1879年'),
        ('Guédel Mbodj', '盖德尔·姆博吉', 1879, 1887, C, f'{MW} 1879–1896 (frwiki 17 years; the enwiki table 1879–1894); entered to the protectorate he asked for (1887, D3 a)', f'{MWZ}作1879—1896年（法文维基17年；英文维基表作1879—1894年）；录至其所请之保护条约（1887年，D3 a）')]:
    add(SAL, en, zh, s, e, cert, nen, nzh, 'title.maad_saloum', sp=EX, ep=EX)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Waalo
A(WAA, 'government_type', 'gov.mon.elective', '', 1287, 1855, 'The brak chosen by the three great electors (the Seb ak Baor) from the Logar, Teedyek and Joos matrilineages', '布拉克由三大选王者（塞布·阿克·巴奥尔）于洛加尔、泰杰克与乔斯三母系中推选', cert=C)
A(WAA, 'language', 'lang.wolof', 'official', 1287, 1855, 'Wolof', '沃洛夫语', cert=C)
A(WAA, 'ethnic_group', 'eth.wolof', 'ruling', 1287, 1855, 'Wolof braks of three matrilineages, the Joos of Serer origin', '三母系之沃洛夫布拉克，乔斯系源出塞雷尔', cert=C)
A(WAA, 'religion', 'rel.african_traditional', 'official', 1287, 1855, 'Waalo\'s own traditional religion; Islam among the elite at first, spreading among the ruled after the marabout war; the brak converted only in the 19th century (enwiki)', '瓦洛自有之传统宗教；伊斯兰初限于上层，马拉布特战争后于民间传播；布拉克迟至19世纪方皈依（英文维基）', cert=DI)
A(WAA, 'capital', 'place.ndiourbel', 'seat', 1287, 1674, 'Ndiourbel (Guribel) on the north bank, until the Moroccan pressure moved the capital south', '北岸之恩久尔贝尔（古里贝尔），至摩洛哥压力迫都城南迁', cert=DI)
A(WAA, 'capital', 'place.nder', 'seat', 1674, 1855, 'South of the river, at Ndiangué and later Nder on the Lac de Guiers', '河南，先在恩迪昂盖，后在吉耶尔湖畔之恩代尔', cert=PR)
# Jolof (D1 a)
A(JOL, 'government_type', 'gov.mon.elective', '', 1360, 1890, 'The buurba elected by the jaraaf jambuure, the council of nobles (with the rulers of the vassal kingdoms before 1549)', '布尔巴由贵族议事会贾拉夫·詹布雷推选（1549年前附庸诸王亦与焉）', cert=C)
A(JOL, 'language', 'lang.wolof', 'official', 1360, 1890, 'Wolof', '沃洛夫语', cert=C)
A(JOL, 'ethnic_group', 'eth.wolof', 'ruling', 1360, 1890, 'The Njie (Ndiaye) buurbas', '恩吉（恩迪亚耶）氏诸布尔巴', cert=C)
A(JOL, 'religion', 'rel.african_traditional', 'official', 1360, 1870, 'The nobility nominally animist, some combining it with Islam; marabouts a separate class (enwiki)', '贵族名义上奉万物有灵，部分兼奉伊斯兰；马拉布特另为一阶层（英文维基）', cert=DI)
A(JOL, 'religion', 'rel.sunni_islam', 'official', 1870, 1890, 'Shaikh Amadou Ba Islamised the state (1870–1875) and Alboury Ndiaye continued it', '谢赫阿马杜·巴使国家伊斯兰化（1870—1875年），阿尔布里·恩迪亚耶继之', cert=PR)
A(JOL, 'capital', 'place.warxox', 'seat', 1360, 1865, 'Warxox (Ouarkhokh), with Njiayeen Sabur and Thieung (Ceng) as earlier seats', '瓦尔霍霍，此前曾以恩贾彦·萨布尔与蒂昂（曾）为驻地', cert=DI)
A(JOL, 'capital', 'place.yang_yang', 'seat', 1865, 1890, 'Yang-Yang, from Bakan-Tam Khaari\'s return (1865); Alboury Ndiaye\'s tata', '扬扬，自巴坎坦·卡里归国（1865年）起；阿尔布里·恩迪亚耶之塔塔堡', cert=C)
# Cayor (two spans, D2 a)
for s, e in ((1549, 1864), (1868, 1882)):
    A(CAY, 'government_type', 'gov.mon.elective', '', s, e, 'The damel designated by a council of four (the jawrin bul of the free men and three canton chiefs) from the Fall line', '达梅尔由四人议事会（自由民之贾乌林·布尔与三州首领）于法尔系中指定', cert=C)
    A(CAY, 'language', 'lang.wolof', 'official', s, e, 'Wolof', '沃洛夫语', cert=C)
    A(CAY, 'ethnic_group', 'eth.wolof', 'ruling', s, e, 'The Fall damels and the garmi nobility; Lat Dior of the Diop', '法尔系达梅尔与加尔米贵族；拉特·迪奥尔属迪奥普氏', cert=C)
    A(CAY, 'religion', 'rel.sunni_islam', 'official', s, e, 'Islam the official religion, syncretic among the ruling class; Lat Dior a Tijani disciple of Maba from 1864', '伊斯兰为官方宗教，统治阶层中多混融；拉特·迪奥尔1864年起为马巴之提加尼派弟子', cert=PR)
    A(CAY, 'capital', 'place.mboul', 'seat', s, e, 'Mboul, founded by Amari Ngone Sobel Fall', '阿马里·恩戈内·索贝尔·法尔所建之姆布尔', cert=PR)
# Baol
A(BAO, 'government_type', 'gov.mon.elective', '', 1549, 1890, 'The teigne elected by the great electors of the five great families, with a crown-slave bureaucracy', '泰尼耶由五大家族之大选王者推选，下有王室奴隶官僚', cert=C)
A(BAO, 'language', 'lang.wolof', 'official', 1549, 1890, 'Wolof', '沃洛夫语', cert=C)
A(BAO, 'language', 'lang.serer', 'major', 1549, 1890, 'Large Serer communities (Safen, None) in the centre, west and south (frwiki)', '中部、西部与南部有大量塞雷尔社群（萨芬人、诺内人）（法文维基）', cert=DI)
A(BAO, 'ethnic_group', 'eth.wolof', 'ruling', 1549, 1890, 'The Wolofised Fall dynasty of Cayor and Baol', '已沃洛夫化之卡约尔与包尔法尔王朝', cert=C)
A(BAO, 'religion', 'rel.african_traditional', 'official', 1549, 1890, 'The ceddo traditions of the Wolof and Serer, with Muslim minorities (frwiki; the enwiki infobox: Serer religion, Islam)', '沃洛夫与塞雷尔之切多传统，兼有穆斯林少数（法文维基；英文维基信息框：塞雷尔宗教、伊斯兰）', cert=DI)
A(BAO, 'capital', 'place.lambaye', 'seat', 1549, 1890, 'Lambaye; the teigne was elected at Mbaye', '兰巴耶；泰尼耶于姆巴耶选立', cert=PR)
# Sine
A(SIN, 'government_type', 'gov.mon.elective', '', 1350, 1891, 'The maad a sinig elected by the Great Jaraaf and the noble council from the Guelowar matrilineage and the Serer patrilines', '锡内玛德由大贾拉夫与贵族议事会于盖洛瓦尔母系及塞雷尔父系中推选', cert=C)
A(SIN, 'language', 'lang.serer', 'official', 1350, 1891, 'Serer (Seereer-Siin)', '塞雷尔语（锡内塞雷尔语）', cert=C)
A(SIN, 'ethnic_group', 'eth.serer', 'ruling', 1350, 1891, 'The Guelowar–Serer kings of the Joof, Faye and Njie houses', '乔夫、法耶与恩吉家族之盖洛瓦尔—塞雷尔诸王', cert=C)
A(SIN, 'religion', 'rel.serer_religion', 'official', 1350, 1891, 'The Serer religion, kept by the kings and people against the jihad', '塞雷尔宗教，诸王与民众坚守以抗圣战', cert=C)
A(SIN, 'capital', 'place.diakhao', 'seat', 1350, 1891, 'Diakhao; Mbissel was the first royal seat (frwiki)', '贾豪；最初王居在姆比塞尔（法文维基）', cert=PR)
# Saloum
A(SAL, 'government_type', 'gov.mon.elective', '', 1494, 1887, 'The maad saloum elected by the Great Jaraaf and the nobles from the Guelowar matrilineage', '萨卢姆玛德由大贾拉夫与贵族于盖洛瓦尔母系中推选', cert=C)
A(SAL, 'language', 'lang.serer', 'official', 1494, 1887, 'Serer, with Cangin languages in the early period', '塞雷尔语，早期兼有坎金诸语', cert=PR)
A(SAL, 'language', 'lang.wolof', 'major', 1494, 1887, 'Wolof spread with immigrants and in the late period (enwiki infobox)', '沃洛夫语随移民传播，后期通行（英文维基信息框）', cert=DI)
A(SAL, 'ethnic_group', 'eth.serer', 'ruling', 1494, 1887, 'The Guelowar kings and Serer nobility', '盖洛瓦尔诸王与塞雷尔贵族', cert=C)
A(SAL, 'religion', 'rel.serer_religion', 'official', 1494, 1887, 'The Serer religion of the kings; Islam among the non-Serer minorities and the marabouts of the Rip', '诸王所奉之塞雷尔宗教；伊斯兰行于非塞雷尔少数与里普之马拉布特', cert=PR)
A(SAL, 'capital', 'place.kahone', 'seat', 1494, 1887, 'Kahone (Njop renamed by Mbegane Ndour)', '卡奥内（姆贝甘·恩杜尔改恩乔普之名）', cert=C)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (WAA, 'alternative', 'Walo', '瓦罗', 1287, 1855, 'The French spelling (Oualo)', '法文拼写（瓦洛）'),
        (JOL, 'alternative', 'Wolof Empire', '沃洛夫帝国', 1360, 1549, 'Britannica\'s "Wolof empire"; also Great Jolof', '不列颠百科之“沃洛夫帝国”；亦称大沃洛夫'),
        (JOL, 'historiographic', 'Kingdom of Jolof', '沃洛夫王国', 1549, 1890, 'The rump state after Danki in the literature (D1 a)', '著述中丹基之战后之残余国家（D1 a）'),
        (CAY, 'alternative', 'Kajoor', '卡约尔', 1549, 1864, 'The Wolof name', '沃洛夫语名'),
        (CAY, 'alternative', 'Kajoor', '卡约尔', 1868, 1882, 'The Wolof name', '沃洛夫语名'),
        (BAO, 'alternative', 'Bawol', '巴沃尔', 1549, 1890, 'The Wolof name', '沃洛夫语名'),
        (SIN, 'alternative', 'Siin', '辛', 1350, 1891, 'The Serer name', '塞雷尔语名'),
        (SIN, 'historiographic', 'Barbaçim', '巴尔巴辛', 1350, 1520, 'The Portuguese name, from Wolof "Bur-ba-Sine"', '葡萄牙语名，源自沃洛夫语“布尔-巴-锡内”'),
        (SAL, 'alternative', 'Saluum', '萨卢姆', 1494, 1887, 'The Serer name', '塞雷尔语名'),
        (SAL, 'historiographic', 'Borçalo', '博尔萨洛', 1494, 1600, 'The Portuguese name, from Wolof "Bor-ba-Saloum"', '葡萄牙语名，源自沃洛夫语“博尔-巴-萨卢姆”')]:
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
SAH = ('the Sahelian savanna of the lower Senegal, about 5–8 per km²; no published figure', '塞内加尔河下游萨赫勒草原，每平方公里约5—8人；无公开数字')
WOL = ('the Wolof plains, about 8–12 per km²; no published figure', '沃洛夫平原，每平方公里约8—12人；无公开数字')
SER = ('the Serer farmlands, about 10–15 per km²; no published figure', '塞雷尔农耕区，每平方公里约10—15人；无公开数字')
VAS = ('Jolof proper and its directly ruled provinces; the vassal kingdoms not counted (vassal_of, §7b)', '沃洛夫本土及直辖诸省；附庸王国不计（vassal_of，§7b）')
MEAS = {
    WAA: [E(10, 1320, 'the lower valley around Ndiourbel', '恩久尔贝尔周围之下游河谷', 0.05, 1320, *SAH),
          E(20, 1450, 'both banks of the lower Senegal', '塞内加尔河下游两岸', 0.12, 1450, *SAH),
          E(18, 1600, 'the lower valley and the coast to Gandiol', '下游河谷及至甘迪奥尔之海岸', 0.1, 1600, *SAH),
          E(25, 1740, 'the estuary and both banks at the brak\'s height', '布拉克极盛时之河口与两岸', 0.15, 1740, *SAH),
          E(15, 1820, 'the south bank and the Lac de Guiers after the Moorish advance', '摩尔人南进后之南岸与吉耶尔湖', 0.08, 1820, *SAH)],
    JOL: [E(30, 1400, VAS[0], VAS[1], 0.2, 1400, *WOL), E(50, 1470, VAS[0] + ', with Namandirou', VAS[1] + '，含纳曼迪鲁', 0.3, 1470, *WOL),
          E(40, 1520, VAS[0] + ', after the loss of Futa Toro', VAS[1] + '，失富塔托罗后', 0.25, 1520, *WOL),
          E(25, 1620, 'the rump kingdom between the Ferlo and the Cayor border', '费尔洛与卡约尔边境间之残余王国', 0.15, 1620, *WOL),
          E(24, 1720, 'the kingdom in civil war', '内战中之王国', 0.14, 1720, *WOL), E(22, 1800, 'Jolof under the Trarza raids', '特拉尔扎劫掠下之沃洛夫', 0.12, 1800, *WOL),
          E(20, 1860, 'Jolof in the succession wars', '争位战争中之沃洛夫', 0.1, 1860, *WOL), E(21, 1885, 'Alboury Ndiaye\'s Jolof', '阿尔布里·恩迪亚耶之沃洛夫', 0.11, 1885, *WOL)],
    CAY: [E(20, 1570, 'Cayor from the Senegal mouth to the Cap-Vert, Baol not counted', '自塞内加尔河口至佛得角之卡约尔，包尔不计', 0.2, 1570, *WOL),
          E(18, 1650, 'Cayor in the 17th century', '17世纪之卡约尔', 0.19, 1650, *WOL),
          E(22, 1710, 'Cayor under Lat Sukaabe, Baol not counted', '拉特·苏卡贝时之卡约尔，包尔不计', 0.25, 1710, *WOL),
          E(20, 1750, 'Cayor in the 18th century', '18世纪之卡约尔', 0.24, 1750, *WOL),
          E(19, 1820, 'Cayor after the Lebou secession on Cap-Vert', '佛得角莱布人分立后之卡约尔', 0.3, 1820, *WOL),
          E(18, 1860, 'Cayor in the war of 1859–1864', '1859—1864年战争中之卡约尔', 0.28, 1860, *WOL),
          E(17, 1875, 'Lat Dior\'s Cayor, depopulated by war', '经战乱人口减少之拉特·迪奥尔之卡约尔', 0.25, 1875, *WOL)],
    BAO: [E(8, 1570, 'Baol from the coast to Diourbel', '自海岸至久尔贝勒之包尔', 0.1, 1570, *SER), E(9, 1650, 'Baol in the 17th century', '17世纪之包尔', 0.1, 1650, *SER),
          E(10, 1710, 'Baol at its greatest extent under Lat Sukaabe', '拉特·苏卡贝时疆域极盛之包尔', 0.12, 1710, *SER),
          E(9, 1780, 'restored Baol', '复国之包尔', 0.13, 1780, *SER), E(9, 1830, 'Baol in the early 19th century', '19世纪前期之包尔', 0.14, 1830, *SER),
          E(8, 1875, 'Baol under the treaties of 1859 and 1883', '1859年与1883年条约下之包尔', 0.15, 1875, *SER)],
    SIN: [E(6, 1450, 'the Sine valley and the Petite Côte', '锡内河谷与小海岸', 0.05, 1450, *SER), E(7, 1700, 'the Sine and the north bank of the Saloum delta', '锡内及萨卢姆三角洲北岸', 0.07, 1700, *SER),
          E(7, 1850, 'Sine around Diakhao and Joal', '贾豪与若阿勒周围之锡内', 0.1, 1850, *SER), E(7, 1880, 'Sine in the succession wars', '继承战争中之锡内', 0.12, 1880, *SER)],
    SAL: [E(8, 1520, 'Mbey and the salt country around Kahone', '卡奥内周围之姆贝伊与盐区', 0.08, 1520, *SER),
          E(15, 1600, 'from the Saloum to the north bank of the Gambia', '自萨卢姆河至冈比亚河北岸', 0.15, 1600, *SER),
          E(14, 1730, 'Saloum in the 18th century', '18世纪之萨卢姆', 0.14, 1730, *SER), E(13, 1820, 'Saloum before the jihad', '圣战前之萨卢姆', 0.16, 1820, *SER),
          E(12, 1870, 'the Maad\'s Saloum, the Rip excluded', '玛德之萨卢姆，里普除外', 0.15, 1870, *SER)]}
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
JS = ';'.join((W, SW, WS, BS))
# Jolof and the Danki break-up
ev('Rise of Ndiadiane Ndiaye', '恩迪亚迪亚内·恩迪亚耶之兴起', 'evt.unification', 1360, 1360, [(JOL, 'party', ST_)],
   'By tradition the stranger Ndiadiane Ndiaye arbitrated among the lamanes of Waalo, and at the word of Maysa Wali of Sine the rulers between the Senegal and the Gambia submitted to him as the first Buurba (c. 1360, Fage).',
   '依传说，外来者恩迪亚迪亚内·恩迪亚耶为瓦洛诸拉马内仲裁，因锡内之迈萨·瓦利一言，塞内加尔河与冈比亚河间诸王奉之为首任布尔巴（约1360年，费奇）。', JS, certainty=DI)
ev('Jolof conquest of Namandirou', '沃洛夫征服纳曼迪鲁', 'evt.invasion', 1460, 1460, [(JOL, 'party', '')],
   'The Buurba killed the bëlëp of Namandirou (Njarmeew) in a pitched battle after a long war and gave the kingdom to a member of the royal family as a fief (Donelha, c. 1460).',
   '布尔巴经长期战争于会战中杀纳曼迪鲁（恩贾尔梅乌）之贝莱普，以其国封王室成员（多内利亚，约1460年）。', JS, certainty=DI)
ev('Murder of Buurba Birayma Kuran Kan', '布尔巴比拉伊马·库兰·坎被弑', 'evt.coup', 1489, 1489, [(JOL, 'affected', '')],
   'Princes opposed to Buumi Jelen\'s move of the government to the coast deposed and murdered the Buurba; Jelen fled to Lisbon, was baptised and returned with a Portuguese force, whose commander killed him.',
   '反对布米热伦迁政府于海岸之诸王子废并杀布尔巴；热伦逃往里斯本受洗，携葡萄牙军归，为其统帅所杀。', JS, start_precision=EX, end_precision=EX)
ev('Koli Tenguella\'s conquest of Futa Toro', '科利·滕盖拉征服富塔托罗', 'evt.invasion', 1513, 1513, [(JOL, 'affected', ''), (GFU, 'party', '')],
   'Koli Tenguella led the Fulani and Mandinka into Futa Toro, took it from Jolof and set up the Denianke dynasty, destroying Namandirou (enwiki "Jolof Empire").',
   '科利·滕盖拉率富拉尼与曼丁卡人入富塔托罗，自沃洛夫夺之，建丹尼扬克王朝，并毁纳曼迪鲁（英文维基《沃洛夫帝国》）。', JS, certainty=DI)
ev('Secession of Sine and Saloum from Jolof', '锡内与萨卢姆脱离沃洛夫', 'evt.independence', 1520, 1520, [(SIN, 'party', PH_), (SAL, 'party', ''), (JOL, 'affected', '')],
   'The Serer kingdoms of Sine and Saloum were the first to leave the Jolof Empire, at least 29 years before Danki (enwiki "Kingdom of Sine", "Jolof Empire").',
   '锡内与萨卢姆两塞雷尔王国最早脱离沃洛夫帝国，早于丹基之战至少29年（英文维基《锡内王国》《沃洛夫帝国》）。', JS, certainty=DI)
ev('Battle of Danki', '丹基之战', 'evt.battle', 1549, 1549, [(CAY, 'party', ST_), (BAO, 'party', ST_), (JOL, 'affected', PH_), (WAA, 'affected', PH_)],
   'Amari Ngone Sobel Fall of Cayor, with an army raised by his uncle the teigne of Baol, ambushed the pursuing Jolof army at lake Danki and killed Buurba Leele Fuli Fak, ending Jolof\'s hegemony over its vassals.',
   '卡约尔之阿马里·恩戈内·索贝尔·法尔以其舅包尔泰尼耶所募之军，于丹基湖伏击追兵，杀布尔巴莱莱·富利·法克，沃洛夫对诸附庸之霸权遂终。', JS, wikidata='Q124250126', start_precision=EX, end_precision=EX)
ev('Char Bouba war', '沙尔布巴战争', 'evt.war', 1673, 1677, [(WAA, 'party', PH_), (CAY, 'party', ''), (JOL, 'party', '')],
   'Nasr al-Din\'s marabout coalition overran the Senegal valley kingdoms and overthrew the aristocracies of Waalo and Cayor; after his death (1674) the movement collapsed and the old rulers, backed by the French, returned.',
   '纳斯尔·丁之马拉布特联盟席卷塞内加尔河谷诸王国，推翻瓦洛与卡约尔之贵族；其死（1674年）后运动瓦解，旧统治者得法国支持复位。', JS, wikidata='Q5073613', start_precision=EX, end_precision=EX)
ev('Battle of Batal', '巴塔尔之战', 'evt.battle', 1693, 1693, [(JOL, 'party', PH_), (CAY, 'party', '')],
   'The claimant Bakar Penda Xole, with the army of the damel-teigne Lat Sukaabe, killed Buurba Biram Mbaakure at Batal, opening the Jolof civil wars of the 18th century.',
   '争位者巴卡尔·彭达·霍莱借达梅尔-泰尼耶拉特·苏卡贝之军，于巴塔尔杀布尔巴比拉姆·姆巴库雷，开18世纪沃洛夫内战之端。', JS, start_precision=EX, end_precision=EX)
# Cayor and Baol
ev('Lat Sukaabe\'s conquest of Cayor', '拉特·苏卡贝征服卡约尔', 'evt.invasion', 1697, 1697, [(CAY, 'affected', PH_), (BAO, 'party', PH_)],
   'Called in by the Cayor nobility against Saloum, Lat Sukaabe Fall, teigne of Baol, took Cayor, declared himself damel-teigne and imposed his Geej matrilineage.',
   '应卡约尔贵族之请以抗萨卢姆，包尔泰尼耶拉特·苏卡贝·法尔取卡约尔，自称达梅尔-泰尼耶，立其格吉母系。', ';'.join((W, SW, WS)), start_precision=EX, end_precision=EX)
ev('Baol regains its independence from Cayor', '包尔脱离卡约尔复独立', 'evt.independence', 1756, 1756, [(BAO, 'party', PH_), (CAY, 'affected', '')],
   'After the death of the damel Maysa Tende, who had annexed Baol, Cayor fell into a succession dispute and Baol regained its independence (enwiki "Baol").',
   '兼并包尔之达梅尔迈萨·滕德死后，卡约尔陷于争位，包尔复独立（英文维基《包尔》）。', BAO_SRC, start_precision=EX, end_precision=EX, certainty=DI)
ev('Waalo–Cayor war of 1764–1765', '1764—1765年瓦洛—卡约尔战争', 'evt.war', 1764, 1765, [(WAA, 'affected', PH_), (CAY, 'party', '')],
   'Naatago of Waalo invaded Cayor (1764); the damel counter-attacked with English guns and soundly defeated the Waalo-Waalo (1765), ending Waalo\'s hegemony (enwiki "Waalo").',
   '瓦洛之纳塔戈入侵卡约尔（1764年）；达梅尔以英国枪械反击，大败瓦洛人（1765年），瓦洛之霸权遂终（英文维基《瓦洛》）。', SRC[WAA], start_precision=EX, end_precision=EX)
ev('Battle of Bunxoy', '本霍伊之战', 'evt.battle', 1796, 1796, [(CAY, 'party', ''), (FTO, 'party', '')],
   'Damel Amari Ngone Ndela emptied the food stores and poisoned the wells of the Ferlo, then destroyed the exhausted army of Almamy Abdul Kader of Futa Toro and captured him (enwiki "Cayor"; date about 1796).',
   '达梅尔阿马里·恩戈内·恩德拉清空费尔洛之存粮并毒其水井，继而歼富塔托罗阿尔马米阿卜杜勒·卡迪尔疲惫之军并俘之（英文维基《卡约尔》；约1796年）。', SRC[CAY], certainty=DI)
ev('Battle of Dioubouldou', '迪乌布尔杜之战', 'evt.battle', 1855, 1855, [(WAA, 'affected', EN_)],
   'Faidherbe\'s column routed the Waalo-Trarza army of the lingeer Ndaté Yalla near Nder (25 February 1855), burned Nder and annexed Waalo to the colony of Senegal.',
   '费代尔布之军于恩代尔附近击溃林盖尔恩达特·亚拉之瓦洛—特拉尔扎联军（1855年2月25日），焚恩代尔，以瓦洛并入塞内加尔殖民地。', SRC[WAA], wikidata='Q106797302', start_precision=EX, end_precision=EX, certainty=C)
ev('Battle of Logandème', '洛甘代姆之战', 'evt.battle', 1859, 1859, [(SIN, 'party', '')],
   'Maad a Sinig Kumba Ndoffene Famak Joof and the army of Sine were defeated by Faidherbe and Pinet-Laprade near Fatick (18 May 1859); Sine kept its king.',
   '锡内玛德昆巴·恩多费内·法马克·乔夫与锡内之军于法蒂克附近为费代尔布与皮内-拉普拉德所败（1859年5月18日）；锡内仍保其王。', SIN_SRC, wikidata='Q2889150', start_precision=EX, end_precision=EX, certainty=C)
ev('Faidherbe\'s treaties with Baol and Saloum', '费代尔布与包尔及萨卢姆之条约', 'evt.treaty', 1859, 1859, [(BAO, 'party', PH_), (SAL, 'party', PH_)],
   'Faidherbe\'s expedition up the Saloum imposed a treaty on the Maad Saloum and built a fort at Kaolack; a peace treaty restricted the teigne of Baol and allowed a fort at Saly (frwiki).',
   '费代尔布溯萨卢姆河远征，迫萨卢姆玛德订约并建考拉克要塞；与包尔泰尼耶之和约限其权力，准于萨利建堡（法文维基）。', ';'.join((W, SW, FW)))
ev('French invasion of Cayor (1861)', '法国入侵卡约尔（1861年）', 'evt.invasion', 1861, 1861, [(CAY, 'affected', '')],
   'After the damel reneged on the railway treaty, the French invaded and installed Ma-Dyodyo (May 1861), whom the nobility overthrew in December.',
   '达梅尔背弃铁路条约后，法国入侵并立马迪奥迪奥（1861年5月），12月为贵族所推翻。', SRC[CAY], start_precision=EX, end_precision=EX, certainty=C)
ev('French annexation of Cayor', '法国兼并卡约尔', 'evt.annexation', 1864, 1865, [(CAY, 'affected', EN_)],
   'After Lat Dior\'s defeat at Loro (January 1864) the French restored Ma-Dyodyo, then deposed him and annexed Cayor in five provinces (6 March 1865, WorldStatesmen).',
   '拉特·迪奥尔败于洛罗（1864年1月）后，法国复立马迪奥迪奥，旋废之并将卡约尔并为五省（1865年3月6日，WorldStatesmen）。', SRC[CAY], start_precision=EX, end_precision=EX, certainty=C)
ev('Return of Lat Dior to Cayor', '拉特·迪奥尔归国', 'evt.restoration', 1868, 1868, [(CAY, 'party', ST_)],
   'After Maba\'s death Lat Dior returned to Cayor with his ceddo army to regain its independence (1868); the French recognised him as damel on 15 July 1870.',
   '马巴死后，拉特·迪奥尔率切多军返卡约尔以复其独立（1868年）；1870年7月15日法国承认其为达梅尔。', SRC[CAY], start_precision=EX, end_precision=EX, certainty=C)
ev('Battle of Mékhé', '梅凯之战', 'evt.battle', 1869, 1869, [(CAY, 'party', '')],
   'Lat Dior and Shaikh Amadou Ba defeated the French at Mékhé (8 July 1869).', '拉特·迪奥尔与谢赫阿马杜·巴于梅凯败法军（1869年7月8日）。', SRC[CAY], start_precision=EX, end_precision=EX, certainty=C)
ev('French protectorate treaty with Baol', '法国与包尔之保护条约', 'evt.treaty', 1883, 1883, [(BAO, 'party', '')],
   'Teigne Thié Yacine Dior Galo Fall signed a treaty placing Baol under French protection; France did not act on it until 1890 (frwiki; R3 a).',
   '泰尼耶蒂耶·亚辛·迪奥尔·加洛·法尔签约置包尔于法国保护下；法国至1890年方据之行事（法文维基；R3 a）。', BAO_SRC, start_precision=EX, end_precision=EX)
ev('French deposition of Lat Dior', '法国废黜拉特·迪奥尔', 'evt.invasion', 1882, 1883, [(CAY, 'affected', EN_)],
   'Over Lat Dior\'s resistance to the Dakar–Saint-Louis railway the French drove him out (December 1882) and the governor installed Amari Ngoné Fall (January 1883) and then Samba Laobe Fall.',
   '因拉特·迪奥尔抵制达喀尔—圣路易铁路，法国逐之（1882年12月），总督先立阿马里·恩戈内·法尔（1883年1月），后立桑巴·拉奥贝·法尔。', SRC[CAY], start_precision=EX, end_precision=EX, certainty=C)
ev('French deposition of the teigne of Baol', '法国废黜包尔泰尼耶', 'evt.coup', 1890, 1890, [(BAO, 'affected', EN_)],
   'After troubles in the region the French deposed Teigne Thié Yacine Dior Galo Fall and installed Tanor Goñ Dieng, entirely won over to them (frwiki; D5 a).',
   '地区动乱后，法国废泰尼耶蒂耶·亚辛·迪奥尔·加洛·法尔，立完全倒向法国之塔诺尔·戈尼·让（法文维基；D5 a）。', BAO_SRC, start_precision=EX, end_precision=EX, certainty=DI)
# Jolof's last decades
ev('Maba Diakhou Bâ\'s invasion of Jolof', '马巴·迪亚胡·巴入侵沃洛夫', 'evt.invasion', 1865, 1865, [(JOL, 'affected', '')],
   'Maba\'s forces led by Lat Dior conquered Jolof and Baol (July 1865) and drove Buurba Bakan-Tam Khaari, who refused to convert, into Bambuk; a revolt in the Rip forced Maba to withdraw in October.',
   '拉特·迪奥尔所率马巴之军征服沃洛夫与包尔（1865年7月），逐拒绝皈依之布尔巴巴坎坦·卡里至班布克；里普叛乱迫马巴于10月撤军。', JS, start_precision=EX, end_precision=EX)
ev('Battle of Samba Sadio', '桑巴萨迪奥之战', 'evt.battle', 1875, 1875, [(JOL, 'party', PH_), (CAY, 'party', '')],
   'Lat Dior, Alboury Ndiaye and a French column defeated and killed Shaikh Amadou Ba near Coki (11 February 1875); Alboury Ndiaye became buurba in all but name.',
   '拉特·迪奥尔、阿尔布里·恩迪亚耶与法国纵队于科基附近败杀谢赫阿马杜·巴（1875年2月11日）；阿尔布里·恩迪亚耶遂为实际上之布尔巴。', JS, wikidata='Q138565627', start_precision=EX, end_precision=EX, certainty=C)
ev('French occupation of Jolof', '法国占领沃洛夫', 'evt.annexation', 1890, 1890, [(JOL, 'affected', EN_)],
   'Dodds\'s column marched on Yang-Yang (May 1890); Alboury Ndiaye withdrew east across the Ferlo, and the French installed Samba Laobe Penda as buurba under a protectorate (3 June 1890).',
   '多兹之军进向扬扬（1890年5月）；阿尔布里·恩迪亚耶东越费尔洛而去，法国立桑巴·拉奥贝·彭达为布尔巴并设保护国（1890年6月3日）。', JS, start_precision=EX, end_precision=EX, certainty=C)
# Sine and Saloum
ev('Coronation of Maysa Wali', '迈萨·瓦利加冕', 'evt.succession', 1350, 1350, [(SIN, 'party', ST_)],
   'Maysa Wali Jaxateh Manneh, a Guelowar refugee from Kaabu and legal adviser to the council of lamanes, was elected and crowned king of Sine by Lamane Jame Ngom (tradition, c. 1350).',
   '自卡布逃来之盖洛瓦尔人、拉马内议事会法律顾问迈萨·瓦利·贾哈特·曼内被推选，由拉马内贾梅·恩戈姆加冕为锡内王（传说，约1350年）。', SIN_SRC, certainty=DI)
ev('Coronation of Ama Joof Gnilane Faye Joof', '阿马·乔夫·尼拉内·法耶·乔夫加冕', 'evt.succession', 1825, 1825, [(SIN, 'party', PH_)],
   'Ama Joof Gnilane Faye Joof was crowned at Diakhao as a boy of 12 or 15, under the regent Ama Kumba Mbodj; he reigned until 1853 (enwiki).',
   '阿马·乔夫·尼拉内·法耶·乔夫年十二或十五于贾豪加冕，由阿马·昆巴·姆博吉摄政；在位至1853年（英文维基）。', SIN_SRC, certainty=DI)
ev('Maba Diakhou Bâ\'s jihad in Saloum', '马巴·迪亚胡·巴于萨卢姆之圣战', 'evt.war', 1861, 1867, [(SAL, 'affected', '')],
   'Maba took the Rip (1861), burned Kahone and took most of Saloum, was recognised by the French as almamy of Baddibu and Saloum (1864) and drove Pinet-Laprade back at Pathé Badiane (1865).',
   '马巴取里普（1861年），焚卡奥内，取萨卢姆大部，为法国承认为巴迪布与萨卢姆阿尔马米（1864年），于帕泰巴迪亚内击退皮内-拉普拉德（1865年）。', SRC[SAL], start_precision=EX, end_precision=EX)
ev('Franco-Saloum trade treaty of 1785', '1785年法国—萨卢姆商约', 'evt.treaty', 1785, 1785, [(SAL, 'party', PH_)],
   'Maad Saloum Sandéné Kodou Fall Ndao signed a trade treaty with the French; the Revolution and the Napoleonic wars left the English dominant in the Saloum market (enwiki "Saloum").',
   '萨卢姆玛德桑代内·科杜·法尔·恩道与法国订商约；因法国大革命与拿破仑战争，萨卢姆市场仍由英国主导（英文维基《萨卢姆》）。', SRC[SAL], start_precision=EX, end_precision=EX)
ev('Battle of Fandane-Thiouthioune', '凡丹—蒂乌蒂乌内之战', 'evt.battle', 1867, 1867, [(SIN, 'party', ''), (SAL, 'party', '')],
   'The army of Sine under Kumba Ndoffene Famak Joof, with Saloum\'s help, routed the marabouts in a rainstorm and killed Maba Diakhou Bâ (18 July 1867).',
   '昆巴·恩多费内·法马克·乔夫所率锡内之军得萨卢姆之助，于暴雨中击溃马拉布特，杀马巴·迪亚胡·巴（1867年7月18日）。', SIN_SRC, wikidata='Q2888488', start_precision=EX, end_precision=EX, certainty=C)
ev('Death of Kumba Ndoffene Famak Joof', '昆巴·恩多费内·法马克·乔夫之死', 'evt.succession', 1871, 1871, [(SIN, 'affected', PH_)],
   'The king of Sine died on 23 August 1871; seven kings followed in sixteen years.', '锡内王卒于1871年8月23日；其后十六年间七王相继。', SIN_SRC, start_precision=EX, end_precision=EX, certainty=C)
ev('French protectorate over Saloum', '法国对萨卢姆之保护', 'evt.treaty', 1887, 1887, [(SAL, 'affected', EN_)],
   'Guédel Mbodj, unable to resist the Rip marabouts, asked for the French protectorate signed at Nioro (11 May 1887); Saer Maty Bâ fled to the Gambia (D3 a).',
   '盖德尔·姆博吉无力抵御里普马拉布特，请法国保护，条约于尼奥罗签订（1887年5月11日）；萨埃尔·马蒂·巴逃往冈比亚（D3 a）。', SRC[SAL], start_precision=EX, end_precision=EX, certainty=C)
ev('Treaty of Saint-Louis with Sine', '锡内圣路易条约', 'evt.treaty', 1891, 1891, [(SIN, 'affected', EN_)],
   'Mbacké Ndeb went to Saint-Louis, against the custom that forbade the king of Sine to see the ocean, and signed a protectorate treaty with the governor to get French support against his rival (15 September 1891).',
   '姆巴凯·恩德布不顾锡内王不得见海之俗，赴圣路易与总督签保护条约，以求法国支持对抗其对手（1891年9月15日）。', SIN_SRC, start_precision=EX, end_precision=EX, certainty=C)
ev('Mbegane Ndour\'s victory over Ali Elibana', '姆贝甘·恩杜尔胜阿里·埃利巴纳', 'evt.war', 1494, 1494, [(SAL, 'party', ST_)],
   'Mbegane Ndour came from Sine with horses and guns bought on the coast, killed the Toucouleur marabout Ali Elibana of Njop and his ally Diattara Tambedou, and renamed Njop Kahone (c. 1494).',
   '姆贝甘·恩杜尔自锡内来，携沿海所购之马与枪，杀恩乔普之图库勒尔马拉布特阿里·埃利巴纳及其盟友贾塔拉·坦贝杜，改恩乔普为卡奥内（约1494年）。', SRC[SAL], certainty=DI)

# ------------------------------------------------------------------ 9. records (exclusions.csv): S297 C037, C070; D6 a
XS = []
G1 = ('carried to the adds batch S3-G13-G1 after B11 (S302 D6 a)', '移交B11之后之增补批次S3-G13-G1（S302 D6 a）')
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Principality of Bethio (Royaume d\'Oral) and Biffeche (the Petit Brak), on the lower Senegal (17th–19th centuries)',
         '塞内加尔河下游之贝蒂奥公国（奥拉尔王国）与比费什（小布拉克）（17—19世纪）', 1600, 1855, CE, EX, 'i5_v3', WAA,
         'Tested on V1–V3 (S297 C037): the Bethio was a kangam, a provincial lord of Waalo ("the Brak ... and Béquio Malicouri, king of the Royaume d\'Oral, was his '
         'vassal", enwiki "Bethio"); Maalixuri\'s attempt to secede with French help (1724) failed and he died in exile. The Petit Brak of Biffeche at Maka was '
         'tributary to Waalo or allied with Bethio. Neither held a war of its own for long nor a dated succession of its own (S302)',
         '依V1—V3检验（S297 C037）：贝蒂奥为瓦洛之坎甘（省级领主）（“布拉克……而奥拉尔王国之王贝基奥·马利库里为其附庸”，英文维基《贝蒂奥》）；马利胡里借法国之助图谋分立（1724年）'
         '失败，客死异乡。马卡之比费什小布拉克或向瓦洛纳贡，或与贝蒂奥结盟。二者皆无长期自主之战争，亦无自身有年代之继承（S302）', ';'.join((W, SW))),
        ('Kingdom of Namandirou (Njarmeew) in eastern Senegal (13th century – c. 1460)', '塞内加尔东部之纳曼迪鲁王国（恩贾尔梅乌，13世纪—约1460年）', 1250, 1460, CE, CI, 'i4', JOL,
         'Tested on I4 (S297 C037): ruled by the Wolof Ndaw family from the 13th century under the title bëlëp, conquered by Jolof about 1460 (Donelha) and given to a '
         'royal fief-holder; only one ruler (Wali Mberu Mbacke, early 16th century, possibly conflated) is named and none is dated (enwiki "Namandirou"). The Ndaw '
         'took refuge in Saloum and later led Ndoucoumane (S302)',
         '依I4检验（S297 C037）：13世纪起由沃洛夫恩道氏以贝莱普之号统治，约1460年为沃洛夫所征服（多内利亚）并封予王室成员；仅一王有名（瓦利·姆贝鲁·姆巴凯，16世纪初，或有混淆），'
         '皆无年代（英文维基《纳曼迪鲁》）。恩道氏避居萨卢姆，后主恩杜库马内（S302）', ';'.join((W, SW))),
        ('The Rip (Badibu) of Maba Diakhou Bâ and his successors (1861–1887)', '马巴·迪亚胡·巴及其继承者之里普（巴迪布，1861—1887年）', 1861, 1887, EX, EX, 'defer', SAL,
         'Tested on I1 and I3 (S297 C070): Maba took Badibu (1861), killed its king, founded Nioro as his capital, conquered most of Saloum, Niumi and briefly Jolof and '
         'Baol (1865), defeated the French at Pathé Badiane (1865) and was recognised by them as almamy (1864); after his death at Fandane-Thiouthioune (1867) his '
         'successors held the Rip, the last, his son Saer Maty Bâ, fleeing to the British in the Gambia (11 May 1887). Passes I1–I3 with its own army, capital and '
         'succession over more than 25 years: ' + G1[0],
         '依I1与I3检验（S297 C070）：马巴取巴迪布（1861年），杀其王，以尼奥罗为都，征服萨卢姆大部、纽米并一度据沃洛夫与包尔（1865年），于帕泰巴迪亚内败法军（1865年），为法国承认为'
         '阿尔马米（1864年）；其战死凡丹—蒂乌蒂乌内（1867年）后，继承者据里普，末代为其子萨埃尔·马蒂·巴，投奔冈比亚之英国人（1887年5月11日）。具自有军队、都城与继承逾25年，符合I1—I3：'
         + G1[1], ';'.join((W, SW, WS, SC)))]:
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
TF = g('C', 'Firearms bought on the coast beside the standard Sahelian crafts.', '沿海购入之火器，兼当时萨赫勒通行之工艺。')
ELE = g('C', 'An elective monarchy of electors and titled officials.', '由选王者与有爵官员构成之选举君主制。')
CAST = g('C', 'A stratified society of nobles, free men, castes and slaves.', '贵族、自由民、种姓与奴隶分层之社会。')
RT = {
  WAA: [CC(L('river farming and fishing.', '河谷农耕与渔业。'), L('the lamanes united under the brak.', '诸拉马内统于布拉克。'), L('the Ndiadiane Ndiaye tradition.', '恩迪亚迪亚内·恩迪亚耶传说。'), TE, ELE, ORDY),
        CC(g('C', 'River trade; Portuguese contacts from the 15th century.', '河运贸易；15世纪起与葡萄牙人接触。'), g('C', 'A vassal army in Jolof\'s wars.', '随沃洛夫作战之附庸军。'), ORDY, TE,
           g('C', 'Own braks and electors under the Buurba.', '布尔巴下自有布拉克与选王者。'), CAST),
        CC(g('C', 'Trade with the French at the river mouth and Saint-Louis.', '与河口及圣路易之法国人贸易。'), g('C', 'Held Saint-Louis under pressure; overrun in the marabout war.', '对圣路易施压；马拉布特战争中被攻陷。'),
           g('C', 'Islam spreading under the marabouts.', '伊斯兰随马拉布特传播。'), TE, g('C', 'Aristocracy overthrown in 1673, restored in 1674.', '贵族1673年被推翻，1674年复位。'), CAST),
        CC(g('B', 'Customs on the gum and slave trade of the river.', '河上树胶与奴隶贸易之关税。'), g('B', 'The strongest army of the region in the 1730s.', '1730年代区域内最强之军。'), ORDY, TF,
           g('C', 'The brak over semi-independent kangam.', '布拉克统辖半独立之坎甘。'), CAST),
        CC(g('C', 'Slave exports and Moorish raids ruined the countryside.', '奴隶输出与摩尔人劫掠使乡间凋敝。'), g('D', 'Defeated by Cayor, raided by the Trarza, beaten by the French.', '败于卡约尔，遭特拉尔扎劫掠，为法国所败。'),
           g('C', 'The lingeers of Waalo remembered as heroines.', '瓦洛诸林盖尔被奉为女英雄。'), TF, g('D', 'Civil wars and foreign meddling in successions.', '内战不断，外力干预继承。'), g('D', 'More than 8,000 taken as slaves in 1775.', '1775年逾八千人被掳为奴。'))],
  JOL: [CC(L('millet, cattle and iron-bar exchange.', '小米、牲畜与铁条交换。'), g('C', 'Wolof and Serer states drawn into one confederacy.', '沃洛夫与塞雷尔诸国并入同一联盟。'), L('the Ndiadiane Ndiaye legend.', '恩迪亚迪亚内·恩迪亚耶传说。'), TE,
           g('C', 'A buurba elected by a college including vassal kings.', '布尔巴由含附庸诸王之选举团推选。'), CAST),
        CC(g('B', 'Horses from the Portuguese; control of the Gambia trade routes.', '自葡萄牙人得马；控制冈比亚商路。'), g('A', 'Conquered Namandirou and the north-bank Gambia states.', '征服纳曼迪鲁与冈比亚河北岸诸国。'),
           g('C', 'Griot traditions of the court.', '宫廷之格里奥传统。'), TE, g('C', 'Five claimants in a generation of civil war.', '一代之内五人争位。'), CAST),
        CC(g('C', 'Cut off from the coastal trade by its vassals.', '为诸附庸隔绝于沿海贸易。'), g('B', 'An army of 100,000 foot and 10,000 horse, but losses on every border.', '步兵十万、骑兵一万，然诸边皆失。'),
           ORDY, TE, g('C', 'Vassals breaking away.', '诸附庸相继脱离。'), CAST),
        CC(g('C', 'An inland agrarian economy of weekly markets.', '以周集市为中心之内陆农业经济。'), g('C', 'Failed wars to retake Cayor; held off the marabouts.', '收复卡约尔之战失败；抵御马拉布特。'),
           g('C', 'The imperial title kept its prestige.', '帝号仍具威望。'), TE, g('C', 'Regencies and civil wars over the succession.', '摄政与争位内战。'), CAST),
        CC(g('C', 'Agriculture disrupted by war.', '战乱扰乱农业。'), g('C', 'Civil wars with outside armies.', '外军参与之内战。'), ORDY, TE,
           g('D', 'Rival buurbas installed by Cayor and the claimants.', '卡约尔与诸争位者各立布尔巴。'), CAST),
        CC(g('C', 'Tribute to the Trarza from about 1820.', '约1820年起向特拉尔扎纳贡。'), g('D', 'Unable to stop the Trarza raids.', '无力制止特拉尔扎劫掠。'), ORDY, TE,
           g('C', 'Order kept by the bergel through weak buurbas.', '贝尔盖尔假弱主维持秩序。'), CAST),
        CC(g('C', 'Raids and foreign occupations.', '劫掠与外国占领。'), g('D', 'Overrun by Maba and by Amadou Ba.', '先后为马巴与阿马杜·巴所侵。'), g('C', 'The state Islamised under Amadou Ba.', '阿马杜·巴时国家伊斯兰化。'), TE,
           g('D', 'Succession disputes and foreign intervention.', '争位与外国干预。'), CAST),
        CC(g('C', 'Trade and farming revived under Alboury.', '阿尔布里时贸易与农业复苏。'), g('B', 'The tata of Yang-Yang; victory over Cayor at Gile (1886).', '扬扬之塔塔堡；于基莱胜卡约尔（1886年）。'),
           g('C', 'Islamisation continued.', '伊斯兰化延续。'), TF, g('B', 'Royal control restored and raiding ended.', '王权恢复，劫掠终止。'), CAST)],
  CAY: [CC(g('C', 'Coastal trade with the Portuguese.', '与葡萄牙人之沿海贸易。'), g('B', 'Won at Danki and repulsed Jolof for 44 years.', '胜于丹基，44年间屡挫沃洛夫。'), ORDY, TE,
           g('B', 'A new constitution and capital at Mboul.', '新制与新都姆布尔。'), CAST),
        CC(g('C', 'The Atlantic trade at Rufisque and Portudal.', '吕菲斯克与波尔图达尔之大西洋贸易。'), g('C', 'Damels overthrown in the marabout war.', '马拉布特战争中达梅尔被推翻。'),
           g('C', 'Islam and the marabout movement.', '伊斯兰与马拉布特运动。'), TE, g('D', 'Damels killed and deposed in the 1670s and 1690s.', '1670与1690年代达梅尔屡遭杀废。'), CAST),
        CC(g('B', 'Royal control of the slave and gum trade with the French.', '王室控制与法国之奴隶与树胶贸易。'), g('B', 'A firearms army of royal slaves.', '王室奴隶组成之火器军队。'), ORDY, TF,
           g('B', 'A centralised state that co-opted the marabouts.', '吸纳马拉布特之集权国家。'), CAST),
        CC(g('C', 'Slave trade with the French and English.', '与法英之奴隶贸易。'), g('B', 'Annexed Baol; beat Waalo with English guns (1765).', '兼并包尔；以英国枪械胜瓦洛（1765年）。'), ORDY, TF,
           g('C', 'Succession wars; tribute to the Trarza.', '争位之战；向特拉尔扎纳贡。'), CAST),
        CC(g('C', 'Groundnuts and trade with Saint-Louis.', '花生与圣路易贸易。'), g('B', 'Destroyed the Futa Toro army at Bunxoy.', '于本霍伊歼富塔托罗之军。'), g('C', 'The marabouts suppressed; the Lebou left.', '镇压马拉布特；莱布人分离。'), TF,
           g('C', 'Strong damels over a ceddo nobility.', '强势达梅尔统辖切多贵族。'), g('C', 'Ceddo raids on the peasantry.', '切多劫掠农民。')),
        CC(g('C', 'Groundnut exports disrupted by war.', '花生出口为战乱所扰。'), g('C', 'Ngolgol won, but the French installed their damel.', '胜恩戈尔戈尔，然法国自立达梅尔。'), ORDY, TF,
           g('D', 'Damels installed and deposed by the French.', '达梅尔由法国废立。'), CAST),
        CC(g('C', 'Groundnuts and the railway question.', '花生与铁路问题。'), g('B', 'Mékhé and Samba Sadio; a long guerrilla war.', '梅凯与桑巴萨迪奥之战；长期游击战。'),
           g('B', 'Lat Dior\'s Islam reshaped Wolof religious life.', '拉特·迪奥尔之伊斯兰重塑沃洛夫宗教生活。'), TF, g('C', 'A damel recognised by and then fighting the French.', '先为法国承认后与之交战之达梅尔。'), CAST)],
  BAO: [CC(g('C', 'Horses and coastal trade with the Portuguese.', '马匹与葡萄牙人之沿海贸易。'), g('C', 'Allied with Cayor at Danki.', '于丹基与卡约尔结盟。'), ORDY, TE, ELE, CAST),
        CC(g('C', 'The Mbayar horses and the ports of Portudal and Mbour.', '姆巴亚尔马与波尔图达尔、姆布尔诸港。'), g('C', 'Wars with Cayor and Saloum.', '与卡约尔及萨卢姆交战。'), ORDY, TE, ELE, CAST),
        CC(g('C', 'Slave and horse trade.', '奴隶与马匹贸易。'), g('B', 'Lat Sukaabe took Cayor; then annexed by Cayor.', '拉特·苏卡贝取卡约尔；后为卡约尔所并。'), ORDY, TF,
           g('C', 'Ruled with or from Cayor.', '与卡约尔合治或受其统治。'), CAST),
        CC(g('C', 'Trade through the coastal ports.', '经沿海港口之贸易。'), ORDY, g('C', 'Mbacké-Baol founded by the Mbacké clerics.', '姆巴凯学者建姆巴凯-包尔。'), TF, ELE, CAST),
        CC(g('C', 'Groundnut trade began.', '花生贸易兴起。'), ORDY, ORDY, TF, g('D', 'Short, contested reigns.', '诸王在位短促而多争。'), CAST),
        CC(g('C', 'Groundnuts for the French market.', '供法国市场之花生。'), g('C', 'Wars with Cayor; Lat Dior\'s rule.', '与卡约尔交战；拉特·迪奥尔之治。'), ORDY, TF,
           g('D', 'Treaties restricting the teigne; rulers imposed.', '条约限制泰尼耶；统治者为外力所立。'), CAST)],
  SIN: [CC(L('farming and fishing.', '农耕与渔业。'), L('vassal of Jolof.', '沃洛夫之附庸。'), g('B', 'The Serer religion and its saltigue.', '塞雷尔宗教及其萨尔蒂盖。'), TE,
           g('C', 'Kings elected by the council of lamanes.', '国王由拉马内议事会推选。'), ORDY),
        CC(g('C', 'Millet and fishing; little dependence on trade.', '小米与渔业；少依赖贸易。'), L('defensive wars only.', '仅有防御战争。'), g('B', 'Serer religion, wrestling and royal drums.', '塞雷尔宗教、摔跤与王鼓。'), TE,
           g('C', 'Guelowar kings with a ranked court.', '有品级朝廷之盖洛瓦尔诸王。'), ORDY),
        CC(g('C', 'Resisted groundnut monoculture; less hunger and debt.', '抵制花生单一种植；饥荒与债务较少。'), g('B', 'Defeated and killed Maba at Fandane-Thiouthioune.', '于凡丹—蒂乌蒂乌内败杀马巴。'),
           g('B', 'Defence of the Serer religion against the jihad.', '捍卫塞雷尔宗教以抗圣战。'), TE, g('B', 'A strong king accepted by the French as "king of kings".', '为法国称为“王中之王”之强主。'), ORDY),
        CC(g('C', 'Groundnut production hampered by succession wars.', '花生生产为继承战争所阻。'), g('C', 'Royal houses at war.', '诸王室交战。'), ORDY, TE,
           g('D', 'Seven kings in sixteen years.', '十六年间七王。'), ORDY)],
  SAL: [CC(g('B', 'Salt of the Saloum delta under a royal monopoly.', '王室专营之萨卢姆三角洲盐业。'), g('B', 'Unified the Mbey and conquered to the Gambia.', '统一姆贝伊并征服至冈比亚河。'), ORDY, TE,
           g('B', 'Clearly defined provinces under loyal families.', '由效忠家族治理之明确分省。'), CAST),
        CC(g('B', 'Salt, fish and four Gambia river ports.', '盐、鱼与冈比亚河四港。'), g('C', 'Tribute from Niumi and Niani.', '向纽米与尼亚尼收贡。'), ORDY, TE,
           g('C', 'Guelowar offices multiplied.', '盖洛瓦尔官职日增。'), CAST),
        CC(g('B', 'One of the wealthiest states of the region.', '区域内最富之国之一。'), ORDY, ORDY, TF, g('C', 'Short reigns in the 1760s and 1770s.', '1760—1770年代诸王在位短促。'), CAST),
        CC(g('B', 'Played France against England for trade terms.', '周旋于法英之间以争贸易条件。'), ORDY, ORDY, TF, g('C', 'Landowners gaining on the monarchy.', '地主势力压过王权。'),
           g('C', 'Ceddo preying on their subjects.', '切多掠夺其民。')),
        CC(g('C', 'Groundnuts, with Kaolack eclipsing Kahone.', '花生；考拉克盖过卡奥内。'), g('D', 'Most of the kingdom lost to Maba.', '王国大部失于马巴。'), ORDY, TF,
           g('D', 'A king without most of his kingdom, then a protectorate.', '失其国大部之王，终为保护国。'), g('D', 'Jihad and civil war.', '圣战与内战。'))]}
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted 1; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1], '| union', U_CB)
