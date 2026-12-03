"""S190 — S3-G06-B6: the Neo-Hittite and Aramaean kingdoms, Phrygia, Lydia and Colchis, c. 1180–100 BCE. PROPOSED 2026-11-17 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-17-S190-G06-B6.md. Template: changes/S189_G06_B5.py. West Asia Rules R1–R8 a (standards v1.51); R3 a and the R3
clarification of S189 §11 (a kingdom known only from later tradition is i4 unless an outside record within about a century and archaeology
support it; then tier B, treated as Xia).

Batch (S184 plan): Colchis (P00029), Phrygia (P00030), Lydia (P00031): notes rewritten, re-phased, rulers checked and sourced, dated attributes,
per-phase measures and v2.1 ratings. Adds under R3 a (two successive rulers named in contemporary records): Carchemish (the Hittite line,
S187 §3), Melid, Gurgum, Kummuh, Pattin (Palistin), Hamath, Bit Agusi, Sam'al, Bit Adini, Que, Tabal; from the S184 tests (C076) Tuwana and
Atuna. Records: the other Tabalian kingdoms, Kundi and Sissu, Mugallu's Melid and Tabal, the Aramaean houses of the Jazira (C065), Qulha.
Crosswalks: "Neo-Hittite states" (composite), "Tabal Kingdom", "Phrygia", "Lydia", "Colchis".
Administrations (W10): none (every polity's land passes to Assyria, Persia or Pontus, all in the data).

Chronology: enwiki "List of Neo-Hittite kings" (after Bryce 2012, Payne 2012, Weeden 2013) row by row, with the kingdoms' articles; the Assyrian
synchronisms from the annals (Shalmaneser III 858–831, Adad-nirari III 805, Tiglath-Pileser III 743–732, Sargon II 720–708); Lydia after
Herodotus as enwiki gives it (Gyges c. 680–644).

Switches (recommendation first; see the report):
  D1 Kings installed by Assyria in Pattin (Sasi, 831) and Tabal (Hulli, c. 730): 'a' the kingdom ends at the installation (R3 a: "a ruler
     installed by the overlord fails V1"; neither is shown to be a prince of the house: Hulli is "son of a nobody" in the annals); the
     installed kings recorded i5_v1 | 'b' read as vassal kings; Pattin ends at the annexation of Unqi (738), Tabal at Ambaris's deportation (713).
  D2 Colchis (P00029, legacy c. 1250–100, tier A, founder Aeetes): 'a' kept as tier B under the S189 R3 clarification, treated as Xia: c. 550–
     c. 100 (the classical land of Colchis: Vani, the Achaemenid-era tribute, the kings over sceptuchies in Strabo), one phase, no later-tradition
     ruler rows (Kuji, Saulaces deleted), every uncertainty labelled | 'b' removed (no ruler before 300 named in a contemporary record; "Colchis"
     a political term for an alliance of tribes; Kohl and Tsetskhladze).
  D3 Phrygia's start: 'a' c. 740 BCE, Midas (Mita of Mushki in Sargon II's annals 717–709; the first attested ruler, S49 rule 2; Gordias known
     only from Greek tradition) | 'b' c. 900 BCE, the Early Phrygian citadel at Gordion (the new dendro chronology; Tumulus W c. 850), tier B.
  D4 Bit Bahiani (Guzana): 'a' recorded i4 (R3 test not met: Kapara's inscriptions name only his father Hadianu, Abi-salamu is named in 894 and
     their order is unknown; a province under Ashurnasirpal II) | 'b' added c. 900–870.
  D5 Hilakku (Rough Cilicia): 'a' recorded i4 (Pihirim c. 858, Sandasarme c. 662 and Appuashu of Pirindu 557 are not successive rulers; the
     Syennesis kings under Persia are left for B8) | 'b' added c. 705–545 (from Sargon II's death to Cyrus).
  D6 Que after Sargon II's death: 'a' a second span 705–c. 696 after a gap (Azatiwada restored Awariku's house; Sennacherib retook Tarsus and
     Ingira in 696; Karatepe; disputed) | 'b' noted only (Que ends 709).

Run from the repo root:  python changes/S190_G06_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S190_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S190')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
COL, PHR, LYD = 'P00029', 'P00030', 'P00031'
HIT, ASY, URA, MED, ACH, PON, DAM = 'P00017', 'P00026', 'P00061', 'P00071', 'P00085', 'P00112', 'P00033'
TAG = ('S3-G06-B6 (S190): ', 'S3-G06-B6（S190）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
LNH = ('enwiki "List of Neo-Hittite kings"', '英文维基“新赫梯诸王列表”')

PMH, PNC, LMD, OGZ, USK, NZK, LA6, LGY, FRM, PLK, PLG, SA4, LA14, CDS, WTW, LCK, OPZ, EJR, KRG, KTS, BMC, ZCA, ANA, BRA, OSG2, BAD, SG8 = (
    'penn_gordion_midas', 'penn_gordion_new_chronology', 'livius_midas', 'oracc_atae_guzana', 'usc_wsrp_kilamuwa', 'noegel_zakkur_2006',
    'livius_abc6', 'livius_gyges', 'frame_sargon_melid', 'pleiades_kammanu', 'pleiades_gurgum', 'oracc_saa04', 'livius_abc14',
    'cdli_shalmaneser_iii_palu', 'weeden_2010_tuwati', 'lanfranchi_cinekoy', 'oracc_riao_pazarcik', 'encjud_arpad', 'koroglu_qulha',
    'kohl_tsetskhladze_colchis', 'bmcr_braund_1995', 'zondervan_carchemish', 'anatolianarch_ivriz2', 'britannica_bit_adini',
    'oracc_aeb_sargon_ii_hamath', 'zondervan_shalmaneser', 'oracc_rinap_sargon_ii_008')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17)
for args in [
        (PMH, 'Penn Museum, Gordion Archaeological Project, "Midas in History & Legend" (read through a search extract)', 'https://penn.museum/sites/gordion/320-2', DATE,
         'Read through a search extract: the most reliable information about Midas comes from the contemporary records of Sargon II between 717 and 709 BCE; some texts imply that Midas had already begun his reign before Sargon\'s accession in 721; after an Assyrian governor invaded Phrygia, Midas sent tribute.'),
        (PNC, 'Penn Museum, Gordion Archaeological Project, "The New Chronology at Gordion" (read through a search extract)', 'https://penn.museum/sites/gordion/?p=25', DATE,
         'Read through a search extract: Young dated the Destruction Level c. 700 and linked it to Strabo\'s Cimmerian invasion at the end of Midas\'s reign; in 2001 Manning, Kromer, Kuniholm and Newton raised the felling date of the logs of Tumulus MM from 718 +/-1 to 740 +4/-7.'),
        (LMD, 'Livius.org, "Midas" and "Tomb of Midas" (read through search extracts)', 'https://livius.org/person/midas', DATE,
         'Read through search extracts: the timber of Gordium\'s Great Tumulus is dendrochronologically dated to about 740 BCE, so the deceased cannot be the Mita of "Muski" who asked Assyrian support in 710/709; Midas is mentioned several times in Sargon\'s Annals between 717 and 709.'),
        (OGZ, 'Oracc, Assyrian Empire Builders / ATAE, "Guzana" (read through a search extract)', 'https://oracc.museum.upenn.edu/atae/guzana/', DATE,
         'Read through a search extract: in the early first millennium BC Guzana was the capital of the regional kingdom of Bit-Bahiani ("House of Bahianu") before the area was integrated into the Assyrian Empire as the province of Guzana during the reign of Ashurnasirpal II (882–859 BC); Adda-it\'i is "king" in the Aramaic and "governor of Guzana" in the Akkadian version of the Tell Fekheriye statue.'),
        (USK, 'USC West Semitic Research Project, "Kilamuwa" (dornsife.usc.edu; read through a search extract)', 'https://dornsife.usc.edu/wsrp/?p=330', DATE,
         'Read through a search extract: Kilamuwa\'s inscription names his four predecessors: Gabbar, the founder of Aramean kingship at Yaudy/Sam\'al, Bamah, his father Hayya and his brother Shail; after Kilamuwa six more kings ruled Sam\'al.'),
        (NZK, 'S. B. Noegel, "The Zakkur Inscription", in M. W. Chavalas (ed.), The Ancient Near East: Historical Sources in Translation (2006) (faculty.washington.edu PDF; read through a search extract)', 'https://faculty.washington.edu/snoegel/PDFs/articles/Noegel%2047%20-%20ANEHST%202006b.pdf', DATE,
         'Read through a search extract: the basalt stele of Zakkur, king of Hamath and Lu\'ash, found at Afis in 1903; a confederation led by "Bar-Hadad, son of Hazael, king of Damascus" (796–770 BCE), including Bar-Gush, besieged Hazrach.'),
        (LA6, 'Livius.org, ABC 6 (Neriglissar Chronicle) (read through a search extract)', 'https://livius.org/sources/content/mesopotamian-chronicles-content/abc-6-neriglissar-chronicle', DATE,
         'Read through a search extract: in his third year (557/556) Appuasu, the king of Pirindu, mustered a large army to plunder Syria; Neriglissar marched to Hume (Cilicia) against him, captured Ura, the royal city, but Appuasu fled.'),
        (LGY, 'Livius.org, "Gyges of Lydia" (read through a search extract)', 'https://www.livius.org/articles/person/gyges/', DATE,
         'Read through a search extract: Gyges, first king of the Mermnad dynasty, reigned from c. 680 to 644; he defeated the Cimmerians in 679.'),
        (FRM, 'G. Frame, "A \'new\' cylinder inscription of Sargon II of Assyria from Melid" (journal.fi; read through search extracts)', 'https://journal.fi/store/article/view/52451/16262', DATE,
         'Read through search extracts: at some point prior to 711 Sargon removed Gunzinanu, ruler of the land of Kammanu, from his royal city of Melid and replaced him with Tarhunazi; in 711 the lands of Kammanu and Gurgum were resettled and turned into an Assyrian province under one of Sargon\'s eunuchs.'),
        (PLK, 'Pleiades, "Kammanu/Meliddu (kingdom)" (J. Novotny; read through a search extract)', 'https://pleiades.stoa.org/places/319432673', DATE,
         'Read through a search extract: according to A. Bagg (RGTC 7/1), Kammanu (Melid) was made an Assyrian province in 712 BC by Sargon II; Til-garimmu became the seat of an Assyrian governor.'),
        (PLG, 'Pleiades, "Marqasi (province)" and "Gurgum (kingdom)" (J. Novotny; read through a search extract)', 'https://pleiades.stoa.org/places/357078915', DATE,
         'Read through a search extract: Gurgum became an Assyrian province after Sargon II captured its capital Marqasi in 711 BC; the governor of Marqasi was eponym in 682.'),
        (SA4, 'Oracc, State Archives of Assyria 4, ch. 1 "Queries relating to Asia Minor and Cappadocia (reign of Esarhaddon)" (read through a search extract)', 'https://oracc.museum.upenn.edu/saao/saa04/pager', DATE,
         'Read through a search extract: queries on whether the king of Phrygia or Mugallu would attack a fortress of Melid, on Mugallu of Melid, and on "Mugallu or Iskallu".'),
        (LA14, 'Livius.org, ABC 14 (Esarhaddon Chronicle) (read through a search extract)', 'https://www.livius.org/sources/content/mesopotamian-chronicles-content/abc-14-esarhaddon-chronicle/', DATE,
         'Read through a search extract: the head of the king of Sidon was conveyed to Assyria; in the sixth year the army of Assyria marched to Milidu and encamped against Mugallu.'),
        (CDS, 'CDLI wiki, "Palûs of Salmaneser III" (cdli.ox.ac.uk; read through a search extract)', 'https://cdli.ox.ac.uk/wiki/palu_shalmaneser_iii', DATE,
         'Read through a search extract: 831 (palû 26): campaigns to Que and to Der; 829 (palû 28): campaigns to Unqi and to Patin.'),
        (WTW, 'M. Weeden, "Tuwati and Wasusarma: imitating the behaviour of Assyria", Iraq 72 (2010) (academia.edu record and core.ac.uk issue; read through search extracts)', 'https://www.academia.edu/46316875', DATE,
         'Read through search extracts: Wasusarma, a Tabalian king, was removed by Tiglath-Pileser III between 732 and 729 BC; his father Tuwati is referred to in external sources from 836 BC; Uassurme appears in Tiglath-Pileser III\'s annals for 738 and 732.'),
        (LCK, 'G. B. Lanfranchi, "A happy son of the king of Assyria: Warikas and the Çineköy bilingual (Cilicia)" (journal.fi; read through a search extract)', 'https://journal.fi/store/article/view/52457/16267', DATE,
         'Read through a search extract: in the Çineköy bilingual Warikas is king of Hiyawa; he is Awarikus of the Karatepe bilingual and Urikki, king of Que, of the Assyrian texts of Tiglath-pileser III (745–727) and Sargon II (721–705).'),
        (OPZ, 'Oracc RIAo, Adad-narari III 03 (Pazarcık stele) (read through a search extract)', 'https://oracc.museum.upenn.edu/riao/ria5/Adad-narariIII/Texts1-21/index.html', DATE,
         'Read through a search extract: the stele found near Maraş records the establishment of a border between the states of Kummuh and Gurgum by Adad-narari III and his field marshal Samsi-ilu; Semiramis is named on it.'),
        (EJR, 'Encyclopaedia Judaica, "Arpad" (encyclopedia.com; read through a search extract)', 'https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/arpad', DATE,
         'Read through a search extract: Arpad (Tell Rifa\'at), capital of the Aramean kingdom Bit-Agusi; in 858 Arame, king of Arpad, paid a levy to Shalmaneser III; its kings led the eighth-century resistance to Assyria.'),
        (KRG, 'K. Köroğlu, "The Northward Expansion of the Kingdom of Urartu and the Historical Geography of the Land of Qulha", Belleten (read through search extracts)', 'https://belleten.gov.tr/ozet/2574/eng', DATE,
         'Read through search extracts: under Sarduri II the land of Qulha was added to the domains raided by Urartu; Qulha has been identified with Colchis up to now; no Urartian finds have been documented in the lower Çoruh valley (old Colchis).'),
        (KTS, 'P. L. Kohl and G. R. Tsetskhladze, "Nationalism, politics and the practice of archaeology in the Caucasus" (1995), as reproduced on abkhazworld.com (read through a search extract)', 'https://www.abkhazworld.com/aw/analysis/1989-greeks-and-georgians-in-ancient-colchis-by-philip-l-kohl-and-gocha-r-tsetskhladze', DATE,
         'Read through a search extract: Strabo writes that "the kings, ruling over a land divided up into skeptouchs, enjoyed a moderate degree of power" (11.2.18); "Colchis" was a political term, an alliance of numerous tribes and not a unified, centralized kingdom.'),
        (BMC, 'Bryn Mawr Classical Review 1995.04.05, review of D. Braund, Georgia in Antiquity: a history of Colchis and Transcaucasian Iberia, 550 BC–AD 562 (1994) (read through a search extract)', 'https://bmcr.brynmawr.edu/?p=20518', DATE,
         'Read through a search extract: Braund focuses on Colchis; on the problem of a native Colchian kingdom he marshals the evidence for his hypotheses, but definitive answers still lie far in the future; the rich sites of Vani and Sairkhe.'),
        (ZCA, 'Zondervan Encyclopedia of the Bible, "Carchemish" (biblegateway.com; read through a search extract)', 'https://mobi.biblegateway.com/resources/encyclopedia-of-the-bible/Carchemish', DATE,
         'Read through a search extract: the kings of Carchemish are known from their own hieroglyphic inscriptions and from the Neo-Assyrian annals (Ini-Teshub c. 1110, Katuwas c. 900, Sangara); the last independent king, Pisiris, was captured by Sargon II c. 717 and replaced by an Assyrian governor.'),
        (ANA, 'Anatolian Archaeology, "Luwian-Hittite inscription reveals the ancient name of the İvriz spring" (2026; read through a search extract)', 'https://www.anatolianarchaeology.net/?p=8414', DATE,
         'Read through a search extract: the İVRİZ 2 stele names Warpalawa, king of Tuwana, son of Muwaharani I, of a dynasty that includes Saruwani and his own son Muwaharani II; he is the Urballa of the Assyrian records under Tiglath-pileser III and Sargon II.'),
        (BRA, 'Encyclopaedia Britannica, "Bit-Adini" (read through a search extract)', 'https://www.britannica.com/place/Bit-Adini', DATE,
         'Read through a search extract: an Aramaean kingdom on both sides of the middle Euphrates south of Carchemish, probably founded in the 10th century BC, conquered by the Assyrians under Shalmaneser III in 856; its capital Til Barsib was renamed Kar-Shulmanashared.'),
        (OSG2, 'Assyrian Empire Builders (Oracc, UCL), "Sargon II, king of Assyria (721–705 BC)" (read through a search extract)', 'https://oracc.museum.upenn.edu/saao/aebp/essentials/kings/sargonii/index.html', DATE,
         'Read through a search extract: the citadel of Hama is the mound of ancient Hamat, which Sargon II destroyed in 720 BC; the plunder of Carchemish filled Sargon\'s coffers.'),
        (BAD, 'Zondervan Encyclopedia of the Bible, "Shalmaneser" (biblegateway.com; read through a search extract)', 'https://www.biblegateway.com/resources/encyclopedia-of-the-bible/Shalmaneser', DATE,
         'Read through a search extract: three expeditions were needed to neutralise Bit-Adini; its capital Til-Barsip was captured in 856 and renamed Kar-Shalmaneser.'),
        (SG8, 'Oracc RINAP 2, Sargon II 008 (read through a search extract)', 'https://oracc.museum.upenn.edu/rinap/Q006489', DATE,
         'Read through a search extract: "I did away with the kingship of Tarhu-lara of the city Marqasa (and) at the same time made the wide land Gurgum, to its full extent, part of the territory of Assyria; I set a eunuch of mine as provincial governor over it."')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points marked)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.carchemish', 'Carchemish', '卡尔凯美什', 'Karkamış / Jarabulus', '卡尔卡姆什／杰拉布卢斯', 'TUR', '36.829', '38.016', 'Q283680', 'The Euphrates ford city of the Great Kings and of the houses of Suhi and Astiruwa', '幼发拉底河渡口城市，大王及苏希、阿斯提鲁瓦两家之都'),
        ('place.melid', 'Melid', '梅利德', 'Arslantepe, Malatya', '马拉蒂亚阿斯兰特佩', 'TUR', '38.382', '38.361', 'Q705132', 'Capital of Kammanu (Luwian Malizi)', '卡马努（卢维语马利齐）之都'),
        ('place.marqas', 'Marqas', '马尔卡斯', 'Kahramanmaraş', '卡赫拉曼马拉什', 'TUR', '37.583', '36.933', 'Q134703', 'Capital of Gurgum, "the Kurkumaean city" (point of the modern city)', '古尔古姆之都，“库尔库马之城”（取现代城市坐标）'),
        ('place.kummuh', 'Kummuh', '库穆赫', 'Samsat (flooded)', '萨姆萨特（已淹没）', 'TUR', '37.579', '38.481', 'Q667098', 'Capital of Kummuh, classical Samosata (point of modern Samsat)', '库穆赫之都，古典时代之萨莫萨塔（取现代萨姆萨特坐标）'),
        ('place.kunulua', 'Kunulua', '库努卢阿', 'Tell Tayinat', '塔伊纳特丘', 'TUR', '36.248', '36.376', 'Q907974', 'Capital of Palistin and Pattin (Kinalua, Calneh)', '帕利斯廷与帕廷之都（基纳卢阿、甲尼）'),
        ('place.hamath', 'Hamath', '哈马', 'Hama', '哈马', 'SYR', '35.135', '36.75', 'Q173545', 'Royal city of the kingdom of Hamath, on the citadel mound', '哈马王国之王城，位于城堡土丘'),
        ('place.arpad', 'Arpad', '阿尔帕德', 'Tell Rifaat', '塔尔里法特', 'SYR', '36.473', '37.097', 'Q7697511', 'Capital of Bit Agusi', '比特-阿古西之都'),
        ('place.samal', "Sam'al", '萨马勒', 'Zincirli Höyük', '津吉尔利丘', 'TUR', '37.104', '36.679', 'Q1039186', "Royal city of Sam'al (Yadiya)", '萨马勒（亚迪亚）之王城'),
        ('place.til_barsip', 'Til Barsip', '提尔-巴尔西普', 'Tell Ahmar', '艾哈迈尔丘', 'SYR', '36.674', '38.12', 'Q176458', 'Masuwari, capital of Bit Adini (hand point, approximate)', '马苏瓦里，比特-阿迪尼之都（手定坐标，约略）'),
        ('place.tyana', 'Tuwana', '图瓦纳', 'Kemerhisar (Tyana)', '凯梅尔希萨尔（提亚纳）', 'TUR', '37.848', '34.611', 'Q1423615', 'Capital of the kingdom of Tuwana, classical Tyana', '图瓦纳王国之都，古典时代之提亚纳'),
]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
if A2:
    d.add_term('places', id='place.vani', en='Vani', zh='瓦尼', modern_en='Vani', modern_zh='瓦尼', country='GEO', lat='42.085', lon='42.503', wikidata='Q1011003', source=W,
               note_en='The temple city of Colchis, 8th–1st century BCE (point of the modern town)', note_zh='科尔喀斯之神庙城，前8—前1世纪（取现代城镇坐标）')
for pid_, lat, lon, qid in (('place.gordion', '39.65', '31.978', 'Q542854'), ('place.sardis', '38.488', '28.04', 'Q232615'),
                            ('place.adana', '37', '35.321', 'Q38545'), ('place.aleppo', '36.2', '37.16', 'Q41183')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S190)')
if not A4:
    d.add_term('places', id='place.guzana', en='Guzana', zh='古扎纳', modern_en='Tell Halaf', modern_zh='哈拉夫丘', country='SYR', lat='36.827', lon='40.040', wikidata='',
               source=W, note_en='Capital of Bit Bahiani (hand point, approximate)', note_zh='比特-巴希阿尼之都（手定坐标，约略）')

# ------------------------------------------------------------------ 1. adds (S184 C046, C047, C062, C072, C056, C060, C073, C066, C063, C070, C069; C076 tests; D4, D5)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
R3T = ('Two successive rulers in contemporary records: ', '同时代记载所载相继两王：')

# --- Carchemish (C046; the Hittite line, S187 §3)
CAR = add('car', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Carchemish', 'name_zh': '卡尔凯美什', 'enwiki': 'Carchemish', 'wikidata': 'Q283680',
                  'founder_en': 'Kuzi-Teshub', 'founder_zh': '库济-特舒卜'},
          [SP(-1180, -717, 'enwiki;' + ZCA,
              'S184 C046 (R3 a). The Neo-Hittite kingdom of Carchemish on the Euphrates ford. Starts c. 1180 BCE, when the Hittite kingdom ended (P00017; Hattusa abandoned) and Kuzi-Teshub, son of Talmi-Teshub, the last Hittite viceroy of Carchemish and a descendant of Suppiluliuma I, ruled on as "Great King": the viceregal line of S187 §3 becomes a kingdom of its own (R3 of §3.1: historiography treats Neo-Hittite Carchemish as a distinct state). His "mini-empire" reached from south-east Anatolia to the Euphrates bend and Melid until c. 975, when it shrank to a city-state round Carchemish; the house of Suhi (c. 975–848; Katuwa\'s monuments) and the house of Astiruwa (c. 848–717; the regent Yariri, Kamani\'s Kubaba stele) followed. Sangara paid tribute to Ashurnasirpal II and Shalmaneser III; Assyrian records are silent on the city until the mid-8th century. Ends in 717 BCE, when Sargon II captured Pisiri and made Carchemish a province. ' + R3T[0] + 'Katuwa and his father Suhi II (Luwian inscriptions); Yariri and Kamani (the relief and the Kubaba stele). Reigns after enwiki\'s "List of Neo-Hittite kings" (dates of the 12th–10th centuries are estimates). ' + T_A[0] + 'first contemporary record c. 1110 (Ini-Teshub in Tiglath-Pileser I\'s annals); the Great Kings\' own inscriptions.',
              'S184 C046（R3 a）。幼发拉底河渡口之新赫梯卡尔凯美什王国。约前1180年为始：是年赫梯王国亡（P00017；哈图沙被弃），赫梯末任卡尔凯美什副王塔尔米-特舒卜之子、苏庇路里乌玛一世之后裔库济-特舒卜继续以“大王”统治：S187 §3所述之副王系成为独立王国（§3.1之R3：史学界视新赫梯卡尔凯美什为独立国家）。其“小帝国”自安纳托利亚东南延至幼发拉底河曲与梅利德，约前975年后缩为以卡尔凯美什为中心之城邦；继有苏希家（约前975—前848年；卡图瓦之纪念建筑）与阿斯提鲁瓦家（约前848—前717年；摄政亚里里，卡马尼之库巴巴碑）。桑加拉向亚述纳西尔帕二世与沙尔马那塞尔三世纳贡；至8世纪中叶亚述记载罕及此城。前717年止：萨尔贡二世俘皮西里，以卡尔凯美什为行省。' + R3T[1] + '卡图瓦及其父苏希二世（卢维语铭文）；亚里里与卡马尼（浮雕与库巴巴碑）。在位年代依英文维基“新赫梯诸王列表”（前12—前10世纪之年代为估计）。' + T_A[1] + '最早同时代记载约为前1110年（提格拉-帕拉萨尔一世年代记载伊尼-特舒卜）；大王之自身铭文。', cert='probable', ep='')],
          [P(-1180, -975, 'The Great Kings of Kuzi-Teshub\'s house', '库济-特舒卜家之大王',
             'From Kuzi-Teshub (c. 1180 BCE): the Hittite line as Great Kings over south-east Anatolia, the Euphrates bend and Melid, Ini-Teshub\'s tribute to Tiglath-Pileser I, until the house of Suhi (c. 975 BCE).',
             '自库济-特舒卜（约前1180年）起：赫梯王系以大王身份统治安纳托利亚东南、幼发拉底河曲与梅利德，伊尼-特舒卜向提格拉-帕拉萨尔一世纳贡，至苏希家（约前975年）止。'),
           P(-975, -848, 'The house of Suhi', '苏希家',
             'From Suhi I (c. 975 BCE): a city-state round Carchemish, Katuwa\'s building programme and the Long Wall reliefs, Sangara\'s tribute to Ashurnasirpal II and Shalmaneser III, until the house of Astiruwa (c. 848 BCE).',
             '自苏希一世（约前975年）起：以卡尔凯美什为中心之城邦，卡图瓦之营建与长墙浮雕，桑加拉向亚述纳西尔帕二世与沙尔马那塞尔三世纳贡，至阿斯提鲁瓦家（约前848年）止。'),
           P(-848, -717, 'The house of Astiruwa', '阿斯提鲁瓦家',
             'From Astiruwa (c. 848 BCE): the regency of Yariri, Kamani\'s Kubaba stele, trade with the west, Pisiri\'s tribute to Tiglath-Pileser III and his contacts with Midas, until Sargon II took the city (717 BCE).',
             '自阿斯提鲁瓦（约前848年）起：亚里里摄政，卡马尼之库巴巴碑，与西方之贸易，皮西里向提格拉-帕拉萨尔三世纳贡并与弥达斯往来，至萨尔贡二世取城（前717年）止。')],
          'enwiki;' + ZCA, TAG[0] + 'S184 C046 added (R3 a)')

# --- Melid (C047)
MEL = add('mel', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Melid', 'name_zh': '梅利德', 'enwiki': 'Kammanu', 'wikidata': 'Q6358817',
                  'founder_en': 'PUGNUS-mili I', 'founder_zh': '普格努斯-米利一世'},
          [SP(-1150, -712, 'enwiki;' + PLK + ';' + FRM,
              'S184 C047 (R3 a). The Neo-Hittite kingdom of Kammanu (Luwian Malizi) round Melid (Arslantepe). Starts c. 1150 BCE, when Kuzi-Teshub\'s realm divided after his death and his son PUGNUS-mili I received Malizi as "country-lord"; his son Runtiya took the title of king (a branch of the Carchemish house, not an equal partition: Carchemish continues). PUGNUS-mili II (Allumari) paid tribute to Tiglath-Pileser I (c. 1110); later Luwian dynasties ruled in the 10th century; Lalli paid tribute to Shalmaneser III (853–835); in the 8th century Melid was tributary to Urartu (Hilaruada, Sulumal) and then Assyria. Sargon II removed Gunzinanu (c. 719) and set up Tarhunazi, possibly his son (a native king: investiture, as for Hoshea in S189); Tarhunazi turned to Midas. Ends in 712 BCE, when Sargon II took Melid and made Kammanu a province (Bagg; Frame). ' + R3T[0] + 'Runtiya and his brother Arnuwanti I (their inscriptions); Gunzinanu and Tarhunazi (Sargon II). ' + T_A[0] + 'first contemporary record c. 1110 (Allumari in Tiglath-Pileser I\'s annals); the Lion Gate and Gürün inscriptions.',
              'S184 C047（R3 a）。梅利德（阿斯兰特佩）周围之新赫梯卡马努王国（卢维语马利齐）。约前1150年为始：库济-特舒卜死后其国分治，其子普格努斯-米利一世以“国主”领马利齐；其子伦提亚称王（卡尔凯美什王家之支系，非诸子均分：卡尔凯美什延续）。普格努斯-米利二世（阿卢马里）向提格拉-帕拉萨尔一世纳贡（约前1110年）；10世纪其后诸卢维王朝相继；拉利向沙尔马那塞尔三世纳贡（前853—前835年）；8世纪梅利德先后为乌拉尔图（希拉鲁阿达、苏卢马尔）与亚述之纳贡者。萨尔贡二世废衮齐纳努（约前719年），立或为其子之塔尔胡纳齐（本国之人：属册封，如S189之何细亚）；塔尔胡纳齐转投弥达斯。前712年止：萨尔贡二世取梅利德，以卡马努为行省（巴格；弗雷姆）。' + R3T[1] + '伦提亚及其弟阿尔努万提一世（其铭文）；衮齐纳努与塔尔胡纳齐（萨尔贡二世）。' + T_A[1] + '最早同时代记载约为前1110年（提格拉-帕拉萨尔一世年代记载阿卢马里）；狮门与居伦铭文。', cert='probable', ep='')],
          [P(-1150, -1000, 'Kuzi-Teshub\'s descendants', '库济-特舒卜之后裔',
             'From PUGNUS-mili I (c. 1150 BCE): the country-lords who became kings, Runtiya\'s Gürün inscription, tribute to Tiglath-Pileser I, the Lion Gate reliefs, until the later dynasties (c. 1000 BCE).',
             '自普格努斯-米利一世（约前1150年）起：国主改称为王，伦提亚之居伦铭文，向提格拉-帕拉萨尔一世纳贡，狮门浮雕，至其后诸王朝（约前1000年）止。'),
           P(-1000, -853, 'The later Luwian dynasties', '其后之卢维王朝',
             'From c. 1000 BCE: the dynasty of Taras (CRUS+RA/I-sa) and Halpasulupi and the kings Suwarimi and Mariti, known from inscriptions, until Lalli\'s tribute to Shalmaneser III (853 BCE).',
             '自约前1000年起：塔拉斯（CRUS+RA/I-sa）与哈尔帕苏卢皮之王朝及苏瓦里米、马里提诸王，见于铭文，至拉利向沙尔马那塞尔三世纳贡（前853年）止。'),
           P(-853, -712, 'Between Urartu and Assyria', '乌拉尔图与亚述之间',
             'From Lalli (853 BCE): tribute to Shalmaneser III, Urartian overlordship under Hilaruada, Sulumal\'s defeat with Sarduri II (743), Gunzinanu and Tarhunazi, until Sargon II took Melid (712 BCE).',
             '自拉利（前853年）起：向沙尔马那塞尔三世纳贡，希拉鲁阿达时受乌拉尔图宗主，苏卢马尔随萨尔杜里二世战败（前743年），衮齐纳努与塔尔胡纳齐，至萨尔贡二世取梅利德（前712年）止。')],
          'enwiki;' + PLK, TAG[0] + 'S184 C047 added (R3 a)')

# --- Gurgum (C062)
GUR = add('gur', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Gurgum', 'name_zh': '古尔古姆', 'enwiki': 'Gurgum', 'wikidata': 'Q143737',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-1000, -711, 'enwiki;' + PLG + ';' + SG8,
              'S184 C062 (R3 a). The Neo-Hittite kingdom of Kurkuma (Assyrian Gurgum) round Marqas (Maraş). Starts c. 1000 BCE with its earliest attested ruler, Astuwaramanza (late 11th or 10th century; the dynasty is known from its kings\' Luwian inscriptions, which name their fathers), S49 rule 2; Larama I\'s reconstruction (c. 950) is the first recorded event. Muwatalli II submitted to Shalmaneser III (858) with his daughter as tribute; Halparuntiya II campaigned against Hirika; Halparuntiya III attacked Kummuh and Adad-nirari III fixed the frontier (805, the Pazarcık stele); Tarhulara joined Sarduri II and Mati\'ilu (743), was pardoned and paid tribute. Ends in 711 BCE: Tarhulara\'s son Muwatalli III killed him and took the throne, and Sargon II "did away with the kingship of Tarhulara" and made Gurgum the province of Marqas. ' + R3T[0] + 'Muwatalli II and his son Halparuntiya II (their inscriptions; Shalmaneser III). ' + T_A[0] + 'first contemporary record 858 (Shalmaneser III); Luwian inscriptions from the 10th century.',
              'S184 C062（R3 a）。马尔卡斯（马拉什）周围之新赫梯库尔库马王国（亚述称古尔古姆）。约前1000年为始，以其最早可考之王阿斯图瓦拉曼扎为首（前11世纪末或前10世纪；王朝见于诸王卢维语铭文，各载其父），S49第2条；拉拉马一世之重建（约前950年）为最早所载之事。穆瓦塔利二世向沙尔马那塞尔三世称臣（前858年），以其女为贡；哈尔帕伦提亚二世征希里卡；哈尔帕伦提亚三世攻库穆赫，阿达德-尼拉里三世定其边界（前805年，帕扎尔哲克石碑）；塔尔胡拉拉附萨尔杜里二世与马提-伊卢（前743年），获赦而纳贡。前711年止：塔尔胡拉拉之子穆瓦塔利三世弑父自立，萨尔贡二世“废塔尔胡拉拉之王位”，以古尔古姆为马尔卡斯行省。' + R3T[1] + '穆瓦塔利二世及其子哈尔帕伦提亚二世（其铭文；沙尔马那塞尔三世）。' + T_A[1] + '最早同时代记载为前858年（沙尔马那塞尔三世）；前10世纪起之卢维语铭文。', cert='probable', ep='')],
          [P(-1000, -858, 'The Luwian kings of Kurkuma', '库尔库马之卢维诸王',
             'From Astuwaramanza (c. 1000 BCE): the dynasty of Muwatalli I, Larama I\'s replanting of crops and vineyards and Halparuntiya I, until Muwatalli II submitted to Shalmaneser III (858 BCE).',
             '自阿斯图瓦拉曼扎（约前1000年）起：穆瓦塔利一世之王朝，拉拉马一世复植农田与葡萄园，哈尔帕伦提亚一世，至穆瓦塔利二世向沙尔马那塞尔三世称臣（前858年）止。'),
           P(-858, -743, 'Assyrian tributaries', '亚述之纳贡者',
             'From Muwatalli II\'s submission (858 BCE): tribute to Shalmaneser III, Halparuntiya II\'s campaigns, Halparuntiya III\'s war with Kummuh and the Pazarcık frontier (805), the coalition against Zakkur, until Tarhulara joined Urartu (743 BCE).',
             '自穆瓦塔利二世称臣（前858年）起：向沙尔马那塞尔三世纳贡，哈尔帕伦提亚二世之征战，哈尔帕伦提亚三世与库穆赫之战及帕扎尔哲克边界（前805年），反扎库尔之联盟，至塔尔胡拉拉附乌拉尔图（前743年）止。'),
           P(-743, -711, 'Tarhulara', '塔尔胡拉拉',
             'From Tarhulara\'s defeat with Sarduri II (743 BCE): a hundred towns destroyed, pardon and tribute to Tiglath-Pileser III (738, 732), until his murder by his son and Sargon II\'s annexation (711 BCE).',
             '自塔尔胡拉拉随萨尔杜里二世战败（前743年）起：百城被毁，获赦而向提格拉-帕拉萨尔三世纳贡（前738、前732年），至其为子所弑与萨尔贡二世吞并（前711年）止。')],
          'enwiki;' + PLG, TAG[0] + 'S184 C062 added (R3 a)')

# --- Kummuh (C072)
KUM = add('kum', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kummuh', 'name_zh': '库穆赫', 'enwiki': 'Kummuh', 'wikidata': 'Q1792017',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-866, -708, 'enwiki;' + OPZ,
              'S184 C072 (R3 a). The Neo-Hittite kingdom of Kummuh (classical Commagene) on the west bank of the upper Euphrates, with its capital at Kummuh (Samosata). Starts in 866 BCE, its first record, when Qatazilu (Hattusili) paid tribute to Ashurnasirpal II (S187 D1 a). A peaceful tributary of Assyria for a century: Suppiluliuma (Ushpilulume) asked Adad-nirari III\'s help against Attar-shumki\'s coalition and received the frontier with Gurgum (805; the Pazarcık stele, renewed in 773); Kushtashpi paid tribute to Sarduri II and joined the Urartian alliance against Tiglath-Pileser III (743), was pardoned and paid tribute (738, 732). Sargon II gave Melid to Muwatalli (712). Ends in 708 BCE, when Sargon II accused Muwatalli of siding with Urartu, deported the royal family and made Kummuh a province. ' + R3T[0] + 'Suppiluliuma and his son Hattusili II (the Boybeypınarı and Malpınarı inscriptions). ' + T_A[0] + 'first contemporary record 866 (Ashurnasirpal II).',
              'S184 C072（R3 a）。幼发拉底河上游西岸之新赫梯库穆赫王国（古典时代之科马基尼），都库穆赫（萨莫萨塔）。以前866年为始，即最早记载：是年卡塔齐卢（哈图西里）向亚述纳西尔帕二世纳贡（S187 D1 a）。百年间为亚述之和平纳贡者：苏庇路里乌玛（乌什皮卢卢梅）求阿达德-尼拉里三世援助以抗阿塔尔-舒姆基之联盟，获与古尔古姆之边界（前805年，帕扎尔哲克石碑，前773年重申）；库什塔什皮向萨尔杜里二世纳贡，并加入乌拉尔图反提格拉-帕拉萨尔三世之联盟（前743年），获赦而纳贡（前738、前732年）。萨尔贡二世以梅利德予穆瓦塔利（前712年）。前708年止：萨尔贡二世指穆瓦塔利通乌拉尔图，迁其王族，以库穆赫为行省。' + R3T[1] + '苏庇路里乌玛及其子哈图西里二世（博伊贝伊珀纳尔与马尔珀纳尔铭文）。' + T_A[1] + '最早同时代记载为前866年（亚述纳西尔帕二世）。', cert='probable', sp='', ep='')],
          [P(-866, -805, 'Qatazilu and Kundashpi', '卡塔齐卢与昆达什皮',
             'From Qatazilu\'s tribute to Ashurnasirpal II (866 BCE): submission to Shalmaneser III (858, 857) and Kundashpi at Pitru (853), until Suppiluliuma\'s appeal to Adad-nirari III (805 BCE).',
             '自卡塔齐卢向亚述纳西尔帕二世纳贡（前866年）起：向沙尔马那塞尔三世称臣（前858、前857年），昆达什皮于皮特鲁（前853年），至苏庇路里乌玛求援于阿达德-尼拉里三世（前805年）止。'),
           P(-805, -750, 'Suppiluliuma and Hattusili II', '苏庇路里乌玛与哈图西里二世',
             'From the Pazarcık frontier (805 BCE): Suppiluliuma\'s long reign as Assyria\'s ally, the frontier renewed by Shamshi-ilu (773), Hattusili II\'s rock inscriptions, until Sarduri II\'s attack (c. 750 BCE).',
             '自帕扎尔哲克边界（前805年）起：苏庇路里乌玛长期为亚述之盟友，沙姆希-伊卢重申边界（前773年），哈图西里二世之摩崖铭文，至萨尔杜里二世来攻（约前750年）止。'),
           P(-750, -708, 'Kushtashpi and Muwatalli', '库什塔什皮与穆瓦塔利',
             'From Sarduri II\'s attack (c. 750 BCE): tribute to Urartu, the alliance of 743 and pardon, tribute to Tiglath-Pileser III, Melid granted to Muwatalli (712), until Sargon II\'s annexation (708 BCE).',
             '自萨尔杜里二世来攻（约前750年）起：向乌拉尔图纳贡，前743年之联盟与获赦，向提格拉-帕拉萨尔三世纳贡，梅利德赐予穆瓦塔利（前712年），至萨尔贡二世吞并（前708年）止。')],
          'enwiki;' + OPZ, TAG[0] + 'S184 C072 added (R3 a)')

# --- Pattin (Palistin) (C056; D1)
PT_E = -831 if A1 else -738
PAT_EN = ('S184 C056 (R3 a). The Neo-Hittite kingdom of Palistin (Walastin), later Pattin or Unqi, in the Amuq plain with its capital at Kunulua (Tell Tayinat). '
          'Starts c. 1050 BCE with Taita, "king of Palistin", whose inscriptions stand in the Storm-god temple of Aleppo and near Hama (11th century; a second Taita '
          'may have ruled in the 10th); his realm reached from the Amuq to Aleppo and Shaizar and broke up into Pattin, Bit Agusi and Hamath (Singer). Manana and '
          'his son Suppiluliuma I (the Arsuz stelae) and Halparuntiya I ruled Pattin in the 10th century; Lubarna I paid tribute to Ashurnasirpal II, Suppiluliuma II '
          'led the coalition against Shalmaneser III (858) and Halparuntiya II paid tribute (857–853). In 831 the people killed Lubarna II and made Surri king; '
          'Shalmaneser III\'s army came and set Sasi on the throne. ' +
          ('Ends in 831 BCE: Sasi, chosen by the Assyrian commander and not shown to be a prince of the house, fails V1 (R3 a; S190 D1 a); Unqi under Sasi and '
           'Tutammu (831–738) is recorded i5_v1. Nominal end: 738 BCE (Tiglath-Pileser III annexed Unqi). ' if A1 else
           'Sasi is read as a vassal king (S190 D1 b); Tutammu broke his oath and Tiglath-Pileser III annexed Unqi as the province of Kullania. Ends in 738 BCE. ') +
          R3T[0] + 'Manana and his son Suppiluliuma I (the Arsuz stelae); Suppiluliuma II and Halparuntiya II (Shalmaneser III). The link of Palistin with the '
          'Philistines (Peleset) is a hypothesis (Bryce). ' + T_A[0] + 'first contemporary record the 11th-century inscriptions of Taita; Lubarna I in Ashurnasirpal II\'s annals (c. 870).')
PAT_ZH = ('S184 C056（R3 a）。阿穆克平原之新赫梯帕利斯廷（瓦拉斯廷）王国，后称帕廷或温基，都库努卢阿（塔伊纳特丘）。'
          '约前1050年为始，以“帕利斯廷王”泰塔为首，其铭文见于阿勒颇风暴神庙及哈马附近（前11世纪；10世纪或另有一泰塔）；其国自阿穆克延至阿勒颇与沙伊扎尔，'
          '后分为帕廷、比特-阿古西与哈马（辛格）。10世纪马纳纳及其子苏庇路里乌玛一世（阿尔苏兹石碑）与哈尔帕伦提亚一世治帕廷；卢巴尔纳一世向亚述纳西尔帕二世纳贡，'
          '苏庇路里乌玛二世率联军抗沙尔马那塞尔三世（前858年），哈尔帕伦提亚二世纳贡（前857—前853年）。前831年国人弑卢巴尔纳二世，立苏里为王；沙尔马那塞尔三世之军至，立萨西为王。' +
          ('前831年止：萨西为亚述统帅所择，不见其为本家王子，不符V1（R3 a；S190 D1 a）；萨西与图塔姆治下之温基（前831—前738年）记为i5_v1，'
           '名义终止：前738年（提格拉-帕拉萨尔三世吞并温基）。' if A1 else
           '萨西视为附庸之王（S190 D1 b）；图塔姆背约，提格拉-帕拉萨尔三世吞并温基，设库拉尼亚行省。前738年止。') +
          R3T[1] + '马纳纳及其子苏庇路里乌玛一世（阿尔苏兹石碑）；苏庇路里乌玛二世与哈尔帕伦提亚二世（沙尔马那塞尔三世）。帕利斯廷与非利士人（佩勒塞特）之关联为假说（布赖斯）。' +
          T_A[1] + '最早同时代记载为前11世纪泰塔之铭文；亚述纳西尔帕二世年代记载卢巴尔纳一世（约前870年）。')
PAT = add('pat', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Pattin', 'name_zh': '帕廷', 'enwiki': 'Pattin', 'wikidata': 'Q575247',
                  'founder_en': 'Taita', 'founder_zh': '泰塔'},
          [SP(-1050, PT_E, 'enwiki;' + CDS, PAT_EN, PAT_ZH, cert='probable', ep='')],
          [P(-1050, -950, 'Taita\'s Palistin', '泰塔之帕利斯廷',
             'From Taita (c. 1050 BCE): the kingdom of Palistin from the Amuq to Aleppo and Shaizar, Queen Kupapiya\'s stele, until its break-up into Pattin, Bit Agusi and Hamath (c. 950 BCE).',
             '自泰塔（约前1050年）起：自阿穆克至阿勒颇与沙伊扎尔之帕利斯廷王国，王后库帕皮亚之碑，至其分为帕廷、比特-阿古西与哈马（约前950年）止。'),
           P(-950, -870, 'The kings of Kunulua', '库努卢阿诸王',
             'From c. 950 BCE: Manana, Suppiluliuma I\'s Storm-god stelae and his wars with Hiyawa, Halparuntiya I, until Lubarna I and the Assyrian advance (c. 870 BCE).',
             '自约前950年起：马纳纳，苏庇路里乌玛一世之风暴神碑及其与希亚瓦之战，哈尔帕伦提亚一世，至卢巴尔纳一世与亚述之推进（约前870年）止。'),
           P(-870, -831, 'The house of Lubarna', '卢巴尔纳家',
             'From Lubarna I (c. 870 BCE): tribute to Ashurnasirpal II, Suppiluliuma II\'s coalition against Shalmaneser III (858), Halparuntiya II\'s tribute, until Lubarna II\'s murder and Sasi\'s installation (831 BCE).',
             '自卢巴尔纳一世（约前870年）起：向亚述纳西尔帕二世纳贡，苏庇路里乌玛二世之反沙尔马那塞尔三世联盟（前858年），哈尔帕伦提亚二世纳贡，至卢巴尔纳二世遇弑与萨西受立（前831年）止。')] +
          ([] if A1 else [P(-831, -738, 'Unqi under Sasi and Tutammu', '萨西与图塔姆治下之温基',
             'From Sasi\'s installation by Shalmaneser III\'s army (831 BCE): Unqi as an Assyrian vassal, Tutammu\'s broken oath, until Tiglath-Pileser III annexed Unqi (738 BCE).',
             '自沙尔马那塞尔三世之军立萨西（前831年）起：温基为亚述附庸，图塔姆背约，至提格拉-帕拉萨尔三世吞并温基（前738年）止。')]),
          'enwiki;' + CDS, TAG[0] + 'S184 C056 added (R3 a)')

# --- Hamath (C060)
HAM = add('ham', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Hamath', 'name_zh': '哈马', 'enwiki': 'Hama', 'wikidata': 'Q173545',
                  'founder_en': 'Parita', 'founder_zh': '帕里塔'},
          [SP(-875, -720, 'enwiki;' + NZK + ';' + OSG2,
              'S184 C060 (R3 a). The kingdom of Hamath on the Orontes, Neo-Hittite and then Aramaean. Starts c. 875 BCE with Parita, its first attested ruler (Luwian inscriptions of his son; S49 rule 2), after Hamath had formed part of Taita\'s Palistin (Singer). Parita\'s son Urhilina (Irhuleni) led the coalition of Qarqar with Hadadezer of Damascus (853) and withstood Shalmaneser III; Uratami followed. About 800 Zakkur, a man of Ana, became "king of Hamath and Lu\'ash" and withstood Bar-Hadad of Damascus and sixteen kings at Hazrach (a new dynasty inside the kingdom: a phase, §3.1). Eni-ilu paid tribute to Tiglath-Pileser III (738), who annexed the northern districts. Ends in 720 BCE: Yau-bidi led Arpad, Simirra, Damascus and Samaria in revolt, and Sargon II defeated him at Qarqar, razed Hamath and made it a province. Traditional (nominal) start: c. 1000 BCE (Toi, king of Hamath in 2 Samuel 8:9, known only from the Bible; R3 clarification, S189 §11). ' + R3T[0] + 'Parita and his son Urhilina (Luwian inscriptions; Shalmaneser III). ' + T_A[0] + 'first contemporary record 853 (Irhuleni on the Kurkh Monolith).',
              'S184 C060（R3 a）。奥龙特斯河畔之哈马王国，先属新赫梯，后为阿拉姆国。约前875年为始，以其最早可考之王帕里塔为首（其子之卢维语铭文；S49第2条），此前哈马属泰塔之帕利斯廷（辛格）。帕里塔之子乌尔希利纳（伊尔胡勒尼）与大马士革之哈大底谢率卡尔卡尔联军（前853年），抵御沙尔马那塞尔三世；乌拉塔米继之。约前800年，阿纳人扎库尔成为“哈马与卢阿什之王”，于哈兹拉赫抵御大马士革之巴尔-哈达德与十六王（国内之新王朝：属阶段，§3.1）。埃尼-伊卢向提格拉-帕拉萨尔三世纳贡（前738年），后者吞并其北部诸区。前720年止：亚乌-比迪率阿尔帕德、西米拉、大马士革与撒马利亚起事，萨尔贡二世于卡尔卡尔败之，夷平哈马，以为行省。传统（名义）起始：约前1000年（撒母耳记下8:9所载哈马王陀以，仅见于圣经；R3澄清，S189 §11）。' + R3T[1] + '帕里塔及其子乌尔希利纳（卢维语铭文；沙尔马那塞尔三世）。' + T_A[1] + '最早同时代记载为前853年（库尔赫石碑载伊尔胡勒尼）。', cert='probable', ep='')],
          [P(-875, -800, 'The house of Parita', '帕里塔家',
             'From Parita (c. 875 BCE): Urhilina\'s leadership with Damascus at Qarqar (853) and in the wars of 849–845, Uratami, until Zakkur took the throne (c. 800 BCE).',
             '自帕里塔（约前875年）起：乌尔希利纳与大马士革共领卡尔卡尔之战（前853年）及前849—前845年之战，乌拉塔米，至扎库尔登位（约前800年）止。'),
           P(-800, -738, 'Hamath and Lu\'ash', '哈马与卢阿什',
             'From Zakkur (c. 800 BCE): the union with Lu\'ash, the siege of Hazrach by Bar-Hadad\'s coalition, the frontier with Arpad, until Tiglath-Pileser III took the northern districts (738 BCE).',
             '自扎库尔（约前800年）起：与卢阿什合并，巴尔-哈达德联军围哈兹拉赫，与阿尔帕德之边界，至提格拉-帕拉萨尔三世取其北部诸区（前738年）止。'),
           P(-738, -720, 'Eni-ilu and Yau-bidi', '埃尼-伊卢与亚乌-比迪',
             'From Eni-ilu\'s tribute (738 BCE): a reduced kingdom tributary to Assyria, Yau-bidi\'s revolt with the new provinces, until Sargon II razed Hamath (720 BCE).',
             '自埃尼-伊卢纳贡（前738年）起：缩小之王国向亚述纳贡，亚乌-比迪联合新设诸行省起事，至萨尔贡二世夷平哈马（前720年）止。')],
          'enwiki;' + NZK, TAG[0] + 'S184 C060 added (R3 a)')

# --- Bit Agusi (C073)
AGU = add('agu', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Bit Agusi', 'name_zh': '比特-阿古西', 'enwiki': 'Bit Agusi', 'wikidata': 'Q11909456',
                  'founder_en': 'Gusi', 'founder_zh': '古西'},
          [SP(-870, -740, 'enwiki;' + EJR,
              'S184 C073 (R3 a). The Aramaean kingdom of the house of Gusi (Bit Agusi), the kingdom of Arpad, between Azaz and Hamath, with Arpad (Tell Rifaat) as its capital and later Aleppo. Starts c. 870 BCE with Gusi of Yahan, who paid tribute to Ashurnasirpal II. Arame (Hadram), his son, submitted to Shalmaneser III (858); Attar-shumki I led a coalition of eight kings against Adad-nirari III (805) and joined Bar-Hadad against Zakkur; under Mati\'ilu Arpad led northern Syria, bound by treaties with Ashur-nirari V (754) and with Bar-Ga\'yah of KTK (the Sefire stelae), and joined Sarduri II of Urartu against Tiglath-Pileser III. Ends in 740 BCE, when Tiglath-Pileser III took Arpad after a three-year siege and made it the province of Arpadda. ' + R3T[0] + 'Attar-shumki I and his son Bar-Hadad; Attar-shumki II and his son Mati\'ilu (the Sefire stelae; the Assyrian annals). ' + T_A[0] + 'first contemporary record c. 870 (Ashurnasirpal II).',
              'S184 C073（R3 a）。古西家（比特-阿古西）之阿拉姆王国，即阿尔帕德王国，介于阿扎兹与哈马之间，都阿尔帕德（塔尔里法特），后兼有阿勒颇。约前870年为始，以雅罕之古西为首，曾向亚述纳西尔帕二世纳贡。其子阿拉梅（哈德拉姆）向沙尔马那塞尔三世称臣（前858年）；阿塔尔-舒姆基一世率八王联军抗阿达德-尼拉里三世（前805年），又随巴尔-哈达德攻扎库尔；马提-伊卢时阿尔帕德为叙利亚北部之首，与亚述-尼拉里五世（前754年）及KTK王巴尔-加亚（塞菲尔石碑）立约，又附乌拉尔图之萨尔杜里二世抗提格拉-帕拉萨尔三世。前740年止：提格拉-帕拉萨尔三世围阿尔帕德三年而取之，设阿尔帕达行省。' + R3T[1] + '阿塔尔-舒姆基一世及其子巴尔-哈达德；阿塔尔-舒姆基二世及其子马提-伊卢（塞菲尔石碑；亚述年代记）。' + T_A[1] + '最早同时代记载约为前870年（亚述纳西尔帕二世）。', cert='probable', ep='')],
          [P(-870, -805, 'Gusi and Arame', '古西与阿拉梅',
             'From Gusi (c. 870 BCE): tribute to Ashurnasirpal II, Arame\'s submission to Shalmaneser III (858) and the towns lost to Assyria, the rising of c. 823, until Attar-shumki I\'s coalition (805 BCE).',
             '自古西（约前870年）起：向亚述纳西尔帕二世纳贡，阿拉梅向沙尔马那塞尔三世称臣（前858年）及失于亚述之诸城，约前823年之起事，至阿塔尔-舒姆基一世之联盟（前805年）止。'),
           P(-805, -754, 'Attar-shumki\'s house', '阿塔尔-舒姆基家',
             'From Attar-shumki I\'s coalition against Adad-nirari III (805 BCE): the war against Zakkur, the frontier with Hamath, Bar-Hadad and Attar-shumki II, until Mati\'ilu\'s treaties (754 BCE).',
             '自阿塔尔-舒姆基一世之反阿达德-尼拉里三世联盟（前805年）起：攻扎库尔之战，与哈马之边界，巴尔-哈达德与阿塔尔-舒姆基二世，至马提-伊卢之条约（前754年）止。'),
           P(-754, -740, 'Mati\'ilu', '马提-伊卢',
             'From the treaty with Ashur-nirari V (754 BCE): the Sefire treaties, leadership of northern Syria, the Urartian alliance and the defeat of 743, until Arpad fell after a three-year siege (740 BCE).',
             '自与亚述-尼拉里五世立约（前754年）起：塞菲尔条约，领导叙利亚北部，与乌拉尔图结盟及前743年之败，至阿尔帕德被围三年而陷（前740年）止。')],
          'enwiki;' + EJR, TAG[0] + 'S184 C073 added (R3 a)')

# --- Sam'al (C066)
SAM = add('sam', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': "Sam'al", 'name_zh': '萨马勒', 'enwiki': 'Samʾal', 'wikidata': 'Q1039186',
                  'founder_en': 'Gabbar', 'founder_zh': '加巴尔'},
          [SP(-900, -711, 'enwiki;' + USK,
              "S184 C066 (R3 a). The Aramaean kingdom of Sam'al (its own name Yadiya, Aramaic Ya'udi) at Zincirli at the foot of the Amanus. Starts c. 900 BCE with Gabbar, the founder named in Kilamuwa's inscription, an Aramaean who took power in a Luwian land. Hayya (Hayyanu) fought Shalmaneser III (858) and paid tribute; Kilamuwa, the fifth king, hired Assyria against the Danunians of Que (c. 830); Qarli, Panamuwa I and Bar-Sur followed. A usurper killed Bar-Sur; Panamuwa II, his son, was restored by Tiglath-Pileser III (a prince of the house: investiture) and died with the Assyrian army at Damascus (732); his son Bar-Rakib ruled as a loyal vassal. Ends c. 711 BCE, when Sam'al became an Assyrian province (disputed: the last record of Bar-Rakib; enwiki gives 717 for the occupation). The two-houses reading (Y'DY and Sam'al as separate royal houses, enwiki's list) is noted; the specialist reading of one kingdom is followed. " + R3T[0] + 'Gabbar, Bamah, Hayya and Sha\'il named by Kilamuwa; Panamuwa II and his son Bar-Rakib (their inscriptions). ' + T_A[0] + 'first contemporary record 858 (Hayyanu in Shalmaneser III\'s annals); Kilamuwa\'s inscription (c. 825).',
              'S184 C066（R3 a）。阿马努斯山麓津吉尔利之萨马勒阿拉姆王国（自称亚迪亚，阿拉姆语作亚乌迪）。约前900年为始，以基拉穆瓦铭文所载开国之君加巴尔为首，为于卢维之地夺权之阿拉姆人。哈亚（哈亚努）与沙尔马那塞尔三世交战（前858年）后纳贡；第五王基拉穆瓦雇亚述以抗奎之达努纳人（约前830年）；卡尔利、帕纳穆瓦一世与巴尔-苏尔相继。篡位者弑巴尔-苏尔；其子帕纳穆瓦二世为提格拉-帕拉萨尔三世所复立（本家王子：属册封），随亚述军死于大马士革（前732年）；其子巴尔-拉基布为忠顺附庸。约前711年止：萨马勒成为亚述行省（有争议：巴尔-拉基布之最后记载；英文维基作前717年被占）。两家说（英文维基列表以Y\'DY与萨马勒为两王家）记于注；从专门学者一国之说。' + R3T[1] + '基拉穆瓦所列加巴尔、巴马赫、哈亚与沙伊勒；帕纳穆瓦二世及其子巴尔-拉基布（其铭文）。' + T_A[1] + '最早同时代记载为前858年（沙尔马那塞尔三世年代记载哈亚努）；基拉穆瓦铭文（约前825年）。', cert='probable', ep='')],
          [P(-900, -815, 'Gabbar\'s house to Kilamuwa', '加巴尔家至基拉穆瓦',
             'From Gabbar (c. 900 BCE): Bamah, Hayya\'s war with Shalmaneser III (858) and tribute, Sha\'il and Kilamuwa\'s alliance with Assyria against Que, until Qarli (c. 815 BCE).',
             '自加巴尔（约前900年）起：巴马赫，哈亚与沙尔马那塞尔三世之战（前858年）及纳贡，沙伊勒，基拉穆瓦联亚述以抗奎，至卡尔利（约前815年）止。'),
           P(-815, -745, 'Qarli and Panamuwa I', '卡尔利与帕纳穆瓦一世',
             'From Qarli (c. 815 BCE): Panamuwa I\'s Hadad statue and long reign, the coalition against Zakkur, Bar-Sur, until his murder by a usurper (c. 745 BCE).',
             '自卡尔利（约前815年）起：帕纳穆瓦一世之哈达德像与长期在位，反扎库尔之联盟，巴尔-苏尔，至其为篡位者所弑（约前745年）止。'),
           P(-745, -711, 'Panamuwa II and Bar-Rakib', '帕纳穆瓦二世与巴尔-拉基布',
             'From the usurpation (c. 745 BCE): Panamuwa II restored by Tiglath-Pileser III, his death at Damascus (732), Bar-Rakib\'s palace and inscriptions, until Sam\'al became a province (c. 711 BCE).',
             '自篡位（约前745年）起：提格拉-帕拉萨尔三世复立帕纳穆瓦二世，其死于大马士革（前732年），巴尔-拉基布之宫殿与铭文，至萨马勒成为行省（约前711年）止。')],
          'enwiki;' + USK, TAG[0] + 'S184 C066 added (R3 a)')

# --- Bit Adini (C063)
ADI = add('adi', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Bit Adini', 'name_zh': '比特-阿迪尼', 'enwiki': 'Bit Adini', 'wikidata': 'Q878717',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-900, -856, 'enwiki;' + BRA + ';' + BAD,
              'S184 C063 (R3 a). The kingdom of Til Barsip (Luwian Masuwari) on the Euphrates bend south of Carchemish, ruled by Luwian dynasties (Hapatila, his grandson Ariyahina, the usurping house of Hamiyata) and then by the Aramaean house of Adini under Ahuni. Starts c. 900 BCE, when Adad-nirari II (911–891) received gifts from Bit Adini, its first record. Bit Adini backed the risings in Suhu, Laqe and Hindanu and sent a ruler to Bit Halupe (883); Ahuni resisted Ashurnasirpal II and Shalmaneser III. Ends in 856 BCE, when Shalmaneser III took Til Barsip, renamed it Kar-Shalmaneser and made it a province (three campaigns, 858–856). The order of the Luwian rulers and their link with Ahuni are uncertain. ' + R3T[0] + 'Hapatila and his grandson Ariyahina (Ariyahina\'s inscription; the "two dynasties" of Masuwari). ' + T_A[0] + 'first contemporary record c. 900 (Adad-nirari II); Ahuni in the annals of Ashurnasirpal II and Shalmaneser III.',
              'S184 C063（R3 a）。卡尔凯美什以南幼发拉底河曲之提尔-巴尔西普王国（卢维语马苏瓦里），先由卢维王朝（哈帕提拉及其孙阿里亚希纳、篡位之哈米亚塔家）统治，后由阿胡尼之阿拉姆阿迪尼家统治。约前900年为始：阿达德-尼拉里二世（前911—前891年）受比特-阿迪尼之赠礼，为其最早记载。比特-阿迪尼支持苏胡、拉凯与欣达努之起事，并遣人统治比特-哈卢佩（前883年）；阿胡尼抵御亚述纳西尔帕二世与沙尔马那塞尔三世。前856年止：沙尔马那塞尔三世取提尔-巴尔西普，改名卡尔-沙尔马那塞尔，以为行省（前858—前856年三次征伐）。卢维诸王之次序及其与阿胡尼之关系不确。' + R3T[1] + '哈帕提拉及其孙阿里亚希纳（阿里亚希纳铭文；马苏瓦里之“两王朝”）。' + T_A[1] + '最早同时代记载约为前900年（阿达德-尼拉里二世）；亚述纳西尔帕二世与沙尔马那塞尔三世年代记载阿胡尼。', cert='probable', ep='')],
          [P(-900, -856, 'Masuwari and Ahuni', '马苏瓦里与阿胡尼',
             'The whole polity: from the gifts to Adad-nirari II (c. 900 BCE), the Luwian dynasties of Masuwari, Ahuni\'s resistance to Ashurnasirpal II and Shalmaneser III, until Til Barsip fell (856 BCE).',
             '政权全期：自向阿达德-尼拉里二世致赠（约前900年）起，马苏瓦里之卢维王朝，阿胡尼抵御亚述纳西尔帕二世与沙尔马那塞尔三世，至提尔-巴尔西普陷落（前856年）止。')],
          'enwiki;' + BRA, TAG[0] + 'S184 C063 added (R3 a)')

# --- Que (C070; D6)
QUE_EN = ('S184 C070 (R3 a). The Neo-Hittite kingdom of Hiyawa (Adanawa; Assyrian Que), the Cilician plain, with Adana as its capital and the house of Muksas (Mopsos) as its dynasty. '
          'Starts in 858 BCE, its first record, when Kate sent troops to the coalition against Shalmaneser III (S187 D1 a). Kate tried to annex Sam\'al, withstood Shalmaneser III\'s '
          'campaigns (839, 837) and was deposed at Tarsus in 831, when Shalmaneser set up his brother Kirri (a prince of the house: investiture). Que joined the coalitions against '
          'Adad-nirari III and Zakkur; under Awariku (Warikas, Urikki) it was a loyal tributary of Tiglath-Pileser III and Sargon II and was enlarged after 743 (the Çineköy and Karatepe '
          'bilinguals: "Hiyawa and Assyria were made one house"). After 713 an Assyrian governor, Ashur-sharru-usur, held authority over Que; Awariku\'s embassy to Urartu was betrayed by Midas, '
          'and Sargon II deposed him and made Que a province (709). ' +
          ('After Sargon II\'s death (705) Azatiwada, Awariku\'s subordinate, restored the house of Muksas and set Awariku\'s son on the throne (the Karatepe bilingual; its date is disputed); '
           'Sennacherib\'s army retook Tarsus and Ingira in 696 (S190 D6 a: a second span after a gap of under 25 years, §3.3a). Ends c. 696 BCE. ' if A6 else
           'Ends in 709 BCE; the restoration of Awariku\'s house by Azatiwada after 705 (Karatepe, date disputed) is noted, not counted (S190 D6 b). ') +
          R3T[0] + 'Kate and his brother Kirri (Shalmaneser III). ' + T_A[0] + 'first contemporary record 858 (Shalmaneser III); the bilinguals of Awariku and Azatiwada.')
QUE_ZH = ('S184 C070（R3 a）。奇里乞亚平原之新赫梯希亚瓦王国（阿达纳瓦；亚述称奎），都阿达纳，王朝为穆克萨斯（摩普索斯）家。'
          '以前858年为始，即最早记载：是年卡特遣兵加入反沙尔马那塞尔三世之联盟（S187 D1 a）。卡特图吞萨马勒，抵御沙尔马那塞尔三世之征伐（前839、前837年），'
          '前831年于塔尔苏斯被废，沙尔马那塞尔立其弟基里（本家王子：属册封）。奎参与反阿达德-尼拉里三世与扎库尔之联盟；阿瓦里库（瓦里卡斯、乌里基）时为提格拉-帕拉萨尔三世'
          '与萨尔贡二世之忠顺纳贡者，前743年后疆域扩大（哲内克伊与卡拉泰佩双语铭文：“希亚瓦与亚述合为一家”）。前713年后亚述总督亚述-沙鲁-乌苏尔统辖奎；阿瓦里库遣往乌拉尔图之使团为弥达斯所出卖，'
          '萨尔贡二世废之，以奎为行省（前709年）。' +
          ('萨尔贡二世死后（前705年），阿瓦里库之属下阿扎提瓦达复兴穆克萨斯家，立阿瓦里库之子为王（卡拉泰佩双语铭文；其年代有争议）；'
           '前696年辛那赫里布之军复取塔尔苏斯与因吉拉（S190 D6 a：间隔不足25年之第二时段，§3.3a）。约前696年止。' if A6 else
           '前709年止；前705年后阿扎提瓦达复兴阿瓦里库家（卡拉泰佩，年代有争议）记于注，不计（S190 D6 b）。') +
          R3T[1] + '卡特及其弟基里（沙尔马那塞尔三世）。' + T_A[1] + '最早同时代记载为前858年（沙尔马那塞尔三世）；阿瓦里库与阿扎提瓦达之双语铭文。')
QUE = add('que', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Que', 'name_zh': '奎', 'enwiki': 'Ḫiyawa', 'wikidata': 'Q823862',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-858, -709, 'enwiki;' + LCK + ';' + CDS, QUE_EN, QUE_ZH, cert='probable', sp='', ep='')],
          [P(-858, -831, 'Kate', '卡特',
             'From Kate\'s troops in the coalition of 858 BCE: the war with Sam\'al, Shalmaneser III\'s campaigns of 839 and 837, until Kate was deposed at Tarsus (831 BCE).',
             '自卡特遣兵加入前858年之联盟起：与萨马勒之战，沙尔马那塞尔三世前839与前837年之征伐，至卡特于塔尔苏斯被废（前831年）止。'),
           P(-831, -738, 'Kirri and his successors', '基里及其继承者',
             'From Kirri (831 BCE): the coalitions against Adad-nirari III (805) and Zakkur (c. 796), a kingdom reduced to the Cilician plain, until Awariku\'s tribute to Tiglath-Pileser III (c. 738 BCE).',
             '自基里（前831年）起：反阿达德-尼拉里三世（前805年）与扎库尔（约前796年）之联盟，王国缩至奇里乞亚平原，至阿瓦里库向提格拉-帕拉萨尔三世纳贡（约前738年）止。'),
           P(-738, -709, 'Awariku', '阿瓦里库',
             'From Awariku (c. 738 BCE): fifteen fortresses, the frontier region granted after 743, Sargon II\'s victories over Midas in Que (715), the Assyrian governor (713), until Awariku was deposed (709 BCE).',
             '自阿瓦里库（约前738年）起：十五座要塞，前743年后所赐之边区，萨尔贡二世于奎败弥达斯（前715年），亚述总督（前713年），至阿瓦里库被废（前709年）止。')],
          'enwiki;' + LCK, TAG[0] + 'S184 C070 added (R3 a)')
if A6:
    d.add_span(QUE, start=-705, end=-696, start_precision='circa', end_precision='circa', certainty='disputed', source='enwiki;' + LCK,
               note_en='After a gap (709–705 BCE: Assyrian province of Que), Azatiwada, regent for Awariku\'s son, restored the house of Muksas; ended by Sennacherib\'s reconquest of Tarsus and Ingira (696) (S190 D6 a)',
               note_zh='经中断（前709—前705年：亚述奎行省）后，阿瓦里库之子之摄政阿扎提瓦达复兴穆克萨斯家；以辛那赫里布复取塔尔苏斯与因吉拉（前696年）而终（S190 D6 a）',
               phase=dict(name_en='Azatiwada\'s restoration', name_zh='阿扎提瓦达之复兴',
                          note_en='Short phase: from Sargon II\'s death (705 BCE): Azatiwada expels the invaders, builds Azatiwadaya (Karatepe) and restores Awariku\'s son, until Sennacherib retook Tarsus and Ingira (c. 696 BCE).',
                          note_zh='短阶段：自萨尔贡二世之死（前705年）起：阿扎提瓦达驱逐入侵者，筑阿扎提瓦达亚（卡拉泰佩），复立阿瓦里库之子，至辛那赫里布复取塔尔苏斯与因吉拉（约前696年）止。'))

# --- Tabal (C069; D1)
TB_E = -730 if A1 else -713
TAB_EN = ('S184 C069 (R3 a). Tabal proper, the largest of the Neo-Hittite kingdoms of the Tabal region south of the Halys (Kayseri, Nevşehir, Niğde), with its capital at Artulu (unlocated). '
          'Starts in 837 BCE, its first certain record, when Shalmaneser III besieged Tuwati I in Artulu and his son Kikki paid tribute (a prince of the house, possibly confirmed by Shalmaneser: investiture); '
          'Tabal grew by absorbing small states. Tuwati II and his son Wasusarma paid tribute to Tiglath-Pileser III (738) and called themselves "Great King" and "Hero", the first Luwian rulers to do so since '
          'Carchemish; Wasusarma beat a coalition of eight kings (the Topada inscription). Tiglath-Pileser III deposed him (between 732 and 729) and set on the throne Hulli, "son of a nobody". ' +
          ('Ends c. 730 BCE: Hulli, an outsider chosen by the overlord, fails V1 (R3 a; S190 D1 a); Tabal under Hulli and his son Ambaris, enlarged by Sargon II as Bit-Burutash, is recorded i5_v1, and '
           'Nominal end: 713 BCE (Ambaris deported). ' if A1 else
           'Hulli and Ambaris are read as vassal kings (S190 D1 b): Shalmaneser V deported Hulli (726), Sargon II restored him (721) and enlarged the kingdom as Bit-Burutash for Ambaris, who married '
           'Sargon\'s daughter; Ambaris turned to Midas and Urartu and was deported. Ends in 713 BCE, when Bit-Burutash came under an Assyrian governor. ') +
          R3T[0] + 'Tuwati I and his son Kikki (Shalmaneser III); Tuwati II and his son Wasusarma (their inscriptions; Tiglath-Pileser III). ' + T_A[0] + 'first contemporary record 837 (Shalmaneser III).')
TAB_ZH = ('S184 C069（R3 a）。塔巴尔本国，哈里斯河以南塔巴尔地区新赫梯诸国中最大者（开塞利、内夫谢希尔、尼代），都阿尔图卢（地点未明）。'
          '以前837年为始，即最早之确切记载：是年沙尔马那塞尔三世围图瓦提一世于阿尔图卢，其子基基纳贡（本家王子，或经沙尔马那塞尔认可：属册封）；塔巴尔兼并诸小国而壮大。'
          '图瓦提二世及其子瓦苏萨尔马向提格拉-帕拉萨尔三世纳贡（前738年），并自称“大王”与“英雄”，为卡尔凯美什以后首位用此号之卢维君主；瓦苏萨尔马败八王联军（托帕达铭文）。'
          '提格拉-帕拉萨尔三世废之（前732—前729年间），立“无名者之子”胡利为王。' +
          ('约前730年止：胡利为宗主所择之外人，不符V1（R3 a；S190 D1 a）；胡利及其子安巴里斯治下之塔巴尔（萨尔贡二世扩为比特-布鲁塔什）记为i5_v1，'
           '名义终止：前713年（安巴里斯被迁）。' if A1 else
           '胡利与安巴里斯视为附庸之王（S190 D1 b）：沙尔马那塞尔五世迁胡利（前726年），萨尔贡二世复立之（前721年），并为安巴里斯扩其国为比特-布鲁塔什，安巴里斯娶萨尔贡之女；'
           '后安巴里斯转投弥达斯与乌拉尔图而被迁。前713年止：比特-布鲁塔什归亚述总督统辖。') +
          R3T[1] + '图瓦提一世及其子基基（沙尔马那塞尔三世）；图瓦提二世及其子瓦苏萨尔马（其铭文；提格拉-帕拉萨尔三世）。' + T_A[1] + '最早同时代记载为前837年（沙尔马那塞尔三世）。')
TAB = add('tab', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Tabal', 'name_zh': '塔巴尔', 'enwiki': 'Tabal (state)', 'wikidata': 'Q727710',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-837, TB_E, 'enwiki;' + WTW, TAB_EN, TAB_ZH, cert='probable', sp='', ep='circa')],
          [P(-837, -740, 'Tuwati I and Kikki', '图瓦提一世与基基',
             'From Shalmaneser III\'s siege of Artulu (837 BCE): Tuwati I\'s surrender, Kikki\'s tribute, the growth of Tabal over its neighbours, until Tuwati II (c. 740 BCE).',
             '自沙尔马那塞尔三世围阿尔图卢（前837年）起：图瓦提一世投降，基基纳贡，塔巴尔兼并邻国而壮大，至图瓦提二世（约前740年）止。'),
           P(-740, -730, 'The Great Kings Tuwati II and Wasusarma', '大王图瓦提二世与瓦苏萨尔马',
             'From Tuwati II (c. 740 BCE): tribute to Tiglath-Pileser III (738), the titles "Great King" and "Hero", Wasusarma\'s victory over eight kings, until his deposition (c. 730 BCE).',
             '自图瓦提二世（约前740年）起：向提格拉-帕拉萨尔三世纳贡（前738年），“大王”与“英雄”之号，瓦苏萨尔马败八王，至其被废（约前730年）止。')] +
          ([] if A1 else [P(-730, -713, 'Hulli and Ambaris (Bit-Burutash)', '胡利与安巴里斯（比特-布鲁塔什）',
             'From Hulli\'s installation (c. 730 BCE): his deportation (726) and restoration (721), Bit-Burutash enlarged for Ambaris and Hilakku as dowry, until Ambaris\'s deportation (713 BCE).',
             '自胡利受立（约前730年）起：其被迁（前726年）与复立（前721年），为安巴里斯扩建比特-布鲁塔什并以希拉库为嫁资，至安巴里斯被迁（前713年）止。')]),
          'enwiki;' + WTW, TAG[0] + 'S184 C069 added (R3 a)')

# --- Tuwana and Atuna (C076 tests; R3 a)
TUW = add('tuw', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Tuwana', 'name_zh': '图瓦纳', 'enwiki': 'Tyana', 'wikidata': '',
                  'founder_en': 'Saruwani', 'founder_zh': '萨鲁瓦尼'},
          [SP(-760, -710, 'enwiki;' + ANA,
              'S184 C076 tested (R3 a): added. The Neo-Hittite kingdom of Tuwana (classical Tyanitis) north of the Cilician Gates, with its capital at Tuwana (Tyana). Starts c. 760 BCE with Saruwani, the earliest king of its dynasty named in its inscriptions (an earlier Warpalawa I is uncertain, noted). Muwaharani I\'s son Warpalawa II (Urballa) paid tribute to Tiglath-Pileser III (738) and Sargon II, carved the İvriz relief and received cities of Bit-Burutash from Sargon; after 713 the Assyrian governor Ashur-sharru-usur held authority over Tuwana and its king became largely symbolic. Ends c. 710 BCE (disputed): the last secure record of Warpalawa II. Nominal end: c. 700 BCE (his son Muwaharani II, end of the 8th century, İVRİZ 2). ' + R3T[0] + 'Muwaharani I and his son Warpalawa II, and Warpalawa II and his son Muwaharani II (İVRİZ 2 and the Bor stele; Tiglath-Pileser III). ' + T_A[0] + 'first contemporary record 738 (Tiglath-Pileser III); the 8th-century inscriptions.',
              'S184 C076检验（R3 a）：增补。奇里乞亚门以北之新赫梯图瓦纳王国（古典时代之提亚尼提斯），都图瓦纳（提亚纳）。约前760年为始，以其铭文所载本王朝最早之王萨鲁瓦尼为首（更早之瓦尔帕拉瓦一世不确，记于注）。穆瓦哈拉尼一世之子瓦尔帕拉瓦二世（乌尔巴拉）向提格拉-帕拉萨尔三世（前738年）与萨尔贡二世纳贡，刻伊夫里兹浮雕，获萨尔贡所赐比特-布鲁塔什之城；前713年后亚述总督亚述-沙鲁-乌苏尔统辖图瓦纳，其王多为虚位。约前710年止（有争议）：瓦尔帕拉瓦二世之最后确切记载。名义终止：约前700年（其子穆瓦哈拉尼二世，前8世纪末，伊夫里兹2号碑）。' + R3T[1] + '穆瓦哈拉尼一世及其子瓦尔帕拉瓦二世，瓦尔帕拉瓦二世及其子穆瓦哈拉尼二世（伊夫里兹2号碑与博尔碑；提格拉-帕拉萨尔三世）。' + T_A[1] + '最早同时代记载为前738年（提格拉-帕拉萨尔三世）；8世纪之铭文。', cert='disputed')],
          [P(-760, -738, 'Saruwani and Muwaharani I', '萨鲁瓦尼与穆瓦哈拉尼一世',
             'From Saruwani (c. 760 BCE): the dynasty of Tuwana known from its inscriptions, Muwaharani I, until Warpalawa II\'s tribute to Tiglath-Pileser III (738 BCE).',
             '自萨鲁瓦尼（约前760年）起：铭文所见之图瓦纳王朝，穆瓦哈拉尼一世，至瓦尔帕拉瓦二世向提格拉-帕拉萨尔三世纳贡（前738年）止。'),
           P(-738, -710, 'Warpalawa II', '瓦尔帕拉瓦二世',
             'From the tribute of 738 BCE: Warpalawa II\'s İvriz relief and Assyrianising monuments, Phrygian ties, cities of Bit-Burutash granted, the Assyrian governor (713), until c. 710 BCE.',
             '自前738年纳贡起：瓦尔帕拉瓦二世之伊夫里兹浮雕与亚述风格纪念物，与弗里吉亚之联系，获赐比特-布鲁塔什之城，亚述总督（前713年），至约前710年止。')],
          'enwiki;' + ANA, TAG[0] + 'S184 C076 tested: Tuwana added (R3 a)')
ATU = add('atu', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Atuna', 'name_zh': '阿图纳', 'enwiki': 'Atuna (state)', 'wikidata': 'Q125101831',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-740, -710, 'enwiki;' + WTW,
              'S184 C076 tested (R3 a): added. The Neo-Hittite kingdom of Atuna (Tuna) in northern Cappadocia south of the Halys bend, bordering Phrygia (its capital perhaps near Bohça). Starts c. 740 BCE with Ushhitti (Ashhiti), who paid tribute to Tiglath-Pileser III in 738 and 737. His son Kurti (Luwian Kurdis, a Phrygian name) received the land of Shinukhtu from Sargon II (718), went over to Midas, and returned to Assyrian allegiance after Ambaris\'s deportation (713); about 710 Atuna and Ishtunda took cities of Bit-Burutash from Tuwana. Ends c. 710 BCE (disputed): no later record (Weeden\'s identification of Kurti with Gurdi of Kulummu, who killed Sargon II in 705, is unproved). ' + R3T[0] + 'Ashwisi and his son Kurti (Kurti\'s Bohça stele; Ashwisi probably the Assyrian Ushhitti; Sargon II). ' + T_A[0] + 'first contemporary record 738 (Tiglath-Pileser III).',
              'S184 C076检验（R3 a）：增补。卡帕多西亚北部、哈里斯河曲以南之新赫梯阿图纳王国（图纳），北邻弗里吉亚（其都或在博赫恰附近）。约前740年为始，以乌什希提（阿什希提）为首，其于前738与前737年向提格拉-帕拉萨尔三世纳贡。其子库尔提（卢维语库尔迪斯，弗里吉亚名）获萨尔贡二世所赐什努赫图之地（前718年），后附弥达斯，安巴里斯被迁（前713年）后复归亚述；约前710年阿图纳与伊什图安达夺图瓦纳所领比特-布鲁塔什诸城。约前710年止（有争议）：此后无记载（威登以库尔提即前705年杀萨尔贡二世之库卢穆之古尔迪，未证实）。' + R3T[1] + '阿什维西及其子库尔提（库尔提之博赫恰碑；阿什维西或即亚述所载之乌什希提；萨尔贡二世）。' + T_A[1] + '最早同时代记载为前738年（提格拉-帕拉萨尔三世）。', cert='disputed')],
          [P(-740, -710, 'Ushhitti and Kurti', '乌什希提与库尔提',
             'The whole polity: from Ushhitti\'s tribute to Tiglath-Pileser III (738 BCE), Kurti\'s gain of Shinukhtu (718), his turn to Midas and back to Assyria, until the last record (c. 710 BCE).',
             '政权全期：自乌什希提向提格拉-帕拉萨尔三世纳贡（前738年）起，库尔提获什努赫图（前718年），其转附弥达斯又复归亚述，至最后记载（约前710年）止。')],
          'enwiki;' + WTW, TAG[0] + 'S184 C076 tested: Atuna added (R3 a)')

# --- D4 b: Bit Bahiani; D5 b: Hilakku
BAH = HIL = None
if not A4:
    BAH = add('bah', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Bit Bahiani', 'name_zh': '比特-巴希阿尼', 'enwiki': 'Bit Bahiani', 'wikidata': 'Q821546',
                      'founder_en': '', 'founder_zh': ''},
              [SP(-900, -870, 'enwiki;' + OGZ,
                  'S184 C064 (D4 b). The Aramaean kingdom of the house of Bahianu at Guzana (Tell Halaf) on the upper Khabur. Starts c. 900 BCE: Kapara (10th or 9th century) built the hilani palace; Abi-salamu paid tribute to Adad-nirari II (894), the first record. Ends c. 870 BCE, when Ashurnasirpal II made Guzana a province (Oracc); its governors (Shamash-nuri, eponym 866; Hadad-yith\'i, "king" in Aramaic) were Assyrian officials. ' + T_A[0] + 'first contemporary record 894 (Adad-nirari II).',
                  'S184 C064（D4 b）。哈布尔河上游古扎纳（哈拉夫丘）之巴希阿努家阿拉姆王国。约前900年为始：卡帕拉（前10或前9世纪）建希拉尼宫；阿比-萨拉穆向阿达德-尼拉里二世纳贡（前894年），为最早记载。约前870年止：亚述纳西尔帕二世以古扎纳为行省（Oracc）；其总督（沙马什-努里，前866年名年官；哈达德-伊斯伊，阿拉姆语称“王”）为亚述官员。' + T_A[1] + '最早同时代记载为前894年（阿达德-尼拉里二世）。', cert='disputed')],
              [P(-900, -870, 'Kapara and Abi-salamu', '卡帕拉与阿比-萨拉穆',
                 'The whole polity: from Kapara\'s palace (c. 900 BCE) and Abi-salamu\'s tribute (894) until Ashurnasirpal II made Guzana a province (c. 870 BCE).',
                 '政权全期：自卡帕拉之宫殿（约前900年）与阿比-萨拉穆纳贡（前894年）起，至亚述纳西尔帕二世以古扎纳为行省（约前870年）止。')],
              'enwiki;' + OGZ, TAG[0] + 'S184 C064 added (D4 b)')
if not A5:
    HIL = add('hil', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Hilakku', 'name_zh': '希拉库', 'enwiki': 'Ḫilakku', 'wikidata': 'Q4822699',
                      'founder_en': '', 'founder_zh': ''},
              [SP(-705, -545, 'enwiki;' + LA6,
                  'S184 C077 (D5 b). The kingdom of Hilakku (Babylonian Pirindu), Rough Cilicia, with Ura as its royal city. Starts in 705 BCE, when Sargon II\'s death ended the Assyrian hold given by Ambaris\'s dowry; Kirua of Illubru rose in 696; Sandasarme gave his daughter to Ashurbanipal (c. 662); Syennesis mediated between Lydia and Media (585, Herodotus); Appuashu, king of Pirindu, raided Syria and was driven from Ura by Neriglissar (557). Ends c. 545 BCE, when Cyrus II\'s conquest made it a Persian vassal kingdom (the later Syennesis kings are left for B8). Pihirim (c. 858) is named in a note. ' + T_A[0] + 'first contemporary record c. 662 (Ashurbanipal).',
                  'S184 C077（D5 b）。希拉库王国（巴比伦称皮林杜），崎岖奇里乞亚，王城乌拉。以前705年为始：是年萨尔贡二世死，亚述借安巴里斯嫁资所得之控制告终；前696年伊卢布鲁之基鲁阿起事；桑达萨尔梅以女嫁亚述巴尼拔（约前662年）；叙恩内西斯调停吕底亚与米底（前585年，希罗多德）；皮林杜王阿普阿舒侵叙利亚，为涅里格利萨尔逐出乌拉（前557年）。约前545年止：居鲁士二世征服后成为波斯附庸王国（其后叙恩内西斯诸王留待B8）。皮希里姆（约前858年）记于注。' + T_A[1] + '最早同时代记载约为前662年（亚述巴尼拔）。', cert='disputed', sp='')],
              [P(-705, -545, 'Sandasarme to Appuashu', '桑达萨尔梅至阿普阿舒',
                 'The whole polity: from Sargon II\'s death (705 BCE): the rising of 696, Sandasarme, Syennesis at the peace of 585, Appuashu\'s war with Neriglissar (557), until Cyrus II (c. 545 BCE).',
                 '政权全期：自萨尔贡二世之死（前705年）起：前696年之起事，桑达萨尔梅，前585年和约之叙恩内西斯，阿普阿舒与涅里格利萨尔之战（前557年），至居鲁士二世（约前545年）止。')],
              'enwiki;' + LA6, TAG[0] + 'S184 C077 added (D5 b)')

NEW = [CAR, MEL, GUR, KUM, PAT, HAM, AGU, SAM, ADI, QUE, TAB, TUW, ATU] + ([BAH] if BAH else []) + ([HIL] if HIL else [])
LEG = [PHR, LYD] + ([COL] if A2 else [])
for pid, typ, en, zh, s, e, nen, nzh in [
        (MEL, 'alternative', 'Kammanu', '卡马努', '', '', 'The Assyrian name of the kingdom (Luwian Malizi)', '亚述对该国之称（卢维语马利齐）'),
        (GUR, 'official', 'Kurkuma', '库尔库马', '', '', 'The native name, from "the Kurkumaean city" in Luwian inscriptions', '本名，见于卢维语铭文“库尔库马之城”'),
        (PAT, 'historiographic', 'Palistin', '帕利斯廷', -1050, -950, 'Taita\'s kingdom (also read Walastin)', '泰塔之王国（亦读作瓦拉斯廷）'),
        (PAT, 'alternative', 'Unqi', '温基', -870, PT_E, 'The Assyrian name (Aramaic Unqu)', '亚述之称（阿拉姆语温库）'),
        (AGU, 'alternative', 'Kingdom of Arpad', '阿尔帕德王国', '', '', 'After its capital', '依其都城'),
        (SAM, 'official', 'Yadiya', '亚迪亚', '', '', 'The native name (Aramaic Ya\'udi)', '本名（阿拉姆语亚乌迪）'),
        (ADI, 'alternative', 'Masuwari', '马苏瓦里', -900, -870, 'The Luwian name of Til Barsip and its kingdom', '提尔-巴尔西普及其王国之卢维语名'),
        (QUE, 'official', 'Hiyawa', '希亚瓦', '', '', 'The native name in the Luwian inscriptions (Phoenician Danunians, Adanawa)', '卢维语铭文之本名（腓尼基语达努纳人，阿达纳瓦）'),
        (TAB, 'alternative', 'Tabal proper', '塔巴尔本国', '', '', 'The kingdom as distinct from the Tabal region', '与塔巴尔地区相区别之王国')] + (
        [] if A1 else [(TAB, 'alternative', 'Bit-Burutash', '比特-布鲁塔什', -721, -713, 'The kingdom enlarged by Sargon II for Ambaris', '萨尔贡二世为安巴里斯所扩之王国')]):
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Colchis (P00029; D2)
COL_EN = ('the land of Colchis (Georgian Egrisi) on the eastern Black Sea coast, the Rioni (Phasis) basin, its people early Zan (Kartvelian) speakers. '
          'Kept as tier B under the R3 clarification of S189 §11 and treated as Xia is (S190 D2 a): one phase, no ruler known only from later tradition, every uncertainty labelled. '
          'Starts c. 550 BCE: (1) existence and nature: Strabo writes that its kings ruled "over a land divided up into skeptouchs" with moderate power, and Braund reads a native dynasty through the '
          'Achaemenid and Hellenistic centuries; Kohl and Tsetskhladze hold that "Colchis" was an alliance of tribes, not a unified kingdom; (2) the start: the 6th century, when Vani\'s rich burials, the Greek '
          'colonies (Phasis, Dioscurias) and the tribute of the northern Colchians to Persia every five years (Herodotus) first show a polity; the "Colchian" coins of the 6th–5th centuries are now attributed to '
          'an Achaemenid satrapy; (3) extent: the Rioni basin and the coast from Trapezus to Dioscurias in the classical writers; Cliopatria\'s 44 thousand km² (301–231) is one reconstruction; (4) rulers: Akes '
          '(a coin legend, late 4th century) and Akusilochus (a dynast in the peace of 179, Polybius; his realm disputed) are the only ones named in records of their time; Kuji (the medieval Georgian chronicles) '
          'and Saulaces (Pliny) are later tradition and not entered; (5) the end: Mithridates VI annexed Colchis c. 100 BCE (before 83, when he put down a rising). Traditional (nominal) start: c. 1250 BCE (Aeetes and the '
          'Argonauts, Greek myth; Tukulti-Ninurta I\'s and Tiglath-Pileser I\'s "kings of the Upper Sea" read as Colchians by Melikishvili). Urartian Qulha (Sarduri II, c. 750–741) is recorded separately: its '
          'location is disputed and no ruler is named. ' + T_B[0] + 'known mainly from Greek writers (Herodotus, Xenophon, Strabo) with the archaeology of Vani; no ruler named in a record of its own time before c. 300.')
COL_ZH = ('黑海东岸之科尔喀斯（格鲁吉亚语埃格里西），里奥尼河（法西斯河）流域，其民为早期赞语（卡特维尔语）使用者。'
          '依S189 §11之R3澄清保留为证据等级B，比照夏处理（S190 D2 a）：一个阶段，不列仅见于后世传统之统治者，逐项标明不确定之处。'
          '约前550年为始：（1）存在与性质：斯特拉波称其王统治“分为斯凯普图赫之地”，权力有限，布朗德认为阿契美尼德与希腊化时代有本土王朝；科尔与采茨赫拉泽则认为“科尔喀斯”为部落联盟，并非统一王国；'
          '（2）起始：前6世纪，瓦尼之丰富墓葬、希腊殖民城（法西斯、狄俄斯库里亚斯）及北部科尔喀斯人每五年向波斯进贡（希罗多德）始显示政权之存在；前6—前5世纪之“科尔喀斯”钱币今归阿契美尼德行省所铸；'
          '（3）疆域：古典作者所述里奥尼河流域及自特拉佩祖斯至狄俄斯库里亚斯之海岸；Cliopatria之4.4万平方公里（前301—前231年）为一种复原；（4）统治者：阿凯斯（钱币铭文，前4世纪末）与阿库西洛科斯（前179年和约中之王侯，波利比乌斯；其领地有争议）为同时代记载仅见者；'
          '库吉（中世纪格鲁吉亚编年史）与萨乌拉切斯（普林尼）属后世传统，不列入；（5）终止：米特里达梯六世约前100年并吞科尔喀斯（前83年平定起事之前）。传统（名义）起始：约前1250年（埃厄忒斯与阿尔戈英雄，希腊神话；'
          '梅利基什维利将图库尔提-尼努尔塔一世与提格拉-帕拉萨尔一世之“上海诸王”解为科尔喀斯人）。乌拉尔图之库尔哈（萨尔杜里二世，约前750—前741年）另行记录：其位置有争议，且无王名。' + T_B[1] + '主要见于希腊作者（希罗多德、色诺芬、斯特拉波）并有瓦尼考古；约前300年以前无同时代记载所载之统治者。')
if A2:
    d.set_polity(COL, enwiki='Colchis', wikidata='Q183150', founder_en='', founder_zh='', evidence_tier='B', source=W + ';' + KTS)
    SPN(COL, 1, 'enwiki;' + KTS + ';' + BMC, COL_EN[0].upper() + COL_EN[1:], COL_ZH, certainty='disputed', start=-550, end=-100, start_precision='circa', end_precision='circa')
    rp(COL, [P(-550, -100, 'Classical Colchis', '古典时代之科尔喀斯',
               'The whole polity: from the 6th-century Greek colonies and Vani\'s rich burials (c. 550 BCE), tribute to Persia, the Ten Thousand\'s battle with the Colchians (400), the Hellenistic temple city of Vani, until Mithridates VI\'s annexation (c. 100 BCE).',
               '政权全期：自前6世纪希腊殖民城与瓦尼之丰富墓葬（约前550年）起，向波斯进贡，万人军与科尔喀斯人之战（前400年），希腊化时代之瓦尼神庙城，至米特里达梯六世并吞（约前100年）止。')],
       src='enwiki;' + KTS)
else:
    d.remove_polity(COL, reason_en='Removed under R3 a and the S189 R3 clarification (S190 D2 b): no ruler of Colchis is named in a record of its own time before c. 300 BCE; the kingdom of Aeetes is Greek myth, Qulha of the Urartian inscriptions is of disputed location and names no ruler, and "Colchis" was a political term for an alliance of tribes under sceptuchi (Strabo 11.2.18; Kohl and Tsetskhladze); the "Colchian" coins of the 6th–5th centuries are Achaemenid',
                    reason_zh='依R3 a及S189之R3澄清删除（S190 D2 b）：约前300年以前无同时代记载载科尔喀斯之统治者；埃厄忒斯之王国属希腊神话，乌拉尔图铭文之库尔哈位置有争议且无王名，“科尔喀斯”为斯凯普图赫治下部落联盟之政治称谓（斯特拉波11.2.18；科尔与采茨赫拉泽）；前6—前5世纪之“科尔喀斯”钱币属阿契美尼德',
                    source='enwiki;' + KTS + ';' + BMC)

# Phrygia (P00030; D3)
PS_ = -740 if A3 else -900
PHR_EN = ('the kingdom of Phrygia in west-central Anatolia with its capital at Gordion on the Sangarios. ' + (
          'Starts c. 740 BCE with Midas, its first attested ruler (S49 rule 2; S190 D3 a): Mita, king of Mushki, in Sargon II\'s annals 717–709, already reigning before 721 (Penn Museum), 738 or 742 in the Greek '
          'chronographers; Tumulus MM (felled c. 740) is the tomb of his predecessor. Gordias, his father in Greek tradition, is not entered. The Early Phrygian citadel at Gordion (c. 900–800, burned c. 800 in '
          'the new chronology; Tumulus W c. 850) shows an earlier state whose rulers are not named. ' if A3 else
          'Starts c. 900 BCE with the Early Phrygian citadel at Gordion (the new dendrochronological chronology: the Terrace Building and Megarons, Tumulus W c. 850, the Destruction Level c. 800; S190 D3 b); '
          'Midas (Mita of Mushki, 717–709) is its first attested ruler; Gordias, his father in Greek tradition, is not entered. ') +
          'Under Midas Phrygia, joined with the Mushki, reached the Halys and Tabal, intrigued with Assyria\'s vassals (Pisiri, Ambaris, Kurti, Awariku) and fought Sargon II (715–710); in 709 he sent tribute '
          'and handed over Awariku\'s envoys. He married a Greek princess of Cyme and gave a throne to Delphi. Ends c. 675 BCE (disputed): the Cimmerians under Dugdamme, allied with Rusa II of Urartu, overran '
          'Phrygia and Midas killed himself (Strabo; Africanus 676, Eusebius 696); Phrygia later fell to Lydia. Legacy start c. 1200 (the Phrygian migration) is a people, not a state. ' +
          (T_A[0] + 'first contemporary record 717 (Sargon II), within the first half of the polity.' if A3 else T_B[0] + 'first contemporary record 717 (Sargon II), after the midpoint of the polity.'))
PHR_ZH = ('安纳托利亚中西部之弗里吉亚王国，都桑加里奥斯河畔之戈尔迪翁。' + (
          '约前740年为始，以其最早可考之王弥达斯为首（S49第2条；S190 D3 a）：萨尔贡二世前717—前709年年代记所载穆什基王米塔，前721年以前已在位（宾大博物馆），希腊编年家作前738或前742年；'
          'MM号大墓（约前740年伐木）为其前任之墓。希腊传说其父戈尔迪亚斯不列入。戈尔迪翁早期弗里吉亚城堡（约前900—前800年，新年代学定其约前800年焚毁；W号墓约前850年）显示更早之国家，其王名不详。' if A3 else
          '约前900年为始，以戈尔迪翁之早期弗里吉亚城堡为据（树轮新年代学：台地建筑与大厅式建筑，W号墓约前850年，毁灭层约前800年；S190 D3 b）；弥达斯（穆什基王米塔，前717—前709年）为最早可考之王；希腊传说其父戈尔迪亚斯不列入。') +
          '弥达斯时弗里吉亚与穆什基联合，势及哈里斯河与塔巴尔，与亚述诸附庸（皮西里、安巴里斯、库尔提、阿瓦里库）往来，与萨尔贡二世交战（前715—前710年）；前709年纳贡，并交出阿瓦里库之使者。'
          '其娶库迈之希腊公主，献王座于德尔斐。约前675年止（有争议）：杜格达姆率辛梅里安人联合乌拉尔图之鲁萨二世蹂躏弗里吉亚，弥达斯自尽（斯特拉波；阿非利加努斯作前676年，优西比乌作前696年）；弗里吉亚后归吕底亚。'
          '旧起始约前1200年（弗里吉亚人迁徙）为族群而非国家。' +
          (T_A[1] + '最早同时代记载为前717年（萨尔贡二世），在政权前半期之内。' if A3 else T_B[1] + '最早同时代记载为前717年（萨尔贡二世），晚于政权中点。'))
d.set_polity(PHR, enwiki='Phrygia', wikidata='Q32579', founder_en='Midas', founder_zh='弥达斯', evidence_tier='A' if A3 else 'B', source=W + ';' + PMH)
SPN(PHR, 1, 'enwiki;' + PMH + ';' + PNC, PHR_EN[0].upper() + PHR_EN[1:], PHR_ZH, certainty='probable' if A3 else 'disputed', start=PS_, end=-675, start_precision='circa', end_precision='circa')
rp(PHR, ([] if A3 else [P(-900, -740, 'The Early Phrygian kingdom at Gordion', '戈尔迪翁之早期弗里吉亚王国',
                           'From the Early Phrygian citadel (c. 900 BCE): the Terrace Building and Megarons, Tumulus W (c. 850), the fire of c. 800 and the rebuilding of the citadel, until Midas (c. 740 BCE).',
                           '自早期弗里吉亚城堡（约前900年）起：台地建筑与大厅式建筑，W号墓（约前850年），约前800年之大火与城堡重建，至弥达斯（约前740年）止。')]) +
        [P(-740, -709, 'Midas and the Mushki', '弥达斯与穆什基',
           'From Midas (c. 740 BCE): union with the Mushki, expansion to the Halys and Tabal, intrigues with Assyria\'s vassals and war with Sargon II (715–710), until Midas sent tribute (709 BCE).',
           '自弥达斯（约前740年）起：与穆什基联合，扩展至哈里斯河与塔巴尔，与亚述诸附庸往来并与萨尔贡二世交战（前715—前710年），至弥达斯纳贡（前709年）止。'),
         P(-709, -675, 'Peace with Assyria and the Cimmerians', '与亚述议和及辛梅里安人',
           'From Midas\'s tribute to Sargon II (709 BCE): ties with the Greeks of Cyme and Delphi, the Cimmerian threat, until the Cimmerians overran Phrygia and Midas died (c. 675 BCE).',
           '自弥达斯向萨尔贡二世纳贡（前709年）起：与库迈及德尔斐希腊人之联系，辛梅里安人之威胁，至辛梅里安人蹂躏弗里吉亚、弥达斯身死（约前675年）止。')], src='enwiki;' + PMH)

# Lydia (P00031)
LYD_EN = ('the kingdom of Lydia in western Anatolia with its capital at Sardis, under the Mermnad dynasty. Starts c. 680 BCE with Gyges, the first Lydian king whose existence is shown by contemporary records '
          '(Gugu, king of Luddi, in Ashurbanipal\'s annals; Herodotus tells how he took the throne from Candaules). Gyges beat the Cimmerians (679, Livius), sought Assyrian help, sent Carian and Ionian soldiers to '
          'Psamtik I and fell in the Cimmerian sack of Sardis (644); Ardys and Sadyattes fought the Cimmerians and Treres; Alyattes (635–585) expelled them, extended Lydian rule over Phrygia to the Halys, struck '
          'the first coins and fought Media until the eclipse of 585; Croesus (585–546) subdued Ionia and Caria and issued the Croeseids. Ends in 546 BCE: Cyrus II took Sardis and Croesus (the traditional date; '
          'recent work holds that the fall cannot be dated closely). Traditional (nominal) start: c. 1185 BCE (Herodotus\'s Heraclids, 22 generations and 505 years before Gyges, after the Maeonian kings Manes and '
          'Atys; legendary or semi-legendary, I4 v1.16 clause 2). ' + T_A[0] + 'first contemporary record c. 665 (Ashurbanipal\'s annals).')
LYD_ZH = ('安纳托利亚西部之吕底亚王国，都萨第斯，美尔姆纳德王朝。约前680年为始，以巨吉斯为首，乃同时代记载可证之首位吕底亚王（亚述巴尼拔年代记载“卢迪之王古古”；希罗多德记其自坎道列斯手中夺位）。'
          '巨吉斯败辛梅里安人（前679年，Livius），求援于亚述，遣卡里亚与伊奥尼亚兵助普萨美提克一世，死于辛梅里安人劫掠萨第斯（前644年）；阿尔杜斯与萨杜阿铁斯与辛梅里安人及特雷雷斯人作战；'
          '阿律阿铁斯（前635—前585年）逐之，将吕底亚统治扩至弗里吉亚与哈里斯河，铸最早之钱币，与米底交战至前585年日食；克罗伊斯（前585—前546年）征服伊奥尼亚与卡里亚，铸克罗伊斯币。'
          '前546年止：居鲁士二世取萨第斯，俘克罗伊斯（传统年代；近来研究认为其陷落难以精确系年）。传统（名义）起始：约前1185年（希罗多德所记赫拉克勒斯王朝，在巨吉斯之前传22代、历505年，其前有迈奥尼亚王马奈斯与阿提斯；'
          '属传说或半传说，I4 v1.16第2款）。' + T_A[1] + '最早同时代记载约为前665年（亚述巴尼拔年代记）。')
d.set_polity(LYD, enwiki='Lydia', wikidata='Q620765', source=W + ';' + LGY)
SPN(LYD, 1, 'enwiki;' + LGY, LYD_EN[0].upper() + LYD_EN[1:], LYD_ZH, certainty='probable', start=-680, end=-546, start_precision='circa', end_precision='')
rp(LYD, [P(-680, -635, 'Gyges and the Cimmerian wars', '巨吉斯与辛梅里安战争',
           'From Gyges (c. 680 BCE): embassies to Ashurbanipal, troops for Psamtik I, attacks on Miletus, Smyrna and Colophon, the Cimmerian sacks of Sardis (644, 637) under Ardys and Sadyattes, until Alyattes (635 BCE).',
           '自巨吉斯（约前680年）起：遣使亚述巴尼拔，派兵助普萨美提克一世，攻米利都、士麦那与科洛丰，阿尔杜斯与萨杜阿铁斯时辛梅里安人两劫萨第斯（前644、前637年），至阿律阿铁斯（前635年）止。'),
         P(-635, -585, 'Alyattes', '阿律阿铁斯',
           'From Alyattes (635 BCE): the Cimmerians expelled, Phrygia annexed to the Halys, the first electrum coinage, the five-year war with Media, until the Battle of the Eclipse and his death (585 BCE).',
           '自阿律阿铁斯（前635年）起：逐辛梅里安人，并弗里吉亚至哈里斯河，铸最早之琥珀金币，与米底五年之战，至日食之战与其死（前585年）止。'),
         P(-585, -546, 'Croesus', '克罗伊斯',
           'From Croesus (585 BCE): Ionia, Aeolis and Caria subdued, the Croeseids and the temple of Artemis at Ephesus, alliances with Egypt, Babylon and Sparta, until Cyrus II took Sardis (546 BCE).',
           '自克罗伊斯（前585年）起：征服伊奥尼亚、埃奥利斯与卡里亚，克罗伊斯币与以弗所阿耳忒弥斯神庙，与埃及、巴比伦及斯巴达结盟，至居鲁士二世取萨第斯（前546年）止。')], src='enwiki;' + LGY)

# ------------------------------------------------------------------ 3. RULERS (enwiki "List of Neo-Hittite kings" checked row by row against the kingdoms' articles; the annals and inscriptions above for the decisive facts)
USED, DROP = set(), set()
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.king', role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=LNH):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', lst=LNH, src=W, alt_en='', alt_zh='', rid=None, title='title.king', role='monarch'):
    return R(pid, rid, en, zh, y, '', sp='floruit', cert=cert, x_en=x_en, x_zh=x_zh, lst=lst, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)

# --- Carchemish (new)
SC = 'enwiki;' + ZCA
R(CAR, None, 'Kuzi-Teshub', '库济-特舒卜', -1180, -1150, x_en='c. 1180–1150; son of Talmi-Teshub, the last Hittite viceroy; Great King of Carchemish, also ruling Melid', x_zh='约前1180—前1150年；赫梯末任副王塔尔米-特舒卜之子；卡尔凯美什大王，兼治梅利德', src=SC)
FL(CAR, 'Mazakarhuha', '马扎卡尔胡哈', -1150, 'early to mid 12th century; reign unclear', '前12世纪前中期；在位不详', src=SC)
FL(CAR, 'Ir-Teshub', '伊尔-特舒卜', -1130, 'mid to later 12th century; reign unclear', '前12世纪中后期；在位不详', src=SC, alt_en='Iri-Teshub', alt_zh='伊里-特舒卜')
FL(CAR, 'Ini-Teshub II', '伊尼-特舒卜二世', -1110, 'c. 1100; tributary of Tiglath-Pileser I', '约前1100年；提格拉-帕拉萨尔一世之纳贡者', cert='probable', src=SC)
FL(CAR, 'Tudhaliya', '图德哈里亚', -1050, '11th or 10th century; his place in the sequence is unclear', '前11或前10世纪；在世系中之位置不详', src=SC)
FL(CAR, 'Sapaziti', '萨帕齐提', -1025, 'later 11th or early 10th century; name read x-paziti', '前11世纪末或前10世纪初；名读作x-帕齐提', src=SC)
FL(CAR, 'Uratarhunza', '乌拉塔尔浑扎', -1000, 'son of Sapaziti; still Great King', '萨帕齐提之子；仍称大王', src=SC)
FL(CAR, 'Suhi I', '苏希一世', -975, 'possibly early 10th century; founder of the house of Suhi', '或为前10世纪初；苏希家之祖', src=SC)
FL(CAR, 'Astuwalamanza', '阿斯图瓦拉曼扎', -950, 'son of Suhi I', '苏希一世之子', src=SC)
FL(CAR, 'Suhi II', '苏希二世', -925, 'son of Astuwalamanza', '阿斯图瓦拉曼扎之子', cert='probable', src=SC)
FL(CAR, 'Katuwa', '卡图瓦', -900, 'son of Suhi II; c. 900 (Zondervan); the best attested king of the house, builder of the Long Wall and the Water Gate', '苏希二世之子；约前900年（《宗德万圣经百科》）；本家记载最详之王，建长墙与水门', cert='probable', src=SC)
FL(CAR, 'Suhi III', '苏希三世', -890, 'c. 890 in the table of enwiki "Carchemish"; not in the list', '英文维基“卡尔凯美什”表列约前890年；列表未载', src=SC)
R(CAR, None, 'Sangara', '桑加拉', -870, -848, x_en='c. 870–848; tributary of Ashurnasirpal II and Shalmaneser III; named in the Kubaba stele', x_zh='约前870—前848年；亚述纳西尔帕二世与沙尔马那塞尔三世之纳贡者；见于库巴巴碑', cert='certain', src=SC)
R(CAR, None, 'Astiruwa', '阿斯提鲁瓦', -848, -790, x_en='c. 848–790; founder of the house of Astiruwa (the table of enwiki "Carchemish" also names Isarwilamuwa and Kuwalanamuwa, c. 840–835)', x_zh='约前848—前790年；阿斯提鲁瓦家之祖（英文维基“卡尔凯美什”表另列伊萨尔维拉穆瓦与库瓦拉纳穆瓦，约前840—前835年）', src=SC)
FL(CAR, 'Yariri', '亚里里', -790, 'c. 790; regent for Astiruwa\'s son Kamani, a scholar who boasted of knowing twelve languages', '约前790年；阿斯提鲁瓦之子卡马尼之摄政，自称通十二种语言之学者', cert='probable', title='title.regent', role='regent', src=SC)
FL(CAR, 'Kamani', '卡马尼', -760, 'son of Astiruwa; the Kubaba stele (c. 790–760)', '阿斯提鲁瓦之子；库巴巴碑（约前790—前760年）', cert='probable', src=SC)
R(CAR, None, 'Pisiri', '皮西里', -738, -717, x_en='c. 738–717; tributary of Tiglath-Pileser III; captured by Sargon II (717); perhaps the son of Kamani\'s vizier Sastura', x_zh='约前738—前717年；提格拉-帕拉萨尔三世之纳贡者；为萨尔贡二世所俘（前717年）；或为卡马尼之宰相萨斯图拉之子', cert='certain', src=SC)

# --- Melid (new)
SM = 'enwiki;' + PLK
FL(MEL, 'PUGNUS-mili I', '普格努斯-米利一世', -1150, 'later 12th century; son of Kuzi-Teshub; "country-lord" of Malizi', '前12世纪后期；库济-特舒卜之子；马利齐之“国主”', cert='probable', src=SM)
FL(MEL, 'Runtiya', '伦提亚', -1135, 'son of PUGNUS-mili I; took the title of king (the Gürün inscription)', '普格努斯-米利一世之子；改称王（居伦铭文）', cert='probable', src=SM)
FL(MEL, 'Arnuwanti I', '阿尔努万提一世', -1125, 'brother of Runtiya', '伦提亚之弟', cert='probable', src=SM)
FL(MEL, 'PUGNUS-mili II', '普格努斯-米利二世', -1110, 'son of Arnuwanti I; probably the Allumari who paid tribute to Tiglath-Pileser I', '阿尔努万提一世之子；或即向提格拉-帕拉萨尔一世纳贡之阿卢马里', cert='probable', alt_en='Allumari', alt_zh='阿卢马里', src=SM)
FL(MEL, 'Arnuwanti II', '阿尔努万提二世', -1090, 'son of PUGNUS-mili II (the İspekçür and Darende monuments)', '普格努斯-米利二世之子（伊斯佩克丘尔与达伦德碑）', src=SM)
FL(MEL, 'PUGNUS-mili III', '普格努斯-米利三世', -1050, '11th or early 10th century; reign unclear', '前11世纪或前10世纪初；在位不详', src=SM)
FL(MEL, 'Taras', '塔拉斯', -1000, '11th–10th century; name written CRUS+RA/I-sa, read Taras', '前11—前10世纪；名作CRUS+RA/I-sa，读作塔拉斯', src=SM)
FL(MEL, 'Wasuruntiya', '瓦苏伦提亚', -980, 'son of Taras', '塔拉斯之子', src=SM)
FL(MEL, 'Halpasulupi', '哈尔帕苏卢皮', -960, 'son of Wasuruntiya', '瓦苏伦提亚之子', src=SM)
FL(MEL, 'Suwarimi', '苏瓦里米', -930, '11th or 10th century; reign unclear', '前11或前10世纪；在位不详', src=SM)
FL(MEL, 'Mariti', '马里提', -910, 'son of Suwarimi', '苏瓦里米之子', src=SM)
FL(MEL, 'Sahwi', '萨赫维', -870, 'known from inscriptions; possibly the later Sahu; Sa(?)tiruntiya also named', '见于铭文；或即其后之萨胡；另见萨(?)提伦提亚', src=SM)
R(MEL, None, 'Lalli', '拉利', -853, -835, x_en='at least 853–835; tributary of Shalmaneser III', x_zh='至少前853—前835年；沙尔马那塞尔三世之纳贡者', cert='certain', src=SM)
FL(MEL, 'Sahu', '萨胡', -790, 'early 8th century; Urartian tributary (Menua, Argishti I); perhaps Zakkur\'s opponent', '前8世纪初；乌拉尔图之纳贡者（米努阿、阿尔吉什提一世）；或为扎库尔之敌', src=SM)
R(MEL, None, 'Hilaruada', '希拉鲁阿达', -784, -755, x_en='c. 784–760/750; Urartian vassal (Sarduri II took 108 towns of Melid)', x_zh='约前784—前760/750年；乌拉尔图附庸（萨尔杜里二世取梅利德一百零八城）', src=SM, alt_en='Helaruada', alt_zh='赫拉鲁阿达')
R(MEL, None, 'Sulumal', '苏卢马尔', -743, -732, x_en='743–732; fought with Sarduri II in 743, then tributary of Tiglath-Pileser III', x_zh='前743—前732年；前743年随萨尔杜里二世作战，后为提格拉-帕拉萨尔三世之纳贡者', cert='certain', src=SM)
FL(MEL, 'Gunzinanu', '衮齐纳努', -720, 'removed by Sargon II (c. 719)', '为萨尔贡二世所废（约前719年）', cert='certain', src='enwiki;' + FRM, alt_en='Kunzinanu', alt_zh='昆齐纳努')
R(MEL, None, 'Tarhunazi', '塔尔胡纳齐', -719, -712, x_en='c. 719–712; set up by Sargon II, possibly Gunzinanu\'s son (investiture); turned to Midas; fled to Til-garimmu and was captured (712)', x_zh='约前719—前712年；萨尔贡二世所立，或为衮齐纳努之子（属册封）；转投弥达斯；逃至提尔-加里穆被俘（前712年）', cert='certain', src='enwiki;' + FRM)

# --- Gurgum (new)
SG = 'enwiki;' + PLG
FL(GUR, 'Astuwaramanza', '阿斯图瓦拉曼扎', -1000, 'late 11th century (the Luwian genealogy of Halparuntiya II)', '前11世纪末（哈尔帕伦提亚二世之卢维语谱系）', src=SG)
FL(GUR, 'Muwatalli I', '穆瓦塔利一世', -975, 'early 10th century; son of Astuwaramanza', '前10世纪初；阿斯图瓦拉曼扎之子', src=SG)
FL(GUR, 'Larama I', '拉拉马一世', -950, 'c. 950; son of Muwatalli I; replanted crops and vineyards', '约前950年；穆瓦塔利一世之子；复植农田与葡萄园', cert='probable', src=SG)
FL(GUR, 'Muwizi', '穆维齐', -925, 'later 10th century; son of Larama I', '前10世纪后期；拉拉马一世之子', src=SG)
FL(GUR, 'Halparuntiya I', '哈尔帕伦提亚一世', -880, 'earlier 9th century; son of Muwizi', '前9世纪前期；穆维齐之子', cert='probable', src=SG)
FL(GUR, 'Muwatalli II', '穆瓦塔利二世', -858, 'son of Halparuntiya I; submitted to Shalmaneser III with his daughter as tribute (858)', '哈尔帕伦提亚一世之子；以其女为贡向沙尔马那塞尔三世称臣（前858年）', cert='certain', alt_en='Mutallu', alt_zh='穆塔卢', src=SG)
R(GUR, None, 'Halparuntiya II', '哈尔帕伦提亚二世', -855, -830, x_en='c. 855–830; son of Muwatalli II; tribute in 853; campaigned against Hirika', x_zh='约前855—前830年；穆瓦塔利二世之子；前853年纳贡；征希里卡', alt_en='Qalparunda', alt_zh='卡尔帕伦达', src=SG)
FL(GUR, 'Larama II', '拉拉马二世', -820, 'later 9th century; son of Halparuntiya II', '前9世纪后期；哈尔帕伦提亚二世之子', cert='probable', alt_en='Palalam', alt_zh='帕拉拉姆', src=SG)
R(GUR, None, 'Halparuntiya III', '哈尔帕伦提亚三世', -805, -800, x_en='805–c. 800; son of Larama II; attacked Kummuh; Adad-nirari III fixed the frontier', x_zh='前805—约前800年；拉拉马二世之子；攻库穆赫；阿达德-尼拉里三世定其边界', sp='', alt_en='Qalparunda III', alt_zh='卡尔帕伦达三世', src='enwiki;' + OPZ)
R(GUR, None, 'Tarhulara', '塔尔胡拉拉', -743, -711, x_en='743–711; joined Sarduri II, pardoned; tributary of Tiglath-Pileser III (738, 732); killed by his son', x_zh='前743—前711年；附萨尔杜里二世而获赦；提格拉-帕拉萨尔三世之纳贡者（前738、前732年）；为其子所弑', cert='certain', sp='', ep='', src='enwiki;' + SG8)
FL(GUR, 'Muwatalli III', '穆瓦塔利三世', -711, 'son of Tarhulara, whom he killed; deposed and deported by Sargon II (711)', '塔尔胡拉拉之子，弑父自立；为萨尔贡二世所废并迁（前711年）', cert='certain', alt_en='Mutallu', alt_zh='穆塔卢', src='enwiki;' + SG8)

# --- Kummuh (new)
SK = 'enwiki;' + OPZ
R(KUM, None, 'Hattusili I', '哈图西里一世', -866, -857, x_en='866–857; tributary of Ashurnasirpal II (866) and Shalmaneser III (858, 857)', x_zh='前866—前857年；亚述纳西尔帕二世（前866年）与沙尔马那塞尔三世（前858、前857年）之纳贡者', sp='', alt_en='Qatazilu', alt_zh='卡塔齐卢', src=SK)
FL(KUM, 'Kundashpi', '昆达什皮', -853, 'submitted to Shalmaneser III at Pitru (853)', '于皮特鲁向沙尔马那塞尔三世称臣（前853年）', cert='certain', src=SK)
R(KUM, None, 'Suppiluliuma', '苏庇路里乌玛', -805, -773, x_en='805–773 (Pazarcık stele); Assyrian Ushpilulume; the Boybeypınarı inscription', x_zh='前805—前773年（帕扎尔哲克石碑）；亚述称乌什皮卢卢梅；博伊贝伊珀纳尔铭文', sp='', ep='', cert='certain', alt_en='Ushpilulume', alt_zh='乌什皮卢卢梅', src=SK)
FL(KUM, 'Hattusili II', '哈图西里二世', -760, 'mid 8th century; son of Suppiluliuma (the Malpınarı inscription)', '前8世纪中叶；苏庇路里乌玛之子（马尔珀纳尔铭文）', cert='probable', src=SK)
R(KUM, None, 'Kushtashpi', '库什塔什皮', -755, -730, x_en='c. 755–730; tributary of Sarduri II, then of Tiglath-Pileser III (738, 732)', x_zh='约前755—前730年；先为萨尔杜里二世，后为提格拉-帕拉萨尔三世之纳贡者（前738、前732年）', cert='certain', src=SK)
R(KUM, None, 'Muwatalli', '穆瓦塔利', -712, -708, x_en='c. 712–708; given Melid by Sargon II (712); fled when Kummuh was annexed (708)', x_zh='约前712—前708年；萨尔贡二世以梅利德予之（前712年）；库穆赫被并时出逃（前708年）', ep='', cert='certain', alt_en='Mutallu', alt_zh='穆塔卢', src=SK)

# --- Pattin (new; D1)
SP_ = 'enwiki;' + CDS
FL(PAT, 'Taita I', '泰塔一世', -1050, '11th century; king of Palistin (the Aleppo temple inscriptions)', '前11世纪；帕利斯廷王（阿勒颇神庙铭文）', src=SP_)
FL(PAT, 'Taita II', '泰塔二世', -975, 'possibly a second Taita (the Meharde and Shaizar stelae of Queen Kupapiya)', '或为另一泰塔（王后库帕皮亚之梅哈尔德与沙伊扎尔碑）', src=SP_)
FL(PAT, 'Manana', '马纳纳', -950, '10th century; father of Suppiluliuma I (the Arsuz stelae)', '前10世纪；苏庇路里乌玛一世之父（阿尔苏兹石碑）', src=SP_)
FL(PAT, 'Suppiluliuma I', '苏庇路里乌玛一世', -925, 'late 10th century; son of Manana; war with Hiyawa (the Arsuz stelae)', '前10世纪末；马纳纳之子；与希亚瓦交战（阿尔苏兹石碑）', cert='probable', src=SP_)
FL(PAT, 'Halparuntiya I', '哈尔帕伦提亚一世', -900, '10th or early 9th century; reign unclear', '前10或前9世纪初；在位不详', src=SP_)
R(PAT, None, 'Lubarna I', '卢巴尔纳一世', -875, -858, x_en='c. 875–858; tributary of Ashurnasirpal II', x_zh='约前875—前858年；亚述纳西尔帕二世之纳贡者', alt_en='Labarna I', alt_zh='拉巴尔纳一世', src=SP_)
R(PAT, None, 'Suppiluliuma II', '苏庇路里乌玛二世', -858, -857, x_en='858–857; led the coalition against Shalmaneser III', x_zh='前858—前857年；率联军抗沙尔马那塞尔三世', sp='', cert='certain', alt_en='Sapalulme', alt_zh='萨帕卢尔梅', src=SP_)
R(PAT, None, 'Halparuntiya II', '哈尔帕伦提亚二世', -857, -853, x_en='857–853; tributary of Shalmaneser III (the Black Obelisk and the throne dais)', x_zh='前857—前853年；沙尔马那塞尔三世之纳贡者（黑色方尖碑与王座台）', sp='', cert='certain', alt_en='Qalparunda', alt_zh='卡尔帕伦达', src=SP_)
FL(PAT, 'Lubarna II', '卢巴尔纳二世', -831, 'killed by his people (831)', '为国人所弑（前831年）', cert='certain', alt_en='Labarna II', alt_zh='拉巴尔纳二世', src=SP_)
FL(PAT, 'Surri', '苏里', -831, 'made king by the people after Lubarna II\'s murder; died when Shalmaneser III\'s army came (831)', '卢巴尔纳二世遇弑后为国人所立；沙尔马那塞尔三世之军至时身死（前831年）', cert='probable', src=SP_)
if not A1:
    FL(PAT, 'Sasi', '萨西', -831, 'set on the throne by Shalmaneser III\'s army (831); read as a vassal king (D1 b)', '为沙尔马那塞尔三世之军所立（前831年）；视为附庸之王（D1 b）', cert='probable', src=SP_)
    FL(PAT, 'Tutammu', '图塔姆', -738, 'broke his oath to Tiglath-Pileser III; Unqi annexed (738)', '背弃对提格拉-帕拉萨尔三世之誓约；温基被并（前738年）', cert='certain', src=SP_)

# --- Hamath (new)
SH = 'enwiki;' + NZK
FL(HAM, 'Parita', '帕里塔', -870, 'first half of the 9th century; father of Urhilina (Luwian inscriptions)', '前9世纪前半；乌尔希利纳之父（卢维语铭文）', cert='probable', src=SH)
R(HAM, None, 'Urhilina', '乌尔希利纳', -853, -845, x_en='853–845; led the coalition at Qarqar with Hadadezer of Damascus', x_zh='前853—前845年；与大马士革之哈大底谢共率卡尔卡尔联军', sp='', cert='certain', alt_en='Irhuleni', alt_zh='伊尔胡勒尼', src=SH)
R(HAM, None, 'Uratami', '乌拉塔米', -840, -820, x_en='c. 840–820; son of Urhilina; possibly Assyrian Rudamu', x_zh='约前840—前820年；乌尔希利纳之子；或即亚述所称鲁达姆', src=SH)
FL(HAM, 'Zakkur', '扎库尔', -796, 'king of Hamath and Lu\'ash, a man of Ana; withstood Bar-Hadad\'s coalition at Hazrach (the Zakkur stele)', '哈马与卢阿什之王，阿纳人；于哈兹拉赫抵御巴尔-哈达德联军（扎库尔碑）', cert='certain', src=SH)
FL(HAM, 'Eni-ilu', '埃尼-伊卢', -738, 'tributary of Tiglath-Pileser III (738)', '提格拉-帕拉萨尔三世之纳贡者（前738年）', cert='certain', src=SH)
FL(HAM, 'Yau-bidi', '亚乌-比迪', -720, 'led the revolt of 720; defeated at Qarqar and flayed by Sargon II', '领导前720年之起事；于卡尔卡尔为萨尔贡二世所败并剥皮处死', cert='certain', alt_en='Ilu-bidi', alt_zh='伊卢-比迪', src='enwiki;' + OSG2)

# --- Bit Agusi (new)
SA = 'enwiki;' + EJR
FL(AGU, 'Gusi', '古西', -870, 'c. 870; Gusi of Yahan, tributary of Ashurnasirpal II; founder of the house', '约前870年；雅罕之古西，亚述纳西尔帕二世之纳贡者；本家之祖', cert='probable', src=SA)
R(AGU, None, 'Hadram', '哈德拉姆', -860, -830, x_en='c. 860–830; son of Gusi; Arame of Arpad, who paid a levy to Shalmaneser III (858)', x_zh='约前860—前830年；古西之子；即向沙尔马那塞尔三世纳贡之阿尔帕德王阿拉梅（前858年）', alt_en='Arame', alt_zh='阿拉梅', src=SA)
R(AGU, None, 'Attar-shumki I', '阿塔尔-舒姆基一世', -805, -796, x_en='c. 805–796; son of Hadram; led eight kings against Adad-nirari III (805)', x_zh='约前805—前796年；哈德拉姆之子；率八王抗阿达德-尼拉里三世（前805年）', cert='certain', src=SA)
FL(AGU, 'Bar-Hadad', '巴尔-哈达德', -796, 'son of Attar-shumki I; reign unclear', '阿塔尔-舒姆基一世之子；在位不详', src=SA)
FL(AGU, 'Attar-shumki II', '阿塔尔-舒姆基二世', -770, 'first half of the 8th century; son of Bar-Hadad', '前8世纪前半；巴尔-哈达德之子', cert='probable', src=SA)
R(AGU, None, "Mati'ilu", '马提-伊卢', -754, -740, x_en='c. 754–740; son of Attar-shumki II; the treaties with Ashur-nirari V and Bar-Ga\'yah (Sefire); lost Arpad to Tiglath-Pileser III', x_zh='约前754—前740年；阿塔尔-舒姆基二世之子；与亚述-尼拉里五世及巴尔-加亚立约（塞菲尔）；阿尔帕德失于提格拉-帕拉萨尔三世', ep='', cert='certain', src=SA)

# --- Sam'al (new)
SS = 'enwiki;' + USK
FL(SAM, 'Gabbar', '加巴尔', -900, 'c. 900; founder of Aramaean kingship (Kilamuwa\'s inscription)', '约前900年；阿拉姆王权之奠基者（基拉穆瓦铭文）', cert='probable', src=SS)
FL(SAM, 'Bamah', '巴马赫', -880, 'second king (Kilamuwa\'s inscription)', '第二王（基拉穆瓦铭文）', cert='probable', src=SS)
FL(SAM, 'Hayya', '哈亚', -858, 'fought Shalmaneser III at Lutibu (858) and paid tribute', '于卢提布与沙尔马那塞尔三世交战（前858年）后纳贡', cert='certain', alt_en='Hayyanu', alt_zh='哈亚努', src=SS)
FL(SAM, "Sha'il", '沙伊勒', -845, 'son of Hayya (Kilamuwa\'s inscription)', '哈亚之子（基拉穆瓦铭文）', cert='probable', src=SS)
R(SAM, None, 'Kilamuwa', '基拉穆瓦', -840, -815, x_en='c. 840–815; brother of Sha\'il; his Phoenician stele (c. 825)', x_zh='约前840—前815年；沙伊勒之弟；其腓尼基语碑（约前825年）', src=SS)
FL(SAM, 'Qarli', '卡尔利', -800, 'father of Panamuwa I', '帕纳穆瓦一世之父', cert='probable', src=SS)
R(SAM, None, 'Panamuwa I', '帕纳穆瓦一世', -790, -750, x_en='c. 790–750; son of Qarli; the Hadad statue', x_zh='约前790—前750年；卡尔利之子；哈达德像', src=SS)
R(SAM, None, 'Bar-Sur', '巴尔-苏尔', -750, -745, x_en='c. 750–745; son of Panamuwa I; killed by a usurper', x_zh='约前750—前745年；帕纳穆瓦一世之子；为篡位者所弑', src=SS)
R(SAM, None, 'Panamuwa II', '帕纳穆瓦二世', -743, -732, x_en='c. 743–732; son of Bar-Sur, restored by Tiglath-Pileser III; died with the Assyrian army at Damascus', x_zh='约前743—前732年；巴尔-苏尔之子，为提格拉-帕拉萨尔三世所复立；随亚述军死于大马士革', ep='', cert='certain', src=SS)
R(SAM, None, 'Bar-Rakib', '巴尔-拉基布', -732, -711, x_en='732–c. 711; son of Panamuwa II; loyal vassal of Tiglath-Pileser III; his palace inscriptions', x_zh='前732—约前711年；帕纳穆瓦二世之子；提格拉-帕拉萨尔三世之忠顺附庸；其宫殿铭文', sp='', src=SS)

# --- Bit Adini (new)
SB = 'enwiki;' + BRA
FL(ADI, 'Hapatila', '哈帕提拉', -900, 'late 10th or early 9th century; dynasty A of Masuwari', '前10世纪末或前9世纪初；马苏瓦里A王朝', src=SB)
FL(ADI, 'Ariyahina', '阿里亚希纳', -885, 'grandson of Hapatila; dynasty A', '哈帕提拉之孙；A王朝', src=SB)
FL(ADI, 'Hamiyata', '哈米亚塔', -878, 'dynasty B; son of a usurper', 'B王朝；篡位者之子', src=SB)
R(ADI, None, 'Ahuni', '阿胡尼', -875, -856, x_en='c. 875–856; ruler of Bit Adini; resisted Ashurnasirpal II and Shalmaneser III; lost Til Barsip (856)', x_zh='约前875—前856年；比特-阿迪尼之君；抵御亚述纳西尔帕二世与沙尔马那塞尔三世；失提尔-巴尔西普（前856年）', ep='', cert='certain', src='enwiki;' + BAD)

# --- Que (new; D6)
SQ = 'enwiki;' + LCK
R(QUE, None, 'Kate', '卡特', -858, -831, x_en='858–831; contributed troops in 858; deposed by Shalmaneser III at Tarsus (831)', x_zh='前858—前831年；前858年出兵；于塔尔苏斯为沙尔马那塞尔三世所废（前831年）', sp='', ep='', cert='certain', src='enwiki;' + CDS)
FL(QUE, 'Kirri', '基里', -831, 'brother of Kate, set up by Shalmaneser III (831)', '卡特之弟，为沙尔马那塞尔三世所立（前831年）', cert='certain', src='enwiki;' + CDS)
R(QUE, None, 'Awariku', '阿瓦里库', -738, -709, x_en='c. 738–709; tributary of Tiglath-Pileser III and Sargon II (the Çineköy bilingual); deposed (709)', x_zh='约前738—前709年；提格拉-帕拉萨尔三世与萨尔贡二世之纳贡者（哲内克伊双语铭文）；被废（前709年）', ep='', cert='certain', alt_en='Urikki', alt_zh='乌里基', src=SQ)
if A6:
    FL(QUE, 'Azatiwada', '阿扎提瓦达', -705, 'regent for Awariku\'s son after 705; builder of Azatiwadaya (the Karatepe bilingual; date disputed)', '前705年后为阿瓦里库之子摄政；阿扎提瓦达亚之营建者（卡拉泰佩双语铭文；年代有争议）', cert='disputed', title='title.regent', role='regent', src=SQ)

# --- Tabal (new; D1)
ST = 'enwiki;' + WTW
FL(TAB, 'Tuwati I', '图瓦提一世', -837, 'besieged in Artulu by Shalmaneser III (837)', '于阿尔图卢为沙尔马那塞尔三世所围（前837年）', cert='certain', src=ST)
FL(TAB, 'Kikki', '基基', -837, 'son of Tuwati I; paid tribute (837), possibly set up by Shalmaneser III', '图瓦提一世之子；纳贡（前837年），或为沙尔马那塞尔三世所立', cert='certain', src=ST)
FL(TAB, 'Tuwati II', '图瓦提二世', -745, 'mid 8th century; tributary of Tiglath-Pileser III before 738', '前8世纪中叶；前738年以前为提格拉-帕拉萨尔三世之纳贡者', cert='probable', src=ST)
R(TAB, None, 'Wasusarma', '瓦苏萨尔马', -740, -730, x_en='c. 740–730; son of Tuwati II; "Great King"; deposed by Tiglath-Pileser III (between 732 and 729)', x_zh='约前740—前730年；图瓦提二世之子；“大王”；为提格拉-帕拉萨尔三世所废（前732—前729年间）', cert='certain', alt_en='Wassurme', alt_zh='瓦苏尔梅', src=ST)
if not A1:
    R(TAB, None, 'Hulli', '胡利', -730, -721, x_en='c. 730–726 and from 721; set up by Tiglath-Pileser III ("son of a nobody"); deported by Shalmaneser V and restored by Sargon II', x_zh='约前730—前726年及前721年起；为提格拉-帕拉萨尔三世所立（“无名者之子”）；为沙尔马那塞尔五世所迁，萨尔贡二世复立之', cert='certain', src=ST)
    R(TAB, None, 'Ambaris', '安巴里斯', -721, -713, x_en='c. 721–713; son of Hulli; king of Bit-Burutash, son-in-law of Sargon II; deported (713)', x_zh='约前721—前713年；胡利之子；比特-布鲁塔什之王，萨尔贡二世之婿；被迁（前713年）', ep='', cert='certain', src=ST)

# --- Tuwana and Atuna (new)
SW_ = 'enwiki;' + ANA
FL(TUW, 'Saruwani', '萨鲁瓦尼', -760, 'first half of the 8th century (İVRİZ 2 names him in the dynasty)', '前8世纪前半（伊夫里兹2号碑列其于本王朝）', cert='probable', src=SW_)
FL(TUW, 'Muwaharani I', '穆瓦哈拉尼一世', -745, 'c. 740; father of Warpalawa II', '约前740年；瓦尔帕拉瓦二世之父', cert='probable', src=SW_)
R(TUW, None, 'Warpalawa II', '瓦尔帕拉瓦二世', -740, -710, x_en='c. 740–710; tributary of Tiglath-Pileser III (738) and Sargon II; the İvriz relief', x_zh='约前740—前710年；提格拉-帕拉萨尔三世（前738年）与萨尔贡二世之纳贡者；伊夫里兹浮雕', cert='certain', alt_en='Urballa', alt_zh='乌尔巴拉', src=SW_)
FL(TUW, 'Muwaharani II', '穆瓦哈拉尼二世', -710, 'end of the 8th century; son of Warpalawa II', '前8世纪末；瓦尔帕拉瓦二世之子', cert='probable', src=SW_)
FL(ATU, 'Ashwisi', '阿什维西', -738, 'tributary of Tiglath-Pileser III (738, 737) as Ushhitti or Ashhiti; father of Kurti', '以乌什希提或阿什希提之名为提格拉-帕拉萨尔三世之纳贡者（前738、前737年）；库尔提之父', cert='probable', alt_en='Ushhitti', alt_zh='乌什希提', src='enwiki;' + WTW)
FL(ATU, 'Kurti', '库尔提', -718, 'son of Ashwisi; received Shinukhtu from Sargon II (718); went over to Midas and back', '阿什维西之子；获萨尔贡二世所赐什努赫图（前718年）；转附弥达斯又复归', cert='certain', src='enwiki;' + WTW)
if BAH:
    FL(BAH, 'Kapara', '卡帕拉', -900, '10th or 9th century; son of Hadianu; builder of the hilani palace at Guzana', '前10或前9世纪；哈迪阿努之子；古扎纳希拉尼宫之营建者', src='enwiki;' + OGZ, lst=('enwiki "Kapara"', '英文维基“卡帕拉”'))
    FL(BAH, 'Abi-salamu', '阿比-萨拉穆', -894, 'tributary of Adad-nirari II at Sikani (894)', '于西卡尼向阿达德-尼拉里二世纳贡（前894年）', cert='certain', src='enwiki;' + OGZ, lst=('Oracc "Guzana"', 'Oracc“古扎纳”'))
if HIL:
    FL(HIL, 'Sandasarme', '桑达萨尔梅', -662, 'gave his daughter to Ashurbanipal (c. 662)', '以女嫁亚述巴尼拔（约前662年）', cert='certain', src='enwiki;' + LA6, lst=('enwiki "Ḫilakku"', '英文维基“希拉库”'))
    FL(HIL, 'Syennesis I', '叙恩内西斯一世', -585, 'mediated the peace between Lydia and Media (585; Herodotus)', '调停吕底亚与米底之和约（前585年；希罗多德）', cert='disputed', src='enwiki;' + LA6, lst=('enwiki "Ḫilakku"', '英文维基“希拉库”'))
    FL(HIL, 'Appuashu', '阿普阿舒', -557, 'king of Pirindu; driven from Ura by Neriglissar (557)', '皮林杜王；为涅里格利萨尔逐出乌拉（前557年）', cert='certain', src='enwiki;' + LA6, lst=('enwiki "Ḫilakku"; ABC 6', '英文维基“希拉库”；ABC 6'))

# --- Phrygia, Lydia, Colchis (legacy)
DEL('R000375', 'Gordias, father of Midas in Greek tradition (Herodotus, Arrian), is known only from later tradition; genealogical starts begin at the first attested ruler (S49 rule 2; S190)')
R(PHR, 'R000376', 'Midas', '弥达斯', -740, -675, x_en='c. 740–675; Mita, king of Mushki, in Sargon II\'s annals 717–709; 738–696 (Eusebius) or 742–676 (Africanus); killed himself when the Cimmerians overran Phrygia', x_zh='约前740—前675年；萨尔贡二世前717—前709年年代记载穆什基王米塔；优西比乌作前738—前696年，阿非利加努斯作前742—前676年；辛梅里安人蹂躏弗里吉亚时自尽', cert='probable', alt_en='Mita', alt_zh='米塔', src='enwiki;' + PMH, lst=('enwiki "Midas", "Phrygia"', '英文维基“弥达斯”“弗里吉亚”'))
LLY = ('enwiki "Lydia" (Mermnad dynasty)', '英文维基“吕底亚”（美尔姆纳德王朝）')
for rid, en, zh, s, e, cert, x_en, x_zh in [
        ('R000377', 'Gyges', '巨吉斯', -680, -644, 'certain', 'c. 680–644; Gugu of Luddi in Ashurbanipal\'s annals; Herodotus\'s dates are about 38 years higher (716–678); killed by the Cimmerians', '约前680—前644年；亚述巴尼拔年代记载卢迪之古古；希罗多德之年代约早38年（前716—前678年）；为辛梅里安人所杀'),
        ('R000378', 'Ardys', '阿尔杜斯', -644, -637, 'probable', '644–637; son of Gyges; took Priene; renewed embassies to Assyria', '前644—前637年；巨吉斯之子；取普里埃内；复遣使亚述'),
        ('R000379', 'Sadyattes', '萨杜阿铁斯', -637, -635, 'probable', '637–635; son of Ardys', '前637—前635年；阿尔杜斯之子'),
        ('R000380', 'Alyattes', '阿律阿铁斯', -635, -585, 'probable', '635–585; son of Sadyattes; expelled the Cimmerians, annexed Phrygia, fought Media', '前635—前585年；萨杜阿铁斯之子；逐辛梅里安人，并弗里吉亚，与米底交战'),
        ('R000381', 'Croesus', '克罗伊斯', -585, -546, 'certain', '585–546; son of Alyattes; captured by Cyrus II at Sardis', '前585—前546年；阿律阿铁斯之子；于萨第斯为居鲁士二世所俘')]:
    R(LYD, rid, en, zh, s, e, cert=cert, sp='circa', ep='circa', x_en=x_en, x_zh=x_zh, src='enwiki;' + LGY, lst=LLY)
if A2:
    DEL('R000369', 'Kuji, eristavi of Egrisi in the medieval Georgian chronicles (Leonti Mroveli), is later tradition; rulers known only from later tradition are not entered for a tier B polity treated as Xia (S189 §11; S190 D2 a)')
    DEL('R000371', 'Saulaces, the gold-rich king of Pliny\'s Natural History, is later tradition; not entered (S189 §11; S190 D2 a)')
    FL(COL, 'Akes', '阿凯斯', -300, 'late 4th century; "of King Akes" on a coin (attribution to Colchis disputed)', '前4世纪末；钱币铭文“阿凯斯王之”（归属科尔喀斯有争议）', cert='disputed', rid='R000370', src='enwiki;' + BMC, lst=('enwiki "Colchis" (rulers)', '英文维基“科尔喀斯”（统治者）'))
    FL(COL, 'Akusilochus', '阿库西洛科斯', -179, 'a dynast in the peace of 179 between Pontus and its enemies (Polybius 25.2); his realm (Colchis or the steppe) is disputed', '前179年本都与其敌之和约中之王侯（波利比乌斯25.2）；其领地（科尔喀斯或草原）有争议', cert='disputed', src='enwiki;' + BMC, lst=('enwiki "Colchis" (rulers)', '英文维基“科尔喀斯”（统治者）'))

assert LEGACY <= USED | DROP, sorted(LEGACY - USED - DROP)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
d.delete_term('places', 'place.aea', reason='unused after Colchis was re-sourced (the mythical city of Aeetes; S190 D2)', source=W)
if not A2:
    for voc, tid in (('ethnic_groups', 'eth.colchian'), ('languages', 'lang.zan'), ('religions', 'rel.ancient_georgian_polytheism')):
        d.delete_term(voc, tid, reason='unused after the removal of Colchis (P00029; V12) (S190 D2 b)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS = 'gov.mon.absolute'
def std(pid, seat, gov_n, rel, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), gov=ABS, cap_cert='probable', src=W, gov_cert='probable', rel_cert='probable', lang_cert='probable'):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n, cert=gov_cert, src=src)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n, cert=cap_cert, src=src)
    att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n, cert=rel_cert, src=src)
    att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n, cert=lang_cert, src=src)
    if eth:
        att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert, src=src)
LUW = ('Hieroglyphic Luwian, the language of the royal inscriptions', '象形卢维语，王室铭文之语言')
LRL = 'rel.anatolian_polytheism'
HK = ('Hereditary kingship', '世袭王权')
std(CAR, 'place.carchemish', ('Hereditary kingship; Great Kings to c. 975, then "country-lords" and a regent', '世袭王权；约前975年以前称大王，其后为“国主”，并有摄政'), LRL, ('Kubaba and the stag-god Karhuha, gods of Carchemish', '卡尔凯美什之神库巴巴与鹿神卡尔胡哈'),
    'lang.luwian', LUW, 'eth.luwian', eth_n=('The Hittite royal line and a Luwian population', '赫梯王系与卢维人口'), src='enwiki;' + ZCA)
std(MEL, 'place.melid', ('Hereditary kingship ("country-lord", then king)', '世袭王权（先称“国主”，后称王）'), LRL, ('The Storm-god Tarhunza (the Lion Gate reliefs)', '风暴神塔尔浑扎（狮门浮雕）'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + PLK)
std(GUR, 'place.marqas', HK, LRL, ('Luwian gods (Tarhunza, Kubaba)', '卢维诸神（塔尔浑扎、库巴巴）'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + PLG)
std(KUM, 'place.kummuh', HK, LRL, ('Luwian gods (Tarhunza)', '卢维诸神（塔尔浑扎）'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + OPZ)
std(PAT, 'place.kunulua', HK, LRL, ('The Storm-god of Aleppo and the "Queen of the Land" (Kubaba)', '阿勒颇风暴神与“国之女王”（库巴巴）'), 'lang.luwian', LUW, 'eth.luwian',
    eth_n=('Luwians, perhaps with Aegean (Philistine) settlers absorbed', '卢维人，或融合爱琴海（非利士）移民'), cap_n=('Kunulua (Tell Tayinat); Aleppo in Taita\'s time', '库努卢阿（塔伊纳特丘）；泰塔时兼有阿勒颇'), src='enwiki;' + CDS)
att_rng(PAT, 'capital', 'place.aleppo', 'secondary', -1050, -950, 'false', 'Aleppo, whose Storm-god temple holds Taita\'s inscriptions', '阿勒颇，其风暴神庙存泰塔铭文', cert='disputed', src='enwiki;' + CDS)
std(HAM, 'place.hamath', ('Hereditary kingship; a new Aramaean dynasty under Zakkur', '世袭王权；扎库尔时为阿拉姆新王朝'), 'rel.west_semitic_polytheism', ('Baalshamayn and Iluwer (Zakkur); Luwian gods under Parita\'s house', '巴力沙门与伊卢维尔（扎库尔）；帕里塔家时奉卢维诸神'),
    'lang.luwian', ('Luwian under Parita\'s house; Old Aramaic under Zakkur', '帕里塔家时用卢维语；扎库尔时用古阿拉姆语'), 'eth.luwian', src='enwiki;' + NZK)
att_rng(HAM, 'language', 'lang.old_aramaic', 'official', -800, -720, 'false', 'Old Aramaic (the Zakkur stele)', '古阿拉姆语（扎库尔碑）', src='enwiki;' + NZK)
att_rng(HAM, 'ethnic_group', 'eth.aramean', 'ruling', -800, -720, 'false', 'Zakkur\'s Aramaean dynasty', '扎库尔之阿拉姆王朝', src='enwiki;' + NZK)
std(AGU, 'place.arpad', HK, 'rel.west_semitic_polytheism', ('Hadad and the gods of the Sefire treaties', '哈达德与塞菲尔条约所列诸神'), 'lang.old_aramaic', ('Old Aramaic (the Sefire stelae)', '古阿拉姆语（塞菲尔石碑）'), 'eth.aramean', src='enwiki;' + EJR)
std(SAM, 'place.samal', HK, 'rel.west_semitic_polytheism', ('Hadad, El, Rakib-El, Baal-Semed and Baal-Hammon', '哈达德、埃勒、拉基布-埃勒、巴力-塞梅德与巴力-哈蒙'), 'lang.old_aramaic',
    ('Samalian and Old Aramaic; Phoenician in Kilamuwa\'s inscription', '萨马勒语与古阿拉姆语；基拉穆瓦铭文用腓尼基语'), 'eth.aramean', eth_n=('An Aramaean dynasty over a Luwian population', '统治卢维人口之阿拉姆王朝'), src='enwiki;' + USK)
std(ADI, 'place.til_barsip', HK, LRL, ('The Storm-god of Masuwari', '马苏瓦里之风暴神'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + BRA)
att_rng(ADI, 'ethnic_group', 'eth.aramean', 'ruling', -875, -856, 'false', 'The Aramaean house of Adini under Ahuni', '阿胡尼治下之阿拉姆阿迪尼家', cert='disputed', src='enwiki;' + BRA)
std(QUE, 'place.adana', ('Hereditary kingship of the house of Muksas (Mopsos)', '穆克萨斯（摩普索斯）家之世袭王权'), LRL, ('Tarhunza and Baal; the Storm-god of the Çineköy statue', '塔尔浑扎与巴力；哲内克伊雕像之风暴神'), 'lang.luwian',
    ('Hieroglyphic Luwian with Phoenician in the bilinguals', '象形卢维语，双语铭文兼用腓尼基语'), 'eth.luwian', src='enwiki;' + LCK)
att_rng(QUE, 'language', 'lang.phoenician', 'official', -738, -696, 'false', 'Phoenician, the second language of the Çineköy and Karatepe bilinguals', '腓尼基语，哲内克伊与卡拉泰佩双语铭文之第二语言', src='enwiki;' + LCK)
std(TAB, '', ('Hereditary kingship; "Great King" under Tuwati II and Wasusarma', '世袭王权；图瓦提二世与瓦苏萨尔马时称“大王”'), LRL, ('Luwian gods (Tarhunza, Sarruma)', '卢维诸神（塔尔浑扎、萨鲁玛）'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + WTW)
std(TUW, 'place.tyana', HK, LRL, ('Tarhunza of the vineyard (the İvriz relief)', '葡萄园之塔尔浑扎（伊夫里兹浮雕）'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + ANA)
std(ATU, '', HK, LRL, ('Tarhunza and Runtiya (Kurti\'s stele)', '塔尔浑扎与伦提亚（库尔提碑）'), 'lang.luwian', LUW, 'eth.luwian', src='enwiki;' + WTW)
if BAH:
    std(BAH, 'place.guzana', HK, 'rel.west_semitic_polytheism', ('Hadad of Sikani', '西卡尼之哈达德'), 'lang.old_aramaic', ('Old Aramaic', '古阿拉姆语'), 'eth.aramean', src='enwiki;' + OGZ, cap_cert='disputed')
if HIL:
    std(HIL, '', HK, LRL, ('Luwian gods; Phrygian cult of Kubeleya', '卢维诸神；弗里吉亚之库贝雷亚崇拜'), 'lang.luwian', ('Luwian (personal names)', '卢维语（人名）'), 'eth.luwian', src='enwiki;' + LA6, lang_cert='disputed')
std(PHR, 'place.gordion', ('Hereditary kingship', '世袭王权'), LRL, ('Matar Kubeleya, the Mountain Mother, and the storm-god Tiws', '山母马塔尔·库贝雷亚与风暴神提乌斯'), 'lang.phrygian', ('Old Phrygian, written in an alphabet from the Phoenician (the Gordion inscriptions)', '古弗里吉亚语，以源自腓尼基字母之字母书写（戈尔迪翁铭文）'),
    'eth.phrygian', src='enwiki;' + PMH)
std(LYD, 'place.sardis', ('Hereditary kingship of the Mermnad dynasty', '美尔姆纳德王朝之世袭王权'), LRL, ('Kufaws (Cybele), Artimus and Lefs', '库法乌斯（库柏勒）、阿尔提穆斯与勒弗斯'), 'lang.lydian', ('Lydian', '吕底亚语'), 'eth.lydian', src='enwiki;' + LGY)
if A2:
    std(COL, 'place.vani', ('Kings ruling through sceptuchi (Strabo 11.2.18); whether a unified kingdom existed is disputed', '通过斯凯普图赫统治之王（斯特拉波11.2.18）；是否存在统一王国有争议'), 'rel.ancient_georgian_polytheism',
        ('Local cults at the Vani sanctuaries', '瓦尼圣所之本地崇拜'), 'lang.zan', ('Early Zan (Kartvelian), inferred; no texts survive', '早期赞语（卡特维尔语），推断；无文本存世'), 'eth.colchian',
        cap_n=('Vani, the temple city and possible royal centre (the seat is not known from texts)', '瓦尼，神庙城，或为王家中心（文献不载其都）'), gov='gov.mon', cap_cert='disputed', gov_cert='disputed', lang_cert='disputed', src='enwiki;' + KTS)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
EPOP = ('Population: estimate (order of magnitude; no census survives for the Iron Age kingdoms of Anatolia and Syria; every reading gives Population D).',
        '人口：估计（数量级；安纳托利亚与叙利亚铁器时代诸国无户口存世；各种解读均为人口等级D）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs} BCE, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”前{yrs.replace("–", "—前")}年多边形，{a:g}千平方公里。' + azh)
MEAS = {
    CAR: [E(41, -1100, 0.29, 'Kuzi-Teshub\'s realm from the Euphrates bend to Melid and south-east Anatolia.', '库济-特舒卜之领域，自幼发拉底河曲至梅利德及安纳托利亚东南。'),
          E(8.6, -900, 0.115, 'the city-state round Carchemish on both banks of the Euphrates.', '幼发拉底河两岸以卡尔凯美什为中心之城邦。'),
          E(7.4, -780, 0.105, 'the kingdom round Carchemish after Til Barsip became Assyrian.', '提尔-巴尔西普归亚述后卡尔凯美什周围之王国。')],
    MEL: [E(15.5, -1100, 0.098, 'the Malatya plain and the Euphrates valley north of Kummuh.', '马拉蒂亚平原及库穆赫以北之幼发拉底河谷。'),
          E(12.2, -950, 0.087, 'the Malatya plain.', '马拉蒂亚平原。'),
          E(13.1, -780, 0.094, 'the Malatya plain and its uplands.', '马拉蒂亚平原及其高地。')],
    GUR: [E(6.6, -950, 0.066, 'the plain of Maraş.', '马拉什平原。'),
          E(7.3, -830, 0.078, 'the plain of Maraş and its valleys.', '马拉什平原及其河谷。'),
          E(5.7, -730, 0.063, 'the plain of Maraş after a hundred towns were destroyed (743).', '百城被毁（前743年）后之马拉什平原。')],
    KUM: [E(8.1, -850, 0.079, 'the west bank of the Euphrates loop round Samsat.', '萨姆萨特周围幼发拉底河曲之西岸。'),
          E(9.4, -790, 0.088, 'with the land granted at the Pazarcık frontier.', '含帕扎尔哲克边界所得之地。'),
          E(8.9, -735, 0.084, 'the kingdom before Melid was added (712).', '获梅利德（前712年）以前之王国。')],
    PAT: [E(18.4, -1000, 0.152, 'Taita\'s Palistin from the Amuq plain to Aleppo and Shaizar.', '泰塔之帕利斯廷，自阿穆克平原至阿勒颇与沙伊扎尔。'),
          E(7.1, -910, 0.072, 'the Amuq plain and the lower Orontes.', '阿穆克平原与奥龙特斯河下游。'),
          E(6.3, -850, 0.069, 'the Amuq plain with Hazazu and Aribua.', '阿穆克平原及哈扎祖与阿里布阿。')] + ([] if A1 else [
          E(5.4, -780, 0.058, 'Unqi, the Amuq plain.', '温基，阿穆克平原。')]),
    HAM: [E(15.2, -850, 0.141, 'the middle Orontes round Hamath.', '哈马周围之奥龙特斯河中游。'),
          E(22.3, -780, 0.198, 'Hamath with Lu\'ash (Luhuti) and Hazrach.', '哈马及卢阿什（卢胡提）与哈兹拉赫。'),
          E(11.8, -730, 0.118, 'Hamath after the northern districts were annexed (738).', '北部诸区被并（前738年）后之哈马。')],
    AGU: [E(7.2, -850, 0.082, 'Arpad and the plain north of Aleppo.', '阿尔帕德及阿勒颇以北之平原。'),
          E(9.1, -780, 0.096, 'from Azaz to the frontier with Hamath.', '自阿扎兹至与哈马之边界。'),
          E(12.4, -748, 0.121, 'Arpad with Aleppo at the height of its power.', '国势鼎盛时之阿尔帕德及阿勒颇。')],
    SAM: [E(4.1, -860, 0.046, 'the Kara Su valley at the foot of the Amanus.', '阿马努斯山麓之卡拉苏河谷。'),
          E(5.1, -780, 0.054, 'with lands won from Carchemish and Que.', '含得自卡尔凯美什与奎之地。'),
          E(5.6, -725, 0.061, 'the kingdom under Panamuwa II and Bar-Rakib.', '帕纳穆瓦二世与巴尔-拉基布治下之王国。')],
    ADI: [E(10.2, -880, 0.101, 'both banks of the Euphrates south of Carchemish (Britannica).', '卡尔凯美什以南幼发拉底河两岸（大英百科）。')],
    QUE: [E(10.3, -845, 0.123, 'the Cilician plain with Adana and Tarsus.', '奇里乞亚平原及阿达纳与塔尔苏斯。'),
          E(9.2, -800, 0.112, 'the Cilician plain.', '奇里乞亚平原。'),
          E(11.6, -725, 0.132, 'with the frontier region granted after 743.', '含前743年后所赐之边区。')] + ([
          E(9.6, -700, 0.106, 'the Cilician plain after the restoration.', '复兴后之奇里乞亚平原。')] if A6 else []),
    TAB: [E(30.4, -800, 0.197, 'Tabal proper south of the Halys before its expansion.', '扩张以前哈里斯河以南之塔巴尔本国。'),
          G(38.6, -735, 0.248, 'Tabal Kingdom', '750–701')] + ([] if A1 else [
          E(40.5, -718, 0.262, 'Bit-Burutash enlarged by Sargon II.', '萨尔贡二世所扩之比特-布鲁塔什。')]),
    TUW: [E(5.9, -750, 0.049, 'the plain of Tyana north of the Cilician Gates.', '奇里乞亚门以北之提亚纳平原。'),
          E(7.6, -725, 0.062, 'with the Ivriz valley and cities of Bit-Burutash.', '含伊夫里兹河谷与比特-布鲁塔什诸城。')],
    ATU: [E(5.2, -725, 0.043, 'northern Cappadocia south of the Halys bend, with Shinukhtu after 718.', '哈里斯河曲以南之卡帕多西亚北部，前718年后含什努赫图。')],
    PHR: ([] if A3 else [G(29.5, -800, 0.21, 'Phrygia', '900–751', 'The Early Phrygian kingdom round Gordion.', '戈尔迪翁周围之早期弗里吉亚王国。')]) + [
          G(78.6, -725, 0.42, 'Phrygia', '750–701', 'Midas\'s kingdom before its greatest extent.', '鼎盛以前之弥达斯王国。'),
          G(188.1, -690, 0.66, 'Phrygia', '700–676', 'Midas\'s realm to the Halys and Tabal; the limits of his overlordship are uncertain.', '弥达斯之疆域至哈里斯河与塔巴尔；其宗主权之界限不确。', cert='disputed')],
    LYD: [G(24.8, -660, 0.31, 'Lydia', '675–651', 'Sardis, the Hermus valley and the Lydian heartland.', '萨第斯、赫尔姆斯河谷与吕底亚腹地。'),
          G(255.6, -620, 1.15, 'Lydia', '630–616', 'Cliopatria draws the empire to the Halys from 630; Alyattes\' conquest of Phrygia came in his later years.', 'Cliopatria自前630年起绘其帝国至哈里斯河；阿律阿铁斯征服弗里吉亚在其晚年。', cert='disputed'),
          G(256.0, -570, 1.45, 'Lydia', '600–551', 'Croesus\'s kingdom west of the Halys.', '克罗伊斯哈里斯河以西之王国。')],
}
if BAH:
    MEAS[BAH] = [E(6.2, -885, 0.057, 'the upper Khabur round Guzana and Sikani.', '古扎纳与西卡尼周围之哈布尔河上游。')]
if HIL:
    MEAS[HIL] = [E(12.7, -620, 0.093, 'Rough Cilicia west of the Cilician plain.', '奇里乞亚平原以西之崎岖奇里乞亚。')]
if A2:
    MEAS[COL] = [G(44.1, -260, 0.28, 'Colchis', '281–240', 'One reconstruction of a disputed extent; every reading lies below 100 thousand km² (Area D).', '为有争议疆域之一种复原；各种解读均在十万平方公里以下（面积等级D）。', cert='disputed')]
GRADED = LEG + NEW
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
d.link_event('E02783', HAM, 'party', '', source='enwiki;' + NZK)
ev('Tiglath-Pileser I\'s campaigns in the west', '提格拉-帕拉萨尔一世之西征', 'evt.invasion', -1110, -1110, [(ASY, 'party', ''), (CAR, 'affected', ''), (MEL, 'affected', '')],
   'Tiglath-Pileser I crossed the Euphrates and received tribute from Ini-Teshub of Carchemish and Allumari of Melid.', '提格拉-帕拉萨尔一世渡幼发拉底河，受卡尔凯美什之伊尼-特舒卜与梅利德之阿卢马里之贡。',
   src='enwiki;' + ZCA, start_precision='circa', end_precision='circa')
ev('Ashurnasirpal II\'s western campaign', '亚述纳西尔帕二世之西征', 'evt.invasion', -870, -870, [(ASY, 'party', ''), (PAT, 'affected', 'phase'), (AGU, 'affected', 'start'), (CAR, 'affected', '')],
   'Ashurnasirpal II crossed the Euphrates, received tribute from Sangara of Carchemish and Gusi of Yahan, and took Hazazu and Aribua from Lubarna of Pattin, who paid tribute at Kunulua.',
   '亚述纳西尔帕二世渡幼发拉底河，受卡尔凯美什之桑加拉与雅罕之古西之贡，取帕廷卢巴尔纳之哈扎祖与阿里布阿，卢巴尔纳于库努卢阿纳贡。', src='enwiki;' + CDS, start_precision='circa', end_precision='circa')
ev('Shalmaneser III\'s first western campaign', '沙尔马那塞尔三世首次西征', 'evt.war', -858, -858, [(ASY, 'party', ''), (SAM, 'party', ''), (PAT, 'party', ''), (CAR, 'party', ''), (ADI, 'party', ''), (QUE, 'party', 'start'), (GUR, 'affected', 'phase'), (KUM, 'affected', ''), (AGU, 'affected', '')],
   'Shalmaneser III defeated the coalition of Sam\'al, Pattin, Carchemish and Bit Adini at Lutibu and Alimush, with troops of Que and Hilakku; Gurgum, Kummuh and Arame of Arpad submitted.',
   '沙尔马那塞尔三世于卢提布与阿利穆什败萨马勒、帕廷、卡尔凯美什与比特-阿迪尼联军（奎与希拉库亦出兵）；古尔古姆、库穆赫与阿尔帕德之阿拉梅称臣。', certainty='certain', src='enwiki;' + CDS)
ev('Shalmaneser III\'s conquest of Bit Adini', '沙尔马那塞尔三世征服比特-阿迪尼', 'evt.annexation', -856, -856, [(ASY, 'party', ''), (ADI, 'affected', 'end')],
   'After three campaigns Shalmaneser III took Til Barsip from Ahuni, renamed it Kar-Shalmaneser and made it a provincial capital.', '经三次征伐，沙尔马那塞尔三世自阿胡尼手中取提尔-巴尔西普，改名卡尔-沙尔马那塞尔，以为行省治所。',
   certainty='certain', src='enwiki;' + BAD)
ev('Shalmaneser III\'s campaign in Tabal', '沙尔马那塞尔三世征塔巴尔', 'evt.invasion', -837, -837, [(ASY, 'party', ''), (TAB, 'affected', 'start'), (QUE, 'affected', '')],
   'Shalmaneser III crossed the Anti-Taurus, besieged Tuwati in Artulu and received tribute from his son Kikki and twenty-four kings of Tabal; on his return he besieged Kate of Que in Pahri.',
   '沙尔马那塞尔三世越过安蒂托罗斯山，围图瓦提于阿尔图卢，受其子基基及塔巴尔二十四王之贡；归途围奎之卡特于帕赫里。', src='enwiki;' + WTW)
ev('Shalmaneser III deposes Kate of Que', '沙尔马那塞尔三世废奎王卡特', 'evt.succession', -831, -831, [(ASY, 'party', ''), (QUE, 'affected', 'phase')],
   'At Tarsus Shalmaneser III deposed Kate and made his brother Kirri king of Que.', '沙尔马那塞尔三世于塔尔苏斯废卡特，立其弟基里为奎王。', certainty='certain', src='enwiki;' + CDS)
ev('Revolt in Pattin', '帕廷之乱', 'evt.coup', -831, -831, [(PAT, 'affected', 'end' if A1 else 'phase'), (ASY, 'party', '')],
   'The people of Pattin killed Lubarna II and made Surri king; Shalmaneser III\'s commander Dayyan-Ashur came, Surri died and Sasi was set on the throne.',
   '帕廷国人弑卢巴尔纳二世，立苏里为王；沙尔马那塞尔三世之统帅达彦-亚述至，苏里身死，立萨西为王。', src='enwiki;' + CDS)
ev('Adad-nirari III and the coalition of Attar-shumki', '阿达德-尼拉里三世与阿塔尔-舒姆基之联盟', 'evt.war', -805, -805, [(ASY, 'party', ''), (AGU, 'party', 'phase'), (KUM, 'party', 'phase'), (GUR, 'party', ''), (MEL, 'party', ''), (QUE, 'party', '')] + ([] if A1 else [(PAT, 'party', '')]) + [(SAM, 'party', '')],
   'At Kummuh\'s call Adad-nirari III defeated Attar-shumki of Arpad and eight kings at Paqarhubuna and fixed the frontier between Kummuh and Gurgum (the Pazarcık stele).',
   '应库穆赫之请，阿达德-尼拉里三世于帕卡尔胡布纳败阿尔帕德之阿塔尔-舒姆基与八王，并定库穆赫与古尔古姆之边界（帕扎尔哲克石碑）。', certainty='certain', src='enwiki;' + OPZ)
ev('Siege of Hazrach', '哈兹拉赫之围', 'evt.siege', -796, -796, [(HAM, 'affected', ''), (DAM, 'party', ''), (AGU, 'party', '')] + ([] if A1 else [(PAT, 'party', '')]) + [(QUE, 'party', ''), (GUR, 'party', ''), (SAM, 'party', ''), (MEL, 'party', '')],
   'Bar-Hadad son of Hazael of Damascus, Bar-Gush of Arpad and kings of Que, Pattin, Gurgum, Sam\'al and Melid besieged Zakkur of Hamath in Hazrach, which held out.',
   '大马士革哈薛之子巴尔-哈达德、阿尔帕德之巴尔-古什及奎、帕廷、古尔古姆、萨马勒与梅利德诸王围哈马之扎库尔于哈兹拉赫，城守住。', src='enwiki;' + NZK, start_precision='circa', end_precision='circa')
ev('Sarduri II\'s campaigns on the Euphrates', '萨尔杜里二世之幼发拉底河征伐', 'evt.invasion', -750, -750, [(URA, 'party', ''), (KUM, 'affected', 'phase'), (MEL, 'affected', '')],
   'Sarduri II of Urartu took Wita and Helpi from Kummuh and made Kushtashpi pay tribute, and took 108 towns of Melid.', '乌拉尔图之萨尔杜里二世取库穆赫之维塔与赫尔皮，令库什塔什皮纳贡，又取梅利德一百零八城。', src='enwiki;' + OPZ, start_precision='circa', end_precision='circa')
ev('Battle of Kummuh', '库穆赫之战', 'evt.battle', -743, -743, [(ASY, 'party', ''), (URA, 'party', ''), (AGU, 'party', ''), (MEL, 'party', ''), (KUM, 'party', ''), (GUR, 'party', 'phase')],
   'Tiglath-Pileser III defeated Sarduri II of Urartu and his allies Mati\'ilu of Arpad, Sulumal of Melid, Kushtashpi of Kummuh and Tarhulara of Gurgum.',
   '提格拉-帕拉萨尔三世败乌拉尔图之萨尔杜里二世及其盟友阿尔帕德之马提-伊卢、梅利德之苏卢马尔、库穆赫之库什塔什皮与古尔古姆之塔尔胡拉拉。', certainty='certain', src='enwiki;' + EJR)
ev('Siege of Arpad', '阿尔帕德之围', 'evt.siege', -743, -740, [(ASY, 'party', ''), (AGU, 'affected', 'end')],
   'Tiglath-Pileser III besieged Arpad for three years, took it and made Bit Agusi the province of Arpadda.', '提格拉-帕拉萨尔三世围阿尔帕德三年，取之，以比特-阿古西为阿尔帕达行省。', certainty='certain', src='enwiki;' + EJR)
ev('Tiglath-Pileser III\'s campaign of 738 in Syria', '提格拉-帕拉萨尔三世前738年之叙利亚征伐', 'evt.annexation', -738, -738, [(ASY, 'party', ''), (HAM, 'affected', 'phase'), (TUW, 'affected', 'phase')] + ([] if A1 else [(PAT, 'affected', 'end')]),
   'Tiglath-Pileser III annexed Unqi after Tutammu broke his oath and took the northern districts of Hamath; Eni-ilu of Hamath, Pisiri, Tarhulara and the kings of Tabal paid tribute.',
   '图塔姆背约后，提格拉-帕拉萨尔三世吞并温基，并取哈马北部诸区；哈马之埃尼-伊卢、皮西里、塔尔胡拉拉与塔巴尔诸王纳贡。', certainty='certain', src='enwiki;' + EJR)
ev('Deposition of Wasusarma', '瓦苏萨尔马被废', 'evt.succession', -730, -730, [(ASY, 'party', ''), (TAB, 'affected', 'end' if A1 else 'phase')],
   'Tiglath-Pileser III accused Wasusarma of acting as his equal, deposed him and made Hulli, "son of a nobody", king of Tabal.', '提格拉-帕拉萨尔三世指瓦苏萨尔马自比于己，废之，立“无名者之子”胡利为塔巴尔王。', src='enwiki;' + WTW, start_precision='circa', end_precision='circa')
ev('Revolt of Hamath', '哈马起事', 'evt.revolt', -720, -720, [(HAM, 'affected', 'end'), (ASY, 'party', '')],
   'Yau-bidi of Hamath led Arpad, Simirra, Damascus and Samaria in revolt; Sargon II defeated him at Qarqar, razed Hamath and settled Assyrians there.', '哈马之亚乌-比迪率阿尔帕德、西米拉、大马士革与撒马利亚起事；萨尔贡二世于卡尔卡尔败之，夷平哈马，移亚述人居之。',
   certainty='certain', src='enwiki;' + OSG2)
ev('Sargon II takes Carchemish', '萨尔贡二世取卡尔凯美什', 'evt.annexation', -717, -717, [(ASY, 'party', ''), (CAR, 'affected', 'end')],
   'Accusing Pisiri of dealings with Midas, Sargon II took Carchemish, deported its people and made it a province; its treasure filled his coffers.', '萨尔贡二世指皮西里与弥达斯往来，取卡尔凯美什，迁其民，以为行省；其财宝充实国库。', certainty='certain', src='enwiki;' + ZCA)
ev('Sargon II\'s war with Midas', '萨尔贡二世与弥达斯之战', 'evt.war', -715, -709, [(ASY, 'party', ''), (PHR, 'party', 'phase'), (QUE, 'affected', '')],
   'Sargon II beat Midas twice in Que (715) and his governor Ashur-sharru-usur raided Phrygia (710); in 709 Midas sent tribute and handed over Awariku\'s envoys to Urartu.', '萨尔贡二世两败弥达斯于奎（前715年），其总督亚述-沙鲁-乌苏尔侵入弗里吉亚（前710年）；前709年弥达斯纳贡，并交出阿瓦里库遣往乌拉尔图之使者。',
   certainty='certain', src='enwiki;' + PMH)
ev('Sargon II annexes Melid', '萨尔贡二世吞并梅利德', 'evt.annexation', -712, -712, [(ASY, 'party', ''), (MEL, 'affected', 'end'), (KUM, 'affected', '')],
   'Sargon II besieged Melid; Tarhunazi fled to Til-garimmu and was captured; Kammanu became a province and Melid was given to Muwatalli of Kummuh.', '萨尔贡二世围梅利德；塔尔胡纳齐逃至提尔-加里穆被俘；卡马努成为行省，梅利德归库穆赫之穆瓦塔利。',
   certainty='certain', src='enwiki;' + FRM)
ev('Sargon II annexes Gurgum', '萨尔贡二世吞并古尔古姆', 'evt.annexation', -711, -711, [(ASY, 'party', ''), (GUR, 'affected', 'end')],
   'After Muwatalli III killed his father Tarhulara, Sargon II deported him, ended the kingship of Marqas and made Gurgum a province.', '穆瓦塔利三世弑其父塔尔胡拉拉后，萨尔贡二世迁之，废马尔卡斯之王位，以古尔古姆为行省。', certainty='certain', src='enwiki;' + SG8)
ev('Sargon II annexes Que', '萨尔贡二世吞并奎', 'evt.annexation', -709, -709, [(ASY, 'party', ''), (QUE, 'affected', 'end' if not A6 else '')],
   'Sargon II deposed Awariku after his embassy to Urartu was betrayed by Midas, and made Que a province under Ashur-sharru-usur.', '阿瓦里库遣往乌拉尔图之使团为弥达斯所出卖，萨尔贡二世废之，以奎为行省，归亚述-沙鲁-乌苏尔统辖。', certainty='certain', src='enwiki;' + LCK)
ev('Sargon II annexes Kummuh', '萨尔贡二世吞并库穆赫', 'evt.annexation', -708, -708, [(ASY, 'party', ''), (KUM, 'affected', 'end')],
   'Sargon II accused Muwatalli of siding with Urartu; Muwatalli fled, the royal family was deported to Babylonia and Kummuh became a province of the turtanu of the left.', '萨尔贡二世指穆瓦塔利通乌拉尔图；穆瓦塔利出逃，王族被迁至巴比伦尼亚，库穆赫成为左元帅之行省。',
   certainty='certain', src='enwiki;' + OPZ)
ev('Death of Sargon II in Tabal', '萨尔贡二世死于塔巴尔', 'evt.battle', -705, -705, [(ASY, 'party', '')] + ([(QUE, 'affected', 'start')] if A6 else []) + ([(HIL, 'party', 'start')] if HIL else []),
   'Sargon II was killed fighting Gurdi of Kulummu in Tabal; Assyrian control of central and south-eastern Anatolia lapsed.', '萨尔贡二世于塔巴尔与库卢穆之古尔迪交战而死；亚述对安纳托利亚中部与东南之控制随之瓦解。', certainty='certain', src='enwiki;' + LCK)
if A6:
    ev('Sennacherib\'s campaign in Cilicia', '辛那赫里布征奇里乞亚', 'evt.war', -696, -696, [(ASY, 'party', ''), (QUE, 'affected', 'end')] + ([(HIL, 'affected', '')] if HIL else []),
       'Sennacherib\'s army retook Ingira and Tarsus and stormed Illubru, whose lord Kirua had raised Hilakku and Que in revolt.', '辛那赫里布之军复取因吉拉与塔尔苏斯，攻陷伊卢布鲁，其主基鲁阿曾煽动希拉库与奎起事。', certainty='probable', src='enwiki;' + LCK)
ev('Cimmerian invasion of Phrygia', '辛梅里安人侵入弗里吉亚', 'evt.invasion', -675, -675, [(PHR, 'affected', 'end'), (URA, 'party', '')],
   'The Cimmerians under Dugdamme, allied with Rusa II of Urartu, overran Phrygia; Midas killed himself (Strabo).', '杜格达姆率辛梅里安人联合乌拉尔图之鲁萨二世蹂躏弗里吉亚；弥达斯自尽（斯特拉波）。', certainty='disputed', src='enwiki;' + PMH, start_precision='circa', end_precision='circa')
ev('Gyges seizes the throne of Lydia', '巨吉斯夺吕底亚王位', 'evt.coup', -680, -680, [(LYD, 'party', 'start')],
   'Gyges overthrew Candaules, the last Heraclid king, with the help of the Carian Arselis of Mylasa (Herodotus), founding the Mermnad dynasty.', '巨吉斯得米拉萨之卡里亚人阿尔塞利斯之助推翻赫拉克勒斯王朝末王坎道列斯（希罗多德），开创美尔姆纳德王朝。', certainty='disputed', src='enwiki;' + LGY, start_precision='circa', end_precision='circa')
ev('Cimmerian sack of Sardis', '辛梅里安人劫掠萨第斯', 'evt.invasion', -644, -644, [(LYD, 'affected', '')],
   'The Cimmerians under Dugdamme defeated the Lydians and sacked Sardis; Gyges was killed.', '杜格达姆率辛梅里安人败吕底亚人，劫掠萨第斯；巨吉斯被杀。', src='enwiki;' + LGY, start_precision='circa', end_precision='circa')
ev('Battle of the Eclipse', '日食之战', 'evt.battle', -585, -585, [(LYD, 'party', 'phase'), (MED, 'party', '')],
   'A solar eclipse during a battle on the Halys ended the five-year war between Lydia and Media; Nebuchadnezzar II and Syennesis of Cilicia mediated a peace sealed by marriage.', '哈里斯河畔交战时之日食结束吕底亚与米底五年之战；尼布甲尼撒二世与奇里乞亚之叙恩内西斯调停，以联姻定和。', certainty='certain', src='enwiki;' + LGY)
if A2:
    ev('Mithridates VI annexes Colchis', '米特里达梯六世并吞科尔喀斯', 'evt.annexation', -100, -100, [(PON, 'party', ''), (COL, 'affected', 'end')],
       'Mithridates VI of Pontus brought Colchis into his kingdom; in 83 he put down a rising there and gave it to his son Mithridates.', '本都之米特里达梯六世将科尔喀斯并入其国；前83年平定当地起事，以其子米特里达梯治之。', certainty='probable', src='enwiki;' + KTS, start_precision='circa', end_precision='circa')
if HIL:
    ev('Neriglissar\'s campaign in Cilicia', '涅里格利萨尔征奇里乞亚', 'evt.war', -557, -557, [(HIL, 'affected', '')],
       'Appuashu, king of Pirindu, raided Syria; Neriglissar marched to Hume, took Ura and Kirshu and the island fortress of Pitusu, but Appuashu escaped.', '皮林杜王阿普阿舒侵叙利亚；涅里格利萨尔进军胡梅，取乌拉、基尔舒与岛堡皮图苏，然阿普阿舒逃脱。', certainty='certain', src='enwiki;' + LA6)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Ishtuanda', name_zh='伊什图安达', start=-738, end=-710, outcome='i4', region_id=WA, source='enwiki;' + WTW, related_polity_id=TAB,
            reason_en='Tested (S184 C076; R3 a): a Tabalian kingdom whose only named ruler is Tuhamme, tributary of Tiglath-Pileser III (738–732); about 710 it joined Atuna against Tuwana; no two successive rulers are named in contemporary records (S190)',
            reason_zh='经检验（S184 C076；R3 a）：塔巴尔地区之王国，唯一见名之王为提格拉-帕拉萨尔三世之纳贡者图哈梅（前738—前732年）；约前710年联合阿图纳攻图瓦纳；同时代记载未载相继两王（S190）'),
       dict(name_en='Shinukhtu', name_zh='什努赫图', start=-738, end=-718, outcome='i4', region_id=WA, source='enwiki;' + WTW, related_polity_id=ATU,
            reason_en='Tested (S184 C076; R3 a): a Tabalian kingdom whose only named ruler is Kiyakiya, deposed by Sargon II in 718, when its land went to Kurti of Atuna; no two successive rulers named (S190)',
            reason_zh='经检验（S184 C076；R3 a）：塔巴尔地区之王国，唯一见名之王基亚基亚于前718年为萨尔贡二世所废，其地归阿图纳之库尔提；未载相继两王（S190）'),
       dict(name_en='Hupishna', name_zh='胡皮什纳', start=-837, end=-738, outcome='i4', region_id=WA, source='enwiki;' + WTW, related_polity_id=TAB,
            reason_en='Tested (S184 C076; R3 a): the Tabalian kingdom of classical Cybistra names Puhamme (837) and Urimme (c. 740), a century apart and not successive; R3 test not met (S190)',
            reason_zh='经检验（S184 C076；R3 a）：古典库比斯特拉之塔巴尔王国载普哈梅（前837年）与乌里梅（约前740年），相隔百年而非相继；未满足R3检验（S190）'),
       dict(name_en='Kulummu (Til-garimmu)', name_zh='库卢穆（提尔-加里穆）', start=-712, end=-705, outcome='i4', region_id=WA, source='enwiki;' + LCK, related_polity_id=ASY,
            reason_en='Tested (S184 C076; R3 a): Gurdi of Kulummu, who killed Sargon II in battle (705), is the only ruler named; Til-garimmu had been an Assyrian governor\'s seat after 712 (S190)',
            reason_zh='经检验（S184 C076；R3 a）：于前705年战杀萨尔贡二世之库卢穆之古尔迪为唯一见名之君；提尔-加里穆于前712年后为亚述总督治所（S190）'),
       dict(name_en='Kasku (Kaska)', name_zh='卡斯库（卡斯卡）', start=-738, end=-732, outcome='i4', region_id=WA, source='enwiki;' + WTW, related_polity_id=TAB,
            reason_en='Tested (S184 C076; R3 a): Dadi-ilu of Kasku, tributary of Tiglath-Pileser III (738–732), is the only ruler named (S190)',
            reason_zh='经检验（S184 C076；R3 a）：提格拉-帕拉萨尔三世之纳贡者卡斯库之达迪-伊卢（前738—前732年）为唯一见名之君（S190）'),
       dict(name_en='Kundi and Sissu (Sanduarri)', name_zh='昆迪与西苏（桑杜阿里）', start=-705, end=-677, outcome='i4', region_id=WA, source='enwiki;' + LCK, related_polity_id=QUE,
            reason_en='Tested (R3 a): a sub-kingdom of Que under Sanduarri, ally of Abdi-Milkutti of Sidon, annexed by Esarhaddon (679) and beheaded (677); the only ruler named (he may be Azatiwada) (S190)',
            reason_zh='经检验（R3 a）：桑杜阿里治下之奎之附属王国，与西顿之阿卜迪-米尔库提结盟，以撒哈顿吞并之（前679年）并斩其首（前677年）；为唯一见名之君（或即阿扎提瓦达）（S190）'),
       dict(name_en='Melid and Tabal under Mugallu', name_zh='穆加卢治下之梅利德与塔巴尔', start=-675, end=-640, outcome='i4', region_id=WA, source='enwiki;' + SA4 + ';' + LA14, related_polity_id=MEL,
            reason_en='Tested (R3 a): Mugallu, independent king of Melid against Esarhaddon (675, the queries of SAA 4) and later king of Tabal (663, 651), and his son, whose name survives only in part (…ussi), c. 640; with only one ruler fully named the R3 test is not met, and its link with Iskallu of Tabal (679) is unclear (S190)',
            reason_zh='经检验（R3 a）：穆加卢为抗以撒哈顿之梅利德自主之王（前675年，SAA 4占卜问辞），后为塔巴尔王（前663、前651年），其子名仅存一部分（……乌西），约前640年；仅一王全名可考，未满足R3检验，其与塔巴尔之伊斯卡卢（前679年）之关系亦不明（S190）'),
       dict(name_en='Bit Zamani', name_zh='比特-扎马尼', start=-885, end=-856, outcome='i5_v3', region_id=WA, source='enwiki', related_polity_id=ASY,
            reason_en='Tested (S184 C065): the Aramaean house of Zamani on the upper Tigris (Amedi); Ammi-ba\'li was bound to Ashurnasirpal II by a vassal treaty and murdered by his nobles (879), and the land was annexed under Shalmaneser III; foreign relations held by Assyria (S190)',
            reason_zh='经检验（S184 C065）：底格里斯河上游（阿美迪）之阿拉姆扎马尼家；阿米-巴力以附庸条约受制于亚述纳西尔帕二世，为其贵族所弑（前879年），其地于沙尔马那塞尔三世时被并；对外关系操于亚述（S190）'),
       dict(name_en='Bit Halupe', name_zh='比特-哈卢佩', start=-900, end=-883, outcome='i5_v1', region_id=WA, source='enwiki;' + BRA, related_polity_id=ADI,
            reason_en='Tested (S184 C065): the town of Suru on the lower Khabur had an Assyrian-appointed governor; in 883 rebels killed him and brought in Ahiababa from Bit Adini, and Ashurnasirpal II flayed Ahiababa and set up Azi-ilu (rulers chosen from outside) (S190)',
            reason_zh='经检验（S184 C065）：哈布尔河下游之苏鲁城有亚述所任之总督；前883年叛者杀之，自比特-阿迪尼迎阿希阿巴巴，亚述纳西尔帕二世剥其皮，立阿齐-伊卢（统治者皆出自外部）（S190）'),
       dict(name_en='Laqe', name_zh='拉凯', start=-900, end=-878, outcome='i4', region_id=WA, source='enwiki', related_polity_id=ASY,
            reason_en='Tested (S184 C065): the Aramaean tribes of the middle Euphrates between the Khabur and Suhu, led by several sheikhs who paid tribute to Tukulti-Ninurta II and Ashurnasirpal II; no succession of rulers is recorded (S190)',
            reason_zh='经检验（S184 C065）：哈布尔河与苏胡之间幼发拉底河中游之阿拉姆部落，由数位酋长率领，向图库尔提-尼努尔塔二世与亚述纳西尔帕二世纳贡；无统治者相继之记载（S190）'),
       dict(name_en='Suhu (the governors of Suhu and Mari)', name_zh='苏胡（苏胡与马里之总督）', start=-900, end=-740, outcome='defer', region_id=WA, source='enwiki', related_polity_id=ASY,
            reason_en='Tested (S184 C065), deferred: the 8th-century governors of Suhu and Mari (Shamash-resha-usur and his son Ninurta-kudurri-usur) left their own inscriptions but call themselves governors and acknowledged the king of Babylon; their standing needs Cavigneaux and Ismail\'s edition, not read here (S190)',
            reason_zh='经检验（S184 C065），暂缓：8世纪苏胡与马里之总督（沙马什-雷沙-乌苏尔及其子尼努尔塔-库杜里-乌苏尔）留有自身铭文，然自称总督并承认巴比伦王；其地位需读卡维尼奥与伊斯梅尔之校本，此处未读（S190）'),
       dict(name_en='Qulha', name_zh='库尔哈', start=-750, end=-741, outcome='i4', region_id=WA, source='enwiki;' + KRG, related_polity_id=URA,
            reason_en='The land of Qulha raided by Sarduri II of Urartu (c. 750–741), long identified with Colchis; its location is disputed (Köroğlu finds no Urartian trace in the lower Çoruh) and no ruler is named (S190)',
            reason_zh='乌拉尔图之萨尔杜里二世所侵之库尔哈之地（约前750—前741年），向来比定为科尔喀斯；其位置有争议（克罗格卢于乔鲁赫河下游未见乌拉尔图遗迹），且无王名（S190）')]
if A1:
    REC += [dict(name_en='Unqi under Sasi and Tutammu', name_zh='萨西与图塔姆治下之温基', start=-831, end=-738, outcome='i5_v1', region_id=WA, source='enwiki;' + CDS, related_polity_id=PAT,
                 reason_en='After the murder of Lubarna II and the death of the usurper Surri, Shalmaneser III\'s army set Sasi on the throne of Pattin (831), a man not shown to be of the royal house (V1: a ruler installed by the overlord, R3 a); Tutammu broke his oath and Tiglath-Pileser III annexed Unqi (738) (S190 D1 a)',
                 reason_zh='卢巴尔纳二世遇弑、篡位者苏里身死后，沙尔马那塞尔三世之军立萨西为帕廷王（前831年），不见其为王族（V1：宗主所立之王，R3 a）；图塔姆背约，提格拉-帕拉萨尔三世吞并温基（前738年）（S190 D1 a）'),
            dict(name_en='Tabal under Hulli and Ambaris (Bit-Burutash)', name_zh='胡利与安巴里斯治下之塔巴尔（比特-布鲁塔什）', start=-730, end=-713, outcome='i5_v1', region_id=WA, source='enwiki;' + WTW, related_polity_id=TAB,
                 reason_en='Tiglath-Pileser III deposed Wasusarma and made Hulli, "son of a nobody", king of Tabal (c. 730; V1: an outsider installed by the overlord); Shalmaneser V deported him, Sargon II restored him and enlarged the kingdom as Bit-Burutash for his son Ambaris, whom he deported in 713 (S190 D1 a)',
                 reason_zh='提格拉-帕拉萨尔三世废瓦苏萨尔马，立“无名者之子”胡利为塔巴尔王（约前730年；V1：宗主所立之外人）；沙尔马那塞尔五世迁之，萨尔贡二世复立之，并为其子安巴里斯扩其国为比特-布鲁塔什，前713年迁安巴里斯（S190 D1 a）')]
if A4:
    REC.append(dict(name_en='Bit Bahiani', name_zh='比特-巴希阿尼', start=-900, end=-870, outcome='i4', region_id=WA, source='enwiki;' + OGZ, related_polity_id=ASY,
                    reason_en='Tested (S184 C064; R3 a): the Aramaean house of Bahianu at Guzana (Tell Halaf); Kapara\'s inscriptions name only his father Hadianu, Abi-salamu is named in 894 and their order is unknown, so two successive rulers are not shown; Guzana became a province under Ashurnasirpal II, and its later "kings" (Hadad-yith\'i) were Assyrian governors (S190 D4 a)',
                    reason_zh='经检验（S184 C064；R3 a）：古扎纳（哈拉夫丘）之巴希阿努家阿拉姆国；卡帕拉之铭文仅载其父哈迪阿努，阿比-萨拉穆见于前894年，二者次序不明，故未证相继两王；古扎纳于亚述纳西尔帕二世时成为行省，其后之“王”（哈达德-伊斯伊）为亚述总督（S190 D4 a）'))
if A5:
    REC.append(dict(name_en='Hilakku', name_zh='希拉库', start=-858, end=-545, outcome='i4', region_id=WA, source='enwiki;' + LA6, related_polity_id=QUE,
                    reason_en='Tested (S184 C077; R3 a): Rough Cilicia (Babylonian Pirindu) names Pihirim (c. 858), Sandasarme (c. 662) and Appuashu (557), not successive rulers (Syennesis, mediator in 585, is known from Herodotus); the R3 test is not met for the pre-Persian kingdom; the Syennesis kings under Persia are left for B8 (S190 D5 a)',
                    reason_zh='经检验（S184 C077；R3 a）：崎岖奇里乞亚（巴比伦称皮林杜）载皮希里姆（约前858年）、桑达萨尔梅（约前662年）与阿普阿舒（前557年），非相继之王（前585年之调停者叙恩内西斯见于希罗多德）；波斯以前之王国未满足R3检验；波斯治下之叙恩内西斯诸王留待B8（S190 D5 a）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — every polity's land passes to Assyria, Persia or Pontus, all in the data

# ------------------------------------------------------------------ 9. relations
REL = [(HIT, CAR, 'succeeded_by', -1180, '', 'The Hittite viceregal line at Carchemish ruled on as Great Kings after Hattusa fell (S187 §3).', '哈图沙陷落后，卡尔凯美什之赫梯副王系继续以大王统治（S187 §3）。', 'probable'),
       (MEL, CAR, 'split_from', -1150, '', 'Kuzi-Teshub\'s son received Malizi after his death.', '库济-特舒卜死后其子得马利齐。', 'probable'),
       (CAR, ASY, 'merged_into', -717, '', 'Sargon II took Carchemish.', '萨尔贡二世取卡尔凯美什。', 'certain'),
       (MEL, ASY, 'merged_into', -712, '', 'Sargon II made Kammanu a province.', '萨尔贡二世以卡马努为行省。', 'certain'),
       (GUR, ASY, 'merged_into', -711, '', 'Sargon II made Gurgum a province.', '萨尔贡二世以古尔古姆为行省。', 'certain'),
       (KUM, ASY, 'merged_into', -708, '', 'Sargon II made Kummuh a province.', '萨尔贡二世以库穆赫为行省。', 'certain'),
       (HAM, ASY, 'merged_into', -720, '', 'Sargon II razed Hamath and made it a province.', '萨尔贡二世夷平哈马，以为行省。', 'certain'),
       (AGU, ASY, 'merged_into', -740, '', 'Tiglath-Pileser III made Arpad a province.', '提格拉-帕拉萨尔三世以阿尔帕德为行省。', 'certain'),
       (SAM, ASY, 'merged_into', -711, '', 'Sam\'al became an Assyrian province.', '萨马勒成为亚述行省。', 'disputed'),
       (ADI, ASY, 'merged_into', -856, '', 'Shalmaneser III took Til Barsip.', '沙尔马那塞尔三世取提尔-巴尔西普。', 'certain'),
       (QUE, ASY, 'merged_into', -696 if A6 else -709, '', 'Que became an Assyrian province.', '奎成为亚述行省。', 'disputed' if A6 else 'certain'),
       (LYD, ACH, 'merged_into', -546, '', 'Cyrus II took Sardis.', '居鲁士二世取萨第斯。', 'certain')]
if not A1:
    REL += [(PAT, ASY, 'merged_into', -738, '', 'Tiglath-Pileser III annexed Unqi.', '提格拉-帕拉萨尔三世吞并温基。', 'certain'),
            (TAB, ASY, 'merged_into', -713, '', 'Sargon II deported Ambaris and placed Bit-Burutash under a governor.', '萨尔贡二世迁安巴里斯，以比特-布鲁塔什归总督统辖。', 'probable')]
if A2:
    REL.append((COL, PON, 'merged_into', -100, '', 'Mithridates VI annexed Colchis.', '米特里达梯六世并吞科尔喀斯。', 'probable'))
if BAH:
    REL.append((BAH, ASY, 'merged_into', -870, '', 'Ashurnasirpal II made Guzana a province.', '亚述纳西尔帕二世以古扎纳为行省。', 'probable'))
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
for pid, nm in ((CAR, 'Carchemish'), (MEL, 'Melid'), (GUR, 'Gurgum'), (KUM, 'Kummuh'), (PAT, 'Pattin'), (HAM, 'Hamath'), (AGU, 'Bit Agusi'), (SAM, "Sam'al"), (ADI, 'Bit Adini'), (QUE, 'Que'), (TUW, 'Tuwana'), (ATU, 'Atuna')) + (((BAH, 'Bit Bahiani'),) if BAH else ()):
    CW(pid, 'Neo-Hittite states', 'part', 'Q770281', f'{nm} is one of the kingdoms of the composite "Neo-Hittite states" (snapshots 1150–801 BCE, 24.4–25.0 thousand km²)',
       f'{nm}为合成实体“Neo-Hittite states”（快照前1150—前801年，2.44万至2.50万平方公里）诸国之一')
CW(TAB, 'Tabal Kingdom', 'same', 'Q727710', f'Snapshots 900–701 BCE (38.6 thousand km²); the data has 837–{-TB_E} (date_check: Cliopatria starts 63 years earlier and ends {abs(TB_E) - 701} years later)',
   f'快照前900—前701年（3.86万平方公里）；本数据为前837—前{-TB_E}年（date_check：Cliopatria起始早63年，终止晚{abs(TB_E) - 701}年）')
CW(PHR, 'Phrygia', 'same', 'Q32579', ('Snapshots 900–676 BCE (29.5–188.1 thousand km²); the data has c. 740–675 (date_check: Cliopatria starts 160 years earlier, with the Early Phrygian kingdom)' if A3 else
                                      'Snapshots 900–676 BCE (29.5–188.1 thousand km²); the data has c. 900–675'),
   ('快照前900—前676年（2.95万至18.81万平方公里）；本数据为约前740—前675年（date_check：Cliopatria起始早160年，含早期弗里吉亚王国）' if A3 else '快照前900—前676年（2.95万至18.81万平方公里）；本数据为约前900—前675年'))
CW(LYD, 'Lydia', 'same', 'Q620765', 'Snapshots 700–541 BCE (24.0–256.0 thousand km²); the data has c. 680–546 (date_check: Cliopatria starts 20 years earlier and ends 5 years later)',
   '快照前700—前541年（2.40万至25.60万平方公里）；本数据为约前680—前546年（date_check：Cliopatria起始早20年，终止晚5年）')
if A2:
    CW(COL, 'Colchis', 'same', 'Q183150', 'Snapshots 301–231 BCE (44.1–44.3 thousand km²); the data has c. 550–100 (date_check: Cliopatria covers only the 3rd century)',
       '快照前301—前231年（4.41万至4.43万平方公里）；本数据为约前550—前100年（date_check：Cliopatria仅涵盖前3世纪）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (A C A A A B), #6 Western Qin (typical
#     small state); the S188 Assyrian phases for the great powers; small kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
CT = g('C', 'Iron working, chariots and walled towns standard for the region.', '铁器、战车与城墙为本地区通行技术。')
SC = g('C', 'Farming villages and towns; literacy confined to scribes.', '农村与城镇；识字限于书吏。')
CU = g('C', 'Temples and short inscriptions in the common tradition.', '神庙与短铭，属共同传统。')
LC = g('B', 'Luwian royal inscriptions and orthostat reliefs.', '卢维语王室铭文与石板浮雕。')
GC = g('C', 'Hereditary kingship with officials.', '世袭王权，设官员。')
EC = g('C', 'Farming and herding with local trade.', '农牧与地方贸易。')
TRI = g('C', 'A tributary of Assyria.', '亚述之纳贡者。')
RT = {}
RT[CAR] = [
    CC(g('C', 'Euphrates ford trade.', '幼发拉底河渡口贸易。'), g('B', 'Great Kings over Melid and the Euphrates bend.', '大王统辖梅利德与幼发拉底河曲。'), g('B', 'Heir of Hittite kingship and its titles.', '承赫梯王权及其称号。'), CT,
       g('B', 'Great Kingship over dependent lords.', '统辖附属领主之大王权。'), SC),
    CC(g('B', 'A trading centre on the Euphrates crossing.', '幼发拉底河渡口之商业中心。'), g('C', 'Tribute to Assyria.', '向亚述纳贡。'), g('B', 'Katuwa\'s Long Wall reliefs and inscriptions.', '卡图瓦之长墙浮雕与铭文。'), CT, GC, SC),
    CC(g('B', 'Wealth that filled Sargon\'s coffers.', '财富充实萨尔贡国库。'), g('C', 'No major wars; fell in 717.', '无大战；前717年亡。'), g('B', 'Yariri\'s scholarship and Kamani\'s Kubaba stele.', '亚里里之学识与卡马尼之库巴巴碑。'), CT,
       g('C', 'A regency and a vizier\'s house.', '摄政与宰相家族。'), SC)]
RT[MEL] = [
    CC(EC, g('C', 'Tribute to Tiglath-Pileser I.', '向提格拉-帕拉萨尔一世纳贡。'), g('B', 'The Lion Gate reliefs.', '狮门浮雕。'), CT, GC, SC),
    CC(EC, le('C', 'no wars recorded.', '无战争记载。'), CU, CT, le('C', 'dynasties known from inscriptions only.', '王朝仅见于铭文。'), SC),
    CC(EC, g('C', 'Lost 108 towns to Sarduri II.', '一百零八城失于萨尔杜里二世。'), CU, CT, g('C', 'Vassal kings under Urartu and Assyria.', '乌拉尔图与亚述治下之附庸王。'), SC)]
RT[GUR] = [
    CC(g('C', 'Larama I\'s replanting of crops and vineyards.', '拉拉马一世复植农田与葡萄园。'), le('C', 'no wars recorded.', '无战争记载。'), LC, CT, GC, SC),
    CC(EC, g('C', 'Raids on Hirika; war with Kummuh.', '侵希里卡；与库穆赫交战。'), LC, CT, GC, SC),
    CC(EC, g('D', 'A hundred towns destroyed (743).', '百城被毁（前743年）。'), CU, CT, g('C', 'A king murdered by his son.', '王为子所弑。'), SC)]
RT[KUM] = [
    CC(EC, TRI, CU, CT, GC, SC),
    CC(EC, g('C', 'Secured its frontier with Assyrian help.', '借亚述之助保其边界。'), LC, CT, GC, SC),
    CC(EC, g('C', 'Tributary to Urartu, then Assyria.', '先后向乌拉尔图与亚述纳贡。'), CU, CT, GC, SC)]
RT[PAT] = [
    CC(EC, g('B', 'Taita\'s realm from the Amuq to Shaizar.', '泰塔之疆域自阿穆克至沙伊扎尔。'), g('B', 'The Aleppo temple inscriptions.', '阿勒颇神庙铭文。'), CT, g('B', 'A large successor kingdom of Hatti.', '赫梯之大型继承王国。'), SC),
    CC(EC, g('C', 'War with Hiyawa.', '与希亚瓦交战。'), LC, CT, GC, SC),
    CC(g('B', 'Rich tribute of silver, tin and ivory.', '银、锡与象牙之厚贡。'), g('C', 'Led a coalition; defeated in 858.', '率联军；前858年战败。'), g('B', 'The temples and statues of Tell Tayinat.', '塔伊纳特丘之神庙与雕像。'), CT, GC, SC)] + ([] if A1 else [
    CC(EC, TRI, CU, CT, g('D', 'Kings set up by Assyria.', '诸王为亚述所立。'), SC)])
RT[HAM] = [
    CC(g('B', 'Orontes farming and trade with Israel.', '奥龙特斯河农业与对以色列之贸易。'), g('B', 'Co-led the coalition at Qarqar.', '共领卡尔卡尔联军。'), LC, CT, GC, SC),
    CC(g('B', 'A larger kingdom with Lu\'ash.', '兼并卢阿什之较大王国。'), g('B', 'Withstood seventeen kings at Hazrach.', '于哈兹拉赫抵御十七王。'), g('B', 'The Zakkur stele.', '扎库尔碑。'), CT, g('C', 'A usurping dynasty.', '篡立之王朝。'), SC),
    CC(EC, g('D', 'Revolt crushed; city razed.', '起事被平；城被夷平。'), CU, CT, GC, SC)]
RT[AGU] = [
    CC(EC, TRI, CU, CT, GC, SC),
    CC(EC, g('B', 'Led eight kings against Assyria.', '率八王抗亚述。'), CU, CT, GC, SC),
    CC(g('B', 'Arpad with Aleppo.', '阿尔帕德兼有阿勒颇。'), g('B', 'Held out three years against Tiglath-Pileser III.', '抵御提格拉-帕拉萨尔三世三年。'), g('B', 'The Sefire treaty stelae.', '塞菲尔条约石碑。'), CT,
       g('B', 'Head of a northern Syrian league.', '叙利亚北部联盟之首。'), SC)]
RT[SAM] = [
    CC(EC, g('C', 'Pressed by Que; hired Assyria.', '受奎所逼；雇亚述为援。'), g('B', 'Kilamuwa\'s Phoenician stele.', '基拉穆瓦之腓尼基语碑。'), CT, GC, SC),
    CC(EC, g('C', 'Joined the coalition against Zakkur.', '加入反扎库尔之联盟。'), g('B', 'Panamuwa I\'s Hadad statue in Samalian.', '帕纳穆瓦一世之萨马勒语哈达德像。'), CT, GC, SC),
    CC(g('B', 'Imperial trade under Assyrian protection.', '亚述保护下之帝国贸易。'), TRI, g('B', 'Bar-Rakib\'s palace and inscriptions.', '巴尔-拉基布之宫殿与铭文。'), CT, g('C', 'A usurpation, then restoration.', '篡位，后复辟。'), SC)]
RT[ADI] = [CC(EC, g('B', 'Resisted two Assyrian kings for years.', '多年抵御两代亚述王。'), LC, CT, le('C', 'two dynasties, order unclear.', '两王朝，次序不明。'), SC)]
RT[QUE] = [
    CC(g('C', 'The Cilician plain.', '奇里乞亚平原。'), g('B', 'Withstood Shalmaneser III\'s campaigns.', '抵御沙尔马那塞尔三世之征伐。'), CU, CT, GC, SC),
    CC(EC, g('C', 'Lost territory in the coalitions.', '于诸联盟战争中失地。'), CU, CT, le('C', 'kings unnamed for a century.', '诸王百年不详。'), SC),
    CC(g('B', 'Sea trade with Phoenicians and Greeks.', '与腓尼基人及希腊人之海上贸易。'), g('C', 'Fifteen fortresses; a loyal vassal.', '十五座要塞；忠顺附庸。'), g('B', 'The Çineköy bilingual.', '哲内克伊双语铭文。'), CT, GC, SC)] + ([
    CC(EC, g('C', 'Expelled invaders; retaken by Assyria.', '驱逐入侵者；复为亚述所取。'), g('B', 'The Karatepe bilingual.', '卡拉泰佩双语铭文。'), CT, g('C', 'A regent for a child king.', '为幼主摄政。'), SC)] if A6 else [])
RT[TAB] = [
    CC(EC, g('C', 'Submitted to Shalmaneser III.', '向沙尔马那塞尔三世投降。'), CU, CT, GC, SC),
    CC(EC, g('B', 'Beat a coalition of eight kings.', '败八王联军。'), LC, CT, g('B', 'Great Kings over the Tabal region.', '统辖塔巴尔地区之大王。'), SC)] + ([] if A1 else [
    CC(EC, TRI, CU, CT, g('D', 'Kings set up and deported by Assyria.', '诸王为亚述所立又被迁。'), SC)])
RT[TUW] = [
    CC(EC, le('C', 'no wars recorded.', '无战争记载。'), CU, CT, GC, SC),
    CC(g('C', 'Vineyards of the İvriz valley.', '伊夫里兹河谷之葡萄园。'), TRI, g('B', 'The İvriz rock relief.', '伊夫里兹摩崖浮雕。'), CT, g('C', 'Under an Assyrian governor after 713.', '前713年后受亚述总督统辖。'), SC)]
RT[ATU] = [CC(EC, g('C', 'Took Bit-Burutash towns c. 710.', '约前710年夺比特-布鲁塔什诸城。'), CU, CT, le('C', 'two kings known.', '仅知二王。'), SC)]
if BAH:
    RT[BAH] = [CC(EC, TRI, g('B', 'Kapara\'s hilani palace and reliefs.', '卡帕拉之希拉尼宫与浮雕。'), CT, le('C', 'two kings of unknown order.', '二王次序不明。'), SC)]
if HIL:
    RT[HIL] = [CC(EC, g('C', 'Raided Syria; lost Ura to Neriglissar.', '侵叙利亚；乌拉失于涅里格利萨尔。'), CU, CT, le('C', 'few kings named.', '见名之王甚少。'), SC)]
PH_C = g('B', 'Phrygian alphabet, Gordion\'s monuments and the Mother-goddess cult.', '弗里吉亚字母、戈尔迪翁之纪念建筑与母神崇拜。')
PH_T = g('B', 'Timber tomb chambers and fine bronze and woodwork.', '木构墓室与精美之青铜与木器。')
RT[PHR] = ([] if A3 else [CC(le('C', 'the citadel at Gordion.', '戈尔迪翁之城堡。'), le('C', 'no wars recorded.', '无战争记载。'), g('B', 'Monumental citadel and Tumulus W.', '宏伟城堡与W号墓。'), CT,
                              le('C', 'no ruler named.', '无王见名。'), SC)]) + [
    CC(g('B', 'Gordion\'s wealth; the golden Midas of legend.', '戈尔迪翁之财富；传说中点金之弥达斯。'), g('B', 'Contested Tabal and Que with Sargon II.', '与萨尔贡二世争夺塔巴尔与奎。'), PH_C, PH_T,
       g('B', 'A kingdom joined with the Mushki.', '与穆什基联合之王国。'), SC),
    CC(g('B', 'Trade with the Greeks of Cyme and Delphi.', '与库迈及德尔斐希腊人之贸易。'), g('C', 'Submitted to Assyria; overrun by Cimmerians.', '臣服亚述；为辛梅里安人所蹂躏。'), PH_C, PH_T, GC, SC)]
RT[LYD] = [
    CC(g('B', 'Electrum of the Pactolus and Sardis\'s trade.', '帕克托罗斯河之琥珀金与萨第斯之贸易。'), g('B', 'Repelled the Cimmerians; attacked Ionian cities.', '击退辛梅里安人；攻伊奥尼亚诸城。'), g('B', 'Ties with Delphi and Assyria.', '与德尔斐及亚述之联系。'),
       g('B', 'Gold refining and fortified Sardis.', '金之精炼与设防之萨第斯。'), GC, SC),
    CC(g('A', 'The world\'s first coinage, struck under Alyattes.', '世界最早之钱币，铸于阿律阿铁斯时。'), g('A', 'Expelled the Cimmerians and conquered Anatolia to the Halys.', '逐辛梅里安人，征服安纳托利亚至哈里斯河。'),
       g('B', 'The tumulus of Alyattes at Bin Tepe.', '宾泰佩之阿律阿铁斯墓冢。'), g('B', 'Coin minting and electrum refining.', '铸币与琥珀金精炼。'), g('B', 'Rule over many peoples west of the Halys.', '统治哈里斯河以西诸族。'), SC),
    CC(g('A', 'The Croeseids, the first bimetallic coinage.', '克罗伊斯币，最早之双金属币制。'), g('B', 'Subdued Ionia; lost to Cyrus II.', '征服伊奥尼亚；败于居鲁士二世。'), g('B', 'Patron of Delphi and the Artemision.', '德尔斐与阿耳忒弥斯神庙之赞助者。'),
       g('B', 'Pure gold and silver coinage.', '纯金银钱币。'), g('B', 'Rule over Ionia, Caria and Phrygia.', '统治伊奥尼亚、卡里亚与弗里吉亚。'), SC)]
if A2:
    RT[COL] = [CC(le('C', 'gold, timber and linen traded with Greek colonies.', '与希腊殖民城交易金、木材与亚麻。'), le('C', 'beaten by the Ten Thousand (400).', '为万人军所败（前400年）。'),
                  le('C', 'Vani\'s goldwork and sanctuaries; no texts of its own.', '瓦尼之金器与圣所；无自身文本。'), le('C', 'metallurgy and goldsmithing.', '冶金与金饰工艺。'),
                  le('C', 'kings over sceptuchies; unity disputed.', '统辖斯凯普图赫之王；统一有争议。'), SC)]
RSRC = {CAR: 'enwiki;' + ZCA, MEL: 'enwiki;' + PLK, GUR: 'enwiki;' + PLG, KUM: 'enwiki;' + OPZ, PAT: 'enwiki;' + CDS, HAM: 'enwiki;' + NZK, AGU: 'enwiki;' + EJR,
        SAM: 'enwiki;' + USK, ADI: 'enwiki;' + BRA, QUE: 'enwiki;' + LCK, TAB: 'enwiki;' + WTW, TUW: 'enwiki;' + ANA, ATU: 'enwiki;' + WTW,
        PHR: 'enwiki;' + PMH, LYD: 'enwiki;' + LGY, COL: 'enwiki;' + KTS}
if BAH:
    RSRC[BAH] = 'enwiki;' + OGZ
if HIL:
    RSRC[HIL] = 'enwiki;' + LA6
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
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
