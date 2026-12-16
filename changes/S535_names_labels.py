"""S535 - names (S534 D3 a) and Chinese labels (S534 D4 a); standards v1.80, schema v1.32.

D3 a - a new name type `native` (schema v1.32): an official name written in one of the polity's own languages. It is
  listed on the polity's Names tab with its language in the note, never shown as the name of a year (Query by Year
  shows the `official` and `conventional` rows only). Every `official` row is now an English name with its Chinese:
  where only a foreign style was stored (Reino de Portugal e dos Algarves, Respublica Ragusina, Zuid-Afrikaansche
  Republiek, Jamhuri ya Kenya ...), an English official row with the same years is added beside the `native` row. Bare
  endonyms without a formal style (Qart-hadasht, Parsa, Dotawo, Kty) and rows without years become `native` only: the
  display label already names the polity in English. A language or year bracket leaves `name_zh` (坦桑尼亚联合共和国
  （斯瓦希里语） -> 坦桑尼亚联合共和国; 卢旺达共和国（1962—2003年称号） -> 卢旺达共和国). Regnum Noricum, the Roman name of a
  Celtic kingdom, is not the kingdom's own: `alternative`. Classified by hand from the 66 S534 candidates; the rows
  whose name is already English (French Republic, Republic of Haiti, Dominican Republic ...) stay as they are.
D4 a - a Chinese label says what the English label says, with no explanatory bracket (51 polities):
  J  the shogunates as the other Japan rows: Japan (Kamakura / Muromachi / Edo Shogunate) / 日本（镰仓幕府） etc.
     (English label changed; the Chinese stays); the old English labels kept as alternative names.
  E  Egypt as the English: 埃及古王国, 埃及第十四王朝, 埃及第七—八王朝 ...
  V, M  the state's name dropped from the bracket (李朝, 诃黎王朝); 大越, 摩揭陀 ... already stored in polity_names
     (Kingdom of Magadha added for the Nanda Empire); Pithipatis of Magadha -> 摩揭陀毗提帕提.
  A  the bracket content to polity_names where not stored already; South African Republic -> 德兰士瓦共和国 (南非共和国
     is the present-day state's label; zh-wiki 川斯瓦共和国, mainland form as the stored 德兰士瓦), Karamanli Tripolitania
     -> 卡拉曼利王朝 and Kīngitanga -> 毛利国王运动 (the zh-wiki titles of their articles).
  The notes and reasons that name these polities by their old Chinese labels are updated (8 cells).
Run from the repo root:  python changes/S535_names_labels.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S535'
DRY = '--dry' in sys.argv
d = Data('.', session=SES)
N = d.t['polity_names']


def row(pid, typ, en, start=''):
    hits = [r for r in N if (r['polity_id'], r['name_type'], r['name_en'], r['start']) == (pid, typ, en, str(start))]
    assert len(hits) == 1, (pid, typ, en, start, len(hits))
    return hits[0]


def set_type(pid, typ, en, start, new_type, *, source, reason, **fields):
    """Change a polity_names row's type (set_name cannot: the type is part of its key) and other columns, logged."""
    r = row(pid, typ, en, start)
    ch = [f'name_type {typ} -> {new_type}'] if new_type != typ else []
    r['name_type'] = new_type
    for k, v in fields.items():
        assert k in r and k != 'polity_id', k
        if r[k] != v:
            ch.append(f'{k} {r[k] or "∅"} -> {v or "∅"}'); r[k] = v
    d._touch('polity_names')
    d._note('set_name', pid, f'{typ} {en} / {r["name_zh"]}: ' + '; '.join(ch) + f'. {reason}', source)


def native(pid, en, start, zh, note=None, *, official=None):
    """Make the stored official row (pid, en, start) a `native` row with Chinese `zh` (bracket dropped) and, if given,
    the note (note_en, note_zh); `official`: (name_en, name_zh, note_en, note_zh) of an English official row to add with
    the same years (the old note goes to it when its note is None)."""
    r = row(pid, 'official', en, start)
    old_en, old_zh = r['note_en'], r['note_zh']
    f = {'name_type': 'native', 'name_zh': zh}
    if note:
        f['note_en'], f['note_zh'] = note
    f.pop('name_type')
    set_type(pid, 'official', en, start, 'native', source=r['source'],
             reason='official name in the polity\'s own language: native name type (S534 D3 a)', **f)
    if official:
        oen, ozh, nen, nzh = official
        d.add_name(pid, 'official', oen, ozh, start=r['start'], end=r['end'], source=r['source'],
                   note_en=nen if nen is not None else old_en, note_zh=nzh if nzh is not None else old_zh)


cnt = {'native': 0, 'official_added': 0, 'bracket': 0, 'other': 0}

# ---------------------------------------------------------------- D3: endonyms and rows without years (native only)
for pid, en, st, zh in [('P00064', 'Qart-ḥadašt', -814, '卡特-哈达什特'), ('P00085', 'Parsa', -550, '帕尔萨'),
                        ('P00283', 'Dotawo', 1186, '多塔沃'), ('P01878', 'Kty', '', '基提'),
                        ('P00517', 'Respublica Senensis', '', '锡耶纳共和国')]:
    native(pid, en, st, zh); cnt['native'] += 1
native('P00500', 'Principatus Antiochenus', '', '安条克公国'); cnt['native'] += 1
native('P01343', 'Jamhuuriyadda Federaalka Soomaaliya', 2012, '索马里联邦共和国'); cnt['native'] += 1   # English row stored

# ---------------------------------------------------------------- D3: formal styles, with an English official row
LATIN = ('The Latin name', '拉丁语名称')
STYLES = [
    # pid, stored name, start, zh, native note (None = keep), official (en, zh, note_en | None = old note, note_zh)
    ('P00509', 'Respublica Florentina', 1125, '佛罗伦萨共和国', ('The commune\'s Latin name', '公社的拉丁语名称'),
     ('Republic of Florence', '佛罗伦萨共和国', 'Respublica Florentina; the Florentine Republic', '拉丁语作Respublica Florentina')),
    ('P00528', 'Reino de Portugal e dos Algarves', 1249, '葡萄牙及阿尔加维王国', ('The Portuguese style', '葡萄牙语称号'),
     ('Kingdom of Portugal and the Algarves', '葡萄牙及阿尔加维王国', None, None)),
    ('P00528', 'Reino de Portugal e dos Algarves', 1822, '葡萄牙及阿尔加维王国', ('The Portuguese style', '葡萄牙语称号'),
     ('Kingdom of Portugal and the Algarves', '葡萄牙及阿尔加维王国', None, None)),
    ('P00539', 'Corona de Aragón', 1162, '阿拉贡王冠', None,
     ('Crown of Aragon', '阿拉贡联合王国', 'Spanish Corona de Aragón, Catalan Corona d\'Aragó',
      '西班牙语作Corona de Aragón，加泰罗尼亚语作Corona d\'Aragó')),
    ('P00551', 'Respublica Anconitana', 1443, '安科纳共和国', ('The Latin name', '拉丁语名称'),
     ('Republic of Ancona', '安科纳共和国', None, None)),
    ('P00605', 'Regne de Mallorca', 1276, '马略卡王国', None, ('Kingdom of Majorca', '马略卡王国', 'Catalan Regne de Mallorca, Latin Regnum Maioricarum', '加泰罗尼亚语作Regne de Mallorca，拉丁语作Regnum Maioricarum')),
    ('P00605', 'Regne de Mallorca', 1295, '马略卡王国', None, ('Kingdom of Majorca', '马略卡王国', 'Catalan Regne de Mallorca, Latin Regnum Maioricarum', '加泰罗尼亚语作Regne de Mallorca，拉丁语作Regnum Maioricarum')),
    ('P00660', 'Respublica Ragusina', 1385, '拉古萨共和国', None, ('Republic of Ragusa', '拉古萨共和国', 'Latin Respublica Ragusina, first recorded in 1385; Communitas Ragusina before', '拉丁语作Respublica Ragusina，1385年始见；此前称拉古萨公社')),
    ('P01010', 'Zuid-Afrikaansche Republiek', 1853, '南非共和国', ('The Dutch official name', '荷兰语正式名称'),
     ('South African Republic', '南非共和国', None, None)),
    ('P01010', 'Zuid-Afrikaansche Republiek', 1884, '南非共和国', ('The Dutch official name', '荷兰语正式名称'),
     ('South African Republic', '南非共和国', None, None)),
    ('P01013', 'Oranje-Vrijstaat', 1854, '奥兰治自由邦', ('The Dutch official name', '荷兰语正式名称'),
     ('Orange Free State', '奥兰治自由邦', None, None)),
    ('P01162', 'Repubblica Somala', 1960, '索马里共和国', None, ('Somali Republic', '索马里共和国', '', '')),
    ('P01164', 'Repoblika Malagasy', 1960, '马尔加什共和国', None, ('Malagasy Republic', '马尔加什共和国', '', '')),
    ('P01185', 'Ingoma y\'Uburundi', 1962, '布隆迪王国', None, ('Kingdom of Burundi', '布隆迪王国',
     'Also the name of another polity in this database: Kingdom of Burundi', '本库亦有他政权以此为名：布隆迪王国')),
    ('P01192', 'Repubulika y\'u Rwanda', 1962, '卢旺达共和国', None,
     ('Republic of Rwanda', '卢旺达共和国', 'From the constitution of 2003 (République du Rwanda)', '2003年宪法起（République du Rwanda）')),
    ('P01200', 'Jamhuri ya Kenya', 1964, '肯尼亚共和国', None, ('Republic of Kenya', '肯尼亚共和国', '', '')),
    ('P01202', 'Jamhuri ya Muungano wa Tanzania', 1964, '坦桑尼亚联合共和国', None,
     ('United Republic of Tanzania', '坦桑尼亚联合共和国', 'From 29 October 1964', '1964年10月29日起')),
    ('P01213', 'Repuburika y\'Uburundi', 1966, '布隆迪共和国', None, ('Republic of Burundi', '布隆迪共和国', '', '')),
    ('P01224', 'Jamhuuriyadda Dimoqraadiga Soomaaliya', 1969, '索马里民主共和国', None, ('Somali Democratic Republic', '索马里民主共和国', '', '')),
    ('P01252', 'República Popular de Moçambique', 1975, '莫桑比克人民共和国', None, ('People\'s Republic of Mozambique', '莫桑比克人民共和国', '', '')),
    ('P01253', 'Repoblika Demokratika Malagasy', 1975, '马达加斯加民主共和国', None, ('Democratic Republic of Madagascar', '马达加斯加民主共和国', '', '')),
    ('P01267', 'République de Djibouti', 1977, '吉布提共和国', None, ('Republic of Djibouti', '吉布提共和国', '', '')),
    ('P01301', 'República de Moçambique', 1990, '莫桑比克共和国', None, ('Republic of Mozambique', '莫桑比克共和国', '', '')),
    ('P01320', 'Jamhuuriyadda Soomaaliland', 1991, '索马里兰共和国', None, ('Republic of Somaliland', '索马里兰共和国', '', '')),
    ('P01332', 'Repoblikan\'i Madagasikara', 1992, '马达加斯加共和国', None, ('Republic of Madagascar', '马达加斯加共和国', '', '')),
    ('P01422', 'Respublica Lucensis', 1530, '卢卡共和国', None, ('Republic of Lucca', '卢卡共和国', 'Latin Respublica Lucensis, with Libertas on its banners', '拉丁语作Respublica Lucensis，旗上书“自由”')),
    ('P02213', 'Principatus Transsilvaniae', 1570, '特兰西瓦尼亚公国', LATIN, ('Principality of Transylvania', '特兰西瓦尼亚公国', '', '')),
    ('P02213', 'Principatus Transsilvaniae', 1605, '特兰西瓦尼亚公国', LATIN, ('Principality of Transylvania', '特兰西瓦尼亚公国', '', '')),
    ('P02369', 'Obusinga bwa Rwenzururu', 1962, '鲁文祖鲁鲁王国', None, ('Kingdom of Rwenzururu', '鲁文祖鲁鲁王国', '', '')),
    ('P02370', 'État d\'Anjouan', 1997, '昂儒昂国', None, ('State of Anjouan', '昂儒昂国', '', '')),
    ('P02391', 'Republiek Lydenburg in Zuid-Afrika', 1856, '南非莱登堡共和国', ('The Dutch official name', '荷兰语正式名称'),
     ('Republic of Lydenburg in South Africa', '南非莱登堡共和国', None, None)),
    ('P02392', 'Republiek Utrecht', 1854, '乌得勒支共和国', ('The Dutch official name (WorldStatesmen)', '荷兰语正式名称（WorldStatesmen）'),
     ('Republic of Utrecht', '乌得勒支共和国', '', '')),
    ('P02394', 'Het Land Goosen', 1882, '歌珊国', ('The Dutch official name (WorldStatesmen)', '荷兰语正式名称（WorldStatesmen）'),
     ('Land of Goshen', '歌珊国', 'Also "State of Goshen"', '亦称“歌珊国”')),
    ('P02395', 'Gemenebest van de Klein Vrijstaat', 1886, '小自由邦共同体', ('The Dutch official name (WorldStatesmen)', '荷兰语正式名称（WorldStatesmen）'),
     ('Commonwealth of the Little Free State', '小自由邦共同体', 'Also "Little Free State"', '亦称“小自由邦”')),
    ('P02397', 'Nieuw Griqualand', 1863, '新格里夸兰', ('The Dutch name, on the notes of 1867 ("Gouvernement van Nieuw Griqualand")', '荷兰语名称，见于1867年纸币（“新格里夸兰政府”）'),
     ('New Griqualand', '新格里夸兰', '', '')),
]
for pid, en, st, zh, note, off in STYLES:
    native(pid, en, st, zh, note, official=off); cnt['native'] += 1; cnt['official_added'] += 1

# the Malolos style: one row "Philippine Republic (República Filipina)" -> an English official row and a native row
r = row('P01646', 'official', 'Philippine Republic (República Filipina)', 1899)
set_type('P01646', 'official', r['name_en'], 1899, 'official', source=r['source'],
         reason='the Spanish form moved to a native row (S534 D3 a)', name_en='Philippine Republic', name_zh='菲律宾共和国')
d.add_name('P01646', 'native', 'República Filipina', '菲律宾共和国', start=1899, end=1899, source=r['source'],
           note_en='The Spanish official name under the Malolos Constitution', note_zh='马洛洛斯宪法下的西班牙语正式名称')
cnt['native'] += 1; cnt['other'] += 1
# Noricum: the Roman name of the kingdom, not its own
r = row('P02031', 'official', 'Regnum Noricum')
set_type('P02031', 'official', 'Regnum Noricum', '', 'alternative', source=r['source'],
         reason='the Roman (Latin) name of a Celtic kingdom, not an official name of its own (S534 D3 a)')
cnt['other'] += 1
# year and language brackets in official and conventional Chinese names (shown in Query by Year)
for pid, typ, en, st, zh in [('P01192', 'official', 'Rwandese Republic', 1962, '卢旺达共和国'),
                             ('P01249', 'official', 'Comorian Republic', 1977, '科摩罗共和国'),
                             ('P01107', 'conventional', 'Éire', 1937, '爱尔兰')]:
    r = row(pid, typ, en, st)
    set_type(pid, typ, en, st, typ, source=r['source'], name_zh=zh,
             reason='the bracket leaves the Chinese name; the note says what it said (S534 D3 a)')
    cnt['bracket'] += 1

# ---------------------------------------------------------------- D4: Chinese labels without explanatory brackets
LAB = {   # pid: new name_zh (qualifier_zh empty)
    'P00001': '埃及早王朝时期', 'P00002': '埃及古王国', 'P00005': '埃及第七—八王朝', 'P00006': '埃及第九—十王朝',
    'P00010': '埃及中王国', 'P00014': '埃及第十四王朝', 'P00015': '埃及阿拜多斯王朝', 'P00016': '埃及第十五王朝',
    'P00018': '埃及第十六王朝', 'P00022': '埃及新王国', 'P00040': '埃及第二十一—二十二王朝', 'P00063': '埃及第二十三王朝',
    'P00070': '埃及第二十四王朝', 'P00077': '埃及第二十六王朝', 'P00093': '埃及第二十八—三十王朝',
    'P00087': '诃黎王朝', 'P00092': '幼龙王朝', 'P00102': '难陀王朝', 'P00512': '摩揭陀毗提帕提',
    'P00241': '前李朝', 'P00412': '吴朝', 'P00431': '丁朝', 'P00435': '前黎朝', 'P00447': '李朝', 'P00572': '陈朝',
    'P00691': '胡朝', 'P00708': '后黎朝', 'P00783': '莫朝', 'P00898': '西山朝', 'P00917': '阮朝',
    'P00041': '雅典', 'P00058': '斯巴达', 'P00056': '以色列王国', 'P00057': '犹大王国', 'P00231': '普西亚布蒂王朝',
    'P00404': '阿尔勒王国', 'P00845': '谢里夫苏丹国', 'P00881': '迪里耶酋长国', 'P00967': '内志酋长国',
    'P00899': '拉达那哥欣王国', 'P00958': '哈姆杜拉希哈里发国', 'P01010': '德兰士瓦共和国', 'P01039': '萨摩里国',
    'P01094': '伊朗帝国', 'P01244': '德尔格', 'P01250': '民主柬埔寨', 'P01417': '卡拉曼利王朝', 'P01660': '毛利国王运动',
}
old_lab = {}
for pid, zh in LAB.items():
    P = d.polity(pid)
    assert P['qualifier_zh'] == '' and '（' in P['name_zh'], pid
    old_lab[pid] = P['name_zh']
    d.set_polity(pid, source='zhwiki;enwiki', name_zh=zh)
    d.log[-1]['detail'] += '. The Chinese label says what the English label says, no explanatory bracket (S534 D4 a, standards v1.80 §8 label rule 4)'
for pid, q in (('P00544', ('Kamakura Shogunate', '镰仓幕府')), ('P00639', ('Muromachi Shogunate', '室町幕府')),
               ('P00816', ('Edo Shogunate', '江户幕府'))):
    P = d.polity(pid)
    assert P['name_en'] == q[0] and P['name_zh'] == f'日本（{q[1]}）', pid
    old_lab[pid] = P['name_zh']
    d.set_polity(pid, source='enwiki', name_en='Japan', qualifier_en=q[0], name_zh='日本', qualifier_zh=q[1])
    d.log[-1]['detail'] += '. Japan (X Shogunate) / 日本（X幕府）, as the other Japan rows (S534 D4 a)'
    d.add_name(pid, 'alternative', q[0], q[1], source='enwiki', note_en='The government of the shoguns (bakufu)',
               note_zh='幕府政权')
# names the brackets held, where not stored already
d.add_name('P00056', 'alternative', 'Northern Kingdom', '北国', source='enwiki',
           note_en='The kingdom of the north, against Judah in the south', note_zh='相对于南方犹大王国的北方王国')
d.add_name('P00057', 'alternative', 'Southern Kingdom', '南国', source='enwiki',
           note_en='The kingdom of the south, against Israel in the north', note_zh='相对于北方以色列王国的南方王国')
d.add_name('P00102', 'alternative', 'Kingdom of Magadha', '摩揭陀国', source='enwiki', note_en='The kingdom ruled by the house',
           note_zh='该王室统治的王国')
d.add_name('P00845', 'alternative', 'Alawi dynasty', '阿拉维王朝', source='enwiki', note_en='The ruling house',
           note_zh='统治王室')
r = row('P01660', 'alternative', 'Māori King movement')
set_type('P01660', 'alternative', r['name_en'], '', 'alternative', source='zhwiki', name_zh='毛利国王运动',
         reason='one referent, one Chinese form: the zh-wiki title, as the label (S534 D4 a)')

# ---------------------------------------------------------------- texts that name these polities by their old labels
new_lab = {p: (d.polity(p)['name_zh'] + (f"（{d.polity(p)['qualifier_zh']}）" if d.polity(p)['qualifier_zh'] else '')) for p in old_lab}
repl = {old_lab[p]: new_lab[p] for p in old_lab if old_lab[p] != new_lab[p]}
TEXTS = [('data/spans.csv', ('P00016', '1'), 'note'), ('data/spans.csv', ('P00018', '1'), 'note'),
         ('data/spans.csv', ('P00040', '1'), 'note'), ('data/spans.csv', ('P00846', '1'), 'note'),
         ('data/spans.csv', ('P00903', '2'), 'note'), ('data/spans.csv', ('P01050', '1'), 'note'),
         ('data/exclusions.csv', ('X1185',), 'reason'), ('data/exclusions.csv', ('X1186',), 'reason')]
for path, key, base in TEXTS:
    tab = d.t[path.split('/')[-1][:-4]]
    rr = [x for x in tab if tuple(x[k] for k in (('polity_id', 'span_no') if 'spans' in path else ('exclusion_id',))) == key]
    assert len(rr) == 1, key
    zh = rr[0][base + '_zh']; z2 = zh
    for o, n in repl.items():
        z2 = z2.replace(o, n)
    assert z2 != zh, key
    d.set_text(path, key, base, zh=z2, reason='a polity named by its new Chinese label (S534 D4 a)', source='zhwiki')
# the Nguyễn span note states the label
P917 = next(x for x in d.t['spans'] if (x['polity_id'], x['span_no']) == ('P00917', '1'))
en, zh = P917['note_en'], P917['note_zh']
OE, NE = 'Label: the conventional "Nguyễn dynasty" / 阮朝（大南） covers the whole polity, the latest official name standing for it as no name covers two-thirds of its years;', \
         'Label: the conventional "Nguyễn dynasty" covers the whole polity, as no official name covers two-thirds of its years;'
OZ, NZ = '标签：通称“阮朝”/阮朝（大南）涵盖整个政权，因无一名称覆盖其三分之二年份，以最后的正式国号代表；', \
         '标签：通称“阮朝”涵盖整个政权，因无一正式国号覆盖其三分之二年份；'
assert OE in en and OZ in zh
d.set_text('data/spans.csv', ('P00917', '1'), 'note', en=en.replace(OE, NE), zh=zh.replace(OZ, NZ),
           reason='the label 阮朝 without the bracket (S534 D4 a)', source='zhwiki')

# ---------------------------------------------------------------- vocabulary: the name type `native` (schema v1.32)
E = d.t['vocab/enums']
order = ['official', 'native', 'conventional', 'historiographic', 'alternative']
if not any((e['field'], e['value']) == ('name_type', 'native') for e in E):
    E.append({'field': 'name_type', 'value': 'native', 'en': 'Native name', 'zh': '本国语名称', 'sort': ''})
    d._note('add_enum', 'name_type.native', 'vocab/enums: Native name / 本国语名称 (schema v1.32, S534 D3 a)', '')
for e in E:
    if e['field'] == 'name_type':
        e['sort'] = str(27 + order.index(e['value']))
d._touch('vocab/enums')

print(f'{SES}: {cnt["native"]} native rows ({cnt["official_added"]} English official rows added), {cnt["bracket"]} brackets '
      f'dropped, {cnt["other"]} other name rows; {len(LAB) + 3} labels; {len(TEXTS) + 1} texts')
if not DRY:
    d.save()
