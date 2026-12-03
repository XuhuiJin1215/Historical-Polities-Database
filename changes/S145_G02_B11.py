"""S145 — S3-G02-B11: the mainland states since 1932 (Thailand, Myanmar, the Vietnamese, Lao and Cambodian states; add the
People's Republic of Kampuchea, R5). PROPOSED 2026-11-14. Report notes/sessions/2026-11-14-S145-G02-B11.md.
Template: changes/S144_G02_B10b.py. The first batch with the administrations step (W10, standards v1.46).

One batch under W6 (41 phases after re-phasing, 243 ruler rows with the recommended switches; planning figures 41 phases and 174 rows).
Records: Republic of South Vietnam (PRG) i2_t2 (C144, R5), the Khmer Rouge zones and the CGDK (C145), Wa State i1 (C147),
Kawthoolei i3 (C148).

Switches (recommendation first; see the report):
  D1 Democratic Kampuchea's end: 'a' 1979, the fall of Phnom Penh (afterwards border base areas in Thai sanctuary, a UN seat
                              but no defined administered territory: §3.3a not met) | 'b' 1982, kept alive by §3.3a while
                              the Khmer Rouge held its border zones, until it was merged into the CGDK (June 1982).
  D2 People's Republic of Kampuchea (State of Cambodia), end: 'a' 1992, UNTAC (operational 15 March 1992) with direct control
                              of its foreign affairs, defence, finance, security and information ministries under the Paris
                              Agreements (I2 T2; the Supreme National Council held sovereignty) | 'b' 1993, the constitution
                              of 24 September 1993 (UNTAC's control nominal in practice).
  D3 Myanmar 2026: 'a' a phase from the presidency of Min Aung Hlaing under the 2008 constitution (10 April 2026; government
                              type as 2011–2021) | 'b' no boundary: military rule continues (the 2021– phase runs on).

Run from the repo root:  python changes/S145_G02_B11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3')
SW = {k: os.environ.get(f'S145_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S145')
DATE = '2026-11-14'
W = 'enwiki'
SEA = 'reg.southeast_asia'
THA, DRV, MMR, LAK, KHS, SOV, RVN, KHR, DK, LPR, SRV, KOC = ('P01102', 'P01111', 'P01128', 'P01124', 'P01145', 'P01134',
                                                            'P01147', 'P01226', 'P01250', 'P01258', 'P01265', 'P01337')
JPN, UK, ROC, USA, PRC, FR2E, FR3, FR4, KONB, NGUYEN, CAMB0, SIAM = ('P01032', 'P00859', 'P01062', 'P00895', 'P01138', 'P01008',
                                                                    'P01033', 'P01115', 'P00887', 'P00917', 'P00327', 'P00899')
DK_END = 1979 if A1 else 1982
PRK_END = 1992 if A2 else 1993

# ------------------------------------------------------------------ sources
for args in [
        ('countrystudy_cambodia_niu', 'Judy Ledgerwood, "Cambodia Since April 1975", Northern Illinois University, Center for Southeast Asian Studies (SEAsite)', 'https://seasite.niu.edu/khmer/ledgerwood/Part3.htm', DATE,
         'Read through search extracts (parts 3 and 4): with strong support from the United States, China and ASEAN, Democratic Kampuchea kept the Cambodian seat at the United Nations; after the CGDK was formed some units moved their bases a few kilometres across the Thai border into Cambodia; 1989 to mid-1993 a transition, Vietnam withdrawing its forces in September 1989'),
        ('globalsecurity_prk', 'GlobalSecurity.org, "Vietnamese Occupation – 1979–1989" (Cambodia)', 'https://www.globalsecurity.org/military/world/cambodia/history-vietnam.htm', DATE,
         'Read through a search extract: Vietnamese forces took Phnom Penh on 7 January 1979; on 10 January 1979 the People\'s Republic of Kampuchea under Heng Samrin took over; an occupation army of about 180,000 troops from 1979 to September 1989, when the last Vietnamese troops left'),
        ('irrawaddy_wa', 'The Irrawaddy, review of "Stalemate: Autonomy and Insurgency on the China–Myanmar Border" (2022)', 'https://www.irrawaddy.com/culture/books/trailblazing-account-captures-complexities-of-northeast-myanmars-uwsa.html', DATE,
         'Read through a search extract: the UWSP and UWSA have built a de facto autonomous zone of about 20,000 km² between Myanmar and China, with its own administration (courts, hospitals, schools, law enforcement, trading companies); the UWSA is committed first to its own autonomy'),
        ('ap_myanmar_2026', 'Associated Press, "Myanmar military chief who led 2021 army takeover takes presidency after criticized election" (10 April 2026), with AFP, "Myanmar junta chief elected president by pro-military MPs" (4 April 2026)', 'https://wtop.com/world/2026/04/myanmar-military-chief-who-led-2021-army-takeover-takes-presidency-after-criticized-election/', DATE,
         'Read through search extracts: elected by parliament on 3 April 2026 (429 of 584 votes) after the December 2025 – January 2026 election; he relinquished the post of commander-in-chief (to Ye Win Oo), the constitution barring the president from holding it, and was sworn in on 10 April 2026 with 28 of 30 ministers current or former generals or USDP lawmakers'),
        ('dccam_anlong_veng', 'Documentation Center of Cambodia, "A History of the Anlong Veng Community" (2014)', 'https://www.dccam.org/wp-content/uploads/04_Peace/A-History-of-The-Anlong-Veng-Community-EN.pdf', DATE,
         'Read through a search extract: after 1979 Khmer Rouge forces scattered to jungles, mountains and border areas; Mountain 1003 in the Dangrek range was their base, from which they re-took and settled Anlong Veng only in early 1990')]:
    d.add_source(*args)
for args in [
        ('britannica_laos', 'Encyclopaedia Britannica, "Laos: Under foreign rule"', 'https://www.britannica.com/place/Laos/Under-foreign-rule', DATE,
         'Read through a search extract: the French took further steps toward granting independence to Laos in October 1953 while keeping control of military matters; the Laotian communists ended the monarchy and established the Lao People\'s Democratic Republic in December 1975'),
        ('britannica_myanmar', 'Encyclopaedia Britannica, "Myanmar: The emergence of nationalism"', 'https://www.britannica.com/place/Myanmar/The-emergence-of-nationalism', DATE,
         'Read through a search extract: the London agreement of January 1947; a new constitution was written and on 4 January 1948 Burma became a sovereign, independent republic'),
        ('systemicpeace_svn', 'Center for Systemic Peace, Polity5 country report "South Vietnam" (2018)', 'https://www.systemicpeace.org/polity/P5SouthVietnam2018.pdf', DATE,
         'Read through a search extract: Diem removed Bao Dai as chief of state and made himself president in a government-manipulated referendum in October 1955; on 26 October 1955 South Vietnam declared itself a republic'),
        ('history_khmer_rep', 'History.com (A&E Television Networks), "This Day in History, 9 October: Khmer Republic proclaimed in Cambodia"', 'https://www.history.com/this-day-in-history/khmer-republic-proclaimed-in-cambodia', DATE,
         'Read through a search extract: the Khmer Republic was proclaimed in Cambodia on 9 October 1970; between 1970 and 1975 Lon Nol and his army (FANK), with US support, fought the Khmer Rouge')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
CONT = ('contemporary records.', '同时代记载。')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (titles)
for tid, en, zh, nen, nzh in [
        ('title.chairman_of_the_narc', 'Chairman of the National Administrative Reform Council', '国家行政改革委员会主席',
         'Head of the Thai junta of October 1976 (renamed the Revolutionary Council in October 1977)', '1976年10月泰国军政府之首（1977年10月改称革命委员会）'),
        ('title.chairman_of_the_npkc', 'Chairman of the National Peace Keeping Council', '国家维持和平委员会主席',
         'Head of the Thai junta of February 1991', '1991年2月泰国军政府之首'),
        ('title.chairman_of_the_cns', 'Chairman of the Council for National Security', '国家安全理事会主席',
         'Head of the Thai junta of September 2006 (Council for Democratic Reform until 1 October 2006)', '2006年9月泰国军政府之首（至2006年10月1日称民主改革委员会）'),
        ('title.chairman_of_the_sac', 'Chairman of the State Administration Council', '国家管理委员会主席',
         'Head of the Myanmar junta of February 2021 until its replacement by the State Security and Peace Commission (31 July 2025)', '2021年2月缅甸军政府之首，至2025年7月31日为国家安全与和平委员会所代'),
        ('title.chairman_of_the_sspc', 'Chairman of the State Security and Peace Commission', '国家安全与和平委员会主席',
         'Head of the Myanmar body that replaced the State Administration Council (31 July 2025) until the government of April 2026', '2025年7月31日取代国家管理委员会之缅甸机构之首，至2026年4月政府成立'),
        ('title.general_secretary_of_icp', 'General Secretary of the ICP', '印度支那共产党总书记',
         'Leader of the Indochinese Communist Party (formally dissolved in November 1945, re-founded as the Workers\' Party of Vietnam in 1951)', '印度支那共产党之领导人（1945年11月形式上解散，1951年重建为越南劳动党）'),
        ('title.chairman_of_the_government', 'Chairman of the Government', '政府主席',
         'Head of the government of the Democratic Republic of Vietnam 1945–1955, held by the president', '1945—1955年越南民主共和国政府之首，由主席兼任'),
        ('title.chairman_of_the_kprc', 'Chairman of the People\'s Revolutionary Council', '人民革命委员会主席',
         'Head of the Kampuchean People\'s Revolutionary Council, the provisional state organ of the People\'s Republic of Kampuchea (1979–1981)', '柬埔寨人民革命委员会之首，柬埔寨人民共和国之临时国家机关（1979—1981年）'),
        ('title.general_secretary_of_kprp', 'General Secretary of the KPRP', '柬埔寨人民革命党总书记',
         'Leader of the Kampuchean People\'s Revolutionary Party (renamed Cambodian People\'s Party in October 1991)', '柬埔寨人民革命党之领导人（1991年10月改名柬埔寨人民党）'),
        ('title.president_of_the_cpp', 'President of the CPP', '柬埔寨人民党主席',
         'Leader of the Cambodian People\'s Party from October 1991', '1991年10月起柬埔寨人民党之领导人'),
        ('title.first_prime_minister', 'First Prime Minister', '第一首相',
         'Senior of the two co-prime ministers of Cambodia 1993–1998', '1993—1998年柬埔寨两位联合首相中之居首者'),
        ('title.second_prime_minister', 'Second Prime Minister', '第二首相',
         'Junior of the two co-prime ministers of Cambodia 1993–1998', '1993—1998年柬埔寨两位联合首相中之居次者')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 1. add: the People's Republic of Kampuchea (S128 C143, R5)
PRK_START_EN = ('S3-G02-B11 (S145), S128 C143: the state founded at Phnom Penh behind the Vietnamese army, which took the city on 7 January 1979; the Kampuchean People\'s Revolutionary Council under Heng Samrin, set up on 8 January, proclaimed the People\'s Republic of Kampuchea (10 January 1979). '
                'Under R5 (S128, standards v1.42) a state founded behind a foreign army by local leaders with its own constitution (1981) and institutions passes T3 from its foundation, and the Vietnamese occupation army (about 180,000 troops, to September 1989) is a phase, as the Soviet intervention in the DRA. Renamed State of Cambodia on 30 April 1989; the ruling party dropped Marxism–Leninism and became the Cambodian People\'s Party (October 1991). ')
PRK_START_ZH = ('S3-G02-B11（S145），S128 C143：随越南军队建立于金边之国家，越军于1979年1月7日攻占该城；1月8日成立之韩桑林领导之柬埔寨人民革命委员会宣布成立柬埔寨人民共和国（1979年1月10日）。'
                '依R5（S128，标准v1.42），当地领导人在外国军队之后建立、具自己之宪法（1981年）与机构之国家自建立起即合T3，越南占领军（约18万人，至1989年9月）为一阶段，同苏联干预阿富汗民主共和国。1989年4月30日更名柬埔寨国；执政党放弃马克思列宁主义并改名柬埔寨人民党（1991年10月）。')
if A2:
    PRK_END_EN = ('Ends in 1992 (S145 D2 a): under the Paris Peace Agreements (23 October 1991) the Supreme National Council embodied Cambodian sovereignty and delegated to the UN Transitional Authority (UNTAC, operational 15 March 1992) all powers needed to carry them out, including direct control of the foreign affairs, defence, finance, public security and information of the existing administrations (I2 T2; the text sets the presumption, although UNTAC\'s control was weak in practice). Nominal end: 1993 (the constitution of 24 September 1993 restored the monarchy). UNTAC itself had no administering polity and is recorded as a non-polity (X0304). ')
    PRK_END_ZH = ('止于1992年（S145 D2 a）：依《巴黎和平协定》（1991年10月23日），最高民族委员会体现柬埔寨主权，并授联合国柬埔寨过渡时期权力机构（UNTAC，1992年3月15日开始运作）执行协定所需之一切权力，包括直接控制现存行政当局之外交、国防、财政、公安与新闻（I2 T2；以条约文本为推定，尽管UNTAC之控制实际上薄弱）。名义终止：1993年（1993年9月24日宪法恢复君主制）。UNTAC本身无管辖政权，记为非政权（X0304）。')
else:
    PRK_END_EN = ('Ends in 1993 (S145 D2 b): the State of Cambodia kept its own administration and army through the UNTAC period (1992–1993), UNTAC\'s control of its ministries being nominal in practice, until the Constituent Assembly elected in May 1993 adopted the constitution of 24 September 1993, which restored the monarchy. ')
    PRK_END_ZH = ('止于1993年（S145 D2 b）：UNTAC时期（1992—1993年）柬埔寨国保有自己之行政与军队，UNTAC对其各部之控制实际上有名无实，至1993年5月选出之制宪议会通过1993年9月24日宪法、恢复君主制止。')
PRK_PH = [P(1979, 1989, 'People\'s Republic of Kampuchea', '柬埔寨人民共和国',
            'From the fall of Phnom Penh and the People\'s Revolutionary Council (January 1979): the Vietnamese occupation and advisers, the famine of 1979–1980 and international relief, the constitution of 1981, war with the Khmer Rouge and the non-communist resistance on the Thai border (the K5 plan), until the renaming as State of Cambodia and the Vietnamese withdrawal (1989).',
            '自金边陷落与人民革命委员会（1979年1月）起：越南占领与顾问，1979—1980年饥荒与国际救济，1981年宪法，与泰国边境之红色高棉及非共抵抗力量之战（K5计划），至更名柬埔寨国与越军撤出（1989年）止。'),
          P(1989, PRK_END, 'State of Cambodia', '柬埔寨国',
            'Short phase: a mandatory boundary (a change of government type). From the constitutional amendments of April 1989 (Buddhism the state religion, private property) and the Vietnamese withdrawal (September 1989): the Paris Peace Agreements (1991), the end of the party\'s Marxism–Leninism' + (', until UNTAC took up its powers (March 1992).' if A2 else ', the UNTAC period and the elections of May 1993, until the constitution of September 1993.'),
            '短阶段：强制分界（政体变更）。自1989年4月修宪（佛教为国教、承认私有财产）与越军撤出（1989年9月）起：《巴黎和平协定》（1991年），执政党放弃马克思列宁主义' + ('，至UNTAC行使其权力（1992年3月）止。' if A2 else '，UNTAC时期与1993年5月选举，至1993年9月宪法止。'))]
PRK = d.add_polity(fields={'region_id': SEA, 'evidence_tier': 'A', 'present_day_codes': 'KHM', 'name_en': 'People\'s Republic of Kampuchea', 'name_zh': '柬埔寨人民共和国',
                           'enwiki': 'People\'s Republic of Kampuchea', 'founder_en': 'Heng Samrin', 'founder_zh': '韩桑林'},
                   spans=[{'start': 1979, 'end': PRK_END, 'certainty': 'certain', 'source': 'enwiki;globalsecurity_prk;countrystudy_cambodia_niu;loc_cambodia',
                           'note_en': (PRK_START_EN + PRK_END_EN + T_A[0] + 'the decrees, the constitution of 1981 and the foreign records, contemporary.').strip(),
                           'note_zh': (PRK_START_ZH + PRK_END_ZH + T_A[1] + '诸令、1981年宪法与外国记录，同时代。').strip()}],
                   phases=PRK_PH, ratings={}, source='enwiki;globalsecurity_prk', reason_en='S3-G02-B11 (S145): S128 C143 added under R5 (a)')

# ------------------------------------------------------------------ 2. names
NAMES = [(PRK, 'official', 'People\'s Republic of Kampuchea', '柬埔寨人民共和国', '1979', '1989', 'Official name until 30 April 1989', '至1989年4月30日之正式名称'),
         (PRK, 'official', 'State of Cambodia', '柬埔寨国', '1989', str(PRK_END), 'Official name from 30 April 1989 (constitutional amendment)', '1989年4月30日起之正式名称（修宪）'),
         (DRV, 'alternative', 'North Vietnam', '北越', '', '', 'Name in common use after the partition of 1954', '1954年分治后之通称'),
         (RVN, 'alternative', 'South Vietnam', '南越', '', '', 'Name in common use', '通称'),
         (SRV, 'alternative', 'Vietnam', '越南', '', '', 'Short form', '简称'),
         (LPR, 'alternative', 'Laos', '老挝', '', '', 'Short form', '简称'),
         (KHS, 'official', 'Kingdom of Cambodia (Royaume du Cambodge)', '柬埔寨王国', '1953', '1970', 'Official name', '正式名称'),
         (KHS, 'historiographic', 'Sangkum Reastr Niyum era', '人民社会同盟时期', '1955', '1970', 'Historiographic name after Sihanouk\'s movement', '史学之称，取西哈努克之运动名'),
         (KOC, 'alternative', 'Cambodia', '柬埔寨', '', '', 'Short form', '简称'),
         (DK, 'official', 'Kampuchea', '柬埔寨', '1975', '1976', 'Official name before the constitution of January 1976', '1976年1月宪法前之正式名称'),
         (DK, 'alternative', 'Khmer Rouge regime', '红色高棉政权', '', '', 'Name in common use', '通称'),
         (MMR, 'alternative', 'Burma', '缅甸', '', '', 'English name in use until 1989 and still common', '1989年前通用而至今常用之英文名'),
         (THA, 'alternative', 'Thailand', '泰国', '', '', 'Short form', '简称')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
# legacy duplicates in Myanmar's names: 1948–1962 and 1962–1974 "Union of Burma", and 1988–1989 "Union of Burma" — left (dated official names, correct).

for pid, kw in [(THA, dict(enwiki='Thailand', founder_en='Khana Ratsadon (Phraya Phahon, Pridi Banomyong)', founder_zh='民党（帕耶帕凤、比里·帕侬荣）')),
                (DRV, dict(enwiki='North Vietnam', founder_en='Hồ Chí Minh', founder_zh='胡志明')),
                (MMR, dict(enwiki='Myanmar', founder_en='Aung San; U Nu', founder_zh='昂山；吴努')),
                (LAK, dict(enwiki='Kingdom of Laos', founder_en='Sisavang Vong', founder_zh='西萨旺·冯')),
                (KHS, dict(enwiki='Kingdom of Cambodia (1953–1970)', founder_en='Norodom Sihanouk', founder_zh='诺罗敦·西哈努克')),
                (SOV, dict(enwiki='State of Vietnam', founder_en='Bảo Đại', founder_zh='保大')),
                (RVN, dict(enwiki='South Vietnam', founder_en='Ngô Đình Diệm', founder_zh='吴廷琰')),
                (KHR, dict(enwiki='Khmer Republic', founder_en='Lon Nol', founder_zh='朗诺')),
                (DK, dict(enwiki='Democratic Kampuchea', founder_en='Pol Pot', founder_zh='波尔布特')),
                (LPR, dict(enwiki='Laos', founder_en='Kaysone Phomvihane', founder_zh='凯山·丰威汉')),
                (SRV, dict(enwiki='Vietnam', founder_en='Lê Duẩn; Tôn Đức Thắng', founder_zh='黎笋；孙德胜')),
                (KOC, dict(enwiki='Cambodia', founder_en='Norodom Sihanouk', founder_zh='诺罗敦·西哈努克'))]:
    d.set_polity(pid, source=W, **kw)

# ------------------------------------------------------------------ 3. spans (notes restated; nominal years in the standard form, v1.44)
def SPAN(pid, s, e, src, en, zh, cert='certain'):
    d.set_span(pid, 1, start=s, end=e, certainty=cert, source=src, note_en=(en.strip() + ' ' + T_A[0] + CONT[0]), note_zh=(zh.strip() + T_A[1] + CONT[1]))
SPAN(THA, 1932, '', 'enwiki;britannica_thailand',
     'S3-G02-B11 (S145): the constitutional kingdom from the Siamese revolution of 24 June 1932, when the Khana Ratsadon ended the absolute monarchy of the Rattanakosin Kingdom (P00899; R1, a change of state form). One polity through the coups, juntas and constitutions since (§3.1 v1.9 applied to a monarchy: the throne and the state continue), the renaming of Siam as Thailand (1939, again from 1949) and the alliance with Japan (1941–1945). The wartime annexations of 1941–1943 (Lao and Cambodian provinces, four Malay states, two Shan states) were undone in 1945–1946 and are not counted (§7b D4 a).',
     'S3-G02-B11（S145）：自1932年6月24日暹罗革命，民党终结曲克里王国（P00899）之君主专制起之立宪王国（R1，国家形式变更）。历次政变、军政府与宪法、暹罗更名泰国（1939年，1949年再定）及与日本结盟（1941—1945年）仍为一政权（§3.1 v1.9用于君主国：王位与国家延续）。1941—1943年之战时兼并（老挝与柬埔寨诸省、马来四邦、掸邦二邦）于1945—1946年归还，不计入（§7b D4 a）。')
SPAN(MMR, 1948, '', 'enwiki;britannica_myanmar',
     'S3-G02-B11 (S145): the Union of Burma, independent from the United Kingdom on 4 January 1948 (Burma Independence Act 1947). One polity through the caretaker government (1958–1960), the coups of 1962, 1988 and 2021, the one-party constitution of 1974, the 2008 constitution and the renaming as Myanmar (1989) (§3.1 v1.9: a republic continues through coups and new constitutions while the state continues). Before 1948 British Burma and the Japanese occupation (administrations, W10).',
     'S3-G02-B11（S145）：缅甸联邦，1948年1月4日自英国独立（1947年缅甸独立法）。历看守政府（1958—1960年）、1962、1988与2021年政变、1974年一党制宪法、2008年宪法及更名缅甸（1989年）仍为一政权（§3.1 v1.9：国家延续时共和国历政变与新宪法而延续）。1948年前为英属缅甸与日本占领（管辖区，W10）。')
SPAN(DRV, 1945, 1976, 'enwiki;loc_vietnam',
     'S3-G02-B11 (S145): the Democratic Republic of Vietnam proclaimed by Hồ Chí Minh at Hanoi on 2 September 1945 after the August Revolution, holding the north and centre (I3). The war with France from December 1946, when the government withdrew to the Việt Bắc base areas, is not a gap (§3.3a: it held territory throughout); from the Geneva Agreements (1954) it governed the north of the 17th parallel. Its army administered the south from April 1975 while the Provisional Revolutionary Government was its nominal authority there (R5: the PRG fails T2, recorded; administration row W10); it ended on 2 July 1976 when the National Assembly reunified the country as the Socialist Republic of Vietnam (P01265; v1.14, a new constitution and state).',
     'S3-G02-B11（S145）：八月革命后胡志明于1945年9月2日在河内宣布之越南民主共和国，据有北部与中部（I3）。1946年12月起对法战争中政府退至越北根据地，不构成中断（§3.3a：始终据有领土）；日内瓦协定（1954年）起治理北纬17度线以北。1975年4月起其军队管辖南方，而临时革命政府为该地之名义当局（R5：临时革命政府不合T2，已记录；管辖区见W10）；1976年7月2日国会统一全国为越南社会主义共和国（P01265；v1.14，新宪法与新国家），本政权终。')
SPAN(LAK, 1953, 1975, 'enwiki;britannica_laos',
     'S3-G02-B11 (S145): the Kingdom of Laos, fully independent by the Franco-Lao Treaty of Amity and Association of 22 October 1953. Nominal start: 1949 (the General Convention of 19 July 1949 made it an associated state of the French Union, with France keeping defence and foreign relations, I2 T1). It ended with the abdication of Savang Vatthana and the proclamation of the Lao People\'s Democratic Republic on 2 December 1975 (P01258; R1).',
     'S3-G02-B11（S145）：老挝王国，依1953年10月22日法老友好与联系条约完全独立。名义起始：1949年（1949年7月19日之总协定使其成为法兰西联邦之联系邦，法国保留国防与外交，I2 T1）。1975年12月2日西萨旺·瓦达纳逊位、宣布成立老挝人民民主共和国（P01258；R1），本政权终。')
SPAN(KHS, 1953, 1970, 'enwiki;loc_cambodia',
     'S3-G02-B11 (S145): the Kingdom of Cambodia, fully independent from France on 9 November 1953 after Sihanouk\'s "royal crusade for independence". Nominal start: 1949 (the Franco-Khmer treaty of 8 November 1949 made it an associated state of the French Union, I2 T1). A restoration of the kingdom of 802–1863 (P00327) after the French protectorate, an interruption of 90 years (§3.3: a new polity). It ended when the National Assembly proclaimed the Khmer Republic on 9 October 1970 (P01226; R1), after the deposition of Sihanouk as chief of state (18 March 1970).',
     'S3-G02-B11（S145）：柬埔寨王国，经西哈努克之“争取独立的王家十字军”于1953年11月9日自法国完全独立。名义起始：1949年（1949年11月8日法柬条约使其成为法兰西联邦之联系邦，I2 T1）。法国保护国后802—1863年王国（P00327）之复国，中断90年（§3.3：为新政权）。1970年3月18日西哈努克被废黜国家元首之后，国民议会于1970年10月9日宣布高棉共和国（P01226；R1），本政权终。')
SPAN(SOV, 1954, 1955, 'enwiki',
     'S3-G02-B11 (S145): the State of Vietnam of Bảo Đại, fully independent by the Matignon treaties of 4 June 1954; the Geneva Agreements (July 1954) left it the territory south of the 17th parallel. Nominal start: 1949 (the Élysée Accords of 8 March 1949 made it an associated state of the French Union, I2 T1). It ended when Ngô Đình Diệm deposed Bảo Đại by the referendum of 23 October 1955 and proclaimed the Republic of Vietnam (26 October 1955; P01147; R1).',
     'S3-G02-B11（S145）：保大之越南国，依1954年6月4日马提尼翁条约完全独立；日内瓦协定（1954年7月）予其北纬17度线以南之领土。名义起始：1949年（1949年3月8日爱丽舍协定使其成为法兰西联邦之联系邦，I2 T1）。吴廷琰以1955年10月23日之公民投票废黜保大并宣布越南共和国（1955年10月26日；P01147；R1），本政权终。', cert='probable')
SPAN(RVN, 1955, 1975, 'enwiki;systemicpeace_svn',
     'S3-G02-B11 (S145): the Republic of Vietnam proclaimed by Ngô Đình Diệm on 26 October 1955. One polity through the coup of November 1963, the juntas of 1963–1967 and the constitution of 1967 (§3.1 v1.9). It ended with the surrender of Dương Văn Minh at Saigon on 30 April 1975; the south was then administered by the North Vietnamese army under the nominal authority of the Provisional Revolutionary Government (R5, recorded).',
     'S3-G02-B11（S145）：吴廷琰于1955年10月26日宣布之越南共和国。历1963年11月政变、1963—1967年军政府与1967年宪法仍为一政权（§3.1 v1.9）。1975年4月30日杨文明于西贡投降，本政权终；此后南方在临时革命政府之名义下由北越军队管辖（R5，已记录）。')
SPAN(KHR, 1970, 1975, 'enwiki;history_khmer_rep',
     'S3-G02-B11 (S145): the Khmer Republic proclaimed by the National Assembly on 9 October 1970 under Lon Nol\'s government (R1, a change of state form). It ended with the fall of Phnom Penh to the Khmer Rouge on 17 April 1975.',
     'S3-G02-B11（S145）：1970年10月9日国民议会于朗诺政府下宣布之高棉共和国（R1，国家形式变更）。1975年4月17日金边为红色高棉攻陷，本政权终。')
if A1:
    DK_END_EN = ('It ended with the fall of Phnom Penh to the Vietnamese army on 7 January 1979 (S145 D1 a): the Khmer Rouge then held only scattered base areas on and across the Thai border (from 1990 Anlong Veng), dependent on Thai sanctuary and Chinese supply, without a defined administered territory or capital (§3.3a not met). Nominal end: 1982 (the government of Democratic Kampuchea kept the UN seat alone until it joined the Coalition Government of Democratic Kampuchea in June 1982; recorded with the Khmer Rouge zones). ')
    DK_END_ZH = ('1979年1月7日金边为越南军队攻陷，本政权终（S145 D1 a）：此后红色高棉仅据泰国边境内外之零星根据地（1990年起安隆汶），依赖泰国庇护与中国补给，无确定之受治领土与首都（不合§3.3a）。名义终止：1982年（民主柬埔寨政府单独保有联合国席位，至1982年6月加入民主柬埔寨联合政府；与红色高棉控制区一并记录）。')
else:
    DK_END_EN = ('Kept alive after the fall of Phnom Penh (7 January 1979) while the Khmer Rouge held base areas along the Thai border with their government, army and the UN seat (S145 D1 b, §3.3a: losing the capital while holding territory is not a gap), until the government was merged into the Coalition Government of Democratic Kampuchea with Sihanouk and Son Sann (22 June 1982). ')
    DK_END_ZH = ('1979年1月7日金边陷落后，红色高棉以其政府、军队与联合国席位据有泰国边境之根据地，本政权延续（S145 D1 b，§3.3a：失其首都而仍据有领土不构成中断），至1982年6月22日与西哈努克、宋双组成民主柬埔寨联合政府止。')
SPAN(DK, 1975, DK_END, 'enwiki;loc_cambodia;countrystudy_cambodia_niu',
     'S3-G02-B11 (S145): the state of the Communist Party of Kampuchea from the fall of Phnom Penh (17 April 1975), named Kampuchea and from the constitution of 5 January 1976 Democratic Kampuchea (R1 v1.14: a new communist state). ' + DK_END_EN,
     'S3-G02-B11（S145）：自金边陷落（1975年4月17日）起之柬埔寨共产党国家，称柬埔寨，1976年1月5日宪法起称民主柬埔寨（R1 v1.14：新共产主义国家）。' + DK_END_ZH)
SPAN(LPR, 1975, '', 'enwiki;britannica_laos',
     'S3-G02-B11 (S145): the Lao People\'s Democratic Republic proclaimed on 2 December 1975 by the National Congress of People\'s Representatives under the Lao People\'s Revolutionary Party, after the abdication of King Savang Vatthana (R1 v1.14: a new communist state).',
     'S3-G02-B11（S145）：老挝人民革命党领导下之全国人民代表大会于国王西萨旺·瓦达纳逊位后，1975年12月2日宣布之老挝人民民主共和国（R1 v1.14：新共产主义国家）。')
SPAN(SRV, 1976, '', 'enwiki;loc_vietnam',
     'S3-G02-B11 (S145): the Socialist Republic of Vietnam, proclaimed on 2 July 1976 by the National Assembly elected in both halves of the country, uniting the Democratic Republic of Vietnam (P01111) and the south (v1.14: a new state and constitution). One polity through Đổi Mới (1986) and the constitutions of 1980, 1992 and 2013.',
     'S3-G02-B11（S145）：越南社会主义共和国，1976年7月2日由南北两方选出之国会宣布，统一越南民主共和国（P01111）与南方（v1.14：新国家与新宪法）。历革新（1986年）与1980、1992、2013年宪法仍为一政权。')
SPAN(KOC, 1993, '', 'enwiki;loc_cambodia',
     'S3-G02-B11 (S145): the Kingdom of Cambodia of the constitution of 24 September 1993, which restored the monarchy with Norodom Sihanouk as king after the UN-run elections of May 1993 (R1, a change of state form from the State of Cambodia, P01646+). One polity through the clashes of July 1997 and the dominance of the Cambodian People\'s Party.'.replace(' P01646+', ' ' + PRK),
     'S3-G02-B11（S145）：1993年9月24日宪法之柬埔寨王国，联合国主持之1993年5月选举后恢复君主制，以诺罗敦·西哈努克为国王（R1，自柬埔寨国' + PRK + '之国家形式变更）。历1997年7月冲突与柬埔寨人民党之主导仍为一政权。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
PH[PRK] = [x['phase_id'] for x in sorted(d.phases(PRK), key=lambda p: int(p['start']))]
SM = 'Short phase: a mandatory boundary (a change of government type). '
SMZ = '短阶段：强制分界（政体变更）。'
rp(THA, [P(1932, 1947, 'From the revolution of 1932 to the coup of 1947', '自1932年革命至1947年政变',
           'From the Siamese revolution (24 June 1932): the People\'s Party governments of Phahon and Phibun, the renaming as Thailand (1939), the Franco-Thai War (1940–1941), the alliance with Japan and the Free Thai movement, Pridi\'s post-war governments, until the coup of November 1947.',
           '自暹罗革命（1932年6月24日）起：民党之帕凤与銮披汶政府，更名泰国（1939年），法泰战争（1940—1941年），与日本结盟及自由泰运动，比里之战后政府，至1947年11月政变止。'),
         P(1947, 1958, 'Phibun\'s second premiership', '銮披汶第二次执政',
           'From the coup of 8 November 1947: Phibun\'s return (1948), the coup group of Phin, Phao and Sarit, alliance with the United States and SEATO (1954), until Sarit\'s coup of October 1958.',
           '自1947年11月8日政变起：銮披汶复出（1948年），屏、炮与沙立之政变集团，与美国结盟及东南亚条约组织（1954年），至1958年10月沙立政变止。'),
         P(1958, 1973, 'Sarit and Thanom', '沙立与他侬',
           'From Sarit\'s coup of 20 October 1958: military rule under the interim constitution of 1959, the development plans, the alliance with the United States in the Vietnam War, Thanom\'s governments and the constitution of 1968, until the popular uprising of 14 October 1973.',
           '自1958年10月20日沙立政变起：1959年临时宪法下之军人统治，发展计划，越战中与美国之同盟，他侬政府与1968年宪法，至1973年10月14日民众起义止。'),
         P(1973, 1976, 'Democratic interlude of 1973–1976', '1973—1976年民主时期',
           SM + 'From the uprising of 14 October 1973: the constitution of 1974, the elected governments of Seni and Kukrit Pramoj and the withdrawal of US forces, until the massacre at Thammasat University and the coup of 6 October 1976.',
           SMZ + '自1973年10月14日起义起：1974年宪法，社尼与克立·巴莫之民选政府与美军撤离，至1976年10月6日法政大学屠杀与政变止。'),
         P(1976, 1979, 'National Administrative Reform Council', '国家行政改革委员会',
           SM + 'From the coup of 6 October 1976: Thanin\'s government under the junta, the coup of October 1977 and Kriangsak\'s government, the amnesty and the constitution of 1978, until the election of April 1979.',
           SMZ + '自1976年10月6日政变起：军政府下之他宁政府，1977年10月政变与江萨政府，大赦与1978年宪法，至1979年4月选举止。'),
         P(1979, 1991, 'Prem and Chatichai', '炳与差猜',
           'From the election of April 1979: the governments of Kriangsak, Prem (1980–1988) and Chatichai under the constitution of 1978, the end of the communist insurgency (1980–1983) and the export boom, until the coup of February 1991.',
           '自1979年4月选举起：1978年宪法下江萨、炳（1980—1988年）与差猜之政府，共产党叛乱之终结（1980—1983年）与出口繁荣，至1991年2月政变止。'),
         P(1991, 1992, 'National Peace Keeping Council', '国家维持和平委员会',
           SM + 'From the coup of 23 February 1991: Anand\'s appointed government, the constitution of 1991 and Suchinda\'s premiership, until Black May and the king\'s intervention (May 1992).',
           SMZ + '自1991年2月23日政变起：安南之任命政府，1991年宪法与素金达之出任总理，至“黑色五月”与国王干预（1992年5月）止。'),
         P(1992, 2006, 'From Black May to the coup of 2006', '自“黑色五月”至2006年政变',
           'From the restoration of elected government (1992): the governments of Chuan, Banharn and Chavalit, the Asian financial crisis (1997) and the "people\'s constitution" of 1997, Thaksin\'s governments (2001–2006), until the coup of September 2006.',
           '自恢复民选政府（1992年）起：川、班汉与差瓦立之政府，亚洲金融危机（1997年）与1997年“人民宪法”，他信政府（2001—2006年），至2006年9月政变止。'),
         P(2006, 2008, 'Council for National Security', '国家安全理事会',
           SM + 'From the coup of 19 September 2006: Surayud\'s appointed government and the constitution of 2007, until the elected government of January 2008.',
           SMZ + '自2006年9月19日政变起：素拉育之任命政府与2007年宪法，至2008年1月民选政府止。'),
         P(2008, 2014, 'From 2008 to the coup of 2014', '自2008年至2014年政变',
           'Short phase: a mandatory boundary (a change of government type). From the elected government of January 2008: the street conflict of the yellow and red shirts, the governments of Samak, Somchai, Abhisit (2008–2011) and Yingluck, the floods of 2011, until the coup of May 2014.',
           '短阶段：强制分界（政体变更）。自2008年1月民选政府起：黄衫军与红衫军之街头冲突，沙马、颂猜、阿披实（2008—2011年）与英拉之政府，2011年洪灾，至2014年5月政变止。'),
         P(2014, 2019, 'National Council for Peace and Order', '全国维持和平秩序委员会',
           SM + 'From the coup of 22 May 2014: Prayut\'s junta and government, the death of Bhumibol and accession of Vajiralongkorn (2016), the constitution of 2017, until the election of March 2019 and the end of the junta (July 2019).',
           SMZ + '自2014年5月22日政变起：巴育之军政府与政府，普密蓬去世与哇集拉隆功即位（2016年），2017年宪法，至2019年3月选举与军政府结束（2019年7月）止。'),
         P(2019, '', 'Since the election of 2019', '2019年选举以来',
           'Short phase: a mandatory boundary (a change of government type). From the election of March 2019 and the end of the junta: Prayut\'s elected government under the constitution of 2017 with the appointed senate, the protests of 2020, the governments of Srettha, Paetongtarn and Anutin, and the border conflict with Cambodia (2025).',
           '短阶段：强制分界（政体变更）。自2019年3月选举与军政府结束起：2017年宪法与任命参议院下巴育之民选政府，2020年抗议，赛塔、佩通坦与阿努廷之政府，以及与柬埔寨之边境冲突（2025年）。')],
   src='enwiki;britannica_thailand')
MMR_PH = [P(1948, 1962, 'Parliamentary era', '议会制时期',
            'From independence (4 January 1948): the AFPFL governments of U Nu, the Karen and communist insurgencies and the Kuomintang in the Shan States, the split of the AFPFL and Ne Win\'s caretaker government (1958–1960), until the coup of 2 March 1962.',
            '自独立（1948年1月4日）起：吴努之反法西斯人民自由同盟政府，克伦与共产党叛乱及掸邦之国民党残军，同盟分裂与奈温之看守政府（1958—1960年），至1962年3月2日政变止。'),
          P(1962, 1974, 'Revolutionary Council', '革命委员会',
            'From the coup of 2 March 1962: Ne Win\'s Revolutionary Council, the Burmese Way to Socialism and the nationalisation of trade, the Burma Socialist Programme Party, until the constitution of 1974.',
            '自1962年3月2日政变起：奈温之革命委员会，缅甸式社会主义道路与贸易国有化，缅甸社会主义纲领党，至1974年宪法止。'),
          P(1974, 1988, 'Socialist Republic of the Union of Burma', '缅甸联邦社会主义共和国',
            'From the one-party constitution of 3 January 1974: the BSPP state under Ne Win and San Yu, isolation and economic decline, the demonetisations of 1985–1987 and least-developed-country status (1987), until the 8888 Uprising and the coup of September 1988.',
            '自1974年1月3日一党制宪法起：奈温与山友之社会主义纲领党国家，孤立与经济衰退，1985—1987年废钞与最不发达国家地位（1987年），至“8888起义”与1988年9月政变止。'),
          P(1988, 2011, 'SLORC and SPDC', '恢复法律和秩序委员会与和平与发展委员会',
            'From the coup of 18 September 1988: the State Law and Order Restoration Council, the annulled election of 1990, the ceasefires with the ethnic armies, the State Peace and Development Council (1997), the move to Naypyidaw (2005–2006), the Saffron Revolution (2007), Cyclone Nargis and the constitution of 2008, until the transfer of power (March 2011).',
            '自1988年9月18日政变起：国家恢复法律和秩序委员会，被废之1990年选举，与民族武装之停火，国家和平与发展委员会（1997年），迁都内比都（2005—2006年），番红花革命（2007年），纳尔吉斯风暴与2008年宪法，至权力移交（2011年3月）止。'),
          P(2011, 2021, 'Political reforms and the NLD government', '政治改革与全国民主联盟政府',
            'From the government of Thein Sein (30 March 2011): political and economic reforms, the election of 2015 and the NLD government with Aung San Suu Kyi as state counsellor (2016), the Rohingya crisis (2016–2017), until the coup of 1 February 2021.',
            '自登盛政府（2011年3月30日）起：政治与经济改革，2015年选举与以昂山素季为国务资政之全国民主联盟政府（2016年），罗兴亚危机（2016—2017年），至2021年2月1日政变止。')]
if A3:
    MMR_PH += [P(2021, 2026, 'State Administration Council and civil war', '国家管理委员会与内战',
                 SM + 'From the coup of 1 February 2021: the State Administration Council of Min Aung Hlaing, the mass protests and the civil war with the People\'s Defence Forces and the ethnic armies, the offensive of 2023, the earthquake of March 2025 and the election of December 2025 – January 2026, until the government of April 2026.',
                 SMZ + '自2021年2月1日政变起：敏昂莱之国家管理委员会，大规模抗议与同人民防卫军及民族武装之内战，2023年攻势，2025年3月地震与2025年12月—2026年1月选举，至2026年4月政府止。'),
               P(2026, '', 'Presidency of Min Aung Hlaing', '敏昂莱总统任期',
                 SM + 'From the presidency of Min Aung Hlaing under the 2008 constitution (10 April 2026), elected by the new parliament after he gave up the post of commander-in-chief, with a USDP-led government amid the continuing civil war (S145 D3 a).',
                 SMZ + '自2008年宪法下敏昂莱出任总统（2026年4月10日）起，其卸任总司令后由新议会选出，联邦巩固与发展党主导之政府，内战仍在持续（S145 D3 a）。')]
else:
    MMR_PH += [P(2021, '', 'Military rule and civil war since 2021', '2021年以来之军人统治与内战',
                 SM + 'From the coup of 1 February 2021: the State Administration Council of Min Aung Hlaing, the civil war with the People\'s Defence Forces and the ethnic armies, the earthquake of March 2025, the election of December 2025 – January 2026 and Min Aung Hlaing\'s presidency from April 2026, the army\'s rule continuing in a civilian form (S145 D3 b).',
                 SMZ + '自2021年2月1日政变起：敏昂莱之国家管理委员会，同人民防卫军及民族武装之内战，2025年3月地震，2025年12月—2026年1月选举与2026年4月起敏昂莱之总统任期，军队之统治以文官形式延续（S145 D3 b）。')]
rp(MMR, MMR_PH)
rp(DRV, [P(1945, 1954, 'August Revolution and the war against France', '八月革命与抗法战争',
           'From the August Revolution and the proclamation of 2 September 1945: the coalition government, the war with France from December 1946 and the Việt Bắc base areas, Chinese and Soviet recognition (1950), land reform, until Điện Biên Phủ and the Geneva Agreements (July 1954).',
           '自八月革命与1945年9月2日宣布独立起：联合政府，1946年12月起之抗法战争与越北根据地，中苏承认（1950年），土地改革，至奠边府与日内瓦协定（1954年7月）止。'),
         P(1954, 1965, 'Building socialism in the North', '北方之社会主义建设',
           'From the Geneva Agreements (1954): the government\'s return to Hanoi, the land reform and its rectification, collectivisation and the first five-year plan (1961–1965), support for the insurgency in the south, until the American bombing campaign of March 1965.',
           '自日内瓦协定（1954年）起：政府返回河内，土地改革及其纠偏，合作化与第一个五年计划（1961—1965年），支持南方之武装斗争，至1965年3月美国轰炸行动止。'),
         P(1965, 1976, 'American war and reunification', '抗美战争与统一',
           'From Operation Rolling Thunder (March 1965): the air war against the North, the Tết Offensive (1968), the death of Hồ Chí Minh (1969), the Paris Peace Accords (1973), the fall of Saigon (April 1975), until reunification (July 1976).',
           '自滚雷行动（1965年3月）起：对北方之空战，戊申春节攻势（1968年），胡志明逝世（1969年），巴黎和平协定（1973年），西贡陷落（1975年4月），至统一（1976年7月）止。')],
   src='enwiki;loc_vietnam')
rp(LAK, [P(1953, 1962, 'Independence and the first coalitions', '独立与首次联合政府',
           'From full independence (22 October 1953): the Geneva Agreements (1954) and the Pathet Lao regroupment provinces, Souvanna Phouma\'s coalition of 1957, the coups of 1959–1960 and Kong Le\'s neutralists, the Battle of Vientiane and the civil war, until the Geneva agreement on the neutrality of Laos (July 1962).',
           '自完全独立（1953年10月22日）起：日内瓦协定（1954年）与巴特寮集结省份，梭发那·富马之1957年联合政府，1959—1960年诸政变与贡勒之中立派，万象之战与内战，至关于老挝中立之日内瓦协定（1962年7月）止。'),
         P(1962, 1975, 'Second coalition and the Indochina war', '第二次联合政府与印度支那战争',
           'From the Geneva agreement on neutrality (23 July 1962): Souvanna Phouma\'s tripartite government, its breakdown (1963), the war of the Pathet Lao and North Vietnam against the royal army and the CIA-backed Hmong forces, the American bombing, the Vientiane agreement (1973), until the abdication (December 1975).',
           '自关于中立之日内瓦协定（1962年7月23日）起：梭发那·富马之三方政府及其破裂（1963年），巴特寮与北越对王国军队及中情局支持之苗族武装之战，美国轰炸，万象协定（1973年），至逊位（1975年12月）止。')])
rp(KHS, [P(1953, 1970, 'Independence and the Sangkum', '独立与人民社会同盟',
           'From full independence (9 November 1953): the Geneva Agreements (1954), Sihanouk\'s abdication (1955) and the Sangkum governments, neutrality, Sihanouk as chief of state from 1960, the rejection of American aid (1963), the break with the United States (1965), Vietnamese communist sanctuaries and the Khmer Rouge insurgency, until the deposition of Sihanouk (March 1970) and the republic (October 1970).',
           '自完全独立（1953年11月9日）起：日内瓦协定（1954年），西哈努克逊位（1955年）与人民社会同盟政府，中立，1960年起西哈努克任国家元首，拒绝美援（1963年），与美国断交（1965年），越共庇护所与红色高棉叛乱，至西哈努克被废（1970年3月）与共和国成立（1970年10月）止。')], src='enwiki;loc_cambodia')
rp(SOV, [P(1954, 1955, 'Independent State of Vietnam', '独立之越南国',
           'Short phase: the whole polity (§1a Ph5). From the Matignon treaties (4 June 1954) and Ngô Đình Diệm\'s premiership (June 1954): the Geneva partition, the exodus of about 800,000 from the North, the defeat of the Bình Xuyên and the sects (1955), until the referendum of October 1955.',
           '短阶段：全政权（§1a Ph5）。自马提尼翁条约（1954年6月4日）与吴廷琰出任总理（1954年6月）起：日内瓦分治，约80万人自北方南迁，击败平川派与诸教派（1955年），至1955年10月公民投票止。')])
rp(RVN, [P(1955, 1963, 'First Republic', '第一共和国',
           'Short phase: a mandatory boundary (a change of government type). From the proclamation of the republic (26 October 1955): Ngô Đình Diệm\'s presidency under the constitution of 1956, the Cần Lao party and his family\'s power, the strategic hamlets, the Viet Cong insurgency and the Buddhist crisis (1963), until the coup of 1 November 1963.',
           '短阶段：强制分界（政体变更）。自宣布共和国（1955年10月26日）起：1956年宪法下吴廷琰之总统任期，勤劳党与其家族之权势，战略村，越共叛乱与佛教危机（1963年），至1963年11月1日政变止。'),
         P(1963, 1967, 'Military juntas', '军政府时期',
           SM + 'From the coup of 1 November 1963: the Military Revolutionary Council, the coups of 1964–1965, the National Leadership Committee of Thiệu and Kỳ, the arrival of American combat troops (1965), until the constitution of 1967 and Thiệu\'s election.',
           SMZ + '自1963年11月1日政变起：军人革命委员会，1964—1965年诸政变，阮文绍与阮高祺之国家领导委员会，美军战斗部队到来（1965年），至1967年宪法与阮文绍当选止。'),
         P(1967, 1975, 'Second Republic', '第二共和国',
           'Short phase: a mandatory boundary (a change of government type). From the constitution of 1967 and Thiệu\'s presidency (October 1967): the Tết Offensive (1968), land reform ("land to the tiller", 1970), Vietnamisation and the Paris Peace Accords (1973), until the fall of Saigon (30 April 1975).',
           '短阶段：强制分界（政体变更）。自1967年宪法与阮文绍出任总统（1967年10月）起：戊申春节攻势（1968年），土地改革（“耕者有其田”，1970年），越南化与巴黎和平协定（1973年），至西贡陷落（1975年4月30日）止。')])
rp(KHR, [P(1970, 1972, 'Government of national salvation', '救国政府',
           SM + 'From the proclamation of the republic (9 October 1970), under Lon Nol\'s military government: the civil war with the Khmer Rouge and the North Vietnamese, the American and South Vietnamese incursions, Sirik Matak\'s acting premiership, until the constitution of 1972.',
           SMZ + '自宣布共和国（1970年10月9日）起，朗诺之军政府下：与红色高棉及北越之内战，美军与南越军之入侵，施里玛达代理总理，至1972年宪法止。'),
         P(1972, 1975, 'Presidency of Lon Nol', '朗诺总统任期',
           SM + 'From the constitution of April 1972 and Lon Nol\'s election as president (June 1972): the American bombing of 1973, the Khmer Rouge siege of Phnom Penh, until its fall (17 April 1975).',
           SMZ + '自1972年4月宪法与朗诺当选总统（1972年6月）起：1973年美国轰炸，红色高棉围困金边，至金边陷落（1975年4月17日）止。')])
DK_PH = [P(1975, 1979, 'Democratic Kampuchea', '民主柬埔寨',
           ('' if A1 else 'Short phase: a rare short phase (§1a Ph5 v1.37): the regime in power at Phnom Penh. ') + 'From the fall of Phnom Penh (17 April 1975): the evacuation of the cities, the abolition of money, markets, religion and schools, forced labour in cooperatives, the purges and the genocide of about 1.5–2 million people, border war with Vietnam, until the fall of Phnom Penh to the Vietnamese army (7 January 1979).',
           ('' if A1 else '短阶段：罕见短阶段（§1a Ph5 v1.37）：据有金边之政权。') + '自金边陷落（1975年4月17日）起：疏散城市，废除货币、市场、宗教与学校，合作社强迫劳动，清洗与约150万至200万人之种族灭绝，与越南之边境战争，至金边为越南军队攻陷（1979年1月7日）止。')]
if not A1:
    DK_PH.append(P(1979, 1982, 'Border base areas', '边境根据地',
                   'Short phase: a rare short phase (§1a Ph5 v1.37): the polity without its capital, continuing in its border zones (§3.3a). From the fall of Phnom Penh (7 January 1979): the government, army and refugee camps on the Thai border, the UN seat kept (1979), Pol Pot replaced as prime minister by Khieu Samphan (December 1979) and the party\'s formal dissolution (1981), until the CGDK (June 1982) (S145 D1 b).',
                   '短阶段：罕见短阶段（§1a Ph5 v1.37）：政权失其首都而以边境地区延续（§3.3a）。自金边陷落（1979年1月7日）起：泰国边境之政府、军队与难民营，保住联合国席位（1979年），乔森潘代波尔布特为总理（1979年12月）与党形式上解散（1981年），至民主柬埔寨联合政府（1982年6月）止（S145 D1 b）。'))
rp(DK, DK_PH, src='enwiki;loc_cambodia')
rp(LPR, [P(1975, 1986, 'Revolutionary socialist state', '革命社会主义国家',
           'From the proclamation of the republic (2 December 1975): one-party rule of the LPRP under Kaysone, re-education camps and the flight of about a tenth of the population, collectivisation (1978–1979), dependence on Vietnam and the Soviet bloc, until the New Economic Mechanism (November 1986).',
           '自宣布共和国（1975年12月2日）起：凯山领导下老挝人民革命党之一党统治，再教育营与约十分之一人口之出逃，合作化（1978—1979年），依赖越南与苏联集团，至新经济机制（1986年11月）止。'),
         P(1986, '', 'New Economic Mechanism and after', '新经济机制以来',
           'From the New Economic Mechanism (1986): market reforms, the constitution of 1991, membership of ASEAN (1997), hydropower and mining, the Laos–China railway (2021) and the debt crisis.',
           '自新经济机制（1986年）起：市场改革，1991年宪法，加入东盟（1997年），水电与采矿，中老铁路（2021年）与债务危机。')])
rp(SRV, [P(1976, 1986, 'Post-war socialist Vietnam', '战后社会主义越南',
           'From reunification (2 July 1976): the socialist transformation of the south and re-education camps, the boat people, the war in Cambodia (from December 1978) and the Chinese invasion (1979), the constitution of 1980, the economic crisis and hyperinflation, until Đổi Mới (December 1986).',
           '自统一（1976年7月2日）起：南方之社会主义改造与再教育营，船民，柬埔寨战争（1978年12月起）与中国之进攻（1979年），1980年宪法，经济危机与恶性通胀，至革新（1986年12月）止。'),
         P(1986, '', 'Đổi Mới', '革新开放',
           'From the Sixth Party Congress and Đổi Mới (December 1986): the market economy under party rule, the withdrawal from Cambodia (1989), normalisation with China (1991) and the United States (1995), ASEAN (1995) and the WTO (2007), export-led manufacturing and the constitution of 2013.',
           '自第六次党代会与革新（1986年12月）起：党领导下之市场经济，自柬埔寨撤军（1989年），与中国（1991年）及美国（1995年）关系正常化，东盟（1995年）与世贸组织（2007年），出口导向之制造业与2013年宪法。')], src='enwiki;loc_vietnam')
rp(KOC, [P(1993, 1997, 'First coalition government', '第一届联合政府',
           'Short phase: a rare short phase (§1a Ph5 v1.37): the dual premiership and the war with the Khmer Rouge. From the constitution of 24 September 1993: Sihanouk restored as king, the co-premiership of Ranariddh (FUNCINPEC) and Hun Sen (CPP), war with the Khmer Rouge and their defections (1996), until the clashes of July 1997.',
           '短阶段：罕见短阶段（§1a Ph5 v1.37）：双首相制与对红色高棉之战。自1993年9月24日宪法起：西哈努克复位为国王，拉那烈（奉辛比克党）与洪森（人民党）共任首相，与红色高棉之战及其倒戈（1996年），至1997年7月冲突止。'),
         P(1997, 2017, 'Hun Sen and the CPP ascendancy', '洪森与人民党主导时期',
           'From the clashes of July 1997: the end of the Khmer Rouge (1998–1999), membership of ASEAN (1999), Hun Sen\'s governments, Sihamoni\'s accession (2004), the Khmer Rouge Tribunal and the garment boom, until the dissolution of the opposition CNRP (November 2017).',
           '自1997年7月冲突起：红色高棉之终结（1998—1999年），加入东盟（1999年），洪森政府，西哈莫尼即位（2004年），红色高棉审判庭与制衣业繁荣，至反对党救国党被解散（2017年11月）止。'),
         P(2017, '', 'Since the dissolution of the CNRP', '救国党解散以来',
           'From the dissolution of the Cambodia National Rescue Party (16 November 2017): the CPP\'s sweep of every seat in 2018, the succession of Hun Manet as prime minister (2023), Chinese investment, and the border conflict with Thailand (2025).',
           '自柬埔寨救国党被解散（2017年11月16日）起：人民党于2018年囊括全部议席，洪马内继任首相（2023年），中国投资，以及与泰国之边境冲突（2025年）。')], src='enwiki;loc_cambodia')
B11 = [THA, MMR, DRV, LAK, KHS, SOV, RVN, KHR, DK, LPR, SRV, KOC, PRK]

# ------------------------------------------------------------------ 5. RULERS (enwiki lists, checked row by row; zhwiki langlinks for the Chinese names)
import re as _re
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in B11}
_MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
                                     'October', 'November', 'December'], 1)}
def cn(s):
    """'12 June 1956' -> '1956年6月12日'; 'June 1956' -> '1956年6月'; '1956' -> '1956年'; 'from …' handled by the caller."""
    s = s.strip()
    m = _re.fullmatch(r'(c\. )?(\d{1,2}) ([A-Z][a-z]+) (\d{4})', s)
    if m:
        return ('约' if m.group(1) else '') + f'{m.group(4)}年{_MON[m.group(3)]}月{int(m.group(2))}日'
    m = _re.fullmatch(r'([A-Z][a-z]+) (\d{4})', s)
    if m:
        return f'{m.group(2)}年{_MON[m.group(1)]}月'
    m = _re.fullmatch(r'\d{4}', s)
    if m:
        return f'{s}年'
    raise ValueError(s)
def dates(a, b):
    if b == '':
        return f'from {a}', f'{cn(a)}起'
    return f'{a} – {b}', f'{cn(a)}—{cn(b)}'
USED = set()
def _row(pid, rid, en, zh, s, e, title, role, a, b, lst, x_en='', x_zh='', acting=False, alt_en='', alt_zh='', cert='certain', src=W):
    de, dz = dates(a, b)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             is_acting='true' if acting else 'false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}: ' + ('acting, ' if acting else '') + de + (f'; {x_en}' if x_en else ''),
             note_zh=f'{lst[1]}：' + ('代理，' if acting else '') + dz + (f'；{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
        assert r['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f)
        USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def X_(rid, why_en):
    d.delete_ruler(rid, reason=why_en, source=W); USED.add(rid)
CL = ('clipped to the span', '截至时段')
PM, PMS, KING, PRES, PRES_G, COS = ('title.prime_minister', 'title.prime_minister_shouxiang', 'title.king', 'title.president',
                                      'title.president_guojiazhuxi', 'title.chief_of_state')
HOG, HOS, MON, PL, EFF = 'head_of_government', 'head_of_state', 'monarch', 'party_leader', 'effective_ruler'
ACT1 = 'acting or interim for under a month (A.3)'
# --- Thailand (enwiki "List of prime ministers of Thailand"; "List of monarchs of Thailand")
TK = ('enwiki "List of monarchs of Thailand"', '英文维基“泰国君主列表”')
TL = ('enwiki "List of prime ministers of Thailand"', '英文维基“泰国总理列表”')
T = lambda *a, **k: _row(THA, *a, **k)
T('R020393', 'Prajadhipok', '巴差提朴', 1932, 1935, KING, MON, '24 June 1932', '2 March 1935', TK, 'king from 1925; constitutional monarch from the revolution, abdicated', '1925年起为国王；革命起为立宪君主，逊位', alt_en='Rama VII', alt_zh='拉玛七世')
T('R020395', 'Ananda Mahidol', '阿南达·玛希敦', 1935, 1946, KING, MON, '2 March 1935', '9 June 1946', TK, 'a minor abroad under a regency council (Pridi regent 1941–1945)', '幼年居国外，由摄政委员会代理（1941—1945年比里摄政）', alt_en='Rama VIII', alt_zh='拉玛八世')
T('R020403', 'Bhumibol Adulyadej', '普密蓬·阿杜德', 1946, 2016, KING, MON, '9 June 1946', '13 October 2016', TK, '', '', alt_en='Rama IX', alt_zh='拉玛九世')
T('R020432', 'Vajiralongkorn', '玛哈·哇集拉隆功', 2016, '', KING, MON, '13 October 2016', '', TK, 'proclaimed on 1 December 2016', '2016年12月1日宣告即位', alt_en='Rama X', alt_zh='拉玛十世')
for rid, en, zh, s, e, a, b, xe, xz in [
        ('R020392', 'Manopakorn Nitithada', '马诺巴功·尼提他达', 1932, 1933, '28 June 1932', '20 June 1933', '', ''),
        ('R020394', 'Phahon Phonphayuhasena', '披耶·帕凤·蓬帕育哈色纳', 1933, 1938, '21 June 1933', '16 December 1938', '', ''),
        ('R020396', 'Plaek Phibunsongkhram', '銮披汶·颂堪', 1938, 1944, '16 December 1938', '1 August 1944', 'first premiership', '首次执政'),
        ('R020397', 'Khuang Aphaiwong', '宽·阿派翁', 1944, 1945, '1 August 1944', '31 August 1945', 'first term', '首任'),
        ('R020398', 'Thawi Bunyaket', '他威·汶耶吉', 1945, 1945, '31 August 1945', '17 September 1945', '', ''),
        ('R020399', 'Seni Pramoj', '社尼·巴莫', 1945, 1946, '17 September 1945', '31 January 1946', 'first term', '首任'),
        ('R020400', 'Khuang Aphaiwong', '宽·阿派翁', 1946, 1946, '31 January 1946', '24 March 1946', 'second term', '再任'),
        ('R020401', 'Pridi Banomyong', '比里·帕侬荣', 1946, 1946, '24 March 1946', '23 August 1946', '', ''),
        ('R020402', 'Thawan Thamrongnawasawat', '他旺·探隆那瓦沙瓦', 1946, 1947, '23 August 1946', '8 November 1947', 'overthrown by the coup; Phin Choonhavan headed the National Military Council for two days', '为政变所推翻；屏·春哈旺领导国家军事委员会两日'),
        ('R020404', 'Khuang Aphaiwong', '宽·阿派翁', 1947, 1948, '10 November 1947', '8 April 1948', 'third term, installed by the coup group', '三任，政变集团所立'),
        ('R020405', 'Plaek Phibunsongkhram', '銮披汶·颂堪', 1948, 1957, '8 April 1948', '16 September 1957', 'second premiership, overthrown by Sarit, who headed a revolutionary council for five days', '第二次执政，为沙立所推翻，沙立领导革命委员会五日'),
        ('R020406', 'Pote Sarasin', '波特·沙拉信', 1957, 1958, '21 September 1957', '1 January 1958', '', ''),
        ('R020407', 'Thanom Kittikachorn', '他侬·吉滴卡宗', 1958, 1958, '1 January 1958', '20 October 1958', 'first term', '首任'),
        ('R020408', 'Sarit Thanarat', '沙立·他那叻', 1959, 1963, '9 February 1959', '8 December 1963', 'died in office', '在任中卒'),
        ('R020409', 'Thanom Kittikachorn', '他侬·吉滴卡宗', 1963, 1973, '9 December 1963', '14 October 1973', 'chairman of the National Executive Council after his self-coup (17 November 1971 – 18 December 1972); fell in the uprising', '自我政变后任国家行政委员会主席（1971年11月17日—1972年12月18日）；于起义中下台'),
        ('R020410', 'Sanya Dharmasakti', '三亚·探玛萨', 1973, 1975, '14 October 1973', '15 February 1975', '', ''),
        ('R020411', 'Kukrit Pramoj', '克立·巴莫', 1975, 1976, '14 March 1975', '20 April 1976', '', ''),
        ('R020412', 'Seni Pramoj', '社尼·巴莫', 1976, 1976, '20 April 1976', '6 October 1976', 'third term, overthrown by the coup', '三任，为政变所推翻'),
        ('R020413', 'Thanin Kraivichien', '他宁·盖威千', 1976, 1977, '8 October 1976', '20 October 1977', 'appointed by the junta', '军政府所任命'),
        ('R020414', 'Kriangsak Chamanan', '江萨·差玛南', 1977, 1980, '11 November 1977', '3 March 1980', '', ''),
        ('R020415', 'Prem Tinsulanonda', '炳·廷素拉暖', 1980, 1988, '3 March 1980', '4 August 1988', '', ''),
        ('R020416', 'Chatichai Choonhavan', '差猜·春哈旺', 1988, 1991, '4 August 1988', '23 February 1991', 'overthrown by the coup', '为政变所推翻'),
        ('R020417', 'Anand Panyarachun', '阿南·班雅拉春', 1991, 1992, '2 March 1991', '7 April 1992', 'first term, appointed by the junta', '首任，军政府所任命'),
        ('R020418', 'Suchinda Kraprayoon', '素金达·甲巴允', 1992, 1992, '7 April 1992', '24 May 1992', 'resigned after Black May; Meechai Ruchuphan acted for 17 days', '“黑色五月”后辞职；米猜·立初攀代理17日'),
        ('R020420', 'Anand Panyarachun', '阿南·班雅拉春', 1992, 1992, '10 June 1992', '23 September 1992', 'second term', '再任'),
        ('R020421', 'Chuan Leekpai', '川·立派', 1992, 1995, '23 September 1992', '13 July 1995', 'first term', '首任'),
        ('R020422', 'Banharn Silpa-archa', '班汉·西巴阿差', 1995, 1996, '13 July 1995', '25 November 1996', '', ''),
        ('R020423', 'Chavalit Yongchaiyudh', '差瓦立·永猜裕', 1996, 1997, '25 November 1996', '9 November 1997', '', ''),
        ('R020424', 'Chuan Leekpai', '川·立派', 1997, 2001, '9 November 1997', '9 February 2001', 'second term', '再任'),
        ('R020425', 'Thaksin Shinawatra', '他信·西那瓦', 2001, 2006, '9 February 2001', '19 September 2006', 'overthrown by the coup', '为政变所推翻'),
        ('R020426', 'Surayud Chulanont', '素拉育·朱拉暖', 2006, 2008, '1 October 2006', '29 January 2008', 'appointed by the junta', '军政府所任命'),
        ('R020427', 'Samak Sundaravej', '沙马·顺达卫', 2008, 2008, '29 January 2008', '9 September 2008', 'removed by the Constitutional Court', '为宪法法院解职'),
        ('R020428', 'Somchai Wongsawat', '颂猜·翁沙瓦', 2008, 2008, '9 September 2008', '2 December 2008', 'acting until 18 September; removed by the Constitutional Court', '至9月18日为代理；为宪法法院解职'),
        ('R020429', 'Abhisit Vejjajiva', '阿披实·维乍集瓦', 2008, 2011, '17 December 2008', '5 August 2011', '', ''),
        ('R020430', 'Yingluck Shinawatra', '英拉·西那瓦', 2011, 2014, '5 August 2011', '7 May 2014', 'removed by the Constitutional Court', '为宪法法院解职'),
        ('R020431', 'Prayut Chan-o-cha', '巴育·占奥差', 2014, 2023, '22 May 2014', '22 August 2023', 'head of the NCPO from the coup, exercising the premier\'s powers, prime minister from 24 August 2014; suspended 24 August – 30 September 2022', '政变起为全国维持和平秩序委员会主席并行使总理职权，2014年8月24日起任总理；2022年8月24日—9月30日停职'),
        ('R020433', 'Srettha Thavisin', '赛塔·他威信', 2023, 2024, '22 August 2023', '14 August 2024', 'removed by the Constitutional Court', '为宪法法院解职'),
        ('R020434', 'Paetongtarn Shinawatra', '佩通坦·西那瓦', 2024, 2025, '16 August 2024', '29 August 2025', 'suspended from 1 July 2025 and removed by the Constitutional Court', '2025年7月1日起停职，后为宪法法院解职'),
        ('R020435', 'Anutin Charnvirakul', '阿努廷·参威拉恭', 2025, '', '7 September 2025', '', '', '')]:
    T(rid, en, zh, s, e, PM, HOG, a, b, TL, xe, xz)
T(None, 'Seni Pramoj', '社尼·巴莫', 1975, 1975, PM, HOG, '15 February 1975', '14 March 1975', TL, 'second term (27 days), missing from the legacy list', '再任（27日），旧数据缺')
T(None, 'Sarit Thanarat', '沙立·他那叻', 1958, 1959, 'title.chairman_of_the_revolutionary_council', HOG, '20 October 1958', '9 February 1959', TL, 'head of the Revolutionary Council after his coup, exercising the government\'s powers', '政变后为革命委员会主席，行使政府职权')
T(None, 'Chitchai Wannasathit', '奇猜·万那沙提', 2006, 2006, PM, HOG, '5 April 2006', '23 May 2006', TL, 'while Thaksin stood aside after the boycotted election', '他信于遭抵制之选举后暂退期间', acting=True)
T(None, 'Prawit Wongsuwon', '巴威·翁素万', 2022, 2022, PM, HOG, '24 August 2022', '30 September 2022', TL, 'while Prayut was suspended', '巴育停职期间', acting=True)
T(None, 'Phumtham Wechayachai', '普坦·威差耶猜', 2025, 2025, PM, HOG, '3 July 2025', '7 September 2025', TL, 'while Paetongtarn was suspended and after her removal (Suriya Juangroongruangkit acted for two days before him)', '佩通坦停职期间及其被解职后（此前素里亚·宗龙伦吉代理两日）', acting=True)
T(None, 'Sangad Chaloryu', '沙鄂·差罗如', 1976, 1977, 'title.chairman_of_the_narc', EFF, '6 October 1976', '11 November 1977', ('enwiki "Sangad Chaloryu"', '英文维基“沙鄂·差罗如”'), 'head of the junta that appointed Thanin and, as the Revolutionary Council, replaced him by Kriangsak (October 1977); A.3 junta chief', '任命他宁并以革命委员会之名以江萨代之（1977年10月）之军政府首脑；A.3军政府首脑', cert='probable')
T(None, 'Sunthorn Kongsompong', '顺通·空颂蓬', 1991, 1992, 'title.chairman_of_the_npkc', EFF, '23 February 1991', 'March 1992', ('enwiki "National Peace Keeping Council"', '英文维基“国家维持和平委员会”'), 'chairman of the junta until the election of March 1992; head of government for seven days until Anand; A.3 junta chief', '军政府主席至1992年3月选举；安南就任前任政府首脑七日；A.3军政府首脑', cert='probable')
T(None, 'Sonthi Boonyaratglin', '颂提·汶雅叻格林', 2006, 2007, 'title.chairman_of_the_cns', EFF, '19 September 2006', '1 October 2007', ('enwiki "Council for National Security"', '英文维基“国家安全理事会”'), 'chairman of the junta (head of government until 1 October 2006); Chalit Phukbhasuk chaired it from October 2007 until its dissolution after the election (February 2008), not recorded (Chinese name and dates not confirmed); A.3 junta chief', '军政府主席（至2006年10月1日兼政府首脑）；2007年10月起由差立·普帕苏主持至选举后解散（2008年2月），未录（中文名与日期未经核实）；A.3军政府首脑', cert='probable')
X_('R020419', 'S145: Meechai Ruchuphan, acting prime minister 24 May – 10 June 1992 (17 days): ' + ACT1)

# --- Myanmar (enwiki "List of heads of state of Myanmar", "List of heads of government of Myanmar since 1948")
MS = ('enwiki "List of heads of state of Myanmar"', '英文维基“缅甸国家元首列表”')
MG = ('enwiki "List of heads of government of Myanmar since 1948"', '英文维基“1948年以来缅甸政府首脑列表”')
M_ = lambda *a, **k: _row(MMR, *a, **k)
for rid, en, zh, s, e, a, b in [('R021012', 'Sao Shwe Thaik', '苏瑞泰', 1948, 1952, '4 January 1948', '16 March 1952'), ('R021014', 'Ba U', '巴吴', 1952, 1957, '16 March 1952', '13 March 1957'),
                                ('R021017', 'Win Maung', '温貌', 1957, 1962, '13 March 1957', '2 March 1962')]:
    M_(rid, en, zh, s, e, PRES, HOS, a, b, MS)
for rid, en, zh, s, e, a, b, xe, xz in [('R021013', 'U Nu', '吴努', 1948, 1956, '4 January 1948', '12 June 1956', 'first term', '首任'),
                                        ('R021015', 'Ba Swe', '巴瑞', 1956, 1957, '12 June 1956', '1 March 1957', '', ''),
                                        ('R021016', 'U Nu', '吴努', 1957, 1958, '1 March 1957', '29 October 1958', 'second term', '再任'),
                                        ('R021018', 'Ne Win', '奈温', 1958, 1960, '29 October 1958', '4 April 1960', 'caretaker government', '看守政府'),
                                        ('R021019', 'U Nu', '吴努', 1960, 1962, '4 April 1960', '2 March 1962', 'third term, deposed by the coup', '三任，为政变所废')]:
    M_(rid, en, zh, s, e, PM, HOG, a, b, MG, xe, xz)
M_('R021635', 'Ne Win', '奈温', 1962, 1974, 'title.chairman_of_the_rcub', HOS, '2 March 1962', '2 March 1974', MS, 'also head of the revolutionary government (prime minister)', '兼革命政府首脑（总理）')
M_('R021636', 'Ne Win', '奈温', 1962, 1988, 'title.chairman_of_the_bspp', PL, '4 July 1962', '23 July 1988', MS)
M_('R021637', 'Ne Win', '奈温', 1974, 1981, PRES, HOS, '2 March 1974', '9 November 1981', MS, 'chairman of the Council of State and president', '国务委员会主席兼总统')
M_('R021638', 'San Yu', '山友', 1981, 1988, PRES, HOS, '9 November 1981', '27 July 1988', MS)
M_('R021639', 'Sein Lwin', '盛伦', 1988, 1988, 'title.chairman_of_the_bspp', PL, '26 July 1988', '12 August 1988', MS)
M_('R021641', 'Sein Lwin', '盛伦', 1988, 1988, PRES, HOS, '27 July 1988', '12 August 1988', MS, 'Aye Ko then acted for seven days', '其后埃戈代理七日')
M_('R021640', 'Maung Maung', '貌貌', 1988, 1988, 'title.chairman_of_the_bspp', PL, '19 August 1988', '18 September 1988', MS)
M_('R021643', 'Maung Maung', '貌貌', 1988, 1988, PRES, HOS, '19 August 1988', '18 September 1988', MS, 'deposed by the coup', '为政变所废')
X_('R021642', 'S145: Aye Ko, acting president 12–19 August 1988 (7 days): ' + ACT1)
for en, zh, s, e, a, b, xe, xz in [('Sein Win', '盛温', 1974, 1977, '4 March 1974', '29 March 1977', '', ''), ('Maung Maung Kha', '貌貌卡', 1977, 1988, '29 March 1977', '26 July 1988', '', ''),
                                   ('Tun Tin', '吞廷', 1988, 1988, '26 July 1988', '18 September 1988', 'deposed by the coup', '为政变所废'),
                                   ('Saw Maung', '苏貌', 1988, 1992, '21 September 1988', '23 April 1992', '', ''), ('Than Shwe', '丹瑞', 1992, 2003, '23 April 1992', '25 August 2003', '', ''),
                                   ('Khin Nyunt', '钦纽', 2003, 2004, '25 August 2003', '18 October 2004', 'deposed', '被废黜'), ('Soe Win', '梭温', 2004, 2007, '19 October 2004', '12 October 2007', 'died in office (Thein Sein acting from May 2007)', '在任中卒（登盛自2007年5月代理）'),
                                   ('Thein Sein', '登盛', 2007, 2011, '12 October 2007', '30 March 2011', '', '')]:
    M_(None, en, zh, s, e, PM, HOG, a, b, MG, xe, xz)
M_('R022755', 'Saw Maung', '苏貌', 1988, 1992, 'title.chairman_of_slorc', HOS, '18 September 1988', '23 April 1992', MS)
M_('R022756', 'Than Shwe', '丹瑞', 1992, 1997, 'title.chairman_of_slorc', HOS, '23 April 1992', '15 November 1997', MS)
M_('R022757', 'Than Shwe', '丹瑞', 1997, 2011, 'title.chairman_of_spdc', HOS, '15 November 1997', '30 March 2011', MS)
M_('R023470', 'Thein Sein', '登盛', 2011, 2016, PRES, HOS, '30 March 2011', '30 March 2016', MS)
M_('R023471', 'Htin Kyaw', '廷觉', 2016, 2018, PRES, HOS, '30 March 2016', '21 March 2018', MS, 'resigned; Myint Swe acted for nine days', '辞职；敏瑞代理九日')
M_('R023472', 'Aung San Suu Kyi', '昂山素季', 2016, 2021, 'title.state_counsellor', EFF, '6 April 2016', '1 February 2021', ('enwiki "State Counsellor of Myanmar"', '英文维基“缅甸国务资政”'), 'the NLD government\'s leader, barred from the presidency by the constitution; detained in the coup', '全国民主联盟政府之领袖，宪法禁其任总统；政变中被拘')
M_('R023473', 'Win Myint', '温敏', 2018, 2021, PRES, HOS, '30 March 2018', '1 February 2021', MS, 'deposed by the coup', '为政变所废')
M_('R023474', 'Myint Swe', '敏瑞', 2021, 2025, PRES, HOS, '1 February 2021', '7 August 2025', MS, 'his duties passed to Min Aung Hlaing from 22 July 2024 (illness); died in office', '2024年7月22日起因病由敏昂莱代行职务；在任中卒', acting=True)
M_('R023475', 'Min Aung Hlaing', '敏昂莱', 2024, 2026, PRES, HOS, '22 July 2024', '10 April 2026', MS, 'acting president "on duty" for Myint Swe, then in his own right after Myint Swe\'s death', '代敏瑞“执行”总统职务，敏瑞去世后自任', acting=True)
M_(None, 'Min Aung Hlaing', '敏昂莱', 2021, 2025, 'title.chairman_of_the_sac', EFF, '2 February 2021', '31 July 2025', ('enwiki "State Administration Council"', '英文维基“国家管理委员会”'), 'commander-in-chief and chairman of the junta (A.3 junta chief)', '总司令兼军政府主席（A.3军政府首脑）')
M_(None, 'Min Aung Hlaing', '敏昂莱', 2021, 2025, PM, HOG, '1 August 2021', '31 July 2025', MG, '', '')
M_(None, 'Min Aung Hlaing', '敏昂莱', 2025, 2026, 'title.chairman_of_the_sspc', EFF, '31 July 2025', '10 April 2026', ('enwiki "State Security and Peace Commission"', '英文维基“国家安全与和平委员会”'), 'chairman of the body that replaced the junta, still commander-in-chief until early April 2026', '取代军政府之机构主席，至2026年4月初仍为总司令', cert='probable')
M_(None, 'Nyo Saw', '纽梭', 2025, 2026, PM, HOG, '31 July 2025', '10 April 2026', MG, 'then first vice-president', '其后任第一副总统')
M_(None, 'Min Aung Hlaing', '敏昂莱', 2026, '', PRES, HOS, '10 April 2026', '', MS, 'elected by the new parliament on 3 April after giving up the post of commander-in-chief', '卸任总司令后于4月3日由新议会选出', src='enwiki;ap_myanmar_2026')

# --- Democratic Republic of Vietnam (enwiki "List of heads of state of Vietnam", "List of heads of government of Vietnam", "General Secretary of the Communist Party of Vietnam")
VS = ('enwiki "List of heads of state of Vietnam"', '英文维基“越南国家元首列表”')
VG = ('enwiki "List of heads of government of Vietnam"', '英文维基“越南政府首脑列表”')
VP = ('enwiki "General Secretary of the Communist Party of Vietnam"', '英文维基“越南共产党中央委员会总书记”')
V = lambda *a, **k: _row(DRV, *a, **k)
V(None, 'Trường Chinh', '长征', 1945, 1951, 'title.general_secretary_of_icp', PL, '2 September 1945', '19 February 1951', VP, 'general secretary from 9 November 1940; the party formally dissolved itself on 11 November 1945 and worked underground until re-founded as the Workers\' Party', '1940年11月9日起任总书记；1945年11月11日党形式上自行解散，秘密活动至重建为劳动党', alt_en='Đặng Xuân Khu', alt_zh='邓春区')
V(None, 'Trường Chinh', '长征', 1951, 1956, 'title.first_secretary_of_wpv', PL, '19 February 1951', '5 October 1956', VP, 'removed over the land reform', '因土地改革去职', alt_en='Đặng Xuân Khu', alt_zh='邓春区')
V('R020632', 'Hồ Chí Minh', '胡志明', 1951, 1969, 'title.chairman_of_wpv', PL, '19 February 1951', '2 September 1969', VP, 'chairman of the party, its supreme leader; died in office', '党主席，最高领导人；在任中卒')
V(None, 'Hồ Chí Minh', '胡志明', 1956, 1960, 'title.first_secretary_of_wpv', PL, '5 October 1956', '10 September 1960', VP)
V('R020634', 'Lê Duẩn', '黎笋', 1960, 1976, 'title.first_secretary_of_wpv', PL, '10 September 1960', '2 July 1976', VP, 'continued as general secretary of the CPV (P01265)', '其后续任越南共产党总书记（P01265）')
V('R020633', 'Hồ Chí Minh', '胡志明', 1945, 1969, PRES_G, HOS, '2 September 1945', '2 September 1969', VS, 'chairman of the provisional government until the president\'s office was filled (January–March 1946); died in office', '至主席职位确立（1946年1—3月）为临时政府主席；在任中卒')
V(None, 'Huỳnh Thúc Kháng', '黄叔沆', 1946, 1946, PRES_G, HOS, '31 May 1946', '21 September 1946', VS, 'while Hồ Chí Minh was in France', '胡志明在法国期间', acting=True)
V('R020635', 'Tôn Đức Thắng', '孙德胜', 1969, 1976, PRES_G, HOS, '3 September 1969', '2 July 1976', VS, 'acting until 22 September 1969; continued as president of the SRV', '至1969年9月22日为代理；其后续任越南社会主义共和国主席')
V(None, 'Hồ Chí Minh', '胡志明', 1945, 1955, 'title.chairman_of_the_government', HOG, '2 September 1945', '20 September 1955', VG, 'chairman of the provisional and then of the national government, as president', '以主席身份先后任临时政府与全国政府主席')
V(None, 'Phạm Văn Đồng', '范文同', 1955, 1976, PM, HOG, '20 September 1955', '2 July 1976', VG, 'continued as prime minister of the SRV', '其后续任越南社会主义共和国总理')

# --- Kingdom of Laos (enwiki "Prime Minister of Laos" (list); monarch articles)
LK = ('enwiki "Kingdom of Laos" (monarchs)', '英文维基“老挝王国”（君主）')
LP = ('enwiki "Prime Minister of Laos" (list)', '英文维基“老挝总理”（列表）')
L = lambda *a, **k: _row(LAK, *a, **k)
L('R020932', 'Sisavang Vong', '西萨旺·冯', 1953, 1959, KING, MON, '22 October 1953', '29 October 1959', LK, 'king of Luang Prabang from 1904 and of Laos from 1946; ' + CL[0] + '; died', '1904年起为琅勃拉邦国王，1946年起为老挝国王；' + CL[1] + '；卒')
L('R020941', 'Sisavang Vatthana', '西萨旺·瓦达纳', 1959, 1975, KING, MON, '29 October 1959', '2 December 1975', LK, 'crowned 1959, never consecrated; abdicated', '1959年即位，未行加冕礼；逊位', alt_en='Savang Vatthana', alt_zh='萨旺·瓦达纳')
for rid, en, zh, s, e, a, b, xe, xz in [('R020936', 'Souvanna Phouma', '梭发那·富马', 1953, 1954, '21 November 1951', '25 October 1954', 'first term, ' + CL[0] + ' (1953); Chinese name corrected (the legacy row gave Souphanouvong\'s)', '首任，' + CL[1] + '（1953年）；中文名更正（旧数据误作苏发努冯）'),
                                        ('R020937', 'Katay Don Sasorith', '卡代·萨索里特', 1954, 1956, '25 October 1954', '21 March 1956', '', ''),
                                        ('R020938', 'Souvanna Phouma', '梭发那·富马', 1956, 1958, '21 March 1956', '17 August 1958', 'second term; Chinese name corrected', '再任；中文名更正'),
                                        ('R020939', 'Phoui Sananikone', '培·萨纳尼空', 1958, 1959, '17 August 1958', '31 December 1959', 'second term', '再任'),
                                        ('R020942', 'Boun Oum', '文翁', 1960, 1962, '13 December 1960', '23 June 1962', 'appointed after the Battle of Vientiane', '万象之战后受任'),
                                        ('R020943', 'Souvanna Phouma', '梭发那·富马', 1962, 1975, '23 June 1962', '2 December 1975', 'fourth term, the tripartite and later governments; Chinese name corrected', '四任，三方及其后之政府；中文名更正')]:
    L(rid, en, zh, s, e, PMS, HOG, a, b, LP, xe, xz)
L(None, 'Kou Abhay', '古·阿派', 1960, 1960, PMS, HOG, '7 January 1960', '3 June 1960', LP)
L(None, 'Somsanith Vongkotrattana', '宋萨宁', 1960, 1960, PMS, HOG, '3 June 1960', '15 August 1960', LP, 'overthrown by Kong Le\'s coup', '为贡勒政变所推翻')
L(None, 'Souvanna Phouma', '梭发那·富马', 1960, 1960, PMS, HOG, '30 August 1960', '13 December 1960', LP, 'third term, the neutralist government', '三任，中立派政府')
X_('R020940', 'S145: Sounthone Pathammavong, head of a military committee as prime minister 31 December 1959 – 7 January 1960 (7 days): ' + ACT1)

# --- Kingdom of Cambodia 1953–1970 (enwiki "List of prime ministers of Cambodia", "List of heads of state of Cambodia")
CS = ('enwiki "List of heads of state of Cambodia"', '英文维基“柬埔寨国家元首列表”')
CP = ('enwiki "List of prime ministers of Cambodia"', '英文维基“柬埔寨首相列表”')
C = lambda *a, **k: _row(KHS, *a, **k)
C('R021269', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1953, 1955, KING, MON, '24 April 1941', '2 March 1955', CS, CL[0] + ' (1953); abdicated in favour of his father', CL[1] + '（1953年）；逊位于其父')
C('R021273', 'Norodom Suramarit', '诺罗敦·苏拉玛里特', 1955, 1960, KING, MON, '2 March 1955', '3 April 1960', CS, 'died', '卒')
C(None, 'Sisowath Monireth', '西索瓦·莫尼勒', 1960, 1960, 'title.president_of_the_regency', 'regent', '6 April 1960', '13 June 1960', CS, 'president of the Regency Council after the king\'s death', '国王去世后之摄政委员会主席')
C('R021285', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1960, 1970, COS, HOS, '14 June 1960', '18 March 1970', CS, 'chief of state elected by parliament, the throne left vacant; deposed', '议会选出之国家元首，王位虚悬；被废黜')
C('R021284', 'Sisowath Kossamak', '西索瓦·哥沙曼', 1960, 1970, 'title.queen', MON, '20 June 1960', '9 October 1970', CS, '"symbol of the throne" as queen mother, never crowned; kept as the monarchy\'s holder (disputed)', '以王太后身份为“王位之象征”，未加冕；作为君主之代表保留（存疑）', cert='disputed')
C(None, 'Cheng Heng', '郑兴', 1970, 1970, COS, HOS, '18 March 1970', '9 October 1970', CS, 'after the deposition of Sihanouk; continued under the republic', '西哈努克被废黜后；其后续任于共和国', acting=True)
for rid, en, zh, s, e, a, b, xe, xz, act in [
        (None, 'Penn Nouth', '宾努', 1953, 1953, '9 November 1953', '22 November 1953', 'second government (from 24 January 1953), ' + CL[0], '第二届政府（1953年1月24日起），' + CL[1], False),
        ('R021268', 'Chan Nak', '陈纳', 1953, 1954, '23 November 1953', '7 April 1954', '', '', False),
        ('R021270', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1954, 1954, '7 April 1954', '18 April 1954', '', '', False),
        ('R021271', 'Penn Nouth', '宾努', 1954, 1955, '18 April 1954', '26 January 1955', '', '', False),
        ('R021272', 'Leng Ngeth', '林·涅', 1955, 1955, '26 January 1955', '25 September 1955', '', '', False),
        (None, 'Norodom Sihanouk', '诺罗敦·西哈努克', 1955, 1956, '25 September 1955', '4 January 1956', 'after the Sangkum\'s election victory', '人民社会同盟胜选后', False),
        ('R021274', 'Oum Chheang Sun', '翁·占孙', 1956, 1956, '4 January 1956', '29 February 1956', '', '', False),
        ('R021275', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1956, 1956, '1 March 1956', '24 March 1956', '', '', False),
        ('R021276', 'Khim Tit', '金提特', 1956, 1956, '3 April 1956', '29 July 1956', '', '', False),
        ('R021277', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1956, 1956, '15 September 1956', '15 October 1956', '', '', False),
        ('R021278', 'San Yun', '山云', 1956, 1957, '25 October 1956', '7 April 1957', '', '', False),
        (None, 'Norodom Sihanouk', '诺罗敦·西哈努克', 1957, 1957, '7 April 1957', '7 July 1957', '', '', False),
        ('R021279', 'Sim Var', '西姆·瓦', 1957, 1958, '26 July 1957', '11 January 1958', '', '', False),
        ('R021280', 'Ek Yi Oun', '益伊翁', 1958, 1958, '11 January 1958', '16 January 1958', '', '', False),
        ('R021281', 'Penn Nouth', '宾努', 1958, 1958, '16 January 1958', '24 April 1958', '', '', False),
        (None, 'Sim Var', '西姆·瓦', 1958, 1958, '24 April 1958', '12 July 1958', '', '', False),
        ('R021282', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1958, 1960, '12 July 1958', '12 April 1960', '', '', False),
        ('R021283', 'Pho Proeung', '朴布伦', 1960, 1961, '18 April 1960', '16 January 1961', '', '', False),
        ('R021286', 'Penn Nouth', '宾努', 1961, 1961, '28 January 1961', '17 November 1961', '', '', False),
        ('R021287', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1961, 1962, '17 November 1961', '13 February 1962', '', '', False),
        ('R021288', 'Nhiek Tioulong', '涅克·秋龙', 1962, 1962, '13 February 1962', '6 August 1962', '', '', True),
        ('R021289', 'Chau Sen Cocsal Chhum', '肖桑科萨', 1962, 1962, '6 August 1962', '6 October 1962', '', '', True),
        ('R021290', 'Norodom Kantol', '诺罗敦·甘托', 1962, 1966, '6 October 1962', '25 October 1966', '', '', False),
        ('R021291', 'Lon Nol', '朗诺', 1966, 1967, '25 October 1966', '1 May 1967', 'first term', '首任', False),
        ('R021292', 'Son Sann', '宋双', 1967, 1968, '1 May 1967', '31 January 1968', '', '', False),
        ('R021293', 'Penn Nouth', '宾努', 1968, 1969, '31 January 1968', '14 August 1969', '', '', False),
        ('R021294', 'Lon Nol', '朗诺', 1969, 1970, '14 August 1969', '9 October 1970', 'second term, continued under the republic', '再任，其后续任于共和国', False)]:
    C(rid, en, zh, s, e, PMS, HOG, a, b, CP, xe, xz, acting=act)

# --- Khmer Republic
K = lambda *a, **k: _row(KHR, *a, **k)
K('R022009', 'Lon Nol', '朗诺', 1970, 1971, PMS, HOG, '9 October 1970', '20 April 1971', CP, 'head of the military government (A.3 junta chief), prime minister since 1969; disabled by a stroke (February 1971)', '军政府首脑（A.3军政府首脑），1969年起任首相；1971年2月中风')
K(None, 'Sisowath Sirik Matak', '施里玛达', 1971, 1972, PMS, HOG, '20 April 1971', '18 March 1972', CP, 'acting for Lon Nol from 11 March 1971, then prime minister', '1971年3月11日起代朗诺，其后任首相', cert='probable')
K('R022010', 'Cheng Heng', '郑兴', 1970, 1972, COS, HOS, '9 October 1970', '10 March 1972', CS, 'acting chief of state of the kingdom from 18 March 1970', '1970年3月18日起为王国代理国家元首')
K('R022011', 'Lon Nol', '朗诺', 1972, 1975, PRES, HOS, '10 March 1972', '1 April 1975', CS, 'left for exile before the fall of Phnom Penh', '金边陷落前出走流亡')
X_('R022012', 'S145: Saukam Khoy, acting president 1–12 April 1975 (11 days): ' + ACT1)
X_('R022013', 'S145: Sak Sutsakhan, head of the Supreme Committee 12–17 April 1975 (5 days): ' + ACT1)

# --- State of Vietnam
SV = lambda *a, **k: _row(SOV, *a, **k)
SVG = ('enwiki "List of leaders of South Vietnam"', '英文维基“南越领导人列表”')
SV('R021113', 'Bảo Đại', '保大', 1954, 1955, COS, HOS, '13 June 1949', '26 October 1955', SVG, 'chief of state, ' + CL[0] + ' (1954); deposed by the referendum of 23 October; Ngô Đình Diệm acting from 30 April 1955. Name corrected from "Nguyễn Phúc Thiển"', '国家元首，' + CL[1] + '（1954年）；为10月23日公民投票所废；1955年4月30日起吴廷琰代理。人名更正（旧作“阮福晪”）', alt_en='Nguyễn Phúc Vĩnh Thụy', alt_zh='阮福永瑞')
SV('R021117', 'Bửu Lộc', '阮福宝禄', 1954, 1954, PMS, HOG, '17 December 1953', '16 June 1954', SVG, CL[0] + ' (1954)', CL[1] + '（1954年）', alt_en='Nguyễn Phúc Bửu Lộc', alt_zh='阮福宝禄')
SV('R021118', 'Ngô Đình Diệm', '吴廷琰', 1954, 1955, PMS, HOG, '26 June 1954', '26 October 1955', SVG, 'with full civil and military powers', '握有全部军政大权')
SV('R021119', 'Ngô Đình Diệm', '吴廷琰', 1955, 1955, COS, HOS, '30 April 1955', '26 October 1955', SVG, '', '', acting=True)

# --- Republic of Vietnam
RV = lambda *a, **k: _row(RVN, *a, **k)
RV('R021308', 'Ngô Đình Diệm', '吴廷琰', 1955, 1963, PRES, HOS, '26 October 1955', '2 November 1963', SVG, 'killed in the coup', '于政变中被杀')
RV('R021309', 'Dương Văn Minh', '杨文明', 1963, 1964, 'title.chairman_of_the_mrc', HOS, '2 November 1963', '26 October 1964', SVG, 'chairman of the Military Revolutionary Council and chief of state, chief of state only from 30 January 1964; ousted 16 August, again chairman of the Provisional Leadership Committee 8 September – 26 October 1964', '军人革命委员会主席兼国家元首，1964年1月30日起仅为国家元首；8月16日被逐，9月8日—10月26日再任临时领导委员会主席')
RV('R021310', 'Nguyễn Khánh', '阮庆', 1964, 1965, 'title.chairman_of_the_mrc', EFF, '30 January 1964', 'February 1965', SVG, 'seized power in the coup of January 1964; prime minister from 8 February and chairman of the MRC, chief of state 16–27 August 1964; exiled by the Armed Forces Council (A.3 junta chief)', '1964年1月政变夺权；2月8日起任总理兼军人革命委员会主席，1964年8月16—27日为国家元首；为武装部队委员会所逐（A.3军政府首脑）')
RV('R021311', 'Phan Khắc Sửu', '潘克丑', 1964, 1965, COS, HOS, '26 October 1964', '12 June 1965', SVG, 'civilian chief of state chosen by the High National Council', '国家高级委员会所选之文职国家元首')
RV('R021312', 'Nguyễn Văn Thiệu', '阮文绍', 1965, 1967, 'title.chairman_of_the_nlc', HOS, '19 June 1965', '31 October 1967', SVG)
RV(None, 'Nguyễn Cao Kỳ', '阮高祺', 1965, 1967, 'title.chairman_of_the_central_executive_committee', HOG, '19 June 1965', '28 October 1967', SVG, 'head of the junta\'s government, its leading figure', '军政府之政府首脑，其主导人物')
RV('R021313', 'Nguyễn Văn Thiệu', '阮文绍', 1967, 1975, PRES, HOS, '31 October 1967', '21 April 1975', SVG, 'resigned', '辞职')
RV('R021314', 'Trần Văn Hương', '陈文香', 1975, 1975, PRES, HOS, '21 April 1975', '28 April 1975', SVG, 'vice-president succeeding under the constitution', '副总统依宪法继任')
RV('R021315', 'Dương Văn Minh', '杨文明', 1975, 1975, PRES, HOS, '28 April 1975', '30 April 1975', SVG, 'surrendered at Saigon', '于西贡投降')

# --- Democratic Kampuchea
DKL = ('enwiki "List of heads of state of Cambodia"; "List of prime ministers of Cambodia"', '英文维基“柬埔寨国家元首列表”“柬埔寨首相列表”')
DQ = lambda *a, **k: _row(DK, *a, **k)
DQ('R022264', 'Pol Pot', '波尔布特', 1975, 1979 if A1 else 1981, 'title.general_secretary_of_cpk', PL, '17 April 1975', '7 January 1979' if A1 else 'December 1981', DKL, 'general secretary from February 1963, ' + CL[0] + ('' if A1 else '; the party announced its dissolution in December 1981'), '1963年2月起任总书记，' + CL[1] + ('' if A1 else '；1981年12月党宣布解散'), alt_en='Saloth Sar', alt_zh='沙洛特·绍')
DQ('R022263', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1975, 1976, COS, HOS, '25 April 1975', '2 April 1976', DKL, 'head of state of the united front government (GRUNK) since 1970, returned in September 1975, resigned and was held under house arrest', '自1970年为统一战线政府之国家元首，1975年9月回国，辞职后遭软禁')
DQ('R022265', 'Khieu Samphan', '乔森潘', 1976, 1979 if A1 else 1982, 'title.president_of_the_state_presidium', HOS, '11 April 1976', '7 January 1979' if A1 else '22 June 1982', DKL, '' if A1 else 'continued in the border zones', '' if A1 else '于边境地区续任')
DQ(None, 'Penn Nouth', '宾努', 1975, 1976, PMS, HOG, '17 April 1975', '4 April 1976', DKL, 'prime minister of the united front government', '统一战线政府之首相')
DQ(None, 'Pol Pot', '波尔布特', 1976, 1979, PM, HOG, '14 April 1976', '7 January 1979' if A1 else 'December 1979', DKL, 'Nuon Chea acted 27 September – 25 October 1976', '1976年9月27日—10月25日农谢代理', alt_en='Saloth Sar', alt_zh='沙洛特·绍')
if not A1:
    DQ(None, 'Khieu Samphan', '乔森潘', 1979, 1982, PM, HOG, 'December 1979', '22 June 1982', DKL, 'in the border zones, until the CGDK', '于边境地区，至民主柬埔寨联合政府', cert='probable')

# --- Lao People's Democratic Republic (enwiki "President of Laos", "Prime Minister of Laos", "General Secretary of the Lao People's Revolutionary Party")
LS = ('enwiki "President of Laos" (list)', '英文维基“老挝国家主席”（列表）')
LG = ('enwiki "General Secretary of the Lao People\'s Revolutionary Party"', '英文维基“老挝人民革命党中央委员会总书记”')
LR = lambda *a, **k: _row(LPR, *a, **k)
LR('R022325', 'Kaysone Phomvihane', '凯山·丰威汉', 1975, 1991, 'title.general_secretary_of_lprp', PL, '22 March 1955', '29 March 1991', LG, CL[0] + ' (1975)', CL[1] + '（1975年）')
LR('R022328', 'Kaysone Phomvihane', '凯山·丰威汉', 1991, 1992, 'title.chairman_secretary_of_lprp', PL, '29 March 1991', '21 November 1992', LG, 'chairman; died', '主席；卒')
LR('R022331', 'Khamtai Siphandone', '坎代·西潘敦', 1992, 2006, 'title.chairman_secretary_of_lprp', PL, '24 November 1992', '21 March 2006', LG, 'chairman', '主席')
LR('R022333', 'Choummaly Sayasone', '朱马里·赛雅颂', 2006, 2016, 'title.general_secretary_of_lprp', PL, '21 March 2006', '22 January 2016', LG)
LR('R022335', 'Bounnhang Vorachit', '本扬·沃拉吉', 2016, 2021, 'title.general_secretary_of_lprp', PL, '22 January 2016', '15 January 2021', LG)
LR('R022337', 'Thongloun Sisoulith', '通伦·西苏里', 2021, '', 'title.general_secretary_of_lprp', PL, '15 January 2021', '', LG)
LR('R022326', 'Souphanouvong', '苏发努冯', 1975, 1986, PRES_G, HOS, '2 December 1975', '29 October 1986', LS)
LR('R022327', 'Phoumi Vongvichit', '富米·冯维希', 1986, 1991, PRES_G, HOS, '29 October 1986', '15 August 1991', LS, 'for the ailing Souphanouvong', '代病中之苏发努冯', acting=True)
LR('R022329', 'Kaysone Phomvihane', '凯山·丰威汉', 1991, 1992, PRES_G, HOS, '15 August 1991', '21 November 1992', LS, 'died', '卒')
LR('R022330', 'Nouhak Phoumsavanh', '努哈·冯沙万', 1992, 1998, PRES_G, HOS, '25 November 1992', '24 February 1998', LS, 'name corrected: the legacy row gave Khamtai Siphandone for 1992–1998', '人名更正：旧数据误以坎代·西潘敦为1992—1998年主席')
LR('R022332', 'Khamtai Siphandone', '坎代·西潘敦', 1998, 2006, PRES_G, HOS, '24 February 1998', '8 June 2006', LS, 'name corrected: the legacy row gave Nouhak Phoumsavanh for 1998–2006', '人名更正：旧数据误以努哈·冯沙万为1998—2006年主席')
LR('R022334', 'Choummaly Sayasone', '朱马里·赛雅颂', 2006, 2016, PRES_G, HOS, '8 June 2006', '20 April 2016', LS)
LR('R022336', 'Bounnhang Vorachit', '本扬·沃拉吉', 2016, 2021, PRES_G, HOS, '20 April 2016', '22 March 2021', LS)
LR('R022338', 'Thongloun Sisoulith', '通伦·西苏里', 2021, '', PRES_G, HOS, '22 March 2021', '', LS)
for en, zh, s, e, a, b in [('Kaysone Phomvihane', '凯山·丰威汉', 1975, 1991, '8 December 1975', '15 August 1991'), ('Khamtai Siphandone', '坎代·西潘敦', 1991, 1998, '15 August 1991', '16 February 1998'),
                           ('Sisavath Keobounphanh', '西沙瓦·乔本潘', 1998, 2001, '16 February 1998', '27 March 2001'), ('Bounnhang Vorachit', '本扬·沃拉吉', 2001, 2006, '27 March 2001', '8 June 2006'),
                           ('Bouasone Bouphavanh', '波松·布帕万', 2006, 2010, '8 June 2006', '23 December 2010'), ('Thongsing Thammavong', '通邢·塔马冯', 2010, 2016, '23 December 2010', '20 April 2016'),
                           ('Thongloun Sisoulith', '通伦·西苏里', 2016, 2021, '20 April 2016', '22 March 2021'), ('Phankham Viphavanh', '潘坎·维帕万', 2021, 2022, '22 March 2021', '30 December 2022'),
                           ('Sonexay Siphandone', '宋赛·西潘敦', 2022, 2026, '30 December 2022', '5 October 2026'), ('Saleumxay Kommasith', '沙伦赛·贡马西', 2026, '', '5 October 2026', '')]:
    LR(None, en, zh, s, e, PM, HOG, a, b, LP)

# --- Socialist Republic of Vietnam
S = lambda *a, **k: _row(SRV, *a, **k)
S('R022403', 'Lê Duẩn', '黎笋', 1976, 1986, 'title.general_secretary_of_cpv', PL, '2 July 1976', '10 July 1986', VP, 'first secretary of the Workers\' Party from 1960, general secretary of the CPV from 20 December 1976; died', '1960年起任劳动党第一书记，1976年12月20日起任越南共产党总书记；卒')
for rid, en, zh, s, e, a, b in [('R022406', 'Trường Chinh', '长征', 1986, 1986, '14 July 1986', '18 December 1986'), ('R022407', 'Nguyễn Văn Linh', '阮文灵', 1986, 1991, '18 December 1986', '28 June 1991'),
                                ('R022409', 'Đỗ Mười', '杜梅', 1991, 1997, '28 June 1991', '26 December 1997'), ('R022411', 'Lê Khả Phiêu', '黎可漂', 1997, 2001, '26 December 1997', '22 April 2001'),
                                ('R022413', 'Nông Đức Mạnh', '农德孟', 2001, 2011, '22 April 2001', '19 January 2011'), ('R022416', 'Nguyễn Phú Trọng', '阮富仲', 2011, 2024, '19 January 2011', '19 July 2024'),
                                ('R022424', 'Tô Lâm', '苏林', 2024, '', '3 August 2024', '')]:
    S(rid, en, zh, s, e, 'title.general_secretary_of_cpv', PL, a, b, VP, 'died in office' if rid == 'R022416' else '', '在任中卒' if rid == 'R022416' else '')
S('R022402', 'Tôn Đức Thắng', '孙德胜', 1976, 1980, PRES_G, HOS, '2 July 1976', '30 March 1980', VS, 'died', '卒')
S('R022404', 'Nguyễn Hữu Thọ', '阮友寿', 1980, 1981, PRES_G, HOS, '30 March 1980', '4 July 1981', VS, '', '', acting=True)
S('R022405', 'Trường Chinh', '长征', 1981, 1987, 'title.chairman_of_the_council_of_state', HOS, '4 July 1981', '18 June 1987', VS, 'chairman of the Council of State (title corrected)', '国务委员会主席（头衔更正）')
S('R022408', 'Võ Chí Công', '武志公', 1987, 1992, 'title.chairman_of_the_council_of_state', HOS, '18 June 1987', '22 September 1992', VS, 'chairman of the Council of State (title corrected)', '国务委员会主席（头衔更正）')
for rid, en, zh, s, e, a, b, xe, xz, act in [('R022410', 'Lê Đức Anh', '黎德英', 1992, 1997, '22 September 1992', '24 September 1997', '', '', False),
                                             ('R022412', 'Trần Đức Lương', '陈德良', 1997, 2006, '24 September 1997', '27 June 2006', '', '', False),
                                             ('R022414', 'Nguyễn Minh Triết', '阮明哲', 2006, 2011, '27 June 2006', '25 July 2011', '', '', False),
                                             ('R022415', 'Trương Tấn Sang', '张晋创', 2011, 2016, '25 July 2011', '2 April 2016', '', '', False),
                                             ('R022417', 'Trần Đại Quang', '陈大光', 2016, 2018, '2 April 2016', '21 September 2018', 'died', '卒', False),
                                             ('R022418', 'Đặng Thị Ngọc Thịnh', '邓氏玉盛', 2018, 2018, '21 September 2018', '23 October 2018', '', '', True),
                                             ('R022419', 'Nguyễn Phú Trọng', '阮富仲', 2018, 2021, '23 October 2018', '5 April 2021', 'also general secretary', '兼总书记', False),
                                             ('R022421', 'Nguyễn Xuân Phúc', '阮春福', 2021, 2023, '5 April 2021', '18 January 2023', 'resigned', '辞职', False),
                                             ('R022420', 'Võ Thị Ánh Xuân', '武氏映春', 2023, 2023, '18 January 2023', '2 March 2023', 'dates corrected (the legacy row gave 2021)', '日期更正（旧数据作2021年）', True),
                                             ('R022423', 'Võ Văn Thưởng', '武文赏', 2023, 2024, '2 March 2023', '21 March 2024', 'resigned', '辞职', False),
                                             ('R022422', 'Võ Thị Ánh Xuân', '武氏映春', 2024, 2024, '21 March 2024', '22 May 2024', 'second acting term (dates corrected: the legacy row gave 2023)', '第二次代理（日期更正：旧数据作2023年）', True),
                                             ('R022425', 'Tô Lâm', '苏林', 2024, 2024, '22 May 2024', '21 October 2024', 'first term (end added)', '首任（补终止日期）', False)]:
    S(rid, en, zh, s, e, PRES_G, HOS, a, b, VS, xe, xz, acting=act)
S(None, 'Lương Cường', '梁强', 2024, 2026, PRES_G, HOS, '21 October 2024', '7 April 2026', VS)
S(None, 'Tô Lâm', '苏林', 2026, '', PRES_G, HOS, '7 April 2026', '', VS, 'second term, with the general secretaryship', '再任，兼总书记')
CM = 'title.chairman_of_the_council_of_ministers'
for en, zh, s, e, t, a, b, xe, xz, act in [('Phạm Văn Đồng', '范文同', 1976, 1980, PM, '2 July 1976', '18 December 1980', 'prime minister of the DRV from 1955', '1955年起任越南民主共和国总理', False),
                                           ('Phạm Văn Đồng', '范文同', 1980, 1987, CM, '18 December 1980', '18 June 1987', 'chairman of the Council of Ministers under the 1980 constitution', '1980年宪法下之部长会议主席', False),
                                           ('Phạm Hùng', '范雄', 1987, 1988, CM, '18 June 1987', '10 March 1988', 'died in office', '在任中卒', False),
                                           ('Võ Văn Kiệt', '武文杰', 1988, 1988, CM, '10 March 1988', '22 June 1988', '', '', True),
                                           ('Đỗ Mười', '杜梅', 1988, 1991, CM, '22 June 1988', '9 August 1991', '', '', False),
                                           ('Võ Văn Kiệt', '武文杰', 1991, 1992, CM, '9 August 1991', '22 September 1992', '', '', False),
                                           ('Võ Văn Kiệt', '武文杰', 1992, 1997, PM, '22 September 1992', '25 September 1997', 'prime minister under the 1992 constitution', '1992年宪法下之总理', False),
                                           ('Phan Văn Khải', '潘文凯', 1997, 2006, PM, '25 September 1997', '27 June 2006', '', '', False),
                                           ('Nguyễn Tấn Dũng', '阮晋勇', 2006, 2016, PM, '27 June 2006', '6 April 2016', '', '', False),
                                           ('Nguyễn Xuân Phúc', '阮春福', 2016, 2021, PM, '7 April 2016', '5 April 2021', '', '', False),
                                           ('Phạm Minh Chính', '范明正', 2021, 2026, PM, '5 April 2021', '7 April 2026', '', '', False),
                                           ('Lê Minh Hưng', '黎明兴', 2026, '', PM, '7 April 2026', '', '', '', False)]:
    S(None, en, zh, s, e, t, HOG, a, b, VG, xe, xz, acting=act)

# --- Kingdom of Cambodia (1993–)
KC = lambda *a, **k: _row(KOC, *a, **k)
KC('R023282', 'Norodom Sihanouk', '诺罗敦·西哈努克', 1993, 2004, KING, MON, '24 September 1993', '7 October 2004', CS, 'elected by the Throne Council; abdicated', '王位委员会选出；逊位')
KC('R023285', 'Norodom Sihamoni', '诺罗敦·西哈莫尼', 2004, '', KING, MON, '14 October 2004', '', CS, 'elected by the Throne Council', '王位委员会选出')
KC('R023281', 'Norodom Ranariddh', '诺罗敦·拉那烈', 1993, 1997, 'title.first_prime_minister', HOG, '24 September 1993', '6 August 1997', CP, 'co-chairman of the provisional national government from July 1993; ousted in the clashes of July 1997', '1993年7月起任临时国家政府联合主席；于1997年7月冲突中被逐')
KC(None, 'Hun Sen', '洪森', 1993, 1998, 'title.second_prime_minister', HOG, '24 September 1993', '30 November 1998', CP)
KC('R023283', 'Ung Huot', '翁霍', 1997, 1998, 'title.first_prime_minister', HOG, '6 August 1997', '30 November 1998', CP)
KC('R023284', 'Hun Sen', '洪森', 1998, 2023, PMS, HOG, '30 November 1998', '22 August 2023', CP, 'sole prime minister', '单独任首相')
KC('R023286', 'Hun Manet', '洪马内', 2023, '', PMS, HOG, '22 August 2023', '', CP, 'son of Hun Sen', '洪森之子')

# --- People's Republic of Kampuchea / State of Cambodia (new)
CPPL = ('enwiki "Cambodian People\'s Party" (leaders)', '英文维基“柬埔寨人民党”（领导人）')
PK = lambda *a, **k: _row(PRK, *a, **k)
PK(None, 'Pen Sovann', '宾索万', 1979, 1981, 'title.general_secretary_of_kprp', PL, '5 January 1979', '5 December 1981', CPPL, 'removed and imprisoned in Vietnam', '被解职并囚于越南')
PK(None, 'Heng Samrin', '韩桑林', 1981, 1991, 'title.general_secretary_of_kprp', PL, '5 December 1981', '17 October 1991', CPPL)
PK(None, 'Chea Sim', '谢辛', 1991, PRK_END, 'title.president_of_the_cpp', PL, '17 October 1991', '8 June 2015', CPPL, CL[0], CL[1])
PK(None, 'Heng Samrin', '韩桑林', 1979, 1981, 'title.chairman_of_the_kprc', HOS, '8 January 1979', '27 June 1981', CS)
PK(None, 'Heng Samrin', '韩桑林', 1981, 1992, 'title.president_of_the_council_of_state', HOS, '27 June 1981', '6 April 1992', CS)
PK(None, 'Chea Sim', '谢辛', 1992, PRK_END, 'title.president_of_the_council_of_state', HOS, '6 April 1992', '14 June 1993', CS, CL[0] if A2 else '', CL[1] if A2 else '', acting=True)
if not A2:
    PK(None, 'Norodom Sihanouk', '诺罗敦·西哈努克', 1993, 1993, COS, HOS, '14 June 1993', '24 September 1993', CS, 'head of state restored by the Constituent Assembly', '制宪议会恢复其国家元首之位')
PK(None, 'Pen Sovann', '宾索万', 1981, 1981, CM, HOG, '27 June 1981', '5 December 1981', CP, 'the office vacant from January 1979', '1979年1月起该职空缺')
PK(None, 'Chan Sy', '姜西', 1981, 1984, CM, HOG, '5 December 1981', '26 December 1984', CP, 'acting until 11 February 1982; died in office', '至1982年2月11日为代理；在任中卒')
PK(None, 'Hun Sen', '洪森', 1985, PRK_END, CM, HOG, '14 January 1985', '28 February 1992' if A2 else '24 September 1993', CP, 'acting from 26 December 1984 (19 days); prime minister of the State of Cambodia from 1989' + ('' if A2 else '; second co-chairman of the provisional national government from July 1993'), '自1984年12月26日代理（19日）；1989年起为柬埔寨国总理' + ('' if A2 else '；1993年7月起任临时国家政府第二联合主席'))
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in B11:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, share='', share_year=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, share_pct=share, share_year=share_year).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def GOV(pid, rows, src=W):
    last = rows[-1]
    for s, e, val, nen, nzh, cert in rows:
        att(pid, 'government_type', val, '', s, e, 'true' if (s, e) == (last[0], last[1]) else 'false', nen, nzh, cert, src)
CMON, MIL = 'gov.mon.constitutional', 'gov.military'
# Thailand
GOV(THA, [(1932, 1958, CMON, 'Constitutional monarchy under the constitutions of 1932–1952, with the People\'s Party in power to 1947, Phibun\'s wartime dictatorship (1938–1944) and the coup group\'s governments (1947–1957) inside it', '1932—1952年诸宪法下之君主立宪制，其间民党执政至1947年，銮披汶之战时独裁（1938—1944年）与政变集团政府（1947—1957年）', 'probable'),
          (1958, 1973, MIL, 'Military rule: Sarit\'s Revolutionary Council and interim constitution (Article 17), Thanom\'s governments; the parliament of 1969–1971 under the 1968 constitution left the army in control', '军人统治：沙立之革命委员会与临时宪法（第17条），他侬政府；1968年宪法下1969—1971年之议会未改军方掌控', 'certain'),
          (1973, 1976, CMON, 'Constitutional monarchy with elected governments under the constitution of 1974', '1974年宪法下有民选政府之君主立宪制', 'certain'),
          (1976, 1979, MIL, 'The junta (NARC, then the Revolutionary Council) and its appointed governments until the election of April 1979', '军政府（国家行政改革委员会，后为革命委员会）及其任命之政府，至1979年4月选举', 'certain'),
          (1979, 1991, CMON, 'Constitutional monarchy under the constitution of 1978, the unelected premiership of Prem with an elected house ("semi-democracy"), then Chatichai\'s elected government', '1978年宪法下之君主立宪制，炳之非民选总理与民选众议院（“半民主”），后为差猜之民选政府', 'certain'),
          (1991, 1992, MIL, 'The National Peace Keeping Council and its appointed government', '国家维持和平委员会及其任命之政府', 'certain'),
          (1992, 2006, CMON, 'Constitutional monarchy with elected governments (constitutions of 1991 as amended and of 1997)', '有民选政府之君主立宪制（1991年宪法及修正与1997年宪法）', 'certain'),
          (2006, 2008, MIL, 'The Council for National Security and its appointed government', '国家安全理事会及其任命之政府', 'certain'),
          (2008, 2014, CMON, 'Constitutional monarchy with elected governments under the constitution of 2007', '2007年宪法下有民选政府之君主立宪制', 'certain'),
          (2014, 2019, MIL, 'The National Council for Peace and Order', '全国维持和平秩序委员会', 'certain'),
          (2019, '', CMON, 'Constitutional monarchy under the constitution of 2017, with a senate appointed by the junta until 2024', '2017年宪法下之君主立宪制，参议院至2024年由军政府任命', 'certain')], src='enwiki;britannica_thailand')
att(THA, 'capital', 'place.bangkok', 'seat', 1932, '', 'true', 'Bangkok', '曼谷', 'certain')
att(THA, 'ethnic_group', 'eth.thai', 'ruling', 1932, '', 'true', 'The Thai (Siamese) monarchy and elite; the state promotes Central Thai identity', '泰（暹罗）王室与精英；国家推行中部泰人之认同', 'certain')
att(THA, 'language', 'lang.thai', 'official', 1932, '', 'true', 'Thai', '泰语', 'certain')
att(THA, 'religion', 'rel.theravada_buddhism', 'predominant', 1932, '', 'true', 'No formal state religion, but the king must be Buddhist and the state patronises the sangha; Buddhists 93% at the 2018 survey', '无正式国教，然国王须为佛教徒，国家护持僧伽；2018年调查佛教徒占93%', 'certain', share='93', share_year='2018')
# Myanmar
MMR_GOV = [(1948, 1962, 'gov.rep.parliamentary', 'Parliamentary republic under the constitution of 1947; Ne Win\'s caretaker government (1958–1960) governed under it', '1947年宪法下之议会共和制；奈温之看守政府（1958—1960年）依此宪法施政', 'certain'),
           (1962, 1974, MIL, 'The Revolutionary Council of Ne Win', '奈温之革命委员会', 'certain'),
           (1974, 1988, 'gov.party', 'One-party socialist state of the Burma Socialist Programme Party under the constitution of 1974 (not a communist party)', '1974年宪法下缅甸社会主义纲领党之一党社会主义国家（非共产党）', 'certain'),
           (1988, 2011, MIL, 'The State Law and Order Restoration Council and the State Peace and Development Council', '国家恢复法律和秩序委员会与国家和平与发展委员会', 'certain'),
           (2011, 2021, 'gov.rep.presidential', 'The 2008 constitution: a president elected by parliament heads the state and government, with a quarter of the seats and three ministries reserved for the army; the State Counsellor led the NLD government (2016–2021)', '2008年宪法：议会选出之总统兼国家与政府首脑，四分之一议席与三个部保留予军方；国务资政领导全国民主联盟政府（2016—2021年）', 'probable')]
if A3:
    MMR_GOV += [(2021, 2026, MIL, 'The State Administration Council (2021–2025) and the State Security and Peace Commission (2025–2026) under a declared emergency', '紧急状态下之国家管理委员会（2021—2025年）与国家安全与和平委员会（2025—2026年）', 'certain'),
                (2026, '', 'gov.rep.presidential', 'The 2008 constitution restored: Min Aung Hlaing elected president by the new parliament after giving up command of the army; a USDP-led government with most ministers current or former officers (S145 D3 a)', '恢复2008年宪法：敏昂莱卸任军队统帅后由新议会选为总统；巩发党主导之政府，多数部长为现役或退役军官（S145 D3 a）', 'disputed')]
else:
    MMR_GOV += [(2021, '', MIL, 'Military rule from the coup of 2021, continued from April 2026 through Min Aung Hlaing\'s presidency and the USDP-led parliament (S145 D3 b)', '自2021年政变起之军人统治，2026年4月起经敏昂莱之总统任期与巩发党主导之议会延续（S145 D3 b）', 'disputed')]
GOV(MMR, MMR_GOV, src='enwiki;ap_myanmar_2026')
att(MMR, 'capital', 'place.yangon', 'seat', 1948, 2006, 'false', 'Yangon (Rangoon) until the move to Naypyidaw (November 2005; proclaimed 27 March 2006)', '仰光，至迁都内比都（2005年11月；2006年3月27日宣布）', 'certain')
att(MMR, 'capital', 'place.nay_pyi_taw', 'seat', 2006, '', 'true', 'Naypyidaw', '内比都', 'certain')
att(MMR, 'ethnic_group', 'eth.bamar', 'ruling', 1948, '', 'true', 'Bamar-led governments and army; the Bamar about two-thirds of the population', '缅族主导之政府与军队；缅族约占人口三分之二', 'certain')
att(MMR, 'language', 'lang.burmese', 'official', 1948, '', 'true', 'Burmese', '缅甸语', 'certain')
att(MMR, 'religion', 'rel.theravada_buddhism', 'predominant', 1948, '', 'true', 'Buddhists 88% at the 2014 census; Buddhism the state religion under U Nu\'s amendment of 1961–1962, otherwise given a special position', '2014年普查佛教徒占88%；吴努1961—1962年之修正案定佛教为国教，此外享特殊地位', 'certain', share='88', share_year='2014')
# Democratic Republic of Vietnam
att(DRV, 'government_type', 'gov.party.communist', '', 1945, 1976, 'true', 'Ruled by the Viet Minh front and the Indochinese Communist Party (nominally dissolved 1945–1951), then the Workers\' Party of Vietnam; coalition forms in 1945–1946', '由越盟阵线与印度支那共产党（1945—1951年名义上解散）领导，后为越南劳动党；1945—1946年有联合政府之形式', 'certain', 'enwiki;loc_vietnam')
att(DRV, 'capital', 'place.hanoi', 'seat', 1945, 1976, 'true', 'Hanoi; in the Việt Bắc base areas (Tân Trào, Thái Nguyên) from December 1946 to October 1954', '河内；1946年12月至1954年10月驻越北根据地（新潮、太原）', 'certain')
att(DRV, 'ideology', 'ideo.marxism_leninism', 'official', 1945, 1976, 'true', 'Marxism–Leninism and Hồ Chí Minh\'s thought', '马克思列宁主义与胡志明思想', 'certain')
att(DRV, 'ethnic_group', 'eth.vietnamese', 'ruling', 1945, 1976, 'true', 'The Kinh (Vietnamese) majority', '京族（越南人）多数', 'certain')
att(DRV, 'language', 'lang.vietnamese', 'official', 1945, 1976, 'true', 'Vietnamese in the Latin script (quốc ngữ)', '拉丁字母（国语字）书写之越南语', 'certain')
# Kingdom of Laos
att(LAK, 'government_type', CMON, '', 1953, 1975, 'true', 'Constitutional monarchy under the constitution of 1947, with coalition governments and the coups of 1959–1960 inside it', '1947年宪法下之君主立宪制，其间有联合政府与1959—1960年诸政变', 'certain')
att(LAK, 'capital', 'place.vientiane', 'seat', 1953, 1975, 'true', 'Vientiane, the administrative capital', '行政首都万象', 'certain')
att(LAK, 'capital', 'place.luang_prabang', 'secondary', 1953, 1975, 'false', 'Luang Prabang, the royal capital', '王都琅勃拉邦', 'certain')
att(LAK, 'ethnic_group', 'eth.lao', 'ruling', 1953, 1975, 'true', 'The Lao (Lao Loum) royal house and elite', '佬族（老龙族）王室与精英', 'certain')
att(LAK, 'language', 'lang.lao', 'official', 1953, 1975, 'true', 'Lao; French also used in administration', '老挝语；行政中亦用法语', 'certain')
att(LAK, 'religion', 'rel.theravada_buddhism', 'official', 1953, 1975, 'true', 'Buddhism the state religion under the constitution of 1947', '1947年宪法定佛教为国教', 'certain')
# Kingdom of Cambodia 1953–1970
att(KHS, 'government_type', CMON, '', 1953, 1970, 'true', 'Constitutional monarchy under the constitution of 1947; the Sangkum held every seat from 1955 and Sihanouk dominated as king, prime minister or chief of state', '1947年宪法下之君主立宪制；人民社会同盟自1955年囊括全部议席，西哈努克以国王、首相或国家元首之身份主导', 'certain', 'enwiki;loc_cambodia')
att(KHS, 'capital', 'place.phnom_penh', 'seat', 1953, 1970, 'true', 'Phnom Penh', '金边', 'certain')
att(KHS, 'ethnic_group', 'eth.khmer', 'ruling', 1953, 1970, 'true', 'The Khmer monarchy and elite', '高棉王室与精英', 'certain')
att(KHS, 'language', 'lang.khmer', 'official', 1953, 1970, 'true', 'Khmer; French also used in administration', '高棉语；行政中亦用法语', 'certain')
att(KHS, 'religion', 'rel.theravada_buddhism', 'official', 1953, 1970, 'true', 'Buddhism the state religion under the constitution of 1947', '1947年宪法定佛教为国教', 'certain')
# State of Vietnam
att(SOV, 'government_type', 'gov.provisional', '', 1954, 1955, 'true', 'No constitution: the chief of state Bảo Đại ruled by ordinance and gave Ngô Đình Diệm\'s government full powers (June 1954)', '无宪法：国家元首保大以敕令施政，予吴廷琰政府全权（1954年6月）', 'probable')
att(SOV, 'capital', 'place.saigon', 'seat', 1954, 1955, 'true', 'Saigon', '西贡', 'certain')
att(SOV, 'ethnic_group', 'eth.vietnamese', 'ruling', 1954, 1955, 'true', 'Vietnamese (Kinh)', '越南人（京族）', 'certain')
att(SOV, 'language', 'lang.vietnamese', 'official', 1954, 1955, 'true', 'Vietnamese; French also official in practice', '越南语；法语实际上亦为官方语言', 'certain')
# Republic of Vietnam
GOV(RVN, [(1955, 1963, 'gov.personalist', 'Ngô Đình Diệm\'s personal and family rule under the presidential constitution of 1956, with the clandestine Cần Lao party and controlled elections', '1956年总统制宪法下吴廷琰之个人与家族统治，辅以秘密之勤劳党与受控选举', 'probable'),
          (1963, 1967, MIL, 'Military juntas: the Military Revolutionary Council, the Armed Forces Council and the National Leadership Committee', '军政府：军人革命委员会、武装部队委员会与国家领导委员会', 'certain'),
          (1967, 1975, 'gov.rep.presidential', 'Presidential republic under the constitution of 1967, the prime minister appointed by and answerable to the president (A.3: president only)', '1967年宪法下之总统制共和国，总理由总统任命并对其负责（A.3：仅列总统）', 'certain')])
att(RVN, 'capital', 'place.saigon', 'seat', 1955, 1975, 'true', 'Saigon', '西贡', 'certain')
att(RVN, 'ethnic_group', 'eth.vietnamese', 'ruling', 1955, 1975, 'true', 'Vietnamese (Kinh)', '越南人（京族）', 'certain')
att(RVN, 'language', 'lang.vietnamese', 'official', 1955, 1975, 'true', 'Vietnamese', '越南语', 'certain')
att(RVN, 'religion', 'rel.mahayana_buddhism', 'majority', 1955, 1975, 'true', 'No state religion; most people were Buddhists or followed folk religion, Catholics about a tenth but favoured under Diệm (share not measured)', '无国教；多数人信佛教或民间信仰，天主教徒约占十分之一而受吴廷琰偏重（比例未经统计）', 'probable')
# Khmer Republic
GOV(KHR, [(1970, 1972, MIL, 'Lon Nol\'s government of national salvation, run by the army with the National Assembly made a constituent assembly (1971)', '朗诺之救国政府，由军队主持，国民议会改为制宪议会（1971年）', 'probable'),
          (1972, 1975, 'gov.rep.semi_presidential', 'Constitution of 1972: an elected president beside a prime minister answerable to him (president-parliamentary subtype, v1.45: president only)', '1972年宪法：民选总统与对其负责之总理并立（总统—议会亚型，v1.45：仅列总统）', 'probable')])
att(KHR, 'capital', 'place.phnom_penh', 'seat', 1970, 1975, 'true', 'Phnom Penh', '金边', 'certain')
att(KHR, 'ethnic_group', 'eth.khmer', 'ruling', 1970, 1975, 'true', 'Khmer', '高棉', 'certain')
att(KHR, 'language', 'lang.khmer', 'official', 1970, 1975, 'true', 'Khmer', '高棉语', 'certain')
att(KHR, 'religion', 'rel.theravada_buddhism', 'official', 1970, 1975, 'true', 'Buddhism the state religion under the constitution of 1972', '1972年宪法定佛教为国教', 'probable')
# Democratic Kampuchea
att(DK, 'government_type', 'gov.party.communist', '', 1975, DK_END, 'true', 'Rule of the Communist Party of Kampuchea ("Angkar"), its existence announced only in 1977', '柬埔寨共产党（“组织”）之统治，其存在至1977年始公开', 'certain', 'enwiki;loc_cambodia')
att(DK, 'capital', 'place.phnom_penh', 'seat', 1975, 1979, 'true', 'Phnom Penh, emptied of its people' + ('' if A1 else '; from 1979 base areas on the Thai border'), '金边，居民被驱散' + ('' if A1 else '；1979年起为泰国边境之根据地'), 'certain')
att(DK, 'ideology', 'ideo.marxism_leninism', 'official', 1975, DK_END, 'true', 'The party\'s Marxism–Leninism with radical agrarian and Maoist features', '该党之马克思列宁主义，带激进农业与毛主义色彩', 'certain')
att(DK, 'ideology', 'ideo.state_atheism', 'official', 1975, 1979, 'false', 'Religion abolished: monks defrocked or killed, temples and mosques destroyed', '废除宗教：僧侣被迫还俗或遇害，寺院与清真寺被毁', 'certain')
att(DK, 'ethnic_group', 'eth.khmer', 'ruling', 1975, DK_END, 'true', 'Khmer; Vietnamese, Cham and Chinese minorities persecuted', '高棉；越南人、占族与华人少数民族受迫害', 'certain')
att(DK, 'language', 'lang.khmer', 'official', 1975, DK_END, 'true', 'Khmer', '高棉语', 'certain')
# Lao PDR
att(LPR, 'government_type', 'gov.party.communist', '', 1975, '', 'true', 'One-party state of the Lao People\'s Revolutionary Party', '老挝人民革命党之一党制国家', 'certain')
att(LPR, 'capital', 'place.vientiane', 'seat', 1975, '', 'true', 'Vientiane', '万象', 'certain')
att(LPR, 'ideology', 'ideo.marxism_leninism', 'official', 1975, '', 'true', 'Marxism–Leninism and Kaysone Phomvihane\'s thought', '马克思列宁主义与凯山·丰威汉思想', 'certain')
att(LPR, 'ethnic_group', 'eth.lao', 'ruling', 1975, '', 'true', 'Lao about 53% (2015 census), with many minorities in the party leadership', '佬族约占53%（2015年普查），党领导层中多少数民族', 'certain')
att(LPR, 'language', 'lang.lao', 'official', 1975, '', 'true', 'Lao', '老挝语', 'certain')
att(LPR, 'religion', 'rel.theravada_buddhism', 'majority', 1975, '', 'true', 'No state religion; Buddhists 65% at the 2015 census; Buddhism restricted after 1975 and accommodated from the late 1980s', '无国教；2015年普查佛教徒占65%；1975年后受限，1980年代末起获宽容', 'certain', share='65', share_year='2015')
# Socialist Republic of Vietnam
att(SRV, 'government_type', 'gov.party.communist', '', 1976, '', 'true', 'One-party state of the Communist Party of Vietnam', '越南共产党之一党制国家', 'certain')
att(SRV, 'capital', 'place.hanoi', 'seat', 1976, '', 'true', 'Hanoi', '河内', 'certain')
att(SRV, 'ideology', 'ideo.marxism_leninism', 'official', 1976, '', 'true', 'Marxism–Leninism and Hồ Chí Minh\'s thought', '马克思列宁主义与胡志明思想', 'certain')
att(SRV, 'ethnic_group', 'eth.vietnamese', 'ruling', 1976, '', 'true', 'Kinh 85% (2019 census)', '京族占85%（2019年普查）', 'certain')
att(SRV, 'language', 'lang.vietnamese', 'official', 1976, '', 'true', 'Vietnamese', '越南语', 'certain')
# Kingdom of Cambodia (1993–)
att(KOC, 'government_type', CMON, '', 1993, '', 'true', 'Constitutional monarchy with an elective throne under the constitution of 1993; the Cambodian People\'s Party dominant from 1997 and alone in parliament from 2018', '1993年宪法下王位选举之君主立宪制；柬埔寨人民党自1997年起主导，2018年起独占议会', 'certain', 'enwiki;loc_cambodia')
att(KOC, 'capital', 'place.phnom_penh', 'seat', 1993, '', 'true', 'Phnom Penh', '金边', 'certain')
att(KOC, 'ethnic_group', 'eth.khmer', 'ruling', 1993, '', 'true', 'Khmer about 95%', '高棉族约占95%', 'certain')
att(KOC, 'language', 'lang.khmer', 'official', 1993, '', 'true', 'Khmer', '高棉语', 'certain')
att(KOC, 'religion', 'rel.theravada_buddhism', 'official', 1993, '', 'true', 'Buddhism the state religion (constitution, art. 43); Buddhists 97% (2019 census)', '佛教为国教（宪法第43条）；佛教徒占97%（2019年普查）', 'certain')
# People's Republic of Kampuchea / State of Cambodia
att(PRK, 'government_type', 'gov.party.communist', '', 1979, 1989, 'false', 'One-party state of the Kampuchean People\'s Revolutionary Party under the constitution of 1981, with Vietnamese advisers', '1981年宪法下柬埔寨人民革命党之一党制国家，有越南顾问', 'certain', 'enwiki;loc_cambodia')
att(PRK, 'government_type', 'gov.party', '', 1989, PRK_END, 'true', 'The State of Cambodia: one-party rule continued under the amended constitution of 1989, which dropped the socialist economy; the party renamed itself Cambodian People\'s Party and dropped Marxism–Leninism (October 1991), and other parties were allowed under the Paris Agreements', '柬埔寨国：1989年修订之宪法放弃社会主义经济而一党统治延续；执政党更名柬埔寨人民党并放弃马克思列宁主义（1991年10月），依巴黎协定允许其他政党', 'probable', 'enwiki;countrystudy_cambodia_niu')
att(PRK, 'capital', 'place.phnom_penh', 'seat', 1979, PRK_END, 'true', 'Phnom Penh', '金边', 'certain')
att(PRK, 'ideology', 'ideo.marxism_leninism', 'official', 1979, 1991, 'true', 'Marxism–Leninism until the party congress of October 1991', '马克思列宁主义，至1991年10月党代会', 'certain')
att(PRK, 'ethnic_group', 'eth.khmer', 'ruling', 1979, PRK_END, 'true', 'Khmer', '高棉', 'certain')
att(PRK, 'language', 'lang.khmer', 'official', 1979, PRK_END, 'true', 'Khmer', '高棉语', 'certain')
att(PRK, 'religion', 'rel.theravada_buddhism', 'official', 1989, PRK_END, 'true', 'Buddhism restored as the state religion by the constitutional amendment of 1989 (tolerated under controls before)', '1989年修宪恢复佛教为国教（此前受管控之容许）', 'certain')

if not any(r['attribute'] == 'religion' and r['value_id'] == 'rel.vietnamese_folk_religion' for r in d.t['polity_attributes']):
    d.delete_term('religions', 'rel.vietnamese_folk_religion', reason='S145: unused once the legacy rows of the State of Vietnam and the Republic of Vietnam (wrongly "official") were replaced (V12)', source=W)

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
d.add_source('popdata_web', 'UN World Population Prospects 2024 series as republished by PopulationPyramid.net, Macrotrends and StatisticsTimes (Myanmar)', 'https://www.populationpyramid.net/myanmar/1962/', DATE,
             'Read through search extracts: Myanmar 22,704,719 (1962); 54,964,694 (2024, Macrotrends); 55.18 million projected for 1 July 2026 (StatisticsTimes, WPP 2024)')
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=W)
A_THA = ('Area: 513.1 thousand km² (CIA World Factbook); the wartime annexations of 1941–1946 not counted (§7b D4 a); one figure for every phase (D15). ', '面积：513.1千平方公里（CIA《世界概况》）；1941—1946年之战时兼并不计（§7b D4 a）；各阶段取同一数值（D15）。')
A_MMR = ('Area: 676.6 thousand km² (CIA World Factbook), the whole country as claimed; insurgent-held areas are not subtracted (no reliable extent; noted for Stage 3C). ', '面积：676.6千平方公里（CIA《世界概况》），按全国计；叛军控制区未扣除（无可靠范围；记入3C阶段）。')
A_VNM = ('Area: 331.2 thousand km² (CIA World Factbook). ', '面积：331.2千平方公里（CIA《世界概况》）。')
A_NVN = ('Area: 157.4 thousand km² (derived: Vietnam 331.2 less South Vietnam 173.8), the North of the 17th parallel; the army\'s administration of the south (1975–1976) is an occupation, not counted (§7b, R5). ', '面积：157.4千平方公里（推算：越南331.2减南越173.8），即北纬17度线以北；1975—1976年军队管辖南方属占领，不计（§7b，R5）。')
A_SVN = ('Area: 173.8 thousand km² (enwiki "South Vietnam"), south of the 17th parallel. ', '面积：173.8千平方公里（英文维基“南越”），北纬17度线以南。')
A_LAO = ('Area: 236.8 thousand km² (CIA World Factbook); the areas held by the Pathet Lao are not subtracted. ', '面积：236.8千平方公里（CIA《世界概况》）；巴特寮控制区未扣除。')
A_KHM = ('Area: 181.0 thousand km² (CIA World Factbook). ', '面积：181.0千平方公里（CIA《世界概况》）。')
U = 'un_wpp2024'
TABLE = {
    THA: {1932: (513.1, 'published', 'cia_wfb', 'certain', 17.44, 1947, 'published', W, 'probable', A_THA, 'Population: 17.44 million at the census of 1947.', '人口：1947年普查1744万。'),
          1947: (513.1, 'published', 'cia_wfb', 'certain', 24.87, 1958, 'published', W, 'probable', A_THA, 'Population: 24.87 million (1958, registered population, enwiki "Demographics of Thailand").', '人口：2487万（1958年，户籍人口，英文维基“泰国人口”）。'),
          1958: (513.1, 'published', 'cia_wfb', 'certain', 41.08, 1973, 'published', W, 'probable', A_THA, 'Population: 41.08 million (1973).', '人口：4108万（1973年）。'),
          1973: (513.1, 'published', 'cia_wfb', 'certain', 43.21, 1976, 'published', W, 'probable', A_THA, 'Population: 43.21 million (1976).', '人口：4321万（1976年）。'),
          1976: (513.1, 'published', 'cia_wfb', 'certain', 46.11, 1979, 'published', W, 'probable', A_THA, 'Population: 46.11 million (1979).', '人口：4611万（1979年）。'),
          1979: (513.1, 'published', 'cia_wfb', 'certain', 56.96, 1991, 'published', W, 'probable', A_THA, 'Population: 56.96 million (1991).', '人口：5696万（1991年）。'),
          1991: (513.1, 'published', 'cia_wfb', 'certain', 57.79, 1992, 'published', W, 'probable', A_THA, 'Population: 57.79 million (1992).', '人口：5779万（1992年）。'),
          1992: (513.1, 'published', 'cia_wfb', 'certain', 62.83, 2006, 'published', W, 'probable', A_THA, 'Population: 62.83 million (2006).', '人口：6283万（2006年）。'),
          2006: (513.1, 'published', 'cia_wfb', 'certain', 63.39, 2008, 'published', W, 'probable', A_THA, 'Population: 63.39 million (2008).', '人口：6339万（2008年）。'),
          2008: (513.1, 'published', 'cia_wfb', 'certain', 65.12, 2014, 'published', W, 'probable', A_THA, 'Population: 65.12 million (2014).', '人口：6512万（2014年）。'),
          2014: (513.1, 'published', 'cia_wfb', 'certain', 66.56, 2019, 'published', W, 'probable', A_THA, 'Population: 66.56 million (2019), the registered peak.', '人口：6656万（2019年），户籍人口之峰值。'),
          2019: (513.1, 'published', 'cia_wfb', 'certain', 66.19, 2020, 'published', W, 'probable', A_THA, 'Population: 66.19 million (2020); the peak of 2019 (66.56 million) falls in the shared boundary year and is kept on the previous phase (V29).', '人口：6619万（2020年）；2019年之峰值（6656万）在共有分界年，归前一阶段（V29）。')},
    MMR: {1948: (676.6, 'published', 'cia_wfb', 'certain', 22.70, 1962, 'published', 'popdata_web', 'probable', A_MMR, 'Population: 22.70 million (1962, UN WPP via PopulationPyramid.net); no full census between 1941 and 1973.', '人口：2270万（1962年，联合国《世界人口展望》经PopulationPyramid.net）；1941至1973年间无完整普查。'),
          1962: (676.6, 'published', 'cia_wfb', 'certain', 28.89, 1973, 'published', W, 'probable', A_MMR, 'Population: 28.89 million at the census of 1973, within 10% of the 30 million threshold, so a census figure (D11).', '人口：1973年普查2889万，距3000万门槛不足10%，故用普查数（D11）。'),
          1974: (676.6, 'published', 'cia_wfb', 'certain', 35.44, 1983, 'published', W, 'probable', A_MMR, 'Population: 35.44 million at the census of 1983 (the figure for 1988 was higher, about 39 million; the grade is the same).', '人口：1983年普查3544万（1988年更高，约3900万；等级不变）。'),
          1988: (676.6, 'published', 'cia_wfb', 'certain', 49.39, 2010, 'published', W, 'probable', A_MMR, 'Population: 49.39 million (2010, official estimate in enwiki "Demographics of Myanmar"; the census of 2014 counted 51.5 million).', '人口：4939万（2010年，英文维基“缅甸人口”所载官方估计；2014年普查5150万）。'),
          2011: (676.6, 'published', 'cia_wfb', 'certain', 54.10, 2019, 'published', W, 'probable', A_MMR, 'Population: 54.10 million (2019, official estimate).', '人口：5410万（2019年，官方估计）。'),
          2021: (676.6, 'published', 'cia_wfb', 'certain', 54.96, 2024, 'published', 'popdata_web', 'probable', A_MMR, 'Population: 54.96 million (2024, UN WPP 2024 via Macrotrends); the census of 2024, held only in part of the country, counted 51.3 million.', '人口：5496万（2024年，联合国《世界人口展望》2024经Macrotrends）；2024年普查仅在部分地区进行，计5130万。'),
          2026: (676.6, 'published', 'cia_wfb', 'certain', 55.18, 2026, 'published', 'popdata_web', 'probable', A_MMR, 'Population: 55.18 million (2026, UN WPP 2024 projection via StatisticsTimes).', '人口：5518万（2026年，联合国《世界人口展望》2024预测经StatisticsTimes）。')},
    DRV: {1945: (331.2, 'published', 'cia_wfb', 'probable', 25.0, 1945, 'estimate', W + ';' + U, 'probable', ('Area: 331.2 thousand km² (CIA World Factbook), the whole country held by the Viet Minh at the August Revolution (to late September 1945 in the south); later the DRV held the north and much of the centre. ', '面积：331.2千平方公里（CIA《世界概况》），八月革命时越盟据有全国（南方至1945年9月下旬）；其后越南民主共和国据有北部与中部大片地区。'),
                 'Population: about 25 million (1945, estimate from the UN figure of 28.0 million for 1950).', '人口：约2500万（1945年，据联合国1950年2800万推算）。'),
          1954: (157.4, 'derived', 'cia_wfb', 'probable', 18.6, 1965, 'estimate', W, 'probable', A_NVN, 'Population: about 18.6 million (1965, interpolated between the northern censuses of 1960, 15.9 million, and 1974, 23.8 million).', '人口：约1860万（1965年，据北方1960年普查1590万与1974年普查2380万推算）。'),
          1965: (157.4, 'derived', 'cia_wfb', 'probable', 23.78, 1974, 'published', W, 'probable', A_NVN, 'Population: 23.78 million at the northern census of 1974.', '人口：1974年北方普查2378万。')},
    SRV: {1976: (331.2, 'published', 'cia_wfb', 'certain', 60.31, 1985, 'published', U, 'certain', A_VNM, 'Population: 60.31 million (1985, UN WPP 2024 in enwiki "Demographics of Vietnam").', '人口：6031万（1985年，联合国《世界人口展望》2024，载英文维基“越南人口”）。'),
          1986: (331.2, 'published', 'cia_wfb', 'certain', 102.3, 2025, 'published', W, 'probable', A_VNM, 'Population: 102.3 million (2025, General Statistics Office); within 10% of the 100 million threshold, so a published figure (D11): 100.3 million in 2023.', '人口：1亿230万（2025年，统计总局）；距1亿门槛不足10%，故用公布数据（D11）：2023年1亿30万。')},
    SOV: {1954: (173.8, 'published', W, 'probable', 12.0, 1955, 'estimate', W, 'probable', A_SVN, 'Population: about 12 million (1955, estimate, with the refugees from the North).', '人口：约1200万（1955年，估计，含北方难民）。')},
    RVN: {1955: (173.8, 'published', W, 'probable', 15.3, 1963, 'estimate', W, 'probable', A_SVN, 'Population: about 15.3 million (1963, estimate).', '人口：约1530万（1963年，估计）。'),
          1963: (173.8, 'published', W, 'probable', 16.5, 1967, 'estimate', W, 'probable', A_SVN, 'Population: about 16.5 million (1967, estimate).', '人口：约1650万（1967年，估计）。'),
          1967: (173.8, 'published', W, 'probable', 19.58, 1974, 'published', W, 'probable', A_SVN, 'Population: 19.58 million (1974 estimate, enwiki "South Vietnam").', '人口：1958万（1974年估计，英文维基“南越”）。')},
    LAK: {1953: (236.8, 'published', 'cia_wfb', 'certain', 2.2, 1962, 'estimate', U, 'probable', A_LAO, 'Population: about 2.2 million (1962, estimate on the UN series).', '人口：约220万（1962年，据联合国序列估计）。'),
          1962: (236.8, 'published', 'cia_wfb', 'certain', 2.89, 1975, 'published', U, 'probable', A_LAO, 'Population: 2.89 million (the UN figure for 1976, the nearest year read, taken for 1975; within 10% of the 3 million threshold, so a published figure, D11).', '人口：289万（联合国1976年数，所读最接近之年份，作1975年；距300万门槛不足10%，故用公布数据，D11）。')},
    LPR: {1975: (236.8, 'published', 'cia_wfb', 'certain', 3.62, 1985, 'published', U, 'certain', ('Area: 236.8 thousand km² (CIA World Factbook). ', '面积：236.8千平方公里（CIA《世界概况》）。'), 'Population: 3.62 million (1985, UN).', '人口：362万（1985年，联合国）。'),
          1986: (236.8, 'published', 'cia_wfb', 'certain', 7.65, 2024, 'published', U, 'certain', ('Area: 236.8 thousand km² (CIA World Factbook). ', '面积：236.8千平方公里（CIA《世界概况》）。'), 'Population: 7.65 million (2024, UN WPP 2024).', '人口：765万（2024年，联合国《世界人口展望》2024）。')},
    KHS: {1953: (181.0, 'published', 'cia_wfb', 'certain', 6.71, 1970, 'published', U, 'certain', A_KHM, 'Population: 6.71 million (1970, UN WPP 2024).', '人口：671万（1970年，联合国《世界人口展望》2024）。')},
    KHR: {1970: (181.0, 'published', 'cia_wfb', 'probable', 6.77, 1972, 'published', U, 'certain', ('Area: 181.0 thousand km² at the start (CIA World Factbook); by 1972 the government held little more than the towns and the west. ', '面积：初期181.0千平方公里（CIA《世界概况》）；至1972年政府仅据城镇与西部。'), 'Population: 6.77 million (1972, UN WPP 2024).', '人口：677万（1972年，联合国《世界人口展望》2024）。'),
          1972: (60.0, 'estimate', W, 'disputed', 6.91, 1974, 'published', U, 'probable', ('Area: about 60 thousand km² (estimate: Phnom Penh, the provincial towns, the Mekong corridor and the north-west held by the government in 1972–1973). ', '面积：约60千平方公里（估计：1972—1973年政府所据之金边、各省城、湄公河走廊与西北）。'), 'Population: 6.91 million (1974, UN, for the whole country; most of it lived in the government zone and its refugee-swollen towns).', '人口：691万（1974年，联合国，全国；多数居于政府区及难民涌入之城镇）。')},
    DK: {1975: (181.0, 'published', 'cia_wfb', 'certain', 6.73, 1975, 'published', U, 'certain', A_KHM, 'Population: 6.73 million (1975, UN WPP 2024), falling to about 6.05 million by 1979.', '人口：673万（1975年，联合国《世界人口展望》2024），至1979年降至约605万。'),
         1979: (15.0, 'estimate', W, 'disputed', 0.25, 1980, 'estimate', W, 'disputed', ('Area: about 15 thousand km² (estimate: the Khmer Rouge base areas along the Thai border, S145 D1 b). ', '面积：约15千平方公里（估计：泰国边境之红色高棉根据地，S145 D1 b）。'), 'Population: about 0.25 million (estimate: people in the base areas and the Khmer Rouge camps).', '人口：约25万（估计：根据地与红色高棉营地之人口）。')},
    PRK: {1979: (181.0, 'published', 'cia_wfb', 'certain', 8.57, 1989, 'published', U, 'certain', ('Area: 181.0 thousand km² (CIA World Factbook), less the Khmer Rouge and resistance base areas on the Thai border (not measured). ', '面积：181.0千平方公里（CIA《世界概况》），减去泰国边境之红色高棉与抵抗力量根据地（未测）。'), 'Population: 8.57 million (1989, UN WPP 2024).', '人口：857万（1989年，联合国《世界人口展望》2024）。'),
          1989: (181.0, 'published', 'cia_wfb', 'certain', 9.8 if A2 else 10.24, 1992 if A2 else 1993, 'estimate' if A2 else 'published', U, 'probable', ('Area: 181.0 thousand km² (CIA World Factbook). ', '面积：181.0千平方公里（CIA《世界概况》）。'),
                 ('Population: about 9.8 million (1992, interpolated between the UN figures of 8.91 million in 1990 and 10.24 million in 1993); within 10% of the 10 million threshold with no published figure for 1992 (D11: noted).' if A2 else 'Population: 10.24 million (1993, UN WPP 2024), within 10% of the 10 million threshold (a published figure, D11).'),
                 ('人口：约980万（1992年，据联合国1990年891万与1993年1024万推算）；距1000万门槛不足10%而无1992年之公布数据（D11：已注明）。' if A2 else '人口：1024万（1993年，联合国《世界人口展望》2024），距1000万门槛不足10%（公布数据，D11）。'))},
    KOC: {1993: (181.0, 'published', 'cia_wfb', 'certain', 11.43, 1997, 'published', U, 'certain', A_KHM, 'Population: 11.43 million (1997, UN WPP 2024).', '人口：1143万（1997年，联合国《世界人口展望》2024）。'),
          1997: (181.0, 'published', 'cia_wfb', 'certain', 15.83, 2017, 'published', U, 'certain', A_KHM, 'Population: 15.83 million (2017, UN WPP 2024).', '人口：1583万（2017年，联合国《世界人口展望》2024）。'),
          2017: (181.0, 'published', 'cia_wfb', 'certain', 16.59, 2021, 'published', U, 'certain', A_KHM, 'Population: 16.59 million (2021, UN WPP 2024, the latest year read).', '人口：1659万（2021年，联合国《世界人口展望》2024，所读最新年份）。')}}
if not A3:
    TABLE[MMR][2021] = TABLE[MMR][2026]
for pid in B11:
    for sid, s, e in ph_rows(pid):
        a, am, asrc, acert, p, py, pm, psrc, pcert, (aen, azh), pen, pzh = TABLE[pid][s]
        M(sid, a, s, am, asrc, acert, p, py, pm, psrc, pcert, aen + pen, azh + pzh)
for pid in B11:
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
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e if e != '' else 2026):
            continue
        if mark and not _ok_mark(pid, mark, s, e if e != '' else 2026):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B11 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EN = ' The enwiki name.'
ENZ = '英文维基名称。'
E = {}
# Thailand
E['coup47'] = ev('1947 Thai coup d\'état', '1947年泰国政变', 'evt.coup', 1947, 1947, [(THA, 'party', 'phase')],
   'Army officers under Phin Choonhavan overthrew Thawan\'s government (8 November 1947), installed Khuang and returned Phibun to power in April 1948, ending the People\'s Party era (enwiki).' + EN,
   '屏·春哈旺领导之军官推翻他旺政府（1947年11月8日），扶植宽，并于1948年4月使銮披汶复出，民党时代终结（英文维基）。' + ENZ, start_month='11', start_day='8')
E['ftwar'] = ev('Franco-Thai War', '法泰战争', 'evt.war', 1940, 1941, [(THA, 'party', ''), (FR3, 'party', ''), (JPN, 'party', '')],
   'Thailand fought Vichy French Indochina (October 1940 – January 1941); the Japanese-mediated Tokyo treaty (May 1941) gave it western Cambodia and the Lao right-bank provinces, returned in 1946 (enwiki).' + EN,
   '泰国与维希法属印度支那交战（1940年10月—1941年1月）；日本调停之东京条约（1941年5月）予其柬埔寨西部与老挝湄公河右岸诸省，1946年归还（英文维基）。' + ENZ)
E['thww2'] = ev('Thailand in World War II', '第二次世界大战中的泰国', 'evt.war', 1941, 1945, [(THA, 'party', ''), (JPN, 'party', ''), (UK, 'party', ''), (USA, 'party', '')],
   'After the Japanese invasion of 8 December 1941 Phibun allied Thailand with Japan and declared war on Britain and the United States (January 1942), while the Free Thai movement worked with the Allies; the declaration was repudiated in August 1945 (enwiki).' + EN,
   '1941年12月8日日本入侵后，銮披汶与日本结盟并对英美宣战（1942年1月），自由泰运动则与盟国合作；1945年8月宣布宣战无效（英文维基）。' + ENZ)
E['oct73'] = ev('1973 Thai popular uprising', '1973年泰国民众起义', 'evt.revolution', 1973, 1973, [(THA, 'party', 'phase')],
   'Student-led demonstrations for a constitution ended in bloodshed on 14 October 1973; Thanom, Praphas and Narong left the country and the king appointed Sanya as prime minister (enwiki).' + EN,
   '学生领导之争取宪法示威于1973年10月14日以流血告终；他侬、巴博与那隆出国，国王任命三亚为总理（英文维基）。' + ENZ, start_month='10', start_day='14')
E['oct76'] = ev('6 October 1976 massacre', '1976年10月6日屠杀', 'evt.coup', 1976, 1976, [(THA, 'party', 'phase')],
   'Police and right-wing militias attacked students at Thammasat University, killing dozens; the same evening the National Administrative Reform Council seized power (enwiki).' + EN,
   '警察与右翼民兵攻击法政大学学生，数十人遇害；当晚国家行政改革委员会夺取政权（英文维基）。' + ENZ, start_month='10', start_day='6')
E['cpt'] = ev('Communist insurgency in Thailand', '泰国共产党叛乱', 'evt.civil_war', 1965, 1983, [(THA, 'affected', '')],
   'The Communist Party of Thailand\'s armed struggle (from 1965), strongest after 1976, ended by Prem\'s amnesty order 66/2523 (1980) and mass surrenders by 1983 (enwiki).' + EN,
   '泰国共产党之武装斗争（1965年起），1976年后最盛，因炳之第66/2523号大赦令（1980年）与至1983年之大规模投降而结束（英文维基）。' + ENZ)
E['may92'] = ev('Black May (1992)', '黑色五月（1992年）', 'evt.revolt', 1992, 1992, [(THA, 'party', 'phase')],
   'Mass protests against Suchinda\'s premiership were suppressed by the army (17–20 May 1992); after the king\'s intervention Suchinda resigned and elected government returned (enwiki).' + EN,
   '反对素金达出任总理之大规模抗议遭军队镇压（1992年5月17—20日）；国王干预后素金达辞职，民选政府恢复（英文维基）。' + ENZ, start_month='5', start_day='17')
E['coup06'] = ev('2006 Thai coup d\'état', '2006年泰国政变', 'evt.coup', 2006, 2006, [(THA, 'party', 'phase')],
   'The army under Sonthi Boonyaratglin overthrew Thaksin Shinawatra while he was in New York (19 September 2006) (enwiki).' + EN,
   '颂提·汶雅叻格林领导之军队趁他信·西那瓦在纽约之际将其推翻（2006年9月19日）（英文维基）。' + ENZ, start_month='9', start_day='19')
E['coup14'] = ev('2014 Thai coup d\'état', '2014年泰国政变', 'evt.coup', 2014, 2014, [(THA, 'party', 'phase')],
   'After months of protests the army under Prayut Chan-o-cha declared martial law and seized power (22 May 2014), forming the National Council for Peace and Order (enwiki).' + EN,
   '数月抗议之后，巴育·占奥差领导之军队宣布戒严并夺取政权（2014年5月22日），成立全国维持和平秩序委员会（英文维基）。' + ENZ, start_month='5', start_day='22')
E['flood11'] = ev('2011 Thailand floods', '2011年泰国洪灾', 'evt.natural_disaster', 2011, 2011, [(THA, 'affected', '')],
   'Monsoon floods from July to January inundated much of the central plain and Bangkok\'s outskirts, killing over 800 people and closing industrial estates; damage about 46 billion US dollars (enwiki).' + EN,
   '7月至翌年1月之季风洪水淹没中部平原大片地区与曼谷郊区，800余人遇难，工业区停产；损失约460亿美元（英文维基）。' + ENZ)
E['khborder25'] = ev('2025 Cambodia–Thailand border conflict', '2025年柬泰边境冲突', 'evt.war', 2025, 2025, [(THA, 'party', ''), (KOC, 'party', '')],
   'Fighting along the disputed border near the Ta Muen and Preah Vihear temples (24–28 July 2025), with artillery, rockets and Thai air strikes, ended by a ceasefire brokered at Putrajaya; tens of thousands displaced (enwiki).' + EN,
   '于达孟与柏威夏诸寺附近之争议边界交战（2025年7月24—28日），动用火炮、火箭与泰国空袭，经布城斡旋停火；数万人流离（英文维基）。' + ENZ, start_month='7', start_day='24')
# Myanmar
E['mmr_ind'] = ev('Independence of Burma', '缅甸独立', 'evt.independence', 1948, 1948, [(MMR, 'party', 'start'), (UK, 'party', '')],
   'Burma left British rule outside the Commonwealth at 4:20 a.m. on 4 January 1948 under the Burma Independence Act 1947, after the assassination of Aung San (July 1947) (enwiki "Burma Independence Act 1947"). Named by its content.',
   '1948年1月4日凌晨4时20分，依1947年缅甸独立法脱离英国统治而不入英联邦，此前昂山遇刺（1947年7月）（英文维基“1947年缅甸独立法”）。按内容命名。', start_month='1', start_day='4')
E['mmr_conf'] = ev('Internal conflict in Myanmar', '缅甸内战', 'evt.civil_war', 1948, '', [(MMR, 'affected', '')],
   'Insurgencies of the Communist Party of Burma, the Karen National Union and other ethnic armies from 1948, the world\'s longest-running civil war, renewed on a national scale after the coup of 2021 (enwiki).' + EN,
   '自1948年起缅甸共产党、克伦民族联盟与其他民族武装之叛乱，为世界上持续最久之内战，2021年政变后于全国范围再起（英文维基）。' + ENZ)
E['coup62'] = ev('1962 Burmese coup d\'état', '1962年缅甸政变', 'evt.coup', 1962, 1962, [(MMR, 'party', 'phase')],
   'General Ne Win seized power on 2 March 1962, arresting U Nu and the president, and set up the Revolutionary Council (enwiki).' + EN,
   '奈温将军于1962年3月2日夺权，逮捕吴努与总统，成立革命委员会（英文维基）。' + ENZ, start_month='3', start_day='2')
E['8888'] = ev('8888 Uprising', '8888民主运动', 'evt.revolution', 1988, 1988, [(MMR, 'party', 'phase')],
   'Nationwide protests against the BSPP regime, peaking on 8 August 1988, were crushed when the army seized power as the State Law and Order Restoration Council (18 September 1988) (enwiki).' + EN,
   '反对社会主义纲领党政权之全国抗议于1988年8月8日达到高潮，军队以国家恢复法律和秩序委员会之名夺权（1988年9月18日）而将其镇压（英文维基）。' + ENZ, start_month='8', start_day='8')
E['nargis'] = ev('Cyclone Nargis', '纳尔吉斯气旋', 'evt.natural_disaster', 2008, 2008, [(MMR, 'affected', '')],
   'The cyclone struck the Irrawaddy delta on 2–3 May 2008, killing about 138,000 people; the junta at first restricted foreign aid and held its constitutional referendum days later (enwiki).' + EN,
   '该气旋于2008年5月2—3日袭击伊洛瓦底江三角洲，约13.8万人罹难；军政府起初限制外援，数日后仍举行宪法公投（英文维基）。' + ENZ, start_month='5', start_day='2')
E['coup21'] = ev('2021 Myanmar coup d\'état', '2021年缅甸政变', 'evt.coup', 2021, 2021, [(MMR, 'party', 'phase')],
   'On 1 February 2021, the day the new parliament was to meet, the army detained Aung San Suu Kyi and President Win Myint and handed power to Min Aung Hlaing (enwiki).' + EN,
   '2021年2月1日新议会开幕之日，军队拘押昂山素季与总统温敏，将权力交予敏昂莱（英文维基）。' + ENZ, start_month='2', start_day='1')
E['mmrcw'] = ev('Myanmar civil war (2021–present)', '缅甸内战（2021年至今）', 'evt.civil_war', 2021, '', [(MMR, 'affected', '')],
   'The war of the People\'s Defence Forces of the National Unity Government and the ethnic armies against the junta; the Three Brotherhood Alliance\'s Operation 1027 (October 2023) took much of the north-east (enwiki).' + EN,
   '民族团结政府之人民防卫军与民族武装对军政府之战；三兄弟联盟之“1027行动”（2023年10月）夺取东北部大片地区（英文维基）。' + ENZ)
E['quake25'] = ev('2025 Myanmar earthquake', '2025年缅甸地震', 'evt.natural_disaster', 2025, 2025, [(MMR, 'affected', ''), (THA, 'affected', '')],
   'A magnitude 7.7 earthquake on the Sagaing Fault near Mandalay (28 March 2025) killed over 3,700 people in Myanmar and toppled a tower under construction in Bangkok (enwiki).' + EN,
   '实皆断层曼德勒附近之7.7级地震（2025年3月28日）在缅甸致3,700余人罹难，并震塌曼谷一座在建大楼（英文维基）。' + ENZ, start_month='3', start_day='28')
E['augrev'] = ev('August Revolution', '八月革命', 'evt.revolution', 1945, 1945, [(DRV, 'party', 'start'), (JPN, 'affected', '')],
   'The Viet Minh took power across Vietnam after Japan\'s surrender (14–25 August 1945); Bảo Đại abdicated and Hồ Chí Minh proclaimed the Democratic Republic of Vietnam on 2 September 1945 (enwiki).' + EN,
   '日本投降后越盟于全国夺取政权（1945年8月14—25日）；保大逊位，胡志明于1945年9月2日宣布成立越南民主共和国（英文维基）。' + ENZ, start_month='8', start_day='14')
E['fiw'] = ev('First Indochina War', '第一次印度支那战争', 'evt.war', 1946, 1954, [(DRV, 'party', ''), (FR4, 'party', ''), (LAK, 'party', ''), (KHS, 'affected', '')],
   'The war of the Viet Minh against the French Union forces from the attack on Hanoi (19 December 1946) to the fall of Điện Biên Phủ (7 May 1954) (enwiki).' + EN,
   '自河内之战（1946年12月19日）至奠边府陷落（1954年5月7日）越盟对法兰西联邦军队之战（英文维基）。' + ENZ)
E['geneva54'] = ev('1954 Geneva Conference', '1954年日内瓦会议', 'evt.treaty', 1954, 1954, [(DRV, 'party', 'phase'), (SOV, 'party', ''), (LAK, 'party', ''), (KHS, 'party', ''), (FR4, 'party', ''), (PRC, 'party', ''), (UK, 'party', ''), (USA, 'party', '')],
   'The agreements of 20–21 July 1954 ended the war, divided Vietnam at the 17th parallel pending elections in 1956, and recognised the independence of Laos and Cambodia (enwiki).' + EN,
   '1954年7月20—21日之协定结束战争，以北纬17度线划分越南，待1956年选举，并承认老挝与柬埔寨之独立（英文维基）。' + ENZ, start_month='7', start_day='20')
E['landref'] = ev('Land reform in North Vietnam', '北越土地改革', 'evt.reform', 1953, 1956, [(DRV, 'party', '')],
   'The campaign redistributed land and executed thousands of "landlords" before the party admitted errors and ran a rectification (1956) (enwiki).' + EN,
   '该运动重新分配土地并处决数千“地主”，其后党承认错误并进行纠偏（1956年）（英文维基）。' + ENZ)
E['vnwar'] = ev('Vietnam War', '越南战争', 'evt.war', 1955, 1975, [(DRV, 'party', ''), (RVN, 'party', ''), (USA, 'party', ''), (THA, 'party', ''), (LAK, 'affected', ''), (KHS, 'affected', ''), (KHR, 'party', '')],
   'The war of North Vietnam and the Viet Cong against South Vietnam and its allies, chiefly the United States (American combat troops 1965–1973), ending with the fall of Saigon (enwiki).' + EN,
   '北越与越共对南越及其盟国（主要为美国，美军战斗部队1965—1973年）之战，以西贡陷落告终（英文维基）。' + ENZ)
E['rolling'] = ev('Operation Rolling Thunder', '滚雷行动', 'evt.battle', 1965, 1968, [(DRV, 'affected', 'phase'), (USA, 'party', ''), (RVN, 'party', '')],
   'The sustained American bombing of North Vietnam (2 March 1965 – 2 November 1968), with the landing of US Marines at Đà Nẵng (8 March 1965) marking the start of the American war (enwiki).' + EN,
   '美国对北越之持续轰炸（1965年3月2日—1968年11月2日），连同美国海军陆战队于岘港登陆（1965年3月8日），标志抗美战争之开始（英文维基）。' + ENZ, start_month='3', start_day='2')
E['tet'] = ev('Tet Offensive', '春节攻势', 'evt.battle', 1968, 1968, [(DRV, 'party', ''), (RVN, 'affected', ''), (USA, 'party', '')],
   'Coordinated attacks on the cities of South Vietnam from 30 January 1968, a military defeat for the communists but a turning point in American opinion (enwiki).' + EN,
   '1968年1月30日起对南越诸城之协同进攻，共方军事上失利，然为美国舆论之转折点（英文维基）。' + ENZ, start_month='1', start_day='30')
E['paris73'] = ev('Paris Peace Accords', '巴黎和平协约', 'evt.treaty', 1973, 1973, [(DRV, 'party', ''), (RVN, 'party', ''), (USA, 'party', '')],
   'Signed on 27 January 1973; American forces withdrew by March 1973 while the war between the Vietnamese sides continued (enwiki).' + EN,
   '1973年1月27日签订；美军于1973年3月前撤出，越南双方之战事则持续（英文维基）。' + ENZ, start_month='1', start_day='27')
E['saigon'] = ev('Fall of Saigon', '西贡陷落', 'evt.siege', 1975, 1975, [(RVN, 'affected', 'end'), (DRV, 'party', '')],
   'North Vietnamese forces entered Saigon on 30 April 1975 and Dương Văn Minh surrendered unconditionally (enwiki).' + EN,
   '1975年4月30日北越军队进入西贡，杨文明无条件投降（英文维基）。' + ENZ, start_month='4', start_day='30')
E['reunif'] = ev('Reunification of Vietnam', '越南统一', 'evt.unification', 1976, 1976, [(DRV, 'party', 'end'), (SRV, 'party', 'start')],
   'The National Assembly elected in April 1976 proclaimed the Socialist Republic of Vietnam on 2 July 1976, ending the DRV and the PRG (enwiki "Reunification Day", "Vietnam"). Named by its content.',
   '1976年4月选出之国会于1976年7月2日宣布成立越南社会主义共和国，越南民主共和国与临时革命政府终（英文维基“统一日”“越南”）。按内容命名。', start_month='7', start_day='2')
E['cvwar'] = ev('Cambodian–Vietnamese War', '柬越战争', 'evt.war', 1978, 1989, [(SRV, 'party', ''), (DK, 'party', 'end'), (PRK, 'party', 'start')],
   'Vietnam invaded Democratic Kampuchea on 25 December 1978, took Phnom Penh on 7 January 1979 and occupied Cambodia until September 1989 (enwiki).' + EN,
   '越南于1978年12月25日入侵民主柬埔寨，1979年1月7日攻占金边，占领柬埔寨至1989年9月（英文维基）。' + ENZ, src='enwiki;globalsecurity_prk', start_month='12', start_day='25')
E['sinovn'] = ev('Sino-Vietnamese War', '中越战争', 'evt.war', 1979, 1979, [(SRV, 'party', ''), (PRC, 'party', '')],
   'China invaded northern Vietnam (17 February – 16 March 1979) in retaliation for the invasion of Cambodia, then withdrew; border clashes continued into the 1980s (enwiki).' + EN,
   '中国为报复越南入侵柬埔寨而进攻越南北部（1979年2月17日—3月16日），其后撤军；边境冲突延续至1980年代（英文维基）。' + ENZ, start_month='2', start_day='17')
E['doimoi'] = ev('Đổi Mới', '革新开放', 'evt.reform', 1986, 1986, [(SRV, 'party', 'phase')],
   'The economic reforms launched by the Sixth Congress of the Communist Party of Vietnam (15–18 December 1986): a "socialist-oriented market economy" (enwiki).' + EN,
   '越南共产党第六次全国代表大会（1986年12月15—18日）发起之经济改革：“社会主义定向之市场经济”（英文维基）。' + ENZ, start_month='12', start_day='15')
E['vnus95'] = ev('Normalisation of Vietnam–United States relations', '越美关系正常化', 'evt.treaty', 1995, 1995, [(SRV, 'party', ''), (USA, 'party', '')],
   'Announced on 11 July 1995 after the lifting of the embargo (1994); Vietnam joined ASEAN on 28 July 1995 (enwiki "Vietnam–United States relations"). Named by its content.',
   '于1995年7月11日宣布，此前禁运已解除（1994年）；越南于1995年7月28日加入东盟（英文维基“越美关系”）。按内容命名。', start_month='7', start_day='11')
# Laos
E['lao53'] = ev('Franco-Lao Treaty of Amity and Association', '法老友好与联系条约', 'evt.independence', 1953, 1953, [(LAK, 'party', 'start'), (FR4, 'party', '')],
   'Signed on 22 October 1953, transferring the remaining French powers to the Royal Lao Government (enwiki "Kingdom of Laos"). Named by its content.',
   '1953年10月22日签订，将法国剩余之权力移交老挝王国政府（英文维基“老挝王国”）。按内容命名。', start_month='10', start_day='22')
E['laocw'] = ev('Laotian Civil War', '老挝内战', 'evt.civil_war', 1959, 1975, [(LAK, 'party', ''), (DRV, 'party', ''), (USA, 'party', ''), (THA, 'party', '')],
   'The war between the royal government and the Pathet Lao backed by North Vietnam, with neutralists between them, and the CIA\'s "secret war"; the US dropped over two million tons of bombs on Laos (enwiki).' + EN,
   '王国政府与北越支持之巴特寮之战，中立派居间，兼中情局之“秘密战争”；美国在老挝投弹逾200万吨（英文维基）。' + ENZ)
E['geneva62'] = ev('International Agreement on the Neutrality of Laos', '关于老挝中立的国际协定', 'evt.treaty', 1962, 1962, [(LAK, 'party', 'phase'), (DRV, 'party', ''), (RVN, 'party', ''), (KHS, 'party', ''), (THA, 'party', ''), (USA, 'party', ''), (PRC, 'party', ''), (UK, 'party', '')],
   'Signed at Geneva on 23 July 1962 by fourteen states; it recognised a tripartite coalition under Souvanna Phouma and the neutrality of Laos (enwiki).' + EN,
   '1962年7月23日十四国于日内瓦签订；承认梭发那·富马领导之三方联合政府与老挝之中立（英文维基）。' + ENZ, start_month='7', start_day='23')
E['laopdr'] = ev('Proclamation of the Lao People\'s Democratic Republic', '老挝人民民主共和国成立', 'evt.revolution', 1975, 1975, [(LAK, 'affected', 'end'), (LPR, 'party', 'start')],
   'King Savang Vatthana abdicated and the National Congress of People\'s Representatives proclaimed the republic on 2 December 1975 (enwiki "Laos"). Named by its content.',
   '国王萨旺·瓦达纳逊位，全国人民代表大会于1975年12月2日宣布成立共和国（英文维基“老挝”）。按内容命名。', start_month='12', start_day='2')
E['nem'] = ev('New Economic Mechanism (Laos)', '新经济机制（老挝）', 'evt.reform', 1986, 1986, [(LPR, 'party', 'phase')],
   'Market reforms adopted at the Fourth Congress of the LPRP (November 1986): an end to collectivisation, private enterprise and foreign investment (enwiki "Economy of Laos"). Named by its content.',
   '老挝人民革命党第四次代表大会（1986年11月）通过之市场改革：终止合作化，允许私营企业与外国投资（英文维基“老挝经济”）。按内容命名。', start_month='11')
E['khind'] = ev('Cambodian independence (1953)', '柬埔寨独立（1953年）', 'evt.independence', 1953, 1953, [(KHS, 'party', 'start'), (FR4, 'party', '')],
   'After Sihanouk\'s "royal crusade", France transferred the remaining military and judicial powers; independence was celebrated on 9 November 1953 (enwiki "Kingdom of Cambodia (1953–1970)"). Named by its content.',
   '经西哈努克之“王家十字军”，法国移交剩余之军事与司法权力；1953年11月9日庆祝独立（英文维基“柬埔寨王国（1953—1970年）”）。按内容命名。', start_month='11', start_day='9')
E['khaid63'] = ev('Cambodia\'s rejection of American aid (1963)', '柬埔寨拒绝美援（1963年）', 'evt.reform', 1963, 1963, [(KHS, 'party', 'phase'), (USA, 'party', '')],
   'In November 1963 Sihanouk renounced all American aid and nationalised banks and foreign trade; relations with the United States were broken in May 1965 (enwiki "Kingdom of Cambodia (1953–1970)"; LoC country study). Named by its content.',
   '1963年11月西哈努克放弃全部美援，将银行与对外贸易国有化；1965年5月与美国断交（英文维基“柬埔寨王国（1953—1970年）”；美国国会图书馆国别研究）。按内容命名。', src='enwiki;loc_cambodia', start_month='11')
E['khcw'] = ev('Cambodian Civil War', '柬埔寨内战', 'evt.civil_war', 1967, 1975, [(KHS, 'affected', ''), (KHR, 'party', 'end'), (DK, 'party', 'start'), (DRV, 'party', ''), (USA, 'party', '')],
   'From the Samlaut uprising (1967) the war of the Khmer Rouge, backed by North Vietnam, against the kingdom and from 1970 the Khmer Republic, ending with the fall of Phnom Penh on 17 April 1975 (enwiki).' + EN,
   '自三洛起义（1967年）起，北越支持之红色高棉对王国及1970年起之高棉共和国之战，以1975年4月17日金边陷落告终（英文维基）。' + ENZ)
E['coup70'] = ev('1970 Cambodian coup d\'état', '1970年柬埔寨政变', 'evt.coup', 1970, 1970, [(KHS, 'affected', ''), (KHR, 'party', '')],
   'The National Assembly deposed Sihanouk as chief of state on 18 March 1970, while he was abroad; Lon Nol\'s government proclaimed the Khmer Republic on 9 October 1970 (enwiki).' + EN,
   '1970年3月18日国民议会趁西哈努克出国废黜其国家元首之位；朗诺政府于1970年10月9日宣布高棉共和国（英文维基）。' + ENZ, start_month='3', start_day='18')
E['genocide'] = ev('Cambodian genocide', '柬埔寨种族灭绝', 'evt.revolution', 1975, 1979, [(DK, 'party', '')],
   'The killing, forced labour and starvation of about 1.5 to 2 million people, a quarter of the population, by the Khmer Rouge regime (enwiki).' + EN,
   '红色高棉政权以屠杀、强迫劳动与饥馑致约150万至200万人死亡，为人口之四分之一（英文维基）。' + ENZ)
E['paris91'] = ev('1991 Paris Peace Agreements', '1991年巴黎和平协定', 'evt.treaty', 1991, 1991, [(PRK, 'party', ''), (SRV, 'party', ''), (THA, 'party', ''), (LPR, 'party', ''), (PRC, 'party', ''), (USA, 'party', ''), (UK, 'party', '')],
   'Signed on 23 October 1991 by the four Cambodian factions and eighteen states: the Supreme National Council embodied Cambodian sovereignty, and UNTAC was to run elections and control key ministries (enwiki).' + EN,
   '1991年10月23日由柬埔寨四派与十八国签订：最高民族委员会体现柬埔寨主权，UNTAC负责选举并控制要害部门（英文维基）。' + ENZ, start_month='10', start_day='23')
E['khcon93'] = ev('Constitution of Cambodia (1993)', '柬埔寨宪法（1993年）', 'evt.constitution', 1993, 1993, [(PRK, 'affected', 'end'), (KOC, 'party', 'start')],
   'Adopted by the Constituent Assembly elected in May 1993 and promulgated on 24 September 1993, restoring the monarchy with Sihanouk as king (enwiki "Constitution of Cambodia"). Named by its content.',
   '由1993年5月选出之制宪议会通过，1993年9月24日颁布，恢复君主制，以西哈努克为国王（英文维基“柬埔寨宪法”）。按内容命名。', start_month='9', start_day='24')
E['july97'] = ev('1997 clashes in Cambodia', '1997年柬埔寨冲突', 'evt.coup', 1997, 1997, [(KOC, 'party', 'phase')],
   'Fighting in Phnom Penh (5–6 July 1997) between Hun Sen\'s and Ranariddh\'s forces ousted the first prime minister; Ung Huot replaced him (enwiki "1997 clashes in Cambodia").' + EN,
   '洪森与拉那烈之部队于金边交战（1997年7月5—6日），第一首相被逐；翁霍继任（英文维基“1997年柬埔寨冲突”）。' + ENZ, start_month='7', start_day='5')
E['krend'] = ev('End of the Khmer Rouge insurgency', '红色高棉叛乱之终结', 'evt.civil_war', 1996, 1999, [(KOC, 'party', '')],
   'Ieng Sary\'s defection with Pailin (1996), Pol Pot\'s death at Anlong Veng (April 1998) and the surrender of the last leaders (December 1998) and of Ta Mok\'s capture (1999) ended the insurgency (enwiki "Cambodian conflict (1979–1998)"). Named by its content.',
   '英萨利率拜林倒戈（1996年）、波尔布特死于安隆汶（1998年4月）、最后之领导人投降（1998年12月）与塔莫被捕（1999年），叛乱终结（英文维基“柬埔寨冲突（1979—1998年）”）。按内容命名。')
E['cnrp17'] = ev('Dissolution of the Cambodia National Rescue Party', '柬埔寨救国党被解散', 'evt.reform', 2017, 2017, [(KOC, 'party', 'phase')],
   'The Supreme Court dissolved the main opposition party on 16 November 2017 and banned 118 of its leaders from politics; the CPP won every seat in 2018 (enwiki "Cambodia National Rescue Party"). Named by its content.',
   '最高法院于2017年11月16日解散主要反对党并禁止其118名领导人从政；人民党于2018年囊括全部议席（英文维基“柬埔寨救国党”）。按内容命名。', start_month='11', start_day='16')
if not A1:
    E['cgdk'] = ev('Coalition Government of Democratic Kampuchea', '民主柬埔寨联合政府', 'evt.congress', 1982, 1982, [(DK, 'party', 'end')],
        'Formed at Kuala Lumpur on 22 June 1982 by the Khmer Rouge, Sihanouk\'s FUNCINPEC and Son Sann\'s KPNLF; it kept the UN seat (enwiki; LoC country study).' + EN,
        '1982年6月22日红色高棉、西哈努克之奉辛比克党与宋双之高棉人民民族解放阵线于吉隆坡组成；保有联合国席位（英文维基；美国国会图书馆国别研究）。' + ENZ, src='enwiki;loc_cambodia', start_month='6', start_day='22')
    for x in d.t['event_polities']:
        if x['event_id'] == E['cvwar'] and x['polity_id'] == DK:
            x['marks'] = 'phase'; d._touch('event_polities')
# Southeast Asia general
E['seato'] = ev('Southeast Asia Treaty Organization', '东南亚条约组织', 'evt.treaty', 1954, 1977, [(THA, 'party', ''), ('P01121', 'party', ''), (USA, 'party', ''), (UK, 'party', '')],
   'The Manila Pact of 8 September 1954 created a collective-defence organisation with its seat at Bangkok, covering South Vietnam, Laos and Cambodia by protocol; dissolved in 1977 (enwiki).' + EN,
   '1954年9月8日之马尼拉条约建立以曼谷为总部之集体防御组织，以议定书涵盖南越、老挝与柬埔寨；1977年解散（英文维基）。' + ENZ, start_month='9', start_day='8')
E['asean_ext'] = ev('Enlargement of ASEAN to the mainland states', '东盟扩大至大陆诸国', 'evt.treaty', 1995, 1999, [(SRV, 'party', ''), (LPR, 'party', ''), (MMR, 'party', ''), (KOC, 'party', ''), (THA, 'party', '')],
   'Vietnam joined in 1995, Laos and Myanmar in 1997 and Cambodia in 1999, completing "ASEAN-10" (enwiki "ASEAN"). Named by its content.',
   '越南于1995年、老挝与缅甸于1997年、柬埔寨于1999年加入，形成“东盟十国”（英文维基“东盟”）。按内容命名。')

# ------------------------------------------------------------------ 9. exclusions (§2a)
d.add_exclusion(name_en='Republic of South Vietnam (Provisional Revolutionary Government)', name_zh='南越南共和国（临时革命政府）', start=1975, end=1976, region_id=SEA, outcome='i2_t2', related_polity_id=DRV, source='enwiki',
    reason_en='S3-G02-B11 (S145), S128 C144, R5: the PRG, founded by the National Liberation Front in June 1969, was the nominal government of the south from the fall of Saigon (30 April 1975) to reunification (2 July 1976), but the North Vietnamese army\'s Military Management Committees administered the territory and Hanoi decided its policy: a nominal government whose territory the patron\'s army administers fails T2 (standards v1.42, R5). The land in these years is an administration row (W10).',
    reason_zh='S3-G02-B11（S145），S128 C144，R5：临时革命政府由民族解放阵线于1969年6月建立，自西贡陷落（1975年4月30日）至统一（1976年7月2日）为南方之名义政府，然北越军队之军事管制委员会管辖其领土、河内决定其政策：保护国之军队管辖其领土之名义政府不合T2（标准v1.42，R5）。该地此期间记为管辖区（W10）。')
if A1:
    d.add_exclusion(name_en='Khmer Rouge zones and the Coalition Government of Democratic Kampuchea', name_zh='红色高棉控制区与民主柬埔寨联合政府', start=1979, end=1998, region_id=SEA, outcome='i3', related_polity_id=DK, source='enwiki;loc_cambodia;countrystudy_cambodia_niu;dccam_anlong_veng',
        reason_en='S3-G02-B11 (S145) D1 a, S128 C145: after the fall of Phnom Penh (7 January 1979) the Khmer Rouge regrouped in base areas on and across the Thai border (Mountain 1003 in the Dangrek range; Pailin; from 1990 Anlong Veng), dependent on Thai sanctuary and Chinese supply. Democratic Kampuchea kept the UN seat alone until June 1982 and then within the Coalition Government of Democratic Kampuchea (with FUNCINPEC and the KPNLF; renamed National Government of Cambodia 1990), a government in exile; after 1993 the Provisional Government of National Union and National Salvation (1994) until the surrenders of 1998. No defined, administered territory with a capital: §3.3a does not keep the polity alive (I3).',
        reason_zh='S3-G02-B11（S145）D1 a，S128 C145：金边陷落（1979年1月7日）后，红色高棉于泰国边境内外之根据地重整（扁担山脉之1003高地；拜林；1990年起安隆汶），依赖泰国庇护与中国补给。民主柬埔寨单独保有联合国席位至1982年6月，其后在民主柬埔寨联合政府内（与奉辛比克党及高棉人民民族解放阵线；1990年改称柬埔寨国民政府），为流亡政府；1993年后为民族团结救国临时政府（1994年），至1998年诸投降。无设首都之确定受治领土：§3.3a不能延续该政权（I3）。')
else:
    d.add_exclusion(name_en='Khmer Rouge zones and the Coalition Government of Democratic Kampuchea (after 1982)', name_zh='红色高棉控制区与民主柬埔寨联合政府（1982年后）', start=1982, end=1998, region_id=SEA, outcome='i3', related_polity_id=DK, source='enwiki;loc_cambodia;countrystudy_cambodia_niu;dccam_anlong_veng',
        reason_en='S3-G02-B11 (S145) D1 b, S128 C145: Democratic Kampuchea is kept to the Coalition Government of June 1982; afterwards the coalition (renamed National Government of Cambodia 1990) was a government in exile of three factions, and the Khmer Rouge base areas (Pailin, from 1990 Anlong Veng) were insurgent zones dependent on Thai sanctuary until the surrenders of 1998 (I3).',
        reason_zh='S3-G02-B11（S145）D1 b，S128 C145：民主柬埔寨延至1982年6月之联合政府；此后联合政府（1990年改称柬埔寨国民政府）为三派之流亡政府，红色高棉根据地（拜林，1990年起安隆汶）为依赖泰国庇护之叛乱区，至1998年诸投降（I3）。')
d.add_exclusion(name_en='Wa State', name_zh='佤邦', start=1989, region_id=SEA, outcome='i1', related_polity_id=MMR, source='enwiki;irrawaddy_wa',
    reason_en='S3-G02-B11 (S145), S128 C147: the United Wa State Party and Army, formed in the mutiny against the Communist Party of Burma (17 April 1989), have governed about 20,000 km² on the Chinese border with their own army, administration, courts and revenue under a ceasefire with the government (1989); officially the Wa Self-Administered Division of Shan State. It recognises Myanmar\'s sovereignty, has never proclaimed a separate state and conducts no foreign relations of its own (its dealings with China are informal): I1 (foreign relations in practice) and the I3 requirement of a proclaimed or recognised state are not met. The strongest de facto case in the region; to be revisited if it claims statehood.',
    reason_zh='S3-G02-B11（S145），S128 C147：佤邦联合党与联合军成立于反缅甸共产党之兵变（1989年4月17日），在与政府停火（1989年）下以自己之军队、行政、法院与税收治理中国边境约2万平方公里；官方为掸邦之佤自治区。其承认缅甸主权，从未宣布成立独立国家，亦无自己之外交（与中国之往来为非正式）：不合I1（事实上之外交）与I3所要求之宣布或获承认之国家。为本地区最强之事实独立案例；如其宣称建国则再议。')
d.add_exclusion(name_en='Kawthoolei (Karen National Union)', name_zh='哥都礼（克伦民族联盟）', start=1949, region_id=SEA, outcome='i3', related_polity_id=MMR, source='enwiki',
    reason_en='S3-G02-B11 (S145), S128 C148: the KNU rose in January 1949 for an independent Karen state (Kawthoolei), held Insein and parts of the delta briefly in 1949, and from the 1950s administered liberated zones along the Thai border with its headquarters at Manerplaw (to January 1995) and seven districts, but its territory was a changing patchwork of guerrilla zones without recognition, contested every dry season (I3; I1 at most partly).',
    reason_zh='S3-G02-B11（S145），S128 C148：克伦民族联盟于1949年1月为建立独立之克伦邦（哥都礼）起事，1949年曾短暂据有永盛与三角洲部分地区，1950年代起以马纳普洛（至1995年1月）为总部、设七县，管理泰国边境之解放区，然其领土为未获承认、每逢旱季即遭争夺之游击区拼图（I3；I1至多部分符合）。')

# ------------------------------------------------------------------ 10. flags (§7c, strict; rows in notes/review/S3-G02-flag-check.csv)
F = lambda pid, s, e, f, en, zh, nen, nzh, ev_='official': d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source='enwiki', name_en=en, name_zh=zh, certainty='certain', note_en=nen, note_zh=nzh)
F(THA, 1932, '', 'Flag of Thailand.svg', 'Trairanga', '三色旗', 'Red, white and blue horizontal stripes, decreed by Vajiravudh in 1917 and kept by the constitutional kingdom (enwiki "Flag of Thailand").', '红白蓝横条，1917年瓦栖拉兀颁定，立宪王国沿用（英文维基“泰国国旗”）。')
F(MMR, 1948, 1974, 'Flag of Burma (1948–1974).svg', 'Flag of the Union of Burma', '缅甸联邦国旗', 'Red with a blue canton bearing a large white star and five small stars, adopted by the Constituent Assembly (1947) and hoisted at independence (enwiki "Flag of Myanmar").', '红底，蓝色左上角绘一大白星与五小星，制宪议会采用（1947年），独立时升起（英文维基“缅甸国旗”）。')
F(MMR, 1974, 2010, 'Flag of Myanmar (1974–2010).svg', 'Flag of the Socialist Republic of the Union of Burma', '缅甸联邦社会主义共和国国旗', 'The canton changed to a cogwheel and rice ear with fourteen stars, adopted with the constitution on 3 January 1974 and kept until 2010 (enwiki "Flag of Myanmar").', '左上角改为齿轮、稻穗与十四星，1974年1月3日随宪法采用，沿用至2010年（英文维基“缅甸国旗”）。')
F(MMR, 2010, '', 'Flag of Myanmar.svg', 'Flag of Myanmar', '缅甸国旗', 'Yellow, green and red with a large white star, under the 2008 constitution, hoisted on 21 October 2010 (enwiki "Flag of Myanmar").', '黄绿红三色与一大白星，依2008年宪法，2010年10月21日升起（英文维基“缅甸国旗”）。')
F(DRV, 1945, 1955, 'Flag of North Vietnam (1945–1955).svg', 'Flag of the Democratic Republic of Vietnam', '越南民主共和国国旗', 'Red with a yellow star with broad points, the Viet Minh flag, adopted on 5 September 1945 (enwiki "Flag of Vietnam").', '红底黄星（星角较宽），即越盟旗，1945年9月5日采用（英文维基“越南国旗”）。')
F(DRV, 1955, 1976, 'Flag of Vietnam.svg', 'Flag of Vietnam', '越南国旗', 'The star redrawn with sharper points on 30 November 1955 (enwiki "Flag of Vietnam").', '1955年11月30日星形改绘为尖角（英文维基“越南国旗”）。')
F(SRV, 1976, '', 'Flag of Vietnam.svg', 'Flag of Vietnam', '越南国旗', 'The flag of North Vietnam, adopted for the reunified state on 2 July 1976 (enwiki "Flag of Vietnam").', '北越国旗，1976年7月2日为统一国家所采用（英文维基“越南国旗”）。')
F(SOV, 1954, 1955, 'Flag of South Vietnam.svg', 'Flag of the State of Vietnam', '越南国国旗', 'Yellow with three red stripes, adopted in 1948 for the Provisional Central Government and kept by the State of Vietnam (enwiki "Flag of South Vietnam").', '黄底三红条，1948年为临时中央政府所采用，越南国沿用（英文维基“南越国旗”）。')
F(RVN, 1955, 1975, 'Flag of South Vietnam.svg', 'Flag of the Republic of Vietnam', '越南共和国国旗', 'The yellow flag with three red stripes, kept by the republic until 1975 (enwiki "Flag of South Vietnam").', '黄底三红条旗，共和国沿用至1975年（英文维基“南越国旗”）。')
F(LAK, 1953, 1975, 'Flag of Laos (1952–1975).svg', 'Flag of the Kingdom of Laos', '老挝王国国旗', 'Red with the three-headed white elephant Erawan under a parasol on a pedestal (enwiki "Flag of Laos").', '红底，台座上置伞盖下之白色三头象（英文维基“老挝国旗”）。')
F(LPR, 1975, '', 'Flag of Laos.svg', 'Flag of Laos', '老挝国旗', 'Red, blue and red with a white disc, the Lao Issara and Pathet Lao flag, adopted on 2 December 1975 (enwiki "Flag of Laos").', '红蓝红三条与白色圆盘，即自由老挝与巴特寮之旗，1975年12月2日采用（英文维基“老挝国旗”）。')
F(KHS, 1953, 1970, 'Flag of Cambodia.svg', 'Flag of Cambodia', '柬埔寨国旗', 'Blue, red and blue with Angkor Wat in white, adopted in 1948 (enwiki "Flag of Cambodia").', '蓝红蓝三条与白色吴哥窟，1948年采用（英文维基“柬埔寨国旗”）。')
F(KHR, 1970, 1975, 'Flag of the Khmer Republic.svg', 'Flag of the Khmer Republic', '高棉共和国国旗', 'Blue with a red canton bearing Angkor Wat and three stars, introduced on 9 October 1970 (enwiki "Flag of Cambodia").', '蓝底，红色左上角绘吴哥窟与三星，1970年10月9日启用（英文维基“柬埔寨国旗”）。')
F(DK, 1975, 1976, 'Flag of Cambodia.svg', 'Flag of Cambodia', '柬埔寨国旗', 'The flag of 1948 used briefly after the fall of Phnom Penh (enwiki "Flag of Cambodia").', '金边陷落后短暂使用1948年旗（英文维基“柬埔寨国旗”）。', 'attested')
F(DK, 1976, DK_END, 'Flag of Democratic Kampuchea.svg', 'Flag of Democratic Kampuchea', '民主柬埔寨国旗', 'Red with a yellow three-towered Angkor Wat, under the constitution of January 1976' + ('' if A1 else '; kept in the border zones') + ' (enwiki "Flag of Cambodia").', '红底黄色三塔吴哥窟，依1976年1月宪法' + ('' if A1 else '；于边境地区沿用') + '（英文维基“柬埔寨国旗”）。')
F(PRK, 1979, 1989, 'Flag of the People\'s Republic of Kampuchea.svg', 'Flag of the People\'s Republic of Kampuchea', '柬埔寨人民共和国国旗', 'Red with a yellow five-towered Angkor Wat (enwiki "Flag of Cambodia").', '红底黄色五塔吴哥窟（英文维基“柬埔寨国旗”）。')
F(PRK, 1989, PRK_END, 'Flag of the State of Cambodia.svg', 'Flag of the State of Cambodia', '柬埔寨国国旗', 'Red over blue with the yellow five-towered Angkor Wat, from the renaming of 1989; the UNTAC flag flew beside it in 1992–1993 (enwiki "Flag of Cambodia").', '上红下蓝与黄色五塔吴哥窟，1989年更名起；1992—1993年UNTAC旗与之并挂（英文维基“柬埔寨国旗”）。')
F(KOC, 1993, '', 'Flag of Cambodia.svg', 'Flag of Cambodia', '柬埔寨国旗', 'The flag of 1948, readopted in June 1993 and confirmed with the monarchy (enwiki "Flag of Cambodia").', '1948年旗，1993年6月重新采用，随君主制确认（英文维基“柬埔寨国旗”）。')

# ------------------------------------------------------------------ 11. administrations (W10, standards v1.46 §7b D13): non-polity territories over the batch's land
def ADM(en, zh, typ, s, e, admins, codes, src, nen, nzh, native='', cert='certain', wd=''):
    kw = dict(present_day_codes=codes, certainty=cert, note_en=nen, note_zh=nzh)
    if native:
        kw['native_polity_id'] = native
    if wd:
        kw['wikidata'] = wd
    return d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=admins, source=src, **kw)
ADMIN = []
# Burma
ADMIN.append(ADM('Arakan Division (British India)', '阿拉干专区（英属印度）', 'colony', 1826, 1862, [UK], 'MMR', 'enwiki',
    'Ceded by the Konbaung kingdom (P00887) at the Treaty of Yandabo (1826) and administered from Bengal until it became part of British Burma (1862).', '雍籍牙王朝（P00887）依杨达波条约（1826年）割让，由孟加拉管辖，至1862年并入英属缅甸。'))
ADMIN.append(ADM('Tenasserim Provinces (British India)', '丹那沙林诸省（英属印度）', 'colony', 1826, 1862, [UK], 'MMR', 'enwiki',
    'Ceded at the Treaty of Yandabo (1826) and governed by a commissioner at Moulmein under the governor-general until British Burma (1862).', '依杨达波条约（1826年）割让，由毛淡棉之专员在总督下治理，至1862年英属缅甸成立。'))
ADMIN.append(ADM('Pegu Province (British India)', '勃固省（英属印度）', 'colony', 1852, 1862, [UK], 'MMR', 'enwiki',
    'Lower Burma annexed after the Second Anglo-Burmese War (December 1852) until British Burma (1862).', '第二次英缅战争后吞并之下缅甸（1852年12月），至1862年英属缅甸成立。'))
ADMIN.append(ADM('British Burma (province of British India)', '英属缅甸（英属印度之省）', 'colony', 1862, 1937, [UK], 'MMR', 'enwiki',
    'Arakan, Tenasserim and Pegu united under a chief commissioner (31 January 1862); Upper Burma annexed on 1 January 1886 after the end of the Konbaung kingdom (1885); a lieutenant-governorship (1897) and governor\'s province (1923) of British India.', '阿拉干、丹那沙林与勃固合并，由首席专员统辖（1862年1月31日）；雍籍牙王朝终结（1885年）后于1886年1月1日吞并上缅甸；先后为英属印度之副总督辖区（1897年）与总督省（1923年）。'))
ADMIN.append(ADM('Burma (British Crown colony)', '缅甸（英国直辖殖民地）', 'colony', 1937, 1948, [UK], 'MMR', 'enwiki',
    'Separated from British India on 1 April 1937 under the Government of India Act 1935; the governor in exile at Simla 1942–1945; British military administration 1945–1946; independent on 4 January 1948 (P01128).', '依1935年印度政府法于1937年4月1日与英属印度分治；1942—1945年总督流亡西姆拉；1945—1946年英军军政；1948年1月4日独立（P01128）。'))
ADMIN.append(ADM('Shan States (British)', '掸邦（英属）', 'protectorate', 1887, 1948, [UK], 'MMR', 'enwiki',
    'The Shan sawbwas submitted after the annexation of Upper Burma (1887–1890) and kept their own rule under British superintendents, as the Federated Shan States from 1922; separately administered from Burma proper until 1948.', '上缅甸被吞并后掸族土司归顺（1887—1890年），在英国监督官下保留自治，1922年起为掸邦联邦；至1948年与缅甸本部分开管理。', cert='probable'))
ADMIN.append(ADM('Karenni States (British)', '克耶诸邦（英属）', 'protectorate', 1892, 1948, [UK], 'MMR', 'enwiki',
    'The Red Karen states, recognised as independent by Britain and Mindon in 1875 (X0332), accepted British suzerainty in 1892 and stayed outside British India and Burma proper until 1948.', '红克伦诸邦，1875年为英国与敏东承认独立（X0332），1892年接受英国宗主权，至1948年不属英属印度与缅甸本部。', cert='probable'))
ADMIN.append(ADM('Japanese occupation of Burma', '日本占领缅甸', 'military_occupation', 1942, 1945, [JPN], 'MMR', 'enwiki',
    'Japanese military administration from the conquest of 1942 (the 15th Army, then the Burma Area Army) until the Allied reconquest (1945); the State of Burma (1943–1945) is a separate row.', '1942年征服后之日本军政（第15军，后为缅甸方面军），至盟军收复（1945年）；缅甸国（1943—1945年）另列一行。'))
ADMIN.append(ADM('State of Burma', '缅甸国', 'client_state', 1943, 1945, [JPN], 'MMR', 'enwiki',
    'Ba Maw\'s state proclaimed under Japanese sponsorship on 1 August 1943 (recorded i2_t3, X0295), ended by the Allied reconquest and the AFPFL\'s rising (1945).', '巴莫在日本扶植下于1943年8月1日宣布之国家（记为i2_t3，X0295），因盟军收复与反法西斯人民自由同盟起义（1945年）而终。'))
ADMIN.append(ADM('Thai-administered Shan States (Saharat Thai Doem)', '泰国管辖之掸邦（大泰联合邦）', 'military_occupation', 1942, 1945, [THA], 'MMR', 'enwiki',
    'Kengtung and Möng Pan, occupied by the Thai Phayap Army in 1942 and annexed (1943) with Japanese consent; returned in 1945 (an annexation undone by the war, not counted, §7b D4 a).', '景栋与孟班，1942年为泰国北方军所占，经日本同意吞并（1943年）；1945年归还（随战争而废之吞并，不计，§7b D4 a）。', cert='probable'))
# French Indochina
FR = [FR2E, FR3, FR4]
ADMIN.append(ADM('Cochinchina (French colony)', '交趾支那（法国殖民地）', 'colony', 1862, 1949, FR, 'VNM', 'enwiki',
    'The three eastern provinces ceded by the Nguyễn at the Treaty of Saigon (1862), the three western ones taken in 1867; a colony of the French Second Empire, the Third Republic (Vichy French State 1940–1944, not a polity) and the Provisional Government and Fourth Republic, merged into the State of Vietnam on 4 June 1949.', '阮朝依西贡条约（1862年）割让东部三省，西部三省于1867年被占；先后为法兰西第二帝国、第三共和国（1940—1944年维希法国政府，非政权）与临时政府及第四共和国之殖民地，1949年6月4日并入越南国。'))
ADMIN.append(ADM('Protectorate of Annam', '安南保护国', 'protectorate', 1883, 1945, [FR3], 'VNM;LAO', 'enwiki',
    'Central Vietnam under the Harmand (1883) and Patenôtre (1884) treaties, the Nguyễn emperors at Huế reigning under a French résident supérieur until the Japanese coup of 9 March 1945; the dynasty\'s nominal continuation (native polity P00917).', '依何罗芒条约（1883年）与巴德诺条约（1884年）之越南中部，顺化之阮朝皇帝在法国高级驻扎官下在位，至1945年3月9日日本政变；为阮朝之名义延续（本土政权P00917）。', native=NGUYEN))
ADMIN.append(ADM('Protectorate of Tonkin', '东京保护国', 'protectorate', 1883, 1945, [FR3], 'VNM', 'enwiki',
    'Northern Vietnam, nominally under the Nguyễn but ruled directly by the French résident supérieur at Hanoi (the viceroy\'s office abolished 1897), until the Japanese coup of March 1945.', '越南北部，名义上属阮朝，实由河内之法国高级驻扎官直接统治（经略衙门于1897年废除），至1945年3月日本政变。'))
ADMIN.append(ADM('French protectorate of Cambodia', '法属柬埔寨保护国', 'protectorate', 1863, 1953, FR, 'KHM', 'enwiki;loc_cambodia',
    'From Norodom\'s treaty with France (11 August 1863) to full independence (9 November 1953): the king reigned under a résident supérieur (the convention of 1884 gave France the administration); the Japanese-sponsored Kingdom of Kampuchea of 1945 is a separate row; an associated state of the French Union from 1949. The kingdom\'s nominal continuation (native polity P00327).', '自诺罗敦与法国之条约（1863年8月11日）至完全独立（1953年11月9日）：国王在高级驻扎官下在位（1884年协定将行政交予法国）；1945年日本扶植之柬埔寨王国另列一行；1949年起为法兰西联邦之联系邦。为王国之名义延续（本土政权P00327）。', native=CAMB0))
ADMIN.append(ADM('French protectorate of Laos', '法属老挝保护国', 'protectorate', 1893, 1953, [FR3, FR4], 'LAO', 'enwiki',
    'The left bank of the Mekong, ceded by Siam (P00899) in the Franco-Siamese treaty of 1893 (and the right-bank provinces in 1904–1907): the kingdom of Luang Prabang as a protectorate and the other provinces under direct rule; the unified Kingdom of Laos under French protection from 1946 and an associated state from 1949, independent on 22 October 1953 (P01124).', '湄公河左岸，暹罗（P00899）依1893年法暹条约割让（右岸诸省于1904—1907年）：琅勃拉邦王国为保护国，其余各省直接统治；1946年起为法国保护下统一之老挝王国，1949年起为联系邦，1953年10月22日独立（P01124）。'))
ADMIN.append(ADM('Japanese occupation of French Indochina', '日本占领法属印度支那', 'military_occupation', 1940, 1945, [JPN], 'VNM;LAO;KHM', 'enwiki',
    'Japanese forces stationed in the north from September 1940 and the south from July 1941 under agreements with the Vichy administration, which kept governing until the Japanese coup of 9 March 1945; Japan then governed directly through client states until its surrender (August 1945).', '依与维希当局之协定，日军自1940年9月驻北部、1941年7月驻南部，维希当局续行治理至1945年3月9日日本政变；其后日本经由附庸国直接统治至投降（1945年8月）。'))
ADMIN.append(ADM('Empire of Vietnam', '越南帝国', 'client_state', 1945, 1945, [JPN], 'VNM', 'enwiki',
    'Bảo Đại\'s empire proclaimed under Japanese sponsorship (11 March 1945) with Trần Trọng Kim\'s cabinet, ended by his abdication in the August Revolution (25 August 1945) (X0297).', '保大在日本扶植下宣布之帝国（1945年3月11日），陈仲金组阁，于八月革命中保大逊位（1945年8月25日）而终（X0297）。'))
ADMIN.append(ADM('Kingdom of Kampuchea (1945)', '柬埔寨王国（1945年）', 'client_state', 1945, 1945, [JPN], 'KHM', 'enwiki',
    'Sihanouk\'s kingdom proclaimed under Japanese sponsorship (13 March 1945), with Sơn Ngọc Thành\'s government from August, ended by the British arrest of Thành and the French return (October 1945) (X0298).', '西哈努克在日本扶植下宣布之王国（1945年3月13日），8月起山玉成主政，因英军逮捕山玉成与法国回归（1945年10月）而终（X0298）。'))
ADMIN.append(ADM('Kingdom of Luang Prabang (1945)', '琅勃拉邦王国（1945年）', 'client_state', 1945, 1945, [JPN], 'LAO', 'enwiki',
    'Independence proclaimed by King Sisavang Vong under Japanese pressure (8 April 1945), revoked after the surrender; the Lao Issara government (October 1945 – April 1946) is recorded i3 (X0300) (X0299).', '国王西萨旺·冯在日本压力下宣布独立（1945年4月8日），日本投降后撤销；自由老挝政府（1945年10月—1946年4月）记为i3（X0300）（X0299）。'))
ADMIN.append(ADM('Chinese occupation of northern Indochina', '中国军队占领印度支那北部', 'military_occupation', 1945, 1946, [ROC], 'VNM;LAO', 'enwiki',
    'Nationalist Chinese forces under Lu Han took the Japanese surrender north of the 16th parallel (September 1945) and stayed until the Sino-French agreement of February 1946 (withdrawn by mid-1946), beside the DRV government in Hanoi.', '卢汉率领之国民政府军于北纬16度线以北受降（1945年9月），留驻至1946年2月中法协定（1946年年中撤离），与河内之越南民主共和国政府并存。', cert='probable'))
ADMIN.append(ADM('British occupation of southern Indochina', '英军占领印度支那南部', 'military_occupation', 1945, 1946, [UK], 'VNM;KHM', 'enwiki',
    'Gracey\'s 20th Indian Division took the Japanese surrender south of the 16th parallel (September 1945), restored French control of Saigon and handed over to France by March 1946 (Operation Masterdom).', '格雷西之第20印度师于北纬16度线以南受降（1945年9月），恢复法国对西贡之控制，至1946年3月移交法国（“主人行动”）。', cert='probable'))
ADMIN.append(ADM('Thai-occupied provinces of Laos and Cambodia', '泰国占领之老挝与柬埔寨诸省', 'military_occupation', 1941, 1946, [THA], 'LAO;KHM', 'enwiki',
    'Battambang, Siem Reap and the Lao right-bank provinces taken under the Tokyo treaty after the Franco-Thai War (1941), returned to France under the Washington agreement (November 1946): an annexation undone by the war, not counted (§7b D4 a).', '法泰战争后依东京条约取得之马德望、暹粒与老挝右岸诸省（1941年），依华盛顿协定（1946年11月）归还法国：随战争而废之吞并，不计（§7b D4 a）。'))
ADMIN.append(ADM('Autonomous Republic of Cochinchina', '交趾支那自治共和国', 'client_state', 1946, 1948, [FR4], 'VNM', 'enwiki',
    'Proclaimed by the French high commissioner d\'Argenlieu (1 June 1946) as a separate state within the Indochinese Federation, merged into the Provisional Central Government (May 1948).', '法国高级专员达尚礼宣布（1946年6月1日）为印度支那联邦内之单独国家，并入临时中央政府（1948年5月）。'))
ADMIN.append(ADM('Provisional Central Government of Vietnam', '越南临时中央政府', 'client_state', 1948, 1949, [FR4], 'VNM', 'enwiki',
    'General Nguyễn Văn Xuân\'s government formed by agreement with France (May 1948), preparing Bảo Đại\'s return, replaced by the State of Vietnam (June 1949).', '依与法国之协议组成之阮文春将军政府（1948年5月），为保大复出作准备，为越南国所取代（1949年6月）。'))
ADMIN.append(ADM('State of Vietnam (associated state)', '越南国（联系邦）', 'client_state', 1949, 1954, [FR4], 'VNM', 'enwiki',
    'Bảo Đại\'s state under the Élysée Accords (8 March 1949, in force 14 June 1949), an associated state of the French Union with France keeping defence and foreign relations, until the Matignon treaties (4 June 1954), from which it is the polity P01134.', '依爱丽舍协定（1949年3月8日，6月14日生效）之保大国家，为法兰西联邦之联系邦，法国保留国防与外交，至马提尼翁条约（1954年6月4日），此后为政权P01134。'))
# 1975–1976
ADMIN.append(ADM('North Vietnamese military administration of South Vietnam', '北越军队管辖南越', 'military_occupation', 1975, 1976, [DRV], 'VNM', 'enwiki',
    'From the fall of Saigon (30 April 1975) the Military Management Committees of the People\'s Army governed the south, the Provisional Revolutionary Government being its nominal authority (i2_t2, R5), until reunification (2 July 1976).', '自西贡陷落（1975年4月30日）起，人民军之军事管制委员会治理南方，临时革命政府为其名义当局（i2_t2，R5），至统一（1976年7月2日）。'))

# ------------------------------------------------------------------ 11a. relations of the new polity
d.add_relation(DK, PRK, 'succeeded_by', start=str(DK_END), source='enwiki;globalsecurity_prk', note_en='Overthrown by the Vietnamese army, which installed the People\'s Republic of Kampuchea (January 1979)' + ('' if A1 else '; Democratic Kampuchea held on in its border zones to 1982'), note_zh='为越南军队推翻，越军扶立柬埔寨人民共和国（1979年1月）' + ('' if A1 else '；民主柬埔寨于边境地区延续至1982年'))
d.add_relation(PRK, KOC, 'succeeded_by', start='' if A2 else '1993', source='enwiki', note_en='The constitution of 24 September 1993 restored the monarchy after the UN-run elections' + (' (UNTAC between, 1992–1993)' if A2 else ''), note_zh='联合国主持选举后，1993年9月24日宪法恢复君主制' + ('（其间为UNTAC，1992—1993年）' if A2 else ''))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(THA, 'Kingdom of Thailand', 'same', 'Q869', 'Snapshots 1932–2024, 522.1 then 521.6 thousand km² (polygons with coastal waters); the wartime annexations not drawn', '快照1932—2024年，522.1、后521.6千平方公里（多边形含近岸水域）；战时兼并未绘')
CW(MMR, 'Burma', 'part', 'Q836', 'Cliopatria\'s "Burma" joins the Konbaung kingdom of 1820–1884 (P00887) and this polity\'s snapshots 1948–1989 (675.9 thousand km²)', 'Cliopatria之“Burma”合1820—1884年雍籍牙王朝（P00887）与本政权1948—1989年之快照（675.9千平方公里）')
CW(KONB, 'Burma', 'part', 'Q836', 'Cliopatria\'s "Burma" joins this polity\'s snapshots 1820–1884 (698–437 thousand km²) and the modern state from 1948 (P01128)', 'Cliopatria之“Burma”合本政权1820—1884年之快照（698—437千平方公里）与1948年起之现代国家（P01128）')
CW(MMR, 'Union of Myanmar', 'contains', 'Q836', 'Snapshots 1990–2024, 675.9 thousand km²: this polity from the renaming of 1989', '快照1990—2024年，675.9千平方公里：本政权1989年更名以后')
CW(DRV, 'Democratic Republic of Vietnam', 'same', 'Q172640', 'Snapshots 1956–1975, 157.6–186.3 thousand km²; Cliopatria gives it the QID of South Vietnam (Q172640), noted for its date_check list', '快照1956—1975年，157.6—186.3千平方公里；Cliopatria误给南越之QID（Q172640），记入其date_check清单')
CW(RVN, 'Republic of Vietnam', 'same', 'Q172640', 'Snapshots 1956–1966 (180.0 thousand km²) and 1973–1975 (168.9)', '快照1956—1966年（180.0千平方公里）与1973—1975年（168.9）')
CW(SRV, 'Socialist Republic of Vietnam', 'same', 'Q881', 'Snapshots 1976–2024, 337.6 thousand km²', '快照1976—2024年，337.6千平方公里')
CW(LAK, 'Kingdom of Laos', 'same', 'Q870055', 'Snapshots 1956–1975, 229.1 then 216.2 thousand km²', '快照1956—1975年，229.1、后216.2千平方公里')
CW(LPR, 'Communist Laos', 'same', 'Q819', 'Snapshots 1976–2024, 229.2 thousand km²', '快照1976—2024年，229.2千平方公里')
CW(KHS, 'Kingdom of Cambodia', 'part', 'Q424', 'Cliopatria\'s "Kingdom of Cambodia" draws 1956–1975 and 1996–2024 as one entity: its snapshots 1956–1970 are this polity', 'Cliopatria之“Kingdom of Cambodia”将1956—1975年与1996—2024年绘为一实体：其1956—1970年快照即本政权')
CW(KHR, 'Kingdom of Cambodia', 'part', 'Q424', 'Its snapshots 1970–1975 (180.0 then 179.7 thousand km²) are this polity', '其1970—1975年快照（180.0、后179.7千平方公里）即本政权')
CW(KOC, 'Kingdom of Cambodia', 'part', 'Q424', 'Its snapshots 1996–2024 (184.3 thousand km²) are this polity', '其1996—2024年快照（184.3千平方公里）即本政权')
CW(DK, 'Khmer Rouge', 'same', 'Q191764', 'Snapshots 1976–1978, 184.3 thousand km²', '快照1976—1978年，184.3千平方公里')
CW(PRK, 'People\'s Republic of Kampuchea', 'same', 'Q867778', 'Snapshots 1979–1995, 184.3 thousand km²; Cliopatria runs it two years past the constitution of 1993', '快照1979—1995年，184.3千平方公里；Cliopatria延至1993年宪法后两年')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #26 Republic of Ghana 1993– (typical current state), #24 USSR
#     1946–1964; for the region the Indonesian, Philippine, Malaysian and Singaporean phases of S144 and the PRC and Japan phases of S102.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'Adopted the standard industrial and communications technology of its time.', '采用同时代通行之工业与通信技术。')
TD = g('D', 'Little modern industry or technical capacity; dependent on imported equipment.', '现代工业与技术能力甚少；依赖进口设备。')
CUL_C = lambda en, zh: g('C', en, zh)
RT = {}
THC = CUL_C('Thai national culture and Buddhist institutions of regional reach.', '泰国民族文化与佛教机构，影响及于本区域。')
RT[THA] = {1932: CC(g('C', 'Rice, tin and teak exporter; depression and wartime inflation.', '大米、锡与柚木出口国；萧条与战时通胀。'),
                    g('C', 'Won provinces in the Franco-Thai War, lost them in 1946.', '法泰战争中得地，1946年归还。'), THC, TC,
                    g('C', 'Constitutional order unsettled by coups and wartime dictatorship.', '立宪秩序为政变与战时独裁所扰。'),
                    g('C', 'Compulsory primary schooling extended; mostly rural poverty.', '推广义务初等教育；多为农村贫困。')),
           1947: CC(g('C', 'Agrarian export economy reviving with American aid.', '农业出口经济借美援复苏。'),
                    g('C', 'Sent troops to Korea; joined SEATO.', '派兵朝鲜；加入东南亚条约组织。'), THC, TC,
                    g('C', 'Rule by a coup group; police and army rivalry.', '政变集团统治；警察与军队相争。'),
                    g('C', 'Slow gains in schooling and health.', '教育与卫生缓慢进步。')),
           1958: CC(g('B', 'Development plans and roads; growth around 7% a year.', '发展计划与道路建设；年增长约7%。'),
                    g('C', 'US-equipped army; troops in Vietnam; fought communist insurgents.', '美式装备之军队；派兵越南；对抗共产党武装。'), THC, TC,
                    g('B', 'Technocratic ministries under stable military rule.', '稳定军人统治下之技术官僚各部。'),
                    g('C', 'Malaria control and expanding schools; rural poverty high.', '疟疾防治与学校扩展；农村贫困仍高。')),
           1973: CC(g('B', 'Diversifying export economy despite the oil shock.', '石油危机下出口经济仍趋多元。'),
                    g('C', 'Weathered the communist victories next door.', '挺过邻国共产党之胜利。'), THC, TC,
                    g('C', 'Weak elected coalitions amid polarisation and violence.', '两极化与暴力中之弱势民选联合政府。'),
                    g('C', 'Land reform law and student activism; services uneven.', '土地改革法与学生运动；公共服务不均。')),
           1976: CC(g('B', 'Steady growth and new import-substituting industry.', '稳定增长与新兴进口替代工业。'),
                    g('C', 'Held the Cambodian border after 1979 with US support.', '1979年后在美国支持下守住柬埔寨边境。'), THC, TC,
                    g('C', 'Junta purges, then Kriangsak\'s amnesty and the 1978 constitution.', '军政府清洗，后为江萨之大赦与1978年宪法。'),
                    g('C', 'Refugee influx; rural services limited.', '难民涌入；农村服务有限。')),
           1979: CC(g('B', 'Export-led boom from 1987; one of the fastest growers.', '1987年起出口导向繁荣；增长最快者之一。'),
                    g('C', 'Ended the communist insurgency; border clashes with Vietnam.', '结束共产党叛乱；与越南边境冲突。'), THC, TC,
                    g('B', 'Stable "semi-democracy" under Prem with competent technocrats.', '炳之“半民主”稳定，技术官僚能干。'),
                    g('B', 'Poverty halved; family planning cut fertility sharply.', '贫困减半；计划生育使生育率骤降。')),
           1991: CC(g('B', 'Boom economy continued under the junta.', '军政府下经济繁荣延续。'),
                    g('C', 'Defended its territory; no wars.', '守土有效；无战事。'), THC, TC,
                    g('C', 'Coup, appointed government and Black May.', '政变、任命政府与“黑色五月”。'),
                    g('B', 'Rising incomes and school enrolment.', '收入与入学率上升。')),
           1992: CC(g('B', 'Upper-middle-income manufacturer; the 1997 crisis and recovery.', '中上收入制造国；1997年危机与复苏。'),
                    g('C', 'Peacekeeping in Timor; no wars.', '东帝汶维和；无战事。'), THC,
                    g('B', 'Regional hub for car and electronics assembly.', '区域汽车与电子组装中心。'),
                    g('B', 'Elected governments and the 1997 constitution\'s independent agencies.', '民选政府与1997年宪法之独立机构。'),
                    g('B', 'Universal health coverage from 2002.', '2002年起全民医保。')),
           2006: CC(g('B', 'Upper-middle-income manufacturer and tourist economy.', '中上收入之制造与旅游经济。'),
                    g('C', 'Southern insurgency contained; no wars.', '南部叛乱受控；无战事。'), THC,
                    g('B', 'Regional hub for car and electronics assembly.', '区域汽车与电子组装中心。'),
                    g('C', 'Junta rule and a new constitution.', '军政府统治与新宪法。'),
                    g('B', 'Universal health coverage maintained.', '维持全民医保。')),
           2008: CC(g('B', 'Upper-middle-income economy; floods of 2011 disrupted industry.', '中上收入经济；2011年洪灾扰乱工业。'),
                    g('C', 'Border clashes with Cambodia over Preah Vihear (2008–2011).', '与柬埔寨因柏威夏寺之边境冲突（2008—2011年）。'), THC,
                    g('B', 'Regional hub for car and electronics assembly.', '区域汽车与电子组装中心。'),
                    g('C', 'Street conflict, judicial removals of prime ministers.', '街头冲突，总理遭司法解职。'),
                    g('B', 'HDI about 0.75 (high); universal health care.', '人类发展指数约0.75（高）；全民医保。')),
           2014: CC(g('B', 'Slower growth; Eastern Economic Corridor plans.', '增长放缓；东部经济走廊计划。'),
                    g('C', 'Defended its territory; no wars.', '守土有效；无战事。'), THC,
                    g('B', 'Regional hub for car and electronics assembly.', '区域汽车与电子组装中心。'),
                    g('C', 'Junta rule by decree under Article 44.', '军政府依第44条以令治国。'),
                    g('B', 'HDI about 0.78; ageing population.', '人类发展指数约0.78；人口老龄化。')),
           2019: CC(g('B', 'Upper-middle-income economy; slow growth after the pandemic.', '中上收入经济；疫情后增长缓慢。'),
                    g('C', 'Brief border war with Cambodia (2025).', '与柬埔寨之短暂边境战争（2025年）。'), THC,
                    g('B', 'Regional hub for car and electronics assembly.', '区域汽车与电子组装中心。'),
                    g('C', 'Court-driven changes of government; constrained democracy.', '法院推动之政府更替；受限之民主。'),
                    g('B', 'HDI about 0.80 (very high).', '人类发展指数约0.80（极高）。'))}
MMC = CUL_C('Burmese Buddhist culture of local and regional reach.', '缅甸佛教文化，影响及于本地与区域。')
RT[MMR] = {1948: CC(g('C', 'Rice exports recovered only in part from war damage.', '大米出口仅部分自战损恢复。'),
                    g('C', 'Survived the insurgencies of 1948–1950 and expelled the Kuomintang remnants.', '挺过1948—1950年诸叛乱并驱逐国民党残军。'), MMC, TD,
                    g('C', 'Parliamentary government weakened by insurgency and party splits.', '议会政府为叛乱与党派分裂所削弱。'),
                    g('C', 'Expanding schools and welfare state plans (Pyidawtha).', '学校扩展与福利国家计划（彬达达）。')),
           1962: CC(g('D', 'Nationalisation and autarky ruined trade and rice exports.', '国有化与自给自足毁坏贸易与大米出口。'),
                    g('C', 'Large army fighting insurgents; no external wars.', '大军对付叛乱；无对外战争。'), MMC, TD,
                    g('C', 'Military rule with tight control and weak law.', '军人统治，控制严密而法治薄弱。'),
                    g('C', 'Free schooling and health care with poor quality.', '免费教育与医疗而质量差。')),
           1974: CC(g('D', 'Stagnation; least-developed-country status (1987).', '停滞；最不发达国家地位（1987年）。'),
                    g('C', 'Counter-insurgency against communists and ethnic armies.', '对共产党与民族武装之反叛乱。'), MMC, TD,
                    g('C', 'One-party state with entrenched army control.', '一党制国家，军方控制根深蒂固。'),
                    g('C', 'Literacy campaigns; falling living standards.', '扫盲运动；生活水平下降。')),
           1988: CC(g('D', 'Sanctions; gas and jade exports enriched the elite.', '制裁；天然气与玉石出口富了精英。'),
                    g('C', 'Ceasefires with most ethnic armies; army doubled in size.', '与多数民族武装停火；军队规模倍增。'), MMC, TD,
                    g('C', 'Junta held power firmly but ignored the 1990 vote.', '军政府牢牢掌权而无视1990年选举。'),
                    g('D', 'Among the lowest health and education spending; Nargis response failed.', '卫生与教育支出居最低之列；纳尔吉斯救灾失败。')),
           2011: CC(g('C', 'Opening and growth around 7%; telecoms revolution.', '开放与约7%之增长；电信革命。'),
                    g('C', 'Wars in Kachin and Shan States continued.', '克钦邦与掸邦战事持续。'), MMC, TC,
                    g('C', 'Partial civilian rule with army reserved powers.', '部分文官统治，军方保有特权。'),
                    g('C', 'Poverty falling; Rohingya expelled en masse (2017).', '贫困下降；罗兴亚人遭大规模驱逐（2017年）。'))}
MMR_LATE_EN = CC(g('D', 'Economy shrank by a fifth; currency collapse and conscription.', '经济萎缩五分之一；货币崩溃与征兵。'),
                 g('D', 'Lost much of the borderlands to rebel offensives.', '于叛军攻势中失去大片边疆。'), MMC, TD,
                 g('D', 'State authority collapsed across much of the country.', '国家权威于全国大部地区崩溃。'),
                 g('D', 'Over three million displaced; health and schools broke down.', '逾三百万人流离；卫生与教育崩坏。'))
RT[MMR][2021] = MMR_LATE_EN
RT[MMR][2026] = CC(g('D', 'War economy, sanctions and currency collapse continuing.', '战争经济、制裁与货币崩溃延续。'),
                   g('D', 'Army regaining some towns but much territory still lost.', '军队收复部分城镇，然大片领土仍失。'), MMC, TD,
                   g('D', 'Military-backed government after a disputed election; civil war continuing.', '有争议之选举后军方支持之政府；内战延续。'),
                   g('D', 'Millions displaced; services broken in war zones.', '数百万人流离；战区服务崩坏。'))
VNC = CUL_C('Vietnamese national culture in quốc ngữ of regional reach.', '国语字书写之越南民族文化，影响及于本区域。')
RT[DRV] = {1945: CC(g('D', 'War and the famine legacy; blockade.', '战争与饥荒遗绪；封锁。'),
                    g('A', 'Defeated France at Điện Biên Phủ (1954).', '于奠边府击败法国（1954年）。'), VNC, TD,
                    g('C', 'Party-led administration in base areas under war.', '战时根据地之党领导行政。'),
                    g('D', 'Famine of 1945 and war; mass literacy campaign begun.', '1945年饥荒与战争；开始大规模扫盲。')),
           1954: CC(g('C', 'Soviet-bloc aid, collectivisation and first five-year plan.', '苏联集团援助、合作化与第一个五年计划。'),
                    g('B', 'Built a large army and sustained the southern insurgency.', '建成大军并支撑南方武装斗争。'), VNC, TC,
                    g('B', 'Disciplined party-state; land reform excesses rectified.', '纪律严明之党国；纠正土改过火。'),
                    g('C', 'Near-universal literacy drive and basic health network.', '近乎普及之扫盲与基层卫生网。')),
           1965: CC(g('D', 'Bombing wrecked industry and transport; aid-dependent.', '轰炸毁坏工业与交通；依赖援助。'),
                    g('A', 'Outlasted American power and conquered the South (1975).', '挺过美国之力量并攻取南方（1975年）。'), VNC, TC,
                    g('B', 'Mobilised society for total war with cohesion.', '社会动员以进行总体战，凝聚力强。'),
                    g('C', 'Schools and clinics dispersed to survive bombing.', '学校与诊所疏散以避轰炸。'))}
RT[SRV] = {1976: CC(g('D', 'Collectivisation of the south, embargo and hyperinflation.', '南方合作化、禁运与恶性通胀。'),
                    g('B', 'Overthrew the Khmer Rouge and held off China (1979).', '推翻红色高棉并抵御中国（1979年）。'), VNC, TC,
                    g('C', 'Rigid party-state; re-education camps.', '僵化之党国；再教育营。'),
                    g('C', 'Boat people exodus; food shortages.', '船民外逃；粮食短缺。')),
           1986: CC(g('B', 'Market reform; growth near 6–7% and an export manufacturing hub.', '市场改革；增长约6—7%，成为出口制造中心。'),
                    g('B', 'One of the region\'s largest and most capable armies.', '本区域最大且最具战力之军队之一。'), VNC,
                    g('B', 'Major electronics assembly base (Samsung, Intel).', '重要电子组装基地（三星、英特尔）。'),
                    g('B', 'Stable party rule with anti-corruption campaigns.', '党之统治稳定，兼反腐运动。'),
                    g('B', 'Poverty fell from about 58% (1993) to under 5%.', '贫困率自约58%（1993年）降至5%以下。'))}
LAC = CUL_C('Lao Buddhist culture of local reach.', '老挝佛教文化，影响限于本地。')
RT[LAK] = {1953: CC(g('D', 'Subsistence economy dependent on French and American aid.', '依赖法美援助之自给经济。'),
                    g('D', 'Could not secure the north against the Pathet Lao.', '无力保住北部以防巴特寮。'), LAC, TD,
                    g('D', 'Coups and collapsing coalitions.', '政变与联合政府瓦解。'),
                    g('D', 'Few schools or clinics outside the towns.', '城镇以外学校与诊所甚少。')),
           1962: CC(g('D', 'Aid-dependent war economy.', '依赖援助之战争经济。'),
                    g('D', 'Royal army relied on Hmong irregulars and US airpower.', '王国军队依赖苗族非正规军与美国空中力量。'), LAC, TD,
                    g('D', 'Nominal neutrality; the state controlled only part of the country.', '名义中立；国家仅控制部分国土。'),
                    g('D', 'Heavy bombing and mass displacement.', '猛烈轰炸与大规模流离。'))}
RT[LPR] = {1975: CC(g('D', 'Collectivisation failed; dependent on Soviet-bloc aid.', '合作化失败；依赖苏联集团援助。'),
                    g('C', 'Crushed royalist and Hmong resistance with Vietnamese troops.', '借越南军队镇压王党与苗族抵抗。'), LAC, TD,
                    g('C', 'Firm one-party control; re-education camps.', '一党控制牢固；再教育营。'),
                    g('D', 'A tenth of the people fled; services minimal.', '十分之一人口出逃；服务极少。')),
           1986: CC(g('C', 'Market reforms; hydropower and mining exports; debt distress.', '市场改革；水电与矿产出口；债务困境。'),
                    g('D', 'Small army; no external wars.', '小规模军队；无对外战争。'), LAC, TD,
                    g('C', 'Stable one-party rule with weak rule of law.', '一党统治稳定而法治薄弱。'),
                    g('C', 'Poverty halved; HDI about 0.62.', '贫困减半；人类发展指数约0.62。'))}
KHC = g('B', 'Revival of Khmer arts and New Khmer Architecture; Royal Ballet renowned abroad.', '高棉艺术复兴与新高棉建筑；王家芭蕾享誉海外。')
RT[KHS] = {1953: CC(g('C', 'Rice and rubber exports; nationalisations and aid loss slowed growth after 1963.', '大米与橡胶出口；1963年后国有化与失去援助拖慢增长。'),
                    g('D', 'Small army relying on neutrality; Vietnamese sanctuaries on its soil.', '依恃中立之小规模军队；越方于其境内设庇护所。'), KHC, TD,
                    g('C', 'Sihanouk\'s personal dominance gave stability until rising unrest (1967).', '西哈努克之个人主导带来稳定，至动荡加剧（1967年）。'),
                    g('C', 'Rapid growth of schools and the first universities.', '学校快速增长，首批大学建立。'))}
RT[SOV] = {1954: CC(g('D', 'Partition and refugees; French withdrawal.', '分治与难民；法国撤离。'),
                    g('C', 'Defeated the Bình Xuyên and the sects (1955).', '击败平川派与诸教派（1955年）。'), VNC, TD,
                    g('C', 'Diệm consolidated power against rivals.', '吴廷琰排除对手巩固权力。'),
                    g('D', 'About 800,000 refugees from the North to resettle.', '约80万北方难民待安置。'))}
RT[RVN] = {1955: CC(g('C', 'Rice and rubber with heavy American aid.', '大米与橡胶，倚重美援。'),
                    g('C', 'US-built army losing ground to the Viet Cong.', '美国建立之军队对越共节节失利。'), VNC, TC,
                    g('C', 'Personal and family rule; the Buddhist crisis.', '个人与家族统治；佛教危机。'),
                    g('C', 'Land reform limited; strategic hamlets resented.', '土改有限；战略村招致怨恨。')),
           1963: CC(g('C', 'War economy kept afloat by American spending.', '战争经济靠美国开支维持。'),
                    g('C', 'Depended on American combat troops from 1965.', '1965年起依赖美军战斗部队。'), VNC, TC,
                    g('D', 'Repeated coups and unstable juntas.', '政变频仍，军政府不稳。'),
                    g('C', 'Refugees from the countryside crowded the cities.', '乡村难民涌入城市。')),
           1967: CC(g('C', 'Land to the tiller (1970); dependence on aid.', '耕者有其田（1970年）；依赖援助。'),
                    g('C', 'Large army that collapsed in 1975 after US withdrawal.', '大军于美国撤离后在1975年崩溃。'), VNC, TC,
                    g('C', 'Elected presidency with corruption and repression.', '民选总统制而有腐败与压制。'),
                    g('C', 'War displacement; urban schooling expanded.', '战乱流离；城市教育扩展。'))}
RT[KHR] = {1970: CC(g('D', 'War and inflation destroyed the rural economy.', '战争与通胀摧毁农村经济。'),
                    g('D', 'Army routed by North Vietnamese forces (1970–1971).', '军队为北越部队击溃（1970—1971年）。'), CUL_C('Khmer national culture of local reach.', '高棉民族文化，影响限于本地。'), TD,
                    g('D', 'Narrow military government losing the countryside.', '狭隘之军政府失去乡村。'),
                    g('D', 'Millions of refugees fled to the towns.', '数百万难民逃入城镇。')),
           1972: CC(g('D', 'Besieged economy surviving on American aid.', '受困经济靠美援维持。'),
                    g('D', 'Defeated by the Khmer Rouge (1975).', '为红色高棉所败（1975年）。'), CUL_C('Khmer national culture of local reach.', '高棉民族文化，影响限于本地。'), TD,
                    g('D', 'Rigged election and an invalid president.', '舞弊之选举与病弱之总统。'),
                    g('D', 'Phnom Penh swollen with refugees and hunger.', '金边难民充斥，饥馑蔓延。'))}
DKX = CC(g('D', 'Money, markets and trade abolished; famine.', '废除货币、市场与贸易；饥荒。'),
         g('D', 'Raided Vietnam and was overthrown in two weeks.', '袭扰越南，两周内被推翻。'),
         g('D', 'Religion, schools and books destroyed.', '宗教、学校与书籍遭毁。'), g('D', 'Hospitals and machines abandoned; experts killed.', '医院与机器废弃；专业人员被杀。'),
         g('D', 'Purges and terror; the state devoured itself.', '清洗与恐怖；国家自噬。'),
         g('D', 'Genocide of about a quarter of the population.', '约四分之一人口遭种族灭绝。'))
RT[DK] = {1975: DKX, 1979: CC(g('D', 'No economy beyond aid, smuggling and camps.', '除援助、走私与营地外无经济。'), g('D', 'Guerrilla war from Thai sanctuary.', '自泰国庇护地之游击战。'),
                                g('D', 'No cultural life beyond propaganda.', '除宣传外无文化生活。'), TD, g('D', 'A government in the jungle and refugee camps.', '丛林与难民营中之政府。'),
                                g('D', 'Camp populations held by force.', '营地人口受强力控制。'))}
RT[PRK] = {1979: CC(g('D', 'Rebuilt from zero after famine; Soviet-bloc aid only.', '饥荒后从零重建；仅有苏联集团援助。'),
                    g('D', 'Depended on the Vietnamese army against the resistance.', '依赖越南军队对抗抵抗力量。'), CUL_C('Revived Buddhism, schools and Khmer arts under controls.', '在管控下恢复佛教、学校与高棉艺术。'), TD,
                    g('C', 'Rebuilt a state apparatus with Vietnamese advisers.', '在越南顾问下重建国家机器。'),
                    g('C', 'Reopened schools and clinics; families reunited.', '重开学校与诊所；家庭团聚。')),
           1989: CC(g('D', 'Market reforms and private property, low incomes.', '市场改革与私有产权，收入低下。'),
                    g('D', 'Held its own after the Vietnamese withdrawal, but barely.', '越军撤出后勉强自保。'), CUL_C('Buddhism restored as state religion.', '恢复佛教为国教。'), TD,
                    g('C', 'Kept administration through the peace process.', '和平进程中维持行政。'),
                    g('C', 'Slow recovery; mines and returnees.', '缓慢恢复；地雷与返乡者。'))}
KCC = CUL_C('Angkor heritage and Khmer culture of regional reach.', '吴哥遗产与高棉文化，影响及于本区域。')
RT[KOC] = {1993: CC(g('C', 'Aid-led recovery and garment exports begin.', '援助带动之复苏，制衣出口起步。'),
                    g('D', 'Fighting the Khmer Rouge with a factional army.', '以派系军队对抗红色高棉。'), KCC, TD,
                    g('D', 'Two rival prime ministers and two armies.', '两位对立之首相与两支军队。'),
                    g('C', 'Mines, poverty and weak services.', '地雷、贫困与薄弱之服务。')),
           1997: CC(g('C', 'Garments and tourism; growth near 7%.', '制衣与旅游；增长约7%。'),
                    g('D', 'Small army; no external wars.', '小规模军队；无对外战争。'), KCC, TD,
                    g('C', 'CPP dominance with patronage; the Khmer Rouge tribunal.', '人民党主导与庇护；红色高棉审判庭。'),
                    g('C', 'Poverty fell sharply; HDI about 0.59.', '贫困大幅下降；人类发展指数约0.59。')),
           2017: CC(g('C', 'Lower-middle income; Chinese investment and construction.', '中低收入；中国投资与建设。'),
                    g('D', 'Lost the border fighting with Thailand (2025).', '2025年与泰国之边境战失利。'), KCC, TD,
                    g('C', 'One-party parliament and dynastic succession.', '一党议会与世袭继承。'),
                    g('C', 'HDI about 0.60; improving health indicators.', '人类发展指数约0.60；卫生指标改善。'))}
RSRC = {THA: 'enwiki;britannica_thailand', DRV: 'enwiki;loc_vietnam', SRV: 'enwiki;loc_vietnam', KHS: 'enwiki;loc_cambodia', DK: 'enwiki;loc_cambodia', PRK: 'enwiki;loc_cambodia', KOC: 'enwiki;loc_cambodia'}
for pid in B11:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in B11:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. Wikidata: the new polity is queried by its enwiki title; nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B11:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
