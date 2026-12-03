"""S315 — S3-G14-B1: Kanem–Bornu and the Lake Chad basin — the Kanem–Bornu Empire (P00301) re-dated, re-phased and its ruler list checked;
the Bilala kingdom of Kanem (S314 C005, tested: passes, W12), the Sultanate of Damagaram (X1283, re-tested: passes from 1851, W12) and
Rabih az-Zubayr's state (S314 C041, planned add) added; the Daura lineages at Zango and Baure (X1295) re-tested and carried to the Stage 3
close; the Bilala sultanate of Yao and the al-Kanemi restoration at Dikwa recorded; the Niger lands of 1897–1900 and French-protected Bornu
(1900–1902) as administrations (W10). Standards v1.61.
Every ruler row checked against the English Wikipedia ("List of mais of Kanem–Bornu", with its table of eight scholars' chronologies; "List of
shehus of Bornu"; "Bilala dynasty"; "Sultanate of Damagaram"; "Rabih az-Zubayr"; "Fadlallah bin Rabih") and an independent list: WorldStatesmen
"Nigerian traditional states" (Borno from 1694, the shehus, Rabih and Fadlallah; Daura) and "Niger traditional states" (Damagaram), read
2026-11-29; for the mais before 1694 the published chronologies of Barth (1857), Lange (1984), Stewart (1989) and Bosworth (2012) as tabulated
in the enwiki list; independent extracts: Britannica "Bornu", World History Encyclopedia "Kanem-Bornu Empire", the Library of Congress country
study "Chad"; for Damagaram Salifou (1971), Koelle, Richardson and Nachtigal as summarised by africanhistoryextra.com, and Sowers and
Issoufou (ICRAF 1992); Cliopatria v0.21 ("Empire of Kanem", "Bornu Empire").
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk rows, administrations and ratings
(rubric v2.1). No flags (§7c: none attested as a state flag in the sources read; Rabih's battle flags are standards of his army).
PROPOSED 2026-11-29 (S315). Report notes/sessions/2026-11-29-S315-G14-B1.md. Templates: changes/S305_G13_B8.py, changes/S313_G13_G1b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of Kanem–Bornu: 'a' 1894: after Lekarawa (August 1893) and the fall of Kukawa the court installed Kyari at Geidam, who held the
     land beyond the Yobe and was beaten and executed by Rabih near Gashegar (February/March 1894); Sanda Wuduroma, proclaimed in the south,
     was taken within a month (losing the capital while holding territory is not a gap, §3.3a) | 'b' 1893 (the legacy end: Lekarawa and
     Kukawa).
  D2 The start of Kanem: 'a' c. 850 (century, disputed): first named by al-Ya'qubi (872) as the kingdom of the Zaghawa; the eleven Duguwa
     mais before Hummay are known only from the girgam (names and reign lengths; Cohen: no "real historical validity") and are not entered;
     traditional (nominal) start c. 700 (Susam) — as Ghana (750) and Gao (850) in G13 | 'b' keep c. 700 (the conventional date of enwiki and
     the references), first phase 700–1085.
  D3 The Bilala of Kanem: 'a' one polity c. 1380–c. 1630: independent sultans in Kanem after the capture of Njimi, and from Idris
     Katagarmabe's reconquest (c. 1507) tributary sultans who kept their own succession, rose in arms and made peace with Idris Alooma
     (I5 passes) until Wadai drove them to Lake Fitri (c. 1630); the sultanate of Yao after c. 1630 recorded `i4` | 'b' c. 1380–c. 1507
     only; the tributary years a member of Bornu (`i5_v3`).
  D4 Damagaram: 'a' a polity 1851–1899: Tanimun stopped the tribute, took Bornu's towns (Munio 1863) and fielded the region's strongest army,
     until the French took Zinder (30 July 1899); before 1851 Bornu invaded (c. 1839) and restored Ibrahim against Tanimun by a siege of
     Zinder (V1); nominal start 1731 | 'b' from c. 1812 (Sulayman's move to Zinder and the absorption of Bornu's western vassals), the
     interventions of 1839–1843 read as the overlord backing one side in a war within the house.
  D5 The Daura lineages at Zango and Baure (X1295): 'a' carried to the Stage 3 close (deferred, V40): dated kings in WorldStatesmen and
     Britannica's "rival Hausa kingdoms", but no source read shows whether Damagaram or Katsina chose their kings or whether they made war on
     their own account (Smith, The Affairs of Daura, 1978, not reachable) | 'b' recorded `i5_v3` now.
  D6 The start of Rabih's state: 'a' 1893 (the conquest of Bornu; 2 October 1893 is the date of his rule there), Rabih's roving army of
     1879–1892 in the note | 'b' 1879 (his election as emir by the Zubat al-Kubar; camps across the Chari and Ubangi lands from 1882).
Run from the repo root:  python changes/S315_G14_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S315')
DATE = '2026-11-29'
W, CLIO = 'enwiki', 'cliopatria'
KB = 'P00301'
WAD, MAN, SOK, BAG = 'P00830', 'P00759', 'P00922', 'P00777'
FRA3, UK = 'P01033', 'P00859'
TAG = ('S3-G14-B1 (S315): ', 'S3-G14-B1（S315）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    KBW=('enwiki_kanem_bornu_g14b1', 'English Wikipedia, "Kanem–Bornu Empire", "List of mais of Kanem–Bornu", "List of shehus of Bornu", "Bilala people", '
         '"Bilala dynasty", "Rabih az-Zubayr", "Fadlallah bin Rabih", "Kukawa", "Ngazargamu", "Njimi", "Dikwa", "Muhammad al-Amin al-Kanemi", "Idris Alooma", '
         '"Borno Emirate", "Dikwa Emirate", "Colony of Niger", "Voulet–Chanoine Mission" (read through the API in the built-in browser, S315)',
         'https://en.wikipedia.org/wiki/Kanem%E2%80%93Bornu_Empire',
         'Kanem founded c. 700 (later and earlier dates proposed), first written record al-Ya\'qubi 872; Duguwa mais 1–11 from the girgam (reign lengths only; Cohen '
         '1966 doubts their historicity); Hu the first Muslim ruler (11th century), Hummay c. 1085; Dunama II Dibalemi c. 1221–1259, 40,000 horsemen, Fezzan as far '
         'as Waddan, a giraffe to the Hafsids 1257; the Bilala killed Dawud c. 1363 and took Njimi c. 1380; about 15 mais 1390–1470; Ngazargamu c. 1472; Idris '
         'Katagarmabe retook Kanem and left the Bilala as vassals; Idris IV Alooma c. 1570–1603, Ottoman muskets, treaty renewed with Murad III 1589; Wadai drove '
         'the Bilala from Kanem c. 1630; Mandara invasion 1781; the Fulani took Ngazargamu 1808; al-Kanemi from 1809, shehu 1814, Kukawa; Ali V killed 1846; '
         'Lekarawa (August 1893), Kyari defeated and executed (February/March 1894); Rabih emir from 2 October 1893, Dikwa; Kousseri 22 April 1900; Fadlallah '
         'killed at Gujba 23 August 1901; Sanda Kura and Abubakar Garbai installed and removed at Dikwa by the French (1900); British and German occupation 1902. '
         'Shehus: al-Kanemi Oct/Nov 1809 – 8 June 1837; Umar 8 June 1837 – 4 October 1853, 3 September 1854 – December 1881; Abd ar-Rahman 1853–1854; Abu Bakr '
         'December 1881 – 1884/1885; Ibrahim to October 1885/February 1886; Hashim to November/December 1893; Kyari to February/March 1894; Sanda Wuduroma February/'
         'March 1894. Bilala: Mamluk chancery manuals give them the Sayfawa\'s rank; Leo Africanus\'s "Gaoga"; Sultanate of Yao from the 17th century, Gadai '
         'installed by Yusuf of Wadai, France at Yao May 1909. Zinder Military Territory 23 July 1900.'),
    DMW=('enwiki_damagaram_g14b1', 'English Wikipedia, "Sultanate of Damagaram", "Zinder", "Daura", "Daura Emirate" (built-in browser, S315)',
         'https://en.wikipedia.org/wiki/Sultanate_of_Damagaram',
         'Damagaram founded 1731 near Mirriah by Bornu nobles, a vassal of Bornu, capital Zinder; absorbed 18 Bornu vassal states; mid-19th century about 70,000 km² '
         'and over 400,000 people; Ciroma and Yakudima; 5,000 cavalry and 30,000 foot by the end of the century; locally made cannon; Tanimoune (1851–1884) and the '
         'gawo laws; Cazemajou killed 1898; Tirmini 30 July 1899. Sultans: Tanimoun 1851–1884, Abba Gato 1884, Suleyman dan Aisa 1884–1893, Amadou Mai Roumji '
         '1893–1899. Daura: Fulani emirs at Daura; rival Hausa kingdoms at Zango and Baure.'),
    WSN=('worldstatesmen_nigeria_native_g14b1', 'WorldStatesmen, "Nigerian traditional states": Borno (Bornu), Daura (built-in browser, S315)',
         'https://www.worldstatesmen.org/Nigeria_native.html',
         'The independent list: mais from Idris IV ibn Ali (1694–1711) to Ali V (1846), with Dunama VIII 1808–1810 and 1813–1820, Muhammad VIII Nghileruma '
         '1810–1813, Ibrahim V 1820–1846; shehus Umar I 1846 – Nov 1853, Abd ar-Rahman Nov 1853 – Sep 1854, Umar I Sep 1854 – 1881, Abu Bakr 1881–1884, Mustafa '
         'Kura 1884, Ibrahim 1884–1885, Hashim 1885–1893, Kiyari 1893, Sanda Wuduroma 1893; Rabih 1893 – 22 Apr 1900; Fadl Allah 22 Apr 1900 – 23 Aug 1901; at '
         'Dikwa 1901–1902. Daura: the Hausa line split in 1806; Zango line from 1809 (at Zango from 1851) to 1906; Baure line from 1826? to 1906.'),
    WSNE=('worldstatesmen_niger_native_g14b1', 'WorldStatesmen, "Niger traditional states": Damagaram (built-in browser, S315)',
          'https://www.worldstatesmen.org/Niger_native.html',
          'Damagaram founded 1731, French protectorate 30 July 1899; sultans from Malam Yunus (1731–1746); Ibram dan Saleman 1822–1841 and 1843–1851, Tanimun dan '
          'Saleman 1841–1843, 1851–1880 and 1880–1884, Kiyari 1880, Saleman dan Aysa 1885–1893, Amadu dan Tanimun "May Rumji" 1893 – 30 July 1899.'),
    KBI=('kanem_bornu_independent_g14b1', 'Encyclopaedia Britannica, "Bornu"; World History Encyclopedia, "Kanem-Bornu Empire"; Library of Congress country study '
         '"Chad" (countrystudies.us) (search extracts, S315)', 'https://www.britannica.com/place/Bornu-historical-kingdom-Africa',
         'Independent: Bornu the southernmost province of Kanem, the "final dissolution of the Kanem kingdom by its hostile neighbours (c. 1380)", Kanem recaptured '
         'in the early 16th century "and made a protectorate", Idris Alawma c. 1571–c. 1603, al-Kanami founded Kukawa in 1814, Rabih destroyed Kukawa (Britannica); '
         'the first mention of Kanem is al-Yaqubi\'s Kitab al-Buldan (872), its kings called Zaghawa (World History Encyclopedia); Bulala invaders from Lake Fitri '
         'killed five of the mais of the late 14th century (Library of Congress).'),
    DMI=('damagaram_independent_g14b1', 'Africanhistoryextra, "A history of the Damagaram sultanate" (after Salifou, Le Damagaram ou sultanat de Zinder au XIXe '
         'siècle, 1971; Koelle; Richardson 1850–1851; Nachtigal); Sowers and Issoufou, "Precolonial agroforestry … the Sultanate of Damagaram" (ICRAF 1992); '
         'Britannica "Daura" (search extracts and page, S315)', 'https://www.africanhistoryextra.com/p/a-history-of-the-damagaram-sultanate',
         'Independent: the early rulers "likely to have been tribute collectors for Bornu" (Salifou 40–41); about 1839 the shehu invaded Zinder over Sulayman\'s '
         'estate and Ibrahim submitted; Bornu later besieged Zinder for about three months and restored Ibrahim against Tanimun (Richardson); Tanimun declined to '
         'send tribute and took towns under Bornu (Munio 1863), and the shehu made him surrender cannon for his pardon (Nachtigal); Sulayman bought Bornu\'s '
         'recognition (1884) with cannon and muskets; Rabih\'s sack of Bornu freed Damagaram (Salifou 83–84, 98–101). Sowers and Issoufou: at the beginning of the '
         '19th century Damagaram was a group of six villages paying tribute to Bornu. Britannica: Zango (founded 1825) the more prominent of the rival Daura kingdoms.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
for f_, wiki in [
        (dict(id='place.ngazargamu', en='Ngazargamu', zh='恩加扎尔加穆', note_en='Capital of Bornu from c. 1472 to the Fulani sack of 1808', note_zh='约1472年至1808年富拉尼洗劫之博尔努都城',
              modern_en='Ngazargamu ruins, near Geidam', modern_zh='盖达姆附近之恩加扎尔加穆遗址', country='NGA'), 'Ngazargamu'),
        (dict(id='place.kukawa', en='Kukawa', zh='库卡瓦', note_en='Seat of the shehus from 1814, capital of Bornu to 1893', note_zh='1814年起为谢胡驻地，至1893年为博尔努都城',
              modern_en='Kukawa', modern_zh='库卡瓦', country='NGA'), 'Kukawa'),
        (dict(id='place.dikwa', en='Dikwa', zh='迪克瓦', note_en='Rabih az-Zubayr\'s capital (1893–1900), then the shehus\' seat to 1902', note_zh='拉比赫·祖拜尔之都（1893—1900年），后至1902年为谢胡驻地',
              modern_en='Dikwa', modern_zh='迪克瓦', country='NGA'), 'Dikwa'),
        (dict(id='place.zinder', en='Zinder', zh='津德尔', note_en='Capital of Damagaram from 1736 (Birni)', note_zh='1736年起为达马加拉姆之都（比尔尼）',
              modern_en='Zinder', modern_zh='津德尔', country='NER'), 'Zinder')]:

    d.add_term('places', source=KBW, **f_)
    d.request_wikidata('places', f_['id'], wiki)
d.add_term('languages', source=KBW, id='lang.naba', en='Naba (Bilala)', zh='纳巴语（比拉拉语）', parent='lang.central_sudanic', level='language', iso639_3='mne')
d.request_wikidata('languages', 'lang.naba', 'Naba language')
for vid, en, zh, par, wiki in [('eth.kanembu', 'Kanembu', '卡内姆布', '', 'Kanembu people'), ('eth.bilala', 'Bilala', '比拉拉', 'eth.central_sudanic_peoples', 'Bilala people')]:
    d.add_term('ethnic_groups', source=KBW, id=vid, en=en, zh=zh, parent=par, level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


SRC_KB = ';'.join((W, KBW, WSN, KBI, CLIO))

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == KB]:
    d.delete_attribute(KB, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
d.delete_measure(KB, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
d.delete_rating(KB, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. label and span (D1 a, D2 a)
d.set_polity(KB, source=SRC_KB, name_en='Kanem–Bornu Empire', name_zh='加涅姆—博尔努帝国', enwiki='Kanem–Bornu Empire', wikidata='Q1139762', evidence_tier='A',
             founder_en='', founder_zh='', present_day_codes='TCD;NGA;NER;CMR;LBY')
assert [(s['start'], s['end']) for s in d.spans(KB)] == [('700', '1893')]
d.set_span(KB, 1, start=850, end=1894, start_precision=CE, end_precision=XA, certainty=DP, source=SRC_KB,
           note_en=TAG[0] + 'The empire of the mais around Lake Chad, first in Kanem north-east of the lake and from about 1380 in Bornu to its west. D2 a: '
           'counted from the 9th century, when al-Ya\'qubi (872) names Kanem as the kingdom of the Zaghawa, whose kings ruled over other kings; the eleven '
           'Duguwa mais of the girgam from Susam to Selema I are known only by names and reign lengths, written down centuries later (Cohen 1966: no "real '
           'historical validity"), and are not entered. Hu, the tenth, was the first Muslim ruler (11th century); Hummay (c. 1085) began the Sayfawa, '
           'possibly the same line (the girgam makes him Selema\'s son). Dunama II Dibalemi (c. 1221–1259) ruled to the Fezzan. The Bilala killed Dawud '
           '(c. 1363) and took Njimi (c. 1380); Umar I Idrismi re-centred the state in Bornu, a former tributary, and after a century of civil wars Ali I '
           'Gaji founded Ngazargamu (c. 1472); Idris Katagarmabe retook Kanem, the Bilala keeping it as tributaries (the Bilala kingdom of Kanem is a '
           'polity of its own, D3 a) — one state in enwiki and Britannica, so not split at the move (R3). Idris IV Alooma (c. 1570–1603) armed his army '
           'with Ottoman muskets. The Fulani took Ngazargamu (1808); Muhammad al-Amin al-Kanemi, who defended Bornu from 1809, took the style of shehu '
           '(1814) and ruled through puppet mais; his son Umar ended the Sayfawa when Ibrahim IV and Ali V were killed (1846) — an internal takeover with '
           'the mais\' title rule (R2 v1.11, v1.10): phases. D1 a: ends with Rabih az-Zubayr\'s conquest: after Lekarawa (August 1893) Hashim abandoned '
           'Kukawa, the court installed Kyari at Geidam beyond the Yobe, and Rabih defeated and executed him near Gashegar (February/March 1894); Sanda '
           'Wuduroma, proclaimed in the south, was taken within a month. Traditional (nominal) start: c. 700 (Susam, the first mai of the girgam, '
           'identified with Sayf ibn Dhi Yazan; enwiki "c. 700", with dates from c. 600 to c. 900 proposed). Nominal end: 1902 (the al-Kanemi shehus '
           'installed and removed at Dikwa by the French, 1900–1902, recorded; then the Borno and Dikwa emirates under British and German rule). '
           'Evidence tier A (I4 v1.24): first contemporary record 872 (al-Ya\'qubi), within the first half (midpoint 1372).',
           note_zh=TAG[1] + '迈治下环乍得湖之帝国，先在湖东北之加涅姆，约1380年起在湖西之博尔努。D2 a：自9世纪起算，时雅古比（872年）称加涅姆为扎加瓦人之王国，其王统辖诸王；'
           '编年史自苏萨姆至塞莱马一世之杜古瓦十一迈仅有名号与在位年数，数百年后始成文（科恩1966年：无“真正之历史效力”），不录入。第十位胡为首位穆斯林君主（11世纪）；'
           '胡迈（约1085年）开赛法瓦王朝，或为同一世系（编年史以之为塞莱马之子）。杜纳马二世·迪巴莱米（约1221—1259年）统治远至费赞。比拉拉人杀达伍德（约1363年）并取尼米'
           '（约1380年）；奥马尔一世·伊德里斯米将重心移至昔日藩属博尔努，经百年内战，阿里一世·加吉建恩加扎尔加穆（约1472年）；伊德里斯·卡塔加尔马贝收复加涅姆，比拉拉人以'
           '纳贡者身份保有之（加涅姆之比拉拉王国为独立政体，D3 a）——英文维基与不列颠百科视为同一国家，故迁移时不分（R3）。伊德里斯四世·阿卢马（约1570—1603年）以奥斯曼'
           '火枪装备其军。富拉尼人取恩加扎尔加穆（1808年）；穆罕默德·阿明·卡内米自1809年守卫博尔努，1814年称谢胡，经傀儡迈统治；其子奥马尔于易卜拉欣四世与阿里五世被杀'
           '（1846年）后终结赛法瓦王朝——内部易主，并依迈之称号规则（R2 v1.11，v1.10）：为阶段。D1 a：止于拉比赫·祖拜尔之征服：莱卡拉瓦之战（1893年8月）后哈希姆弃库卡瓦，'
           '朝廷于约贝河外之盖达姆立基亚里，拉比赫于加谢加尔附近败而杀之（1894年2—3月）；于南方被拥立之桑达·乌杜罗马一月内即被擒。传统（名义）起始：约700年（编年史首位迈'
           '苏萨姆，被附会为赛夫·伊本·迪·叶赞；英文维基作“约700年”，诸说自约600年至约900年）。名义终止：1902年（卡内米家族之谢胡于迪克瓦由法国人册立与废黜，1900—1902年，'
           '已记录；其后为英德统治下之博尔诺与迪克瓦酋长国）。证据等级A（I4 v1.24）：最早同时代记载为872年（雅古比），在前半期内（中点1372年）。')
for r in [x for x in d.t['polity_names'] if x['polity_id'] == KB]:
    if r['name_en'] == 'Kanem Empire':
        r['start'] = '850'; d._touch('polity_names'); d._note('set_name', KB, 'Kanem Empire start 700 -> 850 (D2 a)', SRC_KB)
    if r['name_en'] == 'Bornu Empire':
        r['end'] = '1894'; d._touch('polity_names'); d._note('set_name', KB, 'Bornu Empire end 1893 -> 1894 (D1 a)', SRC_KB)

# ------------------------------------------------------------------ 3. new polities: the Bilala of Kanem (D3 a), Damagaram (X1283, D4 a), Rabih's state (C041, D6 a)
def ADD(fields, spans, phases, src, reason, codes, region='reg.central_africa'):
    f = dict(region_id=region, present_day_codes=codes)
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


SRC_BIL = ';'.join((W, KBW, KBI))
SRC_DAM = ';'.join((W, DMW, WSNE, DMI))
SRC_RAB = ';'.join((W, KBW, WSN, KBI))

BIL = ADD(dict(name_en='Bilala Kingdom of Kanem', name_zh='加涅姆之比拉拉王国', evidence_tier='A'),
    [SP(1380, 1630, CA, CA, DP, SRC_BIL,
        'The kingdom of the Bilala (Bulala) sultans in Kanem, north-east of Lake Chad (S314 C005; D3 a). The Bilala, perhaps a cadet branch of the Sayfawa or '
        'a people of Lake Fitri, killed the mai Dawud (c. 1363) and his successors and took the capital Njimi for good under Umar I Idrismi (c. 1380), whose '
        'court moved to Bornu. Their sultans ruled Kanem with an aristocracy of their own; Mamluk chancery manuals give them the same rank as the Sayfawa, al-'
        'Maqrizi (c. 1400) reports that "the people of Kanem" had revolted, and Leo Africanus (1526) counts the king of "Gaoga" among the three rulers of the '
        'Sudan; by the late 15th century the kingdom may have been larger than Bornu (enwiki). Idris Katagarmabe twice defeated them and retook Kanem (c. 1507), '
        'leaving the Bilala to govern it as tributaries ("made a protectorate", Britannica); they kept their own succession, rose against Muhammad VI and Dunama '
        'VI and made peace and war with Idris IV Alooma (I5 passes: tribute and seniority are no failure). Ends when Wadai drove the Bilala out of Kanem (c. '
        '1630); they re-founded a small sultanate at Yao on Lake Fitri (recorded, X1375). No dated list of sultans: their own girgams are "inconsistent and '
        'contradictory before the late 19th century" (enwiki "Bilala dynasty"); the rulers entered are those the Sayfawa girgam (Barth 1857) names beside dated '
        'mais. Evidence tier A (I4 v1.24): first contemporary record c. 1400 (al-Maqrizi; the Mamluk chancery manuals), within the first half (midpoint 1505).',
        '加涅姆（乍得湖东北）比拉拉（布拉拉）苏丹之王国（S314 C005；D3 a）。比拉拉人或为赛法瓦之旁支，或为菲特里湖之民，杀迈达伍德（约1363年）及其继任者，并于奥马尔一世·'
        '伊德里斯米时永久取得都城尼米（约1380年），其朝廷迁往博尔努。其苏丹以自身之贵族统治加涅姆；马穆鲁克公文手册予之与赛法瓦同等之地位，马格里齐（约1400年）载“加涅姆之民”'
        '反叛，非洲人利奥（1526年）以“加奥加”王为苏丹地区三王之一；15世纪末其国或大于博尔努（英文维基）。伊德里斯·卡塔加尔马贝两败之并收复加涅姆（约1507年），令比拉拉人以'
        '纳贡者身份治理之（不列颠百科：“成为保护国”）；其保有自身之继承，反抗穆罕默德六世与杜纳马六世，并与伊德里斯四世·阿卢马或和或战（符合I5：纳贡与尊长不构成不符）。'
        '瓦代将比拉拉人逐出加涅姆（约1630年）而止；其于菲特里湖之亚奥另立小苏丹国（已记录，X1375）。无苏丹纪年表：其编年史“在19世纪末以前互相矛盾”（英文维基《比拉拉王朝》）；'
        '录入者为赛法瓦编年史（巴特1857年）中与有年代之迈并列者。证据等级A（I4 v1.24）：最早同时代记载为约1400年（马格里齐；马穆鲁克公文手册），在前半期内（中点1505年）。')],
    [P(1380, 1507, 'Bilala sultans in Kanem', '加涅姆之比拉拉苏丹',
       'From the capture of Njimi (c. 1380): the wars that killed several mais, Mamluk recognition, Leo Africanus\'s "Gaoga", until Idris Katagarmabe\'s reconquest (c. 1507).',
       '自取尼米（约1380年）起：杀数位迈之战争，马穆鲁克之承认，非洲人利奥之“加奥加”，至伊德里斯·卡塔加尔马贝收复（约1507年）止。'),
     P(1507, 1630, 'Tributary sultans of Kanem', '加涅姆之纳贡苏丹',
       'From the reconquest by Idris Katagarmabe (c. 1507): tribute to Bornu, the risings against Muhammad VI and Dunama VI, the wars and peace with Idris Alooma, until Wadai drove the Bilala from Kanem (c. 1630).',
       '自伊德里斯·卡塔加尔马贝收复（约1507年）起：向博尔努纳贡，反抗穆罕默德六世与杜纳马六世，与伊德里斯·阿卢马之战与和，至瓦代逐比拉拉人出加涅姆（约1630年）止。')],
    SRC_BIL, 'S314 C005 tested, passed (D3 a, W12): the Bilala kingdom of Kanem, c. 1380–c. 1630', 'TCD')

DAM = ADD(dict(name_en='Sultanate of Damagaram', name_zh='达马加拉姆苏丹国', founder_en='Tanimun dan Suleyman', founder_zh='塔尼蒙·丹·苏莱曼', evidence_tier='A',
               enwiki='Sultanate of Damagaram', wikidata='Q4154364'),
    [SP(1851, 1899, XA, XA, PB, SRC_DAM,
        'The sultanate of Zinder (X1283; D4 a). Founded near Mirriah by Bornu nobles under Malam Yunus (1731), it was a chiefdom of a few villages whose early '
        'rulers "likely" collected tribute for Bornu (Salifou); Sulayman moved the capital to Zinder (c. 1812) and his band conquered Mirriah and the Sassebaki '
        'sultanates. About 1839 the shehu Umar invaded over Sulayman\'s estate and Ibrahim submitted, and later Bornu besieged Zinder for about three months and '
        'restored Ibrahim against his brother Tanimun (Richardson): the overlord removed and restored rulers (V1). Counted from Tanimun\'s accession (1851): he '
        'stopped the tribute, took towns under Bornu\'s suzerainty (Munio sacked 1863) and built the walls of Zinder, a slave officialdom and an army with '
        'locally made cannon; Sulayman dan Aisa (1884) bought the shehu\'s recognition with cannon and muskets (investiture, not appointment). In the mid-19th '
        'century it covered some 70,000 km² with over 400,000 people, absorbing 18 of Bornu\'s western vassals, on the Tripoli–Kano road. Rabih\'s sack of Bornu '
        '(1893) ended even the nominal tie. Ends with the French victory at Tirmini and the capture of Zinder (30 July 1899); the French installed Amadu dan Bassa '
        '(V1). Nominal start: 1731 (Malam Yunus, as a vassal chiefdom of Bornu). Evidence tier A (I4 v1.24): first contemporary record 1851 (Barth and Richardson '
        'at Zinder), within the first half (midpoint 1875).',
        '津德尔苏丹国（X1283；D4 a）。博尔努贵族于马拉姆·尤努斯率领下建于米里亚附近（1731年），为数村之酋邦，其早期统治者“或为”博尔努征贡（萨利富）；苏莱曼迁都津德尔'
        '（约1812年），其众征服米里亚与萨塞巴基诸苏丹国。约1839年谢胡奥马尔因苏莱曼之遗产入侵，易卜拉欣屈服；其后博尔努围津德尔约三月，助易卜拉欣复位以逐其弟塔尼蒙'
        '（理查森）：宗主废立其君（V1）。自塔尼蒙即位（1851年）起算：其停贡，取博尔努宗主下之城镇（1863年劫穆尼奥），筑津德尔城墙，建奴隶官僚与配有自造火炮之军队；'
        '苏莱曼·丹·艾莎（1884年）以火炮与火枪换取谢胡之承认（册封而非任命）。19世纪中叶据地约7万平方公里，人口逾40万，并吞博尔努西部附庸18国，扼的黎波里—卡诺商道。'
        '拉比赫劫博尔努（1893年）后连名义关系亦终。法国于蒂尔米尼获胜并取津德尔（1899年7月30日）而止；法国立阿马杜·丹·巴萨（V1）。名义起始：1731年（马拉姆·尤努斯，'
        '为博尔努之附庸酋邦）。证据等级A（I4 v1.24）：最早同时代记载为1851年（巴特与理查森至津德尔），在前半期内（中点1875年）。')],
    [P(1851, 1884, 'Reign of Tanimun', '塔尼蒙之治',
       'From Tanimun\'s accession (1851): the end of the tribute to Bornu, the walls of Zinder, the conquest of Bornu\'s western towns (Munio 1863), cannon cast at home, the gawo laws, until his death (1884).',
       '自塔尼蒙即位（1851年）起：停止向博尔努纳贡，筑津德尔城墙，征服博尔努西部城镇（1863年穆尼奥），自铸火炮，护树法令，至其卒（1884年）止。'),
     P(1884, 1899, 'Sulayman dan Aisa and Amadu', '苏莱曼·丹·艾莎与阿马杜',
       'From the succession war of 1884: Sulayman\'s victory and his gifts to the shehu, the defeat of a Sokoto invasion, Amadu\'s campaigns against Kano and its neighbours, Cazemajou\'s death (1898), until the fall of Zinder (1899).',
       '自1884年继承战争起：苏莱曼获胜并馈赠谢胡，击退索科托入侵，阿马杜征卡诺及其邻邦，卡泽马茹之死（1898年），至津德尔陷落（1899年）止。')],
    SRC_DAM, 'X1283 (S300; S314 C029) re-tested, passed (D4 a, W12): the Sultanate of Damagaram, 1851–1899', 'NER;NGA', region='reg.west_africa')

RAB = ADD(dict(name_en='State of Rabih az-Zubayr', name_zh='拉比赫·祖拜尔之国', founder_en='Rabih az-Zubayr', founder_zh='拉比赫·祖拜尔', evidence_tier='A'),
    [SP(1893, 1901, XA, XA, CT, SRC_RAB,
        'The military state of the Sudanese commander Rabih az-Zubayr in Bornu (S314 C041; D6 a). A soldier of al-Zubayr Rahma Mansur, he fled west with about '
        '400 men after Suleiman\'s surrender (1879), was elected emir by his officers\' council (the Zubat al-Kubar) and raided the Zande, Banda and Sara lands '
        'from fortified camps; he drove the Bagirmi sultan from Massenya (1892), took Karnak Logone and the Kotoko towns, and invaded Bornu, winning at Amja (May) '
        'and Lekarawa (August 1893) and taking Kukawa; he dated his rule from 2 October 1893 and made Dikwa his capital, and the death of Kyari (February/March '
        '1894) left him master of Bornu. He ruled as emir with a small military council, his commanders holding the fiefs, with a fixed and heavy tax and one of '
        'the best-armed forces of Africa; the British called him "Sultan of Borno", the French a usurper. Gentil and Lamy defeated and killed him at Kousseri (22 '
        'April 1900); his son Fadlallah regrouped south of Dikwa with some 5,000 men, retook Dikwa (November 1900) and sought British support until the French '
        'killed him at Gujba (23 August 1901). Nominal start: 1879 (Rabih elected emir of a roving army). Evidence tier A (I4 v1.24): first contemporary record '
        '1893 (French and British reports; Monteil), within the first half.',
        '苏丹将领拉比赫·祖拜尔于博尔努所建之军事国家（S314 C041；D6 a）。其为祖拜尔·拉赫马·曼苏尔之部将，苏莱曼投降（1879年）后率约400人西走，经其军官会议（祖巴特·库巴尔）'
        '推为埃米尔，自设防营寨劫掠赞德、班达与萨拉诸地；其逐巴吉尔米苏丹出马塞尼亚（1892年），取卡尔纳克洛贡与科托科诸城，入侵博尔努，胜于阿姆贾（5月）与莱卡拉瓦（1893年8月）'
        '并取库卡瓦；其统治自1893年10月2日起算，以迪克瓦为都，基亚里之死（1894年2—3月）使之成为博尔努之主。其以埃米尔身份与小军事会议统治，将领领有采邑，税额固定而繁重，军队为'
        '非洲装备最精者之一；英国称之为“博尔诺苏丹”，法国称之为篡位者。让蒂与拉米于库塞里败而杀之（1900年4月22日）；其子法德拉拉率约5000人于迪克瓦以南重整，复取迪克瓦（1900年'
        '11月），求英国支持，至法国人于古杰巴杀之（1901年8月23日）。名义起始：1879年（拉比赫被推为一支流动军队之埃米尔）。证据等级A（I4 v1.24）：最早同时代记载为1893年（法英报告；'
        '蒙泰伊），在前半期内。')],
    [P(1893, 1901, 'Rabih and Fadlallah in Bornu', '拉比赫与法德拉拉治下之博尔努',
       'From the conquest of Kukawa (1893): Dikwa the capital, the fixed tax and the military fiefs, the revolt of Nganzai (1896), the war with France, Kousseri (1900), until Fadlallah\'s death at Gujba (1901).',
       '自取库卡瓦（1893年）起：都迪克瓦，固定税额与军事采邑，恩甘扎伊之叛（1896年），对法战争，库塞里之战（1900年），至法德拉拉卒于古杰巴（1901年）止。',
       short=('the whole polity, eight years', '政体全程，八年'))],
    SRC_RAB, 'S314 C041 (planned add, D6 a): the state of Rabih az-Zubayr, 1893–1901', 'NGA;TCD;CMR')

ALL_NEW = [BIL, DAM, RAB]
ALL = [KB] + ALL_NEW
SRC = {KB: SRC_KB, BIL: SRC_BIL, DAM: SRC_DAM, RAB: SRC_RAB}
for p_ in ALL_NEW:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 4. re-phasing of Kanem–Bornu (§1a)
PH = {}
PH[KB] = d.rephase(KB, [
    P(850, 1085, 'Duguwa Kanem', '杜古瓦王朝之加涅姆',
      'From the first record of Kanem (al-Ya\'qubi, 872): the Zaghawa kings ruling over other kings from Njimi, the slave and horse trade, the conversion of Hu, until the accession of Hummay (c. 1085).',
      '自加涅姆之首次记载（雅古比，872年）起：扎加瓦诸王自尼米统辖诸王，奴隶与马匹贸易，胡之改宗，至胡迈即位（约1085年）止。',
      long_=('no reign of the Duguwa mais is dated', '杜古瓦诸迈无可纪年之在位')),
    P(1085, 1221, 'Early Sayfawa Kanem', '赛法瓦王朝早期之加涅姆',
      'From the accession of Hummay (c. 1085): Sunni Islam at court, the pilgrimages, the Kawar oases and the salt trade, regular taxation around Njimi, until Dunama II (c. 1221).',
      '自胡迈即位（约1085年）起：宫廷奉逊尼伊斯兰，朝觐，卡瓦尔绿洲与盐贸易，尼米周围之常规征税，至杜纳马二世（约1221年）止。'),
    P(1221, 1259, 'Reign of Dunama II Dibalemi', '杜纳马二世·迪巴莱米之治',
      'From the accession of Dunama II (c. 1221): 40,000 horsemen, the Fezzan to Waddan, jihad against the Sao, the hostel in Cairo, the giraffe sent to Tunis (1257), until his death (c. 1259).',
      '自杜纳马二世即位（约1221年）起：骑兵四万，费赞至瓦丹，对萨奥人之圣战，开罗之客舍，赠突尼斯长颈鹿（1257年），至其卒（约1259年）止。'),
    P(1259, 1380, 'Sayfawa Kanem to the loss of Njimi', '赛法瓦王朝之加涅姆至失尼米',
      'From the succession wars of Dunama II\'s sons (c. 1259): the Sao wars, the Dawudid and Idrisid lines, the Bilala wars that killed Dawud and three of his successors, until the Bilala took Njimi (c. 1380).',
      '自杜纳马二世诸子之继承战争（约1259年）起：萨奥战争，达伍德系与伊德里斯系，杀达伍德及其三位继任者之比拉拉战争，至比拉拉人取尼米（约1380年）止。'),
    P(1380, 1472, 'Era of Instability', '动荡时期',
      'From the loss of Kanem (c. 1380): a court without a fixed capital in Bornu, the letter to Sultan Barquq (1392), about fifteen mais in civil war, until Ali Gaji founded Ngazargamu (c. 1472).',
      '自失加涅姆（约1380年）起：博尔努无固定都城之朝廷，致苏丹巴尔库克书（1392年），内战中约十五位迈，至阿里·加吉建恩加扎尔加穆（约1472年）止。'),
    P(1472, 1570, 'From the founding of Ngazargamu', '自建恩加扎尔加穆起',
      'From the founding of Ngazargamu (c. 1472): Idris Katagarmabe\'s reconquest of Kanem, Kano\'s tribute, wars with Songhai, the Kotoko and Mandara, the trade restored under Muhammad VI, until Idris Alooma (c. 1570).',
      '自建恩加扎尔加穆（约1472年）起：伊德里斯·卡塔加尔马贝收复加涅姆，卡诺纳贡，与桑海、科托科及曼达拉交战，穆罕默德六世时贸易复兴，至伊德里斯·阿卢马（约1570年）止。'),
    P(1570, 1645, 'Idris Alooma and his sons', '伊德里斯·阿卢马及其诸子',
      'From the accession of Idris IV Alooma (c. 1570): Ottoman muskets and instructors, the treaty with Murad III (1589), the Bilala subdued, Bornu the centre of learning after Songhai\'s fall, the reigns of his three sons, until Ali III (c. 1645).',
      '自伊德里斯四世·阿卢马即位（约1570年）起：奥斯曼火枪与教官，与穆拉德三世之约（1589年），征服比拉拉人，桑海亡后博尔努为学术中心，其三子相继在位，至阿里三世（约1645年）止。'),
    P(1645, 1781, 'From Ali III Walamma', '自阿里三世·瓦拉马起',
      'From the accession of Ali III (c. 1645): famines, the Tuareg–Kwararafa invasion repelled, the Kawar oases lost to the Tuareg, firearms abandoned, wars with Mandara, until the Mandara invasion (1781).',
      '自阿里三世即位（约1645年）起：饥荒，击退图阿雷格—夸拉拉法入侵，卡瓦尔绿洲失于图阿雷格人，弃用火器，与曼达拉交战，至曼达拉入侵（1781年）止。'),
    P(1781, 1809, 'The Mandara war and the jihad', '曼达拉战争与圣战',
      'From the Mandara invasion and the defeat of Ali IV\'s army (1781): the Fula jihad in the western provinces (from 1807), the fall of Ngazargamu (1808), until al-Kanemi\'s defence of Bornu (1809).',
      '自曼达拉入侵并败阿里四世之军（1781年）起：西部诸省之富拉尼圣战（1807年起），恩加扎尔加穆陷落（1808年），至卡内米保卫博尔努（1809年）止。'),
    P(1809, 1846, 'The shehus beside the mais', '迈之侧之谢胡',
      'From al-Kanemi\'s defence of Bornu (1809): the shehu\'s rule from Ngurno and Kukawa (1814) through puppet mais at Kafela, the Fulani driven back, Umar\'s succession (1837), until the civil war that killed Ibrahim IV and Ali V (1846).',
      '自卡内米保卫博尔努（1809年）起：谢胡自恩古尔诺与库卡瓦（1814年）经卡费拉之傀儡迈统治，逐退富拉尼人，奥马尔继位（1837年），至杀易卜拉欣四世与阿里五世之内战（1846年）止。'),
    P(1846, 1894, 'Shehus of the al-Kanemi house', '卡内米家族之谢胡',
      'From the end of the mais (1846): Kukawa the capital, the coup of Abd ar-Rahman (1853–1854), the Ottoman offer refused, Monteil\'s embassy (1892), until Rabih\'s conquest and the death of Kyari (1894).',
      '自迈之终结（1846年）起：都库卡瓦，阿卜杜勒-拉赫曼之政变（1853—1854年），拒奥斯曼之议，蒙泰伊使团（1892年），至拉比赫征服与基亚里之死（1894年）止。')],
    source=SRC_KB, reason='S315: re-cut under §1a (D2 a, D1 a)')

# ------------------------------------------------------------------ 5. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- the mais: enwiki "List of mais of Kanem–Bornu" (its approximate dates follow Bosworth 2012 = the legacy dates) and the published chronologies
#     tabulated there; WorldStatesmen from 1694. Numbers are the enwiki list's.
OM = 'omitted'
CMP = {12: ('1086–1097', '1075–1086', '1085–1097'), 13: ('1098–1150', '1086–1140', '1097–1150'), 14: ('1151–1176', '1140–1166', '1150–1176'),
       15: ('1177–1193', '1166–1182', '1176–1194'), 16: ('1194–1220', '1182–1210', '1194–1221'), 17: ('1221–1259', '1210–1248', '1221–1259'),
       18: ('1259–1285', '1248–1277', '1259–1260'), 19: ('1288–1306', '1277–1296', '1260–1288'),
       22: ('1307–1326', '1296–1315', '1307–1326'), 23: ('1326–1345', '1315–1335', '1326–1346'), 24: ('1346–1349', '1335–1339', '1346–1350'),
       25: ('1350', '1339–1340', '1350–1351'), 26: ('1351', '1340–1341', '1351–1352'), 27: ('1352', '1341–1342', '1352–1353'),
       28: ('1353–1376', '1342–1366', '1353–1377'), 29: ('1377–1386', '1366–1376', '1377–1386'), 30: ('1387–1390', '1376–1379', '1386–1391'),
       31: ('1391–1392', '1379–1381', '1391–1392'), 32: ('1392', '1381–1382', '1392–1394'), 33: (OM, OM, OM),
       35: ('1394–1398', '1382–1387', '1394–1398'), 36: ('1398–1399', '1387–1388', '1398–1399'), 37: (OM, OM, OM), 38: ('1399–1400', '1388–1389', '1399–1400'),
       39: ('1400–1432', '1389–1421', '1400–1432'), 40: ('1432', '1421–1422', '1432–1433'), 41: ('1433–1434', '1422–1424', '1433–1435'),
       42: ('1435–1442', '1424–1431', '1435–1442'), 43: ('1442–1450', '1431–1439', '1442–1450'), 44: ('1450–1451', '1439–1440', '1450–1451'),
       45: (OM, OM, OM), 46: ('1451–1455', '1440–1444', '1451–1455'), 47: ('1455', '1444', '1455–1456'), 48: ('1456', '1444–1445', '1456'),
       49: ('?', '1445–1449', '1456'), 50: ('1456–1461', '1449–1454', '1456–1461'), 51: ('1461–1466', '1454–1459', '1461–1466'),
       52: ('1466', '1459–1460', '1466–1467'), 53: ('1467–1471', '1460–1465', '1467–1472'), 54: ('1472–1504', '1465–1497', '1472–1504'),
       55: ('1504–1526', '1497–1515', '1504–1526'), 56: ('1526–1545', '1515–1538', '1526–1545'), 57: ('1545', OM, '1545–1546'),
       58: ('1546–1563', OM, '1546–1563'), 59: ('1564–1570', OM, '1563–1570'), 60: ('regent', OM, '1570–1580'), 61: ('1571–1603', OM, '1580–1603'),
       62: ('1602–1618', OM, '1603–1617'), 63: ('1618–1625', OM, '1617–1625'), 64: ('1625–1645', OM, '1625–1645'), 65: (OM, OM, OM),
       66: ('1645–1684', OM, '1645–1685'), 67: ('1685–1704', OM, '1685–1704'), 68: ('1704–1722', OM, '1704–1723'), 69: ('1723–1736', OM, '1723–1737'),
       70: ('1737–1751', OM, '1737–1752'), 71: ('1752–1755', OM, '1752–1755'), 72: ('1755–1793', OM, '1755–1793'), 73: ('1793–1810', OM, '1793–1808'),
       74: ('1810–1817', OM, '1808–1810 and 1814–1817'), 75: (OM, OM, '1810–1814'), 76: ('1818–1846', OM, '1817–1846'), 77: (OM, OM, '1846')}
WS = {67: '1694–1711', 68: '1711–1726', 69: '1726–1738', 70: '1738–1751', 71: '1751–1753', 72: '1753–1793', 73: '1793 – March 1808',
      74: 'March 1808 – 1810 and 1813–1820', 75: '1810–1813', 76: '1820–1846', 77: '1846'}
def mnote(no, s, e, extra=('', '')):
    b, l, st = CMP[no]
    zh_ = lambda v: '未列' if v == OM else ('摄政' if v == 'regent' else v)
    en_ = f'enwiki no. {no}, c. {s}–{e} (Bosworth 2012); Barth 1857: {b}; Lange 1984: {l}; Stewart 1989: {st}'
    zh = f'英文维基第{no}位，约{s}—{e}年（博斯沃思2012年）；巴特1857年：{zh_(b)}；兰格1984年：{zh_(l)}；斯图尔特1989年：{zh_(st)}'
    if no in WS:
        en_ += f'; WorldStatesmen {WS[no]}'
        zh += f'；WorldStatesmen作{WS[no]}'
    return en_ + (('; ' + extra[0]) if extra[0] else ''), zh + (('；' + extra[1]) if extra[1] else '')
LEG = [r for r in d.t['rulers'] if r['polity_id'] == KB]
assert len(LEG) == 70, len(LEG)
mai_ids = [f'R00{n}' for n in range(5394, 5451)]      # nos. 12–17, 22–33, 35–73 in order
nos = list(range(12, 18)) + list(range(22, 34)) + list(range(35, 74))
assert len(mai_ids) == len(nos) == 57
EXTRA = {12: ('died in Egypt on the hajj; the first Sayfawa mai', '朝觐途中卒于埃及；赛法瓦首位迈'),
         14: ('at first under the regency of his mother Fasama', '初由其母法萨马摄政'),
         17: ('brought Kanem to the height of its power', '使加涅姆臻于极盛'),
         29: ('killed by the Bilala', '为比拉拉人所杀'),
         33: ('enwiki marks the order of Idris II and Dunama III as uncertain; Bosworth gives Dunama III c. 1369–1376 (not entered)', '英文维基标其与杜纳马三世之次序不明；博斯沃思作杜纳马三世约1369—1376年（未录入）'),
         35: ('lost Kanem to the Bilala and moved to Bornu', '失加涅姆于比拉拉人，迁博尔努'),
         37: ('omitted by Barth, Palmer, Lange and Stewart', '巴特、帕尔默、兰格与斯图尔特未列'),
         45: ('omitted by Barth, Palmer, Lange and Stewart', '巴特、帕尔默、兰格与斯图尔特未列'),
         54: ('founded Ngazargamu', '建恩加扎尔加穆'), 55: ('retook Kanem from the Bilala', '自比拉拉人收复加涅姆'),
         60: ('a daughter of the royal house, ruler in the absence of male heirs (Stewart, Palmer); Barth and Bosworth treat her as regent or co-ruler',
              '王室之女，因无男嗣而为君（斯图尔特、帕尔默）；巴特与博斯沃思视为摄政或共治'),
         61: ('Ottoman muskets and instructors; Ibn Furtu\'s chronicle of his reign', '奥斯曼火枪与教官；伊本·富尔图记其治'),
         65: ('enwiki marks him as uncertain; omitted by most authors', '英文维基标为存疑；多数作者未列'),
         67: ('not in Bosworth; enwiki c. 1680–1699', '博斯沃思未列；英文维基作约1680—1699年'),
         73: ('the Fulani took Ngazargamu in 1808', '1808年富拉尼人取恩加扎尔加穆')}
for rid, no in zip(mai_ids, nos):
    r_ = next(x for x in LEG if x['ruler_id'] == rid)
    s, e = int(r_['start']), int(r_['end'])
    cert = DP if s < 1472 else PB
    nen, nzh = mnote(no, s, e, EXTRA.get(no, ('', '')))
    chk(KB, rid, s, e, cert, nen, nzh, 'title.mai')
add(KB, 'Kade I Aujami', '卡德一世·奥贾米', 1259, '', DP, *mnote(18, 1259, '?', ('the sons of Dunama II fought for the throne; Bosworth gives no dates', '杜纳马二世诸子争位；博斯沃思未给年代')),
    'title.mai', ep=UN)
add(KB, 'Biri II Ibrahim', '比里二世·易卜拉欣', '', 1290, DP, *mnote(19, '?', 1290, ('also called Kashim Biri; Jalil and Dirke Kelem, placed between them by Nachtigal and Urvoy, are not entered', '亦称卡希姆·比里；纳赫蒂加尔与乌尔瓦置于其间之贾利勒与迪尔凯·凯莱姆未录入')),
    'title.mai', sp=UN)
chk(KB, 'R005451', 1808, 1811, PB, *mnote(74, 1808, 1811, ('deposed by courtiers in favour of Muhammad IX', '为朝臣所废，立穆罕默德九世')), 'title.mai', sp=XA)
chk(KB, 'R005453', 1811, 1814, PB, *mnote(75, 1811, 1814, ('made mai by courtiers opposed to al-Kanemi; founded Kafela', '反卡内米之朝臣所立；建卡费拉')), 'title.mai')
chk(KB, 'R005454', 1814, 1817, PB, *mnote(74, 1814, 1817, ('restored with al-Kanemi\'s aid; killed after plotting against him (title rule v1.10: the mai keeps his monarch row)', '借卡内米之助复位；谋卡内米事败被杀（称号规则v1.10：迈保留君主行）')), 'title.mai')
chk(KB, 'R005455', 1817, 1846, CT, *mnote(76, 1817, 1846, ('puppet mai under al-Kanemi and Umar; killed in his war against Umar (1846)', '卡内米与奥马尔治下之傀儡迈；1846年攻奥马尔兵败被杀')), 'title.mai', ep=XA)
add(KB, 'Ali V Minargema', '阿里五世·米纳尔格马', 1846, 1846, CT, *mnote(77, 1846, 1846, ('reigned about 40 days, defeated and killed; Umar then abolished the office of mai', '在位约40日，兵败被杀；奥马尔遂废迈之职')),
    'title.mai', sp=XA, ep=XA)
# --- the shehus: enwiki "List of shehus of Bornu" and WorldStatesmen "Borno"
SH = 'title.shehu'
chk(KB, 'R005452', 1809, 1837, CT, 'enwiki October/November 1809 – 8 June 1837: effective ruler from his defence of Bornu (dated his reign from late 1809), shehu from 1814 at Kukawa; the mais reigned beside him (title rule v1.10); WorldStatesmen lists only the mais for these years',
    '英文维基作1809年10/11月—1837年6月8日：自保卫博尔努起为实际统治者（其统治自1809年末起算），1814年于库卡瓦称谢胡；迈与之并立（称号规则v1.10）；WorldStatesmen此期仅列迈', SH, sp=CA, ep=XA, role='effective_ruler')
chk(KB, 'R005456', 1837, 1846, CT, 'enwiki 8 June 1837 –: effective ruler beside the puppet mai Ibrahim IV until 1846 (Umar Kura)', '英文维基作1837年6月8日起：与傀儡迈易卜拉欣四世并立之实际统治者，至1846年（奥马尔·库拉）', SH, sp=XA, ep=XA, role='effective_ruler')
chk(KB, 'R023863', 1846, 1853, CT, 'enwiki 1846 – 4 October 1853 as sole ruler; WorldStatesmen 1846 – November 1853; deposed by his brother', '英文维基作1846年—1853年10月4日为唯一君主；WorldStatesmen作1846年—1853年11月；为其弟所废', SH, sp=XA, ep=XA)
chk(KB, 'R005457', 1853, 1854, CT, 'enwiki 4 October 1853 – 3 September 1854; WorldStatesmen November 1853 – September 1854; deposed and executed by Umar', '英文维基作1853年10月4日—1854年9月3日；WorldStatesmen作1853年11月—1854年9月；为奥马尔所废并处死', SH, sp=XA, ep=XA)
chk(KB, 'R005458', 1854, 1881, CT, 'enwiki 3 September 1854 – December 1881 (second reign); WorldStatesmen September 1854 – 1881', '英文维基作1854年9月3日—1881年12月（第二次在位）；WorldStatesmen作1854年9月—1881年', SH, sp=XA, ep=XA)
chk(KB, 'R005459', 1881, 1885, PB, 'enwiki December 1881 – November 1884 or February/March 1885; WorldStatesmen 1881–1884 (Bukar Kura); WorldStatesmen then lists Mustafa Kura (1884), whom the aristocracy backed (not entered)', '英文维基作1881年12月—1884年11月或1885年2/3月；WorldStatesmen作1881—1884年（布卡尔·库拉）；WorldStatesmen其后列穆斯塔法·库拉（1884年），为贵族所拥（未录入）', SH, sp=XA)
chk(KB, 'R005460', 1885, 1886, PB, 'enwiki November 1884 or February/March 1885 – October 1885 or February 1886; WorldStatesmen 1884–1885; seized power with the slave gunmen', '英文维基作1884年11月或1885年2/3月—1885年10月或1886年2月；WorldStatesmen作1884—1885年；借奴隶火枪兵夺权', SH)
chk(KB, 'R005461', 1886, 1893, CT, 'enwiki October 1885 or February 1886 – November/December 1893; WorldStatesmen 1885–1893; beaten by Rabih at Lekarawa (August 1893), abandoned Kukawa and was killed on Kyari\'s orders (Ashimi)', '英文维基作1885年10月或1886年2月—1893年11/12月；WorldStatesmen作1885—1893年；于莱卡拉瓦败于拉比赫（1893年8月），弃库卡瓦，为基亚里所杀（阿希米）', SH, ep=XA)
chk(KB, 'R005462', 1893, 1894, CT, 'enwiki November/December 1893 – February/March 1894 at Geidam; WorldStatesmen 1893; beaten near Gashegar and executed by Rabih (D1 a)', '英文维基作1893年11/12月—1894年2/3月，驻盖达姆；WorldStatesmen作1893年；于加谢加尔附近败于拉比赫并被处死（D1 a）', SH, sp=XA, ep=XA)
add(KB, 'Sanda Wuduroma', '桑达·乌杜罗马', 1894, 1894, PB, 'enwiki February/March 1894, proclaimed shehu in southern Bornu against Rabih and captured and executed within a month; WorldStatesmen 1893', '英文维基作1894年2/3月，于博尔努南部被拥为谢胡以抗拉比赫，一月内被擒处死；WorldStatesmen作1893年',
    SH, sp=XA, ep=XA, alt_name_en='Sanda bin Abu Bakr al-Kanemi', alt_name_zh='桑达·本·阿布·巴克尔·卡内米')

# --- the Bilala of Kanem: the sultans the Sayfawa girgam names beside dated mais (Barth 1857; Palmer 1928), floruit rows (enwiki "Bilala dynasty")
for en, zh, fl, nen, nzh in [
        ('Muhammad ibn Abd Allah', '穆罕默德·伊本·阿卜杜拉', 1460, 'Killed the mai Gaji (c. 1456–1461) in battle (Barth\'s girgam; Palmer\'s "Eanemma")', '于战中杀迈加吉（约1456—1461年）（巴特之编年史；帕尔默作“埃阿嫩马”）'),
        ('Selma', '塞尔马', 1475, 'Contemporary of Ali I Gaji (c. 1470–1503); also called Abd al-Jalil; Leo Africanus\'s king of "Gaoga" (Barth: misnamed Omar)', '阿里一世·加吉（约1470—1503年）之同时代人；亦称阿卜杜勒-贾利勒；非洲人利奥之“加奥加”王（巴特：误作奥马尔）'),
        ('Dunama ibn Selma', '杜纳马·伊本·塞尔马', 1505, 'Defeated by Idris III Katagarmabe (c. 1503–1525)', '为伊德里斯三世·卡塔加尔马贝（约1503—1525年）所败'),
        ('Adim', '阿迪姆', 1510, 'Brother of Dunama, took the throne after his death and was defeated by Idris III', '杜纳马之弟，其卒后即位，为伊德里斯三世所败'),
        ('Kade ibn Abd al-Jalil', '卡德·伊本·阿卜杜勒-贾利勒', 1530, 'Son of Abd al-Jalil and Lifiya; rose against Muhammad VI (c. 1525–1544) and was defeated (Palmer: Kadai ibn Lefia)', '阿卜杜勒-贾利勒与利菲娅之子；反抗穆罕默德六世（约1525—1544年）兵败（帕尔默作卡代·伊本·莱菲亚）'),
        ('Abd al-Jalil ibn Kade', '阿卜杜勒-贾利勒·伊本·卡德', 1550, 'Rose against Dunama VI (c. 1545–1555) and was defeated', '反抗杜纳马六世（约1545—1555年）兵败'),
        ('Abd Allah ibn Abd al-Jalil', '阿卜杜拉·伊本·阿卜杜勒-贾利勒', 1570, 'Concluded a peace treaty with Idris IV Alooma', '与伊德里斯四世·阿卢马订立和约'),
        ('Muhammad ibn Abd Allah', '穆罕默德·伊本·阿卜杜拉', 1575, 'Son of Abd Allah; died after a short reign under Idris IV', '阿卜杜拉之子；伊德里斯四世时短暂在位后卒'),
        ('Abd al-Jalil ibn Abd al-Jalil', '阿卜杜勒-贾利勒·伊本·阿卜杜勒-贾利勒', 1580, 'Uncle of Muhammad; broke off negotiations and fought a war against Idris IV (Ibn Furtu)', '穆罕默德之叔；中断谈判，与伊德里斯四世交战（伊本·富尔图）')]:
    add(BIL, en, zh, fl, '', DP, f'enwiki "Bilala dynasty" (Barth 1857): {nen}; the year is that of the Sayfawa contemporary (Bosworth)', f'英文维基《比拉拉王朝》（巴特1857年）：{nzh}；年份取赛法瓦同时代人之年代（博斯沃思）',
        'title.sultan', sp=FL, ep=UN)
# --- Damagaram (1851–1899): enwiki list and WorldStatesmen
add(DAM, 'Tanimun dan Suleyman', '塔尼蒙·丹·苏莱曼', 1851, 1884, CT, 'enwiki 1851–1884 (restored; first reign 1841–1843 before the polity); WorldStatesmen 1851–1880 and 1880–1884, with Kiyari dan Tanimun in 1880 (not entered: within the year)',
    '英文维基作1851—1884年（复位；1841—1843年之首次在位早于本政体）；WorldStatesmen作1851—1880年与1880—1884年，其间1880年有基亚里·丹·塔尼蒙（年内，未录入）', 'title.sultan', sp=XA, ep=XA, alt_name_en='Tanimoune', alt_name_zh='塔尼穆内')
add(DAM, 'Ibrahim Goto', '易卜拉欣·戈托', 1884, 1884, DP, 'enwiki "Abba Gato 1884"; elected by the council on Tanimun\'s death and defeated by his brother Sulayman in the same year (Salifou); not in WorldStatesmen',
    '英文维基作“阿巴·加托，1884年”；塔尼蒙卒后经议会推选，同年为其弟苏莱曼所败（萨利富）；WorldStatesmen未列', 'title.sultan', sp=XA, ep=XA, alt_name_en='Abba Gato', alt_name_zh='阿巴·加托')
add(DAM, 'Suleyman dan Aisa', '苏莱曼·丹·艾莎', 1884, 1893, CT, 'enwiki 1884–1893; WorldStatesmen 1885–1893 ("Karami")', '英文维基作1884—1893年；WorldStatesmen作1885—1893年（“卡拉米”）', 'title.sultan', sp=XA, ep=XA)
add(DAM, 'Amadu dan Tanimun', '阿马杜·丹·塔尼蒙', 1893, 1899, CT, 'enwiki 1893–1899 ("Mai Roumji Kouran Daga"); WorldStatesmen 1893 – 30 July 1899; killed after Tirmini',
    '英文维基作1893—1899年（“迈·鲁姆吉·库兰·达加”）；WorldStatesmen作1893年—1899年7月30日；蒂尔米尼之战后被杀', 'title.sultan', sp=XA, ep=XA, alt_name_en='Ahmadou Mai Roumji', alt_name_zh='艾哈迈杜·迈·鲁姆吉')
# --- Rabih's state: enwiki "Rabih az-Zubayr", "Fadlallah bin Rabih"; WorldStatesmen "Borno"
add(RAB, 'Rabih az-Zubayr', '拉比赫·祖拜尔', 1893, 1900, CT, 'enwiki 2 October 1893 – 22 April 1900 (emir); WorldStatesmen 1893 – 22 April 1900; killed at Kousseri', '英文维基作1893年10月2日—1900年4月22日（埃米尔）；WorldStatesmen作1893年—1900年4月22日；卒于库塞里',
    'title.emir', sp=XA, ep=XA, alt_name_en='Rabih Fadlallah', alt_name_zh='拉比赫·法德拉拉')
add(RAB, 'Fadlallah bin Rabih', '法德拉拉·本·拉比赫', 1900, 1901, CT, 'enwiki 22 April 1900 – 23 August 1901; WorldStatesmen the same; regent of Dikwa in 1898–1899; killed at Gujba', '英文维基作1900年4月22日—1901年8月23日；WorldStatesmen同；1898—1899年为迪克瓦摄政；卒于古杰巴',
    'title.emir', sp=XA, ep=XA)

# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=CA, ep=CA):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Kanem–Bornu
A(KB, 'government_type', 'gov.mon', '', 850, 1809, 'Mais of the Duguwa and Sayfawa lines, ruling with a council of the royal kin and great officials and governing the provinces through fief-holders',
  '杜古瓦与赛法瓦二系之迈，与王族及大臣会议共治，经采邑领主治理诸省', sp=CE)
A(KB, 'government_type', 'gov.mon.dual', '', 1809, 1846, 'Sayfawa mais reigning while the al-Kanemi shehus ruled (as the Funj under the Hamaj, S294 D5 a)', '赛法瓦之迈在位而卡内米家族之谢胡掌权（如哈马吉治下之丰吉，S294 D5 a）', cert=CT, primary=F)
A(KB, 'government_type', 'gov.mon', '', 1846, 1894, 'Shehus of the al-Kanemi house as monarchs, with a council of slave and free officials', '卡内米家族之谢胡为君，有奴隶与自由身官员之会议', cert=CT, primary=F, sp=XA, ep=XA)
A(KB, 'language', 'lang.kanuri', 'official', 850, 1894, 'Kanembu in Kanem and Kanuri in Bornu (Saharan); Old Kanembu kept for Islamic scholarship (enwiki)', '加涅姆之卡内姆布语与博尔努之卡努里语（撒哈拉语族）；古卡内姆布语用于伊斯兰学术（英文维基）', sp=CE)
A(KB, 'language', 'lang.classical_arabic', 'official', 1085, 1894, 'Arabic of the court scribes, letters and mahram grants (the barnawi script style by the 12th century)', '宫廷文书、书信与特许状之阿拉伯语（12世纪已有巴尔纳维书体）', primary=F)
A(KB, 'ethnic_group', 'eth.kanembu', 'ruling', 850, 1380, 'The Duguwa (Zaghawa or Kanembu) and the Sayfawa, Kanembu in origin', '杜古瓦（扎加瓦或卡内姆布）与源于卡内姆布之赛法瓦', cert=DP, sp=CE)
A(KB, 'ethnic_group', 'eth.kanuri', 'ruling', 1380, 1894, 'The Kanuri of Bornu, formed from the Kanembu and the Sao; the al-Kanemi from 1846 were of Kanembu and Arab descent', '由卡内姆布人与萨奥人融合而成之博尔努卡努里人；1846年起之卡内米家族为卡内姆布与阿拉伯裔', primary=F)
A(KB, 'religion', 'rel.african_traditional', 'official', 850, 1070, 'Traditional religion of Kanem (enwiki infobox, to c. 1070), with sacred kingship (the mai screened from view)', '加涅姆传统宗教（英文维基信息框，至约1070年），有神圣王权（迈隐于帷后）', cert=DP, sp=CE)
A(KB, 'religion', 'rel.ibadi_islam', 'official', 1070, 1085, 'Hu and Selema I, the first Muslim mais, perhaps Ibadi (Dewière 2024, in enwiki)', '首批穆斯林迈胡与塞莱马一世，或为伊巴德派（德维耶尔2024年，见英文维基）', cert=DP, primary=F)
A(KB, 'religion', 'rel.sunni_islam', 'official', 1085, 1894, 'Sunni Islam from Hummay; Maliki law, pilgrimages and Sufism', '胡迈起奉逊尼伊斯兰；马利基法学、朝觐与苏菲主义', cert=CT, primary=F)
A(KB, 'capital', 'place.njimi', 'seat', 850, 1380, 'Njimi, east of Lake Chad (never located)', '尼米，乍得湖以东（遗址未定）', cert=PB, sp=CE)
A(KB, 'capital', 'place.ngazargamu', 'seat', 1472, 1808, 'Ngazargamu on the Yobe, founded by Ali I Gaji; no fixed capital c. 1380–1472', '约贝河畔之恩加扎尔加穆，阿里一世·加吉所建；约1380—1472年无固定都城', cert=PB, primary=F, ep=XA)
A(KB, 'capital', 'place.kukawa', 'seat', 1814, 1893, 'Kukawa, the shehu\'s seat from 1814 (the mais at Kafela to 1846), the capital from 1846 until Rabih (1893)', '库卡瓦，1814年起为谢胡驻地（迈至1846年驻卡费拉），1846年起为都城，至拉比赫（1893年）', cert=CT, primary=F, sp=XA, ep=XA)
# Bilala
A(BIL, 'government_type', 'gov.mon', '', 1380, 1630, 'Sultans of the Bilala house with an aristocracy (enwiki)', '比拉拉家族之苏丹，有贵族阶层（英文维基）')
A(BIL, 'language', 'lang.naba', 'official', 1380, 1630, 'Naba, the language of the Bilala (enwiki "Bilala people"); the court language of Kanem under them is not recorded', '比拉拉人之纳巴语（英文维基《比拉拉人》）；其治下加涅姆之宫廷语言无记载', cert=DP)
A(BIL, 'ethnic_group', 'eth.bilala', 'ruling', 1380, 1630, 'The Bilala', '比拉拉人', cert=CT)
A(BIL, 'religion', 'rel.sunni_islam', 'official', 1380, 1630, 'Muslim sultans in good relations with the Abbasid caliph in Cairo; al-Maqrizi\'s charge of apostasy is not borne out by the girgams (enwiki)', '与开罗阿拔斯哈里发交好之穆斯林苏丹；马格里齐所谓叛教之说不见于编年史（英文维基）', cert=PB)
A(BIL, 'capital', 'place.njimi', 'seat', 1380, 1507, 'Njimi, taken from the Sayfawa (enwiki); later seats not recorded', '尼米，取自赛法瓦（英文维基）；其后驻地无记载', cert=DP)
# Damagaram
A(DAM, 'government_type', 'gov.mon', '', 1851, 1899, 'A sultan (sarki) succeeded by son or brother, governing through the ciroma and the yakudima and slave officials', '子或弟继位之苏丹（萨尔基），经奇罗马、亚库迪马与奴隶官员治理', sp=XA, ep=XA, cert=CT)
A(DAM, 'language', 'lang.hausa', 'official', 1851, 1899, 'Hausa, the majority language, with Hausa court titles', '豪萨语，为多数人语言，宫廷用豪萨称号', sp=XA, ep=XA)
A(DAM, 'language', 'lang.kanuri', 'major', 1851, 1899, 'Kanuri of the ruling house and part of the population', '统治家族及部分人口之卡努里语', sp=XA, ep=XA, primary=F)
A(DAM, 'ethnic_group', 'eth.kanuri', 'ruling', 1851, 1899, 'A dynasty of Bornu origin (the Dagira)', '源于博尔努之王朝（达吉拉人）', sp=XA, ep=XA, cert=CT)
A(DAM, 'religion', 'rel.sunni_islam', 'official', 1851, 1899, 'Islam the state religion (Tanimun\'s Garin Malam quarter)', '伊斯兰为国教（塔尼蒙之加林马拉姆区）', sp=XA, ep=XA, cert=CT)
A(DAM, 'capital', 'place.zinder', 'seat', 1851, 1899, 'Zinder (the Birni)', '津德尔（比尔尼）', sp=XA, ep=XA, cert=CT)
# Rabih
A(RAB, 'government_type', 'gov.military', '', 1893, 1901, 'An emir with a small military council (the Zubat al-Kubar); his commanders held the fiefs (enwiki)', '埃米尔与小军事会议（祖巴特·库巴尔）；其将领领有采邑（英文维基）', sp=XA, ep=XA, cert=CT)
A(RAB, 'language', 'lang.arabic', 'official', 1893, 1901, 'The Arabic of Rabih\'s Sudanese army and chancery', '拉比赫之苏丹军队与文书所用阿拉伯语', sp=XA, ep=XA)
A(RAB, 'language', 'lang.kanuri', 'majority', 1893, 1901, 'Kanuri, the language of most subjects', '多数臣民之卡努里语', sp=XA, ep=XA, primary=F)
A(RAB, 'religion', 'rel.sunni_islam', 'official', 1893, 1901, 'Islam; Rabih saw himself as a disciple of the Mahdi', '伊斯兰；拉比赫自视为马赫迪之门徒', sp=XA, ep=XA, cert=CT)
A(RAB, 'capital', 'place.dikwa', 'seat', 1893, 1900, 'Dikwa, chosen over Kukawa for its water and communications; lost after Kousseri (1900)', '迪克瓦，因水源与交通胜于库卡瓦而选定；库塞里之战后失之（1900年）', sp=XA, ep=XA, cert=CT)

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KB, 'historiographic', 'Sayfawa Empire', '赛法瓦帝国', 1085, 1846, 'After the ruling house (Sēfuwa; Banū Ḥummay in Arabic)', '以统治家族名之（塞富瓦；阿拉伯文作巴努·胡迈）'),
        (BIL, 'alternative', 'Gaoga', '加奥加', 1380, 1630, 'Leo Africanus\'s name for the kingdom (enwiki)', '非洲人利奥对该国之称（英文维基）'),
        (DAM, 'alternative', 'Sultanate of Zinder', '津德尔苏丹国', 1851, 1899, 'After the capital (Salifou\'s "sultanat de Zinder")', '以都城名之（萨利富作“津德尔苏丹国”）'),
        (RAB, 'alternative', 'Rabih\'s Bornu', '拉比赫之博尔努', 1893, 1901, 'Rabih ruled as emir of Bornu; the British called him "Sultan of Borno"', '拉比赫以博尔努埃米尔自居；英国称之为“博尔诺苏丹”')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W):
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', asrc, DP, pen, pzh)
def G(a, ay, yrs_, name, zname, p, py, pen, pzh):
    return (a, ay, 'gis', CLIO, PB, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{zname}”{yrs_}年', p, py, 'estimate', W, DP, pen, pzh)
SAH = ('the Sahel around Lake Chad, about 5–10 per km²; no published figure', '乍得湖周围之萨赫勒，每平方公里约5—10人；无公开数字')
BOR = ('Bornu and its provinces, about 5 per km² over the whole; no census', '博尔努及其诸省，全境每平方公里约5人；无普查')
MEAS = {
    KB: [E(20, 1000, 'Kanem around Njimi, its tributaries not counted', '尼米周围之加涅姆，属邦不计', 0.2, 1000, *SAH),
         G(19.8, 1150, '1072–1384', 'Empire of Kanem', 'Empire of Kanem', 0.25, 1150, *SAH),
         E(250, 1250, 'Kanem with the Kawar oases and the Fezzan to Waddan (the Cliopatria layer of 19.8 covers Kanem only)', '加涅姆连同卡瓦尔绿洲与费赞至瓦丹（Cliopatria图层1.98万仅含加涅姆）', 0.6, 1250, *SAH),
         G(19.8, 1300, '1072–1384', 'Empire of Kanem', 'Empire of Kanem', 0.3, 1300, *SAH),
         G(13.9, 1400, '1385–1481', 'Bornu Empire', 'Bornu Empire', 0.3, 1400, *SAH),
         G(200.5, 1500, '1487–1578 (67.1 for 1482–1486)', 'Bornu Empire', 'Bornu Empire', 1.0, 1500, *BOR),
         G(338.8, 1600, '1579–1635', 'Bornu Empire', 'Bornu Empire', 1.5, 1600, *BOR),
         G(338.6, 1700, '1636–1804', 'Bornu Empire', 'Bornu Empire', 1.5, 1700, *BOR),
         G(338.1, 1806, '1805–1808', 'Bornu Empire', 'Bornu Empire', 1.4, 1806, *BOR),
         G(228.2, 1820, '1811–1833 (227.0 for 1809–1810)', 'Bornu Empire', 'Bornu Empire', 1.2, 1820, *BOR),
         G(228.2, 1890, '1885–1894', 'Bornu Empire', 'Bornu Empire', 1.5, 1890, 'Kukawa had 120,000–200,000 people before 1893 (enwiki); the provinces about 5 per km²; no census', '1893年前库卡瓦有12万至20万人（英文维基）；诸省每平方公里约5人；无普查')],
    BIL: [E(100, 1450, 'Kanem east of Lake Chad to the Bahr el Ghazal, "perhaps larger than Bornu" (enwiki)', '乍得湖以东至加扎勒河之加涅姆，“或大于博尔努”（英文维基）', 0.3, 1450, *SAH),
          E(80, 1550, 'Kanem under Bornu\'s suzerainty', '博尔努宗主下之加涅姆', 0.25, 1550, *SAH)],
    DAM: [E(70, 1860, 'enwiki: "some 70,000 square kilometers" in the mid-19th century', '英文维基：19世纪中叶“约7万平方公里”', 0.4, 1860, 'enwiki: "over 400,000" (European travellers)', '英文维基：“逾40万”（欧洲旅行者）', asrc=';'.join((W, DMW))),
          E(70, 1890, 'the same lands; Amadu gained no territory (Salifou)', '疆土同前；阿马杜未得新地（萨利富）', 0.4, 1890, 'no later figure', '无后期数字', asrc=';'.join((W, DMW)))],
    RAB: [E(200, 1897, 'Bornu with the Logone and Chari lands and Bagirmi\'s west (enwiki map "Land ruled by Rabih in 1899")', '博尔努连同洛贡与沙里诸地及巴吉尔米西部（英文维基地图《1899年拉比赫统治之地》）', 1.0, 1897,
               'Bornu depopulated by war, flight and heavy taxation (enwiki)', '博尔努因战乱、逃亡与重税而人口锐减（英文维基）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')
d.set_crosswalk(KB, 'Empire of Kanem', relation='part', wikidata='Q1139762', source=CLIO,
                note_en='Snapshot 1072–1384 (19.8 thousand km²), the Kanem period; the data starts 850 (date_check: start +222, Cliopatria begins with the Sayfawa)',
                note_zh='快照1072—1384年（1.98万平方公里），加涅姆时期；本数据起于850年（date_check：起始+222，Cliopatria始于赛法瓦）')
d.set_crosswalk(KB, 'Bornu Empire', relation='part', wikidata='Q1139762', source=CLIO,
                note_en='Snapshots 1385–1894 (13.9, 67.1, 200.5, 338.8, 338.6, 338.1, 227.0, 228.2 thousand km²), the Bornu period; the data ends 1894 as Cliopatria (D1 a)',
                note_zh='快照1385—1894年（1.39万、6.71万、20.05万、33.88万、33.86万、33.81万、22.70万、22.82万平方公里），博尔努时期；本数据止于1894年，同Cliopatria（D1 a）')

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', CA); kw.setdefault('end_precision', CA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=XA, end_precision=XA)
ev('Bilala conquest of Njimi', '比拉拉人攻取尼米', 'evt.invasion', 1380, 1380, [(KB, 'affected', PH_), (BIL, 'party', ST_)],
   'After killing the mai Dawud (c. 1363) and three of his successors, the Bilala took Njimi for good under Umar I Idrismi (c. 1380), who moved the court west of Lake Chad to Bornu.',
   '比拉拉人杀迈达伍德（约1363年）及其三位继任者后，于奥马尔一世·伊德里斯米时永久攻取尼米（约1380年），奥马尔遂将朝廷西迁至乍得湖以西之博尔努。', X2(SRC_KB, SRC_BIL), certainty=DP)
ev('Foundation of Ngazargamu', '恩加扎尔加穆之建立', 'evt.reform', 1472, 1472, [(KB, 'party', PH_)],
   'Ali I Gaji, victor of the civil wars between the Idrisid and Dawudid lines, founded Ngazargamu on the Yobe (c. 1472), the first permanent capital since the loss of Kanem.',
   '伊德里斯系与达伍德系内战之胜者阿里一世·加吉于约贝河畔建恩加扎尔加穆（约1472年），为失加涅姆以来首个固定都城。', SRC_KB)
ev('Idris Katagarmabe\'s reconquest of Kanem', '伊德里斯·卡塔加尔马贝收复加涅姆', 'evt.invasion', 1507, 1507, [(KB, 'party', ''), (BIL, 'affected', PH_)],
   'Idris III Katagarmabe defeated the Bilala twice and retook Kanem in the early 16th century, more than a century after its loss; he left the Bilala to govern it as tributaries and sealed the peace with a marriage.',
   '伊德里斯三世·卡塔加尔马贝两败比拉拉人，于16世纪初收复失去逾百年之加涅姆；令比拉拉人以纳贡者身份治理之，并以联姻缔和。', X2(SRC_KB, SRC_BIL), certainty=DP)
ev('Bornu–Ottoman treaty of 1589', '1589年博尔努—奥斯曼条约', 'evt.treaty', 1589, 1589, [(KB, 'party', '')],
   'Idris IV Alooma renewed his treaty with Sultan Murad III through Husayn Pasha of Tripoli (1589), securing Turkish muskets and instructors for the Bornu army.',
   '伊德里斯四世·阿卢马经的黎波里之侯赛因帕夏与苏丹穆拉德三世续约（1589年），为博尔努军获得土耳其火枪与教官。', SRC_KB, **XEX)
ev('Wadai expulsion of the Bilala from Kanem', '瓦代逐比拉拉人出加涅姆', 'evt.invasion', 1630, 1630, [(BIL, 'affected', EN_)],
   'Around 1630 the rising Wadai Sultanate (dated in the data from 1635) drove the Bilala out of Kanem; they re-established themselves around Lake Fitri with Yao as their seat, and Bornu fought Wadai to hold the east side of Lake Chad.',
   '约1630年新兴之瓦代苏丹国（本数据自1635年起算）将比拉拉人逐出加涅姆；其于菲特里湖周围以亚奥为驻地重建，博尔努则与瓦代交战以保乍得湖东岸。', X2(SRC_BIL, SRC_KB), certainty=DP)
ev('Mandara invasion of Bornu', '曼达拉入侵博尔努', 'evt.invasion', 1781, 1781, [(KB, 'affected', PH_), (MAN, 'party', '')],
   'The long wars of Ali IV Kalirgima against the Mandara Kingdom ended with a Mandara invasion of Bornu and the defeat of the imperial army (1781), weakening Bornu before the jihad.',
   '阿里四世·卡利尔吉马对曼达拉王国之长期战争以曼达拉入侵博尔努并大败帝国军队告终（1781年），使博尔努于圣战前已然衰弱。', SRC_KB)
ev('Fulani sack of Ngazargamu', '富拉尼人洗劫恩加扎尔加穆', 'evt.invasion', 1808, 1808, [(KB, 'affected', ''), (SOK, 'party', '')],
   'Jihadists of the Sokoto movement, who had taken most of Bornu\'s western provinces from 1807, captured and destroyed Ngazargamu under the mai Ahmad (1808); al-Kanemi\'s victories near Ngala began the recovery.',
   '自1807年起已取博尔努西部大部诸省之索科托圣战者于迈艾哈迈德时攻陷并毁恩加扎尔加穆（1808年）；卡内米于恩加拉附近之胜开始收复。', X2(SRC_KB, 'worldstatesmen_nigeria_native_b4'), **XEX)
ev('Bornu civil war of 1846', '1846年博尔努内战', 'evt.civil_war', 1846, 1846, [(KB, 'party', '')],
   'The puppet mai Ibrahim IV tried to overthrow the shehu Umar in a civil war and was killed; his son Ali V Minargema was defeated and killed within about 40 days, and Umar abolished the office of mai and razed Kafela.',
   '傀儡迈易卜拉欣四世以内战图推翻谢胡奥马尔而被杀；其子阿里五世·米纳尔格马约40日内兵败被杀，奥马尔遂废迈之职并毁卡费拉。', SRC_KB, **XEX)
ev('Rabih\'s conquest of Bornu', '拉比赫征服博尔努', 'evt.invasion', 1893, 1894, [(KB, 'affected', EN_), (RAB, 'party', ST_)],
   'Rabih az-Zubayr beat the Bornu armies at Amja (May 1893) and Lekarawa (August 1893), sacked Kukawa and settled at Dikwa; the shehu Kyari, who briefly overran his camp near Gashegar, was defeated and executed (February/March 1894).',
   '拉比赫·祖拜尔于阿姆贾（1893年5月）与莱卡拉瓦（1893年8月）大败博尔努军，洗劫库卡瓦，定居迪克瓦；谢胡基亚里于加谢加尔附近一度攻破其营，终兵败被处死（1894年2—3月）。', X2(SRC_KB, SRC_RAB), **XEX)
ev('Battle of Kousséri', '库塞里之战', 'evt.battle', 1900, 1900, [(RAB, 'affected', ''), (FRA3, 'party', '')],
   'The converging French missions of Lamy, Foureau and Gentil, with Bornu and Bagirmi allies, defeated Rabih\'s army at Kousseri on the Chari (22 April 1900); Rabih and Lamy were killed.',
   '拉米、富罗与让蒂之法国诸使团会合，联合博尔努与巴吉尔米之盟军，于沙里河畔库塞里大败拉比赫之军（1900年4月22日）；拉比赫与拉米皆战死。', X2(SRC_RAB, 'enwiki'), wikidata='Q1164601', start_month='4', start_day='22', **XEX)
ev('Battle of Gujba', '古杰巴之战', 'evt.battle', 1901, 1901, [(RAB, 'affected', EN_), (FRA3, 'party', '')],
   'A French column caught Fadlallah bin Rabih\'s army at Gujba, in the British sphere, and killed him (23 August 1901), ending the state Rabih had founded.',
   '一支法军纵队于英国势力范围内之古杰巴追及法德拉拉·本·拉比赫之军并杀之（1901年8月23日），拉比赫所建之国遂终。', SRC_RAB, start_month='8', start_day='23', **XEX)
ev('Bornu intervention in Damagaram', '博尔努干预达马加拉姆', 'evt.siege', 1839, 1843, [(KB, 'party', '')],
   'The shehu Umar invaded Damagaram over Sulayman\'s estate (c. 1839) and Ibrahim submitted; when Tanimun took Zinder, a Bornu army besieged it for about three months and restored Ibrahim (Koelle; Richardson).',
   '谢胡奥马尔因苏莱曼之遗产入侵达马加拉姆（约1839年），易卜拉欣屈服；塔尼蒙取津德尔后，博尔努军围城约三月，助易卜拉欣复位（克勒；理查森）。', X2(SRC_DAM, SRC_KB), certainty=DP)
ev('Damagaram sack of Munio', '达马加拉姆洗劫穆尼奥', 'evt.invasion', 1863, 1863, [(DAM, 'party', ''), (KB, 'affected', '')],
   'Tanimun, who had stopped the tribute to Bornu, took towns under Bornu\'s suzerainty and sacked Munio (1863); the shehu made him surrender cannon and muskets as the price of his pardon (Nachtigal).',
   '已停止向博尔努纳贡之塔尼蒙攻取博尔努宗主下之城镇，并洗劫穆尼奥（1863年）；谢胡令其交出火炮与火枪以为赦免之代价（纳赫蒂加尔）。', SRC_DAM)
ev('French capture of Zinder', '法军攻取津德尔', 'evt.battle', 1899, 1899, [(DAM, 'affected', EN_), (FRA3, 'party', '')],
   'The remnant of the Voulet–Chanoine mission under Joalland and Meynier, avenging Cazemajou\'s murder (1898), defeated Sultan Amadu at Tirmini, 10 km from Zinder, and took the city (30 July 1899).',
   '若阿朗与梅尼耶所率之武莱—沙努瓦纳使团余部为卡泽马茹之遇害（1898年）复仇，于距津德尔10公里之蒂尔米尼败苏丹阿马杜，并攻取该城（1899年7月30日）。', X2(SRC_DAM, SRC_KB), start_month='7', start_day='30', **XEX)

# ------------------------------------------------------------------ 10. records (exclusions.csv): X1283 passed; X1295 carried (D5 a); X1375–X1376
d.delete_exclusion('X1283', reason='S315 D4 a: re-tested and added as the Sultanate of Damagaram, 1851–1899 (W12)', source=SRC_DAM)
for r_ in d.t['retired_ids']:
    if r_['id'] == 'X1283' and not r_['reason_zh']:
        r_['reason_zh'] = 'S315 D4 a：重检后增补为达马加拉姆苏丹国，1851—1899年（W12）'
        d._touch('retired_ids')
d.set_exclusion('X1295', source=';'.join((W, WSN, DMI)), reason='S315 D5 a: re-tested with Damagaram, carried to the Stage 3 close',
    reason_en='Tested (S300; S314 C034; S315 D5 a): after the Fulani took Daura (1806) the Hausa house split into lineages ruling from Zango (founded 1825, from 1851 '
              'the seat) and Baure, with dated kings (WorldStatesmen; Britannica: "rival Hausa kingdoms", Zango "the more prominent"), until the British installed '
              'Malam Musa of Zango as emir of Daura (1904–1906). Damagaram passes from 1851 (S315 D4 a), but no source read shows whether Damagaram or Katsina chose '
              'the kings of Zango and Baure or whether they made war and treaties on their own account (V1–V3); the detailed history is Smith, The Affairs of Daura '
              '(1978), not reachable. Deferred to the Stage 3 close (S315)',
    reason_zh='检验（S300；S314 C034；S315 D5 a）：富拉尼人取多拉（1806年）后，豪萨王室分支于赞戈（1825年建，1851年起为驻地）与鲍雷，诸王有年代（WorldStatesmen；不列颠百科：'
              '“对立之豪萨王国”，赞戈“较著”），至英国立赞戈之马拉姆·穆萨为多拉埃米尔（1904—1906年）。达马加拉姆自1851年起符合（S315 D4 a），然所读资料未示赞戈与鲍雷之王由'
              '达马加拉姆或卡齐纳选立，亦未示其自主交战与订约（V1—V3）；详史见史密斯《多拉事务》（1978年），无法读取。暂缓至第三阶段收尾（S315）')
XS = []
XS.append(d.add_exclusion(name_en='Bilala Sultanate of Yao (c. 1630–1909)', name_zh='亚奥之比拉拉苏丹国（约1630—1909年）', start=1630, end=1909, start_precision=CA, end_precision=XA,
    region_id='reg.central_africa', outcome='i4', related_polity_id=BIL, source=SRC_BIL,
    reason_en='Tested on I4 and V1 (S314 C005; S315 D3 a): after Wadai drove them from Kanem (c. 1630) the Bilala sultans ruled a small country of about 5,000 km² '
              'around Lake Fitri from Yao, between Wadai and Bagirmi. Their girgams give regnal years but no dates and "are inconsistent and contradictory before the '
              'late 19th century" (enwiki "Bilala dynasty"; Palmer\'s three lists and Hagenbucher\'s differ), and Yusuf of Wadai installed Gadai after taking his '
              'brother Jiri prisoner (V1, c. 1890) before France occupied Yao (May 1909). Fails I4 for the dated succession (S315)',
    reason_zh='依I4与V1检验（S314 C005；S315 D3 a）：瓦代逐之出加涅姆（约1630年）后，比拉拉苏丹自亚奥统治菲特里湖周围约5000平方公里之小国，处瓦代与巴吉尔米之间。其编年史有在位'
              '年数而无年代，“在19世纪末以前互相矛盾”（英文维基《比拉拉王朝》；帕尔默三表与阿根比歇之表互异），瓦代之优素福俘其兄吉里后立加代（V1，约1890年），至法国占领亚奥'
              '（1909年5月）。纪年继承不符I4（S315）'))
XS.append(d.add_exclusion(name_en='Al-Kanemi restoration at Dikwa (1900–1902)', name_zh='迪克瓦之卡内米复辟（1900—1902年）', start=1900, end=1902, start_precision=XA, end_precision=XA,
    region_id='reg.central_africa', outcome='i2_t2', related_polity_id=KB, source=SRC_KB,
    reason_en='Tested on I2 (S315): the al-Kanemi loyalists proclaimed Sanda Kura shehu (14 January 1900) and the French installed him at Dikwa after Kousseri; '
              'dissatisfied, they removed him (July/August 1900), deported him to the Congo and installed his brother Abubakar Garbai as "more pliable"; after '
              'Fadlallah\'s defeat (1901) Garbai left for British Borno (April 1902) and Dikwa passed to France and then Germany (enwiki "List of shehus of Bornu", '
              '"Kanem–Bornu Empire"). A government installed and removed by France fails T2: the nominal end of Kanem–Bornu (S315)',
    reason_zh='依I2检验（S315）：卡内米家族之拥护者拥桑达·库拉为谢胡（1900年1月14日），库塞里之战后法国人立之于迪克瓦；法方不满，废之（1900年7/8月），流放刚果，改立其弟'
              '阿布巴卡尔·加尔拜，以其“更易驾驭”；法德拉拉败亡（1901年）后加尔拜赴英属博尔诺（1902年4月），迪克瓦先归法国后归德国（英文维基《博尔努谢胡列表》《加涅姆—'
              '博尔努帝国》）。由法国册立与废黜之政府不符T2：为加涅姆—博尔努之名义终止（S315）'))

# ------------------------------------------------------------------ 11. relations
d.add_relation(BIL, KB, 'split_from', start='1380', certainty=DP, source=SRC_BIL,
               note_en='The Bilala lived within the empire (enwiki) and took Kanem, its core, from the Sayfawa', note_zh='比拉拉人原居帝国境内（英文维基），自赛法瓦夺取其核心加涅姆')
d.add_relation(BIL, KB, 'vassal_of', start='1507', end='1630', certainty=PB, source=SRC_BIL,
               note_en='Tributary sultans of Kanem with their own succession and wars (I5 passes; D3 a)', note_zh='加涅姆之纳贡苏丹，自有继承与战争（符合I5；D3 a）')
d.add_relation(DAM, KB, 'split_from', start='1851', certainty=PB, source=SRC_DAM,
               note_en='A vassal chiefdom of Bornu from 1731; Tanimun stopped the tribute and took Bornu\'s towns (D4 a)', note_zh='1731年起为博尔努之附庸酋邦；塔尼蒙停贡并取博尔努城镇（D4 a）')
d.add_relation(KB, RAB, 'succeeded_by', start='1894', certainty=CT, source=SRC_RAB,
               note_en='Rabih\'s conquest (1893–1894); he kept Bornu\'s borders and vassals (enwiki)', note_zh='拉比赫之征服（1893—1894年）；其维持博尔努之疆界与附庸（英文维基）')

# ------------------------------------------------------------------ 12. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Niger lands under French Sudan (1897–1900)', name_zh='法属苏丹治下之尼日尔诸地（1897—1900年）',
    type='colony', start=1897, end=1900, admin_polity_ids=FRA3, present_day_codes='NER', certainty=PB, source=';'.join((W, KBW, DMW)),
    note_en='W10 (S315; carried from the G13 close): the lands of the middle Niger (Say, Dosso and the Zarma country) taken by French columns from 1897 and Zinder, '
            'captured on 30 July 1899 (Damagaram), administered from French Sudan\'s military regions until the Military Territory of Zinder (23 July 1900; A0699)',
    note_zh='W10（S315；自G13收尾移交）：法国纵队自1897年起所取之尼日尔河中游诸地（萨伊、多索与扎尔马地区）及1899年7月30日攻取之津德尔（达马加拉姆），由法属苏丹之军区管理，'
            '至津德尔军事领地（1900年7月23日；A0699）'))
AD.append(d.add_administration(name_en='French-protected Bornu at Dikwa (1900–1902)', name_zh='法国保护下之迪克瓦博尔努（1900—1902年）',
    type='protectorate', start=1900, end=1902, admin_polity_ids=FRA3, native_polity_id=KB, present_day_codes='NGA;CMR;TCD', certainty=CT, source=SRC_KB,
    note_en='W10 (S315): the al-Kanemi shehus installed and removed at Dikwa by the French after Kousseri (X1376), until British troops occupied Bornu (March 1902), '
            'Abubakar Garbai left for British Borno (April 1902) and Dikwa passed to French Chad and then German Kamerun; the British, French and German successors '
            'are A0717 and the Chad and Kamerun administrations of B2 and B3',
    note_zh='W10（S315）：库塞里之战后法国人于迪克瓦册立与废黜卡内米家族之谢胡（X1376），至英军占领博尔努（1902年3月），阿布巴卡尔·加尔拜赴英属博尔诺（1902年4月），迪克瓦先归'
            '法属乍得后归德属喀麦隆；英、法、德之继承者为A0717及B2、B3之乍得与喀麦隆行政区'))

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TSA = g('C', 'Sahelian farming, herding, iron and cavalry of the period.', '当时之萨赫勒农牧、冶铁与骑兵。')
STR = g('C', 'Free subjects, nobles and many slaves; recurrent drought.', '自由民、贵族与众多奴隶；旱灾频仍。')
SLV = g('C', 'A slave-raiding frontier and the Saharan slave trade beside farming.', '劫掠奴隶之边疆与撒哈拉奴隶贸易，兼农耕。')
ISL = g('B', 'Literate Islamic scholarship and pilgrimage; the barnawi script.', '有文字之伊斯兰学术与朝觐；巴尔纳维书体。')
RT = {
  KB: [CC(L('slaves exchanged for horses; the Saharan routes.', '以奴隶换马匹；撒哈拉商路。'), L('raiding neighbours; kings over other kings (al-Ya\'qubi).', '劫掠邻邦；统辖诸王（雅古比）。'),
          L('oral tradition; Islam reached the court late.', '口述传统；伊斯兰晚至宫廷。'), g('C', 'Iron smelting of the Koro Toro region; camels.', '科罗托罗地区之冶铁；骆驼。'),
          L('an aristocracy choosing the mais.', '由贵族推选迈。'), SLV),
       CC(g('B', 'Salt of the Kawar oases and taxed trans-Saharan trade.', '卡瓦尔绿洲之盐与课税之跨撒哈拉贸易。'), g('B', 'Expansion to the Kawar oases in the 11th century.', '11世纪扩张至卡瓦尔绿洲。'),
          ISL, TSA, g('B', 'Regular taxation of farmers around Njimi replaced raiding.', '尼米周围对农民之常规征税取代劫掠。'), SLV),
       CC(g('B', 'Trade with Tunis and Egypt; a hostel for Kanem in Cairo.', '与突尼斯及埃及贸易；开罗设加涅姆客舍。'), g('A', '40,000 horsemen; rule from Lake Chad to Waddan in the Fezzan.', '骑兵四万；自乍得湖至费赞之瓦丹。'),
          g('B', 'Pilgrimages to Mecca, scholars in Cairo, the Mune opened.', '朝觐麦加，学者居开罗，开启穆内。'), TSA, g('B', 'A strong mai ruling through fief-holders.', '强势之迈经采邑领主统治。'), SLV),
       CC(L('trade disrupted by succession wars.', '贸易为继承战争所扰。'), g('D', 'The Bilala killed four mais and took Njimi.', '比拉拉人杀四迈并取尼米。'), ISL, TSA,
          g('D', 'Wars between the Dawudid and Idrisid lines.', '达伍德系与伊德里斯系之战。'), STR),
       CC(g('C', 'A court without a fixed capital; Bornu\'s farming.', '无固定都城之朝廷；博尔努之农耕。'), g('D', 'Some fifteen mais in rapid succession, many killed.', '约十五位迈相继，多遭杀害。'),
          g('C', 'A letter to Sultan Barquq of Egypt (1392).', '致埃及苏丹巴尔库克书（1392年）。'), TSA, g('D', 'Century of civil war between branches of the house.', '王族支系间百年内战。'), STR),
       CC(g('B', 'Ngazargamu the southern terminus of the Saharan routes.', '恩加扎尔加穆为撒哈拉商路南端。'), g('B', 'Retook Kanem; Kano paid tribute.', '收复加涅姆；卡诺纳贡。'),
          g('B', 'Kanuri spread over a wide area; mais styled caliphs.', '卡努里语广为传播；迈称哈里发。'), TSA, g('B', 'A walled capital and fiefs under a strong court.', '筑城之都与强势朝廷下之采邑。'), STR),
       CC(g('B', 'The central Sudan\'s trade hub after Songhai\'s fall.', '桑海亡后为中苏丹贸易枢纽。'), g('A', 'Ottoman-trained musketeers; sway from Hausaland to the Fezzan.', '奥斯曼训练之火枪兵；势及豪萨地区至费赞。'),
          g('A', 'Centre of Islamic learning for central Africa; Ibn Furtu\'s chronicles.', '中部非洲之伊斯兰学术中心；伊本·富尔图之编年史。'), g('B', 'Turkish muskets and instructors adopted (1570s–1589).', '引进土耳其火枪与教官（1570年代—1589年）。'),
          g('B', 'Idris Alooma\'s legal and military reforms; orderly successions.', '伊德里斯·阿卢马之法律与军事改革；继承有序。'), STR),
       CC(g('C', 'Kawar lost to the Tuareg; trade shifted to Hausaland.', '卡瓦尔失于图阿雷格人；贸易转向豪萨地区。'), g('B', 'Still the main military power of the Chad Basin.', '仍为乍得盆地主要军事强国。'),
          g('B', 'Sufism and Islamic learning spread to rural areas.', '苏菲主义与伊斯兰学术传入乡村。'), g('C', 'Gunpowder weapons abandoned by about 1700.', '约1700年已弃用火器。'), g('B', 'A long-lived court at Ngazargamu with fiefs.', '恩加扎尔加穆长存之朝廷与采邑。'),
          g('D', 'Famines and drought of the Little Ice Age.', '小冰期之饥荒与干旱。')),
       CC(L('trade declining.', '贸易衰退。'), g('D', 'Beaten by Mandara (1781); Ngazargamu sacked (1808).', '败于曼达拉（1781年）；恩加扎尔加穆遭劫（1808年）。'), ISL, TSA,
          g('D', 'Internal strife and the loss of the western provinces.', '内乱与西部诸省之失。'), g('D', 'War, flight and possibly plague in the core.', '核心区之战乱、逃亡或疫病。')),
       CC(g('B', 'Kukawa grew into a great metropolis of the Sudan.', '库卡瓦发展为苏丹地区之大都会。'), g('B', 'Al-Kanemi\'s 30,000 cavalry drove back the Fulani.', '卡内米之三万骑兵击退富拉尼人。'),
          g('B', 'Al-Kanemi\'s letters disputing the jihad\'s legitimacy.', '卡内米驳斥圣战正当性之书信。'), TSA, g('C', 'Puppet mais beside the shehu; a civil war in 1846.', '谢胡侧之傀儡迈；1846年内战。'), STR),
       CC(g('C', 'Cut off from the Saharan trade; ivory and feathers lost value.', '与撒哈拉贸易隔绝；象牙与羽毛贬值。'), g('C', 'About 10,000 cavalry; routed by Rabih in 1893.', '约一万骑兵；1893年为拉比赫所溃。'),
          g('C', 'Kukawa\'s scholars and court; visited by Barth and Nachtigal.', '库卡瓦之学者与宫廷；巴特与纳赫蒂加尔到访。'), TSA, g('C', 'A coup (1853–1854) and contested successions.', '政变（1853—1854年）与继承之争。'), STR)],
  BIL: [CC(L('the Kanem pastures and Saharan routes.', '加涅姆牧场与撒哈拉商路。'), g('B', 'Killed several mais and drove the Sayfawa from Kanem.', '杀数位迈并逐赛法瓦出加涅姆。'),
           g('C', 'Mamluk chancery rank equal to the Sayfawa.', '马穆鲁克公文中与赛法瓦同级。'), TSA, L('sultans with an aristocracy.', '苏丹与贵族阶层。'), ORDY),
        CC(L('tribute paid to Bornu.', '向博尔努纳贡。'), g('C', 'Risings against Bornu, each defeated.', '屡次反抗博尔努，皆败。'), ORDY, TSA,
           L('its own succession under tribute.', '纳贡下自主继承。'), ORDY)],
  DAM: [CC(g('B', 'The Tripoli–Kano caravan route, salt pans and ostrich feathers.', '的黎波里—卡诺商道、盐池与鸵鸟羽毛。'), g('B', 'Absorbed Bornu\'s western vassals; sacked Munio.', '并吞博尔努西部附庸；劫穆尼奥。'),
           ORDY, g('B', 'Cannon and gun carriages made in Zinder.', '津德尔自造火炮与炮车。'), g('B', 'Slave officials under the ciroma and yakudima.', '奇罗马与亚库迪马下之奴隶官员。'),
           g('C', 'Tanimun\'s laws protecting the gawo trees.', '塔尼蒙保护加沃树之法令。')),
        CC(g('B', 'Zinder the largest town of the region.', '津德尔为地区最大城镇。'), g('C', 'Repelled Sokoto but gained no land; fell to France.', '击退索科托然未得地；终为法国所灭。'),
           ORDY, g('B', 'Locally cast artillery.', '自铸火炮。'), g('C', 'A succession war in 1884.', '1884年继承战争。'), ORDY)],
  RAB: [CC(g('D', 'Bornu\'s farming ruined by plunder and heavy tax.', '博尔努农业为劫掠与重税所毁。'), g('B', 'Defeated Bagirmi, Bornu and early French columns.', '败巴吉尔米、博尔努及早期法军纵队。'),
           L('a soldiers\' state; no lasting works.', '军人之国；无传世之作。'), g('C', 'Imported rifles and 44 light guns.', '进口步枪与四十四门轻炮。'),
           g('C', 'An emir and a military council; a fixed yearly tax.', '埃米尔与军事会议；固定年税。'), g('D', 'Kukawa destroyed; revolts and mass flight.', '库卡瓦被毁；叛乱与大规模逃亡。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
