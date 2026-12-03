"""S183 — S3-G05-B7: the 20th century and the present, with the G05 (Central and North Asia) region close. PROPOSED 2026-11-16
(awaiting Xuhui's decisions). Report notes/sessions/2026-11-16-S183-G05-B7-close.md. Template: changes/S182_G05_B6.py.
Central and North Asia Rules R1–R7 a (standards v1.50; R5 a: the Soviet people's republics).

Batch (S176 plan): Uryankhay Republic (P01060), Republic of Afghanistan 1973–1978 (P01241), Democratic Republic of Afghanistan
(P01268), Republic of Afghanistan 1987–1992 (P01418), Islamic State of Afghanistan (P01327), Islamic Emirate of Afghanistan
(P01359), Islamic Republic of Afghanistan (P01348), Kyrgyzstan (P01307), Kazakhstan (P01315), Tajikistan (P01322), Uzbekistan
(P01323), Turkmenistan (P01324). Adds (S176 C088–C090, R5 a): Bukharan People's Soviet Republic, Khorezm People's Soviet Republic,
Tuvan People's Republic. Tested and recorded: the State of Buryat-Mongolia, the Islamic Revolutionary State of Afghanistan
(Nuristan), the Islamic Emirate of Kunar, the Islamic Emirate of Badakhshan (1996). Fetch lines from S182 (W8): two Commons
renames of Afghan flags (P00965). Administrations (W10): Uryankhay Krai 1914–1917, Tuva under Chinese and White occupation
1918–1921, Khorezm 1921–1924, Bukhara 1923–1924 (D2 a), Tuva 1929–1944.

Switches (recommendation first; see the report):
  D1 Uryankhay Republic (P01060, 1911–1914): 'a' removed (retired ID): no single government held Tuva — the khoshuns divided in
     1912, Salchak, Toju and Khemchik submitted to the Bogd Khanate and fought in its army (1912–1913), and Kombu-Dorzhu, holding
     only his own Oyunnar khoshun, asked for Russian protection and later joined the Bogd Khanate himself (ruwiki "Урянхайская
     республика", "Оюн Комбу-Доржу"; enwiki "Tannu Uriankhai"; the enwiki article "Uryankhay Republic" no longer exists; Mollerov
     2014 as quoted in a 2025 De Gruyter article: Kombu-Dorzhu "did not have enough authority to unite all Tuva"); X0554 updated
     | 'b' kept 1911–1914 (the legacy reading: a proclaimed state under Kombu-Dorzhu until the Russian protectorate).
  D2 Bukharan People's Soviet Republic end: 'a' 1923, when Moscow purged the government (Fayzulla Khodzhayev left the chair of
     the Council of Nazirs on 19 April 1923; "Fitrat and most other high officials were removed from their posts and deported to
     Russia in 1923", Iranica "Feṭrat", after Becker) | 'b' 1924 (the Bukharan SSR and the national delimitation).
  D3 Effective rulers outside the formal office: 'a' none added (Nazarbayev 2019–2022 and Gurbanguly Berdimuhamedow from 2022
     held formal offices, the chairs of the Security Council and of the Halk Maslahaty, and shared power with the presidents)
     | 'b' both added as effective rulers ("Leader of the Nation").

Run from the repo root:  python changes/S183_G05_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3')
SW = {k: os.environ.get(f'S183_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S183')
DATE = '2026-11-16'
W = 'enwiki'
CA, NA = 'reg.central_asia', 'reg.north_asia'
URY, ROA, DRA, ROA2, ISA, IEA, IRA = 'P01060', 'P01241', 'P01268', 'P01418', 'P01327', 'P01359', 'P01348'
KGZ, KAZ, TJK, UZB, TKM = 'P01307', 'P01315', 'P01322', 'P01323', 'P01324'
AFG, EMB, KHI, RUS_E, RSFSR, USSR, ROC, BOGD = 'P00965', 'P00901', 'P00768', 'P00600', 'P01068', 'P01087', 'P01062', 'P01061'
TAG = ('S3-G05-B7 (S183): ', 'S3-G05-B7（S183）：')
CLIO, RU, ZH = 'cliopatria', 'ruwiki', 'zhwiki'
CIA, FET, KUZ, MOL, FOTW = 'cia_wfb_central_asia', 'iranica_fetrat', 'kuzmin2018_uriankhai', 'degruyter2025_uriankhai', 'fotw'
BUK_END = 1923 if A2 else 1924

# ------------------------------------------------------------------ sources
for args in [
        (CIA, 'Central Intelligence Agency, The World Factbook, area totals of Afghanistan, Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan (read through search extracts of Factbook tables)', 'https://www.cia.gov/the-world-factbook/', DATE,
         'Read: total area Afghanistan 652,230 sq km; Kazakhstan 2,724,900; Kyrgyzstan 199,951; Tajikistan 144,100; Turkmenistan 488,100; Uzbekistan 447,400 (Factbook tables reproduced by statisticstimes.com, indexmundi.com and countrycompare).'),
        (FET, 'Encyclopaedia Iranica, "Feṭrat, ʿAbd-al-Raʾuf" (read through a search extract)', 'https://www.iranicaonline.org/?p=9473', DATE,
         'Read: Fitrat was a leader of the Bukharan People\'s Conciliar Republic 1920–23; when the Bolsheviks gained supremacy in Bukhara, Fitrat and most other high officials were removed from their posts and deported to Russia in 1923 (citing Becker, pp. 306–7; Hayit 1956; Allworth 1964).'),
        (KUZ, 'S. L. Kuzmin, "The Uriankhai Issue and Mongolia-Tuva Relations in the Early 20th Century", Oriental Studies 37 (3), 2018 (abstract read through a search extract)', 'https://kigiran.elpub.ru/jour/article/download/1269/1555', DATE,
         'Read: during the monarchy in Mongolia (1911–1921) the Mongolian authorities considered Tuva part of Mongolia, the Uriankhai region having been subordinate to Western Mongolia under the Qing; Tuva itself showed a spectrum of opinions on its status.'),
        (MOL, 'Article on the Uriankhai question in a De Gruyter Brill journal, doi:10.1515/modi-2025-0006 (read through a search extract)', 'https://www.degruyterbrill.com/document/doi/10.1515/modi-2025-0006/pdf', DATE,
         'Read: Tuvan khoshuns and sumons were then part of two aimags of Mongolia or shabinars of the Jalkhanza khutagt; administratively Tuva was fragmented, and the ambyn-noyon Kombu-Dorzhu "did not have enough authority to unite all Tuva under his authority" (quoting N. M. Mollerov 2014); in spring 1915 Grigoriev took his seal and dismissed him.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for tid, en, zh, nen, nzh in [
        ('title.chairman_of_the_interim_administration', 'Chairman of the Interim Administration', '临时行政当局主席',
         'Head of the Afghan Interim Administration set up by the Bonn Agreement (December 2001 – June 2002)', '依《波恩协定》设立之阿富汗临时行政当局之首脑（2001年12月—2002年6月）'),
        ('title.chairman_of_the_council_of_peoples_nazirs', 'Chairman of the Council of People\'s Nazirs', '人民纳齐尔会议主席',
         'Head of government of the Bukharan and Khorezm people\'s republics (nazir, "minister")', '布哈拉与花剌子模人民共和国之政府首脑（纳齐尔，“部长”）'),
        ('title.chairman_of_the_revolutionary_committee', 'Chairman of the Revolutionary Committee', '革命委员会主席',
         'Head of a revolutionary committee (revkom) acting as provisional government', '充任临时政府之革命委员会主席'),
        ('title.chairman_of_the_presidium_of_the_kurultai', 'Chairman of the Presidium of the Kurultai', '库鲁尔泰主席团主席',
         'Head of state of the Khorezm People\'s Soviet Republic (Assembly of People\'s Representatives)', '花剌子模人民苏维埃共和国之国家元首（人民代表库鲁尔泰）'),
        ('title.chairman_of_the_general_central_council', 'Chairman of the General Central Council', '中央总委员会主席',
         'Head of state of Tannu Tuva 1921–1923', '1921—1923年唐努图瓦之国家元首'),
        ('title.chairman_of_the_presidium_of_the_little_khural', 'Chairman of the Presidium of the Little Khural', '小呼拉尔主席团主席',
         'Head of state of the Tuvan People\'s Republic from 1923', '1923年起图瓦人民共和国之国家元首'),
        ('title.chairman_of_tprp', 'Chairman of the Central Committee of the TPRP', '图瓦人民革命党中央委员会主席',
         'Leader of the Tuvan People\'s Revolutionary Party 1921–1924', '1921—1924年图瓦人民革命党领导人'),
        ('title.general_secretary_of_tprp', 'General Secretary of the TPRP', '图瓦人民革命党中央总书记',
         'Leader of the Tuvan People\'s Revolutionary Party 1924–1926 and 1932–1944', '1924—1926年与1932—1944年图瓦人民革命党领导人'),
        ('title.first_secretary_of_tprp', 'First Secretary of the TPRP', '图瓦人民革命党中央第一书记',
         'Leader of the Tuvan People\'s Revolutionary Party 1926–1932', '1926—1932年图瓦人民革命党领导人')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', source=W, note_en=nen, note_zh=nzh)
if not A3:
    d.add_term('titles', id='title.leader_of_the_nation', en='Leader of the Nation', zh='民族领袖', gender='n', source=W,
               note_en='Constitutional or statutory title of a former president who kept power beside his successor (Elbasy of Kazakhstan; National Leader of the Turkmen People)',
               note_zh='卸任总统于继任者旁保有权力时之宪法或法定称号（哈萨克斯坦之“民族领袖”；土库曼人民民族领袖）')
d.add_term('places', id='place.kyzyl', en='Kyzyl', zh='克孜勒', source=W, lat='51.71667', lon='94.45',
           note_en='Capital of the Tuvan People\'s Republic, founded as Belotsarsk (1914) and called Khem-Beldyr until 1926 (coordinates from enwiki)',
           note_zh='图瓦人民共和国首都，1914年建为别洛察尔斯克，1926年前称赫姆-别尔迪尔（坐标取自英文维基）',
           modern_en='Kyzyl', modern_zh='克孜勒', country='RUS', wikidata='Q6049')
d.add_term('places', id='place.almaty', en='Almaty', zh='阿拉木图', source=W, lat='43.23333', lon='76.95',
           note_en='Capital of Kazakhstan until the move to Astana (1997) (coordinates from enwiki)', note_zh='哈萨克斯坦首都，至迁都阿斯塔纳（1997年）（坐标取自英文维基）',
           modern_en='Almaty', modern_zh='阿拉木图', country='KAZ', wikidata='Q35493')
d.add_term('places', id='place.taloqan', en='Taloqan', zh='塔洛坎', source=W, lat='36.736', lon='69.534',
           note_en='Seat of the Islamic State of Afghanistan in the north-east 1996–2000 (hand point; enwiki gives no coordinates)', note_zh='1996—2000年阿富汗伊斯兰国于东北之驻地（手定坐标；英文维基未载坐标）',
           modern_en='Taloqan', modern_zh='塔洛坎', country='AFG', wikidata='Q477238')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
URY_WHY_EN = ('S3-G05-B7 (S183) D1 a: no polity. On the fall of the Qing (December 1911) the Uriankhai nobles divided: in February 1912 the ambyn-noyon '
              'Oyun Kombu-Dorzhu was chosen head of Uriankhai by the Oyunnar, Salchak and Toju khoshuns and asked Russia to declare a separate state '
              'under its protection, which Russia refused; the Salchak and Toju khoshuns and Mongush Buyan-Badyrgy of Khemchik then submitted to the '
              'Bogd Khanate of Mongolia, Tuvan contingents fought in the Mongol army at Khovd and in the Altai (1912–1913), and Kombu-Dorzhu, holding only '
              'his own khoshun, joined the Bogd Khanate himself before the Russian protectorate (April 1914) (ruwiki "Урянхайская республика", "Оюн '
              'Комбу-Доржу"; enwiki "Tannu Uriankhai"; Mollerov 2014: he "did not have enough authority to unite all Tuva"). The "republic" never had a '
              'government holding its territory (I3); the khoshuns that submitted to Mongolia were part of the Bogd Khanate (P01061). Recorded in X0554.')
URY_WHY_ZH = ('S3-G05-B7（S183）D1 a：非政权。清亡（1911年12月）后乌梁海诸王公分裂：1912年2月总管（安班-诺颜）奥云·贡布多尔济为乌云纳尔、萨尔查克与托锦诸旗推为乌梁海首领，'
              '请俄国宣布其为受俄保护之独立国家，俄国拒绝；萨尔查克、托锦二旗与克穆齐克之蒙古什·布彦-巴德尔格旋即归附蒙古博克多汗国，图瓦部众随蒙古军战于科布多与阿尔泰'
              '（1912—1913年），贡布多尔济仅保己旗，于俄国保护（1914年4月）前亦归附博克多汗国（俄文维基“乌梁海共和国”“奥云·贡布多尔济”；英文维基“唐努乌梁海”；'
              '莫列罗夫2014年：其“权威不足以统一全图瓦”）。所谓“共和国”从未有控制其领土之政府（I3）；归附蒙古之诸旗属博克多汗国（P01061）。记于X0554。')
if A1:
    d.remove_polity(URY, reason_en=URY_WHY_EN, reason_zh=URY_WHY_ZH, source='ruwiki;enwiki;' + MOL + ';' + KUZ)
    d.delete_term('titles', 'title.ambyn_noyan', reason='used only by the removed P01060 (S183 D1 a)', source=W)
    d.delete_term('places', 'place.tannu_banner', reason='used only by the removed P01060 (S183 D1 a)', source=W)
    d.set_exclusion('X0554', source='ruwiki;enwiki;' + MOL, reason='S183 D1 a: P01060 removed',
                    related_polity_id=BOGD,
                    reason_en='Qing banners (1757–1911), then the Russian protectorate proclaimed on 17 April 1914 and reaffirmed in 1917, occupied by Chinese and White forces 1918–1921: not independent (I1; T1). The "Uryankhay Republic" of 1911–1914 (formerly P01060) was removed in S183 (D1 a): the khoshuns divided, three submitted to the Bogd Khanate (P01061) and Kombu-Dorzhu held only his own (I3) (S176; S183)',
                    reason_zh='清代旗制（1757—1911年），继为1914年4月17日宣布、1917年重申之俄国保护地，1918—1921年为中国与白军占据：并非独立（I1；T1）。1911—1914年之“乌梁海共和国”（原P01060）于S183删除（D1 a）：诸旗分裂，三旗归附博克多汗国（P01061），贡布多尔济仅保己旗（I3）（S176；S183）')
else:
    d.set_polity(URY, wikidata='Q56282578', source=RU, present_day_codes='RUS;MNG')

for pid, wiki, qid, codes in [(ROA, 'Republic of Afghanistan (1973–1978)', 'Q1415128', 'AFG'), (DRA, 'Democratic Republic of Afghanistan', 'Q476757', 'AFG'),
                               (ROA2, 'Democratic Republic of Afghanistan', 'Q476757', 'AFG'), (ISA, 'Islamic State of Afghanistan', 'Q1415585', 'AFG'),
                               (IEA, 'Islamic Emirate of Afghanistan (1996–2001)', 'Q427941', 'AFG'), (IRA, 'Islamic Republic of Afghanistan', 'Q30747910', 'AFG'),
                               (KGZ, 'Kyrgyzstan', 'Q813', 'KGZ'), (KAZ, 'Kazakhstan', 'Q232', 'KAZ'), (TJK, 'Tajikistan', 'Q863', 'TJK'),
                               (UZB, 'Uzbekistan', 'Q265', 'UZB'), (TKM, 'Turkmenistan', 'Q874', 'TKM')]:
    d.set_polity(pid, enwiki=wiki, wikidata=qid, present_day_codes=codes, source=W)
for pid, typ, en, zh, nen, nzh, s_, e_ in [
        (ROA, 'historiographic', 'Daoud Republic', '达乌德共和国', 'The republic of Mohammad Daoud Khan', '穆罕默德·达乌德汗之共和国', '', ''),
        (ROA2, 'official', 'Republic of Afghanistan', '阿富汗共和国', 'The state\'s name under the constitution of November 1987; enwiki treats 1978–1992 as one article (the DRA)', '1987年11月宪法所定国名；英文维基以1978—1992年为一条目（阿富汗民主共和国）', '', ''),
        (IEA, 'historiographic', 'Taliban regime', '塔利班政权', 'Common name of the Islamic Emirate', '伊斯兰酋长国之通称', '', ''),
        (KAZ, 'official', 'Republic of Kazakhstan', '哈萨克斯坦共和国', 'Official name', '正式国名', '', ''),
        (KGZ, 'alternative', 'Kyrgyzstan', '吉尔吉斯斯坦', 'Short name; officially the Republic of Kyrgyzstan 1991–1993 and the Kyrgyz Republic from 1993', '简称；1991—1993年正式称吉尔吉斯斯坦共和国，1993年起称吉尔吉斯共和国', '', ''),
        (TJK, 'alternative', 'Tajikistan', '塔吉克斯坦', 'Short name', '简称', '', ''),
        (UZB, 'alternative', 'Uzbekistan', '乌兹别克斯坦', 'Short name', '简称', '', '')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh, **({'start': s_, 'end': e_} if s_ else {}))

# ------------------------------------------------------------------ 2. adds (S176 C088–C090; R5 a)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

BUK_S_EN = (TAG[0] + 'S176 C088 (R5 a): the people\'s republic of the Young Bukharans and Bukharan communists. Starts 1920: the Red Army under Frunze stormed Bukhara '
            '(28 August – 2 September 1920) at the call of the Bukharan Communist Party, the emir fled to Eastern Bukhara, a revolutionary committee under Abduqodir '
            'Mukhitdinov and a Council of People\'s Nazirs under Fayzulla Khodzhayev took over, and the All-Bukharan Kurultai proclaimed the republic (8 October 1920); '
            'the treaty of alliance with the RSFSR (March 1921) and the constitution of September 1921, which kept private property and barred laws contrary to Islam, '
            'gave it institutions of its own, so it passes T3 from its foundation (S128 R5, S176 R5 a). Eastern Bukhara was held by the Basmachi, joined by Enver Pasha and '
            'by the chairman of the Central Executive Committee Usmon Khodzhayev (1921–1922). '
            + ('Ends 1923 (S183 D2 a; R5 a): from 1923 Moscow pressed the government over "bourgeois nationalism"; Khodzhayev left the chair of the nazirs (19 April 1923) '
               'and Fitrat and most other high officials were removed and deported to Russia (Iranica "Feṭrat", after Becker), the patron\'s first replacement of the '
               'government (T3). Nominal end: 1924 (the Bukharan SSR, 19 September – 27 October 1924, divided in the national delimitation).' if A2 else
               'Ends 1924 (S183 D2 b): the Fifth Kurultai made it the Bukharan Socialist Soviet Republic (19 September 1924), divided in the national delimitation '
               '(27 October 1924) between the Uzbek SSR, the Tajik ASSR and the Turkmen SSR; the purge of 1923 is a phase.'))
BUK_S_ZH = (TAG[1] + 'S176 C088（R5 a）：青年布哈拉派与布哈拉共产党人之人民共和国。1920年为始：伏龙芝所率红军应布哈拉共产党之召攻克布哈拉（1920年8月28日—9月2日），埃米尔逃往东布哈拉，'
            '阿卜杜卡迪尔·穆希丁诺夫之革命委员会与法伊祖拉·霍贾耶夫之人民纳齐尔会议接管政权，全布哈拉库鲁尔泰宣布成立共和国（1920年10月8日）；与俄罗斯苏维埃联邦社会主义共和国之同盟条约（1921年3月）'
            '与1921年9月宪法（保留私有财产、禁止违背伊斯兰之法律）使之自有体制，故自建立起符合T3（S128 R5，S176 R5 a）。东布哈拉为巴斯马奇所据，恩维尔帕夏与中央执行委员会主席乌斯蒙·霍贾耶夫投之（1921—1922年）。'
            + ('1923年止（S183 D2 a；R5 a）：1923年起莫斯科以“资产阶级民族主义”施压政府；霍贾耶夫卸纳齐尔会议主席（1923年4月19日），菲特拉特及大多数高官被免职并流放俄国（伊朗百科“菲特拉特”，据贝克尔），'
               '为宗主国首次更换其政府（T3）。名义终止：1924年（布哈拉苏维埃社会主义共和国，1924年9月19日—10月27日，于民族划界中被分割）。' if A2 else
               '1924年止（S183 D2 b）：第五届库鲁尔泰改称布哈拉苏维埃社会主义共和国（1924年9月19日），于民族划界中（1924年10月27日）分属乌兹别克苏维埃社会主义共和国、塔吉克自治共和国与土库曼苏维埃社会主义共和国；1923年之清洗为一阶段。'))
BUK = add('bukhara', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;TJK;TKM', 'name_en': 'Bukharan People\'s Soviet Republic', 'name_zh': '布哈拉人民苏维埃共和国',
                      'enwiki': 'Bukharan People\'s Soviet Republic', 'wikidata': 'Q68682', 'founder_en': 'Fayzulla Khodzhayev', 'founder_zh': '法伊祖拉·霍贾耶夫'},
          [{'start': 1920, 'end': BUK_END, 'certainty': 'probable', 'source': 'enwiki;' + RU + (';' + FET if A2 else ''), 'note_en': BUK_S_EN, 'note_zh': BUK_S_ZH}],
          [P(1920, BUK_END, 'The Young Bukharan republic', '青年布哈拉派之共和国',
             'Short phase: the whole span. From the storming of Bukhara and the proclamation (1920): the treaty with the RSFSR and the constitution of 1921, the Basmachi war and Enver Pasha\'s revolt (1921–1922), the economic union of Central Asia (1923)'
             + (', until Moscow\'s purge of the government (1923).' if A2 else ', the purge of 1923, until the national delimitation (1924).'),
             '短阶段：全段。自攻克布哈拉与宣布成立（1920年）起：与俄罗斯苏维埃联邦社会主义共和国之条约与1921年宪法，巴斯马奇战争与恩维尔帕夏之叛（1921—1922年），中亚经济联合（1923年）'
             + ('，至莫斯科清洗政府（1923年）止。' if A2 else '，1923年之清洗，至民族划界（1924年）止。'))],
          'enwiki;' + RU, 'S3-G05-B7 (S183): S176 C088 added (R5 a)')
if not A2:
    d.add_name(BUK, 'official', 'Bukharan Socialist Soviet Republic', '布哈拉苏维埃社会主义共和国', start='1924', end='1924', source=W,
               note_en='Name from the Fifth Kurultai (19 September 1924) until the dissolution (27 October 1924)', note_zh='自第五届库鲁尔泰（1924年9月19日）至解散（1924年10月27日）之国名')

KHO_S_EN = (TAG[0] + 'S176 C089 (R5 a): the people\'s republic of the Young Khivans. Starts 1920: after the Red Army and Junaid Khan\'s opponents took Khiva, Khan Said Abdullah '
            'abdicated (1 February 1920), a revolutionary committee under Mulla Dzhumaniyaz Sultanmuradov took power, and the First Khorezm Kurultai proclaimed the '
            'republic (26 April 1920) with Palvanniyaz Yusupov as chairman; the treaty with the RSFSR (September 1920) recognised its independence. Founded behind the '
            'Red Army by local leaders with institutions of their own, it passes T3 from its foundation (S128 R5). Ends 1921 (S176 R5 a): Yusupov\'s Young Khivan '
            'government was deposed on 6 March 1921 in a coup backed by the Soviet representatives and the Red Army garrison, the patron\'s first replacement of the '
            'government (T3). Nominal end: 1924 (the Khorezm SSR from 20 October 1923, divided in the national delimitation, 27 October 1924).')
KHO_S_ZH = (TAG[1] + 'S176 C089（R5 a）：青年希瓦派之人民共和国。1920年为始：红军与朱奈德汗之敌对者取希瓦后，赛义德·阿卜杜拉汗退位（1920年2月1日），毛拉朱马尼亚兹·苏丹穆拉多夫之革命委员会掌权，'
            '第一届花剌子模库鲁尔泰宣布成立共和国（1920年4月26日），以帕尔万尼亚兹·优素福夫为主席；与俄罗斯苏维埃联邦社会主义共和国之条约（1920年9月）承认其独立。由当地领袖于红军之后建立并自有体制，'
            '故自建立起符合T3（S128 R5）。1921年止（S176 R5 a）：1921年3月6日优素福夫之青年希瓦派政府于苏维埃代表与红军驻军支持之政变中被推翻，为宗主国首次更换其政府（T3）。'
            '名义终止：1924年（1923年10月20日起为花剌子模苏维埃社会主义共和国，1924年10月27日于民族划界中被分割）。')
KHO = add('khorezm', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;TKM', 'name_en': 'Khorezm People\'s Soviet Republic', 'name_zh': '花剌子模人民苏维埃共和国',
                      'enwiki': 'Khorezm People\'s Soviet Republic', 'wikidata': 'Q61291', 'founder_en': 'Palvanniyaz Yusupov', 'founder_zh': '帕尔万尼亚兹·优素福夫'},
          [{'start': 1920, 'end': 1921, 'certainty': 'probable', 'source': 'enwiki;' + RU, 'note_en': KHO_S_EN, 'note_zh': KHO_S_ZH}],
          [P(1920, 1921, 'The Young Khivan government', '青年希瓦派政府',
             'Short phase: the whole span. From the khan\'s abdication and the First Kurultai (1920): the treaty with the RSFSR, the war with Junaid Khan\'s Turkmen, until the deposition of Yusupov\'s government (1921).',
             '短阶段：全段。自汗退位与第一届库鲁尔泰（1920年）起：与俄罗斯苏维埃联邦社会主义共和国之条约，与朱奈德汗之土库曼人交战，至优素福夫政府被推翻（1921年）止。')],
          'enwiki;' + RU, 'S3-G05-B7 (S183): S176 C089 added (R5 a)')

TUV_S_EN = (TAG[0] + 'S176 C090 (R5 a): the people\'s republic of the Tuvan People\'s Revolutionary Party. Starts 1921: after the Red Army and its Mongolian allies drove the '
            'Whites and the Chinese out of Uryankhay (December 1920 – March 1921), the All-Tuva Constituent Khural proclaimed the Tannu Tuva People\'s Republic '
            '(14 August 1921) with Mongush Buyan-Badyrgy as head of state; its constitution placed foreign affairs "under the auspices of Soviet Russia", but the Red Army '
            'withdrew (1923), the RSFSR treaty of 1925 renounced any claim to Tuva, and the USSR (1924) and Mongolia (1926) recognised it, so it passes T3 from its '
            'foundation (S128 R5). Under Prime Minister Donduk Kuular it moved towards Mongolia and made Buddhism the state religion (1928). Ends 1929 (S176 R5 a): in January '
            '1929 five Moscow-trained "Extraordinary Commissioners" overthrew Donduk\'s government during a plenum of the Central Committee, the patron\'s coup (T3) '
            '(enwiki "1929 Tuvan coup d\'état"). Nominal end: 1944 (absorbed into the RSFSR as an autonomous oblast, October 1944).')
TUV_S_ZH = (TAG[1] + 'S176 C090（R5 a）：图瓦人民革命党之人民共和国。1921年为始：红军及其蒙古盟军逐白军与中国军出乌梁海（1920年12月—1921年3月）后，全图瓦立宪呼拉尔宣布成立唐努图瓦人民共和国'
            '（1921年8月14日），以蒙古什·布彦-巴德尔格为国家元首；其宪法规定外交“在苏维埃俄国庇护下”，然红军撤出（1923年），1925年俄罗斯苏维埃联邦社会主义共和国条约放弃对图瓦之主张，苏联（1924年）'
            '与蒙古（1926年）予以承认，故自建立起符合T3（S128 R5）。总理东杜克·库拉尔时转向蒙古并以佛教为国教（1928年）。1929年止（S176 R5 a）：1929年1月五名受训于莫斯科之“特派委员”于中央全会期间'
            '推翻东杜克政府，为宗主国主导之政变（T3）（英文维基“1929年图瓦政变”）。名义终止：1944年（1944年10月以自治州并入俄罗斯苏维埃联邦社会主义共和国）。')
TUV = add('tuva', {'region_id': NA, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Tuvan People\'s Republic', 'name_zh': '图瓦人民共和国',
                   'enwiki': 'Tuvan People\'s Republic', 'wikidata': 'Q816709', 'founder_en': 'Mongush Buyan-Badyrgy', 'founder_zh': '蒙古什·布彦-巴德尔格'},
          [{'start': 1921, 'end': 1929, 'certainty': 'probable', 'source': 'enwiki', 'note_en': TUV_S_EN, 'note_zh': TUV_S_ZH}],
          [P(1921, 1924, 'Tannu Tuva', '唐努图瓦',
             'Short phase: ends at the second constitution. From the Constituent Khural (1921): the first government (1922), the border treaty and the Red Army\'s withdrawal (1923), the first Great Khural, until the constitution of September 1924.',
             '短阶段：止于第二部宪法。自立宪呼拉尔（1921年）起：首届政府（1922年），边界条约与红军撤出（1923年），首届大呼拉尔，至1924年9月宪法止。'),
           P(1924, 1929, 'Donduk Kuular\'s Tuva', '东杜克·库拉尔之图瓦',
             'Short phase: ends with the patron\'s coup. From the constitution of 1924 (the TPRP as the only party): the RSFSR treaty (1925), the new name and capital Kyzyl (1926), the treaty with Mongolia, Buddhism as state religion (1928), until the coup of January 1929.',
             '短阶段：止于宗主国主导之政变。自1924年宪法（图瓦人民革命党为唯一政党）起：与俄罗斯苏维埃联邦社会主义共和国之条约（1925年），新国名与首都克孜勒（1926年），与蒙古之条约，以佛教为国教（1928年），至1929年1月政变止。')],
          'enwiki', 'S3-G05-B7 (S183): S176 C090 added (R5 a)')
d.add_name(TUV, 'official', 'Tannu Tuva People\'s Republic', '唐努图瓦人民共和国', start='1921', end='1926', source=W,
           note_en='The name until 1926 (Tannu after the Tannu-Ola mountains)', note_zh='1926年前之国名（唐努得名于唐努乌拉山）')

# ------------------------------------------------------------------ 3. spans of the existing polities (dates unchanged; notes in the standard form)
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'certain'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)
if not A1:
    SPN(URY, 1, 'ruwiki;enwiki;' + MOL, 'S183 D1 b: the Uryankhay Republic of the ambyn-noyan Oyun Kombu-Dorzhu. Starts 1911: Tuvan independence from the Qing was proclaimed on 1 December 1911 and Kombu-Dorzhu was chosen head of Uriankhai by three khoshuns (February 1912); the other khoshuns submitted to the Bogd Khanate and the "republic" asked in vain for Russian protection (ruwiki). Ends 1914: Nicholas II approved the protectorate (4 April 1914), proclaimed as Uryankhay Krai on 17 April 1914. Evidence tier A (I4 v1.24): Russian archival sources (Mollerov 2014).',
        'S183 D1 b：总管奥云·贡布多尔济之乌梁海共和国。1911年为始：1911年12月1日宣布脱离清朝独立，贡布多尔济为三旗推为乌梁海首领（1912年2月）；余旗归附博克多汗国，“共和国”请求俄国保护未果（俄文维基）。1914年止：尼古拉二世批准保护（1914年4月4日），1914年4月17日宣布为乌梁海边区。证据等级A（I4 v1.24）：俄国档案史料（莫列罗夫2014年）。',
        certainty='disputed', start_precision='', end_precision='')
SPN(ROA, 1, 'enwiki;' + CLIO, 'the republic of Mohammad Daoud Khan. Starts 1973: Daoud, the king\'s cousin and former prime minister, seized power with army officers while Zahir Shah was abroad (17 July 1973), abolished the monarchy and became president; he ruled by decree with a Central Committee, founded the National Revolutionary Party (1975) and made it the only legal party in the constitution of February 1977. Ends 1978: the PDPA\'s Saur Revolution (27–28 April 1978) killed Daoud and most of his family.',
    '穆罕默德·达乌德汗之共和国。1973年为始：国王之堂兄、前首相达乌德趁查希尔沙出国，与军官夺取政权（1973年7月17日），废除君主制，自任总统；其以中央委员会颁令统治，创建民族革命党（1975年），1977年2月宪法定之为唯一合法政党。1978年止：人民民主党之四月革命（1978年4月27—28日）杀达乌德及其大部家人。')
SPN(DRA, 1, 'enwiki;' + CLIO, 'the communist party-state of the People\'s Democratic Party of Afghanistan. Starts 1978: the PDPA seized power in the Saur Revolution (April 1978) and founded the Democratic Republic under Nur Muhammad Taraki; the Khalq leaders\' purges and land reform provoked a nationwide revolt, Hafizullah Amin killed Taraki (1979), and the Soviet invasion (27 December 1979) killed Amin and installed Babrak Karmal of the Parcham faction: a change of leader inside the existing party-state backed by the patron\'s army, a phase (S128 R5: the Soviet intervention 1979–1989 is a phase). Mohammad Najibullah replaced Karmal (1986) and launched National Reconciliation. Ends 1987: the constitution of November 1987 renamed the state the Republic of Afghanistan and admitted other parties (v1.14).',
    '阿富汗人民民主党之共产主义党国。1978年为始：人民民主党于四月革命（1978年4月）夺取政权，建立以努尔·穆罕默德·塔拉基为首之民主共和国；人民派领导人之清洗与土地改革激起全国叛乱，哈菲佐拉·阿明杀塔拉基（1979年），苏联入侵（1979年12月27日）杀阿明并扶立旗帜派之巴布拉克·卡尔迈勒：为宗主国军队支持下既有党国内部之更替，属一阶段（S128 R5：1979—1989年苏联干预为一阶段）。穆罕默德·纳吉布拉取代卡尔迈勒（1986年）并推行民族和解。1987年止：1987年11月宪法改国名为阿富汗共和国并容许他党（v1.14）。')
SPN(ROA2, 1, 'enwiki', 'Najibullah\'s Republic of Afghanistan. Starts 1987: the constitution of November 1987, ratified by a Loya Jirga, renamed the state, created the presidency for Najibullah and admitted other parties, ending the communist party-state (v1.14; enwiki keeps one article for 1978–1992). The Soviet army withdrew under the Geneva Accords (completed 15 February 1989); the government held Kabul and the provincial cities, defeated the mujahideen at Jalalabad (1989), and the PDPA became the Homeland (Watan) Party (1990). Ends 1992: after Soviet aid ended (January 1992) and Dostum\'s militia defected, Najibullah resigned (16 April 1992) and the mujahideen entered Kabul (28 April 1992).',
    '纳吉布拉之阿富汗共和国。1987年为始：经大支尔格批准之1987年11月宪法更改国名，为纳吉布拉设总统一职并容许他党，终结共产主义党国（v1.14；英文维基以1978—1992年为一条目）。苏军依《日内瓦协议》撤出（1989年2月15日完成）；政府据喀布尔与各省城市，于贾拉拉巴德败圣战者（1989年），人民民主党改称祖国党（1990年）。1992年止：苏联援助终止（1992年1月）且杜斯塔姆民兵倒戈后，纳吉布拉辞职（1992年4月16日），圣战者入喀布尔（1992年4月28日）。', certainty='probable')
SPN(ISA, 1, 'enwiki;' + CLIO, 'the mujahideen state. Starts 1992: under the Peshawar Accord (24 April 1992) Sibghatullah Mojaddedi headed an interim council and handed over to Burhanuddin Rabbani of Jamiat-e Islami (28 June 1992); the parties fought over Kabul (1992–1996) with Hekmatyar as prime minister at times. From the Taliban capture of Kabul (27 September 1996) the government held only the north-east (about a tenth of the country; seats at Taloqan and Fayzabad) as the Northern Alliance under Ahmad Shah Massoud, but kept the UN seat and recognition: losing the capital while holding territory is not a gap (§3.3a). Ends 2001: Rabbani handed power to the Interim Administration under the Bonn Agreement (22 December 2001).',
    '圣战者之国。1992年为始：依《白沙瓦协议》（1992年4月24日）西卜加图拉·穆贾迪迪主持临时委员会，后交与伊斯兰促进会之布尔汉丁·拉巴尼（1992年6月28日）；诸党争夺喀布尔（1992—1996年），希克马蒂亚尔时任总理。自塔利班攻取喀布尔（1996年9月27日）起政府仅据东北（约全国十分之一；驻塔洛坎与费扎巴德），以艾哈迈德·沙·马苏德为首称北方联盟，然保有联合国席位与承认：失都城而保有领土不为中断（§3.3a）。2001年止：拉巴尼依《波恩协定》将政权交与临时行政当局（2001年12月22日）。')
SPN(IEA, 1, 'enwiki;' + CLIO, 'the Taliban emirate. Starts 1996: the Taliban movement, founded at Kandahar (1994) under Mullah Mohammad Omar as Amir al-Mu\'minin, took Kabul (27 September 1996) and proclaimed the Islamic Emirate; it held about 90% of the country and was recognised by Pakistan, Saudi Arabia and the United Arab Emirates. Ends 2001: the US-led invasion after the attacks of 11 September and the Northern Alliance offensive took Kabul (13 November 2001) and Kandahar (7 December 2001).',
    '塔利班之酋长国。1996年为始：1994年于坎大哈创建、以毛拉穆罕默德·奥马尔为信士的长官之塔利班运动攻取喀布尔（1996年9月27日），宣布成立伊斯兰酋长国；其据全国约九成，获巴基斯坦、沙特阿拉伯与阿联酋承认。2001年止：九一一事件后美国主导之入侵与北方联盟之攻势取喀布尔（2001年11月13日）与坎大哈（2001年12月7日）。', certainty='certain')
d.set_span(IEA, 2, certainty='probable', source='enwiki', note_en='After a gap (2001–2021: the Islamic Republic of Afghanistan), restored with the capture of Kabul (15 August 2021): the same movement, leadership line (Akhundzada as Amir al-Mu\'minin since 2016) and state title as 1996–2001; gap 20 years (§3.3). Recognised by Russia (2025); it holds the whole country.',
    note_zh='经中断（2001—2021年：阿富汗伊斯兰共和国）后，随攻取喀布尔（2021年8月15日）复立：与1996—2001年同一运动、领导世系（阿洪扎达2016年起为信士的长官）与国号；中断20年（§3.3）。获俄罗斯承认（2025年）；控制全国。')
SPN(IRA, 1, 'enwiki;' + CLIO, 'the post-Taliban republic. Starts 2001: the Afghan Interim Administration under Hamid Karzai (22 December 2001), set up by the Bonn Agreement, was followed by the Transitional Islamic State chosen by the emergency Loya Jirga (June 2002) and the constitution of January 2004 with an elected president (October 2004): one state (v1.9 republic rule), dependent on NATO\'s ISAF against the Taliban insurgency. Ends 2021: as US forces withdrew, the Taliban offensive took Kabul and President Ghani fled (15 August 2021).',
    '塔利班之后之共和国。2001年为始：依《波恩协定》设立、以哈米德·卡尔扎伊为首之阿富汗临时行政当局（2001年12月22日），继以紧急大支尔格所定之过渡伊斯兰国（2002年6月）与2004年1月宪法下之民选总统（2004年10月）：为同一国家（v1.9共和国规则），依赖北约国际安全援助部队对抗塔利班叛乱。2021年止：美军撤出之际塔利班攻势取喀布尔，加尼总统出逃（2021年8月15日）。')
SPN(KGZ, 1, 'enwiki;' + CLIO, 'the Kyrgyz Republic. Starts 1991: the Kirghiz SSR declared independence on 31 August 1991 under President Askar Akayev and became independent with the dissolution of the Soviet Union (December 1991). The Tulip Revolution (2005) and the revolution of April 2010 overthrew Akayev and Bakiyev; the constitution of June 2010 made it a parliamentary republic, and after the 2020 revolution Sadyr Japarov restored a presidential system (constitution of May 2021).',
    '吉尔吉斯共和国。1991年为始：吉尔吉斯苏维埃社会主义共和国于1991年8月31日在阿斯卡尔·阿卡耶夫总统治下宣布独立，随苏联解体（1991年12月）而独立。郁金香革命（2005年）与2010年4月革命推翻阿卡耶夫与巴基耶夫；2010年6月宪法使之成为议会共和国，2020年革命后萨德尔·扎帕罗夫恢复总统制（2021年5月宪法）。')
SPN(KAZ, 1, 'enwiki;' + CLIO, 'the Republic of Kazakhstan. Starts 1991: the Kazakh SSR under President Nursultan Nazarbayev declared independence on 16 December 1991, the last Soviet republic to do so. Nazarbayev moved the capital from Almaty to Astana (1997) and resigned in favour of Kassym-Jomart Tokayev (2019), keeping the chair of the Security Council until the unrest of January 2022; the constitutional reform of 2022 followed.',
    '哈萨克斯坦共和国。1991年为始：哈萨克苏维埃社会主义共和国于1991年12月16日在努尔苏丹·纳扎尔巴耶夫总统治下宣布独立，为最后宣布独立之苏联加盟共和国。纳扎尔巴耶夫迁都自阿拉木图至阿斯塔纳（1997年），2019年辞职让位于卡瑟姆-若马尔特·托卡耶夫，保留安全会议主席至2022年1月动乱；其后为2022年修宪。')
SPN(TJK, 1, 'enwiki;' + CLIO, 'the Republic of Tajikistan. Starts 1991: the Tajik SSR declared independence on 9 September 1991; the struggle between the Kulobi-Khujandi establishment and the Islamic-democratic opposition led to the civil war (1992–1997), in which the Supreme Soviet under Emomali Rahmon (chairman from November 1992, president from 1994) prevailed with Russian and Uzbek support, ended by the General Peace Accord (June 1997).',
    '塔吉克斯坦共和国。1991年为始：塔吉克苏维埃社会主义共和国于1991年9月9日宣布独立；库洛布—苦盏当权派与伊斯兰民主反对派之争导致内战（1992—1997年），埃莫马利·拉赫蒙（1992年11月起任最高苏维埃主席，1994年起任总统）治下之最高苏维埃得俄罗斯与乌兹别克斯坦支持而胜，内战以《全面和平协定》（1997年6月）结束。')
SPN(UZB, 1, 'enwiki;' + CLIO, 'the Republic of Uzbekistan. Starts 1991: the Uzbek SSR under President Islam Karimov declared independence on 31 August 1991. Karimov ruled until his death (2016), suppressing the opposition and the Andijan rising (2005); Shavkat Mirziyoyev opened the economy and the foreign policy from 2016.',
    '乌兹别克斯坦共和国。1991年为始：乌兹别克苏维埃社会主义共和国于1991年8月31日在伊斯兰·卡里莫夫总统治下宣布独立。卡里莫夫统治至其卒（2016年），镇压反对派与安集延起事（2005年）；2016年起沙夫卡特·米尔济约耶夫开放经济与外交。')
SPN(TKM, 1, 'enwiki;' + CLIO, 'Turkmenistan. Starts 1991: the Turkmen SSR under Saparmurat Niyazov declared independence on 27 October 1991; Niyazov, president for life from 1999 and styled Türkmenbaşy, imposed a personality cult and permanent neutrality (recognised by the UN in 1995). After his death (December 2006) Gurbanguly Berdimuhamedow ruled until his son Serdar succeeded him (March 2022).',
    '土库曼斯坦。1991年为始：土库曼苏维埃社会主义共和国于1991年10月27日在萨帕尔穆拉特·尼亚佐夫治下宣布独立；尼亚佐夫1999年起为终身总统，号“土库曼巴希”，推行个人崇拜与永久中立（1995年获联合国承认）。其卒（2006年12月）后古尔班古力·别尔德穆哈梅多夫统治，至其子谢尔达尔继位（2022年3月）。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
if not A1:
    rp(URY, [P(1911, 1914, 'The Uryankhay Republic', '乌梁海共和国',
               'From the proclamation of independence (1911): Kombu-Dorzhu\'s election by three khoshuns (1912), the submission of the others to the Bogd Khanate, the Kobdo war (1912–1913), until the Russian protectorate (1914).',
               '自宣布独立（1911年）起：贡布多尔济为三旗推立（1912年），余旗归附博克多汗国，科布多之战（1912—1913年），至俄国保护（1914年）止。')], src=RU)
rp(ROA, [P(1973, 1978, 'Daoud\'s republic', '达乌德之共和国',
           'From the coup of 1973: rule by decree, the purge of the left and of the Islamists (1975), the National Revolutionary Party and the constitution of 1977, the turn from Moscow towards Iran and the Gulf, until the Saur Revolution (1978).',
           '自1973年政变起：颁令统治，清洗左派与伊斯兰主义者（1975年），民族革命党与1977年宪法，自莫斯科转向伊朗与海湾国家，至四月革命（1978年）止。')])
rp(DRA, [P(1978, 1979, 'Taraki and Amin', '塔拉基与阿明',
           'Short phase: ends with the Soviet invasion. From the Saur Revolution (1978): the Khalq purges, land reform and the red flag, the Herat uprising (March 1979), Amin\'s seizure of power and Taraki\'s murder, until Operation Storm-333 (December 1979).',
           '短阶段：止于苏联入侵。自四月革命（1978年）起：人民派清洗、土地改革与红旗，赫拉特起义（1979年3月），阿明夺权与塔拉基遇害，至“风暴-333”行动（1979年12月）止。'),
         P(1979, 1986, 'Karmal and the Soviet intervention', '卡尔迈勒与苏联干预',
           'Short phase: Karmal\'s years under the Soviet army. From the invasion (1979): the war against the mujahideen, five million refugees in Pakistan and Iran, the KhAD secret police, until Karmal\'s replacement by Najibullah (1986).',
           '短阶段：苏军下卡尔迈勒之年代。自入侵（1979年）起：对圣战者之战，五百万难民逃往巴基斯坦与伊朗，国家情报局秘密警察，至纳吉布拉取代卡尔迈勒（1986年）止。'),
         P(1986, 1987, 'National Reconciliation', '民族和解',
           'Short phase: ends at the constitution of 1987. From Najibullah\'s election as party leader (May 1986): the policy of National Reconciliation and the ceasefire offer (January 1987), until the new constitution (November 1987).',
           '短阶段：止于1987年宪法。自纳吉布拉当选党领袖（1986年5月）起：民族和解政策与停火提议（1987年1月），至新宪法（1987年11月）止。')], src='enwiki')
rp(ROA2, [P(1987, 1989, 'The Soviet withdrawal', '苏军撤出',
            'Short phase: ends with the withdrawal. From the constitution of 1987: Najibullah as president, the Geneva Accords (April 1988), until the last Soviet troops left (February 1989).',
            '短阶段：止于撤军。自1987年宪法起：纳吉布拉任总统，《日内瓦协议》（1988年4月），至末批苏军撤离（1989年2月）止。'),
          P(1989, 1992, 'Najibullah alone', '独力支撑之纳吉布拉',
            'Short phase: the years without Soviet troops. From the withdrawal (1989): the defence of Jalalabad, Tanai\'s coup attempt (1990), the Homeland Party, the end of Soviet aid, until Najibullah\'s resignation (April 1992).',
            '短阶段：无苏军之年代。自撤军（1989年）起：保卫贾拉拉巴德，塔奈未遂政变（1990年），祖国党，苏联援助终止，至纳吉布拉辞职（1992年4月）止。')], src='enwiki')
rp(ISA, [P(1992, 1996, 'The mujahideen government in Kabul', '喀布尔之圣战者政府',
           'Short phase: ends with the loss of Kabul. From the Peshawar Accord (1992): Mojaddedi and Rabbani, the battle for Kabul with Hekmatyar, Dostum and the Hazara Wahdat, the rise of the Taliban (1994), until the fall of Kabul (September 1996).',
           '短阶段：止于失喀布尔。自《白沙瓦协议》（1992年）起：穆贾迪迪与拉巴尼，与希克马蒂亚尔、杜斯塔姆及哈扎拉统一党争夺喀布尔，塔利班兴起（1994年），至喀布尔陷落（1996年9月）止。'),
         P(1996, 2001, 'The Northern Alliance', '北方联盟',
           'Short phase: the rump state in the north-east. From the fall of Kabul (1996): the government at Taloqan and Fayzabad, Massoud\'s defence of the Panjshir, the loss of Mazar-i Sharif (1998) and Taloqan (2000), Massoud\'s assassination (9 September 2001), the US-led campaign, until the Bonn Agreement (December 2001).',
           '短阶段：东北之残余国家。自喀布尔陷落（1996年）起：驻塔洛坎与费扎巴德之政府，马苏德守潘杰希尔，失马扎里沙里夫（1998年）与塔洛坎（2000年），马苏德遇刺（2001年9月9日），美国主导之战役，至《波恩协定》（2001年12月）止。')], src='enwiki')
rp(IEA, [P(1996, 2001, 'The first Islamic Emirate', '第一伊斯兰酋长国',
           'Short phase: the whole first span. From the capture of Kabul (1996): the conquest of the north (1998), the exclusion of women from schools and work, the destruction of the Bamiyan Buddhas (March 2001), al-Qaeda\'s bases, until the US-led invasion (November–December 2001).',
           '短阶段：第一段全段。自攻取喀布尔（1996年）起：征服北方（1998年），禁止妇女入学与工作，摧毁巴米扬大佛（2001年3月），基地组织之营地，至美国主导之入侵（2001年11—12月）止。'),
         P(2021, '', 'The restored Islamic Emirate', '复立之伊斯兰酋长国',
           'Short phase: under way. From the capture of Kabul (August 2021): the interim cabinet of Hasan Akhund, the bans on girls\' secondary and university education (2021–2022), the collapse of foreign aid and banking, Russia\'s recognition (2025).',
           '短阶段：进行中。自攻取喀布尔（2021年8月）起：哈桑·阿洪德之临时内阁，禁止女童接受中等与大学教育（2021—2022年），外援与银行业崩溃，俄罗斯承认（2025年）。')], src='enwiki')
rp(IRA, [P(2001, 2004, 'The Interim and Transitional Administrations', '临时与过渡行政当局',
           'Short phase: ends at the elected presidency. From the Bonn Agreement (2001): the Interim Administration, the emergency Loya Jirga and the Transitional Islamic State (2002), the constitution of January 2004, until Karzai\'s election (October 2004).',
           '短阶段：止于民选总统。自《波恩协定》（2001年）起：临时行政当局，紧急大支尔格与过渡伊斯兰国（2002年），2004年1月宪法，至卡尔扎伊当选（2004年10月）止。'),
         P(2004, 2014, 'Karzai\'s presidency', '卡尔扎伊总统任期',
           'From the presidential election of 2004: the parliamentary elections (2005), the spread of the Taliban insurgency, the disputed election of 2009, the US troop surge (2009–2012), until the end of Karzai\'s second term (2014).',
           '自2004年总统选举起：议会选举（2005年），塔利班叛乱蔓延，有争议之2009年选举，美军增兵（2009—2012年），至卡尔扎伊第二任期结束（2014年）止。'),
         P(2014, 2021, 'Ghani\'s presidency', '加尼总统任期',
           'Short phase: ends with the fall of the republic. From the disputed election of 2014 and the unity government with Abdullah Abdullah: the end of ISAF\'s combat mission (2014), the Doha Agreement (2020), until the Taliban took Kabul (August 2021).',
           '短阶段：止于共和国覆亡。自有争议之2014年选举及与阿卜杜拉·阿卜杜拉之团结政府起：国际安全援助部队结束作战任务（2014年），《多哈协议》（2020年），至塔利班取喀布尔（2021年8月）止。')], src='enwiki')
rp(KGZ, [P(1991, 2005, 'Akayev\'s presidency', '阿卡耶夫总统任期',
           'From independence (1991): the market reforms and the collapse of output, the constitutions of 1993 and the referendums that strengthened the president, the Batken incursions (1999–2000), until the Tulip Revolution (March 2005).',
           '自独立（1991年）起：市场改革与产出崩溃，1993年宪法与扩大总统权力之公投，巴特肯入侵（1999—2000年），至郁金香革命（2005年3月）止。'),
         P(2005, 2010, 'Bakiyev\'s presidency', '巴基耶夫总统任期',
           'Short phase: from revolution to revolution. From the Tulip Revolution (2005): Bakiyev\'s election, the concentration of power in his family, until the April revolution (2010).',
           '短阶段：自革命至革命。自郁金香革命（2005年）起：巴基耶夫当选，权力集中于其家族，至四月革命（2010年）止。'),
         P(2010, 2021, 'The parliamentary republic', '议会共和国',
           'From the April revolution (2010): Otunbayeva\'s interim government, the Osh violence (June 2010), the constitution of 2010, the peaceful transfer to Atambayev (2011) and Jeenbekov (2017), the protests of October 2020, until the constitution of May 2021.',
           '自四月革命（2010年）起：奥通巴耶娃之临时政府，奥什暴力事件（2010年6月），2010年宪法，和平移交于阿坦巴耶夫（2011年）与热恩别科夫（2017年），2020年10月抗议，至2021年5月宪法止。'),
         P(2021, '', 'Japarov\'s presidential republic', '扎帕罗夫之总统共和国',
           'Short phase: under way. From the constitution of May 2021: the presidential system, the border war with Tajikistan (September 2022), the new flag (2023).',
           '短阶段：进行中。自2021年5月宪法起：总统制，与塔吉克斯坦之边境战争（2022年9月），新国旗（2023年）。')], src='enwiki')
rp(KAZ, [P(1991, 1997, 'Independence at Almaty', '阿拉木图时期之独立',
           'Short phase: ends with the move of the capital. From independence (1991): the transfer of the Soviet nuclear arsenal (to 1995), the constitution of 1995, the economic contraction, until the capital moved to Astana (1997).',
           '短阶段：止于迁都。自独立（1991年）起：移交苏联核武库（至1995年），1995年宪法，经济收缩，至迁都阿斯塔纳（1997年）止。'),
         P(1997, 2019, 'Nazarbayev at Astana', '阿斯塔纳之纳扎尔巴耶夫',
           'From the move to Astana (1997): the oil boom from Tengiz and Kashagan, Nazarbayev\'s re-elections and the title of Leader of the Nation (2010), the Zhanaozen killings (2011), until his resignation (March 2019).',
           '自迁都阿斯塔纳（1997年）起：田吉兹与卡沙甘油田带来之石油繁荣，纳扎尔巴耶夫连任与“民族领袖”称号（2010年），扎瑙津杀戮（2011年），至其辞职（2019年3月）止。'),
         P(2019, 2022, 'Tokayev under the Elbasy', '民族领袖时期之托卡耶夫',
           'Short phase: ends with the unrest of 2022. From Tokayev\'s accession (2019): the capital renamed Nur-Sultan, Nazarbayev as chairman of the Security Council, until the unrest of January 2022 and his removal.',
           '短阶段：止于2022年动乱。自托卡耶夫继任（2019年）起：首都改名努尔苏丹，纳扎尔巴耶夫任安全会议主席，至2022年1月动乱及其去职止。'),
         P(2022, '', 'Tokayev\'s Kazakhstan', '托卡耶夫之哈萨克斯坦',
           'Short phase: under way. From the unrest of January 2022: the constitutional referendum (June 2022), the single seven-year presidential term and Tokayev\'s re-election (November 2022), the capital renamed Astana again.',
           '短阶段：进行中。自2022年1月动乱起：修宪公投（2022年6月），总统单一七年任期与托卡耶夫连任（2022年11月），首都复名阿斯塔纳。')], src='enwiki')
rp(TJK, [P(1991, 1997, 'Independence and civil war', '独立与内战',
           'Short phase: ends with the peace accord. From independence (1991): Nabiyev\'s fall, the civil war between the government and the United Tajik Opposition (from 1992), Rahmon\'s rise, until the General Peace Accord (June 1997).',
           '短阶段：止于和平协定。自独立（1991年）起：纳比耶夫下台，政府与塔吉克联合反对派之内战（1992年起），拉赫蒙崛起，至《全面和平协定》（1997年6月）止。'),
         P(1997, 2015, 'The post-war settlement', '战后体制',
           'From the peace accord (1997): the power-sharing with the opposition, the remittance economy, the Rogun dam resumed, until the ban of the Islamic Renaissance Party (2015).',
           '自和平协定（1997年）起：与反对派分享权力，侨汇经济，罗贡水坝复工，至取缔伊斯兰复兴党（2015年）止。'),
         P(2015, '', 'The Leader of the Nation', '民族领袖',
           'From the ban of the Islamic Renaissance Party (2015): the title of Leader of the Nation and the referendum of 2016, the suppression in Gorno-Badakhshan (2022), the border war with Kyrgyzstan (2022).',
           '自取缔伊斯兰复兴党（2015年）起：“民族领袖”称号与2016年公投，镇压戈尔诺-巴达赫尚（2022年），与吉尔吉斯斯坦之边境战争（2022年）。')], src='enwiki')
rp(UZB, [P(1991, 2005, 'Karimov\'s consolidation', '卡里莫夫之巩固',
           'From independence (1991): the suppression of Birlik and Erk, the Tashkent bombings (1999), the IMU incursions, the US base at Karshi-Khanabad (2001), until the Andijan massacre (May 2005).',
           '自独立（1991年）起：镇压“统一”与“自由”党，塔什干爆炸案（1999年），乌兹别克伊斯兰运动之入侵，汉阿巴德美军基地（2001年），至安集延屠杀（2005年5月）止。'),
         P(2005, 2016, 'Karimov\'s isolation', '卡里莫夫之孤立',
           'From the Andijan massacre (2005): the expulsion of the US base, the turn to Russia and China, cotton forced labour, until Karimov\'s death (September 2016).',
           '自安集延屠杀（2005年）起：驱逐美军基地，转向俄罗斯与中国，棉花强迫劳动，至卡里莫夫卒（2016年9月）止。'),
         P(2016, '', 'Mirziyoyev\'s reforms', '米尔济约耶夫之改革',
           'From Karimov\'s death (2016): currency liberalisation (2017), the end of forced labour in the cotton harvest, the opening to neighbours, the constitutional referendum of 2023.',
           '自卡里莫夫卒（2016年）起：货币自由化（2017年），终止棉花收获之强迫劳动，向邻国开放，2023年修宪公投。')], src='enwiki')
rp(TKM, [P(1991, 2006, 'Türkmenbaşy', '土库曼巴希',
           'From independence (1991): Niyazov\'s personality cult and the Ruhnama, permanent neutrality (1995), presidency for life (1999), the closure of hospitals and libraries outside the capital, until his death (December 2006).',
           '自独立（1991年）起：尼亚佐夫之个人崇拜与《鲁赫纳玛》，永久中立（1995年），终身总统（1999年），关闭首都以外之医院与图书馆，至其卒（2006年12月）止。'),
         P(2006, 2022, 'Gurbanguly Berdimuhamedow', '古尔班古力·别尔德穆哈梅多夫',
           'From Niyazov\'s death (2006): the reversal of some of his decrees, the gas pipeline to China (2009), a new personality cult as Arkadag, until he handed the presidency to his son (March 2022).',
           '自尼亚佐夫卒（2006年）起：撤销其部分法令，通往中国之天然气管道（2009年），以“阿尔卡达格”为号之新个人崇拜，至其将总统职位交与其子（2022年3月）止。'),
         P(2022, '', 'Serdar Berdimuhamedow', '谢尔达尔·别尔德穆哈梅多夫',
           'Short phase: under way. From Serdar Berdimuhamedow\'s election (2022): rule beside his father as National Leader and chairman of the Halk Maslahaty.',
           '短阶段：进行中。自谢尔达尔·别尔德穆哈梅多夫当选（2022年）起：与其父（民族领袖、人民委员会主席）共治。')], src='enwiki')

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; ruwiki for Tuva)
B7 = [ROA, DRA, ROA2, ISA, IEA, IRA, KGZ, KAZ, TJK, UZB, TKM] + ([] if A1 else [URY])
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in B7}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='head_of_state', *, sp='exact', ep='exact', cert='certain', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting=False):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' else ''),
             is_acting='true' if acting else 'false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if e == '':
        f['end_precision'] = ''
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
PRES, IPRES, PM, CRC, GSP, CCM, CSS, SL, CIA_T = ('title.president', 'title.interim_president', 'title.prime_minister',
    'title.chairman_of_the_revolutionary_council', 'title.general_secretary_of_pdpa', 'title.chairman_of_the_council_of_ministers',
    'title.chairman_of_the_supreme_soviet', 'title.supreme_leader', 'title.chairman_of_the_interim_administration')
HS, HG, PL = 'head_of_state', 'head_of_government', 'party_leader'
LHS = ('enwiki "List of heads of state of Afghanistan"', '英文维基“阿富汗国家元首列表”')
LPM = ('enwiki "Prime Minister of Afghanistan" (list)', '英文维基“阿富汗总理”（列表）')

if not A1:
    R(URY, 'R019707', 'Oyun Kombu-Dorzhu', '奥云·贡布多尔济', 1911, 1914, 'title.ambyn_noyan', 'monarch', lst=('ruwiki "Оюн Комбу-Доржу"', '俄文维基“奥云·贡布多尔济”'), src=RU, cert='disputed',
      x_en='ambyn-noyon from 1899; chosen head of Uriankhai by three khoshuns (February 1912); continued under the protectorate until Grigoriev dismissed him (August 1915)',
      x_zh='1899年起任总管；为三旗推为乌梁海首领（1912年2月）；保护时期续任，至格里戈里耶夫将其罢免（1915年8月）')
# --- Republic of Afghanistan 1973–1978
R(ROA, 'R022144', 'Mohammad Daoud Khan', '穆罕默德·达乌德汗', 1973, 1978, PRES, lst=LHS, x_en='president from the coup of 17 July 1973 (also prime minister); killed in the Saur Revolution, 28 April 1978', x_zh='1973年7月17日政变起任总统（兼总理）；1978年4月28日于四月革命中被杀')
# --- Democratic Republic of Afghanistan 1978–1987 (communist state: party leader, head of state, head of government)
R(DRA, 'R022438', 'Nur Muhammad Taraki', '努尔·穆罕默德·塔拉基', 1978, 1979, GSP, PL, lst=LHS, x_en='general secretary of the PDPA from its foundation (1965), of the Khalq faction; deposed and killed on Amin\'s orders (September–October 1979)', x_zh='1965年建党起任人民民主党总书记，属人民派；奉阿明之命被废并杀害（1979年9—10月）')
R(DRA, 'R022439', 'Nur Muhammad Taraki', '努尔·穆罕默德·塔拉基', 1978, 1979, CRC, lst=LHS, x_en='chairman of the Presidium of the Revolutionary Council, 30 April 1978 – 14 September 1979', x_zh='革命委员会主席团主席，1978年4月30日—1979年9月14日')
R(DRA, '', 'Nur Muhammad Taraki', '努尔·穆罕默德·塔拉基', 1978, 1979, PM, HG, lst=LPM, x_en='chairman of the Council of Ministers, 1 May 1978 – 27 March 1979', x_zh='部长会议主席，1978年5月1日—1979年3月27日')
R(DRA, 'R022440', 'Hafizullah Amin', '哈菲佐拉·阿明', 1979, 1979, GSP, PL, lst=LHS, x_en='general secretary from September 1979; killed by Soviet special forces in Operation Storm-333 (27 December 1979)', x_zh='1979年9月起任总书记；于“风暴-333”行动中为苏联特种部队所杀（1979年12月27日）')
R(DRA, 'R022441', 'Hafizullah Amin', '哈菲佐拉·阿明', 1979, 1979, CRC, lst=LHS, x_en='14 September – 27 December 1979', x_zh='1979年9月14日—12月27日')
R(DRA, '', 'Hafizullah Amin', '哈菲佐拉·阿明', 1979, 1979, PM, HG, lst=LPM, x_en='27 March – 27 December 1979', x_zh='1979年3月27日—12月27日')
R(DRA, 'R022442', 'Babrak Karmal', '巴布拉克·卡尔迈勒', 1979, 1986, GSP, PL, lst=LHS, x_en='of the Parcham faction, installed by the Soviet invasion (27 December 1979); replaced by Najibullah (4 May 1986)', x_zh='旗帜派，随苏联入侵上台（1979年12月27日）；为纳吉布拉所取代（1986年5月4日）')
R(DRA, 'R022443', 'Babrak Karmal', '巴布拉克·卡尔迈勒', 1979, 1986, CRC, lst=LHS, x_en='27 December 1979 – 24 November 1986', x_zh='1979年12月27日—1986年11月24日')
R(DRA, '', 'Babrak Karmal', '巴布拉克·卡尔迈勒', 1979, 1981, PM, HG, lst=LPM, x_en='27 December 1979 – 11 June 1981', x_zh='1979年12月27日—1981年6月11日')
R(DRA, '', 'Sultan Ali Keshtmand', '苏尔坦·阿里·克什特曼德', 1981, 1987, PM, HG, lst=LPM, x_en='first tenure from 11 June 1981, continued under the Republic to 26 May 1988', x_zh='1981年6月11日起首任，延续至共和国时期至1988年5月26日')
R(DRA, 'R022444', 'Haji Mohammad Chamkani', '哈吉·穆罕默德·查姆卡尼', 1986, 1987, CRC, lst=LHS, acting=True, x_en='acting chairman of the Presidium, 24 November 1986 – 30 September 1987, a non-party figure appointed under National Reconciliation', x_zh='代理主席团主席，1986年11月24日—1987年9月30日，民族和解中任命之无党派人士')
R(DRA, '', 'Mohammad Najibullah', '穆罕默德·纳吉布拉', 1987, 1987, CRC, lst=LHS, x_en='chairman of the Presidium of the Revolutionary Council from 30 September 1987 until the constitution made him president (30 November 1987)', x_zh='1987年9月30日起任革命委员会主席团主席，至宪法使之任总统（1987年11月30日）')
R(DRA, 'R022445', 'Mohammad Najibullah', '穆罕默德·纳吉布拉', 1986, 1987, GSP, PL, lst=LHS, x_en='general secretary from 4 May 1986', x_zh='1986年5月4日起任总书记')
# --- Republic of Afghanistan 1987–1992
R(ROA2, 'R022446', 'Mohammad Najibullah', '穆罕默德·纳吉布拉', 1987, 1992, PRES, lst=LHS, x_en='president from 30 November 1987; resigned 16 April 1992 (the acting president Abdul Rahim Hatif held office for twelve days and is not listed)', x_zh='1987年11月30日起任总统；1992年4月16日辞职（代理总统阿卜杜勒·拉希姆·哈蒂夫在任十二日，不列）')
R(ROA2, 'R023818', 'Mohammad Najibullah', '穆罕默德·纳吉布拉', 1987, 1992, GSP, PL, lst=LHS, x_en='general secretary of the PDPA, which became the Homeland (Watan) Party in June 1990, until April 1992', x_zh='人民民主党总书记，该党1990年6月改称祖国党，至1992年4月')
R(ROA2, '', 'Sultan Ali Keshtmand', '苏尔坦·阿里·克什特曼德', 1987, 1988, PM, HG, lst=LPM, x_en='first tenure continued from the DRA to 26 May 1988', x_zh='首任自民主共和国时期延续至1988年5月26日')
R(ROA2, '', 'Mohammad Hasan Sharq', '穆罕默德·哈桑·沙尔克', 1988, 1989, PM, HG, lst=LPM, x_en='a non-party prime minister, 26 May 1988 – 21 February 1989', x_zh='无党派总理，1988年5月26日—1989年2月21日')
R(ROA2, '', 'Sultan Ali Keshtmand', '苏尔坦·阿里·克什特曼德', 1989, 1990, PM, HG, lst=LPM, x_en='second tenure, 21 February 1989 – 8 May 1990', x_zh='第二任，1989年2月21日—1990年5月8日')
R(ROA2, '', 'Fazal Haq Khaliqyar', '法扎尔·哈克·哈利克亚尔', 1990, 1992, PM, HG, lst=LPM, x_en='8 May 1990 – 15 April 1992', x_zh='1990年5月8日—1992年4月15日')
# --- Islamic State of Afghanistan 1992–2001 (semi-presidential: president and prime minister)
R(ISA, 'R023191', 'Sibghatullah Mojaddedi', '西卜加图拉·穆贾迪迪', 1992, 1992, PRES, lst=LHS, acting=True, x_en='acting president under the Peshawar Accord, 28 April – 28 June 1992', x_zh='依《白沙瓦协议》任代理总统，1992年4月28日—6月28日')
R(ISA, 'R023192', 'Abdul Sabur Farid Kohistani', '阿卜杜勒·萨布尔·法里德·科希斯塔尼', 1992, 1992, PM, HG, lst=LPM, x_en='6 July – 15 August 1992 (Hezb-e Islami); the post then lay vacant until June 1993', x_zh='1992年7月6日—8月15日（伊斯兰党）；其后至1993年6月空缺')
R(ISA, 'R023193', 'Burhanuddin Rabbani', '布尔汉丁·拉巴尼', 1992, 2001, PRES, lst=LHS, x_en='president from 28 June 1992; left Kabul at its fall (27 September 1996) and continued in the north-east; handed over to the Interim Administration on 22 December 2001', x_zh='1992年6月28日起任总统；喀布尔陷落时（1996年9月27日）离开，于东北续任；2001年12月22日交权于临时行政当局')
R(ISA, 'R023194', 'Gulbuddin Hekmatyar', '古勒卜丁·希克马蒂亚尔', 1993, 1994, PM, HG, lst=LPM, x_en='first tenure under the Islamabad Accord, 17 June 1993 – 28 June 1994', x_zh='依《伊斯兰堡协议》首任，1993年6月17日—1994年6月28日')
R(ISA, 'R023195', 'Arsala Rahmani Daulat', '阿尔萨拉·拉赫马尼·道拉特', 1994, 1995, PM, HG, lst=LPM, sp='exact', ep='circa', x_en='28 June 1994 – 1995 (Ittehad-e Islami)', x_zh='1994年6月28日—1995年（伊斯兰联盟）', cert='probable')
R(ISA, 'R023196', 'Ahmad Shah Ahmadzai', '艾哈迈德·沙·艾哈迈德扎伊', 1995, 1996, PM, HG, lst=LPM, sp='circa', x_en='1995 – 26 June 1996 (Ittehad-e Islami)', x_zh='1995年—1996年6月26日（伊斯兰联盟）', cert='probable')
R(ISA, 'R023197', 'Gulbuddin Hekmatyar', '古勒卜丁·希克马蒂亚尔', 1996, 1997, PM, HG, lst=LPM, x_en='second tenure from 26 June 1996, continued in the north after the fall of Kabul to 11 August 1997 (Abdul Rahim Ghafoorzai\'s ten days in August 1997 are not listed)', x_zh='1996年6月26日起第二任，喀布尔陷落后于北方续任至1997年8月11日（阿卜杜勒·拉希姆·加富尔扎伊1997年8月之十日不列）')
# --- Islamic Emirate of Afghanistan (theocracy: the Amir al-Mu'minin as supreme leader, a prime minister)
R(IEA, 'R023531', 'Mullah Mohammad Omar', '毛拉穆罕默德·奥马尔', 1996, 2001, SL, lst=LHS, alt_en='Amir al-Mu\'minin', alt_zh='信士的长官', x_en='supreme leader from the capture of Kabul (27 September 1996) to its fall (13 November 2001); hailed Amir al-Mu\'minin at Kandahar in April 1996', x_zh='自攻取喀布尔（1996年9月27日）至其陷落（2001年11月13日）任最高领袖；1996年4月于坎大哈被拥为信士的长官')
R(IEA, 'R023532', 'Mohammad Rabbani', '穆罕默德·拉巴尼', 1996, 2001, PM, HG, lst=LPM, x_en='chairman of the Council of Ministers and deputy leader, 27 September 1996 – his death on 13 April 2001', x_zh='部长会议主席兼副领袖，1996年9月27日—2001年4月13日卒')
R(IEA, '', 'Abdul Kabir', '阿卜杜勒·卡比尔', 2001, 2001, PM, HG, lst=LPM, acting=True, x_en='acting head of the government after Mohammad Rabbani\'s death, 16 April – 13 November 2001', x_zh='穆罕默德·拉巴尼卒后代理政府首脑，2001年4月16日—11月13日')
R(IEA, 'R023495', 'Hibatullah Akhundzada', '希巴图拉·阿洪德扎达', 2021, '', SL, lst=LHS, alt_en='Amir al-Mu\'minin', alt_zh='信士的长官', x_en='leader of the Taliban since 25 May 2016; supreme leader of the restored emirate from 15 August 2021', x_zh='2016年5月25日起任塔利班领袖；2021年8月15日起任复立酋长国之最高领袖')
R(IEA, 'R023496', 'Hasan Akhund', '哈桑·阿洪德', 2021, '', PM, HG, lst=LPM, x_en='prime minister from 7 September 2021, in an acting capacity until 15 August 2025', x_zh='2021年9月7日起任总理，至2025年8月15日为代理')
R(IEA, '', 'Abdul Kabir', '阿卜杜勒·卡比尔', 2023, 2023, PM, HG, lst=LPM, acting=True, x_en='acting prime minister while Hasan Akhund recovered from illness, 17 May – 17 July 2023', x_zh='哈桑·阿洪德养病期间代理总理，2023年5月17日—7月17日')
# --- Islamic Republic of Afghanistan 2001–2021 (provisional government 2001–2004, then presidential)
R(IRA, '', 'Hamid Karzai', '哈米德·卡尔扎伊', 2001, 2002, CIA_T, lst=LHS, x_en='chairman of the Afghan Interim Administration appointed by the Bonn Conference, 22 December 2001 – 19 June 2002', x_zh='波恩会议任命之阿富汗临时行政当局主席，2001年12月22日—2002年6月19日')
R(IRA, '', 'Hamid Karzai', '哈米德·卡尔扎伊', 2002, 2004, IPRES, lst=LHS, x_en='president of the Transitional Islamic State chosen by the emergency Loya Jirga, 19 June 2002 – 7 December 2004', x_zh='紧急大支尔格选出之过渡伊斯兰国总统，2002年6月19日—2004年12月7日')
R(IRA, 'R023398', 'Hamid Karzai', '哈米德·卡尔扎伊', 2004, 2014, PRES, lst=LHS, x_en='elected president, 7 December 2004 – 29 September 2014 (re-elected 2009); the legacy row began in 2001', x_zh='民选总统，2004年12月7日—2014年9月29日（2009年连任）；旧数据自2001年起计')
R(IRA, 'R023399', 'Ashraf Ghani', '阿什拉夫·加尼', 2014, 2021, PRES, lst=LHS, x_en='29 September 2014 – 15 August 2021, when he fled as the Taliban took Kabul (Abdullah Abdullah was chief executive 2014–2020, not listed under the presidential system)', x_zh='2014年9月29日—2021年8月15日，塔利班取喀布尔时出逃（阿卜杜拉·阿卜杜拉2014—2020年任首席执行官，总统制下不列）')
# --- Kyrgyzstan (presidential 1991–2010 and from 2021; parliamentary 2010–2021: president and prime minister)
LKP, LKG = ('enwiki "President of Kyrgyzstan" (list)', '英文维基“吉尔吉斯斯坦总统”（列表）'), ('enwiki "Chairman of the Cabinet of Ministers of Kyrgyzstan" (list)', '英文维基“吉尔吉斯斯坦内阁主席”（列表）')
R(KGZ, 'R022960', 'Askar Akayev', '阿斯卡尔·阿卡耶夫', 1991, 2005, PRES, lst=LKP, x_en='president of the Kirghiz SSR from 27 October 1990; overthrown in the Tulip Revolution (24 March 2005)', x_zh='1990年10月27日起任吉尔吉斯苏维埃社会主义共和国总统；于郁金香革命中被推翻（2005年3月24日）')
R(KGZ, 'R022961', 'Kurmanbek Bakiyev', '库尔曼别克·巴基耶夫', 2005, 2010, PRES, lst=LKP, x_en='acting president from 25 March 2005, elected 14 August 2005; overthrown 7 April 2010 (de jure 15 April)', x_zh='2005年3月25日起任代理总统，2005年8月14日当选；2010年4月7日被推翻（法理上4月15日）')
R(KGZ, 'R022962', 'Roza Otunbayeva', '罗扎·奥通巴耶娃', 2010, 2011, PRES, lst=LKP, x_en='head of the interim government from 7 April 2010, president for the transition period from 3 July 2010 to 1 December 2011', x_zh='2010年4月7日起任临时政府首脑，2010年7月3日至2011年12月1日任过渡期总统')
R(KGZ, 'R022965', 'Almazbek Atambayev', '阿尔马兹别克·阿坦巴耶夫', 2011, 2017, PRES, lst=LKP, x_en='1 December 2011 – 24 November 2017', x_zh='2011年12月1日—2017年11月24日')
R(KGZ, 'R022971', 'Sooronbay Jeenbekov', '索隆拜·热恩别科夫', 2017, 2020, PRES, lst=LKP, x_en='24 November 2017 – his resignation, 15 October 2020', x_zh='2017年11月24日—2020年10月15日辞职')
R(KGZ, '', 'Sadyr Japarov', '萨德尔·扎帕罗夫', 2020, 2020, PRES, lst=LKP, acting=True, x_en='acting president as prime minister, 15 October – 14 November 2020', x_zh='以总理身份代理总统，2020年10月15日—11月14日')
R(KGZ, 'R022975', 'Talant Mamytov', '塔兰特·马梅托夫', 2020, 2021, PRES, lst=LKP, acting=True, x_en='acting president as speaker of the Supreme Council, 14 November 2020 – 28 January 2021', x_zh='以最高议会议长身份代理总统，2020年11月14日—2021年1月28日')
R(KGZ, 'R022978', 'Sadyr Japarov', '萨德尔·扎帕罗夫', 2021, '', PRES, lst=LKP, x_en='president from 28 January 2021', x_zh='2021年1月28日起任总统')
R(KGZ, 'R022963', 'Almazbek Atambayev', '阿尔马兹别克·阿坦巴耶夫', 2010, 2011, PM, HG, lst=LKG, x_en='17 December 2010 – 1 December 2011 (Ömürbek Babanov acting from 23 September to 14 November 2011, while Atambayev campaigned)', x_zh='2010年12月17日—2011年12月1日（阿坦巴耶夫竞选期间，2011年9月23日至11月14日由奥穆尔别克·巴巴诺夫代理）')
R(KGZ, 'R022964', 'Ömürbek Babanov', '奥穆尔别克·巴巴诺夫', 2011, 2012, PM, HG, lst=LKG, x_en='acting from 1 December, prime minister 24 December 2011 – 1 September 2012', x_zh='12月1日起代理，2011年12月24日—2012年9月1日任总理')
R(KGZ, 'R022966', 'Zhantoro Satybaldiyev', '詹托罗·萨特巴尔季耶夫', 2012, 2014, PM, HG, lst=LKG, x_en='6 September 2012 – 25 March 2014 (Aaly Karashev\'s five days before him are not listed)', x_zh='2012年9月6日—2014年3月25日（此前阿雷·卡拉舍夫之五日不列）')
R(KGZ, 'R022967', 'Djoomart Otorbaev', '朱马尔特·奥托尔巴耶夫', 2014, 2015, PM, HG, lst=LKG, x_en='acting from 25 March, prime minister 3 April 2014 – 1 May 2015', x_zh='3月25日起代理，2014年4月3日—2015年5月1日任总理')
R(KGZ, 'R022968', 'Temir Sariyev', '铁木尔·萨里耶夫', 2015, 2016, PM, HG, lst=LKG, x_en='1 May 2015 – 13 April 2016', x_zh='2015年5月1日—2016年4月13日')
R(KGZ, 'R022969', 'Sooronbay Jeenbekov', '索隆拜·热恩别科夫', 2016, 2017, PM, HG, lst=LKG, x_en='13 April 2016 – 22 August 2017', x_zh='2016年4月13日—2017年8月22日')
R(KGZ, 'R022970', 'Sapar Isakov', '萨帕尔·伊萨科夫', 2017, 2018, PM, HG, lst=LKG, x_en='26 August 2017 – 19 April 2018', x_zh='2017年8月26日—2018年4月19日')
R(KGZ, 'R022972', 'Mukhammedkalyi Abylgaziev', '穆哈梅德卡雷·阿贝尔加济耶夫', 2018, 2020, PM, HG, lst=LKG, x_en='20 April 2018 – 15 June 2020 (also four days as acting prime minister in August 2017)', x_zh='2018年4月20日—2020年6月15日（2017年8月亦代理四日）')
R(KGZ, 'R022973', 'Kubatbek Boronov', '库巴特别克·博罗诺夫', 2020, 2020, PM, HG, lst=LKG, x_en='17 June – 6 October 2020', x_zh='2020年6月17日—10月6日')
R(KGZ, 'R022974', 'Sadyr Japarov', '萨德尔·扎帕罗夫', 2020, 2020, PM, HG, lst=LKG, x_en='released from prison in the protests, acting from 6 October, prime minister 10 October – 14 November 2020', x_zh='于抗议中获释出狱，10月6日起代理，2020年10月10日—11月14日任总理')
R(KGZ, 'R022976', 'Artem Novikov', '阿尔乔姆·诺维科夫', 2020, 2021, PM, HG, lst=LKG, acting=True, x_en='acting prime minister, 14 November 2020 – 3 February 2021', x_zh='代理总理，2020年11月14日—2021年2月3日')
R(KGZ, 'R022977', 'Ulukbek Maripov', '乌卢克别克·马里波夫', 2021, 2021, PM, HG, lst=LKG, x_en='prime minister 3 February – 5 May 2021; from the constitution of May 2021 chairman of the Cabinet under the president, no longer listed', x_zh='2021年2月3日—5月5日任总理；自2021年5月宪法起为总统下之内阁主席，不再列入')
# --- Kazakhstan, Tajikistan, Uzbekistan, Turkmenistan (presidential)
R(KAZ, 'R023056', 'Nursultan Nazarbayev', '努尔苏丹·纳扎尔巴耶夫', 1991, 2019, PRES, lst=('enwiki "President of Kazakhstan"', '英文维基“哈萨克斯坦总统”'), x_en='president of the Kazakh SSR from 24 April 1990; resigned 20 March 2019', x_zh='1990年4月24日起任哈萨克苏维埃社会主义共和国总统；2019年3月20日辞职')
R(KAZ, 'R023057', 'Kassym-Jomart Tokayev', '卡瑟姆-若马尔特·托卡耶夫', 2019, '', PRES, lst=('enwiki "President of Kazakhstan"', '英文维基“哈萨克斯坦总统”'), x_en='acting from 20 March 2019, elected June 2019, re-elected November 2022', x_zh='2019年3月20日起代理，2019年6月当选，2022年11月连任')
LTJ = ('enwiki "President of Tajikistan" (list)', '英文维基“塔吉克斯坦总统”（列表）')
R(TJK, 'R023169', 'Rahmon Nabiyev', '拉赫蒙·纳比耶夫', 1991, 1991, PRES, lst=LTJ, x_en='chairman of the Supreme Soviet acting as head of state, 23 September – 6 October 1991 (Qadriddin Aslonov\'s acting weeks before him, from 31 August, are not listed)', x_zh='以最高苏维埃主席身份任国家元首，1991年9月23日—10月6日（此前自8月31日起卡德里丁·阿斯洛诺夫代理数周，不列）')
R(TJK, 'R023170', 'Akbarsho Iskandarov', '阿克巴尔绍·伊斯坎达罗夫', 1991, 1991, PRES, lst=LTJ, acting=True, x_en='acting, 6 October – 2 December 1991', x_zh='代理，1991年10月6日—12月2日')
R(TJK, 'R023171', 'Rahmon Nabiyev', '拉赫蒙·纳比耶夫', 1991, 1992, PRES, lst=LTJ, x_en='elected president, 2 December 1991; forced to resign at Dushanbe airport, 7 September 1992', x_zh='1991年12月2日当选总统；1992年9月7日于杜尚别机场被迫辞职')
R(TJK, 'R023172', 'Akbarsho Iskandarov', '阿克巴尔绍·伊斯坎达罗夫', 1992, 1992, PRES, lst=LTJ, acting=True, x_en='acting, 7 September – 20 November 1992', x_zh='代理，1992年9月7日—11月20日')
R(TJK, 'R023173', 'Emomali Rahmon', '埃莫马利·拉赫蒙', 1992, 1994, CSS, lst=LTJ, x_en='chairman of the Supreme Soviet from 20 November 1992 (the presidency abolished), head of state until the presidential election', x_zh='1992年11月20日起任最高苏维埃主席（总统职位废除），为国家元首至总统选举')
R(TJK, 'R023174', 'Emomali Rahmon', '埃莫马利·拉赫蒙', 1994, '', PRES, lst=LTJ, x_en='president from 16 November 1994; Leader of the Nation from 2015', x_zh='1994年11月16日起任总统；2015年起为民族领袖')
LUZ = ('enwiki "President of Uzbekistan" (list)', '英文维基“乌兹别克斯坦总统”（列表）')
R(UZB, 'R023175', 'Islam Karimov', '伊斯兰·卡里莫夫', 1991, 2016, PRES, lst=LUZ, x_en='president of the Uzbek SSR from 24 March 1990; died in office, 2 September 2016 (Nigmatilla Yuldashev\'s six acting days are not listed)', x_zh='1990年3月24日起任乌兹别克苏维埃社会主义共和国总统；2016年9月2日在任卒（尼格马蒂拉·尤尔达舍夫代理六日，不列）')
R(UZB, 'R023176', 'Shavkat Mirziyoyev', '沙夫卡特·米尔济约耶夫', 2016, '', PRES, lst=LUZ, x_en='acting from 8 September 2016, president from 14 December 2016', x_zh='2016年9月8日起代理，2016年12月14日起任总统')
LTM = ('enwiki "President of Turkmenistan" (list)', '英文维基“土库曼斯坦总统”（列表）')
R(TKM, 'R023177', 'Saparmurat Niyazov', '萨帕尔穆拉特·尼亚佐夫', 1991, 2006, PRES, lst=LTM, alt_en='Türkmenbaşy', alt_zh='土库曼巴希', x_en='president of the Turkmen SSR from 2 November 1990, president for life from 1999; died 21 December 2006', x_zh='1990年11月2日起任土库曼苏维埃社会主义共和国总统，1999年起为终身总统；2006年12月21日卒')
R(TKM, 'R023178', 'Gurbanguly Berdimuhamedow', '古尔班古力·别尔德穆哈梅多夫', 2006, 2022, PRES, lst=LTM, alt_en='Arkadag', alt_zh='阿尔卡达格', x_en='acting from 21 December 2006, elected 14 February 2007; to 19 March 2022', x_zh='2006年12月21日起代理，2007年2月14日当选；至2022年3月19日')
R(TKM, 'R023179', 'Serdar Berdimuhamedow', '谢尔达尔·别尔德穆哈梅多夫', 2022, '', PRES, lst=LTM, x_en='president from 19 March 2022', x_zh='2022年3月19日起任总统')
if not A3:
    R(KAZ, '', 'Nursultan Nazarbayev', '努尔苏丹·纳扎尔巴耶夫', 2019, 2022, 'title.leader_of_the_nation', 'effective_ruler', lst=('enwiki "Nursultan Nazarbayev"', '英文维基“努尔苏丹·纳扎尔巴耶夫”'), cert='disputed',
      x_en='S183 D3 b: Elbasy and chairman of the Security Council for life after his resignation, until removed from the council during the unrest (5 January 2022)', x_zh='S183 D3 b：辞职后为民族领袖与终身安全会议主席，至动乱中被解除安全会议职务（2022年1月5日）')
    R(TKM, '', 'Gurbanguly Berdimuhamedow', '古尔班古力·别尔德穆哈梅多夫', 2022, '', 'title.leader_of_the_nation', 'effective_ruler', lst=('enwiki "Gurbanguly Berdimuhamedow"', '英文维基“古尔班古力·别尔德穆哈梅多夫”'), cert='disputed',
      x_en='S183 D3 b: National Leader of the Turkmen People and chairman of the Halk Maslahaty (from January 2023) beside his son', x_zh='S183 D3 b：土库曼人民民族领袖兼人民委员会主席（2023年1月起），与其子共治')
assert USED == LEGACY, (sorted(LEGACY - USED), sorted(USED - LEGACY))

# --- new polities
LBK = ('enwiki "Bukharan People\'s Soviet Republic" (political leaders)', '英文维基“布哈拉人民苏维埃共和国”（政治领导人）')
R(BUK, '', 'Abduqodir Mukhitdinov', '阿卜杜卡迪尔·穆希丁诺夫', 1920, 1921, 'title.chairman_of_the_revolutionary_committee', lst=LBK, cert='probable', x_en='chairman of the (provisional) Central Revolutionary Committee, 2 September 1920 – 22 September 1921', x_zh='（临时）中央革命委员会主席，1920年9月2日—1921年9月22日')
R(BUK, '', 'Usmon Khodzhayev', '乌斯蒙·霍贾耶夫', 1921, 1922, 'title.chairman_of_the_central_executive_committee', lst=LBK, cert='probable', alt_en='Osman Kocaoğlu', alt_zh='奥斯曼·科贾奥卢', x_en='chairman of the Presidium of the Central Executive Committee from 23 September 1921; defected to the Basmachi (December 1921); the list ends his term 12 April 1922', x_zh='1921年9月23日起任中央执行委员会主席团主席；投奔巴斯马奇（1921年12月）；列表作1922年4月12日止')
R(BUK, '', 'Muin Jon Aminov', '穆因·忠·阿米诺夫', 1922, 1922, 'title.chairman_of_the_central_executive_committee', lst=LBK, cert='probable', x_en='12 April – 18 August 1922', x_zh='1922年4月12日—8月18日')
R(BUK, '', 'Porsa Khodzhayev', '波尔萨·霍贾耶夫', 1922, BUK_END, 'title.chairman_of_the_central_executive_committee', lst=LBK, cert='probable', x_en='from 18 August 1922 (the list continues to 27 October 1924)' + (', the row ending with the purge of 1923 (D2 a)' if A2 else ''), x_zh='1922年8月18日起（列表延续至1924年10月27日）' + ('，此行止于1923年清洗（D2 a）' if A2 else ''))
R(BUK, '', 'Fayzulla Khodzhayev', '法伊祖拉·霍贾耶夫', 1920, 1923, 'title.chairman_of_the_council_of_peoples_nazirs', HG, lst=LBK, cert='probable', alt_en='Fayzulla Xoʻjayev', alt_zh='法伊祖拉·霍贾耶夫', x_en='chairman of the Council of People\'s Nazirs, 8 October 1920 – 19 April 1923; later head of government of the Uzbek SSR, executed 1938', x_zh='人民纳齐尔会议主席，1920年10月8日—1923年4月19日；后任乌兹别克苏维埃社会主义共和国政府首脑，1938年被处决')
if not A2:
    R(BUK, '', 'Abduqodir Mukhitdinov', '阿卜杜卡迪尔·穆希丁诺夫', 1923, 1924, 'title.chairman_of_the_council_of_peoples_nazirs', HG, lst=LBK, acting=True, cert='probable', x_en='acting chairman of the Council of Nazirs, 15 June 1923 – 27 October 1924 (D2 b)', x_zh='代理纳齐尔会议主席，1923年6月15日—1924年10月27日（D2 b）')
LKH = ('enwiki "Khorezm People\'s Soviet Republic" (political leaders)', '英文维基“花剌子模人民苏维埃共和国”（政治领导人）')
R(KHO, '', 'Dzhumaniyaz Sultanmuradov', '朱马尼亚兹·苏丹穆拉多夫', 1920, 1920, 'title.chairman_of_the_revolutionary_committee', lst=LKH, cert='probable', x_en='chairman of the Revolutionary Committee, 2 February – 26 April 1920', x_zh='革命委员会主席，1920年2月2日—4月26日')
R(KHO, '', 'Palvanniyaz Yusupov', '帕尔万尼亚兹·优素福夫', 1920, 1921, 'title.chairman_of_the_presidium_of_the_kurultai', lst=LKH, cert='probable', alt_en='Palvanniyaz Hajji Yusupov', alt_zh='帕尔万尼亚兹·哈吉·优素福夫', x_en='chairman of the Presidium of the Kurultai of People\'s Representatives, 26 April 1920 – 6 March 1921, when his government was deposed', x_zh='人民代表库鲁尔泰主席团主席，1920年4月26日—1921年3月6日其政府被推翻')
LTV = ('enwiki "List of leaders of Communist Tuva"', '英文维基“共产主义图瓦领导人列表”')
R(TUV, '', 'Mongush Nimachap', '蒙古什·尼玛查普', 1921, 1922, 'title.chairman_of_tprp', PL, lst=LTV, cert='probable', x_en='chairman of the Organizing Bureau of the TPRP, 29 October 1921 – March 1922', x_zh='图瓦人民革命党组织局主席，1921年10月29日—1922年3月')
R(TUV, '', 'Maady Lopsan-Osur', '马迪·洛布桑-奥苏尔', 1922, 1923, 'title.chairman_of_tprp', PL, lst=LTV, cert='probable', x_en='chairman of the Central Committee, March 1922 – 9 July 1923', x_zh='中央委员会主席，1922年3月—1923年7月9日')
R(TUV, '', 'Oyun Kyursedi', '奥云·库尔谢迪', 1923, 1924, 'title.chairman_of_tprp', PL, lst=LTV, cert='probable', x_en='9 July 1923 – 15 March 1924', x_zh='1923年7月9日—1924年3月15日')
R(TUV, '', 'Shagdyr', '沙格德尔', 1924, 1926, 'title.general_secretary_of_tprp', PL, lst=LTV, cert='probable', x_en='April 1924 – January 1926', x_zh='1924年4月—1926年1月')
R(TUV, '', 'Mongush Buyan-Badyrgy', '蒙古什·布彦-巴德尔格', 1926, 1927, 'title.first_secretary_of_tprp', PL, lst=LTV, cert='probable', x_en='January 1926 – February 1927', x_zh='1926年1月—1927年2月')
R(TUV, '', 'Sodnam Balchir', '索德纳姆·巴尔奇尔', 1927, 1929, 'title.first_secretary_of_tprp', PL, lst=LTV, cert='probable', x_en='son of the ambyn-noyon Kombu-Dorzhu; February 1927 – the coup of January 1929', x_zh='总管贡布多尔济之子；1927年2月—1929年1月政变')
R(TUV, '', 'Mongush Buyan-Badyrgy', '蒙古什·布彦-巴德尔格', 1921, 1922, 'title.chairman_of_the_general_central_council', lst=LTV, cert='probable', x_en='chairman of the All-Tuva Constituent Khural (14–15 August 1921) and of the General Central Council to 28 February 1922; former noyon of Khemchik', x_zh='全图瓦立宪呼拉尔主席（1921年8月14—15日）及中央总委员会主席至1922年2月28日；前克穆齐克诺颜')
R(TUV, '', 'Maady Lopsan-Osur', '马迪·洛布桑-奥苏尔', 1922, 1922, 'title.chairman_of_the_general_central_council', lst=LTV, cert='probable', x_en='1 March – 15 August 1922', x_zh='1922年3月1日—8月15日')
R(TUV, '', 'Salchak Idam-Syuryun', '萨尔查克·伊达姆-休伦', 1922, 1923, 'title.chairman_of_the_general_central_council', lst=LTV, cert='probable', x_en='15 August 1922 – 1 October 1923', x_zh='1922年8月15日—1923年10月1日')
R(TUV, '', 'Mongush Nimachap', '蒙古什·尼玛查普', 1923, 1929, 'title.chairman_of_the_presidium_of_the_little_khural', lst=LTV, cert='probable', x_en='1 October 1923 – 4 February 1929, removed after the coup', x_zh='1923年10月1日—1929年2月4日，政变后被免')
R(TUV, '', 'Mongush Buyan-Badyrgy', '蒙古什·布彦-巴德尔格', 1923, 1924, CCM, HG, lst=LTV, cert='probable', x_en='chairman of the Council of Ministers, 1 October 1923 – 18 September 1924', x_zh='部长会议主席，1923年10月1日—1924年9月18日')
R(TUV, '', 'Soyan Oruygu', '索扬·奥鲁伊古', 1924, 1925, CCM, HG, lst=LTV, cert='probable', ep='circa', x_en='18 September 1924 – 1925', x_zh='1924年9月18日—1925年')
R(TUV, '', 'Donduk Kuular', '东杜克·库拉尔', 1925, 1929, CCM, HG, lst=LTV, cert='probable', sp='circa', x_en='a former lama; prime minister from 1925 until the coup of January 1929; executed 1932', x_zh='前喇嘛；1925年起任总理至1929年1月政变；1932年被处决')

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in B7:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end']) if s['end'] else 2026) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def endv(pid, e):
    return '' if e == 2026 and not [s for s in d.spans(pid) if s['end'] == '2026'] else e
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W, primary=True):
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, endv(pid, e), 'true' if (i == 0 and primary) else 'false', nen, nzh, cert, src)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        hi_ = 2026 if e == '' else e
        lo, hi = max(a, s), min(b, hi_)
        if lo < hi or (lo == hi and a == b) or (lo == hi and e == ''):
            att(pid, attr, val, role, lo, endv(pid, hi) if e == '' else hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
SUN, PER, PAS, RUSL = 'rel.sunni_islam', 'lang.persian', 'lang.pashto', 'lang.russian'
DARI = ('Dari (Afghan Persian), official with Pashto', '达里语（阿富汗波斯语），与普什图语并为官方语言')
PASH = ('Pashto, official with Dari', '普什图语，与达里语并为官方语言')
# Afghanistan
if not A1:
    att_all(URY, 'government_type', 'gov.mon.absolute', '', 'The ambyn-noyon with the khoshun noyons (D1 b)', '总管与诸旗诺颜（D1 b）')
    att_all(URY, 'capital', 'place.tannu_banner', 'seat', 'Seat of the ambyn-noyon in the Tannu (Oyunnar) khoshun', '唐努（乌云纳尔）旗总管驻地')
    att_all(URY, 'religion', 'rel.vajrayana_buddhism', 'predominant', 'Tibetan Buddhism with shamanism', '藏传佛教与萨满教')
    att_all(URY, 'language', 'lang.tuvan', 'predominant', 'Tuvan, with Mongolian in writing', '图瓦语，文书用蒙古语')
    att_all(URY, 'ethnic_group', 'eth.tuvan', 'ruling', 'Tuvan nobility', '图瓦贵族')
att_all(ROA, 'government_type', 'gov.personalist', '', 'Daoud ruled by decree with a Central Committee of officers; the constitution of February 1977 made the National Revolutionary Party the only legal party', '达乌德借军官中央委员会颁令统治；1977年2月宪法定民族革命党为唯一合法政党')
att(DRA, 'government_type', 'gov.party.communist', '', 1978, 1987, 'true', 'The PDPA party-state with Soviet advisers', '有苏联顾问之人民民主党党国')
att(ROA2, 'government_type', 'gov.party', '', 1987, 1992, 'true', 'The constitution of 1987 admitted other parties, but the PDPA (Watan Party from 1990) kept power', '1987年宪法容许他党，然人民民主党（1990年起称祖国党）仍掌权')
att(ISA, 'government_type', 'gov.rep.semi_presidential', '', 1992, 2001, 'true', 'Islamic state with a president and a prime minister under the Peshawar and Islamabad Accords (enwiki: semi-presidential Islamic state)', '依《白沙瓦协议》与《伊斯兰堡协议》设总统与总理之伊斯兰国（英文维基：半总统制伊斯兰国）')
att_all(IEA, 'government_type', 'gov.theocracy', '', 'The Amir al-Mu\'minin rules with the leadership council (rahbari shura) and a council of ministers; the Taliban leader is recorded as head of state and the prime minister as head of government', '信士的长官与领导委员会及部长会议共治；塔利班领袖记为国家元首，总理记为政府首脑')
att(IRA, 'government_type', 'gov.provisional', '', 2001, 2004, 'true', 'The Interim Administration and the Transitional Islamic State under the Bonn Agreement', '依《波恩协定》之临时行政当局与过渡伊斯兰国')
att(IRA, 'government_type', 'gov.rep.presidential', '', 2004, 2021, 'false', 'The constitution of 2004: an elected president as head of state and government', '2004年宪法：民选总统兼国家元首与政府首脑')
att(DRA, 'ideology', 'ideo.marxism_leninism', 'official', 1978, 1987, 'true', 'Marxism–Leninism of the PDPA', '人民民主党之马克思列宁主义')
for pid in (ISA, IEA):
    att_all(pid, 'ideology', 'ideo.islamism', 'official', 'Islamic government under the sharia' + (' (the Taliban\'s Deobandi reading)' if pid == IEA else ' (the mujahideen parties)'), '依沙里亚之伊斯兰政府' + ('（塔利班之迪奥班德派解释）' if pid == IEA else '（圣战者诸党）'))
for pid in (ROA, DRA, ROA2, ISA, IEA, IRA):
    att_all(pid, 'capital', 'place.kabul', 'seat', 'Kabul', '喀布尔', primary=True) if pid != ISA else att(ISA, 'capital', 'place.kabul', 'seat', 1992, 1996, 'true', 'Kabul, lost to the Taliban in September 1996', '喀布尔，1996年9月失于塔利班')
att(ISA, 'capital', 'place.taloqan', 'seat', 1996, 2000, 'false', 'Taloqan, the government\'s seat in the north-east until the Taliban took it (September 2000)', '塔洛坎，政府于东北之驻地，至塔利班攻取（2000年9月）')
att(ISA, 'capital', 'place.fayzabad_badakhshan', 'seat', 2000, 2001, 'false', 'Fayzabad in Badakhshan', '巴达赫尚之费扎巴德')
for pid in (ROA, DRA, ROA2, IEA, IRA):
    att_all(pid, 'religion', SUN, 'official' if pid in (IEA, IRA) else 'predominant', 'Sunni Islam (Hanafi)' + (', the religion of the state' if pid in (IEA, IRA) else ''), '逊尼派伊斯兰教（哈乃斐派）' + ('，国教' if pid in (IEA, IRA) else ''))
att_all(ISA, 'religion', SUN, 'official', 'Sunni Islam (Hanafi), the religion of the Islamic state', '逊尼派伊斯兰教（哈乃斐派），伊斯兰国之国教')
for pid in (ROA, DRA, ROA2, ISA, IEA, IRA):
    att_all(pid, 'language', PER, 'official', *DARI)
    att_all(pid, 'language', PAS, 'official', *PASH, primary=False)
for pid in (ROA, DRA, ROA2, IEA, IRA):
    att_all(pid, 'ethnic_group', 'eth.pashtun', 'ruling', 'Pashtun leaders' + {ROA: ' (the Mohammadzai Daoud)', DRA: ' (Taraki, Amin, Najibullah; Karmal was of Pashto-speaking Kabuli family)', ROA2: ' (Najibullah)', IEA: ' (the Kandahari Taliban)', IRA: ' (Karzai, Ghani), with multi-ethnic cabinets'}[pid],
            '普什图领导人' + {ROA: '（穆罕默德扎伊之达乌德）', DRA: '（塔拉基、阿明、纳吉布拉；卡尔迈勒出身喀布尔操普什图语之家族）', ROA2: '（纳吉布拉）', IEA: '（坎大哈塔利班）', IRA: '（卡尔扎伊、加尼），内阁多民族'}[pid])
att_all(ISA, 'ethnic_group', 'eth.tajik', 'ruling', 'Tajik leaders of Jamiat-e Islami (Rabbani, Massoud)', '伊斯兰促进会之塔吉克领导人（拉巴尼、马苏德）')
# the five republics
GOV = {KAZ: [('gov.rep.presidential', 1991, '', 'Presidential republic under an authoritarian government (constitutions of 1993 and 1995)', '威权政府下之总统共和国（1993年与1995年宪法）')],
       UZB: [('gov.rep.presidential', 1991, '', 'Presidential republic (the prime minister answers to the president; enwiki calls the present system semi-presidential)', '总统共和国（总理对总统负责；英文维基称现制为半总统制）')],
       TKM: [('gov.personalist', 1991, '', 'Personalist dictatorship of Niyazov and the Berdimuhamedows (enwiki: presidential republic under a hereditary dictatorship)', '尼亚佐夫与别尔德穆哈梅多夫父子之个人独裁（英文维基：世袭独裁下之总统共和国）')],
       TJK: [('gov.rep.presidential', 1991, '', 'Presidential republic; in 1992–1994 the presidency was abolished and the chairman of the Supreme Soviet was head of state', '总统共和国；1992—1994年总统职位废除，最高苏维埃主席为国家元首')],
       KGZ: [('gov.rep.presidential', 1991, 2010, 'Presidential republic under Akayev and Bakiyev', '阿卡耶夫与巴基耶夫治下之总统共和国'),
             ('gov.rep.parliamentary', 2010, 2021, 'The constitution of 2010: a government responsible to the Supreme Council beside an elected president', '2010年宪法：民选总统之外设对最高议会负责之政府'),
             ('gov.rep.presidential', 2021, '', 'The constitution of 2021: the president heads the government', '2021年宪法：总统领导政府')]}
for pid, rows_ in GOV.items():
    for i, (v, s, e, nen, nzh) in enumerate(rows_):
        att_rng(pid, 'government_type', v, '', s, e, 'true' if i == 0 else 'false', nen, nzh)
CAPS = {KGZ: 'place.bishkek', TJK: 'place.dushanbe', UZB: 'place.tashkent', TKM: 'place.ashgabat'}
for pid, cap in CAPS.items():
    att_all(pid, 'capital', cap, 'seat', d.t['vocab/places'] and next(t['en'] for t in d.t['vocab/places'] if t['id'] == cap), next(t['zh'] for t in d.t['vocab/places'] if t['id'] == cap))
att(KAZ, 'capital', 'place.almaty', 'seat', 1991, 1997, 'true', 'Almaty', '阿拉木图')
att(KAZ, 'capital', 'place.astana', 'seat', 1997, '', 'false', 'Astana (Akmola until 1998; Nur-Sultan 2019–2022)', '阿斯塔纳（1998年前称阿克莫拉；2019—2022年称努尔苏丹）')
LANG = {KAZ: ('lang.kazakh', 'Kazakh, the state language', '哈萨克语，国语'), KGZ: ('lang.kyrgyz', 'Kyrgyz, the state language', '吉尔吉斯语，国语'),
        TJK: ('lang.tajik', 'Tajik, the state language', '塔吉克语，国语'), UZB: ('lang.uzbek', 'Uzbek, the state language', '乌兹别克语，国语'),
        TKM: ('lang.turkmen', 'Turkmen, the state language', '土库曼语，国语')}
for pid, (l, nen, nzh) in LANG.items():
    att_all(pid, 'language', l, 'official', nen, nzh)
att_all(KAZ, 'language', RUSL, 'official', 'Russian, used officially beside Kazakh (constitution of 1995)', '俄语，与哈萨克语并用于官方（1995年宪法）', primary=False)
att_rng(KGZ, 'language', RUSL, 'official', 2000, '', 'false', 'Russian, an official language from 2000', '俄语，2000年起为官方语言')
REL = {KAZ: ('majority', 'Sunni Islam, the religion of the majority in a secular state (about 70%)', '逊尼派伊斯兰教，世俗国家中多数人之宗教（约70%）'),
       KGZ: ('predominant', 'Sunni Islam in a secular state (about 90%)', '世俗国家中之逊尼派伊斯兰教（约90%）'),
       TJK: ('predominant', 'Sunni Islam (Hanafi) in a secular state; Ismailis in Gorno-Badakhshan', '世俗国家中之逊尼派伊斯兰教（哈乃斐派）；戈尔诺-巴达赫尚有伊斯玛仪派'),
       UZB: ('predominant', 'Sunni Islam (Hanafi) in a secular state', '世俗国家中之逊尼派伊斯兰教（哈乃斐派）'),
       TKM: ('predominant', 'Sunni Islam (Hanafi) in a secular state', '世俗国家中之逊尼派伊斯兰教（哈乃斐派）')}
for pid, (role, nen, nzh) in REL.items():
    att_all(pid, 'religion', SUN, role, nen, nzh)
ETH = {KAZ: 'eth.kazakh', KGZ: 'eth.kyrgyz', TJK: 'eth.tajik', UZB: 'eth.uzbek', TKM: 'eth.turkmen'}
for pid, e in ETH.items():
    att_all(pid, 'ethnic_group', e, 'ruling', 'The titular nationality, holding the presidency and most offices', '主体民族，掌握总统职位与多数官职')
# adds
att_all(BUK, 'government_type', 'gov.party', '', 'Soviet republic under the Bukharan Communist Party (merged with the Young Bukharans), with nazirs and a kurultai', '布哈拉共产党（与青年布哈拉派合并）领导之苏维埃共和国，设纳齐尔与库鲁尔泰')
att_all(BUK, 'capital', 'place.bukhara', 'seat', 'Bukhara', '布哈拉')
att_all(BUK, 'language', 'lang.uzbek', 'official', 'Uzbek, recognised as the state language', '乌兹别克语，定为国语')
att_all(BUK, 'language', PER, 'major', 'Persian (Tajik), the language of the elites and of much of the population', '波斯语（塔吉克语），精英与大部居民之语言', primary=False)
att_all(BUK, 'religion', SUN, 'predominant', 'Sunni Islam; the constitution of 1921 barred laws contrary to Islam', '逊尼派伊斯兰教；1921年宪法禁止违背伊斯兰之法律')
att_all(BUK, 'ethnic_group', 'eth.uzbek', 'major', 'Uzbeks, with Tajiks and Turkmens (enwiki)', '乌兹别克人，兼塔吉克人与土库曼人（英文维基）')
att_all(BUK, 'ethnic_group', 'eth.tajik', 'major', 'Tajiks', '塔吉克人', primary=False)
att_all(KHO, 'government_type', 'gov.party', '', 'Soviet republic of the Young Khivans and the Khorezm Communist Party with a kurultai and nazirs', '青年希瓦派与花剌子模共产党之苏维埃共和国，设库鲁尔泰与纳齐尔')
att_all(KHO, 'capital', 'place.khiva', 'seat', 'Khiva', '希瓦')
att_all(KHO, 'language', 'lang.uzbek', 'official', 'Uzbek', '乌兹别克语')
att_all(KHO, 'religion', SUN, 'predominant', 'Sunni Islam', '逊尼派伊斯兰教')
att_all(KHO, 'ethnic_group', 'eth.uzbek', 'majority', 'Uzbeks 62.5% (enwiki, after the Great Soviet Encyclopedia)', '乌兹别克人62.5%（英文维基，据《苏联大百科全书》）')
att_all(KHO, 'ethnic_group', 'eth.turkmen', 'major', 'Turkmens 28.6%', '土库曼人28.6%', primary=False)
att_all(TUV, 'government_type', 'gov.party', '', 'The Tuvan People\'s Revolutionary Party, the only party from the constitution of 1924, with the Great and Little Khurals', '图瓦人民革命党，1924年宪法起为唯一政党，设大小呼拉尔')
att_all(TUV, 'capital', 'place.kyzyl', 'seat', 'Khem-Beldyr, renamed Kyzyl (1926)', '赫姆-别尔迪尔，1926年改名克孜勒')
att_all(TUV, 'language', 'lang.tuvan', 'official', 'Tuvan, written in the Mongolian script', '图瓦语，以蒙古文书写')
att_all(TUV, 'religion', 'rel.vajrayana_buddhism', 'predominant', 'Tibetan Buddhism, made the state religion by the law of 1928, with shamanism', '藏传佛教，1928年法律定为国教，兼萨满教')
att_all(TUV, 'ethnic_group', 'eth.tuvan', 'ruling', 'Tuvans, with Russian settlers', '图瓦人，兼俄罗斯移民')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end']) if x['end'] else 2026) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 9999)))]
POPD = ('Population: enwiki "Demographics of {}" (vital-statistics table, average population).', '人口：英文维基“{}人口”（人口动态统计表，年均人口）。')
def CZ(a, ay, p, py, ctry, nen='', nzh='', pcert='probable'):
    return (a, ay, 'published', CIA, 'certain', p, py, 'published', W, pcert, (nen + ' ' if nen else '') + f'Area: {a:g} thousand km² (CIA World Factbook). ' + POPD[0].format(ctry), (nzh if nzh else '') + f'面积：{a:g}千平方公里（CIA《世界概况》）。' + POPD[1].format(ctry))
def GZ(a, ay, p, py, nen, nzh, pcert='probable', pm='published'):
    return (a, ay, 'gis', CLIO, 'probable', p, py, pm, W, pcert, nen, nzh)
def EZ(a, ay, p, py, nen, nzh, pcert='disputed', pm='estimate'):
    return (a, ay, 'estimate', W, 'disputed', p, py, pm, W, pcert, nen, nzh)
AFP = ('Population: enwiki "Demographics of Afghanistan" (vital-statistics table).', '人口：英文维基“阿富汗人口”（人口动态统计表）。')
MEAS = {
    ROA: [CZ(652.23, 1976, 12.16, 1975, 'Afghanistan')],
    DRA: [CZ(652.23, 1978, 12.99, 1979, 'Afghanistan', 'The whole country before the revolt spread.', '叛乱蔓延前之全国。'),
          GZ(537.1, 1982, 10.51, 1985, 'Area: Cliopatria polygon "Afghanistan" 1979–1982 (the government-held part of the country). ' + AFP[0] + ' Five million refugees had left.', '面积：Cliopatria“Afghanistan”1979—1982年多边形（政府控制之部分）。' + AFP[1] + '五百万难民已出走。'),
          GZ(582.5, 1986, 10.4, 1987, 'Area: Cliopatria polygon "Afghanistan" 1983–1986. Population: estimate interpolated from the enwiki figures for 1985 and 1988.', '面积：Cliopatria“Afghanistan”1983—1986年多边形。人口：据英文维基1985年与1988年数字内插之估计。', pcert='disputed', pm='derived')],
    ROA2: [EZ(330, 1988, 10.38, 1988, 'Area: estimate for the government-held cities, provincial capitals and roads (Cliopatria draws the country as "Mujahideen" from 1987). ' + AFP[0], '面积：政府所控城市、各省首府与道路之估计（Cliopatria自1987年起将全国绘作“Mujahideen”）。' + AFP[1], pcert='probable', pm='published'),
           EZ(300, 1990, 10.69, 1990, 'Area: estimate after the Soviet withdrawal (the government kept Kabul and the main cities until 1992). ' + AFP[0], '面积：苏军撤离后之估计（政府守喀布尔与主要城市至1992年）。' + AFP[1], pcert='probable', pm='published')],
    ISA: [GZ(643.9, 1994, 15.46, 1994, 'Area: Cliopatria polygon "Mujahideen" 1992–1995 (the whole country, nominally under the mujahideen government while the factions fought). ' + AFP[0], '面积：Cliopatria“Mujahideen”1992—1995年多边形（名义上属圣战者政府之全国，时各派混战）。' + AFP[1]),
          GZ(192.8, 1998, 2.5, 1998, 'Area: Cliopatria polygon "Afghanistan" 1996–1999 (the north-east under the Northern Alliance). Population: estimate (order of magnitude: two to three million).', '面积：Cliopatria“Afghanistan”1996—1999年多边形（北方联盟所据之东北）。人口：估计（数量级：二三百万）。', pcert='disputed', pm='estimate')],
    IEA: [GZ(450.9, 1998, 15.5, 1998, 'Area: Cliopatria polygon "Taliban" 1996–1999. Population: estimate, about five-sixths of the enwiki figure for 1998 (18.5 million).', '面积：Cliopatria“Taliban”1996—1999年多边形。人口：估计，约为英文维基1998年数字（1850万）之六分之五。', pcert='disputed', pm='derived'),
          CZ(652.23, 2023, 42.24, 2023, 'Afghanistan', 'The whole country.', '全国。')],
    IRA: [CZ(652.23, 2002, 19.69, 2001, 'Afghanistan'), CZ(652.23, 2010, 28.19, 2010, 'Afghanistan'), CZ(652.23, 2018, 36.69, 2018, 'Afghanistan')],
    KGZ: [CZ(199.951, 1998, 4.77, 1998, 'Kyrgyzstan'), CZ(199.951, 2008, 5.25, 2008, 'Kyrgyzstan'), CZ(199.951, 2015, 6.02, 2015, 'Kyrgyzstan'), CZ(199.951, 2023, 7.16, 2023, 'Kyrgyzstan')],
    KAZ: [CZ(2724.9, 1994, 16.15, 1994, 'Kazakhstan'), CZ(2724.9, 2008, 15.67, 2008, 'Kazakhstan'), CZ(2724.9, 2020, 18.76, 2020, 'Kazakhstan'), CZ(2724.9, 2024, 20.16, 2024, 'Kazakhstan')],
    TJK: [CZ(144.1, 1994, 5.8, 1994, 'Tajikistan'), CZ(144.1, 2008, 7.32, 2008, 'Tajikistan'), CZ(144.1, 2023, 10.16, 2023, 'Tajikistan')],
    UZB: [CZ(447.4, 1998, 23.95, 1998, 'Uzbekistan'), CZ(447.4, 2010, 28.56, 2010, 'Uzbekistan'), CZ(447.4, 2023, 36.8, 2023, 'Uzbekistan')],
    TKM: [CZ(488.1, 1994, 4.1, 1994, 'Turkmenistan'),
          (488.1, 2010, 'published', CIA, 'certain', 5.1, 2010, 'estimate', W, 'disputed', 'Area: 488.1 thousand km² (CIA World Factbook). Population: estimate (the official series after 1994 is not reliable; enwiki gives no figures).', '面积：488.1千平方公里（CIA《世界概况》）。人口：估计（1994年后官方数据不可靠；英文维基未载）。'),
          (488.1, 2022, 'published', CIA, 'certain', 7.06, 2022, 'census', W, 'probable', 'Area: 488.1 thousand km² (CIA World Factbook). Population: census of 2022, 7,057,841 (enwiki).', '面积：488.1千平方公里（CIA《世界概况》）。人口：2022年普查，7,057,841（英文维基）。')],
    BUK: [(182.193, 1922, 'published', W, 'probable', 2.2, 1922, 'published', W, 'probable', 'Area: 182,193 km²; population: more than 2.2 million (enwiki, after the Great Soviet Encyclopedia).', '面积：182,193平方公里；人口：逾220万（英文维基，据《苏联大百科全书》）。')],
    KHO: [(62.2, 1920, 'published', W, 'probable', 0.6, 1920, 'published', W, 'probable', 'Area: 62,200 km²; population: more than 600,000 (enwiki, after the Great Soviet Encyclopedia).', '面积：62,200平方公里；人口：逾60万（英文维基，据《苏联大百科全书》）。')],
    TUV: [EZ(170, 1922, 0.07, 1922, 'Area: estimate for the territory of Uryankhay (about 170 thousand km², the legacy figure; the present republic is 168.6 thousand). Population: estimate (order of magnitude).', '面积：乌梁海地区之估计（约17万平方公里，旧数据；今共和国16.86万）。人口：估计（数量级）。'),
          EZ(170.5, 1927, 0.08, 1927, 'Area: estimate with the lands confirmed by the border treaty with Mongolia. Population: estimate (order of magnitude).', '面积：含与蒙古边界条约确认之地之估计。人口：估计（数量级）。')]}
if not A1:
    MEAS[URY] = [EZ(150, 1912, 0.06, 1912, 'Area: estimate (D1 b; the legacy figure 170 thousand km² covers the whole of Uryankhay, of which three khoshuns went over to Mongolia). Population: estimate.', '面积：估计（D1 b；旧数据17万平方公里含乌梁海全境，其中三旗归附蒙古）。人口：估计。')]
ALL = [p for p in B7] + [BUK, KHO, TUV]
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def _links(links, s, e):
    out = []
    for pid, role, mark in links:
        if not pid or not any(p['polity_id'] == pid for p in d.t['polities']) or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    return out
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = _links(links, s, e)
    if not any(p in ALL for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, links):
    ev_ = d.event(eid)
    s, e = int(ev_['start']), int(ev_['end'] or ev_['start'])
    for pid, role, mark in _links(links, s, e):
        d.link_event(eid, pid, role, mark, source=W)
R5 = [KGZ, KAZ, TJK, UZB, TKM]
EVS = [
 ev('Constitution of Afghanistan (1977)', '阿富汗宪法（1977年）', 'evt.constitution', 1977, 1977, [(ROA, 'party', '')],
    'A Loya Jirga adopted Daoud\'s constitution (14 February 1977): a presidential one-party republic under the National Revolutionary Party.', '大支尔格通过达乌德之宪法（1977年2月14日）：民族革命党领导下之总统制一党共和国。', start_month=2, start_day=14),
 ev('Saur Revolution', '四月革命（阿富汗）', 'evt.coup', 1978, 1978, [(ROA, 'affected', 'end'), (DRA, 'party', 'start')],
    'Army units loyal to the PDPA stormed the presidential palace (27–28 April 1978), killing Daoud and his family; the Democratic Republic was proclaimed.', '忠于人民民主党之部队攻入总统府（1978年4月27—28日），杀达乌德及其家人；宣布成立民主共和国。', wikidata='Q1341539', start_month=4, start_day=27),
 ev('Operation Storm-333', '“风暴-333”行动', 'evt.coup', 1979, 1979, [(DRA, 'affected', 'phase')],
    'Soviet special forces stormed the Tajbeg Palace (27 December 1979), killed Hafizullah Amin and installed Babrak Karmal, opening the Soviet intervention.', '苏联特种部队攻入塔吉别克宫（1979年12月27日），杀哈菲佐拉·阿明，扶立巴布拉克·卡尔迈勒，苏联干预由此开始。', wikidata='Q975430', start_month=12, start_day=27),
 ev('Soviet–Afghan War', '苏阿战争', 'evt.war', 1979, 1989, [(DRA, 'party', 'phase'), (ROA2, 'party', 'phase'), (USSR, 'party', '')],
    'The Soviet army fought the mujahideen in support of the DRA from December 1979 until its withdrawal (15 February 1989); about a million Afghans died and five million fled.', '1979年12月至撤军（1989年2月15日）苏军支持民主共和国与圣战者交战；约百万阿富汗人死亡，五百万出逃。', wikidata='Q83085'),
 ev('Constitution of Afghanistan (1987)', '阿富汗宪法（1987年）', 'evt.constitution', 1987, 1987, [(DRA, 'affected', 'end'), (ROA2, 'party', 'start')],
    'A Loya Jirga ratified the constitution of 30 November 1987, renaming the state the Republic of Afghanistan, creating the presidency and admitting other parties.', '大支尔格批准1987年11月30日宪法，改国名为阿富汗共和国，设总统并容许他党。', start_month=11, start_day=30),
 ev('Geneva Accords (1988)', '日内瓦协议（1988年）', 'evt.treaty', 1988, 1988, [(ROA2, 'party', ''), (USSR, 'party', '')],
    'Afghanistan and Pakistan signed the accords of 14 April 1988, guaranteed by the USSR and the United States, providing for the Soviet withdrawal.', '阿富汗与巴基斯坦签订1988年4月14日协议，由苏联与美国担保，规定苏军撤出。', wikidata='Q957806', start_month=4, start_day=14),
 ev('Battle of Jalalabad (1989)', '贾拉拉巴德战役（1989年）', 'evt.battle', 1989, 1989, [(ROA2, 'party', 'phase')],
    'The government army repulsed the mujahideen assault on Jalalabad (March–July 1989), its main victory after the Soviet withdrawal.', '政府军击退圣战者对贾拉拉巴德之攻势（1989年3—7月），为苏军撤离后之主要胜利。', wikidata='Q117184310'),
 ev('Peshawar Accord', '白沙瓦协议', 'evt.treaty', 1992, 1992, [(ROA2, 'affected', 'end'), (ISA, 'party', 'start')],
    'The mujahideen parties agreed at Peshawar (24 April 1992) on an interim government under Mojaddedi and then Rabbani; they entered Kabul on 28 April.', '圣战者诸党于白沙瓦议定（1992年4月24日）先由穆贾迪迪、后由拉巴尼主持之临时政府；4月28日入喀布尔。', start_month=4, start_day=24),
 ev('Afghan Civil War (1992–1996)', '阿富汗内战（1992—1996年）', 'evt.civil_war', 1992, 1996, [(ISA, 'party', '')],
    'The mujahideen factions fought for Kabul, much of which was destroyed; the Taliban rose from Kandahar (1994) and took Kabul (27 September 1996).', '圣战者各派争夺喀布尔，城市大半被毁；塔利班自坎大哈兴起（1994年），取喀布尔（1996年9月27日）。', wikidata='Q1980081'),
 ev('Afghan Civil War (1996–2001)', '阿富汗内战（1996—2001年）', 'evt.civil_war', 1996, 2001, [(IEA, 'party', 'start'), (ISA, 'party', 'phase')],
    'The Taliban emirate fought the Northern Alliance of the Islamic State, taking Mazar-i Sharif (1998) and Taloqan (2000); Massoud was assassinated (9 September 2001).', '塔利班酋长国与伊斯兰国之北方联盟交战，取马扎里沙里夫（1998年）与塔洛坎（2000年）；马苏德遇刺（2001年9月9日）。', wikidata='Q12302518'),
 ev('United States invasion of Afghanistan', '美国入侵阿富汗', 'evt.invasion', 2001, 2001, [(IEA, 'affected', 'end'), (ISA, 'party', '')],
    'After the attacks of 11 September, US and allied air power and special forces with the Northern Alliance overthrew the Taliban (October–December 2001).', '九一一事件后，美国及盟国之空中力量与特种部队协同北方联盟推翻塔利班（2001年10—12月）。', wikidata='Q19646470'),
 ev('Bonn Agreement (2001)', '波恩协定（2001年）', 'evt.treaty', 2001, 2001, [(ISA, 'affected', 'end'), (IRA, 'party', 'start')],
    'Afghan factions meeting at Bonn under UN auspices (5 December 2001) set up the Interim Administration under Hamid Karzai, which took office on 22 December.', '阿富汗各派于联合国主持下会于波恩（2001年12月5日），设立以哈米德·卡尔扎伊为首之临时行政当局，12月22日就职。', wikidata='Q119843568', start_month=12, start_day=5),
 ev('Constitution of Afghanistan (2004)', '阿富汗宪法（2004年）', 'evt.constitution', 2004, 2004, [(IRA, 'party', 'phase')],
    'The constitutional Loya Jirga adopted the constitution of the Islamic Republic (4 January 2004); Karzai won the first presidential election (9 October 2004).', '制宪大支尔格通过伊斯兰共和国宪法（2004年1月4日）；卡尔扎伊赢得首次总统选举（2004年10月9日）。', start_month=1, start_day=4),
 ev('Fall of Kabul (2021)', '喀布尔陷落（2021年）', 'evt.battle', 2021, 2021, [(IRA, 'affected', 'end'), (IEA, 'party', 'start')],
    'As US forces withdrew, the Taliban offensive took the provincial capitals and entered Kabul on 15 August 2021; President Ghani fled.', '美军撤出之际，塔利班攻取各省首府，于2021年8月15日进入喀布尔；加尼总统出逃。', wikidata='Q108102583', start_month=8, start_day=15),
 ev('Dissolution of the Soviet Union', '苏联解体', 'evt.independence', 1991, 1991, [(p, 'party', 'start') for p in R5] + [(USSR, 'affected', 'end')],
    'The Soviet republics declared independence in 1991; the Alma-Ata Protocol (21 December 1991) founded the Commonwealth of Independent States and the USSR ceased to exist on 26 December 1991.', '苏联各加盟共和国于1991年宣布独立；《阿拉木图议定书》（1991年12月21日）建立独立国家联合体，苏联于1991年12月26日解体。', wikidata='Q5167679', start_month=12, start_day=26),
 ev('Tajikistani Civil War', '塔吉克斯坦内战', 'evt.civil_war', 1992, 1997, [(TJK, 'party', '')],
    'The government and the United Tajik Opposition fought from May 1992; tens of thousands died before the General Peace Accord (27 June 1997).', '政府与塔吉克联合反对派自1992年5月交战；至《全面和平协定》（1997年6月27日）死者数万。', wikidata='Q1122110'),
 ev('General Peace Accord (Tajikistan)', '塔吉克斯坦全面和平协定', 'evt.treaty', 1997, 1997, [(TJK, 'party', 'phase')],
    'Rahmon and Sayid Abdulloh Nuri of the United Tajik Opposition signed the accord at Moscow (27 June 1997), ending the civil war with a share of offices for the opposition.', '拉赫蒙与塔吉克联合反对派之赛义德·阿卜杜洛·努里于莫斯科签订协定（1997年6月27日），以反对派分享官职结束内战。', start_month=6, start_day=27),
 ev('Ban of the Islamic Renaissance Party of Tajikistan', '取缔塔吉克斯坦伊斯兰复兴党', 'evt.reform', 2015, 2015, [(TJK, 'affected', 'phase')],
    'The Supreme Court banned the Islamic Renaissance Party, the last legal opposition party and a party to the peace accord, as a terrorist organisation (September 2015).', '最高法院将最后之合法反对党、和平协定签约方伊斯兰复兴党定为恐怖组织并予取缔（2015年9月）。', start_month=9),
 ev('Tulip Revolution', '郁金香革命', 'evt.revolution', 2005, 2005, [(KGZ, 'affected', 'phase')],
    'Protests against the disputed parliamentary election drove President Akayev from power (24 March 2005).', '反对有争议之议会选举之抗议使阿卡耶夫总统下台（2005年3月24日）。', wikidata='Q459162', start_month=3, start_day=24),
 ev('Andijan massacre', '安集延屠杀', 'evt.mass_atrocity', 2005, 2005, [(UZB, 'affected', 'phase')],
    'Security forces fired on protesters in Andijan (13 May 2005), killing hundreds by most estimates.', '安全部队向安集延抗议者开火（2005年5月13日），据多数估计死者数百人。', wikidata='Q764967', start_month=5, start_day=13),
 ev('2010 Kyrgyz Revolution', '2010年吉尔吉斯斯坦革命', 'evt.revolution', 2010, 2010, [(KGZ, 'affected', 'phase')],
    'Riots in Bishkek overthrew President Bakiyev (7 April 2010); Roza Otunbayeva headed the interim government.', '比什凯克之暴乱推翻巴基耶夫总统（2010年4月7日）；罗扎·奥通巴耶娃主持临时政府。', wikidata='Q236023', start_month=4, start_day=7),
 ev('2020 Kyrgyz Revolution', '2020年吉尔吉斯斯坦革命', 'evt.revolution', 2020, 2020, [(KGZ, 'affected', '')],
    'Protests against the parliamentary election annulled it and brought Sadyr Japarov to power (October 2020).', '反对议会选举之抗议致选举作废，萨德尔·扎帕罗夫掌权（2020年10月）。', wikidata='Q99979519'),
 ev('2022 Kazakh unrest', '2022年哈萨克斯坦动乱', 'evt.revolt', 2022, 2022, [(KAZ, 'affected', 'phase')],
    'Protests over fuel prices became riots (January 2022); Tokayev called in CSTO troops and removed Nazarbayev from the Security Council.', '燃料涨价引发之抗议演为暴乱（2022年1月）；托卡耶夫召集集体安全条约组织部队，并解除纳扎尔巴耶夫之安全会议职务。', wikidata='Q110413718'),
 ev('Death of Saparmurat Niyazov', '萨帕尔穆拉特·尼亚佐夫之死', 'evt.succession', 2006, 2006, [(TKM, 'affected', 'phase')],
    'Niyazov died on 21 December 2006; the speaker who should have succeeded was arrested and Gurbanguly Berdimuhamedow became acting president.', '尼亚佐夫于2006年12月21日卒；本应继任之议长被捕，古尔班古力·别尔德穆哈梅多夫任代理总统。', start_month=12, start_day=21),
 ev('Death of Islam Karimov', '伊斯兰·卡里莫夫之死', 'evt.succession', 2016, 2016, [(UZB, 'affected', 'phase')],
    'Karimov died on 2 September 2016; Prime Minister Shavkat Mirziyoyev became acting president and was elected in December.', '卡里莫夫于2016年9月2日卒；总理沙夫卡特·米尔济约耶夫任代理总统，12月当选。', start_month=9, start_day=2),
 ev('Proclamation of Tannu Tuva', '唐努图瓦宣布成立', 'evt.independence', 1921, 1921, [(TUV, 'party', 'start')],
    'The All-Tuva Constituent Khural proclaimed the Tannu Tuva People\'s Republic on 14 August 1921.', '全图瓦立宪呼拉尔于1921年8月14日宣布成立唐努图瓦人民共和国。', start_month=8, start_day=14),
 ev('1929 Tuvan coup d\'état', '1929年图瓦政变', 'evt.coup', 1929, 1929, [(TUV, 'affected', 'end')],
    'Five Moscow-trained "Extraordinary Commissioners" overthrew Prime Minister Donduk Kuular\'s government during a plenum of the Central Committee (January 1929).', '五名受训于莫斯科之“特派委员”于中央全会期间推翻东杜克·库拉尔总理之政府（1929年1月）。', wikidata='Q19869957', start_month=1),
 ev('Deposition of Yusupov\'s government', '优素福夫政府被推翻', 'evt.coup', 1921, 1921, [(KHO, 'affected', 'end')],
    'Yusupov\'s Young Khivan government was deposed on 6 March 1921 with Soviet backing; Khorezm\'s later governments were set up under Soviet control.', '1921年3月6日优素福夫之青年希瓦派政府在苏维埃支持下被推翻；花剌子模此后之政府在苏维埃控制下组成。', src='enwiki;' + RU, start_month=3, start_day=6),
 ev('Basmachi revolt in Eastern Bukhara', '东布哈拉巴斯马奇起事', 'evt.revolt', 1921, 1922, [(BUK, 'affected', '')],
    'The Basmachi, joined by Enver Pasha (1921) and by the chairman of the Central Executive Committee, held most of Eastern Bukhara and besieged Dushanbe; Enver was killed near Baljuvon (August 1922).', '巴斯马奇得恩维尔帕夏（1921年）与中央执行委员会主席加入，据东布哈拉大部并围杜尚别；恩维尔于巴尔朱万附近被杀（1922年8月）。', src='enwiki;' + RU),
 ev('Purge of the Bukharan government (1923)', '布哈拉政府之清洗（1923年）', 'evt.coup', 1923, 1923, [(BUK, 'affected', 'end' if A2 else '')],
    'Under pressure from Moscow and the Central Asian Bureau, the chairman of the nazirs Fayzulla Khodzhayev was replaced (April–June 1923) and Fitrat and most other high officials were removed and deported to Russia.', '在莫斯科与中亚局压力下，纳齐尔会议主席法伊祖拉·霍贾耶夫被替换（1923年4—6月），菲特拉特及大多数高官被免职并流放俄国。', src='enwiki;' + FET)]
lk('E02691', [(ROA, 'party', 'start')])
lk('E02663', [(BUK, 'party', 'start')])
lk('E02662', [(KHO, 'party', 'start')])
if not A1:
    lk('E00729', [(URY, 'party', 'start')])

# ------------------------------------------------------------------ 9. records (exclusions.csv): tested and recorded (S176 C086, C092–C094)
REC = [dict(name_en='State of Buryat-Mongolia (Burnatskom)', name_zh='布里亚特-蒙古国（布里亚特民族委员会）', start=1917, end=1921, outcome='i1', region_id=NA, related_polity_id=RSFSR, source='enwiki;' + RU,
            reason_en='The Buryat National Committee (Burnatskom), set up by the All-Buryat congress of 1917, administered the Buryat aimags as a national autonomy within Russia, under Semyonov\'s and Kolchak\'s Whites (1918–1920); it never proclaimed independence and was divided between the Far Eastern Republic and the RSFSR\'s Buryat-Mongol autonomies (1921) (enwiki "State of Buryat-Mongolia"; S176 C086; S183)',
            reason_zh='1917年全布里亚特大会所设之布里亚特民族委员会以俄国境内民族自治体管理布里亚特诸艾马克，处谢苗诺夫与高尔察克白军之下（1918—1920年）；从未宣布独立，1921年分属远东共和国与俄罗斯苏维埃联邦社会主义共和国之布里亚特-蒙古自治区（英文维基“布里亚特-蒙古国”；S176 C086；S183）'),
       dict(name_en='Islamic Revolutionary State of Afghanistan (Nuristan)', name_zh='阿富汗伊斯兰革命国（努里斯坦）', start=1980, end=1995, outcome='defer', region_id=CA, related_polity_id=ISA, source='enwiki',
            reason_en='Mawlawi Afzal\'s Salafi state in the upper Bashgal valley, with consulates in Saudi Arabia and Pakistan, absorbed by the Taliban emirate after Afzal allied with it; the enwiki stub gives no dates of foundation or end and no list of its officers, so neither I3 nor the span can be tested; deferred (S176 C092; S183)',
            reason_zh='毛拉阿夫扎尔于巴什加尔河谷上游所建之萨拉菲派国家，于沙特阿拉伯与巴基斯坦设领事馆，阿夫扎尔与塔利班结盟后并入酋长国；英文维基小条目未载建立与终结年份及官员名单，I3与年代均无从检验；暂缓（S176 C092；S183）'),
       dict(name_en='Islamic Emirate of Kunar', name_zh='库纳尔伊斯兰酋长国', start=1991, end=1991, outcome='i3', region_id=CA, related_polity_id=ROA2, source='enwiki',
            reason_en='Jamil al-Rahman proclaimed the emirate in Kunar with ministers of its own in January 1991; Hekmatyar\'s forces overthrew it after the strike on Asadabad of 20 April 1991: about four months of control (I3) (S176 C093; S183)',
            reason_zh='贾米勒·拉赫曼于1991年1月在库纳尔宣布建立酋长国并自设部长；1991年4月20日阿萨达巴德遭袭后为希克马蒂亚尔之军推翻：控制约四个月（I3）（S176 C093；S183）'),
       dict(name_en='Islamic Emirate of Badakhshan (1996)', name_zh='巴达赫尚伊斯兰酋长国（1996年）', start=1996, end=1996, outcome='i3', region_id=CA, related_polity_id=ISA, source='enwiki',
            reason_en='Mawlawi Shariqi\'s Salafi emirate in Badakhshan collapsed quickly: he was assassinated and the Northern Alliance under Massoud took it in 1996 (I3) (S176 C094; S183)',
            reason_zh='毛拉沙里基于巴达赫尚之萨拉菲派酋长国旋即瓦解：其遇刺，1996年马苏德之北方联盟取之（I3）（S176 C094；S183）')]
for r in REC:
    d.add_exclusion(start_precision='circa' if r['outcome'] == 'defer' else '', end_precision='circa' if r['outcome'] == 'defer' else '', **r)

# ------------------------------------------------------------------ 10. administrations (W10)
AD = lambda **kw: d.add_administration(**kw)
AD(name_en='Uryankhay Krai (Russian protectorate)', name_zh='乌梁海边区（俄国保护地）', type='protectorate', start=1914, end=1917, admin_polity_ids=RUS_E, present_day_codes='RUS',
   wikidata='Q56282586', certainty='certain', source='enwiki;' + RU, **({} if A1 else {'native_polity_id': URY}),
   note_en='Tuva under the protectorate approved by Nicholas II (4 April 1914) and proclaimed on 17 April 1914, governed through a Russian commissioner with the ambyn-noyon kept; reaffirmed by the Russian Republic (1917) (S176 X0554; S183).',
   note_zh='尼古拉二世批准（1914年4月4日）、1914年4月17日宣布之保护地，由俄国专员治理并保留总管；俄罗斯共和国重申（1917年）（S176 X0554；S183）。')
AD(name_en='Tuva under Chinese and White occupation', name_zh='中国与白军占据下之图瓦', type='military_occupation', start=1918, end=1921, admin_polity_ids=ROC, present_day_codes='RUS',
   certainty='probable', source='enwiki',
   note_en='During the Russian Civil War the Beiyang government\'s troops and the Whites occupied Uryankhay (1918–1920) until the Red Army and its Mongolian allies took it (December 1920 – March 1921); the Republic of China is listed as the main occupying state (S183).',
   note_zh='俄国内战期间北洋政府军与白军占据乌梁海（1918—1920年），至红军及其蒙古盟军取之（1920年12月—1921年3月）；中华民国列为主要占据国（S183）。')
AD(name_en='Khorezm under Soviet control (1921–1924)', name_zh='苏维埃控制下之花剌子模（1921—1924年）', type='client_state', start=1921, end=1924, admin_polity_ids=f'{RSFSR};{USSR}', native_polity_id=KHO, present_day_codes='UZB;TKM',
   certainty='probable', source='enwiki;' + RU,
   note_en='The Khorezm People\'s Soviet Republic after the deposition of Yusupov (March 1921), its governments set up and replaced under Soviet control; the Khorezm SSR from October 1923, divided in the national delimitation (October 1924) (S176 R5 a; S183).',
   note_zh='优素福夫被推翻（1921年3月）后之花剌子模人民苏维埃共和国，其政府在苏维埃控制下组建与更换；1923年10月起为花剌子模苏维埃社会主义共和国，1924年10月于民族划界中被分割（S176 R5 a；S183）。')
if A2:
    AD(name_en='Bukhara under Soviet control (1923–1924)', name_zh='苏维埃控制下之布哈拉（1923—1924年）', type='client_state', start=1923, end=1924, admin_polity_ids=USSR, native_polity_id=BUK, present_day_codes='UZB;TJK;TKM',
       certainty='probable', source='enwiki;' + FET,
       note_en='The Bukharan republic after Moscow\'s purge of its government (1923), with an acting chairman of the nazirs; the Bukharan SSR from September 1924, divided in the national delimitation (October 1924) (S183 D2 a).',
       note_zh='莫斯科清洗其政府（1923年）后之布哈拉共和国，由代理纳齐尔会议主席主政；1924年9月起为布哈拉苏维埃社会主义共和国，1924年10月于民族划界中被分割（S183 D2 a）。')
AD(name_en='Tuvan People\'s Republic under Soviet control (1929–1944)', name_zh='苏联控制下之图瓦人民共和国（1929—1944年）', type='client_state', start=1929, end=1944, admin_polity_ids=USSR, native_polity_id=TUV, present_day_codes='RUS',
   certainty='probable', source='enwiki',
   note_en='Tuva after the coup of the Moscow-trained commissioners (January 1929), ruled by Salchak Toka (general secretary from 1932) on Soviet lines until the Little Khural asked to join the USSR (absorbed into the RSFSR, October 1944) (S176 R5 a; S183).',
   note_zh='受训于莫斯科之特派委员政变（1929年1月）后之图瓦，由萨尔恰克·托卡（1932年起任总书记）依苏联模式统治，至小呼拉尔请求加入苏联（1944年10月并入俄罗斯苏维埃联邦社会主义共和国）（S176 R5 a；S183）。')

# ------------------------------------------------------------------ 10b. relations
d.add_relation(EMB, BUK, 'succeeded_by', start=1920, certainty='certain', source=W, note_en='The Red Army took Bukhara (2 September 1920) and the people\'s republic was proclaimed (8 October 1920).', note_zh='红军取布哈拉（1920年9月2日），宣布成立人民共和国（1920年10月8日）。')
d.add_relation(KHI, KHO, 'succeeded_by', start=1920, certainty='certain', source=W, note_en='The khan abdicated (1 February 1920) and the people\'s republic was proclaimed (26 April 1920).', note_zh='汗退位（1920年2月1日），宣布成立人民共和国（1920年4月26日）。')
for pid, nen, nzh in ((BUK, 'Divided in the national delimitation (27 October 1924) between the Uzbek SSR, the Tajik ASSR and the Turkmen SSR, after the years under Soviet control (administrations).', '于民族划界（1924年10月27日）中分属乌兹别克苏维埃社会主义共和国、塔吉克自治共和国与土库曼苏维埃社会主义共和国，此前为苏维埃控制时期（见属地表）。'),
                      (KHO, 'Divided in the national delimitation (27 October 1924), after the years under Soviet control 1921–1924 (administrations).', '于民族划界（1924年10月27日）中被分割，此前为1921—1924年苏维埃控制时期（见属地表）。'),
                      (TUV, 'Absorbed into the RSFSR as an autonomous oblast (October 1944), after the years under Soviet control 1929–1944 (administrations).', '1944年10月以自治州并入俄罗斯苏维埃联邦社会主义共和国，此前为1929—1944年苏联控制时期（见属地表）。')):
    d.add_relation(pid, USSR, 'merged_into', start='' if (pid != BUK or A2) else 1924, certainty='certain', source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16) and flags
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ROA, 'Republic of Afghanistan', 'same', 'Q1415128', 'Snapshots 1973–1978 (0.64 million km²)', '快照1973—1978年（64万平方公里）')
CW(DRA, 'Afghanistan', 'part', 'Q889', 'The entity "Afghanistan" (Q889) draws the DRA-held country 1979–1986 (0.54–0.58 million km²), the Northern Alliance 1996–2005 and the whole country from 2006; the DRA is its 1979–1986 part (date_check: the data has 1978–1987)', '实体“Afghanistan”（Q889）绘1979—1986年民主共和国所控之国（54万至58万平方公里）、1996—2005年北方联盟及2006年起之全国；民主共和国为其1979—1986年部分（date_check：本数据作1978—1987年）')
CW(ISA, 'Mujahideen', 'part', 'Q42759', 'The entity "Mujahideen" draws the whole country 1990–1995 and 0.59 million km² in 1987–1989 (while the government held the cities); the Islamic State is its 1992–1995 part', '实体“Mujahideen”绘1990—1995年之全国及1987—1989年之59万平方公里（时政府据城市）；伊斯兰国为其1992—1995年部分')
CW(ISA, 'Afghanistan', 'part', 'Q889', 'The Northern Alliance territory of 1996–2005 (0.19 million km² in 1996–1999, 0.08 in 2000–2005) is drawn under "Afghanistan"', '1996—2005年北方联盟之地（1996—1999年19万平方公里，2000—2005年8万）绘于“Afghanistan”名下')
CW(IEA, 'Taliban', 'same', 'Q42418', 'Snapshots 1996–2005 (0.45–0.56 million km²); the data ends the first span in 2001 (date_check: Cliopatria continues the polygon through the insurgency to 2005)', '快照1996—2005年（45万至56万平方公里）；本数据第一段止于2001年（date_check：Cliopatria将多边形延续至2005年叛乱时期）')
CW(IEA, 'Afghanistan', 'part', 'Q889', 'The restored emirate (from 2021) is drawn under "Afghanistan" (0.64 million km²)', '复立之酋长国（2021年起）绘于“Afghanistan”名下（64万平方公里）')
CW(IRA, 'Afghanistan', 'part', 'Q889', 'The Islamic Republic is the 2006–2021 part of the entity (0.64 million km²); its 2001–2005 territory is not drawn as one polygon (date_check)', '伊斯兰共和国为该实体2006—2021年部分（64万平方公里）；其2001—2005年领土未绘为一多边形（date_check）')
for pid, nm, wd in ((KAZ, 'Kazakhstan', 'Q232'), (KGZ, 'Kyrgyzstan', 'Q813'), (TJK, 'Republic of Tajikistan', 'Q863'), (UZB, 'Republic of Uzbekistan', 'Q265'), (TKM, 'Turkmenistan', 'Q874')):
    CW(pid, nm, 'same', wd, 'Snapshots 1992–2024; the data starts 1991 (Cliopatria begins after the dissolution of the USSR)', '快照1992—2024年；本数据始于1991年（Cliopatria始于苏联解体之后）')
# flags: the S182 fetch lines (fetch_media.py, 2026-11-16: two Commons renames; the old names redirect to the same uploads)
d.set_flag(AFG, '1919', commons_file='Flag of Afghanistan (1909–1926).svg', source='enwiki', reason='S182 fetch line: Commons rename (the file is the octagram flag shown for 1919–1921 in enwiki "Flag of Afghanistan")')
d.set_flag(AFG, '1921', commons_file='Flag of Afghanistan (1921–1926).svg', source='enwiki', reason='S182 fetch line: Commons rename')
FAF = 'enwiki;fotw_afghanistan'
FL = [(ROA, 1973, 1974, 'Flag of Afghanistan (1973–1974).svg', 'official', 'Flag of the Republic of Afghanistan (1973–1974)', '阿富汗共和国国旗（1973—1974年）', 'The kingdom\'s tricolour kept with the year 1348 removed, 17 July 1973 – 8 May 1974 (enwiki "Flag of Afghanistan").', '沿用王国三色旗而去其1348年字样，1973年7月17日—1974年5月8日（英文维基“阿富汗国旗”）。'),
      (ROA, 1974, 1978, 'Flag of Afghanistan (1974–1978).svg', 'official', 'Flag of the Republic of Afghanistan (1974–1978)', '阿富汗共和国国旗（1974—1978年）', 'Horizontal black, red and green with the eagle emblem in the canton, 9 May 1974 – 26 April 1978.', '黑、红、绿横条，旗角饰鹰徽，1974年5月9日—1978年4月26日。'),
      (DRA, 1978, 1980, 'Flag of Afghanistan (1978–1980).svg', 'official', 'Flag of the Democratic Republic of Afghanistan (1978–1980)', '阿富汗民主共和国国旗（1978—1980年）', 'Red field with the yellow seal in the canton, 19 October 1978 – 21 April 1980; the transitional flag of April–October 1978 (the republic\'s flag without its seal) is not stored.', '红底，旗角饰黄色国徽，1978年10月19日—1980年4月21日；1978年4—10月之过渡旗（共和国旗去国徽）不予存录。'),
      (DRA, 1980, 1987, 'Flag of Afghanistan (1980-1987).svg', 'official', 'Flag of the Democratic Republic of Afghanistan (1980–1987)', '阿富汗民主共和国国旗（1980—1987年）', 'The black, red and green tricolour restored under Karmal\'s Fundamental Principles, with a new seal, 22 April 1980 – 29 November 1987.', '依卡尔迈勒之《基本原则》恢复黑、红、绿三色旗，配新国徽，1980年4月22日—1987年11月29日。'),
      (ROA2, 1987, 1992, 'Flag of Afghanistan (1987–1992).svg', 'official', 'Flag of the Republic of Afghanistan (1987–1992)', '阿富汗共和国国旗（1987—1992年）', 'The same tricolour with the seal changed under the constitution of 1987, 30 November 1987 – 26 April 1992.', '同样之三色旗，依1987年宪法更改国徽，1987年11月30日—1992年4月26日。'),
      (ISA, 1992, 2001, 'Flag of Afghanistan (1992-1996; 2001).svg', 'official', 'Flag of the Islamic State of Afghanistan (1992–2001)', '阿富汗伊斯兰国国旗（1992—2001年）', 'Horizontal green, white and black with the emblem, 7 December 1992 – 1996 and kept by the Northern Alliance to January 2002; the provisional flag of April–December 1992 is not stored.', '绿、白、黑横条配国徽，1992年12月7日—1996年，北方联盟沿用至2002年1月；1992年4—12月之临时旗不予存录。'),
      (IEA, 1996, 1997, 'Flag of Taliban (original).svg', 'attested', 'Flag of the Taliban (1996–1997)', '塔利班旗（1996—1997年）', 'A plain white flag, 27 September 1996 – 26 October 1997 (enwiki, citing Lohlker 2013).', '纯白旗，1996年9月27日—1997年10月26日（英文维基，引洛尔克2013年）。'),
      (IEA, 1997, 2001, 'Flag of Afghanistan (1997-2001).svg', 'official', 'Flag of the Islamic Emirate of Afghanistan (1997–2001)', '阿富汗伊斯兰酋长国国旗（1997—2001年）', 'The shahada in black on a white field, adopted as the national flag on 26 October 1997.', '白底黑字之清真言，1997年10月26日定为国旗。'),
      (IEA, 2021, '', 'Flag of Taliban.svg', 'official', 'Flag of the Islamic Emirate of Afghanistan (from 2021)', '阿富汗伊斯兰酋长国国旗（2021年起）', 'The white flag with the shahada, re-introduced on 15 August 2021 (variants with Pashto subtext exist).', '饰清真言之白旗，2021年8月15日复用（另有加普什图语字样之变体）。'),
      (IRA, 2002, 2004, 'Flag of Afghanistan (2002–2004, variant with golden arms).svg', 'official', 'Flag of the Transitional Islamic State of Afghanistan (2002–2004)', '阿富汗过渡伊斯兰国国旗（2002—2004年）', 'The vertical black, red and green tricolour with the golden arms and the year 1380, voted by the Loya Jirga (27 June 2002 – 9 October 2004); the white-arms version of January–June 2002 is not stored.', '大支尔格通过之黑、红、绿竖三色旗，配金色国徽与1380年字样（2002年6月27日—2004年10月9日）；2002年1—6月之白色国徽版本不予存录。'),
      (IRA, 2004, 2013, 'Flag of Afghanistan (2004–2013).svg', 'official', 'Flag of the Islamic Republic of Afghanistan (2004–2013)', '阿富汗伊斯兰共和国国旗（2004—2013年）', 'The tricolour with the arms of the 2004 constitution, 9 October 2004 – 19 August 2013.', '配2004年宪法国徽之三色旗，2004年10月9日—2013年8月19日。'),
      (IRA, 2013, 2021, 'Flag of Afghanistan (2013–2021).svg', 'official', 'Flag of the Islamic Republic of Afghanistan (2013–2021)', '阿富汗伊斯兰共和国国旗（2013—2021年）', 'The tricolour with the redrawn arms, 19 August 2013 – 15 August 2021.', '配重绘国徽之三色旗，2013年8月19日—2021年8月15日。'),
      (KAZ, 1991, 1992, 'Flag of the Kazakh Soviet Socialist Republic (1953–1991); Flag of Kazakhstan (1991–1992).svg', 'official', 'Flag of Kazakhstan (1991–1992)', '哈萨克斯坦国旗（1991—1992年）', 'The flag of the Kazakh SSR kept until the new flag (4 June 1992) (enwiki "Flag of Kazakhstan").', '沿用哈萨克苏维埃社会主义共和国旗，至新国旗（1992年6月4日）（英文维基“哈萨克斯坦国旗”）。'),
      (KAZ, 1992, '', 'Flag of Kazakhstan.svg', 'official', 'Flag of Kazakhstan', '哈萨克斯坦国旗', 'Sky blue with the golden sun, the steppe eagle and the national ornament, adopted 4 June 1992.', '天蓝底，饰金色太阳、草原雕与民族纹饰，1992年6月4日采用。'),
      (KGZ, 1991, 1992, 'Flag of the Kirghiz Soviet Socialist Republic.svg', 'official', 'Flag of Kyrgyzstan (1991–1992)', '吉尔吉斯斯坦国旗（1991—1992年）', 'The flag of the Kirghiz SSR kept until March 1992.', '沿用吉尔吉斯苏维埃社会主义共和国旗，至1992年3月。'),
      (KGZ, 1992, 2023, 'Flag of Kyrgyzstan (1992–2023).svg', 'official', 'Flag of Kyrgyzstan (1992–2023)', '吉尔吉斯斯坦国旗（1992—2023年）', 'Red with the yellow sun of forty rays and the tunduk, adopted 3 March 1992.', '红底，饰四十道光芒之黄日与毡房天窗，1992年3月3日采用。'),
      (KGZ, 2023, '', 'Flag of Kyrgyzstan.svg', 'official', 'Flag of Kyrgyzstan', '吉尔吉斯斯坦国旗', 'The flag with straightened sun rays adopted in December 2023.', '2023年12月采用之直光芒国旗。'),
      (TJK, 1991, 1992, 'Flag of Tajikistan (1991–1992).svg', 'official', 'Flag of Tajikistan (1991–1992)', '塔吉克斯坦国旗（1991—1992年）', 'The flag used from independence until the new flag (24 November 1992).', '自独立至新国旗（1992年11月24日）所用之旗。'),
      (TJK, 1992, '', 'Flag of Tajikistan.svg', 'official', 'Flag of Tajikistan', '塔吉克斯坦国旗', 'Red, white and green with the crown and seven stars, adopted 24 November 1992.', '红、白、绿横条，饰王冠与七星，1992年11月24日采用。'),
      (UZB, 1991, '', 'Flag of Uzbekistan.svg', 'official', 'Flag of Uzbekistan', '乌兹别克斯坦国旗', 'Blue, white and green with the crescent and twelve stars, adopted 18 November 1991.', '蓝、白、绿横条，饰新月与十二星，1991年11月18日采用。'),
      (TKM, 1991, 1992, 'Flag of the Turkmen Soviet Socialist Republic.svg', 'official', 'Flag of Turkmenistan (1991–1992)', '土库曼斯坦国旗（1991—1992年）', 'The flag of the Turkmen SSR kept until February 1992 (enwiki "Flag of Turkmenistan").', '沿用土库曼苏维埃社会主义共和国旗，至1992年2月（英文维基“土库曼斯坦国旗”）。'),
      (TKM, 1992, 1997, 'Flag of Turkmenistan (1992–1997).svg', 'official', 'Flag of Turkmenistan (1992–1997)', '土库曼斯坦国旗（1992—1997年）', 'Green with the carpet guls, the crescent and five stars, adopted 19 February 1992.', '绿底，饰地毯纹样、新月与五星，1992年2月19日采用。'),
      (TKM, 1997, 2001, 'Flag of Turkmenistan (1997-2001).svg', 'official', 'Flag of Turkmenistan (1997–2001)', '土库曼斯坦国旗（1997—2001年）', 'The flag with the olive branches of neutrality added (1997).', '加饰象征中立之橄榄枝之旗（1997年）。'),
      (TKM, 2001, '', 'Flag of Turkmenistan.svg', 'official', 'Flag of Turkmenistan', '土库曼斯坦国旗', 'The present flag in the proportions of 2001.', '2001年比例之现行国旗。'),
      (TUV, 1921, 1926, 'Flag of Tannu Tuva (1921-1926).svg', 'attested', 'Flag of Tannu Tuva (1921–1926)', '唐努图瓦国旗（1921—1926年）', 'The flag of the Tannu Tuva People\'s Republic shown in enwiki "Flag of Tuva" (historical flags).', '英文维基“图瓦旗帜”（历史旗帜）所示唐努图瓦人民共和国旗。'),
      (TUV, 1926, 1929, 'Flag of the Tuvan People\'s Republic (1926-1930).svg', 'attested', 'Flag of the Tuvan People\'s Republic (1926–1930)', '图瓦人民共和国国旗（1926—1930年）', 'The first official flag and emblem adopted in 1926 (enwiki "Tuvan People\'s Republic"), with the Buddhist khorlo removed after the coup.', '1926年采用之首面正式国旗与国徽（英文维基“图瓦人民共和国”），政变后去其佛教法轮。'),
      (BUK, 1920, BUK_END, 'Flag of the Bukharan People\'s Soviet Republic.svg', 'attested', 'Flag of the Bukharan People\'s Soviet Republic', '布哈拉人民苏维埃共和国国旗', 'Green with the crescent and the hammer and sickle, designed at the foundation (enwiki).', '绿底，饰新月与锤子镰刀，建国时所设计（英文维基）。'),
      (KHO, 1920, 1921, 'Flag of Khiva 1920-1923.svg', 'attested', 'Flag of the Khorezm People\'s Soviet Republic (1920–1923)', '花剌子模人民苏维埃共和国国旗（1920—1923年）', 'The flag shown in the enwiki infobox for 1920–1923.', '英文维基信息框所示1920—1923年之旗。')]
for pid, s_, e_, f_, evd, nen_, nzh_, xen, xzh in FL:
    d.add_flag(pid, start=s_, end=e_, commons_file=f_, evidence=evd, source=(FAF if pid in (ROA, DRA, ROA2, ISA, IEA, IRA) else 'enwiki;' + FOTW), certainty='probable',
               name_en=nen_, name_zh=nzh_, note_en=xen, note_zh=xzh)

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Compared with the modern South and East Asian
#     states graded in S175 and G01 (Pakistan, Bangladesh, Mongolia, the Mongolian People's Republic). No S or A grade.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LE_ = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE_[0] + en, LE_[1] + zh)
WARD = g('D', 'War devastation; millions of refugees.', '战争破坏；数百万难民。')
RT = {}
RT[ROA] = [CC(g('C', 'Seven-year plan with Soviet and Iranian aid.', '借苏联与伊朗援助之七年计划。'), g('C', 'Soviet-trained army.', '苏联训练之军队。'), ORD, ORD,
              g('D', 'Rule by decree; purges of left and Islamists.', '颁令统治；清洗左派与伊斯兰主义者。'), ORD)]
RT[DRA] = [CC(g('D', 'Land reform chaos and revolt.', '土地改革之混乱与叛乱。'), g('D', 'Army mutinies; the Herat uprising.', '军队哗变；赫拉特起义。'), g('D', 'Coercive literacy campaign; clergy persecuted.', '强制扫盲运动；迫害宗教人士。'), ORD,
              g('D', 'Khalq purges; Amin killed Taraki.', '人民派清洗；阿明杀塔拉基。'), g('D', 'Mass executions at Pul-e-Charkhi.', '普勒查尔希之大规模处决。')),
           CC(WARD, g('C', 'The DRA army fought with the Soviet army beside it.', '民主共和国军队与苏军并肩作战。'), g('D', 'Universities sovietised; exodus of the educated.', '大学苏维埃化；知识阶层出走。'), ORD,
              g('D', 'KhAD secret police; Soviet advisers in every ministry.', '国家情报局秘密警察；各部皆有苏联顾问。'), g('D', 'Five million refugees; villages destroyed.', '五百万难民；村庄被毁。')),
           CC(WARD, g('C', 'Held the cities with Soviet support.', '借苏联支持守城市。'), g('D', 'Exodus of the educated continued.', '知识阶层继续出走。'), ORD,
              g('D', 'National Reconciliation offered; party rule kept.', '提出民族和解；党的统治不变。'), g('D', 'Refugee camps in Pakistan and Iran.', '巴基斯坦与伊朗之难民营。'))]
RT[ROA2] = [CC(WARD, g('C', 'Held the cities as Soviet troops left.', '苏军撤离时守住城市。'), g('D', 'War and emigration.', '战争与移民。'), ORD,
               g('C', 'Presidency and a multi-party constitution.', '总统制与多党宪法。'), g('D', 'Refugees and war casualties.', '难民与战争伤亡。')),
            CC(WARD, g('C', 'Repulsed the mujahideen at Jalalabad (1989).', '于贾拉拉巴德击退圣战者（1989年）。'), g('D', 'War and emigration.', '战争与移民。'), ORD,
               g('D', 'Tanai\'s coup attempt; collapse when aid ended.', '塔奈未遂政变；援助终止后崩溃。'), g('D', 'Refugees and war casualties.', '难民与战争伤亡。'))]
RT[ISA] = [CC(g('D', 'Kabul destroyed in factional war.', '喀布尔毁于派系战争。'), g('D', 'Rival militias fought each other.', '敌对民兵相互混战。'), g('D', 'The National Museum looted.', '国家博物馆遭劫。'), g('D', 'Infrastructure destroyed.', '基础设施被毁。'),
              g('D', 'A government without control of its capital.', '无法控制首都之政府。'), g('D', 'Massacres such as Afshar (1993).', '阿夫沙尔等屠杀（1993年）。')),
           CC(g('D', 'Subsistence in the mountain north-east.', '东北山地之自给经济。'), g('C', 'Massoud held the Panjshir against the Taliban.', '马苏德守潘杰希尔以抗塔利班。'), g('D', 'War-torn provinces.', '饱受战乱之省份。'), g('D', 'Little infrastructure.', '基础设施甚少。'),
              g('D', 'A rump government of warlords.', '军阀之残余政府。'), g('D', 'Displacement and war crimes on both sides.', '流离失所与双方之战争罪行。'))]
RT[IEA] = [CC(g('D', 'Drought, sanctions and the opium economy.', '旱灾、制裁与鸦片经济。'), g('C', 'Conquered about 90% of the country.', '征服全国约九成。'), g('D', 'Bamiyan Buddhas destroyed; music and images banned.', '摧毁巴米扬大佛；禁音乐与图像。'), g('D', 'Little infrastructure.', '基础设施甚少。'),
              g('D', 'Rule by decree of the Amir al-Mu\'minin from Kandahar.', '信士的长官自坎大哈颁令统治。'), g('D', 'Women excluded from schools and work.', '妇女被排除于学校与工作之外。')),
           CC(g('D', 'Aid cut and banking collapse.', '援助中断，银行业崩溃。'), g('C', 'Controls the whole country.', '控制全国。'), g('D', 'Girls barred from secondary and higher education.', '禁止女童接受中等与高等教育。'), g('D', 'Ordinary infrastructure, little investment.', '基础设施一般，投资甚少。'),
              g('D', 'Unelected theocratic rule.', '非民选之神权统治。'), g('D', 'Women barred from most work and public life.', '妇女被禁止从事大部分工作与公共生活。'))]
RT[IRA] = [CC(g('D', 'Reconstruction beginning with aid.', '借援助开始重建。'), g('D', 'Security in foreign hands (ISAF).', '安全依赖外国（国际安全援助部队）。'), g('C', 'Schools reopened to girls.', '学校重新对女童开放。'), ORD,
              g('C', 'Bonn process: Loya Jirgas and a constitution.', '波恩进程：大支尔格与宪法。'), g('C', 'Return of millions of refugees.', '数百万难民返回。')),
           CC(g('C', 'Aid-driven growth; the opium economy persisted.', '援助推动之增长；鸦片经济持续。'), g('D', 'Dependent on NATO against the insurgency.', '依赖北约对抗叛乱。'), g('C', 'Media and universities expanded.', '媒体与大学扩张。'), g('C', 'Mobile networks and roads built.', '移动网络与道路建成。'),
              g('C', 'Elections, with fraud and corruption.', '选举，伴随舞弊与腐败。'), g('C', 'Girls in school; women in parliament.', '女童入学；妇女入议会。')),
           CC(g('D', 'Aid drawdown and recession.', '援助缩减与衰退。'), g('D', 'The army collapsed in 2021.', '军队于2021年崩溃。'), g('C', 'Media and universities.', '媒体与大学。'), ORD,
              g('D', 'Disputed elections and a divided government.', '有争议之选举与分裂之政府。'), g('C', 'Girls in school; growing insecurity.', '女童入学；不安全加剧。'))]
RT[KGZ] = [CC(g('D', 'Output collapsed after the Soviet end.', '苏联终结后产出崩溃。'), g('D', 'Small army; Batken incursions.', '小规模军队；巴特肯入侵。'), ORD, ORD,
              g('C', 'Early pluralism, then a stronger presidency.', '早期多元，继而总统权力加强。'), ORD),
           CC(g('D', 'Remittances and the Kumtor gold mine.', '侨汇与库姆托尔金矿。'), g('D', 'Small army; foreign bases.', '小规模军队；外国基地。'), ORD, ORD,
              g('D', 'Power concentrated in Bakiyev\'s family.', '权力集中于巴基耶夫家族。'), ORD),
           CC(g('D', 'Remittances; poverty widespread.', '侨汇；贫困普遍。'), g('D', 'Small army.', '小规模军队。'), ORD, ORD,
              g('C', 'Competitive parliamentary politics.', '具竞争性之议会政治。'), g('D', 'Osh ethnic violence (2010).', '奥什民族暴力事件（2010年）。')),
           CC(g('C', 'Growth from trade with Russia and China.', '与俄罗斯及中国之贸易推动增长。'), g('C', 'Border war with Tajikistan (2022).', '与塔吉克斯坦之边境战争（2022年）。'), ORD, ORD,
              g('D', 'Presidential power with pressure on media.', '总统集权，压制媒体。'), ORD)]
RT[KAZ] = [CC(g('D', 'Deep contraction after independence.', '独立后严重收缩。'), g('C', 'Gave up the Soviet nuclear arsenal.', '放弃苏联核武库。'), ORD, ORD, ORD, ORD),
           CC(g('B', 'Oil boom; upper-middle income.', '石油繁荣；中上收入。'), ORD, ORD, ORD, g('C', 'Authoritarian but stable presidency.', '威权但稳定之总统制。'), ORD),
           CC(g('C', 'Oil economy slowed by the pandemic.', '石油经济受疫情拖累。'), ORD, ORD, ORD, g('C', 'Dual power with the Elbasy.', '与民族领袖之双重权力。'), ORD),
           CC(g('C', 'Oil and transit trade; reform plans.', '石油与过境贸易；改革计划。'), ORD, ORD, ORD, g('C', 'Constitutional reform after the unrest.', '动乱后修宪。'), ORD)]
RT[TJK] = [CC(g('D', 'War destroyed the economy.', '战争摧毁经济。'), g('D', 'Government relied on Russian and Uzbek forces.', '政府依赖俄罗斯与乌兹别克部队。'), g('D', 'War and emigration of the educated.', '战争与知识阶层移民。'), g('D', 'Industry collapsed.', '工业崩溃。'),
              g('D', 'Civil war between regional clans.', '地方派系间之内战。'), g('D', 'Tens of thousands killed, many displaced.', '数万人死亡，多人流离。')),
           CC(g('D', 'Remittances about a third of GDP.', '侨汇约占国内生产总值三分之一。'), g('D', 'Small army; Russian base.', '小规模军队；俄军基地。'), ORD, ORD,
              g('D', 'Opposition sidelined; family rule.', '反对派被边缘化；家族统治。'), ORD),
           CC(g('D', 'Poorest of the former Soviet states.', '前苏联国家中最贫穷者。'), g('D', 'Small army; Russian base.', '小规模军队；俄军基地。'), ORD, ORD,
              g('D', 'Opposition banned; dynastic plans.', '取缔反对派；王朝式安排。'), g('D', 'Repression in Gorno-Badakhshan (2022).', '镇压戈尔诺-巴达赫尚（2022年）。'))]
RT[UZB] = [CC(g('C', 'Cotton and gold under state control.', '国家控制下之棉花与黄金。'), g('C', 'The largest army in Central Asia.', '中亚最大之军队。'), ORD, ORD,
              g('D', 'Opposition suppressed.', '压制反对派。'), g('D', 'Forced labour in the cotton harvest.', '棉花收获之强迫劳动。')),
           CC(g('C', 'Gas and cotton exports; closed currency.', '天然气与棉花出口；封闭货币。'), g('C', 'Large army.', '大规模军队。'), ORD, ORD,
              g('D', 'Repression after Andijan.', '安集延后之镇压。'), g('D', 'Forced labour and torture.', '强迫劳动与酷刑。')),
           CC(g('C', 'Currency liberalised; growth near 5–6%.', '货币自由化；增长约5—6%。'), g('C', 'Large army.', '大规模军队。'), ORD, ORD,
              g('C', 'Reforms within an authoritarian system.', '威权体制内之改革。'), g('C', 'Forced labour in cotton ended.', '终止棉花强迫劳动。'))]
RT[TKM] = [CC(g('C', 'Gas exports to Russia.', '向俄罗斯出口天然气。'), g('D', 'Small army; permanent neutrality.', '小规模军队；永久中立。'), g('D', 'Ruhnama cult; libraries closed.', '《鲁赫纳玛》崇拜；关闭图书馆。'), g('D', 'Hospitals outside the capital closed.', '关闭首都以外之医院。'),
              g('D', 'Personality cult; president for life.', '个人崇拜；终身总统。'), g('D', 'Closed society; no free press.', '封闭社会；无新闻自由。')),
           CC(g('C', 'Gas pipeline to China (2009).', '通往中国之天然气管道（2009年）。'), g('D', 'Small army; neutrality.', '小规模军队；中立。'), g('D', 'A new personality cult.', '新的个人崇拜。'), ORD,
              g('D', 'Personalist rule.', '个人统治。'), g('D', 'Closed society.', '封闭社会。')),
           CC(g('C', 'Gas exports to China.', '向中国出口天然气。'), g('D', 'Small army; neutrality.', '小规模军队；中立。'), g('D', 'State-directed culture.', '国家主导之文化。'), ORD,
              g('D', 'Dynastic succession.', '王朝式继承。'), g('D', 'Closed society.', '封闭社会。'))]
RT[BUK] = [CC(g('D', 'Basmachi war ruined Eastern Bukhara.', '巴斯马奇战争毁东布哈拉。'), g('D', 'The Red Army fought; ministers defected.', '红军作战；部长投敌。'), g('C', 'Fitrat\'s school reform; students sent to Germany.', '菲特拉特之学校改革；派学生赴德。'), g('D', 'Little modern technology.', '现代技术甚少。'),
              g('D', 'Defections and Moscow\'s growing control.', '叛逃与莫斯科之控制日增。'), g('C', 'Waqf and land reform; equality of women declared.', '瓦克夫与土地改革；宣布男女平等。'))]
RT[KHO] = [CC(g('D', 'War with Junaid Khan\'s Turkmen.', '与朱奈德汗之土库曼人交战。'), le('D', 'depended on the Red Army.', '依赖红军。'), ORD, le('D', 'oasis irrigation only.', '仅有绿洲灌溉。'),
              g('D', 'A short-lived government.', '短命之政府。'), ORD)]
RT[TUV] = [CC(le('D', 'nomadic herding.', '游牧畜牧。'), le('D', 'a small militia.', '小规模民兵。'), g('C', 'Lamaseries and the Mongolian script.', '喇嘛寺与蒙古文。'), le('D', 'pastoral techniques.', '畜牧技术。'),
              g('C', 'Khurals and a constitution.', '呼拉尔与宪法。'), ORD),
           CC(le('D', 'nomadic herding.', '游牧畜牧。'), le('D', 'a small army.', '小规模军队。'), g('C', 'Buddhism made the state religion (1928).', '以佛教为国教（1928年）。'), le('D', 'pastoral techniques.', '畜牧技术。'),
              g('C', 'One-party government under Donduk Kuular.', '东杜克·库拉尔治下之一党政府。'), ORD)]
if not A1:
    RT[URY] = [CC(le('D', 'nomadic herding and fur tribute.', '游牧与毛皮贡赋。'), le('D', 'khoshun levies.', '旗兵。'), ORD, le('D', 'pastoral techniques.', '畜牧技术。'),
                  g('D', 'The khoshuns divided between Russia and Mongolia.', '诸旗分附俄国与蒙古。'), ORD)]
RSRC = {p: 'enwiki' for p in ALL}
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()

# the S182 fetch line: rename the two media.csv rows to the Commons names now used (same files: the sha1 and size are unchanged)
import csv as _csv
_p = 'data/media.csv'
_rows = list(_csv.DictReader(open(_p, encoding='utf-8')))
_cols = list(_rows[0].keys())
_ren = {'Flag of Afghanistan (1919-1928).svg': 'Flag of Afghanistan (1909–1926).svg', 'Flag of Afghanistan (1921-1928).svg': 'Flag of Afghanistan (1921–1926).svg'}
if not any(r['commons_file'] in _ren.values() for r in _rows):
    for r in _rows:
        if r['commons_file'] in _ren:
            r['commons_file'] = _ren[r['commons_file']]
    _rows.sort(key=lambda r: r['commons_file'])
    with open(_p, 'w', encoding='utf-8', newline='') as _f:
        _w = _csv.DictWriter(_f, fieldnames=_cols, lineterminator='\n'); _w.writeheader(); _w.writerows(_rows)
    print('  media.csv: two rows renamed to the current Commons names (S182 fetch line)')
