"""S29 — Stage 2.7, regional pass G04 West Asia, batch B2: polities starting 1–999 CE (34).

Late antique Arab client kingdoms, the Sasanians and the caliphates, the Iranian and Caucasian dynasties of the
"Iranian Intermezzo", and the Armenian and Georgian kingdoms. Spans checked against English Wikipedia (and Iranica where
enwiki is thin). Rules: I1, I2, I5 (V1), R2 v1.11 (external conquest splits), §3.3 with the S28 case note (established
descent; the gap weighed with the other criteria), §3.3a, v1.11 end notes, A.7.
Decisions are switches below (see notes/sessions/2026-11-02-S29-G04-B2.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S29_G04_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S29) -----------------------------------------------------------------------------------------
PRECISION = True      # D1: precision, certainty and the enwiki source on every B2 span
ABBASID = True        # D2: Abbasid Caliphate ends 945 (Buyids take Baghdad: external conquest; the caliphs become
                      #     figureheads); the caliphs' own state in Iraq from 1152 (disputed) to 1258 is a new polity
                      #     (restoration_of); lineage Abbasid Caliphate (Xuhui, S29)
ARSACID = 'A'         # D3 (Xuhui chose A): Arsacid Armenia. 'A' = two polities: c. 186–252 (the self-perpetuating Arsacid line from
                      #     Vagharsh II) and 287–387 (Tiridates III's restoration; gap 368–370); before 186 the throne was
                      #     filled by Parthian and Roman appointees (V1). 'B' = not added now (decide later). See report.
HAMDANID = True       # D4: Hamdanids split into the Emirate of Mosul 929–979 and the Emirate of Aleppo 945–1004
GHASSANID_584 = True  # D5: Ghassanids end 584 (Byzantines arrest al-Nu'man VI; the federation breaks up)
SMALL_FIXES = True    # D6: Kinda c. 450–528; Qarinvand to 839; Rawwadid c. 955–1071; Uqaylid from 990
BAVAND = True         # D7: Bavand gap 825–839 (Mazyar's conquest); the Kinkhwariyya line 1238–1349 is a new polity
                      #     (28-year gap after the Khwarazmian conquest, descent through a female line)
GAPS = True           # D8: gaps in the Saffarids (913–923; restored by Abu Ja'far Ahmad, agnatic Saffarid) and the
                      #     Ziyarids (981–997; Qabus restored)
SAMANID_875 = True    # D9: Samanids from 875 (until then Tahirid sub-governors: V1); Samanids and Ghaznavids moved to
                      #     the Central Asia region
KARS = True           # D10: add the Kingdom of Vanand (Kars) 963–1065, vassal of Bagratid Armenia

d = Data('.', session='S29')
W = 'enwiki'
C, CE, DIS = 'circa', 'century', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def kings(pid, rows, title='title.king'):
    for n, z, s, e, *rest in rows:
        prec = rest[0] if rest else ''
        note = rest[1] if len(rest) > 1 else ('', '')
        d.add_ruler(pid, role='monarch', title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=prec,
                    end_precision=prec, note_en=note[0], note_zh=note[1], source=W, reason='ruler per English Wikipedia')


def new_polity(parent, *, fields, start, end, phase_en, phase_zh, note_en, note_zh, reason, sp='', ep='', cert='',
               region='reg.west_asia', codes='TUR'):
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == parent)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    f = {'region_id': region, 'present_day_codes': codes, 'evidence_tier': 'A'}
    f.update(fields)
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': sp, 'end_precision': ep,
                                         'certainty': cert, 'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades copied from {parent} as a placeholder; review in Stage 3')
    return nid


# ---- D1 precision (spans not otherwise changed below are verified here) ----------------------------------------------
if PRECISION:
    S = {
        'P00155': (None, None, CE, '', DIS, ('Founding under Jafnah (c. 220) is traditional; Ghassanid phylarchs are documented from c. 500',
                                            '贾夫纳立国（约220年）为传说；伽珊尼德部落首领约500年起有据')),
        'P00158': (None, None, '', '', '', None), 'P00162': (None, None, '', '', '', None),
        'P00267': (None, None, '', '', '', None), 'P00273': (None, None, '', '', '', None),
        'P00276': (None, None, C, '', '', None), 'P00286': (None, None, '', '', '', None),
        'P00321': (None, None, C, '', '', ('Leon II throws off Byzantine suzerainty (c. 778); united with Iberia under Bagrat III (1008)',
                                          '利昂二世摆脱拜占庭宗主（约778年）；1008年于巴格拉特三世治下与伊比利亚合并')),
        'P00330': (None, None, '', '', '', None), 'P00331': (None, None, '', '', '', None),
        'P00353': (None, None, '', '', '', None), 'P00359': (None, None, C, '', '', None),
        'P00360': (None, None, '', '', '', None), 'P00361': (None, None, '', '', '', None),
        'P00364': (None, None, C, '', '', None),
        'P00370': (None, None, '', '', '', ('Ruled by a council of six (al-ʿIqdāniyya) after 977; ended by the Uyunids (1077)',
                                           '977年后由六人会议统治；1077年为乌云王朝所灭')),
        'P00383': (None, None, '', '', '', None), 'P00393': (None, None, '', '', '', None),
        'P00403': (None, None, '', '', '', None), 'P00406': (None, None, '', '', '', None),
        'P00428': (None, None, C, '', '', None), 'P00433': (None, None, '', '', '', None),
        'P00434': (None, None, '', '', '', None), 'P00436': (None, None, C, '', '', None),
    }
    for pid, (s, e, sp, ep, cert, note) in S.items():
        kw = {'start_precision': sp, 'end_precision': ep, 'certainty': cert}
        if note:
            kw['note_en'], kw['note_zh'] = note
        span(pid, **kw)

# ---- D2 Abbasids -----------------------------------------------------------------------------------------------------
if ABBASID:
    d.set_ruler('R005688', end=945, source=W, reason='clipped to the span (A.7); deposed by Mu\'izz al-Dawla in January 946')
    drop(['R005689', 'R005690', 'R005691', 'R005692', 'R005693', 'R005694', 'R005695', 'R005696'],
         'caliph without temporal power under the Buyids and Seljuks (945–1157); recorded in the span note')
    d.set_ruler('R005697', start=1152, source=W, reason='caliph from 1136; ruler of the restored caliphal state from 1152',
                note_en='caliph from 1136', note_zh='1136年即哈里发位')
    d.add_gap('P00313', last_year=945, resume_year=1152, source=W,
              reason_en='Buyid conquest of Baghdad (945); Buyid and then Seljuk sultans ruled Iraq, the caliphs kept only religious authority')
    ab2 = d.split('P00313', 1152, link=None, source=W,
                  new={'name_en': 'Abbasid Caliphate', 'name_zh': '阿拔斯王朝', 'qualifier_en': 'restored',
                       'qualifier_zh': '复国', 'founder_en': 'al-Muqtafi', 'founder_zh': '穆克塔菲',
                       'note_en': '', 'note_zh': ''},
                  reason_en='the caliphs regain a state of their own in Iraq after more than two centuries (§3.3 criterion 5)',
                  reason_zh='逾两个世纪后哈里发在伊拉克重获自有国家（§3.3第5条）')
    d.add_relation(ab2, 'P00313', 'restoration_of', source=W)
    span('P00313', 1, end_precision='', note_en='Ends when the Buyid Mu\'izz al-Dawla took Baghdad (945). Nominally continued: the caliphs '
         'kept their title and religious authority under the Buyids (945–1055) and Seljuks (1055–1152)',
         note_zh='白益王朝穆仪兹·道拉攻占巴格达（945年）而止。名义上延续：哈里发在白益（945—1055年）与塞尔柱（1055—1152年）治下保有称号与宗教权威')
    span(ab2, 1, certainty=DIS, note_en='After Sultan Mas\'ud\'s death (October 1152) al-Muqtafi (caliph from 1136), with his own army, took Wasit and '
         'al-Hilla and expelled the Seljuk Turks from Iraq; the failed Seljuk siege of Baghdad (1157) confirmed it. Alternative dates: 1157; '
         'enwiki infobox 1165 ("Abbasids declare independence from Seljuks", event not identified). Ended by the Mongol sack of Baghdad (1258)',
         note_zh='苏丹马苏德卒（1152年10月）后，穆克塔菲（1136年即位）以自有军队攻取瓦西特与希拉，将塞尔柱突厥人逐出伊拉克；1157年塞尔柱围攻巴格达失败而得确认。另说1157年；英文维基信息框作1165年（“阿拔斯宣布脱离塞尔柱独立”，具体事件未查明）。1258年蒙古攻陷巴格达而亡')
    d.add_lineage('Abbasid Caliphate', '阿拔斯王朝', ['P00313', ab2], source=W,
                  note_en='The Abbasid caliphate 750–945 and its restoration as a state in Iraq 1152–1258; between them the caliphs kept their '
                          'title under Buyid and Seljuk rule (945–1152). The Cairo shadow caliphs (1261–1517) are not a polity',
                  note_zh='阿拔斯哈里发国（750—945年）及其在伊拉克复国（1152—1258年）；其间（945—1152年）哈里发在白益与塞尔柱统治下保有称号。开罗傀儡哈里发（1261—1517年）不作政权收录')

# ---- D3 Arsacid Armenia ------------------------------------------------------------------------------------------------
LIN_ARMENIA = next(p['lineage_id'] for p in d.t['polities'] if p['polity_id'] == 'P00137')
if ARSACID == 'A':
    A_F = {'name_en': 'Kingdom of Armenia', 'name_zh': '亚美尼亚王国', 'present_day_codes': 'ARM;TUR;AZE;IRN',
           'lineage_id': LIN_ARMENIA}
    a1 = new_polity('P00137', fields={**A_F, 'qualifier_en': 'Arsacid', 'qualifier_zh': '阿尔沙克王朝',
                                      'founder_en': 'Vagharsh II', 'founder_zh': '瓦加尔什二世'},
                    start=186, end=252, sp=C, cert=DIS, codes='ARM;TUR;AZE;IRN',
                    phase_en='Arsacid kingdom', phase_zh='阿尔沙克王朝',
                    note_en='From Vagharsh II (Vologases II), whose descendants held the throne by inheritance (Iranica: the first Arsacid of '
                            'Armenia to found a line). Before him (52–186) the throne was filled by Parthian princes and Roman appointees in turn '
                            '(Tiridates I, Vagharsh I, Sohaemus …). Ended by Shapur I\'s conquest (252)',
                    note_zh='始于瓦加尔什二世，其后裔世袭王位（伊朗百科：亚美尼亚阿尔沙克王室首位开创世系者）。此前（52—186年）王位轮流由帕提亚王子与罗马所立者占据（梯里达底一世、瓦加尔什一世、索海姆斯等）。252年沙普尔一世征服而止',
                    reason='Arsacid Kingdom of Armenia, first period (D3)')
    kings(a1, [('Vagharsh II', '瓦加尔什二世', 186, 198, C), ('Khosrov I', '霍斯罗夫一世', 198, 217, '', ('captured by Caracalla c. 214–216', '约214—216年为卡拉卡拉所俘')),
               ('Tiridates II', '梯里达底二世', 217, 252)])
    a2 = new_polity('P00137', fields={**A_F, 'qualifier_en': 'Arsacid, restored', 'qualifier_zh': '阿尔沙克王朝复国',
                                      'founder_en': 'Tiridates III', 'founder_zh': '梯里达底三世'},
                    start=287, end=387, sp=C, cert=DIS, codes='ARM;TUR;AZE;IRN',
                    phase_en='Restored Arsacid kingdom', phase_zh='阿尔沙克王朝复国',
                    note_en='Tiridates III, son of Khosrov II, restored with Roman help after 35 years of Sasanian rule (287; Peace of Nisibis 298). '
                            'Ended by the partition between Rome and Persia (387). Nominally continued in Persarmenia until 428 under kings named '
                            'by the Sasanians (Khosrov IV, Vramshapuh, Artaxias IV)',
                    note_zh='霍斯罗夫二世之子梯里达底三世于萨珊统治35年后借罗马之助复国（287年；298年尼西比斯和约）。387年罗马与波斯瓜分而止。名义上在波斯亚美尼亚延续至428年，诸王由萨珊所立（霍斯罗夫四世、弗拉姆沙普赫、阿尔塔什斯四世）',
                    reason='Arsacid Kingdom of Armenia, restored (D3; gap 252–287 over 25 years: §3.3)')
    kings(a2, [('Tiridates III', '梯里达底三世', 287, 330, C), ('Khosrov III', '霍斯罗夫三世', 330, 339),
               ('Tiran', '蒂兰', 339, 350, C), ('Arshak II', '阿尔沙克二世', 350, 368, C), ('Pap', '帕普', 370, 374),
               ('Varazdat', '瓦拉兹达特', 374, 378), ('Arshak III', '阿尔沙克三世', 378, 387),
               ('Vagharsh III', '瓦加尔什三世', 378, 386, '', ('co-king with Arshak III', '与阿尔沙克三世共治'))])
    d.add_gap(a2, last_year=368, resume_year=370, source=W, reason_en='Shapur II occupied Armenia after capturing Arshak II',
              note_en='Pap, son of Arshak II, restored by Valens (370)', note_zh='阿尔沙克二世之子帕普由瓦伦斯扶立复位（370年）')
    d.add_relation(a2, a1, 'restoration_of', source=W)
    for r in d.t['relations']:   # S28's Orontid -> Artaxiad link: a start year cannot fall inside both spans (gap 200-189)
        if (r['from_id'], r['to_id'], r['type']) == ('P01400', 'P00137', 'succeeded_by') and r['start']:
            d._note('set_relation', 'P01400->P00137', f'start {r["start"]} -> ∅ (gap between the two polities)', W)
            r['start'] = ''; d._touch('relations')

# ---- D4 Hamdanids ----------------------------------------------------------------------------------------------------
if HAMDANID:
    drop(['R006656', 'R006657'], 'Abbasid commander / governor before the emirate became hereditary and independent (929)')
    drop(['R006662', 'R006663'], 'returned to Mosul 989–990 by permission of the Buyid Baha al-Dawla, after the end of the emirate')
    al = new_polity('P00362', fields={'name_en': 'Emirate of Aleppo', 'name_zh': '阿勒颇埃米尔国', 'qualifier_en': 'Hamdanid',
                                      'qualifier_zh': '哈姆丹王朝', 'founder_en': 'Sayf al-Dawla', 'founder_zh': '赛夫·道拉'},
                    start=945, end=1004, codes='SYR;TUR', phase_en='Hamdanid Aleppo', phase_zh='哈姆丹王朝阿勒颇',
                    note_en='Sayf al-Dawla takes Aleppo (944/945); Byzantine tributary from 969 (tribute only). The ghulam Lu\'lu\' ruled as regent for '
                            'the last two Hamdanids (1002–1004), then alone',
                    note_zh='赛夫·道拉取阿勒颇（944/945年）；969年起向拜占庭纳贡（仅纳贡）。古拉姆卢卢为末二位哈姆丹王子摄政（1002—1004年），其后自立',
                    reason='Hamdanid Emirate of Aleppo: a separate state from the Mosul emirate, with its own rulers (D4)')
    d.set_ruler('R006659', start=945, source=W, reason='Aleppo taken 944/945; reign in Aleppo counted from 945')
    d.move_rulers(['R006659', 'R006661', 'R006664'], al, source=W, reason='Hamdanid rulers of Aleppo (D4)')
    span('P00362', start=929, end=979, certainty=DIS, drop_phases=True,
         note_en='Nasir al-Dawla makes the Mosul governorship a practically independent hereditary emirate (929; firm control from 935). '
                 'Ended by the Buyid conquest (978/979)',
         note_zh='纳西尔·道拉使摩苏尔总督职成为实际独立的世袭埃米尔国（929年；935年起稳固控制）。白益王朝征服（978/979年）而止')
    d.set_polity('P00362', name_en='Emirate of Mosul', name_zh='摩苏尔埃米尔国', qualifier_en='Hamdanid', qualifier_zh='哈姆丹王朝',
                 founder_en='Nasir al-Dawla', founder_zh='纳西尔·道拉', source=W)
    for pid in ('P00362', al):
        d.add_name(pid, 'historiographic', 'Hamdanid dynasty', '哈姆丹王朝', source=W)

# ---- D5 Ghassanids ---------------------------------------------------------------------------------------------------
if GHASSANID_584:
    span('P00155', end=584, note_en='Founding under Jafnah (c. 220) is traditional; phylarchs documented from c. 500. Ends 584, when the '
         'Byzantines arrested al-Nu\'man VI and the federation broke up into a loose tribal coalition (Jabala ibn al-Ayham led Byzantine Arab allies to 638)',
         note_zh='贾夫纳立国（约220年）为传说；部落首领约500年起有据。584年拜占庭拘押努阿曼六世、联盟瓦解为松散部落联合而止（贾巴拉·本·艾亚姆率拜占庭阿拉伯盟军至638年）')
    d.set_ruler('R003343', end=584, source=W, reason='arrested by the Byzantines in 584')
    drop(['R003344', 'R003345'], 'leaders of the fragmented tribal coalition after 584')

# ---- D6 small fixes --------------------------------------------------------------------------------------------------
if SMALL_FIXES:
    span('P00195', start=450, start_precision=C, certainty=DIS,
         note_en='Hujr Akil al-Murar established over Ma\'add by the Himyarite king (c. 450); ends with al-Harith ibn Amr\'s death (528), after which '
                 'his sons\' domains fragmented (enwiki: c. 550)',
         note_zh='希木叶尔国王立胡吉尔·阿基勒·穆拉尔统治马阿德（约450年）；哈里斯·本·阿姆尔卒（528年）而止，其后诸子领地分裂（英文维基：约550年）')
    span('P00246', end=839, start_precision=C, certainty=DIS, drop_phases=True,
         note_en='Karin granted lands in Tabaristan by Khosrow I (550s). Ends with Mazyar\'s capture by the Tahirids (839); later Qarinvands were minor '
                 'vassal lords (to the 11th century)',
         note_zh='卡伦于550年代受霍斯劳一世封赐塔巴里斯坦领地。马兹亚尔为塔希尔王朝所擒（839年）而止；其后卡伦家族为附庸小领主（至11世纪）')
    span('P00372', start=955, end=1071, start_precision=C,
         note_en='Abu\'l-Hayja Husayn I succeeds as Rawwadid amir of Tabriz (c. 955); Seljuk vassal from 1054; Alp Arslan deposed Mamlan II (1070/1071). '
                 'Later Rawwadids in Maragha (Ahmadil, to 1116) were Seljuk governors',
         note_zh='阿布·海加·侯赛因一世继为大不里士拉瓦德埃米尔（约955年）；1054年起附庸塞尔柱；阿尔斯兰废马姆兰二世（1070/1071年）。其后马拉盖之拉瓦德家族（艾哈迈迪勒，至1116年）为塞尔柱总督',
         drop_phases=True)
    drop(['R006711'], 'Seljuk-era governor of Maragha after the end of the polity')
    kings('P00372', [('Abu\'l-Hayja Husayn I', '阿布·海加·侯赛因一世', 955, 988, C), ('Abu\'l-Hayja Mamlan I', '阿布·海加·马姆兰一世', 988, 1001)],
          title='title.amir_aimier')
    span('P00439', start=990, note_en='Muhammad ibn al-Musayyab took Mosul from the Hamdanids (990); lost Mosul in 1096',
         note_zh='穆罕默德·伊本·穆萨亚卜从哈姆丹王朝手中夺取摩苏尔（990年）；1096年失摩苏尔')
    kings('P00439', [('Muhammad ibn al-Musayyab', '穆罕默德·伊本·穆萨亚卜', 990, 996)], title='title.amir_aimier')

# ---- D7 Bavand -------------------------------------------------------------------------------------------------------
if BAVAND:
    d.add_gap('P00282', last_year=825, resume_year=839, source=W,
              reason_en='Mazyar (Qarinvand) killed Shapur and held the Bavand lands (825–839)',
              note_en='Qarin I, son of Shahriyar I, restored by the Abbasids after Mazyar\'s fall (839)',
              note_zh='沙赫里亚尔一世之子卡林一世于马兹亚尔败亡后由阿拔斯王朝扶立复位（839年）')
    d.add_gap('P00282', last_year=1210, resume_year=1238, source=W,
              reason_en='Rustam V murdered; Tabaristan incorporated into the Khwarazmian Empire, then Mongol occupation')
    kin = d.split('P00282', 1238, link=None, source=W,
                  new={'name_en': 'Bavand dynasty', 'name_zh': '巴文德王朝', 'qualifier_en': 'Kinkhwariyya', 'qualifier_zh': '金赫瓦尔支',
                       'founder_en': 'Ardashir II', 'founder_zh': '阿尔达希尔二世', 'note_en': '', 'note_zh': ''},
                  reason_en='Ardashir II, descended from Rustam V\'s sister, restored Bavand rule at Amol after 28 years (S28 case note: '
                            'descent through a female line and a gap over 25 years)',
                  reason_zh='阿尔达希尔二世（鲁斯塔姆五世姊妹之后裔）于28年后在阿莫勒恢复巴文德统治（S28案例：经女系承嗣且中断逾25年）')
    d.add_relation(kin, 'P00282', 'restoration_of', source=W)
    span('P00282', 1, start_precision=C, certainty=DIS, note_en='Founding by Bav (651) is traditional; the dynasty enters documented history after 760 (Sharwin I)',
         note_zh='巴夫立国（651年）为传说；760年后（沙尔温一世）始有文献记载')
    span('P00282', 2, note_en='Kayusiyya line to c. 1006 (then Ziyarid vassals), Ispahbadiyya line 1074–1210 at Sari; ended when Rustam V was murdered '
         'and Tabaristan annexed by the Khwarazmshah (1210)',
         note_zh='卡尤斯支至约1006年（其后附庸齐亚尔王朝），伊斯帕赫巴德支1074—1210年都萨里；鲁斯塔姆五世遇害、塔巴里斯坦并入花剌子模而止（1210年）')
    span(kin, 1, note_en='Ilkhanid vassals; ended by the Afrasiyab conquest (1349)', note_zh='伊儿汗国附庸；1349年为阿夫拉西亚卜王朝所灭')

# ---- D8 gaps ---------------------------------------------------------------------------------------------------------
if GAPS:
    d.add_gap('P00350', last_year=913, resume_year=923, source=W, reason_en='Samanid occupation of Sistan (Amr ibn Ya\'qub\'s revolt 912–913 suppressed)',
              note_en='Abu Ja\'far Ahmad, great-grandson of Ya\'qub\'s brother Ali, raised to the throne at Zarang (923): same house in the male line, '
                      'same title, ten-year gap (§3.3)',
              note_zh='雅库布之弟阿里之曾孙阿布·贾法尔·艾哈迈德于扎兰季即位（923年）：同一王室男系、同一称号、中断十年（§3.3）')
    d.add_gap('P00402', last_year=981, resume_year=997, source=W, reason_en='Buyid occupation of Gorgan and Tabaristan; Qabus in exile with the Samanids',
              note_en='Qabus himself restored (997/998)', note_zh='卡布斯本人复位（997/998年）')

# ---- D9 Samanids and regions -----------------------------------------------------------------------------------------
if SAMANID_875:
    drop(['R006062'], 'Tahirid sub-governor before the Samanids held Transoxiana in their own right (V1)')
    d.set_ruler('R006063', start=875, source=W, reason='invested with all Transoxiana by the caliph (875); in Samarkand from 864',
                note_en='in Samarkand from 864', note_zh='864年起据撒马尔罕')
    span('P00329', start=875, note_en='Nasr I invested by the caliph with all Transoxiana (875), after the fall of the Tahirids; until then the Samanids '
         'were sub-governors appointed under the Tahirids (from 819)',
         note_zh='塔希尔王朝覆灭后纳斯尔一世受哈里发册封统辖整个河中（875年）；此前萨曼家族为塔希尔王朝下属总督（自819年）')
    d.set_polity('P00329', region_id='reg.central_asia', present_day_codes='UZB;TJK;TKM;AFG;IRN', source=W)
    d.set_polity('P00433', region_id='reg.central_asia', present_day_codes='AFG;PAK;IRN;IND', source=W)

# ---- D10 Kars --------------------------------------------------------------------------------------------------------
if KARS:
    ka = new_polity('P00434', fields={'name_en': 'Kingdom of Vanand', 'name_zh': '瓦南德王国', 'founder_en': 'Mushegh I',
                                      'founder_zh': '穆舍赫一世'},
                    start=963, end=1065, codes='TUR', phase_en='Bagratid kingdom of Kars', phase_zh='卡尔斯巴格拉图尼王国',
                    note_en='Founded by Mushegh, brother of Ashot III, with the royal title (963); Gagik-Abas ceded it to Byzantium (1065)',
                    note_zh='阿绍特三世之弟穆舍赫获王号立国（963年）；1065年加吉克-阿巴斯割让予拜占庭',
                    reason='missing polity: Kingdom of Vanand (Kars), 963–1065, Bagratid vassal kingdom like Tashir-Dzoraget')
    kings(ka, [('Mushegh I', '穆舍赫一世', 963, 984), ('Abas', '阿巴斯', 984, 1029), ('Gagik-Abas', '加吉克-阿巴斯', 1029, 1065)])
    d.add_name(ka, 'alternative', 'Kingdom of Kars', '卡尔斯王国', source=W)
    d.add_relation(ka, 'P00359', 'vassal_of', start=963, end=1045, source=W)

d.save()
