"""S45 — Personal unions: schema v1.5 tables (data/unions.csv, data/union_members.csv) and the first backfill.

Standards v1.15 (§3.2): a realm that shares its monarch with another stays its own polity until formal union,
incorporation, external conquest or I2. The union itself is recorded here, as a named group with time-ranged members,
much like a lineage (but a polity can belong to several unions, and membership has years).
Backfill: the unions behind decisions already taken in G07 (S43, S44) plus the well-known cases among polities that are
already in the data (England–Scotland, Poland–Lithuania, Bohemia–Hungary). Later regional passes add their own.
Decisions are switches below (see notes/sessions/2026-11-06-S45-personal-unions.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S45_unions.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S45) -----------------------------------------------------------------------------------------
IBERIA = True           # D1: the G07 unions: León–Castile 1072–1157, Navarre–France (1284–1328; 1589–1620),
                        #     Catholic Monarchs 1479–1516, Aragon–Sicily 1409–1516, Spain–Sicily 1516–1713, Iberian Union
                        #     1580–1640
NAVARRE = 'two'         # D2: 'two' = two unions (Capetian 1284–1328, Bourbon 1589–1620), since the dynasties and terms
                        #     differ; 'one' = one union "Navarre and France" with two ranges per member
CROWNS = True           # D3: Union of the Crowns, England–Scotland 1603–1707 (Commonwealth 1649–1660 in the note)
POLAND = 'ranges'       # D4: 'ranges' = Poland–Lithuania 1386–1434, 1447–1492, 1501–1569 (separate rulers in between);
                        #     'whole' = one range 1386–1569 with the breaks in the note
BOHEMIA = True          # D5: Jagiellonian Bohemia–Hungary 1490–1526 (G08 can add the Luxembourg/Habsburg episodes)

d = Data('.', session='S45')
W = 'enwiki'

if IBERIA:
    d.add_union('Union of León and Castile', '莱昂—卡斯蒂利亚联合',
                [('P00304', 1072, 1157), ('P00486', 1072, 1157)], source=W,
                note_en='Alfonso VI, Urraca and Alfonso VII held both crowns; divided again at Alfonso VII\'s death (1157). '
                        'Definitive union 1230 (Crown of Castile).',
                note_zh='阿方索六世、乌拉卡与阿方索七世同领两国王冠；1157年阿方索七世去世后再度分立。1230年永久合并（卡斯蒂利亚联合王国）。')
    if NAVARRE == 'two':
        d.add_union('Navarre and France (Capetian)', '纳瓦拉—法兰西联合（卡佩王朝）',
                    [('P00333', 1284, 1328), ('P00438', 1284, 1328)], source=W,
                    note_en='Through Joan I of Navarre\'s marriage to Philip IV (king of France from 1285); ended when '
                            'Navarre passed to Joan II in 1328.',
                    note_zh='因纳瓦拉女王胡安娜一世嫁腓力四世（1285年起为法王）而成；1328年纳瓦拉归胡安娜二世，联合结束。')
        d.add_union('Navarre and France (Bourbon)', '纳瓦拉—法兰西联合（波旁王朝）',
                    [('P00333', 1589, 1620), ('P00438', 1589, 1620)], source=W,
                    note_en='Henry III of Navarre became Henry IV of France; Navarre was incorporated into France in 1620.',
                    note_zh='纳瓦拉国王恩里克三世即位为法王亨利四世；1620年纳瓦拉并入法国。')
    else:
        d.add_union('Navarre and France', '纳瓦拉—法兰西联合',
                    [('P00333', 1284, 1328), ('P00438', 1284, 1328), ('P00333', 1589, 1620), ('P00438', 1589, 1620)],
                    source=W, note_en='Capetian (1284–1328) and Bourbon (1589–1620) unions; Navarre incorporated 1620.',
                    note_zh='卡佩王朝（1284–1328）与波旁王朝（1589–1620）两度联合；1620年纳瓦拉并入法国。')
    d.add_union('Catholic Monarchs', '天主教双王',
                [('P00539', 1479, 1516), ('P00579', 1479, 1516)], source=W,
                note_en='Isabella I of Castile and Ferdinand II of Aragon (dynastic union, separate institutions). The '
                        'crowns passed together to Charles I in 1516: Monarchy of Spain.',
                note_zh='卡斯蒂利亚女王伊莎贝拉一世与阿拉贡国王斐迪南二世（王朝联合，制度各自独立）。1516年两王冠同归查理一世：西班牙君主国。')
    d.add_union('Aragon and Sicily', '阿拉贡—西西里联合',
                [('P00539', 1409, 1516), ('P00521', 1409, 1516)], source=W,
                note_en='Sicily passed to Martin I of Aragon at the death of Martin the Younger (1409) and was ruled by '
                        'viceroys from then on. Earlier shared kings (Peter III 1282–1285, James II 1291–1296) not recorded.',
                note_zh='1409年小马丁去世，西西里归阿拉贡国王马丁一世，此后由总督治理。更早的共主（佩德罗三世1282–1285、海梅二世1291–1296）未录。')
    d.add_union('Sicily under the Spanish crown', '西班牙王室治下的西西里',
                [('P00521', 1516, 1713), ('P00773', 1516, 1700), ('P00855', 1700, 1713)], source=W,
                note_en='The kings of Spain were kings of Sicily, ruling through viceroys, until the Treaty of Utrecht '
                        'gave Sicily to Savoy (1713).',
                note_zh='西班牙国王兼任西西里国王，经总督治理，至1713年乌得勒支和约将西西里划归萨伏依。')
    d.add_union('Iberian Union', '伊比利亚联盟',
                [('P00528', 1580, 1640), ('P00773', 1580, 1640)], source=W,
                note_en='Philip II of Spain became Philip I of Portugal (Cortes of Tomar, 1581); ended by the Portuguese '
                        'Restoration War (1640).',
                note_zh='西班牙腓力二世成为葡萄牙国王腓力一世（1581年托马尔议会）；1640年葡萄牙复国战争使联合结束。')

if CROWNS:
    d.add_union('Union of the Crowns', '王冠联合',
                [('P00487', 1603, 1707), ('P00341', 1603, 1707)], source=W,
                note_en='James VI of Scotland became James I of England (1603); interrupted by the Commonwealth '
                        '(1649–1660); ended by the Acts of Union (1707), which created Great Britain.',
                note_zh='苏格兰国王詹姆斯六世即位为英格兰国王詹姆斯一世（1603）；共和国时期（1649–1660）中断；1707年联合法令成立大不列颠，联合结束。')

if POLAND:
    rng = [(1386, 1434), (1447, 1492), (1501, 1569)] if POLAND == 'ranges' else [(1386, 1569)]
    gap_en = 'Separate rulers 1434–1447 (Władysław III in Poland; Sigismund Kęstutaitis, then Casimir IV in Lithuania) ' \
             'and 1492–1501 (John I Albert; Alexander).'
    gap_zh = '1434–1447年两国君主分立（波兰为瓦迪斯瓦夫三世；立陶宛先后为日基蒙塔斯·卡斯图塔伊蒂斯、卡齐米日四世），' \
             '1492–1501年亦分立（扬一世·奥尔布拉赫特；亚历山大）。'
    d.add_union('Polish–Lithuanian union', '波兰—立陶宛联合',
                [(pid, s, e) for s, e in rng for pid in ('P00464', 'P00584')], source=W,
                note_en='From the Union of Krewo (1385; Jogaila crowned king of Poland 1386) to the Union of Lublin (1569), '
                        'which created the Polish–Lithuanian Commonwealth. ' + gap_en,
                note_zh='自克列沃联合（1385；约盖拉1386年加冕波兰国王）至卢布林联合（1569），后者建立波兰—立陶宛联邦。' + gap_zh)

if BOHEMIA:
    d.add_union('Jagiellonian Bohemia and Hungary', '雅盖隆王朝的波希米亚—匈牙利联合',
                [('P00552', 1490, 1526), ('P00442', 1490, 1526)], source=W,
                note_en='Vladislaus II of Bohemia elected king of Hungary (1490); ended with Louis II\'s death at Mohács (1526).',
                note_zh='波希米亚国王弗拉迪斯拉夫二世当选匈牙利国王（1490）；1526年路易二世战死于摩哈赤，联合结束。')

d.save()
