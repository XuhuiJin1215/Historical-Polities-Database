"""S220 — S3-G07-B3: the Rus' principalities of the north and north-east (East Europe, third batch).
Legacy polities checked, re-phased and sourced: the Principality of Vladimir-Suzdal (P00516), the Principality of Ryazan (P00520), the Novgorod
Republic (P00525), the Principality of Tver (P00589), the Principality of Nizhny Novgorod-Suzdal (P00643), the Pskov Republic (P00651).
Tests (S217 screening, R1 a): Murom (C029, D1), Vyatka (C036, D8), Great Perm (C053, D8).
Recorded: Murom after 1161 (i5_v3), the north-eastern and Ryazan appanages after c. 1200 (filter, C041), Vyatka (i4), Great Perm (i5_v1), Pskov under
Novgorod before 1348 (D5), the grand principality of Vladimir under the Moscow princes 1331–1389, the later Suzdal restorations (defer).
APPLIED 2026-11-19 (D1–D8 a; Xuhui). Report notes/sessions/2026-11-19-S220-G07-B3.md. Template: changes/S219_G07_B2.py.
East Europe Rules R1–R6 a (standards v1.52): R1 a (Rus' principalities tested singly before c. 1200, F1 from c. 1200 with the grand-princely or royal title + F3).

W11 (revised S199): decided D1–D8 a (all as written).
Decisions (see the report):
  D1 Ryazan's start and Murom (C029): 'a' Ryazan from 1127 with the Murom-Ryazan land (senior seat at Murom, moving to Ryazan in the 1150s) as its first phase;
     Murom under its own line after 1161 recorded i5_v3 (it fought only in Vladimir's wars) | 'b' Murom a polity of its own 1127–c. 1200 and Ryazan from 1153 |
     'c' the legacy start 1129, Murom recorded.
  D2 Ryazan 1456–1464: 'a' a dependency gap (Vasily II's governors ruled Ryazan and conducted its affairs while the heir grew up in Moscow) | 'b' no gap
     (guardianship by the last prince's testament; Vasily Ivanovich counted from 1456).
  D3 Rulers of Novgorod and Pskov: 'a' oligarchic republics (gov.rep.oligarchic); the princes listed as heads of state (the contractual "figurehead" prince) |
     'b' monarchies with the princes as monarchs (legacy) | 'c' the posadniks as chief magistrates.
  D4 Novgorod's end: 'a' 1478 (Ivan III abolished the veche and the posadnik; the Yazhelbitsy limits of 1456 were not held in practice: the Lithuanian
     treaty of 1470–1471) | 'b' 1471 (Shelon and the Korostyn peace) | 'c' 1456 (Yazhelbitsy gave Moscow Novgorod's foreign relations: the R2 a reading).
  D5 Pskov's start: 'a' 1348 (the Treaty of Bolotovo; Pskov under Novgorod before, recorded) | 'b' 1266 (Dovmont: de facto independence) | 'c' 1137 (Yanin:
     no sign of dependence on Novgorod after the expelled Vsevolod was invited).
  D6 Pskov 1399–1510: 'a' continues under Moscow's overlordship; Moscow's governor-princes (namestniki) are not listed as rulers (A.3) | 'b' continues, the
     governor-princes listed as heads of state | 'c' ends in 1399.
  D7 Nizhny Novgorod-Suzdal restoration: 'a' a second span 1411–1414 (Daniil Borisovich, Lyskovo 1411, the khan's patent 1412) | 'b' no second span (Nominal end only).
  D8 Vyatka (C036) and Great Perm (C053): 'a' both recorded: Vyatka i4 (no record of its own government before 1374; an appanage of the Galich princes
     1403–1459), Great Perm i5_v1 (its princes appointed by Moscow from 1451) | 'b' Vyatka added for 1374–1403.

Run from the repo root:  python changes/S220_G07_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S220')
DATE = '2026-11-19'
W = 'enwiki'
R_ = 'ruwiki'
WR = 'enwiki;ruwiki'
RW = 'ruwiki;enwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
VSU, RYA, NOV, TVE, NNS, PSK = 'P00516', 'P00520', 'P00525', 'P00589', 'P00643', 'P00651'
LEG = [VSU, RYA, NOV, TVE, NNS, PSK]
KR, KIE, CHE, MONG, GH, LITH, MOS, SWE = 'P00358', 'P00523', 'P00463', 'P00561', 'P00573', 'P00584', 'P00600', 'P00432'
TAG = ('S3-G07-B3 (S220): ', 'S3-G07-B3（S220）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

BRIT_SUZ, BRIT_TVE, BRIT_PSK, ERH_NOV, EBS_NOV, SPB_RYA, VLE_RYA, BRE_NNS, RUB_PRM = (
    'brit_suzdal', 'brit_tver_principality', 'brit_pskov', 'erh_novgorod_great', 'ebsco_muscovite_conquest_novgorod', 'spbu_anna_vasilievna',
    'vle_riazan', 'bre_daniil_borisovich', 'rub_perm_history')
for args in [
        (BRIT_SUZ, 'Encyclopaedia Britannica, "Suzdal" (medieval principality; read through search extracts)', 'https://www.britannica.com/place/Suzdal', DATE,
         'Search extracts: Suzdal Principality, 1125–1363; Konstantin Vasilyevich (1332–55) attempted to rebuild the area of Suzdal and Nizhny Novgorod, which the khan '
         'had made into a new grand duchy (c. 1342); his son Dmitry was briefly grand prince of Vladimir (1359–62); in 1392 Vasily I of Moscow annexed the Suzdal–Nizhny Novgorod region.'),
        (BRIT_TVE, 'Encyclopaedia Britannica, "Tver" (historical principality; read through search extracts)', 'https://britannica.com/place/Tver-historical-principality-Russia', DATE,
         'Search extracts: descendants of Prince Yaroslav Yaroslavich (brother of Alexander Nevsky) founded the principality in 1246; in 1485 Ivan III annexed it, its last prince '
         'Michael III Borisovich (1461–85) having allied himself with Casimir IV and been forced to flee.'),
        (BRIT_PSK, 'Encyclopaedia Britannica, "Pskov" (read through a search extract)', 'https://www.britannica.com/place/Pskov-Russia', DATE,
         'Search extract: in 1348 Pskov achieved full independence as a republic, but in 1510 it was annexed by Moscow.'),
        (ERH_NOV, 'Encyclopedia of Russian History (2004), "Novgorod the Great" (encyclopedia.com; read through a search extract)',
         'https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/novgorod-great', DATE,
         'Search extract: a city-state existing from the mid-tenth century to its annexation by Muscovy in 1478; the Treaty of Yazhelbitsy (1456) curtailed its autonomy, '
         'particularly in foreign affairs; when Novgorod nevertheless sought closer relations with Lithuania in 1470–1471, Ivan III defeated it at the Shelon (1471); in 1478 he '
         'removed the veche bell and replaced its officials with his governors.'),
        (EBS_NOV, 'Halfond, I., "Muscovite Conquest of Novgorod", EBSCO Research Starters (2022; read through a search extract)',
         'https://www.ebsco.com/research-starters/history/muscovite-conquest-novgorod', DATE,
         'Search extract: in 1456 Vasily II used force to impose on Novgorod the Treaty of Iazhelbitsy, which gave Moscow effective control over Novgorod\'s foreign policy; '
         'in 1478 Ivan III besieged Novgorod, which surrendered without a fight.'),
        (SPB_RYA, '"Anna Vasilievna", Medieval Princesses database, St Petersburg State University (read through a search extract)',
         'https://medieval-princesses.spbu.ru/en/articles/anna-vasilievna', DATE,
         'Search extract: Vasily Ivanovich of Ryazan spent about eight years in Moscow, entrusted at the age of eight to Vasily II by the dying Ivan Fedorovich; during his '
         'childhood Ryazan was ruled by governors sent from Moscow; at fifteen he was released to Ryazan, and in 1464 he married Anna.'),
        (VLE_RYA, 'Visuotinė lietuvių enciklopedija, "Riazanės kunigaikštystė" (read through a search extract)', 'https://www.vle.lt/straipsnis/riazanes-kunigaikstyste/', DATE,
         'Search extract: a principality from 1129, when it separated from the Chernigov principality; its capital Ryazan (Old Ryazan) and from the mid-14th century Pereyaslavl '
         'Ryazansky; in 1427 Ivan Fyodorovich recognised Vytautas\' seniority; annexed to Moscow in 1521.'),
        (BRE_NNS, 'Great Russian Encyclopedia, "Даниил Борисович" (bigenc.ru; read through a search extract)', 'https://bigenc.ru/c/daniil-borisovich-2e3531', DATE,
         'Search extract: on 15 January 1411 Daniil Borisovich with his brother Ivan and the princes of Bulgar, Jukotin and the Mordvins defeated the Muscovite army of Peter '
         'Dmitrievich at Lyskovo; in 1412 he secured the success with a patent from the new khan Jalal ad-Din, and Vasily I had to recognise it.'),
        (RUB_PRM, 'Ruhr-Universität Bochum, Lotman Institute, "Regional history" of Perm (read through a search extract)', 'https://www.ruhr-uni-bochum.de/lilab/Landeskunde/perm/permges_e.htm', DATE,
         'Search extract: in 1472 Ivan III ordered a military campaign aimed at the upper Kama, solidifying Moscow\'s territorial claims.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(),
               note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; Old Ryazan from the ruwiki API, 2026-11-19)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, src, nen, nzh in [
        ('place.suzdal', 'Suzdal', '苏兹达尔', 'Suzdal, Russia', '俄罗斯苏兹达尔', 'RUS', '56.417', '40.45', 'Q15757', W,
         'Capital of Yuri Dolgoruky\'s principality (1125–1157) and of the Suzdal princes', '尤里·多尔戈鲁基公国之都（1125—1157年）及苏兹达尔诸王公之驻地'),
        ('place.murom', 'Murom', '穆罗姆', 'Murom, Russia', '俄罗斯穆罗姆', 'RUS', '55.567', '42.033', 'Q162677', W,
         'Senior seat of the Murom-Ryazan land (1127–1150s)', '穆罗姆—梁赞土地之长位（1127年—1150年代）'),
        ('place.staraya_ryazan', 'Old Ryazan', '旧梁赞', 'Staraya Ryazan (ruins), Spassky District, Russia', '俄罗斯斯帕斯克区旧梁赞（遗址）', 'RUS', '54.397', '40.428', 'Q4439776', R_,
         'Capital of the Ryazan princes until Batu\'s sack (1237)', '至拔都劫掠（1237年）为梁赞诸王公之都')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=src, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.vladimir', '56.129', '40.406', 'Q2684'), ('place.novgorod', '58.55', '31.267', 'Q2235'), ('place.tver', '56.863', '35.924', 'Q2288'),
                            ('place.pskov', '57.817', '28.333', 'Q2214'), ('place.ryazan', '54.63', '39.743', 'Q2746'), ('place.nizhny_novgorod', '56.327', '44.008', 'Q891')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S220)')
d.add_term('titles', id='title.veche_prince', en='Prince', zh='王公', gender='n', source=W, rank_note='',
           note_en='The contractual prince of the veche republics of Novgorod and Pskov, invited by the veche as head of state and army commander (an office: A.4, gender-neutral; D3 a)',
           note_zh='诺夫哥罗德与普斯科夫市民大会共和国依契约所迎立之王公，为国家元首与统军者（官职：A.4，不分性别；D3 a）')
d.set_term('places', 'place.ryazan', note_en='Pereyaslavl-Ryazansky, the seat of the Ryazan princes after 1237 (renamed Ryazan in 1778)',
           note_zh='佩列亚斯拉夫尔—梁赞斯基，1237年后梁赞诸王公之驻地（1778年更名梁赞）', source=W, reason='the medieval name (S220)')

# ------------------------------------------------------------------ 1. legacy polities: fields, spans and re-phasing
# --- Principality of Vladimir-Suzdal (P00516)
d.set_polity(VSU, enwiki='Vladimir-Suzdal', wikidata='Q83546', present_day_codes='RUS', founder_en='Yuri Dolgoruky', founder_zh='尤里·多尔戈鲁基', source=W)
VS_EN = ('The principality of the Yurievichi, the descendants of Yuri Dolgoruky, in the land beyond the forests between the Volga and the Oka. Starts in 1125, when Yuri moved '
         'his seat from Rostov to Suzdal on Monomakh\'s death and ruled a principality that had become virtually independent (enwiki; Britannica dates the Suzdal principality from '
         '1125; ruwiki dates Yuri in Rostov from 1113). Andrei Bogolyubsky moved the capital to Vladimir (1157), sacked Kiev (1169) and stayed in Vladimir; Vsevolod the Big Nest (1176–1212) '
         'was the first styled grand prince (1186) and held Ryazan and Murom as dependants. The Mongols took Vladimir and killed Yuri II on the Sit (1238); the khans then granted the '
         'grand principality by patent (yarlyk) among the Vsevolodovichi, and after Alexander Nevsky (d. 1263) its holders ruled it from their own appanages (Tver, Pereslavl, Gorodets, '
         'Moscow): a throne without a line of its own, so a prince of another line taking it is an internal takeover (the Kiev reading, S219). Ends in 1331: after the Tver rising (1327) the '
         'khan divided the grand principality between Alexander of Suzdal and Ivan Kalita of Moscow, and on Alexander\'s death Ivan held it alone, from then on with the Moscow princes '
         '(Dmitry of Suzdal 1359/1360–1363 excepted; recorded). Nominal end: 1389 (Dmitry Donskoy bequeathed it to his son as his patrimony). '
         + T_A[0] + 'the 1150s–1170s (the Suzdalian entries of the Laurentian Chronicle and Andrei\'s churches).')
VS_ZH = ('尤里系即尤里·多尔戈鲁基后裔之公国，据伏尔加河与奥卡河之间“林外之地”。以1125年为始：是年莫诺马赫卒，尤里移驻地自罗斯托夫至苏兹达尔，所治公国已成事实上之独立国（英文维基；大英百科定苏兹达尔公国始于1125年；'
         '俄文维基定尤里据罗斯托夫始于1113年）。安德烈·博戈柳布斯基迁都弗拉基米尔（1157年），劫掠基辅（1169年）而仍居弗拉基米尔；大窝弗谢沃洛德（1176—1212年）首称大公（1186年），并以梁赞与穆罗姆为附庸。'
         '蒙古人取弗拉基米尔，杀尤里二世于锡季河（1238年）；其后可汗以敕书（雅尔雷克）在弗谢沃洛德系诸王公间授予大公国，亚历山大·涅夫斯基（卒于1263年）之后其据有者自其分封领（特维尔、佩列斯拉夫尔、戈罗杰茨、莫斯科）治之：'
         '此为无自身世系之宝座，他系王公据之为内部夺位（基辅解读，S219）。1331年终：特维尔起义（1327年）后可汗将大公国分予苏兹达尔之亚历山大与莫斯科之伊万·卡利塔，亚历山大卒后伊万独据之，自此归莫斯科诸公'
         '（苏兹达尔之德米特里1359/1360—1363年除外；另行记录）。名义终止：1389年（德米特里·顿斯科伊以之作为世袭领地传子）。' + T_A[1] + '1150—1170年代（拉夫连季编年史之苏兹达尔条目与安德烈所建教堂）。')
SPN(VSU, 1, WR + ';' + BRIT_SUZ, VS_EN, VS_ZH, start=1125, end=1331, start_precision='exact', end_precision='exact', certainty='probable')
rp(VSU, [P(1125, 1157, 'Yuri Dolgoruky', '尤里·多尔戈鲁基',
           'From Yuri\'s move to Suzdal (1125): the foundation of Moscow and Yuriev, his wars for Kiev (1149–1151, 1155–1157), until his death in Kiev (1157).',
           '自尤里移驻苏兹达尔（1125年）起：建莫斯科与尤里耶夫，其争基辅之战（1149—1151、1155—1157年），至其卒于基辅（1157年）止。'),
         P(1157, 1176, 'Andrei Bogolyubsky', '安德烈·博戈柳布斯基',
           'From Andrei\'s accession and the move to Vladimir (1157): the sack of Kiev (1169), his murder (1174) and the succession war, until Vsevolod\'s victory (1176).',
           '自安德烈即位并迁都弗拉基米尔（1157年）起：劫掠基辅（1169年），其遇刺（1174年）与继承之战，至弗谢沃洛德获胜（1176年）止。'),
         P(1176, 1212, 'Vsevolod the Big Nest', '大窝弗谢沃洛德',
           'From Vsevolod\'s accession (1176): the grand-princely title (1186), Ryazan and Murom as dependants, the war on Ryazan (1207–1208), until his death (1212).',
           '自弗谢沃洛德即位（1176年）起：大公称号（1186年），以梁赞与穆罗姆为附庸，讨梁赞之战（1207—1208年），至其卒（1212年）止。'),
         P(1212, 1238, 'The sons of Vsevolod', '弗谢沃洛德诸子',
           'From Vsevolod\'s death (1212): Yuri II and Konstantin, Lipitsa (1216), Nizhny Novgorod founded (1221), until the Mongol conquest and Yuri\'s death on the Sit (1238).',
           '自弗谢沃洛德卒（1212年）起：尤里二世与康斯坦丁，利皮察之战（1216年），建下诺夫哥罗德（1221年），至蒙古征服与尤里死于锡季河（1238年）止。'),
         P(1238, 1263, 'Under the Horde: Yaroslav II and Alexander Nevsky', '金帐汗国治下：雅罗斯拉夫二世与亚历山大·涅夫斯基',
           'From the Mongol conquest (1238): the khans\' patents, Andrei II\'s revolt (1252), the census (1257–1259), until Alexander Nevsky\'s death (1263).',
           '自蒙古征服（1238年）起：可汗之敕书，安德烈二世之叛（1252年），户口清查（1257—1259年），至亚历山大·涅夫斯基卒（1263年）止。'),
         P(1263, 1304, 'The throne held from the appanages', '自分封领据有之宝座',
           'From Alexander\'s death (1263): Yaroslav of Tver and Vasily of Kostroma, the war of Dmitry and Andrei Alexandrovich with Tatar armies, until Andrei\'s death (1304).',
           '自亚历山大卒（1263年）起：特维尔之雅罗斯拉夫与科斯特罗马之瓦西里，德米特里与安德烈·亚历山德罗维奇借鞑靼军之争，至安德烈卒（1304年）止。'),
         P(1304, 1331, 'Tver against Moscow', '特维尔对莫斯科',
           'From Mikhail of Tver\'s patent (1304): the struggle with Yuri of Moscow, the Tver rising (1327) and the khan\'s division, until Alexander of Suzdal\'s death (1331).',
           '自特维尔之米哈伊尔得敕书（1304年）起：与莫斯科之尤里之争，特维尔起义（1327年）与可汗之分封，至苏兹达尔之亚历山大卒（1331年）止。')],
   src=WR + ';' + BRIT_SUZ)

# --- Principality of Ryazan (P00520; D1 a, D2 a)
d.set_polity(RYA, enwiki='Principality of Ryazan', wikidata='Q269109', present_day_codes='RUS', founder_en='Yaroslav Sviatoslavich', founder_zh='雅罗斯拉夫·斯维亚托斯拉维奇', source=W)
RY_EN = ('The principality of the descendants of Yaroslav Sviatoslavich on the middle Oka. Starts in 1127, when Vsevolod Olgovich drove his uncle Yaroslav from Chernigov and '
         'Yaroslav kept the Murom-Ryazan land, which became a separate principality (enwiki "Principality of Murom"; ruwiki; the Lithuanian encyclopaedia dates the separation 1129). '
         'His sons held Murom, the senior seat, and Ryazan; Rostislav and then Vladimir Sviatoslavich moved the senior seat to Ryazan (1150s), and from 1161 Murom went its own way under '
         'Yuri Vladimirovich\'s line (recorded; D1 a). Gleb (1161–1177) and Roman (1177–1207) fought Vladimir and then served Vsevolod the Big Nest as dependants. Ends in 1207, when '
         'Vsevolod seized the Ryazan princes and installed his son Yaroslav and then his governors. '
         + T_A[0] + 'the 1140s (the Kievan and Suzdalian entries of the Hypatian and Laurentian chronicles).')
RY_ZH = ('奥卡河中游雅罗斯拉夫·斯维亚托斯拉维奇后裔之公国。以1127年为始：是年弗谢沃洛德·奥尔戈维奇逐其叔雅罗斯拉夫出切尔尼戈夫，雅罗斯拉夫保有穆罗姆—梁赞土地，遂成独立公国（英文维基“穆罗姆公国”；俄文维基；立陶宛百科全书定分离于1129年）。'
         '其诸子据长位穆罗姆与梁赞；罗斯季斯拉夫与其后之弗拉基米尔·斯维亚托斯拉维奇移长位于梁赞（1150年代），1161年起穆罗姆在尤里·弗拉基米罗维奇一系下自成一路（另行记录；D1 a）。'
         '格列布（1161—1177年）与罗曼（1177—1207年）先与弗拉基米尔交战，后作为附庸效力于大窝弗谢沃洛德。1207年终：弗谢沃洛德执梁赞诸王公，立其子雅罗斯拉夫，继而遣其总督。'
         + T_A[1] + '1140年代（伊帕季耶夫与拉夫连季编年史之基辅与苏兹达尔条目）。')
SPN(RYA, 1, RW + ';' + VLE_RYA, RY_EN, RY_ZH, start=1127, end=1207, start_precision='exact', end_precision='exact', certainty='probable')
d.add_gap(RYA, last_year=1456, resume_year=1464, source=W + ';' + SPB_RYA,
          reason_en='Vasily II\'s governors ruled Ryazan and conducted its affairs while the heir Vasily Ivanovich grew up in Moscow (1456–1464; D2 a)')
R2_EN = ('After a gap (1207–1212: Vsevolod III held the Ryazan princes captive and ruled Ryazan through his son Yaroslav and his governors; he burnt the city in 1208), the princes '
         'released on Vsevolod\'s death returned (1212) (§3.3: same house). Gleb Vladimirovich killed six of his kin at Isady (1217) and Ingvar drove him out. Batu took and burnt Old '
         'Ryazan (December 1237); the princes moved to Pereyaslavl-Ryazansky. Vassal of the Horde; its princes were styled grand princes from the 1250s (ruwiki) and fought Moscow for '
         'Kolomna and Lopasnya. Oleg Ivanovich (1350–1402) lost his throne after Moscow\'s victory at Skornishchevo (1371), regained it (1372) and kept between Mamai, Lithuania and '
         'Dmitry Donskoy; Ivan Fyodorovich recognised Vytautas\' seniority (1427). Ends in 1456, when the dying Ivan entrusted his son and his land to Vasily II, whose governors ruled it.')
R2_ZH = ('经中断（1207—1212年：弗谢沃洛德三世拘押梁赞诸王公，经其子雅罗斯拉夫与其总督治梁赞；1208年焚城）后，弗谢沃洛德卒，获释之诸王公复归（1212年）（§3.3：同一王室）。格列布·弗拉基米罗维奇于伊萨季杀其六位族人（1217年），'
         '英格瓦尔逐之。拔都攻取并焚毁旧梁赞（1237年12月）；诸王公移居佩列亚斯拉夫尔—梁赞斯基。为金帐汗国藩属；1250年代起其王公称大公（俄文维基），与莫斯科争科洛姆纳与洛帕斯尼亚。'
         '奥列格·伊万诺维奇（1350—1402年）失位复位（1371—1372年），周旋于马麦、立陶宛与德米特里·顿斯科伊之间；伊万·费奥多罗维奇承认维陶塔斯之长位（1427年）。'
         '1456年终：垂死之伊万以其子与其地托付瓦西里二世，由其总督治之。')
R3_EN = ('After a gap (1456–1464: Vasily II\'s and Ivan III\'s governors ruled Ryazan while Vasily Ivanovich, the heir, was raised at the Moscow court; Vasily II "conducted all of Ryazan\'s '
         'internal and external affairs", enwiki; D2 a), Ivan III let the sixteen-year-old Vasily return to his seat (1464), married to his sister Anna. Ryazan, allied to Moscow and '
         'formally independent longer than any other Rus\' principality, absorbed Pronsk (1483); Anna and then Agrafena governed for minors. Ends in 1521: Vasily III arrested Ivan V for '
         'dealing with the Crimean khan (1520), and on his flight to Lithuania annexed Ryazan.')
R3_ZH = ('经中断（1456—1464年：瓦西里二世与伊万三世之总督治梁赞，继承人瓦西里·伊万诺维奇养于莫斯科宫廷；瓦西里二世“主持梁赞一切内外事务”，英文维基；D2 a）后，伊万三世准十六岁之瓦西里归其位（1464年），并以其妹安娜妻之。'
         '梁赞与莫斯科结盟，形式上之独立较罗斯其他公国皆久，并吞并普龙斯克（1483年）；安娜与其后之阿格拉费娜为幼主理政。1521年终：瓦西里三世以伊万五世通克里米亚汗而拘之（1520年），伊万奔立陶宛，遂吞并梁赞。')
SPN(RYA, 2, RW + ';' + VLE_RYA, R2_EN, R2_ZH, tag=False, start_precision='exact', end_precision='exact', certainty='probable')
SPN(RYA, 3, WR + ';' + SPB_RYA + ';' + VLE_RYA, R3_EN, R3_ZH, tag=False, start_precision='exact', end_precision='exact', certainty='probable')
rp(RYA, [P(1127, 1161, 'The Murom-Ryazan land', '穆罗姆—梁赞土地',
           'From Yaroslav\'s return to Murom (1127): his sons at Murom and Ryazan, Suzdal\'s interventions (1146–1153), the senior seat moving to Ryazan, until Vladimir Sviatoslavich\'s death (1161).',
           '自雅罗斯拉夫返穆罗姆（1127年）起：其诸子据穆罗姆与梁赞，苏兹达尔之干预（1146—1153年），长位移至梁赞，至弗拉基米尔·斯维亚托斯拉维奇卒（1161年）止。'),
         P(1161, 1207, 'Gleb and Roman', '格列布与罗曼',
           'From Gleb\'s accession (1161): his wars with Vladimir and capture (1177), Roman as Vsevolod\'s dependant, until Vsevolod seized the princes (1207).',
           '自格列布即位（1161年）起：其与弗拉基米尔之战及被俘（1177年），罗曼为弗谢沃洛德之附庸，至弗谢沃洛德执诸王公（1207年）止。'),
         P(1212, 1237, 'The Igorevichi', '伊戈列维奇诸王公',
           'From the princes\' return (1212): the massacre at Isady (1217), Ingvar and Yuri, until Batu\'s sack of Old Ryazan (1237).',
           '自诸王公复归（1212年）起：伊萨季之屠（1217年），英格瓦尔与尤里，至拔都劫掠旧梁赞（1237年）止。'),
         P(1237, 1350, 'Ryazan under the Horde', '金帐汗国治下之梁赞',
           'From Batu\'s sack (1237): the move to Pereyaslavl-Ryazansky, princes killed at the Horde (1270, 1327), the loss of Kolomna to Moscow (1301), until Oleg Ivanovich\'s accession (1350).',
           '自拔都劫掠（1237年）起：移居佩列亚斯拉夫尔—梁赞斯基，王公死于汗廷（1270、1327年），失科洛姆纳于莫斯科（1301年），至奥列格·伊万诺维奇即位（1350年）止。'),
         P(1350, 1402, 'Oleg Ivanovich', '奥列格·伊万诺维奇',
           'From Oleg\'s accession (1350): Skornishchevo (1371), the Vozha (1378), between Mamai and Moscow (1380), peace with Dmitry Donskoy (1385), until his death (1402).',
           '自奥列格即位（1350年）起：斯科尔尼谢沃之战（1371年），沃扎河之战（1378年），周旋于马麦与莫斯科之间（1380年），与德米特里·顿斯科伊媾和（1385年），至其卒（1402年）止。'),
         P(1402, 1456, 'Fyodor and Ivan', '费奥多尔与伊万',
           'From Fyodor Olgovich\'s accession (1402): the Pronsk rivals, Ivan Fyodorovich\'s treaty with Vytautas (1427) and his alliance with Vasily II, until his death (1456).',
           '自费奥多尔·奥尔戈维奇即位（1402年）起：普龙斯克之争位者，伊万·费奥多罗维奇与维陶塔斯之约（1427年）及与瓦西里二世之盟，至其卒（1456年）止。'),
         P(1464, 1521, 'The last grand princes', '末代诸大公',
           'From Vasily Ivanovich\'s return (1464): the alliance with Moscow, Pronsk absorbed (1483), the regencies of Anna and Agrafena, until Vasily III annexed Ryazan (1521).',
           '自瓦西里·伊万诺维奇返国（1464年）起：与莫斯科之盟，并普龙斯克（1483年），安娜与阿格拉费娜之摄政，至瓦西里三世吞并梁赞（1521年）止。')],
   src=RW + ';' + VLE_RYA)

# --- Novgorod Republic (P00525; D3 a, D4 a)
d.set_polity(NOV, enwiki='Novgorod Republic', wikidata='Q151536', present_day_codes='RUS', founder_en='', founder_zh='', source=W)
NO_EN = ('The city-state of Lord Novgorod the Great and its land from Lake Ladoga to the Urals. Starts in 1136, when the veche expelled Prince Vsevolod Mstislavich, sent from Kiev, '
         'and from then on invited and dismissed its princes, while the boyar posadnik and tysyatsky and, from 1165, the archbishop, all chosen at the veche, governed (D3 a: an oligarchic '
         'republic, its prince the figurehead head of state by contract; enwiki notes that strong princes such as Mstislav the Bold and Alexander Nevsky still ruled in practice). It fought '
         'Sweden (the Neva 1240, Oreshek 1323) and the Livonian knights (the Ice 1242, Rakovor 1268), traded with the Hanse at its Peterhof, and from 1259 paid the Horde\'s tribute through '
         'the grand princes of Vladimir, who from the 1320s were almost always its princes too; Pskov left it in 1348 (Bolotovo). The Treaty of Yazhelbitsy (1456) took away its own foreign '
         'policy and laws (EBSCO; the Encyclopedia of Russian History), but Novgorod still turned to Lithuania (1470–1471: Mikhail Olelkovich and the treaty with Casimir IV), so the limits '
         'were not held in practice (D4 a). Ends in 1478, when Ivan III, after the Shelon (1471) and his campaign of 1477–1478, abolished the veche and the posadnik and took the veche bell. '
         + T_A[0] + 'the 1130s (the contemporary entries of the Novgorod First Chronicle; birch-bark letters).')
NO_ZH = ('“大诺夫哥罗德君主”之城邦及其自拉多加湖至乌拉尔之土地。以1136年为始：是年市民大会驱逐基辅所派之王公弗谢沃洛德·姆斯季斯拉维奇，此后自行迎立与罢黜王公，而由市民大会所选之贵族市长（波萨德尼克）、千夫长及1165年起之大主教治理'
         '（D3 a：寡头共和国，其王公依契约为名义上之国家元首；英文维基指出姆斯季斯拉夫·乌达洛伊与亚历山大·涅夫斯基等强势王公仍实际统治）。与瑞典交战（涅瓦河1240年，奥列霍夫1323年），与利沃尼亚骑士交战（冰上之战1242年，拉科沃尔1268年），'
         '于其彼得霍夫商站与汉萨贸易，1259年起经弗拉基米尔大公向金帐汗国纳贡，1320年代起大公几乎总兼任其王公；普斯科夫于1348年脱离之（博洛托沃）。雅热尔比齐条约（1456年）剥夺其自主外交与立法（EBSCO；《俄国史百科全书》），'
         '然诺夫哥罗德仍转向立陶宛（1470—1471年：米哈伊尔·奥列利科维奇及与卡齐米日四世之约），故其限制未行于实践（D4 a）。1478年终：伊万三世继舍隆河之战（1471年）与1477—1478年之征伐，废市民大会与市长，取走市民大会之钟。'
         + T_A[1] + '1130年代（诺夫哥罗德第一编年史之同时代条目；桦树皮文书）。')
SPN(NOV, 1, WR + ';' + ERH_NOV + ';' + EBS_NOV, NO_EN, NO_ZH, start=1136, end=1478, start_precision='exact', end_precision='exact', certainty='certain')
rp(NOV, [P(1136, 1196, 'Princes of the rival houses', '诸敌对王室之王公',
           'From the rising of 1136: princes of the Monomakhovichi, the Olgovichi and Suzdal in turn, Andrei Bogolyubsky\'s failed siege (1170), until Novgorod won the right to choose its prince (1196).',
           '自1136年起义起：莫诺马赫系、奥列格系与苏兹达尔之王公轮替，安德烈·博戈柳布斯基围城失败（1170年），至诺夫哥罗德获自择王公之权（1196年）止。'),
         P(1196, 1240, 'Mstislav the Bold and Yaroslav Vsevolodovich', '勇者姆斯季斯拉夫与雅罗斯拉夫·弗谢沃洛多维奇',
           'From the right to choose its prince (1196): Mstislav the Bold and Lipitsa (1216), the Suzdal princes, famine (1230), until the battle on the Neva (1240).',
           '自获自择王公之权（1196年）起：勇者姆斯季斯拉夫与利皮察之战（1216年），苏兹达尔诸王公，饥荒（1230年），至涅瓦河之战（1240年）止。'),
         P(1240, 1304, 'Alexander Nevsky and the princes of Vladimir', '亚历山大·涅夫斯基与弗拉基米尔诸王公',
           'From the Neva (1240): the battle on the Ice (1242), the Horde\'s census (1259), Rakovor (1268), the treaties with the princes, until Andrei Alexandrovich\'s death (1304).',
           '自涅瓦河之战（1240年）起：冰上之战（1242年），金帐汗国之户口清查（1259年），拉科沃尔之战（1268年），与诸王公之约，至安德烈·亚历山德罗维奇卒（1304年）止。'),
         P(1304, 1348, 'Between Tver and Moscow', '特维尔与莫斯科之间',
           'From Andrei\'s death (1304): the princes of Tver and Moscow, the Swedish wars and the Treaty of Oreshek (1323), until Pskov\'s separation (1348).',
           '自安德烈卒（1304年）起：特维尔与莫斯科之王公，与瑞典之战与奥列霍夫条约（1323年），至普斯科夫脱离（1348年）止。'),
         P(1348, 1456, 'The boyar republic', '贵族共和国',
           'From the Treaty of Bolotovo (1348): the reform of the posadnik office (1354, 1416–1417), Lithuanian service princes, the wars with Moscow over the Dvina, until the Treaty of Yazhelbitsy (1456).',
           '自博洛托沃条约（1348年）起：市长制度之改革（1354年、1416—1417年），立陶宛服役王公，与莫斯科争德维纳之战，至雅热尔比齐条约（1456年）止。'),
         P(1456, 1478, 'After Yazhelbitsy', '雅热尔比齐之后',
           'From the Treaty of Yazhelbitsy (1456): the turn to Lithuania (1470–1471), the Shelon (1471) and the Korostyn peace, until Ivan III abolished the veche (1478).',
           '自雅热尔比齐条约（1456年）起：转向立陶宛（1470—1471年），舍隆河之战（1471年）与科罗斯滕和约，至伊万三世废市民大会（1478年）止。')],
   src=WR + ';' + ERH_NOV)

# --- Principality of Tver (P00589)
d.set_polity(TVE, enwiki='Principality of Tver', wikidata='Q163268', present_day_codes='RUS', source=W)
TV_EN = ('The principality of the Yaroslavichi of Tver on the upper Volga, with Kashin, Mikulin, Kholm and Zubtsov as appanages. Starts in 1247, when Sviatoslav Vsevolodovich gave '
         'Tver, cut from the Pereslavl land, to Yaroslav Yaroslavich, whose line held it to the end (1246 in Britannica; a principality counts from the year its own line held it, S54 D3; '
         'under R1 a it ranks by the grand-princely title its princes held, at Vladimir from 1264 and at Tver from Alexander Mikhailovich, as Moscow from 1263). Its princes held the grand '
         'principality of Vladimir (Yaroslav 1264–1271, Mikhail 1304–1318, Dmitry, Alexander 1326–1327) and fought Moscow for it: four were killed at the Horde. The Tver rising against '
         'Chol Khan (1327) brought a Horde and Muscovite punitive army; Mikhail Alexandrovich held the khan\'s patent for Vladimir (1371) and in 1382 the patent for the grand principality '
         'of Tver, independent of Vladimir. Boris Alexandrovich (1425–1461) raised it again in alliance with Vytautas. Ends in 1485, when Ivan III took Tver (12 September) and Mikhail III '
         'Borisovich fled to Lithuania. ' + T_A[0] + 'the late 13th century (the Tver chronicle tradition of the Rogozhsky chronicler; Mikhail\'s acts).')
TV_ZH = ('伏尔加河上游特维尔之雅罗斯拉维奇系公国，以卡申、米库林、霍尔姆与祖布佐夫为分封领。以1247年为始：是年斯维亚托斯拉夫·弗谢沃洛多维奇以自佩列斯拉夫尔土地分出之特维尔授雅罗斯拉夫·雅罗斯拉维奇，其后裔世守至终'
         '（大英百科作1246年；公国自其本系据有之年起算，S54 D3；依R1 a，以其王公所持大公称号定级：1264年起持弗拉基米尔大公称号，自亚历山大·米哈伊洛维奇起持特维尔大公称号，与1263年起之莫斯科同）。'
         '其王公据弗拉基米尔大公国（雅罗斯拉夫1264—1271年、米哈伊尔1304—1318年、德米特里、亚历山大1326—1327年）并与莫斯科争之：四人死于汗廷。反抗乔尔汗之特维尔起义（1327年）招致金帐汗国与莫斯科之讨伐；'
         '米哈伊尔·亚历山德罗维奇得弗拉基米尔之敕书（1371年），1382年得特维尔大公国之敕书，脱离弗拉基米尔而独立。鲍里斯·亚历山德罗维奇（1425—1461年）与维陶塔斯结盟而复振之。'
         '1485年终：伊万三世取特维尔（9月12日），米哈伊尔三世·鲍里索维奇奔立陶宛。' + T_A[1] + '13世纪末（罗戈日编年史家之特维尔编年传统；米哈伊尔之文书）。')
SPN(TVE, 1, RW + ';' + BRIT_TVE, TV_EN, TV_ZH, start=1247, end=1485, start_precision='circa', end_precision='exact', certainty='probable')
rp(TVE, [P(1247, 1304, 'Yaroslav, Sviatoslav and Mikhail', '雅罗斯拉夫、斯维亚托斯拉夫与米哈伊尔',
           'From Yaroslav\'s accession (1247): his grand principality of Vladimir (1264–1271), the bishopric of Tver, Mikhail\'s wars with Lithuania and Dmitry Alexandrovich, until Mikhail\'s patent for Vladimir (1304).',
           '自雅罗斯拉夫即位（1247年）起：其据弗拉基米尔大公国（1264—1271年），特维尔主教区，米哈伊尔与立陶宛及德米特里·亚历山德罗维奇之战，至米哈伊尔得弗拉基米尔之敕书（1304年）止。'),
         P(1304, 1327, 'The struggle for Vladimir', '弗拉基米尔之争',
           'From Mikhail\'s patent (1304): his wars with Yuri of Moscow, Bortenevo (1317), the princes killed at the Horde (1318, 1326), until the Tver rising (1327).',
           '自米哈伊尔得敕书（1304年）起：其与莫斯科之尤里之战，博尔捷涅沃之战（1317年），王公死于汗廷（1318、1326年），至特维尔起义（1327年）止。'),
         P(1327, 1368, 'After the rising', '起义之后',
           'From the rising and the punitive army (1327): Konstantin, Alexander\'s return and execution (1339), the feuds of Vsevolod and Vasily of Kashin, until Vasily\'s death (1368).',
           '自起义与讨伐（1327年）起：康斯坦丁，亚历山大之归来与被处死（1339年），弗谢沃洛德与卡申之瓦西里之争，至瓦西里卒（1368年）止。'),
         P(1368, 1399, 'Mikhail Alexandrovich', '米哈伊尔·亚历山德罗维奇',
           'From Mikhail\'s accession (1368): the wars with Moscow with Algirdas\' help, the siege of Tver (1375), the patent for the grand principality (1382), until his death (1399).',
           '自米哈伊尔即位（1368年）起：借阿尔吉尔达斯之助与莫斯科之战，特维尔之围（1375年），得大公国之敕书（1382年），至其卒（1399年）止。'),
         P(1399, 1461, 'Ivan Mikhailovich and Boris Alexandrovich', '伊万·米哈伊洛维奇与鲍里斯·亚历山德罗维奇',
           'From Ivan\'s accession (1399): the absorption of the appanages, Edigu\'s campaign (1408), Boris\' alliance with Vytautas and his support of Vasily II, until Boris\' death (1461).',
           '自伊万即位（1399年）起：并吞诸分封领，额迪古之役（1408年），鲍里斯与维陶塔斯之盟及其对瓦西里二世之支持，至鲍里斯卒（1461年）止。'),
         P(1461, 1485, 'Mikhail III Borisovich', '米哈伊尔三世·鲍里索维奇',
           'From Mikhail\'s accession as a child (1461): service in Ivan III\'s wars on Novgorod (1471, 1477), the alliance with Casimir IV (1484), until Ivan III took Tver (1485).',
           '自米哈伊尔幼年即位（1461年）起：随伊万三世征诺夫哥罗德（1471、1477年），与卡齐米日四世结盟（1484年），至伊万三世取特维尔（1485年）止。')],
   src=RW + ';' + BRIT_TVE)

# --- Principality of Nizhny Novgorod-Suzdal (P00643; D7 a)
d.set_polity(NNS, enwiki='Principality of Nizhny Novgorod-Suzdal', wikidata='Q4318679', present_day_codes='RUS', source=W)
NN_EN = ('The grand principality of the Suzdal line of the Vsevolodovichi (the descendants of Andrei II) on the Klyazma, the lower Oka and the middle Volga. Starts in 1341, when the '
         'khan divided the grand principality of Vladimir after Ivan Kalita\'s death and gave Nizhny Novgorod and Gorodets to Konstantin of Suzdal, who sat "upon the grand-princely '
         'throne" (Rogozhsky chronicler; Britannica: a new grand duchy, c. 1342). Konstantin moved the capital to Nizhny Novgorod (1350); Dmitry Konstantinovich held the grand principality '
         'of Vladimir (1359/1360–1363) and then allied himself with Moscow; the princes fought the Tatars on the Pyana (1367, 1377) and campaigned against Bulgar (1370, 1376). Ends in 1392, '
         'when Vasily I bought the khan\'s patent for Nizhny Novgorod and its boyars opened the gates (Britannica). Semyon and Vasily Kirdyapa recovered the city for weeks with Tatar troops '
         '(1393). ' + T_A[0] + '1341 (the Rogozhsky chronicler and the Simeon Chronicle; the princes\' coins).')
NN_ZH = ('弗谢沃洛德系苏兹达尔支（安德烈二世后裔）之大公国，据克利亚济马河、奥卡河下游与伏尔加河中游。以1341年为始：是年伊万·卡利塔卒，可汗分割弗拉基米尔大公国，以下诺夫哥罗德与戈罗杰茨授苏兹达尔之康斯坦丁，其“登大公之位”'
         '（罗戈日编年史家；大英百科：新大公国，约1342年）。康斯坦丁迁都下诺夫哥罗德（1350年）；德米特里·康斯坦丁诺维奇据弗拉基米尔大公国（1359/1360—1363年），后与莫斯科结盟；诸王公于皮亚纳河与鞑靼人交战（1367、1377年），并征保加尔（1370、1376年）。'
         '1392年终：瓦西里一世购得可汗对下诺夫哥罗德之敕书，其贵族开城（大英百科）。谢苗与瓦西里·基尔佳帕借鞑靼兵复据其城数周（1393年）。' + T_A[1] + '1341年（罗戈日编年史家与西缅编年史；诸王公之钱币）。')
SPN(NNS, 1, RW + ';' + BRIT_SUZ, NN_EN, NN_ZH, start=1341, end=1392, start_precision='exact', end_precision='exact', certainty='certain')
d.add_span(NNS, start=1411, end=1414, phase={'name_en': 'Daniil Borisovich', 'name_zh': '达尼尔·鲍里索维奇'}, source=RW + ';' + BRE_NNS,
           start_precision='exact', end_precision='exact', certainty='probable', note_en='', note_zh='')
N2_EN = ('After a gap (1392–1411: Vasily I of Moscow held Nizhny Novgorod by the khan\'s patent; Semyon\'s raid of 1393 held it for weeks), Boris\' son Daniil Borisovich with his '
         'brother Ivan and the princes of Bulgar, Jukotin and the Mordvins defeated the Muscovite army at Lyskovo (15 January 1411), took Nizhny Novgorod and secured it with a patent '
         'from Khan Jalal ad-Din (1412), which Vasily I had to recognise (Great Russian Encyclopedia; D7 a: a prince of the house backed by the khan is invested, S219). Ends in 1414, '
         'when Yuri Dmitrievich of Zvenigorod drove the Borisovichi beyond the Sura. Nominal end: 1447 (the last return of the Suzdal princes with Dmitry Shemyaka\'s help, 1446–1447; '
         'a second reign of Daniil in the 1420s, attested by coins and an Ulugh Muhammad patent, is recorded as deferred).')
N2_ZH = ('经中断（1392—1411年：莫斯科之瓦西里一世凭可汗敕书据下诺夫哥罗德；1393年谢苗之袭据城数周）后，鲍里斯之子达尼尔·鲍里索维奇与其弟伊万及保加尔、茹科京与莫尔多瓦诸王公于雷斯科沃击败莫斯科军（1411年1月15日），'
         '取下诺夫哥罗德，并以贾拉勒丁汗之敕书巩固之（1412年），瓦西里一世被迫承认（《俄罗斯大百科全书》；D7 a：可汗所支持之王室成员为受封，S219）。1414年终：兹韦尼哥罗德之尤里·德米特里耶维奇逐鲍里索维奇兄弟至苏拉河外。'
         '名义终止：1447年（苏兹达尔诸王公借德米特里·舍米亚卡之助最后一次复归，1446—1447年；达尼尔于1420年代之第二次统治见于钱币与乌卢格·穆罕默德之敕书，另行记录为暂缓）。')
SPN(NNS, 2, RW + ';' + BRE_NNS, N2_EN, N2_ZH, tag=False, start_precision='exact', end_precision='exact', certainty='probable')
rp(NNS, [P(1341, 1365, 'Konstantin and Andrei', '康斯坦丁与安德烈',
           'From the khan\'s grant (1341): Semyon of Moscow\'s failed attempt (1343), the move of the capital to Nizhny Novgorod (1350), Dmitry\'s grand principality of Vladimir, until Andrei\'s death (1365).',
           '自可汗之授予（1341年）起：莫斯科之谢苗图之未果（1343年），迁都下诺夫哥罗德（1350年），德米特里据弗拉基米尔大公国，至安德烈卒（1365年）止。'),
         P(1365, 1392, 'Dmitry and Boris Konstantinovich', '德米特里与鲍里斯·康斯坦丁诺维奇',
           'From the dispute of Dmitry and Boris (1365): the Pyana battles (1367, 1377), campaigns against Bulgar, the alliance with Moscow, until Vasily I took Nizhny Novgorod (1392).',
           '自德米特里与鲍里斯之争（1365年）起：皮亚纳河诸战（1367、1377年），征保加尔，与莫斯科之盟，至瓦西里一世取下诺夫哥罗德（1392年）止。'),
         P(1411, 1414, 'Daniil Borisovich', '达尼尔·鲍里索维奇',
           'From Lyskovo (1411): Daniil and Ivan Borisovich in Nizhny Novgorod under the khan\'s patent (1412), until Yuri of Zvenigorod drove them out (1414).',
           '自雷斯科沃之战（1411年）起：达尼尔与伊万·鲍里索维奇凭可汗敕书据下诺夫哥罗德（1412年），至兹韦尼哥罗德之尤里逐之（1414年）止。')],
   src=RW + ';' + BRIT_SUZ)

# --- Pskov Republic (P00651; D3 a, D5 a, D6 a)
d.set_polity(PSK, enwiki='Pskov Republic', wikidata='Q317078', present_day_codes='RUS', founder_en='', founder_zh='', source=W)
PS_EN = ('The city-state of Pskov and its land on the Velikaya and Lake Peipus, with Izborsk, Ostrov and Opochka. Starts in 1348, when Novgorod, needing Pskov\'s help against Sweden, '
         'recognised in the Treaty of Bolotovo that it would no longer send Pskov\'s posadniks (Britannica: full independence in 1348; D5 a). Yanin dates the treaty 1329 and saw no '
         'political dependence on Novgorod after 1137; Dovmont\'s long rule (1266–1299) and Rakovor (1268) began Pskov\'s actual independence (recorded). Governed by the veche, the posadniks '
         'and the prince, who commanded its army (D3 a: an oligarchic republic). Its princes came from Lithuania until 1399, when Pskov asked Vasily I for a prince; from then on the prince '
         'was Moscow\'s governor (namestnik) under the grand prince\'s overlordship, not listed as a ruler (D6 a), while the veche kept its own wars with Livonia and Lithuania (1406–1409, '
         'Vytautas 1426), its law code and its coinage (from 1425). Ends in 1510, when Vasily III declared Pskov his patrimony, removed the veche bell (13 January) and deported about 300 '
         'families. ' + T_A[0] + 'the 1340s (the Pskov chronicles, contemporary from the 14th century).')
PS_ZH = ('普斯科夫城邦及其据韦利卡亚河与楚德湖之土地，含伊兹博尔斯克、奥斯特罗夫与奥波奇卡。以1348年为始：是年诺夫哥罗德需普斯科夫之助以抗瑞典，于博洛托沃条约中承认不再派遣普斯科夫之市长（大英百科：1348年完全独立；D5 a）。'
         '亚宁定该条约于1329年，并认为1137年后普斯科夫在政治上并不依附诺夫哥罗德；多夫蒙特之长期统治（1266—1299年）与拉科沃尔之战（1268年）开启普斯科夫之实际独立（另行记录）。由市民大会、市长与统军之王公共治（D3 a：寡头共和国）。'
         '至1399年其王公来自立陶宛，是年普斯科夫向瓦西里一世求王公；此后王公为大公宗主权下莫斯科之总督（纳梅斯特尼克），不列为统治者（D6 a），而市民大会仍自行与利沃尼亚及立陶宛交战（1406—1409年，维陶塔斯1426年），保有其法典与钱币（1425年起）。'
         '1510年终：瓦西里三世宣布普斯科夫为其世袭领地，取走市民大会之钟（1月13日），迁徙约300户。' + T_A[1] + '1340年代（普斯科夫编年史，14世纪起为同时代记载）。')
SPN(PSK, 1, WR + ';' + BRIT_PSK, PS_EN, PS_ZH, start=1348, end=1510, start_precision='exact', end_precision='exact', certainty='probable')
rp(PSK, [P(1348, 1399, 'The Lithuanian princes', '立陶宛诸王公',
           'From the Treaty of Bolotovo (1348): Andrei Olgerdovich and the Izborsk princes, the stone walls of 1374–1375, the strigolniki, until Pskov asked Vasily I for a prince (1399).',
           '自博洛托沃条约（1348年）起：安德烈·奥尔格尔多维奇与伊兹博尔斯克诸王公，1374—1375年之石墙，斯特里戈尔尼基派，至普斯科夫向瓦西里一世求王公（1399年）止。'),
         P(1399, 1462, 'Under Moscow\'s governors', '莫斯科总督治下',
           'From the first governor-prince (1399): the wars with the Livonian Order and Lithuania (1406–1409), Vytautas\' siege of Opochka (1426), Pskov coinage (1425), until Vasily II imposed his governor (1462).',
           '自首位总督王公（1399年）起：与利沃尼亚骑士团及立陶宛之战（1406—1409年），维陶塔斯围奥波奇卡（1426年），普斯科夫铸币（1425年），至瓦西里二世强派其总督（1462年）止。'),
         P(1462, 1510, 'Ivan III and the end of the veche', '伊万三世与市民大会之终',
           'From Vasily II\'s imposed governor (1462): the final text of the Pskov Judicial Charter (1467), service in Ivan III\'s wars on Novgorod, until Vasily III took the veche bell (1510).',
           '自瓦西里二世强派总督（1462年）起：普斯科夫司法宪章（1467年），随伊万三世征诺夫哥罗德，至瓦西里三世取走市民大会之钟（1510年）止。')],
   src=WR + ';' + BRIT_PSK)

# ------------------------------------------------------------------ 1b. names
NAMES = [(VSU, 'alternative', 'Grand Principality of Vladimir', '弗拉基米尔大公国', '1157', '1331', W, 'The name used by Britannica and the Russian historiography', '大英百科与俄国史学所用之名称'),
         (RYA, 'alternative', 'Murom-Ryazan', '穆罗姆—梁赞', '1127', '1161', W, 'The land of Yaroslav Sviatoslavich\'s sons before Murom went its own way (enwiki "Principality of Murom")', '穆罗姆自成一路前雅罗斯拉夫·斯维亚托斯拉维奇诸子之土地（英文维基“穆罗姆公国”）'),
         (RYA, 'official', 'Grand Principality of Ryazan', '梁赞大公国', '1350', '1456', R_, 'Grand princes of Ryazan, the title borne by its princes (ruwiki)', '梁赞大公，其王公所持称号（俄文维基）'),
         (RYA, 'official', 'Grand Principality of Ryazan', '梁赞大公国', '1464', '1521', R_, 'Grand princes of Ryazan, the title borne by its princes (ruwiki)', '梁赞大公，其王公所持称号（俄文维基）'),
         (TVE, 'official', 'Grand Principality of Tver', '特维尔大公国', '1382', '1485', R_, 'The khan\'s patent for the grand principality of Tver (1382; ruwiki)', '可汗授特维尔大公国之敕书（1382年；俄文维基）'),
         (PSK, 'official', 'Lord Pskov', '普斯科夫君主', '', '', R_, 'Gospodin Pskov, the republic\'s name for itself (ruwiki: Псковское господарство)', '“普斯科夫君主”，共和国之自称（俄文维基：普斯科夫君主国）')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. RULERS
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
PW, GP, HS, VP = 'title.prince_wanggong', 'title.grand_prince', 'head_of_state', 'title.veche_prince'

# --- Vladimir-Suzdal (ruwiki "Список князей Владимирских"; enwiki "Grand Prince of Vladimir", table checked 2026-11-19)
LV = ('ruwiki "Список князей Владимирских"; enwiki "Grand Prince of Vladimir"', '俄文维基“弗拉基米尔王公列表”；英文维基“弗拉基米尔大公”')
R(VSU, 'R008589', 'Yuri I Dolgorukiy', '尤里一世·多尔戈鲁基', 1125, 1157, PW, sp='circa', ep='exact', src=RW, lst=LV, alt_en='Yuri Dolgoruky', alt_zh='尤里·多尔戈鲁基',
  x_en='prince of Rostov from 1113 (ruwiki) or c. 1108 (Martin), at Suzdal from 1125; grand prince of Kiev 1149–1151 and 1155–1157; died 15 May 1157', x_zh='1113年（俄文维基）或约1108年（马丁）起为罗斯托夫王公，1125年起驻苏兹达尔；1149—1151与1155—1157年为基辅大公；卒于1157年5月15日')
R(VSU, None, 'Vasilko Yurievich', '瓦西尔科·尤里耶维奇', 1149, 1151, PW, **EX, cert='disputed', src=R_, lst=LV,
  x_en='held the Rostov-Suzdal seat while his father reigned in Kiev (ruwiki; not in enwiki\'s list)', x_zh='其父治基辅时据罗斯托夫—苏兹达尔之位（俄文维基；英文维基列表未载）')
for rid, en, zh, s, e, t, kw, cert, xe, xz in [
        ('R008590', 'Andrey I Bogolyubsky', '安德烈一世·博戈柳布斯基', 1157, 1174, GP, EX, 'probable', 'moved the capital to Vladimir; recognised as grand prince after taking Kiev (1169, ruwiki); the title first appears for Vsevolod in 1186 (Timberlake); murdered 28 June 1174', '迁都弗拉基米尔；取基辅后被承认为大公（1169年，俄文维基）；该称号首见于1186年之弗谢沃洛德（廷伯莱克）；1174年6月28日遇刺'),
        ('R008591', 'Mikhail I', '米哈伊尔一世', 1174, 1174, GP, EX, 'probable', 'Mikhalko Yurievich, briefly in 1174 (enwiki; ruwiki begins his tenure in 1175)', '米哈尔科·尤里耶维奇，1174年短暂在位（英文维基；俄文维基作1175年起）'),
        ('R008592', 'Yaropolk Rostislavich', '亚罗波尔克·罗斯季斯拉维奇', 1174, 1175, GP, EX, 'probable', 'grandson of Yuri Dolgoruky, raised by the Rostov boyars', '尤里·多尔戈鲁基之孙，罗斯托夫贵族所立'),
        ('R008593', 'Mikhail I', '米哈伊尔一世', 1175, 1176, GP, EX, 'probable', 'second tenure; died 20 June 1176', '第二次在位；卒于1176年6月20日'),
        ('R008594', 'Vsevolod III the Big Nest', '大窝弗谢沃洛德三世', 1176, 1212, GP, EX, 'probable', 'first styled grand prince in the chronicle (1186); died 15 April 1212', '编年史中首称大公（1186年）；卒于1212年4月15日'),
        ('R008595', 'Yuri II', '尤里二世', 1212, 1216, GP, EX, 'probable', 'first tenure; deposed after Lipitsa', '第一次在位；利皮察之战后被废'),
        ('R008596', 'Konstantin of Rostov', '罗斯托夫的康斯坦丁', 1216, 1218, GP, EX, 'probable', 'died 2 February 1218', '卒于1218年2月2日'),
        ('R008597', 'Yuri II', '尤里二世', 1218, 1238, GP, EX, 'probable', 'second tenure; killed on the Sit (4 March 1238)', '第二次在位；战死于锡季河（1238年3月4日）'),
        ('R008598', 'Yaroslav II', '雅罗斯拉夫二世', 1238, 1246, GP, EX, 'probable', 'confirmed by Batu (1243); died after visiting Karakorum (30 September 1246)', '经拔都确认（1243年）；赴哈拉和林后卒（1246年9月30日）'),
        ('R008599', 'Sviatoslav III', '斯维亚托斯拉夫三世', 1246, 1248, GP, EX, 'probable', 'first tenure', '第一次在位'),
        ('R008600', 'Mikhail Khorobrit', '勇者米哈伊尔', 1248, 1248, GP, EX, 'probable', 'killed fighting the Lithuanians (15 January 1248)', '与立陶宛人作战阵亡（1248年1月15日）'),
        ('R008601', 'Sviatoslav III', '斯维亚托斯拉夫三世', 1248, 1249, GP, EX, 'probable', 'second tenure', '第二次在位'),
        ('R008602', 'Andrey II', '安德烈二世', 1249, 1252, GP, EX, 'probable', 'appointed at Karakorum; fled after Nevruy\'s campaign (1252)', '于哈拉和林受封；奈鲁伊之役后出奔（1252年）'),
        ('R008603', 'Alexander Nevsky', '亚历山大·涅夫斯基', 1252, 1263, GP, EX, 'probable', 'the last to reside in Vladimir; died 14 November 1263', '最后一位驻弗拉基米尔者；卒于1263年11月14日'),
        ('R008604', 'Yaroslav III', '雅罗斯拉夫三世', 1264, 1271, GP, EX, 'probable', 'Yaroslav of Tver, ruled from Tver; ruwiki from 1263', '特维尔之雅罗斯拉夫，自特维尔治之；俄文维基作1263年起'),
        ('R008605', 'Vasily of Kostroma', '科斯特罗马的瓦西里', 1272, 1276, GP, EX, 'probable', 'ruled from Kostroma', '自科斯特罗马治之'),
        ('R008606', 'Dmitry of Pereslavl', '佩列斯拉夫尔的德米特里', 1276, 1281, GP, EX, 'probable', 'first tenure', '第一次在位'),
        ('R008607', 'Andrey of Gorodets', '戈罗杰茨的安德烈', 1281, 1283, GP, EX, 'probable', 'first tenure, with a Tatar army', '第一次在位，借鞑靼军'),
        ('R008608', 'Dmitry of Pereslavl', '佩列斯拉夫尔的德米特里', 1283, 1293, GP, EX, 'probable', 'second tenure, backed by Nogai; ruwiki to 1294', '第二次在位，得那海支持；俄文维基作至1294年'),
        ('R008609', 'Andrey of Gorodets', '戈罗杰茨的安德烈', 1293, 1304, GP, EX, 'probable', 'second tenure after Dudan\'s campaign (1293); died 27 July 1304', '杜丹之役（1293年）后第二次在位；卒于1304年7月27日'),
        ('R008610', 'Mikhail of Tver', '特维尔的米哈伊尔', 1304, 1318, GP, EX, 'probable', 'executed at the Horde (22 November 1318)', '于汗廷被处死（1318年11月22日）'),
        ('R008611', 'Yuri of Moscow', '莫斯科的尤里', 1318, 1322, GP, EX, 'probable', 'ruwiki from 1319', '俄文维基作1319年起'),
        ('R008612', 'Dmitry of Tver', '特维尔的德米特里', 1322, 1326, GP, EX, 'probable', 'the Fearsome Eyes; killed Yuri at the Horde and was executed (15 September 1326)', '“威目”；于汗廷杀尤里，被处死（1326年9月15日）'),
        ('R008613', 'Alexander of Tver', '特维尔的亚历山大', 1326, 1327, GP, EX, 'probable', 'fled to Pskov after the Tver rising', '特维尔起义后奔普斯科夫'),
        ('R008614', 'Alexander of Suzdal', '苏兹达尔的亚历山大', 1328, 1331, GP, EX, 'probable', 'held Vladimir and the Volga lands by the khan\'s division', '依可汗之分封据弗拉基米尔与伏尔加诸地')]:
    R(VSU, rid, en, zh, s, e, t, **kw, cert=cert, src=WR, lst=LV, x_en=xe, x_zh=xz)
R(VSU, None, 'Ivan I Kalita', '伊万一世·卡利塔', 1328, 1331, GP, **EX, src=RW, lst=LV, alt_en='Ivan of Moscow', alt_zh='莫斯科的伊万',
  x_en='prince of Moscow; held Novgorod and Kostroma by the khan\'s division of the grand principality (1328), and the whole of it after Alexander\'s death (1331; enwiki from 1332)', x_zh='莫斯科王公；依可汗对大公国之分封据诺夫哥罗德与科斯特罗马（1328年），亚历山大卒后据其全部（1331年；英文维基作1332年起）')

# --- Ryazan (ruwiki "Список князей рязанских" and "Князья муромские"; enwiki "Principality of Ryazan"; D1 a, D2 a)
LR = ('ruwiki "Список князей рязанских", "Князья муромские"; enwiki "Principality of Ryazan"', '俄文维基“梁赞王公列表”“穆罗姆王公”；英文维基“梁赞公国”')
R(RYA, None, 'Yaroslav Sviatoslavich', '雅罗斯拉夫·斯维亚托斯拉维奇', 1127, 1129, PW, **EX, src=RW, lst=LR, x_en='at Murom after his nephew drove him from Chernigov; prince of Murom 1097–1123 within the Chernigov land', x_zh='为其侄逐出切尔尼戈夫后据穆罗姆；1097—1123年于切尔尼戈夫土地内为穆罗姆王公')
R(RYA, None, 'Yuri Yaroslavich', '尤里·雅罗斯拉维奇', 1129, 1143, PW, **EX, src=R_, lst=LR, x_en='at Murom, the senior seat', x_zh='据长位穆罗姆')
R(RYA, 'R008646', 'Sviatoslav of Ryazan', '梁赞的斯维亚托斯拉夫', 1129, 1145, PW, **EX, src=RW, lst=LR, alt_en='Sviatoslav Yaroslavich', alt_zh='斯维亚托斯拉夫·雅罗斯拉维奇', x_en='at Ryazan 1129–1143, at Murom 1143–1145', x_zh='1129—1143年据梁赞，1143—1145年据穆罗姆')
R(RYA, 'R008647', 'Rostislav of Ryazan', '梁赞的罗斯季斯拉夫', 1143, 1153, PW, **EX, src=RW, lst=LR, alt_en='Rostislav Yaroslavich', alt_zh='罗斯季斯拉夫·雅罗斯拉维奇',
  x_en='at Ryazan 1143–1145, at Murom 1145–1153; driven out by Suzdal\'s army (1146) and restored with Cuman help (Ryazan 1148/1149, Murom 1151/1152)', x_zh='1143—1145年据梁赞，1145—1153年据穆罗姆；为苏兹达尔军所逐（1146年），借库曼人之助复位（梁赞1148/1149年、穆罗姆1151/1152年）')
R(RYA, None, 'Gleb Rostislavich', '格列布·罗斯季斯拉维奇', 1145, 1147, PW, **EX, src=R_, lst=LR, x_en='at Ryazan under his father (first tenure)', x_zh='在其父之下据梁赞（第一次在位）')
R(RYA, None, 'Vladimir Sviatoslavich', '弗拉基米尔·斯维亚托斯拉维奇', 1147, 1149, PW, **EX, cert='disputed', src=R_, lst=LR, x_en='at Murom, installed with Suzdal\'s backing (first tenure)', x_zh='借苏兹达尔之支持据穆罗姆（第一次在位）')
R(RYA, None, 'Gleb Rostislavich', '格列布·罗斯季斯拉维奇', 1151, 1153, PW, **EX, src=R_, lst=LR, x_en='at Ryazan (second tenure)', x_zh='据梁赞（第二次在位）')
R(RYA, None, 'Vladimir Sviatoslavich', '弗拉基米尔·斯维亚托斯拉维奇', 1153, 1161, PW, **EX, src=R_, lst=LR, x_en='senior prince at Ryazan after Rostislav\'s death; Andrei Bogolyubsky held Ryazan briefly in 1153 (not a ruler, V1)', x_zh='罗斯季斯拉夫卒后据梁赞为长公；1153年安德烈·博戈柳布斯基短暂据梁赞（非统治者，V1）')
R(RYA, 'R008648', 'Gleb I of Ryazan', '梁赞的格列布一世', 1161, 1177, PW, **EX, src=RW, lst=LR, alt_en='Gleb Rostislavich', alt_zh='格列布·罗斯季斯拉维奇', x_en='third tenure; captured by Vsevolod III on the Koloksha (1177), died in captivity', x_zh='第三次在位；于科洛克沙河为弗谢沃洛德三世所俘（1177年），卒于囚中')
R(RYA, 'R008649', 'Roman I of Ryazan', '梁赞的罗曼一世', 1178, 1207, PW, sp='circa', ep='exact', src=RW, lst=LR, alt_en='Roman Glebovich', alt_zh='罗曼·格列博维奇', x_en='1177 in ruwiki, 1180 in enwiki; Vsevolod III\'s dependant; seized by him (1207), died in his prison', x_zh='俄文维基作1177年，英文维基作1180年；弗谢沃洛德三世之附庸；为其所执（1207年），卒于其狱中')
for rid, en, zh, s, e, t, kw, cert, xe, xz in [
        ('R008651', 'Roman II of Ryazan', '梁赞的罗曼二世', 1212, 1217, PW, EX, 'disputed', 'Roman Igorevich, released after Vsevolod\'s death; ruwiki gives Roman or Gleb Vladimirovich for these years', '罗曼·伊戈列维奇，弗谢沃洛德卒后获释；俄文维基于此数年作罗曼或格列布·弗拉基米罗维奇'),
        ('R008652', 'Gleb II of Ryazan', '梁赞的格列布二世', 1217, 1218, PW, EX, 'disputed', 'Gleb Vladimirovich, who killed six princes at Isady (1217) and was driven out by Ingvar', '格列布·弗拉基米罗维奇，于伊萨季杀六位王公（1217年），为英格瓦尔所逐'),
        ('R008653', 'Ingvar I of Ryazan', '梁赞的英格瓦尔一世', 1218, 1235, PW, dict(sp='circa', ep='exact'), 'probable', 'Ingvar Igorevich; ruwiki from 1217', '英格瓦尔·伊戈列维奇；俄文维基作1217年起'),
        ('R008654', 'Yuri of Ryazan', '梁赞的尤里', 1235, 1237, PW, EX, 'probable', 'Yuri Igorevich, killed when Batu took Old Ryazan (December 1237)', '尤里·伊戈列维奇，拔都取旧梁赞时被杀（1237年12月）'),
        ('R008655', 'Ingvar II of Ryazan', '梁赞的英格瓦尔二世', 1237, 1252, PW, dict(sp='exact', ep='circa'), 'disputed', 'Ingvar Ingvarevich, known from the Tale of the Destruction of Ryazan; not in ruwiki\'s list', '英格瓦尔·英格瓦列维奇，见于《拔都毁梁赞记》；俄文维基列表未载'),
        ('R008656', 'Oleg the Red', '红奥列格', 1252, 1258, GP, EX, 'probable', 'Oleg Ingvarevich, released from Mongol captivity (1252); ruwiki styles him grand prince', '奥列格·英格瓦列维奇，获释于蒙古之囚（1252年）；俄文维基称之大公'),
        ('R008657', 'Roman III of Ryazan', '梁赞的罗曼三世', 1258, 1270, GP, EX, 'probable', 'Roman Olgovich, killed at the Horde (1270)', '罗曼·奥尔戈维奇，死于汗廷（1270年）'),
        ('R008658', 'Fyodor I of Ryazan', '梁赞的费奥多尔一世', 1270, 1294, GP, EX, 'probable', 'Fyodor Romanovich', '费奥多尔·罗曼诺维奇'),
        ('R008659', 'Yaroslav III of Ryazan', '梁赞的雅罗斯拉夫三世', 1294, 1299, GP, EX, 'probable', 'Yaroslav Romanovich', '雅罗斯拉夫·罗曼诺维奇'),
        ('R008660', 'Konstantin of Ryazan', '梁赞的康斯坦丁', 1299, 1301, PW, EX, 'probable', 'Konstantin Romanovich, captured by Daniel of Moscow (1301), killed 1306', '康斯坦丁·罗曼诺维奇，为莫斯科之达尼尔所俘（1301年），1306年被杀'),
        ('R008661', 'Vasily I of Ryazan', '梁赞的瓦西里一世', 1301, 1308, PW, EX, 'disputed', 'Vasily Konstantinovich (ruwiki: Vasily or Yaroslav Konstantinovich)', '瓦西里·康斯坦丁诺维奇（俄文维基：瓦西里或雅罗斯拉夫·康斯坦丁诺维奇）'),
        ('R008662', 'Ivan I of Ryazan', '梁赞的伊万一世', 1308, 1327, GP, EX, 'probable', 'Ivan Yaroslavich, executed at the Horde (1327)', '伊万·雅罗斯拉维奇，于汗廷被处死（1327年）'),
        ('R008663', 'Ivan II Korotopol', '伊万二世·科罗托波尔', 1327, 1342, PW, dict(sp='circa', ep='exact'), 'disputed', 'ruwiki puts an Alexander before him from 1327; killed 1343', '俄文维基于1327年起列一亚历山大于其前；1343年被杀'),
        ('R008664', 'Yaroslav IV of Ryazan', '梁赞的雅罗斯拉夫四世', 1342, 1343, GP, EX, 'probable', 'Yaroslav-Dmitry Alexandrovich of Pronsk, installed with a Tatar army', '普龙斯克之雅罗斯拉夫—德米特里·亚历山德罗维奇，借鞑靼军即位'),
        ('R008665', 'Vasily II of Ryazan', '梁赞的瓦西里二世', 1344, 1350, GP, dict(sp='circa', ep='circa'), 'disputed', 'Vasily Alexandrovich; ruwiki has Ivan Alexandrovich from 1343 and Vasily to 1349', '瓦西里·亚历山德罗维奇；俄文维基列伊万·亚历山德罗维奇于1343年起，瓦西里至1349年'),
        ('R008666', 'Oleg II of Ryazan', '梁赞的奥列格二世', 1350, 1371, GP, EX, 'probable', 'Oleg Ivanovich, first tenure; driven out after Skornishchevo (1371)', '奥列格·伊万诺维奇，第一次在位；斯科尔尼谢沃之战后被逐（1371年）'),
        ('R008667', 'Fyodor II of Ryazan', '梁赞的费奥多尔二世', 1402, 1408, GP, EX, 'probable', 'Fyodor Olgovich, first tenure; married to a daughter of Dmitry Donskoy', '费奥多尔·奥尔戈维奇，第一次在位；娶德米特里·顿斯科伊之女'),
        ('R008668', 'Ivan III of Ryazan', '梁赞的伊万三世', 1427, 1456, GP, EX, 'probable', 'Ivan Fyodorovich; recognised Vytautas\' seniority (1427); entrusted his son and land to Vasily II', '伊万·费奥多罗维奇；承认维陶塔斯之长位（1427年）；以其子与其地托付瓦西里二世'),
        ('R008669', 'Vasily III of Ryazan', '梁赞的瓦西里三世', 1464, 1483, GP, EX, 'probable', 'Vasily Ivanovich; grand prince from 1456 as a child at the Moscow court, while Moscow\'s governors ruled Ryazan (D2 a); married Anna, Ivan III\'s sister (1464)', '瓦西里·伊万诺维奇；1456年起于莫斯科宫廷为幼年大公，莫斯科总督治梁赞（D2 a）；娶伊万三世之妹安娜（1464年）'),
        ('R008670', 'Ivan IV of Ryazan', '梁赞的伊万四世', 1483, 1500, GP, EX, 'probable', 'Ivan Vasilyevich; his mother Anna dominated the government', '伊万·瓦西里耶维奇；其母安娜主导政务'),
        ('R008671', 'Ivan V of Ryazan', '梁赞的伊万五世', 1500, 1521, GP, EX, 'probable', 'Ivan Ivanovich, the last grand prince; arrested by Vasily III (1520), fled to Lithuania (1521)', '伊万·伊万诺维奇，末代大公；为瓦西里三世所拘（1520年），奔立陶宛（1521年）')]:
    R(RYA, rid, en, zh, s, e, t, **kw, cert=cert, src=RW + (';' + SPB_RYA if rid == 'R008669' else ''), lst=LR, x_en=xe, x_zh=xz)
R(RYA, None, 'Vladimir Dmitrievich of Pronsk', '普龙斯克的弗拉基米尔·德米特里耶维奇', 1371, 1372, GP, **EX, src=R_, lst=LR, x_en='installed by Dmitry Donskoy after Skornishchevo (a prince of the house, invested by the victor)', x_zh='斯科尔尼谢沃之战后为德米特里·顿斯科伊所立（王室成员，由胜者授封）')
R(RYA, None, 'Oleg II of Ryazan', '梁赞的奥列格二世', 1372, 1402, GP, **EX, src=RW, lst=LR, alt_en='Oleg Ivanovich', alt_zh='奥列格·伊万诺维奇', x_en='second tenure; died 1402', x_zh='第二次在位；卒于1402年')
R(RYA, None, 'Ivan Vladimirovich of Pronsk', '普龙斯克的伊万·弗拉基米罗维奇', 1408, 1409, GP, sp='exact', ep='circa', cert='disputed', src=R_, lst=LR, x_en='took Ryazan with Tatar help (1408) until after 1409', x_zh='借鞑靼之助取梁赞（1408年），至1409年后')
R(RYA, None, 'Fyodor II of Ryazan', '梁赞的费奥多尔二世', 1409, 1427, GP, sp='circa', ep='exact', src=R_, lst=LR, alt_en='Fyodor Olgovich', alt_zh='费奥多尔·奥尔戈维奇', x_en='second tenure', x_zh='第二次在位')
R(RYA, None, 'Agrafena Vasilyevna', '阿格拉费娜·瓦西里耶夫娜', 1500, 1510, 'title.regent_shezheng', 'regent', **EX, src=R_, lst=LR, x_en='mother of Ivan V, regent for him (with his grandmother Anna to 1501)', x_zh='伊万五世之母，为其摄政（至1501年与其祖母安娜共同）')

# --- Novgorod (ruwiki "Новгородские князья"; enwiki "Prince of Novgorod" after Paul 2008; D3 a: princes as heads of state)
LN = ('ruwiki "Новгородские князья"; enwiki "Prince of Novgorod"', '俄文维基“诺夫哥罗德王公”；英文维基“诺夫哥罗德王公”')
XN = {'R008748': 'Sviatoslav Olgovich, invited after the rising; first tenure', 'R008749': 'second tenure', 'R008750': 'son of Yuri Dolgoruky; first tenure',
      'R008751': 'second tenure', 'R008752': 'son of Vsevolod II of Kiev', 'R008753': 'second tenure', 'R008754': 'third tenure', 'R008755': 'son of Iziaslav II of Kiev',
      'R008756': 'prince of Smolensk', 'R008757': 'son of Rostislav', 'R008758': 'son of Yuri Dolgoruky', 'R008759': 'first tenure', 'R008760': 'first tenure',
      'R008761': 'second tenure', 'R008762': 'later of Galicia-Volhynia; withstood Andrei Bogolyubsky\'s siege (1170)', 'R008763': '', 'R008764': 'son of Andrei Bogolyubsky',
      'R008765': '', 'R008766': 'second tenure', 'R008767': 'son of Mstislav Yurievich', 'R008768': 'third tenure', 'R008769': '', 'R008770': '', 'R008771': '',
      'R008772': 'son of Sviatoslav III', 'R008773': 'first tenure', 'R008774': '', 'R008775': 'second tenure', 'R008776': 'son of Yaroslav of Chernigov', 'R008777': 'third tenure',
      'R008778': 'son of Vsevolod III; first tenure', 'R008779': 'son of Vsevolod III', 'R008780': 'second tenure', 'R008781': 'first tenure', 'R008782': 'son of Vsevolod III; first tenure',
      'R008783': 'second tenure; Lipitsa (1216)', 'R008784': 'son of Mstislav III of Kiev', 'R008785': 'son of Mstislav III of Kiev', 'R008786': 'son of Yuri II; first tenure',
      'R008787': 'second tenure', 'R008788': 'second tenure', 'R008789': 'son of Vsevolod Chermny; first tenure', 'R008790': 'third tenure', 'R008791': 'first tenure, jointly with his brother Fyodor',
      'R008792': 'second tenure', 'R008793': 'son of Michael', 'R008794': 'fourth tenure', 'R008795': 'second tenure; the Neva (1240)', 'R008796': 'son of Yaroslav Vsevolodovich',
      'R008797': 'third tenure; the battle on the Ice (1242)', 'R008798': 'son of Alexander Nevsky; first tenure', 'R008799': 'first tenure', 'R008800': 'second tenure',
      'R008801': 'fourth tenure', 'R008802': 'first tenure', 'R008803': 'second tenure; Rakovor (1268)', 'R008804': '', 'R008805': 'third tenure', 'R008806': 'second tenure',
      'R008807': '', 'R008808': 'third tenure', 'R008809': 'first tenure', 'R008810': 'fourth tenure', 'R008811': 'second tenure'}
XNZ = {'R008748': '斯维亚托斯拉夫·奥尔戈维奇，起义后受邀；第一次在位', 'R008749': '第二次在位', 'R008750': '尤里·多尔戈鲁基之子；第一次在位', 'R008751': '第二次在位', 'R008752': '基辅弗谢沃洛德二世之子',
       'R008753': '第二次在位', 'R008754': '第三次在位', 'R008755': '基辅伊贾斯拉夫二世之子', 'R008756': '斯摩棱斯克王公', 'R008757': '罗斯季斯拉夫之子', 'R008758': '尤里·多尔戈鲁基之子', 'R008759': '第一次在位',
       'R008760': '第一次在位', 'R008761': '第二次在位', 'R008762': '其后为加利西亚—沃伦之主；抵御安德烈·博戈柳布斯基之围（1170年）', 'R008763': '', 'R008764': '安德烈·博戈柳布斯基之子', 'R008765': '',
       'R008766': '第二次在位', 'R008767': '姆斯季斯拉夫·尤里耶维奇之子', 'R008768': '第三次在位', 'R008769': '', 'R008770': '', 'R008771': '', 'R008772': '斯维亚托斯拉夫三世之子', 'R008773': '第一次在位',
       'R008774': '', 'R008775': '第二次在位', 'R008776': '切尔尼戈夫之雅罗斯拉夫之子', 'R008777': '第三次在位', 'R008778': '弗谢沃洛德三世之子；第一次在位', 'R008779': '弗谢沃洛德三世之子', 'R008780': '第二次在位',
       'R008781': '第一次在位', 'R008782': '弗谢沃洛德三世之子；第一次在位', 'R008783': '第二次在位；利皮察之战（1216年）', 'R008784': '基辅姆斯季斯拉夫三世之子', 'R008785': '基辅姆斯季斯拉夫三世之子',
       'R008786': '尤里二世之子；第一次在位', 'R008787': '第二次在位', 'R008788': '第二次在位', 'R008789': '切尔姆内伊·弗谢沃洛德之子；第一次在位', 'R008790': '第三次在位', 'R008791': '第一次在位，与其兄费奥多尔共治',
       'R008792': '第二次在位', 'R008793': '米哈伊尔之子', 'R008794': '第四次在位', 'R008795': '第二次在位；涅瓦河之战（1240年）', 'R008796': '雅罗斯拉夫·弗谢沃洛多维奇之子', 'R008797': '第三次在位；冰上之战（1242年）',
       'R008798': '亚历山大·涅夫斯基之子；第一次在位', 'R008799': '第一次在位', 'R008800': '第二次在位', 'R008801': '第四次在位', 'R008802': '第一次在位', 'R008803': '第二次在位；拉科沃尔之战（1268年）', 'R008804': '',
       'R008805': '第三次在位', 'R008806': '第二次在位', 'R008807': '', 'R008808': '第三次在位', 'R008809': '第一次在位', 'R008810': '第四次在位', 'R008811': '第二次在位'}
for r in sorted(d.rulers(NOV), key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid in XN:
        R(NOV, rid, r['name_en'], r['name_zh'], r['start'], r['end'], VP, HS, **EX, src=RW, lst=LN, x_en=XN[rid], x_zh=XNZ[rid])
R(NOV, None, 'Fyodor Yaroslavich', '费奥多尔·雅罗斯拉维奇', 1228, 1229, VP, HS, **EX, src=R_, lst=LN, x_en='jointly with his brother Alexander; died 1233', x_zh='与其弟亚历山大共治；卒于1233年')
for rid, en, zh, s, e, cert, xe, xz in [
        ('R008812', 'Mikhail of Tver', '特维尔的米哈伊尔', 1308, 1314, 'probable', 'first tenure; accepted after a dispute (enwiki from 1304)', '第一次在位；经争执后被接受（英文维基作1304年起）'),
        ('R008813', 'Yuri of Moscow', '莫斯科的尤里', 1322, 1325, 'probable', 'Yuri Danilovich (enwiki 1317 in the legacy list; Afanasy held Novgorod for him)', '尤里·丹尼洛维奇（旧列表据英文维基作1317年起；阿法纳西为其据诺夫哥罗德）'),
        ('R008815', 'Alexander of Tver', '特维尔的亚历山大', 1325, 1327, 'probable', 'Alexander Mikhailovich', '亚历山大·米哈伊洛维奇'),
        ('R008816', 'Ivan I Kalita', '伊万一世·卡利塔', 1328, 1337, 'probable', 'prince of Moscow and grand prince of Vladimir', '莫斯科王公与弗拉基米尔大公'),
        ('R008817', 'Simeon of Moscow', '莫斯科的西缅', 1346, 1353, 'probable', 'Simeon the Proud; accepted only in 1346 (ruwiki; enwiki from 1337)', '骄傲者西缅；1346年方被接受（俄文维基；英文维基作1337年起）'),
        ('R008818', 'Ivan II of Moscow', '莫斯科的伊万二世', 1355, 1359, 'probable', 'Ivan the Fair (ruwiki; enwiki from 1353)', '美男子伊万（俄文维基；英文维基作1353年起）'),
        ('R008819', 'Dmitry Donskoy', '德米特里·顿斯科伊', 1363, 1389, 'probable', 'prince of Moscow and grand prince of Vladimir', '莫斯科王公与弗拉基米尔大公'),
        ('R008820', 'Lengvenis', '连格韦尼斯', 1389, 1392, 'probable', 'Lugveny Olgerdovich, a Lithuanian service prince; first tenure', '卢格韦尼·奥尔格尔多维奇，立陶宛服役王公；第一次在位'),
        ('R008821', 'Vasily I of Moscow', '莫斯科的瓦西里一世', 1393, 1398, 'disputed', 'not in ruwiki\'s or enwiki\'s lists; Novgorod made peace with him in 1393 and broke with him over the Dvina land (1397–1398)', '俄文维基与英文维基列表未载；诺夫哥罗德1393年与之媾和，1397—1398年因德维纳土地与之决裂'),
        ('R008822', 'Lengvenis', '连格韦尼斯', 1407, 1412, 'probable', 'second tenure (ruwiki 1407–1408/1412)', '第二次在位（俄文维基作1407—1408/1412年）'),
        ('R008823', 'Vasily I of Moscow', '莫斯科的瓦西里一世', 1414, 1425, 'probable', 'ruwiki from 1414 (enwiki 1408)', '俄文维基作1414年起（英文维基作1408年）'),
        ('R008824', 'Vasily II of Moscow', '莫斯科的瓦西里二世', 1425, 1462, 'probable', 'Vasily the Blind; Novgorod sheltered his rival Dmitry Shemyaka (to 1453)', '盲者瓦西里；诺夫哥罗德庇护其对手德米特里·舍米亚卡（至1453年）'),
        ('R008825', 'Ivan III of Moscow', '莫斯科的伊万三世', 1462, 1478, 'probable', 'Ivan the Great; took the title of sovereign of Novgorod (1478)', '伊万大帝；取诺夫哥罗德君主称号（1478年）')]:
    R(NOV, rid, en, zh, s, e, VP, HS, **EX, cert=cert, src=RW, lst=LN, x_en=xe, x_zh=xz)
DEL('R008814', 'Dmitry of Tver was grand prince of Vladimir (1322–1326) but not prince of Novgorod, which Yuri of Moscow held in 1322–1325 (ruwiki "Новгородские князья"; enwiki "Prince of Novgorod"; S220)', src=RW)
for en, zh, s, e, cert, xe, xz in [
        ('Afanasy Danilovich', '阿法纳西·丹尼洛维奇', 1314, 1315, 'probable', 'brother of Yuri of Moscow; first tenure', '莫斯科之尤里之弟；第一次在位'),
        ('Mikhail of Tver', '特维尔的米哈伊尔', 1315, 1316, 'probable', 'second tenure, after defeating Novgorod at Torzhok', '于托尔若克击败诺夫哥罗德后第二次在位'),
        ('Afanasy Danilovich', '阿法纳西·丹尼洛维奇', 1318, 1322, 'probable', 'second tenure', '第二次在位'),
        ('Narimantas', '纳里曼塔斯', 1333, 1338, 'disputed', 'Gleb Gediminovich, a Lithuanian service prince given Ladoga, Oreshek and Korela (formally to 1348)', '格列布·格迪米诺维奇，立陶宛服役王公，受封拉多加、奥列霍夫与科列拉（形式上至1348年）'),
        ('Dmitry Konstantinovich', '德米特里·康斯坦丁诺维奇', 1359, 1363, 'probable', 'of Suzdal, as grand prince of Vladimir', '苏兹达尔王公，以弗拉基米尔大公身份'),
        ('Konstantin Dmitrievich', '康斯坦丁·德米特里耶维奇', 1408, 1414, 'probable', 'brother of Vasily I', '瓦西里一世之弟'),
        ('Vasily Shuysky', '瓦西里·舒伊斯基', 1455, 1456, 'disputed', 'Vasily Vasilyevich Grebyonka, a Suzdal prince serving Novgorod; commanded its northern army again in 1471', '瓦西里·瓦西里耶维奇·格列边卡，效力诺夫哥罗德之苏兹达尔王公；1471年再统其北军'),
        ('Mikhail Olelkovich', '米哈伊尔·奥列利科维奇', 1470, 1471, 'probable', 'a Gediminid of Kiev invited by the Lithuanian party (November 1470 – March 1471)', '受立陶宛派邀请之基辅格迪米纳斯家王公（1470年11月—1471年3月）')]:
    R(NOV, None, en, zh, s, e, VP, HS, **EX, cert=cert, src=R_, lst=LN, x_en=xe, x_zh=xz)

# --- Tver (ruwiki "Великое княжество Тверское", list of rulers; enwiki "Prince of Tver")
LT = ('ruwiki "Великое княжество Тверское" (list of rulers); enwiki "Prince of Tver"', '俄文维基“特维尔大公国”（统治者列表）；英文维基“特维尔王公”')
for rid, en, zh, s, e, t, kw, xe, xz in [
        ('R009836', 'Yaroslav Yaroslavich', '雅罗斯拉夫·雅罗斯拉维奇', 1247, 1271, PW, dict(sp='circa', ep='exact'), 'grand prince of Vladimir from 1264 (1263 in ruwiki); died 1271 (ruwiki gives 16 September 1272 for his death)', '1264年（俄文维基作1263年）起为弗拉基米尔大公；卒于1271年（俄文维基作1272年9月16日卒）'),
        ('R009837', 'Svyatoslav Yaroslavich', '斯维亚托斯拉夫·雅罗斯拉维奇', 1271, 1285, PW, dict(sp='exact', ep='circa'), 'died 1282/1285', '卒于1282/1285年'),
        ('R009838', 'Mikhail I', '米哈伊尔一世', 1285, 1318, PW, dict(sp='circa', ep='exact'), 'Mikhail Yaroslavich; from 1282/1285; grand prince of Vladimir from 1304; executed at the Horde (22 November 1318)', '米哈伊尔·雅罗斯拉维奇；1282/1285年起；1304年起为弗拉基米尔大公；于汗廷被处死（1318年11月22日）'),
        ('R009839', 'Dmitry Mikhailovich', '德米特里·米哈伊洛维奇', 1318, 1326, PW, EX, 'the Fearsome Eyes; grand prince of Vladimir from 1322', '“威目”；1322年起为弗拉基米尔大公'),
        ('R009840', 'Alexander I', '亚历山大一世', 1326, 1327, GP, EX, 'Alexander Mikhailovich; first styled grand prince of Tver (ruwiki; Klug doubts the early uses); fled after the rising', '亚历山大·米哈伊洛维奇；首称特维尔大公（俄文维基；克卢格疑其早期用例）；起义后出奔'),
        ('R009841', 'Konstantin Mikhailovich', '康斯坦丁·米哈伊洛维奇', 1327, 1338, GP, EX, 'first tenure; yielded to his brother', '第一次在位；让位于其兄'),
        ('R009842', 'Alexander I', '亚历山大一世', 1338, 1339, GP, EX, 'second tenure; executed at the Horde with his son Fyodor (28 October 1339)', '第二次在位；与其子费奥多尔于汗廷被处死（1339年10月28日）'),
        ('R009843', 'Konstantin Mikhailovich', '康斯坦丁·米哈伊洛维奇', 1339, 1345, GP, EX, 'second tenure; died at the Horde', '第二次在位；卒于汗廷'),
        ('R009844', 'Vsevolod Alexandrovich', '弗谢沃洛德·亚历山德罗维奇', 1345, 1349, GP, EX, 'of Kholm; confirmed by the khan (1347); yielded to his uncle', '霍尔姆王公；经可汗确认（1347年）；让位于其叔'),
        ('R009845', 'Vasily Mikhailovich', '瓦西里·米哈伊洛维奇', 1349, 1368, GP, EX, 'of Kashin', '卡申王公'),
        ('R009846', 'Mikhail II Alexandrovich', '米哈伊尔二世·亚历山德罗维奇', 1368, 1399, GP, EX, 'held the khan\'s patent for Vladimir (1371) and for the grand principality of Tver (1382); died 26 August 1399', '得可汗对弗拉基米尔（1371年）与特维尔大公国（1382年）之敕书；卒于1399年8月26日'),
        ('R009847', 'Ivan Mikhailovich', '伊万·米哈伊洛维奇', 1399, 1425, GP, EX, 'died 22 May 1425', '卒于1425年5月22日'),
        ('R009848', 'Alexander II Ivanovich', '亚历山大二世·伊万诺维奇', 1425, 1425, GP, EX, 'died of the plague (25 October 1425)', '死于瘟疫（1425年10月25日）'),
        ('R009849', 'Yuri Alexandrovich', '尤里·亚历山德罗维奇', 1425, 1425, GP, EX, 'died of the plague (26 November 1425)', '死于瘟疫（1425年11月26日）'),
        ('R009850', 'Boris Alexandrovich', '鲍里斯·亚历山德罗维奇', 1425, 1461, GP, EX, 'allied with Vytautas and then Vasily II; died 10 February 1461', '先后与维陶塔斯及瓦西里二世结盟；卒于1461年2月10日'),
        ('R009851', 'Mikhail III Borisovich', '米哈伊尔三世·鲍里索维奇', 1461, 1485, GP, EX, 'fled to Lithuania when Ivan III took Tver (1485)', '伊万三世取特维尔时奔立陶宛（1485年）')]:
    R(TVE, rid, en, zh, s, e, t, **kw, src=RW + (';' + BRIT_TVE if rid == 'R009851' else ''), lst=LT, x_en=xe, x_zh=xz)

# --- Nizhny Novgorod-Suzdal (ruwiki "Нижегородско-Суздальское великое княжество", "Борис Константинович"; enwiki; D7 a)
LNN = ('ruwiki "Нижегородско-Суздальское великое княжество"; enwiki "Principality of Nizhny Novgorod-Suzdal"', '俄文维基“下诺夫哥罗德—苏兹达尔大公国”；英文维基“下诺夫哥罗德—苏兹达尔公国”')
for rid, en, zh, s, e, xe, xz in [
        ('R013244', 'Konstantin Vasilyevich', '康斯坦丁·瓦西里耶维奇', 1341, 1355, 'of Suzdal; capital at Nizhny Novgorod from 1350', '苏兹达尔王公；1350年起以下诺夫哥罗德为都'),
        ('R013245', 'Andrey', '安德烈·康斯坦丁诺维奇', 1355, 1365, 'Andrei Konstantinovich; his brother Boris governed Nizhny Novgorod from 1363', '安德烈·康斯坦丁诺维奇；其弟鲍里斯1363年起治下诺夫哥罗德'),
        ('R013246', 'Boris', '鲍里斯·康斯坦丁诺维奇', 1365, 1365, 'Boris Konstantinovich, first tenure, with his own patent; yielded to Dmitry and Moscow\'s army', '鲍里斯·康斯坦丁诺维奇，第一次在位，自有敕书；让位于德米特里与莫斯科之军'),
        ('R013247', 'Dmitry', '德米特里·康斯坦丁诺维奇', 1365, 1383, 'Dmitry Konstantinovich; grand prince of Vladimir 1359/1360–1363', '德米特里·康斯坦丁诺维奇；1359/1360—1363年为弗拉基米尔大公'),
        ('R013248', 'Boris', '鲍里斯·康斯坦丁诺维奇', 1383, 1392, 'second tenure; the boyars opened the city to Vasily I (1392)', '第二次在位；贵族向瓦西里一世开城（1392年）')]:
    R(NNS, rid, en, zh, s, e, GP, **EX, src=RW + ';' + BRIT_SUZ, lst=LNN, x_en=xe, x_zh=xz)
R(NNS, None, 'Daniil Borisovich', '达尼尔·鲍里索维奇', 1411, 1414, GP, **EX, src=R_ + ';' + BRE_NNS, lst=LNN, x_en='with his brother Ivan Tugoy Luk; won at Lyskovo (1411), patent of Khan Jalal ad-Din (1412)', x_zh='与其弟伊万·图戈伊·卢克共同；胜于雷斯科沃（1411年），得贾拉勒丁汗敕书（1412年）')

# --- Pskov (ruwiki "Псковские князья"; enwiki "Pskov Republic"; D3 a: princes as heads of state; D6 a: Moscow's governors from 1399 not listed)
LP = ('ruwiki "Псковские князья"; enwiki "Pskov Republic"', '俄文维基“普斯科夫王公”；英文维基“普斯科夫共和国”')
for en, zh, s, e, kw, cert, xe, xz in [
        ('Andrei Olgerdovich', '安德烈·奥尔格尔多维奇', 1348, 1349, EX, 'probable', 'son of Algirdas; prince of Pskov from 1342, first tenure', '阿尔吉尔达斯之子；1342年起为普斯科夫王公，第一次在位'),
        ('Yevstafy Fyodorovich', '叶夫斯塔菲·费奥多罗维奇', 1349, 1356, EX, 'probable', 'of Izborsk; first tenure', '伊兹博尔斯克王公；第一次在位'),
        ('Vasily Budivolna', '瓦西里·布季沃尔纳', 1356, 1358, EX, 'disputed', 'a Lithuanian prince', '立陶宛王公'),
        ('Yevstafy Fyodorovich', '叶夫斯塔菲·费奥多罗维奇', 1358, 1360, EX, 'probable', 'second tenure', '第二次在位'),
        ('Alexander', '亚历山大', 1360, 1369, dict(sp='circa', ep='circa'), 'disputed', 'also named Boris; c. 1360 – c. 1369', '又名鲍里斯；约1360—约1369年'),
        ('Matvei', '马特维', 1375, 1377, dict(sp='circa', ep='exact'), 'disputed', 'before 1375 to 1377', '1375年前至1377年'),
        ('Andrei Olgerdovich', '安德烈·奥尔格尔多维奇', 1377, 1386, EX, 'probable', 'second tenure; fought for Moscow at Kulikovo (1380)', '第二次在位；为莫斯科战于库利科沃（1380年）'),
        ('Ivan Andreevich', '伊万·安德烈耶维奇', 1386, 1394, EX, 'probable', 'son of Andrei Olgerdovich', '安德烈·奥尔格尔多维奇之子'),
        ('Andrei Olgerdovich', '安德烈·奥尔格尔多维奇', 1394, 1399, EX, 'probable', 'third tenure; Pskov then asked Vasily I for a prince', '第三次在位；其后普斯科夫向瓦西里一世求王公')]:
    R(PSK, None, en, zh, s, e, VP, HS, **kw, cert=cert, src=R_, lst=LP, x_en=xe, x_zh=xz)

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 3. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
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
def RUS_COMMON(pid, gov, gov_en, gov_zh, src=W):
    A(pid, 'government_type', gov, '', 0, 0, T, gov_en, gov_zh, src=src)
    A(pid, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Eastern Orthodox Christianity under the metropolitan of Kiev (of Moscow from 1325)', '东正教，隶基辅都主教（1325年起驻莫斯科）', src=src)
    A(pid, 'language', 'lang.old_east_slavic', 'official', 0, 0, T, 'Old East Slavic (Old Russian), the language of charters and chronicles', '古东斯拉夫语（古俄语），特许状与编年史之语言', src=src)
    A(pid, 'language', 'lang.church_slavonic', 'liturgical', 0, 0, F, 'Church Slavonic', '教会斯拉夫语', src=src)
    A(pid, 'ethnic_group', 'eth.rus', 'ruling', 0, 0, T, 'The Rus\' (Rurikid princes and Rus\' boyars)', '罗斯人（留里克诸王公与罗斯贵族）', src=src)
RUS_COMMON(VSU, 'gov.mon', 'Monarchy of the Yurievichi; from 1238 a grand principality granted by the khan\'s patent among the Vsevolodovichi', '尤里系之君主制；1238年起为可汗以敕书在弗谢沃洛德系间授予之大公国', src=WR)
A(VSU, 'capital', 'place.suzdal', 'seat', 0, 1157, T, 'Suzdal', '苏兹达尔', src=WR)
A(VSU, 'capital', 'place.vladimir', 'seat', 1157, 0, F, 'Vladimir on the Klyazma; after 1263 the grand princes lived in their own appanages', '克利亚济马河畔之弗拉基米尔；1263年后诸大公居于各自分封领', src=WR)
RUS_COMMON(RYA, 'gov.mon', 'Monarchy of Yaroslav Sviatoslavich\'s line; grand princes from the 13th century', '雅罗斯拉夫·斯维亚托斯拉维奇一系之君主制；13世纪起称大公', src=RW)
A(RYA, 'capital', 'place.murom', 'seat', 0, 1153, T, 'Murom, the senior seat of the Murom-Ryazan land', '穆罗姆—梁赞土地之长位穆罗姆', cert='disputed', src=R_)
A(RYA, 'capital', 'place.staraya_ryazan', 'seat', 1153, 1237, F, 'Ryazan (Old Ryazan), the senior seat from the 1150s', '1150年代起为长位之梁赞（旧梁赞）', src=R_)
A(RYA, 'capital', 'place.ryazan', 'seat', 1237, 0, F, 'Pereyaslavl-Ryazansky, the princes\' seat after Batu\'s sack (the capital in name from the mid-14th century)', '拔都劫掠后诸王公驻地佩列亚斯拉夫尔—梁赞斯基（14世纪中叶起名义上为都）', cert='disputed', src=R_ + ';' + VLE_RYA)
RUS_COMMON(NOV, 'gov.rep.oligarchic', 'Oligarchic republic: the veche chose the posadnik, the tysyatsky and the archbishop and contracted with the prince (D3 a)', '寡头共和制：市民大会选举市长、千夫长与大主教，并与王公订约（D3 a）', src=WR)
A(NOV, 'capital', 'place.novgorod', 'seat', 0, 0, T, 'Novgorod the Great', '大诺夫哥罗德')
RUS_COMMON(TVE, 'gov.mon', 'Monarchy of the Yaroslavichi of Tver, the grand prince over the appanage princes of Kashin, Kholm and Mikulin', '特维尔雅罗斯拉维奇系之君主制，大公统辖卡申、霍尔姆与米库林诸分封王公', src=RW)
A(TVE, 'capital', 'place.tver', 'seat', 0, 0, T, 'Tver', '特维尔', src=RW)
RUS_COMMON(NNS, 'gov.mon', 'Grand principality of the Suzdal princes under the khan\'s patent', '可汗敕书下苏兹达尔诸王公之大公国', src=RW)
A(NNS, 'capital', 'place.suzdal', 'seat', 0, 1350, T, 'Suzdal', '苏兹达尔', src=RW)
A(NNS, 'capital', 'place.nizhny_novgorod', 'seat', 1350, 0, F, 'Nizhny Novgorod, the capital from 1350', '1350年起为都之下诺夫哥罗德', src=RW)
RUS_COMMON(PSK, 'gov.rep.oligarchic', 'Oligarchic republic: the veche, the posadniks and the council of lords, with a prince commanding the army (D3 a)', '寡头共和制：市民大会、市长与贵族会议，另有统军之王公（D3 a）', src=WR)
A(PSK, 'capital', 'place.pskov', 'seat', 0, 0, T, 'Pskov', '普斯科夫')

# ------------------------------------------------------------------ 4. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude, about 3–4 people per km² in the settled north-east and far fewer in Novgorod\'s northern lands; no census or published total survives).',
        '人口：估计（数量级，东北部定居区约每平方公里3至4人，诺夫哥罗德北方土地远低于此；无户口亦无已刊总数存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh, psrc=W):
    return (a, ay, am, asrc, ac, p, py, 'estimate', psrc, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh, src=W):
    return M(a, ay, 'estimate', src, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh)
TVA = ('the enwiki infobox figure of 28,450 km² for the principality (ruwiki: about 28.5 thousand km², 320 km long); Cliopatria\'s "Tver" polygon (7.1 thousand km²) covers the town district only.',
       '英文维基信息框所载公国面积28,450平方公里（俄文维基：约2.85万平方公里，长320公里）；Cliopatria之“Tver”多边形（7.1千平方公里）仅含城区。')
NNA = ('the Suzdal, Gorodets and Nizhny Novgorod lands from the Klyazma to the Sura (Kuchkin\'s map in ruwiki); Cliopatria\'s "Nizhny Novgorod" polygon (5.4 thousand km²) covers the town district only.',
       '自克利亚济马河至苏拉河之苏兹达尔、戈罗杰茨与下诺夫哥罗德土地（俄文维基所引库奇金地图）；Cliopatria之“Nizhny Novgorod”多边形（5.4千平方公里）仅含城区。')
MEAS = {
    VSU: [G(245.4, 1140, 0.7, 'Principality of Rostov-Suzdal', '1126–1226'),
          G(245.4, 1165, 0.8, 'Principality of Rostov-Suzdal', '1126–1226'),
          G(245.4, 1195, 0.9, 'Principality of Rostov-Suzdal', '1126–1226', 'The polygon includes the appanages of Rostov, Pereslavl and Yuriev.', '该多边形含罗斯托夫、佩列斯拉夫尔与尤里耶夫诸分封领。'),
          G(250.6, 1230, 1.0, 'Principality of Rostov-Suzdal', '1227–1235'),
          E(230, 1250, 0.7, 'the grand principality with its appanages between Cliopatria\'s 1236–1240 (250.5) and 1294–1304 (215.2) polygons; none for 1241–1293.', 'Cliopatria 1236—1240年（250.5）与1294—1304年（215.2）多边形之间之大公国连同分封领；1241—1293年无图层。', src=CLIO),
          G(215.2, 1300, 0.7, 'Principality of Vladimir-Suzdal', '1294–1304', 'Cliopatria draws the grand principality without Tver and Moscow.', 'Cliopatria绘大公国不含特维尔与莫斯科。'),
          G(188.9, 1320, 0.65, 'Principality of Vladimir-Suzdal', '1314–1332')],
    RYA: [E(85, 1140, 0.3, 'Cliopatria\'s "Principality of Ryazan" (65.3 thousand km², 1099–1226) with the Murom land (no polygon).', 'Cliopatria之“Principality of Ryazan”（65.3千平方公里，1099—1226年）连同穆罗姆土地（无多边形）。', src=CLIO),
          G(65.3, 1180, 0.28, 'Principality of Ryazan', '1099–1226'),
          G(65.4, 1230, 0.3, 'Principality of Ryazan', '1227–1235'),
          E(55, 1300, 0.2, 'the Ryazan land without Kolomna (lost 1301); Cliopatria has no layer for 1241–1452.', '不含科洛姆纳（1301年失）之梁赞土地；Cliopatria于1241—1452年无图层。'),
          E(55, 1380, 0.25, 'the Ryazan land under Oleg Ivanovich; Cliopatria has no layer for 1241–1452.', '奥列格·伊万诺维奇治下之梁赞土地；Cliopatria于1241—1452年无图层。'),
          E(55, 1430, 0.27, 'the Ryazan land with Pronsk as a rival appanage; Cliopatria has no layer for 1241–1452.', '连同普龙斯克争位分封领之梁赞土地；Cliopatria于1241—1452年无图层。'),
          E(42, 1490, 0.32, 'the grand principality with Pronsk (from 1483); Cliopatria\'s "Ryazan" polygon (17.0 thousand km², 1453–1520) draws the core only.', '连同普龙斯克（1483年起）之大公国；Cliopatria之“Ryazan”多边形（17.0千平方公里，1453—1520年）仅绘核心。')],
    NOV: [G(542.3, 1160, 0.4, 'Novgorod Republic', '1139–1187'),
          G(542.3, 1210, 0.45, 'Novgorod Republic', '1202–1215'),
          G(480.6, 1290, 0.45, 'Novgorod Republic', '1285–1293', 'No polygon for 1241–1284.', '1241—1284年无多边形。'),
          G(1427.9, 1320, 0.5, 'Novgorod Republic', '1314–1325', 'From 1314 Cliopatria draws the northern lands (Zavolochye, the Pechora and the White Sea coast).', 'Cliopatria自1314年起绘北方土地（扎沃洛奇耶、伯朝拉与白海沿岸）。'),
          G(1490.3, 1360, 0.55, 'Novgorod Republic', '1344–1374'),
          G(1490.8, 1460, 0.52, 'Novgorod Republic', '1440–1462', '1461.5 thousand km² in 1463–1467 after the Dvina losses.', '德维纳失地后1463—1467年为1461.5千平方公里。')],
    TVE: [E(28.45, 1280, 0.15, *TVA, src=W), E(28.45, 1315, 0.2, *TVA, src=W), E(28.45, 1350, 0.18, *TVA, src=W),
          E(28.45, 1385, 0.22, *TVA, src=W), E(28.45, 1430, 0.25, *TVA, src=W), E(28.45, 1470, 0.26, *TVA, src=W)],
    NNS: [E(80, 1350, 0.31, *NNA), E(80, 1375, 0.35, *NNA), E(70, 1412, 0.28, 'the Nizhny Novgorod and Gorodets lands held by the Borisovichi.', '鲍里索维奇兄弟所据之下诺夫哥罗德与戈罗杰茨土地。')],
    PSK: [G(22.6, 1370, 0.15, 'Pskov Republic', '1285–1421', 'The legacy figure of 55 thousand km² is the area of the modern Pskov oblast.', '旧数据之5.5万平方公里为今普斯科夫州面积。'),
          G(21.8, 1430, 0.17, 'Pskov Republic', '1422–1439'),
          G(21.7, 1490, 0.2, 'Pskov Republic', '1482–1506')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
GRADED = LEG
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 5. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Battle of Lipitsa', '利皮察之战', 'evt.battle', 1216, 1216, [(VSU, 'party', ''), (NOV, 'party', '')],
     'Mstislav the Bold with Novgorod, Smolensk and Konstantin of Rostov routed his brothers Yuri II and Yaroslav (21 April 1216); Konstantin became grand prince of Vladimir.', '勇者姆斯季斯拉夫率诺夫哥罗德、斯摩棱斯克与罗斯托夫之康斯坦丁击溃其兄弟尤里二世与雅罗斯拉夫（1216年4月21日）；康斯坦丁成为弗拉基米尔大公。', dict(wikidata='Q4262569')),
    ('Siege of Ryazan (1237)', '梁赞之围（1237年）', 'evt.siege', 1237, 1237, [(RYA, 'party', 'phase'), (MONG, 'party', '')],
     'Batu\'s army stormed and burnt Ryazan (21 December 1237) and killed Yuri Igorevich; the city was never rebuilt on its old site.', '拔都之军攻陷并焚毁梁赞（1237年12月21日），杀尤里·伊戈列维奇；该城未于旧址重建。', dict(wikidata='Q1981024')),
    ('Siege of Vladimir (1238)', '弗拉基米尔之围（1238年）', 'evt.siege', 1238, 1238, [(VSU, 'party', 'phase'), (MONG, 'party', '')],
     'The Mongols took and burnt Vladimir (7 February 1238); Yuri II was killed with his army on the Sit (4 March).', '蒙古人攻取并焚毁弗拉基米尔（1238年2月7日）；尤里二世与其军于锡季河阵亡（3月4日）。', {}),
    ('Battle of the Neva', '涅瓦河之战', 'evt.battle', 1240, 1240, [(NOV, 'party', 'phase'), (SWE, 'party', '')],
     'Alexander Yaroslavich of Novgorod defeated a Swedish landing at the mouth of the Izhora (15 July 1240), whence his name Nevsky.', '诺夫哥罗德之亚历山大·雅罗斯拉维奇于伊若拉河口击败登陆之瑞典军（1240年7月15日），由是得“涅夫斯基”之名。', dict(wikidata='Q521799')),
    ('Battle on the Ice', '冰上之战', 'evt.battle', 1242, 1242, [(NOV, 'party', '')],
     'Alexander Nevsky\'s Novgorod army defeated the Livonian knights and their Estonian levies on Lake Peipus (5 April 1242).', '亚历山大·涅夫斯基之诺夫哥罗德军于楚德湖击败利沃尼亚骑士及其爱沙尼亚兵（1242年4月5日）。', dict(wikidata='Q14689')),
    ('Battle of Wesenberg (1268)', '拉科沃尔之战（1268年）', 'evt.battle', 1268, 1268, [(NOV, 'party', ''), (VSU, 'party', '')],
     'The Novgorodians with Dmitry of Pereslavl and Dovmont of Pskov fought the Livonian Order and the Danes near Rakvere (18 February 1268).', '诺夫哥罗德人联合佩列斯拉夫尔之德米特里与普斯科夫之多夫蒙特于拉科沃尔附近与利沃尼亚骑士团及丹麦人交战（1268年2月18日）。', dict(wikidata='Q1464428')),
    ('Battle of Bortenevo', '博尔捷涅沃之战', 'evt.battle', 1317, 1317, [(TVE, 'party', ''), (MOS, 'party', '')],
     'Mikhail of Tver defeated Yuri of Moscow and the Tatar Kavgady (22 December 1317) and captured Yuri\'s wife Konchaka, whose death in Tver led to Mikhail\'s execution.', '特维尔之米哈伊尔击败莫斯科之尤里与鞑靼人卡夫加迪（1317年12月22日），俘尤里之妻孔恰卡，其死于特维尔致米哈伊尔被处死。', dict(source='ruwiki;enwiki')),
    ('Treaty of Nöteborg', '奥列霍夫条约', 'evt.treaty', 1323, 1323, [(NOV, 'party', ''), (SWE, 'party', '')],
     'Novgorod and Sweden fixed their first border across the Karelian isthmus at Oreshek (12 August 1323).', '诺夫哥罗德与瑞典于奥列霍夫首次划定横贯卡累利阿地峡之边界（1323年8月12日）。', dict(wikidata='Q853685')),
    ('Tver Uprising of 1327', '1327年特维尔起义', 'evt.revolt', 1327, 1327, [(TVE, 'party', 'phase'), (VSU, 'party', ''), (GH, 'party', '')],
     'The people of Tver killed the khan\'s envoy Chol Khan and his men (15 August 1327); a Horde army with Ivan of Moscow ravaged the land and Alexander fled to Pskov.', '特维尔民众杀可汗使者乔尔汗及其部众（1327年8月15日）；金帐汗国之军偕莫斯科之伊万蹂躏其地，亚历山大奔普斯科夫。', dict(wikidata='Q4453239')),
    ('Treaty of Bolotovo', '博洛托沃条约', 'evt.treaty', 1348, 1348, [(PSK, 'party', 'start'), (NOV, 'party', 'phase')],
     'Novgorod renounced sending posadniks and judges to Pskov, recognising its independence (Yanin dates the agreement 1329).', '诺夫哥罗德放弃向普斯科夫派遣市长与法官，承认其独立（亚宁定该协议于1329年）。', dict(wikidata='Q2518826', source='enwiki;ruwiki;' + BRIT_PSK)),
    ('Battle of Skornishchevo', '斯科尔尼谢沃之战', 'evt.battle', 1371, 1371, [(RYA, 'party', ''), (MOS, 'party', '')],
     'Dmitry Donskoy\'s army under Dmitry Bobrok defeated Oleg of Ryazan (14 December 1371), who lost his throne to Vladimir of Pronsk for a year.', '德米特里·顿斯科伊之军由德米特里·博布罗克率领击败梁赞之奥列格（1371年12月14日），奥列格失位于普龙斯克之弗拉基米尔一年。', dict(wikidata='Q56063201')),
    ('Battle on the Pyana River', '皮亚纳河之战', 'evt.battle', 1377, 1377, [(NNS, 'party', ''), (GH, 'party', '')],
     'Arapsha\'s Tatars surprised and destroyed the Nizhny Novgorod and Muscovite army on the Pyana (2 August 1377) and burnt Nizhny Novgorod.', '阿拉普沙之鞑靼人于皮亚纳河突袭并歼灭下诺夫哥罗德与莫斯科之军（1377年8月2日），焚下诺夫哥罗德。', {}),
    ('Muscovite annexation of Nizhny Novgorod', '莫斯科吞并下诺夫哥罗德', 'evt.annexation', 1392, 1392, [(NNS, 'party', 'end'), (MOS, 'party', '')],
     'Vasily I bought Tokhtamysh\'s patent for Nizhny Novgorod; its boyars opened the gates and Boris Konstantinovich was taken to Suzdal.', '瓦西里一世购得脱脱迷失对下诺夫哥罗德之敕书；其贵族开城，鲍里斯·康斯坦丁诺维奇被送往苏兹达尔。', dict(source='enwiki;' + BRIT_SUZ)),
    ('Battle of Lyskovo', '雷斯科沃之战', 'evt.battle', 1411, 1411, [(NNS, 'party', 'start'), (MOS, 'party', '')],
     'Daniil and Ivan Borisovich with Bulgar, Jukotin and Mordvin princes defeated Peter Dmitrievich\'s Muscovite army (15 January 1411) and retook Nizhny Novgorod.', '达尼尔与伊万·鲍里索维奇偕保加尔、茹科京与莫尔多瓦诸王公击败彼得·德米特里耶维奇之莫斯科军（1411年1月15日），收复下诺夫哥罗德。', dict(source='ruwiki;' + BRE_NNS)),
    ('Treaty of Yazhelbitsy', '雅热尔比齐条约', 'evt.treaty', 1456, 1456, [(NOV, 'party', 'phase'), (MOS, 'party', '')],
     'After its defeat at Rusa, Novgorod accepted Vasily II\'s terms (February 1456): no shelter for his enemies, no foreign policy or laws of its own, the grand prince\'s court of last instance and seal.', '诺夫哥罗德败于鲁萨后接受瓦西里二世之条件（1456年2月）：不庇护其敌，不得自主外交与立法，以大公为终审法庭并用其印。', dict(wikidata='Q4536370', source='enwiki;ruwiki;' + EBS_NOV)),
    ('Battle of Shelon', '舍隆河之战', 'evt.battle', 1471, 1471, [(NOV, 'party', ''), (MOS, 'party', '')],
     'Ivan III\'s army under Daniil Kholmsky routed the Novgorod levy on the Shelon (14 July 1471); the Korostyn peace followed (11 August).', '伊万三世之军由达尼尔·霍尔姆斯基率领于舍隆河击溃诺夫哥罗德民军（1471年7月14日）；其后订科罗斯滕和约（8月11日）。', dict(wikidata='Q2536997', source='enwiki;' + ERH_NOV)),
    ('Fall of Novgorod (1478)', '诺夫哥罗德之陷（1478年）', 'evt.annexation', 1478, 1478, [(NOV, 'party', 'end'), (MOS, 'party', '')],
     'Besieged by Ivan III, Novgorod recognised his direct rule (15 January 1478); the veche and the posadnik were abolished and the veche bell taken to Moscow.', '为伊万三世所围，诺夫哥罗德承认其直接统治（1478年1月15日）；废市民大会与市长，市民大会之钟被运往莫斯科。', dict(source='enwiki;' + ERH_NOV + ';' + EBS_NOV)),
    ('Fall of Tver (1485)', '特维尔之陷（1485年）', 'evt.annexation', 1485, 1485, [(TVE, 'party', 'end'), (MOS, 'party', '')],
     'Ivan III besieged Tver after Mikhail III\'s alliance with Casimir IV; the city surrendered (12 September 1485) and Mikhail fled to Lithuania.', '米哈伊尔三世与卡齐米日四世结盟后伊万三世围特维尔；该城投降（1485年9月12日），米哈伊尔奔立陶宛。', dict(source='ruwiki;' + BRIT_TVE)),
    ('Annexation of Pskov (1510)', '吞并普斯科夫（1510年）', 'evt.annexation', 1510, 1510, [(PSK, 'party', 'end'), (MOS, 'party', '')],
     'Vasily III summoned Pskov\'s posadniks to Novgorod and arrested them, declared Pskov his patrimony, removed the veche bell (13 January 1510) and deported about 300 families.', '瓦西里三世召普斯科夫诸市长至诺夫哥罗德而拘之，宣布普斯科夫为其世袭领地，取走市民大会之钟（1510年1月13日），迁徙约300户。', dict(source='ruwiki;enwiki;' + BRIT_PSK)),
    ('Annexation of Ryazan (1521)', '吞并梁赞（1521年）', 'evt.annexation', 1521, 1521, [(RYA, 'party', 'end'), (MOS, 'party', '')],
     'After Ivan V of Ryazan, arrested for dealings with the Crimean khan (1520), escaped to Lithuania, Vasily III annexed the grand principality.', '梁赞之伊万五世因通克里米亚汗被拘（1520年）而逃往立陶宛后，瓦西里三世吞并其大公国。', dict(source='enwiki;' + VLE_RYA))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E00576', RYA, 'party', '', source=W)
d.link_event('E00576', VSU, 'party', '', source=W)

# ------------------------------------------------------------------ 6. records (exclusions.csv)
REC = [dict(name_en='Principality of Murom after 1161', name_zh='1161年后之穆罗姆公国', start=1161, end=1200, outcome='i5_v3', related_polity_id=RYA, source='ruwiki;enwiki',
            reason_en='Tested (S217 C029, R1 a; D1 a): under Yuri Vladimirovich\'s line from 1161 Murom "invariably acted in alliance with" Vladimir (ruwiki): its campaigns of 1164–1232 '
                      '(Bulgar, Novgorod, Kolomna, Pronsk, Lipitsa) were Vladimir\'s wars, so it fails V3 like a dependant that fights only in its overlord\'s wars; after c. 1200 it falls under '
                      'the R1 filter (recorded with the north-eastern principalities); Vasily I took it by the khan\'s patent (1392) (S220)',
            reason_zh='经检验（S217 C029，R1 a；D1 a）：1161年起在尤里·弗拉基米罗维奇一系下，穆罗姆“始终与弗拉基米尔结盟行动”（俄文维基）：其1164—1232年之出征（保加尔、诺夫哥罗德、科洛姆纳、普龙斯克、利皮察）皆为弗拉基米尔之战，'
                      '故如仅参与宗主之战之附庸不符V3；约1200年后适用R1筛选（随东北诸公国记录）；瓦西里一世凭可汗敕书取之（1392年）（S220）'),
       dict(name_en='Principalities of the north-east and the Ryazan land after c. 1200 (Rostov, Yaroslavl, Uglich, Beloozero, Starodub, Galich-Merya, Pereslavl-Zalessky, Yuriev, Kostroma, Dmitrov, Mozhaysk, Gorodets, Suzdal before 1341, Shuya; the Moscow and Tver appanages; Murom, Pronsk and the other Ryazan appanages)',
            name_zh='约1200年后东北与梁赞土地诸公国（罗斯托夫、雅罗斯拉夫尔、乌格利奇、别洛焦尔斯克、斯塔罗杜布、加利奇—梅尔斯基、佩列斯拉夫尔—扎列斯基、尤里耶夫、科斯特罗马、德米特罗夫、莫扎伊斯克、戈罗杰茨、1341年前之苏兹达尔、舒亚；莫斯科与特维尔之分封领；穆罗姆、普龙斯克等梁赞分封领）',
            start=1207, end=1521, outcome='filter', related_polity_id=VSU, source='enwiki;ruwiki',
            reason_en='S217 C041 (R1 a: F1 from c. 1200): about 100 appanages and sub-appanages of the Vsevolodovichi and of the Ryazan house, whose princes held no grand-princely title and no '
                      'other units as dependants for about 25 years (I6 F2–F3); the Moscow and Tver appanages were members of their grand principalities (the S184 R4 a reading); Murom passed to '
                      'Moscow by the khan\'s patent (1392) and Pronsk to Ryazan (1483); Cliopatria\'s "Principality of Beloozero" (1294–1343) belongs here (S220)',
            reason_zh='S217 C041（R1 a：约1200年起适用F1）：弗谢沃洛德系与梁赞王室约百个分封领及次级分封领，其王公既无大公称号，亦未以其他单位为附庸约25年（I6 F2—F3）；莫斯科与特维尔之分封领为其大公国之成员（S184 R4 a解读）；'
                      '穆罗姆凭可汗敕书归莫斯科（1392年），普龙斯克归梁赞（1483年）；Cliopatria之“Principality of Beloozero”（1294—1343年）属此（S220）'),
       dict(name_en='Vyatka Land (Vyatka veche republic)', name_zh='维亚特卡地区（维亚特卡市民大会共和国）', start=1181, end=1489, outcome='i4', related_polity_id=NOV, source='ruwiki;enwiki',
            reason_en='Tested (S217 C036; D8 a): the settlement of 1181 rests on the 17th-century Tale of the Vyatchans; the chronicles first name Vyatka in 1374, and it is unknown whether it was '
                      'an independent state or a separatist frontier of Novgorod (ruwiki); its government (voivodes and the "whole Vyatka land") is known only from the siege of 1489; Vasily I gave it '
                      'to Yuri of Galich as an appanage (1402/1403) and Vasily II subjected it (1459) before Ivan III\'s conquest (1489): no succession or government of its own is attested (S220)',
            reason_zh='经检验（S217 C036；D8 a）：1181年之定居出于17世纪之《维亚特卡人记》；编年史首见维亚特卡于1374年，其为独立国家抑或诺夫哥罗德之分离边地尚不可知（俄文维基）；其政府（督军与“全维亚特卡土地”）仅见于1489年之围；'
                      '瓦西里一世以之分封加利奇之尤里（1402/1403年），瓦西里二世于伊万三世征服（1489年）前使之臣服（1459年）：无自主继承或政府之记载（S220）'),
       dict(name_en='Great Perm (Principality of Perm)', name_zh='大彼尔姆（彼尔姆公国）', start=1451, end=1505, outcome='i5_v1', related_polity_id=NOV, source='enwiki;ruwiki;' + RUB_PRM,
            reason_en='Tested (S217 C053; D8 a): a Komi land tributary to Novgorod (first mention 1323/1324); Vasily II appointed Mikhail Yermolayevich, of the Vym princes who governed Vychegda '
                      'Perm for Moscow, as its prince (1451); after Ivan III\'s campaign (1472) Mikhail ruled as a servant of the grand prince, and his son Matvei was replaced by a Muscovite governor '
                      '(1505): a prince appointed by the overlord fails V1; its settled core was about 9 thousand km² with about 6,000 people (ruwiki) (S220)',
            reason_zh='经检验（S217 C053；D8 a）：向诺夫哥罗德纳贡之科米人土地（首见于1323/1324年）；瓦西里二世以为莫斯科治维切格达彼尔姆之维姆王公家族之米哈伊尔·叶尔莫拉耶维奇为其王公（1451年）；伊万三世之役（1472年）后米哈伊尔以大公之仆身份统治，'
                      '其子马特维为莫斯科总督所代（1505年）：宗主所任命之王公不符V1；其定居核心约9千平方公里，人口约6,000（俄文维基）（S220）'),
       dict(name_en='Pskov under Novgorod before 1348', name_zh='1348年前诺夫哥罗德治下之普斯科夫', start=1137, end=1348, outcome='i1', related_polity_id=PSK, source='enwiki;ruwiki;' + BRIT_PSK,
            reason_en='D5 a: Pskov was part of the Novgorod land with wide autonomy until the Treaty of Bolotovo (1348), when Novgorod gave up appointing its posadniks (Britannica: full independence '
                      'in 1348). Disputed: Yanin dates the treaty 1329 and found no political dependence on Novgorod after 1137, and Dovmont\'s rule (1266–1299) and Rakovor (1268) began its actual '
                      'independence (enwiki); its self-declared independence of 1228–1242 ended in the Livonian occupation (S220)',
            reason_zh='D5 a：至博洛托沃条约（1348年）诺夫哥罗德放弃任命其市长前，普斯科夫为诺夫哥罗德土地之一部而享广泛自治（大英百科：1348年完全独立）。有争议：亚宁定该条约于1329年，并认为1137年后普斯科夫在政治上不依附诺夫哥罗德；'
                      '多夫蒙特之统治（1266—1299年）与拉科沃尔之战（1268年）开启其实际独立（英文维基）；其1228—1242年之自行宣布独立以利沃尼亚之占领告终（S220）'),
       dict(name_en='Grand principality of Vladimir under the Moscow princes', name_zh='莫斯科诸公治下之弗拉基米尔大公国', start=1331, end=1389, outcome='i5_v1', related_polity_id=VSU, source='enwiki;ruwiki',
            reason_en='From Ivan Kalita (1331) the khan\'s patent for Vladimir went to the princes of Moscow, who ruled its domain with their own (P00600), except for Dmitry of Suzdal in 1359/1360–1363 '
                      '(P00643\'s prince); Dmitry Donskoy bequeathed it as his patrimony (1389): no succession or government of its own (S220)',
            reason_zh='自伊万·卡利塔（1331年）起，可汗对弗拉基米尔之敕书归莫斯科诸公，彼等将其领地与本领一并治理（P00600），惟1359/1360—1363年为苏兹达尔之德米特里（P00643之王公）；德米特里·顿斯科伊以之作为世袭领地遗传（1389年）：无自主继承或政府（S220）'),
       dict(name_en='Later restorations of the Suzdal princes in Nizhny Novgorod (1420s, 1446–1447)', name_zh='苏兹达尔诸王公后来于下诺夫哥罗德之复辟（1420年代、1446—1447年）', start=1420, end=1447, outcome='defer',
            related_polity_id=NNS, source='ruwiki;enwiki',
            reason_en='D7 a: Daniil Borisovich\'s second reign (coins of c. 1423–1429; a patent from Ulugh Muhammad, discussed in Zolotoordynskoe obozrenie 2023) and the return of Fyodor and Vasily '
                      'Yurievich with Dmitry Shemyaka (1446–1447) are attested only in numismatic and secondary notes read through search extracts; to test with a dated chronicle account (S220)',
            reason_zh='D7 a：达尼尔·鲍里索维奇之第二次统治（约1423—1429年之钱币；乌卢格·穆罕默德之敕书，见《金帐汗国评论》2023年）与费奥多尔及瓦西里·尤里耶维奇偕德米特里·舍米亚卡之归来（1446—1447年），仅见于经搜索摘录读到之钱币学与二手记述；待以有纪年之编年史记载检验（S220）')]
for r in REC:
    d.add_exclusion(region_id=EE, start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 7. administrations (W10): none — the occupied years here (Ryazan 1207–1212 and 1456–1464, Nizhny Novgorod 1392–1411)
#     fall in polities of the data (Vladimir-Suzdal, Moscow) and need no row.

# ------------------------------------------------------------------ 8. relations
d.delete_relation(RYA, CHE, 'split_from', '1129', reason='start moved to 1127 (D1 a) (S220)', source=W)
d.delete_relation(RYA, GH, 'vassal_of', '1260', reason='re-dated with the gap of 1456–1464 (D2 a) (S220)', source=W)
d.delete_relation(NNS, MOS, 'merged_into', '1392', reason='re-dated to the end of the second span (D7 a) (S220)', source=W)
REL = [(VSU, MONG, 'vassal_of', 1243, 1260, 'Yaroslav II confirmed by Batu (1243); the khans\' patents.', '雅罗斯拉夫二世经拔都确认（1243年）；可汗之敕书。', 'probable'),
       (RYA, CHE, 'split_from', 1127, '', 'Yaroslav Sviatoslavich kept Murom and Ryazan after his expulsion from Chernigov.', '雅罗斯拉夫·斯维亚托斯拉维奇被逐出切尔尼戈夫后保有穆罗姆与梁赞。', 'probable'),
       (RYA, VSU, 'vassal_of', 1180, 1207, 'Roman Glebovich as Vsevolod III\'s dependant.', '罗曼·格列博维奇为弗谢沃洛德三世之附庸。', 'probable'),
       (RYA, MONG, 'vassal_of', 1243, 1260, 'Tribute after Batu\'s conquest.', '拔都征服后之贡赋。', 'probable'),
       (RYA, GH, 'vassal_of', 1260, 1456, 'Tribute and the khan\'s patent (yarlyk).', '贡赋与可汗之敕令（雅尔雷克）。', 'probable'),
       (RYA, LITH, 'vassal_of', 1427, 1430, 'Ivan Fyodorovich recognised Vytautas\' seniority (1427).', '伊万·费奥多罗维奇承认维陶塔斯之长位（1427年）。', 'disputed'),
       (RYA, MOS, 'vassal_of', 1464, 1521, 'Ruled in alliance with and dependence on Moscow by princes married into its house.', '由与莫斯科王室联姻之王公在与莫斯科之同盟与依附中统治。', 'disputed'),
       (NOV, MOS, 'vassal_of', 1456, 1478, 'The Treaty of Yazhelbitsy limits (foreign policy, laws, court, seal); not held in practice (D4 a).', '雅热尔比齐条约之限制（外交、立法、法庭、印信）；未行于实践（D4 a）。', 'disputed'),
       (NNS, MOS, 'split_from', 1341, '', 'The khan gave Nizhny Novgorod and Gorodets, held by Ivan Kalita with the grand principality of Vladimir, to Konstantin of Suzdal after Ivan\'s death.', '伊万·卡利塔卒后，可汗以其连同弗拉基米尔大公国所据之下诺夫哥罗德与戈罗杰茨授苏兹达尔之康斯坦丁。', 'probable'),
       (NNS, MOS, 'merged_into', 1414, '', 'Taken by Vasily I by the khan\'s patent (1392) and again by Yuri of Zvenigorod (1414).', '瓦西里一世凭可汗敕书取之（1392年），兹韦尼哥罗德之尤里再取之（1414年）。', 'probable'),
       (PSK, MOS, 'vassal_of', 1399, 1510, 'Moscow\'s governor-princes from 1399; the veche kept its own administration, wars and coinage.', '1399年起为莫斯科之总督王公；市民大会保有自身行政、战争与铸币。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, checked 2026-11-19); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(VSU, 'Principality of Rostov-Suzdal', 'same', 'Q83546', 'Snapshots 1056–1240 (167.1–250.6 thousand km²); the data has 1125–1331 (date_check: Cliopatria starts in 1056, inside Kievan Rus\')', '快照1056—1240年（167.1至250.6千平方公里）；本数据为1125—1331年（date_check：Cliopatria始于1056年，时属基辅罗斯）')
CW(VSU, 'Principality of Vladimir-Suzdal', 'same', 'Q83546', 'Snapshots 1294–1486 (3.0–215.2 thousand km²); the data ends in 1331, after which the layer is the Moscow princes\' grand-princely domain (S217 C051; date_check)', '快照1294—1486年（3.0至215.2千平方公里）；本数据止于1331年，其后该图层为莫斯科诸公之大公领地（S217 C051；date_check）')
CW(RYA, 'Principality of Ryazan', 'same', 'Q269109', 'Snapshots 1094–1240 (65.3–65.6 thousand km²); the data has 1127–1207, 1212–1456 and 1464–1521 (date_check: Cliopatria starts in 1094 and has no layer for 1241–1452)', '快照1094—1240年（65.3至65.6千平方公里）；本数据为1127—1207年、1212—1456年与1464—1521年（date_check：Cliopatria始于1094年，1241—1452年无图层）')
CW(RYA, 'Ryazan', 'same', 'Q269109', 'Snapshots 1453–1520 (17.0–17.4 thousand km²; the core only); the data has a gap 1456–1464 and ends in 1521 (S217 C068; date_check)', '快照1453—1520年（17.0至17.4千平方公里；仅核心）；本数据于1456—1464年中断，止于1521年（S217 C068；date_check）')
CW(NOV, 'Novgorod Republic', 'same', 'Q151536', 'Snapshots 1056–1481 (144.0–1599.4 thousand km²); the data has 1136–1478 (date_check: Cliopatria starts in 1056 with the Novgorod land and ends in 1481)', '快照1056—1481年（144.0至1599.4千平方公里）；本数据为1136—1478年（date_check：Cliopatria始于1056年之诺夫哥罗德土地，止于1481年）')
CW(TVE, 'Tver', 'same', 'Q2288', 'Snapshots 1294–1486 (7.0–7.2 thousand km²: the town district only; Wikidata item of the city); the data has c. 1247–1485', '快照1294—1486年（7.0至7.2千平方公里：仅城区；Wikidata条目为城市）；本数据为约1247—1485年')
CW(NNS, 'Nizhny Novgorod', 'same', 'Q891', 'Snapshots 1294–1394 (5.4 thousand km²: the town district only; Wikidata item of the city); the data has 1341–1392 and 1411–1414 (date_check: Cliopatria starts in 1294)', '快照1294—1394年（5.4千平方公里：仅城区；Wikidata条目为城市）；本数据为1341—1392年与1411—1414年（date_check：Cliopatria始于1294年）')
CW(PSK, 'Pskov Republic', 'same', 'Q317078', 'Snapshots 1285–1511 (21.7–22.6 thousand km²); the data has 1348–1510 (date_check: Cliopatria starts in 1285, with Dovmont)', '快照1285—1511年（21.7至22.6千平方公里）；本数据为1348—1510年（date_check：Cliopatria始于1285年，即多夫蒙特时期）')

# ------------------------------------------------------------------ 10. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #11 Kievan-age comparators
#     in G05/G06 (Georgia, Shirvan), #20 Roman Empire for the upper bound; Kievan Rus' (S218) and the S219 principalities for the regional scale.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Church and monastic charity only.', '仅有教会与修道院之慈善。')
OC = g('C', 'Ordinary for the Rus\' of its time.', '同时代罗斯之一般水平。')
RT = {}
RT[VSU] = [CC(g('B', 'Opolye farmland and Volga trade; new towns founded.', '奥波利耶农田与伏尔加河贸易；新建城镇。'), g('C', 'Yuri\'s wars for Kiev, mostly unsuccessful.', '尤里争基辅之战，多未成功。'), g('B', 'White-stone churches at Kideksha and Pereslavl.', '基杰克沙与佩列斯拉夫尔之白石教堂。'), TC,
              g('C', 'A prince over a newly colonised land.', '王公统辖新拓殖之地。'), SC),
           CC(g('B', 'Vladimir enriched by Volga trade.', '弗拉基米尔因伏尔加河贸易而富。'), g('B', 'Sacked Kiev (1169); campaigns against Volga Bulgaria.', '劫掠基辅（1169年）；征伏尔加保加尔。'), g('A', 'Dormition Cathedral, Golden Gates, Church of the Intercession on the Nerl.', '圣母安息大教堂、金门、涅尔利河圣母代祷教堂。'), TC,
              g('B', 'Andrei curbed the Rostov boyars; murdered 1174.', '安德烈抑制罗斯托夫贵族；1174年遇刺。'), SC),
           CC(g('B', 'The richest land of north-eastern Rus\'.', '罗斯东北最富庶之地。'), g('B', 'Dominated Ryazan, Murom and Novgorod.', '支配梁赞、穆罗姆与诺夫哥罗德。'), g('A', 'St Demetrius Cathedral; the Vladimir chronicle.', '圣德米特里大教堂；弗拉基米尔编年史。'), TC,
              g('B', 'Vsevolod held princes as dependants; grand-princely title.', '弗谢沃洛德以诸王公为附庸；大公称号。'), SC),
           CC(g('B', 'Prosperous until the Mongol invasion.', '蒙古入侵前繁荣。'), g('C', 'Defeated at Lipitsa; destroyed by Batu.', '败于利皮察；为拔都所灭。'), g('B', 'Nizhny Novgorod founded; churches at Suzdal and Yuriev.', '建下诺夫哥罗德；苏兹达尔与尤里耶夫之教堂。'), TC,
              g('C', 'Brothers\' rivalry for the throne.', '兄弟争位。'), SC),
           CC(g('C', 'Towns burnt; tribute to the Horde.', '城镇被焚；向金帐汗国纳贡。'), g('C', 'Princes served the khans; Nevsky\'s northern wars.', '诸王公效力于可汗；涅夫斯基之北方诸战。'), le('C', 'saints\' lives of Alexander Nevsky.', '亚历山大·涅夫斯基之圣徒传。'), TC,
              g('C', 'Grand princes appointed by the khan.', '大公由可汗任命。'), SC),
           CC(g('C', 'Recovery under heavy tribute.', '重税之下之恢复。'), g('D', 'Princes brought Tatar armies against each other.', '诸王公引鞑靼军相攻。'), OC, TC,
              g('D', 'Throne held from rival appanages.', '宝座由敌对分封领据有。'), SC),
           CC(g('C', 'Tver and Moscow outgrow Vladimir.', '特维尔与莫斯科超越弗拉基米尔。'), g('C', 'Moscow and Tver fight with Horde backing.', '莫斯科与特维尔借金帐汗国之助相争。'), g('C', 'Metropolitan\'s see moves to Moscow (1325).', '都主教座迁往莫斯科（1325年）。'), TC,
              g('D', 'Khan divided and reassigned the throne.', '可汗分割并改授宝座。'), SC)]
RT[RYA] = [CC(g('C', 'Oka farming and steppe-border trade.', '奥卡河农耕与草原边境贸易。'), g('C', 'Frontier wars with Cumans; Suzdal interventions.', '与库曼人之边境战；苏兹达尔之干预。'), le('C', 'saints\' lives of Murom.', '穆罗姆之圣徒传。'), TC,
              g('C', 'Brothers sharing one land.', '兄弟共领一地。'), SC),
           CC(g('C', 'Old Ryazan a prosperous town.', '旧梁赞为繁荣之城。'), g('C', 'Fought Vladimir, then served it.', '先与弗拉基米尔交战，后为其效力。'), OC, TC, g('C', 'Princes became Vsevolod\'s dependants.', '诸王公成为弗谢沃洛德之附庸。'), SC),
           CC(g('C', 'Recovery after Vsevolod\'s wars.', '弗谢沃洛德诸战后之恢复。'), g('D', 'Destroyed by Batu (1237).', '为拔都所毁（1237年）。'), OC, TC, g('D', 'Massacre of princes at Isady (1217).', '伊萨季屠杀诸王公（1217年）。'), SC),
           CC(g('D', 'Old Ryazan never rebuilt; frontier raids.', '旧梁赞未重建；边境劫掠。'), g('C', 'Lost Kolomna to Moscow (1301).', '失科洛姆纳于莫斯科（1301年）。'), le('C', 'no new record.', '无新记载。'), TC,
              g('D', 'Princes killed at the Horde.', '诸王公死于汗廷。'), SC),
           CC(g('C', 'Oka trade between steppe and forest.', '草原与森林间之奥卡河贸易。'), g('B', 'Oleg fought Moscow, Tatars and Lithuania; won at Vozha (1378) with Moscow.', '奥列格与莫斯科、鞑靼与立陶宛交战；与莫斯科同胜于沃扎河（1378年）。'), OC, TC,
              g('B', 'Oleg balanced Mamai, Lithuania and Moscow.', '奥列格周旋于马麦、立陶宛与莫斯科之间。'), SC),
           CC(g('C', 'Steppe raids hampered growth.', '草原劫掠阻碍发展。'), g('C', 'Pronsk rivals with Tatar help.', '普龙斯克之争位者借鞑靼之助。'), OC, TC, g('C', 'Treaties with Vytautas and Vasily II.', '与维陶塔斯及瓦西里二世订约。'), SC),
           CC(g('C', 'Peaceful ties with Moscow.', '与莫斯科关系和睦。'), g('C', 'Served in Moscow\'s wars.', '参与莫斯科之战。'), OC, TC, g('C', 'Regencies under Moscow\'s influence.', '莫斯科影响下之摄政。'), SC)]
RT[NOV] = [CC(g('B', 'Fur and Baltic trade with Gotland.', '毛皮与经哥得兰之波罗的海贸易。'), g('C', 'Withstood Andrei Bogolyubsky\'s siege (1170).', '抵御安德烈·博戈柳布斯基之围（1170年）。'), g('B', 'St George\'s Monastery; birch-bark letters.', '圣乔治修道院；桦树皮文书。'), TC,
              g('B', 'Veche chose posadnik and archbishop.', '市民大会选市长与大主教。'), SC),
           CC(g('B', 'Gotland and German merchants; the Peterhof.', '哥得兰与德意志商人；彼得霍夫商站。'), g('B', 'Lipitsa (1216) and the Neva (1240).', '利皮察之战（1216年）与涅瓦河之战（1240年）。'), g('B', 'The Novgorod First Chronicle.', '诺夫哥罗德第一编年史。'), TC,
              g('C', 'Princes invited and expelled; famine of 1230.', '王公屡请屡逐；1230年饥荒。'), SC),
           CC(g('B', 'Hanseatic trade grows despite tribute.', '纳贡之下汉萨贸易仍增长。'), g('B', 'The Ice (1242) and Rakovor (1268).', '冰上之战（1242年）与拉科沃尔之战（1268年）。'), g('B', 'Icons and the Sophia chronicle tradition.', '圣像与索菲亚编年传统。'), TC,
              g('B', 'Treaties binding the princes to Novgorod\'s terms.', '以条约约束王公守诺夫哥罗德之约。'), SC),
           CC(g('B', 'Fur trade from the northern lands.', '北方土地之毛皮贸易。'), g('C', 'Wars with Sweden ended at Oreshek (1323).', '与瑞典之战止于奥列霍夫（1323年）。'), g('B', 'Stone churches; Kalika\'s school of icon painting.', '石砌教堂；卡利卡之圣像画派。'), TC,
              g('B', 'Boyar republic with elected archbishop.', '选举大主教之贵族共和国。'), SC),
           CC(g('A', 'Hanseatic Peterhof; silver and furs; a leading economy of Rus\'.', '汉萨彼得霍夫商站；白银与毛皮；罗斯首要经济体之一。'), g('C', 'Lost the Dvina wars to Moscow.', '于德维纳诸战中败于莫斯科。'), g('A', 'Theophanes the Greek\'s frescoes; birch-bark literacy.', '希腊人狄奥凡之壁画；桦树皮文书之识字。'), TC,
              g('B', 'Posadnik colleges; the Novgorod Judicial Charter.', '市长团；诺夫哥罗德司法宪章。'), SC),
           CC(g('B', 'Trade continued under Moscow\'s pressure.', '莫斯科压力下贸易延续。'), g('D', 'Routed at the Shelon (1471).', '于舍隆河溃败（1471年）。'), g('B', 'Icon painting and chronicles continued.', '圣像画与编年史延续。'), TC,
              g('D', 'Factions split between Moscow and Lithuania.', '派系分裂于莫斯科与立陶宛之间。'), SC)]
RT[TVE] = [CC(g('C', 'Volga trade; refugees from Vladimir.', '伏尔加河贸易；来自弗拉基米尔之难民。'), g('C', 'Repelled Lithuanian raids.', '击退立陶宛之劫掠。'), g('C', 'New bishopric of Tver.', '新设特维尔主教区。'), TC,
              g('C', 'Prince over a growing appanage.', '王公统辖日增之分封领。'), SC),
           CC(g('B', 'Tver rivalled Moscow in wealth.', '特维尔之富可与莫斯科匹敌。'), g('B', 'Won at Bortenevo (1317).', '胜于博尔捷涅沃（1317年）。'), g('B', 'Tver chronicle; Mikhail\'s churches.', '特维尔编年史；米哈伊尔所建教堂。'), TC,
              g('C', 'Princes executed at the Horde.', '诸王公于汗廷被处死。'), SC),
           CC(g('D', 'Land ravaged after the 1327 rising.', '1327年起义后土地遭蹂躏。'), g('D', 'Crushed by the Horde and Moscow.', '为金帐汗国与莫斯科所镇压。'), OC, TC, g('D', 'Feuds between Kashin and Kholm.', '卡申与霍尔姆之争。'), SC),
           CC(g('C', 'Recovery; own coinage.', '恢复；自铸钱币。'), g('B', 'Mikhail fought Moscow with Lithuanian help.', '米哈伊尔借立陶宛之助与莫斯科交战。'), OC, TC, g('B', 'Patent for an independent grand principality (1382).', '得独立大公国之敕书（1382年）。'), SC),
           CC(g('B', 'Prosperous crafts and trade; Afanasy Nikitin\'s Tver.', '手工业与贸易兴盛；阿法纳西·尼基京之特维尔。'), g('C', 'Ignored Edigu\'s summons; cannon in use.', '无视额迪古之召；已用火炮。'), g('B', 'Tver chronicles and the Praise of Boris.', '特维尔编年史与《鲍里斯颂》。'), TC,
              g('B', 'Ivan and Boris absorbed the appanages.', '伊万与鲍里斯并吞诸分封领。'), SC),
           CC(g('C', 'Trade continued under Moscow\'s shadow.', '莫斯科阴影下贸易延续。'), g('C', 'Served Ivan III against Novgorod.', '为伊万三世征诺夫哥罗德。'), OC, TC, g('D', 'Boyars defected to Moscow.', '贵族投奔莫斯科。'), SC)]
RT[NNS] = [CC(g('B', 'Volga trade at Nizhny Novgorod.', '下诺夫哥罗德之伏尔加河贸易。'), g('C', 'Defended the Volga frontier.', '守卫伏尔加边境。'), g('B', 'The Laurentian Chronicle copied (1377).', '抄成拉夫连季编年史（1377年）。'), TC,
              g('C', 'Grand principality under the khan\'s patent.', '可汗敕书下之大公国。'), SC),
           CC(g('B', 'Coinage and Volga trade.', '铸币与伏尔加河贸易。'), g('C', 'Campaigns on Bulgar; defeat on the Pyana (1377).', '征保加尔；败于皮亚纳河（1377年）。'), g('B', 'The Laurentian Chronicle (1377).', '拉夫连季编年史（1377年）。'), TC,
              g('C', 'Brothers disputed the throne.', '兄弟争位。'), SC),
           CC(g('C', 'A war-torn Volga town.', '饱受战乱之伏尔加城镇。'), g('C', 'Won at Lyskovo with Tatar allies.', '偕鞑靼盟军胜于雷斯科沃。'), le('C', 'coins only.', '仅有钱币。'), TC, g('D', 'Rule by the khan\'s patent and Tatar troops.', '凭可汗敕书与鞑靼兵统治。'), SC)]
RT[PSK] = [CC(g('B', 'Baltic trade and crafts.', '波罗的海贸易与手工业。'), g('B', 'Held off the Livonian Order.', '抵御利沃尼亚骑士团。'), g('B', 'Pskov school of icons and churches.', '普斯科夫圣像与教堂学派。'), TC,
              g('B', 'Veche and posadniks; Lithuanian princes.', '市民大会与市长；立陶宛王公。'), SC),
           CC(g('B', 'Own coinage from 1425.', '1425年起自铸钱币。'), g('B', 'Wars with Livonia and Lithuania (1406–1409, 1426).', '与利沃尼亚及立陶宛之战（1406—1409、1426年）。'), g('B', 'Pskov chronicles and stone churches.', '普斯科夫编年史与石砌教堂。'), TC,
              g('B', 'Self-government beside Moscow\'s governor.', '于莫斯科总督之旁自治。'), SC),
           CC(g('B', 'Trade and crafts flourishing.', '贸易与手工业繁荣。'), g('C', 'Served Ivan III against Novgorod.', '为伊万三世征诺夫哥罗德。'), g('B', 'The Pskov architectural school at its height.', '普斯科夫建筑学派之鼎盛。'), TC,
              g('B', 'The Pskov Judicial Charter.', '普斯科夫司法宪章。'), SC)]
RSRC = {VSU: WR + ';' + BRIT_SUZ, RYA: RW + ';' + VLE_RYA, NOV: WR + ';' + ERH_NOV, TVE: RW + ';' + BRIT_TVE, NNS: RW + ';' + BRIT_SUZ, PSK: WR + ';' + BRIT_PSK}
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

# ------------------------------------------------------------------ 11. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
