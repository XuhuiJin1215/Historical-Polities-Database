"""S26 — Stage 2.6, regional pass G03, batch B4: South Asia from c. 1700 (16 polities).

The successor states of the Mughals (Carnatic, Oudh, Hyderabad), the Sikh Empire, Nepal and Bhutan, the Maldives, and the
modern states. Spans checked against English Wikipedia. Rules applied: I1, I2 (with the v1.9 dependency-gap test), R1, the
v1.9 republic rule, §3.3a, the v1.11 end notes, A.7.
Decisions are switches below (see notes/sessions/2026-11-02-S26-G03-B4.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S26_G03_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S26) -----------------------------------------------------------------------------------------
MALDIVES_GAP = True   # D1: Maldives sultanate 1153–1887 and 1965–1968 is one polity with a dependency gap 1887–1965 (internal
                      #     self-government under British protection, v1.9; same Huraa house and title)
OUDH_1801 = True      # D2: Oudh ends 1801 (Treaty of 1801: subsidiary alliance, half the state ceded; I2), not 1816
SIKH_1846 = True      # D3: Sikh Empire ends 1846 (Treaty of Bhyrowal: British Resident ran the government during Duleep Singh's minority; I2)
ADD_MISSING = True    # D4: add the Nawabs of Bengal (1717–1757), Travancore (1729–1795) and Manipur (c. 1110–1891, gap 1819–1826)
END_NOTES = True      # D5: "Nominally continued until …" notes for Carnatic, Oudh, Hyderabad, Sikh Empire, Bengal Nawabs, Travancore, Manipur

d = Data('.', session='S26')
W = 'enwiki'


def new_polity(parent, *, fields, start, end, phase_en, phase_zh, note_en, note_zh, attrs=(), reason, sp='', ep='', tier='A'):
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == parent)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    f = {'region_id': 'reg.south_asia', 'present_day_codes': 'IND', 'evidence_tier': tier}
    f.update(fields)
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': sp, 'end_precision': ep,
                                         'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, attributes=list(attrs), source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades copied from {parent} as a placeholder; review in Stage 3')
    return nid


def kings(pid, rows, title, precision=''):
    for n, z, s, e in rows:
        d.add_ruler(pid, role='monarch', title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=precision,
                    end_precision=precision, source=W, reason='ruler per English Wikipedia')


def clip(pid, end):
    for r in d.rulers(pid):
        if int(r['start']) > end:
            d.delete_ruler(r['ruler_id'], source=W, reason=f'after the end of the span ({end})')
        elif r['end'] and int(r['end']) > end:
            d.set_ruler(r['ruler_id'], end=end, source=W, reason='clipped to the span (A.7)')


def nominal(pid, en, zh):
    sp = d.spans(pid)[-1]
    if 'Nominally' in sp['note_en']:
        return
    ne = (sp['note_en'].rstrip('. ') + '. ' if sp['note_en'] else '') + en
    nz = (sp['note_zh'].rstrip('。') + '。' if sp['note_zh'] else '') + zh
    d.set_span(pid, int(sp['span_no']), note_en=ne, note_zh=nz, source=sp['source'] or W)


HINDU = {'attribute': 'religion', 'value_id': 'rel.hinduism', 'role': 'official'}

if MALDIVES_GAP:
    d.merge('P00532', 'P01203', source=W,
            reason_en='same Huraa house and title; the sultans governed internally under British protection (v1.9 dependency gap)',
            reason_zh='同一胡拉王室与称号；英国保护期间苏丹自治内政（v1.9 dependency gap）')
    d.set_span('P00532', 1, source=W, note_en='Ends 1887, when the sultan accepted British protection (foreign relations to Britain)',
               note_zh='1887年苏丹接受英国保护（外交归英国）而止')
    d.set_span('P00532', 2, source=W,
               note_en='After a dependency gap (1887–1965: British protectorate with internal self-government; the short-lived republic of '
                       '1953–1954 fell inside it), the sultanate regained full independence on 26 July 1965 under Muhammad Fareed Didi of the '
                       'same Huraa house; it ended with the referendum that made the Maldives a republic (1968)',
               note_zh='经dependency gap（1887—1965年：英国保护国而内政自治；1953—1954年短暂共和亦在其中）后，1965年7月26日于同一胡拉王室之穆罕默德·法里德·迪迪治下恢复完全独立；1968年公投改行共和而终')
    d.set_polity('P00532', name_en='Sultanate of the Maldive Islands', name_zh='马尔代夫苏丹国', source=W)
    if not any(r['from_id'] == 'P00532' and r['to_id'] == 'P01220' for r in d.t['relations']):
        d.add_relation('P00532', 'P01220', 'succeeded_by', start=1968, source=W)

if OUDH_1801:
    d.set_span('P00872', end=1801, drop_phases=True, source=W,
               note_en='Hereditary Mughal governors from Saadat Khan (1722); the Treaty of 1801 made Oudh a subsidiary ally and ceded half its '
                       'territory to the Company (I2)',
               note_zh='自萨阿达特汗（1722）起为世袭莫卧儿总督；1801年条约使奥德成为附属盟邦并割让半壁予公司（I2）')
    clip('P00872', 1801)

if SIKH_1846:
    d.set_span('P00911', end=1846, drop_phases=True, source=W,
               note_en='Ranjit Singh took Lahore (1799); after the First Anglo-Sikh War the Treaty of Bhyrowal (December 1846) gave a British '
                       'Resident control of the government during Duleep Singh’s minority (I2)',
               note_zh='1799年兰吉特·辛格取拉合尔；第一次英锡战争后，1846年12月《拜罗瓦尔条约》使英国驻扎官于杜利普·辛格未成年期间掌控政府（I2）')
    clip('P00911', 1846)

if ADD_MISSING:
    beng = new_polity('P00872', fields={'name_en': 'Bengal Subah', 'name_zh': '孟加拉苏巴', 'qualifier_en': 'Nawabs of Bengal',
                                        'qualifier_zh': '孟加拉纳瓦卜', 'present_day_codes': 'IND;BGD', 'founder_en': 'Murshid Quli Khan',
                                        'founder_zh': '穆尔希德·库利汗'},
                      start=1717, end=1757, phase_en='Nawabs of Murshidabad', phase_zh='穆尔希达巴德诸纳瓦卜',
                      note_en='Hereditary nawabs from Murshid Quli Khan (1717), nominally Mughal governors; ended at Plassey (1757), after which the '
                              'Company installed Mir Jafar (V1)',
                      note_zh='自穆尔希德·库利汗（1717）起世袭纳瓦卜，名义上为莫卧儿总督；1757年普拉西之役后公司扶立米尔·贾法尔而终（V1）',
                      reason='missing polity (I1; peer of Oudh and Hyderabad)')
    kings(beng, (('Murshid Quli Khan', '穆尔希德·库利汗', 1717, 1727), ('Shuja-ud-Din Muhammad Khan', '舒贾丁·穆罕默德汗', 1727, 1739),
                 ('Sarfaraz Khan', '萨尔法拉兹汗', 1739, 1740), ('Alivardi Khan', '阿里瓦尔迪汗', 1740, 1756),
                 ('Siraj ud-Daulah', '西拉杰·乌德-达乌拉', 1756, 1757)), 'title.nawab')
    trav = new_polity('P00690', fields={'name_en': 'Kingdom of Travancore', 'name_zh': '特拉凡哥尔王国', 'founder_en': 'Marthanda Varma',
                                        'founder_zh': '马尔坦达·瓦尔马'},
                      start=1729, end=1795, phase_en='Travancore', phase_zh='特拉凡哥尔', attrs=[HINDU],
                      note_en='Marthanda Varma built the kingdom from Venad (1729); the treaty of 1795 made it a subsidiary ally of the Company (I2)',
                      note_zh='1729年马尔坦达·瓦尔马自韦纳德建国；1795年条约使之成为公司之附属盟邦（I2）', reason='missing polity (I1)')
    kings(trav, (('Marthanda Varma', '马尔坦达·瓦尔马', 1729, 1758), ('Dharma Raja', '达摩罗阇', 1758, 1795)), 'title.maharaja')
    man = new_polity('P00694', fields={'name_en': 'Manipur Kingdom', 'name_zh': '曼尼普尔王国', 'qualifier_en': 'Ningthouja dynasty',
                                       'qualifier_zh': '宁陶贾王朝', 'founder_en': 'Loiyumba', 'founder_zh': '洛伊永巴'},
                     start=1110, end=1891, sp='circa', phase_en='Meitei kingdom', phase_zh='梅泰王国', attrs=[HINDU], tier='B',
                     note_en='Kangleipak kingdom, conventionally dated from Loiyumba’s constitution (c. 1110; earlier kings are legendary)',
                     note_zh='坎格莱帕克王国，传统上自洛伊永巴法典（约1110）起算（此前诸王属传说）', reason='missing polity (I1)')
    d.set_span(man, certainty='disputed', source=W)
    d.add_gap(man, last_year=1819, resume_year=1826, source=W, reason_en='Burmese occupation (the “Seven Years Devastation”)',
              note_en='Gambhir Singh of the same house expelled the Burmese and was recognised as independent ruler by the Treaty of Yandabo '
                      '(1826; §3.3); British protection without administration until the Anglo-Manipur War made it a princely state (1891, I2)',
              note_zh='同一王室之甘比尔·辛格逐缅军，1826年《扬达波条约》承认其为独立君主（§3.3）；此后受英国保护而不受其治理，至1891年英国-曼尼普尔战争后成为土邦（I2）')
    kings(man, (('Pamheiba (Garib Niwaz)', '潘黑巴', 1709, 1748), ('Bhagyachandra', '巴格亚钱德拉', 1763, 1798), ('Gambhir Singh', '甘比尔·辛格', 1826, 1834),
                ('Chandrakirti Singh', '钱德拉基尔蒂·辛格', 1850, 1886), ('Kulachandra Singh', '库拉钱德拉·辛格', 1890, 1891)), 'title.raja', precision='circa')
    for r in d.rulers(man):
        if r['name_en'].startswith('Pamheiba'):
            d.rename_ruler(r['ruler_id'], name_en='Pamheiba', alt_name_en='Garib Niwaz', alt_name_zh='加里布·尼瓦兹', source=W)

if END_NOTES:
    NOTES = [('P00864', 'Nominally continued as titular nawabs until 1855, when the title was abolished', '名义上作为虚衔纳瓦卜延续至1855年废除'),
             ('P00872', 'Nominally continued (as a kingdom from 1819) until annexation in 1856', '名义上延续（1819年起称王国）至1856年被吞并'),
             ('P00874', 'Nominally continued as a princely state until its annexation by India in 1948', '名义上作为土邦延续至1948年为印度吞并'),
             ('P00911', 'Nominally continued until annexation after the Second Anglo-Sikh War (1849)', '名义上延续至第二次英锡战争后1849年被吞并')]
    if ADD_MISSING:
        NOTES += [(beng, 'Nominally continued under Company-installed nawabs; the Company took the diwani in 1765 and the title lasted until 1880',
                   '名义上由公司所立纳瓦卜延续；1765年公司取得迪瓦尼权，名号存续至1880年'),
                  (trav, 'Nominally continued as a princely state until 1949', '名义上作为土邦延续至1949年'),
                  (man, 'Nominally continued as a princely state until its merger into India in 1949', '名义上作为土邦延续至1949年并入印度')]
    for pid, en, zh in NOTES:
        nominal(pid, en, zh)
d.save()
