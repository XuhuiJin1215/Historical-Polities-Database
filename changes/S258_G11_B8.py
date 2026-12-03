"""S258 — S3-G11-B8: Southern Italy, Sicily and Crete, 800–1140 (standards v1.58; S250 screening, batch plan B8).
Treats the Duchy of Naples (P00287), the Principality of Salerno (P00346), Lombard Capua (P00352), the Principality of Benevento
(P01419), Norman Capua (P01420) and the County of Sicily (P00489); adds the Emirate of Crete (C052), the Duchy of Amalfi and the
Duchy of Gaeta (C054), the Emirate of Sicily (C053), the County and Duchy of Apulia and Calabria (C067) and, by the test of C055,
the Emirate of Bari. Tests Sorrento (C054), the Arabs of Taranto (C055) and the qaid lordships of Sicily (C053). Every legacy ruler row
checked against the enwiki lists with an independent source; re-phasing, dated attributes, present-day codes, per-phase measures,
events, the flag check (none attested), unions, administrations (W10), crosswalk (Cliopatria v0.21, cloned 2026-11-21) and ratings
(rubric v2.1).
PROPOSED 2026-11-21 (S258); APPLIED 2026-11-21 (S258, D1–D8 a approved). Report notes/sessions/2026-11-21-S258-G11-B8.md. Templates: changes/S257_G11_B7.py, changes/S256_G11_B6.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Capua 866–871: 'a' a dependency gap: Louis II deposed Landulf II and set Duke Lambert I of Spoleto over Capua (an outsider
     installed by an overlord, I5 V1); Lambert's row deleted | 'b' no gap, Lambert a rival claimant (`disputed`: his own article
     says the siege failed).
  D2 Gaeta (C054): 'a' three spans, c. 867–1032, 1045–1064 and 1091–1140 (dependency gaps under Capua, Salerno and the Normans;
     Britannica: autonomous after 915, capitulated 1140) | 'b' one span 867–1032 (the later dukes recorded i5_v1).
  D3 Emirate of Sicily start (C053): 'a' 948, al-Hasan al-Kalbi, the governorship held in his house by its own process with the
     caliph's confirmation (S184 R6 a) | 'b' 970 (from Abu'l-Qasim; before that the caliph appointed and recalled).
  D4 Qaid lordships of Sicily 1044–1091 (C053): 'a' recorded `defer`, tested at the close after the B10 taifa tests set the
     reading for single-ruler taifas (R3 a) | 'b' tested now (Syracuse, Castrogiovanni, Catania, Trapani–Mazara as adds).
  D5 Emirate of Bari (C055): 'a' a polity c. 847–871 (three emirs, own wars and treaties; Abbasid investiture nominal, I1)
     | 'b' recorded `i4`.
  D6 Amalfi's end (C054): 'a' 1073 (the submission to Robert Guiscard; the risings of 1088–1089 and 1096–c. 1101 recorded i3)
     | 'b' a third span 1096–1101 (Marinus Sebastus).
  D7 Naples' end: 'a' 1139 (Britannica: Naples fell to the Normans in 1139; the nobles held the city after Sergius VII's death,
     1137, until after Mignano), with a vassal phase 1131–1139 | 'b' 1137 (legacy; the last duke's death).
  D8 Administrations (W10): 'a' two (Aghlabid and Fatimid Sicily 831–948; Byzantine Crete 961–1204) | 'b' none.

Run from the repo root:  python changes/S258_G11_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S258')
DATE = '2026-11-21'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
NAP, SAL, CAP, BEN, NCA, SIC = 'P00287', 'P00346', 'P00352', 'P01419', 'P01420', 'P00489'
BYZ, PAP, KSI, KIT, HRE, FAT, AGH, LBEN = 'P00176', 'P00317', 'P00521', 'P02128', 'P00338', 'P00385', 'P00325', 'P00260'
TAG = ('S3-G11-B8 (S258): ', 'S3-G11-B8（S258）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
DUKE, PRINCE, COUNT, GCOUNT, EMIR, JUDGE = 'title.duke_gongjue', 'title.prince', 'title.count_bojue', 'title.grand_count', 'title.emir', 'title.judge'
PREF, HYP, REGT = 'title.prefect_zhangguan', 'title.hypatus', 'title.regent_shezheng'
MON, RIV, RGT = 'monarch', 'rival_claimant', 'regent'

# ------------------------------------------------------------------ sources (2026-11-21)
S = dict(
    BR_SOUTH=('britannica_italy_south_774_1000', 'Encyclopaedia Britannica, "Italy: The south, 774–1000", "Salerno", "Pandulf I" and "prince" (read through search extracts, S258)',
              'https://www.britannica.com/place/Italy/The-south-774-1000',
              'The civil war of 839–849 ended in two principalities at Benevento and Salerno; by the end of the 9th century Capua was in effect a third state; the mid-9th century saw Amalfi\'s secession from Naples and the consuls of Gaeta autonomous from the 860s; six independent states (Gaeta, Capua, Benevento when it regained independence in the 980s, Naples, Amalfi, Salerno); Pandulf I ruled Capua–Benevento 961–981; Salerno the capital of an independent Lombard principality from 839.'),
    BR_NORM=('britannica_italy_papacy_normans', 'Encyclopaedia Britannica, "Italy: The papacy and the Normans", "Robert, duke of Apulia", "Roger I", "Roger II", "Nicholas II", "Drogo de Hauteville", "Roger, duke of Apulia" and "Gisulph II" (read through search extracts, S258)',
             'https://www.britannica.com/place/Italy/The-papacy-and-the-Normans',
             'In 1030 Sergius of Naples granted Aversa to Rainulf; Drogo count of Apulia 1046–1051; at Melfi (1059) Nicholas II invested Robert Guiscard as duke of Apulia, Calabria and Sicily and Richard of Aversa as prince of Capua, as vassals of Rome; Roger I count of Sicily from the capture of Palermo (1072), invested by Robert as his vassal; Robert took Salerno in 1076/1077; Roger Borsa duke 1085–1111; Roger II grand count 1105–1130, Calabria 1122, Apulia 1127, crowned king 1130, confirmed by Innocent II 1139.'),
    BR_AMALFI=('britannica_amalfi', 'Encyclopaedia Britannica, "Amalfi" and "city-state" (read through search extracts, S258)', 'https://www.britannica.com/place/Amalfi',
               'One of the first Italian maritime republics in the 9th century; submitted to the Normans in 1073; subdued and annexed by Roger II in 1131, sacked by the Pisans in 1135 and 1137.'),
    BR_GAETA=('britannica_gaeta', 'Encyclopaedia Britannica, "Gaeta" (read through a search extract, S258)', 'https://www.britannica.com/place/Gaeta',
              'A maritime republic in the 8th century and autonomous duchy after 915, it capitulated in 1140 to the Normans.'),
    BR_NAPLES=('britannica_naples', 'Encyclopaedia Britannica, "Naples" (Britannica Students) and "How long did Naples remain independent after rebelling against the Eastern emperors?" (read through search extracts, S258)',
               'https://kids.britannica.com/students/article/Naples/276024', 'A period of independence under local dukes followed Byzantine rule; Naples fell in 1139 to the Normans.'),
    BR_PAPAL=('britannica_papal_states_benevento', 'Encyclopaedia Britannica, "Papal States" and "Benevento" (read through search extracts, S258)', 'https://www.britannica.com/place/Papal-States',
              'By an alliance with the Normans in the late 11th century the papacy acquired the duchy of Benevento in 1077.'),
    SKIN=('skinner_family_power_gaeta', 'P. Skinner, Family Power in Southern Italy: The Duchy of Gaeta and its Neighbours, 850–1139 (Cambridge 1995), ch. 2 "The origins of dynastic rule" (Cambridge Core summary, through a search extract, S258)',
          'https://core-prod.cambridgecore.org/core/books/family-power-in-southern-italy/origins-of-dynastic-rule/B8B0F953B7CF4DDDF19DD9ED160E2B05',
          'Gaeta, Amalfi and Naples were each ruled by single powerful clans for all or part of 850–1050; the family that came to power at Gaeta in 867 has no known history before its emergence in the Gaetan documents.'),
    RAND=('randazzo_crete_2024', 'M. G. Randazzo, "Nikephoros Phokas and the Byzantine reconquista of the Islamic Emirate of Crete (961 AD): an alternative view", Imago Temporis. Medium Aevum 18 (2024) 141–160 (abstract through a search extract, S258)',
          'https://raco.cat/index.php/ImagoTemporis/article/download/427634/522121/628940', 'Nikephoros Phokas defeated the Islamic Emirate of Crete in 961.'),
    EBER=('encyclopedie_berbere_bari', 'Encyclopédie berbère 9 (1991), "Bari (émirat de)" (core.ac.uk, through a search extract, S258)', 'https://core.ac.uk/download/223954866.pdf',
          'The emir\'s power had grown strong enough that in 859 Benevento agreed to pay him tribute and give hostages; in 871 the emperor Louis II took Bari.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

VASSAL = ('a vassal phase (Ph2 d)', '藩属阶段（Ph2 d）')
SPAN_C = ('the start of a span after a gap (Ph2 c)', '中断后时段之开端（Ph2 c）')
SPAN_E = ('the end of a span before a gap (Ph2 c)', '中断前时段之结尾（Ph2 c）')

# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-21; hand points marked)
R_API = 'QID and coordinates from the English Wikipedia API (S258)'
R_HAND = 'QID from the English Wikipedia API; hand point, the API gives no coordinates (S258)'
for pid_, lat, lon, q, why in [('place.naples', '40.8358', '14.2486', 'Q2634', R_API), ('place.capua', '41.1059', '14.2134', 'Q58477', R_HAND),
                               ('place.palermo', '38.1111', '13.3517', 'Q2656', R_API)]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason=why)
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.amalfi', 'Amalfi', '阿马尔菲', 'Seat of the prefects and dukes of Amalfi (839–1073)', '阿马尔菲诸长官与公爵之驻地（839—1073年）', 'Amalfi', '阿马尔菲', 'ITA', '40.6337', '14.6026', 'Q80563'),
        ('place.gaeta', 'Gaeta', '加埃塔', 'Seat of the hypati and dukes of Gaeta; hand point', '加埃塔执政官与公爵之驻地；坐标为手工定点', 'Gaeta', '加埃塔', 'ITA', '41.2117', '13.5714', 'Q128089'),
        ('place.chandax', 'Chandax', '汉达克斯', 'Rabḍ al-Khandaq, the fortress-capital built by the Andalusian emirs of Crete; modern Heraklion', '拉巴德·汉达格，克里特安达卢斯埃米尔所筑之要塞都城；今伊拉克利翁',
         'Heraklion', '伊拉克利翁', 'GRC', '35.3403', '25.1344', 'Q160544'),
        ('place.bari', 'Bari', '巴里', 'Seat of the emirs of Bari (c. 847–871), later of the Byzantine catepans', '巴里埃米尔之驻地（约847—871年），后为拜占庭督军驻地', 'Bari', '巴里', 'ITA', '41.1253', '16.8667', 'Q3519'),
        ('place.melfi', 'Melfi', '梅尔菲', 'Seat of the Norman counts of Apulia from 1042', '1042年起诺曼阿普利亚伯爵之驻地', 'Melfi', '梅尔菲', 'ITA', '41', '15.65', 'Q30565'),
        ('place.mileto', 'Mileto', '米莱托', 'Roger I\'s seat in Calabria; hand point', '罗杰一世于卡拉布里亚之驻地；坐标为手工定点', 'Mileto', '米莱托', 'ITA', '38.6083', '16.0667', 'Q54720')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=q, source=W)
for id_, en, zh, nen, nzh, g in [
        ('title.prefect_zhangguan', 'Prefect', '长官', 'Praefecturius: the elected chief magistrate of Amalfi before the hereditary judges and dukes (839–914)', '阿马尔菲世袭法官与公爵出现前之民选首席长官（839—914年）', 'n'),
        ('title.hypatus', 'Hypatus', '执政官（希帕托斯）', 'Byzantine consular title (hypatos) borne by the first rulers of Gaeta before the ducal title (933)', '加埃塔早期统治者于称公爵（933年）前所用之拜占庭执政官衔', 'm')]:
    d.add_term('titles', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g, source=W)

# ------------------------------------------------------------------ 1. polities and spans (names, enwiki and Wikidata checked against the API: article titles, not redirects)
ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
# ---- Naples (D7 a: end 1139)
d.set_polity(NAP, source=W + ';' + BR_NAPLES, enwiki='Duchy of Naples', wikidata='Q1051600', present_day_codes='ITA')
d.set_span(NAP, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_SOUTH,
           note_en=TAG[0] + ('Byzantine duchy whose dukes were appointed from Constantinople or Sicily until the citizens elected Sergius I, dux of Cumae (840), '
                             'who made the office hereditary (his son co-duke from 850) and minted in his own name: counted from then, when Naples was de facto '
                             'independent (I5 V1). Papal suzerainty from 763 and the elected Stephen III (821) were steps towards it (A0475). Ends 1027, when Pandulf IV '
                             'of Capua took the city and expelled Sergius IV. Nominal start: 763 (Stephen II\'s turn to Rome).' + ADD_TIER +
                             '840 (the charters and coins of the dukes; John the Deacon\'s Gesta episcoporum Neapolitanorum).'),
           note_zh=TAG[1] + ('拜占庭公国，公爵由君士坦丁堡或西西里任命，至市民推举库迈公爵塞尔吉乌斯一世（840年）；其使公爵职世袭（850年起其子为共治公爵）并以己名铸币：'
                             '自此起算，那不勒斯事实独立（I5 V1）。763年起奉教宗为宗主与821年推选斯德望三世为其先声（A0475）。1027年卡普阿之潘杜尔夫四世取该城、逐塞尔吉乌斯四世而止。'
                             '名义起始：763年（斯德望二世转向罗马）。' + ADD_TIER_ZH + '840年（诸公爵之特许状与钱币；执事约翰《那不勒斯主教事迹》）。'))
d.set_span(NAP, 2, end='1139', start_precision='exact', end_precision='exact', certainty='probable', source=W + ';' + BR_NAPLES + ';' + BR_NORM,
           note_en=('After a gap (1027–1029: Pandulf IV of Capua held the city), Duke Sergius IV returned with Norman help (1029) and granted Aversa to Rainulf (1030). '
                    'John V did homage to Guaimar IV of Salerno. Sergius VII submitted to Roger II (1131), joined the rising of Robert II of Capua and held out '
                    'in the siege of 1135–1136, and fell at Rignano fighting for Roger (1137); the nobles then held the city until its submission after the '
                    'Treaty of Mignano (1139; Britannica: "Naples fell in 1139 to the Normans"). D7 a; under D7 b the polity would end in 1137.'),
           note_zh=('经中断（1027—1029年：卡普阿之潘杜尔夫四世据有该城）后，塞尔吉乌斯四世公爵借诺曼人之助复位（1029年），以阿韦尔萨封予赖努尔夫（1030年）。约翰五世向萨莱诺之'
                    '瓜伊马尔四世称臣。塞尔吉乌斯七世降于罗杰二世（1131年），后加入卡普阿之罗贝尔二世之叛，于1135—1136年围城中坚守，1137年于里尼亚诺为罗杰作战而死；其后贵族据城，'
                    '至米尼亚诺条约后降服（1139年；大英百科：“那不勒斯于1139年陷于诺曼人”）。D7 a；依D7 b则终于1137年。'))
# ---- Salerno
d.set_polity(SAL, source=W + ';' + BR_SOUTH, enwiki='Principality of Salerno', wikidata='Q1065299', present_day_codes='ITA')
d.set_span(SAL, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_SOUTH + ';' + BR_NORM,
           note_en=TAG[0] + ('From the Divisio of 849, by which Louis II split the Lombard principality of Benevento and made Siconulf (proclaimed prince at Salerno '
                             'in 839/840, a rival government in the civil war, S217 R3 a) prince of Salerno. Pandulf Ironhead of Capua succeeded by adoption (978) and '
                             'Manso of Amalfi, recognised by Otto II, ruled 981–983: personal unions (v1.15). Guaimar IV held Capua (1038–1047), Amalfi, Gaeta and Sorrento '
                             'and was acclaimed Duke of Apulia and Calabria (1042–1047). Ends with Robert Guiscard\'s capture of Salerno (December 1076 – 1077). '
                             'Nominal start: 839 (Siconulf\'s proclamation; Britannica dates the independent principality from 839).' + ADD_TIER +
                             '849 (the Divisio\'s text; Erchempert\'s history, c. 889).'),
           note_zh=TAG[1] + ('自849年分国协议起算：路易二世分割伦巴第贝内文托亲王国，立西科努尔夫（839/840年于萨莱诺称亲王，内战中之对立政府，S217 R3 a）为萨莱诺亲王。'
                             '卡普阿之铁头潘杜尔夫以养子身份继承（978年），获奥托二世承认之阿马尔菲之曼索统治981—983年：均为君合国（v1.15）。瓜伊马尔四世兼领卡普阿（1038—1047年）、'
                             '阿马尔菲、加埃塔与索伦托，并被拥为阿普利亚与卡拉布里亚公爵（1042—1047年）。1076年12月至1077年罗贝尔·吉斯卡尔攻取萨莱诺而止。'
                             '名义起始：839年（西科努尔夫称亲王；大英百科以839年为独立亲王国之始）。' + ADD_TIER_ZH + '849年（分国协议文本；埃尔凯姆佩特史书，约889年）。'))
# ---- Lombard Capua (D1 a: gap 866–871)
d.set_polity(CAP, source=W + ';' + BR_SOUTH, enwiki='Principality of Capua', wikidata='Q1280122', present_day_codes='ITA')
d.add_gap(CAP, last_year=866, resume_year=871, source=W + ';' + BR_SOUTH,
          reason_en='D1 a: Louis II deposed Landulf II and set Lambert I of Spoleto over Capua (866–871), an outsider installed by an overlord (I5 V1)')
d.set_span(CAP, 1, start_precision='exact', end_precision='exact', certainty='probable', source=W + ';' + BR_SOUTH,
           note_en=TAG[0] + ('Capua was a Lombard gastaldate, then a county of Salerno under the Divisio (849), until Count Pando declared it independent of '
                             'Salerno (861); by the end of the century "Capua was in effect a third state" (Britannica). Ends for the first span in June 866, '
                             'when Louis II deposed the count-bishop Landulf II and imposed Duke Lambert I of Spoleto (D1 a; under D1 b there is no gap and '
                             'Lambert is a rival claimant, since his own article says the siege failed). Nominal start: 840 (Landulf I\'s gastaldate under '
                             'Siconulf).' + ADD_TIER + '861 (Erchempert\'s history, c. 889).'),
           note_zh=TAG[1] + ('卡普阿原为伦巴第之加斯塔尔德辖区，依分国协议（849年）为萨莱诺之伯国，至潘多伯爵宣布脱离萨莱诺独立（861年）；至该世纪末“卡普阿实际上已成第三个国家”'
                             '（大英百科）。第一时段于866年6月止：路易二世废伯爵兼主教兰道尔夫二世，强立斯波莱托公爵朗贝尔一世（D1 a；依D1 b则无中断，朗贝尔为争位者，因其本人条目谓围城未果）。'
                             '名义起始：840年（兰道尔夫一世于西科努尔夫治下任加斯塔尔德）。' + ADD_TIER_ZH + '861年（埃尔凯姆佩特史书，约889年）。'))
d.set_span(CAP, 2, start_precision='exact', end_precision='exact', certainty='probable', source=W + ';' + BR_SOUTH,
           note_en=('After a gap (866–871: Louis II\'s appointee Lambert of Spoleto held Capua), Landulf II was reinstated when Lambert joined the princes\' revolt '
                    'against the emperor (871). Atenulf I took the princely style (887) and conquered Benevento (899–900), declaring the two principalities one '
                    'with co-rule of fathers and sons, until Pandulf Ironhead\'s death (981). Pandulf IV was deposed by Henry II (1022) and Conrad II (1038); '
                    'Guaimar IV of Salerno held Capua by imperial grant (1038–1047), a personal union. Ends with the conquest by Richard Drengot, Count of Aversa '
                    '(1058, R2); Landulf VIII kept the city under him until 1062.'),
           note_zh=('经中断（866—871年：路易二世所立之斯波莱托之朗贝尔据卡普阿）后，朗贝尔加入诸亲王反抗皇帝之叛（871年），兰道尔夫二世复位。阿泰努尔夫一世称亲王（887年），'
                    '征服贝内文托（899—900年），宣布两亲王国合一并行父子共治，至铁头潘杜尔夫卒（981年）。潘杜尔夫四世先后为亨利二世（1022年）与康拉德二世（1038年）所废；萨莱诺之'
                    '瓜伊马尔四世依皇帝之授据卡普阿（1038—1047年），为君合国。1058年阿韦尔萨伯爵理查·德伦戈特征服而止（R2）；兰道尔夫八世于其治下保有该城至1062年。'))
# ---- Benevento (981–1050, 1054–1077)
d.set_polity(BEN, source=W + ';' + BR_PAPAL, present_day_codes='ITA')
d.set_span(BEN, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_SOUTH,
           note_en=TAG[0] + ('Formed in 981, when the Beneventans set up Pandulf II, of a branch of the Capuan princely house, after Pandulf Ironhead\'s death, ending '
                             'the union with Capua (Britannica: Benevento "regained independence in the 980s"). The citizens won a first commune (1015) and submitted '
                             'briefly to Byzantium and to Henry II (1022). Ends 1050, when the citizens expelled the princes. No enwiki of its own: "Duchy of Benevento" '
                             'is P00260\'s article.' + ADD_TIER + '981 (the Annales Beneventani; the princes\' charters).'),
           note_zh=TAG[1] + ('981年铁头潘杜尔夫死后，贝内文托人立卡普阿亲王家族旁支之潘杜尔夫二世，终结与卡普阿之联合而成（大英百科：贝内文托“于980年代重获独立”）。市民争得首个公社'
                             '（1015年），一度降于拜占庭与亨利二世（1022年）。1050年市民逐亲王而止。无单独英文维基条目：“Duchy of Benevento”为P00260之条目。'
                             + ADD_TIER_ZH + '981年（《贝内文托年代记》；诸亲王之特许状）。'))
d.set_span(BEN, 2, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_PAPAL,
           note_en=('After a gap (1050–1054: the citizens expelled the princes and submitted to Leo IX, who ruled through the rector Rudolf), the Beneventans recalled '
                    'Pandulf III and Landulf VI as papal vassals (1054). Ends with Landulf VI\'s death (1077), when the papacy acquired Benevento (Britannica); '
                    'Robert Guiscard\'s rule (1078–1081) is a Norman occupation, not a continuation (R2).'),
           note_zh=('经中断（1050—1054年：市民逐亲王并降于利奥九世，其以总督鲁道夫治之）后，贝内文托人召回潘杜尔夫三世与兰道尔夫六世为教宗藩属（1054年）。1077年兰道尔夫六世卒，'
                    '教廷取得贝内文托而止（大英百科）；罗贝尔·吉斯卡尔之统治（1078—1081年）为诺曼占领，非其延续（R2）。'))
# ---- Norman Capua
d.set_polity(NCA, source=W + ';' + BR_NORM, present_day_codes='ITA')
d.set_span(NCA, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_NORM,
           note_en=TAG[0] + ('Norman principality of the Drengot house, from Richard I\'s conquest (1058; prince by papal investiture at Melfi, 1059, which is no V1 '
                             'failure). The citizens raised the Lombard Lando IV against Richard II (1091–1098). Robert II, invested by Honorius II (1128), did homage '
                             'to Roger II as duke of Apulia (1129) and king (1130): a vassal phase (Ph2 d). Ends when Roger II took Capua and expelled Robert II '
                             '(1134–1135). No enwiki of its own: "Principality of Capua" is P00352\'s article.' + ADD_TIER + '1058 (Amatus of Montecassino, c. 1080).'),
           note_zh=TAG[1] + ('德伦戈特家族之诺曼亲王国，自理查一世征服（1058年；1059年于梅尔菲受教宗授封为亲王，不构成V1不符）起算。市民曾拥立伦巴第人兰多四世以对抗理查二世（1091—1098年）。'
                             '罗贝尔二世受霍诺留二世授封（1128年），向作为阿普利亚公爵（1129年）及国王（1130年）之罗杰二世称臣：藩属阶段（Ph2 d）。1134—1135年罗杰二世取卡普阿、逐罗贝尔二世而止。'
                             '无单独英文维基条目：“Principality of Capua”为P00352之条目。' + ADD_TIER_ZH + '1058年（蒙特卡西诺之阿马图斯，约1080年）。'))
d.set_span(NCA, 2, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_NORM,
           note_en=('After a gap (1135–1137: Roger II held Capua and made his son Alfonso prince), Robert II returned with Emperor Lothair III\'s army (1137). Ends with '
                    'the Treaty of Mignano (1139), by which Innocent II recognised Roger II as prince of Capua.'),
           note_zh=('经中断（1135—1137年：罗杰二世据卡普阿并立其子阿方索为亲王）后，罗贝尔二世随皇帝洛泰尔三世之军返回（1137年）。1139年米尼亚诺条约，英诺森二世承认罗杰二世为卡普阿亲王而止。'))
# ---- County of Sicily (start 1072)
d.set_polity(SIC, source=W + ';' + BR_NORM, enwiki='County of Sicily', wikidata='Q1917014', present_day_codes='ITA;MLT')
d.set_span(SIC, 1, start='1072', start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_NORM,
           note_en=TAG[0] + ('Norman county of Roger I, invested by his brother Robert Guiscard after the surrender of Palermo (10 January 1072; the legacy start 1071 '
                             'was the siege), with a limited right to govern and tax (Britannica) and Guiscard keeping half of Palermo, Messina and the Val Demone: a '
                             'vassal phase to Guiscard\'s death (1085, Ph2 d). Roger I completed the conquest (Noto, 1091), took Malta and the Calabrian castles and the '
                             'apostolic legateship (1098); Adelaide del Vasto was regent for Simon and Roger II (1101–1112). Roger II took Calabria (1122) and inherited '
                             'Apulia (1127); his coronation (1130) united his lands as a new kingdom (R1).' + ADD_TIER + '1072 (Geoffrey Malaterra and Amatus, both '
                             'c. 1080–1100).'),
           note_zh=TAG[1] + ('罗杰一世之诺曼伯国：巴勒莫投降（1072年1月10日；旧数据之1071年为围城之年）后其兄罗贝尔·吉斯卡尔授之，治权与税权有限（大英百科），吉斯卡尔自留巴勒莫之半、'
                             '墨西拿与德莫内谷：至吉斯卡尔卒（1085年）为藩属阶段（Ph2 d）。罗杰一世完成征服（诺托，1091年），取马耳他与卡拉布里亚诸堡并获宗座特使权（1098年）；阿德莱德·德尔瓦斯托'
                             '为西蒙与罗杰二世摄政（1101—1112年）。罗杰二世取卡拉布里亚（1122年），继承阿普利亚（1127年）；其加冕（1130年）合诸领地为新王国（R1）。'
                             + ADD_TIER_ZH + '1072年（杰弗里·马拉泰拉与阿马图斯，均约1080—1100年）。'))

# ---- the adds (C052, C054, C055, C053, C067): Crete, Amalfi, Bari, Gaeta, Sicily, Apulia — in order of start
def add(fields, spans, phases, src, why):
    return d.add_polity(fields={'lineage_id': '', 'region_id': SE, 'evidence_tier': 'A', 'qualifier_en': '', 'qualifier_zh': '', **fields},
                        spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
CRE = add({'name_en': 'Emirate of Crete', 'name_zh': '克里特埃米尔国', 'present_day_codes': 'GRC', 'founder_en': 'Abu Hafs Umar', 'founder_zh': '阿布·哈夫斯·欧麦尔',
           'enwiki': 'Emirate of Crete', 'wikidata': 'Q603771'},
          [{'start': 827, 'end': 961, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': 'probable', 'source': W + ';' + RAND,
            'note_en': TAG[0] + ('S250 C052. Andalusian exiles under Abu Hafs Umar al-Iqritishi, expelled from Alexandria by Abdallah ibn Tahir (827), conquered Crete '
                                 '(827/828; Christides and Makrypoulias argue for c. 824) and built Chandax. The emirs recognised the Abbasid caliphs (nominal, I1) and '
                                 'had close ties with Tulunid Egypt, but were de facto independent: they defeated the Byzantine expeditions of 827–829, 843, 911 and 949, '
                                 'raided the Aegean and held tribute from Naxos and other islands; Shu\'ayb I paid tribute to Byzantium for about a decade after Kardia '
                                 '(c. 873). Ends with Nikephoros Phokas\' siege and capture of Chandax (6 March 961); the island became a Byzantine theme (A).' + ADD_TIER +
                                 'the emirs\' coins (9th century) and the Byzantine accounts of the expeditions of 827–829 (Genesios and Theophanes Continuatus, from '
                                 'contemporary records).'),
            'note_zh': TAG[1] + ('S250 C052。阿布·哈夫斯·欧麦尔·伊克里提希所率安达卢斯流亡者为阿卜杜拉·本·塔希尔逐出亚历山大港（827年）后征服克里特（827/828年；克里斯蒂德斯与'
                                 '马克里普利亚斯主张约824年），筑汉达克斯城。诸埃米尔奉阿拔斯哈里发为宗主（名义，I1），与图伦埃及关系密切，然事实独立：击退拜占庭827—829年、843年、911年与949年'
                                 '之远征，侵掠爱琴海，向纳克索斯等岛征贡；卡尔迪亚之役（约873年）后舒艾卜一世约十年向拜占庭纳贡。961年3月6日尼基弗鲁斯·福卡斯围攻并攻取汉达克斯而止；岛屿成为'
                                 '拜占庭军区（A）。' + ADD_TIER_ZH + '诸埃米尔之钱币（9世纪）与拜占庭关于827—829年远征之记载（格内西奥斯与《塞奥法内斯续编》，据同时代记录）。')}],
          [P(827, 873, 'Abu Hafs and Shu\'ayb I', '阿布·哈夫斯与舒艾卜一世',
             'From the Arab conquest of Crete (c. 827): the defeat of the expeditions of Photeinos and Krateros, the battle of Thasos (829), Theoktistos\' landing (843) and the raids on Athos and the Peloponnese, until the defeat at Kardia (c. 873).',
             '自阿拉伯人征服克里特（约827年）起：击败福泰诺斯与克拉特罗斯之远征，萨索斯之战（829年），塞奥克提斯托斯登陆（843年），侵掠阿索斯与伯罗奔尼撒，至卡尔迪亚之败（约873年）止。'),
           P(873, 949, 'Tribute and renewed raids', '纳贡与再起之侵掠',
             'From the defeat at Kardia (c. 873): tribute to Byzantium, then raids with the Syrian and North African fleets, the poll-tax on Naxos, the captives of Thessalonica (904) and the defeat of Himerios (911–912), until the rout of Gongyles (949).',
             '自卡尔迪亚之败（约873年）起：向拜占庭纳贡，继而与叙利亚及北非舰队合力侵掠，向纳克索斯征人头税，塞萨洛尼基之俘虏（904年），击败希梅里奥斯（911—912年），至大败贡吉莱斯（949年）止。'),
           P(949, 961, 'Abd al-Aziz and the reconquest', '阿卜杜勒-阿齐兹与拜占庭收复',
             'From the rout of Gongyles\' expedition (949): Abd al-Aziz ibn Shu\'ayb\'s raids, until Nikephoros Phokas took Chandax (961).',
             '自贡吉莱斯远征之溃败（949年）起：阿卜杜勒-阿齐兹·本·舒艾卜之侵掠，至尼基弗鲁斯·福卡斯攻取汉达克斯（961年）止。')],
          W + ';' + RAND, 'Emirate of Crete, c. 827–961 (S250 C052)')
assert CRE == 'P02131', CRE
AMA = add({'name_en': 'Duchy of Amalfi', 'name_zh': '阿马尔菲公国', 'present_day_codes': 'ITA', 'founder_en': 'Peter', 'founder_zh': '彼得',
           'enwiki': 'Duchy of Amalfi', 'wikidata': 'Q686312'},
          [{'start': 839, 'end': 1039, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'certain', 'source': W + ';' + BR_SOUTH + ';' + SKIN,
            'note_en': TAG[0] + ('S250 C054. Amalfi, a Neapolitan dependency taken by Sicard of Benevento (838), freed itself on Sicard\'s murder (839) and elected '
                                 'prefects; it did not return to Naples ("the effective secession of nearby Amalfi from Neapolitan control", Britannica) and kept a '
                                 'nominal Byzantine allegiance (I1). Manso\'s line held power as judges and patricians from 914 and Sergius I founded the ducal house of '
                                 'Musco Comite (958); Manso I ruled Salerno 981–983 (personal union). Ends for the first span when Guaimar IV of Salerno conquered Amalfi '
                                 '(1039).' + ADD_TIER + '839 (the Chronicon Salernitanum and Erchempert, 9th–10th century; the Pactum Sicardi of 836 names the city).'),
            'note_zh': TAG[1] + ('S250 C054。阿马尔菲原为那不勒斯属地，为贝内文托之西卡尔德所取（838年），西卡尔德遇刺（839年）时自行解放并推选长官；其未复归那不勒斯（“邻近之阿马尔菲'
                                 '实际脱离那不勒斯控制”，大英百科），名义上仍奉拜占庭（I1）。914年起曼索一系以法官与贵族官身份掌权，塞尔吉乌斯一世创穆斯科·科米特公爵家族（958年）；曼索一世'
                                 '统治萨莱诺981—983年（君合国）。第一时段于萨莱诺之瓜伊马尔四世征服阿马尔菲（1039年）而止。' + ADD_TIER_ZH +
                                 '839年（《萨莱诺编年史》与埃尔凯姆佩特，9—10世纪；836年《西卡尔德协定》提及该城）。')},
           {'start': 1052, 'end': 1073, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'certain', 'source': W + ';' + BR_AMALFI,
            'note_en': ('After a gap (1039–1052: Guaimar IV of Salerno ruled Amalfi, Manso II as his blinded vassal from 1043), the Amalfitans rose and killed Guaimar '
                        '(1052) and John II returned. Ends with Amalfi\'s submission to Robert Guiscard (1073; Britannica: "submitted to the Normans in 1073"). '
                        'The risings of 1088–1089 (Gisulf II) and 1096–c. 1101 (Marinus Sebastus) are recorded i3 (D6 a). Nominal end: 1131 (Roger II\'s annexation).'),
            'note_zh': ('经中断（1039—1052年：萨莱诺之瓜伊马尔四世统治阿马尔菲，1043年起被刺瞎之曼索二世为其藩属）后，阿马尔菲人起事杀瓜伊马尔（1052年），约翰二世复位。'
                        '1073年阿马尔菲降于罗贝尔·吉斯卡尔而止（大英百科：“1073年降于诺曼人”）。1088—1089年（吉苏尔夫二世）与1096—约1101年（马里努斯·塞巴斯托斯）之起事记为i3'
                        '（D6 a）。名义终止：1131年（罗杰二世吞并）。')}],
          [P(839, 914, 'Elected prefects', '民选长官',
             'From the liberation from Sicard (839): elected prefects with Atrani, the alliance that freed Siconulf, the Campanian League at Ostia (849), the war with Sorrento and Naples (897), until Mastalus I became sole ruler as judge (914).',
             '自摆脱西卡尔德（839年）起：与阿特拉尼共推长官，联合助西科努尔夫脱困，坎帕尼亚同盟之奥斯蒂亚之战（849年），与索伦托及那不勒斯之战（897年），至马斯塔卢斯一世以法官身份独掌大权（914年）止。'),
           P(914, 1039, 'Judges and dukes', '法官与公爵',
             'From Mastalus I\'s sole rule as judge (914): the Fatimid trade, the dukes of the Musco Comite house (958), Manso I\'s rule of Salerno (981–983), the archbishopric (987) and the regencies of Maria of Capua, until Guaimar IV took Amalfi (1039).',
             '自马斯塔卢斯一世以法官身份独掌大权（914年）起：与法蒂玛王朝通商，穆斯科·科米特家族诸公爵（958年），曼索一世统治萨莱诺（981—983年），大主教区（987年），卡普阿之玛丽亚摄政，至瓜伊马尔四世取阿马尔菲（1039年）止。'),
           P(1052, 1073, 'Restored dukes', '复位之公爵',
             'From the rising of 1052: John II\'s third reign, Sergius III and the infant John III, until the submission to Robert Guiscard (1073).',
             '自1052年起事起：约翰二世第三次在位，塞尔吉乌斯三世与幼主约翰三世，至降于罗贝尔·吉斯卡尔（1073年）止。')],
          W + ';' + BR_AMALFI, 'Duchy of Amalfi, 839–1073 with a gap 1039–1052 (S250 C054, D6 a)')
assert AMA == 'P02132', AMA
BAR = add({'name_en': 'Emirate of Bari', 'name_zh': '巴里埃米尔国', 'present_day_codes': 'ITA', 'founder_en': 'Khalfun', 'founder_zh': '哈勒丰',
           'enwiki': 'Emirate of Bari', 'wikidata': 'Q1878022'},
          [{'start': 847, 'end': 871, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': 'probable', 'source': W + ';' + EBER,
            'note_en': TAG[0] + ('S250 C055; D5 a. Khalfun, a Berber mawla of the Aghlabids, took Byzantine Bari without the support of any Muslim state (c. 847, '
                                 'al-Baladhuri; briefly occupied 840/841). His successors Mufarrij ibn Sallam and Sawdan sought the title of wali from the Abbasid '
                                 'caliph, granted in 864 (investiture of their own choice, I1 nominal), took Matera and Oria, made Adelchis of Benevento pay tribute and '
                                 'give hostages (859; Encyclopédie berbère) and exchanged envoys with Salerno. Ends with Louis II\'s capture of Bari and of Sawdan '
                                 '(February 871). Under D5 b the emirate would be recorded i4.' + ADD_TIER + 'c. 867 (the Itinerarium of the monk Bernard; Erchempert, '
                                 'c. 889).'),
            'note_zh': TAG[1] + ('S250 C055；D5 a。阿格拉布王朝之柏柏尔释奴哈勒丰未得任何穆斯林国家支持而取拜占庭之巴里（约847年，据巴拉兹里；840/841年曾短暂占领）。其继任者穆法里吉·'
                                 '本·萨拉姆与萨乌丹向阿拔斯哈里发请求总督之衔，864年获授（由其自择之授职，I1名义），取马泰拉与奥里亚，迫贝内文托之阿德尔基斯纳贡并质子（859年；'
                                 '《柏柏尔百科全书》），并与萨莱诺互遣使节。871年2月路易二世攻取巴里、俘萨乌丹而止。依D5 b则此埃米尔国记为i4。' + ADD_TIER_ZH +
                                 '约867年（修士贝尔纳之行记；埃尔凯姆佩特，约889年）。')}],
          [P(847, 871, 'Emirs of Bari', '巴里诸埃米尔',
             'From Khalfun\'s capture of Bari (c. 847): Mufarrij\'s request for caliphal recognition, Sawdan\'s raids into Benevento and Campania, the Abbasid investiture (864) and Louis II\'s campaigns (866–871), until the fall of Bari (871).',
             '自哈勒丰攻取巴里（约847年）起：穆法里吉请求哈里发承认，萨乌丹侵掠贝内文托与坎帕尼亚，阿拔斯授职（864年），路易二世之征讨（866—871年），至巴里陷落（871年）止。')],
          W + ';' + EBER, 'Emirate of Bari, c. 847–871 (S250 C055, D5 a)')
assert BAR == 'P02133', BAR
GAE = add({'name_en': 'Duchy of Gaeta', 'name_zh': '加埃塔公国', 'present_day_codes': 'ITA', 'founder_en': 'Docibilis I', 'founder_zh': '多奇比利斯一世',
           'enwiki': 'Duchy of Gaeta', 'wikidata': 'Q2457072'},
          [{'start': 867, 'end': 1032, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'certain', 'source': W + ';' + SKIN + ';' + BR_SOUTH,
            'note_en': TAG[0] + ('S250 C054; D2 a. Docibilis I seized power from the hypati Constantine and Marinus I, Byzantine agents and vassals of Naples, '
                                 '(867; Skinner: the family "came to power at Gaeta in 867") and made Gaeta de facto independent (Britannica: "the consuls of Gaeta ... '
                                 'were autonomous from the 860s"): he made peace with the Aghlabids, fought Capua and the pope and allied with the Saracens of the '
                                 'Garigliano. Docibilis II took the ducal title (933); nominal Byzantine allegiance until the mid-10th century, then the Western emperor '
                                 'and the pope as suzerains (976). Ends for the first span with Pandulf IV of Capua\'s conquest (1032). Nominal start: 839 (Constantine, '
                                 'the first known hypatus). Under D2 b the polity would end in 1032.' + ADD_TIER + '867 (the charters of the Codex Caietanus).'),
            'note_zh': TAG[1] + ('S250 C054；D2 a。多奇比利斯一世自拜占庭代理人、那不勒斯藩属之执政官君士坦丁与马里努斯一世手中夺权（867年；斯金纳：该家族“于867年在加埃塔掌权”），'
                                 '使加埃塔事实独立（大英百科：“加埃塔之执政官自860年代起自治”）：与阿格拉布王朝议和，与卡普阿及教宗交战，并与加里利亚诺之萨拉森人结盟。多奇比利斯二世称公爵'
                                 '（933年）；至10世纪中叶名义上奉拜占庭，后奉西方皇帝与教宗为宗主（976年）。第一时段于卡普阿之潘杜尔夫四世征服（1032年）而止。名义起始：839年（君士坦丁，'
                                 '首位可考之执政官）。依D2 b则终于1032年。' + ADD_TIER_ZH + '867年（《加埃塔法典》之特许状）。')},
           {'start': 1045, 'end': 1064, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'probable', 'source': W + ';' + BR_NORM,
            'note_en': ('After a gap (1032–1045: Pandulf IV of Capua, then Guaimar IV of Salerno and his Norman dukes Ranulf and Asclettin), the Gaetans elected '
                        'their own duke, Atenulf, Count of Aquino (1045). Gaeta stayed practically independent, though Richard I of Capua and Jordan subjugated '
                        'it in 1058 and 1062. Ends when the Normans expelled Atenulf II and set William of Montreuil over Gaeta (1064).'),
            'note_zh': ('经中断（1032—1045年：卡普阿之潘杜尔夫四世，继为萨莱诺之瓜伊马尔四世及其诺曼公爵赖努尔夫与阿斯克莱廷）后，加埃塔人自选阿奎诺伯爵阿泰努尔夫为公爵（1045年）。'
                        '加埃塔实际独立，虽1058年与1062年为卡普阿之理查一世与若尔当所制。1064年诺曼人逐阿泰努尔夫二世、立蒙特勒伊之威廉而止。')},
           {'start': 1091, 'end': 1140, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'disputed', 'source': W + ';' + BR_GAETA,
            'note_en': ('After a gap (1064–1091: dukes appointed by the Norman princes of Capua; the duchy, its charters and its nobility kept their own government, '
                        'so the 27 years are a dependency gap, §3.3a), the citizens drove out Reginald Ridello on Jordan I\'s death and acclaimed Landulf (1091); '
                        'after William Blosseville (1103) the dukes from Richard of Aquila (1105) were de facto independent of Capua, with consuls from 1123. '
                        'Richard III submitted to Roger II (1135, Ph2 d); ends at his death (1140), when Gaeta passed to the king (Britannica: "it capitulated in '
                        '1140 to the Normans").'),
            'note_zh': ('经中断（1064—1091年：卡普阿诺曼亲王所任命之公爵；公国及其特许状与贵族保有自身治理，故此27年为附庸中断，§3.3a）后，若尔当一世卒，市民逐雷金纳德·里德洛并拥立'
                        '兰道尔夫（1091年）；威廉·布洛斯维尔（1103年）之后，自阿奎拉的理查（1105年）起诸公爵事实上脱离卡普阿独立，1123年起设执政官。理查三世降于罗杰二世（1135年，'
                        'Ph2 d）；1140年其卒，加埃塔归国王而止（大英百科：“1140年降于诺曼人”）。')}],
          [P(867, 933, 'Docibilis I and John I', '多奇比利斯一世与约翰一世',
             'From Docibilis I\'s seizure of power (867): the hypati\'s alliances with the Aghlabids and the Saracens of the Garigliano, the palace at Gaeta, John I\'s patriciate and the battle of the Garigliano (915), until Docibilis II took the ducal title (933).',
             '自多奇比利斯一世夺权（867年）起：执政官与阿格拉布王朝及加里利亚诺之萨拉森人结盟，营建加埃塔宫殿，约翰一世受贵族衔，加里利亚诺之战（915年），至多奇比利斯二世称公爵（933年）止。'),
           P(933, 1032, 'Docibilan dukes', '多奇比利斯家族诸公爵',
             'From Docibilis II\'s ducal title (933): Fondi given to a younger son, Pandulf Ironhead\'s overlordship (962), the Western emperor and the pope as suzerains (976), the succession crisis of 1012 and the regency of Emilia, until Pandulf IV took Gaeta (1032).',
             '自多奇比利斯二世称公爵（933年）起：以丰迪予幼子，铁头潘杜尔夫之宗主权（962年），西方皇帝与教宗为宗主（976年），1012年继承危机与艾米莉亚摄政，至潘杜尔夫四世取加埃塔（1032年）止。'),
           P(1045, 1064, 'Atenulf I and Atenulf II', '阿泰努尔夫一世与阿泰努尔夫二世',
             'From the election of Atenulf of Aquino (1045): the Capuan subjugations of 1058 and 1062 and Maria\'s regency, until the Normans expelled Atenulf II (1064).',
             '自阿奎诺之阿泰努尔夫被选立（1045年）起：1058年与1062年卡普阿之压制，玛丽亚摄政，至诺曼人逐阿泰努尔夫二世（1064年）止。'),
           P(1091, 1135, 'Elected and Norman dukes', '民选与诺曼诸公爵',
             'From the Gaetan revolt of 1091: Landulf, William Blosseville and the dukes from Richard of Aquila, the boni homines (1094) and the consuls (1123), the trade and piracy against Genoa, until the submission to Roger II (1135).',
             '自1091年加埃塔起事起：兰道尔夫、威廉·布洛斯维尔与自阿奎拉的理查以下诸公爵，善人会（1094年）与执政官（1123年），贸易与对热那亚之海盗活动，至降于罗杰二世（1135年）止。'),
           P(1135, 1140, 'Under Roger II', '罗杰二世宗主下',
             'From Richard III\'s submission to Roger II (1135): the last consular records, until Richard\'s death (1140).',
             '自理查三世降于罗杰二世（1135年）起：最后之执政官记录，至理查卒（1140年）止。', short=VASSAL)],
          W + ';' + BR_GAETA, 'Duchy of Gaeta, 867–1140 with gaps 1032–1045 and 1064–1091 (S250 C054, D2 a)')
assert GAE == 'P02134', GAE
ESI = add({'name_en': 'Emirate of Sicily', 'name_zh': '西西里埃米尔国', 'present_day_codes': 'ITA;MLT', 'founder_en': 'al-Hasan al-Kalbi', 'founder_zh': '哈桑·卡勒比',
           'enwiki': 'Muslim Sicily', 'wikidata': 'Q1250763'},
          [{'start': 948, 'end': 1037, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'probable', 'source': W,
            'note_en': TAG[0] + ('S250 C053; D3 a. After the Aghlabid conquest (827–902) Sicily was ruled by governors the Aghlabids and the Fatimids appointed '
                                 '(V1; A); the island resisted the Fatimids (Ibn Qurhub 913–916, recorded i3; the revolt of 937–941). The caliph al-Mansur sent the '
                                 'Kalbid al-Hasan ibn Ali (948), who left his son Ahmad as governor (953): the governorship passed within the house by its own process with '
                                 'the caliph\'s confirmation (the S184 R6 a reading); after the move to Egypt (972–973) the caliphs implicitly recognised the Kalbids as '
                                 'hereditary amirs. The Kalbids conquered Taormina (962) and Rometta (965) and defeated Otto II at Stilo (982). Ends for the first span when '
                                 'the Zirid prince Abdallah ibn al-Mu\'izz, called in by al-Akhal, took over and al-Akhal was killed (1037). Nominal start: 831 (Palermo, '
                                 'the Aghlabid capital). Under D3 b the polity would start in 970.' + ADD_TIER + '948 (the Fatimid court records in al-Qadi al-Nu\'man; '
                                 'the Arabic Cambridge Chronicle; Byzantine accounts of the war).'),
            'note_zh': TAG[1] + ('S250 C053；D3 a。阿格拉布王朝征服（827—902年）后，西西里由阿格拉布与法蒂玛王朝所任总督统治（V1；A）；岛民抗拒法蒂玛王朝（伊本·库尔胡卜913—916年，'
                                 '记为i3；937—941年叛乱）。哈里发曼苏尔遣卡勒卜家族之哈桑·本·阿里（948年），其留子艾哈迈德为总督（953年）：总督职于家族内依自身程序相传，由哈里发确认'
                                 '（S184 R6 a之解读）；迁都埃及（972—973年）后诸哈里发默认卡勒卜家族为世袭埃米尔。卡勒卜家族攻取陶尔米纳（962年）与罗梅塔（965年），于斯蒂洛击败奥托二世（982年）。'
                                 '第一时段于阿哈勒招来之齐里王子阿卜杜拉·本·穆伊兹夺权、阿哈勒被杀（1037年）而止。名义起始：831年（巴勒莫，阿格拉布都城）。依D3 b则始于970年。'
                                 + ADD_TIER_ZH + '948年（努尔曼法官所录法蒂玛宫廷记载；阿拉伯文《剑桥编年史》；拜占庭战争记载）。')},
           {'start': 1040, 'end': 1053, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'probable', 'source': W,
            'note_en': ('After a gap (1037–1040: the Zirid prince Abdallah ruled Palermo, I5 V1), the Sicilians turned against the Zirids after George Maniakes '
                        'defeated them at Troina (1040), and al-Akhal\'s brother Hasan al-Samsam ruled from Palermo. The island broke into qaid lordships '
                        '(1044: Trapani–Mazara, Agrigento–Castrogiovanni, Catania, Syracuse; recorded `defer`, D4 a). Ends when Palermo expelled al-Samsam and '
                        'governed itself by a council of sheikhs (1053), the end of the Kalbids.'),
            'note_zh': ('经中断（1037—1040年：齐里王子阿卜杜拉据巴勒莫，I5 V1）后，乔治·马尼亚克斯于特罗伊纳击败齐里军（1040年），西西里人转而反对齐里王朝，阿哈勒之弟哈桑·萨姆萨姆'
                        '据巴勒莫统治。全岛分裂为诸卡伊德领地（1044年：特拉帕尼—马扎拉、阿格里真托—卡斯特罗焦瓦尼、卡塔尼亚、叙拉古；记为`defer`，D4 a）。1053年巴勒莫逐萨姆萨姆、'
                        '由谢赫会议自治而止，卡勒卜家族至此终结。')}],
          [P(948, 970, 'Al-Hasan and Ahmad', '哈桑与艾哈迈德',
             'From al-Hasan al-Kalbi\'s arrival (948): the Palermo revolt crushed, the campaigns in Calabria (950–958), Ahmad\'s conquest of Taormina (962), the battles of Rometta and the Straits (964–965) and the incastellamento (967), until Ahmad\'s recall and Abu\'l-Qasim\'s appointment (970).',
             '自哈桑·卡勒比抵达（948年）起：镇压巴勒莫叛乱，征讨卡拉布里亚（950—958年），艾哈迈德攻取陶尔米纳（962年），罗梅塔与海峡之战（964—965年），筑城集居（967年），至艾哈迈德被召回、阿布·卡西姆受任（970年）止。'),
           P(970, 998, 'Abu\'l-Qasim to Yusuf', '阿布·卡西姆至优素福',
             'From Abu\'l-Qasim\'s appointment (970): hereditary rule recognised after the Fatimid move to Egypt, the victory over Otto II at Stilo (982), Ja\'far I, Abdallah and Yusuf, until Yusuf\'s paralysis (998).',
             '自阿布·卡西姆受任（970年）起：法蒂玛王朝迁埃及后世袭获承认，于斯蒂洛击败奥托二世（982年），贾法尔一世、阿卜杜拉与优素福，至优素福瘫痪（998年）止。'),
           P(998, 1037, 'Ja\'far II and al-Akhal', '贾法尔二世与阿哈勒',
             'From Ja\'far II\'s accession (998): the palace revolts, al-Akhal\'s rule and the family factions allied with Byzantium and the Zirids, until the Zirid takeover (1037).',
             '自贾法尔二世即位（998年）起：宫廷叛乱，阿哈勒之统治，家族诸派分别结援拜占庭与齐里王朝，至齐里王朝夺权（1037年）止。'),
           P(1040, 1053, 'Hasan al-Samsam', '哈桑·萨姆萨姆',
             'From the battle of Troina and al-Samsam\'s rule (1040): Maniakes\' recall, the island\'s division among the qaids (1044), until Palermo expelled al-Samsam (1053).',
             '自特罗伊纳之战与萨姆萨姆之统治（1040年）起：马尼亚克斯被召回，全岛为诸卡伊德所分（1044年），至巴勒莫逐萨姆萨姆（1053年）止。')],
          W, 'Emirate of Sicily under the Kalbids, 948–1053 with a gap 1037–1040 (S250 C053, D3 a)')
assert ESI == 'P02135', ESI
APU = add({'name_en': 'Apulia and Calabria', 'name_zh': '阿普利亚与卡拉布里亚', 'qualifier_en': 'Norman county and duchy', 'qualifier_zh': '诺曼伯国与公国',
           'present_day_codes': 'ITA', 'founder_en': 'William Iron Arm', 'founder_zh': '铁臂威廉', 'enwiki': 'County of Apulia and Calabria', 'wikidata': 'Q3715874'},
          [{'start': 1042, 'end': 1127, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'certain', 'source': W + ';' + BR_NORM,
            'note_en': TAG[0] + ('S250 C067. The Normans of Melfi chose William of Hauteville ("Iron Arm") as their leader and count (September 1042); at the assembly '
                                 'of Melfi (1042–1043) the barons did homage to Guaimar IV of Salerno, acclaimed Duke of Apulia and Calabria: a vassal phase (Ph2 d). '
                                 'Henry III made Drogo a direct vassal of the empire (1047, nominal, I1). Robert Guiscard was invested by Nicholas II at Melfi as duke '
                                 'of Apulia, Calabria and Sicily (1059; papal investiture is no V1 failure), took Bari (1071), Amalfi (1073) and Salerno (1076–1077), and '
                                 'invested his brother Roger with Sicily (1072). Ends at William II\'s death (1127), when Roger II of Sicily took the duchy. Label without '
                                 '"County" or "Duchy": the title changed by the same regime (v1.19).' + ADD_TIER + '1042 (Amatus of Montecassino, c. 1080; William of '
                                 'Apulia, 1090s).'),
            'note_zh': TAG[1] + ('S250 C067。梅尔菲之诺曼人推选欧特维尔之威廉（“铁臂”）为首领与伯爵（1042年9月）；梅尔菲会议（1042—1043年）上诸男爵向被拥为阿普利亚与卡拉布里亚公爵之'
                                 '萨莱诺之瓜伊马尔四世称臣：藩属阶段（Ph2 d）。亨利三世立德罗戈为帝国直属封臣（1047年，名义，I1）。罗贝尔·吉斯卡尔于梅尔菲受尼古拉二世授封为阿普利亚、卡拉布里亚'
                                 '与西西里公爵（1059年；教宗授封不构成V1不符），取巴里（1071年）、阿马尔菲（1073年）与萨莱诺（1076—1077年），并以西西里封其弟罗杰（1072年）。1127年威廉二世卒、'
                                 '西西里之罗杰二世取公国而止。名称不冠“伯国”或“公国”：同一政权之称号变更（v1.19）。' + ADD_TIER_ZH + '1042年（蒙特卡西诺之阿马图斯，约1080年；阿普利亚之威廉，1090年代）。')}],
          [P(1042, 1047, 'Counts under Guaimar IV', '瓜伊马尔四世宗主下之伯爵',
             'From William Iron Arm\'s election at Melfi (1042): the partition of the conquests among the barons and Guaimar IV\'s overlordship, until Henry III\'s diet at Capua (1047).',
             '自铁臂威廉于梅尔菲被推选（1042年）起：诸男爵分配所征之地，瓜伊马尔四世之宗主权，至亨利三世于卡普阿之会议（1047年）止。', short=VASSAL),
           P(1047, 1059, 'Drogo, Humphrey and Robert as counts', '德罗戈、汉弗莱与罗贝尔为伯爵',
             'From Henry III\'s investiture of Drogo (1047): the conquests in Apulia and Calabria, the victory over Leo IX at Civitate (1053), Humphrey and Robert Guiscard, until the treaty of Melfi (1059).',
             '自亨利三世授封德罗戈（1047年）起：征服阿普利亚与卡拉布里亚，于奇维塔特击败利奥九世（1053年），汉弗莱与罗贝尔·吉斯卡尔，至梅尔菲条约（1059年）止。'),
           P(1059, 1085, 'Robert Guiscard as duke', '罗贝尔·吉斯卡尔为公爵',
             'From the treaty of Melfi (1059): the conquest of Calabria and Bari (1071), Sicily granted to Roger (1072), Amalfi and Salerno taken, the war against Byzantium (1081–1085) and the rescue of Gregory VII (1084), until Robert\'s death (1085).',
             '自梅尔菲条约（1059年）起：征服卡拉布里亚与巴里（1071年），以西西里封罗杰（1072年），取阿马尔菲与萨莱诺，对拜占庭之战（1081—1085年），救援格列高利七世（1084年），至罗贝尔卒（1085年）止。'),
           P(1085, 1127, 'Roger Borsa and William II', '鲁杰罗·博尔萨与威廉二世',
             'From Roger Borsa\'s succession (1085): Bohemond\'s revolt, the Calabrian castles ceded to Roger I, the disintegration of ducal power, William II\'s war with Roger II (1121), until William\'s death (1127).',
             '自鲁杰罗·博尔萨继位（1085年）起：博希蒙德之叛，以卡拉布里亚诸堡让与罗杰一世，公爵权力瓦解，威廉二世与罗杰二世之战（1121年），至威廉卒（1127年）止。')],
          W + ';' + BR_NORM, 'Apulia and Calabria, 1042–1127 (S250 C067)')
assert APU == 'P02136', APU

# ------------------------------------------------------------------ 2. rulers deleted outside the new spans (D1 a)
d.delete_ruler('R006410', reason='Lambert I of Spoleto: Louis II\'s appointee over Capua (866–871), an outsider installed by the overlord; the years are a dependency gap (D1 a, I5 V1)', source=W)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph2 b at the ruling houses as the enwiki lists group them, Ph3 where a period needs breaking)
PH = {}
PH[NAP] = d.rephase(NAP, [
    P(840, 878, 'Sergius I and his sons', '塞尔吉乌斯一世及其诸子',
      'From Sergius I\'s election (840): the battle of Ostia (849), the hereditary co-dukeship (850), the alliance with Louis II, Gregory III and Sergius II, until Athanasius deposed his brother (878).',
      '自塞尔吉乌斯一世被推选（840年）起：奥斯蒂亚之战（849年），世袭共治公爵（850年），与路易二世结盟，格列高利三世与塞尔吉乌斯二世，至阿塔纳西乌斯废其兄（878年）止。'),
    P(878, 915, 'Athanasius and Gregory IV', '阿塔纳西乌斯与格列高利四世',
      'From Athanasius\' seizure of the duchy (878): the bishop-duke\'s Saracen alliance and excommunication, Gregory IV\'s war on the Saracens, until the battle of the Garigliano (915).',
      '自阿塔纳西乌斯夺取公国（878年）起：主教兼公爵与萨拉森人结盟并遭绝罚，格列高利四世讨伐萨拉森人，至加里利亚诺之战（915年）止。'),
    P(915, 1027, 'From the Garigliano to Pandulf IV', '自加里利亚诺之战至潘杜尔夫四世',
      'From the battle of the Garigliano (915): John II, Marinus I, John III and Marinus II between Capua, Byzantium and the Ottonians, Sergius III, John IV and Sergius IV, until Pandulf IV took the city (1027).',
      '自加里利亚诺之战（915年）起：约翰二世、马里努斯一世、约翰三世与马里努斯二世周旋于卡普阿、拜占庭与奥托王朝之间，塞尔吉乌斯三世、约翰四世与塞尔吉乌斯四世，至潘杜尔夫四世取城（1027年）止。'),
    P(1029, 1131, 'Sergius IV to John VI', '塞尔吉乌斯四世至约翰六世',
      'From Sergius IV\'s return (1029): Aversa granted to Rainulf (1030), John V\'s homage to Guaimar IV, Sergius V, Sergius VI and John VI as the Normans took the south, until Sergius VII\'s submission to Roger II (1131).',
      '自塞尔吉乌斯四世复位（1029年）起：以阿韦尔萨封予赖努尔夫（1030年），约翰五世向瓜伊马尔四世称臣，塞尔吉乌斯五世、塞尔吉乌斯六世与约翰六世于诺曼人取南意大利之际，至塞尔吉乌斯七世降于罗杰二世（1131年）止。'),
    P(1131, 1139, 'Under Roger II', '罗杰二世宗主下',
      'From Sergius VII\'s submission to Roger II (1131): the rising with Robert II of Capua and the siege of 1135–1136, Sergius\' death at Rignano (1137) and the nobles\' rule, until the submission after the Treaty of Mignano (1139).',
      '自塞尔吉乌斯七世降于罗杰二世（1131年）起：与卡普阿之罗贝尔二世共叛及1135—1136年之围，塞尔吉乌斯战死于里尼亚诺（1137年）与贵族主政，至米尼亚诺条约后降服（1139年）止。', short=VASSAL)],
    source=W + ';' + BR_NAPLES)
PH[SAL] = d.rephase(SAL, [
    P(849, 861, 'Siconulf\'s house and Adhemar', '西科努尔夫家族与阿德马尔',
      'From the Divisio (849): Siconulf, the minor Sico II, the regent Peter\'s usurpation (853) and his son Adhemar, until Adhemar was deposed (861).',
      '自分国协议（849年）起：西科努尔夫，幼主西科二世，摄政彼得篡位（853年）及其子阿德马尔，至阿德马尔被废（861年）止。'),
    P(861, 978, 'Dauferid princes', '道费里德家族诸亲王',
      'From Guaifer\'s accession (861): Louis II\'s campaigns, Guaimar I and Guaimar II, Gisulf I and the coup of Landulf of Conza (973), until Pandulf Ironhead\'s succession by adoption (978).',
      '自瓜伊费尔即位（861年）起：路易二世之征讨，瓜伊马尔一世与瓜伊马尔二世，吉苏尔夫一世与孔扎之兰道尔夫政变（973年），至铁头潘杜尔夫以养子身份继位（978年）止。'),
    P(978, 983, 'Pandulf Ironhead and Manso of Amalfi', '铁头潘杜尔夫与阿马尔菲之曼索',
      'From Pandulf Ironhead\'s succession (978): Pandulf II, then Manso of Amalfi and his son John, recognised by Otto II (981), until the citizens raised John II (983).',
      '自铁头潘杜尔夫继位（978年）起：潘杜尔夫二世，继为获奥托二世承认之阿马尔菲之曼索及其子约翰（981年），至市民拥立约翰二世（983年）止。',
      short=('a mandatory boundary (Ph2 b: the Capuan and Amalfitan princes)', '强制分界（Ph2 b：卡普阿与阿马尔菲之亲王）')),
    P(983, 1052, 'John II and the Guaimars', '约翰二世与诸瓜伊马尔',
      'From John II\'s elevation (983): Guaimar III and the first Norman mercenaries, Guaimar IV\'s rule of Capua, Amalfi, Gaeta and Sorrento and his title of Duke of Apulia and Calabria, until his murder (1052).',
      '自约翰二世被拥立（983年）起：瓜伊马尔三世与首批诺曼佣兵，瓜伊马尔四世兼领卡普阿、阿马尔菲、加埃塔与索伦托并称阿普利亚与卡拉布里亚公爵，至其遇刺（1052年）止。'),
    P(1052, 1077, 'Gisulf II', '吉苏尔夫二世',
      'From Gisulf II\'s rescue by the Normans (1052): Robert Guiscard\'s marriage to his sister (1058), the anti-Norman leagues, until Robert took Salerno (1077).',
      '自诺曼人救出吉苏尔夫二世（1052年）起：罗贝尔·吉斯卡尔娶其姊（1058年），反诺曼联盟，至罗贝尔取萨莱诺（1077年）止。')],
    source=W + ';' + BR_SOUTH)
PH[CAP] = d.rephase(CAP, [
    P(861, 866, 'Counts after Pando\'s secession', '潘多自立后之诸伯爵',
      'From Pando\'s secession from Salerno (861): Lando II deposed, Pandenulf and Bishop Landulf II, until Louis II deposed Landulf (866).',
      '自潘多脱离萨莱诺（861年）起：兰多二世被废，潘德努尔夫与主教兰道尔夫二世，至路易二世废兰道尔夫（866年）止。', short=SPAN_E),
    P(871, 900, 'Landulf II restored to Atenulf I', '兰道尔夫二世复位至阿泰努尔夫一世',
      'From Landulf II\'s reinstatement (871): the civil war of Pandenulf and Lando III with Salerno and Benevento behind them, Atenulf I\'s princely style (887), until his conquest of Benevento (900).',
      '自兰道尔夫二世复位（871年）起：潘德努尔夫与兰多三世之内战（萨莱诺与贝内文托各为后援），阿泰努尔夫一世称亲王（887年），至其征服贝内文托（900年）止。'),
    P(900, 981, 'Capua–Benevento', '卡普阿—贝内文托',
      'From the union with Benevento (900): co-rule of fathers and sons, the battle of the Garigliano (915), Landulf III and Landulf IV against Byzantium and Salerno, Pandulf Ironhead\'s rule of Spoleto (967) and Salerno (978), until his death (981).',
      '自与贝内文托联合（900年）起：父子共治，加里利亚诺之战（915年），兰道尔夫三世与兰道尔夫四世对抗拜占庭与萨莱诺，铁头潘杜尔夫兼领斯波莱托（967年）与萨莱诺（978年），至其卒（981年）止。'),
    P(981, 1038, 'Capua alone', '卡普阿独立',
      'From the partition at Pandulf Ironhead\'s death (981): Landulf VI killed at Stilo (982), the murders and depositions of the 990s, Pandulf IV deposed by Henry II (1022) and restored (1026), his capture of Naples and Gaeta, until Conrad II deposed him (1038).',
      '自铁头潘杜尔夫卒后分国（981年）起：兰道尔夫六世战死于斯蒂洛（982年），990年代之弑立，潘杜尔夫四世为亨利二世所废（1022年）后复位（1026年），取那不勒斯与加埃塔，至康拉德二世废之（1038年）止。'),
    P(1038, 1047, 'Guaimar IV of Salerno', '萨莱诺之瓜伊马尔四世',
      'From Conrad II\'s grant of Capua to Guaimar IV (1038): Capua in personal union with Salerno, until Henry III restored Pandulf IV (1047).',
      '自康拉德二世以卡普阿授瓜伊马尔四世（1038年）起：卡普阿与萨莱诺为君合国，至亨利三世使潘杜尔夫四世复位（1047年）止。',
      short=('a mandatory boundary (Ph2 b: the Salernitan prince)', '强制分界（Ph2 b：萨莱诺亲王）')),
    P(1047, 1058, 'Pandulf IV restored and his successors', '潘杜尔夫四世复位及其继承者',
      'From Pandulf IV\'s restoration (1047): Pandulf VI and Landulf VIII beside the Normans of Aversa, until Richard of Aversa took Capua (1058).',
      '自潘杜尔夫四世复位（1047年）起：潘杜尔夫六世与兰道尔夫八世与阿韦尔萨之诺曼人并立，至阿韦尔萨之理查取卡普阿（1058年）止。')],
    source=W + ';' + BR_SOUTH)
PH[BEN] = d.rephase(BEN, [
    P(981, 1050, 'Pandulf II and his line', '潘杜尔夫二世及其一系',
      'From Pandulf II\'s elevation (981): co-rule with Landulf V and Pandulf III, the first commune (1015), the submissions to Byzantium and Henry II (1022), until the citizens expelled the princes (1050).',
      '自潘杜尔夫二世被拥立（981年）起：与兰道尔夫五世及潘杜尔夫三世共治，首个公社（1015年），降于拜占庭与亨利二世（1022年），至市民逐亲王（1050年）止。'),
    P(1054, 1077, 'Princes under papal suzerainty', '教宗宗主下之亲王',
      'From the princes\' recall as papal vassals (1054): Pandulf III\'s abdication (1059), Landulf VI and Pandulf IV against the Normans, until Landulf VI\'s death (1077).',
      '自诸亲王以教宗藩属身份被召回（1054年）起：潘杜尔夫三世退位（1059年），兰道尔夫六世与潘杜尔夫四世抵御诺曼人，至兰道尔夫六世卒（1077年）止。')],
    source=W + ';' + BR_PAPAL)
PH[NCA] = d.rephase(NCA, [
    P(1058, 1091, 'Richard I and Jordan I', '理查一世与若尔当一世',
      'From Richard I\'s conquest of Capua (1058): the papal investiture at Melfi (1059), Gaeta subjugated, the papal lands carved by Jordan I, until Jordan\'s death and the Capuan revolt (1091).',
      '自理查一世征服卡普阿（1058年）起：梅尔菲之教宗授封（1059年），制服加埃塔，若尔当一世割取教宗领地，至若尔当卒与卡普阿起事（1091年）止。'),
    P(1091, 1129, 'Richard II to Robert II', '理查二世至罗贝尔二世',
      'From the Capuan revolt (1091): Lando IV in the city, its recovery with Hauteville help (1098), Robert I, Richard III, Jordan II and Robert II\'s papal investiture (1128), until Robert\'s homage to Roger II (1129).',
      '自卡普阿起事（1091年）起：兰多四世据城，借欧特维尔家族之助收复（1098年），罗贝尔一世、理查三世、若尔当二世与罗贝尔二世受教宗授封（1128年），至罗贝尔向罗杰二世称臣（1129年）止。'),
    P(1129, 1135, 'Robert II under Roger II', '罗杰二世宗主下之罗贝尔二世',
      'From Robert II\'s homage to Roger II (1129): his part at the coronation (1130) and his rising with Ranulf of Alife and Naples, until Roger took Capua (1135).',
      '自罗贝尔二世向罗杰二世称臣（1129年）起：参与加冕（1130年），与阿利费之赖努尔夫及那不勒斯共叛，至罗杰取卡普阿（1135年）止。', short=VASSAL),
    P(1137, 1139, 'Robert II restored', '罗贝尔二世复位',
      'From Robert II\'s return with Lothair III (1137): the war of Innocent II against Roger II, until the Treaty of Mignano (1139).',
      '自罗贝尔二世随洛泰尔三世返回（1137年）起：英诺森二世对罗杰二世之战，至米尼亚诺条约（1139年）止。', short=SPAN_C)],
    source=W + ';' + BR_NORM)
PH[SIC] = d.rephase(SIC, [
    P(1072, 1085, 'Roger I under Robert Guiscard', '罗贝尔·吉斯卡尔宗主下之罗杰一世',
      'From the surrender of Palermo (1072): the conquest of the west and of Taormina, Ibn Abbad\'s resistance from Syracuse, the castles shared with Guiscard, until Guiscard\'s death (1085).',
      '自巴勒莫投降（1072年）起：征服西部与陶尔米纳，伊本·阿巴德据叙拉古抵抗，与吉斯卡尔共有诸堡，至吉斯卡尔卒（1085年）止。'),
    P(1085, 1101, 'Roger I as Great Count', '大伯爵罗杰一世',
      'From Guiscard\'s death (1085): Syracuse (1086), Noto and Malta (1091), the Calabrian castles ceded by Roger Borsa, the apostolic legateship (1098), until Roger I\'s death (1101).',
      '自吉斯卡尔卒（1085年）起：叙拉古（1086年），诺托与马耳他（1091年），鲁杰罗·博尔萨让出卡拉布里亚诸堡，宗座特使权（1098年），至罗杰一世卒（1101年）止。'),
    P(1101, 1127, 'Adelaide\'s regency and Roger II', '阿德莱德摄政与罗杰二世',
      'From Roger I\'s death (1101): Adelaide del Vasto\'s regency for Simon and Roger II, Palermo the capital (1112), the Calabrian lands taken (1122), until Roger II inherited Apulia (1127).',
      '自罗杰一世卒（1101年）起：阿德莱德·德尔瓦斯托为西蒙与罗杰二世摄政，巴勒莫为都（1112年），取卡拉布里亚诸地（1122年），至罗杰二世继承阿普利亚（1127年）止。'),
    P(1127, 1130, 'Count of Sicily and Duke of Apulia', '西西里伯爵兼阿普利亚公爵',
      'From Roger II\'s succession in Apulia (1127): the papal league broken and his investiture as duke (1128), until his coronation as king (1130).',
      '自罗杰二世继承阿普利亚（1127年）起：瓦解教宗联盟并受封为公爵（1128年），至其加冕为王（1130年）止。',
      short=('the union with Apulia before the kingdom (Ph2)', '王国成立前与阿普利亚之联合（Ph2）'))],
    source=W + ';' + BR_NORM)
for pid_ in (CRE, AMA, BAR, GAE, ESI, APU):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 4. RULERS: every legacy row against the enwiki lists (a source on every row)
LIST = {NAP: 'Duke of Naples', SAL: 'List of princes of Salerno', CAP: 'List of princes of Capua', BEN: 'List of dukes and princes of Benevento',
        NCA: 'List of princes of Capua', SIC: 'County of Sicily" (list of counts', CRE: 'Emirate of Crete" (list of emirs', AMA: 'Duke of Amalfi',
        BAR: 'Emirate of Bari" (list of emirs', GAE: 'List of dukes of Gaeta', ESI: 'Kalbids" (rulers', APU: 'County of Apulia and Calabria" (list of counts and dukes'}
LIST_ZH = {NAP: '那不勒斯公爵', SAL: '萨莱诺亲王列表', CAP: '卡普阿亲王列表', BEN: '贝内文托公爵与亲王列表', NCA: '卡普阿亲王列表', SIC: '西西里伯国”（伯爵列表',
           CRE: '克里特埃米尔国”（埃米尔列表', AMA: '阿马尔菲公爵', BAR: '巴里埃米尔国”（埃米尔列表', GAE: '加埃塔公爵列表', ESI: '卡勒卜王朝”（统治者',
           APU: '阿普利亚与卡拉布里亚伯国”（伯爵与公爵列表'}
SRC = {NAP: W + ';' + BR_NAPLES, SAL: W + ';' + BR_SOUTH, CAP: W + ';' + BR_SOUTH, BEN: W + ';' + BR_PAPAL, NCA: W + ';' + BR_NORM, SIC: W + ';' + BR_NORM,
       CRE: W + ';' + RAND, AMA: W + ';' + SKIN, BAR: W + ';' + EBER, GAE: W + ';' + SKIN, ESI: W, APU: W + ';' + BR_NORM}
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
X = 'exact'
# (legacy ruler_id or None, polity, role, title, name_en, name_zh, start, end, start_precision, end_precision, certainty, comment_en, comment_zh)
ROWS = [
    # --- Naples
    ('R005100', NAP, MON, DUKE, 'Contardus', '孔塔尔杜斯', 840, 840, X, X, PR, 'a Frankish count who killed Duke Andrew II and was killed within days; the citizens then elected Sergius I', '杀安德烈二世公爵之法兰克伯爵，数日后被杀；市民遂推举塞尔吉乌斯一世'),
    ('R005101', NAP, MON, DUKE, 'Sergius I', '塞尔吉乌斯一世', 840, 864, X, X, C, '840–864/865; dux of Cumae elected by the citizens; his son co-duke from 850', '840—864/865年；市民推举之库迈公爵；850年起其子为共治公爵'),
    ('R005102', NAP, MON, DUKE, 'Gregory III', '格列高利三世', 864, 870, X, X, C, '864/865–870', '864/865—870年'),
    ('R005103', NAP, MON, DUKE, 'Sergius II', '塞尔吉乌斯二世', 870, 878, X, X, C, '870–877/878; deposed and blinded by his brother Athanasius', '870—877/878年；为其弟阿塔纳西乌斯所废并刺瞎'),
    ('R005104', NAP, MON, DUKE, 'Athanasius', '阿塔纳西乌斯', 878, 898, X, X, C, 'bishop of Naples and duke', '那不勒斯主教兼公爵'),
    ('R005105', NAP, MON, DUKE, 'Gregory IV', '格列高利四世', 898, 915, X, 'circa', C, 'fought at the Garigliano (915)', '参与加里利亚诺之战（915年）'),
    ('R005106', NAP, MON, DUKE, 'John II', '约翰二世', 915, 919, 'circa', X, C, 'fought at the Garigliano (915)', '参与加里利亚诺之战（915年）'),
    ('R005107', NAP, MON, DUKE, 'Marinus I', '马里努斯一世', 919, 928, X, X, C, '', ''),
    ('R005108', NAP, MON, DUKE, 'John III', '约翰三世', 928, 969, X, X, C, '928–968/969', '928—968/969年'),
    ('R005109', NAP, MON, DUKE, 'Marinus II', '马里努斯二世', 969, 992, X, X, PR, '968/969–992/997', '968/969—992/997年'),
    ('R005110', NAP, MON, DUKE, 'Sergius III', '塞尔吉乌斯三世', 992, 999, X, X, PR, '992–997/999 (the legacy row ended in 997)', '992—997/999年（旧数据止于997年）'),
    ('R005111', NAP, MON, DUKE, 'John IV', '约翰四世', 999, 1005, X, X, PR, '997/999–1005 (the legacy row began in 997)', '997/999—1005年（旧数据始于997年）'),
    ('R005112', NAP, MON, DUKE, 'Sergius IV', '塞尔吉乌斯四世', 1005, 1027, X, X, C, 'expelled by Pandulf IV of Capua (1027)', '为卡普阿之潘杜尔夫四世所逐（1027年）'),
    ('R023871', NAP, MON, DUKE, 'Sergius IV', '塞尔吉乌斯四世', 1029, 1038, X, X, C, 'restored with Norman help; granted Aversa to Rainulf (1030); retired to a monastery', '借诺曼人之助复位；以阿韦尔萨封予赖努尔夫（1030年）；退隐修道院'),
    ('R005113', NAP, MON, DUKE, 'John V', '约翰五世', 1033, 1050, X, X, C, 'co-duke with his father from 1033; did homage to Guaimar IV of Salerno', '1033年起与其父共治；向萨莱诺之瓜伊马尔四世称臣'),
    ('R005114', NAP, MON, DUKE, 'Sergius V', '塞尔吉乌斯五世', 1038, 1076, X, X, C, 'co-duke with his father John V to 1050', '至1050年与其父约翰五世共治'),
    ('R005115', NAP, MON, DUKE, 'Sergius VI', '塞尔吉乌斯六世', 1077, 1107, X, X, C, '1076/1077–1107', '1076/1077—1107年'),
    ('R005116', NAP, MON, DUKE, 'John VI', '约翰六世', 1090, 1122, X, X, C, 'co-duke with his father from 1090', '1090年起与其父共治'),
    ('R005117', NAP, MON, DUKE, 'Sergius VII', '塞尔吉乌斯七世', 1122, 1137, X, X, C, 'submitted to Roger II (1131); fell at Rignano fighting for him (30 October 1137); the duchy vacant to 1139', '降于罗杰二世（1131年）；1137年10月30日于里尼亚诺为其作战而死；公位至1139年空缺'),
    # --- Salerno
    ('R006324', SAL, MON, PRINCE, 'Siconulf', '西科努尔夫', 849, 851, X, X, C, 'prince at Salerno from 839/840; of Salerno alone from the Divisio (849)', '839/840年起于萨莱诺称亲王；自分国协议（849年）起仅领萨莱诺'),
    ('R006325', SAL, MON, PRINCE, 'Sico II', '西科二世', 851, 853, X, X, C, 'a minor; deposed by his regent Peter', '幼主；为其摄政彼得所废'),
    ('R006326', SAL, MON, PRINCE, 'Peter', '彼得', 853, 853, X, X, C, 'the regent, who usurped the principality', '摄政，篡夺亲王国'),
    ('R006327', SAL, MON, PRINCE, 'Adhemar', '阿德马尔', 853, 861, X, X, C, 'son of Peter; deposed and blinded', '彼得之子；被废并刺瞎'),
    ('R006328', SAL, MON, PRINCE, 'Guaifer', '瓜伊费尔', 861, 880, X, X, C, 'founder of the Dauferid line of princes', '道费里德一系亲王之祖'),
    ('R006329', SAL, MON, PRINCE, 'Guaimar I', '瓜伊马尔一世', 880, 900, X, X, C, '', ''),
    ('R006330', SAL, MON, PRINCE, 'Guaimar II', '瓜伊马尔二世', 900, 946, X, X, C, '', ''),
    ('R006331', SAL, MON, PRINCE, 'Gisulf I', '吉苏尔夫一世', 946, 978, X, X, C, 'restored by Pandulf Ironhead after the coup of 973; adopted him as heir', '973年政变后由铁头潘杜尔夫助其复位；收其为嗣'),
    ('R006332', SAL, RIV, PRINCE, 'Landulf of Conza', '孔扎的兰道尔夫', 973, 973, X, X, PR, 'seized Salerno with Amalfitan help (973) and was driven out within months; not in the enwiki list', '借阿马尔菲之助夺萨莱诺（973年），数月后被逐；英文维基列表未列'),
    ('R006333', SAL, MON, PRINCE, 'Pandulf I Ironhead', '铁头潘杜尔夫一世', 978, 981, X, X, C, 'Gisulf I\'s adopted heir; also prince of Capua–Benevento (personal union)', '吉苏尔夫一世之养子继承人；兼领卡普阿—贝内文托（君合国）'),
    ('R006334', SAL, MON, PRINCE, 'Pandulf II', '潘杜尔夫二世', 981, 981, X, X, C, 'named Gisulf I\'s heir in 973; deposed by Manso', '973年被立为吉苏尔夫一世之嗣；为曼索所废'),
    ('R006335', SAL, MON, PRINCE, 'Manso', '曼索', 981, 983, X, X, C, 'duke of Amalfi, recognised by Otto II (personal union)', '阿马尔菲公爵，获奥托二世承认（君合国）'),
    ('R006336', SAL, MON, PRINCE, 'John I', '约翰一世', 981, 983, X, X, C, 'son of Manso, co-prince; later duke of Amalfi (1004–1007)', '曼索之子，共治亲王；后为阿马尔菲公爵（1004—1007年）'),
    ('R006337', SAL, MON, PRINCE, 'John II', '约翰二世', 983, 999, X, X, PR, '983–994/999, raised by the citizens; co-ruled with Guaimar III from 994 (the legacy row ended in 994)', '983—994/999年，市民所立；994年起与瓜伊马尔三世共治（旧数据止于994年）'),
    ('R006338', SAL, MON, PRINCE, 'Guaimar III', '瓜伊马尔三世', 994, 1027, X, X, C, 'co-prince from 994, sole prince from 999 (Guaimar IV in Schipa\'s numbering)', '994年起共治，999年起独治（席帕编号为瓜伊马尔四世）'),
    ('R006339', SAL, MON, PRINCE, 'Guaimar IV', '瓜伊马尔四世', 1027, 1052, X, X, C, 'also prince of Capua (1038–1047), duke of Amalfi and Gaeta and Duke of Apulia and Calabria (1042–1047); murdered (1052)', '兼卡普阿亲王（1038—1047年）、阿马尔菲与加埃塔公爵及阿普利亚与卡拉布里亚公爵（1042—1047年）；遇刺（1052年）'),
    ('R006340', SAL, RIV, PRINCE, 'Pandulf III', '潘杜尔夫三世', 1052, 1052, X, X, PR, 'one of Guaimar IV\'s murderers, proclaimed prince for days before the Normans retook Salerno; not in the enwiki list', '刺杀瓜伊马尔四世者之一，诺曼人收复萨莱诺前称亲王数日；英文维基列表未列'),
    ('R006341', SAL, MON, PRINCE, 'Gisulf II', '吉苏尔夫二世', 1052, 1077, X, X, C, 'the last Lombard prince; Salerno taken by Robert Guiscard (1076–1077)', '末代伦巴第亲王；萨莱诺为罗贝尔·吉斯卡尔所取（1076—1077年）'),
    # --- Lombard Capua (D1 a: Lambert deleted)
    ('R006406', CAP, MON, COUNT, 'Lando II', '兰多二世', 861, 861, X, X, C, 'deposed by his uncle Pando', '为其叔潘多所废'),
    ('R006407', CAP, MON, COUNT, 'Pando', '潘多', 861, 862, X, X, C, 'declared Capua independent of Salerno (861)', '宣布卡普阿脱离萨莱诺独立（861年）'),
    ('R006408', CAP, MON, COUNT, 'Pandenulf', '潘德努尔夫', 862, 863, X, X, C, 'son of Pando; deposed by Bishop Landulf', '潘多之子；为主教兰道尔夫所废'),
    ('R006409', CAP, MON, COUNT, 'Landulf II', '兰道尔夫二世', 863, 866, X, X, C, 'bishop of Capua and count; deposed by Louis II (866, D1 a)', '卡普阿主教兼伯爵；为路易二世所废（866年，D1 a）'),
    ('R006411', CAP, MON, COUNT, 'Landulf II', '兰道尔夫二世', 871, 879, X, X, C, 'reinstated after Lambert\'s revolt against Louis II (871)', '朗贝尔叛路易二世后复位（871年）'),
    ('R006412', CAP, MON, COUNT, 'Pandenulf', '潘德努尔夫', 879, 882, X, X, C, 'reinstated with Pope John VIII\'s backing', '借教宗约翰八世之支持复位'),
    ('R006413', CAP, MON, COUNT, 'Lando III', '兰多三世', 882, 885, X, X, C, 'cousin of Pandenulf, usurper', '潘德努尔夫之堂兄弟，篡位者'),
    ('R006414', CAP, MON, COUNT, 'Landenulf I', '兰德努尔夫一世', 885, 887, X, X, C, 'brother of Lando III', '兰多三世之弟'),
    ('R006415', CAP, MON, PRINCE, 'Atenulf I', '阿泰努尔夫一世', 887, 910, X, X, C, 'took the princely style; conquered Benevento (899–900)', '称亲王；征服贝内文托（899—900年）'),
    ('R006416', CAP, MON, PRINCE, 'Landulf III', '兰道尔夫三世', 901, 943, X, X, C, 'co-prince from 901, sole from 910 (Landulf I of Benevento)', '901年起共治，910年起独治（即贝内文托之兰道尔夫一世）'),
    ('R006417', CAP, MON, PRINCE, 'Atenulf II', '阿泰努尔夫二世', 911, 940, X, X, C, 'co-prince', '共治亲王'),
    ('R006418', CAP, MON, PRINCE, 'Atenulf III', '阿泰努尔夫三世', 933, 943, X, X, C, 'co-prince (Carinola)', '共治亲王（卡里诺拉）'),
    ('R006419', CAP, MON, PRINCE, 'Landulf IV', '兰道尔夫四世', 940, 961, X, X, C, 'the Red; co-prince from 940 (perhaps 939)', '红发者；940年（或939年）起共治'),
    ('R006420', CAP, MON, PRINCE, 'Pandulf I Ironhead', '铁头潘杜尔夫一世', 943, 981, X, X, C, 'co-prince from 943, senior from 961; also duke of Spoleto (967) and prince of Salerno (978)', '943年起共治，961年起为长；兼斯波莱托公爵（967年）与萨莱诺亲王（978年）'),
    ('R006421', CAP, MON, PRINCE, 'Landulf V', '兰道尔夫五世', 959, 968, X, X, C, 'co-prince (perhaps to 969)', '共治亲王（或至969年）'),
    ('R006422', CAP, MON, PRINCE, 'Landulf VI', '兰道尔夫六世', 968, 982, X, X, C, 'co-prince from 968, sole from 981; killed at Stilo (982)', '968年起共治，981年起独治；战死于斯蒂洛（982年）'),
    ('R006423', CAP, MON, PRINCE, 'Landenulf II', '兰德努尔夫二世', 982, 993, X, X, C, 'murdered (993)', '遇刺（993年）'),
    ('R006424', CAP, MON, PRINCE, 'Laidulf', '莱杜尔夫', 993, 999, X, X, C, 'deposed by Otto III', '为奥托三世所废'),
    ('R006425', CAP, MON, PRINCE, 'Adhemar', '阿德马尔', 999, 999, X, X, C, 'set up by Otto III and expelled by the citizens within the year', '奥托三世所立，当年为市民所逐'),
    ('R006426', CAP, MON, PRINCE, 'Landulf VII', '兰道尔夫七世', 999, 1007, X, X, C, 'restored the old dynasty', '恢复旧王朝'),
    ('R006427', CAP, MON, PRINCE, 'Pandulf II', '潘杜尔夫二世', 1007, 1022, X, X, C, 'son of Landulf VII, under the regency of Pandulf II of Benevento', '兰道尔夫七世之子，由贝内文托之潘杜尔夫二世摄政'),
    ('R006428', CAP, MON, PRINCE, 'Pandulf III', '潘杜尔夫三世', 1009, 1014, X, X, C, 'co-prince', '共治亲王'),
    ('R006429', CAP, MON, PRINCE, 'Pandulf IV', '潘杜尔夫四世', 1016, 1022, X, X, C, 'co-prince from 1016; deposed by Henry II (1022)', '1016年起共治；为亨利二世所废（1022年）'),
    ('R006430', CAP, MON, PRINCE, 'Pandulf V', '潘杜尔夫五世', 1022, 1026, X, X, C, 'count of Teano, of the princely house; set up by Henry II (investiture, I5)', '特阿诺伯爵，亲王家族成员；亨利二世所立（授职，I5）'),
    ('R006431', CAP, MON, PRINCE, 'John', '约翰', 1023, 1026, X, X, C, 'son of Pandulf V, co-prince', '潘杜尔夫五世之子，共治亲王'),
    ('R006432', CAP, MON, PRINCE, 'Pandulf IV', '潘杜尔夫四世', 1026, 1038, X, X, C, 'restored with Guaimar III; took Naples (1027) and Gaeta (1032); deposed by Conrad II (1038)', '借瓜伊马尔三世之助复位；取那不勒斯（1027年）与加埃塔（1032年）；为康拉德二世所废（1038年）'),
    ('R006433', CAP, MON, PRINCE, 'Guaimar IV', '瓜伊马尔四世', 1038, 1047, X, X, C, 'prince of Salerno, granted Capua by Conrad II (personal union)', '萨莱诺亲王，受康拉德二世授卡普阿（君合国）'),
    ('R006434', CAP, MON, PRINCE, 'Pandulf IV', '潘杜尔夫四世', 1047, 1050, X, X, C, 'restored by Henry III', '亨利三世使之复位'),
    ('R006435', CAP, MON, PRINCE, 'Pandulf VI', '潘杜尔夫六世', 1050, 1057, X, X, C, '', ''),
    ('R006436', CAP, MON, PRINCE, 'Landulf VIII', '兰道尔夫八世', 1057, 1058, X, X, C, 'kept the city under Richard I until 1062', '于理查一世治下保有该城至1062年'),
    # --- Benevento
    ('R005910', BEN, MON, PRINCE, 'Pandulf II', '潘杜尔夫二世', 981, 1014, X, X, C, 'set up by the Beneventans after Pandulf Ironhead\'s death', '铁头潘杜尔夫死后贝内文托人所立'),
    ('R005911', BEN, MON, PRINCE, 'Landulf V', '兰道尔夫五世', 987, 1033, X, X, C, 'co-prince from 987, sole from 1014', '987年起共治，1014年起为长'),
    ('R005912', BEN, MON, PRINCE, 'Pandulf III', '潘杜尔夫三世', 1012, 1050, X, X, C, 'co-prince from 1012; expelled by the citizens (1050)', '1012年起共治；为市民所逐（1050年）'),
    ('R005913', BEN, MON, PRINCE, 'Landulf VI', '兰道尔夫六世', 1038, 1050, X, X, C, 'co-prince', '共治亲王'),
    ('R005915', BEN, MON, PRINCE, 'Pandulf III', '潘杜尔夫三世', 1054, 1059, X, X, C, 'recalled as a papal vassal; abdicated (1059)', '以教宗藩属身份被召回；退位（1059年）'),
    ('R005916', BEN, MON, PRINCE, 'Landulf VI', '兰道尔夫六世', 1054, 1077, X, X, C, 'the last prince; died 1077', '末代亲王；卒于1077年'),
    ('R005917', BEN, MON, PRINCE, 'Pandulf IV', '潘杜尔夫四世', 1056, 1074, X, X, C, 'co-prince; killed fighting the Normans (1074)', '共治亲王；与诺曼人作战而死（1074年）'),
    # --- Norman Capua
    ('R006437', NCA, MON, PRINCE, 'Richard I', '理查一世', 1058, 1078, X, X, C, 'count of Aversa; prince from the conquest (1058), invested at Melfi (1059)', '阿韦尔萨伯爵；自征服（1058年）起为亲王，于梅尔菲受封（1059年）'),
    ('R006438', NCA, MON, PRINCE, 'Jordan I', '若尔当一世', 1078, 1091, X, X, C, 'died November 1090; the list gives 1091', '卒于1090年11月；列表作1091年'),
    ('R006439', NCA, MON, PRINCE, 'Richard II', '理查二世', 1091, 1106, X, X, C, 'kept out of Capua by the citizens until 1098', '至1098年为市民拒于卡普阿之外'),
    ('R006440', NCA, RIV, PRINCE, 'Lando IV', '兰多四世', 1091, 1098, X, X, C, 'of the counts of Teano, raised by the citizens of Capua (December 1091) against Richard II, who retook the city (June 1098); the legacy row began in 1092', '特阿诺伯爵家族成员，卡普阿市民拥立以对抗理查二世（1091年12月），理查于1098年6月收复该城；旧数据始于1092年'),
    ('R006441', NCA, MON, PRINCE, 'Robert I', '罗贝尔一世', 1106, 1120, X, X, C, 'brother of Richard II', '理查二世之弟'),
    ('R006442', NCA, MON, PRINCE, 'Richard III', '理查三世', 1120, 1120, X, X, C, 'died days after his coronation', '加冕数日后卒'),
    ('R006443', NCA, MON, PRINCE, 'Jordan II', '若尔当二世', 1120, 1127, X, X, C, 'third son of Jordan I', '若尔当一世之第三子'),
    ('R006444', NCA, MON, PRINCE, 'Robert II', '罗贝尔二世', 1127, 1135, X, X, C, 'invested by Honorius II (1128); did homage to Roger II (1129); expelled (1135)', '受霍诺留二世授封（1128年）；向罗杰二世称臣（1129年）；被逐（1135年）'),
    ('R023870', NCA, MON, PRINCE, 'Robert II', '罗贝尔二世', 1137, 1139, X, X, C, 'restored by Lothair III; Capua lost by the Treaty of Mignano (1139)', '洛泰尔三世使之复位；米尼亚诺条约失卡普阿（1139年）'),
    # --- County of Sicily
    ('R008136', SIC, MON, GCOUNT, 'Roger I', '罗杰一世', 1072, 1101, X, X, C, 'invested by Robert Guiscard after Palermo (1072); styled Great Count from 1096 (the legacy row began in 1071)', '巴勒莫投降后受罗贝尔·吉斯卡尔授封（1072年）；1096年起称大伯爵（旧数据始于1071年）'),
    ('R008137', SIC, MON, COUNT, 'Simon', '西蒙', 1101, 1105, X, X, C, 'a minor under his mother Adelaide', '幼主，由其母阿德莱德摄政'),
    (None, SIC, RGT, REGT, 'Adelaide del Vasto', '阿德莱德·德尔瓦斯托', 1101, 1112, X, X, C, 'regent for Simon and Roger II; moved the court to Palermo', '为西蒙与罗杰二世摄政；迁宫廷至巴勒莫'),
    ('R008138', SIC, MON, COUNT, 'Roger II', '罗杰二世', 1105, 1130, X, X, C, 'of age 1112; duke of Apulia from 1127; crowned king 1130', '1112年亲政；1127年起为阿普利亚公爵；1130年加冕为王'),
    # --- Emirate of Crete
    (None, CRE, MON, EMIR, 'Abu Hafs Umar I', '阿布·哈夫斯·欧麦尔一世', 827, 855, 'circa', 'circa', PR, '827/828–c. 855 (c. 824 in the earlier chronology); the dates rest chiefly on coins', '827/828—约855年（早期年表作约824年）；年代主要依据钱币'),
    (None, CRE, MON, EMIR, 'Shu\'ayb I', '舒艾卜一世', 855, 880, 'circa', 'circa', PR, 'Saipes of the Greek sources; paid tribute to Byzantium after Kardia', '希腊文献之赛佩斯；卡尔迪亚之役后向拜占庭纳贡'),
    (None, CRE, MON, EMIR, 'Umar II', '欧麦尔二世', 880, 895, 'circa', 'circa', PR, 'Babdel of the Greek sources', '希腊文献之巴卜德尔'),
    (None, CRE, MON, EMIR, 'Muhammad ibn Shu\'ayb al-Zarkun', '穆罕默德·本·舒艾卜·扎尔昆', 895, 910, 'circa', 'circa', PR, 'Zerkounes of the Greek sources', '希腊文献之泽尔库内斯'),
    (None, CRE, MON, EMIR, 'Yusuf ibn Umar', '优素福·本·欧麦尔', 910, 915, 'circa', 'circa', PR, '', ''),
    (None, CRE, MON, EMIR, 'Ali ibn Yusuf', '阿里·本·优素福', 915, 925, 'circa', 'circa', PR, '', ''),
    (None, CRE, MON, EMIR, 'Ahmad ibn Umar', '艾哈迈德·本·欧麦尔', 925, 940, 'circa', X, PR, '', ''),
    (None, CRE, MON, EMIR, 'Shu\'ayb II', '舒艾卜二世', 940, 943, X, X, PR, 'Shu\'ayb ibn Ahmad', '舒艾卜·本·艾哈迈德'),
    (None, CRE, MON, EMIR, 'Ali ibn Ahmad', '阿里·本·艾哈迈德', 943, 949, X, X, PR, '', ''),
    (None, CRE, MON, EMIR, 'Abd al-Aziz ibn Shu\'ayb', '阿卜杜勒-阿齐兹·本·舒艾卜', 949, 961, X, X, C, 'Kouroupas of the Greek sources; taken captive to Constantinople (961)', '希腊文献之库鲁帕斯；被俘至君士坦丁堡（961年）'),
    # --- Amalfi (the prefects Marinus' first term and Sergius I, undated, not entered)
    (None, AMA, MON, PREF, 'Peter', '彼得', 839, 839, 'floruit', 'floruit', PR, 'the first prefect elected after the liberation (839)', '解放后首位民选长官（839年）'),
    (None, AMA, MON, PREF, 'Maurus', '毛鲁斯', 860, 866, X, X, PR, '', ''),
    (None, AMA, MON, PREF, 'Marinus', '马里努斯', 870, 876, X, 'circa', PR, 'second term (his first, before 860, is undated)', '第二任（860年前之第一任年代不详）'),
    (None, AMA, MON, PREF, 'Pulcharius', '普尔夏里乌斯', 872, 879, X, X, PR, 'co-ruler with Marinus', '与马里努斯共治'),
    (None, AMA, MON, PREF, 'Stephen', '斯蒂芬', 879, 898, X, X, PR, 'son-in-law of Marinus; captured by the Sorrentines (897); the list\'s Sergius II (883) not entered', '马里努斯之婿；为索伦托人所俘（897年）；列表之塞尔吉乌斯二世（883年）未录'),
    (None, AMA, MON, PREF, 'Manso', '曼索', 898, 914, X, X, PR, 'of an unrelated clan; associated his son Mastalus (900)', '出自无亲缘之氏族；900年以其子马斯塔卢斯共治'),
    (None, AMA, MON, JUDGE, 'Mastalus I', '马斯塔卢斯一世', 900, 953, X, X, C, 'co-ruler from 900, sole ruler as judge and patrician from 914', '900年起共治，914年起以法官与贵族官身份独治'),
    (None, AMA, MON, JUDGE, 'Leo', '利奥', 920, 931, X, X, PR, 'son of Mastalus I, co-ruler', '马斯塔卢斯一世之子，共治'),
    (None, AMA, MON, JUDGE, 'John', '约翰', 939, 947, X, X, PR, 'son of Mastalus I, co-ruler', '马斯塔卢斯一世之子，共治'),
    (None, AMA, MON, JUDGE, 'Mastalus II', '马斯塔卢斯二世', 953, 958, X, X, C, 'patrician, duke on coming of age (957); assassinated (958)', '贵族官，成年后称公爵（957年）；遇刺（958年）'),
    (None, AMA, MON, DUKE, 'Sergius I', '塞尔吉乌斯一世', 958, 966, X, X, C, 'elected duke after Mastalus II\'s murder; founder of the Musco Comite house', '马斯塔卢斯二世遇刺后被推为公爵；穆斯科·科米特家族之祖'),
    (None, AMA, MON, DUKE, 'Manso I', '曼索一世', 966, 1004, X, X, C, 'also prince of Salerno (981–983, personal union)', '兼萨莱诺亲王（981—983年，君合国）'),
    (None, AMA, RIV, DUKE, 'Adelfer', '阿德尔费尔', 984, 986, X, X, PR, 'usurped Amalfi while his brother Manso I was away; fled to Naples (986)', '趁其兄曼索一世外出篡夺阿马尔菲；986年逃往那不勒斯'),
    (None, AMA, MON, DUKE, 'John I', '约翰一世', 1004, 1007, X, X, C, '', ''),
    (None, AMA, MON, DUKE, 'Sergius II', '塞尔吉乌斯二世', 1007, 1028, X, X, C, '', ''),
    (None, AMA, MON, DUKE, 'Manso II', '曼索二世', 1028, 1029, X, X, C, 'a minor under his mother Maria', '幼主，由其母玛丽亚摄政'),
    (None, AMA, RGT, REGT, 'Maria of Capua', '卡普阿的玛丽亚', 1028, 1029, X, X, C, 'widow of Sergius II and sister of Pandulf IV; regent', '塞尔吉乌斯二世之遗孀，潘杜尔夫四世之妹；摄政'),
    (None, AMA, MON, DUKE, 'John II', '约翰二世', 1029, 1034, X, X, C, 'driven out by his mother and brother', '为其母与其弟所逐'),
    (None, AMA, RGT, REGT, 'Maria of Capua', '卡普阿的玛丽亚', 1034, 1039, X, X, C, 'again regent, with Pandulf IV\'s backing', '再度摄政，得潘杜尔夫四世之支持'),
    (None, AMA, MON, DUKE, 'Manso II', '曼索二世', 1034, 1038, X, X, C, 'second reign', '第二次在位'),
    (None, AMA, MON, DUKE, 'John II', '约翰二世', 1038, 1039, X, X, C, 'second reign; expelled when Guaimar IV took Amalfi', '第二次在位；瓜伊马尔四世取阿马尔菲时被逐'),
    (None, AMA, MON, DUKE, 'John II', '约翰二世', 1052, 1069, X, X, C, 'third reign, after the rising of 1052', '1052年起事后第三次在位'),
    (None, AMA, MON, DUKE, 'Sergius III', '塞尔吉乌斯三世', 1069, 1073, X, X, C, '', ''),
    (None, AMA, MON, DUKE, 'John III', '约翰三世', 1073, 1073, X, X, C, 'an infant, deposed and exiled; Amalfi then submitted to Robert Guiscard', '幼主，被废并流放；阿马尔菲随即降于罗贝尔·吉斯卡尔'),
    # --- Bari
    (None, BAR, MON, EMIR, 'Khalfun', '哈勒丰', 847, 852, 'circa', 'circa', PR, 'a Berber mawla of the Aghlabids; c. 847 after al-Baladhuri (the list 841)', '阿格拉布王朝之柏柏尔释奴；依巴拉兹里约847年（列表作841年）'),
    (None, BAR, MON, EMIR, 'Mufarrij ibn Sallam', '穆法里吉·本·萨拉姆', 852, 857, 'circa', 'circa', PR, 'sought the title of wali from the Abbasid caliph; murdered', '向阿拔斯哈里发请求总督之衔；遇刺'),
    (None, BAR, MON, EMIR, 'Sawdan', '萨乌丹', 857, 871, 'circa', X, C, 'invested by the caliph (864); captured by Louis II (871)', '受哈里发授职（864年）；为路易二世所俘（871年）'),
    # --- Gaeta (Constantine and Marinus I, Byzantine agents before 867, not entered)
    (None, GAE, MON, HYP, 'Docibilis I', '多奇比利斯一世', 867, 906, X, X, C, 'seized power from Constantine and Marinus I; last attested 906, dead by 914', '自君士坦丁与马里努斯一世手中夺权；最后见于906年，914年前已卒'),
    (None, GAE, MON, HYP, 'John I', '约翰一世', 867, 933, X, X, C, 'associate from 867 or 877; patrikios; sole ruler from 906; fought at the Garigliano (915)', '867年或877年起共治；受贵族衔；906年起独治；参与加里利亚诺之战（915年）'),
    (None, GAE, MON, DUKE, 'Docibilis II', '多奇比利斯二世', 914, 954, X, X, C, '914/915–954, co-hypatus from 906; first took the title of duke (933)', '914/915—954年，906年起为共治执政官；933年始称公爵'),
    (None, GAE, MON, DUKE, 'John II', '约翰二世', 954, 962, X, X, C, 'co-duke from 933/934; died 962/963', '933/934年起共治公爵；卒于962/963年'),
    (None, GAE, MON, DUKE, 'Gregory', '格列高利', 962, 978, X, X, C, '962/963–978', '962/963—978年'),
    (None, GAE, MON, DUKE, 'Marinus II', '马里努斯二世', 978, 984, X, X, C, 'earlier duke of Fondi', '曾为丰迪公爵'),
    (None, GAE, MON, DUKE, 'John III', '约翰三世', 984, 1008, X, X, C, 'co-duke from 979', '979年起共治公爵'),
    (None, GAE, MON, DUKE, 'John IV', '约翰四世', 1008, 1012, X, X, C, 'co-duke from 991', '991年起共治公爵'),
    (None, GAE, MON, DUKE, 'John V', '约翰五世', 1012, 1032, X, X, C, 'a minor at his accession; expelled by Pandulf IV of Capua (1032)', '即位时年幼；为卡普阿之潘杜尔夫四世所逐（1032年）'),
    (None, GAE, RGT, REGT, 'Emilia', '艾米莉亚', 1012, 1027, X, X, C, 'grandmother of John V; her regency disputed by his uncles', '约翰五世之祖母；其摄政遭约翰诸叔争夺'),
    (None, GAE, RGT, REGT, 'Leo I', '利奥一世', 1017, 1023, X, X, DI, 'uncle of John V, who seized the regency (the duchy\'s article: for a few months only)', '约翰五世之叔，夺取摄政（公国条目谓仅数月）'),
    (None, GAE, MON, DUKE, 'Atenulf I', '阿泰努尔夫一世', 1045, 1062, X, X, C, 'count of Aquino, elected by the Gaetans', '阿奎诺伯爵，加埃塔人所选'),
    (None, GAE, MON, DUKE, 'Atenulf II', '阿泰努尔夫二世', 1062, 1064, X, X, C, 'expelled by the Normans (1064)', '为诺曼人所逐（1064年）'),
    (None, GAE, RGT, REGT, 'Maria', '玛丽亚', 1062, 1064, X, X, C, 'daughter of Pandulf IV of Capua, regent for her son (to 1065 by the list)', '卡普阿之潘杜尔夫四世之女，为其子摄政（列表作至1065年）'),
    (None, GAE, MON, DUKE, 'Landulf', '兰道尔夫', 1091, 1103, X, X, C, 'acclaimed by the citizens after Jordan I\'s death; expelled by William Blosseville', '若尔当一世卒后市民所拥立；为威廉·布洛斯维尔所逐'),
    (None, GAE, MON, DUKE, 'William II', '威廉二世', 1103, 1105, X, X, PR, 'William Blosseville, a Norman who took the city', '即威廉·布洛斯维尔，攻取该城之诺曼人'),
    (None, GAE, MON, DUKE, 'Richard II', '理查二世', 1105, 1111, X, X, PR, 'Richard of Aquila, de facto independent of Capua', '即阿奎拉的理查，事实上脱离卡普阿独立'),
    (None, GAE, MON, DUKE, 'Andrew', '安德烈', 1111, 1112, X, X, PR, 'Andrew dell\'Aquila (to 1113 in the duchy\'s article)', '即阿奎拉的安德烈（公国条目作至1113年）'),
    (None, GAE, MON, DUKE, 'Jonathan', '乔纳森', 1112, 1121, X, X, PR, '', ''),
    (None, GAE, MON, DUKE, 'Richard III', '理查三世', 1121, 1140, X, X, PR, 'submitted to Roger II (1135); Gaeta passed to the king at his death (1140)', '降于罗杰二世（1135年）；其卒后加埃塔归国王（1140年）'),
    # --- Emirate of Sicily (the Zirid Abdallah, 1037–1040, falls in the gap)
    (None, ESI, MON, EMIR, 'al-Hasan ibn Ali al-Kalbi', '哈桑·本·阿里·卡勒比', 948, 953, X, X, C, 'sent by the caliph al-Mansur; returned to Ifriqiya leaving his son as governor', '哈里发曼苏尔所遣；返回伊夫里基叶，留其子为总督'),
    (None, ESI, MON, EMIR, 'Ahmad ibn al-Hasan', '艾哈迈德·本·哈桑', 954, 969, X, X, C, 'conquered Taormina (962); recalled for the conquest of Egypt', '攻取陶尔米纳（962年）；被召回参与征服埃及'),
    (None, ESI, MON, EMIR, 'Ya\'ish', '叶伊什', 969, 970, X, X, DI, 'a freedman appointed after Ahmad\'s recall, called a usurper by the list; removed (970)', '艾哈迈德被召回后受任之释奴，列表称为篡位者；970年被撤'),
    (None, ESI, MON, EMIR, 'Abu\'l-Qasim Ali', '阿布·卡西姆·阿里', 970, 982, X, X, C, 'son of al-Hasan; killed in the victory over Otto II at Stilo (982)', '哈桑之子；于斯蒂洛大败奥托二世之战中阵亡（982年）'),
    (None, ESI, MON, EMIR, 'Jabir', '贾比尔', 982, 983, X, X, C, '', ''),
    (None, ESI, MON, EMIR, 'Ja\'far I', '贾法尔一世', 983, 985, X, X, C, '', ''),
    (None, ESI, MON, EMIR, 'Abdallah', '阿卜杜拉', 985, 990, X, X, C, '', ''),
    (None, ESI, MON, EMIR, 'Yusuf', '优素福', 990, 998, X, X, C, 'paralysed (998); entrusted the island to his sons', '瘫痪（998年）；以岛务托付诸子'),
    (None, ESI, MON, EMIR, 'Ja\'far II', '贾法尔二世', 998, 1019, X, X, C, 'deposed in a revolt (1019)', '于叛乱中被废（1019年）'),
    (None, ESI, MON, EMIR, 'al-Akhal', '阿哈勒', 1019, 1037, X, X, C, 'Ahmad ibn Yusuf; killed in the war with the Zirid prince Abdallah (1037/1038)', '即艾哈迈德·本·优素福；与齐里王子阿卜杜拉交战中被杀（1037/1038年）'),
    (None, ESI, MON, EMIR, 'Hasan al-Samsam', '哈桑·萨姆萨姆', 1040, 1053, X, X, C, 'brother of al-Akhal; expelled from Palermo (1053)', '阿哈勒之弟；为巴勒莫所逐（1053年）'),
    # --- Apulia and Calabria (Adela of Flanders' regency for William II, undated, not entered)
    (None, APU, MON, COUNT, 'William Iron Arm', '铁臂威廉', 1042, 1046, X, X, C, 'elected by the Normans at Melfi (1042); count under Guaimar IV', '梅尔菲之诺曼人所选（1042年）；瓜伊马尔四世宗主下之伯爵'),
    (None, APU, MON, COUNT, 'Drogo', '德罗戈', 1046, 1051, X, X, C, 'made a direct vassal of the empire by Henry III (1047); murdered (1051)', '亨利三世立为帝国直属封臣（1047年）；遇刺（1051年）'),
    (None, APU, MON, COUNT, 'Humphrey', '汉弗莱', 1051, 1057, X, X, C, 'victor at Civitate (1053)', '奇维塔特之战胜者（1053年）'),
    (None, APU, MON, COUNT, 'Robert Guiscard', '罗贝尔·吉斯卡尔', 1057, 1059, X, X, C, 'count until the treaty of Melfi', '至梅尔菲条约为伯爵'),
    (None, APU, MON, DUKE, 'Robert Guiscard', '罗贝尔·吉斯卡尔', 1059, 1085, X, X, C, 'duke of Apulia, Calabria and Sicily by papal investiture (1059)', '经教宗授封为阿普利亚、卡拉布里亚与西西里公爵（1059年）'),
    (None, APU, MON, DUKE, 'Roger Borsa', '鲁杰罗·博尔萨', 1085, 1111, X, X, C, 'his half-brother Bohemond in revolt', '其异母兄博希蒙德叛乱'),
    (None, APU, MON, DUKE, 'William II', '威廉二世', 1111, 1127, X, X, C, 'under the regency of his mother Adela of Flanders at first; died childless (1127)', '初由其母佛兰德的阿德拉摄政；无嗣而卒（1127年）')]
LEG = {r['ruler_id'] for p in (NAP, SAL, CAP, BEN, NCA, SIC) for r in d.rulers(p)}
assert len(LEG) == 86, len(LEG)
USED, N_ADD, N_SET = set(), 0, 0
for rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh in ROWS:
    src = SRC[pol]
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}"' + (')' if '(' in LIST[pol] else '') + f': {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}' + ('）' if '（' in LIST_ZH[pol] else '”') + f'：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEG and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEG, sorted(LEG - USED)
for rid, alt_en, alt_zh in [('R006333', 'Pandulf Ironhead', '铁头潘杜尔夫'), ('R006420', 'Pandulf Ironhead', '铁头潘杜尔夫')]:
    d.set_ruler(rid, source=SRC[CAP], alt_name_en=alt_en, alt_name_zh=alt_zh, reason='alternative name')
for r in d.rulers(GAE):
    if r['name_en'] == 'William II':
        d.set_ruler(r['ruler_id'], source=SRC[GAE], alt_name_en='William Blosseville', alt_name_zh='威廉·布洛斯维尔', reason='alternative name')
    if r['name_en'] == 'Richard II':
        d.set_ruler(r['ruler_id'], source=SRC[GAE], alt_name_en='Richard of Aquila', alt_name_zh='阿奎拉的理查', reason='alternative name')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid_ in (NAP, SAL, CAP, BEN, NCA, SIC):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W, sp='', ep=''):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src,
                    start_precision=sp, end_precision=ep)
def spans_of(pid_):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid_), key=lambda q: int(q['start']))]
def over_spans(pid_, attr, val, role, nen, nzh, cert=C, first_primary=True, **kw):
    for i, (s0, e0) in enumerate(spans_of(pid_)):
        A(pid_, attr, val, role, s0, e0, nen, nzh, cert=cert, primary=T if (i == 0 and first_primary) else F, **kw)
# Naples
over_spans(NAP, 'ethnic_group', 'eth.italic', 'ruling', 'The Latin-speaking Neapolitan nobility of the Sergian dukes', '塞尔吉乌斯家族诸公爵治下操拉丁语之那不勒斯贵族')
over_spans(NAP, 'language', 'lang.latin', 'official', 'Latin in charters and on coins from the early 9th century; Greek in titles and some acts', '9世纪初起特许状与钱币用拉丁语；官衔与部分文书用希腊语')
over_spans(NAP, 'language', 'lang.ancient_greek', 'minor', 'Greek of the clergy, the titles and part of the population', '教士、官衔及部分居民之希腊语', cert=PR, first_primary=False)
over_spans(NAP, 'religion', 'rel.catholicism', 'official', 'Christianity under the bishops of Naples, in communion with Rome (Greek monasteries beside it)', '那不勒斯主教辖下之基督教，与罗马共融（亦有希腊修道院）')
over_spans(NAP, 'capital', 'place.naples', 'seat', 'Naples', '那不勒斯')
over_spans(NAP, 'government_type', 'gov.mon', '', 'Hereditary duchy of the Sergian house (magister militum, consul and duke)', '塞尔吉乌斯家族之世袭公国（军事长官、执政官与公爵）')
# Salerno
A(SAL, 'ethnic_group', 'eth.lombard', 'ruling', 849, 1077, 'The Lombard princes and nobility', '伦巴第亲王与贵族')
A(SAL, 'language', 'lang.latin', 'official', 849, 1077, 'Latin, the language of the charters and of the Chronicon Salernitanum', '拉丁语，特许状与《萨莱诺编年史》之语言')
A(SAL, 'religion', 'rel.catholicism', 'official', 849, 1077, 'Western Christianity; the archbishopric of Salerno (983)', '西方基督教；萨莱诺大主教区（983年）')
A(SAL, 'capital', 'place.salerno', 'seat', 849, 1077, 'Salerno', '萨莱诺')
A(SAL, 'government_type', 'gov.mon', '', 849, 1077, 'Princely monarchy, hereditary with co-rule from the 10th century', '亲王君主制，世袭，10世纪起父子共治')
# Lombard Capua
over_spans(CAP, 'ethnic_group', 'eth.lombard', 'ruling', 'The Lombard counts and princes of the Landulfid house', '兰道尔夫家族之伦巴第伯爵与亲王')
over_spans(CAP, 'language', 'lang.latin', 'official', 'Latin', '拉丁语')
over_spans(CAP, 'religion', 'rel.catholicism', 'official', 'Western Christianity; the archbishopric of Capua (966); Montecassino in its lands', '西方基督教；卡普阿大主教区（966年）；境内有蒙特卡西诺')
over_spans(CAP, 'capital', 'place.capua', 'seat', 'Capua (the new city on the Volturno from 856)', '卡普阿（856年起沃尔图诺河畔之新城）')
A(CAP, 'capital', 'place.benevento', 'secondary', 900, 981, 'Benevento, the second seat of the joint principality', '贝内文托，联合亲王国之第二驻地', primary=F)
A(CAP, 'government_type', 'gov.mon', '', 861, 866, 'Comital rule within the Landulfid house', '兰道尔夫家族内之伯爵统治')
A(CAP, 'government_type', 'gov.mon', '', 871, 1058, 'Comital, from 887 princely, monarchy with co-rule', '伯爵（887年起亲王）君主制，行共治', primary=F)
# Benevento
over_spans(BEN, 'ethnic_group', 'eth.lombard', 'ruling', 'The Lombard princes of a branch of the Capuan house', '卡普阿家族旁支之伦巴第亲王')
over_spans(BEN, 'language', 'lang.latin', 'official', 'Latin', '拉丁语')
over_spans(BEN, 'religion', 'rel.catholicism', 'official', 'Western Christianity; the archbishopric of Benevento (969)', '西方基督教；贝内文托大主教区（969年）')
over_spans(BEN, 'capital', 'place.benevento', 'seat', 'Benevento', '贝内文托')
over_spans(BEN, 'government_type', 'gov.mon', '', 'Princely monarchy with co-rule and a commune from 1015', '亲王君主制，行共治，1015年起有公社')
# Norman Capua
over_spans(NCA, 'ethnic_group', 'eth.norman', 'ruling', 'The Norman princes of the Drengot house over Lombard subjects', '德伦戈特家族之诺曼亲王统治伦巴第臣民')
over_spans(NCA, 'language', 'lang.latin', 'official', 'Latin', '拉丁语')
over_spans(NCA, 'religion', 'rel.catholicism', 'official', 'Western Christianity', '西方基督教')
over_spans(NCA, 'capital', 'place.capua', 'seat', 'Capua', '卡普阿')
over_spans(NCA, 'government_type', 'gov.mon', '', 'Princely monarchy under papal investiture', '教宗授封下之亲王君主制')
# County of Sicily
A(SIC, 'ethnic_group', 'eth.norman', 'ruling', 1072, 1130, 'The Norman counts and knights, with Greek and Arab officials', '诺曼伯爵与骑士，辅以希腊与阿拉伯官员')
A(SIC, 'language', 'lang.latin', 'official', 1072, 1130, 'Latin, with Greek and Arabic in the chancery', '拉丁语，文书院兼用希腊语与阿拉伯语')
A(SIC, 'language', 'lang.ancient_greek', 'official', 1072, 1130, 'Greek, the main language of the comital chancery and of the Val Demone', '希腊语，伯爵文书院与德莫内谷之主要语言', primary=F)
A(SIC, 'language', 'lang.classical_arabic', 'official', 1072, 1130, 'Arabic in the fiscal administration (the diwan) and the registers of villeins', '财政机构（迪万）与农奴名册用阿拉伯语', primary=F)
A(SIC, 'religion', 'rel.catholicism', 'official', 1072, 1130, 'Latin Christianity of the rulers; the apostolic legateship (1098)', '统治者之拉丁基督教；宗座特使权（1098年）')
A(SIC, 'religion', 'rel.sunni_islam', 'major', 1072, 1130, 'The Muslim majority of the west', '西部之穆斯林多数', cert=PR, primary=F)
A(SIC, 'religion', 'rel.eastern_orthodoxy', 'major', 1072, 1130, 'The Greek Christians of the north-east and Calabria', '东北部与卡拉布里亚之希腊基督徒', primary=F)
A(SIC, 'capital', 'place.mileto', 'seat', 1072, 1112, 'Mileto in Calabria, Roger I\'s seat', '卡拉布里亚之米莱托，罗杰一世之驻地')
A(SIC, 'capital', 'place.palermo', 'seat', 1112, 1130, 'Palermo, from Roger II\'s investiture (1112)', '巴勒莫，自罗杰二世亲政（1112年）起', primary=F)
A(SIC, 'government_type', 'gov.mon', '', 1072, 1130, 'Comital monarchy of the Hauteville house', '欧特维尔家族之伯爵君主制')
# Emirate of Crete
A(CRE, 'ethnic_group', 'eth.arab', 'ruling', 827, 961, 'The Andalusian Arab exiles and their descendants', '安达卢斯阿拉伯流亡者及其后裔')
A(CRE, 'language', 'lang.classical_arabic', 'official', 827, 961, 'Arabic, the language of the coins and of the ruling class', '阿拉伯语，钱币与统治阶层之语言')
A(CRE, 'language', 'lang.ancient_greek', 'major', 827, 961, 'Greek of the Christian countryside', '基督徒乡村之希腊语', cert=PR, primary=F)
A(CRE, 'religion', 'rel.sunni_islam', 'official', 827, 961, 'Sunni Islam; the emirs recognised the Abbasid caliphs', '逊尼派伊斯兰教；诸埃米尔奉阿拔斯哈里发')
A(CRE, 'religion', 'rel.eastern_orthodoxy', 'minor', 827, 961, 'The surviving Christian subject population', '残存之基督徒臣民', cert=DI, primary=F)
A(CRE, 'capital', 'place.chandax', 'seat', 827, 961, 'Chandax (Gortyn at first, by one reading)', '汉达克斯（依一说初在戈尔廷）', cert=PR)
A(CRE, 'government_type', 'gov.mon', '', 827, 961, 'Hereditary emirate of Abu Hafs\' house', '阿布·哈夫斯家族之世袭埃米尔国')
# Amalfi
over_spans(AMA, 'ethnic_group', 'eth.italic', 'ruling', 'The Latin-speaking Amalfitan nobility and merchants', '操拉丁语之阿马尔菲贵族与商人')
over_spans(AMA, 'language', 'lang.latin', 'official', 'Latin; Greek in titles and in the Constantinople colony', '拉丁语；官衔与君士坦丁堡侨居地用希腊语')
over_spans(AMA, 'religion', 'rel.catholicism', 'official', 'Western Christianity; the archbishopric of Amalfi (987)', '西方基督教；阿马尔菲大主教区（987年）')
over_spans(AMA, 'capital', 'place.amalfi', 'seat', 'Amalfi', '阿马尔菲')
A(AMA, 'government_type', 'gov.rep.oligarchic', '', 839, 914, 'Prefects elected by the leading families (with Atrani)', '由显贵家族（与阿特拉尼共）推选长官', cert=PR)
A(AMA, 'government_type', 'gov.mon', '', 914, 1039, 'Hereditary judges and patricians, from 958 dukes', '世袭法官与贵族官，958年起为公爵', primary=F)
A(AMA, 'government_type', 'gov.mon', '', 1052, 1073, 'Ducal monarchy of the Musco Comite house', '穆斯科·科米特家族之公爵君主制', primary=F)
# Bari
A(BAR, 'ethnic_group', 'eth.berber', 'ruling', 847, 871, 'Berber soldiers of the Aghlabid west, with Black African troops', '来自阿格拉布西部之柏柏尔士兵，兼有黑人部队', cert=PR)
A(BAR, 'language', 'lang.classical_arabic', 'official', 847, 871, 'Arabic', '阿拉伯语', cert=PR)
A(BAR, 'religion', 'rel.sunni_islam', 'official', 847, 871, 'Sunni Islam; a mosque built under Sawdan', '逊尼派伊斯兰教；萨乌丹时建清真寺')
A(BAR, 'religion', 'rel.catholicism', 'minor', 847, 871, 'The Christian population of Bari', '巴里之基督徒居民', cert=PR, primary=F)
A(BAR, 'capital', 'place.bari', 'seat', 847, 871, 'Bari', '巴里')
A(BAR, 'government_type', 'gov.mon', '', 847, 871, 'Emirate under a military leader', '军事首领统治之埃米尔国')
# Gaeta
over_spans(GAE, 'ethnic_group', 'eth.italic', 'ruling', 'The Gaetan nobility of the Docibilan and later houses', '多奇比利斯家族及后来诸家族之加埃塔贵族')
over_spans(GAE, 'language', 'lang.latin', 'official', 'Latin, the language of the Codex Caietanus', '拉丁语，《加埃塔法典》之语言')
over_spans(GAE, 'religion', 'rel.catholicism', 'official', 'Western Christianity; the bishopric of Gaeta', '西方基督教；加埃塔主教区')
over_spans(GAE, 'capital', 'place.gaeta', 'seat', 'Gaeta', '加埃塔')
over_spans(GAE, 'government_type', 'gov.mon', '', 'Hereditary hypati, from 933 dukes; consuls beside the duke from 1123', '世袭执政官，933年起为公爵；1123年起公爵之外另设执政官')
# Emirate of Sicily
over_spans(ESI, 'ethnic_group', 'eth.arab', 'ruling', 'The Kalbid house and the Arab and Berber military class', '卡勒卜家族与阿拉伯及柏柏尔武人阶层')
over_spans(ESI, 'language', 'lang.classical_arabic', 'official', 'Arabic', '阿拉伯语')
over_spans(ESI, 'language', 'lang.ancient_greek', 'major', 'Greek of the Christians of the Val Demone and the east', '德莫内谷与东部基督徒之希腊语', cert=PR, first_primary=False)
over_spans(ESI, 'religion', 'rel.ismaili_islam', 'official', 'Ismaili Shia Islam of the Fatimid caliphs and the Kalbid emirs', '法蒂玛哈里发与卡勒卜埃米尔之伊斯玛仪派什叶伊斯兰教', cert=PR)
over_spans(ESI, 'religion', 'rel.sunni_islam', 'predominant', 'Sunni Islam of most Sicilian Muslims (Palermo wholly Sunni)', '多数西西里穆斯林之逊尼派伊斯兰教（巴勒莫全为逊尼派）', first_primary=False)
over_spans(ESI, 'religion', 'rel.eastern_orthodoxy', 'major', 'The Greek Christians, a majority in the north-east', '希腊基督徒，于东北部占多数', first_primary=False)
over_spans(ESI, 'capital', 'place.palermo', 'seat', 'Palermo', '巴勒莫')
over_spans(ESI, 'government_type', 'gov.mon', '', 'Hereditary emirate of the Kalbids under Fatimid suzerainty', '法蒂玛宗主下卡勒卜家族之世袭埃米尔国')
# Apulia and Calabria
A(APU, 'ethnic_group', 'eth.norman', 'ruling', 1042, 1127, 'The Norman counts and dukes of the Hauteville house', '欧特维尔家族之诺曼伯爵与公爵')
A(APU, 'language', 'lang.latin', 'official', 1042, 1127, 'Latin; Greek in the Byzantine lands of Apulia and Calabria', '拉丁语；阿普利亚与卡拉布里亚原拜占庭地区用希腊语')
A(APU, 'language', 'lang.ancient_greek', 'major', 1042, 1127, 'Greek of Calabria and the Salento', '卡拉布里亚与萨伦托之希腊语', primary=F)
A(APU, 'religion', 'rel.catholicism', 'official', 1042, 1127, 'Western Christianity; the dukes were papal vassals from 1059', '西方基督教；1059年起诸公爵为教宗封臣')
A(APU, 'religion', 'rel.eastern_orthodoxy', 'major', 1042, 1127, 'The Greek Christians of Calabria and Apulia', '卡拉布里亚与阿普利亚之希腊基督徒', primary=F)
A(APU, 'capital', 'place.melfi', 'seat', 1042, 1077, 'Melfi', '梅尔菲')
A(APU, 'capital', 'place.salerno', 'seat', 1077, 1127, 'Salerno, from Robert Guiscard\'s conquest', '萨莱诺，自罗贝尔·吉斯卡尔征服起', primary=F)
A(APU, 'government_type', 'gov.mon', '', 1042, 1127, 'Comital, from 1059 ducal, monarchy of the Hauteville house', '欧特维尔家族之伯爵（1059年起公爵）君主制')

# ------------------------------------------------------------------ 6. relations and unions
for args, kw in [
        ((SAL, APU, 'merged_into'), dict(start='1077', certainty=C, source=W + ';' + BR_NORM, note_en='Robert Guiscard took Salerno and made it his capital', note_zh='罗贝尔·吉斯卡尔取萨莱诺并定为都城')),
        ((BEN, PAP, 'vassal_of'), dict(start='1054', end='1077', certainty=C, source=W + ';' + BR_PAPAL, note_en='The princes recalled as papal vassals (Ph2 d)', note_zh='诸亲王以教宗藩属身份被召回（Ph2 d）')),
        ((BEN, PAP, 'merged_into'), dict(start='1077', certainty=C, source=W + ';' + BR_PAPAL, note_en='The papacy acquired Benevento at Landulf VI\'s death', note_zh='兰道尔夫六世卒，教廷取得贝内文托')),
        ((NCA, SIC, 'vassal_of'), dict(start='1129', end='1130', certainty=PR, source=W + ';' + BR_NORM, note_en='Robert II did homage to Roger II as duke of Apulia (Ph2 d)', note_zh='罗贝尔二世向作为阿普利亚公爵之罗杰二世称臣（Ph2 d）')),
        ((NCA, KSI, 'vassal_of'), dict(start='1130', end='1135', certainty=PR, source=W + ';' + BR_NORM, note_en='Robert II a vassal of King Roger II (Ph2 d)', note_zh='罗贝尔二世为罗杰二世国王之藩属（Ph2 d）')),
        ((NCA, KSI, 'merged_into'), dict(start='1139', certainty=C, source=W + ';' + BR_NORM, note_en='The Treaty of Mignano', note_zh='米尼亚诺条约')),
        ((NAP, KSI, 'vassal_of'), dict(start='1131', end='1139', certainty=PR, source=W + ';' + BR_NAPLES, note_en='Sergius VII\'s submission (1131), broken by the rising of 1134–1136 (Ph2 d)', note_zh='塞尔吉乌斯七世降服（1131年），中经1134—1136年之叛（Ph2 d）')),
        ((NAP, KSI, 'merged_into'), dict(start='1139', certainty=C, source=W + ';' + BR_NAPLES, note_en='Naples submitted after the Treaty of Mignano', note_zh='米尼亚诺条约后那不勒斯降服')),
        ((SIC, APU, 'vassal_of'), dict(start='1072', end='1085', certainty=C, source=W + ';' + BR_NORM, note_en='Roger I invested by Robert Guiscard as his vassal (Ph2 d)', note_zh='罗杰一世受罗贝尔·吉斯卡尔授封为其封臣（Ph2 d）')),
        ((CRE, BYZ, 'merged_into'), dict(start='961', certainty=C, source=W + ';' + RAND, note_en='Nikephoros Phokas\' reconquest; the theme of Crete', note_zh='尼基弗鲁斯·福卡斯收复；克里特军区')),
        ((AMA, APU, 'merged_into'), dict(start='1073', certainty=C, source=W + ';' + BR_AMALFI, note_en='Amalfi submitted to Robert Guiscard', note_zh='阿马尔菲降于罗贝尔·吉斯卡尔')),
        ((BAR, KIT, 'merged_into'), dict(start='871', certainty=PR, source=W + ';' + EBER, note_en='Louis II took Bari; Byzantine from 876', note_zh='路易二世取巴里；876年起归拜占庭')),
        ((GAE, KSI, 'vassal_of'), dict(start='1135', end='1140', certainty=C, source=W + ';' + BR_GAETA, note_en='Richard III\'s submission to Roger II (Ph2 d)', note_zh='理查三世降于罗杰二世（Ph2 d）')),
        ((GAE, KSI, 'merged_into'), dict(start='1140', certainty=C, source=W + ';' + BR_GAETA, note_en='Gaeta passed to the king at Richard III\'s death', note_zh='理查三世卒，加埃塔归国王')),
        ((APU, SAL, 'vassal_of'), dict(start='1042', end='1047', certainty=C, source=W + ';' + BR_NORM, note_en='The Norman barons did homage to Guaimar IV at Melfi (Ph2 d)', note_zh='诺曼诸男爵于梅尔菲向瓜伊马尔四世称臣（Ph2 d）')),
        ((APU, SIC, 'merged_into'), dict(start='1127', certainty=C, source=W + ';' + BR_NORM, note_en='Roger II of Sicily took the duchy at William II\'s death', note_zh='威廉二世卒，西西里之罗杰二世取公国')),
        ((GAE, NAP, 'split_from'), dict(start='867', certainty=PR, source=W + ';' + SKIN, note_en='Docibilis I extracted Gaeta from the ducatus Neapolitanus', note_zh='多奇比利斯一世使加埃塔脱离那不勒斯公国'))]:
    d.add_relation(*args, **kw)
UN = []
for name_en, name_zh, members, nen, nzh in [
        ('Capua–Benevento and Salerno (Pandulf Ironhead)', '卡普阿—贝内文托与萨莱诺（铁头潘杜尔夫）', [(CAP, 978, 981), (SAL, 978, 981)],
         'Pandulf Ironhead, prince of Capua–Benevento, succeeded Gisulf I of Salerno as his adopted heir (978) until his death (981).', '卡普阿—贝内文托亲王铁头潘杜尔夫以养子身份继萨莱诺之吉苏尔夫一世（978年），至其卒（981年）。'),
        ('Amalfi and Salerno (Manso I)', '阿马尔菲与萨莱诺（曼索一世）', [(AMA, 981, 983), (SAL, 981, 983)],
         'Manso I of Amalfi deposed Pandulf II of Salerno and was recognised as prince by Otto II (981) until the Salernitans raised John II (983).', '阿马尔菲之曼索一世废萨莱诺之潘杜尔夫二世，获奥托二世承认为亲王（981年），至萨莱诺人拥立约翰二世（983年）。'),
        ('Salerno and Capua (Guaimar IV)', '萨莱诺与卡普阿（瓜伊马尔四世）', [(SAL, 1038, 1047), (CAP, 1038, 1047)],
         'Conrad II deposed Pandulf IV and granted Capua to Guaimar IV of Salerno (1038); Henry III restored Pandulf (1047).', '康拉德二世废潘杜尔夫四世，以卡普阿授萨莱诺之瓜伊马尔四世（1038年）；亨利三世使潘杜尔夫复位（1047年）。')]:
    UN.append(d.add_union(name_en, name_zh, members, source=W + ';' + BR_SOUTH, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase (areas in thousand km²)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
MEAS = {
  NAP: [M(1.1, 850, 'Cliopatria "Duchy of Naples" 840–959, the city with Cumae, Ischia and the Phlegraean Fields', 'Cliopatria“Duchy of Naples”840—959年，含库迈、伊斯基亚与弗莱格雷地区', 0.07, 850, 'Naples about 30,000–35,000', '那不勒斯城约三至三万五千人', **G),
        M(1.1, 900, 'Cliopatria "Duchy of Naples" 840–959', 'Cliopatria“Duchy of Naples”840—959年', 0.065, 900, 'the duchy', '公国', **G),
        M(0.9, 985, 'Cliopatria "Duchy of Naples" 980–989 (0.8 in 990–1027)', 'Cliopatria“Duchy of Naples”980—989年（990—1027年为0.8）', 0.06, 985, 'the duchy', '公国', **G),
        M(0.7, 1060, 'Cliopatria "Duchy of Naples" 1034–1125', 'Cliopatria“Duchy of Naples”1034—1125年', 0.055, 1060, 'the reduced duchy', '缩小之公国', **G),
        M(0.7, 1135, 'Cliopatria "Duchy of Naples" 1126–1138', 'Cliopatria“Duchy of Naples”1126—1138年', 0.05, 1135, 'Naples about 30,000', '那不勒斯城约三万人', **G)],
  SAL: [M(17.8, 855, 'Cliopatria "Principality of Salerno" 840–879, with Capua and Lucania', 'Cliopatria“Principality of Salerno”840—879年，含卡普阿与卢卡尼亚', 0.4, 855, 'the western Lombard lands', '伦巴第西部诸地', **G),
        M(17.6, 920, 'Cliopatria "Principality of Salerno" 880–969', 'Cliopatria“Principality of Salerno”880—969年', 0.35, 920, 'Salerno and Lucania', '萨莱诺与卢卡尼亚', **G),
        M(5.1, 980, 'Cliopatria "Principality of Salerno" 970–979', 'Cliopatria“Principality of Salerno”970—979年', 0.15, 980, 'the reduced principality', '缩小之亲王国', **G),
        M(5.6, 1050, 'Cliopatria "Principality of Salerno" 1046–1055 (5.2 in 990–1045); Guaimar IV\'s dependencies not drawn', 'Cliopatria“Principality of Salerno”1046—1055年（990—1045年为5.2）；瓜伊马尔四世之附庸未绘', 0.2, 1040, 'Salerno at its height', '鼎盛时之萨莱诺', **G),
        M(5.4, 1060, 'Cliopatria "Principality of Salerno" 1056–1065', 'Cliopatria“Principality of Salerno”1056—1065年', 0.17, 1060, 'Salerno under Gisulf II', '吉苏尔夫二世时之萨莱诺', **G)],
  CAP: [M(4, 862, 'the Capuan county; Cliopatria draws only the city (0.4)', '卡普阿伯国；Cliopatria仅绘城市（0.4）', 0.12, 862, 'the county', '伯国'),
        M(5, 890, 'Capua and the Terra di Lavoro; Cliopatria draws only the city', '卡普阿与拉沃罗地区；Cliopatria仅绘城市', 0.15, 890, 'the principality', '亲王国'),
        M(18, 950, 'Capua with Benevento (Cliopatria "Duchy of Benevento" 900–969, 13.2, plus the Capuan lands)', '卡普阿连同贝内文托（Cliopatria“Duchy of Benevento”900—969年13.2，另加卡普阿诸地）', 0.4, 950, 'the joint principality', '联合亲王国'),
        M(6, 1000, 'Capua alone; Cliopatria draws only the city', '卡普阿独立；Cliopatria仅绘城市', 0.16, 1000, 'the principality', '亲王国'),
        M(6, 1040, 'Capua under Guaimar IV', '瓜伊马尔四世治下之卡普阿', 0.15, 1040, 'the principality', '亲王国'),
        M(5, 1050, 'Capua beside Aversa', '阿韦尔萨旁之卡普阿', 0.14, 1050, 'the principality', '亲王国')],
  BEN: [M(12.9, 1000, 'Cliopatria "Duchy of Benevento" 990–1009', 'Cliopatria“Duchy of Benevento”990—1009年', 0.25, 1000, 'the principality', '亲王国', **G),
        M(12.5, 1060, 'Cliopatria "Duchy of Benevento" 1056–1065', 'Cliopatria“Duchy of Benevento”1056—1065年', 0.2, 1060, 'the papal principality', '教宗宗主下之亲王国', **G)],
  NCA: [M(8, 1080, 'Capua with Aversa and Jordan I\'s gains; Cliopatria draws only the city to 1065, then "Norman Italy"', '卡普阿连同阿韦尔萨与若尔当一世所得；Cliopatria至1065年仅绘城市，后并入“Norman Italy”', 0.25, 1080, 'the principality', '亲王国'),
        M(7, 1110, 'the principality without the papal lands', '不含教宗领地之亲王国', 0.22, 1110, 'the principality', '亲王国'),
        M(6.5, 1132, 'the principality under Roger II', '罗杰二世宗主下之亲王国', 0.2, 1132, 'the principality', '亲王国'),
        M(4, 1138, 'Capua and its district in the war', '战争中之卡普阿及其周边', 0.12, 1138, 'the restored principality', '复辟之亲王国')],
  SIC: [M(15, 1080, 'north-east Sicily and Calabria (Cliopatria\'s Muslim layer still 16.3 in 1072–1084)', '西西里东北部与卡拉布里亚（Cliopatria之穆斯林图层1072—1084年仍为16.3）', 0.5, 1080, 'the conquered parts', '已征服之地'),
        M(33, 1095, 'all Sicily, Malta and the Calabrian lands', '全西西里、马耳他与卡拉布里亚诸地', 0.9, 1095, 'Sicily and Calabria', '西西里与卡拉布里亚'),
        M(34, 1115, 'Sicily, Malta and Calabria', '西西里、马耳他与卡拉布里亚', 1.0, 1115, 'Sicily and Calabria', '西西里与卡拉布里亚'),
        M(79.5, 1128, 'with Apulia; Cliopatria "Norman Italy" 1126–1138', '连同阿普利亚；Cliopatria“Norman Italy”1126—1138年', 2.0, 1128, 'Sicily and the mainland', '西西里与大陆', **G)],
  CRE: [M(8.3, 850, 'the island of Crete (Cliopatria "Emirate of Crete" 5.5 is too small)', '克里特全岛（Cliopatria“Emirate of Crete”5.5偏小）', 0.25, 850, 'Muslims and Christians', '穆斯林与基督徒'),
        M(8.5, 900, 'Crete with Aegean outposts', '克里特连同爱琴海据点', 0.28, 900, 'Muslims and Christians', '穆斯林与基督徒'),
        M(8.3, 955, 'the island of Crete', '克里特全岛', 0.27, 955, 'Muslims and Christians', '穆斯林与基督徒')],
  AMA: [M(0.4, 880, 'the Amalfi coast with Atrani, Scala and Capri (Cliopatria "Republic of Amalfi" draws 0.1)', '阿马尔菲海岸连同阿特拉尼、斯卡拉与卡普里（Cliopatria“Republic of Amalfi”仅绘0.1）', 0.04, 880, 'the city and coast', '城市与海岸'),
        M(0.4, 980, 'the Amalfi coast and Capri', '阿马尔菲海岸与卡普里', 0.06, 980, 'Amalfi at its height (50,000–70,000 claimed for the city)', '鼎盛时之阿马尔菲（城市号称五至七万人）'),
        M(0.35, 1060, 'the Amalfi coast', '阿马尔菲海岸', 0.05, 1060, 'the city and coast', '城市与海岸')],
  BAR: [M(6, 860, 'Bari with the Apulian towns it held (Matera, Oria); Cliopatria draws no layer', '巴里连同其所据阿普利亚诸城（马泰拉、奥里亚）；Cliopatria未绘', 0.1, 860, 'the emirate', '埃米尔国')],
  GAE: [M(1.2, 900, 'Gaeta with Fondi, Formia and Terracina; Cliopatria draws no layer', '加埃塔连同丰迪、福尔米亚与泰拉奇纳；Cliopatria未绘', 0.03, 900, 'the duchy', '公国'),
        M(1.0, 980, 'Gaeta without Terracina and Fondi', '不含泰拉奇纳与丰迪之加埃塔', 0.03, 980, 'the duchy', '公国'),
        M(0.8, 1050, 'the reduced duchy', '缩小之公国', 0.025, 1050, 'the duchy', '公国'),
        M(0.6, 1110, 'Gaeta and its district', '加埃塔及其周边', 0.025, 1110, 'the city and district', '城市与周边'),
        M(0.6, 1137, 'Gaeta and its district', '加埃塔及其周边', 0.02, 1137, 'the city and district', '城市与周边')],
  ESI: [M(22.4, 960, 'Cliopatria "Emirate of Sicily" 960–1065', 'Cliopatria“Emirate of Sicily”960—1065年', 1.0, 960, 'Muslims and Christians', '穆斯林与基督徒', **G),
        M(22.4, 980, 'Cliopatria "Emirate of Sicily" 960–1065', 'Cliopatria“Emirate of Sicily”960—1065年', 1.1, 980, 'Muslims and Christians', '穆斯林与基督徒', **G),
        M(22.4, 1010, 'Cliopatria "Emirate of Sicily" 960–1065', 'Cliopatria“Emirate of Sicily”960—1065年', 1.05, 1010, 'Muslims and Christians', '穆斯林与基督徒', **G),
        M(22.4, 1045, 'Cliopatria "Emirate of Sicily" 960–1065 (the qaids\' lands drawn as one)', 'Cliopatria“Emirate of Sicily”960—1065年（诸卡伊德领地合绘为一）', 0.95, 1045, 'Muslims and Christians', '穆斯林与基督徒', **G)],
  APU: [M(5, 1044, 'Melfi and the first conquests (Cliopatria "Norman Italy" 1.2 in 1040–1045)', '梅尔菲与最初征服之地（Cliopatria“Norman Italy”1040—1045年为1.2）', 0.15, 1044, 'the Norman counties', '诺曼诸伯国'),
        M(24.7, 1050, 'Cliopatria "Norman Italy" 1046–1055 (with Aversa)', 'Cliopatria“Norman Italy”1046—1055年（含阿韦尔萨）', 0.5, 1050, 'Apulia and Calabria', '阿普利亚与卡拉布里亚', **G),
        M(45, 1080, 'Apulia, Calabria, Salerno and Amalfi (Cliopatria "Norman Italy" 44.9 in 1072–1084 includes Capua)', '阿普利亚、卡拉布里亚、萨莱诺与阿马尔菲（Cliopatria“Norman Italy”1072—1084年44.9含卡普阿）', 1.0, 1080, 'the mainland duchy', '大陆公国'),
        M(42, 1100, 'the duchy after the Calabrian castles were ceded', '让出卡拉布里亚诸堡后之公国', 0.9, 1100, 'the mainland duchy', '大陆公国')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
ALL = (NAP, SAL, CAP, BEN, NCA, SIC, CRE, AMA, BAR, GAE, ESI, APU)
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in successive phases).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（相继阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a): non-derived phase boundaries, starts and ends, main wars; existing events linked
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    # Crete
    ('Arab conquest of Crete', '阿拉伯人征服克里特', 'evt.invasion', 827, 828, [(CRE, 'party', ST_), (BYZ, 'affected', '')], 'Abu Hafs\' Andalusians, expelled from Alexandria, landed on Crete and conquered it (827/828; c. 824 in another chronology).', '为亚历山大港所逐之阿布·哈夫斯所率安达卢斯人登陆克里特并征服之（827/828年；另一年表作约824年）。', {'certainty': PR, 'start_precision': 'circa', 'source': W + ';' + RAND}),
    ('Battle of Thasos (829)', '萨索斯之战（829年）', 'evt.battle', 829, 829, [(CRE, 'party', ''), (BYZ, 'party', '')], 'The Cretan fleet destroyed an imperial fleet off Thasos, opening the Aegean to raids (October 829).', '克里特舰队于萨索斯外海歼灭帝国舰队，爱琴海门户洞开（829年10月）。', {'wikidata': 'Q2265592'}),
    ('Battle of Kardia', '卡尔迪亚之战', 'evt.battle', 873, 873, [(CRE, 'party', PH_), (BYZ, 'party', '')], 'Niketas Ooryphas defeated the Cretan fleet returning from the Marmara raid; Shu\'ayb I paid tribute for about a decade.', '尼基塔斯·乌吕法斯击败自马尔马拉海劫掠归来之克里特舰队；舒艾卜一世约十年纳贡。', {'wikidata': 'Q22227287', 'certainty': PR, 'start_precision': 'circa'}),
    ('Cretan expedition of 949', '949年克里特远征', 'evt.invasion', 949, 949, [(CRE, 'party', PH_), (BYZ, 'party', '')], 'Constantine VII\'s fleet under Constantine Gongyles was routed in a surprise attack on Crete.', '君士坦丁七世遣君士坦丁·贡吉莱斯率舰队远征克里特，遭突袭溃败。', {'wikidata': 'Q125457784'}),
    ('Siege of Chandax', '汉达克斯之围', 'evt.siege', 960, 961, [(CRE, 'affected', EN_), (BYZ, 'party', '')], 'Nikephoros Phokas besieged Chandax from 960 and stormed it on 6 March 961, capturing Emir Abd al-Aziz.', '尼基弗鲁斯·福卡斯自960年围汉达克斯，961年3月6日攻破，俘埃米尔阿卜杜勒-阿齐兹。', {'wikidata': 'Q43085092', 'source': W + ';' + RAND}),
    # Amalfi, Naples, Gaeta
    ('Liberation of Amalfi (839)', '阿马尔菲之解放（839年）', 'evt.independence', 839, 839, [(AMA, 'party', ST_)], 'On Sicard of Benevento\'s murder the Amalfitans carried off by him returned, freed their city and elected a prefect.', '贝内文托之西卡尔德遇刺后，被其掳去之阿马尔菲人返回，解放城市并推选长官。', {'source': W + ';' + BR_SOUTH}),
    ('Election of Sergius I of Naples', '那不勒斯之塞尔吉乌斯一世当选', 'evt.election', 840, 840, [(NAP, 'party', ST_)], 'With the Franks trying to take the city, the Neapolitans elected Sergius, dux of Cumae, as duke; he made the office hereditary.', '法兰克人谋取该城之际，那不勒斯人推举库迈公爵塞尔吉乌斯为公爵；其使公爵职世袭。', {}),
    ('Battle of Ostia', '奥斯蒂亚之战', 'evt.battle', 849, 849, [(NAP, 'party', ''), (AMA, 'party', ''), (PAP, 'party', '')], 'The fleets of the Campanian League under Caesarius of Naples, helped by a storm, destroyed a Saracen fleet off Ostia.', '那不勒斯之凯撒里乌斯所率坎帕尼亚同盟舰队借风暴之助于奥斯蒂亚外海歼灭萨拉森舰队。', {'wikidata': 'Q1268954'}),
    ('Docibilis I\'s seizure of Gaeta', '多奇比利斯一世夺取加埃塔', 'evt.coup', 867, 867, [(GAE, 'party', ST_), (NAP, 'affected', '')], 'Docibilis I replaced the hypati Constantine and Marinus I, probably by force, founding the Docibilan dynasty.', '多奇比利斯一世取代执政官君士坦丁与马里努斯一世（或以武力），创多奇比利斯王朝。', {'source': W + ';' + SKIN}),
    ('Athanasius\' coup in Naples', '阿塔纳西乌斯于那不勒斯之政变', 'evt.coup', 878, 878, [(NAP, 'party', PH_)], 'Bishop Athanasius deposed and blinded his brother Duke Sergius II and ruled as bishop-duke.', '主教阿塔纳西乌斯废其兄塞尔吉乌斯二世公爵并刺瞎之，以主教兼公爵身份统治。', {}),
    ('Mastalus I\'s sole rule in Amalfi', '马斯塔卢斯一世独掌阿马尔菲', 'evt.reform', 914, 914, [(AMA, 'party', PH_)], 'Mastalus I, co-ruler since 900, became sole ruler as judge with the imperial title of patrician, ending the elected prefecture.', '900年起共治之马斯塔卢斯一世以法官身份独掌大权并受帝国贵族衔，民选长官制告终。', {}),
    ('Battle of the Garigliano', '加里利亚诺之战', 'evt.battle', 915, 915, [(NAP, 'party', PH_), (GAE, 'party', ''), (CAP, 'party', ''), (SAL, 'party', ''), (PAP, 'party', ''), (BYZ, 'party', '')], 'Pope John X\'s league of the southern princes, the Byzantines and Gaeta destroyed the Saracen colony on the Garigliano.', '教宗约翰十世联合南意诸侯、拜占庭与加埃塔，摧毁加里利亚诺之萨拉森据点。', {'wikidata': 'Q2061304'}),
    ('Docibilis II\'s ducal title', '多奇比利斯二世称公爵', 'evt.reform', 933, 933, [(GAE, 'party', PH_)], 'Docibilis II first took the title of dux and gave Fondi to his younger son with the same title.', '多奇比利斯二世始称公爵，并以丰迪予幼子，授以同衔。', {}),
    ('Pandulf IV\'s capture of Naples', '潘杜尔夫四世攻取那不勒斯', 'evt.invasion', 1027, 1027, [(NAP, 'affected', EN_), (CAP, 'party', '')], 'Pandulf IV of Capua took Naples and expelled Sergius IV, who fled to Gaeta.', '卡普阿之潘杜尔夫四世取那不勒斯，逐塞尔吉乌斯四世，后者逃往加埃塔。', {}),
    ('Sergius IV\'s return to Naples', '塞尔吉乌斯四世返回那不勒斯', 'evt.restoration', 1029, 1029, [(NAP, 'party', ST_), (GAE, 'party', '')], 'With Gaetan and Norman help Sergius IV retook Naples from Pandulf IV.', '塞尔吉乌斯四世借加埃塔与诺曼人之助自潘杜尔夫四世手中收复那不勒斯。', {}),
    ('Grant of Aversa', '阿韦尔萨之封授', 'evt.treaty', 1030, 1030, [(NAP, 'party', '')], 'Sergius IV granted the county of Aversa to the Norman Rainulf in return for his support against Pandulf of Capua.', '塞尔吉乌斯四世以阿韦尔萨伯国封予诺曼人赖努尔夫，以换取其对抗卡普阿之潘杜尔夫。', {'source': W + ';' + BR_NORM}),
    ('Pandulf IV\'s conquest of Gaeta', '潘杜尔夫四世征服加埃塔', 'evt.invasion', 1032, 1032, [(GAE, 'affected', EN_), (CAP, 'party', '')], 'Pandulf IV of Capua took Gaeta and expelled John V, whose house never recovered it.', '卡普阿之潘杜尔夫四世取加埃塔、逐约翰五世，其家族再未复得。', {}),
    ('Guaimar IV\'s conquest of Amalfi', '瓜伊马尔四世征服阿马尔菲', 'evt.invasion', 1039, 1039, [(AMA, 'affected', EN_), (SAL, 'party', '')], 'Guaimar IV of Salerno took Amalfi and expelled John II, later setting the blinded Manso II over it as his vassal.', '萨莱诺之瓜伊马尔四世取阿马尔菲、逐约翰二世，后以被刺瞎之曼索二世为其藩属治之。', {}),
    ('Election of Atenulf of Aquino', '阿奎诺之阿泰努尔夫当选', 'evt.election', 1045, 1045, [(GAE, 'party', ST_)], 'On the death of the Norman duke Ranulf the Gaetans elected their own candidate, Atenulf, Count of Aquino.', '诺曼公爵赖努尔夫卒，加埃塔人推选己方人选阿奎诺伯爵阿泰努尔夫。', {}),
    ('Murder of Guaimar IV', '瓜伊马尔四世遇刺', 'evt.assassination', 1052, 1052, [(SAL, 'affected', PH_), (AMA, 'party', ST_)], 'Guaimar IV was murdered at Salerno by his brothers-in-law with Amalfitan backing; Amalfi recalled John II and the Normans restored Gisulf II.', '瓜伊马尔四世于萨莱诺为其妻舅所杀，阿马尔菲人为之后援；阿马尔菲召回约翰二世，诺曼人立吉苏尔夫二世。', {}),
    ('Norman takeover of Gaeta', '诺曼人接管加埃塔', 'evt.invasion', 1064, 1064, [(GAE, 'affected', EN_), (NCA, 'party', '')], 'The Normans of Capua expelled Atenulf II and set William of Montreuil over Gaeta.', '卡普阿之诺曼人逐阿泰努尔夫二世，立蒙特勒伊之威廉治加埃塔。', {}),
    ('Submission of Amalfi to Robert Guiscard', '阿马尔菲降于罗贝尔·吉斯卡尔', 'evt.annexation', 1073, 1073, [(AMA, 'affected', EN_), (APU, 'party', '')], 'Threatened by Gisulf II of Salerno, the Amalfitans deposed the infant John III and submitted to Robert Guiscard, duke of the Amalfitans.', '受萨莱诺之吉苏尔夫二世威胁，阿马尔菲人废幼主约翰三世，降于罗贝尔·吉斯卡尔，奉其为阿马尔菲人之公爵。', {'source': W + ';' + BR_AMALFI}),
    ('Gaetan revolt of 1091', '1091年加埃塔起事', 'evt.revolt', 1091, 1091, [(GAE, 'party', ST_), (NCA, 'affected', '')], 'On Jordan I of Capua\'s death the Gaetans drove out Reginald Ridello and acclaimed Landulf as duke.', '卡普阿之若尔当一世卒，加埃塔人逐雷金纳德·里德洛，拥立兰道尔夫为公爵。', {}),
    ('Submission of Naples to Roger II', '那不勒斯降于罗杰二世', 'evt.treaty', 1131, 1131, [(NAP, 'party', PH_), (KSI, 'party', '')], 'After George of Antioch\'s blockade of Amalfi, Sergius VII submitted to Roger II without a fight.', '安条克的乔治封锁阿马尔菲后，塞尔吉乌斯七世不战而降于罗杰二世。', {}),
    ('Submission of Gaeta to Roger II', '加埃塔降于罗杰二世', 'evt.treaty', 1135, 1135, [(GAE, 'party', PH_), (KSI, 'party', '')], 'Richard III of Gaeta made submission to Roger II, the same year Roger took Capua.', '加埃塔之理查三世降于罗杰二世，同年罗杰取卡普阿。', {}),
    ('Death of Richard III of Gaeta', '加埃塔之理查三世卒', 'evt.succession', 1140, 1140, [(GAE, 'affected', EN_), (KSI, 'party', '')], 'The last duke of Gaeta died and the city passed to Roger II.', '末代加埃塔公爵卒，该城归罗杰二世。', {'source': W + ';' + BR_GAETA}),
    # Salerno, Capua, Benevento
    ('Guaifer\'s coup in Salerno', '瓜伊费尔于萨莱诺之政变', 'evt.coup', 861, 861, [(SAL, 'party', PH_)], 'Guaifer deposed and blinded Prince Adhemar and founded the Dauferid line of princes.', '瓜伊费尔废阿德马尔亲王并刺瞎之，创道费里德一系亲王。', {}),
    ('Pando\'s secession of Capua', '潘多使卡普阿自立', 'evt.independence', 861, 861, [(CAP, 'party', ST_), (SAL, 'affected', '')], 'Count Pando declared Capua independent of the Principality of Salerno.', '潘多伯爵宣布卡普阿脱离萨莱诺亲王国独立。', {'source': W + ';' + BR_SOUTH}),
    ('Louis II\'s capture of Capua', '路易二世攻取卡普阿', 'evt.siege', 866, 866, [(CAP, 'affected', EN_), (KIT, 'party', '')], 'Louis II deposed the count-bishop Landulf II and imposed Lambert I of Spoleto on Capua (June 866); Lambert\'s own article says the siege failed.', '路易二世废伯爵兼主教兰道尔夫二世，强立斯波莱托之朗贝尔一世治卡普阿（866年6月）；朗贝尔本人条目谓围城未果。', {'certainty': DI}),
    ('Revolt of the southern princes against Louis II', '南意诸侯反抗路易二世', 'evt.revolt', 871, 871, [(CAP, 'party', ST_), (SAL, 'party', ''), (NAP, 'party', ''), (LBEN, 'party', ''), (KIT, 'affected', '')], 'After the fall of Bari, Adelchis of Benevento seized Louis II; Lambert, Guaifer and Sergius II joined the revolt and Landulf II recovered Capua.', '巴里陷落后，贝内文托之阿德尔基斯拘禁路易二世；朗贝尔、瓜伊费尔与塞尔吉乌斯二世加入叛乱，兰道尔夫二世收复卡普阿。', {}),
    ('Pandulf Ironhead\'s succession at Salerno', '铁头潘杜尔夫继位萨莱诺', 'evt.succession', 978, 978, [(SAL, 'party', PH_), (CAP, 'party', '')], 'On Gisulf I\'s death his adopted heir Pandulf Ironhead of Capua–Benevento became prince of Salerno.', '吉苏尔夫一世卒，其养子继承人卡普阿—贝内文托之铁头潘杜尔夫为萨莱诺亲王。', {}),
    ('Partition of Pandulf Ironhead\'s lands', '铁头潘杜尔夫领地之分割', 'evt.partition', 981, 981, [(CAP, 'party', PH_), (BEN, 'party', ST_), (SAL, 'party', '')], 'At Pandulf Ironhead\'s death Landulf VI kept Capua, the Beneventans set up Pandulf II, and Salerno went to Pandulf II and then Manso of Amalfi.', '铁头潘杜尔夫卒，兰道尔夫六世保卡普阿，贝内文托人立潘杜尔夫二世，萨莱诺先归潘杜尔夫二世，后归阿马尔菲之曼索。', {'source': W + ';' + BR_SOUTH}),
    ('Elevation of John II of Salerno', '萨莱诺之约翰二世被拥立', 'evt.coup', 983, 983, [(SAL, 'party', PH_), (AMA, 'affected', '')], 'The Salernitans expelled Manso of Amalfi and raised John II, of a Spoletan family, as prince.', '萨莱诺人逐阿马尔菲之曼索，拥立出身斯波莱托家族之约翰二世为亲王。', {}),
    ('Battle of Stilo', '斯蒂洛之战', 'evt.battle', 982, 982, [(ESI, 'party', ''), (CAP, 'party', ''), (HRE, 'party', '')], 'Abu\'l-Qasim\'s army defeated Otto II in Calabria (13 or 14 July 982); the emir and Landulf VI of Capua fell.', '阿布·卡西姆之军于卡拉布里亚击败奥托二世（982年7月13或14日）；埃米尔与卡普阿之兰道尔夫六世阵亡。', {'wikidata': 'Q703523'}),
    ('Conrad II\'s deposition of Pandulf IV', '康拉德二世废潘杜尔夫四世', 'evt.succession', 1038, 1038, [(CAP, 'affected', PH_), (SAL, 'party', '')], 'At Guaimar IV\'s complaint Conrad II deposed Pandulf IV and granted Capua to Guaimar.', '应瓜伊马尔四世之诉，康拉德二世废潘杜尔夫四世，以卡普阿授瓜伊马尔。', {}),
    ('Assembly of Melfi (1042)', '梅尔菲会议（1042年）', 'evt.congress', 1042, 1043, [(APU, 'party', ST_), (SAL, 'party', '')], 'The Normans chose William Iron Arm as count and divided the conquests, doing homage to Guaimar IV.', '诺曼人推选铁臂威廉为伯爵并分配所征之地，向瓜伊马尔四世称臣。', {}),
    ('Diet of Capua (1047)', '卡普阿会议（1047年）', 'evt.congress', 1047, 1047, [(CAP, 'party', PH_), (APU, 'party', PH_), (SAL, 'affected', ''), (HRE, 'party', '')], 'Henry III restored Pandulf IV to Capua, took the ducal title from Guaimar IV and made Drogo a direct vassal of the empire.', '亨利三世使潘杜尔夫四世复位卡普阿，褫夺瓜伊马尔四世之公爵衔，立德罗戈为帝国直属封臣。', {}),
    ('Expulsion of the princes of Benevento', '贝内文托驱逐诸亲王', 'evt.revolt', 1050, 1050, [(BEN, 'affected', EN_), (PAP, 'party', '')], 'The Beneventans expelled Pandulf III and Landulf VI and submitted to Pope Leo IX (1051).', '贝内文托人逐潘杜尔夫三世与兰道尔夫六世，降于教宗利奥九世（1051年）。', {}),
    ('Battle of Civitate', '奇维塔特之战', 'evt.battle', 1053, 1053, [(APU, 'party', ''), (PAP, 'party', '')], 'Humphrey, Richard of Aversa and Robert Guiscard defeated Leo IX\'s army and held the pope at Benevento.', '汉弗莱、阿韦尔萨之理查与罗贝尔·吉斯卡尔击败利奥九世之军，将教宗留于贝内文托。', {'wikidata': 'Q61100'}),
    ('Recall of the princes of Benevento', '贝内文托召回诸亲王', 'evt.restoration', 1054, 1054, [(BEN, 'party', ST_), (PAP, 'party', '')], 'The Beneventans recalled Pandulf III and Landulf VI, who ruled as papal vassals after the rector Rudolf.', '贝内文托人召回潘杜尔夫三世与兰道尔夫六世，继总督鲁道夫之后以教宗藩属身份统治。', {}),
    ('Norman conquest of Capua', '诺曼人征服卡普阿', 'evt.siege', 1058, 1058, [(CAP, 'affected', EN_), (NCA, 'party', ST_)], 'Richard, Count of Aversa, took Capua and the princely title, leaving the city to Landulf VIII until 1062.', '阿韦尔萨伯爵理查取卡普阿与亲王衔，留该城予兰道尔夫八世至1062年。', {}),
    ('Treaty of Melfi', '梅尔菲条约', 'evt.treaty', 1059, 1059, [(APU, 'party', PH_), (NCA, 'party', ''), (PAP, 'party', '')], 'Nicholas II invested Robert Guiscard as duke of Apulia, Calabria and Sicily and Richard as prince of Capua, as vassals of Rome.', '尼古拉二世授罗贝尔·吉斯卡尔为阿普利亚、卡拉布里亚与西西里公爵，理查为卡普阿亲王，均为罗马封臣。', {'source': W + ';' + BR_NORM}),
    ('Siege of Bari (1068–1071)', '巴里之围（1068—1071年）', 'evt.siege', 1068, 1071, [(APU, 'party', ''), (BYZ, 'affected', '')], 'Robert Guiscard took Bari, the last Byzantine stronghold in Italy, after a siege of nearly three years (April 1071).', '罗贝尔·吉斯卡尔围攻近三年后取拜占庭在意大利之最后据点巴里（1071年4月）。', {'wikidata': 'Q815120'}),
    ('Siege of Salerno (1076–1077)', '萨莱诺之围（1076—1077年）', 'evt.siege', 1076, 1077, [(SAL, 'affected', EN_), (APU, 'party', '')], 'Robert Guiscard took Salerno from Gisulf II (December 1076) and the citadel in 1077, making it his capital.', '罗贝尔·吉斯卡尔自吉苏尔夫二世手中取萨莱诺（1076年12月），1077年取其卫城，定为都城。', {'wikidata': 'Q102181333', 'source': W + ';' + BR_NORM}),
    ('Annexation of Benevento by the papacy', '教廷吞并贝内文托', 'evt.annexation', 1077, 1077, [(BEN, 'affected', EN_), (PAP, 'party', '')], 'At Landulf VI\'s death the principality passed to the papacy.', '兰道尔夫六世卒，亲王国归教廷。', {'source': W + ';' + BR_PAPAL}),
    ('Capuan revolt of 1091', '1091年卡普阿起事', 'evt.revolt', 1091, 1091, [(NCA, 'affected', PH_)], 'On Jordan I\'s death the Capuans expelled the young Richard II and raised the Lombard Lando IV, who held the city until 1098.', '若尔当一世卒，卡普阿人逐少主理查二世，拥立伦巴第人兰多四世，其据城至1098年。', {}),
    ('Robert II\'s homage to Roger II', '罗贝尔二世向罗杰二世称臣', 'evt.treaty', 1129, 1129, [(NCA, 'party', PH_), (SIC, 'party', '')], 'Robert II of Capua, invested by Honorius II in 1128, surrendered his suzerainty to Roger II as duke of Apulia.', '1128年受霍诺留二世授封之卡普阿之罗贝尔二世，向作为阿普利亚公爵之罗杰二世称臣。', {}),
    ('Roger II\'s conquest of Capua', '罗杰二世征服卡普阿', 'evt.invasion', 1134, 1135, [(NCA, 'affected', EN_), (KSI, 'party', ''), (NAP, 'party', '')], 'After the rising of Robert II, Ranulf of Alife and Sergius VII, Roger II took Capua and made his son Alfonso prince.', '罗贝尔二世、阿利费之赖努尔夫与塞尔吉乌斯七世起事后，罗杰二世取卡普阿，立其子阿方索为亲王。', {}),
    ('Lothair III\'s Italian expedition', '洛泰尔三世之意大利远征', 'evt.invasion', 1136, 1137, [(NCA, 'party', ST_), (HRE, 'party', ''), (KSI, 'affected', ''), (NAP, 'party', '')], 'Emperor Lothair III and Innocent II overran Apulia and restored Robert II to Capua (1137).', '皇帝洛泰尔三世与英诺森二世席卷阿普利亚，使罗贝尔二世复位卡普阿（1137年）。', {}),
    ('Treaty of Mignano', '米尼亚诺条约', 'evt.treaty', 1139, 1139, [(NCA, 'affected', EN_), (NAP, 'affected', EN_), (KSI, 'party', ''), (PAP, 'party', '')], 'Captured at Galluccio, Innocent II recognised Roger II as king of Sicily, duke of Apulia and prince of Capua (25 July 1139); Naples submitted.', '于加卢乔被俘之英诺森二世承认罗杰二世为西西里国王、阿普利亚公爵与卡普阿亲王（1139年7月25日）；那不勒斯随之降服。', {'wikidata': 'Q1172638', 'source': W + ';' + BR_NORM}),
    # Sicily
    ('Appointment of al-Hasan al-Kalbi', '哈桑·卡勒比受任', 'evt.succession', 948, 948, [(ESI, 'party', ST_), (FAT, 'party', '')], 'The caliph al-Mansur sent al-Hasan ibn Ali al-Kalbi to crush the Palermo revolt and govern Sicily, founding the Kalbid line.', '哈里发曼苏尔遣哈桑·本·阿里·卡勒比镇压巴勒莫叛乱并治西西里，开卡勒卜一系。', {}),
    ('Appointment of Abu\'l-Qasim', '阿布·卡西姆受任', 'evt.succession', 970, 970, [(ESI, 'party', PH_), (FAT, 'party', '')], 'After Ahmad\'s recall and the brief rule of Ya\'ish, al-Hasan\'s son Abu\'l-Qasim became emir.', '艾哈迈德被召回、叶伊什短暂主政后，哈桑之子阿布·卡西姆为埃米尔。', {}),
    ('Yusuf al-Kalbi\'s paralysis', '优素福·卡勒比瘫痪', 'evt.succession', 998, 998, [(ESI, 'party', PH_)], 'Emir Yusuf was paralysed and entrusted the island to his son Ja\'far II.', '埃米尔优素福瘫痪，以岛务托付其子贾法尔二世。', {}),
    ('Zirid intervention in Sicily', '齐里王朝介入西西里', 'evt.invasion', 1036, 1037, [(ESI, 'affected', EN_)], 'Called in by al-Akhal, the Zirid prince Abdallah ibn al-Mu\'izz besieged him and took over Palermo after his death.', '应阿哈勒之召，齐里王子阿卜杜拉·本·穆伊兹反围之，并于其死后据巴勒莫。', {}),
    ('Battle of Troina', '特罗伊纳之战', 'evt.battle', 1040, 1040, [(ESI, 'party', ST_), (BYZ, 'party', '')], 'George Maniakes defeated the Zirid army; the Sicilians expelled the Zirids and Hasan al-Samsam ruled.', '乔治·马尼亚克斯击败齐里军；西西里人逐齐里王朝，哈桑·萨姆萨姆主政。', {'wikidata': 'Q4872596', 'certainty': PR}),
    ('Expulsion of al-Samsam', '萨姆萨姆被逐', 'evt.revolt', 1053, 1053, [(ESI, 'affected', EN_)], 'Palermo expelled Hasan al-Samsam and governed itself by a council of sheikhs; the Kalbid line ended.', '巴勒莫逐哈桑·萨姆萨姆，由谢赫会议自治；卡勒卜一系告终。', {}),
    ('Siege of Palermo (1071–1072)', '巴勒莫之围（1071—1072年）', 'evt.siege', 1071, 1072, [(SIC, 'party', ST_), (APU, 'party', '')], 'Robert Guiscard and Roger took Palermo after a five-month siege (10 January 1072); Robert invested Roger with Sicily.', '罗贝尔·吉斯卡尔与罗杰围攻五月后取巴勒莫（1072年1月10日）；罗贝尔以西西里授罗杰。', {'wikidata': 'Q136288506', 'source': W + ';' + BR_NORM}),
    ('Death of Robert Guiscard', '罗贝尔·吉斯卡尔之死', 'evt.succession', 1085, 1085, [(APU, 'party', PH_), (SIC, 'party', PH_)], 'Robert Guiscard died at Cephalonia (17 July 1085); Roger Borsa succeeded and ceded the Calabrian castles to Roger I.', '罗贝尔·吉斯卡尔卒于凯法利尼亚（1085年7月17日）；鲁杰罗·博尔萨继位，以卡拉布里亚诸堡让与罗杰一世。', {'source': W + ';' + BR_NORM}),
    ('Death of Roger I of Sicily', '西西里之罗杰一世之死', 'evt.succession', 1101, 1101, [(SIC, 'party', PH_)], 'Roger I died at Mileto (22 June 1101); Adelaide del Vasto ruled for their sons Simon and Roger II.', '罗杰一世卒于米莱托（1101年6月22日）；阿德莱德·德尔瓦斯托为其子西蒙与罗杰二世摄政。', {'source': W + ';' + BR_NORM}),
    ('Roger II\'s succession in Apulia', '罗杰二世继承阿普利亚', 'evt.succession', 1127, 1127, [(APU, 'affected', EN_), (SIC, 'party', PH_)], 'On the death of William II, Roger II of Sicily claimed and took the duchy of Apulia.', '威廉二世卒，西西里之罗杰二世主张并取得阿普利亚公国。', {'source': W + ';' + BR_NORM}),
    ('Coronation of Roger II', '罗杰二世加冕', 'evt.unification', 1130, 1130, [(SIC, 'party', EN_), (KSI, 'party', '')], 'With Anacletus II\'s approval Roger II was crowned king at Palermo (25 December 1130), uniting Sicily, Apulia and Calabria.', '经阿纳克莱图斯二世批准，罗杰二世于巴勒莫加冕为王（1130年12月25日），合西西里、阿普利亚与卡拉布里亚。', {'source': W + ';' + BR_NORM}),
    ('Conquest of Bari by Khalfun', '哈勒丰征服巴里', 'evt.invasion', 847, 847, [(BAR, 'party', ST_), (BYZ, 'affected', '')], 'Khalfun, a Berber mawla of the Aghlabids, took Byzantine Bari at the start of al-Mutawakkil\'s reign.', '阿格拉布王朝之柏柏尔释奴哈勒丰于穆塔瓦基勒在位之初取拜占庭之巴里。', {'certainty': PR, 'start_precision': 'circa'})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
d.link_event('E04796', SAL, 'party', ST_, source=W)
d.link_event('E04798', CAP, 'party', PH_, source=W)
d.link_event('E04799', BAR, 'affected', EN_, source=W)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested for any of the twelve

# ------------------------------------------------------------------ 10. administrations (W10, D8 a)
ADM = []
for name_en, name_zh, typ, s, e, sp, ep, adm, nat, cc, q, cert, nen, nzh in [
        ('Aghlabid and Fatimid Sicily under appointed governors (831–948)', '任命总督治下之阿格拉布与法蒂玛西西里（831—948年）', 'colony', 831, 948, '', '', f'{AGH};{FAT}', ESI, 'ITA;MLT', '', PR,
         'Muslim Sicily from the fall of Palermo (831), the Aghlabid capital of the island, under governors the Aghlabids of Ifriqiya and from 909 the Fatimids appointed and removed (V1), while the conquest went on to Syracuse (878) and Taormina (902); the revolts of Ibn Qurhub (913–916) and of 937–941 failed, until al-Hasan al-Kalbi (948; P02135).',
         '自巴勒莫陷落（831年）起之穆斯林西西里，以巴勒莫为阿格拉布王朝治岛之都，由伊夫里基叶之阿格拉布王朝、909年起由法蒂玛王朝任免总督（V1），其间征服延至叙拉古（878年）与陶尔米纳（902年）；伊本·库尔胡卜（913—916年）与937—941年之叛乱均告失败，至哈桑·卡勒比（948年；P02135）。'),
        ('Byzantine Crete: the theme of Crete (961–1204)', '拜占庭克里特：克里特军区（961—1204年）', 'colony', 961, 1204, '', '', BYZ, CRE, 'GRC', 'Q5004694', C,
         'Crete after Nikephoros Phokas\' reconquest, a theme under a strategos (later a doux and katepano) at Chandax, re-Christianised by missionaries such as Nikon the Metanoeite, until the partition after the Fourth Crusade (1204), when the island passed to Venice.',
         '尼基弗鲁斯·福卡斯收复后之克里特，为驻汉达克斯之将军（后为都督与督军）所辖之军区，经修士“悔改者”尼孔等传教士重新基督教化，至第四次十字军后之瓜分（1204年）岛屿归威尼斯。')]:
    ADM.append(d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, native_polity_id=nat, present_day_codes=cc,
                                    wikidata=q, certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep, source=W))

# ------------------------------------------------------------------ 11. records (exclusions.csv; D4 a, D6 a; C053, C054, C055; Ibn Qurhub, Aversa)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Duchy of Sorrento', '索伦托公国', 839, 1078, 'circa', '', 'i5_v1', NAP, W,
         'Tested (S258, screening C054): a Neapolitan fief from the 7th century whose dukes "remained under formal Neapolitan suzerainty for most of its existence" (enwiki); it fought in Naples\' wars (Ostia, 849; Amalfi, 897), was independent only from Pandulf IV\'s occupation of Naples (1027) until Guaimar IV annexed it (by 1040) and gave it to his brother Guy, and disappeared with Salerno (1078). Its rulers held office under Naples (I5 V1); the brief independence has no known succession of its own.',
         '已检验（S258，筛选C054）：7世纪起为那不勒斯之封地，其公爵“存续期间大部分时间处于那不勒斯正式宗主权下”（英文维基）；参与那不勒斯之战争（奥斯蒂亚，849年；阿马尔菲，897年），仅自潘杜尔夫四世占据那不勒斯（1027年）至瓜伊马尔四世吞并（1040年前）期间独立，后者以之授其弟居伊，随萨莱诺一并消失（1078年）。其统治者受职于那不勒斯（I5 V1）；短暂之独立期无可考之自身继承。'),
        ('Arabs of Taranto (840–880)', '塔兰托之阿拉伯人（840—880年）', 840, 880, '', '', 'i4', BAR, W,
         'Tested (S258, screening C055): Muslim forces held Taranto from about 840 until the Byzantine recovery (880) and raided Apulia beside Bari, but no ruler or succession of their own is recorded (I4).',
         '已检验（S258，筛选C055）：约840年起穆斯林据塔兰托，至拜占庭收复（880年），与巴里并侵阿普利亚，然无其自身统治者或继承之记载（I4）。'),
        ('Qaid lordships of Sicily (1044–1091)', '西西里诸卡伊德领地（1044—1091年）', 1044, 1091, '', '', 'defer', ESI, W,
         'Deferred (S258, screening C053; D4 a): the qaids Abdallah ibn Mankut (Trapani, Marsala, Mazara, Sciacca), Ibn al-Hawwas (Agrigento, Castrogiovanni), Ibn al-Maklati and Ibn al-Thumna (Catania, Syracuse), then the Zirid Ayyub (c. 1065–1068), Ibn al-Ba\'ba\'s council at Palermo (1068–1072), Hammud (Castrogiovanni, to 1087) and Ibn Abbad (Syracuse, 1071–1086), each mostly with one ruler. To be tested at the Stage 3 close on the reading the B10 taifa tests set for single-ruler taifas (R3 a). Under D4 b they would be tested now.',
         '暂缓（S258，筛选C053；D4 a）：诸卡伊德阿卜杜拉·本·曼库特（特拉帕尼、马尔萨拉、马扎拉、夏卡）、伊本·哈瓦斯（阿格里真托、卡斯特罗焦瓦尼）、伊本·马克拉提与伊本·苏姆纳（卡塔尼亚、叙拉古），继为齐里王子阿尤布（约1065—1068年）、伊本·巴卜巴主持之巴勒莫议会（1068—1072年）、哈穆德（卡斯特罗焦瓦尼，至1087年）与伊本·阿巴德（叙拉古，1071—1086年），多仅一代统治者。待第三阶段收尾时依B10泰法检验对单一统治者泰法所定之解读检验（R3 a）。依D4 b则即时检验。'),
        ('Rule of Ibn Qurhub in Sicily (913–916)', '伊本·库尔胡卜治下之西西里（913—916年）', 913, 916, '', '', 'i3', ESI, W,
         'Tested (S258, not in the screening): the Sicilian army raised Ibn Qurhub as governor (913) against the Fatimids; he declared for the Abbasid caliph, who recognised him, and raided Calabria and Ifriqiya until his followers handed him over (916). He governed as a caliph\'s governor, not a proclaimed state (I3, the S151 R6 a note).',
         '已检验（S258，筛选外）：西西里军队拥伊本·库尔胡卜为总督（913年）以抗法蒂玛王朝；其转奉阿拔斯哈里发并获承认，侵掠卡拉布里亚与伊夫里基叶，至部下将其交出（916年）。其以哈里发总督身份治理，未宣布建国（I3，S151 R6 a注）。'),
        ('Amalfitan rising of 1088–1089', '1088—1089年阿马尔菲起事', 1088, 1089, '', '', 'i3', AMA, W + ';' + BR_NORM,
         'Tested (S258, D6 a): after Robert Guiscard\'s death the Amalfitans rose against Roger Borsa and acclaimed the former prince Gisulf II of Salerno as doge, whose rule lasted about a year (Britannica). A rising without a proclaimed state of its own for a year (I3).',
         '已检验（S258，D6 a）：罗贝尔·吉斯卡尔卒后，阿马尔菲人起事反抗鲁杰罗·博尔萨，拥前萨莱诺亲王吉苏尔夫二世为总督，其统治约一年（大英百科）。为未满一年、未自立国家之起事（I3）。'),
        ('Amalfitan rising of Marinus Sebastus (1096–c. 1101)', '马里努斯·塞巴斯托斯之阿马尔菲起事（1096—约1101年）', 1096, 1101, '', 'circa', 'i3', AMA, W + ';' + BR_AMALFI,
         'Tested (S258, D6 a): the Amalfitans elected Marinus Sebastus, of the Neapolitan ducal family, as duke against Norman suzerainty (1096), repulsed Bohemond and Roger I and held out until the Normans and Amalfitan nobles deposed him (between 1100 and 1110; the duchy\'s article: put down in 1101). Recorded as a rising against the Norman duke (I3). Under D6 b it would be a third span of P02132.',
         '已检验（S258，D6 a）：阿马尔菲人推举那不勒斯公爵家族之马里努斯·塞巴斯托斯为公爵以抗诺曼宗主权（1096年），击退博希蒙德与罗杰一世，坚守至诺曼人与阿马尔菲贵族将其废黜（1100至1110年间；公国条目谓1101年平定）。记为反抗诺曼公爵之起事（I3）。依D6 b则为P02132之第三时段。'),
        ('County of Aversa (1030–1058)', '阿韦尔萨伯国（1030—1058年）', 1030, 1058, '', '', 'i5_v3', NCA, W + ';' + BR_NORM,
         'Tested (S258, not in the screening): the Norman county granted by Sergius IV of Naples to Rainulf Drengot (1030), held as a fief of Naples, then of Pandulf IV and Guaimar IV (Ranulf\'s investiture, 1038) and confirmed by Henry III (1047); its counts fought their lords\' wars until Richard I took Capua (1058), from which P01420 counts (I5 V3).',
         '已检验（S258，筛选外）：那不勒斯之塞尔吉乌斯四世授赖努尔夫·德伦戈特之诺曼伯国（1030年），先为那不勒斯之封地，继属潘杜尔夫四世与瓜伊马尔四世（1038年授封赖努尔夫），1047年获亨利三世确认；其伯爵为宗主作战，至理查一世取卡普阿（1058年），P01420自此起算（I5 V3）。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-21)
for pid_, name, rel, q, nen, nzh in [
        (NAP, 'Duchy of Naples', 'same', 'Q1051600', 'Snapshots 763–1138 (0.7 to 1.1 thousand km²; date_check: Cliopatria starts in 763, the polity in 840 (A0475), draws no gap for 1027–1029 and ends in 1138, the polity in 1139)', '快照763—1138年（0.07万至0.11万平方公里；date_check：Cliopatria始于763年，本政权始于840年（A0475），未绘1027—1029年之中断，止于1138年，本政权止于1139年）'),
        (SAL, 'Principality of Salerno', 'same', 'Q1065299', 'Snapshots 840–1084 (5.1 to 17.8 thousand km²; date_check: Cliopatria starts in 840 and continues to 1084, the polity 849–1077)', '快照840—1084年（0.51万至1.78万平方公里；date_check：Cliopatria始于840年并延至1084年，本政权为849—1077年）'),
        (CAP, 'Principality of Capua', 'contains', 'Q1280122', 'Snapshots 840–1065 at 0.4–1.2 thousand km² (the city only; the Norman years 1058–1065 belong to P01420; date_check: no gap for 866–871)', '快照840—1065年，0.04万至0.12万平方公里（仅城市；1058—1065年属P01420；date_check：未绘866—871年之中断）'),
        (NCA, 'Principality of Capua', 'contains', 'Q1280122', 'Snapshots 1056–1065 only (0.4 thousand km²); after 1065 the principality is inside "Norman Italy"', '仅快照1056—1065年（0.04万平方公里）；1065年后亲王国并入“Norman Italy”'),
        (BEN, 'Duchy of Benevento', 'contains', 'Q267816', 'Snapshots 990–1084 fall inside the polity\'s years (12.2 to 13.2 thousand km²; date_check: no gap for 1050–1054, continues to 1084); the earlier snapshots are P00260 and P00352', '快照990—1084年在本政权年数内（1.22万至1.32万平方公里；date_check：未绘1050—1054年之中断，延至1084年）；更早之快照属P00260与P00352'),
        (SIC, 'Norman Italy', 'contains', 'Q74011', 'A composite of the Norman lands, 1034–1138 (0.1 to 79.5 thousand km²); the county is the Sicilian part to 1127, with Apulia 1127–1130', '诺曼诸领地之合成图层，1034—1138年（0.01万至7.95万平方公里）；本伯国至1127年为其西西里部分，1127—1130年连同阿普利亚'),
        (CRE, 'Emirate of Crete', 'same', 'Q603771', 'Snapshots 830–960 (5.5 thousand km², smaller than the island; date_check: Cliopatria ends in 960, the polity in 961)', '快照830—960年（0.55万平方公里，小于全岛；date_check：Cliopatria止于960年，本政权止于961年）'),
        (AMA, 'Republic of Amalfi', 'contains', 'Q686312', 'Snapshots 960–1033 only (0.1 thousand km², the city; date_check: the polity runs 839–1073 with a gap 1039–1052)', '仅快照960—1033年（0.01万平方公里，城市；date_check：本政权为839—1073年，1039—1052年中断）'),
        (ESI, 'Emirate of Sicily', 'contains', 'Q1250763', 'Snapshots 850–1093 (1.3 to 22.5 thousand km²); only 960–1053 fall inside the polity (date_check: the Aghlabid and Fatimid governors before 948 are A, the qaid lordships after 1053 deferred)', '快照850—1093年（0.13万至2.25万平方公里）；仅960—1053年在本政权之内（date_check：948年前之阿格拉布与法蒂玛总督为A，1053年后诸卡伊德领地暂缓）'),
        (APU, 'Norman Italy', 'contains', 'Q74011', 'A composite of the Norman lands, 1034–1138 (with Aversa, Capua and Sicily); the duchy is its mainland Hauteville part 1042–1127', '诺曼诸领地之合成图层，1034—1138年（含阿韦尔萨、卡普阿与西西里）；本公国为其1042—1127年之大陆欧特维尔部分')]:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Kamakura shogunate 1221–1274 (no. 5: C B B C B C);
# Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = ('C', 'Limited evidence; a typical small state of its age assumed (G5).', '证据有限；按同期典型小国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
RT = {
  NAP: [CC(g('C', 'A military and landowning city with a fleet; not a merchant centre.', '以军事与地产为本之城市，有舰队；非商业中心。'), g('C', 'Led the Campanian League at Ostia (849).', '率坎帕尼亚同盟战于奥斯蒂亚（849年）。'),
           g('C', 'The Gesta of the bishops of Naples; Greek and Latin learning.', '《那不勒斯主教事迹》；希腊与拉丁学术。'), NT, g('C', 'Hereditary duchy with co-dukes; stable succession.', '世袭公国，设共治公爵；继承稳定。'), ORD),
        CC(g('C', 'Trade with the Saracens beside a landed economy.', '地产经济之外与萨拉森人通商。'), g('C', 'Allied with and then fought the Saracens.', '先与萨拉森人结盟，后与之交战。'),
           g('C', 'A translation centre under Athanasius and his successors.', '阿塔纳西乌斯及其后继者时期为译书中心。'), NT, g('C', 'A bishop-duke after a fratricidal coup.', '兄弟相残政变后之主教兼公爵。'), ORD),
        CC(g('C', 'A modest city economy; inland lands lost to the Lombards.', '城市经济平平；内陆为伦巴第人所蚕食。'), g('C', 'Held the city between Capua and Byzantium; fell to Pandulf IV.', '周旋于卡普阿与拜占庭之间守城；终陷于潘杜尔夫四世。'),
           g('C', 'Duke John III\'s library and the Alexander romance translation.', '约翰三世公爵之藏书与亚历山大传奇之译本。'), NT, g('C', 'Stable dynastic rule.', '王朝统治稳定。'), ORD),
        CC(g('C', 'City sustenance from the hinterland; trade left to foreigners.', '城市仰给于腹地；贸易多由外商经营。'), g('C', 'Relied on Norman mercenaries; kept the city.', '倚诺曼佣兵；保住城市。'),
           g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Co-dukes; homage to Salerno.', '共治公爵；向萨莱诺称臣。'), ORD),
        CC(g('C', 'Siege and famine in 1135–1136.', '1135—1136年之围与饥荒。'), g('C', 'Held out in the long siege, then submitted.', '长期围城中坚守，终降服。'), g('C', 'Ordinary output.', '文化产出一般。'), NT,
           g('D', 'A vassal duke, then rule by the nobles.', '藩属公爵，继而贵族主政。'), g('D', 'Starvation in the siege of 1135–1136.', '1135—1136年围城中之饥馑。'))],
  SAL: [CC(g('C', 'Agrarian Lombard principality with a port.', '有港口之伦巴第农业亲王国。'), g('C', 'Civil war with Benevento; Saracen mercenaries.', '与贝内文托内战；雇萨拉森佣兵。'), g('C', 'The cathedral (845); Lombard law.', '主教座堂（845年）；伦巴第法。'), NT,
           g('D', 'A usurping regent and a blinded prince.', '篡位之摄政与被刺瞎之亲王。'), ORD),
        CC(g('C', 'Port and agriculture; Amalfitan trade nearby.', '港口与农业；邻近阿马尔菲之贸易。'), g('C', 'Fought Capua, Benevento and the Saracens.', '与卡普阿、贝内文托及萨拉森人交战。'), g('B', 'The Chronicon Salernitanum and the beginnings of the medical school.', '《萨莱诺编年史》与医学院之肇始。'), NT,
           g('C', 'Stable princes of the Dauferid line.', '道费里德一系亲王统治稳定。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'No notable campaigns.', '无重要战事。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Foreign princes in quick succession.', '外来亲王相继更迭。'), ORD),
        CC(g('B', 'Salerno a rich port and market; Guaimar IV\'s wide dominions.', '萨莱诺为富庶港市；瓜伊马尔四世疆域广阔。'), g('B', 'Guaimar IV took Capua, Amalfi, Gaeta and Sorrento; overlord of the Normans.', '瓜伊马尔四世取卡普阿、阿马尔菲、加埃塔与索伦托；为诺曼人之宗主。'),
           g('B', 'The Schola Medica Salernitana grew famous.', '萨莱诺医学院声名鹊起。'), g('B', 'Salernitan medicine, the most advanced in Latin Europe.', '萨莱诺医学为拉丁欧洲之最先进者。'), g('B', 'Strong princely rule over several states.', '强有力之亲王兼治数国。'), ORD),
        CC(g('C', 'Lands lost to the Normans.', '领地为诺曼人所蚕食。'), g('D', 'Lost his lands and his city to Guiscard.', '领地与城市尽失于吉斯卡尔。'), g('B', 'The medical school; Alfanus of Salerno.', '医学院；萨莱诺之阿尔法努斯。'), g('B', 'Constantine the African\'s medical translations nearby.', '附近非洲人康斯坦丁之医学译著。'),
           g('C', 'Weak rule under Norman pressure.', '诺曼压力下统治孱弱。'), ORD)],
  CAP: [CC(LTD, g('C', 'Local wars over the county.', '为争伯国之地方战争。'), g('C', 'New Capua founded (856).', '新卡普阿建立（856年）。'), NT, g('D', 'Usurpations and an imperial deposition.', '篡位迭起，并遭皇帝废黜。'), LTD),
        CC(LTD, g('C', 'Civil war; Atenulf I took Benevento.', '内战；阿泰努尔夫一世取贝内文托。'), g('C', 'Erchempert\'s history at Capua.', '埃尔凯姆佩特于卡普阿撰史。'), NT, g('C', 'Princely title from 887 after civil war.', '内战后887年起称亲王。'), LTD),
        CC(g('C', 'Agrarian principality of the Terra di Lavoro and Samnium.', '拉沃罗地区与萨谟奈之农业亲王国。'), g('B', 'The Garigliano (915); Pandulf Ironhead ruled most of the south.', '加里利亚诺之战（915年）；铁头潘杜尔夫统治南意大部。'), g('C', 'The Capuan Placiti, early Italian vernacular (960).', '《卡普阿判词》，早期意大利俗语（960年）。'), NT,
           g('B', 'Co-rule kept the dynasty united for eighty years.', '共治使王朝团结八十年。'), ORD),
        CC(LTD, g('C', 'Pandulf IV took Naples and Gaeta.', '潘杜尔夫四世取那不勒斯与加埃塔。'), g('C', 'Montecassino under strain.', '蒙特卡西诺处境艰难。'), NT, g('D', 'Murders and imperial depositions.', '弑立频仍，皇帝屡行废黜。'), LTD),
        CC(LTD, g('C', 'Held under Salerno.', '处萨莱诺治下。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Ruled by the Salernitan prince.', '由萨莱诺亲王统治。'), LTD),
        CC(LTD, g('D', 'Squeezed by the Normans of Aversa.', '受阿韦尔萨诺曼人挤压。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Weak princes.', '亲王孱弱。'), LTD)],
  BEN: [CC(LTD, g('C', 'Held the city between empires.', '于诸帝国之间保城。'), g('C', 'The Annales Beneventani; Beneventan script.', '《贝内文托年代记》；贝内文托书体。'), NT, g('C', 'Princes with a commune (1015).', '亲王与公社（1015年）并存。'), LTD),
        CC(LTD, g('D', 'Lost ground to the Normans.', '失地于诺曼人。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Papal vassals.', '教宗藩属。'), LTD)],
  NCA: [CC(LTD, g('B', 'Richard I took Capua and pressed on Rome and Gaeta.', '理查一世取卡普阿，并进逼罗马与加埃塔。'), g('C', 'Montecassino\'s golden age under Desiderius nearby.', '附近德西德里乌斯治下蒙特卡西诺之黄金时代。'), NT,
           g('C', 'Princes and papal protectors.', '亲王兼教宗保护者。'), ORD),
        CC(LTD, g('D', 'Lost Capua to its citizens (1091–1098).', '卡普阿为市民所夺（1091—1098年）。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Dependent on the Hautevilles.', '依附欧特维尔家族。'), LTD),
        CC(LTD, g('C', 'Joined a rising against Roger II.', '参与反抗罗杰二世之叛。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'A vassal prince, then expelled.', '藩属亲王，后被逐。'), LTD),
        CC(LTD, g('C', 'Held Capua with imperial troops.', '倚帝国军队据卡普阿。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Restored by a foreign army.', '借外军复位。'), LTD)],
  SIC: [CC(g('C', 'War economy; Palermo\'s trade kept.', '战时经济；保存巴勒莫之贸易。'), g('B', 'Took Palermo, Catania and the west.', '取巴勒莫、卡塔尼亚与西部。'), g('C', 'Arab, Greek and Latin cultures side by side.', '阿拉伯、希腊与拉丁文化并存。'), g('C', 'Arab irrigation kept in use.', '沿用阿拉伯灌溉。'),
           g('C', 'Vassal county shared with Guiscard.', '与吉斯卡尔分治之藩属伯国。'), g('C', 'Muslims kept their law under terms.', '穆斯林依约保留其法。')),
        CC(g('B', 'Sicilian grain, silk and the Arab fiscal system.', '西西里粮食、丝绸与阿拉伯财税制度。'), g('B', 'Completed the conquest; took Malta.', '完成征服；取马耳他。'), g('B', 'Greek monasteries and Arab learning patronised.', '庇护希腊修道院与阿拉伯学术。'), g('B', 'Arab agriculture and the diwan maintained.', '维持阿拉伯农业与迪万。'),
           g('B', 'Trilingual administration; the apostolic legateship (1098).', '三语行政；宗座特使权（1098年）。'), g('B', 'Toleration of Muslims, Greeks and Jews.', '宽容穆斯林、希腊人与犹太人。')),
        CC(g('B', 'Palermo a Mediterranean entrepôt.', '巴勒莫为地中海转口港。'), g('C', 'Calabrian gains; Mahdia expedition failed (1123).', '取卡拉布里亚诸地；远征马赫迪耶失利（1123年）。'), g('B', 'Arab-Norman court culture began at Palermo.', '巴勒莫阿拉伯—诺曼宫廷文化发端。'), g('B', 'Arab agriculture and silk.', '阿拉伯农业与丝绸。'),
           g('B', 'Regency and Greek ministers (Christodoulos).', '摄政与希腊大臣（克里斯托杜洛斯）。'), g('B', 'Toleration continued.', '宽容政策延续。')),
        CC(g('B', 'Sicily with the mainland duchy.', '西西里连同大陆公国。'), g('B', 'Broke the papal league (1128).', '瓦解教宗联盟（1128年）。'), g('B', 'Arab-Norman culture.', '阿拉伯—诺曼文化。'), g('B', 'Arab agriculture and silk.', '阿拉伯农业与丝绸。'),
           g('B', 'Centralised rule over two realms.', '对两地之集权统治。'), g('B', 'Toleration continued.', '宽容政策延续。'))],
  CRE: [CC(g('C', 'Piracy, slaves and farming.', '海盗、奴隶与农业。'), g('B', 'Defeated four Byzantine expeditions; ravaged the Aegean.', '击败拜占庭四次远征；蹂躏爱琴海。'), g('C', 'Little surviving culture.', '文化遗存甚少。'), NT, g('C', 'Hereditary emirate.', '世袭埃米尔国。'), g('D', 'Christian subjects; slave raids.', '基督徒为臣民；掠奴。')),
        CC(g('B', 'A monetary economy with steady coinage and Egyptian trade.', '币制稳定之货币经济与埃及贸易。'), g('B', 'Raided Greece and the islands; beat Himerios.', '侵掠希腊与诸岛；击败希梅里奥斯。'), g('C', 'Chandax a modest cultural centre.', '汉达克斯为一般文化中心。'), g('C', 'Perhaps sugar cane introduced.', '或引入甘蔗。'),
           g('C', 'Hereditary emirate.', '世袭埃米尔国。'), g('D', 'Slave trade from the Aegean raids.', '爱琴海劫掠之奴隶贸易。')),
        CC(g('C', 'Piracy and trade.', '海盗与贸易。'), g('C', 'Beat Gongyles, then fell to Phokas.', '击败贡吉莱斯，后陷于福卡斯。'), g('C', 'Little surviving culture.', '文化遗存甚少。'), NT, g('C', 'Hereditary emirate.', '世袭埃米尔国。'), g('D', 'Massacre and enslavement at the fall.', '城陷时遭屠杀与奴役。'))],
  AMA: [CC(g('B', 'Early trade with the East and North Africa.', '与东方及北非之早期贸易。'), g('C', 'Ostia (849); a war with Sorrento and Naples.', '奥斯蒂亚（849年）；与索伦托及那不勒斯之战。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Elected prefects.', '民选长官。'), ORD),
        CC(g('A', 'Ibn Hawqal\'s most prosperous city of Lombardy; colonies at Constantinople and in Egypt.', '伊本·豪盖勒称其为伦巴第最富之城；于君士坦丁堡与埃及设侨居地。'), g('C', 'A fleet; ruled Salerno briefly.', '有舰队；曾短暂统治萨莱诺。'),
           g('B', 'Bronze doors, the archbishopric (987) and Levantine hospices.', '青铜门、大主教区（987年）与黎凡特之客栈。'), g('B', 'Maritime law and shipbuilding.', '海事法与造船。'), g('C', 'Hereditary dukes with usurpations.', '世袭公爵，间有篡位。'), ORD),
        CC(g('B', 'Trade continued; the Amalfitan hospital at Jerusalem.', '贸易延续；耶路撒冷之阿马尔菲医院。'), g('C', 'Killed Guaimar; little else.', '杀瓜伊马尔；余无可述。'), g('B', 'The Hospital of St John at Jerusalem.', '耶路撒冷圣约翰医院。'), g('B', 'Maritime law and shipbuilding.', '海事法与造船。'),
           g('C', 'Restored dukes, then an infant.', '复位之公爵，继为幼主。'), ORD)],
  BAR: [CC(g('C', 'Slave, wine and pottery trade (Musca).', '奴隶、葡萄酒与陶器贸易（穆斯卡）。'), g('B', 'Held off Louis II for years; tribute from Benevento.', '多年抵御路易二世；令贝内文托纳贡。'), g('C', 'A mosque and palaces; Abu Aaron\'s circle.', '清真寺与宫殿；阿布·阿伦之圈子。'), NT, g('C', 'Emirs with caliphal investiture.', '受哈里发授职之埃米尔。'), g('D', 'Slave raids on the Christian lands.', '劫掠基督徒地区为奴。'))],
  GAE: [CC(g('C', 'Merchant wealth; the Docibilan palace.', '商业财富；多奇比利斯宫殿。'), g('C', 'Allied with the Saracens; fought at the Garigliano.', '与萨拉森人结盟；参与加里利亚诺之战。'), g('C', 'The Codex Caietanus charters.', '《加埃塔法典》特许状。'), NT, g('C', 'Hereditary hypati with co-rule.', '世袭执政官，行共治。'), ORD),
        CC(g('C', 'Trade with Pavia and Constantinople.', '与帕维亚及君士坦丁堡之贸易。'), g('C', 'No notable campaigns.', '无重要战事。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Partitions weakened ducal power.', '分封削弱公爵权力。'), ORD),
        CC(LTD, g('C', 'Subjugated by Capua twice.', '两度为卡普阿所制。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'An elected count as duke.', '推选之伯爵为公爵。'), LTD),
        CC(g('C', 'Trade and piracy; Jewish crafts.', '贸易与海盗；犹太人手工业。'), g('C', 'Raids on Genoa; little else.', '袭扰热那亚；余无可述。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Consuls beside the duke (1123).', '公爵之外设执政官（1123年）。'), ORD),
        CC(g('C', 'Trade and piracy.', '贸易与海盗。'), g('C', 'A failed raid on Genoa.', '袭扰热那亚失利。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'A vassal duke.', '藩属公爵。'), ORD)],
  ESI: [CC(g('B', 'Palermo a rich port; new crops and irrigation.', '巴勒莫为富港；新作物与灌溉。'), g('B', 'Took Taormina and Rometta; raided Calabria.', '取陶尔米纳与罗梅塔；侵掠卡拉布里亚。'), g('B', 'Palermo\'s mosques and learning (Ibn Hawqal).', '巴勒莫之清真寺与学术（伊本·豪盖勒）。'), g('B', 'Irrigation, citrus, sugar cane and cotton.', '灌溉、柑橘、甘蔗与棉花。'),
           g('C', 'Governors confirmed by the caliph.', '由哈里发确认之总督。'), g('C', 'Sunni–Shia tension; incastellamento.', '逊尼—什叶对立；筑城集居。')),
        CC(g('B', 'A Mediterranean trade hub with Amalfi and Ifriqiya.', '与阿马尔菲及伊夫里基叶之地中海贸易枢纽。'), g('A', 'Destroyed Otto II\'s army at Stilo (982).', '于斯蒂洛歼灭奥托二世之军（982年）。'), g('B', 'Palermo\'s scholars and poets.', '巴勒莫之学者与诗人。'), g('B', 'Irrigation, citrus, sugar cane and cotton.', '灌溉、柑橘、甘蔗与棉花。'),
           g('B', 'Hereditary emirs with a working diwan.', '世袭埃米尔，迪万运作有序。'), ORD),
        CC(g('B', 'Prosperous trade and agriculture.', '贸易与农业繁荣。'), g('C', 'Raids on Calabria; dynastic wars.', '侵掠卡拉布里亚；王朝内战。'), g('B', 'Arabic poetry of Sicily.', '西西里之阿拉伯诗歌。'), g('B', 'Irrigation, citrus, sugar cane and cotton.', '灌溉、柑橘、甘蔗与棉花。'),
           g('D', 'Palace revolts and foreign alliances.', '宫廷叛乱与外援之争。'), ORD),
        CC(g('C', 'Trade disrupted by war.', '战争扰乱贸易。'), g('D', 'Lost the east to Maniakes for a time; fragmented.', '东部一度失于马尼亚克斯；分崩离析。'), g('C', 'Ordinary output.', '文化产出一般。'), g('B', 'Irrigation and new crops kept.', '保存灌溉与新作物。'),
           g('D', 'The island split among the qaids.', '全岛为诸卡伊德所分。'), ORD)],
  APU: [CC(LTD, g('B', 'Conquered much of Byzantine Apulia.', '征服拜占庭阿普利亚大部。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Counts elected by the barons under Guaimar.', '瓜伊马尔宗主下由男爵推选之伯爵。'), g('D', 'Plunder and ransom of the countryside.', '劫掠乡村，勒索赎金。')),
        CC(g('C', 'Plunder giving way to lordship.', '由劫掠转为领主统治。'), g('B', 'Routed the papal and Lombard army at Civitate (1053); conquered Calabria.', '于奇维塔特击溃教宗与伦巴第联军（1053年）；征服卡拉布里亚。'), g('C', 'Ordinary output.', '文化产出一般。'), NT,
           g('C', 'Counts first among the barons.', '伯爵为诸男爵之首。'), g('D', 'Harsh conquest of Calabria.', '对卡拉布里亚之严酷征服。')),
        CC(g('B', 'Bari, Amalfi and Salerno under the duke.', '巴里、阿马尔菲与萨莱诺归公爵。'), g('A', 'Took Bari and Salerno, defeated Byzantium at Dyrrhachium (1081) and sacked Rome (1084).', '取巴里与萨莱诺，于都拉基乌姆败拜占庭（1081年），劫掠罗马（1084年）。'),
           g('B', 'Salerno cathedral and the medical school.', '萨莱诺主教座堂与医学院。'), g('C', 'Norman castles; otherwise standard techniques.', '诺曼城堡；余皆通行技术。'), g('B', 'A duke over unruly barons, papal vassal.', '统驭桀骜男爵之公爵，教宗封臣。'), ORD),
        CC(g('C', 'Ducal revenues dwindled.', '公爵收入日减。'), g('C', 'Bohemond\'s revolt; little else.', '博希蒙德之叛；余无可述。'), g('B', 'Salerno\'s medical school flourished.', '萨莱诺医学院繁荣。'), NT,
           g('D', 'Ducal authority disintegrated (Britannica).', '公爵权威瓦解（大英百科）。'), ORD)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', ADM, '| unions', UN)
