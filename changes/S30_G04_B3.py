"""S30 — Stage 2.7, regional pass G04 West Asia, batch B3: polities starting 1000–1299 (43).

The Seljuks and their successor states, the Crusader states, the Ayyubids, Georgia and Armenian Cilicia, Arabian and
Yemeni dynasties, the Mongol period and the first Anatolian beyliks. Spans checked against English Wikipedia.
Rules: I1, I2, I5 (V1), R1 v1.7 (title change is not re-proclamation), R2 v1.11, §3.3 (+ S28 note), §3.3a, v1.11 end notes.
Decisions are switches below (see notes/sessions/2026-11-02-S30-G04-B3.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S30_G04_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S30) -----------------------------------------------------------------------------------------
PRECISION = True       # D1: precision, certainty and the enwiki source on every B3 span
MONGOL = 'rus'         # D2: Mongol-era vassals. 'rus' = like the Rus principalities under the Golden Horde (I5): a vassal that
                       #     kept succession in its own house and its own administration continues; it ends when the
                       #     Ilkhans take over the administration. Georgia continuous; Rum ends 1277.
                       #     'goryeo' = like Goryeo under the Yuan (S16): Ilkhanid suzerainty is a dependency gap.
                       #     Georgia gap 1243–1327; Rum ends 1243 (and the other Ilkhanid vassals would need review).
CILICIA_1080 = True    # D3: Armenian Cilicia from 1080 (the Rubenid principality; the royal title of 1198 is not a new
                       #     state, R1 v1.7), gap 1137–1144 (John II Komnenos' conquest; Thoros II restored)
CLIENT_ENDS = True     # D4: Kakuyids end 1051 (Faramurz gives up Isfahan for Yazd as a Seljuk fief); Hormuz ends 1515
                       #     (Portuguese fortress and control of the kings); Cyprus ends 1474 (Venetian control under Catherine)
GAPS = True            # D5: gaps in the Najahids (1060–1081, 1083–1086), Mirdasids (1038–1048, 1058–1060), Karaman
                       #     (1398–1402) and Menteşe (1390–1402)
ENDS = True            # D6: Edessa to 1150 (Turbessel), Karasi to 1345, Uyunids to 1253 (disputed)
BURIDS = True          # D7: add the Burid dynasty of Damascus (1104–1154); Kart dynasty to the Central Asia region

d = Data('.', session='S30')
W = 'enwiki'
C, CE, DIS = 'circa', 'century', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def clip_after(pid, end, why):
    for r in d.rulers(pid):
        if int(r['start']) > end:
            d.delete_ruler(r['ruler_id'], source=W, reason=why)
        elif r['end'] and int(r['end']) > end:
            d.set_ruler(r['ruler_id'], end=end, source=W, reason='clipped to the span (A.7)')


def kings(pid, rows, title):
    for n, z, s, e, *rest in rows:
        prec = rest[0] if rest else ''
        note = rest[1] if len(rest) > 1 else ('', '')
        d.add_ruler(pid, role='monarch', title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=prec,
                    end_precision=prec, note_en=note[0], note_zh=note[1], source=W, reason='ruler per English Wikipedia')


B3 = ['P00444', 'P00445', 'P00454', 'P00460', 'P00462', 'P00468', 'P00471', 'P00476', 'P00480', 'P00490', 'P00491', 'P00493',
      'P00495', 'P00496', 'P00499', 'P00500', 'P00501', 'P00506', 'P00508', 'P00518', 'P00524', 'P00529', 'P00531', 'P00534',
      'P00541', 'P00543', 'P00548', 'P00550', 'P00558', 'P00559', 'P00560', 'P00571', 'P00577', 'P00583', 'P00586', 'P00591',
      'P00596', 'P00598', 'P00599', 'P00607', 'P00614', 'P00617', 'P00621']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00471': ('Great Seljuk sultanate to Sanjar\'s death (1157), continued by the Seljuk sultans of Iraq and western Iran until Tughril III '
                   'was killed by the Khwarazmshah (1194)', '大塞尔柱至桑贾尔卒（1157年），其后伊拉克与西伊朗之塞尔柱苏丹延续至图格鲁勒三世为花剌子模沙所杀（1194年）'),
        'P00480': ('Founding by Muhammad Dirham-Kub (11th century) is traditional', '穆罕默德·迪尔汗-库布立国（11世纪）为传说'),
        'P00534': ('Early Nabhani rulers (12th–14th century) are poorly documented', '早期纳巴尼统治者（12—14世纪）文献稀少'),
        'P00543': ('Atabegs of Lesser Luristan; most rulers 1224–1593 unrecorded here; ended by the Safavids (1597)',
                   '小卢里斯坦阿塔贝格；1224—1593年诸统治者此处未录；萨法维王朝终结之（1597年）'),
        'P00558': ('Byzantine successor state after the Fourth Crusade; recovered Constantinople (1261). The Byzantine Empire (P00176) is recorded '
                   'without a gap 1204–1261: to be resolved in G07', '第四次十字军后之拜占庭继承国；1261年收复君士坦丁堡。拜占庭帝国（P00176）1204—1261年未设中断：待G07处理'),
        'P00598': ('After Abu Sa\'id\'s death (1335) puppet khans until 1357', '阿布·赛义德卒（1335年）后傀儡汗至1357年'),
        'P00621': ('The Interregnum (1402–1413) is a civil war among Bayezid\'s sons, not a gap: Ottoman princes held the territory',
                   '空位期（1402—1413年）为巴耶济德诸子内战，非中断：奥斯曼王子仍据其地'),
    }
    CIRCA_START = {'P00480', 'P00490', 'P00491', 'P00508', 'P00534', 'P00543', 'P00591', 'P00596', 'P00599', 'P00607', 'P00614', 'P00617'}
    for pid in B3:
        kw = {'start_precision': C if pid in CIRCA_START else ''}
        if pid in ('P00480', 'P00534'):
            kw['certainty'] = DIS
        if pid in NOTES:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)

# ---- D2 Mongol-era vassals -------------------------------------------------------------------------------------------
if MONGOL == 'rus':
    span('P00493', end=1277, drop_phases=True,
         note_en='Mongol vassal from Köse Dağ (1243), with its own administration under the Pervane. Ends 1277, when Abaqa executed the Pervane '
                 'and the Ilkhans took over the administration. Nominally continued until 1308 (Mesud III)',
         note_zh='克塞山之战（1243年）后为蒙古附庸，由佩尔瓦内主持自有行政。1277年阿八哈处死佩尔瓦内、伊儿汗国接管行政而止。名义上延续至1308年（马苏德三世）')
    clip_after('P00493', 1277, 'Seljuk sultan under direct Ilkhanid administration (after 1277)')
elif MONGOL == 'goryeo':
    span('P00493', end=1243, drop_phases=True,
         note_en='Ends with Köse Dağ (1243): Mongol, then Ilkhanid dependency. Nominally continued until 1308',
         note_zh='克塞山之战（1243年）而止：此后为蒙古、伊儿汗国附庸。名义上延续至1308年')
    clip_after('P00493', 1243, 'Seljuk sultan under Mongol dependency (after 1243)')
    d.set_ruler('R007547', end=1243, source=W, reason='Rusudan submitted to the Mongols (1243)')
    drop(['R007548', 'R007549', 'R007550', 'R007551', 'R007552', 'R007553', 'R007554'], 'king during the Mongol dependency gap')
    d.set_ruler('R007555', start=1327, source=W, reason='king from 1299/1318; independent of the Ilkhans from 1327')
    d.add_gap('P00445', last_year=1243, resume_year=1327, source=W, reason_en='Mongol, then Ilkhanid suzerainty (kings named by the khans)',
              note_en='After a dependency gap (1243–1327: Mongol and Ilkhanid suzerainty, kings of the Bagrationi house named by the khans), '
                      'George V stopped the tribute and reunited Georgia', note_zh='经dependency gap（1243—1327年：蒙古及伊儿汗国宗主，汗廷册立巴格拉季昂尼王室之王）后，乔治五世停贡并重新统一格鲁吉亚')

# ---- D3 Armenian Cilicia ---------------------------------------------------------------------------------------------
if CILICIA_1080:
    span('P00550', start=1080, start_precision=C,
         note_en='Ruben I founds the Armenian principality in Cilicia (c. 1080); Leo II crowned king (6 January 1198); Mongol tributary from 1236; '
                 'Sis taken by the Mamluks (1375)', note_zh='鲁本一世于奇里乞亚建立亚美尼亚公国（约1080年）；利翁二世加冕为王（1198年1月6日）；1236年起向蒙古纳贡；1375年马穆鲁克攻陷西斯')
    for a, b in ((1080, 1137), (1144, 1198)):
        d.add_name('P00550', 'historiographic', 'Armenian Principality of Cilicia', '奇里乞亚亚美尼亚公国', start=a, end=b, source=W)
    kings('P00550', [('Ruben I', '鲁本一世', 1080, 1095, C), ('Constantine I', '君士坦丁一世', 1095, 1100, C),
                     ('Thoros I', '托罗斯一世', 1100, 1129, C), ('Constantine II', '君士坦丁二世', 1129, 1129),
                     ('Leo I', '利翁一世', 1129, 1137, '', ('prince; captured by John II Komnenos', '亲王；为约翰二世·科穆宁所俘')),
                     ('Thoros II', '托罗斯二世', 1144, 1169, C), ('Ruben II', '鲁本二世', 1169, 1170), ('Mleh', '姆莱赫', 1170, 1175),
                     ('Ruben III', '鲁本三世', 1175, 1187), ('Leo II', '利翁二世', 1187, 1198, '', ('prince; crowned king as Leo I (1198)', '亲王；1198年加冕为王，称利翁一世'))],
          title='title.prince')
    d.add_gap('P00550', last_year=1137, resume_year=1144, source=W,
              reason_en='John II Komnenos retook Cilicia and carried off Leo I and his sons (1137)',
              note_en='Thoros II, son of Leo I, escaped Constantinople and recovered the mountain fortresses (1144/1145): same house and title (§3.3)',
              note_zh='利翁一世之子托罗斯二世逃离君士坦丁堡，收复山地要塞（1144/1145年）：同一王室与称号（§3.3）')

# ---- D4 client ends --------------------------------------------------------------------------------------------------
if CLIENT_ENDS:
    span('P00444', end=1051, drop_phases=True,
         note_en='Ends 1051, when Faramurz surrendered Isfahan to Tughril and received Yazd and Abarquh as a Seljuk fief. Nominally continued '
                 'as Seljuk vassals at Yazd until 1141', note_zh='1051年法拉姆兹将伊斯法罕交予图格鲁勒、受封亚兹德与阿巴尔库为塞尔柱采邑而止。名义上以塞尔柱附庸身份在亚兹德延续至1141年')
    clip_after('P00444', 1051, 'Seljuk vassal lord of Yazd after the end of the polity')
    span('P00480', end=1515, drop_phases=True,
         note_en='Tributary to Portugal from 1507; ends 1515, when Albuquerque took Hormuz, built the fortress and controlled the kings. '
                 'Nominally continued until the Anglo-Persian capture (1622)',
         note_zh='1507年起向葡萄牙纳贡；1515年阿尔布克尔克占霍尔木兹、筑要塞并控制国王而止。名义上延续至英波联军攻占（1622年）')
    clip_after('P00480', 1515, 'king under Portuguese control after 1515')
    span('P00548', end=1474, certainty=DIS,
         note_en='Ends 1474: after James III\'s death Venice governed through councillors and a garrison for Queen Catherine Cornaro. '
                 'Nominally continued until her abdication in favour of Venice (1489)',
         note_zh='1474年雅克三世死后，威尼斯通过参议与驻军为凯瑟琳·科纳罗女王代行统治而止。名义上延续至其让位予威尼斯（1489年）')
    d.set_ruler('R009208', end=1474, source=W, reason='queen until 1489 under Venetian control', note_en='queen until 1489 under Venetian control',
                note_zh='在威尼斯控制下为女王至1489年')

# ---- D5 gaps ---------------------------------------------------------------------------------------------------------
if GAPS:
    d.add_gap('P00460', last_year=1060, resume_year=1081, source=W, reason_en='Sulayhid conquest of Zabid (1060)',
              note_en='Sa\'id ibn Najah retook Zabid (1081)', note_zh='赛义德·伊本·纳贾赫收复扎比德（1081年）')
    d.add_gap('P00460', last_year=1083, resume_year=1086, source=W, reason_en='Sulayhid reconquest',
              note_en='Sa\'id ibn Najah restored (1086)', note_zh='赛义德·伊本·纳贾赫复位（1086年）')
    d.add_gap('P00462', last_year=1038, resume_year=1048, source=W,
              reason_en='Fatimid rule of Aleppo (Anushtakin 1038–1042; Thimal as Fatimid-appointed governor 1042–1048)',
              note_en='Thimal ruled in his own right after repelling the Fatimids (1048)', note_zh='帖马尔击退法蒂玛军后自主统治（1048年）')
    d.add_gap('P00462', last_year=1058, resume_year=1060, source=W, reason_en='Thimal exchanged Aleppo for Fatimid governorships (Ibn Mulhim governor)',
              note_en='Mahmud ibn Nasr took Aleppo (1060)', note_zh='马哈茂德·伊本·纳斯尔夺取阿勒颇（1060年）')
    d.set_ruler('R009894', end=1398, source=W, reason='Ottoman annexation 1398')
    d.add_gap('P00591', last_year=1398, resume_year=1402, source=W, reason_en='Ottoman annexation (1398)',
              note_en='Mehmed II restored by Timur after Ankara (1402)', note_zh='安卡拉之战后帖木儿扶立穆罕默德二世复位（1402年）')
    d.set_ruler('R009954', end=1390, source=W, reason='Ottoman annexation 1390')
    d.add_gap('P00599', last_year=1390, resume_year=1402, source=W, reason_en='Ottoman annexation (1390)',
              note_en='Ilyas restored by Timur after Ankara (1402)', note_zh='安卡拉之战后帖木儿扶立伊利亚斯复位（1402年）')

# ---- D6 ends ---------------------------------------------------------------------------------------------------------
if ENDS:
    span('P00499', end=1150, note_en='Zengi took Edessa (1144); the county held out west of the Euphrates at Turbessel until 1150',
         note_zh='赞吉攻取埃德萨（1144年）；伯国在幼发拉底河以西据图尔贝塞勒至1150年')
    d.set_ruler('R008229', end=1150, source=W, reason='captured 1150')
    span('P00617', end=1345, note_en='Annexed by Orhan (c. 1345)', note_zh='约1345年为奥尔汗吞并', drop_phases=True)
    span('P00491', end=1253, certainty=DIS, note_en='Weakened by the Salghurid invasion (1235); replaced by the Usfurids (1253)',
         note_zh='1235年遭撒鲁尔王朝入侵而衰；1253年为乌斯富尔王朝取代')

# ---- D7 Burids, Kart region ------------------------------------------------------------------------------------------
if BURIDS:
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == 'P00518')
    bu = d.add_polity(fields={'name_en': 'Burid dynasty', 'name_zh': '布里王朝', 'region_id': 'reg.west_asia', 'present_day_codes': 'SYR',
                              'founder_en': 'Toghtekin', 'founder_zh': '托格特金', 'evidence_tier': 'A'},
                      spans=[{'start': 1104, 'end': 1154, 'note_en': 'Toghtekin, atabeg of Duqaq\'s infant son, took power in Damascus (1104); '
                              'Nur al-Din took Damascus (1154)', 'note_zh': '杜卡克幼子之阿塔贝格托格特金掌大马士革之权（1104年）；1154年努尔丁攻取大马士革'}],
                      phases=[{'name_en': 'Burid Damascus', 'name_zh': '布里王朝大马士革', 'start': 1104, 'end': 1154}],
                      ratings={k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}, source=W,
                      reason_en='missing polity: Burid dynasty of Damascus (enwiki), 1104–1154')
    d._say(f'{bu} Burid dynasty: grades copied from P00518 as a placeholder; review in Stage 3')
    kings(bu, [('Toghtekin', '托格特金', 1104, 1128), ('Taj al-Muluk Buri', '塔吉·穆卢克·布里', 1128, 1132),
               ('Shams al-Muluk Isma\'il', '沙姆斯·穆卢克·伊斯玛仪', 1132, 1135), ('Shihab al-Din Mahmud', '希哈布丁·马哈茂德', 1135, 1139),
               ('Jamal al-Din Muhammad', '贾马勒丁·穆罕默德', 1139, 1140), ('Mujir al-Din Abaq', '穆吉尔丁·阿巴克', 1140, 1154)], title='title.emir')
    d.add_relation(bu, 'P00518', 'merged_into', start=1154, source=W)
    d.set_polity('P00586', region_id='reg.central_asia', source=W)

d.save()
