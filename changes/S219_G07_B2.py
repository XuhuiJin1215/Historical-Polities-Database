"""S219 — S3-G07-B2: the Rus' principalities of the south and west (East Europe, second batch).
Legacy polities checked, re-phased and sourced: the Principality of Volhynia (P00437), the Principality of Chernigov (P00463), the Principality of
Smolensk (P00482), the Principality of Galicia (P00514), the Principality of Kiev (P00523), the Kingdom of Galicia-Volhynia (P00553).
Tests (S217 screening, R1 a): Peremyshl, Terebovlia and Zvenigorod (C028, D1), Novgorod-Seversky (C030, D6), Turov-Pinsk (C034, D5).
Recorded: the Zvenigorod and Terebovl appanages, the Volhynian appanages and Novgorod-Seversky before c. 1200, the Turov appanages, the junior
principalities of the south-west and of the Chernigov and Smolensk lands after c. 1200 (filter, R1 a: C037, C038), Kiev under the Horde and Lithuania.
APPLIED 2026-11-18 (D1–D6 a; Xuhui). Report notes/sessions/2026-11-18-S219-G07-B2.md. Template: changes/S218_G07_B1.py.
East Europe Rules R1–R6 a (standards v1.52): R1 a (Rus' principalities tested singly before c. 1200, F1 from c. 1200 with the grand-princely or royal title + F3).

W11 (revised S199): decided D1–D6 a (all as written).
Decisions (see the report):
  D1 Galicia's start: 'a' c. 1084, the Rostislavichi's land of Peremyshl, Zvenigorod and Terebovl (the senior seat at Peremyshl; Halych the capital
     from 1141) is the first phase of Galicia; C028 covered | 'b' the Principality of Peremyshl (1084–1141) a polity of its own | 'c' the legacy start 1124.
  D2 Galicia-Volhynia after Roman's death (1205–1238): 'a' one polity without a gap: Volodymyr stayed with princes of the Volhynian house (Alexander of
     Belz, then Daniel from 1215) while rival lines and Hungarian princes held Halych | 'b' a gap 1206–1215 (Roman's sons dispossessed) | 'c' two polities,
     Roman's union (1199–1205) and the Romanovichi kingdom (1215/1238–1349).
  D3 Galicia-Volhynia's end: 'a' 1349 (Casimir III took Halych; Lubart, the boyars' choice, kept Volhynia) | 'b' 1340 (the death of Bolesław-Yury II,
     "the demise" of the state in the Encyclopedia of Ukraine).
  D4 Chernigov's end: 'a' c. 1300 (the end of Roman of Bryansk's line of grand princes; Bryansk passed to the Smolensk princes; Nominal end: 1401) |
     'b' 1356 (Algirdas took Bryansk) | 'c' 1246 (Michael killed at the Horde).
  D5 Turov (C034): 'a' added for 1157–1196 (Yury Yaroslavich held Turov against Kiev's sieges of 1157 and 1160; his sons kept the senior seat at Turov) |
     'b' added for 1157–1168 only (the division among his five sons ends it) | 'c' recorded i5_v1.
  D6 Novgorod-Seversky (C030): 'a' recorded i5_v1 (its princes moved to Chernigov by seniority; the head of the Olgovichi kept authority) | 'b' added for
     1164–1198 (Igor's campaign of 1185 "without the knowledge of the grand prince").

Run from the repo root:  python changes/S219_G07_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S219')
DATE = '2026-11-18'
W = 'enwiki'
R_ = 'ruwiki'
WR = 'enwiki;ruwiki'
RW = 'ruwiki;enwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
VOL, CHE, SMO, GAL, KIE, GVO = 'P00437', 'P00463', 'P00482', 'P00514', 'P00523', 'P00553'
LEG = [VOL, CHE, SMO, GAL, KIE, GVO]
KR, POL, MONG, GH, LITH, HUN, POLA, VSU = 'P00358', 'P00413', 'P00561', 'P00573', 'P00584', 'P00367', 'P00430', 'P00516'
TAG = ('S3-G07-B2 (S219): ', 'S3-G07-B2（S219）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

EOU_GAL, EOU_HAL, EOU_GV, EOU_TUR, EOU_CHE, EOU_KYI = (
    'eou_galicia_rostyslavychi', 'eou_halych_principality', 'eou_galicia_volhynia', 'eou_turiv_pynsk', 'eou_chernihiv_principality', 'eou_kyivan_rus_kyiv')
for args in [
        (EOU_GAL, 'Encyclopedia of Ukraine, "Galicia" and "Volodymyrko Volodarovych" (read through search extracts)', 'https://www.encyclopediaofukraine.com/pages%5CG%5CA%5CGalicia.htm', DATE,
         'Search extracts: from 1084 Yaroslav\'s great-grandsons Riuryk, Volodar and Vasylko Rostyslavych ruled the lands of Peremyshl, Zvenyhorod and Terebovlia; Volodymyrko '
         'Volodarovych inherited Zvenyhorod in 1124, Peremyshl in 1129 and Terebovlia and the Halych land in 1141, and made princely Halych his capital.'),
        (EOU_HAL, 'Encyclopedia of Ukraine, "Halych principality", "Volodar Rostyslavych", "Vasylko Rostyslavych" (1988–1993; read through search extracts)',
         'https://www.encyclopediaofukraine.com/pages%5CH%5CA%5CHalychprincipality.htm', DATE,
         'Search extracts: Volodar and his brothers ruled Halych principality from ca 1084 and are regarded as its cofounders; he and Vasylko defeated Sviatopolk II in 1097 and the '
         'Hungarians in 1099 near Peremyshl; when Volodymyr Yaroslavych, the last Rostyslavych prince, died in 1199 the boyars invited Roman Mstyslavych of Volhynia.'),
        (EOU_GV, 'Encyclopedia of Ukraine, "Galicia-Volhynia, Principality of", "Danylo Romanovych", "Vasylko Romanovych" (1988–1993; read through search extracts)',
         'https://www.encyclopediaofukraine.com/pages%5CG%5CA%5CGalicia6VolhyniaPrincipalityof.htm', DATE,
         'Search extracts: a state founded in 1199 by Roman Mstyslavych, prince of Volhynia from 1170, who united Galicia and Volhynia; the Romanovych dynasty ruled it until its demise '
         'in 1340; the rebellions and wars lasted until 1238, when Danylo, having consolidated his rule in Volhynia, seized Galicia; Danylo king of Rus\' from 1253; after his death in 1264 '
         'Vasylko became the eldest of the dynasty and de facto ruler of all Galicia-Volhynia.'),
        (EOU_TUR, 'Encyclopedia of Ukraine, "Turiv-Pynsk principality" (1993; read through a search extract)', 'https://encyclopediaofukraine.com/pages%5CT%5CU%5CTuriv6Pynskprincipality.htm', DATE,
         'Search extract: the principality was ruled directly by the grand prince in Kyiv until Yurii Yaroslavych, a descendant of Sviatopolk II Iziaslavych, wrested Turiv from Kyiv\'s '
         'control (1157); in the second half of the 12th century it was divided among Yurii\'s sons.'),
        (EOU_CHE, 'Encyclopedia of Ukraine, "Chernihiv principality", "Chernihiv", "Siversk principality", "Ihor Sviatoslavych" (1984–1993; read through search extracts)',
         'https://www.encyclopediaofukraine.com/pages%5CC%5CH%5CChernihivprincipality.htm', DATE,
         'Search extracts: some appanages, particularly Novhorod-Siverskyi, developed into principalities, but the authority of the Chernihiv prince as head of the princely house remained '
         'great; Chernihiv fell under the control of the Briansk principality in the second half of the 13th century and was incorporated into the Grand Duchy of Lithuania in the second '
         'half of the 14th; Ihor organised the campaign of 1185 without the knowledge of the grand prince of Kyiv.'),
        (EOU_KYI, 'Encyclopedia of Ukraine, "Kyivan Rus\'" and "Dmytro, Voivode" (read through search extracts)', 'https://www.encyclopediaofukraine.com/pages%5CK%5CY%5CKyivanRushDA.htm', DATE,
         'Search extracts: after Mstyslav (d. 1132) and Yaropolk II the Kyiv, Polatsk, Turiv-Pynsk, Volodymyr, Halych, Chernihiv and Pereiaslav principalities emerged as independent '
         'and separate entities; Dmytro, Kyiv voivode of Danylo Romanovych, defended Kyiv against the Tatars in 1240.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(),
               note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-18)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.peremyshl', 'Peremyshl', '佩列梅什利', 'Przemyśl, Poland', '波兰普热梅希尔', 'POL', '49.783', '22.767', 'Q208473', 'Seat of the senior Rostislavich prince (1084–1141)', '罗斯季斯拉夫系长公之驻地（1084—1141年）'),
        ('place.turov', 'Turov', '图罗夫', 'Turaŭ, Belarus', '白俄罗斯图拉乌', 'BLR', '52.07', '27.74', 'Q265670', 'Seat of the princes of Turov on the Pripyat', '普里皮亚季河畔图罗夫诸王公之驻地'),
        ('place.bryansk', 'Bryansk', '布良斯克', 'Bryansk, Russia', '俄罗斯布良斯克', 'RUS', '53.243', '34.367', 'Q2801', 'Seat of the grand princes of Chernigov after 1246', '1246年后切尔尼戈夫大公之驻地'),
        ('place.kholm', 'Kholm', '霍尔姆', 'Chełm, Poland', '波兰海乌姆', 'POL', '51.132', '23.478', 'Q234184', 'Daniel of Galicia\'s residence from the 1240s', '加利西亚的达尼尔自1240年代起之驻地'),
        ('place.lviv', 'Lviv', '利沃夫', 'Lviv, Ukraine', '乌克兰利沃夫', 'UKR', '49.843', '24.032', 'Q36036', 'Founded by Daniel; Leo I\'s capital', '达尼尔所建；列奥一世之都')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.chernihiv', '51.494', '31.295', 'Q157053'), ('place.halych', '49.125', '24.729', 'Q146450'),
                            ('place.smolensk', '54.783', '32.045', 'Q2337'), ('place.volodymyr', '50.848', '24.322', 'Q33544')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S219)')

# ------------------------------------------------------------------ 1. add: the Principality of Turov (C034; D5 a)
TU_EN = ('S217 C034 (tested; R1 a, D5 a). The principality of the Turov line of the Izyaslavichi on the Pripyat. Starts in 1157, when Yury Yaroslavich, a great-grandson of '
         'Sviatopolk II, took Turov on Yuri Dolgoruky\'s death and wrested it from Kiev\'s control (Encyclopedia of Ukraine): Iziaslav Davydovich of Kiev besieged him for ten weeks in '
         '1157 with Volhynian, Galician, Smolensk and Polotsk troops and failed, a second siege (1160) failed too, and Rostislav of Kiev made peace with him (1162). After his death '
         '(c. 1168) his sons kept the senior seat at Turov (Ivan, Sviatopolk to 1190, Gleb) and held Pinsk, Dubrovitsa, Kletsk and Gorodets as appanages (recorded). Ends in 1196 at '
         'Gleb Yuryevich\'s death, the last senior prince with dated acts; from c. 1200 the Turov and Pinsk principalities fall under the R1 filter (recorded). '
         + T_A[0] + '1157 (the Kievan Chronicle in the Hypatian and Uvarov codices).')
TU_ZH = ('S217 C034（经检验；R1 a，D5 a）。普里皮亚季河畔伊贾斯拉夫系图罗夫支之公国。以1157年为始：是年斯维亚托波尔克二世之曾孙尤里·雅罗斯拉维奇于尤里·多尔戈鲁基卒后取图罗夫，使之脱离基辅控制（《乌克兰百科全书》）：'
         '1157年基辅之伊贾斯拉夫·达维多维奇率沃伦、加利西亚、斯摩棱斯克与波洛茨克之军围之十周而不克，1160年再围亦不克，1162年基辅之罗斯季斯拉夫与之议和。'
         '其卒（约1168年）后诸子保有图罗夫长位（伊万、至1190年之斯维亚托波尔克、格列布），并以平斯克、杜布罗维察、克列茨克与戈罗杰茨为分封领（另行记录）。'
         '1196年格列布·尤里耶维奇卒而终，彼为有纪年事迹之末位长公；约1200年起图罗夫与平斯克诸公国适用R1筛选（另行记录）。' + T_A[1] + '1157年（伊帕季耶夫与乌瓦罗夫抄本之基辅编年史）。')
TUR = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'BLR;UKR', 'name_en': 'Principality of Turov', 'name_zh': '图罗夫公国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Principality of Turov', 'wikidata': 'Q671362',
                           'founder_en': 'Yury Yaroslavich', 'founder_zh': '尤里·雅罗斯拉维奇'},
                   spans=[SP(1157, 1196, 'ruwiki;enwiki;' + EOU_TUR, TU_EN, TU_ZH, sp='exact', ep='exact')],
                   phases=[P(1157, 1168, 'Yury Yaroslavich', '尤里·雅罗斯拉维奇',
                             'From Yury\'s seizure of Turov (1157): the sieges by Kiev (1157, 1160), his raid towards Putivl, the peace with Rostislav (1162), until his death (c. 1168).',
                             '自尤里取图罗夫（1157年）起：基辅之围（1157、1160年），其向普季夫利之劫掠，与罗斯季斯拉夫之和约（1162年），至其卒（约1168年）止。'),
                           P(1168, 1196, 'The sons of Yury', '尤里诸子',
                             'From the division among Yury\'s sons (c. 1168): the senior seat at Turov (Ivan, Sviatopolk, Gleb) with the Pinsk, Dubrovitsa and Kletsk appanages, until Gleb\'s death (1196).',
                             '自尤里诸子分地（约1168年）起：图罗夫长位（伊万、斯维亚托波尔克、格列布）连同平斯克、杜布罗维察与克列茨克诸分封领，至格列布卒（1196年）止。')],
                   ratings={}, source='ruwiki;enwiki;' + EOU_TUR, reason_en=TAG[0] + 'S217 C034 (D5 a: own wars against Kiev, 1157–1162)')
ADDS = [TUR]

# ------------------------------------------------------------------ 2. legacy polities: fields, spans and re-phasing
# --- Principality of Kiev (P00523)
d.set_polity(KIE, enwiki='Principality of Kiev', wikidata='Q1483430', present_day_codes='UKR', founder_en='Yaropolk II', founder_zh='亚罗波尔克二世', source=W)
KI_EN = ('The inner principality of Kiev, the throne of the grand prince of Kiev and all Rus\', from the death of Mstislav I (1132), when the other principalities became separate '
         'entities (Encyclopedia of Ukraine). Kiev had no line of its own: the Monomakhovichi (the Iziaslavichi of Volhynia, the Rostislavichi of Smolensk, the Yurievichi of Suzdal) '
         'and the Olgovichi of Chernigov took it in turn by agreement or war, and a prince of another line taking the throne is an internal takeover. Andrei Bogolyubsky sacked Kiev (1169) '
         'and installed his brothers; Sviatoslav III and Rurik shared power (1181–1194); Rurik with the Olgovichi and the Cumans sacked it again (1203). Mstislav III fell after the Kalka '
         '(1223). Ends in 1240, when Batu took Kiev from Daniel of Galicia\'s voivode Dmytro (6 December; Encyclopedia of Ukraine). Nominal end: 1471 (Kiev under the princes the khan '
         'named, Galicia-Volhynia, the Olgovichi and the Gediminids, until the Kiev Voivodeship; recorded). '
         + T_A[0] + 'the 1140s (the Kievan Chronicle, contemporary from about 1146).')
KI_ZH = ('基辅内公国，即基辅及全罗斯大公之宝座，自姆斯季斯拉夫一世卒（1132年）起，其余诸公国此时成为各自独立之实体（《乌克兰百科全书》）。基辅无自身世系：莫诺马赫系（沃伦之伊贾斯拉夫系、斯摩棱斯克之罗斯季斯拉夫系、苏兹达尔之尤里系）'
         '与切尔尼戈夫之奥列格系或议定或交战而轮流据之，他系王公登位为内部夺位。安德烈·博戈柳布斯基劫掠基辅（1169年）并立其诸弟；斯维亚托斯拉夫三世与留里克分权（1181—1194年）；留里克联合奥列格系与库曼人再掠之（1203年）。'
         '姆斯季斯拉夫三世死于卡尔卡河之战后（1223年）。1240年拔都自加利西亚的达尼尔之督军德米特罗手中取基辅（12月6日；《乌克兰百科全书》）而终。'
         '名义终止：1471年（基辅先后归可汗所指定之王公、加利西亚—沃伦、奥列格系与格迪米纳斯家，至改设基辅省；另行记录）。' + T_A[1] + '1140年代（基辅编年史，约1146年起为同时代记载）。')
SPN(KIE, 1, W + ';' + EOU_KYI, KI_EN, KI_ZH, start=1132, end=1240, start_precision='exact', end_precision='exact', certainty='certain')
rp(KIE, [P(1132, 1146, 'Yaropolk II and Vsevolod II', '亚罗波尔克二世与弗谢沃洛德二世',
           'From Mstislav I\'s death (1132): Yaropolk II and the quarrels of Monomakh\'s sons, Vsevolod Olgovich\'s seizure of Kiev (1139), until his death (1146).',
           '自姆斯季斯拉夫一世卒（1132年）起：亚罗波尔克二世与莫诺马赫诸子之争，弗谢沃洛德·奥尔戈维奇取基辅（1139年），至其卒（1146年）止。'),
         P(1146, 1169, 'The struggle for Kiev', '基辅争夺战',
           'From the rising against Igor II (1146): Iziaslav II and Yuri Dolgoruky, Iziaslav Davydovich, Rostislav I and Mstislav II, until Andrei Bogolyubsky\'s sack of Kiev (1169).',
           '自反伊戈尔二世之起事（1146年）起：伊贾斯拉夫二世与尤里·多尔戈鲁基，伊贾斯拉夫·达维多维奇，罗斯季斯拉夫一世与姆斯季斯拉夫二世，至安德烈·博戈柳布斯基劫掠基辅（1169年）止。'),
         P(1169, 1203, 'Sviatoslav III and Rurik', '斯维亚托斯拉夫三世与留里克',
           'From the sack of 1169: Andrei\'s princes, the duumvirate of Sviatoslav III and Rurik (1181–1194), the campaigns against the Cumans, until Rurik\'s sack of Kiev (1203).',
           '自1169年之劫掠起：安德烈所立之王公，斯维亚托斯拉夫三世与留里克之双头共治（1181—1194年），讨库曼人诸役，至留里克劫掠基辅（1203年）止。'),
         P(1203, 1240, 'The last princes of Kiev', '基辅末代诸王公',
           'From the sack of 1203: Roman, Rurik and Vsevolod Chermny, Mstislav III and the Kalka (1223), Vladimir IV, Michael and Daniel, until Batu\'s capture of Kiev (1240).',
           '自1203年之劫掠起：罗曼、留里克与切尔姆内伊·弗谢沃洛德，姆斯季斯拉夫三世与卡尔卡河之战（1223年），弗拉基米尔四世、米哈伊尔与达尼尔，至拔都取基辅（1240年）止。')],
   src=W + ';' + EOU_KYI)

# --- Principality of Chernigov (P00463; D4 a)
d.set_polity(CHE, enwiki='Principality of Chernigov', wikidata='Q1322662', present_day_codes='UKR;RUS;BLR', source=W)
CH_EN = ('The principality of the Olgovichi, the descendants of Sviatoslav II, on the Desna and the Seim. Starts with the council of Liubech (1097), which gave Chernigov to Davyd and '
         'Oleg Sviatoslavich and their heirs; the head of the house kept authority over the appanages of Novgorod-Seversky, Kursk, Putivl and the Upper Oka (Encyclopedia of Ukraine; '
         'recorded). The Olgovichi often held Kiev (Vsevolod II, Igor II, Sviatoslav III, Vsevolod Chermny, Michael). The Mongols sacked Chernigov in October 1239; Michael was killed '
         'at Batu\'s camp (20 September 1246), and his successors as grand princes of Chernigov ruled from Bryansk under the Horde: Roman (1246/1263 – after 1288) fought Lithuania '
         '(1263) and Smolensk (1285). Ends c. 1300 (D4 a): after Roman\'s son Oleg became a monk the Smolensk Rostislavichi took Bryansk (Vasily Alexandrovich, by 1309), and the later '
         'grand princes of Chernigov are names in the Lyubech synodik without dates or acts (Chernihiv itself "fell under the control of the Briansk principality", Encyclopedia of '
         'Ukraine). Nominal end: 1401 (the death of Roman Mikhailovich the Younger, Lithuania\'s prince of Chernigov and Bryansk). '
         + T_A[0] + 'the late 11th century (the contemporary entries of the Primary Chronicle; Oleg\'s seal of 1094).')
CH_ZH = ('奥列格系即斯维亚托斯拉夫二世后裔之公国，据杰斯纳河与塞姆河。以柳别奇会议（1097年）为始：会议以切尔尼戈夫授达维德与奥列格·斯维亚托斯拉维奇及其后嗣；家族之长对北诺夫哥罗德、库尔斯克、普季夫利与上奥卡诸分封领保有权威（《乌克兰百科全书》；另行记录）。'
         '奥列格系屡据基辅（弗谢沃洛德二世、伊戈尔二世、斯维亚托斯拉夫三世、切尔姆内伊·弗谢沃洛德、米哈伊尔）。1239年10月蒙古人劫掠切尔尼戈夫；米哈伊尔于拔都营中被杀（1246年9月20日），其后继之切尔尼戈夫大公于金帐汗国治下以布良斯克为驻地：'
         '罗曼（1246/1263年—1288年后）与立陶宛（1263年）及斯摩棱斯克（1285年）交战。约1300年终（D4 a）：罗曼之子奥列格出家后，斯摩棱斯克之罗斯季斯拉夫系取布良斯克（瓦西里·亚历山德罗维奇，不迟于1309年），'
         '其后之切尔尼戈夫大公仅见于柳别奇追思录，无纪年亦无事迹（切尔尼戈夫城本身“归布良斯克公国控制”，《乌克兰百科全书》）。名义终止：1401年（立陶宛所立切尔尼戈夫与布良斯克王公小罗曼·米哈伊洛维奇卒）。'
         + T_A[1] + '11世纪末（《往年纪事》之同时代条目；奥列格1094年之印章）。')
SPN(CHE, 1, WR + ';' + EOU_CHE, CH_EN, CH_ZH, start=1097, end=1300, start_precision='exact', end_precision='circa', certainty='probable')
rp(CHE, [P(1097, 1139, 'Davyd and Vsevolod Olgovich', '达维德与弗谢沃洛德·奥尔戈维奇',
           'From the council of Liubech (1097): Davyd Sviatoslavich, Vsevolod Olgovich\'s expulsion of his uncle Yaroslav (1127), until Vsevolod took Kiev (1139).',
           '自柳别奇会议（1097年）起：达维德·斯维亚托斯拉维奇，弗谢沃洛德·奥尔戈维奇逐其叔雅罗斯拉夫（1127年），至弗谢沃洛德取基辅（1139年）止。'),
         P(1139, 1164, 'The Davydovichi and Sviatoslav Olgovich', '达维多维奇诸王公与斯维亚托斯拉夫·奥尔戈维奇',
           'From Vladimir Davydovich\'s accession (1139): the war for Kiev, Iziaslav Davydovich, Sviatoslav Olgovich, until his death (1164).',
           '自弗拉基米尔·达维多维奇即位（1139年）起：基辅之争，伊贾斯拉夫·达维多维奇，斯维亚托斯拉夫·奥尔戈维奇，至其卒（1164年）止。'),
         P(1164, 1198, 'Sviatoslav III and Yaroslav', '斯维亚托斯拉夫三世与雅罗斯拉夫',
           'From Sviatoslav Vsevolodovich\'s accession (1164): his reign in Kiev, his brother Yaroslav in Chernigov, Igor\'s campaign against the Cumans (1185), until Yaroslav\'s death (1198).',
           '自斯维亚托斯拉夫·弗谢沃洛多维奇即位（1164年）起：其治基辅，其弟雅罗斯拉夫据切尔尼戈夫，伊戈尔讨库曼人之役（1185年），至雅罗斯拉夫卒（1198年）止。'),
         P(1198, 1239, 'Igor\'s line and Michael', '伊戈尔一系与米哈伊尔',
           'From Igor\'s accession (1198): Vsevolod Chermny\'s wars for Kiev, the Kalka (1223), Michael\'s wars for Novgorod, Halych and Kiev, until the Mongols sacked Chernigov (1239).',
           '自伊戈尔即位（1198年）起：切尔姆内伊·弗谢沃洛德争基辅之战，卡尔卡河之战（1223年），米哈伊尔争诺夫哥罗德、哈利奇与基辅之战，至蒙古人劫掠切尔尼戈夫（1239年）止。'),
         P(1239, 1300, 'Bryansk under the Horde', '金帐汗国治下之布良斯克',
           'From the sack of Chernigov (1239): Michael\'s death at the Horde (1246), Roman of Bryansk\'s wars with Lithuania and Smolensk, until the Smolensk princes took Bryansk (c. 1300).',
           '自切尔尼戈夫被劫（1239年）起：米哈伊尔死于汗廷（1246年），布良斯克之罗曼与立陶宛及斯摩棱斯克之战，至斯摩棱斯克诸王公取布良斯克（约1300年）止。')],
   src=WR + ';' + EOU_CHE)

# --- Principality of Smolensk (P00482)
d.set_polity(SMO, enwiki='Principality of Smolensk', wikidata='Q1483495', present_day_codes='RUS;BLR', founder_en='Rostislav Mstislavich', founder_zh='罗斯季斯拉夫·姆斯季斯拉维奇', source=W)
SM_EN = ('The principality of the Rostislavichi on the upper Dnieper. Starts in 1125, when Mstislav I gave Smolensk to his son Rostislav, whose line held it to the end (ruwiki dates '
         'his accession 1127). Rostislav founded the bishopric (1136) and reigned in Kiev; his sons and grandsons often held Kiev and Novgorod (Roman, David, Mstislav Romanovich, '
         'Vladimir Rurikovich). Mstislav Davydovich made the trade treaty with Riga and Gotland (1229); the princes of Smolensk held Polotsk in 1222–1232 and Sviatoslav Mstislavich '
         'took Smolensk from Polotsk (1232). Smolensk escaped the Mongol conquest; Gleb Rostislavich submitted to the Horde (1274), and Fyodor the Black held Smolensk with Yaroslavl '
         '(c. 1280–1297). In the 14th century it stood between Moscow and Lithuania; Sviatoslav Ivanovich fell on the Vikhra (1386), and Lithuania confirmed his sons Yury and Gleb '
         '(investiture within the house). Ends in 1395, when Vytautas seized Smolensk and arrested its princes. ' + T_A[0] + 'the 1130s (Rostislav\'s charter of the bishopric, 1136, '
         'and the contemporary entries of the Kievan Chronicle).')
SM_ZH = ('第聂伯河上游罗斯季斯拉夫系之公国。以1125年为始：是年姆斯季斯拉夫一世以斯摩棱斯克授其子罗斯季斯拉夫，其一系世守至终（俄文维基作1127年即位）。罗斯季斯拉夫设主教区（1136年）并治基辅；其子孙屡据基辅与诺夫哥罗德（罗曼、达维德、姆斯季斯拉夫·罗曼诺维奇、弗拉基米尔·留里科维奇）。'
         '姆斯季斯拉夫·达维多维奇与里加及哥得兰订立商约（1229年）；斯摩棱斯克诸王公1222—1232年据波洛茨克，斯维亚托斯拉夫·姆斯季斯拉维奇自波洛茨克取斯摩棱斯克（1232年）。斯摩棱斯克免于蒙古征服；'
         '格列布·罗斯季斯拉维奇臣服金帐汗国（1274年），黑费奥多尔兼领斯摩棱斯克与雅罗斯拉夫尔（约1280—1297年）。14世纪处莫斯科与立陶宛之间；斯维亚托斯拉夫·伊万诺维奇战死于维赫拉河（1386年），立陶宛确认其子尤里与格列布（王室内之授封）。'
         '1395年维陶塔斯夺取斯摩棱斯克、拘其诸王公而终。' + T_A[1] + '1130年代（罗斯季斯拉夫1136年之主教区特许状及基辅编年史之同时代条目）。')
SPN(SMO, 1, RW, SM_EN, SM_ZH, start=1125, end=1395, start_precision='circa', end_precision='exact', certainty='probable')
SM2_EN = ('After a gap (1395–1401: Vytautas of Lithuania seized Smolensk and governed it through Roman Mikhailovich of Bryansk and his lieutenants), Yury Svyatoslavich, son of the '
          'last independent prince, retook the city with Ryazan\'s help (1401) (§3.3: same house, 6 years). Ends in 1404, when the boyars opened the gates to Vytautas and Smolensk was annexed to Lithuania.')
SM2_ZH = ('经中断（1395—1401年：立陶宛维陶塔斯夺取斯摩棱斯克，经布良斯克之罗曼·米哈伊洛维奇及其诸总督治理）后，末代独立王公之子尤里·斯维亚托斯拉维奇在梁赞援助下收复该城（1401年）（§3.3：同一王室，6年）。'
          '1404年贵族开城迎维陶塔斯，斯摩棱斯克并入立陶宛而终。')
SPN(SMO, 2, RW, SM2_EN, SM2_ZH, tag=False, start_precision='exact', end_precision='exact', certainty='probable')
rp(SMO, [P(1125, 1180, 'Rostislav and his sons', '罗斯季斯拉夫及其诸子',
           'From Rostislav\'s accession (1125): the bishopric (1136), Rostislav in Kiev, Roman and his brothers, until Roman\'s death (1180).',
           '自罗斯季斯拉夫即位（1125年）起：主教区（1136年），罗斯季斯拉夫治基辅，罗曼及其诸弟，至罗曼卒（1180年）止。'),
         P(1180, 1239, 'David and Mstislav Romanovich', '达维德与姆斯季斯拉夫·罗曼诺维奇',
           'From David\'s accession (1180): Mstislav Romanovich in Kiev, the Kalka (1223), the treaty with Riga and Gotland (1229), Polotsk, until the Lithuanian attack of 1239.',
           '自达维德即位（1180年）起：姆斯季斯拉夫·罗曼诺维奇治基辅，卡尔卡河之战（1223年），与里加及哥得兰之条约（1229年），波洛茨克，至1239年立陶宛之攻止。'),
         P(1239, 1313, 'Under the Horde', '金帐汗国治下',
           'From Yaroslav of Vladimir\'s restoration of Vsevolod (1239): Gleb\'s submission to the Horde (1274), Fyodor the Black, Alexander Glebovich, until his death (1313).',
           '自弗拉基米尔之雅罗斯拉夫复立弗谢沃洛德（1239年）起：格列布臣服金帐汗国（1274年），黑费奥多尔，亚历山大·格列博维奇，至其卒（1313年）止。'),
         P(1313, 1395, 'Between Moscow and Lithuania', '处莫斯科与立陶宛之间',
           'From Ivan Alexandrovich\'s accession (1313): the alliance with Lithuania, the Vikhra (1386), Yury and Gleb under Lithuanian suzerainty, until Vytautas seized Smolensk (1395).',
           '自伊万·亚历山德罗维奇即位（1313年）起：与立陶宛结盟，维赫拉河之战（1386年），立陶宛宗主权下之尤里与格列布，至维陶塔斯夺取斯摩棱斯克（1395年）止。'),
         P(1401, 1404, 'Yury restored', '尤里复位',
           'The restored principality of Yury Svyatoslavich (1401–1404), until the annexation by Lithuania.',
           '尤里·斯维亚托斯拉维奇之复国（1401—1404年），至并入立陶宛止。')], src=RW)

# --- Principality of Volhynia (P00437)
d.set_polity(VOL, enwiki='Principality of Volhynia', wikidata='Q680472', present_day_codes='UKR;POL;BLR', source=W)
VO_EN = ('The principality of Volodymyr in Volhynia under the line of Iziaslav II Mstislavich, who "started ruling it as his own possession" (enwiki). Starts in 1154 at Iziaslav\'s death, '
         'when the Lutsk appanage separated and his son Mstislav defended the land against Kiev, recovering Volodymyr from his uncle Vladimir Mstislavich (1157). Mstislav reigned in Kiev '
         '(1167–1169); his sons shared Volhynia under Roman at Volodymyr (Belz, Chervén, Berestye; recorded). Roman held Halych briefly in 1188, when his brother Vsevolod took Volodymyr. '
         'Ends in 1199, when Roman took Halych and united Galicia and Volhynia (Encyclopedia of Ukraine). Nominal start: 987 (Vsevolod, son of Vladimir I; princes assigned by Kiev until 1154). '
         + T_A[0] + 'the 1150s (the contemporary entries of the Kievan Chronicle).')
VO_ZH = ('伊贾斯拉夫二世·姆斯季斯拉维奇一系治下之沃伦弗拉基米尔公国，伊贾斯拉夫“开始以之为自身领地而统治”（英文维基）。以1154年伊贾斯拉夫卒为始：是时卢茨克分封领分出，其子姆斯季斯拉夫保其地抗基辅，并自其叔弗拉基米尔·姆斯季斯拉维奇手中收复弗拉基米尔（1157年）。'
         '姆斯季斯拉夫治基辅（1167—1169年）；其诸子于弗拉基米尔之罗曼之下分领沃伦（贝尔兹、切尔文、别列斯捷；另行记录）。罗曼于1188年短暂据哈利奇，其弟弗谢沃洛德乘机取弗拉基米尔。'
         '1199年罗曼取哈利奇、合并加利西亚与沃伦而终（《乌克兰百科全书》）。名义起始：987年（弗拉基米尔一世之子弗谢沃洛德；1154年前诸王公由基辅分封）。' + T_A[1] + '1150年代（基辅编年史之同时代条目）。')
SPN(VOL, 1, WR + ';' + EOU_GV, VO_EN, VO_ZH, start=1154, end=1199, start_precision='exact', end_precision='exact', certainty='probable')
rp(VOL, [P(1154, 1170, 'Mstislav Izyaslavich', '姆斯季斯拉夫·伊贾斯拉维奇',
           'From Iziaslav II\'s death (1154): Vladimir Mstislavich, Mstislav\'s recovery of Volodymyr (1157), his reign in Kiev and Andrei\'s sack (1169), until his death (1170).',
           '自伊贾斯拉夫二世卒（1154年）起：弗拉基米尔·姆斯季斯拉维奇，姆斯季斯拉夫收复弗拉基米尔（1157年），其治基辅与安德烈之劫掠（1169年），至其卒（1170年）止。'),
         P(1170, 1199, 'Roman before Galicia', '取加利西亚以前之罗曼',
           'From Roman\'s accession (1170): his brothers\' appanages, his months in Halych (1188), the wars with Poland\'s neighbours, until he took Halych (1199).',
           '自罗曼即位（1170年）起：其诸弟之分封领，其据哈利奇数月（1188年），与诸邻之战，至其取哈利奇（1199年）止。')], src=WR + ';' + EOU_GV)

# --- Principality of Galicia (P00514; D1 a)
d.set_polity(GAL, enwiki='Principality of Galicia', wikidata='Q3403551', present_day_codes='UKR;POL', founder_en='Rurik, Volodar and Vasilko Rostislavich',
             founder_zh='留里克、沃洛达尔与瓦西尔科·罗斯季斯拉维奇', source=W)
GA_EN = ('The principality of the Rostislavichi, the sons of Rostislav of Tmutarakan, in the Cherven towns and the upper Dniester (D1 a). Starts c. 1084, when the brothers Rurik, Volodar '
         'and Vasilko settled at Peremyshl, Zvenigorod and Terebovl (Encyclopedia of Ukraine: they "ruled Halych principality from ca 1084" and are its cofounders), with the senior seat '
         'at Peremyshl. The council of Liubech (1097) confirmed their lands; they defeated Sviatopolk II of Kiev at the Rozhne field and the Hungarians near Peremyshl (1099). Volodar\'s son '
         'Vladimirko took Zvenigorod (1124) and Peremyshl (1129), and made Halych the capital of the united land (1141; Encyclopedia of Ukraine). Yaroslav Osmomysl (1153–1187) extended it '
         'to the lower Danube. After his death the boyars expelled Oleg; in 1188 Roman of Volhynia and then Béla III\'s son Andrew held Halych for less than a year, until Vladimir II '
         'returned with German and Polish help (1189). Ends in 1199 with Vladimir\'s death, the last of the house: the boyars invited Roman, who united Galicia and Volhynia. '
         + T_A[0] + 'c. 1100 (the contemporary entries of the Primary Chronicle: the blinding of Vasilko, 1097, told by the eyewitness Vasily).')
GA_ZH = ('罗斯季斯拉夫系即特穆塔拉坎之罗斯季斯拉夫诸子之公国，据切尔文诸城与德涅斯特河上游（D1 a）。以约1084年为始：是时留里克、沃洛达尔与瓦西尔科兄弟分驻佩列梅什利、兹韦尼哥罗德与捷列博夫利（《乌克兰百科全书》：彼等“约1084年起统治哈利奇公国”，为其共同创建者），'
         '长位在佩列梅什利。柳别奇会议（1097年）确认其领地；1099年于罗日内原野击败基辅之斯维亚托波尔克二世，并于佩列梅什利附近击败匈牙利人。沃洛达尔之子弗拉基米尔科取兹韦尼哥罗德（1124年）与佩列梅什利（1129年），'
         '以哈利奇为统一之地之都（1141年；《乌克兰百科全书》）。雅罗斯拉夫·奥斯莫梅斯尔（1153—1187年）拓地至多瑙河下游。其卒后贵族逐奥列格；1188年沃伦之罗曼与贝拉三世之子安德烈相继据哈利奇不足一年，'
         '至弗拉基米尔二世借德意志与波兰之助复位（1189年）。1199年王室末裔弗拉基米尔卒而终：贵族迎罗曼，罗曼合并加利西亚与沃伦。' + T_A[1] + '约1100年（《往年纪事》之同时代条目：1097年瓦西尔科被刺瞎，由目击者瓦西里所述）。')
SPN(GAL, 1, WR + ';' + EOU_GAL + ';' + EOU_HAL, GA_EN, GA_ZH, start=1084, end=1199, start_precision='circa', end_precision='exact', certainty='probable')
rp(GAL, [P(1084, 1141, 'The Rostislavichi at Peremyshl and Terebovl', '佩列梅什利与捷列博夫利之罗斯季斯拉夫系',
           'From the brothers\' settlement (c. 1084): Liubech (1097), the blinding of Vasilko and the victories of 1099, Vladimirko\'s union of the appanages, until the move to Halych (1141).',
           '自诸兄弟定居（约1084年）起：柳别奇会议（1097年），瓦西尔科被刺瞎与1099年之胜，弗拉基米尔科合并诸分封领，至迁都哈利奇（1141年）止。'),
         P(1141, 1187, 'Vladimirko and Yaroslav Osmomysl', '弗拉基米尔科与雅罗斯拉夫·奥斯莫梅斯尔',
           'From the move to Halych (1141): Ivan Berladnik\'s rising (1144), the wars with Kiev, Yaroslav Osmomysl and the Danube lands, until his death (1187).',
           '自迁都哈利奇（1141年）起：伊万·别尔拉德尼克之起事（1144年），与基辅之战，雅罗斯拉夫·奥斯莫梅斯尔与多瑙河诸地，至其卒（1187年）止。'),
         P(1187, 1199, 'Oleg and Vladimir II', '奥列格与弗拉基米尔二世',
           'From Yaroslav\'s death (1187): Oleg\'s expulsion, Roman and the Hungarian prince Andrew in Halych (1188–1189), Vladimir II restored, until his death (1199).',
           '自雅罗斯拉夫卒（1187年）起：奥列格被逐，罗曼与匈牙利王子安德烈据哈利奇（1188—1189年），弗拉基米尔二世复位，至其卒（1199年）止。')],
   src=WR + ';' + EOU_GAL)

# --- Kingdom of Galicia-Volhynia (P00553; D2 a, D3 a)
d.set_polity(GVO, enwiki='Kingdom of Galicia–Volhynia', wikidata='Q239502', present_day_codes='UKR;POL;BLR', source=W)
GV_EN = ('The realm of Roman Mstislavich and his house, the Romanovichi, from his union of Volhynia and Galicia (1199; Encyclopedia of Ukraine). After Roman fell at Zawichost (1205) '
         'his sons were driven out: Halych passed to the Igorevichi of Chernigov, the boyar Volodyslav (1213–1214), the Hungarian princes Coloman (1214–1219) and Andrew (1227–1233), '
         'Mstislav the Bold and Michael of Chernigov, while Volodymyr stayed with princes of the Volhynian house, Alexander of Belz (1207–1215) and Daniel from 1215 (D2 a: no gap). Daniel '
         'took Halych in 1238 ("the rebellions and wars lasted until 1238", Encyclopedia of Ukraine), submitted to Batu (1245–1246) and was crowned king of Rus\' (1253; v1.19: title only). '
         'His son Leo I ruled Galicia with his uncle Vasylko and then Vladimir Vasilkovich holding Volodymyr within the realm; Yuri I reunited it as king (1301). After the deaths of '
         'Andrew and Leo II (c. 1323) the boyars ruled until Bolesław-Yury II of Masovia, their sisters\' son, was invited (§3.2). After his poisoning (1340) the boyars chose Lubart, '
         'Andrew\'s son-in-law, and the boyar Dmytro Detko governed Halych. Ends in 1349 (D3 a), when Casimir III of Poland took Halych and Lviv; Volhynia passed to Lubart as a '
         'Lithuanian appanage. ' + T_A[0] + 'the 1240s (the Galician–Volhynian Chronicle, contemporary from about 1240; Daniel\'s letters with Innocent IV, 1246–1253).')
GV_ZH = ('罗曼·姆斯季斯拉维奇及其家族罗曼诺维奇系之国，自其合并沃伦与加利西亚（1199年；《乌克兰百科全书》）起。罗曼战死于扎维霍斯特（1205年）后其诸子被逐：哈利奇先后归切尔尼戈夫之伊戈列维奇系、贵族沃洛季斯拉夫（1213—1214年）、'
         '匈牙利王子科洛曼（1214—1219年）与安德烈（1227—1233年）、勇者姆斯季斯拉夫与切尔尼戈夫之米哈伊尔，而弗拉基米尔仍在沃伦王室诸王公手中，即贝尔兹之亚历山大（1207—1215年）与1215年起之达尼尔（D2 a：无中断）。'
         '达尼尔于1238年取哈利奇（“叛乱与战争延续至1238年”，《乌克兰百科全书》），臣服拔都（1245—1246年），加冕为罗斯国王（1253年；v1.19：仅改称号）。其子列奥一世治加利西亚，其叔瓦西尔科及其后之弗拉基米尔·瓦西尔科维奇于国内据弗拉基米尔；'
         '尤里一世重新统一，称王（1301年）。安德烈与列奥二世卒（约1323年）后由贵族治理，至迎立其姊妹之子马佐夫舍之博莱斯瓦夫—尤里二世（§3.2）。其被毒杀（1340年）后贵族推立安德烈之婿柳巴尔塔斯，贵族德米特罗·杰季科治哈利奇。'
         '1349年波兰卡齐米日三世取哈利奇与利沃夫而终（D3 a）；沃伦归柳巴尔塔斯为立陶宛分封领。' + T_A[1] + '1240年代（加利西亚—沃伦编年史，约1240年起为同时代记载；达尼尔与英诺森四世之书信，1246—1253年）。')
SPN(GVO, 1, WR + ';' + EOU_GV, GV_EN, GV_ZH, start=1199, end=1349, start_precision='exact', end_precision='exact', certainty='probable')
rp(GVO, [P(1199, 1205, 'Roman the Great', '大罗曼',
           'Roman\'s union of Galicia and Volhynia (1199), his campaigns against the Cumans and his hold on Kiev, until he fell at Zawichost (1205); the boundary is the end of his union (Ph2).',
           '罗曼合并加利西亚与沃伦（1199年），其讨库曼人诸役与控制基辅，至其战死于扎维霍斯特（1205年）止；分界为其联合之终（Ph2）。'),
         P(1205, 1238, 'The wars for Halych', '哈利奇争夺战',
           'From Roman\'s death (1205): his sons\' exile, the Igorevichi, Hungarian and Polish rule in Halych, Daniel in Volodymyr from 1215, the Kalka (1223), until Daniel took Halych (1238).',
           '自罗曼卒（1205年）起：其诸子流亡，伊戈列维奇系，匈牙利与波兰统治哈利奇，1215年起达尼尔据弗拉基米尔，卡尔卡河之战（1223年），至达尼尔取哈利奇（1238年）止。'),
         P(1238, 1264, 'Daniel', '达尼尔',
           'From the capture of Halych (1238): Kiev and the Mongol invasion (1240–1241), Yaroslav (1245), the submission to Batu, the coronation (1253), Burundai (1259), until Daniel\'s death (1264).',
           '自取哈利奇（1238年）起：基辅与蒙古入侵（1240—1241年），雅罗斯拉夫之战（1245年），臣服拔都，加冕（1253年），布伦代（1259年），至达尼尔卒（1264年）止。'),
         P(1264, 1308, 'Leo I and Yuri I', '列奥一世与尤里一世',
           'From Daniel\'s death (1264): Leo, Shvarn and Vasylko, Lviv the capital, Vladimir Vasilkovich in Volodymyr, the Horde\'s campaigns, Yuri I king (1301), until his death (1308).',
           '自达尼尔卒（1264年）起：列奥、什瓦尔恩与瓦西尔科，以利沃夫为都，弗拉基米尔·瓦西尔科维奇据弗拉基米尔，金帐汗国之出征，尤里一世称王（1301年），至其卒（1308年）止。'),
         P(1308, 1349, 'The last Romanovichi and Bolesław-Yury II', '末代罗曼诺维奇与博莱斯瓦夫—尤里二世',
           'From Yuri I\'s death (1308): Andrew and Leo II, the interregnum (1323–1325), Bolesław-Yury II, Lubart and Detko after 1340, until Casimir III took Halych (1349).',
           '自尤里一世卒（1308年）起：安德烈与列奥二世，空位（1323—1325年），博莱斯瓦夫—尤里二世，1340年后之柳巴尔塔斯与杰季科，至卡齐米日三世取哈利奇（1349年）止。')],
   src=WR + ';' + EOU_GV)

# ------------------------------------------------------------------ 2b. names
NAMES = [(KIE, 'alternative', 'Principality of Kyiv', '基辅公国', '', '', 'The Ukrainian form of the name (Encyclopedia of Ukraine)', '名称之乌克兰语形式（《乌克兰百科全书》）'),
         (CHE, 'alternative', 'Principality of Chernihiv', '切尔尼希夫公国', '', '', 'The Ukrainian form of the name (Encyclopedia of Ukraine)', '名称之乌克兰语形式（《乌克兰百科全书》）'),
         (SMO, 'alternative', 'Grand Principality of Smolensk', '斯摩棱斯克大公国', '1240', '1395', 'From the 13th century its princes were styled grand princes (ruwiki)', '13世纪起其王公称大公（俄文维基）'),
         (VOL, 'alternative', 'Lodomeria', '洛多梅里亚', '', '', 'The Latin name after Volodymyr (enwiki)', '依弗拉基米尔而得之拉丁名称（英文维基）'),
         (TUR, 'alternative', 'Principality of Turov and Pinsk', '图罗夫—平斯克公国', '', '', 'The usual name for the principality with its Pinsk appanage (enwiki; ruwiki)', '连同平斯克分封领之通称（英文维基；俄文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W if pid != SMO else R_, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.prince_wanggong', role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, rid=None, title='title.prince_wanggong', role='monarch', y2=None, lst=('enwiki', '英文维基'), alt_en='', alt_zh=''):
    return R(pid, rid, en, zh, y, y if y2 is None else y2, title, role, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, lst=lst, alt_en=alt_en, alt_zh=alt_zh)
def DEL(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src); DROP.add(rid)
EX = dict(sp='exact', ep='exact')
PW, GP, KG = 'title.prince_wanggong', 'title.grand_prince', 'title.king'

# --- Kiev (enwiki "Grand Prince of Kiev", table checked 2026-11-18)
LK = ('enwiki "Grand Prince of Kiev" (table)', '英文维基“基辅大公”（表）')
for rid, en, zh, s, e, kw, xe, xz in [
        ('R008701', 'Yaropolk II', '亚罗波尔克二世', 1132, 1139, EX, 'brother of Mstislav I', '姆斯季斯拉夫一世之弟'),
        ('R008702', 'Viacheslav I', '维亚切斯拉夫一世', 1139, 1139, EX, 'first time, expelled by Vsevolod Olgovich', '第一次，为弗谢沃洛德·奥尔戈维奇所逐'),
        ('R008703', 'Vsevolod II', '弗谢沃洛德二世', 1139, 1146, EX, 'Vsevolod Olgovich, prince of Chernigov', '弗谢沃洛德·奥尔戈维奇，切尔尼戈夫王公'),
        ('R008704', 'Igor II', '伊戈尔二世', 1146, 1146, EX, 'deposed by the Kievan rising; killed 1147', '为基辅起事所废；1147年被杀'),
        ('R008705', 'Iziaslav II', '伊贾斯拉夫二世', 1146, 1149, EX, 'first time; son of Mstislav I', '第一次；姆斯季斯拉夫一世之子'),
        ('R008706', 'Yuri I Dolgorukiy', '尤里一世·多尔戈鲁基', 1149, 1151, EX, 'first time', '第一次'),
        ('R008707', 'Viacheslav I', '维亚切斯拉夫一世', 1151, 1154, EX, 'second time, jointly with his nephew Iziaslav II', '第二次，与其侄伊贾斯拉夫二世共治'),
        ('R008708', 'Iziaslav II', '伊贾斯拉夫二世', 1151, 1154, EX, 'second time, jointly with his uncle Viacheslav I', '第二次，与其叔维亚切斯拉夫一世共治'),
        ('R008709', 'Rostislav I', '罗斯季斯拉夫一世', 1154, 1154, EX, 'first time; prince of Smolensk', '第一次；斯摩棱斯克王公'),
        ('R008710', 'Iziaslav III', '伊贾斯拉夫三世', 1154, 1155, EX, 'Iziaslav Davydovich of Chernigov, first time', '切尔尼戈夫之伊贾斯拉夫·达维多维奇，第一次'),
        ('R008711', 'Yuri I Dolgorukiy', '尤里一世·多尔戈鲁基', 1155, 1157, EX, 'second time; died in Kiev (15 May 1157)', '第二次；卒于基辅（1157年5月15日）'),
        ('R008712', 'Iziaslav III', '伊贾斯拉夫三世', 1157, 1158, EX, 'second time', '第二次'),
        ('R008713', 'Rostislav I', '罗斯季斯拉夫一世', 1158, 1167, EX, 'second time', '第二次'),
        ('R008714', 'Mstislav II', '姆斯季斯拉夫二世', 1167, 1169, EX, 'Mstislav Izyaslavich of Volhynia, first time; driven out by Andrei Bogolyubsky\'s army', '沃伦之姆斯季斯拉夫·伊贾斯拉维奇，第一次；为安德烈·博戈柳布斯基之军所逐'),
        ('R008715', 'Gleb', '格列布', 1169, 1169, EX, 'Gleb Yurievich, installed by his brother Andrei Bogolyubsky; first time', '格列布·尤里耶维奇，其兄安德烈·博戈柳布斯基所立；第一次'),
        ('R008716', 'Mstislav II', '姆斯季斯拉夫二世', 1170, 1170, EX, 'second time', '第二次'),
        ('R008717', 'Gleb', '格列布', 1170, 1171, EX, 'second time', '第二次'),
        ('R008718', 'Vladimir III Mstislavich', '弗拉基米尔三世·姆斯季斯拉维奇', 1171, 1171, EX, '5 February – 10 May 1171', '1171年2月5日—5月10日'),
        ('R008719', 'Michael I', '米哈伊尔一世', 1171, 1171, EX, 'Mikhalko Yurievich, half-brother of Gleb', '米哈尔科·尤里耶维奇，格列布之异母弟'),
        ('R008720', 'Roman I', '罗曼一世', 1171, 1173, EX, 'Roman Rostislavich of Smolensk, first time', '斯摩棱斯克之罗曼·罗斯季斯拉维奇，第一次'),
        ('R008721', 'Vsevolod III', '弗谢沃洛德三世', 1173, 1173, EX, 'Vsevolod the Big Nest, briefly', '大窝弗谢沃洛德，短暂在位'),
        ('R008722', 'Rurik Rostislavich', '留里克·罗斯季斯拉维奇', 1173, 1173, EX, 'first time', '第一次'),
        ('R008723', 'Sviatoslav III', '斯维亚托斯拉夫三世', 1174, 1174, EX, 'Sviatoslav Vsevolodovich of Chernigov, first time', '切尔尼戈夫之斯维亚托斯拉夫·弗谢沃洛多维奇，第一次'),
        ('R008724', 'Yaroslav II', '雅罗斯拉夫二世', 1174, 1175, EX, 'Yaroslav Iziaslavich, first time', '雅罗斯拉夫·伊贾斯拉维奇，第一次'),
        ('R008725', 'Roman I', '罗曼一世', 1175, 1177, EX, 'second time', '第二次'),
        ('R008726', 'Sviatoslav III', '斯维亚托斯拉夫三世', 1177, 1180, EX, 'second time', '第二次'),
        ('R008727', 'Yaroslav II', '雅罗斯拉夫二世', 1180, 1180, EX, 'second time', '第二次'),
        ('R008728', 'Rurik Rostislavich', '留里克·罗斯季斯拉维奇', 1180, 1182, EX, 'second time', '第二次'),
        ('R008729', 'Sviatoslav III', '斯维亚托斯拉夫三世', 1182, 1194, EX, 'third time; shared power with Rurik, who held the Kievan land (duumvirate)', '第三次；与据基辅土地之留里克分权（双头共治）'),
        ('R008730', 'Rurik Rostislavich', '留里克·罗斯季斯拉维奇', 1194, 1202, EX, 'third time', '第三次'),
        ('R008731', 'Igor III', '伊戈尔三世', 1202, 1202, EX, 'Ingvar Yaroslavich of Lutsk, first time', '卢茨克之英格瓦尔·雅罗斯拉维奇，第一次'),
        ('R008732', 'Rurik Rostislavich', '留里克·罗斯季斯拉维奇', 1203, 1206, EX, 'fourth time, after sacking Kiev with the Olgovichi and the Cumans; jointly with Roman and Rostislav II', '第四次，联合奥列格系与库曼人劫掠基辅后；与罗曼及罗斯季斯拉夫二世共治'),
        ('R008733', 'Vsevolod IV', '弗谢沃洛德四世', 1206, 1207, EX, 'Vsevolod Chermny of Chernigov, first time', '切尔尼戈夫之切尔姆内伊·弗谢沃洛德，第一次'),
        ('R008734', 'Rurik Rostislavich', '留里克·罗斯季斯拉维奇', 1207, 1210, EX, 'fifth time', '第五次'),
        ('R008735', 'Vsevolod IV', '弗谢沃洛德四世', 1210, 1212, EX, 'second time', '第二次'),
        ('R008736', 'Igor III', '伊戈尔三世', 1212, 1214, EX, 'second time', '第二次'),
        ('R008737', 'Mstislav III', '姆斯季斯拉夫三世', 1214, 1223, EX, 'Mstislav Romanovich of Smolensk; killed after the Kalka', '斯摩棱斯克之姆斯季斯拉夫·罗曼诺维奇；卡尔卡河之战后被杀'),
        ('R008738', 'Vladimir IV', '弗拉基米尔四世', 1223, 1235, EX, 'Vladimir Rurikovich', '弗拉基米尔·留里科维奇'),
        ('R008739', 'Iziaslav IV', '伊贾斯拉夫四世', 1235, 1236, EX, 'son of Vladimir Igorevich or of Mstislav (disputed)', '弗拉基米尔·伊戈列维奇或姆斯季斯拉夫之子（有争议）'),
        ('R008740', 'Yaroslav III', '雅罗斯拉夫三世', 1236, 1238, EX, 'Yaroslav Vsevolodovich of Vladimir', '弗拉基米尔之雅罗斯拉夫·弗谢沃洛多维奇'),
        ('R008741', 'Michael II', '米哈伊尔二世', 1238, 1239, EX, 'Michael Vsevolodovich of Chernigov, first time', '切尔尼戈夫之米哈伊尔·弗谢沃洛多维奇，第一次'),
        ('R008742', 'Daniel of Galicia', '加利西亚的达尼尔', 1239, 1240, EX, 'ruled through his voivode Dmytro, who defended Kiev against Batu (1240)', '经其督军德米特罗治理，德米特罗抵御拔都（1240年）')]:
    R(KIE, rid, en, zh, s, e, GP, **kw, lst=LK, x_en=xe, x_zh=xz, src=W + (';' + EOU_KYI if rid == 'R008742' else ''))
R(KIE, None, 'Roman II', '罗曼二世', 1203, 1205, GP, **EX, lst=LK, alt_en='Roman the Great', alt_zh='大罗曼', x_en='jointly with Rurik (1203–1205); prince of Galicia-Volhynia', x_zh='与留里克共治（1203—1205年）；加利西亚—沃伦王公')
R(KIE, None, 'Rostislav II', '罗斯季斯拉夫二世', 1204, 1206, GP, **EX, lst=LK, x_en='Rostislav Rurikovich, jointly with his father (1204–1206)', x_zh='罗斯季斯拉夫·留里科维奇，与其父共治（1204—1206年）')

# --- Chernigov (ruwiki "Список правителей Черниговского княжества"; enwiki "Prince of Chernigov" (Dimnik))
LC = ('ruwiki "Список правителей Черниговского княжества"; enwiki "Prince of Chernigov"', '俄文维基“切尔尼戈夫公国统治者列表”；英文维基“切尔尼戈夫王公”')
R(CHE, 'R007743', 'Davyd Sviatoslavich', '达维德·斯维亚托斯拉维奇', 1097, 1123, **EX, src=RW, lst=LC)
R(CHE, 'R007744', 'Yaroslav Sviatoslavich', '雅罗斯拉夫·斯维亚托斯拉维奇', 1123, 1127, **EX, src=RW, lst=LC, x_en='expelled by his nephew Vsevolod Olgovich', x_zh='为其侄弗谢沃洛德·奥尔戈维奇所逐')
R(CHE, 'R007745', 'Vsevolod Olgovich', '弗谢沃洛德·奥尔戈维奇', 1127, 1139, **EX, src=RW, lst=LC, alt_en='Vsevolod II', alt_zh='弗谢沃洛德二世', x_en='became grand prince of Kiev (1139)', x_zh='成为基辅大公（1139年）')
R(CHE, 'R007746', 'Vladimir Davydovich', '弗拉基米尔·达维多维奇', 1139, 1151, **EX, src=RW, lst=LC)
R(CHE, 'R007747', 'Iziaslav Davydovich', '伊贾斯拉夫·达维多维奇', 1151, 1154, **EX, src=RW, lst=LC, x_en='first tenure; then prince of Kiev', x_zh='第一次在位；其后为基辅王公')
R(CHE, None, 'Sviatoslav Olgovich', '斯维亚托斯拉夫·奥尔戈维奇', 1154, 1155, **EX, src=RW, lst=LC, x_en='first tenure (ruwiki)', x_zh='第一次在位（俄文维基）')
R(CHE, None, 'Iziaslav Davydovich', '伊贾斯拉夫·达维多维奇', 1155, 1157, **EX, src=RW, lst=LC, x_en='second tenure (ruwiki)', x_zh='第二次在位（俄文维基）')
R(CHE, 'R007748', 'Sviatoslav Olgovich', '斯维亚托斯拉夫·奥尔戈维奇', 1157, 1164, **EX, src=RW, lst=LC, x_en='second tenure', x_zh='第二次在位')
R(CHE, 'R007749', 'Oleg Sviatoslavich', '奥列格·斯维亚托斯拉维奇', 1164, 1164, **EX, cert='disputed', src=W, lst=LC, x_en='briefly on his father\'s death, then yielded to Sviatoslav Vsevolodovich (Dimnik; not in the ruwiki list)', x_zh='其父卒后短暂在位，旋让与斯维亚托斯拉夫·弗谢沃洛多维奇（迪姆尼克；俄文维基列表未载）')
R(CHE, 'R007750', 'Sviatoslav Vsevolodovich', '斯维亚托斯拉夫·弗谢沃洛多维奇', 1164, 1177, sp='exact', ep='circa', src=WR, lst=LC, alt_en='Sviatoslav III', alt_zh='斯维亚托斯拉夫三世',
  x_en='gave Chernigov to his brother on becoming grand prince of Kiev (1176/1177, Dimnik); ruwiki keeps him to 1181', x_zh='成为基辅大公时以切尔尼戈夫授其弟（1176/1177年，迪姆尼克）；俄文维基作至1181年')
R(CHE, 'R007751', 'Yaroslav Vsevolodovich', '雅罗斯拉夫·弗谢沃洛多维奇', 1177, 1198, sp='circa', ep='exact', src=WR, lst=LC, x_en='to his death (1198); ruwiki 1181–1199', x_zh='至其卒（1198年）；俄文维基作1181—1199年')
R(CHE, 'R007752', 'Igor Sviatoslavich', '伊戈尔·斯维亚托斯拉维奇', 1198, 1201, sp='exact', ep='circa', src=WR + ';' + EOU_CHE, lst=LC, x_en='prince of Novgorod-Seversky 1178–1198, hero of the Lay of Igor\'s Campaign; died 1201/1202', x_zh='1178—1198年为北诺夫哥罗德王公，《伊戈尔远征记》之主角；卒于1201/1202年')
R(CHE, 'R007753', 'Oleg Sviatoslavich', '奥列格·斯维亚托斯拉维奇', 1201, 1204, sp='circa', ep='exact', src=RW, lst=LC, x_en='son of Sviatoslav III', x_zh='斯维亚托斯拉夫三世之子')
R(CHE, 'R007754', 'Vsevolod Chermny', '切尔姆内伊·弗谢沃洛德', 1204, 1212, **EX, src=RW, lst=LC, alt_en='Vsevolod Sviatoslavich', alt_zh='弗谢沃洛德·斯维亚托斯拉维奇', x_en='held Chernigov while contending for Kiev (1206–1212)', x_zh='争基辅期间（1206—1212年）保有切尔尼戈夫')
R(CHE, 'R007755', 'Gleb Sviatoslavich', '格列布·斯维亚托斯拉维奇', 1212, 1216, sp='exact', ep='circa', src=RW, lst=LC, x_en='to 1216/1219', x_zh='至1216/1219年')
R(CHE, 'R007756', 'Mstislav Sviatoslavich', '姆斯季斯拉夫·斯维亚托斯拉维奇', 1216, 1223, sp='circa', ep='exact', src=RW, lst=LC, x_en='killed at the Kalka (1223)', x_zh='战死于卡尔卡河（1223年）')
R(CHE, 'R007757', 'Michael Vsevolodovich', '米哈伊尔·弗谢沃洛多维奇', 1223, 1235, sp='circa', ep='exact', src=RW, lst=LC, x_en='first tenure; 1223/1226–1235; later grand prince of Kiev and prince of Halych', x_zh='第一次在位；1223/1226—1235年；其后为基辅大公与哈利奇王公')
R(CHE, 'R007758', 'Mstislav Glebovich', '姆斯季斯拉夫·格列博维奇', 1235, 1239, sp='exact', ep='exact', cert='disputed', src=RW, lst=LC, x_en='defended Chernigov against the Mongols (1239); his tenure is uncertain', x_zh='抵御蒙古人保卫切尔尼戈夫（1239年）；其在位不确')
R(CHE, 'R007759', 'Rostislav Mikhailovich', '罗斯季斯拉夫·米哈伊洛维奇', 1241, 1243, **EX, src=RW, lst=LC, x_en='later ban of Macsó in Hungary', x_zh='后为匈牙利之马乔班')
R(CHE, 'R007760', 'Michael Vsevolodovich', '米哈伊尔·弗谢沃洛多维奇', 1243, 1246, **EX, src=RW, lst=LC, x_en='second tenure; executed at Batu\'s camp (20 September 1246)', x_zh='第二次在位；于拔都营中被处死（1246年9月20日）')
R(CHE, 'R007761', 'Roman Mikhailovich', '罗曼·米哈伊洛维奇', 1246, 1288, sp='exact', ep='circa', cert='disputed', src=WR, lst=LC, alt_en='Roman the Old', alt_zh='老罗曼',
  x_en='prince of Bryansk from 1246, grand prince of Chernigov from 1246/1247 (Dimnik) or 1263 (ruwiki, after Andrey Vsevolodovich); died after 1288', x_zh='1246年起为布良斯克王公，1246/1247年（迪姆尼克）或1263年（俄文维基，继安德烈·弗谢沃洛多维奇）起为切尔尼戈夫大公；卒于1288年后')
R(CHE, None, 'Oleg Romanovich', '奥列格·罗曼诺维奇', 1288, 1300, cert='disputed', src=RW, lst=LC, alt_en='Leonty', alt_zh='列昂季', x_en='after 1288; became a monk (St Oleg of Bryansk)', x_zh='1288年后；出家为僧（布良斯克的圣奥列格）')

# --- Smolensk (ruwiki "Список правителей Смоленского княжества"; enwiki "Prince of Smolensk")
LS = ('ruwiki "Список правителей Смоленского княжества"; enwiki "Prince of Smolensk"', '俄文维基“斯摩棱斯克公国统治者列表”；英文维基“斯摩棱斯克王公”')
for rid, en, zh, s, e, kw, cert, xe, xz in [
        ('R008015', 'Rostislav Mstislavich', '罗斯季斯拉夫·姆斯季斯拉维奇', 1125, 1159, dict(sp='circa', ep='exact'), 'probable', 'ruwiki from 1127; later grand prince of Kiev', '俄文维基作1127年起；其后为基辅大公'),
        ('R008016', 'Roman Rostislavich', '罗曼·罗斯季斯拉维奇', 1159, 1171, EX, 'probable', 'first tenure', '第一次在位'),
        ('R008017', 'Yaropolk Romanovich', '亚罗波尔克·罗曼诺维奇', 1171, 1172, EX, 'probable', 'first tenure', '第一次在位'),
        ('R008018', 'Roman Rostislavich', '罗曼·罗斯季斯拉维奇', 1172, 1174, EX, 'probable', 'second tenure', '第二次在位'),
        ('R008019', 'Yaropolk Romanovich', '亚罗波尔克·罗曼诺维奇', 1174, 1175, EX, 'probable', 'second tenure', '第二次在位'),
        ('R008020', 'Mstislav Rostislavich', '姆斯季斯拉夫·罗斯季斯拉维奇', 1175, 1176, EX, 'probable', 'the Bold', '勇者'),
        ('R008021', 'Roman Rostislavich', '罗曼·罗斯季斯拉维奇', 1176, 1180, EX, 'probable', 'third tenure', '第三次在位'),
        ('R008022', 'David Rostislavich', '达维德·罗斯季斯拉维奇', 1180, 1197, EX, 'probable', '', ''),
        ('R008023', 'Mstislav Romanovich', '姆斯季斯拉夫·罗曼诺维奇', 1197, 1212, EX, 'probable', 'the Old; then grand prince of Kiev (1212/1214–1223)', '老者；其后为基辅大公（1212/1214—1223年）'),
        ('R008024', 'Vladimir Rurikovich', '弗拉基米尔·留里科维奇', 1212, 1219, EX, 'probable', 'later grand prince of Kiev', '其后为基辅大公'),
        ('R008025', 'Mstislav Davydovich', '姆斯季斯拉夫·达维多维奇', 1219, 1230, EX, 'probable', 'concluded the treaty with Riga and Gotland (1229)', '与里加及哥得兰订约（1229年）'),
        ('R008026', 'Rostislav Mstislavich', '罗斯季斯拉夫·姆斯季斯拉维奇', 1230, 1232, EX, 'disputed', 'in enwiki\'s list only; driven out by Sviatoslav Mstislavich (1232)', '仅见于英文维基列表；为斯维亚托斯拉夫·姆斯季斯拉维奇所逐（1232年）'),
        ('R008027', 'Sviatoslav Mstislavich', '斯维亚托斯拉夫·姆斯季斯拉维奇', 1232, 1239, dict(sp='exact', ep='circa'), 'probable', 'took Smolensk from Polotsk by storm', '自波洛茨克攻取斯摩棱斯克'),
        ('R008028', 'Vsevolod Mstislavich', '弗谢沃洛德·姆斯季斯拉维奇', 1239, 1249, dict(sp='circa', ep='exact'), 'probable', 'installed by Yaroslav of Vladimir after the Lithuanian attack (1239); died 1249', '立陶宛之攻（1239年）后为弗拉基米尔之雅罗斯拉夫所立；卒于1249年'),
        ('R008029', 'Gleb Rostislavich', '格列布·罗斯季斯拉维奇', 1249, 1278, dict(sp='circa', ep='exact'), 'probable', 'submitted to the Horde (1274); his father Rostislav ruled after 1240 (ruwiki)', '臣服金帐汗国（1274年）；其父罗斯季斯拉夫1240年后在位（俄文维基）'),
        ('R008030', 'Mikhail Rostislavich', '米哈伊尔·罗斯季斯拉维奇', 1278, 1279, EX, 'probable', '', ''),
        ('R008031', 'Fyodor Rostislavich', '费奥多尔·罗斯季斯拉维奇', 1279, 1297, dict(sp='circa', ep='exact'), 'probable', 'the Black; also prince of Yaroslavl; 1279/1280–1297', '黑费奥多尔；兼雅罗斯拉夫尔王公；1279/1280—1297年'),
        ('R008032', 'Alexander Glebovich', '亚历山大·格列博维奇', 1297, 1313, EX, 'probable', 'took Smolensk from his uncle Fyodor', '自其叔费奥多尔手中取斯摩棱斯克'),
        ('R008033', 'Ivan Alexandrovich', '伊万·亚历山德罗维奇', 1313, 1359, EX, 'probable', 'allied with Lithuania', '与立陶宛结盟'),
        ('R008034', 'Sviatoslav Ivanovich', '斯维亚托斯拉夫·伊万诺维奇', 1359, 1386, EX, 'probable', 'killed on the Vikhra (29 April 1386)', '战死于维赫拉河（1386年4月29日）'),
        ('R008035', 'Yury Svyatoslavich', '尤里·斯维亚托斯拉维奇', 1386, 1392, EX, 'probable', 'first tenure, confirmed by Lithuania', '第一次在位，经立陶宛确认'),
        ('R008036', 'Gleb Svyatoslavich', '格列布·斯维亚托斯拉维奇', 1392, 1395, EX, 'probable', 'arrested by Vytautas (1395); killed at the Vorskla (1399)', '为维陶塔斯所拘（1395年）；战死于沃尔斯克拉河（1399年）'),
        ('R008037', 'Yury Svyatoslavich', '尤里·斯维亚托斯拉维奇', 1401, 1404, EX, 'probable', 'second tenure, with Ryazan\'s help', '第二次在位，借梁赞之助')]:
    R(SMO, rid, en, zh, s, e, **kw, cert=cert, src=RW, lst=LS, x_en=xe, x_zh=xz)

# --- Volhynia (ruwiki "Список правителей Галицко-Волынского княжества"; enwiki "Principality of Volhynia")
LV = ('ruwiki "Список правителей Галицко-Волынского княжества"; enwiki "Principality of Volhynia"', '俄文维基“加利西亚—沃伦公国统治者列表”；英文维基“沃伦公国”')
R(VOL, 'R007401', 'Vladimir Mstislavich', '弗拉基米尔·姆斯季斯拉维奇', 1154, 1157, **EX, src=RW, lst=LV, x_en='brother of Iziaslav II; expelled by his nephew Mstislav', x_zh='伊贾斯拉夫二世之弟；为其侄姆斯季斯拉夫所逐')
R(VOL, 'R007402', 'Mstislav Izyaslavich', '姆斯季斯拉夫·伊贾斯拉维奇', 1157, 1170, **EX, src=RW, lst=LV, alt_en='Mstislav II', alt_zh='姆斯季斯拉夫二世', x_en='also grand prince of Kiev (1167–1169)', x_zh='兼基辅大公（1167—1169年）')
R(VOL, 'R007403', 'Roman Mstislavich', '罗曼·姆斯季斯拉维奇', 1170, 1188, **EX, src=RW, lst=LV, alt_en='Roman the Great', alt_zh='大罗曼', x_en='first tenure, until he took Halych (1188)', x_zh='第一次在位，至其取哈利奇（1188年）')
R(VOL, None, 'Vsevolod Mstislavich', '弗谢沃洛德·姆斯季斯拉维奇', 1188, 1188, **EX, src=RW, lst=LV, x_en='of Belz; held Volodymyr while Roman was in Halych', x_zh='贝尔兹王公；罗曼在哈利奇时据弗拉基米尔')
R(VOL, None, 'Roman Mstislavich', '罗曼·姆斯季斯拉维奇', 1188, 1199, **EX, src=RW, lst=LV, alt_en='Roman the Great', alt_zh='大罗曼', x_en='second tenure, until he united Volhynia with Galicia (1199)', x_zh='第二次在位，至其合并沃伦与加利西亚（1199年）')

# --- Galicia (ruwiki "Список правителей Галицко-Волынского княжества"; Encyclopedia of Ukraine; D1 a)
LG = ('ruwiki "Список правителей Галицко-Волынского княжества" (Peremyshl, Terebovl, Halych); enwiki "Principality of Galicia"', '俄文维基“加利西亚—沃伦公国统治者列表”（佩列梅什利、捷列博夫利、哈利奇）；英文维基“加利西亚公国”')
SG = RW + ';' + EOU_GAL
R(GAL, None, 'Rurik Rostislavich', '留里克·罗斯季斯拉维奇', 1084, 1092, sp='circa', ep='exact', src=SG, lst=LG, x_en='at Peremyshl, the senior seat; ruwiki from 1085', x_zh='据长位佩列梅什利；俄文维基作1085年起')
R(GAL, None, 'Volodar Rostislavich', '沃洛达尔·罗斯季斯拉维奇', 1092, 1124, **EX, src=SG, lst=LG, x_en='at Peremyshl; at Zvenigorod from 1086', x_zh='据佩列梅什利；1086年起据兹韦尼哥罗德')
R(GAL, None, 'Vasilko Rostislavich', '瓦西尔科·罗斯季斯拉维奇', 1084, 1124, sp='circa', ep='exact', src=SG, lst=LG, x_en='at Terebovl beside his brothers; blinded by Davyd Igorevich (1097)', x_zh='与诸兄弟并立，据捷列博夫利；为达维德·伊戈列维奇刺瞎（1097年）')
R(GAL, None, 'Rostislav Volodarevich', '罗斯季斯拉夫·沃洛达列维奇', 1124, 1128, **EX, src=SG, lst=LG, x_en='at Peremyshl', x_zh='据佩列梅什利')
R(GAL, 'R008576', 'Ivan Vasilkovich', '伊万·瓦西尔科维奇', 1124, 1141, **EX, src=SG, lst=LG, x_en='at Halych beside his cousins', x_zh='与其堂兄弟并立，据哈利奇')
R(GAL, 'R008577', 'Vladimirko Volodarevich', '弗拉基米尔科·沃洛达列维奇', 1128, 1153, **EX, src=SG, lst=LG, x_en='at Zvenigorod from 1124 and Peremyshl from 1128/1129; made Halych his capital (1141)', x_zh='1124年起据兹韦尼哥罗德，1128/1129年起据佩列梅什利；以哈利奇为都（1141年）')
FL(GAL, 'Ivan Rostislavich', '伊万·罗斯季斯拉维奇', 1144, src=SG, role='rival_claimant', lst=LG, cert='probable', alt_en='Ivan Berladnik', alt_zh='伊万·别尔拉德尼克', x_en='prince of Zvenigorod, called to Halych by its citizens in Vladimirko\'s absence (1144)', x_zh='兹韦尼哥罗德王公，弗拉基米尔科外出时为哈利奇市民所迎立（1144年）')
R(GAL, 'R008578', 'Yaroslav Osmomysl', '雅罗斯拉夫·奥斯莫梅斯尔', 1153, 1187, **EX, src=SG, lst=LG, x_en='died 1 October 1187', x_zh='卒于1187年10月1日')
R(GAL, 'R008579', 'Oleg Yaroslavich', '奥列格·雅罗斯拉维奇', 1187, 1188, **EX, src=SG, lst=LG, x_en='Nastasia\'s son; expelled and poisoned', x_zh='娜斯塔西娅之子；被逐并遭毒杀')
R(GAL, 'R008580', 'Vladimir Yaroslavich', '弗拉基米尔·雅罗斯拉维奇', 1188, 1188, **EX, src=SG, lst=LG, alt_en='Vladimir II', alt_zh='弗拉基米尔二世', x_en='first tenure; expelled by Roman of Volhynia and Béla III', x_zh='第一次在位；为沃伦之罗曼与贝拉三世所逐')
R(GAL, None, 'Roman Mstislavich', '罗曼·姆斯季斯拉维奇', 1188, 1188, **EX, src=SG, lst=LG, x_en='prince of Volhynia, briefly in Halych; Béla III then installed his son Andrew (1188–1189; not a ruler of the polity, V1)', x_zh='沃伦王公，短暂据哈利奇；其后贝拉三世立其子安德烈（1188—1189年；非本政体统治者，V1）')
R(GAL, 'R008582', 'Vladimir Yaroslavich', '弗拉基米尔·雅罗斯拉维奇', 1189, 1199, sp='exact', ep='exact', src=SG + ';' + EOU_HAL, lst=LG, alt_en='Vladimir II', alt_zh='弗拉基米尔二世', x_en='second tenure, restored with Frederick I\'s and Casimir II\'s help; died 1198/1199', x_zh='第二次在位，借腓特烈一世与卡齐米日二世之助复位；卒于1198/1199年')
DEL('R008581', 'Oleg Yaroslavich did not reign in 1189: he was poisoned in 1188 (ruwiki list; S219)', src=RW)

# --- Galicia-Volhynia (ruwiki list; Encyclopedia of Ukraine; D2 a: Volodymyr's holders 1206–1215 are the realm's rulers)
LGV = ('ruwiki "Список правителей Галицко-Волынского княжества"; enwiki "King of Ruthenia"', '俄文维基“加利西亚—沃伦公国统治者列表”；英文维基“罗塞尼亚国王”')
SGV = RW + ';' + EOU_GV
R(GVO, 'R009249', 'Roman Mstislavich', '罗曼·姆斯季斯拉维奇', 1199, 1205, **EX, src=SGV, lst=LGV, alt_en='Roman the Great', alt_zh='大罗曼', x_en='killed at Zawichost (19 June 1205)', x_zh='战死于扎维霍斯特（1205年6月19日）')
R(GVO, None, 'Anna', '安娜', 1205, 1206, 'title.regent_shezheng', 'regent', **EX, src=SGV, lst=LGV, x_en='Roman\'s widow, regent for Daniel until the boyars drove them out', x_zh='罗曼之遗孀，为达尼尔摄政，至为贵族所逐')
R(GVO, 'R009250', 'Daniel Romanovich', '达尼尔·罗曼诺维奇', 1205, 1206, **EX, src=SGV, lst=LGV, alt_en='Daniel of Galicia', alt_zh='加利西亚的达尼尔', x_en='first tenure, as a child', x_zh='第一次在位，时尚年幼')
R(GVO, None, 'Sviatoslav Igorevich', '斯维亚托斯拉夫·伊戈列维奇', 1206, 1207, **EX, src=SGV, lst=LGV, x_en='of the Chernigov house, in Volodymyr', x_zh='切尔尼戈夫王室，据弗拉基米尔')
R(GVO, None, 'Alexander Vsevolodovich', '亚历山大·弗谢沃洛多维奇', 1207, 1209, **EX, src=SGV, lst=LGV, x_en='of Belz, Roman\'s cousin, in Volodymyr with Polish support; first tenure', x_zh='贝尔兹王公，罗曼之堂弟，借波兰之助据弗拉基米尔；第一次在位')
R(GVO, None, 'Ingvar Yaroslavich', '英格瓦尔·雅罗斯拉维奇', 1209, 1210, **EX, src=SGV, lst=LGV, x_en='of Lutsk, in Volodymyr', x_zh='卢茨克王公，据弗拉基米尔')
R(GVO, None, 'Alexander Vsevolodovich', '亚历山大·弗谢沃洛多维奇', 1210, 1215, **EX, src=SGV, lst=LGV, x_en='second tenure in Volodymyr', x_zh='第二次据弗拉基米尔')
R(GVO, None, 'Daniel Romanovich', '达尼尔·罗曼诺维奇', 1215, 1253, **EX, src=SGV, lst=LGV, alt_en='Daniel of Galicia', alt_zh='加利西亚的达尼尔', x_en='in Volodymyr from 1215, Halych from 1238; confirmed by Batu (1245/1246)', x_zh='1215年起据弗拉基米尔，1238年起据哈利奇；获拔都确认（1245/1246年）')
R(GVO, 'R009251', 'Daniel Romanovich', '达尼尔·罗曼诺维奇', 1253, 1264, KG, **EX, src=SGV, lst=LGV, alt_en='Daniel of Galicia', alt_zh='加利西亚的达尼尔', x_en='crowned king of Rus\' at Dorohychyn (1253)', x_zh='于德罗希钦加冕为罗斯国王（1253年）')
R(GVO, 'R009252', 'Leo Danylovich', '列奥·达尼洛维奇', 1264, 1301, **EX, src=SGV, lst=LGV, alt_en='Leo I', alt_zh='列奥一世', x_en='prince of Galicia; his uncle Vasylko (to 1269) and cousin Vladimir held Volodymyr within the realm', x_zh='加利西亚王公；其叔瓦西尔科（至1269年）与堂弟弗拉基米尔于国内据弗拉基米尔')
R(GVO, None, 'Shvarn Danylovich', '什瓦尔恩·达尼洛维奇', 1264, 1269, **EX, src=SGV, lst=LGV, x_en='co-ruler at Halych and Kholm; also grand duke of Lithuania (1267–1269)', x_zh='于哈利奇与霍尔姆共治；兼立陶宛大公（1267—1269年）')
R(GVO, 'R009253', 'Yuri Lvovich', '尤里·利沃维奇', 1301, 1308, KG, **EX, src=SGV, lst=LGV, alt_en='Yuri I', alt_zh='尤里一世', x_en='king of Rus\'; died 1308 (or 1315)', x_zh='罗斯国王；卒于1308年（或1315年）')
R(GVO, 'R009254', 'Andrew Yurievich', '安德烈·尤里耶维奇', 1308, 1323, sp='exact', ep='circa', src=SGV, lst=LGV, x_en='jointly with his brother Leo II, styled "dukes of all Rus\'"', x_zh='与其弟列奥二世共治，称“全罗斯公”')
R(GVO, 'R009255', 'Leo Yurievich', '列奥·尤里耶维奇', 1308, 1323, sp='exact', ep='circa', src=SGV, lst=LGV, alt_en='Leo II', alt_zh='列奥二世', x_en='jointly with Andrew; died not later than June 1323', x_zh='与安德烈共治；卒不晚于1323年6月')
R(GVO, 'R009256', 'Bolesław-Yury II', '博莱斯瓦夫—尤里二世', 1325, 1340, sp='circa', ep='exact', src=SGV, lst=LGV, alt_en='Yury II Boleslav', alt_zh='尤里二世·博莱斯瓦夫', x_en='of the Masovian Piasts, invited by the boyars; styled king on his seal; poisoned (1340)', x_zh='马佐夫舍皮亚斯特家，为贵族所迎立；印章称王；遭毒杀（1340年）')
R(GVO, 'R009257', 'Lubart', '柳巴尔塔斯', 1340, 1349, **EX, src=SGV, lst=LGV, alt_en='Liubartas', alt_zh='柳巴尔塔斯', x_en='Gediminid son-in-law of Andrew; the boyar Dmytro Detko governed Halych for him; kept Volhynia to 1383', x_zh='格迪米纳斯家，安德烈之婿；贵族德米特罗·杰季科为之治哈利奇；保有沃伦至1383年')

# --- Turov (ruwiki "Юрий Ярославич (князь туровский)", "Святополк Юрьевич"; enwiki "Prince of Turov")
LT = ('ruwiki "Юрий Ярославич (князь туровский)" and "Святополк Юрьевич"; enwiki "Prince of Turov"', '俄文维基“尤里·雅罗斯拉维奇（图罗夫王公）”与“斯维亚托波尔克·尤里耶维奇”；英文维基“图罗夫王公”')
R(TUR, None, 'Yury Yaroslavich', '尤里·雅罗斯拉维奇', 1157, 1168, sp='exact', ep='circa', src=RW + ';' + EOU_TUR, lst=LT, x_en='great-grandson of Sviatopolk II; died c. 1167/1168', x_zh='斯维亚托波尔克二世之曾孙；约卒于1167/1168年')
R(TUR, None, 'Ivan Yurievich', '伊万·尤里耶维奇', 1168, 1170, sp='circa', ep='exact', src=RW, lst=LT, x_en='at Turov, the senior seat', x_zh='据长位图罗夫')
R(TUR, None, 'Sviatopolk Yurievich', '斯维亚托波尔克·尤里耶维奇', 1170, 1190, **EX, src=RW, lst=LT, x_en='prince of Pinsk 1168–1170; died 19 April 1190', x_zh='1168—1170年为平斯克王公；卒于1190年4月19日')
R(TUR, None, 'Gleb Yurievich', '格列布·尤里耶维奇', 1190, 1196, **EX, src=RW, lst=LT, x_en='prince of Dubrovitsa 1168–1190', x_zh='1168—1190年为杜布罗维察王公')

assert LEG_RIDS == (USED | DROP) & LEG_RIDS and not (LEG_RIDS - USED - DROP), sorted(LEG_RIDS - USED - DROP)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s or a), min(b, e or b)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
T, F = 'true', 'false'
def RUS_COMMON(pid, gov_en, gov_zh, src=W):
    A(pid, 'government_type', 'gov.mon', '', 0, 0, T, gov_en, gov_zh, src=src)
    A(pid, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Eastern Orthodox Christianity under the metropolitan of Kiev', '东正教，隶基辅都主教', src=src)
    A(pid, 'language', 'lang.old_east_slavic', 'official', 0, 0, T, 'Old East Slavic, the language of charters and chronicles', '古东斯拉夫语，特许状与编年史之语言', src=src)
    A(pid, 'language', 'lang.church_slavonic', 'liturgical', 0, 0, F, 'Church Slavonic', '教会斯拉夫语', src=src)
    A(pid, 'ethnic_group', 'eth.rus', 'ruling', 0, 0, T, 'The Rurikid princes of the Rus\'', '罗斯之留里克诸王公', src=src)
RUS_COMMON(KIE, 'Monarchy: the throne of the grand prince, taken in turn by princes of several Rurikid lines, with the Kievan veche', '君主制：大公宝座，由留里克家诸支王公轮流据有，另有基辅市民会议')
A(KIE, 'capital', 'place.kiev', 'seat', 0, 0, T, 'Kiev', '基辅')
RUS_COMMON(CHE, 'Monarchy of the Olgovichi, the head of the house over the appanage princes', '奥列格系之君主制，家族之长统辖诸分封王公')
A(CHE, 'capital', 'place.chernihiv', 'seat', 0, 1246, T, 'Chernigov (Chernihiv)', '切尔尼戈夫（切尔尼希夫）')
A(CHE, 'capital', 'place.bryansk', 'seat', 1246, 0, F, 'Bryansk, the seat of the grand princes of Chernigov after Michael\'s death', '米哈伊尔卒后切尔尼戈夫大公之驻地布良斯克', cert='disputed')
RUS_COMMON(SMO, 'Monarchy of the Rostislavichi; grand princes from the 13th century', '罗斯季斯拉夫系之君主制；13世纪起称大公', src=RW)
A(SMO, 'capital', 'place.smolensk', 'seat', 0, 0, T, 'Smolensk', '斯摩棱斯克', src=RW)
RUS_COMMON(VOL, 'Monarchy of the Iziaslavichi of Volhynia, the prince of Volodymyr over his brothers\' appanages', '沃伦伊贾斯拉夫系之君主制，弗拉基米尔王公统辖其诸弟之分封领', src=WR)
A(VOL, 'capital', 'place.volodymyr', 'seat', 0, 0, T, 'Volodymyr (Volodymyr-Volynskyi)', '弗拉基米尔（沃伦斯基）', src=WR)
RUS_COMMON(GAL, 'Monarchy of the Rostislavichi; a strong boyar council that expelled and invited princes', '罗斯季斯拉夫系之君主制；贵族会议势强，屡逐立王公', src=WR)
A(GAL, 'capital', 'place.peremyshl', 'seat', 0, 1141, T, 'Peremyshl, the senior seat of the Rostislavichi', '罗斯季斯拉夫系长位所在之佩列梅什利', src=WR)
A(GAL, 'capital', 'place.halych', 'seat', 1141, 0, F, 'Halych, the capital from 1141', '1141年起为都之哈利奇', src=WR)
RUS_COMMON(GVO, 'Monarchy of the Romanovichi, kings of Rus\' from 1253 (title only), with a powerful boyar council', '罗曼诺维奇系之君主制，1253年起称罗斯国王（仅改称号），贵族会议势强', src=WR)
A(GVO, 'capital', 'place.halych', 'seat', 0, 1205, T, 'Halych', '哈利奇', src=WR)
A(GVO, 'capital', 'place.volodymyr', 'seat', 1205, 1238, F, 'Volodymyr, held by the house while Halych was lost (D2 a)', '失哈利奇期间王室所据之弗拉基米尔（D2 a）', src=WR)
A(GVO, 'capital', 'place.kholm', 'seat', 1238, 1264, F, 'Kholm, Daniel\'s residence from the 1240s (Halych regained 1238)', '霍尔姆，1240年代起达尼尔之驻地（1238年收复哈利奇）', cert='disputed', src=WR)
A(GVO, 'capital', 'place.lviv', 'seat', 1264, 0, F, 'Lviv, Leo I\'s capital (from c. 1272); Volodymyr was the seat under Yuri I\'s sons', '利沃夫，列奥一世之都（约1272年起）；尤里一世诸子时以弗拉基米尔为驻地', cert='disputed', src=WR)
RUS_COMMON(TUR, 'Monarchy of the Turov line of the Izyaslavichi, the prince of Turov over his brothers\' appanages', '伊贾斯拉夫系图罗夫支之君主制，图罗夫王公统辖其诸弟之分封领', src=RW)
A(TUR, 'capital', 'place.turov', 'seat', 0, 0, T, 'Turov on the Pripyat', '普里皮亚季河畔之图罗夫', src=RW)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude, about 4–5 people per km² for 12th-century Rus\', less after the Mongol invasion; no census or published total survives).',
        '人口：估计（数量级，12世纪罗斯约每平方公里4至5人，蒙古入侵后更少；无户口亦无已刊总数存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh, psrc=W):
    return (a, ay, am, asrc, ac, p, py, 'estimate', psrc, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh)
def DV(a, ay, p, aen, azh):
    return M(a, ay, 'derived', CLIO, 'disputed', p, ay, 'Area: derived: ' + aen, '面积：推算：' + azh)
MEAS = {
    KIE: [G(147.7, 1140, 0.7, 'Principality of Kiev', '1111–1146'),
          G(147.4, 1160, 0.72, 'Principality of Kiev', '1147–1187'),
          G(78.1, 1195, 0.4, 'Principality of Kiev', '1188–1201', 'Cliopatria draws the Kievan land without Pereyaslavl and Turov from 1188.', 'Cliopatria自1188年绘基辅土地不含佩列亚斯拉夫尔与图罗夫。'),
          G(78.4, 1220, 0.38, 'Principality of Kiev', '1202–1235')],
    CHE: [G(200.7, 1110, 0.8, 'Principality of Chernigov', '1094–1235'),
          G(200.7, 1150, 0.85, 'Principality of Chernigov', '1094–1235'),
          G(200.7, 1180, 0.9, 'Principality of Chernigov', '1094–1235'),
          G(200.7, 1220, 0.95, 'Principality of Chernigov', '1094–1235', 'The polygon includes the Novgorod-Seversky and Kursk appanages.', '该多边形含北诺夫哥罗德与库尔斯克诸分封领。'),
          E(80, 1270, 0.2, 'the Bryansk land with Chernigov and Starodub, without the Upper Oka and Seim appanages; Cliopatria has no layer after 1240.', '布良斯克土地连同切尔尼戈夫与斯塔罗杜布，不含上奥卡与塞姆河诸分封领；Cliopatria于1240年后无图层。')],
    SMO: [G(116.3, 1150, 0.45, 'Principality of Smolensk', '1111–1187'),
          G(150.6, 1195, 0.55, 'Principality of Smolensk', '1188–1201', 'With Toropets; 116.3 thousand km² again in 1202–1240.', '含托罗佩茨；1202—1240年复为116.3千平方公里。'),
          G(151.0, 1300, 0.5, 'Principality of Smolensk', '1294–1304'),
          G(146.3, 1350, 0.48, 'Principality of Smolensk', '1344–1362', 'Down to 110.7 thousand km² in 1363–1374 and 75.6 in 1375–1401 after Algirdas\' conquests.', '阿尔吉尔达斯征伐后1363—1374年降至110.7千平方公里，1375—1401年为75.6。'),
          G(74.5, 1402, 0.25, 'Principality of Smolensk', '1402–1406')],
    VOL: [G(82.4, 1160, 0.35, 'Principality of Volhynia', '1056–1191'),
          G(82.4, 1195, 0.4, 'Principality of Volhynia', '1192–1201')],
    GAL: [DV(106.0, 1110, 0.35, 'Cliopatria\'s "Principality of Peremyshl" (48.6 thousand km²) and "Principality of Terebovlia" (57.4), 1094–1138.', 'Cliopatria之“Principality of Peremyshl”（48.6千平方公里）与“Principality of Terebovlia”（57.4），1094—1138年。'),
          G(106.3, 1160, 0.45, 'Principality of Halych', '1147–1168'),
          G(106.2, 1195, 0.48, 'Principality of Halych', '1192–1201')],
    GVO: [G(188.4, 1202, 0.9, 'Principality of Galicia-Volhynia', '1202–1205'),
          G(188.3, 1222, 0.75, 'Principality of Galicia-Volhynia', '1220–1226', 'Cliopatria keeps the united extent, though Halych was mostly held by others in 1206–1238.', 'Cliopatria维持统一之范围，然1206—1238年哈利奇多为他人所据。'),
          G(188.4, 1238, 0.8, 'Principality of Galicia-Volhynia', '1236–1240'),
          G(132.4, 1300, 0.65, 'Galicia-Volhynia', '1294–1304'),
          G(112.3, 1320, 0.55, 'Galicia-Volhynia', '1314–1325', '82.9 thousand km² in 1326–1351.', '1326—1351年为82.9千平方公里。')],
    TUR: [E(60, 1160, 0.2, 'the Turov and Pinsk land on the Pripyat, before Cliopatria\'s first snapshot.', '普里皮亚季河畔之图罗夫与平斯克土地，早于Cliopatria首个快照。'),
          G(69.4, 1190, 0.25, 'Principality of Turov and Pinsk', '1188–1219')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
GRADED = LEG + ADDS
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
EVS = [
    ('Battle of the Rozhne Field', '罗日内原野之战', 'evt.battle', 1099, 1099, [(GAL, 'party', ''), (KR, 'party', '')],
     'Volodar and Vasilko Rostislavich defeated Sviatopolk II of Kiev, who had tried to take their lands after the blinding of Vasilko.', '沃洛达尔与瓦西尔科·罗斯季斯拉维奇击败企图于瓦西尔科被刺瞎后夺其领地之基辅斯维亚托波尔克二世。', dict(source='enwiki;' + EOU_HAL)),
    ('Battle on the Wagra', '瓦格拉河之战', 'evt.battle', 1099, 1099, [(GAL, 'party', ''), (HUN, 'party', '')],
     'The Rostislavichi with Cuman allies routed King Coloman\'s army near Peremyshl.', '罗斯季斯拉夫系联合库曼人于佩列梅什利附近击溃匈牙利国王科洛曼之军。', dict(source='enwiki;' + EOU_HAL)),
    ('Siege of Turov (1157)', '图罗夫之围（1157年）', 'evt.siege', 1157, 1157, [(TUR, 'party', 'start'), (KIE, 'party', '')],
     'Iziaslav Davydovich of Kiev besieged Yury Yaroslavich in Turov for ten weeks with Volhynian, Galician, Smolensk and Polotsk troops and withdrew without peace.', '基辅之伊贾斯拉夫·达维多维奇率沃伦、加利西亚、斯摩棱斯克与波洛茨克之军围尤里·雅罗斯拉维奇于图罗夫十周，未议和而退。', dict(source='ruwiki;' + EOU_TUR)),
    ('Sack of Kiev (1169)', '基辅之劫（1169年）', 'evt.invasion', 1169, 1169, [(KIE, 'party', 'phase'), (VSU, 'party', '')],
     'The army of Andrei Bogolyubsky and his allies took and plundered Kiev (March 1169); Andrei installed his brother Gleb and stayed in Vladimir.', '安德烈·博戈柳布斯基及其盟军攻取并劫掠基辅（1169年3月）；安德烈立其弟格列布而自居弗拉基米尔。', {}),
    ('Igor\'s campaign against the Cumans', '伊戈尔讨库曼人之役', 'evt.battle', 1185, 1185, [(CHE, 'party', '')],
     'Igor Sviatoslavich of Novgorod-Seversky led the Olgovichi of the Seim against the Cumans without the grand prince\'s knowledge and was routed on the Kayala; the Lay of Igor\'s Campaign.', '北诺夫哥罗德之伊戈尔·斯维亚托斯拉维奇未告大公而率塞姆河之奥列格系讨库曼人，败于卡亚拉河；《伊戈尔远征记》。', dict(source='enwiki;' + EOU_CHE)),
    ('Sack of Kiev (1203)', '基辅之劫（1203年）', 'evt.invasion', 1203, 1203, [(KIE, 'party', 'phase'), (CHE, 'party', '')],
     'Rurik Rostislavich with the Olgovichi and the Cumans took and plundered Kiev (1 January 1203).', '留里克·罗斯季斯拉维奇联合奥列格系与库曼人攻取并劫掠基辅（1203年1月1日）。', {}),
    ('Battle of Zawichost', '扎维霍斯特之战', 'evt.battle', 1205, 1205, [(GVO, 'party', 'phase'), (POLA, 'party', '')],
     'Roman of Galicia-Volhynia was killed in an ambush by the troops of Leszek the White and Konrad of Masovia (19 June 1205).', '加利西亚—沃伦之罗曼为白者莱谢克与马佐夫舍之康拉德之军伏击战死（1205年6月19日）。', dict(source='enwiki;' + EOU_GV)),
    ('Battle of the Kalka River', '卡尔卡河之战', 'evt.battle', 1223, 1223, [(KIE, 'party', ''), (CHE, 'party', ''), (SMO, 'party', ''), (GVO, 'party', ''), (MONG, 'party', '')],
     'Jebe and Subutai defeated the Rus\' princes and the Cumans (31 May 1223); Mstislav III of Kiev and Mstislav of Chernigov were killed.', '哲别与速不台击败罗斯诸王公与库曼人（1223年5月31日）；基辅之姆斯季斯拉夫三世与切尔尼戈夫之姆斯季斯拉夫阵亡。', {}),
    ('Mongol sack of Chernigov', '蒙古劫掠切尔尼戈夫', 'evt.invasion', 1239, 1239, [(CHE, 'party', 'phase'), (MONG, 'party', '')],
     'The Mongols took and burnt Chernigov (18 October 1239) after defeating Mstislav Glebovich\'s relief army.', '蒙古人击败姆斯季斯拉夫·格列博维奇之援军后攻取并焚毁切尔尼戈夫（1239年10月18日）。', dict(source='ruwiki;enwiki')),
    ('Siege of Kiev (1240)', '基辅之围（1240年）', 'evt.siege', 1240, 1240, [(KIE, 'party', 'end'), (GVO, 'party', ''), (MONG, 'party', '')],
     'Batu\'s army took Kiev after a siege (28 November – 6 December 1240), defended by Daniel\'s voivode Dmytro.', '拔都之军围攻后取基辅（1240年11月28日—12月6日），守将为达尼尔之督军德米特罗。', dict(source='enwiki;' + EOU_KYI)),
    ('Battle of Yaroslav', '雅罗斯拉夫之战', 'evt.battle', 1245, 1245, [(GVO, 'party', ''), (HUN, 'party', ''), (POLA, 'party', '')],
     'Daniel and Vasylko defeated Rostislav Mikhailovich and his Hungarian and Polish allies, ending the war for Halych (17 August 1245).', '达尼尔与瓦西尔科击败罗斯季斯拉夫·米哈伊洛维奇及其匈牙利与波兰盟军，结束哈利奇之争（1245年8月17日）。', dict(source='enwiki;' + EOU_CHE)),
    ('Battle of the Vikhra River', '维赫拉河之战', 'evt.battle', 1386, 1386, [(SMO, 'party', ''), (LITH, 'party', '')],
     'Skirgaila\'s Lithuanian army defeated and killed Sviatoslav Ivanovich of Smolensk (29 April 1386).', '斯基尔盖拉之立陶宛军击败并杀斯摩棱斯克之斯维亚托斯拉夫·伊万诺维奇（1386年4月29日）。', dict(source='ruwiki;enwiki')),
    ('Lithuanian capture of Smolensk (1395)', '立陶宛夺取斯摩棱斯克（1395年）', 'evt.invasion', 1395, 1395, [(SMO, 'party', 'end'), (LITH, 'party', '')],
     'Vytautas lured the princes of Smolensk to his camp, arrested them and took the city.', '维陶塔斯诱斯摩棱斯克诸王公至其营中拘之，遂取其城。', dict(source='ruwiki;enwiki')),
    ('Lithuanian annexation of Smolensk (1404)', '立陶宛吞并斯摩棱斯克（1404年）', 'evt.annexation', 1404, 1404, [(SMO, 'party', 'end'), (LITH, 'party', '')],
     'While Yury sought help in Moscow, the boyars of Smolensk opened the gates to Vytautas.', '尤里赴莫斯科求援之际，斯摩棱斯克贵族开城迎维陶塔斯。', dict(source='ruwiki;enwiki')),
    ('Polish conquest of Halych (1349)', '波兰征服哈利奇（1349年）', 'evt.invasion', 1349, 1349, [(GVO, 'party', 'end'), (POLA, 'party', '')],
     'Casimir III took Lviv, Halych and the Galician land; Lubart kept Volhynia (the Galician–Volhynian wars to 1392).', '卡齐米日三世取利沃夫、哈利奇与加利西亚土地；柳巴尔塔斯保有沃伦（加利西亚—沃伦战争延续至1392年）。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E03694', CHE, 'party', 'start', source=W)
d.link_event('E03694', GAL, 'party', '', source=W)
d.link_event('E00576', GVO, 'party', '', source=W)
d.link_event('E00576', CHE, 'party', '', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Zvenigorod and Terebovl appanages of the Rostislavichi', name_zh='罗斯季斯拉夫系之兹韦尼哥罗德与捷列博夫利分封领', start=1084, end=1141, outcome='i5_v1', related_polity_id=GAL,
            source='ruwiki;enwiki;' + EOU_GAL,
            reason_en='Tested (S217 C028, R1 a; D1 a): the brothers\' and cousins\' seats within the Rostislavichi\'s land, whose senior seat was Peremyshl; Vladimirko took Zvenigorod (1124), Peremyshl (1129) and Terebovl with Halych (1141) by inheritance within the house; Ivan Berladnik\'s Zvenigorod (1129–1145) ended with his defeat at Halych (S219)',
            reason_zh='经检验（S217 C028，R1 a；D1 a）：罗斯季斯拉夫系土地内诸兄弟与堂兄弟之封地，长位在佩列梅什利；弗拉基米尔科于王室内承袭兹韦尼哥罗德（1124年）、佩列梅什利（1129年）与捷列博夫利连同哈利奇（1141年）；伊万·别尔拉德尼克之兹韦尼哥罗德（1129—1145年）以其败于哈利奇而终（S219）'),
       dict(name_en='Volhynian appanages before c. 1200 (Lutsk, Peresopnitsa, Dorogobuzh, Belz, Chervén, Berestye)', name_zh='约1200年前沃伦诸分封领（卢茨克、别列索普尼察、多罗戈布日、贝尔兹、切尔文、别列斯捷）', start=1154, end=1200,
            outcome='i5_v1', related_polity_id=VOL, source='enwiki;ruwiki',
            reason_en='S217 C037 (R1 a, tested singly before c. 1200): seats of Iziaslav II\'s and Mstislav I\'s descendants assigned and reassigned within the Volhynian house under the prince of Volodymyr; their princes fought in his and Kiev\'s wars (the S184 R4 a reading) (S219)',
            reason_zh='S217 C037（R1 a，约1200年前逐一检验）：伊贾斯拉夫二世与姆斯季斯拉夫一世后裔之封地，于弗拉基米尔王公之下在沃伦王室内分配与调换；其王公参与其与基辅之战（S184 R4 a解读）（S219）'),
       dict(name_en='Novgorod-Seversky (Siversk principality) before c. 1200', name_zh='约1200年前之北诺夫哥罗德（谢韦尔斯克公国）', start=1097, end=1200, outcome='i5_v1', related_polity_id=CHE,
            source='enwiki;ruwiki;' + EOU_CHE,
            reason_en='Tested (S217 C030, R1 a; D6 a): the seat of the junior Olgovichi, whose princes moved to Chernigov by seniority (Vsevolod 1127, Sviatoslav Olgovich 1154, Igor 1198); "the authority of the Chernihiv prince as the head of the princely house" remained great (Encyclopedia of Ukraine); Igor\'s campaign of 1185, made without the grand prince\'s knowledge, was a raid of the Olgovichi of the Seim, not a war of a state of its own (S219)',
            reason_zh='经检验（S217 C030，R1 a；D6 a）：奥列格系幼支之封地，其王公依长幼迁往切尔尼戈夫（弗谢沃洛德1127年、斯维亚托斯拉夫·奥尔戈维奇1154年、伊戈尔1198年）；“切尔尼戈夫王公作为王族之长之权威”依然强大（《乌克兰百科全书》）；伊戈尔1185年未告大公之远征为塞姆河奥列格系之劫掠，非自立国家之战争（S219）'),
       dict(name_en='Appanages of the Turov land (Pinsk, Dubrovitsa, Kletsk, Gorodets)', name_zh='图罗夫土地诸分封领（平斯克、杜布罗维察、克列茨克、戈罗杰茨）', start=1168, end=1200, outcome='i5_v1', related_polity_id=TUR,
            source='ruwiki',
            reason_en='Tested with C034 (D5 a): the seats of Yury Yaroslavich\'s sons, who moved to the senior seat of Turov in turn (Sviatopolk from Pinsk 1170, Gleb from Dubrovitsa 1190) (S219)',
            reason_zh='随C034检验（D5 a）：尤里·雅罗斯拉维奇诸子之封地，其王公轮流迁往图罗夫长位（斯维亚托波尔克1170年自平斯克、格列布1190年自杜布罗维察）（S219）'),
       dict(name_en='Junior principalities of the south-west after c. 1200 (Belz, Lutsk, Peresopnitsa, Dorogobuzh, Berestye, Kholm, Kobrin; Turov, Pinsk, Dubrovitsa, Slutsk, Kletsk; Novogrudok, Volkovysk)',
            name_zh='约1200年后西南诸小公国（贝尔兹、卢茨克、别列索普尼察、多罗戈布日、别列斯捷、霍尔姆、科布林；图罗夫、平斯克、杜布罗维察、斯卢茨克、克列茨克；新格鲁多克、沃尔科维斯克）',
            start=1200, end=1540, outcome='filter', related_polity_id=GVO, source='enwiki;ruwiki',
            reason_en='S217 C037 (R1 a: F1 from c. 1200): appanages of the Volhynian, Turov and Gorodno houses and Lithuanian-held seats; none held a grand-princely or royal title or other units as dependants for about 25 years (I6 F2–F3) (S219)',
            reason_zh='S217 C037（R1 a：约1200年起适用F1）：沃伦、图罗夫与戈罗德诺诸王室之分封领及立陶宛所据之封地；均无大公或国王称号，亦未以其他单位为附庸约25年（I6 F2—F3）（S219）'),
       dict(name_en='Junior principalities of the Chernigov and Smolensk lands after c. 1200 (Novgorod-Seversky, Kursk, Putivl, Rylsk, Trubchevsk, the Upper Oka principalities, Bryansk under the Smolensk princes; Toropets, Vyazma, Mstislavl, Dorogobuzh)',
            name_zh='约1200年后切尔尼戈夫与斯摩棱斯克土地诸小公国（北诺夫哥罗德、库尔斯克、普季夫利、雷利斯克、特鲁布切夫斯克、上奥卡诸公国、斯摩棱斯克诸王公治下之布良斯克；托罗佩茨、维亚济马、姆斯季斯拉夫尔、多罗戈布日）',
            start=1200, end=1504, outcome='filter', related_polity_id=CHE, source='enwiki;ruwiki',
            reason_en='S217 C038 (R1 a): about 40 appanages, many passing between Lithuania and Moscow in the 15th century; Bryansk was the seat of the grand princes of Chernigov to c. 1300 (P00463, D4 a) and under Smolensk princes c. 1300–1356 held neither the grand-princely title (ruwiki) nor other princes as dependants (S219)',
            reason_zh='S217 C038（R1 a）：约40个分封领，其中多数于15世纪在立陶宛与莫斯科之间易手；布良斯克至约1300年为切尔尼戈夫大公之驻地（P00463，D4 a），约1300—1356年斯摩棱斯克诸王公治下既无大公称号（俄文维基）亦无附庸王公（S219）'),
       dict(name_en='Kiev under the Golden Horde and Lithuania', name_zh='金帐汗国与立陶宛治下之基辅', start=1240, end=1471, outcome='i5_v1', related_polity_id=KIE, source='enwiki',
            reason_en='After Batu\'s conquest the khan granted Kiev to the princes of Vladimir (Yaroslav 1243, Alexander Nevsky 1249), who ruled it through governors; Leo of Galicia, obscure Olgovichi princes under the Horde\'s baskaks, the Gediminid appointees from 1321 and Algirdas\' son Vladimir (1362) followed, until the Kiev Voivodeship (1471): no succession of its own (S219)',
            reason_zh='拔都征服后可汗以基辅授弗拉基米尔诸王公（雅罗斯拉夫1243年、亚历山大·涅夫斯基1249年），彼等经总督治之；其后为加利西亚之列奥、金帐汗国巴思哈治下之无名奥列格系王公、1321年起格迪米纳斯家所立之人及阿尔吉尔达斯之子弗拉基米尔（1362年），至改设基辅省（1471年）：无自主继承（S219）')]
for r in REC:
    d.add_exclusion(region_id=EE, start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the occupied years here (Halych 1188–1189 under a year; Smolensk 1395–1401
#     under Lithuania; Galicia-Volhynia's lost Halych 1206–1238 within Hungary and rival Rus' princes) fall in polities of the data or are under a year.

# ------------------------------------------------------------------ 9. relations
d.delete_relation(VOL, KR, 'split_from', '', reason='Volhynia starts in 1154, after Kievan Rus\' (ended 1132): it split from the Principality of Kiev (S219)', source=W)
d.delete_relation(GAL, KR, 'split_from', '1124', reason='start moved to c. 1084 (D1 a) (S219)', source=W)
d.delete_relation(CHE, GH, 'vassal_of', '1260', reason='re-dated to the new end c. 1300 (D4 a) (S219)', source=W)
d.delete_relation(CHE, LITH, 'merged_into', '1362', reason='Chernigov ends c. 1300 (D4 a); Lithuania took Bryansk in 1356 from Smolensk princes (S219)', source=W)
d.delete_relation(GVO, GH, 'vassal_of', '1260', reason='re-dated with the Mongol Empire before 1260 (S219)', source=W)
REL = [(VOL, KIE, 'split_from', 1154, '', 'Iziaslav II\'s line kept Volodymyr against Kiev after his death.', '伊贾斯拉夫二世一系于其卒后据弗拉基米尔以抗基辅。', 'probable'),
       (GAL, KR, 'split_from', 1084, '', 'The Rostislavichi settled in the Cherven towns and held them against Kiev.', '罗斯季斯拉夫系定居切尔文诸城，据之以抗基辅。', 'probable'),
       (TUR, KIE, 'split_from', 1157, '', 'Yury Yaroslavich wrested Turov from Kiev\'s control.', '尤里·雅罗斯拉维奇使图罗夫脱离基辅控制。', 'probable'),
       (KIE, MONG, 'merged_into', 1240, '', 'Taken by Batu.', '为拔都所取。', 'probable'),
       (CHE, MONG, 'vassal_of', 1243, 1260, 'Tribute and the khan\'s patent (yarlyk) after the Mongol conquest.', '蒙古征服后之贡赋与可汗之敕令（雅尔雷克）。', 'probable'),
       (CHE, GH, 'vassal_of', 1260, 1300, 'Tribute and the khan\'s patent (yarlyk); Bryansk in Nogai\'s sphere.', '贡赋与可汗之敕令（雅尔雷克）；布良斯克属那海势力范围。', 'probable'),
       (SMO, GH, 'vassal_of', 1274, 1386, 'Gleb Rostislavich\'s submission and tribute to the Horde.', '格列布·罗斯季斯拉维奇臣服金帐汗国并纳贡。', 'probable'),
       (SMO, LITH, 'vassal_of', 1386, 1395, 'Lithuania confirmed Sviatoslav\'s sons after the Vikhra.', '维赫拉河之战后立陶宛确认斯维亚托斯拉夫诸子。', 'disputed'),
       (GVO, MONG, 'vassal_of', 1246, 1260, 'Daniel\'s submission to Batu (1245–1246).', '达尼尔臣服拔都（1245—1246年）。', 'probable'),
       (GVO, GH, 'vassal_of', 1260, 1349, 'Tribute and the khan\'s patent; Burundai forced Daniel to raze his forts (1259).', '贡赋与可汗之敕令；布伦代迫达尼尔拆毁城堡（1259年）。', 'probable'),
       (GVO, POLA, 'merged_into', 1349, '', 'Halych and Lviv taken by Casimir III; Volhynia went to Lubart.', '哈利奇与利沃夫为卡齐米日三世所取；沃伦归柳巴尔塔斯。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(KIE, 'Principality of Kiev', 'same', 'Q1483430', 'Snapshots 1056–1240 (78.1–147.7 thousand km²); the data has 1132–1240 (date_check: Cliopatria starts in 1056, inside Kievan Rus\')', '快照1056—1240年（78.1至147.7千平方公里）；本数据为1132—1240年（date_check：Cliopatria始于1056年，时属基辅罗斯）')
CW(CHE, 'Principality of Chernigov', 'same', 'Q1322662', 'Snapshots 1056–1240 (200.7–265.8 thousand km²); the data has 1097–c. 1300 (date_check: Cliopatria starts in 1056 and has no layer after 1240)', '快照1056—1240年（200.7至265.8千平方公里）；本数据为1097—约1300年（date_check：Cliopatria始于1056年，1240年后无图层）')
CW(SMO, 'Principality of Smolensk', 'same', 'Q1483495', 'Snapshots 1056–1240 and 1294–1406 (74.5–151.0 thousand km²); the data has 1125–1395 and 1401–1404 (date_check: Cliopatria starts in 1056 and draws no gap)', '快照1056—1240年与1294—1406年（74.5至151.0千平方公里）；本数据为1125—1395年与1401—1404年（date_check：Cliopatria始于1056年，未绘中断）')
CW(VOL, 'Principality of Volhynia', 'same', 'Q680472', 'Snapshots 1056–1201 (82.4 thousand km²); the data has 1154–1199 (date_check: Cliopatria starts in 1056)', '快照1056—1201年（82.4千平方公里）；本数据为1154—1199年（date_check：Cliopatria始于1056年）')
CW(GAL, 'Principality of Halych', 'same', 'Q3403551', 'Snapshots 1147–1201 (106.2–106.3 thousand km²); the data has c. 1084–1199 with the Peremyshl phase (D1 a)', '快照1147—1201年（106.2至106.3千平方公里）；本数据为约1084—1199年，含佩列梅什利阶段（D1 a）')
CW(GAL, 'Principality of Peremyshl', 'contains', 'Q4350658', 'Snapshots 1056–1146 (48.6–62.4 thousand km²): the senior seat of the Rostislavichi, the first phase of Galicia (D1 a; date_check: Cliopatria starts in 1056)', '快照1056—1146年（48.6至62.4千平方公里）：罗斯季斯拉夫系之长位，加利西亚之第一阶段（D1 a；date_check：Cliopatria始于1056年）')
CW(GAL, 'Principality of Terebovlia', 'contains', 'Q680530', 'Snapshots 1085–1146 (13.4–57.4 thousand km²): Vasilko\'s appanage within the Rostislavichi\'s land (recorded)', '快照1085—1146年（13.4至57.4千平方公里）：罗斯季斯拉夫系土地内瓦西尔科之分封领（另行记录）')
CW(GVO, 'Principality of Galicia-Volhynia', 'same', 'Q239502', 'Snapshots 1202–1240 (188.3–188.4 thousand km²)', '快照1202—1240年（188.3至188.4千平方公里）')
CW(GVO, 'Galicia-Volhynia', 'same', 'Q239502', 'Snapshots 1294–1351 (82.9–132.4 thousand km²); the data ends in 1349 (date_check: +2)', '快照1294—1351年（82.9至132.4千平方公里）；本数据止于1349年（date_check：+2）')
CW(GVO, 'Halych-Volhynia occupation', 'part', 'Q239502', 'Cliopatria\'s wider layer 1056–1240 (277.3–452.5 thousand km²) carrying the kingdom\'s QID; the data\'s years 1199–1240 lie in it (S217 C027; date_check)', 'Cliopatria 1056—1240年之较大图层（277.3至452.5千平方公里），带本王国之QID；本数据1199—1240年位于其中（S217 C027；date_check）')
CW(TUR, 'Principality of Turov and Pinsk', 'same', 'Q671362', 'Snapshots 1188–1240 (69.4 thousand km²); the data has 1157–1196 (date_check: Cliopatria continues after the R1 filter year)', '快照1188—1240年（69.4千平方公里）；本数据为1157—1196年（date_check：Cliopatria延续至R1筛选年以后）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #11 Kievan-age comparators
#     in G05/G06 (Georgia, Shirvan), #20 Roman Empire for the upper bound; Kievan Rus' (S218) for the regional scale.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Church and monastic charity only.', '仅有教会与修道院之慈善。')
GV_C = g('C', 'Prince, boyars and veche; seats changed hands often.', '王公、贵族与市民会议；诸位屡易其主。')
RT = {}
RT[KIE] = [CC(g('B', 'Kiev among Europe\'s largest cities; Dnieper trade.', '基辅为欧洲最大城市之一；第聂伯河贸易。'), g('C', 'Rival princes fought for the throne.', '诸王公争夺宝座。'), g('B', 'The Kievan Chronicle; churches and icons.', '基辅编年史；教堂与圣像。'), TC, GV_C, SC),
           CC(g('B', 'Trade and crafts still prosperous.', '贸易与手工业依旧繁荣。'), g('C', 'Throne seized by force again and again.', '宝座屡被武力夺取。'), g('B', 'Metropolitan see; Kliment Smoliatich.', '都主教座；克利缅特·斯莫利亚季奇。'), TC,
              g('D', 'Over twenty changes of prince in 23 years.', '23年间王公更替逾二十次。'), SC),
           CC(g('C', 'Trade shifting away after the sack.', '劫掠后贸易外移。'), g('B', 'Joint campaigns against the Cumans (1184).', '联合讨伐库曼人（1184年）。'), g('B', 'The Lay of Igor\'s Campaign era; St Cyril\'s.', '《伊戈尔远征记》时代；圣基里尔修道院。'), TC,
              g('C', 'The duumvirate brought some stability.', '双头共治带来一定稳定。'), SC),
           CC(g('C', 'Sacked twice; trade declining.', '两遭劫掠；贸易衰退。'), g('D', 'Defeated at the Kalka; fell to Batu.', '败于卡尔卡河；亡于拔都。'), g('C', 'The Kiev Caves Patericon.', '《基辅洞窟修道院圣徒传》。'), TC,
              g('D', 'Princes installed by outside powers.', '王公由外部势力所立。'), SC)]
RT[CHE] = [CC(g('B', 'Desna and Seim trade; Chernigov a large city.', '杰斯纳河与塞姆河贸易；切尔尼戈夫为大城。'), g('C', 'Wars for patrimony with Monomakh\'s line.', '与莫诺马赫一系争世袭领地之战。'), g('B', 'Transfiguration Cathedral; Abbot Daniel\'s pilgrimage.', '主显圣容大教堂；修道院长达尼尔之朝圣。'), TC,
              g('C', 'Head of the house over the appanages.', '家族之长统辖诸分封领。'), SC),
           CC(g('B', 'A wealthy land with many towns.', '城镇众多之富庶土地。'), g('C', 'Repeated wars for Kiev.', '屡争基辅之战。'), g('C', 'Churches of the Olgovichi.', '奥列格系之教堂。'), TC, g('C', 'Davydovichi and Olgovichi alternated.', '达维多维奇系与奥列格系交替。'), SC),
           CC(g('B', 'Trade with the steppe and Kiev.', '与草原及基辅之贸易。'), g('C', 'Igor\'s defeat on the Kayala (1185).', '伊戈尔败于卡亚拉河（1185年）。'), g('A', 'The Lay of Igor\'s Campaign.', '《伊戈尔远征记》。'), TC,
              g('B', 'Cohesive Olgovichi under one head.', '奥列格系团结于一长之下。'), SC),
           CC(g('B', 'Still among the richest Rus\' lands.', '仍为罗斯最富庶之地之一。'), g('C', 'Wars for Kiev, Halych and Novgorod; the Kalka.', '争基辅、哈利奇与诺夫哥罗德之战；卡尔卡河之战。'), g('B', 'Church of Good Friday (Pyatnytska).', '受难星期五教堂（皮亚特尼茨卡）。'), TC, g('C', 'Michael\'s ambitious rule.', '米哈伊尔之雄心统治。'), SC),
           CC(g('D', 'Chernigov ruined; Bryansk a small centre.', '切尔尼戈夫残破；布良斯克为小中心。'), g('C', 'Repelled Lithuania (1263).', '击退立陶宛（1263年）。'), le('C', 'saints\' lives of Michael and Oleg.', '米哈伊尔与奥列格之圣徒传。'), TC,
              g('D', 'Titular rule under baskaks.', '巴思哈监视下之名义统治。'), SC)]
RT[SMO] = [CC(g('B', 'Dnieper–Dvina portage trade.', '第聂伯河—德维纳河陆运贸易。'), g('C', 'Rostislav won Kiev.', '罗斯季斯拉夫夺得基辅。'), g('B', 'Bishopric and stone churches.', '主教区与石砌教堂。'), TC,
              g('B', 'Rostislav\'s charter organised the see\'s revenue.', '罗斯季斯拉夫之特许状规定主教区收入。'), SC),
           CC(g('B', 'Treaty trade with Riga and Gotland.', '与里加及哥得兰之条约贸易。'), g('C', 'Princes fought for Kiev and Polotsk.', '王公争基辅与波洛茨克。'), g('B', 'Smolensk school of architecture.', '斯摩棱斯克建筑学派。'), TC, g('C', 'Princes and a strong veche.', '王公与强势市民会议。'), SC),
           CC(g('C', 'Trade continued under the Horde.', '金帐汗国治下贸易延续。'), g('C', 'Avoided conquest; joined Horde campaigns.', '免于征服；参与金帐汗国出征。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('C', 'Grand princes under the khan.', '可汗治下之大公。'), SC),
           CC(g('C', 'Trade squeezed by Lithuania.', '贸易受立陶宛挤压。'), g('D', 'Lost lands to Algirdas; defeated on the Vikhra.', '失地于阿尔吉尔达斯；败于维赫拉河。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('C', 'Balanced between Moscow and Lithuania.', '周旋于莫斯科与立陶宛之间。'), SC),
           CC(g('C', 'A reduced land.', '缩小之土地。'), g('D', 'Fell to Vytautas.', '亡于维陶塔斯。'), le('C', 'no new record.', '无新记载。'), TC, g('D', 'Boyars opened the gates.', '贵族开城迎敌。'), SC)]
RT[VOL] = [CC(g('C', 'Farming and Bug river trade.', '农耕与布格河贸易。'), g('C', 'Held the land against Kiev.', '据其地以抗基辅。'), g('C', 'Cathedral of the Dormition (1160).', '圣母安息大教堂（1160年）。'), TC, g('C', 'Prince over his brothers\' appanages.', '王公统辖其诸弟之分封领。'), SC),
           CC(g('C', 'Farming and trade with Poland.', '农耕与对波兰之贸易。'), g('B', 'Roman\'s wars with the Poles and Lithuanians.', '罗曼与波兰人及立陶宛人之战。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('B', 'Roman curbed the boyars.', '罗曼抑制贵族。'), SC)]
RT[GAL] = [CC(g('C', 'Salt and Dniester trade.', '盐与德涅斯特河贸易。'), g('B', 'Beat Kiev and Hungary (1099).', '击败基辅与匈牙利（1099年）。'), le('C', 'the blinding of Vasilko in the chronicle.', '编年史所载瓦西尔科被刺瞎。'), TC, g('C', 'Brothers sharing one land.', '兄弟共领一地。'), SC),
           CC(g('B', 'Salt trade; Halych a rich capital.', '盐业贸易；哈利奇为富都。'), g('B', 'Osmomysl extended rule to the Danube.', '奥斯莫梅斯尔拓地至多瑙河。'), g('B', 'Halych Gospel; St Panteleimon\'s.', '哈利奇福音书；圣潘捷列伊蒙教堂。'), TC, g('C', 'Strong prince, assertive boyars.', '强势王公，强硬贵族。'), SC),
           CC(g('C', 'Salt trade continued.', '盐业贸易延续。'), g('D', 'Lost Halych briefly to Hungary.', '短暂失哈利奇于匈牙利。'), le('C', 'no new record.', '无新记载。'), TC, g('D', 'Boyars deposed princes.', '贵族废立王公。'), SC)]
RT[GVO] = [CC(g('B', 'Two rich lands united.', '两富庶之地合一。'), g('B', 'Roman\'s campaigns; control of Kiev.', '罗曼之征伐；控制基辅。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('B', 'Roman curbed the boyars.', '罗曼抑制贵族。'), SC),
           CC(g('C', 'Lands ravaged by war.', '土地遭战乱蹂躏。'), g('C', 'Long wars for Halych.', '长期之哈利奇争夺战。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('D', 'Boyars, Hungary and Poland disposed of Halych.', '贵族、匈牙利与波兰支配哈利奇。'), SC),
           CC(g('B', 'New towns: Lviv, Kholm; German settlers.', '新城：利沃夫、霍尔姆；德意志移民。'), g('B', 'Won at Yaroslav (1245); fought the Yotvingians.', '雅罗斯拉夫之战获胜（1245年）；讨伐约特温吉亚人。'), g('B', 'The Galician–Volhynian Chronicle.', '加利西亚—沃伦编年史。'), TC,
              g('B', 'Daniel\'s royal title and papal diplomacy.', '达尼尔之王号与教廷外交。'), SC),
           CC(g('B', 'Lviv a trading city.', '利沃夫为商城。'), g('C', 'Joined the Horde\'s campaigns into Poland.', '参与金帐汗国侵入波兰之征。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('C', 'Realm shared among princes of the house.', '国土由王室诸王公分领。'), SC),
           CC(g('C', 'Trade continued in Lviv.', '利沃夫之贸易延续。'), g('D', 'Lost Halych to Poland.', '失哈利奇于波兰。'), g('C', 'Latin charters of Bolesław-Yury.', '博莱斯瓦夫—尤里之拉丁文特许状。'), TC, g('D', 'Interregnum and boyar rule.', '空位与贵族统治。'), SC)]
RT[TUR] = [CC(g('C', 'Forest, fishing and Pripyat trade.', '林业、渔业与普里皮亚季河贸易。'), g('C', 'Withstood two Kievan sieges.', '抵御基辅两次围攻。'), g('C', 'Cyril of Turov, bishop and writer.', '图罗夫的基里尔，主教与作家。'), TC, g('C', 'One prince\'s rule.', '一王公之统治。'), SC),
           CC(g('C', 'Pripyat trade.', '普里皮亚季河贸易。'), g('C', 'Sons fought in the princes\' wars.', '诸子参与诸王公之战。'), g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。'), TC, g('C', 'Senior seat over brothers\' appanages.', '长位统辖诸弟之分封领。'), SC)]
RSRC = {KIE: W + ';' + EOU_KYI, CHE: WR + ';' + EOU_CHE, SMO: RW, VOL: WR + ';' + EOU_GV, GAL: WR + ';' + EOU_GAL, GVO: WR + ';' + EOU_GV, TUR: RW + ';' + EOU_TUR}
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
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
