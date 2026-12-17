"""S549 - P13-2: Tier B prevalence fill, part 2 (S547 D4 b; the rest of class D of notes/review/s547/tierb_classes.csv).

Scope: the 58 ruled-apart polities of class D outside West Asia, North Africa, Central Asia and East Europe (done in S548):
Central and South America, Central, South and West Europe, East and West Africa, East, South and Southeast Asia - 155 axis
gaps. Rules as P11 (standards §7.1-7.5) and v1.88 §7.1 *Conversion*: one row per band, a new row only where a value crosses a
band, the crossing dated `circa`; census figures in share_pct/share_year; bands from the literature `probable`; rows cut to
the polity's spans; home scope only (none of these polities held colonies).

Choices (the D numbers of the report; switches below):
  D1  Standards v1.89 (§7.1 *Conversion*, two additions): al-Andalus below half - a tenth c. 800, a fifth c. 900 (Glick's
      reading of Bulliet: the "explosive" conversion under Abd al-Rahman III), for the Emirate and Caliphate of Cordoba; the
      Mongols' second conversion (Tibetan Buddhism from Altan Khan's meeting with the Third Dalai Lama, 1578): a fifth c. 1580,
      half c. 1600, for the Northern Yuan.
  D2  Ancient Macedonia and Thrace: the Antigonid kingdom's language and religion from 301 BCE (Greek lands after Ipsus);
      its ethnic axis and all three axes of the Kingdom of Lysimachus left unassessed (as the ancient ethnic axes, S544 D4).
  D3  Peoples on the move: the Ostrogoths before Italy (454-488) and the Lombards before Italy (510-567) left unassessed.
  D4  (b) The Erhai kingdoms (Nanzhao, Dachanghe, Dayining, Dali): ethnic (Bai and Yi major) and religion (Buddhism and
      Bimoism major; Nanzhao's Buddhism minor before the Azhali kings of the 820s); their language axis left unassessed (no
      term for the Bai language). Balhae ethnic only, `disputed` (Mohe majority, the Goguryeo people (Yemaek) major).
  D5  Andalusis: under the Umayyads of Cordoba the Iberian-descended people (Mozarabs and muwallads) as Hispano-Romans; in
      13th-century Murcia the arabised Andalusis counted with the Arabs, as S548's Almoravid rows.
  D6  Mexico 1821-1823: Indians *major* `disputed` (Humboldt 1808: 41%; Navarro y Noriega 1810: about three-fifths).
Run from the repo root:  python changes/S549_P13_tierb_fill2.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S549'
DRY = '--dry' in sys.argv
D1_CURVES = True
D2_ANTIGONID = True
D4_ERHAI_BALHAE = True
D4_ERHAI_RELIGION = True                       # Xuhui: D4 b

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
    ('enwiki_s549_demography', 'English Wikipedia: "Aztec Empire", "Nahuas", "Population history of Mexico", "New Spain", '
     '"Kingdom of Bohemia", "Hussites", "Utraquism", "Lands of the Bohemian Crown (1526-1648)", "Electorate of Saxony", "Sorbs", '
     '"Adal Sultanate", "Kingdom of Imerina", "Sixteen Kingdoms", "Tibetan Empire", "Balhae", "Nanzhao", "Dali Kingdom", '
     '"Western Xia", "Liao dynasty", "Khitan people", "Northern Yuan", "Gran Colombia", "1872 Brazilian census", '
     '"Peru-Bolivian Confederation", "Indo-Greek Kingdom", "Indo-Scythians", "Indo-Parthian Kingdom", "Western Satraps", '
     '"Hindu Shahis", "Ahom kingdom", "Koch dynasty", "Bahmani Sultanate", "Deccan sultanates", "Golconda Sultanate", '
     '"Arghun dynasty", "Carnatic Sultanate", "Rohilkhand", "Visigothic Kingdom", "Ostrogothic Kingdom", "Kingdom of the '
     'Lombards", "Emirate of Cordoba", "Caliphate of Cordoba", "Mozarabs", "Muwallad", "County of Sicily", "Pagan Kingdom", '
     '"Majapahit", "Mataram Sultanate", "Mali Empire", "Songhai Empire", "Ashanti Empire", "Burgundian Netherlands" (with '
     'their references)', 'https://en.wikipedia.org/wiki/Aztec_Empire', '2026-12-16',
     'Read for the S549 Tier B fill; the figures quoted in the notes come from these articles and the works they cite'),
    ('glick_1979', 'Thomas F. Glick, Islamic and Christian Spain in the Early Middle Ages (Princeton University Press, 1979)', '',
     '2026-12-16', 'Bulliet\'s method applied to al-Andalus: an "explosive" period of conversion under Abd al-Rahman III '
     '(912-961), half the population Muslim about 960 and four-fifths about 1100; the crossings below half (a tenth c. 800, a '
     'fifth c. 900) as read from the same curve (standards v1.89)'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
W = 'enwiki;enwiki_s549_demography'
S = lambda *k: ';'.join(('enwiki', 'enwiki_s549_demography') + k)
GLICK = S('bulliet_1979', 'glick_1979')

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


HAN_FOLK = lit('Chinese folk religion: the cult of ancestors and local gods shared by the population, in which Buddhist and Daoist '
               'practice merged ("diffused religion", C. K. Yang)',
               '中国民间信仰：民众共同的祖先与地方神灵崇拜，佛道实践融于其中（杨庆堃所称的“分散性宗教”）')
YANG = S('yang_1961')
MC = ('Spoken language of the population (Middle Chinese)', '民众的口语（中古汉语）')

# ================================================================================ Central and South America
# Aztec Triple Alliance (1428-1521)
add('P00707', 'ethnic_group', 'eth.nahua_peoples', 'major', note=lit(
    'Nahua peoples of the Basin of Mexico, Morelos, Puebla and Guerrero, the largest people of the tributary provinces but not '
    'shown to be a majority (no count before the Spanish tallies)',
    '墨西哥谷地、莫雷洛斯、普埃布拉与格雷罗的纳瓦诸民族，为各纳贡省份中人数最多的民族，但无从证明过半（西班牙统计之前无人口数）'))
add('P00707', 'ethnic_group', 'eth.mixtec', 'minor', note=lit(
    'Mixtecs of the conquered provinces of Oaxaca; the Otomi, Mazahua and Matlatzinca of the north and west, the Totonacs and '
    'Huastecs of the Gulf and the Zapotecs of the Oaxaca valley the rest (no terms for most of them)',
    '被征服的瓦哈卡各省的米斯特克人；其余为北部与西部的奥托米人、马萨瓦人、马特拉辛卡人，墨西哥湾的托托纳克人与瓦斯特克人，及瓦哈卡谷地的萨波特克人（多数无专门术语）'))
add('P00707', 'language', 'lang.classical_nahuatl', 'major', note=lit(
    'Nahuatl, the language of the Nahua provinces and the lingua franca of the tribute system', '纳瓦特尔语，纳瓦各省的语言，也是纳贡体系的通用语'))
add('P00707', 'language', 'lang.otomanguean', 'major', note=lit(
    'Oto-Manguean languages: Otomi, Mazahua and Matlatzinca, Mixtec and Zapotec (the family is the value)',
    '奥托-曼格诸语言：奥托米语、马萨瓦语与马特拉辛卡语，米斯特克语与萨波特克语（以语系作取值）'))
add('P00707', 'religion', 'rel.american_indigenous', 'predominant', note=lit(
    'Mesoamerican religion: the Nahua cults of Huitzilopochtli, Tlaloc and Quetzalcoatl and the related cults of the subject '
    'peoples (the grouping is kept)', '中美洲宗教：纳瓦人的维齐洛波奇特利、特拉洛克与羽蛇神崇拜，及各属民的相关崇拜（保留分组）'))
# Mexican Empire (1821-1823)
add('P00961', 'ethnic_group', 'eth.indigena', 'major', cert='disputed', note=lit(
    'Indians, 41% in Humboldt\'s estimate for 1808 but about three-fifths in Navarro y Noriega\'s for 1810; the two readings '
    'differ over how many of mixed descent were counted as Indians; prevalence only',
    '印第安人，洪堡对1808年的估计为41%，纳瓦罗-诺列加对1810年的估计约为五分之三；两种说法的分歧在于多少混血者被计为印第安人；仅作人口比例'))
add('P00961', 'ethnic_group', 'eth.mestizo', 'major', note=lit(
    'The castas (mestizos, mulattoes and other people of mixed descent), 39% in Humboldt\'s estimate for 1808; prevalence only',
    '卡斯塔（梅斯蒂索人、穆拉托人及其他混血者），洪堡对1808年的估计为39%；仅作人口比例'))
add('P00961', 'ethnic_group', 'eth.criollo', 'minor', note=lit(
    'Whites, about a fifth (18-20% in the estimates of 1808-1810), nearly all of them American-born; prevalence only',
    '白人约占五分之一（1808—1810年各估计为18%—20%），几乎都生于美洲；仅作人口比例'))
add('P00961', 'language', 'lang.spanish', 'majority', note=lit(
    'Spanish, the first language of the whites, the castas and the hispanised Indians', '西班牙语，白人、卡斯塔与西班牙化印第安人的母语'))
add('P00961', 'language', 'lang.uto_aztecan', 'minor', note=lit(
    'Nahuatl, the largest indigenous language (the family is the value); Maya of Yucatan and Guatemala\'s Mayan languages '
    '(1822-1823), Otomi, Mixtec and Zapotec the rest', '纳瓦特尔语，最大的原住民语言（以语系作取值）；其余为尤卡坦的玛雅语与危地马拉的玛雅诸语言（1822—1823年）、奥托米语、米斯特克语与萨波特克语'))
# Gran Colombia (1819-1831)
NG = ' (New Granada\'s census of 1777-1778: free people of mixed descent 46%, whites 26%, Indians 20%, slaves 8%)'
NGZ = '（新格拉纳达1777—1778年人口普查：自由混血者46%，白人26%，印第安人20%，奴隶8%）'
add('P00960', 'ethnic_group', 'eth.mestizo', 'major', note=lit(
    'Free people of mixed descent (mestizos and the pardos of Venezuela), about two-fifths' + NG + '; prevalence only',
    '混血自由民（梅斯蒂索人与委内瑞拉的帕尔多人），约占五分之二' + NGZ + '；仅作人口比例'))
add('P00960', 'ethnic_group', 'eth.blanco', 'major', note=lit(
    'Whites, about a quarter in each of the three departments' + NG + '; prevalence only', '白人，三个大区中各约占四分之一' + NGZ + '；仅作人口比例'))
add('P00960', 'ethnic_group', 'eth.indigena', 'major', note=lit(
    'Indians, a fifth to a quarter: the majority of highland Ecuador, a fifth of New Granada, a tenth of Venezuela; '
    'prevalence only', '印第安人，约占五分之一至四分之一：厄瓜多尔高地的多数，新格拉纳达的五分之一，委内瑞拉的十分之一；仅作人口比例'))
add('P00960', 'language', 'lang.spanish', 'majority', note=lit(
    'Spanish, the first language of about four-fifths', '西班牙语，约五分之四人口的母语'))
add('P00960', 'language', 'lang.quechuan', 'minor', note=lit(
    'Kichwa of the highland Indians of Ecuador; Wayuu, Nasa and the other languages of New Granada and Venezuela the rest',
    '厄瓜多尔高地印第安人的基丘亚语；其余为新格拉纳达与委内瑞拉的瓦尤语、纳萨语等语言'))
add('P00960', 'religion', 'rel.catholicism', 'predominant', note=lit(
    'Catholics, nearly the whole population', '天主教徒，几乎为全体人口'))
# Empire of Brazil (1822-1889)
add('P00964', 'language', 'lang.portuguese', 'predominant', note=lit(
    'Portuguese, the first language of the free and of most of the enslaved born in Brazil; African languages among the '
    'newly enslaved, Nheengatu in the Amazon and German in the southern colonies the rest',
    '葡萄牙语，自由民及多数巴西出生奴隶的母语；其余为新到奴隶的非洲语言、亚马孙的尼恩加图语与南部移民区的德语'))
add('P00964', 'religion', 'rel.catholicism', 'predominant', pct=99.7, year=1872, cert='', note=(
    'Catholics, 99.7% (9,900,888) at the census of 1872, which classed people only as Catholic or non-Catholic; about four-fifths '
    'of the 29,590 non-Catholics were German immigrants', '天主教徒，1872年人口普查占99.7%（9,900,888人），该次普查只分天主教徒与非天主教徒；29,590名非天主教徒中约五分之四为德意志移民'))
# Peru-Bolivian Confederation (1836-1839)
add('P00981', 'language', 'lang.quechuan', 'majority', note=lit(
    'Quechua, the language of the Indian majority of Peru and of the Bolivian valleys', '克丘亚语，秘鲁印第安人多数与玻利维亚河谷地区的语言'))
add('P00981', 'language', 'lang.spanish', 'major', note=lit(
    'Spanish of the coast, the towns, the whites and the mestizos', '沿海、城镇、白人与梅斯蒂索人的西班牙语'))
add('P00981', 'language', 'lang.aymara', 'minor', note=lit(
    'Aymara of the high plateau of La Paz, Oruro and Puno', '拉巴斯、奥鲁罗与普诺高原的艾马拉语'))
add('P00981', 'religion', 'rel.catholicism', 'predominant', note=lit(
    'Catholics, nearly the whole population', '天主教徒，几乎为全体人口'))

# ================================================================================ Central and West Europe
# Kingdom of Bohemia (870-1749)
add('P00355', 'language', 'lang.czech', 'majority', note=lit(
    'Czech, as the band of the Czechs', '捷克语，与捷克人的比例档一致'))
add('P00355', 'language', 'lang.german', 'major', 1250, None, note=lit(
    'German of the towns and the border regions settled from the 13th century, as the band of the Germans',
    '13世纪起移民的城镇与边区所说的德语，与德意志人的比例档一致'))
add('P00355', 'religion', 'rel.slavic_paganism', 'majority', 870, 949, ep=C, note=lit(
    'The Slavic cults of the countryside, before the Christian faith of the Přemyslid court reached the people',
    '乡村的斯拉夫崇拜，普舍美斯宫廷的基督教信仰尚未普及民众'))
add('P00355', 'religion', 'rel.catholicism', 'major', 870, 949, ep=C, note=lit(
    'Christians: the court of Bořivoj and Wenceslas and the first churches', '基督徒：博日沃伊与瓦茨拉夫的宫廷及最早的教堂'))
add('P00355', 'religion', 'rel.catholicism', 'predominant', 950, 1419, sp=C, note=lit(
    'Catholics, the whole population after the conversion of the countryside; the bishopric of Prague 973',
    '天主教徒，乡村皈依之后为全体人口；973年设布拉格主教区'))
add('P00355', 'religion', 'rel.hussitism', 'majority', 1420, 1620, note=lit(
    'Hussites: the Utraquist church of most Czechs and the Unity of the Brethren (5-10% in the later 16th century, Pekař)',
    '胡斯派：多数捷克人所属的饼酒同领派教会，及弟兄合一会（16世纪后期占5%—10%，佩卡日）'))
add('P00355', 'religion', 'rel.catholicism', 'major', 1420, 1524, ep=C, note=lit(
    'Catholics (sub una): the German towns and borderlands, Plzeň and much of the high nobility',
    '天主教徒（单领派）：德意志城镇与边区、比尔森及大部分高级贵族'))
add('P00355', 'religion', 'rel.catholicism', 'minor', 1525, 1620, sp=C, note=lit(
    'Catholics, 12-15% in the second half of the 16th century (Pekař)', '天主教徒，16世纪后半叶占12%—15%（佩卡日）'))
add('P00355', 'religion', 'rel.protestantism', 'minor', 1525, 1620, sp=C, note=lit(
    'Lutherans (and later Calvinists): the German burghers and the German borderlands; many neo-Utraquists drew near to them',
    '路德宗信徒（后有加尔文宗）：德意志市民与德意志边区；许多新饼酒同领派向其靠拢'))
add('P00355', 'religion', 'rel.catholicism', 'predominant', 1621, None, sp=C, note=lit(
    'Catholics after the re-Catholicisation (the patents of 1624-1627 and the Renewed Land Ordinance); secret Protestants a '
    'small part', '再天主教化之后的天主教徒（1624—1627年诸敕令与《新订邦法》）；秘密新教徒占很小一部分'))
# Electorate of Saxony (1356-1813, 1815-1867)
add('P00659', 'ethnic_group', 'eth.german', 'predominant', note=lit(
    'Germans; the Sorbs of Lusatia (from 1635) a small part', '德意志人；卢萨蒂亚的索布人（1635年起）占很小一部分'))
add('P00659', 'ethnic_group', 'eth.west_slav', 'small', 1635, 1813, note=lit(
    'Sorbs of Upper and Lower Lusatia (no specific term; the grouping is kept); after 1815 most of Lusatia went to Prussia and the '
    'Sorbs of Saxony fell under a twentieth', '上、下卢萨蒂亚的索布人（无专门术语；保留分组）；1815年后卢萨蒂亚大部分划归普鲁士，萨克森的索布人不足二十分之一'))
add('P00659', 'language', 'lang.german', 'predominant', note=lit(
    'German (Upper Saxon and the dialects of the Vogtland and the Erzgebirge)', '德语（上萨克森方言及福格特兰与厄尔士山区方言）'))
add('P00659', 'language', 'lang.west_slavic', 'small', 1635, 1813, note=lit(
    'Sorbian of Lusatia (the branch is the value)', '卢萨蒂亚的索布语（以语支作取值）'))
add('P00659', 'religion', 'rel.catholicism', 'predominant', 1356, 1526, ep=C, note=lit(
    'Catholics before the Reformation', '宗教改革之前的天主教徒'))
add('P00659', 'religion', 'rel.protestantism', 'predominant', 1527, None, sp=C, note=lit(
    'Lutherans, nearly the whole population after the visitation of 1527-1529; the Catholic Sorbs of Upper Lusatia and the court '
    'after 1697 a small part', '路德宗信徒，1527—1529年视察之后几乎为全体人口；上卢萨蒂亚的天主教索布人及1697年后的宫廷占很小一部分'))
# Burgundian State (1384-1714)
add('P02097', 'ethnic_group', 'eth.french', 'majority', 1384, 1429, ep=C, note=lit(
    'French-speaking subjects: the Burgundians of the duchy and the county, the people of Artois, Nevers and Rethel',
    '说法语的臣民：公国与伯国的勃艮第人，阿图瓦、讷韦尔与勒泰勒的居民'))
add('P02097', 'ethnic_group', 'eth.flemish', 'major', 1384, 1429, ep=C, note=lit(
    'Flemings of the county of Flanders', '佛兰德伯国的弗拉芒人'))
add('P02097', 'ethnic_group', 'eth.dutch', 'majority', 1430, 1581, sp=C, note=lit(
    'Dutch-speaking Netherlanders (Flemings, Brabanters, Hollanders, Zeelanders and the northern provinces) after Brabant (1430) '
    'and Holland (1433)', '取得布拉班特（1430年）与荷兰（1433年）之后说荷兰语的尼德兰人（弗拉芒人、布拉班特人、荷兰人、泽兰人及北方各省居民）'))
add('P02097', 'ethnic_group', 'eth.flemish', 'majority', 1582, None, note=lit(
    'Flemings and Brabanters of the Spanish Netherlands after the secession of the northern provinces',
    '北方各省分离之后西属尼德兰的弗拉芒人与布拉班特人'))
add('P02097', 'ethnic_group', 'eth.french', 'major', 1430, None, sp=C, note=lit(
    'French-speaking subjects: the Walloons and Picards of the southern provinces, the Burgundians of the duchy (to 1477) and '
    'the county (to 1678)', '说法语的臣民：南部各省的瓦隆人与皮卡第人，公国（至1477年）与伯国（至1678年）的勃艮第人'))
add('P02097', 'language', 'lang.french', 'majority', 1384, 1429, ep=C, note=lit(
    'French and the langues d\'oïl of Burgundy, Artois and Picardy', '勃艮第、阿图瓦与皮卡第的法语及奥依诸语'))
add('P02097', 'language', 'lang.dutch', 'major', 1384, 1429, ep=C, note=lit('Middle Dutch of Flanders', '佛兰德的中古荷兰语'))
add('P02097', 'language', 'lang.dutch', 'majority', 1430, None, sp=C, note=lit(
    'Middle Dutch, then Dutch, of Flanders, Brabant and (to 1581) Holland and the northern provinces',
    '佛兰德、布拉班特及（至1581年）荷兰与北方各省的中古荷兰语与荷兰语'))
add('P02097', 'language', 'lang.french', 'major', 1430, None, sp=C, note=lit(
    'French with Walloon and Picard of the southern provinces, and of Burgundy and Franche-Comté', '南部各省的法语、瓦隆语与皮卡第语，及勃艮第与弗朗什-孔泰的法语'))
add('P02097', 'religion', 'rel.catholicism', 'predominant', 1384, 1559, ep=C, note=lit(
    'Catholics before the spread of Calvinism', '加尔文宗传播之前的天主教徒'))
add('P02097', 'religion', 'rel.catholicism', 'majority', 1560, 1585, sp=C, note=lit(
    'Catholics, the majority through the revolt', '天主教徒，尼德兰起义期间仍为多数'))
add('P02097', 'religion', 'rel.protestantism', 'minor', 1560, 1585, sp=C, note=lit(
    'Calvinists and Anabaptists of the towns of Flanders, Brabant and Holland, until the fall of Antwerp (1585)',
    '佛兰德、布拉班特与荷兰城镇的加尔文宗信徒与再洗礼派，至安特卫普陷落（1585年）'))
add('P02097', 'religion', 'rel.catholicism', 'predominant', 1586, None, note=lit(
    'Catholics, after the Protestants of the south left for the Dutch Republic', '南方新教徒迁往荷兰共和国之后的天主教徒'))

# ================================================================================ East and West Africa
add('P00701', 'ethnic_group', 'eth.somali', 'major', note=lit(
    'Somali clans of the lowlands and the coast (the Habar Magadle and others of Futuh al-Habasha)', '低地与沿海的索马里诸氏族（《征服阿比西尼亚》所载的哈巴尔马加德莱等部）'))
add('P00701', 'ethnic_group', 'eth.afar', 'major', note=lit('Afar of the Awash lowlands', '阿瓦什低地的阿法尔人'))
add('P00701', 'ethnic_group', 'eth.harari', 'major', note=lit(
    'Harari (Harla) of Harar and the plateau towns, as the band of the Harari language', '哈勒尔及高原城镇的哈勒尔人（哈尔拉人），与哈勒尔语的比例档一致'))
add('P00701', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims (Shafi\'i); the Christian highlands held during the conquest of 1529-1543 are not counted',
    '逊尼派穆斯林（沙斐仪派）；1529—1543年征服期间占据的基督教高原不计在内'))
add('P00792', 'ethnic_group', 'eth.merina', 'predominant', 1540, 1816, ep=C, note=lit(
    'Merina of the central highlands', '中部高原的梅里纳人'))
add('P00792', 'ethnic_group', 'eth.merina', 'major', 1817, None, sp=C, note=lit(
    'Merina, about a third after the conquests of Radama I (from 1817); the Betsileo, Sihanaka, Bezanozano and the peoples of '
    'the coasts the rest', '拉达马一世征服（1817年起）之后梅里纳人约占三分之一；其余为贝希略人、锡哈纳卡人、贝扎诺扎诺人及沿海诸民族'))
add('P00792', 'ethnic_group', 'eth.betsimisaraka', 'minor', 1817, None, sp=C, note=lit(
    'Betsimisaraka of the east coast, conquered 1817-1823', '东海岸的贝齐米萨拉卡人，1817—1823年被征服'))
add('P00792', 'religion', 'rel.malagasy_traditional_religion', 'predominant', 1540, 1868, note=lit(
    'The ancestor cult and the royal talismans (sampy); the Christians of the 1820s-1860s, persecuted 1835-1861, a small part',
    '祖先崇拜与王室护符（桑皮）；1820—1860年代的基督徒（1835—1861年遭迫害）占很小一部分'))
add('P00792', 'religion', 'rel.malagasy_traditional_religion', 'majority', 1869, None, note=lit(
    'The ancestor cult, still the religion of most subjects outside Imerina and Betsileo', '祖先崇拜，仍为伊梅里纳与贝希略以外多数臣民的宗教'))
add('P00792', 'religion', 'rel.protestantism', 'minor', 1869, None, note=lit(
    'Protestants: the mass conversion of Imerina and Betsileo after the baptism of Ranavalona II (1869); Catholics a small part',
    '新教徒：拉纳瓦洛纳二世受洗（1869年）之后伊梅里纳与贝希略的大规模皈依；天主教徒占很小一部分'))
add('P00582', 'ethnic_group', 'eth.mandinka', 'major', note=lit(
    'Manding (Maninka and Mandinka) of the core and the western provinces, as the band of the Mandinka language',
    '核心地区与西部各省的曼丁人（马宁卡人与曼丁卡人），与曼丁卡语的比例档一致'))
add('P00582', 'ethnic_group', 'eth.soninke', 'major', note=lit(
    'Soninke of the Sahel (old Wagadu) and the Niger towns', '萨赫勒（旧瓦加杜）与尼日尔河城镇的索宁克人'))
add('P00582', 'ethnic_group', 'eth.fula', 'minor', note=lit(
    'Fula herders of the Sahel and Futa; Songhay (to about 1430), Bambara, Tuareg, Wolof and Serer the rest',
    '萨赫勒与富塔的富拉牧民；其余为桑海人（至约1430年）、班巴拉人、图阿雷格人、沃洛夫人与塞雷尔人'))
add('P00731', 'ethnic_group', 'eth.songhai', 'major', note=lit(
    'Songhay of Gao and the eastern Niger valley, as the band of the Songhay language', '加奥与尼日尔河谷东部的桑海人，与桑海语的比例档一致'))
add('P00731', 'ethnic_group', 'eth.mande_peoples', 'major', note=lit(
    'Mande peoples: the Soninke, Bambara and Malinke of the former provinces of Mali (the grouping is kept)',
    '曼德诸民族：原马里各省的索宁克人、班巴拉人与马林克人（保留分组）'))
add('P00731', 'ethnic_group', 'eth.fula', 'minor', note=lit(
    'Fula of Masina and the Sahel; the Tuareg of the desert edge a small part', '马西纳与萨赫勒的富拉人；沙漠边缘的图阿雷格人占很小一部分'))
add('P00857', 'ethnic_group', 'eth.akan', 'majority', note=lit(
    'Akan: the Asante and the other Akan states of the south (Denkyira, Akyem, Assin, Wassa, Bono)', '阿肯人：阿散蒂人与南方其他阿肯诸邦（登基拉、阿基姆、阿辛、瓦萨、博诺）'))
add('P00857', 'ethnic_group', 'eth.dagomba', 'minor', 1744, 1874, sp=C, ep=C, note=lit(
    'Dagomba, tributary from the 1740s; the Gonja and Mamprusi of the north the rest of the tributary peoples',
    '达戈姆巴人，1740年代起纳贡；北方纳贡民族的其余为贡贾人与曼普鲁西人'))
add('P00857', 'religion', 'rel.akan_religion', 'majority', note=lit(
    'Akan religion: the cult of the abosom and the ancestors, the Golden Stool', '阿肯宗教：阿博桑神灵与祖先崇拜，金凳'))
add('P00857', 'religion', 'rel.african_traditional', 'minor', 1744, 1874, sp=C, ep=C, note=lit(
    'The traditional religions of the northern tributary peoples (Dagomba, Gonja, Mamprusi)', '北方纳贡民族（达戈姆巴人、贡贾人、曼普鲁西人）的传统宗教'))
add('P00857', 'religion', 'rel.sunni_islam', 'small', note=lit(
    'Muslims: the Dyula and Hausa traders, the Muslim quarter of Kumasi and the ruling estates of the northern tributaries',
    '穆斯林：迪尤拉与豪萨商人、库马西的穆斯林区及北方纳贡国的统治阶层'))

# ================================================================================ East Asia
SIXTEEN = {
    'P00167': ('Han majority under the Xiongnu house of the Liu; the Xiongnu of Bingzhou, the Jie, Di and Qiang a large minority',
               '刘氏匈奴王室治下汉族为多数；并州的匈奴及羯、氐、羌为人数较多的少数'),
    'P00172': ('Han majority under the Jie house of Shi; the Jie, Xiongnu, Di and Qiang moved into Hebei and Guanzhong a large minority',
               '石氏羯族王室治下汉族为多数；迁入河北与关中的羯、匈奴、氐、羌为人数较多的少数'),
    'P00177': ('Han majority under the Xianbei house of Murong; the Murong Xianbei of Liaoxi and the Gaogouli and Fuyu captives a large minority',
               '慕容鲜卑王室治下汉族为多数；辽西的慕容鲜卑及高句丽、扶余俘民为人数较多的少数'),
    'P00186': ('Han majority under the Xianbei house of Murong; the Xianbei and the Dingling a large minority',
               '慕容鲜卑王室治下汉族为多数；鲜卑与丁零为人数较多的少数'),
    'P00187': ('Han majority under the Qiang house of Yao; the Qiang, Di and Xianbei of Guanzhong a large minority',
               '姚氏羌族王室治下汉族为多数；关中的羌、氐、鲜卑为人数较多的少数'),
}
for pid, nt in SIXTEEN.items():
    add(pid, 'ethnic_group', 'eth.han', 'majority', note=lit(*nt))
    add(pid, 'language', 'lang.middle_chinese', 'majority', note=MC)
    add(pid, 'religion', 'rel.chinese_folk_religion', 'predominant', src=YANG, note=HAN_FOLK)
# Tibetan Empire (618-842)
add('P00265', 'ethnic_group', 'eth.tibetan', 'majority', note=lit(
    'Tibetans of the plateau, with the Zhangzhung and Sumpa absorbed; the Azha (Tuyuhun), Qiang, the Han of Hexi (from the '
    '760s) and the oasis peoples of the Tarim the rest', '高原的吐蕃人，含被并入的象雄与苏毗；其余为阿柴（吐谷浑）、羌、河西汉人（760年代起）与塔里木绿洲诸民族'))
add('P00265', 'language', 'lang.old_tibetan', 'majority', note=lit(
    'Old Tibetan, as the band of the Tibetans', '古藏语，与吐蕃人的比例档一致'))
add('P00265', 'religion', 'rel.bon', 'majority', note=lit(
    'The indigenous religion of most Tibetans (the cults of the gods of the land, the dead and the divine tsenpo, called Bon in '
    'later sources)', '多数吐蕃人的本土宗教（地方神灵、亡者与神圣赞普的崇拜，后世文献称为苯教）'))
add('P00265', 'religion', 'rel.buddhism', 'minor', 779, None, note=lit(
    'Buddhists: the new Tibetan monasteries from Samye (779) and the Buddhist townsmen of Hexi and the Tarim',
    '佛教徒：桑耶寺（779年）以后的吐蕃新寺院，及河西与塔里木的佛教城镇居民'))
if D4_ERHAI_BALHAE:
    add('P00298', 'ethnic_group', 'eth.mohe', 'majority', cert='disputed', note=lit(
        'Mohe: the Sumo and the other Mohe tribes, the majority of Balhae\'s people in the Chinese and Japanese sources and most '
        'modern accounts; Korean historiography counts a Goguryeo majority', '靺鞨：粟末及其他靺鞨部落，中日文献与多数现代论著认为是渤海居民的多数；韩国史学则认为高句丽人为多数'))
    add('P00298', 'ethnic_group', 'eth.yemaek', 'major', cert='disputed', note=lit(
        'The Goguryeo people (Yemaek) of the former Goguryeo lands, the core of the aristocracy (the reading of their share '
        'is disputed)', '原高句丽故地的高句丽人（濊貊），为贵族的核心（其比例有争议）'))
    ERHAI_BAI = lit('Bai (the Baiman of the Erhai plain), as the Dali histories name them', '白族（洱海平原的白蛮），据大理诸史所称')
    ERHAI_YI = lit('Yi (the Wuman of the eastern and northern hills)', '彝族（东部与北部山地的乌蛮）')
    for pid in ('P00307', 'P00377', 'P00399', 'P00411'):
        add(pid, 'ethnic_group', 'eth.bai', 'major', note=ERHAI_BAI)
        add(pid, 'ethnic_group', 'eth.yi', 'major', note=ERHAI_YI)
    if D4_ERHAI_RELIGION:
        BIMO = lit('Bimoism: the Yi (Wuman) cults led by the bimo priests', '毕摩教：彝族（乌蛮）由毕摩主持的崇拜')
        BUD_E = lit('Buddhists: the esoteric (Azhali) Buddhism of the Bai (Baiman) of the Erhai plain',
                    '佛教徒：洱海平原白族（白蛮）的密教（阿吒力教）')
        add('P00307', 'religion', 'rel.mahayana_buddhism', 'minor', 738, 822, ep=C, note=lit(
            'Buddhists of the Erhai plain, before the Azhali kings of the 820s', '洱海平原的佛教徒，820年代阿吒力诸王之前'))
        add('P00307', 'religion', 'rel.mahayana_buddhism', 'major', 823, None, sp=C, note=BUD_E)
        add('P00307', 'religion', 'rel.bimoism', 'major', note=BIMO)
        for pid in ('P00377', 'P00399', 'P00411'):
            add(pid, 'religion', 'rel.mahayana_buddhism', 'major', note=BUD_E)
            add(pid, 'religion', 'rel.bimoism', 'major', note=BIMO)
# Western Xia (881-1227)
add('P00472', 'ethnic_group', 'eth.tangut', 'major', note=lit(
    'Tanguts, the ruling people; no source gives their share', '党项人，统治民族；史料未给出其比例'))
add('P00472', 'ethnic_group', 'eth.han', 'major', note=lit(
    'Han of the Ordos, the Yellow River irrigation districts and the Hexi towns; Tibetans and Uyghurs (Ganzhou, from 1028) the '
    'rest', '鄂尔多斯、黄河灌区与河西城镇的汉族；其余为吐蕃人与回鹘人（甘州，1028年起）'))
add('P00472', 'language', 'lang.tangut', 'major', note=lit('Tangut, as the band of the Tanguts', '西夏语，与党项人的比例档一致'))
add('P00472', 'language', 'lang.middle_chinese', 'major', note=lit(
    'Spoken Chinese of the Han (Late Middle Chinese, its northwestern form)', '汉族的口语（晚期中古汉语的西北方言）'))
add('P00472', 'religion', 'rel.mahayana_buddhism', 'major', note=lit(
    'Buddhists: the Tanguts, Tibetans and Uyghurs under the state church (the Huayan-Chan and Tibetan traditions)',
    '佛教徒：国家教会之下的党项人、吐蕃人与回鹘人（华严禅与藏传传统）'))
add('P00472', 'religion', 'rel.chinese_folk_religion', 'major', src=YANG, note=lit(
    'Chinese folk religion of the Han (ancestors and local gods, with Buddhist and Daoist practice merged)',
    '汉族的中国民间信仰（祖先与地方神灵，佛道实践融于其中）'))
# Liao (907-1125)
add('P00390', 'ethnic_group', 'eth.han', 'majority', note=lit(
    'Han of the Sixteen Prefectures and the southern capitals, about two and a half million in the mid-10th century beside '
    'some 750,000 Khitan; the Balhae people, Xi and Jurchen the rest', '燕云十六州与南面诸京的汉族，10世纪中叶约二百五十万人，契丹约七十五万人；其余为渤海人、奚与女真'))
add('P00390', 'ethnic_group', 'eth.khitan', 'minor', note=lit(
    'Khitan, about 750,000 in the mid-10th century', '契丹人，10世纪中叶约七十五万人'))
add('P00390', 'language', 'lang.middle_chinese', 'majority', note=lit(
    'Spoken language of the Han majority (Late Middle Chinese)', '汉族多数的口语（晚期中古汉语）'))
add('P00390', 'language', 'lang.khitan', 'minor', note=lit('Khitan, as the band of the Khitan', '契丹语，与契丹人的比例档一致'))
add('P00390', 'religion', 'rel.chinese_folk_religion', 'predominant', src=YANG, note=(
    HAN_FOLK[0].replace(LIT[0], '') + '; the Khitan shamans\' cults and the court\'s Buddhism beside it' + LIT[0],
    HAN_FOLK[1].replace(LIT[1], '') + '；此外有契丹萨满崇拜与宫廷佛教' + LIT[1]))
# Northern Yuan (1368-1635)
add('P00663', 'ethnic_group', 'eth.mongol', 'predominant', note=lit(
    'Mongols of the eastern steppe (the Six Tümen); the Oirats of the west, outside Northern Yuan rule for most of the period, '
    'not counted', '东部草原的蒙古人（六万户）；西部瓦剌在此期间大多不受北元统治，不计在内'))
add('P00663', 'language', 'lang.middle_mongol', 'predominant', 1368, 1453, note=lit(
    'Middle Mongol', '中古蒙古语'))
add('P00663', 'language', 'lang.mongolian', 'predominant', 1454, None, note=lit(
    'Mongolian (the eastern dialects)', '蒙古语（东部方言）'))
if D1_CURVES:
    add('P00663', 'religion', 'rel.tengrism', 'predominant', 1368, 1577, ep=C, note=lit(
        'The Mongol rites of Heaven and the shamans\' cults', '蒙古人的祭天礼仪与萨满崇拜'))
    add('P00663', 'religion', 'rel.tengrism', 'majority', 1578, 1599, sp=C, ep=C, note=conv(
        'Shamanist cults, receding after Altan Khan met the Third Dalai Lama (1578)', '萨满崇拜，俺答汗会见三世达赖喇嘛（1578年）之后衰退'))
    add('P00663', 'religion', 'rel.vajrayana_buddhism', 'major', 1578, 1599, sp=C, ep=C, note=conv(
        'Tibetan Buddhists: the Tümed, Chahar and Khalkha courts and their followers from 1578', '藏传佛教徒：1578年起土默特、察哈尔与喀尔喀诸部宫廷及其部众'))
    add('P00663', 'religion', 'rel.vajrayana_buddhism', 'majority', 1600, None, sp=C, note=conv(
        'Tibetan Buddhists, the greater part of the Mongols after the Ordos and Chahar edicts against the ongghon images',
        '藏传佛教徒，鄂尔多斯与察哈尔禁止翁衮偶像之后为蒙古人的较大部分'))
    add('P00663', 'religion', 'rel.tengrism', 'major', 1600, None, sp=C, note=conv(
        'Shamanist cults, kept in the countryside', '萨满崇拜，仍存于乡间'))

# ================================================================================ South Asia
IA_GAN = lit('Indo-Aryan peoples of Gandhara and the Punjab (no specific people attested; the grouping is kept)',
             '犍陀罗与旁遮普的印度-雅利安诸民族（无具体民族可考；保留分组）')
IA_LANG = lit('Indo-Aryan vernaculars: Gandhari and the Prakrits of the Punjab; the branch is the value',
              '印度-雅利安诸俗语：犍陀罗语与旁遮普的俗语；以语支作取值')
BUD = lit('Buddhists of Gandhara and Taxila (the stupas and monasteries endowed by the kings and satraps)',
          '犍陀罗与呾叉始罗的佛教徒（诸王与总督捐建的佛塔与寺院）')
BRA = lit('Brahmanical and popular cults of the plains (Vaishnava, Shaiva, the yakshas and nagas)', '平原的婆罗门教与民间崇拜（毗湿奴派、湿婆派、药叉与那伽崇拜）')
add('P00125', 'ethnic_group', 'eth.indo_aryan', 'majority', note=IA_GAN)
add('P00125', 'ethnic_group', 'eth.iranian_peoples', 'minor', note=lit(
    'Iranian peoples of the Paropamisadae and Arachosia (to about 70 BCE)', '帕罗帕米萨达与阿拉霍西亚的伊朗诸民族（至约公元前70年）'))
add('P00125', 'ethnic_group', 'eth.greek', 'small', note=lit(
    'Greeks of the colonies and the army', '殖民城市与军队中的希腊人'))
add('P00125', 'language', 'lang.indo_aryan', 'majority', note=IA_LANG)
add('P00125', 'religion', 'rel.buddhism', 'major', note=BUD)
add('P00125', 'religion', 'rel.brahmanism', 'major', note=BRA)
add('P00136', 'ethnic_group', 'eth.indo_aryan', 'majority', note=IA_GAN)
add('P00136', 'ethnic_group', 'eth.saka', 'small', note=lit('Saka of the ruling house and its warriors', '王室及其武士中的塞人'))
add('P00136', 'language', 'lang.indo_aryan', 'majority', note=IA_LANG)
add('P00136', 'religion', 'rel.buddhism', 'major', note=BUD)
add('P00136', 'religion', 'rel.brahmanism', 'major', note=BRA)
IR_SIS = lit('Iranian peoples of Sistan, Arachosia and Turan (the grouping is kept)', '锡斯坦、阿拉霍西亚与图兰的伊朗诸民族（保留分组）')
add('P00145', 'ethnic_group', 'eth.iranian_peoples', 'major', 19, 59, ep=C, note=IR_SIS)
add('P00145', 'ethnic_group', 'eth.indo_aryan', 'major', 19, 59, ep=C, note=lit(
    'Indo-Aryan peoples of Gandhara, held to the Kushan conquest (about 60) (the grouping is kept)', '犍陀罗的印度-雅利安诸民族，至贵霜征服（约60年）（保留分组）'))
add('P00145', 'ethnic_group', 'eth.iranian_peoples', 'majority', 60, None, sp=C, note=IR_SIS)
add('P00145', 'language', 'lang.iranian', 'major', 19, 59, ep=C, note=lit(
    'Iranian languages of Sistan and Arachosia (the branch is the value)', '锡斯坦与阿拉霍西亚的伊朗诸语言（以语支作取值）'))
add('P00145', 'language', 'lang.gandhari', 'major', 19, 59, ep=C, note=lit('Gandhari, to the loss of Gandhara', '犍陀罗语，至失去犍陀罗'))
add('P00145', 'language', 'lang.iranian', 'majority', 60, None, sp=C, note=lit(
    'Iranian languages of Sistan, Arachosia and Turan (the branch is the value)', '锡斯坦、阿拉霍西亚与图兰的伊朗诸语言（以语支作取值）'))
add('P00145', 'religion', 'rel.iranian_religions', 'major', 19, 59, ep=C, note=lit(
    'Iranian religions of Sistan and Arachosia', '锡斯坦与阿拉霍西亚的伊朗宗教'))
add('P00145', 'religion', 'rel.buddhism', 'major', 19, 59, ep=C, note=lit(
    'Buddhists of Gandhara (Takht-i-Bahi)', '犍陀罗的佛教徒（塔赫特巴希）'))
add('P00145', 'religion', 'rel.iranian_religions', 'majority', 60, None, sp=C, note=lit(
    'Iranian religions of Sistan, Arachosia and Turan', '锡斯坦、阿拉霍西亚与图兰的伊朗宗教'))
IA_W = lit('Indo-Aryan peoples of Gujarat, Malwa and the northern Deccan (the grouping is kept)', '古吉拉特、摩腊婆与德干北部的印度-雅利安诸民族（保留分组）')
PRAK_W = lit('Prakrit vernaculars (Maharashtri and the western Prakrits); the branch is the value', '俗语诸方言（摩诃剌侘俗语与西部诸俗语）；以语支作取值')
for pid, rel in (('P01372', 'rel.brahmanism'), ('P00149', 'rel.hinduism')):
    add(pid, 'ethnic_group', 'eth.indo_aryan', 'predominant', note=IA_W)
    add(pid, 'language', 'lang.indo_aryan', 'predominant', note=PRAK_W)
    add(pid, 'religion', rel, 'majority', note=lit(
        'Brahmanical and popular cults', '婆罗门教与民间崇拜'))
    add(pid, 'religion', 'rel.buddhism', 'minor', note=lit(
        'Buddhists of the cave monasteries (Nasik, Karla, Junnar) and the trading towns; the Jains a small part',
        '石窟寺院（纳西克、卡尔拉、俊纳尔）与商业城镇的佛教徒；耆那教徒占很小一部分'))
add('P00332', 'ethnic_group', 'eth.indo_aryan', 'majority', note=lit(
    'Indo-Aryan peoples of Gandhara and the Punjab (the grouping is kept)', '犍陀罗与旁遮普的印度-雅利安诸民族（保留分组）'))
add('P00332', 'ethnic_group', 'eth.iranian_peoples', 'major', 822, 870, ep=C, note=lit(
    'Iranian peoples of Kabul and Zabul, until the Saffarid conquest of Kabul (about 870)', '喀布尔与扎布尔的伊朗诸民族，至萨法尔王朝攻取喀布尔（约870年）'))
add('P00332', 'language', 'lang.indo_aryan', 'majority', note=lit(
    'Indo-Aryan vernaculars of Gandhara and the Punjab; the branch is the value', '犍陀罗与旁遮普的印度-雅利安诸方言；以语支作取值'))
add('P00332', 'religion', 'rel.hinduism', 'majority', note=lit(
    'Hindus (Shaiva and Vaishnava), the kings\' own faith', '印度教徒（湿婆派与毗湿奴派），即诸王的信仰'))
add('P00332', 'religion', 'rel.buddhism', 'minor', note=lit(
    'Buddhists of the old monasteries of Gandhara and the Swat valley, declining', '犍陀罗与斯瓦特河谷旧寺院的佛教徒，日渐衰落'))
# Ahom Kingdom (1228-1822)
add('P01380', 'ethnic_group', 'eth.ahom', 'major', 1228, 1529, ep=C, note=lit(
    'Ahom, the Tai settlers of Sukaphaa and their descendants', '阿洪人，苏卡法带来的傣族移民及其后裔'))
add('P01380', 'ethnic_group', 'eth.bodo', 'majority', 1228, 1529, ep=C, note=lit(
    'Bodo-Kachari peoples of upper Assam: the Moran, Borahi, Chutia and Kachari', '上阿萨姆的博多-卡恰里诸民族：莫兰人、博拉希人、楚蒂亚人与卡恰里人'))
add('P01380', 'ethnic_group', 'eth.assamese', 'majority', 1530, None, sp=C, note=lit(
    'Assamese of the Brahmaputra valley, after the annexation of the Chutia kingdom (1523) and the lands down to the Kallang',
    '布拉马普特拉河谷的阿萨姆人，吞并楚蒂亚王国（1523年）及卡朗河以上地区之后'))
add('P01380', 'ethnic_group', 'eth.bodo', 'major', 1530, None, sp=C, note=lit(
    'Bodo-Kachari peoples of the valley edges and the hills', '河谷边缘与山地的博多-卡恰里诸民族'))
add('P01380', 'ethnic_group', 'eth.ahom', 'minor', 1530, None, sp=C, note=lit(
    'Ahom, a tenth or more, assimilating to the Assamese', '阿洪人，约十分之一以上，逐渐融入阿萨姆人'))
add('P01380', 'language', 'lang.ahom', 'major', 1228, 1529, ep=C, note=lit('Ahom, as the band of the Ahom', '阿洪语，与阿洪人的比例档一致'))
add('P01380', 'language', 'lang.boroic', 'majority', 1228, 1529, ep=C, note=lit(
    'Boro-Garo languages of the Moran, Chutia and Kachari (the branch is the value)', '莫兰人、楚蒂亚人与卡恰里人的博多-加罗诸语言（以语支作取值）'))
add('P01380', 'language', 'lang.assamese', 'majority', 1530, None, sp=C, note=lit(
    'Assamese, as the band of the Assamese', '阿萨姆语，与阿萨姆人的比例档一致'))
add('P01380', 'language', 'lang.boroic', 'major', 1530, None, sp=C, note=lit(
    'Boro-Garo languages (the branch is the value)', '博多-加罗诸语言（以语支作取值）'))
add('P01380', 'language', 'lang.ahom', 'small', 1530, None, sp=C, note=lit(
    'Ahom, receding to the priestly clans (Deodhai, Bailung) as the Ahom took Assamese', '阿洪语，随阿洪人改说阿萨姆语而退缩到祭司氏族（德奥代、拜隆）'))
add('P01380', 'religion', 'rel.tai_folk_religion', 'major', 1228, 1529, ep=C, note=lit(
    'The Ahom religion (Lengdon and the ancestral cult); the Bodo-Kachari peoples kept their own cults (no term)',
    '阿洪宗教（伦东神与祖先崇拜）；博多-卡恰里诸民族保持本族崇拜（无专门术语）'))
add('P01380', 'religion', 'rel.hinduism', 'majority', 1530, None, sp=C, note=lit(
    'Hindus: the Assamese (Ekasarana Vaishnavism from Sankardev, the Shakta cults) and the converted Ahom',
    '印度教徒：阿萨姆人（商羯罗提婆以来的一皈依毗湿奴派、性力派崇拜）与改宗的阿洪人'))
add('P01380', 'religion', 'rel.tai_folk_religion', 'minor', 1530, None, sp=C, note=lit(
    'The Ahom religion, kept by the priestly clans and in the royal rites', '阿洪宗教，存于祭司氏族与王室礼仪'))
# The Islamic kingdoms of Bengal, Hindustan and the Deccan
add('P01717', 'ethnic_group', 'eth.bengali', 'predominant', note=lit('Bengalis of the delta', '三角洲的孟加拉人'))
add('P01717', 'language', 'lang.bengali', 'predominant', note=lit('Bengali (Old Bengali), the spoken language of the population', '孟加拉语（古孟加拉语），民众的口语'))
add('P01717', 'religion', 'rel.hinduism', 'majority', src=S('eaton_1993'), note=lit(
    'Hindu majority; Buddhists of the old monastic centres and the Muslims of the towns and garrisons the rest; the mass '
    'conversion of the eastern delta came later (Eaton)', '印度教徒为多数；其余为旧寺院中心的佛教徒与城镇和驻军中的穆斯林；三角洲东部的大规模皈依在其后（伊顿）'))
IA_HIND = lit('Indo-Aryan peoples of the eastern Ganges plain (Awadhi and Bhojpuri speakers; the grouping is kept)',
              '恒河平原东部的印度-雅利安诸民族（操阿瓦德语与博杰普尔语；保留分组）')
add('P00682', 'ethnic_group', 'eth.indo_aryan', 'predominant', note=IA_HIND)
add('P00682', 'language', 'lang.indo_aryan', 'predominant', note=lit(
    'Awadhi and Bhojpuri; the branch is the value', '阿瓦德语与博杰普尔语；以语支作取值'))
HIND_HINDU = lit('Hindu predominant; the Muslims of the towns and the garrisons under a tenth', '印度教徒占绝大多数；城镇与驻军中的穆斯林不足十分之一')
add('P00682', 'religion', 'rel.hinduism', 'predominant', note=HIND_HINDU)
for pid in ('P00695', 'P01379'):
    add(pid, 'ethnic_group', 'eth.indo_aryan', 'majority', note=lit(
        'Indo-Aryan peoples of Malwa (Malvi and Nimadi speakers; the grouping is kept); the Bhils and Gonds of the hills the rest',
        '摩腊婆的印度-雅利安诸民族（操摩腊婆语与尼马迪语；保留分组）；其余为山地的比尔人与贡德人'))
    add(pid, 'language', 'lang.rajasthani', 'majority', note=lit(
        'Malvi and Nimadi, Rajasthani languages', '摩腊婆语与尼马迪语，属拉贾斯坦诸语言'))
    add(pid, 'religion', 'rel.hinduism', 'predominant', note=lit(
        'Hindu predominant; Jains of the trading towns, the Muslims of Mandu and the towns, and the cults of the Bhils the rest',
        '印度教徒占绝大多数；其余为商业城镇的耆那教徒、曼杜与城镇的穆斯林及比尔人的崇拜'))
DECCAN_MUSLIM = ('Hindu predominant; the Deccani and foreign Muslims of the towns and the army under a tenth',
                 '印度教徒占绝大多数；城镇与军队中的德干与外来穆斯林不足十分之一')
add('P00648', 'ethnic_group', 'eth.marathi', 'major', note=lit('Marathis of the western Deccan', '德干西部的马拉地人'))
add('P00648', 'ethnic_group', 'eth.kannadiga', 'major', note=lit('Kannadigas of Gulbarga, Bidar and the Raichur doab', '古尔伯加、比德尔与赖久尔河间地的卡纳达人'))
add('P00648', 'ethnic_group', 'eth.telugu', 'major', note=lit('Telugus of Telangana', '特伦甘纳的泰卢固人'))
add('P00648', 'language', 'lang.marathi', 'major', note=lit('Marathi of the western Deccan', '德干西部的马拉地语'))
add('P00648', 'language', 'lang.kannada', 'major', note=lit('Kannada of the southern districts', '南部各地的卡纳达语'))
add('P00648', 'language', 'lang.telugu', 'major', note=lit('Telugu of Telangana', '特伦甘纳的泰卢固语'))
add('P00648', 'religion', 'rel.hinduism', 'predominant', note=lit(*DECCAN_MUSLIM))
add('P00750', 'ethnic_group', 'eth.marathi', 'majority', note=lit(
    'Marathis of the northern Deccan and the Konkan; the Telugus and Kannadigas of the eastern conquests and the Deccani Muslims the rest',
    '德干北部与康坎的马拉地人；其余为东部征服地的泰卢固人与卡纳达人及德干穆斯林'))
add('P00750', 'language', 'lang.marathi', 'majority', note=lit('Marathi', '马拉地语'))
add('P00750', 'religion', 'rel.hinduism', 'predominant', note=lit(*DECCAN_MUSLIM))
add('P00751', 'ethnic_group', 'eth.kannadiga', 'majority', note=lit(
    'Kannadigas of Bijapur, Belgaum, Dharwar and (from the 1640s) the Mysore plateau', '比贾布尔、贝尔高姆、达尔瓦尔与（1640年代起）迈索尔高原的卡纳达人'))
add('P00751', 'ethnic_group', 'eth.marathi', 'major', note=lit(
    'Marathis of Sholapur, the Konkan and the Maratha country (Shivaji\'s jagir)', '肖拉普尔、康坎与马拉塔地区（西瓦吉的封地）的马拉地人'))
add('P00751', 'language', 'lang.kannada', 'majority', note=lit('Kannada', '卡纳达语'))
add('P00751', 'language', 'lang.marathi', 'major', note=lit('Marathi', '马拉地语'))
add('P00751', 'religion', 'rel.hinduism', 'predominant', note=lit(*DECCAN_MUSLIM))
add('P00775', 'ethnic_group', 'eth.telugu', 'predominant', note=lit('Telugus of Telangana and coastal Andhra', '特伦甘纳与安得拉沿海的泰卢固人'))
add('P00775', 'language', 'lang.telugu', 'predominant', note=lit('Telugu', '泰卢固语'))
add('P00775', 'religion', 'rel.hinduism', 'predominant', note=lit(*DECCAN_MUSLIM))
add('P00864', 'ethnic_group', 'eth.tamil', 'majority', note=lit('Tamils of the Carnatic plain', '卡纳蒂克平原的泰米尔人'))
add('P00864', 'ethnic_group', 'eth.telugu', 'minor', note=lit('Telugus of Nellore and the northern districts', '内洛尔与北部各地的泰卢固人'))
add('P00864', 'language', 'lang.tamil', 'majority', note=lit('Tamil', '泰米尔语'))
add('P00864', 'language', 'lang.telugu', 'minor', note=lit('Telugu of the northern districts', '北部各地的泰卢固语'))
add('P00864', 'religion', 'rel.hinduism', 'predominant', note=lit(
    'Hindu predominant; the Muslims of Arcot and the towns under a tenth', '印度教徒占绝大多数；阿尔果德与城镇的穆斯林不足十分之一'))
# Sindh: the Arghuns (1520-1554)
add('P00776', 'ethnic_group', 'eth.sindhi', 'majority', note=lit(
    'Sindhis of the Indus valley (the Samma and Sumra clans and the cultivators)', '印度河谷的信德人（萨玛、苏姆拉诸氏族与农民）'))
add('P00776', 'ethnic_group', 'eth.baloch', 'minor', note=lit('Baloch tribes of the western hills and the plains', '西部山地与平原的俾路支部落'))
add('P00776', 'language', 'lang.sindhi', 'majority', note=lit('Sindhi', '信德语'))
add('P00776', 'language', 'lang.balochi', 'minor', note=lit('Balochi', '俾路支语'))
add('P00776', 'religion', 'rel.sunni_islam', 'majority', note=lit(
    'Sunni Muslims (and the Sufi orders); Muslims about three-quarters in the census of 1901 as the later measure',
    '逊尼派穆斯林（及苏菲教团）；以1901年人口普查穆斯林约占四分之三为后来的参照'))
add('P00776', 'religion', 'rel.hinduism', 'major', note=lit(
    'Hindus: the Lohana and other trading and scribal castes of the towns', '印度教徒：城镇中的洛哈纳等商业与文书种姓'))
# Koch dynasty (1515-1773)
add('P00771', 'ethnic_group', 'eth.koch', 'majority', note=lit(
    'Koch and Rajbongshi of Kamata and Cooch Behar', '卡马塔与库奇比哈尔的科赫人与拉杰邦希人'))
add('P00771', 'language', 'lang.assamese', 'majority', note=lit(
    'Kamatapuri (Rajbanshi), as the official Assamese row', '卡马塔普尔语（拉杰邦希语），与阿萨姆语官方行一致'))
add('P00771', 'religion', 'rel.hinduism', 'majority', note=lit(
    'Hindus (the Rajbongshi, Hinduised under the Koch kings)', '印度教徒（科赫诸王时期印度教化的拉杰邦希人）'))
add('P00771', 'religion', 'rel.sunni_islam', 'minor', note=lit(
    'Muslims of the lowland peasantry', '低地农民中的穆斯林'))
# Kingdom of Rohilkhand (1748-1774)
add('P01752', 'ethnic_group', 'eth.indo_aryan', 'predominant', note=lit(
    'Indo-Aryan peoples of Rohilkhand (Hindustani speakers; the grouping is kept); the Rohilla Afghans a small part',
    '罗希尔坎德的印度-雅利安诸民族（操印度斯坦语；保留分组）；罗希拉阿富汗人占很小一部分'))
add('P01752', 'religion', 'rel.hinduism', 'majority', note=lit(
    'Hindus', '印度教徒'))
add('P01752', 'religion', 'rel.sunni_islam', 'major', note=lit(
    'Sunni Muslims: the Rohillas and the older Muslim towns (Bareilly, Moradabad, Rampur), a fifth or more in the later censuses',
    '逊尼派穆斯林：罗希拉人与较古老的穆斯林城镇（巴雷利、莫拉达巴德、兰布尔），在后来的人口普查中占五分之一以上'))

# ================================================================================ South Europe
if D2_ANTIGONID:
    add('P02110', 'language', 'lang.ancient_greek', 'predominant', -301, None, note=lit(
        'Greek (Attic Koine beside the Macedonian speech) of Macedonia, Thessaly and the Greek cities, after Ipsus (301 BCE); the '
        'Thracian, Illyrian and Paeonian borders a small part; the Asian realm of Antigonus (306-301 BCE) not assessed',
        '伊普苏斯之战（公元前301年）以后马其顿、色萨利与希腊城邦的希腊语（阿提卡通用语与马其顿方言并存）；色雷斯、伊利里亚与派奥尼亚边区占很小一部分；安提柯的亚洲领土（公元前306—前301年）不作评估'))
    add('P02110', 'religion', 'rel.ancient_greek_polytheism', 'predominant', -301, None, note=lit(
        'The cults of the Greek gods (Zeus at Dion, Heracles, the Kabeiroi), after Ipsus', '伊普苏斯之战以后的希腊诸神崇拜（狄翁的宙斯、赫拉克勒斯、卡比洛伊诸神）'))
ITAL = lit('Italo-Romans, the Latin-speaking people of Italy (no specific term; the grouping is kept)',
           '意大利-罗马人，意大利说拉丁语的居民（无专门术语；保留分组）')
CATH_IT = lit('Catholics: the Roman population and the senate', '天主教徒：罗马居民与元老院')
add('P00221', 'ethnic_group', 'eth.romance_peoples', 'predominant', note=ITAL)
add('P00221', 'language', 'lang.latin', 'predominant', note=lit('Latin', '拉丁语'))
add('P00221', 'religion', 'rel.catholicism', 'predominant', note=CATH_IT)
add('P00229', 'ethnic_group', 'eth.romance_peoples', 'predominant', 489, None, note=(
    ITAL[0].replace(LIT[0], '') + '; the Gothic army (perhaps 100,000 people) a small part; the years before Italy not assessed' + LIT[0],
    ITAL[1].replace(LIT[1], '') + '；哥特军队（约十万人）占很小一部分；进入意大利之前的年份不作评估' + LIT[1]))
add('P00229', 'language', 'lang.latin', 'predominant', 489, None, note=lit(
    'Latin of Italy; Gothic of the army a small part', '意大利的拉丁语；军队的哥特语占很小一部分'))
add('P00229', 'religion', 'rel.catholicism', 'predominant', 489, None, note=lit(
    'Catholics, the Roman majority of Italy; the Arian Goths a small part', '天主教徒，意大利的罗马人多数；阿里乌派哥特人占很小一部分'))
add('P00257', 'ethnic_group', 'eth.romance_peoples', 'predominant', 568, None, note=ITAL)
add('P00257', 'ethnic_group', 'eth.lombard', 'small', 568, None, note=lit(
    'Lombards and their Saxon, Gepid and Bulgar companions, merging with the Romans; the years in Pannonia (510-567) not assessed',
    '伦巴第人及随行的撒克逊人、格皮德人与保加尔人，逐渐与罗马人融合；潘诺尼亚时期（510—567年）不作评估'))
add('P00257', 'language', 'lang.latin', 'predominant', 568, None, note=lit(
    'Latin and the early Romance of Italy; Lombard faded by the 8th century', '意大利的拉丁语与早期罗曼语；伦巴第语至8世纪衰亡'))
add('P00257', 'religion', 'rel.catholicism', 'predominant', 568, None, note=lit(
    'Catholics: the Roman population, and the Lombards after their conversion', '天主教徒：罗马居民，及皈依之后的伦巴第人'))
add('P00257', 'religion', 'rel.arianism', 'small', 568, 653, note=lit(
    'Arian and pagan Lombards, until Aripert I', '阿里乌派与异教的伦巴第人，至阿里佩尔特一世'))
add('P00207', 'ethnic_group', 'eth.gallo_roman', 'predominant', 418, 469, ep=C, note=lit(
    'Gallo-Romans of Aquitaine (the kingdom of Toulouse)', '阿基坦的高卢-罗马人（图卢兹王国）'))
add('P00207', 'ethnic_group', 'eth.hispano_roman', 'majority', 470, 506, sp=C, note=lit(
    'Hispano-Romans, after Euric\'s conquest of Hispania', '尤里克征服希斯帕尼亚之后的希斯帕诺-罗马人'))
add('P00207', 'ethnic_group', 'eth.gallo_roman', 'major', 470, 506, sp=C, note=lit(
    'Gallo-Romans of Aquitaine and Narbonensis, until Vouillé (507)', '阿基坦与纳博讷的高卢-罗马人，至武耶之战（507年）'))
add('P00207', 'ethnic_group', 'eth.hispano_roman', 'predominant', 507, None, note=lit(
    'Hispano-Romans; the Gallo-Romans of Septimania, the Suevi (from 585) and the Basques a small part', '希斯帕诺-罗马人；塞普提曼尼亚的高卢-罗马人、苏维汇人（585年起）与巴斯克人占很小一部分'))
add('P00207', 'ethnic_group', 'eth.visigoth', 'small', note=lit(
    'Visigoths, perhaps 100,000-200,000 people, merging with the Romans in the 7th century', '西哥特人，约十万至二十万人，7世纪与罗马人融合'))
add('P00207', 'religion', 'rel.catholicism', 'predominant', note=lit(
    'Catholics (Nicene Christians), the Roman population, and all after the conversion of 589; the Jews a small part',
    '天主教徒（尼西亚派基督徒），即罗马居民，589年皈依之后为全体；犹太人占很小一部分'))
add('P00207', 'religion', 'rel.arianism', 'small', 418, 589, note=lit(
    'Arian Goths, until the Third Council of Toledo', '阿里乌派哥特人，至第三次托莱多会议'))
# Cordoba (756-1031): D1 curve rows and D5 Andalusis
add('P00316', 'ethnic_group', 'eth.hispano_roman', 'majority', note=lit(
    'Andalusis of Iberian descent: the Christians (Mozarabs) and the converts (muwallads), more and more Arabic-speaking',
    '伊比利亚裔安达卢斯人：基督徒（莫萨拉布人）与改宗者（穆瓦拉德），日益说阿拉伯语'))
add('P00316', 'ethnic_group', 'eth.berber', 'minor', note=lit(
    'Berbers of the conquest settlements and the later Berber troops', '征服时期定居的柏柏尔人与后来的柏柏尔军队'))
add('P00316', 'ethnic_group', 'eth.arab', 'small', note=lit(
    'Arabs: the baladiyyun of the conquest and the Syrian junds (740s)', '阿拉伯人：征服时期的“本地人”与叙利亚军区（740年代）'))
if D1_CURVES:
    ANDC = lit('Christians (Mozarabs), following the al-Andalus curve', '基督徒（莫萨拉布人），依安达卢斯的改宗曲线')
    add('P00316', 'religion', 'rel.sunni_islam', 'small', 756, 799, ep=C, src=GLICK, note=conv(
        'Muslims: the Arab and Berber settlers and the first converts, under a tenth (Glick on Bulliet)', '穆斯林：阿拉伯与柏柏尔移民及最早的改宗者，不足十分之一（格利克依布列特）'))
    add('P00316', 'religion', 'rel.sunni_islam', 'minor', 800, 899, sp=C, ep=C, src=GLICK, note=conv(
        'Muslims, a tenth to a fifth', '穆斯林，十分之一至五分之一'))
    add('P00316', 'religion', 'rel.sunni_islam', 'major', 900, 959, sp=C, ep=C, src=GLICK, note=conv(
        'Muslims, from a fifth to half in the "explosive" conversion under Abd al-Rahman III (912-961)',
        '穆斯林，阿卜杜·拉赫曼三世时期（912—961年）的“爆发式”改宗中由五分之一升至一半'))
    add('P00316', 'religion', 'rel.sunni_islam', 'majority', 960, None, sp=C, src=GLICK, note=conv(
        'Muslims, over half from about 960 (four-fifths about 1100)', '穆斯林，约960年起过半（约1100年达五分之四）'))
    add('P00316', 'religion', 'rel.catholicism', 'predominant', 756, 899, ep=C, src=GLICK, note=conv(*ANDC))
    add('P00316', 'religion', 'rel.catholicism', 'majority', 900, 959, sp=C, ep=C, src=GLICK, note=conv(*ANDC))
    add('P00316', 'religion', 'rel.catholicism', 'major', 960, None, sp=C, src=GLICK, note=conv(*ANDC))
add('P02171', 'ethnic_group', 'eth.arab', 'predominant', note=lit(
    'Andalusis, the Arabic-speaking Muslims of al-Andalus, counted with the Arabs as in the Almoravid rows; the Jews a small part',
    '安达卢斯人，即安达卢斯说阿拉伯语的穆斯林，与穆拉比特王朝各行一致计入阿拉伯人；犹太人占很小一部分'))
add('P02171', 'religion', 'rel.sunni_islam', 'predominant', src=GLICK, note=conv(
    'Sunni Muslims (Maliki), over four-fifths after about 1100', '逊尼派穆斯林（马立克派），约1100年以后超过五分之四'))
# County of Sicily (1072-1130)
add('P00489', 'ethnic_group', 'eth.arab', 'major', note=lit(
    'Arabic-speaking Muslims of western and southern Sicily (Arabs and Berbers), as the band of the Muslims',
    '西西里西部与南部说阿拉伯语的穆斯林（阿拉伯人与柏柏尔人），与穆斯林的比例档一致'))
add('P00489', 'ethnic_group', 'eth.greek', 'major', note=lit(
    'Greeks of the Val Demone and Calabria, as the band of the Greek Christians', '德莫内谷与卡拉布里亚的希腊人，与希腊基督徒的比例档一致'))
add('P00489', 'ethnic_group', 'eth.norman', 'small', note=lit(
    'Normans with the Lombard and other Latin settlers from the mainland', '诺曼人及来自大陆的伦巴第等拉丁移民'))
add('P00489', 'language', 'lang.arabic', 'major', note=lit('Siculo-Arabic', '西西里阿拉伯语'))
add('P00489', 'language', 'lang.ancient_greek', 'major', note=lit('Medieval Greek of the north-east and Calabria', '东北部与卡拉布里亚的中古希腊语'))

# ================================================================================ Southeast Asia
add('P00344', 'ethnic_group', 'eth.bamar', 'majority', note=lit('Bamar (Burmans) of the dry zone', '干燥地带的缅族'))
add('P00344', 'ethnic_group', 'eth.mon', 'major', 1057, None, note=lit(
    'Mon of Lower Burma, after the conquest of Thaton (1057)', '攻取直通（1057年）之后下缅甸的孟族'))
add('P00344', 'ethnic_group', 'eth.pyu', 'minor', 849, 1150, ep=C, note=lit(
    'Pyu, absorbed by the Bamar by the 12th century', '骠人，至12世纪已融入缅族'))
add('P00344', 'language', 'lang.old_burmese', 'majority', note=lit('Old Burmese, as the band of the Bamar', '古缅语，与缅族的比例档一致'))
add('P00344', 'language', 'lang.old_mon', 'major', 1057, None, note=lit('Old Mon of Lower Burma', '下缅甸的古孟语'))
add('P00344', 'language', 'lang.pyu', 'minor', 849, 1150, ep=C, note=lit('Pyu, receding', '骠语，日渐衰退'))
add('P00616', 'ethnic_group', 'eth.javanese', 'majority', note=lit(
    'Javanese of East and Central Java; the overseas tributaries not counted', '东爪哇与中爪哇的爪哇人；海外纳贡地不计在内'))
add('P00616', 'ethnic_group', 'eth.madurese', 'small', note=lit('Madurese', '马都拉人'))
add('P00616', 'ethnic_group', 'eth.balinese', 'small', 1343, None, note=lit('Balinese, after Gajah Mada\'s conquest (1343)', '加查·马达征服（1343年）之后的巴厘人'))
add('P00616', 'language', 'lang.old_javanese', 'majority', note=lit(
    'Old and Middle Javanese, as the band of the Javanese', '古爪哇语与中古爪哇语，与爪哇人的比例档一致'))
add('P00616', 'language', 'lang.madurese', 'small', note=lit('Madurese', '马都拉语'))
add('P00616', 'language', 'lang.balinese', 'small', 1343, None, note=lit('Balinese', '巴厘语'))
add('P00810', 'ethnic_group', 'eth.javanese', 'majority', note=lit('Javanese of Central and East Java', '中爪哇与东爪哇的爪哇人'))
add('P00810', 'ethnic_group', 'eth.sundanese', 'minor', 1620, None, note=lit(
    'Sundanese of the Priangan, as the band of the Sundanese language', '勃良安的巽他人，与巽他语的比例档一致'))
add('P00810', 'ethnic_group', 'eth.madurese', 'small', 1624, None, note=lit('Madurese, after the conquest of Madura (1624)', '攻取马都拉（1624年）之后的马都拉人'))
add('P00810', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Muslims (Sunni), the Javanese of the interior counted as Muslims whatever their practice (Ricklefs); the Hindus of the '
    'Tengger highlands a small part', '穆斯林（逊尼派），内陆爪哇人无论实践如何均计为穆斯林（里克莱夫斯）；腾格尔高地的印度教徒占很小一部分'))

# =============================================================== primary rows (standards §7.5), as S541-S546 (home rows only)
STATUS = {'language': ('official', 'liturgical'), 'ethnic_group': ('ruling',), 'religion': ('official', 'ruling')}


def years(r, pid):
    a, b = yrs(r, pid)
    return b - a + 1


changed_primary = []
PREFER = {('P00960', 'ethnic_group'): 'eth.mestizo'}   # three *major* rows: the largest (about two-fifths) leads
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
    best_val = max(sorted(tot), key=lambda v: (tot[v], v == keep, PREFER.get((pid, att)) == v, pct[v]))
    if keep == best_val:
        continue
    new = sorted([r for r in tops if r['value_id'] == best_val], key=lambda r: -years(r, pid))[0]
    for r in rs:
        want = 'true' if r is new else 'false'
        if r['is_primary'] != want:
            setrow(r, is_primary=want, reason='primary row by standards §7.5 after the Tier B fill (S549)')
    changed_primary.append((pid, att, new['value_id'], new['role'], new['start']))

print(f'{SES}: rows {dict(cnt)}; primary set {len(changed_primary)}; skipped {len(skipped)}')
for c in changed_primary:
    print('  primary', c)
for s in skipped:
    print('  skipped', s)



# =============================================================== standards v1.89 (§7.1 conversion: two additions) and the version constant
def edit(path, old, new):
    if DRY:
        return
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    assert t.count(old) == 1, (path, old[:60])
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t.replace(old, new))


if D1_CURVES:
    ST = 'docs/standards.md'
    edit(ST, 'al-Andalus — half c. 960, four-fifths c. 1100;',
         'al-Andalus — a tenth c. 800, a fifth c. 900 (v1.89: Glick\'s reading of the curve), half c. 960, four-fifths c. 1100;')
    edit(ST, "the Golden Horde's nomads from Öz Beg (1313) to c. 1350.",
         "the Golden Horde's nomads from Öz Beg (1313) to c. 1350; the Mongols' second conversion, to Tibetan Buddhism (v1.89), "
         "a fifth c. 1580 (Altan Khan and the Third Dalai Lama, 1578), half c. 1600.")
    edit(ST, "**Status:** **v1.88** (amendments to frozen v1.0) · 2026-12-17", "**Status:** **v1.89** (amendments to frozen v1.0) · 2026-12-17")
    edit(ST, "Latest: **v1.88 (S548, Xuhui; S548 D1)**",
         "Latest: **v1.89 (S549, Xuhui; S549 D1)** §7.1 conversion: al-Andalus below half (a tenth c. 800, a fifth c. 900, Glick) "
         "and the Mongols' conversion to Tibetan Buddhism (a fifth c. 1580, half c. 1600). Before: **v1.88 (S548, Xuhui; S548 D1)**")
    SH = 'docs/standards-history.md'
    with open(SH, encoding='utf-8', newline='') as f:
        h = f.read()
    anchor = next(l for l in h.split('\n') if l.startswith('→ **v1.88 (S548'))
    edit(SH, anchor, anchor + "\n→ **v1.89 (S549, Xuhui; S549 D1)** §7.1 *Conversion*: al-Andalus crossings below half (a tenth c. 800, "
         "a fifth c. 900; Glick 1979 on Bulliet) for the Emirate and Caliphate of Córdoba; the Mongols' second conversion (Tibetan "
         "Buddhism a fifth c. 1580, half c. 1600) for the Northern Yuan")
    edit('scripts/build.py', "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.34', '1.88', '4.7'",
         "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.34', '1.89', '4.7'")
if not DRY:
    d.save()
