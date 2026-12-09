"""S452 - Stage M1h-1a: Chinese names and labels of the vocabularies, polities, polity names, lineages, unions and flags, after a full
read EN beside ZH (S451 D8 a), with the rules of standards v1.72 §8 (Chinese names and labels).

Decisions (notes/sessions/2026-12-05-S451-M1h1-plan.md, D1-D12 all a; this session's report, S452 D1-D10, a outcomes; W11):
  S451 D2 authority and glossary, D3 labels in concise modern Chinese (之 only in fixed forms), D4 form (· only, hyphen only in
  hyphenated or compound names, full-width brackets, no Latin, traditional characters by an allow list), D5 one referent one name,
  D6 ethnic labels with 人/族/部, D11 V52 and the edit_ops guard (scripts/zh_names.py, validate.py, edit_ops.py);
  S452 emirates as 酋长国 (D3), person-name glossary deferred to the ruler pass (D4), hand fixes of changes/S452_M1h1a_fixes.py.
Only Chinese cells change; no English text, fact or date. Each change is logged (op set_name_zh) with the old text.
Run from the repo root:  python changes/S452_M1h1a.py [--dry] [--diff FILE]
"""
import collections, csv, re, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S452_M1h1a_fixes as H

SES = 'S452'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'A': 'established Chinese name or standard transliteration (S451 D2 a)',
       'S': 'label in concise modern Chinese; 之 only in fixed forms (S451 D3 a)',
       'F': 'form: · separator, hyphen only in hyphenated names, full-width brackets, no Latin (S451 D4 a)',
       'C': 'one referent, one Chinese name across the tables (S451 D5 a)',
       'E': 'ethnic label with 人, 族 or 部 by established usage (S451 D6 a)',
       'X': 'plain error corrected: the Chinese did not match the English or had the wrong meaning',
       'J': '"-ids" written 家族, not a bare 家 (S451 D3 a)',
       'Z': '之 rephrased (S451 D3 a)',
       'M': 'emirate written 酋长国, as in Chinese reference works (S452 D3 a)'}

d = Data('.', session=SES)
stats = collections.Counter(); diff = []


def key_of(path, r):
    if path == 'vocab/enums.csv': return f"{r['field']}.{r['value']}"
    if path == 'data/flags.csv': return f"{r['polity_id']}@{r['start']}"
    if path == 'data/polity_names.csv': return f"{r['polity_id']}:{r['name_type']}:{r['name_en']}"
    return r[next(iter(r))]


def put(path, r, col, new, cls):
    name = path[5:-4] if path.startswith('data/') else path[:-4]
    old = r[col]
    if old == new:
        return
    r[col] = new
    d._touch(name)
    d._note('set_name_zh', key_of(path, r), f'{path} {col} was: {old or "∅"}. M1h-1a: {WHY[cls]}', '')
    stats[f'{path.split("/")[-1]} {cls}'] += 1
    diff.append({'class': cls, 'table': path, 'id': key_of(path, r), 'column': col, 'old': old, 'new': new})


def table(path):
    return d.t[path[5:-4] if path.startswith('data/') else path[:-4]]


def find(path, key):
    rows = table(path)
    if path == 'vocab/enums.csv':
        hit = [r for r in rows if (r['field'], r['value']) == tuple(key)]
    elif path == 'data/flags.csv':
        hit = [r for r in rows if (r['polity_id'], r['start']) == tuple(key)]
    else:
        k = next(iter(rows[0]))
        hit = [r for r in rows if r[k] == key]
    if len(hit) != 1:
        raise SystemExit(f'{path} {key}: {len(hit)} rows')
    return hit[0]


# ---------------------------------------------------------------- 1. hand fixes by key (vocabularies, polities, lineages, unions, flags)
founder_fix = []
for lst in (H.FIX_VOCAB_SMALL, H.FIX_TITLES, H.EXTRA_TITLE, H.FIX_LANG, H.FIX_PLACES, H.FIX_POLITIES, H.FIX_MALLA, H.FIX_LUF):
    for path, key, col, new, cls in lst:
        r = find(path, key)
        if path == 'data/polities.csv' and col == 'founder_zh':
            founder_fix.append((r['polity_id'], r['founder_en'], r['founder_zh'], new, cls))
        put(path, r, col, new, cls)

# the same person in the ruler rows of the polity (S451 D5 a: founder and ruler rows keep one form)
for pid, en, old, new, cls in founder_fix:
    for r in d.t['rulers']:
        if r['polity_id'] == pid and r['name_en'] == en and r['name_zh'] == old:
            put('data/rulers.csv', r, 'name_zh', new, cls)

# ---------------------------------------------------------------- 2. places named by their English name
for en, col, new, cls in H.PLACES_BY_EN:
    hit = [r for r in d.t['vocab/places'] if r['en'] == en]
    assert len(hit) == 1, en
    put('vocab/places.csv', hit[0], col, new, cls)

# ---------------------------------------------------------------- 3. ethnic labels (S451 D6 a)
ZU = set('汉 回 满 苗 彝 白 壮 藏 维吾尔 哈萨克 蒙古 京 佬 高棉 缅 孟 掸 若开 占 泰 匈奴 鲜卑 羯 氐 羌 契丹 女真 党项 靺鞨 华夏 东胡 '
         '柔然 濊貊 丁零 图西 胡图'.split())
BU = set('乃蛮 克烈 弘吉剌 葛逻禄 突骑施'.split())
BARE = set('淮夷 荆蛮 白狄 百越'.split())
ETH_OVER = {
    'Austrian German': '奥地利德意志人', 'Swiss German': '瑞士德意志人', 'Dalmatian Italian': '达尔马提亚意大利人',
    'Romaioi': '拜占庭罗马人', 'Bošnjani': '中世纪波斯尼亚人', 'Maldivian': '迪维希人', 'Kānaka Maoli': '夏威夷原住民',
    'Northern Thai': '傣阮人', 'Yao': '尧人', 'Korean': '朝鲜民族', 'Yamato': '大和民族', 'Göktürks': '突厥人',
    'Shatuo Turk': '沙陀族', 'Oirats': '瓦剌人', 'Japonic peoples': '日琉语系诸民族', 'Kartvelian peoples': '卡特维尔诸民族',
    'Tai peoples': '台语诸民族', 'Polabian Slavs': '波拉布斯拉夫人', 'Israelite': '以色列人', 'Pannonian Avar': '潘诺尼亚阿瓦尔人',
    'Gilak': '吉拉克人', 'Tiele (Gaoche)': '铁勒族（高车）', 'Xi (Kumo Xi)': '奚族（库莫奚）', 'Old Uyghur': '回鹘人',
    'Ryukyuan': '琉球人', 'Kazakh': '哈萨克族', 'Mongol': '蒙古族', 'Samhan': '三韩人',
}


def ethnic(en, zh):
    if en in ETH_OVER:
        return ETH_OVER[en]
    if zh.endswith(('人', '族', '裔', '民', '部', '穆斯林')) or '诸' in zh or '人（' in zh or '族（' in zh:
        return zh
    base, br = (zh.split('（', 1) + [''])[:2]
    if base.endswith(('民', '林', '人', '族')):
        return zh
    br = '（' + br if br else ''
    suf = '' if base in BARE else '部' if base in BU else '族' if base in ZU else '人'
    return base + suf + (br if '(' in en else '')


for r in d.t['vocab/ethnic_groups']:
    put('vocab/ethnic_groups.csv', r, 'zh', ethnic(r['en'], r['zh']), 'E')

# ---------------------------------------------------------------- 4. polity names (alternative, official, historiographic)
for pid, en, old, new, cls in H.PN + H.PN_MALLA:
    hit = [r for r in d.t['polity_names'] if r['polity_id'] == pid and r['name_en'] == en and r['name_zh'] == old]
    assert hit, (pid, en, old)
    for r in hit:
        put('data/polity_names.csv', r, 'name_zh', new, cls)
for r in d.t['polity_names']:                         # "-ids" as 家族
    z = r['name_zh']
    if z.endswith('家') and not z.endswith('国家') and z not in H.JIA_SKIP:
        put('data/polity_names.csv', r, 'name_zh', z + '族', 'J')

# ---------------------------------------------------------------- 5. emirates (S452 D3 a): 埃米尔国 -> 酋长国 in names and flag names
for path, col in (('data/polities.csv', 'name_zh'), ('data/polity_names.csv', 'name_zh'), ('data/flags.csv', 'name_zh')):
    for r in table(path):
        if H.EMIRATE_RULE[0] in r[col]:
            put(path, r, col, r[col].replace(*H.EMIRATE_RULE), 'M')

# ---------------------------------------------------------------- 6. 之 in flag and union names (S451 D3 a)
OWNER_ZHI = re.compile(r'(政府|王国|骑士团|帝国|二世|僧诃|罗马人的国王)之(王旗|三色旗|旗)$')
for path in ('data/flags.csv', 'data/unions.csv'):
    for r in table(path):
        z = r['name_zh']
        if '之' not in z or '《' in z or any(k in z for k in H.ZHI_KEEP):
            continue
        n = re.sub(r'之(王旗|三色旗|旗)$', r'\1', z) if OWNER_ZHI.search(z) else z
        put(path, r, 'name_zh', n.replace('之', '的'), 'Z')

# ---------------------------------------------------------------- report and save
print(f'{SES}: {sum(stats.values())} cells changed')
for k, v in sorted(stats.items()):
    print(f'  {k:<32} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
