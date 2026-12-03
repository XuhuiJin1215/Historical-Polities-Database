"""S243 — S3-G10-B4: England 1066–1707, the Commonwealth, the United Kingdom, and Ireland from 1931 (standards v1.57). Re-phases the
Kingdom of England (P00487), the Commonwealth (P01429), the United Kingdom (P00859), the Irish Free State (P01085) and Ireland (P01107);
checks every legacy ruler row against the enwiki lists ("List of English monarchs", "List of prime ministers of the United Kingdom",
"List of presidents of Ireland", "Taoiseach", "Governor-General of the Irish Free State") and an independent list (Oxford Companion
list on encyclopedia.com, GOV.UK "Past Prime Ministers", gov.ie "Former Taoisigh", RTÉ Archives); records the Irish Republic of 1919–1922
(D1 a); dated attributes, per-phase measures, events, flags, administrations (W10), crosswalk and ratings.
PROPOSED 2026-11-20 (S243); APPLIED 2026-11-20 (Xuhui: D1 a, D2 a, D3 a, D4 a; standards v1.57, the I3 case note written for D1). Report notes/sessions/2026-11-20-S243-G10-B4.md. Template: changes/S242_G10_B3.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Irish Republic, 1919–1922 (S239 C102): 'a' recorded i3: the Dáil's government, courts and the IRA contested the island, but the
     British administration, courts and forces stayed in every county and no defined territory was held as the Republic's own |
     'b' a polity 1919–1922 (the S147 R3 a reading of the Kīngitanga: its own institutions in 21 counties where the Crown's law did not
     run), ended by the Anglo-Irish Treaty; the Provisional Government and the Free State of 1922–1931 stay a dominion (administration).
  D2 The UK phase containing the rubric anchor (P00859-04): 'a' 1815–1867 (Waterloo to the Second Reform Act; the anchor keeps its ID and
     grades S S S S S B) | 'b' 1815–1870 (closest to the anchor's years in the rubric, 1816–1870; the 1870 boundary marked by the
     Elementary Education Act).
  D3 English regents and rival monarchs (A.3, absolute monarchy): 'a' add the regents who governed (William Marshal 1216–1219, Somerset
     1547–1549, Northumberland 1550–1553), the rival claimants Matilda (1141) and Louis of France (1216–1217), and Philip as king jure
     uxoris (1554–1558); Lady Jane Grey (nine days) is not entered | 'b' the legacy monarchs only, with Philip.
  D4 Prevalence rows for the United Kingdom with its empire (§7.1 measures the controlled territory, colonies included): 'a' none recorded
     (status rows only; the empire's religious and ethnic make-up is noted) | 'b' Hindu plurality and Indian majority bands 1765–1947.

Run from the repo root:  python changes/S243_G10_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S243')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
ENG, CMW, UK, IFS, IRL = 'P00487', 'P01429', 'P00859', 'P01085', 'P01107'
WES, DAN, DEN, SCO = 'P00235', 'P01428', 'P00409', 'P00341'
TAG = ('S3-G10-B4 (S243): ', 'S3-G10-B4（S243）：')

# ------------------------------------------------------------------ sources
ENC, GPM, GIE, RTE, BURN, ONS, CSO, CAMP, BROAD = ('oxford_kings_queens', 'govuk_past_pms', 'govie_former_taoisigh', 'rte_presidents',
                                                    'govuk_burnham_2026', 'ons_mid2025', 'cso_apr2025', 'campbell_1290', 'broadberry_medieval_pop')
for args in [
        (ENC, 'Oxford Companion to British History, "Kings and Queens of England and Britain" (encyclopedia.com; read through a search extract, S243)',
         'https://www.encyclopedia.com/history/modern-europe/british-and-irish-history/rulers-england-and-great-britain', DATE,
         'Table of reigns from the West Saxon kings to the present, with Jane (Lady Jane Grey, 1553, nine days), the House of Stuart from 1603 and the Kings and Queens of Britain.'),
        (GPM, 'GOV.UK, "Past Prime Ministers" (History of the UK government; read through a search extract, S243)',
         'https://www.gov.uk/government/history/past-prime-ministers', DATE,
         'Every prime minister from Robert Walpole with the years of each premiership; Sir Keir Starmer 2024 to 2026.'),
        (GIE, 'gov.ie, Department of the Taoiseach, "Former Taoisigh" (read through a search extract, S243)', 'https://www.gov.ie/en/publication/9feb2a-former-taoisigh', DATE,
         'The heads of government from William T. Cosgrave; during the Irish Free State (6 December 1922 – 29 December 1937) the head of government was the President of the Executive Council.'),
        (RTE, 'RTÉ Archives, "Presidents of Ireland" (read through a search extract, S243)', 'https://www.rte.ie/archives/2018/0831/990568-presidents-of-ireland', DATE,
         'The presidents from Douglas Hyde (1938–1945) and Seán T. O\'Kelly (1945–1959) to Michael D. Higgins and Catherine Connolly (inaugurated 2025).'),
        (BURN, 'GOV.UK, "Andy Burnham\'s first speech as Prime Minister: 20 July 2026" (read through a search extract, S243)',
         'https://www.gov.uk/government/speeches/andy-burnhams-first-speech-as-prime-minister-20-july-2026', DATE,
         'Andy Burnham accepted the King\'s invitation to form a government on 20 July 2026, after Sir Keir Starmer\'s resignation the same day.'),
        (ONS, 'Office for National Statistics, "Population estimates for the UK, England, Wales, Scotland and Northern Ireland: mid-2025" (search extract, S243)',
         'https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/annualmidyearpopulationestimates/latest', DATE,
         'The UK population reached an estimated 69.5 million in mid-2025 (69.3 million in mid-2024).'),
        (CSO, 'Central Statistics Office, "Population and Migration Estimates, April 2025" (search extract, S243)',
         'https://www.cso.ie/en/releasesandpublications/ep/p-pme/populationandmigrationestimatesapril2025/keyfindings', DATE,
         'The usually resident population of Ireland was estimated at 5,458,600 in April 2025.'),
        (CAMP, 'B. M. S. Campbell, "Benchmarking medieval economic development: England, Wales, Scotland, and Ireland, circa 1290" (medievalists.net summary; search extract, S243)',
         'https://www.medievalists.net/2016/02/benchmarking-medieval-economic-development-england-wales-scotland-and-ireland-circa-1290/', DATE,
         'An English population of c. 4.0 million in 1290 is more consistent with the economies of Wales, Scotland and Ireland than 5.0–5.5 million; the lay subsidy of 1290 was extended to Wales and Ireland in 1291.'),
        (BROAD, 'S. Broadberry, B. M. S. Campbell and B. van Leeuwen, "English medieval population: reconciling time series and cross sectional evidence" (Warwick working paper; search extract, S243)',
         'https://warwick.ac.uk/fac/soc/economics/seminars/seminars/conferences/venice3/programme/english_medieval_population.pdf', DATE,
         'The medieval population is pinned to a revised benchmark for 1377 and constrained by those of 1086, 1522 and 1541; the peak before the Black Death ends up at less than 5 million.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    n = abs((int(e) if e != '' else 2026) - int(s))
    if n < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    gap = en.startswith(('After a gap', 'After a dependency gap'))
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=('' if gap else TAG[0]) + en,
               note_zh=('' if gap else TAG[1]) + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary
d.set_term('places', 'place.dublin', lat='53.35', lon='-6.26', wikidata='Q1761', source=W, reason='coordinates and QID from the English Wikipedia API (S243)')
d.add_term('religions', id='rel.anglicanism', en='Anglican Christianity', zh='基督教（圣公会）', parent='rel.protestantism', level='branch', wikidata='Q6423963',
           note_en='The Church of England and the churches in communion with it, established in England by the Act of Supremacy (1534)',
           note_zh='英格兰教会及与之共融之教会，依《至尊法案》（1534年）于英格兰确立为国教', source=W)
d.add_term('languages', id='lang.anglo_norman', en='Anglo-Norman', zh='盎格鲁-诺曼语', parent='lang.romance', level='language', iso639_3='xno', glottocode='angl1258',
           wikidata='Q35214', note_en='The French of medieval England, a language of the court, the law and Parliament until the 14th century',
           note_zh='中世纪英格兰之法语，至14世纪为宫廷、法律与议会之语言', source=W)
d.add_term('titles', id='title.lady_of_the_english', en='Lady of the English', zh='英格兰人的女主', gender='f',
           note_en='Domina Anglorum: the style of the Empress Matilda after her capture of Stephen (1141), before a coronation that never took place',
           note_zh='Domina Anglorum：玛蒂尔达皇后俘获斯蒂芬（1141年）后、未能加冕前之称号', source=W)
d.add_term('titles', id='title.lord_president_of_the_council', en='Lord President of the Council', zh='枢密院议长', gender='n',
           note_en='John Dudley, Duke of Northumberland, governed for Edward VI from this office (1550–1553)', note_zh='诺森伯兰公爵约翰·达德利以此职为爱德华六世执政（1550—1553年）', source=W)
d.set_term('titles', 'title.lord_protector', source=W, reason='also the office of a regent for a minor king in England (S243)',
           note_en='Head of state of the Commonwealth of England, Scotland and Ireland (1653–1659); earlier the office of the regent for a minor king (Edward Seymour, Duke of Somerset, 1547–1549)',
           note_zh='英格兰、苏格兰和爱尔兰共和国之国家元首（1653—1659年）；此前为幼君摄政者之职（萨默塞特公爵爱德华·西摩，1547—1549年）')
KING, QUEEN = 'title.king', 'title.queen'

# ------------------------------------------------------------------ 1. polity fields, names and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
d.set_polity(CMW, source=W, enwiki='Commonwealth of England', wikidata='Q330362')
d.set_polity(UK, source=W, enwiki='United Kingdom', wikidata='Q145')
d.set_polity(IFS, source=W, enwiki='Irish Free State', wikidata='Q31747')
d.set_polity(IRL, source=W, enwiki='Republic of Ireland', wikidata='Q27')
d.add_name(ENG, 'historiographic', 'Anglo-Norman realm', '盎格鲁-诺曼王国', start=1066, end=1154, source=W,
           note_en='England under the Norman kings, who were also dukes of Normandy (a personal union, recorded with the duchy in B7)', note_zh='诺曼诸王治下之英格兰，诸王兼诺曼底公爵（君合国，与该公国一并于B7记录）')
d.add_name(CMW, 'conventional', 'English Interregnum', '英格兰空位期', start=1649, end=1660, source=W,
           note_en='The years without a king between the execution of Charles I and the Restoration', note_zh='自查理一世被处决至王政复辟之无君时期')
d.add_name(UK, 'conventional', 'Great Britain', '大不列颠', start=1707, end=1801, source=W, note_en='Conventional name of the kingdom before the union with Ireland', note_zh='与爱尔兰合并前该王国之惯称')
d.add_name(UK, 'conventional', 'United Kingdom', '英国', start=1801, source=W, note_en='Short name; 联合王国 in formal Chinese', note_zh='简称；正式中文作联合王国')
d.add_name(IFS, 'conventional', 'Dominion of Ireland', '爱尔兰自治领', start=1931, end=1937, source=W,
           note_en='The Free State was a dominion of the British Commonwealth (S175 D5 c: the official name is the label)', note_zh='自由邦为英联邦自治领（S175 D5 c：以正式国名为标签）')
d.add_name(IRL, 'conventional', 'Éire', '爱尔兰（Éire）', start=1937, end=1949, source=W,
           note_en='The Irish name of the state, widely used in English before the Republic of Ireland Act', note_zh='该国之爱尔兰语国名，《爱尔兰共和国法》前于英语中广泛使用')

ST(ENG, 1, (
    'Kingdom of England from William of Normandy\'s conquest (Hastings, 14 October 1066; crowned 25 December), an external house (R2). The '
    'Angevin, Plantagenet, Lancastrian, Yorkist, Tudor and Stuart kings followed by inheritance or within the royal kin (§3.2; Henry IV '
    '1399, Edward IV 1461 and Henry VII 1485 are internal takeovers by branches of the house, phases); Wales annexed 1283; union of the '
    'crowns with Scotland from 1603 (U0008). The kings\' continental lands (Normandy to 1204, Anjou, Aquitaine and Gascony to 1453) are '
    'personal unions with those principalities (B7). Henry VI\'s French crown (Treaty of Troyes 1420, crowned in Paris 1431; Lancastrian '
    'rule in northern France to 1453) is a rival claim, not a personal union: the Valois kingdom kept its own king (S63). The Lordship '
    '(1171–1542) and the Kingdom of Ireland (1542–1800) were dependencies governed from England (administrations). Ends 1649: the '
    'execution of Charles I and the abolition of the monarchy by the Rump Parliament. Evidence tier A.'), (
    '英格兰王国，始于诺曼底的威廉征服（黑斯廷斯，1066年10月14日；12月25日加冕），外来王室（R2）。安茹、金雀花、兰开斯特、约克、都铎与斯图亚特诸王经继承或于王族内更替'
    '（§3.2；1399年亨利四世、1461年爱德华四世与1485年亨利七世为王族支系之内部夺位，作阶段处理）；1283年兼并威尔士；1603年起与苏格兰共戴一君（U0008）。'
    '诸王之大陆领地（诺曼底至1204年，安茹、阿基坦与加斯科涅至1453年）与各该公国为君合国（B7）。亨利六世之法兰西王冠（1420年特鲁瓦条约，1431年于巴黎加冕；'
    '兰开斯特王朝统治法国北部至1453年）为王位主张而非君合国：瓦卢瓦王国仍有本国国王（S63）。爱尔兰领地（1171—1542年）与爱尔兰王国（1542—1800年）为由英格兰治理之属地'
    '（非政权领土）。止于1649年：查理一世被处决，残缺议会废除君主制。证据等级A。'), W + ';' + ENC, cert='certain')
ST(ENG, 2, (
    'After a gap (1649–1660: the Commonwealth and Protectorate, P01429), Charles II, son of Charles I, was restored with the monarchy, the '
    'House of Lords and the Church of England, and his reign was dated from 1649 (§3.3: the same house and title, the prior order '
    'reinstated, 11 years). William III and Mary II were offered the crown by the Convention Parliament with the Declaration of Right '
    '(February 1689, §3.2), the start of the constitutional monarchy. Ends 1707: the Acts of Union created the Kingdom of Great Britain (P00859).'), (
    '经中断（1649—1660年：共和国与护国公时期，P01429）后，查理一世之子查理二世复辟，君主制、上议院与英格兰教会随之恢复，其在位追溯自1649年'
    '（§3.3：同一王室与称号，恢复原有秩序，相隔11年）。威廉三世与玛丽二世由非常议会连同《权利宣言》奉上王位（1689年2月，§3.2），君主立宪制自此始。'
    '1707年终：联合法令成立大不列颠王国（P00859）。'), W + ';' + ENC, cert='certain')
ST(CMW, 1, (
    'The Rump Parliament abolished the monarchy and the House of Lords (March 1649; Charles I executed 30 January) and declared England a '
    'Commonwealth (19 May 1649), governed by the Council of State; Ireland (1649–1653) and Scotland (1651–1652) were conquered and united with '
    'it (Tender of Union, 1652–1657). Oliver Cromwell dissolved the Rump (April 1653) and ruled as Lord Protector under the Instrument of '
    'Government (16 December 1653), followed by his son Richard (September 1658 – May 1659); the army restored the Rump (May 1659), and the '
    'Long Parliament, recalled by George Monck, invited Charles II back. Ends 1660: the Restoration (May 1660). A new state order (R1 '
    'v1.52 reading of rival governments: a republic with a new constitution and head-of-state office). Evidence tier A.'), (
    '残缺议会废除君主制与上议院（1649年3月；查理一世1月30日被处决），宣布英格兰为共和国（1649年5月19日），由国务会议执政；爱尔兰（1649—1653年）与苏格兰'
    '（1651—1652年）被征服并入（联合提议，1652—1657年）。奥利弗·克伦威尔解散残缺议会（1653年4月），依《政府约法》（1653年12月16日）任护国公，其子理查德继之'
    '（1658年9月—1659年5月）；军队恢复残缺议会（1659年5月），乔治·蒙克召回之长期议会迎查理二世归国。1660年终：王政复辟（1660年5月）。新国家秩序'
    '（R1，v1.52对立政府解读：有新宪法与国家元首职位之共和国）。证据等级A。'), W, cert='probable')
ST(UK, 1, (
    'The Acts of Union united the kingdoms of England and Scotland into the Kingdom of Great Britain with one Parliament (1 May 1707; a '
    'formal union, R1). From 1714 its Hanoverian kings were also electors of Brunswick-Lüneburg (U0031). The Acts of Union 1800 added the '
    'Kingdom of Ireland, which was not a polity of its own (its executive was appointed from London), and renamed the state the United '
    'Kingdom of Great Britain and Ireland (1 January 1801); the Irish members joined the Parliament at Westminster: growth and renaming of the '
    'same state (§3.2, v1.7, v1.19). The Irish Free State left as a dominion under the Anglo-Irish Treaty (6 December 1922), a territorial '
    'loss; the name became United Kingdom of Great Britain and Northern Ireland (Royal and Parliamentary Titles Act 1927). Its colonies, '
    'protectorates, mandates and the dominions before the Statute of Westminster are counted to it (§7b D2) and listed in administrations.csv. '
    'Evidence tier A.'), (
    '联合法令将英格兰与苏格兰两王国合为大不列颠王国，设单一议会（1707年5月1日；正式联合，R1）。1714年起其汉诺威王朝国王兼任不伦瑞克-吕讷堡选帝侯（U0031）。'
    '1800年联合法令并入并非独立政体（其行政由伦敦任命）之爱尔兰王国，国名改为大不列颠及爱尔兰联合王国（1801年1月1日），爱尔兰议员进入威斯敏斯特议会：'
    '同一国家之扩张与更名（§3.2，v1.7，v1.19）。依英爱条约爱尔兰自由邦以自治领身份脱离（1922年12月6日），为领土损失；国名改为大不列颠及北爱尔兰联合王国'
    '（1927年王室及议会称号法）。其殖民地、保护国、委任统治地及《威斯敏斯特法》生效前之自治领计入本国（§7b D2），列于administrations.csv。证据等级A。'), W + ';' + ENC, cert='certain', ep='')
ST(IFS, 1, (
    'Irish Free State from the Statute of Westminster (in force 11 December 1931) (I2 v1.22 T1, S62). Nominal start: 1922 (dominion under '
    'the Anglo-Irish Treaty, constitution of 6 December 1922; the Provisional Government of January–December 1922 prepared it; both are '
    'recorded as an administration of the United Kingdom). Before 1931 it already had its own army, revenue and diplomatic service (League of '
    'Nations 1923, legation in Washington 1924), but the legal date is used for all dominions (S62). The Constitution (Removal of Oath) Act '
    '(1933) and the Constitution (Amendment No. 27) Act (December 1936) removed the oath and the king from the internal constitution; the '
    'External Relations Act (1936) kept him for diplomacy (U0039). Ends 1937: replaced by the Constitution of Ireland (29 December 1937), '
    'which renamed the state and created an elected presidency (v1.19 (c)). Evidence tier A.'), (
    '爱尔兰自由邦，自《威斯敏斯特法》生效（1931年12月11日）起（I2 v1.22 T1，S62）。名义起始：1922年（依英爱条约为自治领，1922年12月6日宪法；1922年1—12月临时政府'
    '为其筹备；二者均记为联合王国之非政权领土）。1931年前已有本国军队、财政与外交机构（1923年加入国际联盟，1924年驻华盛顿使馆），但各自治领一律采用法定日期（S62）。'
    '1933年《宪法（废除誓言）法》与1936年12月《宪法（第27号修正）法》将誓言与国王自国内宪法删除；1936年《对外关系法》仍保留国王之外交职能（U0039）。'
    '1937年终：爱尔兰宪法（1937年12月29日）取而代之，更改国名并设民选总统（v1.19 (c)）。证据等级A。'), W + ';' + GIE, cert='certain')
ST(IRL, 1, (
    'Ireland (Éire), from the Constitution of 29 December 1937, with an elected president as head of state (Douglas Hyde from June 1938; the '
    'Presidential Commission acted before). Until 1949 the king still acted for the state in external relations (External Relations Act '
    '1936, U0039); the Republic of Ireland Act (in force 18 April 1949) ended this and the state left the Commonwealth. Since 1949 "Republic '
    'of Ireland" is the description of the state; its constitutional name is Ireland. Member of the European Communities from 1 January '
    '1973. Evidence tier A.'), (
    '爱尔兰（Éire），始于1937年12月29日宪法，以民选总统为国家元首（1938年6月起为道格拉斯·海德；此前由总统委员会代行）。至1949年英王仍代表该国处理对外事务'
    '（1936年《对外关系法》，U0039）；《爱尔兰共和国法》（1949年4月18日生效）终止此安排，该国退出英联邦。1949年起“爱尔兰共和国”为国家之法定描述，宪法国名为爱尔兰。'
    '1973年1月1日起为欧洲共同体成员。证据等级A。'), W + ';' + RTE, cert='certain', ep='')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(ENG, [P(1066, 1154, 'Norman kings', '诺曼诸王',
           'From the Norman Conquest (1066): castles and the replacement of the English nobility, Domesday Book (1086), the Exchequer under Henry I, the Anarchy of Stephen and Matilda (1138–1153), until Stephen\'s death (1154).',
           '自诺曼征服（1066年）起：筑城与取代英格兰贵族，《末日审判书》（1086年），亨利一世之财政署，斯蒂芬与玛蒂尔达之无政府时期（1138—1153年），至斯蒂芬卒（1154年）止。'),
         P(1154, 1216, 'Angevin kings', '安茹诸王',
           'From the accession of Henry II (1154): the common-law courts and assizes, the invasion of Ireland (1169–1171), Richard I\'s crusade, the loss of Normandy (1204) and Magna Carta (1215), until John\'s death (1216).',
           '自亨利二世即位（1154年）起：普通法法庭与巡回审判，入侵爱尔兰（1169—1171年），理查一世之十字军，失诺曼底（1204年）与《大宪章》（1215年），至约翰卒（1216年）止。'),
         P(1216, 1307, 'Henry III and Edward I', '亨利三世与爱德华一世',
           'From the accession of Henry III (1216): the regency, the barons\' wars and the first parliaments (1265, 1295), Edward I\'s statutes and conquest of Wales (1282–1283) and war in Scotland, until his death (1307).',
           '自亨利三世即位（1216年）起：摄政，男爵战争与最早之议会（1265、1295年），爱德华一世之立法、征服威尔士（1282—1283年）与苏格兰之战，至其卒（1307年）止。'),
         P(1307, 1399, 'Edward II to Richard II', '自爱德华二世至理查二世',
           'From the accession of Edward II (1307): Bannockburn, the Hundred Years\' War from 1337 (Crécy, Poitiers), the Black Death (1348) and the Peasants\' Revolt (1381), until Richard II\'s deposition (1399).',
           '自爱德华二世即位（1307年）起：班诺克本之役，1337年起之百年战争（克雷西、普瓦捷），黑死病（1348年）与农民起义（1381年），至理查二世被废（1399年）止。'),
         P(1399, 1485, 'Lancaster and York', '兰开斯特与约克',
           'From Henry IV\'s seizure of the throne (1399): Agincourt and the conquest of Normandy, the loss of France (1453), the Wars of the Roses, until Bosworth (1485).',
           '自亨利四世夺位（1399年）起：阿金库尔之役与征服诺曼底，失法国（1453年），玫瑰战争，至博斯沃思之役（1485年）止。'),
         P(1485, 1603, 'Tudor England', '都铎英格兰',
           'From Henry VII\'s victory at Bosworth (1485): the break with Rome (1534), the dissolution of the monasteries, the Elizabethan settlement and the defeat of the Armada (1588), until Elizabeth I\'s death (1603).',
           '自亨利七世于博斯沃思获胜（1485年）起：与罗马决裂（1534年），解散修道院，伊丽莎白宗教和解与击败无敌舰队（1588年），至伊丽莎白一世卒（1603年）止。'),
         P(1603, 1649, 'Early Stuarts', '斯图亚特王朝前期',
           'From the accession of James I (1603): the union of the crowns, the first colonies in America, the Personal Rule and the civil wars (1642–1651), until the execution of Charles I (1649).',
           '自詹姆斯一世即位（1603年）起：王冠联合，美洲最早之殖民地，个人统治与内战（1642—1651年），至查理一世被处决（1649年）止。'),
         P(1660, 1689, 'Restoration', '王政复辟',
           'From the Restoration of Charles II (1660): the Clarendon Code, the Anglo-Dutch wars, the Royal Society, the Exclusion Crisis and James II\'s flight (1688), until the Declaration of Right (1689).',
           '自查理二世复辟（1660年）起：克拉伦登法典，英荷战争，皇家学会，排斥危机与詹姆斯二世出逃（1688年），至《权利宣言》（1689年）止。'),
         P(1689, 1707, 'From the Glorious Revolution', '自光荣革命起',
           'From the accession of William III and Mary II (1689): the Bill of Rights, the Nine Years\' War, the Bank of England (1694), the War of the Spanish Succession, until the Acts of Union (1707).',
           '自威廉三世与玛丽二世即位（1689年）起：《权利法案》，九年战争，英格兰银行（1694年），西班牙王位继承战争，至联合法令（1707年）止。')], W)
rp(CMW, [P(1649, 1653, 'Commonwealth under the Rump Parliament', '残缺议会治下之共和国',
           'From the abolition of the monarchy (1649): government by the Rump and the Council of State, the conquest of Ireland and Scotland, the Navigation Act (1651) and the First Anglo-Dutch War, until Cromwell dissolved the Rump (1653).',
           '自废除君主制（1649年）起：残缺议会与国务会议执政，征服爱尔兰与苏格兰，《航海法》（1651年）与第一次英荷战争，至克伦威尔解散残缺议会（1653年）止。'),
         P(1653, 1659, 'Protectorate', '护国公体制',
           'From the Instrument of Government (1653): Oliver Cromwell as Lord Protector, the rule of the Major-Generals (1655–1657), the Western Design and Jamaica (1655), Richard Cromwell\'s protectorate, until its fall (1659).',
           '自《政府约法》（1653年）起：奥利弗·克伦威尔任护国公，少将军政（1655—1657年），西方计划与牙买加（1655年），理查德·克伦威尔之护国公任期，至其垮台（1659年）止。'),
         P(1659, 1660, 'Restored Commonwealth', '恢复之共和国',
           'From the fall of the Protectorate (1659): the restored Rump, the army\'s Committee of Safety, and Monck\'s march from Scotland, until the Restoration (1660); mandatory boundary (change of government type).',
           '自护国公体制垮台（1659年）起：恢复之残缺议会，军队之安全委员会，蒙克自苏格兰进军，至王政复辟（1660年）止；强制边界（政体变更）。')], W)
rp(UK, [P(1707, 1763, 'Union to the Treaty of Paris', '自联合至《巴黎条约》',
          'From the Acts of Union (1707): the Hanoverian succession (1714), Walpole\'s ministry and the cabinet, the Jacobite risings, Plassey (1757) and the Seven Years\' War, until the Treaty of Paris (1763).',
          '自联合法令（1707年）起：汉诺威王朝继承（1714年），沃波尔内阁与内阁制，詹姆斯党起事，普拉西之役（1757年）与七年战争，至《巴黎条约》（1763年）止。'),
        P(1763, 1801, 'From the Treaty of Paris', '自《巴黎条约》起',
          'From the Treaty of Paris (1763): the Company\'s rule in Bengal, the American Revolution and the loss of the thirteen colonies (1783), Pitt\'s ministry and the war with revolutionary France, until the union with Ireland (1801).',
          '自《巴黎条约》（1763年）起：东印度公司统治孟加拉，美国革命与失去十三殖民地（1783年），皮特内阁与对革命法国之战，至与爱尔兰合并（1801年）止。'),
        P(1801, 1815, 'Union with Ireland and the Napoleonic Wars', '与爱尔兰合并及拿破仑战争',
          'From the Acts of Union 1800 (in force 1801): the wars against Napoleon, Trafalgar (1805), the Peninsular War and the conquests in India, until Waterloo (1815).',
          '自1800年联合法令（1801年生效）起：对拿破仑之战，特拉法尔加之役（1805年），半岛战争与在印度之征服，至滑铁卢之役（1815年）止。'),
        P(1815, 1867, 'Waterloo to the Second Reform Act', '自滑铁卢至第二次改革法',
          'From Waterloo and the Congress of Vienna (1815): the Reform Act (1832), the abolition of slavery (1833), railways, the repeal of the Corn Laws (1846), the Irish famine, the Crown\'s rule of India (1858), until the Second Reform Act (1867).',
          '自滑铁卢之役与维也纳会议（1815年）起：改革法（1832年），废除奴隶制（1833年），铁路，废除谷物法（1846年），爱尔兰大饥荒，王室直接统治印度（1858年），至第二次改革法（1867年）止。'),
        P(1867, 1914, 'Late Victorian and Edwardian Britain', '维多利亚晚期与爱德华时代之英国',
          'From the Second Reform Act (1867): the Education Act (1870), the scramble for Africa, the Boer War, the Liberal reforms and the Parliament Act (1911), until the First World War (1914).',
          '自第二次改革法（1867年）起：教育法（1870年），瓜分非洲，布尔战争，自由党改革与议会法（1911年），至第一次世界大战（1914年）止。'),
        P(1914, 1922, 'First World War and Irish independence', '第一次世界大战与爱尔兰独立',
          'From the declaration of war (1914): the First World War, the Easter Rising (1916), universal male and partial female suffrage (1918), the mandates and the Irish War of Independence, until the Irish Free State left (1922).',
          '自宣战（1914年）起：第一次世界大战，复活节起义（1916年），男子普选与部分妇女选举权（1918年），委任统治与爱尔兰独立战争，至爱尔兰自由邦脱离（1922年）止。'),
        P(1922, 1945, 'Interwar years and the Second World War', '两次大战之间与第二次世界大战',
          'From the separation of the Irish Free State (1922): the General Strike, the Statute of Westminster (1931), the Depression, appeasement and the Second World War, until the German surrender (1945).',
          '自爱尔兰自由邦分离（1922年）起：大罢工，《威斯敏斯特法》（1931年），大萧条，绥靖政策与第二次世界大战，至德国投降（1945年）止。'),
        P(1945, 1973, 'Post-war Britain and decolonisation', '战后英国与非殖民化',
          'From the end of the war in Europe (1945): the Attlee government and the National Health Service (1948), Indian independence (1947), Suez (1956) and the end of most of the empire, until accession to the European Communities (1973).',
          '自欧洲战事结束（1945年）起：艾德礼政府与国民保健署（1948年），印度独立（1947年），苏伊士运河危机（1956年）与帝国大部终结，至加入欧洲共同体（1973年）止。'),
        P(1973, 2020, 'In the European Communities and Union', '欧洲共同体与欧洲联盟成员时期',
          'From accession to the European Communities (1973): the Falklands War (1982), privatisation, the return of Hong Kong (1997), devolution (1999), the referendum of 2016, until withdrawal from the European Union (2020).',
          '自加入欧洲共同体（1973年）起：福克兰群岛战争（1982年），私有化，交还香港（1997年），权力下放（1999年），2016年公投，至退出欧洲联盟（2020年）止。'),
        P(2020, '', 'After leaving the European Union', '退出欧洲联盟后',
          'From withdrawal from the European Union (31 January 2020): the COVID-19 pandemic, the accession of Charles III (2022) and seven prime ministers since 2016, to the present.',
          '自退出欧洲联盟（2020年1月31日）起：新冠疫情，查尔斯三世即位（2022年）与2016年以来之七位首相，至今。')], W)
rp(IFS, [P(1931, 1937, 'Free State after the Statute of Westminster', '《威斯敏斯特法》后之自由邦',
           'From the Statute of Westminster (1931): de Valera\'s government (1932), the removal of the oath (1933) and of the Crown from the constitution (1936), the Economic War with Britain, until the Constitution of Ireland (1937).',
           '自《威斯敏斯特法》（1931年）起：德·瓦勒拉政府（1932年），废除效忠誓言（1933年）并将王室自宪法删除（1936年），与英国之经济战，至爱尔兰宪法（1937年）止。')], W)
rp(IRL, [P(1937, 1949, 'Éire under the 1937 constitution', '1937年宪法下之爱尔兰',
           'From the Constitution of Ireland (1937): the first president (1938), the return of the Treaty ports (1938) and neutrality in the Emergency (1939–1945), until the Republic of Ireland Act (1949).',
           '自爱尔兰宪法（1937年）起：首任总统（1938年），收回条约港口（1938年）与“紧急状态”期间之中立（1939—1945年），至《爱尔兰共和国法》（1949年）止。'),
         P(1949, 1973, 'Republic outside the Commonwealth', '英联邦外之共和国',
           'From the Republic of Ireland Act (1949): membership of the United Nations (1955), the Programme for Economic Expansion (1958) and free secondary education (1967), until accession to the European Communities (1973).',
           '自《爱尔兰共和国法》（1949年）起：加入联合国（1955年），经济扩张计划（1958年）与免费中等教育（1967年），至加入欧洲共同体（1973年）止。'),
         P(1973, '', 'In the European Communities and Union', '欧洲共同体与欧洲联盟成员时期',
           'From accession to the European Communities (1973): the Good Friday Agreement (1998), the euro (1999), the boom of the 1990s and the crisis of 2008–2013, to the present.',
           '自加入欧洲共同体（1973年）起：《贝尔法斯特协议》（1998年），欧元（1999年），1990年代之繁荣与2008—2013年危机，至今。')], W)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked against the enwiki lists and an independent list)
ALL = [ENG, CMW, UK, IFS, IRL]
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='certain', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else ''
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, HOS, HOG, GG, REG, RIV, EFF = 'monarch', 'head_of_state', 'head_of_government', 'governor_general', 'regent', 'rival_claimant', 'effective_ruler'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C = 'certain'

LENG = ('enwiki "List of English monarchs"', '英文维基“英格兰君主列表”')
RUN(ENG, [
    ('R008097', None, None, 1066, 1087, KING, MON, C, '25 December 1066 – 9 September 1087', '1066年12月25日—1087年9月9日', 'William I', '威廉一世'),
    ('R008098', None, None, 1087, 1100, KING, MON, C, '26 September 1087 – 2 August 1100', '1087年9月26日—1100年8月2日', 'William Rufus', '红脸威廉'),
    ('R008099', None, None, 1100, 1135, KING, MON, C, '5 August 1100 – 1 December 1135', '1100年8月5日—1135年12月1日', 'Henry Beauclerc', '儒雅者亨利'),
    ('R008100', None, None, 1135, 1154, KING, MON, C, '22 December 1135 – 25 October 1154; captured at Lincoln and held by Matilda\'s party from February to November 1141', '1135年12月22日—1154年10月25日；1141年2月至11月于林肯被俘，为玛蒂尔达一派所囚', 'Stephen of Blois', '布卢瓦的斯蒂芬'),
    (None, 'Matilda', '玛蒂尔达', 1141, 1141, 'title.lady_of_the_english', RIV, C, '7 April – 1 November 1141: Lady of the English after Stephen\'s capture; never crowned (expelled from London in June)', '1141年4月7日—11月1日：斯蒂芬被俘后称英格兰人的女主；未加冕（6月被逐出伦敦）', 'Empress Matilda', '玛蒂尔达皇后'),
    ('R008101', None, None, 1154, 1189, KING, MON, C, '19 December 1154 – 6 July 1189; his son Henry the Young King was crowned co-king (1170) but never ruled', '1154年12月19日—1189年7月6日；其子幼王亨利1170年加冕为共治国王，但未曾执政', 'Henry Curtmantle', '短斗篷亨利'),
    ('R008102', None, None, 1189, 1199, KING, MON, C, '3 September 1189 – 6 April 1199', '1189年9月3日—1199年4月6日', 'Richard the Lionheart', '狮心王理查'),
    ('R008103', None, None, 1199, 1216, KING, MON, C, '27 May 1199 – 19 October 1216', '1199年5月27日—1216年10月19日', 'John Lackland', '无地王约翰'),
    (None, 'Louis', '路易', 1216, 1217, KING, RIV, C, '2 June 1216 – 20 September 1217: proclaimed king in London by the rebel barons; renounced his claim at the Treaty of Lambeth; later Louis VIII of France', '1216年6月2日—1217年9月20日：叛乱男爵于伦敦拥立为王；依兰贝斯条约放弃王位主张；后为法国国王路易八世', 'Louis VIII of France', '法国路易八世'),
    ('R008104', None, None, 1216, 1272, KING, MON, C, '28 October 1216 – 16 November 1272', '1216年10月28日—1272年11月16日', 'Henry of Winchester', '温切斯特的亨利'),
    (None, 'William Marshal', '威廉·马歇尔', 1216, 1219, 'title.regent', REG, C, 'rector regis et regni for the boy Henry III from November 1216 to his death (14 May 1219); won at Lincoln (1217) and reissued Magna Carta', '1216年11月起为幼主亨利三世之“国王与王国之摄政”，至其卒（1219年5月14日）；胜于林肯（1217年），重颁《大宪章》', 'Earl of Pembroke', '彭布罗克伯爵'),
    ('R008105', None, None, 1272, 1307, KING, MON, C, '20 November 1272 – 7 July 1307', '1272年11月20日—1307年7月7日', 'Edward Longshanks', '长腿爱德华'),
    ('R008106', None, None, 1307, 1327, KING, MON, C, '8 July 1307 – 20 January 1327 (deposed)', '1307年7月8日—1327年1月20日（被废）', 'Edward of Caernarfon', '卡那封的爱德华'),
    ('R008107', None, None, 1327, 1377, KING, MON, C, '25 January 1327 – 21 June 1377; Isabella and Roger Mortimer governed until his coup of October 1330', '1327年1月25日—1377年6月21日；至1330年10月其政变前由伊莎贝拉与罗杰·莫蒂默执政', 'Edward of Windsor', '温莎的爱德华'),
    ('R008108', None, None, 1377, 1399, KING, MON, C, '22 June 1377 – 29 September 1399 (deposed)', '1377年6月22日—1399年9月29日（被废）', 'Richard of Bordeaux', '波尔多的理查'),
    ('R008109', None, None, 1399, 1413, KING, MON, C, '30 September 1399 – 20 March 1413; seized the throne (House of Lancaster)', '1399年9月30日—1413年3月20日；夺位（兰开斯特家族）', 'Henry of Bolingbroke', '博林布罗克的亨利'),
    ('R008110', None, None, 1413, 1422, KING, MON, C, '21 March 1413 – 31 August 1422', '1413年3月21日—1422年8月31日', 'Henry of Monmouth', '蒙茅斯的亨利'),
    ('R008111', None, None, 1422, 1461, KING, MON, C, 'first reign, 1 September 1422 – 4 March 1461; crowned king of France in Paris (1431), a rival claim (S63)', '第一次在位，1422年9月1日—1461年3月4日；1431年于巴黎加冕为法国国王，属王位主张（S63）'),
    ('R008112', None, None, 1461, 1470, KING, MON, C, 'first reign, 4 March 1461 – 3 October 1470 (House of York)', '第一次在位，1461年3月4日—1470年10月3日（约克家族）'),
    ('R008113', None, None, 1470, 1471, KING, MON, C, 'second reign (the Readeption), 3 October 1470 – 11 April 1471', '第二次在位（复辟），1470年10月3日—1471年4月11日'),
    ('R008114', None, None, 1471, 1483, KING, MON, C, 'second reign, 11 April 1471 – 9 April 1483', '第二次在位，1471年4月11日—1483年4月9日'),
    ('R008115', None, None, 1483, 1483, KING, MON, C, '9 April – 25 June 1483; deposed by his uncle, Richard III', '1483年4月9日—6月25日；为其叔理查三世所废'),
    ('R008116', None, None, 1483, 1485, KING, MON, C, '26 June 1483 – 22 August 1485; killed at Bosworth', '1483年6月26日—1485年8月22日；战死于博斯沃思'),
    ('R008117', None, None, 1485, 1509, KING, MON, C, '22 August 1485 – 21 April 1509 (House of Tudor)', '1485年8月22日—1509年4月21日（都铎家族）'),
    ('R008118', None, None, 1509, 1547, KING, MON, C, '22 April 1509 – 28 January 1547', '1509年4月22日—1547年1月28日'),
    ('R008119', None, None, 1547, 1553, KING, MON, C, '28 January 1547 – 6 July 1553', '1547年1月28日—1553年7月6日'),
    (None, 'Edward Seymour', '爱德华·西摩', 1547, 1549, 'title.lord_protector', REG, C, 'Lord Protector of the Realm for Edward VI from 31 January 1547 until his fall (October 1549)', '1547年1月31日起为爱德华六世之护国公，至其失势（1549年10月）', 'Duke of Somerset', '萨默塞特公爵'),
    (None, 'John Dudley', '约翰·达德利', 1550, 1553, 'title.lord_president_of_the_council', EFF, C, 'governed for Edward VI as Lord President of the Council from February 1550 until the failure of Lady Jane Grey\'s accession (July 1553)', '1550年2月起以枢密院议长为爱德华六世执政，至简·格雷继位失败（1553年7月）', 'Duke of Northumberland', '诺森伯兰公爵'),
    ('R008120', None, None, 1553, 1558, QUEEN, MON, C, '19 July 1553 – 17 November 1558; Lady Jane Grey, proclaimed 10 July 1553, reigned nine days and is not entered (A.3, under one month)', '1553年7月19日—1558年11月17日；简·格雷1553年7月10日被宣布为女王，在位九日，未录入（A.3，不足一个月）'),
    (None, 'Philip', '腓力', 1554, 1558, KING, MON, C, '25 July 1554 – 17 November 1558, king jure uxoris with Mary I under the marriage treaty and Queen Mary\'s Marriage Act (1554); later Philip II of Spain (U0040)', '1554年7月25日—1558年11月17日，依婚约与《玛丽女王婚姻法》（1554年）凭妻权与玛丽一世共为国王；后为西班牙国王腓力二世（U0040）', 'Philip II of Spain', '西班牙腓力二世'),
    ('R008121', None, None, 1558, 1603, QUEEN, MON, C, '17 November 1558 – 24 March 1603', '1558年11月17日—1603年3月24日'),
    ('R008122', None, None, 1603, 1625, KING, MON, C, '24 March 1603 – 27 March 1625; James VI of Scotland (U0008)', '1603年3月24日—1625年3月27日；苏格兰国王詹姆斯六世（U0008）', 'James VI', '詹姆斯六世'),
    ('R008123', None, None, 1625, 1649, KING, MON, C, '27 March 1625 – 30 January 1649 (executed)', '1625年3月27日—1649年1月30日（被处决）'),
    ('R008124', None, None, 1660, 1685, KING, MON, C, '29 May 1660 – 6 February 1685; his reign was dated from 30 January 1649', '1660年5月29日—1685年2月6日；其在位追溯自1649年1月30日'),
    ('R008125', None, None, 1685, 1688, KING, MON, C, '6 February 1685 – 23 December 1688 (fled to France; held by Parliament to have abdicated)', '1685年2月6日—1688年12月23日（出逃法国；议会认定其已退位）', 'James VII', '詹姆斯七世'),
    ('R008126', None, None, 1689, 1694, QUEEN, MON, C, '13 February 1689 – 28 December 1694, joint monarch with William III', '1689年2月13日—1694年12月28日，与威廉三世共治'),
    ('R008127', None, None, 1689, 1702, KING, MON, C, '13 February 1689 – 8 March 1702; also stadtholder in the Dutch Republic (not a monarch there; no union recorded)', '1689年2月13日—1702年3月8日；兼荷兰共和国执政（在该国非君主；不记君合国）', 'William of Orange', '奥兰治的威廉'),
    ('R008128', None, None, 1702, 1707, QUEEN, MON, C, '8 March 1702 – 1 May 1707; then queen of Great Britain (P00859)', '1702年3月8日—1707年5月1日；其后为大不列颠女王（P00859）'),
], W + ';' + ENC, LENG)

LCMW = ('enwiki "List of English monarchs" (the Commonwealth)', '英文维基“英格兰君主列表”（共和国）')
RUN(CMW, [
    ('R023960', None, None, 1653, 1658, 'title.lord_protector', HOS, C, '16 December 1653 – 3 September 1658; Lord General from 1650; the Council of State governed collectively 1649–1653 (no head of state entered)', '1653年12月16日—1658年9月3日；1650年起为总司令；1649—1653年由国务会议集体执政（未录入国家元首）'),
    ('R023961', None, None, 1658, 1659, 'title.lord_protector', HOS, C, '3 September 1658 – 7 May 1659; the restored Rump, the Committee of Safety and George Monck governed to May 1660 (no single head entered)', '1658年9月3日—1659年5月7日；其后至1660年5月由恢复之残缺议会、安全委员会与乔治·蒙克执政（未录入单一元首）'),
], W, LCMW)

LGB = ('enwiki "List of British monarchs"', '英文维基“英国君主列表”')
RUN(UK, [
    ('R016158', None, None, 1707, 1714, QUEEN, MON, C, '1 May 1707 – 1 August 1714', '1707年5月1日—1714年8月1日'),
    ('R016159', None, None, 1714, 1727, KING, MON, C, '1 August 1714 – 11 June 1727 (House of Hanover; U0031)', '1714年8月1日—1727年6月11日（汉诺威王朝；U0031）'),
    ('R016161', None, None, 1727, 1760, KING, MON, C, '11 June 1727 – 25 October 1760', '1727年6月11日—1760年10月25日'),
    ('R016167', None, None, 1760, 1820, KING, MON, C, '25 October 1760 – 29 January 1820; his son George governed as Prince Regent from 1811', '1760年10月25日—1820年1月29日；1811年起其子乔治以摄政王身份执政'),
    ('R016723', None, None, 1820, 1830, KING, MON, C, '29 January 1820 – 26 June 1830', '1820年1月29日—1830年6月26日'),
    ('R016728', None, None, 1830, 1837, KING, MON, C, '26 June 1830 – 20 June 1837', '1830年6月26日—1837年6月20日'),
    ('R016732', None, None, 1837, 1901, QUEEN, MON, C, '20 June 1837 – 22 January 1901; Empress of India from 1876', '1837年6月20日—1901年1月22日；1876年起兼印度女皇'),
    ('R016752', None, None, 1901, 1910, KING, MON, C, '22 January 1901 – 6 May 1910 (House of Saxe-Coburg and Gotha)', '1901年1月22日—1910年5月6日（萨克森-科堡-哥达王朝）'),
    ('R016756', None, None, 1910, 1936, KING, MON, C, '6 May 1910 – 20 January 1936; the royal house renamed Windsor (1917)', '1910年5月6日—1936年1月20日；王室改称温莎（1917年）'),
    ('R020107', None, None, 1936, 1936, KING, MON, C, '20 January – 11 December 1936 (abdicated)', '1936年1月20日—12月11日（退位）'),
    ('R020108', None, None, 1936, 1952, KING, MON, C, '11 December 1936 – 6 February 1952', '1936年12月11日—1952年2月6日'),
    ('R020113', None, None, 1952, 2022, QUEEN, MON, C, '6 February 1952 – 8 September 2022', '1952年2月6日—2022年9月8日'),
    ('R020130', None, None, 2022, '', KING, MON, C, 'from 8 September 2022', '2022年9月8日起'),
], W + ';' + ENC, LGB)

LPM = ('enwiki "List of prime ministers of the United Kingdom"', '英文维基“英国首相列表”')
PM = 'title.prime_minister_shouxiang'
RUN(UK, [
    ('R016160', None, None, 1721, 1742, PM, HOG, C, 'conventionally the first prime minister (First Lord of the Treasury 1721–1742)', '惯称首任首相（1721—1742年任首席财政大臣）'),
    ('R016162', None, None, 1742, 1743, PM, HOG, C, '', '', 'Earl of Wilmington', '威尔明顿伯爵'),
    ('R016163', None, None, 1743, 1754, PM, HOG, C, '', ''),
    ('R016164', None, None, 1754, 1756, PM, HOG, C, 'first ministry', '第一次组阁', 'Duke of Newcastle', '纽卡斯尔公爵'),
    ('R016165', None, None, 1756, 1757, PM, HOG, C, '', '', 'Duke of Devonshire', '德文郡公爵'),
    ('R016166', None, None, 1757, 1762, PM, HOG, C, 'second ministry (with Pitt the Elder)', '第二次组阁（与老皮特共事）', 'Duke of Newcastle', '纽卡斯尔公爵'),
    ('R016168', None, None, 1762, 1763, PM, HOG, C, '', '', 'Earl of Bute', '比特伯爵'),
    ('R016169', None, None, 1763, 1765, PM, HOG, C, '', ''),
    ('R016170', None, None, 1765, 1766, PM, HOG, C, 'first ministry', '第一次组阁', 'Marquess of Rockingham', '罗金汉侯爵'),
    ('R016171', None, None, 1766, 1768, PM, HOG, C, '', '', 'Earl of Chatham', '查塔姆伯爵'),
    ('R016172', 'Augustus FitzRoy', None, 1768, 1770, PM, HOG, C, '', '', 'Duke of Grafton', '格拉夫顿公爵'),
    ('R016173', None, None, 1770, 1782, PM, HOG, C, '', '', 'Lord North', '诺斯勋爵'),
    ('R016174', None, None, 1782, 1782, PM, HOG, C, 'second ministry (March–July 1782)', '第二次组阁（1782年3—7月）', 'Marquess of Rockingham', '罗金汉侯爵'),
    ('R016175', 'William Petty', '威廉·佩蒂', 1782, 1783, PM, HOG, C, '', '', 'Earl of Shelburne', '谢尔本伯爵'),
    ('R016176', None, None, 1783, 1783, PM, HOG, C, 'first ministry (April–December 1783)', '第一次组阁（1783年4—12月）', 'Duke of Portland', '波特兰公爵'),
    ('R016177', None, None, 1783, 1801, PM, HOG, C, 'first ministry', '第一次组阁'),
    ('R016716', None, None, 1801, 1804, PM, HOG, C, '', ''),
    ('R016718', None, None, 1804, 1806, PM, HOG, C, 'second ministry', '第二次组阁'),
    ('R016719', None, None, 1806, 1807, PM, HOG, C, '', '', 'Lord Grenville', '格伦维尔男爵'),
    ('R016720', None, None, 1807, 1809, PM, HOG, C, 'second ministry', '第二次组阁', 'Duke of Portland', '波特兰公爵'),
    ('R016721', None, None, 1809, 1812, PM, HOG, C, 'assassinated', '遇刺身亡'),
    ('R016722', None, None, 1812, 1827, PM, HOG, C, '', '', 'Lord Liverpool', '利物浦伯爵'),
    ('R016724', None, None, 1827, 1827, PM, HOG, C, 'April–August 1827 (died in office)', '1827年4—8月（卒于任上）'),
    ('R016725', 'Frederick John Robinson', '弗雷德里克·约翰·鲁滨逊', 1827, 1828, PM, HOG, C, '', '', 'Viscount Goderich', '戈德里奇子爵'),
    ('R016726', None, None, 1828, 1830, PM, HOG, C, 'his caretaker premiership of November–December 1834 (23 days) is not entered (A.3, under one month)', '其1834年11—12月之看守首相任期（23日）未录入（A.3，不足一个月）', 'Duke of Wellington', '威灵顿公爵'),
    ('R016727', None, None, 1830, 1834, PM, HOG, C, 'the Reform Act (1832)', '改革法（1832年）', 'Earl Grey', '格雷伯爵'),
    ('R016729', None, None, 1834, 1834, PM, HOG, C, 'first ministry (July–November 1834)', '第一次组阁（1834年7—11月）', 'Lord Melbourne', '墨尔本子爵'),
    ('R016730', None, None, 1834, 1835, PM, HOG, C, 'first ministry', '第一次组阁'),
    ('R016731', None, None, 1835, 1841, PM, HOG, C, 'second ministry', '第二次组阁', 'Lord Melbourne', '墨尔本子爵'),
    ('R016733', None, None, 1841, 1846, PM, HOG, C, 'second ministry', '第二次组阁'),
    ('R016734', None, None, 1846, 1852, PM, HOG, C, 'first ministry', '第一次组阁', 'Lord John Russell', '约翰·罗素勋爵'),
    ('R016735', 'Edward Smith-Stanley', '爱德华·史密斯-斯坦利', 1852, 1852, PM, HOG, C, 'first ministry (February–December 1852)', '第一次组阁（1852年2—12月）', 'Earl of Derby', '德比伯爵'),
    ('R016736', 'George Hamilton-Gordon', '乔治·汉密尔顿-戈登', 1852, 1855, PM, HOG, C, '', '', 'Earl of Aberdeen', '阿伯丁伯爵'),
    ('R016737', 'Henry John Temple', '亨利·约翰·坦普尔', 1855, 1858, PM, HOG, C, 'first ministry', '第一次组阁', 'Lord Palmerston', '帕默斯顿子爵'),
    ('R016738', 'Edward Smith-Stanley', '爱德华·史密斯-斯坦利', 1858, 1859, PM, HOG, C, 'second ministry', '第二次组阁', 'Earl of Derby', '德比伯爵'),
    ('R016739', 'Henry John Temple', '亨利·约翰·坦普尔', 1859, 1865, PM, HOG, C, 'second ministry (died in office)', '第二次组阁（卒于任上）', 'Lord Palmerston', '帕默斯顿子爵'),
    ('R016740', None, None, 1865, 1866, PM, HOG, C, 'second ministry', '第二次组阁', 'Earl Russell', '罗素伯爵'),
    ('R016741', 'Edward Smith-Stanley', '爱德华·史密斯-斯坦利', 1866, 1868, PM, HOG, C, 'third ministry', '第三次组阁', 'Earl of Derby', '德比伯爵'),
    ('R016742', None, None, 1868, 1868, PM, HOG, C, 'first ministry (February–December 1868)', '第一次组阁（1868年2—12月）'),
    ('R016743', 'William Ewart Gladstone', '威廉·尤尔特·格莱斯顿', 1868, 1874, PM, HOG, C, 'first ministry', '第一次组阁'),
    ('R016744', None, None, 1874, 1880, PM, HOG, C, 'second ministry; Earl of Beaconsfield from 1876', '第二次组阁；1876年起为比肯斯菲尔德伯爵'),
    ('R016745', 'William Ewart Gladstone', '威廉·尤尔特·格莱斯顿', 1880, 1885, PM, HOG, C, 'second ministry', '第二次组阁'),
    ('R016746', 'Robert Gascoyne-Cecil', '罗伯特·加斯科因-塞西尔', 1885, 1886, PM, HOG, C, 'first ministry', '第一次组阁', 'Marquess of Salisbury', '索尔兹伯里侯爵'),
    ('R016747', 'William Ewart Gladstone', '威廉·尤尔特·格莱斯顿', 1886, 1886, PM, HOG, C, 'third ministry (February–July 1886)', '第三次组阁（1886年2—7月）'),
    ('R016748', 'Robert Gascoyne-Cecil', '罗伯特·加斯科因-塞西尔', 1886, 1892, PM, HOG, C, 'second ministry', '第二次组阁', 'Marquess of Salisbury', '索尔兹伯里侯爵'),
    ('R016749', 'William Ewart Gladstone', '威廉·尤尔特·格莱斯顿', 1892, 1894, PM, HOG, C, 'fourth ministry', '第四次组阁'),
    ('R016750', None, None, 1894, 1895, PM, HOG, C, '', '', 'Earl of Rosebery', '罗斯伯里伯爵'),
    ('R016751', 'Robert Gascoyne-Cecil', '罗伯特·加斯科因-塞西尔', 1895, 1902, PM, HOG, C, 'third ministry', '第三次组阁', 'Marquess of Salisbury', '索尔兹伯里侯爵'),
    ('R016753', None, None, 1902, 1905, PM, HOG, C, '', ''),
    ('R016754', None, None, 1905, 1908, PM, HOG, C, '', ''),
    ('R016755', 'H. H. Asquith', '赫伯特·亨利·阿斯奎斯', 1908, 1916, PM, HOG, C, '', '', 'Herbert Henry Asquith', '赫伯特·阿斯奎斯'),
    ('R016757', None, None, 1916, 1922, PM, HOG, C, 'coalition', '联合政府'),
    ('R016758', 'Bonar Law', '博纳·劳', 1922, 1923, PM, HOG, C, '', '', 'Andrew Bonar Law', '安德鲁·博纳·劳'),
    ('R020102', None, None, 1923, 1924, PM, HOG, C, 'first ministry', '第一次组阁'),
    ('R020103', None, None, 1924, 1924, PM, HOG, C, 'first ministry (January–November 1924)', '第一次组阁（1924年1—11月）'),
    ('R020104', None, None, 1924, 1929, PM, HOG, C, 'second ministry', '第二次组阁'),
    ('R020105', None, None, 1929, 1935, PM, HOG, C, 'second ministry; National Government from 1931', '第二次组阁；1931年起为国民政府'),
    ('R020106', None, None, 1935, 1937, PM, HOG, C, 'third ministry', '第三次组阁'),
    ('R020109', None, None, 1937, 1940, PM, HOG, C, '', ''),
    ('R020110', None, None, 1940, 1945, PM, HOG, C, 'first ministry (war coalition, then the caretaker government)', '第一次组阁（战时联合政府，继为看守政府）'),
    ('R020111', None, None, 1945, 1951, PM, HOG, C, '', ''),
    ('R020112', None, None, 1951, 1955, PM, HOG, C, 'second ministry', '第二次组阁'),
    ('R020114', None, None, 1955, 1957, PM, HOG, C, '', ''),
    ('R020115', None, None, 1957, 1963, PM, HOG, C, '', ''),
    ('R020116', None, None, 1963, 1964, PM, HOG, C, 'disclaimed the earldom of Home on taking office', '就任时放弃霍姆伯爵爵位'),
    ('R020117', None, None, 1964, 1970, PM, HOG, C, 'first ministry', '第一次组阁'),
    ('R020118', None, None, 1970, 1974, PM, HOG, C, '', ''),
    ('R020119', None, None, 1974, 1976, PM, HOG, C, 'second ministry', '第二次组阁'),
    ('R020120', None, None, 1976, 1979, PM, HOG, C, '', ''),
    ('R020121', None, None, 1979, 1990, PM, HOG, C, '', ''),
    ('R020122', None, None, 1990, 1997, PM, HOG, C, '', ''),
    ('R020123', None, None, 1997, 2007, PM, HOG, C, '', ''),
    ('R020124', None, None, 2007, 2010, PM, HOG, C, '', ''),
    ('R020125', None, None, 2010, 2016, PM, HOG, C, '', ''),
    ('R020126', None, None, 2016, 2019, PM, HOG, C, '', ''),
    ('R020127', None, None, 2019, 2022, PM, HOG, C, '', ''),
    ('R020128', None, None, 2022, 2022, PM, HOG, C, '6 September – 25 October 2022', '2022年9月6日—10月25日'),
    ('R020129', None, None, 2022, 2024, PM, HOG, C, '', ''),
    ('R020131', None, None, 2024, 2026, PM, HOG, C, '5 July 2024 – 20 July 2026 (resigned)', '2024年7月5日—2026年7月20日（辞职）'),
    (None, 'Andy Burnham', '安迪·伯纳姆', 2026, '', PM, HOG, C, 'from 20 July 2026, elected leader of the Labour Party on 17 July', '2026年7月20日起；7月17日当选工党领袖', {'src': W + ';' + GPM + ';' + BURN}),
], W + ';' + GPM, LPM)

LIFS = ('enwiki "Irish Free State" and "Governor-General of the Irish Free State"', '英文维基“爱尔兰自由邦”与“爱尔兰自由邦总督”')
RUN(IFS, [
    ('R020036', None, None, 1931, 1936, KING, MON, C, 'king of the Free State from the Statute of Westminster (U0039); died 20 January 1936', '自《威斯敏斯特法》起为自由邦国王（U0039）；1936年1月20日卒', {'src': W + ';' + ENC}),
    ('R020040', None, None, 1936, 1936, KING, MON, C, '20 January – 11 December 1936', '1936年1月20日—12月11日', {'src': W + ';' + ENC}),
    ('R024025', None, None, 1936, 1937, KING, MON, C, 'the Free State recognised the abdication by its own act (12 December 1936); kept by the External Relations Act for diplomacy only', '自由邦以本国法律承认退位（1936年12月12日）；依《对外关系法》仅保留外交职能', {'src': W + ';' + ENC}),
    ('R020037', None, None, 1931, 1932, 'title.governor_general', GG, C, 'Governor-General 1 February 1928 – 1 November 1932; dismissed on de Valera\'s advice', '总督，1928年2月1日—1932年11月1日；依德·瓦勒拉之建议被免'),
    ('R020038', None, None, 1932, 1936, 'title.governor_general', GG, C, '27 November 1932 – 11 December 1936; the office was abolished by the Constitution (Amendment No. 27) Act', '1932年11月27日—1936年12月11日；该职依《宪法（第27号修正）法》废除'),
    ('R020035', None, None, 1931, 1932, 'title.president_of_the_executive_council', HOG, C, 'President of the Executive Council 6 December 1922 – 9 March 1932', '执行委员会主席，1922年12月6日—1932年3月9日', {'src': W + ';' + GIE}),
    ('R020039', None, None, 1932, 1937, 'title.president_of_the_executive_council', HOG, C, '9 March 1932 – 29 December 1937; then Taoiseach (P01107)', '1932年3月9日—1937年12月29日；其后为总理（P01107）', {'src': W + ';' + GIE}),
], W, LIFS)

LPR = ('enwiki "List of presidents of Ireland"', '英文维基“爱尔兰总统列表”')
PRES = 'title.president'
RUN(IRL, [
    ('R020493', None, None, 1938, 1945, PRES, HOS, C, '25 June 1938 – 24 June 1945; the Presidential Commission acted from 29 December 1937', '1938年6月25日—1945年6月24日；1937年12月29日起由总统委员会代行'),
    ('R020494', None, None, 1945, 1959, PRES, HOS, C, '25 June 1945 – 24 June 1959', '1945年6月25日—1959年6月24日'),
    ('R020500', None, None, 1959, 1973, PRES, HOS, C, '25 June 1959 – 24 June 1973', '1959年6月25日—1973年6月24日'),
    ('R020502', None, None, 1973, 1974, PRES, HOS, C, '25 June 1973 – 17 November 1974 (died in office; the Presidential Commission acted to 19 December)', '1973年6月25日—1974年11月17日（卒于任上；至12月19日由总统委员会代行）'),
    ('R020504', None, None, 1974, 1976, PRES, HOS, C, '19 December 1974 – 22 October 1976 (resigned)', '1974年12月19日—1976年10月22日（辞职）'),
    ('R020505', None, None, 1976, 1990, PRES, HOS, C, '3 December 1976 – 2 December 1990', '1976年12月3日—1990年12月2日'),
    ('R020512', None, None, 1990, 1997, PRES, HOS, C, '3 December 1990 – 12 September 1997 (resigned)', '1990年12月3日—1997年9月12日（辞职）'),
    ('R020516', None, None, 1997, 2011, PRES, HOS, C, '11 November 1997 – 10 November 2011', '1997年11月11日—2011年11月10日'),
    ('R020519', None, None, 2011, 2025, PRES, HOS, C, '11 November 2011 – 10 November 2025', '2011年11月11日—2025年11月10日'),
    ('R020524', None, None, 2025, '', PRES, HOS, C, 'from 11 November 2025', '2025年11月11日起'),
], W + ';' + RTE, LPR)

LTS = ('enwiki "Taoiseach" (list of office holders)', '英文维基“爱尔兰总理”（历任列表）')
TS = 'title.taoiseach'
RUN(IRL, [
    ('R020492', None, None, 1937, 1948, TS, HOG, C, 'first government as Taoiseach from 29 December 1937', '1937年12月29日起首次以总理身份执政'),
    ('R020495', None, None, 1948, 1951, TS, HOG, C, 'first government (inter-party)', '第一次组阁（多党联合）'),
    ('R020496', None, None, 1951, 1954, TS, HOG, C, '', ''),
    ('R020497', None, None, 1954, 1957, TS, HOG, C, 'second government', '第二次组阁'),
    ('R020498', None, None, 1957, 1959, TS, HOG, C, '', ''),
    ('R020499', None, None, 1959, 1966, TS, HOG, C, '', ''),
    ('R020501', None, None, 1966, 1973, TS, HOG, C, 'first government', '第一次组阁'),
    ('R020503', None, None, 1973, 1977, TS, HOG, C, '', ''),
    ('R020506', None, None, 1977, 1979, TS, HOG, C, 'second government', '第二次组阁'),
    ('R020507', None, None, 1979, 1981, TS, HOG, C, 'first government', '第一次组阁'),
    ('R020508', None, None, 1981, 1982, TS, HOG, C, 'first government', '第一次组阁'),
    ('R020509', None, None, 1982, 1982, TS, HOG, C, 'second government (March–December 1982)', '第二次组阁（1982年3—12月）'),
    ('R020510', None, None, 1982, 1987, TS, HOG, C, 'second government', '第二次组阁'),
    ('R020511', None, None, 1987, 1992, TS, HOG, C, 'third and fourth governments', '第三、四次组阁'),
    ('R020513', None, None, 1992, 1994, TS, HOG, C, '', ''),
    ('R020514', None, None, 1994, 1997, TS, HOG, C, '', ''),
    ('R020515', None, None, 1997, 2008, TS, HOG, C, '', ''),
    ('R020517', None, None, 2008, 2011, TS, HOG, C, '', ''),
    ('R020518', None, None, 2011, 2017, TS, HOG, C, '', ''),
    ('R020520', None, None, 2017, 2020, TS, HOG, C, 'first government', '第一次组阁'),
    ('R020521', None, None, 2020, 2022, TS, HOG, C, 'first government', '第一次组阁'),
    ('R020522', None, None, 2022, 2024, TS, HOG, C, 'second government', '第二次组阁'),
    ('R020523', None, None, 2024, 2025, TS, HOG, C, '9 April 2024 – 23 January 2025', '2024年4月9日—2025年1月23日'),
    ('R020525', None, None, 2025, '', TS, HOG, C, 'second government from 23 January 2025 (rotation to Simon Harris agreed for November 2027)', '2025年1月23日起第二次组阁（约定2027年11月轮由西蒙·哈里斯接任）'),
], W + ';' + GIE, LTS)
assert USED == LEG_RIDS, sorted(LEG_RIDS - USED)

# ------------------------------------------------------------------ 4b. personal unions: Harthacnut's first years in U0022 (carried from S241)
for pid in (DAN, DEN):
    d.add_union_member('U0022', pid, 1035, 1037, source=W, note_en='Harthacnut, king of Denmark from 1035, was recognised as king in Wessex while Harold Harefoot was regent (to 1037)',
                       note_zh='1035年起为丹麦国王之哈德克努特于威塞克斯被承认为国王，飞毛腿哈罗德为摄政（至1037年）')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W, pct='', pyr=''):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else (int(sps[-1]['end']) if sps[-1]['end'] else 9999)
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, share_pct=pct, share_year=pyr).items() if v}
    parts = []
    for x in sps:
        a_, b_ = max(lo, int(x['start'])), min(hi, int(x['end']) if x['end'] else 9999)
        if a_ < b_ or (a_ == b_ and lo == hi):
            parts.append((a_, b_))
    best = max(parts, key=lambda q: q[1] - q[0])
    for a_, b_ in parts:
        d.add_attribute(pid, attr, val, role, start=a_, end='' if b_ == 9999 else b_, is_primary=primary if (a_, b_) == best else F, source=src, **kw)
CATH, ANG, PROT, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'rel.anglicanism', 'rel.protestantism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
LON, DUB = 'place.london', 'place.dublin'
# England
A(ENG, GT, 'gov.mon.feudal', '', N_, 1485, T, 'Feudal monarchy: the king with his barons and, from the 13th century, Parliament; baronial revolts and depositions (1215, 1265, 1327, 1399)', '封建君主制：国王与男爵共治，13世纪起有议会；男爵叛乱与废立（1215、1265、1327、1399年）', cert='certain')
A(ENG, GT, 'gov.mon', '', 1485, 1689, F, 'Personal monarchy of the Tudors and Stuarts with the Privy Council and Parliament; the Personal Rule of Charles I (1629–1640)', '都铎与斯图亚特诸王之个人君主制，设枢密院与议会；查理一世之个人统治（1629—1640年）', cert='certain')
A(ENG, GT, 'gov.mon.constitutional', '', 1689, N_, F, 'Constitutional monarchy under the Bill of Rights (1689) and the Act of Settlement (1701)', '依《权利法案》（1689年）与《王位继承法》（1701年）之君主立宪制', cert='certain')
A(ENG, REL, CATH, OFF, N_, 1534, T, 'Catholic Christianity, the provinces of Canterbury and York', '基督教（天主教），坎特伯雷与约克两教省', cert='certain')
A(ENG, REL, ANG, OFF, 1534, 1553, F, 'The Church of England under the king as Supreme Head (Act of Supremacy, 1534); Protestant under Edward VI', '国王为最高元首之英格兰教会（《至尊法案》，1534年）；爱德华六世时转向新教', cert='certain')
A(ENG, REL, CATH, OFF, 1553, 1559, F, 'Catholicism restored under Mary I', '玛丽一世时恢复天主教', cert='certain')
A(ENG, REL, ANG, OFF, 1559, N_, F, 'The Church of England of the Elizabethan settlement (1559), restored in 1660', '伊丽莎白宗教和解（1559年）之英格兰教会，1660年恢复', cert='certain')
A(ENG, LANG, 'lang.latin', OFF, N_, 1362, F, 'Latin, the language of royal writs, charters and records (still used in legal records until 1733)', '拉丁语，王室令状、特许状与档案之语言（法律档案沿用至1733年）', cert='certain')
A(ENG, LANG, 'lang.anglo_norman', OFF, N_, 1362, F, 'Anglo-Norman French, the language of the court, the law courts and Parliament until the Statute of Pleading (1362)', '盎格鲁-诺曼法语，至《诉讼法》（1362年）为宫廷、法庭与议会之语言', cert='certain')
A(ENG, LANG, 'lang.middle_english', OFF, 1362, 1485, F, 'Middle English, in Parliament from 1362 and in the Chancery from the 1420s (Chancery Standard)', '中古英语，1362年起用于议会，1420年代起用于大法官法庭（大法官法庭标准语）', cert='certain')
A(ENG, LANG, 'lang.english', OFF, 1485, N_, T, 'Early Modern English, the language of government, the Book of Common Prayer (1549) and the King James Bible (1611)', '早期现代英语，政府、《公祷书》（1549年）与钦定版《圣经》（1611年）之语言', cert='certain')
A(ENG, ETH, 'eth.norman', 'ruling', N_, 1154, F, 'The Norman kings', '诺曼诸王', cert='certain')
A(ENG, ETH, 'eth.english', 'ruling', 1154, N_, T, 'The kings of England: the Angevins (of French origin), the Plantagenet branches, the Welsh-descended Tudors and the Scottish Stuarts, with William III of Orange', '英格兰诸王：安茹家族（法国出身）、金雀花诸支、威尔士血统之都铎家族与苏格兰之斯图亚特家族，及奥兰治的威廉三世')
A(ENG, ETH, 'eth.english', 'predominant', N_, 1603, F, 'The English; the Welsh after 1283 and the English-ruled Irish were a small share', '英格兰人；1283年后之威尔士人与受英格兰统治之爱尔兰人比例甚小')
A(ENG, ETH, 'eth.english', 'majority', 1603, N_, F, 'The English, about seven-tenths with Ireland (about 2 million of 7.5 million in the 1640s) governed from England', '英格兰人，连同由英格兰治理之爱尔兰约占十分之七（1640年代750万人中爱尔兰约200万）')
A(ENG, ETH, 'eth.irish', 'major', 1603, N_, F, 'The Irish of the Kingdom of Ireland, a dependency counted to England (§7b)', '爱尔兰王国之爱尔兰人，该属地计入英格兰（§7b）')
A(ENG, CAP, LON, 'seat', N_, N_, T, 'London and Westminster, the seat of the Exchequer and the courts from the 12th century (Winchester kept the treasury under the Normans)', '伦敦与威斯敏斯特，12世纪起为财政署与法庭所在（诺曼时期温切斯特存国库）', cert='certain')
# Commonwealth
A(CMW, GT, 'gov.rep', '', N_, 1653, T, 'Republic governed by the Rump Parliament and its Council of State, with the New Model Army', '由残缺议会及其国务会议执政之共和国，依托新模范军', cert='certain')
A(CMW, GT, 'gov.personalist', '', 1653, 1659, F, 'The Protectorate: rule by the Lord Protector under a written constitution, backed by the army (the Major-Generals, 1655–1657)', '护国公体制：护国公依成文宪法统治，依托军队（少将军政，1655—1657年）', cert='certain')
A(CMW, GT, 'gov.rep', '', 1659, N_, F, 'The restored Rump and the army\'s Committee of Safety', '恢复之残缺议会与军队之安全委员会', cert='certain')
A(CMW, REL, PROT, OFF, N_, N_, T, 'Protestant: the Church of England disestablished in practice; Presbyterian and Independent ministers in the parishes, the Book of Common Prayer banned (1645)', '新教：英格兰教会实际上失去国教地位；各堂区由长老会与独立派牧师主持，禁用《公祷书》（1645年）', cert='certain')
A(CMW, LANG, 'lang.english', OFF, N_, N_, T, 'English, also for the law courts (1650 act)', '英语，亦用于法庭（1650年法令）', cert='certain')
A(CMW, CAP, LON, 'seat', N_, N_, T, 'London (Whitehall and Westminster)', '伦敦（白厅与威斯敏斯特）', cert='certain')
# United Kingdom
A(UK, GT, 'gov.mon.constitutional', '', N_, N_, T, 'Constitutional monarchy with cabinet government responsible to Parliament; prime ministers from 1721', '君主立宪制，内阁对议会负责；1721年起有首相', cert='certain')
A(UK, REL, ANG, OFF, N_, N_, T, 'The Church of England by law established (in Ireland the united Church of England and Ireland, 1801–1871); the Church of Scotland Presbyterian. The empire\'s population was mostly Hindu and Muslim (D4 a: no prevalence rows)', '依法确立之英格兰教会（爱尔兰为1801—1871年之英格兰与爱尔兰联合教会）；苏格兰教会为长老会。帝国人口多为印度教徒与穆斯林（D4 a：不记人口比例）', cert='certain')
A(UK, LANG, 'lang.english', OFF, N_, N_, T, 'English, the language of government and of the empire', '英语，政府与帝国之语言', cert='certain')
A(UK, ETH, 'eth.english', 'ruling', N_, N_, T, 'The British monarchy: the Stuart Anne, then houses of German origin (Hanover 1714, Saxe-Coburg and Gotha 1901, renamed Windsor 1917)', '英国君主：斯图亚特之安妮，继为德意志出身之王室（1714年汉诺威，1901年萨克森-科堡-哥达，1917年改称温莎）', cert='certain')
A(UK, CAP, LON, 'seat', N_, N_, T, 'London (Westminster)', '伦敦（威斯敏斯特）', cert='certain')
# Irish Free State
A(IFS, GT, 'gov.mon.realm', '', N_, N_, T, 'Commonwealth realm with a governor-general (to 1936) and an Executive Council responsible to the Dáil', '英联邦王国，设总督（至1936年）及对众议院负责之执行委员会', cert='certain')
A(IFS, REL, CATH, 'predominant', N_, N_, T, 'Catholics, 93 per cent at the census of 1936; no established church', '天主教徒，1936年人口普查占93%；无国教', cert='certain', pct='93', pyr='1936')
A(IFS, LANG, 'lang.irish', OFF, N_, N_, T, 'Irish, the national language (constitution of 1922, art. 4)', '爱尔兰语，国语（1922年宪法第4条）', cert='certain')
A(IFS, LANG, 'lang.english', OFF, N_, N_, F, 'English, equally official and the language of most of the people', '英语，同为官方语言，为多数人之语言', cert='certain')
A(IFS, LANG, 'lang.english', 'predominant', N_, N_, F, 'English, the first language of most people; Irish spoken in the Gaeltacht', '英语为多数人之母语；爱尔兰语通行于爱尔兰语区')
A(IFS, ETH, 'eth.irish', 'predominant', N_, N_, T, 'The Irish', '爱尔兰人')
A(IFS, CAP, DUB, 'seat', N_, N_, T, 'Dublin (Leinster House, Government Buildings)', '都柏林（伦斯特宫、政府大楼）', cert='certain')
# Ireland
A(IRL, GT, 'gov.rep.parliamentary', '', N_, N_, T, 'Parliamentary democracy with an elected president and a Taoiseach responsible to the Dáil; "Republic of Ireland" as the description of the state from 1949', '议会民主制，设民选总统与对众议院负责之总理；1949年起以“爱尔兰共和国”为国家描述', cert='certain')
A(IRL, REL, CATH, 'predominant', N_, 2016, T, 'Catholics: 94 per cent in 1961, 84 per cent in 2011; the constitution recognised the "special position" of the Catholic Church until 1973', '天主教徒：1961年占94%，2011年占84%；至1973年宪法承认天主教会之“特殊地位”', cert='certain')
A(IRL, REL, CATH, 'majority', 2016, N_, F, 'Catholics, 78 per cent at the census of 2016 and 69 per cent in 2022', '天主教徒，2016年人口普查占78%，2022年占69%', cert='certain', pct='69', pyr='2022')
A(IRL, LANG, 'lang.irish', OFF, N_, N_, T, 'Irish, the national and first official language (constitution, art. 8)', '爱尔兰语，国语与第一官方语言（宪法第8条）', cert='certain')
A(IRL, LANG, 'lang.english', OFF, N_, N_, F, 'English, the second official language and the language of most of the people', '英语，第二官方语言，为多数人之语言', cert='certain')
A(IRL, LANG, 'lang.english', 'predominant', N_, N_, F, 'English, the first language of most people; daily Irish speakers outside education about 2 per cent (2022)', '英语为多数人之母语；教育以外每日讲爱尔兰语者约2%（2022年）')
A(IRL, ETH, 'eth.irish', 'predominant', N_, 2022, T, 'The Irish; "White Irish" 82 per cent at the census of 2016', '爱尔兰人；2016年人口普查“爱尔兰白人”占82%')
A(IRL, ETH, 'eth.irish', 'majority', 2022, N_, F, 'The Irish; "White Irish" 77 per cent at the census of 2022', '爱尔兰人；2022年人口普查“爱尔兰白人”占77%', pct='77', pyr='2022')
A(IRL, CAP, DUB, 'seat', N_, N_, T, 'Dublin', '都柏林', cert='certain')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase; dependencies (Ireland, colonies,
#   protectorates, dominions before the Statute of Westminster) count to England and the United Kingdom (§7b D2)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a, xe='', xz='': (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + xe, f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + xz)
POPN = lambda yr, v, b_en, b_zh: (f'Population: about {v} million in {yr} ({b_en}).', f'人口：{yr}年约{v}百万（{b_zh}）。')
B_ = W + ';' + BROAD
MEAS = {
    ENG: [M(182.7, 1090, 'gis', CLIO, 'probable', *GA('Norman England', '1085–1093', 182.7), 2.3, 1154, 'estimate', B_, 'probable',
            *POPN(1154, '2.3', 'England between the Domesday benchmark of about 1.7 million (1086) and the 13th-century level, after Broadberry, Campbell and van Leeuwen', '英格兰，介于《末日审判书》基准约170万（1086年）与13世纪水平之间，据布罗德伯里、坎贝尔与范列文')),
          M(213.2, 1212, 'gis', CLIO, 'probable', *GA('Kingdom of England', '1210–1215', 213.2, ' England and Wales\'s marches with the Irish lordship (from 1171); Normandy, Anjou and Aquitaine are separate polities (B7).',
            '英格兰与威尔士边区连同爱尔兰领地（1171年起）；诺曼底、安茹与阿基坦为另外之政权（B7）。'), 3.8, 1216, 'estimate', B_, 'disputed',
            *POPN(1216, '3.8', 'England about 3.4 million and the Irish lordship and the marches about 0.4 million; rough estimate', '英格兰约340万，爱尔兰领地与边区约40万；粗略估计')),
          M(229.6, 1290, 'gis', CLIO, 'probable', *GA('Kingdom of England', '1285–1293', 229.6, ' With Wales after 1283 and the Irish lordship.', '连同1283年后之威尔士与爱尔兰领地。'),
            5.3, 1290, 'derived', W + ';' + BROAD + ';' + CAMP, 'disputed',
            'Population: about 5.3 million in 1290 (England 4.4 million, the median of Campbell\'s c. 4.0 and Broadberry et al.\'s 4.75; Wales and the English-held part of Ireland about 0.9 million).',
            '人口：1290年约530万（英格兰440万，取坎贝尔约400万与布罗德伯里等475万之中值；威尔士与英格兰所控爱尔兰部分约90万）。'),
          M(225.1, 1320, 'gis', CLIO, 'probable', *GA('Kingdom of England', '1314–1325', 225.1, ' Aquitaine after Brétigny (1360) is a separate polity (B7).', '布雷蒂尼和约后之阿基坦为另外之政权（B7）。'),
            5.6, 1340, 'estimate', B_, 'disputed', *POPN(1340, '5.6', 'England at its pre-plague peak of under 5 million with Wales and the lordship; the Black Death of 1348–1349 killed a third or more', '英格兰黑死病前高峰不足500万，连同威尔士与领地；1348—1349年黑死病致三分之一以上人口死亡')),
          M(213.2, 1418, 'gis', CLIO, 'probable', *GA('Kingdom of England', '1415–1421', 213.2, ' Lancastrian France (1417–1450) is not counted: a conquest undone by the war (§7b D4).', '兰开斯特王朝所据法国（1417—1450年）不计入：战争中所得而为战果所撤销（§7b D4）。'),
            2.9, 1400, 'estimate', B_, 'disputed', *POPN(1400, '2.9', 'England about 2.5 million after the plagues, with Wales, the Pale and Calais', '瘟疫后英格兰约250万，连同威尔士、佩尔与加来')),
          M(249.2, 1590, 'gis', CLIO, 'probable', *GA('Kingdom of England', '1588–1594', 249.2, ' With the English-held part of Ireland, Calais (to 1558) and the Channel Islands.', '连同英格兰所控爱尔兰部分、加来（至1558年）与海峡群岛。'),
            5.7, 1603, 'estimate', W + ';' + BROAD, 'probable', *POPN(1603, '5.7', 'England 4.1 million, Wales 0.35 million and Ireland, conquered by 1603, about 1.2 million', '英格兰410万、威尔士35万，1603年前已被征服之爱尔兰约120万')),
          M(277, 1638, 'derived', CLIO, 'probable', 'Area: Cliopatria\'s "(Kingdom of England)" composite of 1636–1639 (369.2 thousand km², with the English colonies) less Scotland (92.4), a separate realm in personal union.',
            '面积：Cliopatria“(Kingdom of England)”1636—1639年合成多边形（369.2千平方公里，含英格兰殖民地）减去以君合国另立之苏格兰（92.4）。', 7.5, 1641, 'estimate', W, 'probable',
            *POPN(1641, '7.5', 'England 5.2 million, Wales 0.36 million, Ireland about 1.9 million before the war of 1641–1653, the colonies about 0.05 million', '英格兰520万、威尔士36万、1641—1653年战争前之爱尔兰约190万、殖民地约5万')),
          M(469, 1688, 'derived', CLIO, 'probable', 'Area: Cliopatria\'s "(Kingdom of England)" composite of 1687–1690 (560.9 thousand km², with the American colonies and New York) less Scotland (92.4).',
            '面积：Cliopatria“(Kingdom of England)”1687—1690年合成多边形（560.9千平方公里，含美洲殖民地与纽约）减去苏格兰（92.4）。', 7.6, 1688, 'estimate', W, 'probable',
            *POPN(1688, '7.6', 'England and Wales 5.6 million, Ireland about 1.8 million, the colonies about 0.25 million', '英格兰与威尔士560万、爱尔兰约180万、殖民地约25万')),
          M(477, 1704, 'derived', CLIO, 'probable', 'Area: Cliopatria\'s "(Kingdom of England)" composite of 1702–1705 (569.4 thousand km²) less Scotland (92.4).',
            '面积：Cliopatria“(Kingdom of England)”1702—1705年合成多边形（569.4千平方公里）减去苏格兰（92.4）。', 8.1, 1707, 'estimate', W, 'probable',
            *POPN(1707, '8.1', 'England and Wales 5.7 million, Ireland about 2.0 million, the colonies about 0.4 million', '英格兰与威尔士570万、爱尔兰约200万、殖民地约40万'))],
    CMW: [M(423, 1653, 'derived', CLIO, 'probable', 'Area: Cliopatria "Commonwealth of England" 1653–1658 (341.7 thousand km², England, Scotland and Ireland) with the "English Colonial Empire" (81.2).',
            '面积：Cliopatria“Commonwealth of England”1653—1658年（341.7千平方公里，英格兰、苏格兰与爱尔兰）连同“English Colonial Empire”（81.2）。', 8.0, 1653, 'estimate', W, 'probable',
            *POPN(1653, '8.0', 'England 5.3 million, Wales 0.36 million, Scotland about 1.0 million, Ireland about 1.2 million after the conquest, the colonies about 0.1 million', '英格兰530万、威尔士36万、苏格兰约100万、征服后之爱尔兰约120万、殖民地约10万')),
          M(423, 1656, 'derived', CLIO, 'probable', 'Area: as for 1649–1653, with Jamaica (1655).', '面积：同1649—1653年，另加牙买加（1655年）。', 8.1, 1658, 'estimate', W, 'probable',
            *POPN(1658, '8.1', 'as before, with slight growth', '同前，略有增长')),
          M(423, 1659, 'derived', CLIO, 'probable', 'Area: as for the Protectorate (Cliopatria 1659–1661: 341.5 with the colonies 94.9 drawn separately).', '面积：同护国公时期（Cliopatria 1659—1661年：341.5，殖民地94.9另绘）。',
            8.1, 1659, 'estimate', W, 'probable', *POPN(1659, '8.1', 'as before', '同前'))],
    UK: [M(2411.7, 1763, 'gis', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1763–1768, 2,411.7 thousand km² (Great Britain and Ireland, the American colonies, Canada and Florida from the peace, and Bengal under the Company\'s nawabs from 1757, §7b D2).',
           '面积：Cliopatria“(British Empire)”1763—1768年合成多边形，2,411.7千平方公里（大不列颠与爱尔兰、美洲殖民地、和约所得之加拿大与佛罗里达，及1757年起公司扶立之纳瓦卜治下之孟加拉，§7b D2）。',
           33, 1763, 'estimate', W, 'disputed', *POPN(1763, '33', 'Great Britain about 8 million, Ireland about 3 million, the American and Caribbean colonies about 2.3 million and Bengal, Bihar and Orissa about 20 million', '大不列颠约800万、爱尔兰约300万、美洲与加勒比殖民地约230万，孟加拉、比哈尔与奥里萨约2000万')),
         M(2738.6, 1773, 'gis', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1772–1774, 2,738.6 thousand km², before the American Revolution.',
           '面积：Cliopatria“(British Empire)”1772—1774年合成多边形，2,738.6千平方公里，美国革命前。', 53, 1801, 'estimate', W, 'disputed',
           *POPN(1801, '53', 'Great Britain 10.5 million (census of 1801), Ireland 5.2 million, the Company\'s provinces and protected states in India about 35 million, the rest of the empire about 2 million', '大不列颠1050万（1801年人口普查）、爱尔兰520万、公司在印度之省份与受保护邦约3500万、帝国其余部分约200万')),
         M(3575.3, 1812, 'gis', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1812–1813, 3,575.3 thousand km²; protected Indian states outside the polygons (Hyderabad, Oudh) may add a few hundred thousand.',
           '面积：Cliopatria“(British Empire)”1812—1813年合成多边形，3,575.3千平方公里；多边形外之印度受保护邦（海得拉巴、奥德）或再增数十万。', 61.2, 1814, 'published', W, 'probable',
           'Population: 61.2 million in 1814 (P. Colquhoun, Treatise on the Wealth, Power and Resources of the British Empire, 1814, as tabulated in enwiki "Demographics of the British Empire": the United Kingdom 16.5 million, British India 40.1 million).',
           '人口：1814年6120万（科洪《大英帝国之财富、力量与资源》，1814年，据英文维基“大英帝国人口”表：联合王国1650万，英属印度4010万）。'),
         M(12516.6, 1867, 'gis', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1866–1867, 12,516.6 thousand km² (with the Raj and the Canadian provinces).',
           '面积：Cliopatria“(British Empire)”1866—1867年合成多边形，12,516.6千平方公里（含英属印度与加拿大诸省）。', 270, 1867, 'estimate', W, 'disputed',
           *POPN(1867, '270', 'between Colquhoun\'s 61 million (1814) and the 305.5 million of 1881 tabulated in enwiki "Demographics of the British Empire"; India about 230 million with the princely states, the United Kingdom 30 million', '介于科洪之6100万（1814年）与英文维基“大英帝国人口”所列1881年之3.055亿之间；印度连同土邦约2.3亿，联合王国3000万')),
         M(34200, 1914, 'derived', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1914 (26,426.5 thousand km²) with the Commonwealth of Australia (7,778.2), which Cliopatria draws apart from 1905 although it was a dominion before the Statute of Westminster (§7b D2).',
           '面积：Cliopatria“(British Empire)”1914年合成多边形（26,426.5千平方公里）连同澳大利亚联邦（7,778.2）；Cliopatria自1905年起将其另绘，然其于《威斯敏斯特法》前为自治领（§7b D2）。',
           430, 1913, 'published', W, 'probable', 'Population: about 430 million in 1913, the median of 412 million (Maddison, enwiki "British Empire") and 447 million (enwiki "Demographics of the British Empire").',
           '人口：1913年约4.3亿，取4.12亿（麦迪森，英文维基“大英帝国”）与4.47亿（英文维基“大英帝国人口”）之中值。'),
         M(36300, 1920, 'derived', CLIO, 'probable', 'Area: about 36.3 million km², the median of 35.5 million in 1920 (enwiki "British Empire"; the rubric\'s example) and 37.0 million from Cliopatria (1918 composite 29,268.9 with Australia 7,778.2).',
           '面积：约3630万平方公里，取1920年3550万（英文维基“大英帝国”；评分标准示例）与Cliopatria所得3700万（1918年合成多边形29,268.9连同澳大利亚7,778.2）之中值。',
           450, 1920, 'estimate', W, 'probable', *POPN(1920, '450', 'between 447 million (1913) and 449 million (1925) in enwiki "Demographics of the British Empire", with the mandates', '介于英文维基“大英帝国人口”所列4.47亿（1913年）与4.49亿（1925年）之间，连同委任统治地')),
         M(35900, 1922, 'derived', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1922–1923 (28,076.9 thousand km²) with Australia (7,778.2); the dominions left the count with the Statute of Westminster (1931; Australia 1942).',
           '面积：Cliopatria“(British Empire)”1922—1923年合成多边形（28,076.9千平方公里）连同澳大利亚（7,778.2）；各自治领随《威斯敏斯特法》退出计算（1931年；澳大利亚1942年）。',
           540, 1945, 'estimate', W, 'disputed', *POPN(1945, '540', 'India about 410 million with the princely states, the United Kingdom 49 million, the African, Asian and other colonies about 80 million', '印度连同土邦约4.1亿、联合王国4900万、非洲、亚洲及其他殖民地约8000万')),
         M(16706.3, 1945, 'gis', CLIO, 'probable', 'Area: Cliopatria\'s "(British Empire)" composite of 1945, 16,706.3 thousand km² (with the Raj until 1947).',
           '面积：Cliopatria“(British Empire)”1945年合成多边形，16,706.3千平方公里（含至1947年之英属印度）。', 550, 1946, 'estimate', W, 'disputed',
           *POPN(1946, '550', 'as in 1945, before the independence of India, Pakistan, Burma and Ceylon (1947–1948)', '同1945年，印度、巴基斯坦、缅甸与锡兰独立（1947—1948年）前')),
         M(264, 1990, 'estimate', W, 'probable', 'Area: about 264 thousand km²: the United Kingdom 243.6 thousand (UN Statistics Division) with the overseas territories about 20 (the Falklands 12.2, South Georgia 3.9; Hong Kong 1.1 to 1997); the British Antarctic Territory is a claim (§7b D5).',
           '面积：约26.4万平方公里：联合王国24.36万（联合国统计司）连同海外领地约2万（福克兰群岛1.22万、南乔治亚3900；香港至1997年1100）；英属南极领地为主张（§7b D5）。',
           67.1, 2019, 'derived', W + ';' + ONS, 'probable', 'Population: about 67.1 million in 2019 (the United Kingdom 66.8 million, ONS mid-2019, with the overseas territories); in 1997 the United Kingdom 58.3 million and Hong Kong 6.5 million.',
           '人口：2019年约6710万（联合王国6680万，英国国家统计局2019年年中，连同海外领地）；1997年联合王国5830万、香港650万。'),
         M(264, 2025, 'estimate', W, 'probable', 'Area: as for 1973–2020 without Hong Kong (D15).', '面积：同1973—2020年，不含香港（D15）。',
           69.5, 2025, 'published', ONS, 'certain', 'Population: 69.5 million in mid-2025 (Office for National Statistics).', '人口：2025年年中6950万（英国国家统计局）。')],
    IFS: [M(70.3, 1936, 'published', W, 'probable', 'Area: 70,273 km², the state\'s land and inland waters (enwiki "Republic of Ireland", after the CSO); the same territory throughout (D15).',
            '面积：70,273平方公里，国土连同内陆水域（英文维基“爱尔兰共和国”，据中央统计局）；全期领土相同（D15）。', 2.968, 1936, 'census', W, 'probable',
            'Population: 2,968,420 at the census of 1936.', '人口：1936年人口普查2,968,420人。')],
    IRL: [M(70.3, 1946, 'published', W, 'probable', 'Area: 70,273 km² (D15).', '面积：70,273平方公里（D15）。', 2.955, 1946, 'census', W, 'probable',
            'Population: 2,955,107 at the census of 1946 (2,968,420 in 1936, before the phase).', '人口：1946年人口普查2,955,107人（阶段前之1936年为2,968,420人）。'),
          M(70.3, 1971, 'published', W, 'probable', 'Area: 70,273 km² (D15).', '面积：70,273平方公里（D15）。', 2.978, 1971, 'census', W, 'probable',
            'Population: 2,978,248 at the census of 1971, after the low of 2.82 million in 1961.', '人口：1971年人口普查2,978,248人，1961年低谷为282万。'),
          M(70.3, 2025, 'published', W, 'probable', 'Area: 70,273 km² (D15).', '面积：70,273平方公里（D15）。', 5.46, 2025, 'published', CSO, 'certain',
            'Population: 5.46 million in April 2025 (Central Statistics Office).', '人口：2025年4月546万（中央统计局）。')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[6])
        assert s <= int(v[1]) <= (e if e < 9000 else 2026), (sid, s, e, v[1])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_ = 'phase'
mark('E00010', ENG, PH_)                                        # Glorious Revolution (1688–1689): the 1689 boundary
mark('E04410', ENG, '')                                         # Edwardian conquest of Wales (1282–1283)
mark('E04249', ENG, '')                                         # War of the Spanish Succession (1701–1714)
mark('E04249', UK, '')
mark('E02233', UK, PH_)                                         # Treaty of Paris (1763)
mark('E04225', UK, '')                                          # Congress of Vienna (1814–1815)
mark('E04317', UK, PH_)                                         # German Instrument of Surrender (1945)
EVS = [
    ('The Anarchy', '无政府时期', 'evt.civil_war', 1138, 1153, [(ENG, 'party', '')],
     'Civil war between King Stephen and the Empress Matilda over the succession to Henry I, ended by the Treaty of Wallingford (1153), which made Matilda\'s son Henry Stephen\'s heir.',
     '斯蒂芬王与玛蒂尔达皇后争夺亨利一世继承权之内战，以沃灵福德条约（1153年）告终，玛蒂尔达之子亨利被立为斯蒂芬之继承人。'),
    ('Anglo-Norman invasion of Ireland', '盎格鲁-诺曼人入侵爱尔兰', 'evt.invasion', 1169, 1171, [(ENG, 'party', '')],
     'Norman lords from Wales, invited by Diarmait Mac Murchada of Leinster, took Wexford, Waterford and Dublin; Henry II landed in 1171 and received the submission of the Irish kings, the start of the Lordship of Ireland.',
     '应伦斯特之迪尔梅德·麦克默罗之邀，威尔士之诺曼领主取韦克斯福德、沃特福德与都柏林；亨利二世1171年登陆，受爱尔兰诸王臣服，爱尔兰领地自此始。'),
    ('Loss of Normandy', '失去诺曼底', 'evt.invasion', 1204, 1204, [(ENG, 'party', '')],
     'Philip II of France took Château Gaillard and Rouen; King John lost Normandy, Anjou and Maine.',
     '法国腓力二世攻取盖亚尔城堡与鲁昂；约翰王失诺曼底、安茹与曼恩。'),
    ('Peasants\' Revolt', '农民起义（1381年）', 'evt.revolt', 1381, 1381, [(ENG, 'party', '')],
     'A rising against the poll tax and serfdom led by Wat Tyler took London; Richard II met the rebels at Mile End and Smithfield.',
     '瓦特·泰勒领导之反人头税与农奴制起义攻占伦敦；理查二世于迈尔恩德与史密斯菲尔德会见起义者。'),
    ('Battle of Bosworth Field', '博斯沃思原野之役', 'evt.battle', 1485, 1485, [(ENG, 'party', '')],
     'Henry Tudor defeated and killed Richard III (22 August 1485) and took the throne as Henry VII.',
     '亨利·都铎击败并杀死理查三世（1485年8月22日），即位为亨利七世。', {'start_month': 8, 'start_day': 22}),
    ('Instrument of Government', '《政府约法》', 'evt.constitution', 1653, 1653, [(CMW, 'party', PH_)],
     'The first written constitution of England, Scotland and Ireland, drafted by the army officers, made Oliver Cromwell Lord Protector (16 December 1653).',
     '由军官起草之英格兰、苏格兰与爱尔兰首部成文宪法，立奥利弗·克伦威尔为护国公（1653年12月16日）。', {'start_month': 12, 'start_day': 16}),
    ('Acts of Union 1800', '1800年联合法令', 'evt.unification', 1801, 1801, [(UK, 'party', PH_)],
     'The parliaments of Great Britain and Ireland united the two kingdoms as the United Kingdom of Great Britain and Ireland (in force 1 January 1801); the Irish parliament was abolished.',
     '大不列颠与爱尔兰两议会将两王国合为大不列颠及爱尔兰联合王国（1801年1月1日生效）；爱尔兰议会撤销。', {'start_month': 1, 'start_day': 1}),
    ('Battle of Waterloo', '滑铁卢之役', 'evt.battle', 1815, 1815, [(UK, 'party', PH_)],
     'Wellington\'s Anglo-allied army and Blücher\'s Prussians defeated Napoleon (18 June 1815), ending the Napoleonic Wars.',
     '威灵顿之英联军与布吕歇尔之普鲁士军击败拿破仑（1815年6月18日），拿破仑战争结束。', {'start_month': 6, 'start_day': 18}),
    ('Second Reform Act', '第二次改革法', 'evt.reform', 1867, 1867, [(UK, 'party', PH_)],
     'The Representation of the People Act 1867 gave the vote to the urban male householders of England and Wales, roughly doubling the electorate.',
     '1867年《人民代表法》赋予英格兰与威尔士城镇男性户主选举权，选民约增一倍。'),
    ('United Kingdom in the First World War', '第一次世界大战中之英国', 'evt.war', 1914, 1918, [(UK, 'party', PH_)],
     'Britain declared war on Germany on 4 August 1914; with the empire and dominions it fought on the Western Front, at Gallipoli and in the Middle East until the armistice of 11 November 1918.',
     '英国1914年8月4日对德宣战；与帝国及各自治领在西线、加里波利与中东作战，至1918年11月11日停战。', {'start_month': 8, 'start_day': 4}),
    ('Irish War of Independence', '爱尔兰独立战争', 'evt.war', 1919, 1921, [(UK, 'party', '')],
     'The Irish Republican Army, under the Dáil\'s ministry from 1919, fought the British forces until the truce of 11 July 1921.',
     '1919年起受众议院政府节制之爱尔兰共和军与英军作战，至1921年7月11日停火。'),
    ('Anglo-Irish Treaty', '英爱条约', 'evt.treaty', 1921, 1921, [(UK, 'party', '')],
     'Signed in London on 6 December 1921 and approved by the Dáil on 7 January 1922: an Irish Free State with dominion status, Northern Ireland free to opt out.',
     '1921年12月6日于伦敦签订，1922年1月7日经众议院批准：成立具自治领地位之爱尔兰自由邦，北爱尔兰得选择退出。', {'start_month': 12, 'start_day': 6}),
    ('Establishment of the Irish Free State', '爱尔兰自由邦成立', 'evt.independence', 1922, 1922, [(UK, 'party', PH_)],
     'The Irish Free State Constitution Act took effect on 6 December 1922: twenty-six counties left the United Kingdom as a dominion; Northern Ireland opted out the next day.',
     '《爱尔兰自由邦宪法法》于1922年12月6日生效：二十六郡以自治领身份脱离联合王国；北爱尔兰次日选择退出。', {'start_month': 12, 'start_day': 6}),
    ('Statute of Westminster 1931', '1931年威斯敏斯特法', 'evt.reform', 1931, 1931, [(IFS, 'party', 'start'), (UK, 'party', '')],
     'The Act of the Westminster Parliament (in force 11 December 1931) ended its power to legislate for the dominions without their consent; Canada, South Africa and the Irish Free State became sovereign at once (I2 T1).',
     '威斯敏斯特议会之法令（1931年12月11日生效）终止其未经自治领同意为之立法之权；加拿大、南非与爱尔兰自由邦即时成为主权国家（I2 T1）。', {'start_month': 12, 'start_day': 11}),
    ('Constitution of Ireland', '爱尔兰宪法', 'evt.constitution', 1937, 1937, [(IFS, 'party', 'end'), (IRL, 'party', 'start')],
     'Approved by referendum on 1 July 1937 and in force on 29 December 1937: the state named Éire or Ireland, with an elected president.',
     '1937年7月1日经公投通过，1937年12月29日生效：国名Éire或爱尔兰，设民选总统。', {'start_month': 12, 'start_day': 29}),
    ('United Kingdom in the Second World War', '第二次世界大战中之英国', 'evt.war', 1939, 1945, [(UK, 'party', '')],
     'Britain declared war on Germany on 3 September 1939, stood without allies in Europe in 1940–1941 (the Battle of Britain) and fought until the surrender of Japan (1945).',
     '英国1939年9月3日对德宣战，1940—1941年在欧洲孤军奋战（不列颠之战），作战至日本投降（1945年）。', {'start_month': 9, 'start_day': 3}),
    ('Republic of Ireland Act', '《爱尔兰共和国法》', 'evt.constitution', 1949, 1949, [(IRL, 'party', PH_)],
     'In force on 18 April 1949: the king\'s remaining role in external relations passed to the president, and Ireland left the Commonwealth.',
     '1949年4月18日生效：国王在对外关系上之残余职能移交总统，爱尔兰退出英联邦。', {'start_month': 4, 'start_day': 18}),
    ('British accession to the European Communities', '英国加入欧洲共同体', 'evt.treaty', 1973, 1973, [(UK, 'party', PH_)],
     'The United Kingdom joined the European Economic Community on 1 January 1973 (with Denmark and Ireland); the referendum of 1975 confirmed membership.',
     '联合王国于1973年1月1日加入欧洲经济共同体（与丹麦、爱尔兰同时）；1975年公投确认成员资格。', {'start_month': 1, 'start_day': 1}),
    ('Irish accession to the European Communities', '爱尔兰加入欧洲共同体', 'evt.treaty', 1973, 1973, [(IRL, 'party', PH_)],
     'Ireland joined the European Economic Community on 1 January 1973 after the referendum of May 1972 (83 per cent in favour).',
     '爱尔兰于1972年5月公投（83%赞成）后，1973年1月1日加入欧洲经济共同体。', {'start_month': 1, 'start_day': 1}),
    ('Withdrawal of the United Kingdom from the European Union', '英国退出欧洲联盟', 'evt.treaty', 2020, 2020, [(UK, 'party', PH_)],
     'After the referendum of 23 June 2016 the United Kingdom left the European Union on 31 January 2020 under the Withdrawal Agreement; the transition ended on 31 December 2020.',
     '经2016年6月23日公投，联合王国依《脱欧协议》于2020年1月31日退出欧洲联盟；过渡期于2020年12月31日结束。', {'start_month': 1, 'start_day': 31})]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. flags (§7c); England's rows (S79) kept
d.add_flag(UK, start=1707, end=1801, commons_file='Flag of Great Britain (1707–1800).svg', evidence='attested', source=W,
           name_en='Union Flag of Great Britain', name_zh='大不列颠联合旗', certainty='probable',
           note_en='The crosses of St George and St Andrew combined (proclaimed for ships in 1606, made the flag of the united kingdom by Queen Anne in 1707), used on land for forts and the army.',
           note_zh='圣乔治十字与圣安德鲁十字合一（1606年宣布用于船舶，1707年安妮女王定为联合王国之旗），陆上用于要塞与军队。')
d.add_flag(UK, start=1801, commons_file='Flag of the United Kingdom (3-5).svg', evidence='official', source=W,
           name_en='Union Flag', name_zh='联合旗（米字旗）', certainty='certain',
           note_en='The Union Flag with the saltire of St Patrick, prescribed by the Order in Council of 1 January 1801; the 3:5 drawing of the infobox (1:2 at sea).',
           note_zh='加入圣帕特里克十字之联合旗，依1801年1月1日枢密令规定；采信息框之3:5图样（海上为1:2）。')
d.add_flag(IFS, start=1931, end=1937, commons_file='Flag of Ireland.svg', evidence='attested', source=W,
           name_en='Tricolour', name_zh='三色旗', certainty='certain',
           note_en='The green, white and orange tricolour, flown by the Free State government from 1922 without a legal act.',
           note_zh='绿白橙三色旗，1922年起为自由邦政府所用，无法律规定。')
d.add_flag(IRL, start=1937, commons_file='Flag of Ireland.svg', evidence='official', source=W,
           name_en='Tricolour', name_zh='三色旗', certainty='certain',
           note_en='The national flag under Article 7 of the Constitution of Ireland (1937): green, white and orange.',
           note_zh='依爱尔兰宪法（1937年）第7条之国旗：绿、白、橙。')
#   The Commonwealth: none recorded (its flags of 1649–1660 are naval ensigns and jacks, excluded by §7c D1).

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=W, **kw))
ADM(name_en='Lordship of Ireland (1171–1542)', name_zh='爱尔兰领地（1171—1542年）', type='colony', start=1171, end=1542, admin_polity_ids=ENG,
    present_day_codes='IRL;GBR', wikidata='Q844250', certainty='certain',
    note_en='The lands held in Ireland by the English kings as lords of Ireland after Henry II\'s expedition (1171), governed by a justiciar and later a lord deputy with an Irish parliament; at its height about two-thirds of the island, by 1500 the Pale around Dublin; the Gaelic kingdoms outside it are polities (S239 C073, i1).',
    note_zh='亨利二世远征（1171年）后英格兰国王以爱尔兰领主身份所领之爱尔兰土地，由政法官、后由总督连同爱尔兰议会治理；极盛时约占全岛三分之二，至1500年仅余都柏林周围之佩尔；其外之盖尔诸王国为政权（S239 C073，i1）。')
ADM(name_en='Kingdom of Ireland (1542–1800)', name_zh='爱尔兰王国（1542—1800年）', type='colony', start=1542, end=1801, admin_polity_ids=f'{ENG};{CMW};{UK}',
    present_day_codes='IRL;GBR', wikidata='Q215530', certainty='certain',
    note_en='The Crown of Ireland Act (1542) made the English king king of Ireland; a lord deputy or lord lieutenant appointed in London, the parliament bound by Poynings\' Law (1494) and the Declaratory Act (1720), no foreign relations or war of its own (S239 C087, i1). The whole island was under it after the Nine Years\' War (1603). Administered by England, the Commonwealth (1649–1660) and Great Britain (1707), until the Acts of Union 1800 joined it to the United Kingdom.',
    note_zh='《爱尔兰王冠法》（1542年）立英格兰国王为爱尔兰国王；总督由伦敦任命，议会受《波伊宁斯法》（1494年）与《宣示法》（1720年）约束，无自身之外交与战争（S239 C087，i1）。九年战争（1603年）后全岛归其治下。先后由英格兰、共和国（1649—1660年）与大不列颠（1707年）治理，至1800年联合法令并入联合王国。')
ADM(name_en='Pale of Calais', name_zh='加来佩尔', type='colony', start=1347, end=1558, admin_polity_ids=ENG, present_day_codes='FRA', wikidata='Q509677', certainty='certain',
    note_en='Calais and its march, taken by Edward III after a siege (1347) and governed by a captain and the Staple; represented in the English Parliament from 1536; retaken by France on 7 January 1558 (S239 C077, i1).',
    note_zh='加来及其边区，爱德华三世围城后夺取（1347年），由守将与羊毛专卖商站治理；1536年起在英格兰议会有代表；1558年1月7日为法国收复（S239 C077，i1）。')
ADM(name_en='Channel Islands (Bailiwicks of Jersey and Guernsey)', name_zh='海峡群岛（泽西与根西执行区）', type='protectorate', start=1204, admin_polity_ids=f'{ENG};{UK}',
    present_day_codes='GBR', wikidata='Q42314', certainty='probable',
    note_en='The islands of the Duchy of Normandy that the English kings kept after 1204, with their own bailiffs, courts and States; Crown dependencies whose defence and foreign relations the Crown conducts (I2 T1, S239 C077); counted to England and from 1707 to the United Kingdom (the duchy\'s end is in B7).',
    note_zh='1204年后英格兰国王保有之诺曼底公国诸岛，自有执行官、法院与议会；王室属地，防务与外交由王室负责（I2 T1，S239 C077）；计入英格兰，1707年起计入联合王国（公国之终结见B7）。')
ADM(name_en='Irish Free State and Southern Ireland before the Statute of Westminster', name_zh='《威斯敏斯特法》前之爱尔兰自由邦与南爱尔兰', type='colony', start=1922, end=1931, admin_polity_ids=UK,
    present_day_codes='IRL', certainty='certain',
    note_en='The Provisional Government of Southern Ireland (16 January 1922) and the Irish Free State, a dominion from 6 December 1922 whose foreign relations followed Britain\'s until the Statute of Westminster took effect (11 December 1931; I2 T1, S62); counted to the United Kingdom (§7b D2). P01085 from 1931.',
    note_zh='南爱尔兰临时政府（1922年1月16日）与1922年12月6日起为自治领之爱尔兰自由邦，其对外关系随英国，至《威斯敏斯特法》生效（1931年12月11日；I2 T1，S62）；计入联合王国（§7b D2）。1931年起为P01085。')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ENG, 'Kingdom of England', 'part', 'Q179876', 'Snapshots 1066–1071 and 1210–1708 (166 to 342 thousand km²; with the Irish lordship and Wales; 1305–1313 with Scotland, 1363–1374 with Aquitaine, 1422–1439 with Lancastrian France; 1609–1652 and 1662–1708 with Scotland and Ireland); the earlier rows are Wessex-England (P00235)',
   '快照1066—1071年与1210—1708年（166至342千平方公里；含爱尔兰领地与威尔士；1305—1313年含苏格兰，1363—1374年含阿基坦，1422—1439年含兰开斯特王朝所据法国；1609—1652年与1662—1708年含苏格兰与爱尔兰）；更早各行为威塞克斯—英格兰（P00235）')
CW(ENG, '(Kingdom of England)', 'composite', 'Q179876', 'Composite of England with Norman England, the Angevin lands and the English colonies, 936–1708; Scotland (U0008) and the continental fiefs (B7) are separate polities',
   '英格兰连同诺曼英格兰、安茹领地与英格兰殖民地之合成实体，936—1708年；苏格兰（U0008）与大陆诸封地（B7）为另外之政权')
CW(ENG, 'Norman England', 'same', 'Q200485', 'Snapshots 1072–1168 (148.9 to 199.1 thousand km²; the Wikidata item is the Norman Conquest)', '快照1072—1168年（148.9至199.1千平方公里；维基数据条目为诺曼征服）')
CW(ENG, 'Angevin Empire', 'part', 'Q538677', 'Snapshots 1147–1209 (64 to 426 thousand km²): England with Normandy, Anjou and Aquitaine, a personal union (recorded with the fiefs in B7)',
   '快照1147—1209年（64至426千平方公里）：英格兰连同诺曼底、安茹与阿基坦，君合国（与诸封地一并于B7记录）')
CW(ENG, 'English Colonial Empire', 'part', 'Q8680', 'Snapshots 1609–1761 (1.6 to 227.8 thousand km²): the colonies counted to England (§7b D2), then to Great Britain', '快照1609—1761年（1.6至227.8千平方公里）：计入英格兰之殖民地（§7b D2），其后计入大不列颠')
CW(CMW, 'Commonwealth of England', 'same', 'Q330362', 'Snapshots 1645–1661 (138.6 to 341.7 thousand km²; the Parliament\'s territory in the civil war from 1645) (date_check: ours 1649–1660)',
   '快照1645—1661年（138.6至341.7千平方公里；1645年起为内战中议会之领土）（date_check：本库为1649—1660年）')
CW(UK, 'Kingdom of Great Britain', 'same', 'Q23666', 'Snapshots 1709–2024 (266.5 to 1,005 thousand km²; the larger values include overseas territories; the Wikidata item is the island)', '快照1709—2024年（266.5至1,005千平方公里；较大值含海外领地；维基数据条目为大不列颠岛）')
CW(UK, '(British Empire)', 'composite', 'Q8680', 'Composite of Great Britain and its colonies, protectorates, mandates and the Raj, 1706–1999 (0.2 to 29,269 thousand km²); Cliopatria leaves out Australia from 1905, Canada and South Africa from 1932 and New Zealand from 1948',
   '大不列颠及其殖民地、保护国、委任统治地与英属印度之合成实体，1706—1999年（0.2至29,269千平方公里）；Cliopatria自1905年起不含澳大利亚，自1932年起不含加拿大与南非，自1948年起不含新西兰')
CW(UK, 'British Colonial Empire', 'part', 'Q8680', 'Snapshots 1706–1995: the colonies counted to the United Kingdom (§7b D2)', '快照1706—1995年：计入联合王国之殖民地（§7b D2）')
CW(UK, 'British Raj', 'part', 'Q129286', 'Snapshots 1859–1947 (4.2 to 4.9 million km²): British India with the princely states (administrations A0224–A0310)', '快照1859—1947年（420万至490万平方公里）：英属印度连同土邦（非政权领土A0224—A0310）')
CW(IFS, 'Irish Free State', 'same', 'Q31747', 'Snapshots 1922–1937 (74.9 thousand km²) (date_check: ours 1931–1937; 1922–1931 a dominion, an administration of the United Kingdom)',
   '快照1922—1937年（74.9千平方公里）（date_check：本库为1931—1937年；1922—1931年为自治领，属联合王国之非政权领土）')
CW(IRL, 'Éire', 'same', 'Q5306909', 'Snapshots 1938–2024 (74.9 thousand km², with territorial waters in the lakes and bays; 70.3 here) (date_check: ours from 1937)', '快照1938—2024年（74.9千平方公里，含湖泊与海湾水域；本库70.3）（date_check：本库自1937年起）')

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, **kw))
X(name_en='Irish Republic (Dáil Éireann)', name_zh='爱尔兰共和国（爱尔兰下议院）', start=1919, end=1922, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=UK, source=W,
  reason_en=('Tested (S239 C102; D1 a): the Sinn Féin members elected in 1918 met as the First Dáil on 21 January 1919, declared independence and set up '
             'ministries, Dáil courts, a republican police and the Dáil loan; the Irish Volunteers, as the IRA, fought the War of Independence. By 1920 its '
             '"functional control" reached 21 of the 32 counties, but the British administration, courts, police and army remained in every county and held the '
             'towns, and martial law covered the south-west from December 1920: the Republic contested the island without holding a defined territory as its '
             'own (I3, v1.57 case note: dual power; unlike the Kīngitanga\'s Rohe Pōtae, S147 R3 a, where colonial law did not run at all). It ended with the Anglo-Irish Treaty (approved '
             '7 January 1922) and the Provisional Government; the Free State to 1931 is a dominion (administration), the state P01085 from 1931.'),
  reason_zh=('经检验（S239 C102；D1 a）：1918年当选之新芬党议员于1919年1月21日召开第一届众议院，宣布独立并设各部、众议院法庭、共和警察与众议院公债；'
             '爱尔兰志愿军作为爱尔兰共和军进行独立战争。至1920年其“实际控制”及于32郡中之21郡，但英国行政、法院、警察与军队仍驻各郡并据城镇，'
             '1920年12月起西南部实施戒严：该共和国与英方争夺全岛，而未据有确定领土（I3，v1.57案例：双重政权；不同于殖民法律全然不及之毛利王运动罗赫波泰，S147 R3 a）。'
             '其随英爱条约（1922年1月7日批准）与临时政府而终；1931年前之自由邦为自治领（非政权领土），1931年起为P01085。'))
assert XR == ['X0989'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the United Kingdom 1816–1870 (rubric §5 no. 23, kept as P00859-04 with its grades, D2 a), the Dutch Republic 1649–1713 (no. 22),
# the Republic of Venice (no. 21), Kamakura (no. 5), the Republic of Ghana (no. 26, a typical current state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Ordinary for its time: manorial peasantry, recurrent dearth.', '同时代一般水平：庄园农民，时有饥荒。')
RT = {}
RT[ENG] = [
    CC(g('B', 'Domesday Book (1086) recorded a monetised manorial economy; wool and silver pennies.', '《末日审判书》（1086年）所载货币化庄园经济；羊毛与银便士。'),
       g('B', 'Conquered England; held Normandy; campaigns in Wales and Scotland.', '征服英格兰；保有诺曼底；征战威尔士与苏格兰。'),
       g('B', 'Romanesque cathedrals (Durham); Anglo-Norman historians.', '罗马式大教堂（达勒姆）；盎格鲁-诺曼史家。'), TC,
       g('B', 'Domesday survey and Henry I\'s Exchequer; the Anarchy (1138–1153).', '《末日审判书》调查与亨利一世之财政署；无政府时期（1138—1153年）。'), SC),
    CC(g('B', 'Wool exports to Flanders; chartered towns; the Exchequer\'s pipe rolls.', '羊毛输往佛兰德；特许城镇；财政署卷档。'),
       g('B', 'Invaded Ireland; Richard I\'s crusade; Normandy lost (1204).', '入侵爱尔兰；理查一世之十字军；失诺曼底（1204年）。'),
       g('B', 'Early Gothic (Canterbury); Oxford emerging; Becket\'s cult.', '早期哥特式（坎特伯雷）；牛津兴起；贝克特崇拜。'), TC,
       g('A', 'Henry II\'s common-law courts, juries and assizes; Magna Carta (1215).', '亨利二世之普通法法庭、陪审与巡回审判；《大宪章》（1215年）。'), SC),
    CC(g('B', 'Wool trade and new towns; Statute of Merchants (1285).', '羊毛贸易与新城镇；《商人法》（1285年）。'),
       g('B', 'Conquered Wales (1282–1283); invaded Scotland (1296).', '征服威尔士（1282—1283年）；入侵苏格兰（1296年）。'),
       g('B', 'Westminster Abbey; Oxford and Cambridge; Bracton\'s law treatise.', '威斯敏斯特修道院；牛津与剑桥；布雷克顿之法学论著。'),
       g('B', 'Concentric castles of Edward I; Roger Bacon\'s optics.', '爱德华一世之同心圆城堡；罗杰·培根之光学。'),
       g('A', 'Parliaments of 1265 and 1295; Edward I\'s statutes.', '1265年与1295年议会；爱德华一世之立法。'), SC),
    CC(g('B', 'Wool staple and a growing cloth industry.', '羊毛专卖商站与日益发展之毛呢业。'),
       g('A', 'Longbow armies won Crécy (1346) and Poitiers (1356).', '长弓军队胜于克雷西（1346年）与普瓦捷（1356年）。'),
       g('B', 'Chaucer\'s Canterbury Tales; Wycliffe\'s Bible.', '乔叟《坎特伯雷故事集》；威克里夫《圣经》。'),
       g('B', 'Ockham\'s logic; the Oxford Calculators; early mechanical clocks.', '奥卡姆之逻辑；牛津计算学派；早期机械钟。'),
       g('B', 'Commons and Lords separate; Edward II and Richard II deposed.', '下院与上院分立；爱德华二世与理查二世被废。'),
       g('C', 'Black Death (1348) killed a third; famine 1315–1317.', '黑死病（1348年）致三分之一人口死亡；1315—1317年饥荒。')),
    CC(g('C', 'Bullion shortage; cloth exports replaced raw wool.', '金银短缺；毛呢出口取代原毛。'),
       g('B', 'Agincourt (1415) and the conquest of Normandy, lost by 1453.', '阿金库尔之役（1415年）与征服诺曼底，1453年前尽失。'),
       g('B', 'Chancery English; Caxton\'s press at Westminster (1476).', '大法官法庭英语；卡克斯顿于威斯敏斯特之印刷所（1476年）。'), TC,
       g('C', 'Wars of the Roses: kings deposed by magnate factions.', '玫瑰战争：权贵派系废立国王。'), SC),
    CC(g('B', 'Cloth exports through Antwerp; the Muscovy and East India companies.', '经安特卫普出口毛呢；莫斯科公司与东印度公司。'),
       g('B', 'Defeated the Spanish Armada (1588); a royal navy.', '击败西班牙无敌舰队（1588年）；皇家海军。'),
       g('A', 'English Reformation and the Book of Common Prayer; Shakespeare.', '英格兰宗教改革与《公祷书》；莎士比亚。'),
       g('B', 'Race-built galleons; Gilbert\'s De Magnete (1600).', '低艏楼盖伦帆船；吉尔伯特《论磁》（1600年）。'),
       g('A', 'Privy Council, justices of the peace and royal supremacy over the Church.', '枢密院、治安法官与王权对教会之至高地位。'),
       g('B', 'Parish poor relief under the Poor Law of 1601.', '1601年济贫法下之堂区救济。')),
    CC(g('B', 'East India Company; Virginia and New England founded.', '东印度公司；创建弗吉尼亚与新英格兰。'),
       g('C', 'Failed expeditions to Cádiz (1625) and La Rochelle (1627).', '远征加的斯（1625年）与拉罗谢尔（1627年）失败。'),
       g('A', 'King James Bible (1611); Bacon, Donne and Jacobean drama.', '钦定版《圣经》（1611年）；培根、多恩与詹姆斯一世时代戏剧。'),
       g('B', 'Harvey\'s circulation of the blood (1628).', '哈维发现血液循环（1628年）。'),
       g('C', 'Personal Rule (1629–1640) and civil war (1642).', '个人统治（1629—1640年）与内战（1642年）。'), SC),
    CC(g('B', 'Navigation Acts; colonial trade through London.', '航海法；经伦敦之殖民贸易。'),
       g('B', 'Anglo-Dutch wars; took New York (1664).', '英荷战争；夺取纽约（1664年）。'),
       g('A', 'Milton\'s Paradise Lost (1667); the Royal Society.', '弥尔顿《失乐园》（1667年）；皇家学会。'),
       g('A', 'Newton\'s Principia (1687); Boyle and Hooke.', '牛顿《自然哲学的数学原理》（1687年）；波义耳与胡克。'),
       g('B', 'Restoration settlement; exclusion crisis; James II\'s flight (1688).', '复辟安排；排斥危机；詹姆斯二世出逃（1688年）。'),
       g('C', 'Great Plague of London (1665).', '伦敦大瘟疫（1665年）。')),
    CC(g('A', 'Bank of England (1694) and a funded national debt.', '英格兰银行（1694年）与有担保之国债。'),
       g('A', 'Grand Alliance wars; Marlborough\'s victory at Blenheim (1704).', '大同盟战争；马尔伯勒于布伦海姆获胜（1704年）。'),
       g('A', 'Locke\'s Two Treatises (1689) shaped liberal political thought.', '洛克《政府论两篇》（1689年）影响自由主义政治思想。'),
       g('A', 'Newton at the Mint; Savery\'s steam pump (1698).', '牛顿主持铸币局；萨弗里之蒸汽泵（1698年）。'),
       g('A', 'Bill of Rights (1689) and Act of Settlement (1701).', '《权利法案》（1689年）与《王位继承法》（1701年）。'),
       g('C', 'Parish poor relief; recurrent dearth in Ireland.', '堂区济贫；爱尔兰时有饥荒。'))]
RT[CMW] = [
    CC(g('B', 'Navigation Act (1651) against Dutch carrying trade.', '针对荷兰转运贸易之《航海法》（1651年）。'),
       g('A', 'New Model Army conquered Ireland and Scotland; fought the Dutch at sea.', '新模范军征服爱尔兰与苏格兰；与荷兰海战。'),
       g('B', 'Hobbes\'s Leviathan (1651); Milton\'s pamphlets.', '霍布斯《利维坦》（1651年）；弥尔顿之政论小册。'), TC,
       g('C', 'Rump Parliament without a settled constitution.', '无确定宪制之残缺议会。'), SC),
    CC(g('B', 'Colonial trade; Jamaica taken (1655).', '殖民贸易；取牙买加（1655年）。'),
       g('A', 'Took Jamaica and, with France, Dunkirk (1658).', '取牙买加，并与法国合取敦刻尔克（1658年）。'),
       g('B', 'Readmission of the Jews (1656); Milton as Latin secretary.', '重新接纳犹太人（1656年）；弥尔顿任拉丁文秘书。'), TC,
       g('B', 'Instrument of Government; rule of the Major-Generals.', '《政府约法》；少将军政。'), SC),
    CC(g('C', 'Trade disrupted by the political crisis.', '政治危机扰乱贸易。'),
       g('C', 'The army split; Monck\'s march from Scotland.', '军队分裂；蒙克自苏格兰进军。'),
       g('C', 'Pamphlet wars over the constitution.', '围绕宪制之小册子论战。'), TC,
       g('D', 'Rival army juntas and parliaments; no settled government.', '军队集团与议会相争；无稳定政府。'), SC)]
RT[UK] = [
    CC(g('A', 'Bank of England, Atlantic trade and agricultural improvement.', '英格兰银行、大西洋贸易与农业改良。'),
       g('A', 'Seven Years\' War: Quebec (1759), Quiberon Bay, Plassey (1757).', '七年战争：魁北克（1759年）、基伯龙湾、普拉西（1757年）。'),
       g('A', 'Hume, Johnson\'s Dictionary (1755), Handel; the Scottish Enlightenment.', '休谟、约翰逊之《英语词典》（1755年）、亨德尔；苏格兰启蒙运动。'),
       g('A', 'Darby\'s coke smelting (1709), Newcomen engines, Harrison\'s chronometer.', '达比焦炭炼铁（1709年）、纽科门蒸汽机、哈里森航海钟。'),
       g('A', 'Cabinet government under Walpole; parliamentary sovereignty.', '沃波尔时期之内阁政府；议会主权。'),
       g('B', 'Literacy about 60 per cent of men; parish poor relief.', '男子识字率约六成；堂区济贫。')),
    CC(g('A', 'Cotton mills and canals; Smith\'s Wealth of Nations (1776).', '棉纺厂与运河；斯密《国富论》（1776年）。'),
       g('A', 'Lost America but kept naval mastery; Nile (1798).', '失去美洲但保有制海权；尼罗河之役（1798年）。'),
       g('A', 'Smith, Gibbon and Burke shaped European thought.', '斯密、吉本与伯克影响欧洲思想。'),
       g('S', 'Watt\'s engine and Arkwright\'s water frame began the Industrial Revolution.', '瓦特蒸汽机与阿克赖特水力纺纱机开启工业革命。'),
       g('A', 'Pitt\'s ministry; Company rule in India under parliamentary control (1784).', '皮特内阁；议会监督下之东印度公司统治印度（1784年）。'),
       g('B', 'Speenhamland relief; urban squalor of early industry.', '斯皮纳姆兰济贫制；早期工业之城市贫困。')),
    CC(g('A', 'The leading industrial economy; withstood the Continental System.', '首要之工业经济；顶住大陆封锁。'),
       g('S', 'Trafalgar (1805), the Peninsula and Waterloo shaped Europe\'s settlement.', '特拉法尔加（1805年）、半岛战争与滑铁卢决定欧洲格局。'),
       g('A', 'Romantic poetry; Bentham\'s utilitarianism.', '浪漫主义诗歌；边沁之功利主义。'),
       g('A', 'Trevithick\'s locomotive (1804); gas lighting; Maudslay\'s machine tools.', '特里维西克机车（1804年）；煤气照明；莫兹利之机床。'),
       g('A', 'Union with Ireland; wartime income tax (1799).', '与爱尔兰合并；战时所得税（1799年）。'),
       g('B', 'Luddite unrest and wartime dearth; Sunday schools.', '卢德派骚动与战时粮荒；主日学校。')),
    CC(g('S', 'Workshop of the world: the gold standard and London\'s capital markets ordered world trade.', '世界工厂：金本位与伦敦资本市场主导世界贸易。'),
       g('S', 'Royal Navy supremacy and the imperial army projected power on every continent.', '皇家海军称霸海洋，帝国陆军遍布各大洲。'),
       g('S', 'English language, literature and liberal political thought spread worldwide.', '英语、英国文学与自由主义思想传遍世界。'),
       g('S', 'Railways, steam power and the telegraph transformed productivity worldwide.', '铁路、蒸汽动力与电报改变全球生产力。'),
       g('S', 'Anchor: the Westminster parliamentary system and common law were copied across the world.', '锚定：威斯敏斯特议会制与普通法为世界各地效仿。'),
       g('B', 'Anchor: Factory Acts and public-health reform, but the Irish famine (1845–1852) killed about a million.', '锚定：有工厂法与公共卫生改革，但爱尔兰大饥荒（1845—1852年）死者约百万。')),
    CC(g('S', 'City of London financed world trade; the largest overseas investor.', '伦敦金融城为世界贸易融资；最大之海外投资国。'),
       g('S', 'Two-power naval standard; an empire on every continent.', '两强标准之海军；遍布各大洲之帝国。'),
       g('S', 'English, sport and the press spread across the empire and beyond.', '英语、体育与报刊传遍帝国内外。'),
       g('A', 'Parsons\' turbine, Marconi\'s radio work; Germany and America overtook in chemistry.', '帕森斯汽轮机、马可尼无线电；化学领域为德美超越。'),
       g('S', 'Westminster model copied by the dominions and beyond; Parliament Act (1911).', '威斯敏斯特模式为各自治领及他国效仿；议会法（1911年）。'),
       g('A', 'Education Act (1870); old-age pensions (1908); National Insurance (1911).', '教育法（1870年）；养老金（1908年）；国民保险（1911年）。')),
    CC(g('A', 'Mobilised war economy; New York overtook London.', '战时动员经济；纽约超越伦敦。'),
       g('S', 'An empire-wide war effort; victory in 1918 and the mandates.', '举帝国之力参战；1918年获胜并得委任统治地。'),
       g('A', 'War poets; the BBC\'s forerunners; English in diplomacy.', '战争诗人；英国广播公司之前身；英语用于外交。'),
       g('A', 'First tanks (1916) and an independent air force (1918).', '首批坦克（1916年）与独立空军（1918年）。'),
       g('A', 'Coalition war cabinet; votes for women (1918); war in Ireland.', '战时联合内阁；妇女选举权（1918年）；爱尔兰战争。'),
       g('B', 'War deaths and the 1918 influenza; ration controls.', '战争死亡与1918年流感；配给管制。')),
    CC(g('A', 'Imperial preference after the slump; sterling area.', '萧条后之帝国特惠制；英镑区。'),
       g('S', 'Global war 1939–1945: Battle of Britain, the Atlantic, North Africa, Burma.', '1939—1945年全球战争：不列颠之战、大西洋、北非、缅甸。'),
       g('A', 'BBC (1922); Keynes\'s General Theory (1936).', '英国广播公司（1922年）；凯恩斯《通论》（1936年）。'),
       g('A', 'Radar, the jet engine and Colossus; penicillin.', '雷达、喷气发动机与巨人计算机；青霉素。'),
       g('A', 'Stable parliamentary government through the Depression and war.', '萧条与战争中议会政府稳定。'),
       g('B', 'Mass unemployment in the 1930s; Beveridge Report (1942).', '1930年代大规模失业；贝弗里奇报告（1942年）。')),
    CC(g('A', 'Post-war recovery; a leading trading economy despite devaluation.', '战后复苏；虽有贬值仍为主要贸易经济体。'),
       g('A', 'Nuclear power (1952); NATO and the Korean War; Suez failure.', '核国家（1952年）；北约与朝鲜战争；苏伊士失败。'),
       g('A', 'BBC, the Beatles and English literature reached the world.', '英国广播公司、披头士与英国文学传遍世界。'),
       g('A', 'DNA structure (1953), the jet airliner, early computers.', 'DNA结构（1953年）、喷气客机、早期计算机。'),
       g('A', 'Peaceful decolonisation of most colonies; stable cabinet government.', '多数殖民地和平非殖民化；内阁政府稳定。'),
       g('A', 'National Health Service (1948) and the welfare state.', '国民保健署（1948年）与福利国家。')),
    CC(g('A', 'City of London a global financial centre; services economy.', '伦敦金融城为全球金融中心；服务业经济。'),
       g('A', 'Falklands War (1982); a nuclear power in NATO.', '福克兰群岛战争（1982年）；北约中之核国家。'),
       g('A', 'Global reach of British music, broadcasting and universities.', '英国音乐、广播与大学之全球影响。'),
       g('A', 'ARM processors; genomics and pharmaceuticals.', 'ARM处理器；基因组学与制药。'),
       g('A', 'Stable democracy; devolution to Scotland, Wales and Northern Ireland (1999).', '稳定民主；向苏格兰、威尔士与北爱尔兰下放权力（1999年）。'),
       g('A', 'Human Development Index about 0.93 by 2019.', '至2019年人类发展指数约0.93。')),
    CC(g('A', 'Sixth-largest economy; London\'s financial markets.', '世界第六大经济体；伦敦金融市场。'),
       g('A', 'Nuclear power in NATO; support for Ukraine since 2022.', '北约中之核国家；2022年起援助乌克兰。'),
       g('A', 'English-language media, universities and culture worldwide.', '英语媒体、大学与文化遍及世界。'),
       g('A', 'Oxford–AstraZeneca vaccine (2020); a leading research base.', '牛津—阿斯利康疫苗（2020年）；领先之科研基地。'),
       g('A', 'Rule of law and orderly transfers of power under seven prime ministers since 2016.', '法治与2016年以来七位首相间之有序权力交接。'),
       g('A', 'Human Development Index about 0.94 (2023).', '人类发展指数约0.94（2023年）。'))]
RT[IFS] = [CC(g('C', 'Agrarian economy; the Economic War with Britain (1932–1938).', '农业经济；与英国之经济战（1932—1938年）。'),
              g('C', 'Small defence forces; no external war.', '小规模国防军；无对外战争。'),
              g('B', 'Yeats, the Abbey Theatre and the Irish language revival.', '叶芝、阿比剧院与爱尔兰语复兴。'),
              g('C', 'Shannon hydroelectric scheme (1929) in operation.', '香农水电计划（1929年）投入运行。'),
              g('B', 'Peaceful change of government (1932); civil service from the British model.', '和平政府更迭（1932年）；仿英式之文官制度。'), SC)]
RT[IRL] = [
    CC(g('C', 'Neutral and isolated; rationing in the Emergency.', '中立而孤立；“紧急状态”期间配给。'),
       g('C', 'Neutral in the Second World War.', '第二次世界大战中立。'),
       g('B', 'Joyce\'s Finnegans Wake (1939); Irish literature abroad.', '乔伊斯《芬尼根的守灵夜》（1939年）；爱尔兰文学之海外影响。'), TC,
       g('B', 'Constitution of 1937 and stable parliamentary government.', '1937年宪法与稳定之议会政府。'),
       g('C', 'Emigration and rural poverty; tuberculosis.', '移民与乡村贫困；结核病。')),
    CC(g('B', 'Programme for Economic Expansion (1958) and opening to foreign investment.', '经济扩张计划（1958年）与向外资开放。'),
       g('C', 'UN peacekeeping in the Congo and Cyprus.', '参与刚果与塞浦路斯之联合国维和。'),
       g('B', 'Beckett\'s Nobel Prize (1969); Irish music abroad.', '贝克特获诺贝尔奖（1969年）；爱尔兰音乐之海外影响。'), TC,
       g('A', 'Stable parliamentary democracy and independent courts.', '稳定之议会民主与独立司法。'),
       g('B', 'Free secondary education (1967); emigration continued.', '免费中等教育（1967年）；移民持续。')),
    CC(g('A', 'Among the highest incomes per head in the EU; a hub of multinational investment.', '人均收入居欧盟前列；跨国投资枢纽。'),
       g('C', 'Neutral; UN peacekeeping.', '中立；参与联合国维和。'),
       g('B', 'Heaney\'s Nobel Prize (1995); Irish music and literature worldwide.', '希尼获诺贝尔奖（1995年）；爱尔兰音乐与文学遍及世界。'),
       g('B', 'Pharmaceutical and software industries.', '制药与软件产业。'),
       g('A', 'High rule-of-law and democracy indicators; Good Friday Agreement (1998).', '法治与民主指标居高；《贝尔法斯特协议》（1998年）。'),
       g('A', 'Human Development Index about 0.95 (2023), among the top ten.', '人类发展指数约0.95（2023年），居世界前十。'))]
RSRC = {ENG: W + ';' + ENC, CMW: W, UK: W + ';' + GPM, IFS: W + ';' + GIE, IRL: W + ';' + RTE}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
assert 'P00859-04' in PH[UK], PH[UK]                            # the rubric anchor keeps its ID (D2 a)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('phases:', PH)
print('records:', XR, 'administrations:', AD)
