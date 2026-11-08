"""S36 — Stage 2.8, regional pass G05 North and East Africa, batch B4: polities starting 1500–1899 (26).

Maghreb (Saadians, Beni Abbas, Dila'iya, Alaouites, Beylik of Tunis, Emirate of Mascara), the missing Ottoman regencies of
Algiers and Tripoli, Egypt under Muhammad Ali's house, the Nile and Darfur sultanates (Funj, Darfur, Mahdist State), the
Horn (Aussa, Harar, Jimma, the Somali sultanates), the Great Lakes (Bunyoro, Burundi), Madagascar (Imerina, Boina),
Gaza and Zanzibar. Spans checked against English Wikipedia.
Rules: I1–I3 (+ I3 case note S32), I2 end notes (v1.11), R2 v1.10/v1.11, §3.3, §3.3a (+ v1.13 gap notes), Rus model (S30),
"a polity starts at independence, not at appointment" (S29, S31).
Decisions are switches below (see notes/sessions/2026-11-03-S36-G05-B4.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S36_G05_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S36) -----------------------------------------------------------------------------------------
PRECISION = True      # D1: precision, source and notes on every B4 span
ALGIERS = 1659        # D2: add the Regency of Algiers (missing; I1). 1659 = janissary revolution, rulers elected by the
                      #     diwan, "a sovereign military republic" (enwiki); 1671 = rule of the deys; 1710 = deys take the
                      #     pasha's title, Ottoman pasha no longer sent; None = do not add. Ends with the French conquest (1830)
TRIPOLI = True        # D3: add Karamanli Tripolitania 1711–1793 / 1795–1835 (missing; I1): gap 1793–1795 (Ali Burghul's
                      #     Ottoman restoration, §3.3a); ends with the Ottoman landing and direct rule (1835)
ALAOUITE = 1631       # D4: Alaouites: 1631 = from Sharif ibn Ali's rule in Tafilalt (enwiki dynasty start; same house and
                      #     title, so Tafilalt to Morocco is expansion, like the Saadians counted from the Sous in 1510);
                      #     1666 = keep (al-Rashid takes Fez). Ends with the Treaty of Fez (1912, I2)
GAPS = True           # D5: Darfur gap 1874–1898 (Egyptian, then Mahdist rule; Ali Dinar of the Keira house restored, §3.3);
                      #     Harar gap 1875–1884 (Egyptian occupation; Amir Abdullahi of the same house)
ENDS = True           # D6: I2 ends: Imerina 1895 (protectorate imposed after Antananarivo fell; nominally to 1897);
                      #     Burundi 1903 (Treaty of Kiganda; German claim from 1890 not effective); Habr Yunis 1884 (British
                      #     protectorate treaties); Geledi 1908 (incorporated into Italian Somaliland)
BENI_ABBAS = 1839     # D7: Beni Abbas: 1839 = Ahmed Mokrani becomes French khalifa of the Medjana (I2); 1872 = keep (end of
                      #     the Mokrani revolt)
JIMMA = 'c1830-1884'  # D8: Jimma: 'c1830-1884' = from Abba Jifar I (c. 1830, when the kingdom coalesced; Lewis 1830–1932)
                      #     to vassalage under Shewa (1884, I2: tribute and no foreign relations of its own); 'c1830-1932' =
                      #     the same start, end at annexation (Rus model); 'keep' = 1737–1932
MAHDIST = 1883        # D9: Mahdist State: 1883 = from the capture of El Obeid, the first capital (I3 case note S32: counted
                      #     from the first government holding territory; 1881 proclamation in the note); 1885 = enwiki infobox
                      #     (fall of Khartoum); 1881 = keep
EGYPT = True          # D10: Egypt under Muhammad Ali's house 1805–1882: official names (Eyalet 1805–1867, Khedivate
                      #     1867–1882), ruler titles wali before 1867, end note (British occupation 1882; nominally continued
                      #     until 1914), restoration_of link from the Kingdom of Egypt (1922). Main name kept for 2.14
RELATIONS = True      # D11: succession, split and restoration relations among the B4 polities and their successors

d = Data('.', session='S36')
W = 'enwiki'
C, DIS = 'circa', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def clip(pid, end, why, note=None):
    """Rulers after an earlier end: rows starting after it are deleted, rows running past it end there."""
    for r in d.rulers(pid):
        s, e = int(r['start']), int(r['end'] or 9999)
        if s > end:
            d.delete_ruler(r['ruler_id'], source=W, reason=why)
        elif e > end:
            kw = {'note_en': note[0], 'note_zh': note[1]} if note else {}
            d.set_ruler(r['ruler_id'], end=end, source=W, reason=why, **kw)


def rulers(pid, rows, title, role='monarch'):
    for n, z, s, e, *rest in rows:
        t = rest[0] if rest else title
        d.add_ruler(pid, role=role, title_id=t, name_en=n, name_zh=z, start=s, end=e, source=W, reason='ruler per English Wikipedia')


def grades(pid):
    r = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    return {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}


def new_polity(fields, spans, phases, like, attributes, why):
    pid = d.add_polity(fields={'region_id': 'reg.north_africa', 'evidence_tier': 'A', **fields}, spans=spans, phases=phases,
                       ratings=grades(like), attributes=attributes, source=W, reason_en=why)
    d._say(f'{pid} {fields["name_en"]}: grades copied from {like} as a placeholder; review in Stage 3')
    return pid


B4 = ['P00763', 'P00766', 'P00767', 'P00817', 'P00832', 'P00845', 'P00858', 'P00924', 'P00978', 'P01041', 'P00792', 'P00799',
      'P00808', 'P00840', 'P00849', 'P00850', 'P00851', 'P00853', 'P00876', 'P00880', 'P00885', 'P00893', 'P00936', 'P00968',
      'P01014', 'P01038']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00763': ('Founded at Sennar by Amara Dunqas (1504, traditional date). From 1762 the Hamaj regents ruled through Funj sultans '
                   '(a phase, not a new polity: no new house took the title, R2 v1.10). Conquered by the Turco-Egyptian army of '
                   'Ismail Pasha (1821)',
                   '阿马拉·敦卡斯建都森纳尔（1504年，传统年代）。1762年起哈马吉摄政以丰吉苏丹为号统治（为阶段，非新政体：无新王室称号，R2 v1.10）。1821年为伊斯梅尔帕夏之土耳其-埃及军所灭'),
        'P00766': ('Muhammad al-Qa\'im proclaimed leader in the Sous (1510); took Marrakesh (1525) and Fez (1549; Wattasids ended 1554). '
                   'Divided among rival heirs after al-Mansur (1603); ended with the murder of Ahmad al-Abbas (1659)',
                   '穆罕默德·卡伊姆于苏斯被拥立（1510年）；取马拉喀什（1525年）与非斯（1549年；瓦塔斯王朝1554年亡）。曼苏尔卒后（1603年）诸子分立；1659年艾哈迈德·阿拔斯被杀而亡'),
        'P00767': ('Kabyle kingdom of the Mokrani at Qal\'at Beni Abbas (c. 1510)', '莫克拉尼家族于贝尼阿巴斯堡所建之卡比利亚王国（约1510年）'),
        'P00817': ('Keira sultanate of the Fur; Sulayman Solong is dated c. 1603 by some and to the mid-17th century by others (disputed). '
                   'Ended when al-Zubayr Rahma Mansur took the country for the Khedivate (1874)',
                   '富尔人之凯拉苏丹国；苏莱曼·索隆或定于约1603年，或定于17世纪中叶（有争议）。1874年祖拜尔·拉赫马·曼苏尔为埃及赫迪夫国攻取其地而止'),
        'P00832': ('Sufi lodge of the Middle Atlas whose leaders ruled Fez and the north-west (Fez taken 1641); Muhammad al-Hajj took '
                   'the title of sultan. Destroyed by al-Rashid (1668)',
                   '中阿特拉斯之苏菲道堂，其首领统治非斯与西北部（1641年取非斯）；穆罕默德·哈吉称苏丹。1668年为拉希德所灭'),
        'P00858': ('Husainid beys, hereditary from Husayn ibn Ali (1705) under nominal Ottoman suzerainty. Ends with the Treaty of Bardo '
                   '(May 1881), a French protectorate (I2). Nominally continued until 1957: the beys reigned under the protectorate; '
                   'Muhammad VIII took the title of king at independence (1956)',
                   '侯赛因王朝贝伊，自侯赛因·本·阿里（1705年）起世袭，名义上奉奥斯曼为宗主。1881年5月《巴尔杜条约》成为法国保护国而止（I2）。名义上延续至1957年：保护国时期贝伊在位；独立时（1956年）穆罕默德八世称王'),
        'P00978': ('Abd al-Qadir proclaimed emir by the tribes of western Algeria (1832); recognised by France in the treaties of Desmichels '
                   '(1834) and Tafna (1837). Surrendered to the French (December 1847)',
                   '阿卜杜·卡迪尔为阿尔及利亚西部诸部落拥立为埃米尔（1832年）；德米歇尔条约（1834年）与塔夫纳条约（1837年）获法国承认。1847年12月向法国投降'),
        'P00799': ('Kingdom of the Babiito dynasty; founded in the 16th century by tradition (disputed). Kings before Olimi III (c. 1710) '
                   'are known only from the genealogy and are not entered. Conquered in the British campaigns from 1894 (Kabalega '
                   'fought on until 1899). Nominally continued until 1967: the omukama reigned within the Uganda Protectorate and Uganda until '
                   'the kingdoms were abolished (restored as a cultural institution, 1993)',
                   '比托王朝之王国；据传说立于16世纪（有争议）。奥利米三世（约1710年）以前诸王仅见于世系，未录。1894年起英国征讨而亡（卡巴雷加抗战至1899年）。名义上延续至1967年：奥穆卡马于乌干达保护国及乌干达境内在位，至诸王国被废（1993年复为文化机构）'),
        'P00808': ('Imam Muhammad Jasa moved the Adal capital to Aussa (1577); the imamate declined into Afar control (1734)',
                   '伊玛目穆罕默德·贾萨迁阿达勒之都至奥萨（1577年）；1734年衰落而归阿法尔人掌控'),
        'P00849': ('Hawiye imamate of Hiraab in central Somalia from the late 17th century; known from oral tradition, dates approximate; '
                   'only its last imam is entered',
                   '索马里中部希拉卜之哈维耶伊玛目国，17世纪末起；据口述传统，年代约略；仅录末代伊玛目'),
        'P00851': ('Sakalava kingdom of Boina in north-western Madagascar, founded by Andriamandisoarivo (c. 1690); submitted to Merina '
                   'rule under Radama I (1820s)',
                   '马达加斯加西北部之萨卡拉瓦博伊纳王国，安德里亚曼迪苏阿里武所建（约1690年）；拉达马一世时（1820年代）臣服梅里纳'),
        'P00876': ('Mudaito dynasty of the Afar, from Kadafo (1734). Ends with the Italian occupation (1936). Nominally continued until 1975: the '
                   'sultans reigned under Italian and then Ethiopian rule until the Derg abolished the sultanate',
                   '阿法尔人之穆代托王朝，自卡达福（1734年）起。1936年意大利占领而止。名义上延续至1975年：苏丹于意大利继而埃塞俄比亚统治下在位，至德尔格废除苏丹国'),
        'P00885': ('Isaaq sultanate under the Guled line (c. 1750). Ends with the British protectorate treaties (1884–1886, I2). Nominally continued: '
                   'the sultan\'s title survived under the protectorate and after independence as a traditional office',
                   '古莱德一系之伊萨克苏丹国（约1750年）。1884—1886年英国保护条约而止（I2）。名义上延续：苏丹称号于保护国时期及独立后作为传统职位存续'),
        'P00936': ('Majeerteen sultanate of the north-eastern Somali coast. Italian protectorate (1889, I2); nominally continued until the '
                   'Italian conquest (1927)', '索马里东北海岸之马吉尔廷苏丹国。1889年成为意大利保护国（I2）；名义上延续至1927年意大利征服'),
        'P00968': ('Nguni state founded by Soshangane after the Mfecane (c. 1824). Ended with Ngungunyane\'s capture by the Portuguese '
                   '(December 1895)', '姆菲卡尼后索尚加内所建之恩古尼国家（约1824年）。1895年12月恩古尼亚内为葡萄牙所俘而亡'),
        'P01014': ('Said bin Sultan\'s realm divided at his death: Zanzibar under Majid (1856; Canning Award 1861). British protectorate '
                   '(1890, I2). Nominally continued until 1964: the sultans reigned under the protectorate; independent for a month '
                   '(December 1963) before the revolution of January 1964',
                   '赛义德·本·苏丹卒后其领土分治：桑给巴尔归马吉德（1856年；1861年坎宁裁决）。1890年成为英国保护国（I2）。名义上延续至1964年：保护国时期苏丹在位；1963年12月独立一月，1964年1月革命'),
        'P01038': ('Founded by Yusuf Ali Kenadid after his break with the Majeerteen sultan (c. 1878). Italian protectorate (1889, I2); '
                   'nominally continued until the Italian conquest (1925)',
                   '优素福·阿里·凯纳迪德与马吉尔廷苏丹决裂后所建（约1878年）。1889年成为意大利保护国（I2）；名义上延续至1925年意大利征服'),
    }
    CIRCA_START = {'P00763', 'P00767', 'P00817', 'P00799', 'P00849', 'P00851', 'P00885', 'P00968', 'P01038'}
    CIRCA_END = {'P00849'}
    DISP = {'P00817', 'P00799', 'P00849'}
    HANDLED = {'P00767', 'P00817', 'P00840', 'P00845', 'P00792', 'P00850', 'P00853', 'P00880', 'P00893', 'P00924', 'P01041'}
    for pid in B4:
        if pid in HANDLED and pid not in NOTES:
            continue
        kw = {}
        if pid in CIRCA_START:
            kw['start_precision'] = C
        if pid in CIRCA_END:
            kw['end_precision'] = C
        if pid in DISP:
            kw['certainty'] = DIS
        if pid in NOTES and pid not in ('P00767', 'P00817'):
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        if pid in ('P00767', 'P00817'):
            continue                                                   # notes written with D5/D7 below
        span(pid, **kw)

# ---- D2 Regency of Algiers -------------------------------------------------------------------------------------------
if ALGIERS:
    d.add_term('titles', id='title.agha', en='Agha', zh='阿迦', gender='m', source=W)
    d.add_term('titles', id='title.dey', en='Dey', zh='德伊', gender='m', source=W)
    ALG_RULERS = [
        ('Khalil Agha', '哈利勒·阿迦', 1659, 1660, 'title.agha'), ('Ramadan Agha', '拉马丹·阿迦', 1660, 1661, 'title.agha'),
        ('Chabane Agha', '沙班·阿迦', 1661, 1665, 'title.agha'), ('Ali Agha', '阿里·阿迦', 1665, 1671, 'title.agha'),
        ('Mohamed Trik', '穆罕默德·特里克', 1671, 1682), ('Baba Hassan', '巴巴·哈桑', 1682, 1683),
        ('Mezzo Morto Hüseyin Pasha', '梅佐·莫尔托·侯赛因帕夏', 1683, 1688), ('Hadj Ahmed Chabane', '哈吉·艾哈迈德·沙班', 1688, 1695),
        ('Hadj Ahmed', '哈吉·艾哈迈德', 1695, 1698), ('Hadj Hassen Chaouch', '哈吉·哈桑·沙乌什', 1699, 1700),
        ('Hadj Moustapha', '哈吉·穆斯塔法', 1700, 1705), ('Hussein Khodja', '侯赛因·霍贾', 1705, 1707),
        ('Mohamed Bektach', '穆罕默德·贝克塔什', 1707, 1710), ('Dely Ibrahim', '德利·易卜拉欣', 1710, 1710),
        ('Baba Ali Chaouche', '巴巴·阿里·沙乌什', 1710, 1718), ('Mohamed Ben Hassen', '穆罕默德·本·哈桑', 1718, 1724),
        ('Baba Abdi', '巴巴·阿卜迪', 1724, 1732), ('Baba Ibrahim', '巴巴·易卜拉欣', 1732, 1745),
        ('Ibrahim Kouchouk', '易卜拉欣·库丘克', 1745, 1748), ('Mohamed Ibn Bekir', '穆罕默德·伊本·贝基尔', 1748, 1754),
        ('Baba Ali Bou Sebâa', '巴巴·阿里·布塞巴', 1754, 1766), ('Muhammad ben Othman', '穆罕默德·本·奥斯曼', 1766, 1791),
        ('Sidi Hassan', '西迪·哈桑', 1791, 1798), ('Mustapha', '穆斯塔法', 1798, 1805),
        ('Ahmed bin Ali Khodja', '艾哈迈德·本·阿里·霍贾', 1805, 1808), ('Ali ben Mohamed', '阿里·本·穆罕默德', 1808, 1809),
        ('Hadj Ali', '哈吉·阿里', 1809, 1815), ('Hadj Mohamed', '哈吉·穆罕默德', 1815, 1815), ('Omar Agha', '奥马尔·阿迦', 1815, 1817),
        ('Ali Khodja', '阿里·霍贾', 1817, 1818), ('Hussein', '侯赛因', 1818, 1830)]
    PH = [('Rule of the aghas', '阿迦统治', 1659, 1670), ('Rule of the deys', '德伊统治', 1671, 1709),
          ('Dey-pashas', '德伊兼帕夏', 1710, 1830)]
    PH = [(a, b, max(s, ALGIERS), e) for a, b, s, e in PH if e >= ALGIERS]
    START_NOTE = {1659: ('the janissary revolution (1659): rulers elected by the diwan instead of appointed by the sultan, "a sovereign '
                         'military republic" (enwiki); the pasha kept only a ceremonial role. Aghas to 1671, then deys; from 1710 the deys '
                         'also held the pasha\'s title',
                         '自1659年禁卫军革命起：统治者由迪万选举而非苏丹任命，“主权军事共和国”（英文维基）；帕夏仅存礼仪地位。1671年前为阿迦，其后为德伊；1710年起德伊兼领帕夏称号'),
                  1671: ('the rule of the deys (1671), whose centralised government and own foreign policy made Algiers de facto independent; '
                         'from 1710 the deys also held the pasha\'s title',
                         '自德伊统治（1671年）起，其集权政府与独立外交使阿尔及尔事实独立；1710年起德伊兼领帕夏称号'),
                  1710: ('1710, when Baba Ali Chaouch refused the pasha sent from Istanbul and the deys took the pasha\'s title',
                         '自1710年起，巴巴·阿里·沙乌什拒纳伊斯坦布尔所遣帕夏，德伊兼领帕夏称号')}[ALGIERS]
    alg = new_polity(
        {'name_en': 'Regency of Algiers', 'name_zh': '阿尔及尔摄政国', 'present_day_codes': 'DZA',
         'founder_en': ALG_RULERS[[r[2] for r in ALG_RULERS].index(ALGIERS)][0] if ALGIERS in [r[2] for r in ALG_RULERS] else '',
         'founder_zh': ALG_RULERS[[r[2] for r in ALG_RULERS].index(ALGIERS)][1] if ALGIERS in [r[2] for r in ALG_RULERS] else ''},
        [{'start': ALGIERS, 'end': 1830,
          'note_en': 'Ottoman province from 1516–1519; counted from ' + START_NOTE[0] + '. Nominal Ottoman suzerainty does not disqualify '
                     '(I1). Ended by the French conquest (Algiers taken 5 July 1830)',
          'note_zh': '1516—1519年起为奥斯曼行省；' + START_NOTE[1] + '。名义上之奥斯曼宗主权不影响收录（I1）。1830年7月5日法国攻陷阿尔及尔而亡'}],
        [{'name_en': a, 'name_zh': b, 'start': s, 'end': e} for a, b, s, e in PH], 'P00858',
        [{'attribute': 'ethnic_group', 'value_id': 'eth.turkish', 'role': 'ruling'},
         {'attribute': 'language', 'value_id': 'lang.ottoman_turkish', 'role': 'official'},
         {'attribute': 'language', 'value_id': 'lang.arabic', 'role': 'official', 'is_primary': 'false'},
         {'attribute': 'religion', 'value_id': 'rel.sunni_islam', 'role': 'official'},
         {'attribute': 'capital', 'value_id': 'place.algiers', 'role': 'symbolic'}],
        f'missing polity: Regency of Algiers {ALGIERS}–1830 (enwiki; de facto independent under nominal Ottoman suzerainty)')
    rulers(alg, [r for r in ALG_RULERS if r[2] >= ALGIERS or r[3] > ALGIERS], 'title.dey')
    for r in d.rulers(alg):
        if int(r['start']) < ALGIERS:
            d.set_ruler(r['ruler_id'], start=ALGIERS, source=W, reason='clipped to the span')

# ---- D3 Karamanli Tripolitania ---------------------------------------------------------------------------------------
if TRIPOLI:
    d.add_term('titles', id='title.pasha', en='Pasha', zh='帕夏', gender='m', source=W)
    d.add_term('places', id='place.tripoli_libya', en='Tripoli', zh='的黎波里', modern_en='Tripoli', modern_zh='的黎波里',
               country='LBY', lat='32.8872', lon='13.1913', source=W)
    tri = new_polity(
        {'name_en': 'Karamanli Tripolitania', 'name_zh': '卡拉曼利的黎波里塔尼亚', 'present_day_codes': 'LBY',
         'founder_en': 'Ahmed Karamanli', 'founder_zh': '艾哈迈德·卡拉曼利'},
        [{'start': 1711, 'end': 1793,
          'note_en': 'Ahmed Karamanli, a Kouloughli cavalry officer, killed the Ottoman governor and seized Tripoli (July 1711); the Porte '
                     'recognised him as pasha. Hereditary rule under nominal Ottoman suzerainty, with its own treaties and corsair wars '
                     '(I1). Ends when the Ottoman officer Ali Burghul deposed the Karamanli and restored Ottoman rule (July 1793)',
          'note_zh': '库卢格利骑兵军官艾哈迈德·卡拉曼利杀奥斯曼总督，夺取的黎波里（1711年7月）；奥斯曼承认其为帕夏。名义上奉奥斯曼为宗主而世袭统治，自行缔约、自行进行海盗战争（I1）。1793年7月奥斯曼军官阿里·布尔古勒废卡拉曼利、恢复奥斯曼统治而止'},
         {'start': 1795, 'end': 1835,
          'note_en': 'After a gap (1793–1795: Ottoman rule restored by Ali Burghul), Ahmed II and Yusuf Karamanli retook Tripoli with '
                     'the help of the bey of Tunis (January 1795): same house and title (§3.3). Yusuf fought the First Barbary War with '
                     'the United States (1801–1805). Ended when an Ottoman fleet landed and restored direct rule (May 1835)',
          'note_zh': '经中断（1793—1795年：阿里·布尔古勒恢复奥斯曼统治）后，艾哈迈德二世与优素福·卡拉曼利借突尼斯贝伊之助收复的黎波里（1795年1月）：同一王室与称号（§3.3）。'
                     '优素福与美国进行第一次巴巴里战争（1801—1805年）。1835年5月奥斯曼舰队登陆、恢复直接统治而亡'}],
        [{'name_en': 'Early Karamanli rule', 'name_zh': '卡拉曼利早期统治', 'start': 1711, 'end': 1793},
         {'name_en': 'Yusuf Karamanli and the Barbary Wars', 'name_zh': '优素福·卡拉曼利与巴巴里战争', 'start': 1795, 'end': 1835}], 'P00858',
        [{'attribute': 'ethnic_group', 'value_id': 'eth.turkish', 'role': 'ruling'},
         {'attribute': 'language', 'value_id': 'lang.arabic', 'role': 'official'},
         {'attribute': 'religion', 'value_id': 'rel.sunni_islam', 'role': 'official'},
         {'attribute': 'capital', 'value_id': 'place.tripoli_libya', 'role': 'symbolic'}],
        'missing polity: Karamanli Tripolitania 1711–1835 (enwiki Karamanli dynasty; de facto independent under nominal Ottoman suzerainty)')
    rulers(tri, [('Ahmed I Karamanli', '艾哈迈德一世·卡拉曼利', 1711, 1745), ('Mehmed Karamanli', '穆罕默德·卡拉曼利', 1745, 1754),
                 ('Ali I Karamanli', '阿里一世·卡拉曼利', 1754, 1793), ('Ahmed II Karamanli', '艾哈迈德二世·卡拉曼利', 1795, 1795),
                 ('Yusuf Karamanli', '优素福·卡拉曼利', 1795, 1832), ('Ali II Karamanli', '阿里二世·卡拉曼利', 1832, 1835)], 'title.pasha')

# ---- D4 Alaouites ----------------------------------------------------------------------------------------------------
ALA_END = ('Ends with the Treaty of Fez (March 1912), a French protectorate (I2). Nominally continued until 1957: the sultans reigned '
           'under the protectorate; Mohammed V took the title of king after independence (1957)',
           '1912年3月《非斯条约》成为法国保护国而止（I2）。名义上延续至1957年：保护国时期苏丹在位；独立后（1957年）穆罕默德五世称王')
if ALAOUITE == 1631:
    span('P00845', start=1631, certainty=DIS,
         note_en='Alaouite sultanate. Sharif ibn Ali took power in Tafilalt (1631); his sons Muhammad (from 1636) and al-Rashid (from '
                 '1664) expanded it; al-Rashid took Fez (1666) and Marrakesh (1668). Same house and title throughout, so Tafilalt to '
                 'Morocco is expansion, not a new polity (start disputed: Tafilalt was contested by the Semlali of Iligh in the 1630s). ' + ALA_END[0],
         note_zh='阿拉维苏丹国。谢里夫·本·阿里于塔菲拉勒特掌权（1631年）；其子穆罕默德（1636年起）与拉希德（1664年起）扩张；拉希德取非斯（1666年）与马拉喀什（1668年）。'
                 '始终同一王室与称号，故自塔菲拉勒特至摩洛哥为扩张而非新政体（起始有争议：1630年代塔菲拉勒特为伊利格之塞姆拉利所争）。' + ALA_END[1])
    d.add_ruler('P00845', role='monarch', title_id='title.emir', name_en='Sharif ibn Ali', name_zh='谢里夫·本·阿里', start=1631, end=1636,
                source=W, reason='first Alaouite ruler of Tafilalt', note_en='emir of Tafilalt; abdicated formally 1640',
                note_zh='塔菲拉勒特埃米尔；1640年正式逊位')
    d.add_ruler('P00845', role='monarch', title_id='title.sultan', name_en='Muhammad ibn Sharif', name_zh='穆罕默德·本·谢里夫',
                start=1636, end=1664, source=W, reason='sultan of Tafilalt', note_en='sultan of Tafilalt; killed by al-Rashid',
                note_zh='塔菲拉勒特苏丹；为拉希德所杀')
    d.set_ruler('R016025', start=1664, source=W, reason='sultan of Tafilalt from 1664; of Morocco from 1666 (Fez)',
                note_en='sultan of Tafilalt from 1664; took Fez 1666', note_zh='1664年为塔菲拉勒特苏丹；1666年取非斯')
    d.add_name('P00845', 'historiographic', 'Sultanate of Tafilalt', '塔菲拉勒特苏丹国', start=1631, end=1666, source=W)
else:
    span('P00845', note_en='Alaouite sultanate; al-Rashid took Fez (1666). ' + ALA_END[0], note_zh='阿拉维苏丹国；拉希德取非斯（1666年）。' + ALA_END[1])
d.add_name('P00845', 'conventional', 'Alaouite Sultanate', '阿拉维苏丹国', source=W)

# ---- D5 gaps ---------------------------------------------------------------------------------------------------------
DAR1 = NOTES['P00817'] if PRECISION else ('', '')
HAR1 = ('Founded when Emir Ali ibn Daud broke with the Imamate of Aussa (1647)', '埃米尔阿里·本·达乌德与奥萨伊玛目国决裂而立（1647年）')
if GAPS:
    d.add_gap('P00817', last_year=1874, resume_year=1898, source=W,
              reason_en='Egyptian conquest under al-Zubayr (1874), then Mahdist rule (1884–1898)')
    span('P00817', 1, start_precision=C, certainty=DIS, note_en=DAR1[0], note_zh=DAR1[1])
    span('P00817', 2, note_en='After a gap (1874–1898: Egyptian, then Mahdist rule), Ali Dinar, a grandson of Muhammad al-Fadl, '
                              'escaped from Omdurman after the battle (September 1898) and restored the sultanate at El Fasher: same house '
                              'and title (§3.3). Paid tribute to Anglo-Egyptian Sudan from 1899 but kept his own administration and army (I1). '
                              'Ended by the British invasion (1916)',
         note_zh='经中断（1874—1898年：埃及继而马赫迪统治）后，穆罕默德·法德勒之孙阿里·迪纳尔于恩图曼之战（1898年9月）后脱身，于法希尔复国：'
                 '同一王室与称号（§3.3）。1899年起向英埃苏丹纳贡，惟保有自身行政与军队（I1）。1916年英国入侵而亡')
    d.set_ruler('R015723', start=1898, source=W, reason='restored the sultanate in 1898 (recognised by the Sudan government 1899)')
    d.add_gap('P00840', last_year=1875, resume_year=1884, source=W, reason_en='Egyptian occupation (Harar taken 11 October 1875)')
    span('P00840', 1, note_en=HAR1[0] + '. Ends with the Egyptian occupation (11 October 1875; Emir Muhammad ceded his powers)',
         note_zh=HAR1[1] + '。1875年10月11日埃及占领而止（埃米尔穆罕默德让出权力）')
    span('P00840', 2, note_en='After a gap (1875–1884: Egyptian occupation), the Egyptians withdrew and left Amir Abdullahi, son of Emir '
                              'Muhammad, as ruler (late 1884; evacuation completed 1885): same house and title (§3.3). Ended by Menelik II '
                              'after the Battle of Chelenqo (January 1887)',
         note_zh='经中断（1875—1884年：埃及占领）后，埃及撤军，留埃米尔穆罕默德之子阿卜杜拉希为统治者（1884年末；1885年撤离完毕）：同一王室与称号（§3.3）。'
                 '1887年1月切莱恩科之战后为孟尼利克二世所灭')
else:
    span('P00817', start_precision=C, certainty=DIS, note_en=DAR1[0], note_zh=DAR1[1])
    span('P00840', note_en=HAR1[0], note_zh=HAR1[1])

# ---- D6 I2 ends ------------------------------------------------------------------------------------------------------
IME = ('Merina kingdom from Andriamanelo (c. 1540). Divided among four sons of Andriamasinavalona (c. 1710); the Ambohimanga line is '
       'followed until Andrianampoinimerina reunited Imerina (1787–1793). Radama I was recognised by Britain as King of Madagascar (1817)',
       '自安德里亚马内洛（约1540年）起之梅里纳王国。约1710年安德里亚马西纳瓦洛纳四子分治；以安布希曼加一系承续，至安德里亚南普安梅里纳重新统一伊默里纳（1787—1793年）。'
       '1817年拉达马一世获英国承认为马达加斯加国王')
if ENDS:
    span('P00792', start_precision=C, end=1895, drop_phases=True,
         note_en=IME[0] + '. The protectorate treaty of 1885 was disputed (the Malagasy text conceded no control of foreign relations). '
                 'Ends when the French took Antananarivo and Ranavalona III accepted the protectorate (30 September – 1 October 1895, I2). '
                 'Nominally continued until 1897: the queen reigned under the protectorate, Madagascar was annexed (1896) and she was '
                 'exiled (February 1897)',
         note_zh=IME[1] + '。1885年保护条约有争议（马达加斯加文本未让渡外交）。1895年9月30日至10月1日法军攻陷塔那那利佛、拉纳瓦洛娜三世接受保护而止（I2）。'
                 '名义上延续至1897年：女王于保护国下在位，1896年马达加斯加被兼并，1897年2月女王被流放')
    clip('P00792', 1895, 'French protectorate from 1895 (I2)', ('reigned under the French protectorate until exiled (1897)',
                                                               '法国保护下在位至1897年被流放'))
    d.add_name('P00792', 'official', 'Kingdom of Madagascar', '马达加斯加王国', start=1817, end=1895, source=W)
    span('P00850', start_precision=C, end=1903, certainty=DIS, drop_phases=True,
         note_en='Kingdom founded by Ntare Rushatsi (c. 1680, traditional; disputed). Assigned to German East Africa (1890) but not '
                 'controlled until Mwezi IV Gisabo accepted German rule in the Treaty of Kiganda (June 1903, I2). Nominally continued '
                 'until 1962: the mwami reigned under German and Belgian rule (restored as an independent kingdom, 1962)',
         note_zh='恩塔雷·鲁沙齐所建之王国（约1680年，传统年代；有争议）。1890年划归德属东非，惟至1903年6月姆韦齐四世·吉萨博以基甘达条约接受德国统治方受控（I2）。'
                 '名义上延续至1962年：姆瓦米在德国与比利时统治下在位（1962年复为独立王国）')
    d.set_ruler('R016091', end=1903, source=W, reason='Treaty of Kiganda (1903, I2)', note_en='reigned under German rule until 1908',
                note_zh='德国统治下在位至1908年')
    span('P00893', start_precision=C, end=1884, certainty=DIS, drop_phases=True,
         note_en='Habr Yunis sultanate, split from the Isaaq sultanate under Sugulleh Ainanshe (c. 1769). Ends with the British '
                 'protectorate treaties with the Isaaq clans (1884–1886, I2; year disputed). Nominally continued: the sultan\'s title '
                 'survived under the British Somaliland Protectorate as a traditional office',
         note_zh='苏古莱·艾纳什时自伊萨克苏丹国分出之哈布尔尤尼斯苏丹国（约1769年）。1884—1886年英国与伊萨克诸氏族订立保护条约而止（I2；年份有争议）。名义上延续：英属索马里兰保护国下苏丹保有称号')
    clip('P00893', 1884, 'British protectorate from 1884 (I2)')
    span('P00853', start_precision=C, end=1908,
         note_en='Geledi sultanate of the Shabelle valley at Afgooye (c. 1695). Incorporated into Italian Somaliland (3 September 1908, I2)',
         note_zh='阿夫戈耶谢贝利河谷之格勒迪苏丹国（约1695年）。1908年9月3日并入意属索马里兰（I2）')
    clip('P00853', 1908, 'incorporated into Italian Somaliland (1908, I2)')
else:
    span('P00792', start_precision=C, note_en=IME[0], note_zh=IME[1])
    span('P00850', start_precision=C, certainty=DIS)
    span('P00893', start_precision=C)
    span('P00853', start_precision=C)

# ---- D7 Beni Abbas ---------------------------------------------------------------------------------------------------
BA0 = NOTES['P00767'] if PRECISION else ('Kingdom of the Mokrani', '莫克拉尼王国')
if BENI_ABBAS == 1839:
    span('P00767', start_precision=C, certainty=DIS, end=1839, drop_phases=True,
         note_en=BA0[0] + '; tributary at times to the Regency of Algiers but self-governing (I1). Ends when Ahmed Mokrani accepted '
                 'appointment as French khalifa of the Medjana (1839, I2). Nominally continued until 1872: the Mokrani served as '
                 'French officials (bachagha) until the Mokrani revolt (1871–1872). Rulers between 1783 and 1838 are not known',
         note_zh=BA0[1] + '；时向阿尔及尔摄政国纳贡，惟自治（I1）。1839年艾哈迈德·莫克拉尼受任为法国之迈贾纳哈里发而止（I2）。名义上延续至1872年：莫克拉尼家族任法国官员（巴沙加），至莫克拉尼起义（1871—1872年）。1783至1838年间统治者不详')
    clip('P00767', 1839, 'French khalifa of the Medjana from 1839 (I2)', ('French khalifa of the Medjana from 1839', '1839年起为法国之迈贾纳哈里发'))
    t = next((r for r in d.t['vocab/titles'] if r['id'] == 'title.bachagha'), None)
    if t and not any(r['title_id'] == 'title.bachagha' for r in d.t['rulers']):
        d.t['vocab/titles'].remove(t); d._touch('vocab/titles')
        d._note('delete_row', 'title.bachagha', 'titles: French colonial office of the Mokrani after 1839, no longer used', W)
else:
    span('P00767', start_precision=C, certainty=DIS,
         note_en=BA0[0] + '. French khalifa of the Medjana from 1839; ended with the Mokrani revolt (1871–1872). Rulers between 1783 '
                 'and 1838 are not known', note_zh=BA0[1] + '。1839年起为法国之迈贾纳哈里发；莫克拉尼起义（1871—1872年）后亡。1783至1838年间统治者不详')

# ---- D8 Jimma --------------------------------------------------------------------------------------------------------
JIM = ('Gibe kingdom of the Oromo; it coalesced under Abba Jifar I (c. 1830), when it took the name Jimma Abba Jifar (earlier Diggo '
       'chiefdoms from the 18th century)', '奥罗莫人之吉贝王国；阿巴·吉法尔一世时（约1830年）成形，称吉马·阿巴·吉法尔（此前为18世纪起之迪戈酋邦）')
if JIMMA == 'c1830-1884':
    span('P00880', start=1830, start_precision=C, end=1884, drop_phases=True,
         note_en=JIM[0] + '. Abba Jifar II submitted to Menelik of Shewa (1882–1884) and paid tribute, keeping his internal government but '
                 'no foreign relations or wars of his own (I2). Nominally continued until 1932: annexed by Ethiopia at his death',
         note_zh=JIM[1] + '。阿巴·吉法尔二世臣服舍瓦之孟尼利克（1882—1884年）并纳贡，保有内政而无自主外交与战争（I2）。名义上延续至1932年：其卒后为埃塞俄比亚兼并')
    clip('P00880', 1884, 'vassal of Shewa from 1884 (I2)', ('reigned as a tributary of Shewa and Ethiopia until 1932', '作为舍瓦与埃塞俄比亚之纳贡者在位至1932年'))
elif JIMMA == 'c1830-1932':
    span('P00880', start=1830, start_precision=C, drop_phases=True,
         note_en=JIM[0] + '. Tributary to Shewa from 1884 and Ethiopia from 1889 with its own administration (Rus model); annexed by '
                 'Ethiopia at the death of Abba Jifar II (1932)',
         note_zh=JIM[1] + '。1884年起向舍瓦、1889年起向埃塞俄比亚纳贡，保有自身行政（罗斯模式）；1932年阿巴·吉法尔二世卒后为埃塞俄比亚兼并')
else:
    span('P00880', note_en=JIM[0], note_zh=JIM[1])

if JIMMA != 'keep':
    d.absorb_phase('P00880-02', source=W, reason='one-year first phase after the start moved to c. 1830')
    d.set_phase('P00880-01', name_en='Expansion and Apex', source=W, reason='phase now covers the whole kingdom')

# ---- D9 Mahdist State ------------------------------------------------------------------------------------------------
MAH_END = ('Omdurman fell to the Anglo-Egyptian army (2 September 1898); ended with the Khalifa\'s death at Umm Diwaykarat '
           '(24 November 1899)', '恩图曼为英埃军所陷（1898年9月2日）；1899年11月24日哈里发战死乌姆迪瓦伊卡拉特而亡')
if MAHDIST in (1883, 1885):
    why = {1883: ('the capture of El Obeid, which became the first Mahdist capital (January 1883; I3 case note S32: counted from the first '
                  'government holding territory)', '攻取欧拜伊德并以之为马赫迪国首都（1883年1月；S32之I3案例说明：自首个实际控制领土之政府起算）'),
           1885: ('the fall of Khartoum and the new capital at Omdurman (January 1885)', '喀土穆陷落、定都恩图曼（1885年1月）')}[MAHDIST]
    span('P01041', start=MAHDIST, drop_phases=True,
         note_en='Nominally proclaimed in June 1881, when Muhammad Ahmad declared himself the Mahdi and led the revolt from bases on Aba '
                 'Island and in the Nuba Mountains; counted from ' + why[0] + '. ' + MAH_END[0],
         note_zh='1881年6月名义上宣告：穆罕默德·艾哈迈德自称马赫迪，以阿巴岛与努巴山区为据点起事；自' + why[1] + '起算。' + MAH_END[1])
    d.set_ruler('R019187', start=MAHDIST, source=W, reason='clipped to the span', note_en='proclaimed Mahdi June 1881',
                note_zh='1881年6月自称马赫迪')
else:
    span('P01041', note_en='Muhammad Ahmad proclaimed himself the Mahdi (June 1881). ' + MAH_END[0], note_zh='穆罕默德·艾哈迈德自称马赫迪（1881年6月）。' + MAH_END[1])

# ---- D10 Egypt under Muhammad Ali's house ----------------------------------------------------------------------------
if EGYPT:
    span('P00924', note_en='Muhammad Ali, chosen by the Cairo notables and confirmed as wali by the sultan (1805), ruled Egypt de facto '
                           'independently under nominal Ottoman suzerainty; hereditary rule granted by the firman of 1841; Isma\'il took '
                           'the title of khedive (1867). Ends with the British occupation after Tel el-Kebir (September 1882; British '
                           'control of the government, I2). Nominally continued until 1914: the khedives reigned under British occupation '
                           'until the British protectorate and Sultanate of Egypt (1914)',
         note_zh='穆罕默德·阿里为开罗显贵所推、经苏丹确认为瓦利（1805年），名义上奉奥斯曼为宗主而事实独立统治埃及；1841年敕令准其世袭；伊斯梅尔称赫迪夫（1867年）。'
                 '1882年9月泰勒凯比尔之战后英国占领、控制政府而止（I2）。名义上延续至1914年：英国占领下赫迪夫在位，至英国保护国与埃及苏丹国（1914年）')
    d.add_name('P00924', 'official', 'Eyalet of Egypt', '埃及埃亚莱特', start=1805, end=1867, source=W)
    d.add_name('P00924', 'official', 'Khedivate of Egypt', '埃及赫迪夫国', start=1867, end=1882, source=W)
    for rid in ('R016793', 'R016794', 'R016795', 'R016796'):
        d.set_ruler(rid, title_id='title.wali', source=W, reason='the title of khedive dates from 1867')
    d.set_ruler('R016797', source=W, reason='wali 1863–1867, khedive from 1867', note_en='wali 1863–1867; khedive from 1867',
                note_zh='1863—1867年为瓦利；1867年起为赫迪夫')
else:
    span('P00924')

# ---- D11 relations ---------------------------------------------------------------------------------------------------
if RELATIONS:
    have = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}

    def rel(a, b, t, y='', **kw):
        if (a, b, t) not in have:
            d.add_relation(a, b, t, start=y, source=W, **kw)
    rel('P00740', 'P00766', 'succeeded_by', 1554)
    rel('P00766', 'P00845', 'succeeded_by', 1659 if ALAOUITE == 1631 else '')
    if ALAOUITE != 1631:
        rel('P00832', 'P00845', 'succeeded_by', 1668)
    rel('P00808', 'P00876', 'succeeded_by', 1734)
    rel('P00893', 'P00885', 'split_from', 1769)
    rel('P01038', 'P00936', 'split_from', 1878)
    rel('P01014', 'P00882', 'split_from', 1856)
    rel('P01148', 'P00858', 'restoration_of', note_en='the Husainid house, reigning under the French protectorate 1881–1956, took the '
                                                     'title of king at independence (75 years after the protectorate; §3.3 criterion 5)',
        note_zh='侯赛因王室于法国保护下在位（1881—1956年），独立时称王（距保护国75年；§3.3第5项）')
    rel('P01151', 'P00845', 'restoration_of', note_en='the Alaouite house, reigning under the French protectorate 1912–1956 (44 years; '
                                                     '§3.3 criterion 5)', note_zh='阿拉维王室于法国保护下在位（1912—1956年，44年；§3.3第5项）')
    if EGYPT:
        rel('P01086', 'P00924', 'restoration_of', note_en='Muhammad Ali\'s house, reigning under British occupation and protectorate '
                                                         '1882–1922 (40 years; §3.3 criterion 5)',
            note_zh='穆罕默德·阿里王室于英国占领与保护下在位（1882—1922年，40年；§3.3第5项）')

d.save()
