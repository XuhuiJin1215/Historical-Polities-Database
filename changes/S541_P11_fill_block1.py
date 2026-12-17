"""S541 - P11-3: Tier A prevalence fill, block 1 (East, Central and North Asia; S538 D4 a, D5 a, D7 a; standards v1.83).

The 61 Tier A polities of reg.east_asia and reg.central_asia (notes/review/s538/prevalence_worklist.csv), 138 axis gaps after
S539. One prevalence row per band (standards §7.1: a new row only where a value crosses a band; the date of the crossing is
the best estimate, `circa` where it falls between censuses). Census and survey figures go in share_pct/share_year; bands from
narrative literature are `probable`. Rows are cut to the polity's spans.

Choices (the D numbers of the report; switches below):
  D1  rel.unaffiliated, "No religious affiliation", a prevalence-only value where a census or national survey of
      self-identification measures it (PRC, Taiwan, ROK, DPRK estimate); standards v1.83 §7.1.
  D2  Japan 1952-: the Agency for Cultural Affairs' affiliation counts (Shinto and Buddhism both majority, overlapping).
  D3  The shared folk religion of the population as its affiliation where the sources describe it (Chinese folk religion
      in the Chinese states, Shinbutsu-shugo in Japan before 1868, Buddhism in the Empire of Japan); Joseon left empty.
  D4  (c) The Mongol Empire assessed for 1206-1215 only (the Mongolian plateau before the conquests); left unassessed: the
      Mongol Empire 1215-1260, Chu (ethnic group), Qing 1616-1643, Jin 1115-1126, Ghaznavids after 1040, Ghurid India
      1192-1206 (ethnic group and language).
Xuhui (2026-12-16 12:28): D1-D3 a, D4 c, D5-D7 a.
  D5  Central Asian first languages from the census nationalities (Russian as the first language of the Russian and other
      European minorities), `probable`.
  Consistency additions in the Afghan series (polities already filled on an axis): Tajik *major* and Shia *minor* where only
      the Pashtun or Sunni row was stored.
Run from the repo root:  python changes/S541_P11_fill_block1.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S541'
DRY = '--dry' in sys.argv
D1_UNAFFILIATED = True
D2_JAPAN_AFFILIATION = True
D3_FOLK = True

d = Data('.', session=SES)
A = d.t['polity_attributes']
SPAN = collections.defaultdict(list)
for s in d.t['spans']:
    SPAN[s['polity_id']].append((int(s['start']), int(s['end']) if s['end'] else None))
BANDS = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal']
cnt = collections.Counter()
touched = set()
skipped = []

# =============================================================== sources
SRC = [
    ('enwiki_s541_demography', 'English Wikipedia: "Demographics of Kazakhstan", "Russians in Kazakhstan", "Demographics of Tajikistan", '
     '"Demographics of Turkmenistan", "Uzbekistan", "Languages of Afghanistan", "Religion in South Korea", "Religion in Japan", '
     '"Religion in Taiwan", "Religion in China", "Religion in North Korea" (census tables and survey figures with their references)',
     'https://en.wikipedia.org/wiki/Demographics_of_Kazakhstan', '2026-12-16', 'Read in the built-in browser through the MediaWiki API'),
    ('demoscope_censuses', 'Demoscope Weekly, "Natsional\'nyi sostav naseleniya" (national composition of the Soviet republics and their '
     'successor states at the censuses of 1926-1989 and after)', 'http://www.demoscope.ru/weekly/ssp/sng_nac_89.php', '2026-12-16',
     'The census source of the Wikipedia tables for Kazakhstan, Tajikistan and Turkmenistan'),
    ('census_kazakhstan_2021', 'Bureau of National Statistics of Kazakhstan, National census 2021: national composition, religion and '
     'language proficiency', 'https://stat.gov.kz/en/national/2021/', '2026-12-16', 'Read through the Wikipedia tables'),
    ('census_tajikistan_2020', 'Agency on Statistics under the President of Tajikistan, Population and housing census 2020 (national '
     'composition)', '', '2026-12-16', 'Read through enwiki "Demographics of Tajikistan"'),
    ('census_turkmenistan_2022', 'State Committee of Turkmenistan on Statistics, Population and housing census 2022 (results published '
     'July 2023); opposition media dispute the totals', '', '2026-12-16', 'Read through enwiki "Demographics of Turkmenistan"'),
    ('census_uzbekistan_2026', 'Statistics Agency of Uzbekistan, Preliminary results of the population and agriculture census of 2026',
     'https://stat.uz/en/press-center/news-of-committee/68981-o-zbekiston-respublikasida-2026-yilda-o-tkazilgan-aholi-va-qishloq-xo-jaligini-ro-yxatga-olishning-dastlabki-natijalari-2',
     '2026-12-16', 'Read through enwiki "Uzbekistan" (Uzbeks 89.4%, Uzbek native language 91.3%)'),
    ('kostat_census_religion', 'Statistics Korea, Population and Housing Census: religion (1985, 1995, 2005, 2015, 2025)',
     'https://kosis.kr/', '2026-12-16', 'Read through the census table of enwiki "Religion in South Korea"'),
    ('bunkacho_shukyo_nenkan', 'Agency for Cultural Affairs (Bunkacho), Shukyo nenkan (Religious yearbook), 2015 edition: adherents '
     'reported by the religious bodies', 'https://www.bunka.go.jp/tokei_hakusho_shuppan/hakusho_nenjihokokusho/shukyo_nenkan/',
     '2026-12-16', 'Read through enwiki "Religion in Japan"; the Shinto and Buddhist counts overlap'),
    ('pew_east_asia_2024', 'J. Evans, A. Cooperman et al., "Religion and Spirituality in East Asian Societies", Pew Research Center, '
     '17 June 2024 (surveys of 2023)', 'https://www.pewresearch.org/religion/2024/06/17/religion-and-spirituality-in-east-asian-societies/',
     '2026-12-16', 'Read through enwiki "Religion in Taiwan"'),
    ('pew_china_2023', 'Pew Research Center, "Measuring Religion in China", 30 August 2023 (from the CGSS and CFPS surveys)',
     'https://www.pewresearch.org/religion/2023/08/30/measuring-religion-in-china/', '2026-12-16', 'Read through enwiki "Religion in China"'),
    ('jinshi46_ws', 'Tuotuo et al., Jin shi (金史), ch. 46 (Shihuo 1), read on Chinese Wikisource (punctuated edition)',
     'https://zh.wikisource.org/wiki/金史_(維基文庫點校本)/卷46', '2026-12-16',
     'Meng\'an mouke households of 1183: 6,158,636 persons (1,345,967 of them slaves); all households of 1187: 44,705,086 persons'),
    ('yang_1961', 'C. K. Yang, Religion in Chinese Society: A Study of Contemporary Social Functions of Religion and Some of Their '
     'Historical Factors (University of California Press, 1961)', '', '2026-12-16',
     'The "diffused" religion of ancestors and local gods shared by the population, in which Buddhist and Daoist practice merged'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)

# =============================================================== vocabulary (D1; Cheondoism for the DPRK)
if D1_UNAFFILIATED:
    d.add_term('religions', id='rel.unaffiliated', en='No religious affiliation', zh='无宗教归属', parent='',
               note_en='Prevalence only: the share that a census or national survey records as having no religion; never a status',
               note_zh='仅用于人口占比：人口普查或全国性调查中自报无宗教者；不作为地位', level='tradition', wikidata='Q58721',
               source='enwiki_s541_demography')
d.add_term('religions', id='rel.cheondoism', en='Cheondoism', zh='天道教', parent='rel.east_asian_religions',
           note_en='', note_zh='', level='tradition', wikidata='Q513638', source='enwiki_s541_demography')
cnt['terms'] += 2 if D1_UNAFFILIATED else 1


# =============================================================== helpers
def bounds(pid):
    a = min(s for s, _ in SPAN[pid]); ends = [e for _, e in SPAN[pid]]
    return a, (None if None in ends else max(ends))


def yrs(r, pid):
    a, b = bounds(pid)
    return (int(r['start']) if r['start'] else a, int(r['end']) if r['end'] else (b if b is not None else 9999))


def stored(pid, att, val, s, e):
    for r in A:
        if r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] in BANDS:
            a, b = yrs(r, pid)
            if not (b <= s or a >= e) or (a, b) == (s, e):
                return r
    return None


def add(pid, att, val, band, s=None, e=None, *, note, pct='', year='', cert='probable', src='enwiki', sp='', ep=''):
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
            f.update(share_pct=pct, share_year=year)
        if sp and lo == s1:
            f['start_precision'] = sp
        if ep and hi == e1:
            f['end_precision'] = ep
        d.add_attribute(pid, att, val, band, source=src, start=lo, end='' if hi is None else hi, **f)
        touched.add((pid, att)); cnt[att] += 1


# =============================================================== notes
OLDCH = ('Spoken language of the population (Old Chinese)', '民众的口语（上古汉语）')
MIDCH = ('Spoken language of the population (Middle Chinese)', '民众的口语（中古汉语）')
CHN = ('Spoken language of the population (Chinese: Mandarin in the north and the southern varieties)',
       '民众的口语（汉语：北方官话与南方诸方言）')
FOLK = ('Chinese folk religion: the cult of ancestors and local gods shared by the population, in which Buddhist and Daoist '
        'practice merged ("diffused religion", C. K. Yang); band from the literature',
        '中国民间信仰：民众共同的祖先与地方神灵崇拜，佛道实践融于其中（杨庆堃所称的“分散性宗教”）；依文献估计')
FOLK_SRC = 'enwiki;yang_1961'
HAN = ('Han predominant; band from the literature', '汉族占绝大多数；依文献估计')
HAN_FRONTIER = ('Han predominant; the Yue, Yi, Qiang and other peoples of the frontier commanderies and the Xiongnu settled inside '
                'the passes a small share; band from the literature',
                '汉族占绝大多数；边郡的越、夷、羌等族及入塞的匈奴占比较小；依文献估计')
HAN_NORTH = ('Han majority under a Xianbei house; the Xianbei and other northern peoples a large minority, above all on the '
             'northern frontier and in the armies; band from the literature',
             '鲜卑王室治下汉族为多数；鲜卑及其他北方族群为人数较多的少数，以北境与军中为多；依文献估计')

# =============================================================== Zhou, Chu, Qin, Han
add('P00043', 'ethnic_group', 'eth.huaxia', 'majority', note=(
    'Huaxia majority: the Zhou realm still held Rong, Yi and other non-Huaxia peoples between and around the fiefs; band from '
    'the literature', '华夏族为多数：周的疆域内外仍杂居戎、夷等非华夏族群；依文献估计'))
add('P00043', 'language', 'lang.old_chinese', 'majority', note=OLDCH)
add('P00044', 'language', 'lang.old_chinese', 'majority', note=(
    'Old Chinese (the Chu dialect) majority; the Man, Ba and Yue peoples of the south spoke other languages; band from the '
    'literature', '上古汉语（楚方言）为多数；南方的蛮、巴、越诸族另有语言；依文献估计'))
add('P00060', 'ethnic_group', 'eth.huaxia', 'majority', None, -221, note=(
    'Huaxia majority: the Qin state grew up among the Rong and took in the Yiqu Rong and the Ba and Shu (316 BCE); band from '
    'the literature', '华夏族为多数：秦在戎人之间崛起，兼并义渠之戎及巴、蜀（前316年）；依文献估计'))
add('P00060', 'ethnic_group', 'eth.huaxia', 'predominant', -221, None, note=(
    'Huaxia predominant after the unification of 221 BCE; band from the literature', '前221年统一后华夏族占绝大多数；依文献估计'))
add('P00060', 'language', 'lang.old_chinese', 'majority', None, -221, note=OLDCH)
add('P00060', 'language', 'lang.old_chinese', 'predominant', -221, None, note=OLDCH)
for pid in ('P00124', 'P00144', 'P01439', 'P00147'):
    add(pid, 'ethnic_group', 'eth.han', 'predominant', note=HAN_FRONTIER)
    add(pid, 'language', 'lang.old_chinese', 'predominant', note=OLDCH)

# =============================================================== Jin to the Five Dynasties and Song
add('P00161', 'ethnic_group', 'eth.han', 'predominant', note=(
    'Han predominant; the Xiongnu, Jie, Xianbei, Di and Qiang settled inside the northern frontier were numerous in Guanzhong '
    'and Bingzhou (Jiang Tong, Xirong lun, 299); band from the literature',
    '汉族占绝大多数；入居北方边内的匈奴、羯、鲜卑、氐、羌在关中与并州人数众多（江统《徙戎论》，299年）；依文献估计'))
add('P00180', 'ethnic_group', 'eth.han', 'majority', note=(
    'Han majority under the Di house; the Di, Qiang, Xianbei and other peoples moved into Guanzhong a large minority; band '
    'from the literature', '氐族王室治下汉族为多数；迁入关中的氐、羌、鲜卑等族为人数较多的少数；依文献估计'))
for pid in ('P00190', 'P00238', 'P00243', 'P00253'):
    add(pid, 'ethnic_group', 'eth.han', 'majority', note=HAN_NORTH)
for pid in ('P00262', 'P01363', 'P00379', 'P00422', 'P00426', 'P00519'):
    add(pid, 'ethnic_group', 'eth.han', 'predominant', note=HAN)
add('P00266', 'ethnic_group', 'eth.han', 'predominant', note=(
    'Han predominant; Turks, Sogdians and other peoples settled in the north and the frontier prefectures a small share; band '
    'from the literature', '汉族占绝大多数；入居北方及边州的突厥、粟特等族占比较小；依文献估计'))
add('P00315', 'ethnic_group', 'eth.han', 'predominant', note=(
    'Han predominant under a Sogdian-Turkic house; band from the literature', '粟特—突厥出身的王室治下汉族占绝大多数；依文献估计'))
for pid in ('P00395', 'P00408'):
    add(pid, 'ethnic_group', 'eth.han', 'predominant', note=(
        'Han predominant under a Shatuo house; band from the literature', '沙陀王室治下汉族占绝大多数；依文献估计'))

# =============================================================== Jin (Jurchen), Yuan, Ming, Qing and the rebel states
JIN = ("6,158,636 persons in the meng'an mouke households in 1183 (1,345,967 of them slaves), of 44,705,086 in all households "
       "in 1187 (Jin shi, ch. 46)", "1183年猛安谋克户口6,158,636人（其中奴婢1,345,967人），1187年天下户口44,705,086人（《金史·食货志》）")
add('P00507', 'ethnic_group', 'eth.han', 'majority', 1127, None, src='enwiki;jinshi46_ws', note=(
    'Han majority after the conquest of northern China; the Jurchen a minority: ' + JIN[0] + '; band from the literature',
    '取得北方后汉族为多数；女真为少数：' + JIN[1] + '；依文献估计'))
add('P00507', 'ethnic_group', 'eth.jurchen', 'minor', 1127, None, pct='13.8', year='1187', src='enwiki;jinshi46_ws', note=(
    'Jurchen of the meng\'an mouke units: ' + JIN[0] + '; the share counts their slaves, many of them not Jurchen',
    '猛安谋克女真人：' + JIN[1] + '；占比含其奴婢，其中多非女真人'))
add('P00507', 'language', 'lang.middle_chinese', 'majority', 1127, None, note=(
    'Spoken language of the Han majority (Middle Chinese, its late northern stage)', '汉族多数的口语（中古汉语北方晚期）'))
add('P00603', 'ethnic_group', 'eth.han', 'predominant', note=(
    'Han predominant (northerners and southerners); Mongols, the Semu peoples and the Koreans of Goryeo in its years of '
    'dependency each a small share; band from the literature',
    '汉族（汉人与南人）占绝大多数；蒙古、色目及依附期间的高丽人各占比较小；依文献估计'))
add('P00603', 'ethnic_group', 'eth.mongol', 'minimal', note=(
    'Mongols, under 5% of the population beside their ruling status; band from the literature',
    '蒙古人，具统治地位，人口占比不足5%；依文献估计'))
add('P00603', 'language', 'lang.chinese', 'predominant', note=CHN)
add('P00664', 'ethnic_group', 'eth.han', 'predominant', note=HAN)
add('P00831', 'ethnic_group', 'eth.han', 'predominant', 1644, None, note=(
    'Han predominant (nine tenths and more) after the conquest of China; the Manchu, Mongol, Tibetan, Hui, Uyghur and '
    'southwestern peoples each under 5%; band from the literature',
    '入关后汉族占绝大多数（九成以上）；满、蒙、藏、回、维吾尔及西南诸族各不足5%；依文献估计'))
add('P00831', 'ethnic_group', 'eth.manchu', 'minimal', 1644, None, note=(
    'Manchu, under 5% of the population beside their ruling status (the Eight Banners included Mongol and Han banners)',
    '满族，具统治地位，人口占比不足5%（八旗另有蒙古旗与汉军旗）'))
add('P00831', 'language', 'lang.chinese', 'predominant', 1644, None, note=CHN)
for pid in ('P00837', 'P00839', 'P01525', 'P01527'):
    add(pid, 'ethnic_group', 'eth.han', 'predominant', note=HAN)
add('P01539', 'ethnic_group', 'eth.han', 'majority', note=(
    'Han majority; the Yi, Miao and other peoples of Yunnan, Guizhou and western Hunan a large minority; band from the literature',
    '汉族为多数；云南、贵州与湘西的彝、苗等族为人数较多的少数；依文献估计'))
add('P01006', 'ethnic_group', 'eth.han', 'predominant', note=HAN)
add('P01006', 'language', 'lang.chinese', 'predominant', note=CHN)

# =============================================================== religion of the Chinese states (D3)
if D3_FOLK:
    for pid in ('P00043', 'P00044', 'P00060', 'P00124', 'P00144', 'P01439', 'P00147', 'P00161', 'P00180', 'P00190', 'P00238',
                'P00243', 'P00253', 'P00262', 'P00266', 'P01363', 'P00315', 'P00379', 'P00395', 'P00408', 'P00422', 'P00426',
                'P00519', 'P00603', 'P00664', 'P00837', 'P00839', 'P01525', 'P01527'):
        add(pid, 'religion', 'rel.chinese_folk_religion', 'predominant', note=FOLK, src=FOLK_SRC)
    add('P00507', 'religion', 'rel.chinese_folk_religion', 'predominant', 1127, None, note=FOLK, src=FOLK_SRC)
    add('P00831', 'religion', 'rel.chinese_folk_religion', 'predominant', 1644, None, note=FOLK, src=FOLK_SRC)
    add('P01539', 'religion', 'rel.chinese_folk_religion', 'majority', note=(
        FOLK[0].replace('; band', '; the peoples of the southwest kept their own religions; band'),
        FOLK[1].replace('；依文献', '；西南诸族保持各自宗教；依文献')), src=FOLK_SRC)
    add('P01006', 'religion', 'rel.chinese_folk_religion', 'predominant', note=(
        'The population under the Taiping kept its folk religion; the God Worshipping Society was the faith of the state and the '
        'army; band from the literature', '太平天国治下民众仍奉民间信仰；拜上帝会为国家与军队的信仰；依文献估计'), src=FOLK_SRC)
    add('P01062', 'religion', 'rel.chinese_folk_religion', 'predominant', note=(
        'Chinese folk religion of the population, with Buddhists, Daoists, Muslims and Christians as organised communities beside '
        'it; band from the literature', '民众奉中国民间信仰，佛教、道教、伊斯兰教与基督教各有组织化的信众；依文献估计'), src=FOLK_SRC)

# =============================================================== Republic of China, PRC, Taiwan
add('P01062', 'language', 'lang.chinese', 'predominant', note=(
    'Spoken language of the population (Chinese varieties); the Mongol, Tibetan, Uyghur and southwestern peoples of the '
    'controlled provinces a small share', '民众的口语（汉语诸方言）；实控各省的蒙、藏、维吾尔及西南诸族占比较小'))
add('P01138', 'language', 'lang.chinese', 'predominant', cert='', note=(
    'Chinese varieties, the first language of the Han (91.1% at the 2020 census) and of the Hui and most Manchu',
    '汉语诸方言，汉族（2020年人口普查占91.1%）及回族、多数满族的母语'))
add('P01139', 'language', 'lang.chinese', 'predominant', cert='', note=(
    'Chinese varieties (Mandarin, Taiwanese Hokkien, Hakka); the indigenous peoples about 2.5%',
    '汉语诸方言（国语、台湾闽南语、客家语）；原住民约占2.5%'))
if D1_UNAFFILIATED:
    add('P01138', 'religion', 'rel.unaffiliated', 'predominant', 2010, None, sp='circa', src='enwiki;enwiki_s541_demography;pew_china_2023',
        note=('About nine in ten say they have no religion in the national surveys (CGSS, CFPS; Pew Research Center 2023); Buddhists, '
              'Christians and Muslims each under 5%; many without a religion keep ancestral and folk practices; measured from the 2010s',
              '全国性调查（中国综合社会调查、中国家庭追踪调查；皮尤研究中心2023年）中约九成自报无宗教；佛教徒、基督徒与穆斯林各不足5%；'
              '许多无宗教者仍保持祭祖与民间习俗；2010年代起有测量'))
    add('P01139', 'religion', 'rel.unaffiliated', 'major', 2023, None, sp='circa', pct='27', year='2023',
        src='enwiki;enwiki_s541_demography;pew_east_asia_2024', note=(
            'No religion 27% in the Pew survey of 2023 (Buddhism 28%, Daoism 24%, Christianity 7%)',
            '皮尤2023年调查无宗教27%（佛教28%、道教24%、基督教7%）'))
add('P01139', 'religion', 'rel.mahayana_buddhism', 'major', 2005, None, sp='circa', pct='28', year='2023',
    src='enwiki;enwiki_s541_demography;pew_east_asia_2024', note=(
        'Buddhists 35% in the Interior Ministry figures of 2005 and 28% in the Pew survey of 2023; Buddhist and Daoist '
        'identification overlaps with temple folk religion', '内政部2005年统计佛教徒35%，皮尤2023年调查28%；佛教、道教的认同与庙宇民间信仰相交'))
add('P01139', 'religion', 'rel.daoism', 'major', 2005, None, sp='circa', pct='24', year='2023',
    src='enwiki;enwiki_s541_demography;pew_east_asia_2024', note=(
        'Daoists 33% in the Interior Ministry figures of 2005 and 24% in the Pew survey of 2023 (most registered temples are '
        'Daoist or folk temples)', '内政部2005年统计道教徒33%，皮尤2023年调查24%（登记寺庙多为道教或民间信仰庙宇）'))
add('P01139', 'religion', 'rel.christianity', 'small', 2023, None, sp='circa', pct='7', year='2023',
    src='enwiki;enwiki_s541_demography;pew_east_asia_2024', note=(
        'Christians (Protestants and Catholics together, as the survey counts them) 7% in the Pew survey of 2023',
        '皮尤2023年调查基督徒7%（该调查将新教与天主教合计）'))

# =============================================================== Korea
add('P01131', 'language', 'lang.korean', 'predominant', cert='', note=('Korean, the language of the whole population', '朝鲜语，全体人口的语言'))
add('P01132', 'language', 'lang.korean', 'predominant', cert='', note=('Korean, the language of the whole population', '韩语，全体人口的语言'))
add('P00681', 'ethnic_group', 'eth.korean', 'predominant', cert='', note=('Koreans, the whole population', '朝鲜民族，全体人口'))
DPRK = ('estimates of 2020 cited by the US State Department (no official statistics; the state is officially atheist)',
        '美国国务院所引2020年估计（无官方统计；国家官方奉无神论）')
if D1_UNAFFILIATED:
    add('P01131', 'religion', 'rel.unaffiliated', 'majority', 1960, None, sp='circa', pct='73', year='2020',
        src='enwiki;enwiki_s541_demography', note=('No religion (agnostics and atheists) about 73%, ' + DPRK[0] + '; from the campaigns '
                                                   'against religion of the 1950s', '无宗教（不可知论者与无神论者）约73%，' + DPRK[1] + '；自1950年代的反宗教运动以来'))
add('P01131', 'religion', 'rel.cheondoism', 'minor', 1960, None, sp='circa', pct='13', year='2020', src='enwiki;enwiki_s541_demography',
    note=('Cheondoism about 13%, ' + DPRK[0], '天道教约13%，' + DPRK[1]))
add('P01131', 'religion', 'rel.korean_shamanism', 'minor', 1960, None, sp='circa', pct='12', year='2020', src='enwiki;enwiki_s541_demography',
    note=('Korean shamanism (Musok) about 12%, ' + DPRK[0], '朝鲜巫俗约12%，' + DPRK[1]))
KR = 'enwiki;enwiki_s541_demography;kostat_census_religion'
CEN = lambda y, x: (f'{x} at the census of {y}', f'{y}年人口普查{x}')
if D1_UNAFFILIATED:
    add('P01132', 'religion', 'rel.unaffiliated', 'majority', 1985, 1994, ep='circa', pct='57.3', year='1985', src=KR, cert='',
        note=('No religion 57.3% at the census of 1985 (the first to ask about religion) and 49.6% in 1995',
              '1985年人口普查（首次调查宗教）无宗教57.3%，1995年49.6%'))
    add('P01132', 'religion', 'rel.unaffiliated', 'major', 1994, 2008, sp='circa', ep='circa', pct='47.2', year='2005', src=KR, cert='',
        note=('No religion 49.6% at the census of 1995 and 47.2% in 2005', '1995年人口普查无宗教49.6%，2005年47.2%'))
    add('P01132', 'religion', 'rel.unaffiliated', 'majority', 2008, None, sp='circa', pct='65.2', year='2025', src=KR, cert='',
        note=('No religion 56.9% at the census of 2015 and 65.2% in 2025', '2015年人口普查无宗教56.9%，2025年65.2%'))
add('P01132', 'religion', 'rel.mahayana_buddhism', 'minor', 1985, 1986, ep='circa', pct='19.9', year='1985', src=KR, cert='',
    note=('Buddhists 19.9% at the census of 1985', '1985年人口普查佛教徒19.9%'))
add('P01132', 'religion', 'rel.mahayana_buddhism', 'major', 1986, 2009, sp='circa', ep='circa', pct='22.8', year='2005', src=KR, cert='',
    note=('Buddhists 23.2% at the census of 1995 and 22.8% in 2005', '1995年人口普查佛教徒23.2%，2005年22.8%'))
add('P01132', 'religion', 'rel.mahayana_buddhism', 'minor', 2009, None, sp='circa', pct='10.5', year='2025', src=KR, cert='',
    note=('Buddhists 15.5% at the census of 2015 and 10.5% in 2025', '2015年人口普查佛教徒15.5%，2025年10.5%'))
add('P01132', 'religion', 'rel.protestantism', 'minor', 1985, None, pct='17.1', year='2025', src=KR, cert='',
    note=('Protestants 16.1% at the census of 1985, 19.4–19.7% in 1995–2015 and 17.1% in 2025',
          '1985年人口普查新教徒16.1%，1995—2015年19.4%—19.7%，2025年17.1%'))
add('P01132', 'religion', 'rel.catholicism', 'small', 1987, 2002, sp='circa', ep='circa', pct='6.6', year='1995', src=KR, cert='',
    note=('Catholics 4.6% at the census of 1985 and 6.6% in 1995', '1985年人口普查天主教徒4.6%，1995年6.6%'))
add('P01132', 'religion', 'rel.catholicism', 'minor', 2002, 2010, sp='circa', ep='circa', pct='10.9', year='2005', src=KR, cert='',
    note=('Catholics 10.9% at the census of 2005', '2005年人口普查天主教徒10.9%'))
add('P01132', 'religion', 'rel.catholicism', 'small', 2010, None, sp='circa', pct='6.7', year='2025', src=KR, cert='',
    note=('Catholics 7.9% at the census of 2015 and 6.7% in 2025', '2015年人口普查天主教徒7.9%，2025年6.7%'))

# =============================================================== Japan
YAMATO = ('Yamato predominant; band from the literature', '大和民族占绝大多数；依文献估计')
JP = ('Japanese, the language of the population', '日语，民众的语言')
SHUGO = ('Combined Shinto and Buddhist practice of the population (Shinbutsu-shugo); band from the literature',
         '民众的神佛习合信仰；依文献估计')
for pid in ('P00639', 'P00807', 'P00816'):
    add(pid, 'ethnic_group', 'eth.yamato', 'predominant', note=YAMATO)
    add(pid, 'language', 'lang.japanese', 'predominant', note=JP)
if D3_FOLK:
    add('P00639', 'religion', 'rel.shinbutsu_shugo', 'predominant', note=SHUGO)
    add('P00807', 'religion', 'rel.shinbutsu_shugo', 'predominant', note=(
        SHUGO[0].replace('; band', '; the Christians of Kyushu and the capital region, about 300,000 at their peak, under 5%; band'),
        SHUGO[1].replace('；依文献', '；九州与京畿的基督徒极盛时约30万人，不足5%；依文献')))
    add('P00816', 'religion', 'rel.shinbutsu_shugo', 'predominant', note=(
        'Combined Shinto and Buddhist practice; from the 1660s every household was registered at a Buddhist temple (terauke, the '
        'danka system); band from the literature', '神佛习合；1660年代起每户须在佛寺登记（寺请制度、檀家制度）；依文献估计'))
EMP = ('censuses of 1920–1940 of Japan proper, Korea and Taiwan', '1920—1940年日本本土、朝鲜与台湾的人口普查')
add('P01032', 'ethnic_group', 'eth.yamato', 'predominant', 1868, 1910, note=YAMATO)
add('P01032', 'ethnic_group', 'eth.yamato', 'majority', 1910, None, note=(
    'Yamato about seven tenths of the empire after the annexation of Korea (' + EMP[0] + ')',
    '吞并朝鲜后大和民族约占帝国人口七成（' + EMP[1] + '）'))
add('P01032', 'ethnic_group', 'eth.korean', 'major', 1910, None, note=(
    'Koreans of the Government-General of Korea, about 21–23% (' + EMP[0] + ')', '朝鲜总督府治下的朝鲜人，约占21%—23%（' + EMP[1] + '）'))
add('P01032', 'ethnic_group', 'eth.han', 'small', 1895, 1909, note=(
    'Han of Taiwan, about 6% of the empire in 1905; under 5% after the annexation of Korea', '台湾汉族，1905年约占帝国人口6%；吞并朝鲜后不足5%'))
add('P01032', 'language', 'lang.japanese', 'predominant', 1868, 1910, note=JP)
add('P01032', 'language', 'lang.japanese', 'majority', 1910, None, note=(
    'Japanese, first language of about seven tenths of the empire after the annexation of Korea', '吞并朝鲜后约七成人口以日语为母语'))
add('P01032', 'language', 'lang.korean', 'major', 1910, None, note=('Korean, first language of the Koreans (about 21–23%)', '朝鲜语，朝鲜人的母语（约21%—23%）'))
add('P01032', 'language', 'lang.southern_min', 'small', 1895, 1909, note=(
    'Taiwanese Hokkien, first language of most Han of Taiwan (about 6% of the empire in 1905)', '台湾闽南语，多数台湾汉族的母语（1905年约占帝国人口6%）'))
if D3_FOLK:
    add('P01032', 'religion', 'rel.mahayana_buddhism', 'majority', note=(
        'Buddhism: the Japanese households kept their temple affiliation (danka) after the separation of Shinto and Buddhism (1868), '
        'beside the state cult of the shrines; Korea and Taiwan not counted in it; band from the literature',
        '佛教：神佛分离（1868年）后日本各户仍保持寺院檀家关系，与神社国家祭祀并存；朝鲜与台湾不计在内；依文献估计'))
add('P01127', 'language', 'lang.japanese', 'predominant', cert='', note=('Japanese, the first language of almost the whole population', '日语，几乎全体人口的母语'))
if D2_JAPAN_AFFILIATION:
    BK = 'enwiki;enwiki_s541_demography;bunkacho_shukyo_nenkan'
    add('P01127', 'religion', 'rel.shinto', 'majority', pct='70.4', year='2015', src=BK, note=(
        'Shinto adherents 70.4% of the population in the Agency for Cultural Affairs yearbook of 2015 (members counted by the '
        'shrines; overlapping with the Buddhist count); in surveys about seven in ten say they have no religion',
        '文化厅2015年《宗教年鉴》神道信众占人口70.4%（由神社申报，与佛教人数重叠）；调查中约七成自称无宗教'))
    add('P01127', 'religion', 'rel.mahayana_buddhism', 'majority', pct='69.8', year='2015', src=BK, note=(
        'Buddhist adherents 69.8% of the population in the Agency for Cultural Affairs yearbook of 2015 (temple members; '
        'overlapping with the Shinto count)', '文化厅2015年《宗教年鉴》佛教信众占人口69.8%（寺院檀信徒，与神道人数重叠）'))

# =============================================================== Iranian and Turkic realms of Central Asia
TAJ = ('the Persian-speaking settled population (Tajik in the sources of the time)', '操波斯语的定居人口（时人称塔吉克）')
add('P00433', 'ethnic_group', 'eth.tajik', 'majority', None, 1040, note=(
    'Tajik majority: ' + TAJ[0] + ' of Khorasan, Sistan and Afghanistan, beside the Turkic soldiery; not assessed after the loss of '
    'Khorasan (1040); band from the literature',
    '塔吉克人为多数：呼罗珊、锡斯坦与阿富汗' + TAJ[1] + '，另有突厥军人；1040年失去呼罗珊后未评估；依文献估计'))
add('P00433', 'language', 'lang.persian', 'majority', None, 1040, note=(
    'New Persian, the spoken language of Khorasan and Afghanistan; not assessed after 1040, when the Punjab weighed more; band '
    'from the literature', '新波斯语，呼罗珊与阿富汗的口语；1040年后旁遮普比重增大，未评估；依文献估计'))
add('P00433', 'religion', 'rel.sunni_islam', 'majority', None, 1040, note=(
    'Sunni Islam majority in Khorasan and Afghanistan; the Hindus of the Punjab a minority; not assessed after 1040; band from '
    'the literature', '呼罗珊与阿富汗以逊尼派伊斯兰教为多数；旁遮普的印度教徒为少数；1040年后未评估；依文献估计'))
for s, e in ((None, 1192), (1206, None)):
    add('P00323', 'ethnic_group', 'eth.tajik', 'majority', s, e, note=(
        'Tajik majority: ' + TAJ[0] + ' of Ghur, Afghanistan and Khorasan; the Indian conquests of 1192–1206 not assessed; band '
        'from the literature', '塔吉克人为多数：古尔、阿富汗与呼罗珊' + TAJ[1] + '；1192—1206年的印度征服地未评估；依文献估计'))
    add('P00323', 'language', 'lang.persian', 'majority', s, e, note=(
        'Persian, the spoken language of Ghur, Afghanistan and Khorasan; 1192–1206 not assessed; band from the literature',
        '波斯语，古尔、阿富汗与呼罗珊的口语；1192—1206年未评估；依文献估计'))
    add('P00323', 'religion', 'rel.sunni_islam', 'majority', s, e, note=(
        'Sunni Islam majority in the Iranian lands of the realm; band from the literature', '王朝伊朗地区以逊尼派伊斯兰教为多数；依文献估计'))
add('P00323', 'religion', 'rel.hinduism', 'majority', 1192, 1206, note=(
    'After Tarain (1192) and the conquests to Bengal (1203) the Hindu population of the northern Indian plains outnumbered the '
    'Muslims of the Iranian lands, until the Indian conquests passed to the Delhi Sultanate (1206); band from the literature',
    '塔拉因之战（1192年）及东至孟加拉的征服（1203年）后，北印度平原的印度教人口多于伊朗地区的穆斯林，至印度征服地归德里苏丹国（1206年）；依文献估计'))
add('P00666', 'ethnic_group', 'eth.persian', 'majority', note=(
    'Persian majority: the settled population of Iran, Khorasan and the Transoxanian cities; the Turkic and Turco-Mongol tribes '
    'a large minority; band from the literature', '波斯人为多数：伊朗、呼罗珊及河中城市的定居人口；突厥及突厥—蒙古部落为人数较多的少数；依文献估计'))
add('P00666', 'language', 'lang.persian', 'majority', note=(
    'Persian, the spoken language of the settled majority; Chagatai Turkic of the tribes and the court a large minority; band '
    'from the literature', '波斯语，定居多数的口语；部落与宫廷的察合台语为人数较多的少数；依文献估计'))
add('P00666', 'religion', 'rel.sunni_islam', 'majority', note=(
    'Sunni Islam majority; Twelver Shia a minority in Iran; band from the literature', '逊尼派伊斯兰教为多数；十二伊玛目派在伊朗为少数；依文献估计'))

# =============================================================== Mongol Empire 1206-1215 (D4 c)
PLATEAU = (' on the Mongolian plateau before the conquests of northern China and the west (to 1215); later years not assessed',
           '，指征服华北与西方之前的蒙古高原（至1215年）；此后未评估')
add('P00561', 'ethnic_group', 'eth.mongol', 'predominant', None, 1215, ep='circa', note=(
    'Mongols: the steppe tribes united in 1206 (Mongols, Tatars, Merkits, Keraits, Naimans) took the Mongol name' + PLATEAU[0]
    + '; band from the literature', '蒙古人：1206年统一的草原诸部（蒙古、塔塔儿、蔑儿乞、克烈、乃蛮）统称蒙古' + PLATEAU[1] + '；依文献估计'))
add('P00561', 'language', 'lang.middle_mongol', 'majority', None, 1215, ep='circa', note=(
    'Middle Mongol majority; the Naimans and Keraits are often held to have spoken Turkic' + PLATEAU[0] + '; band from the literature',
    '中古蒙古语为多数；乃蛮、克烈常被认为操突厥语' + PLATEAU[1] + '；依文献估计'))
add('P00561', 'religion', 'rel.tengrism', 'majority', None, 1215, ep='circa', note=(
    'Tengrism majority; the Keraits, Naimans and Önggüt were largely Christians of the Church of the East' + PLATEAU[0]
    + '; band from the literature', '腾格里信仰为多数；克烈、乃蛮、汪古多信奉景教' + PLATEAU[1] + '；依文献估计'))

# =============================================================== Afghanistan
PASH = ('Pashtuns about 40–42% in the estimates (no census has asked ethnicity)', '普什图人在各项估计中约占40%—42%（历次人口普查未调查民族）')
TAJK = ('Tajiks about 25–30% in the estimates (no census has asked ethnicity)', '塔吉克人在各项估计中约占25%—30%（历次人口普查未调查民族）')
PSL = ('Pashto, first language of about 40–55% in the estimates', '普什图语，各项估计中约40%—55%人口的母语')
DRL = ('Dari (Afghan Persian), first language of about 25–35% in the estimates and the common language', '达里语（阿富汗波斯语），各项估计中约25%—35%人口的母语，亦为通用语')
SUN = ('Sunni Islam (Hanafi), about 85–90%', '逊尼派伊斯兰教（哈乃斐派），约85%—90%')
SHI = ('Shia Islam, about 10–15%, mostly Hazaras', '什叶派伊斯兰教，约10%—15%，以哈扎拉人为主')
AFS = 'enwiki;enwiki_s541_demography'
for pid, eth_p, eth_t in (('P00965', 1, 1), ('P01359', 1, 1), ('P01241', 0, 1), ('P01268', 0, 1), ('P01418', 0, 1),
                          ('P01327', 1, 0), ('P01348', 0, 1)):
    if eth_p:
        add(pid, 'ethnic_group', 'eth.pashtun', 'major', note=PASH, src=AFS)
    if eth_t:
        add(pid, 'ethnic_group', 'eth.tajik', 'major', note=TAJK, src=AFS)
    add(pid, 'language', 'lang.pashto', 'major', note=PSL, src=AFS)
    add(pid, 'language', 'lang.persian', 'major', note=DRL, src=AFS)
    add(pid, 'religion', 'rel.sunni_islam', 'predominant', note=SUN, src=AFS)
    if pid == 'P00965':
        add(pid, 'religion', 'rel.twelver_islam', 'minor', 1919, None, note=(
            SHI[0] + ', in the realm from the conquest of the Hazarajat (1890s)', SHI[1] + '，哈扎拉贾特被征服（1890年代）后计入'), src=AFS)
    else:
        add(pid, 'religion', 'rel.twelver_islam', 'minor', note=SHI, src=AFS)

# =============================================================== former Soviet Central Asia and Mongolia
C89 = lambda x: (x, x)
KZ = 'enwiki;enwiki_s541_demography;demoscope_censuses;census_kazakhstan_2021'
add('P01315', 'ethnic_group', 'eth.kazakh', 'major', None, 1997, ep='circa', src=KZ, note=(
    'Kazakhs 39.7% at the census of 1989 and 53.4% in 1999', '1989年人口普查哈萨克人39.7%，1999年53.4%'))
add('P01315', 'ethnic_group', 'eth.kazakh', 'majority', 1997, None, sp='circa', pct='70.4', year='2021', src=KZ, cert='', note=(
    'Kazakhs 53.4% at the census of 1999, 63.1% in 2009 and 70.4% in 2021', '1999年人口普查哈萨克人53.4%，2009年63.1%，2021年70.4%'))
add('P01315', 'ethnic_group', 'eth.russian', 'major', None, 2014, ep='circa', pct='23.7', year='2009', src=KZ, cert='', note=(
    'Russians 37.4% at the census of 1989, 30.0% in 1999 and 23.7% in 2009', '1989年人口普查俄罗斯人37.4%，1999年30.0%，2009年23.7%'))
add('P01315', 'ethnic_group', 'eth.russian', 'minor', 2014, None, sp='circa', pct='15.5', year='2021', src=KZ, cert='', note=(
    'Russians 15.5% at the census of 2021', '2021年人口普查俄罗斯人15.5%'))
add('P01315', 'ethnic_group', 'eth.german', 'small', None, 1993, ep='circa', src=KZ, note=(
    'Germans 5.8% at the census of 1989; most emigrated to Germany in the early 1990s', '1989年人口普查德意志人5.8%；1990年代初多数迁往德国'))
add('P01315', 'ethnic_group', 'eth.ukrainian', 'small', None, 1993, ep='circa', src=KZ, note=(
    'Ukrainians 5.4% at the census of 1989 and 3.7% in 1999', '1989年人口普查乌克兰人5.4%，1999年3.7%'))
RUSL = ('Russian, first language of the Russian, Ukrainian, German and other European minorities and of many urban Kazakhs',
        '俄语，俄罗斯、乌克兰、德意志等欧洲裔少数民族及许多城市哈萨克人的母语')
add('P01315', 'language', 'lang.kazakh', 'major', None, 1997, ep='circa', src=KZ, note=(
    'Kazakh, first language of most Kazakhs (39.7% at the census of 1989)', '哈萨克语，多数哈萨克人的母语（1989年人口普查哈萨克人39.7%）'))
add('P01315', 'language', 'lang.kazakh', 'majority', 1997, None, sp='circa', src=KZ, note=(
    'Kazakh, first language of most Kazakhs (70.4% at the census of 2021); many urban Kazakhs speak Russian first',
    '哈萨克语，多数哈萨克人的母语（2021年人口普查哈萨克人70.4%）；许多城市哈萨克人以俄语为第一语言'))
add('P01315', 'language', 'lang.russian', 'majority', None, 1994, ep='circa', src=KZ, note=RUSL)
add('P01315', 'language', 'lang.russian', 'major', 1994, None, sp='circa', src=KZ, note=RUSL)

TJ = 'enwiki;enwiki_s541_demography;demoscope_censuses;census_tajikistan_2020'
add('P01322', 'ethnic_group', 'eth.tajik', 'majority', None, 2001, ep='circa', pct='79.9', year='2000', src=TJ, note=(
    'Tajiks 62.3% at the census of 1989 and 79.9% in 2000', '1989年人口普查塔吉克人62.3%，2000年79.9%'))
add('P01322', 'ethnic_group', 'eth.tajik', 'predominant', 2001, None, sp='circa', pct='86.1', year='2020', src=TJ, cert='', note=(
    'Tajiks 84.3% at the census of 2010 and 86.1% in 2020', '2010年人口普查塔吉克人84.3%，2020年86.1%'))
add('P01322', 'ethnic_group', 'eth.uzbek', 'major', None, 1994, ep='circa', src=TJ, note=(
    'Uzbeks 23.5% at the census of 1989 and 15.3% in 2000', '1989年人口普查乌兹别克人23.5%，2000年15.3%'))
add('P01322', 'ethnic_group', 'eth.uzbek', 'minor', 1994, None, sp='circa', pct='11.3', year='2020', src=TJ, cert='', note=(
    'Uzbeks 15.3% at the census of 2000, 13.8% in 2010 and 11.3% in 2020', '2000年人口普查乌兹别克人15.3%，2010年13.8%，2020年11.3%'))
add('P01322', 'ethnic_group', 'eth.russian', 'small', None, 1993, ep='circa', src=TJ, note=(
    'Russians 7.6% at the census of 1989; most left during the civil war of 1992–1993 (1.1% in 2000)',
    '1989年人口普查俄罗斯人7.6%；1992—1993年内战期间多数离开（2000年1.1%）'))
add('P01322', 'language', 'lang.tajik', 'majority', None, 2001, ep='circa', src=TJ, note=(
    'Tajik, first language of the Tajiks (62.3% at the census of 1989)', '塔吉克语，塔吉克人的母语（1989年人口普查塔吉克人62.3%）'))
add('P01322', 'language', 'lang.tajik', 'predominant', 2001, None, sp='circa', src=TJ, note=(
    'Tajik, first language of the Tajiks (86.1% at the census of 2020)', '塔吉克语，塔吉克人的母语（2020年人口普查塔吉克人86.1%）'))
add('P01322', 'language', 'lang.uzbek', 'major', None, 1994, ep='circa', src=TJ, note=('Uzbek, first language of the Uzbeks (23.5% in 1989)', '乌兹别克语，乌兹别克人的母语（1989年23.5%）'))
add('P01322', 'language', 'lang.uzbek', 'minor', 1994, None, sp='circa', src=TJ, note=('Uzbek, first language of the Uzbeks (11.3% in 2020)', '乌兹别克语，乌兹别克人的母语（2020年11.3%）'))
add('P01322', 'language', 'lang.russian', 'small', None, 1993, ep='circa', src=TJ, note=(
    'Russian, first language of the Russian and other European minorities (about 9% in 1989) until their departure in the civil war',
    '俄语，俄罗斯等欧洲裔少数民族的母语（1989年约9%），内战中其多数离开'))

UZ = 'enwiki;enwiki_s541_demography;demoscope_censuses;census_uzbekistan_2026'
add('P01323', 'ethnic_group', 'eth.uzbek', 'majority', None, 2000, ep='circa', src=UZ, note=(
    'Uzbeks 71.4% at the census of 1989; about 80% in the official estimates of the early 2000s',
    '1989年人口普查乌兹别克人71.4%；2000年代初的官方估计约80%'))
add('P01323', 'ethnic_group', 'eth.uzbek', 'predominant', 2000, None, sp='circa', pct='89.4', year='2026', src=UZ, cert='', note=(
    'Uzbeks 89.4% in the preliminary results of the census of 2026; the share of the Tajiks (3.3%) is disputed',
    '2026年人口普查初步结果乌兹别克人89.4%；塔吉克人占比（3.3%）有争议'))
add('P01323', 'ethnic_group', 'eth.russian', 'small', None, 1997, ep='circa', src=UZ, note=(
    'Russians 8.3% at the census of 1989; under 5% after the emigration of the 1990s (1.6% in 2026)',
    '1989年人口普查俄罗斯人8.3%；1990年代迁出后不足5%（2026年1.6%）'))
add('P01323', 'language', 'lang.uzbek', 'majority', None, 2000, ep='circa', src=UZ, note=(
    'Uzbek, first language of the Uzbeks (71.4% at the census of 1989)', '乌兹别克语，乌兹别克人的母语（1989年人口普查乌兹别克人71.4%）'))
add('P01323', 'language', 'lang.uzbek', 'predominant', 2000, None, sp='circa', pct='91.3', year='2026', src=UZ, cert='', note=(
    'Uzbek named as native language by 91.3% in the preliminary results of the census of 2026', '2026年人口普查初步结果91.3%以乌兹别克语为母语'))
add('P01323', 'language', 'lang.russian', 'small', None, 2000, ep='circa', src=UZ, note=(
    'Russian, first language of the Russian and other European minorities (about a tenth in 1989); slightly over 2% in 2026',
    '俄语，俄罗斯等欧洲裔少数民族的母语（1989年约一成）；2026年略多于2%'))

TM = 'enwiki;enwiki_s541_demography;demoscope_censuses;census_turkmenistan_2022'
add('P01324', 'ethnic_group', 'eth.turkmen', 'majority', None, 2000, ep='circa', pct='76.7', year='1995', src=TM, note=(
    'Turkmen 72.0% at the census of 1989 and 76.7% in 1995', '1989年人口普查土库曼人72.0%，1995年76.7%'))
add('P01324', 'ethnic_group', 'eth.turkmen', 'predominant', 2000, None, sp='circa', pct='86.7', year='2022', src=TM, note=(
    'Turkmen 86.7% at the census of 2022 (its totals disputed)', '2022年人口普查土库曼人86.7%（总数有争议）'))
add('P01324', 'ethnic_group', 'eth.uzbek', 'small', pct='9.1', year='2022', src=TM, cert='', note=(
    'Uzbeks 9.0% at the census of 1989, 9.2% in 1995 and 9.1% in 2022', '1989年人口普查乌兹别克人9.0%，1995年9.2%，2022年9.1%'))
add('P01324', 'ethnic_group', 'eth.russian', 'small', None, 1999, ep='circa', pct='6.7', year='1995', src=TM, note=(
    'Russians 9.5% at the census of 1989 and 6.7% in 1995 (1.6% in 2022)', '1989年人口普查俄罗斯人9.5%，1995年6.7%（2022年1.6%）'))
add('P01324', 'language', 'lang.turkmen', 'majority', None, 2000, ep='circa', src=TM, note=(
    'Turkmen, first language of the Turkmen (72.0% in 1989)', '土库曼语，土库曼人的母语（1989年72.0%）'))
add('P01324', 'language', 'lang.turkmen', 'predominant', 2000, None, sp='circa', src=TM, note=(
    'Turkmen, first language of the Turkmen (86.7% in 2022)', '土库曼语，土库曼人的母语（2022年86.7%）'))
add('P01324', 'language', 'lang.uzbek', 'small', src=TM, note=('Uzbek, first language of the Uzbeks (about 9%)', '乌兹别克语，乌兹别克人的母语（约9%）'))
add('P01324', 'language', 'lang.russian', 'small', None, 1999, ep='circa', src=TM, note=(
    'Russian, first language of the Russian and other European minorities (about a tenth in 1989)', '俄语，俄罗斯等欧洲裔少数民族的母语（1989年约一成）'))

KG = 'enwiki;enwiki_s541_demography;demoscope_censuses'
add('P01307', 'language', 'lang.kyrgyz', 'majority', src=KG, note=(
    'Kyrgyz, first language of the Kyrgyz (52.4% at the census of 1989, 70.9% in 2009)', '吉尔吉斯语，吉尔吉斯人的母语（1989年人口普查52.4%，2009年70.9%）'))
add('P01307', 'language', 'lang.uzbek', 'minor', src=KG, note=(
    'Uzbek, first language of the Uzbeks (12.9% in 1989, 14.3% in 2009)', '乌兹别克语，乌兹别克人的母语（1989年12.9%，2009年14.3%）'))
RUKG = ('Russian, first language of the Russian, Ukrainian and German minorities (about 26% in 1989, 14% in 1999 and 9% in 2009)',
        '俄语，俄罗斯、乌克兰、德意志等少数民族的母语（1989年约26%，1999年约14%，2009年约9%）')
add('P01307', 'language', 'lang.russian', 'major', None, 1993, ep='circa', src=KG, note=RUKG)
add('P01307', 'language', 'lang.russian', 'minor', 1993, 2004, sp='circa', ep='circa', src=KG, note=RUKG)
add('P01307', 'language', 'lang.russian', 'small', 2004, None, sp='circa', src=KG, note=RUKG)
add('P01329', 'language', 'lang.mongolian', 'predominant', src='enwiki', note=(
    'Mongolian (Khalkha and the other Mongol dialects), first language of the Mongols (95.6% at the census of 2020); the Kazakhs '
    'about 4%', '蒙古语（喀尔喀及其他蒙古方言），蒙古人的母语（2020年人口普查占95.6%）；哈萨克人约4%'))

# =============================================================== primary rows (standards §7.5) for the pairs touched
STATUS = {'language': ('official',), 'ethnic_group': ('ruling',), 'religion': ('official',)}


def years(r, pid):
    a, b = yrs(r, pid)
    return b - a + 1


changed_primary = []
for pid, att in sorted(touched):
    rs = [r for r in A if r['polity_id'] == pid and r['attribute'] == att]
    cur = [r for r in rs if r['is_primary'] == 'true']
    stat = [r for r in rs if r['role'] in STATUS[att]]
    if stat:
        continue                                      # a status row stays primary (unchanged by this session)
    prevs = [r for r in rs if r['role'] in BANDS]
    top = min(BANDS.index(r['role']) for r in prevs)
    tops = [r for r in prevs if BANDS.index(r['role']) == top]
    # the value whose rows at the top band cover most years
    tot = collections.Counter()
    for r in tops:
        tot[r['value_id']] += years(r, pid)
    pct = collections.defaultdict(float)
    for r in tops:
        pct[r['value_id']] = max(pct[r['value_id']], float(r['share_pct'] or 0))
    keep = cur[0]['value_id'] if len(cur) == 1 and cur[0]['role'] == BANDS[top] else ''
    # most years at the top band; ties go to the stored primary, then to the larger recorded share
    best_val = max(sorted(tot), key=lambda v: (tot[v], v == keep, pct[v]))
    if keep == best_val:
        continue
    new = sorted([r for r in tops if r['value_id'] == best_val], key=lambda r: -years(r, pid))[0]
    for r in rs:
        want = 'true' if r is new else 'false'
        if r['is_primary'] != want:
            d.set_attribute(pid, att, r['value_id'], r['role'], r['start'], source=r['source'] or 'enwiki', is_primary=want,
                            reason='primary row by standards §7.5 after the Tier A fill')
    changed_primary.append((pid, att, new['value_id'], new['role'], new['start']))

print(f'{SES}: rows {dict(cnt)}; primary set {len(changed_primary)}; skipped {len(skipped)}')
for c in changed_primary:
    print('  primary', c)
for s in skipped:
    print('  skipped', s)


# =============================================================== standards v1.83 (§7.1) and the version constant
def edit(path, old, new):
    if DRY:
        return
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    assert t.count(old) == 1, (path, old[:60])
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t.replace(old, new))


ST = 'docs/standards.md'
EVID = '- **Evidence:** a prevalence row needs a source;'
NEW = ('- **No religion (v1.83):** where a census or a national survey of self-identification measures the share of people with no '
       'religion, it is a prevalence row of the value *No religious affiliation* (`rel.unaffiliated`); it is never a status row and '
       'never inferred. Where a state counts affiliation by membership of the religious bodies instead (Japan\'s religious yearbook), '
       'those counts are used and may overlap.\n'
       '- **Shared folk religion (v1.83):** where the population practised a shared cult of ancestors and local gods in which the '
       'organised religions merged, that cult is its affiliation (Chinese folk religion in the Chinese states, Shinbutsu-shugo in '
       'Japan before 1868), recorded as `probable` from the literature.\n' + EVID)
if D1_UNAFFILIATED:
    edit(ST, EVID, NEW)
edit(ST, "**Status:** **v1.82** (amendments to frozen v1.0) · 2026-12-16", "**Status:** **v1.83** (amendments to frozen v1.0) · 2026-12-16")
edit(ST, "Latest: **v1.82 (S540, Xuhui; S538 D8 a)**",
     "Latest: **v1.83 (S541, Xuhui; S541 D1 a, D3 a)** §7.1: the value *No religious affiliation* where a census or national survey "
     "measures it; a shared folk religion as the population's affiliation. Before: **v1.82 (S540, Xuhui; S538 D8 a)**")
SH = 'docs/standards-history.md'
with open(SH, encoding='utf-8', newline='') as f:
    h = f.read()
anchor = next(l for l in h.split('\n') if l.startswith('→ **v1.82 (S540'))
edit(SH, anchor, anchor + "\n→ **v1.83 (S541, Xuhui; S541 D1 a, D3 a)** §7.1: *No religious affiliation* (`rel.unaffiliated`) is a "
     "prevalence value where a census or a national survey of self-identification measures the share with no religion, never a status "
     "and never inferred; membership counts of the religious bodies used where a state counts affiliation so (Japan), overlapping; a "
     "shared folk religion of ancestors and local gods (Chinese folk religion, Shinbutsu-shugo) is the population's affiliation where "
     "the sources describe it, `probable`")
edit('scripts/build.py', "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.33', '1.82', '4.7'",
     "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.33', '1.83', '4.7'")
if not DRY:
    d.save()
