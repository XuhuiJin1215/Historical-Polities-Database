"""S271 — S3-G11-B17: Albania and Ragusa, 1190–1808; the Albanian principalities, the League of Lezhë and the Albanian lords of Arta tested
(standards v1.58; S250 screening, batch plan B17: candidate C084; X1120 deferred from S269). Treats the Principality of Arbanon (P00547) and the
Republic of Ragusa (P00660); adds, by the tests, the Principality of Valona, the Principality of Muzaka (Berat), the Thopia Principality of
Albania, the two Albanian despotates of Arta (Losha and Shpata), the Principality of Gjirokastër, the Principality of Kastrioti (Skanderbeg),
the Principality of Arianiti and the Principality of Dukagjini; the Angevin Kingdom of Albania, the League of Lezhë and the lesser lordships
are recorded. Every ruler row against the English Wikipedia articles (the state and rulers' articles; there is no list article) with the
History Files (after Fine 1994) and Britannica where they reach; re-phasing, dated attributes, codes, per-phase measures, events, the flag
check, relations, a personal union, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S271). Report notes/sessions/2026-11-23-S271-G11-B17.md. Templates: changes/S270_G11_B16.py, changes/S269_G11_B15.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Arbanon's start: 'a' 1204 (the Progoni independent of Byzantium after the sack of Constantinople; Progon an archon with Byzantine titles
     and no external action of his own known, I5 V3; nominal start 1190; Progon's row deleted, Gjin's clipped) | 'b' 1190 as before.
  D2 Ragusa's end: 'a' 1808, with the French occupation of 1806–1808 a final phase (the Senate and rector kept governing under the occupier,
     S265 §3a) | 'b' end 1806 (Lauriston's occupation; nominal end 1808).
  D3 The Angevin Kingdom of Albania (1272–1368): 'a' recorded i1 (a kingdom made by Charles of Anjou's conquest and ruled by his
     captains-general, not a realm that came to share a monarch, §3.2 v1.15) | 'b' a polity in personal union with Naples.
  D4 Skanderbeg's Albania: 'a' the Principality of Kastrioti a polity 1443–1468, the League of Lezhë an alliance of lords (non_polity) |
     'b' the League of Lezhë the polity, 1444–1479 (Skanderbeg, then Lekë Dukagjini).
  D5 The Muzaka of Berat: 'a' one polity c. 1355–1417 counted through the heirs holding Berat | 'b' ends at Andrea II's death and the
     partition among his sons (1372; S128 reading), the sons' lordships recorded.
  D6 Arta and Angelokastron (X1120): 'a' two polities by house, Losha's Arta 1359–1374 and the Shpata despotate 1359–1416 |
     'b' one Albanian despotate 1359–1416 (enwiki's reading: Losha, then Shpata).
  D7 The League lords Gjergj Arianiti and Lekë Dukagjini: 'a' polities (Arianiti 1443–1462; Dukagjini 1446–1479; each with own wars and
     treaties) | 'b' recorded i5_v3 as members of the League.

Run from the repo root:  python changes/S271_G11_B17.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S271')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
ARB, RAG = 'P00547', 'P00660'
BYZ, OTT, HUN, VEN, NAP, NAPT, SER, EPI, IOA, BUL2, ZEB, AUS, FRE, ITN = (
    'P00176', 'P00621', 'P00367', 'P00297', 'P00609', 'P00729', 'P00497', 'P02187', 'P02195', 'P00545', 'P02201', 'P00726', 'P00920', 'P00923')
TAG = ('S3-G11-B17 (S271): ', 'S3-G11-B17（S271）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV = 'monarch', 'regent', 'rival_claimant'
LRD, LADY, PRW, DESP, SEBK, ARCH = ('title.lord_lingzhu', 'title.lady_lingzhu', 'title.prince_wanggong', 'title.despot', 'title.sebastokrator',
                                   'title.archon')

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_albania_b17', 'English Wikipedia, "Principality of Arbanon", "Albanian principalities", "Kingdom of Albania (medieval)", '
        '"Principality of Albania (medieval)", "Thopia family", "Karl Thopia", "Principality of Valona", "Principality of Muzaka", "Despotate of Arta", '
        '"Gjin Bua Shpata", "Peter Losha", "Zenebishi family", "Principality of Kastrioti", "Gjon Kastrioti", "Skanderbeg", "League of Lezhë", '
        '"Arianiti family", "Gjergj Arianiti", "Principality of Dukagjini", "Lekë Dukagjini", "Republic of Ragusa", "Flag of Dubrovnik" and the event '
        'articles (read through the API in the built-in browser, S271)',
        'https://en.wikipedia.org/wiki/Albanian_principalities',
        'Arbanon: Progon archon from 1190, full independence 1204, Demetrius d. 1215/1216, annexed 1256–1257. Angevin Kingdom of Albania 1272, '
        'captains-general at Durrës, Durrës taken by Karl Thopia 1368. Valona: John Komnenos Asen independent after 1355, Balša II 1372–1385, Ottoman '
        '1417. Muzaka: Andrea II 1331–1372, the lands split among his sons 1372, Berat Ottoman 1417. Thopia: Karl 1358/1359–1388, Durrës to Venice '
        '1392. Arta: Achelous 1359, Losha d. 1374, Shpata to 1416 (Carlo I Tocco). Gjirokastër: Gjon Zenebishi c. 1386–1418. Skanderbeg: Krujë '
        '28 November 1443, League of Lezhë 2 March 1444, Gaeta 1451, d. 17 January 1468. Arianiti: revolts 1432–1436, 1443–1462. Dukagjini: Lekë III '
        '1446–1479. Ragusa: Visegrád 27 May 1358, Ottoman tributary 1458, Habsburg protection 1684, French occupation 26 May 1806, abolished 31 January 1808.'),
    HF=('historyfiles_albania_b17', 'The History Files, "Albanian League (Balkans) AD 1444–1479" and "(First) Kingdom of Albania / Duchy of Durazzo '
        'AD 1272–1392" (compiled after J. V. A. Fine, The Late Medieval Balkans, 1994) (read through search extracts, S271)',
        'https://www.historyfiles.co.uk/KingListsEurope/EasternAlbaniaLeague.htm',
        'The death of Dušan (1355) let Albanian nobles set up independent or semi-independent dominions; Skanderbeg signed as dominus Albaniae, '
        'had no authority over the internal affairs of the other lords, and recognised Neapolitan sovereignty at Gaeta while acting independently; '
        'the Angevins were reduced to Durazzo until Karl Thopia took it in 1368.'),
    BR=('britannica_b17', 'Encyclopaedia Britannica, "Skanderbeg" (read through search extracts, S271)', 'https://www.britannica.com/biography/Skanderbeg',
        'Skanderbeg embraced Christianity, reclaimed his family possessions and in 1444 organised a league of Albanian princes over which he was '
        'appointed commander in chief.'),
    LR=('larousse_dubrovnik_b17', 'Larousse, Encyclopédie, "Dubrovnik" (read through search extracts, S271)', 'https://www.larousse.fr/encyclopedie/ville/Dubrovnik/117208',
        'Dubrovnik placed itself, for an annual tribute, under the protection of the Hungarian-Croatian kings until 1526, then of the Ottomans; on 31 January '
        '1808 Marmont suppressed the republic and attached it to the Illyrian Provinces.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = ';'.join((W, LS, HF))
SRC_W = ';'.join((W, LS))
SRC_K = ';'.join((W, LS, HF, BR))
SRC_R = ';'.join((W, LS, LR))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2): the span itself is short', '强制分界（Ph2）：时段本身短暂')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, nen, nzh, sp=X, ep=X, cert=C, src=SRC):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=nen, note_zh=nzh)


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.vlore', 'Valona', '发罗拉', 'Seat of the Principality of Valona (1355–1417)', '发罗拉公国之驻地（1355—1417年）', 'Vlorë', '发罗拉', 'ALB', '40.46666667', '19.48333333', 'Q159610'),
        ('place.berat', 'Berat', '培拉特', 'Seat of the Muzaka lords', '穆扎卡家族领主之驻地', 'Berat', '培拉特', 'ALB', '40.70222222', '19.95833333', 'Q170244'),
        ('place.angelokastro', 'Angelokastron', '安格洛卡斯特隆', 'Seat of Gjin Bua Shpata before he took Arta (1374) (hand point)', '金·布阿·什帕塔取阿尔塔（1374年）前之驻地（手点）',
         'Angelokastro, Aetolia-Acarnania', '埃托利亚-阿卡纳尼亚之安格洛卡斯特罗', 'GRC', '38.5658', '21.2858', 'Q2466281'),
        ('place.gjirokaster', 'Argyrokastron', '阿尔吉罗卡斯特隆', 'Seat of Gjon Zenebishi (hand point)', '金·泽内比希之驻地（手点）', 'Gjirokastër', '吉罗卡斯特', 'ALB', '40.0758', '20.1389', 'Q173690'),
        ('place.shpat', 'Shpat', '什帕特', 'Highland of the upper Shkumbin, centre of the Arianiti lands (hand point)', '什昆宾河上游高地，阿里亚尼蒂家族领地之中心（手点）',
         'Shpat, Elbasan', '爱尔巴桑之什帕特', 'ALB', '41.0167', '20.0167', 'Q7503344'),
        ('place.dagnum', 'Dagnum', '达格努姆', 'Fortress on the Drin in Zadrima, contested by the Zaharia, Venice and Lekë Dukagjini (hand point)', '扎德里马之德林河畔要塞，扎哈里亚家族、威尼斯与莱卡·杜卡吉尼相争之地（手点）',
         'Shirgj', '希尔吉', 'ALB', '41.9772', '19.6214', 'Q3338715')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for pl, lat, lon, q, why in [('place.kruje', '41.51083333', '19.7925', 'Q194164', 'Krujë'), ('place.durres', '41.31333333', '19.44583333', 'Q83285', 'Durrës'),
                             ('place.ragusa', '42.64027778', '18.10833333', 'Q1722', 'Dubrovnik')]:
    d.set_term('places', pl, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason=f'coordinates and QID from the enwiki API "{why}" (S271)')
d.set_term('places', 'place.arta', wikidata='Q208573', source=W, reason='QID from the enwiki API "Arta, Greece" (S271)')

# ------------------------------------------------------------------ 1. the legacy polities: spans, gaps and re-phasing
PH = {}
# --- Arbanon (P00547): start 1204 (D1 a)
assert [(s['start'], s['end']) for s in d.spans(ARB)] == [('1190', '1216')]
d.set_polity(ARB, source=SRC_W, enwiki='Principality of Arbanon', wikidata='Q2454379', present_day_codes='ALB',
             founder_en='Progon', founder_zh='普罗贡')
d.set_span(ARB, 1, start=1204, start_precision=X, end_precision=CI, certainty=PR, source=SRC_W,
           note_en=TAG[0] + 'The principality of the Progoni around Krujë, between Shkodër, Prizren, Ohrid and Durrës at its height. Counted from 1204 (D1 a), when '
           'the sack of Constantinople left the Progoni fully independent (enwiki): Demetrius made a treaty with Ragusa (1209), negotiated with Innocent III '
           'as princeps Arbanorum against Venice, defeated Đorđe Nemanjić of Zeta, Venice\'s vassal, and married Komnena Nemanjić (I1, V3). Ends with his death '
           '(1215 or 1216) and Michael I Komnenos Doukas\'s conquest of Krujë; Gregory Kamonas and Golem then held Arbanon under Epirus, Bulgaria and Nicaea '
           'until Akropolites annexed it (1256–1257; recorded). Nominal start: 1190 (Progon, archon of Krujë with Byzantine titles and no recorded external '
           'action of his own; D1 b).',
           note_zh=TAG[1] + '克鲁亚一带普罗贡尼家族之公国，极盛时介于斯库台、普里兹伦、奥赫里德与都拉斯之间。自1204年起算（D1 a），君士坦丁堡之劫使普罗贡尼家族完全独立（英文维基）：'
           '德米特里与拉古萨订约（1209年），以“阿尔巴尼亚人之亲王”名义与英诺森三世交涉以抗威尼斯，击败威尼斯之封臣、泽塔之久尔杰·内马尼亚，并娶科穆宁娜·内马尼亚（I1，V3）。'
           '其卒（1215或1216年）、米海尔一世·科穆宁·杜卡斯取克鲁亚而止；此后格雷戈里·卡莫纳斯与戈莱姆在伊庇鲁斯、保加利亚与尼西亚之下据有阿尔巴农，至阿克罗波利特斯并之（1256—1257年；另行记录）。'
           '名义起始：1190年（普罗贡，克鲁亚之执政官，持拜占庭头衔，未见其自主对外行动之记载；D1 b）。')
PH[ARB] = d.rephase(ARB, [
    P(1204, 1216, 'Gjin and Demetrius Progoni', '金与德米特里·普罗贡尼',
      'From full independence after the sack of Constantinople (1204): Demetrius\'s treaty with Ragusa (1209), his correspondence with Innocent III, the war '
      'with Đorđe Nemanjić and the Venetian-Epirote pact over the Shkumbin (1210–1212), the Gëziq foundation, until his death and the Epirote conquest (1216).',
      '自君士坦丁堡之劫后完全独立（1204年）起：德米特里与拉古萨订约（1209年），与英诺森三世通信，与久尔杰·内马尼亚之战及威尼斯—伊庇鲁斯关于什昆宾河之约（1210—1212年），'
      '格齐克教堂之创建，至其卒与伊庇鲁斯之征服（1216年）止。')],
    source=SRC_W, reason='re-phased (§1a); start moved to 1204 (D1 a)')

# --- the Republic of Ragusa (P00660): 1358–1808 kept (D2 a), re-phased 3 -> 6
assert [(s['start'], s['end']) for s in d.spans(RAG)] == [('1358', '1808')]
d.set_polity(RAG, source=SRC_R, enwiki='Republic of Ragusa', wikidata='Q208169', present_day_codes='HRV;BIH;MNE')
d.set_span(RAG, 1, start_precision=X, end_precision=X, certainty=C, source=SRC_R,
           note_en=TAG[0] + 'The aristocratic republic of Ragusa (Dubrovnik). From the agreement of Visegrád (27 May 1358), after the Treaty of Zadar ended Venetian '
           'rule: the city recognised Louis I of Hungary but chose its own rector from its Major Council and made its own wars and treaties (Bosnia 1403–1404, '
           'the herceg 1451–1454) (I1, V3). Tribute to the Ottomans from 1458 and Habsburg protection from 1684 left its government, diplomacy and neutral '
           'flag in place (I5, the Rus reading; standards §7b D3 names it). General Lauriston occupied the city on 26 May 1806; the Senate and rector kept '
           'governing under the occupier (a phase, D2 a; S265 §3a) until Marshal Marmont abolished the republic on 31 January 1808. Before 1358: Venetian '
           'counts (1205–1358; an administration) and the Byzantine-era commune (recorded).',
           note_zh=TAG[1] + '拉古萨（杜布罗夫尼克）贵族共和国。扎达尔条约终结威尼斯统治后，自维舍格勒协定（1358年5月27日）起算：该城承认匈牙利之路易一世，而由其大议会自选总督，'
           '并自行作战与订约（1403—1404年对波斯尼亚，1451—1454年对黑塞格）（I1，V3）。1458年起向奥斯曼纳贡、1684年起受哈布斯堡保护，其政府、外交与中立旗帜依旧（I5，罗斯解读；'
           '标准§7b D3点名之）。1806年5月26日洛里斯东将军占领该城；元老院与总督在占领者之下继续施政（阶段，D2 a；S265 §3a），至1808年1月31日马尔蒙元帅废除共和国。'
           '1358年以前：威尼斯所派伯爵（1205—1358年；作为管辖地记录）及拜占庭时期之公社（另行记录）。')
PH[RAG] = d.rephase(RAG, [
    P(1358, 1458, 'Under Hungarian protection', '匈牙利保护之下',
      'From Visegrád (1358): the rector chosen in Ragusa, the name Respublica Ragusina (1385), the Primorje bought from Bosnia (1399), the war with Bosnia '
      '(1403–1404), Konavle (1419–1426), the caravan trade with Bosnia and Serbia and the herceg\'s war (1451–1454), until the Ottoman tribute treaty (1458).',
      '自维舍格勒协定（1358年）起：总督于拉古萨自选，始称拉古萨共和国（1385年），自波斯尼亚购入沿海地带（1399年），与波斯尼亚之战（1403—1404年），科纳夫莱（1419—1426年），'
      '对波斯尼亚与塞尔维亚之商队贸易及黑塞格之战（1451—1454年），至与奥斯曼订纳贡约（1458年）止。'),
    P(1458, 1526, 'Between Buda and the Porte', '布达与高门之间',
      'From the treaty making Ragusa an Ottoman tributary (1458; Ph2 d): the tribute fixed at 12,500 ducats (1481), the Black Sea and Levant privileges, the '
      'French consulates (1497, 1502), until Mohács ended the Hungarian protection (1526).',
      '自使拉古萨成为奥斯曼纳贡国之条约（1458年；Ph2 d）起：岁贡定为12,500杜卡特（1481年），黑海与黎凡特之特权，法国领事馆（1497、1502年），至莫哈奇之战终结匈牙利保护（1526年）止。'),
    P(1526, 1667, 'The Ottoman tributary after Mohács', '莫哈奇之战后之奥斯曼纳贡国',
      'From Mohács (1526): the Ottoman protection alone, the colony at São Brás in Goa, the merchant fleet in Spanish service, the literature of Držić and '
      'Gundulić, until the earthquake (1667).',
      '自莫哈奇之战（1526年）起：唯受奥斯曼保护，果阿之圣布拉斯殖民点，为西班牙效力之商船队，德尔日奇与贡杜利奇之文学，至地震（1667年）止。'),
    P(1667, 1684, 'The earthquake and Kara Mustafa', '地震与卡拉·穆斯塔法',
      'From the earthquake of 6 April 1667, which killed the rector and about 3,000 people and levelled the city: the rebuilding, Kara Mustafa\'s threat of '
      'annexation and Marin Caboga\'s embassy (1677), until the renewed Hungarian protection under Leopold I (1684).',
      '自1667年4月6日之地震起，其致总督及约三千人死亡、城市夷为平地：重建，卡拉·穆斯塔法之吞并威胁与马林·卡博加之出使（1677年），至利奥波德一世下重订匈牙利保护（1684年）止。'),
    P(1684, 1806, 'Neutrality under two protectors', '两重保护下之中立',
      'From the renewed protection of the Habsburgs as kings of Hungary (1684; Ph2 d) beside the Ottoman: Karlowitz and the corridors of Neum and Sutorina (1699), '
      'neutrality in the 18th-century wars, the consulates in over eighty ports and the shipping boom of the French wars, until the French occupation (1806).',
      '自重订哈布斯堡（以匈牙利国王身份）之保护（1684年；Ph2 d）而与奥斯曼并存起：卡尔洛夫奇条约与内乌姆、苏托里纳走廊（1699年），十八世纪诸战中之中立，'
      '八十余港之领事馆与法国战争期间之航运繁荣，至法国占领（1806年）止。'),
    P(1806, 1808, 'Under French occupation', '法国占领之下',
      'From Lauriston\'s occupation (26 May 1806; Ph2 d, D2 a): the Russian and Montenegrin siege, the Senate governing under French command, Tilsit (1807), until '
      'Marmont\'s abolition of the republic (31 January 1808).',
      '自洛里斯东占领（1806年5月26日；Ph2 d，D2 a）起：俄国与黑山之围攻，元老院在法军节制下施政，提尔西特条约（1807年），至马尔蒙废除共和国（1808年1月31日）止。',
      short=('a mandatory boundary (Ph2 d): the French occupation before the abolition', '强制分界（Ph2 d）：废除前之法国占领'))],
    source=SRC_R, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 2. adds, in era order (screening C084; X1120 re-tested)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields=dict(region_id=SE, evidence_tier='A', **fields), spans=spans, phases=phases, ratings={}, source=src, reason_en=why)

VAL = ADD(dict(name_en='Principality of Valona', name_zh='发罗拉公国', present_day_codes='ALB', founder_en='John Komnenos Asen', founder_zh='约翰·科穆宁·阿森',
               wikidata='Q7245121', enwiki='Principality of Valona'),
          [SP(1355, 1417, TAG[0] + 'Added (screening C084): Valona, Kanina and their hinterland. Stefan Dušan gave the region (taken 1345/1346) to his '
              'brother-in-law John Komnenos Asen as despot; after Dušan\'s death (1355) John ruled on his own as heir of the Epirote despots, a Venetian '
              'citizen trading with Venice and Ragusa (I1). Alexander Komnenos Asen followed (1363); Balša II of Zeta took the lordship as the dowry of '
              'Comita Muzaka (1372) and held it with Zeta from 1378 (a personal union) until his death at Savra (1385); Comita and her daughter Rugina, '
              'then Rugina\'s husband Mrkša Žarković, kept it, repeatedly offering it to Venice, until the Ottomans took Valona (1417) (V3: the offers to '
              'Venice, Balša II\'s wars).',
              TAG[1] + '新增（筛选C084）：发罗拉、卡尼纳及其腹地。斯特凡·杜尚以所取之地（1345/1346年）授其内兄约翰·科穆宁·阿森为专制君主；杜尚卒（1355年）后约翰以伊庇鲁斯专制君主之继承者自主统治，'
              '为威尼斯公民，与威尼斯及拉古萨通商（I1）。亚历山大·科穆宁·阿森继之（1363年）；泽塔之巴尔沙二世以科米塔·穆扎卡之嫁妆取得该领地（1372年），1378年起兼领泽塔（君合），'
              '至阵亡于萨夫拉（1385年）；科米塔及其女鲁吉娜，继为鲁吉娜之夫姆尔克沙·扎尔科维奇据之，屡欲献于威尼斯，至奥斯曼取发罗拉（1417年）（V3：献地威尼斯之议，巴尔沙二世之战）。',
              cert=PR, src=SRC)],
          [P(1355, 1372, 'John and Alexander Komnenos Asen', '约翰与亚历山大·科穆宁·阿森',
             'From John Komnenos Asen\'s independence at Dušan\'s death (1355): the Byzantine-style court, the Venetian and Ragusan trade and citizenships, Alexander '
             '(1363), until Balša II took the lordship (1372).',
             '自杜尚卒时约翰·科穆宁·阿森自主（1355年）起：拜占庭式宫廷，与威尼斯及拉古萨之贸易与公民身份，亚历山大（1363年），至巴尔沙二世取该领地（1372年）止。'),
           P(1372, 1385, 'Balša II', '巴尔沙二世',
             'From Balša II\'s marriage to Comita Muzaka (1372; Ph2 b): the union with Zeta (1378), Durazzo taken and the title Duke of Albania, until his death at Savra (1385).',
             '自巴尔沙二世娶科米塔·穆扎卡（1372年；Ph2 b）起：与泽塔君合（1378年），取都拉佐并称阿尔巴尼亚公爵，至其阵亡于萨夫拉（1385年）止。'),
           P(1385, 1417, 'Comita, Rugina and Mrkša Žarković', '科米塔、鲁吉娜与姆尔克沙·扎尔科维奇',
             'From Balša II\'s death (1385): Comita and Rugina confined to Valona, Kanina and Himara, the offers to Venice (1386, 1393, 1395), Mrkša Žarković (1396), '
             'until the Ottoman conquest (1417).',
             '自巴尔沙二世卒（1385年）起：科米塔与鲁吉娜仅据发罗拉、卡尼纳与希马拉，屡次献地威尼斯之议（1386、1393、1395年），姆尔克沙·扎尔科维奇（1396年），至奥斯曼征服（1417年）止。')],
          SRC, 'S271: the Principality of Valona (1355–1417), screening C084')
MUZ = ADD(dict(name_en='Principality of Muzaka', name_zh='穆扎卡公国', present_day_codes='ALB;GRC;MKD', founder_en='Andrea II Muzaka', founder_zh='安德烈亚二世·穆扎卡',
               wikidata='Q1483451', enwiki='Principality of Muzaka'),
          [SP(1355, 1417, TAG[0] + 'Added (screening C084, D5 a): the lordship of the Muzaka at Berat and in Myzeqe. Andrea II Muzaka, despot of the Angevin Kingdom '
              'of Albania and a Byzantine despot, took Berat back from the Serbs (1350) and after Dušan\'s death (1355) ruled on his own from the Adriatic to Korçë '
              'and Kastoria, fighting the Serbian lords (Pelister) and Karl Thopia (I1, V3). At his death (1372) his lands were divided among his sons; Teodor II '
              'held Berat and Myzeqe (killed at Kosovo, 1389), the Ottomans held Berat for some years, and Teodor III recovered it (1396), fought Niketa Thopia (1411) '
              'and lost it to the Ottomans (1417). The line is counted through the heirs who held Berat (D5 a); the division of 1372 and the Ottoman years at Berat '
              'are reported differently by enwiki\'s articles, hence `disputed`.',
              TAG[1] + '新增（筛选C084，D5 a）：穆扎卡家族于培拉特与米泽凯之领地。安德烈亚二世·穆扎卡，安茹阿尔巴尼亚王国之专制君主兼拜占庭专制君主，自塞尔维亚人手中收复培拉特（1350年），'
              '杜尚卒（1355年）后自亚得里亚海至科尔察与卡斯托里亚自主统治，与塞尔维亚诸领主（佩利斯特尔）及卡尔·托皮亚交战（I1，V3）。其卒（1372年）时领地分予诸子；特奥多尔二世据培拉特与米泽凯'
              '（1389年战死于科索沃），奥斯曼据培拉特数年，特奥多尔三世收复之（1396年），与尼基塔·托皮亚交战（1411年），终失于奥斯曼（1417年）。依据有培拉特之继承者计其世系（D5 a）；'
              '1372年之分割与奥斯曼据培拉特之年份，英文维基诸条目所载不一，故为“有争议”。', sp=CI, cert=DI, src=SRC_W)],
          [P(1355, 1372, 'Andrea II Muzaka', '安德烈亚二世·穆扎卡',
             'From Dušan\'s death (c. 1355): Korçë and Devoll, Vlorë and Kanina, Kastoria (1370), the victories over the Serbian lords at Pelister, the despot\'s title, '
             'the wars with Karl Thopia, until his death and the division of his lands (1372).',
             '自杜尚卒（约1355年）起：科尔察与德沃尔，发罗拉与卡尼纳，卡斯托里亚（1370年），于佩利斯特尔胜塞尔维亚诸领主，专制君主称号，与卡尔·托皮亚之战，至其卒及领地分割（1372年）止。'),
           P(1372, 1417, 'The lords of Berat', '培拉特诸领主',
             'From the division among Andrea II\'s sons (1372; Ph2 c): Teodor II at Berat, Savra (1385) and Kosovo (1389), the Ottoman years at Berat, Teodor III (1396) '
             'and his war with Niketa Thopia (1411), until the Ottoman conquest (1417).',
             '自安德烈亚二世诸子分地（1372年；Ph2 c）起：特奥多尔二世据培拉特，萨夫拉（1385年）与科索沃（1389年）之战，奥斯曼据培拉特之年，特奥多尔三世（1396年）及其与尼基塔·托皮亚之战（1411年），'
             '至奥斯曼征服（1417年）止。')],
          SRC_W, 'S271: the Principality of Muzaka (c. 1355–1417), screening C084, D5 a')
TOP = ADD(dict(name_en='Principality of Albania', name_zh='阿尔巴尼亚公国', qualifier_en='Thopia', qualifier_zh='托皮亚家族', present_day_codes='ALB',
               founder_en='Karl Thopia', founder_zh='卡尔·托皮亚', wikidata='Q865584', enwiki='Principality of Albania (medieval)',
               note_en='The qualifier separates it from the Principality of Albania of 1914 (P01065).', note_zh='限定语以别于1914年之阿尔巴尼亚公国（P01065）。'),
          [SP(1358, 1392, TAG[0] + 'Added (screening C084): the principality of the Thopia between the Mat and the Shkumbin. Karl Thopia, grandson of King Robert '
              'of Naples through his mother, led the Albanians after Dušan\'s death, besieged Angevin Durrës (1362–1363), took Krujë and then Durrës (1368), was '
              'recognised by Venice and styled Prince of Albania, took the Muzaka lands to the Seman (c. 1370), lost Durrës to Louis of Évreux (1376–1383) and to '
              'Balša II (1385), recovered it with Ottoman help at Savra, and allied with Venice (1386) (I1, V3). His son Gjergj, ill and pressed by the Balšići '
              'and the Ottomans, surrendered Durrës to Venice and died (1392); his sister\'s and half-brother\'s lordships to 1415 are recorded.',
              TAG[1] + '新增（筛选C084）：托皮亚家族介于马特河与什昆宾河之间之公国。卡尔·托皮亚，其母系为那不勒斯国王罗贝尔之外孙，杜尚卒后率阿尔巴尼亚人，围攻安茹之都拉斯（1362—1363年），'
              '取克鲁亚继取都拉斯（1368年），获威尼斯承认并称阿尔巴尼亚亲王，取穆扎卡家族之地至塞曼河（约1370年），失都拉斯于埃夫勒之路易（1376—1383年）及巴尔沙二世（1385年），'
              '借奥斯曼之助于萨夫拉收复，并与威尼斯结盟（1386年）（I1，V3）。其子久尔吉患病，受巴尔希奇家族与奥斯曼之逼，以都拉斯献威尼斯而卒（1392年）；其姊妹与异母兄弟至1415年之领地另行记录。',
              sp=CI, cert=PR, src=SRC)],
          [P(1358, 1368, 'Karl Thopia before Durrës', '取都拉斯前之卡尔·托皮亚',
             'From Karl\'s rising after Dušan\'s death (c. 1358): the Achelous (1359), the war with the Balšići (1363–1366), the siege of Durrës (1362–1363), Krujë, until '
             'he took Durrës (1368).',
             '自杜尚卒后卡尔起事（约1358年）起：阿谢洛奥斯河之战（1359年），与巴尔希奇家族之战（1363—1366年），围攻都拉斯（1362—1363年），克鲁亚，至其取都拉斯（1368年）止。'),
           P(1368, 1392, 'The prince at Durrës', '都拉斯之亲王',
             'From the capture of Durrës (1368; Ph3: the Angevin capital taken): the Muzaka lands to the Seman, Louis of Évreux\'s Durrës (1376–1383), Savra (1385), the '
             'Venetian alliance (1386), Gjergj (1388), until Durrës passed to Venice (1392).',
             '自取都拉斯（1368年；Ph3：取安茹之都）起：取穆扎卡之地至塞曼河，埃夫勒之路易据都拉斯（1376—1383年），萨夫拉之战（1385年），与威尼斯结盟（1386年），久尔吉（1388年），'
             '至都拉斯归威尼斯（1392年）止。')],
          SRC, 'S271: the Thopia Principality of Albania (c. 1358–1392), screening C084')
LOS = ADD(dict(name_en='Despotate of Arta', name_zh='阿尔塔专制国', qualifier_en='Losha', qualifier_zh='洛沙家族', present_day_codes='GRC',
               founder_en='Pjetër Losha', founder_zh='佩特·洛沙',
               note_en='No enwiki article of its own: "Despotate of Arta" covers both houses (D6 a separates them); the qualifier names the house.',
               note_zh='英文维基无其专条：“阿尔塔专制国”兼述两家（D6 a将其分开）；限定语注明家族。'),
          [SP(1359, 1374, TAG[0] + 'Added (X1120 re-tested, D6 a): the Albanian clans (the Losha, Mazaraki and Malakasioi) who overran Epirus and Acarnania '
              '(1358) and killed Despot Nikephoros II at the Achelous (1359) set up two lordships. Pjetër Losha ruled Arta, Rogoi and Amphilochia; Simeon Uroš, '
              'unable to rule them, left him the land with the title of despot (1360; nominal overlordship). His clans blockaded Ioannina against Thomas '
              'Preljubović (1367–1370) until a truce sealed by a betrothal (I1, V3). Ends with his death of the plague (1374), when Gjin Bua Shpata took Arta.',
              TAG[1] + '新增（X1120再检验，D6 a）：横扫伊庇鲁斯与阿卡纳尼亚（1358年）、于阿谢洛奥斯河杀专制君主尼基弗鲁斯二世（1359年）之阿尔巴尼亚诸氏族（洛沙、马扎拉基与马拉卡西）建立两处领地。'
              '佩特·洛沙据阿尔塔、罗戈伊与安菲洛基亚；西美昂·乌罗什无力统治之，乃以其地及专制君主称号予之（1360年；名义宗主权）。其诸氏族封锁约阿尼纳以抗托马斯·普雷柳博维奇（1367—1370年），'
              '以订婚缔结休战（I1，V3）。1374年其死于瘟疫、金·布阿·什帕塔取阿尔塔而止。', cert=PR, src=SRC_W)],
          [P(1359, 1374, 'Pjetër Losha', '佩特·洛沙',
             'From the Achelous (1359): the despot\'s title from Simeon Uroš (1360), the blockade of Ioannina (1367–1370) and the betrothal truce, until Losha\'s death (1374).',
             '自阿谢洛奥斯河之战（1359年）起：获西美昂·乌罗什所授专制君主称号（1360年），封锁约阿尼纳（1367—1370年）与订婚休战，至洛沙卒（1374年）止。')],
          SRC_W, 'S271: the Despotate of Arta of Pjetër Losha (1359–1374), X1120 re-tested, D6 a')
SHP = ADD(dict(name_en='Despotate of Arta', name_zh='阿尔塔专制国', qualifier_en='Shpata', qualifier_zh='什帕塔家族', present_day_codes='GRC',
               founder_en='Gjin Bua Shpata', founder_zh='金·布阿·什帕塔', wikidata='Q2331954', enwiki='Despotate of Arta'),
          [SP(1359, 1416, TAG[0] + 'Added (X1120 re-tested, D6 a): the despotate of the Shpata, from Angelokastron and Aetolia, which Gjin Bua Shpata held after the '
              'Achelous (1359) with the title of despot from Simeon Uroš; at Losha\'s death he took Arta (1374), besieged Ioannina (1375, 1379, 1384–1389), took '
              'Naupaktos (1376/1377, again by 1380) and captured the Hospitaller Grand Master Heredia (1378), ruling from the Gulf of Corinth to the Acheron (I1, V3). '
              'After his death (1399) Sgouros, Muriq and Yaqub Shpata fought Esau de\' Buondelmonti, Venice and Carlo I Tocco, who killed Muriq (1414 or 1415), '
              'defeated Yaqub and took Arta (1416).',
              TAG[1] + '新增（X1120再检验，D6 a）：什帕塔家族之专制国，起于安格洛卡斯特隆与埃托利亚，金·布阿·什帕塔于阿谢洛奥斯河之战（1359年）后据之，受西美昂·乌罗什所授专制君主称号；'
              '洛沙卒时取阿尔塔（1374年），围攻约阿尼纳（1375、1379、1384—1389年），取纳夫帕克托斯（1376/1377年，1380年前复取），俘医院骑士团大团长埃雷迪亚（1378年），'
              '自科林斯湾至阿刻戎河皆归其统治（I1，V3）。其卒（1399年）后斯古罗斯、穆里克与雅库布·什帕塔与埃绍·德布翁德尔蒙蒂、威尼斯及卡洛一世·托科交战；托科杀穆里克（1414或1415年），'
              '败雅库布并取阿尔塔（1416年）。', cert=PR, src=SRC_W)],
          [P(1359, 1374, 'Gjin Bua Shpata at Angelokastron', '安格洛卡斯特隆之金·布阿·什帕塔',
             'From the Achelous (1359): Aetolia and Acarnania held from Angelokastron, the despot\'s title (c. 1360), until Shpata took Arta (1374).',
             '自阿谢洛奥斯河之战（1359年）起：以安格洛卡斯特隆据埃托利亚与阿卡纳尼亚，专制君主称号（约1360年），至什帕塔取阿尔塔（1374年）止。'),
           P(1374, 1399, 'Gjin Bua Shpata at Arta', '阿尔塔之金·布阿·什帕塔',
             'From the taking of Arta (1374; Ph3: Losha\'s lands joined): the sieges of Ioannina, Naupaktos and the capture of Heredia (1378), the marriage of his '
             'daughter to Esau (1396), until his death (1399).',
             '自取阿尔塔（1374年；Ph3：并入洛沙之地）起：围攻约阿尼纳，纳夫帕克托斯与俘获埃雷迪亚（1378年），其女嫁埃绍（1396年），至其卒（1399年）止。'),
           P(1399, 1416, 'The last Shpata', '末代什帕塔家族',
             'From Gjin\'s death (1399): the family\'s civil wars, Sgouros and Muriq, the wars with Ioannina, Venice and Carlo I Tocco, Muriq\'s victory (1412) and death, '
             'until Tocco took Arta from Yaqub (1416).',
             '自金卒（1399年）起：家族内战，斯古罗斯与穆里克，与约阿尼纳、威尼斯及卡洛一世·托科之战，穆里克之胜（1412年）与其死，至托科自雅库布手中取阿尔塔（1416年）止。')],
          SRC_W, 'S271: the Despotate of Arta of the Shpata (1359–1416), X1120 re-tested, D6 a')
ZEN = ADD(dict(name_en='Principality of Gjirokastër', name_zh='吉罗卡斯特公国', present_day_codes='ALB;GRC', founder_en='Gjon Zenebishi', founder_zh='金·泽内比希',
               note_en='No enwiki article on the state (enwiki "Zenebishi family" is a family article; the name is the section heading of "Albanian principalities").',
               note_zh='英文维基无该国条目（“泽内比希家族”为家族条目；名称取自“阿尔巴尼亚诸公国”之章节标题）。'),
          [SP(1386, 1418, TAG[0] + 'Added (screening C084): the lordship of Gjon Zenebishi, sebastokrator, at Argyrokastron (Gjirokastër). The Zenebishi held Vagenetia '
              'from the 1340s; Gjon, prefect of Vagenetia (1380), ruled on his own from about 1386, raided the lands of Arta and Ioannina, routed Esau de\' '
              'Buondelmonti at Mesopotamos (1399) and held him captive, and lost coastal land to Venice in the Ottoman interregnum (I1, V3). The Ottomans drove him '
              'to Corfu (c. 1414); recalled by a rising of the mountain tribes (1416) and backed by Venice, he was driven out again and died at Corfu (1418). His son '
              'Thopia held Gjirokastër as an Ottoman vassal to 1434 (recorded).',
              TAG[1] + '新增（筛选C084）：至尊者金·泽内比希于阿尔吉罗卡斯特隆（吉罗卡斯特）之领地。泽内比希家族自1340年代据瓦格内蒂亚；金为瓦格内蒂亚长官（1380年），约1386年起自主统治，'
              '侵掠阿尔塔与约阿尼纳之地，于美索不达莫斯击溃埃绍·德布翁德尔蒙蒂（1399年）并俘之，奥斯曼空位期间失沿海之地于威尼斯（I1，V3）。奥斯曼逐之至科孚（约1414年）；'
              '山地部落起事召其返回（1416年），得威尼斯之助，复被逐，卒于科孚（1418年）。其子托皮亚以奥斯曼藩属据吉罗卡斯特至1434年（另行记录）。',
              sp=CI, cert=PR, src=SRC_W)],
          [P(1386, 1418, 'Gjon Zenebishi', '金·泽内比希',
             'From Gjon\'s own rule at Gjirokastër (c. 1386): the raids on Arta and Ioannina, Mesopotamos (1399), the losses to Venice, the Ottoman expulsion (c. 1414), '
             'the return of 1416, until his death at Corfu (1418).',
             '自金于吉罗卡斯特自主统治（约1386年）起：侵掠阿尔塔与约阿尼纳，美索不达莫斯之战（1399年），失地于威尼斯，被奥斯曼驱逐（约1414年），1416年之返回，至其卒于科孚（1418年）止。')],
          SRC_W, 'S271: the Principality of Gjirokastër (c. 1386–1418), screening C084')
KAS = ADD(dict(name_en='Principality of Kastrioti', name_zh='卡斯特里奥蒂公国', present_day_codes='ALB;MKD', founder_en='Skanderbeg', founder_zh='斯坎德培',
               wikidata='Q1353404', enwiki='Principality of Kastrioti'),
          [SP(1443, 1468, TAG[0] + 'Added (screening C084, D4 a): Skanderbeg\'s Albania. Gjergj Kastrioti, Ottoman sanjakbey and son of Gjon Kastrioti (an Ottoman and '
              'Venetian vassal, recorded), deserted at Niš and took Krujë (28 November 1443); at Lezhë (2 March 1444) the Albanian lords made him captain of their '
              'league, each keeping his own domain. He won at Torvioll (1444), fought Venice (1447–1448) and signed the peace of 1448, held Krujë against the '
              'sieges of 1450, 1466 and 1467, recognised Alfonso V of Naples as his sovereign at Gaeta (1451) while acting on his own, campaigned for Ferdinand I '
              'in Italy (1460–1461) and made truces with Mehmed II (1463) (I1, V3; Britannica, History Files). Ends with his death at Lezhë (17 January 1468), after '
              'which his widow and son gave Krujë to Venice. The league is recorded as an alliance (non_polity; D4 b).',
              TAG[1] + '新增（筛选C084，D4 a）：斯坎德培之阿尔巴尼亚。久尔吉·卡斯特里奥蒂，奥斯曼桑贾克贝伊、金·卡斯特里奥蒂（奥斯曼与威尼斯之藩属，另行记录）之子，于尼什倒戈并取克鲁亚'
              '（1443年11月28日）；于莱什（1444年3月2日）阿尔巴尼亚诸领主推其为同盟统帅，各保己地。其胜于托尔维奥尔（1444年），与威尼斯交战（1447—1448年）并订1448年和约，'
              '守克鲁亚以抗1450、1466与1467年之围，于加埃塔承认那不勒斯之阿方索五世为宗主（1451年）而自主行事，为费迪南多一世出征意大利（1460—1461年），并与穆罕默德二世休战（1463年）'
              '（I1，V3；不列颠百科，History Files）。1468年1月17日其卒于莱什而止，此后其遗孀与子以克鲁亚予威尼斯。该同盟作为联盟另行记录（非政权；D4 b）。', src=SRC_K)],
          [P(1443, 1451, 'Skanderbeg and the League of Lezhë', '斯坎德培与莱什同盟',
             'From the taking of Krujë (1443): the assembly of Lezhë (1444), Torvioll, Otonetë and Mokra, the war with Venice (1447–1448), Svetigrad, the first siege '
             'of Krujë (1450), until the Treaty of Gaeta (1451).',
             '自取克鲁亚（1443年）起：莱什大会（1444年），托尔维奥尔、奥托内泰与莫克拉之战，与威尼斯之战（1447—1448年），斯韦蒂格拉德，第一次克鲁亚之围（1450年），至加埃塔条约（1451年）止。'),
           P(1451, 1468, 'Skanderbeg under Neapolitan suzerainty', '那不勒斯宗主下之斯坎德培',
             'From the Treaty of Gaeta (1451; Ph2 d): Neapolitan troops at Krujë, Berat (1455), Albulena (1457), the Italian campaign (1460–1461), the truce of 1463, '
             'the sieges of 1466 and 1467, until his death (1468).',
             '自加埃塔条约（1451年；Ph2 d）起：那不勒斯军驻克鲁亚，培拉特（1455年），阿尔布莱纳（1457年），意大利之役（1460—1461年），1463年休战，1466与1467年之围，至其卒（1468年）止。')],
          SRC_K, 'S271: the Principality of Kastrioti (1443–1468), screening C084, D4 a')
ARI = ADD(dict(name_en='Principality of Arianiti', name_zh='阿里亚尼蒂公国', present_day_codes='ALB;MKD', founder_en='Gjergj Arianiti', founder_zh='久尔吉·阿里亚尼蒂',
               note_en='No enwiki article on the state (enwiki "Arianiti family" and "Gjergj Arianiti"); the name is the one in the infobox of enwiki "Skanderbeg\'s rebellion".',
               note_zh='英文维基无该国条目（“阿里亚尼蒂家族”与“久尔吉·阿里亚尼蒂”）；名称取自英文维基“斯坎德培起义”信息框。'),
          [SP(1443, 1462, TAG[0] + 'Added (screening C084, D7 a): the domain of Gjergj Arianiti on the Shkumbin and the Via Egnatia, from Shpat and Çermenikë towards '
              'Bitola. A hostage at the Ottoman court and then a vassal, he led the revolt of 1432–1436 and won a tacit truce from Murad II; he rose again in August '
              '1443, joined the League of Lezhë (1444), allied on his own with Alfonso V (1446) and Venice (1456), left the league (1449–1451) and returned, and '
              'fought the Ottomans until his death (1462) (I1, V3). His daughter Donika married Skanderbeg (1451). Nominal start: 1432 (the revolt).',
              TAG[1] + '新增（筛选C084，D7 a）：久尔吉·阿里亚尼蒂于什昆宾河与埃格纳提亚大道之领地，自什帕特与切尔梅尼凯至比托拉一带。其曾为奥斯曼宫廷人质继为藩属，领导1432—1436年起事，'
              '获穆拉德二世默许休战；1443年8月再起，加入莱什同盟（1444年），自与阿方索五世（1446年）及威尼斯（1456年）结盟，一度离开同盟（1449—1451年）而复归，与奥斯曼作战至其卒（1462年）'
              '（I1，V3）。其女多妮卡嫁斯坎德培（1451年）。名义起始：1432年（起事）。', sp=CI, cert=PR, src=SRC_W)],
          [P(1443, 1462, 'Gjergj Arianiti', '久尔吉·阿里亚尼蒂',
             'From the rising of August 1443: the campaign into Macedonia (1443–1444), the League of Lezhë, the Neapolitan alliance (1446), the break with Skanderbeg '
             'and return, the Venetian alliance (1456), until his death (1462).',
             '自1443年8月起事起：进军马其顿（1443—1444年），莱什同盟，与那不勒斯结盟（1446年），与斯坎德培决裂而复归，与威尼斯结盟（1456年），至其卒（1462年）止。')],
          SRC_W, 'S271: the Principality of Arianiti (1443–1462), screening C084, D7 a')
DUK = ADD(dict(name_en='Principality of Dukagjini', name_zh='杜卡吉尼公国', present_day_codes='ALB;XKX', founder_en='Lekë Dukagjini', founder_zh='莱卡·杜卡吉尼',
               wikidata='Q1483403', enwiki='Principality of Dukagjini'),
          [SP(1446, 1479, TAG[0] + 'Added (screening C084, D7 a): the domains of the Dukagjini in the mountains behind Lezhë, from Zadrima to the plain of Dukagjin. '
              'The family, lords there since the 1380s (a trade agreement with Ragusa, 1387; Lezhë ceded to Venice, 1393), served the Ottomans and then the Zaharia of '
              'Dagnum as vassals (recorded). Lekë III Dukagjini, lord from 1446, killed or helped kill Lekë Zaharia (1447), fought Venice over Dagnum (taken 1456, lost '
              '1457) and made peace with it, sided at times with the Ottomans against Skanderbeg, and after Skanderbeg\'s death led the Albanian resistance with '
              'Venice (I1, V3). Ends with the fall of Shkodër and the Ottoman conquest of the north (1479). Nominal start: 1387 (the Ragusan agreement of Pal and '
              'Lekë Dukagjini).',
              TAG[1] + '新增（筛选C084，D7 a）：杜卡吉尼家族于莱什后方山地之领地，自扎德里马至杜卡吉恩平原。该家族自1380年代为当地领主（1387年与拉古萨订贸易协定；1393年以莱什让予威尼斯），'
              '先后为奥斯曼与达格努姆之扎哈里亚家族之藩属（另行记录）。莱卡三世·杜卡吉尼自1446年为领主，杀或助杀莱卡·扎哈里亚（1447年），与威尼斯争夺达格努姆（1456年取之，1457年失之）并与之媾和，'
              '一度助奥斯曼以抗斯坎德培，斯坎德培卒后与威尼斯共领阿尔巴尼亚之抵抗（I1，V3）。1479年斯库台陷落、奥斯曼征服北部而止。名义起始：1387年（帕尔与莱卡·杜卡吉尼与拉古萨之协定）。',
              cert=PR, src=SRC_W)],
          [P(1446, 1479, 'Lekë III Dukagjini', '莱卡三世·杜卡吉尼',
             'From Lekë\'s succession (1446): the feud with Lekë Zaharia (1445–1447), the war with Venice over Dagnum (1456–1457), the Ottoman alliance against '
             'Skanderbeg and the return to the league, the resistance after 1468, until the fall of Shkodër (1479).',
             '自莱卡继位（1446年）起：与莱卡·扎哈里亚之仇（1445—1447年），与威尼斯争夺达格努姆之战（1456—1457年），助奥斯曼以抗斯坎德培及复归同盟，1468年后之抵抗，至斯库台陷落（1479年）止。')],
          SRC_W, 'S271: the Principality of Dukagjini (1446–1479), screening C084, D7 a')
ADDS = (VAL, MUZ, TOP, LOS, SHP, ZEN, KAS, ARI, DUK)
assert ADDS == tuple(f'P0{n}' for n in range(2204, 2213)), ADDS

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(rid, pid_, name, s, e, nen, nzh, src, sp=X, ep=X, cert=C, **f):
    global N_SET
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == pid_ and r['name_en'] == name, (rid, r['polity_id'], r['name_en'])
    d.set_ruler(rid, source=src, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f); N_SET += 1
def add(pid_, role, title, en, zh, s, e, nen, nzh, src, cert=C, sp=X, ep=X, **f):
    global N_ADD
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f); N_ADD += 1
def dele(rid, name, why, src):
    global N_DEL
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['name_en'] == name, (rid, r['name_en'])
    d.delete_ruler(rid, reason=why, source=src); N_DEL += 1

# --- Arbanon (P00547): 3 legacy rows; Progon deleted (before the span, D1 a), Gjin clipped, Demetrius renamed
dele('R009185', 'Progon', 'D1 a: archon of Krujë 1190–1198, before the span (from 1204); the nominal start and the founder field name him (A.7)', SRC_W)
chk('R009186', ARB, 'Gjin Progoni', 1204, 1208, 'Son of Progon, lord of Krujë from 1198 (clipped to the span, A.7); died 1207 or 1208',
    '普罗贡之子，1198年起为克鲁亚领主（依时段截取，A.7）；卒于1207或1208年', SRC_W, ep=CI, cert=PR)
chk('R009187', ARB, 'Demetrio Progoni', 1208, 1216, 'Brother of Gjin; princeps Arbanorum and panhypersebastos; died 1215 or 1216',
    '金之弟；“阿尔巴尼亚人之亲王”兼泛至尊者；卒于1215或1216年', SRC_W, sp=CI, ep=CI, cert=PR)
d.rename_ruler('R009187', source=SRC_W, reason='the enwiki form of the name (A.5); the Albanian form as alternative',
               name_en='Demetrius Progoni', name_zh='德米特里·普罗贡尼', alt_name_en='Dhimitër Progoni', alt_name_zh='迪米特尔·普罗戈尼')

# --- the adds (enwiki state and rulers' articles; the History Files after Fine where they reach)
for pid_, role, title, en, zh, s, e, nen, nzh, src, kw in [
        (VAL, MON, DESP, 'John Komnenos Asen', '约翰·科穆宁·阿森', 1355, 1363, 'Brother of Ivan Alexander of Bulgaria; Dušan\'s despot at Valona from 1345/1346, on his own from 1355 (clipped, A.7); died of the plague',
         '保加利亚伊万·亚历山大之弟；1345/1346年起为杜尚之发罗拉专制君主，1355年起自主（依时段截取，A.7）；死于瘟疫', SRC, dict(cert=PR)),
        (VAL, MON, LRD, 'Alexander Komnenos Asen', '亚历山大·科穆宁·阿森', 1363, 1371, 'Probably John\'s son; a Ragusan citizen; the article gives c. 1368 and the list 1372 for his end; died before Balša II took Valona',
         '或为约翰之子；拉古萨公民；条目作约1368年、列表作1372年终；卒于巴尔沙二世取发罗拉之前', SRC_W, dict(ep=CI, cert=DI)),
        (VAL, MON, LRD, 'Balša II', '巴尔沙二世', 1372, 1385, 'Lord of Valona and Kanina by his marriage to Comita Muzaka; lord of Zeta from 1378 (a row of P02201; the union U0103); Duke of Albania after taking Durazzo; killed at Savra',
         '因娶科米塔·穆扎卡而为发罗拉与卡尼纳领主；1378年起为泽塔领主（见P02201之一行；君合U0103）；取都拉佐后称阿尔巴尼亚公爵；阵亡于萨夫拉', SRC, dict()),
        (VAL, MON, LADY, 'Comita Muzaka', '科米塔·穆扎卡', 1385, 1396, 'Widow of Balša II, daughter of Andrea II Muzaka; ruled with her daughter Rugina',
         '巴尔沙二世之遗孀，安德烈亚二世·穆扎卡之女；与其女鲁吉娜共治', SRC_W, dict(cert=PR)),
        (VAL, MON, LRD, 'Mrkša Žarković', '姆尔克沙·扎尔科维奇', 1396, 1414, 'Husband of Rugina; styled lord of Valona and, in Italian sources, King of Serbia',
         '鲁吉娜之夫；称发罗拉领主，意大利文献称塞尔维亚国王', SRC_W, dict(cert=PR)),
        (VAL, MON, LADY, 'Rugina Balšić', '鲁吉娜·巴尔希奇', 1414, 1417, 'Daughter of Balša II; ruled after her husband\'s death until the Ottomans took Valona',
         '巴尔沙二世之女；夫卒后统治，至奥斯曼取发罗拉', SRC_W, dict(cert=PR, alt_name_en='Rugjina Balsha', alt_name_zh='鲁吉娜·巴尔沙')),
        (MUZ, MON, DESP, 'Andrea II Muzaka', '安德烈亚二世·穆扎卡', 1355, 1372, 'Lord from 1331 (clipped, A.7); despot of the Angevin kingdom and by grant of John V Palaiologos',
         '1331年起为领主（依时段截取，A.7）；安茹王国之专制君主，并受约翰五世·帕列奥罗格斯所授', SRC_W, dict(sp=CI, cert=PR)),
        (MUZ, MON, LRD, 'Teodor II Muzaka', '特奥多尔二世·穆扎卡', 1372, 1389, 'Son of Andrea II; lord of Berat and Myzeqe; killed at Kosovo',
         '安德烈亚二世之子；培拉特与米泽凯领主；战死于科索沃', SRC_W, dict(cert=PR)),
        (MUZ, MON, LRD, 'Andrea III Muzaka', '安德烈亚三世·穆扎卡', 1389, 1396, 'Lord of Berat in enwiki\'s list of monarchs; the principality article has the Ottomans holding Berat in these years',
         '英文维基君主列表所载之培拉特领主；公国条目则谓此数年奥斯曼据培拉特', SRC_W, dict(cert=DI)),
        (MUZ, MON, LRD, 'Teodor III Muzaka', '特奥多尔三世·穆扎卡', 1396, 1417, 'Recovered Berat (1396); captured Niketa Thopia (1411); lost Berat to the Ottomans (1417); later a founder of the League of Lezhë',
         '收复培拉特（1396年）；俘尼基塔·托皮亚（1411年）；失培拉特于奥斯曼（1417年）；后为莱什同盟之创立者之一', SRC_W, dict(cert=PR)),
        (TOP, MON, PRW, 'Karl Thopia', '卡尔·托皮亚', 1358, 1388, 'Princeps Albaniae; recognised by Venice; Grand Count of Albania by Gregory XI (1374); died January 1388',
         '阿尔巴尼亚亲王；获威尼斯承认；格列高利十一世封为阿尔巴尼亚大伯爵（1374年）；1388年1月卒', SRC, dict(sp=CI, cert=PR)),
        (TOP, MON, LRD, 'Gjergj Thopia', '久尔吉·托皮亚', 1388, 1392, 'Son of Karl; lord of Durrës; surrendered it to Venice in the summer of 1392 and died in September',
         '卡尔之子；都拉斯领主；1392年夏以之献威尼斯，同年九月卒', SRC, dict()),
        (LOS, MON, DESP, 'Pjetër Losha', '佩特·洛沙', 1359, 1374, 'Leader of the Losha, Mazaraki and Malakasioi clans; despot of Arta, Rogoi and Amphilochia from 1360; died of the plague',
         '洛沙、马扎拉基与马拉卡西诸氏族之首领；1360年起为阿尔塔、罗戈伊与安菲洛基亚之专制君主；死于瘟疫', SRC_W, dict(cert=PR)),
        (SHP, MON, DESP, 'Gjin Bua Shpata', '金·布阿·什帕塔', 1359, 1399, 'Despot of Angelokastron and Aetolia (c. 1360), of Arta from 1374; died 29 October 1399',
         '安格洛卡斯特隆与埃托利亚之专制君主（约1360年），1374年起兼阿尔塔；1399年10月29日卒', SRC_W, dict(cert=PR)),
        (SHP, MON, DESP, 'Sgouros Shpata', '斯古罗斯·什帕塔', 1399, 1403, 'Brother of Gjin; the dates differ (1400–1401 in an older infobox)',
         '金之弟；年份不一（旧信息框作1400—1401年）', SRC_W, dict(ep=CI, cert=DI)),
        (SHP, MON, DESP, 'Muriq Shpata', '穆里克·什帕塔', 1403, 1415, 'Grandson of Gjin; defeated Carlo I Tocco (1412) and was killed fighting him (1414 or 1415)',
         '金之孙；败卡洛一世·托科（1412年），后与其交战阵亡（1414或1415年）', SRC_W, dict(sp=CI, ep=CI, cert=PR, alt_name_en='Maurice Spata', alt_name_zh='莫里斯·斯帕塔')),
        (SHP, MON, DESP, 'Yaqub Shpata', '雅库布·什帕塔', 1415, 1416, 'Brother of Muriq; defeated by Carlo I Tocco, who took Arta (1416)',
         '穆里克之弟；为卡洛一世·托科所败，托科取阿尔塔（1416年）', SRC_W, dict(sp=CI, cert=PR, alt_name_en='Jakob Bua Shpata', alt_name_zh='雅各布·布阿·什帕塔')),
        (ZEN, MON, SEBK, 'Gjon Zenebishi', '金·泽内比希', 1386, 1418, 'Sebastokrator; prefect of Vagenetia (1380), prince from c. 1386; in exile at Corfu c. 1414–1416; died 1418',
         '至尊者；瓦格内蒂亚长官（1380年），约1386年起为亲王；约1414—1416年流亡科孚；1418年卒', SRC_W, dict(sp=CI, cert=PR, alt_name_en='John Zenevisi', alt_name_zh='约翰·泽内维西')),
        (KAS, MON, LRD, 'Skanderbeg', '斯坎德培', 1443, 1468, 'Gjergj Kastrioti; dominus Albaniae and captain of the League of Lezhë; died at Lezhë 17 January 1468',
         '久尔吉·卡斯特里奥蒂；阿尔巴尼亚领主兼莱什同盟统帅；1468年1月17日卒于莱什', SRC_K, dict(alt_name_en='Gjergj Kastrioti', alt_name_zh='久尔吉·卡斯特里奥蒂')),
        (ARI, MON, LRD, 'Gjergj Arianiti', '久尔吉·阿里亚尼蒂', 1443, 1462, 'Leader of the revolt of 1432–1436; on his own from August 1443; father-in-law of Skanderbeg',
         '1432—1436年起事之领袖；1443年8月起自主；斯坎德培之岳父', SRC_W, dict(cert=PR, alt_name_en='Golem Arianit Komneni', alt_name_zh='戈莱姆·阿里亚尼特·科穆宁')),
        (DUK, MON, LRD, 'Lekë Dukagjini', '莱卡·杜卡吉尼', 1446, 1479, 'Lekë III, son of Pal Dukagjini; the Kanun of the northern tribes bears his name; lived after 1481',
         '莱卡三世，帕尔·杜卡吉尼之子；北方部落之习惯法以其命名；1481年后尚在世', SRC_W, dict(cert=PR))]:
    add(pid_, role, title, en, zh, s, e, nen, nzh, src, **kw)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows over every span; legacy rows replaced
LEG = (ARB, RAG)
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def SPANS(pid_):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def per_span(pid_, attr, val, role, nen, nzh, cert=C, src=W):
    first = not any(r['polity_id'] == pid_ and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    for a_, b_ in SPANS(pid_):
        A(pid_, attr, val, role, a_, b_, nen, nzh, cert=cert, primary=T if first else F, src=src); first = False
FEUD = ('gov.mon.feudal', 'A lordship of the ruling house with its kinsmen and the heads of the clans and lesser lords, holding land for service', '统治家族与其族人、氏族首领及小领主共治之领地，以服役领地')
ORTH = ('rel.eastern_orthodoxy', 'Orthodox Christianity', '东正教')
CATH = ('rel.catholicism', 'Catholic Christianity', '天主教')
LAT = ('lang.latin', 'Latin of the chancery (with Slavonic and Greek in the letters)', '文书院之拉丁语（书信兼用斯拉夫语与希腊语）')
GRK = ('lang.ancient_greek', 'Medieval Greek of the chancery', '文书院之中古希腊语')
ALBM = ('lang.albanian', 'Albanian, unwritten in the period', '阿尔巴尼亚语，当时尚无书面')
for pid_, gov, rel, lang, eth_en, eth_zh, maj, maj_en, maj_zh, src in [
        (ARB, FEUD, (ORTH[0], 'Orthodox Christianity of the Progoni, who negotiated union with Rome (1208–1209) and founded the Catholic church of Gëziq', '普罗贡尼家族之东正教，其曾与罗马商议合一（1208—1209年）并创建天主教格齐克教堂'), LAT,
         'The Progoni and the iudices of Arbanon', '普罗贡尼家族与阿尔巴农之法官们', 'eth.albanian', 'Albanians', '阿尔巴尼亚人', SRC_W),
        (VAL, FEUD, ORTH, GRK, 'The Asen, Balšić and Žarković lords with Greek and Albanian archons', '阿森、巴尔希奇与扎尔科维奇诸领主及希腊与阿尔巴尼亚贵族', 'eth.albanian', 'Albanians and Greeks', '阿尔巴尼亚人与希腊人', SRC),
        (MUZ, FEUD, ORTH, GRK, 'The Muzaka house', '穆扎卡家族', 'eth.albanian', 'Albanians, with Greeks and Vlachs', '阿尔巴尼亚人，兼有希腊人与弗拉赫人', SRC_W),
        (TOP, FEUD, (CATH[0], 'Catholic Christianity of the Thopia, who kept good relations with the Curia, beside Orthodoxy (Saint Jovan Vladimir\'s church)', '托皮亚家族之天主教，与教廷交好，与东正教并存（圣约万·弗拉迪米尔教堂）'), LAT,
         'The Thopia house', '托皮亚家族', 'eth.albanian', 'Albanians, with the Latin townsmen of Durrës', '阿尔巴尼亚人，兼有都拉斯之拉丁市民', SRC),
        (LOS, FEUD, ORTH, GRK, 'The Losha clan with the Mazaraki and Malakasioi', '洛沙氏族及马扎拉基与马拉卡西', 'eth.greek', 'Greeks of Arta, with the Albanian clans', '阿尔塔之希腊人，兼有阿尔巴尼亚诸氏族', SRC_W),
        (SHP, FEUD, ORTH, GRK, 'The Shpata house and the Albanian clans', '什帕塔家族与阿尔巴尼亚诸氏族', 'eth.greek', 'Greeks, with the Albanian clans', '希腊人，兼有阿尔巴尼亚诸氏族', SRC_W),
        (ZEN, FEUD, ORTH, GRK, 'The Zenebishi house', '泽内比希家族', 'eth.albanian', 'Albanians and Greeks', '阿尔巴尼亚人与希腊人', SRC_W),
        (KAS, FEUD, (CATH[0], 'Catholic Christianity, which Skanderbeg embraced on leaving Islam (1443)', '斯坎德培弃伊斯兰教后所奉之天主教（1443年）'), LAT,
         'The Kastrioti house and the allied lords', '卡斯特里奥蒂家族与诸盟友领主', 'eth.albanian', 'Albanians', '阿尔巴尼亚人', SRC_K),
        (ARI, FEUD, ORTH, LAT, 'The Arianiti house', '阿里亚尼蒂家族', 'eth.albanian', 'Albanians', '阿尔巴尼亚人', SRC_W),
        (DUK, FEUD, CATH, LAT, 'The Dukagjini house', '杜卡吉尼家族', 'eth.albanian', 'Albanians of the northern highlands', '北部高地之阿尔巴尼亚人', SRC_W)]:
    per_span(pid_, 'government_type', gov[0], '', gov[1], gov[2], src=src)
    per_span(pid_, 'religion', rel[0], 'official', rel[1], rel[2], cert=PR, src=src)
    if pid_ == VAL:
        A(VAL, 'ethnic_group', 'eth.bulgarian', 'ruling', 1355, 1372, 'John and Alexander Komnenos Asen of the Bulgarian Asen house', '保加利亚阿森家族之约翰与亚历山大·科穆宁·阿森', cert=PR, src=src)
        A(VAL, 'ethnic_group', 'eth.serb', 'ruling', 1372, 1417, 'Balša II and the Žarković lord, with Albanian and Greek archons', '巴尔沙二世与扎尔科维奇领主，兼有阿尔巴尼亚与希腊贵族', cert=PR, primary=F, src=src)
    else:
        per_span(pid_, 'ethnic_group', 'eth.albanian', 'ruling', eth_en, eth_zh, cert=PR, src=src)
    per_span(pid_, 'ethnic_group', maj, 'majority', maj_en, maj_zh, cert=PR, src=src)
    per_span(pid_, 'language', lang[0], 'official', lang[1], lang[2], cert=PR, src=src)
    per_span(pid_, 'language', ALBM[0] if maj == 'eth.albanian' else 'lang.ancient_greek', 'majority',
             ALBM[1] if maj == 'eth.albanian' else 'Medieval Greek', ALBM[2] if maj == 'eth.albanian' else '中古希腊语', cert=PR, src=src)
# Ragusa
per_span(RAG, 'government_type', 'gov.rep.oligarchic', '', 'An aristocratic republic: the Major Council of the nobility, the Senate and the Minor Council, with a rector '
         'chosen for one month (from 1358) as head of state', '贵族共和国：贵族大议会、元老院与小议会，总督任期一月（1358年起）为国家元首', src=SRC_R)
per_span(RAG, 'religion', 'rel.catholicism', 'official', 'Catholic Christianity; the archbishopric of Ragusa', '天主教；拉古萨大主教区', src=SRC_R)
per_span(RAG, 'ethnic_group', 'eth.dalmatian_italian', 'ruling', 'The Ragusan patriciate of Romance and Slavic origin (Gozze, Sorgo, Bona, Gondola …)',
         '源出罗曼与斯拉夫之拉古萨贵族（戈泽、索尔戈、博纳、贡多拉……）', cert=PR, src=SRC_R)
per_span(RAG, 'ethnic_group', 'eth.croat', 'majority', 'Croats (Slavic Ragusans) of the city and the countryside', '城乡之克罗地亚人（斯拉夫系拉古萨人）', cert=PR, src=SRC_R)
per_span(RAG, 'language', 'lang.latin', 'official', 'Latin of the chancery and the statutes; Italian in the councils and diplomacy from the 15th century', '文书院与法典之拉丁语；15世纪起议会与外交用意大利语', cert=PR, src=SRC_R)
per_span(RAG, 'language', 'lang.serbo_croatian', 'majority', 'The Štokavian vernacular of Ragusa and its literature', '拉古萨之什托卡夫方言及其文学', cert=PR, src=SRC_R)
CAPS = {
    ARB: [('place.kruje', 1204, 1216, 'Krujë, the fortress of the Progoni', '克鲁亚，普罗贡尼家族之要塞')],
    RAG: [('place.ragusa', 1358, 1808, 'Ragusa (Dubrovnik)', '拉古萨（杜布罗夫尼克）')],
    VAL: [('place.vlore', 1355, 1417, 'Valona with the fortress of Kanina', '发罗拉与卡尼纳要塞')],
    MUZ: [('place.berat', 1355, 1417, 'Berat', '培拉特')],
    TOP: [('place.kruje', 1358, 1368, 'Krujë', '克鲁亚'), ('place.durres', 1368, 1392, 'Durrës (Durazzo), lost 1376–1383 and in 1385', '都拉斯（都拉佐），1376—1383年及1385年失守')],
    LOS: [('place.arta', 1359, 1374, 'Arta', '阿尔塔')],
    SHP: [('place.angelokastro', 1359, 1374, 'Angelokastron', '安格洛卡斯特隆'), ('place.arta', 1374, 1416, 'Arta', '阿尔塔')],
    ZEN: [('place.gjirokaster', 1386, 1418, 'Argyrokastron (Gjirokastër)', '阿尔吉罗卡斯特隆（吉罗卡斯特）')],
    KAS: [('place.kruje', 1443, 1468, 'Krujë', '克鲁亚')],
    ARI: [('place.shpat', 1443, 1462, 'The Shpat and Çermenikë highlands', '什帕特与切尔梅尼凯高地')],
    DUK: [('place.dagnum', 1456, 1457, 'Dagnum, held briefly', '达格努姆，短暂据有')]}
SRC_P = {ARB: SRC_W, RAG: SRC_R, VAL: SRC, MUZ: SRC_W, TOP: SRC, LOS: SRC_W, SHP: SRC_W, ZEN: SRC_W, KAS: SRC_K, ARI: SRC_W, DUK: SRC_W}
for pid_, caps in CAPS.items():
    for i, (pl, a_, b_, nen, nzh) in enumerate(caps):
        A(pid_, 'capital', pl, 'seat', a_, b_, nen, nzh, primary=T if i == 0 else F, cert=C if pid_ in (ARB, RAG, VAL, MUZ, TOP, KAS) else PR, src=SRC_P[pid_])

# ------------------------------------------------------------------ 5. names, relations, the personal union
for pid_, typ, en, zh, s, e, nen, nzh, src in [
        (ARB, 'alternative', 'Arbanum', '阿尔巴农（拉丁名）', 1204, 1216, 'The Latin name; Árvanon in Greek, Raban in the Life of Stefan Nemanja', '拉丁名；希腊文作阿尔瓦农，《斯特凡·内马尼亚传》作拉班', SRC_W),
        (RAG, 'official', 'Respublica Ragusina', '拉古萨共和国（拉丁名）', 1385, 1808, 'The Latin name, first recorded in 1385; Communitas Ragusina before', '拉丁名，1385年始见；此前称拉古萨公社', SRC_R),
        (VAL, 'alternative', 'Principality of Valona and Kanina', '发罗拉与卡尼纳公国', 1355, 1417, 'The enwiki alternative name', '英文维基之别名', SRC_W),
        (MUZ, 'alternative', 'Lordship of Berat', '培拉特领地', 1355, 1417, 'After its seat', '依其驻地', SRC_W),
        (SHP, 'alternative', 'Despotate of Angelokastron and Lepanto', '安格洛卡斯特隆与勒班陀专制国', 1359, 1374, 'Gjin Bua Shpata\'s despotate before he took Arta', '金·布阿·什帕塔取阿尔塔前之专制国', SRC_W),
        (KAS, 'alternative', 'Lordship of Albania', '阿尔巴尼亚领地', 1443, 1468, 'After Skanderbeg\'s style, dominus Albaniae', '依斯坎德培之称号“阿尔巴尼亚领主”', SRC_K)]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)
REL = [((ARB, BYZ, 'split_from'), dict(start='1204', certainty=PR, source=SRC_W, note_en='Full independence after the sack of Constantinople (D1 a)', note_zh='君士坦丁堡之劫后完全独立（D1 a）')),
       ((ARB, EPI, 'merged_into'), dict(start='1216', certainty=PR, source=SRC_W, note_en='Michael I Komnenos Doukas took Krujë; Kamonas and Golem held Arbanon under Epirus', note_zh='米海尔一世·科穆宁·杜卡斯取克鲁亚；卡莫纳斯与戈莱姆在伊庇鲁斯之下据阿尔巴农')),
       ((RAG, VEN, 'split_from'), dict(start='1358', certainty=C, source=SRC_R, note_en='The Treaty of Zadar and the agreement of Visegrád ended Venetian rule', note_zh='扎达尔条约与维舍格勒协定终结威尼斯统治')),
       ((RAG, HUN, 'vassal_of'), dict(start='1684', end='1806', certainty=PR, source=SRC_R, note_en='Protection of Leopold I as King of Hungary renewed for 500 ducats a year, beside the Ottoman', note_zh='向作为匈牙利国王之利奥波德一世重订保护，岁贡五百杜卡特，与奥斯曼并存')),
       ((RAG, ITN, 'merged_into'), dict(start='1808', certainty=C, source=SRC_R, note_en='Marmont abolished the republic and joined it to the Napoleonic Kingdom of Italy (the Illyrian Provinces from 1809–1810)', note_zh='马尔蒙废除共和国，并入拿破仑意大利王国（1809—1810年起属伊利里亚行省）')),
       ((VAL, SER, 'split_from'), dict(start='1355', certainty=C, source=SRC, note_en='John Komnenos Asen ruled on his own after Dušan\'s death', note_zh='杜尚卒后约翰·科穆宁·阿森自主统治')),
       ((VAL, OTT, 'merged_into'), dict(start='1417', certainty=C, source=SRC, note_en='The Ottomans took Valona and Kanina', note_zh='奥斯曼取发罗拉与卡尼纳')),
       ((MUZ, SER, 'split_from'), dict(start='1355', certainty=PR, source=SRC_W, note_en='Andrea II Muzaka on his own after Dušan\'s death', note_zh='杜尚卒后安德烈亚二世·穆扎卡自主')),
       ((MUZ, OTT, 'merged_into'), dict(start='1417', certainty=C, source=SRC_W, note_en='The Ottomans took Berat', note_zh='奥斯曼取培拉特')),
       ((TOP, SER, 'split_from'), dict(start='1358', certainty=PR, source=SRC, note_en='Karl Thopia rose after Dušan\'s death', note_zh='杜尚卒后卡尔·托皮亚起事')),
       ((TOP, VEN, 'merged_into'), dict(start='1392', certainty=C, source=SRC, note_en='Gjergj Thopia surrendered Durrës to Venice; his sister kept Krujë (recorded)', note_zh='久尔吉·托皮亚以都拉斯献威尼斯；其姊妹保有克鲁亚（另行记录）')),
       ((LOS, EPI, 'split_from'), dict(start='1359', certainty=PR, source=SRC_W, note_en='The Albanian clans killed Nikephoros II at the Achelous', note_zh='阿尔巴尼亚诸氏族于阿谢洛奥斯河杀尼基弗鲁斯二世')),
       ((LOS, SHP, 'merged_into'), dict(start='1374', certainty=PR, source=SRC_W, note_en='Gjin Bua Shpata took Arta at Losha\'s death', note_zh='洛沙卒时金·布阿·什帕塔取阿尔塔')),
       ((SHP, EPI, 'split_from'), dict(start='1359', certainty=PR, source=SRC_W, note_en='The Albanian clans killed Nikephoros II at the Achelous', note_zh='阿尔巴尼亚诸氏族于阿谢洛奥斯河杀尼基弗鲁斯二世')),
       ((SHP, IOA, 'merged_into'), dict(start='1416', certainty=C, source=SRC_W, note_en='Carlo I Tocco took Arta from Yaqub Shpata', note_zh='卡洛一世·托科自雅库布·什帕塔手中取阿尔塔')),
       ((ZEN, IOA, 'split_from'), dict(start='1386', certainty=DI, source=SRC_W, note_en='Gjon Zenebishi, prefect of Vagenetia, ruled on his own', note_zh='瓦格内蒂亚长官金·泽内比希自主统治')),
       ((ZEN, OTT, 'merged_into'), dict(start='1418', certainty=PR, source=SRC_W, note_en='The Ottomans took Gjirokastër', note_zh='奥斯曼取吉罗卡斯特')),
       ((KAS, OTT, 'split_from'), dict(start='1443', certainty=C, source=SRC_K, note_en='Skanderbeg deserted the Ottoman army and took Krujë', note_zh='斯坎德培脱离奥斯曼军并取克鲁亚')),
       ((KAS, NAPT, 'vassal_of'), dict(start='1451', end='1468', certainty=PR, source=SRC_K, note_en='The Treaty of Gaeta: Neapolitan sovereignty de jure, Skanderbeg independent in practice', note_zh='加埃塔条约：那不勒斯法理宗主权，斯坎德培实际独立')),
       ((KAS, VEN, 'merged_into'), dict(start='1468', certainty=PR, source=SRC_K, note_en='Krujë passed to Venice after Skanderbeg\'s death (Ottoman from 1478)', note_zh='斯坎德培卒后克鲁亚归威尼斯（1478年起属奥斯曼）')),
       ((ARI, OTT, 'split_from'), dict(start='1443', certainty=PR, source=SRC_W, note_en='Gjergj Arianiti rose again in August 1443', note_zh='久尔吉·阿里亚尼蒂于1443年8月再起')),
       ((ARI, OTT, 'merged_into'), dict(start='1462', certainty=PR, source=SRC_W, note_en='The Ottomans took his lands after his death', note_zh='其卒后奥斯曼取其地')),
       ((DUK, OTT, 'merged_into'), dict(start='1479', certainty=C, source=SRC_W, note_en='The fall of Shkodër and the Ottoman conquest of northern Albania', note_zh='斯库台陷落，奥斯曼征服阿尔巴尼亚北部'))]
for args, kw in REL:
    d.add_relation(*args, **kw)
UN = d.add_union('Valona and Zeta under Balša II', '巴尔沙二世治下之发罗拉与泽塔',
                 [(VAL, 1378, 1385, 'Balša II lord of Valona by marriage (1372)', '巴尔沙二世因婚姻为发罗拉领主（1372年）'),
                  (ZEB, 1378, 1385, 'Balša II succeeded his brother Đurađ I in Zeta (1378)', '巴尔沙二世继其兄久拉吉一世领泽塔（1378年）')],
                 source=SRC, note_en='Balša II held Valona and Kanina and the Balšić lordship of Zeta together until his death at Savra (1385); Valona passed to his widow, Zeta to his nephew Đurađ II.',
                 note_zh='巴尔沙二世兼领发罗拉、卡尼纳与巴尔希奇家族之泽塔领地，至其阵亡于萨夫拉（1385年）；发罗拉归其遗孀，泽塔归其侄久拉吉二世。')
assert UN == 'U0103', UN

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **{**G, **kw})
RR = 'Republic of Ragusa'
MEAS = {
  ARB: [M(9, 1210, 'from the Shkumbin to the Drin and the Black Drin; estimate (no Cliopatria layer)', '自什昆宾河至德林河与黑德林河；估计（Cliopatria无图层）', 0.06, 1210, 'the mountain principality', '山地公国')],
  RAG: [MG(1.18, 1420, RR, '1415–1428', 0.05, 1420, 'the city and its territory', '城市及其辖地'),
        MG(1.54, 1500, RR, '1429–1771', 0.08, 1500, 'the commercial peak', '商业鼎盛'),
        MG(1.54, 1600, RR, '1429–1771', 0.09, 1600, '90,000 in the 16th century (enwiki infobox)', '16世纪9万（英文维基信息框）'),
        MG(1.54, 1675, RR, '1429–1771', 0.04, 1675, 'after the earthquake', '地震之后'),
        MG(1.52, 1790, RR, '1772–1806', 0.035, 1790, 'the 18th-century republic', '18世纪之共和国'),
        MG(1.52, 1807, RR, '1807–1808', 0.03, 1807, 'about 30,000 (enwiki)', '约3万（英文维基）', pc='probable')],
  VAL: [M(4.5, 1360, 'Valona, Kanina and Berat with their hinterland; estimate (Cliopatria draws only the city, 0.77)', '发罗拉、卡尼纳与培拉特及其腹地；估计（Cliopatria仅绘城市，0.77）', 0.05, 1360, 'the lordship', '领地'),
        M(3, 1380, 'Valona and Kanina under Balša II; estimate', '巴尔沙二世治下之发罗拉与卡尼纳；估计', 0.04, 1380, 'without Zeta', '不含泽塔'),
        MG(6.06, 1400, 'Principality of Valona and Kanina', '1395–1414', 0.05, 1400, 'Valona, Kanina, Himara and Pyrgos', '发罗拉、卡尼纳、希马拉与皮尔戈斯')],
  MUZ: [M(8, 1365, 'from the Adriatic to Korçë, the Devoll to the Vjosa; estimate (Cliopatria draws it in the "Albanian Principalities" composite)', '自亚得里亚海至科尔察，德沃尔河至维约萨河；估计（Cliopatria绘入“阿尔巴尼亚诸公国”复合图层）', 0.1, 1365, 'the lands of Andrea II', '安德烈亚二世之领地'),
        M(4, 1400, 'Berat and Myzeqe; estimate', '培拉特与米泽凯；估计', 0.05, 1400, 'the lordship of Berat', '培拉特领地')],
  TOP: [M(4, 1363, 'Mat to the Shkumbin with Krujë; estimate', '马特河至什昆宾河连同克鲁亚；估计', 0.06, 1363, 'central Albania', '阿尔巴尼亚中部'),
        M(6, 1375, 'Mat to the Seman with Durrës; estimate', '马特河至塞曼河连同都拉斯；估计', 0.08, 1375, 'at the greatest extent', '极盛时')],
  LOS: [M(2, 1365, 'Arta, Rogoi and Amphilochia; estimate', '阿尔塔、罗戈伊与安菲洛基亚；估计', 0.03, 1365, 'Arta and its plain', '阿尔塔及其平原')],
  SHP: [M(4, 1365, 'Aetolia and Acarnania from Angelokastron; estimate', '以安格洛卡斯特隆据埃托利亚与阿卡纳尼亚；估计', 0.04, 1365, 'Aetolia and Acarnania', '埃托利亚与阿卡纳尼亚'),
        MG(10.87, 1390, 'Despotate of Arta', '1375–1394', 0.08, 1390, 'from the Gulf of Corinth to the Acheron', '自科林斯湾至阿刻戎河'),
        MG(10.92, 1400, 'Despotate of Arta', '1395–1401', 0.06, 1400, 'the Shpata lands in civil war', '内战中之什帕塔领地')],
  ZEN: [M(3, 1400, 'Gjirokastër, Vagenetia, Dryinopolis and Saiata; estimate', '吉罗卡斯特、瓦格内蒂亚、德里诺波利斯与赛亚塔；估计', 0.04, 1400, 'the principality', '公国')],
  KAS: [M(4, 1447, 'Krujë, Mat and Dibër, with the allied lords\' lands outside; estimate', '克鲁亚、马特与迪巴尔，盟友领主之地不计；估计', 0.07, 1447, 'Skanderbeg\'s own domain', '斯坎德培自有领地'),
        M(4.5, 1460, 'Krujë, Mat, Dibër and the lands taken from the Ottomans; estimate', '克鲁亚、马特、迪巴尔与自奥斯曼所取之地；估计', 0.08, 1460, 'the domain', '领地')],
  ARI: [M(2.5, 1450, 'the Shkumbin valley and the Via Egnatia lands; estimate', '什昆宾河谷与埃格纳提亚大道一带；估计', 0.03, 1450, 'the Arianiti lands', '阿里亚尼蒂领地')],
  DUK: [M(3.5, 1460, 'Zadrima, Pukë, Mirditë and the Dukagjin highlands; estimate', '扎德里马、普克、米尔迪塔与杜卡吉恩高地；估计', 0.04, 1460, 'the mountain domain', '山地领地')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = LEG + ADDS
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Treaty of Arbanon and Ragusa (1209)', '阿尔巴农与拉古萨之约（1209年）', 'evt.treaty', 1209, 1209, [(ARB, 'party', '')],
     'Demetrius Progoni granted Ragusan merchants free passage through Arbanon.', '德米特里·普罗贡尼准拉古萨商人自由通行阿尔巴农。', dict(source=SRC_W)),
    ('Epirote conquest of Krujë', '伊庇鲁斯取克鲁亚', 'evt.invasion', 1216, 1216, [(ARB, 'affected', EN_), (EPI, 'party', '')],
     'After Demetrius Progoni\'s death Michael I Komnenos Doukas invaded northwards and took Krujë.', '德米特里·普罗贡尼卒后，米海尔一世·科穆宁·杜卡斯北侵并取克鲁亚。', dict(source=SRC_W, certainty=PR)),
    ('Treaty of Zadar', '扎达尔条约', 'evt.treaty', 1358, 1358, [(RAG, 'affected', ST_), (VEN, 'party', ''), (HUN, 'party', '')],
     'Venice gave up Dalmatia to Louis I of Hungary (18 February 1358); Ragusa\'s agreement with Louis followed at Visegrád (27 May).', '威尼斯将达尔马提亚让予匈牙利之路易一世（1358年2月18日）；拉古萨与路易之协定继之于维舍格勒（5月27日）。',
     dict(source=SRC_R, wikidata='Q2345536')),
    ('Capture of Durrës by Karl Thopia', '卡尔·托皮亚攻取都拉斯', 'evt.siege', 1368, 1368, [(TOP, 'party', PH_)],
     'Karl Thopia took Durrës, the last Angevin hold in Albania, with the consent of its citizens.', '卡尔·托皮亚经市民同意取都拉斯，即安茹在阿尔巴尼亚最后之据点。', dict(source=SRC)),
    ('Losha\'s death and Shpata\'s capture of Arta', '洛沙之卒与什帕塔取阿尔塔', 'evt.annexation', 1374, 1374, [(LOS, 'affected', EN_), (SHP, 'party', PH_)],
     'Pjetër Losha died of the plague and Gjin Bua Shpata took Arta.', '佩特·洛沙死于瘟疫，金·布阿·什帕塔取阿尔塔。', dict(source=SRC_W, certainty=PR)),
    ('Capture of Heredia', '俘获埃雷迪亚', 'evt.battle', 1378, 1378, [(SHP, 'party', '')],
     'Gjin Bua Shpata defeated the Hospitaller Grand Master Juan Fernández de Heredia before Arta and sold him to the Ottomans.', '金·布阿·什帕塔于阿尔塔城外败医院骑士团大团长胡安·费尔南德斯·德埃雷迪亚，并将其卖予奥斯曼。',
     dict(source=SRC_W)),
    ('Thopia surrender of Durrës to Venice', '托皮亚家族以都拉斯献威尼斯', 'evt.annexation', 1392, 1392, [(TOP, 'affected', EN_), (VEN, 'party', '')],
     'The ill Gjergj Thopia surrendered Durrës and his domains to Venice in the summer of 1392.', '患病之久尔吉·托皮亚于1392年夏以都拉斯及其领地献威尼斯。', dict(source=SRC)),
    ('Battle of Mesopotamos (1399)', '美索不达莫斯之战（1399年）', 'evt.battle', 1399, 1399, [(ZEN, 'party', ''), (IOA, 'party', '')],
     'Gjon Zenebishi routed Esau de\' Buondelmonti and took him and the archons of Ioannina captive.', '金·泽内比希击溃埃绍·德布翁德尔蒙蒂，俘之及约阿尼纳诸贵族。', dict(source=SRC_W, certainty=PR)),
    ('Tocco conquest of Arta', '托科取阿尔塔', 'evt.annexation', 1416, 1416, [(SHP, 'affected', EN_), (IOA, 'party', '')],
     'Carlo I Tocco defeated Yaqub Shpata and took Arta (1 October 1416).', '卡洛一世·托科败雅库布·什帕塔并取阿尔塔（1416年10月1日）。', dict(source=SRC_W)),
    ('Ottoman conquest of Valona and Berat', '奥斯曼征服发罗拉与培拉特', 'evt.invasion', 1417, 1417, [(VAL, 'affected', EN_), (MUZ, 'affected', EN_), (OTT, 'party', '')],
     'Mehmed I\'s forces took Valona, Kanina and Berat.', '穆罕默德一世之军取发罗拉、卡尼纳与培拉特。', dict(source=SRC)),
    ('Liberation of Krujë (1443)', '光复克鲁亚（1443年）', 'evt.revolt', 1443, 1443, [(KAS, 'party', ST_), (OTT, 'party', '')],
     'Skanderbeg deserted at Niš with 300 Albanians and took Krujë with a forged order of the sultan (28 November 1443).', '斯坎德培率三百阿尔巴尼亚人于尼什倒戈，以伪造之苏丹命令取克鲁亚（1443年11月28日）。',
     dict(source=SRC_K, wikidata='Q131583820')),
    ('Assembly of Lezhë', '莱什大会', 'evt.congress', 1444, 1444, [(KAS, 'party', ''), (ARI, 'party', '')],
     'The Albanian lords met at Venetian Lezhë (2 March 1444) and made Skanderbeg captain of their league, each keeping his own domain (the League of Lezhë, recorded).',
     '阿尔巴尼亚诸领主会于威尼斯之莱什（1444年3月2日），推斯坎德培为同盟统帅，各保己地（莱什同盟，另行记录）。', dict(source=SRC_K)),
    ('Battle of Torvioll', '托尔维奥尔之战', 'evt.battle', 1444, 1444, [(KAS, 'party', ''), (OTT, 'party', '')],
     'Skanderbeg defeated the Ottoman army of Ali Pasha in the plain of Torvioll (29 June 1444).', '斯坎德培于托尔维奥尔平原败阿里帕夏之奥斯曼军（1444年6月29日）。', dict(source=SRC_K, wikidata='Q1934137')),
    ('Albanian–Venetian War', '阿尔巴尼亚—威尼斯战争', 'evt.war', 1447, 1448, [(KAS, 'party', ''), (VEN, 'party', '')],
     'Skanderbeg fought Venice over Dagnum after Lekë Zaharia\'s death; the peace of Alessio (4 October 1448) left Dagnum to Venice for a pension of 1,400 ducats.',
     '莱卡·扎哈里亚卒后斯坎德培与威尼斯争夺达格努姆；阿莱西奥和约（1448年10月4日）以达格努姆归威尼斯，换取岁俸1,400杜卡特。', dict(source=SRC_K, wikidata='Q60489')),
    ('Siege of Krujë (1450)', '克鲁亚之围（1450年）', 'evt.siege', 1450, 1450, [(KAS, 'party', ''), (OTT, 'party', '')],
     'Murad II besieged Krujë from May to October 1450 and withdrew.', '穆拉德二世自1450年5月至10月围攻克鲁亚而退。', dict(source=SRC_K, wikidata='Q73670')),
    ('Treaty of Gaeta (1451)', '加埃塔条约（1451年）', 'evt.treaty', 1451, 1451, [(KAS, 'party', PH_), (NAPT, 'party', '')],
     'Skanderbeg recognised Alfonso V as his sovereign for protection and aid (26 March 1451), remaining independent in practice.', '斯坎德培承认阿方索五世为宗主以换取保护与援助（1451年3月26日），实际仍独立。',
     dict(source=SRC_K)),
    ('Siege of Berat (1455)', '培拉特之围（1455年）', 'evt.siege', 1455, 1455, [(KAS, 'party', ''), (OTT, 'party', '')],
     'Skanderbeg\'s siege of Ottoman-held Berat ended in defeat by a relieving army.', '斯坎德培围攻奥斯曼所据之培拉特，为援军所败。', dict(source=SRC_K, wikidata='Q3300177')),
    ('Dukagjini war with Venice over Dagnum', '杜卡吉尼与威尼斯争夺达格努姆之战', 'evt.war', 1456, 1457, [(DUK, 'party', ''), (VEN, 'party', '')],
     'Lekë Dukagjini took Dagnum by surprise (29 October 1456); Venice retook it in June 1457 and peace followed.', '莱卡·杜卡吉尼突袭取达格努姆（1456年10月29日）；威尼斯于1457年6月复取之，继而媾和。', dict(source=SRC_W)),
    ('Battle of Albulena', '阿尔布莱纳之战', 'evt.battle', 1457, 1457, [(KAS, 'party', ''), (OTT, 'party', '')],
     'Skanderbeg routed the Ottoman army of Isa Bey Evrenoz near Lezhë (2 September 1457).', '斯坎德培于莱什附近击溃伊萨贝伊·埃夫雷诺兹之奥斯曼军（1457年9月2日）。', dict(source=SRC_K, wikidata='Q74072')),
    ('Siege of Krujë (1466–1467)', '克鲁亚之围（1466—1467年）', 'evt.siege', 1466, 1467, [(KAS, 'party', ''), (OTT, 'party', '')],
     'Mehmed II besieged Krujë and built Elbasan; Skanderbeg broke the siege with Venetian and Neapolitan help.', '穆罕默德二世围攻克鲁亚并筑爱尔巴桑；斯坎德培借威尼斯与那不勒斯之助解围。', dict(source=SRC_K, wikidata='Q960449')),
    ('Death of Skanderbeg', '斯坎德培之卒', 'evt.succession', 1468, 1468, [(KAS, 'affected', EN_)],
     'Skanderbeg died of fever at Lezhë (17 January 1468); Krujë passed to Venice.', '斯坎德培于莱什死于热病（1468年1月17日）；克鲁亚归威尼斯。', dict(source=SRC_K)),
    ('Ottoman tribute treaty with Ragusa (1458)', '奥斯曼与拉古萨之纳贡约（1458年）', 'evt.treaty', 1458, 1458, [(RAG, 'party', PH_), (OTT, 'party', '')],
     'Ragusa became a tributary of the sultan, keeping its self-government and gaining trading privileges.', '拉古萨成为苏丹之纳贡国，保有自治并获贸易特权。', dict(source=SRC_R)),
    ('1667 Dubrovnik earthquake', '1667年杜布罗夫尼克地震', 'evt.natural_disaster', 1667, 1667, [(RAG, 'affected', PH_)],
     'The earthquake of 6 April 1667 killed the rector and some 3,000 people and destroyed most of the city.', '1667年4月6日地震致总督及约三千人死亡，城市大部被毁。', dict(source=SRC_R, wikidata='Q2576277')),
    ('Renewed Hungarian protection of Ragusa (1684)', '拉古萨重订匈牙利保护（1684年）', 'evt.treaty', 1684, 1684, [(RAG, 'party', PH_), (HUN, 'party', '')],
     'Ragusa\'s envoys renewed the Visegrád agreement with Leopold I as King of Hungary for 500 ducats a year, while still recognising the Ottomans.', '拉古萨使节与作为匈牙利国王之利奥波德一世重订维舍格勒协定，岁贡五百杜卡特，同时仍承认奥斯曼。', dict(source=SRC_R)),
    ('Siege of Ragusa (1806)', '拉古萨之围（1806年）', 'evt.siege', 1806, 1806, [(RAG, 'affected', PH_), (FRE, 'party', '')],
     'After Lauriston occupied the city (26 May 1806) Russian and Montenegrin forces besieged it until Molitor relieved it.', '洛里斯东占领该城（1806年5月26日）后，俄国与黑山军围攻之，至莫利托尔解围。', dict(source=SRC_R, wikidata='Q18199199')),
    ('Abolition of the Republic of Ragusa', '拉古萨共和国之废除', 'evt.annexation', 1808, 1808, [(RAG, 'affected', EN_), (FRE, 'party', '')],
     'Marshal Marmont proclaimed the republic abolished (31 January 1808) and joined it to the Napoleonic Kingdom of Italy.', '马尔蒙元帅宣布废除共和国（1808年1月31日），并入拿破仑意大利王国。', dict(source=SRC_R))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop("source", W), **kw))
for eid, pid_, role, mk, nen, nzh, src in [
        ('E05345', LOS, 'party', ST_, 'Pjetër Losha led the Albanian clans', '佩特·洛沙率阿尔巴尼亚诸氏族', SRC_W),
        ('E05345', SHP, 'party', ST_, 'Gjin Bua Shpata fought with the Albanian clans', '金·布阿·什帕塔与阿尔巴尼亚诸氏族共战', SRC_W),
        ('E05345', TOP, 'party', '', 'Karl Thopia led the Albanians (enwiki)', '卡尔·托皮亚率阿尔巴尼亚人（英文维基）', SRC_W),
        ('E05389', TOP, 'party', '', 'Karl Thopia called in the Ottomans and recovered Durrës', '卡尔·托皮亚召奥斯曼并收复都拉斯', SRC),
        ('E05389', VAL, 'party', PH_, 'Balša II, lord of Valona, was killed', '发罗拉领主巴尔沙二世阵亡', SRC),
        ('E03438', MUZ, 'party', '', 'Teodor II Muzaka fought and was killed', '特奥多尔二世·穆扎卡参战阵亡', SRC_W),
        ('E05398', KAS, 'party', ST_, 'Skanderbeg deserted the Ottoman army at Niš during the crusade', '斯坎德培于十字军期间在尼什脱离奥斯曼军', SRC_K),
        ('E05398', ARI, 'party', ST_, 'Gjergj Arianiti rose against the Ottomans in August 1443', '久尔吉·阿里亚尼蒂于1443年8月起事反奥斯曼', SRC_W),
        ('E05404', DUK, 'party', EN_, 'Lekë Dukagjini fought for Venice; the fall of Shkodër ended the resistance', '莱卡·杜卡吉尼为威尼斯作战；斯库台陷落终结抵抗', SRC_W),
        ('E03444', RAG, 'affected', PH_, 'Mohács ended the Hungarian protection of Ragusa', '莫哈奇之战终结匈牙利对拉古萨之保护', SRC_R),
        ('E03447', RAG, 'affected', '', 'Ragusa ceded Neum and Sutorina to the Ottomans to keep Venice off its borders', '拉古萨割内乌姆与苏托里纳予奥斯曼，使威尼斯不得与之接壤', SRC_R),
        ('E04223', RAG, 'affected', '', 'Tilsit confirmed France in Dalmatia and Kotor', '提尔西特条约确认法国据有达尔马提亚与科托尔', SRC_R)]:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=src)

# ------------------------------------------------------------------ 8. flags (§7c, strict): Ragusa's St Blaise flag (notes/scripts/s271_flag_check.py)
d.add_flag(RAG, start=1358, end=1808, commons_file='St. Blaise - State Flag of the Ragusan Republic.svg', evidence='attested', source=SRC_W,
           name_en='Flag of Saint Blaise', name_zh='圣布莱斯旗', certainty=PR,
           note_en='White with the figure and initials of Saint Blaise, the city\'s patron, the state flag and ensign of the republic (enwiki "Flag of Dubrovnik", '
           '"Republic of Ragusa"); the Commons drawing renders the variant with the saint\'s figure in the republic\'s colours. Use from 1358 is not dated more '
           'closely; the white Libertas flag was also flown.',
           note_zh='白底，饰城市主保圣人圣布莱斯之像与首字母，为共和国之国旗与船旗（英文维基“杜布罗夫尼克旗”“拉古萨共和国”）；维基共享资源之图以共和国之色绘有圣人像之变体。'
           '1358年起之使用未有更精确之年代；亦用白色“自由”旗。')

# ------------------------------------------------------------------ 9. administrations (W10): gaps and the years after the ends
AD = []
for kw in [
        dict(name_en='Arbanon under Epirus, Bulgaria and Nicaea (1216–1257)', name_zh='伊庇鲁斯、保加利亚与尼西亚之下之阿尔巴农（1216—1257年）', type='client_state', start=1216, end=1257,
             admin_polity_ids=f'{EPI};{BUL2};{BYZ}', native_polity_id=ARB, present_day_codes='ALB', certainty=PR, source=SRC_W,
             note_en='Gregory Kamonas and Golem held Arbanon under Epirus (to 1230), Ivan Asen II (to 1241) and then Nicaea, until Akropolites imposed a Byzantine administration (1256–1257).',
             note_zh='格雷戈里·卡莫纳斯与戈莱姆在伊庇鲁斯（至1230年）、伊万·阿森二世（至1241年）继而尼西亚之下据有阿尔巴农，至阿克罗波利特斯设拜占庭行政（1256—1257年）。'),
        dict(name_en='Angevin Kingdom of Albania (1272–1368)', name_zh='安茹阿尔巴尼亚王国（1272—1368年）', type='colony', start=1272, end=1368, admin_polity_ids=NAP, native_polity_id=ARB,
             present_day_codes='ALB', wikidata='Q2657134', certainty=C, source=SRC,
             note_en='Charles of Anjou\'s kingdom from Durazzo to Butrint, ruled by captains-general; reduced to Durazzo after 1281–1288 and held by the dukes of Durazzo until Karl Thopia took the city (1368; D3 a, recorded).',
             note_zh='安茹之查理自都拉佐至布特林特之王国，由总督统治；1281—1288年后仅余都拉佐，由都拉佐公爵据有，至卡尔·托皮亚取该城（1368年；D3 a，另行记录）。'),
        dict(name_en='Venetian Ragusa (1205–1358)', name_zh='威尼斯之拉古萨（1205—1358年）', type='colony', start=1205, end=1358, admin_polity_ids=VEN, native_polity_id=RAG,
             present_day_codes='HRV', certainty=C, source=SRC_R, note_en='The city under Venetian suzerainty, with a count appointed by Venice, until the Treaty of Zadar.',
             note_zh='威尼斯宗主权下之该城，伯爵由威尼斯任命，至扎达尔条约。'),
        dict(name_en='French Ragusa (1808–1814)', name_zh='法国之拉古萨（1808—1814年）', type='colony', start=1808, end=1814, admin_polity_ids=f'{FRE};{ITN}', native_polity_id=RAG,
             present_day_codes='HRV', certainty=C, source=SRC_R, note_en='Ragusa in the Napoleonic Kingdom of Italy and from 1809–1810 in the Illyrian Provinces, until the Ragusan rising and the Austrian occupation (1813–1814).',
             note_zh='拉古萨属拿破仑意大利王国，1809—1810年起属伊利里亚行省，至拉古萨起事与奥地利占领（1813—1814年）。'),
        dict(name_en='Austrian Ragusa (1814–1918)', name_zh='奥地利之拉古萨（1814—1918年）', type='colony', start=1814, end=1918, admin_polity_ids=f'{AUS};P01028', native_polity_id=RAG,
             present_day_codes='HRV', certainty=C, source=SRC_R, note_en='The circle of Ragusa in the Kingdom of Dalmatia, a Habsburg crownland (X1026), until 1918.',
             note_zh='哈布斯堡王领达尔马提亚王国之拉古萨区（X1026），至1918年。'),
        dict(name_en='Venetian Durazzo (1392–1501)', name_zh='威尼斯之都拉佐（1392—1501年）', type='colony', start=1392, end=1501, admin_polity_ids=VEN, native_polity_id=TOP,
             present_day_codes='ALB', certainty=C, source=SRC, note_en='Durrës, surrendered by Gjergj Thopia, under Venice until the Ottoman conquest (1501).', note_zh='久尔吉·托皮亚所献之都拉斯，属威尼斯至奥斯曼征服（1501年）。'),
        dict(name_en='Ottoman Albania: the sanjak of Albania (1415–1912)', name_zh='奥斯曼之阿尔巴尼亚：阿尔巴尼亚桑贾克（1415—1912年）', type='colony', start=1415, end=1912, admin_polity_ids=OTT, native_polity_id=TOP,
             present_day_codes='ALB', certainty=C, source=SRC, note_en='Krujë and central Albania in the sanjak of Albania (1415) and its successors, with the Skanderbeg years at Krujë (1443–1468) and Venetian Krujë (1468–1478) apart, until 1912.',
             note_zh='克鲁亚与阿尔巴尼亚中部属阿尔巴尼亚桑贾克（1415年）及其后继建制，斯坎德培据克鲁亚之年（1443—1468年）与威尼斯之克鲁亚（1468—1478年）除外，至1912年。'),
        dict(name_en='Venetian Krujë (1468–1478)', name_zh='威尼斯之克鲁亚（1468—1478年）', type='colony', start=1468, end=1478, admin_polity_ids=VEN, native_polity_id=KAS,
             present_day_codes='ALB', certainty=PR, source=SRC_K, note_en='Krujë, given to Venice after Skanderbeg\'s death, until the Ottoman siege of 1477–1478.', note_zh='斯坎德培卒后交予威尼斯之克鲁亚，至1477—1478年奥斯曼围攻。'),
        dict(name_en='Ottoman Valona: the sanjak of Avlona (1417–1912)', name_zh='奥斯曼之发罗拉：阿夫洛纳桑贾克（1417—1912年）', type='colony', start=1417, end=1912, admin_polity_ids=OTT, native_polity_id=VAL,
             present_day_codes='ALB', certainty=C, source=SRC, note_en='Valona, Kanina and Berat under the Ottomans (the Venetian occupation of 1690–1691 apart), until 1912.', note_zh='奥斯曼治下之发罗拉、卡尼纳与培拉特（1690—1691年威尼斯占领除外），至1912年。'),
        dict(name_en='Ottoman Gjirokastër (1418–1913)', name_zh='奥斯曼之吉罗卡斯特（1418—1913年）', type='colony', start=1418, end=1913, admin_polity_ids=OTT, native_polity_id=ZEN,
             present_day_codes='ALB;GRC', certainty=PR, source=SRC_W, note_en='The "land of Zenebishi" in the defter of 1431, with Thopia Zenebishi as an Ottoman vassal to 1434 (recorded), later the sanjak of Gjirokastër, until 1913.',
             note_zh='1431年税册所载“泽内比希之地”，托皮亚·泽内比希以奥斯曼藩属据之至1434年（另行记录），后为吉罗卡斯特桑贾克，至1913年。'),
        dict(name_en='Ottoman Dukagjin (1479–1912)', name_zh='奥斯曼之杜卡吉恩（1479—1912年）', type='colony', start=1479, end=1912, admin_polity_ids=OTT, native_polity_id=DUK,
             present_day_codes='ALB;XKX', certainty=C, source=SRC_W, note_en='The sanjak of Dukagjin, named after the family, and the highland tribes under the Kanun, until 1912.', note_zh='以该家族命名之杜卡吉恩桑贾克及习惯法下之高地部落，至1912年。'),
        dict(name_en='Ottoman Shkumbin lands (1462–1912)', name_zh='奥斯曼之什昆宾诸地（1462—1912年）', type='colony', start=1462, end=1912, admin_polity_ids=OTT, native_polity_id=ARI,
             present_day_codes='ALB;MKD', certainty=PR, source=SRC_W, note_en='The Arianiti lands after Gjergj Arianiti\'s death, in the sanjaks of Albania and Ohrid and later of Elbasan, until 1912.', note_zh='久尔吉·阿里亚尼蒂卒后之阿里亚尼蒂领地，属阿尔巴尼亚与奥赫里德桑贾克，后属爱尔巴桑桑贾克，至1912年。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
d.set_exclusion('X1120', source=SRC_W, reason='re-tested in S271 (D6 a): the Losha and Shpata despotates added; the record now covers the clans acting on their own',
                name_en='Albanian clans of Epirus acting on their own (the Malakasioi and Mazaraki, c. 1358–1400)', name_zh='自行其是之伊庇鲁斯阿尔巴尼亚诸氏族（马拉卡西与马扎拉基，约1358—1400年）',
                start='1358', end='1400', start_precision=CI, end_precision=CI, outcome='non_polity', related_polity_id=SHP,
                reason_en='Re-tested (S271, D6 a; deferred from S269): the lordships of Pjetër Losha at Arta (1359–1374) and of the Shpata (1359–1416) are polities (P02207, '
                'P02208). The clans that followed them, the Malakasioi and Mazaraki, also raided Ioannina on their own (1377, 1379, 1389) and made their own alliance with '
                'Shpata (1389): tribal groups without a government of their own (non_polity).',
                reason_zh='已再检验（S271，D6 a；自S269移来）：阿尔塔之佩特·洛沙领地（1359—1374年）与什帕塔家族之领地（1359—1416年）为政体（P02207、P02208）。追随彼等之马拉卡西与马扎拉基诸氏族'
                '亦自行侵掠约阿尼纳（1377、1379、1389年）并自与什帕塔结盟（1389年）：无自身政府之部落群体（非政权）。')
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Arbanon under Gregory Kamonas and Golem (1216–1257)', '格雷戈里·卡莫纳斯与戈莱姆治下之阿尔巴农（1216—1257年）', 1216, 1257, '', '', 'i5_v3', ARB, SRC_W,
         'Tested (S271, D1 a): after Demetrius Progoni\'s death Gregory Kamonas, married to his widow, and then Golem held Krujë under Theodore Komnenos Doukas of Epirus '
         '(to 1230), Ivan Asen II of Bulgaria (to 1241) and Nicaea; they changed sides between their overlords (Golem went over to John III in 1252) but are recorded '
         'with no war or treaty of their own against them (I5 V3), until Akropolites annexed Arbanon (1256–1257).',
         '已检验（S271，D1 a）：德米特里·普罗贡尼卒后，娶其遗孀之格雷戈里·卡莫纳斯继而戈莱姆在伊庇鲁斯之狄奥多尔·科穆宁·杜卡斯（至1230年）、保加利亚之伊万·阿森二世（至1241年）与尼西亚之下据克鲁亚；'
         '其在诸宗主间转换阵营（戈莱姆于1252年投约翰三世），然未见其自行对抗宗主之战争或条约（I5 V3），至阿克罗波利特斯并阿尔巴农（1256—1257年）。'),
        ('Angevin Kingdom of Albania (1272–1368)', '安茹阿尔巴尼亚王国（1272—1368年）', 1272, 1368, '', '', 'i1', NAP, SRC,
         'Tested (S271, screening C084; D3 a): Charles of Anjou, who had Manfred\'s Albanian conquests by the Treaty of Viterbo (1267), was proclaimed King of Albania '
         'by the nobles and citizens of Durazzo (1272) and ruled the kingdom through captains-general and a marshal, with its own treasury; its wars were the '
         'Angevins\' wars against Byzantium, and after 1288 (Durazzo again from 1304) it was a holding of the princes of Taranto and the dukes of Durazzo. A kingdom '
         'made by a foreign king\'s conquest and governed by his officers, not a realm that came to share a monarch (§3.2 v1.15): not de facto independent (I1). '
         'The Duchy of Durazzo is also in X1018. Administration A0549.',
         '已检验（S271，筛选C084；D3 a）：安茹之查理依维泰博条约（1267年）取得曼弗雷德在阿尔巴尼亚之征服地，经都拉佐贵族与市民拥立为阿尔巴尼亚国王（1272年），以总督与元帅治其王国，设独立之国库；'
         '其战争即安茹家族对拜占庭之战，1288年后（1304年起复据都拉佐）为塔兰托亲王与都拉佐公爵之领地。由外国君主征服所建、由其官员治理之王国，并非与他国共戴一君之王国（§3.2 v1.15）：'
         '非事实独立（I1）。都拉佐公国亦见X1018。管辖地A0549。'),
        ('Albanian lords under the Angevins, Byzantium and Serbia (c. 1279–1355)', '安茹、拜占庭与塞尔维亚治下之阿尔巴尼亚诸领主（约1279—1355年）', 1279, 1355, CI, '', 'i5_v3', NAP, SRC_W,
         'Tested (S271, screening C084): Andrea I and Andrea II Muzaka (sebastokrator and marshal of the Angevin kingdom, despot), Tanusio Thopia (count of Mat, 1328), '
         'the Mataranga and the Gropa of Ohrid held their lands as barons of the Angevin kingdom, Byzantine title-holders or, after 1343, under Dušan; their '
         'revolts (1319, 1335–1341) were waged for one overlord against another (I5 V3). Their independent lordships from 1355 are P02205 and P02206.',
         '已检验（S271，筛选C084）：安德烈亚一世与二世·穆扎卡（至尊者兼安茹王国元帅、专制君主）、塔努西奥·托皮亚（1328年马特伯爵）、马塔兰加家族与奥赫里德之格罗帕家族，'
         '以安茹王国男爵、拜占庭头衔持有者或1343年后杜尚之臣属据其土地；其起事（1319、1335—1341年）乃为一宗主对抗另一宗主（I5 V3）。其1355年起之独立领地见P02205与P02206。'),
        ('Thopia lands after 1392 (Krujë, 1392–1415)', '1392年后之托皮亚领地（克鲁亚，1392—1415年）', 1392, 1415, '', '', 'i5_v3', VEN, SRC_W,
         'Tested (S271, screening C084): after Durrës passed to Venice, Krujë was held by Helena Thopia and her Venetian husband Marco Barbarigo (under Venetian '
         'suzerainty, then going over to the Ottomans), Konstantin Balsha (an Ottoman vassal, 1394–1402) and Niketa Thopia (recognised by Venice as governor and '
         'serving under Venetian vassalage, 1403–1415): vassal lords of Venice or the sultan (I5 V3), until the Ottomans took Krujë (1415).',
         '已检验（S271，筛选C084）：都拉斯归威尼斯后，克鲁亚先后为海伦娜·托皮亚及其威尼斯籍夫马尔科·巴尔巴里戈（初在威尼斯宗主权下，后投奥斯曼）、康斯坦丁·巴尔沙（奥斯曼藩属，1394—1402年）'
         '与尼基塔·托皮亚（威尼斯承认为总督，在威尼斯藩属下效力，1403—1415年）所据：皆为威尼斯或苏丹之藩属领主（I5 V3），至奥斯曼取克鲁亚（1415年）。'),
        ('Northern Albanian lordships under Ottoman and Venetian suzerainty (c. 1389–1444)', '奥斯曼与威尼斯宗主权下之阿尔巴尼亚北部诸领地（约1389—1444年）', 1389, 1444, CI, '', 'i5_v3', OTT, SRC_W,
         'Tested (S271, screening C084; D4 a, D7 a): Gjon Kastrioti (lord of Mat, an Ottoman vassal from 1415 and a Venetian citizen from 1413, whose sons were '
         'hostages at the Porte), the Dukagjini before 1446 (Ottoman vassals 1398–1402, later vassals of the Zaharia), Koja and Lekë Zaharia of Sati and Dagnum '
         '(1396–1444), Dhimitër Jonima, the Spani of Drivasto and the Dushmani of Zadrima served the sultan\'s or Venice\'s wars (Ankara, 1402; Lazarević\'s war, '
         '1421–1423) and changed suzerains by bargain (I5 V3). The revolt of 1432–1436 is the nominal start of P02211.',
         '已检验（S271，筛选C084；D4 a，D7 a）：金·卡斯特里奥蒂（马特领主，1415年起为奥斯曼藩属，1413年起为威尼斯公民，其子为高门人质）、1446年前之杜卡吉尼家族（1398—1402年为奥斯曼藩属，后为扎哈里亚家族之藩属）、'
         '萨蒂与达格努姆之科亚与莱卡·扎哈里亚（1396—1444年）、迪米特尔·约尼马、德里瓦斯托之斯帕尼家族与扎德里马之杜什马尼家族，为苏丹或威尼斯作战（安卡拉，1402年；拉扎列维奇之战，1421—1423年），'
         '并以交易更换宗主（I5 V3）。1432—1436年起事为P02211之名义起始。'),
        ('League of Lezhë (1444–1479)', '莱什同盟（1444—1479年）', 1444, 1479, '', '', 'non_polity', KAS, SRC_K,
         'Tested (S271, screening C084; D4 a): the alliance made at Lezhë (2 March 1444) by the Kastrioti, Arianiti, Zaharia, Dukagjini, Muzaka, Spani, Dushmani, '
         'Thopia, Balšić and Crnojević lords, with Skanderbeg as captain; each lord kept his own domain and affairs and Skanderbeg had no right to interfere '
         '(enwiki; History Files). The Balšići and Crnojevići left at once, and by 1450 only the core under Skanderbeg and Arianiti fought on; enwiki calls it '
         'the first unified Albanian state while noting that others see a military league. An alliance of polities and lords, not a polity (I5 v1.12); its members '
         'that pass are P02210, P02211 and P02212 (D4 b, D7 b).',
         '已检验（S271，筛选C084；D4 a）：卡斯特里奥蒂、阿里亚尼蒂、扎哈里亚、杜卡吉尼、穆扎卡、斯帕尼、杜什马尼、托皮亚、巴尔希奇与茨尔诺耶维奇诸领主于莱什所结之同盟（1444年3月2日），推斯坎德培为统帅；'
         '各领主保有己地及其事务，斯坎德培无权干涉（英文维基；History Files）。巴尔希奇与茨尔诺耶维奇家族随即退出，至1450年仅斯坎德培与阿里亚尼蒂之核心继续作战；英文维基称之为首个统一之阿尔巴尼亚国家，'
         '亦述他人视之为军事同盟。为政体与领主之同盟，非政体（I5 v1.12）；其合格成员为P02210、P02211与P02212（D4 b，D7 b）。'),
        ('Muzaka at Berat and Gjirokastër after the conquest (1418–1455)', '征服后培拉特之穆扎卡家族与吉罗卡斯特（1418—1455年）', 1418, 1455, '', '', 'i5_v3', OTT, SRC_W,
         'Tested (S271): Thopia Zenebishi held Gjirokastër as an Ottoman vassal until he was deposed (1418–1434) and Simon Zenebishi held Strovili with Venetian and '
         'then Neapolitan backing (1443–1461); Teodor III Muzaka governed Berat after its conquest, rose in 1437–1438 and joined the League of Lezhë (1444) until the '
         'Ottomans took the castle (1450), and Karl Muzaka Thopia held Berat for the league until 1455: vassals or members of the league (I5 V3).',
         '已检验（S271）：托皮亚·泽内比希以奥斯曼藩属据吉罗卡斯特至被废（1418—1434年），西蒙·泽内比希借威尼斯继而那不勒斯之支持据斯特罗维利（1443—1461年）；特奥多尔三世·穆扎卡于培拉特被征服后治理之，'
         '1437—1438年起事并加入莱什同盟（1444年），至奥斯曼取其城堡（1450年），卡尔·穆扎卡·托皮亚为同盟据培拉特至1455年：皆为藩属或同盟成员（I5 V3）。'),
        ('Commune of Ragusa before 1205', '1205年以前之拉古萨公社', 1050, 1205, CI, '', 'defer', BYZ, SRC_R,
         'Tested (S271; not in the screening): the commune under Byzantine overlordship (with Venetian 1000–1030 and Norman 1081–1085, 1172, 1189–1190 interludes), '
         'with its own priors and counts and its own treaties with Serbia (1186), Bosnia (Kulin\'s charter, 1189) and Pisa; whether it acted as a state of its own '
         'between these overlords needs sources not read here (defer; re-test at the G11 close).',
         '已检验（S271；不在筛选中）：拜占庭宗主权下之公社（间有1000—1030年威尼斯及1081—1085、1172、1189—1190年诺曼统治），自有执政与伯爵，自与塞尔维亚（1186年）、波斯尼亚（库林特许状，1189年）及比萨订约；'
         '其在诸宗主之间是否自为一国，需此处未读之资料（暂缓；于G11收尾时再检验）。'),
        ('Ragusan rising and provisional government (1813–1814)', '拉古萨起事与临时政府（1813—1814年）', 1813, 1814, '', '', 'i3', AUS, SRC_R,
         'Tested (S271): the Ragusan rising against the French (1813) and the nobles\' attempt to restore the republic were overtaken by the Austrian occupation '
         '(January 1814) and the Congress of Vienna; no government held territory for about a year (I3).',
         '已检验（S271）：拉古萨反法起事（1813年）及贵族复国之图，为奥地利占领（1814年1月）与维也纳会议所取代；无政府据地约一年（I3）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (RAG, 'Republic of Ragusa', 'same', 'Q208169', 'Snapshots 1385–1808 (0.54 to 1.54 thousand km²; no layer 1358–1384)', '快照1385—1808年（540至1540平方公里；1358—1384年无图层）'),
        (VAL, 'Principality of Valona', 'same', 'Q7245121', 'Snapshots 1333–1374 (0.77 thousand km², the city only; date_check: from 1333, before the start in 1355)', '快照1333—1374年（770平方公里，仅城市；date_check：始于1333年，早于1355年之起始）'),
        (VAL, 'Principality of Valona and Kanina', 'same', 'Q7245121', 'Snapshots 1395–1421 (6.06 thousand km²; date_check: 1418–1421 after the end in 1417)', '快照1395—1421年（6060平方公里；date_check：1417年终止后之1418—1421年）'),
        (SHP, 'Despotate of Arta', 'same', 'Q2331954', 'Snapshots 1375–1421 (10.9 thousand km²; date_check: 1417–1421 after the end in 1416)', '快照1375—1421年（1.09万平方公里；date_check：1416年终止后之1417—1421年）'),
        (TOP, 'Albanian Principalities', 'part', 'Q2658979', 'A composite of the Albanian lordships 1375–1421 (69.5 to 12.2 thousand km²): the Thopia, Muzaka and other lands drawn as one', '阿尔巴尼亚诸领地之复合图层1375—1421年（6.95万至1.22万平方公里）：托皮亚、穆扎卡及其他领地绘为一体'),
        (MUZ, 'Albanian Principalities', 'part', 'Q2658979', 'A composite of the Albanian lordships 1375–1421; the Muzaka lands are inside it', '阿尔巴尼亚诸领地之复合图层1375—1421年；穆扎卡领地在其中')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B); Western Qin (no. 6: C C C C C C, a typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
SMW = g('C', 'Wars of a small lordship.', '小领地之战事。')
FEU = g('C', 'A lordship of a house with its kin and clan heads.', '家族与族人及氏族首领共治之领地。')
AGR = g('C', 'Pastoral and agrarian economy with some trade.', '牧农经济兼有贸易。')
CLAN = g('D', 'Clan warfare and a weak central power.', '氏族纷争，中央权力薄弱。')
LOSS = g('D', 'Defeat and loss of territory.', '战败失地。')
TRADE = g('B', 'Coastal trade with Venice and Ragusa.', '与威尼斯及拉古萨之沿海贸易。')
OLIG = g('B', 'A stable aristocratic constitution with councils and a monthly rector.', '议会与月任总督之稳定贵族宪制。')
NEUT = g('C', 'No army of note; security by tribute and diplomacy.', '无可称之军队；以纳贡与外交保安全。')
RT = {
  ARB: [CC(g('C', 'Via Egnatia trade and pastoral economy.', '埃格纳提亚大道贸易与畜牧经济。'), SMW, OC, NT, FEU, ORD)],
  RAG: [CC(g('B', 'Caravan trade with the Balkan interior and Adriatic shipping.', '与巴尔干内陆之商队贸易及亚得里亚海航运。'), NEUT, g('B', 'Gothic and early Renaissance building; the Rector\'s Palace.', '哥特与早期文艺复兴建筑；总督府。'), NT, OLIG,
            g('B', 'Early public health: the quarantine of 1377.', '早期公共卫生：1377年之检疫隔离。')),
        CC(g('A', 'A leading carrier of the Ottoman trade with privileged access to the Black Sea.', '奥斯曼贸易之主要承运者，享有进入黑海之特权。'), NEUT, g('B', 'Ragusan humanism and the first vernacular poets.', '拉古萨人文主义与首批方言诗人。'), NT, OLIG, ORD),
        CC(g('B', 'A large merchant fleet and consulates across the Mediterranean.', '庞大商船队与遍布地中海之领事馆。'), NEUT, g('A', 'Držić, Gundulić and the Ragusan literature.', '德尔日奇、贡杜利奇与拉古萨文学。'), NT, OLIG, ORD),
        CC(g('D', 'The earthquake destroyed the city and its trade.', '地震毁城并毁其贸易。'), NEUT, OC, NT, g('C', 'Government rebuilt under the threat of annexation.', '于吞并威胁下重建政府。'),
           g('D', 'Earthquake deaths and the loss of patrician families.', '地震死难与贵族世家之损失。')),
        CC(TRADE, NEUT, g('B', 'Baroque rebuilding and the scholarship of Bošković.', '巴洛克式重建与博什科维奇之学术。'), NT, OLIG, ORD),
        CC(g('D', 'Occupation, siege and the plundering of the villas.', '占领、围城与别墅遭劫。'), g('D', 'Occupied without resistance.', '未抵抗即被占领。'), OC, NT,
           g('D', 'The Senate under French command.', '法军节制下之元老院。'), ORD)],
  VAL: [CC(TRADE, SMW, OC, NT, g('C', 'A Byzantine-style court under a despot.', '专制君主之拜占庭式宫廷。'), ORD),
        CC(TRADE, g('C', 'Balša II\'s wars for Durazzo.', '巴尔沙二世争夺都拉佐之战。'), OC, NT, FEU, ORD),
        CC(TRADE, g('D', 'Unable to defend itself; repeated offers to Venice.', '无力自守；屡欲献地威尼斯。'), OC, NT, FEU, ORD)],
  MUZ: [CC(AGR, g('B', 'Victories over the Serbian lords at Pelister.', '于佩利斯特尔胜塞尔维亚诸领主。'), OC, NT, FEU, ORD),
        CC(AGR, LOSS, OC, NT, g('D', 'A divided inheritance under Ottoman pressure.', '奥斯曼压力下之分割继承。'), ORD)],
  TOP: [CC(AGR, g('B', 'Won central Albania and broke the Angevin hold.', '取阿尔巴尼亚中部并破安茹之据点。'), OC, NT, FEU, ORD),
        CC(g('B', 'Durrës and its salt and sea trade.', '都拉斯及其盐业与海上贸易。'), SMW, g('B', 'Saint Jovan Vladimir\'s church near Elbasan.', '爱尔巴桑附近之圣约万·弗拉迪米尔教堂。'), NT, FEU, ORD)],
  LOS: [CC(AGR, SMW, OC, NT, CLAN, ORD)],
  SHP: [CC(AGR, SMW, OC, NT, CLAN, ORD),
        CC(AGR, g('B', 'Defeated and captured the Hospitaller Grand Master.', '败并俘医院骑士团大团长。'), OC, NT, FEU, ORD),
        CC(AGR, LOSS, OC, NT, g('D', 'Civil war among the Shpata heirs.', '什帕塔家族继承人之内战。'), ORD)],
  ZEN: [CC(AGR, SMW, OC, NT, CLAN, ORD)],
  KAS: [CC(AGR, g('A', 'Defeated larger Ottoman armies and held Krujë.', '击败更大之奥斯曼军并守住克鲁亚。'), OC, NT, g('C', 'Captain of a league of lords.', '诸领主同盟之统帅。'), ORD),
        CC(AGR, g('A', 'A quarter century of victories against the Ottomans.', '对奥斯曼二十五年之胜绩。'), OC, NT, FEU, g('D', 'Devastation of the countryside by yearly invasions.', '年年入侵使乡村残破。'))],
  ARI: [CC(AGR, g('B', 'Won repeated victories over Ottoman armies.', '屡败奥斯曼军。'), OC, NT, FEU, ORD)],
  DUK: [CC(AGR, SMW, g('B', 'The Kanun of Lekë Dukagjini, the northern customary law.', '莱卡·杜卡吉尼法典，北方习惯法。'), NT, CLAN, ORD)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC_P[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1], '| union', UN)
