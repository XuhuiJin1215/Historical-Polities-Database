"""S32 — Stage 2.7, regional pass G04 West Asia, batch B5: polities starting 1800 to the present (44).

Najd and the Saudi states, Jabal Shammar, Asir, Hejaz, Oman, Yemen, the Transcaucasian republics, the post-Ottoman and
post-mandate states, Iran, Israel, Cyprus, the Gulf states and the de facto states. Spans checked against English Wikipedia.
Rules: I1–I3, I2 (+ v1.11 end notes), I5 V1, R1 v1.7, R2 v1.11, v1.9 republics, §3.3 (+ S28 note), §3.3a (+ v1.13 notes).
Decisions are switches below (see notes/sessions/2026-11-02-S32-G04-B5.md). Proposed values are the recommendations.
(P01182 State of Kuwait, on the B5 list of the review sheet, was already merged into P00888 in S31.)

Run from the repo root:  python changes/S32_G04_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S32) -----------------------------------------------------------------------------------------
PRECISION = True          # D1: source, certainty and notes on every B5 span (end notes, special statuses, de facto states)
SECOND_SAUDI = '1887'     # D2: Second Saudi State. Gap 1838–1841 in all options (Khalid bin Saud installed by the Egyptians, V1).
                          #     '1887' = ends 1887 (Ibn Rashid took Riyadh and installed his governor, V1); nominal to 1891
                          #     '1891' = keep the end at the Battle of Mulayda (enwiki, historiography)
SAUDI_1902 = 'one'        # D3: 'one' = Emirate of Riyadh, Nejd and Hasa, Sultanate of Nejd, Kingdom of Hejaz and Nejd and Kingdom of
                          #     Saudi Arabia are one polity 1902– (R1 v1.7: titles and renamings; Third Saudi State);
                          #     'split1932' = one polity 1902–1932 and the Kingdom of Saudi Arabia separate from 1932 (R1: union)
SAUDI_LINEAGE = True      # D4: lineage "Saudi states" (Diriyah, First, Second, Third) + restoration_of links (S31 plan)
ASIR_1926 = True          # D5: Idrisid Emirate of Asir ends 1926 (Treaty of Mecca: Saudi protectorate, I2); nominal to 1930/1934
OMAN = 'continuous'       # D6: 'continuous' = Muscat and Oman + Sultanate of Oman one polity 1856–, no gap (the 1891 bond barred
                          #     only the cession of territory; cf. Bhutan 1910, S21); 'dependency' = one polity with a v1.9
                          #     dependency gap 1891–1970 (enwiki: de facto British protected state); 'keep' = no change
YEMEN_1970 = True         # D7: Kingdom of Yemen to 1970: the royalist government held territory through the civil war (§3.3a,
                          #     like the Southern Ming); restoration_of the Qasimid State
IRAQ = True               # D8: Republic of Iraq 1958–1968 and Ba'athist Iraq 1968–2003 one polity (v1.9: the 1963 and 1968 coups)
SYRIA = 'merge'           # D9: 'merge' = gap 1958–1961 (United Arab Republic) and the republic of 1946–1963 + Ba'athist Syria one
                          #     polity 1946–2024 (§3.3 restoration in 1961; v1.9 for 1963); 2024– stays separate
                          #     'gap_only' = only the gap; 'split1961' = gap, and the 1961– republic separate (restoration_of)
TURKEY_GNA = 'add'        # D10: 'add' = Government of the Grand National Assembly 1920–1923 as its own polity (enwiki; R1: the
                          #      republic proclaimed 1923); 'extend' = Republic of Türkiye from 1920; 'none' = Stage 7
PALESTINE = 'start1994'   # D11 (Xuhui: 1994, with the 1988 proclamation noted as nominal): 'keep' = State of Palestine 1988– kept, recorded as an exception to I1/I3 in its note;
                          #      'start1994' = from the Palestinian Authority (1994); 'remove' = excluded (I1/I3)
RELATIONS = True          # D12: succession relations among B5 polities; restoration_of for the 1991 Caucasian republics;
                          #      stale lineage note of Armenia fixed

d = Data('.', session='S32')
W = 'enwiki'
C, DIS = 'circa', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def rulers(pid, rows, title, role='monarch'):
    for n, z, s, e, *rest in rows:
        note = rest[0] if rest else ('', '')
        d.add_ruler(pid, role=role, title_id=title, name_en=n, name_zh=z, start=s, end=e, note_en=note[0], note_zh=note[1],
                    source=W, reason='ruler per English Wikipedia')


def grades(pid):
    r = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    return {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}


def new_polity(fields, spans, phases, like, why):
    pid = d.add_polity(fields={'region_id': 'reg.west_asia', 'evidence_tier': 'A', **fields}, spans=spans, phases=phases,
                       ratings=grades(like), source=W, reason_en=why)
    d._say(f'{pid} {fields["name_en"]}: grades copied from {like} as a placeholder; review in Stage 3')
    return pid


def fold(keep, others, why_en, why_zh):
    """Merge successive polities into `keep` and fuse the touching spans (R1 v1.7 / v1.9)."""
    for a in others:
        d.merge(keep, a, source=W, reason_en=why_en, reason_zh=why_zh)
    d.join_spans(keep, source=W, reason=why_en)


B5 = ['P00967', 'P00983', 'P01015', 'P01050', 'P01053', 'P01064', 'P01066', 'P01067', 'P01070', 'P01071', 'P01072', 'P01081',
      'P01084', 'P01089', 'P01094', 'P01095', 'P01100', 'P01101', 'P01108', 'P01116', 'P01119', 'P01133', 'P01155', 'P01171',
      'P01188', 'P01194', 'P01215', 'P01217', 'P01232', 'P01235', 'P01238', 'P01239', 'P01275', 'P01285', 'P01293', 'P01303',
      'P01304', 'P01306', 'P01310', 'P01311', 'P01321', 'P01330', 'P01349', 'P01360']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00983': ('Abdullah bin Rashid took Ha\'il (1836) and was confirmed as governor by Imam Faisal; a nominal Saudi vassal with '
                   'hereditary succession from 1848. Took Riyadh in 1887. Conquered by Ibn Saud (November 1921)',
                   '阿卜杜拉·本·拉希德夺取哈伊勒（1836年），获伊玛目费萨尔确认为总督；名义上为沙特附庸，1848年起世袭。1887年取利雅得。1921年11月为伊本·沙特所灭'),
        'P01066': ('Hasan bin Ali al-Aidh, Ottoman-appointed governor, made Upper Asir independent (August 1916) as Ottoman control '
                   'collapsed; Abha taken by Saudi and Idrisi forces (1920)',
                   '奥斯曼所任总督哈桑·本·阿里·阿伊德趁奥斯曼统治崩溃宣布上阿西尔独立（1916年8月）；1920年阿卜哈为沙特与伊德里斯军队攻取'),
        'P01067': ('Sharif Hussein proclaimed the Arab Revolt (June 1916) and took the title of king (October 1916); conquered by the '
                   'Sultanate of Nejd (Jeddah surrendered, December 1925)',
                   '谢里夫侯赛因发动阿拉伯起义（1916年6月），同年10月称王；为内志苏丹国所灭（1925年12月吉达投降）'),
        'P01070': ('Independence 28 May 1918; ended by the Red Army invasion (April 1920)', '1918年5月28日独立；1920年4月红军入侵而亡'),
        'P01071': ('Independence 28 May 1918; Sovietised after the Red Army entered Yerevan (December 1920)',
                   '1918年5月28日独立；1920年12月红军进入埃里温后苏维埃化'),
        'P01072': ('Independence 26 May 1918; ended by the Red Army invasion (February–March 1921)',
                   '1918年5月26日独立；1921年2—3月红军入侵而亡'),
        'P01089': ('Republic proclaimed 29 October 1923 by the Grand National Assembly; one-party period to 1946, the coups of 1960, '
                   '1971 and 1980 and the constitutions of 1924, 1961 and 1982 are phases of the same republic (v1.9)',
                   '1923年10月29日大国民议会宣布共和；1946年前一党时期、1960、1971、1980年政变及1924、1961、1982年宪法均为同一共和国之阶段（v1.9）'),
        'P01094': ('Reza Khan deposed the Qajars and was proclaimed shah (December 1925). The Anglo-Soviet occupation (1941–1946) '
                   'is not a gap: the shah\'s government continued (§3.3a). Ended by the revolution (February 1979)',
                   '礼萨汗废卡扎尔王朝，1925年12月登基为沙。英苏占领（1941—1946年）不构成中断：沙阿政府延续（§3.3a）。1979年2月革命而亡'),
        'P01100': ('Independence from the British Mandate (3 October 1932). The Anglo-Iraqi War and British occupation (1941–1947) are '
                   'not a gap: the monarchy continued (§3.3a). Ended by the 14 July Revolution (1958)',
                   '1932年10月3日脱离英国委任统治独立。英伊战争及英国占领（1941—1947年）不构成中断：王室延续（§3.3a）。1958年7月14日革命而亡'),
        'P01108': ('Independence 22 November 1943. The civil war (1975–1990) and the Syrian and Israeli occupations are not a gap: the '
                   'state and its government continued (§3.3a)',
                   '1943年11月22日独立。内战（1975—1990年）及叙利亚、以色列占领不构成中断：国家与政府延续（§3.3a）'),
        'P01119': ('Independence of the Emirate of Transjordan, a British mandate (1921–1946), as the Hashemite Kingdom of Transjordan '
                   '(25 May 1946); renamed Jordan (1949; v1.7)', '外约旦酋长国（英国委任统治，1921—1946年）于1946年5月25日以外约旦哈希姆王国独立；1949年更名约旦（v1.7）'),
        'P01133': ('Declaration of independence 14 May 1948', '1948年5月14日宣布独立'),
        'P01171': ('Independence 16 August 1960. The coup of 1974 and the Turkish invasion are not a gap: the republic held the south (§3.3a)',
                   '1960年8月16日独立。1974年政变与土耳其入侵不构成中断：共和国据有南部（§3.3a）'),
        'P01188': ('Proclaimed by the 26 September Revolution (1962); the coups of 1967, 1974 and 1978 are phases (v1.9). Merged with '
                   'South Yemen into the Republic of Yemen (22 May 1990)',
                   '1962年9月26日革命所建；1967、1974、1978年政变为其阶段（v1.9）。1990年5月22日与南也门合并为也门共和国'),
        'P01215': ('Independence from Britain as the People\'s Republic of South Yemen (30 November 1967); renamed 1970 (v1.7). '
                   'Merged into the Republic of Yemen (1990)', '1967年11月30日脱离英国独立，称南也门人民共和国；1970年更名（v1.7）。1990年并入也门共和国'),
        'P01232': ('', ''),
        'P01235': ('Independence 15 August 1971 as the State of Bahrain; the emir took the title of king and the state became the '
                   'Kingdom of Bahrain (2002; v1.4, v1.7)', '1971年8月15日以巴林国独立；2002年埃米尔改称国王，国号改为巴林王国（v1.4、v1.7）'),
        'P01238': ('Independence 3 September 1971; British protectorate before (1916–1971)', '1971年9月3日独立；此前为英国保护国（1916—1971年）'),
        'P01239': ('Federation of six Trucial States (2 December 1971); Ras al-Khaimah joined in February 1972',
                   '六个特鲁西尔酋长国组成联邦（1971年12月2日）；哈伊马角于1972年2月加入'),
        'P01275': ('Revolution of 11 February 1979; the Islamic Republic was proclaimed after the referendum of 1 April 1979',
                   '1979年2月11日革命；同年4月1日公投后宣布伊斯兰共和国'),
        'P01285': ('A de facto state dependent on Turkey (the only state recognising it; Turkish troops since 1974), kept as a de facto '
                   'independent state with its own elected government. It starts with the declaration of independence (15 November 1983); '
                   'the Turkish Federated State of Cyprus (1975–1983) claimed only to be a constituent state of a future federation',
                   '依赖土耳其之事实国家（仅土耳其承认；1974年起驻有土军），因自有民选政府而作为事实独立国家收录。始于1983年11月15日独立宣言；'
                   '塞浦路斯土耳其族联邦邦（1975—1983年）仅自称未来联邦之组成邦'),
        'P01303': ('Unification of North and South Yemen (22 May 1990). The southern secession of 1994 lasted weeks (I3). Since 2014 the '
                   'Houthi-led authorities in Sana\'a rule much of the north as a rival government (not recorded; open question)',
                   '南北也门统一（1990年5月22日）。1994年南方分离仅数周（I3）。2014年起胡塞武装控制萨那，作为对立政府统治北方大部（未录；待议）'),
        'P01304': ('Declared 2 September 1991; held Nagorno-Karabakh and surrounding districts with Armenian support (a de facto state). '
                   'After the Azerbaijani offensive of September 2023 the president decreed its dissolution (effective 1 January 2024)',
                   '1991年9月2日宣布成立；在亚美尼亚支持下据有纳戈尔诺-卡拉巴赫及周边地区（事实国家）。2023年9月阿塞拜疆攻势后，总统下令解散（2024年1月1日生效）'),
        'P01306': ('Act of Restoration of Independence (9 April 1991), restoring the independence of the Democratic Republic of Georgia '
                   '(1918); more than 25 years, so a new polity (§3.3)', '《恢复独立法》（1991年4月9日）恢复1918年格鲁吉亚民主共和国之独立；逾25年，故为新政体（§3.3）'),
        'P01310': ('Declaration of independence (23 August 1990), referendum and independence (21 September 1991); the Second Republic '
                   '(§3.3 criterion 4)', '1990年8月23日独立宣言，1991年9月21日公投独立；第二共和国（§3.3第4项）'),
        'P01311': ('Constitutional Act on State Independence (18 October 1991), restoring the Azerbaijan Democratic Republic; more than '
                   '25 years, so a new polity (§3.3)', '《国家独立宪法法》（1991年10月18日）恢复阿塞拜疆民主共和国；逾25年，故为新政体（§3.3）'),
        'P01321': ('De facto state (declared independent 1991; war of 1991–1992); recognised by Russia since 2008 and dependent on it, kept '
                   'as a de facto independent state with its own government', '事实国家（1991年宣布独立；1991—1992年战争）；2008年起获俄罗斯承认并依赖之，因自有政府而作为事实独立国家收录'),
        'P01330': ('De facto state (restoration of the 1925 constitution, July 1992; war of 1992–1993); recognised by Russia since 2008 and '
                   'dependent on it, kept as a de facto independent state with its own government',
                   '事实国家（1992年7月恢复1925年宪法；1992—1993年战争）；2008年起获俄罗斯承认并依赖之，因自有政府而作为事实独立国家收录'),
        'P01349': ('Sovereignty transferred from the Coalition Provisional Authority to the Iraqi Interim Government (28 June 2004); the '
                   'occupation of 2003–2004 ended the earlier republic (v1.9)', '2004年6月28日联盟驻伊临时管理当局向伊拉克临时政府移交主权；2003—2004年占领终结此前之共和国（v1.9）'),
        'P01360': ('Fall of the Assad government (8 December 2024): the rebel coalition dissolved the army, the security services, the '
                   'Ba\'ath Party, parliament and the 2012 constitution; Constitutional Declaration of 13 March 2025 (transitional). A '
                   'revolution that overthrew the state order: new polity (v1.9; cf. Afghanistan 1992, S21)',
                   '阿萨德政府倒台（2024年12月8日）：反对派联军解散军队、安全机构、复兴党、议会及2012年宪法；2025年3月13日颁布过渡期《宪法宣言》。'
                   '推翻国家秩序之革命：新政体（v1.9；参阿富汗1992年，S21）'),
    }
    for pid in B5:
        if pid in ('P01064', 'P01084', 'P01095', 'P01101', 'P01194', 'P01217', 'P01232'):
            continue                                   # folded into another polity below (their notes are written there)
        kw = {}
        if pid in NOTES and NOTES[pid][0]:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)

# ---- D2 Second Saudi State -------------------------------------------------------------------------------------------
drop(['R017346'], 'Khalid bin Saud, installed and garrisoned by the Egyptians (1838–1841): a governor, not a ruler of the polity (V1)')
d.add_gap('P00967', last_year=1838, resume_year=1841, source=W,
          reason_en='Egyptian occupation of Najd; Faisal surrendered and taken to Cairo; Khalid bin Saud installed as governor (V1)')
span('P00967', 1, note_en='Turki bin Abdullah retook Riyadh from the Egyptian garrison (1824): the Second Saudi State. Ends when '
     'Egyptian forces took Faisal captive (December 1838)', note_zh='图尔基·本·阿卜杜拉自埃及驻军手中收复利雅得（1824年）：第二沙特国。1838年12月埃及军队俘费萨尔而止')
END2 = ('After a gap (1838–1841: Egyptian occupation; Khalid bin Saud installed as an Egyptian governor (V1)), Abdullah bin Thunayan of '
        'the Al Thunayan branch of the Al Saud drove out the Egyptian garrison (1841) and Faisal returned from captivity (1843): '
        'same house and title (§3.3). ',
        '经中断（1838—1841年：埃及占领，哈立德·本·沙特为埃及所立之总督（V1））后，沙特家族图奈扬支之阿卜杜拉·本·图奈扬逐出埃及驻军（1841年），'
        '费萨尔自囚禁中归来（1843年）：同一家族、同一称号（§3.3）。')
if SECOND_SAUDI == '1887':
    span('P00967', 2, end=1887, certainty=DIS,
         note_en=END2[0] + 'Ends 1887, when Muhammad bin Rashid of Jabal Shammar took Riyadh and installed a Rashidi governor (V1). '
                           'Nominally continued until the Battle of Mulayda (1891): Abdullah and then Abdul Rahman governed Riyadh '
                           'for the Rashidis, and Abdul Rahman\'s revolt was crushed',
         note_zh=END2[1] + '1887年舍迈尔山之穆罕默德·本·拉希德攻取利雅得并派驻拉希德家族总督而止（V1）。名义上延续至1891年穆莱达之战：'
                           '阿卜杜拉、阿卜杜·拉赫曼相继为拉希德家族治理利雅得，阿卜杜·拉赫曼起事遭镇压')
    d.set_ruler('R017354', end=1887, source=W, reason='Riyadh taken by Ibn Rashid (1887); governor for the Rashidis 1889',
                note_en='governed Riyadh for the Rashidis in 1889', note_zh='1889年为拉希德家族治理利雅得')
    drop(['R017355'], 'Abdul Rahman bin Faisal 1889–1891: governor of Riyadh for the Rashidis, then a failed revolt (after the end, V1)')
else:
    span('P00967', 2, note_en=END2[0] + 'Ended by the Rashidi victory at Mulayda (1891)',
         note_zh=END2[1] + '1891年拉希德家族于穆莱达获胜而亡')

# ---- D3 Third Saudi State --------------------------------------------------------------------------------------------
SAUDI = 'P01050'
if SAUDI_1902 in ('one', 'split1932'):
    parts = ['P01064', 'P01084', 'P01095'] + (['P01101'] if SAUDI_1902 == 'one' else [])
    fold(SAUDI, parts, 'same state under Abdulaziz Al Saud: new titles and names as it grew by conquest, not re-proclamation (R1 v1.7)',
         '阿卜杜勒阿齐兹·阿勒沙特治下同一国家：随征服扩张而更换称号与国名，非重新建国（R1 v1.7）')
    if SAUDI_1902 == 'one':
        d.set_polity(SAUDI, name_en='Saudi Arabia', name_zh='沙特阿拉伯', founder_en='Abdulaziz bin Abdul Rahman Al Saud',
                     founder_zh='阿卜杜勒阿齐兹·本·阿卜杜勒拉赫曼·阿勒沙特', source=W)
        span(SAUDI, note_en='Abdulaziz Al Saud retook Riyadh from the Rashidis (January 1902): the Third Saudi State. Al-Hasa taken (1913), '
                            'Jabal Shammar (1921), Hejaz (1925) and Asir (1926–1930); the king\'s realms were unified as the Kingdom of Saudi '
                            'Arabia (23 September 1932). Titles and names changed with the conquests; the state is one (R1 v1.7)',
             note_zh='阿卜杜勒阿齐兹·阿勒沙特自拉希德家族手中收复利雅得（1902年1月）：第三沙特国。取哈萨（1913年）、舍迈尔山（1921年）、'
                     '汉志（1925年）与阿西尔（1926—1930年）；1932年9月23日国王诸领合一为沙特阿拉伯王国。称号与国名随征服而变，国家为同一（R1 v1.7）')
        names = [('Emirate of Riyadh', '利雅得酋长国', 1902, 1913), ('Emirate of Nejd and Hasa', '内志与哈萨酋长国', 1913, 1921),
                 ('Sultanate of Nejd and its Dependencies', '内志及其属地苏丹国', 1921, 1926),
                 ('Kingdom of Hejaz and Nejd and its Dependencies', '汉志与内志及其属地王国', 1926, 1932),
                 ('Kingdom of Saudi Arabia', '沙特阿拉伯王国', 1932, '')]
        for en, zh, s, e in names:
            d.add_name(SAUDI, 'official', en, zh, start=s, end=e, source=W)
        d.add_name(SAUDI, 'historiographic', 'Third Saudi State', '第三沙特国', start=1902, source=W)
    else:
        d.set_polity(SAUDI, name_en='Emirate of Nejd', name_zh='内志', qualifier_en='Third Saudi State', qualifier_zh='第三沙特国', source=W)
        d.add_relation(SAUDI, 'P01101', 'succeeded_by', start=1932, source=W, note_en='unification of the Kingdom of Hejaz and Nejd (R1)',
                       note_zh='汉志与内志王国统一（R1）')

# ---- D4 Saudi lineage ------------------------------------------------------------------------------------------------
if SAUDI_LINEAGE:
    d.add_relation('P00967', 'P00881', 'restoration_of', source=W,
                   note_en='Turki bin Abdullah, grandson of Muhammad bin Saud, restored Saudi rule six years after the fall of Diriyah; '
                           'a new state by historiography and the 2022 decree (§3.3 criterion 4)',
                   note_zh='穆罕默德·本·沙特之孙图尔基·本·阿卜杜拉于迪里耶陷落六年后恢复沙特统治；史学与2022年敕令皆计为新国家（§3.3第4项）')
    d.add_relation(SAUDI, 'P00967', 'restoration_of', source=W,
                   note_en='Abdul Rahman\'s son retook Riyadh 11 years after Mulayda; the Third Saudi State (§3.3 criterion 4)',
                   note_zh='阿卜杜·拉赫曼之子于穆莱达之战11年后收复利雅得；第三沙特国（§3.3第4项）')
    d.add_lineage('Saudi states', '沙特诸国', ['P00721', 'P00881', 'P00967', SAUDI], source=W,
                  note_en='The Al Saud: the Sheikhdom of Diriyah and the First, Second and Third Saudi States. Gaps: Ottoman-Egyptian '
                          'conquest (1818–1824) and Rashidi rule (1891–1902)',
                  note_zh='沙特家族：迪里耶谢赫国及第一、第二、第三沙特国。其间为奥斯曼-埃及征服（1818—1824年）与拉希德家族统治（1891—1902年）')

# ---- D5 Asir ---------------------------------------------------------------------------------------------------------
if ASIR_1926:
    span('P01053', end=1926,
         note_en='Muhammad al-Idrisi rose against the Ottomans in Tihamat Asir (1907); British treaty (1915); lost Hodeidah to Yemen '
                 '(1925). Ends with the Treaty of Mecca (21 October 1926): Ibn Saud took over its foreign relations and finances, a Saudi '
                 'protectorate (I2). Nominally continued until annexation (1930) and the Treaty of Taif (1934)',
         note_zh='穆罕默德·伊德里斯于提哈迈阿西尔起兵反奥斯曼（1907年）；1915年与英国订约；1925年荷台达失于也门。1926年10月21日《麦加条约》'
                 '由伊本·沙特接管其外交与财政，成为沙特保护国而止（I2）。名义上延续至1930年兼并及1934年《塔伊夫条约》')
    d.set_ruler('R019512', end=1926, source=W, reason='Treaty of Mecca (1926): Saudi protectorate', note_en='under Saudi protection until 1930',
                note_zh='1930年前在沙特保护下')

# ---- D6 Oman ---------------------------------------------------------------------------------------------------------
OM = 'P01015'
if OMAN in ('continuous', 'dependency'):
    if OMAN == 'continuous':
        span(OM, end=1970)
        d.merge(OM, 'P01232', source=W, reason_en='same Al Bu Said state; 1970 was a palace coup and a renaming (R2 v1.10, R1 v1.7)',
                reason_zh='同一布赛义德国家；1970年为宫廷政变与更名（R2 v1.10、R1 v1.7）')
        d.join_spans(OM, source=W, reason='palace coup and renaming of 1970 are not a break')
        span(OM, note_en='Said bin Sultan\'s realm divided at his death: Muscat and Oman under Thuwaini, Zanzibar under Majid (1856; Canning '
                         'Award 1861). The 1891 bond barred only the cession of territory to powers other than Britain; the sultans kept '
                         'their own administration and treaties (1862 Anglo-French guarantee of independence, 1951 treaty), so it is not an '
                         'I2 loss (cf. Bhutan 1910, S21), although dependence on British loans, advisers and officers grew. The interior '
                         'imamate was autonomous under the Treaty of Seeb (1920–1955). Qaboos deposed his father (1970) and renamed the state '
                         'the Sultanate of Oman',
             note_zh='赛义德·本·苏丹卒后其领土分治：马斯喀特和阿曼归苏韦尼，桑给巴尔归马吉德（1856年；1861年坎宁裁决）。1891年之约仅禁止向英国以外'
                     '列强割让领土；苏丹保有自身行政与缔约（1862年英法保证独立，1951年条约），故非I2之丧失（参不丹1910年，S21），惟对英国贷款、'
                     '顾问与军官之依赖日深。内陆伊玛目国依《锡卜条约》自治（1920—1955年）。1970年卡布斯废其父，改国号为阿曼苏丹国')
        d.set_ruler('R018584', end=1913, source=W, reason='reign to 1913 (enwiki)')
        rulers(OM, [('Taimur bin Faisal', '泰穆尔·本·费萨尔', 1913, 1932), ('Said bin Taimur', '赛义德·本·泰穆尔', 1932, 1970)], 'title.sultan')
    else:
        d.merge(OM, 'P01232', source=W, reason_en='same Al Bu Said state; v1.9 dependency gap 1891–1970',
                reason_zh='同一布赛义德国家；v1.9依附中断1891—1970年')
        span(OM, 1, note_en='Said bin Sultan\'s realm divided at his death (1856). Ends with the non-cession bond of 1891: de facto British '
                            'protection', note_zh='赛义德·本·苏丹卒后其领土分治（1856年）。1891年不割让之约成为事实上之英国保护而止')
        span(OM, 2, note_en='After a dependency gap (1891–1970: de facto British protection; the Al Bu Said sultans governed internally), '
                            'Qaboos deposed his father and ended the dependence (1970); renamed the Sultanate of Oman',
             note_zh='经依附中断（1891—1970年：事实上之英国保护，布赛义德苏丹自治内政）后，卡布斯废其父而结束依附（1970年）；改国号为阿曼苏丹国')
    d.set_polity(OM, name_en='Oman', name_zh='阿曼', source=W)
    d.add_name(OM, 'official', 'Sultanate of Muscat and Oman', '马斯喀特和阿曼苏丹国', start=1856, end=1970, source=W)
    d.add_name(OM, 'official', 'Sultanate of Oman', '阿曼苏丹国', start=1970, source=W)

# ---- D7 Kingdom of Yemen ---------------------------------------------------------------------------------------------
if YEMEN_1970:
    span('P01081', end=1970, end_precision='', certainty=DIS,
         note_en='Independence on the Ottoman withdrawal (30 October 1918); Imam Yahya had held the highlands autonomously since the '
                 'Treaty of Daan (1911). After the revolution of 26 September 1962 the royalist government of Muhammad al-Badr held the '
                 'northern highlands through the civil war (not a gap, §3.3a: territory held, like the Southern Ming) until the '
                 'settlement of 1970',
         note_zh='奥斯曼撤军时独立（1918年10月30日）；伊玛目叶海亚自1911年《达安条约》起自治高地。1962年9月26日革命后，穆罕默德·巴德尔之保皇政府'
                 '在内战中据有北部高地（据有领土，不构成中断，§3.3a，同南明），至1970年和解')
    d.set_ruler('R019999', end=1970, source=W, reason='royalist government in the civil war (1962–1970)',
                note_en='deposed in Sana\'a 26 September 1962; led the royalist government until 1970',
                note_zh='1962年9月26日于萨那被废；领导保皇政府至1970年')
    d.add_relation('P01081', 'P00813', 'restoration_of', source=W,
                   note_en='the Hamid al-Din, a branch of the Qasimid house, after Ottoman rule (1849/1872–1918); more than 25 years (§3.3)',
                   note_zh='卡西姆家族旁支哈米德丁家族，继奥斯曼统治（1849/1872—1918年）之后；逾25年（§3.3）')

# ---- D8 Iraq ---------------------------------------------------------------------------------------------------------
IQ = 'P01155'
if IRAQ:
    fold(IQ, ['P01217'], 'the 1968 coup did not end the republic (v1.9)', '1968年政变未终结共和国（v1.9）')
    d.set_polity(IQ, qualifier_en='1958–2003', qualifier_zh='1958—2003年', source=W)
    span(IQ, note_en='14 July Revolution (1958): the monarchy overthrown and the republic proclaimed (R1). The coups of 1963 (Ba\'ath), '
                     '1963 (Arif) and 1968 (Ba\'ath) and the interim constitutions are phases of the same republic (v1.9). Ended by the '
                     'US-led invasion and occupation (April 2003)',
         note_zh='七月十四日革命（1958年）推翻君主制、宣布共和（R1）。1963年复兴党政变、同年阿里夫政变及1968年复兴党政变与各临时宪法均为同一共和国之阶段'
                 '（v1.9）。2003年4月美国主导之入侵与占领而亡')
    d.add_name(IQ, 'historiographic', 'Ba\'athist Iraq', '复兴党伊拉克', start=1968, end=2003, source=W)

# ---- D9 Syria --------------------------------------------------------------------------------------------------------
SY = 'P01116'
if SYRIA in ('merge', 'gap_only', 'split1961'):
    d.add_gap(SY, last_year=1958, resume_year=1961, source=W, reason_en='union with Egypt in the United Arab Republic (1958–1961)')
    span(SY, 1, note_en='Independence on the French evacuation (17 April 1946). The coups of 1949–1954 and the constitution of 1950 '
                        '(enwiki: First and Second Syrian Republics) are phases (v1.9). Ends with the union with Egypt (22 February 1958)',
         note_zh='法军撤离时独立（1946年4月17日）。1949—1954年诸政变及1950年宪法（英文维基：第一、第二叙利亚共和国）为其阶段（v1.9）。1958年2月22日与埃及合并而止')
    GAPN = ('After a gap (1958–1961: union with Egypt in the United Arab Republic), the army coup of 28 September 1961 restored the '
            'Syrian Republic as the Syrian Arab Republic; the 1950 constitution returned and the former president Nazim al-Qudsi was '
            'elected (§3.3; the added "Arab" is a renaming, v1.7). ',
            '经中断（1958—1961年：与埃及合并为阿拉伯联合共和国）后，1961年9月28日军事政变恢复叙利亚共和国，称阿拉伯叙利亚共和国；1950年宪法复行，'
            '前总统纳齐姆·库德西当选（§3.3；增“阿拉伯”为更名，v1.7）。')
    if SYRIA == 'merge':
        fold(SY, ['P01194'], 'the 1963 coup did not end the republic (v1.9)', '1963年政变未终结共和国（v1.9）')
        span(SY, 2, note_en=GAPN[0] + 'The coups of 1962, 1963 (Ba\'ath), 1966 and 1970 and the constitutions of 1964, 1969, 1973 and 2012 '
                                      'are phases of the same republic (v1.9). Ends with the fall of the Assad government (8 December 2024)',
             note_zh=GAPN[1] + '1962、1963（复兴党）、1966、1970年诸政变及1964、1969、1973、2012年宪法为同一共和国之阶段（v1.9）。2024年12月8日阿萨德政府倒台而止')
        dup = [r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] == SY and r['name_en'] == "Lu'ay al-Atassi"]
        drop(dup[1:], 'duplicate row after the merge')
        d.set_polity(SY, name_en='Syrian Arab Republic', name_zh='阿拉伯叙利亚共和国', qualifier_en='1946–2024', qualifier_zh='1946—2024年',
                     source=W)
        d.add_name(SY, 'official', 'Syrian Republic', '叙利亚共和国', start=1946, end=1958, source=W)
        d.add_name(SY, 'official', 'Syrian Arab Republic', '阿拉伯叙利亚共和国', start=1961, end=2024, source=W)
        d.add_name(SY, 'historiographic', 'Second Syrian Republic', '叙利亚第二共和国', start=1950, end=1958, source=W)
        d.add_name(SY, 'historiographic', 'Second Syrian Republic', '叙利亚第二共和国', start=1961, end=1963, source=W,
                   note_en='restored after the union with Egypt', note_zh='与埃及合并结束后恢复')
        d.add_name(SY, 'historiographic', 'Ba\'athist Syria', '复兴党叙利亚', start=1963, end=2024, source=W)
        d.add_relation(SY, 'P01360', 'succeeded_by', start=2024, source=W)
    elif SYRIA == 'gap_only':
        span(SY, 2, note_en=GAPN[0] + 'Ended by the Ba\'athist coup (8 March 1963)', note_zh=GAPN[1] + '1963年3月8日复兴党政变而止')
    else:
        raise SystemExit('split1961: write the split when chosen')
    d.add_relation(SY, 'P01156', 'merged_into', start=1958, source=W)
    d.add_relation(SY, 'P01156', 'split_from', start=1961, source=W)

# ---- D10 Turkey 1920–1923 --------------------------------------------------------------------------------------------
if TURKEY_GNA == 'add':
    gna = new_polity({'name_en': 'Government of the Grand National Assembly', 'name_zh': '大国民议会政府', 'present_day_codes': 'TUR',
                      'founder_en': 'Mustafa Kemal', 'founder_zh': '穆斯塔法·凯末尔'},
                     [{'start': 1920, 'end': 1923,
                       'note_en': 'The Grand National Assembly met in Ankara (23 April 1920) against the occupied Ottoman government; the '
                                  'Constitution of 1921 named the state "State of Turkey". It fought the War of Independence, signed the treaties '
                                  'of Moscow, Kars and Ankara (1921), abolished the sultanate (1 November 1922) and signed the Treaty of Lausanne '
                                  '(July 1923). Ends with the proclamation of the republic (29 October 1923, R1)',
                       'note_zh': '大国民议会于安卡拉召开（1920年4月23日），对抗被占领之奥斯曼政府；1921年宪法定国名为“土耳其国”。领导独立战争，签订'
                                  '莫斯科、卡尔斯、安卡拉诸条约（1921年），废除苏丹制（1922年11月1日），签订《洛桑条约》（1923年7月）。1923年10月29日宣布共和而止（R1）'}],
                     [{'name_en': 'War of Independence', 'name_zh': '独立战争', 'start': 1920, 'end': 1923}], 'P01089',
                     'missing polity: Government of the Grand National Assembly 1920–1923 (enwiki); state form fixed as a republic in 1923 (R1)')
    d.add_ruler(gna, role='head_of_state', title_id='title.president_of_parliament', name_en='Mustafa Kemal', name_zh='穆斯塔法·凯末尔',
                alt_name_en='Atatürk', alt_name_zh='阿塔图尔克', start=1920, end=1923, source=W, reason='President of the Grand National Assembly')
    rulers(gna, [('Mustafa Kemal', '穆斯塔法·凯末尔', 1920, 1921), ('Fevzi Çakmak', '费夫齐·恰克马克', 1921, 1922),
                 ('Rauf Orbay', '劳夫·奥尔拜', 1922, 1923), ('Fethi Okyar', '费特希·奥克亚尔', 1923, 1923)],
           'title.prime_minister', role='head_of_government')
    d.add_relation(gna, 'P01089', 'succeeded_by', start=1923, source=W, note_en='republic proclaimed by the same Assembly (R1)',
                   note_zh='同一议会宣布共和（R1）')
    d.add_relation('P00621', gna, 'succeeded_by', start=1922, source=W, note_en='the Assembly abolished the sultanate (1922)',
                   note_zh='议会废除苏丹制（1922年）')
elif TURKEY_GNA == 'extend':
    span('P01089', start=1920, note_en='Grand National Assembly in Ankara from 23 April 1920 (State of Turkey under the Constitution of '
         '1921); republic proclaimed 29 October 1923 by amending it. The coups and constitutions after 1923 are phases (v1.9)',
         note_zh='1920年4月23日起安卡拉大国民议会（1921年宪法下之土耳其国）；1923年10月29日修宪宣布共和。1923年后诸政变与宪法为其阶段（v1.9）')

# ---- D11 Palestine ---------------------------------------------------------------------------------------------------
if PALESTINE == 'keep':
    span('P01293', note_en='Proclaimed in Algiers (15 November 1988) and recognised by most states; the Palestinian Authority governs parts '
                           'of the West Bank (from 1994) and governed Gaza until 2007, under Israeli control of borders and much of the territory. '
                           'Recorded exception to I1/I3 (no full control of its territory, borders or armed forces), kept as a widely '
                           'recognised state',
         note_zh='1988年11月15日于阿尔及尔宣布建国，获多数国家承认；巴勒斯坦民族权力机构自1994年治理约旦河西岸部分地区，2007年前亦治理加沙，'
                 '边界及大部领土由以色列控制。作为I1/I3之记录例外（未完全控制领土、边界与武装），以广泛承认之国家收录')
elif PALESTINE == 'start1994':
    span('P01293', start=1994,
         note_en='Nominally proclaimed in Algiers (15 November 1988), when the PLO held no territory. Counted from the Palestinian '
                 'Authority (May 1994, Oslo Accords), the first Palestinian government holding territory (I3): Areas A and B of the West '
                 'Bank, and Gaza until 2007, under Israeli control of borders, airspace and Area C (I1 only partly met). Widely '
                 'recognised; UN non-member observer state since 2012 (case note S32)',
         note_zh='1988年11月15日于阿尔及尔名义上宣布建国，时巴解组织未据有领土。自巴勒斯坦民族权力机构（1994年5月，奥斯陆协议）起算，为首个据有领土之'
                 '巴勒斯坦政府（I3）：约旦河西岸A、B区及2007年前之加沙，边界、领空与C区由以色列控制（I1仅部分满足）。获广泛承认；2012年起为联合国观察员国（S32案例说明）')
    d.set_ruler('R022758', start=1994, source=W, reason='span starts 1994 (Palestinian Authority)',
                note_en='President of the State of Palestine (PLO) from 1989; President of the Palestinian Authority from 1994',
                note_zh='1989年起任巴勒斯坦国总统（巴解组织）；1994年起任巴勒斯坦民族权力机构主席')
elif PALESTINE == 'remove':
    d.remove_polity('P01293', reason_en='fails I1/I3: no independent control of territory, borders or armed forces',
                    reason_zh='不符I1/I3：未独立控制领土、边界与武装', source=W)

# ---- D12 relations ---------------------------------------------------------------------------------------------------
if RELATIONS:
    for a, b, y in (('P00903', 'P01094', 1925), ('P01094', 'P01275', 1979), ('P01100', IQ, 1958), (IQ, 'P01349', ''),
                    ('P01081', 'P01188', ''), ('P00983', SAUDI, 1921)):
        d.add_relation(a, b, 'succeeded_by', start=y, source=W)
    d.add_relation('P01067', SAUDI, 'merged_into', start=1925, source=W, note_en='conquered by Ibn Saud, who became King of Hejaz (1926)',
                   note_zh='为伊本·沙特所征服，其于1926年称汉志国王')
    for a in ('P01188', 'P01215'):
        d.add_relation(a, 'P01303', 'merged_into', start=1990, source=W)
    for new, old in (('P01306', 'P01072'), ('P01310', 'P01071'), ('P01311', 'P01070')):
        d.add_relation(new, old, 'restoration_of', source=W, note_en='independence restored after Soviet rule (1920/1921–1991)',
                       note_zh='苏联统治（1920/1921—1991年）后恢复独立')
    L = next(r for r in d.t['lineages'] if r['lineage_id'] == 'L0027')
    L['note_en'] = ('Kingdoms and republics of Armenia; gaps are periods of foreign rule (Seleucid, Roman/Parthian appointees, Arab, '
                    'Byzantine, Mongol, Ottoman, Persian, Russian and Soviet rule). Cilician Armenia lay outside the core territory')
    L['note_zh'] = '亚美尼亚诸王国与共和国；其间为外族统治（塞琉古、罗马/帕提亚所立之君、阿拉伯、拜占庭、蒙古、奥斯曼、波斯、俄国与苏联）。奇里乞亚亚美尼亚不在核心地域'
    d._touch('lineages'); d._note('set_lineage', 'L0027', 'note: removed the stale "Arsacid Armenia to be added in G04 B2"', W)

d.save()
