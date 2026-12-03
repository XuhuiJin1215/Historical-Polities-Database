"""S144 — S3-G02-B10b: the maritime states since 1898 (Indonesia, the Philippines, Malaya and Malaysia, Singapore, Brunei
Darussalam, Timor-Leste; add the First Philippine Republic). PROPOSED 2026-11-14. Report
notes/sessions/2026-11-14-S144-G02-B10b.md. Template: changes/S143_G02_B10a.py.

One batch under W6 (about 18 phases and about 100 ruler rows).
Records: Republic of Negros i3 (C131), Republic of Zamboanga i3 (C132), Darul Islam i3 (C149), PRRI and Permesta i3 (C150).

Switches (recommendation first; see the report):
  D1 Malaya and Malaysia: 'a' one polity from 1957 (the Federation of Malaya renamed and enlarged in 1963: same constitution,
                              UN seat and treaties; v1.19 (b) does not apply, since North Borneo, Sarawak and Singapore were
                              not polities) | 'b' two polities, as now (lineage L0022).
  D2 First Philippine Republic's end: 'a' 1901, Aguinaldo's capture and oath of allegiance | 'b' 1899, the regular army
                              dispersed and the last capital (Tarlac) lost in November 1899.
  D3 Timor-Leste's government type: 'a' parliamentary republic (the government is formed by and answers to parliament; the
                              president's powers are mainly a veto and reserve powers): president + prime minister rows |
                              'b' semi-presidential (enwiki's label): president only (A.3) |
                              'c' semi-presidential, premier-presidential, with standards v1.45 (broad definition; A.3 roles by
                              subtype): president + prime minister rows. Xuhui chose c (2026-11-14).

Run from the repo root:  python changes/S144_G02_B10b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3')
SW = {k: os.environ.get(f'S144_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in (SW['D1'], SW['D2'])) and SW['D3'] in 'abc', SW
A1, A2 = (SW[k] == 'a' for k in ('D1', 'D2'))
A3 = SW['D3'] in 'ac'          # prime-minister rows for Timor-Leste
C3 = SW['D3'] == 'c'           # standards v1.45
d = Data('.', session='S144')
DATE = '2026-11-14'
W = 'enwiki'
SEA = 'reg.southeast_asia'
IDN, PHL, MLA, MYS, SGP, BRN, TLS = 'P01141', 'P01121', 'P01153', 'P01196', 'P01207', 'P01286', 'P01345'
USA, NL, UK, ESP, JPN, BRU_OLD = 'P00895', 'P00950', 'P00859', 'P01037', 'P01032', 'P00665'
FPR_END = 1901 if A2 else 1899

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_indonesia', 'Encyclopaedia Britannica, "Indonesia" (history: Independent Indonesia to 1965)', 'https://www.britannica.com/place/Indonesia/Independent-Indonesia-to-1965', DATE,
         'Read through search extracts: the initial federal constitution of 1949 was replaced in 1950 by a unitary but still provisional constitution; the cabinets of Wilopo (April 1952–June 1953), Ali Sastroamidjojo (July 1953–July 1955), Burhanuddin Harahap (August 1955–March 1956) and Ali again (March 1956–March 1957); when the Constituent Assembly failed to agree, Sukarno introduced the 1945 constitution by presidential decree on 5 July 1959'),
        ('uca_dadm_indonesia', 'University of Central Arkansas, Dynamic Analysis of Dispute Management (DADM) Project, "30. Indonesia (1949–present)"', 'https://uca.edu/politicalscience/dadm-project/asiapacific-region/indonesia-1949-present', DATE,
         'Read through a search extract: the Republic of Indonesia was formally established on 17 August 1950 and Natsir formed a government on 6 September 1950; Sukarno dissolved the Constituent Assembly and restored the 1945 constitution on 5 July 1959, Djuanda resigned on 6 July and Sukarno formed a government as prime minister on 9 July 1959; Sukarno was deposed in a military coup led by Lt. Gen. Suharto on 11 March 1966'),
        ('britannica_aguinaldo', 'Encyclopaedia Britannica, "Emilio Aguinaldo"', 'https://www.britannica.com/biography/Emilio-Aguinaldo', DATE,
         'Read through a search extract: on 23 January 1899 the Malolos Constitution, by which the Philippines was declared a republic, was proclaimed; in November 1899 the Filipinos resorted to guerrilla warfare; Aguinaldo was captured at Palanan on 23 March 1901 and took an oath of allegiance to the United States'),
        ('britannica_phil_am_war', 'Encyclopaedia Britannica, "Philippine-American War" (The guerrilla campaign)', 'https://www.britannica.com/event/Philippine-American-War/The-guerrilla-campaign', DATE,
         'Read through a search extract: the Filipino government had fled northward; in November 1899 the Filipinos resorted to guerrilla warfare; the organized insurrection effectively ended with the capture of Aguinaldo on 23 March 1901'),
        ('un_member_malaysia', 'United Nations, Member States: "Malaysia"', 'https://www.un.org/en/node/122901', DATE,
         'Read through a search extract: the Federation of Malaya joined the United Nations on 17 September 1957; on 16 September 1963 its name was changed to Malaysia, following the admission to the new federation of Singapore, Sabah (North Borneo) and Sarawak'),
        ('wipo_malaysia_icao', 'WIPO Lex, treaty remarks for Malaysia (citing the notification of the Government of Malaysia to ICAO, 17 September 1963)', 'https://www.wipo.int/wipolex/fr/treaties/parties/remarks/MY/932', DATE,
         'Read through a search extract: on 17 September 1963 the Government of Malaysia informed ICAO that "constitutionally Malaysia as successor State to the Federation of Malaya remains one and the same entity"'),
        ('britannica_singapore', 'Encyclopaedia Britannica, "Singapore"', 'https://www.britannica.com/place/Singapore', DATE,
         'Read through a search extract: Singapore first joined the Federation of Malaysia on its formation in 1963 but seceded to become an independent state on 9 August 1965'),
        ('britannica_east_timor', 'Encyclopaedia Britannica (Britannica Kids, students edition), "East Timor"', 'https://kids.britannica.com/students/article/East-Timor/384947', DATE,
         'Read through a search extract: a former Portuguese colony forcibly annexed by Indonesia in 1976, East Timor officially declared its independence on 20 May 2002 and joined the UN on 27 September 2002 as Timor-Leste'),
        ('loc_philippines', 'Library of Congress, Federal Research Division, Philippines: A Country Study (1991), "Independence"', 'https://countrystudies.us/philippines/22.htm', DATE,
         'Read through a search extract: the transition to independence was scheduled for 4 July 1946; on 4 July 1946 Roxas became the first president of the independent Republic of the Philippines'),
        ('un_wpp2024', 'United Nations, World Population Prospects 2024 (estimates 1950–2025), read in the tables of the enwiki articles "Demographics of Indonesia", "Demographics of the Philippines", "Demographics of Brunei" and "Demographics of Timor-Leste"', 'https://population.un.org/wpp/', DATE,
         'Figures used: Indonesia 69.57 M (1950), 86.05 M (1959), 103.56 M (1966), 207.86 M (1998), 285.72 M (2025); Philippines 18.43 M (1946, national figure), 38.99 M (1972), 56.00 M (1986), 112.73 M (2024); Brunei 0.459 M (2025); Timor-Leste 1.30 M (2020)'),
        ('dosm_malaysia', 'Department of Statistics Malaysia, population estimates and census counts, read in the tables of enwiki "Demographics of Malaysia"', 'https://www.dosm.gov.my/', DATE,
         'Figures used: 6.28 M (1957, Federation of Malaya census), 8.92 M (1963), 10.50 M (1969), 18.10 M (1990), 34.30 M (2025)'),
        ('singstat', 'Department of Statistics Singapore, total population series, read in the tables of enwiki "Demographics of Singapore"', 'https://www.singstat.gov.sg/', DATE,
         'Figures used: 1.887 M (1965), 3.047 M (1990), 6.111 M (2025); land area 581.5 km² (1965) to 736.3 km² (2025) by reclamation')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('titles', id='title.chairman_of_the_emergency_government', en='Chairman of the Emergency Government', zh='紧急政府主席', gender='n', source=W,
           note_en='Head of the Emergency Government of the Republic of Indonesia (PDRI) in Sumatra while Sukarno and Hatta were held by the Dutch (1948–1949)',
           note_zh='苏加诺与哈达为荷兰所囚期间，印度尼西亚共和国紧急政府（设于苏门答腊）之首脑（1948—1949年）')
d.add_term('titles', id='title.president_of_the_revolutionary_government', en='President of the Revolutionary Government', zh='革命政府总统', gender='n', source=W,
           note_en='Aguinaldo\'s title from the decree of 23 June 1898 until the Malolos Constitution (January 1899)',
           note_zh='阿奎纳多自1898年6月23日之令至马洛洛斯宪法（1899年1月）期间之称号')
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh)
        if req:
            d.request_wikidata('places', pid_, req)
term('place.yogyakarta', 'Yogyakarta', '日惹', 'Yogyakarta', '日惹', 'IDN', 'Yogyakarta',
     'Capital of the Republic of Indonesia during the revolution (January 1946 – December 1949)', '革命期间印度尼西亚共和国之首都（1946年1月—1949年12月）')
term('place.malolos', 'Malolos', '马洛洛斯', 'Malolos, Bulacan', '布拉干省马洛洛斯', 'PHL', 'Malolos',
     'Seat of Aguinaldo\'s government and of the Malolos Congress (September 1898 – March 1899)', '阿奎纳多政府与马洛洛斯议会之驻地（1898年9月—1899年3月）')
term('place.quezon_city', 'Quezon City', '奎松城', 'Quezon City', '奎松城', 'PHL', 'Quezon City',
     'Official capital of the Philippines 1948–1976 (Republic Act 333)', '1948—1976年菲律宾之法定首都（共和国第333号法令）')
term('place.putrajaya', 'Putrajaya', '布城', 'Putrajaya', '布城', 'MYS', 'Putrajaya',
     'Federal administrative centre of Malaysia, the seat of the prime minister\'s office from 1999', '马来西亚联邦行政中心，1999年起为首相署所在地')

if C3:
    d.set_term('government_types', 'gov.rep.semi_presidential', source=W, reason='standards v1.45 (S144 D3 c)',
               definition_en='A directly elected president with a fixed term beside a prime minister and cabinet responsible to parliament (v1.45). Subtypes: president-parliamentary (the PM answers to the president: president only) and premier-presidential (the government run by the PM: president + head of government)',
               definition_zh='直选、任期固定之总统与对议会负责之总理及内阁并立（v1.45）。亚型：总统—议会制（总理对总统负责：仅列总统）与总理—总统制（政府由总理主持：列总统与政府首脑）',
               roles='head_of_state;head_of_government')

# ------------------------------------------------------------------ 1. D1: Malaya and Malaysia
if A1:
    d.merge(MYS, MLA, reason_en='S3-G02-B10b (S144) D1 a: the Federation of Malaya renamed Malaysia and enlarged by North Borneo, Sarawak and Singapore on 16 September 1963 under its own amended constitution (Malaysia Act, No. 26 of 1963), keeping its UN seat and treaties (UN; Malaysia\'s notification to ICAO, 17 September 1963: "one and the same entity"); v1.19 (b) does not apply, since the colonies joined were not polities (as Great Britain and Ireland 1801, S52 D9)',
            reason_zh='S3-G02-B10b（S144）D1 a：马来亚联合邦依其修订之宪法（1963年第26号《马来西亚法令》）于1963年9月16日更名马来西亚，并纳入北婆罗洲、砂拉越与新加坡，保留其联合国席位与条约（联合国；马来西亚1963年9月17日致国际民航组织之通知：“同一实体”）；v1.19 (b) 不适用，因所并殖民地并非政权（同1801年之大不列颠与爱尔兰，S52 D9）',
            source='un_member_malaysia;wipo_malaysia_icao;enwiki')
    d.join_spans(MYS, source='un_member_malaysia;enwiki', reason='S144 D1 a: renaming and growth, not re-proclamation (§3.1 v1.7, v1.19)')
    lin = next(x for x in d.t['lineages'] if x['lineage_id'] == 'L0022')
    d.t['lineages'].remove(lin)
    d.polity(MYS)['lineage_id'] = ''
    d.t['retired_ids'].append({'id': 'L0022', 'replaced_by': MYS, 'reason_en': 'S144 D1 a: the Federation of Malaya and Malaysia are one polity; the lineage had no other members',
                               'reason_zh': 'S144 D1 a：马来亚联合邦与马来西亚为同一政权；该谱系无其他成员', 'session': 'S144'})
    d._touch('lineages', 'polities', 'retired_ids')
    d._note('delete_row', 'L0022', 'lineages: ' + str(lin) + ' (S144 D1 a: one polity)', 'enwiki')
MALAYA = None if A1 else MLA

d.set_polity(IDN, enwiki='Indonesia', source=W)
d.set_polity(PHL, enwiki='Philippines', source=W)
d.set_polity(MYS, enwiki='Malaysia', founder_en='Tunku Abdul Rahman' if A1 else 'Tunku Abdul Rahman', founder_zh='东古·阿卜杜勒·拉赫曼', source=W)
if not A1:
    d.set_polity(MLA, enwiki='Federation of Malaya', founder_en='Tunku Abdul Rahman', founder_zh='东古·阿卜杜勒·拉赫曼', source=W)
d.set_polity(SGP, enwiki='Singapore', founder_en='Lee Kuan Yew', founder_zh='李光耀', source=W)
d.set_polity(BRN, enwiki='Brunei', source=W)
d.set_polity(TLS, enwiki='Timor-Leste', source=W)

# ------------------------------------------------------------------ 2. add: the First Philippine Republic (S128 C130)
FPR_PH = [P(1898, 1899, 'Dictatorial and Revolutionary governments', '独裁政府与革命政府',
            'Short phase: a mandatory boundary (a change of government type). From Aguinaldo\'s dictatorial government (24 May 1898) and the declaration of independence (12 June 1898): the Revolutionary Government of 23 June 1898 and the liberation of most of the islands from Spain, the Malolos Congress (September 1898), until the Malolos Constitution (January 1899).',
            '短阶段：强制分界（政体变更）。自阿奎纳多之独裁政府（1898年5月24日）与独立宣言（1898年6月12日）起：1898年6月23日之革命政府与诸岛大部自西班牙解放，马洛洛斯议会（1898年9月），至马洛洛斯宪法（1899年1月）止。')]
if A2:
    FPR_PH.append(P(1899, 1901, 'Malolos Republic', '马洛洛斯共和国',
                    'Short phase: a mandatory boundary (a change of government type). From the Malolos Constitution and Aguinaldo\'s election as president (23 January 1899): the Philippine–American War from February 1899, the government\'s retreat from Malolos to Tarlac, the dispersal of the army into guerrilla commands (November 1899), until Aguinaldo\'s capture (March 1901).',
                    '短阶段：强制分界（政体变更）。自马洛洛斯宪法与阿奎纳多当选总统（1899年1月23日）起：1899年2月起之美菲战争，政府自马洛洛斯退至打拉，军队分散为游击指挥部（1899年11月），至阿奎纳多被俘（1901年3月）止。'))
else:
    FPR_PH.append(P(1899, 1899, 'Malolos Republic', '马洛洛斯共和国',
                    'Short phase: a mandatory boundary (a change of government type). From the Malolos Constitution and Aguinaldo\'s election as president (23 January 1899): the Philippine–American War from February 1899 and the government\'s retreat from Malolos to Tarlac, until the dispersal of the army into guerrilla commands and the loss of Tarlac (November 1899).',
                    '短阶段：强制分界（政体变更）。自马洛洛斯宪法与阿奎纳多当选总统（1899年1月23日）起：1899年2月起之美菲战争与政府自马洛洛斯退至打拉，至军队分散为游击指挥部及打拉失守（1899年11月）止。'))
FPR_START_EN = ('S3-G02-B10b (S144), S128 C130: the Philippine revolutionary state of Emilio Aguinaldo. Counted from 1898, the first government holding territory (I3 case note, S32): returned from Hong Kong, Aguinaldo proclaimed a dictatorial government at Cavite (24 May 1898), declared independence at Kawit (12 June), replaced it by the Revolutionary Government (23 June) and by the end of 1898 held most of Luzon outside Manila and much of the Visayas; the Malolos Constitution made it the Philippine Republic (23 January 1899). Nominal start: 1899 (the Malolos Republic inaugurated). '
                + 'Unrecognised by any state, it had its own army, revenue (the national loan of 1898), provincial governments and envoys (Agoncillo in Washington and Paris): I1 is met in practice. The Treaty of Paris (December 1898), by which Spain ceded the islands to the United States, is a claim, not control (§7b D5). The Biak-na-Bato and Tejeros governments are recorded (S128 C128, C129). ')
FPR_START_ZH = ('S3-G02-B10b（S144），S128 C130：埃米利奥·阿奎纳多之菲律宾革命国家。自1898年起算，即首个据有领土之政府（I3案例说明，S32）：阿奎纳多自香港归国，于甲米地宣布独裁政府（1898年5月24日），于甲维特宣布独立（6月12日），继以革命政府（6月23日），至1898年底据有马尼拉以外吕宋之大部及米沙鄢之多处；马洛洛斯宪法使其成为菲律宾共和国（1899年1月23日）。名义起始：1899年（马洛洛斯共和国成立）。'
                + '未获任何国家承认，然有自己之军队、财政（1898年之国债）、省政府与使节（阿冈西略赴华盛顿与巴黎）：事实上合I1。西班牙将诸岛割予美国之巴黎条约（1898年12月）属宣称而非控制（§7b D5）。破石洞与特赫罗斯政府已记录（S128 C128、C129）。')
if A2:
    FPR_END_EN = ('Ends in 1901 (S144 D2 a): after the American victory in the conventional war the government was itinerant from November 1899, when Aguinaldo dispersed the army into guerrilla commands under regional generals who still held much of the countryside; captured at Palanan on 23 March 1901, he took an oath of allegiance to the United States (1 April) and called on Filipinos to accept American sovereignty (19 April 1901) (Britannica: the organized insurrection ended with his capture). Nominal end: 1902 (Miguel Malvar, considered by some his successor, surrendered on 16 April 1902). ')
    FPR_END_ZH = ('止于1901年（S144 D2 a）：常规战争为美军所胜后，政府自1899年11月起流动无定，阿奎纳多将军队分散为由地方将领统率之游击指挥部，彼等仍据有大片乡间；1901年3月23日于巴拉南被俘，其宣誓效忠美国（4月1日）并号召菲律宾人接受美国主权（1901年4月19日）（大英百科：有组织之起义随其被俘而结束）。名义终止：1902年（或被视为其继任者之米格尔·马尔瓦尔于1902年4月16日投降）。')
else:
    FPR_END_EN = ('Ends in 1899 (S144 D2 b): at the Bayambang conference of 13 November 1899 Aguinaldo dispersed the regular army into guerrilla commands, and American troops occupied Tarlac, the last capital, the same day; from then on the government held no defined territory (I3; Britannica: in November 1899 the Filipinos resorted to guerrilla warfare). Nominal end: 1901 (Aguinaldo captured at Palanan on 23 March and his oath of allegiance to the United States). ')
    FPR_END_ZH = ('止于1899年（S144 D2 b）：1899年11月13日之巴扬邦会议上阿奎纳多将正规军分散为游击指挥部，美军同日占领最后之首都打拉；此后政府不复据有确定之领土（I3；大英百科：1899年11月菲律宾人转入游击战）。名义终止：1901年（阿奎纳多于3月23日在巴拉南被俘并宣誓效忠美国）。')
FPR = d.add_polity(fields={'region_id': SEA, 'evidence_tier': 'A', 'present_day_codes': 'PHL', 'name_en': 'First Philippine Republic', 'name_zh': '菲律宾第一共和国',
                           'enwiki': 'First Philippine Republic', 'founder_en': 'Emilio Aguinaldo', 'founder_zh': '埃米利奥·阿奎纳多'},
                   spans=[{'start': 1898, 'end': FPR_END, 'certainty': 'certain', 'source': 'enwiki;britannica_aguinaldo;britannica_phil_am_war',
                           'note_en': (FPR_START_EN + FPR_END_EN + T_A[0] + 'the decrees, the Malolos Constitution and the American military records, contemporary.').strip(),
                           'note_zh': (FPR_START_ZH + FPR_END_ZH + T_A[1] + '诸令、马洛洛斯宪法与美军记录，同时代。').strip()}],
                   phases=FPR_PH, ratings={}, source='enwiki;britannica_aguinaldo', reason_en='S3-G02-B10b (S144): S128 C130 tested, the First Philippine Republic added (I1 in practice, I3)')
d.add_lineage('Philippines', '菲律宾', [FPR, PHL], source=W,
              note_en='The First Republic (1898–1901) and the Republic of the Philippines (1946–), separated by American rule and the Japanese occupation (§3.3: interruption over 25 years, a new polity)',
              note_zh='第一共和国（1898—1901年）与菲律宾共和国（1946年—），其间为美国统治与日本占领（§3.3：中断逾25年，为新政权）')

# ------------------------------------------------------------------ 3. names
NAMES = [(IDN, 'alternative', 'Indonesia', '印度尼西亚', '', '', 'Short form', '简称'),
         (FPR, 'alternative', 'Malolos Republic', '马洛洛斯共和国', '', '', 'Historiographic name, after the first capital (enwiki)', '史学之称，取其首都名（英文维基）'),
         (FPR, 'official', 'Revolutionary Government of the Philippines', '菲律宾革命政府', '1898', '1899', 'Official name from the decree of 23 June 1898 (Gobierno Revolucionario de Filipinas)', '1898年6月23日之令所定正式名称'),
         (FPR, 'official', 'Philippine Republic (República Filipina)', '菲律宾共和国（República Filipina）', '1899', str(FPR_END), 'Official name under the Malolos Constitution', '马洛洛斯宪法下之正式名称'),
         (PHL, 'historiographic', 'Third Philippine Republic', '菲律宾第三共和国', '1946', '1972', 'Conventional numbering of the republic under the 1935 constitution', '1935年宪法下共和国之惯常编号'),
         (PHL, 'historiographic', 'Fourth Philippine Republic', '菲律宾第四共和国', '1981', '1986', 'Conventional numbering after the lifting of martial law (1981)', '解除戒严（1981年）后之惯常编号'),
         (PHL, 'historiographic', 'Fifth Philippine Republic', '菲律宾第五共和国', '1986', '', 'Conventional numbering under the 1987 constitution', '1987年宪法下之惯常编号'),
         (BRN, 'official', 'Negara Brunei Darussalam', '文莱达鲁萨兰国', '1984', '', 'Official Malay name', '马来语正式名称'),
         (TLS, 'alternative', 'East Timor', '东帝汶', '', '', 'English name in common use', '通行英文名'),
         (SGP, 'alternative', 'Singapore', '新加坡', '', '', 'Short form', '简称')]
if A1:
    NAMES.append((MYS, 'official', 'Federation of Malaya (Persekutuan Tanah Melayu)', '马来亚联合邦', '1957', '1963', 'Official name until 16 September 1963 (Malaysia Act 1963, s. 4)', '至1963年9月16日之正式名称（1963年马来西亚法令第4节）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans of the existing polities
IDN_NOTE_EN = ('S3-G02-B10b (S144): the Republic proclaimed by Sukarno and Hatta on 17 August 1945. It held Java and Sumatra in part through the revolution against the returning Dutch (two Dutch offensives, 1947 and 1948; the capital at Yogyakarta 1946–1949; the Emergency Government in Sumatra while the leaders were captive, December 1948 – July 1949), so the span starts in 1945 (I1, I3). Nominal start: 1949 (the Netherlands transferred sovereignty on 27 December 1949 at the Round Table Conference). '
               + 'The transfer was made to the Republic of the United States of Indonesia, a federation of the Republic with the Dutch-created states (recorded i2_t3, X0301), which the Republic absorbed: the federal constitution of 1949 was replaced by a unitary provisional constitution on 17 August 1950 (Britannica; DADM). The federation is a phase of the Republic, not a polity of its own: a republic continues through new constitutions while the state continues (§3.1 v1.9). '
               + 'Guided Democracy (1959), the New Order (1966) and Reformasi (1998) are phases. East Timor (1976–1999) is not counted (§7b D4 b). ' + T_A[0] + 'contemporary records.')
IDN_NOTE_ZH = ('S3-G02-B10b（S144）：苏加诺与哈达于1945年8月17日宣布之共和国。革命期间抵抗卷土重来之荷兰（1947、1948年两次荷军攻势；1946—1949年都日惹；领导人被囚期间之苏门答腊紧急政府，1948年12月—1949年7月），据有爪哇与苏门答腊之部分，故时段始于1945年（I1、I3）。名义起始：1949年（1949年12月27日荷兰于圆桌会议后移交主权）。'
               + '主权移交予印度尼西亚联邦共和国，即共和国与荷兰所建诸邦（记为i2_t3，X0301）之联邦，旋为共和国所并：1949年之联邦宪法于1950年8月17日为单一制临时宪法所取代（大英百科；DADM）。联邦为共和国之一阶段而非独立政权：国家延续时共和国历新宪法而延续（§3.1 v1.9）。'
               + '指导式民主（1959年）、新秩序（1966年）与改革时代（1998年）为诸阶段。东帝汶（1976—1999年）不计入（§7b D4 b）。' + T_A[1] + '同时代记载。')
d.set_span(IDN, 1, start=1945, end='', certainty='certain', source='enwiki;britannica_indonesia;uca_dadm_indonesia', note_en=IDN_NOTE_EN, note_zh=IDN_NOTE_ZH)
d.set_span(PHL, 1, start=1946, end='', certainty='certain', source='enwiki;loc_philippines',
           note_en='S3-G02-B10b (S144): the Republic of the Philippines, independent from the United States on 4 July 1946 (Treaty of Manila), the successor of the Commonwealth of the Philippines (1935–1946), an American dependency (I2). One polity through martial law (1972), the 1973 and 1987 constitutions and the "Third", "Fourth" and "Fifth" republics (§3.1 v1.9; S20). The First Republic of 1898–1901 is its own polity (S144; §3.3, interruption over 25 years); the Second Republic of 1943–1945 is recorded i2_t3 (X0296). ' + T_A[0] + 'contemporary records.',
           note_zh='S3-G02-B10b（S144）：菲律宾共和国，1946年7月4日自美国独立（马尼拉条约），承美国属地菲律宾自治邦（1935—1946年，I2）。历戒严（1972年）、1973与1987年宪法及“第三”“第四”“第五”共和国仍为一政权（§3.1 v1.9；S20）。1898—1901年之第一共和国为独立政权（S144；§3.3，中断逾25年）；1943—1945年之第二共和国记为i2_t3（X0296）。' + T_A[1] + '同时代记载。')
MYS_NOTE_EN = ('S3-G02-B10b (S144): the federation of the Malay states, Malacca and Penang, independent from the United Kingdom on 31 August 1957, and enlarged by North Borneo (Sabah), Sarawak and Singapore as Malaysia on 16 September 1963. The Federation of Malaya was renamed Malaysia by its own amended constitution (Malaysia Act, No. 26 of 1963) and kept its UN membership and treaties (UN; Malaysia told ICAO on 17 September 1963 that it "remains one and the same entity"); the states joined were colonies, not polities, so this is growth and renaming, not a union of polities (S144 D1 a; §3.1 v1.19 (b); as Great Britain and Ireland 1801). '
               + 'Singapore left the federation on 9 August 1965. The emergency rule of the National Operations Council after the riots of May 1969 (to February 1971) suspended parliament under the same constitution. ' + T_A[0] + 'contemporary records.')
MYS_NOTE_ZH = ('S3-G02-B10b（S144）：马来诸邦与马六甲、槟城之联邦，1957年8月31日自英国独立，1963年9月16日纳入北婆罗洲（沙巴）、砂拉越与新加坡而为马来西亚。马来亚联合邦依其自身修订之宪法（1963年第26号《马来西亚法令》）更名马来西亚，保留联合国会籍与条约（联合国；马来西亚1963年9月17日告国际民航组织其“仍为同一实体”）；所并诸邦为殖民地而非政权，故属扩张与更名，非政权之联合（S144 D1 a；§3.1 v1.19 (b)；同1801年之大不列颠与爱尔兰）。'
               + '新加坡于1965年8月9日退出联邦。1969年5月骚乱后之国家行动理事会紧急统治（至1971年2月）系在同一宪法下中止议会。' + T_A[1] + '同时代记载。')
if A1:
    d.set_span(MYS, 1, start=1957, end='', certainty='certain', source='enwiki;un_member_malaysia;wipo_malaysia_icao', note_en=MYS_NOTE_EN, note_zh=MYS_NOTE_ZH)
else:
    d.set_span(MLA, 1, start=1957, end=1963, certainty='certain', source='enwiki;un_member_malaysia',
               note_en='S3-G02-B10b (S144) D1 b: the federation of the Malay states, Malacca and Penang, independent from the United Kingdom on 31 August 1957, until it was joined by North Borneo, Sarawak and Singapore and renamed Malaysia (16 September 1963), kept as a separate polity (lineage Malaysia; R1). ' + T_A[0] + 'contemporary records.',
               note_zh='S3-G02-B10b（S144）D1 b：马来诸邦与马六甲、槟城之联邦，1957年8月31日自英国独立，至1963年9月16日北婆罗洲、砂拉越与新加坡加入并更名马来西亚止，作为独立政权保留（谱系马来西亚；R1）。' + T_A[1] + '同时代记载。')
    d.set_span(MYS, 1, start=1963, end='', certainty='certain', source='enwiki;un_member_malaysia',
               note_en='S3-G02-B10b (S144) D1 b: Malaysia, from the union of the Federation of Malaya with North Borneo (Sabah), Sarawak and Singapore (16 September 1963), kept as a polity separate from the Federation of Malaya (lineage Malaysia; R1). Singapore left on 9 August 1965. ' + T_A[0] + 'contemporary records.',
               note_zh='S3-G02-B10b（S144）D1 b：马来西亚，自马来亚联合邦与北婆罗洲（沙巴）、砂拉越及新加坡联合（1963年9月16日）起，与马来亚联合邦分立为两政权（谱系马来西亚；R1）。新加坡于1965年8月9日退出。' + T_A[1] + '同时代记载。')
d.set_span(SGP, 1, start=1965, end='', certainty='certain', source='enwiki;britannica_singapore',
           note_en='S3-G02-B10b (S144): the Republic of Singapore, independent on 9 August 1965 when it left Malaysia, of which it had been a state since 1963; before that a self-governing British colony (1959–1963), not a polity (I2). Nominal start: 1963 (Lee Kuan Yew\'s declaration of independence of 31 August 1963, two weeks before Malaysia). ' + T_A[0] + 'contemporary records.',
           note_zh='S3-G02-B10b（S144）：新加坡共和国，1965年8月9日退出马来西亚而独立，1963年起为马来西亚之一州；此前为英国自治殖民地（1959—1963年），非政权（I2）。名义起始：1963年（李光耀于马来西亚成立前两周之1963年8月31日宣布独立）。' + T_A[1] + '同时代记载。')
d.set_span(BRN, 1, start=1984, end='', certainty='certain', source='enwiki;britannica_brunei',
           note_en='S3-G02-B10b (S144): Brunei Darussalam, fully independent from the United Kingdom on 1 January 1984 under the same Bolkiah house as the sultanate that ended in 1888 (P00665), but a new polity after a British protectorate whose Resident governed 1906–1959 (§3.3a v1.9, S20; interruption over 25 years, restoration_of). The constitution of 1959 restored internal self-government while Britain kept foreign affairs and defence (I2 T1) until 1984. ' + T_A[0] + 'contemporary records.',
           note_zh='S3-G02-B10b（S144）：文莱达鲁萨兰国，1984年1月1日自英国完全独立，与1888年终止之苏丹国（P00665）同属博尔基亚王室，然经英国驻扎官于1906—1959年施政之保护国后为新政权（§3.3a v1.9，S20；中断逾25年，restoration_of）。1959年宪法恢复内部自治，英国仍掌外交与防务（I2 T1）至1984年。' + T_A[1] + '同时代记载。')
d.set_span(TLS, 1, start=2002, end='', certainty='certain', source='enwiki;britannica_east_timor',
           note_en='S3-G02-B10b (S144): the Democratic Republic of Timor-Leste, independent on 20 May 2002 after the UN Transitional Administration (UNTAET, 1999–2002) that followed the independence referendum of 30 August 1999 and the end of the Indonesian occupation (1975–1999, not counted to Indonesia: §7b D4 b). Timor-Leste calls 2002 the restoration of the independence proclaimed by FRETILIN on 28 November 1975, which lasted nine days (recorded i3, X0303). Nominal start: 1975 (FRETILIN\'s proclamation of independence). ' + T_A[0] + 'contemporary records.',
           note_zh='S3-G02-B10b（S144）：东帝汶民主共和国，经1999年8月30日独立公投、印尼占领（1975—1999年，不计入印尼：§7b D4 b）结束与联合国过渡行政当局（1999—2002年）后，于2002年5月20日独立。东帝汶称2002年为恢复1975年11月28日革阵所宣布、仅存九日之独立（记为i3，X0303）。名义起始：1975年（革阵宣布独立）。' + T_A[1] + '同时代记载。')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
PH[FPR] = [x['phase_id'] for x in sorted(d.phases(FPR), key=lambda p: int(p['start']))]
rp(IDN, [P(1945, 1950, 'National Revolution', '民族革命',
           'Short phase: a rare short phase (§1a Ph5 v1.37). From the proclamation of independence (17 August 1945): the war against the returning Dutch, the Linggadjati and Renville agreements, the Madiun affair (1948), the transfer of sovereignty to the federal Republic of the United States of Indonesia (December 1949), until the return to the unitary state (August 1950).',
           '短阶段：罕见短阶段（§1a Ph5 v1.37）。自宣布独立（1945年8月17日）起：抵抗卷土重来之荷兰之战，林芽椰蒂与伦维尔协定，茉莉芬事件（1948年），主权移交联邦制之印度尼西亚联邦共和国（1949年12月），至恢复单一制国家（1950年8月）止。'),
         P(1950, 1959, 'Liberal democracy', '自由民主时期',
           'From the unitary provisional constitution (17 August 1950): parliamentary cabinets from Natsir to Djuanda, the Asian–African Conference at Bandung (1955), the first general election (1955), the Darul Islam, PRRI and Permesta rebellions and martial law (1957), until the decree of 5 July 1959.',
           '自单一制临时宪法（1950年8月17日）起：自纳席尔至朱安达之议会内阁，万隆亚非会议（1955年），首次大选（1955年），伊斯兰国、革命政府与全面斗争之叛乱及戒严（1957年），至1959年7月5日之法令止。'),
         P(1959, 1966, 'Guided Democracy', '指导式民主',
           'Short phase: a mandatory boundary (a change of government type). From the decree of 5 July 1959 restoring the 1945 constitution: Sukarno\'s personal rule balancing the army and the PKI, the West New Guinea campaign and its transfer (1962–1963), Konfrontasi with Malaysia, the 30 September Movement and the mass killings (1965–1966), until Supersemar (11 March 1966).',
           '短阶段：强制分界（政体变更）。自1959年7月5日恢复1945年宪法之法令起：苏加诺平衡军队与印尼共之个人统治，西新几内亚之战与移交（1962—1963年），与马来西亚之对抗，九三〇运动与大屠杀（1965—1966年），至“三一一命令”（1966年3月11日）止。'),
         P(1966, 1998, 'New Order', '新秩序',
           'From Supersemar (11 March 1966), which transferred executive power to Suharto: military-backed rule with Golkar, the technocrats\' development plans and the oil boom, ASEAN (1967), the occupation of East Timor (1975), until the Asian financial crisis and Suharto\'s resignation (21 May 1998).',
           '自“三一一命令”（1966年3月11日）将行政权移交苏哈托起：以专业集团党为依托之军方支持统治，技术官僚之发展计划与石油繁荣，东盟（1967年），占领东帝汶（1975年），至亚洲金融危机与苏哈托辞职（1998年5月21日）止。'),
         P(1998, '', 'Reformasi', '改革时代',
           'From Suharto\'s resignation (1998): the constitutional amendments of 1999–2002, the independence vote of East Timor (1999), decentralisation, direct presidential elections from 2004, the Aceh peace (2005) and membership of the G20.',
           '自苏哈托辞职（1998年）起：1999—2002年修宪，东帝汶独立公投（1999年），地方分权，2004年起总统直选，亚齐和平（2005年）与二十国集团成员资格。')], src='enwiki;britannica_indonesia;uca_dadm_indonesia')
rp(PHL, [P(1946, 1972, 'Third Republic', '第三共和国',
           'From independence (4 July 1946): elected presidents from Roxas to Marcos under the 1935 constitution, the Hukbalahap rebellion (1946–1954), the US bases and parity rights, until the declaration of martial law (September 1972).',
           '自独立（1946年7月4日）起：1935年宪法下自罗哈斯至马科斯之民选总统，虎克叛乱（1946—1954年），美国基地与平等权，至宣布戒严（1972年9月）止。'),
         P(1972, 1986, 'Martial law and the New Society', '戒严与新社会',
           'From Proclamation No. 1081 (September 1972): Marcos\'s rule by decree and the 1973 constitution, martial law formally lifted (1981), the assassination of Benigno Aquino Jr. (1983) and the debt crisis, until the People Power Revolution (February 1986).',
           '自第1081号公告（1972年9月）起：马科斯以令治国与1973年宪法，戒严正式解除（1981年），小贝尼尼奥·阿基诺遇刺（1983年）与债务危机，至人民力量革命（1986年2月）止。'),
         P(1986, '', 'Fifth Republic', '第五共和国',
           'From the People Power Revolution (February 1986): the 1987 constitution, coup attempts against Corazon Aquino, the closure of the US bases (1991–1992), elected presidents from Ramos to Marcos Jr., and growth led by remittances and business-process outsourcing.',
           '自人民力量革命（1986年2月）起：1987年宪法，针对科拉松·阿基诺之政变图谋，美国基地关闭（1991—1992年），自拉莫斯至小马科斯之民选总统，及以侨汇与业务流程外包带动之增长。')])
MYS_PH = [P(1963, 1991, 'Formation of Malaysia and the New Economic Policy', '马来西亚成立与新经济政策',
            'From the formation of Malaysia (16 September 1963): Konfrontasi with Indonesia, the separation of Singapore (1965), the riots of 13 May 1969 and the emergency rule of the National Operations Council, the New Economic Policy (1971–1990) and Mahathir\'s industrial drive, until the National Development Policy and Vision 2020 (1991).',
            '自马来西亚成立（1963年9月16日）起：与印尼之对抗，新加坡分离（1965年），1969年五一三骚乱与国家行动理事会之紧急统治，新经济政策（1971—1990年）与马哈蒂尔之工业化，至国家发展政策与“2020宏愿”（1991年）止。'),
          P(1991, '', 'Vision 2020 and after', '“2020宏愿”以后',
            'From the National Development Policy and Vision 2020 (1991): export manufacturing and the Multimedia Super Corridor, Putrajaya (1999), the Asian financial crisis and capital controls (1998), the first change of government at the election of 2018 and the coalition governments since.',
            '自国家发展政策与“2020宏愿”（1991年）起：出口制造业与多媒体超级走廊，布城（1999年），亚洲金融危机与资本管制（1998年），2018年大选首次政党轮替及此后之联合政府。')]
MLA_PH = P(1957, 1963, 'Federation of Malaya', '马来亚联合邦',
           ('Short phase: a rare short phase (§1a Ph5 v1.37). ' if A1 else '') + 'From independence (31 August 1957): Tunku Abdul Rahman\'s Alliance government, the end of the Malayan Emergency (1960), rubber and tin exports, until the formation of Malaysia (16 September 1963).',
           ('短阶段：罕见短阶段（§1a Ph5 v1.37）。' if A1 else '') + '自独立（1957年8月31日）起：东古·阿卜杜勒·拉赫曼之联盟政府，马来亚紧急状态结束（1960年），橡胶与锡之出口，至马来西亚成立（1963年9月16日）止。')
if A1:
    rp(MYS, [MLA_PH] + MYS_PH, src='enwiki;un_member_malaysia')
else:
    rp(MLA, [MLA_PH], src='enwiki;un_member_malaysia')
    rp(MYS, MYS_PH, src='enwiki')
rp(SGP, [P(1965, 1991, 'Lee Kuan Yew\'s Singapore', '李光耀时代之新加坡',
           'From independence (9 August 1965): the People\'s Action Party government of Lee Kuan Yew, export industrialisation, the Housing and Development Board\'s public housing and the Central Provident Fund, national service (1967), until the first prime-ministerial succession (Goh Chok Tong, 1990) and the elected presidency (1991).',
           '自独立（1965年8月9日）起：李光耀之人民行动党政府，出口工业化，建屋发展局之组屋与中央公积金，国民服役（1967年），至首次总理交接（吴作栋，1990年）与民选总统制（1991年）止。'),
         P(1991, '', 'Elected presidency and the global city', '民选总统制与全球城市',
           'From the constitutional amendment of the elected presidency (1991): the premierships of Goh Chok Tong, Lee Hsien Loong and Lawrence Wong, the knowledge and financial economy, the Asian and global financial crises, and land reclamation enlarging the island.',
           '自民选总统修宪（1991年）起：吴作栋、李显龙与黄循财之总理任期，知识与金融经济，亚洲与全球金融危机，以及扩大岛域之填海。')])
rp(BRN, [P(1984, '', 'Reign of Hassanal Bolkiah', '哈桑纳尔·博尔基亚在位',
           'From full independence (1 January 1984): the sultan\'s rule as head of state and prime minister under the 1959 constitution and its emergency powers, oil and gas revenues, membership of ASEAN (1984), the doctrine of Melayu Islam Beraja and the sharia penal code (2014–2019).',
           '自完全独立（1984年1月1日）起：苏丹依1959年宪法及其紧急权力兼任国家元首与首相，石油与天然气收入，加入东盟（1984年），“马来伊斯兰君主制”理念与伊斯兰刑法（2014—2019年）。')])
rp(TLS, [P(2002, '', 'Independent Timor-Leste', '独立之东帝汶',
           'From independence (20 May 2002): the governments of FRETILIN and of Xanana Gusmão, the crisis of 2006 and the attack on the president (2008), the Petroleum Fund, and the maritime boundary treaty with Australia (2018).',
           '自独立（2002年5月20日）起：革阵与沙纳纳·古斯芒之政府，2006年危机与2008年总统遇袭，石油基金，以及与澳大利亚之海洋划界条约（2018年）。')])

# ------------------------------------------------------------------ 6. events (§4a)
B10B = [IDN, PHL, MYS, SGP, BRN, TLS, FPR] + ([MLA] if not A1 else [])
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
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B10B for p, _, _ in out):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EV = {}
# Indonesia
EV['pro1945'] = ev('Proclamation of Indonesian Independence', '印度尼西亚独立宣言', 'evt.independence', 1945, 1945, [(IDN, 'party', 'start'), (JPN, 'affected', '')],
   'Read by Sukarno with Hatta at Jakarta on 17 August 1945, two days after Japan\'s surrender (enwiki). The enwiki name.',
   '1945年8月17日日本投降两日后，苏加诺偕哈达于雅加达宣读（英文维基）。英文维基名称。', start_month='8', start_day='17', certainty='certain')
EV['rev'] = ev('Indonesian National Revolution', '印度尼西亚民族革命', 'evt.war', 1945, 1949, [(IDN, 'party', ''), (NL, 'party', ''), (UK, 'party', '')],
   'The armed and diplomatic struggle against the return of Dutch rule: British landings and the Battle of Surabaya (1945), the Dutch offensives of July 1947 and December 1948, the Linggadjati and Renville agreements, and UN pressure, ending with the transfer of sovereignty (enwiki). The enwiki name.',
   '反抗荷兰复辟之武装与外交斗争：英军登陆与泗水之战（1945年），1947年7月与1948年12月荷军攻势，林芽椰蒂与伦维尔协定，及联合国之压力，以主权移交告终（英文维基）。英文维基名称。', certainty='certain')
EV['rtc'] = ev('Dutch–Indonesian Round Table Conference', '荷印圆桌会议', 'evt.treaty', 1949, 1949, [(IDN, 'party', ''), (NL, 'party', '')],
   'Held at The Hague (23 August – 2 November 1949); the Netherlands transferred sovereignty to the Republic of the United States of Indonesia on 27 December 1949, keeping Western New Guinea (enwiki). The enwiki name.',
   '于海牙举行（1949年8月23日—11月2日）；荷兰于1949年12月27日将主权移交印度尼西亚联邦共和国，保留西新几内亚（英文维基）。英文维基名称。', certainty='certain')
EV['unit1950'] = ev('Return to the unitary state of Indonesia', '印度尼西亚恢复单一制国家', 'evt.constitution', 1950, 1950, [(IDN, 'party', 'phase')],
   'The federal states merged into the Republic, and the Provisional Constitution of 1950, adopted as an amendment to the federal constitution, came into force on 17 August 1950, creating the unitary Republic of Indonesia with a parliamentary system (enwiki "Provisional Constitution of 1950"; Britannica; DADM). Named by its content.',
   '诸联邦邦并入共和国，作为联邦宪法修正案通过之1950年临时宪法于1950年8月17日生效，建立议会制之单一制印度尼西亚共和国（英文维基“1950年临时宪法”；大英百科；DADM）。按内容命名。', start_month='8', start_day='17', src='enwiki;britannica_indonesia;uca_dadm_indonesia', certainty='certain')
EV['prri'] = ev('PRRI–Permesta rebellion', '印尼共和国革命政府—全面斗争叛乱', 'evt.civil_war', 1958, 1961, [(IDN, 'affected', '')],
   'The Revolutionary Government of the Republic of Indonesia proclaimed at Padang (15 February 1958), joined by the Permesta movement of North Sulawesi; the army retook Padang (May) and Manado (June 1958), and the last rebels surrendered under amnesty in 1961 (enwiki "Revolutionary Government of the Republic of Indonesia", "Permesta"). Named by its content.',
   '印尼共和国革命政府于巴东宣布（1958年2月15日），北苏拉威西之全面斗争运动加入；国军收复巴东（5月）与万鸦老（1958年6月），残部于1961年受赦投降（英文维基“印度尼西亚共和国革命政府”“全面斗争”）。按内容命名。', certainty='certain')
EV['dekrit'] = ev('Presidential Decree of 5 July 1959', '1959年7月5日总统法令', 'evt.constitution', 1959, 1959, [(IDN, 'party', 'phase')],
   'After the Constituent Assembly failed to adopt the 1945 constitution, Sukarno dissolved it by decree and restored the 1945 constitution with its strong presidency, beginning Guided Democracy; he formed a cabinet with himself as prime minister on 9 July (enwiki; Britannica; DADM). The enwiki name.',
   '制宪议会未能通过1945年宪法后，苏加诺以法令解散之并恢复具强势总统之1945年宪法，开启指导式民主；7月9日自任总理组阁（英文维基；大英百科；DADM）。英文维基名称。', start_month='7', start_day='5', src='enwiki;britannica_indonesia;uca_dadm_indonesia', certainty='certain')
EV['nyagr'] = ev('New York Agreement', '纽约协定', 'evt.treaty', 1962, 1963, [(IDN, 'party', ''), (NL, 'party', '')],
   'After Indonesian military infiltration (Operation Trikora), the Netherlands agreed (15 August 1962) to hand Western New Guinea to a UN Temporary Executive Authority, which transferred it to Indonesia on 1 May 1963 (enwiki). The enwiki name.',
   '印尼军事渗透（三项人民命令行动）后，荷兰同意（1962年8月15日）将西新几内亚交联合国临时行政当局，后者于1963年5月1日移交印尼（英文维基）。英文维基名称。', certainty='certain')
EV['konf'] = ev('Indonesia–Malaysia confrontation', '印度尼西亚—马来西亚对抗', 'evt.war', 1963, 1966, [(IDN, 'party', ''), (MYS, 'party', ''), (UK, 'party', '')],
   'Sukarno\'s undeclared war against the formation of Malaysia, with raids into Borneo and the peninsula, fought off by Malaysian and Commonwealth forces; ended by the Bangkok accord of August 1966 (enwiki "Konfrontasi"). The enwiki name.',
   '苏加诺反对马来西亚成立之不宣而战，袭扰婆罗洲与半岛，为马来西亚与英联邦军击退；1966年8月曼谷协议结束（英文维基“对抗”）。英文维基名称。', certainty='certain')
EV['g30s'] = ev('30 September Movement and the mass killings of 1965–1966', '九三〇运动与1965—1966年大屠杀', 'evt.coup', 1965, 1966, [(IDN, 'affected', '')],
   'The killing of six generals on the night of 30 September 1965 was blamed on the PKI; the army under Suharto crushed the movement and directed the killing of some 500,000 or more suspected communists (enwiki "30 September Movement", "Indonesian mass killings of 1965–66"). Named by its content.',
   '1965年9月30日夜六名将军遇害，归咎于印尼共；苏哈托统率之陆军镇压该运动，并主导屠杀约五十万以上之共产党嫌疑者（英文维基“九三〇运动”“1965—1966年印尼大屠杀”）。按内容命名。', certainty='certain')
EV['supersemar'] = ev('Supersemar', '三一一命令', 'evt.coup', 1966, 1967, [(IDN, 'party', 'phase')],
   'The order of 11 March 1966, signed by Sukarno under military pressure, gave Lt. Gen. Suharto authority to restore order; Suharto banned the PKI, took control of the government, and was made acting president by the MPRS on 12 March 1967 (enwiki "Supersemar", "List of presidents of Indonesia"; DADM: a military coup). The enwiki name.',
   '1966年3月11日苏加诺在军方压力下签署之命令，授苏哈托中将恢复秩序之权；苏哈托取缔印尼共，掌控政府，1967年3月12日由临时人民协商会议任为代总统（英文维基“三一一命令”“印度尼西亚总统列表”；DADM：军事政变）。英文维基名称。', start_month='3', start_day='11', src='enwiki;uca_dadm_indonesia', certainty='certain')
EV['asean'] = ev('Bangkok Declaration (founding of ASEAN)', '曼谷宣言（东盟成立）', 'evt.treaty', 1967, 1967, [(IDN, 'party', ''), (PHL, 'party', ''), (MYS, 'party', ''), (SGP, 'party', ''), ('P01102', 'party', '')],
   'Signed on 8 August 1967 by Indonesia, Malaysia, the Philippines, Singapore and Thailand, founding the Association of Southeast Asian Nations (enwiki "ASEAN Declaration"). Named by its content.',
   '1967年8月8日由印度尼西亚、马来西亚、菲律宾、新加坡与泰国签署，成立东南亚国家联盟（英文维基“东盟宣言”）。按内容命名。', start_month='8', start_day='8', certainty='certain')
EV['etinv'] = ev('Indonesian invasion of East Timor', '印度尼西亚入侵东帝汶', 'evt.invasion', 1975, 1975, [(IDN, 'party', '')],
   'Indonesia invaded on 7 December 1975, nine days after FRETILIN\'s declaration of independence, and annexed the territory as a province (1976), an annexation the UN did not recognise (enwiki "Indonesian invasion of East Timor"). The enwiki name.',
   '1975年12月7日，即革阵宣布独立九日后，印尼入侵并于1976年将其并为一省，联合国不承认此吞并（英文维基“印度尼西亚入侵东帝汶”）。英文维基名称。', start_month='12', start_day='7', certainty='certain')
EV['fall98'] = ev('Fall of Suharto', '苏哈托下台', 'evt.revolution', 1998, 1998, [(IDN, 'party', 'phase')],
   'After the collapse of the rupiah in the Asian financial crisis, student protests and the May 1998 riots, Suharto resigned on 21 May 1998 and Vice-President Habibie succeeded him (enwiki). The enwiki name.',
   '亚洲金融危机中印尼盾崩溃，学生抗议与1998年5月骚乱后，苏哈托于1998年5月21日辞职，副总统哈比比继任（英文维基）。英文维基名称。', start_month='5', start_day='21', certainty='certain')
EV['tlind'] = ev('Independence of Timor-Leste', '东帝汶独立', 'evt.independence', 1999, 2002, [(TLS, 'party', 'start'), (IDN, 'affected', '')],
   'In the UN-organised referendum of 30 August 1999, 78.5% voted for independence; after the violence of the militias and the Australian-led INTERFET, the UN Transitional Administration governed until independence on 20 May 2002 (enwiki "1999 East Timorese independence referendum", "Timor-Leste"). Named by its content.',
   '1999年8月30日联合国组织之公投中78.5%赞成独立；民兵暴力与澳大利亚领导之东帝汶国际部队之后，联合国过渡行政当局治理至2002年5月20日独立（英文维基“1999年东帝汶独立公投”“东帝汶”）。按内容命名。', certainty='certain')
# the First Philippine Republic and the Philippines
EV['phdecl'] = ev('Philippine Declaration of Independence', '菲律宾独立宣言', 'evt.independence', 1898, 1898, [(FPR, 'party', 'start'), (ESP, 'affected', '')],
   'Proclaimed by Aguinaldo at his house in Kawit, Cavite, on 12 June 1898, during the Spanish–American War, three weeks after he proclaimed a dictatorial government (enwiki). The enwiki name.',
   '美西战争期间，阿奎纳多于1898年6月12日在甲米地甲维特之宅邸宣布，距其宣布独裁政府三周（英文维基）。英文维基名称。', start_month='6', start_day='12', certainty='certain')
EV['paris1898'] = ev('Treaty of Paris (1898)', '巴黎条约（1898年）', 'evt.treaty', 1898, 1899, [(ESP, 'party', ''), (USA, 'party', ''), (FPR, 'affected', '')],
   'Signed on 10 December 1898 and ratified on 11 April 1899: Spain ceded the Philippines to the United States for $20 million; the Revolutionary Government\'s envoy Agoncillo protested that the cession was invalid (enwiki "Treaty of Paris (1898)", "First Philippine Republic"). The enwiki name.',
   '1898年12月10日签订，1899年4月11日换文：西班牙以二千万美元将菲律宾割予美国；革命政府使节阿冈西略抗议此割让无效（英文维基“巴黎条约（1898年）”“菲律宾第一共和国”）。英文维基名称。', start_month='12', start_day='10', certainty='certain')
EV['malolos'] = ev('Malolos Constitution', '马洛洛斯宪法', 'evt.constitution', 1899, 1899, [(FPR, 'party', 'phase')],
   'Drafted by the Malolos Congress, promulgated on 21–22 January 1899 and inaugurated on 23 January, when the Congress elected Aguinaldo president of the Philippine Republic (enwiki; Britannica). The enwiki name.',
   '马洛洛斯议会起草，1899年1月21—22日颁布，1月23日施行，议会选举阿奎纳多为菲律宾共和国总统（英文维基；大英百科）。英文维基名称。', start_month='1', start_day='23', src='enwiki;britannica_aguinaldo', certainty='certain')
EV['phamwar'] = ev('Philippine–American War', '美菲战争', 'evt.war', 1899, 1902, [(FPR, 'party', 'end'), (USA, 'party', '')],
   'Fighting broke out at Manila on 4 February 1899; the Filipino army lost the conventional war and turned to guerrilla warfare in November 1899; Aguinaldo was captured on 23 March 1901 and Malvar surrendered on 16 April 1902 (enwiki; Britannica). The enwiki name.',
   '1899年2月4日战火于马尼拉爆发；菲军输掉常规战争，1899年11月转入游击战；阿奎纳多于1901年3月23日被俘，马尔瓦尔于1902年4月16日投降（英文维基；大英百科）。英文维基名称。', start_month='2', start_day='4', src='enwiki;britannica_phil_am_war', certainty='certain')
EV['manila1946'] = ev('Treaty of Manila (1946)', '马尼拉条约（1946年）', 'evt.treaty', 1946, 1946, [(PHL, 'party', 'start'), (USA, 'party', '')],
   'Signed on 4 July 1946: the United States relinquished its sovereignty over the Philippines and recognised the Republic\'s independence (enwiki). The enwiki name.',
   '1946年7月4日签订：美国放弃对菲律宾之主权并承认共和国独立（英文维基）。英文维基名称。', start_month='7', start_day='4', certainty='certain')
EV['huk'] = ev('Hukbalahap rebellion', '虎克叛乱', 'evt.revolt', 1946, 1954, [(PHL, 'affected', '')],
   'The communist-led peasant army of Central Luzon fought the government until its leader Luis Taruc surrendered (1954), defeated by Ramon Magsaysay\'s campaigns as defence secretary (enwiki). The enwiki name.',
   '中吕宋共产党领导之农民军与政府作战，至其领袖路易斯·塔鲁克投降（1954年）止，为国防部长拉蒙·麦格塞塞之征讨所败（英文维基）。英文维基名称。', certainty='certain')
EV['ml1972'] = ev('Proclamation No. 1081', '第1081号公告', 'evt.coup', 1972, 1972, [(PHL, 'party', 'phase')],
   'Marcos placed the Philippines under martial law (signed 21 September, announced 23 September 1972), closed Congress and ruled by decree; martial law was formally lifted on 17 January 1981 (enwiki "Proclamation No. 1081", "Martial law under Ferdinand Marcos"). The enwiki name.',
   '马科斯宣布菲律宾实行戒严（1972年9月21日签署，23日公布），关闭国会以令治国；戒严于1981年1月17日正式解除（英文维基“第1081号公告”“马科斯统治下之戒严”）。英文维基名称。', start_month='9', start_day='21', certainty='certain')
EV['edsa'] = ev('People Power Revolution', '人民力量革命', 'evt.revolution', 1986, 1986, [(PHL, 'party', 'phase')],
   'After the disputed snap election of February 1986, a military revolt and mass demonstrations on EDSA forced Marcos into exile; Corazon Aquino took office on 25 February 1986 (enwiki). The enwiki name.',
   '1986年2月有争议之提前大选后，军人起事与乙沙大道之群众示威迫马科斯流亡；科拉松·阿基诺于1986年2月25日就职（英文维基）。英文维基名称。', start_month='2', start_day='25', certainty='certain')
# Malaysia, Singapore, Brunei
EV['merdeka'] = ev('Independence of Malaya', '马来亚独立', 'evt.independence', 1957, 1957, [(MALAYA or MYS, 'party', 'start'), (UK, 'party', '')],
   'Under the Federation of Malaya Independence Act 1957 and the Federation of Malaya Agreement, the federation became independent on 31 August 1957, proclaimed by Tunku Abdul Rahman at Merdeka Stadium (enwiki "Malayan Declaration of Independence"; UN: member from 17 September 1957). Named by its content.',
   '依《1957年马来亚联合邦独立法令》与联合邦协定，联合邦于1957年8月31日独立，由东古·阿卜杜勒·拉赫曼于独立体育场宣布（英文维基“马来亚独立宣言”；联合国：1957年9月17日起为会员国）。按内容命名。', start_month='8', start_day='31', src='enwiki;un_member_malaysia', certainty='certain')
EV['msiaagr'] = ev('Malaysia Agreement', '马来西亚协定', 'evt.treaty', 1963, 1963, [(MYS, 'party', 'phase' if A1 else 'start'), (MALAYA, 'party', 'end'), (UK, 'party', '')],
   'Signed in London on 9 July 1963 by the United Kingdom, the Federation of Malaya, North Borneo, Sarawak and Singapore; under it and the Malaysia Act the federation took in the three territories and was renamed Malaysia on 16 September 1963 (enwiki "Malaysia Agreement", "Malaysia Act 1963"; UN). The enwiki name.',
   '1963年7月9日于伦敦由英国、马来亚联合邦、北婆罗洲、砂拉越与新加坡签订；依此协定与马来西亚法令，联合邦于1963年9月16日纳入三地并更名马来西亚（英文维基“马来西亚协定”“1963年马来西亚法令”；联合国）。英文维基名称。', start_month='7', start_day='9', src='enwiki;un_member_malaysia', certainty='certain')
EV['sgsep'] = ev('Separation of Singapore from Malaysia', '新加坡脱离马来西亚', 'evt.partition', 1965, 1965, [(SGP, 'party', 'start'), (MYS, 'party', '')],
   'After quarrels between the PAP and UMNO and the race riots of 1964, the Malaysian parliament passed the constitutional amendment expelling Singapore, which became independent on 9 August 1965 (enwiki "Singapore in Malaysia", "Proclamation of Singapore"). Named by its content.',
   '人民行动党与巫统交恶及1964年种族骚乱后，马来西亚国会通过修宪将新加坡逐出，新加坡于1965年8月9日独立（英文维基“马来西亚时期之新加坡”“新加坡独立宣言”）。按内容命名。', start_month='8', start_day='9', certainty='certain')
EV['may13'] = ev('13 May incident', '五一三事件', 'evt.revolt', 1969, 1971, [(MYS, 'affected', '')],
   'Sino-Malay riots in Kuala Lumpur after the general election of May 1969; a state of emergency was declared, parliament suspended and the National Operations Council under Abdul Razak governed until February 1971 (enwiki). The enwiki name.',
   '1969年5月大选后吉隆坡之华巫骚乱；宣布紧急状态，中止国会，由阿卜杜勒·拉扎克领导之国家行动理事会治理至1971年2月（英文维基）。英文维基名称。', start_month='5', start_day='13', certainty='certain')
EV['nep'] = ev('Malaysian New Economic Policy', '马来西亚新经济政策', 'evt.reform', 1971, 1990, [(MYS, 'party', '')],
   'An affirmative-action and development programme (1971–1990) aimed at eradicating poverty and restructuring society so that ethnicity would not identify economic function, raising the Bumiputera share of corporate equity (enwiki). The enwiki name.',
   '旨在消除贫困、重组社会使种族不再与经济职能相符并提高土著企业股权之扶持与发展计划（1971—1990年）（英文维基）。英文维基名称。', certainty='certain')
EV['vision2020'] = ev('Vision 2020 and the National Development Policy', '“2020宏愿”与国家发展政策', 'evt.reform', 1991, 1991, [(MYS, 'party', 'phase')],
   'Mahathir announced Wawasan 2020 (February 1991), the goal of a fully developed nation by 2020, and the National Development Policy replaced the New Economic Policy (1991–2000) (enwiki "Wawasan 2020", "National Development Policy"). Named by its content.',
   '马哈蒂尔宣布“2020宏愿”（1991年2月），以2020年成为全面发达国家为目标，国家发展政策取代新经济政策（1991—2000年）（英文维基“2020宏愿”“国家发展政策”）。按内容命名。', certainty='certain')
EV['sg1991'] = ev('Elected presidency of Singapore', '新加坡民选总统制', 'evt.constitution', 1991, 1991, [(SGP, 'party', 'phase')],
   'A constitutional amendment of January 1991 made the president directly elected, with custodial powers over the reserves and key appointments; the first election was held in 1993 (enwiki "President of Singapore"). Named by its content.',
   '1991年1月修宪使总统由直选产生，并对国家储备与重要任命拥有监护权；首次选举于1993年举行（英文维基“新加坡总统”）。按内容命名。', certainty='certain')
EV['brind'] = ev('Independence of Brunei', '文莱独立', 'evt.independence', 1984, 1984, [(BRN, 'party', 'start'), (UK, 'party', '')],
   'Under the treaty of friendship and cooperation with the United Kingdom (1979), Brunei resumed full responsibility for its foreign affairs and defence on 1 January 1984 (enwiki "Brunei"). Named by its content.',
   '依与英国之友好合作条约（1979年），文莱于1984年1月1日完全收回其外交与防务（英文维基“文莱”）。按内容命名。', start_month='1', start_day='1', certainty='certain')

# ------------------------------------------------------------------ 7. RULERS (enwiki lists; Britannica for the cabinets of 1952–1957)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def X_(rid, why):
    d.delete_ruler(rid, reason=why, source=W)
def add(pid, en, zh, s, e, title, role, cert='certain', alt_en='', alt_zh='', nen='', nzh='', src=W, acting=False):
    f = dict(certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    if acting:
        f['is_acting'] = 'true'
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
PRES, PM = 'title.president', 'title.prime_minister'
# --- Indonesia (enwiki "List of presidents of Indonesia", "Prime Minister of Indonesia")
IL = ('enwiki "List of presidents of Indonesia"', '英文维基“印度尼西亚总统列表”')
R('R021215', certainty='certain', note_en=IL[0] + ': 18 August 1945 – 12 March 1967; also prime minister 1959–1966 (head of a presidential cabinet: not a separate row, A.3)', note_zh=IL[1] + '：1945年8月18日—1967年3月12日；1959—1966年兼总理（总统制内阁之首：不另列，A.3）')
add(IDN, 'Sjafruddin Prawiranegara', '沙弗鲁丁·普拉维拉内加拉', 1948, 1949, 'title.chairman_of_the_emergency_government', 'head_of_state', acting=True,
    nen=IL[0] + ': acting, 22 December 1948 – 13 July 1949, chairman of the Emergency Government (PDRI) in Sumatra while Sukarno and Hatta were held by the Dutch', nzh=IL[1] + '：代理，1948年12月22日—1949年7月13日，苏加诺与哈达为荷兰所囚期间苏门答腊紧急政府主席')
add(IDN, 'Suharto', '苏哈托', 1966, 1967, 'title.military_leader', 'effective_ruler',
    nen=IL[0] + ': held executive authority from Supersemar (11 March 1966) until he was made acting president (12 March 1967)', nzh=IL[1] + '：自“三一一命令”（1966年3月11日）掌行政权至任代总统（1967年3月12日）')
R('R021216', certainty='certain', note_en=IL[0] + ': acting president 12 March 1967, president 27 March 1968 – 21 May 1998', note_zh=IL[1] + '：1967年3月12日代总统，1968年3月27日—1998年5月21日总统')
for rid, nen in [('R021217', '21 May 1998 – 20 October 1999'), ('R021218', '20 October 1999 – 23 July 2001'), ('R021219', '23 July 2001 – 20 October 2004'),
                 ('R021220', '20 October 2004 – 20 October 2014'), ('R021221', '20 October 2014 – 20 October 2024'), ('R021222', 'from 20 October 2024')]:
    R(rid, certainty='certain', note_en=IL[0] + ': ' + nen, note_zh=IL[1] + '：' + nen)
PML = ('enwiki "Prime Minister of Indonesia" (list)', '英文维基“印度尼西亚总理”（列表）')
for en, zh, s, e, nen, nzh in [
        ('Sutan Sjahrir', '苏丹·夏赫里尔', 1945, 1947, '14 November 1945 – 27 June 1947', '1945年11月14日—1947年6月27日'),
        ('Amir Sjarifuddin', '阿米尔·谢里夫丁', 1947, 1948, '3 July 1947 – 29 January 1948', '1947年7月3日—1948年1月29日'),
        ('Mohammad Hatta', '穆罕默德·哈达', 1948, 1950, '29 January 1948 – 20 December 1949, then prime minister of the United States of Indonesia to 6 September 1950', '1948年1月29日—1949年12月20日，其后任印度尼西亚联邦共和国总理至1950年9月6日'),
        ('Mohammad Natsir', '穆罕默德·纳席尔', 1950, 1951, '6 September 1950 – 27 April 1951', '1950年9月6日—1951年4月27日'),
        ('Soekiman Wirjosandjojo', '苏基曼·维尔约桑佐约', 1951, 1952, '27 April 1951 – 3 April 1952', '1951年4月27日—1952年4月3日'),
        ('Wilopo', '韦洛坡', 1952, 1953, '3 April 1952 – 1 August 1953 (Britannica: April 1952 – June 1953)', '1952年4月3日—1953年8月1日（大英百科：1952年4月—1953年6月）'),
        ('Ali Sastroamidjojo', '阿里·沙斯特罗阿米佐约', 1953, 1955, 'first term, 1 August 1953 – 12 August 1955', '首任，1953年8月1日—1955年8月12日'),
        ('Burhanuddin Harahap', '布尔汉丁·哈拉哈普', 1955, 1956, '12 August 1955 – 26 March 1956', '1955年8月12日—1956年3月26日'),
        ('Ali Sastroamidjojo', '阿里·沙斯特罗阿米佐约', 1956, 1957, 'second term, 26 March 1956 – 9 April 1957', '再任，1956年3月26日—1957年4月9日'),
        ('Djuanda Kartawidjaja', '朱安达·卡塔维查亚', 1957, 1959, '9 April 1957 – 6 July 1959; First Minister in the presidential cabinet 1959–1963 (not a row, A.3)', '1957年4月9日—1959年7月6日；1959—1963年为总统制内阁之首席部长（不列行，A.3）')]:
    add(IDN, en, zh, s, e, PM, 'head_of_government', nen=PML[0] + ': ' + nen, nzh=PML[1] + '：' + nzh,
        src='enwiki;britannica_indonesia' if s in (1952, 1953, 1955, 1956) else W)
# --- the First Philippine Republic (enwiki "First Philippine Republic", "List of presidents of the Philippines"; Britannica)
FL = ('enwiki "First Philippine Republic"; Britannica "Emilio Aguinaldo"', '英文维基“菲律宾第一共和国”；大英百科“埃米利奥·阿奎纳多”')
add(FPR, 'Emilio Aguinaldo', '埃米利奥·阿奎纳多', 1898, 1898, 'title.dictator_ducaizhe', 'head_of_state', src='enwiki;britannica_aguinaldo',
    nen=FL[0] + ': Dictator from 24 May 1898 (decree of 18 June) to 23 June 1898', nzh=FL[1] + '：1898年5月24日（6月18日之令）至6月23日为独裁者')
add(FPR, 'Emilio Aguinaldo', '埃米利奥·阿奎纳多', 1898, 1899, 'title.president_of_the_revolutionary_government', 'head_of_state', src='enwiki;britannica_aguinaldo',
    nen=FL[0] + ': 23 June 1898 – 23 January 1899', nzh=FL[1] + '：1898年6月23日—1899年1月23日')
add(FPR, 'Emilio Aguinaldo', '埃米利奥·阿奎纳多', 1899, FPR_END, PRES, 'head_of_state', src='enwiki;britannica_aguinaldo',
    nen=FL[0] + ': elected 23 January 1899; captured 23 March 1901, allegiance to the United States 1–19 April 1901' + ('' if A2 else '; clipped to the span (1899)')
        + '. The presidents of the Council of Government (Mabini, January–May 1899; Paterno, May–November 1899) are not rows (A.3, semi-presidential)',
    nzh=FL[1] + '：1899年1月23日当选；1901年3月23日被俘，1901年4月1—19日效忠美国' + ('' if A2 else '；截至时段终点（1899年）') + '。政府委员会主席（马比尼，1899年1—5月；帕特尔诺，1899年5—11月）不列行（A.3，半总统制）')
# --- the Philippines (enwiki "List of presidents of the Philippines")
PLL = ('enwiki "List of presidents of the Philippines"', '英文维基“菲律宾总统列表”')
for rid, nen, nzh in [('R020904', 'president of the Commonwealth from 28 May 1946, of the Republic from 4 July 1946; died 15 April 1948', '1946年5月28日起为自治邦总统，1946年7月4日起为共和国总统；1948年4月15日卒'),
                      ('R020905', '17 April 1948 – 30 December 1953', '1948年4月17日—1953年12月30日'), ('R020906', '30 December 1953 – 17 March 1957 (died in office)', '1953年12月30日—1957年3月17日（在任中卒）'),
                      ('R020907', '18 March 1957 – 30 December 1961', '1957年3月18日—1961年12月30日'), ('R020908', '30 December 1961 – 30 December 1965', '1961年12月30日—1965年12月30日'),
                      ('R020909', '30 December 1965 – 25 February 1986; also prime minister 1978–1981 (president only under the type of these years, A.3)', '1965年12月30日—1986年2月25日；1978—1981年兼总理（依其时政体仅列总统，A.3）'),
                      ('R020910', '25 February 1986 – 30 June 1992', '1986年2月25日—1992年6月30日'), ('R020911', '30 June 1992 – 30 June 1998', '1992年6月30日—1998年6月30日'),
                      ('R020912', '30 June 1998 – 20 January 2001', '1998年6月30日—2001年1月20日'), ('R020913', '20 January 2001 – 30 June 2010', '2001年1月20日—2010年6月30日'),
                      ('R020914', '30 June 2010 – 30 June 2016', '2010年6月30日—2016年6月30日'), ('R020915', '30 June 2016 – 30 June 2022', '2016年6月30日—2022年6月30日'),
                      ('R020916', 'from 30 June 2022', '2022年6月30日起')]:
    R(rid, certainty='certain', note_en=PLL[0] + ': ' + nen, note_zh=PLL[1] + '：' + nzh)
# --- Malaya and Malaysia (enwiki "Yang di-Pertuan Agong", "List of prime ministers of Malaysia")
AL = ('enwiki "Yang di-Pertuan Agong" (list)', '英文维基“最高元首”（列表）')
ML = ('enwiki "List of prime ministers of Malaysia"', '英文维基“马来西亚首相列表”')
R('R021391', certainty='certain', alt_name_en='Tuanku Abdul Rahman of Negeri Sembilan', alt_name_zh='森美兰端古·阿卜杜勒·拉赫曼', note_en=AL[0] + ': 31 August 1957 – 1 April 1960 (died in office)', note_zh=AL[1] + '：1957年8月31日—1960年4月1日（在任中卒）')
R('R021393', certainty='certain', name_en='Hisamuddin Alam Shah', name_zh='希沙慕丁·阿兰沙', note_en=AL[0] + ': 14 April – 1 September 1960 (died in office); Sultan of Selangor', note_zh=AL[1] + '：1960年4月14日—9月1日（在任中卒）；雪兰莪苏丹')
if A1:
    R('R021394', name_en='Syed Putra', name_zh='赛义德·普特拉', end='1965', certainty='certain', note_en=AL[0] + ': 21 September 1960 – 20 September 1965; Raja of Perlis (the Malaya and Malaysia rows joined, S144 D1 a)', note_zh=AL[1] + '：1960年9月21日—1965年9月20日；玻璃市拉惹（马来亚与马来西亚两行合并，S144 D1 a）')
    X_('R021759', 'joined with R021394 (one reign across 1963, S144 D1 a)')
    R('R021392', end='1970', certainty='certain', note_en=ML[0] + ': 31 August 1957 – 22 September 1970 (the Malaya and Malaysia rows joined, S144 D1 a)', note_zh=ML[1] + '：1957年8月31日—1970年9月22日（马来亚与马来西亚两行合并，S144 D1 a）')
    X_('R021758', 'joined with R021392 (one tenure across 1963, S144 D1 a)')
else:
    R('R021394', name_en='Syed Putra', name_zh='赛义德·普特拉', certainty='certain', note_en=AL[0] + ': 21 September 1960 – 20 September 1965; clipped to the span (1963)', note_zh=AL[1] + '：1960年9月21日—1965年9月20日；截至时段终点（1963年）')
    R('R021759', certainty='certain', note_en=AL[0] + ': 21 September 1960 – 20 September 1965; from 1963 in Malaysia', note_zh=AL[1] + '：1960年9月21日—1965年9月20日；1963年起于马来西亚')
    R('R021392', certainty='certain', note_en=ML[0] + ': 31 August 1957 – 22 September 1970; clipped to the span (1963)', note_zh=ML[1] + '：1957年8月31日—1970年9月22日；截至时段终点（1963年）')
    R('R021758', certainty='certain', note_en=ML[0] + ': 31 August 1957 – 22 September 1970; from 1963 in Malaysia', note_zh=ML[1] + '：1957年8月31日—1970年9月22日；1963年起于马来西亚')
for rid, kw, nen, nzh in [('R021760', {}, '21 September 1965 – 20 September 1970; Sultan of Terengganu', '1965年9月21日—1970年9月20日；登嘉楼苏丹'),
                          ('R021761', {}, 'first reign, 21 September 1970 – 20 September 1975; Sultan of Kedah', '首次，1970年9月21日—1975年9月20日；吉打苏丹'),
                          ('R021763', {}, '21 September 1975 – 29 March 1979 (died in office); Sultan of Kelantan', '1975年9月21日—1979年3月29日（在任中卒）；吉兰丹苏丹'),
                          ('R021765', {}, '26 April 1979 – 25 April 1984; Sultan of Pahang', '1979年4月26日—1984年4月25日；彭亨苏丹'),
                          ('R021767', {}, '26 April 1984 – 25 April 1989; Sultan of Johor', '1984年4月26日—1989年4月25日；柔佛苏丹'),
                          ('R021768', {}, '26 April 1989 – 25 April 1994; Sultan of Perak', '1989年4月26日—1994年4月25日；霹雳苏丹'),
                          ('R021769', {}, '26 April 1994 – 25 April 1999; Yang di-Pertuan Besar of Negeri Sembilan', '1994年4月26日—1999年4月25日；森美兰严端'),
                          ('R021770', {}, '26 April 1999 – 21 November 2001 (died in office); Sultan of Selangor', '1999年4月26日—2001年11月21日（在任中卒）；雪兰莪苏丹'),
                          ('R021771', {'start': '2006', 'end': '2011'}, '13 December 2006 – 12 December 2011; Sultan of Terengganu (the legacy row gave 2001–2006, the reign of Sirajuddin)', '2006年12月13日—2011年12月12日；登嘉楼苏丹（旧行作2001—2006年，即希拉胡丁在位）'),
                          ('R021774', {}, 'second reign, 13 December 2011 – 12 December 2016', '再次，2011年12月13日—2016年12月12日'),
                          ('R021775', {}, '13 December 2016 – 6 January 2019 (abdicated); Sultan of Kelantan', '2016年12月13日—2019年1月6日（退位）；吉兰丹苏丹'),
                          ('R021777', {}, '31 January 2019 – 30 January 2024; Sultan of Pahang', '2019年1月31日—2024年1月30日；彭亨苏丹'),
                          ('R021781', {}, 'from 31 January 2024; Sultan of Johor', '2024年1月31日起；柔佛苏丹')]:
    R(rid, certainty='certain', note_en=AL[0] + ': ' + nen, note_zh=AL[1] + '：' + nzh, **kw)
add(MYS, 'Sirajuddin', '希拉胡丁', 2001, 2006, 'title.yang_di_pertuan_agong', 'monarch', alt_en='Tuanku Syed Sirajuddin of Perlis', alt_zh='玻璃市端古·赛义德·希拉胡丁',
    nen=AL[0] + ': 13 December 2001 – 12 December 2006; Raja of Perlis (missing from the legacy list)', nzh=AL[1] + '：2001年12月13日—2006年12月12日；玻璃市拉惹（旧列表缺）')
for rid, nen, nzh in [('R021762', '22 September 1970 – 14 January 1976 (died in office)', '1970年9月22日—1976年1月14日（在任中卒）'),
                      ('R021764', '15 January 1976 – 16 July 1981', '1976年1月15日—1981年7月16日'), ('R021766', 'first tenure, 16 July 1981 – 30 October 2003', '首任，1981年7月16日—2003年10月30日'),
                      ('R021772', '31 October 2003 – 3 April 2009', '2003年10月31日—2009年4月3日'), ('R021773', '3 April 2009 – 9 May 2018', '2009年4月3日—2018年5月9日'),
                      ('R021776', 'second tenure, 10 May 2018 – 24 February 2020', '再任，2018年5月10日—2020年2月24日'), ('R021778', '1 March 2020 – 16 August 2021', '2020年3月1日—2021年8月16日'),
                      ('R021779', '21 August 2021 – 24 November 2022', '2021年8月21日—2022年11月24日'), ('R021780', 'from 24 November 2022', '2022年11月24日起')]:
    R(rid, certainty='certain', note_en=ML[0] + ': ' + nen, note_zh=ML[1] + '：' + nzh)
# --- Singapore (enwiki "List of presidents of Singapore", "Prime Minister of Singapore")
SL = ('enwiki "List of presidents of Singapore"', '英文维基“新加坡总统列表”')
SP = ('enwiki "Prime Minister of Singapore" (list)', '英文维基“新加坡总理”（列表）')
for rid, nen, nzh in [('R021841', '9 August 1965 – 23 November 1970 (died in office); Yang di-Pertuan Negara from 1959', '1965年8月9日—1970年11月23日（在任中卒）；1959年起为国家元首'),
                      ('R021843', '2 January 1971 – 12 May 1981 (died in office)', '1971年1月2日—1981年5月12日（在任中卒）'), ('R021844', '23 October 1981 – 28 March 1985 (resigned)', '1981年10月23日—1985年3月28日（辞职）'),
                      ('R021845', '2 September 1985 – 1 September 1993', '1985年9月2日—1993年9月1日'), ('R021847', '1 September 1993 – 1 September 1999; the first elected president', '1993年9月1日—1999年9月1日；首任民选总统'),
                      ('R021848', '1 September 1999 – 1 September 2011', '1999年9月1日—2011年9月1日'), ('R021850', '1 September 2011 – 1 September 2017', '2011年9月1日—2017年9月1日'),
                      ('R021851', '14 September 2017 – 14 September 2023', '2017年9月14日—2023年9月14日'), ('R021852', 'from 14 September 2023', '2023年9月14日起')]:
    R(rid, certainty='certain', note_en=SL[0] + ': ' + nen, note_zh=SL[1] + '：' + nzh)
for s, e, nen, nzh in [(1970, 1971, '23 November 1970 – 2 January 1971 (40 days)', '1970年11月23日—1971年1月2日（40日）'), (1981, 1981, '14 May – 23 October 1981', '1981年5月14日—10月23日'),
                       (1985, 1985, '31 March – 2 September 1985', '1985年3月31日—9月2日')]:
    add(SGP, 'Yeoh Ghim Seng', '杨锦成', s, e, PRES, 'head_of_state', acting=True, nen=SL[0] + ': acting, as Speaker of Parliament, ' + nen, nzh=SL[1] + '：以国会议长身份代理，' + nzh)
for rid, nen, nzh in [('R021842', '5 June 1959 – 28 November 1990 (prime minister of the self-governing State of Singapore to 1965); clipped to the span (1965)', '1959年6月5日—1990年11月28日（至1965年为自治邦新加坡总理）；截自时段起点（1965年）'),
                      ('R021846', '28 November 1990 – 12 August 2004', '1990年11月28日—2004年8月12日'), ('R021849', '12 August 2004 – 15 May 2024', '2004年8月12日—2024年5月15日'),
                      ('R021853', 'from 15 May 2024', '2024年5月15日起')]:
    R(rid, certainty='certain', note_en=SP[0] + ': ' + nen, note_zh=SP[1] + '：' + nzh)
# --- Brunei
R('R022709', certainty='certain', note_en='enwiki "Hassanal Bolkiah": sultan from 5 October 1967; also prime minister from 1984 and minister of defence, finance and foreign affairs; clipped to the span (1984)', note_zh='英文维基“哈桑纳尔·博尔基亚”：1967年10月5日起为苏丹；1984年起兼首相及国防、财政、外交大臣；截自时段起点（1984年）')
# --- Timor-Leste (enwiki "President of East Timor", "Prime Minister of East Timor")
TL = ('enwiki "President of East Timor" (list)', '英文维基“东帝汶总统”（列表）')
for rid, nen, nzh in [('R023383', '20 May 2002 – 20 May 2007', '2002年5月20日—2007年5月20日'), ('R023384', '20 May 2007 – 20 May 2012; wounded in the attack of 11 February 2008', '2007年5月20日—2012年5月20日；2008年2月11日遇袭受伤'),
                      ('R023385', '20 May 2012 – 20 May 2017', '2012年5月20日—2017年5月20日'), ('R023386', '20 May 2017 – 20 May 2022', '2017年5月20日—2022年5月20日'), ('R023387', 'from 20 May 2022', '2022年5月20日起')]:
    R(rid, certainty='certain', note_en=TL[0] + ': ' + nen, note_zh=TL[1] + '：' + nzh)
add(TLS, 'Fernando de Araújo', '费尔南多·德阿劳若', 2008, 2008, PRES, 'head_of_state', acting=True,
    nen=TL[0] + ': ad interim, as President of the National Parliament, 13 February – 17 April 2008 (64 days)', nzh=TL[1] + '：以国民议会议长身份临时代理，2008年2月13日—4月17日（64日）')
if A3:
    TP = ('enwiki "Prime Minister of East Timor" (list)', '英文维基“东帝汶总理”（列表）')
    for en, zh, s, e, nen, nzh in [('Mari Alkatiri', '马里·阿尔卡蒂里', 2002, 2006, 'first term, 20 May 2002 – 26 June 2006', '首任，2002年5月20日—2006年6月26日'),
                                   ('José Ramos-Horta', '若泽·拉莫斯-奥尔塔', 2006, 2007, '26 June 2006 (acting; in office from 10 July) – 19 May 2007', '2006年6月26日（代理；7月10日正式）—2007年5月19日'),
                                   ('Estanislau da Silva', '埃斯塔尼斯劳·达席尔瓦', 2007, 2007, '19 May – 8 August 2007', '2007年5月19日—8月8日'),
                                   ('Xanana Gusmão', '沙纳纳·古斯芒', 2007, 2015, 'first term, 8 August 2007 – 16 February 2015', '首任，2007年8月8日—2015年2月16日'),
                                   ('Rui Maria de Araújo', '鲁伊·马里亚·德阿劳若', 2015, 2017, '16 February 2015 – 15 September 2017', '2015年2月16日—2017年9月15日'),
                                   ('Mari Alkatiri', '马里·阿尔卡蒂里', 2017, 2018, 'second term, 15 September 2017 – 22 June 2018', '再任，2017年9月15日—2018年6月22日'),
                                   ('Taur Matan Ruak', '陶尔·马坦·鲁阿克', 2018, 2023, '22 June 2018 – 1 July 2023', '2018年6月22日—2023年7月1日'),
                                   ('Xanana Gusmão', '沙纳纳·古斯芒', 2023, '', 'second term, from 1 July 2023', '再任，2023年7月1日起')]:
        add(TLS, en, zh, s, e, PM, 'head_of_government', nen=TP[0] + ': ' + nen, nzh=TP[1] + '：' + nzh)

# ------------------------------------------------------------------ 8. attributes (§7)
for pid in [IDN, PHL, MYS, SGP, BRN, TLS] + ([MLA] if not A1 else []):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy or merged row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, share='', share_year=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, share_pct=share, share_year=share_year).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
# Indonesia
att(IDN, 'government_type', 'gov.rep.parliamentary', '', 1945, 1959, 'false', 'Cabinets responsible to the KNIP from November 1945 (Sjahrir), the federal constitution of 1949 and the provisional constitution of 1950; a presidential cabinet in August–November 1945', '1945年11月起内阁对中央国民委员会负责（夏赫里尔），1949年联邦宪法与1950年临时宪法；1945年8—11月为总统制内阁', src='enwiki;britannica_indonesia')
att(IDN, 'government_type', 'gov.personalist', '', 1959, 1966, 'false', 'Guided Democracy: Sukarno ruled by decree as president and prime minister, dissolved the elected parliament (1960) and was made president for life (1963)', '指导式民主：苏加诺以总统兼总理以令治国，解散民选国会（1960年），被立为终身总统（1963年）', src='enwiki;uca_dadm_indonesia')
att(IDN, 'government_type', 'gov.auth', '', 1966, 1998, 'false', 'New Order: military-backed authoritarian presidency of Suharto with the army\'s dual function (dwifungsi) and the Golkar majority; two tolerated parties from 1973', '新秩序：以军队“双重职能”与专业集团党多数为依托之苏哈托军方支持之威权总统制；1973年起容许两党', cert='probable', src='enwiki;uca_dadm_indonesia')
att(IDN, 'government_type', 'gov.rep.presidential', '', 1998, '', 'true', 'Presidential republic; the amendments of 1999–2002 introduced direct presidential elections (from 2004) and term limits', '总统制共和国；1999—2002年修宪实行总统直选（2004年起）与任期限制')
att(IDN, 'capital', 'place.jakarta', 'seat', 1945, 1946, 'false', 'Jakarta until the government moved to Yogyakarta (4 January 1946)', '至政府迁日惹（1946年1月4日）止为雅加达', 'certain')
att(IDN, 'capital', 'place.yogyakarta', 'seat', 1946, 1949, 'false', 'Yogyakarta, the revolutionary capital (occupied by the Dutch December 1948 – June 1949)', '革命首都日惹（1948年12月—1949年6月为荷兰所占）', 'certain')
att(IDN, 'capital', 'place.jakarta', 'seat', 1949, '', 'true', 'Jakarta from the transfer of sovereignty; the law of 2022 on Nusantara has not yet moved the capital by presidential decree', '自主权移交起为雅加达；2022年努山塔拉法尚未经总统令迁都', 'certain')
att(IDN, 'ideology', 'ideo.pancasila', 'official', 1945, '', 'true', 'The five principles in the preamble of the 1945 constitution; the sole basis for organisations under the New Order (1985)', '1945年宪法序言之五项原则；新秩序下为各组织之唯一基础（1985年）', 'certain')
att(IDN, 'ethnic_group', 'eth.javanese', 'ruling', 1945, '', 'true', 'Javanese leaders held the presidency for most years (40% of the population in 2010)', '爪哇人领导者于多数年份出任总统（2010年占人口40%）', 'probable')
att(IDN, 'language', 'lang.indonesian', 'official', 1945, '', 'true', 'Bahasa Indonesia, the national language under the 1945 constitution', '1945年宪法所定之国语印度尼西亚语', 'certain')
att(IDN, 'religion', 'rel.sunni_islam', 'predominant', 1945, '', 'true', 'No state religion (Pancasila: belief in one God); Muslims 87% at the 2010 census', '无国教（建国五基：信仰神道）；2010年普查穆斯林占87%', 'certain', share='87', share_year='2010')
# the First Philippine Republic
att(FPR, 'government_type', 'gov.provisional', '', 1898, 1899, 'false', 'Aguinaldo\'s dictatorial government (24 May 1898) and Revolutionary Government (23 June 1898), ruling by decree with the Malolos Congress as an advisory and constituent body', '阿奎纳多之独裁政府（1898年5月24日）与革命政府（1898年6月23日），以令治国，马洛洛斯议会为咨询与制宪机构', 'certain', src='enwiki')
att(FPR, 'government_type', 'gov.rep.semi_presidential', '', 1899, FPR_END, 'true', 'Malolos Constitution: a president elected by the Assembly beside a Council of Government with its own president (Mabini, Paterno); the president ruled largely by decree in the war', '马洛洛斯宪法：由议会选出之总统与设有主席之政府委员会（马比尼、帕特尔诺）并立；战时总统多以令治国', 'probable', src='enwiki;britannica_aguinaldo')
att(FPR, 'capital', 'place.malolos', 'seat', 1898, 1899, 'true', 'Malolos from September 1898 to March 1899; earlier Kawit and Bacoor (Cavite); later San Isidro, Tarlac and itinerant seats', '1898年9月至1899年3月为马洛洛斯；此前甲维特与巴科奥（甲米地）；其后为圣伊西德罗、打拉及流动驻地', 'certain')
att(FPR, 'ethnic_group', 'eth.tagalog', 'ruling', 1898, FPR_END, 'true', 'The Tagalog leadership of the revolution from Cavite and Bulacan, with Ilocano and Visayan generals', '来自甲米地与布拉干之他加禄革命领导层，兼有伊洛卡诺与米沙鄢将领', 'probable')
att(FPR, 'language', 'lang.spanish', 'official', 1898, FPR_END, 'true', 'Spanish for the constitution, decrees and the press (La Independencia); the constitution made the use of languages optional', '宪法、诸令与报刊（《独立报》）用西班牙语；宪法规定语言使用自由', 'probable')
att(FPR, 'language', 'lang.tagalog', 'official', 1898, FPR_END, 'false', 'Tagalog in proclamations and Aguinaldo\'s oath', '公告与阿奎纳多之誓词用他加禄语', 'probable')
att(FPR, 'religion', 'rel.catholicism', 'predominant', 1898, FPR_END, 'true', 'Catholic population; the constitution separated church and state', '天主教居民；宪法规定政教分离', 'certain')
# the Philippines
att(PHL, 'government_type', 'gov.rep.presidential', '', 1946, 1972, 'false', 'Presidential republic under the 1935 constitution', '1935年宪法下之总统制共和国', 'certain')
att(PHL, 'government_type', 'gov.personalist', '', 1972, 1986, 'false', 'Marcos\'s rule by decree under martial law (1972–1981) and the 1973 constitution, with a prime minister from 1978 subordinate to him', '戒严（1972—1981年）与1973年宪法下马科斯以令治国，1978年起设隶属于其之总理', 'certain')
att(PHL, 'government_type', 'gov.rep.presidential', '', 1986, '', 'true', 'Presidential republic under the Freedom Constitution (1986) and the 1987 constitution', '自由宪法（1986年）与1987年宪法下之总统制共和国', 'certain')
att(PHL, 'capital', 'place.manila', 'seat', 1946, '', 'true', 'Manila, the seat of the presidency (Malacañang)', '总统府（马拉坎南宫）所在之马尼拉', 'certain')
att(PHL, 'capital', 'place.quezon_city', 'secondary', 1948, 1976, 'false', 'The official capital under Republic Act 333 (1948) until Presidential Decree 940 (1976), while most offices stayed in Manila', '依共和国第333号法令（1948年）至第940号总统令（1976年）为法定首都，然多数机关仍在马尼拉', 'certain')
att(PHL, 'ethnic_group', 'eth.tagalog', 'ruling', 1946, '', 'true', 'The Tagalog-based national language and Manila elite; presidents came from several groups (Ilocano, Visayan, Kapampangan)', '以他加禄语为基础之国语与马尼拉精英；总统出自多个族群（伊洛卡诺、米沙鄢、邦板牙）', 'disputed')
att(PHL, 'language', 'lang.filipino', 'official', 1946, '', 'true', 'The national language (Pilipino from 1959, Filipino from 1987)', '国语（1959年起称皮利皮诺语，1987年起称菲律宾语）', 'certain')
att(PHL, 'language', 'lang.english', 'official', 1946, '', 'false', 'Official with Filipino', '与菲律宾语同为官方语言', 'certain')
att(PHL, 'religion', 'rel.catholicism', 'majority', 1946, '', 'true', 'No state religion; Catholics 78.8% at the 2020 census', '无国教；2020年普查天主教徒占78.8%', 'certain', share='79', share_year='2020')
# Malaysia (and Malaya)
for pid, s_ in ([(MYS, 1957)] if A1 else [(MLA, 1957), (MYS, 1963)]):
    e_ = 1963 if pid == MLA else ''
    att(pid, 'government_type', 'gov.mon.constitutional', '', s_, e_, 'true', 'Federal constitutional monarchy: the Yang di-Pertuan Agong elected for five years by the Conference of Rulers from the nine hereditary rulers, a prime minister responsible to parliament', '联邦君主立宪制：最高元首由统治者会议自九位世袭统治者中选出，任期五年；首相对国会负责', 'certain')
    att(pid, 'capital', 'place.kuala_lumpur', 'seat', s_, e_, 'true', 'Kuala Lumpur', '吉隆坡', 'certain')
    att(pid, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true', 'The Malay rulers and UMNO-led governments; the special position of the Malays under Article 153', '马来统治者与巫统领导之政府；第153条所定马来人之特殊地位', 'certain')
    att(pid, 'language', 'lang.malay', 'official', s_, e_, 'true', 'Malay, the national language (Article 152)', '国语马来语（第152条）', 'certain')
    att(pid, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', 'Islam the religion of the federation (Article 3); Muslims about 63% in 2020', '伊斯兰教为联邦之宗教（第3条）；2020年穆斯林约占63%', 'certain')
att(MALAYA or MYS, 'language', 'lang.english', 'official', 1957, 1963 if not A1 else 1967, 'false', 'English remained an official language until the National Language Act 1967', '英语为官方语言至1967年国语法令', 'certain')
if not A1:
    att(MYS, 'language', 'lang.english', 'official', 1963, 1967, 'false', 'English remained an official language until the National Language Act 1967', '英语为官方语言至1967年国语法令', 'certain')
att(MYS, 'capital', 'place.putrajaya', 'secondary', 1999, '', 'false', 'Federal administrative centre: the prime minister\'s office from 1999', '联邦行政中心：1999年起为首相署所在地', 'certain')
# Singapore
att(SGP, 'government_type', 'gov.rep.parliamentary', '', 1965, '', 'true', 'Parliamentary republic dominated by the People\'s Action Party; an elected president with custodial powers from 1991', '人民行动党主导之议会共和制；1991年起总统民选并具监护权', 'certain')
att(SGP, 'capital', 'place.singapore', 'seat', 1965, '', 'true', 'Singapore (city-state)', '新加坡（城市国家）', 'certain')
att(SGP, 'ethnic_group', 'eth.han', 'majority', 1965, '', 'true', 'Chinese about 74% of residents; the government has been Chinese-majority', '华人约占居民74%；历届政府以华人为主', 'certain', share='74', share_year='2020')
att(SGP, 'language', 'lang.english', 'official', 1965, '', 'true', 'English, the working language', '工作语言英语', 'certain')
att(SGP, 'language', 'lang.malay', 'official', 1965, '', 'false', 'Malay, the national language', '国语马来语', 'certain')
att(SGP, 'language', 'lang.mandarin', 'official', 1965, '', 'false', 'Mandarin Chinese', '华语', 'certain')
att(SGP, 'language', 'lang.tamil', 'official', 1965, '', 'false', 'Tamil', '泰米尔语', 'certain')
att(SGP, 'religion', 'rel.buddhism', 'major', 1965, '', 'true', 'No state religion; Buddhists 31% at the 2020 census', '无国教；2020年普查佛教徒占31%', 'certain', share='31', share_year='2020')
# Brunei
att(BRN, 'government_type', 'gov.mon.absolute', '', 1984, '', 'true', 'The sultan as head of state and prime minister, governing under the emergency powers in force since 1962; no elected legislature', '苏丹兼国家元首与首相，依1962年以来之紧急权力施政；无民选立法机构', 'certain')
att(BRN, 'capital', 'place.bandar_seri_begawan', 'seat', 1984, '', 'true', 'Bandar Seri Begawan', '斯里巴加湾市', 'certain')
att(BRN, 'ethnic_group', 'eth.malay', 'ruling', 1984, '', 'true', 'The Bolkiah house and the Malay Muslim monarchy (Melayu Islam Beraja)', '博尔基亚王室与马来伊斯兰君主制', 'certain')
att(BRN, 'language', 'lang.malay', 'official', 1984, '', 'true', 'Malay', '马来语', 'certain')
att(BRN, 'religion', 'rel.sunni_islam', 'official', 1984, '', 'true', 'Shafi\'i Sunni Islam, the official religion', '官方宗教沙斐仪派逊尼伊斯兰教', 'certain')
# Timor-Leste
TLS_GOV = {'a': ('gov.rep.parliamentary', 'The government is formed from and answers to the National Parliament; the directly elected president has a veto and reserve powers but does not direct the government (S144 D3 a; enwiki calls the system semi-presidential)', '政府由国民议会产生并对其负责；直选总统有否决权与保留权力而不领导政府（S144 D3 a；英文维基称其为半总统制）', 'disputed'),
           'b': ('gov.rep.semi_presidential', 'Semi-presidential under the 2002 constitution: a directly elected president beside a government responsible to parliament (S144 D3 b, enwiki\'s label)', '2002年宪法下之半总统制：直选总统与对议会负责之政府并立（S144 D3 b，依英文维基）', 'disputed'),
           'c': ('gov.rep.semi_presidential', 'Premier-presidential (standards v1.45, S144 D3 c): a directly elected president with a veto and reserve powers beside a government formed from and responsible to the National Parliament and run by the prime minister; roles: president and prime minister', '总理—总统制（标准v1.45，S144 D3 c）：直选总统拥有否决权与保留权力，政府由国民议会产生、对其负责并由总理主持；角色：总统与总理', 'probable')}[SW['D3']]
att(TLS, 'government_type', TLS_GOV[0], '', 2002, '', 'true', TLS_GOV[1], TLS_GOV[2], TLS_GOV[3])
att(TLS, 'capital', 'place.dili', 'seat', 2002, '', 'true', 'Dili', '帝力', 'certain')
att(TLS, 'ethnic_group', 'eth.austronesian', 'majority', 2002, '', 'true', 'Austronesian-speaking peoples (Tetum and others), with Papuan-speaking groups in the east', '操南岛语诸族（德顿等），东部有操巴布亚语诸群体', 'probable')
att(TLS, 'language', 'lang.tetum', 'official', 2002, '', 'true', 'Tetum, official with Portuguese', '德顿语，与葡萄牙语同为官方语言', 'certain')
att(TLS, 'language', 'lang.portuguese', 'official', 2002, '', 'false', 'Portuguese, official with Tetum', '葡萄牙语，与德顿语同为官方语言', 'certain')
att(TLS, 'religion', 'rel.catholicism', 'predominant', 2002, '', 'true', 'No state religion; Catholics about 97%', '无国教；天主教徒约占97%', 'certain', share='97', share_year='2015')

# ------------------------------------------------------------------ 9. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=W)
IDN_A0 = ('Area: 1,484 thousand km² (derived: the CIA World Factbook total of 1,904,569 km² less Western New Guinea, about 420,500 km²), the extent reached under the federation of December 1949 – August 1950; in 1946–1949 the Republic itself held far less (Cliopatria 569 thousand km² in 1946, 122 in 1949). ',
          '面积：1,484千平方公里（推算：CIA《世界概况》总面积1,904,569平方公里减西新几内亚约420,500平方公里），即1949年12月—1950年8月联邦时期所达之范围；1946—1949年共和国本身所据远小于此（Cliopatria：1946年569千平方公里，1949年122千）。')
IDN_A1 = ('Area: 1,904.6 thousand km² (CIA World Factbook), with Western New Guinea from 1963; East Timor 1976–1999 not counted (§7b D4 b); one figure for every phase with the same territory (D15). ',
          '面积：1,904.6千平方公里（CIA《世界概况》），1963年起含西新几内亚；1976—1999年之东帝汶不计（§7b D4 b）；所控领土相同之各阶段取同一数值（D15）。')
TABLE = {IDN: {1945: (1484, 1950, 'derived', 'cia_wfb;cliopatria', 'probable', 69.57, 1950, IDN_A0, 'Population: 69.57 million (1950, UN WPP 2024).', '人口：6957万（1950年，联合国《世界人口展望》2024）。'),
               1950: (1484, 1955, 'derived', 'cia_wfb', 'probable', 86.05, 1959, ('Area: 1,484 thousand km² (derived as in the first phase), without Western New Guinea. ', '面积：1,484千平方公里（推算同前一阶段），不含西新几内亚。'), 'Population: 86.05 million (1959, UN WPP 2024).', '人口：8605万（1959年，联合国《世界人口展望》2024）。'),
               1959: (1904.6, 1963, 'published', 'cia_wfb', 'certain', 103.56, 1966, IDN_A1, 'Population: 103.56 million (1966, UN WPP 2024), within 10% of the 100 million threshold, so a published figure (D11); census of 1961: 97.1 million.', '人口：1亿356万（1966年，联合国《世界人口展望》2024），距1亿门槛不足10%，故用公布数据（D11）；1961年普查9710万。'),
               1966: (1904.6, 1990, 'published', 'cia_wfb', 'certain', 207.86, 1998, IDN_A1, 'Population: 207.86 million (1998, UN WPP 2024).', '人口：2亿786万（1998年，联合国《世界人口展望》2024）。'),
               1998: (1904.6, 2010, 'published', 'cia_wfb', 'certain', 285.72, 2025, IDN_A1, 'Population: 285.72 million (2025, UN WPP 2024).', '人口：2亿857万（2025年，联合国《世界人口展望》2024）。')},
         FPR: {1898: (200, 1898, 'estimate', 'enwiki', 'disputed', 5.5, 1898, ('Area: estimate; Luzon outside Manila and much of the Visayas held by the end of 1898, without Mindanao and Sulu (the Philippines today 300 thousand km²); not in Cliopatria. ', '面积：估计值；1898年底所据马尼拉以外之吕宋与米沙鄢之大部，不含棉兰老与苏禄（今菲律宾30万平方公里）；Cliopatria无此实体。'),
                       'Population: estimate over the same territory (the American census of 1903 counted 7.6 million in the whole archipelago).', '人口：同一领土之估计（1903年美国普查全群岛760万）。'),
               1899: (180, 1899, 'estimate', 'enwiki', 'disputed', 5.2, 1899, ('Area: estimate; the territory held in early 1899, before the American advance; less from November 1899. ', '面积：估计值；1899年初美军推进前所据之领土；1899年11月起更少。'),
                       'Population: estimate over the same territory (census of 1903: 7.6 million in the whole archipelago).', '人口：同一领土之估计（1903年普查全群岛760万）。')},
         PHL: {1946: (300, 1960, 'published', 'cia_wfb', 'certain', 38.99, 1972, ('Area: 300 thousand km² (CIA World Factbook), for every phase (D15). ', '面积：30万平方公里（CIA《世界概况》），适用于各阶段（D15）。'), 'Population: 38.99 million (1972, UN WPP 2024).', '人口：3899万（1972年，联合国《世界人口展望》2024）。'),
               1972: (300, 1980, 'published', 'cia_wfb', 'certain', 56.0, 1986, ('Area: 300 thousand km² (CIA World Factbook), for every phase (D15). ', '面积：30万平方公里（CIA《世界概况》），适用于各阶段（D15）。'), 'Population: 56.00 million (1986, UN WPP 2024).', '人口：5600万（1986年，联合国《世界人口展望》2024）。'),
               1986: (300, 2000, 'published', 'cia_wfb', 'certain', 112.73, 2024, ('Area: 300 thousand km² (CIA World Factbook), for every phase (D15). ', '面积：30万平方公里（CIA《世界概况》），适用于各阶段（D15）。'), 'Population: 112.73 million (2024, UN WPP 2024 via enwiki).', '人口：1亿1273万（2024年，联合国《世界人口展望》2024，经英文维基）。')},
         MYS: {1957: (132.3, 1960, 'published', 'cia_wfb', 'probable', 7.6, 1963, ('Area: Peninsular Malaysia, about 132.3 thousand km² (Cliopatria\'s Federation of Malaya 139.3 with coastal waters). ', '面积：马来半岛约132.3千平方公里（Cliopatria之马来亚联合邦含近岸水域为139.3）。'), 'Population: about 7.6 million (1963, estimate from the 1957 census of 6.28 million and the Department of Statistics series).', '人口：约760万（1963年，据1957年普查628万与统计局序列估计）。'),
               1963: (330.4, 1965, 'published', 'cia_wfb', 'certain', 18.1, 1990, ('Area: 329.8 thousand km² (CIA World Factbook) with Singapore (0.6) in 1963–1965. ', '面积：329.8千平方公里（CIA《世界概况》），1963—1965年另含新加坡（0.6）。'), 'Population: 18.10 million (1990, Department of Statistics Malaysia); 10.5 million in 1969.', '人口：1810万（1990年，马来西亚统计局）；1969年1050万。'),
               1991: (329.8, 2000, 'published', 'cia_wfb', 'certain', 34.3, 2025, ('Area: 329.8 thousand km² (CIA World Factbook). ', '面积：329.8千平方公里（CIA《世界概况》）。'), 'Population: 34.30 million (2025, Department of Statistics Malaysia).', '人口：3430万（2025年，马来西亚统计局）。')},
         SGP: {1965: (0.736, 2025, 'published', 'singstat', 'certain', 3.05, 1990, ('Area: 736 km² (Department of Statistics, 2025), one figure for every phase (D15): reclamation enlarged the island from 581.5 km² (1965). ', '面积：736平方公里（统计局，2025年），各阶段取同一数值（D15）：填海使岛域自581.5平方公里（1965年）扩大。'), 'Population: 3.05 million (1990, Department of Statistics), within 10% of the 3 million threshold, so a census figure (D11).', '人口：305万（1990年，统计局），距300万门槛不足10%，故用普查数据（D11）。'),
               1991: (0.736, 2025, 'published', 'singstat', 'certain', 6.11, 2025, ('Area: 736 km² (Department of Statistics, 2025), one figure for every phase (D15). ', '面积：736平方公里（统计局，2025年），各阶段取同一数值（D15）。'), 'Population: 6.11 million (2025, Department of Statistics).', '人口：611万（2025年，统计局）。')},
         BRN: {1984: (5.765, 2000, 'published', 'cia_wfb', 'certain', 0.459, 2025, ('Area: 5,765 km² (CIA World Factbook). ', '面积：5,765平方公里（CIA《世界概况》）。'), 'Population: 0.459 million (2025, UN WPP 2024 via enwiki).', '人口：45.9万（2025年，联合国《世界人口展望》2024，经英文维基）。')},
         TLS: {2002: (14.874, 2010, 'published', 'cia_wfb', 'certain', 1.4, 2025, ('Area: 14,874 km² (CIA World Factbook). ', '面积：14,874平方公里（CIA《世界概况》）。'), 'Population: about 1.4 million (2025, UN WPP 2024; 1.30 million in 2020).', '人口：约140万（2025年，联合国《世界人口展望》2024；2020年130万）。')}}
if not A1:
    TABLE[MLA] = {1957: TABLE[MYS].pop(1957)}
for pid in B10B:
    for sid, s, e in ph_rows(pid):
        a, ay, am, asrc, acert, p, py, aen_zh, pen, pzh = TABLE[pid][s]
        ay, py = min(max(ay, s), e), min(max(py, s), e)
        if pid == SGP and s == 1965:
            pm, psrc = 'census', 'singstat'
        elif pid == SGP:
            pm, psrc = 'published', 'singstat'
        elif pid == MYS and s == 1957 or (pid == MLA):
            pm, psrc = 'estimate', 'dosm_malaysia'
        elif pid == MYS:
            pm, psrc = 'published', 'dosm_malaysia'
        elif pid == FPR:
            pm, psrc = 'estimate', 'enwiki'
        else:
            pm, psrc = 'published', 'un_wpp2024'
        pcert = 'disputed' if pm == 'estimate' else 'certain'
        M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, aen_zh[0] + pen, aen_zh[1] + pzh)
for pid in B10B:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 10. exclusions (§2a)
d.add_exclusion(name_en='Republic of Negros', name_zh='内格罗斯共和国', start=1898, end=1901, region_id=SEA, outcome='i3', related_polity_id=FPR, source='enwiki',
    reason_en='S3-G02-B10b (S144), S128 C131: the Negrense revolt (3–6 November 1898) set up a provisional government under Aniceto Lacson, and a congress declared the Republican Canton of Negros, a canton of the Malolos Republic (27 November 1898); the cantonal government surrendered to the invading American forces on 4 March 1899 and came under American protection as the Federal State of Negros (I2 T1) until it was absorbed into the Philippine Islands (1901). Its own government lasted about four months (I3); as a canton it was part of the First Republic (enwiki "Republic of Negros").',
    reason_zh='S3-G02-B10b（S144），S128 C131：内格罗斯起义（1898年11月3—6日）建立以阿涅塞托·拉克森为首之临时政府，议会宣布内格罗斯共和州，为马洛洛斯共和国之一州（1898年11月27日）；州政府于1899年3月4日向入侵之美军投降，以内格罗斯联邦州受美国保护（I2 T1），至1901年并入菲律宾群岛。其自有政府约存四个月（I3）；作为州属第一共和国之一部（英文维基“内格罗斯共和国”）。')
d.add_exclusion(name_en='Republic of Zamboanga', name_zh='三宝颜共和国', start=1899, end=1903, region_id=SEA, outcome='i3', related_polity_id=FPR, source='enwiki',
    reason_en='S3-G02-B10b (S144), S128 C132: General Vicente Álvarez\'s revolutionary government took Fort Pilar from the Spanish (18 May 1899) and declared independence (28 May); it was overthrown when Isidro Midel let American forces into Zamboanga (16 November 1899), after which the "republic" was an American protectorate (I2 T1) under Midel and Arquiza until its dissolution (March 1903). Its own government held Zamboanga for about six months (I3; enwiki "Republic of Zamboanga").',
    reason_zh='S3-G02-B10b（S144），S128 C132：维森特·阿尔瓦雷斯将军之革命政府自西班牙人手中取得皮拉尔堡（1899年5月18日）并宣布独立（5月28日）；伊西德罗·米德尔引美军入三宝颜（1899年11月16日）后被推翻，此后“共和国”在米德尔与阿尔基萨下为美国保护国（I2 T1），至1903年3月解散。其自有政府据三宝颜约六个月（I3；英文维基“三宝颜共和国”）。')
d.add_exclusion(name_en='Darul Islam (Islamic State of Indonesia)', name_zh='伊斯兰国（印度尼西亚伊斯兰国）', start=1949, end=1962, region_id=SEA, outcome='i3', related_polity_id=IDN, source='enwiki',
    reason_en='S3-G02-B10b (S144), S128 C149: Kartosoewirjo proclaimed the Negara Islam Indonesia in West Java (7 August 1949), joined by Kahar Muzakkar in South Sulawesi (1951) and Daud Beureu\'eh in Aceh (1953). At its height (1957) its guerrillas held much of the countryside of West Java, South Sulawesi and Aceh while the government held the towns, but it never held a defined, administered territory with a capital: insurgent zones, not a state (I3; I1 at most partly). Crushed after 1959; Kartosoewirjo captured and executed (1962) (enwiki "Darul Islam (Indonesia)").',
    reason_zh='S3-G02-B10b（S144），S128 C149：卡托苏维尔佐于西爪哇宣布印度尼西亚伊斯兰国（1949年8月7日），南苏拉威西之卡哈尔·穆扎卡尔（1951年）与亚齐之达乌德·布鲁埃（1953年）相继加入。全盛时（1957年）其游击队据有西爪哇、南苏拉威西与亚齐之大片乡间而政府据城镇，然始终未据有设首都、有行政之确定领土：属叛乱区而非国家（I3；I1至多部分符合）。1959年后被镇压；卡托苏维尔佐被捕并处决（1962年）（英文维基“伊斯兰国（印度尼西亚）”）。')
d.add_exclusion(name_en='PRRI and Permesta', name_zh='印尼共和国革命政府与全面斗争', start=1958, end=1961, region_id=SEA, outcome='i3', related_polity_id=IDN, source='enwiki',
    reason_en='S3-G02-B10b (S144), S128 C150: the Revolutionary Government of the Republic of Indonesia, proclaimed at Padang on 15 February 1958 and joined by the Permesta movement of North Sulawesi (17 February), claimed to be Indonesia\'s government, not a new state; the army retook Padang and Bukittinggi (April–May 1958) and Manado (June 1958), after which the rebels held only guerrilla zones until the amnesty of 1961. Territory held for a few months (I3; enwiki "Revolutionary Government of the Republic of Indonesia", "Permesta").',
    reason_zh='S3-G02-B10b（S144），S128 C150：1958年2月15日于巴东宣布之印尼共和国革命政府，2月17日北苏拉威西之全面斗争运动加入，自称印尼之政府而非新国家；国军收复巴东与武吉丁宜（1958年4—5月）及万鸦老（1958年6月），此后叛军仅据游击区至1961年大赦。据有领土仅数月（I3；英文维基“印度尼西亚共和国革命政府”“全面斗争”）。')

# ------------------------------------------------------------------ 11. flags (§7c, strict; rows in notes/review/S3-G02-flag-check.csv)
d.add_flag(IDN, start=1945, commons_file='Flag of Indonesia.svg', evidence='official', source='enwiki', name_en='Sang Saka Merah-Putih', name_zh='红白旗',
           certainty='certain', note_en='Red over white, raised at the proclamation of 17 August 1945 and fixed in the 1945 constitution (art. 35) (enwiki "Flag of Indonesia").', note_zh='上红下白，1945年8月17日宣布独立时升起，载于1945年宪法（第35条）（英文维基“印度尼西亚国旗”）。')
d.add_flag(FPR, start=1898, end=FPR_END, commons_file='Flag of the Philippines (1898–1901).svg', evidence='attested', source='enwiki', name_en='Flag of the Philippines', name_zh='菲律宾国旗',
           certainty='certain', note_en='The blue, red and white flag with a sun and three stars in a white triangle, first flown at Alapan (28 May 1898) and unfurled at the declaration of independence at Kawit (12 June 1898); this version shows the sun with a face (enwiki "Flag of the Philippines", "First Philippine Republic").', note_zh='蓝红白三色、白色三角内有太阳与三星之旗，首见于阿拉潘（1898年5月28日），于甲维特宣布独立时展开（1898年6月12日）；此版本太阳有面孔（英文维基“菲律宾国旗”“菲律宾第一共和国”）。')
d.add_flag(PHL, start=1946, commons_file='Flag of the Philippines.svg', evidence='official', source='enwiki', name_en='Flag of the Philippines', name_zh='菲律宾国旗',
           certainty='certain', note_en='The flag of 1898 in its standardised form, hoisted at independence (4 July 1946); the shade of blue varied (navy, a light blue in 1985–1986) until the Flag and Heraldic Code of 1998 fixed royal blue: variants of one design, one row (enwiki "Flag of the Philippines").', note_zh='1898年旗之标准化形式，独立时升起（1946年7月4日）；蓝色色调曾有变化（深蓝，1985—1986年浅蓝），至1998年旗帜与纹章法定为宝蓝：同一图案之变体，记为一行（英文维基“菲律宾国旗”）。')
if A1:
    d.add_flag(MYS, start=1957, end=1963, commons_file='Flag of Malaya.svg', evidence='official', source='enwiki', name_en='Flag of Malaya', name_zh='马来亚国旗',
               certainty='certain', note_en='Eleven red and white stripes with a crescent and eleven-pointed star on blue, adopted for the Federation in 1950 and kept at independence (enwiki "Flag of Malaysia").', note_zh='十一道红白条纹、蓝底新月与十一角星，1950年为联合邦所采用，独立时沿用（英文维基“马来西亚国旗”）。')
else:
    d.add_flag(MLA, start=1957, end=1963, commons_file='Flag of Malaya.svg', evidence='official', source='enwiki', name_en='Flag of Malaya', name_zh='马来亚国旗',
               certainty='certain', note_en='Eleven red and white stripes with a crescent and eleven-pointed star on blue, adopted for the Federation in 1950 and kept at independence (enwiki "Flag of Malaysia").', note_zh='十一道红白条纹、蓝底新月与十一角星，1950年为联合邦所采用，独立时沿用（英文维基“马来西亚国旗”）。')
d.add_flag(MYS, start=1963, commons_file='Flag of Malaysia.svg', evidence='official', source='enwiki', name_en='Jalur Gemilang', name_zh='辉煌条纹旗',
           certainty='certain', note_en='Fourteen stripes and a fourteen-pointed star for the states of Malaysia, from 16 September 1963 (named Jalur Gemilang in 1997) (enwiki "Flag of Malaysia").', note_zh='十四道条纹与十四角星代表马来西亚诸州，1963年9月16日起（1997年定名“辉煌条纹”）（英文维基“马来西亚国旗”）。')
d.add_flag(SGP, start=1965, commons_file='Flag of Singapore.svg', evidence='official', source='enwiki', name_en='Flag of Singapore', name_zh='新加坡国旗',
           certainty='certain', note_en='Red over white with a crescent and five stars, adopted for the self-governing state on 3 December 1959 and kept at independence (enwiki "Flag of Singapore").', note_zh='上红下白、新月与五星，1959年12月3日为自治邦所采用，独立时沿用（英文维基“新加坡国旗”）。')
d.add_flag(BRN, start=1984, commons_file='Flag of Brunei.svg', evidence='official', source='enwiki', name_en='Flag of Brunei', name_zh='文莱国旗',
           certainty='certain', note_en='Yellow with white and black diagonal bands and the state crest, in its present form since the constitution of 1959 (enwiki "Flag of Brunei").', note_zh='黄底、白黑斜带与国徽，现行形式自1959年宪法起（英文维基“文莱国旗”）。')
d.add_flag(TLS, start=2002, commons_file='Flag of Timor-Leste.svg', evidence='official', source='enwiki', name_en='Flag of Timor-Leste', name_zh='东帝汶国旗',
           certainty='certain', note_en='Red with a yellow and a black triangle and a white star, the flag of FRETILIN\'s proclamation of 1975, raised at independence on 20 May 2002 (enwiki "Flag of Timor-Leste").', note_zh='红底、黄黑两三角与白星，即1975年革阵宣布独立之旗，2002年5月20日独立时升起（英文维基“东帝汶国旗”）。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
d.set_crosswalk(IDN, 'Republic of Indonesia', relation='same', wikidata='Q252', note_en='Snapshots 1946–2024: 569 (1946), 408 (1947–1948), 122 (1949) and about 2,020 thousand km² from 1950 (polygons with coastal waters); East Timor drawn in 1976–2005', note_zh='快照1946—2024年：569（1946年）、408（1947—1948年）、122（1949年），1950年起约2,020千平方公里（多边形含近岸水域）；1976—2005年绘入东帝汶', source='cliopatria')
d.set_crosswalk(PHL, 'Republic of the Philippines', relation='same', wikidata='Q928', note_en='Snapshots 1947–2024, 343.6 thousand km² (polygons with coastal waters)', note_zh='快照1947—2024年，343.6千平方公里（多边形含近岸水域）', source='cliopatria')
d.set_crosswalk(MALAYA or MYS, 'Federation of Malaya', relation='same' if not A1 else 'part', wikidata='Q1479726', note_en='Snapshots 1958–1962, 139.3 thousand km²' + ('; the first part of this polity (S144 D1 a)' if A1 else ''), note_zh='快照1958—1962年，139.3千平方公里' + ('；本政权之前段（S144 D1 a）' if A1 else ''), source='cliopatria')
d.set_crosswalk(MYS, 'Malaysia', relation='same' if not A1 else 'part', wikidata='Q833', note_en='Snapshots 1963–2024, 346.9–347.8 thousand km²' + ('; this polity from 1963 (S144 D1 a)' if A1 else ''), note_zh='快照1963—2024年，346.9—347.8千平方公里' + ('；本政权1963年以后（S144 D1 a）' if A1 else ''), source='cliopatria')
d.set_crosswalk(SGP, 'Republic of Singapore', relation='same', wikidata='Q334', note_en='Snapshots 1967–2024, 0.7 thousand km²', note_zh='快照1967—2024年，0.7千平方公里', source='cliopatria')
d.set_crosswalk(BRN, 'Sultanate of Brunei', relation='part', wikidata='Q887803', note_en='Cliopatria draws one Brunei 1363–2024; its snapshots from 1984 are this polity (the earlier ones P00665)', note_zh='Cliopatria绘一文莱1363—2024年；其1984年后之快照即本政权（此前者为P00665）', source='cliopatria')
d.set_crosswalk(TLS, 'East Timor', relation='same', wikidata='Q574', note_en='Snapshots 2006–2024, 18.6 thousand km² (polygons with coastal waters)', note_zh='快照2006—2024年，18.6千平方公里（多边形含近岸水域）', source='cliopatria')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #26 Republic of Ghana 1993– (typical current
#     state), #24 USSR 1946–1964, #6 Western Qin; for the region the ROK and Japan phases of S102.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'Adopted the standard industrial and communications technology of its time.', '采用同时代通行之工业与通信技术。')
RT = {}
RT[IDN] = {1945: CC(g('D', 'War, blockade and inflation of rival currencies; estates and oil fields wrecked.', '战争、封锁与多种货币之通胀；种植园与油田毁坏。'),
                    g('C', 'Guerrilla resistance outlasted two Dutch offensives; independence won by war and UN diplomacy.', '游击抵抗挺过荷军两次攻势；以战争与联合国外交赢得独立。'),
                    g('B', 'Pancasila and Indonesian as the national language; the Generation of 1945 writers (Chairil Anwar).', '建国五基与国语印度尼西亚语；“四五年派”作家（凯里尔·安瓦尔）。'),
                    TC, g('C', 'Provisional cabinets, rival armed bands and the Madiun affair.', '临时内阁、敌对武装与茉莉芬事件。'),
                    g('D', 'Famine of the Japanese years, war displacement and epidemics.', '日据时期饥荒、战乱流离与疫病。')),
           1950: CC(g('C', 'Export economy of rubber, oil and tin; nationalisation of Dutch firms (1957).', '橡胶、石油与锡之出口经济；荷兰企业国有化（1957年）。'),
                    g('C', 'Suppressed the South Maluku, Darul Islam and PRRI rebellions.', '平定南马鲁古、伊斯兰国与革命政府诸叛乱。'),
                    g('B', 'Hosted the Asian–African Conference at Bandung (1955); Pramoedya\'s fiction.', '主办万隆亚非会议（1955年）；普拉姆迪亚之小说。'),
                    TC, g('C', 'Six cabinets in nine years; the 1955 election; regional revolts.', '九年六届内阁；1955年大选；地方叛乱。'),
                    g('C', 'Mass schooling begun; literacy rising from under 20%.', '开展大众教育；识字率自不足20%上升。')),
           1959: CC(g('D', 'Hyperinflation above 600% (1965) and collapsing exports.', '恶性通胀逾600%（1965年）与出口崩溃。'),
                    g('B', 'Soviet-armed forces won West New Guinea (1962–1963) and waged Konfrontasi.', '苏联装备之军队取得西新几内亚（1962—1963年）并发动对抗。'),
                    g('B', 'Co-founder of the Non-Aligned Movement (1961); the GANEFO games (1963).', '不结盟运动创始国之一（1961年）；新兴力量运动会（1963年）。'),
                    TC, g('C', 'Personal rule balancing army and PKI; parliament dissolved (1960).', '平衡军队与印尼共之个人统治；解散国会（1960年）。'),
                    g('D', 'Food shortages and the mass killings of 1965–1966.', '粮食短缺与1965—1966年大屠杀。')),
           1966: CC(g('B', 'Average growth near 7%; oil boom; rice self-sufficiency (1984).', '年均增长近7%；石油繁荣；稻米自给（1984年）。'),
                    g('B', 'The region\'s largest armed forces; conquest of East Timor (1975).', '本区域最大之武装力量；征服东帝汶（1975年）。'),
                    g('C', 'State-guided Pancasila culture; censorship of the left.', '国家主导之建国五基文化；审查左翼。'),
                    TC, g('B', 'Technocratic planning (Repelita) under Suharto\'s personal and military authority.', '苏哈托个人与军方权威下之技术官僚规划（五年计划）。'),
                    g('B', 'Poverty fell from about 60% to 11%; near-universal primary schooling.', '贫困率自约60%降至11%；小学教育近乎普及。')),
           1998: CC(g('B', 'G20 member; a trillion-dollar economy and nickel processing.', '二十国集团成员；万亿美元经济体与镍加工。'),
                    g('C', 'Defends its territory; no wars abroad; Aceh peace (2005).', '守土有效；无对外战争；亚齐和平（2005年）。'),
                    g('C', 'Largest Muslim-majority democracy; national culture of ordinary reach.', '最大之穆斯林多数民主国家；民族文化影响一般。'),
                    TC, g('B', 'Direct elections from 2004 and decentralisation; corruption indices middling.', '2004年起直选与地方分权；腐败指数居中。'),
                    g('B', 'HDI about 0.71 (high); universal health insurance (2014).', '人类发展指数约0.71（高）；全民健康保险（2014年）。'))}
RT[FPR] = {1898: CC(g('C', 'Limited evidence; a national loan and tax decrees in a war economy.', '证据有限；战时经济中之国债与税令。'),
                    g('B', 'Liberated most of the islands from Spain within months of 1898.', '1898年数月内自西班牙解放诸岛大部。'),
                    g('C', 'The declaration of independence, flag and anthem (Marcha Nacional Filipina).', '独立宣言、国旗与国歌（《菲律宾国民进行曲》）。'),
                    TC, g('C', 'Decrees of a revolutionary government with provincial councils.', '设省议会之革命政府诸令。'),
                    g('C', 'Limited evidence; schools and the University of the Philippines Literary (Malolos).', '证据有限；学校与马洛洛斯之菲律宾文学大学。')),
           1899: CC(g('D', 'War devastation; paper money circulating only locally.', '战争破坏；纸币仅在局部流通。'),
                    g('C', 'Lost the conventional war to the United States; guerrilla resistance.', '常规战争败于美国；游击抵抗。'),
                    g('C', 'The Malolos Constitution and the nationalist press (La Independencia).', '马洛洛斯宪法与民族主义报刊（《独立报》）。'),
                    TC, g('C', 'A constitutional republic in name; government fleeing from capital to capital.', '名义上之立宪共和国；政府辗转于诸都之间。'),
                    g('D', 'War deaths, famine and cholera in the war zones.', '战区之战死、饥荒与霍乱。'))}
RT[PHL] = {1946: CC(g('B', 'Among Asia\'s more developed economies in the 1950s; import-substitution industry.', '1950年代居亚洲较发达经济体之列；进口替代工业。'),
                    g('C', 'Defeated the Huks; contingent in Korea; reliance on US bases.', '击败虎克军；派兵赴朝鲜；依赖美国基地。'),
                    g('C', 'English-language and Tagalog literature of ordinary reach.', '英语与他加禄语文学，影响一般。'),
                    TC, g('B', 'Regular elections and a civil service, with oligarchic patronage.', '定期选举与文官制度，兼有寡头庇护。'),
                    g('B', 'Literacy about 72% (1960); the region\'s high school enrolment.', '识字率约72%（1960年）；区域内入学率较高。')),
           1972: CC(g('C', 'Crony monopolies; debt crisis and contraction of 1984–1985.', '亲信垄断；1984—1985年债务危机与经济收缩。'),
                    g('C', 'Communist and Moro insurgencies contained, not defeated.', '共产党与摩洛叛乱受遏而未平。'),
                    g('C', 'Censored press; state-sponsored culture (Cultural Center).', '受审查之报刊；国家资助之文化（文化中心）。'),
                    TC, g('C', 'Rule by decree and martial law; personal and family networks.', '以令治国与戒严；个人与家族网络。'),
                    g('C', 'Rising poverty (about 49% in 1985).', '贫困上升（1985年约49%）。')),
           1986: CC(g('B', 'Remittances and business-process outsourcing; growth near 6% in the 2010s.', '侨汇与业务流程外包；2010年代增长近6%。'),
                    g('C', 'Internal insurgencies; maritime disputes in the South China Sea.', '国内叛乱；南海之海上争端。'),
                    g('C', 'Popular culture of ordinary regional reach.', '流行文化之区域影响一般。'),
                    TC, g('B', 'Elected presidents and alternation since 1986; patronage politics persists.', '1986年以来民选总统与轮替；庇护政治仍存。'),
                    g('B', 'HDI about 0.71 (high); universal health care law (2019).', '人类发展指数约0.71（高）；全民医保法（2019年）。'))}
RT_MYS = {1957: CC(g('B', 'World\'s leading producer of natural rubber and tin.', '世界首要之天然橡胶与锡生产国。'),
                   g('C', 'Ended the Malayan Emergency (1960) with Commonwealth forces.', '与英联邦军结束马来亚紧急状态（1960年）。'),
                   g('C', 'National culture of ordinary reach.', '民族文化影响一般。'), TC,
                   g('B', 'Westminster cabinet and civil service; ethnic bargain of the Alliance.', '威斯敏斯特式内阁与文官；联盟之族群协议。'),
                   g('B', 'Rural development and schooling expanding.', '乡村发展与教育扩张。')),
          1963: CC(g('B', 'Export-led growth; electronics plants in free-trade zones (1970s).', '出口导向增长；自由贸易区之电子厂（1970年代）。'),
                   g('C', 'Held off Konfrontasi with Commonwealth support.', '在英联邦支持下顶住对抗。'),
                   g('C', 'National culture policy (1971) of ordinary reach.', '国家文化政策（1971年），影响一般。'), TC,
                   g('B', 'Stable federal government; emergency rule 1969–1971.', '稳定之联邦政府；1969—1971年紧急统治。'),
                   g('B', 'Poverty fell from 49% (1970) to 17% (1990).', '贫困率自49%（1970年）降至17%（1990年）。')),
          1991: CC(g('B', 'Upper-middle-income exporter of electronics, oil and palm oil.', '电子、石油与棕榈油之中上收入出口国。'),
                   g('C', 'Defends its territory; no wars.', '守土有效；无战事。'),
                   g('C', 'National culture of ordinary reach.', '民族文化影响一般。'),
                   g('B', 'Semiconductor assembly and testing hub; national car (Proton).', '半导体封装测试中心；国产汽车（宝腾）。'),
                   g('B', 'Effective administration; alternation of power from 2018.', '行政有效；2018年起政党轮替。'),
                   g('B', 'HDI about 0.80 (very high).', '人类发展指数约0.80（极高）。'))}
RT[MYS] = RT_MYS if A1 else {k: v for k, v in RT_MYS.items() if k != 1957}
if not A1:
    RT[MLA] = {1957: RT_MYS[1957]}
RT[SGP] = {1965: CC(g('A', 'Asian Tiger: a leading port, refinery and financial centre.', '亚洲四小龙：领先之港口、炼油与金融中心。'),
                    g('C', 'National service and a modern force for deterrence; no wars.', '国民服役与现代化威慑力量；无战事。'),
                    g('C', 'Multiracial national culture of ordinary reach.', '多元种族之国家文化，影响一般。'),
                    g('B', 'Container port and industrial estates at the regional frontier.', '集装箱港口与工业区居区域前沿。'),
                    g('A', 'Meritocratic civil service and low corruption; studied abroad.', '任人唯贤之文官与低腐败；为外国所研习。'),
                    g('A', 'Public housing for most citizens (HDB); the Central Provident Fund.', '多数国民住组屋（建屋局）；中央公积金。')),
           1991: CC(g('A', 'Global financial and trading hub with high per-capita income.', '全球金融与贸易枢纽，人均收入高。'),
                    g('C', 'Modern but small forces for deterrence; no wars.', '现代但规模小之威慑力量；无战事。'),
                    g('C', 'Multiracial national culture of ordinary reach.', '多元种族之国家文化，影响一般。'),
                    g('A', 'Research hubs (Biopolis) and leading digital infrastructure.', '研发中心（启奥城）与领先之数字基础设施。'),
                    g('A', 'Top rule-of-law and government-effectiveness scores (World Bank).', '世界银行法治与政府效能评分居前列。'),
                    g('A', 'HDI about 0.95; life expectancy about 83.', '人类发展指数约0.95；预期寿命约83岁。'))}
RT[BRN] = {1984: CC(g('B', 'Oil and gas wealth; among the highest incomes in Asia.', '石油与天然气财富；亚洲收入最高者之一。'),
                    g('C', 'Small forces with a British Gurkha garrison.', '小规模武装，驻有英国廓尔喀部队。'),
                    g('C', 'Malay Islamic monarchy (MIB) of ordinary reach.', '马来伊斯兰君主制理念，影响一般。'),
                    TC, g('B', 'Stable absolute monarchy and civil service; no elected legislature.', '稳定之君主专制与文官；无民选立法机构。'),
                    g('B', 'Free schooling and health care; HDI about 0.82.', '免费教育与医疗；人类发展指数约0.82。'))}
RT[TLS] = {2002: CC(g('C', 'Petroleum Fund revenues; subsistence farming for most people.', '石油基金收入；多数人自给农业。'),
                    g('D', 'Could not keep order in 2006; relied on Australian-led forces.', '2006年无力维持秩序；依赖澳大利亚领导之部队。'),
                    g('C', 'National culture of local reach.', '民族文化影响限于本地。'),
                    TC, g('C', 'Crisis of 2006 and attack on the president (2008); peaceful elections since.', '2006年危机与2008年总统遇袭；此后选举和平。'),
                    g('C', 'HDI about 0.63; child malnutrition among the highest in Asia.', '人类发展指数约0.63；儿童营养不良率居亚洲前列。'))}
RSRC = {IDN: 'enwiki;britannica_indonesia', FPR: 'enwiki;britannica_aguinaldo', PHL: W, MYS: W, SGP: W, BRN: W, TLS: W, MLA: W}
for pid in B10B:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B10B:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years: every span note of the batch in the standard form (standards v1.44; V46 asserted)
import nominal_labels
for pid in B10B:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
