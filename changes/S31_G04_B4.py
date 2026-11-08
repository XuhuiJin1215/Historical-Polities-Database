"""S31 — Stage 2.7, regional pass G04 West Asia, batch B4: polities starting 1300–1799 (37).

Post-Ilkhanid successor states, the Anatolian beyliks, the Turkmen confederations, the Georgian kingdoms under the
Safavids, Iran from the Safavids to the Qajars, and the Arabian, Yemeni and Gulf states. Spans checked against English
Wikipedia. Rules: I1, I2 (+ v1.11 end note), I5 (V1 + S30 Rus model), R1 v1.7, R2 v1.11, §3.3 (+ S28 note), §3.3a, v1.9.
Decisions are switches below (see notes/sessions/2026-11-02-S31-G04-B4.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S31_G04_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S31) -----------------------------------------------------------------------------------------
PRECISION = True       # D1: precision, certainty, notes and the enwiki source on every B4 span
MUZAFFARID_1335 = True # D2: Muzaffarids from 1335 (Ilkhanid governors of Yazd before; like the Injuids, Jalayirids, Eretnids)
GAPS = True            # D3: Hamid 1324–1327 (Timurtash); Germiyan 1390–1402, 1411–1414; Aydin 1390–1402; Teke 1391–1402
                       #     (Ottoman annexations undone by Timur); Qara Qoyunlu 1400–1405 and Jalayirids 1401–1405 (Timur;
                       #     both rulers in exile and Mamluk prison); Kakheti 1513–1520 (annexed by David X of Kartli)
KADI_BURHAN = True     # D4: add the state of Kadi Burhan al-Din (1381–1398) as a polity succeeding the Eretnids
                       #     (False = leave it out; Stage 7 candidate)
AFRASIYAB = 'split'    # D5: 'split' = Afrasiyabids of Amol 1349–1359; their Firuzkuh line 1403–1504 a separate polity
                       #     (44-year gap, Iskandar-i Shaykhi 1393–1403 was a Timurid governor);
                       #     'end' = end 1359 and drop the later rulers (Firuzkuh line to Stage 7)
DULKADIR_1515 = True   # D6: Dulkadir ends 1515 (Ali installed by Selim I; V1). Nominal to 1522
GEORGIA = True         # D7: Georgian kingdoms under the Safavids follow the Rus model (S30): shah-appointed kings of the
                       #     Bagrationi house with their own administration continue; direct Persian or Ottoman rule is a gap.
                       #     Kakheti gaps 1614–1625, 1648–1664, 1676–1703; Kartli gap 1723–1744; Kartli regents 1711–1714
KAKHETI_1703 = 'split' # D7a: 'split' = new polity "Kingdom of Kakheti (restored)" 1703–1762 (26 years without the polity > 25, §3.3);
                       #      'gap' = one polity with the gap (the same king, Heraclius I, returns) — fails V6; needs a §3.3 amendment
WESTERN_GEORGIA = 'two'  # D8: missing Kingdom of Imereti before 1463. 'two' = 1259–1330 and 1387–1401 (gap 1392–1396) as
                       #     two polities (57-year ducal gap > 25), lineage "Imereti" with P00730;
                       #     'one' = one polity 1259–1401 with gaps 1330–1387 and 1392–1396; 'none' = Stage 7
RUSSIA = True          # D9: Kartli-Kakheti ends 1783 (Treaty of Georgievsk, I2; nominal to 1801); Imereti ends 1804
                       #     (Treaty of Elaznauri, I2; nominal to 1810)
DIRIYAH = 'keep'       # D10: 'keep' = Sheikhdom of Diriyah to 1744, Emirate of Diriyah (First Saudi State) from 1744 (enwiki;
                       #      the pact with Ibn Abd al-Wahhab); '1727' = move the boundary to Muhammad bin Saud's accession
                       #      (Saudi official founding date); 'merge' = one polity (R1: same ruler, no re-proclamation)
QASIMID_END = 1849     # D11: 1849 = Ottoman return, the imam submits (enwiki); 1872 = Ottoman occupation of Sana'a
GULF = True            # D12: Abu Dhabi ends 1892 (Exclusive Agreement, I2; 1820 treaty was not a protectorate), rulers added;
                       #      Kuwait 1752–1899 and State of Kuwait 1961– merged with a v1.9 dependency gap 1899–1961;
                       #      add Bahrain (Al Khalifa) 1783–1880, with Kingdom of Bahrain (1971) as restoration_of
RELATIONS = True       # D13: succession relations among B4 polities

d = Data('.', session='S31')
W = 'enwiki'
C, DIS = 'circa', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def kings(pid, rows, title, role='monarch'):
    for n, z, s, e, *rest in rows:
        prec = rest[0] if rest else ''
        note = rest[1] if len(rest) > 1 else ('', '')
        d.add_ruler(pid, role=role, title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=prec,
                    end_precision=prec, note_en=note[0], note_zh=note[1], source=W, reason='ruler per English Wikipedia')


def grades(pid):
    r = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    return {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}


def new_polity(fields, spans, phases, like, why):
    pid = d.add_polity(fields={'region_id': 'reg.west_asia', 'evidence_tier': 'A', **fields}, spans=spans, phases=phases,
                       ratings=grades(like), source=W, reason_en=why)
    d._say(f'{pid} {fields["name_en"]}: grades copied from {like} as a placeholder; review in Stage 3')
    return pid


B4 = ['P00622', 'P00624', 'P00625', 'P00626', 'P00629', 'P00632', 'P00635', 'P00637', 'P00638', 'P00641', 'P00642', 'P00650',
      'P00652', 'P00667', 'P00672', 'P00674', 'P00686', 'P00687', 'P00703', 'P00721', 'P00727', 'P00730', 'P00735', 'P00742',
      'P00761', 'P00813', 'P00818', 'P00824', 'P00846', 'P00879', 'P00881', 'P00882', 'P00886', 'P00888', 'P00889', 'P00890',
      'P00903']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00635': ('Injuid governors of Fars under the Ilkhans from 1303; independent after Abu Sa\'id\'s death (1335)',
                   '因朱家族自1303年起为伊儿汗国法尔斯总督；阿布·赛义德卒（1335年）后自立'),
        'P00637': ('Eretna, Ilkhanid governor of Anatolia, ruled on his own after 1335 and took the title of sultan (1343; a title change, R1)',
                   '伊儿汗国安纳托利亚总督埃雷特纳于1335年后自主统治，1343年称苏丹（称号变更，R1）'),
        'P00638': ('Hasan Buzurg ruled through puppet Ilkhans until 1356, when Shaykh Uways ruled in his own name; Baghdad lost to the '
                   'Qara Qoyunlu (1410/1411), remnant in Lower Iraq and Khuzestan to 1432',
                   '哈桑·布祖尔格以伊儿汗傀儡为号至1356年，谢赫·乌维斯始以己名统治；1410/1411年巴格达失于黑羊王朝，残部据下伊拉克与胡齐斯坦至1432年'),
        'P00642': ('Hasan Kucek and Malek Ashraf ruled Azerbaijan through puppet Ilkhans; ended by Jani Beg of the Golden Horde (1357)',
                   '小哈桑与马利克·阿什拉夫以伊儿汗傀儡为号统治阿塞拜疆；1357年为金帐汗札尼别所灭'),
        'P00650': ('Mutahharten acknowledged Timur (from 1387) and kept his own administration (Rus model, S30)',
                   '穆塔赫尔滕自1387年起称臣于帖木儿而保有自身行政（罗斯模式，S30）'),
        'P00667': ('Safavid vassal from the early 16th century under its own house; annexed by Abbas I (1592)',
                   '16世纪初起为萨法维附庸，仍由本家族统治；1592年为阿拔斯一世吞并'),
        'P00686': ('Rulers 1430–1865 not yet recorded. British protection from 1888; nominally continued until 1967',
                   '1430—1865年统治者尚未录入。1888年起受英国保护；名义上延续至1967年'),
        'P00687': ('Mamluk protectorate under its own beys from 1352 (Emir of the Turkmens appointed by the sultan); de facto independent '
                   'c. 1397–1517. Ottoman hereditary sanjak of Adana until 1608',
                   '1352年起为马穆鲁克保护下之本族贝伊（苏丹任命之土库曼埃米尔）；约1397—1517年事实独立。1608年前为奥斯曼世袭阿达纳桑贾克'),
        'P00703': ('Jabrid rule in al-Ahsa from c. 1417 (Zamil); dates of the early rulers approximate', '约1417年（扎米勒）起贾布里德家族统治哈萨；早期统治者年代约略'),
        'P00721': ('Founded by Mani\' al-Muraydi (traditionally 1446); rulers 1463–1720 not yet recorded',
                   '马尼·穆赖迪立（传统定为1446年）；1463—1720年统治者尚未录入'),
        'P00727': ('Mamluk conquest of the Tahirid lands (1517); the last Tahirids held out in Aden and the south until 1538',
                   '1517年马穆鲁克征服塔希尔领地；末代塔希尔家族据亚丁及南部至1538年'),
        'P00761': ('The Hotaki Afghans took Isfahan (1722); Tahmasp II held the north and was restored by Nader (1729), who deposed him (1732) '
                   'and ruled for the infant Abbas III until he took the throne himself (1736)',
                   '1722年霍塔克阿富汗人攻陷伊斯法罕；塔赫马斯普二世据北方，1729年由纳迪尔复辟，1732年遭其废黜；纳迪尔辅幼主阿拔斯三世至1736年自登王位'),
        'P00818': ('Middle Euphrates tribal emirate under Ottoman suzerainty; rulers 1641–1700 and 1721–1850 not yet recorded',
                   '奥斯曼宗主下之幼发拉底河中游部落酋长国；1641—1700年与1721—1850年统治者尚未录入'),
        'P00824': ('Civil war from 1719; Persian intervention under Nader (1737–1744); Ahmad bin Said expelled the Persians (1744)',
                   '1719年起内战；纳迪尔时期波斯干涉（1737—1744年）；1744年艾哈迈德·本·赛义德逐出波斯人'),
        'P00846': ('Expelled the Ottomans from al-Ahsa (1670); conquered by the Emirate of Diriyah (1793–1796). Briefly restored under '
                   'Ottoman-Egyptian aegis 1818–1830 (not recorded)', '1670年逐奥斯曼人出哈萨；1793—1796年为迪里耶酋长国所灭。1818—1830年在奥斯曼-埃及卵翼下短暂复兴（未录）'),
        'P00879': ('Nader Shah took the throne (1736); after 1750 Shahrokh ruled only Khorasan', '纳迪尔沙1736年登位；1750年后沙哈鲁仅统治呼罗珊'),
        'P00882': ('Al Bu Said; Said bin Sultan moved the capital to Zanzibar (1840); divided between Muscat and Zanzibar at his death (1856)',
                   '布赛义德王朝；赛义德·本·苏丹1840年迁都桑给巴尔；1856年其卒后分为马斯喀特与桑给巴尔'),
        'P00886': ('Karim Khan ruled as vakil (regent) in the name of the Safavid puppet Ismail III; the title does not change the polity (v1.10)',
                   '卡里姆汗以萨法维傀儡伊斯玛仪三世之名称瓦基勒（摄政）；称号不改变政体（v1.10）'),
        'P00903': ('Agha Mohammad Khan held Tehran from 1786 and was crowned shah in 1796; 1789 follows enwiki',
                   '阿迦·穆罕默德汗1786年起据德黑兰，1796年加冕为沙；1789年依英文维基'),
    }
    CIRCA_START = {'P00626', 'P00667', 'P00686', 'P00703', 'P00721', 'P00818', 'P00846', 'P00888', 'P00889'}
    for pid in B4:
        kw = {'start_precision': C if pid in CIRCA_START else ''}
        if pid in ('P00721', 'P00818'):
            kw['certainty'] = DIS
        if pid in NOTES:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)

# ---- D2 Muzaffarids --------------------------------------------------------------------------------------------------
if MUZAFFARID_1335:
    span('P00629', start=1335, note_en='Mubariz al-Din Muhammad, Ilkhanid governor of Yazd from 1319, ruled on his own after Abu Sa\'id\'s '
                                       'death (1335); took Kerman (1340) and Shiraz (1353); ended by Timur (1393)',
         note_zh='穆巴里兹丁·穆罕默德自1319年为伊儿汗国亚兹德总督，阿布·赛义德卒（1335年）后自主；1340年取克尔曼，1353年取设拉子；1393年为帖木儿所灭')
    d.set_ruler('R013101', start=1335, source=W, reason='governor of Yazd under the Ilkhans before 1335',
                note_en='governor of Yazd under the Ilkhans from 1319', note_zh='1319年起为伊儿汗国亚兹德总督')

# ---- D3 gaps ---------------------------------------------------------------------------------------------------------
if GAPS:
    d.add_gap('P00624', last_year=1324, resume_year=1327, source=W, reason_en='Timurtash, Ilkhanid governor of Anatolia, killed Dündar (1324)',
              note_en='Khidr, son of Dündar, restored after Timurtash fled to Egypt (1327)', note_zh='帖木儿塔什逃往埃及后，敦达尔之子希兹尔复国（1327年）')
    d.add_gap('P00622', last_year=1390, resume_year=1402, source=W, reason_en='Ottoman annexation (1390)',
              note_en='Yakub II restored by Timur after Ankara (1402)', note_zh='安卡拉之战后帖木儿扶立雅各布二世复位（1402年）')
    d.add_gap('P00622', last_year=1411, resume_year=1414, source=W, reason_en='Karamanid occupation; Yakub II captive (1411)',
              note_en='Yakub II restored with Ottoman help (1414)', note_zh='雅各布二世得奥斯曼之助复位（1414年）')
    d.add_gap('P00625', last_year=1390, resume_year=1402, source=W, reason_en='Ottoman annexation (1390)',
              note_en='Musa restored by Timur after Ankara (1402)', note_zh='安卡拉之战后帖木儿扶立穆萨复位（1402年）')
    d.add_gap('P00632', last_year=1391, resume_year=1402, source=W, reason_en='Ottoman annexation (1391)',
              note_en='Othman Chelebi restored by Timur after Ankara (1402)', note_zh='安卡拉之战后帖木儿扶立奥斯曼·切莱比复位（1402年）')
    d.add_gap('P00672', last_year=1400, resume_year=1405, source=W, reason_en='Timur defeated Qara Yusuf, who fled to the Ottomans and then the Mamluks (prison in Damascus)',
              note_en='Qara Yusuf released after Timur\'s death; retook Tabriz (1406)', note_zh='帖木儿死后卡拉·优素福获释；1406年收复大不里士')
    d.set_ruler('R013161', end=1401, source=W, reason='Timurid occupation of Baghdad (1401–1405)')
    d.add_ruler('P00638', role='monarch', title_id='title.sultan', name_en='Ahmad Jalayir', name_zh='艾哈迈德·札剌亦儿', start=1405, end=1410,
                source=W, reason='second tenure after the Timurid occupation')
    d.add_gap('P00638', last_year=1401, resume_year=1405, source=W,
              reason_en='Timur sacked Baghdad (1401); Ahmad\'s return in 1402 lasted months; then exile and Mamluk prison',
              note_en='Ahmad Jalayir released after Timur\'s death; retook Baghdad (late 1405)', note_zh='帖木儿死后艾哈迈德·札剌亦儿获释；1405年末收复巴格达')
    d.add_gap('P00735', last_year=1513, resume_year=1520, source=W, reason_en='David X of Kartli captured George II and annexed Kakheti (1513)',
              note_en='Levan, son of George II, restored (1520)', note_zh='格奥尔基二世之子列万复国（1520年）')

# ---- D4 Kadi Burhan al-Din -------------------------------------------------------------------------------------------
if KADI_BURHAN:
    kb = new_polity({'name_en': 'State of Kadi Burhan al-Din', 'name_zh': '卡迪·布尔汉丁国', 'present_day_codes': 'TUR',
                     'founder_en': 'Kadi Burhan al-Din', 'founder_zh': '卡迪·布尔汉丁'},
                    [{'start': 1381, 'end': 1398, 'note_en': 'The Eretnid vizier Kadi Burhan al-Din deposed the last Eretnid and took the title of '
                      'sultan at Sivas (1381); killed by Qara Yuluk Osman of the Aq Qoyunlu (1398), after which Bayezid I took Sivas',
                      'note_zh': '埃雷特纳王朝维齐尔卡迪·布尔汉丁废末代君主，于锡瓦斯称苏丹（1381年）；1398年为白羊王朝卡拉·尤鲁克·奥斯曼所杀，巴耶济德一世旋取锡瓦斯'}],
                    [{'name_en': 'Sivas Sultanate', 'name_zh': '锡瓦斯苏丹国', 'start': 1381, 'end': 1398}], 'P00637',
                    'missing polity: Kadi Burhan al-Din (enwiki), 1381–1398; distinct state in historiography (R2)')
    kings(kb, [('Kadi Burhan al-Din', '卡迪·布尔汉丁', 1381, 1398)], title='title.sultan')
    d.add_relation('P00637', kb, 'succeeded_by', start=1381, source=W, note_en='internal takeover by the vizier; treated as a distinct state (R2)',
                   note_zh='维齐尔内部夺权；史学视为独立国家（R2）')

# ---- D5 Afrasiyabids -------------------------------------------------------------------------------------------------
drop(['R013316'], 'Timurid governor of Mazandaran (1393–1403), appointed by Timur (V1)')
if AFRASIYAB == 'split':
    d.add_gap('P00652', last_year=1359, resume_year=1403, source=W, reason_en='Mir-i Buzurg killed Kiya Afrasiyab (1359): Marashi rule; Timurid conquest (1393)')
    fz =d.split('P00652', 1403, new={'name_en': 'Afrasiyab Dynasty', 'name_zh': '阿弗拉西亚布王朝', 'qualifier_en': 'Firuzkuh',
                                      'qualifier_zh': '菲鲁兹库赫', 'founder_en': 'Kiya Husayn I', 'founder_zh': '基亚·侯赛因一世'},
                 link=None, source=W, reason_en='same house after a 44-year gap (more than 25, §3.3)', reason_zh='同一家族，然中断44年（逾25年，§3.3）')
    span('P00652', end_precision='', note_en='Kiya Afrasiyab overthrew the last Bavandid (1349); killed by the Marashi Mir-i Buzurg (1359)',
         note_zh='基亚·阿弗拉西亚布推翻末代巴万德君主（1349年）；1359年为马拉什家族米尔·布祖尔格所杀')
    d.set_span(fz, 1, source=W, start_precision=C,
               note_en='Kiya Husayn I, son of Iskandar-i Shaykhi, surrendered Firuzkuh to Timur and was confirmed (1403/4); his line held '
                       'Firuzkuh, Damavand and western Mazandaran until Ismail I captured Kiya Husayn II (1504)',
               note_zh='伊斯坎达尔·谢赫之子基亚·侯赛因一世向帖木儿献菲鲁兹库赫而获确认（1403/4年）；其后裔据菲鲁兹库赫、达马万德及西马赞德兰，至1504年伊斯玛仪一世擒基亚·侯赛因二世')
    d.add_relation(fz, 'P00652', 'restoration_of', source=W, note_en='the Afrasiyabid house after Marashi and Timurid rule',
                   note_zh='马拉什与帖木儿统治后阿弗拉西亚布家族复起')
elif AFRASIYAB == 'end':
    span('P00652', end=1359, drop_phases=True, note_en='Killed by the Marashi Mir-i Buzurg (1359). The family\'s Firuzkuh line (1403–1504) '
         'is a Stage 7 candidate', note_zh='1359年为马拉什家族米尔·布祖尔格所杀。该家族菲鲁兹库赫一系（1403—1504年）列为第七阶段候选')
    drop(['R013317', 'R013318', 'R013319'], 'Firuzkuh line, outside the polity')

# ---- D6 Dulkadir -----------------------------------------------------------------------------------------------------
if DULKADIR_1515:
    span('P00641', end=1515, drop_phases=True,
         note_en='Ends 1515, when Selim I defeated and killed Ala al-Dawla and installed Ali as an Ottoman vassal (V1). '
                 'Nominally continued until Ali\'s execution and direct Ottoman rule (1522)',
         note_zh='1515年塞利姆一世击杀阿拉·道拉、扶立阿里为奥斯曼附庸而止（V1）。名义上延续至1522年阿里被处死、奥斯曼直辖')
    drop(['R013241'], 'installed by Selim I after the end of the polity (V1)')

# ---- D7 Georgian kingdoms under the Safavids -------------------------------------------------------------------------
if GEORGIA:
    drop(['R014538'], 'brief return of Teimuraz I (1615) inside the gap 1614–1625')
    d.add_gap('P00735', last_year=1614, resume_year=1625, source=W, reason_en='Abbas I\'s invasions (1614, 1616): direct Persian rule',
              note_en='Teimuraz I recovered Kakheti after the Kartli-Kakheti uprising (1625)', note_zh='1625年卡尔特利-卡赫季起义后泰穆拉兹一世收复卡赫季')
    d.add_gap('P00735', last_year=1648, resume_year=1664, source=W, reason_en='Teimuraz I expelled; direct Persian rule (governors)',
              note_en='Archil, a Bagrationi of the Kartli (Mukhrani) branch, appointed king by the shah (1664): Rus model (S30)',
              note_zh='卡尔特利（穆赫拉尼）支巴格拉季昂尼家族之阿奇尔受沙阿册封为王（1664年）：罗斯模式（S30）')
    d.add_gap('P00735', last_year=1676, resume_year=1703, source=W, reason_en='direct Safavid rule (Abbas Qoli Khan, Qalb-Ali Khan)',
              note_en='Heraclius I (Nazar Ali Khan), grandson of Teimuraz I and king 1675–1676, reappointed (1703); his son Imam Quli Khan '
                      'administered for him', note_zh='泰穆拉兹一世之孙、1675—1676年在位之伊拉克利一世（纳扎尔·阿里汗）复受册封（1703年），其子伊玛目·库利汗代为理政')
    if KAKHETI_1703 == 'split':
        kr = d.split('P00735', 1703, new={'name_en': 'Kingdom of Kakheti', 'name_zh': '卡赫季王国', 'qualifier_en': 'restored',
                                          'qualifier_zh': '复国', 'founder_en': 'Heraclius I', 'founder_zh': '伊拉克利一世'},
                     link=None, source=W, reason_en='27-year gap (more than 25, §3.3)', reason_zh='中断27年（逾25年，§3.3）')
        d.add_relation(kr, 'P00735', 'restoration_of', source=W)
    else:
        kr = 'P00735'
    # Kartli
    d.set_ruler('R014620', end=1723, source=W, reason='Tbilisi taken by Constantine II of Kakheti, then the Ottomans (1723)')
    drop(['R014621'], 'Ottoman puppet (Mustafa Pasha) 1724–1727 under the Tiflis eyalet; inside the gap')
    d.add_gap('P00742', last_year=1723, resume_year=1744, source=W,
              reason_en='Ottoman Tiflis eyalet (1723–1735), then direct Safavid/Afsharid rule (1735–1744)',
              note_en='Nader Shah installed Teimuraz II and his wife Tamar, daughter of Vakhtang VI (1744): same house, gap under 25 years',
              note_zh='纳迪尔沙立泰穆拉兹二世及其妻、瓦赫坦六世之女塔玛尔（1744年）：同一王室，中断不足25年')
    kings('P00742', [('Vakhtang VI', '瓦赫坦六世', 1711, 1712, '', ('regent for the absent Kaikhosro, then in his own name', '代缺席之凯霍斯罗摄政')),
                     ('Simon', '西蒙', 1712, 1714, '', ('regent while Vakhtang VI was held in Persia', '瓦赫坦六世滞留波斯期间摄政'))],
          title='title.regent', role='regent')
    span('P00742', note_en='Kings of the Bagrationi (from 1658 Mukhrani) house appointed by the Safavid shahs from 1633 kept their own administration '
                           '(Rus model, S30)', note_zh='1633年起萨法维沙阿册封之巴格拉季昂尼（1658年起穆赫拉尼支）诸王保有自身行政（罗斯模式，S30）')

# ---- D8 Western Georgia ----------------------------------------------------------------------------------------------
if WESTERN_GEORGIA in ('two', 'one'):
    WG1 = [('David VI Narin', '大卫六世·纳林', 1259, 1293, C), ('Constantine I', '君士坦丁一世', 1293, 1327),
           ('Michael', '米哈伊尔', 1327, 1329), ('Bagrat I', '巴格拉特一世', 1329, 1330)]
    WG2 = [('Alexander I', '亚历山大一世', 1387, 1389), ('George I', '格奥尔基一世', 1389, 1392), ('Constantine II', '君士坦丁二世', 1396, 1401)]
    n1 = {'start': 1259, 'end': 1330, 'start_precision': C,
          'note_en': 'David VI Narin broke away from the Mongol-dominated east (c. 1259); Bagrat I submitted to George V and became duke (1330)',
          'note_zh': '大卫六世·纳林脱离蒙古控制之东部自立（约1259年）；1330年巴格拉特一世降于格奥尔基五世，改为公爵'}
    n2 = {'start': 1387, 'end': 1392, 'note_en': 'Alexander I, duke of Imereti and son of Bagrat I, crowned king during Timur\'s invasion (1387)',
          'note_zh': '巴格拉特一世之子、伊梅雷蒂公爵亚历山大一世趁帖木儿入侵加冕为王（1387年）'}
    n3 = {'start': 1396, 'end': 1401, 'note_en': 'Constantine II, son of Bagrat I, king until killed at Chalagani (1401); his nephew '
          'Demetrius was only duke under the kings of Georgia', 'note_zh': '巴格拉特一世之子君士坦丁二世为王，至1401年战死于查拉加尼；其侄德米特里仅为格鲁吉亚王治下公爵'}
    base = {'name_en': 'Kingdom of Imereti', 'name_zh': '伊梅雷蒂王国', 'present_day_codes': 'GEO'}
    if WESTERN_GEORGIA == 'two':
        w1 = new_polity({**base, 'qualifier_en': 'Western Georgia', 'qualifier_zh': '西格鲁吉亚', 'founder_en': 'David VI Narin',
                         'founder_zh': '大卫六世·纳林'}, [n1], [{'name_en': 'Kingdom of Western Georgia', 'name_zh': '西格鲁吉亚王国',
                                                         'start': 1259, 'end': 1330}], 'P00730',
                        'missing polity: Kingdom of Imereti (Western Georgia), 1259–1330 (enwiki)')
        kings(w1, WG1, 'title.king')
        w2 = new_polity({**base, 'qualifier_en': 'restored', 'qualifier_zh': '复国', 'founder_en': 'Alexander I', 'founder_zh': '亚历山大一世'},
                        [n2, n3], [{'name_en': 'Restored Imeretian kingdom', 'name_zh': '复兴之伊梅雷蒂王国', 'start': 1387, 'end': 1392},
                                   {'name_en': 'Restored Imeretian kingdom', 'name_zh': '复兴之伊梅雷蒂王国', 'start': 1396, 'end': 1401}], 'P00730',
                        'missing polity: Kingdom of Imereti 1387–1401 (enwiki); same house as 1259–1330 after a 57-year ducal gap')
        kings(w2, WG2, 'title.king')
        d.add_relation(w2, w1, 'restoration_of', source=W, note_en='sons of Bagrat I, who held Imereti as duke 1330–1372',
                       note_zh='1330—1372年以公爵领伊梅雷蒂之巴格拉特一世诸子')
        members = [w1, w2, 'P00730']
    else:
        w1 = new_polity({**base, 'qualifier_en': 'Western Georgia', 'qualifier_zh': '西格鲁吉亚', 'founder_en': 'David VI Narin',
                         'founder_zh': '大卫六世·纳林'}, [n1, n2, n3],
                        [{'name_en': 'Kingdom of Western Georgia', 'name_zh': '西格鲁吉亚王国', 'start': 1259, 'end': 1330},
                         {'name_en': 'Restored Imeretian kingdom', 'name_zh': '复兴之伊梅雷蒂王国', 'start': 1387, 'end': 1392},
                         {'name_en': 'Restored Imeretian kingdom', 'name_zh': '复兴之伊梅雷蒂王国', 'start': 1396, 'end': 1401}], 'P00730',
                        'missing polity: Kingdom of Imereti 1259–1401 with gaps (enwiki)')
        kings(w1, WG1 + WG2, 'title.king')
        members = [w1, 'P00730']
    d.add_lineage('Imereti', '伊梅雷蒂', members, source=W,
                  note_en='Kings of western Georgia; the 1463 kingdom was founded by Bagrat II (VI), of a collateral Bagrationi line',
                  note_zh='西格鲁吉亚诸王；1463年之王国由巴格拉季昂尼旁支之巴格拉特二世（六世）所建')
    span('P00730', note_en='Bagrat II (VI), grandson of Constantine I of Georgia, proclaimed king (1463). Ottoman tributary from 1555 under '
                           'its own kings (Rus model, S30)', note_zh='格鲁吉亚君士坦丁一世之孙巴格拉特二世（六世）称王（1463年）。1555年起向奥斯曼纳贡，仍由本国国王统治（罗斯模式，S30）')

# ---- D9 Russian protectorates ----------------------------------------------------------------------------------------
if RUSSIA:
    span('P00890', end=1783, certainty=DIS, drop_phases=True,
         note_en='Heraclius II, king of Kakheti, inherited Kartli (1762). Ends with the Treaty of Georgievsk (1783), a Russian protectorate (I2). '
                 'Nominally continued until the Russian annexation (1801)',
         note_zh='卡赫季王伊拉克利二世继承卡尔特利（1762年）。1783年《格奥尔吉耶夫斯克条约》成为俄国保护国而止（I2）。名义上延续至1801年俄国吞并')
    d.set_ruler('R016446', end=1783, source=W, reason='king until 1798 under the Russian protectorate',
                note_en='king until 1798 under the Russian protectorate', note_zh='俄国保护下为王至1798年')
    drop(['R016447'], 'king under the Russian protectorate (after the end of the polity)')
    sp = d.spans('P00730')[-1]
    d.set_span('P00730', int(sp['span_no']), end=1804, certainty=DIS, drop_phases=True, source=W,
               note_en=(sp['note_en'].rstrip('. ') + '. ' if sp['note_en'] else '') +
               'Ends with the Treaty of Elaznauri (1804), a Russian protectorate (I2). Nominally continued until the Russian annexation (1810)',
               note_zh=(sp['note_zh'].rstrip('。') + '。' if sp['note_zh'] else '') + '1804年《埃拉兹瑙里条约》成为俄国保护国而止（I2）。名义上延续至1810年俄国吞并')
    d.set_ruler('R014469', end=1804, source=W, reason='king until 1810 under the Russian protectorate',
                note_en='king until deposed by Russia (1810)', note_zh='为王至1810年为俄国所废')

# ---- D10 Diriyah -----------------------------------------------------------------------------------------------------
if DIRIYAH == 'keep':
    span('P00881', note_en='The First Saudi State: Muhammad bin Saud\'s pact with Muhammad ibn Abd al-Wahhab (1744). The Saudi state dates its '
                           'founding to his accession (1727). Destroyed by the Ottoman-Egyptian army (1818)',
         note_zh='第一沙特国：穆罕默德·本·沙特与穆罕默德·本·阿卜杜勒-瓦哈卜结盟（1744年）。沙特官方以其即位（1727年）为建国。1818年为奥斯曼-埃及军所灭')
    d.add_relation('P00721', 'P00881', 'succeeded_by', start=1744, source=W)
elif DIRIYAH == '1727':
    span('P00721', end=1727, drop_phases=True)
    span('P00881', start=1727, note_en='Muhammad bin Saud\'s accession (1727), the official founding of the First Saudi State; pact with '
                                       'Ibn Abd al-Wahhab (1744); destroyed by the Ottoman-Egyptian army (1818)',
         note_zh='穆罕默德·本·沙特即位（1727年），沙特官方定为第一沙特国建国；1744年与伊本·阿卜杜勒-瓦哈卜结盟；1818年为奥斯曼-埃及军所灭')
    d.set_ruler('R016385', start=1727, source=W, reason='one row for the whole reign')
    drop(['R014337'], 'merged into R016385')
    d.add_relation('P00721', 'P00881', 'succeeded_by', start=1727, source=W)
elif DIRIYAH == 'merge':
    d.merge('P00721', 'P00881', source=W, reason_en='same ruler and house; the 1744 pact is not a re-proclamation (R1 v1.7)',
            reason_zh='同一君主与家族；1744年结盟非重新建国（R1 v1.7）')
    d.join_spans('P00721', source=W, reason='touching spans after the merge')
    d.set_ruler('R016385', start=1727, source=W, reason='one row for the whole reign')
    drop(['R014337'], 'merged into R016385')

# ---- D11 Qasimids ----------------------------------------------------------------------------------------------------
if QASIMID_END == 1849:
    span('P00813', certainty=DIS, note_en='The imam submitted to the returning Ottomans (1849). Rival imams contested the highlands without a '
                                          'coherent state until the Ottoman occupation of Sana\'a (1872)',
         note_zh='伊玛目向重返之奥斯曼称臣（1849年）。此后诸伊玛目争夺高地而无统一政权，至1872年奥斯曼占领萨那')
else:
    span('P00813', end=1872, certainty=DIS, note_en='Ottomans took the Tihama (1849) and withdrew from the highlands; rival imams until the '
                                                    'Ottoman occupation of Sana\'a (1872)', note_zh='1849年奥斯曼取帖哈麦后撤出高地；诸伊玛目争立至1872年奥斯曼占领萨那')

# ---- D12 Gulf --------------------------------------------------------------------------------------------------------
if GULF:
    # Abu Dhabi
    span('P00889', end=1892, drop_phases=False,
         note_en='The General Maritime Treaty (1820) and Perpetual Truce (1853) were not protectorates. Ends with the Exclusive Agreement (1892), '
                 'a British protectorate (I2). Nominally continued until the United Arab Emirates (1971)',
         note_zh='1820年《海上总和约》与1853年《永久休战条约》并非保护关系。1892年《排他性协定》成为英国保护国而止（I2）。名义上延续至1971年阿联酋成立')
    d.set_ruler('R016445', end=1833, source=W, reason='reign to 1833 (enwiki)')
    kings('P00889', [('Khalifa bin Shakhbut', '哈利法·本·沙赫布特', 1833, 1845, '', ('with his brother Sultan bin Shakhbut', '与其弟苏尔坦·本·沙赫布特共治')),
                     ('Sultan bin Shakhbut', '苏尔坦·本·沙赫布特', 1833, 1845, '', ('co-ruler', '共治者')),
                     ('Isa bin Khalid', '伊萨·本·哈立德', 1845, 1845, '', ('usurper', '篡位者')),
                     ('Dhiyab bin Isa', '迪亚卜·本·伊萨', 1845, 1845, '', ('usurper', '篡位者')),
                     ('Saeed bin Tahnun', '赛义德·本·塔赫农', 1845, 1855),
                     ('Zayed bin Khalifa', '扎耶德·本·哈利法', 1855, 1892, '', ('ruled until 1909 under British protection', '在英国保护下统治至1909年'))],
          title='title.sheikh')
    # Kuwait
    d.merge('P00888', 'P01182', source=W,
            reason_en='same Al Sabah house; the sheikhs governed internally under British protection (v1.9 dependency gap)',
            reason_zh='同一萨巴赫家族；英国保护期间谢赫自治内政（v1.9 dependency gap）')
    d.set_polity('P00888', name_en='Kuwait', name_zh='科威特', source=W)
    d.add_name('P00888', 'historiographic', 'Sheikhdom of Kuwait', '科威特酋长国', start=1752, end=1899, source=W)
    d.add_name('P00888', 'official', 'State of Kuwait', '科威特国', start=1961, source=W)
    span('P00888', 1, note_en='Bani Utbah settlement under the Al Sabah (c. 1752). Ends with the Anglo-Kuwaiti Agreement (1899): British protection',
         note_zh='萨巴赫家族治下之乌特巴部落定居点（约1752年）。1899年《英科协定》受英国保护而止')
    span('P00888', 2, note_en='After a dependency gap (1899–1961: British protectorate with internal self-government under the Al Sabah), '
                              'independence on 19 June 1961', note_zh='经dependency gap（1899—1961年：英国保护国，萨巴赫家族自治内政）后，1961年6月19日独立')
    # Bahrain
    bh = new_polity({'name_en': 'Sheikhdom of Bahrain', 'name_zh': '巴林酋长国', 'present_day_codes': 'BHR', 'founder_en': 'Ahmed al-Fateh',
                     'founder_zh': '艾哈迈德·法塔赫'},
                    [{'start': 1783, 'end': 1880,
                      'note_en': 'The Al Khalifa took Bahrain from the Persian-backed Al Madhkur (1783). Omani occupation (1800–1801) and Saudi control '
                                 '(c. 1803–1811) were brief. Ends with the first Exclusive Agreement (22 December 1880), a British protectorate (I2). '
                                 'Nominally continued until independence (1971)',
                      'note_zh': '哈利法家族自波斯支持之马兹库尔家族手中夺取巴林（1783年）。阿曼占领（1800—1801年）与沙特控制（约1803—1811年）为时短暂。'
                                 '1880年12月22日首份《排他性协定》成为英国保护国而止（I2）。名义上延续至1971年独立'}],
                    [{'name_en': 'Al Khalifa sheikhdom', 'name_zh': '哈利法家族酋长国', 'start': 1783, 'end': 1880}], 'P00888',
                    'missing polity: Bahrain under the Al Khalifa 1783–1880 (enwiki)')
    kings(bh, [('Ahmed al-Fateh', '艾哈迈德·法塔赫', 1783, 1796), ('Salman bin Ahmed', '萨勒曼·本·艾哈迈德', 1796, 1825, '', ('with his brother Abdullah', '与其弟阿卜杜拉共治')),
               ('Abdullah bin Ahmed', '阿卜杜拉·本·艾哈迈德', 1796, 1843), ('Khalifa bin Salman', '哈利法·本·萨勒曼', 1825, 1834, '', ('with Abdullah', '与阿卜杜拉共治')),
               ('Muhammad bin Khalifa', '穆罕默德·本·哈利法', 1843, 1868), ('Ali bin Khalifa', '阿里·本·哈利法', 1868, 1869),
               ('Muhammad bin Abdullah', '穆罕默德·本·阿卜杜拉', 1869, 1869),
               ('Isa bin Ali', '伊萨·本·阿里', 1869, 1880, '', ('ruled until 1932 under British protection', '在英国保护下统治至1932年'))], title='title.sheikh')
    d.add_relation('P01235', bh, 'restoration_of', source=W,
                   note_en='Al Khalifa house; not one polity, because a British adviser ran the administration 1926–1957 (no internal '
                           'self-government, v1.9)', note_zh='哈利法家族；不合为一政体，因1926—1957年英国顾问主持行政（无内政自治，v1.9）')

# ---- D13 relations ---------------------------------------------------------------------------------------------------
if RELATIONS:
    for a, b, y in (('P00626', 'P00703', 1417), ('P00672', 'P00674', 1468), ('P00761', 'P00879', 1736), ('P00886', 'P00903', 1794),
                    ('P00824', 'P00882', ''), ('P00882', 'P01015', 1856), (kr, 'P00890', 1762)):
        d.add_relation(a, b, 'succeeded_by', start=y, source=W)
    d.add_relation('P00742', 'P00890', 'merged_into', start=1762, source=W, note_en='Heraclius II of Kakheti inherited Kartli',
                   note_zh='卡赫季之伊拉克利二世继承卡尔特利')

# ---- gap explanations on the website ---------------------------------------------------------------------------------
# Every span after a gap opens with the gap and its cause, so the polity page explains it (the add_gap reason is otherwise
# only in the change log). Pattern: "After a gap (A–B: cause), …" / "经中断（A—B年：原因）后，…" (cf. v1.9 "After a dependency gap").
GAP_CAUSES = [
    ('P00624', 1324, 1327, 'Timurtash, Ilkhanid governor of Anatolia, killed Dündar and held Hamid', '伊儿汗国安纳托利亚总督帖木儿塔什杀敦达尔，据哈米德'),
    ('P00622', 1390, 1402, 'Ottoman annexation', '奥斯曼吞并'),
    ('P00622', 1411, 1414, 'Karamanid occupation, Yakub II a captive', '卡拉曼占领，雅各布二世被俘'),
    ('P00625', 1390, 1402, 'Ottoman annexation', '奥斯曼吞并'),
    ('P00632', 1391, 1402, 'Ottoman annexation', '奥斯曼吞并'),
    ('P00672', 1400, 1405, 'Timur\'s conquest; Qara Yusuf in exile and in Mamluk prison', '帖木儿征服；卡拉·优素福流亡并囚于马穆鲁克'),
    ('P00638', 1401, 1405, 'Timurid occupation of Baghdad; Ahmad Jalayir in exile and in Mamluk prison (a brief return in 1402)',
     '帖木儿占领巴格达；艾哈迈德·札剌亦儿流亡并囚于马穆鲁克（1402年曾短暂返回）'),
    ('P00735', 1513, 1520, 'annexed by David X of Kartli', '为卡尔特利之大卫十世吞并'),
]
if GEORGIA:
    GAP_CAUSES += [
        ('P00735', 1614, 1625, 'Abbas I\'s invasions and direct Persian rule (Teimuraz I briefly back in 1615)', '阿拔斯一世入侵及波斯直辖（泰穆拉兹一世1615年短暂返回）'),
        ('P00735', 1648, 1664, 'Teimuraz I expelled; direct Persian rule', '泰穆拉兹一世被逐；波斯直辖'),
        ('P00742', 1723, 1744, 'Ottoman Tiflis eyalet, then direct Safavid and Afsharid rule', '奥斯曼第比利斯行省，继而萨法维与阿夫沙尔直辖'),
    ]
    if KAKHETI_1703 == 'gap':
        GAP_CAUSES.append(('P00735', 1676, 1703, 'direct Safavid rule', '萨法维直辖'))
if WESTERN_GEORGIA == 'two':
    GAP_CAUSES.append((w2, 1392, 1396, 'George I fell fighting the Dadiani; George VII of Georgia annexed Imereti', '格奥尔基一世战死于达迪亚尼之役；格鲁吉亚之格奥尔基七世吞并伊梅雷蒂'))
elif WESTERN_GEORGIA == 'one':
    GAP_CAUSES += [(w1, 1330, 1387, 'Bagrat I and his son held Imereti as dukes under the kings of Georgia', '巴格拉特一世父子以公爵身份领伊梅雷蒂，臣属格鲁吉亚王'),
                   (w1, 1392, 1396, 'George I fell fighting the Dadiani; George VII of Georgia annexed Imereti', '格奥尔基一世战死于达迪亚尼之役；格鲁吉亚之格奥尔基七世吞并伊梅雷蒂')]
for pid, a, b, en, zh in GAP_CAUSES:
    s = next(s for s in d.spans(pid) if s['start'] == str(b))
    span(pid, int(s['span_no']), note_en=f'After a gap ({a}–{b}: {en}), {s["note_en"]}', note_zh=f'经中断（{a}—{b}年：{zh}）后，{s["note_zh"]}')
if GEORGIA and KAKHETI_1703 == 'split':
    s = d.spans(kr)[0]
    span(kr, 1, note_en=f'After direct Safavid rule (1676–1703, longer than §3.3 allows), {s["note_en"]}',
         note_zh=f'经萨法维直辖（1676—1703年，逾§3.3所许）后，{s["note_zh"]}')

d.save()
