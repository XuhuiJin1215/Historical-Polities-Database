"""S325 — S3-G15-B3: the Horn after 1550. The Emirate of Harar (P00840), the Imamate of Aussa (P00808), the Sultanate of Aussa (P00876),
Ennarea (P00722), the Kingdom of Kaffa (P00680), the Kingdom of Wolaita (P00595) and the Kingdom of Jimma (P00880) re-phased and their ruler lists
checked; the tests of S322 C025, C044, C045, C057 and C058 and the notes of X1416 (Hadiya's later garads) and X1418 (the Dankali kings after 1620):
the Gibe kingdoms of Limmu-Ennarea, Gomma, Gumma and Gera, the Omotic kingdoms of Konta and Dawro and the Leqa state of Neqemte pass and are added
(W12); the other Omotic kingdoms, Leqa Qellem and the Afar sultanates of the Gulf of Tadjoura deferred; Hadiya's later garads, the Dankali kings
after 1620 and the Dizi chiefdoms recorded; Egyptian Massawa (after A0740) and Egyptian Harar as administrations (W10). Standards v1.62.
Every ruler row checked against the English Wikipedia (the polity articles and their tables, named in the sources below) and an independent list:
WorldStatesmen "Ethiopian Border States" and "Djibouti" and rulers.org "Ethiopian border states" (B. Schemmel), read 2026-11-30. Where the only
dated list is one of these, or the two disagree, the row stays at probable or below (standards §10). No Cliopatria layer covers any polity of this
batch (v0.21 searched: Adal, the Khedivate of Egypt and the Ethiopian layers only).
PROPOSED 2026-11-30 (S325). Report notes/sessions/2026-11-30-S325-G15-B3.md. Templates: changes/S324_G15_B2.py, changes/S323_G15_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of the Sultanate of Aussa: 'a' 1896, when Welde Giyorgis Aboye defeated Sultan Mahammad Hanfadhe at Arraddó and Aussa became a
     tributary under Menelik's indirect rule (I2 T1 in practice: no war or treaty of its own after it, as Jimma 1884 and the Gibe kingdoms);
     nominal end 1975; three later rows deleted | 'b' 1936 (the Italian occupation), as now.
  D2 The start of the Kingdom of Kaffa: 'a' c. 1675, Galli Ginocho, the first king with deeds in the tradition and the first of both independent
     lists (S49 rule 2, as Wolaita); traditional (nominal) start c. 1390 (Minjo); eight rows of the genealogy before him deleted | 'b' c. 1390, as now.
  D3 The end of the Imamate of Aussa: 'a' 1734, as now (the imams of Gara continued: Imam Salman's soldiers fought the Mudaito in 1725) |
     'b' 1672 (Umar Din, the last imam of the enwiki table; "destroyed by the Mudaito Afars and Harlas").
  D4 The Omotic kingdoms: 'a' Konta (c. 1800–1889) and Dawro (c. 1775–1889) added; Garo (Bosha), Sheka, Yamma (Janjero), Gimirra, Amarro, Kambata
     and the Gamo kingdoms deferred to the Stage 3 close (no dated succession beyond WorldStatesmen's reconstructed steps) | 'b' Garo and Sheka
     added from WorldStatesmen's lists as well.
  D5 The Afar sultanates of the Gulf of Tadjoura: 'a' Tadjoura, Gobaad and Rahayta deferred to B9 (with French Somaliland and Italian Eritrea) |
     'b' Tadjoura added now (c. 1800–1884).
  D6 The other tests: 'a' Limmu-Ennarea, Gomma, Gumma, Gera and Leqa Neqemte added; Leqa Qellem deferred; Hadiya's later garads `i4`; the Dankali
     kings after 1620 `i5_v1`; the Dizi chiefdoms `i4` | 'b' Leqa Neqemte recorded `i4` (its founder known from tradition only).
Run from the repo root:  python changes/S325_G15_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S325')
DATE = '2026-11-30'
W = 'enwiki'
HAR, IMA, AUS, ENN, KAF, WOL, JIM = 'P00840', 'P00808', 'P00876', 'P00722', 'P00680', 'P00595', 'P00880'
ETH, SHK, EGY, UK, OTT = 'P00602', 'P02344', 'P00924', 'P00859', 'P00621'
TAG = ('S3-G15-B3 (S325): ', 'S3-G15-B3（S325）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA, CE, YR = 'circa', 'floruit', 'unknown', 'exact', 'century', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    HRW=('enwiki_harar_g15b3', 'English Wikipedia, "Emirate of Harar" (its tables of emirs and Egyptian governors), "Egyptian invasion of Harar", '
         '"Battle of Chelenqo", "Hewett Treaty" (read through the API in the built-in browser, S325)', 'https://en.wikipedia.org/wiki/Emirate_of_Harar',
         'Emirate founded in 1647 when the Harari refused Imam Umar Din of Aussa and Ali ibn Daud took the throne after Emir Ahmed (ten days); emirs Ali '
         'ibn Daud 1647–1662, Hashim 1662–1671, Abdullah 1671–1700, Talha 1700–1721, Abubakar 1721–1732, Khalaf 1732–1733, Hamid 1733–1747, Yusuf '
         '1747–1755, Ahmed 1755–1782, Mahamed ibn Yusuf 1782–1783, Abdalshakur 1783–1794, Ahmed ibn Mahamed 1794–1821, Abdalrahman 1821–1825, '
         'Abdulkarim 1825–1834, Abubakar ibn Abdalmanan 1834–1852, Ahmed ibn Abubakar 1852–1856, Mahamed ibn Ali Abdalshakur 1856–1875, Abdullah ibn '
         'Mahamed 1884–1887; Egypt seized Harar on 11 October 1875 and the emir ceded his powers to Muhammad Rauf Pasha; Egyptian governors 1875–1884; '
         'British withdrawal under the Hewett agreement (1884) leaving the late emir\'s son; ended by Shewa after Chelenqo (January 1887).'),
    AUW=('enwiki_aussa_g15b3', 'English Wikipedia, "Imamate of Aussa" (its tables of imams and wazirs of Harar), "Sultanate of Aussa" (its list of '
         'sultans), "Mudaito dynasty", "Welde Giyorgis Aboye" (built-in browser, S325)', 'https://en.wikipedia.org/wiki/Sultanate_of_Aussa',
         'Imams: Muhammad Gasa 1577–1583, Muhammad Gasa II 1584–1589, Sabr ad-Din Adam 1589–1613, Sadiq 1613–1632, Malaq Adam 1632–1646, Ahmed Abram '
         '1646–1647, Umar Din 1647–1672 ("his Imamate was destroyed by the Mudaito Afars and Harlas"); the Mudaito and Harla invaded Aussa on 26 '
         'September 1725 and defeated Imam Salman\'s soldiers; "by 1734 Kedafo prevailed"; Salman "reputed to be the last imam of Gara". Sultans: '
         'Kadafo 1734–1749, Mahammad 1749–1779, Aydahis 1779–1801, Aydahis ibn Mahammad 1801–1832, Hanfadhe 1832–1862 (victory at Darma, 1834), '
         'Mahammad Illalta 1862–1902 (killed Munzinger, 1875; Italian treaty of 6 December 1889); defeated by Welde Giyorgis at Arraddó (January 1896), '
         'after which Aussa was a tributary under Menelik\'s indirect rule; occupied by Italy (1 April 1936).'),
    ENW=('enwiki_ennarea_g15b3', 'English Wikipedia, "Ennarea" (its tables of the Hinnare-tatos, after Lange 1982), "Kingdom of Limmu-Ennarea" '
         '(built-in browser, S325)', 'https://en.wikipedia.org/wiki/Ennarea',
         'Independent of Damot from the 14th century, a tributary of the empire (gold, slaves) from Yeshaq I; Kaba Siyon c. 1450–1530, Shipinihi mid-16th '
         'century, La\'Ashohni c. 1570–1580, Badancho c. 1580–1603 (converted), Benero c. 1605–1619, Sysgayo c. 1619–1630, Emana Krestos c. 1630–1640, '
         'Gumicho c. 1640–1645, Techotchi, Gamma Kegotchi, Gah Nechotchi (mid-17th century), Gawo Serotchi (late 17th), Tumi Takotchi, Tumi Goetchi and '
         'Shisafotchi (early 18th); the Oromo took Ennarea in 1588 and overran it c. 1710; Iyasu I found two rival claimants in 1704; the council '
         '(Mikretcho) chose the king; seats at Yadare and Gowi.'),
    KFW=('enwiki_kaffa_g15b3', 'English Wikipedia, "Kingdom of Kaffa", "Gaki Sherocho" (built-in browser, S325)', 'https://en.wikipedia.org/wiki/Kingdom_of_Kaffa',
         'Founded c. 1390 by Minjo, who in oral tradition ousted the Mato dynasty ("no one remembers the name of a single one"); capitals Bonga and '
         'Anderaccha; Gali Ginocho (1675–1710) began the expansion; Shagi Sherocho (1775–1795) brought Welayta and Konta under Kaffa; Hoti Gaocho '
         '(1798–1821) at the maximum; Gaki Sherocho (6 April 1890 – 10 September 1897) defeated two invasions (1890, 1893) and was captured in 1897.'),
    WLW=('enwiki_wolaita_g15b3', 'English Wikipedia, "Kingdom of Wolaita", "Wolayta people", "Tona Gaga" (built-in browser, S325)',
         'https://en.wikipedia.org/wiki/Kingdom_of_Wolaita',
         'The Wolaita Malla dynasty replaced by the Tigre Malla during the Oromo expansion; king Gazenja won victories over the Oromo in the 17th century; '
         'a tributary of Kaffa by 1830; Tona Gaga succeeded his grandfather in 1890, refused tribute to Shewa and was captured in 1894 and made governor.'),
    JMW=('enwiki_gibe_g15b3', 'English Wikipedia, "Kingdom of Jimma", "Abba Jifar I", "Abba Jifar II", "Gibe region", "Kingdom of Limmu-Ennarea", '
         '"Kingdom of Gomma", "Kingdom of Gumma", "Kingdom of Gera", "Kingdom of Garo", "Kingdom of Yamma", "Battle of Embabo" (built-in browser, S325)',
         'https://en.wikipedia.org/wiki/Gibe_region',
         'Founders after Mohammed Hassen: Abba Gomol (Bofo) of Limmu-Ennarea 1800–1825, Oncho Jilcha of Gumma 1810–1830, Abba Manno of Gomma 1820–1840, '
         'Abba Jifar I of Jimma 1830–1855, Tulu Gunji of Gera c. 1835; Abba Bagibo of Limmu-Ennarea from 1825 (d. 1861); the war of Jimma and Limmu over '
         'Badi-Folla (1839–1847); Limmu secured for Shewa by Ras Gobana after Embabo (1882); Jimma submitted and paid tribute (1882–1884); Gumma\'s '
         '"Muslim League" (1882), conquered in 1885; Gomma conquered in 1886, Gera in 1887; Garo conquered by Abba Gomol of Jimma; Yamma visited 1614, '
         'conquered 1894.'),
    OMW=('enwiki_omotic_g15b3', 'English Wikipedia, "Kingdom of Konta" (its table of kings, after Haberland 1981), "Kambaata people", "Dizi Chiefdoms", '
         '"Dawro people" (built-in browser, S325)', 'https://en.wikipedia.org/wiki/Kingdom_of_Konta',
         'Konta founded c. 1800 by Gobe, who married the sister of the Dawro king Hallälé (c. 1775–1835); kings Gobe c. 1800–1837, Käbe c. 1837–1845/50, '
         'Sigo c. 1845–1875, Hatsyo c. 1875–1889, Sakallo c. 1889–1893 (deposed by Ras Wälda Giyorgis); partition into Konta and Koysha (c. 1837); '
         'Amhara conquest 1889–1893. Dizi: 19 hereditary chiefdoms with no single king. Kambata: Woma kings from the 16th century to the 1890s, the '
         'last, Delbato Degoye, killed by Menelik\'s armies.'),
    LQW=('enwiki_leqa_g15b3', 'English Wikipedia, "Leqa Neqemte", "Hassan Enjamo", "Hadiya (historical region)", "Dankali Sultanate" (built-in browser, S325)',
         'https://en.wikipedia.org/wiki/Leqa_Neqemte',
         'Bakare Godana (c. 1801–1871) set aside the gadaa leader and founded the polity and the market of Nekemte (mid-19th century); his son Moroda '
         '(1844–1888) paid tribute first to Negus Tekle Haymanot of Gojjam and then to Menelik, peacefully accepted Menelik\'s overlordship and conquered '
         'Gimbi and neighbouring lands; Kumsa (Gebre Egziabher) succeeded. Hassan Enjamo, last garad of Qabeena, resisted Shewa 1886–1889. Dankali: '
         'Susenyos crowned and restored Kamil (1620) and fixed his tribute; Murad (1689, 1697): a fief whose ruler left his children as pledges.'),
    MSW=('enwiki_massawa_g15b3', 'English Wikipedia, "Massawa", "Habesh Eyalet", "Tadjoura", "Rahayta" (built-in browser, S325)',
         'https://en.wikipedia.org/wiki/Massawa',
         'In May 1865 Massawa and later much of the African Red Sea coast came under the Khedive of Egypt with Ottoman consent; Munzinger governor; '
         'seized by Italy in February 1885. Tadjoura: seat of the Afar Dardar from the early 19th century, whose "actual authority did not stretch beyond '
         'Lake Assal"; French treaties 1883–1887.'),
    WSB=('ws_ethiopia_states_g15b3', 'WorldStatesmen.org, "Ethiopian Border States" and "Djibouti" (Gobaad, Tadjoura, Rahayta) (built-in browser, S325)',
         'https://www.worldstatesmen.org/Ethiopia_states.html',
         'Independent lists: Harar (emirs 1647–1887 with day dates of death; Egypt 11 October 1875 – 1884; incorporated into Shewa 26 January 1887); '
         'Awsa (Imamate c. 1557 – after 1672; sultans from Kedafu 1734; incorporated into Ethiopia "192."); Kafa (kings from Galli Ginocho 1675; '
         'incorporated 10 September 1897); Walayta (Tegra\'i dynasty c. 1600; Ogato 1759–1782, Amado 1782–1819, Damota 1819–1845, Gobe 1845–1890, Tona '
         'Gaga 1890–1900; incorporated November 1894); Jima, Limu-\'Enarya, Goma, Guma, Gera (horse names, dates of the 19th century); Leqa Naqamte '
         '(Bakare –c. 1871, Moroda 1871–1888/89; incorporated into Shewa 1882); Konta and Dauro (kings in 35-year steps from 1615 and 1645); Bosha, '
         'Sheka, Janjero, Gimirra and Amarro; Tadjoura, Gobaad and Rahayta with French and Italian treaties (1880–1885).'),
    RUL=('rulers_org_ethiopia_g15b3', 'Rulers.org (B. Schemmel), "Ethiopian border states" (built-in browser, S325)', 'https://www.rulers.org/ethstat.html',
         'Independent list: Kafa 1675–1897 (Galli Gaocho 1742–1775, Shagi Sherocho 1775–1795, Beshi Ginocho 1795–1798, Hoti Gaocho 1798–1821, Gaha '
         'Nechocho 1821–1845, Gawi Nechocho 1845–1854, Kaye Sherocho 1854–Nov 1870, Galli Sherocho Nov 1870 – Apr 1890, Gaki Sherocho 6 Apr 1890 – 10 '
         'Sep 1897); Harar emirs from 1671; Awsa sultans (Ijdahis Muhammad 1801–1802, Anfari 1802–1862, Muhammad Anfari 1862–1902); Limu-\'Enarya '
         '(Bofo 1800–1825, Ibsa Abba Bagibo 1825–24 Sep 1861, Abba Bulgu 1861–1883); Leqa Naqamte, Goma, Guma, Gera, Jima, Konta, Dauro, Walayta.'),
    IND=('horn_independent_g15b3', 'Independent extracts (web search, S325): Journal of African History (Cambridge Core) on the Awsa sultanate c. 1944–75; '
         'Encyclopaedia Africana (E. Haberland), "Gaki Sherocho"; African History Extra, "The Oromo kingdom of Jimma (ca. 1830–1932)"; H. S. Lewis, A '
         'Galla Monarchy (1965), as cited', 'https://www.cambridge.org/core/journals/journal-of-african-history',
         'Awsa: "In 1895 Emperor Menelik marched into the lowlands and imposed a tributary relationship, although Awsa retained a considerable degree of '
         'autonomy"; Kaffa: Menelik sent an army in 1881, invaded in March 1897, Gaki Sherocho captured and submitted (October 1897); Gibe: five polities '
         'known to visitors at the turn of the 19th century, Abba Bagibo of Limmu-Enarea 1825–1861, Abba Rebu succeeded Abba Jifar I in 1855.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms
for tid, en, zh, nen, nzh in [
        ('title.moti', 'Moti', '莫蒂', 'King of the Oromo kingdoms of the Gibe and of Leqa (from the title of the gadaa war leader)', '吉贝与莱卡奥罗莫诸王国之国王（源自加达制度之战事首领称号）'),
        ('title.tato', 'Tato', '塔托', 'King of Kaffa and of the Omotic kingdoms of the south-west (Konta, Dawro)', '卡法及西南奥摩诸王国（孔塔、达乌罗）之国王')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m', source=JMW if tid == 'title.moti' else KFW)
PLACES = [('place.saqqa', 'Saqqa', '萨卡', 'Capital of Limmu-Ennarea', '利穆—恩纳雷亚之都', 'Saqqa', '萨卡', 'Saqqa', JMW),
          ('place.agaro', 'Agaro', '阿加罗', 'Capital of the Kingdom of Gomma', '戈马王国之都', 'Agaro', '阿加罗', 'Agaro', JMW),
          ('place.chala', 'Chala', '查拉', 'Capital of the Kingdom of Gera (later Chira); point of Gera woreda for coordinates', '盖拉王国之都（后称奇拉）；坐标取盖拉县',
           'Chira', '奇拉', '~Gera (woreda)', JMW),
          ('place.nekemte', 'Nekemte', '内凯姆特', 'Seat of Leqa Neqemte, founded as a market by Bakare Godana', '莱卡内凯姆特之驻地，巴卡雷·戈达纳立为市集', 'Nekemte', '内凯姆特', 'Nekemte', LQW)]
for pid_, en, zh, nen, nzh, men, mzh, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='ETH')
    d.request_wikidata('places', pid_, wiki)

SRC = {HAR: X2(W, HRW, WSB, RUL), IMA: X2(W, AUW), AUS: X2(W, AUW, WSB, RUL, IND), ENN: X2(W, ENW, WSB, RUL), KAF: X2(W, KFW, WSB, RUL, IND),
       WOL: X2(W, WLW, WSB, RUL), JIM: X2(W, JMW, WSB, RUL, IND)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [HAR, IMA, AUS, ENN, KAF, WOL, JIM]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polities (W12): the Gibe kingdoms (C057), Konta and Dawro (C025, D4 a), Leqa Neqemte (C058, D6 a)
def NEW(fields, s, e, sp, ep, cert, src, nen, nzh, ph, reason):
    return d.add_polity(fields={**dict(region_id='reg.east_africa', present_day_codes='ETH', evidence_tier='A'), **fields},
                        spans=[dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)],
                        phases=[ph], ratings={}, source=src, reason_en=reason)
GBSRC = X2(W, JMW, WSB, RUL, IND)
LIM = NEW(dict(name_en='Kingdom of Limmu-Ennarea', name_zh='利穆—恩纳雷亚王国', founder_en='Bofo', founder_zh='博福', enwiki='Kingdom of Limmu-Ennarea', wikidata='Q48723590'),
          1800, 1882, CA, XA, PB, GBSRC,
          'The first of the Oromo kingdoms of the Gibe, tested under S322 C057 and added (D6 a). The war leader Bofo, son of Boku, came to dominate the '
          'Limmu Oromo between 1800 and 1802 (Mohammed Hassen) and married into a line claiming descent from the old kings of Ennarea, whence the '
          'royal style supera; Islam became the state religion under his son Abba Bagibo (1825–1861), who drew the Kaffa trade to Saqqa and fought '
          'Jimma over Badi-Folla (1839–1847). Not a continuation of Ennarea (P00722), which the Oromo overran c. 1710: about 90 years lie between them. '
          'Ends when Ras Gobana secured it for Shewa after the Battle of Embabo (June 1882) "without a single blow being struck" (the Jimma reading: '
          'tribute and no war of its own, I2); re-conquered by Wolde Giyorgis after the revolt of the mid-1880s. Nominal end: 1891 (the last king, '
          'Abba Gomol, deposed; WorldStatesmen). Evidence tier A (I4 v1.24): first contemporary record 1841 (Beke on its Muslim king), within the '
          'first half (midpoint 1841).',
          '吉贝奥罗莫诸王国之首，依S322 C057检验而增补（D6 a）。战事首领博库之子博福于1800—1802年间（穆罕默德·哈森）统御利穆奥罗莫人，与自称恩纳雷亚旧王后裔之家族联姻，'
          '故王号为苏佩拉；其子阿巴·巴吉博（1825—1861年）时伊斯兰教为国教，吸引卡法贸易至萨卡，并与吉马争夺巴迪—福拉（1839—1847年）。非恩纳雷亚（P00722）之延续：'
          '后者约1710年为奥罗莫人所灭，两者相隔约90年。1882年6月恩巴博之战后拉斯戈巴纳“兵不血刃”为舍瓦取之而止（依吉马之判读：纳贡而无自主战事，I2）；19世纪80年代中叛乱后'
          '为沃尔德·吉约尔吉斯再度征服。名义终止：1891年（末王阿巴·戈莫尔被废；WorldStatesmen）。证据等级A（I4 v1.24）：最早同时代记载为1841年（贝克记其穆斯林国王），在前半期内（中点1841年）。',
          P(1800, 1882, 'Kings of Limmu-Ennarea', '利穆—恩纳雷亚诸王',
            'From Bofo\'s rise (c. 1800): the kingdom of the supera at Saqqa, Abba Bagibo\'s trade policy and Islam, the war with Jimma over Badi-Folla, '
            'the plague of the late 1840s, the decline under Abba Bulgu, until Shewa secured it after Embabo (1882).',
            '自博福崛起（约1800年）起：萨卡之苏佩拉王国，阿巴·巴吉博之贸易政策与伊斯兰化，与吉马争夺巴迪—福拉之战，19世纪40年代末之瘟疫，阿巴·布尔古时之衰落，'
            '至恩巴博之战后舍瓦取之（1882年）止。'),
          'S322 C057 tested and added (D6 a): the Kingdom of Limmu-Ennarea, c. 1800–1882')
GOM = NEW(dict(name_en='Kingdom of Gomma', name_zh='戈马王国', founder_en='Abba Boke', founder_zh='阿巴·博凯', enwiki='Kingdom of Gomma', wikidata='Q501684'),
          1800, 1886, CA, XA, PB, GBSRC,
          'An Oromo kingdom of the Gibe with its capital at Agaro, tested under S322 C057 and added (D6 a). Abba Boke gained control of all Gomma except '
          'Qattu (Mohammed Hassen counts him the first king; Beckingham and Huntingford his son); Abba Manno (c. 1820–1840) annexed Qattu and patronised '
          'Islam, so that by 1841 "in Goma the Moslem faith is universal" (Harris). A member of Gumma\'s Muslim League (1882). Ends when Beshah Aboye '
          'conquered it for Menelik (1886). "The written information on the early history of Gomma is limited, and confused" (Hassen): start and the '
          'later reigns are approximate. Evidence tier A (I4 v1.24): first contemporary record 1841 (Harris), within the first half (midpoint 1843).',
          '吉贝之奥罗莫王国，都阿加罗，依S322 C057检验而增补（D6 a）。阿巴·博凯控制除卡图外之全部戈马（穆罕默德·哈森以之为首王；贝金厄姆与亨廷福德则以其子为首王）；'
          '阿巴·曼诺（约1820—1840年）并卡图，扶持伊斯兰教，至1841年“戈马全境奉伊斯兰教”（哈里斯）。为古马之穆斯林同盟成员（1882年）。1886年为贝沙·阿布耶替孟尼利克征服而止。'
          '“戈马早期历史之文字资料有限且混乱”（哈森）：起始与后期在位年代皆为约数。证据等级A（I4 v1.24）：最早同时代记载为1841年（哈里斯），在前半期内（中点1843年）。',
          P(1800, 1886, 'Kings of Gomma', '戈马诸王',
            'From Abba Boke\'s rise (c. 1800): the conquest of Qattu, the first Gibe kingdom wholly Muslim, the farming country of the Agaro valley, the '
            'Muslim League of 1882, until Beshah Aboye conquered it (1886).',
            '自阿巴·博凯崛起（约1800年）起：并卡图，吉贝诸国中首个全境奉伊斯兰教者，阿加罗谷地之农耕，1882年之穆斯林同盟，至贝沙·阿布耶征服之（1886年）止。'),
          'S322 C057 tested and added (D6 a): the Kingdom of Gomma, c. 1800–1886')
GUM = NEW(dict(name_en='Kingdom of Gumma', name_zh='古马王国', founder_en='Jilcha', founder_zh='吉尔恰', enwiki='Kingdom of Gumma', wikidata='Q1778868'),
          1800, 1885, CA, XA, PB, GBSRC,
          'An Oromo kingdom of the Gibe west of the Didessa bend, tested under S322 C057 and added (D6 a). Its dynasty traced itself to a man called Adam '
          'who helped depose the last king of an earlier line (c. 1770; Hassen: "invented so as to Islamize the original founder"); Jilcha and his son '
          'Oncho (1810–1830, the founder in Hassen\'s count) built the kingdom; Jawe converted to Islam. In 1882 Abba Jobir formed the "Muslim League" with '
          'Limmu-Ennarea, Gomma and Jimma, fought the Macha Oromo and sacked Jimma\'s capital. Ends with Menelik\'s conquest (1885); Firisa\'s jihad '
          '(1899–1902) was a revolt, not a restoration. Evidence tier A (I4 v1.24): first contemporary record 1841 (Harris and Beke on the Gibe '
          'kingdoms), within the first half (midpoint 1842).',
          '迪德萨河弯以西之吉贝奥罗莫王国，依S322 C057检验而增补（D6 a）。其王朝自溯于一名叫亚当之人，曾助废前朝末王（约1770年；哈森：“为使开国者伊斯兰化而编造”）；'
          '吉尔恰及其子翁乔（1810—1830年，哈森以之为开国者）建国；贾韦改宗伊斯兰教。1882年阿巴·乔比尔与利穆—恩纳雷亚、戈马及吉马结成“穆斯林同盟”，与马查奥罗莫人交战，'
          '并劫掠吉马之都。1885年为孟尼利克征服而止；菲里萨之圣战（1899—1902年）为叛乱而非复国。证据等级A（I4 v1.24）：最早同时代记载为1841年（哈里斯与贝克记吉贝诸王国），'
          '在前半期内（中点1842年）。',
          P(1800, 1885, 'Kings of Gumma', '古马诸王',
            'From Jilcha (c. 1800): Oncho\'s kingdom on the plateau west of the Didessa, wars with the Arjo and Nonno, Jawe\'s conversion, Abba Dula and '
            'Abba Jobir\'s Muslim League (1882), until Menelik\'s conquest (1885).',
            '自吉尔恰（约1800年）起：翁乔于迪德萨河以西高原之王国，与阿尔乔及农诺之战，贾韦改宗，阿巴·杜拉与阿巴·乔比尔之穆斯林同盟（1882年），至孟尼利克征服（1885年）止。'),
          'S322 C057 tested and added (D6 a): the Kingdom of Gumma, c. 1800–1885')
GER = NEW(dict(name_en='Kingdom of Gera', name_zh='盖拉王国', founder_en='Gunji', founder_zh='贡吉', enwiki='Kingdom of Gera', wikidata='Q500965'),
          1800, 1887, CA, XA, DP, GBSRC,
          'An Oromo kingdom of the Gibe north of the Gojeb, with its capital at Chala, tested under S322 C057 and added (D6 a). Founded by Gunji, "a '
          'successful war leader who made himself king"; his son Tulu Gunji was killed by Oncho of Gumma; a new line under Abba Baso, deposed by his '
          'brother Abba Rago (1838); greatest prosperity under the Muslim Abba Magal (1848–), whose widow Genne Fa ruled as regent for their son until '
          'Dejazmach Besha Abua conquered Gera (1887). The start is disputed: c. 1800 in WorldStatesmen and rulers.org (Gunji, then Tulu Gunji to the '
          '1820s), c. 1835 in Hassen, which the reign of Oncho (1810–1830) contradicts. Evidence tier A (I4 v1.24): first contemporary record 1841 '
          '(Harris and Beke on the Gibe kingdoms), within the first half (midpoint 1843).',
          '戈杰布河以北之吉贝奥罗莫王国，都查拉，依S322 C057检验而增补（D6 a）。贡吉所建，“一位自立为王之得胜战事首领”；其子图卢·贡吉为古马之翁乔所杀；阿巴·巴索另立新系，'
          '为其弟阿巴·拉戈所废（1838年）；穆斯林阿巴·马加勒（1848年起）时最盛，其遗孀根内·法为其子摄政，至德贾兹马奇贝沙·阿布阿征服盖拉（1887年）。起始存疑：WorldStatesmen与'
          'rulers.org作约1800年（贡吉，继以图卢·贡吉至19世纪20年代），哈森作约1835年，而与翁乔之在位（1810—1830年）相抵。证据等级A（I4 v1.24）：最早同时代记载为1841年'
          '（哈里斯与贝克记吉贝诸王国），在前半期内（中点1843年）。',
          P(1800, 1887, 'Kings of Gera', '盖拉诸王',
            'From Gunji (c. 1800): the honey country of Mount Ijersa, the killing of Tulu Gunji by Gumma, Abba Baso and Abba Rago, Abba Magal\'s conversion '
            'and prosperity, Genne Fa\'s regency, until Besha Abua\'s conquest (1887).',
            '自贡吉（约1800年）起：伊杰尔萨山之蜂蜜之乡，图卢·贡吉为古马所杀，阿巴·巴索与阿巴·拉戈，阿巴·马加勒改宗与兴盛，根内·法摄政，至贝沙·阿布阿征服（1887年）止。'),
          'S322 C057 tested and added (D6 a): the Kingdom of Gera, c. 1800–1887')
OMSRC = X2(W, OMW, WSB, RUL)
KON = NEW(dict(name_en='Kingdom of Konta', name_zh='孔塔王国', founder_en='Gobe', founder_zh='戈贝', enwiki='Kingdom of Konta', wikidata='Q140570521'),
          1800, 1889, CA, XA, PB, OMSRC,
          'An Omotic kingdom between Kaffa and Dawro, tested under S322 C025 and added (D4 a). Gobe, ninth descendant of Gose of the Gosana\'a dynasty, '
          'crossed the Omo in the late 18th century, conquered the Mé\'en and Čara chiefs and founded a centralised kingdom with districts, royal '
          'estates, tribute and fortified frontiers (Haberland 1981, in enwiki); the date c. 1800 rests on his marriage to the sister of the Dawro king '
          'Hallälé and on d\'Abbadie (1843), who recorded his son\'s recent succession. Divided at his death between Konta and Koysha (c. 1837). Konta '
          'paid tribute to Kaffa under Shagi Sherocho (1775–1795) before Gobe\'s state and was drawn towards Wolaita by Tona Gaga (V1–V3 pass). Ends with '
          'the Amhara conquest (1889; WorldStatesmen and rulers.org: incorporated 1889); its kings reigned under Ethiopia thereafter. WorldStatesmen\'s '
          'list of kings in 35-year steps from 1615 is not entered (Haberland: the southern kingdoms are recent foundations). Evidence tier A (I4 v1.24): '
          'first contemporary record 1843 (d\'Abbadie), within the first half (midpoint 1844).',
          '卡法与达乌罗之间之奥摩王国，依S322 C025检验而增补（D4 a）。戈萨纳王朝始祖戈塞之第九代孙戈贝于18世纪末渡奥莫河，征服梅恩与恰拉诸首领，建立设区、王庄、贡赋与设防边界之'
          '集权王国（哈伯兰1981年，见英文维基）；约1800年之年代据其娶达乌罗王哈莱莱之妹及达巴迪（1843年）记其子新近继位推定。其卒后分为孔塔与科伊沙（约1837年）。戈贝立国前孔塔'
          '于沙吉·谢罗乔（1775—1795年）时向卡法纳贡，后为托纳·加加拉向沃莱塔（V1—V3符合）。1889年阿姆哈拉征服而止（WorldStatesmen与rulers.org：1889年并入）；其后诸王于埃塞俄比亚'
          '治下在位。WorldStatesmen自1615年起以35年为一代之王表不录（哈伯兰：南方诸王国皆晚近所建）。证据等级A（I4 v1.24）：最早同时代记载为1843年（达巴迪），在前半期内（中点1844年）。',
          P(1800, 1889, 'Kings of Konta', '孔塔诸王',
            'From Gobe\'s conquest (c. 1800): the Gosana\'a kingship, districts and fortified frontiers, the partition with Koysha (c. 1837), Sigo\'s reign '
            'and the secession of Ela, until the Amhara conquest (1889).',
            '自戈贝征服（约1800年）起：戈萨纳王权，设区与设防边界，与科伊沙分立（约1837年），西戈之治与埃拉之分离，至阿姆哈拉征服（1889年）止。'),
          'S322 C025 tested and added (D4 a): the Kingdom of Konta, c. 1800–1889')
DAW = NEW(dict(name_en='Kingdom of Dawro', name_zh='达乌罗王国', founder_en='Hallala', founder_zh='哈拉拉', enwiki='', wikidata='', evidence_tier='B'),
          1775, 1889, CA, XA, DP, OMSRC,
          'The Omotic kingdom of Dawro (Kullo to the Amhara) east of Konta, tested under S322 C025 and added (D4 a). Its first ruler fixed by a dated '
          'record is Hallälé (c. 1775–1835 in Haberland, by Gobe of Konta\'s marriage; 1785–1835 in WorldStatesmen and rulers.org), under whom the '
          'kingdom expanded; a new dynasty from Rashu Tagoje (1835). The kingdom was at times dependent on the Malla kings of Wolaita (Haberland), with '
          'which it fought. Ends with the conquest by Menelik\'s forces, with Abba Jifar II of Jimma (1889). Traditional (nominal) start: c. 1645 (the '
          'kings Shalla, Mahedda, Adeto and Rashu in WorldStatesmen\'s 35-year steps). No article of its own in the English Wikipedia (enwiki blank; '
          '"Dawro people" and "Dawro Zone" are a people and a zone). Evidence tier B (I4 v1.24): no contemporary record read before the travellers '
          'of the 1840s, after the midpoint 1832 (borderline, rule 3: the list before them is tradition).',
          '孔塔以东之奥摩王国达乌罗（阿姆哈拉人称库洛），依S322 C025检验而增补（D4 a）。有年代记载可定之首王为哈莱莱（哈伯兰据孔塔之戈贝之婚姻定为约1775—1835年；'
          'WorldStatesmen与rulers.org作1785—1835年），其时王国扩张；1835年起拉舒·塔戈杰开新王朝。王国时或依附沃莱塔之马拉诸王（哈伯兰），亦与之交战。1889年为孟尼利克之军与吉马之'
          '阿巴·吉法尔二世征服而止。传统（名义）起始：约1645年（WorldStatesmen以35年为一代所列之沙拉、马赫达、阿德托与拉舒诸王）。英文维基无专条（enwiki留空；《达乌罗人》与《达乌罗州》'
          '为族群与行政区）。证据等级B（I4 v1.24）：19世纪40年代旅行者之前未读到同时代记载，晚于中点1832年（临界情形，规则3：其前之王表为传说）。',
          P(1775, 1889, 'Kings of Dawro', '达乌罗诸王',
            'From Hallälé (c. 1775): expansion between the Omo and the Gojeb, rivalry with Wolaita and the new state of Konta, the new dynasty of Rashu '
            'Tagoje (1835), three short reigns, until the conquest (1889).',
            '自哈莱莱（约1775年）起：于奥莫河与戈杰布河间扩张，与沃莱塔及新兴之孔塔相争，拉舒·塔戈杰之新王朝（1835年），三次短促之在位，至被征服（1889年）止。'),
          'S322 C025 tested and added (D4 a): the Kingdom of Dawro, c. 1775–1889')
LQSRC = X2(W, LQW, WSB, RUL)
LEQ = NEW(dict(name_en='Leqa Neqemte', name_zh='莱卡内凯姆特', founder_en='Bakare Godana', founder_zh='巴卡雷·戈达纳', enwiki='Leqa Neqemte', wikidata='Q132189949', evidence_tier='B'),
          1840, 1882, CA, XA, DP, LQSRC,
          'The Leqa Oromo state of Nekemte in eastern Wellega, tested under S322 C058 and added (D6 a). Bakare Godana, elected abba duula of the Maya '
          'lineage, set aside the gadaa leader Fido and founded a hereditary polity and the market of Nekemte (mid-19th century; WorldStatesmen: '
          'before 1871); his son Moroda (from 1871) conquered Gimbi, Haaruu and neighbouring lands. Tribute to Negus Tekle Haymanot of Gojjam is no '
          'failure (V2). Ends when Moroda accepted Menelik\'s overlordship (1882; WorldStatesmen and rulers.org: incorporated into Shewa 1882), keeping '
          'special autonomy; his dynasty governed under Ethiopia (Kumsa Moroda, 1889–1923). Start from the narrative tradition about the founder (S49 '
          'rule 1, circa and disputed). Evidence tier B (I4 v1.24): no contemporary record of Bakare was read; Moroda is known from '
          'the records of the 1880s, after the midpoint 1861.',
          '东沃莱加内凯姆特之莱卡奥罗莫国家，依S322 C058检验而增补（D6 a）。玛雅支系推选之战事首领巴卡雷·戈达纳排斥加达首领菲多，建立世袭政体与内凯姆特市集（19世纪中叶；'
          'WorldStatesmen：1871年前）；其子莫罗达（1871年起）征服金比、哈鲁及邻近诸地。向戈贾姆之内古斯特克莱·海马诺特纳贡不构成不符（V2）。1882年莫罗达接受孟尼利克之宗主权而止'
          '（WorldStatesmen与rulers.org：1882年并入舍瓦），保有特别自治；其王朝于埃塞俄比亚治下任长官（库姆萨·莫罗达，1889—1923年）。起始依关于开国者之叙事传说（S49规则1，约数且存疑）。'
          '证据等级B（I4 v1.24）：未读到巴卡雷之同时代记载；莫罗达见于19世纪80年代之记载，晚于中点1861年。',
          P(1840, 1882, 'Moti of Leqa Neqemte', '莱卡内凯姆特之莫蒂',
            'From Bakare Godana\'s seizure of power (c. 1840): the market of Nekemte, the end of the gadaa assembly\'s rule, Moroda\'s conquests to the '
            'west, tribute to Gojjam, until his submission to Menelik (1882).',
            '自巴卡雷·戈达纳掌权（约1840年）起：内凯姆特市集，加达大会统治之终结，莫罗达西征，向戈贾姆纳贡，至其臣服孟尼利克（1882年）止。'),
          'S322 C058 tested and added (D6 a): Leqa Neqemte, c. 1840–1882')
NEWP = [LIM, GOM, GUM, GER, KON, DAW, LEQ]
for pid_ in (LIM, GOM, GUM, GER):
    SRC[pid_] = GBSRC
SRC[KON] = SRC[DAW] = OMSRC
SRC[LEQ] = LQSRC

# ------------------------------------------------------------------ 3. re-phasing (§1a) and spans of the seven polities in the data
PH = {}
PH[HAR] = d.rephase(HAR, [
    P(1647, 1700, 'Ali ibn Daud and his sons', '阿里·伊本·达乌德及其诸子',
      'From the break with the Imamate of Aussa (1647): Ali ibn Daud\'s new dynasty, the Illamo Oromo raid to the Asmadin Gate (1662), Hashim and '
      'Abdullah, the Harari Qurans and the walled city, until Abdullah\'s death (1700).',
      '自与奥萨伊玛目国决裂（1647年）起：阿里·伊本·达乌德之新王朝，伊拉莫奥罗莫人袭至阿斯马丁门（1662年），哈希姆与阿卜杜拉，哈勒尔古兰经与城墙之城，至阿卜杜拉卒（1700年）止。'),
    P(1700, 1783, 'Descendants of Abdullah I', '阿卜杜拉一世之后裔',
      'From Talha\'s accession (1700): the sons and grandsons of Abdullah I, the stone houses (gidir gar), settlements in the Ogaden, Oromo pressure on '
      'the Harari uplands and Bruce\'s report of war with Shewa, until the death of Muhammad ibn Yusuf (1783).',
      '自塔勒哈即位（1700年）起：阿卜杜拉一世之子孙，石屋（吉迪尔加尔），欧加登之定居点，奥罗莫人对哈勒尔高地之压力，布鲁斯所记与舍瓦之战，至穆罕默德·伊本·优素福卒（1783年）止。'),
    P(1783, 1856, 'Abd al-Shakur to Ahmad III', '自阿卜杜·沙库尔至艾哈迈德三世',
      'From Abd al-Shakur\'s accession (1783): the Ifat towns of Aliyu Amba and Sar Amba, garads and malaks as far as Dawaro, trade with Shewa, Berbera '
      'and Zeila, Burton\'s visit (1855), until Ahmad III\'s death (1856).',
      '自阿卜杜·沙库尔即位（1783年）起：伊法特之阿利尤安巴与萨尔安巴诸镇，远至达瓦罗之加拉德与马拉克，与舍瓦、柏培拉及泽拉之贸易，伯顿之访（1855年），至艾哈迈德三世卒（1856年）止。'),
    P(1856, 1875, 'Muhammad ibn Ali', '穆罕默德·伊本·阿里',
      'From Muhammad ibn Ali Abd ash-Shakur\'s accession (1856): favour to the Oromo, shrinking resources and famine, until the Egyptian seizure of '
      'Harar (11 October 1875).',
      '自穆罕默德·伊本·阿里·阿卜杜·沙库尔即位（1856年）起：偏袒奥罗莫人，资源萎缩与饥荒，至埃及夺取哈勒尔（1875年10月11日）止。'),
    P(1884, 1887, 'Restored emirate', '复立之酋长国',
      'From the Egyptian withdrawal (1884): Emir Abdullahi with the rifles and cannon left by the Egyptians and British, until Menelik\'s victory at '
      'Chelenqo (January 1887).',
      '自埃及撤离（1884年）起：埃米尔阿卜杜拉希据埃及与英国所留之步枪与火炮，至孟尼利克于切莱恩科之胜（1887年1月）止。',
      short=('the restored emirate lasted from the Egyptian withdrawal to the Shewan conquest', '复立之酋长国自埃及撤离至舍瓦征服'))],
    source=SRC[HAR], reason='S325: re-cut under §1a by reigns and the Egyptian occupation')
PH[IMA] = d.rephase(IMA, [
    P(1577, 1647, 'Imams of Aussa and Harar', '奥萨与哈勒尔之伊玛目',
      'From Muhammad Gasa\'s move from Harar (1577): the Harla and Arab factions, the wazirs (later emirs) of Harar under the imams, Zeila taken by '
      'Gasa II, Ahmad Yawwi\'s land survey, until Harar broke away (1647).',
      '自穆罕默德·加萨自哈勒尔迁都（1577年）起：哈尔拉与阿拉伯两派，伊玛目治下之哈勒尔瓦齐尔（后称埃米尔），加萨二世取泽拉，艾哈迈德·亚维之土地丈量，至哈勒尔分离（1647年）止。'),
    P(1647, 1672, 'Imamate of Umar Din', '奥马尔丁之伊玛目国',
      'From the secession of Harar (1647): the imamate confined to the Aussa oasis under Umar Din, the Mudaito and Harla risings against him, until '
      'his death (1672).',
      '自哈勒尔分离（1647年）起：奥马尔丁治下限于奥萨绿洲之伊玛目国，穆代托与哈尔拉反之，至其卒（1672年）止。'),
    P(1672, 1734, 'Later imams of Gara', '加拉之后期伊玛目',
      'From Umar Din\'s death (1672): imams with few recorded names, the Mudaito and Harla invasion (26 September 1725) and the defeat of Imam Salman\'s '
      'soldiers, until Kedafo prevailed (1734) (D3 a).',
      '自奥马尔丁卒（1672年）起：名号少存之伊玛目，穆代托与哈尔拉入侵（1725年9月26日）及伊玛目萨勒曼之军败绩，至卡达福得胜（1734年）止（D3 a）。')],
    source=SRC[IMA], reason='S325: re-cut under §1a at the secession of Harar and Umar Din\'s death')
PH[AUS] = d.rephase(AUS, [
    P(1734, 1801, 'Kadafo, Mahammad and Aydahis', '卡达福、穆罕默德与艾达希斯',
      'From Kadafo\'s victory (1734): the Mudaito dynasty and its silver baton, the long reigns of Mahammad and Aydahis, the Debne-Wema attack with '
      'Yemeni matchlockmen in the 1790s, until Aydahis\'s death (1801).',
      '自卡达福得胜（1734年）起：穆代托王朝及其银杖，穆罕默德与艾达希斯之长期在位，19世纪90年代德布内—韦马人借也门火绳枪手来袭，至艾达希斯卒（1801年）止。'),
    P(1801, 1862, 'Wars with the Imamate factions', '与伊玛目派之战',
      'From 1801: the sack of the capital by the Debne-Wema, the Mudaito invasion of Tadjoura (1814), the victory at Darma (1834) under Hanfadhe, the '
      'fairs of Aussa, until Hanfadhe\'s death (1862).',
      '自1801年起：德布内—韦马人劫掠都城，穆代托人侵入塔朱拉（1814年），汉法泽于达尔马之胜（1834年），奥萨之集市，至汉法泽卒（1862年）止。'),
    P(1862, 1896, 'Mahammad Illalta', '穆罕默德·伊拉尔塔',
      'From Mahammad Illalta\'s accession (1862): the defeat of Munzinger\'s Egyptian column (1875), the Italian purchase of Assab and the treaty of '
      '1889, until Welde Giyorgis Aboye defeated him at Arraddó (January 1896) (D1 a).',
      '自穆罕默德·伊拉尔塔即位（1862年）起：歼蒙青格尔之埃及军（1875年），意大利购阿萨布与1889年条约，至韦尔德·吉约尔吉斯·阿博耶于阿拉多败之（1896年1月）止（D1 a）。')],
    source=SRC[AUS], reason='S325: re-cut under §1a by reigns; the end at Arraddó (D1 a)')
PH[ENN] = d.rephase(ENN, [
    P(1450, 1588, 'Tributary kingdom of the Hinnare-tatos', '欣纳雷塔托之纳贡王国',
      'From Kaba Siyon (c. 1450): the gold and slave tribute to the Solomonic emperors, the council (Mikretcho) that chose the king, Kaffa and Bosha as '
      'its tributaries, the Borana invasion of the Gibe (1578–1586), until the Oromo took Ennarea and Sarsa Dengel came south (1588).',
      '自卡巴·锡永（约1450年）起：向所罗门诸帝纳金与奴隶，择立国王之议会（米克雷乔），卡法与博沙为其纳贡国，博拉纳人侵入吉贝（1578—1586年），至奥罗莫人取恩纳雷亚与萨尔萨·丹格尔南来（1588年）止。'),
    P(1588, 1645, 'Christian kings', '基督徒诸王',
      'From 1588: Badancho\'s baptism and churches, the Sadacha wars, Benero killed in a revolt, Susenyos\'s priests and Emana Krestos "a very good '
      'Catholic", until Gumicho\'s death (c. 1645).',
      '自1588年起：巴丹乔受洗与建堂，萨达查之战，贝内罗死于叛乱，苏塞尼奥斯所遣之教士与“极虔之天主教徒”埃马纳·克雷斯托斯，至古米乔卒（约1645年）止。'),
    P(1645, 1710, 'Kings of the Kaffa clan and the fall', '卡法氏族诸王与覆亡',
      'From the mid-17th century: the royal clan of Kaffa in power, civil war between rival claimants (met by Iyasu I in 1704), until the Sadacha '
      'overran Ennarea under Shisafotchi (c. 1710).',
      '自17世纪中叶起：卡法王族当权，对立王位争夺者之内战（1704年伊亚苏一世所见），至希萨福奇时萨达查人攻陷恩纳雷亚（约1710年）止。')],
    source=SRC[ENN], reason='S325: re-cut under §1a at the Oromo conquest of 1588 and the Kaffa clan\'s accession')
PH[KAF] = d.rephase(KAF, [
    P(1675, 1775, 'Galli Ginocho and his successors', '加利·吉诺乔及其继任者',
      'From Galli Ginocho (c. 1675): the conquest of the small Gimira states of She, Benesho and Majango, the empire (Kafi Ageto) proclaimed c. 1700, '
      'Iyasu I\'s expedition south (1704), the Oromo pressing on the Gojeb, until Galli Gaocho\'s death (1775).',
      '自加利·吉诺乔（约1675年）起：征服谢、贝内绍与马詹戈诸小吉米拉国，约1700年称帝国（卡菲·阿盖托），伊亚苏一世南征（1704年），奥罗莫人进逼戈杰布河，至加利·高乔卒（1775年）止。'),
    P(1775, 1821, 'Shagi Sherocho and Hoti Gaocho', '沙吉·谢罗乔与霍蒂·高乔',
      'From Shagi Sherocho (1775): Wolaita and Konta brought under Kaffa, the frontier to the Omo, Hoti Gaocho\'s conquests to the kingdom\'s greatest '
      'extent, until his death (1821).',
      '自沙吉·谢罗乔（1775年）起：沃莱塔与孔塔归于卡法，疆界至奥莫河，霍蒂·高乔之征服使王国达极盛，至其卒（1821年）止。'),
    P(1821, 1870, 'Kings of the mid-19th century', '19世纪中叶诸王',
      'From Gaha Nechocho (1821): the slave, civet and coffee trade through the Gibe kingdoms, Catholic missionaries, Gawi Nechocho and Kaye Sherocho, '
      'until Kaye Sherocho\'s death (1870).',
      '自加哈·内乔乔（1821年）起：经吉贝诸国之奴隶、麝香与咖啡贸易，天主教传教士，加维·内乔乔与凯耶·谢罗乔，至凯耶·谢罗乔卒（1870年）止。'),
    P(1870, 1897, 'Galli and Gaki Sherocho', '加利·谢罗乔与加基·谢罗乔',
      'From Galli Sherocho (1870): Menelik\'s demand for recognition and the army of 1881, Gaki Sherocho\'s victories over the invasions of 1890 and '
      '1893, until the conquest and his capture (September 1897).',
      '自加利·谢罗乔（1870年）起：孟尼利克要求承认其宗主权与1881年之军，加基·谢罗乔于1890年与1893年击退入侵，至王国被征服、加基被俘（1897年9月）止。')],
    source=SRC[KAF], reason='S325: re-cut under §1a by reigns; the start at Galli Ginocho (D2 a)')
PH[WOL] = d.rephase(WOL, [
    P(1600, 1759, 'Early kings of the Tigre dynasty', '提格雷王朝早期诸王',
      'From the Tigre dynasty (c. 1600): the kingdom reduced by the Oromo expansion, Gazenja\'s victories over the Oromo, the kings Kote, Libana, Tube '
      'and Sana known by name only, until Ogato\'s accession (1759).',
      '自提格雷王朝（约1600年）起：王国因奥罗莫扩张而缩小，加曾贾胜奥罗莫人，仅知其名之科特、利巴纳、图贝与萨纳诸王，至奥加托即位（1759年）止。',
      long_=('the early kings of the dynasty are known by name only, so no boundary inside these years rests on a dated event', '王朝早期诸王仅知其名，其间无可据之有年代事件为分界')),
    P(1759, 1845, 'Ogato, Amado and Damota', '奥加托、阿马多与达莫塔',
      'From Ogato\'s accession (1759): wars with Kaffa, Wolaita a tributary of Kaffa by 1830, the iron currency (marchuwa), until Damota\'s death (1845).',
      '自奥加托即位（1759年）起：与卡法之战，1830年前沃莱塔沦为卡法之纳贡国，铁币（马尔丘瓦），至达莫塔卒（1845年）止。'),
    P(1845, 1894, 'Gobe and Tona Gaga', '戈贝与托纳·加加',
      'From Gobe\'s accession (1845): tribute to Shewa, Ras Mengesha Atikem\'s invasion repulsed, Tona Gaga\'s army and his refusal of tribute (1890), '
      'until Menelik\'s conquest and Tona Gaga\'s capture (November 1894).',
      '自戈贝即位（1845年）起：向舍瓦纳贡，击退拉斯门格沙·阿蒂凯姆之入侵，托纳·加加之军队与拒贡（1890年），至孟尼利克征服、托纳·加加被俘（1894年11月）止。')],
    source=SRC[WOL], reason='S325: re-cut under §1a by reigns')
PH[JIM] = d.rephase(JIM, [
    P(1830, 1855, 'Abba Jifar I', '阿巴·吉法尔一世',
      'From Abba Jifar I (c. 1830): the Diggo kingdom of Jiren, his conversion to Islam, five palaces, the war with Limmu-Ennarea over Badi-Folla and '
      'its conquest (1847), until his death (1855).',
      '自阿巴·吉法尔一世（约1830年）起：吉仁之迪戈王国，其改宗伊斯兰教，五座王宫，与利穆—恩纳雷亚争夺巴迪—福拉并取之（1847年），至其卒（1855年）止。'),
    P(1855, 1884, 'Successors of Abba Jifar I', '阿巴·吉法尔一世之继任者',
      'From Abba Rebu (1855): three short reigns, Abba Gomol\'s conquest of Garo, the market of Hirmata, Abba Jifar II\'s accession (1878) and his '
      'submission and tribute to Menelik (1882–1884).',
      '自阿巴·雷布（1855年）起：三次短促之在位，阿巴·戈莫尔征服加罗，希尔马塔市场，阿巴·吉法尔二世即位（1878年）及其臣服并向孟尼利克纳贡（1882—1884年）。')],
    source=SRC[JIM], reason='S325: re-cut under §1a at Abba Jifar I\'s death')

def SP(pid_, no, s, e, sp, ep, cert, nen, nzh, tag=True):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=(TAG[0] if tag else '') + nen, note_zh=(TAG[1] if tag else '') + nzh)
d.set_polity(HAR, source=SRC[HAR], enwiki='Emirate of Harar', wikidata='Q5372551', present_day_codes='ETH', founder_en='Ali ibn Daud', founder_zh='阿里·伊本·达乌德')
SP(HAR, 1, 1647, 1875, XA, XA, CT,
   'The emirate of the Harari city-state, founded when the Harari refused Imam Umar Din of Aussa and Ali ibn Daud, a former malak and minister, took '
   'the throne (1647). The emirs ruled the walled city and the Harari uplands and drew tribute and taxes from Oromo and Somali clans, with agents at '
   'Mokha and Berbera and a court that dealt with the Somali chiefs by marriage. Ends with the Egyptian seizure of Harar (11 October 1875), when Emir '
   'Muhammad ceded his powers to Muhammad Rauf Pasha and was killed a fortnight later. Evidence tier A (I4 v1.24): first contemporary record in the '
   'emirate\'s own documents of the 17th century (Ali ibn Daud\'s reign and the raid of 1 September 1662), within the first half (midpoint 1761).',
   '哈勒尔城邦之酋长国：哈勒尔人拒奉奥萨之伊玛目奥马尔丁，前马拉克兼大臣阿里·伊本·达乌德即位而立（1647年）。诸埃米尔统治有城墙之城与哈勒尔高地，向奥罗莫与索马里诸部征贡税，'
   '在穆哈与柏培拉设代理，并以联姻与索马里诸首领往来。1875年10月11日埃及夺取哈勒尔而止：埃米尔穆罕默德将权力让与穆罕默德·拉乌夫帕夏，半月后遇害。证据等级A（I4 v1.24）：'
   '最早同时代记载为17世纪酋长国本身之文书（阿里·伊本·达乌德之世及1662年9月1日之袭掠），在前半期内（中点1761年）。')
SP(HAR, 2, 1884, 1887, CA, XA, CT,
   'After a gap (1875–1884: Egyptian occupation, A0743, under British control from 1882), the Egyptians withdrew and the British left Amir Abdullahi, '
   'son of Emir Muhammad, as ruler with a few hundred rifles and some cannon (late 1884; evacuation completed 1885): same house and title (§3.3). '
   'Ends when Menelik of Shewa defeated the emir at Chelenqo and took Harar (26 January 1887) (S3-G15-B3, S325).',
   '经中断（1875—1884年：埃及占领，A0743，1882年起受英国控制）后，埃及撤军，英国留埃米尔穆罕默德之子阿卜杜拉希为统治者，予步枪数百与火炮数门（1884年末；1885年撤离完毕）：'
   '同一王室与称号（§3.3）。舍瓦之孟尼利克于切莱恩科败埃米尔并取哈勒尔（1887年1月26日）而止（S3-G15-B3，S325）。', tag=False)
d.set_polity(IMA, source=SRC[IMA], enwiki='Imamate of Aussa', wikidata='Q17080165', present_day_codes='ETH;DJI', founder_en='Muhammad Gasa', founder_zh='穆罕默德·加萨')
SP(IMA, 1, 1577, 1734, XA, CA, PB,
   'The successor of the Adal Sultanate after Imam Muhammad Gasa moved the capital from Harar to the Aussa oasis (1577), Harar being "too exposed to '
   'Oromo invasions"; the wazirs of Harar, emirs from 1585, ruled the city under the imams until it broke away (1647). The imams kept Aussa against '
   'the Harla, Afar and Mudaito until the Mudaito and their Harla allies invaded (26 September 1725) and Kedafo prevailed (1734) (D3 a; the enwiki '
   'table ends with Umar Din, 1672, and the imamate is said to have declined after him; Imam Salman\'s soldiers still fought in 1725). No independent '
   'list of the imams was read: certainty probable (§10). Evidence tier A (I4 v1.24): first contemporary record in the Harari Arabic chronicle '
   'Ta\'rikh al-muluk (late 16th century), within the first half (midpoint 1656).',
   '伊玛目穆罕默德·加萨以哈勒尔“过于暴露于奥罗莫入侵”而迁都奥萨绿洲（1577年）后，为阿达尔苏丹国之继承者；哈勒尔之瓦齐尔（1585年起称埃米尔）在伊玛目之下治城，至其分离（1647年）。'
   '诸伊玛目据奥萨抗哈尔拉、阿法尔与穆代托人，至穆代托人及其哈尔拉盟友入侵（1725年9月26日）、卡达福得胜（1734年）（D3 a；英文维基之表止于奥马尔丁，1672年，称其后伊玛目国衰落；'
   '然1725年伊玛目萨勒曼之军仍在作战）。未读到伊玛目之独立名表：确定度为可能（§10）。证据等级A（I4 v1.24）：最早同时代记载为哈勒尔阿拉伯文编年史《诸王史》（16世纪末），'
   '在前半期内（中点1656年）。')
d.set_polity(AUS, source=SRC[AUS], enwiki='Sultanate of Aussa', wikidata='Q791787', present_day_codes='ETH;ERI;DJI', founder_en='Kadafo', founder_zh='卡达福')
SP(AUS, 1, 1734, 1896, XA, XA, PB,
   'The Afar sultanate of the Mudaito dynasty, from Kadafo\'s victory over the last imams (1734), "the leading monarchy of the Afar people, to whom '
   'the other Afar rulers nominally acknowledged primacy"; it stayed independent of Egypt (Munzinger killed, 1875). Italy bought Assab (1869) and '
   'concluded a protectorate treaty with Sultan Mahammad Hanfadhe (6 December 1889), on which it did not act: Menelik stationed an army near Aussa '
   'in the war of 1895–1896 (R4 a: no end). Ends when Welde Giyorgis Aboye defeated the sultan at Arraddó (January 1896): Aussa became a tributary '
   'under Menelik\'s indirect rule, with internal autonomy but no war or treaty of its own (D1 a; as Jimma, 1884; JAH: "In 1895 Emperor Menelik '
   'marched into the lowlands and imposed a tributary relationship, although Awsa retained a considerable degree of autonomy"). The sultans kept '
   'their autonomy through the succession wars of 1902–1927; Italy occupied the sultanate (1 April 1936), and the restored Ethiopian government '
   'replaced Mahammad Yayyo with Alimirah Hanfadhe (1944). Nominal end: 1975 (the sultan exiled by the Derg). Reigns 1801–1862 differ between '
   'enwiki and the two independent lists: certainty probable. Evidence tier A (I4 v1.24): first contemporary record in the dated Afar records of '
   'the Mudaito expansion (June 1764, July 1809; enwiki "Mudaito dynasty" after Morin 2003), within the first half (midpoint 1815).',
   '穆代托王朝之阿法尔苏丹国，自卡达福胜末代伊玛目（1734年）起，“阿法尔人之首要君主国，其他阿法尔统治者名义上奉其为尊”；保持独立于埃及（杀蒙青格尔，1875年）。'
   '意大利购阿萨布（1869年）并与苏丹穆罕默德·汉法泽订立保护条约（1889年12月6日），然未据之行事：1895—1896年之战中孟尼利克驻军奥萨附近（R4 a：不构成终止）。'
   '1896年1月韦尔德·吉约尔吉斯·阿博耶于阿拉多败苏丹而止：奥萨成为孟尼利克间接统治下之纳贡国，有内政自治而无自主战事与条约（D1 a；同吉马，1884年；《非洲史杂志》：'
   '“1895年孟尼利克皇帝进军低地，强加纳贡关系，然奥萨保有相当自治”）。诸苏丹于1902—1927年继承战争中仍保自治；意大利占领苏丹国（1936年4月1日），复国之埃塞俄比亚政府'
   '以阿里米拉·汉法泽取代穆罕默德·亚约（1944年）。名义终止：1975年（苏丹为德尔格流放）。1801—1862年之在位，英文维基与两种独立名表不一：确定度为可能。证据等级A（I4 v1.24）：'
   '最早同时代记载为穆代托扩张之有年代阿法尔记载（1764年6月、1809年7月；英文维基《穆代托王朝》据莫兰2003年），在前半期内（中点1815年）。')
d.set_polity(ENN, source=SRC[ENN], enwiki='Ennarea', wikidata='Q1468426', present_day_codes='ETH', founder_en='Kaba Siyon', founder_zh='卡巴·锡永')
SP(ENN, 1, 1450, 1710, CA, CA, PB,
   'The Gonga kingdom of the Gibe region, independent of Damot from the 14th century and the most powerful kingdom of the non-Muslim south; a '
   'tributary of the Solomonic emperors in gold, slaves and cattle from Yeshaq I (tribute is no failure, V2), with its own king chosen by its '
   'council. The Oromo took it in 1588 and the Sadacha overran it c. 1710 under Shisafotchi, who led an exodus south of the Gojeb into Kaffa, where '
   'an Ennarean exile line survived as Kaffa\'s vassals (not a polity, I5). The reigns rest on Lange\'s chronology (in enwiki); Kaba Siyon is the first '
   'known king. Evidence tier A (I4 v1.24): first contemporary record in the chronicle of Sarsa Dengel and the Jesuit records (La\'Ashohni and '
   'Badancho, 1570s–1580s), within the first half (midpoint 1580).',
   '吉贝地区之贡加王国，14世纪起脱离达莫特而独立，为南方非穆斯林诸国中最强者；自耶沙克一世起向所罗门诸帝贡金、奴隶与牛（纳贡不构成不符，V2），国王由其议会推立。'
   '1588年为奥罗莫人所取，约1710年希萨福奇时为萨达查人攻陷，其率众南渡戈杰布河入卡法，恩纳雷亚流亡王系作为卡法之附庸延续（非政体，I5）。在位年代据朗格之年表（见英文维基）；'
   '卡巴·锡永为所知首王。证据等级A（I4 v1.24）：最早同时代记载为萨尔萨·丹格尔编年史与耶稣会文献（拉阿绍尼与巴丹乔，16世纪70—80年代），在前半期内（中点1580年）。')
d.set_polity(KAF, source=SRC[KAF], enwiki='Kingdom of Kaffa', wikidata='Q1462877', present_day_codes='ETH', founder_en='Galli Ginocho', founder_zh='加利·吉诺乔')
SP(KAF, 1, 1675, 1897, CA, XA, CT,
   'The Gonga kingdom south of the Gojeb, from Galli Ginocho (c. 1675), the first king with deeds in the tradition and the first of the two '
   'independent lists, who began its expansion over the Gimira states (D2 a, S49 rule 2 as Wolaita); Kaffa became independent of Ennarea in the '
   'mid-17th century, when its royal clan took power there, and was styled an empire (Kafi Ageto) from c. 1700. Shagi Sherocho brought Wolaita and '
   'Konta under it; Hoti Gaocho took it to its greatest extent. Ends when Ras Welde Giyorgis, Ras Damisse and Abba Jifar II of Jimma conquered it and '
   'captured Gaki Sherocho (10–11 September 1897). Traditional (nominal) start: c. 1390 (Minjo, who in tradition ousted the Mato dynasty; the kings '
   'before Galli Ginocho are a genealogy in 35-year steps, not entered). Evidence tier A (I4 v1.24): first contemporary record in the Ethiopian '
   'chronicle of Iyasu I\'s expedition (1704), within the first half (midpoint 1786).',
   '戈杰布河以南之贡加王国，自加利·吉诺乔（约1675年）起：传说中首位有事迹之王，亦为两种独立名表之首，始向吉米拉诸国扩张（D2 a，依S49规则2，同沃莱塔）；17世纪中叶卡法王族入主恩纳雷亚，'
   '卡法遂脱离之而独立，约1700年起称帝国（卡菲·阿盖托）。沙吉·谢罗乔使沃莱塔与孔塔归附；霍蒂·高乔时达极盛。1897年9月10—11日拉斯韦尔德·吉约尔吉斯、拉斯达米塞与吉马之阿巴·'
   '吉法尔二世征服之、俘加基·谢罗乔而止。传统（名义）起始：约1390年（明乔，相传逐马托王朝；加利·吉诺乔以前诸王为以35年为一代之谱系，不录）。证据等级A（I4 v1.24）：'
   '最早同时代记载为伊亚苏一世南征之埃塞俄比亚编年史（1704年），在前半期内（中点1786年）。')
d.set_polity(WOL, source=SRC[WOL], enwiki='Kingdom of Wolaita', wikidata='Q109534069', present_day_codes='ETH', founder_en='', founder_zh='')
SP(WOL, 1, 1600, 1894, CA, XA, PB,
   'The kingdom of the Wolaita under the Tigre (Tegra\'i) dynasty, from c. 1600 (WorldStatesmen and rulers.org), which replaced the Malla dynasty in '
   'the Oromo expansion; king Gazenja won victories over the Oromo in the 17th century. A tributary of Kaffa by 1830 and later of Shewa (tribute is no '
   'failure, V2). Ends when Menelik conquered Wolaita and captured Tona Gaga (November 1894; Wolayta people: 1896), who was baptised Tekle Haymanot '
   'and made governor. Traditional (nominal) start: c. 1251 (the earlier Malla dynasties and the founder Motolomi of the Gedle Tekle Haymanot are '
   'tradition, S34 case note). The start moves from c. 1560 in the data to c. 1600, the date of both independent lists; no row for "Mikael" (1560) '
   'was found in any source read. Evidence tier A (I4 v1.24): first contemporary record in the Ethiopian and Jesuit records of the early 17th '
   'century (ed. Beckingham and Huntingford 1954), within the first half (midpoint 1747).',
   '沃莱塔人提格雷（特格拉伊）王朝之王国，约1600年起（WorldStatesmen与rulers.org），于奥罗莫扩张中取代马拉王朝；17世纪加曾贾王胜奥罗莫人。1830年前为卡法之纳贡国，后为舍瓦之纳贡国'
   '（纳贡不构成不符，V2）。1894年11月孟尼利克征服沃莱塔、俘托纳·加加而止（《沃莱塔人》：1896年），托纳受洗名特克莱·海马诺特并受任总督。传统（名义）起始：约1251年（更早之马拉诸王朝及'
   '《特克莱·海马诺特行传》中之开国者莫托洛米属传说，S34案例说明）。起始由本数据之约1560年改为两种独立名表之约1600年；所读诸资料皆无“米凯尔”（1560年）一行之依据。证据等级A（I4 v1.24）：'
   '最早同时代记载为17世纪初之埃塞俄比亚与耶稣会文献（贝金厄姆与亨廷福德1954年编），在前半期内（中点1747年）。')
d.set_polity(JIM, source=SRC[JIM], enwiki='Kingdom of Jimma', wikidata='Q1759078', present_day_codes='ETH')
SP(JIM, 1, 1830, 1884, CA, XA, CT,
   'The Oromo kingdom of Jimma Abba Jifar in the Gibe region; it coalesced under Abba Jifar I of the Diggo (c. 1830), who converted to Islam, after the '
   'Badi and Diggo chiefdoms of Jimma Kaka (from the 18th century). Abba Gomol annexed Garo; Abba Jifar II, on his mother Gumiti\'s advice, submitted '
   'to Menelik of Shewa and paid tribute (1882–1884), keeping his internal government but no foreign relations or wars of his own (I2); he then '
   'helped conquer Kullo (1889), Wolaita (1894) and Kaffa (1897). Nominal end: 1932 (annexed by Ethiopia after his death, 12 May 1932). Evidence '
   'tier A (I4 v1.24): first contemporary record 1841 (Harris and Beke on the Gibe kingdoms), within the first half (midpoint 1857).',
   '吉贝地区之奥罗莫王国吉马·阿巴·吉法尔；继18世纪起吉马卡卡之巴迪与迪戈诸酋邦之后，于迪戈之阿巴·吉法尔一世时（约1830年）成形，其改宗伊斯兰教。阿巴·戈莫尔并加罗；阿巴·吉法尔'
   '二世从其母古米蒂之劝，臣服舍瓦之孟尼利克并纳贡（1882—1884年），保有内政而无自主外交与战争（I2）；其后助征库洛（1889年）、沃莱塔（1894年）与卡法（1897年）。名义终止：1932年'
   '（其卒后为埃塞俄比亚兼并，1932年5月12日）。证据等级A（I4 v1.24）：最早同时代记载为1841年（哈里斯与贝克记吉贝诸王国），在前半期内（中点1857年）。')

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
    d.delete_ruler(rid, source=SRC[pid_], reason='S325: ' + reason)
    N_DEL += 1

# --- Harar: enwiki "Emirate of Harar" (its table) against WorldStatesmen and rulers.org. The legacy rows had slipped by one or two places from
#     1700 (Abu Bakr I at 1700–1721 and so on); each row is re-dated by name. Two names in neither list are deleted (§4 calls).
EM = 'title.emir'
for rid, s, e, sp, ep, cert, en, zh, ren in [
        ('R015965', 1647, 1662, XA, YR, PB, 'Founder; a former malak and minister who took the throne after Emir Ahmed\'s ten days (enwiki 1647–1662; WS 1647–1671, omitting Hashim)', '开国者；前马拉克兼大臣，于埃米尔艾哈迈德在位十日后即位（英文维基1647—1662年；WS作1647—1671年，未列哈希姆）', None),
        ('R015966', 1662, 1671, YR, YR, PB, 'Son of Ali ibn Daud (enwiki; not in WS or rulers.org)', '阿里·伊本·达乌德之子（英文维基；WS与rulers.org未列）', None),
        ('R015967', 1671, 1700, YR, XA, CT, 'Son of Ali ibn Daud; died 10 February 1700 (WS)', '阿里·伊本·达乌德之子；1700年2月10日卒（WS）', None),
        ('R015968', 1700, 1721, YR, XA, CT, 'Son of Abdullah I; died 5 November 1721 (WS)', '阿卜杜拉一世之子；1721年11月5日卒（WS）', None),
        ('R015970', 1721, 1732, YR, XA, CT, 'Son of Abdullah I; died 1 June 1732 (WS)', '阿卜杜拉一世之子；1732年6月1日卒（WS）', None),
        ('R015971', 1732, 1733, XA, XA, CT, 'Son of Abu Bakr I; died 14 August 1733 (WS)', '阿布·拜克尔一世之子；1733年8月14日卒（WS）', None),
        ('R015972', 1733, 1747, XA, XA, CT, 'Son of Abu Bakr I; died 22 February 1747 (WS)', '阿布·拜克尔一世之子；1747年2月22日卒（WS）', None),
        ('R015973', 1747, 1755, XA, XA, CT, 'Son of Abu Bakr I; died 30 December 1755 (WS)', '阿布·拜克尔一世之子；1755年12月30日卒（WS）', None),
        ('R015974', 1755, 1782, XA, XA, CT, 'Son of Abu Bakr I; died 16 December 1782 (WS); the legacy name "ibn Jami" corrected', '阿布·拜克尔一世之子；1782年12月16日卒（WS）；旧名“伊本·贾米”已更正',
         ('Ahmad I ibn Abu Bakr', '艾哈迈德一世·伊本·阿布·拜克尔')),
        ('R015975', 1782, 1783, XA, XA, CT, 'Son of Yusuf; died 31 May 1783 (WS)', '优素福之子；1783年5月31日卒（WS）', None),
        ('R015976', 1783, 1794, XA, XA, CT, 'Son of Yusuf; took the Ifat towns of Aliyu Amba and Sar Amba; died 18 November 1794 (WS)', '优素福之子；取伊法特之阿利尤安巴与萨尔安巴；1794年11月18日卒（WS）', None),
        ('R015977', 1794, 1821, XA, YR, PB, 'Son of Muhammad ibn Yusuf (enwiki to 1821; WS died 15 January 1820)', '穆罕默德·伊本·优素福之子（英文维基至1821年；WS作1820年1月15日卒）', ('Ahmad II ibn Muhammad', '艾哈迈德二世·伊本·穆罕默德')),
        ('R015978', 1821, 1825, YR, XA, CT, 'Son of Muhammad ibn Yusuf; died 16 June 1825 (WS)', '穆罕默德·伊本·优素福之子；1825年6月16日卒（WS）', None),
        ('R015979', 1825, 1834, XA, XA, CT, 'Son of Muhammad ibn Yusuf (enwiki; WS: son of Abu Bakr); died 8 July 1834 (WS)', '穆罕默德·伊本·优素福之子（英文维基；WS作阿布·拜克尔之子）；1834年7月8日卒（WS）', None),
        ('R015981', 1834, 1852, XA, XA, CT, 'Grandson of Muhammad ibn Yusuf; died 22 March 1852 (WS)', '穆罕默德·伊本·优素福之孙；1852年3月22日卒（WS）', ('Abu Bakr II ibn Abd al-Mannan', '阿布·拜克尔二世·伊本·阿卜杜·曼南')),
        ('R015982', 1852, 1856, XA, YR, CT, 'Son of Abu Bakr II; received Burton (1855) (WS to 1866, an error: his successor reigned from 30 August 1856)', '阿布·拜克尔二世之子；接见伯顿（1855年）（WS作至1866年，误：其继任者1856年8月30日即位）', ('Ahmad III ibn Abu Bakr', '艾哈迈德三世·伊本·阿布·拜克尔')),
        ('R015983', 1856, 1875, XA, XA, CT, 'Grandson of Abd al-Shakur; from 30 August 1856 (WS); ceded his powers to Egypt (11 October 1875) and was killed (26 October)', '阿卜杜·沙库尔之孙；1856年8月30日即位（WS）；向埃及让出权力（1875年10月11日）后遇害（10月26日）', None),
        ('R015984', 1884, 1887, CA, XA, CT, 'Son of Emir Muhammad; left as ruler by the British (1884); defeated at Chelenqo and lost Harar (26 January 1887)', '埃米尔穆罕默德之子；英国留为统治者（1884年）；切莱恩科之战败，失哈勒尔（1887年1月26日）', None)]:
    kw = dict(name_en=ren[0], name_zh=ren[1]) if ren else {}
    chk(HAR, rid, s, e, cert, en, zh, EM, sp=sp, ep=ep, **kw)
dele(HAR, 'R015969', 'Jami ibn Abdullah (1700) is in neither enwiki\'s table nor the two independent lists; Talha succeeded Abdullah I in 1700 (§4)')
dele(HAR, 'R015980', 'Fatuma bint Abd al-Karim (1829–1834) is in neither enwiki\'s table nor the two independent lists, which run Abd al-Karim 1825–1834 (§4)')

# --- the Imamate of Aussa: enwiki "Imamate of Aussa" (its table); no independent list (≤ probable)
IM = 'title.imam'
for rid, s, e, sp, ep, cert, en, zh in [
        ('R015582', 1577, 1583, XA, YR, PB, 'A relative of Imam Ahmad Gurey; moved the capital to Aussa; killed fighting the Warra Daya (1583)', '伊玛目艾哈迈德·古雷之亲属；迁都奥萨；与瓦拉达亚交战阵亡（1583年）'),
        ('R015583', 1584, 1589, YR, YR, PB, 'Brother of Muhammad Gasa; defeated the usurping chamberlain Zulal and took Zeila', '穆罕默德·加萨之弟；败篡位之侍从祖拉勒，取泽拉'),
        ('R015584', 1589, 1613, YR, YR, PB, 'Grandson of Muhammad Gasa (enwiki, uncited)', '穆罕默德·加萨之孙（英文维基，无注）'),
        ('R015585', 1613, 1632, YR, YR, PB, 'Son of Sabr ad-Din Adam', '萨卜尔丁·阿丹之子'),
        ('R015586', 1632, 1646, YR, YR, PB, 'Son of Sadiq; styled malaq (enwiki)', '萨迪克之子；称马拉克（英文维基）'),
        ('R015587', 1646, 1647, YR, YR, PB, 'Grandson of Sadiq', '萨迪克之孙'),
        ('R015588', 1647, 1672, YR, YR, PB, 'Son of Malaq Adam; Harar broke away at his accession', '马拉克·阿丹之子；其即位时哈勒尔分离'),
        ('R015589', 1725, 1734, FL, CA, DP, 'Named as imam when the Mudaito and Harla defeated his soldiers (October 1725); "reputed to be the last imam of Gara"; the imamate article dates his death to 1750', '穆代托与哈尔拉败其军时称伊玛目（1725年10月）；“相传为加拉末代伊玛目”；伊玛目国条目记其卒于1750年')]:
    chk(IMA, rid, s, e, cert, en, zh, IM, sp=sp, ep=ep)

# --- the Sultanate of Aussa: enwiki "Sultanate of Aussa" (its list) against WorldStatesmen and rulers.org (D1 a: the span ends in 1896)
SU = 'title.sultan'
for rid, s, e, sp, ep, cert, en, zh in [
        ('R016361', 1734, 1749, YR, YR, CT, 'Founder of the Mudaito dynasty; Kedafu in WS', '穆代托王朝之开国者；WS作克达富'),
        ('R016362', 1749, 1779, YR, YR, CT, 'Son of Kadafo', '卡达福之子'),
        ('R016363', 1779, 1801, YR, YR, CT, 'Son of Mahammad', '穆罕默德之子'),
        ('R016364', 1801, 1832, YR, YR, DP, 'Son of Mahammad ibn Aydahis (enwiki 1801–1832; WS and rulers.org: Ijdahis Muhammad 1801–1802)', '穆罕默德·伊本·艾达希斯之子（英文维基1801—1832年；WS与rulers.org：伊杰达希斯·穆罕默德1801—1802年）'),
        ('R016365', 1832, 1862, YR, YR, PB, 'Won at Darma (1834) over the Imamate factions (enwiki 1832–1862; WS and rulers.org: Anfari 1802–1862)', '于达尔马胜伊玛目派（1834年）（英文维基1832—1862年；WS与rulers.org：安法里1802—1862年）'),
        ('R016366', 1862, 1896, YR, XA, CT, 'Mahammad Hanfadhe; killed Munzinger (1875); signed the Italian treaty (1889); defeated at Arraddó (January 1896) and reigned as Menelik\'s tributary to 1902 (D1 a)', '穆罕默德·汉法泽；杀蒙青格尔（1875年）；与意大利订约（1889年）；1896年1月阿拉多之战败，此后为孟尼利克之纳贡者在位至1902年（D1 a）')]:
    chk(AUS, rid, s, e, cert, en, zh, SU, sp=sp, ep=ep)
for rid, nm in [('R016367', 'Mahammad ibn Aydahis (1902–1910)'), ('R016368', 'Yayyo ibn Mahammad (1902–1927)'), ('R016369', 'Mahammad Yayyo (1927–1936)')]:
    dele(AUS, rid, f'{nm} reigned after the span\'s end at Arraddó (1896, D1 a); the sultanate\'s later rulers are noted in the span note')

# --- Ennarea: enwiki "Ennarea" (its table, after Lange 1982); WorldStatesmen and rulers.org list Gaha Nechocho, Gawa Sherocho and Shisafocho
HT = 'title.hinnare_tato'
for rid, s, e, sp, ep, cert, en, zh in [
        ('R014338', 1450, 1530, CA, CA, DP, 'First known king (Lange, in enwiki)', '所知首王（朗格，见英文维基）'),
        ('R014339', 1570, 1580, CA, CA, PB, 'Recorded to have "loved the Christian religion"; his request for baptism refused', '记其“爱基督教”；请洗被拒'),
        ('R014340', 1580, 1603, CA, CA, PB, 'Son of La\'Ashohni; baptised (late 1580s) and built churches', '拉阿绍尼之子；受洗（16世纪80年代末）并建教堂'),
        ('R014341', 1605, 1619, CA, CA, PB, 'Killed in a revolt; Muslims lived in Ennarea in his time', '死于叛乱；其时恩纳雷亚有穆斯林居住'),
        ('R014342', 1619, 1630, CA, CA, PB, 'Lange\'s chronology (enwiki)', '朗格之年表（英文维基）'),
        ('R014343', 1630, 1640, CA, CA, PB, '"A very good Catholic" (enwiki)', '“极虔之天主教徒”（英文维基）'),
        ('R014344', 1640, 1645, CA, CA, PB, 'Lange\'s chronology (enwiki; the legacy row had 1645–1650)', '朗格之年表（英文维基；旧行作1645—1650年）')]:
    chk(ENN, rid, s, e, cert, en, zh, HT, sp=sp, ep=ep)
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Shipinihi', '希皮尼希', 1550, 1550, FL, FL, DP, 'An "infamous ruler, perhaps of Portuguese descent", mid-16th century (enwiki)', '“恶名之君，或有葡萄牙血统”，16世纪中叶（英文维基）'),
        ('Techotchi', '特乔奇', 1650, 1650, FL, FL, DP, 'Mid-17th century (enwiki, after Lange)', '17世纪中叶（英文维基，据朗格）'),
        ('Gamma Kegotchi', '加马·凯戈奇', 1660, 1660, FL, FL, DP, 'Of the royal clan of Kaffa, probably brother of Gah Nechotchi and Gawo Serotchi; mid-17th century', '卡法王族成员，或为加·内乔奇与加沃·塞罗奇之兄弟；17世纪中叶'),
        ('Gah Nechotchi', '加·内乔奇', 1670, 1670, FL, FL, DP, 'Of the royal clan of Kaffa; mid-17th century; Gaha Nechocho in WS and rulers.org', '卡法王族成员；17世纪中叶；WS与rulers.org作加哈·内乔乔'),
        ('Gawo Serotchi', '加沃·塞罗奇', 1690, 1690, FL, FL, DP, 'Of the royal clan of Kaffa; late 17th century; Gawa Sherocho in WS and rulers.org', '卡法王族成员；17世纪末；WS与rulers.org作加瓦·谢罗乔'),
        ('Tumi Takotchi', '图米·塔科奇', 1700, 1700, FL, FL, DP, 'Early 18th century (enwiki)', '18世纪初（英文维基）'),
        ('Tumi Goetchi', '图米·戈奇', 1705, 1705, FL, FL, DP, 'Early 18th century (enwiki)', '18世纪初（英文维基）'),
        ('Shisafotchi', '希萨福奇', 1705, 1710, CA, CA, DP, 'Last king north of the Gojeb; led the exodus into Kaffa when the Sadacha overran Ennarea (c. 1710); Shisafocho in WS', '戈杰布河以北之末王；萨达查人攻陷恩纳雷亚时率众入卡法（约1710年）；WS作希萨福乔')]:
    add(ENN, en, zh, s, e, cert, nen, nzh, HT, sp=sp, ep=ep)

# --- Kaffa: rulers.org and enwiki (the reigns it gives); WorldStatesmen differs for 1742–1798 and 1841–1870 (D2 a: the genealogy before 1675 deleted)
TT = 'title.tato'
for rid, nm in [('R013770', 'Minjo (1390)'), ('R013771', 'Shongetato (1425–1460)'), ('R013772', 'Odhe (1460–1495)'), ('R013773', 'Sadi (1495–1530)'),
                ('R013774', 'Madi Gafine (1530–1565)'), ('R013775', 'Bong-he (1565–1605)'), ('R013776', 'Giba Nekiok (1605–1640)'), ('R013777', 'Gali Gafocho (1640–1675)')]:
    dele(KAF, rid, f'{nm}: a king of the genealogy before Galli Ginocho, in 35-year steps (D2 a, S49 rule 3); the founder Minjo is the traditional (nominal) start')
for rid, s, e, sp, ep, cert, en, zh in [
        ('R013778', 1675, 1710, CA, YR, CT, 'Began the expansion over the Gimira states of She, Benesho and Majango (enwiki; WS, rulers.org)', '始向谢、贝内绍与马詹戈诸吉米拉国扩张（英文维基；WS、rulers.org）'),
        ('R013779', 1710, 1742, YR, YR, CT, 'WS and rulers.org', 'WS与rulers.org'),
        ('R013780', 1742, 1775, YR, YR, PB, 'rulers.org (WS: 1742–1765)', 'rulers.org（WS：1742—1765年）'),
        ('R013781', 1775, 1795, YR, YR, PB, 'Brought Welayta and Konta under Kaffa (enwiki 1775–1795, rulers.org; WS 1765–1768)', '使沃莱塔与孔塔归于卡法（英文维基1775—1795年，rulers.org；WS作1765—1768年）'),
        ('R013782', 1795, 1798, YR, YR, PB, 'rulers.org (WS: 1776–1798, after Abeti Hinocho 1768–1776, not entered)', 'rulers.org（WS：1776—1798年，其前之阿贝蒂·欣诺乔1768—1776年不录）'),
        ('R013783', 1798, 1821, YR, YR, CT, 'The kingdom at its greatest extent (enwiki; WS, rulers.org)', '王国达极盛（英文维基；WS、rulers.org）'),
        ('R013784', 1821, 1845, YR, YR, PB, 'rulers.org (WS: 1821–1841)', 'rulers.org（WS：1821—1841年）'),
        ('R013785', 1845, 1854, YR, YR, PB, 'rulers.org (WS: 1841–1843)', 'rulers.org（WS：1841—1843年）'),
        ('R013786', 1854, 1870, YR, XA, PB, 'To November 1870 (rulers.org; WS 1843–1868)', '至1870年11月（rulers.org；WS作1843—1868年）'),
        ('R013787', 1870, 1890, XA, XA, PB, 'November 1870 – April 1890 (rulers.org; WS from 1868); Menelik sent an army in 1881 (Encyclopaedia Africana)', '1870年11月—1890年4月（rulers.org；WS作1868年起）；孟尼利克1881年遣军（《非洲百科全书》）'),
        ('R013788', 1890, 1897, XA, XA, CT, '6 April 1890 – 10 September 1897; defeated two invasions; captured and taken to Ankober (enwiki, WS, rulers.org)', '1890年4月6日—1897年9月10日；两次击退入侵；被俘送安科贝尔（英文维基、WS、rulers.org）')]:
    chk(KAF, rid, s, e, cert, en, zh, TT, sp=sp, ep=ep)

# --- Wolaita: WorldStatesmen (the only dated list) and rulers.org (order only); the legacy dates differ and are noted
KW = 'title.kawo'
dele(WOL, 'R009928', '"Mikael" (1560) is in no source read (enwiki, WorldStatesmen, rulers.org); the start moves to c. 1600 with the Tigre dynasty (§4)')
dele(WOL, 'R009930', '"Tube Libana" (1761) joins two earlier kings, Libana and Tube, whom WorldStatesmen and rulers.org list without dates before Sana; a single year in 1761 is in no source (§4)')
dele(WOL, 'R009935', '"Gaga Gobe" (1886–1890) is in neither independent list, and enwiki says Tona Gaga succeeded his grandfather (Gobe) in 1890 (§4)')
add(WOL, 'Gazenja', '加曾贾', 1650, 1650, DP, 'Won many victories over the Oromo in the 17th century (enwiki); Gazagn, first of the Tigre dynasty in WS', '17世纪多次战胜奥罗莫人（英文维基）；WS作加赞，列提格雷王朝之首', KW, sp=FL, ep=FL, alt_name_en='Gazagn', alt_name_zh='加赞')
for rid, s, e, sp, ep, cert, en, zh, ren in [
        ('R009929', 1707, 1748, CA, CA, DP, 'WS "17..–17.."; the legacy years are kept, unconfirmed', 'WS作“17..—17..”；保留旧有年代，未经证实', ('Sana', '萨纳')),
        ('R009931', 1759, 1782, YR, YR, PB, 'WS 1759–1782 (legacy 1761–1800)', 'WS作1759—1782年（旧行作1761—1800年）', ('Ogato', '奥加托')),
        ('R009932', 1782, 1819, YR, YR, PB, 'WS 1782–1819 (legacy 1800–1835)', 'WS作1782—1819年（旧行作1800—1835年）', ('Amado', '阿马多')),
        ('R009933', 1819, 1845, YR, YR, PB, 'WS 1819–1845 (legacy 1835–1845)', 'WS作1819—1845年（旧行作1835—1845年）', ('Damota', '达莫塔')),
        ('R009934', 1845, 1890, YR, YR, PB, 'Grandfather of Tona Gaga; to 1890 (WS, rulers.org, enwiki "Tona Gaga"; legacy to 1886)', '托纳·加加之祖父；至1890年（WS、rulers.org、英文维基《托纳·加加》；旧行至1886年）', ('Gobe', '戈贝')),
        ('R009936', 1890, 1894, YR, XA, CT, 'Refused tribute to Shewa; captured (November 1894), baptised Tekle Haymanot and made governor (enwiki, WS)', '拒向舍瓦纳贡；被俘（1894年11月），受洗名特克莱·海马诺特并受任总督（英文维基、WS）', None)]:
    kw = dict(name_en=ren[0], name_zh=ren[1]) if ren else {}
    chk(WOL, rid, s, e, cert, en, zh, KW, sp=sp, ep=ep, **kw)

# --- Jimma: WorldStatesmen and rulers.org, enwiki; horse names as the names in use
MO = 'title.moti'
for rid, s, e, sp, ep, cert, en, zh in [
        ('R016379', 1830, 1855, CA, YR, CT, 'Sana, son of Abba Magal of the Diggo; converted to Islam; horse name Abba Jifar', '萨纳，迪戈之阿巴·马加勒之子；改宗伊斯兰教；马名阿巴·吉法尔'),
        ('R016380', 1855, 1859, YR, YR, CT, 'Son of Abba Jifar I', '阿巴·吉法尔一世之子'),
        ('R016381', 1859, 1862, YR, YR, CT, 'WS and rulers.org', 'WS与rulers.org'),
        ('R016382', 1862, 1878, YR, YR, CT, 'Annexed Garo', '并加罗'),
        ('R016383', 1878, 1884, YR, YR, CT, 'Tulu, son of Abba Gomol; submitted to Menelik and paid tribute (1882–1884); reigned as a tributary until his death (1932)', '图卢，阿巴·戈莫尔之子；臣服孟尼利克并纳贡（1882—1884年）；此后为纳贡者在位至其卒（1932年）')]:
    chk(JIM, rid, s, e, cert, en, zh, MO, sp=sp, ep=ep)

# --- the new polities
for pid_, rows_ in [
    (LIM, [('Bofo', '博福', 1800, 1825, CA, YR, PB, 'Son of Boku; dominated the Limmu Oromo (1800–1802, Hassen); abdicated for his son (1825); horse name Abba Gomol', '博库之子；统御利穆奥罗莫人（1800—1802年，哈森）；让位于其子（1825年）；马名阿巴·戈莫尔', MO, {'alt_name_en': 'Abba Gomol', 'alt_name_zh': '阿巴·戈莫尔'}),
           ('Ibsa', '伊卜萨', 1825, 1861, YR, XA, CT, 'Horse name Abba Bagibo; made Islam the state religion; died 24 September 1861 (rulers.org)', '马名阿巴·巴吉博；以伊斯兰教为国教；1861年9月24日卒（rulers.org）', MO, {'alt_name_en': 'Abba Bagibo', 'alt_name_zh': '阿巴·巴吉博'}),
           ('Abba Bulgu', '阿巴·布尔古', 1861, 1882, YR, XA, PB, 'Son of Abba Bagibo, "untalented and fanatic" (enwiki); to the submission after Embabo (1882; WS and rulers.org to 1883)', '阿巴·巴吉博之子，“无才而偏执”（英文维基）；至恩巴博之战后之臣服（1882年；WS与rulers.org作至1883年）', MO, {})]),
    (GOM, [('Abba Boke', '阿巴·博凯', 1800, 1820, CA, CA, PB, 'Gained control of all Gomma but Qattu (Hassen: the first king); to 1820 (WS, rulers.org)', '控制除卡图外之全部戈马（哈森：首王）；至1820年（WS、rulers.org）', MO, {}),
           ('Abba Manno', '阿巴·曼诺', 1820, 1840, CA, CA, PB, 'Annexed Qattu and patronised Islam (enwiki c. 1820–1840; WS, rulers.org)', '并卡图并扶持伊斯兰教（英文维基约1820—1840年；WS、rulers.org）', MO, {}),
           ('Abba Boke II', '阿巴·博凯二世', 1840, 1886, CA, XA, DP, 'WS and rulers.org "18..–1886"; to the conquest by Beshah Aboye (1886)', 'WS与rulers.org作“18..—1886年”；至贝沙·阿布耶征服（1886年）', MO, {})]),
    (GUM, [('Jilcha', '吉尔恰', 1800, 1810, CA, YR, DP, 'To 1810 (WS, rulers.org)', '至1810年（WS、rulers.org）', MO, {}),
           ('Oncho Jilcha', '翁乔·吉尔恰', 1810, 1830, YR, YR, PB, 'Founder of the kingdom in Hassen\'s count (1810–1830); killed Tulu Gunji of Gera', '哈森所计之开国者（1810—1830年）；杀盖拉之图卢·贡吉', MO, {}),
           ('Jawe Oncho', '贾韦·翁乔', 1840, 1854, YR, YR, PB, 'Converted to Islam by merchants from Shewa and Begemder; 1830–1840 unknown (WS, rulers.org)', '由舍瓦与贝格姆德尔商人劝化改宗伊斯兰教；1830—1840年不详（WS、rulers.org）', MO, {}),
           ('Abba Dula', '阿巴·杜拉', 1854, 1879, YR, XA, PB, 'Horse name; to June 1879 (WS, rulers.org)', '马名；至1879年6月（WS、rulers.org）', MO, {}),
           ('Abba Jobir', '阿巴·乔比尔', 1879, 1885, XA, YR, PB, 'From June 1879; formed the Muslim League (1882) and sacked Jimma\'s capital; to Menelik\'s conquest (1885)', '1879年6月起；结穆斯林同盟（1882年）并劫掠吉马之都；至孟尼利克征服（1885年）', MO, {})]),
    (GER, [('Gunji', '贡吉', 1800, 1800, FL, FL, DP, '"A successful war leader who made himself king" (Hassen: c. 1835; WS and rulers.org list him before Tulu Gunji)', '“自立为王之得胜战事首领”（哈森：约1835年；WS与rulers.org列于图卢·贡吉之前）', MO, {}),
           ('Tulu Gunji', '图卢·贡吉', 1810, 1825, CA, CA, DP, 'Son of Gunji; killed by Oncho of Gumma (to "182.", WS, rulers.org)', '贡吉之子；为古马之翁乔所杀（至“182.”，WS、rulers.org）', MO, {}),
           ('Abba Baso', '阿巴·巴索', 1825, 1838, CA, YR, PB, 'Founder of a new line; deposed by his brother and exiled to Jimma (to 1838, WS, rulers.org)', '另立新系；为其弟所废，流放吉马（至1838年，WS、rulers.org）', MO, {}),
           ('Abba Rago', '阿巴·拉戈', 1838, 1848, YR, YR, PB, 'Brother of Abba Baso (WS, rulers.org)', '阿巴·巴索之弟（WS、rulers.org）', MO, {}),
           ('Abba Magal', '阿巴·马加勒', 1848, 1865, YR, CA, PB, 'Converted to Islam; Gera\'s greatest prosperity (Trimingham); to "186." (WS, rulers.org)', '改宗伊斯兰教；盖拉最盛之时（特里明厄姆）；至“186.”（WS、rulers.org）', MO, {}),
           ('Genne Fa', '根内·法', 1870, 1887, CA, XA, DP, 'Widow of Abba Magal, regent for their son, both taken prisoner to Jimma at the conquest (1887); "c. 1879 … (f)" in WS', '阿巴·马加勒之遗孀，为其子摄政，征服时（1887年）母子皆被俘至吉马；WS作“约1879 ……（女）”', MO, {'role': 'regent'})]),
    (KON, [('Gobe', '戈贝', 1800, 1837, CA, CA, PB, 'Founder; ninth descendant of Gose; married the sister of the Dawro king Hallälé (Haberland, enwiki)', '开国者；戈塞之第九代孙；娶达乌罗王哈莱莱之妹（哈伯兰，英文维基）', TT, {}),
           ('Käbe', '凯贝', 1837, 1845, CA, CA, PB, 'Son of Gobe; died childless (c. 1845/50)', '戈贝之子；无嗣而卒（约1845/50年）', TT, {}),
           ('Sigo', '西戈', 1845, 1875, CA, CA, PB, 'Son of Gobe; the Ela district seceded in his reign', '戈贝之子；其在位时埃拉区分离', TT, {}),
           ('Hatsyo', '哈特肖', 1875, 1889, CA, XA, PB, 'Son of Sigo; weak resistance to the Amhara invasion (1889); Sakallo, deposed 1893, reigned under Ethiopia', '西戈之子；对阿姆哈拉入侵抵抗无力（1889年）；1893年被废之萨卡洛于埃塞俄比亚治下在位', TT, {})]),
    (DAW, [('Hallala', '哈拉拉', 1775, 1835, CA, YR, DP, 'Hallälé (Haberland c. 1775–1835, in enwiki "Kingdom of Konta"; WS and rulers.org 1785–1835)', '哈莱莱（哈伯兰约1775—1835年，见英文维基《孔塔王国》；WS与rulers.org作1785—1835年）', TT, {}),
           ('Rashu Tagoje', '拉舒·塔戈杰', 1835, 1875, YR, YR, PB, 'Founder of a new dynasty (WS, rulers.org)', '新王朝之开创者（WS、rulers.org）', TT, {}),
           ('Sana', '萨纳', 1875, 1878, YR, YR, PB, 'WS and rulers.org', 'WS与rulers.org', TT, {}),
           ('Dado', '达多', 1878, 1881, YR, YR, PB, 'WS and rulers.org', 'WS与rulers.org', TT, {}),
           ('Gansa', '甘萨', 1881, 1889, YR, YR, PB, 'To the conquest (1889) (WS, rulers.org)', '至被征服（1889年）（WS、rulers.org）', TT, {})]),
    (LEQ, [('Bakare Godana', '巴卡雷·戈达纳', 1840, 1871, CA, YR, DP, 'Founder (c. 1801–1871); elected abba duula, set aside the gadaa leader Fido and founded the Nekemte market', '开国者（约1801—1871年）；当选战事首领，排斥加达首领菲多，立内凯姆特市集', MO, {}),
           ('Moroda Bakare', '莫罗达·巴卡雷', 1871, 1882, YR, XA, PB, 'Son of Bakare; conquered Gimbi and its neighbours; accepted Menelik\'s overlordship (1882) and governed under him to 1888/89 (WS)', '巴卡雷之子；征服金比及其邻地；接受孟尼利克宗主权（1882年），此后于其下治理至1888/89年（WS）', MO, {})])]:
    for en, zh, s, e, sp, ep, cert, nen, nzh, ti, kw in rows_:
        kw = dict(kw)
        role = kw.pop('role', 'monarch')
        add(pid_, en, zh, s, e, cert, nen, nzh, ti, sp=sp, ep=ep, role=role, **kw)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
GM = 'gov.mon'
SPANS = {HAR: [(1647, 1875, XA, XA), (1884, 1887, CA, XA)], IMA: [(1577, 1734, XA, CA)], AUS: [(1734, 1896, XA, XA)], ENN: [(1450, 1710, CA, CA)],
         KAF: [(1675, 1897, CA, XA)], WOL: [(1600, 1894, CA, XA)], JIM: [(1830, 1884, CA, XA)], LIM: [(1800, 1882, CA, XA)], GOM: [(1800, 1886, CA, XA)],
         GUM: [(1800, 1885, CA, XA)], GER: [(1800, 1887, CA, XA)], KON: [(1800, 1889, CA, XA)], DAW: [(1775, 1889, CA, XA)], LEQ: [(1840, 1882, CA, XA)]}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in SPANS[pid_]:
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
AT = {
    HAR: [('government_type', GM, '', 'Emirs of the house of Ali ibn Daud, whose decree was absolute, with a council of kabirs and a qadi chosen by the scholars', '阿里·伊本·达乌德家族之埃米尔，其令为绝对，设卡比尔议会与由学者推选之卡迪', CT),
          ('language', 'lang.harari', 'official', 'Harari, the language of the city and its documents', '哈勒尔语，城市与文书之语言', CT),
          ('language', 'lang.arabic', 'liturgical', 'Arabic of the courts, the Quran schools and the chronicles', '法庭、古兰经学校与编年史之阿拉伯语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Sunni Islam of the Shafi\'i school', '沙斐仪派逊尼伊斯兰教', CT),
          ('ethnic_group', 'eth.harari', 'ruling', 'The Harari of the walled city', '城墙内之哈勒尔人', CT),
          ('capital', 'place.harar', 'seat', 'Harar, "its sole capital"', '哈勒尔，“唯一之都”', CT)],
    IMA: [('government_type', GM, '', 'Imams of the house of Muhammad Gasa, with Harar under wazirs and emirs to 1647', '穆罕默德·加萨家族之伊玛目，1647年前哈勒尔由瓦齐尔与埃米尔治理', PB),
          ('language', 'lang.arabic', 'official', 'Arabic of the court and chronicles', '宫廷与编年史之阿拉伯语', PB),
          ('religion', 'rel.sunni_islam', 'official', 'Sunni Islam', '逊尼伊斯兰教', CT),
          ('ethnic_group', 'eth.harla', 'ruling', 'The Harla and the Harari followers of the imams', '哈尔拉人及伊玛目之哈勒尔追随者', PB),
          ('capital', 'place.aussa', 'seat', 'Aussa (Asaita) in the oasis of the lower Awash', '阿瓦什河下游绿洲之奥萨（阿萨伊塔）', CT)],
    AUS: [('government_type', GM, '', 'Sultans (amoyta) of the Mudaito dynasty with the silver baton', '持银杖之穆代托王朝苏丹（阿莫伊塔）', CT),
          ('language', 'lang.afar', 'official', 'Afar', '阿法尔语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Sunni Islam; the religious elite styled kabir', '逊尼伊斯兰教；宗教精英称卡比尔', CT),
          ('ethnic_group', 'eth.afar', 'ruling', 'The Mudaito clan of the Afar', '阿法尔之穆代托氏族', CT),
          ('capital', 'place.aussa', 'seat', 'Aussa (Asaita)', '奥萨（阿萨伊塔）', CT)],
    ENN: [('government_type', GM, '', 'A sacred king (hinnare-tato) chosen by the council (Mikretcho), whose decisions he could not veto', '由议会（米克雷乔）推立之神圣国王（欣纳雷塔托），不能否决其议', PB),
          ('language', 'lang.gonga', 'official', 'Gonga (Boro, Shinasha)', '贡加语（博罗语、希纳沙语）', PB),
          ('ethnic_group', 'eth.gonga', 'ruling', 'The Hinnare Bushasho royal clan', '欣纳雷布沙绍王族', PB),
          ('capital', 'place.yadare', 'seat', 'The royal residences of Yadare and Gowi', '亚达雷与戈维之王宫', PB)],
    KAF: [('government_type', GM, '', 'Kings (tato) with a council of state; styled emperor (Kafi Atio) from c. 1700', '设国务议会之国王（塔托）；约1700年起称皇帝（卡菲·阿蒂奥）', CT),
          ('language', 'lang.kafa', 'official', 'Kafa (Kefficho)', '卡法语（凯菲乔语）', CT),
          ('religion', 'rel.african_traditional', 'predominant', 'The cult of the deotos and spirit possession; Christian survivals of the 16th century', '德奥托斯崇拜与附灵；16世纪基督教之遗存', PB),
          ('ethnic_group', 'eth.kafficho', 'ruling', 'The Kafficho, kings from the Minjo clan', '卡菲乔人，国王出自明乔氏族', CT),
          ('capital', 'place.bonga', 'seat', 'Bonga, later Anderaccha with Bonga still important', '邦加，后为安德拉查，邦加仍重要', PB)],
    WOL: [('government_type', GM, '', 'Kings (kawo) of the Tigre dynasty', '提格雷王朝之国王（卡沃）', CT),
          ('language', 'lang.wolaytta', 'official', 'Wolaytta', '沃莱塔语', CT),
          ('religion', 'rel.african_traditional', 'predominant', 'Wolaita traditional religion; the Christian kingdom of Damot is tradition', '沃莱塔传统宗教；基督教之达莫特王国属传说', PB),
          ('ethnic_group', 'eth.wolaytta', 'ruling', 'The Wolaytta', '沃莱塔人', CT),
          ('capital', 'place.sodo', 'seat', 'The royal enclosures near Sodo and Mount Damota', '索多与达莫塔山附近之王庭', DP)],
    JIM: [('government_type', GM, '', 'Kings (moti) of the Diggo house, with appointed governors and palace officials', '迪戈家族之国王（莫蒂），设委任长官与宫廷官员', CT),
          ('language', 'lang.oromo', 'official', 'Oromo', '奥罗莫语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Islam from Abba Jifar I\'s conversion (1830)', '自阿巴·吉法尔一世改宗（1830年）起之伊斯兰教', CT),
          ('ethnic_group', 'eth.oromo', 'ruling', 'The Diggo clan of the Mecha Oromo', '马查奥罗莫之迪戈氏族', CT),
          ('capital', 'place.jiren', 'seat', 'Jiren beside the market of Hirmata (later Jimma)', '希尔马塔市场旁之吉仁（后称吉马）', CT)],
    LIM: [('government_type', GM, '', 'Kings styled supera, unlike the other Gibe kings', '称苏佩拉之国王，与其他吉贝诸王不同', PB),
          ('language', 'lang.oromo', 'official', 'Oromo', '奥罗莫语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Islam, the state religion under Abba Bagibo', '伊斯兰教，阿巴·巴吉博时为国教', CT),
          ('ethnic_group', 'eth.oromo', 'ruling', 'The Limmu Oromo', '利穆奥罗莫人', CT),
          ('capital', 'place.saqqa', 'seat', 'Saqqa', '萨卡', CT)],
    GOM: [('government_type', GM, '', 'Kings (moti) of the Awulyani dynasty', '阿乌利亚尼王朝之国王（莫蒂）', PB),
          ('language', 'lang.oromo', 'official', 'Oromo', '奥罗莫语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Islam, universal by 1841 (Harris)', '伊斯兰教，至1841年已普及（哈里斯）', CT),
          ('ethnic_group', 'eth.oromo', 'ruling', 'The Oromo of Gomma', '戈马之奥罗莫人', CT),
          ('capital', 'place.agaro', 'seat', 'Agaro', '阿加罗', CT)],
    GUM: [('government_type', GM, '', 'Kings (moti) of the house claiming descent from Adam', '自称亚当后裔之家族之国王（莫蒂）', PB),
          ('language', 'lang.oromo', 'official', 'Oromo', '奥罗莫语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Islam from Jawe\'s conversion; "a stronghold of Islam"', '自贾韦改宗起之伊斯兰教；“伊斯兰之堡垒”', PB),
          ('ethnic_group', 'eth.oromo', 'ruling', 'The Oromo of Gumma', '古马之奥罗莫人', CT)],
    GER: [('government_type', GM, '', 'Kings (moti; donacho in enwiki) of two successive lines', '先后两系之国王（莫蒂；英文维基作多纳乔）', PB),
          ('language', 'lang.oromo', 'official', 'Oromo', '奥罗莫语', CT),
          ('religion', 'rel.sunni_islam', 'official', 'Islam from Abba Magal\'s conversion, with Christian subjects', '自阿巴·马加勒改宗起之伊斯兰教，臣民中有基督徒', PB),
          ('ethnic_group', 'eth.oromo', 'ruling', 'The Oromo of Gera', '盖拉之奥罗莫人', CT),
          ('capital', 'place.chala', 'seat', 'Chala, later Chira', '查拉，后称奇拉', PB)],
    KON: [('government_type', GM, '', 'Kings (kati, tato) of the Gosana\'a dynasty with district officials and the sole right to pronounce death sentences', '戈萨纳王朝之国王（卡蒂、塔托），设区官，独掌死刑之权', PB),
          ('language', 'lang.ta_ne_omotic', 'official', 'Konta, an Ometo (North Omotic) language', '孔塔语，奥梅托（北奥摩）语', PB),
          ('religion', 'rel.african_traditional', 'official', 'The sacred kingship of the sun-born Gose', '日生之戈塞之神圣王权', PB),
          ('ethnic_group', 'eth.omotic_peoples', 'ruling', 'The Konta and the Gosana\'a lineages', '孔塔人与戈萨纳诸支系', PB)],
    DAW: [('government_type', GM, '', 'Kings (tato) of two successive dynasties', '先后两个王朝之国王（塔托）', PB),
          ('language', 'lang.ta_ne_omotic', 'official', 'Dawro, an Ometo (North Omotic) language', '达乌罗语，奥梅托（北奥摩）语', PB),
          ('religion', 'rel.african_traditional', 'official', 'Dawro traditional religion', '达乌罗传统宗教', PB),
          ('ethnic_group', 'eth.omotic_peoples', 'ruling', 'The Dawro', '达乌罗人', PB)],
    LEQ: [('government_type', GM, '', 'Hereditary rulers (moti) of Bakare\'s house in place of the gadaa assembly', '巴卡雷家族之世袭统治者（莫蒂），取代加达大会', PB),
          ('language', 'lang.oromo', 'official', 'Oromo', '奥罗莫语', CT),
          ('religion', 'rel.african_traditional', 'official', 'Oromo traditional religion; Moroda accepted Christianity', '奥罗莫传统宗教；莫罗达接受基督教', PB),
          ('ethnic_group', 'eth.oromo', 'ruling', 'The Leqa Oromo of the Maya lineage', '玛雅支系之莱卡奥罗莫人', CT),
          ('capital', 'place.nekemte', 'seat', 'Nekemte', '内凯姆特', CT)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (HAR, 'alternative', 'Harar Emirate', '哈勒尔埃米尔国', 1647, 1875, 'enwiki', '英文维基'),
        (IMA, 'alternative', 'Imamate of Awsa', '奥萨伊玛目国', 1577, 1734, 'The Afar spelling (enwiki)', '阿法尔拼法（英文维基）'),
        (AUS, 'alternative', 'Awsa', '奥萨', 1734, 1896, 'The Afar spelling (WorldStatesmen)', '阿法尔拼法（WorldStatesmen）'),
        (AUS, 'alternative', 'Afar Sultanate', '阿法尔苏丹国', 1734, 1896, 'enwiki', '英文维基'),
        (ENN, 'alternative', 'Enarya', '恩纳利亚', 1450, 1710, 'Also Innarya; Hinnario in Gonga (enwiki)', '亦作因纳利亚；贡加语作欣纳里奥（英文维基）'),
        (KAF, 'alternative', 'Kafa', '卡法', 1675, 1897, 'WorldStatesmen', 'WorldStatesmen'),
        (JIM, 'alternative', 'Jimma Abba Jifar', '吉马·阿巴·吉法尔', 1830, 1884, 'After the horse name of its first king (enwiki)', '因首王之马名而得名（英文维基）'),
        (LIM, 'alternative', 'Limu-Enarya', '利穆—恩纳利亚', 1800, 1882, 'WorldStatesmen', 'WorldStatesmen'),
        (GOM, 'alternative', 'Goma', '戈马', 1800, 1886, 'WorldStatesmen', 'WorldStatesmen'),
        (GUM, 'alternative', 'Guma', '古马', 1800, 1885, 'WorldStatesmen', 'WorldStatesmen'),
        (KON, 'alternative', 'Gobo', '戈博', 1800, 1889, 'The Kaffa name, after the founder (enwiki)', '卡法人之称，得名于开国者（英文维基）'),
        (DAW, 'alternative', 'Kullo', '库洛', 1775, 1889, 'The Amharic name (enwiki "Kingdom of Konta")', '阿姆哈拉语之称（英文维基《孔塔王国》）'),
        (LEQ, 'alternative', 'Leqa Naqamte', '莱卡纳卡姆特', 1840, 1882, 'WorldStatesmen', 'WorldStatesmen')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    HAR: [(5, 1680, 'the walled city and the Harari uplands', '城墙之城与哈勒尔高地', 0.05, 1680, *NF),
          (5, 1740, 'the same', '疆土同前', 0.05, 1740, *NF),
          (5, 1820, 'the same, with garads as far as Dawaro', '疆土同前，加拉德远至达瓦罗', 0.05, 1820, *NF),
          (5, 1865, 'the same', '疆土同前', 0.05, 1865, *NF),
          (5, 1885, 'the city and its hinterland', '城市及其腹地', 0.05, 1885, *NF)],
    IMA: [(20, 1600, 'the Aussa oasis, the Harar uplands and the road to Zeila', '奥萨绿洲、哈勒尔高地与通泽拉之路', 0.15, 1600, *NF),
          (10, 1660, 'the Aussa oasis', '奥萨绿洲', 0.05, 1660, *NF),
          (8, 1700, 'the Aussa oasis', '奥萨绿洲', 0.04, 1700, *NF)],
    AUS: [(40, 1770, 'Aussa and the Danakil lowlands of its clans', '奥萨及其诸部之达纳基勒低地', 0.1, 1770, *NF),
          (40, 1830, 'the same', '疆土同前', 0.1, 1830, *NF),
          (77, 1880, 'enwiki\'s total area (76,868 km²)', '英文维基所载总面积（76,868平方公里）', 0.15, 1880, *NF)],
    ENN: [(20, 1500, 'the Gibe region north of the Gojeb', '戈杰布河以北之吉贝地区', 0.2, 1500, *NF),
          (15, 1620, 'the same, less the land lost to the Sadacha (1594)', '疆土同前，减去失于萨达查之地（1594年）', 0.15, 1620, *NF),
          (8, 1680, 'the remnant around Gibe Ennarea', '吉贝恩纳雷亚周围之残余', 0.1, 1680, *NF)],
    KAF: [(15, 1700, 'Kaffa south of the Gojeb with the Gimira states', '戈杰布河以南之卡法及吉米拉诸国', 0.2, 1700, *NF),
          (25, 1800, 'Kaffa at its greatest extent', '极盛时之卡法', 0.25, 1800, *NF),
          (20, 1850, 'Kaffa between the Gojeb and the Omo', '戈杰布河与奥莫河间之卡法', 0.25, 1850, *NF),
          (20, 1885, 'the same', '疆土同前', 0.25, 1885, *NF)],
    WOL: [(5, 1680, 'the Wolaita highlands (the modern zone is 4.5 thousand km²)', '沃莱塔高地（今州4.5千平方公里）', 0.1, 1680, *NF),
          (5, 1800, 'the same', '疆土同前', 0.15, 1800, *NF),
          (5, 1880, 'the same', '疆土同前', 0.2, 1880, 'Wolaita oral tradition counts 118,000 dead in the war of 1894; no census', '沃莱塔口传称1894年之战死者十一万八千；无普查')],
    JIM: [(5, 1845, 'Jimma with Badi-Folla', '吉马及巴迪—福拉', 0.1, 1845, *NF),
          (8, 1875, 'with Garo and part of Yamma', '连同加罗与亚马之一部', 0.15, 1875, *NF)],
    LIM: [(4, 1840, 'the kingdom between Jimma, Gomma and Gumma', '吉马、戈马与古马之间之王国', 0.1, 1840, 'about 100,000 before the plague of the late 1840s (Abir), 40,000 in 1880', '19世纪40年代末瘟疫前约十万（阿比尔），1880年四万')],
    GOM: [(2, 1850, 'roughly the modern Gomma woreda', '约当今戈马县', 0.016, 1850, 'about 15,000–16,000 in 1880 (enwiki)', '1880年约一万五千至一万六千（英文维基）')],
    GUM: [(3, 1850, 'roughly the modern Gechi, Borecha and Didessa woredas', '约当今格奇、博雷恰与迪德萨诸县', 0.05, 1850, 'about 50,000 in 1880 (enwiki)', '1880年约五万（英文维基）')],
    GER: [(2, 1850, 'roughly the modern Gera woreda', '约当今盖拉县', 0.016, 1850, 'about 15,000–16,000 in 1880 (enwiki)', '1880年约一万五千至一万六千（英文维基）')],
    KON: [(3, 1850, 'between the Omo and the Gojeb, less Koysha after c. 1837', '奥莫河与戈杰布河之间，约1837年后减科伊沙', 0.05, 1850, *NF)],
    DAW: [(4, 1830, 'the modern Dawro area west of the Omo', '奥莫河以西今达乌罗地区', 0.1, 1830, *NF)],
    LEQ: [(10, 1875, 'eastern Wellega from Nekemte to Gimbi', '东沃莱加，自内凯姆特至金比', 0.1, 1875, *NF)]}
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
ev('Secession of Harar from Aussa', '哈勒尔脱离奥萨', 'evt.independence', 1647, 1647, [(HAR, 'party', ST_), (IMA, 'affected', PH_)],
   'The Harari refused Imam Umar Din of Aussa as their ruler; Ali ibn Daud took the throne after Emir Ahmed\'s ten days and founded the Emirate of Harar.',
   '哈勒尔人拒奉奥萨之伊玛目奥马尔丁；埃米尔艾哈迈德在位十日后阿里·伊本·达乌德即位，建立哈勒尔酋长国。', SRC[HAR], certainty=CT)
ev('Egyptian invasion of Harar', '埃及入侵哈勒尔', 'evt.invasion', 1875, 1875, [(HAR, 'affected', EN_), (EGY, 'party', '')],
   'Muhammad Rauf Pasha led 1,200 men from Zeila and seized Harar without opposition (11 October 1875); Emir Muhammad ceded his powers to the Khedive and was killed on 26 October.',
   '穆罕默德·拉乌夫帕夏率一千二百人自泽拉出发，未遇抵抗夺取哈勒尔（1875年10月11日）；埃米尔穆罕默德将权力让与赫迪夫，10月26日遇害。', SRC[HAR], certainty=CT, wikidata='Q109534457')
ev('Egyptian evacuation of Harar', '埃及撤出哈勒尔', 'evt.restoration', 1884, 1885, [(HAR, 'party', ST_)],
   'Under the agreement of 1884 the Egyptian and British forces withdrew from Harar, leaving Abdullahi, son of the former emir, as ruler with a few hundred rifles and some cannon (evacuation completed 1885).',
   '依1884年之协议，埃及与英国军队撤出哈勒尔，留前埃米尔之子阿卜杜拉希为统治者，予步枪数百与火炮数门（1885年撤离完毕）。', SRC[HAR], certainty=CT)
ev('Battle of Chelenqo', '切莱恩科之战', 'evt.battle', 1887, 1887, [(HAR, 'party', EN_), (SHK, 'party', '')],
   'Menelik of Shewa defeated Emir Abdullahi\'s army at Chelenqo and entered Harar (January 1887), ending the emirate.',
   '舍瓦之孟尼利克于切莱恩科败埃米尔阿卜杜拉希之军，进入哈勒尔（1887年1月），酋长国遂亡。', SRC[HAR], certainty=CT, wikidata='Q2888306')
ev('Mudaito conquest of Aussa', '穆代托征服奥萨', 'evt.invasion', 1725, 1734, [(IMA, 'affected', EN_), (AUS, 'party', ST_)],
   'The Mudaito Afar and their Harla allies invaded Aussa (26 September 1725), burnt it and defeated Imam Salman\'s soldiers; by 1734 Kedafo prevailed over the imamate and founded the Mudaito dynasty.',
   '穆代托阿法尔人及其哈尔拉盟友入侵奥萨（1725年9月26日），焚之并败伊玛目萨勒曼之军；至1734年卡达福胜伊玛目国，建立穆代托王朝。', SRC[AUS], end_precision=YR)
ev('Battle of Darma', '达尔马之战', 'evt.battle', 1834, 1834, [(AUS, 'party', '')],
   'Sultan Hanfadhe Aydahis decisively defeated the Harla and the remaining Imamate factions at Darma, consolidating Mudaito control of Aussa.',
   '苏丹汉法泽·艾达希斯于达尔马大败哈尔拉人与残余之伊玛目派，巩固穆代托对奥萨之控制。', SRC[AUS])
ev('Battle of Arraddó', '阿拉多之战', 'evt.battle', 1896, 1896, [(AUS, 'party', EN_), (ETH, 'party', '')],
   'Welde Giyorgis Aboye invaded Aussa and defeated Sultan Mahammad Hanfadhe (January 1896); Aussa became a tributary under Menelik\'s indirect rule.',
   '韦尔德·吉约尔吉斯·阿博耶入侵奥萨，败苏丹穆罕默德·汉法泽（1896年1月）；奥萨成为孟尼利克间接统治下之纳贡国。', SRC[AUS])
ev('Conversion of Ennarea', '恩纳雷亚之皈依', 'evt.conversion', 1588, 1588, [(ENN, 'party', PH_), (ETH, 'party', '')],
   'As the Oromo took Ennarea (1588), Emperor Sarsa Dengel came south of the Abay and King Badancho was baptised, building churches and rewarding converts.',
   '奥罗莫人取恩纳雷亚之际（1588年），皇帝萨尔萨·丹格尔南渡阿拜河，巴丹乔王受洗，建教堂并厚赏皈依者。', SRC[ENN], start_precision=CA, end_precision=CA)
ev('Iyasu I\'s expedition to Ennarea', '伊亚苏一世远征恩纳雷亚', 'evt.invasion', 1704, 1704, [(ENN, 'party', ''), (KAF, 'affected', ''), (ETH, 'party', '')],
   'Emperor Iyasu I campaigned south of the Abay to Gonga on the Gibe, where he met two rival claimants of the crumbling kingdom; Kaffa was pushed back to the Gojeb.',
   '皇帝伊亚苏一世南渡阿拜河至吉贝河畔之贡加，遇该衰败王国之两名对立王位争夺者；卡法被逐回戈杰布河。', SRC[ENN])
ev('Kaffa clan\'s accession in Ennarea', '卡法氏族入主恩纳雷亚', 'evt.succession', 1645, 1645, [(ENN, 'party', PH_)],
   'In the mid-17th century the royal clan of Kaffa seized power in Ennarea (Gamma Kegotchi, Gah Nechotchi and Gawo Serotchi), and Kaffa and Sheka became independent of Ennarea.',
   '17世纪中叶卡法王族夺取恩纳雷亚之权（加马·凯戈奇、加·内乔奇与加沃·塞罗奇），卡法与谢卡遂脱离恩纳雷亚而独立。', SRC[ENN], certainty=DP, start_precision=CA, end_precision=CA)
ev('End of Umar Din\'s imamate', '奥马尔丁伊玛目统治之终', 'evt.succession', 1672, 1672, [(IMA, 'party', PH_)],
   'Imam Umar Din, the last imam of the enwiki table, died (1672); "his Imamate was destroyed by the Mudaito Afars and Harlas", and Aussa declined under the imams of Gara.',
   '伊玛目奥马尔丁（英文维基表中末位伊玛目）卒（1672年）；“其伊玛目国为穆代托阿法尔人与哈尔拉人所毁”，奥萨于加拉诸伊玛目治下衰落。', SRC[IMA], certainty=DP)
ev('Sadacha conquest of Ennarea', '萨达查征服恩纳雷亚', 'evt.invasion', 1710, 1710, [(ENN, 'affected', EN_)],
   'The Sadacha Oromo overran Ennarea under its king Shisafotchi, who led an exodus south of the Gojeb into Kaffa.',
   '萨达查奥罗莫人攻陷希萨福奇王治下之恩纳雷亚，其率众南渡戈杰布河入卡法。', SRC[ENN], start_precision=CA, end_precision=CA)
ev('Conquest of Kaffa', '卡法之征服', 'evt.annexation', 1897, 1897, [(KAF, 'affected', EN_), (ETH, 'party', '')],
   'Ras Welde Giyorgis, Ras Damisse and Abba Jifar II of Jimma invaded Kaffa from Konta (from March 1897) with an army of 31,000; Gaki Sherocho, captured on 10–11 September, was taken in silver chains to Ankober and Addis Ababa.',
   '拉斯韦尔德·吉约尔吉斯、拉斯达米塞与吉马之阿巴·吉法尔二世率三万一千之军自孔塔入卡法（1897年3月起）；加基·谢罗乔于9月10—11日被俘，以银链押至安科贝尔与亚的斯亚贝巴。', SRC[KAF], certainty=CT)
ev('Conquest of Wolaita', '沃莱塔之征服', 'evt.annexation', 1894, 1894, [(WOL, 'affected', EN_), (ETH, 'party', '')],
   'Menelik II marched on Wolaita when Tona Gaga refused tribute; after "one of the bloodiest campaigns of the whole period of expansion" (Bahru Zewde) Tona Gaga was captured on Mount Damota (November 1894).',
   '托纳·加加拒贡，孟尼利克二世进军沃莱塔；经“整个扩张时期最血腥之战役之一”（巴赫鲁·泽乌德）后，托纳·加加于达莫塔山被俘（1894年11月）。', SRC[WOL])
ev('War over Badi-Folla', '巴迪—福拉之战', 'evt.war', 1839, 1847, [(JIM, 'party', ''), (LIM, 'party', '')],
   'Abba Jifar I of Jimma and Abba Bagibo of Limmu-Ennarea fought over Badi-Folla on the Kaffa caravan route (1839–1841), made peace by a marriage (1841), and Jimma conquered the district (1847), drawing the trade away from Saqqa.',
   '吉马之阿巴·吉法尔一世与利穆—恩纳雷亚之阿巴·巴吉博争夺卡法商路上之巴迪—福拉（1839—1841年），以联姻议和（1841年），吉马终取其地（1847年），贸易遂离萨卡。', SRC[JIM])
ev('Submission of Abba Jifar II', '阿巴·吉法尔二世之臣服', 'evt.treaty', 1882, 1884, [(JIM, 'party', EN_), (SHK, 'party', '')],
   'On his mother Gumiti\'s advice Abba Jifar II submitted to Menelik of Shewa and agreed to pay tribute, keeping his internal government (1882–1884).',
   '阿巴·吉法尔二世从其母古米蒂之劝，臣服舍瓦之孟尼利克，允诺纳贡，保有内政（1882—1884年）。', SRC[JIM])
ev('Muslim League of the Gibe', '吉贝穆斯林同盟', 'evt.treaty', 1882, 1882, [(GUM, 'party', ''), (GOM, 'party', ''), (LIM, 'party', ''), (JIM, 'party', '')],
   'Abba Jobir of Gumma persuaded the kings of Limmu-Ennarea, Gomma and Jimma to form a "Muslim League" against the Macha Oromo; it failed, and Gumma then sacked Jimma\'s capital.',
   '古马之阿巴·乔比尔劝利穆—恩纳雷亚、戈马与吉马诸王结成“穆斯林同盟”以抗马查奥罗莫人；同盟失败，古马继而劫掠吉马之都。', SRC[GUM])
ev('Conquest of the western Gibe kingdoms', '西吉贝诸王国之征服', 'evt.annexation', 1885, 1887, [(GUM, 'affected', EN_), (GOM, 'affected', EN_), (GER, 'affected', EN_), (ETH, 'party', '')],
   'Menelik\'s generals conquered Gumma (1885), Gomma (1886, Beshah Aboye) and Gera (1887, Besha Abua, who took the regent Genne Fa and her son to Jimma).',
   '孟尼利克之将领征服古马（1885年）、戈马（1886年，贝沙·阿布耶）与盖拉（1887年，贝沙·阿布阿，将摄政根内·法及其子押至吉马）。', SRC[GUM], end_precision=XA)
ev('Conquest of Konta and Dawro', '孔塔与达乌罗之征服', 'evt.annexation', 1889, 1889, [(KON, 'affected', EN_), (DAW, 'affected', EN_), (ETH, 'party', '')],
   'Menelik\'s cousin Welde Giyorgis campaigned through Konta and Kullo (Dawro), with Abba Jifar II of Jimma, and both kingdoms were incorporated (1889).',
   '孟尼利克之堂弟韦尔德·吉约尔吉斯偕吉马之阿巴·吉法尔二世征伐孔塔与库洛（达乌罗），两国并入（1889年）。', SRC[KON])
ev('Submission of Moroda Bakare', '莫罗达·巴卡雷之臣服', 'evt.treaty', 1882, 1882, [(LEQ, 'party', EN_), (SHK, 'party', '')],
   'Moroda Bakare of Leqa Neqemte peacefully accepted the overlordship of Menelik of Shewa, securing special autonomy for his house.',
   '莱卡内凯姆特之莫罗达·巴卡雷和平接受舍瓦之孟尼利克之宗主权，为其家族取得特别自治。', SRC[LEQ])
d.link_event('E07102', LIM, 'affected', EN_, source=SRC[LIM])        # Battle of Embabo, 1882
d.link_event('E06293', AUS, 'party', '', source=SRC[AUS])            # Ethiopian–Egyptian War (Munzinger's column destroyed, 1875)
d.link_event('E05633', AUS, 'affected', '', source=SRC[AUS])         # First Italo-Ethiopian War (the Arraddó campaign)

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests (D4–D6 a) and the notes of X1416 and X1418
XS = []
XS.append(d.add_exclusion(name_en='Omotic kingdoms of the south-west without a dated succession (Garo or Bosha, Sheka, Yamma or Janjero, Gimirra, Amarro, Kambata, the Gamo kingdoms; c. 1500–1898)',
    name_zh='无有年代继承之西南奥摩诸王国（加罗即博沙、谢卡、亚马即扬杰罗、吉米拉、阿马罗、坎巴塔、加莫诸王国；约1500—1898年）', start=1500, end=1898,
    start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='defer', related_polity_id=KAF, source=X2(W, JMW, OMW, WSB, RUL),
    reason_en='Tested on I4 and V1–V3 (S322 C025; S325 D4 a): kingdoms beside Kaffa that the Ethiopian records name from Yeshaq I (Garo as "Bosge"; Yamma '
              'in his victory song; Kambata in his chronicles) and that were conquered by Jimma or Menelik between the 1870s and 1898. No dated '
              'succession could be fixed: WorldStatesmen\'s and rulers.org\'s lists of Bosha (1690–1883) and Sheka (1670–1898) run in steps of 20–35 '
              'years, a reconstruction that Haberland\'s work on Konta shows to be unreliable for the south; Yamma (Janjero), Gimirra and Amarro have '
              'undated lists; the ends conflict (Garo: conquered by Abba Gomol of Jimma, 1862–1878, in enwiki, against 1883 in WorldStatesmen); the Woma '
              'of Kambata and the Gamo kati are named without dates. Deferred to the Stage 3 close (V40), to be decided with Lange, History of the '
              'Southern Gonga (1982), Haberland\'s Frobenius Institute studies and Orent on Kaffa; Garo and Sheka from WorldStatesmen\'s lists are the '
              'alternative (D4 b) (S325)',
    reason_zh='依I4与V1—V3检验（S322 C025；S325 D4 a）：卡法周边诸王国，埃塞俄比亚记载自耶沙克一世起即见其名（加罗作“博斯格”；亚马见其凯歌；坎巴塔见其编年史），19世纪70年代至1898年间'
              '为吉马或孟尼利克征服。无法确定有年代之继承：WorldStatesmen与rulers.org所列博沙（1690—1883年）与谢卡（1670—1898年）王表以20—35年为一代，哈伯兰对孔塔之研究表明此类重建'
              '于南方不可靠；亚马（扬杰罗）、吉米拉与阿马罗之王表无年代；终止年代相抵（加罗：英文维基作吉马之阿巴·戈莫尔1862—1878年间征服，WorldStatesmen作1883年）；坎巴塔之沃马与加莫'
              '之卡蒂仅有名号而无年代。暂缓至第三阶段收尾（V40），以朗格《南贡加史》（1982年）、哈伯兰之弗罗贝尼乌斯研究所诸研究及奥伦特关于卡法之研究定之；依WorldStatesmen之王表增补加罗'
              '与谢卡为另一方案（D4 b）（S325）'))
XS.append(d.add_exclusion(name_en='Afar sultanates of the Gulf of Tadjoura (Tadjoura, Gobaad, Rahayta; c. 1800–1885)', name_zh='塔朱拉湾之阿法尔诸苏丹国（塔朱拉、戈巴德、拉海塔；约1800—1885年）',
    start=1800, end=1885, start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='defer', related_polity_id=AUS, source=X2(W, MSW, WSB, AUW),
    reason_en='Tested on I4 and under R4 (S322 C045; S325 D5 a): WorldStatesmen gives dated sultans from c. 1800 for Tadjoura (the Dardar; Mandaytu c. 1800–1820, '
              'Ad\'allom Muhammad 1821–1859), from 1830 for Gobaad (the Debne sultanate, "tributary to Awsa") and from 1862 for Rahayta, and the protection '
              'treaties: Italy with Rahayta (20 September 1880), France with Tadjoura (24 June / 21 September 1884, with the cession of Sagallo), Gobaad '
              '(2 February 1885) and Rahayta (10 January 1885). But the sultan of Tadjoura\'s "actual authority did not stretch beyond Lake Assal" (enwiki), '
              'the Mudaito of Aussa invaded Tadjoura and killed its rulers (1814), Haji Sharmarke of Zeila collected tribute from it (1840s–1850s), and '
              'Gobaad\'s tribute to Aussa is undated: I1 against Aussa and Zeila, and the year each protecting power first acted (R4 a), cannot be settled '
              'from the sources read. Deferred to B9, with French Somaliland and Italian Eritrea (Morin, Dictionnaire historique afar, 2003); Tadjoura '
              'added now (c. 1800–1884) is the alternative (D5 b) (S325)',
    reason_zh='依I4及R4检验（S322 C045；S325 D5 a）：WorldStatesmen列塔朱拉（达尔达尔；曼代图约1800—1820年、阿达洛姆·穆罕默德1821—1859年）自约1800年起、戈巴德（德布内苏丹国，“向奥萨纳贡”）'
              '自1830年起、拉海塔自1862年起之有年代苏丹，以及保护条约：意大利与拉海塔（1880年9月20日），法国与塔朱拉（1884年6月24日／9月21日，割让萨加洛）、戈巴德（1885年2月2日）'
              '及拉海塔（1885年1月10日）。然塔朱拉苏丹之“实际权力不出阿萨勒湖”（英文维基），奥萨之穆代托人曾侵塔朱拉、杀其统治者（1814年），泽拉之哈吉·沙尔马克向其征贡'
              '（19世纪40—50年代），戈巴德向奥萨纳贡之年代不详：相对奥萨与泽拉之I1，及各保护国首次据约行事之年（R4 a），均无法据所读资料确定。暂缓至B9，与法属索马里兰及意属厄立特里亚'
              '同处理（莫兰《阿法尔历史辞典》，2003年）；即增补塔朱拉（约1800—1884年）为另一方案（D5 b）（S325）'))
XS.append(d.add_exclusion(name_en='Leqa Qellem under Jote Tulu (c. 1870–1882)', name_zh='乔特·图卢治下之莱卡盖莱姆（约1870—1882年）', start=1870, end=1882,
    start_precision=CA, end_precision=CA, region_id='reg.east_africa', outcome='defer', related_polity_id=LEQ, source=X2(W, LQW, WSB, RUL),
    reason_en='Tested on I4 and V3 (S322 C058; S325 D6 a): the western Leqa state of Qellem, "a dyadic-like state" with Neqemte (enwiki), founded before 1870 '
              'and ruled by Jote Tulu until it passed to Shewa in the 1880s (WorldStatesmen and rulers.org: "188."); one ruler, no dated founding and no '
              'article of its own. Its founding, extent and the year its wars needed Shewa\'s leave cannot be settled from the sources read: deferred to '
              'the Stage 3 close (V40), with Triulzi\'s and Tesema Ta\'a\'s studies of Wellega (S325)',
    reason_zh='依I4与V3检验（S322 C058；S325 D6 a）：莱卡西部之盖莱姆国，与内凯姆特为“近乎二元之国家”（英文维基），1870年前建立，由乔特·图卢统治，19世纪80年代归于舍瓦（WorldStatesmen与'
              'rulers.org：“188.”）；仅一位统治者，无有年代之建立，亦无专条。其建立、疆域及其战事须经舍瓦许可之年，均无法据所读资料确定：暂缓至第三阶段收尾（V40），以特里乌尔齐与'
              '特塞马·塔阿关于沃莱加之研究定之（S325）'))
XS.append(d.add_exclusion(name_en='Later garads of Hadiya (17th century) and the garadate of Qabeena under Hassan Enjamo (c. 1875–1889)', name_zh='哈迪亚之后期加拉德（17世纪）与哈桑·恩贾莫治下之卡贝纳加拉德国（约1875—1889年）',
    start=1600, end=1889, start_precision=CE, end_precision=XA, region_id='reg.east_africa', outcome='i4', related_polity_id=ETH, source=X2(W, LQW, JMW),
    reason_en='Tested on I4 (the notes of X1416; S325 D6 a): the Hadiya garads who defeated Susenyos in the 17th century (Sidi Mohammed) are known as rebels '
              'in a province of the empire, with no succession; Hassan Enjamo, last garad of Qabeena and son of the chief Walga Mooe, built a Muslim state '
              'between the Omo and the Awash that Islamised much of Hadiya by 1876 and resisted Shewa from 1886 until Ras Gobana defeated it (1889); its '
              'extent rests on later tradition (Lapiso Gedelebo) and no second ruler of it is dated. No two successive rulers (I4) (S325)',
    reason_zh='依I4检验（X1416之说明；S325 D6 a）：17世纪败苏塞尼奥斯之哈迪亚加拉德（西迪·穆罕默德）仅知为帝国一省之叛者，无继承可考；卡贝纳末代加拉德、首领瓦尔加·莫埃之子哈桑·恩贾莫'
              '于奥莫河与阿瓦什河间建立穆斯林国家，至1876年使哈迪亚大部伊斯兰化，1886年起抗舍瓦，至拉斯戈巴纳败之（1889年）；其疆域据后世传说（拉皮索·格德莱博），且无第二位有年代之统治者。'
              '无两位相继之统治者（I4）（S325）'))
XS.append(d.add_exclusion(name_en='Dankali kings after 1620 (c. 1620–1700)', name_zh='1620年后之丹卡利诸王（约1620—1700年）', start=1620, end=1700,
    start_precision=XA, end_precision=CA, region_id='reg.east_africa', outcome='i5_v1', related_polity_id=ETH, source=X2(W, LQW),
    reason_en='Tested on V1 (the notes of X1418; S325 D6 a): Kamil, overthrown by his brother Sahim (or by Sahim\'s son), went to Susenyos\'s camp at Dehana '
              '(1620); the emperor crowned him, gave him men to regain his kingdom and fixed his tribute at half of his taxes, and members of his family were '
              'brought up at court. Lobo (1625) found a ruler "always loyal and obedient to what the Emperor ordered him to do"; Khodja Murad (1689, 1697) '
              'describes Baylul as a fief of the emperor whose king left his children as pledges. The overlord restored and held the ruler (V1) (S325)',
    reason_zh='依V1检验（X1418之说明；S325 D6 a）：卡米勒为其弟萨希姆（或萨希姆之子）所逐，往苏塞尼奥斯于德哈纳之营（1620年）；皇帝为之加冕，予兵复国，定其贡为税收之半，其家族成员养于宫中。'
              '洛博（1625年）见其君“始终忠顺于皇帝之命”；霍贾·穆拉德（1689年、1697年）称拜卢勒为皇帝之封地，其王以子女为质。宗主复立并控制其君（V1）（S325）'))
XS.append(d.add_exclusion(name_en='Dizi chiefdoms of Maji (c. 1700–1898)', name_zh='马吉之迪齐诸酋邦（约1700—1898年）', start=1700, end=1898,
    start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='i4', related_polity_id=KAF, source=X2(W, OMW),
    reason_en='Recorded (S322 C044; S325 D6 a): nineteen to over twenty small hereditary chiefdoms of the Dizi in the Maji highlands "with no single king or '
              'paramount ruler", some with their own rain ritual and others depending on a senior chief, incorporated into Ethiopia in 1898; known from '
              '20th-century fieldwork (Haberland, Deguchi) with titles but no dated rulers (I4; each chiefdom a small unit) (S325)',
    reason_zh='记录（S322 C044；S325 D6 a）：马吉高地迪齐人十九至二十余个世袭小酋邦，“无单一国王或最高统治者”，或自行祈雨，或依赖较尊之酋长，1898年并入埃塞俄比亚；仅见于20世纪田野调查'
              '（哈伯兰、出口晶），有称号而无有年代之统治者（I4；各酋邦皆为小单位）（S325）'))

# ------------------------------------------------------------------ 10. relations
for a_, b_, t_, s_, e_, c_, nen, nzh in [
        (HAR, IMA, 'split_from', '1647', '', CT, 'The Harari refused Imam Umar Din and broke away (1647)', '哈勒尔人拒奉伊玛目奥马尔丁而分离（1647年）'),
        (HAR, SHK, 'merged_into', '1887', '', CT, 'Conquered by Menelik of Shewa after Chelenqo (1887)', '切莱恩科之战后为舍瓦之孟尼利克征服（1887年）'),
        (ENN, ETH, 'vassal_of', '1450', '1704', PB, 'Tribute of gold, slaves and cattle to the emperors from Yeshaq I to Iyasu I\'s expedition', '自耶沙克一世至伊亚苏一世远征向诸帝贡金、奴隶与牛'),
        (KAF, ETH, 'merged_into', '1897', '', CT, 'Conquered (1897) and held as a fief by Welde Giyorgis to 1914', '被征服（1897年），为韦尔德·吉约尔吉斯之封地至1914年'),
        (WOL, KAF, 'vassal_of', '1830', '1845', PB, 'A tributary of Kaffa by 1830 (enwiki); the end of the tribute is not dated', '1830年前沦为卡法之纳贡国（英文维基）；纳贡终止之年不详'),
        (WOL, ETH, 'merged_into', '1894', '', CT, 'Conquered by Menelik II (1894)', '为孟尼利克二世征服（1894年）'),
        (JIM, SHK, 'merged_into', '1884', '', CT, 'Abba Jifar II\'s submission and tribute to Shewa (1882–1884); annexed by Ethiopia in 1932', '阿巴·吉法尔二世臣服并向舍瓦纳贡（1882—1884年）；1932年为埃塞俄比亚兼并'),
        (LIM, SHK, 'merged_into', '1882', '', CT, 'Secured for Shewa by Ras Gobana after Embabo (1882)', '恩巴博之战后拉斯戈巴纳为舍瓦取之（1882年）'),
        (GUM, ETH, 'merged_into', '1885', '', PB, 'Conquered by Menelik (1885)', '为孟尼利克征服（1885年）'),
        (GOM, ETH, 'merged_into', '1886', '', PB, 'Conquered by Beshah Aboye for Menelik (1886)', '贝沙·阿布耶替孟尼利克征服（1886年）'),
        (GER, ETH, 'merged_into', '1887', '', PB, 'Conquered by Besha Abua (1887)', '为贝沙·阿布阿征服（1887年）'),
        (KON, ETH, 'merged_into', '1889', '', PB, 'Incorporated after the Amhara conquest (1889)', '阿姆哈拉征服后并入（1889年）'),
        (DAW, ETH, 'merged_into', '1889', '', PB, 'Incorporated after the conquest of Kullo (1889)', '库洛被征服后并入（1889年）'),
        (LEQ, SHK, 'merged_into', '1882', '', CT, 'Moroda accepted Menelik\'s overlordship (1882); his house governed under Ethiopia', '莫罗达接受孟尼利克之宗主权（1882年）；其家族于埃塞俄比亚治下任长官'),
        (AUS, ETH, 'vassal_of', '1896', '1936', PB, 'A tributary under Menelik\'s indirect rule after Arraddó, beyond the span (D1 a)', '阿拉多之战后为孟尼利克间接统治下之纳贡国，在存续区间之外（D1 a）')]:
    d.add_relation(a_, b_, t_, start=s_, end=e_, certainty=c_, source=SRC[a_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Egyptian Massawa and the Red Sea coast (1865–1885)', name_zh='埃及治下之马萨瓦与红海沿岸（1865—1885年）',
    type='colony', start=1865, end=1885, start_precision=XA, end_precision=XA, admin_polity_ids=EGY, native_polity_id='', present_day_codes='ERI;SDN',
    certainty=CT, source=X2(W, MSW),
    note_en='W10 (S325): Massawa and much of the African Red Sea coast came under the Khedive of Egypt with Ottoman consent (May 1865), succeeding the '
            'Ottoman Habesh coast (A0740); Werner Munzinger as governor rebuilt the port (1872) and the Egyptians held it against Yohannes IV after Gura '
            '(1876). Egypt passed under British control from 1882 (the khedivate P00924 ends then). Italy seized Massawa in February 1885 (Italian '
            'Eritrea, B9)',
    note_zh='W10（S325）：马萨瓦及非洲红海沿岸大部经奥斯曼同意归埃及赫迪夫管辖（1865年5月），继奥斯曼哈贝什沿岸（A0740）之后；总督维尔纳·蒙青格尔重建港口（1872年），古拉之战（1876年）后'
            '埃及仍守之以拒约翰内斯四世。1882年起埃及受英国控制（赫迪夫国P00924于是年终止）。1885年2月意大利夺取马萨瓦（意属厄立特里亚，B9）'))
AD.append(d.add_administration(name_en='Egyptian Harar (1875–1884)', name_zh='埃及治下之哈勒尔（1875—1884年）',
    type='military_occupation', start=1875, end=1884, start_precision=XA, end_precision=CA, admin_polity_ids=X2(EGY, UK), native_polity_id=HAR,
    present_day_codes='ETH;SOM', certainty=CT, source=X2(W, HRW, WSB),
    note_en='W10 (S325): the Harar hikimdarate under Egyptian governors (Muhammad Rauf Pasha 1875–1878, Ridwan Pasha, Muhammad Nadi Pasha, Ali Rida Pasha), '
            'who settled garads on new land, levied tithes and built the Arab Mosque; under British control with Egypt from 1882; evacuated under the '
            'agreement of 1884, leaving Emir Abdullahi (the emirate\'s second span)',
    note_zh='W10（S325）：埃及总督治下之哈勒尔省（穆罕默德·拉乌夫帕夏1875—1878年、里德万帕夏、穆罕默德·纳迪帕夏、阿里·里达帕夏），授新垦地予加拉德，征什一税，建阿拉伯清真寺；1882年起随埃及'
            '受英国控制；依1884年之协议撤离，留埃米尔阿卜杜拉希（酋长国之第二段存续区间）'))

# ------------------------------------------------------------------ 12. flags (§7c): none attested (see s325_flag_check.py)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
ENS = g('C', 'Hoe and plough farming of ensete and grain.', '锄耕与犁耕恩赛特及谷物。')
SLV = g('D', 'Slave raiding and a slave-exporting economy.', '掠奴与以奴隶输出为业之经济。')
OGV = g('C', 'A king with a small court and district chiefs.', '有小朝廷与地方首领之国王。')
RT = {
  HAR: [CC(g('B', 'Caravan trade between the highlands and Zeila.', '高原与泽拉间之商队贸易。'), g('C', 'Walled city defended against Oromo raids.', '有城墙之城抵御奥罗莫袭掠。'),
           g('B', 'Harari Qurans and Islamic learning.', '哈勒尔古兰经与伊斯兰学术。'), ORDY, g('C', 'Emirs with a council of kabirs and a qadi.', '设卡比尔议会与卡迪之埃米尔。'), ORDY),
        CC(g('B', 'Agents at Mokha; trade with Berbera and Zeila.', '于穆哈设代理；与柏培拉及泽拉贸易。'), g('C', 'Small matchlock force; Oromo pressure.', '小股火绳枪兵；奥罗莫之压力。'),
           g('B', 'Manuscript production and scholars of the Shafi\'i school.', '抄本制作与沙斐仪派学者。'), g('C', 'Stone houses (gidir gar).', '石屋（吉迪尔加尔）。'),
           g('C', 'Emirs succeeding within one house.', '同一家族内相继之埃米尔。'), ORDY),
        CC(g('B', '"The most industrious in East Africa" (Rochet d\'Héricourt).', '“东非最勤勉者”（罗谢·戴里库尔）。'), g('C', '150–200 matchlock men and 100 cavalry (1842).', '火绳枪兵一百五十至二百，骑兵百人（1842年）。'),
           g('B', 'Islamic scholarship and a regional shrine city.', '伊斯兰学术与地区圣城。'), ORDY, g('C', 'Garads and malaks as far as Dawaro.', '加拉德与马拉克远至达瓦罗。'), g('C', 'Slaves traded at the Shewa market.', '于舍瓦市场贩奴。')),
        CC(g('C', 'Shrinking resources and famine.', '资源萎缩与饥荒。'), g('D', 'Fell to Egypt without resistance (1875).', '未经抵抗而陷于埃及（1875年）。'),
           g('C', 'Scholarship continued.', '学术延续。'), ORDY, g('C', 'An unpopular emir favouring the Oromo.', '偏袒奥罗莫人之不得人心之埃米尔。'), ORDY),
        CC(L('a city cut off from its hinterland.', '与腹地隔绝之城。'), g('D', 'Defeated at Chelenqo (1887).', '败于切莱恩科（1887年）。'),
           ORDY, g('C', 'Rifles and cannon left by Egypt.', '埃及所留之步枪与火炮。'), g('C', 'An emir left by the British.', '英国所留之埃米尔。'), ORDY)],
  IMA: [CC(g('C', 'Caravan routes between Harar, Aussa and Zeila.', '哈勒尔、奥萨与泽拉间之商路。'), g('C', 'Wars with the Oromo and Afar; Zeila taken.', '与奥罗莫及阿法尔交战；取泽拉。'),
           g('B', 'The Arabic chronicle Ta\'rikh al-muluk.', '阿拉伯文编年史《诸王史》。'), ORDY, g('C', 'Imams with wazirs at Harar; usurpations.', '伊玛目与哈勒尔之瓦齐尔；篡位。'), g('C', 'Harla landowners against the imams.', '哈尔拉地主与伊玛目相抗。')),
        CC(L('the oasis farming of Aussa.', '奥萨绿洲农业。'), g('D', 'Lost Harar (1647).', '失哈勒尔（1647年）。'), ORDY, ORDY, g('D', 'An imam confined to the oasis.', '困于绿洲之伊玛目。'), ORDY),
        CC(L('the oasis farming of Aussa.', '奥萨绿洲农业。'), g('D', 'Defeated by the Mudaito (1725).', '败于穆代托人（1725年）。'), ORDY, ORDY, g('D', 'Imams with few recorded names.', '名号少存之伊玛目。'), ORDY)],
  AUS: [CC(g('C', 'Salt and caravan trade; fairs of Aussa.', '盐业与商队贸易；奥萨集市。'), g('C', 'Clan levies; sacked by the Debne-Wema.', '氏族征兵；为德布内—韦马人所劫。'),
           ORDY, ORDY, g('C', 'Long reigns of one dynasty (Pankhurst).', '同一王朝之长期在位（潘克赫斯特）。'), ORDY),
        CC(g('C', 'Fairs frequented by Afar and Somali.', '阿法尔与索马里人常至之集市。'), g('C', 'Victory at Darma (1834).', '达尔马之胜（1834年）。'), ORDY, ORDY,
           g('C', 'Sultans with the silver baton.', '持银杖之苏丹。'), ORDY),
        CC(g('C', 'Trade through Assab and Tadjoura.', '经阿萨布与塔朱拉之贸易。'), g('B', 'Destroyed Munzinger\'s Egyptian column (1875).', '歼蒙青格尔之埃及军（1875年）。'), ORDY, ORDY,
           g('C', 'Treaties with Italy; defeated in 1896.', '与意大利订约；1896年战败。'), ORDY)],
  ENN: [CC(g('B', 'Gold of high quality and slaves for the emperors.', '供诸帝之优质黄金与奴隶。'), g('C', 'Held off the Oromo for decades.', '数十年抵御奥罗莫人。'), ORDY, ENS,
           g('C', 'Sacred king chosen by the Mikretcho council.', '由米克雷乔议会推立之神圣国王。'), SLV),
        CC(g('C', 'Tribute and trade cut by the Oromo.', '贡赋与贸易为奥罗莫人所断。'), g('C', 'Sadacha wars; expansion north.', '萨达查之战；向北扩张。'),
           g('B', 'Churches and Christian kings.', '教堂与基督徒诸王。'), ENS, OGV, SLV),
        CC(g('D', 'An economy weakened by isolation.', '因隔绝而衰弱之经济。'), g('D', 'Civil war and conquest by the Sadacha.', '内战并为萨达查所征服。'), ORDY, ENS,
           g('D', 'Rival claimants (1704).', '对立之王位争夺者（1704年）。'), SLV)],
  KAF: [CC(g('C', 'Gold, civet and slaves.', '黄金、麝香与奴隶。'), g('B', 'Conquered the Gimira states.', '征服吉米拉诸国。'), ORDY, ENS,
           g('B', 'A sacred king with a council of state.', '设国务议会之神圣国王。'), SLV),
        CC(g('C', 'Gold, civet and slaves.', '黄金、麝香与奴隶。'), g('A', 'Wolaita and Konta tributary; greatest extent.', '沃莱塔与孔塔纳贡；疆域极盛。'), ORDY, ENS,
           g('B', 'A sacred king with a council of state.', '设国务议会之神圣国王。'), SLV),
        CC(g('B', 'Coffee, civet and slaves through the Gibe.', '经吉贝输出咖啡、麝香与奴隶。'), g('C', 'Held the Gojeb frontier.', '守戈杰布河边界。'), ORDY, ENS,
           g('B', 'Divine kingship with district governors.', '神圣王权与地方长官。'), SLV),
        CC(g('B', 'Coffee, civet and slaves through the Gibe.', '经吉贝输出咖啡、麝香与奴隶。'), g('B', 'Repulsed invasions of 1890 and 1893.', '击退1890年与1893年之入侵。'), ORDY,
           g('D', 'About 300 old firearms against 20,000 rifles.', '约三百支旧火器对两万支步枪。'), g('B', 'An iron-handed king travelling to enforce his laws.', '巡行执法之铁腕国王。'), SLV)],
  WOL: [CC(L('ensete farming and cotton cloth currency.', '恩赛特农业与棉线货币。'), g('C', 'Victories over the Oromo.', '战胜奥罗莫人。'), ORDY, ENS, L('kings known by name only.', '诸王仅知其名。'), ORDY),
        CC(g('C', 'Iron currency (marchuwa).', '铁币（马尔丘瓦）。'), g('C', 'Wars with Kaffa; its tributary by 1830.', '与卡法交战；1830年前为其纳贡国。'), ORDY, ENS, OGV, ORDY),
        CC(g('C', 'Trade routes and iron currency.', '商路与铁币。'), g('B', 'Fortified lines repulsed Gojjam; bloody war of 1894.', '以壕垒击退戈贾姆；1894年血战。'), ORDY, ENS,
           g('C', 'Tona Gaga\'s army of royal slaves.', '托纳·加加之王家奴隶军。'), g('D', 'Mass casualties in the conquest.', '征服中死伤惨重。'))],
  JIM: [CC(g('B', 'Control of the Kaffa caravan route.', '控制卡法商路。'), g('B', 'Took Badi-Folla from Limmu (1847).', '自利穆取巴迪—福拉（1847年）。'), g('C', 'Islam introduced.', '传入伊斯兰教。'), ENS,
           g('B', 'Royal lands and palace officials.', '王田与宫廷官员。'), SLV),
        CC(g('B', 'The great market of Hirmata.', '希尔马塔大市场。'), g('B', 'The strongest Gibe army; annexed Garo.', '吉贝最强之军；并加罗。'), g('C', 'Islamic scholarship spread.', '伊斯兰学术传播。'), ENS,
           g('B', 'Azazi and governors under the moti.', '莫蒂之下之阿扎齐与长官。'), SLV)],
  LIM: [CC(g('B', 'Saqqa, the main market for the Kaffa trade.', '萨卡，卡法贸易之主要市场。'), g('C', 'Lost Badi-Folla to Jimma.', '失巴迪—福拉于吉马。'), g('C', 'Islam made the state religion.', '伊斯兰教立为国教。'), ENS,
           g('B', 'Abba Bagibo\'s officials and trade policy.', '阿巴·巴吉博之官员与贸易政策。'), g('D', 'Plague in the late 1840s; slavery.', '19世纪40年代末之瘟疫；奴隶制。'))],
  GOM: [CC(L('farming of the Agaro valley.', '阿加罗谷地农业。'), g('C', 'Annexed Qattu.', '并卡图。'), g('C', 'Wholly Muslim by 1841.', '至1841年全境奉伊斯兰教。'), ENS, OGV, ORDY)],
  GUM: [CC(L('sorghum, wheat and barley farming.', '高粱、小麦与大麦农业。'), g('C', 'Warriors who sacked Jimma\'s capital (1882).', '劫掠吉马之都之武士（1882年）。'), g('C', 'A stronghold of Islam.', '伊斯兰之堡垒。'), ENS, OGV, ORDY)],
  GER: [CC(g('C', 'Royal monopoly of Ebichaa honey.', '王室专营埃比查蜂蜜。'), g('D', 'Its king killed by Gumma.', '其王为古马所杀。'), ORDY, ENS, OGV, ORDY)],
  KON: [CC(L('tribute from districts.', '各区之贡赋。'), g('C', 'Conquests by Gobe; fortified frontiers.', '戈贝之征服；设防边界。'), ORDY, ENS,
           g('C', 'Districts with rotating officials.', '轮任官员之各区。'), ORDY)],
  DAW: [CC(L('ensete and grain farming.', '恩赛特与谷物农业。'), g('C', 'Expansion under Hallälé.', '哈莱莱时之扩张。'), ORDY, ENS, OGV, ORDY)],
  LEQ: [CC(g('C', 'The Nekemte market on the Fadasi route.', '法达西商路上之内凯姆特市集。'), g('C', 'Moroda\'s conquests to the west.', '莫罗达之西征。'), ORDY, ENS,
           g('C', 'Hereditary rule replacing the gadaa.', '世袭统治取代加达制。'), ORDY)]}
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
