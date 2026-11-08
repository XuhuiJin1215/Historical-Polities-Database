"""S21 — Stage 2.5, regional pass G02, batch B3: Central and North Asia (44 polities) and Bhutan.

Afghanistan, the Central Asian khanates and khaganates, Mongolia after 1368, Sibir and Tuva. Spans checked against English
Wikipedia. Rules applied: R1 (v1.7 renaming), R2, the v1.9 republic rule, §3.3, §3.3a (gaps, v1.9 dependency gaps),
I2 (a polity ends when it cedes sovereignty or foreign relations), I5 V1–V3, A.3/A.7.
Decisions are switches below (see notes/sessions/2026-11-01-S21-G02-B3.md). Proposed values are the recommendations;
Xuhui sets them before the script is applied.

Run from the repo root:  python changes/S21_G02_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S21) -----------------------------------------------------------------------------------------
AFG_BARAKZAI = True      # D1: Emirate (1826–1926) and Kingdom (1926–1973) of Afghanistan are one polity (1926 = new title, R1 v1.7);
                         #     start 1826 (Dost Mohammad takes Kabul); gap 1839–1842 (British occupation, Shah Shuja installed)
AFG_TALIBAN = True       # D2: Islamic Emirate 1996–2001 added as span 1 of P01359 (§3.3: same movement and title, gap 20 years);
                         #     Islamic State of Afghanistan ends 2001
AFG_REPUBLIC_2001 = True # D3: Islamic Republic of Afghanistan from Dec 2001 (Interim and Transitional Administrations inside, v1.9)
DURRANI_HERAT = True     # D4: Durrani Empire continues at Herat to 1842 (Mahmud Shah, Kamran Shah); Shah Shuja 1839–1842 noted as installed
CHAGATAI_1260 = True     # D5: Chagatai Khanate from 1260 (before: appanage whose khans the Great Khan named, V1); duplicate ruler list removed
W_TURKIC_657 = True      # D6: Western Turkic Khaganate ends 657 (Tang conquest); later Ashina khagans were Tang appointees (A.3)
KYRGYZ_840 = True        # D7: Kyrgyz Khaganate from 840 (destruction of the Uyghur Khaganate); earlier khans were Turkic/Uyghur subjects
TURGESH_SPLIT = False    # D8 (Xuhui: no): one polity 699–766, no gap (the 711–716 interruption is too thinly attested)
KARAKHANID_SPLIT = True  # D9: Kara-Khanid split c. 1042 into Eastern (840–1211) and Western (1042–1212) khanates;
                         #     Western: dependency gap 1089–1141 (Seljuk-appointed khans, own administration, v1.9)
KHWARAZM_1141 = True     # D10: Khwarazmshahs from 1141 (before: hereditary Seljuk governors whom Sanjar could remove, V1)
KUCHLUG_SPLIT = False    # D11 (Xuhui: no): Kuchlug stays the last ruler of Qara Khitai, as by convention
BUKHARA_1747 = False     # D12 (revised by the title rule, v1.10): Bukhara keeps the split at 1785; Manghit ataliqs 1747–1785 as effective rulers
RUSSIA_1868 = True       # D13: Bukhara and Kokand end 1868 (treaties with Russia: protectorate/vassal, I2); Khiva keeps 1873
KHIVA_SPLIT = 1804       # D14 (Xuhui: title rule, v1.10): Khiva split at 1804 (Eltuzer takes the title khan); inaqs 1770–1804 as effective rulers
KAZAKH_1781 = True       # D15: Kazakh Khanate ends 1781 (Ablai); Kenesary's khanate 1841–1847 a new polity (gap 60 years > 25)
MONGOL_1388 = False      # D16 (withdrawn): the Mongols 1388–1635 already exist as P00677 Tatars (S17); Northern Yuan stays 1368–1388
BHUTAN_CONT = True       # D17: Kingdom of Bhutan continuous through the Treaty of Punakha (1910): no dependency gap (only external advice)

d = Data('.', session='S21')
W = 'enwiki'


def rel_exists(a, b, t):
    return any(r['from_id'] == a and r['to_id'] == b and r['type'] == t for r in d.t['relations'])


def add_rel(a, b, t, **kw):
    if not rel_exists(a, b, t):
        d.add_relation(a, b, t, source=W, **kw)


def ruler_ids(pid, pred):
    return [r['ruler_id'] for r in d.rulers(pid) if pred(r)]


def set_names(pid, rows, keep_types=('alternative',)):
    """Replace a polity's official/conventional name rows with `rows` (list of (type, en, zh, start, end))."""
    old = [n for n in d.t['polity_names'] if n['polity_id'] == pid and n['name_type'] not in keep_types]
    for n in old:
        d.t['polity_names'].remove(n)
    for typ, en, zh, s, e in rows:
        d.add_name(pid, typ, en, zh, start=s, end=e, source=W)
    d._touch('polity_names')
    d._note('set_names', pid, f'{d.label(pid)}: name rows replaced ({len(old)} -> {len(rows)})', W)


def set_phase(phase_id, **fields):
    for p in d.t['phases']:
        if p['phase_id'] == phase_id:
            d._note('set_phase', phase_id, '; '.join(f'{k} {p[k] or "∅"} -> {v or "∅"}' for k, v in fields.items()), W)
            p.update({k: str(v) for k, v in fields.items()})
    d._touch('phases')


# ======================================================================================================================
# Afghanistan
# ======================================================================================================================
if DURRANI_HERAT:
    d.set_span('P00883', end=1842, source=W, drop_phases=True,
               note_en='From 1818 the Sadozai shahs held only Herat (Mahmud Shah, Kamran Shah) while Barakzai sardars ruled Kabul; '
                       'Shah Shuja’s reign at Kabul 1839–1842 rested on the British occupation; ends with Kamran’s murder (1842)',
               note_zh='1818年后萨多扎伊王朝仅保有赫拉特（马哈茂德沙、卡姆兰沙），喀布尔归巴拉克扎伊诸首领；1839—1842年舒贾沙在喀布尔之统治依赖英军占领；1842年卡姆兰被杀而亡')
    d.set_ruler('R016401', end=1829, source=W, reason='lost Kabul 1818, ruled at Herat to 1829',
                note_en='At Herat from 1818', note_zh='1818年后据赫拉特')
    d.add_ruler('P00883', role='monarch', title_id='title.shah', name_en='Kamran Shah Durrani', name_zh='卡姆兰·沙·杜兰尼',
                start=1829, end=1842, source=W, reason='shah at Herat 1829–1842', note_en='At Herat', note_zh='据赫拉特')
    d.set_ruler('R016404', source=W, reason='installed by the British (First Anglo-Afghan War)',
                note_en='Restored at Kabul by the British army (1839); killed 1842', note_zh='1839年由英军扶立于喀布尔；1842年被杀')
    d.set_ruler('R016406', end=1842, source=W, reason='deposed by Akbar Khan, Oct 1842')

if AFG_BARAKZAI:
    d.merge('P00965', 'P01096', source=W,
            reason_en='Amanullah’s change of title from emir to king (1926) did not found a new state (R1, v1.7)',
            reason_zh='1926年阿曼努拉改埃米尔为国王，未建立新国家（R1，v1.7）')
    d.join_spans('P00965', source=W, reason='Afghanistan 1826–1973 is one polity')
    d.set_span('P00965', start=1826, source=W, drop_phases=True,
               note_en='Dost Mohammad Khan took Kabul in 1826 (1823–1826 the Barakzai brothers fought over the Durrani lands); '
                       'interrupted 1839–1842 by the British occupation',
               note_zh='1826年多斯特·穆罕默德汗据喀布尔（1823—1826年巴拉克扎伊兄弟争夺杜兰尼故地）；1839—1842年因英军占领中断')
    for r in d.t['polity_attributes']:
        if r['polity_id'] == 'P00965' and r['start'] == '1823':
            r['start'] = '1826'; d._note('set_attribute', 'P00965', f'{r["attribute"]} {r["value_id"]}: start 1823 -> 1826', W)
    d._touch('polity_attributes')
    d.add_gap('P00965', last_year=1839, resume_year=1842, source=W,
              reason_en='British occupation; Shah Shuja installed at Kabul (First Anglo-Afghan War)',
              note_en='Barakzai rule restored after the British withdrawal (Akbar Khan 1842, Dost Mohammad 1843); same house (§3.3); '
                      'the Saqqawist interlude of 1929 (nine months) is shorter than a year and not a gap; Nadir Shah’s Musahiban '
                      'line is a branch of the Barakzai house (§3.2)',
              note_zh='英军撤离后巴拉克扎伊统治恢复（1842年阿克巴尔汗，1843年多斯特·穆罕默德）；同一王室（§3.3）；1929年萨卡维政权仅九个月，不足一年，不计为间断；纳迪尔沙之穆萨希班系为巴拉克扎伊王室支系（§3.2）')
    d.add_ruler('P00965', role='effective_ruler', title_id='title.emir', name_en='Wazir Akbar Khan', name_zh='瓦齐尔·阿克巴尔汗',
                start=1842, end=1843, source=W, reason='held Kabul after the British withdrawal until his father returned')
    d.set_ruler('R020301', source=W, reason='Saqqawist usurper (Jan–Oct 1929)',
                note_en='Saqqawist usurper, January–October 1929', note_zh='萨卡维篡位者，1929年1月至10月')
    d.set_polity('P00965', name_en='Afghanistan', name_zh='阿富汗', qualifier_en='Barakzai dynasty', qualifier_zh='巴拉克扎伊王朝', source=W)
    set_names('P00965', [('official', 'Emirate of Afghanistan', '阿富汗埃米尔国', 1826, 1926),
                         ('official', 'Kingdom of Afghanistan', '阿富汗王国', 1926, 1973)])
    add_rel('P00883', 'P00965', 'succeeded_by')
    add_rel('P00965', 'P01241', 'succeeded_by', start=1973)

if AFG_TALIBAN:
    d.set_span('P01327', end=2001, source=W, drop_phases=True,
               note_en='Mujahideen government from April 1992; held only the north-east after 1996 but kept the UN seat; Rabbani handed '
                       'power to the Interim Administration on 22 December 2001',
               note_zh='1992年4月起为圣战者政府；1996年后仅控制东北部，但保有联合国席位；2001年12月22日拉巴尼将权力移交临时政府')
    d.add_span('P01359', start=1996, end=2001, source=W, phase={'name_en': 'First Islamic Emirate', 'name_zh': '第一次伊斯兰酋长国',
               'note_en': 'Taliban rule from the capture of Kabul (Sept 1996) to the US-led invasion (Nov–Dec 2001)'},
               note_en='Taliban regime from the capture of Kabul (September 1996) to the fall of Kandahar (December 2001); controlled '
                       'about 90% of the country; recognised by three states',
               note_zh='1996年9月塔利班攻占喀布尔至2001年12月坎大哈失守；控制约九成国土；获三国承认')
    d.set_span('P01359', span_no=2, source=W,
               note_en='Restored with the capture of Kabul (August 2021): same movement, leadership line and state title as 1996–2001; '
                       'gap 20 years (§3.3)',
               note_zh='2021年8月攻占喀布尔而复立：与1996—2001年同一运动、领导承续与国号；间隔20年（§3.3）')
    d.add_ruler('P01359', role='head_of_state', title_id='title.supreme_leader', name_en='Mullah Mohammad Omar',
                name_zh='穆罕默德·奥马尔', start=1996, end=2001, source=W, reason='supreme leader of the first Islamic Emirate')
    d.add_ruler('P01359', role='head_of_government', title_id='title.prime_minister', name_en='Mohammad Rabbani',
                name_zh='穆罕默德·拉巴尼', start=1996, end=2001, source=W, reason='chairman of the Council of Ministers')
    add_rel('P01268', 'P01327', 'succeeded_by', start=1992)
    add_rel('P01241', 'P01268', 'succeeded_by', start=1978)

if AFG_REPUBLIC_2001:
    d.set_span('P01348', start=2001, source=W, drop_phases=True,
               note_en='From the Afghan Interim Administration (22 December 2001) through the Transitional Islamic State (2002) to the '
                       'constitution of 2004: one state (v1.9 republic rule); ended by the Taliban capture of Kabul (August 2021)',
               note_zh='自2001年12月22日阿富汗临时政府，经2002年过渡伊斯兰国，至2004年宪法：同一国家（v1.9共和国规则）；2021年8月塔利班攻占喀布尔而亡')
    d.set_ruler('R023398', start=2001, source=W, reason='chairman of the Interim Administration from Dec 2001, president from 2004')
    set_names('P01348', [('official', 'Afghan Interim Administration', '阿富汗临时政府', 2001, 2002),
                         ('official', 'Transitional Islamic State of Afghanistan', '阿富汗过渡伊斯兰国', 2002, 2004),
                         ('official', 'Islamic Republic of Afghanistan', '阿富汗伊斯兰共和国', 2004, 2021)])
    add_rel('P01327', 'P01348', 'succeeded_by', start=2001)

if AFG_BARAKZAI and AFG_TALIBAN and AFG_REPUBLIC_2001:
    d.add_lineage('Afghanistan', '阿富汗', ['P00883', 'P00965', 'P01241', 'P01268', 'P01327', 'P01348', 'P01359'], source=W)

# ======================================================================================================================
# Steppe khaganates
# ======================================================================================================================
if W_TURKIC_657:
    d.set_span('P00264', end=657, source=W, drop_phases=True,
               note_en='Ended by the Tang conquest (Ashina Helu defeated 657); the Ashina khagans of 657–742 were Tang appointees '
                       '(Kunling and Mengchi protectorates) and are not listed (A.3)',
               note_zh='657年唐灭阿史那贺鲁而亡；657—742年之阿史那可汗为唐所任（昆陵、濛池都护府），不列（A.3）')
    d.set_ruler('R004786', end=657, source=W, reason='defeated and captured 657')
    for rid in ruler_ids('P00264', lambda r: int(r['start']) >= 657):
        d.delete_ruler(rid, source=W, reason='Tang-appointed khagan after 657 (A.3)')

if KYRGYZ_840:
    d.set_span('P00296', start=840, source=W, drop_phases=True,
               note_en='From the destruction of the Uyghur Khaganate (840); the Kyrgyz khans of 693–711 and 758–c. 820 were subject to '
                       'the Second Turkic and Uyghur khaganates (I5); war with the Uyghurs from c. 820',
               note_zh='自840年灭回鹘汗国始；693—711年及758年至约820年之黠戛斯君长臣属后突厥与回鹘（I5）；约820年起与回鹘交战')
    for rid in ('R005231', 'R005232'):
        d.delete_ruler(rid, source=W, reason='before the khaganate’s independence (840)')
    for p in d.phases('P00296'):
        set_phase(p['phase_id'], name_en='Kyrgyz supremacy and retreat', name_zh='黠戛斯称雄与退缩',
                  note_en='Conquest of the Uyghur heartland (840), withdrawal to the Yenisei in the later 9th century')
    d.set_ruler('R005233', start=840, source=W, reason='clipped to the span (A.7); proclaimed khagan in the 820s')

if TURGESH_SPLIT:
    d.add_gap('P00299', last_year=711, resume_year=716, source=W,
              reason_en='Qapaghan Qaghan killed Saqal (711); the Türgesh were subject to the Second Turkic Khaganate until 716')
    nt = d.split('P00299', 716, source=W, link='',
                 new={'name_en': 'Türgesh Khaganate', 'name_zh': '突骑施汗国', 'qualifier_en': 'Suluk and successors',
                      'qualifier_zh': '苏禄以后', 'evidence_tier': 'B',
                      'note_en': 'Suluk, a Türgesh chief not of Üch Elig’s house, re-established the khaganate in 716 (§3.3 criterion 1)',
                      'note_zh': '716年突骑施酋长苏禄（非乌质勒家族）重建汗国（§3.3第1条）'},
                 old={'qualifier_en': 'Üch Elig line', 'qualifier_zh': '乌质勒系'},
                 reason_en='different house after the 711–716 gap', reason_zh='711—716年中断后易姓')
    d.add_relation(nt, 'P00299', 'restoration_of', source=W)
    d.set_span(nt, source=W, note_en='716 (Suluk) to the Qarluq conquest (766)', note_zh='716年（苏禄）至766年为葛逻禄所灭')

if KARAKHANID_SPLIT:
    western = d.split('P00336', 1042, source=W, link='',
                      new={'name_en': 'Western Kara-Khanid Khanate', 'name_zh': '西喀喇汗国', 'qualifier_en': '', 'qualifier_zh': '',
                           'note_en': 'Samarkand branch from the division of c. 1042 (Ibrahim Tamghach Khan)',
                           'note_zh': '约1042年分立之撒马尔罕一支（易卜拉欣·桃花石汗）'},
                      rulers_to_new=['R006175'],
                      reason_en='the khanate divided c. 1042 into an eastern and a western khanate',
                      reason_zh='约1042年汗国分为东西二汗国')
    d.set_span('P00336', end=1211, source=W, drop_phases=True,
               note_en='840 to the division of c. 1042, then the Eastern khanate (Balasagun, Kashgar); Qara Khitai vassal from 1134 '
                       'with its own khans; ended by Kuchlug (1211)',
               note_zh='840年至约1042年分立，此后为东汗国（八剌沙衮、喀什噶尔）；1134年起为西辽藩属而自立可汗；1211年为屈出律所灭')
    d.set_polity('P00336', name_en='Kara-Khanid Khanate', name_zh='喀喇汗国', qualifier_en='Eastern', qualifier_zh='东部', source=W)
    d.add_relation(western, 'P00336', 'split_from', start=1042, source=W)
    d.set_span(western, end=1212, source=W, drop_phases=True)
    d.add_gap(western, last_year=1089, resume_year=1141, source=W,
              reason_en='Seljuk suzerainty: Malik-Shah took Samarkand (1089) and the sultans named and removed the khans',
              note_en='After a dependency gap (1089–1141: Seljuk suzerainty, khans named by the sultans, own administration; v1.9) '
                      'under Qara Khitai suzerainty with its own khans; ended by the Khwarazmshah (1212)',
              note_zh='经dependency gap（1089—1141年：塞尔柱宗主，可汗由苏丹任免，内政自理；v1.9）后为西辽藩属而自立可汗；1212年为花剌子模沙所灭')
    for r in d.rulers(western):
        if 1089 <= int(r['start']) < 1141:
            d.delete_ruler(r['ruler_id'], source=W, reason='khan during the dependency gap (§3.3a)')
    d.set_ruler('R006175', start=1042, source=W, reason='clipped to the span (A.7)', note_en='Held Samarkand from c. 1040', note_zh='约1040年起据撒马尔罕')
    d.set_ruler('R006177', end=1081, source=W, reason='Khidr 1080–1081')
    d.set_ruler('R006179', name_en='Ibrahim Arslan Khan', end=1202, source=W, reason='name and dates per Wikipedia list')
    d.set_ruler('R006180', start=1202, source=W, reason='per Wikipedia list')
    for n, z, s, e in (('Ahmad ibn Khidr', '艾哈迈德', 1081, 1089), ('Ibrahim Tabghach Khan', '易卜拉欣·桃花石汗', 1141, 1156),
                       ('Ali Chaghri Khan', '阿里·恰格里汗', 1156, 1161), ('Mas’ud Tabghach Khan', '马苏德·桃花石汗', 1161, 1171),
                       ('Muhammad Tabghach Khan', '穆罕默德·桃花石汗', 1171, 1178)):
        d.add_ruler(western, role='monarch', title_id='title.khan_kehan', name_en=n, name_zh=z, start=s, end=e, source=W,
                    reason='Western Kara-Khanid khan (Wikipedia list)')
    for n, z, s, e, c in (('Sulayman Arslan Khan', '苏莱曼·阿尔斯兰汗', 1042, 1056, ''),
                          ('Muhammad Bughra Khan', '穆罕默德·布格拉汗', 1056, 1057, ''),
                          ('Ibrahim ibn Muhammad', '易卜拉欣', 1057, 1059, ''),
                          ('Mahmud Toghrul Qara Khan', '马哈茂德·托格鲁勒·喀喇汗', 1059, 1075, ''),
                          ('Umar', '欧麦尔', 1075, 1075, ''),
                          ('Hasan Bughra Khan', '哈桑·布格拉汗', 1075, 1102, ''),
                          ('Ahmad Arslan Khan', '艾哈迈德·阿尔斯兰汗', 1102, 1128, ''),
                          ('Ibrahim ibn Ahmad', '易卜拉欣', 1128, 1158, ''),
                          ('Muhammad ibn Ibrahim', '穆罕默德', 1158, 1180, 'disputed'),
                          ('Yusuf ibn Muhammad', '玉素甫', 1180, 1205, 'disputed'),
                          ('Abu’l-Fath Muhammad', '阿布勒法特·穆罕默德', 1205, 1211, '')):
        d.add_ruler('P00336', role='monarch', title_id='title.khan_kehan', name_en=n, name_zh=z, start=s, end=e, certainty=c,
                    source=W, reason='Eastern Kara-Khanid khan (Wikipedia list)')

# ======================================================================================================================
# Khwarazm, Qara Khitai, Chagatai
# ======================================================================================================================
if KHWARAZM_1141:
    d.set_span('P00492', start=1141, source=W, drop_phases=True,
               note_en='From the Battle of Qatwan (1141), which ended Seljuk control; earlier Khwarazmshahs (from 1077) were hereditary '
                       'Seljuk governors whom Sanjar could depose (1138); tributary to Qara Khitai until c. 1210 (V1–V3 met)',
               note_zh='自1141年卡特万之战塞尔柱失控始；此前（1077年起）花剌子模沙为塞尔柱世袭总督，桑贾尔可废之（1138）；至约1210年向西辽纳贡（合V1—V3）')
    for rid in ('R008152', 'R008153'):
        d.delete_ruler(rid, source=W, reason='Seljuk governor before 1141')
    d.set_ruler('R008154', start=1141, source=W, reason='clipped to the span (A.7); Khwarazmshah from 1127 as Seljuk governor')

if not TURGESH_SPLIT:
    d.set_span('P00299', source=W,
               note_en='Qapaghan Qaghan killed Saqal in 711 and the Türgesh were subject to the Second Turkic Khaganate until Suluk '
                       '(of another Türgesh branch) rebuilt the khaganate in 716; kept as one polity because the interruption is thinly attested',
               note_zh='711年默啜可汗杀娑葛，突骑施臣属后突厥，至716年苏禄（突骑施别种）重建汗国；因中断记载单薄，仍作一个政权')

if not KUCHLUG_SPLIT:
    d.set_span('P00515', source=W,
               note_en='The Naiman prince Kuchlug seized the gurkhan Zhilugu in 1211 and ruled in his name until 1213, then as gurkhan; '
                       'counted as the last ruler of Qara Khitai, as by convention; ended by the Mongol conquest (1218)',
               note_zh='1211年乃蛮王子屈出律擒菊儿汗直鲁古，以其名义统治至1213年，此后自为菊儿汗；依惯例计为西辽末主；1218年为蒙古所灭')

if KUCHLUG_SPLIT:
    kq = d.split('P00515', 1211, source=W,
                 new={'name_en': 'Qara Khitai', 'name_zh': '西辽', 'qualifier_en': 'Kuchlug', 'qualifier_zh': '屈出律',
                      'evidence_tier': 'A', 'founder_en': 'Kuchlug', 'founder_zh': '屈出律',
                      'note_en': 'The Naiman prince Kuchlug seized the gurkhan Zhilugu in 1211 and ruled in his name until 1213',
                      'note_zh': '1211年乃蛮王子屈出律擒菊儿汗直鲁古，以其名义统治至1213年'},
                 reason_en='Kuchlug’s usurpation (R2)', reason_zh='屈出律篡位（R2）')
    d.set_span(kq, source=W, note_en='1211 to the Mongol conquest (1218)', note_zh='1211年至1218年为蒙古所灭')

if CHAGATAI_1260:
    d.set_span('P00574', start=1260, source=W, drop_phases=True,
               note_en='From Alghu (1260), who ruled independently of the Great Khan during the Toluid civil war; before 1260 the ulus '
                       'was an appanage whose khans the Great Khans named and deposed (V1); ends with the division of 1346/1347',
               note_zh='自1260年阿鲁忽于托雷系内战中自立始；此前该兀鲁思为封地，其汗由大汗任免（V1）；1346/1347年分裂而终')
    for rid in ruler_ids('P00574', lambda r: r['title_id'] == 'title.khan' or (int(r['end'] or 9999) <= 1260 and r['name_en'] != 'Alghu')):
        d.delete_ruler(rid, source=W, reason='duplicate legacy list (title.khan) or before 1260')
    one = [p for p in d.phases('P00574') if p['start'] == p['end'] == '1260']
    if one:
        nxt = [p for p in d.phases('P00574') if p['start'] == '1261'][0]
        d._note('delete_row', one[0]['phase_id'], f'phases: one-year remnant 1260 merged into {nxt["phase_id"]}', W)
        d.t['phases'].remove(one[0]); d._drop_scope(one[0]['phase_id'], 'one-year remnant after the start moved to 1260')
        set_phase(nxt['phase_id'], start=1260)

# ======================================================================================================================
# Uzbek khanates
# ======================================================================================================================
if BUKHARA_1747:
    d.set_span('P00762', end=1747, source=W, drop_phases=True,
               note_en='Shaybanid (1501–1599) and Janid (1599–1747) khans; ends when the Manghit ataliq Muhammad Rahim took power (1747)',
               note_zh='昔班尼王朝（1501—1599）与札尼王朝（1599—1747）；1747年曼格特部阿塔利克穆罕默德·拉希姆掌权而终')
    d.set_ruler('R014899', source=W, reason='killed 1747')
    d.move_rulers(ruler_ids('P00762', lambda r: int(r['start']) >= 1747), 'P00901', source=W,
                  reason='Manghit period: Janid khans after 1747 were nominal (R2)')
    d.set_span('P00901', start=1747, source=W,
               note_en='Manghit rule from 1747 (Muhammad Rahim, ataliq, khan 1756–1758); Janid khans kept as figureheads until Shah '
                       'Murad took the title emir (1785, renaming)',
               note_zh='1747年起曼格特部统治（穆罕默德·拉希姆，阿塔利克，1756—1758年称汗）；札尼系汗为傀儡，至1785年沙·穆拉德改称埃米尔（改名）')
    for rid in ('R014900', 'R014902', 'R014903'):
        d.set_ruler(rid, source=W, reason='Janid figurehead', note_en='Nominal khan under the Manghit ataliqs', note_zh='曼格特阿塔利克治下之名义汗')
    for rid in ('R014901', 'R014904'):
        d.set_ruler(rid, role='effective_ruler', source=W, reason='Manghit ataliq')
    d.add_ruler('P00901', role='monarch', title_id='title.khan', name_en='Muhammad Rahim Khan', name_zh='穆罕默德·拉希姆汗',
                start=1756, end=1758, source=W, reason='took the title khan 1756')
    set_names('P00901', [('official', 'Khanate of Bukhara', '布哈拉汗国', 1747, 1785),
                         ('official', 'Emirate of Bukhara', '布哈拉埃米尔国', 1785, 1868 if RUSSIA_1868 else 1873)])
    add_rel('P00762', 'P00901', 'succeeded_by', start=1747)

if not BUKHARA_1747:
    d.set_span('P00762', source=W,
               note_en='Shaybanid (1501–1599) and Janid (1599–1785) khans; from 1747 the Manghit ataliqs held power and kept Janid khans '
                       'as figureheads (Muhammad Rahim took the title khan 1756–1758); ends when Shah Murad took the title emir (1785)',
               note_zh='昔班尼王朝（1501—1599）与札尼王朝（1599—1785）；1747年起曼格特部阿塔利克掌权，立札尼系汗为傀儡（穆罕默德·拉希姆1756—1758年称汗）；1785年沙·穆拉德称埃米尔而终')
    for rid in ('R014900', 'R014902', 'R014903'):
        d.set_ruler(rid, source=W, reason='Janid figurehead', note_en='Nominal khan under the Manghit ataliqs', note_zh='曼格特阿塔利克治下之名义汗')
    for rid in ('R014901', 'R014904'):
        d.set_ruler(rid, role='effective_ruler', source=W, reason='Manghit ataliq')
    d.add_ruler('P00762', role='monarch', title_id='title.khan', name_en='Muhammad Rahim Khan', name_zh='穆罕默德·拉希姆汗',
                start=1756, end=1758, source=W, reason='took the title khan 1756',
                note_en='Manghit; after his death the Janid title was restored under Daniyal Biy', note_zh='曼格特部；其死后达尼亚尔·比复立札尼系汗')

if RUSSIA_1868:
    d.set_span('P00901', end=1868, source=W, drop_phases=True,
               note_en=('Manghit rule from 1747; ' if BUKHARA_1747 else '') +
                       'ends with the Treaty of Samarkand (June 1868), which made Bukhara a Russian protectorate (I2); confirmed 1873',
               note_zh=('1747年起曼格特部统治；' if BUKHARA_1747 else '') + '1868年6月撒马尔罕条约使布哈拉成为俄国保护国而终（I2）；1873年再确认')
    d.set_ruler('R016645', end=1868, source=W, reason='clipped to the span (A.7)')
    d.set_span('P00863', end=1868, source=W, drop_phases=True,
               note_en='Ends with the treaty of 1868 by which Khudayar Khan accepted Russian suzerainty (I2); annexed 1876',
               note_zh='1868年条约胡达雅尔汗接受俄国宗主权而终（I2）；1876年被吞并')
    d.set_ruler('R016216', end=1868, source=W, reason='clipped to the span (A.7)')
    for rid in ('R016217', 'R016218'):
        d.delete_ruler(rid, source=W, reason='1875–1876, after the end of the span (1868)')

if KHIVA_SPLIT:
    d.add_term('titles', id='title.inaq', en='Inaq', zh='伊纳克', gender='m', source=W)
    nk = d.split('P00768', KHIVA_SPLIT, source=W,
                 new={'name_en': 'Khanate of Khiva', 'name_zh': '希瓦汗国', 'qualifier_en': 'Qongrat dynasty', 'qualifier_zh': '弘吉剌惕王朝',
                      'founder_en': 'Eltuzer', 'founder_zh': '伊勒图泽尔',
                      'note_en': 'Eltuzer, grandson of the inaq Muhammad Amin, took the title khan in 1804 (R2 by the title rule, v1.10); '
                                 'the Qongrat inaqs had held power through figurehead khans since 1770',
                      'note_zh': '1804年伊纳克穆罕默德·阿敏之孙伊勒图泽尔称汗（R2，依称号规则，v1.10）；弘吉剌惕部伊纳克自1770年起借傀儡汗掌权'},
                 old={'qualifier_en': 'Chinggisid khans', 'qualifier_zh': '成吉思汗系诸汗'},
                 reason_en='Qongrat house takes the title khan (R2, v1.10)', reason_zh='弘吉剌惕家族称汗（R2，v1.10）')
    d.set_span(nk, source=W, note_en='1804 to the Russian protectorate (Treaty of Gandemian, 1873)', note_zh='1804年至1873年成为俄国保护国（甘迭米安条约）')
    d.set_span('P00768', source=W, note_en='Arabshahid khans to c. 1728, then Chinggisid (mostly Kazakh) khans set up by Uzbek tribal leaders; from 1770 the Qongrat inaqs ruled through them; ends when Eltuzer took the title khan (1804)',
               note_zh='约1728年前为阿拉布沙王朝，此后为乌兹别克部落首领所立之成吉思汗系（多为哈萨克）汗；1770年起弘吉剌惕伊纳克借其掌权；1804年伊勒图泽尔称汗而终')
    d.add_ruler('P00768', role='effective_ruler', title_id='title.inaq', name_en='Muhammad Amin Inaq', name_zh='穆罕默德·阿敏·伊纳克',
                start=1770, end=1790, source=W, reason='Qongrat inaq')
    d.add_ruler('P00768', role='effective_ruler', title_id='title.inaq', name_en='Avaz Inaq', name_zh='阿瓦兹·伊纳克',
                start=1790, end=1804, source=W, reason='Qongrat inaq')

if KAZAKH_1781:
    d.add_gap('P00733', last_year=1781, resume_year=1841, source=W,
              reason_en='after Ablai the jüz khans were confirmed or deposed by Russia (V1); khanship abolished 1822–1824')
    kz = d.split('P00733', 1841, source=W, link='',
                 new={'name_en': 'Kazakh Khanate', 'name_zh': '哈萨克汗国', 'qualifier_en': 'Kenesary', 'qualifier_zh': '克涅萨雷',
                      'evidence_tier': 'B', 'founder_en': 'Kenesary Qasymuly', 'founder_zh': '克涅萨雷·卡瑟姆勒',
                      'note_en': 'Kenesary, Ablai’s grandson, was proclaimed khan of the three jüzes in 1841 during his rising against '
                                 'Russia; killed 1847 (gap 60 years > 25, §3.3)',
                      'note_zh': '阿布赉之孙克涅萨雷于反俄起义中于1841年被三玉兹推为汗；1847年被杀（间隔60年>25，§3.3）'},
                 reason_en='restored after 60 years', reason_zh='60年后复立')
    d.set_span('P00733', source=W,
               note_en='Ends with Ablai Khan (1781); afterwards the khans of the jüzes were confirmed or removed by Russia (V1)',
               note_zh='止于阿布赉汗（1781）；此后诸玉兹之汗由俄国确认或废立（V1）')
    d.add_relation(kz, 'P00733', 'restoration_of', source=W)
    d.set_span(kz, source=W, note_en='Kenesary’s rising: khan 1841, killed 1847', note_zh='克涅萨雷起义：1841年称汗，1847年被杀')

# ======================================================================================================================
# Mongolia after 1368
# ======================================================================================================================
if MONGOL_1388:
    d.set_span('P00663', end=1635, source=W)
    khans = (('Jorightu Khan Yesüder', '卓里克图汗也速迭儿', 1388, 1391), ('Engke Khan', '恩克汗', 1391, 1394),
             ('Elbeg Nigülesügchi Khan', '额勒伯克汗', 1394, 1399), ('Gün Temür Khan', '坤帖木儿汗', 1400, 1402),
             ('Örüg Temür Khan', '鬼力赤', 1402, 1408), ('Öljei Temür Khan Bunyashiri', '本雅失里', 1408, 1412),
             ('Delbeg Khan', '答里巴', 1412, 1415), ('Oyiradai Khan', '斡亦剌台汗', 1415, 1425), ('Adai Khan', '阿台汗', 1425, 1438),
             ('Taisun Khan Toghtoa Bukha', '岱总汗脱脱不花', 1438, 1452), ('Agbarjin', '阿噶巴尔济', 1452, 1453),
             ('Esen Taishi', '也先', 1453, 1454), ('Markörgis Khan', '马可古儿吉思', 1454, 1465), ('Molon Khan', '摩伦汗', 1465, 1466),
             ('Manduul Khan', '满都鲁汗', 1475, 1478), ('Dayan Khan', '达延汗', 1479, 1517), ('Bars Bolud Jinong', '巴尔斯博罗特', 1517, 1519),
             ('Bodi Alagh Khan', '博迪阿拉克汗', 1519, 1547), ('Darayisung Gödeng Khan', '达赉逊库登汗', 1547, 1557),
             ('Tümen Jasagtu Khan', '图们札萨克图汗', 1557, 1592), ('Buyan Sechen Khan', '布延彻辰汗', 1592, 1603),
             ('Ligdan Khan', '林丹汗', 1604, 1634), ('Ejei Khan', '额哲', 1634, 1635))
    for n, z, s, e in khans:
        d.add_ruler('P00663', role='monarch', title_id='title.khagan', name_en=n, name_zh=z, start=s, end=e,
                    certainty='disputed' if s < 1479 else '', source=W, reason='khan of the Mongols 1388–1635 (Wikipedia list)',
                    note_en='Choros (Oirat) usurper, not a Borjigin' if n == 'Esen Taishi' else '',
                    note_zh='绰罗斯（瓦剌）篡位者，非孛儿只斤氏' if n == 'Esen Taishi' else '')
    mk = d.split('P00663', 1388, source=W,
                 new={'name_en': 'Mongol Khanate', 'name_zh': '蒙古汗国', 'qualifier_en': 'Later Northern Yuan', 'qualifier_zh': '北元后期',
                      'evidence_tier': 'B', 'founder_en': 'Jorightu Khan Yesüder', 'founder_zh': '卓里克图汗也速迭儿',
                      'note_en': 'Yesüder, of Ariq Böke’s line, killed the Kublaid khan Tögüs Temür (1388) and dropped the dynastic name '
                                 'Great Yuan; the Borjigin khans ruled the eastern Mongols until Ejei surrendered to the Later Jin (1635)',
                      'note_zh': '1388年阿里不哥后裔也速迭儿杀忽必烈系天元帝脱古思帖木儿，废大元国号；孛儿只斤氏诸汗统东蒙古至1635年额哲降后金'},
                 reason_en='Ariq Bökid usurpation and the end of the Yuan dynastic name (R2)', reason_zh='阿里不哥系篡位，废大元国号（R2）')
    d.set_span(mk, source=W, note_en='1388 to 1635; no khan 1466–1475 (the taishis ruled); Esen Taishi’s reign 1453–1454 is shorter than '
               'a year beyond his predecessor and is not treated as a break',
               note_zh='1388—1635年；1466—1475年无汗（太师执政）；也先1453—1454年在位不足一年，不计为断裂')
    d.add_name(mk, 'alternative', 'Tatars', '鞑靼', source=W, note_en='Ming name', note_zh='明代称谓')
    for p in d.phases(mk):
        set_phase(p['phase_id'], name_en='Small khans and Dayan Khan’s reunification', name_zh='小汗时代与达延汗统一',
                  note_en='Oirat ascendancy (1399–1454), reunification under Dayan Khan (1479–1517), division into appanages, '
                          'Ligdan Khan’s defeat by the Later Jin', note_zh='')

# ======================================================================================================================
# Bhutan
# ======================================================================================================================
if BHUTAN_CONT:
    d.set_span('P01054', source=W,
               note_en='The Treaty of Punakha (1910) put Bhutan’s external relations under British advice while Britain undertook not to '
                       'interfere in its internal administration; not treated as a loss of sovereignty or a dependency gap (I2, v1.9)',
               note_zh='1910年普那卡条约使不丹外交受英国指导，英方承诺不干涉其内政；不视为丧失主权或dependency gap（I2，v1.9）')

d.save()
