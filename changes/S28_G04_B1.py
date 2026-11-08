"""S28 — Stage 2.7, regional pass G04 West Asia, batch B1: polities starting before 1 CE (43).

Mesopotamia and Anatolia in the Bronze Age, the Iron Age Levant and Arabia, the Achaemenids, and the Hellenistic and
client kingdoms down to the turn of the era. Spans checked against English Wikipedia. Rules applied: I1, I2, I5 (V1:
a ruler appointed or removable by the overlord ends the polity), R2 v1.11, §3.3, §3.3a, end notes v1.11, A.7, §6.1.
Each polity is treated as a whole, including its years after 1 CE.
Decisions are switches below (see notes/sessions/2026-11-02-S28-G04-B1.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S28_G04_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S28) -----------------------------------------------------------------------------------------
PRECISION = True       # D1: circa/century precision, certainty and the enwiki source on every B1 span; Bronze Age
                       #     Mesopotamia stays on the middle chronology (Akkad 2334, Ur III 2112, Babylon falls 1595)
ASSYRIA_MERGE = True   # D2: Middle and Neo-Assyrian Empire are one polity, "Assyria" 1363–609 BCE (no break in 912/911:
                       #     same royal line, same state; the two names are a modern periodisation, kept as names)
CLIENT_ENDS = True     # D3: client kingdoms end when the overlord appoints or removes their kings (V1):
                       #     Pontus 63 BCE, Cappadocia 36 BCE, Commagene 17 CE, Atropatene 51 CE, Hasmonean 63 BCE,
                       #     Colchis c. 100 BCE, Mitanni c. 1330 BCE
HEROD_REMOVE = True    # D4: Herodian Kingdom removed (Herod appointed king by the Roman Senate, his heirs' shares
                       #     assigned and removed by Augustus: a client, not a sovereign state; I2/V1)
HIMYAR_525 = True      # D5: Himyar ends 525 (Aksumite conquest); Abraha's kingdom c. 535–c. 572 added as its own polity
                       #     (Aksumite general who took the throne and stopped paying tribute; external house, R2)
TRANSJORDAN_582 = True # D6: Moab and Ammon end c. 582 BCE (Nebuchadnezzar II's campaign; Babylonian province), not 400/332
IBERIA_580 = True      # D7: Kingdom of Iberia ends 580 (Hormizd IV abolishes the monarchy), not 523; four kings added
ARMENIA = True         # D8: "Armenian Empire" (83–69 BCE, one ruler) becomes the Artaxiad Kingdom of Armenia
                       #     189 BCE–c. 1 CE (nine kings); the Orontid Kingdom of Armenia c. 321–200 BCE added;
                       #     lineage Armenia (Arsacid Armenia 52–428 follows in B2)
BITHYNIA = True        # D9: add the Kingdom of Bithynia 297–74 BCE (gap 88–85: Pontic occupation)
TIERS_CODES = True     # D10: tier B for the United Kingdom of Israel and the Median Kingdom; second present-day codes for
                       #      Israel, Judah and the United Kingdom of Israel; Cappadocia gap 322–302

d = Data('.', session='S28')
W = 'enwiki'
KING = 'title.king'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(pid, ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def clip(pid, end, why='clipped to the span (A.7)'):
    for r in d.rulers(pid):
        if int(r['start']) > end:
            d.delete_ruler(r['ruler_id'], source=W, reason=f'after the end of the span ({end})')
        elif r['end'] and int(r['end']) > end:
            d.set_ruler(r['ruler_id'], end=end, source=W, reason=why)


def kings(pid, rows, title=KING):
    for n, z, s, e, *rest in rows:
        prec = rest[0] if rest else ''
        note = rest[1] if len(rest) > 1 else ('', '')
        d.add_ruler(pid, role='monarch', title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=prec,
                    end_precision=prec, note_en=note[0], note_zh=note[1], source=W, reason='ruler per English Wikipedia')


def rename_phase(pid, name_en, name_zh):
    for p in d.phases(pid):
        d._note('set_phase', p['phase_id'], f'name {p["name_en"]} -> {name_en}')
        p['name_en'], p['name_zh'] = name_en, name_zh
    d._touch('phases')


def new_polity(parent, *, fields, start, end, phase_en, phase_zh, note_en, note_zh, reason, sp='', ep='', cert=''):
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == parent)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    f = {'region_id': 'reg.west_asia', 'present_day_codes': 'TUR', 'evidence_tier': 'A'}
    f.update(fields)
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': sp, 'end_precision': ep,
                                         'certainty': cert, 'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades copied from {parent} as a placeholder; review in Stage 3')
    return nid


# ---- D2 Assyria (before D1, so the merged spans get their precision below) ------------------------------------------
if ASSYRIA_MERGE:
    d.merge('P00026', 'P00059', source=W,
            reason_en='same Assyrian state and royal line across 912/911 BCE (Ashur-dan II → Adad-nirari II); "Middle" and '
                      '"Neo-Assyrian" are a modern periodisation, not a break (labels never decide, S12)',
            reason_zh='公元前912/911年前后为同一亚述国家与王系（亚述丹二世→阿达德尼拉里二世）；“中亚述”“新亚述”为现代分期，并非断裂（标签不作依据，S12）')
    span('P00026', 2, start=-912)
    d.join_spans('P00026', source=W, reason='Middle and Neo-Assyrian periods are one continuous state')
    d.set_polity('P00026', name_en='Assyria', name_zh='亚述', source=W)
    d.add_name('P00026', 'historiographic', 'Middle Assyrian Empire', '中亚述帝国', start=-1363, end=-912, source=W)
    d.add_name('P00026', 'historiographic', 'Neo-Assyrian Empire', '新亚述帝国', start=-911, end=-609, source=W)
    d.add_name('P00026', 'official', 'Land of Ashur (māt Aššur)', '亚述之地', source=W)

# ---- D1 precision, certainty, source on every B1 span ---------------------------------------------------------------
C, CE, DIS = 'circa', 'century', 'disputed'
MC = ('Dates on the middle chronology', '年代采用中年代学')
if PRECISION:
    S = {  # pid: (start, end, start_precision, end_precision, certainty, (note_en, note_zh))
        'P00003': (None, None, C, C, '', MC),
        'P00004': (None, None, C, C, DIS, ('Middle chronology (Utu-hengal c. 2119); enwiki gives c. 2141–2050 on the short chronology',
                                           '中年代学（乌图赫加尔约前2119年）；英文维基按短年代学作约前2141—前2050年')),
        'P00008': (None, None, C, C, '', MC), 'P00011': (None, None, C, C, '', MC), 'P00012': (None, None, C, C, '', MC),
        'P00013': (None, None, C, C, '', MC), 'P00017': (None, None, C, C, '', MC), 'P00020': (None, None, C, C, '', MC),
        'P00023': (None, None, C, C, '', MC),
        'P00024': (-1700, -1320, CE, C, DIS, ('Kingdom attested from the Hittite Old Kingdom (c. 1650); conquered by Mursili II c. 1320',
                                             '赫梯古王国时期（约前1650年）已见记载；约前1320年为穆尔西里二世所灭')),
        'P00026': (None, None, C, '', '', ('Ashur-uballit I throws off Mitanni overlordship (c. 1363); falls with Harran (609)',
                                          '亚述-乌巴里特一世摆脱米坦尼宗主（约前1363年）；哈兰陷落（前609年）而亡')),
        'P00027': (None, -553, CE, C, DIS, ('Kingship documented from the 8th century; earlier origins debated. Conquered by Nabonidus c. 553',
                                           '王权自前8世纪有据，更早起源有争议；约前553年为那波尼德所灭')),
        'P00029': (None, None, CE, '', DIS, ('Colchian tribal union from the 13th century (enwiki); Qulha in Urartian records, 8th century',
                                            '科尔基斯部落联盟始于前13世纪（英文维基）；前8世纪乌拉尔图铭文作Qulha')),
        'P00030': (None, None, CE, C, DIS, ('Kingdom documented from the 8th century (Midas); destroyed by the Cimmerians c. 675',
                                           '王国自前8世纪（米达斯）有据；约前675年为辛梅里安人所毁')),
        'P00031': (None, None, CE, '', DIS, ('Heraclid kings semi-legendary (Herodotus); Mermnad kings historical from Gyges c. 680',
                                            '赫拉克勒斯王朝半属传说（希罗多德）；自约前680年巨吉斯起美尔姆纳德王朝为信史')),
        'P00033': (None, None, CE, '', '', ('', '')),
        'P00037': (-1000, None, CE, C, DIS, ('', '')),
        'P00042': (None, None, C, C, DIS, ('Known from the Hebrew Bible; the extent and historicity of a united monarchy are debated',
                                          '见于希伯来圣经；统一王国的规模与历史真实性有争议')),
        'P00056': (None, None, C, C, '', ('Samaria falls 722/720', '撒马利亚于前722/720年陷落')),
        'P00057': (None, None, C, '', '', ('', '')),
        'P00061': (None, None, C, C, DIS, ('End 590–585 (Median conquest) or later', '终于前590—前585年（米底征服）或更晚')),
        'P00069': (None, None, C, C, '', ('First attested 738 (Zabibe)', '首见于前738年（扎比贝）')),
        'P00071': (None, None, C, '', DIS, ('Deioces per Herodotus; a unified Median kingdom before Cyaxares is debated',
                                           '希罗多德所记戴奥凯斯；基亚克萨雷斯以前米底是否统一有争议')),
        'P00082': (None, None, '', '', '', ('', '')),
        'P00083': (-800, None, CE, '', DIS, ('First Sabaean kingdom from the 8th century (Yatha\' Amar Watar in Assyrian records, 715); '
                                             'Kitchen\'s c. 1200 not followed. Annexed by Himyar c. 275',
                                             '萨巴第一王国始于前8世纪（亚述文献前715年载耶塔阿玛尔·瓦塔尔）；不取基钦约前1200年说。约275年并于希木叶尔')),
        'P00085': (None, None, '', '', '', ('', '')),
        'P00104': (None, None, C, '', '', ('', '')),
        'P00106': (None, None, '', '', '', ('Tigranes of Armenia held Syria 83–69; Seleucid kings kept parts of Cilicia and Ptolemais (no gap)',
                                           '前83—前69年亚美尼亚提格兰据叙利亚；塞琉古诸王仍保有奇里乞亚与托勒密城部分地区（不计中断）')),
        'P00109': (None, None, C, '', '', ('', '')),
        'P00111': (None, None, '', '', DIS, ('Attalus III bequeathed the kingdom to Rome (133); Aristonicus (Eumenes III) held part of it until 129',
                                            '阿塔罗斯三世遗赠罗马（前133年）；阿里斯托尼库斯（欧迈尼斯三世）据其部分至前129年')),
        'P00113': (None, None, C, '', '', ('Annexed by Tigranes II (95)', '前95年为提格兰二世吞并')),
        'P00116': (None, None, '', '', '', ('', '')),
        'P00126': (-169, None, C, '', '', ('First attested king Aretas I (169/168)', '首位有据之王阿雷塔斯一世（前169/168年）')),
        'P00131': (50, None, CE, '', '', ('Lords (mry) of Hatra from the 1st century CE; kings (mlk) from the mid-2nd century; destroyed by Shapur I (241)',
                                          '哈特拉领主（mry）始于1世纪；2世纪中叶起称王（mlk）；241年为沙普尔一世所毁')),
        'P00133': (None, None, '', '', '', ('', '')),
        'P00135': (None, None, '', '', '', ('', '')),
    }
    for pid, (s, e, sp, ep, cert, note) in S.items():
        kw = {'start_precision': sp, 'end_precision': ep, 'certainty': cert}
        if s is not None:
            kw['start'] = s
        if e is not None:
            kw['end'] = e
        if note[0]:
            kw['note_en'], kw['note_zh'] = note
        span(pid, **kw)
    clip('P00024', -1320)
    for pid in ('P00103', 'P00112', 'P00130', 'P00137', 'P00028'):   # changed below; verified here
        span(pid)

# ---- D3 client kingdoms ---------------------------------------------------------------------------------------------
if CLIENT_ENDS:
    span('P00112', end=-63, drop_phases=True,
         note_en='Ends with Mithridates VI (63 BCE); Pompey annexed western Pontus. Nominally continued until 62 CE under kings '
                 'appointed by Antony and the emperors (Darius, Polemon I, Pythodoris, Polemon II)',
         note_zh='终于米特里达梯六世（前63年），庞培吞并西部本都。名义上延续至62年，诸王由安东尼与罗马皇帝所立（大流士、波勒蒙一世、皮托多丽丝、波勒蒙二世）')
    drop('P00112', ['R002718'], 'Pharnaces II ruled the Bosporan Kingdom after 63 BCE (G09), not Pontus')
    drop('P00112', ['R002719', 'R002720', 'R002721', 'R002722', 'R002723'], 'appointed by Rome after the end of the polity (V1)')

    span('P00103', end=-36,
         note_en='Ends 36 BCE, when Antony deposed Ariarathes X and appointed Archelaus. Nominally continued until 17 CE (annexed by Tiberius)',
         note_zh='前36年安东尼废阿里阿拉特斯十世、立阿基劳斯而止。名义上延续至17年（提比略吞并）')
    drop('P00103', ['R002594'], 'Archelaus was appointed by Antony (V1)')

    span('P00130', end=17, drop_phases=True,
         note_en='Annexed by Tiberius (17 CE). Nominally restored 38–72 under Antiochus IV, installed, deposed and reinstated by the emperors',
         note_zh='17年为提比略吞并。38—72年名义上复国，安条克四世由罗马皇帝所立、所废、复立')
    drop('P00130', ['R002912'], 'Antiochus IV was installed and removed by the emperors (V1)')

    span('P00104', end=51,
         note_en='Ends 51 CE, when Vologases I of Parthia gave Atropatene to his brother Pacorus. Nominally continued as a Parthian appanage until the Sasanian conquest (226)',
         note_zh='51年帕提亚沃洛吉斯一世以阿特罗帕特尼封其弟帕科鲁斯而止。名义上作为帕提亚封地延续至萨珊征服（226年）')
    drop('P00104', ['R002606'], 'Pacorus was appointed by the Parthian king (V1)')

    span('P00133', end=-63,
         note_en='Ends 63 BCE: Pompey took Jerusalem and made Hyrcanus II high priest and ethnarch without the royal title. Nominally continued '
                 'until 37 BCE (Antigonus II, installed by the Parthians 40–37)',
         note_zh='前63年庞培取耶路撒冷，以许尔堪二世为大祭司兼族长、去王号而止。名义上延续至前37年（安提柯二世，前40—前37年由帕提亚所立）')
    drop('P00133', ['R002926', 'R002927'], 'after the end of the polity; appointed by Rome and Parthia (V1)')

    span('P00029', end=-100, end_precision=C, certainty=DIS, drop_phases=True,
         note_en='Annexed by Mithridates VI of Pontus c. 100 BCE (before 83). Afterwards ruled by Pontic princes (Mithridates, Machares), '
                 'then by Aristarchus, installed by Pompey (65–47); later part of Polemonid Pontus and the Roman Empire',
         note_zh='约前100年（前83年以前）并于本都米特里达梯六世。其后由本都王子（米特里达梯、马卡瑞斯）统治，继由庞培所立阿里斯塔库斯（前65—前47年）；后属波勒蒙本都与罗马')
    drop('P00029', ['R000372', 'R000373', 'R000374'], 'Pontic viceroys and a Roman appointee after the end of the polity (V1)')

    span('P00023', end=-1330, end_precision=C, certainty=DIS,
         note_en='Ends c. 1330, when Suppiluliuma I installed Shattiwaza as a Hittite vassal (treaty). Nominally continued as Hanigalbat until the Assyrian annexation (c. 1260)',
         note_zh='约前1330年苏庇路里乌玛一世立沙提瓦扎为赫梯附庸（有条约）而止。名义上以哈尼加尔巴特之名延续至亚述吞并（约前1260年）')
    drop('P00023', ['R000326', 'R000327', 'R000328', 'R000329'], 'Hittite vassal kings after the end of the polity (V1)')

if HEROD_REMOVE:
    d.remove_polity('P00140', source=W,
                    reason_en='client king appointed by the Roman Senate (40 BCE); his heirs\' shares assigned and removed by Augustus (I2, V1)',
                    reason_zh='罗马元老院所立之附庸王（前40年）；其子嗣封地由奥古斯都分配与废除（I2、V1）')

# ---- D5 Himyar -------------------------------------------------------------------------------------------------------
if HIMYAR_525:
    span('P00135', end=525,
         note_en='Conquered by Aksum (525). Followed by Aksumite viceroys, Abraha\'s kingdom (c. 535–c. 572) and Persian-backed rulers',
         note_zh='525年为阿克苏姆所灭。其后为阿克苏姆总督、阿布拉哈王国（约535—约572年）及波斯扶植之统治者')
    ab = new_polity('P00135', fields={'name_en': 'Kingdom of Himyar', 'name_zh': '希木叶尔王国', 'qualifier_en': 'Abraha',
                                      'qualifier_zh': '阿布拉哈', 'present_day_codes': 'YEM', 'founder_en': 'Abraha',
                                      'founder_zh': '阿布拉哈'},
                    start=535, end=572, sp=C, ep=C, cert=DIS, phase_en="Abraha's kingdom", phase_zh='阿布拉哈王国',
                    note_en='Abraha, an Aksumite general, deposed the viceroy Sumyafa Ashwa and ruled Himyar as king, withholding tribute '
                            'from Aksum; his sons were overthrown by Persian-backed forces (570–575)',
                    note_zh='阿克苏姆将领阿布拉哈废总督苏米亚法·阿什瓦，以王号统治希木叶尔并停贡阿克苏姆；其子为波斯扶植之军推翻（570—575年）',
                    reason='Aksumite general who took the Himyarite throne and ruled independently (I1; external house, R2)')
    d.move_rulers(['R002943', 'R002944', 'R002945'], ab, source=W, reason="Abraha's kingdom is its own polity (D5)")
    d.set_ruler('R002941', end=525, source=W, reason='Dhu Nuwas died in the Aksumite conquest (525)')
    drop('P00135', ['R002942'], 'Aksumite viceroy (V1)')
    drop('P00135', ['R002946'], 'Persian-backed ruler after Abraha\'s kingdom (V1)')
    d.add_relation('P00135', ab, 'succeeded_by', source=W, note_en='after a decade of Aksumite viceroys (525–535)',
                   note_zh='其间十年为阿克苏姆总督（525—535年）')

# ---- D6 Moab and Ammon -----------------------------------------------------------------------------------------------
if TRANSJORDAN_582:
    nt = ('Ended by Nebuchadnezzar II\'s campaign (582, Josephus) and made a Babylonian province; enwiki infobox gives a later end',
          '尼布甲尼撒二世征讨（前582年，约瑟夫斯）后成为巴比伦行省而止；英文维基信息框作更晚')
    span('P00028', end=-582, start_precision=CE, end_precision=C, certainty=DIS, note_en=nt[0], note_zh=nt[1])
    span('P00037', end=-582, end_precision=C, certainty=DIS, note_en=nt[0], note_zh=nt[1], drop_phases=True)

# ---- D7 Iberia -------------------------------------------------------------------------------------------------------
if IBERIA_580:
    span('P00109', end=580, note_en='Monarchy abolished by Hormizd IV after Bakur III\'s death (580); Sasanian marzbans followed',
         note_zh='巴库尔三世死后霍尔木兹四世废除王政（580年），改由萨珊总督统治')
    d.set_ruler('R002701', end=534, source=W, reason='Dachi reigned 522–534')
    kings('P00109', [('Bakur II', '巴库尔二世', 534, 547), ('Pharasmanes V', '法拉斯曼内斯五世', 547, 561),
                     ('Pharasmanes VI', '法拉斯曼内斯六世', 561, 570, C, ('end of reign unknown', '在位终年不详')),
                     ('Bakur III', '巴库尔三世', 570, 580, C, ('start of reign unknown', '在位始年不详'))])

# ---- D8 Armenia ------------------------------------------------------------------------------------------------------
if ARMENIA:
    span('P00137', start=-189, end=1, end_precision=C, certainty=DIS,
         note_en='Artaxias I declares himself king after Magnesia (189). After Tigranes IV (d. c. 1 CE) Rome and Parthia installed kings of '
                 'their choice; nominally the Artaxiad line continued until Erato\'s deposition (12 CE)',
         note_zh='马格尼西亚之战后阿尔塔什斯一世称王（前189年）。提格兰四世（约1年卒）后罗马与帕提亚各立其君；名义上阿尔塔什斯王系延续至埃拉托被废（12年）')
    d.set_polity('P00137', name_en='Kingdom of Armenia', name_zh='亚美尼亚王国', qualifier_en='Artaxiad', qualifier_zh='阿尔塔什斯王朝',
                 founder_en='Artaxias I', founder_zh='阿尔塔什斯一世', source=W)
    d.add_name('P00137', 'historiographic', 'Armenian Empire', '亚美尼亚帝国', start=-83, end=-69, source=W,
               note_en='Tigranes the Great\'s empire', note_zh='提格兰大帝之帝国')
    d.add_name('P00137', 'alternative', 'Greater Armenia', '大亚美尼亚', source=W)
    rename_phase('P00137', 'Artaxiad kingdom', '阿尔塔什斯王朝')
    d.set_ruler('R002947', start=-95, end=-55, source=W, reason='Tigranes II reigned 95–55 BCE')
    kings('P00137', [('Artaxias I', '阿尔塔什斯一世', -189, -160), ('Artavasdes I', '阿尔塔瓦兹德一世', -160, -115),
                     ('Tigranes I', '提格兰一世', -115, -95), ('Artavasdes II', '阿尔塔瓦兹德二世', -55, -34),
                     ('Artaxias II', '阿尔塔什斯二世', -33, -20), ('Tigranes III', '提格兰三世', -20, -8),
                     ('Tigranes IV', '提格兰四世', -8, 1, C, ('with Erato; interrupted by Artavasdes III (c. 5–2 BCE)', '与埃拉托共治；其间阿尔塔瓦兹德三世在位（约前5—前2年）')),
                     ('Erato', '埃拉托', -8, 1, C, ('queen, co-ruler with Tigranes IV', '女王，与提格兰四世共治')),
                     ('Artavasdes III', '阿尔塔瓦兹德三世', -5, -2, C, ('installed by Augustus, expelled', '奥古斯都所立，后被逐'))])
    oro = new_polity('P00113', fields={'name_en': 'Kingdom of Armenia', 'name_zh': '亚美尼亚王国', 'qualifier_en': 'Orontid',
                                       'qualifier_zh': '耶鲁安德王朝', 'founder_en': 'Orontes III', 'founder_zh': '奥龙特斯三世'},
                     start=-321, end=-200, sp=C, ep=C, phase_en='Orontid kingdom', phase_zh='耶鲁安德王朝',
                     note_en='The Orontid satraps became kings after Alexander (c. 321); Seleucid suzerainty from 212; Antiochus III annexed Armenia (200)',
                     note_zh='亚历山大之后耶鲁安德王朝总督称王（约前321年）；前212年起奉塞琉古为宗主；前200年安条克三世吞并',
                     reason='missing polity: Orontid Kingdom of Armenia (enwiki: Orontid dynasty, 321–200 BCE)')
    kings(oro, [('Orontes III', '奥龙特斯三世', -321, -260, C), ('Arsames I', '阿尔沙梅斯一世', -260, -228, C),
                ('Xerxes', '薛西斯', -228, -212, C), ('Orontes IV', '奥龙特斯四世', -212, -200, C)])
    d.add_relation(oro, 'P00137', 'succeeded_by', start=-200, source=W, note_en='after Seleucid rule 200–189', note_zh='其间塞琉古统治（前200—前189年）')
    d.add_lineage('Armenia', '亚美尼亚', [oro, 'P00137', 'P00359', 'P01071', 'P01310'], source=W,
                  note_en='Kingdoms and republics of Armenia; gaps are periods of foreign rule (Seleucid, Roman/Parthian appointees, '
                          'Arsacid Armenia 52–428 to be added in G04 B2, Arab, Byzantine, Mongol, Ottoman, Persian, Russian and Soviet rule). '
                          'Cilician Armenia lay outside the core territory',
                  note_zh='亚美尼亚诸王国与共和国；其间为外族统治（塞琉古、罗马/帕提亚所立之君、阿尔沙克王朝亚美尼亚52—428年将于G04 B2补入、阿拉伯、拜占庭、蒙古、奥斯曼、波斯、俄国与苏联）。奇里乞亚亚美尼亚不在核心地域')

# ---- D9 Bithynia -----------------------------------------------------------------------------------------------------
if BITHYNIA:
    bi = new_polity('P00111', fields={'name_en': 'Kingdom of Bithynia', 'name_zh': '比提尼亚王国', 'founder_en': 'Zipoetes I',
                                      'founder_zh': '齐波伊特斯一世'},
                    start=-297, end=-74, phase_en='Bithynian kingdom', phase_zh='比提尼亚王国',
                    note_en='Zipoetes I takes the royal title (297); Nicomedes IV bequeathed the kingdom to Rome (74)',
                    note_zh='齐波伊特斯一世称王（前297年）；尼科美德四世遗赠罗马（前74年）',
                    reason='missing polity: Kingdom of Bithynia (enwiki), 297–74 BCE')
    kings(bi, [('Zipoetes I', '齐波伊特斯一世', -297, -278, '', ('dynast from c. 326, king from 297', '约前326年起为统治者，前297年称王')),
               ('Nicomedes I', '尼科美德一世', -278, -255), ('Ziaelas', '齐埃拉斯', -254, -228),
               ('Prusias I', '普鲁西亚斯一世', -228, -182), ('Prusias II', '普鲁西亚斯二世', -182, -149),
               ('Nicomedes II', '尼科美德二世', -149, -127), ('Nicomedes III', '尼科美德三世', -127, -94),
               ('Nicomedes IV', '尼科美德四世', -94, -89), ('Nicomedes IV', '尼科美德四世', -84, -74, '', ('restored by Sulla', '苏拉助其复位'))])
    d.add_gap(bi, last_year=-89, resume_year=-84, source=W, reason_en='Pontic occupation (Mithridates VI) 88–85 BCE',
              note_en='Nicomedes IV restored after the Treaty of Dardanos (85); same king and title (§3.3)',
              note_zh='《达尔达诺斯和约》（前85年）后尼科美德四世复位；同一君主与称号（§3.3）')

# ---- D10 tiers, codes, Cappadocia gap -----------------------------------------------------------------------------------
if TIERS_CODES:
    d.set_polity('P00042', evidence_tier='B', present_day_codes='ISR;PSE', source=W)
    d.set_polity('P00071', evidence_tier='B', source=W)
    d.set_polity('P00056', present_day_codes='PSE;ISR', source=W)
    d.set_polity('P00057', present_day_codes='ISR;PSE', source=W)
    d.add_gap('P00103', last_year=-322, resume_year=-301, source=W,
              reason_en='Perdiccas conquered Cappadocia and executed Ariarathes I (322); Eumenes ruled it as satrap',
              note_en='Ariarathes II recovered his father\'s kingdom c. 301 (same house and title, gap under 25 years: §3.3)',
              note_zh='约前301年阿里阿拉特斯二世收复父国（同一王室与称号，中断不足25年：§3.3）')
    d.set_span('P00103', 2, start_precision=C, source=W)

d.save()
