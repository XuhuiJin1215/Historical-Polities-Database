"""S64a — Kedah's start checked against the I4 case note v1.16 (proposed; S64 open question 2, Xuhui: proceed).

Kedah (P00175) started in 330 with 13 Hindu maharajas and nine sultans before the late 15th century, all taken from the
Kedah genealogies (Hikayat Merong Mahawangsa; Al-Tarikh Salasilah Negeri Kedah, 1928). enwiki: the annals give
"unreliable information"; the two genealogies disagree; the 1136 conversion is "unlikely" (an Acehnese account gives
1474) and Kedah "may have remained Hindu-Buddhist until the 15th century". One switch, set to the recommendation.

Run from the repo root:  python changes/S64a_kedah.py   then  python scripts/validate.py
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEDAH = 1474     # 1474 = first attested sultan (conversion 1474 per the Acehnese account; Sejarah Melayu; Tomé Pires), clause 2;
                 # 1136 = sultanate tradition kept (maharajas dropped); 'keep' = 330

d = Data('.', session='S64a')
W = 'enwiki'
KED = 'P00175'

TAIL_EN = ('Old Kedah (Kataha, Kalah, Kadaram), the port polity of the Bujang Valley in the 5th–11th centuries, was under Srivijaya '
           'for most of that time (Arab geographers: Kalah under al-Zabaj; Yijing, 680s) and is a Stage 7 question. Tributary to Siam '
           'with its own sultans (Rus model, S30); ends with the Siamese invasion (1821).')
TAIL_ZH = ('古吉打（羯茶、卡拉、Kadaram），5—11世纪布秧谷之港口政体，其间大多受室利佛逝节制（阿拉伯地理学家：卡拉属扎巴吉；义净，680年代），'
           '留待第7阶段。向暹罗纳贡而自有苏丹（罗斯模式，S30）；1821年暹罗入侵而止。')
TRAD_EN = ('the Hikayat Merong Mahawangsa and the Al-Tarikh Salasilah Negeri Kedah (1928) give a Hindu line from Merong Mahawangsa '
           '(dated from 330 in the official list) and a sultanate from Mudzaffar Shah I (1136); the two genealogies disagree, and '
           '1136 pre-dates the Terengganu Inscription Stone (1303), the oldest Malay Islamic inscription, by over 160 years '
           '(I4 v1.16, clause 2)')
TRAD_ZH = ('《墨荣·摩诃旺沙传》与《吉打王室世系》（1928年）载自墨荣·摩诃旺沙起之印度教王统（官方王表定于330年）及自穆扎法尔沙一世（1136年）'
           '起之苏丹国；两部世系互不一致，且1136年较马来最古伊斯兰碑铭登嘉楼石碑（1303年）早160余年（I4 v1.16第2款）')


def tidy_attributes_and_names(new_start):
    """Remove attribute and name rows that end at or before the new start; clip the rest; make survivors primary."""
    keep = []
    for r in d.t['polity_attributes']:
        if r['polity_id'] == KED and r['end'] and int(r['end']) <= new_start:
            d._note('delete_row', KED, f'polity_attributes: {json.dumps(r, ensure_ascii=False)} (before the new start {new_start})', W)
            continue
        if r['polity_id'] == KED and r['start'] and int(r['start']) < new_start:
            d._note('set_attribute', KED, f'{r["attribute"]} {r["value_id"]} start {r["start"]} -> {new_start}', W)
            r['start'] = str(new_start)
        keep.append(r)
    d.t['polity_attributes'] = keep
    for r in d.t['polity_attributes']:
        if r['polity_id'] == KED and r['attribute'] in ('language', 'religion', 'capital') and r['is_primary'] != 'true':
            d._note('set_attribute', KED, f'{r["attribute"]} {r["value_id"]} is_primary false -> true (only row left)', W)
            r['is_primary'] = 'true'
    keepn = []
    for r in d.t['polity_names']:
        if r['polity_id'] == KED and r['end'] and int(r['end']) <= new_start:
            d._note('delete_row', KED, f'polity_names: {json.dumps(r, ensure_ascii=False)} (before the new start {new_start})', W)
            continue
        if r['polity_id'] == KED and r['start'] and int(r['start']) < new_start:
            d._note('set_name', KED, f'{r["name_en"]} start {r["start"]} -> {new_start}', W)
            r['start'] = str(new_start)
        keepn.append(r)
    d.t['polity_names'] = keepn
    d._touch('polity_attributes', 'polity_names')


def drop_rulers_before(year, why):
    for r in sorted(d.rulers(KED), key=lambda r: int(r['start'])):
        if int(r['end']) <= year:
            d.delete_ruler(r['ruler_id'], source=W, reason=why)


if KEDAH == 1474:
    drop_rulers_before(1474, 'known only from the Kedah genealogies (I4 v1.16, clause 3; S64a)')
    first = next(r for r in d.rulers(KED) if r['name_en'] == 'Muhammad Jiwa Zainal Adilin I')
    d.set_ruler(first['ruler_id'], start=1474, start_precision='circa', certainty='disputed', source=W,
                reason='first attested ruler period: conversion 1474 (Acehnese account), Sejarah Melayu; reign dates from the official list')
    d.set_span(KED, 1, start=1474, start_precision='circa', certainty='disputed', source=W, drop_phases=True,
               note_en='Malay sultanate of Kedah, counted from the late 15th century: an Acehnese account (Winstedt) dates the ruler\'s '
                       'conversion to Islam to 1474, the raja of Kedah appears in the Sejarah Melayu receiving the nobat from Sultan '
                       'Mahmud of Malacca, and Tomé Pires (Suma Oriental, c. 1512–1515) describes the kingdom as a vassal of Siam. '
                       'Traditional (nominal) start: 330 — ' + TRAD_EN + '. ' + TAIL_EN +
                       ' Evidence tier A (I4 v1.24): first contemporary record c. 1512 (Tomé Pires, Suma Oriental).',
               note_zh='马来吉打苏丹国，自15世纪末起算：亚齐方面记载（温斯泰德引）定其君主改宗伊斯兰于1474年，《马来纪年》载吉打王受马六甲苏丹马哈茂德'
                       '赐诺巴特乐，托梅·皮雷斯《东方志》（约1512—1515年）述其为暹罗藩属。传统（名义）起始：330年——' + TRAD_ZH + '。' + TAIL_ZH +
                       '证据等级A（I4 v1.24）：最早同时代记载为约1512年（托梅·皮雷斯《东方志》）。')
    d.set_polity(KED, founder_en=first['name_en'], founder_zh=first['name_zh'], evidence_tier='A', source=W)
    d.set_phase(d.phases(KED)[0]['phase_id'], name_en='Malay-Islamic Sultanate between Malacca and Siam', name_zh='马六甲与暹罗之间的马来伊斯兰苏丹国',
                source=W, reason='first phase after the start moved to 1474 (S64a)')
    tidy_attributes_and_names(1474)
elif KEDAH == 1136:
    drop_rulers_before(1136, 'Hindu line known only from the Kedah genealogies and legend (I4 v1.16, clause 3; S64a)')
    d.set_span(KED, 1, start=1136, start_precision='', certainty='disputed', source=W, drop_phases=True,
               note_en='Malay sultanate of Kedah, counted from the conversion of Mudzaffar Shah I (1136) in Kedah tradition (disputed: an '
                       'Acehnese account gives 1474). Traditional (nominal) start: 330 (the Hindu line from Merong Mahawangsa in the Hikayat '
                       'Merong Mahawangsa and the Salasilah, 1928; I4 v1.16, clause 2). ' + TAIL_EN +
                       ' Evidence tier B (I4 v1.24): first contemporary record c. 1512 (Tomé Pires, Suma Oriental).',
               note_zh='马来吉打苏丹国，依吉打传统自穆扎法尔沙一世改宗（1136年）起算（有争议：亚齐方面记载作1474年）。传统（名义）起始：330年'
                       '（《墨荣·摩诃旺沙传》与《吉打王室世系》（1928年）所载自墨荣·摩诃旺沙起之印度教王统；I4 v1.16第2款）。' + TAIL_ZH +
                       '证据等级B（I4 v1.24）：最早同时代记载为约1512年（托梅·皮雷斯《东方志》）。')
    first = next(r for r in d.rulers(KED) if r['name_en'] == 'Mudzaffar Shah I')
    d.set_polity(KED, founder_en=first['name_en'], founder_zh=first['name_zh'], source=W)
    tidy_attributes_and_names(1136)

d.save()
print('S64a done; Kedah spans:', [(s['start'], s['end']) for s in d.spans(KED)], 'rulers:', len(d.rulers(KED)),
      'tier:', d.polity(KED)['evidence_tier'])
