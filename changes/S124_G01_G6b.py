"""S124 — S3-G01-G6b: East Asia gap-filling, the Sengoku daimyō, part 2 (the Chūgoku and Kyūshū houses; Muromachi and Azuchi–Momoyama
re-measured). PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S124-G01-G6b.md. Template: changes/S123_G01_G6a.py.

Rules applied as decided in S123 (standards v1.40, I6 filter-table row for the Sengoku daimyō): F3 alone (S123 D1 a); F3 as a gate, the
span from de facto independence (D2 a); hinterland = the home province; end at destruction, at an overlord installing the head, or at
submission to the Oda or Toyotomi so that the house's wars need their leave. Measures under §7b: no double counting (S109 Tang precedent:
the realm less the domains that are polities; the houses below the filter stay with the realm).

Scope (Xuhui's G6b list split by size under the S119 rule, 2026-11-11): G6b = the two re-measures, the Chūgoku and Kyūshū houses (Ōuchi, Amago,
Mōri, Ōtomo; Shimazu by D1) and the western one-province records; G6c = Kinai and Shikoku (Hosokawa, Miyoshi, Chōsokabe), the Hongan-ji with
the Kaga ikki (X0255), Date (X0245) and Satomi (X0244).

Switches (recommendation first):
  D1 'a' Shimazu recorded 'filter': Satsuma itself unified only in 1570, Ōsumi wholly held from 1574 and Hyūga from 1577, so the house ruled beyond
     its home province for about 13 years (1574–1587) | 'b' Shimazu added 1550–1587, reading the western Ōsumi districts held from 1554
     (Kajiki, Iwatsurugi, Kamō) as beyond the hinterland (about 33 years).
  D2 'a' Japan (Azuchi–Momoyama) 1573–1582 measured with the Tokugawa provinces (Mikawa, Tōtōmi, Suruga), Ieyasu being Nobunaga's vassal by
     1582 (jawiki "織田信長", citing Hirano 2014, Hirai 2017, Shiba 2017) | 'b' without them (the Tokugawa as an ally).
  D3 'a' Muromachi's Sengoku phase measured as the realm less the domains that are polities in 1468 (S109 Tang precedent) | 'b' the shogun's
     own sphere only, the five Home Provinces (as Tang 904–907, S111).

Run from the repo root:  python changes/S124_G01_G6b.py   then  python scripts/validate.py
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S124_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S124')
DATE = '2026-11-11'
EA = 'reg.east_asia'
MURO, AZUCHI = 'P00639', 'P00807'
E_ONIN = 'E00571'
SHIM = SW['D1'] == 'b'

# ------------------------------------------------------------------ sources
KBN = 'Read on Kotobank (kotobank.jp) in the built-in browser on 2026-11-11'
KB = {
    'ouchi': ('kb_ouchi', 'Kaitei shinban Sekai daihyakka jiten, Heibonsha, "Ōuchi-shi" (大内氏), Matsuoka Hisato; Nipponica, Hokazono Toyoki; '
              'Yamakawa Nihonshi shōjiten; Britannica Japan', 'https://kotobank.jp/word/大内氏-39020',
              'Masahiro (head 1465) the Western army\'s mainstay in the Ōnin War, home 1477 and into Kyushu against the Shōni; Yoshioki restored '
              'the shogun Yoshitane in Kyoto (1508) and held power there ten years as kanrei-dai; Yoshitaka shugo of seven provinces (Suō, Nagato, '
              'Aki, Iwami, Bingo, Buzen, Chikuzen), trade with Ming and Korea, Yamaguchi culture, Xavier admitted; Sue Harukata killed Yoshitaka '
              '(1551) and set up Yoshinaga; Sue fell at Itsukushima (1555) and Yoshinaga killed himself at Chōfu (1557), ending the house'),
    'amago': ('kb_amago', 'Nipponica, "Amago-shi" (尼子氏), Ike Susumu; Hyakka jiten Mypedia', 'https://kotobank.jp/word/尼子氏',
              'Kiyosada pacified Izumo from Toda Gassan Castle in the Ōnin War; Tsunehisa expelled the shugo Kyōgoku Masataka (1486) and began the '
              'way to sengoku daimyō, at his height holding the kokujin of eleven provinces from Iwami to Harima; Haruhisa failed against the Mōri '
              '(1541); the kokujin left as the Mōri advanced after 1557; Toda fell and Yoshihisa surrendered (1566); the revival under Katsuhisa '
              'ended 1578'),
    'mori': ('kb_mori', 'Kaitei shinban Sekai daihyakka jiten, "Mōri-shi" (毛利氏); Nipponica, Tatehana Makoto', 'https://kotobank.jp/word/毛利氏',
             'Motonari a dependant of the Ōuchi until he broke with them (1554), destroyed Sue Harukata at Itsukushima (1555) and the Ōuchi (1557), '
             'took Iwami silver (1562) and the Amago (1566), "ten provinces of the Chūgoku"; Terumoto fought Nobunaga from 1576, made peace with '
             'Hideyoshi at Takamatsu (1582) and kept the Chūgoku west of Bitchū in the division of provinces; served Hideyoshi (8 provinces, '
             '1.12 million koku, 1591)'),
    'otomo': ('kb_otomo', 'Kaitei shinban Sekai daihyakka jiten, "Ōtomo-shi" (大友氏), Kimura Tadao; Hyakka jiten Mypedia', 'https://kotobank.jp/word/大友氏',
              'Shugo of Bungo; Chikaharu and Yoshinaga after the 1496 crisis; Yoshiaki took Higo (shugo) and surveyed houses; Sōrin (Yoshishige) '
              'took Buzen, Chikuzen, Hizen and Higo, shugo of six provinces and nominal Kyushu tandai, Nanban ships at Hakata and Funai; Yoshimune '
              'defeated at Mimikawa (1578), unable to stop the Shimazu, asked Hideyoshi for help, which brought the Kyushu campaign'),
    'shimazu': ('kb_shimazu', 'Nipponica, "Shimazu-shi" (島津氏), Miki Yasushi; Hyakka jiten Mypedia', 'https://kotobank.jp/word/島津氏',
                'Shugo of Satsuma, Ōsumi and Hyūga; wars among the branches from the Bunmei era; Tadayoshi and Takahisa of the Isaku–Sōshū line '
                'entered Kagoshima (1550) and remade the house as a sengoku daimyō; Takahisa and Yoshihisa reunited the three provinces and '
                'nearly conquered Kyushu, then were defeated by Toyotomi Hideyoshi (1587) and kept the three provinces'),
    'west': ('kb_clans_west', 'Kotobank clan entries for the western records: Sekai daihyakka on Ryūzōji (Moriyama Tsuneo), Yamana, Akamatsu '
             '(Kishida Hiroshi), Kōno (Yamauchi Yuzuru), Uragami (Katō Masumoto), Shōni (Saeki Kōji), Itō (Gomi Katsuo), Sagara; Nipponica on '
             'Ukita (Tatehana Makoto), Kikuchi (Kudō Keiichi), Kyōgoku', 'https://kotobank.jp/',
             'Home provinces, F3 years and ends of the western houses screened in G6b'),
}
for k, (sid, cit, url, what) in KB.items():
    d.add_source(sid, cit, url, DATE, KBN + ': ' + what)
d.add_source('keicho1598', 'Province assessments of Keichō 3 (1598), "Keichō sannen kenchi mokuroku", in Nonaka Jun ed., Dai Nihon sozeishi (1908), '
             'as tabulated in jawiki "石高" (旧国別石高の変遷)', 'https://ja.wikipedia.org/wiki/石高', DATE,
             'Read through the MediaWiki API in the built-in browser: the Taikō survey assessment of every province (total 18,509,043 koku), used '
             'as the share of Japan\'s population held by a domain; the original not read, so certainty stays disputed')
K = {k: v[0] for k, v in KB.items()}
W = 'enwiki;jawiki'


# ------------------------------------------------------------------ vocabulary
def place(pid, en, zh, men, mzh, nen, nzh, req, src=W):
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='JPN', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)


d.add_term('titles', source=W + ';' + K['ouchi'], id='title.shugodai', en='Shugodai', zh='守护代', gender='n',
           note_en='Deputy of a shugo governing his province; in the Sengoku period often the real power (Sue of Suō, Amago of Izumo)',
           note_zh='守护之代官，治理其国；战国时代常为实权者（周防陶氏、出云尼子氏）')


# ------------------------------------------------------------------ helpers (as S123)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': 'A', 'present_day_codes': 'JPN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s, e, title='title.daimyo', role='monarch', alt_en='', alt_zh='', nen='', nzh='', src=W, cert=''):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), certainty=cert,
                       alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, att, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    if not links:
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def G(g, en, zh):
    return (g, en, zh)
B_ = lambda en, zh: G('B', en, zh)
C_ = lambda en, zh: G('C', en, zh)
D_ = lambda en, zh: G('D', en, zh)
TECH = C_('The ordinary technology of Japan in its time.', '其时日本通行之技术。')
TECH_G = C_('Japanese technology of its time; matchlocks from the 1550s.', '其时日本之技术；1550年代起有火绳枪。')
def rate(pid, grades):
    phs = ids(pid)
    assert len(phs) == len(grades), (pid, phs, len(grades))
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;jawiki', rated_on=DATE, **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
def jp_attrs(pid, s, e, src):
    attr(pid, 'ethnic_group', 'eth.yamato', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.japanese', 'official', s, e, src=W, nen='Letters and deeds in Japanese', nzh='文书、判物用日语')
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, primary='false', src=W, nen='Formal documents, house codes and temple '
         'records in Literary Chinese (kanbun)', nzh='正式文书、家法与寺社记录用汉文')
    attr(pid, 'religion', 'rel.shinbutsu_shugo', 'official', s, e, src=W, nen='Kami cults and Buddhism together, as in Muromachi Japan',
         nzh='神佛习合，与室町日本同')
    attr(pid, 'government_type', 'gov.mon.feudal', '', s, e, src=src, nen='A hereditary lord ruling through vassals holding fiefs for military '
         'service, with his own laws and courts', nzh='世袭领主以负军役之受封家臣统治，自有法令与裁判')
NOM = ' (Nominal suzerainty of the Muromachi shogunate does not disqualify: I1; shugo appointments and court titles were investiture, I5 V1.)'
NOMZ = '（室町幕府之名义宗主权不影响：I1；守护任命与朝廷官位属册封，I5 V1。）'
GATE_EN = 'I6 F3 used as a gate (S123 D2 a): the house is counted from its de facto independence. '
GATE_ZH = 'I6 F3作为门槛（S123 D2 a）：自其事实独立起计。'

# ------------------------------------------------------------------ measures: province areas and the 1598 assessments
KOKU = dict(山城=225, 大和=449, 河内=242, 和泉=142, 摂津=356, 伊賀=100, 伊勢=567, 志摩=18, 尾張=572, 三河=291, 遠江=255, 駿河=150, 甲斐=228,
            近江=775, 美濃=540, 飛騨=38, 信濃=408, 上野=496, 若狭=85, 越前=499, 加賀=356, 能登=210, 越中=380, 丹波=264, 丹後=111, 但馬=114,
            因幡=89, 伯耆=101, 出雲=187, 石見=112, 隠岐=5, 播磨=359, 美作=186, 備前=224, 備中=177, 備後=186, 安芸=194, 周防=168, 長門=131,
            淡路=62, 筑前=336, 筑後=266, 豊前=140, 豊後=418, 肥前=310, 肥後=341, 日向=120, 大隅=175, 薩摩=283)   # thousand koku, Keichō 3
KOKU_TOT = 18509
AREA = dict(山城=1.0, 大和=3.7, 河内=1.0, 和泉=0.9, 摂津=2.0, 伊賀=0.7, 伊勢=4.0, 志摩=0.3, 尾張=1.9, 三河=3.3, 遠江=3.5, 駿河=2.9, 甲斐=4.5,
            信濃=13.6, 上野=6.4, 美濃=6.4, 飛騨=4.2, 近江=4.0, 若狭=1.1, 越前=3.1, 加賀=2.1, 能登=2.1, 越中=4.2, 丹波=3.5, 丹後=1.1, 但馬=2.1,
            播磨=3.8, 淡路=0.6, 因幡=1.8, 伯耆=1.7, 出雲=2.65, 石見=3.7, 隠岐=0.35, 備前=1.9, 備中=2.9, 美作=2.3, 備後=4.3, 安芸=4.2, 周防=3.1,
            長門=3.0, 豊前=1.8, 筑前=2.6, 筑後=1.6, 豊後=5.3, 肥前=5.7, 肥後=7.4, 日向=7.7, 大隅=4.1, 薩摩=3.9)  # thousand km², from prefectures
def japan(y):
    """Japan's population (million), log-linear between Farris's 10.05 million (1450) and 14.6 million for 1600 (P00807-02, S99)."""
    return 10.05 * math.exp(math.log(14.6 / 10.05) * (y - 1450) / 150)
def dom(y, parts):
    a = sum(AREA[p] * f for p, f in parts.items())
    k = sum(KOKU[p] * f for p, f in parts.items())
    return round(a, 1), round(japan(y) * k / KOKU_TOT, 2), k
MSRC = 'keicho1598;farris2009;jawiki'
ME = (' Area: sum of the provinces (present prefecture areas apportioned between provinces; parts of provinces estimated). Population: '
      'Japan\'s total in that year (log-linear between Farris\'s 10.05 million in 1450 and 14.6 million for 1600) times the provinces\' share of '
      'the 1598 assessment ({k:,.0f} of 18,509 thousand koku).')
MZ = (' 面积：诸国面积之和（以今都府县面积分配于各国；部分领有之国按估计）。人口：当年日本总人口（于Farris之1450年1005万与1600年1460万之间对数插值）乘以'
      '诸国于1598年检地石高中之比重（{k:,.0f}千石／18,509千石）。')
def MD(sid, y, parts, en, zh, src):
    a, p, k = dom(y, parts)
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= y <= int(ph['end']), (sid, y)
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=y, area_method='estimate', area_source=src + ';' + MSRC, area_certainty='disputed',
                  population_m=f'{p:g}', population_year=y, population_method='estimate', population_source=src + ';' + MSRC,
                  population_certainty='disputed', note_en=(en + ME.format(k=k)).strip(), note_zh=(zh + MZ.format(k=k)).strip(), source=src)
    return a, p


# ================================================================== 1. Ōuchi, 1467–1557
SRC_O = W + ';' + K['ouchi']
place('place.yamaguchi', 'Yamaguchi', '山口', 'Yamaguchi, Yamaguchi', '山口市', 'Yamaguchi in Suō, the Ōuchi residence and castle town (the '
      '"western Kyoto") from the 1360s to 1557.', '周防山口，1360年代至1557年大内氏之居馆与城下町（“西京”）。', 'Yamaguchi, Yamaguchi', src=SRC_O)
OUCHI = newp('ouchi', fields={'name_en': 'Ōuchi', 'name_zh': '大内氏', 'founder_en': 'Ōuchi Masahiro', 'founder_zh': '大内政弘', 'enwiki': 'Ōuchi clan'},
    spans=[{'start': 1467, 'end': 1557, 'certainty': 'probable', 'source': SRC_O,
            'note_en': 'From 1467: Ōuchi Masahiro, shugo of Suō, Nagato, Buzen and Chikuzen since 1465, marched to Kyoto as the mainstay of the '
                       'Western army against the shogun\'s Eastern side (Sekai daihyakka "Ōuchi-shi", on Kotobank); from then the house made its own '
                       'wars and peace. Back in Yamaguchi (1477) he drove the Shōni from Chikuzen; Yoshioki restored the shogun Ashikaga '
                       'Yoshitane in Kyoto (1508) and ruled there for ten years as kanrei-dai; Yoshitaka was shugo of seven provinces (Suō, Nagato, '
                       'Aki, Iwami, Bingo, Buzen, Chikuzen), monopolised the tally trade with Ming China after the Ningbo incident (1523) and made '
                       'Yamaguchi a "western Kyoto". ' + GATE_EN + 'I6 F3: four to seven provinces throughout.' + NOM + ' Nominal start: the 1360s '
                       '(Ōuchi Hiroyo shugo of Suō and Nagato). Ends 1557: Sue Harukata killed Yoshitaka (Tainei-ji, 1551) and set up Ōtomo '
                       'Haruhide as Ōuchi Yoshinaga; after Sue\'s defeat at Itsukushima (1555) Mōri Motonari conquered Suō and Nagato and Yoshinaga '
                       'killed himself at Chōfu (1557). Evidence tier A (I4 v1.24): contemporary records throughout.',
            'note_zh': '1467年起：自1465年任周防、长门、丰前、筑前守护之大内政弘率兵上洛，为西军主力，与将军之东军相抗（《世界大百科事典》“大内氏”，Kotobank）；'
                       '自此大内氏自主和战。1477年返山口后逐少贰氏于筑前；义兴拥足利义稙复位（1508年），以管领代掌京都十年；义隆兼周防、长门、安艺、石见、备后、丰前、'
                       '筑前七国守护，宁波之乱（1523年）后独占对明勘合贸易，山口号称“西京”。' + GATE_ZH + 'I6 F3：始终领四至七国。' + NOMZ + '名义起始：1360年代'
                       '（大内弘世任周防、长门守护）。1557年而止：陶晴贤弑义隆（大宁寺之变，1551年），迎大友晴英为大内义长；陶氏败于严岛（1555年）后，毛利元就取周防、'
                       '长门，义长自尽于长府（1557年）。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=[P(1467, 1494, 'Reign of Ōuchi Masahiro', '大内政弘时期',
              'From the march to Kyoto in the Ōnin War (1467): the Western army, the return to Yamaguchi (1477), the wars with the Shōni in Chikuzen '
              'and the house laws (Ōuchi-ke kabegaki), to Masahiro\'s retirement (1494).',
              '自应仁之乱上洛（1467年）起：西军，返山口（1477年），与少贰氏战于筑前，定《大内家壁书》，至政弘隐退（1494年）止。'),
            P(1494, 1528, 'Reign of Ōuchi Yoshioki', '大内义兴时期',
              'From Yoshioki\'s succession (1494): the restoration of Ashikaga Yoshitane (1508), ten years in Kyoto as kanrei-dai, the Ningbo incident '
              '(1523) and the wars with the Amago in Aki, to his death (1528).',
              '自义兴继位（1494年）起：拥立足利义稙复位（1508年），以管领代在京十年，宁波之乱（1523年），与尼子氏战于安艺，至其卒（1528年）止。'),
            P(1528, 1557, 'Yoshitaka and Yoshinaga', '义隆、义长时期',
              'From Yoshitaka\'s succession (1528): the conquest of the Shōni lands, the failed siege of Toda (1543), Xavier at Yamaguchi (1551), '
              'Sue Harukata\'s coup (1551) and Yoshinaga\'s puppet rule, to the fall of the house (1557).',
              '自义隆继位（1528年）起：取少贰氏之地，围富田失败（1543年），沙勿略至山口（1551年），陶晴贤之变（1551年）与义长之傀儡统治，至大内氏亡（1557年）止。')],
    src=SRC_O, reason='Ōuchi 1467–1557, Sengoku domains (G6b; I6 F3)')
add(OUCHI, 'Ōuchi Masahiro', '大内政弘', 1467, 1494, src=SRC_O, nen='Head from 1465; retired in the autumn of 1494 and died 1495',
    nzh='1465年为家督；1494年秋隐退，1495年卒')
add(OUCHI, 'Ōuchi Yoshioki', '大内义兴', 1494, 1528, src=SRC_O, nen='Kanrei-dai in Kyoto 1508–1518; died 1528', nzh='1508—1518年在京任管领代；1528年卒')
add(OUCHI, 'Ōuchi Yoshitaka', '大内义隆', 1528, 1551, src=SRC_O, nen='Killed in Sue Harukata\'s coup at Tainei-ji (1551)', nzh='1551年陶晴贤之变中死于大宁寺')
add(OUCHI, 'Sue Harukata', '陶晴贤', 1551, 1555, role='effective_ruler', title='title.shugodai', src=SRC_O, alt_en='Sue Takafusa', alt_zh='陶隆房',
    nen='Steward (shugodai of Suō) who killed Yoshitaka and ruled through Yoshinaga; fell at Itsukushima (1555)', nzh='周防守护代，弑义隆而借义长执政；1555年败死严岛')
add(OUCHI, 'Ōuchi Yoshinaga', '大内义长', 1552, 1557, src=SRC_O, alt_en='Ōtomo Haruhide', alt_zh='大友晴英', cert='probable',
    nen='Younger brother of Ōtomo Sōrin, brought from Bungo by Sue (1552); killed himself at Chōfu (1557)', nzh='大友宗麟之弟，1552年由陶氏自丰后迎立；1557年自尽于长府')
jp_attrs(OUCHI, 1467, 1557, SRC_O)
attr(OUCHI, 'capital', 'place.yamaguchi', 'seat', 1467, 1557, src=SRC_O, nen='The Ōuchi residence at Yamaguchi', nzh='山口大内馆')
d.add_relation(OUCHI, MURO, 'vassal_of', start=1467, end=1557, certainty='probable', source=SRC_O, note_en='Nominal: shugo offices; at war with the '
               'shogun\'s side 1467–1477 and pardoned in 1477', note_zh='名义上：守护职；1467—1477年与将军一方交战，1477年获赦')

# ================================================================== 2. Amago, 1486–1566
SRC_A = W + ';' + K['amago']
place('place.gassan_toda', 'Gassan-Toda', '月山富田', 'Yasugi, Shimane', '安来市', 'Toda Gassan Castle in Izumo, the Amago seat; the point is that '
      'of Yasugi.', '出云月山富田城，尼子氏之居城；坐标取今安来市。', '~Yasugi, Shimane', src=SRC_A)
AMAGO = newp('amago', fields={'name_en': 'Amago', 'name_zh': '尼子氏', 'founder_en': 'Amago Tsunehisa', 'founder_zh': '尼子经久', 'enwiki': 'Amago clan'},
    spans=[{'start': 1486, 'end': 1566, 'certainty': 'probable', 'source': SRC_A,
            'note_en': 'From 1486: Amago Tsunehisa, shugodai of Izumo for the Kyōgoku, seized temple and shrine lands and the provincial taxes in '
                       'defiance of the shogunate, was expelled (1484) and retook Toda Gassan Castle (1486), driving the shugo Kyōgoku Masataka to '
                       'Kyoto and "beginning the way to sengoku daimyō" (Nipponica "Amago-shi", Ike Susumu; jawiki gives 1484–1486). He went on '
                       'to take Oki and Hōki and at his height held the kokujin of eleven provinces from Iwami to Harima; his grandson Haruhisa was '
                       'appointed shugo of eight provinces (1552). ' + GATE_EN + 'I6 F3: lands and lords well beyond Izumo from the 1520s, about '
                       'forty years.' + NOM + ' Nominal start: 1391–1392 (Amago Mochihisa shugodai of Izumo). Ends 1566: after Haruhisa failed at '
                       'Yoshida-Kōriyama (1541) and the Mōri advanced into the San\'in (from 1557), the kokujin left one by one; Toda fell and '
                       'Yoshihisa surrendered to Mōri Motonari (1566). The revival under Amago Katsuhisa and Yamanaka Yukimori (1569–1571, '
                       'Kōzuki 1577–1578) held no stable territory and is not a continuation. Evidence tier A (I4 v1.24): contemporary records '
                       'throughout.',
            'note_zh': '1486年起：京极氏之出云守护代尼子经久违幕命押领寺社领与段钱，1484年被逐，1486年夺回月山富田城，逐守护京极政高于京都，“始走战国大名之路”'
                       '（Nipponica“尼子氏”，池享；日文维基作1484—1486年）。其后取隐岐、伯耆，极盛时役属自石见至播磨十一国之国人；其孙晴久受任八国守护（1552年）。'
                       + GATE_ZH + 'I6 F3：自1520年代起领出云以外之地与豪族约四十年。' + NOMZ + '名义起始：1391—1392年（尼子持久任出云守护代）。1566年而止：晴久'
                       '攻吉田郡山失利（1541年），毛利氏进入山阴（1557年后），国人相继离去；富田城陷，义久降于毛利元就（1566年）。尼子胜久、山中幸盛之复兴（1569—1571年，'
                       '上月1577—1578年）无稳定领土，非其延续。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=[P(1486, 1537, 'Reign of Amago Tsunehisa', '尼子经久时期',
              'From the retaking of Toda (1486): the conquest of Izumo, Oki and Hōki and the push into Iwami, Aki and Bingo, to Tsunehisa\'s retirement '
              'in favour of his grandson (1537).', '自夺回富田（1486年）起：平出云、隐岐、伯耆，进出石见、安艺、备后，至经久传位于孙（1537年）止。'),
            P(1537, 1566, 'Haruhisa and Yoshihisa', '晴久、义久时期',
              'From Haruhisa\'s succession (1537): the march on Harima, the failure at Yoshida-Kōriyama (1541), the defeat of the Ōuchi at Toda '
              '(1543), the eight shugo offices (1552), the purge of the Shingūtō (1554) and the Mōri conquest, to the fall of Toda (1566).',
              '自晴久继位（1537年）起：进兵播磨，吉田郡山之败（1541年），富田城下击退大内（1543年），任八国守护（1552年），诛新宫党（1554年），毛利来攻，至富田城陷（1566年）止。')],
    src=SRC_A, reason='Amago 1486–1566, Sengoku domains (G6b; I6 F3)')
add(AMAGO, 'Amago Tsunehisa', '尼子经久', 1486, 1537, src=SRC_A, nen='Head by 1478; retook Toda 1486; handed the house to Haruhisa (1537), died 1541',
    nzh='1478年前为家督；1486年夺回富田；1537年传家督于晴久，1541年卒')
add(AMAGO, 'Amago Haruhisa', '尼子晴久', 1537, 1561, src=SRC_A, alt_en='Amago Akihisa', alt_zh='尼子诠久', nen='Died suddenly at Toda (January 1561)',
    nzh='1561年1月猝卒于富田')
add(AMAGO, 'Amago Yoshihisa', '尼子义久', 1561, 1566, src=SRC_A, nen='Surrendered Toda to Mōri Motonari (1566); later a retainer of the Mōri',
    nzh='1566年以富田城降毛利元就；后为毛利氏家臣')
jp_attrs(AMAGO, 1486, 1566, SRC_A)
attr(AMAGO, 'capital', 'place.gassan_toda', 'seat', 1486, 1566, src=SRC_A, nen='Toda Gassan Castle', nzh='月山富田城')
d.add_relation(AMAGO, MURO, 'vassal_of', start=1486, end=1566, certainty='probable', source=SRC_A, note_en='Nominal: Haruhisa shugo of eight '
               'provinces and in the shogun\'s retinue (1552)', note_zh='名义上：晴久任八国守护并列幕府相伴众（1552年）')

# ================================================================== 3. Mōri, 1554–1585
SRC_M = W + ';' + K['mori']
place('place.yoshida_koriyama', 'Yoshida-Kōriyama', '吉田郡山', 'Akitakata, Hiroshima', '安艺高田市', 'Kōriyama Castle at Yoshida in Aki, the Mōri '
      'seat until the move to Hiroshima (1591); the point is that of Akitakata.', '安艺吉田郡山城，毛利氏之居城，至1591年移广岛；坐标取今安艺高田市。',
      '~Akitakata, Hiroshima', src=SRC_M)
MORI = newp('mori', fields={'name_en': 'Mōri', 'name_zh': '毛利氏', 'founder_en': 'Mōri Motonari', 'founder_zh': '毛利元就', 'enwiki': 'Mōri clan'},
    spans=[{'start': 1554, 'end': 1585, 'certainty': 'probable', 'source': SRC_M,
            'note_en': 'From 1554: Mōri Motonari, a kokujin of Aki who had served the Ōuchi since 1525 and brought the kokujin of Aki and northern Bingo '
                       'under him, broke with Sue Harukata and the Ōuchi (1554) (Sekai daihyakka "Mōri-shi", on Kotobank). He destroyed Sue at '
                       'Itsukushima (1555) and the Ōuchi (1557), took the Iwami silver mine (1562) and the Amago (1566): "ten provinces of the '
                       'Chūgoku" (Nipponica). His sons Kikkawa Motoharu and Kobayakawa Takakage held the San\'in and San\'yō for the house. '
                       + GATE_EN + 'I6 F3: Suō and Nagato from 1557 and the Chūgoku beyond Aki for about 28 years.' + NOM + ' Nominal start: '
                       '1523 (Motonari head of the house). Ends 1585: Terumoto, at war with Oda Nobunaga from 1576, made peace with Hashimoto Hideyoshi '
                       'at Takamatsu (1582); in the division of provinces concluded early in 1585 the house kept the Chūgoku west of Bitchū and '
                       'thereafter fought in Shikoku (1585) and Kyushu (1586–1587) at Hideyoshi\'s orders (I5 V3). Evidence tier A (I4 v1.24): '
                       'contemporary records throughout.',
            'note_zh': '1554年起：自1525年臣属大内氏、统率安艺及备后北部国人之安艺国人毛利元就与陶晴贤及大内氏决裂（1554年）（《世界大百科事典》“毛利氏”，Kotobank）。'
                       '其后于严岛灭陶氏（1555年），灭大内氏（1557年），取石见银山（1562年），降尼子氏（1566年），“领有中国地方十国”（Nipponica）。其子吉川元春、'
                       '小早川隆景分掌山阴、山阳。' + GATE_ZH + 'I6 F3：1557年起领周防、长门，领安艺以外之中国地方约28年。' + NOMZ + '名义起始：1523年（元就继家督）。'
                       '1585年而止：自1576年与织田信长交战之辉元于备中高松与羽柴秀吉议和（1582年）；1585年初国分议定，保有备中以西之中国地方，其后奉秀吉之命出兵四国'
                       '（1585年）、九州（1586—1587年）（I5 V3）。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=[P(1554, 1566, 'Conquest of the Ōuchi and Amago lands', '经略大内、尼子旧领时期',
              'From the break with Sue Harukata (1554): Itsukushima (1555), the conquest of Suō and Nagato (1557), the Iwami silver mine (1562) and '
              'the siege of Toda, to the Amago surrender (1566).', '自与陶晴贤决裂（1554年）起：严岛（1555年），平周防、长门（1557年），取石见银山（1562年），围富田，至尼子降（1566年）止。'),
            P(1566, 1585, 'Ten provinces of the Chūgoku', '中国十国时期',
              'From the fall of Toda (1566): Motonari\'s death (1571), the war with Oda Nobunaga from 1576 (Kizugawaguchi), the siege of Takamatsu '
              'and the peace with Hideyoshi (1582), to the division of provinces (1585).',
              '自富田城陷（1566年）起：元就卒（1571年），1576年起与织田信长交战（木津川口），高松城之围与对秀吉议和（1582年），至国分（1585年）止。')],
    src=SRC_M, reason='Mōri 1554–1585, Sengoku domains (G6b; I6 F3)')
add(MORI, 'Mōri Takamoto', '毛利隆元', 1554, 1563, src=SRC_M, nen='Head from 1546 while his father kept power; died suddenly in 1563',
    nzh='1546年为家督，实权仍在其父；1563年猝卒')
add(MORI, 'Mōri Motonari', '毛利元就', 1554, 1571, role='effective_ruler', src=SRC_M, nen='Retired head (1546) holding power, guardian of Terumoto; '
    'died 1571', nzh='1546年隐退而掌实权，辅佐辉元；1571年卒')
add(MORI, 'Mōri Terumoto', '毛利辉元', 1563, 1585, src=SRC_M, nen='Head from 1563 under Motonari and his uncles; served Hideyoshi from 1585',
    nzh='1563年为家督，受元就及二叔辅佐；1585年起臣事秀吉')
jp_attrs(MORI, 1554, 1585, SRC_M)
attr(MORI, 'capital', 'place.yoshida_koriyama', 'seat', 1554, 1585, src=SRC_M, nen='Kōriyama Castle at Yoshida', nzh='吉田郡山城')
d.add_relation(MORI, MURO, 'vassal_of', start=1554, end=1573, certainty='probable', source=SRC_M, note_en='Nominal: court ranks and offices through '
               'the shogunate; Terumoto sheltered the exiled shogun Yoshiaki at Tomo from 1576', note_zh='名义上：经幕府叙任；1576年起辉元庇护流亡将军义昭于鞆')
d.add_relation(MORI, AZUCHI, 'merged_into', start=1585, certainty='probable', source=SRC_M, note_en='Division of provinces with Hideyoshi (1585)',
               note_zh='与秀吉议定国分（1585年）')
d.add_relation(OUCHI, MORI, 'merged_into', start=1557, certainty='certain', source=SRC_O, note_en='Suō and Nagato conquered by Mōri Motonari (1557)',
               note_zh='周防、长门为毛利元就所取（1557年）')
d.add_relation(AMAGO, MORI, 'merged_into', start=1566, certainty='certain', source=SRC_A, note_en='Toda surrendered to Mōri Motonari (1566)',
               note_zh='富田城降于毛利元就（1566年）')

# ================================================================== 4. Ōtomo, 1496–1586
SRC_T = W + ';' + K['otomo']
place('place.funai', 'Funai', '府内', 'Ōita (city)', '大分市', 'Funai in Bungo, the Ōtomo residence and Nanban trading port.', '丰后府内，大友氏居馆与南蛮贸易港。',
      'Ōita (city)', src=SRC_T)
OTOMO = newp('otomo', fields={'name_en': 'Ōtomo', 'name_zh': '大友氏', 'founder_en': 'Ōtomo Chikaharu', 'founder_zh': '大友亲治', 'enwiki': 'Ōtomo clan'},
    spans=[{'start': 1496, 'end': 1586, 'certainty': 'probable', 'source': SRC_T,
            'note_en': 'From 1496: after the deaths of Ōtomo Masachika and his son Yoshisuke in the civil war of 1496, Masachika\'s brother Chikaharu '
                       'took over Bungo, put down the rival claimant backed by the Ōuchi and had his son Yoshinaga confirmed shugo of Bungo, Chikugo and '
                       'Buzen (1501); from Yoshisuke\'s time the house held the levy and estate rights of all Bungo (Sekai daihyakka "Ōtomo-shi", '
                       'Kimura Tadao, on Kotobank). Yoshiaki took Higo through his brother Kikuchi Yoshitake and became its shugo; Sōrin (Yoshishige) '
                       'took Buzen, Chikuzen and parts of Hizen and Higo, held six shugo offices and the nominal Kyushu tandai, and opened Funai and '
                       'Hakata to the Portuguese. ' + GATE_EN + 'I6 F3: Chikugo and northern Higo from the 1500s–1520s, six provinces 1559–1578.'
                       + NOM + ' Nominal start: the 1190s (Ōtomo Yoshinao shugo of Bungo). Ends 1586: after Mimikawa (1578) and the Shimazu advance, '
                       'Sōrin went to Osaka (April 1586) and asked Toyotomi Hideyoshi for help as his vassal; Yoshimune kept Bungo by Hideyoshi\'s '
                       'grant (1587) until he was dispossessed (1593). Evidence tier A (I4 v1.24): contemporary records throughout.',
            'note_zh': '1496年起：大友政亲、义右父子于1496年内乱中相继死去，政亲之弟亲治掌丰后，平大内氏所支持之对立者，其子义长受任丰后、筑后、丰前守护（1501年）；'
                       '自义右时起大友氏掌握丰后全境之段钱与庄园支配权（《世界大百科事典》“大友氏”，木村忠夫，Kotobank）。义鉴借其弟菊池义武取肥后并任其守护；宗麟（义镇）'
                       '取丰前、筑前及肥前、肥后之一部，兼六国守护及名义上之九州探题，开府内、博多与葡萄牙人通商。' + GATE_ZH + 'I6 F3：1500—1520年代起领筑后及肥后北部，'
                       '1559—1578年领六国。' + NOMZ + '名义起始：1190年代（大友能直任丰后守护）。1586年而止：耳川之战（1578年）及岛津北上后，宗麟赴大坂（1586年4月）'
                       '以臣礼乞援于丰臣秀吉；义统凭秀吉之封保丰后（1587年），至1593年被改易。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=[P(1496, 1550, 'Chikaharu to Yoshiaki', '亲治至义鉴时期',
              'From Chikaharu\'s takeover (1496): Yoshinaga\'s three shugo offices (1501), the wars with the Ōuchi and the Kikuchi, Yoshiaki\'s Higo '
              'and his house survey, to the Nikai-kuzure incident (1550).', '自亲治掌家（1496年）起：义长受三国守护（1501年），与大内、菊池之战，义鉴取肥后并行家屋调查，至二阶崩之变（1550年）止。'),
            P(1550, 1586, 'Sōrin and Yoshimune', '宗麟、义统时期',
              'From Sōrin\'s succession after the Nikai-kuzure incident (1550): the six provinces, Xavier at Funai (1551), the Nanban trade, Mimikawa '
              '(1578) and the Shimazu advance, to Sōrin\'s appeal to Hideyoshi (1586).', '自二阶崩之变后宗麟继位（1550年）起：领六国，沙勿略至府内（1551年），南蛮贸易，耳川（1578年）与岛津北上，至宗麟乞援于秀吉（1586年）止。')],
    src=SRC_T, reason='Ōtomo 1496–1586, Sengoku domains (G6b; I6 F3)')
add(OTOMO, 'Ōtomo Chikaharu', '大友亲治', 1496, 1501, src=SRC_T, nen='Took over after the 1496 crisis; ruled as guardian of his son Yoshinaga after '
    '1501', nzh='1496年变后掌家；1501年后辅佐其子义长')
add(OTOMO, 'Ōtomo Yoshinaga', '大友义长', 1501, 1515, src=SRC_T, alt_en='Ōtomo Chikatada', alt_zh='大友亲匡', nen='Confirmed shugo of Bungo, Chikugo '
    'and Buzen (1501); retired 1515, died 1518', nzh='1501年受任丰后、筑后、丰前守护；1515年隐退，1518年卒')
add(OTOMO, 'Ōtomo Yoshiaki', '大友义鉴', 1515, 1550, src=SRC_T, nen='Shugo of Higo; mortally wounded in the Nikai-kuzure incident (1550)',
    nzh='兼肥后守护；1550年二阶崩之变中重伤而死')
add(OTOMO, 'Ōtomo Sōrin', '大友宗麟', 1550, 1576, src=SRC_T, alt_en='Ōtomo Yoshishige', alt_zh='大友义镇', nen='Retired 1576 (ruling jointly with '
    'Yoshimune to about 1577); baptised 1578; died 1587', nzh='1576年隐退（约至1577年与义统共治）；1578年受洗；1587年卒')
add(OTOMO, 'Ōtomo Yoshimune', '大友义统', 1576, 1586, src=SRC_T, nen='Defeated at Mimikawa (1578); kept Bungo under Hideyoshi until 1593',
    nzh='败于耳川（1578年）；在秀吉下保丰后至1593年')
jp_attrs(OTOMO, 1496, 1586, SRC_T)
attr(OTOMO, 'capital', 'place.funai', 'seat', 1496, 1586, src=SRC_T, nen='The Ōtomo residence at Funai (Sōrin also at Usuki from 1562)',
     nzh='府内大友馆（宗麟1562年后亦居臼杵）')
d.add_relation(OTOMO, MURO, 'vassal_of', start=1496, end=1573, certainty='certain', source=SRC_T, note_en='Nominal: shugo offices and the Kyushu '
               'tandai title (1559)', note_zh='名义上：守护职与九州探题（1559年）')
d.add_relation(OTOMO, AZUCHI, 'merged_into', start=1586, certainty='probable', source=SRC_T, note_en='Sōrin\'s submission to Hideyoshi at Osaka (1586)',
               note_zh='宗麟于大坂臣服秀吉（1586年）')

# ================================================================== 5. Shimazu (D1)
SHIMA = None
SRC_S = W + ';' + K['shimazu']
if SHIM:
    place('place.kagoshima', 'Kagoshima', '鹿儿岛', 'Kagoshima', '鹿儿岛市', 'Kagoshima in Satsuma, with the Shimazu Uchi Castle from 1550.',
          '萨摩鹿儿岛，1550年起有岛津氏内城。', 'Kagoshima', src=SRC_S)
    SHIMA = newp('shimazu', fields={'name_en': 'Shimazu', 'name_zh': '岛津氏', 'founder_en': 'Shimazu Takahisa', 'founder_zh': '岛津贵久', 'enwiki': 'Shimazu clan'},
        spans=[{'start': 1550, 'end': 1587, 'certainty': 'probable', 'source': SRC_S,
                'note_en': 'From 1550 (S124 D1 b): after a quarter-century of war among the Shimazu branches, Tadayoshi and Takahisa of the Isaku–Sōshū '
                           'line entered Kagoshima and "remade the house as a sengoku daimyō" (Nipponica "Shimazu-shi", Miki Yasushi, on Kotobank); '
                           'Takahisa had been adopted as heir (1526) and contested the headship since 1527. He took the western districts of Ōsumi '
                           '(Iwatsurugi 1554, Kamō 1557); Yoshihisa (head 1566) completed Satsuma (1570), Ōsumi (1574) and Hyūga (1577), destroyed '
                           'the Ōtomo army at Mimikawa (1578) and the Ryūzōji at Okitanawate (1584) and nearly conquered Kyushu. ' + GATE_EN +
                           'I6 F3 under D1 b: the Ōsumi districts from 1554 are read as beyond the hinterland (about 33 years).' + NOM + ' Nominal '
                           'start: 1197 (Koremune Tadahisa shugo of Satsuma and Ōsumi). Ends 1587: Toyotomi Hideyoshi\'s Kyushu campaign; Yoshihisa '
                           'surrendered at Taihei-ji (May 1587) and the house kept Satsuma, Ōsumi and part of Hyūga by Hideyoshi\'s grant. Evidence '
                           'tier A (I4 v1.24): contemporary records throughout.',
                'note_zh': '1550年起（S124 D1 b）：岛津诸家内争二十余年后，伊作·相州家之忠良、贵久入鹿儿岛，“以战国大名家重兴”（Nipponica“岛津氏”，三木靖，Kotobank）；'
                           '贵久1526年为养嗣子，1527年起争家督。其后取大隅西部诸郡（岩剑1554年，蒲生1557年）；义久（1566年继家督）平萨摩（1570年）、大隅（1574年）、'
                           '日向（1577年），于耳川大破大友军（1578年），冲田畷灭龙造寺隆信（1584年），几平九州。' + GATE_ZH + 'D1 b下之I6 F3：1554年起之大隅诸郡视为本国以外'
                           '（约33年）。' + NOMZ + '名义起始：1197年（惟宗忠久任萨摩、大隅守护）。1587年而止：丰臣秀吉征九州，义久于泰平寺降（1587年5月），凭秀吉之封保萨摩、'
                           '大隅及日向之一部。证据等级A（I4 v1.24）：全期有同时代记载。'}],
        phases=[P(1550, 1566, 'Reign of Shimazu Takahisa', '岛津贵久时期',
                  'From the entry into Kagoshima (1550): the Ōsumi campaigns with the first matchlocks (Iwatsurugi 1554), to Takahisa\'s retirement (1566).',
                  '自入鹿儿岛（1550年）起：征大隅，首用火绳枪（岩剑，1554年），至贵久隐退（1566年）止。'),
                P(1566, 1587, 'Reign of Shimazu Yoshihisa', '岛津义久时期',
                  'From Yoshihisa\'s succession (1566): Satsuma (1570), Ōsumi (1574) and Hyūga (1577) reunited, Mimikawa (1578), Okitanawate (1584) '
                  'and the conquest of most of Kyushu, to the surrender to Hideyoshi (1587).',
                  '自义久继位（1566年）起：复统萨摩（1570年）、大隅（1574年）、日向（1577年），耳川（1578年），冲田畷（1584年），几平九州，至降于秀吉（1587年）止。')],
        src=SRC_S, reason='Shimazu 1550–1587, Sengoku domains (G6b; I6 F3, S124 D1 b)')
    add(SHIMA, 'Shimazu Takahisa', '岛津贵久', 1550, 1566, src=SRC_S, nen='Heir 1526, head from 1527 against rival branches; retired 1566, died 1571',
        nzh='1526年为嗣子，1527年起与他支争为家督；1566年隐退，1571年卒')
    add(SHIMA, 'Shimazu Yoshihisa', '岛津义久', 1566, 1587, src=SRC_S, nen='Surrendered to Hideyoshi (1587); his brother Yoshihiro led the house\'s '
        'armies', nzh='1587年降秀吉；其弟义弘统率军队')
    jp_attrs(SHIMA, 1550, 1587, SRC_S)
    attr(SHIMA, 'capital', 'place.kagoshima', 'seat', 1550, 1587, src=SRC_S, nen='Uchi Castle at Kagoshima', nzh='鹿儿岛内城')
    d.add_relation(SHIMA, MURO, 'vassal_of', start=1550, end=1573, certainty='certain', source=SRC_S, note_en='Nominal: shugo of Satsuma, Ōsumi and '
                   'Hyūga', note_zh='名义上：萨摩、大隅、日向守护')
    d.add_relation(SHIMA, AZUCHI, 'merged_into', start=1587, certainty='certain', source=SRC_S, note_en='Surrender to Hideyoshi (1587)',
                   note_zh='降于秀吉（1587年）')

# ================================================================== 6. Events
ph = {k: ids(v) for k, v in NEW.items()}
d.link_event(E_ONIN, OUCHI, 'party', 'start', source=SRC_O)
ev('Retaking of Toda Gassan Castle', '夺回月山富田城', 'evt.siege', 1486, 1486, [(AMAGO, 'party', 'start')],
   'Amago Tsunehisa, expelled as shugodai two years before, retook Toda Gassan Castle on New Year\'s night and drove the shugo Kyōgoku Masataka out of '
   'Izumo (1484–1486 in jawiki).', '两年前被逐之守护代尼子经久于元日夜夺回月山富田城，逐守护京极政高出出云（日文维基作1484—1486年）。', src=SRC_A)
ev('Restoration of Ashikaga Yoshitane', '足利义稙复位', 'evt.restoration', 1508, 1508, [(OUCHI, 'party', ''), (MURO, 'party', '')],
   'Ōuchi Yoshioki brought the deposed shogun Ashikaga Yoshitane from Yamaguchi to Kyoto and restored him (1508); Yoshioki stayed ten years as '
   'kanrei-dai.', '大内义兴奉被废将军足利义稙自山口上洛，使之复位（1508年）；义兴以管领代留京十年。', src=SRC_O)
ev('Ningbo incident', '宁波之乱', 'evt.war', 1523, 1523, [(OUCHI, 'party', '')],
   'Rival tally-trade missions of the Ōuchi and the Hosokawa fought at Ningbo; the Ming then dealt only with the Ōuchi, who held the trade until 1547.',
   '大内、细川两家勘合贸易使团于宁波相斗；其后明朝只与大内往来，大内独占贸易至1547年。', src=SRC_O)
ev('Siege of Yoshida-Kōriyama', '吉田郡山城之战', 'evt.siege', 1540, 1541, [(AMAGO, 'party', ''), (OUCHI, 'party', '')],
   'Amago Haruhisa besieged Mōri Motonari at Yoshida-Kōriyama; an Ōuchi relief army under Sue Takafusa routed him (January 1541).',
   '尼子晴久围毛利元就于吉田郡山城；陶隆房所率大内援军大破之（1541年1月）。', src=SRC_A)
ev('First siege of Gassan-Toda Castle', '第一次月山富田城之战', 'evt.siege', 1542, 1543, [(OUCHI, 'party', ''), (AMAGO, 'party', '')],
   'Ōuchi Yoshitaka invaded Izumo and besieged Toda; the Izumo kokujin deserted him and he retreated with heavy losses (1543).',
   '大内义隆侵出云围富田城；出云国人倒戈，义隆大败而还（1543年）。', src=SRC_O)
ev('Nikai-kuzure incident', '二阶崩之变', 'evt.succession', 1550, 1550, [(OTOMO, 'party', 'phase')],
   'Retainers attacked Ōtomo Yoshiaki\'s residence to stop him passing over his heir Yoshishige (Sōrin); Yoshiaki died of his wounds and Sōrin '
   'succeeded (March 1550).', '家臣袭击大友义鉴之居馆，以阻其废嫡子义镇（宗麟）；义鉴伤重而死，宗麟继位（1550年3月）。', src=SRC_T)
ev('Tainei-ji incident', '大宁寺之变', 'evt.coup', 1551, 1551, [(OUCHI, 'party', '')],
   'Sue Takafusa (Harukata) rose against Ōuchi Yoshitaka, who killed himself at Tainei-ji in Nagato (September 1551); Sue ruled through a puppet.',
   '陶隆房（晴贤）举兵攻大内义隆，义隆自尽于长门大宁寺（1551年9月）；陶氏借傀儡执政。', src=SRC_O)
ev('Battle of Itsukushima', '严岛之战', 'evt.battle', 1555, 1555, [(MORI, 'party', ''), (OUCHI, 'party', '')],
   'Mōri Motonari lured Sue Harukata\'s army onto Itsukushima and destroyed it in a night landing (October 1555); Sue killed himself.',
   '毛利元就诱陶晴贤军入严岛，夜间登陆歼之（1555年10月）；陶氏自尽。', src=SRC_M)
ev('Mōri conquest of Suō and Nagato', '防长经略', 'evt.annexation', 1555, 1557, [(MORI, 'party', ''), (OUCHI, 'party', 'end')],
   'After Itsukushima the Mōri overran Suō and Nagato; Ōuchi Yoshinaga killed himself at Chōfu (1557) and the Ōuchi ended.',
   '严岛之后毛利氏尽取周防、长门；大内义长自尽于长府（1557年），大内氏亡。', src=SRC_M)
ev('Second siege of Gassan-Toda Castle', '第二次月山富田城之战', 'evt.siege', 1565, 1566, [(MORI, 'party', 'phase'), (AMAGO, 'party', 'end')],
   'Mōri Motonari starved out Toda Gassan Castle; Amago Yoshihisa surrendered (December 1566).', '毛利元就困月山富田城，尼子义久降（1566年12月）。', src=SRC_A)
ev('First Battle of Kizugawaguchi', '第一次木津川口之战', 'evt.battle', 1576, 1576, [(MORI, 'party', ''), (AZUCHI, 'party', '')],
   'The Mōri fleet and its Murakami pirates broke Oda Nobunaga\'s blockade of the Ishiyama Hongan-ji at the mouth of the Kizu (1576).',
   '毛利水军及村上海贼于木津川口突破织田信长对石山本愿寺之封锁（1576年）。', src=SRC_M)
ev('Battle of Mimikawa', '耳川之战', 'evt.battle', 1578, 1578, [(OTOMO, 'party', ''), (SHIMA, 'party', '')],
   'The Shimazu destroyed the Ōtomo army invading Hyūga on the Mimi river (December 1578); the Ōtomo never recovered.',
   '岛津氏于耳川歼入侵日向之大友军（1578年12月）；大友氏自此不振。', src=SRC_T)
ev('Siege of Takamatsu Castle', '备中高松城之战', 'evt.siege', 1582, 1582, [(MORI, 'party', ''), (AZUCHI, 'party', '')],
   'Hashiba Hideyoshi flooded Takamatsu Castle in Bitchū; on news of Honnō-ji he made peace with the Mōri (June 1582).',
   '羽柴秀吉水淹备中高松城；闻本能寺之变即与毛利议和（1582年6月）。', src=SRC_M)
ev('Battle of Okitanawate', '冲田畷之战', 'evt.battle', 1584, 1584, [(SHIMA, 'party', '')],
   'The Shimazu and the Arima killed Ryūzōji Takanobu at Okitanawate near Shimabara (May 1584); the Ryūzōji became Shimazu dependants.',
   '岛津、有马联军于岛原冲田畷杀龙造寺隆信（1584年5月）；龙造寺氏遂从属岛津。', src=SRC_S)
ev('Division of the Chūgoku provinces', '中国国分', 'evt.treaty', 1585, 1585, [(MORI, 'party', 'end'), (AZUCHI, 'party', '')],
   'The settlement of the Mōri–Hashiba border (early 1585): the Mōri kept the Chūgoku west of Bitchū and served Hideyoshi.',
   '毛利、羽柴议定疆界（1585年初）：毛利保有备中以西之中国地方，臣事秀吉。', src=SRC_M)
ev('Ōtomo Sōrin\'s appeal to Hideyoshi', '大友宗麟乞援秀吉', 'evt.treaty', 1586, 1586, [(OTOMO, 'party', 'end'), (AZUCHI, 'party', '')],
   'Ōtomo Sōrin went to Osaka Castle and asked Toyotomi Hideyoshi for help against the Shimazu as his vassal (April 1586).',
   '大友宗麟赴大坂城，以臣礼乞丰臣秀吉援抗岛津（1586年4月）。', src=SRC_T)
ev('Kyushu campaign', '九州征伐', 'evt.invasion', 1586, 1587, [(AZUCHI, 'party', ''), (SHIMA, 'party', 'end'), (OTOMO, 'affected', '')],
   'Toyotomi Hideyoshi\'s conquest of Kyushu; Shimazu Yoshihisa surrendered at Taihei-ji (May 1587) and the provinces were redistributed.',
   '丰臣秀吉征九州；岛津义久于泰平寺降（1587年5月），诸国重新分配。', src=SRC_S if SHIM else SRC_T)

# ================================================================== 7. Measures and ratings of the new houses
o = ph['ouchi']
MD(o[0], 1480, {'周防': 1, '長門': 1, '豊前': 1, '筑前': 1, '安芸': 0.25}, 'Estimate at 1480: Suō, Nagato, Buzen and Chikuzen with western Aki.',
   '1480年之估计：周防、长门、丰前、筑前及安艺西部。', SRC_O)
MD(o[1], 1525, {'周防': 1, '長門': 1, '豊前': 1, '筑前': 1, '安芸': 0.5, '石見': 0.5}, 'Estimate at 1525: Suō, Nagato, Buzen, Chikuzen, half of Aki '
   'and of Iwami.', '1525年之估计：周防、长门、丰前、筑前及安艺、石见之半。', SRC_O)
MD(o[2], 1550, {'周防': 1, '長門': 1, '安芸': 1, '石見': 1, '備後': 0.75, '豊前': 1, '筑前': 1}, 'Estimate at 1550: the seven shugo provinces (most '
   'of Bingo).', '1550年之估计：七国守护领国（备后大部）。', SRC_O)
rate(OUCHI, [dict(econ=B_('Tally trade with Ming and trade with Korea through Hakata.', '经博多之对明勘合贸易与对朝鲜贸易。'),
                  mil=C_('Western army mainstay; drove the Shōni from Chikuzen.', '西军主力；逐少贰氏于筑前。'),
                  cult=B_('Yamaguchi as "western Kyoto": Sesshū, Sōgi and courtiers.', '山口为“西京”：雪舟、宗祇与公卿。'), tech=TECH,
                  gov=B_('The Ōuchi-ke kabegaki, an early domain law code.', '《大内家壁书》，早期分国法。'),
                  soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
             dict(econ=B_('Sole holder of the Ming tally trade after Ningbo (1523).', '宁波之乱（1523年）后独占对明勘合贸易。'),
                  mil=B_('Restored the shogun in Kyoto (1508) and held the capital ten years.', '拥将军复位于京都（1508年），掌京十年。'),
                  cult=B_('Yamaguchi\'s court culture and printing of books.', '山口之公家文化与刊书。'), tech=TECH,
                  gov=C_('Kanrei-dai in Kyoto while retainers ran the provinces.', '在京任管领代，领国由家臣治理。'),
                  soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
             dict(econ=B_('Iwami silver and the last tally missions (to 1547).', '石见银与最后之勘合贸易（至1547年）。'),
                  mil=D_('Failed at Toda (1543); destroyed by a retainer and the Mōri.', '围富田失败（1543年）；亡于家臣与毛利。'),
                  cult=B_('Yamaguchi received Xavier (1551) and Kyoto courtiers.', '山口接纳沙勿略（1551年）与京都公卿。'), tech=TECH_G,
                  gov=D_('Sue Harukata\'s coup (1551) and a puppet head.', '陶晴贤之变（1551年）与傀儡家主。'),
                  soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])
a_ = ph['amago']
MD(a_[0], 1530, {'出雲': 1, '隠岐': 1, '伯耆': 1, '石見': 0.3}, 'Estimate at 1530: Izumo, Oki, Hōki and eastern Iwami.', '1530年之估计：出云、隐岐、伯耆及石见东部。', SRC_A)
MD(a_[1], 1552, {'出雲': 1, '隠岐': 1, '伯耆': 1, '美作': 1, '因幡': 0.5, '備後': 0.3, '備中': 0.3}, 'Estimate at 1552: Izumo, Oki, Hōki, Mimasaka, '
   'western Inaba and northern Bingo and Bitchū (the kokujin under the eight shugo offices).', '1552年之估计：出云、隐岐、伯耆、美作、因幡西部及备后、备中北部（八国守护下之国人）。', SRC_A)
rate(AMAGO, [dict(econ=C_('Mihonoseki tolls and Izumo iron.', '美保关关钱与出云铁。'),
                  mil=B_('Expanded from Izumo over the kokujin of up to eleven provinces.', '自出云扩张，役属多至十一国之国人。'),
                  cult=C_('No lasting works.', '无传世之作。'), tech=TECH,
                  gov=C_('A loose hold over kokujin who kept their lands.', '对保有领地之国人控制松散。'),
                  soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
             dict(econ=C_('Izumo iron and a contested hold on Iwami silver.', '出云铁与时得时失之石见银。'),
                  mil=C_('Failed at Kōriyama (1541) but held Toda (1543).', '吉田郡山失利（1541年），富田固守（1543年）。'),
                  cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
                  gov=D_('Weak organisation; the Shingūtō purge (1554) and kokujin defections.', '组织松散；诛新宫党（1554年），国人叛离。'),
                  soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])
m_ = ph['mori']
MD(m_[0], 1562, {'安芸': 1, '備後': 1, '周防': 1, '長門': 1, '石見': 1}, 'Estimate at 1562: Aki, Bingo, Suō, Nagato and Iwami with its silver mine.',
   '1562年之估计：安艺、备后、周防、长门及石见（含银山）。', SRC_M)
MD(m_[1], 1576, {'安芸': 1, '備後': 1, '周防': 1, '長門': 1, '石見': 1, '出雲': 1, '隠岐': 1, '伯耆': 1, '備中': 1, '因幡': 0.5, '美作': 0.4},
   'Estimate at 1576: the "ten provinces" of the Chūgoku (Aki, Bingo, Suō, Nagato, Iwami, Izumo, Oki, Hōki, Bitchū) with parts of Inaba and '
   'Mimasaka.', '1576年之估计：中国“十国”（安艺、备后、周防、长门、石见、出云、隐岐、伯耆、备中）及因幡、美作之一部。', SRC_M)
rate(MORI, [dict(econ=B_('The Iwami silver mine from 1562.', '1562年起之石见银山。'),
                 mil=B_('Itsukushima (1555); destroyed the Ōuchi and the Amago.', '严岛（1555年）；灭大内、尼子。'),
                 cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
                 gov=C_('Oaths binding the Aki kokujin; the two-river system of Kikkawa and Kobayakawa.', '安艺国人连署起请文；吉川、小早川“两川”体制。'),
                 soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
            dict(econ=B_('Iwami silver and the Inland Sea trade.', '石见银与濑户内海商贸。'),
                 mil=B_('Ten provinces; its fleet beat Oda\'s at Kizugawaguchi (1576).', '领十国；水军于木津川口胜织田（1576年）。'),
                 cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
                 gov=C_('The two-river system under Terumoto.', '辉元下之两川体制。'),
                 soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])
t_ = ph['otomo']
MD(t_[0], 1540, {'豊後': 1, '筑後': 1, '肥後': 0.4}, 'Estimate at 1540: Bungo, Chikugo and northern Higo.', '1540年之估计：丰后、筑后及肥后北部。', SRC_T)
MD(t_[1], 1577, {'豊後': 1, '豊前': 1, '筑前': 1, '筑後': 1, '肥後': 0.5, '肥前': 0.25}, 'Estimate at 1577: Bungo, Buzen, Chikuzen, Chikugo, half of '
   'Higo and eastern Hizen.', '1577年之估计：丰后、丰前、筑前、筑后、肥后之半及肥前东部。', SRC_T)
rate(OTOMO, [dict(econ=C_('Bungo\'s estates and the Funai market.', '丰后庄园与府内市场。'),
                  mil=C_('Took Higo through a Kikuchi puppet; wars with the Ōuchi.', '借菊池傀儡取肥后；与大内交战。'),
                  cult=C_('No lasting works.', '无传世之作。'), tech=TECH,
                  gov=C_('Elder council and a house survey for levies.', '年寄合议与家屋调查征税。'),
                  soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
             dict(econ=B_('Nanban trade at Funai and Hakata; ships to the Philippines.', '府内、博多之南蛮贸易；遣船至菲律宾。'),
                  mil=C_('Six provinces, then the rout at Mimikawa (1578).', '领六国，后溃于耳川（1578年）。'),
                  cult=B_('Jesuit college, hospital at Funai (1557) and the Tenshō embassy (1582).', '耶稣会学院、府内医院（1557年）与天正遣欧使节（1582年）。'),
                  tech=TECH_G, gov=C_('Castle-warden system for the provinces.', '各国城督制。'),
                  soc=C_('Strife between Christians and Buddhists.', '基督徒与佛教徒之冲突。'))])
if SHIM:
    s_ = ph['shimazu']
    MD(s_[0], 1560, {'薩摩': 0.8, '大隅': 0.25}, 'Estimate at 1560: most of Satsuma and the western districts of Ōsumi.', '1560年之估计：萨摩大部及大隅西部诸郡。', SRC_S)
    MD(s_[1], 1586, {'薩摩': 1, '大隅': 1, '日向': 1, '肥後': 1, '肥前': 0.5, '筑後': 0.3}, 'Estimate at 1586: Satsuma, Ōsumi, Hyūga, Higo and the Ryūzōji '
       'lands in Hizen and Chikugo as dependants.', '1586年之估计：萨摩、大隅、日向、肥后及从属之龙造寺氏于肥前、筑后之地。', SRC_S)
    rate(SHIMA, [dict(econ=C_('Satsuma\'s ports and the Ryukyu trade.', '萨摩港口与琉球贸易。'),
                      mil=C_('Slow conquest of the Ōsumi districts.', '徐取大隅诸郡。'),
                      cult=C_('Xavier\'s mission at Kagoshima (1549–1550).', '沙勿略于鹿儿岛传教（1549—1550年）。'),
                      tech=B_('Among the first to use matchlocks in battle (1554).', '最早于战阵使用火绳枪者之一（1554年）。'),
                      gov=C_('Reunited the branches under the main line.', '诸支统于本宗。'),
                      soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
                 dict(econ=C_('Ports, the Ryukyu trade and Nanban ships.', '港口、琉球贸易与南蛮船。'),
                      mil=B_('Mimikawa (1578) and Okitanawate (1584); nearly all Kyushu.', '耳川（1578年）、冲田畷（1584年）；几平九州。'),
                      cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
                      gov=C_('Brothers sharing command; district lords (jitō) system.', '兄弟分掌兵权；地头制。'),
                      soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])

# ================================================================== 8. Muromachi (P00639-03) and Azuchi–Momoyama (P00807-01) re-measured
def rerate(sid, why):
    old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    keep = {k: old[k] for k in old if k.split('_')[0] in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc') and k != 'scope_id' and old[k] != ''}
    for k in ('note_en', 'note_zh'):
        if old[k]:
            keep[k] = old[k]
    d.set_rating(sid, source='enwiki;jawiki', rated_on=DATE, **keep)
    d._note('set_rating', sid, why, 'enwiki;jawiki')

MSO = d.t['measures']
if SW['D3'] == 'a':
    # realm (Cliopatria 1468) less the Sengoku domains that are polities in 1468: Koga kubō, both Uesugi (G6a, 1470/1475 estimates), Ōuchi (1480)
    sub = {'Koga kubō': (11, 0.25), 'Uesugi (Yamanouchi)': (10, 0.23), 'Uesugi (Ōgigayatsu)': (5, 0.12)}
    oa, op, _ = dom(1480, {'周防': 1, '長門': 1, '豊前': 1, '筑前': 1, '安芸': 0.25})
    area = round(320.8 - sum(v[0] for v in sub.values()) - oa, 1)
    pop = round(japan(1468) - sum(v[1] for v in sub.values()) - op, 2)
    d.set_measure('P00639-03', area_kkm2=f'{area:g}', area_year=1468, area_method='derived', area_source='cliopatria;' + MSRC, area_certainty='disputed',
                  population_m=f'{pop:g}', population_year=1468, population_method='derived', population_source='farris2009;saito2015;' + MSRC,
                  population_certainty='disputed', source='cliopatria;farris2009;jawiki',
                  note_en=f'Re-measured in S124 (§7b, no double counting; S109 Tang precedent): Cliopatria (gis) realm, "Warring States Japan" 1468–1474 '
                          f'snapshot, 320.8 thousand km², less the Sengoku domains that are polities in 1468 — the Koga kubō (11), the Yamanouchi (10) '
                          f'and Ōgigayatsu (5) Uesugi and the Ōuchi ({oa:g}) — = {area:g}. The houses below the I6 filter stay with the realm. '
                          f'Population: Japan in 1468 ({japan(1468):.2f} million, log-linear between Farris\'s 10.05 million for 1450 and 14.6 million for '
                          f'1600) less the same domains (0.25, 0.23, 0.12, {op:g}) = {pop:g}; was Seshat\'s 17 million for 1500, which is above Farris\'s '
                          f'range and over the whole realm. Date and the Hongan-ji (G6c) may lower these figures slightly if their spans reach 1468.',
                  note_zh=f'S124重测（§7b，不重复计算；S109唐之先例）：Cliopatria（gis）全国，“战国日本”1468—1474年快照，32.08万平方公里，减1468年已为政权之战国领国——'
                          f'古河公方（1.1万）、山内（1万）与扇谷（5000）上杉、大内（{oa:g}千）——得{area:g}千平方公里。未达I6筛选之诸家仍计入全国。人口：1468年日本'
                          f'（{japan(1468):.2f}百万，于Farris之1450年1005万与1600年1460万之间对数插值）减同诸领国（0.25、0.23、0.12、{op:g}）得{pop:g}百万；原用Seshat之'
                          f'1500年1700万，高于Farris之范围且为全国之数。伊达及本愿寺（G6c）之时段若及1468年，数值或再略减。')
    why3 = 'S124 D3 a: re-measured as the realm less the Sengoku polities (Population B → C)'
else:
    kin = {'山城': 1, '大和': 1, '河内': 1, '和泉': 1, '摂津': 1}
    area, pop, k = dom(1468, kin)
    d.set_measure('P00639-03', area_kkm2=f'{area:g}', area_year=1468, area_method='estimate', area_source=MSRC, area_certainty='disputed',
                  population_m=f'{pop:g}', population_year=1468, population_method='estimate', population_source=MSRC, population_certainty='disputed',
                  source='cliopatria;farris2009;jawiki',
                  note_en=f'Re-measured in S124 (D3 b): the shogun\'s own sphere, the five Home Provinces (Yamashiro, Yamato, Kawachi, Izumi, Settsu), as '
                          f'Tang 904–907 (S111); Cliopatria draws the shogun\'s domain after 1468 as about 1 thousand km².' + ME.format(k=k),
                  note_zh=f'S124重测（D3 b）：将军自身之势力范围，即五畿内（山城、大和、河内、和泉、摄津），同唐904—907年（S111）；Cliopatria绘1468年后将军直辖地约1千平方公里。'
                          + MZ.format(k=k))
    why3 = 'S124 D3 b: re-measured as the five Home Provinces (Area C → D, Population B → D)'
rerate('P00639-03', why3)

oda = {p: 1 for p in '山城 大和 河内 和泉 摂津 伊賀 伊勢 志摩 尾張 美濃 飛騨 近江 若狭 越前 加賀 能登 丹波 丹後 但馬 播磨 淡路 因幡 甲斐 信濃 上野'.split()}
oda['越中'] = 0.75
oda.update({'備前': 1, '美作': 1, '備中': 0.3})
if SW['D2'] == 'a':
    oda.update({'三河': 1, '遠江': 1, '駿河': 1})
a, p, k = dom(1582, oda)
TOK_EN = (' The Tokugawa provinces (Mikawa, Tōtōmi, Suruga) are counted: by 1582 Ieyasu was Nobunaga\'s vassal, not an ally (jawiki "織田信長", citing '
          'Hirano 2014, Hirai 2017, Shiba 2017; S124 D2 a).') if SW['D2'] == 'a' else (' The Tokugawa provinces (Mikawa, Tōtōmi, Suruga) are not '
          'counted: Ieyasu is treated as an ally (S124 D2 b).')
TOK_ZH = ('计入德川诸国（三河、远江、骏河）：至1582年家康已为信长之臣而非盟友（日文维基“织田信长”，引平野2014、平井2017、柴2017；S124 D2 a）。' if SW['D2'] == 'a'
          else '不计德川诸国（三河、远江、骏河）：视家康为盟友（S124 D2 b）。')
d.set_measure('P00807-01', area_kkm2=f'{a:g}', area_year=1582, area_method='estimate', area_source=MSRC, area_certainty='disputed',
              population_m=f'{p:g}', population_year=1582, population_method='estimate', population_source='keicho1598;farris2009;saito2015',
              population_certainty='disputed', source='keicho1598;farris2009;jawiki',
              note_en=('Re-measured in S124 (§7b, no double counting; Xuhui 2026-11-11): Oda Nobunaga\'s domain at its height (spring 1582, after the '
                       'Takeda conquest, before Honnō-ji) instead of the whole realm, since the daimyō outside it are polities or below the filter: '
                       'the five Home Provinces, Iga, Ise, Shima, Owari, Mino, Hida, Ōmi, Wakasa, Echizen, Kaga, Noto, most of Etchū, Tanba, Tango, '
                       'Tajima, Harima, Awaji, Inaba, Kai, Shinano and Kōzuke under Nobunaga, his sons and commanders, with the Ukita provinces '
                       '(Bizen, Mimasaka, eastern Bitchū).' + TOK_EN + ME.format(k=k) + ' Was Cliopatria\'s realm (324.2) and 13.9 million.'),
              note_zh=('S124重测（§7b，不重复计算；Xuhui，2026-11-11）：以织田信长极盛时之领国（1582年春，灭武田后、本能寺之变前）代替全国，因其外之大名或为政权，或未达筛选：'
                       '五畿内、伊贺、伊势、志摩、尾张、美浓、飞驒、近江、若狭、越前、加贺、能登、越中大部、丹波、丹后、但马、播磨、淡路、因幡、甲斐、信浓、上野，属信长、'
                       '其子及诸将，并宇喜多氏诸国（备前、美作、备中东部）。' + TOK_ZH + MZ.format(k=k) + '原为Cliopatria全国（32.42万）与1390万。'))
rerate('P00807-01', f'S124: re-measured as Nobunaga\'s domain in 1582 (Area C → {"D" if a < 99.5 else "C"}, Population B → C)')

# ================================================================== 9. Records (western screen)
FIL = 'filter'
def rec(name_en, name_zh, s, e, why_en, why_zh, outcome=FIL, rel=MURO, src=W + ';' + K['west']):
    X(name_en=name_en, name_zh=name_zh, start=s, end=e, outcome=outcome, related_polity_id=rel, source=src, reason_en=why_en, reason_zh=why_zh)

if not SHIM:
    rec('Shimazu', '岛津氏', 1550, 1587, 'S124 D1 a: shugo of Satsuma, Ōsumi and Hyūga; after a quarter-century of branch wars Takahisa entered Kagoshima '
        '(1550) and remade the house (Nipponica "Shimazu-shi"), but Satsuma itself was unified only when the Iriki-in submitted (1570); Ōsumi was '
        'wholly held from 1574 and Hyūga from 1577, and the Kyushu lords were dependants from 1578–1584 to the surrender to Hideyoshi (1587; jawiki '
        '"島津義久"). Beyond its home province for about 13 years, with only some western Ōsumi districts (from 1554) before: under F3, as Asakura '
        'and Saitō (S123).', 'S124 D1 a：萨摩、大隅、日向守护；诸支内争二十余年后，贵久入鹿儿岛（1550年）重兴其家（Nipponica“岛津氏”），然萨摩至入来院氏降（1570年）始统一；1574年'
        '尽有大隅，1577年取日向，1578—1584年起九州诸侯从属，至降于秀吉（1587年）（日文维基“岛津义久”）。越出本国约13年，此前仅有大隅西部数郡（1554年起）：未达F3，与朝仓、'
        '斋藤同（S123）。', src=W + ';' + K['shimazu'])
rec('Ryūzōji', '龙造寺氏', 1546, 1584, 'Lords of Saga in Hizen; Takanobu (from 1546) overthrew the Shōni and became "lord of five provinces" in the '
    'Tenshō years, with power in Chikugo, Higo, Chikuzen and Buzen, but was killed at Okitanawate (1584) and the house passed under the Shimazu and '
    'then to the Nabeshima (Sekai daihyakka "Ryūzōji-shi"). Beyond Hizen for about six years: under F3.', '肥前佐嘉领主；隆信（1546年起）灭少贰氏，天正年间号“五州太守”，'
    '势及筑后、肥后、筑前、丰前，然1584年战死冲田畷，其家从属岛津，后归锅岛氏（《世界大百科事典》“龙造寺氏”）。越出肥前约六年：未达F3。')
rec('Shōni', '少贰氏', 1469, 1559, 'The old Dazaifu house, shugo of Chikuzen and Hizen, driven from Chikuzen by the Ōuchi (1478) and reduced to three '
    'districts of eastern Hizen until the Ryūzōji destroyed it (Fuyuhisa, 1559; Sekai daihyakka "Shōni-shi"). Part of one province: under F3.',
    '大宰府旧族，筑前、肥前守护，1478年为大内氏逐出筑前，退保肥前东部三郡，至1559年冬尚为龙造寺所灭（《世界大百科事典》“少贰氏”）。仅领一国之一部：未达F3。')
rec('Kikuchi', '菊池氏', 1467, 1550, 'Shugo of Higo; after Yoshiyuki (d. 1504) the name passed to Aso Korenaga and then to Ōtomo Yoshitake, the Ōtomo '
    'holding Higo through him until they destroyed him (Nipponica "Kikuchi-shi"). One province, under Ōtomo control from about 1520: under F3.',
    '肥后守护；能运（1504年卒）后，名迹先归阿苏惟长，后归大友重治（义武），大友氏借以控制肥后，终灭之（Nipponica“菊池氏”）。仅领一国，约1520年后受大友控制：未达F3。', rel=OTOMO)
rec('Sagara', '相良氏', 1448, 1587, 'Lords of Hitoyoshi in Higo who united Kuma district (1448) and took Ashikita and Yatsushiro (1484), with influence '
    'over the Amakusa lords; submitted to the Shimazu (1581) (Sekai daihyakka "Sagara-shi"). Three districts of one province: under F3.',
    '肥后人吉领主，1448年统一球磨郡，1484年取苇北、八代，势及天草诸侯；1581年降于岛津（《世界大百科事典》“相良氏”）。仅领一国之三郡：未达F3。')
rec('Itō (Hyūga)', '伊东氏（日向）', 1467, 1577, 'Lords of Tonokōri in Hyūga; Yoshisuke extended the domain over most of Hyūga and fought the Shimazu '
    'until he fled to Bungo (1577) (Sekai daihyakka "Itō-shi"). One province: under F3.', '日向都於郡领主；义祐扩领至日向大部，与岛津屡战，1577年出奔丰后（《世界大百科事典》'
    '“伊东氏”）。仅领一国：未达F3。', rel=SHIMA or MURO)
rec('Yamana', '山名氏', 1467, 1580, 'One of the four houses of the samurai-dokoro; Yamana Mochitoyo (Sōzen) led the Western army in the Ōnin War, in the '
    'shogunate\'s civil war rather than against it; after the war the main line held Tajima while Inaba and Hōki went to separate branch lines and '
    'Bingo to its kokujin, and the Kakiya stewards took power in Tajima (Sekai daihyakka "Yamana-shi"). After de facto independence one province '
    'with branch lines acting on their own: under F3.', '侍所四职家之一；山名持丰（宗全）于应仁之乱中统西军，属幕府内战而非对抗幕府；乱后本宗领但马，因幡、伯耆归各自之庶流，'
    '备后归国人，但马实权落入垣屋等重臣（《世界大百科事典》“山名氏”）。事实独立后仅领一国，庶流各自为政：未达F3。')
rec('Akamatsu', '赤松氏', 1467, 1521, 'Masanori regained Harima, Bizen and Mimasaka in the Ōnin War on the shogun\'s side and served as head of the '
    'samurai-dokoro; after his death (1496) power passed to the Uragami stewards, who killed Akamatsu Yoshimura (1521) (Sekai daihyakka "Akamatsu-shi"). '
    'An organ of the shogunate while it held three provinces, then one province under its stewards: under F3.', '政则于应仁之乱中随将军一方收复播磨、备前、美作，任侍所所司；'
    '其卒（1496年）后实权归家宰浦上氏，浦上氏于1521年杀赤松义村（《世界大百科事典》“赤松氏”）。领三国时为幕府之机构，后仅领一国而受制于家宰：未达F3。')
rec('Uragami', '浦上氏', 1521, 1577, 'Akamatsu stewards in Bizen who took power by killing Akamatsu Yoshimura (1521); the house split between Harima '
    '(Masamune) and Bizen (Munekage), and Munekage, fighting the Amago and Mōri for Bizen and Mimasaka, was driven from Tenjinyama by Ukita Naoie '
    '(1577) (Sekai daihyakka "Uragami-shi"). One province with parts of another for about twenty years: under F3.', '赤松氏之备前守护代，1521年杀赤松义村而夺权；'
    '其家分为播磨（政宗）与备前（宗景）两支，宗景与尼子、毛利争备前、美作，1577年为宇喜多直家逐出天神山城（《世界大百科事典》“浦上氏”）。领一国及他国之一部约二十年：未达F3。')
rec('Ukita', '宇喜多氏', 1577, 1582, 'Ukita Naoie, a retainer of the Uragami, took Okayama (1573) and drove out his lord (1577), ruling Bizen, Mimasaka '
    'and eastern Bitchū, but submitted to Hashiba Hideyoshi for Nobunaga (1579) (Nipponica "Ukita-shi"). Independent for about two years: under F3. '
    'Its provinces are counted in Japan (Azuchi–Momoyama) in 1582.', '浦上氏重臣宇喜多直家据冈山（1573年），1577年逐其主，领备前、美作及备中东部，然1579年经羽柴秀吉归顺信长'
    '（Nipponica“宇喜多氏”）。独立约二年：未达F3。其领国于1582年计入安土桃山日本。', rel=AZUCHI)
rec('Kōno', '河野氏', 1467, 1585, 'Shugo of Iyo from Yuzuki Castle, split by the Yoshū branch in the 15th century, facing hostile lords in eastern and '
    'southern Iyo and depending on the Mōri; destroyed in Hideyoshi\'s Shikoku campaign (1585) (Sekai daihyakka "Kōno-shi"). Part of one province: '
    'under F3.', '据汤筑城之伊予守护，15世纪分出予州家，东予、南予诸豪族与之为敌，依附毛利；1585年于秀吉之四国征伐中灭亡（《世界大百科事典》“河野氏”）。仅领一国之一部：未达F3。', rel=MORI)
rec('Kyōgoku', '京极氏', 1467, 1523, 'One of the four houses of the samurai-dokoro, shugo of northern Ōmi, Izumo, Oki and Hida; after Mochikiyo\'s '
    'death (1470) the house split, lost Izumo to the Amago (1486) and northern Ōmi to its Asai retainers (1523) (Nipponica "Kyōgoku-shi"). Its '
    'provinces were held through deputies who acted on their own: under F3.', '侍所四职家之一，北近江、出云、隐岐、飞驒守护；持清卒（1470年）后家分裂，1486年出云为尼子所夺，'
    '1523年北近江为家臣浅井所夺（Nipponica“京极氏”）。诸国由自主行事之守护代掌握：未达F3。')

d.save()
