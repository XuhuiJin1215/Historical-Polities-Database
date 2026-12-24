"""S559 - F: one style for the names of the personal unions (Xuhui, S559 U1-U3 a; standards v1.91 section 3.2).

  1. Names (data/unions.csv): a union that historians name keeps or takes that name (Brandenburg-Prussia, Sweden-Norway
     with an en dash, 卡尔马联盟); every other union is named by its realms, "X and Y", with what tells it apart in
     brackets (the ruler, the house, the years); in Chinese 「X—Y联合」 with the same bracket. 36 English and 68 Chinese
     names. Two of the Chinese changes only bring a ruler's name to the form of his ruler rows (U0018 善良者马格努斯,
     U0022 哈德克努特; standards section 8, Chinese names, rule 4), as do the brackets of U0067 and U0104.
  2. Notes that cite a renamed union by its name follow it (rulers, exclusions, spans: 9 cells).
  3. 卡尔马联合 becomes 卡尔马联盟 wherever the data name the Kalmar Union (one referent, one name): 18 cells in
     administrations, crosswalk_cliopatria, events, measures, phases, ratings, retired_ids, spans and one union note.
No year, member, grade or fact changes. Each change is logged with the old text.
Run from the repo root:  python changes/S559_union_names.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S559'
DRY = '--dry' in sys.argv
WHY = 'S559 (Xuhui, U1-U3 a): personal unions named in one style (standards v1.91)'
# (union, column, old, new)
NAMES = [('U0001', 'name_en', 'Union of León and Castile', 'León and Castile (Alfonso VI to Alfonso VII)'),
 ('U0001', 'name_zh', '莱昂—卡斯蒂利亚联合', '莱昂—卡斯蒂利亚联合（阿方索六世至阿方索七世）'),
 ('U0006', 'name_en', 'Sicily under the Spanish crown', 'Sicily and the Spanish crowns'),
 ('U0006', 'name_zh', '西班牙王室治下的西西里', '西西里—西班牙诸王冠联合'),
 ('U0010', 'name_en', 'Jagiellonian Bohemia and Hungary', 'Bohemia and Hungary (Jagiellonian)'),
 ('U0010', 'name_zh', '雅盖隆王朝的波希米亚—匈牙利联合', '波希米亚—匈牙利联合（雅盖隆王朝）'),
 ('U0015', 'name_en', 'Naples under the Spanish crown', 'Naples and the Spanish crowns'),
 ('U0015', 'name_zh', '西班牙王室治下的那不勒斯', '那不勒斯—西班牙诸王冠联合'),
 ('U0018', 'name_zh', '挪威—丹麦联合（善良的马格努斯）', '挪威—丹麦联合（善良者马格努斯）'),
 ('U0022', 'name_zh', '英格兰—丹麦联合（哈撒克努特）', '英格兰—丹麦联合（哈德克努特）'),
 ('U0029', 'name_zh', '卡尔马联合', '卡尔马联盟'),
 ('U0035', 'name_en', 'Sweden and Norway', 'Sweden–Norway'),
 ('U0041', 'name_en', 'Brandenburg and Prussia', 'Brandenburg-Prussia'),
 ('U0046', 'name_en', 'Kartli and Kakheti under Teimuraz I', 'Kartli and Kakheti (Teimuraz I)'),
 ('U0046', 'name_zh', '泰穆拉兹一世治下的卡尔特利与卡赫季', '卡尔特利—卡赫季联合（泰穆拉兹一世）'),
 ('U0047', 'name_en', 'Imereti and Guria under Demetrius Gurieli', 'Imereti and Guria (Demetrius Gurieli)'),
 ('U0047', 'name_zh', '德米特里·古里埃利治下的伊梅雷蒂与古里亚', '伊梅雷蒂—古里亚联合（德米特里·古里埃利）'),
 ('U0048', 'name_en', 'Imereti and Guria under George III Gurieli', 'Imereti and Guria (George III Gurieli)'),
 ('U0048', 'name_zh', '乔治三世·古里埃利治下的伊梅雷蒂与古里亚', '伊梅雷蒂—古里亚联合（乔治三世·古里埃利）'),
 ('U0049', 'name_en', 'Imereti and Guria under Mamia III Gurieli', 'Imereti and Guria (Mamia III Gurieli)'),
 ('U0049', 'name_zh', '马米亚三世·古里埃利治下的伊梅雷蒂与古里亚', '伊梅雷蒂—古里亚联合（马米亚三世·古里埃利）'),
 ('U0050', 'name_en', 'Karabakh and Ganja under Ibrahim Khalil Khan', 'Karabakh and Ganja (Ibrahim Khalil Khan)'),
 ('U0050', 'name_zh', '易卜拉欣·哈利勒汗治下的卡拉巴赫与占贾', '卡拉巴赫—占贾联合（易卜拉欣·哈利勒汗）'),
 ('U0051', 'name_en', 'Quba and Baku under Fath-Ali Khan', 'Quba and Baku (Fath-Ali Khan)'),
 ('U0051', 'name_zh', '法特赫-阿里汗治下的库巴与巴库', '库巴—巴库联合（法特赫-阿里汗）'),
 ('U0052', 'name_en', 'Quba and Shirvan under Fath-Ali Khan', 'Quba and Shirvan (Fath-Ali Khan)'),
 ('U0052', 'name_zh', '法特赫-阿里汗治下的库巴与希尔万', '库巴—希尔万联合（法特赫-阿里汗）'),
 ('U0053', 'name_en', 'Gwynedd and Powys under Rhodri Mawr', 'Gwynedd and Powys (Rhodri Mawr)'),
 ('U0053', 'name_zh', '罗德里大王治下的格温内斯与波伊斯', '格温内斯—波伊斯联合（罗德里大王）'),
 ('U0054', 'name_en', 'Deheubarth, Gwynedd and Powys under Hywel Dda', 'Deheubarth, Gwynedd and Powys (Hywel Dda)'),
 ('U0054', 'name_zh', '海威尔·达治下的德赫巴思、格温内斯与波伊斯', '德赫巴思—格温内斯—波伊斯联合（海威尔·达）'),
 ('U0055', 'name_en', 'Deheubarth and Powys under Owain ap Hywel', 'Deheubarth and Powys (Owain ap Hywel)'),
 ('U0055', 'name_zh', '欧文·阿普·霍威尔治下的德赫巴思与波伊斯', '德赫巴思—波伊斯联合（欧文·阿普·霍威尔）'),
 ('U0056', 'name_en', 'Deheubarth, Gwynedd and Powys under Maredudd ab Owain', 'Deheubarth, Gwynedd and Powys (Maredudd ab Owain)'),
 ('U0056', 'name_zh', '马雷杜德·阿布·欧文治下的德赫巴思、格温内斯与波伊斯', '德赫巴思—格温内斯—波伊斯联合（马雷杜德·阿布·欧文）'),
 ('U0057', 'name_en', 'Gwynedd and Deheubarth under Cynan ap Hywel', 'Gwynedd and Deheubarth (Cynan ap Hywel)'),
 ('U0057', 'name_zh', '基南·阿普·霍威尔治下的格温内斯与德赫巴思', '格温内斯—德赫巴思联合（基南·阿普·霍威尔）'),
 ('U0058', 'name_en', 'Gwynedd, Powys and Deheubarth under Llywelyn ap Seisyll', 'Gwynedd, Powys and Deheubarth (Llywelyn ap Seisyll)'),
 ('U0058', 'name_zh', '卢埃林·阿普·塞西尔治下的格温内斯、波伊斯与德赫巴思', '格温内斯—波伊斯—德赫巴思联合（卢埃林·阿普·塞西尔）'),
 ('U0059', 'name_en', 'Deheubarth, Powys and Glywysing under Rhydderch ab Iestyn', 'Deheubarth, Powys and Glywysing (Rhydderch ab Iestyn)'),
 ('U0059', 'name_zh', '里泽尔赫·阿布·伊斯廷治下的德赫巴思、波伊斯与格利维辛', '德赫巴思—波伊斯—格利维辛联合（里泽尔赫·阿布·伊斯廷）'),
 ('U0060', 'name_en', 'Gwynedd and Powys under Iago ab Idwal ap Meurig', 'Gwynedd and Powys (Iago ab Idwal ap Meurig)'),
 ('U0060', 'name_zh', '亚戈·阿布·伊德瓦尔·阿普·默里格治下的格温内斯与波伊斯', '格温内斯—波伊斯联合（亚戈·阿布·伊德瓦尔·阿普·默里格）'),
 ('U0061', 'name_en', 'Wales under Gruffudd ap Llywelyn', 'Wales (Gruffudd ap Llywelyn)'),
 ('U0061', 'name_zh', '格鲁菲德·阿普·卢埃林治下的威尔士', '威尔士诸国联合（格鲁菲德·阿普·卢埃林）'),
 ('U0062', 'name_en', 'Glywysing and Deheubarth under Gruffudd ap Rhydderch', 'Glywysing and Deheubarth (Gruffudd ap Rhydderch)'),
 ('U0062', 'name_zh', '格鲁菲德·阿普·里泽尔赫治下的格利维辛与德赫巴思', '格利维辛—德赫巴思联合（格鲁菲德·阿普·里泽尔赫）'),
 ('U0063', 'name_en', 'Gwynedd and Powys under Bleddyn ap Cynfyn', 'Gwynedd and Powys (Bleddyn ap Cynfyn)'),
 ('U0063', 'name_zh', '布莱迪恩·阿普·基恩芬治下的格温内斯与波伊斯', '格温内斯—波伊斯联合（布莱迪恩·阿普·基恩芬）'),
 ('U0064', 'name_en', 'Gwent and Glywysing under Morgan Hen', 'Gwent and Glywysing (Morgan Hen)'),
 ('U0064', 'name_zh', '老摩根治下的格温特与格利维辛', '格温特—格利维辛联合（老摩根）'),
 ('U0065', 'name_en', 'Gwent and Glywysing under Meurig ap Hywel', 'Gwent and Glywysing (Meurig ap Hywel)'),
 ('U0065', 'name_zh', '默里格·阿普·霍威尔治下的格温特与格利维辛', '格温特—格利维辛联合（默里格·阿普·霍威尔）'),
 ('U0066', 'name_en', 'Gwent and Glywysing under Cadwgan ap Meurig', 'Gwent and Glywysing (Cadwgan ap Meurig)'),
 ('U0066', 'name_zh', '卡德瓦根·阿普·默里格治下的格温特与格利维辛', '格温特—格利维辛联合（卡德瓦根·阿普·默里格）'),
 ('U0067', 'name_en', 'Dublin and York under Amlaíb mac Gofraid', 'Dublin and York (Amlaíb mac Gofraid)'),
 ('U0067', 'name_zh', '阿姆莱布·麦克戈弗赖德治下的都柏林与约克', '都柏林—约克联合（阿姆拉伊布·戈弗赖德）'),
 ('U0070', 'name_zh', '英格兰与阿基坦（吉耶讷）', '英格兰—阿基坦（吉耶讷）联合'),
 ('U0071', 'name_zh', '法兰西与阿基坦（路易七世）', '法兰西—阿基坦联合（路易七世）'),
 ('U0072', 'name_zh', '法兰西与布列塔尼（布列塔尼的安妮）', '法兰西—布列塔尼联合（布列塔尼的安妮）'),
 ('U0073', 'name_zh', '纳瓦拉与香槟（布卢瓦-香槟家族）', '纳瓦拉—香槟联合（布卢瓦-香槟家族）'),
 ('U0074', 'name_zh', '纳瓦拉与贝阿恩（富瓦、阿尔布雷与波旁家族）', '纳瓦拉—贝阿恩联合（富瓦、阿尔布雷与波旁家族）'),
 ('U0075', 'name_zh', '图卢兹与的黎波里（雷蒙四世与贝特朗）', '图卢兹—的黎波里联合（雷蒙四世与贝特朗）'),
 ('U0076', 'name_zh', '佛兰德与拉丁帝国（鲍德温九世）', '佛兰德—拉丁帝国联合（鲍德温九世）'),
 ('U0077', 'name_zh', '香槟与耶路撒冷（亨利二世）', '香槟—耶路撒冷联合（亨利二世）'),
 ('U0078', 'name_zh', '哈布斯堡尼德兰与西班牙诸王冠', '哈布斯堡尼德兰—西班牙诸王冠联合'),
 ('U0079', 'name_en', "Pyrrhus' kingship of Epirus and Syracuse", 'Epirus and Syracuse (Pyrrhus)'),
 ('U0079', 'name_zh', '皮洛士兼领伊庇鲁斯与叙拉古', '伊庇鲁斯—叙拉古联合（皮洛士）'),
 ('U0080', 'name_zh', '意大利与西法兰克（秃头查理）', '意大利—西法兰克联合（秃头查理）'),
 ('U0081', 'name_zh', '意大利与诸法兰克王国（胖子查理）', '意大利—诸法兰克王国联合（胖子查理）'),
 ('U0082', 'name_zh', '意大利与普罗旺斯（路易三世）', '意大利—普罗旺斯联合（路易三世）'),
 ('U0083', 'name_zh', '意大利与上勃艮第（鲁道夫二世）', '意大利—上勃艮第联合（鲁道夫二世）'),
 ('U0084', 'name_zh', '卡普阿-贝内文托与萨莱诺（铁头潘杜尔夫）', '卡普阿-贝内文托—萨莱诺联合（铁头潘杜尔夫）'),
 ('U0085', 'name_zh', '阿马尔菲与萨莱诺（曼索一世）', '阿马尔菲—萨莱诺联合（曼索一世）'),
 ('U0086', 'name_zh', '萨莱诺与卡普阿（瓜伊马尔四世）', '萨莱诺—卡普阿联合（瓜伊马尔四世）'),
 ('U0087', 'name_zh', '纳瓦拉与卡斯蒂利亚（桑乔三世）', '纳瓦拉—卡斯蒂利亚联合（桑乔三世）'),
 ('U0088', 'name_zh', '莱昂与卡斯蒂利亚（斐迪南一世）', '莱昂—卡斯蒂利亚联合（斐迪南一世）'),
 ('U0089', 'name_zh', '阿拉贡与纳瓦拉（阿拉贡与潘普洛纳诸王）', '阿拉贡—纳瓦拉联合（阿拉贡与潘普洛纳诸王）'),
 ('U0090', 'name_zh', '阿拉贡与巴塞罗那（拉蒙·贝伦格尔四世）', '阿拉贡—巴塞罗那联合（拉蒙·贝伦格尔四世）'),
 ('U0092', 'name_zh', '巴塞罗那与乌赫尔（米罗与博雷尔二世）', '巴塞罗那—乌赫尔联合（米罗与博雷尔二世）'),
 ('U0093', 'name_zh', '巴塞罗那与普罗旺斯（拉蒙·贝伦格尔三世）', '巴塞罗那—普罗旺斯联合（拉蒙·贝伦格尔三世）'),
 ('U0094', 'name_zh', '巴伦西亚与阿尔梅里亚（阿卜杜勒-阿齐兹）', '巴伦西亚—阿尔梅里亚联合（阿卜杜勒-阿齐兹）'),
 ('U0095', 'name_zh', '托尔托萨与巴伦西亚（拉比卜）', '托尔托萨—巴伦西亚联合（拉比卜）'),
 ('U0096', 'name_zh', '卡利亚里与阿尔博雷亚（1214—1217年）', '卡利亚里—阿尔博雷亚联合（1214—1217年）'),
 ('U0097', 'name_zh', '加卢拉与鲁古多罗（1236—1238年）', '加卢拉—鲁古多罗联合（1236—1238年）'),
 ('U0098', 'name_zh', '曼托瓦与蒙费拉托（1536—1566年）', '曼托瓦—蒙费拉托联合（1536—1566年）'),
 ('U0099', 'name_zh', '那不勒斯与亚该亚（1278—1289、1373—1381年）', '那不勒斯—亚该亚联合（1278—1289、1373—1381年）'),
 ('U0100', 'name_zh', '西西里与加泰罗尼亚诸公国（1355—1379年）', '西西里—加泰罗尼亚诸公国联合（1355—1379年）'),
 ('U0101', 'name_zh', '阿拉贡与加泰罗尼亚诸公国（1379—1390年）', '阿拉贡—加泰罗尼亚诸公国联合（1379—1390年）'),
 ('U0102', 'name_zh', '凯法利尼亚与约阿尼纳（1411—1460年）', '凯法利尼亚—约阿尼纳联合（1411—1460年）'),
 ('U0103', 'name_en', 'Valona and Zeta under Balša II', 'Valona and Zeta (Balša II)'),
 ('U0103', 'name_zh', '巴尔沙二世治下的发罗拉与泽塔', '发罗拉—泽塔联合（巴尔沙二世）'),
 ('U0104', 'name_en', 'Poland and Transylvania under Stephen Báthory', 'Poland and Transylvania (Stephen Báthory)'),
 ('U0104', 'name_zh', '巴托里·斯特凡治下的波兰与特兰西瓦尼亚', '波兰—特兰西瓦尼亚联合（斯特凡·巴托里）'),
 ('U0105', 'name_en', 'Wallachia, Transylvania and Moldavia under Michael the Brave', 'Wallachia, Transylvania and Moldavia (Michael the Brave)'),
 ('U0105', 'name_zh', '勇敢的米哈伊治下的瓦拉几亚、特兰西瓦尼亚与摩尔达维亚', '瓦拉几亚—特兰西瓦尼亚—摩尔达维亚联合（勇敢的米哈伊）'),
 ('U0106', 'name_en', 'Sardinia under the Aragonese and Spanish crowns', 'Sardinia and the crowns of Aragon and Spain'),
 ('U0106', 'name_zh', '阿拉贡与西班牙王冠治下的撒丁', '撒丁—阿拉贡与西班牙诸王冠联合'),
 ('U0108', 'name_en', 'Milan under the Spanish crowns', 'Milan and the Spanish crowns'),
 ('U0108', 'name_zh', '西班牙诸王冠治下的米兰', '米兰—西班牙诸王冠联合'),
 ('U0111', 'name_en', 'Makuria and Alodia under Moses', 'Makuria and Alodia (Moses)'),
 ('U0111', 'name_zh', '摩西治下的马库里亚—阿勒底亚联合', '马库里亚—阿勒底亚联合（摩西）'),
 ('U0112', 'name_en', 'Cayor and Baol under the damel-teigne', 'Cayor and Baol (the damel-teigne)'),
 ('U0112', 'name_zh', '达梅尔-泰尼耶治下的卡约尔—包尔联合', '卡约尔—包尔联合（达梅尔-泰尼耶）')]
# (table, key column, key, column, old part, new part): notes that cite a renamed union by its name
CITES = [('rulers', 'ruler_id', 'R024084', 'note_zh', '：君合勇敢的米哈伊治下的瓦拉几亚、特兰西瓦尼亚与摩尔达维亚', '：即瓦拉几亚—特兰西瓦尼亚—摩尔达维亚联合'),
 ('rulers', 'ruler_id', 'R024135', 'note_zh', '（君合勇敢的米哈伊治下的瓦拉几亚、特兰西瓦尼亚与摩尔达维亚）', '（瓦拉几亚—特兰西瓦尼亚—摩尔达维亚联合）'),
 ('rulers', 'ruler_id', 'R032663', 'note_en', 'the union Valona and Zeta under Balša II)', 'the union Valona and Zeta)'),
 ('rulers', 'ruler_id', 'R032663', 'note_zh', '巴尔沙二世治下发罗拉与泽塔联合）', '发罗拉—泽塔联合）'),
 ('rulers', 'ruler_id', 'R032694', 'note_en', '(the union Poland and Transylvania under Stephen Báthory)', '(the union Poland and Transylvania)'),
 ('rulers', 'ruler_id', 'R032694', 'note_zh', '（斯特凡·巴托里治下波兰与特兰西瓦尼亚的君合）', '（波兰—特兰西瓦尼亚联合）'),
 ('exclusions', 'exclusion_id', 'X1107', 'reason_zh', '（曼托瓦与蒙费拉托（1536—1566年））', '（曼托瓦—蒙费拉托联合（1536—1566年））'),
 ('spans', 'polity_id', 'P00780', 'note_en', '(Brandenburg-Prussia, personal union Brandenburg and Prussia to 1701)', '(personal union Brandenburg-Prussia, to 1701)'),
 ('spans', 'polity_id', 'P01436', 'note_en', '(personal union Brandenburg and Prussia)', '(personal union Brandenburg-Prussia)')]
# the Kalmar Union's Chinese name wherever the data use it (the union's own name is in NAMES)
KALMAR = ('卡尔马联合', '卡尔马联盟')
KALMAR_TABLES = {'administrations': 1, 'crosswalk_cliopatria': 3, 'events': 2, 'measures': 3, 'phases': 3, 'ratings': 1, 'retired_ids': 1, 'spans': 3, 'unions': 1}

d = Data('.', session=SES)
n = 0
def put(table, row, key, col, new, old_text):
    global n
    row[col] = new; d._touch(table); d._note(f'set_{col}', key, f'data/{table}.csv {col} was: {old_text}. {WHY}', ''); n += 1

U = {r['union_id']: r for r in d.t['unions']}
for u, col, old, new in NAMES:
    r = U.get(u)
    if r is None: raise SystemExit(f'unions {u}: no such row')
    if r[col] != old: raise SystemExit(f'unions {u} {col}: is {r[col]!r}, expected {old!r}')
    put('unions', r, u, col, new, old); print(f'  {u} {col}: {old}  ->  {new}')
for table, kc, key, col, old, new in CITES:
    rows = [r for r in d.t[table] if r[kc] == key and old in r[col]]
    if len(rows) != 1 or rows[0][col].count(old) != 1: raise SystemExit(f'{table} {key} {col}: {len(rows)} rows hold {old!r}, expected one')
    put(table, rows[0], key, col, rows[0][col].replace(old, new), old); print(f'  {table} {key} {col}: …{old}…  ->  …{new}…')
for table, want in KALMAR_TABLES.items():
    got = 0
    for r in d.t[table]:
        key = next(iter(r.values()))
        for col, v in list(r.items()):
            if KALMAR[0] in (v or '') and not (table == 'unions' and col == 'name_zh'):
                put(table, r, key, col, v.replace(*KALMAR), KALMAR[0]); got += 1
    if got != want: raise SystemExit(f'{table}: {got} cells hold {KALMAR[0]}, expected {want}')
    print(f'  {table}: {got} cells {KALMAR[0]} -> {KALMAR[1]}')
print(f'{SES}: {n} cells')
if not DRY:
    d.save()
