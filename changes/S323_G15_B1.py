"""S323 — S3-G15-B1: the ancient and medieval Horn to c. 1550 — Dʿmt (P00073), the Kingdom of Aksum (P00152), the Zagwe dynasty (P00527),
the Sultanate of Shewa (P00369), the Sultanate of Ifat (P00604), the Adal Sultanate (P00701) and the Sultanate of Dahlak (P00485) re-dated where
needed, re-phased and their ruler lists checked; the tests of S322 C011 (Damot), C012 (the Muslim sultanates of the south) and C013 (the Dankali
sultanate) recorded; the African coast of the Ottoman Habesh eyalet as an administration (W10). Standards v1.62.
Every ruler row checked against the English Wikipedia ("Dʿmt", "List of kings of Axum", "Kingdom of Aksum", "Zagwe dynasty", "Sultanate of
Shewa", "Sultanate of Ifat", "Adal Sultanate", "Walashma dynasty", "Sultanate of Dahlak") and an independent list or reference: Munro-Hay,
Aksum: An African Civilisation of Late Antiquity (1991; its chronological chart) for Aksum; Britannica "Zagwe dynasty" and EBSCO Research
Starters for the Zagwe; Britannica "Ifat" and "Adal", Chekroun and Hirsch, "The Sultanates of Medieval Ethiopia" (Brill 2020; HAL preprint,
search extracts) and Chekroun 2020 for the Walashma; Cerulli's Chronicle of Shewa as reported by Taddesse Tamrat (in enwiki) for Shewa, a
single tradition (certainty kept at disputed/probable, standards §10). WorldStatesmen has no list for these polities (Ethiopia.html and
Eritrea.html read 2026-11-30). Cliopatria v0.21 ("Kingdom of Axum", "Zagwe Dynasty", "Ifat Sultanate", "Adal Sultanate").
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk rows, an administration and ratings
(rubric v2.1). No flags (§7c: none attested as a state flag; the "flag of Adal" in enwiki is the combined banners of Imam Ahmad's army).
PROPOSED 2026-11-30 (S323). Report notes/sessions/2026-11-30-S323-G15-B1.md. Templates: changes/S315_G14_B1.py, changes/S321_G14_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of Aksum: 'a' c. 100 kept (Zoskales of the Periplus, placed c. 100 in Munro-Hay's chart, and Ptolemy c. 150) | 'b' c. 50 (the
     Periplus dated to the mid-1st century, as enwiki: "founded in the 1st century"; Cliopatria starts −50).
  D2 The start of the Sultanate of Shewa: 'a' c. 1180, tier B: the 896 date is one retrospective entry of the Chronicle of Shewa (Dikr
     at-tawarikh, manuscript of 1863), which has only isolated entries before Malasma'i (d. 1183); Haboba (896–928, a Harari tradition) and Queen
     Badit (d. 1063) not entered; traditional (nominal) start 896 | 'b' keep 896 (the chronicle's date) with Haboba and Badit.
  D3 The start of Dahlak: 'a' c. 1090: the first sultan attested is Mubarak, whose stele gives his death in 1093 | 'b' keep 1061 (the sons of
     Najah fled to the islands in 1061; no ruler of Dahlak named then).
  D4 Ifat after 1332: 'a' one polity to 1403: Amda Seyon and his successors chose the sultans among the Walashma (investiture under the Rus model,
     S30, v1.21) while Ifat kept its army and made its own wars (Haqq ad-Din II's twenty battles, Sa'ad ad-Din II's raids) | 'b' ends 1332
     (Jamal ad-Din I installed by the emperor, V1).
  D5 Adal's emirs 1471–1559: 'a' a dual-rule phase (gov.mon.dual): Laday Usman, Garad Abun, Imam Ahmad and Nur ibn Mujahid as effective rulers
     beside the Walashma sultans | 'b' gov.mon throughout, the emirs not entered as rulers.
  D6 The tests: 'a' recorded now: Damot `i4` (X1415), Hadiya `i5_v1` (X1416), Bale, Dawaro, Arababni and Dara `i4` (X1417), the Dankali
     sultanate `i4` (X1418); Fatagar and Sharkha stay under X1407 (provinces) | 'b' Damot and Hadiya deferred to the Stage 3 close.
Run from the repo root:  python changes/S323_G15_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S323')
DATE = '2026-11-30'
W, CLIO = 'enwiki', 'cliopatria'
DMT, AKS, ZAG, SHE, IFA, ADA, DAH = 'P00073', 'P00152', 'P00527', 'P00369', 'P00604', 'P00701', 'P00485'
ETH, AUS, OTT, POR, UMA = 'P00602', 'P00808', 'P00621', 'P00528', 'P00286'
TAG = ('S3-G15-B1 (S323): ', 'S3-G15-B1（S323）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    AXW=('enwiki_aksum_g15b1', 'English Wikipedia, "Kingdom of Aksum", "List of kings of Axum", "Ezana of Axum", "Endybis", "Aphilas", "Aksumite currency", '
         '"Gudit", "Dʿmt" (read through the API in the built-in browser, S323)', 'https://en.wikipedia.org/wiki/Kingdom_of_Aksum',
         'Dʿmt: Ethio-Sabaean kingdom of Eritrea and northern Tigray, a hypothesis of the end of the 8th to the 6th century BC, the culture 800/700–400 BC; '
         'four rulers c. 700–650 BC (Wʿrn Ḥywt, contemporary of Karib\'il Watar; Rdʿm; Ṣrʿn Rbḥ, "mkrb of DʿMT and SBʾ"; Ṣrʿn Lmn, contemporary of '
         'Sumuhu\'alay); titles mlk and mkrb; Yeha temple and palace; collapse with fire at Yeha; Proto-Aksumite polity by the 4th century BC. Aksum: '
         'polity arose 150 BCE–150 CE; Zoskales in the Periplus (mid-1st century); GDRT c. 200 allied with Alhan Nahfan of Saba, controlled western Yemen '
         'until pushed back (c. 230); ʿDBH; DTWNS and ZQRNS; Sembrouthes (Dekemhare, 24th year, "king of kings"); Endybis c. 295–310 (first coins; '
         'article: 270–310); Aphilas c. 310–early 320s; Ousanas early 320s–mid 340s; Wazeba late 330s; Ezana mid 340s–380 (list) or 320s–c. 360 '
         '(article), coins and inscriptions Christian around 340, the Constantius letter 356/57 to "Aizanas and Sazanas"; Ouazebas late 4th c.; Eon '
         'first third of the 5th c.; MHDYS c. 430; Ebana middle third of the 5th c.; Nezana later 5th c.; Ousas early 6th c.; Kaleb 510s–late 530s '
         '(article 514–542), conquest of Himyar 525, largest extent; Alla Amidas late 530s–550s; Gabra Masqal 534–548 (traditional); Wazena 550s–560s; '
         'Wʿzb 6th c.; Israel c. 550 or 570s; Gersem c. 580; Ioel 590s–c. 600; Hataz c. 590 or c. 620; Armah late 6th/early 7th c.; Najashi 614–630; '
         'later kings by traditional dates (1922 list) to Dil Na\'od 905–915; the expedition of Alqama ibn Mujazziz (630); coinage ended early 7th c.; '
         'Beja (Zanafaj) overran the Eritrean plateau at the end of the 7th c.; capital moved inland to Kubar (Ya\'qubi, 872); Gudit c. 960, Ibn Hawqal '
         '(c. 980) on a queen ruling thirty years; two inscribed kings Dabra Ferem and Hasani Dan\'el (early 10th c.) not on the lists.'),
    AXI=('munro_hay_aksum_g15b1', 'Stuart Munro-Hay, Aksum: An African Civilisation of Late Antiquity (Edinburgh 1991), chronological chart (online edition, '
         'livingston.org); CoinWeek, "The Coinage of Aksum" (search extracts and page, S323)',
         'https://www.livingston.org/cms/lib4/NJ01000562/Centricity/Domain/602/aksum.pdf',
         'Independent: Period 1, early Aksum to Gadarat (c. 100 Zoskales, c. 150 Ptolemy); Period 2, Gadarat to Endubis (c. 200 GDRT and BYGT; c. 230 '
         '`DBH, GRMT, Sembrouthes; c. 260 DTWNS and ZQRNS); Period 3, Endubis to Ezana before his conversion, c. 270–c. 330 (coinage begins c. 270; '
         'Aphilas, Wazeba, Ousanas, Ezana c. 300); Period 4, Ezana as a Christian to Kaleb, c. 330–c. 520 (MHDYS, Ouazebas c. 350; Eon, Ebana, Nezana '
         'c. 400; Ousas c. 500); Period 5, Kaleb to the end of the coinage, c. 515 to the early 7th century (Alla Amidas, Wazena, Wʿzb, Ioel; c. 575 '
         'Persians in Yemen, Hataz, Israel; c. 600 Gersem; c. 614 Armah; c. 619 end of Aksum as capital); after the coinage c. 630 death of Ashama ibn '
         'Abjar. CoinWeek: Endubis c. 270–300 the first to mint; decline of workmanship under Alla Amidas, Israel and Gersem.'),
    ZGW=('enwiki_zagwe_g15b1', 'English Wikipedia, "Zagwe dynasty", "Gebre Meskel Lalibela", "Yekuno Amlak", "Kingdom of Damot" (built-in browser, S323)',
         'https://en.wikipedia.org/wiki/Zagwe_dynasty',
         'Zagwe c. 1137–1270 (other theories c. 930); short list of 5 kings (c. 1179–1270), long list of 11 (Conti Rossini; c. 916–1270, the 1922 list), '
         'longer list of 16; Conti Rossini prefers the short chronology (letter to Patriarch John V before 1150); Lalibela\'s land grants of 1204 and '
         '1225 (negus, hasani); king Tantawedem\'s 12th-century grant; agnatic seniority; the last king "Za-Ilmaknun", probably Yetbarak (Taddesse '
         'Tamrat), killed by Yekuno Amlak at the Battle of Ansata (1270); defeated by Damot under Zena Petros.'),
    ZGI=('zagwe_independent_g15b1', 'Encyclopaedia Britannica, "Zagwe dynasty"; EBSCO Research Starters, "Lalibela Founds the Christian Capital of Ethiopia" '
         '(search extracts, S323)', 'https://www.britannica.com/topic/Zagwe-dynasty',
         'Independent: 12th- and 13th-century Agau kings from Bugna who moved the capital to Roha (Lalibela); Lalibela ruled at the beginning of the 13th '
         'century; Yekuno Amlak\'s rebellion in Shewa drove out and murdered Yitbarek (Britannica). EBSCO: Mara Tekle Haimanot r. 1137–1152; '
         'Na\'akuto La\'ab r. c. 1221–1260; Yitbarek r. 1260–1268.'),
    SHW=('enwiki_shewa_g15b1', 'English Wikipedia, "Sultanate of Shewa" (← Sultanate of Showa, Makhzumi dynasty) (built-in browser, S323)',
         'https://en.wikipedia.org/wiki/Sultanate_of_Shewa',
         'The 896 (AH 283) date is a single retrospective entry near the end of the Dikr at-tawarikh (Chronicle of Shewa), identified by Cerulli 1936 and '
         'published 1941, surviving in a manuscript dated 1863; Cerulli: the dating "what tradition held"; isolated entries for the death of Queen Badit '
         '(1063), the conversion of Gbbah (1108) and the death (not accession) of Sultan Malasma\'i (1183); Taddesse Tamrat: Muslims long protected '
         'subjects of pagan or Christian kings, Badit\'s death the first verifiable tradition; sultans Malasma\'i (d. 1183), Husein 1183–1193, Abdallah '
         '1193–1235, Mahamed 1235–1239, Malzarrah 1239–1252, Ganah 1252–1262, Giram-Gazi 1262–1263, Dilmarrah 1263–1278 (deposed by Dil-Gamis, restored '
         'July 1278 and deposed by August), Dil-Gamis 1269–1283, Abdallah 1279; Damot made Shewa pay tribute in the 13th century; in 1285 the Walashma of '
         'Ifat deposed the Makhzumi; Walale the capital; a 2020 study proposes smaller autonomous entities; drought 1272.'),
    IFW=('enwiki_ifat_adal_g15b1', 'English Wikipedia, "Sultanate of Ifat", "Adal Sultanate", "Walashma dynasty", "Ethiopian–Adal War", "Battle of Shimbra '
         'Kure", "Battle of Wayna Daga", "Battle of Gomit", "Habesh Eyalet" (built-in browser, S323)', 'https://en.wikipedia.org/wiki/Adal_Sultanate',
         'Ifat: Ibn Sa\'id the earliest account; Umar Walasma died c. 1275 (Maqrizi); Shewa conquered 1285, Hubat, Zeila and Adal 1288; al-Umari: 20,000 '
         'soldiers and 15,000 horsemen, seven towns, centre Walalah; Haqq ad-Din I\'s war (1320s), Sabr ad-Din I\'s rising of 1332 crushed by Amda Seyon, '
         'who installed his brother Jamal ad-Din I; Sayfa Arad (Newaya Krestos) installed Ahmad Harb Arad; Haqq ad-Din II moved to Zeila, over twenty '
         'battles to 1370, died 1376; Sa\'ad ad-Din II 1376–1403, killed at Zeila (1403 or 1410). Adal: Sabr ad-Din III returned 1415 and proclaimed '
         'himself king of Adal, capital Dakkar; sultans to Badlay, killed at Gomit (1445); Muhammad ibn Badlay paid tribute to Baeda Maryam; Emir Laday '
         'Usman of Harar seized power at Dakkar (1471), leaving the sultan a ceremonial position; Mahfuz killed 1517; five sultans in two years after '
         '1518; Garad Abun 1518–1525; Abu Bakr moved the capital to Harar (1520) and killed Abun (1525); Imam Ahmad killed Abu Bakr and made Umar Din his '
         'puppet; Shimbra Kure (1529), conquest of Abyssinia to Wayna Daga (21 February 1543); Nur ibn Mujahid emir of Harar and de facto ruler from 1550, '
         'killed Gelawdewos at Fatagar (1559) while Barakat, the last Walashma sultan, fell defending Harar; Uthman 1567–1569; Talha 1569–1571; Nasir '
         '1571–1572; Muhammad ibn Nasir 1572–1576; Mansur 1576–1577; Imam Muhammad Gasa moved to Aussa (1577). Habesh eyalet formed 1557 (Massawa, '
         'Suakin, Zeila).'),
    MSI=('ethiopian_sultanates_independent_g15b1', 'Encyclopaedia Britannica, "Ifat" and "Adal"; A. Chekroun and B. Hirsch, "The Sultanates of Medieval '
         'Ethiopia", in S. Kelly (ed.), A Companion to Medieval Ethiopia and Eritrea (Brill 2020), HAL preprint halshs-02505420; A. Chekroun, "Entre Arabie '
         'et Éthiopie chrétienne: le sultan walasmaʿ Saʿd al-Dīn et ses fils", Médiévales 79 (2020) (search extracts, S323)',
         'https://www.britannica.com/place/Ifat',
         'Independent: Ifat "flourished in central Ethiopia from 1285 to 1415"; its sultan Hakk ad-Din, warring against Amda Tseyon, conquered in 1328, '
         'Ifat made tributary; "continually in revolt" until Yeshaq I (Britannica "Ifat"); Adal c. 1300–c. 1575, Ahmad Gran (Britannica "Adal"); '
         'Sabr ad-Din reigned 1415 to 1421/22 per the History of the Walasma, the centre moved east to Adal under him (Chekroun 2020); the sultanates of '
         'Ifat, Dawaro, Hadiya, Bale, Sharkha, Arababni and Dara described by al-Umari (Chekroun and Hirsch 2020).'),
    DHW=('enwiki_dahlak_g15b1', 'English Wikipedia, "Sultanate of Dahlak", "Dahlak Archipelago", "Dahlak Kebir" (built-in browser, S323)',
         'https://en.wikipedia.org/wiki/Sultanate_of_Dahlak',
         'First attested 1093 (stele of Sultan Mubarak); his dynasty to 1230/1249; minted coins after Mubarak; monopoly of Medri Bahri\'s external trade '
         'and the Egypt–India transit; Massawa under a na\'ib from the 12th century; Ibn Sa\'id: independent of the Rasulids; mid-13th-century loss of the '
         'trade monopoly to Zeila; Zara Yaqob pillaged Massawa and Dahlak 1464–65; a Tahirid vassal by 1513; Portuguese attacks 1517 and 1520; Sultan '
         'Ahmad paid the Portuguese 3,000 pardaos a year by 1526, joined Adal and received Arkiko, died 24 February 1540; the Portuguese destroyed Dahlak '
         '1541; Ottoman occupation 1557 (Habesh eyalet); more than 260 tombstones, cisterns; Umayyads seized the islands in 702.'),
    TSW=('enwiki_ethiopian_south_g15b1', 'English Wikipedia, "Kingdom of Damot", "Hadiya (historical region)" (← Hadiya Sultanate), "Sultanate of Bale", '
         '"Dawaro", "Fatagar", "Sultanate of Arababni", "Sharkha", "Dankali Sultanate" (built-in browser, S323)', 'https://en.wikipedia.org/wiki/Kingdom_of_Damot',
         'Damot: possibly formed in the 10th century, made Shewa tributary in the 13th; kings titled motalami (Motolomi in tradition), seat Maldarede '
         '(hagiography of Tekle Haymanot); conquered by Amda Seyon 1316/7, royal family left in power, title used to the 15th century. Hadiya: first '
         'mentioned in the Kebra Nagast; King Amano refused submission to Amda Seyon; Garad Mahiko deposed in favour of his uncle Bamo with Zara Yaqob\'s '
         'help; Garad Aze under Sarsa Dengel; Sidi Mohammed defeated Susenyos (17th c.). Bale: no hereditary dynasty, its ruler invested by Amda Seyon; '
         'conquered 1332. Dawaro: first mentioned in Amda Seyon\'s chronicle, its governor Haydara joined Sabr ad-Din (1332). Arababni: smallest, '
         'annexed into Fatagar. Sharkha: a province under a governor (Yusuf). Dankali: named by Ibn Sa\'id; its ruler offered help to Baeda Maryam; '
         'kings Kamil and Sahim (1620), Kamil crowned and restored by Susenyos with tribute; Shuhaym ibn Kamil (1647).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
d.add_term('ethnic_groups', source=IFW, id='eth.argobba', en='Argobba', zh='阿尔戈巴', parent='eth.semitic_peoples', level='people')
d.request_wikidata('ethnic_groups', 'eth.argobba', 'Argobba people')
d.add_term('languages', source=IFW, id='lang.argobba', en='Argobba', zh='阿尔戈巴语', parent='lang.semitic', level='language', iso639_3='agj')
d.request_wikidata('languages', 'lang.argobba', 'Argobba language')

SRC = {DMT: ';'.join((W, AXW)), AKS: ';'.join((W, AXW, AXI, CLIO)), ZAG: ';'.join((W, ZGW, ZGI, CLIO)), SHE: ';'.join((W, SHW, MSI)),
       IFA: ';'.join((W, IFW, MSI, CLIO)), ADA: ';'.join((W, IFW, MSI, CLIO)), DAH: ';'.join((W, DHW))}
ALL = [DMT, AKS, ZAG, SHE, IFA, ADA, DAH]


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# rulers outside the new spans or not rulers of the polity (A.3), removed before the spans move
d.delete_ruler('R003248', source=SRC[AKS], reason='S323: Gudit (Esato), the queen who in tradition sacked Aksum (c. 960), was no ruler of Aksum: her realm is recorded '
               '`i4` (X1406, S322), her identity, origin and religion disputed (enwiki "Gudit"); the 1922 list places her 845–885 between Dagajan and Anbasa Wedem')
d.delete_ruler('R006682', source=SRC[SHE], reason='S323 D2 a: Amir Haboba (896–928) is the first ruler of the Harari tradition of Harar\'s emirs, before the span (c. 1180); '
               'the 896 date of the Chronicle of Shewa is a single retrospective entry (traditional start in the span note)')
d.delete_ruler('R006683', source=SRC[SHE], reason='S323 D2 a: Queen Badit (d. 1063), daughter of Maya, an isolated entry of the Chronicle of Shewa (Taddesse Tamrat: the first '
               'verifiable tradition of Muslims in eastern Shewa) a century before the span (c. 1180); not shown to rule the sultanate')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[DMT] = d.rephase(DMT, [
    P(-700, -400, 'Kingdom of Dʿmt', '达厄马特王国',
      'From the first inscriptions of its kings (c. 700 BCE): the temple and palace of Yeha, Sabaean artisans among the elite, kings titled mukarrib of Dʿmt and Saba, until the fire at Yeha and the shrinking of its towns (c. 400 BCE).',
      '自其诸王最早之铭文（约前700年）起：耶哈之神庙与宫殿，精英中之示巴工匠，诸王称达厄马特与示巴之穆卡里布，至耶哈之火与城镇萎缩（约前400年）止。',
      long_=('no turning point inside the kingdom is datable', '王国内部无可纪年之转折'))],
    source=SRC[DMT], reason='S323: one phase (§1a Ph5: tier A, no datable turning point)')
PH[AKS] = d.rephase(AKS, [
    P(100, 200, 'Early Aksum', '早期阿克苏姆',
      'From Zoskales of the Periplus (c. 100): Adulis and the ivory trade, Ptolemy\'s "metropolis of the Axumites", a king of kings over petty kings, until Gadarat\'s entry into South Arabian affairs (c. 200).',
      '自《厄立特里亚海航行记》之佐斯卡勒斯（约100年）起：阿杜利斯与象牙贸易，托勒密所称“阿克苏姆人之都城”，统辖诸小王之万王之王，至加达拉特介入南阿拉伯事务（约200年）止。'),
    P(200, 270, 'Gadarat to Endybis', '自加达拉特至恩迪比斯',
      'From Gadarat\'s alliance with Saba (c. 200): the wars in western Yemen, ʿAzaba, Sembrouthes and Datawnas, the Monumentum Adulitanum, until the first coinage (c. 270).',
      '自加达拉特与示巴结盟（约200年）起：也门西部之战，阿扎巴、森布鲁泰斯与达陶纳斯，阿杜利斯碑，至首铸钱币（约270年）止。'),
    P(270, 340, 'From the first coinage', '自首铸钱币起',
      'From Endybis\'s gold, silver and bronze coinage (c. 270): Aphilas, Wazeba and Ousanas, the great stelae of Aksum, Mani\'s four kingdoms, until Ezana\'s conversion (c. 340).',
      '自恩迪比斯之金、银、铜币（约270年）起：阿菲拉斯、瓦泽巴与乌萨纳斯，阿克苏姆之巨型石碑，摩尼所列四大王国，至埃扎纳改宗（约340年）止。'),
    P(340, 515, 'Christian Aksum to Kaleb', '基督教阿克苏姆至卡莱布',
      'From Ezana\'s conversion (c. 340): Frumentius as bishop, the campaign to the Nile and Atbara, the coin kings of the 5th century, until the accession of Kaleb (c. 515).',
      '自埃扎纳改宗（约340年）起：弗鲁门提乌斯为主教，远征尼罗河与阿特巴拉河，5世纪诸铸币之王，至卡莱布即位（约515年）止。',
      long_=('no turning point between Ezana and Kaleb is datable: the coin kings are placed only by century', '埃扎纳与卡莱布之间无可纪年之转折：诸铸币之王仅能定至世纪')),
    P(515, 630, 'Kaleb and his successors', '卡莱布及其继任者',
      'From the accession of Kaleb (c. 515): the conquest of Himyar (525), Abraha\'s Yemen, the Nine Saints and Yared, the Persian conquest of Yemen (570–575), the last coin kings, until the Muslim expedition against the Abyssinian coast (630).',
      '自卡莱布即位（约515年）起：征服希木叶尔（525年），阿布拉哈之也门，九圣与雅列，波斯征服也门（570—575年），末代铸币之王，至穆斯林远征阿比西尼亚海岸（630年）止。'),
    P(630, 702, 'After the end of the coinage', '钱币终止之后',
      'From the Muslim naval expedition (630): no more coins, the Red Sea trade lost to the Arabs, the Beja on the Eritrean plateau, until the Muslim occupation of the Dahlak islands (702).',
      '自穆斯林海上远征（630年）起：不复铸币，红海贸易失于阿拉伯人，贝扎人入厄立特里亚高原，至穆斯林占领达赫拉克群岛（702年）止。'),
    P(702, 960, 'Inland Aksum to Gudit', '内迁之阿克苏姆至古迪特',
      'From the loss of the islands (702): the court moved south to Kubar, famine and plague in the 9th century, missions south of Angot, until the invasion remembered as Gudit\'s (c. 960).',
      '自失群岛（702年）起：朝廷南迁库巴尔，9世纪之饥荒与疫病，向安戈特以南传教，至传说中古迪特之入侵（约960年）止。',
      long_=('the move to Kubar and the reigns of the traditional lists are not datable', '迁都库巴尔与传统王表之在位均无可纪年'))],
    source=SRC[AKS], reason='S323: re-cut under §1a, following Munro-Hay\'s periods (Ph4)')
PH[ZAG] = d.rephase(ZAG, [
    P(1137, 1181, 'Early Zagwe kings', '扎格维早期诸王',
      'From Mara Takla Haymanot\'s seizure of the throne (c. 1137): the dispute over the abuna with Alexandria, the churches of Yemrehana Krestos, until the accession of Lalibela (c. 1181).',
      '自马拉·塔克拉·海马诺特夺位（约1137年）起：与亚历山大教会关于主教之争，耶姆雷哈纳·克雷斯托斯之教堂，至拉利贝拉即位（约1181年）止。'),
    P(1181, 1221, 'Reign of Lalibela', '拉利贝拉之治',
      'From the accession of Gebre Meskel Lalibela (c. 1181): the rock-hewn churches of Roha, a new Jerusalem, his land grants (1204), until his death (c. 1221).',
      '自格布雷·梅斯克尔·拉利贝拉即位（约1181年）起：罗哈之岩凿教堂，新耶路撒冷，其土地赐予（1204年），至其卒（约1221年）止。'),
    P(1221, 1270, 'Na\'akueto La\'ab and Yetbarak', '纳阿库埃托·拉阿布与耶特巴拉克',
      'From the accession of Na\'akueto La\'ab (c. 1221): defeats by Damot, the rise of the Amhara lords of Shewa, until Yekuno Amlak killed the last king at Ansata (1270).',
      '自纳阿库埃托·拉阿布即位（约1221年）起：败于达莫特，舍瓦阿姆哈拉领主之兴起，至耶库诺·阿姆拉克于安萨塔杀末王（1270年）止。')],
    source=SRC[ZAG], reason='S323: re-cut under §1a (reigns of the short chronology)')
PH[SHE] = d.rephase(SHE, [
    P(1180, 1263, 'Makhzumi sultans at Walalah', '瓦拉拉之马赫祖米苏丹',
      'From the first dated sultan, Malasma\'i (d. 1183): sultans succeeding by the chronicle\'s days, the conversions of the Argobba, tribute to Damot, until Dilmarrah\'s accession (1263).',
      '自首位有年代之苏丹马拉斯马伊（卒于1183年）起：编年史逐日所载之继位，阿尔戈巴人之改宗，向达莫特纳贡，至迪尔马拉即位（1263年）止。'),
    P(1263, 1285, 'Succession wars to Ifat\'s conquest', '继承战争至伊法特之征服',
      'From Dilmarrah\'s accession (1263): Dil-Gamis\'s usurpation (1269), the drought of 1272, the restoration and second deposition of Dilmarrah (1278), the sons of Ganah, until Ifat took Shewa (1285).',
      '自迪尔马拉即位（1263年）起：迪尔加米斯篡位（1269年），1272年旱灾，迪尔马拉复位又遭废（1278年），加纳诸子，至伊法特取舍瓦（1285年）止。')],
    source=SRC[SHE], reason='S323: re-cut under §1a (D2 a)')
PH[IFA] = d.rephase(IFA, [
    P(1275, 1332, 'Walashma sultans of Ifat', '伊法特之瓦拉什马苏丹',
      'From the death of Umar Walasma (c. 1275): the conquest of Shewa (1285) and of Zeila and Adal (1288), Haqq ad-Din I\'s war with Amda Seyon, until Sabr ad-Din I\'s rising (1332).',
      '自欧麦尔·瓦拉斯马卒（约1275年）起：征服舍瓦（1285年）及泽拉与阿达尔（1288年），哈克丁一世与阿姆达·塞永之战，至萨卜尔丁一世起事（1332年）止。'),
    P(1332, 1376, 'Tributary sultans under the Solomonids', '所罗门王朝下之纳贡苏丹',
      'From the defeat of Sabr ad-Din I (1332): sultans of the house installed by the emperors, Ali\'s and Ahmad Harb Arad\'s reigns, Haqq ad-Din II\'s move to Zeila and his twenty battles, until his death (1376).',
      '自萨卜尔丁一世败（1332年）起：皇帝于王室中所立之苏丹，阿里与艾哈迈德·哈尔卜·阿拉德之治，哈克丁二世移驻泽拉及其二十余战，至其卒（1376年）止。'),
    P(1376, 1403, 'Reign of Sa\'ad ad-Din II', '萨阿德丁二世之治',
      'From the accession of Sa\'ad ad-Din II (1376): raids on Hadiya and the Christian frontier, Dawit I\'s invasions, until his death at Zeila (1403).',
      '自萨阿德丁二世即位（1376年）起：袭击哈迪亚与基督教边境，达维特一世之入侵，至其死于泽拉（1403年）止。')],
    source=SRC[IFA], reason='S323: re-cut under §1a (D4 a)')
PH[ADA] = d.rephase(ADA, [
    P(1415, 1445, 'Sons of Sa\'ad ad-Din II', '萨阿德丁二世诸子',
      'From Sabr ad-Din III\'s return from Yemen (1415): Dakkar the capital, the wars of Mansur, Jamal ad-Din II and Badlay with the Solomonic kings, until Badlay\'s death at Gomit (1445).',
      '自萨卜尔丁三世自也门归来（1415年）起：都达卡尔，曼苏尔、贾马鲁丁二世与巴德莱对所罗门诸王之战，至巴德莱死于戈米特（1445年）止。'),
    P(1445, 1471, 'Muhammad ibn Badlay\'s peace', '穆罕默德·伊本·巴德莱之和局',
      'From the defeat at Gomit (1445): Muhammad ibn Badlay\'s yearly tribute to Baeda Maryam and his appeal to the Mamluks, until Emir Laday Usman seized power at Dakkar (1471).',
      '自戈米特之败（1445年）起：穆罕默德·伊本·巴德莱岁贡于贝达·马里亚姆并求援于马穆鲁克，至埃米尔拉戴·奥斯曼夺取达卡尔之权（1471年）止。'),
    P(1471, 1529, 'Emirs beside the sultans', '苏丹身旁之埃米尔',
      'From Laday Usman\'s seizure of power (1471): emirs ruling from a nominal sultan\'s palace, Mahfuz\'s raids, the move to Harar (1520), Garad Abun, Imam Ahmad\'s victory over Abu Bakr, until the invasion of Abyssinia (1529).',
      '自拉戴·奥斯曼夺权（1471年）起：埃米尔于名义苏丹之宫中掌权，马赫福兹之袭掠，迁都哈勒尔（1520年），加拉德·阿本，伊玛目艾哈迈德胜阿布·拜克尔，至入侵阿比西尼亚（1529年）止。'),
    P(1529, 1543, 'Conquest of Abyssinia', '征服阿比西尼亚',
      'From the Battle of Shimbra Kure (1529): Imam Ahmad\'s occupation of Dawaro, Shewa, Amhara and Tigray, Ottoman musketeers, the Portuguese expedition, until his death at Wayna Daga (1543).',
      '自欣布拉·库雷之战（1529年）起：伊玛目艾哈迈德占领达瓦罗、舍瓦、阿姆哈拉与提格雷，奥斯曼火枪兵，葡萄牙远征，至其死于瓦伊纳·达加（1543年）止。'),
    P(1543, 1559, 'From Wayna Daga to Fatagar', '自瓦伊纳·达加至法塔加尔',
      'From the defeat at Wayna Daga (1543): Vizier Abbas\'s last campaign, Nur ibn Mujahid emir of Harar (1550) and its walls, until Gelawdewos fell at Fatagar and Barakat, the last Walashma sultan, at Harar (1559).',
      '自瓦伊纳·达加之败（1543年）起：维齐尔阿巴斯之末次征战，努尔·伊本·穆贾希德为哈勒尔埃米尔（1550年）并筑城墙，至加拉德沃斯战死法塔加尔、末代瓦拉什马苏丹巴拉卡特战死哈勒尔（1559年）止。'),
    P(1559, 1577, 'Emirs of Harar', '哈勒尔之埃米尔',
      'From the end of the Walashma (1559): Nur\'s rule, the Oromo wars and famine, the coups of Uthman, Talha and Nasir, the defeat on the Webi (1576), until Imam Muhammad Gasa moved the capital to Aussa (1577).',
      '自瓦拉什马王朝终结（1559年）起：努尔之治，奥罗莫战争与饥荒，奥斯曼、塔勒哈与纳西尔之政变，韦比河之败（1576年），至伊玛目穆罕默德·加萨迁都奥萨（1577年）止。')],
    source=SRC[ADA], reason='S323: re-cut under §1a (D5 a)')
PH[DAH] = d.rephase(DAH, [
    P(1090, 1249, 'Mubarak\'s line', '穆巴拉克世系',
      'From the first attested sultan, Mubarak (d. 1093): coins, the monopoly of Medri Bahri\'s trade and the Egypt–India transit, Massawa under a na\'ib, until the end of his line (c. 1249).',
      '自首位可考之苏丹穆巴拉克（卒于1093年）起：铸币，垄断梅德里·巴赫里之贸易与埃及—印度过境贸易，马萨瓦由纳伊卜管治，至其世系终结（约1249年）止。',
      long_=('no datable turning point inside the line of Mubarak', '穆巴拉克世系内无可纪年之转折')),
    P(1249, 1464, 'Later sultans of Dahlak', '达赫拉克后期诸苏丹',
      'From the end of Mubarak\'s line (c. 1249): the trade lost to Zeila, independence kept from the Rasulids, contacts with the Mamluks, until Zara Yaqob pillaged Massawa and Dahlak (1464).',
      '自穆巴拉克世系终结（约1249年）起：贸易失于泽拉，对拉苏勒王朝保持独立，与马穆鲁克往来，至扎拉·雅各布劫掠马萨瓦与达赫拉克（1464年）止。',
      long_=('no sultan or turning point of these two centuries is dated', '此二百年间无可纪年之苏丹或转折')),
    P(1464, 1557, 'From Zara Yaqob\'s raid to the Ottomans', '自扎拉·雅各布之劫至奥斯曼',
      'From the pillage of 1464: Tahirid suzerainty (by 1513), Portuguese attacks and tribute (1517–1526), Sultan Ahmad\'s alliance with Adal and Arkiko, the Portuguese destruction (1541), until the Ottoman occupation (1557).',
      '自1464年之劫起：塔希尔王朝宗主权（1513年前），葡萄牙之攻击与贡赋（1517—1526年），苏丹艾哈迈德与阿达尔结盟并得阿尔基科，葡萄牙之毁（1541年），至奥斯曼占领（1557年）止。')],
    source=SRC[DAH], reason='S323: re-cut under §1a (D3 a)')


# ------------------------------------------------------------------ 3. polities and spans
def SP(pid_, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, 1, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


d.set_polity(DMT, source=SRC[DMT], enwiki='Dʿmt', wikidata='Q139315', present_day_codes='ETH;ERI', founder_en='Wʿrn Ḥywt', founder_zh='瓦尔恩·赫尤特')
SP(DMT, -700, -400, CE, CE, DP,
   'The Ethio-Sabaean kingdom of Eritrea and northern Tigray whose kings styled themselves mukarrib of Dʿmt and Saba; Yeha, with its temple to '
   'Almaqah and the Grat Beʿal Gebri palace, was probably its centre, with Hawelti, Melazo, Matara and Kaskase. Four kings are known from '
   'inscriptions of c. 700–650 BCE; the culture is dated c. 800/700–400 BCE by radiocarbon, and enwiki gives the end of the 8th to the 6th century '
   'BCE as a hypothesis. Ends with the fire at Yeha and the shrinking of its towns (by the 4th century BCE a Proto-Aksumite polity had emerged '
   'near Aksum). Not linked to Aksum: whether Dʿmt evolved into it or was one of the states it united is unknown (enwiki). Evidence tier A '
   '(I4 v1.24): first contemporary record c. 700 BCE (the inscriptions of Wʿrn Ḥywt and his successors), within the first half (midpoint 550 BCE).',
   '厄立特里亚与提格雷北部之埃塞俄比亚—示巴王国，其王自称达厄马特与示巴之穆卡里布；耶哈有奉阿尔马卡之神庙与格拉特·贝阿勒·格布里宫，或为其中心，另有哈韦尔提、'
   '梅拉佐、马塔拉与卡斯卡塞。据铭文知约前700—前650年之四王；放射性碳测年定其文化于约前800/700—前400年，英文维基以前8世纪末至前6世纪为假说。以耶哈之火与城镇萎缩'
   '而止（至前4世纪阿克苏姆附近已有原阿克苏姆政体）。不与阿克苏姆相连：达厄马特演变为阿克苏姆抑或为其所统一之诸国之一，尚不可知（英文维基）。证据等级A（I4 v1.24）：'
   '最早同时代记载为约前700年（瓦尔恩·赫尤特及其继任者之铭文），在前半期内（中点前550年）。')

d.set_polity(AKS, source=SRC[AKS], enwiki='Kingdom of Aksum', wikidata='Q139377', present_day_codes='ETH;ERI;YEM;DJI;SDN', founder_en='Zoskales', founder_zh='佐斯卡勒斯')
SP(AKS, 100, 960, CA, CA, DP,
   'The kingdom of Aksum in northern Ethiopia and Eritrea, with the port of Adulis. D1 a: counted from Zoskales, ruler of Aksum and Adulis in the '
   'Periplus of the Erythraean Sea, placed c. 100 in Munro-Hay\'s chronology (the Periplus is now usually dated to the mid-1st century; enwiki: '
   '"founded in the 1st century"; the polity arose between 150 BCE and 150 CE; Cliopatria starts −50). Its kings, "king of kings" over petty '
   'kings, fought in South Arabia from c. 200 (Gadarat), minted gold, silver and bronze from c. 270, became Christian under Ezana (c. 340) and under '
   'Kaleb conquered Himyar (525), held in Abraha\'s time as a tributary viceroyalty until the Persian conquest of Yemen (570–575). The coinage '
   'ended in the early 7th century; the court moved inland to Kubar, and the kingdom ended with the invasion remembered as that of Queen Gudit (c. '
   '960; Ibn Hawqal, c. 980, reports a queen who had killed the king and ruled thirty years); her realm is recorded `i4` (X1406). The kings after '
   'c. 630 are known only from the traditional lists (the dates of the 1922 list). Evidence tier A (I4 v1.24): first contemporary record c. 100 '
   '(the Periplus; Ptolemy), within the first half (midpoint 530).',
   '埃塞俄比亚北部与厄立特里亚之阿克苏姆王国，有阿杜利斯港。D1 a：自佐斯卡勒斯起算，《厄立特里亚海航行记》中阿克苏姆与阿杜利斯之统治者，蒙罗-海之年表定于约100年'
   '（《航行记》今多定于1世纪中叶；英文维基：“建于1世纪”；该政体兴起于前150年至150年间；Cliopatria始于前50年）。其王为统辖诸小王之“万王之王”，约200年起（加达拉特）'
   '征战南阿拉伯，约270年起铸金、银、铜币，埃扎纳时（约340年）改宗基督教，卡莱布时征服希木叶尔（525年），阿布拉哈时为纳贡之总督辖地，至波斯征服也门（570—575年）。'
   '7世纪初钱币终止；朝廷内迁库巴尔，王国以传说中女王古迪特之入侵而终（约960年；伊本·豪卡勒约980年记一女王杀王并统治三十年）；其国记为`i4`（X1406）。约630年后诸王'
   '仅见于传统王表（1922年王表之年代）。证据等级A（I4 v1.24）：最早同时代记载为约100年（《航行记》；托勒密），在前半期内（中点530年）。')

d.set_polity(ZAG, source=SRC[ZAG], enwiki='Zagwe dynasty', wikidata='Q140446', present_day_codes='ETH;ERI')
SP(ZAG, 1137, 1270, CA, XA, DP,
   'The kingdom of the Agaw kings of the Zagwe house, from Lasta with the capital Roha (Lalibela), ruling the highlands of Eritrea, Tigray, Wag, Bete '
   'Amhara and Begemder. Counted from Mara Takla Haymanot\'s seizure of the throne (c. 1137), the short chronology preferred by Conti Rossini (a '
   'king\'s letter to Patriarch John V shortly before 1150 asked for a new abuna who would endorse the dynasty); the long list of eleven kings over '
   '354 years and the longer one of sixteen are traditions. Succession by agnatic seniority (Taddesse Tamrat). Lalibela\'s land grants of 1204 and '
   '1225 and the 12th-century grant of Tantawedem are contemporary. Ends when Yekuno Amlak killed the last king, "Za-Ilmaknun" (probably Yetbarak), '
   'at the Battle of Ansata (1270). Traditional (nominal) start: c. 930 (the long lists, beginning in the 10th century, which Cliopatria follows '
   'with 947). Evidence tier A (I4 v1.24): first contemporary record c. 1150 (the letter to John V of Alexandria), within the first half (midpoint 1204).',
   '扎格维家族之阿高诸王之王国，起于拉斯塔，都罗哈（拉利贝拉），统治厄立特里亚、提格雷、瓦格、贝特·阿姆哈拉与贝格姆德尔高原。自马拉·塔克拉·海马诺特夺位（约1137年）'
   '起算，从孔蒂·罗西尼所主之短年表（约1150年前一国王致牧首约翰五世书，求一位承认新王朝之主教）；十一王历354年之长表与十六王之更长表为传说。兄终弟及（塔德塞·塔姆拉特）。'
   '拉利贝拉1204年与1225年之土地赐予及12世纪坦塔韦德姆之赐予为同时代文献。耶库诺·阿姆拉克于安萨塔之战杀末王“扎-伊尔马克嫩”（或即耶特巴拉克）而止（1270年）。'
   '传统（名义）起始：约930年（始于10世纪之长王表，Cliopatria依之作947年）。证据等级A（I4 v1.24）：最早同时代记载为约1150年（致亚历山大牧首约翰五世书），在前半期内（中点1204年）。')

d.set_polity(SHE, source=SRC[SHE], enwiki='Sultanate of Shewa', wikidata='Q7636800', evidence_tier='B', founder_en='', founder_zh='', present_day_codes='ETH')
SP(SHE, 1180, 1285, CA, CA, DP,
   'The Muslim sultanate of the Makhzumi house in eastern Shewa, with its capital at Walalah (Walale), known almost only from the Chronicle of Shewa '
   '(Dikr at-tawarikh), an Arabic text identified by Cerulli (1936) that survives in a manuscript of 1863. D2 a: counted from the first sultan with a '
   'dated reign, Malasma\'i, whose death the chronicle gives in 1183; before him it has isolated entries only (the death of Queen Badit, 1063; the '
   'conversion of Gbbah, 1108), and Taddesse Tamrat sees the Muslims of the region as protected subjects of pagan or Christian kings until then. '
   'Tributary to Damot in the 13th century (tribute is no failure, I5). From 1263 the sultans fought over the throne (Dilmarrah, Dil-Gamis, the sons '
   'of Ganah); Ifat\'s Walashma deposed the Makhzumi and annexed Shewa (AH 684, 1285/86). A 2020 study proposes a group of smaller autonomous '
   'entities instead of one state (enwiki); kept as one polity, certainty disputed. Traditional (nominal) start: 896 (AH 283, a single retrospective '
   'entry of the chronicle, which Cerulli calls "what tradition held"). Evidence tier B (I4 v1.24): no contemporary written record shown to name the '
   'sultanate or its rulers; the chronicle is known from a 19th-century copy, with al-Maqrizi (c. 1435) for its end.',
   '舍瓦东部马赫祖米家族之穆斯林苏丹国，都瓦拉拉（瓦勒勒），几乎仅见于《舍瓦编年史》（迪克尔·塔瓦里赫），切鲁利于1936年辨识之阿拉伯文献，存于1863年之抄本。D2 a：'
   '自首位有在位年代之苏丹马拉斯马伊起算，编年史记其卒于1183年；此前仅有零星条目（巴迪特女王卒，1063年；格巴之改宗，1108年），塔德塞·塔姆拉特认为此前该地穆斯林为'
   '异教或基督教诸王之受保护臣民。13世纪向达莫特纳贡（纳贡不构成不符，I5）。1263年起诸苏丹争位（迪尔马拉、迪尔加米斯、加纳诸子）；伊法特之瓦拉什马家族废黜马赫祖米'
   '并吞舍瓦（伊斯兰历684年，1285/86年）。2020年一研究认为其为若干较小之自治实体而非一国（英文维基）；仍作一政体，确定性为有争议。传统（名义）起始：896年（伊斯兰历283年，'
   '编年史唯一之追记条目，切鲁利称之为“传统所持”）。证据等级B（I4 v1.24）：无同时代文献可证载及该苏丹国或其君主；编年史仅存19世纪抄本，其终结见马格里齐（约1435年）。')

d.set_polity(IFA, source=SRC[IFA], enwiki='Sultanate of Ifat', wikidata='Q157727', present_day_codes='ETH;DJI;SOM')
SP(IFA, 1275, 1403, CA, CA, DP,
   'The Walashma sultanate of Ifat (Awfat) in eastern Shewa, with Zeila its port, called the Kingdom of Zeila by the Arabs. Counted from the death '
   'of Umar Walasma (c. 1275, al-Maqrizi), whose house had ruled Ifat as a district beside the Makhzumi of Shewa; his son Ali conquered Shewa (1285) '
   'and Zeila, Hubat and Adal (1288). Al-Umari credits it with 20,000 soldiers and 15,000 horsemen. Haqq ad-Din I made war on Amda Seyon; after the '
   'rising of 1332 the emperor installed Sabr ad-Din\'s brother Jamal ad-Din I, and his successors chose the sultans among the Walashma (Britannica: '
   '"made tributary" in 1328). D4 a: the emperor\'s choice among the house is investiture (the Rus model, S30, v1.21), and Ifat kept its army and its '
   'wars ("continually in revolt", Britannica; Haqq ad-Din II fought more than twenty battles to 1370 from Zeila), so it continues. Ends with Sa\'ad '
   'ad-Din II\'s death at Zeila (1403 in Taddesse Tamrat; 1410 if the invasion was Yeshaq\'s; Britannica dates the end to 1415); his sons fled to '
   'Yemen and founded Adal (P00701, restoration_of). Evidence tier A (I4 v1.24): first contemporary record c. 1270 (Ibn Sa\'id on Wafat and its '
   'capital), within the first half (midpoint 1339).',
   '伊法特（阿乌法特）之瓦拉什马苏丹国，位于舍瓦东部，以泽拉为港，阿拉伯人称之为泽拉王国。自欧麦尔·瓦拉斯马卒（约1275年，马格里齐）起算，其家族此前于舍瓦马赫祖米'
   '旁治理伊法特一区；其子阿里征服舍瓦（1285年）及泽拉、胡巴特与阿达尔（1288年）。乌马里称其有兵两万、骑兵一万五千。哈克丁一世与阿姆达·塞永交战；1332年起事后皇帝立'
   '萨卜尔丁之弟贾马鲁丁一世，其后诸帝于瓦拉什马家族中择立苏丹（不列颠百科：1328年“成为纳贡国”）。D4 a：皇帝于王室中择立为册封（罗斯模式，S30，v1.21），伊法特保有'
   '军队与战争（“屡屡反叛”，不列颠百科；哈克丁二世自泽拉至1370年历二十余战），故延续。以萨阿德丁二世死于泽拉而止（塔德塞·塔姆拉特作1403年；若入侵者为耶沙克则为1410年；'
   '不列颠百科定其终于1415年）；其子逃往也门，后建阿达尔（P00701，restoration_of）。证据等级A（I4 v1.24）：最早同时代记载为约1270年（伊本·赛义德记瓦法特及其都城），'
   '在前半期内（中点1339年）。')

d.set_polity(ADA, source=SRC[ADA], enwiki='Adal Sultanate', wikidata='Q2365048', present_day_codes='ETH;SOM;DJI')
SP(ADA, 1415, 1577, XA, XA, PB,
   'The sultanate of Adal on the Harar plateau, founded by the sons of Sa\'ad ad-Din II of Ifat on their return from Yemen (1415; Sabr ad-Din III '
   'proclaimed himself king of Adal), with its capital at Dakkar and from 1520 at Harar; a new polity, not Ifat continued, after twelve years of '
   'Solomonic rule (restoration_of P00604, §3.3 criterion 4). Its sultans fought the Solomonic kings until Badlay fell at Gomit (1445); Muhammad ibn '
   'Badlay paid tribute to Baeda Maryam (I5: tribute is no failure). D5 a: from 1471, when Emir Laday Usman of Harar seized power at Dakkar and left '
   'the sultan a ceremonial position, the emirs and imams ruled beside the Walashma sultans (a dual-rule phase, as the Funj under the Hamaj): '
   'Garad Abun, Imam Ahmad ibn Ibrahim, who made Umar Din his puppet and conquered most of Abyssinia (1529–1543), and Nur ibn Mujahid. With '
   'Barakat\'s death at Harar (1559) the Walashma ended and the emirs of Harar ruled in their own name. Ends when Imam Muhammad Gasa moved the '
   'capital to Aussa (1577; the Imamate of Aussa, P00808); Harar went its own way (B3). Evidence tier A (I4 v1.24): first contemporary record '
   '1415–1430s (al-Maqrizi\'s account, written c. 1435, and the Ethiopian royal chronicles), within the first half (midpoint 1496).',
   '哈勒尔高原之阿达尔苏丹国，由伊法特萨阿德丁二世诸子自也门归来所建（1415年；萨卜尔丁三世自称阿达尔之王），都达卡尔，1520年起都哈勒尔；经所罗门王朝统治十二年后'
   '为新政体，非伊法特之延续（restoration_of P00604，§3.3第4项）。诸苏丹与所罗门诸王交战，至巴德莱死于戈米特（1445年）；穆罕默德·伊本·巴德莱向贝达·马里亚姆纳贡'
   '（I5：纳贡不构成不符）。D5 a：1471年哈勒尔埃米尔拉戴·奥斯曼于达卡尔夺权，仅予苏丹礼仪之位，其后埃米尔与伊玛目于瓦拉什马苏丹之侧掌权（二元统治阶段，如哈马吉治下之丰吉）：'
   '加拉德·阿本，以奥马尔丁为傀儡并征服阿比西尼亚大部之伊玛目艾哈迈德·伊本·易卜拉欣（1529—1543年），及努尔·伊本·穆贾希德。巴拉卡特死于哈勒尔（1559年），瓦拉什马'
   '王朝终，哈勒尔埃米尔以己名统治。伊玛目穆罕默德·加萨迁都奥萨（1577年；奥萨伊玛目国，P00808）而止；哈勒尔自成一体（B3）。证据等级A（I4 v1.24）：最早同时代记载为'
   '1415—1430年代（马格里齐约1435年之记述及埃塞俄比亚王室编年史），在前半期内（中点1496年）。')

d.set_polity(DAH, source=SRC[DAH], enwiki='Sultanate of Dahlak', wikidata='Q7636795', present_day_codes='ERI')
SP(DAH, 1090, 1557, CA, XA, PB,
   'The island sultanate of the Dahlak archipelago off Massawa, a cosmopolitan trading port whose more than 260 tombstones survive at Dahlak Kebir. '
   'D3 a: counted from the first sultan attested, Mubarak, whose stele gives his death in 1093 (the sons of Najah had fled to the islands in 1061, '
   'and the title of 1093 may still be honorific, enwiki); his line ruled to 1230/1249, minted coins, controlled the external trade of Medri Bahri '
   'and the Egypt–India transit and governed Massawa through a na\'ib. Ibn Sa\'id (13th century) and Abu\'l-Fida describe a local Muslim king '
   'independent of the Rasulids. Zara Yaqob pillaged Massawa and Dahlak (1464); by 1513 a Tahirid vassal and by 1526 tributary to the Portuguese '
   '(tribute is no failure, I5); Sultan Ahmad joined Adal and received Arkiko, and the Portuguese destroyed Dahlak (1541). Ends with the Ottoman '
   'occupation (1557, the Habesh eyalet; administration A0740). Evidence tier A (I4 v1.24): first contemporary record 1093 (Mubarak\'s stele), within '
   'the first half (midpoint 1324).',
   '马萨瓦外海达赫拉克群岛之岛屿苏丹国，为国际化之贸易港，大达赫拉克存墓碑逾260方。D3 a：自首位可考之苏丹穆巴拉克起算，其墓碑记其卒于1093年（纳贾赫诸子1061年曾避居'
   '群岛，1093年之称号或仍为尊称，英文维基）；其世系统治至1230/1249年，铸币，掌控梅德里·巴赫里之对外贸易与埃及—印度过境贸易，经纳伊卜治理马萨瓦。伊本·赛义德（13世纪）'
   '与阿布·菲达记有独立于拉苏勒王朝之本地穆斯林王。扎拉·雅各布劫掠马萨瓦与达赫拉克（1464年）；1513年前为塔希尔王朝之附庸，1526年前向葡萄牙纳贡（纳贡不构成不符，I5）；'
   '苏丹艾哈迈德加入阿达尔并得阿尔基科，葡萄牙毁达赫拉克（1541年）。以奥斯曼占领（1557年，哈贝什行省；行政区A0740）而止。证据等级A（I4 v1.24）：最早同时代记载为1093年'
   '（穆巴拉克墓碑），在前半期内（中点1324年）。')

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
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

# --- Dʿmt: the four kings of enwiki "Dʿmt" (inscriptions; no independent list read)
DM = 'title.mukarrib'
add(DMT, 'Wʿrn Ḥywt', '瓦尔恩·赫尤特', -700, -685, DP, 'Mlkn (king); contemporary of the Sabaean mukarrib Karib\'il Watar; consort ʿArky(t)n (enwiki, inscriptions)', '国王（mlkn）；与示巴穆卡里布卡里卜伊勒·瓦塔尔同时；配偶阿尔基特恩（英文维基，铭文）', 'title.king_wang', sp=FL, ep=FL)
add(DMT, 'Rdʿm', '拉达姆', -700, -650, DP, 'Mukarrib and king; consort Smʿt; order after Wʿrn Ḥywt as enwiki (inscriptions of c. 700–650 BCE)', '穆卡里布兼国王；配偶斯玛特；次序依英文维基，在瓦尔恩·赫尤特之后（约前700—前650年之铭文）', DM, sp=FL, ep=FL)
add(DMT, 'Ṣrʿn Rbḥ', '萨兰·拉巴赫', -700, -650, DP, 'Son of Wʿrn Ḥywt; "king Ṣrʿn of the tribe YGʿḎ, mukarrib of Dʿmt and Saba" (enwiki, inscriptions)', '瓦尔恩·赫尤特之子；“YGʿḎ部落之王萨兰，达厄马特与示巴之穆卡里布”（英文维基，铭文）', DM, sp=FL, ep=FL)
add(DMT, 'Ṣrʿn Lmn', '萨兰·拉曼', -670, -650, DP, 'Son of Rbḥ; contemporary of the Sabaean mukarrib Sumuhu\'alay (enwiki, inscriptions)', '拉巴赫之子；与示巴穆卡里布苏穆胡阿莱同时（英文维基，铭文）', DM, sp=FL, ep=FL)

# --- Aksum: enwiki "List of kings of Axum" and "Kingdom of Aksum" against Munro-Hay's chart (1991); title negus (nəgś of the inscriptions)
NG = 'title.negus'
TRAD = ('traditional dates of the 1922 regnal list (enwiki "List of kings of Axum"); no contemporary record', '1922年王表之传统年代（英文维基《阿克苏姆国王列表》）；无同时代记载')
def ax(rid, s, e, cert, en, zh, sp=CA, ep=CA):
    chk(AKS, rid, s, e, cert, en, zh, NG, sp=sp, ep=ep)
add(AKS, 'Zoskales', '佐斯卡勒斯', 100, 100, PB, 'Named in the Periplus of the Erythraean Sea as ruler of the coast from the Moschophagi to Barbaria, Aksum and Adulis (enwiki: mid-1st century); Munro-Hay c. 100; perhaps a ruler of Adulis only', '《厄立特里亚海航行记》称其统治自食犊人地至巴巴利亚之海岸、阿克苏姆与阿杜利斯（英文维基：1世纪中叶）；蒙罗-海作约100年；或仅为阿杜利斯之统治者', NG, sp=FL, ep=FL)
ax('R003221', 200, 230, PB, 'GDRT; "negus of Aksum" on a metal object from eastern Tigray and "king of Ethiopia and the Aksumites" in Sabaean texts; ally of Alhan Nahfan (c. 200), the oldest royal Geʿez inscription (enwiki); Munro-Hay c. 200', '“阿克苏姆之王”（GDRT），见于提格雷东部之金属器及示巴文献；阿勒罕·纳赫凡之盟友（约200年），最早之吉兹文王室铭文（英文维基）；蒙罗-海作约200年', sp=FL, ep=FL)
add(AKS, 'ʿAzaba', '阿扎巴', 230, 230, PB, 'ʿDBH, king of Habashat in South Arabian inscriptions with his son GRMT, first half of the 3rd century (enwiki); Munro-Hay c. 230', 'ʿDBH，南阿拉伯铭文中之哈巴沙特王，与其子GRMT同见，3世纪前半（英文维基）；蒙罗-海作约230年', NG, sp=FL, ep=FL, alt_name_en='ʿDBH', alt_name_zh='阿德赫巴')
ax('R003222', 250, 250, DP, 'Known from one Greek inscription at Dekemhare dated to his 24th year, the first "king of kings" (enwiki c. 250); Munro-Hay c. 230', '仅见于德凯姆哈雷一方希腊文铭文，纪其第24年，首称“万王之王”（英文维基约250年）；蒙罗-海作约230年', sp=FL, ep=FL)
add(AKS, 'Datawnas', '达陶纳斯', 260, 260, DP, 'DTWNS, with his son ZQRNS "kings of Habashat" in an inscription from al-Mis\'al in Yemen, second half of the 3rd century (enwiki); Munro-Hay c. 260', 'DTWNS，与其子ZQRNS见于也门米萨勒之铭文，称“哈巴沙特诸王”，3世纪后半（英文维基）；蒙罗-海作约260年', NG, sp=FL, ep=FL, alt_name_en='DTWNS', alt_name_zh='达陶纳斯')
ax('R003223', 270, 310, PB, 'The first king to mint coins; coins dated c. 295–310 (list), c. 270–310 (enwiki article); Munro-Hay: coinage begins c. 270', '首位铸币之王；钱币定于约295—310年（列表）、约270—310年（英文维基正文）；蒙罗-海：约270年始铸币')
ax('R003224', 310, 320, PB, 'Known from coins only (enwiki c. 310–early 320s); Munro-Hay c. 300', '仅见于钱币（英文维基约310年至320年代初）；蒙罗-海作约300年')
add(AKS, 'Wazeba', '瓦泽巴', 320, 340, DP, 'Known from coins, the first with Geʿez legends; possibly a usurper under Ousanas (enwiki: late 330s); Munro-Hay c. 300, perhaps co-ruler with Ousanas (CoinWeek)', '见于钱币，首用吉兹文铭；或为乌萨纳斯时之篡位者（英文维基：330年代末）；蒙罗-海作约300年，或与乌萨纳斯共治（CoinWeek）', NG, sp=FL, ep=FL)
ax('R003225', 320, 340, PB, 'Ousanas I (Ella Amida); probably the king to whom Aedesius and Frumentius were brought (enwiki: early 320s–mid-340s); Munro-Hay c. 300', '乌萨纳斯一世（埃拉·阿米达）；或即接纳埃德西乌斯与弗鲁门提乌斯之王（英文维基：320年代初至340年代中）；蒙罗-海作约300年')
ax('R003226', 340, 370, PB, 'The first Christian king; coins and inscriptions turn Christian around 340; Constantius II\'s letter of 356/57 to "Aizanas and Sazanas" (enwiki: 320s–c. 360 in the article, mid-340s–380 in the list); Munro-Hay: conversion c. 330', '首位基督徒国王；钱币与铭文约340年转为基督教；君士坦提乌斯二世356/57年致“埃扎纳与萨扎纳”书（英文维基：正文作320年代至约360年，列表作340年代中至380年）；蒙罗-海：约330年改宗')
add(AKS, 'Ouazebas', '瓦泽巴斯', 360, 380, DP, 'Known from coins only, late 4th century (enwiki); Munro-Hay c. 350', '仅见于钱币，4世纪末（英文维基）；蒙罗-海作约350年', NG)
add(AKS, 'Eon', '埃昂', 400, 430, DP, 'Known from coins ("Eon Bisi Anaaph"), the first to style himself king of the land of the Abyssinians; first third of the 5th century (enwiki); Munro-Hay c. 400', '见于钱币（“埃昂·比西·阿纳阿夫”），首称阿比西尼亚人之地之王；5世纪前三分之一（英文维基）；蒙罗-海作约400年', NG)
add(AKS, 'MHDYS', '梅哈德伊斯', 430, 430, DP, 'Known from coins, c. 430 (enwiki); Munro-Hay places him c. 350', '见于钱币，约430年（英文维基）；蒙罗-海定于约350年', NG, sp=FL, ep=FL)
add(AKS, 'Ebana', '埃巴纳', 450, 450, DP, 'Known from coins, middle third of the 5th century (enwiki); Munro-Hay c. 400', '见于钱币，5世纪中三分之一（英文维基）；蒙罗-海作约400年', NG, sp=FL, ep=FL)
add(AKS, 'Nezana', '内扎纳', 480, 480, DP, 'Nezool on his coins, later 5th century (enwiki); Munro-Hay c. 400', '钱币作内佐尔，5世纪后期（英文维基）；蒙罗-海作约400年', NG, sp=FL, ep=FL)
add(AKS, 'Ousas', '乌萨斯', 500, 500, DP, 'Known from coins, early 6th century; perhaps Tazena, father of Kaleb (enwiki); Munro-Hay c. 500', '见于钱币，6世纪初；或即卡莱布之父塔泽纳（英文维基）；蒙罗-海作约500年', NG, sp=FL, ep=FL, alt_name_en='Ousanas II', alt_name_zh='乌萨纳斯二世')
ax('R003227', 515, 540, PB, 'Ella Asbeha; conquered Himyar (525) and set Sumyafa Ashwa on its throne; enwiki 510s–late 530s (list), 514–542 (article); Munro-Hay from c. 515', '埃拉·阿斯贝哈；征服希木叶尔（525年）并立苏米亚法·阿什瓦；英文维基作510年代至530年代末（列表）、514—542年（正文）；蒙罗-海作约515年起')
ax('R003228', 534, 548, DP, 'Son of Kaleb; traditional dates (enwiki list); the composer Yared lived in his reign; not on coins', '卡莱布之子；传统年代（英文维基列表）；作曲家雅列生于其世；未见于钱币')
add(AKS, 'Alla Amidas', '阿拉·阿米达斯', 535, 555, DP, 'Ella Amida IV; the Nine Saints came in his reign (enwiki: late 530s–550s); Munro-Hay: after Kaleb', '埃拉·阿米达四世；九圣于其世来（英文维基：530年代末至550年代）；蒙罗-海：卡莱布之后', NG)
ax('R003229', 550, 569, DP, 'Known from coins only, 550s and 560s (enwiki); Munro-Hay after Alla Amidas', '仅见于钱币，550年代与560年代（英文维基）；蒙罗-海定于阿拉·阿米达斯之后')
add(AKS, 'Waʿzeb', '瓦泽卜', 560, 560, DP, 'Wʿzb, known from coins, 6th century (enwiki); Munro-Hay after Wazena', 'Wʿzb，见于钱币，6世纪（英文维基）；蒙罗-海定于瓦泽纳之后', NG, sp=FL, ep=FL, alt_name_en='Ella Gabaz', alt_name_zh='埃拉·加巴兹')
add(AKS, 'Israel', '以色列', 570, 570, DP, 'Son of Kaleb in the lists; coins c. 550 or 570s (enwiki); Munro-Hay c. 575', '王表作卡莱布之子；钱币约550年或570年代（英文维基）；蒙罗-海作约575年', NG, sp=FL, ep=FL)
ax('R003230', 590, 600, PB, 'Ioel, known from coins, 590s to c. 600 (enwiki); Munro-Hay before c. 575', '约埃尔，见于钱币，590年代至约600年（英文维基）；蒙罗-海定于约575年前')
add(AKS, 'Gersem', '格尔塞姆', 600, 600, DP, 'Known from coins, c. 580 (enwiki); Munro-Hay c. 600', '见于钱币，约580年（英文维基）；蒙罗-海作约600年', NG, sp=FL, ep=FL)
add(AKS, 'Hataz', '哈塔兹', 590, 620, DP, 'Hethasas (Iathlia), known from coins, c. 590 or c. 620 (enwiki); Munro-Hay c. 575', '赫塔萨斯（伊亚特利亚），见于钱币，约590年或约620年（英文维基）；蒙罗-海作约575年', NG)
add(AKS, 'Armah', '阿尔玛', 614, 614, DP, 'Known mainly from coins, late 6th or early 7th century (enwiki); Munro-Hay c. 614, the last coin-issuing king', '主要见于钱币，6世纪末或7世纪初（英文维基）；蒙罗-海作约614年，末位铸币之王', NG, sp=FL, ep=FL)
ax('R003231', 614, 630, PB, 'Ashama ibn Abjar, the Najashi who received the Muslim emigrants (613/615); Munro-Hay: death c. 630', '阿沙玛·伊本·阿布贾尔，即接纳穆斯林移民之纳贾希（613/615年）；蒙罗-海：约630年卒')
for rid, s, e in [('R003232', 623, 633), ('R003233', 633, 648), ('R003234', 648, 656), ('R003235', 656, 677), ('R003236', 677, 696), ('R003237', 696, 720),
                  ('R003238', 720, 725), ('R003239', 725, 741), ('R003240', 741, 762), ('R003241', 762, 775), ('R003242', 775, 780), ('R003243', 780, 790),
                  ('R003244', 790, 820), ('R003245', 820, 825), ('R003246', 825, 845), ('R003247', 845, 845), ('R003249', 885, 905), ('R003250', 905, 915)]:
    extra = {'R003235': ('a contemporary of Heraclius in a Debre Markos manuscript', '德布雷·马科斯抄本称其与希拉克略同时'),
             'R003246': ('the kingdom expanded south in his reign (enwiki)', '其世王国向南扩展（英文维基）'),
             'R003249': ('Anbasa Wedem; said to have succeeded Gudit in one tradition', '安巴萨·韦德姆；一说继古迪特'),
             'R003250': ('most sources make him the last king of Aksum', '多数资料以之为阿克苏姆末王')}.get(rid, ('', ''))
    ax(rid, s, e, DP, TRAD[0] + (('; ' + extra[0]) if extra[0] else ''), TRAD[1] + (('；' + extra[1]) if extra[1] else ''))
add(AKS, 'Dabra Ferem', '达布拉·费雷姆', 920, 920, DP, 'A Christian king named in inscriptions at Aksum as father of Hasani Danʾel, not on the regnal lists; probably early 10th century (enwiki "Zagwe dynasty")', '阿克苏姆铭文所载之基督徒国王，为哈萨尼·丹尼尔之父，不见于王表；约10世纪初（英文维基《扎格维王朝》）', NG, sp=FL, ep=FL)
add(AKS, 'Hasani Danʾel', '哈萨尼·丹尼尔', 920, 920, DP, 'Son of Dabra Ferem; his inscriptions at Aksum record campaigns to Kassala, Welkait and the Maya and his acknowledgement as king at Aksum, where he imprisoned the old king; early 10th century (enwiki)', '达布拉·费雷姆之子；其阿克苏姆铭文记征卡萨拉、韦尔凯特与马亚及其于阿克苏姆受认为王并囚旧王；约10世纪初（英文维基）', NG, sp=FL, ep=FL)

# --- Zagwe: enwiki "Zagwe dynasty" (the legacy dates follow the long list compressed into 1137–1270) against Britannica and EBSCO
LONG = ('on the long list of Conti Rossini; the short list omits him', '见于孔蒂·罗西尼之长表；短表无之')
chk(ZAG, 'R008848', 1137, 1152, DP, 'Founder; seized the throne from the last Aksumite line (tradition); EBSCO r. 1137–1152; the 1922 list 13 years, Conti Rossini 3', '开国之君；据传自阿克苏姆末系夺位；EBSCO作1137—1152年；1922年王表作13年，孔蒂·罗西尼作3年', NG)
chk(ZAG, 'R008849', 1140, 1148, DP, 'Tatadim; ' + LONG[0], '塔塔迪姆；' + LONG[1], NG)
chk(ZAG, 'R008850', 1148, 1156, DP, 'Jan Seyum; ' + LONG[0], '扬·塞尤姆；' + LONG[1], NG)
chk(ZAG, 'R008851', 1156, 1165, DP, 'Germa Seyum; ' + LONG[0], '格尔马·塞尤姆；' + LONG[1], NG)
chk(ZAG, 'R008852', 1165, 1173, DP, 'Builder of the church that bears his name; on both lists (40 years in each); Derat places him in the late 11th or 12th century', '以其名命名之教堂之建造者；见于两表（皆作40年）；德拉定于11世纪末或12世纪', NG)
chk(ZAG, 'R008853', 1173, 1181, DP, 'Kedus Harbe (Gebre Maryam); ' + LONG[0], '凯杜斯·哈尔贝（格布雷·马里亚姆）；' + LONG[1], NG)
chk(ZAG, 'R008854', 1181, 1221, PB, 'Gebre Meskel Lalibela; builder of the rock-hewn churches; land grants dated 1204 and 1225 (enwiki), which may put his death after 1221; Britannica: at the beginning of the 13th century', '格布雷·梅斯克尔·拉利贝拉；岩凿教堂之建造者；其土地赐予署1204与1225年（英文维基），或使其卒年晚于1221年；不列颠百科：13世纪初', NG)
chk(ZAG, 'R008855', 1221, 1261, PB, 'Lalibela\'s nephew; EBSCO r. c. 1221–1260', '拉利贝拉之侄；EBSCO作约1221—1260年', NG)
chk(ZAG, 'R008856', 1261, 1270, PB, 'The last king, killed by Yekuno Amlak at Ansata (1270); probably the "Za-Ilmaknun" of the chronicles (Taddesse Tamrat); Britannica: driven out and murdered', '末王，于安萨塔为耶库诺·阿姆拉克所杀（1270年）；或即编年史之“扎-伊尔马克嫩”（塔德塞·塔姆拉特）；不列颠百科：被逐而遇害', NG)

# --- Shewa: the Chronicle of Shewa as reported in enwiki (Cerulli, Taddesse Tamrat); one tradition (certainty ≤ probable)
SC = ('the Chronicle of Shewa (Cerulli 1941, in enwiki)', '《舍瓦编年史》（切鲁利1941年，见英文维基）')
chk(SHE, 'R006684', '', 1183, PB, 'The chronicle gives his death (not his accession) in 1183; of Gbbah (' + SC[0] + ')', '编年史记其卒（非即位）于1183年；格巴人（' + SC[1] + '）', 'title.sultan', sp=UN, ep=XA)
for rid, s, e, en, zh in [('R006685', 1183, 1193, 'from Gidaya', '出自吉达亚'), ('R006686', 1193, 1235, '', ''), ('R006687', 1235, 1239, 'son of Husein', '侯赛因之子'),
                          ('R006688', 1239, 1252, 'son of Mahamed; married a daughter of Ali of Ifat (1245)', '马哈迈德之子；娶伊法特阿里之女（1245年）'),
                          ('R006689', 1252, 1262, 'his qadi wrote of the fall of the Abbasids (1258)', '其法官记阿拔斯王朝之亡（1258年）'),
                          ('R006690', 1262, 1263, 'son of Ganah; abdicated for his elder brother', '加纳之子；让位于其兄')]:
    chk(SHE, rid, s, e, PB, SC[0] + ((': ' + en) if en else ''), SC[1] + (('：' + zh) if zh else ''), 'title.sultan', sp=XA, ep=XA)
chk(SHE, 'R006691', 1263, 1269, PB, 'Dilmarrah, son of Malzarrah and half-Walashma; deposed by Dil-Gamis; restored in July 1278 (second row) (' + SC[0] + ')', '迪尔马拉，马尔扎拉之子，母为瓦拉什马；为迪尔加米斯所废；1278年7月复位（另行）（' + SC[1] + '）', 'title.sultan', sp=XA, ep=XA)
chk(SHE, 'R006692', 1269, 1283, PB, 'Dil-Gamis; took the old Aksumite style "Dil"; aided Yekuno Amlak (' + SC[0] + ')', '迪尔加米斯；用阿克苏姆旧称“迪尔”；助耶库诺·阿姆拉克（' + SC[1] + '）', 'title.sultan', sp=XA, ep=XA)
add(SHE, 'Dilmarrah', '迪尔马拉', 1278, 1278, PB, 'Second reign: restored in July 1278 with Yekuno Amlak\'s help and deposed again by August (' + SC[0] + ')', '第二次在位：1278年7月借耶库诺·阿姆拉克之助复位，8月前再遭废黜（' + SC[1] + '）', 'title.sultan', sp=XA, ep=XA)
chk(SHE, 'R006693', 1279, 1279, PB, 'Abdallah, son of Ganah; rose for the sons of Ganah against the sultan in 1279 (' + SC[0] + ')', '阿卜杜拉，加纳之子；1279年为加纳诸子起兵反苏丹（' + SC[1] + '）', 'title.sultan', sp=XA, ep=XA, role='rival_claimant')

# --- Ifat: enwiki "Sultanate of Ifat" (al-Maqrizi, Taddesse Tamrat) against Britannica and Chekroun
chk(IFA, 'R010097', '', 1275, PB, 'Umar ibn Dunya-huz, founder of the Walashma; died c. 1275 (al-Maqrizi)', '欧麦尔·伊本·敦亚胡兹，瓦拉什马王朝之祖；约1275年卒（马格里齐）', 'title.sultan', sp=UN)
chk(IFA, 'R010098', 1275, 1299, DP, 'Ali "Baziwi", son of Umar; conquered Shewa (1285) and Zeila, Hubat and Adal (1288) (enwiki); al-Maqrizi has "four or five sons" of Umar, then Sabr ad-Din I to about 1300', '阿里·“巴济维”，欧麦尔之子；征服舍瓦（1285年）及泽拉、胡巴特与阿达尔（1288年）（英文维基）；马格里齐载欧麦尔之“四五子”相继，后为萨卜尔丁一世至约1300年', 'title.sultan')
chk(IFA, 'R010099', '', 1328, PB, 'Haqq ad-Din I; invaded Amhara after the envoy affair and was defeated by Amda Seyon; Britannica: conquered in 1328, Ifat made tributary', '哈克丁一世；因使节事件入侵阿姆哈拉，为阿姆达·塞永所败；不列颠百科：1328年被征服，伊法特成为纳贡国', 'title.sultan', sp=UN)
chk(IFA, 'R010100', 1328, 1332, PB, 'Sabr ad-Din I; his rising of early 1332 was crushed by Amda Seyon, who imprisoned him (enwiki)', '萨卜尔丁一世；1332年初起事，为阿姆达·塞永所平并囚之（英文维基）', 'title.sultan', ep=XA)
chk(IFA, 'R010101', 1332, '', PB, 'Jamal ad-Din I, installed by Amda Seyon in place of his brother (investiture among the house, the Rus model, D4 a); end not recorded', '贾马鲁丁一世，阿姆达·塞永立之以代其兄（于王室中择立为册封，罗斯模式，D4 a）；终年无载', 'title.sultan', sp=XA, ep=UN)
add(IFA, 'Ali ibn Sabr ad-Din', '阿里·伊本·萨卜尔丁', 1344, 1344, DP, 'Rose against Newaya Krestos after Amda Seyon\'s death (1344) and was replaced by his son Ahmad (enwiki); dates not recorded', '阿姆达·塞永卒（1344年）后反纽阿亚·克雷斯托斯，被其子艾哈迈德取代（英文维基）；年代无载', 'title.sultan', sp=FL, ep=FL)
add(IFA, 'Ahmad Harb Arad', '艾哈迈德·哈尔卜·阿拉德', 1344, 1363, DP, 'Ahmad ibn Ali, installed by Sayfa Arad (Newaya Krestos, 1344–1372) and killed in an Ifat rising (enwiki); dates not recorded', '艾哈迈德·伊本·阿里，赛法·阿拉德（纽阿亚·克雷斯托斯，1344—1372年）所立，死于伊法特起事（英文维基）；年代无载', 'title.sultan')
chk(IFA, 'R010102', 1363, 1376, DP, 'Haqq ad-Din II, son of Ahmad; moved the capital to Zeila (or the Harar plateau) and fought the emperor in more than twenty battles to 1370; killed in battle 1376 (al-Maqrizi)', '哈克丁二世，艾哈迈德之子；迁都泽拉（或哈勒尔高原），至1370年与皇帝交战二十余次；1376年战死（马格里齐）', 'title.sultan', ep=XA)
chk(IFA, 'R010103', 1376, 1403, PB, 'Sa\'ad ad-Din II, brother of Haqq ad-Din II; killed at Zeila in 1403 (Taddesse Tamrat) or 1410 (Yeshaq\'s invasion); his sons fled to Yemen', '萨阿德丁二世，哈克丁二世之弟；1403年（塔德塞·塔姆拉特）或1410年（耶沙克入侵）死于泽拉；其子逃往也门', 'title.sultan', sp=XA)

# --- Adal: enwiki "Adal Sultanate" and "Walashma dynasty" against Britannica and Chekroun
for rid, s, e, cert, en, zh, ti, sp, ep in [
        ('R013981', 1415, 1422, PB, 'Sabr ad-Din III, eldest son of Sa\'ad ad-Din II; returned from Yemen and proclaimed himself king of Adal; Chekroun 2020: 1415 to 1421/22', '萨卜尔丁三世，萨阿德丁二世长子；自也门归来，自称阿达尔之王；谢克伦2020年：1415年至1421/22年', 'title.sultan', XA, CA),
        ('R013982', 1422, 1424, PB, 'Mansur ad-Din; captured by Yeshaq I', '曼苏尔丁；为耶沙克一世所擒', 'title.sultan', CA, CA),
        ('R013983', 1424, 1433, PB, 'Jamal ad-Din II; assassinated 1432/1433', '贾马鲁丁二世；1432/1433年遇刺', 'title.sultan', CA, CA),
        ('R013984', 1433, 1445, CT, 'Ahmad Badlay ("Arwe Badlay"); killed at the Battle of Gomit (1445)', '艾哈迈德·巴德莱（“怪物巴德莱”）；死于戈米特之战（1445年）', 'title.sultan', CA, XA),
        ('R013985', 1445, 1472, PB, 'Muhammad ibn Badlay; paid yearly tribute to Baeda Maryam; from 1471 a ceremonial sultan beside Emir Laday Usman', '穆罕默德·伊本·巴德莱；岁贡于贝达·马里亚姆；1471年起为拉戴·奥斯曼身旁之礼仪苏丹', 'title.sultan', XA, CA),
        ('R013986', 1472, 1488, PB, 'Shams ad-Din ibn Muhammad; Dakkar sacked by Eskender (1479)', '沙姆斯丁·伊本·穆罕默德；达卡尔为埃斯肯德尔所劫（1479年）', 'title.sultan', CA, CA),
        ('R013987', 1488, 1518, PB, 'Muhammad ibn Azhar ad-Din; assassinated after the defeat of 1517/1518', '穆罕默德·伊本·阿兹哈尔丁；1517/1518年败后遇刺', 'title.sultan', CA, XA),
        ('R013988', 1520, 1526, DP, 'Abu Bakr ibn Muhammad; moved the capital to Harar (1520), killed Garad Abun (1525), killed by Ahmad ibn Ibrahim (enwiki list: 1525–1526); five sultans reigned in 1518–1520, not named in enwiki', '阿布·拜克尔·伊本·穆罕默德；迁都哈勒尔（1520年），杀加拉德·阿本（1525年），为艾哈迈德·伊本·易卜拉欣所杀（英文维基列表：1525—1526年）；1518—1520年间五苏丹相继，英文维基未列其名', 'title.sultan', CA, CA),
        ('R013989', 1526, 1553, PB, 'Umar Din, son of Muhammad ibn Azhar ad-Din; the puppet of Imam Ahmad at Harar', '奥马尔丁，穆罕默德·伊本·阿兹哈尔丁之子；伊玛目艾哈迈德于哈勒尔所立之傀儡', 'title.sultan', CA, CA),
        ('R013990', 1553, 1555, PB, 'Ali ibn Umar Din', '阿里·伊本·奥马尔丁', 'title.sultan', CA, CA),
        ('R013991', 1555, 1559, CT, 'Barakat ibn Umar Din, the last Walashma sultan; killed defending Harar (1559)', '巴拉卡特·伊本·奥马尔丁，末代瓦拉什马苏丹；守哈勒尔战死（1559年）', 'title.sultan', CA, XA),
        ('R013992', 1559, 1567, CT, 'Nur ibn Mujahid, emir of Harar; ruler in his own name after the Walashma; killed Gelawdewos at Fatagar (1559); died of pestilence 1567 (effective ruler from 1550, separate row)', '努尔·伊本·穆贾希德，哈勒尔埃米尔；瓦拉什马之后以己名统治；于法塔加尔杀加拉德沃斯（1559年）；1567年死于瘟疫（1550年起之实际统治另行）', 'title.emir', XA, XA),
        ('R013993', 1567, 1569, PB, 'Uthman the Abyssinian, a former slave of Nur; overthrown for his peace with the Oromo', '阿比西尼亚人奥斯曼，努尔之旧奴；因与奥罗莫人媾和被推翻', 'title.emir', XA, CA),
        ('R013994', 1569, 1571, PB, 'Talha ibn Abbas, grandson of Garad Abun; overthrown (enwiki list: 1569–1571)', '塔勒哈·伊本·阿巴斯，加拉德·阿本之孙；被推翻（英文维基列表：1569—1571年）', 'title.sultan', CA, CA),
        ('R013995', 1572, 1576, PB, 'Muhammad ibn Nasir, grandson of Uthman; killed after his defeat on the Webi by Sarsa Dengel', '穆罕默德·伊本·纳西尔，奥斯曼之孙；于韦比河为萨尔萨·丹格尔所败后被杀', 'title.sultan', CA, CA),
        ('R013996', 1576, 1577, PB, 'Mansur ibn Muhammad; fought the Oromo and retook Zeila and Aussa (enwiki: amir)', '曼苏尔·伊本·穆罕默德；与奥罗莫人交战，收复泽拉与奥萨（英文维基：埃米尔）', 'title.emir', CA, CA)]:
    chk(ADA, rid, s, e, cert, en, zh, ti, sp=sp, ep=ep)
add(ADA, 'Nasir ibn Uthman', '纳西尔·伊本·奥斯曼', 1571, 1572, PB, 'Son of Uthman; replaced Talha (enwiki list)', '奥斯曼之子；取代塔勒哈（英文维基列表）', 'title.sultan')
add(ADA, 'Laday Usman', '拉戴·奥斯曼', 1471, '', PB, 'Emir of Harar; seized power at Dakkar (1471) and left Sultan Muhammad a ceremonial position, ruling from the sultan\'s palace (D5 a); end not recorded', '哈勒尔埃米尔；于达卡尔夺权（1471年），仅予苏丹穆罕默德礼仪之位，自苏丹宫中统治（D5 a）；终年无载', 'title.emir', sp=XA, ep=UN, role='effective_ruler')
add(ADA, 'Garad Abun Adashe', '加拉德·阿本·阿达舍', 1518, 1525, PB, 'De facto ruler of Adal during the strife of the emirs and sultans; killed by Sultan Abu Bakr at Zeila (1525) (D5 a)', '埃米尔与苏丹相争时阿达尔之实际统治者；1525年于泽拉为苏丹阿布·拜克尔所杀（D5 a）', 'title.emir', ep=XA, role='effective_ruler')
add(ADA, 'Ahmad ibn Ibrahim al-Ghazi', '艾哈迈德·伊本·易卜拉欣·加齐', 1526, 1543, CT, 'Imam; killed Sultan Abu Bakr and made Umar Din his puppet; conquered most of Abyssinia (1529–1543); killed at Wayna Daga, 21 February 1543 (D5 a)', '伊玛目；杀苏丹阿布·拜克尔并立奥马尔丁为傀儡；征服阿比西尼亚大部（1529—1543年）；1543年2月21日死于瓦伊纳·达加（D5 a）', 'title.imam', ep=XA, role='effective_ruler')
add(ADA, 'Nur ibn Mujahid', '努尔·伊本·穆贾希德', 1550, 1559, CT, 'Emir of Harar and de facto ruler of Adal beside the Walashma sultans; built the walls of Harar (D5 a); monarch from 1559 (separate row)', '哈勒尔埃米尔，于瓦拉什马苏丹之侧为阿达尔实际统治者；筑哈勒尔城墙（D5 a）；1559年起为君主（另行）', 'title.emir', ep=XA, role='effective_ruler')

# --- Dahlak: enwiki "Sultanate of Dahlak" (the stelae)
chk(DAH, 'R008086', '', 1093, PB, 'The first attested sultan: his funerary stele gives his death in 1093 (enwiki); his dynasty ruled to 1230/1249', '首位可考之苏丹：其墓碑记其卒于1093年（英文维基）；其王朝统治至1230/1249年', 'title.sultan', sp=UN, ep=XA)
chk(DAH, 'R008087', 1526, 1540, PB, 'Sultan Ahmad; paid the Portuguese 3,000 pardaos a year by 1526, joined Adal and received Arkiko; his stele gives his death on 24 February 1540', '苏丹艾哈迈德；1526年前岁纳葡萄牙3000帕尔道，加入阿达尔并得阿尔基科；其墓碑记其卒于1540年2月24日', 'title.sultan', sp=FL, ep=XA)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=CA, ep=CA):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Dʿmt
A(DMT, 'government_type', 'gov.mon', '', -700, -400, 'Kings (mlk) styled mukarrib of Dʿmt and Saba', '称达厄马特与示巴之穆卡里布之国王', sp=CE, ep=CE)
A(DMT, 'language', 'lang.sabaic', 'official', -700, -400, 'Sabaic of the royal and votive inscriptions, on an indigenous substrate (enwiki)', '王室与献祭铭文之示巴语，具本土底层（英文维基）', sp=CE, ep=CE)
A(DMT, 'ethnic_group', 'eth.habesha', 'ruling', -700, -400, 'The kings were "of the tribe YGʿḎ" (Agʿazi); Sabaean artisans formed part of the elite', '诸王出自“YGʿḎ部落”（阿格阿齐）；示巴工匠为精英之一部', cert=DP, sp=CE, ep=CE)
A(DMT, 'religion', 'rel.south_arabian_polytheism', 'official', -700, -400, 'Almaqah, ʿAstar, Hawbas and ʿAttar-samayn, with local gods', '阿尔马卡、阿斯塔尔、哈乌巴斯与阿塔尔-萨迈恩，兼本地神祇', cert=CT, sp=CE, ep=CE)
A(DMT, 'capital', 'place.yeha', 'seat', -700, -400, 'Yeha, with the temple and the Grat Beʿal Gebri palace (probable centre)', '耶哈，有神庙与格拉特·贝阿勒·格布里宫（或为中心）', sp=CE, ep=CE)
# Aksum
A(AKS, 'government_type', 'gov.mon', '', 100, 960, 'A king of kings (nəgśa nagaśt) over petty kings; perhaps chosen among the kings of a confederacy at first (Munro-Hay)', '统辖诸小王之万王之王；初或于联盟诸王中推选（蒙罗-海）')
A(AKS, 'language', 'lang.geez', 'official', 100, 960, 'Geʿez of the royal inscriptions (from Gadarat), the coins (from Wazeba) and the church', '王室铭文（自加达拉特）、钱币（自瓦泽巴）与教会之吉兹语')
A(AKS, 'language', 'lang.ancient_greek', 'official', 100, 630, 'Greek of the coins and of trilingual royal inscriptions (Ezana)', '钱币与三语王室铭文（埃扎纳）之希腊语', primary=F)
A(AKS, 'ethnic_group', 'eth.aksumite', 'ruling', 100, 960, 'The Agʿazi of Aksum and its region', '阿克苏姆及其周边之阿格阿齐人', cert=CT)
A(AKS, 'religion', 'rel.south_arabian_polytheism', 'official', 100, 340, 'Astar, Mahrem, Beher and Meder; the crescent and disc on the early coins', '阿斯塔尔、马赫雷姆、贝赫尔与梅德尔；早期钱币之新月与圆盘', ep=CA)
A(AKS, 'religion', 'rel.oriental_orthodoxy', 'official', 340, 960, 'Christianity from Ezana\'s conversion, under bishops sent from Alexandria', '自埃扎纳改宗起奉基督教，主教由亚历山大派遣', cert=CT, primary=F)
A(AKS, 'capital', 'place.axum', 'seat', 100, 800, 'Aksum, abandoned in the late Aksumite period for Kubar further south (site unknown)', '阿克苏姆，阿克苏姆晚期弃之南迁库巴尔（遗址不详）', ep=CE)
# Zagwe
A(ZAG, 'government_type', 'gov.mon', '', 1137, 1270, 'Kings (negus, also hasani) succeeding by agnatic seniority', '兄终弟及之国王（negus，亦称hasani）', ep=XA)
A(ZAG, 'language', 'lang.geez', 'official', 1137, 1270, 'Geʿez of the land grants and the church', '土地赐予与教会之吉兹语', cert=CT, ep=XA)
A(ZAG, 'ethnic_group', 'eth.agaw', 'ruling', 1137, 1270, 'An Agaw house from Bugna in Lasta', '出自拉斯塔布格纳之阿高家族', cert=CT, ep=XA)
A(ZAG, 'religion', 'rel.oriental_orthodoxy', 'official', 1137, 1270, 'Orthodox Christianity under a metropolitan from Alexandria', '东方正统基督教，都主教来自亚历山大', cert=CT, ep=XA)
A(ZAG, 'capital', 'place.adefa', 'seat', 1137, 1270, 'Roha (Adefa), later Lalibela', '罗哈（阿德法），后称拉利贝拉', ep=XA)
# Shewa
A(SHE, 'government_type', 'gov.mon', '', 1180, 1285, 'Sultans of the Makhzumi house', '马赫祖米家族之苏丹')
A(SHE, 'language', 'lang.classical_arabic', 'official', 1180, 1285, 'Arabic of the chronicle and the court', '编年史与宫廷之阿拉伯语')
A(SHE, 'language', 'lang.argobba', 'major', 1180, 1285, 'An Ethiopian Semitic language, probably Argobba, from the princes\' names (Fage and Oliver, after Cerulli)', '据诸王子之名，为埃塞俄比亚闪米特语，或为阿尔戈巴语（费奇与奥利弗，据切鲁利）', cert=DP, primary=F)
A(SHE, 'ethnic_group', 'eth.argobba', 'ruling', 1180, 1285, 'The Makhzumi claimed Arab descent; their subjects were Argobba and Harla (enwiki)', '马赫祖米自称阿拉伯后裔；其臣民为阿尔戈巴人与哈尔拉人（英文维基）', cert=DP)
A(SHE, 'religion', 'rel.sunni_islam', 'official', 1180, 1285, 'Islam, with conversions recorded from 1108', '伊斯兰教，1108年起有改宗之载', cert=CT)
A(SHE, 'capital', 'place.walalah', 'seat', 1180, 1285, 'Walalah (Walale), later Amda Seyon\'s Marade; its site disputed', '瓦拉拉（瓦勒勒），后为阿姆达·塞永之马拉德；遗址有争议', cert=DP)
# Ifat
A(IFA, 'government_type', 'gov.mon', '', 1275, 1403, 'Sultans of the Walashma house; from 1332 chosen among the house by the Solomonic emperors (investiture)', '瓦拉什马家族之苏丹；1332年起由所罗门诸帝于王室中择立（册封）')
A(IFA, 'language', 'lang.classical_arabic', 'official', 1275, 1403, 'Arabic of the dynasty and the chancery', '王朝与文书之阿拉伯语')
A(IFA, 'language', 'lang.argobba', 'major', 1275, 1403, 'Argobba and Harari-related speech of the towns of eastern Shewa', '舍瓦东部诸城之阿尔戈巴语及与哈勒尔语相近之语', cert=DP, primary=F)
A(IFA, 'ethnic_group', 'eth.argobba', 'ruling', 1275, 1403, 'The Walashma claimed descent from Aqil ibn Abi Talib but were probably of local origin (Trimingham, Cerulli); predominantly Argobba (Bahru Zewde, Pankhurst)', '瓦拉什马自称阿基勒·伊本·阿比·塔利卜之后，然或为本地出身（特里明厄姆、切鲁利）；以阿尔戈巴为主（巴赫鲁·泽乌德、潘克赫斯特）', cert=DP)
A(IFA, 'religion', 'rel.sunni_islam', 'official', 1275, 1403, 'Sunni Islam', '逊尼派伊斯兰教', cert=CT)
A(IFA, 'capital', 'place.walalah', 'seat', 1275, 1363, 'Walalah, the centre al-Umari names (Huntingford); Wafat in Ibn Sa\'id', '瓦拉拉，乌马里所记之中心（亨廷福德）；伊本·赛义德作瓦法特', cert=DP)
A(IFA, 'capital', 'place.zeila', 'seat', 1363, 1403, 'Zeila, where Haqq ad-Din II moved the seat', '泽拉，哈克丁二世移驻之地', cert=DP, primary=F)
# Adal
A(ADA, 'government_type', 'gov.mon', '', 1415, 1471, 'Sultans of the Walashma house', '瓦拉什马家族之苏丹', sp=XA, ep=XA)
A(ADA, 'government_type', 'gov.mon.dual', '', 1471, 1559, 'Emirs and imams ruling beside nominal Walashma sultans (D5 a; as the Funj under the Hamaj)', '埃米尔与伊玛目于名义上之瓦拉什马苏丹侧掌权（D5 a；如哈马吉治下之丰吉）', primary=F, sp=XA, ep=XA)
A(ADA, 'government_type', 'gov.mon', '', 1559, 1577, 'Emirs and sultans of Harar, made and unmade by the town\'s factions', '哈勒尔之埃米尔与苏丹，由城中派系立废', primary=F, sp=XA, ep=XA)
A(ADA, 'language', 'lang.classical_arabic', 'official', 1415, 1577, 'Arabic of the chancery and of Arab Faqih\'s chronicle', '文书与阿拉伯·法基赫编年史之阿拉伯语', cert=CT, sp=XA, ep=XA)
A(ADA, 'language', 'lang.harari', 'major', 1415, 1577, 'Harari (Harla) of the plateau towns; Somali and Afar among the tribes', '高原城镇之哈勒尔语（哈尔拉语）；部族中有索马里语与阿法尔语', primary=F, sp=XA, ep=XA)
A(ADA, 'ethnic_group', 'eth.argobba', 'ruling', 1415, 1559, 'The Walashma house', '瓦拉什马家族', cert=DP, sp=XA, ep=XA)
A(ADA, 'ethnic_group', 'eth.harari', 'ruling', 1471, 1577, 'The Harari (Harla) aristocracy of the emirs', '诸埃米尔所出之哈勒尔（哈尔拉）贵族', primary=F, sp=XA, ep=XA)
A(ADA, 'religion', 'rel.sunni_islam', 'official', 1415, 1577, 'Sunni Islam; the jihad of Imam Ahmad', '逊尼派伊斯兰教；伊玛目艾哈迈德之圣战', cert=CT, sp=XA, ep=XA)
A(ADA, 'capital', 'place.dakkar', 'seat', 1415, 1520, 'Dakkar, near Harar', '达卡尔，近哈勒尔', sp=XA)
A(ADA, 'capital', 'place.harar', 'seat', 1520, 1577, 'Harar, from Abu Bakr\'s move (1520)', '哈勒尔，阿布·拜克尔迁都（1520年）起', cert=CT, primary=F, ep=XA)
# Dahlak
A(DAH, 'government_type', 'gov.mon', '', 1090, 1557, 'Sultans; the title reserved for rulers with real power (enwiki)', '苏丹；此称号专属握有实权者（英文维基）', ep=XA)
A(DAH, 'language', 'lang.classical_arabic', 'official', 1090, 1557, 'Arabic of the Kufic and naskhi tombstones', '库法体与誊抄体墓碑之阿拉伯语', cert=CT, ep=XA)
A(DAH, 'ethnic_group', 'eth.arab', 'ruling', 1090, 1557, 'A cosmopolitan Muslim elite; Ibn Sa\'id calls the king an Abyssinian Muslim', '国际化之穆斯林精英；伊本·赛义德称其王为阿比西尼亚穆斯林', cert=DP, ep=XA)
A(DAH, 'language', 'lang.dahalik', 'majority', 1090, 1557, 'Dahalik, the Semitic speech of the islanders today; its medieval form is not recorded', '达哈利克语，今岛民之闪米特语；其中世纪形态无载', cert=DP, primary=F, ep=XA)
A(DAH, 'ethnic_group', 'eth.dahalik', 'majority', 1090, 1557, 'The islanders, ancestors of the Dahalik (assumed; the tombstones show a mixed population from the whole Islamic world)', '岛民，达哈利克人之先民（推定；墓碑显示来自整个伊斯兰世界之混合人口）', cert=DP, primary=F, ep=XA)
A(DAH, 'religion', 'rel.sunni_islam', 'official', 1090, 1557, 'Sunni Islam ("defender of Islam" in the titles)', '逊尼派伊斯兰教（称号有“伊斯兰之卫士”）', cert=CT, ep=XA)
A(DAH, 'capital', 'place.dahlak_kebir', 'seat', 1090, 1557, 'Dahlak Kebir', '大达赫拉克', cert=CT, ep=XA)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (DMT, 'alternative', 'Daʿamat', '达阿马特', -700, -400, 'A conventional vocalisation of dʿmt (enwiki)', 'dʿmt之通行读法（英文维基）'),
        (AKS, 'alternative', 'Aksumite Empire', '阿克苏姆帝国', 100, 960, 'Common in English (enwiki)', '英文通称（英文维基）'),
        (SHE, 'historiographic', 'Makhzumi Sultanate', '马赫祖米苏丹国', 1180, 1285, 'After the ruling house (enwiki)', '以统治家族名之（英文维基）'),
        (IFA, 'alternative', 'Awfat', '阿乌法特', 1275, 1403, 'Wafat or Awfat in the Arabic texts (enwiki)', '阿拉伯文献作瓦法特或阿乌法特（英文维基）'),
        (IFA, 'alternative', 'Kingdom of Zeila', '泽拉王国', 1275, 1403, 'After its port (enwiki)', '以其港口名之（英文维基）'),
        (ADA, 'alternative', 'Barr Saʿad ad-Din', '萨阿德丁之地', 1415, 1577, '"The country of Sa\'ad ad-Din", its name among Muslims (enwiki)', '“萨阿德丁之地”，穆斯林对其之称（英文维基）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W):
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', asrc, DP, pen, pzh)
def G(a, ay, yrs_, name, p, py, pen, pzh):
    return (a, ay, 'gis', CLIO, PB, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, 'estimate', W, DP, pen, pzh)
HL = ('the northern Ethiopian highlands, about 5–10 per km²; no published figure', '埃塞俄比亚北部高原，每平方公里约5—10人；无公开数字')
SH = ('the Shewan plateau and the Awash valley, about 5 per km²; no figure', '舍瓦高原与阿瓦什河谷，每平方公里约5人；无数字')
MEAS = {
    DMT: [E(20, -600, 'a narrow transect from Akkele Guzay to the Tekeze (enwiki)', '自阿凯莱·古宰至特克泽河之狭长地带（英文维基）', 0.1, -600, *HL, asrc=';'.join((W, AXW)))],
    AKS: [G(96.8, 150, '−50–237', 'Kingdom of Axum', 0.5, 150, *HL),
          G(132.8, 240, '238–246, with the Arabian conquests', 'Kingdom of Axum', 0.6, 240, *HL),
          G(96.8, 300, '247–352', 'Kingdom of Axum', 0.7, 300, *HL),
          G(96.8, 450, '353–533', 'Kingdom of Axum', 0.8, 450, *HL),
          G(392.4, 540, '534–576, with Himyar', 'Kingdom of Axum', 2, 540, 'Himyar included; no figure', '含希木叶尔；无数字'),
          G(96.8, 650, '602–805', 'Kingdom of Axum', 0.7, 650, *HL),
          G(96.8, 850, '806–946', 'Kingdom of Axum', 0.6, 850, 'famine and plague in the 9th century (enwiki); no figure', '9世纪之饥荒与疫病（英文维基）；无数字')],
    ZAG: [E(120, 1160, 'Lasta, Tigray and the Eritrean highlands (Buxton); Cliopatria\'s 14.6 covers Lasta only', '拉斯塔、提格雷与厄立特里亚高原（巴克斯顿）；Cliopatria之1.46万仅含拉斯塔', 0.6, 1160, *HL),
          E(150, 1200, 'with Wag, Bete Amhara and Begemder to Lake Tana (Buxton)', '连同瓦格、贝特·阿姆哈拉与贝格姆德尔至塔纳湖（巴克斯顿）', 0.8, 1200, *HL),
          E(120, 1250, 'the same lands, less the south lost to Damot and the Amhara lords', '疆土同前，减去失于达莫特与阿姆哈拉领主之南部', 0.7, 1250, *HL)],
    SHE: [E(40, 1220, 'eastern Shewa around Walalah; borders unknown', '瓦拉拉周围之舍瓦东部；疆界不详', 0.3, 1220, *SH),
          E(30, 1275, 'the same, contested with Ifat and Damot', '疆土同前，与伊法特及达莫特争夺', 0.25, 1275, *SH)],
    IFA: [G(120.5, 1300, '1285–1332', 'Ifat Sultanate', 0.6, 1300, 'al-Umari: 20,000 soldiers and 15,000 horsemen; no census', '乌马里：兵两万、骑兵一万五千；无普查'),
          G(120.3, 1350, '1333–1384', 'Ifat Sultanate', 0.5, 1350, *SH),
          G(120.3, 1390, '1385–1414', 'Ifat Sultanate', 0.5, 1390, *SH)],
    ADA: [G(148.6, 1430, '1415–1528', 'Adal Sultanate', 0.8, 1430, 'the Harar plateau and the lowlands to Zeila; no figure', '哈勒尔高原及至泽拉之低地；无数字'),
          G(148.6, 1460, '1415–1528', 'Adal Sultanate', 0.8, 1460, 'the Harar plateau and the lowlands to Zeila; no figure', '哈勒尔高原及至泽拉之低地；无数字'),
          G(148.6, 1500, '1415–1528', 'Adal Sultanate', 0.9, 1500, 'the Harar plateau and the lowlands to Zeila; no figure', '哈勒尔高原及至泽拉之低地；无数字'),
          G(487.9, 1535, '1534–1539, with the occupied Abyssinian provinces', 'Adal Sultanate', 3, 1535, 'Adal with the occupied highland provinces; no figure', '阿达尔连同所占高原诸省；无数字'),
          G(88.1, 1550, '1547–1563', 'Adal Sultanate', 0.6, 1550, 'no figure', '无数字'),
          G(77.2, 1570, '1564–1578', 'Adal Sultanate', 0.4, 1570, 'famine and the Oromo wars (enwiki); no figure', '饥荒与奥罗莫战争（英文维基）；无数字')],
    DAH: [E(1.5, 1150, 'the archipelago (643 km²) with Massawa and some coastal points', '群岛（643平方公里）连同马萨瓦及若干沿岸据点', 0.03, 1150, 'an island and port population; the 1931 census found 2,275 on the islands', '岛屿与港口人口；1931年普查群岛有2275人', asrc=';'.join((W, DHW))),
          E(1.5, 1350, 'the same', '疆土同前', 0.03, 1350, 'no figure', '无数字', asrc=';'.join((W, DHW))),
          E(1, 1500, 'the islands, Massawa lost to the Ottomans by 1557', '群岛，马萨瓦至1557年失于奥斯曼', 0.02, 1500, 'no figure', '无数字', asrc=';'.join((W, DHW)))]}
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
d.set_crosswalk(AKS, 'Kingdom of Axum', relation='same', wikidata='Q139377', source=CLIO,
                note_en='Snapshots −50 to 946 (96.8 thousand km², 132.8 for 238–246 and 392.4 for 534–576); the data has c. 100–960 (date_check: start −150, D1 a; end −14)',
                note_zh='快照前50年至946年（9.68万平方公里，238—246年为13.28万，534—576年为39.24万）；本数据为约100—960年（date_check：起始−150，D1 a；终止−14）')
d.set_crosswalk(ZAG, 'Zagwe Dynasty', relation='same', wikidata='Q140446', source=CLIO,
                note_en='Snapshots 947–1271 (14.6 thousand km², Lasta only); the data has c. 1137–1270 (date_check: start −190, the long lists; the traditional start is in the span note)',
                note_zh='快照947—1271年（1.46万平方公里，仅拉斯塔）；本数据为约1137—1270年（date_check：起始−190，依长王表；传统起始见存续区间说明）')
d.set_crosswalk(IFA, 'Ifat Sultanate', relation='same', wikidata='Q157727', source=CLIO,
                note_en='Snapshots 1285–1414 (120.5 and 120.3 thousand km²); the data has c. 1275–1403 (date_check: start +10, end +11)',
                note_zh='快照1285—1414年（12.05万与12.03万平方公里）；本数据为约1275—1403年（date_check：起始+10，终止+11）')
d.set_crosswalk(ADA, 'Adal Sultanate', relation='same', wikidata='Q2365048', source=CLIO,
                note_en='Snapshots 1415–1578 (148.6, 159.3, 487.9, 487.4, 88.1 and 77.2 thousand km²); the data has 1415–1577',
                note_zh='快照1415—1578年（14.86万、15.93万、48.79万、48.74万、8.81万与7.72万平方公里）；本数据为1415—1577年')

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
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
ev('Gadarat\'s alliance with Saba', '加达拉特与示巴结盟', 'evt.treaty', 200, 200, [(AKS, 'party', PH_)],
   'Gadarat (GDRT), "king of Ethiopia and the Aksumites", made a pact of friendship with the Sabaean king ʿAlhan Nahfan recorded at the Sabaean royal palace, the start of Aksum\'s wars in western Yemen.',
   '“埃塞俄比亚与阿克苏姆人之王”加达拉特与示巴王阿勒罕·纳赫凡缔结友好之约，载于示巴王宫，为阿克苏姆于也门西部用兵之始。', SRC[AKS])
ev('First Aksumite coinage', '阿克苏姆首铸钱币', 'evt.reform', 270, 270, [(AKS, 'party', PH_)],
   'Endybis issued the first Aksumite coins in gold, silver and bronze with Greek legends, a coinage that reached the Roman East and India (Munro-Hay c. 270; the coins c. 295).',
   '恩迪比斯首铸阿克苏姆金、银、铜币，铭希腊文，流通至罗马东方与印度（蒙罗-海约270年；钱币约295年）。', SRC[AKS], certainty=DP)
ev('Conversion of Ezana', '埃扎纳改宗', 'evt.conversion', 340, 340, [(AKS, 'party', PH_)],
   'Ezana of Aksum, taught by Frumentius, became Christian: his coins and inscriptions changed from the crescent and disc to the cross around 340 (Munro-Hay c. 330; at the latest 360).',
   '阿克苏姆之埃扎纳受弗鲁门提乌斯之教而改宗基督教：其钱币与铭文约340年由新月圆盘改为十字（蒙罗-海约330年；最迟360年）。', SRC[AKS], certainty=DP)
ev('Expedition of Alqama ibn Mujazziz', '阿勒卡马·伊本·穆贾齐兹远征', 'evt.invasion', 630, 630, [(AKS, 'affected', PH_)],
   'Muhammad sent a naval expedition against Abyssinian pirates on the Red Sea (630); with the Arab conquest of Egypt and Syria, Aksum\'s trade with the Roman world came to an end and its coinage ceased.',
   '穆罕默德遣海军远征红海之阿比西尼亚海盗（630年）；随阿拉伯人征服埃及与叙利亚，阿克苏姆与罗马世界之贸易告终，钱币亦止。', SRC[AKS])
ev('Muslim occupation of the Dahlak islands', '穆斯林占领达赫拉克群岛', 'evt.invasion', 702, 702, [(UMA, 'party', ''), (AKS, 'affected', PH_)],
   'After Abyssinian raiders attacked Jeddah (702), the Umayyads occupied the Dahlak islands and used them as a place of exile; Aksum lost its hold on the coast.',
   '阿比西尼亚人袭击吉达（702年）后，倭马亚王朝占领达赫拉克群岛并作流放之所；阿克苏姆失其海岸。', X2(SRC[AKS], SRC[DAH]))
ev('Gudit\'s invasion of Aksum', '古迪特入侵阿克苏姆', 'evt.invasion', 960, 960, [(AKS, 'affected', EN_)],
   'A queen remembered as Gudit (Yodit, Esato) sacked Aksum and burned its churches; Ibn Hawqal (c. 980) reports a queen who had killed the king and ruled for thirty years. Her identity and origin, perhaps from Damot or Bale, are disputed.',
   '传说中之女王古迪特（尤迪特、埃萨托）劫掠阿克苏姆、焚其教堂；伊本·豪卡勒（约980年）记一女王杀王并统治三十年。其身份与来历（或出达莫特或巴莱）有争议。', SRC[AKS], certainty=DP)
ev('Mara Takla Haymanot\'s seizure of the throne', '马拉·塔克拉·海马诺特夺位', 'evt.coup', 1137, 1137, [(ZAG, 'party', ST_)],
   'Mara Takla Haymanot, an Agaw lord of Lasta and in tradition a general and son-in-law of the last Aksumite king, took the throne and founded the Zagwe line (the short chronology; the long lists begin in the 10th century).',
   '拉斯塔之阿高领主马拉·塔克拉·海马诺特，传为阿克苏姆末王之将与婿，夺取王位，开扎格维王朝（短年表；长王表始于10世纪）。', SRC[ZAG], certainty=DP)
ev('Battle of Ansata', '安萨塔之战', 'evt.battle', 1270, 1270, [(ZAG, 'affected', EN_), (ETH, 'party', ST_)],
   'Yekuno Amlak of Amhara, risen in Shewa, defeated and killed the last Zagwe king (Za-Ilmaknun, probably Yetbarak) and founded the Solomonic monarchy.',
   '起于舍瓦之阿姆哈拉人耶库诺·阿姆拉克败杀扎格维末王（扎-伊尔马克嫩，或即耶特巴拉克），开所罗门王朝。', X2(SRC[ZAG]), **XEX)
ev('Ifat\'s conquest of Shewa', '伊法特征服舍瓦', 'evt.annexation', 1285, 1285, [(SHE, 'affected', EN_), (IFA, 'party', '')],
   'Ali ibn Umar of Ifat deposed the Makhzumi sultans, burned their capital and made Shewa one of the seven districts of Ifat (AH 684, 1285/86).',
   '伊法特之阿里·伊本·欧麦尔废黜马赫祖米苏丹，焚其都城，以舍瓦为伊法特七区之一（伊斯兰历684年，1285/86年）。', X2(SRC[SHE], SRC[IFA]))
ev('Rising of Sabr ad-Din I', '萨卜尔丁一世起事', 'evt.revolt', 1332, 1332, [(IFA, 'party', PH_), (ETH, 'party', '')],
   'Sabr ad-Din I of Ifat, joined by Dawaro and Hadiya, rose to make himself king of all Ethiopia; Amda Seyon destroyed his capital, took him prisoner and installed his brother Jamal ad-Din I.',
   '伊法特之萨卜尔丁一世联合达瓦罗与哈迪亚起事，欲为全埃塞俄比亚之王；阿姆达·塞永毁其都城，俘之，立其弟贾马鲁丁一世。', SRC[IFA], **XEX)
ev('Fall of Ifat', '伊法特之亡', 'evt.invasion', 1403, 1403, [(IFA, 'affected', EN_), (ETH, 'party', '')],
   'An Ethiopian army invaded Ifat and pursued Sa\'ad ad-Din II to Zeila, where he was killed (1403 under Dawit I, or 1410 under Yeshaq I); his sons fled to Yemen.',
   '埃塞俄比亚军入侵伊法特，追萨阿德丁二世至泽拉杀之（1403年达维特一世时，或1410年耶沙克一世时）；其子逃往也门。', X2(SRC[IFA]), certainty=DP)
ev('Battle of Gomit', '戈米特之战', 'evt.battle', 1445, 1445, [(ADA, 'affected', PH_), (ETH, 'party', '')],
   'Zara Yaqob defeated and killed Sultan Badlay of Adal, who had invaded Dawaro, and pursued his army to the Awash.',
   '扎拉·雅各布败杀入侵达瓦罗之阿达尔苏丹巴德莱，追其军至阿瓦什河。', SRC[ADA], **XEX)
ev('Laday Usman\'s seizure of power', '拉戴·奥斯曼夺权', 'evt.coup', 1471, 1471, [(ADA, 'party', PH_)],
   'Emir Laday Usman of Harar, opposed to the sultan\'s tribute to Ethiopia, marched on Dakkar and took power, leaving Sultan Muhammad a ceremonial position.',
   '反对苏丹向埃塞俄比亚纳贡之哈勒尔埃米尔拉戴·奥斯曼进军达卡尔夺权，仅予苏丹穆罕默德礼仪之位。', SRC[ADA])
ev('Ethiopian–Adal War', '埃塞俄比亚—阿达尔战争', 'evt.war', 1529, 1543, [(ADA, 'party', PH_), (ETH, 'party', ''), (POR, 'party', ''), (OTT, 'party', '')],
   'Imam Ahmad ibn Ibrahim of Adal defeated Lebna Dengel at Shimbra Kure (1529) and occupied most of Abyssinia; a Portuguese force (1541) helped Gelawdewos, and the Imam, reinforced by Ottoman musketeers, was killed at Wayna Daga (1543).',
   '阿达尔之伊玛目艾哈迈德·伊本·易卜拉欣于欣布拉·库雷败莱布纳·丹格尔（1529年），占领阿比西尼亚大部；葡萄牙军（1541年）助加拉德沃斯，得奥斯曼火枪兵增援之伊玛目死于瓦伊纳·达加（1543年）。', SRC[ADA], **XEX)
ev('Battle of Wayna Daga', '瓦伊纳·达加之战', 'evt.battle', 1543, 1543, [(ADA, 'affected', PH_), (ETH, 'party', '')],
   'Gelawdewos and the surviving Portuguese defeated the army of Adal near Lake Tana; Imam Ahmad was killed and his conquest collapsed (21 February 1543).',
   '加拉德沃斯与残余葡萄牙军于塔纳湖附近败阿达尔军；伊玛目艾哈迈德战死，其征服瓦解（1543年2月21日）。', SRC[ADA], **XEX)
ev('Battle of Fatagar (1559)', '法塔加尔之战（1559年）', 'evt.battle', 1559, 1559, [(ADA, 'party', PH_), (ETH, 'affected', '')],
   'Nur ibn Mujahid of Harar killed Emperor Gelawdewos at Fatagar (23 March 1559), while an Ethiopian army attacked Harar and killed Barakat, the last Walashma sultan.',
   '哈勒尔之努尔·伊本·穆贾希德于法塔加尔杀皇帝加拉德沃斯（1559年3月23日），同时埃塞俄比亚军攻哈勒尔，杀末代瓦拉什马苏丹巴拉卡特。', SRC[ADA], **XEX)
ev('Move of the Adal capital to Aussa', '阿达尔迁都奥萨', 'evt.reform', 1577, 1577, [(ADA, 'party', EN_), (AUS, 'party', ST_)],
   'Imam Muhammad Gasa, a kinsman of Imam Ahmad, combined the political and religious leadership and moved the capital from Harar to the oasis of Aussa, founding the Imamate of Aussa.',
   '伊玛目艾哈迈德之族人伊玛目穆罕默德·加萨兼领政教，自哈勒尔迁都奥萨绿洲，建奥萨伊玛目国。', SRC[ADA], **XEX)
ev('End of Mubarak\'s line in Dahlak', '达赫拉克穆巴拉克世系之终', 'evt.succession', 1249, 1249, [(DAH, 'party', PH_)],
   'The line of Sultan Mubarak, known from the stelae of Dahlak Kebir, ended between 1230 and 1249; later sultans are known only from Arabic geographers.',
   '见于大达赫拉克墓碑之苏丹穆巴拉克世系终于1230至1249年间；其后诸苏丹仅见于阿拉伯地理学家之记载。', SRC[DAH], certainty=DP)
ev('Zara Yaqob\'s raid on Massawa and Dahlak', '扎拉·雅各布袭掠马萨瓦与达赫拉克', 'evt.invasion', 1464, 1464, [(DAH, 'affected', PH_), (ETH, 'party', '')],
   'Emperor Zara Yaqob pillaged Massawa and the Dahlak islands (1464–65) and killed the local qadi.',
   '皇帝扎拉·雅各布劫掠马萨瓦与达赫拉克群岛（1464—65年），杀当地法官。', X2(SRC[DAH]))
ev('Ottoman conquest of Dahlak', '奥斯曼征服达赫拉克', 'evt.annexation', 1557, 1557, [(DAH, 'affected', EN_), (OTT, 'party', '')],
   'Özdemir Pasha took Massawa and the Dahlak islands, which became part of the Ottoman Habesh eyalet.',
   '厄兹德米尔帕夏取马萨瓦与达赫拉克群岛，并入奥斯曼之哈贝什行省。', X2(SRC[DAH], IFW), **XEX)

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests (D6 a)
XS = []
XS.append(d.add_exclusion(name_en='Kingdom of Damot (c. 1250–1316)', name_zh='达莫特王国（约1250—1316年）', start=1250, end=1316, start_precision=CA, end_precision=CA,
    region_id='reg.east_africa', outcome='i4', related_polity_id=ETH, source=';'.join((W, TSW)),
    reason_en='Tested on I4 and V1 (S322 C011; S323 D6 a): a pagan kingdom south of the Blue Nile that made Shewa tributary in the 13th century and defeated the '
              'Zagwe; its kings bore the title motalami, and the one named, Motolomi, is known from the hagiography of Tekle Haymanot, written later; Amda '
              'Seyon\'s chronicle (1316/17) records the conquest without naming its king, and the title survived under Ethiopian rule to the 15th century '
              '(enwiki "Kingdom of Damot"; Bouanga 2014). No two successive rulers in a record of their time (I4) (S323)',
    reason_zh='依I4与V1检验（S322 C011；S323 D6 a）：青尼罗河以南之异教王国，13世纪使舍瓦纳贡并败扎格维；其王称莫塔拉米，唯一具名者莫托洛米见于后世所撰之《特克莱·'
              '海马诺特圣徒传》；阿姆达·塞永之编年史（1316/17年）记其征服而未名其王，该称号于埃塞俄比亚治下延至15世纪（英文维基《达莫特王国》；布昂加2014年）。'
              '无同时代记载载及两位相继之君主（I4）（S323）'))
XS.append(d.add_exclusion(name_en='Hadiya (c. 1250–1530)', name_zh='哈迪亚（约1250—1530年）', start=1250, end=1530, start_precision=CA, end_precision=CA,
    region_id='reg.east_africa', outcome='i5_v1', related_polity_id=ETH, source=';'.join((W, TSW, MSI)),
    reason_en='Tested on I4 and V1 (S322 C012; S323 D6 a): first named in the Kebra Nagast (13th century); its rulers are known only after Amda Seyon made it a '
              'tributary (King Amano, who refused submission, c. 1332); al-Umari counts it among the Muslim states under the "King of Amhara", and with the '
              'help of a follower Zara Yaqob deposed Garad Mahiko for his uncle Bamo (V1: the overlord\'s choice of ruler); Alvares (1520) found it paying '
              'tribute to Dawit II. The garads who defeated Susenyos in the 17th century (Sidi Mohammed) and Hassan Enjamo\'s Qabeena (1875–1889) are noted '
              'for the batches of the later Horn (S323)',
    reason_zh='依I4与V1检验（S322 C012；S323 D6 a）：首见于《王者荣耀》（13世纪）；其君主仅于阿姆达·塞永使之纳贡后始见（拒绝臣服之阿马诺王，约1332年）；乌马里列之为'
              '“阿姆哈拉王”治下之穆斯林诸国，扎拉·雅各布借其部下之助废加拉德马希科而立其叔巴莫（V1：宗主择立君主）；阿尔瓦雷斯（1520年）见其向达维特二世纳贡。17世纪败'
              '苏森约斯之加拉德（西迪·穆罕默德）及哈桑·恩贾莫之卡贝纳（1875—1889年）留待其后之非洲之角诸批次（S323）'))
XS.append(d.add_exclusion(name_en='Muslim states of the Ethiopian south: Bale, Dawaro, Arababni and Dara (c. 1250–1332)', name_zh='埃塞俄比亚南部之穆斯林诸国：巴莱、达瓦罗、阿拉巴布尼与达拉（约1250—1332年）',
    start=1250, end=1332, start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='i4', related_polity_id=IFA, source=';'.join((W, TSW, MSI)),
    reason_en='Tested on I4 (S322 C012; S323 D6 a): al-Umari and al-Maqrizi describe Bale, Dawaro, Arababni, Sharkha and Dara beside Ifat (the "confederation '
              'of Zeila") with their size and armies, but no ruler of any of them is named before Amda Seyon\'s conquests of the 1320s–1330s; then Haydara '
              'of Dawaro appears as a governor who joined Sabr ad-Din\'s rising (1332), and Bale\'s ruler was a man of humble origins invested by Amda '
              'Seyon, not a hereditary dynasty (enwiki). No two successive rulers in a record (I4); after 1332 provinces (I1, X1407 with Fatagar and '
              'Sharkha) (S323)',
    reason_zh='依I4检验（S322 C012；S323 D6 a）：乌马里与马格里齐记巴莱、达瓦罗、阿拉巴布尼、沙尔卡与达拉于伊法特之侧（“泽拉联盟”），载其幅员与兵力，然阿姆达·塞永'
              '1320—1330年代征服之前无一载其君主之名；其后达瓦罗之海达拉以总督身份加入萨卜尔丁之起事（1332年），巴莱之主为阿姆达·塞永册封之出身寒微者，非世袭王朝'
              '（英文维基）。无载及两位相继君主之记录（I4）；1332年后为行省（I1，与法塔加尔、沙尔卡同见X1407）（S323）'))
XS.append(d.add_exclusion(name_en='Dankali sultanate of the Afar (c. 1250–1600)', name_zh='阿法尔之丹卡利苏丹国（约1250—1600年）', start=1250, end=1600, start_precision=CA, end_precision=CA,
    region_id='reg.east_africa', outcome='i4', related_polity_id=AUS, source=';'.join((W, TSW)),
    reason_en='Tested on I4 (S322 C013; S323 D6 a): Ibn Sa\'id (13th century) names the Danakil coast and an unnamed ruler of Dankali offered help to Baeda '
              'Maryam (15th century), but no king is named before Kamil and his brother Sahim (1620); Susenyos then crowned and restored Kamil and fixed '
              'his tribute (V1), and Lobo (1625) and Khodja Murad (1689) describe a vassal holding Baylul as a fief (enwiki "Dankali Sultanate"). No two '
              'successive rulers before 1620 (I4); the later kings are recorded with Aussa and the Afar sultanates in B3 if they pass V1 (S323)',
    reason_zh='依I4检验（S322 C013；S323 D6 a）：伊本·赛义德（13世纪）记达纳基勒海岸，一位未具名之丹卡利统治者曾助贝达·马里亚姆（15世纪），然1620年卡米勒及其弟萨希姆'
              '之前无一王具名；其后苏森约斯为卡米勒加冕复位并定其贡（V1），洛博（1625年）与霍贾·穆拉德（1689年）记其为以拜卢勒为封地之附庸（英文维基《丹卡利苏丹国》）。'
              '1620年前无两位相继之君主（I4）；其后诸王若符合V1则于B3与奥萨及阿法尔诸苏丹国同记（S323）'))

# ------------------------------------------------------------------ 10. relations
d.add_relation(AKS, ZAG, 'succeeded_by', start='', certainty=DP, source=SRC[ZAG],
               note_en='No year: after a gap (c. 960–1137: Gudit\'s realm and the obscure 11th century, X1406); the Zagwe claimed the Aksumite inheritance by marriage in tradition',
               note_zh='无年份：经中断（约960—1137年：古迪特之国与晦暗之11世纪，X1406）；传说扎格维以婚姻承阿克苏姆之统')
d.add_relation(SHE, IFA, 'merged_into', start='1285', certainty=PB, source=SRC[SHE],
               note_en='Annexed by Ifat as one of its seven districts (al-Umari)', note_zh='为伊法特所并，为其七区之一（乌马里）')
d.add_relation(IFA, ETH, 'vassal_of', start='1332', end='1403', certainty=PB, source=SRC[IFA],
               note_en='Tributary sultans chosen among the Walashma by the emperors, who kept their army and made their own wars (D4 a; Rus model)',
               note_zh='皇帝于瓦拉什马家族中择立之纳贡苏丹，保有军队并自主交战（D4 a；罗斯模式）')
d.add_relation(ADA, ETH, 'vassal_of', start='1445', end='1471', certainty=PB, source=SRC[ADA],
               note_en='Muhammad ibn Badlay\'s yearly tribute to Baeda Maryam, repudiated by the emirs (1471)', note_zh='穆罕默德·伊本·巴德莱岁贡于贝达·马里亚姆，为诸埃米尔所拒（1471年）')

# ------------------------------------------------------------------ 11. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Ottoman Habesh coast (1557–1865)', name_zh='奥斯曼哈贝什沿岸（1557—1865年）',
    type='colony', start=1557, end=1865, admin_polity_ids=OTT, present_day_codes='ERI;SDN;DJI;SOM', wikidata='Q1592836', certainty=PB, source=X2(SRC[DAH], IFW),
    note_en='W10 (S323): the African coast of the Ottoman Habesh eyalet (formed 1557 by Özdemir Pasha): Massawa, Arkiko, the Dahlak islands, Suakin and Zeila, '
            'held through garrisons and the na\'ibs of Arkiko, without effective control inland (enwiki "Habesh Eyalet"); Egyptian administration from 1865 '
            '(B3); X1408 records it under I1',
    note_zh='W10（S323）：奥斯曼哈贝什行省（1557年由厄兹德米尔帕夏设立）之非洲沿岸：马萨瓦、阿尔基科、达赫拉克群岛、萨瓦金与泽拉，经驻军与阿尔基科之纳伊卜控制，'
            '内陆无实际管辖（英文维基《哈贝什行省》）；1865年起由埃及管理（B3）；X1408依I1记之'))

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
THL = g('C', 'Plough farming of teff and barley; iron working.', '犁耕苔麸与大麦；冶铁。')
HSOC = g('C', 'Peasants under a landed and church elite.', '农民处于地主与教会精英之下。')
MSOC = g('C', 'Townsmen, pastoralists and slaves on the trade routes.', '商路上之城民、牧民与奴隶。')
RT = {
  DMT: [CC(g('C', 'Plough farming and Red Sea contacts with Saba and Kush.', '犁耕农业，经红海与示巴及库施往来。'), L('no recorded wars.', '无战事记载。'),
           g('B', 'The Yeha temple and palace; Sabaic royal inscriptions.', '耶哈神庙与宫殿；示巴文王室铭文。'), g('C', 'Iron worked from the 9th century BCE; bronze seals.', '前9世纪起冶铁；青铜印章。'),
           g('C', 'Mukarribs with seals suggesting a wide administration.', '穆卡里布；印章显示广泛之管理。'), ORDY)],
  AKS: [CC(g('B', 'Adulis exported ivory, tortoiseshell and rhinoceros horn to Rome.', '阿杜利斯向罗马输出象牙、玳瑁与犀角。'), L('a king of kings over petty kings.', '统辖诸小王之万王之王。'),
           g('C', 'Early stelae and elite tombs.', '早期石碑与精英墓葬。'), THL, L('perhaps an elective confederacy (Munro-Hay).', '或为推选之联盟（蒙罗-海）。'), HSOC),
        CC(g('B', 'Red Sea trade and tribute from western Yemen.', '红海贸易与也门西部之贡赋。'), g('B', 'Held the Tihama, Najran and Zafar for decades.', '据有提哈马、纳季兰与扎法尔数十年。'),
           g('B', 'The first royal Geʿez inscriptions.', '最早之吉兹文王室铭文。'), THL, g('B', 'Kings of kings over Habashat and Arabian holdings.', '统辖哈巴沙特与阿拉伯属地之万王之王。'), HSOC),
        CC(g('A', 'Gold coinage reaching India; one of Mani\'s four great kingdoms.', '金币远及印度；摩尼所列四大王国之一。'), g('B', 'Campaigns against the Beja and Agwezat.', '征伐贝扎与阿格韦扎特。'),
           g('A', 'The great carved stelae of Aksum.', '阿克苏姆之巨型雕刻石碑。'), g('B', 'Minting in three metals; quarrying and raising monoliths.', '三种金属铸币；开采与竖立巨石。'),
           g('B', 'A royal house with inscribed campaigns.', '以铭文纪功之王室。'), HSOC),
        CC(g('A', 'Monopoly of Red Sea and Indian Ocean trade with Rome.', '垄断与罗马之红海与印度洋贸易。'), g('B', 'Ezana\'s campaign to the Nile and Atbara.', '埃扎纳远征尼罗河与阿特巴拉河。'),
           g('A', 'Christianisation; vocalised Geʿez script; the cross on coins.', '基督教化；带元音之吉兹文字；钱币上之十字。'), g('B', 'Coinage, terraced and dammed farming, palaces.', '铸币、梯田与筑坝农业、宫殿。'),
           g('B', 'A Christian monarchy allied with Byzantium.', '与拜占庭结盟之基督教君主国。'), HSOC),
        CC(g('A', 'Trade between Rome and India; Yemen\'s tribute.', '罗马与印度间之贸易；也门之贡赋。'), g('A', 'Kaleb\'s seaborne conquest of Himyar (525).', '卡莱布渡海征服希木叶尔（525年）。'),
           g('A', 'Yared\'s chant and the Nine Saints\' monasteries.', '雅列之圣歌与九圣之修院。'), g('B', 'The four-towered palace and bronze statues (Cosmas).', '四塔宫殿与青铜像（科斯马斯）。'),
           g('B', 'Viceroys in Yemen; a tributary Abraha.', '也门之总督；纳贡之阿布拉哈。'), HSOC),
        CC(g('C', 'Trade with the Roman world ended; coinage ceased.', '与罗马世界之贸易终止；钱币停铸。'), L('the coast lost to Arab raids.', '海岸失于阿拉伯人之袭。'),
           g('B', 'Refuge to the first Muslim emigrants; the church continued.', '庇护首批穆斯林移民；教会延续。'), THL, L('kings known from later lists.', '诸王见于后世王表。'), HSOC),
        CC(g('D', 'Isolation from the Red Sea; famine in the 9th century.', '与红海隔绝；9世纪饥荒。'), g('D', 'The Beja overran the north; Gudit sacked Aksum.', '贝扎人攻占北部；古迪特劫阿克苏姆。'),
           L('missions south of Angot.', '向安戈特以南传教。'), THL, L('a court moved inland to Kubar.', '内迁库巴尔之朝廷。'), g('D', 'War, plague and failed rains (the Coptic patriarchs).', '战乱、疫病与旱灾（科普特牧首）。'))],
  ZAG: [CC(L('highland farming and trade through Dahlak.', '高原农业与经达赫拉克之贸易。'), L('no recorded campaign.', '无征战记载。'),
           g('B', 'The church of Yemrehana Krestos.', '耶姆雷哈纳·克雷斯托斯教堂。'), g('B', 'Aksumite-style masonry in caves.', '洞穴中之阿克苏姆式砌筑。'), L('a contested succession by seniority.', '兄终弟及而有争。'), HSOC),
        CC(g('C', 'Land grants and pilgrim links to Jerusalem.', '土地赐予与通往耶路撒冷之朝圣联系。'), L('no recorded campaign.', '无征战记载。'),
           g('A', 'The eleven rock-hewn churches of Lalibela.', '拉利贝拉之十一座岩凿教堂。'), g('A', 'Monolithic churches carved from the living rock.', '自岩体整体凿出之教堂。'),
           g('B', 'Royal land grants of 1204 and 1225.', '1204年与1225年之王室土地赐予。'), HSOC),
        CC(L('trade shifting south to Zeila.', '贸易南移泽拉。'), g('D', 'Defeated by Damot; overthrown by Yekuno Amlak.', '败于达莫特；为耶库诺·阿姆拉克所推翻。'),
           g('B', 'Continued church building at Lalibela.', '拉利贝拉之教堂营建延续。'), g('B', 'Rock-hewn church building.', '岩凿教堂之营建。'), g('D', 'Lost control of the south to the Amhara lords.', '南部失于阿姆哈拉领主。'), HSOC)],
  SHE: [CC(g('C', 'Trade along the Muslim routes to Zeila.', '经穆斯林商路通泽拉之贸易。'), L('tribute to Damot.', '向达莫特纳贡。'),
           g('C', 'Arabic chronicle-keeping; conversions to Islam.', '阿拉伯文编年；改宗伊斯兰。'), ORDY, L('sultans succeeding in one house.', '同一家族内相继之苏丹。'), MSOC),
        CC(L('trade disrupted by civil war.', '贸易为内战所扰。'), g('D', 'Conquered by Ifat.', '为伊法特所征服。'), ORDY, ORDY,
           g('D', 'Repeated depositions between rival sultans.', '对立苏丹间之屡次废立。'), g('D', 'Drought of 1272 killed many of the aristocracy.', '1272年旱灾致众多贵族死亡。'))],
  IFA: [CC(g('B', 'Zeila\'s trade; coins in circulation (al-Umari).', '泽拉之贸易；钱币流通（乌马里）。'), g('B', '20,000 soldiers and 15,000 horsemen; conquered Shewa and Adal.', '兵两万、骑兵一万五千；征服舍瓦与阿达尔。'),
           ORDY, ORDY, g('C', 'Seven districts under a Walashma sultan.', '瓦拉什马苏丹治下之七区。'), MSOC),
        CC(g('B', 'Zeila\'s Red Sea trade continued.', '泽拉之红海贸易延续。'), g('C', 'Repeated risings and over twenty battles, mostly lost.', '屡次起事、二十余战，多败。'), ORDY, ORDY,
           g('C', 'Sultans installed among the house by the emperors.', '皇帝于王室中所立之苏丹。'), MSOC),
        CC(L('trade under constant war.', '战乱不断下之贸易。'), g('C', 'Hit-and-run raids; defeated at Zeila.', '游击袭扰；败于泽拉。'), ORDY, ORDY, L('one sultan to the end.', '一苏丹至终。'),
           g('D', 'Invasions and devastation of the Muslim lands.', '穆斯林地区之入侵与蹂躏。'))],
  ADA: [CC(g('B', 'Zeila\'s and Berbera\'s trade; Ming celadon imported.', '泽拉与柏培拉之贸易；进口明朝青瓷。'), g('B', 'Killed two emperors in battle (al-Maqrizi).', '阵斩两位皇帝（马格里齐）。'),
           g('B', 'Sultans renowned as saints in the Islamic world.', '诸苏丹在伊斯兰世界有圣者之名。'), ORDY, g('B', 'A capital at Dakkar; brothers succeeding in order.', '都达卡尔；兄弟依次继位。'), MSOC),
        CC(g('B', 'Trade under peace with Ethiopia.', '与埃塞俄比亚和平下之贸易。'), g('C', 'No campaigns; Eskender sacked Dakkar (1479) later.', '无征战；后埃斯肯德尔劫达卡尔（1479年）。'),
           ORDY, ORDY, g('C', 'A tributary sultan opposed by his emirs.', '受诸埃米尔反对之纳贡苏丹。'), MSOC),
        CC(g('B', 'Harar and Zeila trade; Yemeni arms imported.', '哈勒尔与泽拉之贸易；自也门进口武器。'), g('C', 'Mahfuz\'s raids, ended in defeat (1517).', '马赫福兹之袭掠，以败告终（1517年）。'),
           ORDY, ORDY, g('D', 'Emirs against sultans; five sultans in two years.', '埃米尔与苏丹相争；两年五易苏丹。'), MSOC),
        CC(g('C', 'Plunder and tribute from the conquered highlands.', '自所征服高原之劫掠与贡赋。'), g('A', 'Conquered most of Abyssinia with muskets and cannon.', '以火枪与火炮征服阿比西尼亚大部。'),
           g('B', 'Arab Faqih\'s Futuh al-Habasha.', '阿拉伯·法基赫之《征服阿比西尼亚》。'), g('B', 'Matchlocks and cannon used in the field.', '野战使用火绳枪与火炮。'),
           g('C', 'An imam ruling through a puppet sultan.', '伊玛目经傀儡苏丹统治。'), g('D', 'Massacres and forced conversions in the occupied lands.', '占领区之屠杀与强迫改宗。')),
        CC(g('C', 'Harar\'s trade amid wars.', '战乱中之哈勒尔贸易。'), g('C', 'Raids under Abbas and Nur; defeats in 1550.', '阿巴斯与努尔之袭掠；1550年之败。'),
           ORDY, g('B', 'The walls of Harar.', '哈勒尔城墙。'), g('C', 'An emir beside the last Walashma sultans.', '末代瓦拉什马苏丹侧之埃米尔。'), MSOC),
        CC(g('D', 'Famine; grain and salt prices soared.', '饥荒；谷物与盐价飞涨。'), g('D', 'Defeated by the Oromo and at the Webi (1576).', '败于奥罗莫人及韦比河（1576年）。'),
           g('C', 'Nur forged the Harari identity.', '努尔塑造哈勒尔认同。'), ORDY, g('D', 'Coups overthrew most rulers.', '政变推翻多数统治者。'), g('D', 'Famine with cannibalism reported (a contemporary source).', '饥荒，同时代资料记有人相食。'))],
  DAH: [CC(g('B', 'Red Sea transit trade and Medri Bahri\'s commerce; coins minted.', '红海过境贸易与梅德里·巴赫里之商业；铸币。'), L('no recorded wars.', '无战事记载。'),
           g('B', 'Over 260 Arabic tombstones of a cosmopolitan population.', '逾260方属于国际化人口之阿拉伯文墓碑。'), g('C', 'Cisterns for fresh water.', '淡水蓄水池。'), L('sultans with a na\'ib at Massawa.', '有驻马萨瓦纳伊卜之苏丹。'), MSOC),
        CC(g('C', 'Trade lost to Zeila.', '贸易失于泽拉。'), L('independence kept from the Rasulids.', '对拉苏勒王朝保持独立。'), ORDY, ORDY, ORDY, MSOC),
        CC(g('D', 'Pillaged by Zara Yaqob and the Portuguese.', '为扎拉·雅各布与葡萄牙所劫。'), g('D', 'Unable to resist the Portuguese; destroyed 1541.', '无力抵御葡萄牙；1541年被毁。'),
           ORDY, ORDY, g('D', 'Tributary to the Tahirids and the Portuguese.', '向塔希尔王朝与葡萄牙纳贡。'), MSOC)]}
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

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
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
