"""S313 — S3-G13-G1b: the adds batch of the western cluster (S305 §3a; W3, W12) and the G13 close.
Added: the Rip of Maba Diakhou Bâ (X1301), Khasso (X1303; D1 a), Niumi (X1304), Fuladu (X1308; D4 a), the Emirate of Adrar (X1310),
the Emirate of Tagant (X1311), the Lebou republic (X1313), Gwiriko (X1315), Kabadougou (X1316), Tijani Tall's Massina (X1317), the Zabarma
emirate (X1318), and at the close Agwe (X1341) and Ado-Odo and Ota (X1357; D3 a). Recorded: Gajaaga `i4` (X1302), the Kpaa Mende `i1`
(X1319; D2 a), the Bambara faamas after the Umarian conquests `i3` (X1320), the Khasso successor states after 1796 `i4` (new).
W10 (the G13 close): the Volta lands of 1896–1919 and 1932–1947 get administrations. Standards v1.60.
Every ruler row checked against the English Wikipedia ("Kingdom of Niumi" § List of known rulers, "Gwiriko" § List of rulers, "Kabadougou
Kingdom" (infobox and text), "Khasso", "Fuladu", "Alfa Molo", "Mussa Moloh", "Maba Diakhou Bâ", "Tidiani Tall", "Zabarma Emirate",
"Kingdom of Agwe", read as rendered tables or text) or the French Wikipedia ("Dial Diop", "Lébous", "Gwiriko", "Vakaba Touré", "Émirat de
l'Adrar") and an independent list: WorldStatesmen (Senegal_native: Xaaso; Mauritania_native: Adrar, Taganit; Burkina_Faso_native: Gwiriko,
Gurunsi; Mali_native: the Tijaniyya state in Masina; Cote_dIvorie_native: Kabasarana; Benin_native: Agwe; Nigeria_native: Ado-Odo, Ota),
read 2026-11-29. Where only one list exists (Niumi, the Rip, the Lebou serignes, Fuladu) the rows stay at most `probable`.
PROPOSED 2026-11-29 (S313). Report notes/sessions/2026-11-29-S313-G13-G1b.md. Template: changes/S312_G13_G1a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Khasso after 1796: 'a' one polity c. 1681–1855: after Demba Séga's death the kingdom split, and the Diallo fankamalas of Dembaya at Médine
     (WorldStatesmen's continuous Xaaso list) held the paramountcy of the "Khasso Confederation" until the French protectorate (1855) |
     'b' Khasso ends in 1796 and Dembaya is recorded with the other successor states (−1 phase, −8 rows).
  D2 The Kpaa Mende (X1319): 'a' `i1`: Gbanya Lango was imprisoned and flogged by the governor (1875), and Yoko's succession was referred to
     the governor, who acknowledged her and recognised her as queen of Senehun (1884) and supreme chief (1894): a client of the colony |
     'b' added, c. 1850–1896 (+1 polity, +2 phases, +3 rows).
  D3 Ado-Odo and Ota (X1357): 'a' both added: Ado c. 1680–1863 (never under Oyo, Asiwaju; British protectorate of 17 June 1863, acted on
     by Glover the same year), Ota c. 1621–1842 (taken by the Egba in 1842) | 'b' Ado runs to the treaty of 1891 (+28 years) and Ota is
     recorded `i4` (its dates before 1794 are doubtful) (−1 polity, −3 phases, −6 rows).
  D4 Fuladu's end (R3 a): 'a' 1903: no act of the protecting power on the treaty of November 1883 is dated in the sources read before the
     French move against Musa Molo (May 1903) | 'b' 1883 (the treaty, followed by French support in the succession war) (−20 years;
     Musa's own reign drops out).
Run from the repo root:  python changes/S313_G13_G1b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S313')
DATE = '2026-11-29'
W = 'enwiki'
SAL, CAY, KAA, KON, TUK, SAM, EGB, GLI, FRA3, VICHY, FRA4 = 'P00754', 'P00795', 'P00790', 'P00865', 'P01009', 'P01039', 'P02282', 'P02279', 'P01033', 'P02099', 'P01115'
TAG = ('S3-G13-G1b (S313): ', 'S3-G13-G1b（S313）：')
F, T = 'false', 'true'
CT, PB, DI = 'certain', 'probable', 'disputed'
CI, UN, EX, CE, DE = 'circa', 'unknown', 'exact', 'century', 'decade'
WSN, WMR, WBF, WML, WCI, WBJ, WNG = ('worldstatesmen_senegal_native', 'worldstatesmen_mauritania_native', 'worldstatesmen_burkina_native',
                                    'worldstatesmen_mali_native', 'worldstatesmen_cote_divoire_native', 'worldstatesmen_benin_native',
                                    'worldstatesmen_nigeria_native_b4')

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304, S310)
S = dict(
    NSN=('enwiki_senegambia_g13g1b', 'English Wikipedia, "Maba Diakhou Bâ", "Badibu", "Nioro du Rip", "Gajaaga", "Khasso", "Médine, Mali", "Kouniakary", '
         '"Kingdom of Niumi", "Fuladu", "Alfa Molo", "Mussa Moloh", "Colonial Mauritania", "Tagant Plateau", "Lebu people", "Dakar" (read through the API '
         'in the built-in browser, Niumi\'s rulers as a rendered table, S313)', 'https://en.wikipedia.org/wiki/Kingdom_of_Niumi',
         'Rip: Maba controlled all of Rip by 1861, founded Nioro, was recognised by the French as almamy of Baddibu and Saloum (October 1864), defeated them '
         'at Pathé Badiane (30 November 1865), killed at Fandane-Thiouthioune (18 July 1867). Gajaaga: Bacili tunkas, the Gooy and Kamera rivalry (1833–1841), '
         'separate French treaties (1844), half of Gooy annexed and the rest protected (1858); no tunka list. Khasso: independence at Toumbifara (1681), Séga '
         'Doua 1681–1725, Jajé Gansiri 1725–1737, Gimba Kinti 1737–1758, Demba Séga 1758–1796; then five states, Dembaya the strongest under Hawa Demba '
         'Diallo (1810–1833); Umar\'s conquest (1854), French protection over the "Khasso Confederation" and the fort at Médine (September 1855). Niumi: '
         'rulers from Jenung Wuleng (to 1686) to Maranta (1883–1910); the Ceded Mile (1826), the Barra War (1831–1832), Maba\'s captains (1862–1866), '
         'British protection granted January 1897. Fuladu: Kansala (1867), Ndorna capital (1874), Alfa Molo d. 1881 (1883 in "Alfa Molo"), Bakari Demba, '
         'Musa Molo in power in his own right from 1893, the French treaty three years after 1880, the resident at Hamdallaye, May 1903. Mauritania: '
         'Coppolani killed at Tidjikja (1905), Gouraud took Atar (1908) and received the submission of the Adrar (1909). Lebu: Dial Diop led the '
         'marabouts to declare independence (1790), Cayor recognised it (1812); the French post at Ndakaaru and annexation (1857).'),
    NUN=('enwiki_upper_niger_g13g1b', 'English Wikipedia, "Gwiriko", "Kabadougou Kingdom", "Tidiani Tall", "Tukulor Empire", "Ségou Empire", "Kaarta", '
         '"Zabarma Emirate", "Madam Yoko", "Kingdom of Agwe", "Ado-Odo", "Ota, Ogun State", "Egba Ake" (read through the API in the built-in browser, S313)',
         'https://en.wikipedia.org/wiki/Gwiriko',
         'Gwiriko: Famagan founded it c. 1714 as Seku\'s representative and refused allegiance to Seku\'s sons (c. 1740); rulers 1714–1915 (table); '
         'Pintieba installed by the French in place of Tieba (1897). Kabadougou: founded 1848 by Vakaba Touré; Ibrahima (1858–1859), VaMuktar (to 1875), '
         'Magbe Madou, Samori\'s alliance (July 1881) "a periphery state but retained its independence", Moriba (1893), the French post at Odienné '
         '(29 December 1897), Moriba deposed 1899; independent state 1848–1898 (infobox). Tidiani: retook Massina (1864), capital Bandiagara, Ahmadu '
         '"not able to re-establish control", died 1887, Muniru, Ahmadu after the fall of Ségou (1890). Tukulor: "Tonjon warlords commanding remnants of '
         'the Bamana armies resisted in pockets". Zabarma: Alfa Hanno, Gazari, Babatu; Nasa and Wa (1890). Madam Yoko: Gbanya arrested and released on '
         'her appeal; succeeded him (1878). Agwe: rulers from 1812 (after WorldStatesmen). Ado-Odo: "not at any time under Oyo imperial control" '
         '(Asiwaju). Egba: fighting with Ota (1842) and Ado (1844).'),
    NFR=('frwiki_g13g1b', 'French Wikipedia, "Rip (État)", "Maba Diakhou Bâ", "Lébous", "Dial Diop", "Émirat de l\'Adrar", "Royaume du Khasso", "Fouladou", '
         '"Moussa Molo", "Gwiriko", "Royaume de Kabadougou", "Vakaba Touré", "Tidiani Tall" (built-in browser, S313)', 'https://fr.wikipedia.org/wiki/Dial_Diop',
         'Rip: Badibou a vassal province of Saloum under the Marone; Maba killed King Diéréba Marone and proclaimed himself almamy of the Rip (1861); after '
         'his death his brother Mamour Ndari led the Rip\'s armies. Lebou: the republic governed by the Serigne Ndakaru from 1790, Dial Diop the first '
         'grand serigne (1795–1815), Matar Diop "Eliman" an imam of the early 19th century; Cayor recognised Dakar\'s independence (1812). Vakaba Touré '
         'took Nafana and Odienné, died 1858. Tidiani died 1887 (Binger heard of it in April 1888).'),
    NIW=('west_independent_g13g1b', 'Independent: The Standard (Banjul), "Sait Matty Bah, warrior saint"; Le Soleil and Dakaractu (the grand serignes of Dakar: '
         'Dial Diop 1795, Elimane Diol 1831–1855); au-senegal.com (Elimane Diol the fifth Serigne Ndakarou); SenePlus after M. M. Sow (the Fuladu protectorate '
         'treaty of November 1883); CODESRIA thesis contents ("Le traité de protectorat de 1883"); P. Bonte, Encyclopédie berbère "Adrar" and "L\'émir de la '
         'paix: Ahmed uld M\'Hammed (1872–1891)" (IREMAM); REIM (UAM) on the conquest (Coppolani killed at Tijikja 12 March 1905); History Files "Adrar" '
         'and "Taganit"; Encyclopaedia Africana "Yoko, Madam"; Strickrodt, Afro-European Trade in the Atlantic World, ch. 5 (Cambridge; the civil war of '
         '1823 and the foundation of Agoué); Guardian (Nigeria) and Daily Trust on Ota and the Egba (search extracts, S313)',
         'https://www.cambridge.org/core/books/afroeuropean-trade-in-the-atlantic-world/disintegration-reconstitution-political-developments-1820s-to-1870s/1727FC9DD1A85F6FCAE11605560B3705',
         'Rip: Mamour Nderi made regent for Maba\'s son, much opposed; Biran Ceesay\'s civil war (1877); Sait Matty came of age about 1884, fought his uncle, '
         'surrendered to the British on 11 May 1887. Adrar: an emirate formed in the 18th century by the Hassani \'Atman; Ahmed uld M\'Hammed succeeded his '
         'grandfather Ahmed \'Aydda (d. 1861) in 1872 after a succession crisis and was assassinated in 1891; Ahmed uld Sid\'Ahmed 1891–1899; French control '
         '1909. Tagant: Bakkar ibn Suwaydi Ahmad to April 1905; occupied 1905. Agoué: founded after the civil war at Little Popo (1823 in contemporary '
         'reports, 1821 in Bouche), "a small state where they have several times stood their ground, arms in hand, and asserted their independence". Ota: '
         '"In 1839, Egba waged a war against us, and we (Ota) were conquered in 1841" (Oloregan of Ota, quoted in Daily Trust); Asiwaju doubts the 1621 date.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms (and Wikidata requests, S304a)
PLACES = [
    ('place.nioro_du_rip', 'Nioro du Rip', '里普地区尼奥罗', 'Paos-Dimar, renamed Nioro by Maba Diakhou Bâ as the capital of the Rip', '帕奥斯-迪马尔，马巴·迪亚胡·巴改名尼奥罗，为里普之都',
     'Nioro du Rip', '里普地区尼奥罗', 'SEN', 'Nioro du Rip'),
    ('place.kouniakary', 'Kouniakary', '库尼亚卡里', 'Capital of the fankamala of Khasso to the sack by Kaarta (c. 1800)', '卡索之凡卡马拉驻地，至为卡尔塔所掠（约1800年）',
     'Kouniakary', '库尼亚卡里', 'MLI', 'Kouniakary'),
    ('place.medine', 'Médine', '梅迪纳', 'Capital of Dembaya (Khasso) from about 1800; the French fort of 1855', '约1800年起为登巴亚（卡索）之都；1855年法国堡垒所在',
     'Médine', '梅迪纳', 'MLI', 'Médine, Mali'),
    ('place.essau', 'Essau', '埃索', 'Royal town of the Sonko of Niumi, opposite Bathurst', '纽米松科王族之王城，与巴瑟斯特隔河相望', 'Essau', '埃索', 'GMB', 'Essau'),
    ('place.ndorna', 'Ndorna', '恩多尔纳', 'Alfa Molo\'s tata and capital of Fuladu from 1874', '阿尔法·莫洛之塔塔，1874年起为富拉杜之都', 'Ndorna', '恩多尔纳', 'SEN', 'Ndorna'),
    ('place.atar', 'Atar', '阿塔尔', 'Seat of the emirs of Adrar', '阿德拉尔诸埃米尔之驻地', 'Atar', '阿塔尔', 'MRT', 'Atar, Mauritania'),
    ('place.tidjikja', 'Tidjikja', '提吉克贾', 'Seat of the Idaw Aish emirs of Tagant', '塔甘特伊道艾什诸埃米尔之驻地', 'Tidjikja', '提吉克贾', 'MRT', 'Tidjikja'),
    ('place.bobo_dioulasso', 'Bobo-Dioulasso (Sya)', '博博-迪乌拉索（西亚）', 'Sya, the Bobo-Juula town and chief city of Gwiriko', '西亚，博博-朱拉人之城，圭里科之首城',
     'Bobo-Dioulasso', '博博-迪乌拉索', 'BFA', 'Bobo-Dioulasso'),
    ('place.odienne', 'Odienné', '奥迭内', 'Vakaba Touré\'s capital of Kabadougou (1848)', '瓦卡巴·杜尔之卡巴杜古都城（1848年）', 'Odienné', '奥迭内', 'CIV', 'Odienné'),
    ('place.tumu', 'Tumu', '图穆', 'First seat of the Zabarma leaders in the Gurunsi country', '扎巴尔马首领于古伦西地区之首个驻地', 'Tumu', '图穆', 'GHA', 'Tumu, Ghana'),
    ('place.sati', 'Sati', '萨蒂', 'Babatu\'s camp-capital in the Gurunsi country from about 1886', '约1886年起巴巴图于古伦西地区之营都', 'near Léo', '莱奥附近', 'BFA',
     '~Léo, Burkina Faso'),
    ('place.agoue', 'Agoué', '阿古埃', 'Town of the Gen exiles from Little Popo (1821)', '小波波之根人流亡者所建之城（1821年）', 'Agoué', '阿古埃', 'BEN', 'Agoué'),
    ('place.ado_odo', 'Ado-Odo', '阿多-奥多', 'Seat of the Oba (Olofin) of Ado', '阿多之奥巴（奥洛芬）驻地', 'Ado-Odo', '阿多-奥多', 'NGA', 'Ado-Odo'),
    ('place.ota', 'Ota', '奥塔', 'Seat of the Olota of Ota', '奥塔之奥洛塔驻地', 'Ota', '奥塔', 'NGA', 'Ota, Ogun State')]
for pid_, en, zh, nen, nzh, men, mzh, cc, wiki in PLACES:
    d.add_term('places', source=W, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', pid_, wiki)
for vid, en, zh, par, iso, wiki in [('lang.zarma', 'Zarma', '扎尔马语', 'lang.songhay', 'dje', 'Zarma language'),
                                    ('lang.kassonke', 'Kassonke', '卡松克语', 'lang.mande', 'kao', 'Kassonke language')]:
    d.add_term('languages', source=W, id=vid, en=en, zh=zh, parent=par, level='language', iso639_3=iso)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, par, wiki in [('eth.zarma', 'Zarma', '扎尔马', 'eth.songhai', 'Zarma people'), ('eth.lebu', 'Lebu', '莱布', 'eth.wolof', 'Lebu people'),
                               ('eth.khassonke', 'Khassonké', '卡松克', 'eth.fula', 'Khassonké people')]:
    d.add_term('ethnic_groups', source=W, id=vid, en=en, zh=zh, parent=par, level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)
for tid, en, zh, nen, nzh in [
        ('title.fankamala', 'Fankamala', '凡卡马拉', 'King of Khasso (Xaaso)', '卡索王'),
        ('title.serigne', 'Serigne', '塞林涅', 'Head of the Lebou republic of Cap-Vert (Serigne Ndakaru, "grand serigne of Dakar")', '佛得角莱布共和国之首领（达喀尔大塞林涅）'),
        ('title.olota', 'Olota', '奥洛塔', 'King of Ota (Awori)', '奥塔（阿沃里）王')]:
    d.add_term('titles', source=W, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


def ADD(fields, spans, phases, src, reason, codes):
    f = dict(region_id='reg.west_africa', present_day_codes=codes)
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


RIP_SRC = ';'.join((W, NSN, NFR, NIW))
KHA_SRC = ';'.join((W, NSN, WSN))
NIU_SRC = ';'.join((W, NSN))
FUL_SRC = ';'.join((W, NSN, NFR, NIW))
ADR_SRC = ';'.join((NFR, WMR, NIW))
TAG_SRC = ';'.join((WMR, NIW, NSN))
LEB_SRC = ';'.join((W, NSN, NFR, NIW))
GWI_SRC = ';'.join((W, NUN, WBF, NFR))
KAB_SRC = ';'.join((W, NUN, WCI, NFR))
MAS_SRC = ';'.join((W, NUN, WML, NFR))
ZAB_SRC = ';'.join((W, NUN, WBF))
AGW_SRC = ';'.join((W, NUN, WBJ, NIW))
ADO_SRC = ';'.join((W, NUN, WNG))
OTA_SRC = ';'.join((W, NUN, WNG, NIW))
R3E = ('R3 a (v1.60)', 'R3 a（v1.60）')

# ------------------------------------------------------------------ 1. Senegambia: the Rip (X1301), Khasso (X1303; D1 a), Niumi (X1304), Fuladu (X1308; D4 a)
RIP = ADD(dict(name_en='Rip of Maba Diakhou Bâ', name_zh='马巴·迪亚胡·巴之里普', founder_en='Maba Diakhou Bâ', founder_zh='马巴·迪亚胡·巴', evidence_tier='A',
               enwiki='Badibu', wikidata='Q3433004'),
    [SP(1861, 1887, EX, EX, PB, RIP_SRC,
        'The Tijani jihad state of Maba Diakhou Bâ in Badibu, renamed the Rip, between Saloum and the Gambia (X1301; S297 C070): Maba, Umar Tall\'s '
        'representative for the region, killed the Marone king of Badibu, a vassal province of Saloum, and proclaimed himself almamy (1861; frwiki), '
        'founded Nioro as his capital and conquered most of Saloum and parts of Niumi; the French recognised him as almamy of Baddibu and Saloum (October '
        '1864) and he defeated them at Pathé Badiane (1865) (enwiki "Maba Diakhou Bâ"). After his death at Fandane-Thiouthioune (1867) his brother Mamour '
        'Ndari led the Rip against rebel provinces, and Maba\'s son Saer Maty Bâ fought him for the succession from about 1884 (The Standard). Ends with '
        'Saer Maty\'s surrender to the British in the Gambia (11 May 1887) and the French protectorate over the Rip (1887). Evidence tier A (I4 v1.24): '
        'first contemporary record French and British reports of 1861–1864, before the midpoint (1874).',
        '马巴·迪亚胡·巴于巴迪布所建之提加尼派圣战国家，改名里普，在萨卢姆与冈比亚河之间（X1301；S297 C070）：马巴为乌马尔·塔勒于该地区之代表，杀萨卢姆附庸省巴迪布之马龙王，自立为'
        '阿尔马米（1861年；法文维基），建尼奥罗为都，征服萨卢姆大部及纽米部分地区；法国承认其为巴迪布与萨卢姆之阿尔马米（1864年10月），其于帕泰巴迪亚讷击败法军（1865年）（英文维基'
        '《马巴·迪亚胡·巴》）。其卒于凡达讷-蒂乌蒂乌讷（1867年）后，其弟马穆尔·恩达里率里普讨伐叛省，马巴之子萨埃尔·马蒂·巴约1884年起与之争位（《旗帜报》）。萨埃尔·马蒂于1887年5月'
        '11日向冈比亚英国人投降、法国对里普实行保护（1887年）而止。证据等级A（I4 v1.24）：最早同时代记载为1861—1864年法英报告，在中点（1874年）之前。')],
    [P(1861, 1867, 'Maba\'s jihad', '马巴之圣战',
       'From Maba\'s conquest of Badibu (1861): Nioro, the conquest of Saloum, Lat Dior\'s alliance (1864), the invasion of Jolof and Pathé Badiane (1865), until his death at Fandane-Thiouthioune (1867).',
       '自马巴征服巴迪布（1861年）起：尼奥罗，征服萨卢姆，与拉特·迪奥结盟（1864年），入侵若洛夫与帕泰巴迪亚讷之战（1865年），至其卒于凡达讷-蒂乌蒂乌讷（1867年）止。',
       short=('six years, from the conquest of Badibu to Maba\'s death', '六年，自征服巴迪布至马巴之卒')),
     P(1867, 1887, 'Mamour Ndari and Saer Maty', '马穆尔·恩达里与萨埃尔·马蒂',
       'From Maba\'s death (1867): Mamour Ndari\'s rule, the loss of Saloum, Biran Ceesay\'s civil war (1877), Saer Maty\'s war for his father\'s forces (c. 1884), until his flight to the British (1887).',
       '自马巴之卒（1867年）起：马穆尔·恩达里之治，萨卢姆之失，比兰·塞赛之内战（1877年），萨埃尔·马蒂争夺其父军队之战（约1884年），至其投奔英国人（1887年）止。')],
    RIP_SRC, 'X1301 (S302 D6 a) tested, passed (W12): the Rip, 1861–1887', 'SEN;GMB')

KHA = ADD(dict(name_en='Kingdom of Khasso', name_zh='卡索王国', founder_en='Séga Doua', founder_zh='塞加·杜阿', evidence_tier='A', enwiki='Khasso', wikidata='Q3090194'),
    [SP(1681, 1855, CI, EX, PB, KHA_SRC,
        'The Fula-descended (Khassonké) kingdom of the fankamala on both banks of the upper Senegal between Kayes and Bafoulabé (X1303; S297 C007): '
        'independent after the battle of Toumbifara (1681), with Séga Doua as its first fankamala; the strongest state of the upper Senegal under his '
        'brothers Jajé Gansiri, Gimba Kinti and Demba Séga (to 1796), with Kouniakary as capital (enwiki "Khasso"). D1 a: after Demba Séga\'s death '
        'Kaarta sacked Kouniakary and Khasso broke into five states (Dembaya, Séro, Almamya, Diadiéya, Guimbaya; the others recorded); the Diallo '
        'fankamalas of Dembaya at Médine, the strongest, continue the line without a break in WorldStatesmen\'s Xaaso list and led the "Khasso '
        'Confederation" (1796–1855). WorldStatesmen notes that Ségou annexed Xaaso in 1819 for some years (dates not given). Umar Tall\'s conquest (1854) '
        'was thrown off within a year, and the polity ends with the French protectorate over the Khasso Confederation and the fort at Médine (September '
        '1855; ' + R3E[0] + ': acted on at once). Evidence tier A (I4 v1.24): first contemporary record the French posts of the upper Senegal (18th '
        'century), before the midpoint (1768).',
        '富拉人后裔（卡松克人）之凡卡马拉王国，跨塞内加尔河上游两岸，自卡伊至巴富拉贝（X1303；S297 C007）：图姆比法拉之战（1681年）后独立，塞加·杜阿为首任凡卡马拉；其兄弟贾热·甘西里、'
        '金巴·金蒂、登巴·塞加在位时为塞内加尔河上游最强之国（至1796年），以库尼亚卡里为都（英文维基《卡索》）。D1 a：登巴·塞加卒后，卡尔塔掠库尼亚卡里，卡索裂为五国（登巴亚、塞罗、'
        '阿尔马米亚、迪亚迪耶亚、金巴亚；余者另行记录）；梅迪纳之登巴亚迪亚洛家族凡卡马拉最强，于WorldStatesmen卡索王表中一脉相承，领导“卡索联盟”（1796—1855年）。WorldStatesmen称'
        '塞古于1819年兼并卡索数年（年份未详）。乌马尔·塔勒之征服（1854年）一年内即被摆脱，至法国对卡索联盟实行保护并建梅迪纳堡（1855年9月；' + R3E[1] + '：随即施行）而止。'
        '证据等级A（I4 v1.24）：最早同时代记载为塞内加尔河上游之法国商站（18世纪），在中点（1768年）之前。')],
    [P(1681, 1725, 'Séga Doua and the independence', '塞加·杜阿与独立',
       'From Toumbifara (1681): Séga Doua, the first fankamala, imposing his authority as far as Gajaaga, until his death (1725).',
       '自图姆比法拉之战（1681年）起：首任凡卡马拉塞加·杜阿，将其权威伸及加贾加，至其卒（1725年）止。'),
     P(1725, 1796, 'The brothers of Séga Doua', '塞加·杜阿之兄弟',
       'From Jajé Gansiri (1725): Gimba Kinti and Demba Séga, the strongest state of the upper Senegal, the invasion of Gajaaga with Kaarta (1750), until Demba Séga\'s death (1796).',
       '自贾热·甘西里（1725年）起：金巴·金蒂与登巴·塞加，塞内加尔河上游最强之国，与卡尔塔共侵加贾加（1750年），至登巴·塞加之卒（1796年）止。'),
     P(1796, 1855, 'Dembaya and the Khasso confederation', '登巴亚与卡索联盟',
       'From the civil war after Demba Séga (1796): the sack of Kouniakary, the fankamalas at Médine, Hawa Demba, Umar Tall\'s conquest and the revolt (1854–1855), until the French protectorate (1855).',
       '自登巴·塞加卒后之内战（1796年）起：库尼亚卡里被掠，梅迪纳之凡卡马拉，哈瓦·登巴，乌马尔·塔勒之征服与反抗（1854—1855年），至法国保护（1855年）止。')],
    KHA_SRC, 'X1303 (S303 D3 a) tested, passed (W12): the Kingdom of Khasso, c. 1681–1855 (D1 a)', 'MLI;SEN')

NIU = ADD(dict(name_en='Kingdom of Niumi', name_zh='纽米王国', founder_en='Samake Jamme', founder_zh='萨马克·贾梅', evidence_tier='A', enwiki='Kingdom of Niumi',
               wikidata='Q1661321'),
    [SP(1686, 1897, CI, EX, PB, NIU_SRC,
        'The Mandinka kingdom of Niumi (Barra) on the north bank of the Gambia\'s mouth (X1304; S297 C023), its mansa chosen in rotation from the seven '
        'royal towns of the Jamme, Maane and Sonko clans; it taxed every ship entering the river and was at times tributary to the Serer and Wolof states '
        '(enwiki "Kingdom of Niumi", after Gamble and Quinn). Counted from c. 1686, the end of the first dated reign (Jenung Wuleng, "–1686"; §2 case note '
        'S49, 2). Traditional (nominal) start: 15th century (Cadamosto\'s "Gnumimenssa", 1455). The British forced the cession of the Ceded Mile (1826) '
        'and fought the Barra War (1831–1832); Maba\'s captains ravaged it (1862–1866). Ends with the British protectorate granted at Maranta\'s request '
        '(January 1897; ' + R3E[0] + ': Maranta became head chief the same year). Evidence tier A (I4 v1.24): first contemporary record Cadamosto (1455), '
        'before the midpoint (1792).',
        '冈比亚河口北岸之曼丁卡纽米王国（巴拉）（X1304；S297 C023），其曼萨自贾梅、马内、松科三氏族之七王城轮流推立；向一切入河船只征税，时而向塞雷尔与沃洛夫诸国纳贡（英文维基'
        '《纽米王国》，据甘布尔与奎因）。自约1686年即首个有年代之在位之终（杰农·武伦，“—1686年”；§2 S49案例注2）起算；传统（名义）起始：15世纪（卡达莫斯托之“Gnumimenssa”，1455年）。'
        '英国迫其割让“割让一英里”（1826年），并有巴拉战争（1831—1832年）；马巴之部将蹂躏其地（1862—1866年）。英国应马兰塔之请给予保护（1897年1月；' + R3E[1] + '：马兰塔同年成为'
        '首席酋长）而止。证据等级A（I4 v1.24）：最早同时代记载为卡达莫斯托（1455年），在中点（1792年）之前。')],
    [P(1686, 1760, 'The rotation of the seven towns', '七王城之轮替',
       'From c. 1686: the mansas of Berending, Essau, Bakindiki, Kanuma and Sitanunku in rotation, the English at James Island and the French at Albreda, until Nandanko Suntu (1760).',
       '自约1686年起：贝伦丁、埃索、巴金迪基、卡努马与西塔农库诸曼萨轮流在位，英国人据詹姆斯岛、法国人据阿尔布雷达，至南丹科·孙图（1760年）止。'),
     P(1760, 1823, 'Barra and the slave trade', '巴拉与奴隶贸易',
       'From Nandanko Suntu (1760): tolls on every ship, the slave trade at Jillifree and Albreda, control of Niumi Bato and Jokadu, the founding of Bathurst (1816), until Burungai Sonko (1823).',
       '自南丹科·孙图（1760年）起：向每船征税，吉利弗里与阿尔布雷达之奴隶贸易，控制纽米巴托与乔卡杜，巴瑟斯特之建立（1816年），至布伦盖·松科（1823年）止。'),
     P(1823, 1862, 'The Ceded Mile and the Barra War', '割让一英里与巴拉战争',
       'From Burungai Sonko (1823): the cession of the Ceded Mile (1826), the Barra War (1831–1832), Demba Sonko and the Jokadu revolt, until his death (1862).',
       '自布伦盖·松科（1823年）起：割让一英里（1826年），巴拉战争（1831—1832年），登巴·松科与乔卡杜之叛，至其卒（1862年）止。'),
     P(1862, 1897, 'The marabout wars and the partition', '马拉布战争与瓜分',
       'From Buntung Jamme (1862): the marabout invasion (1862–1866), Tubab Kolong (1866), the Anglo-French border (1889–1893), until the protectorate (1897).',
       '自本通·贾梅（1862年）起：马拉布入侵（1862—1866年），图巴布科隆之战（1866年），英法边界（1889—1893年），至保护地（1897年）止。')],
    NIU_SRC, 'X1304 (S303 D3 a) tested, passed (W12): the Kingdom of Niumi, c. 1686–1897', 'GMB;SEN')

FUL = ADD(dict(name_en='Kingdom of Fuladu', name_zh='富拉杜王国', founder_en='Alfa Molo', founder_zh='阿尔法·莫洛', evidence_tier='A', enwiki='Fuladu', wikidata='Q3079884'),
    [SP(1867, 1903, EX, EX, PB, FUL_SRC,
        'The Fula kingdom of Alfa Molo and Musa Molo on the ruins of Kaabu between the Gambia and the upper Casamance (X1308; S297 C072): Alfa Molo\'s revolt '
        'with Futa Jallon took Kansala (1867); he reorganised Kaabu\'s forty-eight territories into five provinces, with his capital at Ndorna from 1874 '
        '(enwiki "Fuladu"). His brother Bakari Demba succeeded (1881) with Musa Molo as the power behind the throne; Musa signed a French protectorate '
        'treaty (November 1883; SenePlus after Sow), took power in his own right (1893), conquered Niani and Kantora and accepted a resident at Hamdallaye. '
        'D4 a: no act of the protecting power on the treaty is dated in the sources read before May 1903, when the French moved against him and he led '
        'about 3,000 people into British territory (' + R3E[0] + '). Evidence tier A (I4 v1.24): first contemporary record the British contacts of 1880 '
        'and the treaty of 1883, before the midpoint (1885).',
        '阿尔法·莫洛与穆萨·莫洛于卡布废墟上所建之富拉王国，在冈比亚河与卡萨芒斯河上游之间（X1308；S297 C072）：阿尔法·莫洛联合富塔贾隆起事，攻取坎萨拉（1867年）；其将卡布四十八片'
        '领地改组为五省，1874年起以恩多尔纳为都（英文维基《富拉杜》）。其弟巴卡里·登巴继位（1881年），穆萨·莫洛为幕后掌权者；穆萨与法国订保护条约（1883年11月；SenePlus据索），1893年'
        '亲政，征服尼亚尼与坎托拉，接受驻哈姆达莱之法国驻扎官。D4 a：所读资料中，保护国依该条约之行事在1903年5月以前皆无年代可考；是月法国对其采取行动，其率约3000人迁入英属地区（'
        + R3E[1] + '）。证据等级A（I4 v1.24）：最早同时代记载为1880年英国之接触与1883年条约，在中点（1885年）之前。')],
    [P(1867, 1881, 'Alfa Molo', '阿尔法·莫洛',
       'From Kansala (1867): the five provinces, the war with Fode Kaba (1873–1878), the capital at Ndorna (1874), Samba Egue\'s revolt (1880), until Alfa Molo\'s death (1881).',
       '自坎萨拉之战（1867年）起：五省，与福德·卡巴之战（1873—1878年），定都恩多尔纳（1874年），桑巴·埃格之叛（1880年），至阿尔法·莫洛之卒（1881年）止。'),
     P(1881, 1903, 'Bakari Demba and Musa Molo', '巴卡里·登巴与穆萨·莫洛',
       'From Bakari Demba (1881): Musa Molo behind the throne, the French treaty (1883), Musa\'s own reign (1893), Niani and Kantora, Fode Kaba killed (1901), until the flight to the Gambia (1903).',
       '自巴卡里·登巴（1881年）起：穆萨·莫洛幕后掌权，法国条约（1883年），穆萨亲政（1893年），尼亚尼与坎托拉，福德·卡巴被杀（1901年），至迁往冈比亚（1903年）止。')],
    FUL_SRC, 'X1308 (S303 D3 a) tested, passed (W12): the Kingdom of Fuladu, 1867–1903 (D4 a)', 'SEN;GMB;GNB')

# ------------------------------------------------------------------ 2. Mauritania and Cap-Vert: Adrar (X1310), Tagant (X1311), the Lebou republic (X1313)
ADR = ADD(dict(name_en='Emirate of Adrar', name_zh='阿德拉尔埃米尔国', founder_en='\'Uthman', founder_zh='奥斯曼', evidence_tier='B', enwiki='', wikidata='Q20395973'),
    [SP(1740, 1909, CI, EX, PB, ADR_SRC,
        'The Hassani emirate of the Adrar plateau (Kel Adrar) at Atar (X1310; S297 C058): founded in the 18th century by \'Uthman (\'Atman), a Hassan Arab '
        'whose line the jema\'a chose its emirs from (Encyclopédie berbère; WorldStatesmen: "c.1740 Adrar confederation founded"); the founder is '
        'attested, so the polity counts from him (§2 case note S49, 2). Ahmad \'Ayda (1828–1861), a crisis of succession to 1871, Ahmad uld M\'Hammed '
        '"the emir of peace" (1871/1872–1891; Bonte); the base of Shaykh Ma al-\'Aynin\'s resistance. No enwiki article ("Emirate of Adrar" redirects to '
        '"Colonial Mauritania"; frwiki "Émirat de l\'Adrar"). A Spanish protectorate claimed from 1886 (WorldStatesmen) was never acted on. Ends with '
        'Gouraud\'s conquest: Atar taken (1908) and the submission of the Adrar, French protectorate 9 January 1909. Evidence tier B (I4 v1.24): first '
        'contemporary record Faidherbe\'s expeditions (1859–1860), after the midpoint (1824); the early emirs rest on the emirate\'s Arabic annals (Bonte).',
        '阿德拉尔高原（凯勒阿德拉尔）之哈桑尼埃米尔国，驻阿塔尔（X1310；S297 C058）：18世纪由哈桑阿拉伯人奥斯曼（阿特曼）所建，诸埃米尔由贾马阿自其后裔中推立（《柏柏尔百科全书》；'
        'WorldStatesmen：“约1740年阿德拉尔联盟建立”）；开国者有据可考，故自其起算（§2 S49案例注2）。艾哈迈德·艾达（1828—1861年），至1871年之继承危机，“和平埃米尔”艾哈迈德·乌尔德·'
        '姆哈迈德（1871/1872—1891年；邦特）；马·艾宁谢赫抵抗之根据地。无英文维基条目（“阿德拉尔埃米尔国”重定向至《殖民时期毛里塔尼亚》；法文维基《阿德拉尔埃米尔国》）。西班牙自1886年'
        '所称之保护地（WorldStatesmen）从未施行。古罗征服而止：攻取阿塔尔（1908年），阿德拉尔归顺，1909年1月9日法国保护。证据等级B（I4 v1.24）：最早同时代记载为费德尔布之考察（1859—1860年），在中点（1824年）之后；'
        '早期诸埃米尔据埃米尔国之阿拉伯文编年（邦特）。')],
    [P(1740, 1828, 'The founding emirs', '开国诸埃米尔',
       'From the founding of the emirate (c. 1740): \'Uthman and his line, the Hassani emirate over the zawaya and the oasis towns, until Ahmad \'Ayda (1828).',
       '自埃米尔国之建立（约1740年）起：奥斯曼及其后裔，哈桑尼埃米尔统领扎瓦亚部落与绿洲城镇，至艾哈迈德·艾达（1828年）止。'),
     P(1828, 1871, 'Ahmad \'Ayda and the crisis', '艾哈迈德·艾达与继承危机',
       'From Ahmad \'Ayda (1828): his long reign, his death (1861), the murder of his son and the war of his sons and grandsons, until Ahmad uld M\'Hammed (1871).',
       '自艾哈迈德·艾达（1828年）起：其长期在位，其卒（1861年），其子被杀与诸子孙之争，至艾哈迈德·乌尔德·姆哈迈德（1871年）止。'),
     P(1871, 1909, 'The emir of peace and Ma al-\'Aynin', '和平埃米尔与马·艾宁',
       'From Ahmad uld M\'Hammed (1871): "the emir of peace" (to 1891), Ahmad uld Sid\'Ahmad, Shaykh Ma al-\'Aynin\'s resistance and Moroccan aid, until Gouraud\'s conquest (1909).',
       '自艾哈迈德·乌尔德·姆哈迈德（1871年）起：“和平埃米尔”（至1891年），艾哈迈德·乌尔德·西德·艾哈迈德，马·艾宁谢赫之抵抗与摩洛哥援助，至古罗征服（1909年）止。')],
    ADR_SRC, 'X1310 (S303 D3 a) tested, passed (W12): the Emirate of Adrar, c. 1740–1909', 'MRT')

TAG_ = ADD(dict(name_en='Emirate of Tagant', name_zh='塔甘特埃米尔国', founder_en='', founder_zh='', evidence_tier='B', enwiki='', wikidata=''),
    [SP(1730, 1905, CI, EX, PB, TAG_SRC,
        'The emirate of the Idaw Aish (Idaw \'Ish) on the Tagant plateau at Tidjikja (X1311; S297 C058), a warrior confederation of Berber origin that '
        'besieged and was besieged by the Brakna. Counted from Muhammad Shayn (c. 1730), the first named emir (WorldStatesmen; History Files); the '
        'confederation is dated from c. 1580 without names (§2 case note S49, 2). On the death of Muhammad al-Bakr (1820) the dynasty split into the '
        'Abakak and Shratit lineages, which shared the emirate; the rows follow the Abakak (WorldStatesmen), the Shratit emirs Mukhtar ibn Muhammad al-Bakr, '
        'Ahmad Daya and Rasul (c. 1860) in a note. Ends with Coppolani\'s occupation of Tagant and Bakkar\'s death (1 April 1905); Coppolani was killed at '
        'Tidjikja on 12 March 1905 (REIM). No enwiki article. Evidence tier B (I4 v1.24): no contemporary record named before the 19th century in the '
        'sources read.',
        '塔甘特高原伊道艾什（伊道伊什）之埃米尔国，驻提吉克贾（X1311；S297 C058），柏柏尔起源之武士联盟，与布拉克纳互有围攻。自首位有名之埃米尔穆罕默德·沙因（约1730年）起算'
        '（WorldStatesmen；History Files）；该联盟虽溯至约1580年，然无名可考（§2 S49案例注2）。穆罕默德·巴克尔卒（1820年）后王朝分为阿巴卡克与施拉提特两支，共治埃米尔国；统治者行从'
        '阿巴卡克支（WorldStatesmen），施拉提特支诸埃米尔穆赫塔尔·伊本·穆罕默德·巴克尔、艾哈迈德·达亚与拉苏勒（约1860年）列于注中。科波拉尼占领塔甘特、巴卡尔卒（1905年4月1日）而止；'
        '科波拉尼于1905年3月12日在提吉克贾被杀（REIM）。无英文维基条目。证据等级B（I4 v1.24）：所读资料中19世纪以前无指名之同时代记载。')],
    [P(1730, 1820, 'Muhammad Shayn and al-Bakr', '穆罕默德·沙因与巴克尔',
       'From Muhammad Shayn (c. 1730): the Idaw Aish against the Brakna, Muhammad al-Bakr (1785), until his death and the split of the dynasty (1820).',
       '自穆罕默德·沙因（约1730年）起：伊道艾什抗布拉克纳，穆罕默德·巴克尔（1785年），至其卒与王朝分裂（1820年）止。'),
     P(1820, 1905, 'The Abakak and the Shratit', '阿巴卡克与施拉提特',
       'From Suwaydi Ahmad (1820): the two lineages, Bakkar\'s reign of almost seventy years (from 1836), until the French occupation and his death (1905).',
       '自苏瓦伊迪·艾哈迈德（1820年）起：两支并立，巴卡尔近七十年之在位（1836年起），至法国占领与其卒（1905年）止。')],
    TAG_SRC, 'X1311 (S303 D3 a) tested, passed (W12): the Emirate of Tagant, c. 1730–1905', 'MRT')

LEB = ADD(dict(name_en='Lebou Republic', name_zh='莱布共和国', founder_en='Dial Diop', founder_zh='迪亚尔·迪奥普', evidence_tier='A', enwiki='', wikidata=''),
    [SP(1790, 1857, CI, EX, PB, LEB_SRC,
        'The theocratic republic of the Lebou of the Cap-Vert peninsula at Ndakaaru (Dakar) (X1313): in 1790 Dial Diop led the Lebou and the marabouts who '
        'had fled Cayor to declare independence; walls across the peninsula repulsed the damel, and after some twenty years of war Cayor recognised it '
        '(1812) (enwiki "Lebu people", "Dakar"; frwiki "Dial Diop"). The Serigne Ndakaru, chosen from the Lebou families, was head of state and judge, with '
        'the jaraf, the Ndeyi Jambur and two assemblies (the Jambur of Dakar and of the twelve penc) (frwiki "Lébous"). Ends with the French post at '
        'Ndakaaru and the annexation of the republic (1857), its institutions continuing nominally. No enwiki article ("Lebou Republic" redirects to '
        '"Dakar"). Evidence tier A (I4 v1.24): first contemporary record the Gorée administration\'s reports from 1815, before the midpoint (1823).',
        '佛得角半岛莱布人于恩达卡鲁（达喀尔）之神权共和国（X1313）：1790年迪亚尔·迪奥普率莱布人与自卡约尔出奔之马拉布宣布独立；横贯半岛之城墙击退达梅尔，经约二十年战争，卡约尔承认其'
        '独立（1812年）（英文维基《莱布人》《达喀尔》；法文维基《迪亚尔·迪奥普》）。自莱布诸家推立之恩达卡鲁塞林涅为国家元首兼法官，另有贾拉夫、恩代伊·詹布尔与两议会（达喀尔詹布尔会议'
        '及十二彭克会议）（法文维基《莱布人》）。法国于恩达卡鲁设哨所并兼并该共和国（1857年）而止，其制度名义上延续。无英文维基条目（“莱布共和国”重定向至《达喀尔》）。证据等级A（I4 v1.24）：'
        '最早同时代记载为1815年起戈雷当局之报告，在中点（1823年）之前。')],
    [P(1790, 1812, 'The war of independence', '独立战争',
       'From the declaration of independence (1790): Dial Diop\'s marabouts and the Lebou behind the laterite walls, Dial Diop proclaimed serigne (1795), until Cayor\'s recognition (1812).',
       '自宣布独立（1790年）起：迪亚尔·迪奥普之马拉布与莱布人据红土城墙，迪亚尔·迪奥普称塞林涅（1795年），至卡约尔承认（1812年）止。'),
     P(1812, 1857, 'The serignes of Ndakaaru', '恩达卡鲁诸塞林涅',
       'From Cayor\'s recognition (1812): Matar Diop and the French at Gorée, Elimane Diol (1831–1855), the peanut trade, until the French post at Dakar (1857).',
       '自卡约尔承认（1812年）起：马塔尔·迪奥普与戈雷之法国人，埃利曼·迪奥尔（1831—1855年），花生贸易，至法国于达喀尔设哨所（1857年）止。')],
    LEB_SRC, 'X1313 (S303 D3 a) tested, passed (W12): the Lebou Republic, c. 1790–1857', 'SEN')

# ------------------------------------------------------------------ 3. The upper Niger and the Volta: Gwiriko (X1315), Kabadougou (X1316), Massina (X1317), the Zabarma (X1318)
GWI = ADD(dict(name_en='Kingdom of Gwiriko', name_zh='圭里科王国', founder_en='Famagan Watara', founder_zh='法马甘·瓦塔拉', evidence_tier='A', enwiki='Gwiriko',
               wikidata='Q21076431'),
    [SP(1740, 1897, CI, EX, PB, GWI_SRC,
        'The Watara (Ouattara) kingdom of Gwiriko in the bend of the Mouhoun around Bobo-Dioulasso (X1315; S297 C051): Famagan, Seku Watara\'s brother, '
        'ruled the region as Seku\'s representative from about 1714, and at Seku\'s death (c. 1740) refused allegiance to Seku\'s sons and seized the '
        'Tiefo, Dafin and Bwamu lands, allied with the Bobo-Juula (enwiki "Gwiriko"). Counted from c. 1740, when the branch settled for its part (S284 R3 a; '
        'Kong\'s record); the rulers from 1714 in WorldStatesmen and enwiki are named in the rows\' notes. The state collapsed after Dyori\'s death (1839) and '
        'recovered under Bako Moru; its historiography is debated (no Juula tradition of a kingdom of that name, enwiki). Ends when the French replaced '
        'Tieba with Pintieba (1897). Evidence tier A (I4 v1.24): first contemporary record the Kitab al-Ghunja (18th century), before the midpoint (1818).',
        '穆洪河湾博博-迪乌拉索一带之瓦塔拉圭里科王国（X1315；S297 C051）：塞古·瓦塔拉之弟法马甘约1714年起以塞古代表身份治理该地区，塞古卒（约1740年）后拒绝效忠其诸子，夺取蒂埃福、'
        '达芬与布瓦穆地区，与博博-朱拉人结盟（英文维基《圭里科》）。自约1740年此支自立时起算（S284 R3 a；孔格之记录）；WorldStatesmen与英文维基中1714年起之统治者列于各行注中。'
        '迪奥里卒（1839年）后国家崩溃，巴科·莫鲁时复振；其史学有争议（朱拉人无此名王国之传说，英文维基）。法国以平蒂埃巴取代蒂埃巴（1897年）而止。证据等级A（I4 v1.24）：最早同时代记载为'
        '《贡贾编年》（18世纪），在中点（1818年）之前。')],
    [P(1740, 1809, 'Famagan\'s house and Magan Wule', '法马甘家族与马甘·乌莱',
       'From the break with Kong (c. 1740): Famagan\'s successors, revolts put down by force, Magan Wule\'s sixty-year reign, until his death (1809).',
       '自与孔格决裂（约1740年）起：法马甘之继任者，以武力镇压诸叛，马甘·乌莱六十年之在位，至其卒（1809年）止。'),
     P(1809, 1839, 'Dyori Watara', '迪奥里·瓦塔拉',
       'From Dyori (1809): Gwiriko at its height around Bobo-Dioulasso, until his death and the collapse of the state (1839).',
       '自迪奥里（1809年）起：以博博-迪乌拉索为中心之圭里科极盛，至其卒与国家崩溃（1839年）止。'),
     P(1839, 1878, 'Bako Moru and the recovery', '巴科·莫鲁与复振',
       'From Bako Moru (1839): alliances with the Tiefo and Bobo-Juula, the victory at Bléni over Kénédougou (1860s), Ali Dyan, until Kokoroko Dyan (1878).',
       '自巴科·莫鲁（1839年）起：与蒂埃福人及博博-朱拉人结盟，布莱尼之战胜凯内杜古（1860年代），阿里·迪扬，至科科罗科·迪扬（1878年）止。'),
     P(1878, 1897, 'The last kings', '末代诸王',
       'From Kokoroko Dyan (1878): the Tiefo and others breaking away, Sabana, Tieba "Nyandane", Guimbi Ouattara\'s wars, until the French replacement of Tieba (1897).',
       '自科科罗科·迪扬（1878年）起：蒂埃福人等脱离，萨巴纳，蒂埃巴“尼扬达讷”，金比·瓦塔拉之战，至法国撤换蒂埃巴（1897年）止。')],
    GWI_SRC, 'X1315 (S304 D2 a) tested, passed (W12): the Kingdom of Gwiriko, c. 1740–1897', 'BFA')

KAB = ADD(dict(name_en='Kingdom of Kabadougou', name_zh='卡巴杜古王国', founder_en='Vakaba Touré', founder_zh='瓦卡巴·杜尔', evidence_tier='B', enwiki='Kabadougou Kingdom',
               wikidata='Q3191629'),
    [SP(1848, 1898, EX, EX, PB, KAB_SRC,
        'The Malinke warrior kingdom of the Touré at Odienné (X1316; S297 C051): founded by Vakaba Touré, who drove out the Diarrasouba kings of Nafana '
        '(1848), annexed Folon and Bodougou and built a slave society under the faama and his slave generals (enwiki "Kabadougou Kingdom", after O\'Sullivan; '
        'frwiki "Vakaba Touré"). In July 1881 Magbe Madou accepted Samori\'s alliance and married his daughter; Kabadougou "was a periphery state but '
        'retained its independence" and hosted Samori\'s armies in 1892–1893 (WorldStatesmen: "1880 Conquered by Samori Empire"; the rows follow enwiki). '
        'Ends with the French post at Odienné (29 December 1897) and French command from January 1898; Moriba was arrested and deposed in 1899. Evidence '
        'tier B (I4 v1.24): first contemporary record the French reports of 1888–1898 (Binger, Combes, Bertin), after the midpoint (1873).',
        '杜尔家族于奥迭内之马林凯武士王国（X1316；S297 C051）：瓦卡巴·杜尔逐纳法纳之迪亚拉苏巴诸王（1848年）而建，兼并福隆与博杜古，于法马及其奴隶将领之下建立奴隶社会（英文维基'
        '《卡巴杜古王国》，据奥沙利文；法文维基《瓦卡巴·杜尔》）。1881年7月马格贝·马杜接受萨摩里之结盟并娶其女；卡巴杜古“为边缘之国，然保有其独立”，1892—1893年为萨摩里军队驻地'
        '（WorldStatesmen：“1880年为萨摩里帝国所征服”；统治者行从英文维基）。法国于奥迭内设哨所（1897年12月29日）、1898年1月起由法国指挥而止；莫里巴于1899年被捕并废黜。证据等级B'
        '（I4 v1.24）：最早同时代记载为1888—1898年法国报告（宾热、孔布、贝尔坦），在中点（1873年）之后。')],
    [P(1848, 1881, 'Vakaba Touré and his sons', '瓦卡巴·杜尔及其诸子',
       'From the conquest of Nafana (1848): Vakaba\'s slave society and raids, Ibrahima\'s death at Korumba (1859), VaMuktar, Magbe Madou (1875) and the revolt of 1878–1879, until Samori\'s alliance (1881).',
       '自征服纳法纳（1848年）起：瓦卡巴之奴隶社会与劫掠，易卜拉欣马卒于科伦巴（1859年），瓦穆赫塔尔，马格贝·马杜（1875年）与1878—1879年之叛，至与萨摩里结盟（1881年）止。'),
     P(1881, 1898, 'Samori\'s ally', '萨摩里之盟友',
       'From the alliance with Samori (1881): the war on Nafana and Kungbéni (1892), Samori\'s armies at Odienné, Moriba playing the French against Samori (1893), until the French post (1898).',
       '自与萨摩里结盟（1881年）起：讨伐纳法纳与昆贝尼之战（1892年），萨摩里军队驻奥迭内，莫里巴周旋于法国与萨摩里之间（1893年），至法国设哨所（1898年）止。')],
    KAB_SRC, 'X1316 (S304 D2 a) tested, passed (W12): the Kingdom of Kabadougou, 1848–1898', 'CIV;GIN')

MAS = ADD(dict(name_en='Tijani Tall\'s Massina', name_zh='提贾尼·塔勒之马西纳', founder_en='Tijani Tall', founder_zh='提贾尼·塔勒', evidence_tier='A', enwiki='', wikidata=''),
    [SP(1864, 1891, EX, EX, PB, MAS_SRC,
        'The Tukulor state of Massina at Bandiagara (X1317; S297 C071): Umar Tall\'s nephew Tijani (Tidiani) Tall defeated Ba Lobbo\'s alliance after Umar\'s '
        'death (1864), retook Massina and made Bandiagara his capital, keeping the Fulani administration and his Dogon allies; Ahmadu Tall at Ségou "was '
        'not able to re-establish control over Tijani\'s portion of the empire" (enwiki "Tidiani Tall"). A branch of the reigning house that settled for its '
        'part (S284 R3 a). Tijani\'s brothers Tapsirou and Muniru succeeded (WorldStatesmen: "1864 Rulership split between Segu and Masina"); ends when '
        'Ahmadu, driven from Ségou and Nioro, took over Massina himself (1891), within the Tukulor Empire\'s span (P01009). No article of its own. Evidence '
        'tier A (I4 v1.24): first contemporary record Mage\'s mission (1864–1866), before the midpoint (1877).',
        '班迪亚加拉之图库勒马西纳国（X1317；S297 C071）：乌马尔·塔勒卒（1864年）后，其侄提贾尼（提迪亚尼）·塔勒击败巴·洛博联军，收复马西纳，以班迪亚加拉为都，保留富拉尼行政与多贡盟友；'
        '塞古之阿赫马杜·塔勒“未能重新控制提贾尼所据之帝国部分”（英文维基《提迪亚尼·塔勒》）。在位家族之一支自据其分（S284 R3 a）。提贾尼之兄弟塔普西鲁与穆尼鲁继位（WorldStatesmen：'
        '“1864年统治权分为塞古与马西纳”）；阿赫马杜被逐出塞古与尼奥罗后亲自接管马西纳（1891年）而止，此后属图库勒帝国（P01009）之存续期。无专门条目。证据等级A（I4 v1.24）：最早同时代'
        '记载为马热使团（1864—1866年），在中点（1877年）之前。')],
    [P(1864, 1887, 'Tijani Tall', '提贾尼·塔勒',
       'From the defeat of Ba Lobbo (1864): Bandiagara, the Fulani administration and the Dogon alliance, independence from Ségou, until Tijani\'s death (1887).',
       '自击败巴·洛博（1864年）起：班迪亚加拉，富拉尼行政与多贡联盟，独立于塞古，至提贾尼之卒（1887年）止。'),
     P(1887, 1891, 'Tapsirou and Muniru', '塔普西鲁与穆尼鲁',
       'From Tapsirou (1887): Muniru (1888) and the fall of Ségou to the French (1890), until Ahmadu took over Massina (1891).',
       '自塔普西鲁（1887年）起：穆尼鲁（1888年）与塞古陷于法国（1890年），至阿赫马杜接管马西纳（1891年）止。',
       short=('four years, from Tijani\'s death to Ahmadu\'s arrival', '四年，自提贾尼之卒至阿赫马杜到来'))],
    MAS_SRC, 'X1317 (S304 D2 a) tested, passed (W12): Tijani Tall\'s Massina, 1864–1891', 'MLI')

ZAB = ADD(dict(name_en='Zabarma Emirate', name_zh='扎巴尔马埃米尔国', founder_en='Alfa Hano', founder_zh='阿尔法·哈诺', evidence_tier='B', enwiki='Zabarma Emirate',
               wikidata='Q16858170'),
    [SP(1870, 1897, CI, EX, PB, ZAB_SRC,
        'The state of the Zarma horse traders and warriors in the Gurunsi country (X1318; S297 C069): Zarma mercenaries in Dagbon\'s wars under Alfa Hano '
        'and Alfa Gazari broke with the Ya Naa and carved a state out of the Gurunsi lands between Gwiriko, Gonja, Mamprusi and Wogodogo (c. 1870); Babatu '
        'moved the capital from Tumu to Sati (c. 1886), defeated Wala at Nasa and Wa (1890) and raided Dagarti and the Mossi lands (enwiki "Zabarma Emirate"; '
        'WorldStatesmen "Gurunsi"). Ends with the French occupation (1896–1897), the land divided between France and Britain (1899). Evidence tier B '
        '(I4 v1.24): first contemporary record Binger (1888) and the British treaties of 1894, after the midpoint (1883).',
        '扎尔马马商与武士于古伦西地区所建之国（X1318；S297 C069）：于达贡战争中充当雇佣兵之扎尔马人，在阿尔法·哈诺与阿尔法·加扎里率领下与亚纳决裂，于圭里科、贡贾、曼普鲁西与瓦戈多戈之间'
        '之古伦西地区立国（约1870年）；巴巴图迁都自图穆至萨蒂（约1886年），于纳萨与瓦击败瓦拉（1890年），劫掠达加尔蒂与莫西地区（英文维基《扎巴尔马埃米尔国》；WorldStatesmen“古伦西”）。'
        '法国占领（1896—1897年）而止，其地由法英瓜分（1899年）。证据等级B（I4 v1.24）：最早同时代记载为宾热（1888年）与1894年英国条约，在中点（1883年）之后。')],
    [P(1870, 1883, 'Alfa Hano and Gazari', '阿尔法·哈诺与加扎里',
       'From the break with Dagbon (c. 1870): the conquest of the Gurunsi country from Tumu, Alfa Hano and Gazari, until Babatu (1883).',
       '自与达贡决裂（约1870年）起：自图穆征服古伦西地区，阿尔法·哈诺与加扎里，至巴巴图（1883年）止。'),
     P(1883, 1897, 'Babatu', '巴巴图',
       'From Babatu (1883): Sati the capital, Nasa and Wa (1890), the raids into Dagarti and the Mossi lands, the British treaties around him (1894), until the French occupation (1897).',
       '自巴巴图（1883年）起：以萨蒂为都，纳萨与瓦之战（1890年），劫掠达加尔蒂与莫西地区，英国与其周邻订约（1894年），至法国占领（1897年）止。')],
    ZAB_SRC, 'X1318 (S304 D2 a) tested, passed (W12): the Zabarma Emirate, c. 1870–1897', 'BFA;GHA')

# ------------------------------------------------------------------ 4. The G13 close: Agwe (X1341), Ado-Odo and Ota (X1357; D3 a)
AGW = ADD(dict(name_en='Kingdom of Agwe', name_zh='阿圭王国', founder_en='Komlagan', founder_zh='科姆拉甘', evidence_tier='A', enwiki='Kingdom of Agwe', wikidata='Q25422716'),
    [SP(1821, 1895, CI, EX, PB, AGW_SRC,
        'The Gen (Mina) state of Agoué on the coast between Grand-Popo and Little Popo (X1341): after the civil war at Little Popo, in which the Lawson '
        'party drove out the chief Komlagan, Komlagan and his followers "established himself at Agoué and founded a small state where they have several '
        'times stood their ground, arms in hand, and asserted their independence" (Bouche, via Strickrodt); contemporary reports put the war in 1823, '
        'Bouche in 1821. A port of the Brazilian returnees (the Aguda) and the slave trade. WorldStatesmen (copied by enwiki) dates the state from 1812 '
        'with Komlagan as its first ruler; the rows start with Katraya (1821). Ends with the French annexation (1895); a chieftaincy was restored under '
        'French and German authority in 1901. Evidence tier A (I4 v1.24): first contemporary record the Royal Gold Coast Gazette (1823) and the baptisms '
        'of 1846, before the midpoint (1858).',
        '大波波与小波波之间海岸阿古埃之根（米纳）人国家（X1341）：小波波内战中劳森派逐首领科姆拉甘，科姆拉甘及其追随者“定居阿古埃，建一小国，屡次持械固守，维护其独立”（布歇，转引自'
        '施特里克罗特）；同时代报道定此战于1823年，布歇作1821年。巴西归国者（阿古达人）与奴隶贸易之港口。WorldStatesmen（英文维基转录之）定其建国于1812年，以科姆拉甘为首任统治者；统治者行'
        '自卡特拉亚（1821年）起。法国兼并（1895年）而止；1901年于法德治下恢复酋长职位。证据等级A（I4 v1.24）：最早同时代记载为《皇家黄金海岸公报》（1823年）与1846年之洗礼，在中点'
        '（1858年）之前。')],
    [P(1821, 1858, 'The exiles of Little Popo', '小波波之流亡者',
       'From the founding at Agoué (c. 1821): Katraya, Toji and Hanto Tona, the Aguda and the slave trade, the mass baptisms (1846, 1855), until Soji (1858).',
       '自建于阿古埃（约1821年）起：卡特拉亚、托吉与汉托·托纳，阿古达人与奴隶贸易，大规模洗礼（1846、1855年），至索吉（1858年）止。'),
     P(1858, 1895, 'Soji and the partition', '索吉与瓜分',
       'From Soji (1858): Atanle, the French and German claims on the coast (1880s), until the French annexation (1895).',
       '自索吉（1858年）起：阿坦勒，法德对海岸之主张（1880年代），至法国兼并（1895年）止。')],
    AGW_SRC, 'X1341 (S306) decided at the G13 close, passed (W12): the Kingdom of Agwe, c. 1821–1895', 'BEN;TGO')

ADO = ADD(dict(name_en='Kingdom of Ado', name_zh='阿多王国', founder_en='', founder_zh='', evidence_tier='B', enwiki='', wikidata=''),
    [SP(1680, 1863, CI, EX, PB, ADO_SRC,
        'The Awori kingdom of the Oba (Olofin) of Ado at Ado-Odo, south of the Egba (X1357; D3 a): "not at any time under Oyo imperial control" (Asiwaju, '
        'via enwiki "Ado-Odo"), one of the small independent townships south of Egba (Ellis). Counted from Megbowoye (c. 1680), the first dated Oba '
        '(WorldStatesmen; §2 case note S49, 2). Traditional (nominal) start: before the 11th century (enwiki). It withstood the Egba war of 1844 (enwiki '
        '"Egba Ake"). Ends with the British protectorate of 17 June 1863 (WorldStatesmen), acted on by Glover the same year in his dispute with Porto-Novo '
        'and the French over Ado (Glover papers, July 1863; ' + R3E[0] + '); renewed in August 1891. Evidence tier B (I4 v1.24): no contemporary record '
        'of the kingdom before the 19th century in the sources read.',
        '埃格巴以南阿多-奥多之阿沃里阿多奥巴（奥洛芬）王国（X1357；D3 a）：“从未受奥约帝国控制”（阿西瓦朱，转引自英文维基《阿多-奥多》），埃格巴以南诸小独立城镇之一（埃利斯）。自首位有年代'
        '之奥巴梅格博沃耶（约1680年）起算（WorldStatesmen；§2 S49案例注2）；传统（名义）起始：11世纪以前（英文维基）。其抵御埃格巴1844年之战（英文维基《埃格巴阿凯》）。1863年6月17日英国保护'
        '（WorldStatesmen）而止，格洛弗同年于与波多诺伏及法国就阿多之争中施行之（格洛弗文书，1863年7月；' + R3E[1] + '）；1891年8月重订。证据等级B（I4 v1.24）：所读资料中19世纪以前无本王国之'
        '同时代记载。')],
    [P(1680, 1812, 'Megbowoye, Ododo and Emiro', '梅格博沃耶、奥多多与埃米罗',
       'From Megbowoye (c. 1680): the Obas between Oyo, Dahomey and the lagoon ports, two short vacancies, until Aike I (c. 1812).',
       '自梅格博沃耶（约1680年）起：介于奥约、达荷美与潟湖诸港之间之诸奥巴，两度短暂空位，至艾克一世（约1812年）止。'),
     P(1812, 1863, 'Aike I and the Egba wars', '艾克一世与埃格巴战争',
       'From Aike I (c. 1812): the Egba–Dahomey wars, the Egba attack on Ado (1844), Adebami (1858), until the British protectorate (1863).',
       '自艾克一世（约1812年）起：埃格巴—达荷美战争，埃格巴攻阿多（1844年），阿德巴米（1858年），至英国保护（1863年）止。')],
    ADO_SRC, 'X1357 (S307 D5 a) decided at the G13 close (D3 a): the Kingdom of Ado, c. 1680–1863', 'NGA')

OTA = ADD(dict(name_en='Kingdom of Ota', name_zh='奥塔王国', founder_en='Akinsewa Ogbolu', founder_zh='阿金塞瓦·奥格博卢', evidence_tier='B', enwiki='', wikidata=''),
    [SP(1621, 1842, CI, EX, DI, OTA_SRC,
        'The Awori kingdom of the Olota at Ota, the chief Awori town north of Lagos (X1357; D3 a). Counted from Akinsewa Ogbolu (1621), the first dated '
        'Olota (WorldStatesmen; §2 case note S49, 2); Asiwaju doubts that date (Guardian, Nigeria), and the first reign of 59 years and the vacancies of '
        '1680–1701 and 1786–1794 make the 17th-century dates mechanical: the span is `disputed`, its start circa. Ends with the Egba conquest: "In 1842, '
        'the expansion of the Egba nation brought Ota under the control of Abeokuta", where it kept a semi-independent status (enwiki "Ota, Ogun", older '
        'text; Daily Trust: "we (Ota) were conquered in 1841"). Evidence tier B (I4 v1.24): no contemporary record before the 19th century in the sources read.',
        '拉各斯以北阿沃里首镇奥塔之奥洛塔王国（X1357；D3 a）。自首位有年代之奥洛塔阿金塞瓦·奥格博卢（1621年）起算（WorldStatesmen；§2 S49案例注2）；阿西瓦朱怀疑此年代（尼日利亚《卫报》），'
        '首任在位59年及1680—1701年、1786—1794年两度空位，表明17世纪年代为推算：存续期定为“有争议”，起始为约数。埃格巴征服而止：“1842年埃格巴扩张使奥塔归阿贝奥库塔控制”，其于其中保有半独立'
        '地位（英文维基《奥塔（奥贡州）》旧文；《每日信报》：“我们（奥塔）于1841年被征服”）。证据等级B（I4 v1.24）：所读资料中19世纪以前无同时代记载。')],
    [P(1621, 1701, 'Akinsewa Ogbolu and the vacancy', '阿金塞瓦·奥格博卢与空位',
       'From Akinsewa Ogbolu (1621): the first dated Olota, then a vacancy (1680–1701), until Moro Morolugbe (1701).',
       '自阿金塞瓦·奥格博卢（1621年）起：首位有年代之奥洛塔，继以空位（1680—1701年），至莫罗·莫罗卢格贝（1701年）止。'),
     P(1701, 1794, 'The Olotas of the 18th century', '18世纪诸奥洛塔',
       'From Moro Morolugbe (1701): Oromolu and Olagoroye, then a vacancy (1786–1794), until Adelu (1794).',
       '自莫罗·莫罗卢格贝（1701年）起：奥罗莫卢与奥拉戈罗耶，继以空位（1786—1794年），至阿德卢（1794年）止。'),
     P(1794, 1842, 'Adelu, Olukori and the Egba', '阿德卢、奥卢科里与埃格巴',
       'From Adelu (1794): Olukori (1821), the founding of Abeokuta (1830), the war with the Egba (1839–1842), until the Egba conquest (1842).',
       '自阿德卢（1794年）起：奥卢科里（1821年），阿贝奥库塔之建立（1830年），与埃格巴之战（1839—1842年），至埃格巴征服（1842年）止。')],
    OTA_SRC, 'X1357 (S307 D5 a) decided at the G13 close (D3 a): the Kingdom of Ota, c. 1621–1842', 'NGA')

ALL = [RIP, KHA, NIU, FUL, ADR, TAG_, LEB, GWI, KAB, MAS, ZAB, AGW, ADO, OTA]
SRC = {RIP: RIP_SRC, KHA: KHA_SRC, NIU: NIU_SRC, FUL: FUL_SRC, ADR: ADR_SRC, TAG_: TAG_SRC, LEB: LEB_SRC, GWI: GWI_SRC, KAB: KAB_SRC, MAS: MAS_SRC,
       ZAB: ZAB_SRC, AGW: AGW_SRC, ADO: ADO_SRC, OTA: OTA_SRC}

for p_ in ALL:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ relations
d.add_relation(RIP, SAL, 'split_from', start='1861', certainty=CT, source=RIP_SRC,
               note_en='Badibu was a vassal province of Saloum under the Marone (frwiki "Rip (État)", "Maba Diakhou Bâ"; enwiki "Badibu": "in Saloum\'s political orbit")',
               note_zh='巴迪布为马龙家族治下萨卢姆之附庸省（法文维基《里普（国家）》《马巴·迪亚胡·巴》；英文维基《巴迪布》：“处于萨卢姆政治势力范围”）')
d.add_relation(LEB, CAY, 'split_from', start='1790', certainty=CT, source=LEB_SRC,
               note_en='The Lebou villages of Cap-Vert paid tribute to the damel of Cayor until the declaration of 1790; Cayor recognised the republic in 1812 (enwiki "Lebu people"; frwiki "Dial Diop")',
               note_zh='佛得角之莱布村落向卡约尔达梅尔纳贡，至1790年宣布独立；卡约尔于1812年承认该共和国（英文维基《莱布人》；法文维基《迪亚尔·迪奥普》）')
d.add_relation(GWI, KON, 'split_from', start='1740', certainty=PB, source=GWI_SRC,
               note_en='Famagan refused allegiance to Seku Watara\'s sons at Seku\'s death (c. 1740) (enwiki "Gwiriko"; Kong\'s span note)',
               note_zh='塞古·瓦塔拉卒（约1740年）后法马甘拒绝效忠其诸子（英文维基《圭里科》；孔格存续期注）')
d.add_relation(MAS, TUK, 'split_from', start='1864', certainty=CT, source=MAS_SRC,
               note_en='After Umar Tall\'s death Tijani held Massina and Ahmadu at Ségou could not re-establish control over it (enwiki "Tidiani Tall"; WorldStatesmen: "1864 Rulership split between Segu and Masina")',
               note_zh='乌马尔·塔勒卒后提贾尼据有马西纳，塞古之阿赫马杜未能重新控制之（英文维基《提迪亚尼·塔勒》；WorldStatesmen：“1864年统治权分为塞古与马西纳”）')
d.add_relation(MAS, TUK, 'merged_into', start='1891', certainty=CT, source=MAS_SRC,
               note_en='Ahmadu Tall, driven from Ségou (1890) and Nioro (1891), took over Massina and ruled at Bandiagara to 1893 (WorldStatesmen; enwiki "Tidiani Tall")',
               note_zh='阿赫马杜·塔勒被逐出塞古（1890年）与尼奥罗（1891年）后接管马西纳，于班迪亚加拉统治至1893年（WorldStatesmen；英文维基《提迪亚尼·塔勒》）')
d.add_relation(OTA, EGB, 'merged_into', start='1842', certainty=PB, source=OTA_SRC,
               note_en='"In 1842, the expansion of the Egba nation brought Ota under the control of Abeokuta, however Ota held a semi-independent status within the Egba kingdom" (enwiki "Ota, Ogun", older text)',
               note_zh='“1842年埃格巴扩张使奥塔归阿贝奥库塔控制，然奥塔于埃格巴王国内保有半独立地位”（英文维基《奥塔（奥贡州）》旧文）')
d.add_relation(AGW, GLI, 'split_from', start='1821', certainty=PB, source=AGW_SRC,
               note_en='Komlagan, driven from Little Popo in the civil war (1821; 1823 in contemporary reports), founded the state at Agoué (Strickrodt; WorldStatesmen "Genyigba": "from 1821, in Agoué")',
               note_zh='科姆拉甘于内战中被逐出小波波（1821年；同时代报道作1823年），于阿古埃建国（施特里克罗特；WorldStatesmen“根伊格巴”：“1821年起在阿古埃”）')

# ------------------------------------------------------------------ 5. RULERS (a source on every row)
N_ADD = 0
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', acting=F, src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def rows(pid_, data, title, src=None):
    """data: (name_en, name_zh, start, end, sp, ep, cert, note_en, note_zh[, role, extra])"""
    for x in data:
        en, zh, s, e, sp, ep, cert, nen, nzh = x[:9]
        role = x[9] if len(x) > 9 else 'monarch'
        extra = dict(x[10]) if len(x) > 10 else {}
        add(pid_, en, zh, s, e, cert, nen, nzh, extra.pop('title_id', title), sp=sp, ep=ep, role=role, src=src, **extra)
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'
EW, EWZ = 'enwiki', '英文维基'
FW, FWZ = 'frwiki', '法文维基'

# --- the Rip: enwiki and frwiki "Maba Diakhou Bâ"; The Standard (Mamour Nderi's regency, Sait Matty from c. 1884); no list in WorldStatesmen
rows(RIP, [
    ('Maba Diakhou Bâ', '马巴·迪亚胡·巴', 1861, 1867, EX, EX, CT, f'{EW}: "by 1861 Maba controlled all of Rip"; killed at Fandane-Thiouthioune (18 July 1867); {FW}: "s\'autoproclame almamy du Rip" (1861)',
     f'{EWZ}：“至1861年马巴控制全部里普”；卒于凡达讷-蒂乌蒂乌讷（1867年7月18日）；{FWZ}：“自立为里普之阿尔马米”（1861年）', 'monarch', dict(alt_name_en='Ma Ba Jaxu', alt_name_zh='马巴·贾胡')),
    ('Mamour Ndari Bâ', '马穆尔·恩达里·巴', 1867, 1884, EX, CI, PB, f'{FW}: "Mamour Ndari, frère de Maba", led the Rip\'s armies after his death; The Standard: made regent for Maba\'s son and "faced much opposition"; ousted by Saer Maty about 1884',
     f'{FWZ}：“马巴之弟马穆尔·恩达里”于其卒后统率里普军队；《旗帜报》：为马巴之子摄政，“遭遇诸多反对”；约1884年为萨埃尔·马蒂所逐', 'monarch', dict(alt_name_en='Mamour Nderi', alt_name_zh='马穆尔·恩德里')),
    ('Saer Maty Bâ', '萨埃尔·马蒂·巴', 1884, 1887, CI, EX, PB, 'The Standard: came of age about 1884 and fought his uncle for his father\'s forces; "on 11th May 1887 surrendered to the British"',
     '《旗帜报》：约1884年成年，与其叔争夺其父之军队；“1887年5月11日向英国人投降”', 'monarch', dict(alt_name_en='Sait Matty Bah', alt_name_zh='赛特·马蒂·巴'))],
    'title.almami')

# --- Khasso: enwiki "Khasso" (Séga Doua to Demba Séga, after Cissoko) for 1681–1796, WorldStatesmen "Xaaso" (Fankamala) for the rows after 1796 and in each note
XW_ = lambda y: (f'; {WW} "{y}"', f'；{WWZ}作“{y}”')
for en, zh, s, e, sp, ep, cert, ws, alt in [
        ('Séga Doua', '塞加·杜阿', 1681, 1725, CI, CI, DI, '1698 – 1725? Seega Dua Jaalo', ('Seega Dua Jaalo', '塞加·杜阿·贾洛')),
        ('Jajé Gansiri', '贾热·甘西里', 1725, 1737, CI, CI, DI, 'c.1730 Jaje Gansiri Jaalo', ('Jaje Gansiri Jaalo', '贾热·甘西里·贾洛')),
        ('Gimba Kinti', '金巴·金蒂', 1737, 1758, CI, CI, DI, 'c.1737 Gimba Kinti Jaalo', ('Gimba Kinti Jaalo', '金巴·金蒂·贾洛')),
        ('Demba Séga', '登巴·塞加', 1758, 1796, CI, EX, DI, '1744? – 1796 Demba Seega Jaalo', ('Demba Seega Jaalo', '登巴·塞加·贾洛'))]:
    w_en, w_zh = XW_(ws)
    add(KHA, en, zh, s, e, cert, f'{EW} (after Cissoko): "{en} ({s}-{e})"' + w_en + ('; elected after his father Yamadou Hawa\'s victory at Toumbifara (1681); WorldStatesmen names Amadu Awa (c. 1690) before him' if s == 1681 else ''),
        f'{EWZ}（据西索科）：“{zh}（{s}—{e}年）”' + w_zh + ('；其父亚马杜·哈瓦于图姆比法拉获胜（1681年）后被推立；WorldStatesmen于其前列阿马杜·阿瓦（约1690年）' if s == 1681 else ''),
        'title.fankamala', sp=sp, ep=ep, alt_name_en=alt[0], alt_name_zh=alt[1])
rows(KHA, [
    ('Uri Jaje Jaalo', '乌里·贾热·贾洛', 1796, '', EX, UN, PB, f'{WW}: "1796 – .... Uri Jaje Jaalo", in the civil war after Demba Séga; end of reign not dated', f'{WWZ}：“1796—…年 乌里·贾热·贾洛”，登巴·塞加卒后之内战中；在位终年无考'),
    ('Safere Jaalo', '萨费雷·贾洛', '', 1803, UN, EX, PB, f'{WW}: ".... – 1803 Safere Jaalo"', f'{WWZ}：“…—1803年 萨费雷·贾洛”'),
    ('Diba Sambala Jaalo', '迪巴·桑巴拉·贾洛', 1803, 1804, EX, EX, PB, f'{WW}: "1803 – 1804 Diba Sambala Jaalo"', f'{WWZ}：“1803—1804年 迪巴·桑巴拉·贾洛”'),
    ('Muusa Xoi Jaalo', '穆萨·霍伊·贾洛', 1804, 1805, EX, EX, PB, f'{WW}: "1804 – 1805 Muusa Xoi Jaalo"', f'{WWZ}：“1804—1805年 穆萨·霍伊·贾洛”'),
    ('Awa Demba Jaalo', '阿瓦·登巴·贾洛', 1805, 1819, EX, EX, DI, f'{WW}: "1805 – 1819 Awa Demba Jaalo (1st time)", then "1819 – 18.. Annexed by Seegu"; {EW}: Hawa Demba Diallo of Dembaya "(r. 1810–1833)", the strongest of the five states',
     f'{WWZ}：“1805—1819年 阿瓦·登巴·贾洛（第一次）”，继以“1819—18..年为塞古兼并”；{EWZ}：登巴亚之哈瓦·登巴·迪亚洛“（在位1810—1833年）”，五国中最强', 'monarch', dict(alt_name_en='Hawa Demba Diallo', alt_name_zh='哈瓦·登巴·迪亚洛')),
    ('Awa Demba Jaalo', '阿瓦·登巴·贾洛', '', 1846, UN, EX, DI, f'{WW}: "18.. – 1846 Awa Demba Jaalo (2nd time)", after Ségou\'s annexation; restoration year not given; {EW}: Hawa Demba to 1833; Faidherbe built the fort at Médine "with the authorization of his ally, queen Hawa Demba Diallo" (enwiki "Médine, Mali")',
     f'{WWZ}：“18..—1846年 阿瓦·登巴·贾洛（第二次）”，塞古兼并之后，复位年份未载；{EWZ}：哈瓦·登巴至1833年；费德尔布“经其盟友哈瓦·登巴·迪亚洛女王许可”建梅迪纳堡（英文维基《梅迪纳（马里）》）', 'monarch', dict(alt_name_en='Hawa Demba Diallo', alt_name_zh='哈瓦·登巴·迪亚洛')),
    ('Kinti Sambala Jaalo', '金蒂·桑巴拉·贾洛', 1846, 1854, EX, EX, PB, f'{WW}: "1846 – 1854 Kinti Sambala Jaalo"', f'{WWZ}：“1846—1854年 金蒂·桑巴拉·贾洛”'),
    ('Juka Sambala Jaalo', '久卡·桑巴拉·贾洛', 1854, 1855, EX, EX, PB, f'{WW}: "1854 – 1880 Juka Sambala Jaalo"; under French protection from 1855 to 1880, after this polity\'s end; Umar Tall\'s conquest (November 1854) and the revolt of 1855 ({EW})',
     f'{WWZ}：“1854—1880年 久卡·桑巴拉·贾洛”；1855年至1880年受法国保护，在本政体终止之后；乌马尔·塔勒之征服（1854年11月）与1855年之反抗（{EWZ}）', 'monarch', dict(alt_name_en='Sambala', alt_name_zh='桑巴拉'))],
    'title.fankamala')

# --- Niumi: enwiki "Kingdom of Niumi" § List of known rulers (after Gamble 1999 and Quinn 1968), the only list found; rows `probable`
NIW_ = lambda y, c, cap: (f'{EW} (Gamble): "{y}", {c} clan of {cap}', f'{EWZ}（据甘布尔）：“{y}”，{cap}之{c}氏族')
for en, zh, s, e, sp, ep, ystr, clan, cap, extra_en, extra_zh in [
        ('Almaranta', '阿尔马兰塔', '', 1717, UN, EX, '–1717', 'Sonko', 'Essau', '; after Jenung Wuleng ("–1686", Berending)', '；继杰农·武伦（“—1686年”，贝伦丁）'),
        ('Dusu Koli', '杜苏·科利', 1725, 1736, CI, EX, 'c. 1725 – May 1736', 'Sonko', 'Berending', '', ''),
        ('Siranka Wali', '西兰卡·瓦利', 1736, 1750, EX, EX, 'July 1736 – 1750', 'Jamme', 'Bakindiki', '', ''),
        ('Jelali Kasa', '杰拉利·卡萨', 1751, 1754, EX, EX, '1751–1754', 'Maane', 'Kanuma', '', ''),
        ('Sambari Naja', '桑巴里·纳贾', 1754, 1759, EX, EX, 'June 1754 – Dec. 1759', 'Jamme', 'Sitanunku', '', ''),
        ('Nandanko Suntu', '南丹科·孙图', 1760, 1776, EX, CI, '1760 – c. 1776', 'Sonko', 'Essau', '', ''),
        ('Nyiti Soma Jamme', '尼蒂·索马·贾梅', 1783, '', EX, UN, '1783–', 'Sonko', 'Essau', '', ''),
        ('Tamba Jabunai', '坦巴·贾布奈', 1786, '', EX, UN, '1786–', 'Sonko', 'Berending', '', ''),
        ('Koli Manka Jambung Jiti', '科利·曼卡·詹邦·吉蒂', 1815, 1823, EX, EX, '1815–1823', 'Maane', 'Bunyadu', '', ''),
        ('Burungai Jeriandi Sonko', '布伦盖·杰里安迪·松科', 1823, 1833, EX, EX, '1823 – June 1833', 'Sonko', 'Essau', '; ceded the Ceded Mile (1826), the Barra War (1831–1832)', '；割让一英里（1826年），巴拉战争（1831—1832年）'),
        ('Demba Adama Sonko', '登巴·阿达马·松科', 1834, 1862, EX, EX, '1834–1862', 'Sonko', 'Berending', '; recruited Kelefa Saane against the Jokadu revolt', '；招募凯勒法·萨内镇压乔卡杜之叛'),
        ('Buntung Saane Sonko', '本通·萨内·松科', 1862, 1867, EX, EX, '1862 – Jan. 1867', 'Jamme', 'Bakindiki', '; "Buntung Jamme", took refuge in Bathurst during the marabout invasion', '；“本通·贾梅”，马拉布入侵时避居巴瑟斯特'),
        ('Mamadi Sira Madi Jamme', '马马迪·西拉·马迪·贾梅', 1867, 1875, EX, CI, '1867 – c. 1875', 'Maane', 'Kanuma', '', ''),
        ('Wali', '瓦利', 1875, 1883, CI, EX, 'c. 1875 – June 1883', 'Jamme', 'Sitanunku', '', ''),
        ('Maranta Sonko', '马兰塔·松科', 1883, 1897, EX, EX, '1883–1910', 'Sonko', 'Essau', '; asked for British protection (1896), granted January 1897; head chief to 1910, after this polity\'s end', '；请求英国保护（1896年），1897年1月获准；任首席酋长至1910年，在本政体终止之后')]:
    nen, nzh = NIW_(ystr, clan, cap)
    add(NIU, en, zh, s, e, PB, nen + extra_en, nzh + extra_zh, 'title.mansa', sp=sp, ep=ep)

# --- Fuladu: enwiki "Fuladu", "Alfa Molo", "Mussa Moloh"; frwiki "Moussa Molo"; SenePlus after Sow (no WorldStatesmen list)
rows(FUL, [
    ('Alfa Molo', '阿尔法·莫洛', 1867, 1881, EX, EX, DI, f'{EW} "Fuladu": "Alpha Molo Balde died in 1881 at Dandu"; {EW} "Alfa Molo": "Reign 1867–1883", died 1883',
     f'{EWZ}《富拉杜》：“阿尔法·莫洛·巴尔德1881年卒于丹杜”；{EWZ}《阿尔法·莫洛》：“在位1867—1883年”，卒于1883年', 'monarch', dict(alt_name_en='Molo Egue', alt_name_zh='莫洛·埃格')),
    ('Bakari Demba', '巴卡里·登巴', 1881, 1893, EX, EX, PB, f'{EW}: "succeeded first by his brother Bakari Demba"; Musa "accepted the nominal rule of his uncle Bakary Demba ... came to power in his own right in 1893" ("Mussa Moloh"); SenePlus: defeated by Musa with French support',
     f'{EWZ}：“先由其弟巴卡里·登巴继位”；穆萨“接受其叔巴卡里·登巴之名义统治……1893年亲政”（《穆萨·莫洛》）；SenePlus：为得法国支持之穆萨所败'),
    ('Musa Molo', '穆萨·莫洛', 1881, 1893, EX, EX, PB, f'{EW} "Mussa Moloh": "maintained both political and military control" behind his uncle; signed the French protectorate treaty (November 1883, SenePlus after Sow)',
     f'{EWZ}《穆萨·莫洛》：于其叔幕后“掌握政治与军事控制”；签订法国保护条约（1883年11月，SenePlus据索）', 'effective_ruler', dict(alt_name_en='Mussa Moloh', alt_name_zh='穆萨·莫洛')),
    ('Musa Molo', '穆萨·莫洛', 1893, 1903, EX, EX, CT, f'{EW}: "came to power in his own right in 1893"; led about 3,000 people into British territory (May 1903); chief in Fulladu West under the British to 1919 and again later, d. 1931',
     f'{EWZ}：“1893年亲政”；率约3000人迁入英属地区（1903年5月）；其后于英国治下任西富拉杜酋长至1919年，后复任，卒于1931年', 'monarch', dict(alt_name_en='Mussa Moloh', alt_name_zh='穆萨·莫洛'))],
    'title.king')

# --- Adrar: WorldStatesmen "Adrar" (Emirs) for the rows; Bonte (IREMAM) and the History Files in the notes
rows(ADR, [
    ('\'Uthman wuld Fadil', '奥斯曼·乌尔德·法迪勒', '', 1828, UN, EX, PB, f'{WW}: "18.. – 1828 `Uthman wuld Fadil"; the eponymous founder \'Uthman (\'Atman) of the 18th century (Encyclopédie berbère) not otherwise dated',
     f'{WWZ}：“18..—1828年 奥斯曼·乌尔德·法迪勒”；18世纪同名开国者奥斯曼（阿特曼）（《柏柏尔百科全书》）别无年代'),
    ('Ahmad \'Ayda', '艾哈迈德·艾达', 1828, 1861, EX, EX, CT, f'{WW}: "1828 – 1861 Sidi Ahmad wuld `Uthman \'wuld `Ayda\'"; Bonte: Ahmed \'Aydda died 1861',
     f'{WWZ}：“1828—1861年 西迪·艾哈迈德·乌尔德·奥斯曼‘乌尔德·艾达’”；邦特：艾哈迈德·艾达卒于1861年', 'monarch', dict(alt_name_en='Sidi Ahmad wuld \'Uthman', alt_name_zh='西迪·艾哈迈德·乌尔德·奥斯曼')),
    ('Muhammad wuld \'Uthman', '穆罕默德·乌尔德·奥斯曼', 1861, '', EX, UN, DI, f'{WW}: "1861 – 18.. Muhammad wuld `Uthman"; Bonte: one of the uncles who had Ahmad uld M\'Hammed\'s father murdered and later died in an ambush (the crisis of 1861–1872)',
     f'{WWZ}：“1861—18..年 穆罕默德·乌尔德·奥斯曼”；邦特：杀艾哈迈德·乌尔德·姆哈迈德之父之叔父之一，后死于伏击（1861—1872年之危机）'),
    ('Ahmad wuld Sidi Ahmad', '艾哈迈德·乌尔德·西迪·艾哈迈德', '', 1871, UN, EX, DI, f'{WW}: "18.. – 1871 Ahmad wuld Sidi Ahmad"; within the succession crisis (Bonte)', f'{WWZ}：“18..—1871年 艾哈迈德·乌尔德·西迪·艾哈迈德”；继承危机期间（邦特）'),
    ('Ahmad uld M\'Hammed', '艾哈迈德·乌尔德·姆哈迈德', 1871, 1891, EX, EX, PB, f'{WW}: "1871 – 1891 Sidi Ahmad wuld Muhammad \'wuld `Ayda\'"; Bonte: succeeded his grandfather in 1872, "the emir of peace", assassinated in 1891',
     f'{WWZ}：“1871—1891年 西迪·艾哈迈德·乌尔德·穆罕默德‘乌尔德·艾达’”；邦特：1872年继其祖父，“和平埃米尔”，1891年遇刺', 'monarch', dict(alt_name_en='Sidi Ahmad wuld Muhammad', alt_name_zh='西迪·艾哈迈德·乌尔德·穆罕默德')),
    ('Ahmad uld Sid\'Ahmad', '艾哈迈德·乌尔德·西德·艾哈迈德', 1891, 1899, EX, EX, PB, f'{WW}: "1891 – 1899 Mukhtar Ahmad wuld Sidi Ahmad"; Bonte: "Aḥmed uld Sîd\'Aḥmed (1891-1899)"',
     f'{WWZ}：“1891—1899年 穆赫塔尔·艾哈迈德·乌尔德·西迪·艾哈迈德”；邦特：“艾哈迈德·乌尔德·西德·艾哈迈德（1891—1899年）”', 'monarch', dict(alt_name_en='Mukhtar Ahmad wuld Sidi Ahmad', alt_name_zh='穆赫塔尔·艾哈迈德·乌尔德·西迪·艾哈迈德')),
    ('Shaykh al-Hasana', '谢赫·哈萨纳', 1899, 1909, EX, EX, PB, f'{WW}: "1899 – 1909 Shaykh al-Hasana"; History Files the same; Sidi Ahmad wuld Ahmad \'Ayda emir under the French from 1909',
     f'{WWZ}：“1899—1909年 谢赫·哈萨纳”；History Files同；1909年起西迪·艾哈迈德·乌尔德·艾哈迈德·艾达于法国治下为埃米尔')],
    'title.emir')

# --- Tagant: WorldStatesmen "Taganit" (Emirs, the Abakak lineage) = History Files "Taganit"
TW_ = lambda y: (f'{WW} and History Files: "{y}"', f'{WWZ}与History Files：“{y}”')
for en, zh, s, e, sp, ep, cert, ws, extra_en, extra_zh in [
        ('Muhammad Shayn', '穆罕默德·沙因', 1730, 1785, CI, EX, PB, 'c.1730 – 1785 Muhammad Shayn', '; the emirs of c. 1595–c. 1730 are unknown', '；约1595—约1730年之诸埃米尔无考'),
        ('Muhammad al-Bakr', '穆罕默德·巴克尔', 1785, 1820, EX, EX, PB, '1785 – 1820 Muhammad al-Bakr ibn Muhammad Shayn', '; at his death the dynasty split into the Abakak and Shratit lineages', '；其卒后王朝分为阿巴卡克与施拉提特两支'),
        ('Suwaydi Ahmad', '苏瓦伊迪·艾哈迈德', 1820, 1831, EX, EX, PB, '1820 – 1831 Suwaydi Ahmad', ' (Abakak); the Shratit emir Mukhtar ibn Muhammad al-Bakr from 1820', '（阿巴卡克支）；施拉提特支埃米尔穆赫塔尔·伊本·穆罕默德·巴克尔自1820年起'),
        ('Muhammad Shayn', '穆罕默德·沙因', 1831, 1836, EX, EX, PB, '1831 – 1836 Muhammad Shayn', ' (Abakak)', '（阿巴卡克支）'),
        ('Bakkar ibn Suwaydi Ahmad', '巴卡尔·伊本·苏瓦伊迪·艾哈迈德', 1836, 1905, EX, EX, CT, '1836 – 1 Apr 1905 Bakkar ibn Suwaydi Ahmad (d. 1905)', ' (Abakak); the Shratit emirs Ahmad Daya and Rasul (c. 1860) beside him; killed in the French occupation (1905)', '（阿巴卡克支）；施拉提特支埃米尔艾哈迈德·达亚与拉苏勒（约1860年）与之并立；法国占领时被杀（1905年）')]:
    nen, nzh = TW_(ws)
    add(TAG_, en, zh, s, e, cert, nen + extra_en, nzh + extra_zh, 'title.emir', sp=sp, ep=ep)

# --- the Lebou serignes: frwiki "Lébous", "Dial Diop"; Dakaractu and au-senegal.com (Elimane Diol, the fifth serigne, 1831–1855); no WorldStatesmen list
rows(LEB, [
    ('Dial Diop', '迪亚尔·迪奥普', 1795, 1815, EX, EX, PB, f'{FW} "Lébous": "Le premier Serin Ndakarou a été l\'Imam Dial Diop (1795 - 1815)"; led the revolt from 1790 ({EW} "Lebu people"); Dakaractu: grand serigne from 1795',
     f'{FWZ}《莱布人》：“首任恩达卡鲁塞林涅为伊玛目迪亚尔·迪奥普（1795—1815年）”；1790年起领导起事（{EWZ}《莱布人》）；Dakaractu：1795年起为大塞林涅', 'monarch', dict(alt_name_en='Dialy Ngoné Mbengue Diop', alt_name_zh='迪亚利·恩戈内·姆本盖·迪奥普')),
    ('Matar Diop', '马塔尔·迪奥普', 1815, 1830, CI, CI, PB, f'{FW} "Lébous": "Matar Diop dit Eliman, un imam de Dakar du début du XIXe siècle", who allowed the Bel-Air cemetery (1820) at the signares\' request; grand serigne 1815–1830 (Senego, a reader\'s account); two serignes may have followed before Elimane Diol, "the fifth" (au-senegal.com)',
     f'{FWZ}《莱布人》：“马塔尔·迪奥普，号埃利曼，19世纪初达喀尔伊玛目”，应西涅尔之请准设贝莱尔墓地（1820年）；1815—1830年为大塞林涅（Senego读者叙述）；埃利曼·迪奥尔为“第五任”（au-senegal.com），其前或尚有两任'),
    ('Elimane Diol', '埃利曼·迪奥尔', 1831, 1855, EX, EX, PB, 'Dakaractu: "les Grand Serigne Elimane Diol (1831-1855), d\'ascendance toucouleur et descendant lui aussi de Dial Diop de par sa mère"; au-senegal.com: the fifth Serigne Ndakarou; his successor to 1857 not named in the sources read',
     'Dakaractu：“大塞林涅埃利曼·迪奥尔（1831—1855年），图库勒人后裔，其母系亦出自迪亚尔·迪奥普”；au-senegal.com：第五任恩达卡鲁塞林涅；至1857年之继任者所读资料未载')],
    'title.serigne')

# --- Gwiriko: enwiki "Gwiriko" § List of rulers = WorldStatesmen "Gwiriko"
GW_ = lambda y: (f'{EW} and {WW}: "{y}"', f'{EWZ}与{WWZ}：“{y}”')
for en, zh, s, e, sp, ep, cert, ws, extra_en, extra_zh in [
        ('Famagan dan Tyeba', '法马甘·丹·蒂埃巴', 1740, 1742, CI, EX, PB, '1729 – 1742 Famaghan dan Tyeba', '; as Kong\'s representative from 1729 after Famaghan Wattara (1714–1729); ruler for himself from Seku\'s death (c. 1740)',
         '；继法马甘·瓦塔拉（1714—1729年）之后，自1729年起为孔格之代表；塞古卒（约1740年）后自立'),
        ('Kere Massa Watara', '凯雷·马萨·瓦塔拉', 1742, 1749, EX, EX, PB, '1742 – 1749 Kere Massa Wattara', '', ''),
        ('Magan Wule Watara', '马甘·乌莱·瓦塔拉', 1749, 1809, EX, EX, PB, '1749 – 1809 Magan Wule Wattara', '', ''),
        ('Dramani', '德拉马尼', 1809, 1809, EX, EX, PB, '1809 Dramani', ' (WorldStatesmen only)', '（仅见于WorldStatesmen）'),
        ('Dyori Watara', '迪奥里·瓦塔拉', 1809, 1839, EX, EX, PB, '1809 – 1839 Dyori Wattara', '; son of Magan Wule (enwiki)', '；马甘·乌莱之子（英文维基）'),
        ('Bako Moru Watara', '巴科·莫鲁·瓦塔拉', 1839, 1851, EX, EX, PB, '1839 – 1851 Bako Moru Wattara', '', ''),
        ('Laganfyela Moru', '拉甘菲耶拉·莫鲁', 1851, 1854, EX, EX, PB, '1851 – 1854 Laganfyela Moru', '', ''),
        ('Ali Dyan', '阿里·迪扬', 1854, 1878, EX, EX, PB, '1854 – 1878 Ali Dyan', '', ''),
        ('Kokoroko Dyan', '科科罗科·迪扬', 1878, 1885, EX, EX, PB, '1878 – 1885 Kokoroko Dyan', '', ''),
        ('Sabana', '萨巴纳', 1885, 1892, EX, EX, PB, '1885 – 1892 Sabana', '', ''),
        ('Tyeba Watara', '蒂埃巴·瓦塔拉', 1892, 1897, EX, EX, PB, '1892 – 1897 Tyeba Wattara "Nyandane"', '; replaced by Pintyeba by the French (1897)', '；为法国以平蒂埃巴取代（1897年）')]:
    nen, nzh = GW_(ws)
    add(GWI, en, zh, s, e, cert, nen + extra_en, nzh + extra_zh, 'title.faama', sp=sp, ep=ep)

# --- Kabadougou: enwiki "Kabadougou Kingdom" (infobox and text, after O'Sullivan) for the rows, WorldStatesmen "Kabasarana" in each note (all `disputed`)
KW_ = lambda y: (f'; {WW} "{y}"', f'；{WWZ}作“{y}”')
for en, zh, s, e, sp, ep, ws, alt, extra_en, extra_zh in [
        ('Vakaba Touré', '瓦卡巴·杜尔', 1848, 1858, EX, EX, '1846/47 – 1849 Va Kaba Ture (d. 1849)', ('Va Kaba Ture', '瓦卡巴·图雷'), '; frwiki: died 1858', '；法文维基：卒于1858年'),
        ('Ibrahima Touré', '易卜拉欣马·杜尔', 1858, 1859, EX, EX, '1849 – 1858 Va Brema (d. 1858)', ('Va Brema', '瓦布雷马'), '; killed at Korumba campaigning in Fuladu (1859)', '；征富拉杜时战死于科伦巴（1859年）'),
        ('VaMuktar Touré', '瓦穆赫塔尔·杜尔', 1859, 1875, EX, EX, '1858 – 1874 Va Muktar', ('Va Muktar', '瓦穆赫塔尔'), '', ''),
        ('Magbe Madou Touré', '马格贝·马杜·杜尔', 1875, 1893, EX, EX, '1874 – 1880 Va Malu; "1880 Conquered by Samori Empire"', ('Va Malu', '瓦马卢'), '; Samori\'s ally (1881); left with Samori (1893), captured with him (1898)', '；萨摩里之盟友（1881年）；随萨摩里离去（1893年），与其同被俘（1898年）'),
        ('Moriba Touré', '莫里巴·杜尔', 1893, 1898, EX, EX, 'not listed', None, '; deposed by the French (24 March 1899), after the French post of 1897–1898', '；为法国所废（1899年3月24日），在1897—1898年法国设哨所之后')]:
    w_en, w_zh = KW_(ws)
    kw = dict(alt_name_en=alt[0], alt_name_zh=alt[1]) if alt else {}
    add(KAB, en, zh, s, e, DI, f'{EW}: "{s}–{e}"' + w_en + extra_en, f'{EWZ}：“{s}—{e}年”' + w_zh + extra_zh, 'title.faama', sp=sp, ep=ep, **kw)

# --- Massina: WorldStatesmen "The Tijaniyya Jihad state" § in Masina = enwiki and frwiki "Tidiani Tall"
rows(MAS, [
    ('Tijani Tall', '提贾尼·塔勒', 1864, 1887, EX, EX, CT, f'{WW}: "1864 – 1887 Ahmad ibn Ahmad al-Tijani (= Tidiani)"; {EW}: retook Massina in 1864, died 1887; {FW}: news of his death reached Binger in April 1888',
     f'{WWZ}：“1864—1887年 艾哈迈德·伊本·艾哈迈德·提贾尼（=提迪亚尼）”；{EWZ}：1864年收复马西纳，卒于1887年；{FWZ}：1888年4月宾热闻其死讯', 'monarch', dict(alt_name_en='Tidiani Tall', alt_name_zh='提迪亚尼·塔勒')),
    ('Tapsirou', '塔普西鲁', 1887, 1888, EX, EX, PB, f'{WW}: "1887 – 1888 Sa`id ibn `Umar al-Tafsir (d. 1888) (= Tapsirou)"; not named in {EW}', f'{WWZ}：“1887—1888年 赛义德·伊本·乌马尔·塔夫西尔（卒于1888年）（=塔普西鲁）”；{EWZ}未载其名'),
    ('Muniru', '穆尼鲁', 1888, 1891, EX, EX, CT, f'{WW}: "1888 – 1891 Muniru ibn `Umar (= Mounirou) (d. 1891)"; {EW}: "succeeded by Muniru, who was eventually superseded by Ahmadu Tall"',
     f'{WWZ}：“1888—1891年 穆尼鲁·伊本·乌马尔（=穆尼鲁）（卒于1891年）”；{EWZ}：“由穆尼鲁继位，终为阿赫马杜·塔勒所取代”', 'monarch', dict(alt_name_en='Mounirou', alt_name_zh='穆尼鲁'))],
    'title.amir_al_muminin')

# --- the Zabarma: WorldStatesmen "Gurunsi" (Rulers); enwiki "Zabarma Emirate"
rows(ZAB, [
    ('Alfa Hano', '阿尔法·哈诺', 1870, 1874, CI, CI, PB, f'{WW}: "c.1870 – c.1874 Alfa Hano"; {EW}: chosen leader of the Zarma in Dagbon, "later ... the leader of all Zarma who lived outside their homeland"',
     f'{WWZ}：“约1870—约1874年 阿尔法·哈诺”；{EWZ}：被推为达贡之扎尔马人首领，“后为所有居于故土以外之扎尔马人之首领”', 'monarch', dict(alt_name_en='Alfa Hanno', alt_name_zh='阿尔法·汉诺')),
    ('Gazari', '加扎里', 1874, 1883, CI, EX, PB, f'{WW}: "c.1874 – 1883 Gazari"; {EW}: Alfa Gazari\'s inauguration as Hanno\'s successor, the break with the Ya Naa', f'{WWZ}：“约1874—1883年 加扎里”；{EWZ}：阿尔法·加扎里继汉诺即位，与亚纳决裂',
     'monarch', dict(alt_name_en='Alfa Gazari', alt_name_zh='阿尔法·加扎里')),
    ('Babatu', '巴巴图', 1883, 1897, EX, EX, CT, f'{WW}: "1883 – 1899 Babatu (b. 18.. - d. 1901)"; the French occupation 1896–1897 ends this polity; {EW}: Emir Babatu dan Isa, Nasa and Wa (1890)',
     f'{WWZ}：“1883—1899年 巴巴图（卒于1901年）”；1896—1897年法国占领，本政体止；{EWZ}：埃米尔巴巴图·丹·伊萨，纳萨与瓦之战（1890年）', 'monarch', dict(alt_name_en='Babatu dan Isa', alt_name_zh='巴巴图·丹·伊萨'))],
    'title.emir')

# --- Agwe: WorldStatesmen "Agwe" (= enwiki "Kingdom of Agwe", which copies it); Komlagan ("1812 – 1821", WorldStatesmen) in the span note
AW_ = lambda y: (f'{WW} (= {EW}): "{y}"', f'{WWZ}（={EWZ}）：“{y}”')
for en, zh, s, e, sp, ep, ws in [('Katraya', '卡特拉亚', 1821, 1833, CI, EX, '1821 – 1833 Katraya'), ('Agunu', '阿古努', 1833, 1834, EX, EX, '1833 – 1834 Agunu'),
                                 ('Toji', '托吉', 1834, 1844, EX, EX, '1834 – 1844 Toji'), ('Kponton I', '克蓬通一世', 1844, 1846, EX, EX, '1844 – 1846 Kponton I avumbe'),
                                 ('Hanto Tona', '汉托·托纳', 1846, 1858, EX, EX, '1846 – 1858 Hanto Tona'), ('Soji', '索吉', 1858, 1873, EX, EX, '1858 – 1873 Soji (= Komin Agidi)'),
                                 ('Atanle', '阿坦勒', 1873, 1889, EX, EX, '1873 – 1889 Atanle'), ('Ahrlonko Butiyi', '阿尔隆科·布蒂伊', 1889, 1894, EX, EX, '1889 – 1894 Ahrlonko Butiyi'),
                                 ('Kwasihela Diogo', '夸西赫拉·迪奥戈', 1894, 1895, EX, EX, '1894 – 1895 Kwasihela Diogo')]:
    nen, nzh = AW_(ws)
    if en == 'Katraya':
        nen += '; after Komlagan ("1812 – 1821"), who had ruled Little Popo (WorldStatesmen "Genyigba": "c.1813 – 1821 Komlangan, from 1821 in Agoué")'
        nzh += '；继科姆拉甘（“1812—1821年”）之后，其曾统治小波波（WorldStatesmen“根伊格巴”：“约1813—1821年 科姆兰甘，1821年起在阿古埃”）'
    add(AGW, en, zh, s, e, PB, nen, nzh, 'title.king', sp=sp, ep=ep, **(dict(alt_name_en='Komin Agidi', alt_name_zh='科明·阿吉迪') if en == 'Soji' else {}))

# --- Ado: WorldStatesmen "Ado-Odo" (Oba of Ado, Olofin Adimula Oodua); no list in enwiki; rows `probable`
OW_ = lambda y: (f'{WW} "{y}"; no list in {EW}', f'{WWZ}作“{y}”；{EWZ}无王表')
for en, zh, s, e, sp, ep, ws, extra_en, extra_zh in [
        ('Megbowoye', '梅格博沃耶', 1680, 1731, CI, CI, 'c.1680 – c.1731 Megbowoye', '; then a vacancy (c. 1731–c. 1733)', '；继以空位（约1731—约1733年）'),
        ('Ododo', '奥多多', 1733, 1770, CI, CI, 'c.1733 – c.1770 Ododo', '; then a vacancy (c. 1770–c. 1771)', '；继以空位（约1770—约1771年）'),
        ('Emiro', '埃米罗', 1771, 1811, CI, EX, 'c.1771 – 1811 Emiro (Emuro)', '', ''),
        ('Aike I', '艾克一世', 1812, 1857, CI, EX, 'c.1812 – 1857 Aike I (Akesile I)', '', ''),
        ('Adebami Dokunmu Agbojojoye', '阿德巴米·多昆穆·阿格博乔乔耶', 1858, 1863, EX, EX, '1858 – 1870 Adebami Dokunmu Agbojojoye', '; under British protection from 1863, after this polity\'s end', '；1863年起受英国保护，在本政体终止之后')]:
    nen, nzh = OW_(ws)
    add(ADO, en, zh, s, e, PB, nen + extra_en, nzh + extra_zh, 'title.oba', sp=sp, ep=ep)

# --- Ota: WorldStatesmen "Ota" (Olota); no list in enwiki; the 17th-century rows `disputed`
for en, zh, s, e, sp, ep, cert, ws, extra_en, extra_zh in [
        ('Akinsewa Ogbolu', '阿金塞瓦·奥格博卢', 1621, 1680, CI, CI, DI, '1621 – 1680 Akinsewa Ogbolu', '; a reign of 59 years; Asiwaju questions the date 1621; then a vacancy (1680–1701)', '；在位59年；阿西瓦朱质疑1621年之年代；继以空位（1680—1701年）'),
        ('Moro Morolugbe', '莫罗·莫罗卢格贝', 1701, 1725, EX, EX, DI, '1701 – 1725 Moro Morolugbe', '', ''),
        ('Oromolu', '奥罗莫卢', 1725, 1768, EX, EX, DI, '1725 – 1768 Oromolu', '', ''),
        ('Olagoroye', '奥拉戈罗耶', 1768, 1786, EX, EX, PB, '1768 – 1786 Olagoroye', '; then a vacancy (1786–1794)', '；继以空位（1786—1794年）'),
        ('Adelu', '阿德卢', 1794, 1821, EX, EX, PB, '1794 – 1821 Adelu', '', ''),
        ('Olukori', '奥卢科里', 1821, 1842, EX, EX, PB, '1821 – 1853 Olukori', '; under the Egba from 1842, after this polity\'s end', '；1842年起受埃格巴统治，在本政体终止之后')]:
    nen, nzh = OW_(ws)
    add(OTA, en, zh, s, e, cert, nen + extra_en, nzh + extra_zh, 'title.olota', sp=sp, ep=ep)

# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
GOV = {RIP: ('gov.theocracy', 'A Tijani almamy ruling by the sharia through Wolof judges (enwiki)', '依伊斯兰教法、经沃洛夫法官施治之提加尼派阿尔马米（英文维基）'),
       KHA: ('gov.mon', 'A fankamala of the Diallo house over a warrior aristocracy (enwiki)', '迪亚洛家族之凡卡马拉统领武士贵族（英文维基）'),
       NIU: ('gov.mon.elective', 'A mansa chosen in rotation from the seven royal towns of the Jamme, Maane and Sonko (enwiki, after Gamble)', '自贾梅、马内、松科七王城轮流推立之曼萨（英文维基，据甘布尔）'),
       FUL: ('gov.mon', 'A Fula king over five provinces under loyal chiefs, Firdu ruled directly (enwiki)', '富拉王统领由忠诚首领治理之五省，菲尔杜直辖（英文维基）'),
       ADR: ('gov.mon', 'A Hassani emir chosen by the jema\'a from \'Uthman\'s line (Encyclopédie berbère)', '由贾马阿自奥斯曼后裔中推立之哈桑尼埃米尔（《柏柏尔百科全书》）'),
       TAG_: ('gov.mon', 'An emir of the Idaw Aish, two lineages sharing the emirate from 1820 (WorldStatesmen)', '伊道艾什之埃米尔，1820年起两支共治（WorldStatesmen）'),
       LEB: ('gov.theo_republic', 'A serigne chosen from the Lebou families with the jaraf, the Ndeyi Jambur and two assemblies (frwiki "Lébous")', '自莱布诸家推立之塞林涅，与贾拉夫、恩代伊·詹布尔及两议会共治（法文维基《莱布人》）'),
       GWI: ('gov.mon', 'A Watara faama ruling with Bobo-Juula allies over subject peoples (enwiki)', '瓦塔拉法马联合博博-朱拉盟友统治诸属民（英文维基）'),
       KAB: ('gov.mon', 'A Touré faama commanding slave generals and soldiers (enwiki, after O\'Sullivan)', '杜尔家族之法马统率奴隶将领与士兵（英文维基，据奥沙利文）'),
       MAS: ('gov.theocracy', 'An amir al-mu\'minin of Umar Tall\'s house over the Fulani administration of Massina (enwiki)', '乌马尔·塔勒家族之信士长官统领马西纳之富拉尼行政（英文维基）'),
       ZAB: ('gov.mon', 'A Zarma emir commanding a cavalry army with the support of the mallams (enwiki)', '扎尔马埃米尔统率骑兵，得诸马拉姆支持（英文维基）'),
       AGW: ('gov.mon', 'A chief of Komlagan\'s party with the Aguda merchants (Strickrodt)', '科姆拉甘一派之首领，与阿古达商人共治（施特里克罗特）'),
       ADO: ('gov.mon', 'An Oba (Olofin) with the Oga-Ilu chiefs (enwiki "Olofin Adimula Oodua")', '奥巴（奥洛芬）与奥加-伊卢诸酋（英文维基《奥洛芬·阿迪穆拉·奥杜阿》）'),
       OTA: ('gov.mon', 'An Olota with his chiefs', '奥洛塔与其诸酋')}
LANG = {RIP: ('lang.wolof', 'Wolof of the judges and the court; Mandinka in Badibu', '法官与宫廷之沃洛夫语；巴迪布之曼丁卡语'), KHA: ('lang.kassonke', 'Kassonke', '卡松克语'),
        NIU: ('lang.mandinka', 'Mandinka', '曼丁卡语'), FUL: ('lang.fula', 'Pulaar, promoted by Alfa and Musa Molo (enwiki)', '阿尔法与穆萨·莫洛所推广之普拉尔语（英文维基）'),
        ADR: ('lang.hassaniya', 'Hassaniya Arabic', '哈桑尼亚阿拉伯语'), TAG_: ('lang.hassaniya', 'Hassaniya Arabic', '哈桑尼亚阿拉伯语'),
        LEB: ('lang.wolof', 'Lebu Wolof', '莱布沃洛夫语'), GWI: ('lang.dyula', 'Dyula', '迪尤拉语'), KAB: ('lang.mandinka', 'Malinke (Maninka) of the Touré', '杜尔家族之马林凯语（马宁卡语）'),
        MAS: ('lang.arabic', 'Arabic of the state; Fula of the Massina Fulani', '国家之阿拉伯语；马西纳富拉尼人之富拉语'), ZAB: ('lang.zarma', 'Zarma', '扎尔马语'),
        AGW: ('lang.gen', 'Gen (Mina)', '根语（米纳语）'), ADO: ('lang.yoruba', 'Yoruba (Awori)', '约鲁巴语（阿沃里方言）'), OTA: ('lang.yoruba', 'Yoruba (Awori)', '约鲁巴语（阿沃里方言）')}
ETH = {RIP: ('eth.fula', 'Maba\'s Fula (Denianke) house over Wolof, Serer and Mandinka subjects (enwiki)', '马巴之富拉（德尼安克）家族统治沃洛夫、塞雷尔与曼丁卡臣民（英文维基）'),
       KHA: ('eth.khassonke', 'the Khassonké, Fula by origin, mixed with Malinke and Soninke (enwiki)', '卡松克人，源出富拉人，与马林凯人及索宁凯人相融（英文维基）'),
       NIU: ('eth.mandinka', 'the Mandinka', '曼丁卡人'), FUL: ('eth.fula', 'the Fulbe Firdu, about 55% of the population (enwiki)', '菲尔杜富尔贝人，约占人口55%（英文维基）'),
       ADR: ('eth.arab', 'the Hassani Arabs (bidan) of the Awlad Yahya bin \'Uthman', '阿瓦拉德·叶海亚·本·奥斯曼之哈桑尼阿拉伯人（比丹）'),
       TAG_: ('eth.arab', 'the Idaw Aish, a warrior confederation of Berber origin, arabised (bidan)', '伊道艾什，柏柏尔起源、已阿拉伯化之武士联盟（比丹）'),
       LEB: ('eth.lebu', 'the Lebu', '莱布人'), GWI: ('eth.dyula', 'the Watara (Dyula) house with Bobo-Juula allies over Tiefo, Dafin and Bwa', '瓦塔拉（迪尤拉）家族联合博博-朱拉人统治蒂埃福、达芬与布瓦人'),
       KAB: ('eth.mandinka', 'the Malinke Touré over Senufo and other subjects', '马林凯杜尔家族统治塞努福等臣民'), MAS: ('eth.fula', 'the Futanke (Tukulor) of Umar Tall\'s house over the Massina Fulani and the Dogon', '乌马尔·塔勒家族之富坦克人（图库勒人）统治马西纳富拉尼人与多贡人'),
       ZAB: ('eth.zarma', 'the Zarma over the Gurunsi', '扎尔马人统治古伦西人'), AGW: ('eth.gen_mina', 'the Gen (Mina), with the Aguda returnees', '根人（米纳人），与阿古达归国者'),
       ADO: ('eth.yoruba', 'the Awori Yoruba', '阿沃里约鲁巴人'), OTA: ('eth.yoruba', 'the Awori Yoruba', '阿沃里约鲁巴人')}
REL = {RIP: ('rel.sunni_islam', 'official', 'Sunni Islam of the Tijaniyya, imposed on the conquered (enwiki)', '提加尼派逊尼伊斯兰教，强加于被征服者（英文维基）'),
       KHA: ('rel.african_traditional', 'official', 'Traditional religion; "only superficially Islamic" before the Umarian jihad (enwiki)', '传统宗教；乌马尔圣战前“仅浅表伊斯兰化”（英文维基）'),
       NIU: ('rel.mandinka_religion', 'official', 'Mandinka religion; Islam spreading in the 19th century (enwiki)', '曼丁卡宗教；19世纪伊斯兰教传播（英文维基）'),
       FUL: ('rel.sunni_islam', 'official', 'Islam, adopted by the Fula to win Futa Jallon\'s support (enwiki)', '伊斯兰教，富拉人为争取富塔贾隆之支持而皈依（英文维基）'),
       ADR: ('rel.sunni_islam', 'official', 'Sunni Islam (Maliki)', '逊尼伊斯兰教（马立克派）'), TAG_: ('rel.sunni_islam', 'official', 'Sunni Islam (Maliki)', '逊尼伊斯兰教（马立克派）'),
       LEB: ('rel.sunni_islam', 'official', 'Islam of the serigne and the marabouts; most Lebou still followed their own cults in 1790 (enwiki)', '塞林涅与马拉布之伊斯兰教；1790年时多数莱布人仍奉其固有信仰（英文维基）'),
       GWI: ('rel.african_traditional', 'majority', 'Traditional religions of the Bobo, Tiefo and Bwa; Islam of the Watara and Juula', '博博、蒂埃福与布瓦人之传统宗教；瓦塔拉家族与朱拉人之伊斯兰教'),
       KAB: ('rel.sunni_islam', 'official', 'Islam of the Touré and the Diabi of Samatiguila', '杜尔家族与萨马蒂吉拉迪亚比家族之伊斯兰教'),
       MAS: ('rel.sunni_islam', 'official', 'Sunni Islam of the Tijaniyya', '提加尼派逊尼伊斯兰教'), ZAB: ('rel.sunni_islam', 'official', 'Islam of the Zarma and their mallams (enwiki)', '扎尔马人及其马拉姆之伊斯兰教（英文维基）'),
       AGW: ('rel.vodun', 'official', 'Vodun; Afro-Brazilian Catholicism of the Aguda (Cambridge, History in Africa)', '伏都教；阿古达人之非洲-巴西天主教（剑桥《非洲史》）'),
       ADO: ('rel.yoruba_religion', 'official', 'Yoruba religion; the Oduduwa temple of Ado (enwiki)', '约鲁巴宗教；阿多之奥杜杜瓦神庙（英文维基）'),
       OTA: ('rel.yoruba_religion', 'official', 'Yoruba religion', '约鲁巴宗教')}
CAP = {RIP: [('place.nioro_du_rip', 'Nioro du Rip', '里普地区尼奥罗', None, None)],
       KHA: [('place.kouniakary', 'Kouniakary', '库尼亚卡里', None, 1796), ('place.medine', 'Médine (Dembaya)', '梅迪纳（登巴亚）', 1796, None)],
       NIU: [('place.essau', 'Essau, a royal town (the residence rotated with the reigning town)', '王城埃索（驻地随在位王城轮换）', None, None)],
       FUL: [('place.ndorna', 'Ndorna (from 1874)', '恩多尔纳（1874年起）', 1874, None)], ADR: [('place.atar', 'Atar', '阿塔尔', None, None)],
       TAG_: [('place.tidjikja', 'Tidjikja', '提吉克贾', None, None)], LEB: [('place.dakar', 'Ndakaaru (Dakar)', '恩达卡鲁（达喀尔）', None, None)],
       GWI: [('place.bobo_dioulasso', 'Bobo-Dioulasso (Sya)', '博博-迪乌拉索（西亚）', None, None)], KAB: [('place.odienne', 'Odienné', '奥迭内', None, None)],
       MAS: [('place.bandiagara', 'Bandiagara', '班迪亚加拉', None, None)], ZAB: [('place.tumu', 'Tumu', '图穆', None, 1886), ('place.sati', 'Sati', '萨蒂', 1886, None)],
       AGW: [('place.agoue', 'Agoué', '阿古埃', None, None)], ADO: [('place.ado_odo', 'Ado-Odo', '阿多-奥多', None, None)], OTA: [('place.ota', 'Ota', '奥塔', None, None)]}
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        s_, e_ = int(sp_['start']), int(sp_['end'])
        g_, gen, gzh = GOV[pid_]
        A(pid_, 'government_type', g_, '', s_, e_, gen, gzh, cert=PB)
        lv, len_, lzh = LANG[pid_]
        A(pid_, 'language', lv, 'official', s_, e_, len_, lzh, cert=CT)
        ev_, een, ezh = ETH[pid_]
        A(pid_, 'ethnic_group', ev_, 'ruling', s_, e_, een, ezh, cert=CT)
        rv, rr, ren, rzh = REL[pid_]
        A(pid_, 'religion', rv, rr, s_, e_, ren, rzh, cert=CT if rr == 'official' else PB)
        for cap, cen, czh, cs, ce in CAP[pid_]:
            A(pid_, 'capital', cap, 'seat', cs or s_, ce or e_, cen, czh, cert=CT if pid_ not in (NIU, ZAB) else PB)
A(RIP, 'language', 'lang.mandinka', 'major', 1861, 1887, 'Mandinka of Badibu, who "resented being ruled by Wolof judges" (enwiki; rough estimate)', '巴迪布之曼丁卡语，其民“不满受沃洛夫法官统治”（英文维基；粗略估计）', cert=DI, primary=F)
A(GWI, 'religion', 'rel.sunni_islam', 'minor', 1740, 1897, 'Islam of the Watara and the Juula traders (rough estimate)', '瓦塔拉家族与朱拉商人之伊斯兰教（粗略估计）', cert=DI, primary=F)
A(ZAB, 'religion', 'rel.african_traditional', 'majority', 1870, 1897, 'Traditional religions of the Gurunsi (rough estimate)', '古伦西人之传统宗教（粗略估计）', cert=DI, primary=F)
A(KHA, 'religion', 'rel.sunni_islam', 'minor', 1681, 1855, 'Islam of the marabouts and, after 1854, of many leaders (enwiki; rough estimate)', '马拉布之伊斯兰教，1854年后诸多首领亦奉之（英文维基；粗略估计）', cert=DI, primary=F)
A(LEB, 'religion', 'rel.african_traditional', 'major', 1790, 1857, 'The Lebou cults of the tuur spirits and the ndëpp (frwiki; rough estimate)', '莱布人之图尔神灵崇拜与恩德普仪式（法文维基；粗略估计）', cert=DI, primary=F)
A(KAB, 'ethnic_group', 'eth.senufo', 'major', 1848, 1898, 'Senufo and other subject peoples, many enslaved (enwiki; rough estimate)', '塞努福等属民，多遭奴役（英文维基；粗略估计）', cert=DI, primary=F)

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (RIP, 'alternative', 'Badibu', '巴迪布', 1861, 1887, 'Also Baddibu, Badibou; renamed Rip by Maba (frwiki)', '亦作巴迪布、巴迪布乌；马巴改名里普（法文维基）'),
        (KHA, 'alternative', 'Xaaso', '哈索', 1681, 1855, 'Also Khasso Confederation in French usage (enwiki; WorldStatesmen)', '法国人亦称卡索联盟（英文维基；WorldStatesmen）'),
        (NIU, 'alternative', 'Barra', '巴拉', 1686, 1897, 'The European name from the 17th century to the 1890s (enwiki)', '17世纪至1890年代之欧洲名称（英文维基）'),
        (FUL, 'alternative', 'Fuladugu', '富拉杜古', 1867, 1903, 'Also Fouladou, Fouladougou (enwiki)', '亦作富拉杜、富拉杜古（英文维基）'),
        (ADR, 'alternative', 'Kel Adrar', '凯勒阿德拉尔', 1740, 1909, 'The Adrar confederation (WorldStatesmen)', '阿德拉尔联盟（WorldStatesmen）'),
        (TAG_, 'alternative', 'Idaw Aish', '伊道艾什', 1730, 1905, 'Also Idaw \'Ish, Ida Ou Aïch; Taganit (WorldStatesmen)', '亦作伊道伊什、伊达乌艾什；塔加尼特（WorldStatesmen）'),
        (LEB, 'alternative', 'Republic of Ndakaaru', '恩达卡鲁共和国', 1790, 1857, 'The "Lebou Theocratic Republic" of French usage (enwiki "Lebu people")', '法国人所称“莱布神权共和国”（英文维基《莱布人》）'),
        (GWI, 'alternative', 'Gouiriko', '古伊里科', 1740, 1897, 'Also Masaya Gwiriko, Gbirinko (enwiki)', '亦作马萨亚圭里科、格比林科（英文维基）'),
        (KAB, 'alternative', 'Kabasarana', '卡巴萨拉纳', 1848, 1898, 'WorldStatesmen\'s name; also Kabadugu', 'WorldStatesmen之称；亦作卡巴杜古'),
        (MAS, 'alternative', 'Tukulor Massina', '图库勒马西纳', 1864, 1891, 'The Masina part of the Tijaniyya Jihad state (WorldStatesmen)', '提加尼派圣战国家之马西纳部分（WorldStatesmen）'),
        (ZAB, 'alternative', 'Gurunsi', '古伦西', 1870, 1897, 'WorldStatesmen\'s heading; also Zaberma, Zerma (enwiki)', 'WorldStatesmen之标题；亦作扎贝尔马、泽尔马（英文维基）'),
        (AGW, 'alternative', 'Agoué', '阿古埃', 1821, 1895, 'The town\'s name (French spelling); Agwe in WorldStatesmen and enwiki', '城名（法文拼法）；WorldStatesmen与英文维基作阿圭'),
        (ADO, 'alternative', 'Ado-Odo', '阿多-奥多', 1680, 1863, 'Also Ado-Awori, Ado-Oodu\'a (enwiki)', '亦作阿多-阿沃里、阿多-奥杜阿（英文维基）'),
        (OTA, 'alternative', 'Otta', '奥塔', 1621, 1842, 'Also Sango-Ota in modern usage (enwiki)', '今亦称桑戈-奥塔（英文维基）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer for any of them
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh):
    return (a, ay, 'estimate', W, DI, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', W, DI, pen, pzh)
SAH = ('the Senegambian savanna, about 10–20 per km²; no published figure', '塞内冈比亚稀树草原，每平方公里约10—20人；无公开数字')
DES = ('nomadic tribes and oases, under 1 per km²; no published figure', '游牧部落与绿洲，每平方公里不足1人；无公开数字')
VOL = ('the Volta savanna, about 5–15 per km²; no published figure', '沃尔特河稀树草原，每平方公里约5—15人；无公开数字')
COA = ('a coastal town and its villages; no published figure', '沿海城镇及其村落；无公开数字')
MEAS = {
    RIP: [E(6, 1864, 'Badibu with most of Saloum at the height of Maba\'s conquests', '马巴征服鼎盛时之巴迪布及萨卢姆大部', 0.15, 1864, *SAH),
          E(3, 1875, 'the Rip around Nioro', '尼奥罗一带之里普', 0.07, 1875, *SAH)],
    KHA: [E(12, 1700, 'both banks of the upper Senegal from Kayes to Bafoulabé, a strip up to 60 km wide (enwiki)', '自卡伊至巴富拉贝之塞内加尔河上游两岸，宽至60公里之狭长地带（英文维基）', 0.1, 1700, *SAH),
          E(12, 1760, 'Khasso at its height', '鼎盛时之卡索', 0.1, 1760, *SAH),
          E(4, 1830, 'Dembaya and its allies around Médine', '梅迪纳周围之登巴亚及其盟邦', 0.04, 1830, 'about half of the Khassonké were slaves (enwiki); no published figure', '卡松克人约半数为奴隶（英文维基）；无公开数字')],
    NIU: [E(2.5, 1720, 'the north bank for about 60 km along the river (enwiki)', '沿河约60公里之北岸（英文维基）', 0.04, 1720, *SAH),
          E(3, 1790, 'Niumi with Niumi Bato and Jokadu', '含纽米巴托与乔卡杜之纽米', 0.05, 1790, *SAH),
          E(2.5, 1840, 'Niumi less the Ceded Mile', '除割让一英里外之纽米', 0.04, 1840, *SAH),
          E(2, 1880, 'Niumi before the partition', '瓜分前之纽米', 0.035, 1880, *SAH)],
    FUL: [E(15, 1875, 'the five provinces between the Gambia and the upper Casamance', '冈比亚河与卡萨芒斯河上游之间五省', 0.12, 1875, *SAH),
          E(20, 1895, 'Fuladu with Niani and Kantora', '含尼亚尼与坎托拉之富拉杜', 0.15, 1895, 'Legrand\'s 55,000 for Kantora, Tomani and Jimara alone (JAH, 1912 figure)', '仅坎托拉、托马尼与吉马拉即有勒格朗所估5.5万（《非洲史杂志》，1912年数字）')],
    ADR: [E(50, 1780, 'the Adrar plateau and its oases', '阿德拉尔高原及其绿洲', 0.03, 1780, *DES),
          E(60, 1850, 'the Adrar plateau and its pastures', '阿德拉尔高原及其牧场', 0.035, 1850, *DES),
          E(60, 1890, 'the Adrar plateau and its pastures', '阿德拉尔高原及其牧场', 0.035, 1890, *DES)],
    TAG_: [E(40, 1780, 'the Tagant plateau and the Assaba', '塔甘特高原与阿萨巴', 0.03, 1780, *DES),
           E(40, 1860, 'the Tagant plateau', '塔甘特高原', 0.03, 1860, *DES)],
    LEB: [E(0.5, 1800, 'the Cap-Vert peninsula within the walls from Yoff to Hann', '自约夫至汉之城墙以内之佛得角半岛', 0.01, 1800, *COA),
          E(0.5, 1840, 'the Cap-Vert peninsula', '佛得角半岛', 0.012, 1840, *COA)],
    GWI: [E(15, 1780, 'the bend of the Mouhoun around Bobo-Dioulasso', '博博-迪乌拉索周围之穆洪河湾', 0.12, 1780, *VOL),
          E(15, 1825, 'Gwiriko at its height', '鼎盛时之圭里科', 0.12, 1825, *VOL),
          E(8, 1860, 'Gwiriko after the collapse of 1839', '1839年崩溃后之圭里科', 0.07, 1860, *VOL),
          E(5, 1890, 'the Bobo-Dioulasso country', '博博-迪乌拉索地区', 0.05, 1890, *VOL)],
    KAB: [E(8, 1865, 'Odienné, Folon and Bodougou', '奥迭内、福隆与博杜古', 0.03, 1865, 'Le Campion\'s 19,000 in 1898 (enwiki), more before the wars', '勒康皮翁1898年之1.9万（英文维基），战前较多'),
          E(8, 1890, 'Kabadougou with Samori\'s allies', '萨摩里盟邦时之卡巴杜古', 0.025, 1890, 'Le Campion\'s 19,000 in 1898 (enwiki)', '勒康皮翁1898年之1.9万（英文维基）')],
    MAS: [E(60, 1875, 'Massina and the Dogon country from Bandiagara', '自班迪亚加拉统治之马西纳与多贡地区', 0.5, 1875, 'the inner Niger delta and the Bandiagara plateau; no published figure', '尼日尔河内三角洲与班迪亚加拉高原；无公开数字'),
          E(50, 1889, 'Massina under Muniru', '穆尼鲁时之马西纳', 0.45, 1889, 'the inner Niger delta and the Bandiagara plateau; no published figure', '尼日尔河内三角洲与班迪亚加拉高原；无公开数字')],
    ZAB: [E(15, 1878, 'the Gurunsi country around Tumu', '图穆周围之古伦西地区', 0.1, 1878, *VOL),
          E(25, 1890, 'the Gurunsi country with the raids into Wala and Dagarti', '含劫掠瓦拉与达加尔蒂之古伦西地区', 0.15, 1890, *VOL)],
    AGW: [E(0.3, 1840, 'Agoué and its lagoon villages', '阿古埃及其潟湖村落', 0.006, 1840, *COA),
          E(0.3, 1875, 'Agoué and its lagoon villages', '阿古埃及其潟湖村落', 0.008, 1875, 'Bouche stayed there in 1874–1875; no published figure', '布歇于1874—1875年居此；无公开数字')],
    ADO: [E(1, 1750, 'Ado and its Awori villages', '阿多及其阿沃里村落', 0.02, 1750, 'a Yoruba forest town and its farms; no published figure', '约鲁巴森林城镇及其农地；无公开数字'),
          E(1, 1840, 'Ado and its villages', '阿多及其村落', 0.025, 1840, 'a Yoruba forest town and its farms; no published figure', '约鲁巴森林城镇及其农地；无公开数字')],
    OTA: [E(0.8, 1650, 'Ota and its Awori villages', '奥塔及其阿沃里村落', 0.01, 1650, 'a Yoruba forest town and its farms; no published figure', '约鲁巴森林城镇及其农地；无公开数字'),
          E(1, 1750, 'Ota and its villages', '奥塔及其村落', 0.015, 1750, 'a Yoruba forest town and its farms; no published figure', '约鲁巴森林城镇及其农地；无公开数字'),
          E(1, 1820, 'Ota and its villages', '奥塔及其村落', 0.02, 1820, 'a Yoruba forest town and its farms; no published figure', '约鲁巴森林城镇及其农地；无公开数字')]}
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

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=EX, end_precision=EX)
# existing events linked to the new polities
d.link_event('E06517', RIP, 'party', ST_, source=RIP_SRC, note_en='Maba\'s jihad began with the conquest of Badibu (1861)', note_zh='马巴之圣战始于征服巴迪布（1861年）')
d.link_event('E06519', RIP, 'party', PH_, source=RIP_SRC, note_en='Maba killed; his brother Mamour Ndari led the Rip', note_zh='马巴战死；其弟马穆尔·恩达里率领里普')
d.link_event('E06538', FUL, 'party', ST_, source=FUL_SRC, note_en='Alfa Molo\'s victory at Kansala founded Fuladu', note_zh='阿尔法·莫洛于坎萨拉之胜利奠定富拉杜')
ev('French recognition of Maba as almamy', '法国承认马巴为阿尔马米', 'evt.treaty', 1864, 1864, [(RIP, 'party', '')],
   'In October 1864 the French recognised Maba Diakhou Bâ as almamy of Baddibu and Saloum (enwiki "Maba Diakhou Bâ").',
   '1864年10月法国承认马巴·迪亚胡·巴为巴迪布与萨卢姆之阿尔马米（英文维基《马巴·迪亚胡·巴》）。', RIP_SRC, start_month='10', **XEX)
ev('Battle of Pathé Badiane', '帕泰巴迪亚讷之战', 'evt.battle', 1865, 1865, [(RIP, 'party', '')],
   'On 30 November 1865 the marabout forces led by Lat Dior drove Governor Pinet-Laprade\'s column of 1,600 regulars and allies back towards Kaolack outside Nioro (enwiki "Maba Diakhou Bâ").',
   '1865年11月30日，拉特·迪奥所率马拉布军于尼奥罗城外将总督皮内-拉普拉德所率1600名正规军及盟军之纵队逐回考拉克（英文维基《马巴·迪亚胡·巴》）。', RIP_SRC, start_month='11', start_day='30', **XEX)
ev('Saer Maty Bâ\'s surrender to the British', '萨埃尔·马蒂·巴向英国人投降', 'evt.annexation', 1887, 1887, [(RIP, 'affected', EN_)],
   'Defeated after attacking the Buur Saloum and taking Kahone, Saer Maty Bâ fled to the Gambia and surrendered to the British on 11 May 1887; the French took over his towns and installed local rulers (The Standard), and the Rip came under the French protectorate (1887).',
   '萨埃尔·马蒂·巴攻萨卢姆王、取卡奥内后败退，逃往冈比亚，1887年5月11日向英国人投降；法国接管其诸城并立地方首领（《旗帜报》），里普归法国保护（1887年）。', RIP_SRC, start_month='5', start_day='11', **XEX)
ev('Battle of Toumbifara', '图姆比法拉之战', 'evt.independence', 1681, 1681, [(KHA, 'party', ST_)],
   'The Fula of Khasso, oppressed by their Malinke and Soninke hosts, revolted under Yamadou Hawa and won their independence at Toumbifara near Bafoulabé (1681); they elected his son Séga Doua as the first fankamala (enwiki "Khasso").',
   '受马林凯与索宁凯东道主压迫之卡索富拉人在亚马杜·哈瓦率领下起事，于巴富拉贝附近之图姆比法拉赢得独立（1681年）；推其子塞加·杜阿为首任凡卡马拉（英文维基《卡索》）。', KHA_SRC)
ev('Khasso civil war and partition', '卡索内战与分裂', 'evt.civil_war', 1796, 1800, [(KHA, 'affected', PH_)],
   'On Demba Séga\'s death (1796) Khasso fell into civil war; Kaarta sacked Kouniakary (c. 1800) and the kingdom broke into five states, Dembaya at Médine the strongest (enwiki "Khasso", "Kouniakary").',
   '登巴·塞加卒（1796年）后卡索陷入内战；卡尔塔掠库尼亚卡里（约1800年），王国裂为五国，以梅迪纳之登巴亚最强（英文维基《卡索》《库尼亚卡里》）。', KHA_SRC)
ev('French protectorate over the Khasso Confederation', '法国保护卡索联盟', 'evt.annexation', 1855, 1855, [(KHA, 'affected', EN_)],
   'In September 1855 Governor Faidherbe built a fort at Médine, capital of Dembaya, with the authorisation of Hawa Demba Diallo, and extended French protection over the "Khasso Confederation" (enwiki "Khasso", "Médine, Mali").',
   '1855年9月，费德尔布总督经哈瓦·登巴·迪亚洛许可于登巴亚之都梅迪纳建堡，并对“卡索联盟”实行法国保护（英文维基《卡索》《梅迪纳（马里）》）。', KHA_SRC, start_month='9', **XEX)
ev('Cession of the Ceded Mile', '割让一英里', 'evt.treaty', 1826, 1826, [(NIU, 'party', '')],
   'Under the threat of HMS Maidstone, Burungai Sonko of Niumi signed a treaty (9 June 1826) ceding a strip one mile wide along the north bank to the British, who built Fort Bullen at Barra Point, for 400 dollars a year (enwiki "Kingdom of Niumi").',
   '在英舰“梅德斯通”号威胁下，纽米之布伦盖·松科签约（1826年6月9日），将北岸宽一英里之地带割让英国，英国于巴拉角建布伦堡，每年付400元（英文维基《纽米王国》）。', NIU_SRC, start_month='6', start_day='9', **XEX)
ev('Barra War', '巴拉战争', 'evt.war', 1831, 1832, [(NIU, 'party', '')],
   'In August 1831 a clash at Fort Bullen became a battle in which the British evacuated the fort; reinforced from Gorée and Sierra Leone they retook it in November, and in January 1832 the mansa signed a peace confirming the cession (enwiki "Kingdom of Niumi").',
   '1831年8月布伦堡之冲突演为战斗，英国人弃堡；得戈雷与塞拉利昂援军后于11月收复，1832年1月曼萨签订和约确认割让（英文维基《纽米王国》）。', NIU_SRC, **XEX)
ev('Marabout invasion of Niumi', '马拉布入侵纽米', 'evt.invasion', 1862, 1866, [(NIU, 'affected', PH_), (RIP, 'party', '')],
   'Maba\'s captain Amer Faal overran Jokadu and Niumi (1862); the mansa took refuge in Bathurst while Essau held out, and Governor D\'Arcy arranged truces (February 1863) and joined Niumi\'s forces against Faal at Tubab Kolong (July 1866) (enwiki "Kingdom of Niumi").',
   '马巴部将阿梅尔·法尔蹂躏乔卡杜与纽米（1862年）；曼萨避居巴瑟斯特，埃索坚守，达西总督调停休战（1863年2月），并与纽米军共讨法尔于图巴布科隆（1866年7月）（英文维基《纽米王国》）。', X2(NIU_SRC, RIP_SRC), **XEX)
ev('British protectorate over Niumi', '英国保护纽米', 'evt.annexation', 1897, 1897, [(NIU, 'affected', EN_)],
   'Having lost his northern lands to France in the partition (1889–1893), Mansa Maranta asked the British for protection (1896), which was granted in January 1897; he became the first head chief of the former kingdom (enwiki "Kingdom of Niumi").',
   '瓜分中北部土地归法（1889—1893年）后，曼萨马兰塔请求英国保护（1896年），1897年1月获准；其成为原王国首任首席酋长（英文维基《纽米王国》）。', NIU_SRC, start_month='1', **XEX)
ev('Fuladu protectorate treaty', '富拉杜保护条约', 'evt.treaty', 1883, 1883, [(FUL, 'party', '')],
   'Seeking support against his uncle Bakari Demba and his brother Dikori, Musa Molo signed a treaty of protectorate with France in November 1883 and with French help took effective control of the kingdom (SenePlus after M. M. Sow; enwiki "Mussa Moloh").',
   '为对抗其叔巴卡里·登巴与其兄迪科里，穆萨·莫洛于1883年11月与法国订保护条约，借法国之助取得王国实际控制（SenePlus据索；英文维基《穆萨·莫洛》）。', FUL_SRC, start_month='11', **XEX)
ev('Musa Molo\'s flight to the Gambia', '穆萨·莫洛迁往冈比亚', 'evt.annexation', 1903, 1903, [(FUL, 'affected', EN_)],
   'In May 1903 the French attempted to bring Musa Molo to heel; rather than submit, he led about 3,000 people into the British part of Fuladu, and Fuladu ceased to exist as an independent power (enwiki "Fuladu").',
   '1903年5月法国欲迫穆萨·莫洛就范；其不肯屈服，率约3000人迁入英属富拉杜，富拉杜作为独立势力不复存在（英文维基《富拉杜》）。', FUL_SRC, start_month='5', **XEX)
ev('French conquest of the Adrar', '法国征服阿德拉尔', 'evt.invasion', 1908, 1909, [(ADR, 'affected', EN_)],
   'Colonel Gouraud captured Atar (1908) and received the submission of the Adrar peoples the following year; French protectorate 9 January 1909 (enwiki "Colonial Mauritania"; WorldStatesmen).',
   '古罗上校攻取阿塔尔（1908年），次年接受阿德拉尔诸部归顺；1909年1月9日法国保护（英文维基《殖民时期毛里塔尼亚》；WorldStatesmen）。', ADR_SRC, **XEX)
ev('Succession crisis in the Adrar', '阿德拉尔继承危机', 'evt.succession', 1861, 1871, [(ADR, 'affected', PH_)],
   'After Ahmad \'Ayda\'s death (1861) his son M\'Hammed was murdered at the instigation of two of his brothers, \'Uthman and Muhammad, who later died in ambushes; M\'Hammed\'s son Ahmad succeeded in 1871–1872 (Bonte; WorldStatesmen).',
   '艾哈迈德·艾达卒（1861年）后，其子姆哈迈德为其两弟奥斯曼与穆罕默德所谋杀，二人后死于伏击；姆哈迈德之子艾哈迈德于1871—1872年继位（邦特；WorldStatesmen）。', ADR_SRC, **XEX)
ev('French occupation of Tagant', '法国占领塔甘特', 'evt.invasion', 1905, 1905, [(TAG_, 'affected', EN_)],
   'Coppolani\'s column occupied Tagant to march on the Adrar; Emir Bakkar was killed (1 April 1905) and Coppolani himself was killed at Tidjikja (12 March 1905) (WorldStatesmen; REIM; enwiki "Colonial Mauritania").',
   '科波拉尼纵队占领塔甘特以进军阿德拉尔；埃米尔巴卡尔被杀（1905年4月1日），科波拉尼本人于提吉克贾被杀（1905年3月12日）（WorldStatesmen；REIM；英文维基《殖民时期毛里塔尼亚》）。', TAG_SRC, **XEX)
ev('Split of the Idaw Aish dynasty', '伊道艾什王朝分裂', 'evt.succession', 1820, 1820, [(TAG_, 'affected', PH_)],
   'On the death of Muhammad al-Bakr (1820) the Idaw Aish dynasty divided into the Abakak and Shratit lineages, which shared the emirate (WorldStatesmen; History Files).',
   '穆罕默德·巴克尔卒（1820年）后，伊道艾什王朝分为阿巴卡克与施拉提特两支，共治埃米尔国（WorldStatesmen；History Files）。', TAG_SRC)
ev('Lebou declaration of independence', '莱布宣布独立', 'evt.independence', 1790, 1790, [(LEB, 'party', ST_), (CAY, 'affected', '')],
   'In 1790 Dial Diop led the Lebou and the marabouts who had fled Cayor after the rising against the damel to declare independence; they built laterite walls across the peninsula from Yoff to Hann and repulsed the damel\'s army (enwiki "Lebu people", "Dakar").',
   '1790年迪亚尔·迪奥普率莱布人与反达梅尔失败后自卡约尔出奔之马拉布宣布独立；筑红土城墙横贯半岛自约夫至汉，击退达梅尔之军（英文维基《莱布人》《达喀尔》）。', LEB_SRC)
ev('Cayor\'s recognition of the Lebou republic', '卡约尔承认莱布共和国', 'evt.treaty', 1812, 1812, [(LEB, 'party', PH_), (CAY, 'party', '')],
   'After some twenty years of war the damel Birahima Fatma Thioub Fall made peace with the people of Dakar and recognised their independence (1812) (enwiki "Lebu people"; frwiki "Dial Diop").',
   '经约二十年战争，达梅尔比拉希马·法特玛·乔布·法尔与达喀尔人媾和并承认其独立（1812年）（英文维基《莱布人》；法文维基《迪亚尔·迪奥普》）。', LEB_SRC, **XEX)
ev('French occupation of Dakar', '法国占领达喀尔', 'evt.annexation', 1857, 1857, [(LEB, 'affected', EN_)],
   'In 1857 the French established a military post at Ndakaaru, which they called Dakar, and annexed the Lebou republic, whose institutions continued to function nominally (enwiki "Dakar").',
   '1857年法国于恩达卡鲁设军事哨所，称之为达喀尔，并兼并莱布共和国，其制度名义上继续运作（英文维基《达喀尔》）。', LEB_SRC, **XEX)
ev('Famagan\'s break with Kong', '法马甘与孔格决裂', 'evt.independence', 1740, 1740, [(GWI, 'party', ST_), (KON, 'affected', '')],
   'At Seku Watara\'s death (c. 1740) his brother Famagan refused allegiance to Seku\'s sons and seized the Tiefo, Dafin and Bwamu lands, allying with the Bobo-Juula (enwiki "Gwiriko").',
   '塞古·瓦塔拉卒（约1740年）后，其弟法马甘拒绝效忠塞古诸子，夺取蒂埃福、达芬与布瓦穆地区，与博博-朱拉人结盟（英文维基《圭里科》）。', GWI_SRC)
ev('Collapse of Gwiriko', '圭里科崩溃', 'evt.civil_war', 1839, 1839, [(GWI, 'affected', PH_)],
   'After Dyori Watara\'s death (1839) the state collapsed and the Tiefo, Bobo Joola, Bolon and other peoples became independent; Bako Moru stemmed the collapse by allying with the Tiefo and Bobo Joola (enwiki "Gwiriko").',
   '迪奥里·瓦塔拉卒（1839年）后国家崩溃，蒂埃福、博博朱拉、博隆等族独立；巴科·莫鲁联合蒂埃福与博博朱拉人遏止崩溃（英文维基《圭里科》）。', GWI_SRC, **XEX)
ev('French replacement of Tieba of Gwiriko', '法国撤换圭里科之蒂埃巴', 'evt.annexation', 1897, 1897, [(GWI, 'affected', EN_)],
   'In 1897 the French installed Pintieba Watara in place of Tieba after Pintieba made a deal with Commandant Caudrelier; the kingdom\'s influence quickly waned (enwiki "Gwiriko").',
   '1897年平蒂埃巴·瓦塔拉与考德利耶少校达成协议后，法国以之取代蒂埃巴；王国影响迅速衰退（英文维基《圭里科》）。', GWI_SRC, **XEX)
ev('Vakaba Touré\'s conquest of Nafana', '瓦卡巴·杜尔征服纳法纳', 'evt.invasion', 1848, 1848, [(KAB, 'party', ST_)],
   'Vakaba Touré and his cousin Vasanissi turned Mori Wali Cisse\'s army against the Diarrasouba kingdom of Nafana, drove out its kings and made Odienné the capital of Kabadougou (1848) (enwiki "Kabadougou Kingdom"; frwiki "Vakaba Touré").',
   '瓦卡巴·杜尔与其表弟瓦萨尼西率莫里·瓦利·西塞之军攻迪亚拉苏巴纳法纳王国，逐其诸王，以奥迭内为卡巴杜古之都（1848年）（英文维基《卡巴杜古王国》；法文维基《瓦卡巴·杜尔》）。', KAB_SRC)
ev('Alliance of Kabadougou and Samori', '卡巴杜古与萨摩里结盟', 'evt.treaty', 1881, 1881, [(KAB, 'party', PH_), (SAM, 'party', '')],
   'In July 1881 Samori Ture came to Odienné with an alliance proposal; Magbe Madou accepted and married Samori\'s daughter Soronasi. Kabadougou was a periphery state of the alliance but retained its independence (enwiki "Kabadougou Kingdom").',
   '1881年7月萨摩里·杜尔至奥迭内提议结盟；马格贝·马杜接受并娶萨摩里之女索罗娜西。卡巴杜古为联盟之边缘国家，然保有其独立（英文维基《卡巴杜古王国》）。', X2(KAB_SRC, ';'.join((W, NUN))), start_month='7', **XEX)
ev('French post at Odienné', '法国奥迭内哨所', 'evt.annexation', 1897, 1898, [(KAB, 'affected', EN_)],
   'Overriding Moriba Touré\'s refusals, Commandant Bertin ordered a post at Odienné, built on 29 December 1897 under Lieutenant Woeffel; Captain Conrard took command on 28 January 1898 (enwiki "Kabadougou Kingdom").',
   '贝尔坦少校不顾莫里巴·杜尔之拒绝，下令于奥迭内设哨所，1897年12月29日由沃埃费尔中尉建成；1898年1月28日康拉德上尉接任指挥（英文维基《卡巴杜古王国》）。', KAB_SRC, **XEX)
ev('Tijani Tall\'s reconquest of Massina', '提贾尼·塔勒收复马西纳', 'evt.war', 1864, 1864, [(MAS, 'party', ST_), (TUK, 'party', '')],
   'After Umar Tall\'s death near Bandiagara (February 1864) his nephew Tijani, who had raised an army among the Dogon, defeated Ba Lobbo\'s alliance and retook all Massina, making Bandiagara his capital (enwiki "Tidiani Tall").',
   '乌马尔·塔勒卒于班迪亚加拉附近（1864年2月）后，其侄提贾尼于多贡人中募军，击败巴·洛博联军，收复全部马西纳，以班迪亚加拉为都（英文维基《提迪亚尼·塔勒》）。', MAS_SRC, **XEX)
ev('Ahmadu Tall\'s takeover of Massina', '阿赫马杜·塔勒接管马西纳', 'evt.succession', 1891, 1891, [(MAS, 'affected', EN_), (TUK, 'party', '')],
   'Driven from Ségou (1890) and Nioro (1891) by Archinard, Ahmadu Tall withdrew to Massina and superseded Muniru, ruling from Bandiagara until the French took it (29 April 1893) (WorldStatesmen; enwiki "Tidiani Tall").',
   '阿赫马杜·塔勒为阿希纳尔逐出塞古（1890年）与尼奥罗（1891年），退至马西纳取代穆尼鲁，于班迪亚加拉统治至法国攻取（1893年4月29日）（WorldStatesmen；英文维基《提迪亚尼·塔勒》）。', MAS_SRC, **XEX)
ev('Zarma break with Dagbon', '扎尔马人与达贡决裂', 'evt.independence', 1870, 1870, [(ZAB, 'party', ST_), ('P02271', 'affected', '')],
   'The Zarma horse traders and mercenaries in Dagbon\'s wars, at odds with the Ya Naa over debts and property, broke with Dagbon when Savelugu was sent to "bring back" the Zarma from the Gurunsi country, violating an oath sworn on the Qur\'an; they made the Gurunsi lands their own (enwiki "Zabarma Emirate"; WorldStatesmen: "c.1870 Zerma horse traders from Niger conquer the Gurunsi country").',
   '于达贡战争中充当马商与雇佣兵之扎尔马人，因债务与财产与亚纳不和，萨韦卢古奉命自古伦西地区“带回”扎尔马人，违背以《古兰经》所立之誓，遂与达贡决裂，据古伦西之地为己有（英文维基《扎巴尔马埃米尔国》；WorldStatesmen：“约1870年来自尼日尔之泽尔马马商征服古伦西地区”）。', ZAB_SRC)
ev('Battle of Nasa', '纳萨之战', 'evt.battle', 1890, 1890, [(ZAB, 'party', '')],
   'In 1890 Babatu\'s 9,000 Zarma defeated the 12,000 warriors of King Bazori of Wala at Nasa, then again near Wa, which he occupied as his headquarters before raiding Dagarti (enwiki "Zabarma Emirate").',
   '1890年巴巴图之9000扎尔马军于纳萨击败瓦拉国王巴佐里之12000战士，复于瓦附近再胜，占瓦为大本营，继而劫掠达加尔蒂（英文维基《扎巴尔马埃米尔国》）。', ZAB_SRC, **XEX)
ev('French occupation of the Gurunsi country', '法国占领古伦西地区', 'evt.invasion', 1896, 1897, [(ZAB, 'affected', EN_)],
   'The French occupied the Gurunsi country in 1896–1897 and broke Babatu\'s power; the territory was divided between France and Britain in 1899 (WorldStatesmen "Gurunsi").',
   '法国于1896—1897年占领古伦西地区，摧毁巴巴图之势力；其地于1899年由法英瓜分（WorldStatesmen“古伦西”）。', ZAB_SRC, **XEX)
ev('Foundation of Agoué', '阿古埃之建立', 'evt.civil_war', 1821, 1823, [(AGW, 'party', ST_), (GLI, 'affected', '')],
   'A civil war at Little Popo, incited against the chief Comlagan, put the Lawson party at the head of the town; Comlagan and his followers established themselves at Agoué and founded a small state (Bouche, 1885, dating it 1821; contemporary reports put the war in 1823) (Strickrodt, ch. 5).',
   '小波波爆发反首领科姆拉甘之内战，劳森派掌控该城；科姆拉甘及其追随者定居阿古埃并建一小国（布歇1885年作1821年；同时代报道作1823年）（施特里克罗特，第5章）。', AGW_SRC)
ev('French annexation of Agoué', '法国兼并阿古埃', 'evt.annexation', 1895, 1895, [(AGW, 'affected', EN_)],
   'France annexed the state of Agwe in 1895 (WorldStatesmen; enwiki "Kingdom of Agwe": French protectorate 1895, German over its eastern part 1896); a chieftaincy was reconstituted under French and German authority in 1901.',
   '法国于1895年兼并阿圭国（WorldStatesmen；英文维基《阿圭王国》：1895年法国保护，1896年德国保护其东部）；1901年于法德治下恢复酋长职位。', AGW_SRC)
ev('Egba war on Ado', '埃格巴攻阿多', 'evt.war', 1844, 1844, [(ADO, 'party', ''), (EGB, 'party', '')],
   'Two years after their offensive against Ota, the Egba of Abeokuta attacked Ado under the Owu war general Gbalefa (1844), the Owu contingent fighting in the Makun, Ilobi and Ado-Odo wars of 1842–1845 (enwiki "Egba Ake", "Gbalefa Peninsula").',
   '埃格巴人攻奥塔两年后，阿贝奥库塔之埃格巴人在奥武战将格巴莱法率领下攻阿多（1844年），奥武分队参与1842—1845年之马昆、伊洛比与阿多-奥多诸战（英文维基《埃格巴阿凯》《格巴莱法半岛》）。', X2(ADO_SRC, ';'.join((W, NUN))), **XEX)
ev('British protectorate over Ado', '英国保护阿多', 'evt.annexation', 1863, 1863, [(ADO, 'affected', EN_)],
   'Ado became a British protectorate on 17 June 1863 (WorldStatesmen), during Glover\'s first months at Lagos, when he disputed with Porto-Novo and the French vice-consul over Ado and other lagoon towns (Glover papers, July–August 1863); the protection was renewed in August 1891.',
   '1863年6月17日阿多成为英国保护地（WorldStatesmen），时格洛弗初任拉各斯，正与波多诺伏及法国副领事就阿多等潟湖城镇相争（格洛弗文书，1863年7—8月）；1891年8月重订保护。', ADO_SRC, start_month='6', start_day='17', **XEX)
ev('Egba conquest of Ota', '埃格巴征服奥塔', 'evt.invasion', 1839, 1842, [(OTA, 'affected', EN_), (EGB, 'party', '')],
   'The Egba of Abeokuta waged war on Ota from 1839 and took it with its villages (1841–1842); Ota kept a semi-independent status under Abeokuta (enwiki "Egba Ake", "Ota, Ogun"; Daily Trust).',
   '阿贝奥库塔之埃格巴人自1839年起攻奥塔，取之及其村落（1841—1842年）；奥塔于阿贝奥库塔治下保有半独立地位（英文维基《埃格巴阿凯》《奥塔（奥贡州）》；《每日信报》）。', OTA_SRC, **XEX)

# ------------------------------------------------------------------ 10. records (exclusions.csv): X1301, X1303, X1304, X1308, X1310, X1311, X1313, X1315–X1318,
#                                     X1341, X1357 closed; X1302 `i4`, X1319 `i1` (D2 a), X1320 `i3`; the Khasso successor states recorded
XS = []
CLOSE = [
    ('X1301', RIP, 'The Rip decided (S313): added, 1861–1887 (W12)', '里普已定（S313）：增补为1861—1887年（W12）'),
    ('X1303', KHA, 'Khasso decided (S313 D1 a): added, c. 1681–1855, with Dembaya as its continuation; the other successor states recorded', '卡索已定（S313 D1 a）：增补为约1681—1855年，以登巴亚为其延续；其余继承国另行记录'),
    ('X1304', NIU, 'Niumi decided (S313): added, c. 1686–1897 (W12)', '纽米已定（S313）：增补为约1686—1897年（W12）'),
    ('X1308', FUL, 'Fuladu decided (S313 D4 a): added, 1867–1903 (W12)', '富拉杜已定（S313 D4 a）：增补为1867—1903年（W12）'),
    ('X1310', ADR, 'Adrar decided (S313): added, c. 1740–1909 (W12)', '阿德拉尔已定（S313）：增补为约1740—1909年（W12）'),
    ('X1311', TAG_, 'Tagant decided (S313): added, c. 1730–1905 (W12)', '塔甘特已定（S313）：增补为约1730—1905年（W12）'),
    ('X1313', LEB, 'The Lebou republic decided (S313): added, c. 1790–1857 (W12)', '莱布共和国已定（S313）：增补为约1790—1857年（W12）'),
    ('X1315', GWI, 'Gwiriko decided (S313): added, c. 1740–1897 (W12)', '圭里科已定（S313）：增补为约1740—1897年（W12）'),
    ('X1316', KAB, 'Kabadougou decided (S313): added, 1848–1898 (W12)', '卡巴杜古已定（S313）：增补为1848—1898年（W12）'),
    ('X1317', MAS, 'Tijani Tall\'s Massina decided (S313): added, 1864–1891 (W12)', '提贾尼·塔勒之马西纳已定（S313）：增补为1864—1891年（W12）'),
    ('X1318', ZAB, 'The Zabarma decided (S313): added, c. 1870–1897 (W12)', '扎巴尔马已定（S313）：增补为约1870—1897年（W12）'),
    ('X1341', AGW, 'Agwe decided at the G13 close (S313): added, c. 1821–1895 (W12)', '阿圭于G13收尾时已定（S313）：增补为约1821—1895年（W12）'),
    ('X1357', ADO, 'Ado-Odo and Ota decided at the G13 close (S313 D3 a): the Kingdom of Ado (c. 1680–1863) and the Kingdom of Ota (c. 1621–1842) added', '阿多-奥多与奥塔于G13收尾时已定（S313 D3 a）：增补阿多王国（约1680—1863年）与奥塔王国（约1621—1842年）')]
for xid, pid_, ren, rzh in CLOSE:
    d.delete_exclusion(xid, reason=ren, source=SRC[pid_])
    for r_ in d.t['retired_ids']:
        if r_['id'] == xid and not r_['reason_zh']:
            r_['reason_zh'] = rzh
            d._touch('retired_ids')
d.set_exclusion('X1302', source=';'.join((W, NSN)), reason='S313: decided at the G13 close (I4)', outcome='i4',
    reason_en='Tested on I4 and V1–V3 (S297 C007; S313): the Soninke Bacili tunkas, tributary to Mali to 1506 and nominally to the Denianke, the strongest state '
              'of the upper Senegal in the mid-17th century, with French forts from 1700; the two tunkas of Gooy and Kamera competed for the throne (1833–1841) and '
              'the French treated with each (1844); France annexed half of Gooy and protected the rest (1858). It passes I1–I3, but no dated succession of tunkas '
              'exists in the sources read (enwiki, WorldStatesmen, Chastanet\'s article not reachable, Bathily\'s Portes de l\'or offline): fails I4 as Namandirou '
              'and Kasa (X1300, X1307) (S313)',
    reason_zh='依I4与V1—V3检验（S297 C007；S313）：索宁凯巴西利家族之通卡，至1506年为马里之藩属，名义上臣属德尼安克，17世纪中叶为塞内加尔河上游最强之国，1700年起有法国堡垒；'
              '古伊与卡梅拉两通卡争位（1833—1841年），法国分别与之订约（1844年）；法国兼并古伊之半，余者受保护（1858年）。符合I1—I3，然所读资料（英文维基、WorldStatesmen；'
              '沙斯塔内之文无法读取，巴蒂利《黄金之门》不在线）中无通卡之纪年继承：如纳曼迪鲁与卡萨（X1300、X1307）不符I4（S313）')
d.set_exclusion('X1319', source=';'.join((W, NUN, NIW, 'worldstatesmen_sierra_leone_native')), reason='S313 D2 a: decided (I1)', outcome='i1',
    reason_en='Tested on I1 and I4 (S297 C049; S313 D2 a): the war chief Gbanya Lango (d. 1878) and his widow Madam Yoko united the fourteen Kpaa Mende chiefdoms by '
              'alliances and force, with a dated succession (WorldStatesmen: Gbenyei, Gbanya 185.–1878, Yoko 1878–1906). But Gbanya was imprisoned by the colony and '
              'flogged before his release on Yoko\'s appeal to Governor Rowe (1875), his wish that Yoko succeed him was referred to the governor, who acknowledged her '
              'as chief; she was recognised as queen of Senehun (1884) and supreme chief (1894), drew on the colony\'s Frontier Police against her rivals and was '
              '"feared because she could call on the British" (enwiki "Madam Yoko"; Encyclopaedia Africana). A client of the Sierra Leone colony, not de facto '
              'independent, before the protectorate of 1896 (S313)',
    reason_zh='依I1与I4检验（S297 C049；S313 D2 a）：战酋格班亚·兰戈（卒于1878年）及其遗孀约科夫人以结盟与武力统一十四个卡帕门德酋邦，有纪年继承（WorldStatesmen：格本耶伊，'
              '格班亚185.—1878年，约科1878—1906年）。然格班亚曾为殖民地所囚并受鞭刑，经约科向罗总督求情方获释（1875年）；其欲令约科继位之意须呈报总督，总督承认其为酋长；'
              '约科获承认为塞内洪女王（1884年）与最高酋长（1894年），借殖民地边境警察对付对手，“因能召来英国人而为人所惧”（英文维基《约科夫人》；《非洲百科全书》）。1896年保护地'
              '以前为塞拉利昂殖民地之附庸，非事实独立（S313）')
d.set_exclusion('X1320', source=';'.join((W, NUN, WML)), reason='S313: decided (I3)', outcome='i3',
    reason_en='Tested on I3 (S304; S313): WorldStatesmen lists faamas of Kaarta after 1854 (Diringa Mori 1854–1867, Bussei and others, undated) and of Ségou after '
              '1861 (Kege Mari from 13 April 1861 to Mari, 1887–1890), but the sources describe only resistance: "Tonjon warlords commanding remnants of the Bamana '
              'armies resisted in pockets, and raiding was endemic on all sides" (enwiki "Tukulor Empire"); Ségou "fell on March 10, 1861, marking the end of the '
              'Segou Empire" (enwiki "Ségou Empire"). No territory is shown held for about a year as a state of its own. The faamas restored at Ségou by the French '
              '(Mari Diarra, executed 29 May 1890; Bodian 1890–1893) ruled under the protectorate of 1887 (R3) (S313)',
    reason_zh='依I3检验（S304；S313）：WorldStatesmen列1854年后卡尔塔之法马（迪林加·莫里1854—1867年、布塞伊等，无年代）及1861年后塞古之法马（凯格·马里1861年4月13日起，至马里，'
              '1887—1890年），然资料仅述其抵抗：“统率班巴拉残军之通琼军阀据点抵抗，各方劫掠不断”（英文维基《图库勒帝国》）；塞古“于1861年3月10日陷落，塞古帝国告终”（英文维基《塞古帝国》）。'
              '无据显示其作为自立之国据有领土约一年。法国于塞古所复立之法马（马里·迪亚拉，1890年5月29日被处决；博迪安1890—1893年）受1887年保护地统治（R3）（S313）')
XS.append(d.add_exclusion(name_en='Khasso successor states after 1796 (Séro, Almamya, Diadiéya, Guimbaya)', name_zh='1796年后卡索之继承诸国（塞罗、阿尔马米亚、迪亚迪耶亚、金巴亚）',
    start=1796, end=1880, start_precision=EX, end_precision=EX, region_id='reg.west_africa', outcome='i4', related_polity_id=KHA,
    reason_en='Tested on I4 (S313 D1 a): after Demba Séga\'s death Khasso broke into five states built by a warrior aristocracy; Dembaya at Médine, the strongest, '
              'continues the Kingdom of Khasso (D1 a); Séro, Almamya (Silatiguiya), Diadiéya and Guimbaya are named without rulers or dates (enwiki "Khasso"); '
              'they submitted to Umar Tall (1854) and came under French protection (1855) and French Sudan (1880). No dated succession (S313)',
    reason_zh='依I4检验（S313 D1 a）：登巴·塞加卒后卡索裂为武士贵族所建五国；梅迪纳之登巴亚最强，延续卡索王国（D1 a）；塞罗、阿尔马米亚（西拉蒂吉亚）、迪亚迪耶亚与金巴亚仅有其名，'
              '无统治者与年代（英文维基《卡索》）；其归顺乌马尔·塔勒（1854年），受法国保护（1855年），并入法属苏丹（1880年）。无纪年继承（S313）',
    source=KHA_SRC))

# ------------------------------------------------------------------ 11. administrations (W10, the G13 close: the land of B1–B9b checked)
SOU = ('enwiki_g13_close_admin', 'English Wikipedia, "French Upper Volta", "Upper Senegal and Niger", "French Sudan" (read through the API in the built-in browser, S313)',
       'https://en.wikipedia.org/wiki/French_Upper_Volta',
       'The Volta lands were taken by French columns from 1896 (Ouagadougou, Bobo-Dioulasso, the Gurunsi country) and administered from the Sudan and, from 1904, '
       'within Upper Senegal and Niger, until the colony of Upper Volta was created (1 March 1919); it was dissolved on 5 September 1932 and divided between the '
       'Ivory Coast, French Sudan and Niger, and re-created on 4 September 1947.')
d.add_source(*SOU[:3], DATE, SOU[3])
AD = []
AD.append(d.add_administration(name_en='Volta lands under French Sudan and Upper Senegal and Niger (1896–1919)', name_zh='法属苏丹与上塞内加尔-尼日尔治下之沃尔特河地区（1896—1919年）',
    type='colony', start=1896, end=1919, admin_polity_ids=FRA3, present_day_codes='BFA', certainty=CT, source=SOU[0],
    note_en='W10 at the G13 close (S313): the land of Wogodogo, Yatenga, Gwiriko, the Gurunsi (Zabarma) and the Gurma states after the French conquest (1896–1897), '
            'administered as military territories of the Sudan and, from 1904, as part of Upper Senegal and Niger, until the colony of Upper Volta (1919, A0697)',
    note_zh='G13收尾之W10（S313）：瓦戈多戈、亚滕加、圭里科、古伦西（扎巴尔马）与古尔马诸国之地于法国征服（1896—1897年）后，作为苏丹之军事领地、1904年起作为上塞内加尔-尼日尔之一部'
            '管理，至上沃尔特殖民地（1919年，A0697）'))
AD.append(d.add_administration(name_en='Upper Volta partitioned (1932–1947)', name_zh='分治之上沃尔特（1932—1947年）',
    type='colony', start=1932, end=1947, admin_polity_ids=';'.join((FRA3, VICHY, FRA4)), present_day_codes='BFA', certainty=CT, source=SOU[0],
    note_en='W10 at the G13 close (S313): the colony of Upper Volta was dissolved on 5 September 1932 and its land divided between the Ivory Coast, French Sudan and '
            'Niger until its re-creation on 4 September 1947 (A0698); France (to 1940), Vichy (1940–1943) and France again (the Fourth Republic from 1946) administered it, as for A0692',
    note_zh='G13收尾之W10（S313）：上沃尔特殖民地于1932年9月5日撤销，其地分属科特迪瓦、法属苏丹与尼日尔，至1947年9月4日重建（A0698）；先后由法国（至1940年）、维希（1940—1943年）'
            '及其后之法国（1946年起第四共和国）管理，同A0692'))

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
NOC = L('no major campaigns recorded.', '无重大征战记载。')
SVT = g('C', 'Savanna crafts, iron and cloth.', '稀树草原工艺、铁器与布匹。')
DST = g('C', 'Camels, tents and imported guns.', '骆驼、帐篷与进口火器。')
COT = g('C', 'Canoes, salt and imported goods.', '独木舟、盐与进口货物。')
STR = g('C', 'Nobles, freemen, castes and slaves.', '贵族、自由民、种姓与奴隶。')
WSL = g('D', 'Wars, enslavement and refugees.', '战乱、奴役与难民。')
ISL = g('B', 'Islamic learning and Tijani networks.', '伊斯兰学术与提加尼派网络。')
TRB = g('C', 'Warrior tribes over zawaya and tributaries.', '武士部落统领扎瓦亚与纳贡者。')
YOR = g('C', 'Yoruba town religion and festivals.', '约鲁巴城镇宗教与节庆。')
RT = {
  RIP: [CC(g('C', 'Groundnuts, plunder and slaves.', '花生、掠夺与奴隶。'), g('A', 'Conquered Saloum; beat the French at Pathé Badiane.', '征服萨卢姆；于帕泰巴迪亚讷击败法军。'), ISL, SVT,
           g('B', 'An almamy over conquered kingdoms.', '统领被征服诸国之阿尔马米。'), WSL),
        CC(g('C', 'Groundnuts and slaves.', '花生与奴隶。'), g('C', 'Wars with Saloum and rebel provinces.', '与萨卢姆及叛省之战。'), ISL, SVT,
           g('D', 'Regency and succession war.', '摄政与继承战争。'), WSL)],
  KHA: [CC(g('C', 'River trade and slaves.', '河运贸易与奴隶。'), g('B', 'Won independence at Toumbifara.', '于图姆比法拉赢得独立。'), L('a Fula-Malinke court.', '富拉-马林凯宫廷。'), SVT,
           g('C', 'A new fankamala over the region.', '新凡卡马拉统领一方。'), STR),
        CC(g('B', 'Slaves and gold to the French posts.', '向法国商站输出奴隶与黄金。'), g('B', 'The strongest power of the upper Senegal.', '塞内加尔河上游最强势力。'), L('a Fula-Malinke court.', '富拉-马林凯宫廷。'), SVT,
           g('C', 'Brothers succeeding in turn.', '兄弟相继在位。'), STR),
        CC(g('C', 'Slave trade at Médine.', '梅迪纳之奴隶贸易。'), g('D', 'Sacked by Kaarta; conquered by Umar.', '为卡尔塔所掠；为乌马尔所征服。'), L('a Fula-Malinke court.', '富拉-马林凯宫廷。'), SVT,
           g('D', 'The kingdom split into five.', '王国裂为五。'), g('D', 'Half the people slaves; famine 1856.', '半数人口为奴；1856年饥荒。'))],
  NIU: [CC(g('B', 'River tolls and the salt trade.', '河道通行费与盐业贸易。'), NOC, g('C', 'Mandinka religion and griots.', '曼丁卡宗教与格里奥。'), COT,
           g('C', 'Rotation among seven towns.', '七王城轮替。'), STR),
        CC(g('B', 'Tolls and the slave trade at Barra.', '巴拉之通行费与奴隶贸易。'), g('C', 'Expansion into Jokadu.', '扩张至乔卡杜。'), g('C', 'Mandinka religion and griots.', '曼丁卡宗教与格里奥。'), COT,
           g('C', 'Rotation among seven towns.', '七王城轮替。'), g('D', 'Slave trading and slavery.', '奴隶贸易与奴隶制。')),
        CC(g('C', 'Tolls lost to Bathurst; groundnuts.', '通行费为巴瑟斯特所夺；花生。'), g('C', 'Took Fort Bullen, then lost it.', '夺布伦堡后复失。'), g('C', 'Epic of Kelefa Saane.', '凯勒法·萨内史诗。'), COT,
           g('C', 'Poisoned and short reigns.', '中毒与短促之在位。'), STR),
        CC(g('C', 'Groundnut exports.', '花生出口。'), g('D', 'Overrun by the marabouts.', '为马拉布所蹂躏。'), g('C', 'Islam spreading.', '伊斯兰教传播。'), COT,
           g('D', 'A king in exile in Bathurst.', '国王流亡巴瑟斯特。'), WSL)],
  FUL: [CC(g('C', 'Cattle, farming and captives.', '畜牧、农耕与俘虏。'), g('A', 'Destroyed Kaabu at Kansala.', '于坎萨拉摧毁卡布。'), L('Pulaar and Islam spreading.', '普拉尔语与伊斯兰教传播。'), SVT,
           g('B', 'Five provinces organised.', '组建五省。'), WSL),
        CC(g('C', 'Taxes and slaves.', '赋税与奴隶。'), g('B', 'Conquered Niani and Kantora.', '征服尼亚尼与坎托拉。'), L('Pulaar and Islam spreading.', '普拉尔语与伊斯兰教传播。'), SVT,
           g('C', 'A ruler behind the throne, then autocracy.', '幕后掌权，继而专制。'), WSL)],
  ADR: [CC(L('dates, salt and caravans.', '椰枣、盐与商队。'), NOC, g('C', 'Zawaya scholarship of Chinguetti.', '欣盖提之扎瓦亚学术。'), DST, L('emirs chosen by the jema\'a.', '贾马阿推立之埃米尔。'), TRB),
        CC(g('C', 'Salt of Ijil and caravans.', '伊吉勒之盐与商队。'), g('C', 'Raids among the tribes.', '部落间劫掠。'), g('C', 'Zawaya scholarship of Chinguetti.', '欣盖提之扎瓦亚学术。'), DST,
           g('D', 'A long reign, then murders.', '长期在位，继以谋杀。'), TRB),
        CC(g('C', 'Salt and caravans.', '盐与商队。'), g('B', 'Ma al-\'Aynin\'s resistance.', '马·艾宁之抵抗。'), g('B', 'Islamic learning under the emir of peace.', '和平埃米尔时之伊斯兰学术。'), DST,
           g('C', 'An assassinated emir of peace.', '遇刺之和平埃米尔。'), TRB)],
  TAG_: [CC(L('pastoralism and tribute.', '游牧与贡赋。'), g('C', 'Wars with the Brakna.', '与布拉克纳之战。'), L('Islamic learning.', '伊斯兰学术。'), DST, L('emirs of the Idaw Aish.', '伊道艾什之埃米尔。'), TRB),
         CC(L('pastoralism and tribute.', '游牧与贡赋。'), g('C', 'Killed Coppolani at Tidjikja.', '于提吉克贾杀科波拉尼。'), L('Islamic learning.', '伊斯兰学术。'), DST,
            g('C', 'Two lineages sharing power.', '两支共掌权力。'), TRB)],
  LEB: [CC(g('C', 'Fishing and supplying Gorée.', '渔业与供应戈雷。'), g('B', 'Held the walls against Cayor.', '据城墙抗卡约尔。'), g('C', 'Lebou cults and Islam.', '莱布崇拜与伊斯兰教。'), COT,
           g('B', 'A serigne and two assemblies.', '塞林涅与两议会。'), g('C', 'Twelve matrilineal clans.', '十二母系氏族。')),
        CC(g('C', 'Fishing, farming and Gorée\'s trade.', '渔业、农耕与戈雷贸易。'), NOC, g('C', 'Lebou cults and Islam.', '莱布崇拜与伊斯兰教。'), COT,
           g('B', 'A serigne and two assemblies.', '塞林涅与两议会。'), g('C', 'Twelve matrilineal clans.', '十二母系氏族。'))],
  GWI: [CC(g('C', 'Juula trade and farming.', '朱拉贸易与农耕。'), g('C', 'Revolts put down by force.', '以武力镇压诸叛。'), g('C', 'Juula Islam and Bobo masks.', '朱拉伊斯兰教与博博面具。'), SVT,
           g('C', 'A Watara war house.', '瓦塔拉武士家族。'), STR),
        CC(g('C', 'Juula trade at Sya.', '西亚之朱拉贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), g('C', 'Juula Islam and Bobo masks.', '朱拉伊斯兰教与博博面具。'), SVT,
           g('C', 'A long reign.', '长期在位。'), STR),
        CC(g('C', 'Trade and farming.', '贸易与农耕。'), g('B', 'Beat Kénédougou at Bléni.', '于布莱尼击败凯内杜古。'), g('C', 'Juula Islam and Bobo masks.', '朱拉伊斯兰教与博博面具。'), SVT,
           g('D', 'Collapse after 1839.', '1839年后崩溃。'), STR),
        CC(g('C', 'Trade and farming.', '贸易与农耕。'), g('C', 'Guimbi Ouattara\'s wars.', '金比·瓦塔拉之战。'), g('C', 'Juula Islam and Bobo masks.', '朱拉伊斯兰教与博博面具。'), SVT,
           g('D', 'Subject peoples breaking away.', '属民纷纷脱离。'), STR)],
  KAB: [CC(g('C', 'Slaves for guns, horses and kola.', '以奴隶换火器、马匹与可乐果。'), g('B', 'Conquered Nafana, Folon and Bodougou.', '征服纳法纳、福隆与博杜古。'), L('Malinke Islam.', '马林凯伊斯兰教。'), SVT,
           g('C', 'A faama and slave generals.', '法马与奴隶将领。'), g('D', 'Most villages enslaved.', '多数村落遭奴役。')),
        CC(g('C', 'Slave trade and kola.', '奴隶贸易与可乐果。'), g('B', 'Destroyed Nafana at Kungbéni.', '于昆贝尼摧毁纳法纳。'), L('Malinke Islam.', '马林凯伊斯兰教。'), SVT,
           g('C', 'Ally of Samori; Moriba\'s diplomacy.', '萨摩里之盟友；莫里巴之外交。'), g('D', '12,000 of 19,000 slaves (1898).', '1.9万人中1.2万为奴（1898年）。'))],
  MAS: [CC(g('B', 'The rich inner Niger delta.', '富饶之尼日尔河内三角洲。'), g('B', 'Crushed Ba Lobbo\'s revolt.', '镇压巴·洛博之叛。'), ISL, SVT,
           g('B', 'Kept the Fulani administration.', '保留富拉尼行政。'), g('C', 'Futanke over Fulani and Dogon.', '富坦克人统治富拉尼人与多贡人。')),
        CC(g('C', 'The inner Niger delta.', '尼日尔河内三角洲。'), NOC, ISL, SVT, g('C', 'Brothers succeeding briefly.', '兄弟短暂相继。'), g('C', 'Futanke over Fulani and Dogon.', '富坦克人统治富拉尼人与多贡人。'))],
  ZAB: [CC(g('D', 'Slave raiding and horses.', '掠奴与马匹。'), g('B', 'Conquered the Gurunsi country.', '征服古伦西地区。'), L('mallams with the army.', '随军之马拉姆。'), g('C', 'Cavalry and firearms.', '骑兵与火器。'),
           L('leaders chosen by the Zarma.', '扎尔马人推立之首领。'), WSL),
        CC(g('D', 'Slave raiding.', '掠奴。'), g('A', 'Beat Wala at Nasa and Wa.', '于纳萨与瓦击败瓦拉。'), L('mallams with the army.', '随军之马拉姆。'), g('C', 'Cavalry and firearms.', '骑兵与火器。'),
           g('C', 'A warlord emir.', '军阀埃米尔。'), WSL)],
  AGW: [CC(g('B', 'A slave and palm-oil port of the Aguda.', '阿古达人之奴隶与棕榈油港。'), g('C', 'Held its ground against Little Popo.', '抗小波波而自守。'), g('C', 'Vodun and Afro-Brazilian Catholicism.', '伏都教与非洲-巴西天主教。'), COT,
           L('chiefs of Komlagan\'s party.', '科姆拉甘一派之首领。'), g('C', 'Returnees, natives and slaves.', '归国者、土著与奴隶。')),
        CC(g('C', 'Palm oil and coastal trade.', '棕榈油与沿海贸易。'), NOC, g('C', 'Vodun and Afro-Brazilian Catholicism.', '伏都教与非洲-巴西天主教。'), COT,
           L('a small coastal chiefdom.', '沿海小酋邦。'), g('C', 'Returnees, natives and slaves.', '归国者、土著与奴隶。'))],
  ADO: [CC(L('farming and the lagoon trade.', '农耕与潟湖贸易。'), NOC, YOR, SVT, L('short vacancies.', '短暂空位。'), STR),
        CC(L('farming and the lagoon trade.', '农耕与潟湖贸易。'), g('C', 'Withstood the Egba (1844).', '抵御埃格巴（1844年）。'), YOR, SVT, L('Obas between the Egba and Dahomey.', '介于埃格巴与达荷美之间之诸奥巴。'), WSL)],
  OTA: [CC(L('farming.', '农耕。'), NOC, YOR, SVT, g('D', 'A long vacancy.', '长期空位。'), STR),
        CC(L('farming.', '农耕。'), NOC, YOR, SVT, L('a second vacancy.', '再度空位。'), STR),
        CC(L('farming and trade to Lagos.', '农耕与通往拉各斯之贸易。'), g('D', 'Conquered by the Egba.', '为埃格巴所征服。'), YOR, SVT, L('long reigns.', '长期在位。'), WSL)]}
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
print('rulers: added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
