"""S126 — S3-G01-C: East Asia (G01) region close. PROPOSED 2026-11-11.
Report notes/sessions/2026-11-11-S126-G01-close.md. Template: changes/S125_G01_G6c.py.

The region checks (report §2) found a few loose ends. This script ties them up; nothing in it re-opens a batch decision.

Fixes without a switch:
  F1 Balhae P00298 -> Jeongan P01518 `succeeded_by` started 926 (Balhae's fall), outside Jeongan's span (c. 938–c. 991): the only V10 in G01.
     When a gap separates the two polities, the 36 other `succeeded_by` rows have no start; this one now has none either.
  F2 Crosswalk rows the S86 screen named but no batch wrote: Cliopatria "Li Zicheng" (1632–1644) = Great Shun P00837 (same); "Dai" (208–204 BCE)
     = Zhao Xie's kingdom, part of Zhao P00095; "Hán" (206–204 BCE) = the Eighteen Kingdoms' Hán, part of Han P00094 (Han Cheng to 206).
  F3 Shunten (screening C135, placed "S3-G01-G4 (record)") was described only in the Ryukyu span note: recorded as an `i4` exclusion,
     1187–1259, related P00710, citing Xu Baoguang's Zhongshan chuanxin lu (1721), ch. 3, which takes the line from the Chūzan seikan.
  F4 The 13 measure values marked `certain` on a Wikipedia-only source (ROC area ×4 and population 2000; Mongolia area ×4; Tamna area ×4) get
     the independent source read today: the ROC government portal (36,197 km²), the NBS communiqué on the 2000 census (22.28 M, Taiwan with
     Jinmen and Mazu, end of 2000), the CIA World Factbook (Mongolia 1,564,116 km²), Britannica (Jeju with 26 islets, 1,849 km²).

Switches (recommendation first):
  D1 'a' composite crosswalk rows for the four Cliopatria composites of East Asia, from Cliopatria's own member lists (A7 sheet `member_of`):
     (Spring and Autumn States) 14, (Warring States China) 4, (Eighteen Kingdoms) 4, (Five Dynasties and Ten Kingdoms) 16 | 'b' none (left to
     Stage 6, the maps).
  D2 'a' delete the 10 vocabulary terms that G01 batches left unused (V12) | 'b' keep them.
  D3 'a' standards v1.41 §10 S4: a decisive fact whose `source` names only enwiki/zhwiki is itself the statement "only Wikipedia was read";
     the note need not repeat it; certainty stays at most `probable`; V44 then warns only on such facts marked `certain` (applied with the
     validator change in the report §8) | 'b' keep S4 as written: append "Only Wikipedia was read" (EN/ZH) to the notes of the 21 records and
     the Wikipedia-only measure rows that lack it (V44 unchanged).

Run from the repo root:  python changes/S126_G01_close.py   then  python scripts/validate.py
"""
import csv, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S126_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S126')
DATE = '2026-11-11'
EA = 'reg.east_asia'
WIKI = {'enwiki', 'zhwiki'}

# ------------------------------------------------------------------ sources
d.add_source('zscxl3_ws', 'Xu Baoguang 徐葆光, Zhongshan chuanxin lu 中山傳信錄 (1721), ch. 3, "Zhongshan wang shixi" (the kings of Chūzan), '
             'Chinese Wikisource', 'https://zh.wikisource.org/wiki/中山傳信錄/卷三', DATE,
             'Quotes the Chūzan seikan: the Tenson line of 25 reigns over 17,802 years is passed over and the account "begins from Shunten"; '
             'Shunten acceded in the 14th year of Chunxi (1187), reigned 51 years and died in 1237; Shunba Junki followed (1238); the line ended '
             'with Gihon, who yielded to Eiso')
d.add_source('taiwan_gov', 'Government Portal of the Republic of China (Taiwan), "About Taiwan": "The total area of Taiwan and its outlying islands is '
             'around 36,197 square kilometers"; the same figure in Ministry of Foreign Affairs, Taiwan at a Glance 2023–2024',
             'https://www.taiwan.gov.tw/about.php', DATE, 'Read through the search extracts of the portal and the MOFA booklet')
d.add_source('nbs_census2000', 'National Bureau of Statistics of China, Communiqué on Major Figures of the 2000 Population Census (No. 1), 28 March '
             '2001: the population of Taiwan with Jinmen, Mazu and a few other islands was 22.28 million at the end of December 2000, as '
             'released by the Taiwan authorities', 'https://www.stats.gov.cn/english/NewsEvents/200204/t20020423_25982.html', DATE,
             'Read through the search extract of the NBS page')
d.add_source('cia_wfb_mng', 'Central Intelligence Agency, The World Factbook, "Mongolia": area total 1,564,116 sq km (land 1,553,556, water '
             '10,560)', 'https://www.cia.gov/the-world-factbook/countries/mongolia/summaries', DATE,
             'Read through the CIA page and its 2021–2023 archive copies')

# ------------------------------------------------------------------ F1 Balhae -> Jeongan
r = next(x for x in d.t['relations'] if (x['from_id'], x['to_id'], x['type']) == ('P00298', 'P01518', 'succeeded_by'))
keep = dict(r)
d.delete_relation('P00298', 'P01518', 'succeeded_by', '926', reason='S126 F1: re-entered without a start, as the other successions across a gap (V10)',
                  source=keep['source'])
d.add_relation('P00298', 'P01518', 'succeeded_by', start='', certainty=keep['certainty'], source=keep['source'],
               note_en=keep['note_en'], note_zh=keep['note_zh'])

# ------------------------------------------------------------------ F2 crosswalk rows named in S86
d.set_crosswalk('P00837', 'Li Zicheng', relation='same', wikidata='Q333567',
                note_en='Snapshots 1632–1644: Li Zicheng\'s regime, which proclaimed Great Shun in 1644 (Cliopatria names it after him; its Wikidata '
                        'item is the person)',
                note_zh='快照为1632—1644年：李自成之政权，1644年建号大顺（Cliopatria以其人名之；其Wikidata条目为人物）', source='cliopatria')
d.set_crosswalk('P00095', 'Dai', relation='part', wikidata='Q5349053',
                note_en='One of the Eighteen Kingdoms, 208–204 BCE: Zhao Xie\'s restored kingdom, King of Dai 206–205 BCE (see the "Zhao" row); its '
                        'Wikidata item is the Eighteen Kingdoms',
                note_zh='十八国之一，前208—前204年：赵歇复国之赵，前206—前205年为代王（见“Zhao”行）；其Wikidata条目为十八国', source='cliopatria')
d.set_crosswalk('P00094', 'Hán', relation='part', wikidata='Q5349053',
                note_en='Hán of the Eighteen Kingdoms, 206–204 BCE: Han Cheng\'s restored kingdom to his death (206 BCE); Zheng Chang and Han Wang Xin, '
                        'who followed, were appointees of Xiang Yu and Liu Bang',
                note_zh='十八国之韩，前206—前204年：韩成复国之韩至其死（前206年）；继之之郑昌、韩王信乃项羽、刘邦所立', source='cliopatria')

# ------------------------------------------------------------------ F3 Shunten
d.add_exclusion(name_en='Shunten dynasty', name_zh='舜天王统', start=1187, end=1259, start_precision='circa', end_precision='circa',
                region_id=EA, outcome='i4', related_polity_id='P00710', source='zscxl3_ws;enwiki',
                reason_en='Shunten, Shunba Junki and Gihon of Urasoe are known only from the royal chronicles, beginning with the Chūzan seikan (1650), '
                          'which made Shunten a son of Minamoto no Tametomo; Xu Baoguang\'s Zhongshan chuanxin lu (1721, ch. 3) gives the line from the '
                          'Seikan (Shunten 1187–1237, then Shunba Junki, then Gihon, who yielded to Eiso). No contemporary record names a ruler of '
                          'Okinawa before the Ming record of Satto (1372), so the line is legendary (I4); the Ryukyu Kingdom (P00710) starts with '
                          'Satto, and its span note names Shunten and Eiso as legendary (screening C135). Dates are the chronicles\'.',
                reason_zh='舜天、舜马顺熙、义本三代仅见于王府史书，始于《中山世鉴》（1650年），其以舜天为源为朝之子；徐葆光《中山传信录》（1721年，卷三）'
                          '据《世鉴》列其世系（舜天1187—1237年，次舜马顺熙，次义本，禅位于英祖）。1372年明朝记载察度之前，无同时代记录载冲绳之君，'
                          '故此王统属传说（I4）；琉球国（P00710）始于察度，其时段注释已称舜天、英祖为传说（筛选C135）。年代取史书所载。')

# ------------------------------------------------------------------ F4 measures marked certain on Wikipedia alone
for sc in ('P01139-01', 'P01139-03', 'P01139-04', 'P01139-05'):
    d.set_measure(sc, area_source='enwiki;taiwan_gov', source='taiwan_gov',
                  reason='S126 F4: the official area read on the government portal (36,197 km²)')
d.set_measure('P01139-03', population_source='enwiki;nbs_census2000', source='nbs_census2000',
              reason='S126 F4: 22.28 M at the end of 2000 (NBS communiqué, as released by the Taiwan authorities)')
for sc in ('P01329-01', 'P01329-04', 'P01329-05', 'P01329-06'):
    d.set_measure(sc, area_source='enwiki;cia_wfb_mng', source='cia_wfb_mng',
                  reason='S126 F4: 1,564,116 km² (CIA World Factbook)')
for sc in ('P01471-01', 'P01471-02', 'P01471-03', 'P01471-04'):
    d.set_measure(sc, area_source='enwiki;britannica', source='britannica',
                  reason='S126 F4: Britannica "Jeju Island": 1,849 km² with 26 small associated islands')

# ------------------------------------------------------------------ D1 composite crosswalk rows (Cliopatria member lists)
if SW['D1'] == 'a':
    COMP = {
        '(Spring and Autumn States)': ('Q185047', -750, -481, '春秋诸国', [
            ('P00050', 'Jin'), ('P00044', 'Chu'), ('P00060', 'Qin'), ('P00045', 'Qi'), ('P00053', 'Song'), ('P00046', 'Chen'), ('P00052', 'Wey'),
            ('P00051', 'Cao'), ('P00049', 'Lu'), ('P00065', 'Zheng'), ('P00047', 'Cai'), ('P00048', 'Yan'), ('P00067', 'Later Zhou'),
            ('P00039', 'Wu')]),
        '(Warring States China)': ('Q185063', -480, -219, '战国', [
            ('P00095', 'Zhao'), ('P00096', 'Wei'), ('P00094', 'Han'), ('P01437', 'Zhongshan')]),
        '(Eighteen Kingdoms)': ('Q5349053', -208, -204, '十八国', [
            ('P00121', 'Western Chu'), ('P00095', 'Dai'), ('P00094', 'Hán'), ('P00060', 'Zhai')]),
        '(Five Dynasties and Ten Kingdoms)': ('Q242115', 911, 979, '五代十国', [
            ('P00366', 'Yan Kingdom'), ('P00384', 'Min'), ('P00408', 'Later Jin'), ('P00391', 'Southern Han'), ('P00380', 'Former Shu'),
            ('P00379', 'Later Liang Dynasty'), ('P00382', 'Wuyue'), ('P00381', 'Southern Chu'), ('P00378', 'Southern Wu'), ('P00376', 'Qi Kingdom'),
            ('P00395', 'Later Tang'), ('P00396', 'Jingnan'), ('P00405', 'Later Shu'), ('P00414', 'Later Han'), ('P00410', 'Southern Tang'),
            ('P00423', 'Northern Han')]),
    }
    def yr(y):
        return f'{-y} BCE' if y < 0 else str(y)
    def yz(y):
        return f'前{-y}' if y < 0 else str(y)
    EXTRA = {('P00067', '(Spring and Autumn States)'): ('; Cliopatria\'s mislabelled "Later Zhou" polygon of 750 BCE onward is the Eastern Zhou '
                                                       'royal domain', '；Cliopatria误标为“Later Zhou”之前750年起多边形即东周王畿'),
             ('P00060', '(Eighteen Kingdoms)'): ('; only the 208–207 BCE "Zhai" feature, the Qin remnant (see the "Zhai" row)',
                                                 '；仅前208—前207年之“Zhai”特征，即秦之残余（见“Zhai”行）'),
             ('P00395', '(Five Dynasties and Ten Kingdoms)'): ('; also through "Former Jin" (922–925)', '；亦经“Former Jin”（922—925年）')}
    n = 0
    for comp, (qid, a, b, zh, members) in COMP.items():
        for pid, ent in members:
            ex_en, ex_zh = EXTRA.get((pid, comp), ('', ''))
            d.set_crosswalk(pid, comp, relation='composite', wikidata=qid,
                            note_en=f'Member of the Cliopatria composite {comp[1:-1]}, {yr(a)}–{yr(b)}, through its entity "{ent}"{ex_en}',
                            note_zh=f'Cliopatria复合体“{zh}”（{yz(a)}—{yz(b)}年）之成员，经其实体“{ent}”{ex_zh}', source='cliopatria')
            n += 1
    print(f'S126 D1 a: {n} composite crosswalk rows')

# ------------------------------------------------------------------ D2 vocabulary left unused by the G01 batches
if SW['D2'] == 'a':
    for vocab, tid, why in (
            ('languages', 'lang.balhae', 'Balhae rows re-coded in S96'),
            ('languages', 'lang.tibetic', 'placeholder group, re-coded to Old/Classical Tibetan in S101'),
            ('languages', 'lang.wu_chinese', 'rows re-coded in S97'),
            ('languages', 'lang.xiang_chinese', 'rows re-coded in S97'),
            ('places', 'place.jingzhou', 'capital row replaced in S97'),
            ('places', 'place.khovd', 'capital row replaced in S99'),
            ('titles', 'title.sessei', 'ruler rows removed in S100'),
            ('titles', 'title.kalon_tripa', 'ruler rows re-titled in S101'),
            ('titles', 'title.general_secretary_of_cpk_chaoxiangongchandangzhongyangzongshuji', 'duplicate migration id, rows re-titled in S102'),
            ('titles', 'title.chairman_of_cmc', 'ruler rows re-titled in S102')):
        d.delete_term(vocab, tid, reason=f'S126 D2 a: unused since the G01 batches ({why}); V12', source='enwiki')

# ------------------------------------------------------------------ D3 b: S4 notes kept as written
if SW['D3'] == 'b':
    SENT_EN, SENT_ZH = ' Only Wikipedia was read for this record.', '此条仅读维基百科。'
    DECISIVE = {'set_span', 'add_span', 'add_gap', 'add_polity', 'add_exclusion', 'set_exclusion'}
    PAT = re.compile(r'only Wikipedia', re.I)
    spans, excl = set(), set()
    with open('changes/log.csv', encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            m = re.match(r'S(\d+)', r['session'] or '')
            if not m or int(m.group(1)) < 85 or r['op'] not in DECISIVE or not r['source'] or not set(r['source'].split(';')) <= WIKI:
                continue
            (excl if r['op'] in ('add_exclusion', 'set_exclusion') else spans).add(r['ids'])
    ns = nx = nm = 0
    for key in sorted(spans):
        pid, _, no = key.partition('#')
        for s in [x for x in d.spans(pid) if not no or x['span_no'] == no]:
            if set(s['source'].split(';')) <= WIKI and not PAT.search(s['note_en']):
                d.set_span(pid, int(s['span_no']), source=s['source'], note_en=s['note_en'] + SENT_EN, note_zh=s['note_zh'] + SENT_ZH)
                ns += 1
    for xid in sorted(excl):
        x = next((e for e in d.t['exclusions'] if e['exclusion_id'] == xid), None)
        if x and set(x['source'].split(';')) <= WIKI and not PAT.search(x['reason_en']):
            d.set_exclusion(xid, source=x['source'], reason='S126 D3 b: §10 S4 statement added',
                            reason_en=x['reason_en'].rstrip() + SENT_EN, reason_zh=x['reason_zh'] + SENT_ZH)
            nx += 1
    for m_ in d.t['measures']:
        kinds = [k for k in ('area', 'population') if m_[f'{k}_method'] not in ('', 'legacy') and m_[f'{k}_source']
                 and set(m_[f'{k}_source'].split(';')) <= WIKI]
        if kinds and not PAT.search(m_['note_en']):
            en = ' ' + ' '.join(f'{k.capitalize()}: only Wikipedia was read.' for k in kinds)
            zh = ''.join(('面积' if k == 'area' else '人口') + '：仅读维基百科。' for k in kinds)
            d.set_measure(m_['scope_id'], note_en=m_['note_en'].rstrip() + en, note_zh=m_['note_zh'] + zh,
                          reason='S126 D3 b: §10 S4 statement added')
            nm += 1
    print(f'S126 D3 b: S4 sentence added to {ns} spans, {nx} exclusions, {nm} measure rows')

d.save()
print('S126:', SW)
