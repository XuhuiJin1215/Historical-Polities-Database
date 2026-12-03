"""S125 — S3-G01-G6c: East Asia gap-filling, the Sengoku daimyō, part 3 (the last East Asia batch): Kinai and Shikoku (Hosokawa, Miyoshi,
Chōsokabe), the Hongan-ji with the Kaga ikki (X0255), Date (X0245) and Satomi (X0244). PROPOSED 2026-11-11.
Report notes/sessions/2026-11-11-S125-G01-G6c.md. Template: changes/S124_G01_G6b.py.

Rules applied as decided in S123 (standards v1.40, I6 filter-table row for the Sengoku daimyō): F3 alone; F3 as a gate, the span from de facto
independence; hinterland = the home province; end at destruction, at an overlord installing the head, or at submission to the Oda or Toyotomi.
Measures under §7b as in S124 (provinces' share of the 1598 assessment × Japan's population; S109 Tang precedent for the realm).

Switches (recommendation first):
  D1 'a' Hosokawa (Keichō house) 1493–1549 recorded 'i1': after the Meiō coup the shogun was its puppet (Sekai daihyakka "Hosokawa-shi"), so it
     ruled the shogunate itself, not a domain apart from it; Masamoto, Takakuni and Harumoto become kanrei ('regent') rows of P00639, as the
     Kamakura shikken | 'b' Hosokawa (Keichō) added 1493–1549 as a polity of its own (Settsu, Tanba, Sanuki, Tosa).
  D2 'a' Miyoshi 1549–1577: the Awa house (Nagaharu, Shinohara Nagafusa) fought on against Nobunaga after Yoshitsugu's submission (1568) and ruled
     Awa, Sanuki and Awaji until Nagaharu's fall (1576–1577) | 'b' Miyoshi 1549–1568, ending with Nobunaga's entry into Kyoto.
  D3 'a' Date from 1514 (Tanemune: "grew into a sengoku daimyō", Mypedia; the Mogami as dependants from 1514) | 'b' Date from 1467, the house
     holding Okitama in Dewa and the southern Mutsu districts since the early 15th century; Muromachi P00639-03 re-measured without them.
  D4 'a' Kaga ikki from 1488 (Chōkyō rising; the Hongan-ji family temples ruled Kaga) | 'b' from 1531 (Kyōroku disturbance: direct rule of the
     Hongan-ji).

Run from the repo root:  python changes/S125_G01_G6c.py   then  python scripts/validate.py
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S125_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S125')
DATE = '2026-11-11'
EA = 'reg.east_asia'
MURO, AZUCHI = 'P00639', 'P00807'
E_MEIO, E_NOBU, E_ODAWARA, E_KONODAI = 'E00572', 'E00573', 'E00663', 'E01077'
HOSO_B, MIYO_A, DATE_B, KAGA_A = SW['D1'] == 'b', SW['D2'] == 'a', SW['D3'] == 'b', SW['D4'] == 'a'

# ------------------------------------------------------------------ sources
KBN = 'Read on Kotobank (kotobank.jp) in the built-in browser on 2026-11-11'
KB = {
    'hosokawa': ('kb_hosokawa', 'Kaitei shinban Sekai daihyakka jiten, Heibonsha, "Hosokawa-shi" (細川氏), Imatani Akira; Nipponica, Ogawa Makoto; '
                 'Yamakawa Nihonshi shōjiten; Britannica Japan', 'https://kotobank.jp/word/細川氏',
                 'The Keichō house held Settsu, Tanba, Sanuki and Tosa and alone supplied the kanrei after 1487; Masamoto deposed the shogun '
                 'Yoshiki (1493) and "thereafter the shogun was wholly the puppet of the Hosokawa Keichō house"; after Masamoto\'s murder (1507) '
                 'Takakuni restored order (1508); under Harumoto the Miyoshi rose, and Ujitsuna was wholly manipulated by Miyoshi Nagayoshi'),
    'miyoshi': ('kb_miyoshi', 'Nipponica, "Miyoshi-shi" (三好氏) and "Miyoshi Nagayoshi", Yata Toshifumi; Kaitei shinban Sekai daihyakka jiten, '
                '"Miyoshi-shi" and "Miyoshi Nagayoshi", Imatani Akira; Nihon jinmei daijiten, "Miyoshi Nagaharu"', 'https://kotobank.jp/word/三好氏',
                'Awa retainers of the Hosokawa; Nagayoshi beat Harumoto and Masanaga at Eguchi (1549), drove the shogun to Ōmi (1553) and ruled '
                'Yamashiro, Settsu, Kawachi, Izumi, Tanba, Awaji, Awa and Sanuki "like a sengoku daimyō", from his own castles (Koshimizu, '
                'Akutagawa, Iimori) rather than Kyoto, ending the kanrei system; after his death (1564) the Three Miyoshi and Matsunaga split the '
                'regime; Yoshitsugu submitted to Nobunaga (1568) and was destroyed at Wakae (1573); Nagaharu of Awa was killed (1577)'),
    'kaga': ('kb_kaga_ikki', 'Nipponica and Kaitei shinban Sekai daihyakka jiten, "Kaga ikkō ikki" (加賀一向一揆), Kinryū Shizuka; Hyakka jiten '
             'Mypedia; Ōbunsha Nihonshi jiten', 'https://kotobank.jp/word/加賀一向一揆',
             'The Ikkō league overthrew the shugo Togashi Masachika at Takao (1488) and ruled Kaga under a nominal Togashi shugo; the Hongan-ji '
             'family (ichimon) temples governed it and their authority reached the Etchū, Echizen and Noto followers; after the Kyōroku '
             'disturbance (1531) the districts and leagues came directly under the Hongan-ji, then under the Kanazawa Gobō (1546); the "Kaga '
             'men" fought the Asakura, the Uesugi and the Oda until the Kanazawa Gobō fell with the surrender of the Ishiyama Hongan-ji (1580)'),
    'date': ('kb_date', 'Kaitei shinban Sekai daihyakka jiten, "Date-shi" (伊達氏), Kobayashi Seiji; Nipponica, Kobayashi Seiji; Hyakka jiten '
             'Mypedia; Yamakawa Nihonshi shōjiten', 'https://kotobank.jp/word/伊達氏',
             'By the early 15th century the Date held Shinobu, Katta, Igu, Watari, Shibata, Natori and Miyagi with Okitama in Dewa; Tanemune '
             'became shugo of Mutsu (1522), wrote the Jinkaishū and "grew into a sengoku daimyō" (Mypedia); his domain covered eight districts and '
             'more in three present prefectures; Harumune moved to Yonezawa (about 1548) and became Ōshū tandai; Masamune took the Sendō '
             'districts and Aizu, then submitted to Hideyoshi at Odawara (1590) and lost Aizu'),
    'satomi': ('kb_satomi', 'Kaitei shinban Sekai daihyakka jiten, "Satomi-shi" (里見氏), Ogasawara Nagakazu; Nipponica, Itō Kiyoshi; Hyakka '
               'jiten Mypedia; Yamakawa Nihonshi shōjiten', 'https://kotobank.jp/word/里見氏',
               'Satomi Yoshimichi held Awa by 1508; Yoshitaka destroyed his cousin Yoshitoyo (1534) and became head; after the first Kōnodai '
               '(1538) he held Kururi and his son Yoshihiro Sanuki in Kazusa, taking the Oyumi kubō\'s place in the two Fusa provinces against the '
               'Hōjō; defeated at the second Kōnodai (1564); Yoshiyasu came late to Odawara (1590) and kept only Awa'),
    'kinai': ('kb_clans_g6c', 'Kotobank entries for the G6c records: Sekai daihyakka on Chōsokabe (Shimomura Kō), Tosa Ichijō (Akizawa Shigeru), '
              'Tsutsui (Muraoka Mikio), Hatano (Imatani Akira), Matsunaga Hisahide (Imatani Akira), the Yamashiro and Saika ikki, Ōsaki (Ōishi '
              'Naomasa), Kasai (Endō Iwao), Andō (Iruma Nobuo); Nipponica on Hatakeyama Yoshinari (Kawashima Shigehiro), Ōsaki (Endō Iwao)',
              'https://kotobank.jp/', 'Home provinces, F3 years and ends of the Kinai, Shikoku and northern houses screened in G6c'),
}
for k, (sid, cit, url, what) in KB.items():
    d.add_source(sid, cit, url, DATE, KBN + ': ' + what)
d.add_source('gamo1594', 'District assessments of the Gamō domain, Bunroku 3 (1594), "Gamō-ryō takamokuroku" (National Archives of Japan), as '
             'tabulated in jawiki "石高" (note on Okitama)', 'https://ja.wikipedia.org/wiki/石高', DATE,
             'Read through the MediaWiki API in the built-in browser: koku by district for Aizu, the Sendō districts, Date, Shinobu, Katta and '
             'Okitama (919 thousand koku in all), used for the Date domain; the original not read, so certainty stays disputed')
K = {k: v[0] for k, v in KB.items()}
W = 'enwiki;jawiki'

def place(pid, en, zh, men, mzh, nen, nzh, req, src=W):
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='JPN', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)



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


# 1598 assessments (thousand koku) and areas (thousand km²) for the provinces used here (jawiki "石高", read 2026-11-11)
KOKU.update(阿波=184, 讃岐=126, 土佐=98, 伊予=366, 紀伊=244, 安房=45, 上総=379, 下総=393)
AREA.update(阿波=4.15, 讃岐=1.9, 土佐=7.1, 伊予=5.7, 紀伊=4.7, 安房=0.6, 上総=2.3, 下総=3.9)
# Date lands by district: koku from the Gamō survey of 1594 (gamo1594); the four districts between Katta and Miyagi (Igu, Watari, Shibata, Natori)
# and Miyagi–Kurokawa are not in that table and are estimated (see the measure notes); areas from the present municipalities, estimated
KOKU.update(置賜=178, 伊達=70, 信夫=53, 刈田=39, 伊具亘理柴田名取=110, 宮城黒川=60, 会津=257, 岩瀬安積=88, 田村=87, 安達=69)
AREA.update(置賜=2.5, 伊達=0.75, 信夫=0.75, 刈田=0.7, 伊具亘理柴田名取=1.9, 宮城黒川=0.75, 会津=5.4, 岩瀬安積=1.15, 田村=0.85, 安達=0.8)
MED = (' Area: sum of the districts (present municipalities; estimated). Population: Japan\'s total in that year (log-linear between Farris\'s 10.05 '
       'million in 1450 and 14.6 million for 1600) times the districts\' share of the national assessment ({k:,.0f} of 18,509 thousand koku; '
       'district figures from the Gamō survey of 1594, Igu–Natori and Miyagi estimated).')
MDZ = (' 面积：诸郡面积之和（以今市町村估计）。人口：当年日本总人口（于Farris之1450年1005万与1600年1460万之间对数插值）乘以诸郡于全国石高中之比重（{k:,.0f}千石／'
       '18,509千石；郡高据1594年蒲生领检地，伊具至名取及宫城为估计）。')
def MDD(sid, y, parts, en, zh, src):
    a, p, k = dom(y, parts)
    ph_ = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph_['start']) <= y <= int(ph_['end']), (sid, y)
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=y, area_method='estimate', area_source=src + ';gamo1594;farris2009',
                  area_certainty='disputed', population_m=f'{p:g}', population_year=y, population_method='estimate',
                  population_source=src + ';gamo1594;keicho1598;farris2009', population_certainty='disputed',
                  note_en=(en + MED.format(k=k)).strip(), note_zh=(zh + MDZ.format(k=k)).strip(), source=src)
    return a, p

d.add_term('titles', source=W + ';' + K['hosokawa'], id='title.kanrei', en='Kanrei', zh='管领', gender='n',
           note_en='Deputy of the Muromachi shogun, held by the Hosokawa, Shiba and Hatakeyama; after the Meiō coup (1493) the Hosokawa head ruled '
                   'the shogunate whether or not he held the office', note_zh='室町幕府将军之辅佐，由细川、斯波、畠山三家轮任；明应政变（1493年）后细川家督不论在任与否均掌幕政')
d.add_term('titles', source=W + ';' + K['kaga'], id='title.monshu', en='Monshu', zh='门主', gender='n',
           note_en='Hereditary head of the Hongan-ji, the main temple of the Jōdo Shinshū (Ikkō) sect', note_zh='本愿寺世袭住持，净土真宗（一向宗）之宗主')
d.add_term('religions', source=W + ';' + K['kaga'], id='rel.jodo_shinshu', en='Jōdo Shinshū', zh='净土真宗', parent='rel.mahayana_buddhism',
           level='school', note_en='The True Pure Land (Ikkō) sect of Shinran, organised by the Hongan-ji; a school here because it decided rule '
           'in the Ikkō-ikki domains', note_zh='亲鸾所创之净土真宗（一向宗），由本愿寺统领；因其决定一向一揆领国之统治而单列为派别')
d.request_wikidata('religions', 'rel.jodo_shinshu', 'Jōdo Shinshū')

# ================================================================== 1. Hosokawa (D1)
SRC_H = W + ';' + K['hosokawa']
HOSO = None
REG = [('Hosokawa Masamoto', '细川政元', 1493, 1507, 'Deposed the shogun Yoshiki (Yoshitane) in the Meiō coup (1493) and installed Yoshizumi; kanrei '
        'at intervals; murdered by his retainers (1507)', '于明应政变（1493年）废将军义材（义稙）而立义澄；数度任管领；1507年为家臣所杀'),
       ('Hosokawa Takakuni', '细川高国', 1508, 1527, 'Took the Keichō house with the Ōuchi and the restored shogun Yoshitane (1508); kanrei 1508–1525; '
        'fled Kyoto after Katsuragawa (1527), killed 1531', '借大内氏与复位之将军义稙取京兆家（1508年）；1508—1525年任管领；桂川之战（1527年）后出奔，1531年被杀'),
       ('Hosokawa Harumoto', '细川晴元', 1527, 1549, 'Ruled through the Sakai kubō (1527–1532), then held Kyoto for the shogun Yoshiharu; driven out by '
        'Miyoshi Nagayoshi after Eguchi (1549)', '先借堺公方执政（1527—1532年），后为将军义晴掌京都；江口之战（1549年）后为三好长庆所逐')]
if not HOSO_B:
    for en, zh, s, e, nen, nzh in REG:
        d.add_ruler(MURO, role='regent', title_id='title.kanrei', name_en=en, name_zh=zh, start=str(s), end=str(e), certainty='probable',
                    note_en=nen, note_zh=nzh, source=SRC_H, is_acting='false',
                    reason='S125 D1 a: the Hosokawa Keichō house ruled the shogunate after the Meiō coup (as the Kamakura shikken rows)')
else:
    HOSO = newp('hosokawa', fields={'name_en': 'Hosokawa (Keichō)', 'name_zh': '细川京兆家', 'founder_en': 'Hosokawa Masamoto',
                                     'founder_zh': '细川政元', 'enwiki': 'Hosokawa clan'},
        spans=[{'start': 1493, 'end': 1549, 'certainty': 'probable', 'source': SRC_H,
                'note_en': 'S125 D1 b. From 1493: Hosokawa Masamoto, head of the Keichō house (shugo of Settsu, Tanba, Sanuki and Tosa), deposed the '
                           'shogun Yoshiki in the Meiō coup and established his own control of the shogunate (Sekai daihyakka "Hosokawa-shi", Imatani '
                           'Akira, on Kotobank). After his murder (1507) the house split between his adopted sons; Takakuni ruled from 1508 and Harumoto '
                           'from 1527. ' + GATE_EN + 'I6 F3: four provinces and the Home Provinces through the shogunate.' + NOM + ' Ends 1549: Miyoshi '
                           'Nagayoshi defeated Harumoto\'s army at Eguchi and drove him and the shogun to Ōmi. Evidence tier A (I4 v1.24).',
                'note_zh': 'S125 D1 b。1493年起：京兆家家督细川政元（摄津、丹波、赞岐、土佐守护）于明应政变中废将军义材，自掌幕府（《世界大百科事典》“细川氏”，今谷明，'
                           'Kotobank）。其被杀（1507年）后家分于诸养子；高国1508年起、晴元1527年起执政。' + GATE_ZH + 'I6 F3：领四国并借幕府控制畿内。' + NOMZ +
                           '1549年而止：三好长庆于江口破晴元军，逐晴元及将军于近江。证据等级A（I4 v1.24）。'}],
        phases=[P(1493, 1508, 'Reign of Hosokawa Masamoto', '细川政元时期',
                  'From the Meiō coup (1493): Masamoto\'s control of the shogunate, the Yamashiro ikki put down, his murder (1507) and the war of his '
                  'adopted sons, to Takakuni\'s entry into Kyoto (1508).', '自明应政变（1493年）起：政元掌幕府，平山城国一揆，其被杀（1507年）与诸养子之争，至高国入京（1508年）止。'),
                P(1508, 1549, 'Takakuni and Harumoto', '高国、晴元时期',
                  'From Takakuni\'s entry into Kyoto with the Ōuchi (1508): the wars with the Awa Hosokawa and the Miyoshi, Katsuragawa (1527), '
                  'Harumoto\'s rule through the Sakai kubō and in Kyoto, to Eguchi (1549).', '自高国借大内氏入京（1508年）起：与阿波细川、三好之战，桂川（1527年），晴元借堺公方及在京执政，至江口（1549年）止。')],
        src=SRC_H, reason='Hosokawa (Keichō) 1493–1549, Sengoku domains (G6c; I6 F3; S125 D1 b)')
    for en, zh, s, e, nen, nzh in REG:
        add(HOSO, en, zh, s, e, title='title.kanrei', src=SRC_H, nen=nen, nzh=nzh, cert='probable')
    jp_attrs(HOSO, 1493, 1549, SRC_H)
    attr(HOSO, 'capital', 'place.heian_kyo', 'seat', 1493, 1549, src=SRC_H, nen='The Hosokawa residence in Kyoto', nzh='京都细川邸')
    d.add_relation(HOSO, MURO, 'vassal_of', start=1493, end=1549, certainty='probable', source=SRC_H, note_en='Nominal: kanrei and shugo offices; the '
                   'shogun was the house\'s puppet', note_zh='名义上：管领与守护职；将军实为其傀儡')

# ================================================================== 2. Miyoshi, 1549–1577 (D2)
SRC_Y = W + ';' + K['miyoshi']
MEND = 1577 if MIYO_A else 1568
place('place.akutagawa', 'Akutagawa', '芥川', 'Takatsuki, Osaka', '高槻市', 'Akutagawa Castle in Settsu, Miyoshi Nagayoshi\'s seat 1553–1560; the point '
      'is that of Takatsuki.', '摄津芥川山城，三好长庆1553—1560年之居城；坐标取今高槻市。', '~Takatsuki, Osaka', src=SRC_Y)
place('place.iimori', 'Iimori', '饭盛', 'Shijōnawate, Osaka', '四条畷市', 'Iimori Castle in Kawachi, Nagayoshi\'s seat from 1560; the point is that of '
      'Shijōnawate.', '河内饭盛山城，1560年起三好长庆之居城；坐标取今四条畷市。', '~Shijōnawate, Osaka', src=SRC_Y)
if MIYO_A:
    place('place.shozui', 'Shōzui', '胜瑞', 'Aizumi, Tokushima', '蓝住町', 'Shōzui in Awa, seat of the Awa shugo Hosokawa and of the Awa Miyoshi; the '
          'point is that of Aizumi.', '阿波胜瑞，阿波守护细川氏与阿波三好氏之居城；坐标取今蓝住町。', '~Aizumi, Tokushima', src=SRC_Y)
END_EN = ('Ends 1577 (S125 D2 a): after Nobunaga\'s entry into Kyoto (1568) the head Yoshitsugu submitted, but the Three Miyoshi and the Awa house '
          'of Miyoshi Nagaharu, led by Shinohara Nagafusa, fought on (Noda–Fukushima 1570, with the Ishiyama Hongan-ji) and retook most of '
          'Settsu, Kawachi and Izumi before withdrawing to Awa; Nagaharu ruled Awa, Sanuki and Awaji until the Awa kokujin rose with the shugo '
          'Hosokawa Saneyuki and he killed himself (December 1576 in jawiki "三好長治", March 1577 in Nihon jinmei daijiten). His brother Sogō '
          'Masayasu held Shōzui afterwards as Nobunaga\'s man until the Chōsokabe took Awa (1582).') if MIYO_A else (
          'Ends 1568 (S125 D2 b): Oda Nobunaga took Kyoto for Ashikaga Yoshiaki and the head Miyoshi Yoshitsugu submitted to him; the Three Miyoshi '
          'and the Awa house that fought on (to 1577) are treated as remnants.')
END_ZH = ('1577年而止（S125 D2 a）：信长入京（1568年）后家督义继降，然三好三人众与阿波三好长治之家（篠原长房统军）续战（1570年野田、福岛，与石山本愿寺联手），一度复取'
          '摄津、河内、和泉大部后退回阿波；长治领阿波、赞岐、淡路，至阿波国人随守护细川真之反叛，长治自尽（日文维基“三好长治”作1576年12月，《日本人名大辞典》作1577年3月）。'
          '其弟十河存保后据胜瑞，为信长之臣，至1582年长宗我部取阿波。') if MIYO_A else (
          '1568年而止（S125 D2 b）：织田信长奉足利义昭入京，家督三好义继降之；续战之三好三人众与阿波三好家（至1577年）视为余部。')
MIYO = newp('miyoshi', fields={'name_en': 'Miyoshi', 'name_zh': '三好氏', 'founder_en': 'Miyoshi Nagayoshi', 'founder_zh': '三好长庆', 'enwiki': 'Miyoshi clan'},
    spans=[{'start': 1549, 'end': MEND, 'certainty': 'probable', 'source': SRC_Y,
            'note_en': 'From 1549: Miyoshi Nagayoshi, Settsu deputy of the kanrei Hosokawa Harumoto and head of an Awa house serving the Hosokawa, turned '
                       'on Harumoto, defeated Miyoshi Masanaga at Eguchi and drove Harumoto, the retired shogun Yoshiharu and the shogun Yoshiteru to '
                       'Ōmi (Nipponica "Miyoshi Nagayoshi", Yata Toshifumi, on Kotobank). He drove the shogun out again (1553–1558), ruled Yamashiro, '
                       'Settsu, Kawachi, Izumi, Tanba, Awaji, Awa and Sanuki "like a sengoku daimyō" and, from 1560, Yamato through Matsunaga Hisahide '
                       '(Sekai daihyakka), from his own castles rather than Kyoto, ending the kanrei system. ' + GATE_EN + 'I6 F3: eight or nine '
                       'provinces beyond Awa.' + NOM + ' The Hosokawa before 1549 are ' + ('a polity (S125 D1 b).' if HOSO_B else 'the shogunate\'s '
                       'own government (S125 D1 a).') + ' ' + END_EN + ' Evidence tier A (I4 v1.24).',
            'note_zh': '1549年起：管领细川晴元之摄津守护代、世事细川氏之阿波三好家家督三好长庆反晴元，于江口破三好政长，逐晴元、前将军义晴与将军义辉于近江（Nipponica'
                       '“三好长庆”，矢田俊文，Kotobank）。其后再逐将军（1553—1558年），“如战国大名”统治山城、摄津、河内、和泉、丹波、淡路、阿波、赞岐，1560年起借松永久秀'
                       '领大和（《世界大百科事典》），居于自筑之城而非京都，终结管领制。' + GATE_ZH + 'I6 F3：领阿波以外八九国。' + NOMZ + '1549年前之细川氏'
                       + ('为政权（S125 D1 b）。' if HOSO_B else '为幕府自身之政府（S125 D1 a）。') + END_ZH + '证据等级A（I4 v1.24）。'}],
    phases=([P(1549, 1564, 'Regime of Miyoshi Nagayoshi', '三好长庆政权',
               'From Eguchi (1549): the expulsions of the shogun (1549, 1553), rule of the Home Provinces and the Shikoku provinces from Akutagawa '
               'and Iimori, the conquest of Yamato (1560), Kumeda (1562), to Nagayoshi\'s death (1564).',
               '自江口（1549年）起：两逐将军（1549、1553年），自芥川、饭盛统治畿内与四国诸国，平大和（1560年），久米田（1562年），至长庆卒（1564年）止。'),
             P(1564, 1577, 'The Three Miyoshi and the Awa house', '三好三人众与阿波三好家',
               'From Nagayoshi\'s death (1564): the murder of the shogun Yoshiteru (1565), the war with Matsunaga, Nobunaga\'s entry into Kyoto '
               '(1568), Noda–Fukushima (1570), the retreat to Awa, to Nagaharu\'s fall (1577).',
               '自长庆卒（1564年）起：弑将军义辉（1565年），与松永之战，信长入京（1568年），野田、福岛（1570年），退守阿波，至长治败亡（1577年）止。')]
            if MIYO_A else
            [P(1549, 1568, 'Regime of Miyoshi Nagayoshi and his heirs', '三好长庆及其继承者政权',
               'From Eguchi (1549): the expulsions of the shogun, rule of the Home Provinces and Shikoku, Nagayoshi\'s death (1564), the murder of '
               'Yoshiteru (1565) and the war of the Three Miyoshi with Matsunaga, to Nobunaga\'s entry into Kyoto (1568).',
               '自江口（1549年）起：逐将军，统治畿内与四国，长庆卒（1564年），弑义辉（1565年），三人众与松永之战，至信长入京（1568年）止。')]),
    src=SRC_Y, reason=f'Miyoshi 1549–{MEND}, Sengoku domains (G6c; I6 F3; S125 D2 {SW["D2"]})')
add(MIYO, 'Miyoshi Nagayoshi', '三好长庆', 1549, 1564, src=SRC_Y, nen='Head from 1532; died at Iimori (1564)', nzh='1532年为家督；1564年卒于饭盛城')
add(MIYO, 'Miyoshi Yoshitsugu', '三好义继', 1564, 1568, src=SRC_Y, nen='Nagayoshi\'s nephew and heir under the Three Miyoshi and Matsunaga; submitted to '
    'Nobunaga (1568), killed at Wakae (1573)', nzh='长庆之侄与嗣子，受三人众与松永辅佐；1568年降信长，1573年死于若江城')
if MIYO_A:
    add(MIYO, 'Miyoshi Nagaharu', '三好长治', 1568, 1577, src=SRC_Y, cert='probable', nen='Head of the Awa Miyoshi from 1562 (as a child); led the house '
        'after Yoshitsugu\'s submission; killed himself in Awa (1576–1577)', nzh='1562年幼年继阿波三好家；义继降后统其家；1576—1577年自尽于阿波')
    add(MIYO, 'Shinohara Nagafusa', '篠原长房', 1568, 1573, role='effective_ruler', title='title.shugodai', src=SRC_Y, cert='probable',
        nen='Awa steward who led the Miyoshi armies for the young Nagaharu; destroyed by him (1573)', nzh='阿波重臣，代幼主长治统领三好军；1573年为长治所灭')
jp_attrs(MIYO, 1549, MEND, SRC_Y)
attr(MIYO, 'capital', 'place.akutagawa', 'seat', 1553, 1560, primary='false', src=SRC_Y, nen='Akutagawa Castle (Koshimizu in Settsu before 1553)',
     nzh='芥川山城（1553年前居摄津越水城）')
attr(MIYO, 'capital', 'place.iimori', 'seat', 1560, 1568, src=SRC_Y, nen='Iimori Castle', nzh='饭盛山城')
if MIYO_A:
    attr(MIYO, 'capital', 'place.shozui', 'seat', 1568, 1577, primary='false', src=SRC_Y, nen='Shōzui in Awa', nzh='阿波胜瑞')
d.add_relation(MIYO, MURO, 'vassal_of', start=1549, end=min(MEND, 1573), certainty='probable', source=SRC_Y, note_en='Nominal: Nagayoshi in the '
               'shogun\'s retinue (shōbanshū) after 1558; the house expelled and killed shoguns', note_zh='名义上：1558年后长庆列幕府相伴众；然其家曾逐弑将军')
if HOSO_B:
    d.add_relation(HOSO, MIYO, 'succeeded_by', start=1549, certainty='probable', source=SRC_Y, note_en='Eguchi (1549)', note_zh='江口之战（1549年）')

# ================================================================== 3. Kaga ikki (the Hongan-ji), 1488–1580 (D4)
SRC_K = W + ';' + K['kaga']
KS = 1488 if KAGA_A else 1531
if KAGA_A:
    place('place.yamashina', 'Yamashina Hongan-ji', '山科本愿寺', 'Yamashina-ku, Kyoto', '京都市山科区', 'The Hongan-ji at Yamashina, seat of the monshu '
          '1483–1532; the point is that of Yamashina ward.', '山科本愿寺，1483—1532年门主所居；坐标取今京都市山科区。', '~Yamashina-ku, Kyoto', src=SRC_K)
place('place.ishiyama', 'Ishiyama Hongan-ji', '石山本愿寺', 'Chūō-ku, Osaka', '大阪市中央区', 'The fortified Hongan-ji at Ishiyama (Osaka), seat of the '
      'monshu 1533–1580; the point is that of Chūō ward.', '石山（大坂）本愿寺，1533—1580年门主所居之城郭寺院；坐标取今大阪市中央区。', '~Chūō-ku, Osaka', src=SRC_K)
place('place.kanazawa_gobo', 'Kanazawa Gobō', '金泽御坊', 'Kanazawa', '金泽市', 'The Kanazawa Gobō (Oyama Gobō), the Hongan-ji\'s seat of government '
      'in Kaga 1546–1580, later the site of Kanazawa Castle.', '金泽御坊（尾山御坊），1546—1580年本愿寺治加贺之所，后为金泽城址。', 'Kanazawa', src=SRC_K)
KAGA = newp('kaga', fields={'name_en': 'Kaga ikki', 'name_zh': '加贺一向一揆', 'founder_en': 'Rennyo' if KAGA_A else 'Shōnyo',
                             'founder_zh': '莲如' if KAGA_A else '证如', 'enwiki': 'Ikkō-ikki'},
    spans=[{'start': KS, 'end': 1580, 'certainty': 'probable', 'source': SRC_K,
            'note_en': (('From 1488: the Ikkō (Jōdo Shinshū) league of Kaga, which had helped Togashi Masachika to the shugo office (1474), rose again '
                         'and destroyed him at Takao Castle (the Chōkyō ikki), setting up Togashi Yasutaka as a nominal shugo; the province, "held by '
                         'the peasants", was then governed by the districts (kōri) of kokujin and the leagues (kumi) of followers under the Hongan-ji '
                         'family temples of Rennyo\'s sons (the Three Temples of Kaga), whose authority also covered the followers of Etchū, Echizen '
                         'and Noto (Sekai daihyakka and Nipponica "Kaga ikkō ikki", Kinryū Shizuka, on Kotobank). ') if KAGA_A else
                        ('From 1531 (S125 D4 b): the Kyōroku disturbance ended the rule of the Three Temples of Kaga and brought the districts and '
                         'leagues of the Kaga ikki directly under the Hongan-ji (Sekai daihyakka "Kaga ikkō ikki", Kinryū Shizuka, on Kotobank); '
                         'the province had been held by the league since it destroyed the shugo Togashi Masachika (1488). ')) +
                       'After the Kyōroku disturbance (1531) the Hongan-ji ruled Kaga directly, from 1546 through the Kanazawa Gobō; the monshu at '
                       'Yamashina and from 1533 at Ishiyama (Osaka) reigned over the league "patriarchally", holding military command and foreign '
                       'relations. The Kaga men, with Echizen and Noto followers, fought the Asakura (1555, 1564), the Uesugi (early 1570s) and Oda '
                       'Nobunaga, while the Ishiyama Hongan-ji itself fought Nobunaga from 1570. ' + GATE_EN + 'I6 F3: a province ruled from outside '
                       'it by the Hongan-ji, with followers in neighbouring provinces, for ' + ('92' if KAGA_A else '49') + ' years. Ends 1580: the '
                       'monshu Kennyo made peace with Nobunaga and left Ishiyama (April 1580), and Shibata Katsuie took the Kanazawa Gobō; the last '
                       'mountain leagues were crushed in 1582. Evidence tier A (I4 v1.24): contemporary records throughout.',
            'note_zh': (('1488年起：曾助富樫政亲得守护职（1474年）之加贺一向宗（净土真宗）一揆再起，于高尾城灭政亲（长享一揆），立富樫泰高为名义守护；“百姓所持之国”自此'
                         '由国人之“郡”与门徒之“组”治理，统于莲如诸子所居之本愿寺一门寺院（贺州三寺），其权威兼及越中、越前、能登门徒（《世界大百科事典》与Nipponica'
                         '“加贺一向一揆”，金龙静，Kotobank）。') if KAGA_A else
                        ('1531年起（S125 D4 b）：享禄错乱结束贺州三寺之统治，使加贺一揆之“郡”“组”直属本愿寺（《世界大百科事典》“加贺一向一揆”，金龙静，Kotobank）；'
                         '加贺自一揆灭守护富樫政亲（1488年）后即由一揆掌握。')) +
                       '享禄错乱（1531年）后本愿寺直接统治加贺，1546年起经金泽御坊；居山科、1533年后居石山（大坂）之门主“家长式”君临一揆，掌军事与对外交涉。加贺众'
                       '与越前、能登门徒相继与朝仓（1555、1564年）、上杉（1570年代初）及织田信长交战，石山本愿寺亦自1570年与信长相抗。' + GATE_ZH + 'I6 F3：本愿寺'
                       '自国外统治一国，兼有邻国门徒，凡' + ('92' if KAGA_A else '49') + '年。1580年而止：门主显如与信长议和，退出石山（1580年4月），柴田胜家取金泽御坊；'
                       '残余山内一揆1582年被平。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=([P(1488, 1531, 'The Three Temples of Kaga', '贺州三寺时期',
               'From the Chōkyō rising (1488): Kaga under the Hongan-ji family temples and a nominal Togashi shugo, the Eishō and Daiei risings '
               'across the Hokuriku (1506, 1521), to the Kyōroku disturbance (1531).', '自长享一揆（1488年）起：加贺由本愿寺一门寺院统治，富樫氏为名义守护，永正、大永一揆波及北陆（1506、1521年），至享禄错乱（1531年）止。')]
            if KAGA_A else []) +
           [P(1531, 1570, 'Direct rule of the Hongan-ji', '本愿寺直辖时期',
              'From the Kyōroku disturbance (1531): Kaga governed from Yamashina and Ishiyama and from 1546 through the Kanazawa Gobō, the wars with '
              'the Asakura (1555, 1564), to the outbreak of war with Nobunaga (1570).', '自享禄错乱（1531年）起：自山科、石山并1546年起经金泽御坊治加贺，与朝仓之战（1555、1564年），至与信长开战（1570年）止。'),
            P(1570, 1580, 'The Ishiyama war', '石山合战时期',
              'From the Hongan-ji\'s rising against Nobunaga (1570): Nagashima, the Echizen ikki (1574–1575), Tedorigawa beside the Uesugi (1577), '
              'to Kennyo\'s withdrawal from Ishiyama and the fall of the Kanazawa Gobō (1580).', '自本愿寺举兵抗信长（1570年）起：长岛，越前一揆（1574—1575年），与上杉同胜于手取川（1577年），至显如退出石山与金泽御坊陷落（1580年）止。')],
    src=SRC_K, reason=f'Kaga ikki (Hongan-ji) {KS}–1580, Sengoku domains (G6c; I6 F3; S125 D4 {SW["D4"]})')
if KAGA_A:
    add(KAGA, 'Rennyo', '莲如', 1488, 1489, title='title.monshu', src=SRC_K, nen='Eighth monshu (from 1457); rebuked the rising but did not disown it; '
        'retired 1489, died 1499', nzh='第八代门主（1457年起）；斥责一揆而未与之绝；1489年隐退，1499年卒')
    add(KAGA, 'Jitsunyo', '实如', 1489, 1525, title='title.monshu', src=SRC_K, nen='Ninth monshu; ordered the Eishō and Daiei risings (1506, 1521)',
        nzh='第九代门主；号令永正、大永一揆（1506、1521年）')
add(KAGA, 'Shōnyo', '证如', max(1525, KS), 1554, title='title.monshu', src=SRC_K, nen='Tenth monshu (from 1525, aged ten); moved to Ishiyama (1533)',
    nzh='第十代门主（1525年十岁继位）；1533年移石山')
add(KAGA, 'Kennyo', '显如', 1554, 1580, title='title.monshu', src=SRC_K, alt_en='Kōsa', alt_zh='光佐', nen='Eleventh monshu; at war with Nobunaga '
    '1570–1580; left Ishiyama for Saginomori in Kii (1580)', nzh='第十一代门主；1570—1580年与信长交战；1580年退出石山，移纪伊鹭森')
attr(KAGA, 'ethnic_group', 'eth.yamato', 'ruling', KS, 1580, src=SRC_K)
attr(KAGA, 'language', 'lang.japanese', 'official', KS, 1580, src=W, nen='Letters (Rennyo\'s ofumi) and league documents in Japanese',
     nzh='书信（莲如《御文》）与一揆文书用日语')
attr(KAGA, 'language', 'lang.literary_chinese', 'official', KS, 1580, primary='false', src=W, nen='Formal temple documents in Literary Chinese',
     nzh='寺院正式文书用汉文')
attr(KAGA, 'religion', 'rel.jodo_shinshu', 'official', KS, 1580, src=SRC_K, nen='The Hongan-ji\'s Jōdo Shinshū, whose followers formed the leagues',
     nzh='本愿寺之净土真宗，门徒结为一揆')
attr(KAGA, 'government_type', 'gov.theocracy', '', KS, 1580, src=SRC_K, nen='Leagues of kokujin and followers under the Hongan-ji monshu and his '
     'family temples, with a nominal shugo (a "republic" in Sekai daihyakka\'s phrase, ruled by the sect)', nzh='国人与门徒之一揆统于本愿寺门主及一门寺院，另有名义守护'
     '（《世界大百科事典》称为由宗门统治之“共和政体”）')
if KAGA_A:
    attr(KAGA, 'capital', 'place.yamashina', 'seat', 1488, 1532, primary='false', src=SRC_K, nen='The monshu at Yamashina; in Kaga the Three Temples',
         nzh='门主居山科；加贺由三寺治理')
attr(KAGA, 'capital', 'place.ishiyama', 'seat', 1533, 1580, src=SRC_K, nen='The monshu at Ishiyama (Osaka)', nzh='门主居石山（大坂）')
attr(KAGA, 'capital', 'place.kanazawa_gobo', 'secondary', 1546, 1580, primary='false', src=SRC_K, nen='The Kanazawa Gobō, seat of government in Kaga',
     nzh='金泽御坊，加贺之治所')
d.add_relation(KAGA, AZUCHI, 'merged_into', start=1580, certainty='certain', source=SRC_K, note_en='Kaga taken by Shibata Katsuie for Nobunaga (1580)',
               note_zh='加贺为柴田胜家代信长所取（1580年）')

# ================================================================== 4. Date, 1514–1590 (D3)
SRC_D = W + ';' + K['date']
DS = 1467 if DATE_B else 1514
place('place.yanagawa_date', 'Yanagawa', '梁川', 'Date, Fukushima', '伊达市', 'Yanagawa Castle in Date district, the Date seat from 1426 to 1532; '
      'the point is that of Date city.', '伊达郡梁川城，1426—1532年伊达氏之居城；坐标取今伊达市。', '~Date, Fukushima', src=SRC_D)
place('place.kuwaori_nishiyama', 'Kuwaori-Nishiyama', '桑折西山', 'Koori, Fukushima', '桑折町', 'Nishiyama Castle at Kuwaori in Date district, Tanemune\'s '
      'seat 1532–1548; the point is that of Koori.', '伊达郡桑折西山城，稙宗1532—1548年之居城；坐标取今桑折町。', '~Koori, Fukushima', src=SRC_D)
place('place.yonezawa', 'Yonezawa', '米泽', 'Yonezawa, Yamagata', '米泽市', 'Yonezawa in Okitama (Dewa), the Date seat from about 1548 to 1589.',
      '出羽置赐郡米泽，约1548至1589年伊达氏之居城。', 'Yonezawa', src=SRC_D)
place('place.kurokawa_aizu', 'Kurokawa (Aizu)', '黑川（会津）', 'Aizuwakamatsu', '会津若松市', 'Kurokawa Castle in Aizu, the Ashina seat taken by Date '
      'Masamune (1589); later Aizu-Wakamatsu.', '会津黑川城，芦名氏之居城，1589年为伊达政宗所取；后称会津若松。', 'Aizuwakamatsu', src=SRC_D)
DEN = ('From 1467 (S125 D3 b): the Date held Date, Shinobu, Katta, Igu, Watari, Shibata, Natori and Miyagi with Okitama in Dewa by the early 15th '
       'century and allied with the shogunate against the Kamakura kubō (Sekai daihyakka "Date-shi", Kobayashi Seiji, on Kotobank); Narimune (head '
       '1469) was "the greatest warrior house of Ōshū", sending vast gifts to Kyoto (1483). The span is read from the Ōnin War, when the provinces '
       'were left to themselves. ') if DATE_B else (
       'From 1514: Date Tanemune succeeded his father and in the same year defeated the Mogami at Hasedō and made them dependants (jawiki '
       '"伊達稙宗"); he "grew into a sengoku daimyō" (Mypedia "Date-shi", on Kotobank), was made shugo of Mutsu (1522) without precedent, wrote the '
       'house law Jinkaishū (1536) and placed his sons as heirs of the Ōsaki and Kasai. The house already held Okitama in Dewa and the southern '
       'Mutsu districts from the early 15th century (Sekai daihyakka "Date-shi", Kobayashi Seiji). Nominal start: 1189 (Date district granted '
       'after the Ōshū campaign). ')
DZH = ('1467年起（S125 D3 b）：15世纪初伊达氏已领伊达、信夫、刈田、伊具、亘理、柴田、名取、宫城诸郡及出羽置赐，与幕府结盟对抗镰仓公方（《世界大百科事典》“伊达氏”，'
       '小林清治，Kotobank）；成宗（1469年继家督）为“奥州最大之武家”，1483年上洛献礼甚厚。时段自应仁之乱、诸国各自为政起算。') if DATE_B else (
       '1514年起：伊达稙宗继父位，同年于长谷堂破最上氏而使之从属（日文维基“伊达稙宗”）；“成长为战国大名”（Mypedia“伊达氏”，Kotobank），1522年破例任陆奥守护，'
       '1536年定分国法《尘芥集》，使其子入嗣大崎、葛西。伊达氏自15世纪初已领出羽置赐及陆奥南部诸郡（《世界大百科事典》“伊达氏”，小林清治）。名义起始：1189年（奥州合战后受封伊达郡）。')
DATEP = newp('date', fields={'name_en': 'Date', 'name_zh': '伊达氏', 'founder_en': 'Date Mochimune' if DATE_B else 'Date Tanemune',
                             'founder_zh': '伊达持宗' if DATE_B else '伊达稙宗', 'enwiki': 'Date clan'},
    spans=[{'start': DS, 'end': 1590, 'certainty': 'probable', 'source': SRC_D,
            'note_en': DEN + 'After the Tenbun war between Tanemune and his son Harumune (1542–1548) the dependants broke away; Harumune moved to '
                       'Yonezawa and was made Ōshū tandai; Terumune recovered Igu (1584); Masamune defeated the Sendō lords at Hitotoribashi '
                       '(1585), destroyed the Ashina at Suriagehara and took Aizu (1589), ignoring Hideyoshi\'s order against private war. ' + GATE_EN +
                       'I6 F3: Okitama in Dewa beyond the home province throughout, and dependent lords.' + NOM + ' Ends 1590: Masamune submitted '
                       'to Toyotomi Hideyoshi at Odawara (June 1590) and lost Aizu, Iwase and Asaka. Evidence tier A (I4 v1.24): contemporary records '
                       'throughout.',
            'note_zh': DZH + '稙宗、晴宗父子之天文之乱（1542—1548年）后诸从属者离去；晴宗移米泽，任奥州探题；辉宗复伊具（1584年）；政宗于人取桥破仙道诸侯（1585年），'
                       '摺上原灭芦名而取会津（1589年），无视秀吉之私战禁令。' + GATE_ZH + 'I6 F3：始终领本国以外之出羽置赐，并有从属领主。' + NOMZ + '1590年而止：'
                       '政宗赴小田原降于丰臣秀吉（1590年6月），失会津、岩濑、安积。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=([P(1467, 1514, 'Mochimune to Hisamune', '持宗至尚宗时期',
               'From the Ōnin War (1467): the wars with the Kokubun and Sagae, Narimune\'s embassy to Kyoto (1483) and Hisamune\'s troubled reign, to '
               'Tanemune\'s succession (1514).', '自应仁之乱（1467年）起：与国分、寒河江氏之战，成宗上洛（1483年），尚宗时之内乱，至稙宗继位（1514年）止。')]
            if DATE_B else []) +
           [P(1514, 1548, 'Reign of Date Tanemune', '伊达稙宗时期',
              'From Tanemune\'s succession (1514): the Mogami made dependants, shugo of Mutsu (1522), the Jinkaishū (1536), sons placed in the Ōsaki '
              'and Kasai, to the end of the Tenbun war (1548).', '自稙宗继位（1514年）起：使最上从属，任陆奥守护（1522年），《尘芥集》（1536年），诸子入嗣大崎、葛西，至天文之乱终（1548年）止。'),
            P(1548, 1590, 'Harumune to Masamune', '晴宗至政宗时期',
              'From Harumune\'s victory in the Tenbun war (1548): the move to Yonezawa, the Ōshū tandai office, Terumune\'s recovery of Igu, '
              'Masamune\'s conquests of the Sendō and Aizu (1585–1589), to the submission at Odawara (1590).',
              '自晴宗胜于天文之乱（1548年）起：移米泽，任奥州探题，辉宗复伊具，政宗取仙道、会津（1585—1589年），至小田原臣服（1590年）止。')],
    src=SRC_D, reason=f'Date {DS}–1590, Sengoku domains (G6c; I6 F3; S125 D3 {SW["D3"]})')
if DATE_B:
    add(DATEP, 'Date Mochimune', '伊达持宗', 1467, 1469, src=SRC_D, nen='Head from 1412; rebelled against the Kamakura kubō (1413); died 1469',
        nzh='1412年为家督；1413年反镰仓公方；1469年卒')
    add(DATEP, 'Date Narimune', '伊达成宗', 1469, 1487, src=SRC_D, cert='probable', nen='Embassy to Kyoto (1483); death year uncertain (1487 in the house '
        'histories)', nzh='1483年上洛；卒年不详（家史作1487年）')
    add(DATEP, 'Date Hisamune', '伊达尚宗', 1487, 1514, src=SRC_D, cert='probable', nen='Succession year uncertain; fled to Aizu in a revolt (1494); died '
        '1514', nzh='继位年不详；1494年因内乱避走会津；1514年卒')
add(DATEP, 'Date Tanemune', '伊达稙宗', 1514, 1548, src=SRC_D, alt_en='Date Takamune', alt_zh='伊达高宗', nen='Shugo of Mutsu (1522); forced to retire to '
    'Marumori after the Tenbun war (1548); died 1565', nzh='1522年任陆奥守护；天文之乱后被迫隐居丸森（1548年）；1565年卒')
add(DATEP, 'Date Harumune', '伊达晴宗', 1548, 1565, src=SRC_D, nen='Moved to Yonezawa; Ōshū tandai (1555–1559); retired to Sugime (1565)',
    nzh='移米泽；任奥州探题（1555—1559年）；1565年隐居杉目')
add(DATEP, 'Date Terumune', '伊达辉宗', 1565, 1584, src=SRC_D, nen='Recovered Igu (1584); retired October 1584 and was killed in 1585',
    nzh='复伊具（1584年）；1584年10月隐退，1585年遇害')
add(DATEP, 'Date Masamune', '伊达政宗', 1584, 1590, src=SRC_D, nen='Took Aizu (1589); submitted to Hideyoshi at Odawara (1590); later lord of Sendai',
    nzh='取会津（1589年）；1590年于小田原降秀吉；后为仙台藩主')
jp_attrs(DATEP, DS, 1590, SRC_D)
attr(DATEP, 'capital', 'place.yanagawa_date', 'seat', DS, 1532, primary='false', src=SRC_D, nen='Yanagawa Castle', nzh='梁川城')
attr(DATEP, 'capital', 'place.kuwaori_nishiyama', 'seat', 1532, 1548, primary='false', src=SRC_D, nen='Kuwaori-Nishiyama Castle', nzh='桑折西山城')
attr(DATEP, 'capital', 'place.yonezawa', 'seat', 1548, 1589, src=SRC_D, nen='Yonezawa Castle (date of the move about 1548)', nzh='米泽城（约1548年迁）')
attr(DATEP, 'capital', 'place.kurokawa_aizu', 'seat', 1589, 1590, primary='false', src=SRC_D, nen='Kurokawa Castle in Aizu, taken from the Ashina', nzh='夺自芦名氏之会津黑川城')
d.add_relation(DATEP, MURO, 'vassal_of', start=DS, end=1573, certainty='probable', source=SRC_D, note_en='Nominal: shugo of Mutsu (1522) and Ōshū tandai '
               '(1555/1559); names from the shoguns', note_zh='名义上：陆奥守护（1522年）与奥州探题（1555/1559年）；历代受将军偏讳')
d.add_relation(DATEP, AZUCHI, 'merged_into', start=1590, certainty='certain', source=SRC_D, note_en='Masamune\'s submission at Odawara (1590)',
               note_zh='政宗于小田原臣服（1590年）')

# ================================================================== 5. Satomi, 1534–1590
SRC_S = W + ';' + K['satomi']
place('place.inamura', 'Inamura', '稻村', 'Tateyama, Chiba', '馆山市', 'Inamura Castle in Awa, the seat of the early Satomi; the point is that of '
      'Tateyama.', '安房稻村城，前期里见氏之居城；坐标取今馆山市。', '~Tateyama, Chiba', src=SRC_S)
place('place.kururi', 'Kururi', '久留里', 'Kimitsu, Chiba', '君津市', 'Kururi Castle in Kazusa, Satomi Yoshitaka\'s seat; the point is that of '
      'Kimitsu.', '上总久留里城，里见义尧之居城；坐标取今君津市。', '~Kimitsu, Chiba', src=SRC_S)
place('place.okamoto_awa', 'Okamoto', '冈本', 'Minamibōsō, Chiba', '南房总市', 'Okamoto Castle in Awa, Satomi Yoshiyori\'s seat; the point is that of '
      'Minamibōsō.', '安房冈本城，里见义赖之居城；坐标取今南房总市。', '~Minamibōsō, Chiba', src=SRC_S)
SATO = newp('satomi', fields={'name_en': 'Satomi', 'name_zh': '里见氏', 'founder_en': 'Satomi Yoshitaka', 'founder_zh': '里见义尧', 'enwiki': 'Satomi clan'},
    spans=[{'start': 1534, 'end': 1590, 'certainty': 'probable', 'source': SRC_S,
            'note_en': 'From 1534: Satomi Yoshitaka, of a cadet line, destroyed the head Satomi Yoshitoyo at Inukake with Hōjō help and took the house '
                       '(the Tenbun internal strife, now read as a coup of the cadet line; jawiki "里見氏"), then broke with the Hōjō. Awa had been held '
                       'by the house since about 1508 (Yoshimichi). After the first Kōnodai (1538) Yoshitaka held Kururi and his son Yoshihiro Sanuki '
                       'in Kazusa and took the Oyumi kubō\'s place in the two Fusa provinces against the Hōjō (Sekai daihyakka "Satomi-shi", Ogasawara '
                       'Nagakazu, on Kotobank). ' + GATE_EN + 'I6 F3: Kazusa beyond Awa from about 1538 to 1590, about fifty years. Nominal start: '
                       'about 1445–1508 (Satomi Yoshizane and Yoshimichi in Awa; the early generations are poorly attested). Ends 1590: Yoshiyasu, who '
                       'had made war against Hideyoshi\'s ban, came late to Odawara and kept only Awa by Hideyoshi\'s grant. Evidence tier A (I4 '
                       'v1.24).',
            'note_zh': '1534年起：庶流里见义尧借北条氏之助于犬挂灭家督里见义丰而夺其家（天文内讧，今多视为庶流之政变；日文维基“里见氏”），旋与北条绝。里见氏约1508年'
                       '（义通）起已领安房。第一次国府台（1538年）后义尧据久留里、其子义弘据佐贯于上总，代小弓公方与北条争两总（《世界大百科事典》“里见氏”，小笠原长和，'
                       'Kotobank）。' + GATE_ZH + 'I6 F3：约1538至1590年领安房以外之上总，约五十年。名义起始：约1445—1508年（里见义实、义通于安房；初期数代史料甚少）。'
                       '1590年而止：曾违秀吉私战禁令之义康迟赴小田原，凭秀吉之封仅保安房。证据等级A（I4 v1.24）。'}],
    phases=[P(1534, 1562, 'Reign of Satomi Yoshitaka', '里见义尧时期',
              'From Inukake (1534): the break with the Hōjō, the first Kōnodai (1538), the move into Kazusa and Kururi, the defence of Kururi '
              '(1560), to Yoshitaka\'s retirement (1562).', '自犬挂之战（1534年）起：与北条绝，第一次国府台（1538年），进据上总与久留里，固守久留里（1560年），至义尧隐退（1562年）止。'),
            P(1562, 1590, 'Yoshihiro to Yoshiyasu', '义弘至义康时期',
              'From Yoshihiro\'s succession (1562): the second Kōnodai (1564), Mifuneyama (1567), the peace with the Hōjō (1577), the succession war '
              'of Yoshiyori (1578–1580), to the loss of Kazusa at Odawara (1590).', '自义弘继位（1562年）起：第二次国府台（1564年），三船山（1567年），与北条议和（1577年），义赖之继承战（1578—1580年），至小田原后失上总（1590年）止。')],
    src=SRC_S, reason='Satomi 1534–1590, Sengoku domains (G6c; I6 F3)')
add(SATO, 'Satomi Yoshitaka', '里见义尧', 1534, 1562, src=SRC_S, nen='Took the headship at Inukake (1534); retired 1562 but kept power until his death '
    '(1574)', nzh='1534年犬挂之战夺家督；1562年隐退而掌实权至卒（1574年）')
add(SATO, 'Satomi Yoshitaka', '里见义尧', 1562, 1574, role='effective_ruler', src=SRC_S, nen='Retired head holding power', nzh='隐退后仍掌实权')
add(SATO, 'Satomi Yoshihiro', '里见义弘', 1562, 1578, src=SRC_S, nen='Died at Kururi (1578)', nzh='1578年卒于久留里城')
add(SATO, 'Satomi Yoshiyori', '里见义赖', 1578, 1587, src=SRC_S, cert='probable', nen='Won the succession war against Umeōmaru (1580); died 1587 (or '
    'October 1586)', nzh='1580年胜梅王丸而统一家督；1587年卒（或1586年10月）')
add(SATO, 'Satomi Yoshiyasu', '里见义康', 1587, 1590, src=SRC_S, nen='Kept Awa only after Odawara (1590); lord of Tateyama', nzh='小田原后仅保安房（1590年）；馆山城主')
jp_attrs(SATO, 1534, 1590, SRC_S)
attr(SATO, 'capital', 'place.inamura', 'seat', 1534, 1540, primary='false', src=SRC_S, cert='probable', nen='Inamura Castle in Awa (the date of the move to Kururi is '
     'approximate)', nzh='安房稻村城（移久留里之年为约数）')
attr(SATO, 'capital', 'place.kururi', 'seat', 1540, 1578, src=SRC_S, cert='probable', nen='Kururi Castle; Yoshihiro at Sanuki (Kazusa) from 1567',
     nzh='久留里城；1567年起义弘居上总佐贯城')
attr(SATO, 'capital', 'place.okamoto_awa', 'seat', 1578, 1590, primary='false', src=SRC_S, cert='probable', nen='Okamoto Castle in Awa (Yoshiyasu at Tateyama from 1588)',
     nzh='安房冈本城（1588年起义康居馆山城）')
d.add_relation(SATO, AZUCHI, 'merged_into', start=1590, certainty='certain', source=SRC_S, note_en='Kept Awa by Hideyoshi\'s grant after Odawara (1590)',
               note_zh='小田原后凭秀吉之封保安房（1590年）')

# ================================================================== 6. Events
ph = {k: ids(v) for k, v in NEW.items()}
if HOSO_B:
    d.link_event(E_MEIO, HOSO, 'party', 'start', source=SRC_H)
ev('Eishō disturbance', '永正错乱', 'evt.civil_war', 1507, 1508, [(MURO, 'party', ''), (HOSO, 'party', 'phase')],
   'Hosokawa Masamoto was murdered by retainers backing his adopted son Sumiyuki (1507); Sumimoto and then Takakuni, with the Ōuchi and the '
   'restored shogun Yoshitane, fought for the Keichō house, which Takakuni held from 1508.', '细川政元为拥立养子澄之之家臣所杀（1507年）；澄元与高国相争京兆家，'
   '高国借大内氏与复位之将军义稙于1508年得之。', src=SRC_H)
ev('Battle of Eguchi', '江口之战', 'evt.battle', 1549, 1549, [(MIYO, 'party', 'start'), (HOSO, 'party', 'end'), (MURO, 'affected', '')],
   'Miyoshi Nagayoshi destroyed Miyoshi Masanaga\'s army at Eguchi in Settsu (July 1549); Hosokawa Harumoto and the shoguns Yoshiharu and Yoshiteru '
   'fled to Ōmi.', '三好长庆于摄津江口歼三好政长军（1549年7月）；细川晴元与将军义晴、义辉出奔近江。', src=SRC_Y)
ev('Battle of Kumeda', '久米田之战', 'evt.battle', 1562, 1562, [(MIYO, 'party', '')],
   'Hatakeyama Takamasa defeated and killed Miyoshi Jikkyū (Yoshikata), Nagayoshi\'s brother and lord of Awa, at Kumeda in Izumi (1562).',
   '畠山高政于和泉久米田败杀长庆之弟、阿波之主三好实休（义贤）（1562年）。', src=SRC_Y)
ev('Eiroku incident', '永禄之变', 'evt.assassination', 1565, 1565, [(MIYO, 'party', ''), (MURO, 'affected', '')],
   'The Three Miyoshi and Matsunaga Hisamichi attacked the shogun\'s palace in Kyoto and killed the shogun Ashikaga Yoshiteru (June 1565).',
   '三好三人众与松永久通袭京都将军御所，弑将军足利义辉（1565年6月）。', src=SRC_Y)
d.link_event(E_NOBU, MIYO, 'party', '' if MIYO_A else 'end', source=SRC_Y)
ev('Battle of Noda–Fukushima', '野田、福岛之战', 'evt.battle', 1570, 1570, [(MIYO if MIYO_A else None, 'party', ''), (KAGA, 'party', 'phase')],
   'The Three Miyoshi landed in Settsu and fortified Noda and Fukushima; when Nobunaga besieged them the Ishiyama Hongan-ji rose against him (October '
   '1570), opening the Ishiyama war.', '三好三人众登陆摄津，筑野田、福岛二城；信长围之，石山本愿寺起兵相抗（1570年10月），石山合战由此而始。', src=SRC_K)
if MIYO_A:
    ev('Fall of Miyoshi Nagaharu', '三好长治之败亡', 'evt.revolt', 1576, 1577, [(MIYO, 'party', 'end')],
       'The Awa shugo Hosokawa Saneyuki and the kokujin Ichinomiya and Izawa rose against Miyoshi Nagaharu, who was beaten and killed himself at Bekkū '
       '(December 1576 or March 1577).', '阿波守护细川真之与国人一宫、伊泽氏起兵反三好长治，长治兵败，自尽于别宫（1576年12月或1577年3月）。', src=SRC_Y)
ev('Chōkyō ikki', '长享一揆', 'evt.revolt', 1488, 1488, [(KAGA if KAGA_A else None, 'party', 'start')],
   'The Ikkō league of Kaga besieged the shugo Togashi Masachika at Takao Castle; he killed himself (July 1488) and the league set up Togashi Yasutaka '
   'as a nominal shugo.', '加贺一向一揆围守护富樫政亲于高尾城，政亲自尽（1488年7月），一揆立富樫泰高为名义守护。', src=SRC_K)
ev('Kyōroku disturbance', '享禄错乱', 'evt.civil_war', 1531, 1531, [(KAGA, 'party', 'phase' if KAGA_A else 'start')],
   'War between the Three Temples of Kaga and the Hongan-ji\'s new leadership under the young monshu Shōnyo; the Three Temples fell and Kaga came '
   'directly under the Hongan-ji (1531).', '贺州三寺与幼主证如下之本愿寺新领导层交战；三寺败亡，加贺直属本愿寺（1531年）。', src=SRC_K)
ev('Ishiyama Hongan-ji war', '石山合战', 'evt.war', 1570, 1580, [(KAGA, 'party', ''), (AZUCHI, 'party', '')],
   'The Hongan-ji and its leagues fought Oda Nobunaga for ten years from the fortified Ishiyama Hongan-ji, Nagashima and Kaga, with the Mōri fleet '
   'and the Saika men; it ended with Kennyo\'s withdrawal from Ishiyama (April 1580).', '本愿寺及其一揆以城郭化之石山本愿寺、长岛与加贺为据点，联毛利水军与杂贺众，与织田信长'
   '相抗十年，以显如退出石山（1580年4月）告终。', src=SRC_K)
d.link_event('E01102', KAGA, 'party', '', source=SRC_K)
ev('Fall of the Kanazawa Gobō', '金泽御坊陷落', 'evt.siege', 1580, 1580, [(KAGA, 'party', 'end'), (AZUCHI, 'party', '')],
   'Shibata Katsuie took the Kanazawa (Oyama) Gobō after Kennyo\'s peace with Nobunaga (1580); the Kaga league was broken up and its last leaders '
   'killed (1580–1582).', '显如与信长议和后，柴田胜家取金泽（尾山）御坊（1580年）；加贺一揆解体，残余首领被杀（1580—1582年）。', src=SRC_K)
ev('Tenbun war', '天文之乱', 'evt.civil_war', 1542, 1548, [(DATEP, 'party', 'phase')],
   'Date Harumune confined his father Tanemune (1542); the war between father and son drew in the lords of southern Ōu and ended with Tanemune\'s '
   'retirement (1548), after which the Ōsaki, Kasai, Mogami, Sōma and Ashina left Date control.', '伊达晴宗幽禁其父稙宗（1542年）；父子之战牵动南奥羽诸侯，以稙宗隐退'
   '（1548年）告终，其后大崎、葛西、最上、相马、芦名诸氏脱离伊达控制。', src=SRC_D)
ev('Battle of Hitotoribashi', '人取桥之战', 'evt.battle', 1585, 1585, [(DATEP, 'party', '')],
   'Date Masamune held off the Satake, Ashina and the Sendō lords at Hitotoribashi in Adachi (December 1585) after the death of his father.',
   '伊达政宗于安达郡人取桥抵挡佐竹、芦名与仙道诸侯联军（1585年12月），时其父新丧。', src=SRC_D)
ev('Battle of Suriagehara', '摺上原之战', 'evt.battle', 1589, 1589, [(DATEP, 'party', '')],
   'Date Masamune destroyed the Ashina army below Mount Bandai (June 1589) and took Kurokawa Castle and Aizu, in defiance of Hideyoshi\'s ban on war.',
   '伊达政宗于磐梯山麓歼芦名军（1589年6月），取黑川城与会津，违秀吉私战之禁。', src=SRC_D)
d.link_event(E_ODAWARA, DATEP, 'party', 'end', source=SRC_D)
d.link_event(E_ODAWARA, SATO, 'party', 'end', source=SRC_S)
ev('Battle of Inukake', '犬挂之战', 'evt.battle', 1534, 1534, [(SATO, 'party', 'start')],
   'Satomi Yoshitaka, backed by the Hōjō, defeated and killed the Satomi head Yoshitoyo at Inukake in Awa (April 1534) and took the house.',
   '里见义尧得北条之助，于安房犬挂败杀里见家督义丰（1534年4月），夺其家。', src=SRC_S)
d.link_event(E_KONODAI, SATO, 'party', '', source=SRC_S)
ev('Battle of Kōnodai (1564)', '第二次国府台之战', 'evt.battle', 1564, 1564, [(SATO, 'party', '')],
   'Hōjō Ujiyasu and Ujimasa defeated Satomi Yoshihiro at Kōnodai in Shimōsa (1564); the Satomi lost much of Kazusa for a time.',
   '北条氏康、氏政于下总国府台败里见义弘（1564年）；里见氏一时失上总大部。', src=SRC_S)
ev('Battle of Mifuneyama', '三船山之战', 'evt.battle', 1567, 1567, [(SATO, 'party', '')],
   'Satomi Yoshihiro defeated the Hōjō at Mifuneyama in Kazusa (1567) and restored the Satomi hold on Kazusa.', '里见义弘于上总三船山败北条军（1567年），重固上总之势。', src=SRC_S)
ev('Bōsō peace', '房相一和', 'evt.treaty', 1577, 1577, [(SATO, 'party', '')],
   'Satomi Yoshihiro made peace with Hōjō Ujimasa (1577), withdrew from Shimōsa and kept Awa and Kazusa; the peace held, loosely, to 1590.',
   '里见义弘与北条氏政议和（1577年），退出下总，保安房、上总；此和约大致维持至1590年。', src=SRC_S)

# ================================================================== 7. Measures and ratings
if HOSO_B:
    h_ = ph['hosokawa']
    MD(h_[0], 1500, {'摂津': 1, '丹波': 1, '讃岐': 1, '土佐': 1}, 'Estimate at 1500: the four Keichō provinces (Settsu, Tanba, Sanuki, Tosa).',
       '1500年之估计：京兆家四国（摄津、丹波、赞岐、土佐）。', SRC_H)
    MD(h_[1], 1520, {'摂津': 1, '丹波': 1, '山城': 1}, 'Estimate at 1520: Settsu, Tanba and Yamashiro under Takakuni (Tosa lost after 1507, Sanuki to the '
       'Awa line).', '1520年之估计：高国下之摄津、丹波、山城（土佐1507年后失，赞岐归阿波一系）。', SRC_H)
    rate(HOSO, [dict(econ=B_('Hyōgo and Sakai ports; Hosokawa tally missions to Ming.', '兵库、堺二港；细川氏对明勘合船。'),
                     mil=C_('Deposed a shogun (1493); put down the Yamashiro ikki.', '废立将军（1493年）；平山城国一揆。'),
                     cult=C_('Court and Zen culture of Kyoto.', '京都之公家与禅宗文化。'), tech=TECH,
                     gov=C_('Ruled the shogunate through deputies; the shogun a puppet.', '借守护代掌幕府；将军为傀儡。'),
                     soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
                dict(econ=C_('Kinai markets, contested between rival lines.', '畿内市场，诸系相争。'),
                     mil=D_('Constant wars between rival heirs; Katsuragawa (1527).', '继承者相争不已；桂川之败（1527年）。'),
                     cult=C_('Kyoto culture continued.', '京都文化延续。'), tech=TECH,
                     gov=D_('The house split; rule through rival shoguns.', '家分裂；借对立之将军执政。'),
                     soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])
y_ = ph['miyoshi']
KIN1560 = {'山城': 1, '摂津': 1, '河内': 1, '和泉': 1, '大和': 1, '丹波': 0.5, '淡路': 1, '阿波': 1, '讃岐': 1}
MD(y_[0], 1560, KIN1560, 'Estimate at 1560: Yamashiro, Settsu, Kawachi, Izumi, Yamato (through Matsunaga), half of Tanba, Awaji, Awa and Sanuki.',
   '1560年之估计：山城、摄津、河内、和泉、大和（经松永）、丹波之半、淡路、阿波、赞岐。', SRC_Y)
G_M1 = dict(econ=B_('Sakai and the Kinai markets; Hyōgo and the Inland Sea.', '堺与畿内市场；兵库与濑户内海。'),
            mil=B_('Expelled the shogun twice and held eight or nine provinces.', '两逐将军，领八九国。'),
            cult=B_('Renga patron; tolerated the first Christian missions in Kyoto.', '连歌之赞助者；容许京都初期之天主教传教。'), tech=TECH_G,
            gov=B_('Ended the kanrei system; ruled the Kinai from its own castles.', '终结管领制；自所筑之城统治畿内。'),
            soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))
if MIYO_A:
    MD(y_[1], 1566, {'山城': 1, '摂津': 1, '河内': 1, '和泉': 1, '淡路': 1, '阿波': 1, '讃岐': 1}, 'Estimate at 1566: Yamashiro, Settsu, Kawachi, Izumi, '
       'Awaji, Awa and Sanuki under the Three Miyoshi (Yamato with Matsunaga, at war with them).', '1566年之估计：三人众下之山城、摄津、河内、和泉、淡路、阿波、赞岐（大和属与之交战之松永）。', SRC_Y)
    rate(MIYO, [G_M1, dict(econ=C_('Sakai and the Awa ports.', '堺与阿波诸港。'),
                           mil=C_('Killed a shogun (1565), lost the Kinai to Nobunaga (1568).', '弑将军（1565年），畿内失于信长（1568年）。'),
                           cult=D_('Burnt the Great Buddha Hall of Tōdai-ji in their wars (1567).', '战中焚东大寺大佛殿（1567年）。'), tech=TECH_G,
                           gov=D_('Split between the Three Miyoshi and Matsunaga; Awa misrule.', '三人众与松永分裂；阿波之失政。'),
                           soc=C_('Forced conversions to the Hokke sect in Awa (1575).', '阿波强令改宗法华宗（1575年）。'))])
else:
    rate(MIYO, [G_M1])
k_ = ph['kaga']
G_K1 = dict(econ=C_('Kaga\'s rice lands and temple towns.', '加贺稻田与寺内町。'),
            mil=C_('Overthrew the shugo; risings across the Hokuriku (1506, 1521).', '推翻守护；北陆诸国一揆（1506、1521年）。'),
            cult=C_('Rennyo\'s letters (ofumi) spread the sect.', '莲如《御文》传播宗门。'), tech=TECH,
            gov=B_('A province ruled by leagues of kokujin and followers without a lord.', '无领主而由国人与门徒之一揆治理之国。'),
            soc=B_('"A province held by the peasants": commoners in the leagues.', '“百姓所持之国”：平民参与一揆。'))
if KAGA_A:
    MD(k_[0], 1500, {'加賀': 1}, 'Estimate at 1500: Kaga.', '1500年之估计：加贺。', SRC_K)
MD(k_[-2], 1550, {'加賀': 1}, 'Estimate at 1550: Kaga (the Ishiyama temple town is negligible).', '1550年之估计：加贺（石山寺内町可略）。', SRC_K)
MD(k_[-1], 1572, {'加賀': 1}, 'Estimate at 1572: Kaga; Nagashima (to 1574) and Echizen (1574–1575) were held only briefly.',
   '1572年之估计：加贺；长岛（至1574年）与越前（1574—1575年）仅短期据有。', SRC_K)
G_K2 = dict(econ=C_('Kaga\'s rice lands; Ishiyama a rich temple town.', '加贺稻田；石山为富庶之寺内町。'),
            mil=C_('Wars with the Asakura (1555, 1564).', '与朝仓之战（1555、1564年）。'),
            cult=C_('Temple towns (jinaimachi) of the sect.', '宗门之寺内町。'), tech=TECH_G,
            gov=B_('The Hongan-ji governed a province from afar through its Gobō.', '本愿寺经御坊远治一国。'),
            soc=B_('Commoners in the leagues; the sect\'s town privileges.', '平民参与一揆；宗门寺内町之特权。'))
G_K3 = dict(econ=C_('Kaga and Ishiyama under siege.', '被围之加贺与石山。'),
            mil=B_('Held off Nobunaga ten years at Ishiyama, Nagashima and in Kaga.', '于石山、长岛、加贺抵御信长十年。'),
            cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
            gov=C_('Rule through Hongan-ji officials (bōkan).', '经本愿寺坊官统治。'),
            soc=B_('Followers of all ranks under arms for the sect.', '各阶层门徒为宗门执兵。'))
rate(KAGA, ([G_K1] if KAGA_A else []) + [G_K2, G_K3])
t_ = ph['date']
NAN = {'置賜': 1, '伊達': 1, '信夫': 1, '刈田': 1, '伊具亘理柴田名取': 1}
if DATE_B:
    MDD(t_[0], 1500, NAN, 'Estimate at 1500: Okitama in Dewa, Date, Shinobu and Katta with Igu, Watari, Shibata and Natori.',
        '1500年之估计：出羽置赐，伊达、信夫、刈田及伊具、亘理、柴田、名取。', SRC_D)
MDD(t_[-2], 1540, {**NAN, '宮城黒川': 0.5}, 'Estimate at 1540, before the Tenbun war: Okitama, Date, Shinobu, Katta, Igu, Watari, Shibata, Natori and '
    'part of Miyagi ("eight districts and more"); the Mogami, Ōsaki and Kasai as dependants are not counted.', '1540年天文之乱前之估计：置赐、伊达、信夫、刈田、伊具、'
    '亘理、柴田、名取及宫城之一部（“八郡余”）；从属之最上、大崎、葛西不计。', SRC_D)
MDD(t_[-1], 1589, {**NAN, '宮城黒川': 1, '会津': 1, '岩瀬安積': 1, '田村': 1, '安達': 1}, 'Estimate at 1589, after Suriagehara: the above with Miyagi and '
    'Kurokawa, Aizu, Iwase, Asaka, Tamura and Adachi.', '1589年摺上原后之估计：上述诸郡及宫城、黑川、会津、岩濑、安积、田村、安达。', SRC_D)
G_D1 = dict(econ=C_('Tax registers of the domain (1533–1538).', '领国征税台帐（1533—1538年）。'),
            mil=C_('Made the Mogami, Ōsaki and Kasai dependants.', '使最上、大崎、葛西从属。'),
            cult=C_('No lasting works.', '无传世之作。'), tech=TECH,
            gov=B_('The Jinkaishū (1536), a 171-article house law.', '《尘芥集》（1536年），171条分国法。'),
            soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))
G_D2 = dict(econ=C_('Okitama and the southern Mutsu basins.', '置赐与陆奥南部诸盆地。'),
            mil=B_('Masamune conquered the Sendō and Aizu (1585–1589).', '政宗取仙道与会津（1585—1589年）。'),
            cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
            gov=C_('Land grants re-registered (1553); the Ōshū tandai office.', '重整知行（1553年）；奥州探题之职。'),
            soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))
G_D0 = dict(econ=C_('Gold, horses and goods sent to Kyoto (1483).', '向京都献金、马与财物（1483年）。'),
            mil=C_('Wars with the Kokubun and Sagae.', '与国分、寒河江之战。'),
            cult=C_('Temples of the domain (Tōshō-ji).', '领内寺院（东昌寺）。'), tech=TECH,
            gov=C_('Rule through kin and retainers.', '借族人与家臣统治。'),
            soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))
rate(DATEP, ([G_D0] if DATE_B else []) + [G_D1, G_D2])
s_ = ph['satomi']
MD(s_[0], 1555, {'安房': 1, '上総': 0.6}, 'Estimate at 1555: Awa and the central and southern districts of Kazusa.', '1555年之估计：安房及上总中南部诸郡。', SRC_S)
MD(s_[1], 1570, {'安房': 1, '上総': 0.9, '下総': 0.1}, 'Estimate at 1570, at the height after Mifuneyama: Awa, most of Kazusa and part of southern '
   'Shimōsa.', '1570年三船山后极盛时之估计：安房、上总大部及下总南部之一部。', SRC_S)
rate(SATO, [dict(econ=C_('Awa and Kazusa; tolls on Edo Bay shipping.', '安房、上总；江户湾航运之关钱。'),
                 mil=C_('Lost at Kōnodai (1538) but took much of Kazusa.', '国府台之败（1538年），然取上总大部。'),
                 cult=C_('No lasting works.', '无传世之作。'), tech=TECH,
                 gov=C_('Rule through the Masaki and other kin lords.', '借正木氏等一门统治。'),
                 soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
            dict(econ=C_('Control of Edo Bay passage; licences to merchants.', '掌江户湾通行；发给商人许可。'),
                 mil=C_('Lost at Kōnodai (1564), won at Mifuneyama (1567); a fleet.', '国府台之败（1564年），三船山之胜（1567年）；有水军。'),
                 cult=C_('No lasting works.', '无传世之作。'), tech=TECH_G,
                 gov=C_('A succession war (1578–1580) and a purge of the Masaki.', '继承战（1578—1580年）与诛正木氏。'),
                 soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])

# ================================================================== 8. Muromachi re-measured under D3 b
if DATE_B:
    m = next(r for r in d.t['measures'] if r['scope_id'] == 'P00639-03')
    da, dp, dk = dom(1468, NAN)
    na, np_ = round(float(m['area_kkm2']) - da, 1), round(float(m['population_m']) - japan(1468) * dk / KOKU_TOT, 2)
    d.set_measure('P00639-03', area_kkm2=f'{na:g}', population_m=f'{np_:g}', source='cliopatria;farris2009;jawiki;gamo1594',
                  note_en=m['note_en'] + f' S125 D3 b: less the Date domain in 1468 ({da:g} thousand km², {japan(1468) * dk / KOKU_TOT:.2f} million) = '
                          f'{na:g} and {np_:g}.',
                  note_zh=m['note_zh'] + f'S125 D3 b：再减1468年伊达领（{da:g}千平方公里，{japan(1468) * dk / KOKU_TOT:.2f}百万），得{na:g}与{np_:g}。')

# ================================================================== 9. The deferred records retired; records (Kinai, Shikoku, the north)
for xid, why, whyz in (('X0244', 'Satomi added (S125)', '里见氏已增列（S125）'), ('X0245', 'Date added (S125)', '伊达氏已增列（S125）'),
                      ('X0255', 'Kaga ikki added with the Hongan-ji (S125)', '加贺一向一揆与本愿寺一并增列（S125）')):
    d.delete_exclusion(xid, reason=why, source=W)
    rid = next(r for r in d.t['retired_ids'] if r['id'] == xid)
    rid['reason_zh'] = whyz
FIL = 'filter'
def rec(name_en, name_zh, s, e, why_en, why_zh, outcome=FIL, rel=MURO, src=W + ';' + K['kinai']):
    X(name_en=name_en, name_zh=name_zh, start=s, end=e, outcome=outcome, related_polity_id=rel, source=src, reason_en=why_en, reason_zh=why_zh)

if not HOSO_B:
    rec('Hosokawa (Keichō house)', '细川京兆家', 1493, 1549, 'S125 D1 a: after the Meiō coup (1493) Hosokawa Masamoto, Takakuni and Harumoto ruled '
        'the shogunate itself, "the shogun becoming wholly the puppet of the Keichō house" (Sekai daihyakka "Hosokawa-shi", Imatani Akira); like '
        'the Kamakura shikken they are the shogunate\'s government, not a domain apart from it (no I1 separation), and are kanrei (regent) rows of '
        'the Muromachi shogunate.', 'S125 D1 a：明应政变（1493年）后细川政元、高国、晴元掌幕府本身，“将军全成京兆家之傀儡”（《世界大百科事典》“细川氏”，今谷明）；如镰仓执权，'
        '彼等为幕府之政府而非其外之领国（不符I1之分离），作为室町幕府之管领（摄政）行。', outcome='i1', src=W + ';' + K['hosokawa'])
rec('Chōsokabe', '长宗我部氏', 1560, 1585, 'Lords of Okō in Tosa; Motochika (head 1560) unified Tosa by driving out the Ichijō (1574–1575), then took '
    'Awa (1582), Sanuki and much of Iyo and "unified Shikoku" in 1585, the year he surrendered to Hideyoshi and kept Tosa (Sekai daihyakka '
    '"Chōsokabe-shi"; Mypedia). Beyond Tosa for about eight to ten years (from about 1576): under F3, as Shimazu (S124).',
    '土佐冈丰领主；元亲（1560年继家督）逐一条氏统一土佐（1574—1575年），后取阿波（1582年）、赞岐及伊予大部，1585年“统一四国”，同年降秀吉而保土佐（《世界大百科事典》'
    '“长宗我部氏”；Mypedia）。越出土佐约八至十年（约1576年起）：未达F3，与岛津同（S124）。', rel=AZUCHI)
rec('Tosa Ichijō', '土佐一条氏', 1468, 1574, 'A branch of the court Ichijō family settled at Nakamura in Tosa (1468); by its rank it arbitrated '
    'among the Tosa kokujin and took southern Takaoka district, raiding southern Iyo with the Ōtomo, until Chōsokabe Motochika drove Kanesada out '
    '(1574) (Sekai daihyakka "Tosa Ichijō-shi"). Part of one province: under F3.', '公家一条家之一支，1468年下居土佐中村；以家格调停土佐诸国人，取高冈郡南部，联大友侵南伊予，'
    '至1574年为长宗我部元亲所逐（《世界大百科事典》“土佐一条氏”）。仅领一国之一部：未达F3。')
rec('Hatakeyama (Kawachi)', '畠山氏（河内）', 1477, 1532, 'Hatakeyama Yoshinari, who began the Ōnin War in his feud with Masanaga, left Kyoto in 1477 '
    'and fought on in Kawachi, Yamato and southern Yamashiro until his death (1490); his line and Masanaga\'s divided Kawachi and Kii until their '
    'stewards (the Yusa and Kizawa) took power in the 1530s (Nipponica "Hatakeyama Yoshinari", Kawashima Shigehiro). A shugo house split in two, '
    'each holding part of one or two provinces: under F3.', '畠山义就与政长争家督而启应仁之乱，1477年离京，转战河内、大和、南山城至卒（1490年）；其后两系分据河内、纪伊，至1530年代'
    '实权归守护代游佐、木泽氏（Nipponica“畠山义就”，川岛茂裕）。分裂之守护家，各领一二国之一部：未达F3。')
rec('Matsunaga Hisahide', '松永久秀', 1565, 1577, 'Miyoshi Nagayoshi\'s secretary and commander, lord of Shigisan and Tamon (Nara) who conquered '
    'Yamato (1560); after Nagayoshi\'s death he joined in the murder of the shogun (1565), fought the Three Miyoshi, submitted to Nobunaga (1568) and '
    'died in revolt against him at Shigisan (1577) (Sekai daihyakka "Matsunaga Hisahide", Imatani Akira). One province, three years on his own: '
    'under F3.', '三好长庆之右笔与部将，信贵山、多闻山城主，1560年平大和；长庆卒后参与弑将军（1565年），与三人众交战，1568年降信长，1577年叛之而死于信贵山（《世界大百科事典》'
    '“松永久秀”，今谷明）。仅领一国，自立约三年：未达F3。', rel=MIYO)
rec('Tsutsui', '筒井氏', 1467, 1585, 'Kōfuku-ji warrior-monks (shuto) of Tsutsui in Yamato who held most of the province under Junshō in the 1540s, '
    'lost it to Matsunaga (1559) and regained it as Nobunaga\'s men (1576) (Sekai daihyakka and Nipponica "Tsutsui-shi"). Part of one province, '
    'under the Kōfuku-ji: under F3.', '大和筒井之兴福寺众徒，1540年代顺昭时据大和大部，1559年为松永所夺，1576年作为信长之臣复得之（《世界大百科事典》与Nipponica“筒井氏”）。'
    '仅领一国之一部，属兴福寺：未达F3。')
rec('Hatano', '波多野氏', 1526, 1579, 'Hosokawa deputies in Taki district of Tanba (Yakami Castle) who broke with Takakuni (1526) and stood on their own '
    'from the 1550s, resisting Akechi Mitsuhide until Hideharu surrendered and was executed (1579) (Sekai daihyakka "Hatano-shi", Imatani Akira). '
    'Part of one province: under F3.', '丹波多纪郡细川氏之郡代（八上城），1526年叛高国，1550年代起自立，抗明智光秀至秀治降而被杀（1579年）（《世界大百科事典》“波多野氏”，今谷明）。'
    '仅领一国之一部：未达F3。')
rec('Bessho', '别所氏', 1500, 1580, 'An Akamatsu branch at Miki Castle that held eastern Harima from about 1500 and was destroyed by Hideyoshi\'s siege of '
    'Miki (1578–1580) (Sekai daihyakka on Bessho Nagaharu). Part of one province: under F3.', '赤松氏支族，据三木城，约1500年起领东播磨，1578—1580年秀吉围三木而灭'
    '（《世界大百科事典》“别所长治”）。仅领一国之一部：未达F3。')
rec('Kii leagues (Saika and Negoro)', '纪伊惣国一揆（杂贺、根来）', 1530, 1585, 'The provincial league of Kii in the 1530s joined the Yukawa, the '
    'Negoro-ji, Kokawa-dera and Kōya-san under the Hatakeyama shugo; its Saika followers fought for the Ishiyama Hongan-ji and the league was '
    'broken by Nobunaga (1577) and Hideyoshi (Ōta Castle, 1585) (Mypedia "Saika ikki"). A league within one province, its Saika men allied to the '
    'Hongan-ji: under F3.', '1530年代纪伊惣国一揆联合汤河氏与根来寺、粉河寺、高野山，奉守护畠山氏；其杂贺门徒为石山本愿寺而战，一揆先后为信长（1577年）、秀吉（太田城，1585年）'
    '所破（Mypedia“杂贺一揆”）。一国之内之一揆，其杂贺众为本愿寺之盟友：未达F3。', rel=KAGA)
rec('Yamashiro ikki', '山城国一揆', 1485, 1493, 'The kokujin of three southern districts of Yamashiro forced the two Hatakeyama armies out (1485) and '
    'governed the districts through thirty-six members for eight years (Sekai daihyakka "Yamashiro no kuni ikki"). Part of one province for eight '
    'years: under F3.', '南山城三郡国人逼两畠山军撤出（1485年），以三十六人众治理三郡八年（《世界大百科事典》“山城国一揆”）。领一国之一部八年：未达F3。')
rec('Ōsaki', '大崎氏', 1467, 1590, 'The Shiba branch that held the office of Ōshū tandai and the five Ōsaki districts of Mutsu, leading the Ōshū '
    'warriors until the mid-15th century, then in the Date\'s shadow (a Date heir adopted about 1536), attacked by Masamune (1588) and dispossessed '
    'by Hideyoshi for missing Odawara (1590) (Sekai daihyakka "Ōsaki-shi", Ōishi Naomasa; Nipponica). Five districts of one province: under F3.',
    '斯波氏支族，任奥州探题，领陆奥大崎五郡，15世纪中叶前统率奥州武士，后居伊达之下（约1536年入嗣伊达之子），1588年遭政宗攻击，1590年因未赴小田原为秀吉改易（《世界大百科事典》'
    '“大崎氏”，大石直正；Nipponica）。仅领一国之五郡：未达F3。', rel=DATEP)
rec('Kasai', '葛西氏', 1467, 1590, 'Lords of the Kitakami valley districts (Iwai, Isawa, Esashi, Oshika, Motoyoshi and others) with strong '
    'semi-independent branches, taking heirs from the Date twice, dispossessed by Hideyoshi for missing Odawara (1590) (Sekai daihyakka "Kasai-shi", '
    'Endō Iwao). Part of one province: under F3.', '北上川流域诸郡（磐井、胆泽、江刺、牡鹿、本吉等）领主，诸支族独立性强，两度自伊达迎立家督，1590年因未赴小田原为秀吉改易'
    '（《世界大百科事典》“葛西氏”，远藤岩）。仅领一国之一部：未达F3。', rel=DATEP)
rec('Andō (Akita)', '安东氏（秋田）', 1467, 1590, 'The Andō of the northern Ōu, driven from Tosaminato by the Nanbu (1432), returned to Hiyama in Dewa and '
    'became the sengoku daimyō Akita, holding the Akita and Hiyama coast (Sekai daihyakka "Andō-shi", Iruma Nobuo). Part of one province: under F3.',
    '北奥羽之安东氏，1432年为南部氏逐出十三凑，回据出羽桧山，后为战国大名秋田氏，领秋田、桧山沿岸（《世界大百科事典》“安东氏”，入间田宣夫）。仅领一国之一部：未达F3。')

d.save()
