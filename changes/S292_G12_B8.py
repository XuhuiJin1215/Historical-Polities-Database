"""S292 — S3-G12-B8: Morocco 1510–1912 — the Saadi Sultanate (P00766), the Zawiya Dila'iya (P00832) and the Sharifan (Alaouite) Sultanate
(P00845); Saadi Fez 1603–1627 under S284 R3 a; the Republic of Salé, Tazerwalt, al-Ayyashi, Ghailan, the Naqsis of Tetouan, Bou Hmara,
al-Raisuni and al-Hiba tested (S284 C062, C067, C070, C086); the Shabanat usurpers of Marrakesh (1659–1669), Abu Mahalli (1610–1613) and
the Dila'i return (1677–1680), found in the batch, tested. Standards v1.59.
Every ruler row checked against English Wikipedia ("Saadi Sultanate" and its list of rulers, "List of rulers of Morocco", the person articles;
read in the built-in browser through the API, 2026-11-24) and against Bosworth, *The New Islamic Dynasties* nos 20 and 21 (erenow, built-in
browser; the Sa'did table's image of al-Mansur's sons read as an image). The added polities have no list in Bosworth: their rows rest on enwiki
and the independent extracts named in the sources (§6), probable at most.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, two added polities, relations, administrations (W10: English
Tangier 1661–1684; Spanish Larache and La Mamora 1610–1689; the French and Spanish occupations of 1907–1912), crosswalk (Cliopatria v0.21,
cloned 2026-11-24) and ratings (rubric v2.1). No flag is added (§7c strict; §4 of the report).
PROPOSED 2026-11-24 (S292). Report notes/sessions/2026-11-24-S292-G12-B8.md. Template: changes/S291_G12_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Saadi start: 'a' 1510 (al-Qa'im proclaimed leader of the Sous; both lists) | 'b' 1525 (Marrakesh; the Sous years a prelude).
  D2 The Alaouite start: 'a' 1631 kept (Sharif ibn Ali proclaimed in Tafilalt; Bosworth starts the 'Alawids in 1631; one house and title) |
     'b' 1666 (the capture of Fez; enwiki's "Alawi Sultanate" 1666–1912), the Tafilalt emirate 1631–1666 its own polity.
  D3 The Saadi end: 'a' 1659 (Ahmad al-Abbas murdered; both lists); the Shabanat usurpers at Marrakesh 1659–1669 recorded defer |
     'b' the span to 1669 (an internal takeover of the capital, R2), the usurpers a phase.
  D4 The Republic of Salé (C067): 'a' added 1627–1668, Dila'i overlordship 1641–1661 a phase with vassal_of | 'b' two spans, the Dila'i
     years (1641–1661) a gap.
  D5 Tazerwalt (C067): 'a' added, c. 1614–1670 (the Semlali house of Iligh) | 'b' recorded i3.
  D6 Al-Ayyashi and Ghailan (C067): 'a' recorded i3 (war leaders whose hold over the Gharb and the Habt moved with their campaigns) |
     'b' both added (1627–1641; 1653–1668).
  D7 The Naqsis of Tetouan (C067): 'a' recorded defer (no dated list) | 'b' recorded i1 (a governing family inside the realm).
Run from the repo root:  python changes/S292_G12_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S292')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
SAA, DIL, ALA = 'P00766', 'P00832', 'P00845'
WAT, OTT, POR, CAS, SON, ENG, FRJ, FR3, SP2 = 'P00740', 'P00621', 'P00528', 'P00579', 'P00731', 'P00487', 'P00972', 'P01033', 'P01037'
TAG = ('S3-G12-B8 (S292): ', 'S3-G12-B8（S292）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
EM, SU, SH, MH, WZ, GV, RG = 'title.emir', 'title.sultan', 'title.sheikh', 'title.mahdi', 'title.wazir', 'title.governor', 'title.regent'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    MA=('enwiki_morocco_dynasties_g12b8', 'English Wikipedia, "Saadi Sultanate" (list of rulers and succession war), "List of rulers of Morocco", '
        '"Alawi Sultanate", "Zawiya Dila\'iya", "Mohammed al-Hajj ibn Mohammed al-Dila\'i", "Sharif ibn Ali", "Muhammad ibn Sharif", '
        '"Al-Rashid of Morocco", "Ismail Ibn Sharif", "Abdallah of Morocco", "Hisham bin Mohammed", "Ba Ahmed", "Hafidiya", "Bou Hmara", '
        '"Ahmed ibn Abi Mahalli", "Treaty of Fes" (read through the API in the built-in browser, S292)', 'https://en.wikipedia.org/wiki/List_of_rulers_of_Morocco',
        'Saadis: al-Qa\'im 1510–17, Ahmad al-Araj 1517–44, Muhammad al-Shaykh 1544–57 (viceroy in the Sous before), al-Ghalib 1557–74, '
        'al-Mutawakkil 1574–76, Abd al-Malik I 1576–78, al-Mansur 1578–1603; 1603–27 Marrakesh and Fez lines (Abu Faris, al-Ma\'mun, Zaydan, '
        'Abdallah al-Ghalib II, Abd al-Malik al-Mu\'tasim); Abd al-Malik II 1627–31, al-Walid 1631–36, al-Saghir 1636–55, Ahmad al-Abbas 1655–59. '
        'Dila: Muhammad al-Hajj head from 1636/37, Fez 1641, proclaimed sultan 1659, died 1661/62; his son Abdallah to 1668. Alawis: Sharif '
        'ibn Ali 1631–36, Muhammad 1636–64, al-Rashid 1664 (Fez 1666)–1672, Ismail 1672–1727, the sons of Ismail 1727–57 with exact dates, '
        'Muhammad III 1757–90 … Abd al-Hafid 1908–1912 (abdicated 30 March 1912 after the Treaty of Fes); Hisham proclaimed 1792–97; Ba Ahmed '
        'grand vizier and regent 1894–1900; the Hafidiya 1907–08; Bou Hmara pretender 1902–09.'),
    BM=('bosworth_nid_morocco', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 1996), nos 20 and 21: the Sa\'did Sharifs and the '
        '\'Alawid or Filali Sharifs (erenow.org, read in the built-in browser, S292)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/21.php',
        'Independent lists: Sa\'dids 1510–1659 (al-Qa\'im in the Sus 1510; al-A\'raj 1517 to 1543; Mahammad al-Shaykh in the Sus from 1517, '
        'sole ruler in Fez 1549; Zaydan in Fez until 1604, then the Sus, Marrakesh from 1609 to 1627; Abu Faris in Marrakesh to 1606, Fez to '
        '1609; al-Ma\'mun in Fez from 1606, killed 1613; Abdallah al-Ghalib 1606, Fez from 1609 to 1623; Abd al-Malik al-Mu\'tasim in Fez to '
        '1627; Ahmad b. Zaydan claimant 1628–9; 1659–68 power divided between the Filali and the Dila\'i). \'Alawids from 1631 (Muhammad I '
        'al-Sharif 1631, died 1659; Muhammad II 1635, killed 1664; al-Rashid 1666; Isma\'il 1672; the contested sons 1727–57; Muhammad III 1757; '
        'Yazid 1790; Husayn in Marrakech 1790–4; Hisham 1792; Sulayman 1793; \'Abd al-Rahman 1822; Muhammad IV 1859; al-Hasan I 1873; \'Abd '
        'al-\'Aziz 1894, abdicated 1908; \'Abd al-Hafiz 1907; Yusuf 1912).'),
    RP=('enwiki_morocco_regional_g12b8', 'English Wikipedia, "Republic of Salé", "Sidi al-Ayachi", "Tazerwalt", "Khadir Ghaïlan", "Battle of '
        'Tangier (1664)", "Mulai Ahmed er Raisuni", "Ahmed al-Hiba", "Battle of Sidi Bou Othman", "Moroccan Caliphate" (read through the API '
        'in the built-in browser, S292)', 'https://en.wikipedia.org/wiki/Republic_of_Sal%C3%A9',
        'Salé: Hornacheros in the Kasbah from c. 1610; Janszoon admiral 1624–27; the sultan\'s governor expelled April 1627; a diwan electing a '
        'governor each May (16 members after 1630); Dila\'i suzerainty 1641–1661 (governor Abdullah ibn Mohammed al-Hajj 1651–61); taken by '
        'al-Rashid June 1668. Al-Ayachi: governor of Azemmour, seceded 1627, killed 1641. Tazerwalt: Sidi Ali Bou Dmia amir at Iligh after '
        '1603 (Abu Hassun al-Semlali, leader of the Sous from 1614), Draa, Sijilmasa and Touat; died 1659; Iligh razed by the Alaouites 1670. '
        'Ghailan: master of the Habt, Battle of Tangier 4 May 1664, killed 2 September 1673. Raisuni pasha of Tangier 1904–06 and 1908–12; al-Hiba '
        'proclaimed at Tiznit 1912, Marrakesh 18 August–6 September 1912.'),
    RX=('morocco_regional_independent', 'Independent extracts on 17th-century Morocco: F. Sánchez Ruano on the Hornacheros (Revista de Estudios '
        'Árabes, UAM: the caid Adyib expelled 1627, the 16-member diwan); "The Moriscos of Salé and the Hispanic monarchy … 1631–1632" (The Historical '
        'Journal, Cambridge, 2023); HEMED course, Université du Mans, "Politics, religion and state building" (the zawiya of Iligh, Abu Hassun '
        'Semlali); Yabiladi on Lakhdar Ghailan (after Tingis/AECID: Ksar el-Kebir, the Fahs of Tangier, Asilah and Tetouan by 1653); Aberzaq, '
        'Ostour 1 (Doha Institute, 2015: Ghailan overcome 1673, the Naqsis 1687); Mabrak, Algerian Historical Journal 6 (2022) on Fez and '
        'Marrakesh 1603–1613 (search extracts, S292)', 'https://english.dohainstitute.org/ar/issue001/Pages/Ostour01-2015_Aberzaq.pdf',
        'Secondary confirmation of the regional powers and their dates; none gives a dated list of the Salé governors or the Naqsis.'),
    CP=('morocco_population_note_g12b8', 'Population literature for early modern Morocco: English Wikipedia "Alawi Sultanate" (infobox: 4.5 to 8 '
        'million in 1908), "Saadi Sultanate" (Population), "Demographics of Morocco" (search extracts and reading, S292)', 'https://en.wikipedia.org/wiki/Alawi_Sultanate',
        'No census exists before the protectorate; modern estimates put Morocco at roughly 3–4 million about 1600 and 4–5 million about 1900, '
        'with heavy losses in the plagues of 1597–1603, 1678–1680, 1742–1744 and 1799–1800. Basis for the statement that these populations are rough estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCA = ';'.join((W, MA, BM))
SRCR = ';'.join((W, RP, RX))
POPS = ';'.join((W, CP))

# ------------------------------------------------------------------ vocabulary
for pid_, f_, cc in [
        ('place.afughal', dict(en='Afughal', zh='阿富加勒', note_en='Village of the Haha region, burial place of al-Jazuli, the Saadi base from 1513 until Marrakesh (1525)',
                               note_zh='哈哈地区之村落，贾祖里之葬地，1513年起至取马拉喀什（1525年）为萨阿德之根据地', modern_en='Afughal', modern_zh='阿富加勒'), 'MAR'),
        ('place.iligh', dict(en='Iligh', zh='伊利格', note_en='Seat of the Semlali amirs of Tazerwalt in the Anti-Atlas, razed by the Alaouites (1670)',
                             note_zh='反阿特拉斯山中塔泽尔瓦尔特塞姆拉利家族埃米尔之驻地，1670年为阿拉维所毁', modern_en='Iligh', modern_zh='伊利格'), 'MAR')]:
    d.add_term('places', id=pid_, country=cc, source=W, **f_)
d.add_term('ethnic_groups', id='eth.morisco', en='Moriscos', zh='摩里斯科人', parent='',
           note_en='Descendants of the Muslims of Spain, baptised after 1502 and expelled in 1609–1614; the Hornacheros and Andalusians of Salé',
           note_zh='西班牙穆斯林之后裔，1502年后受洗，1609—1614年被逐；萨累之奥尔纳切罗斯人与安达卢斯人', level='people', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND = ('a mandatory boundary (Ph2)', '强制分界（Ph2）')

# ------------------------------------------------------------------ 1. labels, spans, fields
EXP = {SAA: [('1510', '1659')], DIL: [('1637', '1668')], ALA: [('1631', '1912')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))

d.set_polity(SAA, source=SRCA, enwiki='Saadi Sultanate', wikidata='Q1136188', present_day_codes='MAR;ESH;MRT;MLI;DZA',
             founder_en='Muhammad al-Qa\'im', founder_zh='穆罕默德·卡伊姆')
d.set_span(SAA, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Saadi (Sa\'did) sultanate, a house of sharifs of the Draa valley. Al-Qa\'im was proclaimed leader of the Sous for the '
           'war against the Portuguese (1510; S292 D1 a: both lists start here); his sons took Marrakesh (1524/25) and, after the Wattasid war, '
           'Mohammed al-Shaykh took Fez (1549; Abu Hassun\'s Ottoman-backed return of 1554 is X1224). Abd al-Malik I and al-Mansur won at Alcácer '
           'Quibir (1578); al-Mansur conquered Songhai (1591). After his death (1603) his sons and grandsons fought from Fez and Marrakesh for the '
           'single throne until 1627 (S284 R3 a: claimants\' years are a phase, with effective_ruler rows). The reunited realm shrank to Marrakesh '
           'and the south as the Dila\'iya, Salé, Tazerwalt and the Alaouites took the rest. Ends with the murder of Ahmad al-Abbas by his maternal '
           'uncle (1659; S292 D3 a: the Shabanat usurpers at Marrakesh to 1669 are recorded). Evidence tier A (I4 v1.24): first contemporary record '
           '1510s (Portuguese chronicles and letters), before the midpoint (1585).',
           note_zh=TAG[1] + '萨阿德苏丹国，德拉河谷之谢里夫家族。卡伊姆为对葡萄牙之战被拥为苏斯首领（1510年；S292 D1 a：两列表皆以此为始）；其诸子取马拉喀什'
           '（1524/25年），经对瓦塔斯之战，穆罕默德·谢赫取非斯（1549年；阿布·哈松1554年借奥斯曼之力重返为X1224）。阿卜杜勒-马利克一世与曼苏尔胜于三王之战'
           '（1578年）；曼苏尔征服桑海（1591年）。其卒（1603年）后诸子与诸孙自非斯与马拉喀什争唯一之王位至1627年（S284 R3 a：争位者之年代为一阶段，附实际统治者'
           '行）。重归统一之国随迪拉、萨累、塔泽尔瓦尔特与阿拉维分取其余而缩至马拉喀什与南部。以艾哈迈德·阿拔斯为其舅父所杀（1659年）终（S292 D3 a：至1669年据马拉'
           '喀什之沙巴纳篡位者记为记录）。证据等级A（I4 v1.24）：最早同时代记载为1510年代（葡萄牙编年史与书信），在中点（1585年）之前。')

d.set_polity(DIL, source=SRCA, enwiki='Zawiya Dila\'iya', wikidata='Q1225399', present_day_codes='MAR', founder_en='Muhammad al-Hajj al-Dila\'i',
             founder_zh='穆罕默德·哈吉·迪拉伊')
d.set_span(DIL, 1, start_precision='', end_precision='', certainty=PR, source=SRCA,
           note_en=TAG[0] + 'The state of the Dila\'iya, a Jazuli Sufi lodge of the Sanhaja of the Middle Atlas. Its head Muhammad al-Hajj organised '
           'the tribes into an army from 1637, defeated a Saadi army (1638) and took Meknes, Fez and Salé and killed al-Ayyashi (1641); he ruled the '
           'north-west and the Taza corridor from the zawiya, made a treaty with the Dutch (1651) and was proclaimed sultan at Fez after the last '
           'Saadi\'s murder (1659). After his death (1661/62) Fez rose under al-Doraidi and Salé expelled the Dila\'i governor; his son Abdallah '
           'held the mountain base until al-Rashid destroyed Dila (1668). The return of a grandson with Algerian help (1677–1680) is recorded i3. '
           'Start probable (the rising of 1637). Evidence tier A (I4 v1.24): first contemporary record 1641 (Dutch and English reports of Salé), '
           'before the midpoint (1652).',
           note_zh=TAG[1] + '迪拉宰维耶之国，中阿特拉斯桑哈贾部之贾祖里派苏菲道堂。其首领穆罕默德·哈吉自1637年起组织部落为军，击败萨阿德军（1638年），取梅克内斯、'
           '非斯与萨累并杀阿亚希（1641年）；其自道堂统治西北部与塔扎走廊，与荷兰订约（1651年），末代萨阿德被杀后于非斯被拥为苏丹（1659年）。其卒（1661/62年）后非斯'
           '于杜赖迪下起事，萨累逐迪拉总督；其子阿卜杜拉守山中根据地，至拉希德毁迪拉（1668年）。其孙借阿尔及尔之助复归（1677—1680年）记为i3。起年为可能（1637年'
           '起事）。证据等级A（I4 v1.24）：最早同时代记载为1641年（荷兰与英国关于萨累之报告），在中点（1652年）之前。')

d.set_polity(ALA, source=SRCA, enwiki='Alawi Sultanate', wikidata='Q12183875', present_day_codes='MAR;ESH;DZA', founder_en='Sharif ibn Ali',
             founder_zh='谢里夫·本·阿里')
d.set_span(ALA, 1, start_precision='', end_precision='', certainty=DI, source=SRCA,
           note_en=TAG[0] + 'The Sharifan sultanate of the Alaouite (\'Alawi, Filali) sharifs of Tafilalt. The people of Sijilmasa proclaimed Sharif '
           'ibn Ali emir (1631); his son Muhammad held Tafilalt and the east against Tazerwalt and the Dila\'iya; al-Rashid took Taza and Fez '
           '(1666), Dila (1668) and Marrakesh (1669), and Ismail ruled all Morocco from Meknes (1672–1727). One house and title throughout, so '
           'Tafilalt to Morocco is expansion (S292 D2 a; Bosworth starts the \'Alawids in 1631; enwiki\'s sultanate article from 1666, start disputed). '
           'Rival princes after 1727 and 1790 and the pretender Bou Hmara (1902–1909) are claimants\' years (S284 R3 a). Ends with the Treaty of Fes '
           '(30 March 1912), a French protectorate (I2; X1180); the sultans reigned under the protectorate until the Kingdom of Morocco (P01151). '
           'Evidence tier A (I4 v1.24): first contemporary record 1660s (the English and French correspondence with al-Rashid), before the midpoint (1771).',
           note_zh=TAG[1] + '塔菲拉勒特阿拉维（菲拉利）谢里夫之谢里夫苏丹国。西吉勒马萨民众拥谢里夫·本·阿里为埃米尔（1631年）；其子穆罕默德据塔菲拉勒特与东部抵御'
           '塔泽尔瓦尔特与迪拉；拉希德取塔扎与非斯（1666年）、迪拉（1668年）与马拉喀什（1669年），伊斯梅尔自梅克内斯统治全摩洛哥（1672—1727年）。始终同一王室与称号，'
           '故自塔菲拉勒特至摩洛哥为扩张（S292 D2 a；博斯沃思以1631年为阿拉维之始；英文维基苏丹国条自1666年起，起年有争议）。1727与1790年后之对立王子及僭位者布·'
           '赫马拉（1902—1909年）为争位者之年代（S284 R3 a）。以《非斯条约》（1912年3月30日）成为法国保护国终（I2；X1180）；保护国时期诸苏丹在位，至摩洛哥王国'
           '（P01151）。证据等级A（I4 v1.24）：最早同时代记载为1660年代（与拉希德之英法通信），在中点（1771年）之前。')

# ------------------------------------------------------------------ 1b. added polities (D4, D5 a)
SAL = d.add_polity(
    fields=dict(name_en='Republic of Salé', name_zh='萨累共和国', region_id='reg.north_africa', present_day_codes='MAR',
                founder_en='The Hornachero diwan', founder_zh='奥尔纳切罗斯议会', evidence_tier='A', enwiki='Republic of Salé', wikidata='Q2412900'),
    spans=[dict(start=1627, end=1668, start_precision='', end_precision='', certainty=PR, source=SRCR,
                note_en=TAG[0] + 'The corsair republic of the Bou Regreg (S292 D4 a), founded by Moriscos from Hornachos who held the Kasbah of New Salé '
                '(Rabat) from about 1610. In April 1627 they expelled the sultan\'s caid and stopped paying his tithe; a diwan elected a governor of the '
                'Kasbah each May (16 members, half Hornacheros and half Andalusians, after the clashes of 1630), kept its records in Spanish, made treaties '
                'with England (1627) and the Netherlands and offered the town to Philip IV (1631). The marabout al-Ayyashi, who led the war on the Spanish '
                'presidios from the Gharb, is counted its founder in enwiki; his own hold is recorded i3 (S292 D6 a). The Dila\'iya imposed their overlordship '
                '(1641) and from 1651 a governor of their house (vassal phase, the Rus model); Salé rose and expelled him (1660–1661) and was taken by '
                'al-Rashid (June 1668). Evidence tier A (I4 v1.24): first contemporary record 1627 (the English treaty), before the midpoint (1647). '
                'The annual governors are not listed in the sources read.',
                note_zh=TAG[1] + '布雷格雷格河口之海盗共和国（S292 D4 a），由约1610年起据新萨累（拉巴特）卡斯巴之奥尔纳乔斯摩里斯科人所建。1627年4月其逐苏丹之卡伊德、'
                '停纳其什一税；议会每年五月选卡斯巴总督（1630年冲突后为十六人，奥尔纳切罗斯与安达卢斯人各半），以西班牙文记事，与英格兰（1627年）及荷兰订约，并欲献城于'
                '腓力四世（1631年）。自加尔卜领导对西班牙要塞之战之马拉布特阿亚希于英文维基中被视为其创立者；其本人之据有记为i3（S292 D6 a）。迪拉强加宗主权（1641年），'
                '1651年起以其家族之人为总督（附庸阶段，罗斯模式）；萨累起而逐之（1660—1661年），1668年6月为拉希德所取。证据等级A（I4 v1.24）：最早同时代记载为1627年'
                '（英格兰条约），在中点（1647年）之前。所读资料未列历年总督。')],
    phases=[P(1627, 1641, 'The Morisco republic', '摩里斯科共和国',
              'From the expulsion of the sultan\'s governor from Salé (1627): the Hornachero diwan, the compact with the Andalusians (1630), the treaties and '
              'the corsair war, until the Dila\'i takeover of Salé (1641).', '自萨累逐苏丹之总督（1627年）起：奥尔纳切罗斯议会，与安达卢斯人之约（1630年），条约与海盗之战，'
              '至迪拉接管萨累（1641年）止。'),
            P(1641, 1661, 'Under the Dila\'iya', '迪拉宗主权下',
              'From the Dila\'i takeover of Salé (1641): the diwan under Dila\'i overlordship, from 1651 a Dila\'i governor, until the rising of Salé against '
              'the Dila\'iya (1661).', '自迪拉接管萨累（1641年）起：迪拉宗主权下之议会，1651年起为迪拉总督，至萨累反迪拉之起事（1661年）止。'),
            P(1661, 1668, 'The last years', '最后岁月',
              'From the rising of Salé against the Dila\'iya (1661): the town between Ghailan and the Alaouites, until the Alaouite submission of Salé (1668).',
              '自萨累反迪拉之起事（1661年）起：处于盖兰与阿拉维之间之城，至萨累降于阿拉维（1668年）止。', short=MAND)],
    ratings={}, source=SRCR, reason_en='D4 a (S292): S284 C067 tested; a corsair republic with its own diwan, treaties and fleet')

TAZ = d.add_polity(
    fields=dict(name_en='Emirate of Tazerwalt', name_zh='塔泽尔瓦尔特埃米尔国', region_id='reg.north_africa', present_day_codes='MAR;DZA',
                founder_en='Abu Hassun Ali al-Semlali', founder_zh='阿布·哈松·阿里·塞姆拉利', evidence_tier='B', enwiki='Tazerwalt', wikidata='Q3516517'),
    spans=[dict(start=1614, end=1670, start_precision=CI, end_precision='', certainty=PR, source=SRCR,
                note_en=TAG[0] + 'The emirate of the Semlali house at Iligh in the Anti-Atlas (S292 D5 a). Abu Hassun Ali al-Semlali (Sidi Ali Bou Dmia), a '
                'grandson of the saint Ahmad ou Moussa, broke with the Saadis and became leader of the Sous (1614), took the title of amir and built Iligh; '
                'with the port of Agadir, the Saharan routes and an army of slaves he took the Draa, Sijilmasa (1631–1640) and Touat and traded with the Dutch '
                'and English. His son Muhammad succeeded (1659); al-Rashid razed Iligh (1670). The later House of Iligh kept local power under the Alaouites '
                '(not a polity). Evidence tier B (I4 v1.24): no contemporary record found in the sources read before the midpoint (1642); the chronicles '
                'through enwiki and Pascon (1984).',
                note_zh=TAG[1] + '反阿特拉斯山伊利格之塞姆拉利家族埃米尔国（S292 D5 a）。圣徒艾哈迈德·乌·穆萨之孙阿布·哈松·阿里·塞姆拉利（西迪·阿里·布·德米亚）与萨阿德'
                '决裂，成为苏斯首领（1614年），称埃米尔并营建伊利格；凭阿加迪尔港、撒哈拉商路与奴隶军，取德拉、西吉勒马萨（1631—1640年）与图瓦特，并与荷兰及英国通商。其子穆罕默德'
                '继之（1659年）；拉希德毁伊利格（1670年）。其后之伊利格家族于阿拉维治下保有地方权力（非政权）。证据等级B（I4 v1.24）：所读资料中未见中点（1642年）之前之同时代'
                '记载；史料为经英文维基与帕斯孔（1984年）转引之编年史。')],
    phases=[P(1614, 1670, 'Abu Hassun and Muhammad', '阿布·哈松与穆罕默德',
              'From Abu Hassun\'s seizure of the Sous (1614): Iligh, Agadir and the Saharan trade, Tafilalt and the Draa, the Dutch trade, until the Alaouite '
              'destruction of Iligh (1670).', '自阿布·哈松夺取苏斯（1614年）起：伊利格、阿加迪尔与撒哈拉贸易，塔菲拉勒特与德拉，与荷兰之贸易，至阿拉维毁伊利格（1670年）止。')],
    ratings={}, source=SRCR, reason_en='D5 a (S292): S284 C067 tested; a marabout house ruling the Sous and the Saharan routes for two generations')
NEW = (SAL, TAZ)
OLD = (SAA, DIL, ALA)
ALL = OLD + NEW
SRC = {SAA: SRCA, DIL: SRCA, ALA: SRCA, SAL: SRCR, TAZ: SRCR}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[SAA] = d.rephase(SAA, [
    P(1510, 1525, 'Al-Qa\'im and the Sous', '卡伊姆与苏斯',
      'From the proclamation of al-Qa\'im in the Sous (1510): the war on the Portuguese of Agadir and Safi, Afughal, the division between Ahmad al-Araj '
      'and Mohammed al-Shaykh (1517), until the Saadian capture of Marrakesh (1525).', '自卡伊姆于苏斯被拥立（1510年）起：对阿加迪尔与萨菲葡萄牙人之战，阿富加勒，'
      '艾哈迈德·阿拉吉与穆罕默德·谢赫之分治（1517年），至萨阿德取马拉喀什（1525年）止。'),
    P(1525, 1549, 'Marrakesh and the Wattasid war', '马拉喀什与对瓦塔斯之战',
      'From the Saadian capture of Marrakesh (1525): the Treaty of Tadla (1527), Agadir (1541), al-Araj\'s exile (1543), until the Saadian capture of '
      'Fez (1549).', '自萨阿德取马拉喀什（1525年）起：塔德拉条约（1527年），阿加迪尔（1541年），阿拉吉之流放（1543年），至萨阿德取非斯（1549年）止。'),
    P(1549, 1578, 'Sultans of Morocco', '摩洛哥诸苏丹',
      'From the Saadian capture of Fez (1549): the Ottoman war and Abu Hassun\'s return (1554), al-Ghalib, al-Mutawakkil and Abd al-Malik, until the '
      'Battle of Alcácer Quibir (1578).', '自萨阿德取非斯（1549年）起：对奥斯曼之战与阿布·哈松之复归（1554年），加利卜、穆塔瓦基勒与阿卜杜勒-马利克，至三王之战（1578年）止。'),
    P(1578, 1603, 'Ahmad al-Mansur', '艾哈迈德·曼苏尔',
      'From the Battle of Alcácer Quibir (1578): al-Mansur\'s reign, the English alliance, the Touat (1583) and the Songhai conquest (1591), the plague '
      'of 1597–1603, until his death (1603).', '自三王之战（1578年）起：曼苏尔之统治，英格兰联盟，图瓦特（1583年）与征服桑海（1591年），1597—1603年之瘟疫，至其卒（1603年）止。'),
    P(1603, 1627, 'The succession war', '继承之战',
      'From al-Mansur\'s death (1603): his sons and grandsons claiming the throne from Fez and Marrakesh, Larache ceded to Spain (1610), Abu Mahalli '
      '(1610–1613), until the reunion under Abd al-Malik II (1627).', '自曼苏尔卒（1603年）起：其诸子与诸孙自非斯与马拉喀什争王位，拉腊什割与西班牙（1610年），'
      '阿布·马哈利（1610—1613年），至阿卜杜勒-马利克二世重归统一（1627年）止。'),
    P(1627, 1659, 'Marrakesh and the south', '马拉喀什与南部',
      'From the reunion under Abd al-Malik II (1627): the losses to Salé, Tazerwalt, the Dila\'iya and the Alaouites, until the murder of Ahmad '
      'al-Abbas (1659).', '自阿卜杜勒-马利克二世重归统一（1627年）起：失地于萨累、塔泽尔瓦尔特、迪拉与阿拉维，至艾哈迈德·阿拔斯被杀（1659年）止。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[DIL] = d.rephase(DIL, [
    P(1637, 1668, 'Muhammad al-Hajj and Abdallah', '穆罕默德·哈吉与阿卜杜拉',
      'From the Dila\'i rising (1637): Fez, Meknes and Salé (1641), the Dutch treaty (1651), the sultanate proclaimed (1659), the loss of Fez and Salé '
      'after Muhammad al-Hajj\'s death, until the Alaouite conquest of Dila (1668).', '自迪拉起事（1637年）起：非斯、梅克内斯与萨累（1641年），荷兰条约（1651年），'
      '称苏丹（1659年），穆罕默德·哈吉卒后失非斯与萨累，至阿拉维征服迪拉（1668年）止。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[ALA] = d.rephase(ALA, [
    P(1631, 1666, 'The emirate of Tafilalt', '塔菲拉勒特埃米尔国',
      'From the proclamation of Sharif ibn Ali in Tafilalt (1631): Tazerwalt and the Dila\'iya in Tafilalt, Muhammad\'s wars in the east, al-Rashid\'s '
      'rise (1664), until the Alaouite capture of Fez (1666).', '自谢里夫·本·阿里于塔菲拉勒特被拥立（1631年）起：塔泽尔瓦尔特与迪拉入塔菲拉勒特，穆罕默德于东部之战，'
      '拉希德之兴起（1664年），至阿拉维取非斯（1666年）止。'),
    P(1666, 1727, 'Al-Rashid and Ismail', '拉希德与伊斯梅尔',
      'From the Alaouite capture of Fez (1666): Dila, Marrakesh and the Sous, Ismail\'s reign from Meknes with the Abid al-Bukhari, Tangier and Larache '
      'recovered, until his death (1727).', '自阿拉维取非斯（1666年）起：迪拉、马拉喀什与苏斯，伊斯梅尔以布哈里奴隶军自梅克内斯统治，收复丹吉尔与拉腊什，至其卒（1727年）止。'),
    P(1727, 1757, 'The sons of Ismail', '伊斯梅尔诸子',
      'From Ismail\'s death (1727): the Abid and the Udaya making and unmaking his sons, Abdallah\'s six reigns and the plague of 1742–1744, until '
      'Muhammad III\'s accession (1757).', '自伊斯梅尔卒（1727年）起：布哈里奴隶军与乌达亚部废立其诸子，阿卜杜拉之六度在位与1742—1744年之瘟疫，至穆罕默德三世即位（1757年）止。'),
    P(1757, 1790, 'Muhammad III', '穆罕默德三世',
      'From Muhammad III\'s accession (1757): Essaouira (1764), Mazagan recovered (1769), the treaties with Europe and the United States (1786), until '
      'his death (1790).', '自穆罕默德三世即位（1757年）起：索维拉（1764年），收复马扎甘（1769年），与欧洲及美国之条约（1786年），至其卒（1790年）止。'),
    P(1790, 1822, 'Yazid and Sulayman', '亚齐德与苏莱曼',
      'From Yazid\'s accession (1790): the civil war of the brothers (Hisham and al-Husayn at Marrakesh to 1797), Sulayman\'s reign, the plague of 1799, '
      'until his death (1822).', '自亚齐德即位（1790年）起：兄弟内战（希沙姆与侯赛因据马拉喀什至1797年），苏莱曼之统治，1799年之瘟疫，至其卒（1822年）止。'),
    P(1822, 1859, 'Abd al-Rahman', '阿卜杜勒-拉赫曼',
      'From Abd al-Rahman\'s accession (1822): the French conquest of Algeria and Abdelkader, the Battle of Isly (1844), the British treaty (1856), until '
      'his death (1859).', '自阿卜杜勒-拉赫曼即位（1822年）起：法国征服阿尔及利亚与阿卜杜卡迪尔，伊斯利之战（1844年），英国条约（1856年），至其卒（1859年）止。'),
    P(1859, 1894, 'Muhammad IV and Hassan I', '穆罕默德四世与哈桑一世',
      'From Muhammad IV\'s accession (1859): the Hispano-Moroccan War (1859–1860), the army and fiscal reforms, the Madrid Conference (1880), Hassan I\'s '
      'campaigns, until his death (1894).', '自穆罕默德四世即位（1859年）起：西摩战争（1859—1860年），军事与财政改革，马德里会议（1880年），哈桑一世之征战，至其卒（1894年）止。'),
    P(1894, 1907, 'Abd al-Aziz', '阿卜杜勒-阿齐兹',
      'From Abd al-Aziz\'s accession (1894): Ba Ahmed\'s regency (to 1900), the tax reform, Bou Hmara\'s rising (1902), the Tangier crisis and the '
      'Algeciras Conference (1906), until the Hafidiya (1907).', '自阿卜杜勒-阿齐兹即位（1894年）起：巴·艾哈迈德之摄政（至1900年），税制改革，布·赫马拉起事（1902年），丹吉尔危机与阿尔赫西拉斯会议（1906年），至哈菲德之变（1907年）止。'),
    P(1907, 1912, 'The Hafidiya and the protectorate', '哈菲德之变与保护国',
      'From the Hafidiya (1907): Abd al-Hafid proclaimed at Marrakesh, the French at Oujda and Casablanca, Bou Hmara\'s end (1909), the Agadir crisis, '
      'until the Treaty of Fes (1912).', '自哈菲德之变（1907年）起：阿卜杜勒-哈菲德于马拉喀什称位，法军据乌季达与卡萨布兰卡，布·赫马拉之终（1909年），阿加迪尔危机，至《非斯条约》（1912年）止。',
      short=('a civil war and foreign occupation that suspended normal government (Ph3), ending in the protectorate',
             '内战与外国占领使常态政府中止（Ph3），终于保护国'))],
    source=SRCA, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=SU, alt=None, role='monarch', sp='', ep='', src=None):
    """rid None = add; e None = floruit row (end unknown). lst, ind, x: (en, zh) pairs for the enwiki list, the independent list, a remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    else:
        sp_, ep_, e_ = sp, ep, str(e)
    f = dict(start=str(s), end=e_, start_precision=sp_, end_precision=ep_, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh,
             alt_name_en=(alt or ('', ''))[0], alt_name_zh=(alt or ('', ''))[1])
    if rid:
        r_ = next(x_ for x_ in d.t['rulers'] if x_['ruler_id'] == rid)
        assert r_['polity_id'] == pid_, (rid, pid_)
        d.set_ruler(rid, source=src or SRC[pid_], name_en=name, name_zh=zh, title_id=title, role=role, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1
BW = lambda en, zh: (f'Bosworth: {en}', f'博斯沃思：{zh}')
XB = lambda en, zh: (f'independent: {en}', f'独立来源：{zh}')
CL = ('A claimant to the single throne (S284 R3 a)', '争唯一王位之争位者（S284 R3 a）')
ER = 'effective_ruler'

# --- the Saadis: 16 legacy rows checked; the Fez and Marrakesh claimants as effective_ruler rows (R3 a); 1 added
assert len(d.rulers(SAA)) == 16
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title, role in [
        ('R014952', 'Muhammad al-Qa\'im', '穆罕默德·卡伊姆', 1510, 1517, C, '1510–1517', '1510—1517年', '1510, in the Sus', '1510年，据苏斯',
         'Al-Qa\'im bi-amr Allah, leader of the jihad in the Sous', '“奉主命而起者”，苏斯圣战之首领', EM, 'monarch'),
        ('R014953', 'Ahmad al-Araj', '艾哈迈德·阿拉吉', 1517, 1544, C, '1517–1544', '1517—1544年', '1517 north of the Atlas, Marrakesh from 1524, to 1543',
         '1517年据阿特拉斯以北，1524年起据马拉喀什，至1543年', 'Exiled to Tafilalt by his brother (1543/44)', '为其弟流放至塔菲拉勒特（1543/44年）', SU, 'monarch'),
        ('R014954', 'Mohammed al-Shaykh', '穆罕默德·谢赫', 1544, 1557, C, '1544–1557 (viceroy in the Sous before 1543/44)', '1544—1557年（1543/44年前为苏斯副王）',
         'in the Sus from 1517, Marrakesh 1543, Fez 1549 as sole ruler', '1517年起据苏斯，1543年据马拉喀什，1549年据非斯而独治', 'Murdered by an Ottoman agent (October 1557)',
         '为奥斯曼刺客所杀（1557年10月）', SU, 'monarch'),
        ('R014955', 'Abdallah al-Ghalib', '阿卜杜拉·加利布', 1557, 1574, C, '1557–1574', '1557—1574年', '1557', '1557年', '', '', SU, 'monarch'),
        ('R014956', 'Muhammad al-Mutawakkil', '穆罕默德·穆塔瓦基勒', 1574, 1576, C, '1574–1576 (Abu Abdallah Mohammed II)', '1574—1576年（阿布·阿卜杜拉·穆罕默德二世）',
         '1574', '1574年', 'Deposed by his uncle with Ottoman help; killed at Alcácer Quibir (1578)', '为其叔借奥斯曼之力所废；死于三王之战（1578年）', SU, 'monarch'),
        ('R014957', 'Abd al-Malik I', '阿卜杜勒-马利克一世', 1576, 1578, C, '1576–1578', '1576—1578年', '1576', '1576年', 'Died during the Battle of Alcácer Quibir',
         '卒于三王之战中', SU, 'monarch'),
        ('R014958', 'Ahmad al-Mansur', '艾哈迈德·曼苏尔', 1578, 1603, C, '1578–1603', '1578—1603年', '1578', '1578年', 'Al-Dhahabi; died of plague (August 1603)', '号“黄金者”；死于瘟疫（1603年8月）', SU, 'monarch'),
        ('R014961', 'Zaydan al-Nasir', '宰丹·纳西尔', 1603, 1627, C, '1603–1627 (Fez 1603–1604, the Sous, Marrakesh from 1609)', '1603—1627年（1603—1604年据非斯，后据苏斯，1609年起据马拉喀什）',
         'Fez to 1604, the Sus, Marrakech 1609 to his death 1627', '至1604年据非斯，后据苏斯，1609年起据马拉喀什至1627年卒', 'Recognised as sultan by the foreign powers; driven from Marrakesh by Abu Mahalli (1612–1613)',
         '为外国承认之苏丹；为阿布·马哈利逐出马拉喀什（1612—1613年）', SU, 'monarch'),
        ('R014959', 'Abu Faris Abdallah', '阿布·法里斯·阿卜杜拉', 1603, 1609, PR, '1603–1606 Marrakesh, then Fez to 1609 (list: 1603–1608)', '1603—1606年据马拉喀什，后据非斯至1609年（列表作1603—1608年）',
         'Marrakech to 1606, then Fez until his death 1609', '至1606年据马拉喀什，后据非斯至1609年卒', CL[0] + '; killed by his nephew', CL[1] + '；为其侄所杀', SU, ER),
        ('R014960', 'Mohammed al-Shaykh al-Ma\'mun', '穆罕默德·谢赫·马蒙', 1604, 1613, PR, 'Fez 1604–1606, contested to 1613 (legacy from 1603)', '1604—1606年据非斯，争位至1613年（旧数据自1603年）',
         'in Fez from 1606, killed 1613', '1606年起据非斯，1613年被杀', CL[0] + '; ceded Larache to Spain (1610)', CL[1] + '；割拉腊什与西班牙（1610年）', SU, ER),
        ('R014962', 'Abdallah al-Ghalib II', '阿卜杜拉·加利布二世', 1606, 1623, C, 'Marrakesh 1606–1609, Fez 1609–1623 (legacy from 1613)', '1606—1609年据马拉喀什，1609—1623年据非斯（旧数据自1613年）',
         '1606, Fez from 1609 to his death 1623', '1606年，1609年起据非斯至1623年卒', CL[0] + '; son of al-Ma\'mun', CL[1] + '；马蒙之子', SU, ER),
        ('R014963', 'Abd al-Malik al-Mu\'tasim', '阿卜杜勒-马利克·穆阿台绥姆', 1623, 1627, C, '1623–1627 in Fez (the list names him "Abd al-Malik ibn Abdallah")',
         '1623—1627年据非斯（列表称“阿卜杜勒-马利克·伊本·阿卜杜拉”）', 'b. al-Ma\'mun, in Fez to 1627', '马蒙之子，据非斯至1627年', CL[0] + '; renamed after the Saadi article and Bosworth',
         CL[1] + '；依萨阿德条与博斯沃思改名', SU, ER),
        ('R014964', 'Abd al-Malik II', '阿卜杜勒-马利克二世', 1627, 1631, C, '1627–1631', '1627—1631年', '1627, successor in Marrakech, died 1631', '1627年，继位于马拉喀什，1631年卒',
         'Reunited Fez and Marrakesh; assassinated', '重合非斯与马拉喀什；遇刺', SU, 'monarch'),
        (None, 'Ahmad ibn Zaydan', '艾哈迈德·伊本·宰丹', 1628, 1629, PR, 'not listed', '未列', '1628–1629, claimant', '1628—1629年，争位者', CL[0], CL[1], SU, ER),
        ('R014965', 'Muhammad al-Walid', '穆罕默德·瓦利德', 1631, 1636, C, '1631–1636', '1631—1636年', '1631, in Marrakech', '1631年，据马拉喀什', 'Assassinated', '遇刺', SU, 'monarch'),
        ('R014966', 'Mohammed al-Shaykh al-Saghir', '穆罕默德·谢赫·萨吉尔', 1636, 1655, C, '1636–1655', '1636—1655年', '1636, in Marrakech', '1636年，据马拉喀什', '', '', SU, 'monarch'),
        ('R014967', 'Ahmad al-Abbas', '艾哈迈德·阿拔斯', 1655, 1659, C, '1655–1659', '1655—1659年', '1655', '1655年',
         'A child under his mother\'s tribe, the Shabanat; murdered by his uncle (1659)', '幼主，由其母族沙巴纳部监护；为其舅所杀（1659年）', SU, 'monarch')]:
    R(SAA, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title, role=role)

# --- the Dila'iya: 1 legacy row checked, 1 added
assert len(d.rulers(DIL)) == 1
R(DIL, 'R015903', 'Muhammad al-Hajj al-Dila\'i', '穆罕默德·哈吉·迪拉伊', 1637, 1662, PR, ('head 1636/37–1661/62, sultan 1659–1662 (list: Dila\'i interlude 1659–1663)',
  '1636/37—1661/62年为首领，1659—1662年为苏丹（列表：1659—1663年迪拉插曲）'), BW('not listed (1659–68 power divided between the Filali and the Dila\'i)',
  '未列（1659—68年权力分于菲拉利与迪拉）'), x=('Head of the zawiya; proclaimed sultan at Fez (1659); died 1661 or 1662 (1072 AH)', '道堂首领；于非斯称苏丹（1659年）；卒于1661或1662年（回历1072年）'),
  title=SH)
R(DIL, None, 'Abdallah ibn Muhammad al-Hajj', '阿卜杜拉·伊本·穆罕默德·哈吉', 1662, 1668, PR, ('governor of Salé 1651–1661; tried to retake Fez 1662/63 (Al-Rashid of Morocco)',
  '1651—1661年为萨累总督；1662/63年欲收复非斯（拉希德条）'), BW('not listed', '未列'), x=('Led the zawiya until its destruction (1668)', '领道堂至其被毁（1668年）'), title=SH)

# --- the Alaouites: 27 legacy rows checked; claimants and a regent added (R3 a)
assert len(d.rulers(ALA)) == 27
AL = [
    ('R023816', 'Sharif ibn Ali', '谢里夫·本·阿里', 1631, 1636, C, '1631–1636 (emir of Tafilalt; abdicated formally 1640)', '1631—1636年（塔菲拉勒特埃米尔；1640年正式逊位）',
     'Muhammad I al-Sharif, in Tafilalt 1631, died 1659', '穆罕默德一世·谢里夫，1631年据塔菲拉勒特，1659年卒', 'A captive of Abu Hassun of Tazerwalt (1636–1637)', '为塔泽尔瓦尔特之阿布·哈松所俘（1636—1637年）', EM, 'monarch', ''),
    ('R023817', 'Muhammad ibn Sharif', '穆罕默德·本·谢里夫', 1636, 1664, C, '1636–1664 (sultan of Tafilalt from 1641)', '1636—1664年（1641年起为塔菲拉勒特苏丹）',
     'Muhammad II, in eastern Morocco from 1635, killed 1664', '穆罕默德二世，1635年起据摩洛哥东部，1664年被杀', 'Killed by al-Rashid at Angad (2 August 1664)', '于安加德为拉希德所杀（1664年8月2日）', SU, 'monarch', ''),
    ('R016025', 'Al-Rashid', '拉希德', 1664, 1672, C, '1664 (Tafilalt), sultan of Morocco 1666–1672', '1664年（塔菲拉勒特），1666—1672年为摩洛哥苏丹', '1666, in Fez, originally in Oujda',
     '1666年，据非斯，起于乌季达', 'Died after a fall from his horse at Marrakesh (April 1672)', '于马拉喀什坠马而卒（1672年4月）', SU, 'monarch', ''),
    ('R016026', 'Ismail ibn Sharif', '伊斯梅尔·本·谢里夫', 1672, 1727, C, '1672–1727', '1672—1727年', '1672, governor in Meknès, then sultan', '1672年，先为梅克内斯总督，后为苏丹', '', '', SU, 'monarch', ''),
    ('R016027', 'Ahmad al-Dhahabi', '艾哈迈德·扎哈比', 1727, 1728, C, 'March 1727–March 1728, first reign', '1727年3月—1728年3月，首次在位', '1727, two reigns',
     '1727年，两度在位', 'Ahmad bin Ismail', '艾哈迈德·伊本·伊斯梅尔', SU, 'monarch', ''),
    ('R016028', 'Abd al-Malik bin Ismail', '阿卜杜勒-马利克·伊本·伊斯梅尔', 1728, 1728, C, 'March–July 1728', '1728年3—7月', 'contested from 1727', '1727年起争位', '', '', SU, 'monarch', ''),
    ('R016029', 'Ahmad al-Dhahabi', '艾哈迈德·扎哈比', 1728, 1729, C, 'July 1728–March 1729, second reign', '1728年7月—1729年3月，第二次在位', 'second reign', '第二次在位',
     'Died in office', '在位卒', SU, 'monarch', ''),
    ('R016030', 'Abdallah bin Ismail', '阿卜杜拉·伊本·伊斯梅尔', 1729, 1734, C, 'March 1729–September 1734, first reign', '1729年3月—1734年9月，首次在位', '1729, reigned five times',
     '1729年，五度在位', 'Six reigns in enwiki, five in Bosworth', '英文维基作六度，博斯沃思作五度', SU, 'monarch', ''),
    ('R016031', 'Ali bin Ismail', '阿里·伊本·伊斯梅尔', 1734, 1736, C, 'September 1734–February 1736', '1734年9月—1736年2月', '(Ali) Zayn al-Abidin, two reigns',
     '（阿里·）宰因·阿比丁，两度在位', 'Bosworth joins him with Zayn al-Abidin', '博斯沃思将其与宰因·阿比丁合为一人', SU, 'monarch', ''),
    ('R016032', 'Abdallah bin Ismail', '阿卜杜拉·伊本·伊斯梅尔', 1736, 1736, C, 'February–August 1736, second reign', '1736年2—8月，第二次在位', 'as above', '同上', '', '', SU, 'monarch', ''),
    ('R016033', 'Muhammad bin Ismail', '穆罕默德·伊本·伊斯梅尔', 1736, 1738, C, 'August 1736–June 1738', '1736年8月—1738年6月', 'among the contesting sons', '争位诸子之一', '', '', SU, 'monarch', ''),
    ('R016034', 'Al-Mustadi bin Ismail', '穆斯塔迪·伊本·伊斯梅尔', 1738, 1740, C, 'June 1738–February 1740, first reign', '1738年6月—1740年2月，首次在位',
     'Muhammad b. al-Arabiyya al-Mustadi', '穆罕默德·伊本·阿拉比亚·穆斯塔迪', '', '', SU, 'monarch', ''),
    ('R016035', 'Abdallah bin Ismail', '阿卜杜拉·伊本·伊斯梅尔', 1740, 1741, C, 'February 1740–June 1741, third reign', '1740年2月—1741年6月，第三次在位', 'as above', '同上', '', '', SU, 'monarch', ''),
    ('R016036', 'Zin al-Abidin bin Ismail', '宰因·阿比丁·伊本·伊斯梅尔', 1741, 1741, C, 'June–November 1741', '1741年6—11月', 'Ali Zayn al-Abidin', '阿里·宰因·阿比丁', '', '', SU, 'monarch', ''),
    ('R016037', 'Abdallah bin Ismail', '阿卜杜拉·伊本·伊斯梅尔', 1741, 1742, C, 'November 1741–February 1742, fourth reign', '1741年11月—1742年2月，第四次在位', 'as above', '同上', '', '', SU, 'monarch', ''),
    ('R016038', 'Al-Mustadi bin Ismail', '穆斯塔迪·伊本·伊斯梅尔', 1742, 1743, C, 'February 1742–May 1743, second reign', '1742年2月—1743年5月，第二次在位', 'as above', '同上', '', '', SU, 'monarch', ''),
    ('R016039', 'Abdallah bin Ismail', '阿卜杜拉·伊本·伊斯梅尔', 1743, 1747, C, 'May 1743–July 1747, fifth reign', '1743年5月—1747年7月，第五次在位', 'as above', '同上', '', '', SU, 'monarch', ''),
    ('R016040', 'Al-Mustadi bin Ismail', '穆斯塔迪·伊本·伊斯梅尔', 1747, 1748, C, 'July 1747–October 1748, third reign', '1747年7月—1748年10月，第三次在位', 'as above', '同上', '', '', SU, 'monarch', ''),
    ('R016041', 'Abdallah bin Ismail', '阿卜杜拉·伊本·伊斯梅尔', 1748, 1757, C, 'October 1748–November 1757, sixth reign', '1748年10月—1757年11月，第六次在位', 'ending with his death 1757',
     '至1757年卒', '', '', SU, 'monarch', ''),
    ('R016042', 'Muhammad III', '穆罕默德三世', 1757, 1790, C, '1757–1790 (Muhammad bin Abdallah)', '1757—1790年（穆罕默德·伊本·阿卜杜拉）', '1757', '1757年', '', '', SU, 'monarch', ''),
    ('R016043', 'Yazid bin Muhammad', '亚齐德·伊本·穆罕默德', 1790, 1792, C, 'April 1790–February 1792', '1790年4月—1792年2月', '1790', '1790年', 'Died of wounds fighting Hisham', '与希沙姆作战伤重而卒', SU, 'monarch', ''),
    (None, 'Al-Husayn bin Muhammad', '侯赛因·伊本·穆罕默德', 1790, 1794, PR, 'not listed', '未列', 'Husayn, in Marrakech 1790–4', '侯赛因，1790—4年据马拉喀什', CL[0], CL[1], SU, ER, ''),
    (None, 'Hisham bin Muhammad', '希沙姆·伊本·穆罕默德', 1792, 1797, C, 'proclaimed 1792–1797 at Marrakesh (Hisham bin Mohammed)', '1792—1797年于马拉喀什称位（希沙姆·本·穆罕默德条）',
     '1792', '1792年', CL[0] + '; gave up when his followers recognised Sulayman', CL[1] + '；其党人承认苏莱曼后弃位', SU, ER, ''),
    ('R016044', 'Sulayman bin Muhammad', '苏莱曼·伊本·穆罕默德', 1792, 1822, C, 'February 1792–November 1822 (Slimane)', '1792年2月—1822年11月', '1793', '1793年',
     'Proclaimed at Fez (1792); sole sultan from 1797', '于非斯称位（1792年）；1797年起为唯一苏丹', SU, 'monarch', ''),
    ('R016045', 'Abd al-Rahman bin Hisham', '阿卜杜勒-拉赫曼·伊本·希沙姆', 1822, 1859, C, '1822–1859', '1822—1859年', '1822', '1822年', '', '', SU, 'monarch', ''),
    ('R016046', 'Muhammad IV', '穆罕默德四世', 1859, 1873, C, '1859–1873 (Muhammad bin Abd al-Rahman)', '1859—1873年（穆罕默德·伊本·阿卜杜勒-拉赫曼）', '1859', '1859年', '', '', SU, 'monarch', ''),
    ('R016047', 'Hassan I', '哈桑一世', 1873, 1894, C, '1873–1894', '1873—1894年', '1873', '1873年', '', '', SU, 'monarch', ''),
    ('R016048', 'Abd al-Aziz bin Hassan', '阿卜杜勒-阿齐兹·伊本·哈桑', 1894, 1908, C, 'June 1894–August 1908 (deposed)', '1894年6月—1908年8月（被废）', '1894, abdicated 1908',
     '1894年，1908年逊位', 'A boy under Ba Ahmed\'s regency to 1900', '1900年前为巴·艾哈迈德摄政下之少年', SU, 'monarch', ''),
    (None, 'Ba Ahmed', '巴·艾哈迈德', 1894, 1900, C, 'grand vizier and de facto ruler 1894–1900 (Ba Ahmed)', '1894—1900年为大维齐尔与实际统治者（巴·艾哈迈德条）',
     'not listed', '未列', 'Ahmad bin Musa, regent for Abd al-Aziz until his death (May 1900)', '艾哈迈德·伊本·穆萨，为阿卜杜勒-阿齐兹摄政至其卒（1900年5月）', WZ, 'regent', ''),
    (None, 'Bou Hmara', '布·赫马拉', 1902, 1909, C, 'pretender 1902–1909 at Taza and Selouane (Bou Hmara)', '1902—1909年于塔扎与塞卢安之僭位者（布·赫马拉条）', 'not listed (pretenders)',
     '未列（僭位者）', 'Jilali al-Zarhuni, claiming to be the sultan\'s brother Moulay Mohammed; held Taza and the north-east; captured and killed (1909). ' + CL[0],
     '吉拉利·扎尔胡尼，自称苏丹之兄穆莱·穆罕默德；据塔扎与东北部；被俘遭杀（1909年）。' + CL[1], SU, ER, ''),
    (None, 'Abd al-Hafid bin Hassan', '阿卜杜勒-哈菲德·伊本·哈桑', 1907, 1908, C, 'proclaimed at Marrakesh (August 1907), Fez (January 1908); the Hafidiya', '于马拉喀什（1907年8月）与非斯（1908年1月）称位；哈菲德之变',
     '1907', '1907年', CL[0] + '; sultan from August 1908', CL[1] + '；1908年8月起为苏丹', SU, ER, ''),
    ('R016049', 'Abd al-Hafid bin Hassan', '阿卜杜勒-哈菲德·伊本·哈桑', 1908, 1912, C, 'August 1908–March 1912 (abdicated after the Treaty of Fes)', '1908年8月—1912年3月（《非斯条约》后逊位）',
     '1907 (proclaimed), sole ruler 1908', '1907年（称位），1908年独治', 'Signed the Treaty of Fes (30 March 1912)', '签订《非斯条约》（1912年3月30日）', SU, 'monarch', '')]
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title, role, sp in AL:
    R(ALA, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title, role=role, sp=sp)

# --- the added polities (D4, D5 a): 4 rows
for pid_, nm, zh, s, e, cert, le, lz, ie, iz, xe, xz, title, role, sp, ep in [
        (SAL, 'Muhammad ibn Abd al-Qadir', '穆罕默德·伊本·阿卜杜勒-卡迪尔', 1631, None, PR, 'governor of the Kasbah, signatory of the offer to Philip IV (1631)', '卡斯巴总督，献城于腓力四世之文书之签署者（1631年）',
         'the Hornachero leader Mohammed ibn Abd al-Qadir Cerón (The Historical Journal 2023)', '奥尔纳切罗斯首领穆罕默德·伊本·阿卜杜勒-卡迪尔·塞隆（《历史学刊》2023年）',
         'One of the annual governors elected by the diwan; the list of governors is not known', '议会每年所选总督之一；历任总督名单不详', GV, 'head_of_state', '', ''),
        (SAL, 'Abdallah ibn Muhammad al-Hajj', '阿卜杜拉·伊本·穆罕默德·哈吉', 1651, 1661, PR, 'governor 1651–1661 (infobox)', '1651—1661年为总督（信息框）', 'no independent list found', '未见独立列表',
         'The Dila\'i governor, a son of Muhammad al-Hajj; expelled by the rising (1660–1661)', '迪拉总督，穆罕默德·哈吉之子；为起事所逐（1660—1661年）', GV, 'governor_general', '', ''),
        (TAZ, 'Abu Hassun Ali al-Semlali', '阿布·哈松·阿里·塞姆拉利', 1614, 1659, PR, 'leader of the Sous from 1614 (Alawi Sultanate); "Sidi Ali Bou Dmia", amir, died 1659 (Tazerwalt)',
         '1614年起为苏斯首领（阿拉维苏丹国条）；“西迪·阿里·布·德米亚”，埃米尔，1659年卒（塔泽尔瓦尔特条）', 'Abou Hassoun Semlali of the zawiya of Iligh (HEMED, Le Mans)', '伊利格道堂之阿布·哈松·塞姆拉利（勒芒大学HEMED）',
         'Took the title of amir; held Tafilalt 1631–1640', '称埃米尔；1631—1640年据塔菲拉勒特', EM, 'monarch', CI, ''),
        (TAZ, 'Muhammad ibn Ali', '穆罕默德·伊本·阿里', 1659, 1670, PR, 'his son, briefly succeeded; Iligh razed 1670', '其子，短暂继位；1670年伊利格被毁', 'no independent list found', '未见独立列表',
         '', '', EM, 'monarch', '', '')]:
    R(pid_, None, nm, zh, s, e, cert, (le, lz), XB(ie, iz), x=(xe, xz), title=title, role=role, sp=sp, ep=ep)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AR = ('Arabic, the language of the court, the chancery and coinage', '阿拉伯语，宫廷、文书与钱币之语言')
BE_ = ('Berber (Tashelhit, Tamazight, Tarifit), the language of the mountains and much of the countryside', '柏柏尔语（舍卢赫语、塔马齐格特语、塔里菲特语），山区与大部分乡村之语言')
MAL = ('Maliki Sunni Islam', '马利基派逊尼派伊斯兰教')
ATT = []
def STD(pid_, s, e, gov, gnen, gnzh, rel_en, rel_zh, eth, een, ezh, ecert=C, gcert=C):
    ATT.append((pid_, 'government_type', gov, '', s, e, gnen, gnzh, gcert))
    ATT.append((pid_, 'language', 'lang.classical_arabic', 'official', s, e, AR[0], AR[1], C))
    ATT.append((pid_, 'language', 'lang.berber', 'major', s, e, BE_[0], BE_[1], PR))
    ATT.append((pid_, 'religion', 'rel.sunni_islam', 'official', s, e, rel_en, rel_zh, C))
    ATT.append((pid_, 'ethnic_group', eth, 'ruling', s, e, een, ezh, ecert))
STD(SAA, 1510, 1659, 'gov.mon.absolute', 'Hereditary sharifian sultans; the sons of al-Mansur claiming the throne from Fez and Marrakesh (1603–1627)',
    '世袭谢里夫苏丹；曼苏尔诸子自非斯与马拉喀什争王位（1603—1627年）', MAL[0] + ', with the sharifs\' descent from the Prophet and the Jazuli Sufi order as sources of legitimacy',
    MAL[1] + '，以谢里夫之先知后裔身份与贾祖里苏菲派为正统之源', 'eth.arab', 'A sharifian house of the Draa claiming Hasanid Arab descent', '自称哈桑系阿拉伯后裔之德拉河谷谢里夫家族', ecert=PR)
STD(DIL, 1637, 1668, 'gov.theocracy', 'The head of the Dila\'i Sufi lodge, ruling with the tribal levies; styled sultan from 1659',
    '迪拉苏菲道堂之首领，统领部落兵；1659年起称苏丹', MAL[0] + ' of the Jazuli Sufi order', MAL[1] + '（贾祖里苏菲派）', 'eth.berber',
    'The Sanhaja of the Middle Atlas (the Mjjat of the Ait Idrassen)', '中阿特拉斯之桑哈贾部（艾特伊德拉森之姆贾特部）', gcert=PR)
STD(ALA, 1631, 1912, 'gov.mon.absolute', 'Hereditary sharifian sultans ruling through the makhzan', '经马赫赞统治之世袭谢里夫苏丹',
    MAL[0] + '; the sultan as amir al-mu\'minin', MAL[1] + '；苏丹为信士之长官', 'eth.arab', 'The Alaouite sharifs of Tafilalt, of Hasanid Arab descent', '塔菲拉勒特之阿拉维谢里夫，哈桑系阿拉伯后裔', ecert=PR)
ATT.append((SAL, 'government_type', 'gov.rep.oligarchic', '', 1627, 1668, 'A diwan of notables electing a governor and a captain of the Kasbah each year',
            '每年选举卡斯巴总督与长官之显贵议会', PR))
ATT.append((SAL, 'language', 'lang.spanish', 'official', 1627, 1668, 'Spanish, the language of the diwan\'s records', '西班牙语，议会文书之语言', PR))
ATT.append((SAL, 'language', 'lang.classical_arabic', 'major', 1627, 1668, 'Arabic, the language of Old Salé and of religion', '阿拉伯语，旧萨累与宗教之语言', C))
ATT.append((SAL, 'religion', 'rel.sunni_islam', 'official', 1627, 1668, MAL[0], MAL[1], C))
ATT.append((SAL, 'ethnic_group', 'eth.morisco', 'ruling', 1627, 1668, 'The Hornacheros and Andalusians, Moriscos expelled from Spain', '奥尔纳切罗斯人与安达卢斯人，被逐出西班牙之摩里斯科人', C))
STD(TAZ, 1614, 1670, 'gov.mon', 'Hereditary amirs of a saintly (marabout) house', '圣徒（马拉布特）家族之世袭埃米尔', MAL[0] + ' and the cult of Sidi Ahmad ou Moussa',
    MAL[1] + '与西迪·艾哈迈德·乌·穆萨之崇拜', 'eth.berber', 'The Semlala of the Anti-Atlas (Shilha)', '反阿特拉斯之塞姆拉拉部（舍卢赫人）', gcert=PR)
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(SAA, 'place.afughal', 'seat', 1513, 1525, 'Afughal in the Haha (Tidsi in the Sous 1510–1513)', '哈哈之阿富加勒（1510—1513年为苏斯之提德西）', PR),
       (SAA, 'place.marrakesh', 'seat', 1525, 1659, 'Marrakesh', '马拉喀什', C),
       (SAA, 'place.fez', 'secondary', 1603, 1627, 'Fez, the seat of the rival claimants', '非斯，对立争位者之驻地', C),
       (DIL, 'place.dila', 'seat', 1637, 1668, 'The zawiya of Dila (Fez held 1641–1663)', '迪拉道堂（1641—1663年据非斯）', C),
       (ALA, 'place.sijilmasa', 'seat', 1631, 1666, 'Sijilmasa and the ksars of Tafilalt', '西吉勒马萨与塔菲拉勒特诸堡', PR),
       (ALA, 'place.fez', 'seat', 1666, 1672, 'Fez', '非斯', C),
       (ALA, 'place.meknes', 'seat', 1672, 1757, 'Meknes, Ismail\'s imperial city', '梅克内斯，伊斯梅尔之帝都', C),
       (ALA, 'place.marrakesh', 'seat', 1757, 1790, 'Marrakesh, Muhammad III\'s usual seat (the court moved between the imperial cities)', '马拉喀什，穆罕默德三世之常驻地（宫廷往来于诸帝都之间）', PR),
       (ALA, 'place.fez', 'seat', 1790, 1912, 'Fez, with Marrakesh and Meknes as further imperial cities', '非斯，另有马拉喀什与梅克内斯为帝都', PR),
       (SAL, 'place.rabat', 'seat', 1627, 1668, 'The Kasbah of New Salé (Rabat)', '新萨累（拉巴特）之卡斯巴', C),
       (TAZ, 'place.iligh', 'seat', 1614, 1670, 'Iligh', '伊利格', C)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (SAA, 'historiographic', 'Saadian dynasty', '萨阿德王朝', 1510, 1659, 'The ruling house', '统治家族'),
        (SAA, 'alternative', 'Sa\'did Sharifs', '萨阿德谢里夫', 1510, 1659, 'Bosworth\'s heading', '博斯沃思之标题'),
        (DIL, 'alternative', 'Dila\'iya Sultanate', '迪拉苏丹国', 1637, 1668, 'The enwiki alternative name', '英文维基之别名'),
        (ALA, 'historiographic', 'Alawi Sultanate', '阿拉维苏丹国', 1666, 1912, 'The enwiki title (from the capture of Fez)', '英文维基标题（自取非斯起）'),
        (ALA, 'alternative', 'Filali Sharifs', '菲拉利谢里夫', 1631, 1912, 'After Tafilalt (Bosworth)', '因塔菲拉勒特而名（博斯沃思）'),
        (SAL, 'alternative', 'Bou Regreg Republic', '布雷格雷格共和国', 1627, 1668, 'After the river', '因河而名'),
        (SAL, 'alternative', 'Republic of the Two Banks', '两岸共和国', 1627, 1668, 'Old and New Salé', '旧萨累与新萨累'),
        (TAZ, 'historiographic', 'House of Iligh', '伊利格家族', 1614, 1670, 'The ruling house (Pascon)', '统治家族（帕斯孔）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
NP = ('no census exists; modern estimates (S292)', '无户口数据；据今人估计（S292）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
G = lambda name, frm, to, a, y: (a, y, 'gis', CLIO, PR, *cg(f'{name}" {frm} to {to}', f'{name}”{frm}—{to}年'))
EA = lambda pid, a, y, en, zh: (a, y, 'estimate', SRC[pid], DI, en, zh)
EST = lambda p, y, en='', zh='': (p, y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
MO = ('; Morocco', '；摩洛哥')
MEAS = {}
MEAS[SAA] = [(*EA(SAA, 60, 1520, 'the Sous and the Anti-Atlas; Cliopatria draws all Morocco under the Wattasid name to 1555', '苏斯与反阿特拉斯；Cliopatria至1555年以瓦塔斯之名绘全摩洛哥'),
              *EST(0.6, 1520, '; the Sous', '；苏斯')),
             (*EA(SAA, 200, 1535, 'southern Morocco from the Sous to the Tadla', '自苏斯至塔德拉之摩洛哥南部'), *EST(1.5, 1535, '; southern Morocco', '；摩洛哥南部')),
             (*G('Saadi Sultanate', 1556, 1581, 384.4, 1565), *EST(3.5, 1565, *MO)),
             (*G('Saadi Sultanate', 1595, 1599, 841.5, 1597), *EST(4.0, 1597, '; Morocco and the Niger bend, before the plague', '；摩洛哥与尼日尔河曲，瘟疫之前')),
             (*G('Saadi Sultanate', 1612, 1628, 384.1, 1620), *EST(2.5, 1620, '; after the plague of 1597–1603', '；1597—1603年瘟疫之后')),
             (*EA(SAA, 150, 1645, 'Marrakesh, the Haouz and the south after the losses (Cliopatria 384.6 for 1640–1669 draws all Morocco)', '失地后之马拉喀什、豪兹与南部（Cliopatria 1640—1669年作38.46万，绘全摩洛哥）'),
              *EST(1.2, 1645, '; Marrakesh and the south', '；马拉喀什与南部'))]
MEAS[DIL] = [(*EA(DIL, 120, 1650, 'the Middle Atlas, Fez, Meknes, the Gharb and the Taza corridor; no Cliopatria layer', '中阿特拉斯、非斯、梅克内斯、加尔卜与塔扎走廊；Cliopatria无图层'),
              *EST(1.0, 1650, '; the north-west and the Middle Atlas', '；西北部与中阿特拉斯'))]
MEAS[ALA] = [(*EA(ALA, 40, 1650, 'Tafilalt and, from the 1650s, parts of the east; no Cliopatria layer', '塔菲拉勒特，1650年代起兼东部部分地区；Cliopatria无图层'), *EST(0.3, 1650, '; Tafilalt', '；塔菲拉勒特')),
             (*G('Morocco', 1687, 1740, 384.9, 1700), *EST(4.0, 1700, *MO)),
             (*G('Morocco', 1741, 1768, 385.3, 1745), *EST(3.5, 1745, '; after the plague of 1742–1744', '；1742—1744年瘟疫之后')),
             (*G('Morocco', 1769, 1841, 387.6, 1775), *EST(3.8, 1775, *MO)),
             (*G('Morocco', 1769, 1841, 387.6, 1800), *EST(2.5, 1800, '; after the plague of 1799–1800', '；1799—1800年瘟疫之后')),
             (*G('Morocco', 1846, 1860, 387.6, 1850), *EST(3.6, 1850, *MO)),
             (*G('Morocco', 1870, 1884, 386.2, 1880), *EST(4.2, 1880, *MO)),
             (*G('Morocco', 1890, 1904, 358.4, 1900), *EST(4.6, 1900, '; the infobox range 4.5–8 million (1908)', '；信息框作4.5—8百万（1908年）')),
             (*G('Morocco', 1905, 1911, 358.0, 1910), *EST(4.7, 1910, *MO))]
MEAS[SAL] = [(*EA(SAL, 0.05, 1630, 'the twin towns of the Bou Regreg and their gardens (the walled towns 0.91 km²); no Cliopatria layer', '布雷格雷格河口之双城及其园地（城墙内0.91平方公里）；Cliopatria无图层'),
              *EST(0.013, 1630, '; about 13,000 (infobox, 1627–1640)', '；约1.3万（信息框，1627—1640年）')),
             (*EA(SAL, 0.05, 1650, 'as in the previous phase', '同上一阶段'), *EST(0.015, 1650, '; Salé and Rabat', '；萨累与拉巴特')),
             (*EA(SAL, 0.05, 1664, 'as in the previous phase', '同上一阶段'), *EST(0.012, 1664, '; Salé and Rabat', '；萨累与拉巴特'))]
MEAS[TAZ] = [(*EA(TAZ, 150, 1640, 'the Sous, the Anti-Atlas and the Draa, with Tafilalt 1631–1640; no Cliopatria layer', '苏斯、反阿特拉斯与德拉，1631—1640年兼塔菲拉勒特；Cliopatria无图层'),
              *EST(0.6, 1640, '; the Sous and the Draa', '；苏斯与德拉'))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# existing events: the capture of Fez (1549) marks the Saadi phase; Alcácer Quibir the next; the Hispano-Moroccan War affects the Alaouites
d.link_event('E06189', SAA, 'party', PH_, source=SRCA)
d.link_event('E05480', SAA, 'party', PH_, source=SRCA)
d.link_event('E05529', ALA, 'affected', '', source=SRCA)
# the Saadis
ev('Proclamation of al-Qa\'im in the Sous', '卡伊姆于苏斯被拥立', 'evt.succession', 1510, 1510, [(SAA, 'party', ST_), (WAT, 'affected', '')],
   'The tribes of the Sous recognised the sharif Muhammad al-Qa\'im as their leader in the war against the Portuguese at Agadir.', '苏斯诸部奉谢里夫穆罕默德·卡伊姆为对阿加迪尔葡萄牙人之战之首领。', SRCA, certainty=C)
ev('Saadian capture of Marrakesh', '萨阿德攻取马拉喀什', 'evt.invasion', 1524, 1525, [(SAA, 'party', PH_), (WAT, 'affected', '')],
   'Ahmad al-Araj took Marrakesh from its Hintata lords and made it the Saadi capital.', '艾哈迈德·阿拉吉自欣塔塔领主手中取马拉喀什，以为萨阿德之都。', SRCA, certainty=C)
ev('Saadian capture of Agadir', '萨阿德攻取阿加迪尔', 'evt.siege', 1541, 1541, [(SAA, 'party', ''), (POR, 'affected', '')],
   'Mohammed al-Shaykh took the Portuguese fortress of Santa Cruz do Cabo de Gué (March 1541); Portugal abandoned Safi and Azemmour.', '穆罕默德·谢赫攻取葡萄牙之圣克鲁斯堡（1541年3月）；葡萄牙随即放弃萨菲与阿宰穆尔。', SRCA, certainty=C)
ev('Moroccan invasion of the Songhai Empire', '摩洛哥入侵桑海帝国', 'evt.invasion', 1590, 1591, [(SAA, 'party', ''), (SON, 'affected', '')],
   'Judar Pasha\'s army crossed the Sahara and defeated Askia Ishaq II at Tondibi (March 1591); Gao and Timbuktu were occupied.', '朱达尔帕夏之军越撒哈拉，于通迪比击败阿斯基亚伊斯哈格二世（1591年3月）；占加奥与廷巴克图。', SRCA, certainty=C)
ev('Saadian succession war', '萨阿德继承之战', 'evt.civil_war', 1603, 1627, [(SAA, 'party', PH_)],
   'After al-Mansur\'s death his sons Zaydan, Abu Faris and al-Ma\'mun, and later al-Ma\'mun\'s sons, fought for the throne from Fez and Marrakesh.', '曼苏尔卒后，其子宰丹、阿布·法里斯与马蒙，及后马蒙诸子，自非斯与马拉喀什争王位。', SRCA, certainty=C)
ev('Cession of Larache to Spain', '割拉腊什与西班牙', 'evt.treaty', 1610, 1610, [(SAA, 'affected', ''), (CAS, 'party', '')],
   'Al-Ma\'mun handed Larache to Spain for military help (November 1610); Spain also took La Mamora (1614).', '马蒙以拉腊什换取西班牙军援（1610年11月）；西班牙又取马莫拉（1614年）。', SRCA, certainty=C)
ev('Revolt of Abu Mahalli', '阿布·马哈利之叛', 'evt.revolt', 1610, 1613, [(SAA, 'affected', '')],
   'Ahmad ibn Abi Mahalli proclaimed himself Mahdi at Sijilmasa, took the Draa and Marrakesh (1612) and was killed by Zaydan\'s ally Yahya al-Hahi (October 1613).',
   '艾哈迈德·伊本·阿比·马哈利于西吉勒马萨自称马赫迪，取德拉与马拉喀什（1612年），为宰丹之盟友叶海亚·哈希所杀（1613年10月）。', SRCA, certainty=C)
ev('Murder of Ahmad al-Abbas', '艾哈迈德·阿拔斯被杀', 'evt.assassination', 1659, 1659, [(SAA, 'affected', EN_)],
   'The last Saadi sultan was killed by his maternal uncle Abd al-Karim al-Shabani, who held Marrakesh until 1668.', '末代萨阿德苏丹为其舅阿卜杜勒-卡里姆·沙巴尼所杀，后者据马拉喀什至1668年。', SRCA, certainty=C)
# the Dila'iya and the Republic of Salé
ev('Dila\'i rising', '迪拉起事', 'evt.revolt', 1637, 1638, [(DIL, 'party', ST_), (SAA, 'affected', '')],
   'Muhammad al-Hajj raised the Sanhaja of the Middle Atlas and defeated the army sent by Mohammed al-Shaykh al-Saghir (1638).', '穆罕默德·哈吉发动中阿特拉斯之桑哈贾部，击败穆罕默德·谢赫·萨吉尔所遣之军（1638年）。', SRCA)
ev('Dila\'i takeover of Salé', '迪拉接管萨累', 'evt.invasion', 1641, 1641, [(DIL, 'party', ''), (SAL, 'affected', PH_), (SAA, 'affected', '')],
   'The Dila\'iya defeated and killed al-Ayyashi (April 1641), took Fez and Meknes and imposed their overlordship on Salé.', '迪拉败杀阿亚希（1641年4月），取非斯与梅克内斯，并对萨累强加宗主权。', SRCA, certainty=C)
ev('Expulsion of the sultan\'s governor from Salé', '萨累逐苏丹之总督', 'evt.independence', 1627, 1627, [(SAL, 'party', ST_), (SAA, 'affected', '')],
   'The Hornacheros expelled the caid of Zaydan and his garrison from the Kasbah (April 1627) and governed the town through their diwan.', '奥尔纳切罗斯人逐宰丹之卡伊德及其驻军出卡斯巴（1627年4月），以其议会治城。', SRCR, certainty=C)
ev('Rising of Salé against the Dila\'iya', '萨累反迪拉之起事', 'evt.revolt', 1660, 1661, [(SAL, 'party', PH_), (DIL, 'affected', '')],
   'Salé rose against the Dila\'i governor Abdallah and was lost to the Dila\'iya the following year.', '萨累起而反抗迪拉总督阿卜杜拉，次年迪拉失之。', SRCR)
ev('Alaouite submission of Salé', '萨累降于阿拉维', 'evt.annexation', 1668, 1668, [(SAL, 'affected', EN_), (ALA, 'party', '')],
   'Al-Rashid received the submission of Salé and Rabat (June 1668), ending the republic\'s independence.', '拉希德受萨累与拉巴特之降（1668年6月），共和国之独立告终。', SRCR, certainty=C)
# Tazerwalt
ev('Abu Hassun\'s seizure of the Sous', '阿布·哈松夺取苏斯', 'evt.independence', 1614, 1614, [(TAZ, 'party', ST_), (SAA, 'affected', '')],
   'Abu Hassun Ali al-Semlali, grandson of Sidi Ahmad ou Moussa, broke with Zaydan and became master of the Sous and the Draa.', '西迪·艾哈迈德·乌·穆萨之孙阿布·哈松·阿里·塞姆拉利与宰丹决裂，成为苏斯与德拉之主。', SRCR, sp=CI, ep=CI)
ev('Tazerwalt in Tafilalt', '塔泽尔瓦尔特据塔菲拉勒特', 'evt.invasion', 1631, 1640, [(TAZ, 'party', ''), (ALA, 'affected', '')],
   'Abu Hassun garrisoned Tafilalt, held Sharif ibn Ali captive and was driven out by Muhammad ibn Sharif (1640/41).', '阿布·哈松驻军塔菲拉勒特，俘谢里夫·本·阿里，后为穆罕默德·本·谢里夫所逐（1640/41年）。', SRCR)
ev('Alaouite destruction of Iligh', '阿拉维毁伊利格', 'evt.invasion', 1670, 1670, [(TAZ, 'affected', EN_), (ALA, 'party', '')],
   'Al-Rashid\'s army took the Sous and razed Iligh, the Semlali capital.', '拉希德之军取苏斯，毁塞姆拉利之都伊利格。', SRCR, certainty=C)
# the Alaouites
ev('Proclamation of Sharif ibn Ali in Tafilalt', '谢里夫·本·阿里于塔菲拉勒特被拥立', 'evt.succession', 1631, 1631, [(ALA, 'party', ST_)],
   'The people of Sijilmasa proclaimed the head of the Alaouite sharifs emir of Tafilalt.', '西吉勒马萨民众拥阿拉维谢里夫之首领为塔菲拉勒特埃米尔。', SRCA, certainty=C)
ev('Alaouite capture of Fez (1666)', '阿拉维攻取非斯（1666年）', 'evt.siege', 1666, 1666, [(ALA, 'party', PH_), (DIL, 'affected', '')],
   'Al-Rashid, master of Taza and the east, took Fez (June 1666) and was proclaimed sultan.', '据塔扎与东部之拉希德取非斯（1666年6月），称苏丹。', SRCA, certainty=C)
ev('Alaouite conquest of Dila', '阿拉维征服迪拉', 'evt.invasion', 1668, 1668, [(ALA, 'party', ''), (DIL, 'affected', EN_)],
   'Al-Rashid defeated the Dila\'iya at Batn al-Rumman and razed the zawiya (June 1668); the family was exiled to Tlemcen.', '拉希德于巴特恩鲁曼败迪拉，毁其道堂（1668年6月）；其家族被流放至特莱姆森。', SRCA, certainty=C)
ev('Alaouite capture of Marrakesh', '阿拉维攻取马拉喀什', 'evt.siege', 1668, 1669, [(ALA, 'party', '')],
   'Al-Rashid took Marrakesh from the Shabanat usurpers (July 1669) and then the Sous.', '拉希德自沙巴纳篡位者手中取马拉喀什（1669年7月），继取苏斯。', SRCA)
ev('Moroccan recovery of the Atlantic presidios', '摩洛哥收复大西洋诸要塞', 'evt.siege', 1681, 1689, [(ALA, 'party', ''), (CAS, 'affected', ''), (ENG, 'affected', '')],
   'Ismail\'s forces took La Mamora (1681), besieged Tangier until the English abandoned it (1684), and took Larache (1689) and Asilah (1691).',
   '伊斯梅尔之军取马莫拉（1681年），围丹吉尔至英国弃之（1684年），取拉腊什（1689年）与阿西拉（1691年）。', SRCA, certainty=C)
ev('Recovery of Mazagan', '收复马扎甘', 'evt.siege', 1769, 1769, [(ALA, 'party', ''), (POR, 'affected', '')],
   'Muhammad III besieged Mazagan; the Portuguese evacuated their last Moroccan fortress (March 1769).', '穆罕默德三世围马扎甘；葡萄牙撤出其在摩洛哥之最后要塞（1769年3月）。', SRCA, certainty=C)
ev('Battle of Isly', '伊斯利之战', 'evt.battle', 1844, 1844, [(ALA, 'affected', ''), (FRJ, 'party', '')],
   'Bugeaud routed the Moroccan army under the sultan\'s son near Oujda (14 August 1844) after Morocco sheltered Abdelkader.', '摩洛哥庇护阿卜杜卡迪尔后，比若于乌季达附近击溃苏丹之子所率摩洛哥军（1844年8月14日）。', SRCA, certainty=C, wikidata='Q348998')
ev('Rising of Bou Hmara', '布·赫马拉起事', 'evt.revolt', 1902, 1909, [(ALA, 'affected', '')],
   'The pretender Bou Hmara proclaimed himself sultan at Taza, held the north-east with Selouane as his seat and was captured (August 1909) and killed at Fez.',
   '僭位者布·赫马拉于塔扎称苏丹，以塞卢安为驻地据东北部，被俘（1909年8月）后于非斯被杀。', SRCA, certainty=C)
ev('Algeciras Conference', '阿尔赫西拉斯会议', 'evt.congress', 1906, 1906, [(ALA, 'affected', ''), (FR3, 'party', ''), (SP2, 'party', '')],
   'The powers confirmed Moroccan independence in form while giving France and Spain control of the ports\' police and a state bank (7 April 1906).',
   '列强形式上确认摩洛哥独立，而予法国与西班牙以诸港警察与国家银行之控制（1906年4月7日）。', SRCA, certainty=C, wikidata='Q163573')
ev('Hafidiya', '哈菲德之变', 'evt.coup', 1907, 1908, [(ALA, 'party', PH_)],
   'Abd al-Hafid was proclaimed sultan at Marrakesh (August 1907) and at Fez (January 1908) and deposed his brother Abd al-Aziz (August 1908).',
   '阿卜杜勒-哈菲德于马拉喀什（1907年8月）与非斯（1908年1月）称苏丹，废其兄阿卜杜勒-阿齐兹（1908年8月）。', SRCA, certainty=C, wikidata='Q97358280')
ev('Treaty of Fes', '《非斯条约》', 'evt.treaty', 1912, 1912, [(ALA, 'affected', EN_), (FR3, 'party', '')],
   'Abd al-Hafid signed the treaty organising a French protectorate (30 March 1912); Spain received its zone by the treaty of November 1912.',
   '阿卜杜勒-哈菲德签订设立法国保护国之条约（1912年3月30日）；西班牙依1912年11月之条约得其区域。', SRCA, certainty=C, wikidata='Q931982')

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', **kw))
X(name_en='Shabanat usurpers of Marrakesh (1659–1669)', name_zh='马拉喀什之沙巴纳篡位者（1659—1669年）', start=1659, end=1669, outcome='defer', related_polity_id=SAA,
  source=SRCA, start_precision='',
  reason_en='Tested (S292 D3 a): Abd al-Karim al-Shabani, maternal uncle of Ahmad al-Abbas, killed the sultan and held Marrakesh and its region '
  '(1659–1668); his son Abu Bakr lost it to al-Rashid (1669). Both lists end the Saadis in 1659; the regime is named only in the al-Rashid article. '
  'Deferred for a dated source and a test against the internal-takeover reading (R2) and I1–I4',
  reason_zh='检验（S292 D3 a）：艾哈迈德·阿拔斯之舅阿卜杜勒-卡里姆·沙巴尼杀苏丹而据马拉喀什及其周边（1659—1668年）；其子阿布·伯克尔失之于拉希德（1669年）。'
  '两列表皆以萨阿德止于1659年；此政权仅见于拉希德条。待有纪年之来源并依内部夺权读法（R2）与I1—I4检验，暂缓')
X(name_en='Sidi al-Ayachi\'s state in the Gharb (1627–1641)', name_zh='加尔卜之阿亚希政权（1627—1641年）', start=1627, end=1641, outcome='i3', related_polity_id=SAL,
  source=SRCR, end_precision='',
  reason_en='Tested (S292 D6 a): the marabout al-Ayyashi, Zaydan\'s governor of Azemmour, led the war on the Spanish presidios from the Gharb, seceded '
  '(1627), made a treaty with England and was killed by the Dila\'iya (1641). His hold over the Gharb tribes and Old Salé moved with his campaigns '
  'and he kept no seat, administration or succession of his own (the Banu Ghaniya reading, X1217); the town of Salé is the Republic of Salé (D4 a)',
  reason_zh='检验（S292 D6 a）：宰丹之阿宰穆尔总督、马拉布特阿亚希自加尔卜领导对西班牙要塞之战，1627年自立，与英格兰订约，1641年为迪拉所杀。其对加尔卜诸部与旧萨累之'
  '控制随征战而变，无己之驻地、行政与继承（加尼亚家族读法，X1217）；萨累城另为萨累共和国')
X(name_en='Ghailan\'s emirate of the Habt (1653–1673)', name_zh='盖兰之哈布特埃米尔国（1653—1673年）', start=1653, end=1673, outcome='i3', source=SRCR, end_precision='',
  reason_en='Tested (S292 D6 a): Khadir Ghailan, a jihad leader of the Habt, held Ksar el-Kebir, the Fahs of Tangier, Asilah and Tetouan from about '
  '1653, defeated the English at Tangier (1664) and made truces with its governors; driven out by al-Rashid (1668), he fled to Algiers, returned with '
  'Ottoman help after al-Rashid\'s death and was killed by Ismail (2 September 1673). A war leader\'s hold with no institutions of his own: i3',
  reason_zh='检验（S292 D6 a）：哈布特之圣战首领哈迪尔·盖兰约1653年起据大堡、丹吉尔郊野、阿西拉与得土安，1664年于丹吉尔败英军并与其总督休战；1668年为拉希德所逐，'
  '奔阿尔及尔，拉希德卒后借奥斯曼之助复归，1673年9月2日为伊斯梅尔所杀。无己之制度之战争首领之据有：i3')
X(name_en='Naqsis of Tetouan (c. 1600–1687)', name_zh='得土安之纳克西斯家族（约1600—1687年）', start=1600, end=1687, outcome='defer', source=SRCR,
  reason_en='Tested (S292 D7 a): the Naqsis family governed Tetouan as a city-state after the Saadi collapse, received Ghailan (1672) and was overcome '
  'by Ismail\'s armies (1687). No dated list of the family\'s heads and no account of its relation to the Dila\'iya was found: deferred',
  reason_zh='检验（S292 D7 a）：萨阿德崩溃后纳克西斯家族以城邦治得土安，曾接纳盖兰（1672年），1687年为伊斯梅尔之军所平。未见家族首领之纪年名单，亦不知其与迪拉之关系：暂缓')
X(name_en='Abu Mahalli\'s Mahdist rising (1610–1613)', name_zh='阿布·马哈利之马赫迪起事（1610—1613年）', start=1610, end=1613, outcome='i3', related_polity_id=SAA,
  source=SRCA, start_precision='', end_precision='',
  reason_en='Tested (S292): Ahmad ibn Abi Mahalli proclaimed himself Mahdi at Sijilmasa, took the Draa and Marrakesh (1612) and was killed before '
  'Marrakesh (October 1613). A religious rising whose hold moved with the campaign (the Abu Yazid reading): i3',
  reason_zh='检验（S292）：艾哈迈德·伊本·阿比·马哈利于西吉勒马萨自称马赫迪，取德拉与马拉喀什（1612年），1613年10月死于马拉喀什城下。据有随征战而变之宗教起事（阿布·亚齐德读法）：i3')
X(name_en='Dila\'i return under Ahmad ibn Abdallah (1677–1680)', name_zh='艾哈迈德·伊本·阿卜杜拉治下之迪拉复归（1677—1680年）', start=1677, end=1680, outcome='i3', related_polity_id=DIL,
  source=SRCA, start_precision='',
  reason_en='Tested (S292): a grandson of Muhammad al-Hajj returned with the support of Ottoman Algiers, raised the Ait Idrassen and defeated three '
  'government expeditions until Ismail overcame the highland forces; he disappeared in 1680. A tribal rising without a seat: i3',
  reason_zh='检验（S292）：穆罕默德·哈吉之孙借奥斯曼阿尔及尔之支持复归，发动艾特伊德拉森部，三败官军，至伊斯梅尔平定山地之军；1680年下落不明。无驻地之部落起事：i3')
X(name_en='Al-Raisuni in the Jebala (c. 1895–1912)', name_zh='杰巴拉之雷苏尼（约1895—1912年）', start=1895, end=1912, outcome='i3', related_polity_id=ALA, source=SRCR, end_precision='',
  reason_en='Tested (S292, S284 C086): the sharif Ahmad al-Raisuni ruled parts of the Jebala as an outlaw and kidnapper and, by turns, as the sultan\'s '
  'pasha of Tangier (1904–1906, 1908–1912). Outlaw years without a territory of his own and pasha years as the sultan\'s governor: i3. His years in the '
  'Spanish zone (1912–1925) are for B11',
  reason_zh='检验（S292，S284 C086）：谢里夫艾哈迈德·雷苏尼时以盗匪与绑架者之身份、时以苏丹之丹吉尔帕夏（1904—1906、1908—1912年）治杰巴拉之一部。为盗之年无己之领土，'
  '为帕夏之年为苏丹之总督：i3。其于西属区之年代（1912—1925年）属B11')
X(name_en='Al-Hiba\'s sultanate at Tiznit and Marrakesh (1912)', name_zh='希巴于蒂兹尼特与马拉喀什之苏丹政权（1912年）', start=1912, end=1912, outcome='i3', related_polity_id=ALA,
  source=SRCR, start_precision='', end_precision='',
  reason_en='Tested (S292, S284 C086): after the Treaty of Fes Ahmad al-Hiba, son of Ma al-Aynayn, was proclaimed sultan at Tiznit and entered Marrakesh '
  '(18 August 1912); Mangin defeated him at Sidi Bou Othman (6 September 1912). Held Marrakesh for under a month; his later refuge at Kerdous '
  '(to 1919) is for B11: i3',
  reason_zh='检验（S292，S284 C086）：《非斯条约》后，马·艾宁之子艾哈迈德·希巴于蒂兹尼特称苏丹，入马拉喀什（1912年8月18日）；芒然于西迪布奥特曼败之（1912年9月6日）。'
  '据马拉喀什不足一月；其后于凯尔杜斯之避居（至1919年）属B11：i3')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (DIL, SAA, 'split_from', 1637, '', PR, 'The Dila\'i rising against the Saadis', '迪拉起而反萨阿德'),
        (DIL, ALA, 'merged_into', 1668, '', C, 'Al-Rashid destroyed Dila', '拉希德毁迪拉'),
        (SAL, SAA, 'split_from', 1627, '', C, 'The Hornacheros expelled the sultan\'s governor', '奥尔纳切罗斯人逐苏丹之总督'),
        (SAL, DIL, 'vassal_of', 1641, 1661, PR, 'Dila\'i overlordship; a Dila\'i governor from 1651 (the diwan kept)', '迪拉宗主权；1651年起为迪拉总督（议会保留）'),
        (SAL, ALA, 'merged_into', 1668, '', C, 'Salé submitted to al-Rashid', '萨累降于拉希德'),
        (TAZ, SAA, 'split_from', 1614, '', PR, 'Abu Hassun broke with Zaydan', '阿布·哈松与宰丹决裂'),
        (TAZ, ALA, 'merged_into', 1670, '', C, 'Al-Rashid razed Iligh', '拉希德毁伊利格')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Spanish Larache and La Mamora (1610–1689)', '西班牙治下之拉腊什与马莫拉（1610—1689年）', 'colony', 1610, 1689, CAS, SAA, 'MAR', C,
         'Larache, ceded by al-Ma\'mun (1610), and La Mamora (taken 1614) under governors appointed by the Spanish crown, until Ismail took La Mamora (1681) and Larache (1689).',
         '马蒙所割之拉腊什（1610年）与马莫拉（1614年取），由西班牙王室任命之总督治理，至伊斯梅尔取马莫拉（1681年）与拉腊什（1689年）。', SRCA),
        ('English Tangier (1661–1684)', '英属丹吉尔（1661—1684年）', 'colony', 1661, 1684, ENG, '', 'MAR', C,
         'Tangier, received from Portugal in Catherine of Braganza\'s dowry, under English governors and a garrison, abandoned under Moroccan siege (1684).',
         '作为布拉干萨的凯瑟琳之嫁妆自葡萄牙所得之丹吉尔，由英国总督与驻军治理，1684年于摩洛哥围攻下放弃。', SRCA),
        ('French and Spanish occupations in Morocco (1907–1912)', '法国与西班牙在摩洛哥之占领（1907—1912年）', 'military_occupation', 1907, 1912, f'{FR3};{SP2}', '', 'MAR', C,
         'Oujda (March 1907) and Casablanca and the Chaouia (August 1907) under French military command, Fez relieved by a French column (1911) and Larache and '
         'Ksar el-Kebir under Spanish command (1911), until the Treaty of Fes (1912; X1180).',
         '乌季达（1907年3月）与卡萨布兰卡及沙维亚（1907年8月）处法国军事指挥下，法军纵队解非斯之围（1911年），拉腊什与大堡处西班牙指挥下（1911年），至《非斯条约》（1912年；X1180）。', SRCA)]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c): none added
for pid_, name, rel_, q, nen, nzh in [
        (SAA, 'Saadi Sultanate', 'same', 'Q1136188', 'Snapshots 1556 to 1669 (384.1 to 841.5 thousand km², the latter with the Songhai conquests 1595–1599); a 0.65 '
         'remnant to 1740 is an artefact; before 1556 Cliopatria draws Morocco under the Wattasid name; the data has 1510–1659 (date_check)',
         '快照1556—1669年（38.41万至84.15万平方公里，后者含1595—1599年之桑海征服地）；至1740年之0.065万残余为图层瑕疵；1556年前Cliopatria以瓦塔斯之名绘摩洛哥；本数据为1510—1659年（date_check）'),
        (ALA, 'Morocco', 'part', 'Q1028', 'The entity "Morocco" (Q1028) covers 1670–1911 (384.2 to 358.0 thousand km²) and the modern kingdom from 1956; the data has 1631–1912 '
         'for the sultanate (date_check)', '实体“摩洛哥”（Q1028）涵盖1670—1911年（38.42万至35.80万平方公里）及1956年起之现代王国；本数据之苏丹国为1631—1912年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the Marinid, Wattasid and Hafsid phases graded in S291 and the Ottoman Maghreb to come.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
IT = g('C', 'Early modern Maghrebi farming, irrigation and building.', '近代早期马格里布之农耕、灌溉与营建。')
GT = g('B', 'Firearms, sugar mills and monumental building.', '火器、制糖作坊与宏伟营建。')
RT = {
  SAA: [CC(g('C', 'The Sous and its sugar and trade.', '苏斯及其糖业与贸易。'), g('B', 'War on the Portuguese coastal forts.', '对葡萄牙沿海要塞之战。'), L('a jihad movement.', '一圣战运动。'),
           IT, g('C', 'A sharifian leadership of tribes.', '谢里夫领导之部落。'), OR),
        CC(g('B', 'Sugar of the Sous and Marrakesh\'s trade.', '苏斯之糖与马拉喀什之贸易。'), g('A', 'Agadir taken; Wattasids defeated.', '取阿加迪尔；败瓦塔斯。'), g('B', 'Marrakesh restored as a capital.', '马拉喀什复为都城。'),
           GT, g('B', 'A growing sultanate of the south.', '渐兴之南方苏丹国。'), g('C', 'War between the brothers.', '兄弟之间之战争。')),
        CC(g('B', 'Sugar exports and the Saharan trade.', '糖之出口与撒哈拉贸易。'), g('B', 'Held off the Ottomans of Algiers.', '抵御阿尔及尔之奥斯曼人。'), g('B', 'The Saadian tombs begun.', '始建萨阿德陵墓。'),
           GT, g('B', 'All Morocco under one makhzan.', '全摩洛哥归于一马赫赞。'), g('C', 'Succession murders and wars.', '继承之弑杀与战争。')),
        CC(g('A', 'Saharan gold and the sugar trade with England.', '撒哈拉黄金与对英格兰之糖贸易。'), g('S', 'Alcácer Quibir; the conquest of Songhai.', '三王之战；征服桑海。'),
           g('A', 'The El Badi palace and court learning.', '巴迪宫与宫廷学术。'), GT, g('A', 'A strong makhzan and standing army.', '强有力之马赫赞与常备军。'), g('C', 'The plague of 1597–1603.', '1597—1603年之瘟疫。')),
        CC(g('D', 'Trade collapsed in the civil war.', '内战中贸易崩溃。'), g('D', 'Larache and La Mamora lost.', '失拉腊什与马莫拉。'), g('C', 'The Zaydani library lost.', '失宰丹尼图书馆。'), IT,
           g('D', 'Rival sultans in Fez and Marrakesh.', '非斯与马拉喀什之对立苏丹。'), g('D', 'Plague, famine and Mahdist risings.', '瘟疫、饥荒与马赫迪起事。')),
        CC(g('C', 'The south\'s reduced revenue.', '南方缩减之财赋。'), g('D', 'Lost the north to rival powers.', '北方失于诸对立势力。'), OR, IT, g('D', 'Assassinated sultans; a child ruler.', '遇刺之苏丹；幼主。'), g('C', 'Disorder in the provinces.', '各地之乱。'))],
  DIL: [CC(g('C', 'Taxes of Fez and the Gharb; a Dutch treaty.', '非斯与加尔卜之赋税；荷兰条约。'), g('B', 'Defeated the Saadis and al-Ayyashi.', '败萨阿德与阿亚希。'),
           g('B', 'The zawiya\'s library and scholars.', '道堂之图书馆与学者。'), IT, g('C', 'A Sufi lodge ruling through tribes.', '经部落统治之苏菲道堂。'), g('C', 'Revolts in Fez.', '非斯之起事。'))],
  ALA: [CC(g('C', 'The Tafilalt oases and caravans.', '塔菲拉勒特绿洲与商队。'), g('C', 'Wars with Tazerwalt and the Dila\'iya.', '与塔泽尔瓦尔特及迪拉之战。'), L('a regional emirate.', '一地区埃米尔国。'), IT,
           g('C', 'Sharifs proclaimed by the ksars.', '诸堡所拥立之谢里夫。'), g('C', 'Sack of Sijilmasa (1646).', '西吉勒马萨被劫（1646年）。')),
        CC(g('B', 'Corsair and caravan revenue.', '海盗与商队之收入。'), g('A', 'Unified Morocco; took Tangier and Larache.', '统一摩洛哥；取丹吉尔与拉腊什。'), g('B', 'Meknes\'s imperial city.', '梅克内斯之帝都。'),
           GT, g('A', 'Ismail\'s standing army and makhzan.', '伊斯梅尔之常备军与马赫赞。'), g('C', 'Harsh rule and forced labour.', '严酷统治与强制劳役。')),
        CC(g('D', 'Trade and farming ruined by war.', '战争毁坏贸易与农耕。'), g('D', 'The army made and unmade sultans.', '军队废立苏丹。'), OR, IT, g('D', 'Seventeen reigns in thirty years.', '三十年间十七次在位。'),
           g('D', 'Famine and the plague of 1742–1744.', '饥荒与1742—1744年之瘟疫。')),
        CC(g('B', 'Essaouira and the European trade.', '索维拉与欧洲贸易。'), g('C', 'Mazagan retaken; Melilla held out.', '收复马扎甘；梅利利亚未克。'), g('B', 'Religious reform and building.', '宗教改革与营建。'),
           IT, g('B', 'Order restored; treaties abroad.', '恢复秩序；对外订约。'), g('B', 'Relative peace.', '相对和平。')),
        CC(g('C', 'Trade restricted by Sulayman.', '苏莱曼限制贸易。'), g('C', 'Civil war; no foreign wars.', '内战；无对外战争。'), g('B', 'Reformist scholarship at Fez.', '非斯之改革派学术。'), IT,
           g('C', 'Rival claimants to 1797.', '至1797年之对立争位者。'), g('D', 'Plague of 1799–1800.', '1799—1800年瘟疫。')),
        CC(g('C', 'European trade treaties.', '欧洲通商条约。'), g('D', 'Defeated at Isly.', '败于伊斯利。'), OR, IT, g('C', 'A traditional makhzan.', '传统之马赫赞。'), OR),
        CC(g('C', 'Indemnity and customs control.', '赔款与海关控制。'), g('C', 'Lost the Tetouan war; Hassan\'s harkas.', '败于得土安之战；哈桑之征伐。'), OR, g('B', 'Army and fiscal reforms.', '军事与财政改革。'),
           g('B', 'Hassan I\'s active rule.', '哈桑一世之积极统治。'), OR),
        CC(g('D', 'Debt and the tartib failure.', '债务与统一税之失败。'), g('D', 'A pretender held the north-east.', '僭位者据东北部。'), OR, IT, g('C', 'A boy sultan, then a weak one.', '少年苏丹，后为弱主。'),
           g('C', 'Tribal unrest.', '部落动乱。')),
        CC(g('D', 'Foreign loans and customs control.', '外国贷款与海关控制。'), g('D', 'Occupied at Oujda and Casablanca.', '乌季达与卡萨布兰卡被占。'), OR, IT, g('D', 'Civil war; protectorate signed.', '内战；签订保护国条约。'),
           g('D', 'Revolt and foreign occupation.', '起事与外国占领。'))],
  SAL: [CC(g('A', 'Corsair prizes and captive ransoms.', '海盗战利品与俘虏赎金。'), g('B', 'Raids from Iceland to the Channel.', '自冰岛至英吉利海峡之劫掠。'), g('B', 'Morisco culture in Spanish.', '以西班牙语为载体之摩里斯科文化。'),
           g('B', 'Seafaring and fortification.', '航海与筑城。'), g('B', 'An elected diwan.', '选举产生之议会。'), g('C', 'Feuds between the communities.', '诸社群之争。')),
        CC(g('B', 'Corsairing continued.', '海盗活动延续。'), g('C', 'Under Dila\'i overlordship.', '处迪拉宗主权下。'), OR, IT, g('C', 'A diwan under an overlord.', '宗主下之议会。'), OR),
        CC(g('C', 'Corsairing in decline.', '海盗活动衰退。'), g('D', 'Submitted to al-Rashid.', '降于拉希德。'), L('a short phase.', '一短阶段。'), IT, g('C', 'Factions and outside patrons.', '派系与外部庇护者。'), OR)],
  TAZ: [CC(g('B', 'Agadir and the Saharan routes.', '阿加迪尔与撒哈拉商路。'), g('B', 'Took the Draa and Tafilalt.', '取德拉与塔菲拉勒特。'), g('C', 'A saint\'s shrine and zawiya.', '圣徒之陵与道堂。'), IT,
           g('C', 'A marabout house ruling as amirs.', '以埃米尔统治之马拉布特家族。'), OR)]}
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

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
