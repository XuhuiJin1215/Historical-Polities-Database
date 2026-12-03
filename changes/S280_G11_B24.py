"""S280 — S3-G11-B24: Serbia, Montenegro and Yugoslavia to 1945: the Prince-Bishopric of Montenegro (P00854), the Kingdom of Serbia
(P00953), the Principality of Montenegro (P01011, relabelled from "Kingdom of Montenegro"), the Kingdom of Yugoslavia (P01079); adds
Revolutionary Serbia (D1 a), the Pashalik of Scutari (D3 a) and the Independent State of Croatia (R6 b); records for the other Albanian and
Rumelian pashaliks (D4 a), the Mani and Souli (standards v1.58; S250 screening, batch plan B24, C046, C100, C103, C113).
Every ruler row checked against the English Wikipedia lists ("List of heads of state of Serbia", "List of prime ministers of Serbia", "List of
rulers of Montenegro", "List of prime ministers of Montenegro", "List of prime ministers of Yugoslavia", "List of heads of state of
Yugoslavia") and WorldStatesmen "Serbia" (Serbia.html, with the Yugoslav lists), "Montenegro" (Montenegro.html), "Croatia" (Croatia.html)
and "Albania" (Albania.htm), read in the built-in browser (2026-11-23); spans, re-phasing, dated attributes, codes, per-phase measures,
events, flags, names, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S280). Report notes/sessions/2026-11-23-S280-G11-B24.md. Templates: changes/S279_G11_B23.py, changes/S270_G11_B16.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Revolutionary Serbia (1804–1813, screening C103): 'a' a polity of its own (I3; Karađorđe's house did not return in 1815, §3.3 (1); a
     separate state in historiography, §3.3 (4)), P00953 linked by restoration_of | 'b' span 1 of P00953 with a gap 1813–1815.
  D2 Montenegro's start (S250 §7): 'a' 1697 kept (Danilo I, the hereditary vladikas; nominal start 1516) | 'b' 1516 (Vavila and the elective
     vladikas).
  D3 The Pashalik of Scutari (1757–1831, screening C100): 'a' a polity (S184 R6 a: the Bushati house succession for 74 years with its own
     army and wars against Montenegro, Venice and the Porte) | 'b' recorded i5_v1 with the other pashaliks.
  D4 Ali Pasha's Yanina (1788–1822): 'a' recorded i5_v1 (an Ottoman-appointed pasha with no succession in his house, as Jazzar Pasha) |
     'b' a polity (as Zahir al-Umar's Galilee).

Dates: Serbia and Montenegro kept the Julian calendar until 1919 (Montenegro under occupation from 1916); the lists mix Old and New Style
(WorldStatesmen Old Style before 1835); the years follow the lists and both dates are in the notes.
Run from the repo root:  python changes/S280_G11_B24.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S280')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
MB, SR, MN, YU = 'P00854', 'P00953', 'P01011', 'P01079'
OTT, ITALY, GREICH, BULG, HUN, AUH, ALBK = 'P00621', 'P00870', 'P01073', 'P01040', 'P01083', 'P01028', 'P01097'
SE = 'reg.south_europe'
TAG = ('S3-G11-B24 (S280): ', 'S3-G11-B24（S280）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, HOG, HOS, EFF = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'effective_ruler'
PM_S, PRM, PREP, KING, PRINCE = 'title.prime_minister_shouxiang', 'title.president_of_the_ministry', 'title.princes_representative', 'title.king', 'title.prince'
RGT, VOZD, PB, PASHA = 'title.regent_shezheng', 'title.grand_vozd', 'title.prince_bishop', 'title.pasha'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_serbia_b24', 'English Wikipedia, "List of heads of state of Serbia", "List of prime ministers of Serbia" (rendered tables), "Revolutionary '
        'Serbia", "Principality of Serbia", "Kingdom of Serbia", "Flag of Serbia", "Demographic history of Serbia" and the event articles (read through the '
        'API in the built-in browser, S280)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Serbia',
        'Karađorđe as Grand Vožd (15 February 1804 – 21 September 1813) and the presidents of the Governing Council (1805–1813); the princes and kings from '
        'Miloš Obrenović (23 April 1815) to Peter I (to 1 December 1918) with the regency councils of 1839–1840, 1868–1872 and 1889–1893 and Crown Prince '
        'Alexander\'s regency (from 24 June 1914); the prince\'s representatives and prime ministers from Moler (1815) to Pašić (1912–1918); the principality '
        '24,440 km² (1815) and 37,511 km² (1834); the censuses of 1866–1910; the flags of 1835, 1839, 1878 and 1882.'),
    WS=('worldstatesmen_serbia_b24', 'WorldStatesmen.org, "Serbia" (Serbia.html: chronology, rulers, regencies, presidents of the Administering Council, '
        'prince\'s representatives, prime ministers, occupations, and the Yugoslav kings, regents and prime ministers 1918–1945) (read in the built-in '
        'browser, S280)', 'https://www.worldstatesmen.org/Serbia.html',
        'Serbia in rebellion 2 February 1804 – 21 September 1813 (Old Style; New Style 14 February 1804 – 3 October 1813); Serbia from 9 November 1815, under '
        'Ottoman suzerainty from 6 November 1817, a principality from 30 November 1830; the Ottomans left Belgrade 19 April 1867; independence 13 July 1878; '
        'the kingdom 6 March 1882; occupied by Austria-Hungary and Bulgaria 9 October 1915 – 1 November 1918; the Kingdom of Serbs, Croats and Slovenes 1 '
        'December 1918, Yugoslavia 4 October 1929; occupation from 13/17 April 1941; population 678,192 (1834), 1,108,568 (1863), 1,901,336 (1884), '
        '2,922,058 (1910). Dates before 1835 Old Style.'),
    LM=('enwiki_montenegro_b24', 'English Wikipedia, "List of rulers of Montenegro", "List of prime ministers of Montenegro" (rendered tables), "Prince-'
        'Bishopric of Montenegro", "Principality of Montenegro", "Kingdom of Montenegro", "Danilo I, Prince of Montenegro", "Šćepan Mali" and the event '
        'articles (read through the API in the built-in browser, S280)', 'https://en.wikipedia.org/wiki/List_of_rulers_of_Montenegro',
        'The prince-bishops from Danilo I (19 July 1697) to Danilo II (to 13 March 1852) with Vasilije III and Arsenije II and the impostor Šćepan Mali '
        '(1767–1773); the princes Danilo I and Nikola I and King Nikola I (28 August 1910 – 26 November 1918, in exile from 15 January 1916); the prime '
        'ministers from Božo Petrović-Njegoš (1879) to the government in exile; the Kingdom of Montenegro about 14,000 km².'),
    WM=('worldstatesmen_montenegro_b24', 'WorldStatesmen.org, "Montenegro" (Montenegro.html: chronology, bishops and governors, princes and king, '
        'governors (guvernadur), prime ministers, occupations) (read in the built-in browser, S280)', 'https://www.worldstatesmen.org/Montenegro.html',
        'Ottoman occupation of Zeta from November 1496 (the sanjak of Karadağ 1513–1528); Ottoman occupation of Cetinje November 1691 – 1702; de facto '
        'independence by the uprising of 25 December 1702 (Old Style) under the bishop, whose office became hereditary in the Petrović-Njegoš family; the '
        'principality 13 March 1852; independence recognised 13 July 1878; the kingdom 28 August 1910; Austro-Hungarian occupation 14 January 1916 – 4 '
        'November 1918; the king deposed and union with Serbia 26 November 1918; population 200,000 (1852), 436,800 (1918).'),
    LY=('enwiki_yugoslavia_b24', 'English Wikipedia, "List of prime ministers of Yugoslavia", "List of heads of state of Yugoslavia", "Kingdom of '
        'Yugoslavia", "Independent State of Croatia", "Treaties of Rome (1941)", "Ante Pavelić", "Flag of Yugoslavia", "Demographics of the Kingdom of '
        'Yugoslavia" and the event articles (read through the API in the built-in browser, S280)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Yugoslavia',
        'The kings Peter I, Alexander I and Peter II with Prince Paul\'s regency (1934–1941); the prime ministers from Protić (1918) to Cvetković and '
        'Simović (27 March 1941) and the governments in exile; 247,542 km² and 15,839,364 inhabitants (1941), 12,017,323 (1918), 13,934,000 (1931); the '
        'Independent State of Croatia 115,133 km² and 6.5 million (1941), proclaimed 10 April 1941.'),
    WC=('worldstatesmen_croatia_b24', 'WorldStatesmen.org, "Croatia" (Croatia.html: chronology, Poglavnik, king-designate, prime ministers, Axis '
        'occupation) (read in the built-in browser, S280)', 'https://www.worldstatesmen.org/Croatia.html',
        'The Independent State of Croatia 10 April 1941 – 8 May 1945 under Italo-German control (an Italian zone in the west to 10 September 1943); nominally '
        'a kingdom 15 May 1941 – 12 September 1943 (Tomislav II king-designate 18 May 1941 – 31 July 1943, never installed); Italian Dalmatia annexed 11 '
        'September 1943; Pavelić Poglavnik 10 April 1941 – 8 May 1945, prime minister to 2 September 1943, then Nikola Mandić; the German plenipotentiary '
        'general Glaise von Horstenau (9 September 1943 – 25 September 1944); population 6,193,000 (1941).'),
    LA=('enwiki_pashaliks_b24', 'English Wikipedia, "Pashalik of Scutari", "Bushati family", "Mehmed Bushati", "Kara Mahmud Pasha", "Mustafa Pasha '
        'Bushatli", "Pashalik of Berat", "Pashalik of Yanina", "Ali Pasha of Yanina", "Osman Pazvantoğlu", "Mani Peninsula", "Souli" (read through the API in '
        'the built-in browser, S280)', 'https://en.wikipedia.org/wiki/Pashalik_of_Scutari',
        'The Bushati pashas of Shkodër 1757–1831 (Mehmed, Mustafa, Kara Mahmud, Ibrahim, Mustafa Reshit) and their wars with Montenegro, Venice and the '
        'Porte; Kurt Ahmet Pasha and Ibrahim Pasha of Berat (1774–1809); Ali Pasha, appointed to Ioannina in 1788 and killed in 1822; Pazvantoğlu at Vidin '
        '(1794–1807).'),
    WA=('worldstatesmen_albania_b24', 'WorldStatesmen.org, "Albania" (Albania.htm: walis and pashas of Ishkodra and Berat) (read in the built-in browser, '
        'S280)', 'https://www.worldstatesmen.org/Albania.htm',
        'Pashas of Ishkodra: Mehmed Bushati 1768–1774, Mustafa 1774–1778, Kara Mahmud 1778 – 22 September 1796, Ibrahim 1796–1810, Mustafa Reshit 1810 – 9 '
        'October 1831 (Ottoman walis before 1768 and from 1831); pashas of Berat: Ahmet Kurt Pasha 1774–1787, Ibrahim Pasha 1787–1808.'),
    BR=('britannica_b24', 'Encyclopaedia Britannica, "Montenegro: History" and "Danilo I" (search extracts, S280)', 'https://www.britannica.com/place/Montenegro/History',
        'The vladika elective from 1519 to 1696, when Danilo Nikola Petrović was elected with the right to nominate his successor; the founder of the '
        'Petrović-Njegoš dynasty (1697–1918); Danilo II took the title of prince (gospodar), separating the state from the episcopal office.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SS = ';'.join((W, LS, WS))
SM = ';'.join((W, LM, WM))
SMB = ';'.join((W, LM, WM, BR))
SY = ';'.join((W, LY, WS))
SC_ = ';'.join((W, LY, WC))
SA = ';'.join((W, LA, WA))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs((2026 if e in ('', None) else int(e)) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体更替')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n >= 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': '' if e in ('', None) else str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, nen, nzh, sp=X, ep=X, cert=C, src=None):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=nen, note_zh=nzh)


# ------------------------------------------------------------------ date notes (S272 mini-format): 'D.M.Y', 'M.Y', 'Y', ranges with '–', terms with '; '
MON_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def _tok(t, fill=()):
    if t in ('present', ''):
        return ('present', '至今', [])
    c = t.startswith('c'); t = t[1:] if c else t
    q = '?' in t; t = t.replace('?', '')
    parts = t.split('.')
    if fill and len(parts[-1]) < 3:
        parts = parts + list(fill[len(parts):])
    y = parts[-1]; m = parts[-2] if len(parts) >= 2 else ''; dd = parts[-3] if len(parts) >= 3 else ''
    def mon(x, zh):
        if not x:
            return ''
        if zh:
            return f'{x}月'
        return '/'.join(MON_EN[int(v) - 1] for v in x.split('/'))
    en = ' '.join(v for v in (dd, mon(m, False), y) if v)
    zh = f'{y}年' + (mon(m, True) if m else '') + (f'{dd}日' if dd else '')
    return ('c. ' if c else '') + en + ('?' if q else ''), ('约' if c else '') + zh + ('？' if q else ''), parts
def _rng(r):
    if '–' not in r:
        return _tok(r)[:2]
    a, b = r.split('–')
    be, bz, bp = _tok(b)
    ae, az, _ = _tok(a, bp)
    return f'{ae} – {be}', f'{az}—{bz}'
def D(s):
    if s in ('', None):
        return 'not listed', '未列'
    out = [_rng(t.strip()) for t in s.split(';')]
    return '; '.join(o[0] for o in out), '；'.join(o[1] for o in out)
def N(wiki, ws='=', xen='', xzh='', wsname='WorldStatesmen'):
    we, wz = D(wiki)
    if ws is None:
        en, zh = f'enwiki list: {we}', f'英文维基列表：{wz}'
    else:
        se, sz = (we, wz) if ws == '=' else D(ws)
        en, zh = f'enwiki list: {we}; {wsname}: {se}', f'英文维基列表：{wz}；{wsname}：{sz}'
    return en + (f'. {xen}' if xen else ''), zh + (f'。{xzh}' if xzh else '')


# ------------------------------------------------------------------ 0. vocabulary
def g_(x):
    return f'{float(x):g}'
d.add_term('places', id='place.kragujevac', en='Kragujevac', zh='克拉古耶瓦茨', modern_en='Kragujevac', modern_zh='克拉古耶瓦茨', country='SRB',
           lat=g_('44.0101'), lon=g_('20.9172'), wikidata='Q167394', source=W, note_en='', note_zh='')
d.add_term('places', id='place.topola', en='Topola', zh='托波拉', modern_en='Topola', modern_zh='托波拉', country='SRB',
           lat=g_('44.25'), lon=g_('20.7'), wikidata='Q991072', source=W, note_en='', note_zh='')
d.set_term('places', 'place.zagreb', lat=g_('45.8131'), lon=g_('15.9775'), wikidata='Q1435', source=W,
           reason='coordinates and QID from the enwiki API "Zagreb" (S280)')
d.add_term('titles', id='title.president_of_the_governing_council', en='President of the Governing Council', zh='执政委员会主席',
           note_en='Head of the Serbian Governing Council (Praviteljstvujušči sovjet) of the First Serbian Uprising (1805–1813)',
           note_zh='第一次塞尔维亚起义之塞尔维亚执政委员会首脑（1805—1813年）', gender='n', rank_note='', source=W)
d.add_term('titles', id='title.poglavnik', en='Poglavnik', zh='波格拉夫尼克',
           note_en='"Leader": Ante Pavelić\'s style as head of the Ustaša movement and of the Independent State of Croatia (1941–1945); kept untranslated (A.4)',
           note_zh='“领袖”：安特·帕韦利奇作为乌斯塔沙运动与克罗地亚独立国首脑之称号（1941—1945年）；保留音译（A.4）', gender='n', rank_note='', source=W)

# ------------------------------------------------------------------ 1. polities, labels and spans
# --- the Prince-Bishopric of Montenegro (P00854): from 1697 (D2 a)
d.set_polity(MB, source=SMB, enwiki='Prince-Bishopric of Montenegro', wikidata='Q3324486', present_day_codes='MNE', name_zh='黑山都主教区')
assert [(s['start'], s['end']) for s in d.spans(MB)] == [('1697', '1852')]
d.set_span(MB, 1, start_precision=X, end_precision=X, certainty=C, source=SMB,
           note_en=TAG[0] + 'The Prince-Bishopric of Montenegro, from the election of Danilo Šćepčević Petrović-Njegoš as metropolitan of Cetinje (19 July 1697), '
           'who took the right to name his successor from his own family (Britannica; the office passed from uncle to nephew), united the tribes of Old Montenegro '
           'against the Ottomans (the uprising of 1702, WorldStatesmen) and allied with Russia (1711): the Ottoman suzerainty over the mountains was nominal (I1). '
           'The governors (guvernadur) of the Vukotić and Radonjić families shared secular authority until Petar II abolished the office (1832) and set up the '
           'Senate (1831); the Brda highlands were joined in 1796. D2 a. Nominal start: 1516 (Vavila elected by the clans; the elective vladikas, under the sanjak '
           'of Montenegro and then Scutari, were church leaders without their own succession or army, D2 b). Ends when Danilo II refused consecration and was '
           'proclaimed prince (13 March 1852): a theocracy became a secular hereditary principality (R1), P01011.',
           note_zh=TAG[1] + '黑山都主教区，自达尼洛·什切普切维奇·彼得罗维奇-涅戈什当选采蒂涅都主教（1697年7月19日）起算；其取得自本家族指定继承人之权（大英百科；由叔传侄），'
           '联合旧黑山诸部落反抗奥斯曼（1702年起义，WorldStatesmen）并与俄国结盟（1711年）：奥斯曼对山地之宗主权仅属名义（I1）。武科蒂奇与拉多尼奇家族之总督（guvernadur）分掌世俗权力，'
           '至彼得二世设元老院（1831年）并废总督之职（1832年）；1796年并入布尔达高地。D2 a。名义起始：1516年（瓦维拉由诸部落选出；选举产生之主教先后处于黑山桑贾克与斯库台治下，'
           '为无自身继承与军队之教会首领，D2 b）。达尼洛二世拒受祝圣并称亲王（1852年3月13日）而止：神权国家变为世俗世袭公国（R1），见P01011。')

# --- the Principality of Montenegro (P01011): relabelled (standards §8 label rule 2: the principality covers 58 of its 64 years)
d.set_polity(MN, source=SM, name_en='Principality of Montenegro', name_zh='黑山公国', enwiki='Principality of Montenegro', wikidata='Q779011',
             present_day_codes='MNE')
assert [(s['start'], s['end']) for s in d.spans(MN)] == [('1852', '1916')]
d.set_span(MN, 1, start_precision=X, end_precision=X, certainty=C, source=SM,
           note_en=TAG[0] + 'The Principality of Montenegro, from Danilo I\'s proclamation as hereditary prince (13 March 1852), separating the state from the '
           'episcopal office (R1); de facto independent, forced to acknowledge Ottoman suzerainty by the Convention of Scutari (1862) without Ottoman garrisons '
           'or administration (I1), recognised as independent at Berlin (13 July 1878). Nikola I granted a constitution (19 December 1905) and proclaimed himself '
           'king (28 August 1910) under it, a change of title (v1.7); the label follows the principality, which covers 58 of the 64 years (§8 label rule 2). Ends '
           'with the capitulation to Austria-Hungary (January 1916): only the king and a government in exile remained (§3.3a). Nominal end: 1918 (the Podgorica '
           'Assembly deposed Nikola and proclaimed union with Serbia, 26 November 1918; the government in exile lasted to 1922).',
           note_zh=TAG[1] + '黑山公国，自达尼洛一世称世袭亲王（1852年3月13日）、国家与主教职分离起算（R1）；事实独立，1862年《斯库台协定》迫其承认奥斯曼宗主权，然无奥斯曼驻军与行政（I1），'
           '1878年7月13日柏林会议承认独立。尼古拉一世颁布宪法（1905年12月19日），并依之称王（1910年8月28日），属称号变更（v1.7）；标签从公国，其占64年中之58年（§8标签规则2）。'
           '1916年1月向奥匈投降而止：仅余国王与流亡政府（§3.3a）。名义终止：1918年（波德戈里察议会废黜尼古拉并宣布与塞尔维亚合并，1918年11月26日；流亡政府存至1922年）。')

# --- the Kingdom of Serbia (P00953)
d.set_polity(SR, source=SS, enwiki='Kingdom of Serbia', wikidata='Q241748', present_day_codes='SRB')
assert [(s['start'], s['end']) for s in d.spans(SR)] == [('1815', '1918')]
d.set_span(SR, 1, start_precision=X, end_precision=X, certainty=C, source=SS,
           note_en=TAG[0] + 'Serbia from the Second Serbian Uprising under Miloš Obrenović (Takovo, 23 April 1815), recognised by the Porte as prince (1817) and as '
           'hereditary prince of an autonomous principality by the hatt-i sharifs of 1830 and 1833. Under Ottoman suzerainty, with Ottoman garrisons in the '
           'fortresses until 1867, it kept its own succession (the assembly chose and deposed princes, among them the Karađorđević Aleksandar, 1842–1858), army and '
           'wars (I5); independence was recognised at Berlin (13 July 1878). Milan I proclaimed himself king (6 March 1882) under the same constitution and dynasty, '
           'a change of title (v1.7); the label follows the latest name, as no name covers two-thirds of the years (§8 label rule 2). A new polity after Revolutionary '
           'Serbia (D1 a: Karađorđe\'s house did not return, §3.3 (1)). Occupied by Austria-Hungary and Bulgaria from October 1915; the government and army left '
           'the country through Albania for Corfu (December 1915) and the army re-entered Serbian territory at Kajmakčalan (September 1916) and Bitola (19 November '
           '1916), under a year without territory, so no gap (§3.3a). Ends with the union in the Kingdom of Serbs, Croats and Slovenes (1 December 1918).',
           note_zh=TAG[1] + '塞尔维亚，自米洛什·奥布雷诺维奇领导之第二次塞尔维亚起义（塔科沃，1815年4月23日）起算；1817年获奥斯曼承认为亲王，1830与1833年之敕令承认其为自治公国之世袭亲王。'
           '处奥斯曼宗主权下，至1867年要塞有奥斯曼驻军，然自有继承（议会选立与废黜亲王，其中有卡拉乔尔杰维奇家族之亚历山大，1842—1858年）、军队与战争（I5）；柏林会议（1878年7月13日）承认独立。'
           '米兰一世于同一宪法与王朝下称王（1882年3月6日），属称号变更（v1.7）；因无名称涵盖三分之二年份，标签从最后之名称（§8标签规则2）。为革命塞尔维亚之后之新政体（D1 a：卡拉乔尔杰家族未复位，§3.3（1））。'
           '1915年10月起为奥匈与保加利亚占领；政府与军队经阿尔巴尼亚撤至科孚（1915年12月），军队于凯马克恰兰（1916年9月）与比托拉（1916年11月19日）重返塞尔维亚领土，'
           '失去领土不足一年，故无中断（§3.3a）。1918年12月1日并入塞尔维亚人、克罗地亚人和斯洛文尼亚人王国而止。')

# --- the Kingdom of Yugoslavia (P01079)
d.set_polity(YU, source=SY, enwiki='Kingdom of Yugoslavia', wikidata='Q191077')
assert [(s['start'], s['end']) for s in d.spans(YU)] == [('1918', '1941')]
d.set_span(YU, 1, start_precision=X, end_precision=X, certainty=C, source=SY,
           note_en=TAG[0] + 'The Kingdom of Serbs, Croats and Slovenes, proclaimed by Prince-Regent Alexander (1 December 1918): the union of the Kingdom of Serbia '
           '(joined by Montenegro through the Podgorica Assembly) with the State of Slovenes, Croats and Serbs, a union that created a new state (R1) with a new '
           'name, the Vidovdan Constitution (1921) and new regnal numbers. Renamed Kingdom of Yugoslavia (3 October 1929) under King Alexander\'s dictatorship '
           '(v1.7); the constitution of 1931; Prince Paul\'s regency (1934–1941); the Banovina of Croatia (1939, X1026). Ends with the Axis invasion and the '
           'capitulation of 17 April 1941; the king and the government went into exile in London, and the forces of the Yugoslav Army in the Homeland held no '
           'territory as the state\'s government (§3.3a, as Norway and Greece). Nominal end: 1945 (the Constituent Assembly abolished the monarchy, 29 November '
           '1945; Peter II\'s regents sat in Belgrade from March 1945).',
           note_zh=TAG[1] + '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国，由摄政王亚历山大宣告成立（1918年12月1日）：塞尔维亚王国（黑山经波德戈里察议会并入）与斯洛文尼亚人、克罗地亚人和塞尔维亚人国合并，'
           '为创立新国家之合并（R1），具新国名、《维多夫丹宪法》（1921年）与新王号序数。1929年10月3日在亚历山大国王独裁下改称南斯拉夫王国（v1.7）；1931年宪法；保罗亲王摄政（1934—1941年）；'
           '克罗地亚省（1939年，X1026）。轴心国入侵与1941年4月17日投降而止；国王与政府流亡伦敦，祖国南斯拉夫军未以国家政府身份据有领土（§3.3a，同挪威与希腊）。'
           '名义终止：1945年（制宪议会废除君主制，1945年11月29日；彼得二世之摄政自1945年3月驻贝尔格莱德）。')


# --- adds (D1 a, D3 a, R6 b)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields=dict(region_id=SE, evidence_tier='A', **fields), spans=spans, phases=phases, ratings={}, source=src, reason_en=why)

RS = ADD(dict(name_en='Revolutionary Serbia', name_zh='革命塞尔维亚', present_day_codes='SRB', founder_en='Karađorđe', founder_zh='卡拉乔尔杰',
              wikidata='Q16086793', enwiki='Revolutionary Serbia'),
         [SP(1804, 1813, TAG[0] + 'Added (screening C103, D1 a): the state of the First Serbian Uprising, from the assembly at Orašac that chose Karađorđe as leader (15 '
             'February 1804, New Style). The rebels held most of the sanjak of Smederevo from 1804 and set up the Governing Council (August 1805); they took Belgrade '
             '(December 1806 – January 1807), rejected the autonomy of Ičko\'s Peace (1806) and allied with Russia (1807); the assembly made Karađorđe hereditary '
             'supreme leader (December 1808) and he headed the Council from January 1811 (I3, V3). The Treaty of Bucharest (1812) left Serbia to the Porte; the '
             'Ottoman offensive of 1813 took Belgrade and Karađorđe fled to Austria (3 October 1813, New Style). A polity of its own: in 1815 Miloš Obrenović led the '
             'Second Uprising and founded a new principality under Ottoman recognition, and Karađorđe\'s house did not return until 1842, by election (§3.3 (1), '
             '(4); P00953 restoration_of). Area from Cliopatria "Serbs" 1805–1813.',
             TAG[1] + '新增（筛选C103，D1 a）：第一次塞尔维亚起义之国家，自奥拉沙茨会议推举卡拉乔尔杰为领袖（新历1804年2月15日）起算。起义者自1804年据有斯梅代雷沃桑贾克大部，'
             '1805年8月设执政委员会；攻取贝尔格莱德（1806年12月—1807年1月），拒绝伊奇科和约之自治（1806年），与俄国结盟（1807年）；议会推卡拉乔尔杰为世袭最高领袖（1808年12月），'
             '1811年1月起其兼领执政委员会（I3，V3）。《布加勒斯特条约》（1812年）将塞尔维亚交还奥斯曼；1813年奥斯曼攻势取贝尔格莱德，卡拉乔尔杰逃往奥地利（新历1813年10月3日）。'
             '为独立政体：1815年米洛什·奥布雷诺维奇领导第二次起义，建立获奥斯曼承认之新公国，卡拉乔尔杰家族至1842年方经选举复位（§3.3（1）、（4）；P00953为其复辟）。面积据Cliopatria“Serbs”1805—1813年。',
             src=SS)],
         [P(1804, 1813, 'The First Serbian Uprising', '第一次塞尔维亚起义',
            'From the assembly at Orašac (1804): the war against the dahije, the Governing Council (1805), Ivankovac and Mišar, Belgrade taken (1806), Ičko\'s Peace '
            'rejected, the Russian alliance (1807), Karađorđe hereditary leader (1808), the Treaty of Bucharest (1812), until the Ottoman reconquest (1813).',
            '自奥拉沙茨会议（1804年）起：对达希耶之战，执政委员会（1805年），伊万科瓦茨与米沙尔之战，攻取贝尔格莱德（1806年），拒绝伊奇科和约，与俄结盟（1807年），'
            '卡拉乔尔杰为世袭领袖（1808年），《布加勒斯特条约》（1812年），至奥斯曼再征服（1813年）止。',
            short=('the whole span, under ten years', '整个时段，不足十年'))],
         SS, 'S280: Revolutionary Serbia (1804–1813), screening C103, D1 a')

SC = ADD(dict(name_en='Pashalik of Scutari', name_zh='斯库台帕夏辖区', present_day_codes='ALB;MNE', founder_en='Mehmed Bushati', founder_zh='穆罕默德·布沙蒂',
              wikidata='Q7141954', enwiki='Pashalik of Scutari'),
         [SP(1757, 1831, TAG[0] + 'Added (screening C100, D3 a): the Bushati pashalik of Shkodër. Mehmed Bushati, having eliminated two rival families, proclaimed '
             'himself pasha (1757, enwiki; WorldStatesmen lists Ottoman walis to 1768) and stopped remitting taxes; the governorship then passed within his house for '
             '74 years by its own process, the Porte\'s firmans confirming it (S184 R6 a). Kara Mahmud made war on Montenegro (1785, 1796) and Venice, defeated the '
             'Ottoman expeditions sent against him (1785–1787, 1793) and treated with Austria and Russia, before he fell at Krusi (1796); Ibrahim served the Porte '
             'against the Serbian rising, and Mustafa Reshit refused the sultan\'s reforms and was besieged at Rozafa by Reşid Mehmed Pasha (V3). Ends with Mustafa\'s '
             'surrender (October 1831) and the return of Ottoman walis.',
             TAG[1] + '新增（筛选C100，D3 a）：斯库台之布沙蒂帕夏辖区。穆罕默德·布沙蒂清除两个对立家族后自立为帕夏（1757年，英文维基；WorldStatesmen列奥斯曼总督至1768年），并停止上缴赋税；'
             '此后总督之职按本家族程序传承七十四年，奥斯曼敕令予以确认（S184 R6 a）。卡拉·马哈茂德攻黑山（1785、1796年）与威尼斯，击败奥斯曼派来之讨伐军（1785—1787、1793年），'
             '与奥地利、俄国交涉，后战死于克鲁西（1796年）；易卜拉欣为奥斯曼镇压塞尔维亚起义，穆斯塔法·雷希特拒行苏丹改革，被雷希德·穆罕默德帕夏围于罗扎法（V3）。'
             '1831年10月穆斯塔法投降、奥斯曼总督复任而止。', ep=X, cert=PR, src=SA)],
         [P(1757, 1796, 'Mehmed and Kara Mahmud Bushati', '穆罕默德与卡拉·马哈茂德·布沙蒂',
            'From Mehmed\'s seizure of the pashalik (1757): the war on Kurt Ahmet Pasha of Berat (1775), Kara Mahmud\'s expansion over northern Albania and Kosovo, '
            'his wars with Montenegro, Venice and the Porte, until his death at Krusi (1796).',
            '自穆罕默德据有帕夏辖区（1757年）起：攻培拉特之库尔特·艾哈迈德帕夏（1775年），卡拉·马哈茂德扩张至北阿尔巴尼亚与科索沃，与黑山、威尼斯及奥斯曼之战，至其死于克鲁西（1796年）止。'),
          P(1796, 1831, 'Ibrahim and Mustafa Reshit Bushati', '易卜拉欣与穆斯塔法·雷希特·布沙蒂',
            'From Ibrahim\'s succession (1796; Ph3: the house turned to the Porte\'s service): his campaigns against the Serbian rebels, Mustafa Reshit\'s rule from 1810, '
            'the Russo-Turkish war of 1828–1829 and his revolt, until the siege of Rozafa (1831).',
            '自易卜拉欣继位（1796年；Ph3：家族转而为奥斯曼效力）起：其讨伐塞尔维亚起义者，1810年起穆斯塔法·雷希特之治，1828—1829年俄土战争及其叛乱，至罗扎法之围（1831年）止。')],
         SA, 'S280: the Pashalik of Scutari (1757–1831), screening C100, D3 a (S184 R6 a)')

NDH = ADD(dict(name_en='Independent State of Croatia', name_zh='克罗地亚独立国', present_day_codes='HRV;BIH', founder_en='Ante Pavelić', founder_zh='安特·帕韦利奇',
               wikidata='Q153128', enwiki='Independent State of Croatia'),
          [SP(1943, 1945, TAG[0] + 'Added (screening C113, R6 b, standards I2 note): proclaimed on 10 April 1941 as German troops entered Zagreb, with Ante Pavelić '
              'as Poglavnik. By the Treaties of Rome (18 May 1941) it ceded most of Dalmatia to Italy, accepted no navy in the Adriatic, undertook to conclude the '
              'treaties Italy required on defence and foreign policy, and was declared a kingdom whose crown went to a Savoy prince named by Victor Emmanuel III '
              '(Tomislav II, never installed): it failed I2 T1 until Pavelić repealed the treaties on 10 September 1943 and annexed Italian Dalmatia (the period is '
              'entered in administrations.csv). From then it kept its own army, government and diplomacy beside German forces present by agreement, whose commanders '
              'directed the war against the Partisans (the French State reading, S239 R4 a). Nominal start: 1941 (the proclamation of 10 April 1941; under Italian '
              'protection by the treaties until 1943, R6 b). Ends when the Partisans took Zagreb (8 May 1945); the government had fled to Austria.',
              TAG[1] + '新增（筛选C113，R6 b，标准I2注释）：1941年4月10日德军进入萨格勒布之际宣告成立，安特·帕韦利奇为波格拉夫尼克。依《罗马条约》（1941年5月18日），其割让达尔马提亚大部予意大利，'
              '承诺不在亚得里亚海设海军，承担缔结意大利所要求之国防与外交条约，并宣布为王国，王冠归意王维托里奥·埃马努埃莱三世所指定之萨伏依亲王（托米斯拉夫二世，从未就位）：'
              '至1943年9月10日帕韦利奇废除诸条约并吞并意属达尔马提亚前，不符I2 T1（此期间记于属地表）。此后其自有军队、政府与外交，德军依协定驻扎，其司令官指挥对游击队之作战'
              '（法兰西国之解读，S239 R4 a）。名义起始：1941年（1941年4月10日宣告成立；依条约受意大利保护至1943年，R6 b）。1945年5月8日游击队攻取萨格勒布而止；政府已逃往奥地利。',
              cert=C, src=SC_)],
          [P(1943, 1945, 'The Independent State of Croatia after the Treaties of Rome', '罗马条约废除后之克罗地亚独立国',
             'From the repeal of the Treaties of Rome (10 September 1943): Italian Dalmatia annexed, Mandić\'s government, the German plenipotentiary general, the war '
             'against the Partisans and the Lorković–Vokić plot (1944), until the fall of Zagreb (May 1945).',
             '自废除《罗马条约》（1943年9月10日）起：吞并意属达尔马提亚，曼迪奇政府，德国全权将军，对游击队之战与洛尔科维奇—沃基奇密谋（1944年），至萨格勒布陷落（1945年5月）止。',
             short=('the whole span, under ten years', '整个时段，不足十年'))],
          SC_, 'S280: the Independent State of Croatia (1943–1945; nominal start 1941), screening C113, R6 b')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[MB] = d.rephase(MB, [
    P(1697, 1735, 'Danilo I', '达尼洛一世',
      'From Danilo\'s election (1697): the hereditary vladikas, the uprising of 1702, the alliance with Peter the Great and the war of 1711–1712, the Ottoman '
      'punitive campaigns (1712, 1714), until his death (1735).',
      '自达尼洛当选（1697年）起：世袭主教，1702年起义，与彼得大帝结盟及1711—1712年战争，奥斯曼讨伐（1712、1714年），至其卒（1735年）止。'),
    P(1735, 1784, 'Sava II, Vasilije and Šćepan Mali', '萨瓦二世、瓦西利耶与小斯切潘',
      'From Sava II\'s succession (1735): Vasilije\'s co-rule and journeys to Russia (1750–1766), the impostor Šćepan Mali (1767–1773), the Ottoman campaign of '
      '1768, Arsenije Plamenac, until Petar I\'s consecration (1784).',
      '自萨瓦二世继位（1735年）起：瓦西利耶共治并赴俄国（1750—1766年），冒名者小斯切潘（1767—1773年），1768年奥斯曼之役，阿尔塞尼耶·普拉梅纳茨，至彼得一世受祝圣（1784年）止。'),
    P(1784, 1830, 'Petar I', '彼得一世',
      'From Petar I\'s consecration (1784; Ph3: the Petrović line restored after Arsenije): the victories over Kara Mahmud at Martinići and Krusi (1796) and the '
      'Brda joined, the code of 1798, the war with France in Boka (1806–1813), until his death (1830).',
      '自彼得一世受祝圣（1784年；Ph3：阿尔塞尼耶之后彼得罗维奇一系复位）起：马尔蒂尼奇与克鲁西大胜卡拉·马哈茂德（1796年）并并入布尔达，1798年法典，博卡之对法战争（1806—1813年），至其卒（1830年）止。'),
    P(1830, 1852, 'Petar II Petrović-Njegoš', '彼得二世·彼得罗维奇-涅戈什',
      'From Petar II\'s succession (1830): the Senate (1831), the governorship abolished (1832), taxes and a guard, the wars over Grahovo and the Ottoman frontier, '
      'The Mountain Wreath (1847), until Danilo became prince (1852).',
      '自彼得二世继位（1830年）起：元老院（1831年），废总督（1832年），赋税与卫队，格拉霍沃与奥斯曼边境之战，《山地花环》（1847年），至达尼洛称亲王（1852年）止。')],
    source=SMB, reason='re-phased (§1a)')
PH[SR] = d.rephase(SR, [
    P(1815, 1838, 'Miloš Obrenović\'s autocracy', '米洛什·奥布雷诺维奇之专制',
      'From the Second Serbian Uprising (1815): the agreement with Marashli Ali Pasha, Miloš recognised as prince (1817), Karađorđe\'s murder, the hatt-i sharifs of '
      '1830 and 1833 and the frontier of 1833, the Sretenje Constitution (1835, suspended), until the "Turkish constitution" (December 1838).',
      '自第二次塞尔维亚起义（1815年）起：与马拉什利·阿里帕夏之协议，米洛什获承认为亲王（1817年），卡拉乔尔杰遇害，1830与1833年敕令及1833年边界，斯雷滕耶宪法（1835年，旋即中止），至“土耳其宪法”（1838年12月）止。'),
    P(1838, 1858, 'The Defenders of the Constitution', '护宪派时期',
      'From the constitution of 1838 (Ph2 a: the prince bound by the State Council): Miloš\'s abdication (1839), Mihailo\'s first reign, Aleksandar Karađorđević '
      '(1842), Garašanin\'s Načertanije (1844), the revolution of 1848 in Vojvodina and the Crimean War, until the St Andrew\'s Day Assembly (1858).',
      '自1838年宪法（Ph2 a：亲王受国务委员会约束）起：米洛什退位（1839年），米哈伊洛首次在位，亚历山大·卡拉乔尔杰维奇（1842年），加拉沙宁之《纲要》（1844年），1848年伏伊伏丁那革命与克里米亚战争，至圣安德烈日议会（1858年）止。'),
    P(1858, 1878, 'The Obrenović restoration and the wars of independence', '奥布雷诺维奇复辟与独立战争',
      'From the St Andrew\'s Day Assembly (1858; Ph3: the Obrenović house recalled): Miloš and Mihailo, the Ottoman garrisons withdrawn (1867), Mihailo\'s murder '
      '(1868), the regency and the constitution of 1869, the wars with the Ottomans (1876–1878), until independence at Berlin (1878).',
      '自圣安德烈日议会（1858年；Ph3：召回奥布雷诺维奇家族）起：米洛什与米哈伊洛，奥斯曼驻军撤离（1867年），米哈伊洛遇刺（1868年），摄政与1869年宪法，对奥斯曼战争（1876—1878年），至柏林会议独立（1878年）止。'),
    P(1878, 1903, 'Independence and the later Obrenović kings', '独立与后期奥布雷诺维奇诸王',
      'From independence (1878; Ph3): Niš, Pirot and Toplica, the kingdom (1882), the Timok rebellion (1883), the war with Bulgaria (1885), the constitution of '
      '1888, Milan\'s abdication and Alexander\'s regency and coups, until the May Coup (1903).',
      '自独立（1878年；Ph3）起：尼什、皮罗特与托普利察，王国（1882年），蒂莫克叛乱（1883年），对保加利亚战争（1885年），1888年宪法，米兰退位与亚历山大之摄政及政变，至五月政变（1903年）止。'),
    P(1903, 1918, 'Peter I: parliamentary rule and the wars of 1912–1918', '彼得一世：议会政治与1912—1918年诸战争',
      'From the May Coup (1903; Ph3: the Karađorđević house and the constitution of 1903): Pašić\'s Radicals, the Customs War (1906–1908) and the Bosnian crisis, '
      'the Balkan Wars (1912–1913), Sarajevo and the First World War, the retreat to Corfu and the Salonika front, until the union of 1 December 1918.',
      '自五月政变（1903年；Ph3：卡拉乔尔杰维奇家族与1903年宪法）起：帕希奇之激进党，关税战（1906—1908年）与波斯尼亚危机，巴尔干战争（1912—1913年），萨拉热窝事件与第一次世界大战，撤至科孚与萨洛尼卡战线，至1918年12月1日合并止。')],
    source=SS, reason='re-phased (§1a)')
PH[MN] = d.rephase(MN, [
    P(1852, 1878, 'Danilo I and the wars with the Ottomans', '达尼洛一世与对奥斯曼战争',
      'From Danilo\'s proclamation (1852): his code (1855), Grahovac (1858) and the frontier of 1859, Danilo\'s murder and Nikola I (1860), the war of 1862 and the '
      'Convention of Scutari, the war of 1876–1878, until independence at Berlin (1878).',
      '自达尼洛称亲王（1852年）起：其法典（1855年），格拉霍瓦茨之战（1858年）与1859年边界，达尼洛遇刺与尼古拉一世（1860年），1862年战争与《斯库台协定》，1876—1878年战争，至柏林会议独立（1878年）止。'),
    P(1878, 1905, 'Independent Montenegro under Nikola I', '尼古拉一世治下之独立黑山',
      'From independence (1878; Ph3): Podgorica, Nikšić, Bar and Ulcinj (1880), the State Council and ministries (1879), the General Property Code (1888), until '
      'the constitution of 1905.',
      '自独立（1878年；Ph3）起：波德戈里察、尼克希奇、巴尔与乌尔齐尼（1880年），国务委员会与各部（1879年），《财产通则》（1888年），至1905年宪法止。'),
    P(1905, 1916, 'The constitution, the kingdom and the wars', '宪法、王国与诸战争',
      'From the constitution of 19 December 1905 (Ph2 a): the parties and the "bomb affair" (1907), the kingdom (1910), the Balkan Wars and Scutari (1913), the '
      'First World War and Mojkovac, until the capitulation (January 1916).',
      '自1905年12月19日宪法（Ph2 a）起：诸政党与“炸弹案”（1907年），王国（1910年），巴尔干战争与斯库台（1913年），第一次世界大战与莫伊科瓦茨之战，至投降（1916年1月）止。')],
    source=SM, reason='re-phased (§1a)')
PH[YU] = d.rephase(YU, [
    P(1918, 1929, 'The Kingdom of Serbs, Croats and Slovenes', '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国',
      'From the union (1 December 1918): the Provisional National Representation, the Vidovdan Constitution (1921), Pašić\'s centralism and the Croatian Peasant '
      'Party, the treaties of Rapallo and Rome, the shooting in the Assembly (June 1928), until the royal dictatorship (6 January 1929).',
      '自合并（1918年12月1日）起：临时国民代表会议，《维多夫丹宪法》（1921年），帕希奇之集权与克罗地亚农民党，拉帕洛与罗马条约，议会枪击案（1928年6月），至国王独裁（1929年1月6日）止。'),
    P(1929, 1934, 'King Alexander\'s dictatorship', '亚历山大国王之独裁',
      'From the proclamation of 6 January 1929 (Ph2 a): the constitution suspended, the Kingdom of Yugoslavia and the banovinas (October 1929), the octroyed '
      'constitution of 1931, until the king\'s assassination at Marseille (9 October 1934).',
      '自1929年1月6日宣告（Ph2 a）起：中止宪法，南斯拉夫王国与诸省（1929年10月），1931年钦定宪法，至国王于马赛遇刺（1934年10月9日）止。'),
    P(1934, 1941, 'Prince Paul\'s regency', '保罗亲王摄政时期',
      'From Alexander\'s death (1934; Ph2 a: government under the constitution of 1931 by the regency): Stojadinović, the Concordat crisis, the Cvetković–Maček '
      'Agreement and the Banovina of Croatia (1939), the Tripartite Pact and the coup of 27 March 1941, until the Axis invasion (April 1941).',
      '自亚历山大之死（1934年；Ph2 a：摄政依1931年宪法施政）起：斯托亚迪诺维奇，政教协定危机，茨韦特科维奇—马切克协定与克罗地亚省（1939年），三国同盟条约与1941年3月27日政变，至轴心国入侵（1941年4月）止。',
      short=('a mandatory boundary (Ph2 a): the regency after the royal dictatorship, ended by the conquest', '强制分界（Ph2 a）：国王独裁后之摄政，以被征服终'))],
    source=SY, reason='re-phased (§1a)')
# the two-phase legacy pattern check for the kingdom's dictatorship phase (five years, Ph2 a)

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
JUL_EN, JUL_ZH = 'the Julian calendar was in force until 1919 and the lists mix Old and New Style', '1919年前行用儒略历，两列表新旧历混用'
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, acting=F, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SS, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SS, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Revolutionary Serbia: 4 rows added (D1 a)
add(RS, MON, VOZD, 'Karađorđe', '卡拉乔尔杰', 1804, 1813, '15.2.1804–21.9.1813', '2.2.1804–21.9.1813',
    'Chosen leader at Orašac; styled supreme commander, from 14 December 1808 hereditary supreme Serbian leader, and president of the Governing Council from 11 '
    'January 1811; fled to Austria (New Style 3 October 1813); WorldStatesmen gives Old Style dates', '于奥拉沙茨被推为领袖；称最高司令，1808年12月14日起为世袭塞尔维亚最高领袖，'
    '1811年1月11日起兼任执政委员会主席；逃往奥地利（新历1813年10月3日）；WorldStatesmen所列为旧历', alt_name_en='Đorđe Petrović', alt_name_zh='乔尔杰·彼得罗维奇')
GC = 'title.president_of_the_governing_council'
add(RS, HOG, GC, 'Matija Nenadović', '马蒂亚·内纳多维奇', 1805, 1807, '27.8.1805–4.1807', '12.8.1805–1.1807',
    'First president of the Governing Council (Praviteljstvujušči sovjet); WorldStatesmen gives Old Style dates', '执政委员会首任主席；WorldStatesmen所列为旧历')
add(RS, HOG, GC, 'Mladen Milovanović', '姆拉登·米洛瓦诺维奇', 1807, 1810, '4.1807–31.12.1810', '1.1808–1.1810',
    'WorldStatesmen names Sima Marković president from January 1807 to January 1808 (not in the enwiki list; not entered)', 'WorldStatesmen列西马·马尔科维奇为1807年1月至1808年1月之主席'
    '（英文维基列表未列；不录）')
add(RS, HOG, GC, 'Jakov Nenadović', '雅科夫·内纳多维奇', 1810, 1811, '31.12.1810–11.1.1811', '1.1810–10.1.1811',
    'The lists differ: eleven days (enwiki) or a year (WorldStatesmen); Karađorđe took the presidency himself on 11 January 1811', '两列表相异：十一日（英文维基）或一年'
    '（WorldStatesmen）；1811年1月11日卡拉乔尔杰自任主席', cert=PR)

# --- the Kingdom of Serbia: 74 legacy rows, 11 added (Milan II and the regents)
MILOS, AVR, SIM, HRI, GRU, PAS, RIS = '米洛什·奥布雷诺维奇一世', '阿夫拉姆·彼得罗尼耶维奇', '阿列克萨·西米奇', '尼古拉·赫里斯蒂奇', '萨瓦·格鲁伊奇', '尼古拉·帕希奇', '约万·里斯蒂奇'
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R017133', 1815, 1817, '23.4.1815–6.11.1817', '21.11.1815–6.11.1817', 'Grand Vožd of the Second Uprising (Takovo); recognised as prince by the assembly '
         '(6 November 1817); WorldStatesmen\'s New Style dates for Serbia as a state', '第二次起义之大沃日德（塔科沃）；议会承认其为亲王（1817年11月6日）；WorldStatesmen所列为新历，'
         '自塞尔维亚成国起算', {}),
        ('R017134', 1817, 1839, '6.11.1817–25.6.1839', '6.11.1817–13.6.1839', 'Hereditary prince by the hatt-i sharif of 1830; abdicated', '依1830年敕令为世袭亲王；退位', {}),
        ('R017135', 1836, 1839, '28.3.1836–26.2.1839', '=', 'Acting representative of the prince (WorldStatesmen); the start moved from 1838 to the list\'s date',
         '亲王代表（代理，WorldStatesmen）；起年由1838年改为列表日期', {'acting': T}),
        ('R017136', 1839, 1840, '26.2.1839–7.4.1840', '26.2.1839–8.5.1840', '', '', {'name_zh': AVR}),
        ('R017137', 1839, 1842, '8.7.1839–14.9.1842', '17.3.1840–14.9.1842', 'Under the regency council to March 1840 (WorldStatesmen); deposed by Vučić\'s rising',
         '至1840年3月由摄政委员会辅政（WorldStatesmen）；为武契奇起事所废', {}),
        ('R017138', 1840, 1840, '7.4.1840–15.5.1840', '8.5.1840–15.5.1840', 'Acting (WorldStatesmen)', '代理（WorldStatesmen）', {'acting': T}),
        ('R017139', 1840, 1842, '15.5.1840–7.9.1842', '15.5.1840–8.9.1842', '', '', {}),
        ('R017140', 1842, 1843, '7.9.1842–6.10.1843', '8.9.1842–20.6.1843', 'Chairman of the provisional administration to 7 November 1842; Aleksa Janković acted '
         'from June 1843 (WorldStatesmen)', '至1842年11月7日为临时行政当局主席；1843年6月起阿列克萨·扬科维奇代理（WorldStatesmen）', {'name_zh': AVR}),
        ('R017141', 1842, 1858, '14.9.1842–23.12.1858', '=', 'Elected by the assembly; re-elected after Russian objections (WorldStatesmen: a regency 20 June – 14 '
         'September 1843); abdicated at the St Andrew\'s Day Assembly', '经议会选举；因俄国反对而再度当选（WorldStatesmen：1843年6月20日至9月14日为摄政）；于圣安德烈日议会退位', {}),
        ('R017142', 1843, 1844, '6.10.1843–11.10.1844', '=', '', '', {'name_zh': SIM}),
        ('R017143', 1844, 1852, '11.10.1844–22.4.1852', '=', 'Aleksa Janković acted for him from October 1851 (WorldStatesmen)', '1851年10月起阿列克萨·扬科维奇代理'
         '（WorldStatesmen）', {'name_zh': AVR}),
        ('R017144', 1852, 1853, '22.4.1852–26.3.1853', '25.9.1852–26.3.1853', '', '', {}),
        ('R017145', 1853, 1855, '26.3.1853–28.12.1855', '=', '', '', {'name_zh': SIM}),
        ('R017146', 1855, 1856, '28.12.1855–10.6.1856', '=', '', '', {}),
        ('R017147', 1856, 1856, '10.6.1856–28.9.1856', '=', 'Acting (WorldStatesmen)', '代理（WorldStatesmen）', {'acting': T}),
        ('R017148', 1856, 1857, '28.9.1856–1.7.1857', '=', '', '', {'name_zh': SIM}),
        ('R017149', 1857, 1858, '1.7.1857–12.6.1858', '=', '', '', {}),
        ('R017150', 1858, 1859, '12.6.1858–18.4.1859', '=', 'Acting (WorldStatesmen)', '代理（WorldStatesmen）', {'acting': T}),
        ('R017151', 1858, 1860, '23.12.1858–26.9.1860', '24.12.1858–26.9.1860', 'Recalled by the St Andrew\'s Day Assembly; his representatives governed until he '
         'arrived (February 1859)', '圣安德烈日议会召回；其抵国前由其代表治理（至1859年2月）', {'name_zh': MILOS}),
        ('R017152', 1859, 1860, '18.4.1859–8.11.1860', '=', '', '', {}),
        ('R017153', 1860, 1861, '8.11.1860–21.10.1861', '=', '', '', {}),
        ('R017154', 1860, 1868, '26.9.1860–10.6.1868', '=', 'Assassinated at Košutnjak', '于科舒特尼亚克遇刺', {}),
        ('R017155', 1861, 1867, '21.10.1861–15.11.1867', '=', 'President of the ministry from the laws of 1861 (WorldStatesmen: chairman of the council of ministers '
         'from 22 March 1862)', '依1861年诸法为部长会议主席（WorldStatesmen：1862年3月22日起为部长会议主席）', {}),
        ('R017156', 1867, 1868, '3.12.1867–3.7.1868', '=', 'Jovan Ristić acted for eighteen days before him (not entered, under a month)', '其前约万·里斯蒂奇代理十八日'
         '（不足一月，不录）', {'name_zh': HRI}),
        ('R017157', 1868, 1869, '3.7.1868–8.8.1869', '=', '', '', {}),
        ('R017158', 1868, 1882, '10.6.1868–6.3.1882', '2.7.1868–6.3.1882', 'Under the regency of Blaznavac, Ristić and Gavrilović to 22 August 1872; proclaimed '
         'king (row R019249)', '至1872年8月22日由布拉兹纳瓦茨、里斯蒂奇与加夫里洛维奇摄政；后称王（见R019249）', {}),
        ('R017159', 1869, 1872, '8.8.1869–22.8.1872', '=', '', '', {}),
        ('R017160', 1872, 1873, '22.8.1872–5.4.1873', '=', '', '', {}),
        ('R017161', 1873, 1873, '5.4.1873–3.11.1873', '=', 'Acting to 14 April 1873 (WorldStatesmen)', '至1873年4月14日为代理（WorldStatesmen）', {'name_zh': RIS}),
        ('R017162', 1873, 1874, '3.11.1873–7.12.1874', '=', '', '', {}),
        ('R017163', 1874, 1875, '7.12.1874–3.2.1875', '=', '', '', {}),
        ('R017164', 1875, 1875, '3.2.1875–31.8.1875', '=', '', '', {}),
        ('R017165', 1875, 1875, '31.8.1875–8.10.1875', '=', '', '', {}),
        ('R017166', 1875, 1876, '8.10.1875–6.5.1876', '=', '', '', {}),
        ('R017167', 1876, 1878, '6.5.1876–13.10.1878', '=', '', '', {}),
        ('R017168', 1878, 1880, '13.10.1878–2.11.1880', '=', '', '', {'name_zh': RIS}),
        ('R017169', 1880, 1882, '2.11.1880–6.3.1882', '2.11.1880–13.10.1883', 'One term across the proclamation of the kingdom; the title changed with it (row '
         'R019248)', '王国宣告前后为同一任期；称号随之改变（见R019248）', {}),
        ('R019248', 1882, 1883, '6.3.1882–3.10.1883', '2.11.1880–13.10.1883', JUL_EN, JUL_ZH, {}),
        ('R019249', 1882, 1889, '6.3.1882–6.3.1889', '=', 'Proclaimed king; abdicated', '称王；退位', {}),
        ('R019250', 1883, 1884, '3.10.1883–19.2.1884', '13.10.1883–1.3.1884', JUL_EN, JUL_ZH, {'name_zh': HRI}),
        ('R019251', 1884, 1887, '19.2.1884–13.6.1887', '1.3.1884–13.6.1887', '', '', {}),
        ('R019252', 1887, 1888, '13.6.1887–1.1.1888', '13.6.1887–31.12.1887', JUL_EN, JUL_ZH, {'name_zh': RIS}),
        ('R019253', 1888, 1888, '1.1.1888–27.4.1888', '31.12.1887–26.4.1888', JUL_EN, JUL_ZH, {'name_zh': GRU}),
        ('R019254', 1888, 1889, '27.4.1888–19.1.1889', '26.4.1888–6.3.1889', '', '', {'name_zh': HRI}),
        ('R019255', 1889, 1889, '19.1.1889–7.3.1889', '6.3.1889–7.3.1889', '', '', {}),
        ('R019256', 1889, 1891, '7.3.1889–23.2.1891', '=', '', '', {'name_zh': GRU}),
        ('R019257', 1889, 1903, '6.3.1889–11.6.1903', '=', 'Under the regency to 13 April 1893, when he declared himself of age; killed in the May Coup', '至1893年4月13日'
         '由摄政辅政，是日宣布亲政；死于五月政变', {}),
        ('R019258', 1891, 1892, '23.2.1891–22.8.1892', '23.2.1891–21.8.1892', '', '', {'name_zh': PAS}),
        ('R019259', 1892, 1893, '22.8.1892–13.4.1893', '21.8.1892–13.4.1893', '', '', {}),
        ('R019260', 1893, 1893, '13.4.1893–5.12.1893', '=', '', '', {}),
        ('R019261', 1893, 1894, '5.12.1893–24.1.1894', '=', '', '', {'name_zh': GRU}),
        ('R019262', 1894, 1894, '24.1.1894–3.4.1894', '24.1.1894–2.4.1894', '', '', {}),
        ('R019263', 1894, 1894, '3.4.1894–27.10.1894', '2.4.1894–27.10.1894', '', '', {}),
        ('R019264', 1894, 1895, '27.10.1894–7.7.1895', '=', '', '', {'name_zh': HRI}),
        ('R019265', 1895, 1896, '7.7.1895–27.12.1896', '7.7.1895–29.12.1896', '', '', {}),
        ('R019266', 1896, 1897, '27.12.1896–19.10.1897', '29.12.1896–23.10.1897', '', '', {}),
        ('R019267', 1897, 1900, '19.10.1897–25.7.1900', '23.10.1897–24.7.1900', '', '', {}),
        ('R019268', 1900, 1901, '25.7.1900–3.4.1901', '24.7.1900–2.4.1901', '', '', {}),
        ('R019269', 1901, 1902, '3.4.1901–20.10.1902', '2.4.1901–20.10.1902', '', '', {}),
        ('R019270', 1902, 1902, '20.10.1902–20.11.1902', '20.10.1902–19.11.1902', '', '', {}),
        ('R019271', 1902, 1903, '20.11.1902–11.6.1903', '19.11.1902–11.6.1903', 'Killed in the May Coup', '死于五月政变', {}),
        ('R019272', 1903, 1903, '11.6.1903–4.10.1903', '=', 'Regent until Peter I was elected (11–25 June 1903, WorldStatesmen; under a month, not entered as regent)',
         '彼得一世当选前为摄政（1903年6月11—25日，WorldStatesmen；不足一月，不录为摄政）', {}),
        ('R019273', 1903, 1904, '4.10.1903–10.12.1904', '=', '', '', {'name_zh': GRU}),
        ('R019274', 1903, 1918, '15.6.1903–1.12.1918', '=', 'Elected by the National Assembly after the May Coup (§3.2); Crown Prince Alexander regent from June 1914; '
         'in exile on Corfu from late 1915', '五月政变后由国民议会选立（§3.2）；1914年6月起亚历山大王储摄政；1915年底起流亡科孚', {}),
        ('R019275', 1904, 1905, '10.12.1904–28.5.1905', '10.12.1904–29.5.1905', '', '', {'name_zh': PAS}),
        ('R019276', 1905, 1906, '28.5.1905–7.3.1906', '29.5.1905–14.3.1906', '', '', {}),
        ('R019277', 1906, 1906, '7.3.1906–29.4.1906', '14.3.1906–30.4.1906', '', '', {'name_zh': GRU}),
        ('R019278', 1906, 1908, '29.4.1906–20.7.1908', '30.4.1906–20.7.1908', '', '', {'name_zh': PAS}),
        ('R019279', 1908, 1909, '20.7.1908–22.2.1909', '20.7.1908–24.2.1909', '', '', {}),
        ('R019280', 1909, 1909, '22.2.1909–24.10.1909', '24.2.1909–24.10.1909', '', '', {}),
        ('R019281', 1909, 1911, '24.10.1909–4.7.1911', '24.10.1909–7.7.1911', '', '', {'name_zh': PAS}),
        ('R019282', 1911, 1912, '4.7.1911–18.6.1912', '7.7.1911–1.7.1912', 'Died in office', '卒于任上', {}),
        ('R019283', 1912, 1912, '18.6.1912–12.9.1912', '1.7.1912–12.9.1912', '', '', {}),
        ('R019284', 1912, 1918, '12.9.1912–1.12.1918', '=', 'On Corfu from late 1915 with the government; continued as acting prime minister of the new kingdom to 22 '
         'December 1918 (not entered there, under a month)', '1915年底起随政府驻科孚；于新王国续任代理首相至1918年12月22日（不足一月，不录于彼）', {'name_zh': PAS})]:
    acting = f.pop('acting', F)
    chk_id(rid, s, e, wiki, ws, xe, xz, acting=acting, **f)
add(SR, MON, PRINCE, 'Milan Obrenović II', '米兰·奥布雷诺维奇二世', 1839, 1839, '25.6.1839–8.7.1839', '13.6.1839–8.7.1839',
    'Mortally ill throughout his thirteen days; the provisional regency acted for him', '在位十三日间始终病重；由临时摄政代行')
for en, zh in [('Jevrem Obrenović', '叶夫雷姆·奥布雷诺维奇'), ('Toma Vučić Perišić', '托马·武契奇·佩里希奇'), ('Avram Petronijević', AVR)]:
    add(SR, REG, RGT, en, zh, 1839, 1840, '25.6.1839–14.3.1840', '15.6.1839–17.3.1840', 'Member of the regency council for Milan II and the minor Mihailo III',
        '米兰二世与未成年之米哈伊洛三世之摄政委员会成员')
for en, zh in [('Milivoje Blaznavac', '米利沃耶·布拉兹纳瓦茨'), ('Jovan Ristić', RIS), ('Jovan Gavrilović', '约万·加夫里洛维奇')]:
    add(SR, REG, RGT, en, zh, 1868, 1872, '10.6.1868–22.8.1872', '2.7.1868–22.8.1872', 'Member of the regency for the minor Milan; a provisional regency of Marinović, '
        'Lešjanin and Petrović governed for three weeks before it (WorldStatesmen; not entered)', '未成年之米兰之摄政成员；此前马里诺维奇、莱沙宁与彼得罗维奇之临时摄政治理三周'
        '（WorldStatesmen；不录）')
for en, zh, e, wiki, ws in [('Jovan Ristić', RIS, 1893, '6.3.1889–13.4.1893', '='), ('Jovan Belimarković', '约万·贝利马尔科维奇', 1893, '6.3.1889–13.4.1893', '='),
                            ('Kosta Protić', '科斯塔·普罗蒂奇', 1892, '6.3.1889–4.6.1892', '6.3.1889–16.6.1892')]:
    add(SR, REG, RGT, en, zh, 1889, e, wiki, ws, 'Member of the regency for the minor Alexander I under Milan\'s abdication act' + ('; died in office' if e == 1892 else
        '; ended when Alexander declared himself of age'), '依米兰退位诏为未成年之亚历山大一世之摄政成员' + ('；卒于任上' if e == 1892 else '；亚历山大宣布亲政而止'))
ALEX_EN, ALEX_ZH = 'Alexander Karađorđević', '亚历山大·卡拉乔尔杰维奇'
add(SR, REG, RGT, ALEX_EN, ALEX_ZH, 1914, 1918, '24.6.1914–1.12.1918', '5.7.1914–1.12.1918', 'Crown Prince, regent for his father Peter I; continued as regent of the '
    'Kingdom of Serbs, Croats and Slovenes (P01079)', '王储，为其父彼得一世摄政；续任塞尔维亚人、克罗地亚人和斯洛文尼亚人王国摄政（P01079）',
    alt_name_en='Alexander I of Yugoslavia', alt_name_zh='南斯拉夫亚历山大一世')

# --- the Prince-Bishopric of Montenegro: 7 legacy rows, 2 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R016113', 1697, 1735, '19.7.1697–11.1.1735', '19.7.1697–4.1.1735', 'Elected metropolitan of Cetinje with the right to name his successor (Britannica: '
         'nominated 1696); consecrated 1700', '当选采蒂涅都主教并有权指定继承人（大英百科：1696年获提名）；1700年受祝圣', {}),
        ('R016114', 1735, 1781, '11.1.1735–7.3.1781', '4.1.1735–7.3.1781', 'Coadjutor from 1719 (WorldStatesmen)', '1719年起为助理主教（WorldStatesmen）', {}),
        ('R016115', 1750, 1766, '11.8.1750–10.3.1766', '=', 'Co-ruler with Sava II (WorldStatesmen: regent); died in St Petersburg', '与萨瓦二世共治（WorldStatesmen：摄政）；'
         '卒于圣彼得堡', {}),
        ('R016116', 1781, 1784, '7.3.1781–15.5.1784', '=', 'Of the Plamenac family, outside the hereditary line (WorldStatesmen: regent)', '出自普拉梅纳茨家族，不在世袭系内'
         '（WorldStatesmen：摄政）', {}),
        ('R016117', 1784, 1830, '13.10.1784–30.10.1830', '3.1782–18.10.1830', 'Chosen in 1782 and consecrated in 1784 (the row follows the consecration)',
         '1782年获选，1784年受祝圣（本行以受祝圣起算）', {}),
        ('R016118', 1830, 1851, '30.10.1830–31.10.1851', '19.10.1830–19.10.1851', 'WorldStatesmen gives Old Style dates', 'WorldStatesmen所列为旧历', {}),
        ('R016119', 1851, 1852, '31.10.1851–13.3.1852', '1.1.1852–13.3.1852', 'Designated by Petar II; in Russia until early 1852, when he declined consecration and was '
         'proclaimed prince (row R018559)', '彼得二世所指定；1852年初前在俄国，其时拒受祝圣并称亲王（见R018559）', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SMB, **f)
add(MB, EFF, 'title.tsar', 'Šćepan Mali', '小斯切潘', 1767, 1773, '17.10.1767–22.9.1773', '=',
    'An impostor taken for the Russian emperor Peter III, acclaimed by the tribes and given civil authority by Sava II; he ruled from Cetinje until he was '
    'murdered (WorldStatesmen: titled Tsar)', '被视为俄国皇帝彼得三世之冒名者，为诸部落拥戴，萨瓦二世授以民政之权；自采蒂涅统治至遇害（WorldStatesmen：称沙皇）',
    src=SM, alt_name_en='Stephen the Little', alt_name_zh='斯切潘·马利')
add(MB, REG, RGT, 'Pero Tomov Petrović-Njegoš', '佩罗·托莫夫·彼得罗维奇-涅戈什', 1851, 1852, '', '20.10.1851–1.1.1852',
    'Elder brother of Petar II, proclaimed prince by the Senate while Danilo was in Russia (enwiki "Danilo I, Prince of Montenegro"); assumed the style but not the '
    'position of prince', '彼得二世之兄，达尼洛在俄期间元老院推之为亲王（英文维基“黑山亲王达尼洛一世”）；取亲王之称而未居其位', src=SM, cert=PR)

# --- the Principality of Montenegro: 7 legacy rows, 3 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R018559', 1852, 1860, '13.3.1852–13.8.1860', '=', 'Proclaimed hereditary prince; assassinated at Kotor', '称世袭亲王；于科托尔遇刺', {}),
        ('R018560', 1860, 1910, '13.8.1860–28.8.1910', '=', 'Proclaimed king (row R019609)', '称王（见R019609）', {}),
        ('R019609', 1910, 1916, '28.8.1910–26.11.1918', '=', 'In exile from January 1916 (clipped to the span); deposed by the Podgorica Assembly (26 November 1918)',
         '1916年1月起流亡（按时段截取）；为波德戈里察议会所废（1918年11月26日）', {}),
        ('R019608', 1907, 1912, '17.4.1907–19.6.1912', '16.4.1907–18.6.1912', 'One term across the proclamation of the kingdom (the start moved from 1910)',
         '王国宣告前后为同一任期（起年由1910年前移）', {}),
        ('R019610', 1912, 1913, '19.6.1912–8.5.1913', '18.6.1912–7.5.1913', 'Dušan Vukotić acted while he commanded in the Balkan War (not entered)', '其于巴尔干战争中统军期间'
         '由杜尚·武科蒂奇代理（不录）', {}),
        ('R019611', 1913, 1916, '8.5.1913–2.1.1916', '7.5.1913–15.7.1915', 'The lists differ on the end: enwiki keeps him in office to January 1916 with acting deputies, '
         'WorldStatesmen gives Milo Matanović from 15 July 1915', '两列表终年相异：英文维基以其在任至1916年1月并有代理，WorldStatesmen以米洛·马塔诺维奇自1915年7月15日继任', {}),
        ('R019612', 1916, 1916, '2.1.1916–12.5.1916', '2.1.1916–11.5.1916', 'Negotiated the capitulation; in exile in France from 25 January 1916 (clipped to the span)',
         '主持投降谈判；1916年1月25日起流亡法国（按时段截取）', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SM, **f)
for en, zh, s, e, wiki, ws in [('Lazar Mijušković', '拉扎尔·米尤什科维奇', 1905, 1906, '19.12.1905–24.11.1906', '18.12.1905–23.11.1906'),
                               ('Marko Radulović', '马尔科·拉杜洛维奇', 1906, 1907, '24.11.1906–1.2.1907', '23.11.1906–31.1.1907'),
                               ('Andrija Radović', '安德里亚·拉多维奇', 1907, 1907, '1.2.1907–17.4.1907', '31.1.1907–16.4.1907')]:
    add(MN, HOG, PM_S, en, zh, s, e, wiki, ws, 'Prime minister under the constitution of 1905; Božo Petrović-Njegoš\'s presidency of the council under the autocracy '
        '(1879–1905) is not entered (A.3)', '1905年宪法下之首相；专制时期博若·彼得罗维奇-涅戈什之部长会议主席任期（1879—1905年）不录（A.3）', src=SM)

# --- the Kingdom of Yugoslavia: 20 legacy rows, 5 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R019968', 1918, 1921, '1.12.1918–16.8.1921', '=', 'King of Serbia, then of the new kingdom; Crown Prince Alexander regent throughout', '先为塞尔维亚国王，后为新王国'
         '国王；亚历山大王储始终摄政', {}),
        ('R019967', 1918, 1919, '22.12.1918–16.8.1919', '=', 'Nikola Pašić acted from 1 December (21 days, not entered)', '尼古拉·帕希奇自12月1日代理（二十一日，不录）', {}),
        ('R019969', 1919, 1920, '16.8.1919–19.2.1920', '=', '', '', {}),
        ('R019970', 1920, 1920, '19.2.1920–16.5.1920', '=', '', '', {}),
        ('R019971', 1920, 1921, '16.5.1920–1.1.1921', '=', '', '', {}),
        ('R019972', 1921, 1924, '1.1.1921–28.7.1924', '1.1.1921–27.7.1924', '', '', {'name_zh': PAS}),
        ('R019973', 1921, 1934, '16.8.1921–9.10.1934', '=', 'Proclaimed the dictatorship (6 January 1929); assassinated at Marseille', '宣布独裁（1929年1月6日）；于马赛遇刺', {}),
        ('R019974', 1924, 1924, '28.7.1924–6.11.1924', '27.7.1924–6.11.1924', '', '', {}),
        ('R019975', 1924, 1926, '6.11.1924–8.4.1926', '=', '', '', {'name_zh': PAS}),
        ('R019976', 1926, 1927, '8.4.1926–17.4.1927', '=', '', '', {}),
        ('R019977', 1927, 1928, '17.4.1927–28.7.1928', '17.4.1927–27.7.1928', '', '', {}),
        ('R019978', 1928, 1929, '28.7.1928–7.1.1929', '27.7.1928–6.1.1929', 'Dismissed when the dictatorship was proclaimed', '宣布独裁时被免', {}),
        ('R019979', 1929, 1932, '7.1.1929–4.4.1932', '6.1.1929–4.4.1932', '', '', {}),
        ('R019980', 1932, 1932, '4.4.1932–3.7.1932', '=', '', '', {}),
        ('R019981', 1932, 1934, '3.7.1932–27.1.1934', '=', '', '', {}),
        ('R019982', 1934, 1934, '27.1.1934–22.12.1934', '27.1.1934–21.12.1934', 'Also regent for two days after Alexander\'s death (WorldStatesmen; not entered)',
         '亚历山大死后亦摄政两日（WorldStatesmen；不录）', {}),
        ('R019983', 1934, 1935, '22.12.1934–24.6.1935', '21.12.1934–24.6.1935', '', '', {}),
        ('R019984', 1934, 1941, '9.10.1934–29.11.1945', '=', 'Under Prince Paul\'s regency to 27 March 1941; in exile from April 1941 (clipped to the span); deposed by '
         'the Constituent Assembly (29 November 1945)', '至1941年3月27日由保罗亲王摄政；1941年4月起流亡（按时段截取）；为制宪议会所废（1945年11月29日）', {}),
        ('R019985', 1935, 1939, '24.6.1935–5.2.1939', '=', '', '', {}),
        ('R019986', 1939, 1941, '5.2.1939–27.3.1941', '=', 'Overthrown by the coup of 27 March 1941', '为1941年3月27日政变推翻', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SY, **f)
add(YU, HOG, PM_S, 'Dušan Simović', '杜尚·西莫维奇', 1941, 1941, '27.3.1941–11.1.1942', '=', 'Head of the government formed by the coup of 27 March 1941; in exile from '
    'April 1941 (clipped to the span)', '1941年3月27日政变所组政府之首脑；1941年4月起流亡（按时段截取）', src=SY)
add(YU, REG, RGT, ALEX_EN, ALEX_ZH, 1918, 1921, '1.12.1918–16.8.1921', '=', 'Prince-Regent for Peter I; king from 16 August 1921 (row R019973)', '为彼得一世摄政；'
    '1921年8月16日起为国王（见R019973）', src=SY, alt_name_en='Alexander I of Yugoslavia', alt_name_zh='南斯拉夫亚历山大一世')
for en, zh, kw in [('Paul Karađorđević', '帕夫莱·卡拉乔尔杰维奇', dict(alt_name_en='Prince Paul of Yugoslavia', alt_name_zh='南斯拉夫保罗亲王')),
                   ('Radenko Stanković', '拉登科·斯坦科维奇', {}), ('Ivo Perović', '伊沃·佩罗维奇', {})]:
    add(YU, REG, RGT, en, zh, 1934, 1941, '9.10.1934–27.3.1941', '11.10.1934–27.3.1941', 'Member of the regency for the minor Peter II under King Alexander\'s will, '
        'removed by the coup of 27 March 1941', '依亚历山大国王遗诏为未成年之彼得二世之摄政成员，为1941年3月27日政变所罢', src=SY, **kw)

# --- the Pashalik of Scutari: 5 rows added (D3 a)
for en, zh, s, e, wiki, ws, xe, xz, cert in [
        ('Mehmed Bushati', '穆罕默德·布沙蒂', 1757, 1775, '1757–6.1775', '1768–1774', 'Proclaimed himself pasha (1757, enwiki); WorldStatesmen lists him from 1768 after the '
         'Ottoman wali Ömer Pasha', '自立为帕夏（1757年，英文维基）；WorldStatesmen于奥斯曼总督欧麦尔帕夏之后自1768年列之', PR),
        ('Mustafa Bushati', '穆斯塔法·布沙蒂', 1775, 1778, '1774–1778', '1774–1778', 'Son of Mehmed; enwiki names him only in the infobox (1774–1778); the start follows Mehmed\'s '
         'death (June 1775)', '穆罕默德之子；英文维基仅于信息框列之（1774—1778年）；起年从穆罕默德之卒（1775年6月）', PR),
        ('Kara Mahmud Bushati', '卡拉·马哈茂德·布沙蒂', 1778, 1796, '1778–22.9.1796', '=', 'Killed at Krusi fighting the Piperi and Bjelopavlići; the enwiki article\'s list '
         'gives 1775', '与皮佩里和别洛帕夫利奇部落作战时死于克鲁西；英文维基条目之列表作1775年', C),
        ('Ibrahim Bushati', '易卜拉欣·布沙蒂', 1796, 1810, '1796–1810', '=', 'Brother of Kara Mahmud; beylerbey of Rumelia in the campaigns against the Serbian rebels',
         '卡拉·马哈茂德之弟；讨伐塞尔维亚起义者时任鲁米利亚贝勒贝伊', C),
        ('Mustafa Reshit Bushati', '穆斯塔法·雷希特·布沙蒂', 1810, 1831, '1810–1831', '1810–9.10.1831', 'Son of Kara Mahmud, the last hereditary pasha; surrendered at Rozafa',
         '卡拉·马哈茂德之子，末代世袭帕夏；于罗扎法投降', C)]:
    add(SC, MON, PASHA, en, zh, s, e, wiki, ws, xe, xz, src=SA, cert=cert)

# --- the Independent State of Croatia: 2 rows added (R6 b)
add(NDH, HOS, 'title.poglavnik', 'Ante Pavelić', '安特·帕韦利奇', 1943, 1945, '10.4.1941–8.5.1945', '=', 'Leader of the Ustaša movement and of the state; prime minister '
    'to 2 September 1943; the row is clipped to the span (nominal start 1941, R6 b); left Zagreb on 6 May 1945. Tomislav II, king-designate to 31 July 1943 and '
    'never installed, is not entered', '乌斯塔沙运动与国家之领袖；至1943年9月2日兼任首相；本行按时段截取（名义起始1941年，R6 b）；1945年5月6日离开萨格勒布。'
    '托米斯拉夫二世为候任国王至1943年7月31日，从未就位，不录', src=SC_, wsname='WorldStatesmen', sp=X)
add(NDH, HOG, PM_S, 'Nikola Mandić', '尼古拉·曼迪奇', 1943, 1945, '2.9.1943–8.5.1945', '=', 'Prime minister from 2 September 1943, eight days before the repeal of the '
    'Treaties of Rome', '1943年9月2日起任首相，在废除《罗马条约》前八日', src=SC_)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
OLD = (MB, SR, MN, YU)
ALL = (RS, MB, SR, MN, YU, SC, NDH)
SRC = {RS: SS, MB: SMB, SR: SS, MN: SM, YU: SY, SC: SA, NDH: SC_}
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

for pid_, s, e, val, nen, nzh in [
        (RS, 1804, 1813, 'gov.personalist', 'The elected supreme leader of the uprising, hereditary from December 1808, with the Governing Council and the assemblies of '
         'the chiefs (enwiki: autocracy de facto)', '起义推选之最高领袖，1808年12月起世袭，另有执政委员会与首领会议（英文维基：事实上之专制）'),
        (MB, 1697, 1852, 'gov.theocracy', 'Rule by the metropolitan of Cetinje, passed from uncle to nephew in the Petrović-Njegoš family, with the tribal assembly and the '
         'governors; the Senate from 1831', '采蒂涅都主教之统治，在彼得罗维奇-涅戈什家族中由叔传侄，另有部落会议与总督；1831年起有元老院'),
        (SR, 1815, 1838, 'gov.mon.absolute', 'Miloš\'s personal rule; the Sretenje Constitution of 1835 was suspended within weeks', '米洛什之个人统治；1835年斯雷滕耶宪法数周内即中止'),
        (SR, 1838, 1918, 'gov.mon.constitutional', 'The constitutions of 1838 (the State Council), 1869, 1888, 1901 and 1903; parliamentary government after 1903',
         '1838年（国务委员会）、1869、1888、1901与1903年宪法；1903年后为议会政府'),
        (MN, 1852, 1905, 'gov.mon.absolute', 'The prince\'s personal rule with the Senate, from 1879 the State Council and ministries', '亲王个人统治，有元老院，1879年起有国务委员会与各部'),
        (MN, 1905, 1916, 'gov.mon.constitutional', 'The constitution of 19 December 1905 and an elected assembly', '1905年12月19日宪法与民选议会'),
        (YU, 1918, 1929, 'gov.mon.constitutional', 'The Provisional National Representation, then the Vidovdan Constitution (1921): king and parliament', '临时国民代表会议，'
         '其后《维多夫丹宪法》（1921年）：国王与议会'),
        (YU, 1929, 1934, 'gov.mon.absolute', 'King Alexander\'s dictatorship; the octroyed constitution of 1931 kept power with the king', '亚历山大国王独裁；1931年钦定宪法仍使权归国王'),
        (YU, 1934, 1941, 'gov.mon.constitutional', 'The regency under the constitution of 1931, with governments responsible to the king and a restricted assembly',
         '依1931年宪法之摄政，政府对国王负责，议会受限'),
        (SC, 1757, 1831, 'gov.mon.absolute', 'Hereditary rule by the Bushati pashas under nominal Ottoman suzerainty (S184 R6 a)', '名义奥斯曼宗主权下布沙蒂帕夏之世袭统治（S184 R6 a）'),
        (NDH, 1943, 1945, 'gov.party', 'The Ustaša one-party state under the Poglavnik', '波格拉夫尼克治下之乌斯塔沙一党专政国家')]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh)

for pid_, s, e in [(RS, 1804, 1813), (MB, 1697, 1852), (SR, 1815, 1918), (MN, 1852, 1916)]:
    A(pid_, 'religion', 'rel.eastern_orthodoxy', 'official', s, e, 'Serbian Orthodox Christianity' + (', the metropolitan being the ruler' if pid_ == MB else
      ', the state religion'), '塞尔维亚东正教' + ('，都主教即统治者' if pid_ == MB else '，国教'))
    A(pid_, 'language', 'lang.serbo_croatian', 'official', s, e, 'Serbian (Church Slavonic in the church; Vuk Karadžić\'s orthography in Serbia from 1868)',
      '塞尔维亚语（教会用教会斯拉夫语；塞尔维亚1868年起用武克·卡拉季奇正字法）')
    A(pid_, 'ethnic_group', 'eth.serb' if pid_ in (RS, SR) else 'eth.montenegrin', 'predominant', s, e,
      'Serbs, with Vlachs and Roma (the census of 1866: Serbs 87%)' if pid_ in (RS, SR) else 'Montenegrins of the tribes of Old Montenegro and the Brda, who called '
      'themselves Serbs', '塞尔维亚人，兼有弗拉赫人与罗姆人（1866年人口普查：塞尔维亚人占87%）' if pid_ in (RS, SR) else '旧黑山与布尔达诸部落之黑山人，自称塞尔维亚人', cert=PR)
A(YU, 'religion', 'rel.eastern_orthodoxy', 'official', 1918, 1941, 'Serbian Orthodox Christianity, one of the recognised confessions (about half of the people)',
  '塞尔维亚东正教，受承认之宗教之一（约占人口半数）')
A(YU, 'religion', 'rel.catholicism', 'official', 1918, 1941, 'Catholic Christianity, a recognised confession (Croats and Slovenes)', '天主教，受承认之宗教（克罗地亚人与斯洛文尼亚人）', primary=F)
A(YU, 'religion', 'rel.islam', 'official', 1918, 1941, 'Islam, a recognised confession (Bosnian Muslims, Albanians, Turks)', '伊斯兰教，受承认之宗教（波斯尼亚穆斯林、阿尔巴尼亚人、土耳其人）', primary=F)
A(YU, 'language', 'lang.serbo_croatian', 'official', 1918, 1941, '"Serbo-Croato-Slovene" by the constitutions of 1921 and 1931', '1921与1931年宪法规定之“塞尔维亚-克罗地亚-斯洛文尼亚语”')
A(YU, 'language', 'lang.slovene', 'official', 1918, 1941, 'Slovene, part of the official language of the constitutions', '斯洛文尼亚语，宪法所定官方语言之一部分', primary=F)
A(YU, 'ethnic_group', 'eth.serb', 'major', 1918, 1941, 'Serbs, about 39% (Banac\'s reconstruction for 1918)', '塞尔维亚人，约39%（巴纳茨对1918年之重建）', cert=PR)
A(YU, 'ethnic_group', 'eth.croat', 'major', 1918, 1941, 'Croats, about 24% (1918)', '克罗地亚人，约24%（1918年）', cert=PR, primary=F)
A(YU, 'ethnic_group', 'eth.slovene', 'small', 1918, 1941, 'Slovenes, about 8.5% (1918)', '斯洛文尼亚人，约8.5%（1918年）', cert=PR, primary=F)
A(YU, 'ethnic_group', 'eth.serb', 'ruling', 1918, 1941, 'The Karađorđević house and a Serb-led army and administration', '卡拉乔尔杰维奇家族与塞尔维亚人主导之军队及行政', primary=F)
A(SC, 'religion', 'rel.sunni_islam', 'official', 1757, 1831, 'Sunni Islam, the religion of the pashas; Catholic and Orthodox subjects', '逊尼派伊斯兰教，帕夏之宗教；臣民有天主教徒与东正教徒')
A(SC, 'language', 'lang.albanian', 'official', 1757, 1831, 'Albanian, the language of the pashalik, beside Ottoman Turkish in administration', '阿尔巴尼亚语，帕夏辖区之语言，行政另用奥斯曼土耳其语', cert=PR)
A(SC, 'ethnic_group', 'eth.albanian', 'majority', 1757, 1831, 'Albanians, with Serbs and Montenegrins in the north and east', '阿尔巴尼亚人，北部与东部兼有塞尔维亚人与黑山人', cert=PR)
A(NDH, 'religion', 'rel.catholicism', 'official', 1943, 1945, 'Catholic Christianity; Islam also recognised, the Serbian Orthodox Church persecuted (a Croatian Orthodox '
  'Church from 1942)', '天主教；伊斯兰教亦获承认，塞尔维亚东正教会遭迫害（1942年起设克罗地亚东正教会）')
A(NDH, 'religion', 'rel.islam', 'official', 1943, 1945, 'Islam, a state religion beside Catholicism', '伊斯兰教，与天主教同为国教', primary=F)
A(NDH, 'language', 'lang.serbo_croatian', 'official', 1943, 1945, 'Croatian, with a purist orthography imposed by the regime', '克罗地亚语，政权强推纯正正字法')
A(NDH, 'ethnic_group', 'eth.croat', 'majority', 1943, 1945, 'Croats about half of the population, with Serbs about a third (persecuted and murdered in the genocide) and '
  'Bosnian Muslims', '克罗地亚人约占人口半数，塞尔维亚人约三分之一（遭迫害并在种族灭绝中被杀害），另有波斯尼亚穆斯林', cert=PR)
A(NDH, 'ethnic_group', 'eth.croat', 'ruling', 1943, 1945, 'The Ustaša movement', '乌斯塔沙运动', primary=F)

for pid_, s, e, pl, nen, nzh, cert in [
        (RS, 1804, 1807, 'place.topola', 'Topola, Karađorđe\'s seat; the Governing Council sat at Voljavča, Borak and Smederevo', '托波拉，卡拉乔尔杰之驻地；执政委员会先后驻沃利亚夫恰、'
         '博拉克与斯梅代雷沃', PR),
        (RS, 1807, 1813, 'place.belgrade', 'Belgrade, taken in December 1806 – January 1807', '贝尔格莱德，1806年12月—1807年1月攻取', C),
        (MB, 1697, 1852, 'place.cetinje', 'Cetinje, the metropolitan\'s monastery', '采蒂涅，都主教之修道院', C),
        (SR, 1815, 1841, 'place.kragujevac', 'Kragujevac from 1818 (WorldStatesmen); Miloš first sat at Gornja Crnuća (1815–1818)', '1818年起为克拉古耶瓦茨（WorldStatesmen）；'
         '米洛什初驻上茨尔努恰（1815—1818年）', PR),
        (SR, 1841, 1918, 'place.belgrade', 'Belgrade from 1841 (Kragujevac and Niš in 1914–1915, Corfu in exile)', '1841年起为贝尔格莱德（1914—1915年为克拉古耶瓦茨与尼什，流亡时为科孚）', C),
        (MN, 1852, 1916, 'place.cetinje', 'Cetinje', '采蒂涅', C),
        (YU, 1918, 1941, 'place.belgrade', 'Belgrade', '贝尔格莱德', C),
        (SC, 1757, 1831, 'place.skodra', 'Shkodër, with the castle of Rozafa', '斯库台，有罗扎法城堡', C),
        (NDH, 1943, 1945, 'place.zagreb', 'Zagreb', '萨格勒布', C)]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MB, 'official', 'Montenegro and the Hills', '黑山与山地', 1796, 1852, 'Crna Gora i Brda, after the Brda were joined under Petar I (enwiki)', '彼得一世并入布尔达后称“黑山与山地”（英文维基）'),
        (MB, 'historiographic', 'Metropolitanate of Cetinje', '采蒂涅都主教区', 1697, 1852, 'The name mostly used in historiography (enwiki)', '史学通用之名（英文维基）'),
        (MN, 'official', 'Kingdom of Montenegro', '黑山王国', 1910, 1916, 'Kraljevina Crna Gora from 28 August 1910', '1910年8月28日起称黑山王国'),
        (SR, 'official', 'Kingdom of Serbia', '塞尔维亚王国', 1882, 1918, 'Kraljevina Srbija from 6 March 1882', '1882年3月6日起称塞尔维亚王国'),
        (YU, 'official', 'Kingdom of Yugoslavia', '南斯拉夫王国', 1929, 1941, 'Kraljevina Jugoslavija from 3 October 1929', '1929年10月3日起称南斯拉夫王国'),
        (RS, 'alternative', 'Karađorđe\'s Serbia', '卡拉乔尔杰之塞尔维亚', 1804, 1813, 'Karađorđeva Srbija (enwiki)', '卡拉乔尔杰之塞尔维亚（英文维基）'),
        (SC, 'alternative', 'Bushati Pashalik', '布沙蒂帕夏辖区', 1757, 1831, 'Pashallëku i Shkodrës (enwiki)', '斯库台帕夏辖区（英文维基）'),
        (NDH, 'official', 'Nezavisna Država Hrvatska', '克罗地亚独立国', 1943, 1945, 'The official name (NDH)', '正式国名（NDH）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    pe = '' if pm != 'estimate' else '; rough estimate'
    pz = '' if pm != 'estimate' else '；粗略估计'
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{pe}).',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{pz}）。')
def GA(a, ay, name, yrs_, en_x='', zh_x=''):
    return (a, ay, 'gis', CLIO, PR, f'Cliopatria "{name}" {yrs_}' + (f'; {en_x}' if en_x else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{zh_x}' if zh_x else ''))
def PA(a, ay, en, zh, src=W, cert=C):
    return (a, ay, 'published', src, cert, en, zh)
def EA(a, ay, en, zh, src=W, cert=DI):
    return (a, ay, 'estimate', src, cert, en, zh)
def DA(a, ay, en, zh, src=W):
    return (a, ay, 'derived', src, PR, en, zh)
def EP_(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def PP(p, py, en, zh, src=W, m='published', cert=C):
    return (p, py, m, src, cert, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
LS2, LM2, LY2, LA2 = ';'.join((W, LS)), ';'.join((W, LM)), ';'.join((W, LY)), ';'.join((W, LA))
MEAS = {
  RS: [MM(GA(42.92, 1810, 'Serbs', '1805–1813'),
          EP_(0.4, 1810, 'enwiki gives 322,500–342,000 for the principality of 1815 on 24,440 km²; the rebel territory was larger', '英文维基称1815年公国24,440平方公里上有322,500—342,000人；'
              '起义领土较之为大', src=LS2))],
  MB: [MM(EA(2.5, 1720, 'Old Montenegro, the four nahiyas of Katuni, Lješani, Rijeka and Crmnica', '旧黑山，卡图尼、列沙尼、里耶卡与茨尔姆尼察四区', src=LM2),
          EP_(0.05, 1720, 'the tribes of Old Montenegro', '旧黑山诸部落', src=LM2)),
       MM(EA(2.5, 1760, 'Old Montenegro', '旧黑山', src=LM2), EP_(0.06, 1760, 'the tribes of Old Montenegro', '旧黑山诸部落', src=LM2)),
       MM(EA(4.5, 1800, 'with the Brda highlands, joined in 1796', '含1796年并入之布尔达高地', src=LM2), EP_(0.12, 1800, 'Old Montenegro and the Brda', '旧黑山与布尔达', src=LM2)),
       MM(DA(6.1, 1850, 'Cliopatria "Montenegro" 1853–1879, the frontier much as in the 1840s', 'Cliopatria“Montenegro”1853—1879年，边界与1840年代大致相同', src=';'.join((CLIO, W))),
          PP(0.2, 1852, 'WorldStatesmen: 200,000 (1852)', 'WorldStatesmen：200,000人（1852年）', src=WM, m='estimate', cert=PR))],
  SR: [MM(GA(41.42, 1834, 'Serbs', '1815–1847', 'enwiki gives 37,511 km² after the frontier of 1833', '英文维基称1833年边界后为37,511平方公里'),
          PP(0.6782, 1834, 'WorldStatesmen: 678,192 (1834)', 'WorldStatesmen：678,192人（1834年）', src=WS, m='census')),
       MM(GA(41.42, 1850, 'Serbs', '1849–1852', 'the same frontier', '同一边界'),
          PP(0.95, 1854, 'between WorldStatesmen\'s 678,192 (1834) and 1,108,568 (1863)', '介于WorldStatesmen之678,192人（1834年）与1,108,568人（1863年）之间', src=WS, m='derived', cert=PR)),
       MM(GA(41.4, 1866, 'Serbs', '1857–1876'), PP(1.2162, 1866, 'enwiki: census of 1866, 1,216,219', '英文维基：1866年人口普查1,216,219人', src=LS2, m='census')),
       MM(GA(49.72, 1890, 'Serbs', '1885–1910', 'with Niš, Pirot and Toplica (1878)', '含尼什、皮罗特与托普利察（1878年）'),
          PP(2.4929, 1900, 'enwiki: census of 1900, 2,492,882', '英文维基：1900年人口普查2,492,882人', src=LS2, m='census')),
       MM(GA(88.97, 1913, 'Serbs', '1913–1915', 'with the lands of the Treaty of Bucharest (1913)', '含《布加勒斯特条约》所得之地（1913年）'),
          EP_(4.5, 1914, 'the census of 1910 (2,922,058) and about 1.5 million in the lands of 1913', '1910年人口普查（2,922,058人）加1913年所得之地约150万人', cert=PR, src=LS2))],
  MN: [MM(GA(6.1, 1870, 'Montenegro', '1853–1879'), PP(0.21, 1870, 'WorldStatesmen\'s 200,000 for 1852 and the lands of 1859', 'WorldStatesmen1852年之200,000人加1859年所得之地',
                                                      src=WM, m='estimate', cert=DI)),
       MM(GA(8.8, 1890, 'Montenegro', '1885–1910', 'with Podgorica, Nikšić, Bar and Ulcinj', '含波德戈里察、尼克希奇、巴尔与乌尔齐尼'),
          EP_(0.25, 1900, 'the territory of Berlin; WorldStatesmen gives 200,000 in 1852 and 436,800 in 1918 (after the gains of 1913)', '柏林会议之领土；WorldStatesmen称1852年200,000人、'
              '1918年436,800人（含1913年所得）', src=WM)),
       MM(GA(14.17, 1913, 'Montenegro', '1913–1915', 'after the partition of the sanjak of Novi Pazar (1913); enwiki: about 14,000 km²', '瓜分新帕扎尔桑贾克之后（1913年）；英文维基：约14,000平方公里'),
          PP(0.4368, 1914, 'WorldStatesmen: 436,800 (1918, the territory of 1913)', 'WorldStatesmen：436,800人（1918年，1913年之领土）', src=WM, m='estimate', cert=PR))],
  YU: [MM(GA(246.17, 1925, 'Yugoslavia', '1920–1935'), PP(12.0173, 1918, 'enwiki: 12,017,323 (1918, Banac\'s reconstruction)', '英文维基：12,017,323人（1918年，巴纳茨之重建）', src=LY2, m='derived', cert=PR)),
       MM(GA(246.17, 1931, 'Yugoslavia', '1920–1935', 'the same layer', '同一图层'), PP(13.934, 1931, 'enwiki: 13,934,000 (census of 1931)', '英文维基：13,934,000人（1931年人口普查）', src=LY2, m='census')),
       MM(PA(247.542, 1941, 'enwiki: 247,542 km² (1941)', '英文维基：247,542平方公里（1941年）', src=LY2), PP(15.8394, 1941, 'enwiki: 15,839,364 (1941)', '英文维基：15,839,364人（1941年）', src=LY2, m='estimate', cert=PR))],
  SC: [MM(EA(25.0, 1790, 'northern Albania, most of Montenegro\'s lowlands and parts of Kosovo at Kara Mahmud\'s peak (enwiki); no map figure', '卡拉·马哈茂德鼎盛时之北阿尔巴尼亚、黑山低地大部'
              '与科索沃部分（英文维基）；无地图数据', src=LA2), EP_(0.4, 1790, 'the sanjaks of Scutari, Dukagjin and Prizren', '斯库台、杜卡吉恩与普里兹伦诸桑贾克', src=LA2)),
       MM(EA(15.0, 1820, 'the sanjak of Scutari with the lands added in 1828–1829', '斯库台桑贾克及1828—1829年所增之地', src=LA2), EP_(0.3, 1820, 'the sanjak of Scutari', '斯库台桑贾克', src=LA2))],
  NDH: [MM(DA(115.13, 1943, 'enwiki: 115,133 km² in 1941 (after Lohse), with Italian Dalmatia added in September 1943; Cliopatria "Independent State of Croatia" 1941–1943 draws '
               '96.2', '英文维基：1941年115,133平方公里（据洛泽），1943年9月另并入意属达尔马提亚；Cliopatria“Independent State of Croatia”1941—1943年绘为96.2', src=';'.join((W, LY))), EP_(6.3, 1943, 'enwiki: about 6.5 million (1941, after Lohse); WorldStatesmen: 6,193,000 (1941)', '英文维基：约650万人（1941年，据洛泽）；'
               'WorldStatesmen：6,193,000人（1941年）', cert=PR, src=';'.join((W, LY, WC))))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end']) if x['end'] else 2026) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 9999)))]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # Montenegro
    ('Election of Danilo I as metropolitan of Cetinje', '达尼洛一世当选采蒂涅都主教', 'evt.succession', 1697, 1697, [(MB, 'party', ST_)],
     'The tribal assembly chose Danilo Šćepčević of Njeguši (19 July 1697), who took the right to name his successor from his family.', '部落会议推选涅古希之达尼洛·什切普切维奇'
     '（1697年7月19日），其取得自本家族指定继承人之权。', dict(source=SMB)),
    ('Russo-Montenegrin campaign of 1711–1712', '1711—1712年俄黑联合作战', 'evt.war', 1711, 1712, [(MB, 'party', '')],
     'Answering Peter the Great\'s appeal in the Pruth war, Danilo raised the tribes against the Ottomans; an Ottoman army burned Cetinje in 1712.', '应彼得大帝于普鲁特战争中之号召，'
     '达尼洛发动诸部落反抗奥斯曼；1712年奥斯曼军焚毁采蒂涅。', dict(source=SM)),
    ('Battle of Krusi', '克鲁西之战', 'evt.battle', 1796, 1796, [(MB, 'party', ''), (SC, 'party', PH_)],
     'The Montenegrins under Petar I defeated Kara Mahmud Bushati, who was killed (22 September 1796); the Brda highlands joined Montenegro.', '彼得一世率黑山人击败卡拉·马哈茂德·布沙蒂，'
     '后者战死（1796年9月22日）；布尔达高地并入黑山。', dict(wikidata='', source=';'.join((SM, LA)))),
    ('Montenegrin Senate established', '黑山元老院设立', 'evt.reform', 1831, 1831, [(MB, 'party', '')],
     'Petar II set up the Governing Senate (1831) and abolished the governorship of the Radonjić family (1832), with a guard and the first taxes.', '彼得二世设立执政元老院（1831年），'
     '并废拉多尼奇家族之总督职（1832年），设卫队并首征赋税。', dict(source=SM)),
    ('Proclamation of the Principality of Montenegro', '黑山公国宣告成立', 'evt.reform', 1852, 1852, [(MB, 'party', EN_), (MN, 'party', ST_)],
     'Danilo declined consecration and was proclaimed hereditary prince with Russian approval (13 March 1852), separating the state from the episcopal office.',
     '达尼洛拒受祝圣，经俄国同意称世袭亲王（1852年3月13日），国家与主教职分离。', dict(source=SMB)),
    ('Battle of Grahovac', '格拉霍瓦茨之战', 'evt.battle', 1858, 1858, [(MN, 'party', '')],
     'Grand Duke Mirko Petrović routed an Ottoman army (May 1858); the frontier commission of 1859 gave Montenegro Grahovo and Rudine.', '米尔科·彼得罗维奇大公击溃奥斯曼军（1858年5月）；'
     '1859年边界委员会将格拉霍沃与鲁迪内划归黑山。', dict(source=SM)),
    ('Montenegrin–Ottoman War (1876–1878)', '黑山—奥斯曼战争（1876—1878年）', 'evt.war', 1876, 1878, [(MN, 'party', PH_)],
     'Montenegro joined the Herzegovina uprising and the Russian war; it took Nikšić, Bar and Podgorica and doubled its territory at Berlin.', '黑山加入黑塞哥维那起义与俄土战争；取尼克希奇、'
     '巴尔与波德戈里察，于柏林会议后领土倍增。', dict(source=SM)),
    ('Montenegrin constitution of 1905', '1905年黑山宪法', 'evt.constitution', 1905, 1905, [(MN, 'party', PH_)],
     'Nikola I granted a constitution with an elected assembly (19 December 1905).', '尼古拉一世颁布设民选议会之宪法（1905年12月19日）。', dict(source=SM)),
    ('Proclamation of the Kingdom of Montenegro', '黑山王国宣告成立', 'evt.reform', 1910, 1910, [(MN, 'party', '')],
     'On his jubilee Nikola I took the title of king (28 August 1910).', '尼古拉一世于在位五十周年之际称王（1910年8月28日）。', dict(source=SM)),
    ('Montenegrin capitulation of 1916', '1916年黑山投降', 'evt.invasion', 1916, 1916, [(MN, 'party', EN_), (AUH, 'party', '')],
     'Austria-Hungary took Mount Lovćen and Cetinje (January 1916); the army capitulated and the king and government left for Italy and France.', '奥匈攻取洛夫琴山与采蒂涅（1916年1月）；'
     '军队投降，国王与政府前往意大利与法国。', dict(source=SM)),
    ('Podgorica Assembly', '波德戈里察议会', 'evt.unification', 1918, 1918, [(SR, 'party', '')],
     'The Great National Assembly deposed Nikola I and proclaimed Montenegro\'s union with Serbia (26 November 1918).', '大国民议会废黜尼古拉一世并宣布黑山与塞尔维亚合并（1918年11月26日）。',
     dict(source=SM)),
    # Serbia
    ('First Serbian Uprising', '第一次塞尔维亚起义', 'evt.revolt', 1804, 1813, [(RS, 'party', ST_), (OTT, 'party', '')],
     'The rising against the dahije and then the Porte (14 February 1804 – October 1813), with Russian support from 1807, until the Ottoman reconquest.',
     '反抗达希耶、继而反抗奥斯曼朝廷之起义（1804年2月14日—1813年10月），1807年起有俄国支持，至奥斯曼再征服止。', dict(source=SS)),
    ('Serbian Governing Council established', '塞尔维亚执政委员会设立', 'evt.reform', 1805, 1805, [(RS, 'party', '')],
     'The assembly at Borak set up the Governing Council as the rebels\' central administration (August 1805).', '博拉克会议设立执政委员会，为起义者之中央行政机构（1805年8月）。', dict(source=SS)),
    ('Treaty of Bucharest (1812)', '1812年布加勒斯特条约', 'evt.treaty', 1812, 1812, [(RS, 'affected', ''), (OTT, 'party', ''), ('P00600', 'party', '')],
     'Russia made peace with the Ottomans and left Serbia to them with a promise of amnesty and self-government that the Porte did not keep.', '俄国与奥斯曼媾和，将塞尔维亚交还后者，'
     '附带之大赦与自治承诺未获履行。', dict(source=SS)),
    ('Ottoman reconquest of Serbia (1813)', '1813年奥斯曼再征服塞尔维亚', 'evt.invasion', 1813, 1813, [(RS, 'party', EN_), (OTT, 'party', '')],
     'Three Ottoman armies overran Serbia; Karađorđe fled to Austria and Belgrade fell (October 1813).', '三路奥斯曼军攻占塞尔维亚；卡拉乔尔杰逃往奥地利，贝尔格莱德陷落（1813年10月）。', dict(source=SS)),
    ('Second Serbian Uprising', '第二次塞尔维亚起义', 'evt.revolt', 1815, 1817, [(SR, 'party', ST_), (OTT, 'party', '')],
     'Miloš Obrenović raised the revolt at Takovo (23 April 1815) and reached an agreement with Marashli Ali Pasha that left the Serbs self-government.', '米洛什·奥布雷诺维奇于塔科沃起事'
     '（1815年4月23日），与马拉什利·阿里帕夏达成协议，塞尔维亚人获自治。', dict(source=SS)),
    ('Hatt-i sharif of 1830', '1830年敕令', 'evt.reform', 1830, 1830, [(SR, 'party', ''), (OTT, 'party', '')],
     'The sultan recognised Serbia as an autonomous principality with Miloš as hereditary prince (30 November 1830, Old Style); the frontier followed in 1833.', '苏丹承认塞尔维亚为自治公国，'
     '米洛什为世袭亲王（旧历1830年11月30日）；1833年定边界。', dict(source=SS)),
    ('Serbian constitution of 1838', '1838年塞尔维亚宪法', 'evt.constitution', 1838, 1838, [(SR, 'party', PH_)],
     'The "Turkish constitution", issued by the Porte, bound the prince to a State Council of life members (December 1838).', '奥斯曼颁布之“土耳其宪法”使亲王受终身制国务委员会约束（1838年12月）。', dict(source=SS)),
    ('St Andrew\'s Day Assembly', '圣安德烈日议会', 'evt.succession', 1858, 1858, [(SR, 'party', PH_)],
     'The assembly deposed Aleksandar Karađorđević and recalled Miloš Obrenović (December 1858).', '议会废黜亚历山大·卡拉乔尔杰维奇并召回米洛什·奥布雷诺维奇（1858年12月）。', dict(source=SS)),
    ('Ottoman withdrawal from the Serbian fortresses', '奥斯曼撤出塞尔维亚诸要塞', 'evt.treaty', 1867, 1867, [(SR, 'party', ''), (OTT, 'party', '')],
     'The Ottoman garrisons left Belgrade and the other fortresses (April 1867).', '奥斯曼驻军撤出贝尔格莱德及其他要塞（1867年4月）。', dict(source=SS)),
    ('Serbian–Ottoman Wars (1876–1878)', '塞尔维亚—奥斯曼战争（1876—1878年）', 'evt.war', 1876, 1878, [(SR, 'party', PH_), (OTT, 'party', '')],
     'Serbia went to war over the Herzegovina rising (1876), was defeated, and re-entered the war beside Russia (1877), taking Niš and Pirot.', '塞尔维亚因黑塞哥维那起义参战（1876年）而败，'
     '后随俄国再度参战（1877年），取尼什与皮罗特。', dict(source=SS)),
    ('Proclamation of the Kingdom of Serbia', '塞尔维亚王国宣告成立', 'evt.reform', 1882, 1882, [(SR, 'party', '')],
     'Milan I took the title of king (6 March 1882).', '米兰一世称王（1882年3月6日）。', dict(source=SS)),
    ('Serbo-Bulgarian War', '塞保战争', 'evt.war', 1885, 1885, [(SR, 'party', ''), (BULG, 'party', '')],
     'Milan attacked Bulgaria after the union with Eastern Rumelia and was defeated at Slivnitsa (November 1885).', '保加利亚与东鲁米利亚合并后米兰进攻保加利亚，于斯利夫尼察战败（1885年11月）。',
     dict(source=SS)),
    ('Serbian constitution of 1888', '1888年塞尔维亚宪法', 'evt.constitution', 1888, 1888, [(SR, 'party', '')],
     'A liberal constitution introduced parliamentary government; Alexander suspended it in 1894.', '自由主义宪法实行议会政府；1894年亚历山大中止之。', dict(source=SS)),
    ('May Coup (Serbia)', '五月政变（塞尔维亚）', 'evt.coup', 1903, 1903, [(SR, 'party', PH_)],
     'Army officers killed King Alexander and Queen Draga (11 June 1903); the assembly elected Peter Karađorđević.', '军官杀害亚历山大国王与德拉加王后（1903年6月11日）；议会选立彼得·卡拉乔尔杰维奇。',
     dict(source=SS)),
    ('Customs War (1906–1908)', '关税战（1906—1908年）', 'evt.economic_crisis', 1906, 1908, [(SR, 'party', ''), (AUH, 'party', '')],
     'Austria-Hungary closed its border to Serbian livestock; Serbia found new markets and ordered French arms.', '奥匈对塞尔维亚牲畜关闭边境；塞尔维亚另觅市场并向法国订购军火。', dict(source=SS)),
    ('Serbian campaign of 1914–1915', '1914—1915年塞尔维亚战役', 'evt.war', 1914, 1915, [(SR, 'party', ''), (AUH, 'party', ''), (BULG, 'party', '')],
     'Serbia threw back the Austro-Hungarian invasions at Cer and Kolubara (1914); the German, Austro-Hungarian and Bulgarian offensive of October 1915 drove the army '
     'and government through Albania to Corfu.', '塞尔维亚于采尔与科卢巴拉击退奥匈入侵（1914年）；1915年10月德奥保攻势迫使军队与政府经阿尔巴尼亚撤至科孚。', dict(source=SS)),
    ('Corfu Declaration', '科孚宣言', 'evt.treaty', 1917, 1917, [(SR, 'party', '')],
     'The Serbian government and the Yugoslav Committee agreed on a common kingdom of Serbs, Croats and Slovenes under the Karađorđević dynasty (20 July 1917).',
     '塞尔维亚政府与南斯拉夫委员会议定在卡拉乔尔杰维奇王朝下建立塞尔维亚人、克罗地亚人和斯洛文尼亚人共同王国（1917年7月20日）。', dict(source=SS)),
    # Yugoslavia
    ('Creation of the Kingdom of Serbs, Croats and Slovenes', '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国成立', 'evt.unification', 1918, 1918, [(SR, 'party', EN_), (YU, 'party', ST_)],
     'Prince-Regent Alexander proclaimed the union of Serbia with the State of Slovenes, Croats and Serbs (1 December 1918).', '摄政王亚历山大宣告塞尔维亚与斯洛文尼亚人、克罗地亚人和塞尔维亚人国合并'
     '（1918年12月1日）。', dict(source=SY)),
    ('Vidovdan Constitution', '维多夫丹宪法', 'evt.constitution', 1921, 1921, [(YU, 'party', '')],
     'The Constituent Assembly adopted a centralist constitution on St Vitus\'s Day (28 June 1921), without the Croatian Peasant Party.', '制宪议会于圣维特日通过集权宪法'
     '（1921年6月28日），克罗地亚农民党缺席。', dict(source=SY)),
    ('6 January Dictatorship', '一月六日独裁', 'evt.coup', 1929, 1929, [(YU, 'party', PH_)],
     'After the shooting in the Assembly King Alexander suspended the constitution and dissolved parliament (6 January 1929); the state was renamed Yugoslavia in October.',
     '议会枪击案后亚历山大国王中止宪法并解散议会（1929年1月6日）；10月国家改称南斯拉夫。', dict(source=SY)),
    ('Yugoslav constitution of 1931', '1931年南斯拉夫宪法', 'evt.constitution', 1931, 1931, [(YU, 'party', '')],
     'The king granted a constitution with a partly appointed senate and open voting (3 September 1931).', '国王颁布设部分任命之参议院与公开投票之宪法（1931年9月3日）。', dict(source=SY)),
    ('Assassination of King Alexander I', '亚历山大一世国王遇刺', 'evt.assassination', 1934, 1934, [(YU, 'party', PH_)],
     'A Macedonian revolutionary in Ustaša pay killed the king at Marseille (9 October 1934); Prince Paul\'s regency followed.', '受乌斯塔沙雇用之马其顿革命者于马赛刺杀国王（1934年10月9日）；'
     '保罗亲王随即摄政。', dict(source=SY)),
    ('Cvetković–Maček Agreement', '茨韦特科维奇—马切克协定', 'evt.reform', 1939, 1939, [(YU, 'party', '')],
     'The government and the Croatian Peasant Party created the autonomous Banovina of Croatia (26 August 1939).', '政府与克罗地亚农民党设立克罗地亚自治省（1939年8月26日）。', dict(source=SY)),
    ('Yugoslav coup d\'état of 27 March 1941', '1941年3月27日南斯拉夫政变', 'evt.coup', 1941, 1941, [(YU, 'party', '')],
     'Officers overthrew the regency two days after it joined the Tripartite Pact and declared Peter II of age; Simović formed a government.', '加入三国同盟条约两日后军官推翻摄政，'
     '宣布彼得二世亲政；西莫维奇组阁。', dict(source=SY)),
    ('Invasion of Yugoslavia', '入侵南斯拉夫', 'evt.invasion', 1941, 1941, [(YU, 'party', EN_), (GREICH, 'party', ''), (ITALY, 'party', ''), (HUN, 'party', ''), (BULG, 'party', '')],
     'Germany, Italy and Hungary invaded (6 April 1941); the army capitulated on 17 April and the country was partitioned.', '德国、意大利与匈牙利入侵（1941年4月6日）；军队于4月17日投降，国家遭瓜分。',
     dict(source=SY)),
    # the Independent State of Croatia
    ('Proclamation of the Independent State of Croatia', '克罗地亚独立国宣告成立', 'evt.independence', 1941, 1941, [(YU, 'affected', ''), (GREICH, 'party', '')],
     'Slavko Kvaternik proclaimed the state in Zagreb as German troops entered (10 April 1941); Pavelić arrived from Italy on 15 April.', '德军进入之际斯拉夫科·克瓦泰尔尼克于萨格勒布宣告建国'
     '（1941年4月10日）；帕韦利奇4月15日自意大利抵达。', dict(source=SC_)),
    ('Treaties of Rome (1941)', '1941年罗马条约', 'evt.treaty', 1941, 1941, [(ITALY, 'party', '')],
     'Pavelić ceded most of Dalmatia to Italy, renounced a navy in the Adriatic and accepted Italian protection and a Savoy king (18 May 1941).', '帕韦利奇割让达尔马提亚大部予意大利，'
     '放弃亚得里亚海海军，接受意大利保护与萨伏依国王（1941年5月18日）。', dict(source=SC_)),
    ('Repeal of the Treaties of Rome', '废除罗马条约', 'evt.independence', 1943, 1943, [(NDH, 'party', ST_)],
     'After Italy\'s armistice Pavelić declared the treaties void and annexed Italian Dalmatia (10–11 September 1943) (R6 b).', '意大利停战后帕韦利奇宣布诸条约无效并吞并意属达尔马提亚'
     '（1943年9月10—11日）（R6 b）。', dict(source=SC_)),
    ('Fall of Zagreb (1945)', '萨格勒布陷落（1945年）', 'evt.invasion', 1945, 1945, [(NDH, 'party', EN_)],
     'The Yugoslav Partisans entered Zagreb (8 May 1945); the Ustaša government and army fled towards Austria.', '南斯拉夫游击队进入萨格勒布（1945年5月8日）；乌斯塔沙政府与军队向奥地利逃窜。',
     dict(source=SC_)),
    # the Pashalik of Scutari
    ('Mehmed Bushati\'s seizure of Shkodër', '穆罕默德·布沙蒂据有斯库台', 'evt.revolt', 1757, 1757, [(SC, 'party', ST_), (OTT, 'affected', '')],
     'Mehmed Bushati eliminated two rival families and proclaimed himself pasha of Shkodër (1757).', '穆罕默德·布沙蒂清除两个对立家族并自立为斯库台帕夏（1757年）。', dict(source=SA, certainty=PR)),
    ('Kara Mahmud Bushati\'s wars with the Porte', '卡拉·马哈茂德·布沙蒂对奥斯曼之战', 'evt.war', 1785, 1793, [(SC, 'party', ''), (OTT, 'party', '')],
     'Kara Mahmud defeated the Ottoman expeditions sent to subdue him and was pardoned and reappointed (1785–1787, 1793).', '卡拉·马哈茂德击败奥斯曼讨伐军，旋获赦免并复任'
     '（1785—1787、1793年）。', dict(source=SA, certainty=PR)),
    ('Siege of Shkodër (1831)', '斯库台之围（1831年）', 'evt.siege', 1831, 1831, [(SC, 'party', EN_), (OTT, 'party', '')],
     'Reşid Mehmed Pasha besieged Mustafa Bushati in Rozafa until he surrendered (1831); Ottoman walis returned.', '雷希德·穆罕默德帕夏围穆斯塔法·布沙蒂于罗扎法至其投降（1831年）；'
     '奥斯曼总督复任。', dict(source=SA))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04298', MN, 'party', PH_, 'Montenegro\'s independence recognised, with Podgorica, Nikšić and Bar', '承认黑山独立，并得波德戈里察、尼克希奇与巴尔'),
         ('E05758', SR, 'party', '', 'Serbia took Kosovo, the Sanjak and Vardar Macedonia', '塞尔维亚取得科索沃、桑贾克与瓦尔达尔马其顿'),
         ('E05758', MN, 'party', '', 'Montenegro besieged Scutari and gained part of the Sanjak and Metohija', '黑山围斯库台，取得桑贾克与梅托希亚之部分'),
         ('E05760', SR, 'party', '', 'A signatory; Vardar Macedonia confirmed to Serbia', '签字国；确认瓦尔达尔马其顿归塞尔维亚'),
         ('E05760', MN, 'party', '', 'A signatory', '签字国'),
         ('E05641', YU, 'affected', '', 'Italy joined the invasion of April 1941 and annexed Dalmatia and Ljubljana', '意大利参与1941年4月入侵，吞并达尔马提亚与卢布尔雅那'),
         ('E05637', YU, '', '', '', '')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    if not role:
        continue
    if not any(r['event_id'] == eid and r['polity_id'] == pid_ for r in d.t['event_polities']):
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)
ndh_ev = [e for e in EV_IDS if d.event(e)['name_en'] in ('Proclamation of the Independent State of Croatia', 'Treaties of Rome (1941)')]
# the NDH's proclamation and the treaties fall before its span (nominal start 1941): kept unlinked to it (V33); see the span note

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s280_flag_check.py)
for pid_, s, e, file_, en, zh, src, nen, nzh in [
        (SR, 1882, 1918, 'State Flag of Serbia (1882-1918).svg', 'State flag of Serbia', '塞尔维亚国家旗', SS,
         'The red, blue and white tricolour with the royal arms, introduced with the kingdom (1882) as the state flag beside the plain civil tricolour (enwiki "Flag of '
         'Serbia"; WorldStatesmen: state flag 6 March 1882 – 1 December 1918).', '饰王室纹章之红蓝白三色旗，随王国（1882年）引入为国家旗，另有无饰之民用三色旗（英文维基“塞尔维亚国旗”；'
         'WorldStatesmen：国家旗1882年3月6日—1918年12月1日）。'),
        (YU, 1918, 1922, 'Flag of the Kingdom of Yugoslavia.svg', 'Flag of the Kingdom of Serbs, Croats and Slovenes', '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国国旗', SY,
         'The blue, white and red horizontal tricolour, the national flag from the union (fixed by the Vidovdan Constitution, 1921) (enwiki "Flag of Yugoslavia"; '
         'WorldStatesmen: 1 December 1918 – 17 April 1941).', '蓝白红横三色旗，自合并起为国旗（1921年《维多夫丹宪法》确定）（英文维基“南斯拉夫国旗”；WorldStatesmen：1918年12月1日—1941年4月17日）。'),
        (YU, 1922, 1941, 'Flag of the Kingdom of Yugoslavia (state).svg', 'State flag of Yugoslavia', '南斯拉夫国家旗', SY,
         'The tricolour with the state arms, the state flag from 28 February 1922 (WorldStatesmen: 28 February 1922 – 17 April 1941; Commons: state flag and ensign 1922–1941).',
         '饰国徽之三色旗，1922年2月28日起为国家旗（WorldStatesmen：1922年2月28日—1941年4月17日；维基共享：1922—1941年国家旗与军旗）。'),
        (NDH, 1943, 1945, 'Flag of Independent State of Croatia.svg', 'Flag of the Independent State of Croatia', '克罗地亚独立国国旗', SC_,
         'The red, white and blue tricolour with the chequered shield and the Ustaša U, laid down in 1941 (enwiki "Independent State of Croatia"; WorldStatesmen: state flag '
         '28 April 1941 – 8 May 1945); the row starts with the span (1943).', '饰红白格盾与乌斯塔沙U字之红白蓝三色旗，1941年确定（英文维基“克罗地亚独立国”；WorldStatesmen：国家旗1941年4月28日—'
         '1945年5月8日）；本行自时段之始（1943年）起。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X, commons_file=file_, name_en=en, name_zh=zh, evidence='official',
               certainty=C, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. administrations (W10): occupations and client states on the polities' land
AD = []
for kw in [
        dict(name_en='Austro-Hungarian-occupied Serbia (1915–1918)', name_zh='奥占塞尔维亚（1915—1918年）', type='military_occupation', start=1915, end=1918,
             admin_polity_ids=AUH, native_polity_id='', present_day_codes='SRB', certainty=C, source=SS,
             note_en='Northern and western Serbia with Belgrade under Austro-Hungarian commanders from October 1915 and the military governors-general from 1 January 1916 to '
             '1 November 1918 (WorldStatesmen); the Serbian state (P00953) continued on the Salonika front (no gap, §3.3a), so no native polity is set.', note_zh='塞尔维亚北部与西部及贝尔格莱德，1915年10月起受奥匈司令官管辖，'
             '1916年1月1日至1918年11月1日由军事总督管辖（WorldStatesmen）；塞尔维亚国家（P00953）于萨洛尼卡战线延续（无中断，§3.3a），故不设本土政体。'),
        dict(name_en='Bulgarian-occupied Serbia (1915–1918)', name_zh='保占塞尔维亚（1915—1918年）', type='military_occupation', start=1915, end=1918, admin_polity_ids=BULG,
             native_polity_id='', present_day_codes='SRB;MKD', certainty=C, source=SS,
             note_en='Eastern Serbia as the Moravian Military Inspection Oblast and Vardar Macedonia under Bulgaria (27 November 1915 – October 1918, WorldStatesmen); land of P00953, which continued (no native polity set).',
             note_zh='塞尔维亚东部为摩拉瓦军事监察区，瓦尔达尔马其顿亦归保加利亚管辖（1915年11月27日—1918年10月，WorldStatesmen）；为延续中之P00953之地（不设本土政体）。'),
        dict(name_en='Austro-Hungarian Military General Government of Montenegro (1916–1918)', name_zh='奥匈黑山军事总督府（1916—1918年）', type='military_occupation', start=1916, end=1918,
             admin_polity_ids=AUH, native_polity_id=MN, present_day_codes='MNE', certainty=C, source=SM,
             note_en='Montenegro after the capitulation, under the military governors-general (14 January 1916 – 4 November 1918, WorldStatesmen); the king and government '
             'in exile.', note_zh='投降后之黑山，由军事总督管辖（1916年1月14日—1918年11月4日，WorldStatesmen）；国王与政府流亡。'),
        dict(name_en='German Military Administration in Serbia (1941–1944)', name_zh='德国驻塞尔维亚军事管理当局（1941—1944年）', type='military_occupation', start=1941, end=1944,
             admin_polity_ids=GREICH, native_polity_id=YU, present_day_codes='SRB', certainty=C, source=SY,
             note_en='Serbia and the Banat under the German military commanders (13 April 1941 – 20 October 1944, WorldStatesmen).', note_zh='塞尔维亚与巴纳特由德国军事司令管辖'
             '（1941年4月13日—1944年10月20日，WorldStatesmen）。'),
        dict(name_en='Government of National Salvation (1941–1944)', name_zh='救国政府（1941—1944年）', type='client_state', start=1941, end=1944, admin_polity_ids=GREICH,
             native_polity_id=YU, present_day_codes='SRB', certainty=C, source=SY,
             note_en='Aćimović\'s council of commissioners and Milan Nedić\'s government in Belgrade under the German military commander (30 April 1941 – October 1944; X1032, i2_t2).',
             note_zh='阿契莫维奇之委员会与米兰·内迪奇之贝尔格莱德政府，受德国军事司令节制（1941年4月30日—1944年10月；X1032，i2_t2）。'),
        dict(name_en='Italian Governorate of Montenegro (1941–1943)', name_zh='意大利黑山总督府（1941—1943年）', type='military_occupation', start=1941, end=1943, admin_polity_ids=ITALY,
             native_polity_id=YU, present_day_codes='MNE', certainty=C, source=SM,
             note_en='Montenegro under the Italian civil commissioner and governors (from April 1941; the uprising of July 1941), then German commanders from September 1943 to '
             'November 1944 (WorldStatesmen; X1032).', note_zh='黑山由意大利民政专员与总督管辖（1941年4月起；1941年7月起义），1943年9月至1944年11月由德国司令管辖（WorldStatesmen；X1032）。'),
        dict(name_en='Italian-annexed Dalmatia and the Province of Ljubljana (1941–1943)', name_zh='意大利吞并之达尔马提亚与卢布尔雅那省（1941—1943年）', type='military_occupation',
             start=1941, end=1943, admin_polity_ids=ITALY, native_polity_id=YU, present_day_codes='HRV;SVN;MNE', certainty=C, source=SY,
             note_en='The Governorate of Dalmatia (with Split, Šibenik and Kotor) and the Province of Ljubljana, annexed by Italy (May 1941) until the armistice of September '
             '1943; a wartime annexation undone by the war\'s outcome (§7b D4 a).', note_zh='达尔马提亚总督府（含斯普利特、希贝尼克与科托尔）与卢布尔雅那省，1941年5月为意大利吞并，'
             '至1943年9月停战；属战争结果所撤销之战时吞并（§7b D4 a）。'),
        dict(name_en='German-annexed Lower Styria and Upper Carniola (1941–1945)', name_zh='德国吞并之下施蒂利亚与上卡尼奥拉（1941—1945年）', type='military_occupation', start=1941, end=1945,
             admin_polity_ids=GREICH, native_polity_id=YU, present_day_codes='SVN', certainty=C, source=SY,
             note_en='Northern Slovenia under the Gauleiters of Styria and Carinthia, treated as annexed (April 1941 – May 1945); a wartime annexation undone by the war\'s outcome.',
             note_zh='斯洛文尼亚北部由施蒂利亚与克恩顿大区长官管辖并视为已吞并（1941年4月—1945年5月）；属战争结果所撤销之战时吞并。'),
        dict(name_en='Hungarian-occupied Bačka, Baranja, Međimurje and Prekmurje (1941–1944)', name_zh='匈占巴奇卡、巴拉尼亚、梅吉穆列与普雷克穆列（1941—1944年）', type='military_occupation',
             start=1941, end=1944, admin_polity_ids=HUN, native_polity_id=YU, present_day_codes='SRB;HRV;SVN', certainty=C, source=SY,
             note_en='The lands Hungary took in April 1941 and treated as annexed until the Soviet and Partisan advance (autumn 1944).', note_zh='匈牙利于1941年4月夺取并视为已吞并之地，'
             '至苏军与游击队推进（1944年秋）。'),
        dict(name_en='Bulgarian-occupied Macedonia and southern Serbia (1941–1944)', name_zh='保占马其顿与南塞尔维亚（1941—1944年）', type='military_occupation', start=1941, end=1944,
             admin_polity_ids=BULG, native_polity_id=YU, present_day_codes='MKD;SRB', certainty=C, source=SY,
             note_en='Vardar Macedonia and the Pirot and Vranje districts annexed by Bulgaria (April 1941), with southern Pomoravlje occupied for the Germans from 31 December '
             '1941, until September 1944 (WorldStatesmen).', note_zh='瓦尔达尔马其顿与皮罗特、弗拉涅地区为保加利亚吞并（1941年4月），1941年12月31日起另为德国占领南波莫拉夫列，至1944年9月'
             '（WorldStatesmen）。'),
        dict(name_en='Kosovo and western Macedonia under Italian Albania (1941–1943)', name_zh='意属阿尔巴尼亚治下之科索沃与西马其顿（1941—1943年）', type='military_occupation', start=1941, end=1943,
             admin_polity_ids=ITALY, native_polity_id=YU, present_day_codes='XKX;MKD;MNE', certainty=C, source=SY,
             note_en='The lands joined to the Albanian protectorate of the Italian crown (X1033) in 1941, under German control after September 1943.', note_zh='1941年并入意大利王冠下阿尔巴尼亚'
             '保护国（X1033）之地，1943年9月后归德国控制。'),
        dict(name_en='Independent State of Croatia under the Treaties of Rome (1941–1943)', name_zh='罗马条约下之克罗地亚独立国（1941—1943年）', type='client_state', start=1941, end=1943,
             admin_polity_ids=';'.join((ITALY, GREICH)), native_polity_id=YU, present_day_codes='HRV;BIH', certainty=C, source=SC_,
             note_en='Pavelić\'s state from its proclamation (10 April 1941) to the repeal of the Treaties of Rome (10 September 1943), under Italian protection with German '
             'and Italian zones (R6 b: I2 T1); it continues as the polity P-NDH from 1943.', note_zh='帕韦利奇之国，自宣告成立（1941年4月10日）至废除《罗马条约》（1943年9月10日），'
             '受意大利保护并分德意两区（R6 b：I2 T1）；1943年起以政体延续。')]:
    if kw['native_polity_id'] == YU and kw['name_en'].startswith('Independent State'):
        kw['note_en'] = kw['note_en'].replace('P-NDH', NDH); kw['note_zh'] = kw['note_zh'].replace('以政体延续', f'以政体{NDH}延续')
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (D4 a; screening C100)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Albanian and Rumelian pashaliks held by single governors (Ali Pasha\'s Yanina 1788–1822, Kurt Ahmet Pasha\'s and Ibrahim Pasha\'s Berat 1774–1809, '
         'Pazvantoğlu\'s Vidin 1794–1807)', '由单一总督据有之阿尔巴尼亚与鲁米利亚诸帕夏辖区（阿里帕夏之亚尼纳1788—1822年、库尔特·艾哈迈德帕夏与易卜拉欣帕夏之培拉特1774—1809年、帕兹万奥卢之维丁1794—1807年）',
         1774, 1822, '', '', 'i5_v1', OTT, SA,
         'Tested (S280, screening C100, D4 a; S184 R6 a): Ali Pasha of Tepelenë, appointed to Ioannina by the Porte (1788) and confirmed in further sanjaks for his sons, '
         'built an army, made war on the Souliotes, Berat and the French and treated with France and Britain, but the governorship never passed within his house and the '
         'Porte removed him by war (1820–1822), as Jazzar Pasha (X0745). Kurt Ahmet Pasha of Berat, granted his lands for service against the Bushati (1774), was followed '
         'by his ally Ibrahim Pasha, not by his house, until Ali took Berat (1809). Osman Pazvantoğlu held Vidin as a rebel and, from 1799, a pardoned pasha until his death '
         '(1807). None passed the house-succession test (I5 V1).',
         '已检验（S280，筛选C100，D4 a；S184 R6 a）：泰佩莱纳之阿里帕夏由奥斯曼朝廷任命至约阿尼纳（1788年），并为其诸子续得桑贾克，建军，攻苏利人、培拉特与法国人，与法英交涉，'
         '然总督之职从未于其家族内传承，朝廷以战争罢之（1820—1822年），同贾扎尔帕夏（X0745）。培拉特之库尔特·艾哈迈德帕夏因讨伐布沙蒂家族之功受封其地（1774年），继之者为其盟友易卜拉欣帕夏，'
         '而非其家族，至阿里取培拉特（1809年）。奥斯曼·帕兹万奥卢以叛乱者、1799年起以获赦之帕夏据维丁至其卒（1807年）。皆未通过家族继承之检验（I5 V1）。'),
        ('Beys of the Mani (1776–1821)', '马尼诸贝伊（1776—1821年）', 1776, 1821, '', '', 'i5_v1', OTT, SA,
         'Tested (S280, screening C100): after the Orlov revolt the Kapudan Pasha appointed beys of the Mani from the leading Maniot families (Tzanetos Koutifaris to '
         'Petros Mavromichalis), who paid a tribute through the Ottoman admiral and could be removed by him; the clans kept their own arms and feuds (I5 V1). The '
         'Mani joined the Greek revolution in 1821 (P00970).',
         '已检验（S280，筛选C100）：奥尔洛夫起事后，奥斯曼海军大元帅自马尼诸望族中任命马尼贝伊（自察内托斯·库蒂法里斯至彼得罗斯·马夫罗米哈利斯），经奥斯曼海军将领纳贡，可为其罢免；'
         '诸氏族自有武装与仇杀（I5 V1）。马尼于1821年加入希腊革命（P00970）。'),
        ('Souli (c. 1660–1803)', '苏利（约1660—1803年）', 1660, 1803, CI, '', 'non_polity', OTT, SA,
         'Tested (S280, screening C100): a confederation of Christian Albanian clans in the mountains of Thesprotia, led by its kapetanios and the clan council, that '
         'paid no tax and fought Ali Pasha until the capitulation of December 1803; a community of clans without a ruler, government or territory beyond a dozen villages '
         '(not a polity).',
         '已检验（S280，筛选C100）：特斯普罗蒂亚山区信基督教之阿尔巴尼亚氏族联盟，由其队长与氏族会议领导，不纳税，与阿里帕夏作战至1803年12月投降；为无统治者、无政府、'
         '领土不过十余村之氏族共同体（非政权）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. relations
for args, kw in [
        ((RS, OTT, 'split_from'), dict(start='1804', certainty=C, source=SS, note_en='The First Serbian Uprising in the sanjak of Smederevo', note_zh='斯梅代雷沃桑贾克之第一次塞尔维亚起义')),
        ((RS, OTT, 'merged_into'), dict(start='1813', certainty=C, source=SS, note_en='The Ottoman reconquest of 1813', note_zh='1813年奥斯曼再征服')),
        ((SR, RS, 'restoration_of'), dict(certainty=PR, source=SS, note_en='The Second Uprising restored a Serbian state under Miloš Obrenović after two years of Ottoman rule '
                                          '(D1 a: a new polity, §3.3 (1))', note_zh='奥斯曼统治两年后第二次起义在米洛什·奥布雷诺维奇下重建塞尔维亚国家（D1 a：新政体，§3.3（1））')),
        ((SR, OTT, 'vassal_of'), dict(start='1817', end='1878', certainty=C, source=SS, note_en='Ottoman suzerainty, with garrisons in the fortresses to 1867, until independence at '
                                       'Berlin', note_zh='奥斯曼宗主权，要塞驻军至1867年，至柏林会议独立')),
        ((MN, SR, 'merged_into'), dict(certainty=C, source=SM, note_en='The Podgorica Assembly proclaimed union with Serbia (26 November 1918), after the occupation gap', note_zh='占领中断后'
                                       '波德戈里察议会宣布与塞尔维亚合并（1918年11月26日）')),
        ((SC, OTT, 'split_from'), dict(start='1757', certainty=PR, source=SA, note_en='Mehmed Bushati made the sanjak of Scutari his own pashalik', note_zh='穆罕默德·布沙蒂将斯库台桑贾克变为其帕夏辖区')),
        ((SC, OTT, 'merged_into'), dict(start='1831', certainty=C, source=SA, note_en='Mustafa Bushati surrendered at Rozafa; Ottoman walis returned', note_zh='穆斯塔法·布沙蒂于罗扎法投降；奥斯曼总督复任'))]:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (RS, 'Serbs', 'part', 'Q16086793', 'Snapshot 1805–1813 (42.9 thousand km²); the same name is drawn for the principality 1815–1915', '快照1805—1813年（4.29万平方公里）；同名绘公国1815—1915年'),
        (SR, 'Serbs', 'part', 'Q241748', 'Snapshots 1815–1879 and 1885–1915 (41.2 to 90.9 thousand km²); the 1805–1813 snapshot is Revolutionary Serbia', '快照1815—1879年与1885—1915年'
         '（4.12万至9.09万平方公里）；1805—1813年之快照属革命塞尔维亚'),
        (SR, 'Kingdom of Serbia', 'part', 'Q241748', 'Snapshot 1880–1884 (49.7 thousand km²) under the medieval kingdom\'s name; date_check', '以中世纪王国之名所绘之快照1880—1884年'
         '（4.97万平方公里）；date_check'),
        (SR, 'Serbia', 'part', 'Q241748', 'Snapshot 1918 (18.5 thousand km², the liberated part); date_check', '快照1918年（1.85万平方公里，已光复部分）；date_check'),
        (MN, 'Montenegro', 'part', 'Q779011', 'Snapshots 1853–1915 (6.0 to 17.0 thousand km²); the same name is drawn for the present republic from 2006', '快照1853—1915年'
         '（0.60万至1.70万平方公里）；同名绘2006年起之现今共和国'),
        (YU, 'Yugoslavia', 'part', 'Q191077', 'Snapshots 1919–1940 (244.3 to 246.2 thousand km²); the 1945 snapshot belongs to the Democratic Federal Yugoslavia (B25)',
         '快照1919—1940年（24.43万至24.62万平方公里）；1945年快照属民主联邦南斯拉夫（B25）'),
        (NDH, 'Independent State of Croatia', 'part', 'Q153128', 'Snapshots 1941–1944 (96.2 and 78.7 thousand km²); the polity counts from 1943 (R6 b)', '快照1941—1944年'
         '（9.62万与7.87万平方公里）；政体自1943年起算（R6 b）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: S279 Greece (the nineteenth-century kingdom), S273 Portugal, the G06 Ottoman provinces (Mamluk Iraq, Zahir al-Umar).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
LT = g('D', 'Behind the region\'s techniques.', '落后于本区域技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
PAST = g('D', 'Pastoral and subsistence farming.', '畜牧与自给农业。')
RT = {
  RS: [CC(g('D', 'War-torn livestock and grain farming.', '饱受战火之畜牧与谷物农业。'), g('B', 'Beat Ottoman armies at Ivankovac and Mišar.', '于伊万科瓦茨与米沙尔击败奥斯曼军。'),
          g('C', 'Dositej Obradović and the Great School (1808).', '多西泰·奥布拉多维奇与大学堂（1808年）。'), NT, g('C', 'A council and assemblies under a warlord.', '军事领袖下之委员会与会议。'),
          g('D', 'War, flight and reprisals.', '战争、逃亡与报复。'))],
  MB: [CC(PAST, g('C', 'Tribal levies against Ottoman punitive raids.', '部落兵对抗奥斯曼讨伐。'), g('D', 'A monastery and little else.', '一座修道院而外无他。'), LT,
          g('D', 'A bishop over feuding tribes.', '统驭相争部落之主教。'), g('D', 'Blood feuds and raids.', '血仇与劫掠。')),
       CC(PAST, g('C', 'Tribal levies; Ottoman invasion of 1768.', '部落兵；1768年奥斯曼入侵。'), g('D', 'Little output.', '产出甚少。'), LT,
          g('D', 'Divided rule and an impostor tsar.', '分治与冒名沙皇。'), g('D', 'Blood feuds and poverty.', '血仇与贫困。')),
       CC(PAST, g('B', 'Destroyed Kara Mahmud\'s army; fought the French.', '歼灭卡拉·马哈茂德之军；与法军作战。'), g('C', 'Petar I\'s code of 1798.', '彼得一世1798年法典。'), LT,
          g('C', 'A first legal code over the tribes.', '统辖诸部落之首部法典。'), g('D', 'Feuds curbed only slowly.', '血仇遏制缓慢。')),
       CC(PAST, g('C', 'A guard and tribal levies.', '卫队与部落兵。'), g('B', 'Njegoš\'s The Mountain Wreath.', '涅戈什之《山地花环》。'), LT,
          g('C', 'A Senate, taxes and the end of dual rule.', '元老院、赋税与终结二元统治。'), g('D', 'Poverty and emigration.', '贫困与外移。'))],
  SR: [CC(g('D', 'Pig and cattle exports from a peasant land.', '农民国度之猪牛出口。'), g('C', 'A small militia under Miloš.', '米洛什麾下之小规模民兵。'),
          g('C', 'Vuk Karadžić\'s language reform begins.', '武克·卡拉季奇语言改革肇始。'), LT, g('C', 'Personal rule by a prince.', '亲王之个人统治。'), g('C', 'Feudal dues abolished (1833).', '废除封建义务（1833年）。')),
       CC(g('C', 'Peasant farming and pig exports.', '农民经济与猪出口。'), g('C', 'A small standing army.', '小规模常备军。'), g('C', 'Lyceum and national institutions founded.', '创立学园与民族机构。'), LT,
          g('C', 'An oligarchic council over the prince.', '凌驾亲王之寡头委员会。'), ORD),
       CC(g('C', 'Peasant farming; the first railways planned.', '农民经济；规划首批铁路。'), g('C', 'A national army; mixed war record.', '国民军；战绩参差。'),
          g('C', 'Vuk\'s orthography adopted (1868).', '采用武克正字法（1868年）。'), NT, g('C', 'Princely rule with the constitution of 1869.', '1869年宪法下之亲王统治。'), ORD),
       CC(g('C', 'Railways and debt to foreign banks.', '铁路与外债。'), g('D', 'Defeated by Bulgaria at Slivnitsa (1885).', '于斯利夫尼察败于保加利亚（1885年）。'),
          g('C', 'Realist literature and the Royal Academy.', '现实主义文学与皇家科学院。'), NT, g('D', 'Royal coups and suspended constitutions.', '王室政变与中止宪法。'), ORD),
       CC(g('C', 'Customs War and new markets.', '关税战与新市场。'), g('B', 'Won both Balkan Wars; held off Austria in 1914.', '赢得两次巴尔干战争；1914年抵挡奥匈。'),
          g('B', 'Cvijić, Nušić and Skerlić.', '茨维伊奇、努希奇与斯凯尔利奇。'), NT, g('B', 'Parliamentary rule under the 1903 constitution.', '1903年宪法下之议会政治。'),
          g('D', 'War losses of a quarter of the people.', '战争损失四分之一人口。'))],
  MN: [CC(PAST, g('B', 'Beat the Ottomans at Grahovac and in 1876–1878.', '于格拉霍瓦茨及1876—1878年击败奥斯曼。'), OC, LT, g('C', 'Princely rule; Danilo\'s code.', '亲王统治；达尼洛法典。'),
          g('D', 'Poverty, feuds and war.', '贫困、血仇与战争。')),
       CC(g('D', 'Farming and remittances.', '农业与侨汇。'), g('C', 'A militia army.', '民兵军队。'), g('C', 'Bogišić\'s property code (1888).', '博吉希奇之财产法典（1888年）。'), LT,
          g('C', 'Autocratic but stable princely rule.', '专制而稳定之亲王统治。'), g('C', 'Schools and emigration.', '学校与外移。')),
       CC(g('D', 'Farming and remittances.', '农业与侨汇。'), g('C', 'Took land in 1912–1913; capitulated in 1916.', '1912—1913年得地；1916年投降。'), OC, LT,
          g('C', 'A limited constitutional monarchy.', '有限之立宪君主制。'), g('D', 'War and emigration.', '战争与外移。'))],
  YU: [CC(g('C', 'Land reform and agrarian recovery.', '土地改革与农业复苏。'), g('C', 'A large conscript army.', '大规模征兵军队。'), g('B', 'Andrić, Krleža and Meštrović.', '安德里奇、克尔莱扎与梅什特罗维奇。'), NT,
          g('D', 'Centralism and the shooting in parliament.', '集权与议会枪击案。'), g('C', 'National tensions; peasant poverty.', '民族矛盾；农民贫困。')),
       CC(g('D', 'The Depression hit farm exports.', '大萧条打击农产出口。'), g('C', 'A large conscript army.', '大规模征兵军队。'), g('B', 'Andrić, Krleža and Meštrović.', '安德里奇、克尔莱扎与梅什特罗维奇。'), NT,
          g('D', 'A royal dictatorship.', '国王独裁。'), g('C', 'Repression of national movements.', '压制民族运动。')),
       CC(g('C', 'Recovery through German trade.', '依赖对德贸易之复苏。'), g('D', 'Collapsed in eleven days (1941).', '十一日内崩溃（1941年）。'), g('B', 'Andrić, Krleža and Meštrović.', '安德里奇、克尔莱扎与梅什特罗维奇。'), NT,
          g('C', 'A regency and the 1939 Agreement.', '摄政与1939年协定。'), g('C', 'Peasant poverty; Croatian autonomy.', '农民贫困；克罗地亚自治。'))],
  SC: [CC(g('C', 'Shkodër\'s crafts and Adriatic trade.', '斯库台之手工业与亚得里亚海贸易。'), g('B', 'Beat Ottoman expeditions and Venetians.', '击败奥斯曼讨伐军与威尼斯人。'), OC, LT,
          g('C', 'Household rule through tribal alliances.', '借部落联盟之家族统治。'), g('D', 'Raids and feuds.', '劫掠与血仇。')),
       CC(g('C', 'Shkodër\'s crafts and Adriatic trade.', '斯库台之手工业与亚得里亚海贸易。'), g('D', 'Lost three battles; besieged at Rozafa.', '三战皆败；被围于罗扎法。'),
          g('C', 'The Bushati mosques and library.', '布沙蒂清真寺与图书馆。'), LT, g('C', 'Household rule, then revolt.', '家族统治，继而叛乱。'), g('D', 'Raids and feuds.', '劫掠与血仇。'))],
  NDH: [CC(g('D', 'War economy and inflation.', '战时经济与通胀。'), g('D', 'Domobrani and Ustaša militias losing to the Partisans.', '败于游击队之国民卫队与乌斯塔沙民兵。'), OC, NT,
           g('D', 'Ustaša terror under German supervision.', '德国监督下之乌斯塔沙恐怖。'), g('D', 'Genocide of Serbs, Jews and Roma.', '对塞尔维亚人、犹太人与罗姆人之种族灭绝。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. Wikidata requests for the adds without QIDs (none); nominal years asserted (V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', AD[0], '…', AD[-1], '| records', XS)
