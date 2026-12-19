"""S552 - F + W: Burmese restored-polity labels, the Not included list (removed polities by region, Chinese names).

Xuhui's items of 2026-12-18 (report notes/sessions/2026-12-18-S552-F-W-names-site.md):
 1. Labels (standards §8 label rules 5 and 4, and the family of restored polities, which all read "X (Restored)" /
    "X（复国）": Parma, Burundi, Poland ...): P01607 "Restored Hanthawaddy Kingdom" / 复兴勃固王朝 ->
    "Hanthawaddy Kingdom (Restored)" / 勃固王朝（复国）; P01608 "Restored Toungoo dynasty" / 复兴东吁王朝 ->
    "Toungoo dynasty (Restored)" / 东吁王朝（复国） (D1 a; --toungoo=nyaungyan gives D1 b, "Nyaungyan dynasty" / 良渊王朝).
    The old English forms stay as historiographic names; the notes that named them follow. D2 a: the bare qualifier
    "restored" written "Restored" as in the other restored polities (four rows).
 5. Not included: the 26 polities removed on review were listed apart, with no region, years or Chinese name. Each is now
    recorded in exclusions.csv by the test it fails (12 new rows), or found already listed in a regional row (13), or is a
    phase of an included polity (the Golden Ambrosian Republic, Milan); its retired ID points there (schema v1.35), so old
    links still land. Then the Chinese (and some English) names of the list: a full read of all 1,586 names, 302 rows
    changed (notes/review/s552/exclusion_names.csv): standards §8 rules 2, 2c (X据Y, Z（X）, X治下的Y, 宗主权下的Y; year
    ranges that repeat the row's years dropped in both languages), 3 (hyphens in compounds), 4 (one referent, one name),
    and meaning (the Chinese says what the English says).
Run from the repo root:  python changes/S552_names_not_included.py [--dry] [--toungoo=nyaungyan]
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S552'
DRY = '--dry' in sys.argv
NYAUNGYAN = '--toungoo=nyaungyan' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
d = Data('.', session=SES)

# ------------------------------------------------------------------ 1. labels
d.set_polity('P01607', name_en='Hanthawaddy Kingdom', name_zh='勃固王朝', qualifier_en='Restored', qualifier_zh='复国',
             source='enwiki')
d.add_name('P01607', 'historiographic', 'Restored Hanthawaddy Kingdom', '复兴的勃固王国', source='enwiki',
           note_en='The usual English name of the revived kingdom (English Wikipedia title)', note_zh='复兴王国的英文通称（英文维基条目名）')
if NYAUNGYAN:
    d.set_polity('P01608', name_en='Nyaungyan dynasty', name_zh='良渊王朝', source='enwiki')
    d.set_name('P01608', 'historiographic', 'Nyaungyan dynasty', '良渊王朝', start='1599', end='1752', source='enwiki',
               reason='now the label; kept as the name of the house', note_en='The name of the house that restored the kingdom',
               note_zh='复国王室之名')
    T_LABEL_EN, T_LABEL_ZH = 'Nyaungyan dynasty', '良渊王朝'
else:
    d.set_polity('P01608', name_en='Toungoo dynasty', name_zh='东吁王朝', qualifier_en='Restored', qualifier_zh='复国',
                 source='enwiki')
    T_LABEL_EN, T_LABEL_ZH = 'Toungoo dynasty (Restored)', '东吁王朝（复国）'
d.add_name('P01608', 'historiographic', 'Restored Toungoo dynasty', '复兴的东吁王朝', start='1599', end='1752', source='enwiki',
           note_en='The usual English name of the period (also "Nyaungyan Restoration")', note_zh='这一时期的英文通称（亦称“良渊复国”）')
for pid in ('P01402', 'P01411', 'P01413', 'P01478'):           # D2 a: one form for the family
    d.set_polity(pid, qualifier_en='Restored', source='enwiki')

R1 = 'S552 (Xuhui #1): the restored Burmese kingdoms named as their labels'
d.set_text('data/events.csv', ('E01287',), 'note', zh=d.t['events'][[e['event_id'] for e in d.t['events']].index('E01287')]['note_zh']
           .replace('英文维基“复兴勃固王朝”', '英文维基“复兴的勃固王国”'), reason=R1)
d.set_text('data/events.csv', ('E01309',), 'note',
           en=next(e for e in d.t['events'] if e['event_id'] == 'E01309')['note_en'].replace('the Restored Toungoo armies', 'the Toungoo armies'),
           zh=next(e for e in d.t['events'] if e['event_id'] == 'E01309')['note_zh'].replace('复兴东吁军', '东吁军'), reason=R1)
ph = next(p for p in d.t['phases'] if p['phase_id'] == 'P00887-04')
d.set_text('data/phases.csv', ('P00887-04',), 'note', en=ph['note_en'].replace('the Restored Hanthawaddy kingdom', 'the restored Hanthawaddy kingdom'),
           zh=ph['note_zh'].replace('灭复兴勃固王朝', '灭复国的勃固王朝'), reason=R1)
rel = next(r for r in d.t['relations'] if (r['from_id'], r['to_id'], r['type']) == ('P01611', 'P01608', 'split_from'))
d.set_text('data/relations.csv', ('P01611', 'P01608', 'split_from', rel['start']), 'note',
           en=rel['note_en'].replace('the Restored Toungoo governor', 'the Toungoo governor'),
           zh=rel['note_zh'].replace('反抗复兴东吁总督', '反抗东吁总督'), reason=R1)
SP = {('P00746', '1'): (('Britannica, the Restored Toungoo dynasty is a new polity', f'Britannica; the restored kingdom is a new polity, {T_LABEL_EN}'),
                        ('复兴东吁王朝为新政权', f'复国后的王朝另列为新政权：{T_LABEL_ZH}')),
      ('P00887', '1'): (('the Restored Hanthawaddy kingdom', 'the restored Hanthawaddy kingdom'), ('为抵抗复兴勃固王朝', '为抵抗复国的勃固王朝')),
      ('P01608', '1'): (('the Restored Hanthawaddy army', 'the Hanthawaddy army'), ('复兴勃固王朝军攻取阿瓦', '勃固军攻取阿瓦')),
      ('P01611', '1'): (('the governor of the Restored Toungoo kings', 'the governor of the Toungoo kings'), ('复兴东吁诸王的总督', '东吁诸王的总督'))}
for (pid, no), ((a, b), (za, zb)) in SP.items():
    s = next(r for r in d.t['spans'] if (r['polity_id'], r['span_no']) == (pid, no))
    assert a in s['note_en'] and za in s['note_zh'], (pid, a, za)
    d.set_text('data/spans.csv', (pid, no), 'note', en=s['note_en'].replace(a, b), zh=s['note_zh'].replace(za, zb), reason=R1)

# ------------------------------------------------------------------ 5a. the polities removed on review
F = '原为独立条目。'
NEW = [  # retired ID, name en, name zh, start, end, start/end precision, region, outcome, related, source, reason en, reason zh
 ('P00252', 'Western Liang', '西梁', 555, 587, '', '', 'reg.east_asia', 'i2_t3', 'P00239', 'enwiki',
  'Set up by Western Wei for Xiao Cha after the fall of Jiangling (555) and held by Northern Zhou and Sui, which kept a garrison at Jiangling; Sui abolished it (587). Formerly an entry of its own.',
  '西魏攻陷江陵后为萧詧所立（555年），先后受北周与隋控制，二者均在江陵驻军；587年为隋所废。' + F),
 ('P00331', 'Tahirid governors of Khurasan', '呼罗珊的塔希尔家族总督', 821, 873, '', '', 'reg.west_asia', 'i1', 'P00313', 'iranica_taherids',
  "Hereditary governors of Khurasan for the Abbasid caliphs: Abdallah ibn Tahir governed Syria and Egypt for al-Ma'mun (825–828) before Khurasan, the house held the police of Baghdad for the caliphs, and Khurasan's revenue went to Baghdad. Formerly an entry of its own.",
  '阿拔斯哈里发治下的呼罗珊世袭总督：阿卜杜拉·本·塔希尔赴呼罗珊前曾为马蒙治理叙利亚与埃及（825—828年），家族为哈里发掌管巴格达警务，呼罗珊的税收解送巴格达。' + F),
 ('P00418', 'The "Yapese Empire" (the sawei)', '“雅浦帝国”（萨威制度）', 950, 1400, 'circa', 'circa', 'reg.micronesia', 'non_polity', '', 'enwiki',
  'The sawei was a ritual tie of tribute and exchange between the chiefdom of Gagil and the outer islands, not a government; Yap itself was divided among the paramount villages of Gagil, Tamil and Rull. The founder Yangolap is legendary, and the years 950–1400 once given for it have no basis. Formerly an entry of its own.',
  '萨威制度是加吉尔酋邦与外岛之间的仪式性朝贡与交换关系，而非政府；雅浦本岛分属加吉尔、塔米尔与鲁尔诸最高村落。创立者杨格拉普属传说人物，曾经给出的950—1400年并无依据。' + F),
 ('P00474', 'Kingdom of Nri', '恩里王国', 1043, 1911, 'circa', '', 'reg.west_africa', 'non_polity', '', 'britannica',
  'The eze Nri held ritual, not political, authority: towns acknowledged him by ritual oath, not by force, and he had no army and no government over them (Britannica: "religious but not political power"); read as sacred chiefs and ritual networks are read elsewhere. Formerly an entry of its own.',
  '埃泽·恩里拥有的是仪式权威而非政治权威：诸镇以仪式誓约而非武力奉其为主，他既无军队，也不治理这些城镇（《大英百科全书》：“宗教而非政治的权力”）；与其他地区的神圣首领和仪式网络同样看待。' + F),
 ('P00481', 'Principality of Pereyaslavl', '佩列亚斯拉夫公国', 1054, 1239, '', '', 'reg.east_europe', 'i5_v1', 'P00358', 'enwiki',
  'Pereyaslavl had no line of its own: the Kievan grand prince assigned it (from 1113 the seat of the heir to Kiev), and from 1155 it was an appanage of the Suzdal princes. Formerly an entry of its own.',
  '佩列亚斯拉夫没有自己的世系：由基辅大公分封（1113年起为基辅储君的封地），1155年起成为苏兹达尔诸王公的分封领。' + F),
 ('P00909', 'Gozitan Nation', '戈佐国', 1798, 1801, '', '', 'reg.south_europe', 'i1', 'P00878', 'enwiki',
  'Gozo under Saverio Cassar was a district of the Maltese rising against the French: the Maltese Congress made Cassar governor of its provisional government for Gozo, which acted in the name of Ferdinand III of Sicily; no state was proclaimed and it held no foreign relations of its own. Formerly an entry of its own.',
  '萨韦里奥·卡萨尔治下的戈佐是马耳他反法起义的一个地区：马耳他议会任命卡萨尔为临时政府的戈佐总督，以西西里国王斐迪南三世的名义行事；未宣布建国，也没有自己的对外关系。' + F),
 ('P00910', 'Helvetic Republic', '海尔维第共和国', 1798, 1803, '', '', 'reg.central_europe', 'i2_t3', 'P00904', 'enwiki',
  'Its constitution was imposed by France after the invasion of 1798, its governments were changed by French-backed coups (1800–1802), and it collapsed when the French troops left (1802). Formerly an entry of its own.',
  '1798年法国入侵后强加宪法，政府由法国支持的政变更替（1800—1802年），法军撤离后即告崩溃（1802年）。' + F),
 ('P00916', 'Rhodanic Republic (Valais)', '罗讷共和国（瓦莱）', 1802, 1810, '', '', 'reg.central_europe', 'i2_t3', 'P00904', 'enwiki',
  'Detached from the Helvetic Republic by Napoleon to secure the Simplon road and kept under a French resident; annexed to France at his will (1810). Formerly an entry of its own.',
  '拿破仑为控制辛普朗山口道路将其从海尔维第共和国分出，由法国驻扎官监管；1810年依其意志并入法国。' + F),
 ('P00925', 'Kingdom of Holland', '荷兰王国', 1806, 1810, '', '', 'reg.west_europe', 'i2_t3', 'P00920', 'enwiki',
  'Napoleon made his brother Louis king (1806) and annexed the kingdom when Louis resisted his orders (1810). Formerly an entry of its own.',
  '拿破仑立其弟路易为王（1806年），路易抗命后即将王国并入法国（1810年）。' + F),
 ('P00934', 'Duchy of Warsaw', '华沙公国', 1807, 1815, '', '', 'reg.central_europe', 'i2_t3', 'P00920', 'enwiki',
  'Created by Napoleon at Tilsit (1807), with a constitution he granted and the King of Saxony, his choice, as duke; a French resident sat at Warsaw. Formerly an entry of its own.',
  '拿破仑依《蒂尔西特和约》所建（1807年），宪法由他颁授，并选定萨克森国王为公爵；华沙设有法国驻扎官。' + F),
 ('P01005', 'Republic of Zoutpansberg', '佐特潘斯贝格共和国', 1849, 1864, '', '', 'reg.south_africa', 'i1', 'P01010', 'worldstatesmen',
  'The Zoutpansberg Boers sat in the Volksraad of the United League under commandants-general it appointed (Hendrik Potgieter from 1851, his son from 1853, Stephanus Schoeman from 1855) and joined it under the Sand River Convention (1852); no Volksraad of their own is recorded, so the district was part of the South African Republic. Formerly an entry of its own.',
  '佐特潘斯贝格的布尔人列席联合同盟的人民议会，由其任命的总司令统辖（1851年起为亨德里克·波特希特，1853年起为其子，1855年起为斯特凡努斯·斯库曼），并依《沙河协定》（1852年）加入；未见其自有的人民议会，因此该区属于南非共和国。' + F),
 ('P01023', 'Second Mexican Empire', '墨西哥第二帝国', 1863, 1867, '', '', 'reg.central_america', 'i2_t3', 'P01008', 'enwiki',
  'Maximilian of Habsburg was installed through an Assembly of Notables convened under French occupation; the empire depended on French troops and money (Convention of Miramar) and collapsed when they left. Formerly an entry of its own.',
  '法国占领下召集的显贵会议拥立哈布斯堡家族的马克西米利安；帝国依赖法国的军队与资金（《米拉马尔协定》），法军撤离后即告崩溃。' + F),
]
POINT = {}
for rid, en, zh, s, e, sp, ep, reg, out, rel_, src, ren, rzh in NEW:
    kw = {k: v for k, v in (('start_precision', sp), ('end_precision', ep), ('related_polity_id', rel_)) if v}
    POINT[rid] = d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=reg, outcome=out, reason_en=ren, reason_zh=rzh,
                                 source=src, **kw)
POINT.update({'P00140': 'X0598', 'P00295': 'X0471', 'P00814': 'X0374', 'P00908': 'X1024', 'P00913': 'X1024', 'P01425': 'X1024',
              'P00912': 'X1025', 'P00935': 'X1144', 'P00668': 'X1124', 'P00538': 'X1101', 'P00427': 'X1406', 'P00984': 'X1572',
              'P01060': 'X0554', 'P01423': 'P00685'})
for rid, to in sorted(POINT.items()):
    d.set_retired(rid, replaced_by=to, reason='S552 (Xuhui #5): the removed polity is listed in its region in Not included'
                  if to.startswith('X') else 'S552 (Xuhui #5): a phase of the Duchy of Milan (the Ambrosian Republic, 1447–1450)', source='enwiki')

# ------------------------------------------------------------------ 5b. exclusion names (full read)
FIX = json.load(open(os.path.join(HERE, 'S552_exclusion_names.json'), encoding='utf-8'))   # id -> [name_en or null, name_zh or null]
n = 0
for k, (en, zh) in sorted(FIX.items()):
    x = d.exclusion('X' + k)
    f = {}
    if en and en != x['name_en']: f['name_en'] = en
    if zh and zh != x['name_zh']: f['name_zh'] = zh
    if f:
        d.set_exclusion('X' + k, source=x['source'].split(';')[0], reason='S552 (Xuhui #5): name read in full (standards §8 rules 2, 2c, 3, 4)', **f)
        n += 1
print(f'exclusion names changed: {n}; new exclusion rows: {len(NEW)}; retired IDs pointed: {len(POINT)}')
if not DRY:
    d.save()
