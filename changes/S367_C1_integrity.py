"""S367 — Stage 3 close session C1: integrity and tools (S366 report §1 and §4; S366 D2 a, D6 a).
Tools changed in the same session (not by this script): scripts/validate.py (check V47 and docs/accepted-warnings.csv support),
scripts/edit_ops.py (merge() fixed for union_members, S286 §8; new set_name()), docs/schema.md v1.15, .github/workflows/validate.yml.
This script changes the data and writes docs/accepted-warnings.csv.

Checked 2026-12-02 (English Wikipedia API with redirects and pageprops; Wikidata wbgetentities; WorldStatesmen "Bhutan"):
  - the ten polities with a QID but no enwiki: every candidate title is missing or redirects to a person, history, region, rebellion or
    colonial article (Samo, History of Latvia, History of Lithuania, Dungan Revolt, Red Turban Rebellion, Boeotia, Colonial Mauritania;
    Shache, Zhou of Wu Sangui and the Second Pisan Republic have none): enwiki stays blank (S312a), the QIDs stay. No change.
  - the 36 QIDs shared by several polities: each group shares one enwiki article and none of the members has an article of its own
    (forty candidate titles checked): accepted (D3).
  - the seven administrations without an administering polity are all international administrations (schema v1.14): no change.

W11: this proposal carries the a outcomes only (see the report notes/sessions/2026-12-02-S367-C1.md).
  D1 accepted-warnings.csv: 'a' columns check, id, match, reason, session (match = optional text the message must also contain, so one
     id can carry an accepted area warning and an open population warning) | 'b' the four columns of S366 (check, id, reason, session).
  D2 V47 scope: 'a' four warnings (alternative names = another polity's display name without a note; same-name ruler rows overlapping;
     events with the same English or Chinese name or QID; cross-region polities with the same name, Chinese name, QID or enwiki and
     overlapping spans) | 'b' the same as errors.
  D3 Acceptances now: 'a' 52 rows (V43 36 shared polity QIDs, 6 shared place QIDs, 4 places without coordinates deferred to Stage 5
     Maps; V31 Mali Empire and Kingdom of the Danes; V35 Ife 1200 and 1370; V30 A0372; V10 Rhodesia → Zimbabwe 1980) | 'b' fix V10 by
     moving the relation start to 1979 and add archaeological events for Ife (+2 events).
  D4 Duplicate events: 'a' merge four pairs (Sino-Vietnamese War, Fall of Angkor, Chandrabhanu's invasions, Battle of Çamurlu) and the
     Balearic expedition; rename E04599 "French Revolution of 1848"; clear the overview QID Q752404 from the Second and Third Buddhist
     Councils; merge the Narmada (618–619) and Buhari of Hadejia pairs; tell eight events with shared Chinese names apart (year in
     brackets, or the usual Chinese name: 襄樊之战, 南美太平洋战争) | 'b' keep the pairs and tell them apart by their notes only.
  D5 Alternative names equal to another polity's display name: 'a' a generated note on each row lacking one ("Also the display name
     of …") | 'b' notes written by hand in the C10 odds-and-ends session.
  D6 (S366 D6 a, decided) ruler certainty: blank rows with a source other than Wikipedia set to probable.
  Also: R035860 Bayano's role monarch (V4, A.4: a king under gov.mon); R015794 Kitshab Dorji Namgyel's first term ends 1877, not 1879 (enwiki's own table overlaps his second term; WorldStatesmen).
Run from the repo root:  python changes/S367_C1_integrity.py   then  python scripts/validate.py
"""
import csv, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S367')
W = 'enwiki'
TAG = ('C1 (S367): ', 'C1（S367）：')

d.add_source('worldstatesmen_bhutan_c1', 'Ben Cahoon, WorldStatesmen.org: "Bhutan" (Druk Desis)', 'https://www.worldstatesmen.org/Bhutan.html',
             '2026-12-02')

# ------------------------------------------------------------------ 1. ruler fix (V47 b)
d.set_ruler('R015794', source='enwiki;worldstatesmen_bhutan_c1', end='1877', certainty='probable',
            note_en='enwiki "List of rulers of Bhutan" (its table gives 1873–1879, overlapping his second term 1878–1879); WorldStatesmen '
                    '"Bhutan": first term 1873–1877, then Jigme Namgyel (1877–1878) and his second term (1878–1879)',
            note_zh='英文维基“不丹统治者列表”（其表作1873—1879年，与其1878—1879年第二任重叠）；WorldStatesmen“不丹”：第一任1873—1877年，'
                    '其后吉美·南杰（1877—1878年）及其第二任（1878—1879年）',
            reason='C1 (S367): first term ended 1877 (V47, overlapping rows)')

d.set_ruler('R035860', source='enwiki;enwiki_panama_g19b6;costa_rica_panama_independent_g19b6', role='monarch',
            reason='C1 (S367): V4 (A.4): a king of a gov.mon polity is a monarch, not a head_of_state (S362 entry slip)')

# ------------------------------------------------------------------ 2. ruler certainty (S366 D6 a)
wiki_keys = {r['source_id'] for r in d.t['sources'] if 'wikipedia.org' in r['url']}
n_cert = 0
for r in list(d.t['rulers']):
    if r['certainty'] or not r['source']:
        continue
    if set(r['source'].split(';')) - wiki_keys:
        d.set_ruler(r['ruler_id'], source=r['source'], certainty='probable',
                    reason='C1 (S367), S366 D6 a: blank certainty with an independent source besides Wikipedia')
        n_cert += 1
print(f'  certainty set to probable on {n_cert} ruler rows')

# ------------------------------------------------------------------ 3. duplicate events (D4 a)
def retire_into(old, keep, en, zh, source):
    d.delete_event(old, reason_en=f'{TAG[0]}duplicate of {keep}; {en}', reason_zh=f'{TAG[1]}与{keep}重复；{zh}', source=source)
    row = next(x for x in d.t['retired_ids'] if x['id'] == old)
    row['replaced_by'] = keep

d.set_event('E01577', source=W, wikidata='Q623171', reason='C1 (S367): enwiki "Sino-Vietnamese War"; E00787 merged into it')
retire_into('E00787', 'E01577', 'the same war (1979), entered twice (S216)', '同一战争（1979年）录入两次（S216）', W)

d.link_event('E01141', 'P00655', 'party', source=W)
d.set_event('E01141', source='enwiki;britannica', wikidata='Q24945556',
            note_en='Ayutthaya under Borommarachathirat II besieged Angkor Thom for about seven months (from 1430) and took it in 1431; '
                    'Ponhea Yat abandoned the city for Basan and Phnom Penh (enwiki "Fall of Angkor"; Britannica).',
            note_zh='阿瑜陀耶王波隆摩罗阇二世围攻吴哥城约七个月（自1430年起），1431年破城；蓬黑阿·亚特弃城，迁巴桑及金边（英文维基“吴哥陷落”；大英百科）。',
            reason='C1 (S367): E01311 merged into it')
retire_into('E01311', 'E01141', 'the same siege (1430–1431), entered twice (S216)', '同一围城（1430—1431年）录入两次（S216）', W)

d.link_event('E02410', 'P01602', 'party', 'phase', source=W)
retire_into('E01233', 'E02410', 'the same invasions (1247–1262), entered twice (S216)', '同一入侵（1247—1262年）录入两次（S216）', W)

d.link_event('E05395', 'P00621', 'party', 'phase', source=W)
retire_into('E03440', 'E05395', 'the same battle (5 July 1413), entered twice', '同一战役（1413年7月5日）录入两次', W)

d.link_event('E04954', 'P00441', 'party', source=W)
d.set_event('E04954', source='enwiki;britannica_pisa',
            note_en='Founded on a treaty with Pisa (1113), Ramon Berenguer III led a Pisan-led crusade with Catalan and Occitan forces that '
                    'sacked Ibiza and Palma (1114–1115), celebrated in the Liber Maiolichinus, before the Almoravids recovered the islands.',
            note_zh='依与比萨之条约（1113年），拉蒙·贝伦格尔三世率以比萨为首、加泰罗尼亚与奥克联军发动十字军，劫掠伊维萨与帕尔马（1114—1115年），'
                    '事载《马略卡颂》（Liber Maiolichinus），其后穆拉比特王朝收复诸岛。',
            reason='C1 (S367): E05049 merged into it (Pisa linked, the Liber Maiolichinus noted)')
retire_into('E05049', 'E04954', 'the same expedition (1113–1115), entered twice', '同一远征（1113—1115年）录入两次', W)

d.link_event('E01830', 'P00231', 'affected', source=W)
retire_into('E01757', 'E01830', 'the same battle (618–619), entered twice', '同一战役（618—619年）录入两次', W)
d.set_event('E06866', source='enwiki;enwiki_middlebelt_g13g1a;worldstatesmen_nigeria_native_b4;north_independent_g13g1a;enwiki_lower_niger_g13b4',
            reason='C1 (S367): E06478 merged into it (the same revolt, 1848/1851–1863)')
retire_into('E06478', 'E06866', 'the same revolt of Buhari of Hadejia (to 1863), entered twice', '同一叛乱（至1863年）录入两次', W)
# Chinese names told apart (V47; the English names already differ)
for e, zh in (('E00135', '长安陷落（23年）'), ('E00214', '长安陷落（316年）'), ('E00219', '洛阳之战（328—329年）'), ('E00882', '洛阳之围（620—621年）'),
              ('E00255', '襄阳之围（378—379年）'), ('E00548', '襄樊之战'), ('E07820', '南美太平洋战争'), ('E06235', '突尼斯革命（1675—1702年）')):
    d.set_event(e, source=W, name_zh=zh, reason='C1 (S367): name-uniqueness (V47): Chinese name shared with another event')
d.set_event('E04599', source=W, name_en='French Revolution of 1848', name_zh='法国1848年革命', wikidata='Q622774',
            reason='C1 (S367): name-uniqueness (V47): "February Revolution" is E03848 (Russia, 1917); enwiki title used')
d.set_event('E03848', source=W, wikidata='Q101534', reason='C1 (S367): enwiki "February Revolution"')
for e in ('E01700', 'E01706'):
    d.set_event(e, source=W, wikidata='', reason='C1 (S367): Q752404 is the overview "Buddhist councils" (the council titles redirect '
                                                   'there); no item of its own is set (V47)')

# ------------------------------------------------------------------ 4. alternative-name notes (D5 a)
def lab(pid, lang):
    p = d.polity(pid)
    if lang == 'en':
        return f'{p["name_en"]} ({p["qualifier_en"]})' if p['qualifier_en'] else p['name_en']
    return f'{p["name_zh"]}（{p["qualifier_zh"]}）' if p['qualifier_zh'] else p['name_zh']
main = {'en': {}, 'zh': {}}
for p in d.t['polities']:
    main['en'].setdefault(p['name_en'], []).append(p['polity_id']); main['zh'].setdefault(p['name_zh'], []).append(p['polity_id'])
n_notes = 0
for r in list(d.t['polity_names']):
    clash = {lang: sorted(set(main[lang].get(r['name_' + lang], [])) - {r['polity_id']}) if r['name_' + lang] else [] for lang in ('en', 'zh')}
    need = [lang for lang in ('en', 'zh') if clash[lang] and not r['note_' + lang]]
    if not need:
        continue
    others = sorted(set(clash['en']) | set(clash['zh']))      # a note in one language is written in both (V14)
    add = {}
    if not r['note_en']:
        add['note_en'] = 'Also the display name of ' + '; '.join(f'{lab(o, "en")}, {o}' for o in others) + ' (name-uniqueness check, S367)'
    if not r['note_zh']:
        add['note_zh'] = '亦为' + '；'.join(f'{lab(o, "zh")}（{o}）' for o in others) + '之显示名（名称唯一性检查，S367）'
    d.set_name(r['polity_id'], r['name_type'], r['name_en'], r['name_zh'], start=r['start'], end=r['end'], source=r['source'] or W,
               reason='C1 (S367), D5 a: an alternative name equal to another polity\'s display name is kept with a note (S224)', **add)
    n_notes += 1
print(f'  notes added on {n_notes} alternative-name rows')

d.save()

# ------------------------------------------------------------------ 5. docs/accepted-warnings.csv (D1 a, D3 a)
ACC = [('V10', 'P01227', 'succeeded_by 1980', 'Rhodesia → Zimbabwe across the British interlude of December 1979 – April 1980 (colony of '
        'Southern Rhodesia); the relation is dated at the successor\'s start, as for other successions across a gap')]
# V43: shared polity QIDs: one enwiki article covers polities the standard splits; none has an article of its own (checked S367)
groups = {}
for p in d.t['polities']:
    if p['wikidata']:
        groups.setdefault(p['wikidata'], []).append(p)
for q, ps in sorted(groups.items(), key=lambda x: x[1][0]['polity_id']):
    if len(ps) > 1:
        assert len({p['enwiki'] for p in ps}) == 1, q
        ACC.append(('V43', q, 'is the wikidata item', f'one enwiki article ("{ps[0]["enwiki"]}") covers {len(ps)} polities split by the standard '
                    f'({", ".join(p["polity_id"] for p in ps)}); none has an article of its own (checked 2026-12-02)'))
for pl, other in (('place.changan_xian', 'place.changan'), ('place.kuqa', 'place.kucha'), ('place.linan', 'place.hangzhou'),
                  ('place.nanjing', 'place.jinling'), ('place.tianjing', 'place.jinling'), ('place.ulaanbaatar', 'place.niislel_khuree')):
    ACC.append(('V43', pl, 'also on', f'a historical name of the same city as {other}: separate terms by design (names by period), one '
                'Wikidata item'))
for pl in ('place.bono_manso', 'place.culhuacan', 'place.njimi', 'place.onondaga_village'):
    ACC.append(('V43', pl, 'no coordinates', 'Wikidata has no coordinates; entered by hand in Stage 5 Maps (S366 D9 a: place QIDs and '
                'coordinates belong to the maps stage)'))
ACC += [
    ('V31', 'P00582', 'first code MLI', 'Niani (GIN) is the conventional capital, but the empire is named for and centred on Manden across '
     'the Mali–Guinea border and most of its territory lies in Mali; the core code stays MLI'),
    ('V31', 'P02028', 'first code DNK', 'the seat is itinerant; Hedeby (DEU) is a secondary capital in the then Danish south of Jutland; '
     'the kingdom\'s core is Denmark'),
    ('V35', 'P00503-02', 'starts 1200', 'archaeological periodisation (second wall and naturalistic heads, c. 1200): no datable event or '
     'reign exists; the phase note says so'),
    ('V35', 'P00503-03', 'starts 1370', 'archaeological periodisation (end of pavement building, late 14th century): no datable event or '
     'reign exists; the phase note says so'),
    ('V30', 'A0372', 'gap expected', 'South Ossetia ends on 23 June 2026 (S216 D1 a) and the client administration starts that day: both '
     'fall in 2026 at year precision'),
]
with open('docs/accepted-warnings.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['check', 'id', 'match', 'reason', 'session'])
    for c, i, m, why in ACC:
        w.writerow([c, i, m, why, 'S367'])
print(f'  wrote docs/accepted-warnings.csv ({len(ACC)} rows)')
