"""S215 — S3-G06-B29a: Cyprus, Yemen and the Gulf states after 1960 (B29 split into B29a/B29b by Xuhui's choice, S215).
Legacy polities checked, re-phased and sourced: the Republic of Cyprus (P01171), the Turkish Republic of Northern Cyprus (P01285), the Yemen Arab
Republic (P01188), the People's Democratic Republic of Yemen (P01215), the Republic of Yemen (P01303), the Kingdom of Bahrain (P01235), the State of
Qatar (P01238) and the United Arab Emirates (P01239). Tested: the Houthi government (S184 C277: part of P01303), the Democratic Republic of Yemen of 1994
(i3, recorded), Qatar's `restoration_of` (S211 D6 check: kept).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S215-G06-B29a.md. Template: changes/S214_G06_B28.py.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 The Turkish Republic of Northern Cyprus (P01285): 'a' kept as a polity from the declaration of 15 November 1983 (R8 a: a proclaimed state with its own
     elected government, assembly, courts and budget; Turkish troops and subsidies are an alliance it accepts, and its voters have twice elected leaders
     whom Ankara opposed: Akıncı 2015, Erhürman 2025) | 'b' recorded i2 (T2/T3: Turkish army, money and recognition alone sustain it); P01285 removed and
     the north is an administration row 1974– under Türkiye.

Run from the repo root:  python changes/S215_G06_B29a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S215')
CYP, TRNC, YAR, PDRY, YEM, BHR, QAT, UAE = 'P01171', 'P01285', 'P01188', 'P01215', 'P01303', 'P01235', 'P01238', 'P01239'
LEGA = [CYP, TRNC, YAR, PDRY, YEM, BHR, QAT, UAE]
DATE = '2026-11-18'
W = 'enwiki'
WA = 'reg.west_asia'
UK, TUR, SAU, ISR, USA, IRP, KYE = 'P00859', 'P01089', 'P01050', 'P01133', 'P00895', 'P01094', 'P01081'
TAG = ('S3-G06-B29a (S215): ', 'S3-G06-B29a（S215）：')
CLIO = 'cliopatria'
POP = 'popdata_web'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

WSY, QDLQ, CYM, REUY, AJY = 'worldstatesmen_yemen', 'qdl_qatar_adviser_1950', 'cyprus_mail_trnc_2026', 'reuters_yemen_houthis_2026', 'aljazeera_yemen_aden_2026'
for args in [
        (WSY, 'B. Cahoon, WorldStatesmen.org, "Yemen" (chronology; read through a search extract)', 'https://www.worldstatesmen.org/Yemen.html', DATE,
         'Search extract: 27 Sep 1962 Yemen Arab Republic; 30 Nov 1967 independence of Yemen (Aden) from Britain (People\'s Republic of South Yemen); 30 Nov 1970 People\'s Democratic '
         'Republic of Yemen; 22 May 1990 unification as the Republic of Yemen; 21 May – 7 Jul 1994 former South Yemen in secession as the Democratic Republic of Yemen.'),
        (QDLQ, 'Qatar Digital Library, India Office Records: Bahrain Political Agency, "Annual Administration Report for the Year 1949" (IOR/R/15/2/305) and Coll 30/219 "Affairs in Qatar" '
         '(IOR/L/PS/12/2296), with the QDL article "Petroleum and the politics of non-interference: the first Political Officer in Qatar" (read through search extracts)',
         'https://www.qdl.qa/en/archive/81055/vdc_100026748344.0x000092', DATE,
         'Search extracts: on 19 August 1949 the British told Shaikh Abdullah that all the articles of the 1916 treaty had come into force and named a Political Officer for Qatar; '
         'the new ruler Ali agreed to employ a British police officer (Cochrane, from September 1949) and an Adviser (Group Captain Plant, from February 1950, by a five-year agreement); '
         'HMG listed "a sound administration in the State" among its aims in Qatar\'s internal affairs.'),
        (CYM, 'Cyprus Mail, "December date set for Turkish Cypriot legislative elections" (9 October 2026), with Kiprinform (2026) on the coalition and the leadership election of October 2025 '
         '(read through search extracts)', 'https://cyprus-mail.com/2026/10/09/december-date-set-for-turkish-cypriot-legislative-elections', DATE,
         'Search extracts: Unal Ustel, prime minister since May 2022, faces his first election in December 2026; Ersin Tatar, the ruling coalition\'s endorsed candidate in the leadership '
         'election of October 2025, was defeated by the opposition candidate (Tufan Erhürman).'),
        (REUY, 'Reuters (M. Ghobari), "Houthis seize ground on Yemen\'s southern coast, edge closer to Aden" (16 November 2026) and "Yemen\'s Houthis advance to within 80 km of Aden" '
         '(2 November 2026), via Al-Monitor (read through search extracts)', 'https://www.al-monitor.com/originals/2026/11/houthis-seize-ground-yemens-southern-coast-edge-closer-aden', DATE,
         'Search extracts: Houthi fighters seized territory on the southern coast after Saudi-backed government forces fell back to defend Aden; the violence has shattered the 2022 '
         'UN-brokered truce in a war that began in 2014, when the Houthis drove the government from Sanaa.'),
        (AJY, 'Al Jazeera, "Houthis edge closer to Aden as Yemeni forces pull out of Bab al-Mandeb" (16 November 2026) and "Houthis control key shipping route after gains along Yemen\'s Red '
         'Sea coast" (11 September 2026) (read through search extracts)', 'https://www.aljazeera.com/news/2026/11/16/houthis-edge-closer-to-aden-as-yemeni-forces-pull-out-of-bab-al-mandeb', DATE,
         'Search extracts: forces aligned with the internationally recognised government face a potentially catastrophic situation as Houthi forces advance on Aden, the temporary capital; '
         'in September 2026 the Houthis took the Red Sea coast and the Bab al-Mandeb route (Mokha, 10 September).')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEGA:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='polity-level legacy row; every phase graded under rubric v2.1', source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 1. Republic of Cyprus (P01171)
CY = ('The Republic of Cyprus, independent on 16 August 1960 under the Zürich and London Agreements (1959) and the Treaties of Establishment, Guarantee and Alliance; Britain kept '
      'the Sovereign Base Areas of Akrotiri and Dhekelia (administration row). The bicommunal constitution broke down in the intercommunal violence of December 1963: the Turkish Cypriot '
      'ministers and deputies withdrew, UNFICYP arrived (1964) and the Turkish Cypriots held enclaves outside the government\'s control until 1974. The coup of the Greek junta and EOKA-B '
      '(15 July 1974) and the Turkish invasion (20 July and 14–16 August 1974) left the republic holding the south only; it is not a gap (§3.3a): the same constitution, president and '
      'institutions continued, and the occupied north counts to no polity until 1983 (administration row) and then to P01285. A presidential republic; EU member from 1 May 2004, euro '
      'from 2008. ' + T_A[0] + '1960 (the constitution and the treaties).')
CYz = ('塞浦路斯共和国，依《苏黎世—伦敦协定》（1959年）及《建国条约》《保证条约》《同盟条约》于1960年8月16日独立；英国保留阿克罗蒂里与泽凯利亚主权基地区（见管辖地行）。两族共治宪法于1963年12月族群暴力中瓦解：'
       '土族塞人部长与议员退出，联合国驻塞维和部队进驻（1964年），土族塞人据守政府控制以外之飞地至1974年。希腊军政府与“埃奥卡-B”政变（1974年7月15日）及土耳其入侵（1974年7月20日与8月14—16日）'
       '使共和国仅余南部；此非间断（§3.3a）：同一宪法、总统与机构延续，被占之北部1983年前不计入任何政体（见管辖地行），其后计入P01285。总统共和制；2004年5月1日加入欧盟，2008年起用欧元。' + T_A[1] + '1960年（宪法与条约）。')
SPN(CYP, 1, 'enwiki;' + CLIO, CY, CYz, start=1960, end='', start_precision='exact', end_precision='')
d.set_polity(CYP, enwiki='Cyprus', wikidata='Q229', source=W)
rp(CYP, [P(1960, 1974, 'The bicommunal republic', '两族共和国',
           'From independence (16 August 1960): Makarios III and Vice-President Küçük, the constitutional crisis and the violence of 1963–1964, UNFICYP, the Turkish Cypriot enclaves, the crisis of 1967, until the coup of 15 July 1974.',
           '自独立（1960年8月16日）起：马卡里奥斯三世与副总统库楚克，1963—1964年宪政危机与暴力，联合国维和部队，土族塞人飞地，1967年危机，至1974年7月15日政变止。'),
         P(1974, 2004, 'The divided island', '分裂之岛',
           'From the coup and the Turkish invasion (1974): the refugees, Makarios\'s return and death (1977), the recovery led by tourism, banking and shipping, the talks of Kyprianou, Vassiliou and Clerides, until EU accession (1 May 2004).',
           '自政变与土耳其入侵（1974年）起：难民，马卡里奥斯复归与去世（1977年），以旅游、银行与航运带动之复苏，基普里亚努、瓦西利乌与克利里季斯之谈判，至加入欧盟（2004年5月1日）止。'),
         P(2004, '', 'Cyprus in the European Union', '欧盟中之塞浦路斯',
           'From the Annan Plan referendum and EU accession (2004): the euro (2008), the financial crisis and the bail-in (2012–2013), the gas finds, the failed talks at Crans-Montana (2017), Christodoulides\'s presidency, to the present.',
           '自安南计划公投与加入欧盟（2004年）起：欧元（2008年），金融危机与自救（2012—2013年），天然气发现，克莱恩-蒙塔纳谈判失败（2017年），赫里斯托杜利季斯任总统，至今。')], src='enwiki;' + CLIO)

# ------------------------------------------------------------------ 1b. Turkish Republic of Northern Cyprus (P01285; D1 a: kept as a polity)
TR = ('The Turkish Republic of Northern Cyprus, proclaimed by the Turkish Cypriot assembly on 15 November 1983 over the north held by the Turkish army since 1974 (Turkish-occupied northern '
      'Cyprus, administration row 1974–1983). Nominal start: 1975 (the Turkish Federated State of Cyprus of 13 February 1975, which claimed only to be a constituent state of a future '
      'federation; I3). Recognised by Türkiye alone; the UN Security Council called the declaration legally invalid (Resolution 541). D1 a: kept as a polity under R8 a (a proclaimed state '
      'governing a defined territory): it has its own constitution (1985), elected president and assembly, courts, budget and police, while Turkish troops, subsidies and the Turkish lira are '
      'an alliance it accepts (§2 I2: limits); its voters elected leaders whom Ankara opposed (Akıncı 2015; Erhürman over the endorsed Tatar, October 2025; Cyprus Mail). A semi-presidential '
      'republic. Legislative elections are set for December 2026 (Cyprus Mail). ' + T_A[0] + '1983 (the declaration and the assembly\'s acts).')
TRz = ('北塞浦路斯土耳其共和国，1983年11月15日由土族塞人议会宣布成立，辖1974年起土耳其军队所据之北部（土耳其占领下之北塞浦路斯，1974—1983年见管辖地行）。'
       '名义起始：1975年（1975年2月13日之塞浦路斯土耳其族邦，仅自称未来联邦之组成邦；I3）。仅土耳其承认；联合国安理会称该宣言在法律上无效（第541号决议）。D1 a：依R8 a作为政体保留（宣告之国家并治理明确领土）：'
       '有自身宪法（1985年）、民选总统与议会、法院、预算与警察，土耳其驻军、补贴与土耳其里拉为其接受之同盟（§2 I2：限制）；其选民曾选出安卡拉反对之领导人（2015年阿金吉；2025年10月埃尔许尔曼胜过获支持之塔塔尔；《塞浦路斯邮报》）。'
       '半总统共和制。议会选举定于2026年12月（《塞浦路斯邮报》）。' + T_A[1] + '1983年（宣言与议会文书）。')
SPN(TRNC, 1, 'enwiki;' + CYM, TR, TRz, start=1983, end='', start_precision='exact', end_precision='')
d.set_polity(TRNC, enwiki='Northern Cyprus', wikidata='Q23681', source=W)
rp(TRNC, [P(1983, 2004, 'Denktaş\'s state', '登克塔什之国',
            'From the declaration of 15 November 1983: the constitution of 1985, Denktaş\'s presidency and Eroğlu\'s governments, the settlers from Türkiye, the banking crisis of 2000, the opening of the crossings (April 2003), until the Annan Plan referendum (24 April 2004).',
            '自1983年11月15日宣言起：1985年宪法，登克塔什任总统与埃罗格鲁诸政府，来自土耳其之移民，2000年银行危机，开放过境点（2003年4月），至安南计划公投（2004年4月24日）止。'),
          P(2004, '', 'After the Annan Plan', '安南计划之后',
            'From the referendum of 2004, in which the north voted yes: Talat\'s and Akıncı\'s presidencies, the university and construction boom, the lira crisis, Tatar\'s two-state policy, Erhürman\'s election (2025), to the present.',
            '自2004年公投（北方投赞成票）起：塔拉特与阿金吉任总统，大学与建筑繁荣，里拉危机，塔塔尔之两国方案，埃尔许尔曼当选（2025年），至今。')], src='enwiki;' + CYM)

# ------------------------------------------------------------------ 1c. Yemen Arab Republic (P01188)
YSRC = 'enwiki;' + WSY
YA = ('The Yemen Arab Republic, proclaimed by the Free Officers under Abdullah al-Sallal after they shelled the palace of the new imam Muhammad al-Badr (26–27 September 1962; WorldStatesmen). '
      'The civil war with the royalists (the Kingdom of Yemen, P01081, to 1970) was fought with Egyptian troops (to 1967) against Saudi-backed tribes; the coups of November 1967 and June 1974 '
      'and Saleh\'s accession (1978) are phases of the same republic (v1.9). Military rule under Sallal, the civilian Republican Council of al-Iryani (1967–1974), the Military Command Council '
      'of al-Hamdi and al-Ghashmi (1974–1978), then Saleh\'s personal rule with the General People\'s Congress (1982). Merged with the PDRY into the Republic of Yemen (22 May 1990). '
      + T_A[0] + '1962 (the revolutionary command\'s proclamations).')
YAz = ('阿拉伯也门共和国，自由军官在阿卜杜拉·萨拉勒领导下炮击新伊玛目穆罕默德·巴德尔之宫殿后宣布成立（1962年9月26—27日；WorldStatesmen）。'
       '与保王派（也门王国，P01081，至1970年）之内战，共和方得埃及驻军（至1967年），对方为沙特支持之部落；1967年11月与1974年6月政变及萨利赫上台（1978年）为同一共和国之阶段（v1.9）。'
       '萨拉勒之军政，伊里亚尼之文职共和委员会（1967—1974年），哈姆迪与加什米之军事指挥委员会（1974—1978年），其后萨利赫依全国人民大会（1982年）之个人统治。1990年5月22日与民主也门合并为也门共和国。'
       + T_A[1] + '1962年（革命指挥部之宣告）。')
SPN(YAR, 1, YSRC, YA, YAz, start=1962, end=1990, start_precision='exact', end_precision='exact')
d.set_polity(YAR, enwiki='Yemen Arab Republic', wikidata='Q267584', source=W)
rp(YAR, [P(1962, 1967, 'Sallal and the Egyptian war', '萨拉勒与埃及之战',
           'From the revolution of 26 September 1962: Sallal\'s military government, the civil war against the royalists, the Egyptian expeditionary force, until the bloodless coup of 5 November 1967.',
           '自1962年9月26日革命起：萨拉勒之军政府，对保王派之内战，埃及远征军，至1967年11月5日不流血政变止。'),
         P(1967, 1974, 'The Republican Council', '共和委员会',
           'From the coup of 1967: al-Iryani\'s Republican Council, the siege of Sanaa (1967–1968), the reconciliation with the royalists (1970), the constitution of 1970, the war with South Yemen (1972), until the coup of 13 June 1974.',
           '自1967年政变起：伊里亚尼之共和委员会，萨那之围（1967—1968年），与保王派和解（1970年），1970年宪法，与南也门之战（1972年），至1974年6月13日政变止。'),
         P(1974, 1978, 'Al-Hamdi\'s corrective movement', '哈姆迪之纠正运动',
           'From the June 13 Corrective Movement (1974): al-Hamdi\'s Military Command Council, the cooperatives and the remittance boom, his assassination (1977), al-Ghashmi\'s presidency, until his assassination (24 June 1978).',
           '自六月十三日纠正运动（1974年）起：哈姆迪之军事指挥委员会，合作社与侨汇繁荣，其遇刺（1977年），加什米任总统，至其遇刺（1978年6月24日）止。'),
         P(1978, 1990, 'Saleh\'s North Yemen', '萨利赫之北也门',
           'From Saleh\'s election (17 July 1978): the war of 1979 with the South, the National Democratic Front rebellion, the General People\'s Congress (1982), oil at Marib (1984), until unification (22 May 1990).',
           '自萨利赫当选（1978年7月17日）起：1979年与南方之战，民族民主阵线叛乱，全国人民大会（1982年），马里卜石油（1984年），至统一（1990年5月22日）止。')], src=YSRC)

# ------------------------------------------------------------------ 1d. People's Democratic Republic of Yemen (P01215)
SY = ('South Yemen, independent from Britain on 30 November 1967 as the People\'s Republic of South Yemen under the National Liberation Front, after the Aden Emergency and the collapse of '
      'the Federation of South Arabia (WorldStatesmen; Aden and the Aden Protectorate, administration rows). The Corrective Move of 22 June 1969 brought the NLF\'s left to power; renamed the '
      'People\'s Democratic Republic of Yemen on 30 November 1970 (v1.7). A one-party state, Marxist–Leninist from 1969 and ruled by the Yemeni Socialist Party from October 1978, allied with '
      'the Soviet Union. The intra-party civil war of January 1986 is a phase. Merged with the YAR into the Republic of Yemen (22 May 1990). ' + T_A[0] + '1967 (the independence agreement '
      'and the NLF government\'s acts).')
SYz = ('南也门，亚丁紧急状态与南阿拉伯联邦瓦解后，于1967年11月30日由民族解放阵线领导脱离英国独立，称南也门人民共和国（WorldStatesmen；亚丁与亚丁保护地见管辖地行）。1969年6月22日“纠正行动”使民族解放阵线左派掌权；'
       '1970年11月30日更名也门民主人民共和国（v1.7）。一党制国家，1969年起奉马克思列宁主义，1978年10月起由也门社会党统治，与苏联结盟。1986年1月党内内战为一阶段。1990年5月22日与阿拉伯也门共和国合并为也门共和国。'
       + T_A[1] + '1967年（独立协议与民族解放阵线政府文书）。')
SPN(PDRY, 1, YSRC, SY, SYz, start=1967, end=1990, start_precision='exact', end_precision='exact')
d.set_polity(PDRY, enwiki='South Yemen', wikidata='Q199841', source=W)
rp(PDRY, [P(1967, 1969, 'Qahtan al-Shaabi\'s republic', '卡赫坦·沙比之共和国',
            'From independence (30 November 1967): the NLF government of Qahtan al-Shaabi, the departure of the British and the closure of Suez, the purge of the moderates, until the Corrective Move (22 June 1969).',
            '自独立（1967年11月30日）起：卡赫坦·沙比之民族解放阵线政府，英国撤离与苏伊士关闭，清洗温和派，至“纠正行动”（1969年6月22日）止。'),
          P(1969, 1978, 'Salim Rubaya Ali and the Marxist turn', '萨利姆·鲁巴伊·阿里与马克思主义转向',
            'From the Corrective Move (1969): the Presidential Council of Salim Rubaya Ali with Abdul Fattah Ismail at the head of the front, the nationalisations and land reform, the constitution of 1970, the war of 1972, until Rubaya Ali\'s execution (26 June 1978).',
            '自“纠正行动”（1969年）起：萨利姆·鲁巴伊·阿里之总统委员会与居阵线之首之阿卜杜勒·法塔赫·伊斯梅尔，国有化与土地改革，1970年宪法，1972年战争，至鲁巴伊·阿里被处决（1978年6月26日）止。'),
          P(1978, 1986, 'The Yemeni Socialist Party', '也门社会党',
            'From the founding of the YSP and Ismail\'s presidency (1978): the war of 1979, Ali Nasir Muhammad\'s rule (1980), until the civil war of January 1986.',
            '自也门社会党成立与伊斯梅尔任主席（1978年）起：1979年战争，阿里·纳赛尔·穆罕默德执政（1980年），至1986年1月内战止。'),
          P(1986, 1990, 'After the civil war of 1986', '1986年内战之后',
            'From the civil war of January 1986: al-Attas and al-Beidh, the decline of Soviet aid, the oil finds at Shabwa, the unity talks, until unification (22 May 1990).',
            '自1986年1月内战起：阿塔斯与白德，苏联援助减少，舍卜沃发现石油，统一谈判，至统一（1990年5月22日）止。')], src=YSRC)

# ------------------------------------------------------------------ 1e. Republic of Yemen (P01303)
YM = ('The Republic of Yemen, formed by the union of the YAR and the PDRY on 22 May 1990 under a five-member Presidential Council chaired by Ali Abdullah Saleh; the southern secession of '
      '21 May – 7 July 1994 (the Democratic Republic of Yemen, recorded i3) was defeated, and Saleh became president under the amended constitution (1 October 1994). After the revolution of '
      '2011 Hadi succeeded (2012). The Houthis took Sanaa (September 2014) and set up the Supreme Revolutionary Committee (6 February 2015) and the Supreme Political Council (2016), which claim '
      'the Republic of Yemen under its constitution: a rival government of the same state, counted in this polity and noted, not a polity of its own (S184 C277; v1.9, as Libya after 2014). '
      'The recognised government, backed by the Saudi-led coalition from March 2015, sits at Aden; the Presidential Leadership Council replaced Hadi (7 April 2022). The Southern Transitional '
      'Council took the south in December 2025 and was defeated in January 2026; the Houthi offensives of 2026 ended the truce of 2022 and reached within some 70 km of Aden (Reuters, Al Jazeera, '
      'November 2026). ' + T_A[0] + '1990 (the unity agreement and the constitution).')
YMz = ('也门共和国，1990年5月22日由阿拉伯也门共和国与民主也门合并而成，由阿里·阿卜杜拉·萨利赫主持之五人总统委员会领导；1994年5月21日至7月7日南方分离（也门民主共和国，记为i3）被击败，萨利赫依修宪成为总统（1994年10月1日）。'
       '2011年革命后哈迪继任（2012年）。胡塞武装夺取萨那（2014年9月），设最高革命委员会（2015年2月6日）与最高政治委员会（2016年），二者依宪法自称也门共和国：为同一国家之对立政府，计入本政体并加注说明，不另立政体（S184 C277；v1.9，同2014年后之利比亚）。'
       '受承认之政府自2015年3月起得沙特主导联军支持，驻亚丁；总统领导委员会取代哈迪（2022年4月7日）。南方过渡委员会于2025年12月夺取南方，2026年1月被击败；2026年胡塞攻势终结2022年停火，逼近亚丁约70公里（路透社、半岛电视台，2026年11月）。'
       + T_A[1] + '1990年（统一协定与宪法）。')
SPN(YEM, 1, 'enwiki;' + WSY + ';' + REUY, YM, YMz, start=1990, end='', start_precision='exact', end_precision='')
d.set_polity(YEM, enwiki='Yemen', wikidata='Q805', source=W)
rp(YEM, [P(1990, 1994, 'Unification and the war of 1994', '统一与1994年战争',
           'From unification (22 May 1990): the Presidential Council, the expulsion of Yemeni workers from Saudi Arabia after the Gulf War, the elections of 1993, until the civil war of May–July 1994.',
           '自统一（1990年5月22日）起：总统委员会，海湾战争后也门劳工被逐出沙特，1993年选举，至1994年5—7月内战止。'),
         P(1994, 2011, 'Saleh\'s republic', '萨利赫之共和国',
           'From the victory of 1994: Saleh\'s presidency and the General People\'s Congress, the oil exports, the USS Cole bombing (2000), al-Qaeda, the Houthi wars in Saada (2004–2010), the Southern Movement, until the revolution of 2011.',
           '自1994年胜利起：萨利赫任总统与全国人民大会，石油出口，“科尔号”爆炸案（2000年），基地组织，萨达之胡塞战争（2004—2010年），南方运动，至2011年革命止。'),
         P(2011, 2015, 'Revolution and transition', '革命与过渡',
           'From the revolution of 2011: Saleh\'s handover under the GCC initiative, Hadi\'s election (2012), the National Dialogue, the Houthi capture of Sanaa (September 2014), until Hadi\'s flight and the Saudi-led intervention (March 2015).',
           '自2011年革命起：萨利赫依海合会倡议交权，哈迪当选（2012年），全国对话，胡塞夺取萨那（2014年9月），至哈迪出走与沙特主导之干预（2015年3月）止。'),
         P(2015, 2022, 'The war of the coalition', '联军之战',
           'From the Saudi-led intervention (26 March 2015): the Houthi government in Sanaa, the war on many fronts, famine and cholera, Saleh\'s death (2017), the Southern Transitional Council in Aden, until the truce and the Presidential Leadership Council (April 2022).',
           '自沙特主导之干预（2015年3月26日）起：萨那之胡塞政府，多线战争，饥荒与霍乱，萨利赫之死（2017年），南方过渡委员会据亚丁，至停火与总统领导委员会（2022年4月）止。'),
         P(2022, 2025, 'The truce and the Red Sea crisis', '停火与红海危机',
           'From the truce and the Presidential Leadership Council (April 2022): the Houthi attacks on shipping (from October 2023), the US, British and Israeli strikes, until the Southern Transitional Council\'s offensive (December 2025).',
           '自停火与总统领导委员会（2022年4月）起：胡塞袭击航运（2023年10月起），美、英与以色列之空袭，至南方过渡委员会之攻势（2025年12月）止。'),
         P(2025, '', 'The southern campaign and the Houthi offensives', '南方战事与胡塞攻势',
           'From the STC offensive (2 December 2025): the Saudi-backed counter-offensive and the STC\'s fall (January 2026), the Houthis in the Iran war, their offensives on the Red Sea coast and towards Aden (2026), to the present.',
           '自南方过渡委员会攻势（2025年12月2日）起：沙特支持之反攻与该委员会覆灭（2026年1月），胡塞参与伊朗战争，其向红海沿岸与亚丁之攻势（2026年），至今。')], src='enwiki;' + REUY)

# ------------------------------------------------------------------ 1f. Kingdom of Bahrain (P01235)
BH = ('Bahrain, independent on 15 August 1971 when the treaties with Britain were ended and the British protected state (administration row 1880–1971) became the State of Bahrain under '
      'Emir Isa bin Salman. A new polity linked to the Al Khalifa sheikhdom by `restoration_of` (P01414: not one polity, because a British adviser ran the administration 1926–1957). The '
      'constitution of 1973 and the National Assembly were suspended in August 1975 and the emirs ruled by decree with the long-serving prime minister Khalifa bin Salman; the National Action '
      'Charter (2001) led to the constitution of 14 February 2002, when Hamad took the title of king and the state became the Kingdom of Bahrain (v1.4, v1.7). ' + T_A[0] + '1971 (the '
      'exchange of notes ending the treaties).')
BHz = ('巴林，1971年8月15日与英国之条约终止，英国保护国（1880—1971年见管辖地行）成为埃米尔伊萨·本·萨勒曼治下之巴林国而独立。新政体，以`restoration_of`连于哈利法家族之酋长国（P01414：因1926—1957年英国顾问主持行政，不合为一政体）。'
       '1973年宪法与国民议会于1975年8月停止，埃米尔与长期在任之首相哈利法·本·萨勒曼以敕令统治；《国民行动宪章》（2001年）导致2002年2月14日宪法，是日哈马德称王，国号改为巴林王国（v1.4，v1.7）。' + T_A[1] + '1971年（终止条约之换文）。')
SPN(BHR, 1, W, BH, BHz, start=1971, end='', start_precision='exact', end_precision='')
d.set_polity(BHR, enwiki='Bahrain', wikidata='Q398', source=W)
rp(BHR, [P(1971, 2002, 'The State of Bahrain', '巴林国',
           'From independence (15 August 1971): the constitution of 1973 and the dissolution of the assembly (1975), the offshore banking centre, the causeway to Saudi Arabia (1986), the uprising of 1994–1999, Hamad\'s accession (1999), until the kingdom (14 February 2002).',
           '自独立（1971年8月15日）起：1973年宪法与解散议会（1975年），离岸银行中心，通往沙特之跨海大桥（1986年），1994—1999年起义，哈马德继位（1999年），至王国成立（2002年2月14日）止。'),
         P(2002, 2011, 'The kingdom and the reforms', '王国与改革',
           'From the constitution of 2002: the elected Council of Representatives, the Formula One Grand Prix and financial growth, until the uprising of February 2011.',
           '自2002年宪法起：民选众议院，一级方程式大奖赛与金融增长，至2011年2月起义止。'),
         P(2011, '', 'After the uprising', '起义之后',
           'From the uprising of 2011 and the entry of the Peninsula Shield Force: the crackdown and the dissolution of the opposition, the Abraham Accords (2020), Salman bin Hamad\'s government (2020), to the present.',
           '自2011年起义与半岛盾牌部队进入起：镇压与解散反对派，《亚伯拉罕协议》（2020年），萨勒曼·本·哈马德政府（2020年），至今。')], src=W)

# ------------------------------------------------------------------ 1g. State of Qatar (P01238)
QA = ('The State of Qatar, independent on 3 September 1971 when the treaty of 1916 with Britain was ended (the British protected state, administration row 1916–1971). A new polity linked to '
      'the Al Thani sheikhdom (P01996, 1868–1916) by `restoration_of` (S211 D6 a, checked here): from 1949 Britain brought all the treaty\'s articles into force with a Political Officer at '
      'Doha, and the ruler had to employ a British adviser (from February 1950) and a British police chief (QDL), so internal self-government was not kept throughout and the restoration '
      'after 55 years is a new polity (v1.9). An absolute monarchy under the provisional constitution of 1970 (amended 1972) and the permanent constitution of 2004: Khalifa bin Hamad deposed '
      'his cousin Ahmad (1972), Hamad deposed his father (1995) and abdicated for Tamim (2013); Hamad died on 12 July 2026. ' + T_A[0] + '1971 (the ending of the treaty).')
QAz = ('卡塔尔国，1971年9月3日终止1916年对英条约而独立（英国保护国，1916—1971年见管辖地行）。新政体，以`restoration_of`连于萨尼家族之酋长国（P01996，1868—1916年）（S211 D6 a，本批复核）：'
       '1949年起英国使条约全部条款生效并派政治官驻多哈，统治者须雇用英国顾问（1950年2月起）与英国警察长（卡塔尔数字图书馆），故内政自治未能始终保持，55年后之复国为新政体（v1.9）。'
       '依1970年临时宪法（1972年修订）与2004年永久宪法之君主专制：哈利法·本·哈马德废黜其堂兄艾哈迈德（1972年），哈马德废黜其父（1995年）并于2013年让位塔米姆；哈马德于2026年7月12日去世。' + T_A[1] + '1971年（终止条约）。')
SPN(QAT, 1, 'enwiki;' + QDLQ, QA, QAz, start=1971, end='', start_precision='exact', end_precision='')
d.set_polity(QAT, enwiki='Qatar', wikidata='Q846', source=W)
rp(QAT, [P(1971, 1995, 'Khalifa bin Hamad\'s Qatar', '哈利法·本·哈马德之卡塔尔',
           'From independence (1971): Ahmad bin Ali\'s brief rule, Khalifa bin Hamad\'s coup (22 February 1972), the oil nationalisation, the discovery of the North Field, until the coup of 27 June 1995.',
           '自独立（1971年）起：艾哈迈德·本·阿里之短暂统治，哈利法·本·哈马德之政变（1972年2月22日），石油国有化，北方气田之发现，至1995年6月27日政变止。'),
         P(1995, 2013, 'Hamad bin Khalifa\'s Qatar', '哈马德·本·哈利法之卡塔尔',
           'From Hamad\'s coup (1995): Al Jazeera (1996), the first LNG exports (1997), the constitution of 2004, the US base at Al Udeid, the Arab Spring diplomacy, until his abdication (25 June 2013).',
           '自哈马德之政变（1995年）起：半岛电视台（1996年），首批液化天然气出口（1997年），2004年宪法，乌代德美军基地，阿拉伯之春外交，至其退位（2013年6月25日）止。'),
         P(2013, '', 'Tamim bin Hamad\'s Qatar', '塔米姆·本·哈马德之卡塔尔',
           'From Tamim\'s accession (2013): the blockade by Saudi Arabia, the UAE, Bahrain and Egypt (2017–2021), the World Cup of 2022, the Gaza mediation, the Iranian strike on Al Udeid (2025), to the present.',
           '自塔米姆继位（2013年）起：沙特、阿联酋、巴林与埃及之封锁（2017—2021年），2022年世界杯，加沙斡旋，伊朗袭击乌代德（2025年），至今。')], src='enwiki;' + QDLQ)

# ------------------------------------------------------------------ 1h. United Arab Emirates (P01239)
AE = ('The United Arab Emirates, formed on 2 December 1971 by six Trucial States (Abu Dhabi, Dubai, Sharjah, Ajman, Umm al-Quwain, Fujairah) when the British treaties ended (the Trucial '
      'States, administration row 1892–1971); Ras al-Khaimah joined on 10 February 1972 (its two months apart do not make a polity, I3). A federation of seven hereditary monarchies under the '
      'provisional constitution of 1971 (permanent from 1996): the Federal Supreme Council of the rulers elects the president (always the ruler of Abu Dhabi) and the prime minister (the ruler '
      'of Dubai since 1979); the emirates keep their oil and much of their administration, without a foreign policy of their own (members, not polities). Iran seized Abu Musa and the Tunbs '
      'on 30 November 1971 (not counted). ' + T_A[0] + '1971 (the union\'s constitution).')
AEz = ('阿拉伯联合酋长国，1971年12月2日英国条约终止时由六个特鲁西尔国家（阿布扎比、迪拜、沙迦、阿治曼、乌姆盖万、富查伊拉）组成（特鲁西尔诸国，1892—1971年见管辖地行）；哈伊马角于1972年2月10日加入（其单独之两个月不成政体，I3）。'
       '依1971年临时宪法（1996年成为永久宪法）之七个世袭君主国联邦：各统治者组成之联邦最高委员会选举总统（历来为阿布扎比统治者）与总理（1979年起为迪拜统治者）；各酋长国保有其石油与大部行政，但无自身外交（为成员而非政体）。'
       '伊朗于1971年11月30日夺取阿布穆萨与大小通布岛（不计入）。' + T_A[1] + '1971年（联邦宪法）。')
SPN(UAE, 1, W, AE, AEz, start=1971, end='', start_precision='exact', end_precision='')
d.set_polity(UAE, enwiki='United Arab Emirates', wikidata='Q878', source=W)
rp(UAE, [P(1971, 2004, 'Zayed\'s federation', '扎耶德之联邦',
           'From the union (2 December 1971): Zayed\'s presidency, the oil boom, Dubai\'s port and free zone at Jebel Ali (1985), the Gulf War, the permanent constitution (1996), until Zayed\'s death (2 November 2004).',
           '自联邦成立（1971年12月2日）起：扎耶德任总统，石油繁荣，迪拜港与杰贝阿里自由区（1985年），海湾战争，永久宪法（1996年），至扎耶德去世（2004年11月2日）止。'),
         P(2004, 2022, 'Khalifa bin Zayed\'s presidency', '哈利法·本·扎耶德任总统',
           'From Khalifa\'s election (2004): Dubai\'s boom and the debt crisis (2009), the first FNC elections (2006), the wars in Libya and Yemen, the Abraham Accords (2020), the Mars probe (2020), until his death (13 May 2022).',
           '自哈利法当选（2004年）起：迪拜繁荣与债务危机（2009年），首届联邦国民议会选举（2006年），利比亚与也门之战，《亚伯拉罕协议》（2020年），火星探测器（2020年），至其去世（2022年5月13日）止。'),
         P(2022, '', 'Mohamed bin Zayed\'s presidency', '穆罕默德·本·扎耶德任总统',
           'From Mohamed bin Zayed\'s election (14 May 2022): COP28 (2023), the rift with Saudi Arabia over Yemen and the withdrawal of December 2025, the Iran war of 2026, to the present.',
           '自穆罕默德·本·扎耶德当选（2022年5月14日）起：第28届联合国气候大会（2023年），因也门与沙特生隙及2025年12月撤军，2026年伊朗战争，至今。')], src=W)

# ------------------------------------------------------------------ 2. names
NAMES = [(CYP, 'official', 'Republic of Cyprus', '塞浦路斯共和国', '', '', 'The official name (constitution of 1960)', '正式名称（1960年宪法）'),
         (TRNC, 'official', 'Turkish Republic of Northern Cyprus', '北塞浦路斯土耳其共和国', '', '', 'The official name from the declaration of 1983 (enwiki)', '1983年宣言起之正式名称（英文维基）'),
         (YAR, 'official', 'Yemen Arab Republic', '阿拉伯也门共和国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (YAR, 'conventional', 'North Yemen', '北也门', '', '', 'The common name (enwiki)', '通称（英文维基）'),
         (PDRY, 'official', 'People\'s Republic of South Yemen', '南也门人民共和国', '1967', '1970', 'The official name until 30 November 1970 (WorldStatesmen)', '1970年11月30日前之正式名称（WorldStatesmen）'),
         (PDRY, 'official', 'People\'s Democratic Republic of Yemen', '也门民主人民共和国', '1970', '1990', 'The official name from 30 November 1970 (WorldStatesmen)', '1970年11月30日起之正式名称（WorldStatesmen）'),
         (PDRY, 'conventional', 'South Yemen', '南也门', '', '', 'The common name (enwiki)', '通称（英文维基）'),
         (YEM, 'official', 'Republic of Yemen', '也门共和国', '', '', 'The official name from 1990 (enwiki)', '1990年起之正式名称（英文维基）'),
         (BHR, 'official', 'State of Bahrain', '巴林国', '1971', '2002', 'The official name until 14 February 2002 (enwiki)', '2002年2月14日前之正式名称（英文维基）'),
         (BHR, 'official', 'Kingdom of Bahrain', '巴林王国', '2002', '', 'The official name from 14 February 2002 (enwiki)', '2002年2月14日起之正式名称（英文维基）'),
         (QAT, 'official', 'State of Qatar', '卡塔尔国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (UAE, 'official', 'United Arab Emirates', '阿拉伯联合酋长国', '', '', 'The official name (enwiki)', '正式名称（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role, *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and en is None:
        en, zh = row(rid)['name_en'], row(rid)['name_zh']
    ae = az = ''
    m = re.match(r'^(.*?) \((.*)\)$', en)
    if m:
        en, ae = m.group(1), m.group(2)
        mz = re.match(r'^(.*?)（(.*)）$', zh)
        assert mz, (en, zh)
        zh, az = mz.group(1), mz.group(2)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=(ep if e != '' else ''),
             is_acting=acting, alt_name_en=ae, alt_name_zh=az,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable', title='title.prime_minister'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title[, acting]]]); en None = keep the legacy names"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz,
          src=src, acting=(r[12] if len(r) > 12 else 'false'))
MO, HG, HS, PL, RC = 'monarch', 'head_of_government', 'head_of_state', 'party_leader', 'rival_claimant'
X = 'exact'
PM, PRES, EMIR, KING = 'title.prime_minister', 'title.president', 'title.emir', 'title.king'
N = None
MZ = {'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6, 'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12}
def zdate(x):
    dd_, mm, yy = x.split()
    return f'{yy}年{MZ[mm]}月{dd_}日'
def dd(a, b=''):
    """'25 May 1946 – 4 February 1947' style note pair; months in Chinese"""
    if b:
        return f'{a} – {b}', f'{zdate(a)}—{zdate(b)}'
    return f'from {a}', f'{zdate(a)}起'
def yr(x):
    return int(x.split()[-1])
def HGR(rid, en, zh, a, b, xe='', xz='', acting='false', title=''):
    """a prime-minister row from two dates ('' = incumbent)"""
    ne, nz = dd(a, b)
    return (rid, en, zh, yr(a), (yr(b) if b else ''), HG, X, (X if b else ''), ne + ((' (' + xe + ')') if xe else ''), nz + (('（' + xz + '）') if xz else ''), '', title, acting)

T_RC = 'title.chairman_of_the_republican_council'
T_PC = 'title.chairman_of_the_presidential_council'
T_NF = 'title.general_secretary_of_the_national_front'
T_YSP = 'title.general_secretary_of_ysp'
T_PSPC = 'title.chairman_of_the_presidium_of_the_supreme_peoples_council'
T_PLC = 'title.chairman_of_the_presidential_leadership_council'
T_SRC = 'title.chairman_of_the_revolutionary_committee'
T_SPC = 'title.president_of_the_supreme_political_council'
for tid, en, zh, nen, nzh in [
        (T_RC, 'Chairman of the Republican Council', '共和委员会主席', 'Head of state of the Yemen Arab Republic 1967–1974 (collective presidency)', '阿拉伯也门共和国1967—1974年之国家元首（集体元首）'),
        (T_NF, 'General Secretary of the National Front', '民族阵线总书记', 'Leader of the National (Liberation) Front of South Yemen and of its successor the United Political Organisation (1975–1978)', '南也门民族（解放）阵线及其后继统一政治组织（1975—1978年）之领导人'),
        (T_SPC, 'President of the Supreme Political Council', '最高政治委员会主席', 'Head of the Houthi-led government in Sanaa from 2016 (Yemen)', '2016年起萨那胡塞主导政府之首脑（也门）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='n', source=W)

# --- Cyprus (presidents); Nikos Sampson's eight days after the coup of 15 July 1974 left out (under a month, installed by the coup)
LCY = ('enwiki "President of Cyprus" (table)', '英文维基“塞浦路斯总统”（表）')
RR(CYP, LCY, [
    ('R021502', N, N, 1960, 1974, HS, X, X, '16 August 1960 – 15 July 1974, deposed by the coup', '1960年8月16日—1974年7月15日，为政变所废', '', PRES),
    ('R021503', N, N, 1974, 1974, HS, X, X, 'acting 23 July – 7 December 1974, as President of the House, after Sampson\'s eight days', '1974年7月23日—12月7日以议长身份代理，继桑普森之八日', '', PRES, 'true'),
    ('R021504', N, N, 1974, 1977, HS, X, X, 'restored 7 December 1974; d. 3 August 1977', '1974年12月7日复位；1977年8月3日卒', '', PRES),
    ('R021505', N, N, 1977, 1988, HS, X, X, 'acting from 3 August 1977, elected 3 September 1977; to 28 February 1988', '1977年8月3日起代理，9月3日当选；至1988年2月28日', '', PRES),
    ('R021506', N, N, 1988, 1993, HS, X, X, *dd('28 February 1988', '28 February 1993'), '', PRES),
    ('R021507', N, N, 1993, 2003, HS, X, X, *dd('28 February 1993', '28 February 2003'), '', PRES),
    ('R021508', N, N, 2003, 2008, HS, X, X, *dd('28 February 2003', '28 February 2008'), '', PRES),
    ('R021509', N, N, 2008, 2013, HS, X, X, *dd('28 February 2008', '28 February 2013'), '', PRES),
    ('R021510', N, N, 2013, 2023, HS, X, X, *dd('28 February 2013', '28 February 2023'), '', PRES),
    ('R021511', N, N, 2023, '', HS, X, '', *dd('28 February 2023'), '', PRES)], W)

# --- Northern Cyprus (presidents; prime ministers); acting tenures under a month left out (Serdar Denktaş 23–26 April 2005, Hüseyin Özgürgün 23 April – 17 May 2010)
LTR = ('enwiki "President of Northern Cyprus" and "List of prime ministers of Northern Cyprus" (tables)', '英文维基“北塞浦路斯总统”与“北塞浦路斯总理列表”（表）')
EROG, ATUN, TALAT, TATAR, ERH = [(row(r)['name_en'], row(r)['name_zh']) for r in ('R022705', 'R022702', 'R022704', 'R022707', 'R022708')]
RR(TRNC, LTR, [
    ('R022701', N, N, 1983, 1990, HS, X, X, 'president from the declaration of 15 November 1983 (leader of the Turkish Cypriot administration from 1974, president of the Federated State from 1975); to 15 March 1990', '自1983年11月15日宣言起任总统（1974年起领导土族塞人行政当局，1975年起任族邦总统）；至1990年3月15日', '', PRES),
    ('R022702', N, N, 1990, 1990, HS, X, X, 'acting 15 March – 25 April 1990, as speaker during the early election', '1990年3月15日—4月25日提前选举期间以议长身份代理', '', PRES, 'true'),
    ('R022703', N, N, 1990, 2005, HS, X, X, *dd('25 April 1990', '24 April 2005'), '', PRES),
    ('R022704', N, N, 2005, 2010, HS, X, X, *dd('24 April 2005', '23 April 2010'), '', PRES),
    ('R022705', N, N, 2010, 2015, HS, X, X, *dd('23 April 2010', '30 April 2015'), '', PRES),
    ('R022706', N, N, 2015, 2020, HS, X, X, *dd('30 April 2015', '23 October 2020'), '', PRES),
    ('R022707', N, N, 2020, 2025, HS, X, X, *dd('23 October 2020', '24 October 2025'), '', PRES),
    ('R022708', N, N, 2025, '', HS, X, '', 'from 24 October 2025, elected over the coalition\'s endorsed candidate Tatar (Cyprus Mail)', '2025年10月24日起，胜过执政联盟支持之塔塔尔当选（《塞浦路斯邮报》）', '', PRES),
    HGR(None, 'Mustafa Çağatay', '穆斯塔法·恰阿塔伊', '15 November 1983', '13 December 1983', 'prime minister since 1978 of the Federated State', '1978年起任族邦总理'),
    HGR(None, 'Nejat Konuk', '内贾特·科努克', '13 December 1983', '19 July 1985'),
    HGR(None, *EROG, '19 July 1985', '1 January 1994'),
    HGR(None, *ATUN, '1 January 1994', '16 August 1996'),
    HGR(None, *EROG, '16 August 1996', '13 January 2004'),
    HGR(None, *TALAT, '13 January 2004', '23 April 2005'),
    HGR(None, 'Ferdi Sabit Soyer', '费尔迪·萨比特·索耶尔', '26 April 2005', '5 May 2009'),
    HGR(None, *EROG, '5 May 2009', '23 April 2010'),
    HGR(None, 'İrsen Küçük', '伊尔森·屈曲克', '17 May 2010', '13 June 2013'),
    HGR(None, 'Sibel Siber', '西贝尔·西贝尔', '13 June 2013', '2 September 2013'),
    HGR(None, 'Özkan Yorgancıoğlu', '厄兹坎·约尔甘哲奥卢', '2 September 2013', '16 July 2015'),
    HGR(None, 'Ömer Kalyoncu', '厄梅尔·卡尔永朱', '16 July 2015', '16 April 2016'),
    HGR(None, 'Hüseyin Özgürgün', '侯赛因·厄兹居尔京', '16 April 2016', '2 February 2018'),
    HGR(None, *ERH, '2 February 2018', '22 May 2019'),
    HGR(None, *TATAR, '22 May 2019', '23 October 2020', 'elected president; Saner formed the next government on 9 December 2020', '当选总统；萨内尔于2020年12月9日组成下届政府'),
    HGR(None, 'Ersan Saner', '埃尔桑·萨内尔', '9 December 2020', '5 November 2021'),
    HGR(None, 'Faiz Sucuoğlu', '法伊兹·苏朱奥卢', '5 November 2021', '12 May 2022'),
    HGR(None, 'Ünal Üstel', '于纳尔·于斯特尔', '12 May 2022', '', 'legislative elections set for December 2026 (Cyprus Mail)', '议会选举定于2026年12月（《塞浦路斯邮报》）')], W + ';' + CYM)

# --- Yemen Arab Republic (heads of state; prime ministers); acting prime ministers under a month left out (Sabrah 9–29 July 1969 and 5–18 September 1971, Dayfallah 16–25 January 1975)
LYA = ('enwiki "President of the Yemen Arab Republic", "Prime Minister of the Yemen Arab Republic" and "List of heads of state of Yemen" (tables)', '英文维基“阿拉伯也门共和国总统”“阿拉伯也门共和国总理”与“也门国家元首列表”（表）')
RR(YAR, LYA, [
    ('R021645', N, N, 1962, 1967, HS, X, X, 'president 27 September 1962 – 5 November 1967, deposed in a coup while abroad', '总统，1962年9月27日—1967年11月5日，出访时为政变所废', '', PRES),
    ('R021657', N, N, 1967, 1974, HS, X, X, 'Chairman of the Republican Council 5 November 1967 – 13 June 1974 (deposed)', '共和委员会主席，1967年11月5日—1974年6月13日（被废）', '', T_RC),
    ('R021667', N, N, 1974, 1977, HS, X, X, 'Chairman of the Military Command Council and president 13 June 1974 – 11 October 1977 (assassinated)', '军事指挥委员会主席兼总统，1974年6月13日—1977年10月11日（遇刺）', '', PRES),
    ('R021669', N, N, 1977, 1978, HS, X, X, '11 October 1977 – 24 June 1978 (killed by a bomb sent from Aden)', '1977年10月11日—1978年6月24日（为亚丁寄来之炸弹炸死）', '', PRES),
    ('R021670', N, N, 1978, 1978, HS, X, X, 'Chairman of the Presidential Council 24 June – 18 July 1978 (24 days, the interim after al-Ghashmi\'s death)', '总统委员会主席，1978年6月24日—7月18日（加什米死后之过渡，24日）', '', T_PC),
    ('R021671', N, N, 1978, 1990, HS, X, X, 'elected by the Constituent People\'s Assembly 17 July, in office 18 July 1978 – 22 May 1990', '1978年7月17日由制宪人民议会选出，7月18日—1990年5月22日在任', '', PRES)] +
   [HGR(rid, N, N, a, b) for rid, a, b in [
    ('R021644', '28 September 1962', '26 April 1963'), ('R021646', '26 April 1963', '5 October 1963'), ('R021647', '5 October 1963', '10 February 1964'),
    ('R021648', '10 February 1964', '29 April 1964'), ('R021649', '29 April 1964', '6 January 1965'), ('R021650', '6 January 1965', '20 April 1965'),
    ('R021651', '20 April 1965', '6 July 1965'), ('R021652', '6 July 1965', '21 July 1965'), ('R021653', '21 July 1965', '18 September 1966'),
    ('R021654', '18 September 1966', '5 November 1967'), ('R021655', '5 November 1967', '21 December 1967'), ('R021656', '21 December 1967', '9 July 1969'),
    ('R021658', '29 July 1969', '2 September 1969'), ('R021659', '2 September 1969', '5 February 1970'), ('R021660', '5 February 1970', '26 February 1971'),
    ('R021661', '3 May 1971', '24 August 1971'), ('R021662', '24 August 1971', '5 September 1971'), ('R021663', '18 September 1971', '30 December 1972'),
    ('R021664', '30 December 1972', '10 February 1974'), ('R021665', '10 February 1974', '22 June 1974'), ('R021666', '22 June 1974', '16 January 1975'),
    ('R021668', '25 January 1975', '15 October 1980'), ('R021672', '15 October 1980', '13 November 1983'), ('R021673', '13 November 1983', '22 May 1990')]] +
   [HGR(None, 'Abdul Salam Sabrah', '阿卜杜勒-萨拉姆·萨卜拉', '26 February 1971', '3 May 1971', 'acting', '代理', 'true')], YSRC)

# --- PDRY (party leaders; heads of state; prime ministers). Qahtan al-Shaabi was also prime minister until April 1969 (noted on his row).
LSY = ('enwiki "President of South Yemen", "Prime Minister of South Yemen", "General Secretary of the Yemeni Socialist Party" and "List of heads of state of Yemen" (tables)',
       '英文维基“南也门总统”“南也门总理”“也门社会党总书记”与“也门国家元首列表”（表）')
ISM, ALN, ATT = [(row(r)['name_en'], row(r)['name_zh']) for r in ('R021933', 'R021936', 'R021939')]
RR(PDRY, LSY, [
    ('R021930', N, N, 1967, 1969, PL, X, X, 'general secretary of the National Liberation Front from 1963; in power from independence (30 November 1967) to the Corrective Move (22 June 1969)', '1963年起任民族解放阵线总书记；自独立（1967年11月30日）至“纠正行动”（1969年6月22日）掌权', '', T_NF),
    ('R021933', N, N, 1969, 1978, PL, X, X, 'general secretary of the NF from 22 June 1969 and of the United Political Organisation–National Front from 14 October 1975; to 13 October 1978', '1969年6月22日起任民族阵线总书记，1975年10月14日起任统一政治组织—民族阵线总书记；至1978年10月13日', '', T_NF),
    (None, *ISM, 1978, 1980, PL, X, X, 'general secretary of the Yemeni Socialist Party 13 October 1978 – 20 April 1980 (resigned, exiled to Moscow)', '也门社会党总书记，1978年10月13日—1980年4月20日（辞职，流亡莫斯科）', '', T_YSP),
    ('R021936', N, N, 1980, 1986, PL, X, X, *dd('21 April 1980', '24 January 1986'), '', T_YSP),
    ('R021938', N, N, 1986, 1990, PL, X, X, 'from 6 February 1986 (after the civil war) to unification (22 May 1990)', '1986年2月6日（内战后）起至统一（1990年5月22日）', '', T_YSP),
    ('R021931', N, N, 1967, 1969, HS, X, X, 'president (and prime minister until 6 April 1969) 30 November 1967 – 22 June 1969', '总统（至1969年4月6日兼总理），1967年11月30日—1969年6月22日', '', PRES),
    ('R021932', N, N, 1969, 1978, HS, X, X, '23 June 1969 – 26 June 1978 (executed after a failed coup)', '1969年6月23日—1978年6月26日（政变失败后被处决）', '', T_PC),
    ('R021934', N, N, 1978, 1978, HS, X, X, *dd('26 June 1978', '27 December 1978'), '', T_PC),
    ('R021935', N, N, 1978, 1980, HS, X, X, *dd('27 December 1978', '21 April 1980'), '', T_PSPC),
    ('R021937', N, N, 1980, 1986, HS, X, X, 'from 21 April 1980 (formally elected 26 April) to 24 January 1986 (deposed in the civil war)', '1980年4月21日（4月26日正式当选）起至1986年1月24日（于内战中被废）', '', T_PSPC),
    ('R021939', N, N, 1986, 1990, HS, X, X, *dd('24 January 1986', '22 May 1990'), '', T_PSPC),
    HGR(None, 'Faysal al-Shaabi', '费萨尔·沙比', '6 April 1969', '22 June 1969'),
    HGR(None, 'Muhammad Ali Haitham', '穆罕默德·阿里·海塞姆', '23 June 1969', '2 August 1971'),
    HGR(None, *ALN, '2 August 1971', '14 February 1985'),
    HGR(None, *ATT, '14 February 1985', '8 February 1986'),
    HGR(None, 'Yasin Said Numan', '亚辛·赛义德·努曼', '8 February 1986', '22 May 1990')], YSRC)

# --- Republic of Yemen (heads of state; prime ministers; the Houthi heads as rival claimants, S184 C277)
LYE = ('enwiki "List of heads of state of Yemen", "President of Yemen" and "Prime Minister of Yemen" (tables)', '英文维基“也门国家元首列表”“也门总统”与“也门总理”（表）')
SAL, HADI = (row('R022893')['name_en'], row('R022893')['name_zh']), (row('R022901')['name_en'], row('R022901')['name_zh'])
RR(YEM, LYE, [
    ('R022893', N, N, 1990, 1994, HS, X, X, 'Chairman of the Presidential Council 22 May 1990 – 1 October 1994', '总统委员会主席，1990年5月22日—1994年10月1日', '', T_PC),
    (None, *SAL, 1994, 2012, HS, X, X, 'president under the amended constitution 1 October 1994 – 27 February 2012 (handed over under the GCC initiative)', '依修订宪法任总统，1994年10月1日—2012年2月27日（依海合会倡议交权）', '', PRES),
    (None, *HADI, 2011, 2011, HS, X, X, 'acting as vice-president 4 June – 23 September 2011, while Saleh was treated in Saudi Arabia after the attack on his palace', '2011年6月4日—9月23日以副总统代理，时萨利赫于王宫遇袭后在沙特治疗', '', PRES, 'true'),
    (None, *HADI, 2011, 2012, HS, X, X, 'acting 23 November 2011 – 27 February 2012, with Saleh\'s powers transferred under the GCC agreement', '2011年11月23日—2012年2月27日代理，依海合会协议受萨利赫移交之权力', '', PRES, 'true'),
    ('R022901', N, N, 2012, 2022, HS, X, X, 'elected unopposed, 27 February 2012 – 7 April 2022; resigned to the Houthis 22 January 2015 and withdrew the resignation at Aden 21 February 2015; handed over to the Presidential Leadership Council', '无对手当选，2012年2月27日—2022年4月7日；2015年1月22日向胡塞辞职，2月21日于亚丁撤回；移交总统领导委员会', '', PRES),
    ('R022906', N, N, 2022, '', HS, X, '', *dd('7 April 2022'), '', T_PLC),
    (None, 'Mohammed Ali al-Houthi', '穆罕默德·阿里·胡塞', 2015, 2016, RC, X, X, 'President of the Supreme Revolutionary Committee in Sanaa 6 February 2015 – 15 August 2016 (rival government)', '萨那最高革命委员会主席，2015年2月6日—2016年8月15日（对立政府）', '', T_SRC),
    (None, 'Saleh Ali al-Sammad', '萨利赫·阿里·萨马德', 2016, 2018, RC, X, X, 'President of the Supreme Political Council 15 August 2016 – 19 April 2018 (killed in a Saudi air strike)', '最高政治委员会主席，2016年8月15日—2018年4月19日（于沙特空袭中身亡）', '', T_SPC),
    (None, 'Mahdi al-Mashat', '迈赫迪·马沙特', 2018, '', RC, X, '', 'President of the Supreme Political Council from 25 April 2018', '2018年4月25日起任最高政治委员会主席', '', T_SPC)] +
   [HGR(rid, N, N, a, b) for rid, a, b in [
    ('R022892', '22 May 1990', '9 May 1994'), ('R022894', '9 May 1994', '6 October 1994'), ('R022895', '6 October 1994', '14 May 1997'),
    ('R022896', '14 May 1997', '29 April 1998'), ('R022897', '29 April 1998', '31 March 2001'), ('R022898', '31 March 2001', '7 April 2007'),
    ('R022899', '7 April 2007', '10 December 2011'), ('R022900', '10 December 2011', '24 September 2014'), ('R022902', '24 September 2014', '9 November 2014'),
    ('R022903', '9 November 2014', '3 April 2016'), ('R022904', '4 April 2016', '15 October 2018'), ('R022905', '18 October 2018', '5 February 2024'),
    ('R022907', '5 February 2024', '3 May 2025'), ('R022908', '3 May 2025', '15 January 2026'), ('R022909', '15 January 2026', '')]], 'enwiki;' + WSY)

# --- Bahrain (emirs, king; prime ministers)
LBH = ('enwiki "King of Bahrain" and "Prime Minister of Bahrain" (tables)', '英文维基“巴林国王”与“巴林首相”（表）')
RR(BHR, LBH, [
    ('R022063', N, N, 1971, 1999, MO, X, X, 'ruler from 2 November 1961; emir of the independent state 15 August 1971 – 6 March 1999 (d.)', '1961年11月2日起为统治者；1971年8月15日—1999年3月6日为独立国家之埃米尔（卒）', '', EMIR),
    ('R022065', N, N, 1999, 2002, MO, X, X, 'emir 6 March 1999 – 14 February 2002, when he took the title of king', '埃米尔，1999年3月6日—2002年2月14日，是日改称国王', '', EMIR),
    ('R022066', N, N, 2002, '', MO, X, '', *dd('14 February 2002'), '', KING),
    ('R022064', N, N, 1971, 2020, HG, X, X, 'president of the Council of State from 10 January 1970, prime minister of the independent state 15 August 1971 – 11 November 2020 (d.)', '1970年1月10日起任国务委员会主席，1971年8月15日—2020年11月11日任独立国家首相（卒）'),
    ('R022067', N, N, 2020, '', HG, X, '', 'crown prince; from 11 November 2020', '王储；2020年11月11日起')], W)

# --- Qatar (emirs; prime ministers). Hamad bin Khalifa died on 12 July 2026 (enwiki).
LQA = ('enwiki "Emir of Qatar" and "Prime Minister of Qatar" (tables)', '英文维基“卡塔尔埃米尔”与“卡塔尔首相”（表）')
RR(QAT, LQA, [
    ('R022116', N, N, 1971, 1972, MO, X, X, 'ruler from 24 October 1960; emir of the independent state 3 September 1971 – 22 February 1972 (deposed)', '1960年10月24日起为统治者；1971年9月3日—1972年2月22日为独立国家之埃米尔（被废）', '', EMIR),
    ('R022118', N, N, 1972, 1995, MO, X, X, '22 February 1972 – 27 June 1995 (deposed by his son)', '1972年2月22日—1995年6月27日（为其子所废）', '', EMIR),
    ('R022120', N, N, 1995, 2013, MO, X, X, '27 June 1995 – 25 June 2013 (abdicated); d. 12 July 2026', '1995年6月27日—2013年6月25日（退位）；2026年7月12日卒', '', EMIR),
    ('R022124', N, N, 2013, '', MO, X, '', *dd('25 June 2013'), '', EMIR),
    ('R022117', N, N, 1971, 1995, HG, X, X, 'prime minister from 29 May 1970 (under the provisional constitution); kept the office as emir from 1972; to 27 June 1995', '1970年5月29日起任首相（依临时宪法）；1972年为埃米尔后仍兼任；至1995年6月27日'),
    HGR('R022119', N, N, '27 June 1995', '29 October 1996', 'the emir himself', '埃米尔自兼'),
    HGR('R022121', N, N, '29 October 1996', '3 April 2007'), HGR('R022122', N, N, '3 April 2007', '26 June 2013'),
    HGR('R022123', N, N, '26 June 2013', '28 January 2020'), HGR('R022125', N, N, '28 January 2020', '7 March 2023'), HGR('R022126', N, N, '7 March 2023', '')], W)

# --- UAE (presidents; prime ministers); the one-day acting presidents of 2004 and 2022 left out
LAE = ('enwiki "President of the United Arab Emirates" and "List of prime ministers of the United Arab Emirates" (tables)', '英文维基“阿联酋总统”与“阿联酋总理列表”（表）')
RR(UAE, LAE, [
    ('R022128', N, N, 1971, 2004, HS, X, X, 'ruler of Abu Dhabi; president 2 December 1971 – 2 November 2004 (d.)', '阿布扎比统治者；总统，1971年12月2日—2004年11月2日（卒）', '', PRES),
    ('R022131', N, N, 2004, 2022, HS, X, X, '3 November 2004 – 13 May 2022 (d.); after his stroke of January 2014 Mohamed bin Zayed, crown prince of Abu Dhabi, ran affairs', '2004年11月3日—2022年5月13日（卒）；2014年1月其中风后由阿布扎比王储穆罕默德·本·扎耶德主政', '', PRES),
    ('R022133', N, N, 2022, '', HS, X, '', *dd('14 May 2022'), '', PRES)] +
   [HGR(rid, N, N, a, b) for rid, a, b in [('R022127', '9 December 1971', '30 April 1979'), ('R022129', '30 April 1979', '7 October 1990'),
                                         ('R022130', '7 October 1990', '4 January 2006'), ('R022132', '11 February 2006', '')]], W)

# ------------------------------------------------------------------ 4. attributes (§7)
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'] or 2026)) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='exact', ep='exact'):
    open_end = (e == 2026 and not d.spans(pid)[-1]['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=('' if open_end else ep)).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=('' if open_end else e), is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS, CONST, MIL_, PERS, PARTY, COMM, PRESR, SEMI, DIRR = ('gov.mon.absolute', 'gov.mon.constitutional', 'gov.military', 'gov.personalist', 'gov.party', 'gov.party.communist',
                                                         'gov.rep.presidential', 'gov.rep.semi_presidential', 'gov.rep.directorial')
def S(pid, govs, caps, rel, lang, eth, ideo=()):
    """govs: (value, en, zh, start|0, end|0); caps: (place, start|0, end|0, en, zh[, role]); rel/lang/eth/ideo rows: (value, en, zh[, cert[, start, end[, role]]])"""
    s_, e_ = whole(pid)
    for i, g_ in enumerate(govs):
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4])
    for attr, rows, role0 in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling'), ('ideology', ideo, 'official')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4] or s_, r[5] or e_) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, r[6] if len(r) > 6 else role0, a, b, 'true' if i == 0 else 'false', en, zh, (r[3] if len(r) > 3 and r[3] else 'probable'))
for pl, lat, lon, q in [('place.aden', '12.8', '45.033', 'Q131694'), ('place.manama', '26.223', '50.588', 'Q3882'), ('place.doha', '25.287', '51.533', 'Q3861'),
                        ('place.abu_dhabi', '24.467', '54.367', 'Q1519'), ('place.north_nicosia', '35.19', '33.364', 'Q2762100')]:
    t_ = next(x for x in d.t['vocab/places'] if x['id'] == pl)
    if not t_['lat']:
        d.set_term('places', pl, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W, reason='coordinates and QID from the enwiki API (S215)')
AR_L = [('lang.arabic', 'Arabic', '阿拉伯语')]
ISL = lambda en, zh: [('rel.islam', en, zh)]
S(CYP, [(PRESR, 'Presidential republic under the constitution of 1960: the president heads state and government; the Turkish Cypriot vice-presidency and seats vacant since 1963–1964',
         '依1960年宪法之总统共和制：总统为国家与政府首脑；土族塞人副总统与议席自1963—1964年起空缺', 0, 0)],
  [('place.nicosia', 0, 0, 'Nicosia', '尼科西亚')], [],
  [('lang.greek', 'Greek, official with Turkish (constitution, art. 3)', '希腊语，与土耳其语并为官方语言（宪法第3条）'), ('lang.turkish', 'Turkish, official with Greek (constitution, art. 3)', '土耳其语，与希腊语并为官方语言（宪法第3条）')],
  [('eth.greek', 'Greek Cypriots (the president, by the constitution of 1960; the Turkish Cypriots withdrew from the institutions in 1963–1964)', '希腊族塞人（依1960年宪法任总统；土族塞人1963—1964年退出各机构）')])
S(TRNC, [(SEMI, 'Semi-presidential republic under the constitution of 1985: an elected president and a prime minister responsible to the Assembly of the Republic',
          '依1985年宪法之半总统共和制：民选总统与对共和国议会负责之总理', 0, 0)],
  [('place.north_nicosia', 0, 0, 'North Nicosia (Lefkoşa)', '北尼科西亚（莱夫科沙）')], [],
  [('lang.turkish', 'Turkish, the official language (constitution of 1985, art. 2)', '土耳其语，官方语言（1985年宪法第2条）')],
  [('eth.turkish', 'Turkish Cypriots', '土族塞浦路斯人')],
  [('ideo.secularism', 'A secular republic (constitution of 1985, art. 1)', '世俗共和国（1985年宪法第1条）')])
S(YAR, [(MIL_, 'Military rule: Sallal and the Revolutionary Command Council, with the Egyptian army', '军政：萨拉勒与革命指挥委员会，有埃及军队', 0, 1967),
        (DIRR, 'Collective presidency of the civilian Republican Council under al-Iryani; the permanent constitution of 1970 and the Consultative Council', '伊里亚尼领导之文职共和委员会集体元首制；1970年永久宪法与协商会议', 1967, 1974),
        (MIL_, 'Military rule of al-Hamdi\'s Military Command Council, the constitution suspended', '哈姆迪军事指挥委员会之军政，宪法停止', 1974, 1978),
        (PERS, 'Saleh\'s personal rule through the army, his tribe and kin and, from 1982, the General People\'s Congress (parties banned)', '萨利赫依军队、本部落与亲族及1982年起之全国人民大会（禁止政党）之个人统治', 1978, 0)],
  [('place.sanaa', 0, 0, 'Sana\'a', '萨那')], ISL('Islam the religion of the state (constitution of 1970); Zaydi north, Shafi\'i south and Tihama', '伊斯兰教为国教（1970年宪法）；北部栽德派，南部与帖哈麦沙斐仪派'), AR_L,
  [('eth.arab', 'Arabs (officers and tribal shaykhs of the Zaydi highlands)', '阿拉伯人（栽德派高地之军官与部落酋长）')])
S(PDRY, [(PARTY, 'One-party state of the National Liberation Front under Qahtan al-Shaabi', '卡赫坦·沙比领导之民族解放阵线一党制国家', 0, 1969),
         (COMM, 'Marxist–Leninist one-party state: the front\'s left from 1969, the Yemeni Socialist Party from 1978, with a Presidium and a Council of Ministers', '马克思列宁主义一党制国家：1969年起阵线左派，1978年起也门社会党，设主席团与部长会议', 1969, 0)],
  [('place.aden', 0, 0, 'Aden', '亚丁')], ISL('Islam the religion of the state (constitution of 1970, art. 47)', '伊斯兰教为国教（1970年宪法第47条）'), AR_L,
  [('eth.arab', 'Arabs', '阿拉伯人')],
  [('ideo.marxism_leninism', 'Scientific socialism, the state doctrine from the Corrective Move', '科学社会主义，“纠正行动”起之国家学说', '', 1969, 0)])
S(YEM, [(DIRR, 'Five-member Presidential Council of the two former states under Saleh (unity agreement and constitution of 1990)', '萨利赫主持、两前国家组成之五人总统委员会（1990年统一协定与宪法）', 0, 1994),
        (PRESR, 'Presidential republic under the amended constitution of 1994; from 2015 the recognised government at Aden beside the Houthi rival government in Sanaa (S184 C277)', '依1994年修订宪法之总统共和制；2015年起亚丁之受承认政府与萨那之胡塞对立政府并存（S184 C277）', 1994, 2022),
        (DIRR, 'The eight-member Presidential Leadership Council holds the powers of the president (7 April 2022)', '八人总统领导委员会行使总统权力（2022年4月7日）', 2022, 0)],
  [('place.sanaa', 0, 2015, 'Sana\'a', '萨那'), ('place.aden', 2015, 0, 'Aden, the temporary capital of the recognised government from March 2015 (much of the government sat in Riyadh at times)', '亚丁，2015年3月起受承认政府之临时首都（政府部分时期驻利雅得）'),
   ('place.sanaa', 2015, 0, 'Sana\'a, the constitutional capital, held by the Houthis', '萨那，宪法首都，为胡塞所据', 'official')],
  ISL('Islam the religion of the state and Sharia the source of all legislation (constitution, arts 2–3)', '伊斯兰教为国教，沙里亚为一切立法之来源（宪法第2—3条）'), AR_L,
  [('eth.arab', 'Arabs', '阿拉伯人')])
S(BHR, [(ABS, 'Absolute monarchy: the emir rules with a prime minister of the house; the constitution of 1973 and the National Assembly suspended from 1975', '君主专制：埃米尔与王室首相共治；1973年宪法与国民议会自1975年停止', 0, 2002),
        (CONST, 'Constitutional monarchy under the constitution of 2002: an elected Council of Representatives beside an appointed Consultative Council; the king appoints the government', '依2002年宪法之君主立宪制：民选众议院与任命之协商会议并立；国王任命政府', 2002, 0)],
  [('place.manama', 0, 0, 'Manama', '麦纳麦')], ISL('Islam the religion of the state (constitution, art. 2); a Shia majority under a Sunni dynasty', '伊斯兰教为国教（宪法第2条）；逊尼派王朝治下什叶派居多'), AR_L,
  [('eth.arab', 'Arabs (the Al Khalifa house)', '阿拉伯人（哈利法家族）')])
S(QAT, [(ABS, 'Absolute monarchy of the Al Thani under the provisional constitution of 1970 and the constitution of 2004; an appointed Shura Council (partly elected 2021, elections abolished by the referendum of 2024)',
         '萨尼家族之君主专制，依1970年临时宪法与2004年宪法；协商会议由任命（2021年部分民选，2024年公投废除选举）', 0, 0)],
  [('place.doha', 0, 0, 'Doha', '多哈')], ISL('Islam the religion of the state and Sharia a main source of legislation (constitution, art. 1)', '伊斯兰教为国教，沙里亚为立法之主要来源（宪法第1条）'), AR_L,
  [('eth.arab', 'Arabs (the Al Thani house)', '阿拉伯人（萨尼家族）')])
S(UAE, [(ABS, 'Federation of seven hereditary monarchies: the Federal Supreme Council of the rulers elects the president and approves the prime minister; the Federal National Council advisory (partly elected from 2006)',
         '七个世袭君主国之联邦：各统治者组成之联邦最高委员会选举总统并批准总理；联邦国民议会为咨询机构（2006年起部分民选）', 0, 0)],
  [('place.abu_dhabi', 0, 0, 'Abu Dhabi', '阿布扎比')], ISL('Islam the official religion of the federation (constitution, art. 7)', '伊斯兰教为联邦官方宗教（宪法第7条）'), AR_L,
  [('eth.arab', 'Arabs (the Al Nahyan and Al Maktoum houses)', '阿拉伯人（纳哈扬与马克图姆家族）')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
def M(a, p):
    return (a[0], a[1], a[2], a[3], a[4], p[0], p[1], p[2], p[3], p[4], (a[5] + ' ' + p[5]).strip(), a[6] + p[6])
def PA(a, ay, src, en, zh, cert='probable', meth='published'):
    return (a, ay, meth, src, cert, f'Area: {en}', f'面积：{zh}')
def PP(p, py, src, en, zh, cert='probable', meth='published'):
    return (p, py, meth, src, cert, f'Population: {en}', f'人口：{zh}')
def EP(p, py, src, en, zh):
    return (p, py, 'estimate', src, 'disputed', f'Population: estimate (order of magnitude): {en}', f'人口：估计（数量级）：{zh}')
def UNY(p, py):
    return PP(p, py, POP, f'UN World Population Prospects 2024, mid-year {py}, {p:g} million (StatisticsTimes; the whole of Yemen, the Houthi-held north included, S184 C277).',
              f'联合国《世界人口展望》2024年版，{py}年年中{p:g}百万（StatisticsTimes；全也门，含胡塞控制之北部，S184 C277）。')
def DYS(p, py, share, un):
    return PP(p, py, POP, f'derived: UN WPP 2024 mid-year {py} for the whole of Yemen ({un:g} million, StatisticsTimes) less the South\'s share of about {100 - share}% (the PDRY censuses of 1973, 1.59 million, and 1988, 2.35 million): about {p:g} million.',
              f'推算：联合国《世界人口展望》2024年版{py}年年中全也门（{un:g}百万，StatisticsTimes）减去南方约{100 - share}%之份额（民主也门1973年普查159万、1988年普查235万）：约{p:g}百万。', meth='derived')
def DSY(p, py, share, un):
    return PP(p, py, POP + ';' + W, f'derived: about {share}% of the UN WPP 2024 mid-year {py} figure for the whole of Yemen ({un:g} million), the South\'s share at the censuses of 1973 (1.59 million) and 1988 (2.35 million; enwiki "South Yemen"): about {p:g} million.',
              f'推算：联合国《世界人口展望》2024年版{py}年年中全也门数（{un:g}百万）之约{share}%，即南方于1973年（159万）与1988年（235万；英文维基“南也门”）普查之份额：约{p:g}百万。', meth='derived')
CA1 = ('the island (9,251 km², enwiki "Cyprus") less the British Sovereign Base Areas (254 km²): about 8,997 km²; the Turkish Cypriot enclaves of 1963–1974 (a few per cent) are included. Cliopatria "Republic of Cyprus" draws 11.4 thousand km² for 1961–1975.',
       '全岛（9,251平方公里，英文维基“塞浦路斯”）减去英国主权基地区（254平方公里）：约8,997平方公里；含1963—1974年土族塞人飞地（数个百分点）。Cliopatria“Republic of Cyprus”1961—1975年绘为1.14万平方公里。')
CA2 = ('the government-controlled south: the island (9,251 km²) less the Sovereign Base Areas (254), the north (3,355, enwiki "Northern Cyprus") and the UN buffer zone (346, enwiki "United Nations Buffer Zone in Cyprus"): about 5,296 km². Cliopatria draws 7.1 thousand km² from 1976.',
       '政府控制之南部：全岛（9,251平方公里）减去主权基地区（254）、北部（3,355，英文维基“北塞浦路斯”）与联合国缓冲区（346，英文维基“塞浦路斯联合国缓冲区”）：约5,296平方公里。Cliopatria 1976年起绘为7,100平方公里。')
TA = ('the north, 3,355 km² (enwiki "Northern Cyprus"); Cliopatria "Turkish Republic of Northern Cyprus" draws 4.3 thousand km² (from 1976).', '北部，3,355平方公里（英文维基“北塞浦路斯”）；Cliopatria“Turkish Republic of Northern Cyprus”绘为4,300平方公里（1976年起）。')
YAA = ('136,000 km² (enwiki "Yemen Arab Republic"); Cliopatria\'s "North Yemen" layer draws 151.1 thousand km²; older reference works give about 195,000.', '136,000平方公里（英文维基“阿拉伯也门共和国”）；Cliopatria“North Yemen”图层绘为15.11万平方公里；旧工具书作约195,000。')
SYA = ('336,869 km² (enwiki "South Yemen", after Ismael 1986); Cliopatria "People\'s Democratic Republic of Yemen" draws 313.2 thousand km².', '336,869平方公里（英文维基“南也门”，据Ismael 1986）；Cliopatria“People\'s Democratic Republic of Yemen”绘为31.32万平方公里。')
YEA = ('455,503 km² (enwiki "Yemen", after the Ministry of Water and Environment); Cliopatria "Republic of Yemen" draws 463.1 thousand km²; older works give 527,968. The Houthi-held north is counted (S184 C277).',
       '455,503平方公里（英文维基“也门”，据水与环境部）；Cliopatria“Republic of Yemen”绘为46.31万平方公里；旧作527,968。胡塞控制之北部计入（S184 C277）。')
BHA = ('786.8 km² (enwiki "Bahrain"; reclamation since 1971 does not change the phase area, §7b D15); Cliopatria "Kingdom of Bahrain" draws 0.9 thousand km².', '786.8平方公里（英文维基“巴林”；1971年以来之填海不改变阶段面积，§7b D15）；Cliopatria“Kingdom of Bahrain”绘为900平方公里。')
QAA = ('11,581 km² (enwiki "Qatar"); Cliopatria "State of Qatar" draws 12.8 thousand km².', '11,581平方公里（英文维基“卡塔尔”）；Cliopatria“State of Qatar”绘为1.28万平方公里。')
AEA = ('83,600 km² (enwiki "United Arab Emirates"); Cliopatria draws 77.6 thousand km²; Abu Musa and the Tunbs, held by Iran since 1971, are not counted.', '83,600平方公里（英文维基“阿拉伯联合酋长国”）；Cliopatria绘为7.76万平方公里；1971年起伊朗所据之阿布穆萨与通布诸岛不计入。')
DC, DB, DQ, DU = 'Demographics of Cyprus', 'Demographics of Bahrain', 'Demographics of Qatar', 'Demographics of the United Arab Emirates'
MEAS = {
    CYP: [M(PA(8.997, 1965, W + ';' + CLIO, CA1[0], CA1[1], meth='derived'),
            PP(0.634, 1973, W, f'mid-year estimate for the whole island 1973, 634,000 (enwiki "{DC}"); the census of 1960 counted 573,566.', f'1973年全岛年中估计634,000（英文维基“塞浦路斯人口”）；1960年人口普查573,566。')),
          M(PA(5.296, 1990, W + ';' + CLIO, CA2[0], CA2[1], meth='derived'),
            PP(0.718, 2003, W, f'mid-year estimate for the government-controlled area 2003, 717,800 (Statistical Service, enwiki "{DC}").', f'2003年政府控制区年中估计717,800（统计局，英文维基“塞浦路斯人口”）。')),
          M(PA(5.296, 2025, W + ';' + CLIO, CA2[0], CA2[1], meth='derived'),
            PP(0.983, 2025, W, f'mid-year estimate for the government-controlled area 2025, 983,000 (enwiki "{DC}"); the census of 2021 counted 923,381.', f'2025年政府控制区年中估计983,000（英文维基“塞浦路斯人口”）；2021年人口普查923,381。'))],
    TRNC: [M(PA(3.355, 1996, W + ';' + CLIO, TA[0], TA[1]), PP(0.201, 1996, W, 'census of 15 December 1996, 200,587 (enwiki "Demographics of Northern Cyprus").', '1996年12月15日人口普查，200,587（英文维基“北塞浦路斯人口”）。', meth='census')),
           M(PA(3.355, 2021, W + ';' + CLIO, TA[0], TA[1]), PP(0.383, 2021, W, 'official count of 2021, 382,836 (Anadolu Agency, enwiki "Northern Cyprus"); the projections of 2022–2025 (463,000–590,000) are not used.', '2021年官方统计382,836（阿纳多卢通讯社，英文维基“北塞浦路斯”）；2022—2025年之推算（46.3万至59万）不采用。'))],
    YAR: [M(PA(136, 1965, W + ';' + CLIO, YAA[0], YAA[1]), DYS(5.15, 1967, 79, 6.516)),
          M(PA(136, 1970, W + ';' + CLIO, YAA[0], YAA[1]), DYS(6.28, 1974, 79, 7.897)),
          M(PA(136, 1976, W + ';' + CLIO, YAA[0], YAA[1]), DYS(7.14, 1978, 80, 8.927)),
          M(PA(136, 1985, W + ';' + CLIO, YAA[0], YAA[1]), DYS(10.96, 1989, 82, 13.364))],
    PDRY: [M(PA(336.869, 1968, W + ';' + CLIO, SYA[0], SYA[1]), DSY(1.44, 1969, 21, 6.876)),
           M(PA(336.869, 1975, W + ';' + CLIO, SYA[0], SYA[1]), PP(1.59, 1973, W, 'census of 1973, about 1.59 million (enwiki "South Yemen").', '1973年人口普查，约159万（英文维基“南也门”）。', meth='census')),
           M(PA(336.869, 1982, W + ';' + CLIO, SYA[0], SYA[1]), DSY(2.12, 1985, 18.5, 11.454)),
           M(PA(336.869, 1988, W + ';' + CLIO, SYA[0], SYA[1]), PP(2.345, 1988, W, 'census of 1988, 2,345,266 (enwiki "South Yemen", after the census report).', '1988年人口普查，2,345,266（英文维基“南也门”，据普查报告）。', meth='census'))],
    YEM: [M(PA(455.503, 1992, W + ';' + CLIO, YEA[0], YEA[1]), UNY(15.564, 1993)),
          M(PA(455.503, 2005, W + ';' + CLIO, YEA[0], YEA[1]), UNY(26.754, 2010)),
          M(PA(455.503, 2013, W + ';' + CLIO, YEA[0], YEA[1]), UNY(30.226, 2014)),
          M(PA(455.503, 2018, W + ';' + CLIO, YEA[0], YEA[1]), UNY(37.14, 2021)),
          M(PA(455.503, 2023, W + ';' + CLIO, YEA[0], YEA[1]), UNY(40.583, 2024)),
          M(PA(455.503, 2026, W + ';' + CLIO, YEA[0], YEA[1]), UNY(42.962, 2026))],
    BHR: [M(PA(0.7868, 1990, W + ';' + CLIO, BHA[0], BHA[1]), PP(0.651, 2001, W, f'census of 2001, 650,604 (enwiki "{DB}").', '2001年人口普查，650,604（英文维基“巴林人口”）。', meth='census')),
          M(PA(0.7868, 2010, W + ';' + CLIO, BHA[0], BHA[1]), PP(1.235, 2010, W, f'census of 2010, 1,234,571, of whom 54% foreign (enwiki "{DB}").', '2010年人口普查，1,234,571，其中54%为外籍（英文维基“巴林人口”）。', meth='census')),
          M(PA(0.7868, 2024, W + ';' + CLIO, BHA[0], BHA[1]), PP(1.589, 2024, W, f'official figure for 2024, 1,588,670 (enwiki "{DB}"); the census of 2020 counted 1,501,635.', '2024年官方数字1,588,670（英文维基“巴林人口”）；2020年人口普查1,501,635。'))],
    QAT: [M(PA(11.581, 1990, W + ';' + CLIO, QAA[0], QAA[1]), PP(0.498, 1995, W, f'mid-year 1995, 497,551 (enwiki "{DQ}").', '1995年年中，497,551（英文维基“卡塔尔人口”）。')),
          M(PA(11.581, 2010, W + ';' + CLIO, QAA[0], QAA[1]), PP(2.004, 2013, W, f'mid-year 2013, 2,003,700 (enwiki "{DQ}"); the census of 2010 counted 1.70 million.', '2013年年中，2,003,700（英文维基“卡塔尔人口”）；2010年人口普查170万。')),
          M(PA(11.581, 2024, W + ';' + CLIO, QAA[0], QAA[1]), PP(3.143, 2024, W, f'mid-year 2024, 3,143,491 (enwiki "{DQ}"); the planning council gives 3,214,609 for 2025.', '2024年年中，3,143,491（英文维基“卡塔尔人口”）；规划委员会作2025年3,214,609。'))],
    UAE: [M(PA(83.6, 1990, W + ';' + CLIO, AEA[0], AEA[1]), PP(4.088, 2004, W, f'estimate for 2004, 4,088,000 (enwiki "{DU}"); the census of 2005 counted 4,106,427.', '2004年估计4,088,000（英文维基“阿联酋人口”）；2005年人口普查4,106,427。')),
          M(PA(83.6, 2015, W + ';' + CLIO, AEA[0], AEA[1]), PP(10.289, 2022, W, f'official estimate for 2022, 10,288,946 (enwiki "{DU}").', '2022年官方估计10,288,946（英文维基“阿联酋人口”）。')),
          M(PA(83.6, 2024, W + ';' + CLIO, AEA[0], AEA[1]), PP(11.294, 2024, W, f'official estimate for 2024, 11,294,243 (enwiki "{DU}").', '2024年官方估计11,294,243（英文维基“阿联酋人口”）。'))]}
GRADED = LEGA
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (';'.join([v[3], v[8]])).split(';') if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def eid(name):
    return next(x['event_id'] for x in d.t['events'] if x['name_en'] == name)
d.link_event(eid('Turkish invasion of Cyprus'), CYP, 'affected', 'phase', source=W)
EVS = [
    ('Bloody Christmas (1963)', '1963年血色圣诞', 'evt.mass_atrocity', 1963, 1964, [(CYP, 'party', '')],
     'Intercommunal violence from 21 December 1963 left hundreds dead; the Turkish Cypriots withdrew into enclaves and from the institutions, and UNFICYP was sent (March 1964).', '1963年12月21日起之族群暴力致数百人死亡；土族塞人退入飞地并退出各机构，联合国派遣维和部队（1964年3月）。', dict(wikidata='Q1661774')),
    ('1974 Cypriot coup d\'état', '1974年塞浦路斯政变', 'evt.coup', 1974, 1974, [(CYP, 'party', 'phase')],
     'The Cypriot National Guard under Greek officers and EOKA-B overthrew Makarios (15 July 1974) and installed Nikos Sampson; Turkey invaded five days later.', '希腊军官率领之塞浦路斯国民警卫队与“埃奥卡-B”推翻马卡里奥斯（1974年7月15日），扶立尼科斯·桑普森；五日后土耳其入侵。', dict(wikidata='Q2069434', start_month='7', start_day='15')),
    ('2004 Cypriot Annan Plan referendums', '2004年塞浦路斯安南计划公投', 'evt.election', 2004, 2004, [(CYP, 'party', 'phase'), (TRNC, 'party', 'phase')],
     'Separate referendums on the UN plan for a United Cyprus Republic (24 April 2004): 65% of Turkish Cypriots voted yes, 76% of Greek Cypriots no.', '就联合国之塞浦路斯联合共和国方案分别公投（2004年4月24日）：65%土族塞人赞成，76%希腊族塞人反对。', dict(wikidata='Q4801044')),
    ('2004 enlargement of the European Union', '2004年欧盟扩大', 'evt.treaty', 2004, 2004, [(CYP, 'party', '')],
     'Cyprus joined the European Union with nine other states (1 May 2004); the acquis is suspended in the north.', '塞浦路斯与其他九国加入欧盟（2004年5月1日）；欧盟法在北部暂停适用。', dict(wikidata='Q1230874')),
    ('2012–2013 Cypriot financial crisis', '2012—2013年塞浦路斯金融危机', 'evt.economic_crisis', 2012, 2013, [(CYP, 'party', '')],
     'The losses of the banks on Greek debt led to the EU–IMF rescue of March 2013 with a bail-in of large deposits and the closure of Laiki Bank.', '银行在希腊债务上之亏损导致2013年3月欧盟—国际货币基金组织救助，大额存款被强制减记，大众银行关闭。', dict(wikidata='Q4625271')),
    ('1967 North Yemen coup d\'état', '1967年北也门政变', 'evt.coup', 1967, 1967, [(YAR, 'party', 'phase')],
     'Republican dissidents deposed Sallal while he was abroad (5 November 1967), as the Egyptian army withdrew; al-Iryani\'s Republican Council took power.', '共和派异见者趁萨拉勒出访将其废黜（1967年11月5日），时埃及军队撤离；伊里亚尼之共和委员会掌权。', dict(wikidata='Q125740235')),
    ('Siege of Sanaa (1967)', '萨那之围（1967年）', 'evt.siege', 1967, 1968, [(YAR, 'party', ''), (KYE, 'party', '')],
     'The royalists besieged Sanaa for seventy days (December 1967 – February 1968) after the Egyptian withdrawal; the republicans held the city.', '埃及撤军后保王派围萨那七十日（1967年12月—1968年2月）；共和派守住该城。', dict(wikidata='Q17034099', place_id='place.sanaa')),
    ('June 13 Corrective Movement', '六月十三日纠正运动', 'evt.coup', 1974, 1974, [(YAR, 'party', 'phase')],
     'Officers under Ibrahim al-Hamdi deposed al-Iryani in a bloodless coup (13 June 1974) and formed the Military Command Council.', '易卜拉欣·哈姆迪率军官以不流血政变废黜伊里亚尼（1974年6月13日），组成军事指挥委员会。', dict(wikidata='Q133887518')),
    ('First Yemenite War', '第一次也门战争', 'evt.war', 1972, 1972, [(YAR, 'party', ''), (PDRY, 'party', '')],
     'Border war between North and South Yemen (September–October 1972), ended by the Cairo agreement on unity.', '南北也门边境战争（1972年9—10月），以开罗统一协议结束。', dict(wikidata='Q16126368')),
    ('Second Yemenite War', '第二次也门战争', 'evt.war', 1979, 1979, [(YAR, 'party', ''), (PDRY, 'party', '')],
     'South Yemeni forces and the National Democratic Front invaded the North (February–March 1979); Arab League mediation and the Kuwait agreement ended it.', '南也门军队与民族民主阵线入侵北方（1979年2—3月）；阿拉伯联盟斡旋与科威特协议结束战事。', dict(wikidata='Q12207418')),
    ('Yemeni unification', '也门统一', 'evt.unification', 1990, 1990, [(YAR, 'party', 'end'), (PDRY, 'party', 'end'), (YEM, 'party', 'start')],
     'The Yemen Arab Republic and the People\'s Democratic Republic of Yemen merged into the Republic of Yemen (22 May 1990).', '阿拉伯也门共和国与也门民主人民共和国合并为也门共和国（1990年5月22日）。', dict(wikidata='Q1139876', start_month='5', start_day='22', source='enwiki;' + WSY)),
    ('Aden Emergency', '亚丁紧急状态', 'evt.revolt', 1963, 1967, [(PDRY, 'party', 'start'), (UK, 'party', '')],
     'The insurgency of the National Liberation Front and FLOSY against British rule (from 10 December 1963) ended with the British withdrawal and independence (30 November 1967).', '民族解放阵线与解放南也门阵线反英起义（1963年12月10日起），以英国撤离与独立（1967年11月30日）告终。', dict(wikidata='Q3299864')),
    ('Corrective Move', '纠正行动', 'evt.coup', 1969, 1969, [(PDRY, 'party', 'phase')],
     'The left wing of the National Liberation Front removed Qahtan al-Shaabi (22 June 1969); Salim Rubaya Ali and Abdul Fattah Ismail took power.', '民族解放阵线左翼罢黜卡赫坦·沙比（1969年6月22日）；萨利姆·鲁巴伊·阿里与阿卜杜勒·法塔赫·伊斯梅尔掌权。', dict(wikidata='Q16951829')),
    ('South Yemeni crisis', '南也门危机', 'evt.civil_war', 1986, 1986, [(PDRY, 'party', 'phase')],
     'Fighting between the factions of the Yemeni Socialist Party in Aden (13–24 January 1986) killed thousands; Ali Nasir Muhammad fled to the North.', '也门社会党各派于亚丁交战（1986年1月13—24日），数千人死亡；阿里·纳赛尔·穆罕默德逃往北方。', dict(wikidata='Q1276892')),
    ('Yemeni civil war (1994)', '也门内战（1994年）', 'evt.civil_war', 1994, 1994, [(YEM, 'party', 'phase')],
     'The southern leaders declared the Democratic Republic of Yemen (21 May 1994); northern forces took Aden (7 July 1994).', '南方领导人宣布也门民主共和国（1994年5月21日）；北方军队攻取亚丁（1994年7月7日）。', dict(wikidata='Q2461485', source='enwiki;' + WSY)),
    ('Yemeni revolution', '也门革命', 'evt.revolution', 2011, 2012, [(YEM, 'party', 'phase')],
     'Mass protests from January 2011 and the split of the army led Saleh to hand power to Hadi under the GCC initiative (November 2011 – February 2012).', '2011年1月起之大规模抗议与军队分裂，使萨利赫依海合会倡议向哈迪交权（2011年11月—2012年2月）。', dict(wikidata='Q210005')),
    ('Houthi takeover of Yemen', '胡塞夺取也门政权', 'evt.coup', 2014, 2015, [(YEM, 'affected', '')],
     'The Houthis took Sanaa (21 September 2014), forced Hadi and his government to resign (January 2015) and set up the Supreme Revolutionary Committee (6 February 2015).', '胡塞武装攻取萨那（2014年9月21日），迫使哈迪与政府辞职（2015年1月），设立最高革命委员会（2015年2月6日）。', dict(wikidata='Q18145759')),
    ('Yemeni civil war (2014–present)', '也门内战（2014年至今）', 'evt.civil_war', 2014, '', [(YEM, 'party', '')],
     'The war between the Houthi government in Sanaa and the recognised government with its allies, with the Saudi-led coalition from 2015; a truce from April 2022 broke down in 2026.', '萨那胡塞政府与受承认政府及其盟友之战，2015年起有沙特主导之联军介入；2022年4月起之停火于2026年破裂。', dict(wikidata='Q19686631', source='enwiki;' + REUY)),
    ('Saudi-led intervention in the Yemeni civil war', '沙特主导之也门内战干预', 'evt.war', 2015, '', [(YEM, 'party', 'phase'), (SAU, 'party', ''), (UAE, 'party', '')],
     'A coalition led by Saudi Arabia and the UAE intervened for Hadi\'s government with an air campaign from 26 March 2015 and ground forces in the south.', '沙特与阿联酋领导之联军自2015年3月26日起以空袭及南部地面部队支持哈迪政府。', dict(wikidata='Q19682450')),
    ('Battle of Sanaa (2017)', '萨那之战（2017年）', 'evt.battle', 2017, 2017, [(YEM, 'affected', '')],
     'Fighting between the Houthis and Saleh\'s forces in Sanaa ended with Saleh\'s killing (4 December 2017).', '萨那胡塞武装与萨利赫部队交战，以萨利赫被杀（2017年12月4日）告终。', dict(wikidata='Q44407676', place_id='place.sanaa')),
    ('Red Sea crisis', '红海危机', 'evt.war', 2023, '', [(YEM, 'affected', ''), (USA, 'party', ''), (UK, 'party', ''), (ISR, 'party', '')],
     'Houthi missile and drone attacks on shipping in the Red Sea and the Bab al-Mandeb from 19 October 2023, answered by US, British and Israeli strikes on Houthi-held Yemen.', '自2023年10月19日起胡塞武装以导弹与无人机袭击红海与曼德海峡之航运，美、英与以色列空袭胡塞控制之也门作为回应。', dict(wikidata='Q123285238')),
    ('2025–2026 southern Yemen campaign', '2025—2026年南也门战事', 'evt.civil_war', 2025, 2026, [(YEM, 'party', 'phase'), (SAU, 'party', ''), (UAE, 'affected', '')],
     'The Southern Transitional Council seized most of the former South (from 2 December 2025); a Saudi-backed counter-offensive retook Mukalla and Aden (January 2026) and the STC announced its dissolution.', '南方过渡委员会夺取前南方大部（2025年12月2日起）；沙特支持之反攻收复穆卡拉与亚丁（2026年1月），该委员会宣布解散。', dict(wikidata='Q137209864')),
    ('2026 Yemen offensives', '2026年也门攻势', 'evt.war', 2026, '', [(YEM, 'party', '')],
     'The Houthi offensive from 3 September 2026 took the Red Sea coast and Mokha and advanced towards Aden, ending the truce of 2022.', '胡塞武装自2026年9月3日起之攻势夺取红海沿岸与穆哈并逼近亚丁，终结2022年停火。', dict(wikidata='Q141349562', source='enwiki;' + REUY + ';' + AJY)),
    ('1990s uprising in Bahrain', '1990年代巴林起义', 'evt.revolt', 1994, 1999, [(BHR, 'party', '')],
     'Protests and riots for the restoration of the constitution of 1973 and the parliament (1994–1999), met with arrests and exiles.', '要求恢复1973年宪法与议会之抗议与骚乱（1994—1999年），遭逮捕与流放镇压。', dict(wikidata='Q4117896')),
    ('National Action Charter of Bahrain', '巴林国民行动宪章', 'evt.election', 2001, 2001, [(BHR, 'party', '')],
     'Approved by 98.4% in a referendum (14–15 February 2001); it led to the constitution of 2002 and the kingdom.', '公投以98.4%通过（2001年2月14—15日）；导致2002年宪法与王国成立。', dict(wikidata='Q6970162')),
    ('2011 Bahraini uprising', '2011年巴林起义', 'evt.revolt', 2011, 2011, [(BHR, 'party', 'phase'), (SAU, 'party', ''), (UAE, 'party', '')],
     'Protests at the Pearl Roundabout (from 14 February 2011) were crushed after the Peninsula Shield Force of Saudi and Emirati troops entered (14 March 2011).', '珍珠广场抗议（2011年2月14日起）在沙特与阿联酋军队组成之半岛盾牌部队进入（2011年3月14日）后被镇压。', dict(wikidata='Q242864')),
    ('1972 Qatari coup d\'état', '1972年卡塔尔政变', 'evt.coup', 1972, 1972, [(QAT, 'party', '')],
     'Khalifa bin Hamad, the heir and prime minister, deposed his cousin Emir Ahmad bin Ali while he was hunting in Iran (22 February 1972).', '王储兼首相哈利法·本·哈马德趁其堂兄埃米尔艾哈迈德·本·阿里在伊朗狩猎时将其废黜（1972年2月22日）。', dict(wikidata='Q104530770')),
    ('1995 Qatari coup d\'état', '1995年卡塔尔政变', 'evt.coup', 1995, 1995, [(QAT, 'party', 'phase')],
     'Crown Prince Hamad bin Khalifa deposed his father while he was in Switzerland (27 June 1995).', '王储哈马德·本·哈利法趁其父在瑞士时将其废黜（1995年6月27日）。', dict(wikidata='Q104530713')),
    ('1996 Qatari coup attempt', '1996年卡塔尔政变未遂', 'evt.coup', 1996, 1996, [(QAT, 'party', '')],
     'A plot to restore Khalifa bin Hamad, reportedly with Saudi, Emirati and Bahraini help, was foiled (February 1996).', '恢复哈利法·本·哈马德之密谋被挫败（1996年2月），据报有沙特、阿联酋与巴林协助。', dict(wikidata='Q25450330')),
    ('Seizure of Abu Musa and the Greater and Lesser Tunbs', '夺取阿布穆萨与大小通布岛', 'evt.invasion', 1971, 1971, [(IRP, 'party', ''), (UAE, 'affected', '')],
     'Iranian forces took the Tunbs from Ras al-Khaimah and landed on Abu Musa under an agreement with Sharjah (30 November 1971), two days before the union.', '伊朗军队自哈伊马角夺取通布诸岛，并依与沙迦之协议登陆阿布穆萨（1971年11月30日），在联邦成立前二日。', dict(wikidata='Q4115029')),
    ('Abraham Accords', '亚伯拉罕协议', 'evt.treaty', 2020, 2020, [(UAE, 'party', ''), (BHR, 'party', ''), (ISR, 'party', ''), (USA, 'party', '')],
     'The UAE and Bahrain established relations with Israel at the White House (15 September 2020).', '阿联酋与巴林于白宫与以色列建交（2020年9月15日）。', dict(wikidata='Q99495661'))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 7. records
REC = [('Democratic Republic of Yemen', '也门民主共和国', 1994, 1994, 'i3', YEM, 'enwiki;' + WSY,
        'Proclaimed at Aden by Ali Salem al-Beidh and the southern leaders on 21 May 1994, with al-Attas as prime minister; northern forces took Aden on 7 July 1994 (WorldStatesmen): '
        'about seven weeks of control, never recognised (I3).',
        '1994年5月21日由阿里·萨利姆·白德与南方领导人于亚丁宣布，阿塔斯任总理；北方军队于1994年7月7日攻取亚丁（WorldStatesmen）：控制约七周，未获承认（I3）。')]
for en, zh, s, e, oc, rel, src, ren, rzh in REC:
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=WA, outcome=oc, reason_en=ren, reason_zh=rzh, source=src, related_polity_id=rel,
                    start_precision='exact', end_precision='exact')

# ------------------------------------------------------------------ 8. administrations (W10)
ADM = [
    ('British Cyprus', '英属塞浦路斯', 'colony', 1878, 1960, UK, '', 'CYP', 'Q15240466',
     'Cyprus under British administration from the Cyprus Convention (4 June 1878; Ottoman sovereignty to 1914), annexed in 1914 and a crown colony from 1925, until independence (16 August 1960).',
     '依《塞浦路斯协定》（1878年6月4日；至1914年奥斯曼仍有主权）由英国管理，1914年被吞并，1925年起为直辖殖民地，至独立（1960年8月16日）止。', 'enwiki'),
    ('Sovereign Base Areas of Akrotiri and Dhekelia', '阿克罗蒂里与泽凯利亚主权基地区', 'colony', 1960, '', UK, '', 'CYP', 'Q37362',
     'The two British military bases kept under British sovereignty by the Treaty of Establishment (1960), about 254 km², a British Overseas Territory.', '依《建国条约》（1960年）保留英国主权之两处英国军事基地，约254平方公里，英国海外领土。', 'enwiki'),
    ('Turkish-occupied northern Cyprus', '土耳其占领下之北塞浦路斯', 'military_occupation', 1974, 1983, TUR, '', 'CYP', 'Q4250299',
     'The north held by the Turkish army after the invasion of 1974, governed by the Autonomous Turkish Cypriot Administration and from 13 February 1975 the Turkish Federated State of Cyprus, until the declaration of the TRNC (15 November 1983).',
     '1974年入侵后土耳其军队所据之北部，由土族塞人自治行政当局及1975年2月13日起之塞浦路斯土耳其族邦治理，至北塞浦路斯土耳其共和国宣布（1983年11月15日）止。', 'enwiki'),
    ('United Nations Buffer Zone in Cyprus', '塞浦路斯联合国缓冲区', 'international_administration', 1974, '', '', '', 'CYP', 'Q116970',
     'The Green Line between the ceasefire lines of 1974, patrolled by UNFICYP, about 346 km².', '1974年停火线之间之“绿线”，由联合国驻塞维和部队巡逻，约346平方公里。', 'enwiki'),
    ('Aden (Aden Settlement and Aden Colony)', '亚丁（亚丁殖民地）', 'colony', 1839, 1967, UK, '', 'YEM', 'Q49910',
     'Aden, taken by the Bombay Presidency (19 January 1839) and ruled from British India, a crown colony from 1 April 1937, the State of Aden in the Federation of South Arabia from 18 January 1963, until independence (30 November 1967).',
     '亚丁，1839年1月19日为孟买管区所取，由英属印度管辖，1937年4月1日起为直辖殖民地，1963年1月18日起为南阿拉伯联邦之亚丁邦，至独立（1967年11月30日）止。', 'enwiki;' + WSY),
    ('Aden Protectorate: the other sultanates and sheikhdoms', '亚丁保护地：其余苏丹国与酋长国', 'protectorate', 1886, 1967, UK, '', 'YEM', 'Q1865132',
     'The hinterland sultanates, emirates and sheikhdoms under British protection treaties (from the 1880s; Western and Eastern Protectorates from 1940), most of them in the Federation of South Arabia (1959–1967) or the Protectorate of South Arabia, until independence (30 November 1967); Lahej, the Qu\'aiti and the Kathiri states have rows of their own (A0352–A0354; X0751).',
     '受英国保护条约约束之腹地苏丹国、埃米尔国与酋长国（1880年代起；1940年起分西、东保护地），多数加入南阿拉伯联邦（1959—1967年）或南阿拉伯保护地，至独立（1967年11月30日）止；拉赫季、古阿伊提与卡西里另有其行（A0352—A0354；X0751）。', 'enwiki')]
for en, zh, typ, s, e, adm, nat, cc, q, nen, nzh, src in ADM:
    d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=adm, source=src, start_precision=('circa' if s == 1886 else 'exact'), end_precision=('exact' if e != '' else ''),
                         present_day_codes=cc, certainty='probable', note_en=nen, note_zh=nzh, native_polity_id=nat, wikidata=q)

# ------------------------------------------------------------------ 9. relations: the TRNC split from the Republic of Cyprus (1983); the rest kept (P01081 -> P01188, P01188/P01215 -> P01303, the two restoration_of rows)
d.add_relation(TRNC, CYP, 'split_from', start=1983, certainty='probable', source=W, note_en='Declared over the north held by the Turkish army since 1974 (D1 a).', note_zh='于1974年起土耳其军队所据之北部宣布成立（D1 a）。')

# ------------------------------------------------------------------ 10. flags (§7c strict)
FLG = [(CYP, 1960, '', 'Flag of Cyprus.svg', 'official', 'Flag of Cyprus', '塞浦路斯国旗',
        'The copper-coloured map of the island over two olive branches on white, by İsmet Güney, in use from 16 August 1960 (constitution, art. 4; redrawn 2006) (enwiki "Flag of Cyprus").', '白底上铜色全岛地图与两枝橄榄枝，伊斯梅特·居奈设计，1960年8月16日起使用（宪法第4条；2006年重绘）（英文维基“塞浦路斯国旗”）。'),
       (TRNC, 1984, '', 'Flag of the Turkish Republic of Northern Cyprus.svg', 'official', 'Flag of Northern Cyprus', '北塞浦路斯国旗',
        'A red crescent and star on white between two red stripes, adopted on 7 March 1984; the Turkish flag served in the first four months (enwiki "Flag of Northern Cyprus").', '白底红色星月夹于两红条之间，1984年3月7日通过；最初四个月使用土耳其国旗（英文维基“北塞浦路斯国旗”）。'),
       (YAR, 1962, 1990, 'Flag of North Yemen.svg', 'official', 'Flag of the Yemen Arab Republic', '阿拉伯也门共和国国旗',
        'Red, white and black with a green star, a form of the Arab Liberation Flag, from the revolution of 1962 (enwiki "Flag of Yemen").', '红白黑三色饰绿星，为阿拉伯解放旗之一式，1962年革命起使用（英文维基“也门国旗”）。'),
       (PDRY, 1967, 1990, 'Flag of South Yemen.svg', 'official', 'Flag of South Yemen', '南也门国旗',
        'Red, white and black with a light blue triangle and a red star at the hoist, adopted on 30 November 1967 (enwiki "Flag of Yemen").', '红白黑三色，旗杆侧饰浅蓝三角与红星，1967年11月30日通过（英文维基“也门国旗”）。'),
       (YEM, 1990, '', 'Flag of Yemen.svg', 'official', 'Flag of Yemen', '也门国旗',
        'Red, white and black, adopted on unification (22 May 1990) (enwiki "Flag of Yemen").', '红白黑三色，统一时（1990年5月22日）通过（英文维基“也门国旗”）。'),
       (BHR, 1971, 1972, 'Flag of Bahrain (1932–1972).svg', 'official', 'Flag of Bahrain (1932)', '巴林国旗（1932年）',
        'Red with a white serrated band of 28 points at the hoist, as since 1932, until the points were reduced to eight in 1972 (enwiki "Flag of Bahrain").', '红底，旗杆侧白色锯齿带有28个尖，沿1932年之制，至1972年减为八尖（英文维基“巴林国旗”）。'),
       (BHR, 1972, 2002, 'Flag of Bahrain (1972–2002).svg', 'official', 'Flag of Bahrain (1972)', '巴林国旗（1972年）',
        'The serrated band reduced to eight white points (1972) (enwiki "Flag of Bahrain").', '锯齿带减为八个白尖（1972年）（英文维基“巴林国旗”）。'),
       (BHR, 2002, '', 'Flag of Bahrain.svg', 'official', 'Flag of Bahrain', '巴林国旗',
        'Five white points for the five pillars of Islam, from 14 February 2002 (Decree-Law no. 4 of 2002) (enwiki "Flag of Bahrain").', '五个白尖代表伊斯兰五功，2002年2月14日起（2002年第4号法令）（英文维基“巴林国旗”）。'),
       (QAT, 1971, '', 'Flag of Qatar.svg', 'official', 'Flag of Qatar', '卡塔尔国旗',
        'Maroon with a white serrated band of nine points, officially adopted on 9 July 1971 before independence (enwiki "Flag of Qatar").', '褐红底饰九尖白色锯齿带，1971年7月9日独立前正式通过（英文维基“卡塔尔国旗”）。'),
       (UAE, 1971, '', 'Flag of the United Arab Emirates.svg', 'official', 'Flag of the United Arab Emirates', '阿拉伯联合酋长国国旗',
        'Green, white and black with a red vertical band at the hoist, by Abdullah Mohammed Al Maainah, adopted on 2 December 1971 (enwiki "Flag of the United Arab Emirates").', '绿白黑三色，旗杆侧红色竖条，阿卜杜拉·穆罕默德·迈纳设计，1971年12月2日通过（英文维基“阿联酋国旗”）。')]
for pid, s, e, f, evd, en, zh, nen, nzh in FLG:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', start_precision='exact', end_precision=('exact' if e != '' else ''),
               note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
CW = [(CYP, 'Republic of Cyprus', 'same', 'Q229', 'Snapshots 1961–2024 (11.4 thousand km² to 1975; 7.1 from 1976)', '快照1961—2024年（1975年前1.14万平方公里；1976年起7,100）'),
      (TRNC, 'Turkish Republic of Northern Cyprus', 'same', 'Q23681', 'Snapshots 1976–2024 (4.3 thousand km²; date_check: start 7 years early, the Turkish Cypriot administrations of 1974–1983)', '快照1976—2024年（4,300平方公里；date_check：起始早7年，即1974—1983年土族塞人行政当局）'),
      (YAR, 'North Yemen', 'part', 'Q267584', 'The 1970–1989 snapshots of a layer that starts with the Kingdom of Yemen in 1919 (151.1 thousand km²)', '始于1919年也门王国之图层中1970—1989年之快照（15.11万平方公里）'),
      (PDRY, 'People\'s Democratic Republic of Yemen', 'same', 'Q199841', 'Snapshots 1969–1989 (313.2 thousand km²; none for 1967–1968)', '快照1969—1989年（31.32万平方公里；1967—1968年无）'),
      (YEM, 'Republic of Yemen', 'same', 'Q805', 'Snapshots 1990–2024 (463.1 thousand km², one polygon for the whole country)', '快照1990—2024年（46.31万平方公里，全国一个多边形）'),
      (BHR, 'Kingdom of Bahrain', 'same', 'Q398', 'Snapshots 1973–2024 (0.9 thousand km²; none for 1971–1972)', '快照1973—2024年（900平方公里；1971—1972年无）'),
      (QAT, 'State of Qatar', 'same', 'Q846', 'Snapshots 1973–2024 (12.8 thousand km²; none for 1971–1972)', '快照1973—2024年（1.28万平方公里；1971—1972年无）'),
      (UAE, 'United Arab Emirates', 'same', 'Q878', 'Snapshots 1973–2024 (77.6 thousand km²; none for 1971–1972)', '快照1973—2024年（7.76万平方公里；1971—1972年无）')]
for pid, nm, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid, nm, relation=rel, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #24 USSR 1946–1964, #26 Republic of Ghana 1993– (typical
#     current state), #6 Western Qin (typical small state), #15 Seventh–Eighth Dynasty of Egypt (collapse); for the region Kuwait, Oman and Saudi Arabia (S211–S212), Lebanon and
#     Israel (S213), Jordan and Iraq (S214).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
CU = g('C', 'Ordinary output of press, schools and arts.', '报刊、学校与艺术之一般成就。')
RT = {}
RT[CYP] = [CC(g('C', 'Farming, copper and early tourism.', '农业、铜矿与初兴之旅游业。'), g('D', 'Could not stop the coup or the invasion of 1974.', '未能阻止1974年政变与入侵。'), CU, TC,
              g('C', 'The bicommunal constitution broke down in 1963.', '两族宪法于1963年瓦解。'), g('B', 'Schools and health services above the regional level.', '学校与卫生服务高于本地区水平。')),
           CC(g('B', 'Recovery on tourism, offshore banking and shipping.', '依旅游、离岸银行与航运复苏。'), g('D', 'Lost the north; relies on the UN line.', '失北部；依赖联合国停火线。'), CU, TC,
              g('B', 'Regular elections and a capable civil service.', '定期选举与干练之文官。'), g('B', 'Resettled the refugees; high literacy.', '安置难民；识字率高。')),
           CC(g('B', 'EU and euro member; survived the bail-in of 2013.', '欧盟与欧元成员；渡过2013年存款减记。'), g('D', 'A small National Guard facing the Turkish army.', '面对土耳其军队之小型国民警卫队。'), CU, TC,
              g('B', 'EU institutions; the passport scandal (2020).', '欧盟体制；护照丑闻（2020年）。'), g('A', 'Very high human development (HDI over 0.9).', '人类发展水平极高（人类发展指数逾0.9）。'))]
RT[TRNC] = [CC(g('C', 'Isolated economy living on Turkish aid.', '依赖土耳其援助之孤立经济。'), g('D', 'Defended by the Turkish army.', '由土耳其军队保卫。'), CU, TC,
               g('C', 'Elected institutions dependent on Ankara.', '依赖安卡拉之民选机构。'), g('B', 'Turkish Cypriot schools and services.', '土族塞人学校与公共服务。')),
            CC(g('C', 'Universities and construction; the lira crisis.', '大学与建筑业；里拉危机。'), g('D', 'Defended by the Turkish army.', '由土耳其军队保卫。'), CU, TC,
               g('C', 'Contested elections; budget from Ankara.', '竞争性选举；预算仰赖安卡拉。'), g('B', 'Services strained by rapid growth.', '人口快速增长使公共服务吃紧。'))]
RT[YAR] = [CC(g('D', 'Among the poorest states; war economy.', '最贫穷国家之一；战时经济。'), g('D', 'Survived only with Egyptian troops.', '仅靠埃及军队存续。'), CU,
              g('D', 'Few roads or schools; lacked standard technology.', '道路与学校极少；缺乏通行技术。'), g('D', 'Coups and civil war.', '政变与内战。'), g('D', 'Literacy under a tenth; high mortality.', '识字率不足一成；死亡率高。')),
           CC(g('D', 'Poor; remittances began.', '贫穷；侨汇兴起。'), g('C', 'Held Sanaa against the royalists in 1968.', '1968年守住萨那抵御保王派。'), CU,
              g('D', 'Few roads or schools; lacked standard technology.', '道路与学校极少；缺乏通行技术。'), g('C', 'A weak civilian council balanced the tribes.', '弱势之文职委员会平衡各部落。'), g('D', 'Literacy and health among the lowest.', '识字率与卫生居最低之列。')),
           CC(g('C', 'Remittance boom and local cooperatives.', '侨汇繁荣与地方合作社。'), g('C', 'Held its borders.', '守住边境。'), CU, TC,
              g('C', 'Military council; two presidents murdered.', '军事委员会；两任总统遇害。'), g('C', 'Schools and roads spread with cooperatives.', '学校与道路随合作社推广。')),
           CC(g('C', 'Remittances, then oil at Marib (1984).', '侨汇，继以马里卜石油（1984年）。'), g('C', 'Held off the South and the NDF rebels.', '抵挡南方与民族民主阵线叛军。'), CU, TC,
              g('C', 'Rule through army, tribe and kin.', '依军队、部落与亲族统治。'), g('C', 'Slow gains in schooling and health.', '教育与卫生缓慢改善。'))]
RT[PDRY] = [CC(g('D', 'Suez closed and British spending gone.', '苏伊士关闭，英国开支消失。'), g('C', 'Held its borders.', '守住边境。'), CU, TC,
               g('C', 'A new front government purging rivals.', '清洗对手之新阵线政府。'), g('C', 'Ordinary services in Aden only.', '仅亚丁有一般公共服务。')),
            CC(g('D', 'Nationalised and poor, on Soviet aid.', '国有化而贫穷，依赖苏联援助。'), g('C', 'Fought the North to a draw (1972).', '与北方战成平手（1972年）。'), CU, TC,
               g('B', 'A disciplined party-state administration.', '纪律严明之党国行政。'), g('B', 'Literacy drives, women\'s rights, free health care.', '扫盲运动、妇女权利、免费医疗。')),
            CC(g('D', 'Nationalised and poor, on Soviet aid.', '国有化而贫穷，依赖苏联援助。'), g('C', 'Invaded the North (1979) without lasting gains.', '入侵北方（1979年）而无持久所得。'), CU, TC,
               g('C', 'Party factions ended in civil war (1986).', '党内派系以内战告终（1986年）。'), g('B', 'Schools and clinics across the countryside.', '乡村普设学校与诊所。')),
            CC(g('D', 'Soviet aid fell away.', '苏联援助断绝。'), g('C', 'An army weakened by the purge of 1986.', '1986年清洗后削弱之军队。'), CU, TC,
               g('C', 'A shaken party leadership sought union.', '动摇之党领导层寻求统一。'), g('C', 'Services declined with the economy.', '公共服务随经济衰退。'))]
YD_ = g('D', 'One of the world\'s worst humanitarian crises.', '世界最严重之人道危机之一。')
RT[YEM] = [CC(g('D', 'Lost Gulf remittances after 1990.', '1990年后失去海湾侨汇。'), g('C', 'The northern army won the war of 1994.', '北方军队赢得1994年战争。'), CU, TC,
              g('C', 'Two armies and parties shared power.', '两支军队与两党分享权力。'), g('D', 'The poorest Arab state; high child mortality.', '最贫穷之阿拉伯国家；儿童死亡率高。')),
           CC(g('C', 'Oil exports and remittances.', '石油出口与侨汇。'), g('C', 'Fought the Houthis to a standstill.', '与胡塞武装战成僵局。'), CU, TC,
              g('C', 'Saleh\'s patronage of tribes and army.', '萨利赫对部落与军队之庇护。'), g('D', 'Widespread malnutrition and illiteracy.', '营养不良与文盲普遍。')),
           CC(g('D', 'Revolution and fuel shortages.', '革命与燃料短缺。'), g('D', 'Lost Sanaa to the Houthis.', '萨那失于胡塞。'), CU, TC,
              g('D', 'Transition collapsed in the Houthi takeover.', '过渡在胡塞夺权中崩溃。'), g('D', 'Hunger and displacement spread.', '饥饿与流离扩散。')),
           CC(g('D', 'War, blockade and a split central bank.', '战争、封锁与分裂之央行。'), g('D', 'Depended on the Saudi-led coalition.', '依赖沙特主导之联军。'), CU, TC,
              g('D', 'Rival governments and militias.', '对立政府与民兵。'), YD_),
           CC(g('D', 'No oil exports after Houthi strikes (2022).', '胡塞袭击后无石油出口（2022年）。'), g('D', 'Held the lines only under the truce.', '仅在停火下守住战线。'), CU, TC,
              g('D', 'A divided council and rival governments.', '分裂之委员会与对立政府。'), YD_),
           CC(g('D', 'War, a collapsing rial and no exports.', '战争、崩溃之里亚尔与零出口。'), g('D', 'Lost the Red Sea coast; Houthis near Aden.', '失红海沿岸；胡塞逼近亚丁。'), CU, TC,
              g('D', 'Southern rivals routed; the state fragmented.', '南方对手溃败；国家分裂。'), YD_)]
RT[BHR] = [CC(g('B', 'Offshore banking centre and aluminium smelting.', '离岸银行中心与炼铝业。'), g('D', 'Relied on Saudi and US protection.', '依赖沙特与美国保护。'), CU, TC,
              g('B', 'Ministries under a long-serving prime minister.', '长期在任首相下之各部。'), g('B', 'Free schools and health care.', '免费教育与医疗。')),
           CC(g('B', 'Finance and services; the Formula One circuit.', '金融与服务业；一级方程式赛道。'), g('D', 'Relied on Saudi and US protection.', '依赖沙特与美国保护。'), CU, TC,
              g('B', 'The constitution of 2002 and an elected chamber.', '2002年宪法与民选议院。'), g('B', 'Free schools and health care.', '免费教育与医疗。')),
           CC(g('B', 'Finance and diversification with Gulf aid.', '金融与多元化，得海湾援助。'), g('D', 'Saudi-led forces quelled the uprising (2011).', '沙特主导之部队平息起义（2011年）。'), CU, TC,
              g('B', 'Ministries under the 2002 constitution; opposition banned.', '2002年宪法下之各部；反对派被禁。'), g('B', 'High literacy and life expectancy.', '识字率与预期寿命高。'))]
RT[QAT] = [CC(g('B', 'Oil revenues and the North Field found.', '石油收入与北方气田之发现。'), g('D', 'A small force under British and then US cover.', '先后受英美庇护之小型军队。'), CU, TC,
              g('C', 'Personal rule of an emir who was his own prime minister.', '自兼首相之埃米尔个人统治。'), g('B', 'Oil-funded schools and health care.', '石油资助之教育与医疗。')),
           CC(g('A', 'Largest LNG exporter; highest income per head.', '最大液化天然气出口国；人均收入最高。'), g('D', 'Relied on the US base at Al Udeid.', '依赖乌代德美军基地。'),
              g('B', 'Al Jazeera (1996) reshaped Arab media.', '半岛电视台（1996年）重塑阿拉伯媒体。'), TC, g('B', 'Ministries and the constitution of 2004.', '各部与2004年宪法。'), g('B', 'Education City and free health care.', '教育城与免费医疗。')),
           CC(g('A', 'Largest LNG exporter; sovereign fund of world rank.', '最大液化天然气出口国；世界级主权基金。'), g('D', 'Withstood the blockade with US and Turkish troops.', '依美军与土军挺过封锁。'),
              g('B', 'Al Jazeera, museums and the World Cup of 2022.', '半岛电视台、博物馆与2022年世界杯。'), TC, g('B', 'Stable ministries; mediation diplomacy.', '稳定之各部；斡旋外交。'), g('B', 'High life expectancy; services for citizens.', '预期寿命高；公民享受公共服务。'))]
RT[UAE] = [CC(g('B', 'Oil wealth and Dubai\'s port at Jebel Ali.', '石油财富与迪拜杰贝阿里港。'), g('D', 'A small federal army under foreign protection.', '受外国保护之小型联邦军队。'), CU, TC,
              g('B', 'Federal ministries beside the emirates\' governments.', '联邦各部与各酋长国政府并存。'), g('B', 'Oil-funded schools and hospitals.', '石油资助之学校与医院。')),
           CC(g('A', 'A global hub of trade, aviation and finance.', '贸易、航空与金融之全球枢纽。'), g('B', 'Fought in Libya and Yemen with modern forces.', '以现代化部队参战利比亚与也门。'), CU,
              g('B', 'Barakah nuclear plant and the Mars probe (2020).', '巴拉卡核电站与火星探测器（2020年）。'), g('B', 'Effective federal administration under the rulers.', '统治者之下高效之联邦行政。'), g('B', 'High income services for citizens.', '公民享有高收入国家之服务。')),
           CC(g('A', 'A global hub of trade, aviation and finance.', '贸易、航空与金融之全球枢纽。'), g('B', 'Projected force in Yemen and Sudan.', '于也门与苏丹投射力量。'), CU,
              g('B', 'Space and artificial-intelligence programmes.', '航天与人工智能计划。'), g('B', 'Effective federal administration under the rulers.', '统治者之下高效之联邦行政。'), g('A', 'Human Development Index among the world\'s top twenty.', '人类发展指数居世界前二十。'))]
RSRC = {CYP: 'enwiki;' + CLIO, TRNC: 'enwiki;' + CYM, YAR: YSRC, PDRY: YSRC, YEM: 'enwiki;' + REUY, BHR: W, QAT: 'enwiki;' + QDLQ, UAE: W}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
