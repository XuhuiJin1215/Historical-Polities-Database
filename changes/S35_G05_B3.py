"""S35 — Stage 2.8, regional pass G05 North and East Africa, batch B3: polities starting 1000–1499 (24 + Simien).

The Maghreb dynasties (Hammadids, Zirids, Almoravids, Almohads, Hafsids, Zayyanids, Marinids, Wattasids), the Mamluks,
Zagwe, the Ethiopian Empire, Ifat, Adal, Dahlak, Ajuran, the Great Lakes and southern Ethiopian kingdoms, Tunjur, Maravi,
Ennarea, Shilluk; and the Kingdom of Simien's sovereignty check (S34). Spans checked against English Wikipedia.
Rules: I1–I5 (+ S30 Rus model), R2 v1.10/v1.11, §3.3, §3.3a (+ v1.13 notes), I4 case note S34.
Decisions are switches below (see notes/sessions/2026-11-03-S35-G05-B3.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S35_G05_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S35) -----------------------------------------------------------------------------------------
PRECISION = True      # D1: precision, source and notes on every B3 span
MAMLUKS = 'merge'     # D2: 'merge' = Bahri and Burji Mamluks one polity, the Mamluk Sultanate 1250–1517 (R2 v1.11: Barquq's
                      #     accession was an internal takeover; historiography treats one state); 'keep' = two polities
HAFSID_GAP = True     # D3: Hafsids: gap 1569–1573 (Ottoman Tunis); restored by Don John with Muhammad VI (a Hafsid prince);
                      #     ends 1574. Spanish vassalage from 1535 kept the house and its administration (Rus model)
TLEMCEN_GAPS = True   # D4: Kingdom of Tlemcen: gaps 1337–1348 and 1352–1359 (Marinid occupations)
ETHIOPIA_1936 = True  # D5: Ethiopian Empire: gap 1936–1941 (Italian occupation; a government in exile alone does not continue a
                      #     polity, §3.3a); Haile Selassie restored 1941 (§3.3). Settles the question left open in S12
SIMIEN = 'remove'     # D6 (Xuhui: remove — very little evidence): Simien (I5 check, S34): 'c1550' = a polity from the 16th century to 1626 (the Beta Israel were united
                      #     under their own leaders only then; before, local governors within Ethiopia); 'c1329' = keep 1329–1626;
                      #     'remove' = never more than an autonomous region (fails I1)
RWANDA = 'c1458'      # D7: Kingdom of Rwanda: 'c1458' = from Ruganzu I Bwimba (Rwandan historians; Britannica: 15th–16th
                      #     century), earlier kings of the genealogy removed (I4 case note S34); 'c1650' = from Ruganzu II Ndori
                      #     (Vansina; enwiki infobox), all earlier kings removed; 'keep' = c. 1250
SOUTH = True          # D8: Wolaita c. 1560–1894 (legendary earlier dynasties to the note; Menelik's conquest 1894);
                      #     Maravi c. 1480–1891 (enwiki)
RELATIONS = True      # D9: succession relations among the B3 polities

d = Data('.', session='S35')
W = 'enwiki'
C, CEN, DIS = 'circa', 'century', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


B3 = ['P00455', 'P00477', 'P00478', 'P00485', 'P00513', 'P00527', 'P00578', 'P00581', 'P00587', 'P00590', 'P00592', 'P00594',
      'P00595', 'P00602', 'P00604', 'P00627', 'P00675', 'P00680', 'P00693', 'P00701', 'P00704', 'P00722', 'P00740', 'P00752']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00455': ('Hammad ibn Buluggin broke with his Zirid kin (1014/1015); the Almohads took Béjaïa (1152)',
                   '哈马德·本·布卢金与齐里同族决裂（1014/1015年）；1152年阿尔摩哈德攻取贝贾亚'),
        'P00477': ('Fatimid viceroys in Ifriqiya from 972; counted from al-Mu\'izz ibn Badis\'s break with the Fatimids (c. 1048), as a '
                   'polity starts at independence (S29, S31). Lost Mahdia to the Normans of Sicily (1148)',
                   '自972年为法蒂玛之伊非里基亚总督；自穆伊兹·本·巴迪斯与法蒂玛决裂（约1048年）起算，政体始于独立（S29、S31）。1148年马赫迪耶失于西西里诺曼人'),
        'P00478': ('Almoravid movement among the Sanhaja (from c. 1040); took Marrakesh (1070) and al-Andalus; ended by the Almohads (1147)',
                   '桑哈贾人之穆拉比特运动（约1040年起）；1070年取马拉喀什并取安达卢斯；1147年为阿尔摩哈德所灭'),
        'P00485': ('Island sultanate in the Dahlak archipelago; conquered by the Ottomans (1557)', '达赫拉克群岛之岛屿苏丹国；1557年为奥斯曼所灭'),
        'P00513': ('Ibn Tumart proclaimed Mahdi (1121); Abd al-Mu\'min took Marrakesh (1147); ended when the Marinids took Marrakesh (1269)',
                   '伊本·图马特称马赫迪（1121年）；阿卜杜·穆敏取马拉喀什（1147年）；1269年马林王朝取马拉喀什而亡'),
        'P00527': ('Agaw dynasty; start traditionally c. 900–1137 (disputed); overthrown by Yekuno Amlak (1270)',
                   '阿高王朝；起始传统定于约900至1137年间（有争议）；1270年为耶库诺·阿姆拉克所推翻'),
        'P00587': ('Marinid chiefs from 1244; took Marrakesh (1269). From 1420 the Wattasid viziers ruled through Marinid sultans '
                   '(effective rulers); ended by the Fez revolt that killed Abd al-Haqq II (1465)',
                   '1244年起之马林酋长；1269年取马拉喀什。1420年起瓦塔斯维齐尔以马林苏丹为号统治（实际统治者）；1465年非斯起义杀阿卜杜·哈克二世而亡'),
        'P00740': ('The Wattasid vizier line took the sultan\'s title when Muhammad al-Shaykh entered Fez (1472): R2 by the title rule (v1.10). '
                   'Ended by the Saadians (1554)', '瓦塔斯维齐尔一系于穆罕默德·谢赫入非斯时称苏丹（1472年）：依称号规则适用R2（v1.10）。1554年为萨阿德王朝所灭'),
        'P00592': ('Somali sultanate in the south, known largely from oral tradition and Portuguese reports; dates approximate',
                   '索马里南部苏丹国，主要据口述传统与葡萄牙记载；年代约略'),
        'P00604': ('Walashma sultanate; tributary to Ethiopia from 1332, with sultans chosen by the emperor among the house (Rus model); '
                   'ended with Sa\'ad ad-Din II\'s death at Zeila (c. 1403, disputed)',
                   '瓦拉什马王朝苏丹国；1332年起向埃塞俄比亚纳贡，苏丹由皇帝于王室中择立（罗斯模式）；约1403年萨阿德丁二世死于泽拉而亡（有争议）'),
        'P00701': ('Founded by the sons of Sa\'ad ad-Din II returning from Yemen (1415); Imam Ahmad\'s conquest of Ethiopia (1529–1543); '
                   'capital moved to Aussa (1577)', '萨阿德丁二世诸子自也门归来所建（1415年）；伊玛目艾哈迈德征服埃塞俄比亚（1529—1543年）；1577年迁都奥萨'),
        'P00627': ('Founding by Kato Kintu in the 14th century is traditional; British protectorate from 1894 (I2)', '14世纪卡托·金图立国属传说；1894年起为英国保护国（I2）'),
        'P00680': ('Founding c. 1390 is traditional; conquered by Menelik II (1897)', '约1390年立国属传说；1897年为孟尼利克二世所灭'),
        'P00693': ('Tunjur kingdom in Darfur and Wadai from the 15th century; superseded by the Keira sultanate of Darfur and Wadai (c. 1650)',
                   '15世纪起达尔富尔与瓦代之通朱尔王国；约1650年为达尔富尔之凯拉苏丹国与瓦代所取代'),
        'P00722': ('Gibe kingdom; conquered by the Oromo (c. 1710)', '吉贝诸王国之一；约1710年为奥罗莫人所灭'),
        'P00752': ('Founded by Nyikang, semi-legendary, in the late 15th century; conquered by the Turco-Egyptians (1861)',
                   '半传说人物尼康于15世纪末所建；1861年为土耳其-埃及所灭'),
    }
    CIRCA_START = {'P00477', 'P00478', 'P00485', 'P00527', 'P00592', 'P00604', 'P00627', 'P00680', 'P00693', 'P00722', 'P00752'}
    CIRCA_END = {'P00592', 'P00604', 'P00693', 'P00722'}
    DISP = {'P00527', 'P00604', 'P00627', 'P00752'}
    for pid in B3:
        if pid in ('P00578', 'P00581', 'P00602', 'P00594', 'P00595', 'P00704', 'P00675') or (pid == 'P00590' and MAMLUKS == 'merge'):
            continue                                                   # handled below
        kw = {}
        if pid in CIRCA_START:
            kw['start_precision'] = C
        if pid in CIRCA_END:
            kw['end_precision'] = C
        if pid in DISP:
            kw['certainty'] = DIS
        if pid in NOTES:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)

# ---- D2 Mamluks ------------------------------------------------------------------------------------------------------
if MAMLUKS == 'merge':
    d.merge('P00590', 'P00675', source=W, reason_en='Barquq\'s accession (1382) was an internal takeover of the same sultanate (R2 v1.11)',
            reason_zh='巴尔库克继位（1382年）为同一苏丹国之内部夺权（R2 v1.11）')
    d.join_spans('P00590', source=W, reason='internal takeover, one state (R2 v1.11)')
    d.set_polity('P00590', name_en='Mamluk Sultanate', name_zh='马穆鲁克苏丹国', source=W)
    span('P00590', note_en='Mamluk Sultanate of Egypt and Syria from the murder of Turanshah and the reign of Shajar al-Durr (1250). '
                           'The Bahri (Turkic) and Burji (Circassian) periods are phases: Barquq\'s accession (1382) was an internal '
                           'takeover of the same state, which historiography treats as one (R2 v1.11). Abbasid shadow caliphs in Cairo '
                           'from 1261. Ended by the Ottoman conquest (1517)',
         note_zh='自图兰沙被杀、沙贾尔·杜尔即位（1250年）起之埃及与叙利亚马穆鲁克苏丹国。巴赫里（突厥）与布尔吉（切尔克斯）时期为其阶段：巴尔库克继位（1382年）'
                 '为同一国家之内部夺权，史学视为一国（R2 v1.11）。1261年起开罗有阿拔斯傀儡哈里发。1517年奥斯曼征服而亡')
    d.add_name('P00590', 'historiographic', 'Bahri Mamluks', '巴赫里马穆鲁克王朝', start=1250, end=1382, source=W)
    d.add_name('P00590', 'historiographic', 'Burji Mamluks', '布尔吉马穆鲁克王朝', start=1382, end=1517, source=W)
else:
    span('P00590'); span('P00675')

# ---- D3 Hafsids ------------------------------------------------------------------------------------------------------
HAF1 = ('Abu Zakariya, Almohad governor of Ifriqiya, declared independence (1229). Charles V restored al-Hasan as a Spanish vassal '
        '(1535; tribute, garrison at La Goulette); the house kept its throne and administration (Rus model, S30)',
        '阿尔摩哈德之伊非里基亚总督阿布·扎卡里亚宣布独立（1229年）。查理五世复立哈桑为西班牙附庸（1535年；纳贡，拉古莱特驻军）；王室保有王位与行政（罗斯模式，S30）')
if HAFSID_GAP:
    d.add_gap('P00578', last_year=1569, resume_year=1573, source=W, reason_en='Uluj Ali of Algiers took Tunis for the Ottomans (1569)')
    span('P00578', 1, note_en=HAF1[0] + '. Ahmad III fled to the Spanish at La Goulette when Uluj Ali took Tunis (1569)',
         note_zh=HAF1[1] + '。1569年乌卢吉·阿里攻取突尼斯，艾哈迈德三世奔拉古莱特之西班牙人')
    span('P00578', 2, note_en='After a gap (1569–1573: Ottoman occupation of Tunis under Uluj Ali of Algiers), Don John of Austria retook '
                              'Tunis and installed Muhammad VI, brother of Ahmad III (1573): same house (§3.3; a Spanish choice among the '
                              'house\'s princes, Rus model). Ended by the Ottoman conquest (September 1574)',
         note_zh='经中断（1569—1573年：阿尔及尔之乌卢吉·阿里为奥斯曼占领突尼斯）后，奥地利的唐·胡安收复突尼斯，立艾哈迈德三世之弟穆罕默德六世（1573年）：'
                 '同一王室（§3.3；西班牙于王室中择立，罗斯模式）。1574年9月奥斯曼征服而亡')
else:
    span('P00578', note_en=HAF1[0], note_zh=HAF1[1])

# ---- D4 Tlemcen ------------------------------------------------------------------------------------------------------
TL1 = ('Zayyanid kingdom founded by Yaghmurasen ibn Zayyan (1235)', '叶格穆拉森·本·扎扬所建之扎扬王国（1235年）')
if TLEMCEN_GAPS:
    d.add_gap('P00581', last_year=1337, resume_year=1348, source=W, reason_en='Marinid conquest; Abu Tashufin I killed (1337)')
    d.add_gap('P00581', last_year=1352, resume_year=1359, source=W, reason_en='second Marinid conquest under Abu Inan (1352)')
    span('P00581', 1, note_en=TL1[0] + '. Ends when the Marinid sultan Abu al-Hasan took Tlemcen after a two-year siege (1337)',
         note_zh=TL1[1] + '。马林苏丹阿布·哈桑围城两年后攻取特莱姆森（1337年）而止')
    span('P00581', 2, note_en='After a gap (1337–1348: Marinid conquest; Abu Tashufin I and his sons killed), Abu Sa\'id Uthman II and Abu '
                              'Thabit, sons of Abu Tashufin I, retook Tlemcen after Abu al-Hasan\'s defeat at Kairouan (1348; §3.3)',
         note_zh='经中断（1337—1348年：马林征服，阿布·塔舒芬一世及其诸子战死）后，阿布·塔舒芬一世之子阿布·赛义德·奥斯曼二世与阿布·萨比特于阿布·哈桑兵败凯鲁万后收复特莱姆森（1348年；§3.3）')
    span('P00581', 3, note_en='After a gap (1352–1359: second Marinid conquest under Abu Inan), Abu Hammu II, nephew of Abu Sa\'id, '
                              'restored the kingdom (1359; §3.3). Later Spanish and Ottoman interventions; annexed by the Ottomans (1556)',
         note_zh='经中断（1352—1359年：阿布·伊南第二次马林征服）后，阿布·赛义德之侄阿布·哈姆二世复国（1359年；§3.3）。其后西班牙与奥斯曼干预；1556年为奥斯曼兼并')
else:
    span('P00581', note_en=TL1[0], note_zh=TL1[1])

# ---- D5 Ethiopia -----------------------------------------------------------------------------------------------------
ETH1 = ('Solomonic dynasty from Yekuno Amlak (1270). The Adal conquest (1529–1543) and the Zemene Mesafint (1769–1855) are not gaps: '
        'the emperors kept territory (§3.3a)', '自耶库诺·阿姆拉克（1270年）起之所罗门王朝。阿达勒征服（1529—1543年）与王子时代（1769—1855年）不构成中断：皇帝仍据有领土（§3.3a）')
if ETHIOPIA_1936:
    d.add_gap('P00602', last_year=1936, resume_year=1941, source=W,
              reason_en='Italian conquest (Addis Ababa taken May 1936); Italian East Africa; Haile Selassie in exile')
    d.set_ruler('R010084', end=1936, source=W, reason='Italian occupation 1936–1941 (gap)', note_en='in exile 1936–1941', note_zh='1936—1941年流亡')
    d.add_ruler('P00602', role='monarch', title_id=d.t['rulers'][[r['ruler_id'] for r in d.t['rulers']].index('R010084')]['title_id'],
                name_en='Haile Selassie', name_zh=next(r['name_zh'] for r in d.t['rulers'] if r['ruler_id'] == 'R010084'),
                start=1941, end=1974, source=W, reason='restored after the Italian occupation', note_en='restored 1941; deposed by the Derg (1974)',
                note_zh='1941年复位；1974年为德尔格所废')
    span('P00602', 1, note_en=ETH1[0] + '. Ends with the Italian conquest (Addis Ababa taken, May 1936)',
         note_zh=ETH1[1] + '。1936年5月意大利攻陷亚的斯亚贝巴而止')
    span('P00602', 2, note_en='After a gap (1936–1941: Italian occupation as part of Italian East Africa; Haile Selassie in exile, and a '
                              'government in exile alone does not continue a polity, §3.3a), Haile Selassie returned with British and Patriot '
                              'forces and re-entered Addis Ababa (5 May 1941): same emperor, title and order (§3.3). Deposed by the Derg (1974)',
         note_zh='经中断（1936—1941年：意大利占领，并入意属东非；海尔·塞拉西流亡，而流亡政府本身不能延续政体，§3.3a）后，海尔·塞拉西随英军与爱国者武装归国，'
                 '1941年5月5日重返亚的斯亚贝巴：同一皇帝、称号与秩序（§3.3）。1974年为德尔格所废')
else:
    span('P00602', note_en=ETH1[0], note_zh=ETH1[1])

# ---- D6 Simien (I5 check, S34) ---------------------------------------------------------------------------------------
SIM = ('The Beta Israel of Semien were united under their own leaders from the 16th century; in the 14th and 15th centuries the sources '
       'show local governors within the Ethiopian realm, politically divided (Kaplan). Leaders Radai (under Minas and Sarsa Dengel), '
       'Gweshen and Gideon (dates uncertain, not entered); own army, own wars and alliances against the emperors (V1–V3 met in practice). '
       'Ended by Susenyos I (1624–1626; campaign against the last capital in the Sägänät valley). Earlier periods (a kingdom from the 4th '
       'century; Queen Gudit, c. 960) are tradition without supporting evidence (I4 case note S34)',
       '塞米恩之贝塔以色列自16世纪方统一于本族首领之下；14、15世纪史料所见乃埃塞俄比亚境内之地方总督，政治上分散（卡普兰）。首领有拉代（米纳斯与萨尔萨·丹格尔时）、'
       '圭申与基甸（年代不确，未录）；自有军队，自行对诸帝作战与结盟（实际满足V1—V3）。苏森约斯一世时终结（1624—1626年；进攻其末都塞格内特谷地）。'
       '更早时期（4世纪立国之说；约960年之女王古迪特）为无佐证之传说（S34之I4案例说明）')
if SIMIEN == 'c1550':
    span('P00427', start=1550, start_precision=CEN, certainty=DIS, note_en=SIM[0], note_zh=SIM[1])
elif SIMIEN == 'c1329':
    span('P00427', note_en=SIM[0], note_zh=SIM[1])
else:
    d.remove_polity('P00427', source=W,
                    reason_en='too little evidence of a unified, de facto independent Beta Israel state (I1, I4): before the 16th century '
                              'local governors within Ethiopia; the later autonomy of Semien is thinly documented (Xuhui, S35)',
                    reason_zh='统一且事实独立之贝塔以色列国家证据过少（I1、I4）：16世纪前为埃塞俄比亚境内之地方总督；其后塞米恩之自治记载稀少（S35）')
    pl = next((r for r in d.t['vocab/places'] if r['id'] == 'place.amba_yehouda'), None)
    if pl and not any(a['value_id'] == 'place.amba_yehouda' for a in d.t['polity_attributes']):
        d.t['vocab/places'].remove(pl); d._touch('vocab/places')
        d._note('delete_row', 'place.amba_yehouda', 'places: legendary capital of the removed Kingdom of Simien, no longer used', W)

# ---- D7 Rwanda -------------------------------------------------------------------------------------------------------
RW = ('Kingdom of the Nyiginya dynasty. Its early history rests on oral tradition; Rwandan historians count from Ruganzu I Bwimba '
      '(c. 1458), Vansina from Ruganzu II Ndori (mid-17th century). Expanded under Kigeli IV Rwabugiri; German alliance and protection (1897, I2)',
      '尼吉尼亚王朝之王国。早期历史依据口述传统；卢旺达史家自鲁甘祖一世布温巴（约1458年）起算，范西纳自鲁甘祖二世恩多里（17世纪中叶）起算。'
      '基加利四世卢瓦布吉里时扩张；1897年与德国结盟并受其保护（I2）')
rw = d.rulers('P00594')
if RWANDA == 'c1458':
    span('P00594', start=1458, start_precision=C, certainty=DIS, drop_phases=True, note_en=RW[0], note_zh=RW[1])
    drop([r['ruler_id'] for r in rw if int(r['start']) < 1458], 'king of the genealogy before Ruganzu I Bwimba (tradition, I4 case note S34)')
elif RWANDA == 'c1650':
    span('P00594', start=1650, start_precision=C, certainty=DIS, drop_phases=True, note_en=RW[0], note_zh=RW[1])
    drop([r['ruler_id'] for r in rw if int(r['start']) < 1600], 'king of the genealogy before Ruganzu II Ndori (Vansina; I4 case note S34)')
else:
    span('P00594', start_precision=C, certainty=DIS, note_en=RW[0], note_zh=RW[1])

# ---- D8 Wolaita and Maravi -------------------------------------------------------------------------------------------
if SOUTH:
    span('P00595', start=1560, start_precision=C, end=1894, certainty=DIS, drop_phases=True,
         note_en='Kingdom of the Tigre dynasty (from c. 1560); the earlier Malla dynasties and the founding of c. 1251 are tradition (I4 case '
                 'note S34). Tributary to Kaffa by 1830. Conquered by Menelik II (1894); Tona Gaga made governor',
         note_zh='提格雷王朝之王国（约1560年起）；更早之马拉诸王朝及约1251年立国属传说（S34之I4案例说明）。1830年前向卡法纳贡。1894年为孟尼利克二世所灭；托纳·加加被任为总督')
    d.set_ruler('R009936', end=1894, source=W, reason='captured by Menelik II (1894)')
    span('P00704', start=1480, start_precision=C, end=1891, certainty=DIS,
         note_en='Maravi confederacy under the Kalonga, founded c. 1480 by migrants into the Shire valley; at its height under Muzura '
                 '(17th century); declined in the 18th–19th centuries; British protectorate (1891). Known mainly from oral tradition',
         note_zh='卡隆加治下之马拉维联盟，约1480年由迁入希雷河谷者所建；17世纪穆祖拉时鼎盛；18—19世纪衰落；1891年英国保护。主要据口述传统')

# ---- D9 relations ----------------------------------------------------------------------------------------------------
if RELATIONS:
    for a, b, y in (('P00513', 'P00587', 1269), ('P00478', 'P00513', 1147), ('P00587', 'P00740', ''), ('P00527', 'P00602', 1270),
                    ('P00701', 'P00808', 1577)):
        d.add_relation(a, b, 'succeeded_by', start=y, source=W)
    d.add_relation('P00701', 'P00604', 'restoration_of', source=W,
                   note_en='the Walashma house after 12 years; a new sultanate at Dakkar, counted separately by historiography (§3.3 criterion 4)',
                   note_zh='瓦拉什马王室12年后复起；于达卡尔另立新苏丹国，史学分计（§3.3第4项）')

d.save()
