"""S123 — S3-G01-G6a: East Asia gap-filling, the Sengoku daimyō, part 1 (the count, the F3 filter, the eastern houses).
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S123-G01-G6a.md. Template: changes/S122_G01_G5e.py.

Xuhui (2026-11-11): G6 split east/west. G6a = the I6 count of the Sengoku domains, the filter question (D1) and the eastern and central
screen; the western houses (Ōuchi, Amago, Mōri, Ōtomo, Miyoshi, the Hongan-ji and Kaga, with Date and Satomi deferred here) follow in G6b.
Rules applied: I6 F1–F3 (v1.33), I5 V1–V3, I1, the S86 D7 a decision (the daimyō are tested under I6 F3 with V1–V3, like the HRE members).

The count (I6 F1): Nipponica, "Sengoku daimyō" (Murata Shūzō): counting the rulers who issued their own deeds and kept their own legal
sphere gives "well over 100"; the shogunate's register of 1563 (Eiroku 6 shoyakunin-zuke) lists 52 "daimyō in the provinces"; about thirty
houses built domain-wide orders. jawiki "戦国大名" lists about 150 houses. The threshold of about 30 at once is passed, so a filter applies.

Switches (recommendation first):
  D1 'a' F3 alone (S86 D7 a; no rank or canonical list ranks the houses) | 'b' F2(b): the houses Nipponica names as representative
     (Imagawa, Takeda, Hatakeyama of Noto, Rokkaku, Ōuchi, Ōtomo, Shimazu, Nagao–Uesugi, Asakura, Uragami, Miyoshi, Amago, Matsudaira,
     Oda, Asai, Ukita, Mōri, Chōsokabe, Later Hōjō, Saitō) plus F3: the eastern houses on that list that fail F3 become 'defer' (tested in a
     later batch) instead of 'filter'.
  D2 'a' F3 is a gate: a house that passes F3 for at least about 25 years is counted from its de facto independence (I1) to its end, as
     Guiyi (S111) | 'b' only the years in which it passes F3 are counted (as the HRE electorates from their dignity, v1.18 nominal start).
  D3 'a' the Yamanouchi and Ōgigayatsu Uesugi added from 1455 | 'b' both recorded i1 (the shogunate's Kantō deputies; the kanrei office was
     filled by the shogunate until 1510).
  D4 'a' the Nagao–Uesugi of Echigo added (F3 1560–1586, about 26 years) | 'b' recorded 'filter' (borderline F3).

Run from the repo root:  python changes/S123_G01_G6a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S123_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S123')
DATE = '2026-11-11'
EA = 'reg.east_asia'
MURO, AZUCHI = 'P00639', 'P00807'
E_ODAWARA, E_NAGASHINO = 'E00663', 'E00661'
GATE = SW['D2'] == 'a'

# ------------------------------------------------------------------ sources
d.add_source('jawiki', 'Japanese Wikipedia', 'https://ja.wikipedia.org/', DATE, 'Read through the MediaWiki API in the built-in browser')
KBN = 'Read on Kotobank (kotobank.jp) in the built-in browser on 2026-11-11'
KB = {
    'sengoku': ('kb_sengokudaimyo', 'Nihon Daihyakka Zensho (Nipponica), Shōgakukan, "Sengoku daimyō" (戦国大名), Murata Shūzō; with Seisenban Nihon '
                'kokugo daijiten', 'https://kotobank.jp/word/戦国大名-88236',
                'The count: rulers who issued their own deeds and kept their own legal sphere "well over 100"; the shogunate\'s register of 1563 '
                '(Eiroku 6 shoyakunin-zuke) lists 52 "daimyō in the provinces"; about thirty houses built domain-wide orders; four origins with '
                'named examples (former shugo: Imagawa, Takeda, Hatakeyama of Noto, Rokkaku, Ōuchi, Ōtomo, Shimazu; shugo deputies: Nagao (Uesugi), '
                'Asakura, Uragami, Miyoshi, Amago; kokujin: Matsudaira (Tokugawa), Oda, Asai, Ukita, Mōri, Chōsokabe; newcomers: Hōjō of Sagami, '
                'Saitō of Mino)'),
    'koga': ('kb_kogakubo', 'Kaitei shinban Sekai daihyakka jiten, Heibonsha, "Koga kubō" (古河公方), Satō Hironobu; Nipponica, Koyō Hiroshi; Yamakawa '
             'Nihonshi shōjiten', 'https://kotobank.jp/word/古河公方-63532',
             'Shigeuji killed the kanrei Uesugi Noritada (1454), was pursued by the shogunate and moved to Koga (1455); supported by the lords of '
             'Shimōsa, Shimotsuke and Hitachi against the Horigoe kubō and the Uesugi; the Kyōtoku war lasted until the reconciliation of 1482 '
             '(Toshi wayo); five kubō Shigeuji, Masauji, Takamoto, Haruuji, Yoshiuji; under Yoshiuji wholly under the Later Hōjō; extinct 1583'),
    'hojo': ('kb_gohojo', 'Kaitei shinban Sekai daihyakka jiten, Heibonsha, "Go-Hōjō-shi" (後北条氏)', 'https://kotobank.jp/word/後北条氏',
             'Izu taken 1491 (Nipponica, Horigoe kubō: 1491, or 1493); Odawara 1495; Sagami conquered 1516; Ujitsuna head c. 1518; Edo 1524; Kawagoe '
             '1537; Ujiyasu 1541, surveys 1542–1543, tax reform 1550, Norimasa driven to Echigo 1552, register of fiefs 1559, Ujimasa from late '
             '1559; Kenshin (1561) and Shingen (1569) repelled; Ujinao 1580; destroyed at Odawara 1590'),
    'imagawa': ('kb_imagawa', 'Nipponica, "Imagawa-shi" (今川氏), Kubota Masaki; Kaitei shinban Sekai daihyakka jiten, Saeki Kōji; Yamakawa',
                'https://kotobank.jp/word/今川氏',
                'The change from shugo to sengoku daimyō under Ujichika, who added Tōtōmi (shugo 1508) and issued the Imagawa kana mokuroku (1526); '
                'Yoshimoto (1536) ruled Suruga, Tōtōmi and Mikawa and added to the code (1553); killed at Okehazama (1560); destroyed by the '
                'Tokugawa (1569), its provinces taken by the Hōjō, Takeda and Tokugawa'),
    'takeda': ('kb_takeda', 'Nipponica and Kaitei shinban Sekai daihyakka jiten, "Takeda-shi" (武田氏), Shibatsuji Shunroku; Yamakawa',
               'https://kotobank.jp/word/武田氏',
               'Nobutora head 1507, seat moved from Isawa to Tsutsujigasaki in Kōfu 1519, Kai largely unified by about 1532; expelled by Harunobu '
               '(Shingen) 1541; at Shingen\'s death (1573) Kai, Shinano, Suruga, western Kōzuke and parts of Hida, Tōtōmi, Mikawa and Mino; '
               'Nagashino 1575; destroyed by Oda Nobunaga in about a month in 1582'),
    'uesugi': ('kb_uesugi', 'Kaitei shinban Sekai daihyakka jiten, Nipponica and Yamakawa Nihonshi shōjiten, "Uesugi-shi" (上杉氏), "Yamanouchi '
               'Uesugi-shi", "Ōgigayatsu Uesugi-shi"', 'https://kotobank.jp/word/上杉氏',
               'The Uesugi held the Kantō kanrei office and the shugo of Musashi, Izu and Kōzuke and organised their kokujin; the Yamanouchi and '
               'Ōgigayatsu houses fought from the Chōkyō war; the Hōjō eroded their base; at Kawagoe (1546) Tomosada fell and the Ōgigayatsu ended; '
               'Norimasa fled to Echigo (1552) and gave the kanrei office and the name to Nagao Kagetora (1561); Kenshin ruled from Kasugayama '
               'and campaigned in the Kantō and Shinano; Kagekatsu served Hideyoshi'),
    'clans': ('kb_clans', 'Nipponica clan entries read on Kotobank: Satake (Ichimura Takao), Ashina (Ōishi Naomasa), Mogami (Honda Keion), Satomi '
              '(Itō Yoshiyuki), Utsunomiya, Yūki, Chiba (Fukuda Toyohiko), Horigoe kubō (Nagatsuka Takashi), Asakura (Suitō Makoto), Asai (Owada '
              'Tetsuo), Rokkaku, Kitabatake (Atsuta Isao), Toki (Taniguchi Kengo), Nanbu (Endō Iwao), Date (Kobayashi Seiji), Matsudaira, Oda (Ike '
              'Susumu); Sekai daihyakka (old edition) on Oyumi kubō', 'https://kotobank.jp/', 'Origins, home provinces and ends of the eastern and '
              'central houses screened in G6a'),
}
for k, (sid, cit, url, what) in KB.items():
    d.add_source(sid, cit, url, DATE, KBN + ': ' + what)
K = {k: v[0] for k, v in KB.items()}
W = 'enwiki;jawiki'


# ------------------------------------------------------------------ vocabulary
def place(pid, en, zh, men, mzh, nen, nzh, req, src=W):
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='JPN', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)


d.add_term('titles', source=W, id='title.daimyo', en='Daimyō', zh='大名', gender='n',
           note_en='Lord of a Japanese domain; in the Sengoku period a regional ruler who governed on his own, whatever shugo or court title he held',
           note_zh='日本领国之主；战国时代自主治理一方之地域统治者，不论其所带守护或朝廷官职')
d.add_term('titles', source=W, id='title.kanto_kubo', en='Kantō kubō', zh='关东公方', gender='m',
           note_en='Head of the Ashikaga branch government of the Kantō (Kamakura, from 1455 Koga)', note_zh='足利氏关东分支政权之首（镰仓，1455年起古河）')
if SW['D3'] == 'a':
    d.add_term('titles', source=W, id='title.kanto_kanrei', en='Kantō kanrei', zh='关东管领', gender='m',
               note_en='Deputy of the Kantō kubō, held by the Yamanouchi Uesugi; hereditary in that house from 1510',
               note_zh='关东公方之辅佐，由山内上杉氏世袭；1510年后为家职')

# ------------------------------------------------------------------ helpers (as S122)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': 'A', 'present_day_codes': 'JPN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, span, en, zh, s, e, title='title.daimyo', role='monarch', alt_en='', alt_zh='', nen='', nzh='', src=W, cert=''):
    """Ruler row clipped to the span (D2 b cuts some reigns); skipped if outside it."""
    s, e = max(int(s), span[0]), min(int(e), span[1])
    if s >= e and not (s == e == span[0]):
        return None
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), certainty=cert,
                       alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, att, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, p, py, nen, nzh, src, acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method='estimate', area_source=src, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method='estimate', population_source=src,
                  population_certainty=pcert, note_en=nen.strip(), note_zh=nzh.strip(), source=src)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    if not links:   # e.g. D2 b with D3 b: no polity of this batch is concerned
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
def jp_attrs(pid, s, e, src, rel_note=('', '')):
    attr(pid, 'ethnic_group', 'eth.yamato', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.japanese', 'official', s, e, src=W, nen='Letters and deeds in Japanese', nzh='文书、判物用日语')
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, primary='false', src=W, nen='Formal documents, house codes and temple '
         'records in Literary Chinese (kanbun)', nzh='正式文书、家法与寺社记录用汉文')
    attr(pid, 'religion', 'rel.shinbutsu_shugo', 'official', s, e, src=W, nen=rel_note[0] or 'Kami cults and Buddhism together, as in Muromachi Japan',
         nzh=rel_note[1] or '神佛习合，与室町日本同')
    attr(pid, 'government_type', 'gov.mon.feudal', '', s, e, src=src, nen='A hereditary lord ruling through vassals holding fiefs for military '
         'service, with his own laws and courts', nzh='世袭领主以负军役之受封家臣统治，自有法令与裁判')
NOM = ' (Nominal suzerainty of the Muromachi shogunate does not disqualify: I1; shugo appointments and court titles were investiture, I5 V1.)'
NOMZ = '（室町幕府之名义宗主权不影响：I1；守护任命与朝廷官位属册封，I5 V1。）'
F3_EN = {True: 'I6 F3 used as a gate (S123 D2 a): the house is counted from its de facto independence, as Guiyi (S111). ',
         False: 'I6 F3 period only (S123 D2 b): the house is counted from the year it ruled beyond its home province; the earlier years are the '
                'nominal start (v1.18). '}[GATE]
F3_ZH = {True: 'I6 F3作为门槛（S123 D2 a）：自其事实独立起计，同归义军（S111）。',
         False: '仅计I6 F3期间（S123 D2 b）：自其统治越出本国之年起计，此前为名义起始（v1.18）。'}[GATE]
POP_EN = (' Population: estimate at about {d} people per km², from Japan\'s total (about 10 million c. 1450 and 15–17 million c. 1600, Farris, '
          'as cited by enwiki "Sengoku period") shared by area; no count survives and Cliopatria has no shape for the domain.')
POP_ZH = '人口：按每平方公里约{d}人估计，以日本总人口（约1450年1000万，约1600年1500—1700万，Farris，英文维基“战国时代”引）按面积分摊；无户口可考，Cliopatria无此领国之图形。'


# ================================================================== 0. Spans under D2
SP = {  # key: (gate span, F3-only span)
    'koga': ((1455, 1552), (1455, 1552)),
    'yamanouchi': ((1455, 1552), (1455, 1552)),
    'ogigayatsu': ((1455, 1546), (1455, 1516)),
    'hojo': ((1493, 1590), (1495, 1590)),
    'imagawa': ((1487, 1569), (1508, 1569)),
    'takeda': ((1507, 1582), (1542, 1582)),
    'echigo': ((1507, 1586), (1560, 1586)),
}
S = {k: v[0] if GATE else v[1] for k, v in SP.items()}
UES = SW['D3'] == 'a'
ECH = SW['D4'] == 'a'

# ================================================================== 1. Koga kubō, 1455–1552
SRC_K = W + ';' + K['koga']
place('place.koga', 'Koga', '古河', 'Koga, Ibaraki', '古河市', 'Koga in Shimōsa, seat of the Kantō kubō from 1455 (the "eastern capital" of the '
      'Haedong chegukki, 1471).', '下总古河，1455年起关东公方之驻地（《海东诸国纪》1471年称“东都”）。', 'Koga, Ibaraki', src=SRC_K)
s, e = S['koga']
KOGA = newp('koga', fields={'name_en': 'Koga kubō', 'name_zh': '古河公方', 'founder_en': 'Ashikaga Shigeuji', 'founder_zh': '足利成氏', 'enwiki': ''},
    spans=[{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_K,
            'note_en': 'From 1455: the Kantō kubō Ashikaga Shigeuji had the kanrei Uesugi Noritada killed (January 1455), was declared a rebel by the '
                       'shogunate, lost Kamakura to Imagawa Noritada and made Koga in Shimōsa his seat; he kept the Kyōtoku era when Kyoto changed it '
                       '(hence "Kyōtoku war"). Backed by the lords of Shimōsa, Shimotsuke, Hitachi, Kazusa and Awa (Yūki, Oyama, Utsunomiya, Chiba, '
                       'Satake, Oda), he held the east and north of the Kantō for thirty years against the Horigoe kubō and the Uesugi (Sekai '
                       'daihyakka, Nipponica on Kotobank). The reconciliation with Kyoto (Toshi wayo, 1482–1483) recognised him without a return to '
                       'Kamakura; his heirs Masauji, Takamoto and Haruuji kept the apex of the Kantō order through the Eishō dispute and the rival '
                       'Oyumi kubō (1517–1538). I6 F3: the kubō held the Kantō lords as dependants for well over 25 years. Nominal start: 1449 '
                       '(Shigeuji restored as Kamakura kubō). Ends 1552: after the defeat at Kawagoe (1546) Haruuji was forced to abdicate for '
                       'Yoshiuji, a nephew of Hōjō Ujiyasu, who ruled "under the Hōjō\'s protection" from Kasai (jawiki "古河公方"); an overlord '
                       'installing the head fails I5 V1. Nominal end: 1583 (Yoshiuji died without a son). Evidence tier A (I4 v1.24): first '
                       'contemporary record 1455 (Shigeuji\'s letters).',
            'note_zh': '1455年起：关东公方足利成氏谋杀关东管领上杉宪忠（1455年1月），被幕府定为叛逆，镰仓为今川范忠所陷，遂以下总古河为驻地；京都改元后仍用享德年号'
                       '（故称“享德之乱”）。得下总、下野、常陆、上总、安房诸豪族（结城、小山、宇都宫、千叶、佐竹、小田）拥戴，与堀越公方及上杉氏相抗三十年，据关东东北部'
                       '（《世界大百科事典》、Nipponica，Kotobank）。都鄙和睦（1482—1483年）承认其地位而未返镰仓；其后政氏、高基、晴氏历永正之乱与小弓公方之对立（1517—1538年），'
                       '仍居关东秩序之顶。I6 F3：公方以关东诸豪族为从属远逾25年。名义起始：1449年（成氏复任镰仓公方）。1552年而止：河越之战（1546年）败后，晴氏被迫让位于'
                       '北条氏康之甥义氏，义氏“在后北条氏庇护下”自葛西行事（日文维基“古河公方”）；宗主拥立其主，不符I5 V1。名义终止：1583年（义氏无子而卒）。'
                       '证据等级A（I4 v1.24）：最早同时代记载为1455年（成氏文书）。'}],
    phases=[P(1455, 1483, 'Kyōtoku war', '享德之乱时期',
              'From the move to Koga (1455): the war with the shogunate, the Horigoe kubō and the Uesugi, fought along the Tone river, until the '
              'Reconciliation of Kyoto and the Kantō (1483).', '自移驻古河（1455年）起：与幕府、堀越公方及上杉氏沿利根川相争，至都鄙和睦（1483年）止。'),
            P(1483, 1552, 'From the Kyoto reconciliation', '都鄙和睦以后',
              'From the Reconciliation of Kyoto and the Kantō (1483): the Chōkyō war of the Uesugi houses, the Eishō dispute of the kubō house, the '
              'Oyumi kubō and the rise of the Hōjō, to Haruuji\'s abdication (1552).',
              '自都鄙和睦（1483年）起：两上杉之长享之乱，公方家永正之乱，小弓公方及后北条氏之兴，至晴氏让位（1552年）止。')],
    src=SRC_K, reason='Koga kubō 1455–1552, Sengoku domains (G6a; I6 F3)')
SPK = (s, e)
add(KOGA, SPK, 'Ashikaga Shigeuji', '足利成氏', 1455, 1489, title='title.kanto_kubo', src=SRC_K,
    nen='Kamakura kubō from 1449, at Koga from 1455; handed the house to Masauji in 1489 and died in 1497', nzh='1449年任镰仓公方，1455年起驻古河；1489年传位政氏，1497年卒')
add(KOGA, SPK, 'Ashikaga Masauji', '足利政氏', 1489, 1512, title='title.kanto_kubo', src=SRC_K, nen='Lost Koga to his son Takamoto in the Eishō dispute '
    '(1512)', nzh='永正之乱中古河为其子高基所夺（1512年）')
add(KOGA, SPK, 'Ashikaga Takamoto', '足利高基', 1512, 1535, title='title.kanto_kubo', src=SRC_K, nen='Faced his brother Yoshiaki as the Oyumi kubō '
    '(1517–1538); died 1535', nzh='其弟义明称小弓公方与之对立（1517—1538年）；1535年卒')
add(KOGA, SPK, 'Ashikaga Haruuji', '足利晴氏', 1535, 1552, title='title.kanto_kubo', src=SRC_K, nen='Established as kubō after the Kyōroku disturbance '
    '(1531) and in office from his father\'s death (1535); forced to abdicate (1552)', nzh='享禄之乱（1531年）后确立公方地位，父卒（1535年）后在职；1552年被迫让位')
jp_attrs(KOGA, s, e, SRC_K)
attr(KOGA, 'capital', 'place.koga', 'seat', s, e, src=SRC_K, nen='Koga (the kubō moved to Sekiyado and Utsunomiya at times in the Eishō dispute)',
     nzh='古河（永正之乱中公方一度移驻关宿、宇都宫）')
d.add_relation(KOGA, MURO, 'split_from', start=1455, certainty='certain', source=SRC_K, note_en='Declared a rebel by the shogunate after the murder of '
               'the kanrei (1455)', note_zh='谋杀管领后被幕府定为叛逆（1455年）')
d.add_relation(KOGA, MURO, 'vassal_of', start=1483, end=e, certainty='certain', source=SRC_K, note_en='Nominal: recognised by the shogunate in the '
               'Toshi wayo (1483)', note_zh='名义上：都鄙和睦（1483年）得幕府承认')

# ================================================================== 2–3. Yamanouchi and Ōgigayatsu Uesugi, 1455– (D3)
SRC_U = W + ';' + K['uesugi']
YAMA = OGI = None
if UES:
    place('place.ikkoko', 'Ikkoko', '五十子', 'Honjō, Saitama', '本庄市', 'The Uesugi field headquarters at Ikkoko in northern Musashi (1457–1477), '
          'the front against the Koga kubō; the point is that of Honjō.', '上杉氏于武藏北部五十子之阵所（1457—1477年），对古河公方之前线；坐标取今本庄市。',
          '~Honjō, Saitama', src=SRC_U)
    place('place.hirai', 'Hirai', '平井', 'Fujioka, Gunma', '藤冈市', 'Hirai Castle in Kōzuke, seat of the Yamanouchi Uesugi until 1552; the point is '
          'that of Fujioka.', '上野平井城，山内上杉氏之驻地，至1552年；坐标取今藤冈市。', '~Fujioka, Gunma', src=SRC_U)
    place('place.kawagoe', 'Kawagoe', '河越', 'Kawagoe, Saitama', '川越市', 'Kawagoe Castle in Musashi, built for the Ōgigayatsu Uesugi by Ōta '
          'Dōshin and Dōkan (1457) and their seat until 1537.', '武藏河越城，太田道真、道灌为扇谷上杉氏所筑（1457年），至1537年为其驻地。', 'Kawagoe, Saitama', src=SRC_U)
    if GATE:
        place('place.musashi_matsuyama', 'Matsuyama', '松山', 'Yoshimi, Saitama', '吉见町', 'Matsuyama Castle in Musashi, the last Ōgigayatsu seat '
              '(1537–1546); the point is that of Yoshimi.', '武藏松山城，扇谷上杉氏最后之驻地（1537—1546年）；坐标取今吉见町。', '~Yoshimi, Saitama', src=SRC_U)
    # ---- Yamanouchi
    s, e = S['yamanouchi']
    YAMA = newp('yamanouchi', fields={'name_en': 'Uesugi', 'name_zh': '上杉氏', 'qualifier_en': 'Yamanouchi', 'qualifier_zh': '山内',
                                      'founder_en': 'Uesugi Fusaaki', 'founder_zh': '上杉房显', 'enwiki': ''},
        spans=[{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_U,
                'note_en': 'From 1455 (S123 D3 a): when the Kantō kubō killed the kanrei Uesugi Noritada, his brother Fusaaki succeeded as kanrei and '
                           'head of the Yamanouchi Uesugi, shugo of Kōzuke, Musashi and Izu, and with the Ōgigayatsu house fought the Koga kubō from '
                           'the Ikkoko camp for thirty years. The kanrei office was filled by the shogunate until Akisada\'s death (1510) and then '
                           'passed as a house office without appointment (jawiki "関東管領"); succession stayed in the house (V1) and the Uesugi made '
                           'their own wars and peace: the Chōkyō war with the Ōgigayatsu (1487–1505), the Eishō disputes, the alliance with the '
                           'Ōgigayatsu and the Koga kubō against the Hōjō (Sekai daihyakka "Uesugi-shi"). I6 F3: shugo of several provinces with the '
                           'kokujin of Kōzuke and Musashi as vassals for about a century.' + NOM + ' Nominal start: 1363 (Uesugi Noriaki kanrei). '
                           'Ends 1552: after the defeat at Kawagoe (1546) Norimasa lost Kōzuke to the Hōjō and fled to Nagao Kagetora in Echigo '
                           '(Yamakawa: "Norimasa fled to Echigo in 1552"); he gave the name and office to Kagetora (Uesugi Kenshin) in 1561. Labelled '
                           '"Uesugi (Yamanouchi)" after the house. Evidence tier A (I4 v1.24): contemporary records throughout.',
                'note_zh': '1455年起（S123 D3 a）：关东公方杀管领上杉宪忠后，其弟房显继任管领及山内上杉家督，兼上野、武藏、伊豆守护，与扇谷上杉氏自五十子阵与古河公方相持三十年。'
                           '管领一职至显定卒（1510年）由幕府任命，此后为家职，不再经任命（日文维基“関東管領”）；家督由本家继承（V1），自行战和：与扇谷之长享之乱（1487—1505年），'
                           '永正诸乱，与扇谷及古河公方联合抗北条（《世界大百科事典》“上杉氏”）。I6 F3：兼数国守护，以上野、武藏国人为家臣约一个世纪。' + NOMZ +
                           '名义起始：1363年（上杉宪显任管领）。1552年而止：河越之战（1546年）败后，宪政失上野于北条，投越后长尾景虎（山川：“宪政1552年逃往越后”）；1561年以名迹与'
                           '职位让于景虎（上杉谦信）。标作“上杉氏（山内）”，取家名。证据等级A（I4 v1.24）：全期有同时代记载。'}],
        phases=[P(1455, 1483, 'Kyōtoku war', '享德之乱时期', 'From Fusaaki\'s succession (1455): the war with the Koga kubō from the Ikkoko camp, '
                  'Nagao Kageharu\'s revolt (1476–1480) and the Reconciliation of Kyoto and the Kantō (1483).',
                  '自房显继任（1455年）起：自五十子阵与古河公方之战，长尾景春之乱（1476—1480年），至都鄙和睦（1483年）。'),
                P(1483, 1552, 'From the Kyoto reconciliation', '都鄙和睦以后', 'From the Reconciliation of Kyoto and the Kantō (1483): the Chōkyō war '
                  'with the Ōgigayatsu, the Eishō disputes after Akisada\'s death in Echigo (1510), the loss of Musashi to the Hōjō and the defeat at '
                  'Kawagoe (1546), to Norimasa\'s flight (1552).', '自都鄙和睦（1483年）起：与扇谷之长享之乱，显定战死越后（1510年）后之永正诸乱，武藏为北条所夺，河越之败（1546年），'
                  '至宪政出奔（1552年）止。')],
        src=SRC_U, reason='Uesugi (Yamanouchi) 1455–1552, Sengoku domains (G6a; I6 F3; S123 D3 a)')
    SPY = (s, e)
    add(YAMA, SPY, 'Uesugi Fusaaki', '上杉房显', 1455, 1466, title='title.kanto_kanrei', src=SRC_U, nen='Kanrei after his brother\'s murder; died at the '
        'Ikkoko camp (1466)', nzh='兄遇害后任管领；1466年卒于五十子阵')
    add(YAMA, SPY, 'Uesugi Akisada', '上杉显定', 1466, 1510, title='title.kanto_kanrei', src=SRC_U, nen='Son of the Echigo shugo Uesugi Fusasada; kanrei '
        'for over forty years; killed in Echigo by Nagao Tamekage\'s forces (1510)', nzh='越后守护上杉房定之子；任管领四十余年；1510年于越后为长尾为景军所杀')
    add(YAMA, SPY, 'Uesugi Akizane', '上杉显实', 1510, 1512, title='title.kanto_kanrei', src=SRC_U, cert='disputed', nen='Son of the Koga kubō Shigeuji, '
        'adopted by Akisada; lost Hachigata to Norifusa (1512)', nzh='古河公方成氏之子，显定养子；1512年钵形城为宪房所夺')
    add(YAMA, SPY, 'Uesugi Norifusa', '上杉宪房', 1512, 1525, title='title.kanto_kanrei', src=SRC_U, nen='Also adopted by Akisada; won the succession '
        'dispute (1512); died 1525', nzh='亦为显定养子；1512年胜于家督之争；1525年卒')
    add(YAMA, SPY, 'Uesugi Norihiro', '上杉宪宽', 1525, 1531, title='title.kanto_kanrei', src=SRC_U, nen='Son of the Koga kubō Takamoto; displaced by '
        'Norimasa in the Kyōroku disturbance (1531)', nzh='古河公方高基之子；享禄之乱（1531年）中为宪政所代')
    add(YAMA, SPY, 'Uesugi Norimasa', '上杉宪政', 1531, 1552, title='title.kanto_kanrei', src=SRC_U, nen='Fled to Echigo (1552); gave the name and the '
        'kanrei office to Nagao Kagetora (1561)', nzh='1552年出奔越后；1561年以名迹及管领职让于长尾景虎')
    jp_attrs(YAMA, s, e, SRC_U)
    attr(YAMA, 'capital', 'place.ikkoko', 'seat', 1457, 1477, src=SRC_U, nen='The Ikkoko camp, the field seat of the Uesugi in the Kyōtoku war',
         nzh='五十子阵，享德之乱中上杉氏之阵所')
    attr(YAMA, 'capital', 'place.hirai', 'seat', 1477, 1552, primary='false', src=SRC_U, cert='probable', nen='Hirai Castle in Kōzuke (with the shugo '
         'seat at Itahana and Hachigata Castle at times)', nzh='上野平井城（亦曾以板鼻守护所、钵形城为据点）')
    d.add_relation(YAMA, MURO, 'vassal_of', start=s, end=e, certainty='certain', source=SRC_U, note_en='Nominal: the kanrei office filled by the '
                   'shogunate until 1510', note_zh='名义上：管领职至1510年由幕府任命')
    # ---- Ōgigayatsu
    s, e = S['ogigayatsu']
    END_O_EN = ('Ends 1546: Tomosada fell in the night battle at Kawagoe against Hōjō Ujiyasu and the house ended (Yamakawa "Ōgigayatsu Uesugi-shi"); '
                'Uesugi Norikatsu, set up at Matsuyama by Kenshin (1561), surrendered in 1563. ') if GATE else (
                'Ends 1516 (S123 D2 b): with the fall of the Miura at Arai (1516) Sagami was lost to the Hōjō and the house ruled only a part of Musashi '
                'thereafter. Nominal end: 1546 (Tomosada fell at Kawagoe). ')
    END_O_ZH = ('1546年而止：朝定于河越夜战败死于北条氏康，扇谷家亡（山川“扇谷上杉氏”）；谦信1561年所立松山城主上杉宪胜于1563年降北条。' if GATE else
                '1516年而止（S123 D2 b）：三浦氏于新井城败亡（1516年），相模尽入北条，此后仅领武藏一部。名义终止：1546年（朝定败死河越）。')
    OGI = newp('ogigayatsu', fields={'name_en': 'Uesugi', 'name_zh': '上杉氏', 'qualifier_en': 'Ōgigayatsu', 'qualifier_zh': '扇谷',
                                     'founder_en': 'Uesugi Mochitomo', 'founder_zh': '上杉持朝', 'enwiki': ''},
        spans=[{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_U,
                'note_en': 'From 1455 (S123 D3 a): Uesugi Mochitomo, shugo of Sagami, took the headship again when his son Akifusa fell at '
                           'Bubaigawara (1455) and, with his steward Ōta Dōshin, built Kawagoe, Edo and Iwatsuki and made southern Musashi his own; the '
                           'Ōgigayatsu "grew into a sengoku daimyō centred on Sagami" (jawiki "扇谷上杉家"). Under Ōta Dōkan they won the war against '
                           'Nagao Kageharu (1476–1480); after Dōkan\'s murder (1486) they fought the Yamanouchi in the Chōkyō war (1487–1505), allied '
                           'with the Koga kubō and Ise Sōzui. I6 F3: Sagami and southern Musashi ruled together for about sixty years.' + NOM + ' '
                           'Nominal start: 1441 (Mochitomo shugo of Sagami). ' + END_O_EN + 'Labelled "Uesugi (Ōgigayatsu)". Evidence tier A (I4 '
                           'v1.24): contemporary records throughout.',
                'note_zh': '1455年起（S123 D3 a）：相模守护上杉持朝于其子显房战死分倍河原（1455年）后复任家督，令家宰太田道真筑河越、江户、岩付诸城，经营武藏南部；扇谷氏'
                           '“成长为以相模为中心之战国大名”（日文维基“扇谷上杉家”）。太田道灌平长尾景春之乱（1476—1480年）；道灌被杀（1486年）后，与山内氏战于长享之乱（1487—1505年），'
                           '联古河公方及伊势宗瑞。I6 F3：兼领相模与武藏南部约六十年。' + NOMZ + '名义起始：1441年（持朝任相模守护）。' + END_O_ZH +
                           '标作“上杉氏（扇谷）”。证据等级A（I4 v1.24）：全期有同时代记载。'}],
        phases=[P(1455, 1483, 'Kyōtoku war', '享德之乱时期', 'From Mochitomo\'s return to the headship (1455): the castles of Kawagoe and Edo, the war '
                  'with the Koga kubō and Ōta Dōkan\'s campaigns, until the Reconciliation of Kyoto and the Kantō (1483).',
                  '自持朝复任家督（1455年）起：筑河越、江户诸城，与古河公方之战及太田道灌之征战，至都鄙和睦（1483年）止。'),
                P(1483, e, 'From the Kyoto reconciliation', '都鄙和睦以后',
                  ('From the Reconciliation of Kyoto and the Kantō (1483): Dōkan\'s murder (1486), the Chōkyō war, the loss of Sagami (1516), Edo (1524) '
                   'and Kawagoe (1537) to the Hōjō, to the night battle at Kawagoe (1546).') if GATE else
                  ('From the Reconciliation of Kyoto and the Kantō (1483): Dōkan\'s murder (1486), the Chōkyō war and the Eishō disputes, to the loss of '
                   'Sagami (1516).'),
                  '自都鄙和睦（1483年）起：道灌被杀（1486年），长享之乱，' + ('相模（1516年）、江户（1524年）、河越（1537年）相继为北条所夺，至河越夜战（1546年）止。' if GATE
                                                                         else '永正诸乱，至失相模（1516年）止。'))],
        src=SRC_U, reason=f'Uesugi (Ōgigayatsu) {s}–{e}, Sengoku domains (G6a; I6 F3; S123 D3 a)')
    SPO = (s, e)
    add(OGI, SPO, 'Uesugi Mochitomo', '上杉持朝', 1455, 1467, src=SRC_U, nen='Shugo of Sagami; head again after his son\'s death (1455); died 1467',
        nzh='相模守护；其子战死（1455年）后复任家督；1467年卒')
    add(OGI, SPO, 'Uesugi Masazane', '上杉政真', 1467, 1473, src=SRC_U, nen='Grandson of Mochitomo; killed at Ikkoko (1473)', nzh='持朝之孙；1473年战死五十子')
    add(OGI, SPO, 'Uesugi Sadamasa', '上杉定正', 1473, 1494, src=SRC_U, nen='Had Ōta Dōkan killed (1486); died on campaign (1494)', nzh='1486年杀太田道灌；1494年卒于阵中')
    add(OGI, SPO, 'Uesugi Tomoyoshi', '上杉朝良', 1494, 1505, src=SRC_U, nen='Gave the headship to Tomooki after the Chōkyō peace (1505) but kept '
        'power until his death (1518)', nzh='长享之乱和议（1505年）后让家督于朝兴，实权至其卒（1518年）')
    add(OGI, SPO, 'Uesugi Tomoyoshi', '上杉朝良', 1505, 1518, role='effective_ruler', src=SRC_U, nen='Retired head holding power', nzh='隐居而掌实权')
    add(OGI, SPO, 'Uesugi Tomooki', '上杉朝兴', 1505, 1537, src=SRC_U, nen='Lost Edo to Hōjō Ujitsuna (1524); died 1537', nzh='1524年失江户于北条氏纲；1537年卒')
    add(OGI, SPO, 'Uesugi Tomosada', '上杉朝定', 1537, 1546, src=SRC_U, nen='Lost Kawagoe (1537); fell in the night battle at Kawagoe (1546)',
        nzh='1537年失河越；1546年败死于河越夜战')
    jp_attrs(OGI, s, e, SRC_U)
    attr(OGI, 'capital', 'place.kawagoe', 'seat', 1457, min(1537, e), src=SRC_U, nen='Kawagoe Castle', nzh='河越城')
    if e > 1537:
        attr(OGI, 'capital', 'place.musashi_matsuyama', 'seat', 1537, e, primary='false', src=SRC_U, nen='Matsuyama Castle after the loss of Kawagoe',
             nzh='失河越后之松山城')
    d.add_relation(OGI, MURO, 'vassal_of', start=s, end=e, certainty='certain', source=SRC_U, note_en='Nominal: shugo of Sagami by shogunal appointment',
                   note_zh='名义上：由幕府任相模守护')

# ================================================================== 4. Later Hōjō, 1493–1590
SRC_H = W + ';' + K['hojo']
if GATE:
    place('place.nirayama', 'Nirayama', '韭山', 'Nirayama, Shizuoka', '韭山', 'Nirayama in Izu, where Ise Sōzui raised his banner after taking Izu '
          '(1493).', '伊豆韭山，伊势宗瑞取伊豆后立旗之地（1493年）。', 'Nirayama, Shizuoka', src=SRC_H)
place('place.odawara', 'Odawara', '小田原', 'Odawara', '小田原市', 'Odawara Castle in Sagami, seat of the Later Hōjō (1495–1590).',
      '相模小田原城，后北条氏之驻地（1495—1590年）。', 'Odawara', src=SRC_H)
s, e = S['hojo']
H_START_EN = ('From 1493 (S123 D2 a): Ise Moritoki (Ise Sōzui, later called Hōjō Sōun), a shogunal official who had secured the Imagawa succession '
              'for his nephew, took Izu from the Horigoe kubō\'s heir Chachamaru and raised his banner at Nirayama (jawiki; Sekai daihyakka and '
              'Nipponica give 1491 for the attack); he took Odawara from the Ōmori (1495), ') if GATE else (
              'From 1495 (S123 D2 b): Ise Sōzui (Hōjō Sōun), lord of Izu since 1493, took Odawara from the Ōmori and with it a second province; '
              'nominal start 1493 (Izu taken). He ')
H_START_ZH = ('1493年起（S123 D2 a）：幕臣伊势盛时（伊势宗瑞，后称北条早云）曾助其甥继今川家督，攻灭堀越公方之子茶茶丸，取伊豆，立旗韭山（日文维基；《世界大百科事典》、'
              'Nipponica记其攻伊豆为1491年）；1495年夺大森氏小田原城，' if GATE else '1495年起（S123 D2 b）：1493年以来领伊豆之伊势宗瑞（北条早云）夺大森氏小田原城，'
              '始领第二国；名义起始1493年（取伊豆）。其后')
HOJO = newp('hojo', fields={'name_en': 'Later Hōjō', 'name_zh': '后北条氏', 'founder_en': 'Hōjō Sōun', 'founder_zh': '北条早云', 'enwiki': 'Later Hōjō clan'},
    spans=[{'start': s, 'end': e, 'certainty': 'certain' if not GATE else 'probable', 'source': SRC_H,
            'note_en': H_START_EN + 'conquered Sagami with the fall of the Miura (1516) and gave the headship to Ujitsuna (c. 1518), who took the name Hōjō '
                       'and Edo (1524) and Kawagoe (1537); Ujiyasu won the night battle at Kawagoe (1546), drove Uesugi Norimasa to Echigo (1552) and '
                       'ruled the Kantō through the Koga kubō he installed; at its height (1586) the domain covered Izu, Sagami, Musashi, Shimōsa, '
                       'northern Kazusa, southern Kōzuke and western Shimotsuke (Sekai daihyakka "Go-Hōjō-shi", on Kotobank). The Hōjō never held a '
                       'shugo office in the Kantō; they ruled by surveys, a tiger seal and their own laws. I6 F3: for about ninety years it ruled '
                       'well beyond Izu.' + NOM + ' Ends 1590: after the Nagurumi incident was judged a breach of Hideyoshi\'s peace edict, the '
                       'siege of Odawara ended in surrender; Ujimasa and Ujiteru were made to kill themselves and Ujinao was exiled to Mount Kōya '
                       '(the Sayama domain of a cadet line is not a continuation). Evidence tier A (I4 v1.24): first contemporary record 1493 '
                       '(Sōzui\'s letters).',
            'note_zh': H_START_ZH + '1516年灭三浦氏而定相模，约1518年传家督于氏纲；氏纲改称北条，1524年取江户，1537年取河越；氏康胜于河越夜战（1546年），1552年逐上杉宪政于越后，'
                       '借其所立之古河公方号令关东；极盛时（1586年）领有伊豆、相模、武藏、下总、上总北部、上野南部、下野西部（《世界大百科事典》“后北条氏”，Kotobank）。北条氏于'
                       '关东从未任守护，以检地、虎印判及自定法度统治。I6 F3：统治远越伊豆约九十年。' + NOMZ + '1590年而止：名胡桃城事件被判违反秀吉之惣无事令，小田原被围而降；'
                       '氏政、氏照切腹，氏直流放高野山（支流之狭山藩非其延续）。证据等级A（I4 v1.24）：最早同时代记载为1493年（宗瑞文书）。'}],
    phases=[P(s, 1524, 'Izu and Sagami', '伊豆、相模时期',
              (('From the taking of Izu (1493) and Odawara (1495): ' if GATE else 'From the taking of Odawara (1495): ') +
               'the conquest of Sagami with the fall of the Miura (1516) and the first land surveys, to the taking of Edo Castle (1524).'),
              (('自取伊豆（1493年）、小田原（1495年）起：' if GATE else '自取小田原（1495年）起：') + '灭三浦氏而定相模（1516年），初行检地，至取江户城（1524年）止。')),
            P(1524, 1546, 'Conquest of Musashi', '经略武藏时期',
              'From the taking of Edo Castle (1524): Kawagoe (1537), the victory over the Oyumi kubō at Kōnodai (1538) and the marriage tie with the '
              'Koga kubō, to the Siege of Kawagoe Castle (1546).', '自取江户城（1524年）起：取河越（1537年），国府台破小弓公方（1538年），与古河公方联姻，至河越城之战（1546年）止。'),
            P(1546, 1590, 'From the Kawagoe night battle', '河越夜战以后',
              'From the Siege of Kawagoe Castle (1546): the Kantō under Hōjō rule, the tax reform (1550), the Kōsōsun alliance (1554), the register of '
              'fiefs (1559) and the wars with Kenshin and Shingen, to the Siege of Odawara (1590).',
              '自河越城之战（1546年）起：北条统治关东，税制改革（1550年），甲相骏三国同盟（1554年），《小田原众所领役帐》（1559年），与谦信、信玄之战，至小田原征伐（1590年）止。')],
    src=SRC_H, reason=f'Later Hōjō {s}–1590, Sengoku domains (G6a; I6 F3)')
SPH = (s, e)
add(HOJO, SPH, 'Hōjō Sōun', '北条早云', 1493, 1518, src=SRC_H, alt_en='Ise Moritoki; Ise Sōzui', alt_zh='伊势盛时；伊势宗瑞',
    nen='Shogunal official of the Bitchū Ise; took Izu (1493) and Odawara (1495); handed over to Ujitsuna c. 1518 and died 1519; the name Hōjō is '
    'posthumous', nzh='备中伊势氏出身之幕臣；取伊豆（1493年）、小田原（1495年）；约1518年传位氏纲，1519年卒；“北条”为身后所称', cert='probable')
add(HOJO, SPH, 'Hōjō Ujitsuna', '北条氏纲', 1518, 1541, src=SRC_H, nen='Took the name Hōjō (1523); took Edo (1524) and Kawagoe (1537); died 1541',
    nzh='1523年改称北条；取江户（1524年）、河越（1537年）；1541年卒')
add(HOJO, SPH, 'Hōjō Ujiyasu', '北条氏康', 1541, 1559, src=SRC_H, nen='Won at Kawagoe (1546); handed the headship to Ujimasa at the end of 1559',
    nzh='胜于河越（1546年）；1559年末传家督于氏政')
add(HOJO, SPH, 'Hōjō Ujiyasu', '北条氏康', 1559, 1571, role='effective_ruler', src=SRC_H, nen='Retired head (gohonjō) holding power until his death '
    '(1571)', nzh='隐居（御本城）而掌实权，至1571年卒')
add(HOJO, SPH, 'Hōjō Ujimasa', '北条氏政', 1559, 1580, src=SRC_H, nen='Handed the headship to Ujinao (1580)', nzh='1580年传家督于氏直')
add(HOJO, SPH, 'Hōjō Ujimasa', '北条氏政', 1580, 1590, role='effective_ruler', src=SRC_H, nen='Retired head holding power; made to kill himself after '
    'Odawara (1590)', nzh='隐居而掌实权；小田原开城后被令切腹（1590年）')
add(HOJO, SPH, 'Hōjō Ujinao', '北条氏直', 1580, 1590, src=SRC_H, nen='Surrendered Odawara (1590); exiled to Mount Kōya, died 1591',
    nzh='1590年献小田原城；流放高野山，1591年卒')
jp_attrs(HOJO, s, e, SRC_H)
if GATE:
    attr(HOJO, 'capital', 'place.nirayama', 'seat', 1493, 1495, src=SRC_H, nen='Nirayama Castle', nzh='韭山城')
attr(HOJO, 'capital', 'place.odawara', 'seat', 1495, 1590, primary='false' if GATE else 'true', src=SRC_H, nen='Odawara Castle (Sōun stayed at '
     'Nirayama; Odawara the seat from Ujitsuna)', nzh='小田原城（早云仍居韭山；氏纲起以小田原为驻地）')
d.add_relation(HOJO, MURO, 'vassal_of', start=s, end=1573, certainty='probable', source=SRC_H, note_en='Nominal: court titles through the shogunate; '
               'the Hōjō claimed the Kantō kanrei office from the Koga kubō (1538)', note_zh='名义上：经幕府叙任官位；北条氏以古河公方之命自称关东管领（1538年）')
d.add_relation(HOJO, AZUCHI, 'merged_into', start=1590, certainty='certain', source=SRC_H, note_en='Odawara surrendered to Toyotomi Hideyoshi (1590)',
               note_zh='小田原降于丰臣秀吉（1590年）')
d.add_relation(KOGA, HOJO, 'merged_into', start=1552, certainty='probable', source=SRC_K, note_en='Haruuji forced to abdicate for the Hōjō nephew '
               'Yoshiuji (1552)', note_zh='晴氏被迫让位于北条之甥义氏（1552年）')
if UES:
    d.add_relation(YAMA, HOJO, 'merged_into', start=1552, certainty='probable', source=SRC_U, note_en='Kōzuke taken by the Hōjō as Norimasa fled to '
                   'Echigo (1552)', note_zh='宪政出奔越后，上野为北条所取（1552年）')
    d.add_relation(OGI, HOJO, 'merged_into', start=S['ogigayatsu'][1], certainty='certain', source=SRC_U,
                   note_en='Destroyed at Kawagoe (1546)' if GATE else 'Sagami lost to the Hōjō (1516)', note_zh='亡于河越（1546年）' if GATE else '相模为北条所夺（1516年）')

# ================================================================== 5. Imagawa, 1487–1569
SRC_I = W + ';' + K['imagawa']
place('place.sunpu', 'Sunpu', '骏府', 'Shizuoka (city)', '静冈市', 'Sunpu in Suruga, the Imagawa residence (Imagawa-yakata) and castle town.',
      '骏河骏府，今川馆及其城下町。', 'Shizuoka (city)', src=SRC_I)
place('place.kakegawa', 'Kakegawa', '挂川', 'Kakegawa', '挂川市', 'Kakegawa Castle in Tōtōmi, Imagawa Ujizane\'s last refuge (1568–1569).',
      '远江挂川城，今川氏真最后之据点（1568—1569年）。', 'Kakegawa', src=SRC_I)
s, e = S['imagawa']
I_START_EN = ('From 1487 (S123 D2 a): after Imagawa Yoshitada fell in Tōtōmi (1476) and the succession war, Ise Moritoki killed the rival Oshika '
              'Norimitsu and installed his nephew Ujichika at Sunpu (1487); under Ujichika "the Imagawa changed from shugo to sengoku daimyō" '
              '(Nipponica, Kubota Masaki), issuing seal deeds, surveying land, taking Tōtōmi (shugo 1508, conquest completed 1517) and enacting the '
              'Imagawa kana mokuroku (1526). Nominal start: 1336 (Imagawa Norikuni shugo of Suruga). ') if GATE else (
              'From 1508 (S123 D2 b): Ujichika, ruling Suruga since 1487, received the shugo office of Tōtōmi and was conquering it (completed 1517), so '
              'the Imagawa ruled beyond their home province; nominal start 1487 (Ujichika at Sunpu). He enacted the Imagawa kana mokuroku (1526). ')
I_START_ZH = ('1487年起（S123 D2 a）：今川义忠战死远江（1476年）、家督之争后，伊势盛时杀小鹿范满，立其甥氏亲于骏府（1487年）；氏亲时“今川氏由守护转为战国大名”'
              '（Nipponica，久保田昌希），发印判状，行检地，取远江（1508年任守护，1517年平定），定《今川假名目录》（1526年）。名义起始：1336年（今川范国任骏河守护）。' if GATE else
              '1508年起（S123 D2 b）：自1487年治骏河之氏亲受任远江守护并经略之（1517年平定），今川氏始统治本国以外；名义起始1487年（氏亲入骏府）。1526年定《今川假名目录》。')
IMA = newp('imagawa', fields={'name_en': 'Imagawa', 'name_zh': '今川氏', 'founder_en': 'Imagawa Ujichika', 'founder_zh': '今川氏亲', 'enwiki': 'Imagawa clan'},
    spans=[{'start': s, 'end': e, 'certainty': 'probable' if GATE else 'certain', 'source': SRC_I,
            'note_en': I_START_EN + 'Yoshimoto (1536) ruled Suruga, Tōtōmi and Mikawa, held the Matsudaira as dependants and added to the code (1553); '
                       'he joined the Kōsōsun alliance (1554) and was killed at Okehazama (1560). I6 F3: three provinces, or two, for about fifty years.'
                       + NOM + ' Ends 1569: Takeda Shingen took Sunpu (end of 1568) and Ujizane surrendered Kakegawa to Tokugawa Ieyasu (May 1569), '
                       'his provinces divided by the Takeda, the Tokugawa and the Hōjō (Yamakawa); Ujizane later lived under the Tokugawa. Evidence tier '
                       'A (I4 v1.24): contemporary records throughout.',
            'note_zh': I_START_ZH + '义元（1536年）领骏河、远江、三河，以松平氏为从属，增补法度（1553年）；结甲相骏三国同盟（1554年），1560年战死桶狭间。I6 F3：领三国或二国约五十年。'
                       + NOMZ + '1569年而止：武田信玄取骏府（1568年末），氏真以挂川城降于德川家康（1569年5月），其领为武田、德川、北条所分（山川）；氏真后依德川氏。'
                       '证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=[P(s, 1536, 'Ujichika and Ujiteru', '氏亲、氏辉时期',
              (('From Ujichika\'s installation at Sunpu (1487): ' if GATE else 'From Ujichika\'s appointment in Tōtōmi (1508): ') +
               'the conquest of Tōtōmi (1517), the Abe gold mines, the land surveys and the Imagawa kana mokuroku (1526), to Ujiteru\'s death (1536).'),
              (('自氏亲入骏府（1487年）起：' if GATE else '自氏亲受任远江（1508年）起：') + '平定远江（1517年），开安倍金山，行检地，定《今川假名目录》（1526年），至氏辉卒（1536年）止。')),
            P(1536, 1569, 'Yoshimoto and Ujizane', '义元、氏真时期',
              'From the Hanakura disturbance and Yoshimoto\'s succession (1536): Mikawa, the additions to the code (1553), the Kōsōsun alliance (1554), '
              'Okehazama (1560) and the loss of Mikawa, to the fall of Kakegawa (1569).',
              '自花仓之乱、义元继位（1536年）起：领三河，增补法度（1553年），三国同盟（1554年），桶狭间（1560年）及失三河，至挂川城开城（1569年）止。')],
    src=SRC_I, reason=f'Imagawa {s}–1569, Sengoku domains (G6a; I6 F3)')
SPI = (s, e)
add(IMA, SPI, 'Imagawa Ujichika', '今川氏亲', 1487, 1526, src=SRC_I, nen='Heir from 1476 under guardianship; ruling at Sunpu from 1487; shugo of Tōtōmi '
    '1508; died 1526', nzh='1476年为家督，在监护下；1487年起治骏府；1508年任远江守护；1526年卒')
add(IMA, SPI, 'Imagawa Ujiteru', '今川氏辉', 1526, 1536, src=SRC_I, nen='Under his mother Jukei-ni\'s regency at first; died 1536', nzh='初由其母寿桂尼辅政；1536年卒')
add(IMA, SPI, 'Imagawa Yoshimoto', '今川义元', 1536, 1560, src=SRC_I, nen='Won the Hanakura disturbance (1536); killed at Okehazama (1560)',
    nzh='胜于花仓之乱（1536年）；1560年战死桶狭间')
add(IMA, SPI, 'Imagawa Ujizane', '今川氏真', 1560, 1569, src=SRC_I, nen='Surrendered Kakegawa (1569); later under the Hōjō and the Tokugawa',
    nzh='1569年以挂川城降；后依北条、德川')
jp_attrs(IMA, s, e, SRC_I)
attr(IMA, 'capital', 'place.sunpu', 'seat', s, 1568, src=SRC_I, nen='The Imagawa residence at Sunpu', nzh='骏府今川馆')
attr(IMA, 'capital', 'place.kakegawa', 'seat', 1568, 1569, primary='false', src=SRC_I, nen='Kakegawa Castle after the loss of Sunpu', nzh='失骏府后之挂川城')
d.add_relation(IMA, MURO, 'vassal_of', start=s, end=1569, certainty='certain', source=SRC_I, note_en='Nominal: shugo of Suruga and Tōtōmi',
               note_zh='名义上：骏河、远江守护')

# ================================================================== 6. Takeda, 1507–1582
SRC_T = W + ';' + K['takeda']
place('place.kofu', 'Kōfu', '甲府', 'Kōfu', '甲府市', 'Kōfu in Kai, with the Takeda residence at Tsutsujigasaki (1519–1581).',
      '甲斐甲府，有武田氏踯躅崎馆（1519—1581年）。', 'Kōfu', src=SRC_T)
if GATE:
    place('place.isawa', 'Isawa', '石和', 'Fuefuki', '笛吹市', 'Isawa (Kawada) in Kai, the Takeda shugo residence before 1519; the point is that of '
          'Fuefuki.', '甲斐石和（川田），1519年前武田氏守护馆；坐标取今笛吹市。', '~Fuefuki', src=SRC_T)
s, e = S['takeda']
T_START_EN = ('From 1507 (S123 D2 a): Takeda Nobutora succeeded as head and shugo of Kai (1507, Nipponica), crushed his uncle Nobuyoshi at Bōgamine '
              '(1508), moved the seat to Tsutsujigasaki in Kōfu (1519) and had largely unified Kai by about 1532 (Sekai daihyakka); nominal start '
              '1180s (the Takeda shugo of Kai). His son Harunobu (Shingen) expelled him to Suruga (1541), ') if GATE else (
              'From 1542 (S123 D2 b): Takeda Harunobu (Shingen), who had expelled his father Nobutora (1541), conquered Suwa (1542) and began the '
              'conquest of Shinano; nominal start 1507 (Nobutora head of the house). He ')
T_START_ZH = ('1507年起（S123 D2 a）：武田信虎继家督及甲斐守护（1507年，Nipponica），1508年于坊峰破叔父信惠，1519年移驻甲府踯躅崎馆，约1532年大体统一甲斐（《世界大百科事典》）；'
              '名义起始1180年代（武田氏任甲斐守护）。其子晴信（信玄）1541年逐之于骏河，' if GATE else
              '1542年起（S123 D2 b）：1541年放逐其父信虎之武田晴信（信玄）取诹访（1542年），始经略信浓；名义起始1507年（信虎继家督）。其后')
TAK = newp('takeda', fields={'name_en': 'Takeda', 'name_zh': '武田氏', 'founder_en': 'Takeda Nobutora', 'founder_zh': '武田信虎', 'enwiki': 'Takeda clan'},
    spans=[{'start': s, 'end': e, 'certainty': 'certain', 'source': SRC_T,
            'note_en': T_START_EN + 'conquered Shinano (Suwa 1542, the Murakami driven out 1553), fought Uesugi Kenshin at Kawanakajima (1553–1564), took '
                       'Suruga (1568–1570) and western Kōzuke, and at his death (1573) ruled Kai, Shinano, Suruga and parts of Kōzuke, Hida, Tōtōmi, '
                       'Mikawa and Mino (Sekai daihyakka "Takeda-shi"); he issued the Kōshū hatto no shidai (1547). I6 F3: Kai with Shinano and more '
                       'for forty years.' + NOM + ' Ends 1582: after Nagashino (1575) Katsuyori lost his outer provinces, and Oda Nobunaga\'s invasion '
                       '(February–March 1582) destroyed the house within about a month; Katsuyori killed himself at Tenmokuzan. Evidence tier A (I4 '
                       'v1.24): contemporary records throughout.',
            'note_zh': T_START_ZH + '平信浓（1542年取诹访，1553年逐村上氏），与上杉谦信战于川中岛（1553—1564年），取骏河（1568—1570年）及西上野，至其卒（1573年）领甲斐、信浓、骏河及上野、'
                       '飞驒、远江、三河、美浓之一部（《世界大百科事典》“武田氏”）；1547年定《甲州法度之次第》。I6 F3：领甲斐、信浓等四十年。' + NOMZ + '1582年而止：长篠之战（1575年）后'
                       '胜赖渐失外国，织田信长1582年2—3月来攻，月余而武田氏亡；胜赖自尽于天目山。证据等级A（I4 v1.24）：全期有同时代记载。'}],
    phases=([P(1507, 1541, 'Reign of Takeda Nobutora', '武田信虎时期',
               'From Nobutora\'s succession (1507): the victory over his uncle (1508), the move to Kōfu (1519) and the unification of Kai, to his '
               'expulsion by Harunobu (1541).', '自信虎继位（1507年）起：胜叔父（1508年），移驻甲府（1519年），统一甲斐，至被晴信放逐（1541年）止。')] if GATE else []) +
           [P(1541 if GATE else 1542, 1582, 'Shingen and Katsuyori', '信玄、胜赖时期',
              ('From Harunobu\'s seizure of power (1541): ' if GATE else 'From the conquest of Suwa (1542): ') +
              'the conquest of Shinano, the Kōshū hatto (1547), Kawanakajima, Suruga (1568–1570), Mikatagahara (1573), Nagashino (1575), to the '
              'Battle of Tenmokuzan (1582).', ('自晴信夺权（1541年）起：' if GATE else '自取诹访（1542年）起：') +
              '平信浓，《甲州法度》（1547年），川中岛，取骏河（1568—1570年），三方原（1573年），长篠（1575年），至天目山之战（1582年）止。')],
    src=SRC_T, reason=f'Takeda {s}–1582, Sengoku domains (G6a; I6 F3)')
SPT = (s, e)
add(TAK, SPT, 'Takeda Nobutora', '武田信虎', 1507, 1541, src=SRC_T, nen='Head and shugo of Kai from 1507; expelled to Suruga by his son (1541), died 1574',
    nzh='1507年起为家督及甲斐守护；1541年为其子逐于骏河，1574年卒')
add(TAK, SPT, 'Takeda Shingen', '武田信玄', 1541, 1573, src=SRC_T, alt_en='Takeda Harunobu', alt_zh='武田晴信', nen='Died on campaign (1573)',
    nzh='1573年卒于阵中')
add(TAK, SPT, 'Takeda Katsuyori', '武田胜赖', 1573, 1582, src=SRC_T, nen='Defeated at Nagashino (1575); killed himself at Tenmokuzan (1582)',
    nzh='败于长篠（1575年）；1582年自尽于天目山')
jp_attrs(TAK, s, e, SRC_T)
if GATE:
    attr(TAK, 'capital', 'place.isawa', 'seat', 1507, 1519, src=SRC_T, nen='The shugo residence at Isawa (Kawada)', nzh='石和（川田）守护馆')
attr(TAK, 'capital', 'place.kofu', 'seat', 1519 if GATE else s, 1582, primary='false' if GATE else 'true', src=SRC_T, nen='Tsutsujigasaki at Kōfu '
     '(Shinpu Castle at Nirasaki from the end of 1581)', nzh='甲府踯躅崎馆（1581年末起为韭崎新府城）')
d.add_relation(TAK, MURO, 'vassal_of', start=s, end=1573, certainty='certain', source=SRC_T, note_en='Nominal: shugo of Kai and, from 1559, of Shinano',
               note_zh='名义上：甲斐守护，1559年起兼信浓守护')
d.add_relation(TAK, AZUCHI, 'merged_into', start=1582, certainty='certain', source=SRC_T, note_en='Conquered by Oda Nobunaga (1582)', note_zh='为织田信长所灭（1582年）')
d.add_relation(IMA, TAK, 'merged_into', start=1569, certainty='probable', source=SRC_I, note_en='Suruga taken by the Takeda (1568–1570); Tōtōmi by '
               'Tokugawa Ieyasu', note_zh='骏河为武田所取（1568—1570年）；远江为德川家康所取')

# ================================================================== 7. Echigo (Nagao–Uesugi), 1507–1586 (D4)
ECHI = None
SRC_E = W + ';' + K['uesugi']
if ECH:
    place('place.kasugayama', 'Kasugayama', '春日山', 'Jōetsu, Niigata', '上越市', 'Kasugayama Castle above the provincial seat of Echigo, seat of the '
          'Nagao and Uesugi (to 1598); the point is that of Jōetsu.', '越后府中之上之春日山城，长尾、上杉氏之驻地（至1598年）；坐标取今上越市。',
          '~Jōetsu, Niigata', src=SRC_E)
    s, e = S['echigo']
    E_START_EN = ('From 1507 (S123 D2 a): Nagao Tamekage, the shugodai, forestalled the shugo Uesugi Fusayoshi, who killed himself in flight, set up '
                  'Uesugi Sadazane as a puppet shugo and ruled Echigo, killing the Kantō kanrei Akisada who came to avenge his brother (1510; '
                  'jawiki "長尾為景"); his sons Harukage (1536) and Kagetora (1548) followed, and Kagetora unified Echigo (1551). ') if GATE else (
                  'From 1560 (S123 D2 b): Nagao Kagetora, lord of Echigo since 1548, crossed into the Kantō with the exiled kanrei Uesugi Norimasa '
                  '(1560); from then the house held lords and lands beyond Echigo. Nominal start: 1507 (Nagao Tamekage\'s coup). ')
    E_START_ZH = ('1507年起（S123 D2 a）：守护代长尾为景先发制人，守护上杉房能出逃自尽，为景立上杉定实为傀儡守护而治越后，1510年杀来为弟复仇之关东管领显定（日文维基“長尾為景”）；'
                  '其子晴景（1536年）、景虎（1548年）相继，景虎1551年统一越后。' if GATE else
                  '1560年起（S123 D2 b）：1548年起领越后之长尾景虎奉流亡管领上杉宪政入关东（1560年），此后长尾氏领有越后以外之豪族与土地。名义起始：1507年（长尾为景之政变）。')
    ECHI = newp('echigo', fields={'name_en': 'Echigo', 'name_zh': '越后', 'qualifier_en': 'Nagao–Uesugi', 'qualifier_zh': '长尾·上杉氏',
                                  'founder_en': 'Nagao Tamekage', 'founder_zh': '长尾为景', 'enwiki': 'Uesugi clan'},
        spans=[{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_E,
                'note_en': E_START_EN + 'Adopted by Norimasa, Kagetora received the Uesugi name and the Kantō kanrei office at Tsurugaoka (1561) and as '
                           'Uesugi Kenshin campaigned in the Kantō, against Takeda Shingen in Shinano (Kawanakajima, 1553–1564) and in Hokuriku, '
                           'conquering Etchū and Noto (Nanao 1577); after his death the Otate war (1578–1579) put Kagetsu on top (Yamakawa "Uesugi-shi"). '
                           'I6 F3 is borderline: lords and lands beyond Echigo from 1560 to 1586, about 26 years (S123 D4 a).' + NOM + ' Ends 1586: '
                           'Kagekatsu went to Kyoto, met Hideyoshi and became his vassal, giving a hostage and ceding western Etchū and his Kōzuke and '
                           'Shinano claims (June 1586; jawiki "上杉景勝"); from then his wars needed Hideyoshi\'s leave (I5 V3), and Hideyoshi moved him '
                           'to Aizu in 1598. Labelled "Echigo (Nagao–Uesugi)" after the province, because the house was Nagao until 1561 and Uesugi '
                           'afterwards. Evidence tier A (I4 v1.24): contemporary records throughout.',
                'note_zh': E_START_ZH + '景虎为宪政养子，1561年于鹤冈八幡宫受上杉名迹及关东管领职，称上杉谦信，转战关东，与武田信玄战于信浓川中岛（1553—1564年），经略北陆，平越中、能登（1577年'
                           '取七尾）；其卒后御馆之乱（1578—1579年）景胜胜出（山川“上杉氏”）。I6 F3处于边缘：1560—1586年领有越后以外之豪族与土地，约26年（S123 D4 a）。' + NOMZ +
                           '1586年而止：景胜上洛谒秀吉，纳质称臣，割越中西部及上野、信浓之权益（1586年6月；日文维基“上杉景勝”）；此后用兵须得秀吉许可（I5 V3），1598年被移封会津。'
                           '标作“越后（长尾·上杉氏）”，取国名，因其家1561年前为长尾、此后为上杉。证据等级A（I4 v1.24）：全期有同时代记载。'}],
        phases=([P(1507, 1548, 'Nagao Tamekage and Harukage', '长尾为景、晴景时期',
                   'From Tamekage\'s coup against the shugo (1507): the puppet shugo Sadazane, the killing of Uesugi Akisada (1510), the Etchū wars and '
                   'the kokujin revolts, to Kagetora\'s succession (1548).', '自为景逐守护（1507年）起：傀儡守护定实，杀上杉显定（1510年），越中之战与国人叛乱，至景虎继位（1548年）止。')]
                if GATE else []) +
               [P(1548 if GATE else 1560, 1586, 'Kenshin and Kagekatsu', '谦信、景胜时期',
                  ('From Kagetora\'s succession (1548): ' if GATE else 'From the crossing into the Kantō (1560): ') + 'the Kantō campaigns and the kanrei '
                  'office (1561), Kawanakajima, Etchū and Noto (1576–1577), the Otate war (1578–1579), to Kagekatsu\'s submission to Hideyoshi (1586).',
                  ('自景虎继位（1548年）起：' if GATE else '自入关东（1560年）起：') + '关东之役与管领职（1561年），川中岛，越中、能登（1576—1577年），御馆之乱（1578—1579年），'
                  '至景胜臣服秀吉（1586年）止。')],
        src=SRC_E, reason=f'Echigo (Nagao–Uesugi) {s}–1586, Sengoku domains (G6a; I6 F3; S123 D4 a)')
    SPE = (s, e)
    add(ECHI, SPE, 'Nagao Tamekage', '长尾为景', 1507, 1536, src=SRC_E, alt_en='Shugodai of Echigo', alt_zh='越后守护代', nen='Ruled through the puppet '
        'shugo Uesugi Sadazane (1507–1550); retired 1536', nzh='以傀儡守护上杉定实为名（1507—1550年）；1536年隐居')
    add(ECHI, SPE, 'Nagao Harukage', '长尾晴景', 1536, 1548, src=SRC_E, nen='Gave way to his brother Kagetora (1548)', nzh='1548年让位于其弟景虎')
    add(ECHI, SPE, 'Uesugi Kenshin', '上杉谦信', 1548, 1578, src=SRC_E, alt_en='Nagao Kagetora; Uesugi Masatora; Uesugi Terutora', alt_zh='长尾景虎；上杉政虎；上杉辉虎',
        nen='Kantō kanrei from 1561; died at Kasugayama (1578)', nzh='1561年起任关东管领；1578年卒于春日山')
    add(ECHI, SPE, 'Uesugi Kagekatsu', '上杉景胜', 1578, 1586, src=SRC_E, nen='Won the Otate war (1579); Hideyoshi\'s vassal from 1586, later one of the '
        'Five Elders', nzh='胜于御馆之乱（1579年）；1586年起臣服秀吉，后为五大老之一')
    jp_attrs(ECHI, s, e, SRC_E, ('Kami cults and Buddhism together; Kenshin was a lay Buddhist devoted to Bishamonten', '神佛习合；谦信为在家佛教徒，崇奉毗沙门天'))
    attr(ECHI, 'capital', 'place.kasugayama', 'seat', s, e, src=SRC_E, nen='Kasugayama Castle and the provincial seat (Fuchū) below it',
         nzh='春日山城及其下之府中')
    d.add_relation(ECHI, MURO, 'vassal_of', start=s, end=1573, certainty='certain', source=SRC_E, note_en='Nominal: the house as shugodai and, from '
                   '1561, Kantō kanrei', note_zh='名义上：守护代，1561年起为关东管领')
    d.add_relation(ECHI, AZUCHI, 'merged_into', start=1586, certainty='probable', source=SRC_E, note_en='Kagekatsu became Hideyoshi\'s vassal (1586)',
                   note_zh='景胜臣服秀吉（1586年）')

# ================================================================== 8. Events
ph = {k: ids(v) for k, v in NEW.items()}
ev('Kyōtoku incident', '享德之乱', 'evt.civil_war', 1454, 1482,
   [(KOGA, 'party', 'start'), (YAMA, 'party', 'start'), (OGI, 'party', 'start'), (MURO, 'party', '')],
   'War in the Kantō between the Kantō kubō Ashikaga Shigeuji and the Uesugi kanrei houses backed by the shogunate, from the murder of Uesugi '
   'Noritada (1454) to the peace of 1482–1483; the kubō moved to Koga (1455) and the shogunate\'s new kubō stayed at Horigoe.',
   '关东公方足利成氏与幕府支持之上杉管领家之关东战争，自谋杀上杉宪忠（1454年）至1482—1483年和议；公方移驻古河（1455年），幕府新立之公方留驻堀越。', src=W + ';' + K['koga'])
ev('Reconciliation of Kyoto and the Kantō', '都鄙和睦', 'evt.treaty', 1483, 1483,
   [(KOGA, 'party', 'phase'), (YAMA, 'party', 'phase'), (OGI, 'party', 'phase'), (MURO, 'party', '')],
   'The peace between Ashikaga Shigeuji and the shogunate (agreed late 1482, concluded 6 January 1483): the Koga kubō was recognised and the '
   'Horigoe kubō kept Izu only.', '足利成氏与幕府之和议（1482年末议定，1483年1月6日成立）：承认古河公方，堀越公方仅领伊豆。', src=W + ';' + K['koga'])
ev('Chōkyō disturbance', '长享之乱', 'evt.war', 1487, 1505, [(YAMA, 'party', ''), (OGI, 'party', ''), (KOGA, 'party', '')],
   'War between the Yamanouchi and Ōgigayatsu Uesugi (1487–1505), with the Koga kubō and Ise Sōzui on the Ōgigayatsu side for most of it; it ended '
   'with the Ōgigayatsu submission after the siege of Kawagoe.', '山内、扇谷两上杉之战（1487—1505年），古河公方与伊势宗瑞多助扇谷；河越被围后扇谷屈服而止。', src=SRC_U)
ev('Ise Sōzui\'s conquest of Izu', '伊势宗瑞平伊豆', 'evt.invasion', 1493, 1498, [(HOJO, 'party', 'start' if GATE else '')],
   'Ise Sōzui attacked the Horigoe kubō\'s heir Ashikaga Chachamaru (1493; 1491 in some accounts), raised his banner at Nirayama and had Izu by 1498.',
   '伊势宗瑞攻堀越公方之子足利茶茶丸（1493年，一说1491年），立旗韭山，1498年尽有伊豆。', src=SRC_H)
ev('Taking of Odawara Castle', '夺取小田原城', 'evt.siege', 1495, 1495, [(HOJO, 'party', '' if GATE else 'start')],
   'Ise Sōzui took Odawara Castle in Sagami from Ōmori Fujiyori, the first step into the Kantō.', '伊势宗瑞夺相模大森藤赖之小田原城，为进入关东之第一步。', src=SRC_H)
ev('Siege of Edo Castle (1524)', '江户城之战（1524年）', 'evt.siege', 1524, 1524, [(HOJO, 'party', 'phase'), (OGI if GATE else None, 'affected', '')],
   'Hōjō Ujitsuna took Edo Castle from Uesugi Tomooki, who withdrew to Kawagoe, and began the conquest of Musashi.',
   '北条氏纲夺上杉朝兴之江户城，朝兴退守河越，北条始经略武藏。', src=SRC_H)
ev('Battle of Kōnodai (1538)', '第一次国府台之战', 'evt.battle', 1538, 1538, [(HOJO, 'party', ''), (KOGA, 'party', '')],
   'Hōjō Ujitsuna, acting for the Koga kubō Haruuji, defeated and killed the Oyumi kubō Ashikaga Yoshiaki at Kōnodai in Shimōsa.',
   '北条氏纲奉古河公方晴氏之命于下总国府台击杀小弓公方足利义明。', src=SRC_K)
ev('Siege of Kawagoe Castle', '河越城之战', 'evt.battle', 1545, 1546,
   [(HOJO, 'party', 'phase'), (OGI if GATE else None, 'party', 'end'), (YAMA, 'party', ''), (KOGA, 'party', '')],
   'The Uesugi houses and the Koga kubō besieged Kawagoe (1545); Hōjō Ujiyasu\'s night attack (May 1546) routed them, Uesugi Tomosada was killed and the '
   'Ōgigayatsu house ended.', '两上杉与古河公方围河越（1545年）；北条氏康夜袭（1546年5月）大破之，上杉朝定战死，扇谷家亡。', src=SRC_H)
ev('Abdication of Ashikaga Haruuji', '足利晴氏让位', 'evt.succession', 1552, 1552, [(KOGA, 'party', 'end'), (HOJO, 'party', '')],
   'Under Hōjō pressure the Koga kubō Haruuji disinherited Fujiuji and abdicated for Yoshiuji, the Hōjō nephew; his attempt to resist (1554) ended in '
   'confinement.', '古河公方晴氏迫于北条，废藤氏，让位于北条之甥义氏；1554年反抗失败被幽禁。', src=SRC_K)
ev('Flight of Uesugi Norimasa', '上杉宪政出奔', 'evt.annexation', 1552, 1552, [(YAMA, 'party', 'end'), (HOJO, 'party', ''), (ECHI if GATE else None, 'affected', '')],
   'Pressed by the Hōjō after Kawagoe, the Kantō kanrei Uesugi Norimasa left Hirai and fled to Nagao Kagetora in Echigo; Kōzuke passed to the Hōjō.',
   '河越之败后为北条所逼，关东管领上杉宪政弃平井，投越后长尾景虎；上野归于北条。', src=SRC_U)
ev('Kōsōsun alliance', '甲相骏三国同盟', 'evt.treaty', 1554, 1554, [(HOJO, 'party', ''), (IMA, 'party', ''), (TAK, 'party', '')],
   'Marriage alliance of the Takeda (Kai), Hōjō (Sagami) and Imagawa (Suruga), which freed each for its own wars until Shingen invaded Suruga (1568).',
   '武田（甲斐）、北条（相模）、今川（骏河）之联姻同盟，使三家各得专力于外，至1568年信玄侵骏河而破。', src=SRC_H)
ev('Battle of Okehazama', '桶狭间之战', 'evt.battle', 1560, 1560, [(IMA, 'party', '')],
   'Oda Nobunaga\'s surprise attack killed Imagawa Yoshimoto on his march into Owari (12 June 1560); Matsudaira Motoyasu (Tokugawa Ieyasu) broke '
   'away and Mikawa was lost.', '织田信长奇袭杀今川义元于入尾张途中（1560年6月12日）；松平元康（德川家康）自立，三河遂失。', src=SRC_I)
ev('Battles of Kawanakajima', '川中岛之战', 'evt.war', 1553, 1564, [(TAK, 'party', ''), (ECHI, 'party', '')],
   'Five campaigns between Takeda Shingen and Uesugi Kenshin over northern Shinano, the fourth (1561) the bloodiest; the Takeda kept the valley.',
   '武田信玄与上杉谦信为北信浓所进行之五次会战，第四次（1561年）最为惨烈；川中岛终归武田。', src=SRC_T)
ev('Siege of Kakegawa', '挂川城之战', 'evt.siege', 1568, 1569, [(IMA, 'party', 'end'), (TAK, 'party', '')],
   'After Takeda Shingen took Sunpu (end of 1568), Imagawa Ujizane held Kakegawa against Tokugawa Ieyasu until he surrendered (May 1569).',
   '武田信玄取骏府（1568年末）后，今川氏真据挂川城抗德川家康，至1569年5月开城。', src=SRC_I)
ev('Battle of Mikatagahara', '三方原之战', 'evt.battle', 1573, 1573, [(TAK, 'party', '')],
   'Takeda Shingen defeated Tokugawa Ieyasu near Hamamatsu (January 1573) on his last campaign; he died that spring.',
   '武田信玄于滨松附近大败德川家康（1573年1月），为其最后一役；是年春卒。', src=SRC_T)
d.link_event(E_NAGASHINO, TAK, 'party', source=SRC_T)
ev('Battle of Tenmokuzan', '天目山之战', 'evt.battle', 1582, 1582, [(TAK, 'party', 'end'), (AZUCHI, 'party', '')],
   'At the end of Oda Nobunaga\'s month-long invasion of Kai, Takeda Katsuyori and his son killed themselves at Tenmokuzan (April 1582).',
   '织田信长侵甲斐月余，武田胜赖父子自尽于天目山（1582年4月）。', src=SRC_T)
d.link_event(E_ODAWARA, HOJO, 'party', 'end', source=SRC_H)
if ECH:
    ev('Nagao Tamekage\'s coup in Echigo', '长尾为景之乱', 'evt.coup', 1507, 1510, [(ECHI if GATE else None, 'party', 'start'), (YAMA, 'party', '')],
       'The shugodai Nagao Tamekage overthrew the shugo Uesugi Fusayoshi (1507) and, when the Kantō kanrei Uesugi Akisada invaded Echigo, killed him at '
       'Nagamorihara (1510).', '守护代长尾为景逐守护上杉房能（1507年），关东管领上杉显定入越后，为景于长森原杀之（1510年）。', src=SRC_E)
    ev('Kenshin\'s Kantō campaign (1560–1561)', '谦信关东出兵（1560—1561年）', 'evt.war', 1560, 1561,
       [(ECHI, 'party', '' if GATE else 'start'), (HOJO, 'party', '')],
       'Nagao Kagetora led the exiled kanrei into the Kantō (1560), besieged Odawara (1561) and received the Uesugi name and the kanrei office at '
       'Tsurugaoka.', '长尾景虎奉流亡管领入关东（1560年），围小田原（1561年），于鹤冈八幡宫受上杉名迹及管领职。', src=SRC_E)
    ev('Battle of Tedorigawa', '手取川之战', 'evt.battle', 1577, 1577, [(ECHI, 'party', ''), (AZUCHI, 'party', '')],
       'After taking Nanao in Noto, Uesugi Kenshin routed an Oda army under Shibata Katsuie at the Tedori river in Kaga (November 1577).',
       '取能登七尾后，上杉谦信于加贺手取川大破柴田胜家所率织田军（1577年11月）。', src=SRC_E)
    ev('Siege of Otate', '御馆之乱', 'evt.civil_war', 1578, 1579, [(ECHI, 'party', ''), (HOJO, 'party', '')],
       'Succession war after Kenshin\'s death between his adopted sons Kagekatsu and Kagetora (a Hōjō son); Kagekatsu won and Kagetora killed himself.',
       '谦信卒后其养子景胜与景虎（北条氏之子）争家督之战；景胜胜，景虎自尽。', src=SRC_E)
    ev('Submission of Uesugi Kagekatsu', '上杉景胜臣服', 'evt.treaty', 1586, 1586, [(ECHI, 'party', 'end'), (AZUCHI, 'party', '')],
       'Uesugi Kagekatsu went to Kyoto, met Toyotomi Hideyoshi and became his vassal, giving a hostage and ceding his claims in western Etchū, Kōzuke '
       'and Shinano (June 1586).', '上杉景胜上洛谒丰臣秀吉，纳质称臣，割越中西部及上野、信浓之权益（1586年6月）。', src=SRC_E)

# ================================================================== 9. Measures and ratings
PE, PZ = POP_EN, POP_ZH
M(ph['koga'][0], 11, 1470, 0.25, 1470, 'Estimate at 1470: the kubō\'s estates round Koga and Shimokōbe with the Shimōsa, Shimotsuke and Hitachi lords '
  'who fought under him (about 11 thousand km²; the lands of the allied lords counted, as they did not act on their own abroad).' + PE.format(d=23),
  '1470年之估计：古河、下河边公方御料所及随其作战之下总、下野、常陆豪族之地（约1.1万平方公里；同盟豪族不自主对外，故计入）。' + PZ.format(d=23), SRC_K)
M(ph['koga'][1], 5, 1520, 0.14, 1520, 'Estimate at 1520: Koga and the kubō\'s lords of northern Shimōsa and Shimotsuke after the Eishō dispute and the '
  'Oyumi split (about 5 thousand km²).' + PE.format(d=28), '1520年之估计：永正之乱与小弓分立后之古河及下总北部、下野之公方麾下豪族（约5000平方公里）。' + PZ.format(d=28), SRC_K)
rate(KOGA, [dict(econ=C_('Estates round Koga and the Tone river trade.', '古河御料所与利根川水运。'),
                 mil=C_('Held the eastern Kantō against the shogunate\'s side for thirty years.', '与幕府一方相持关东东部三十年。'),
                 cult=C_('Koga as an "eastern capital" with temples moved from Kamakura.', '古河为“东都”，镰仓寺社随迁。'), tech=TECH,
                 gov=C_('A kubō ruling through hereditary retainers and allied lords.', '公方以世袭家臣与同盟豪族统治。'),
                 soc=D_('Thirty years of war across the Kantō plain.', '关东平原三十年兵燹。')),
            dict(econ=C_('Estates round Koga and river trade.', '古河御料所与河运。'),
                 mil=D_('Split by family wars; dependent on Hōjō arms after 1538.', '家族内战分裂；1538年后依赖北条兵力。'),
                 cult=C_('Linked-verse gatherings and the Kamakura Five Mountains.', '连歌会与镰仓五山。'), tech=TECH,
                 gov=D_('Authority divided by the Eishō dispute and the Oyumi rival.', '权威为永正之乱与小弓公方所分。'),
                 soc=C_('Ordinary for the Kantō of its time.', '与当时关东相当。'))])
if UES:
    M(ph['yamanouchi'][0], 10, 1470, 0.23, 1470, 'Estimate at 1470: Kōzuke and northern Musashi under the Yamanouchi shugo and their Nagao stewards '
      '(about 10 thousand km²).' + PE.format(d=23), '1470年之估计：山内守护及长尾家宰治下之上野与武藏北部（约1万平方公里）。' + PZ.format(d=23), SRC_U)
    M(ph['yamanouchi'][1], 8, 1520, 0.22, 1520, 'Estimate at 1520: Kōzuke and the Hachigata and Chichibu lands of northern Musashi (about 8 thousand km²).'
      + PE.format(d=28), '1520年之估计：上野及武藏北部钵形、秩父之地（约8000平方公里）。' + PZ.format(d=28), SRC_U)
    rate(YAMA, [dict(econ=C_('Revenue of the Kōzuke and Musashi shugo lands.', '上野、武藏守护领之收入。'),
                     mil=C_('Held the Ikkoko front for twenty years.', '据五十子前线二十年。'),
                     cult=C_('Patrons of the Ashikaga school.', '足利学校之护持者。'), tech=TECH,
                     gov=C_('Kanrei governing through the Nagao stewards.', '管领借长尾家宰统治。'),
                     soc=C_('War and Kageharu\'s revolt of the retainers.', '兵燹与景春之家臣叛乱。')),
                dict(econ=C_('Kōzuke revenues, shrinking from the 1520s.', '上野收入，1520年代起日减。'),
                     mil=D_('Lost Musashi and Kōzuke to the Hōjō; routed at Kawagoe.', '武藏、上野为北条所夺；河越大败。'),
                     cult=C_('Patrons of the Ashikaga school.', '足利学校之护持者。'), tech=TECH,
                     gov=D_('Succession disputes (1510–1512, 1531) and strong retainers.', '家督之争（1510—1512、1531年）与强臣。'),
                     soc=C_('Ordinary for the Kantō of its time.', '与当时关东相当。'))])
    o_end = S['ogigayatsu'][1]
    M(ph['ogigayatsu'][0], 5, 1475, 0.12, 1475, 'Estimate at 1475: Sagami and southern Musashi with Kawagoe, Edo and Iwatsuki (about 5 thousand km²).'
      + PE.format(d=24), '1475年之估计：相模及武藏南部并河越、江户、岩付（约5000平方公里）。' + PZ.format(d=24), SRC_U)
    M(ph['ogigayatsu'][1], 4, 1500, 0.11, 1500, 'Estimate at 1500: central Musashi and eastern Sagami after the Chōkyō war (about 4 thousand km²).'
      + PE.format(d=27), '1500年之估计：长享之乱后之武藏中部与相模东部（约4000平方公里）。' + PZ.format(d=27), SRC_U)
    rate(OGI, [dict(econ=C_('Revenue of Sagami and the Musashi castles.', '相模及武藏诸城之收入。'),
                    mil=B_('Ōta Dōkan built Edo and Kawagoe and won the Kageharu war.', '太田道灌筑江户、河越，平景春之乱。'),
                    cult=C_('Dōkan\'s Edo with its poets and monks.', '道灌之江户，诗僧往来。'), tech=TECH,
                    gov=C_('Shugo house run through the Ōta stewards.', '守护家借太田家宰治理。'),
                    soc=C_('Ordinary for the Kantō of its time.', '与当时关东相当。')),
               dict(econ=C_('Musashi revenues, shrinking under Hōjō attack.', '武藏收入，受北条攻掠日减。'),
                    mil=D_('Lost Sagami, Edo and Kawagoe; destroyed at Kawagoe.' if GATE else 'Lost the Chōkyō war and then Sagami.',
                           '失相模、江户、河越；亡于河越。' if GATE else '败于长享之乱，继失相模。'),
                    cult=C_('No lasting works after Dōkan.', '道灌后无传世之作。'), tech=TECH,
                    gov=D_('Weak heads after Dōkan\'s murder.', '道灌被杀后家主孱弱。'),
                    soc=C_('Ordinary for the Kantō of its time.', '与当时关东相当。'))])
hp = ph['hojo']
M(hp[0], 4, 1520, 0.1, 1520, 'Estimate at 1520: Izu and Sagami (about 4 thousand km²).' + PE.format(d=25), '1520年之估计：伊豆、相模（约4000平方公里）。' + PZ.format(d=25), SRC_H)
M(hp[1], 13, 1540, 0.45, 1540, 'Estimate at 1540: Izu, Sagami, most of Musashi and eastern Suruga after Kōnodai (about 13 thousand km²).' + PE.format(d=35),
  '1540年之估计：国府台后之伊豆、相模、武藏大部及骏河东部（约1.3万平方公里）。' + PZ.format(d=35), SRC_H)
M(hp[2], 24, 1586, 1.05, 1586, 'Estimate at 1586: Izu, Sagami, Musashi, Shimōsa, northern Kazusa, southern Kōzuke, western Shimotsuke and parts of '
  'Suruga and Hitachi (Sekai daihyakka; about 24 thousand km²).' + PE.format(d=45), '1586年之估计：伊豆、相模、武藏、下总、上总北部、上野南部、下野西部及骏河、常陆之一部'
  '（《世界大百科事典》；约2.4万平方公里）。' + PZ.format(d=45), SRC_H)
rate(HOJO, [dict(econ=C_('Izu and Sagami revenues under a lowered land tax.', '减租后之伊豆、相模收入。'),
                 mil=C_('Took Izu, Odawara and Sagami from older houses.', '自旧族手中取伊豆、小田原、相模。'),
                 cult=C_('No lasting works yet.', '尚无传世之作。'), tech=TECH,
                 gov=B_('Early land surveys and the tiger seal (1518) for deeds.', '早期检地与虎印判（1518年）。'),
                 soc=C_('Ordinary for the Kantō of its time.', '与当时关东相当。')),
            dict(econ=C_('Musashi added; Odawara\'s markets grew.', '增领武藏；小田原市町渐兴。'),
                 mil=B_('Took Edo and Kawagoe; won at Kōnodai and Kawagoe.', '取江户、河越；胜于国府台、河越。'),
                 cult=C_('Rebuilt the Tsurugaoka Hachimangū (1532–1540).', '重建鹤冈八幡宫（1532—1540年）。'), tech=TECH,
                 gov=B_('Cadastral surveys and seal-based administration across Musashi.', '于武藏推行检地与印判行政。'),
                 soc=C_('Ordinary for the Kantō of its time.', '与当时关东相当。')),
            dict(econ=B_('Tax reform (1550), standard measures and Odawara\'s castle town.', '税制改革（1550年）、统一量制与小田原城下町。'),
                 mil=B_('Repelled Kenshin (1561) and Shingen (1569); held the Kantō.', '击退谦信（1561年）、信玄（1569年）；据有关东。'),
                 cult=C_('Odawara attracted Kyoto craftsmen and tea masters.', '小田原吸引京都工匠与茶人。'), tech=TECH_G,
                 gov=B_('The 1559 register of retainers\' fiefs and branch castles.', '1559年所领役帐与支城体制。'),
                 soc=C_('Villages protected by edicts against arbitrary levies.', '以法令保护村落免于滥征。'))])
ip = ph['imagawa']
M(ip[0], 7, 1520, 0.19, 1520, 'Estimate at 1520: Suruga and Tōtōmi (about 7 thousand km²).' + PE.format(d=27), '1520年之估计：骏河、远江（约7000平方公里）。' + PZ.format(d=27), SRC_I)
M(ip[1], 11, 1555, 0.4, 1555, 'Estimate at 1555: Suruga, Tōtōmi and Mikawa (about 11 thousand km²).' + PE.format(d=36), '1555年之估计：骏河、远江、三河（约1.1万平方公里）。'
  + PZ.format(d=36), SRC_I)
rate(IMA, [dict(econ=C_('Abe gold mines and Sunpu\'s markets.', '安倍金山与骏府市町。'),
                mil=C_('Conquered Tōtōmi; raids into Kai and Mikawa.', '平远江；侵扰甲斐、三河。'),
                cult=C_('Sunpu hosted Kyoto courtiers and poets.', '骏府接纳京都公卿与歌人。'), tech=TECH,
                gov=B_('The Imagawa kana mokuroku (1526), an early domain code.', '《今川假名目录》（1526年），早期分国法。'),
                soc=C_('Ordinary for Japan of its time.', '与当时日本相当。')),
           dict(econ=C_('Three provinces\' revenues and the Tōkaidō trade.', '三国收入与东海道商贸。'),
                mil=C_('Ruled Mikawa; destroyed at Okehazama (1560).', '领三河；败亡于桶狭间（1560年）。'),
                cult=C_('Sunpu\'s court culture; Yoshimoto\'s linked verse.', '骏府之公家文化；义元之连歌。'), tech=TECH,
                gov=B_('Additions to the kana mokuroku (1553).', '《假名目录追加》（1553年）。'),
                soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))])
tp = ph['takeda']
if GATE:
    M(tp[0], 4.5, 1530, 0.11, 1530, 'Estimate at 1530: Kai (about 4.5 thousand km²).' + PE.format(d=24), '1530年之估计：甲斐（约4500平方公里）。' + PZ.format(d=24), SRC_T)
M(tp[-1], 26, 1572, 0.8, 1572, 'Estimate at 1572: Kai, Shinano, Suruga, western Kōzuke and border lands of Hida, Tōtōmi and Mikawa (about 26 thousand '
  'km²).' + PE.format(d=31), '1572年之估计：甲斐、信浓、骏河、西上野及飞驒、远江、三河之边地（约2.6万平方公里）。' + PZ.format(d=31), SRC_T)
G_T1 = dict(econ=C_('Kai\'s farms and gold under constant war.', '战事不断中之甲斐农田与金矿。'),
            mil=C_('Unified Kai against kin and neighbours.', '平定宗族与邻国，统一甲斐。'),
            cult=C_('No lasting works.', '无传世之作。'), tech=TECH,
            gov=C_('Moved the seat to Kōfu (1519) and gathered vassals there.', '移驻甲府（1519年），聚家臣于城下。'),
            soc=D_('Famine and heavy levies; Nobutora expelled (1541).', '饥荒与重役；信虎被逐（1541年）。'))
G_T2 = dict(econ=B_('Kai gold, Kōshū coinage and river levees.', '甲斐金矿、甲州金与治水堤防。'),
            mil=B_('Conquered Shinano; won Mikatagahara (1573).', '平信浓；胜于三方原（1573年）。'),
            cult=C_('Erin-ji and the Shingen legend later; no lasting works.', '惠林寺；无传世之作。'), tech=TECH_G,
            gov=B_('The Kōshū hatto no shidai (1547) and district lords.', '《甲州法度之次第》（1547年）与地方城代。'),
            soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))
rate(TAK, [G_T1, G_T2] if GATE else [G_T2])
if ECH:
    epp = ph['echigo']
    if GATE:
        M(epp[0], 13, 1530, 0.3, 1530, 'Estimate at 1530: Echigo with the Shinkawa district of Etchū (about 13 thousand km²).' + PE.format(d=23),
          '1530年之估计：越后并越中新川郡（约1.3万平方公里）。' + PZ.format(d=23), SRC_E)
    M(epp[-1], 19, 1577, 0.6, 1577, 'Estimate at 1577: Echigo, Etchū, Noto, northern Kaga and Numata in Kōzuke (about 19 thousand km²).' + PE.format(d=32),
      '1577年之估计：越后、越中、能登、加贺北部及上野沼田（约1.9万平方公里）。' + PZ.format(d=32), SRC_E)
    G_E1 = dict(econ=C_('Aoso fibre and the Naoetsu port trade.', '青苎与直江津港之商贸。'),
                mil=C_('Overthrew the shugo and killed the Kantō kanrei (1510).', '逐守护，杀关东管领（1510年）。'),
                cult=C_('No lasting works.', '无传世之作。'), tech=TECH,
                gov=C_('A shugodai ruling through a puppet shugo.', '守护代借傀儡守护统治。'),
                soc=C_('Kokujin revolts and civil war in Echigo.', '越后国人叛乱与内战。'))
    G_E2 = dict(econ=C_('Aoso trade and the Kashiwazaki and Naoetsu ports.', '青苎贸易与柏崎、直江津港。'),
                mil=B_('Kenshin\'s campaigns from the Kantō to Kaga; Tedorigawa (1577).', '谦信转战关东至加贺；手取川（1577年）。'),
                cult=C_('Kenshin\'s Buddhist piety and Kasugayama\'s temples.', '谦信之佛教信仰与春日山寺院。'), tech=TECH_G,
                gov=C_('Kanrei title over strong kokujin; civil war after 1578.', '以管领之名统强势国人；1578年后内战。'),
                soc=C_('Ordinary for Japan of its time.', '与当时日本相当。'))
    rate(ECHI, [G_E1, G_E2] if GATE else [G_E2])

# ================================================================== 10. Records (eastern and central screen)
FIL = 'filter'
def nip(name_en, name_zh, s, e, why_en, why_zh, src=W + ';' + K['clans'], outcome=FIL, rel=MURO, nipponica=False):
    if nipponica and SW['D1'] == 'b':
        outcome = 'defer'
        why_en = ('S123 D1 b: named by Nipponica among the representative sengoku daimyō (F2(b) list), so admitted to the tests; to be treated in a later '
                  'G6 batch. ' + why_en)
        why_zh = 'S123 D1 b：Nipponica列为代表性战国大名（F2(b)名单），故准入检验；留待G6后续批次处理。' + why_zh
        src = src + ';' + K['sengoku']
    X(name_en=name_en, name_zh=name_zh, start=s, end=e, outcome=outcome, related_polity_id=rel, source=src, reason_en=why_en, reason_zh=why_zh)


if not UES:
    X(name_en='Yamanouchi Uesugi', name_zh='山内上杉氏', start=1455, end=1552, outcome='i1', related_polity_id=MURO, source=SRC_U,
      reason_en='S123 D3 b: the Kantō kanrei house, shugo of Kōzuke, Musashi and Izu, which fought the Koga kubō as the shogunate\'s deputy; the kanrei '
                'office was filled by the shogunate until 1510 (jawiki "関東管領"); recorded as the shogunate\'s Kantō organ, not a polity of its own (I1).',
      reason_zh='S123 D3 b：关东管领家，兼上野、武藏、伊豆守护，作为幕府之代理与古河公方相战；管领一职至1510年由幕府任命（日文维基“関東管領”）；视为幕府之关东机构，非自成政权（I1）。')
    X(name_en='Ōgigayatsu Uesugi', name_zh='扇谷上杉氏', start=1455, end=1546, outcome='i1', related_polity_id=MURO, source=SRC_U,
      reason_en='S123 D3 b: shugo of Sagami by shogunal appointment and the Yamanouchi\'s junior partner against the Koga kubō; recorded with the '
                'Yamanouchi as part of the shogunate\'s Kantō side (I1).',
      reason_zh='S123 D3 b：由幕府任相模守护，为山内氏抗古河公方之副手；与山内氏同视为幕府关东一方之组成部分（I1）。')
if not ECH:
    X(name_en='Nagao–Uesugi of Echigo', name_zh='越后长尾·上杉氏', start=1507, end=1586, outcome=FIL, related_polity_id=MURO, source=SRC_E,
      reason_en='S123 D4 b: Echigo, one large province, from Nagao Tamekage\'s coup (1507) to Kagekatsu\'s submission (1586); lords and lands beyond '
                'Echigo only from Kenshin\'s Kantō campaign (1560), about 26 years with heavy losses in the Kantō after 1569, so F3 is taken as '
                'not passed.',
      reason_zh='S123 D4 b：越后一大国，自长尾为景之乱（1507年）至景胜臣服（1586年）；越后以外之豪族与土地仅自谦信入关东（1560年）起，约26年，且1569年后关东多失，故视为未达F3。')
nip('Horigoe kubō', '堀越公方', 1458, 1491, 'The shogun\'s brother Ashikaga Masatomo, sent as a new kubō (1458) "as the shogunate\'s organ for ruling the '
    'east", could not enter Kamakura and stayed at Horigoe in Izu; after the 1483 peace he held Izu only; his heir Chachamaru was destroyed by Ise '
    'Sōzui (1491 or 1493; Nipponica "Horigoe kubō"). A shogunal office, not a polity (I1).', '将军之弟足利政知作为新公方东下（1458年），为“幕府之东国支配机关”，'
    '不得入镰仓而驻伊豆堀越；1483年和议后仅领伊豆；其子茶茶丸为伊势宗瑞所灭（1491年或1493年；Nipponica“堀越公方”）。为幕府之职，非政权（I1）。', outcome='i1')
nip('Oyumi kubō', '小弓公方', 1517, 1538, 'Ashikaga Yoshiaki, brother of the Koga kubō Takamoto, set himself up at Oyumi in Shimōsa (1517) with the Mariyatsu '
    'Takeda and Satomi and held parts of Shimōsa and Kazusa until he fell at Kōnodai (1538; Sekai daihyakka "Ashikaga Yoshiaki"). About 21 years '
    'with allied lords: under the 25 years of F3.', '古河公方高基之弟足利义明得真里谷武田、里见之助，据下总小弓（1517年），领下总、上总之一部，至1538年败死国府台'
    '（《世界大百科事典》“足利义明”）。率同盟豪族约21年：未达F3之25年。', rel=KOGA)
nip('Satake', '佐竹氏', 1504, 1590, 'Shugo of Hitachi; Yoshiatsu (Yoshikiyo) retook Ōta (1504) and united the seven northern districts; Yoshiaki and '
    'Yoshishige pressed into central and southern Hitachi and southern Mutsu, but were checked by the Hōjō and the Date (Nipponica "Satake-shi"). '
    'Lands beyond Hitachi held only briefly from the 1570s, and the eastern lords allied with them were partners, not dependants: under F3.',
    '常陆守护；义舜收复太田（1504年），统一奥七郡；义昭、义重向常陆中南部及陆奥南部扩张，为北条、伊达所阻（Nipponica“佐竹氏”）。越出常陆之地仅自1570年代短暂据有，'
    '东方诸将为盟友而非从属：未达F3。')
nip('Utsunomiya', '宇都宫氏', 1455, 1590, 'An old house of Shimotsuke, one of the Kantō eight houses under the kubō; in the Sengoku period it fought within '
    'Shimotsuke and leaned on the Satake against the Hōjō (Nipponica "Utsunomiya-shi"). Part of one province: under F3.',
    '下野旧族，公方麾下关东八家之一；战国时于下野内争战，依佐竹以抗北条（Nipponica“宇都宫氏”）。仅领一国之一部：未达F3。')
nip('Yūki (Shimōsa)', '结城氏（下总）', 1449, 1590, 'Revived by Shigetomo with the kubō (1449); Masatomo and Masakatsu (the Yūki-shi shin-hatto, 1556) '
    'strengthened the house within Shimōsa; Harutomo kept it between the Hōjō and the Uesugi (Nipponica "Yūki-shi"). Part of one province: under F3.',
    '1449年随公方复兴；政朝、政胜（《结城氏新法度》，1556年）于下总内巩固家业；晴朝周旋于北条、上杉之间（Nipponica“结城氏”）。仅领一国之一部：未达F3。')
nip('Chiba', '千叶氏', 1455, 1590, 'Shugo of Shimōsa and the chief support of the Koga kubō, split in the mid-15th century and pressed by the Hōjō and '
    'Satomi; under the Hōjō from the 1560s (Nipponica "Chiba-shi"). Part of one province: under F3.', '下总守护、古河公方之最大支柱，15世纪中叶分裂，受北条、里见压迫；'
    '1560年代起从属北条（Nipponica“千叶氏”）。仅领一国之一部：未达F3。')
nip('Ashina', '芦名氏', 1450, 1589, 'Lords of Aizu, at their height under Moriuji in the later 16th century, holding the Itō of Asaka, the Hatakeyama of '
    'Adachi and the Nikaidō of Iwase as dependants; destroyed by Date Masamune at Suriagehara (1589; Nipponica "Ashina-shi"). Dependants for about '
    'twenty years (c. 1560–1580): under F3.', '会津领主，16世纪后半盛氏时最盛，以安积伊东、安达畠山、岩濑二阶堂为从属；1589年于摺上原为伊达政宗所灭（Nipponica“芦名氏”）。'
    '有从属约二十年（约1560—1580年）：未达F3。')
nip('Mogami', '最上氏', 1514, 1590, 'The Ushū tandai house of Yamagata, weak until Yoshiaki (from 1571) cleared his kin and took Shōnai; the large domain '
    'dates from the 1580s and from Tokugawa grants after 1600 (Nipponica "Mogami-shi"). Under F3.', '山形羽州探题家，至义光（1571年起）扫除一族、进取庄内前势弱；'
    '大领国始于1580年代及1600年后德川之封（Nipponica“最上氏”）。未达F3。')
nip('Nanbu', '南部氏', 1450, 1590, 'The Sannohe Nanbu led a league of kin houses (Hachinohe, Kunohe) across northern Mutsu and fought the Akita, Asari and '
    'Onodera; Iwate, Shiwa and Hienuki were taken only in the 1580s, and the kin houses kept their own castles until Kunohe Masazane\'s revolt (1591; '
    'Nipponica "Nanbu-shi"). One region of northern Mutsu with lands beyond it for under 25 years: under F3.', '三户南部氏统率八户、九户等一族，势及陆奥北部，与秋田、浅利、'
    '小野寺相争；岩手、斯波、稗贯仅于1580年代取得，一族各据其城至九户政实之乱（1591年；Nipponica“南部氏”）。领陆奥北部一隅，越出之地不足25年：未达F3。')
nip('Satomi', '里见氏', 1500, 1590, 'Lords of Awa who moved into Kazusa (Kururi from about 1552) and fought the Hōjō at Kōnodai (1538, 1564; Nipponica '
    '"Satomi-shi"): Awa with much of Kazusa for about forty years may pass F3; tested with the other doubtful eastern case (Date) in G6b.',
    '安房领主，进出上总（约1552年起据久留里），1538、1564年两度与北条战于国府台（Nipponica“里见氏”）：领安房及上总大部约四十年，或合F3；与另一存疑之东国案例（伊达）一并于G6b检验。',
    outcome='defer')
nip('Date', '伊达氏', 1500, 1590, 'Lords of Date, Shinobu and many districts of Mutsu with Okitama in Dewa since the early 15th century; Tanemune shugo of '
    'Mutsu (1522) and author of the Jinkaishū, Harumune Ōshū tandai, Masamune conqueror of the Sendō and Aizu (Nipponica "Date-shi"). Lands across two '
    'provinces and dependants for long periods may pass F3: tested in G6b.', '15世纪初以来领陆奥伊达、信夫等诸郡及出羽置赐；稙宗任陆奥守护（1522年）并定《尘芥集》，'
    '晴宗任奥州探题，政宗取仙道诸郡与会津（Nipponica“伊达氏”）。跨两国领地与长期从属或合F3：于G6b检验。', outcome='defer')
nip('Asakura', '朝仓氏', 1471, 1573, 'Asakura Takakage took Echizen from his lords the Shiba in the Ōnin War (from 1471) and five generations ruled it for a '
    'century, with a famous house code; they intervened in neighbouring Wakasa and Kaga but held Echizen alone; destroyed by Oda Nobunaga (1573; '
    'Nipponica "Asakura-shi"). One province: under F3.', '朝仓孝景于应仁之乱中夺主家斯波氏之越前（1471年起），五代治越前百余年，有著名家训；干预邻国若狭、加贺而仅有越前；'
    '1573年为织田信长所灭（Nipponica“朝仓氏”）。仅领一国：未达F3。', nipponica=True)
nip('Asai', '浅井氏', 1523, 1573, 'Retainers of the Kyōgoku who expelled their lord (1523) and ruled northern Ōmi for three generations; destroyed by Oda '
    'Nobunaga at Odani (1573; Nipponica "Asai-shi"). Half a province: under F3.', '京极氏被官，1523年逐其主，三代治北近江；1573年于小谷为织田信长所灭（Nipponica“浅井氏”）。'
    '仅领半国：未达F3。', nipponica=True)
nip('Rokkaku', '六角氏', 1487, 1568, 'Shugo of southern Ōmi who withstood two shogunal campaigns (1487, 1491) and sheltered the exiled shoguns; driven out '
    'by Oda Nobunaga (1568; Nipponica "Rokkaku-shi"). Half a province: under F3.', '南近江守护，抗幕府两度征讨（1487、1491年），庇护流亡将军；1568年为织田信长所逐'
    '（Nipponica“六角氏”）。仅领半国：未达F3。', nipponica=True)
nip('Hatakeyama (Noto)', '畠山氏（能登）', 1467, 1577, 'The Noto branch of the Hatakeyama, shugo of Noto, one of the former shugo houses Nipponica names as '
    'remaking their domains; weakened by its senior retainers and destroyed when Uesugi Kenshin took Nanao (1577). One province: under F3.',
    '畠山氏能登支流，能登守护，Nipponica所举重整领国之旧守护家之一；为重臣所制，1577年上杉谦信取七尾而亡。仅领一国：未达F3。', src=W + ';' + K['sengoku'], nipponica=True)
nip('Kitabatake', '北畠氏', 1467, 1576, 'The Ise kokushi house of the Southern Court, holding southern Ise until Oda Nobunaga took it over (1569, '
    'destroyed 1576; Nipponica "Kitabatake-shi"). Part of one province: under F3.', '南朝伊势国司家，据南伊势，至织田信长并吞（1569年，1576年灭；Nipponica“北畠氏”）。'
    '仅领一国之一部：未达F3。')
nip('Toki', '土岐氏', 1467, 1552, 'Shugo of Mino, torn by its retainers\' wars until Saitō Dōsan drove out Toki Yorinori (1552; Nipponica "Toki-shi"). '
    'One province: under F3.', '美浓守护，家臣内争不断，1552年土岐赖艺为斋藤道三所逐（Nipponica“土岐氏”）。仅领一国：未达F3。')
nip('Saitō (Mino)', '斋藤氏（美浓）', 1542, 1567, 'Saitō Dōsan, a newcomer, took Mino from the Toki (1542–1552); his son Yoshitatsu and grandson '
    'Tatsuoki held it until Oda Nobunaga took Inabayama (1567; Nipponica "Sengoku daimyō" names the Saitō of Mino among the newcomers). One province '
    'for about 25 years: under F3.', '外来之斋藤道三夺土岐氏之美浓（1542—1552年）；其子义龙、孙龙兴据之，至1567年织田信长取稻叶山（Nipponica“战国大名”举美浓斋藤为外来者）。'
    '仅领一国约25年：未达F3。', src=W + ';' + K['sengoku'], nipponica=True)
nip('Matsudaira (Tokugawa)', '松平氏（德川）', 1560, 1586, 'Kokujin of Mikawa; Kiyoyasu nearly united Mikawa (1524–1535); Motoyasu (Tokugawa Ieyasu) broke '
    'from the Imagawa after Okehazama (1560), took Tōtōmi (1568–1569) and in 1582 Suruga, Kai and southern Shinano, as Oda Nobunaga\'s ally, and '
    'submitted to Hideyoshi (1586; Nipponica "Matsudaira-shi"). Beyond Mikawa for about 18 years: under F3. The Edo shogunate (P00816) is a new '
    'polity from 1600.', '三河国人；清康几统一三河（1524—1535年）；元康（德川家康）桶狭间（1560年）后脱离今川，取远江（1568—1569年），1582年取骏河、甲斐、南信浓，为织田信长之盟友，'
    '1586年臣服秀吉（Nipponica“松平氏”）。越出三河约18年：未达F3。江户幕府（P00816）自1600年为新政权。', nipponica=True)
nip('Oda (Owari)', '织田氏（尾张）', 1555, 1573, 'Oda Nobunaga united Owari (from 1555, Kiyosu), took Mino (1567) and entered Kyoto (1568) (Nipponica '
    '"Oda-shi"); his regime from 1573 is the Azuchi–Momoyama polity (P00807), whose span note records the nominal start 1568. Before 1573 one '
    'province, then two for six years: under F3.', '织田信长统一尾张（1555年起据清洲），取美浓（1567年），上洛（1568年）（Nipponica“织田氏”）；1573年起之政权即安土桃山政权（P00807），'
    '其时段注记名义起始1568年。1573年前领一国，后二国六年：未达F3。', rel=AZUCHI, nipponica=True)
nip('Kaga ikki', '加贺一向一揆', 1488, 1580, 'The Ikkō league that drove out the shugo Togashi Masachika (1488) and ruled Kaga under the Hongan-ji until '
    'Shibata Katsuie took Kanazawa (1580): tested with the Hongan-ji in G6b.', '一向宗一揆逐守护富樫政亲（1488年），在本愿寺下统治加贺，至1580年柴田胜家取金泽：与本愿寺一并于G6b检验。',
    outcome='defer', src=W + ';' + K['sengoku'])

d.save()
