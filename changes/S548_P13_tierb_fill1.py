"""S548 - P13-1: Tier B prevalence fill, part 1 (S547 D4 b; classes M and D of notes/review/s547/tierb_classes.csv).

Scope: the 39 modern polities of class M (62 axis gaps) and the 48 ruled-apart polities of class D in West Asia, North Africa,
Central Asia and East Europe (125 gaps). Rules as P11 (standards §7.1-7.5): one row per band, a new row only where a value
crosses a band, the crossing dated `circa`; census figures in share_pct/share_year; bands from the literature `probable`;
rows cut to the polity's spans; home scope only (none of these polities held colonies).

Choices (the D numbers of the report; switches below):
  D1  Conversion rule (standards v1.88 §7.1): reference crossings per region for the Islamisation of the caliphate's lands
      (Bulliet's curves; Vryonis for Anatolia), the Turkic tribes' dated conversions, the Christianisation of the Rus' and the
      Safavid conversion of Iran; disputed readings named in the notes.
  D2  Egypt before the Ayyubids: a new term *Copts* for the Coptic-speaking Egyptians; Arabic-speaking Egyptians counted with
      the Arabs (as the modern rows do).
  D3  The pre-Islamic kingdoms of Bactria, Kabul and Gandhara (Greco-Bactrians to the Turk Shahis): grouping bands (Iranian
      peoples, Indo-Aryan peoples; Bactrian, Gandhari; Buddhism, Iranian religions), as the Kushan rows of Tier A.
  D4  Pontus and Pergamon: religion only; the Parthian Empire left unassessed (as the Seleucid and Sasanian empires, S543 D3).
  D5  Stored-row fixes: the Hotaks in Iran (1722-1729) and the Durrani language row (Pashto predominant over Kashmir, the
      Punjab and Herat).
  D6  Democratic Kampuchea's religion and the Mongolian People's Republic after the purge of 1937-1939 left unassessed (as
      Albania after 1967).
  D7  Kingdom of Yemen: Shafi'i Sunnis majority, Zaydis major, as the Yemen Arab Republic's rows.
Run from the repo root:  python changes/S548_P13_tierb_fill1.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S548'
DRY = '--dry' in sys.argv
D2_COPTS = True
D3_CENTRAL_ASIA_EARLY = True
D4_PONTUS_PERGAMON_RELIGION = True
D5_FIXES = True

d = Data('.', session=SES)
A = d.t['polity_attributes']
SPAN = collections.defaultdict(list)
for s in d.t['spans']:
    SPAN[s['polity_id']].append((int(s['start']), int(s['end']) if s['end'] else None))
BANDS = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal']
cnt = collections.Counter()
touched = set()
skipped = []
C = 'circa'

# =============================================================== sources
SRC = [
    ('enwiki_s548_demography', 'English Wikipedia: "Islamization of Iran", "Spread of Islam", "Islamization of Egypt", "Copts", '
     '"Coptic language", "Christianity in Egypt", "Islamization of Anatolia", "Christianization of Kievan Rus\'", "Conversion of '
     'Iran to Shia Islam", "Kara-Khanid Khanate", "Golden Horde", "Grand Duchy of Lithuania", "Demographics of Lithuania", "1923 '
     'Lithuanian census", "Kingdom of Yemen", "Shia Islam in Yemen", "Languages of Switzerland", "Religion in Switzerland", '
     '"Kingdom of Serbia", "Demographics of Greece", "Independent State of Croatia", "Bactria", "Gandhara", "Hephthalites", '
     '"Alchon Huns", "Nezak Huns", "Turk Shahis", "Tokhara Yabghus", "Samanid Empire", "Sultanate of Rum", "Vandal Kingdom", '
     '"Ptolemaic Kingdom", "Mahdist State", "Regency of Algiers", "Hotak dynasty", "Durrani Empire", "Emirate of Bukhara", '
     '"Khanate of Kokand" (with their references)', 'https://en.wikipedia.org/wiki/Spread_of_Islam', '2026-12-16',
     'Read through the MediaWiki pages; the figures quoted in the notes come from these articles'),
    ('vryonis_1971', 'Speros Vryonis Jr., The Decline of Medieval Hellenism in Asia Minor and the Process of Islamization from the '
     'Eleventh through the Fifteenth Century (University of California Press, 1971)', '', '2026-12-16',
     'The Anatolian crossings: Christians the larger part under the Seljuks of Rum, Muslims the majority in the 14th century and '
     'about nine-tenths in the Ottoman registers of 1520-1535 (Barkan); read through enwiki "Islamization of Anatolia"'),
    ('el_leithy_2005', 'Tamer el-Leithy, "Coptic Culture and Conversion in Medieval Cairo, 1293-1524 A.D." (PhD dissertation, '
     'Princeton University, 2005)', '', '2026-12-16',
     'The later reading of Egypt\'s conversion (a Christian majority into the Mamluk period); read through enwiki "Copts" and '
     '"Islamization of Egypt"; named as the dissenting view, not followed'),
    ('abisaab_2004', 'Rula Jurdi Abisaab, Converting Persia: Religion and Power in the Safavid Empire (I. B. Tauris, 2004)', '',
     '2026-12-16', 'The pace of the Safavid conversion: Twelver Shiism the faith of most Iranians by the end of the 16th century '
     'and of nearly all by the late 17th; read through enwiki "Safavid conversion of Iran to Shia Islam"'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
W = 'enwiki;enwiki_s548_demography'
S = lambda *k: ';'.join(('enwiki', 'enwiki_s548_demography') + k)
BUL = S('bulliet_1979')

if D2_COPTS:
    d.add_term('ethnic_groups', id='eth.copt', en='Copt', zh='科普特人', parent='eth.afro_asiatic_peoples',
               note_en='The Egyptians who kept the Coptic language and Church; used where Coptic was still spoken (to the Fatimids); '
               'Arabic-speaking Egyptians are counted with the Arabs',
               note_zh='保留科普特语与科普特教会的埃及人；用于科普特语仍通行的时期（至法蒂玛王朝）；说阿拉伯语的埃及人计入阿拉伯人',
               level='people', wikidata='Q146744', source=W)
    cnt['terms'] += 1


# =============================================================== helpers (as S541-S546)
def bounds(pid):
    a = min(s for s, _ in SPAN[pid]); ends = [e for _, e in SPAN[pid]]
    return a, (None if None in ends else max(ends))


def yrs(r, pid):
    a, b = bounds(pid)
    return (int(r['start']) if r['start'] else a, int(r['end']) if r['end'] else (b if b is not None else 9999))


def stored(pid, att, val, s, e):
    for r in A:
        if r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] in BANDS and not r['scope']:
            a, b = yrs(r, pid)
            if not (b <= s or a >= e) or (a, b) == (s, e):
                return r
    return None


def add(pid, att, val, band, s=None, e=None, *, note, pct='', year='', cert='probable', src=W, sp='', ep=''):
    """One prevalence row, cut to the polity's spans (a row over a gap becomes one row per span)."""
    a0, b0 = bounds(pid)
    s1 = a0 if s is None else s
    e1 = b0 if e is None else e
    for ss, se in sorted(SPAN[pid]):
        lo = max(s1, ss)
        hi = (e1 if se is None else (se if e1 is None else min(e1, se)))
        if hi is not None and hi < lo:
            continue
        if hi is not None and hi == lo and not (s1 == e1):
            continue                                  # a shared boundary year only
        hit = stored(pid, att, val, lo, 9999 if hi is None else hi)
        if hit:
            skipped.append((pid, att, val, band, lo, hi, f'stored {hit["role"]} {hit["start"]}-{hit["end"]}')); continue
        f = dict(note_en=note[0], note_zh=note[1])
        if cert:
            f['certainty'] = cert
        if pct and (year == '' or lo <= int(year) <= (9999 if hi is None else hi)):
            f.update(share_pct='%g' % float(pct), share_year=year)
        if sp and lo == s1:
            f['start_precision'] = sp
        if ep and hi == e1:
            f['end_precision'] = ep
        d.add_attribute(pid, att, val, band, source=src, start=lo, end='' if hi is None else hi, **f)
        touched.add((pid, att)); cnt[att] += 1


def row(pid, att, val, role, start=None):
    rs = [r for r in A if r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] == role
          and (start is None or r['start'] == str(start))]
    assert len(rs) == 1, (pid, att, val, role, start, len(rs))
    return rs[0]


def setrow(r, *, reason, src=None, **fields):
    """Change any column of a stored row, key columns included (as S539's helper)."""
    src = src or r['source'] or 'enwiki'
    d._need(src, 'set_attribute'); d._check_sources(src)
    ch = []
    for k, v in fields.items():
        assert k in r and k != 'polity_id', k
        v = str(v)
        if r[k] != v:
            ch.append(f'{k} {r[k] or "∅"} -> {v or "∅"}'); r[k] = v
    if ch:
        d._touch('polity_attributes')
        d._note('set_attribute', r['polity_id'], f'{d.label(r["polity_id"])}: {r["attribute"]} {r["value_id"]}: ' + '; '.join(ch)
                + f' ({reason})', src)
        touched.add((r['polity_id'], r['attribute'])); cnt['fixed'] += 1


LIT = ('; band from the literature', '；依文献估计')
lit = lambda en, zh: (en + LIT[0], zh + LIT[1])
CONV = ('; band from the conversion curve of the region', '；依该地区的改宗曲线估计')
conv = lambda en, zh: (en + CONV[0], zh + CONV[1])
PX = ('; band from the share of the people (no census asked the first language)', '；依该民族的人口比例估计（人口普查未问母语）')
px = lambda en, zh: (en + PX[0], zh + PX[1])
CATH = lit('Catholics, nearly the whole population; the Jews of the towns a small part', '天主教徒，几乎为全体人口；城镇犹太人占很小一部分')
SUNNI_ALL = lit('Sunni Muslims, nearly the whole population', '逊尼派穆斯林，几乎为全体人口')

# ===================================================================================== class M: modern polities (62 gaps)
# --- Caribbean, Europe
add('P01051', 'language', 'lang.spanish', 'predominant', note=lit('Spanish, the first language of almost all Cubans', '西班牙语，几乎全体古巴人的母语'))
SW = S('swiss_fso_census')
add('P01431', 'language', 'lang.german', 'majority', src=SW, note=lit(
    'German (the Swiss German dialects), about seven-tenths; the first federal census (1850) counted the languages',
    '德语（瑞士德语方言），约占十分之七；1850年第一次联邦人口普查开始统计语言'))
add('P01431', 'language', 'lang.french', 'major', src=SW, note=lit(
    'French and the Franco-Provençal dialects of the western cantons, a fifth to a quarter',
    '西部各州的法语与法兰克-普罗旺斯方言，占五分之一至四分之一'))
add('P01431', 'language', 'lang.italian', 'small', src=SW, note=lit(
    'Italian of Ticino and the Italian valleys of the Grisons', '提契诺州与格劳宾登州意大利语山谷的意大利语'))
add('P01431', 'religion', 'rel.protestantism', 'majority', src=SW, note=lit(
    'Reformed Protestants, about three-fifths (57.8% at the census of 1900)', '归正宗新教徒，约占五分之三（1900年人口普查占57.8%）'))
add('P01431', 'religion', 'rel.catholicism', 'major', src=SW, note=lit(
    'Catholics of the Catholic cantons, about two-fifths', '天主教各州的天主教徒，约占五分之二'))
add('P01082', 'language', 'lang.german', 'predominant', note=lit(
    'German (Austro-Bavarian and Alemannic dialects), the first language of about 95 per cent; Croats and Hungarians of the '
    'Burgenland, Slovenes of Carinthia and Czechs of Vienna the rest',
    '德语（奥地利-巴伐利亚与阿勒曼尼方言），约95%人口的母语；其余为布尔根兰的克罗地亚人与匈牙利人、克恩滕的斯洛文尼亚人及维也纳的捷克人'))
add('P01114', 'language', 'lang.hungarian', 'predominant', note=lit(
    'Hungarian, the first language of over nine-tenths after the expulsion of most Germans', '匈牙利语，大部分德意志人被驱逐后为十分之九以上人口的母语'))
add('P01078', 'language', 'lang.lithuanian', 'predominant', pct=83.9, year=1923, cert='', note=(
    'Lithuanian, 83.9% by language at the census of 1923 (the Klaipėda Region not counted)',
    '立陶宛语，1923年人口普查按语言计占83.9%（未计克莱佩达地区）'))
add('P01078', 'language', 'lang.yiddish', 'small', note=lit(
    'Yiddish, of the Jews (7.6% at the census of 1923)', '意第绪语，犹太人的语言（1923年人口普查犹太人占7.6%）'))
for pid in ('P00907', 'P00923', 'P00956', 'P02218', 'P02219'):
    add(pid, 'religion', 'rel.catholicism', 'predominant', note=CATH)
add('P00953', 'language', 'lang.serbo_croatian', 'predominant', note=lit(
    'Serbian, the first language of the Serbs (87% at the census of 1866); Romanian of the Vlachs of the north-east and Romani '
    'the rest', '塞尔维亚语，塞尔维亚人的母语（1866年人口普查占87%）；其余为东北部弗拉赫人的罗马尼亚语与罗姆语'))
add('P00953', 'religion', 'rel.eastern_orthodoxy', 'predominant', note=lit(
    'Orthodox Christians, nearly the whole population after the Muslims left the towns (1830s-1867)',
    '东正教徒，穆斯林离开城镇（1830年代—1867年）之后几乎为全体人口'))
GR_L = lit('Greek, the first language of the great majority; Arvanitika in Attica and Boeotia, and Turkish, Slavic and Ladino in the '
           'lands gained in 1881 and 1913 before the exchanges of the 1920s',
           '希腊语，绝大多数人口的母语；阿提卡与维奥蒂亚有阿尔巴尼亚方言（阿尔瓦尼提卡语），1881年与1913年所得领土在1920年代人口交换之前另有土耳其语、斯拉夫语与拉迪诺语')
GR_R = lit('Orthodox Christians; the Muslims of the lands gained in 1913 (until the exchange of 1923) and of Western Thrace, and the '
           'Jews of Thessaloniki, a small part', '东正教徒；1913年所得领土的穆斯林（至1923年人口交换）、西色雷斯的穆斯林与塞萨洛尼基的犹太人占很小一部分')
for pid in ('P00979', 'P01090'):
    add(pid, 'language', 'lang.greek', 'predominant', note=GR_L)
    add(pid, 'religion', 'rel.eastern_orthodoxy', 'predominant', note=GR_R)
add('P02222', 'language', 'lang.serbo_croatian', 'predominant', note=lit(
    'Croatian and Serbian (Serbo-Croatian), of the Croats, Serbs and Bosnian Muslims; German of the Danube Swabians a small part',
    '克罗地亚语与塞尔维亚语（塞尔维亚-克罗地亚语），克罗地亚人、塞尔维亚人与波斯尼亚穆斯林的语言；多瑙河施瓦本人的德语占很小一部分'))
add('P02222', 'religion', 'rel.catholicism', 'majority', note=lit(
    'Catholics (the Croats and Germans), a little over half of 6.3 million', '天主教徒（克罗地亚人与德意志人），630万人中略过半数'))
add('P02222', 'religion', 'rel.eastern_orthodoxy', 'major', note=lit(
    'Orthodox Serbs, about three-tenths at the state\'s founding, reduced by murder, expulsion and forced conversion',
    '东正教塞尔维亚人，建国时约占十分之三，因屠杀、驱逐与强迫改宗而减少'))
add('P02222', 'religion', 'rel.islam', 'minor', note=lit('Bosnian Muslims, about a tenth', '波斯尼亚穆斯林，约占十分之一'))
add('P01118', 'language', 'lang.albanian', 'predominant', note=lit(
    'Albanian, the first language of about 98% (Albanians 98% at the census of 1989)', '阿尔巴尼亚语，约98%人口的母语（1989年人口普查阿尔巴尼亚人占98%）'))
add('P01117', 'language', 'lang.bulgarian', 'predominant', note=lit(
    'Bulgarian, of the Bulgarians (87.9% at the census of 1965)', '保加利亚语，保加利亚人的语言（1965年人口普查占87.9%）'))
add('P01117', 'language', 'lang.turkish', 'small', note=lit(
    'Turkish, of the Turks (9.5% at the census of 1965)', '土耳其语，土耳其人的语言（1965年人口普查占9.5%）'))

# --- Africa
SOM_L = lit('Somali, the first language of almost everyone (Northern Somali and Maay)', '索马里语，几乎全体人口的母语（北索马里语与马伊语）')
add('P01162', 'language', 'lang.somali', 'predominant', note=SOM_L)
add('P01162', 'religion', 'rel.sunni_islam', 'predominant', note=lit('Sunni Muslims (Shafi\'i), nearly the whole population',
                                                                     '逊尼派穆斯林（沙斐仪派），几乎为全体人口'))
add('P01224', 'religion', 'rel.sunni_islam', 'predominant', note=lit('Sunni Muslims (Shafi\'i), nearly the whole population',
                                                                     '逊尼派穆斯林（沙斐仪派），几乎为全体人口'))
add('P01164', 'language', 'lang.malagasy', 'predominant', note=lit(
    'Malagasy, spoken throughout the island and the first language of almost everyone', '马达加斯加语，通行全岛，几乎全体人口的母语'))
for val, band, en, zh in [('lang.gikuyu', 'minor', 'Gikuyu, of the Kikuyu (about 17%)', '基库尤语，基库尤人的语言（约17%）'),
                          ('lang.luhya', 'minor', 'Luhya, of the Luhya (about 14%)', '卢希亚语，卢希亚人的语言（约14%）'),
                          ('lang.kalenjin', 'minor', 'Kalenjin, of the Kalenjin (about 13%)', '卡伦金语，卡伦金人的语言（约13%）'),
                          ('lang.dholuo', 'minor', 'Dholuo, of the Luo (about 11%)', '卢奥语，卢奥人的语言（约11%）'),
                          ('lang.kamba', 'minor', 'Kamba, of the Kamba (about 10%)', '坎巴语，坎巴人的语言（约10%）')]:
    add('P01193', 'language', val, band, note=px(en, zh))
add('P01180', 'language', 'lang.mende', 'major', note=px('Mende, of the Mende of the south (about three-tenths)', '门德语，南部门德人的语言（约十分之三）'))
add('P01180', 'language', 'lang.temne', 'major', note=px('Temne, of the Temne of the north (about three-tenths)', '滕姆尼语，北部滕姆尼人的语言（约十分之三）'))
add('P01148', 'ethnic_group', 'eth.arab', 'predominant', note=lit(
    'Tunisians, Arabic-speaking (Berber speakers about 1%); the French and Italian settlers, leaving after independence, a small part',
    '突尼斯人，说阿拉伯语（柏柏尔语使用者约1%）；独立后陆续离开的法国与意大利移民占很小一部分'))
add('P01148', 'language', 'lang.arabic', 'predominant', note=lit('Tunisian Arabic', '突尼斯阿拉伯语'))
add('P01148', 'religion', 'rel.sunni_islam', 'predominant', note=lit('Sunni Muslims (Maliki); the European settlers and the Jews a small part',
                                                                     '逊尼派穆斯林（马立克派）；欧洲移民与犹太人占很小一部分'))
add('P01222', 'language', 'lang.arabic', 'predominant', note=lit(
    'Libyan Arabic; the Berber of the Nafusa Mountains, Zuwara and the Tuareg a small part', '利比亚阿拉伯语；奈富塞山区、祖瓦拉与图阿雷格人的柏柏尔语占很小一部分'))
add('P01222', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims (Maliki), nearly the whole population; the Ibadi Berbers of the Nafusa Mountains a small part',
    '逊尼派穆斯林（马立克派），几乎为全体人口；奈富塞山区的伊巴德派柏柏尔人占很小一部分'))
add('P01009', 'ethnic_group', 'eth.bambara', 'major', note=lit(
    'Bambara of Ségou and Kaarta, the largest of the conquered peoples', '塞古与卡尔塔的班巴拉人，被征服民族中人数最多者'))
add('P01009', 'ethnic_group', 'eth.fula', 'major', note=lit(
    'Fula of Masina and the Futanke settlers from Futa Toro', '马西纳的富拉尼人与来自富塔托罗的富坦克移民'))
add('P01009', 'religion', 'rel.sunni_islam', 'major', note=lit(
    'Muslims: the Futanke, the Fula of Masina and the Soninke traders', '穆斯林：富坦克人、马西纳的富拉尼人与索宁克商人'))
add('P01009', 'religion', 'rel.bambara_religion', 'major', note=lit(
    'The Bambara religion of the countryside of Ségou and Kaarta, resisting forced conversion', '塞古与卡尔塔乡村的班巴拉宗教，抵制强迫改宗'))

# --- Asia
add('P01558', 'religion', 'rel.chinese_folk_religion', 'predominant', src='enwiki;yang_1961', note=lit(
    'Chinese folk religion of the Cantonese and Zhuang peasants and boatmen: the shared cult of ancestors and local gods',
    '粤人与壮族农民、船民的中国民间信仰：共同的祖先与地方神灵崇拜'))
add('P01542', 'religion', 'rel.chinese_folk_religion', 'predominant', src='enwiki;yang_1961', note=lit(
    'Chinese folk religion of the Hakka and Gan peasants of the Jiangxi-Fujian base: the shared cult of ancestors and local gods',
    '赣闽根据地客家与赣语农民的中国民间信仰：共同的祖先与地方神灵崇拜'))
add('P01540', 'ethnic_group', 'eth.han', 'major', note=lit(
    'Han of western Yunnan, holding a third of the military and most civil posts', '滇西的汉族，担任三分之一的武职与大部分文职'))
add('P01540', 'ethnic_group', 'eth.hui', 'minor', note=lit(
    'Hui Muslims of Dali and the western prefectures, the core of the rising', '大理与滇西各府的回族穆斯林，起义的核心'))
add('P01540', 'language', 'lang.mandarin', 'majority', note=lit(
    'Southwestern Mandarin of the Han and Hui; Bai and Yi of the hills', '汉族与回族的西南官话；山区有白语与彝语'))
add('P01540', 'religion', 'rel.chinese_folk_religion', 'majority', src='enwiki;yang_1961', note=lit(
    'Chinese folk religion of the Han and the Bai (the cults of ancestors and the village gods)', '汉族与白族的中国民间信仰（祖先与村寨本主崇拜）'))
add('P01540', 'religion', 'rel.sunni_islam', 'minor', note=lit('Sunni Muslims, the Hui', '逊尼派穆斯林，即回族'))
add('P01092', 'language', 'lang.mongolian', 'predominant', note=lit(
    'Mongolian (Khalkha and the other Mongol dialects); Kazakh of Bayan-Ölgii a small part', '蒙古语（喀尔喀及其他蒙古方言）；巴彦乌列盖的哈萨克语占很小一部分'))
add('P01092', 'religion', 'rel.vajrayana_buddhism', 'predominant', 1924, 1937, ep=C, note=lit(
    'Tibetan Buddhists: some 100,000 lamas in the monasteries in the 1920s; after the purge of 1937-1939 not assessed',
    '藏传佛教徒：1920年代寺院中约有10万喇嘛；1937—1939年清洗之后未作评估'))
add('P01124', 'ethnic_group', 'eth.lao', 'majority', note=lit(
    'Lao of the Mekong valley (Lao Loum), about half or more; the Khmu and other upland peoples and the Hmong the rest',
    '湄公河谷的老族（老龙族），约占一半或以上；其余为克木人等山地民族与苗族'))
add('P01124', 'language', 'lang.lao', 'majority', note=lit('Lao, of the Lao and as the common tongue of the valleys', '老挝语，老族的语言，也是河谷地区的通用语'))
add('P01124', 'religion', 'rel.theravada_buddhism', 'majority', note=lit(
    'Theravada Buddhists, the Lao and the other lowland Tai; the upland peoples followed their own religions',
    '上座部佛教徒，即老族与其他平原傣泰民族；山地民族信奉本民族宗教'))
KH_E = lit('Khmer, about nine-tenths; Chinese, Vietnamese and Cham the rest', '高棉人，约占十分之九；其余为华人、越南人与占族')
KH_L = lit('Khmer, the first language of about nine-tenths', '高棉语，约十分之九人口的母语')
KH_R = lit('Theravada Buddhists, the Khmer; the Cham Muslims and the Chinese a small part', '上座部佛教徒，即高棉人；占族穆斯林与华人占很小一部分')
add('P01145', 'ethnic_group', 'eth.khmer', 'predominant', note=KH_E)
for pid in ('P01145', 'P01226', 'P01250', 'P01647'):
    add(pid, 'language', 'lang.khmer', 'predominant', note=KH_L)
for pid in ('P01145', 'P01226'):
    add(pid, 'religion', 'rel.theravada_buddhism', 'predominant', note=KH_R)
add('P01647', 'religion', 'rel.theravada_buddhism', 'predominant', note=lit(
    'Theravada Buddhists: the people\'s faith, tolerated again from 1979 and restored as the state religion in 1989',
    '上座部佛教徒：民众的信仰，1979年起重获容许，1989年恢复为国教'))
add('P01646', 'ethnic_group', 'eth.tagalog', 'major', note=lit(
    'Tagalogs of central and southern Luzon, the core of the revolution', '吕宋中南部的他加禄人，革命的核心'))
add('P01646', 'ethnic_group', 'eth.visayan', 'major', note=lit(
    'Visayans (Cebuano, Hiligaynon, Waray), joined to the republic in 1898-1899', '米沙鄢人（宿务人、希利盖农人、瓦赖人），1898—1899年加入共和国'))
add('P01646', 'language', 'lang.tagalog', 'major', note=lit('Tagalog, of the Tagalogs', '他加禄语，他加禄人的语言'))
add('P01646', 'language', 'lang.cebuano', 'major', note=lit('Cebuano and the other Visayan languages', '宿务语及其他米沙鄢语言'))

# --- West Asia
add('P01070', 'language', 'lang.azerbaijani', 'majority', note=lit(
    'Azerbaijani, of the Azerbaijanis; Armenian, Russian and the Caucasian languages the rest', '阿塞拜疆语，阿塞拜疆人的语言；其余为亚美尼亚语、俄语与高加索诸语言'))
add('P01072', 'language', 'lang.georgian', 'majority', note=lit(
    'Georgian, of the Georgians; Armenian, Russian, Azerbaijani and Ossetian the rest', '格鲁吉亚语，格鲁吉亚人的语言；其余为亚美尼亚语、俄语、阿塞拜疆语与奥塞梯语'))
add('P01081', 'ethnic_group', 'eth.arab', 'predominant', note=lit(
    'Yemeni Arabs; the Jews (about 50,000, most of whom left in 1949-1950) a small part', '也门阿拉伯人；犹太人（约5万人，大多于1949—1950年离开）占很小一部分'))
add('P01081', 'religion', 'rel.sunni_islam', 'majority', note=lit(
    'Shafi\'i Sunnis of Tihama and Lower Yemen, about three-fifths (enwiki\'s article on the kingdom gives the Zaydis 55%)',
    '提哈马与下也门的沙斐仪派逊尼派穆斯林，约占五分之三（英文维基“也门王国”条目称宰德派占55%）'))
add('P01081', 'religion', 'rel.zaydi_islam', 'major', note=lit(
    'Zaydi Shias of the northern highlands, about two-fifths', '北部高原的宰德派什叶派穆斯林，约占五分之二'))
add('P01100', 'ethnic_group', 'eth.arab', 'majority', note=lit(
    'Arabs, about three-quarters to four-fifths', '阿拉伯人，约占四分之三至五分之四'))
add('P01100', 'ethnic_group', 'eth.kurdish', 'minor', note=lit(
    'Kurds of the northern provinces, about a sixth', '北部各省的库尔德人，约占六分之一'))
add('P01100', 'religion', 'rel.shia_islam', 'majority', note=lit(
    'Shia Muslims, a little over half; the Christians and the Jews (about 120,000 before the exodus of 1950-1951) a small part',
    '什叶派穆斯林，略过半数；基督徒与犹太人（1950—1951年大迁徙前约12万人）占很小一部分'))
add('P01100', 'religion', 'rel.sunni_islam', 'major', note=lit(
    'Sunni Muslims, Arabs and Kurds, about two-fifths', '逊尼派穆斯林，包括阿拉伯人与库尔德人，约占五分之二'))
add('P01215', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims (Shafi\'i), nearly the whole population', '逊尼派穆斯林（沙斐仪派），几乎为全体人口'))

# ===================================================================================== class D: ruled apart (125 gaps)
# ---------------------------------------------------------------- North Africa
# Ptolemaic Egypt (ethnic group, religion)
add('P00108', 'ethnic_group', 'eth.ancient_egyptian', 'predominant', note=lit(
    'Egyptians, the Demotic-speaking people of the Nile valley; the "Hellenes" of the tax registers (Greek and other settlers and '
    'their descendants) about a sixth in the Fayum, fewer elsewhere (Clarysse and Thompson), and the Jews of Alexandria a small part',
    '埃及人，尼罗河谷说世俗体埃及语的民众；税册中的“希腊人”（希腊等外来移民及其后裔）在法尤姆约占六分之一，其他地区更少（克拉里斯与汤普森），亚历山大的犹太人占很小一部分'))
add('P00108', 'religion', 'rel.ancient_egyptian_religion', 'predominant', note=lit(
    'The Egyptian temple cults of the people; the Greek gods, Sarapis and Judaism of the settlers a small part',
    '民众的埃及神庙崇拜；移民的希腊诸神、萨拉皮斯崇拜与犹太教占很小一部分'))
# Egypt under the Tulunids, Ikhshidids and Fatimids (D2: Copts for the Coptic-speaking Egyptians)
if D2_COPTS:
    EG_ARAB = ('Arabs: the Arab settlers and the Arabic-speaking Muslim Egyptians, and the Arabs of Syria; Arabic-speaking Egyptians '
               'counted with the Arabs, as in the modern rows', '阿拉伯人：阿拉伯移民与说阿拉伯语的埃及穆斯林，及叙利亚的阿拉伯人；说阿拉伯语的埃及人计入阿拉伯人，与现代各行一致')
    EG_COPT = ('Copts: the Egyptians who still spoke Coptic, Christians for the most part, following the band of the Coptic language',
               '科普特人：仍说科普特语的埃及人，多为基督徒，与科普特语的比例档一致')
    for pid in ('P00354', 'P00407'):
        add(pid, 'ethnic_group', 'eth.arab', 'major', note=lit(*EG_ARAB))
        add(pid, 'ethnic_group', 'eth.copt', 'major', note=lit(*EG_COPT))
    add('P00385', 'ethnic_group', 'eth.berber', 'majority', 909, 968, note=lit(
        'Berbers of Ifriqiya and the central Maghrib (the Kutama, the Fatimids\' army)', '伊夫里基亚与中马格里布的柏柏尔人（库塔马部落，法蒂玛王朝的军队）'))
    add('P00385', 'ethnic_group', 'eth.arab', 'major', 909, 968, note=lit(
        'Arabs and the Arabic-speaking townsmen of Ifriqiya (Kairouan, Mahdia) and Sicily', '伊夫里基亚（凯鲁万、马赫迪耶）与西西里的阿拉伯人及说阿拉伯语的城镇居民'))
    add('P00385', 'ethnic_group', 'eth.arab', 'majority', 969, None, note=lit(*EG_ARAB))
    add('P00385', 'ethnic_group', 'eth.copt', 'major', 969, None, note=lit(*EG_COPT))
EG_LATE = lit('Arabic-speaking Egyptians and Syrians, the Copts included (Coptic no longer spoken in Lower Egypt)',
              '说阿拉伯语的埃及人与叙利亚人，含科普特人（下埃及已不说科普特语）')
add('P00590', 'ethnic_group', 'eth.arab', 'predominant', note=EG_LATE)
add('P02256', 'ethnic_group', 'eth.arab', 'predominant', note=lit(
    'Egyptians, Arabic-speaking (the Copts included)', '埃及人，说阿拉伯语（含科普特人）'))
add('P02256', 'language', 'lang.arabic', 'predominant', note=lit('Egyptian and Sa\'idi Arabic', '埃及阿拉伯语与上埃及阿拉伯语'))
add('P02256', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims, about nine-tenths; the Copts the rest', '逊尼派穆斯林，约占十分之九；其余为科普特人'))
# The Maghrib
add('P00478', 'ethnic_group', 'eth.berber', 'majority', note=lit(
    'Berbers: the Sanhaja of the Sahara, the Masmuda and Zenata of Morocco and the western Maghrib', '柏柏尔人：撒哈拉的桑哈贾人，摩洛哥与西马格里布的马斯穆达人与扎纳塔人'))
add('P00478', 'ethnic_group', 'eth.arab', 'major', 1086, None, note=lit(
    'Andalusis (the Arabic-speaking Muslims of al-Andalus, after 1086) and the Arabs of the Maghrib towns',
    '安达卢斯人（1086年之后安达卢斯说阿拉伯语的穆斯林）与马格里布城镇的阿拉伯人'))
add('P00478', 'religion', 'rel.sunni_islam', 'predominant', note=conv(
    'Sunni Muslims (Maliki); the Mozarab Christians of al-Andalus (many deported to Morocco in 1126) and the Jews a small part',
    '逊尼派穆斯林（马立克派）；安达卢斯的莫萨拉布基督徒（1126年多被迁往摩洛哥）与犹太人占很小一部分'))
add('P00513', 'ethnic_group', 'eth.berber', 'majority', note=lit(
    'Berbers: the Masmuda of the Atlas, the Zenata and the Sanhaja of the Maghrib', '柏柏尔人：阿特拉斯山区的马斯穆达人，马格里布的扎纳塔人与桑哈贾人'))
add('P00513', 'ethnic_group', 'eth.arab', 'major', note=lit(
    'Arabs: the Hilali and Sulaymi tribes of Ifriqiya, the towns, and the Andalusis (1147-1229)',
    '阿拉伯人：伊夫里基亚的希拉勒与苏莱姆部落、城镇居民，及安达卢斯人（1147—1229年）'))
add('P00513', 'religion', 'rel.sunni_islam', 'predominant', note=conv(
    'Sunni Muslims under the Almohad doctrine; the last Christians of the Maghrib and al-Andalus converted, left or were deported',
    '奉穆瓦希德教义的逊尼派穆斯林；马格里布与安达卢斯最后的基督徒或改宗、或离开、或被迁徙'))
add('P01416', 'ethnic_group', 'eth.arab', 'majority', note=lit(
    'Arabic-speaking Algerians of the plains and towns, about two-thirds', '平原与城镇说阿拉伯语的阿尔及利亚人，约占三分之二'))
add('P01416', 'ethnic_group', 'eth.berber', 'major', note=lit(
    'Berbers (Kabyles, Shawiya, the Mzab and the Saharan peoples), following the band of the Berber language',
    '柏柏尔人（卡比尔人、沙维亚人、姆扎卜人与撒哈拉诸民族），与柏柏尔语的比例档一致'))
add('P01416', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims (Maliki; the Ibadis of the Mzab); the Jews of the towns a small part', '逊尼派穆斯林（马立克派；姆扎卜有伊巴德派）；城镇犹太人占很小一部分'))
add('P01041', 'ethnic_group', 'eth.arab', 'majority', note=lit(
    'Sudanese Arabs of the Nile valley, Kordofan and the Baggara of the west; the Beja, Nubians, Fur and Nuba the rest',
    '尼罗河谷、科尔多凡的苏丹阿拉伯人与西部的巴加拉人；其余为贝贾人、努比亚人、富尔人与努巴人'))
add('P01041', 'language', 'lang.arabic', 'majority', note=lit(
    'Sudanese Arabic; Beja, Nobiin, Fur and the Nuba languages the rest', '苏丹阿拉伯语；其余为贝贾语、诺比因语、富尔语与努巴诸语言'))
add('P01041', 'religion', 'rel.sunni_islam', 'majority', note=lit(
    'Sunni Muslims of the north, centre and west; the Nuba and the southern peoples held their own religions',
    '北部、中部与西部的逊尼派穆斯林；努巴人与南方诸民族信奉本民族宗教'))
# The Vandals (409-429 in Hispania, 429-534 in Africa)
add('P00210', 'ethnic_group', 'eth.hispano_roman', 'predominant', 409, 428, note=lit(
    'Hispano-Romans of Gallaecia and Baetica', '加莱西亚与贝提卡的希斯帕诺-罗马人'))
add('P00210', 'ethnic_group', 'eth.romance_peoples', 'majority', 429, None, note=lit(
    'Romano-Africans, the Latin-speaking provincials of Africa (no specific term in the vocabulary; the grouping is kept)',
    '罗马-阿非利加人，阿非利加行省说拉丁语的居民（词表无专门术语；保留分组）'))
add('P00210', 'ethnic_group', 'eth.berber', 'major', 429, None, note=lit(
    'Mauri (Berbers) of the kingdom\'s interior and borderlands', '王国内地与边区的摩尔人（柏柏尔人）'))
add('P00210', 'language', 'lang.latin', 'predominant', 409, 428, note=lit('Latin of Hispania', '希斯帕尼亚的拉丁语'))
add('P00210', 'language', 'lang.latin', 'majority', 429, None, note=lit('Latin of the African towns and estates', '阿非利加城镇与庄园的拉丁语'))
add('P00210', 'language', 'lang.berber', 'major', 429, None, note=lit('Berber of the Mauri', '摩尔人的柏柏尔语'))
add('P00210', 'religion', 'rel.catholicism', 'majority', note=lit(
    'Nicene (Catholic) Christians, persecuted by the Arian kings; Donatists and the traditional religion of the Mauri the rest',
    '尼西亚派（大公教会）基督徒，遭阿里乌派国王迫害；其余为多纳图派与摩尔人的传统宗教'))

# ---------------------------------------------------------------- West Asia: Islamic dynasties
add('P00350', 'ethnic_group', 'eth.iranian_peoples', 'predominant', note=lit(
    'Iranian peoples: the Persians of Sistan, Kerman and Fars and the Baluch (the grouping is kept)', '伊朗诸民族：锡斯坦、克尔曼与法尔斯的波斯人及俾路支人（保留分组）'))
add('P00350', 'language', 'lang.iranian', 'predominant', note=lit(
    'Iranian languages: New Persian and the dialects of Sistan and Fars (the branch is the value)', '伊朗诸语言：新波斯语及锡斯坦与法尔斯的方言（以语支作取值）'))
add('P00350', 'religion', 'rel.sunni_islam', 'major', 861, 880, ep=C, src=BUL, note=conv(
    'Muslims, about two-fifths in the mid-9th century on Bulliet\'s curve for Iran; Kharijites strong in Sistan',
    '穆斯林，按布列特对伊朗的曲线，9世纪中叶约占五分之二；锡斯坦的哈瓦利吉派势力强'))
add('P00350', 'religion', 'rel.sunni_islam', 'majority', 880, None, sp=C, src=BUL, note=conv(
    'Muslims, over half from about 880 (Bulliet)', '穆斯林，约880年起过半（布列特）'))
add('P00350', 'religion', 'rel.zoroastrianism', 'major', 861, 950, ep=C, src=BUL, note=conv(
    'Zoroastrians, still a large part of the rural population', '琐罗亚斯德教徒，仍占乡村人口的很大部分'))
add('P00350', 'religion', 'rel.zoroastrianism', 'minor', 950, None, sp=C, src=BUL, note=conv(
    'Zoroastrians, declining in the 10th century', '琐罗亚斯德教徒，10世纪趋于减少'))
# Sultanate of Rum (Anatolia; Vryonis)
VRY = S('vryonis_1971')
add('P00493', 'ethnic_group', 'eth.romaioi', 'major', src=VRY, note=lit(
    'Greek-speaking Romans (Rum) of the Anatolian towns and villages, the largest group under the early sultans',
    '安纳托利亚城镇与乡村说希腊语的罗马人（鲁姆人），苏丹统治早期人数最多'))
add('P00493', 'ethnic_group', 'eth.turkoman', 'major', src=VRY, note=lit(
    'Turkomans, the Oghuz tribes who settled the plateau, with the Turkish garrisons and townsmen', '突厥曼人，定居高原的乌古斯部落，及突厥驻军与城镇居民'))
add('P00493', 'ethnic_group', 'eth.armenian', 'minor', src=VRY, note=lit(
    'Armenians of the east and of Cilicia\'s borderlands', '东部与奇里乞亚边区的亚美尼亚人'))
add('P00493', 'language', 'lang.ancient_greek', 'major', src=VRY, note=lit('Medieval Greek', '中古希腊语'))
add('P00493', 'language', 'lang.ottoman_turkish', 'major', src=VRY, note=lit('Old Anatolian Turkish', '古安纳托利亚突厥语'))
add('P00493', 'language', 'lang.armenian', 'minor', src=VRY, note=lit('Armenian', '亚美尼亚语'))
add('P00493', 'religion', 'rel.christianity', 'majority', src=VRY, note=conv(
    'Christians: Greek Orthodox, Armenians and Syriacs, still the larger part under the Seljuks of Rum (Vryonis)',
    '基督徒：希腊正教徒、亚美尼亚人与叙利亚人，在罗姆塞尔柱治下仍占多数（弗里奥尼斯）'))
add('P00493', 'religion', 'rel.sunni_islam', 'minor', 1077, 1150, ep=C, src=VRY, note=conv(
    'Muslims, the Turkish settlers and the first converts', '穆斯林，突厥移民与最早的改宗者'))
add('P00493', 'religion', 'rel.sunni_islam', 'major', 1150, None, sp=C, src=VRY, note=conv(
    'Muslims, a fifth and more from the mid-12th century', '穆斯林，12世纪中叶起占五分之一以上'))
# Syria and Upper Mesopotamia
add('P01915', 'ethnic_group', 'eth.arab', 'majority', note=lit(
    'Arabs and the Arabic-speaking people of the Aleppo region; Armenians and Turkomans the rest', '阿勒颇地区的阿拉伯人与说阿拉伯语的居民；其余为亚美尼亚人与突厥曼人'))
add('P01915', 'language', 'lang.arabic', 'majority', note=lit(
    'Arabic; Syriac in the villages and Armenian in the north', '阿拉伯语；乡村有叙利亚语，北部有亚美尼亚语'))
add('P01915', 'religion', 'rel.islam', 'major', src=BUL, note=conv(
    'Muslims, Sunnis and Shias (Aleppo itself largely Shia), near half on the Syrian curve', '穆斯林，逊尼派与什叶派（阿勒颇城以什叶派为主），按叙利亚曲线接近半数'))
add('P01915', 'religion', 'rel.christianity', 'major', src=BUL, note=conv(
    'Christians: Syriac Orthodox, Melkites and Armenians', '基督徒：叙利亚正教徒、默基特派与亚美尼亚人'))
add('P00518', 'ethnic_group', 'eth.arab', 'majority', note=lit(
    'Arabs and the Arabic-speaking people of Mosul, the Jazira and Aleppo', '摩苏尔、贾兹拉与阿勒颇的阿拉伯人及说阿拉伯语的居民'))
add('P00518', 'ethnic_group', 'eth.kurdish', 'minor', note=lit('Kurds of the mountains north and east of Mosul', '摩苏尔以北与以东山区的库尔德人'))
add('P00518', 'language', 'lang.arabic', 'majority', note=lit('Arabic', '阿拉伯语'))
add('P00518', 'language', 'lang.kurdish', 'minor', note=lit('Kurdish', '库尔德语'))
add('P00518', 'religion', 'rel.islam', 'major', src=BUL, note=conv(
    'Muslims, Sunni for the most part, near half on the curve for Syria and the Jazira', '穆斯林，多为逊尼派，按叙利亚与贾兹拉的曲线接近半数'))
add('P00518', 'religion', 'rel.christianity', 'major', src=BUL, note=conv(
    'Christians: Syriac Orthodox and the Church of the East in the Jazira and Mosul, Armenians of Edessa', '基督徒：贾兹拉与摩苏尔的叙利亚正教徒与东方教会，埃德萨的亚美尼亚人'))
add('P00541', 'ethnic_group', 'eth.arab', 'predominant', note=lit(
    'Arabic-speaking Egyptians, Syrians, Yemenis and the Arabs of the Jazira (the Copts included); Kurds and Turks of the army a small part',
    '说阿拉伯语的埃及人、叙利亚人、也门人与贾兹拉的阿拉伯人（含科普特人）；军中的库尔德人与突厥人占很小一部分'))
add('P00541', 'language', 'lang.arabic', 'predominant', note=lit(
    'Arabic; Coptic in Upper Egypt, Syriac in the villages and Kurdish in the north a small part', '阿拉伯语；上埃及的科普特语、乡村的叙利亚语与北部的库尔德语占很小一部分'))
add('P00541', 'religion', 'rel.sunni_islam', 'majority', src=BUL, note=conv(
    'Sunni Muslims: most Egyptians by 1200 (Bulliet), about half in Syria; Ismailis, Nusayris, Twelvers and Zaydis a small part',
    '逊尼派穆斯林：至1200年已占埃及人的大部分（布列特），叙利亚约占一半；伊斯玛仪派、努赛里派、十二伊玛目派与宰德派占很小一部分'))
add('P00541', 'religion', 'rel.christianity', 'major', src=S('bulliet_1979', 'el_leithy_2005'), note=conv(
    'Christians: Copts, Syriacs, Melkites and Armenians, a quarter or so (a later Coptic decline is argued by el-Leithy)',
    '基督徒：科普特人、叙利亚人、默基特派与亚美尼亚人，约占四分之一（艾勒-莱西认为科普特人的减少更晚）'))
# Iran, Azerbaijan, Iraq (12th-15th centuries)
IR_ETH = lit('Iranian peoples (Persians, Azeri-speaking Iranians, Kurds and others), not counted apart in the sources (the grouping is kept)',
             '伊朗诸民族（波斯人、说阿塞里语的伊朗人、库尔德人等），史料未分别计数（保留分组）')
IR_LANG = lit('Iranian languages (Persian, Old Azari, Kurdish); the branch is the value', '伊朗诸语言（波斯语、古阿塞里语、库尔德语）；以语支作取值')
add('P00524', 'ethnic_group', 'eth.iranian_peoples', 'majority', note=IR_ETH)
add('P00524', 'ethnic_group', 'eth.oghuz_turk', 'minor', note=lit(
    'Oghuz Turks settling Azerbaijan and Arran (the Turkicisation of Azerbaijan under way)', '定居阿塞拜疆与阿兰的乌古斯突厥人（阿塞拜疆的突厥化正在进行）'))
add('P00524', 'language', 'lang.iranian', 'majority', note=IR_LANG)
add('P00524', 'language', 'lang.oghuz', 'minor', note=lit('Oghuz Turkic', '乌古斯突厥语'))
add('P00524', 'religion', 'rel.sunni_islam', 'majority', src=BUL, note=conv(
    'Sunni Muslims, the larger part of the Muslims of Iran until the Safavids; Shias and the Armenian Christians of Arran the rest',
    '逊尼派穆斯林，萨法维王朝之前占伊朗穆斯林的较大部分；其余为什叶派与阿兰的亚美尼亚基督徒'))
add('P00638', 'ethnic_group', 'eth.arab', 'major', note=lit('Arabs of Iraq', '伊拉克的阿拉伯人'))
add('P00638', 'ethnic_group', 'eth.iranian_peoples', 'major', note=IR_ETH)
add('P00638', 'language', 'lang.arabic', 'major', note=lit('Arabic of Iraq', '伊拉克的阿拉伯语'))
add('P00638', 'language', 'lang.iranian', 'major', note=IR_LANG)
add('P00638', 'religion', 'rel.islam', 'predominant', src=BUL, note=conv(
    'Muslims, Sunnis and Shias (the Shias of southern Iraq); Christians of the Church of the East, Armenians and Jews a small part',
    '穆斯林，逊尼派与什叶派（伊拉克南部为什叶派）；东方教会基督徒、亚美尼亚人与犹太人占很小一部分'))
add('P00672', 'ethnic_group', 'eth.turkoman', 'major', note=lit('Turkomans of the Qara Qoyunlu and allied tribes', '黑羊部落及其联盟部落的突厥曼人'))
add('P00672', 'ethnic_group', 'eth.iranian_peoples', 'major', note=IR_ETH)
add('P00672', 'ethnic_group', 'eth.armenian', 'minor', note=lit('Armenians of the Lake Van region', '凡湖地区的亚美尼亚人'))
add('P00672', 'language', 'lang.azerbaijani', 'major', note=lit('Azerbaijani Turkish', '阿塞拜疆突厥语'))
add('P00672', 'language', 'lang.iranian', 'major', note=IR_LANG)
add('P00672', 'language', 'lang.armenian', 'minor', note=lit('Armenian', '亚美尼亚语'))
add('P00672', 'religion', 'rel.islam', 'majority', src=S('vryonis_1971'), note=conv(
    'Muslims, Sunnis and Shias', '穆斯林，逊尼派与什叶派'))
add('P00672', 'religion', 'rel.oriental_orthodoxy', 'minor', note=lit(
    'The Armenian Apostolic Church of the Armenians', '亚美尼亚人的亚美尼亚使徒教会'))
add('P00674', 'ethnic_group', 'eth.iranian_peoples', 'majority', 1467, None, note=IR_ETH)
add('P00674', 'ethnic_group', 'eth.turkoman', 'minor', 1467, None, note=lit('Turkomans of the Aq Qoyunlu and allied tribes', '白羊部落及其联盟部落的突厥曼人'))
add('P00674', 'language', 'lang.iranian', 'majority', 1467, None, note=IR_LANG)
add('P00674', 'language', 'lang.azerbaijani', 'minor', 1467, None, note=lit('Azerbaijani Turkish', '阿塞拜疆突厥语'))
add('P00674', 'religion', 'rel.islam', 'majority', 1396, 1467, src=S('vryonis_1971'), note=conv(
    'Muslims of Diyarbakır and the Jazira; Armenian and Syriac Christians the rest', '迪亚巴克尔与贾兹拉的穆斯林；其余为亚美尼亚与叙利亚基督徒'))
add('P00674', 'religion', 'rel.islam', 'predominant', 1467, None, src=BUL, note=conv(
    'Muslims, after the conquest of western Iran and Iraq (1467-1469)', '穆斯林，征服伊朗西部与伊拉克（1467—1469年）之后'))
# Safavid and Afsharid Iran (Abisaab)
ABI = S('abisaab_2004')
for pid in ('P00761', 'P00879'):
    add(pid, 'ethnic_group', 'eth.iranian_peoples', 'majority', note=lit(
        'Iranian peoples (Persians, Kurds, Lurs, Gilaks and others), not counted apart (the grouping is kept)',
        '伊朗诸民族（波斯人、库尔德人、卢尔人、吉兰人等），未分别计数（保留分组）'))
    add(pid, 'ethnic_group', 'eth.turkic', 'major', note=lit(
        'Turkic peoples: Azerbaijanis, the Qizilbash and Afshar tribes and the Turkmen; no single people is counted apart',
        '突厥诸民族：阿塞拜疆人、红头军与阿夫沙尔部落及土库曼人；无单一民族的分别计数'))
    add(pid, 'language', 'lang.iranian', 'majority', note=lit(
        'Persian and the other Iranian languages; the branch is the value', '波斯语及其他伊朗语言；以语支作取值'))
    add(pid, 'language', 'lang.azerbaijani', 'major', note=lit('Azerbaijani Turkic and the Turkic of the tribes', '阿塞拜疆突厥语与各部落的突厥语'))
add('P00761', 'religion', 'rel.twelver_islam', 'minor', 1501, 1520, ep=C, src=ABI, note=conv(
    'Twelver Shias of Qom, Kashan and Sabzevar and the Qizilbash, before the forced conversions', '库姆、卡尚、萨卜泽瓦尔的十二伊玛目派与红头军，强迫改宗之前'))
add('P00761', 'religion', 'rel.twelver_islam', 'major', 1520, 1580, sp=C, ep=C, src=ABI, note=conv(
    'Twelver Shias, spreading under Ismail I and Tahmasp', '十二伊玛目派，伊斯玛仪一世与塔赫玛斯普时期扩展'))
add('P00761', 'religion', 'rel.twelver_islam', 'majority', 1580, 1680, sp=C, ep=C, src=ABI, note=conv(
    'Twelver Shias, the faith of most Iranians by the end of the 16th century (Abisaab)', '十二伊玛目派，16世纪末为大多数伊朗人的信仰（阿比萨卜）'))
add('P00761', 'religion', 'rel.twelver_islam', 'predominant', 1680, None, sp=C, src=ABI, note=conv(
    'Twelver Shias, nearly all Iranians by the late 17th century', '十二伊玛目派，17世纪末几乎为全体伊朗人'))
add('P00761', 'religion', 'rel.sunni_islam', 'majority', 1501, 1580, ep=C, src=ABI, note=conv(
    'Sunni Muslims, the faith of most Iranians in 1501', '逊尼派穆斯林，1501年大多数伊朗人的信仰'))
add('P00761', 'religion', 'rel.sunni_islam', 'major', 1580, 1680, sp=C, ep=C, src=ABI, note=conv(
    'Sunni Muslims, in retreat', '逊尼派穆斯林，逐渐减少'))
add('P00761', 'religion', 'rel.sunni_islam', 'minor', 1680, None, sp=C, src=ABI, note=conv(
    'Sunni Muslims: Kurds, Baluch and the Afghans of Kandahar and Herat', '逊尼派穆斯林：库尔德人、俾路支人与坎大哈、赫拉特的阿富汗人'))
add('P00879', 'religion', 'rel.twelver_islam', 'majority', src=ABI, note=conv(
    'Twelver Shias, the faith of most Iranians', '十二伊玛目派，大多数伊朗人的信仰'))
add('P00879', 'religion', 'rel.sunni_islam', 'major', 1736, 1747, src=ABI, note=conv(
    'Sunni Muslims: the Afghans, Kurds, Baluch and Turkmen of Nader\'s empire', '逊尼派穆斯林：纳迪尔帝国的阿富汗人、库尔德人、俾路支人与土库曼人'))
add('P00879', 'religion', 'rel.sunni_islam', 'minor', 1747, None, src=ABI, note=conv(
    'Sunni Muslims: the Turkmen and Kurdish tribes of Shahrukh\'s Khorasan', '逊尼派穆斯林：沙哈鲁统治下呼罗珊的土库曼与库尔德部落'))
# Hellenistic Anatolia (D4): religion only; the Parthian Empire left unassessed
if D4_PONTUS_PERGAMON_RELIGION:
    add('P00112', 'religion', 'rel.anatolian_polytheism', 'majority', note=lit(
        'The temple cults of Pontus and Cappadocia (Ma at Comana, Men Pharnakou, Anaitis), served by temple estates',
        '本都与卡帕多细亚的神庙崇拜（科马纳的马女神、法尔纳克之门神、阿奈提斯），由神庙领地供养'))
    add('P00111', 'religion', 'rel.ancient_greek_polytheism', 'majority', note=lit(
        'The Greek cults of the cities (Athena, Zeus, Asclepius) with the Anatolian cults of the interior (Cybele, Men)',
        '各城市的希腊崇拜（雅典娜、宙斯、阿斯克勒庇俄斯）及内地的安纳托利亚崇拜（库柏勒、门神）'))

# ---------------------------------------------------------------- Central Asia: Bactria, Kabul, Gandhara before Islam (D3)
if D3_CENTRAL_ASIA_EARLY:
    IR_BAC = lit('Iranian peoples: Bactrians and Sogdians (no specific term for the Bactrians; the grouping is kept)',
                 '伊朗诸民族：巴克特里亚人与粟特人（巴克特里亚人无专门术语；保留分组）')
    IA_GAN = lit('Indo-Aryan peoples of Gandhara and the Kabul valley (no specific people attested; the grouping is kept)',
                 '犍陀罗与喀布尔河谷的印度-雅利安诸民族（无具体民族可考；保留分组）')
    IRREL = lit('Iranian religions: the Mazdean and local cults of Bactria and Sogdiana (the Oxus god, Nana, fire temples)',
                '伊朗宗教：巴克特里亚与粟特的马兹达崇拜与地方崇拜（阿姆河神、娜娜女神、火庙）')
    add('P00114', 'ethnic_group', 'eth.iranian_peoples', 'majority', note=IR_BAC)
    add('P00114', 'religion', 'rel.iranian_religions', 'majority', note=IRREL)
    add('P00174', 'ethnic_group', 'eth.iranian_peoples', 'major', note=IR_BAC)
    add('P00174', 'ethnic_group', 'eth.indo_aryan', 'major', note=IA_GAN)
    add('P00174', 'language', 'lang.bactrian', 'major', note=lit('Bactrian', '巴克特里亚语'))
    add('P00174', 'language', 'lang.gandhari', 'major', note=lit('Gandhari, the Prakrit of Gandhara', '犍陀罗语，犍陀罗地区的俗语'))
    add('P00174', 'religion', 'rel.buddhism', 'major', note=lit(
        'Buddhists of Gandhara and Bactria (Faxian\'s monasteries)', '犍陀罗与巴克特里亚的佛教徒（法显所见诸寺）'))
    add('P00174', 'religion', 'rel.iranian_religions', 'major', note=IRREL)
    add('P01777', 'ethnic_group', 'eth.iranian_peoples', 'major', 385, 460, ep=C, note=IR_BAC)
    add('P01777', 'ethnic_group', 'eth.indo_aryan', 'major', 385, 460, ep=C, note=IA_GAN)
    add('P01777', 'ethnic_group', 'eth.indo_aryan', 'majority', 460, None, sp=C, note=lit(
        'Indo-Aryan peoples of Gandhara, the Punjab and Kashmir (and Malwa, about 500-530), after the conquest of Gandhara '
        '(the grouping is kept)', '征服犍陀罗之后犍陀罗、旁遮普与克什米尔（约500—530年还有摩腊婆）的印度-雅利安诸民族（保留分组）'))
    add('P01777', 'language', 'lang.bactrian', 'major', 385, 460, ep=C, note=lit('Bactrian', '巴克特里亚语'))
    add('P01777', 'language', 'lang.gandhari', 'major', 385, 460, ep=C, note=lit('Gandhari', '犍陀罗语'))
    add('P01777', 'language', 'lang.indo_aryan', 'majority', 460, None, sp=C, note=lit(
        'Indo-Aryan vernaculars (Gandhari and the Prakrits of the Punjab); the branch is the value', '印度-雅利安诸方言（犍陀罗语与旁遮普的俗语）；以语支作取值'))
    add('P01777', 'religion', 'rel.buddhism', 'major', note=lit(
        'Buddhists of the Kabul valley and Gandhara, persecuted under Mihirakula', '喀布尔河谷与犍陀罗的佛教徒，摩酰逻矩罗时期遭迫害'))
    add('P01777', 'religion', 'rel.iranian_religions', 'major', 385, 460, ep=C, note=IRREL)
    add('P01777', 'religion', 'rel.hinduism', 'major', 460, None, sp=C, note=lit(
        'Hindu cults of the plains (Shaivism, Vaishnavism, the Sun)', '平原地区的印度教崇拜（湿婆派、毗湿奴派、太阳神）'))
    add('P00211', 'ethnic_group', 'eth.iranian_peoples', 'majority', note=IR_BAC)
    add('P00211', 'language', 'lang.iranian', 'majority', note=lit(
        'Iranian languages: Bactrian and Sogdian; the branch is the value', '伊朗诸语言：巴克特里亚语与粟特语；以语支作取值'))
    add('P00211', 'religion', 'rel.buddhism', 'major', note=lit('Buddhists of Tokharistan', '吐火罗斯坦的佛教徒'))
    add('P00211', 'religion', 'rel.iranian_religions', 'major', note=IRREL)
    add('P01786', 'ethnic_group', 'eth.indo_aryan', 'major', note=IA_GAN)
    add('P01786', 'ethnic_group', 'eth.iranian_peoples', 'major', note=lit(
        'Iranian peoples of Zabul and the Kabul highlands (the grouping is kept)', '扎布尔与喀布尔高地的伊朗诸民族（保留分组）'))
    add('P01786', 'language', 'lang.indo_aryan', 'major', note=lit('Indo-Aryan vernaculars of Kapisa and Gandhara; the branch is the value', '迦毕试与犍陀罗的印度-雅利安诸方言；以语支作取值'))
    add('P01786', 'language', 'lang.bactrian', 'major', note=lit('Bactrian of Zabul and the north', '扎布尔与北部的巴克特里亚语'))
    add('P01786', 'religion', 'rel.buddhism', 'major', note=lit(
        'Buddhists: Kapisa had over a hundred monasteries (Xuanzang)', '佛教徒：迦毕试有百余座寺院（玄奘）'))
    add('P01786', 'religion', 'rel.hinduism', 'major', note=lit(
        'Hindu cults (deva temples in Xuanzang\'s Kapisa; Shiva and Surya in Zabul)', '印度教崇拜（玄奘所记迦毕试的天祠；扎布尔的湿婆与苏利耶）'))
    add('P00264', 'ethnic_group', 'eth.turkic', 'majority', note=lit(
        'Turkic peoples: the ten tribes (On Ok) and the other Turkic nomads, not counted apart; the Sogdian towns the rest',
        '突厥诸民族：十箭部落及其他突厥游牧民，未分别计数；其余为粟特城镇居民'))
    add('P00264', 'religion', 'rel.tengrism', 'majority', note=lit(
        'The cult of Tengri of the Turkic tribes', '突厥部落的腾格里崇拜'))
    add('P00270', 'ethnic_group', 'eth.iranian_peoples', 'majority', note=IR_BAC)
    add('P00270', 'language', 'lang.bactrian', 'majority', note=lit('Bactrian', '巴克特里亚语'))
    add('P00270', 'religion', 'rel.buddhism', 'major', note=lit(
        'Buddhists (Hinayana, Hyecho; the Nava Vihara of Balkh)', '佛教徒（小乘，慧超；巴尔赫的新寺）'))
    add('P00270', 'religion', 'rel.iranian_religions', 'major', note=IRREL)
    add('P00288', 'ethnic_group', 'eth.indo_aryan', 'majority', note=IA_GAN)
    add('P00288', 'language', 'lang.indo_aryan', 'majority', note=lit(
        'Indo-Aryan vernaculars of Gandhara and the Kabul valley; the branch is the value', '犍陀罗与喀布尔河谷的印度-雅利安诸方言；以语支作取值'))
    add('P00288', 'religion', 'rel.buddhism', 'major', note=lit('Buddhists (Hyecho; Fondukistan)', '佛教徒（慧超；丰杜基斯坦）'))
    add('P00288', 'religion', 'rel.hinduism', 'major', note=lit(
        'Hindu cults (the Gardez Ganesha, Shaiva shrines)', '印度教崇拜（加德兹的象头神像、湿婆神祠）'))

# ---------------------------------------------------------------- Central Asia: Islamic dynasties
TAJ = lit('Tajiks: the Persian-speaking settled people of Transoxiana and Khorasan (Tajik in the sources), the Sogdians being Persianised',
          '塔吉克人：河中与呼罗珊说波斯语的定居居民（史料称塔吉克），粟特人正在波斯化')
add('P00329', 'ethnic_group', 'eth.tajik', 'majority', note=TAJ)
add('P00329', 'language', 'lang.persian', 'majority', note=lit(
    'New Persian; Sogdian and Khwarazmian still spoken in parts', '新波斯语；部分地区仍说粟特语与花剌子模语'))
add('P00329', 'religion', 'rel.sunni_islam', 'majority', src=BUL, note=conv(
    'Sunni Muslims, over half from about 880 on the Iranian curve; Zoroastrians, Christians, Manichaeans and Buddhists the rest',
    '逊尼派穆斯林，按伊朗曲线约880年起过半；其余为琐罗亚斯德教徒、基督徒、摩尼教徒与佛教徒'))
add('P00336', 'ethnic_group', 'eth.turkic', 'majority', note=lit(
    'Turkic peoples: the Karluk, Chigil, Yaghma and the Turkicised townsmen of Kashgar, not counted apart; the Saka of Khotan (from 1006) the rest',
    '突厥诸民族：葛逻禄、处月、样磨及喀什噶尔突厥化的城镇居民，未分别计数；其余为和田的塞人（1006年起）'))
add('P00336', 'language', 'lang.karakhanid', 'majority', note=lit(
    'Khaqani Turkic; Khotanese Saka in Khotan', '哈卡尼突厥语；和田说和田塞语'))
add('P00336', 'religion', 'rel.tengrism', 'majority', 942, 960, ep=C, note=lit(
    'The Turks\' traditional religion before the mass conversion of 960', '960年集体改宗之前突厥人的传统宗教'))
add('P00336', 'religion', 'rel.sunni_islam', 'majority', 960, None, sp=C, note=conv(
    'Sunni Muslims after the conversion of the Turks (960); Buddhists of Khotan until its conquest (1006) and the Nestorians of '
    'Semirechye the rest', '突厥人改宗（960年）之后的逊尼派穆斯林；其余为和田被征服（1006年）前的佛教徒与七河的聂斯脱利派'))
add('P01367', 'ethnic_group', 'eth.tajik', 'majority', note=TAJ)
add('P01367', 'ethnic_group', 'eth.turkic', 'major', note=lit(
    'Turkic peoples: the Kara-Khanid tribes and their settled followers, not counted apart', '突厥诸民族：喀喇汗部落及其定居追随者，未分别计数'))
add('P01367', 'language', 'lang.persian', 'majority', note=lit('Persian of the settled people', '定居居民的波斯语'))
add('P01367', 'language', 'lang.karakhanid', 'major', note=lit('Khaqani Turkic', '哈卡尼突厥语'))
add('P01367', 'religion', 'rel.sunni_islam', 'predominant', src=BUL, note=conv(
    'Sunni Muslims (Hanafi), four-fifths and more by the 11th century', '逊尼派穆斯林（哈乃斐派），11世纪已占五分之四以上'))
add('P00515', 'ethnic_group', 'eth.turkic', 'majority', note=lit(
    'Turkic peoples of Semirechye and Kashgaria (Karluk, Kangli, Kara-Khanid townsmen), not counted apart; the Khitan a small part',
    '七河与喀什噶尔的突厥诸民族（葛逻禄、康里、喀喇汗城镇居民），未分别计数；契丹人占很小一部分'))
add('P00515', 'language', 'lang.karakhanid', 'majority', note=lit('Khaqani Turkic and the other Turkic speech', '哈卡尼突厥语及其他突厥语'))
add('P00515', 'religion', 'rel.sunni_islam', 'majority', note=conv(
    'Sunni Muslims of the towns and tribes; Buddhists, Nestorians and the Khitan cults the rest', '城镇与部落的逊尼派穆斯林；其余为佛教徒、聂斯脱利派与契丹崇拜'))
add('P00492', 'ethnic_group', 'eth.iranian_peoples', 'majority', note=lit(
    'Iranian peoples: Khwarazmians, Tajiks of Khorasan and Transoxiana, Persians of western Iran (the grouping is kept)',
    '伊朗诸民族：花剌子模人、呼罗珊与河中的塔吉克人、伊朗西部的波斯人（保留分组）'))
add('P00492', 'ethnic_group', 'eth.turkic', 'minor', note=lit(
    'Turkic peoples: the Qangli and Kipchak soldiers and the Oghuz of Khorasan, not counted apart', '突厥诸民族：康里与钦察士兵及呼罗珊的乌古斯人，未分别计数'))
add('P00492', 'language', 'lang.iranian', 'majority', note=lit(
    'Iranian languages (Persian, Khwarazmian); the branch is the value', '伊朗诸语言（波斯语、花剌子模语）；以语支作取值'))
add('P00492', 'religion', 'rel.sunni_islam', 'majority', src=BUL, note=conv(
    'Sunni Muslims, the larger part; Shias of western Iran and the Ismailis the rest', '逊尼派穆斯林，占较大部分；其余为伊朗西部的什叶派与伊斯玛仪派'))
add('P00574', 'ethnic_group', 'eth.tajik', 'major', note=TAJ)
add('P00574', 'ethnic_group', 'eth.turkic', 'major', note=lit(
    'Turkic peoples: the Turkicised Mongol tribes, the Uyghurs and the Turks of Kashgaria, not counted apart', '突厥诸民族：突厥化的蒙古部落、回鹘人与喀什噶尔的突厥人，未分别计数'))
add('P00574', 'language', 'lang.persian', 'major', note=lit('Persian of the settled Tajiks', '定居塔吉克人的波斯语'))
add('P00574', 'language', 'lang.chagatai_turkic', 'major', note=lit('Chagatai and the other Turkic speech', '察合台语及其他突厥语'))
add('P00574', 'religion', 'rel.sunni_islam', 'majority', note=conv(
    'Sunni Muslims of Transoxiana and Kashgaria; the nomads converted by the mid-14th century (Tarmashirin, Tughlugh Timur)',
    '河中与喀什噶尔的逊尼派穆斯林；游牧民至14世纪中叶改宗（答儿麻失里、秃黑鲁帖木儿）'))
TAJ2 = lit('Tajiks, the Persian-speaking settled people', '塔吉克人，说波斯语的定居居民')
UZ = lit('Uzbeks and the other Turkic tribes', '乌兹别克人及其他突厥部落')
SUN_CA = conv('Sunni Muslims (Hanafi), nearly the whole population', '逊尼派穆斯林（哈乃斐派），几乎为全体人口')
add('P01791', 'ethnic_group', 'eth.tajik', 'majority', note=TAJ2)
add('P01791', 'ethnic_group', 'eth.turkic', 'major', note=lit(
    'Turkic peoples: the Chagatai tribes (Barlas and others), not counted apart', '突厥诸民族：察合台部落（巴鲁剌思等），未分别计数'))
add('P01791', 'language', 'lang.persian', 'majority', note=lit('Persian', '波斯语'))
add('P01791', 'language', 'lang.chagatai_turkic', 'major', note=lit('Chagatai Turkic', '察合台语'))
add('P01791', 'religion', 'rel.sunni_islam', 'predominant', note=SUN_CA)
add('P00762', 'ethnic_group', 'eth.tajik', 'major', note=TAJ2)
add('P00762', 'ethnic_group', 'eth.uzbek', 'major', note=UZ)
add('P00762', 'language', 'lang.persian', 'major', note=lit('Persian (Tajik) of the towns and the settled villages', '城镇与定居村落的波斯语（塔吉克语）'))
add('P00762', 'language', 'lang.chagatai_turkic', 'major', note=lit('Chagatai (Uzbek) Turkic', '察合台（乌兹别克）突厥语'))
add('P00762', 'religion', 'rel.sunni_islam', 'predominant', note=SUN_CA)
add('P00901', 'ethnic_group', 'eth.uzbek', 'major', note=UZ)
add('P00901', 'ethnic_group', 'eth.tajik', 'major', note=TAJ2)
add('P00901', 'ethnic_group', 'eth.turkmen', 'minor', note=lit('Turkmen of the south-west', '西南部的土库曼人'))
add('P00901', 'language', 'lang.uzbek', 'major', note=lit('Uzbek', '乌兹别克语'))
add('P00901', 'language', 'lang.persian', 'major', note=lit('Persian (Tajik)', '波斯语（塔吉克语）'))
add('P00901', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims (Hanafi); the Jews of Bukhara and the Shia Iranis a small part', '逊尼派穆斯林（哈乃斐派）；布哈拉犹太人与什叶派伊朗裔占很小一部分'))
add('P00863', 'ethnic_group', 'eth.uzbek', 'major', note=lit('Uzbeks (the Sarts of the towns included)', '乌兹别克人（含城镇的萨尔特人）'))
add('P00863', 'ethnic_group', 'eth.tajik', 'major', note=TAJ2)
add('P00863', 'language', 'lang.uzbek', 'major', note=lit('Uzbek; Kyrgyz and Kazakh of the mountains and steppe', '乌兹别克语；山区与草原有吉尔吉斯语与哈萨克语'))
add('P00863', 'language', 'lang.persian', 'major', note=lit('Persian (Tajik)', '波斯语（塔吉克语）'))
add('P00863', 'religion', 'rel.sunni_islam', 'predominant', note=SUN_CA)
# Hotaks and Durranis (D5 fixes the stored language rows)
add('P00862', 'ethnic_group', 'eth.pashtun', 'majority', 1709, 1721, note=lit(
    'Pashtuns (the Ghilji and Durrani tribes) of Kandahar', '坎大哈的普什图人（吉尔扎伊与杜兰尼部落）'))
add('P00862', 'ethnic_group', 'eth.pashtun', 'majority', 1730, None, note=lit(
    'Pashtuns of Kandahar, after the loss of Iran (1729)', '失去伊朗（1729年）之后坎大哈的普什图人'))
add('P00862', 'ethnic_group', 'eth.iranian_peoples', 'majority', 1722, 1729, note=lit(
    'Iranian peoples (Persians and others) of central and southern Iran, held from the fall of Isfahan (1722) to 1729',
    '伊斯法罕陷落（1722年）至1729年所据伊朗中部与南部的伊朗诸民族（波斯人等）'))
add('P00862', 'religion', 'rel.sunni_islam', 'predominant', 1709, 1721, note=lit('Sunni Muslims (Hanafi) of Kandahar', '坎大哈的逊尼派穆斯林（哈乃斐派）'))
add('P00862', 'religion', 'rel.sunni_islam', 'predominant', 1730, None, note=lit('Sunni Muslims (Hanafi) of Kandahar', '坎大哈的逊尼派穆斯林（哈乃斐派）'))
add('P00862', 'religion', 'rel.twelver_islam', 'majority', 1722, 1729, src=S('abisaab_2004'), note=lit(
    'Twelver Shias of the Iranian lands under Hotak rule', '霍塔克统治下伊朗地区的十二伊玛目派'))
add('P00883', 'ethnic_group', 'eth.pashtun', 'major', note=lit('Pashtuns', '普什图人'))
add('P00883', 'ethnic_group', 'eth.tajik', 'major', note=lit('Tajiks and the Persian-speakers of Herat and Kabul', '塔吉克人及赫拉特、喀布尔的波斯语居民'))
add('P00883', 'ethnic_group', 'eth.indo_aryan', 'major', note=lit(
    'Indo-Aryan peoples of Kashmir, the Punjab, Multan and the Derajat (several peoples; the grouping is kept)',
    '克什米尔、旁遮普、木尔坦与德拉贾特的印度-雅利安诸民族（多个民族；保留分组）'))
add('P00883', 'religion', 'rel.sunni_islam', 'majority', note=lit(
    'Sunni Muslims (Hanafi)', '逊尼派穆斯林（哈乃斐派）'))
add('P00883', 'religion', 'rel.hinduism', 'minor', note=lit(
    'Hindus of Kashmir, the Punjab, Multan and the towns', '克什米尔、旁遮普、木尔坦与城镇的印度教徒'))
if D5_FIXES:
    r = row('P00862', 'language', 'lang.pashto', 'predominant')
    setrow(r, end='1721', reason='S548 D5: the Hotaks held central and southern Iran 1722-1729', src='enwiki;enwiki_s548_demography')
    add('P00862', 'language', 'lang.pashto', 'predominant', 1730, None, note=(r['note_en'], r['note_zh']))
    add('P00862', 'language', 'lang.persian', 'majority', 1722, 1729, note=lit(
        'Persian of central and southern Iran (1722-1729)', '伊朗中部与南部的波斯语（1722—1729年）'))
    add('P00862', 'language', 'lang.pashto', 'minor', 1722, 1729, note=lit('Pashto of Kandahar and the Afghan army', '坎大哈与阿富汗军队的普什图语'))
    r = row('P00883', 'language', 'lang.pashto', 'predominant')
    setrow(r, role='major', note_en='Pashto of the Durrani and the other Pashtun tribes; band from the literature',
           note_zh='杜兰尼及其他普什图部落的普什图语；依文献估计',
           reason='S548 D5: the empire held Kashmir, the Punjab, Multan and Persian-speaking Herat and Kabul', src='enwiki;enwiki_s548_demography')
    add('P00883', 'language', 'lang.persian', 'major', note=lit('Persian (Dari) of Herat, Kabul and the Tajiks', '赫拉特、喀布尔与塔吉克人的波斯语（达利语）'))
    add('P00883', 'language', 'lang.indo_aryan', 'major', note=lit(
        'Indo-Aryan languages of Kashmir, the Punjab and Multan (Kashmiri, Punjabi, Saraiki); the branch is the value',
        '克什米尔、旁遮普与木尔坦的印度-雅利安诸语言（克什米尔语、旁遮普语、色拉基语）；以语支作取值'))

# ---------------------------------------------------------------- East Europe
add('P00358', 'ethnic_group', 'eth.rus', 'majority', note=lit(
    'East Slavs (the Rus\' of the sources); the Finnic Chud, Merya and Ves of the north and the Baltic peoples the rest',
    '东斯拉夫人（史料中的罗斯人）；其余为北方的芬兰系楚德人、梅里亚人、维西人及波罗的诸民族'))
add('P00358', 'language', 'lang.old_east_slavic', 'majority', note=lit(
    'Old East Slavic; Finnic and Baltic languages in the north and west', '古东斯拉夫语；北部与西部有芬兰语与波罗的语'))
add('P00358', 'religion', 'rel.slavic_paganism', 'predominant', 882, 988, note=lit(
    'Slavic (and Finnic) paganism before the baptism of Rus\'', '罗斯受洗之前的斯拉夫（及芬兰系）多神教'))
add('P00358', 'religion', 'rel.eastern_orthodoxy', 'major', 988, 1050, ep=C, note=conv(
    'Orthodox Christians of the towns after the baptism of 988', '988年受洗之后城镇的东正教徒'))
add('P00358', 'religion', 'rel.slavic_paganism', 'majority', 988, 1050, ep=C, note=conv(
    'Pagans of the countryside', '乡村的多神教徒'))
add('P00358', 'religion', 'rel.eastern_orthodoxy', 'majority', 1050, None, sp=C, note=conv(
    'Orthodox Christians, the countryside nominally Christian with surviving pagan rites ("dual faith")', '东正教徒，乡村名义上已皈依，异教仪俗犹存（“双重信仰”）'))
add('P00358', 'religion', 'rel.slavic_paganism', 'major', 1050, None, sp=C, note=conv(
    'Pagans of the north-east and the Finnic lands (the risings of the volkhvs, 1024-1071)', '东北部与芬兰系地区的多神教徒（术士起事，1024—1071年）'))
add('P00584', 'language', 'lang.lithuanian', 'majority', 1236, 1345, ep=C, note=lit(
    'Lithuanian, of the Lithuanians (about seven-tenths at the Grand Duchy\'s founding)', '立陶宛语，立陶宛人的语言（大公国建立时约占十分之七）'))
add('P00584', 'language', 'lang.ruthenian', 'major', 1236, 1345, ep=C, note=lit(
    'Ruthenian of the East Slavic lands joined to the Grand Duchy', '并入大公国的东斯拉夫地区的鲁塞尼亚语'))
add('P00584', 'language', 'lang.ruthenian', 'majority', 1345, None, sp=C, note=lit(
    'Ruthenian, of the Ruthenians (about half in the mid-16th century)', '鲁塞尼亚语，鲁塞尼亚人的语言（16世纪中叶约占一半）'))
add('P00584', 'language', 'lang.lithuanian', 'major', 1345, None, sp=C, note=lit(
    'Lithuanian, of the Lithuanians (about a third of some 3 million in the mid-16th century)', '立陶宛语，立陶宛人的语言（16世纪中叶约300万人中占三分之一）'))
add('P00573', 'language', 'lang.cuman', 'majority', note=lit(
    'Kipchak Turkic of the nomads and the towns; Volga Bulgar, Mordvin, Alan, Circassian and Crimean Greek the rest',
    '游牧民与城镇的钦察突厥语；其余为伏尔加保加尔语、莫尔多瓦语、阿兰语、切尔克斯语与克里米亚希腊语'))
add('P00573', 'religion', 'rel.tengrism', 'majority', 1260, 1350, ep=C, note=conv(
    'The steppe religion of the Mongol and Kipchak nomads', '蒙古与钦察游牧民的草原宗教'))
add('P00573', 'religion', 'rel.sunni_islam', 'major', 1260, 1350, ep=C, note=conv(
    'Muslims: the Volga Bulgars, the towns of Khwarazm and the Volga, and the converts at court (Berke)', '穆斯林：伏尔加保加尔人、花剌子模与伏尔加河的城镇，及宫廷改宗者（别儿哥）'))
add('P00573', 'religion', 'rel.sunni_islam', 'majority', 1350, None, sp=C, note=conv(
    'Muslims, the nomads converted under Öz Beg (1313-1341) and his successors', '穆斯林，游牧民在月即别（1313—1341年）及其后继者时期改宗'))

# =============================================================== primary rows (standards §7.5), as S541-S546 (home rows only)
STATUS = {'language': ('official', 'liturgical'), 'ethnic_group': ('ruling',), 'religion': ('official', 'ruling')}


def years(r, pid):
    a, b = yrs(r, pid)
    return b - a + 1


changed_primary = []
for pid, att in sorted(touched):
    rs = [r for r in A if r['polity_id'] == pid and r['attribute'] == att]
    cur = [r for r in rs if r['is_primary'] == 'true']
    if [r for r in rs if r['role'] in STATUS[att]]:
        continue                                      # a status row stays primary (unchanged by this session)
    prevs = [r for r in rs if r['role'] in BANDS and not r['scope']]
    if not prevs:
        continue
    top = min(BANDS.index(r['role']) for r in prevs)
    tops = [r for r in prevs if BANDS.index(r['role']) == top]
    tot = collections.Counter()
    for r in tops:
        tot[r['value_id']] += years(r, pid)
    pct = collections.defaultdict(float)
    for r in tops:
        pct[r['value_id']] = max(pct[r['value_id']], float(r['share_pct'] or 0))
    keep = cur[0]['value_id'] if len(cur) == 1 and cur[0]['role'] == BANDS[top] and not cur[0]['scope'] else ''
    best_val = max(sorted(tot), key=lambda v: (tot[v], v == keep, pct[v]))
    if keep == best_val:
        continue
    new = sorted([r for r in tops if r['value_id'] == best_val], key=lambda r: -years(r, pid))[0]
    for r in rs:
        want = 'true' if r is new else 'false'
        if r['is_primary'] != want:
            setrow(r, is_primary=want, reason='primary row by standards §7.5 after the Tier B fill (S548)')
    changed_primary.append((pid, att, new['value_id'], new['role'], new['start']))

print(f'{SES}: rows {dict(cnt)}; primary set {len(changed_primary)}; skipped {len(skipped)}')
for c in changed_primary:
    print('  primary', c)
for s in skipped:
    print('  skipped', s)


# =============================================================== standards v1.88 (§7.1 conversion) and the version constant
def edit(path, old, new):
    if DRY:
        return
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    assert t.count(old) == 1, (path, old[:60])
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t.replace(old, new))


ST = 'docs/standards.md'
ANCHOR = '- **Home country and empire (v1.86, S544 D2 c):**'
RULE = ('- **Conversion (v1.88, S548 D1):** where a population changed its religion over generations and no count exists, the bands '
        'follow a reference curve for its region: a polity\'s rows take the crossings of the regions that held most of its people, '
        'each dated `circa`, `probable`, with the curve\'s source in the source column and a disputed reading named in the note. '
        '*Islamisation* (the Muslim share; Bulliet 1979 unless another source is named): Iran, Khorasan and Transoxiana — under a '
        'tenth c. 750, a fifth c. 790, half c. 880, four-fifths c. 1050; Iraq — half c. 900; Egypt — half c. 950, four-fifths c. '
        '1200 (el-Leithy and others put a Christian majority into the Mamluk period); Syria and the Jazira — half c. 1150 (the '
        'estimates run from c. 1000 to c. 1200); the Maghrib — four-fifths by c. 900; al-Andalus — half c. 960, four-fifths c. '
        '1100; Anatolia (Vryonis) — a fifth c. 1150, half c. 1300, four-fifths c. 1450 (nine-tenths in the Ottoman registers of '
        '1520–1535). Steppe peoples by their dated conversions: the Kara-Khanid Turks 960, the Golden Horde\'s nomads from Öz Beg '
        '(1313) to c. 1350. *Other conversions* by the same method: Kievan Rus\' — Orthodox a fifth from the baptism of 988 (the '
        'towns), half c. 1050 (the countryside\'s "dual faith"); Safavid Iran (Abisaab) — Twelver Shia a fifth c. 1520, half c. '
        '1580, four-fifths c. 1680. A polity whose lands lie in regions whose weights cannot be judged keeps the axis unassessed. '
        'The ethnic and language axes do not follow the curve; in Egypt before the Ayyubids the Copts (the term *Copt*) follow the '
        'band of the Coptic language, and Arabic-speaking Egyptians are counted with the Arabs.\n')
edit(ST, ANCHOR, RULE + ANCHOR)
edit(ST, "**Status:** **v1.87** (amendments to frozen v1.0) · 2026-12-17", "**Status:** **v1.88** (amendments to frozen v1.0) · 2026-12-17")
edit(ST, "Latest: **v1.87 (S546, Xuhui; S546 D1)**",
     "Latest: **v1.88 (S548, Xuhui; S548 D1)** §7.1 conversion: where no count exists, religion bands follow a reference curve per "
     "region (Islamisation after Bulliet and Vryonis, the steppe conversions, the Rus' and the Safavid conversion), dated `circa`, "
     "`probable`, the source named. Before: **v1.87 (S546, Xuhui; S546 D1)**")
SH = 'docs/standards-history.md'
with open(SH, encoding='utf-8', newline='') as f:
    h = f.read()
anchor = next(l for l in h.split('\n') if l.startswith('→ **v1.87 (S546'))
edit(SH, anchor, anchor + "\n→ **v1.88 (S548, Xuhui; S548 D1)** §7.1: new bullet *Conversion*: religion bands without a count follow "
     "regional reference curves (Islamisation of Iran and Transoxiana, Iraq, Egypt, Syria and the Jazira, the Maghrib, al-Andalus and "
     "Anatolia; the Kara-Khanid and Golden Horde conversions; Kievan Rus'; the Safavid conversion), crossings dated `circa`, rows "
     "`probable`, disputed readings named; Egypt's Copts follow the Coptic language band (new term *Copt*)")
edit('scripts/build.py', "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.34', '1.87', '4.7'",
     "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.34', '1.88', '4.7'")
if not DRY:
    d.save()
