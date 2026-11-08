"""S33 — Stage 2.8, regional pass G05 North and East Africa, batch B1: polities starting before 1 CE (26).

Ancient Egypt from the Early Dynastic Period to the Ptolemies, Carthage, Kush, D'mt, Numidia and Mauretania.
Spans checked against English Wikipedia (Egyptian dates: conventional chronology as in enwiki).
Rules: I2, I5 V1 (+ S28 client kingdoms, S30 Rus model), §3.2, R2 v1.11, §3.3a, v1.11 end notes.
Decisions are switches below (see notes/sessions/2026-11-03-S33-G05-B1.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S33_G05_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S33) -----------------------------------------------------------------------------------------
PRECISION = True       # D1: precision, source and notes on every B1 span (Egyptian dates circa before 664 BCE)
EGYPT_SAME_HOUSE = True  # D2: the two Egyptian boundaries that fall inside one ruling house are not polity boundaries (§3.2):
                       #     Early Eleventh Dynasty -> Middle Kingdom (Mentuhotep II continued his father's Theban kingdom);
                       #     Seventeenth Dynasty -> New Kingdom (Ahmose I, son of Seqenenre Tao, brother of Kamose).
                       #     New Kingdom ends c. 1077 (death of Ramesses XI), removing the overlap with the 21st Dynasty
CARTHAGE = 'keep'      # D3: 'keep' = c. 814 BCE (foundation; Tyre received tribute and offerings but did not govern it, cf. v1.9);
                       #     'c550' = from independence from Tyre (enwiki infobox: mid-6th century BCE)
NUMIDIA_46 = True      # D4: Numidia ends 46 BCE (Thapsus: Juba I dead, Africa Nova); Juba II (30–25 BCE) was installed by Octavian
                       #     (V1) and is removed. Roman interventions within the house before 46 (105, 81 BCE) follow the Rus model
MAURETANIA_33 = True   # D5: Mauretania ends 33 BCE (Bocchus II bequeathed it to Rome; direct rule 33–25); Juba II, Cleopatra
                       #     Selene II and Ptolemy were Roman-installed client rulers (V1, removed); nominal to 40 CE
EGYPT_LINEAGE = True   # D6: lineage "Ancient Egypt" for the main line of the Egyptian state (rival dynasties stay outside)
RELATIONS = True       # D7: succession relations among the B1 polities

d = Data('.', session='S33')
W = 'enwiki'
C, CEN, DIS = 'circa', 'century', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


EGY_EARLY = ['P00001', 'P00002', 'P00005', 'P00006', 'P00007', 'P00010', 'P00014', 'P00015', 'P00016', 'P00018', 'P00021',
             'P00022', 'P00040', 'P00055', 'P00063', 'P00070']           # dates circa (conventional chronology)
LATE = ['P00077', 'P00093', 'P00100', 'P00101', 'P00108']
OTHER = ['P00064', 'P00066', 'P00073', 'P00118', 'P00123']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00001': ('Unification of Upper and Lower Egypt under the First Dynasty (Narmer); First and Second Dynasties. Dates in the '
                   'conventional chronology', '第一王朝（纳尔迈）统一上下埃及；第一、第二王朝。年代依通行年表'),
        'P00002': ('Third to Sixth Dynasties at Memphis. Kept apart from the Early Dynastic Period by historiography; the descent of the '
                   'Third Dynasty from Khasekhemwy (through Nimaathap) is probable but not established (S28 note)',
                   '孟菲斯第三至第六王朝。史学与早王朝时期分立；第三王朝经尼玛阿哈普出自哈塞海姆威之说可能但未确证（S28说明）'),
        'P00005': ('Memphite kings after Pepi II (the Seventh Dynasty of Manetho is probably fictitious)', '佩皮二世之后之孟菲斯诸王（曼涅托之第七王朝或属虚构）'),
        'P00006': ('Herakleopolitan kings of the First Intermediate Period; conquered by Mentuhotep II', '第一中间期赫拉克利奥波利斯诸王；为孟图霍特普二世所灭'),
        'P00014': ('Delta kings at Avaris in the Second Intermediate Period', '第二中间期阿瓦里斯之三角洲诸王'),
        'P00015': ('Short-lived Upper Egyptian kingdom at Abydos', '阿拜多斯之短命上埃及王国'),
        'P00016': ('Hyksos kings at Avaris; expelled by Ahmose I', '阿瓦里斯之希克索斯诸王；为雅赫摩斯一世所逐'),
        'P00018': ('Theban kings in the Second Intermediate Period; ended by the Hyksos', '第二中间期底比斯诸王；为希克索斯所灭'),
        'P00040': ('Smendes, son-in-law of Ramesses XI, ruled from Tanis while the High Priests of Amun governed Upper Egypt. Kept apart '
                   'from the New Kingdom: historiography treats the Third Intermediate Period as a new regime (R2 v1.11)',
                   '拉美西斯十一世之婿斯门德斯据塔尼斯称王，上埃及由阿蒙大祭司统治。与新王国分立：史学视第三中间期为新政权（R2 v1.11）'),
        'P00055': ('Shoshenq I, Libyan chief and commander under Psusennes II, succeeded peacefully; a distinct dynasty by historiography '
                   '(R2 v1.11). Rival kings from c. 837 (Twenty-third Dynasty)', '利比亚酋长、普苏森尼斯二世麾下统帅舍順克一世和平继位；史学视为另一王朝（R2 v1.11）。约前837年起有对立诸王（第二十三王朝）'),
        'P00063': ('Rival line in Upper and Middle Egypt alongside the Twenty-second Dynasty', '与第二十二王朝并立于上、中埃及之对立王系'),
        'P00070': ('Saite kings Tefnakht and Bakenranef; Bakenranef killed by Shabaka of Kush (c. 720)', '赛斯诸王泰夫纳赫特与巴肯拉内夫；约前720年巴肯拉内夫为库施之沙巴卡所杀'),
        'P00077': ('Psamtik I, son of Necho I, succeeded as an Assyrian vassal king and reunified Egypt (by 656); vassal status with '
                   'hereditary succession does not end a polity (I5, Rus model). Ended by the Persian conquest (Pelusium, 525)',
                   '尼科一世之子普萨美提克一世以亚述附庸王继位，656年前统一埃及；世袭继承之附庸地位不终结政体（I5，罗斯模式）。525年佩鲁西亚之战为波斯所灭'),
        'P00093': ('Amyrtaeus of Sais revolted against Persia (404); overthrown by Nepherites I (398 or 399)', '赛斯之阿米尔泰俄斯起兵反波斯（前404年）；为尼斐利提斯一世所推翻（前398或399年）'),
        'P00100': ('Kings of Mendes; overthrown by Nectanebo I (380)', '门德斯诸王；为内克塔内布一世所推翻（前380年）'),
        'P00101': ('Ended by the Persian reconquest under Artaxerxes III (343/342)', '阿尔塔薛西斯三世重新征服埃及而亡（前343/342年）'),
        'P00108': ('Ptolemy I, satrap from 323, took the royal title (305). Roman restorations within the house (Ptolemy XII, 55 BCE; '
                   'Cleopatra VII, 47 BCE) follow the Rus model (S30). Ended by Octavian\'s conquest (30 BCE)',
                   '托勒密一世自前323年为总督，前305年称王。罗马在王室内部之扶立（前55年托勒密十二世、前47年克娄巴特拉七世）依罗斯模式（S30）。前30年屋大维征服而亡'),
        'P00066': ('Napatan kingdom from Alara (c. 780); ruled Egypt as the Twenty-fifth Dynasty (c. 744–656); capital moved to Meroë; '
                   'ended c. 350 (Aksumite invasion). Meroitic rulers after 10 BCE not yet recorded',
                   '自阿拉拉起之纳帕塔王国（约前780年）；以第二十五王朝统治埃及（约前744—656年）；后迁都麦罗埃；约350年阿克苏姆入侵而亡。前10年后之麦罗埃诸王尚未录入'),
        'P00073': ('Kingdom in Tigray and Eritrea known from inscriptions of its mukarribs; rulers not yet recorded', '据其穆卡里布铭文所知之提格雷与厄立特里亚王国；统治者尚未录入'),
    }
    for pid in EGY_EARLY:
        kw = {'start_precision': C, 'end_precision': C}
        if pid in NOTES:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)
    for pid in LATE:
        kw = {'end_precision': C} if pid == 'P00101' else {}
        if pid in NOTES:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)
    span('P00066', start_precision=C, end_precision=C, note_en=NOTES['P00066'][0], note_zh=NOTES['P00066'][1])
    span('P00073', start_precision=CEN, end_precision=CEN, note_en=NOTES['P00073'][0], note_zh=NOTES['P00073'][1])

# ---- D2 Egypt: boundaries inside one house ---------------------------------------------------------------------------
if EGYPT_SAME_HOUSE:
    # Early Eleventh Dynasty -> Middle Kingdom
    span('P00007', end=-2060)                      # touch the Middle Kingdom so the spans can be fused
    d.merge('P00010', 'P00007', source=W, reason_en='same Theban house: Mentuhotep II succeeded Intef III and reunified Egypt (§3.2)',
            reason_zh='同一底比斯王室：孟图霍特普二世继因特夫三世并重新统一埃及（§3.2）')
    d.join_spans('P00010', source=W, reason='same house (§3.2)')
    span('P00010', start_precision=C, end_precision=C,
         note_en='Theban kingdom of the Eleventh Dynasty (Intefs), which Mentuhotep II extended over all Egypt by conquering Herakleopolis '
                 '(c. 2050); Twelfth Dynasty (Amenemhat I, the vizier, an internal takeover, R2 v1.11) and Thirteenth Dynasty',
         note_zh='第十一王朝（因特夫诸王）之底比斯王国，孟图霍特普二世攻灭赫拉克利奥波利斯（约前2050年）而统一全埃及；第十二王朝（维齐尔阿蒙涅姆赫特一世，内部夺权，R2 v1.11）与第十三王朝')
    d.add_name('P00010', 'historiographic', 'Early Eleventh Dynasty (Thebes)', '第十一王朝前期（底比斯）', start=-2150, end=-2061, source=W)
    d.add_name('P00010', 'historiographic', 'Middle Kingdom', '中王国', start=-2055, end=-1650, source=W,
               note_en='Conventional period, from Mentuhotep II\'s reunification (c. 2055/2040) to the end of the Thirteenth Dynasty; '
                       'some end it c. 1782 or c. 1700 (Xuhui, S33: the polity starts with the Theban kingdom before it)',
               note_zh='通行分期，自孟图霍特普二世统一（约前2055/2040年）至第十三王朝末；或止于约前1782或前1700年（S33：政体始于其前之底比斯王国）')
    # Seventeenth Dynasty -> New Kingdom
    span('P00022', start=-1550, end=-1077)
    d.merge('P00022', 'P00021', source=W, reason_en='same Theban house: Ahmose I, son of Seqenenre Tao and brother of Kamose, expelled the '
            'Hyksos (§3.2)', reason_zh='同一底比斯王室：塞格嫩拉·陶之子、卡摩斯之弟雅赫摩斯一世驱逐希克索斯（§3.2）')
    d.join_spans('P00022', source=W, reason='same house (§3.2)')
    span('P00022', start_precision=C, end_precision=C,
         note_en='Theban kingdom of the Seventeenth Dynasty, which Ahmose I extended over all Egypt by expelling the Hyksos (c. 1550); '
                 'Eighteenth to Twentieth Dynasties (Horemheb and Ramesses I: internal successions, R2 v1.11). Ends with the death of '
                 'Ramesses XI (c. 1077)',
         note_zh='第十七王朝之底比斯王国，雅赫摩斯一世驱逐希克索斯（约前1550年）而统一全埃及；第十八至第二十王朝（霍朗赫布与拉美西斯一世：内部继承，R2 v1.11）。'
                 '约前1077年拉美西斯十一世卒而止')
    d.add_name('P00022', 'historiographic', 'Seventeenth Dynasty (Thebes)', '第十七王朝（底比斯）', start=-1580, end=-1550, source=W)
    d.add_name('P00022', 'historiographic', 'New Kingdom', '新王国', start=-1550, end=-1077, source=W,
               note_en='Conventional period, Eighteenth to Twentieth Dynasties, c. 1550–1077/1069 (radiocarbon places the start 1570–1544) '
                       '(S33: the polity starts with the Theban kingdom before it)',
               note_zh='通行分期，第十八至第二十王朝，约前1550—1077/1069年（放射性碳测年定其始于前1570—1544年）（S33：政体始于其前之底比斯王国）')
else:
    span('P00022', start=-1550, end=-1077)

# ---- D3 Carthage -----------------------------------------------------------------------------------------------------
CARN = ('Founded from Tyre (traditionally 814 BCE); Tyre received tribute and offerings but did not govern it; independence from '
        'Tyre is placed in the 7th–6th century. Magistrates after 308 BCE not yet recorded. Destroyed by Rome (146 BCE)',
        '自推罗建城（传统定为前814年）；推罗受其贡奉而不治其政；脱离推罗独立之年定于前7至前6世纪。前308年后之执政官尚未录入。前146年为罗马所毁')
if CARTHAGE == 'keep':
    span('P00064', start_precision=C, note_en=CARN[0], note_zh=CARN[1])
else:
    span('P00064', start=-550, start_precision=C, certainty=DIS, drop_phases=True,
         note_en='Independent of Tyre from the mid-6th century BCE (founded c. 814). ' + CARN[0].split('; ', 2)[2],
         note_zh='前6世纪中叶起脱离推罗独立（约前814年建城）。' + CARN[1].split('；', 2)[2])

# ---- D4 Numidia ------------------------------------------------------------------------------------------------------
if NUMIDIA_46:
    span('P00123', end=-46,
         note_en='Masinissa united the Massylii and Masaesyli with Roman support (202). Roman settlements after the Jugurthine War (105) '
                 'and Pompey\'s restoration of Hiempsal II (81) kept the throne in the house (Rus model, S30). Ends at Thapsus (46): Juba I '
                 'died and eastern Numidia became Africa Nova. Nominally continued under Juba II, installed by Octavian (30–25 BCE)',
         note_zh='马西尼萨在罗马支持下统一马西里与马塞西里（前202年）。朱古达战争后之罗马安排（前105年）与庞培扶立希耶姆普萨尔二世（前81年）皆在王室之内（罗斯模式，S30）。'
                 '前46年塔普苏斯之战，朱巴一世死，东努米底亚成为新阿非利加行省而止。名义上延续于屋大维所立之朱巴二世（前30—前25年）')
    drop(['R002822'], 'Juba II, installed by Octavian as client king of Numidia (30–25 BCE): after the end (V1)')

# ---- D5 Mauretania ---------------------------------------------------------------------------------------------------
if MAURETANIA_33:
    span('P00118', end=-33, start_precision=C, drop_phases=True,
         note_en='Kingdom of the Mauri, known from Baga (c. 225 BCE). Ends 33 BCE, when Bocchus II died and bequeathed it to Rome '
                 '(direct rule 33–25). Nominally continued as a Roman client kingdom under Juba II, a Numidian prince installed by '
                 'Augustus (25 BCE), and his son Ptolemy until Caligula had him killed (40 CE) (I5 V1)',
         note_zh='毛里人之王国，自巴加（约前225年）始见。前33年博库斯二世卒，遗赠罗马（前33—前25年直辖）而止。名义上作为罗马附庸王国延续于奥古斯都所立之'
                 '努米底亚王子朱巴二世（前25年）及其子托勒密，至40年卡利古拉杀之（I5 V1）')
    drop(['R002777', 'R002778', 'R002779'], 'Roman-installed client rulers of Mauretania (25 BCE–40 CE): after the end (V1)')

# ---- D6 lineage ------------------------------------------------------------------------------------------------------
MAIN = ['P00001', 'P00002', 'P00005', 'P00010', 'P00022', 'P00040', 'P00055', 'P00077', 'P00093', 'P00100', 'P00101', 'P00108']
if EGYPT_LINEAGE:
    if not EGYPT_SAME_HOUSE:
        MAIN += ['P00007', 'P00021']
    d.add_lineage('Ancient Egypt', '古埃及', MAIN, source=W,
                  note_en='The main line of the Egyptian state from the First Dynasty to the Ptolemies. Rival kingdoms of the intermediate '
                          'periods (Herakleopolis, the Delta, Abydos, the Hyksos, Thebes in the 16th Dynasty, the 23rd and 24th Dynasties) '
                          'stand outside it; gaps are Hyksos, Kushite, Assyrian and Persian rule',
                  note_zh='自第一王朝至托勒密王朝之埃及国家主线。中间期之对立王国（赫拉克利奥波利斯、三角洲、阿拜多斯、希克索斯、第十六王朝底比斯、第二十三与二十四王朝）'
                          '不在其内；其间为希克索斯、库施、亚述与波斯统治')

# ---- D7 relations ----------------------------------------------------------------------------------------------------
if RELATIONS:
    for a, b, y in (('P00001', 'P00002', -2686), ('P00002', 'P00005', -2181), ('P00005', 'P00006', -2160), ('P00006', 'P00010', -2050),
                    ('P00016', 'P00022', -1550), ('P00022', 'P00040', -1077), ('P00040', 'P00055', -943),
                    ('P00093', 'P00100', -398), ('P00100', 'P00101', -380), ('P00101', 'P00108', '')):
        d.add_relation(a, b, 'succeeded_by', start=y, source=W)

d.save()
