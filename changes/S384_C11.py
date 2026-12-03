"""S384 — Stage 3 close sessions C11 (odds and ends) and C11a (Chinese polity names), in one script.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S384-C11.md; applied 2026-12-02, Xuhui: "OK we can use a. All other approved."):
 C11
  D1  V12 scope: the validator counts the present-day codes of administrations as used (schema v1.16, scripts/validate.py,
      saved with the proposal); the three unused terms of closed regions deleted (place.nyanza, place.quetzaltenango,
      title.secretary_of_the_congress).
  D2  X0324 (Pangasinan, filter): related polity Tondo (P00374), the bayan with which its envoys came (the Ming "Lüsong").
  D3  The Mongolian People's Republic re-tested on T3 (S176 R5 a): passes 1924–1990; the re-test recorded in its span note.
  D4  Massalia added (c. 600–49 BCE; the G10 omission noted in S250 §7).
  D5  Former Yan: "Nominal start: 321" (Murong Hui created Duke of Liaodong by Jin), as Dai is counted from its dukedom.
  D6  Johor: administrations for Johor-Riau as a VOC fief (1784–1824) and the Johor mainland under the British-recognised
      sultans (1824–1855).
  D7  Flags with a dated description: the Nationalist bicolour (Spanish State 1936–1938), the Duchy of Lucca (1817–1818,
      1818–1824, 1824–1847), the civil tricolour of Andorra (1866–1993), Aceh's Sword Standard, the Safavid lion-and-sun
      flag (1576–1666).
  D8  The other carried G01/G02 items closed without data change (report §2).
  D9  The possible later screens moved to the Maintenance series (roadmap only).
 C11a
  D10 The 13 polity names and 6 qualifiers written with 之 rewritten in natural Chinese.
  D11 32 alternative names with 之 rewritten; the 12 idiomatic ones (之地 "land of", the Malay state titles 之邦) kept.
  D12 The Guarded Domains of Iran (P00761, P00879, P00903): 伊朗保守王国 (a mistranslation: 保守 = conservative) -> 伊朗,
      the dynasty in the qualifier; 伊朗守疆王国 (zhwiki's current rendering) added as an alternative name (Xuhui, S384).
  D13 Princely states named "X State" -> X土邦 (eight), Cutch 卡奇, the Dervish State 德尔维希国, Bagratid Armenia
      巴格拉图尼王朝亚美尼亚.
  D14 The other differences from the zhwiki titles kept (list notes/review/S384-C11a-zh-check.csv).
Run from the repo root:  python changes/S384_C11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
from nominal_labels import check as nl_check

SES = 'S384'
DATE = '2026-12-02'
d = Data('.', session=SES)
W = 'enwiki'
T, F = 'true', 'false'
CT, PB, DP = 'certain', 'probable', 'disputed'

S = dict(
    RECW=('enwiki_c11_s384', 'English Wikipedia, "Massalia", "Murong Hui", "Peljidiin Genden", "Anandyn Amar", "Mongolian People\'s Republic", '
          '"Chalit Pukbhasuk", "Council for National Security", "Wa State", "Flag of Brunei", "Flag of Andorra", "Flag of Spain", '
          '"Francoist Spain", "Duchy of Lucca", "Republic of Lucca", "Papal States", "Flag of Aceh", "Aceh Sultanate", "Lion and Sun", '
          '"Safavid Iran" (built-in browser, through the API, S384)', 'https://en.wikipedia.org/wiki/Massalia', ''),
    ZMH=('zhwiki_murong_hui_s384', 'Chinese Wikipedia, "慕容廆" (built-in browser, S384)', 'https://zh.wikipedia.org/wiki/慕容廆',
         'Taikang 10 (289): submitted to Jin and named Commander of the Xianbei (鲜卑都督); Yongjia 1 (307): styled himself Grand Chanyu '
         'of the Xianbei; Taixing 4 (321): created Duke of Liaodong (遼東郡公) with the governorship of Ping province.'),
    CMF=('commons_flags_s384', 'Wikimedia Commons, file descriptions of "Safavid Flag.svg", "Flag of the Bando Nacional (1936–1938).svg", '
         '"Flag of the Duchy of Lucca (1815-1818).svg", "Second Flag of the Duchy of Lucca (1818-1824).svg", "Third Flag of the Duchy of '
         'Lucca.svg", "Flag of Andorra (civil).svg", "Flag of Aceh Sultanate.svg" (through the enwiki API, S384)',
         'https://commons.wikimedia.org/wiki/File:Safavid_Flag.svg',
         'Safavid Flag.svg: "Flag of the Safavid Dynasty from 1576 to 1666"; Second Flag of Lucca: decreed by Maria Luisa on 7 November 1818; '
         'Third Flag: the second official flag of the duchy.'),
    ZHT=('zhwiki_titles_s384', 'Chinese Wikipedia page titles (zh-cn variant) of the 1,365 polities whose enwiki article has a Chinese '
         'interlanguage link, read through the enwiki langlinks and zhwiki variant-title APIs (S384, C11a)', 'https://zh.wikipedia.org/', ''),
)
S['ZGD'] = ('zhwiki_guarded_domains_s384', 'Chinese Wikipedia, "伊朗守疆王國" (created 28 June 2025 as "伊朗保守王國"; moved on 7 April 2026, '
            'summary "翻譯詞不達意"), with "萨非帝国" and "阿夫沙尔王朝" giving the official name as 伊朗守疆王国 (built-in browser, S384)',
            'https://zh.wikipedia.org/wiki/伊朗守疆王國', 'A web search found no Chinese use of 伊朗保守王国 outside Wikipedia mirrors.')
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(x for x in a if x).split(';')))
RECW, ZMH, CMF, ZHT, ZGD = (S[k][0] for k in ('RECW', 'ZMH', 'CMF', 'ZHT', 'ZGD'))

def check_notes(en, zh):
    bad = nl_check(en, zh)
    if bad:
        raise SystemExit(f'nominal labels: {bad}\n{en}\n{zh}')

def span_row(pid, no=1):
    return next(s for s in d.spans(pid) if s['span_no'] == str(no))

# ================================================================ C11
# ---------------------------------------------------------------- D1 V12 scope: unused terms of closed regions
for voc, tid, why in (('places', 'place.nyanza', 'Rwanda\'s royal seat from 1899, after the kingdom\'s end (1897); used by no row'),
                      ('places', 'place.quetzaltenango', 'used by no row (the Kʼicheʼ entries name Qʼumarkaj)'),
                      ('titles', 'title.secretary_of_the_congress', 'used by no row')):
    d.delete_term(voc, tid, reason=f'C11 (S384) D1 a: {why}', source=W)

# ---------------------------------------------------------------- D2 X0324
x = d.exclusion('X0324')
d.set_exclusion('X0324', source=x['source'], related_polity_id='P00374',
                reason_en=x['reason_en'] + '. Related polity Tondo (P00374), the leading bayan of the Lüsong with whose envoys it came (C11, S384 D2 a)',
                reason_zh=x['reason_zh'] + '。相关政权为汤都（P00374），即其使者随之入贡之吕宋首要巴扬（C11，S384 D2 a）',
                reason='C11 (S384) D2 a: V40 (a filter record names the system)')

# ---------------------------------------------------------------- D3 the MPR re-tested on T3
s = span_row('P01092')
MPR_EN = (' T3 re-test (C11, S384 D3 a; S176 R5 a): the MPR passes from 1924 to 1990. Moscow and the Comintern pressed every leadership '
          'change of 1928, 1932, 1936 and 1939 (Genden\'s fall in March 1936 was "Soviet-orchestrated"; Amar was denounced in the Central '
          'Committee in March 1939 and sent to the USSR), but each was carried out by the MPRP\'s own congress, Central Committee and '
          'Khural, with no government deposed by the patron\'s army or installed from outside (unlike Tuva in 1929 and Khorezm in 1921); '
          'the same reading as the Eastern Bloc people\'s republics. China recognised it in 1946, the United Nations admitted it in 1961.')
MPR_ZH = ('T3复检（C11，S384 D3 a；S176 R5 a）：蒙古人民共和国1924—1990年通过。1928、1932、1936、1939年之历次领导更迭皆受莫斯科与共产国际施压'
          '（1936年3月根敦之倒台系“苏联策划”；1939年3月阿玛尔于中央委员会遭揭发并被送往苏联），然皆由人民革命党自身之大会、中央委员会与呼拉尔执行，'
          '无政府为宗主国军队所废或自外部扶立（与1929年之图瓦及1921年之花剌子模不同）；与东欧集团诸人民共和国同一读法。中国于1946年承认之，联合国于1961年接纳之。')
d.set_span('P01092', 1, source=X2(s['source'], RECW), note_en=s['note_en'] + MPR_EN, note_zh=s['note_zh'] + MPR_ZH)

# ---------------------------------------------------------------- D4 Massalia added
d.add_term('places', id='place.massalia', en='Massalia', zh='马萨利亚', modern_en='Marseille', modern_zh='马赛', country='FRA',
           lat='43.2965', lon='5.3698', source=W)
d.request_wikidata('places', 'place.massalia', 'Marseille')
MS_SRC = X2(W, RECW)
MS_EN = ('C11 (S384) D4 a; S250 §7 (a G10 omission). The Ionian Greek polis founded by settlers from Phocaea about 600 BCE east of the '
         'Rhône (reinforced after the Persian capture of Phocaea, 545), the centre of Greek trade in the western Mediterranean. Greek '
         'poleis count by F3 alone (I6): Massalia founded and held its own colonies and trading posts along the coast from Nikaia and '
         'Antipolis to Agathe (Olbia c. 325, Tauroentium early 3rd century, Antipolis and Nikaia mid-3rd century) and, after Carthage left '
         'the Iberian coast (201), dominated the Gulf of Lion. Ruled as an oligarchic republic by an assembly of 600 timouchoi electing 15 '
         'magistrates, three of them executive; a faithful ally of Rome through the Punic Wars with its own navy. Ends 49 BCE: having '
         'sided with Caesar\'s opponents, the city was besieged and surrendered to Caesar\'s army and lost most of its territory. Nominal '
         'end: c. 300 (a nominally free allied city under Rome after 49 BCE; a civitas of the Empire at the latest by about 300 CE). '
         'Evidence tier A (I4 v1.24): contemporary Greek and Roman records (Herodotus, Thucydides, Caesar). Start approximate; no ruler is '
         'recorded by name (the magistrates are anonymous). Only Wikipedia was read for this record; certainty probable.')
MS_ZH = ('C11（S384）D4 a；S250 §7（G10遗漏）。约前600年由福西亚移民于罗讷河以东所建之伊奥尼亚希腊城邦（福西亚为波斯所占后（前545年）再获增援），'
         '西地中海希腊贸易之中心。希腊城邦仅以F3计（I6）：马萨利亚自建并据有沿岸殖民地与商站，自尼凯亚、安提波利斯至阿加忒'
         '（约前325年奥尔比亚，前3世纪初陶罗恩提翁，前3世纪中叶安提波利斯与尼凯亚），迦太基退出伊比利亚海岸（前201年）后称雄利翁湾。'
         '为寡头共和国，由六百名“荣誉者”（timouchoi）组成之会议选出十五名执政官，其中三人掌行政；布匿战争中始终为罗马之忠实盟友，自有海军。'
         '前49年终：因附凯撒之敌，城遭围攻，向凯撒军投降，并失大部领土。名义终止：约300年（前49年后名义上为罗马之自由同盟城市；至迟约公元300年为帝国之一城市）。'
         '证据等级A（I4 v1.24）：有同时代希腊与罗马记载（希罗多德、修昔底德、凯撒）。起点为约数；无具名统治者（执政官未见名录）。此记载仅据维基百科；确定性为probable。')
check_notes(MS_EN, MS_ZH)
MASS = d.add_polity(
    fields={'name_en': 'Massalia', 'name_zh': '马萨利亚', 'region_id': 'reg.west_europe', 'present_day_codes': 'FRA',
            'evidence_tier': 'A', 'wikidata': 'Q2566850', 'enwiki': 'Massalia'},
    spans=[{'start': -600, 'end': -49, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': PB, 'source': MS_SRC,
            'note_en': MS_EN, 'note_zh': MS_ZH}],
    phases=[{'start': -600, 'end': -218, 'name_en': 'Phocaean colony and its outposts', 'name_zh': '福西亚殖民城邦及其据点',
             'note_en': 'Long phase: no change of constitution or decisive change of territory is recorded before the Second Punic War. '
                        'From the foundation (c. 600 BCE): the second wave of Phocaeans (545), the trade up the Rhône, Euthymenes\' voyage to '
                        'the African coast and Pytheas\' to north-western Europe, the 4th- and 3rd-century colonies, until the Second Punic War (218).',
             'note_zh': '长阶段：第二次布匿战争以前未见政制变更或决定性之领土变化。自建城（约前600年）起：福西亚人第二批移民（前545年），溯罗讷河之贸易，'
                        '欧提墨涅斯航至非洲海岸与皮西亚斯航至西北欧，前4至前3世纪之殖民地，至第二次布匿战争（前218年）止。'},
            {'start': -218, 'end': -49, 'name_en': 'Rome\'s ally on the Gulf of Lion', 'name_zh': '利翁湾上之罗马盟邦',
             'note_en': 'Long phase: the alliance with Rome and the oligarchic constitution held unchanged until the siege. From the Second Punic '
                        'War (218): Massalia\'s fleet beside Rome\'s, the dominance of the Gulf of Lion after Carthage left Iberia, Rome\'s wars '
                        'for Massalia against the Salluvii (125–123) and the province of Narbonensis around it, until Caesar\'s siege (49).',
             'note_zh': '长阶段：与罗马之同盟及寡头政制维持不变直至被围。自第二次布匿战争（前218年）起：马萨利亚舰队与罗马并肩，迦太基退出伊比利亚后称雄利翁湾，'
                        '罗马为马萨利亚征讨萨卢维人（前125—前123年）并于其周围设纳博讷行省，至凯撒之围（前49年）止。'}],
    ratings={}, source=MS_SRC, reason_en='C11 (S384) D4 a: Massalia passes I1–I4 and F3 (S250 §7)')
for s0, e0 in ((-600, -49),):
    for attr_, val, role, prim, nen, nzh, cert in [
            ('ethnic_group', 'eth.greek', 'ruling', T, 'Ionian Greeks of Phocaean descent', '福西亚裔之伊奥尼亚希腊人', CT),
            ('language', 'lang.ancient_greek', 'official', T, 'Ionic Greek', '伊奥尼亚希腊语', CT),
            ('language', 'lang.gaulish', 'predominant', F, 'Gaulish in the hinterland, written in Greek letters', '腹地之高卢语，以希腊字母书写', PB),
            ('religion', 'rel.ancient_greek_polytheism', 'official', T, 'The cults of the Greek gods (Artemis of Ephesus, Apollo Delphinios)',
             '希腊诸神之祭祀（以弗所之阿耳忒弥斯、海豚阿波罗）', CT),
            ('capital', 'place.massalia', 'seat', T, 'Massalia (Marseille)', '马萨利亚（马赛）', CT),
            ('government_type', 'gov.rep', '', T, 'Oligarchic republic: an assembly of 600 timouchoi electing 15 magistrates, three of them executive',
             '寡头共和国：六百名“荣誉者”之会议选出十五名执政官，其中三人掌行政', PB)]:
        d.add_attribute(MASS, attr_, val, role, source=MS_SRC, start=s0, end=e0, is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
d.add_name(MASS, 'official', 'Massaliotes', '马萨利亚人', start=-600, end=-49, source=MS_SRC,
           note_en='The state\'s own name (the people of the Massaliotes)', note_zh='该国自称（马萨利亚人民）')
d.add_name(MASS, 'alternative', 'Massilia', '马西利亚', start=-600, end=-49, source=MS_SRC, note_en='The Latin name', note_zh='拉丁名')
for scope, y, a, p, en, zh in (
        (MASS + '-01', -400, 1.1, 0.04, 'Area: about 1.1 thousand km² (the city\'s chora between the hills and the coast with its early trading posts). '
         'Population: about 0.04 million; rough estimate.', '面积：约1.1千平方公里（丘陵与海岸间之城邦领土连同早期商站）。人口：约0.04百万；粗略估计。'),
        (MASS + '-02', -150, 2.8, 0.09, 'Area: about 2.8 thousand km² (the chora and the coastal colonies from Nikaia to Agathe). Population: about '
         '0.09 million (the city and its colonies); rough estimate.', '面积：约2.8千平方公里（城邦领土与自尼凯亚至阿加忒之沿海殖民地）。人口：约0.09百万（城市及殖民地）；粗略估计。')):
    d.set_measure(scope, source=MS_SRC, area_kkm2=str(a), area_year=str(y), area_method='estimate', area_source=MS_SRC, area_certainty=DP,
                  population_m=str(p), population_year=str(y), population_method='estimate', population_source=MS_SRC,
                  population_certainty=DP, note_en=en, note_zh=zh)
G = lambda g, en, zh: {'g': g, 'en': en, 'zh': zh}
GOV = G('B', 'Order, Law and Succession strong: a stable oligarchy without a recorded revolution; Administration and Integration ordinary.',
        '秩序、法律与更替为强：稳定寡头制，未见政变记载；行政与整合为一般。')
for scope, gr in (
        (MASS + '-01', {'econ': G('B', 'The hub of Greek trade in the western Mediterranean, up the Rhône and along the coast.', '西地中海希腊贸易之枢纽，溯罗讷河并沿海岸。'),
                        'mil': G('C', 'A city fleet; held its colonies against Ligurians and Carthaginians.', '城邦舰队；保其殖民地以御利古里亚人与迦太基人。'),
                        'cult': G('B', 'Spread Greek letters and the vine in Gaul; the voyages of Euthymenes and Pytheas.', '将希腊文字与葡萄种植传入高卢；欧提墨涅斯与皮西亚斯之航行。'),
                        'tech': G('C', 'Ordinary for Greek states.', '与希腊诸国相当。'), 'gov': GOV,
                        'soc': G('C', 'Ordinary for Greek states.', '与希腊诸国相当。')}),
        (MASS + '-02', {'econ': G('B', 'Dominated the trade of the Gulf of Lion; wine of high repute by 125 BCE.', '主导利翁湾之贸易；至前125年其葡萄酒已负盛名。'),
                        'mil': G('C', 'A strong navy for its size beside Rome\'s; relied on Roman armies on land.', '就其规模而言海军强，与罗马并肩；陆上倚赖罗马军队。'),
                        'cult': G('B', 'A seat of Greek learning in the West, where Romans studied.', '西方希腊学术之重镇，罗马人往学。'),
                        'tech': G('C', 'Ordinary for Greek states.', '与希腊诸国相当。'), 'gov': GOV,
                        'soc': G('C', 'Ordinary for Greek states.', '与希腊诸国相当。')})):
    f = {}
    for dim, v in gr.items():
        f[dim] = v['g']; f[dim + '_why_en'] = v['en']; f[dim + '_why_zh'] = v['zh']
    d.set_rating(scope, source=MS_SRC, rated_on=DATE, rubric_version='3.2',
                 note_en='S384 C11 (rubric v3.2, docs/rating-rubric.md G8/G9). New polity (D4 a). Governance tests O+ A0 L+ S+ I0 (+ strong, '
                         '0 ordinary, - weak; total +3) -> B by G8.3. Social welfare C (G9: no mass deaths or bondage beyond the era\'s). '
                         'Source: enwiki;enwiki_c11_s384.',
                 note_zh='S384 C11（评级标准v3.2，G8/G9）。新增政权（D4 a）。治理五项检验 秩序+ 行政0 法律+ 更替+ 整合0（合计+3）→ 依G8.3为B。'
                         '民生C（G9：无超出时代之大规模死亡或人身依附）。来源：enwiki;enwiki_c11_s384。', **f)
d.delete_rating(MASS, reason='C11 (S384): every phase graded (v1.35 §9)', source=MS_SRC)
d.add_relation(MASS, 'P00089', 'merged_into', start=-49, certainty=PB, source=MS_SRC,
               note_en='Surrendered to Caesar (49 BCE); a nominally free allied city in the Roman province', note_zh='向凯撒投降（前49年）；罗马行省中名义上之自由同盟城市')
d.link_event('E04739', MASS, 'party', 'end', source=MS_SRC)
d.link_event('E04730', MASS, 'party', 'phase', source=MS_SRC)   # Rome's ally in the Second Punic War: the 218 boundary (V35)
d.add_event(name_en='Siege of Massilia', name_zh='马西利亚之围', type='evt.siege', start=-49, certainty=CT, place_id='place.massalia',
            source=MS_SRC,
            note_en='Massalia, having admitted Lucius Domitius Ahenobarbus and sided with Caesar\'s opponents, was besieged by Caesar\'s legates '
                    'Trebonius and Decimus Brutus and surrendered to Caesar on his return from Spain, losing most of its territory.',
            note_zh='马萨利亚接纳卢基乌斯·多米提乌斯·阿赫诺巴尔布斯并附凯撒之敌，遭凯撒部将特雷博尼乌斯与德基穆斯·布鲁图斯围攻，凯撒自西班牙返回时投降，失其大部领土。',
            links=[(MASS, 'affected', 'end'), ('P00089', 'party', '')])

# ---------------------------------------------------------------- D5 Former Yan nominal start
s = span_row('P00177')
FY_EN = s['note_en'].replace('The Murong chiefs had ruled Liaodong as Jin\'s dukes before 337 (Murong Hui, Duke of Liaodong).',
        'Nominal start: 321 (Murong Hui, who had submitted to Jin as Commander of the Xianbei in 289 and styled himself Grand Chanyu in 307, '
        'was created Duke of Liaodong by Jin; Former Yan is counted from Murong Huang\'s kingship, as Dai from its dukedom; C11, S384 D5 a).')
FY_ZH = s['note_zh'].replace('337年以前慕容部首领以晋辽东公之号统治辽东（慕容廆）。',
        '名义起始：321年（慕容廆于289年归晋为鲜卑都督，307年自称鲜卑大单于，321年受晋封辽东郡公；前燕自慕容皝称王起算，与代自其公爵起算同理；C11，S384 D5 a）。')
assert FY_EN != s['note_en'] and FY_ZH != s['note_zh']
check_notes(FY_EN, FY_ZH)
d.set_span('P00177', 1, source=X2(s['source'], ZMH), note_en=FY_EN, note_zh=FY_ZH)

# ---------------------------------------------------------------- D6 Johor administrations
d.add_administration(
    name_en='Johor-Riau as a VOC fief (1784–1824)', name_zh='作为荷兰东印度公司封地之柔佛—廖内（1784—1824年）', type='protectorate',
    start=1784, end=1824, start_precision='exact', end_precision='exact', admin_polity_ids='P00812;P00950', native_polity_id='P00785',
    present_day_codes='MYS;IDN;SGP', certainty=PB, source=W,
    note_en='W10 (C11, S384 D6 a; S146 §2): by the treaty signed on the Utrecht (10 November 1784) Mahmud Shah III held Johor, Pahang and '
            'Riau "as a lawful and perpetual fief" of the VOC (S133 D1 a). The Dutch Resident left Riau in 1787 and returned only with the '
            'renewal of 1818 (Malacca was British 1795–1818), so Dutch control was in name for most of the period; the row follows the '
            'treaty until the Anglo-Dutch Treaty of 1824 divided the realm (Riau-Lingga A0122; the mainland in the next row).',
    note_zh='W10（C11，S384 D6 a；S146 §2）：依于乌得勒支号上签订之条约（1784年11月10日），马哈茂德沙三世以柔佛、彭亨与廖内为荷兰东印度公司之“合法永久封地”（S133 D1 a）。'
            '荷兰驻扎官1787年离廖内，至1818年续约始返（马六甲1795—1818年属英国），故此期荷兰控制大多徒具其名；本行依条约至1824年英荷条约分割其地为止'
            '（廖内—林加见A0122；本土见下一行）。')
d.add_administration(
    name_en='Johor mainland under the British-recognised sultans (1824–1855)', name_zh='英国承认之苏丹治下之柔佛本土（1824—1855年）',
    type='client_state', start=1824, end=1855, start_precision='exact', end_precision='exact', admin_polity_ids='P00859',
    present_day_codes='MYS', certainty=PB, source=W,
    note_en='W10 (C11, S384 D6 a; S146 §2): after the Anglo-Dutch Treaty (1824) the mainland fell in the British sphere under Sultan Hussein '
            'Shah, whom Raffles had installed in 1819 against his brother (the patron-installed ruler fails T3), and his son Ali, while '
            'Temenggong Abdul Rahman and Daeng Ibrahim governed the Johor river settlements in fact; until Ali\'s cession of 1855 founded '
            'the Temenggong state (P01645).',
    note_zh='W10（C11，S384 D6 a；S146 §2）：英荷条约（1824年）后本土归英国势力范围，由莱佛士于1819年扶立以对抗其弟之苏丹侯赛因沙（宗主国扶立之君主不符T3）及其子阿里名义统治，'
            '实际由天猛公阿卜杜勒·拉赫曼与达恩·易卜拉欣治理柔佛河诸聚落；至1855年阿里让权，天猛公国（P01645）成立止。')

# ---------------------------------------------------------------- D7 flags
FL = X2(W, RECW, CMF)
for pid, st, en_, f_, ev, cert, nm_en, nm_zh, nen, nzh, sp, ep in [
    ('P01106', 1936, 1938, 'Flag of the Bando Nacional (1936–1938).svg', 'official', PB, 'Flag of Nationalist Spain', '国民派西班牙旗',
     'The red-yellow-red bicolour re-established by the National Defence Junta, Decree No. 77 of 29 August 1936, until the eagle of Saint '
     'John was added (1938) (enwiki "Flag of Spain"); the arms on the Commons file follow the Nationalist usage.',
     '国防洪他1936年8月29日第77号令恢复之红黄红双色旗，至1938年加圣约翰之鹰止（英文维基“西班牙国旗”）；Commons文件之纹章依国民派用法。', 'exact', 'exact'),
    ('P00951', 1817, 1818, 'Flag of the Duchy of Lucca (1815-1818).svg', 'attested', PB, 'Flag of the Duchy of Lucca', '卢卡公国旗',
     'Yellow and red horizontal stripes, the flag of Lucca from 1815 to 1818 (enwiki "Duchy of Lucca"); the duchy\'s span begins in 1817.',
     '黄红横条，1815—1818年卢卡之旗（英文维基“卢卡公国”）；公国时段始于1817年。', 'exact', 'exact'),
    ('P00951', 1818, 1824, 'Second Flag of the Duchy of Lucca (1818-1824).svg', 'official', CT, 'Flag of the Duchy of Lucca', '卢卡公国旗',
     'White with Maria Luisa\'s arms and the yellow-red flag in the canton, decreed on 7 November 1818 (enwiki "Duchy of Lucca"; Commons).',
     '白底饰玛丽亚·路易莎之纹章，旗角为黄红旗，1818年11月7日颁令（英文维基“卢卡公国”；Commons）。', 'exact', 'exact'),
    ('P00951', 1824, 1847, 'Third Flag of the Duchy of Lucca.svg', 'official', PB, 'Flag of the Duchy of Lucca', '卢卡公国旗',
     'The same white flag with the arms of Charles Louis, the duchy\'s second official flag (Commons), to the reversion to Tuscany (1847).',
     '同式白旗饰卡洛·路易吉之纹章，公国第二面官方旗帜（Commons），至归并托斯卡纳（1847年）止。', 'exact', 'exact'),
    ('P00606', 1866, 1993, 'Flag of Andorra (civil).svg', 'attested', PB, 'Civil flag of Andorra', '安道尔民用旗',
     'The blue, yellow and red vertical tricolour without arms, created in 1866 (the New Reform); variants with arms or horizontal stripes '
     'were used until the design was standardised in 1993 (enwiki "Flag of Andorra").',
     '无纹章之蓝黄红竖三色旗，创于1866年（新改革）；至1993年定式前另有饰纹章或横条之变体（英文维基“安道尔国旗”）。', 'exact', 'exact'),
    ('P00755', 1550, 1903, 'Flag of Aceh Sultanate.svg', 'attested', DP, 'Alam Peudeueng (the Sword Standard)', '剑旗（Alam Peudeueng）',
     'A white crescent and star above a white sword on red, used "as early as the 16th century" until the end of the sultanate (enwiki '
     '"Flag of Aceh"); the start is approximate.',
     '红底上白色新月与星，其下白剑，“早在16世纪”即已使用，至苏丹国终止（英文维基“亚齐旗”）；起点为约数。', 'circa', 'exact'),
    ('P00761', 1576, 1666, 'Safavid Flag.svg', 'depicted', DP, 'Lion-and-sun flag of the Safavids', '萨非王朝狮日旗',
     'The lion and sun on the Safavid banner, from 1576 to 1666 (Commons, after enwiki "Lion and Sun": a familiar sign on banners by the '
     'Safavid era); known from depictions.',
     '萨非王朝旗帜上之狮与日，1576—1666年（Commons，据英文维基“狮子与太阳”：萨非时代已常见于旗帜）；见于图像。', 'exact', 'exact')]:
    d.add_flag(pid, start=st, end=en_, commons_file=f_, evidence=ev, source=FL, start_precision=sp, end_precision=ep,
               certainty=cert, name_en=nm_en, name_zh=nm_zh, note_en=nen + ' (C11, S384 D7 a)', note_zh=nzh + '（C11，S384 D7 a）')
d.set_flag('P01106', 1938, source=X2('enwiki;enwiki_spain_b22;worldstatesmen_spain', FL),
           note_en='The red-yellow-red flag with the eagle of Saint John (1938); the bicolour of 1936–1938 is the previous row (C11, S384).',
           note_zh='饰圣约翰之鹰之红黄红旗（1938年）；1936—1938年之双色旗见前一行（C11，S384）。', reason='C11 (S384) D7 a')
d.set_flag('P00606', 1993, source=X2('enwiki;enwiki_andorra_b22;worldstatesmen_andorra_b22', FL),
           note_en='The blue, yellow and red vertical tricolour with the arms, standardised in 1993; the civil tricolour of 1866 is the previous '
                   'row; the horizontal variants are not matched to Commons files (enwiki "Flag of Andorra").',
           note_zh='饰纹章之蓝黄红竖三色旗，1993年定式；1866年之民用三色旗见前一行；横条变体未匹配Commons文件（英文维基“安道尔国旗”）。', reason='C11 (S384) D7 a')

# ================================================================ C11a
NOTE = 'C11a (S384): natural Chinese without 之 (Xuhui, S372)'
# ---------------------------------------------------------------- D10 names and qualifiers with 之
for pid, new in [('P01019', '提普·提普政权'), ('P01751', '班达·辛格·巴哈杜尔锡克政权'), ('P02199', '西美昂·乌罗什政权'),
                 ('P02282', '阿贝奥库塔埃格巴'), ('P02306', '布哈里治下的哈德贾'), ('P02309', '马巴·迪亚胡·巴的里普'),
                 ('P02318', '提贾尼·塔勒的马西纳'), ('P02323', '加涅姆比拉拉王国'), ('P02325', '拉比赫·祖拜尔政权'),
                 ('P02380', '姆佩泽尼恩戈尼王国'), ('P02397', '亚当·科克格里夸首领国'), ('P02423', '莱武库兰克尔酋长国'),
                 ('P02426', '恩里基约的巴奥鲁科')]:
    assert '之' in d.polity(pid)['name_zh'], pid
    d.set_polity(pid, source=ZHT, name_zh=new)
for pid, new in [('P01840', '沙马什-舒姆-乌金叛乱时期'), ('P01842', '晚期埃兰苏萨诸王'), ('P02093', '纽伦堡条约以后'),
                 ('P02127', '同盟战争联盟'), ('P02446', '1418年以前的特斯科科'), ('P02457', '会说话的十字架玛雅国')]:
    assert '之' in d.polity(pid)['qualifier_zh'], pid
    d.set_polity(pid, source=ZHT, qualifier_zh=new)

# ---------------------------------------------------------------- D11 alternative names with 之
KEEP_ZHI = {'亚述之地', '乌诺古尔之地', '伊朗之地', '罗马尼亚之地', '摩尔多瓦之地', '武克之地', '萨阿德丁之地', '爪哇之地', '科纳尔之地',
            '霹雳安乐之邦', '雪兰莪至诚之邦', '吉兰丹福祉之邦'}
ALT = {'萨莫之国': '萨莫政权', '扎布尔斯坦之鲁特比尔': '扎布尔斯坦的鲁特比尔', '突厥人之国': '突厥人的国家',
       '斯特凡·德拉古廷之国': '斯特凡·德拉古廷政权', '穆罕默德·阿里王朝治下之埃及': '穆罕默德·阿里王朝治下的埃及',
       '马西纳之迪纳': '马西纳迪纳', '利比里亚之马里兰州': '利比里亚的马里兰州', '独立之阿尔巴尼亚': '独立的阿尔巴尼亚',
       '调停与复辟时期之瑞士': '调停与复辟时期的瑞士', '阿布·巴卡之柔佛': '阿布·巴卡的柔佛', '西顿人之王国': '西顿人的王国',
       '阿兰人之王国': '阿兰人的王国', '戈德弗雷德家族之丹麦王国': '戈德弗雷德家族的丹麦王国', '雅盖隆王朝之波兰': '雅盖隆王朝的波兰',
       '格里芬家族之波美拉尼亚': '格里芬家族的波美拉尼亚', '不列颠之阿特雷巴特人': '不列颠的阿特雷巴特人', '赫布里底之王国': '赫布里底王国',
       '色雷斯之卡尔基狄克人': '色雷斯的卡尔基狄克人', '巴尔希奇家族治下之泽塔': '巴尔希奇家族治下的泽塔',
       '茨尔诺耶维奇家族治下之泽塔': '茨尔诺耶维奇家族治下的泽塔', '卡拉乔尔杰之塞尔维亚': '卡拉乔尔杰的塞尔维亚',
       '巴提亚德王朝治下之昔兰尼': '巴提亚德王朝治下的昔兰尼', '哈龙诺弗里斯与查翁诺弗里斯之王国': '哈龙诺弗里斯与查翁诺弗里斯的王国',
       '法赫里家族之伊夫里基亚': '法赫里家族的伊夫里基亚', '登迪之桑海': '登迪的桑海', '拉比赫之博尔努': '拉比赫的博尔努',
       '邦加之国': '邦加政权', '姆佩泽尼之恩戈尼兰': '姆佩泽尼的恩戈尼兰', '帕洛之宅': '帕洛家族',
       '约恩克·阿非利卡内尔之国': '约恩克·阿非利卡内尔政权', '卡尔富库拉之原住民联盟': '卡尔富库拉原住民联盟'}
n_alt = 0
for r in list(d.t['polity_names']):
    z = r['name_zh']
    if '之' not in z or z in KEEP_ZHI:
        continue
    if z not in ALT:
        raise SystemExit(f'C11a: no rewrite for {r["polity_id"]} {z}')
    r['name_zh'] = ALT[z]
    d._touch('polity_names')
    d._note('set_name', r['polity_id'], f'{r["name_type"]} {r["name_en"]} / {z}: name_zh {z} -> {ALT[z]}. {NOTE}', ZHT)
    n_alt += 1
assert n_alt == 32, n_alt

# ---------------------------------------------------------------- D12 the Guarded Domains of Iran
for pid in ('P00761', 'P00879', 'P00903'):
    assert d.polity(pid)['name_zh'] == '伊朗保守王国'
    d.set_polity(pid, source=ZHT, name_zh='伊朗')
    d.add_name(pid, 'alternative', 'Guarded Domains of Iran', '伊朗守疆王国', source=X2(ZHT, ZGD),
               note_en='The rendering of Chinese Wikipedia (article 伊朗守疆王國, renamed from 伊朗保守王國 on 7 April 2026); no Chinese '
                       'reference work found that translates the formal name (C11a, S384 D12 a)',
               note_zh='中文维基百科之译名（条目“伊朗守疆王國”，2026年4月7日由“伊朗保守王國”更名）；未见中文工具书译此正式国名（C11a，S384 D12 a）')

# ---------------------------------------------------------------- D13 princely states and three single names
for pid, old, new in [('P01753', '珀勒德布尔邦', '珀勒德布尔土邦'), ('P01754', '帕蒂亚拉邦', '帕蒂亚拉土邦'),
                      ('P01758', '巴哈瓦尔布尔邦', '巴哈瓦尔布尔土邦'), ('P01759', '戈尔哈布尔邦', '戈尔哈布尔土邦'),
                      ('P01764', '斯瓦特邦', '斯瓦特土邦'), ('P02473', '简吉拉邦', '简吉拉土邦'),
                      ('P01393', '瓜廖尔国', '瓜廖尔土邦'), ('P01394', '印多尔国', '印多尔土邦'),
                      ('P00530', '库奇土邦', '卡奇土邦'), ('P02353', '苦行僧国', '德尔维希国'),
                      ('P00359', '亚美尼亚-巴格拉图尼王朝', '巴格拉图尼王朝亚美尼亚')]:
    assert d.polity(pid)['name_zh'] == old, pid
    d.set_polity(pid, source=ZHT, name_zh=new)
    if pid in ('P00530', 'P02353'):            # an old form still met in Chinese texts is kept as an alternative
        d.add_name(pid, 'alternative', d.polity(pid)['name_en'], old, source=ZHT,
                   note_en='Earlier Chinese form (C11a, S384)', note_zh='旧中文译名（C11a，S384）')

d.save()
print('S384 done:', MASS)
