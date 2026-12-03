"""S312 — S3-G13-G1a: the adds batch of the Nigerian cluster (S305 §3a; W3, W12). Twelve polities added: the Igala Kingdom (X1288),
the Kingdom of Bonny, the Kalabari Kingdom, the Nembe Kingdom, the Okrika Kingdom, the Kingdom of Opobo, Duke Town and Creek Town (X1290),
the Ningi Chiefdom (X1293), Hadejia under Buhari (X1294), the Kingdom of Wukari (X1296) and the Kingdom of Yauri before the jihad (X1297, D3 a);
Yauri after 1810 and Say recorded as emirates of the caliphate (R1 a), the Efik federation of Old Calabar as an alliance without a government
(D2 a). Standards v1.60.
Every ruler row checked against the English Wikipedia ("Igala Kingdom" § List of Àtá; "Kingdom of Bonny", "Kalabari Kingdom", "Nembe Kingdom",
"Opobo", "Wukari Federation" and "Yauri Emirate" § rulers, read as rendered tables; "Duke Town" § Independent rulers; "Eyo Honesty II";
"Ningi, Nigeria" § List of rulers) and an independent list: WorldStatesmen "Nigerian Traditional States" (Igala, Okolo-Ama (Bonny), Kalabari,
Nembe with Ogbolomab'iri and Bassamb'iri, Okrika, Opobo, Akwa Akpa, Obioko (Creek Town), Ningi, Hadejia, Wukari, Yawuri), read 2026-11-29.
Where enwiki has no list (Okrika, Creek Town before 1835) the rows rest on WorldStatesmen alone and stay at most `probable`.
Spans, phases, dated attributes, per-phase measures, events, names, records, relations and ratings (rubric v2.1).
PROPOSED 2026-11-29 (S312). Report notes/sessions/2026-11-29-S312-G13-G1a.md. Templates: changes/S311_G13_B11b.py, changes/S307_G13_B9b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of the Oil Rivers states (R3 a: a protection treaty ends a state in the year the protecting power first acted on it):
     'a' Bonny 1886 (the treaty of February 1886 restored King George and set up a ruling council; R3 a's own example), Opobo 1887 (Jaja
     seized and deported), Kalabari, Okrika, Duke Town and Creek Town 1891 (the regular protectorate government under the Imperial Commissioner
     Macdonald, with vice-consuls in each river and protectorate duties in place of the kings' comey), Nembe 1895 (it refused the treaty, kept
     its own war against the Royal Niger Company and fell to the punitive expedition) |
     'b' each state ends when the British first removed, replaced or barred its ruler: Okrika and Duke Town 1896, Kalabari 1900, Creek Town 1902
     (Nembe, Bonny and Opobo unchanged).
  D2 The Efik towns of Old Calabar: 'a' two polities, Duke Town (Akwa Akpa, from 1786) and Creek Town (Obioko, from 1790), each with its own
     Edidem, treaties and wars; the Ekpe federation of Old Calabar recorded `non_polity` (an association without a common ruler) |
     'b' one polity, Old Calabar (1786–1891), with the Duke Town kings as its rows and the Creek Town kings in the notes.
  D3 Yauri and Say (X1297): 'a' Yauri's king pledged allegiance to the emir of Gwandu about 1810 and paid him tribute as one of the western
     emirates; Say's alfa represented Sokoto's authority and is listed among the emirates (S297 C060): both `i5_v1` from then (R1 a). The
     independent Hausa kingdom of Yauri before 1810, with a dated list from 1560, passes and is added (c. 1560–1810, tributary to Kebbi to the
     mid-18th century) | 'b' Yauri (1810–1901) and Say (1825–1897) added as tributary houses outside the flag system, as planned in S305.
Run from the repo root:  python changes/S312_G13_G1a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S312')
DATE = '2026-11-29'
W = 'enwiki'
SOK, KEB = 'P00922', 'P02264'
TAG = ('S3-G13-G1a (S312): ', 'S3-G13-G1a（S312）：')
F, T = 'false', 'true'
CT, PB, DI = 'certain', 'probable', 'disputed'
CI, UN, EX, CE = 'circa', 'unknown', 'exact', 'century'
WNG = 'worldstatesmen_nigeria_native_b4'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304, S310)
S = dict(
    ND=('enwiki_delta_g13g1a', 'English Wikipedia, "Kingdom of Bonny", "Oko Jumbo", "Kalabari Kingdom", "Nembe Kingdom", "Frederick William Koko Mingi VIII '
        'of Nembe", "Brass River", "Twon-Brass", "Okrika", "Opobo", "Jaja of Opobo", "Duke Town", "Eyamba V", "Eyo Honesty II", "Timeline of Old Calabar '
        'history", "Niger Coast Protectorate" (read through the API in the built-in browser, rulers as rendered tables, S312)',
        'https://en.wikipedia.org/wiki/Kingdom_of_Bonny',
        'Bonny: rulers from Awusa "King Halliday" (1759); the Pepple dynasty from Perekule I; Opubo (1792–1828); William Dappa Pepple from 1830, '
        'deported by the British in 1854; Dappo (d. 13 August 1855); the consul\'s regency of 11 September 1855; William restored 18 August 1861 (d. 30 '
        'September 1866); George Pepple, the monitor lizard deposed as deity (21 April 1867); the battle of 1869 and Jaja\'s Opobo; treaties forced by '
        'the consul in 1873 and 1882; George deposed 14 December 1883; "In February 1886 a protectorate treaty was concluded between Bonny and Britain. A '
        'ruling council was established, and King George Pepple was restored". Kalabari: rulers after Stewart (1989) from c. 1550, Mangi Suku c. 1680; '
        'Barbot\'s presents to Duke Monmouth of Kalabari (1699); the war with Nembe (July 1863), the treaty with Bonny (1873), the factional war of '
        '1882–1884 and the moves to Bakana (1881), Abonnema (1882) and Buguma (1884); a council of chiefs and princes under the king. Nembe: the '
        'Mingi from 1745; Bassambiri split off at the start of the 19th century; palm oil at Twon-Brass by 1856; mission at Ogbolomabiri 1867; '
        '"refused to sign a treaty proposed by the British"; Ebifa coparcenary king at Bassambiri and commander-in-chief to 1894; the Akassa raid (29 '
        'January 1895), the British sack of Nembe, Koko deposed (1896). Okrika: capital of the Okrika Kingdom in the early 17th century, nine towns '
        'before 1913. Opobo: founded by Jubo Jubogha (Jaja) after the civil war in Bonny (1869), Jaja crowned 25 December 1870, abducted by Johnston '
        '(1887), council of chiefs. Duke Town: Efik city-state (Atakpa), rulers from 1786; the treaty of 1841 against the slave trade; the mission '
        '(1846); Archibong Duke chosen 1847; the chiefs placed themselves under British protection 1884; Old Calabar the headquarters of the '
        'protectorate 1884–1906. Eyo Honesty II ruled Creek Town 1835–3 December 1858.'),
    NN=('enwiki_middlebelt_g13g1a', 'English Wikipedia, "Igala Kingdom", "Igala people", "Ningi Chiefdom", "Ningi, Nigeria", "Hadejia", "Abd al-Qadir (Sokoto)", '
        '"Wukari Federation", "Kwararafa Confederacy", "Yauri Emirate", "Emirate of Say", "Alfa Mohamed Diobo", "Say, Niger", "Emirates of the Sokoto '
        'Caliphate" (read through the API in the built-in browser, S312)', 'https://en.wikipedia.org/wiki/Igala_Kingdom',
        'Igala: the Ata at Idah, the Igala Mela kingmakers, the Ach\'adu, the throne rotating among four royal houses; the Atas undated before Ekalaga '
        '(1835); Amaga 1876–1900, the first Ata under British occupation 1900. Ningi: "existed from around 1847 to 1902 when it was defeated by the '
        'British"; rulers Hamza 1847–1849 to Usman Danyaya 1890–1902. Hadejia: emirate from 1808; Bukhari "obtained power by force", threatened the '
        'vizier Abd al-Qadir with his troops, was declared a rebel; two Sokoto expeditions failed; he killed his brother Ahmad. Wukari: the Aku Uka, '
        'regional power from the 1840s after Kwararafa\'s fall, the British protectorate around 1900; rulers from Zikenyu (1833 in its table). Yauri: '
        'king list from 1411 (Harris), Yauri founding Bin Yauri in the early 16th century, "the success of the Fulani jihad made Yauri a tributary '
        'state of Gwandu". Say: founded 1825 by Alfa Mohamed Diobo under the diplomatic protection of Sokoto; under his successor Say "represented '
        'Sokoto\'s authority in the region"; Say and Yauri listed among the emirates (Usman); French occupation 9 May 1897.'),
    DIN=('delta_independent_g13g1a', 'Independent: Britannica "Calabar" (search extract: Duke Town and the other Efik settlements "forcibly united into the loosely '
         'knit state of Old Calabar by the Ekpe secret society"); 1911 Encyclopaedia Britannica "Calabar" (Wikisource); Statesman\'s Year Book 1898, Niger '
         'Coast Protectorate ("placed under British protectorate by treaties made in 1884. In 1891 the government was entrusted to an Imperial '
         'Commissioner"); C. N. de Cardi in M. Kingsley, West African Studies, Appendix 1 (Wikisource: "since the year 1891 the kings of the Oil Rivers '
         'have been relieved of the duty of collecting comey, as a regular government of these rivers has been inaugurated"); Hansard 1882–1895 (the '
         'Bonny–New Calabar war; Macdonald appointed 1891; the attack on Akassa); UK Treaties Online (Okrika protection treaty, 17 May 1888); "The Kings and '
         'Chiefs of Old Calabar (1785–1925)" (APPELLAC 1989, contents: the letter of Duke Ephraim to Commodore Collier; the treaties with the kings of '
         'Old Calabar and Creek Town); Cambridge, "Removing rulers in the Niger Delta, 1887–1897" (abstract); MSU thesis appendix (the British treaty with '
         'Opobo of 1873) (search extracts, S312)', 'https://en.wikisource.org/wiki/West_African_Studies/Appendix_1',
         'Independent confirmation of the treaties of 1884 and the government of 1891, the Okrika treaty of 1888, the Akassa raid (Hansard 19 February 1895), '
         'the federation of the Efik towns under Ekpe, and the early contemporary records of Duke Town and Opobo.'),
    NIN=('north_independent_g13g1a', 'Independent: Seshat Databank, polity "Igala" (after Erim and Clifford/Palmer); Britannica "Buhari (emir of Hadejia)", '
         '"Hadejia", "Katagum", "Yauri", "Gwandu" (search extracts); H. Barth, Travels and Discoveries in North and Central Africa, vol. 2 (1857), contents '
         '"The Rebel Chief Bokhári. — His Exploits" (Project Gutenberg); Africa (Cambridge), abstract on old Ningi (founded by Malam Hamza, independence from '
         'Bauchi, Zaria and Kano); Kirk-Greene, Gazetteers (the Ningi area, 1,950 square miles, 1935 population 33,032; Taylor & Francis abstract); Journal '
         'of African History note on Gwandu\'s right to appoint and discipline the western emirs (search extracts, S312)', 'https://seshat-db.com/core/polity/667',
         'Igala: "In 1900, the British gradually began to take over effective political and security control of Igalaland"; Amaga died 1900; the first '
         'colonial Attah installed 1901. Buhari "renounced Hadejia\'s allegiance to the Fulani sultanate centred at Sokoto in 1851, raided the nearby '
         'emirates of Kano, Katagum, Gumel, Bedde, and Jama\'are"; Hadejia "brought back into the Fulani empire after Buhari\'s death". Yauri: conquered by '
         'Kanta in the mid-16th century, tribute to Kebbi until the mid-18th century; "About 1810 King Albishir (Mohammadu dan Ayi) ... pledged allegiance '
         'to the emir of Gwandu ... and became the first emir of Yauri"; Gwandu received tribute from Yauri until 1903.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms (and Wikidata requests, S304a)
PLACES = [
    ('place.idah', 'Idah', '伊达', 'Seat of the Ata of Igala on the Niger', '伊加拉阿塔驻地，在尼日尔河畔', 'Idah', '伊达', 'Idah'),
    ('place.bonny', 'Bonny', '邦尼', 'Okoloama (Grand Bonny), seat of the amanyanabo of Bonny', '奥科洛阿马（大邦尼），邦尼阿曼亚纳博之驻地', 'Bonny', '邦尼', 'Bonny, Nigeria'),
    ('place.elem_kalabari', 'Elem Kalabari', '埃莱姆卡拉巴里', 'Island capital of the Kalabari to 1882 (abandoned for Bakana, Abonnema and Buguma)',
     '卡拉巴里人之岛都，至1882年（后弃之，迁巴卡纳、阿邦内马与布古马）', 'near Degema', '德格马附近', '~Degema'),
    ('place.abonnema', 'Abonnema', '阿邦内马', 'Kalabari town founded 1882', '1882年所建之卡拉巴里城镇', 'Abonnema', '阿邦内马', 'Abonnema'),
    ('place.buguma', 'Buguma', '布古马', 'Seat of the Amakiri (Amachree) kings from 1884', '1884年起阿马基里（阿马奇里）诸王之驻地', 'Buguma', '布古马', 'Buguma'),
    ('place.nembe', 'Nembe', '嫩贝', 'Twin town of Ogbolomabiri and Bassambiri, seat of the Mingi', '奥格博洛马比里与巴桑比里双城，明吉之驻地', 'Nembe', '嫩贝', 'Nembe'),
    ('place.okrika', 'Okrika', '奥克里卡', 'Kirike town, seat of the amanyanabo of Okrika', '基里凯镇，奥克里卡阿曼亚纳博之驻地', 'Okrika', '奥克里卡', 'Okrika'),
    ('place.opobo', 'Opobo', '奥波博', 'Jaja\'s town on the Imo river mouth (1869)', '贾贾于伊莫河口所建之城（1869年）', 'Opobo', '奥波博', 'Opobo'),
    ('place.calabar', 'Duke Town (Calabar)', '公爵镇（卡拉巴尔）', 'Akwa Akpa (Atakpa), the Efik town on the Calabar river', '阿夸阿克帕（阿塔克帕），卡拉巴尔河畔之埃菲克城镇',
     'Calabar', '卡拉巴尔', 'Calabar'),
    ('place.creek_town', 'Creek Town', '克里克镇', 'Obioko (Ikot Itunko), the Efik town up the Calabar river', '奥比奥科（伊科特伊通科），卡拉巴尔河上游之埃菲克城镇',
     'Creek Town, Cross River', '克里克镇（克罗斯河州）', '~Creek Town, Odukpani'),
    ('place.ningi', 'Ningi', '宁吉', 'Old Ningi in the Kabara hills, about 50 km from the present town', '卡巴拉山中之旧宁吉，距今城约50公里', 'Ningi', '宁吉', 'Ningi, Nigeria'),
    ('place.hadejia', 'Hadejia', '哈德贾', 'Seat of the emirs of Hadejia (formerly Biram)', '哈德贾诸埃米尔之驻地（旧称比拉姆）', 'Hadejia', '哈德贾', 'Hadejia'),
    ('place.wukari', 'Wukari', '武卡里', 'Seat of the Aku Uka of the Jukun from 1855', '1855年起朱昆人阿库·乌卡之驻地', 'Wukari', '武卡里', 'Wukari'),
    ('place.bin_yauri', 'Bin Yauri', '宾亚乌里', 'Birnin Yauri, the island capital of Yauri to 1888', '比尔宁亚乌里，亚乌里之岛都，至1888年', 'Bin Yauri', '宾亚乌里', 'Bin Yauri')]
for pid_, en, zh, nen, nzh, men, mzh, wiki in PLACES:
    d.add_term('places', source=W, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='NGA')
    d.request_wikidata('places', pid_, wiki)
for vid, en, zh, iso, wiki, note_en, note_zh in [
        ('lang.igala', 'Igala', '伊加拉语', 'igl', 'Igala language', '', ''),
        ('lang.kalabari', 'Kalabari', '卡拉巴里语', 'ijn', 'Kalabari language', 'Eastern Ijo, with the Ibani (Bonny, Opobo) and Kirike (Okrika) varieties',
         '东伊乔语，含伊巴尼（邦尼、奥波博）与基里凯（奥克里卡）变体'),
        ('lang.nembe', 'Nembe (Southeast Ijo)', '嫩贝语（东南伊乔语）', 'nmb', 'Southeast Ijo', '', ''),
        ('lang.efik', 'Efik', '埃菲克语', 'efi', 'Efik language', '', ''),
        ('lang.wapan', 'Wapan (Jukun of Wukari)', '瓦潘语（武卡里朱昆语）', 'juk', 'Wapan language', '', ''),
        ('lang.reshe', 'Reshe (Gungawa)', '雷谢语（贡加瓦语）', 'res', 'Reshe language', '', '')]:
    d.add_term('languages', source=W, id=vid, en=en, zh=zh, parent='lang.atlantic_congo', level='language', iso639_3=iso, note_en=note_en, note_zh=note_zh)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, wiki in [('eth.igala', 'Igala', '伊加拉', 'Igala people'), ('eth.ijaw', 'Ijaw', '伊乔', 'Ijaw people'),
                          ('eth.efik', 'Efik', '埃菲克', 'Efik people'), ('eth.jukun', 'Jukun', '朱昆', 'Jukun people (West Africa)')]:
    d.add_term('ethnic_groups', source=W, id=vid, en=en, zh=zh, parent='eth.atlantic_congo_peoples', level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)
for vid, en, zh, nen, nzh in [
        ('rel.igala_religion', 'Igala Religion', '伊加拉宗教', 'Ojo the supreme being, Ifa divination, the Ibegwu ancestral spirits; the Ata the spiritual head',
         '至高神奥乔、伊法占卜、伊贝格武祖灵；阿塔为宗教首领'),
        ('rel.ijaw_religion', 'Ijaw Religion', '伊乔宗教', 'Water spirits, ancestors and town deities of the Niger Delta (the Bonny monitor lizard, Awoamenakaso of Kalabari)',
         '尼日尔三角洲之水灵、祖灵与城镇神祇（邦尼之巨蜥、卡拉巴里之阿沃阿梅纳卡索）'),
        ('rel.efik_religion', 'Efik Religion', '埃菲克宗教', 'Abasi the creator, Ndem water spirits and the ancestors; the Ekpe society', '造物主阿巴西、恩德姆水灵与祖灵；埃克佩会社'),
        ('rel.jukun_religion', 'Jukun Religion', '朱昆宗教', 'Sacral kingship (the Aku Uka as son of a god), the sun god and the crocodile shrine of Wukari',
         '神圣王权（阿库·乌卡为神之子）、太阳神与武卡里鳄鱼神祠')]:
    d.add_term('religions', source=W, id=vid, en=en, zh=zh, parent='rel.african_traditional', level='tradition', note_en=nen, note_zh=nzh)
for tid, en, zh, nen, nzh, g_ in [
        ('title.ata', 'Ata', '阿塔', 'King of Igala at Idah (also Attah)', '伊达之伊加拉王（亦作Attah）', 'n'),
        ('title.amanyanabo', 'Amanyanabo', '阿曼亚纳博', 'King of an Ijaw city-state of the Niger Delta ("owner of the town")', '尼日尔三角洲伊乔城邦之王（“城之主”）', 'm'),
        ('title.edidem', 'Edidem', '埃迪德姆', 'King of an Efik town of Old Calabar (Obong from 1903)', '旧卡拉巴尔埃菲克城镇之王（1903年起称奥邦）', 'm'),
        ('title.aku_uka', 'Aku Uka', '阿库·乌卡', 'Sacral king of the Jukun of Wukari', '武卡里朱昆人之神圣王', 'm'),
        ('title.malam', 'Malam', '马拉姆', 'Scholar-ruler of Ningi (Mallam), later styled emir', '宁吉之学者君主（Mallam），后称埃米尔', 'm')]:
    d.add_term('titles', source=W, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


def ADD(fields, spans, phases, src, reason):
    f = dict(region_id='reg.west_africa', present_day_codes='NGA')
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


IG_SRC = ';'.join((W, NN, WNG, NIN))
BO_SRC = ';'.join((W, ND, WNG, DIN))
KA_SRC = ';'.join((W, ND, WNG, DIN))
NE_SRC = ';'.join((W, ND, WNG, DIN))
OK_SRC = ';'.join((W, ND, WNG, DIN))
OP_SRC = ';'.join((W, ND, WNG, DIN))
DT_SRC = ';'.join((W, ND, WNG, DIN))
CT_SRC = ';'.join((W, ND, WNG, DIN))
NI_SRC = ';'.join((W, NN, WNG, NIN))
HA_SRC = ';'.join((W, NN, WNG, NIN))
WU_SRC = ';'.join((W, NN, WNG))
YA_SRC = ';'.join((W, NN, WNG, NIN))
R3E = ('R3 a (v1.60) and D1 a', 'R3 a（v1.60）与D1 a')

# ------------------------------------------------------------------ 1. the Igala Kingdom (X1288; S297 C034)
IGA = ADD(dict(name_en='Igala Kingdom', name_zh='伊加拉王国', founder_en='Abutu Eje', founder_zh='阿布图·埃杰', evidence_tier='A', enwiki='Igala Kingdom', wikidata='Q17029087'),
    [SP(1835, 1900, CI, EX, PB, IG_SRC,
        'The kingdom of the Ata at Idah, east of the Niger–Benue confluence (X1288; S297 C034), ruled with the nine Igala Mela kingmakers and the Ach\'adu, '
        'the throne rotating among four royal houses (enwiki "Igala Kingdom", "Igala people"). Counted from the first dated reign: the Atas from Abutu Eje '
        'and the queen Ebulejonu to Onuche are listed without years by enwiki and WorldStatesmen alike, and both close Ekalaga\'s reign in 1835 '
        '(§2 case note S49, 2). Traditional (nominal) start: 16th century (Abutu Eje\'s migration from the Jukun country; enwiki "c. 16th century?", Seshat '
        'after Erim c. 1600). Political turmoil at Idah drove an Ata into exile around 1826 (enwiki "Igala people"). Ends with the British takeover of '
        'Igalaland (1900, the year Amaga died; Seshat after Erim), the first colonial Ata being installed by the British resident in 1901; the Royal Niger '
        'Company had trading posts at Idah from 1886 (search extracts). Evidence tier A (I4 v1.24): first contemporary record the Landers (1830) and Baikie '
        '(1854), before the midpoint (1867).',
        '伊达阿塔之王国，在尼日尔河与贝努埃河汇流处以东（X1288；S297 C034），与九位伊加拉梅拉拥立者及阿查杜共治，王位于四王族间轮替（英文维基《伊加拉王国》《伊加拉人》）。'
        '自首位有年代之王起算：自阿布图·埃杰与女王埃布莱乔努至奥努切诸阿塔，英文维基与WorldStatesmen皆无年代，二者皆以1835年为埃卡拉加之终（§2 S49案例注2）。'
        '传统（名义）起始：16世纪（阿布图·埃杰自朱昆地区迁来；英文维基“约16世纪？”，Seshat据埃里姆作约1600年）。约1826年伊达政局动荡，一位阿塔流亡（英文维基《伊加拉人》）。'
        '英国接管伊加拉地区（1900年，阿马加卒年；Seshat据埃里姆）而止，1901年英国驻扎官立首位殖民时期之阿塔；皇家尼日尔公司1886年起于伊达设商站（检索摘要）。'
        '证据等级A（I4 v1.24）：最早同时代记载为兰德兄弟（1830年）与贝基（1854年），在中点（1867年）之前。')],
    [P(1835, 1876, 'Ameh Ocheje, Odiba and Okoliko', '阿梅·奥切杰、奥迪巴与奥科利科',
       'From Ameh Ocheje (1835): the Atas met by the European Niger expeditions, Odiba (1856), Okoliko (1870), until Amaga (1876).',
       '自阿梅·奥切杰（1835年）起：欧洲尼日尔考察队所见之诸阿塔，奥迪巴（1856年），奥科利科（1870年），至阿马加（1876年）止。'),
     P(1876, 1900, 'Amaga and the Niger Company', '阿马加与尼日尔公司',
       'From Amaga (1876): the Royal Niger Company\'s posts at Idah and on the river (from 1886), until the British takeover (1900).',
       '自阿马加（1876年）起：皇家尼日尔公司于伊达及沿河所设商站（1886年起），至英国接管（1900年）止。')],
    IG_SRC, 'X1288 (S301 D6 a) tested, passed (W12): the Igala Kingdom, 1835–1900')

# ------------------------------------------------------------------ 2. the Niger Delta and Cross River states (X1290; S297 C036; D1 a, D2 a)
BON = ADD(dict(name_en='Kingdom of Bonny', name_zh='邦尼王国', founder_en='Alagbariya', founder_zh='阿拉格巴里亚', evidence_tier='A', enwiki='Kingdom of Bonny', wikidata='Q6412546'),
    [SP(1759, 1886, EX, EX, PB, BO_SRC,
        'The Ijaw (Ibani) trading state of Grand Bonny at Okoloama (X1290; S297 C036), one of the chief slave ports of the Bight of Biafra and later of the '
        'palm-oil trade, under an amanyanabo and the heads of its canoe houses (enwiki). Counted from Awusa "King Halliday" (1759), the first dated king in '
        'enwiki and WorldStatesmen; the founders Ndoli, Opuamakuba, Alagbariya and Asimini and the kings to Warri are undated (§2 case note S49, 2). '
        'Traditional (nominal) start: c. 1000 (enwiki: "founded before or about 1000 AD", at Orupiri). Perekule I founded the Pepple dynasty. The British '
        'consul deported William Dappa Pepple (1854), appointed a regency (1855), restored him (1861) and installed George Pepple (1866), but Bonny signed '
        'no protection treaty until 1884. Ends with the protectorate treaty of February 1886, under which the British set up a ruling council and restored '
        'King George (enwiki; ' + R3E[0] + ': the first act on the treaty of 1884). Evidence tier A (I4 v1.24): first contemporary record European '
        'traders\' accounts of the late 18th century (enwiki § Military), before the midpoint (1822).',
        '大邦尼于奥科洛阿马之伊乔（伊巴尼）商业国家（X1290；S297 C036），比夫拉湾主要奴隶港之一，后为棕榈油贸易中心，由阿曼亚纳博与各独木舟商号首领治理（英文维基）。'
        '自阿乌萨“哈利迪王”（1759年）起算，为英文维基与WorldStatesmen中首位有年代之王；开国者恩多利、奥普阿马库巴、阿拉格巴里亚、阿西米尼及至瓦里诸王皆无年代（§2 S49案例注2）。'
        '传统（名义）起始：约1000年（英文维基：“约公元1000年或以前所建”，初在奥鲁皮里）。佩雷库莱一世开创佩普尔王朝。英国领事放逐威廉·达帕·佩普尔（1854年），设摄政（1855年），'
        '复其位（1861年），立乔治·佩普尔（1866年），然邦尼至1884年始订保护条约。1886年2月保护条约订立，英国据之设统治议会并复立乔治王而止（英文维基；'
        + R3E[1] + '：首次依1884年条约行事）。证据等级A（I4 v1.24）：最早同时代记载为18世纪后期欧洲商人之记述（英文维基§军事），在中点（1822年）之前。')],
    [P(1759, 1792, 'Awusa and the first Pepple kings', '阿乌萨与早期佩普尔诸王',
       'From Awusa "King Halliday" (1759): Perekule I "Captain Pepple" and his new class of house chiefs, Fubara I, war canoes with bow cannon, until Opubo (1792).',
       '自阿乌萨“哈利迪王”（1759年）起：佩雷库莱一世“佩普尔船长”及其新设之商号酋长阶层，富巴拉一世，装有船首炮之战船，至奥普博（1792年）止。'),
     P(1792, 1830, 'Opubo the Great', '大奥普博',
       'From Opubo "Annie Pepple the Great" (1792): Bonny at the height of the slave trade, the British abolition (1807) and the turn to palm oil, Bereibibo, until William Dappa Pepple (1830).',
       '自奥普博“大安妮·佩普尔”（1792年）起：奴隶贸易鼎盛之邦尼，英国废奴（1807年）与转向棕榈油，贝雷伊比博，至威廉·达帕·佩普尔（1830年）止。'),
     P(1830, 1854, 'William Dappa Pepple', '威廉·达帕·佩普尔',
       'From Dappa Perekule (1830): Alali\'s regency, the king installed in 1837, the treaties against the slave trade, his stroke (1852), until his deportation by the British (1854).',
       '自达帕·佩雷库莱（1830年）起：阿拉利摄政，1837年国王即位礼，禁奴贸条约，国王中风（1852年），至为英国放逐（1854年）止。'),
     P(1854, 1869, 'The regency and the rival houses', '摄政与对立商号',
       'From King Dappo (1854): the consul\'s regency (1855), William restored (1861), George Pepple (1866) and the end of the lizard cult (1867), the Manilla and Anna Pepple houses at war, until the battle of 1869.',
       '自达波王（1854年）起：领事所设摄政（1855年），威廉复位（1861年），乔治·佩普尔（1866年）与巨蜥崇拜之废（1867年），曼尼拉与安娜两佩普尔商号交战，至1869年之战止。'),
     P(1869, 1886, 'Bonny after Opobo', '奥波博分立后之邦尼',
       'From the battle of 1869 and Jaja\'s departure to Opobo: Oko Jumbo\'s ascendancy, the wars with Kalabari and the consul\'s treaties (1873, 1882), King George deposed (1883), until the protectorate treaty (1886).',
       '自1869年之战与贾贾迁往奥波博起：奥科·江博掌权，与卡拉巴里之战及领事所迫条约（1873、1882年），乔治王被废（1883年），至保护条约（1886年）止。')],
    BO_SRC, 'X1290 (S301 D6 a) tested, passed (W12): the Kingdom of Bonny, 1759–1886 (D1 a)')

KAL = ADD(dict(name_en='Kalabari Kingdom', name_zh='卡拉巴里王国', founder_en='Amachree I', founder_zh='阿马奇里一世', evidence_tier='A', enwiki='Kalabari Kingdom', wikidata='Q6350012'),
    [SP(1680, 1891, CI, EX, PB, KA_SRC,
        'The Ijaw trading state of Elem Kalabari (New Calabar) on the New Calabar river (X1290; S297 C036), which bought slaves and later palm oil from '
        'Igboland and sold them at the river mouth, under an amanyanabo and the heads of its houses (enwiki). Counted from Mangi Suku (c. 1680), from whom '
        'enwiki (after Stewart 1989) and WorldStatesmen agree; Stewart\'s six kings from the eponymous Kalabari (c. 1550) are mechanical dates for a '
        'tradition (§2 case note S49, 2). Traditional (nominal) start: c. 1550 (Kalabari; enwiki after Stewart; WorldStatesmen "c.1600 Kalabari city-state '
        'founded"). The lists differ on the Amakiri (Amachree) kings: enwiki c. 1770–1790, c. 1790–1835 and c. 1835–1863, WorldStatesmen c. 1770–1775, '
        '1775–1782 and 1782–1863 (Alagoa dates Amachree I 1669–1757); the rows follow enwiki (`disputed`). After the civil war of 1882–1884 the two '
        'factions left Elem Kalabari for Bakana and for Abonnema and Buguma, where a council of chiefs and princes governed under the king. Kalabari signed '
        'a protection treaty in 1884; ends with the regular protectorate government of 1891 (Imperial Commissioner, vice-consuls, duties in place of comey: '
        'Statesman\'s Year Book 1898, de Cardi) (' + R3E[0] + '). Evidence tier A (I4 v1.24): first contemporary record James Barbot\'s presents to Duke '
        'Monmouth of Kalabari (1699), before the midpoint (1785).',
        '新卡拉巴尔河畔埃莱姆卡拉巴里（新卡拉巴尔）之伊乔商业国家（X1290；S297 C036），自伊博地区购入奴隶、后为棕榈油，于河口转售，由阿曼亚纳博与各商号首领治理（英文维基）。'
        '自曼吉·苏库（约1680年）起算，此后英文维基（据斯图尔特1989年）与WorldStatesmen一致；斯图尔特自同名始祖卡拉巴里（约1550年）以下六王为传说之机械年代（§2 S49案例注2）。'
        '传统（名义）起始：约1550年（卡拉巴里；英文维基据斯图尔特；WorldStatesmen“约1600年卡拉巴里城邦建立”）。二表于阿马基里（阿马奇里）诸王不一：英文维基作约1770—1790、'
        '约1790—1835与约1835—1863年，WorldStatesmen作约1770—1775、1775—1782与1782—1863年（阿拉戈亚定阿马奇里一世为1669—1757年）；诸行从英文维基（`存疑`）。1882—1884年内战后，'
        '两派弃埃莱姆卡拉巴里，分迁巴卡纳与阿邦内马、布古马，由国王统领之酋长与王子议会治理。卡拉巴里1884年订保护条约；1891年保护地正式政府建立（帝国专员、副领事、以关税代'
        '“科梅”：《政治家年鉴》1898年、德卡尔迪）而止（' + R3E[1] + '）。证据等级A（I4 v1.24）：最早同时代记载为詹姆斯·巴博赠礼于卡拉巴里之“蒙茅斯公爵”（1699年），在中点'
        '（1785年）之前。')],
    [P(1680, 1770, 'Mangi Suku and the slave port', '曼吉·苏库与奴隶港',
       'From Mangi Suku (c. 1680): the houses of Duke Monmouth and Duke Africa, Barbot\'s visit (1699), short reigns from Igonibaw to Kalagba, until Amakiri I (c. 1770).',
       '自曼吉·苏库（约1680年）起：蒙茅斯公爵与非洲公爵两商号，巴博来访（1699年），自伊戈尼鲍至卡拉格巴之短促在位，至阿马基里一世（约1770年）止。'),
     P(1770, 1835, 'Amakiri I and II', '阿马基里一世与二世',
       'From Amakiri I (c. 1770), founder of the dynasty: the great trading houses expanded, the slave trade from Igboland, until Karibo (c. 1835).',
       '自开创王朝之阿马基里一世（约1770年）起：诸大商号扩张，自伊博地区之奴隶贸易，至卡里博（约1835年）止。'),
     P(1835, 1863, 'Karibo (Amakiri III)', '卡里博（阿马基里三世）',
       'From Karibo (c. 1835): the turn to palm oil, rivalry with Okrika for the interior markets, until Abbe Princewill (1863).',
       '自卡里博（约1835年）起：转向棕榈油，与奥克里卡争夺内陆市场，至阿贝·普林斯威尔（1863年）止。'),
     P(1863, 1882, 'Abbe Princewill at Elem Kalabari', '埃莱姆卡拉巴里之阿贝·普林斯威尔',
       'From Abbe Princewill (1863): defeat by Nembe (1863), Okrika\'s ambushes (1865), alliance with Opobo, the treaty with Bonny (1873), the consul\'s intervention (1882), until the civil war and the exodus (1882).',
       '自阿贝·普林斯威尔（1863年）起：败于嫩贝（1863年），奥克里卡伏击（1865年），与奥波博结盟，与邦尼订约（1873年），领事干预（1882年），至内战与出走（1882年）止。'),
     P(1882, 1891, 'Abonnema and Buguma', '阿邦内马与布古马',
       'From the civil war and the move to Abonnema (1882): Buguma the royal seat (1884), a council of chiefs under the king, the treaty of 1884, until the protectorate government (1891).',
       '自内战与迁往阿邦内马（1882年）起：布古马为王都（1884年），国王统领之酋长议会，1884年条约，至保护地政府（1891年）止。',
       short=('the years from the exodus to the protectorate government', '自出走至保护地政府诸年'))],
    KA_SRC, 'X1290 (S301 D6 a) tested, passed (W12): the Kalabari Kingdom, c. 1680–1891 (D1 a)')

NEM = ADD(dict(name_en='Nembe Kingdom', name_zh='嫩贝王国', founder_en='', founder_zh='', evidence_tier='B', enwiki='Nembe Kingdom', wikidata='Q6991053'),
    [SP(1745, 1895, EX, EX, PB, NE_SRC,
        'The Ijaw kingdom of Nembe (Brass) on the Brass river (X1290; S297 C036), poorer than Bonny and Calabar until the British blockades of the 1830s '
        'moved the slave trade there and palm oil made Twon-Brass its port (enwiki). Counted from Mingi I (1745), the first dated king of Ogbolomabiri in '
        'enwiki and WorldStatesmen; the fourteen kings from Ogbo to Ogbodo, among them Ogio "around 1639", are undated (§2 case note S49, 2). Traditional '
        '(nominal) start: c. 1639 (Ogio, the tenth king and ancestor of the later kings, enwiki). At the start of the 19th century King Ogbodo\'s faction '
        'settled at Bassambiri, whose kings ruled beside the Mingi as coparceners (Ebifa commander-in-chief to 1894); the throne of Ogbolomabiri was vacant '
        '1879–1889. Nembe refused the treaty the British proposed, opposed the Royal Niger Company\'s monopoly and attacked its depot at Akassa (29 January '
        '1895); ends with the punitive expedition that sacked Nembe in February 1895 (enwiki; Hansard 19 February 1895); Koko was deposed in 1896 (' + R3E[0]
        + ': no earlier act on a treaty). Evidence tier B (I4 v1.24): no contemporary record of Nembe\'s kings in the sources read before the British naval and '
        'consular reports of the 1830s, after the midpoint (1820); the list before them is tradition.',
        '布拉斯河畔嫩贝（布拉斯）之伊乔王国（X1290；S297 C036），本较邦尼与卡拉巴尔贫弱，1830年代英国封锁使奴隶贸易转至此地，后棕榈油贸易以特翁-布拉斯为港（英文维基）。'
        '自明吉一世（1745年）起算，为英文维基与WorldStatesmen中奥格博洛马比里首位有年代之王；自奥格博至奥格博多十四王（其中奥吉奥“约1639年”）皆无年代（§2 S49案例注2）。'
        '传统（名义）起始：约1639年（奥吉奥，第十王，后世诸王之祖，英文维基）。19世纪初奥格博多王一派移居巴桑比里，其王与明吉共治（埃比法为统帅至1894年）；奥格博洛马比里王位'
        '1879—1889年空缺。嫩贝拒英国所提条约，反对皇家尼日尔公司垄断，并袭其阿卡萨货栈（1895年1月29日）；1895年2月英国讨伐军攻掠嫩贝而止（英文维基；英国议会议事录1895年2月19日）；'
        '科科1896年被废（' + R3E[1] + '：此前无依条约之行动）。证据等级B（I4 v1.24）：所读资料中，1830年代英国海军与领事报告以前无嫩贝诸王之同时代记载，在中点（1820年）之后；'
        '其前王表为传说。')],
    [P(1745, 1800, 'Mingi I to III', '明吉一世至三世',
       'From Mingi I "the Great" (1745): Ikata Mingi II and Gboro Mingi III at Nembe, a small trading state up the Brass river, until King Forday (1800).',
       '自“伟大的”明吉一世（1745年）起：嫩贝之伊卡塔·明吉二世与格博罗·明吉三世，布拉斯河上游之小商业国家，至福尔戴王（1800年）止。'),
     P(1800, 1846, 'King Forday and King Boy', '福尔戴王与博伊王',
       'From Kulo Mingi IV "King Forday" (1800): the split with Bassambiri, the slave trade drawn to the Brass river by the blockades, Amain "King Boy", until Kuki (1846).',
       '自库洛·明吉四世“福尔戴王”（1800年）起：与巴桑比里分立，封锁使奴隶贸易转至布拉斯河，阿迈因“博伊王”，至库基（1846年）止。'),
     P(1846, 1879, 'Kien and Ockiya: palm oil at Twon-Brass', '基恩与奥基亚：特翁-布拉斯之棕榈油',
       'From Kuki and Kien Mingi VI (1846): palm oil through Twon-Brass, the war with Kalabari (1863), the mission at Ogbolomabiri (1867), Ockiya, until his death (1879).',
       '自库基与基恩·明吉六世（1846年）起：经特翁-布拉斯之棕榈油，与卡拉巴里之战（1863年），奥格博洛马比里之传教站（1867年），奥基亚，至其卒（1879年）止。'),
     P(1879, 1895, 'The interregnum, Koko and Akassa', '空位、科科与阿卡萨',
       'From the death of Ockiya (1879): a decade without a Mingi, Ebifa at Bassambiri, Koko chosen (1889), the struggle with the Niger Company, until the Akassa raid and the British expedition (1895).',
       '自奥基亚之卒（1879年）起：十年无明吉，巴桑比里之埃比法，科科当选（1889年），与尼日尔公司之争，至阿卡萨袭击与英国讨伐（1895年）止。')],
    NE_SRC, 'X1290 (S301 D6 a) tested, passed (W12): the Nembe Kingdom, 1745–1895 (D1 a)')

OKR = ADD(dict(name_en='Okrika Kingdom', name_zh='奥克里卡王国', founder_en='', founder_zh='', evidence_tier='B', enwiki='Okrika', wikidata=''),
    [SP(1690, 1891, CI, EX, PB, OK_SRC,
        'The Ijaw (Kirike) kingdom of Okrika on the Bonny river (X1290; S297 C036), nine towns under the amanyanabo of the Ado line at Kirike, a slave and '
        'later palm-oil port smaller than Bonny and Opobo and Kalabari\'s rival for the interior markets (enwiki "Okrika"). Counted from Boka Ado II (c. '
        '1690), the first dated ruler in WorldStatesmen; enwiki has no list, so the rows are `probable` at most. Traditional (nominal) start: early 17th '
        'century (enwiki: Okrika the capital of the Okrika Kingdom). Okrika signed a protection treaty on 17 May 1888 (UK Treaties Online); ends with the '
        'regular protectorate government of 1891 (' + R3E[0] + '). Evidence tier B (I4 v1.24): no contemporary record of Okrika\'s rulers in the sources '
        'read before the consular records of the 1860s–1880s (the Kalabari war, Hansard 1884), after the midpoint (1790).',
        '邦尼河畔奥克里卡之伊乔（基里凯）王国（X1290；S297 C036），九镇，由驻基里凯之阿多世系阿曼亚纳博统治，奴隶与后来之棕榈油港口，小于邦尼与奥波博，为卡拉巴里争夺内陆市场'
        '之对手（英文维基《奥克里卡》）。自博卡·阿多二世（约1690年）起算，为WorldStatesmen中首位有年代之统治者；英文维基无王表，故诸行至多为`可能`。传统（名义）起始：17世纪初'
        '（英文维基：奥克里卡为奥克里卡王国之都）。奥克里卡1888年5月17日订保护条约（英国条约在线）；1891年保护地正式政府建立而止（' + R3E[1] + '）。证据等级B（I4 v1.24）：'
        '所读资料中，1860—1880年代领事记载（卡拉巴里之战，英国议会议事录1884年）以前无奥克里卡统治者之同时代记载，在中点（1790年）之后。')],
    [P(1690, 1832, 'The Ado kings', '阿多诸王',
       'From Boka Ado II (c. 1690): Okpokorubu Dokube Ado III and Nemiduko Ado IV, the regency of Ebete and Mianene (c. 1815), until Fibika Ado V (1832).',
       '自博卡·阿多二世（约1690年）起：奥克波科鲁布·多库贝·阿多三世与内米杜科·阿多四世，埃贝特与米亚内内摄政（约1815年），至菲比卡·阿多五世（1832年）止。'),
     P(1832, 1876, 'Fibika Ado V', '菲比卡·阿多五世',
       'From Fibika Ado V (1832): palm oil after the end of the slave trade, the ambushes on Kalabari canoes (1865), a regency (1874), until Ibanichuka (1876).',
       '自菲比卡·阿多五世（1832年）起：奴隶贸易终止后之棕榈油，伏击卡拉巴里独木舟（1865年），摄政（1874年），至伊巴尼丘卡（1876年）止。'),
     P(1876, 1891, 'Ibanichuka Ado VI', '伊巴尼丘卡·阿多六世',
       'From Ibanichuka Ado VI (1876): the wars of the eastern delta, the treaty of protection (1888), until the protectorate government (1891).',
       '自伊巴尼丘卡·阿多六世（1876年）起：东三角洲诸战，保护条约（1888年），至保护地政府（1891年）止。')],
    OK_SRC, 'X1290 (S301 D6 a) tested, passed (W12): the Okrika Kingdom, c. 1690–1891 (D1 a)')

OPO = ADD(dict(name_en='Kingdom of Opobo', name_zh='奥波博王国', founder_en='Jaja', founder_zh='贾贾', evidence_tier='A', enwiki='Opobo', wikidata='Q3238928'),
    [SP(1869, 1887, EX, EX, CT, OP_SRC,
        'The city-state Jaja founded at the mouth of the Imo river with the Anna Pepple house after its defeat in Bonny\'s civil war (1869) (X1290; S297 '
        'C036): he barred European and African middlemen, sold palm oil directly to Britain and Liverpool, built a secular school and kept missionaries out '
        '(enwiki "Jaja of Opobo"; WorldStatesmen: crowned 25 December 1870). Opobo signed the protection treaty of 1884 without its free-trade clause; ends '
        'when the vice-consul Johnston seized Jaja and the British deported him (September 1887; WorldStatesmen 19 September) (' + R3E[0] + '); a council of '
        'chiefs and political agents followed. Evidence tier A (I4 v1.24): first contemporary record the British treaty with Opobo (1873), before the '
        'midpoint (1878).',
        '安娜·佩普尔商号于邦尼内战（1869年）中败北后，贾贾于伊莫河口所建之城邦（X1290；S297 C036）：排除欧洲与非洲中间商，径售棕榈油于英国与利物浦，建世俗学校，拒传教士入境'
        '（英文维基《奥波博之贾贾》；WorldStatesmen：1870年12月25日加冕）。奥波博订1884年保护条约而删其自由贸易条款；副领事约翰斯顿扣押贾贾、英国将其放逐（1887年9月；WorldStatesmen'
        '作9月19日）而止（' + R3E[1] + '）；其后为酋长议会与政治代理人。证据等级A（I4 v1.24）：最早同时代记载为英国与奥波博之条约（1873年），在中点（1878年）之前。')],
    [P(1869, 1887, 'Jaja\'s Opobo', '贾贾之奥波博',
       'From the founding after the battle of 1869: Jaja crowned (1870), the palm-oil monopoly and direct trade with Britain, the treaty of 1873, the protection treaty without free trade (1884), until Jaja\'s deportation (1887).',
       '自1869年之战后建国起：贾贾加冕（1870年），棕榈油垄断与对英直接贸易，1873年条约，删去自由贸易之保护条约（1884年），至贾贾被放逐（1887年）止。')],
    OP_SRC, 'X1290 (S301 D6 a) tested, passed (W12): the Kingdom of Opobo, 1869–1887 (D1 a)')

DUK = ADD(dict(name_en='Duke Town', name_zh='公爵镇', founder_en='', founder_zh='', evidence_tier='A', enwiki='Duke Town', wikidata='Q3527954'),
    [SP(1786, 1891, EX, EX, PB, DT_SRC,
        'The Efik city-state of Akwa Akpa (Atakpa, "Duke Town") on the Calabar river (X1290; S297 C036), the chief slave and later palm-oil port of Old '
        'Calabar, whose Edidem came from the Duke and Eyamba houses and held the Ekpe society\'s highest grades (enwiki "Duke Town", "Eyamba V"). The Efik '
        'towns (Duke Town, Creek Town, Old Town, Henshaw Town) were bound by Ekpe into a loose federation without a paramount ruler (Britannica), and each '
        'made its own treaties with the British: the two kings are polities of their own and the federation is recorded (D2 a). Counted from Ekpenyong '
        'Offiong Okoho (1786), from whom enwiki and WorldStatesmen agree ("1786 Independence"); WorldStatesmen dates two earlier Dukes from c. 1680. '
        'Traditional (nominal) start: c. 1650 (Duke Town founded from Creek Town, Oku and Aye, via enwiki). The chiefs placed themselves under British '
        'protection on 10 September 1884, and Old Calabar became the protectorate\'s headquarters; ends with the regular protectorate government of 1891 '
        '(' + R3E[0] + '; WorldStatesmen: "Self-rule interrupted" at Orok Edem\'s death, 19 November 1896). Evidence tier A (I4 v1.24): first contemporary '
        'record Duke Ephraim\'s letter to Commodore Collier (c. 1820) and the treaties of Old Calabar (APPELLAC 1989), before the midpoint (1838).',
        '卡拉巴尔河畔阿夸阿克帕（阿塔克帕，“公爵镇”）之埃菲克城邦（X1290；S297 C036），旧卡拉巴尔之主要奴隶港，后为棕榈油港，其埃迪德姆出自公爵与埃扬巴两家，并据埃克佩会社'
        '最高等级（英文维基《公爵镇》《埃扬巴五世》）。埃菲克诸镇（公爵镇、克里克镇、老镇、亨肖镇）以埃克佩结为无最高统治者之松散联盟（大英百科），各自与英国订约：二王各为一政体，'
        '联盟记录在案（D2 a）。自埃克彭永·奥菲昂·奥科霍（1786年）起算，此后英文维基与WorldStatesmen一致（“1786年独立”）；WorldStatesmen另载约1680年起之两位公爵。传统（名义）'
        '起始：约1650年（公爵镇自克里克镇分出，奥库与艾耶，据英文维基）。1884年9月10日诸酋受英国保护，旧卡拉巴尔为保护地总部；1891年保护地正式政府建立而止（' + R3E[1] +
        '；WorldStatesmen：奥罗克·埃德姆卒时“自治中断”，1896年11月19日）。证据等级A（I4 v1.24）：最早同时代记载为埃弗雷姆公爵致科利尔准将之信（约1820年）与旧卡拉巴尔诸条约'
        '（APPELLAC 1989年），在中点（1838年）之前。')],
    [P(1786, 1814, 'Ekpenyong and Eyamba III', '埃克彭永与埃扬巴三世',
       'From Ekpenyong Offiong Okoho (1786): Duke Town\'s independence, the height of the slave trade on the Calabar river, Eyamba III (1805), until Duke Ephraim (1814).',
       '自埃克彭永·奥菲昂·奥科霍（1786年）起：公爵镇独立，卡拉巴尔河奴隶贸易鼎盛，埃扬巴三世（1805年），至埃弗雷姆公爵（1814年）止。'),
     P(1814, 1834, 'Great Duke Ephraim', '大埃弗雷姆公爵',
       'From Effiom Edem, "the Great Duke" (1814): the dominant trader of Old Calabar, Creek Town without a king, until his death (1834).',
       '自“大公爵”埃菲奥姆·埃德姆（1814年）起：旧卡拉巴尔首要商人，克里克镇无王，至其卒（1834年）止。'),
     P(1834, 1849, 'Eyamba V and the end of the slave trade', '埃扬巴五世与奴隶贸易之终',
       'From Eyamba V (1834): the treaty against the slave trade (1841), the letter to Commander Raymond (1842), the Presbyterian mission (1846), his death and the disputed succession (1847), until Archibong I (1849).',
       '自埃扬巴五世（1834年）起：禁奴贸条约（1841年），致雷蒙德中校之信（1842年），长老会传教站（1846年），其卒与继位之争（1847年），至阿奇邦一世（1849年）止。'),
     P(1849, 1872, 'The Archibongs and the Court of Equity', '阿奇邦诸王与衡平法院',
       'From Archibong I (1849): the agreement against human sacrifice (1850), Duke Ephraim II, the Court of Equity of the traders (1856), Archibong II, until Archibong III (1872).',
       '自阿奇邦一世（1849年）起：禁人祭协定（1850年），埃弗雷姆二世，商人衡平法院（1856年），阿奇邦二世，至阿奇邦三世（1872年）止。'),
     P(1872, 1891, 'Archibong III, Orok Edem and the protectorate', '阿奇邦三世、奥罗克·埃德姆与保护地',
       'From Archibong III (1872): the regalia sent by Queen Victoria (1878), Orok Edem (1880), the treaty of protection (1884), Old Calabar the protectorate\'s headquarters, until the protectorate government (1891).',
       '自阿奇邦三世（1872年）起：维多利亚女王所赐王权标志（1878年），奥罗克·埃德姆（1880年），保护条约（1884年），旧卡拉巴尔为保护地总部，至保护地政府（1891年）止。')],
    DT_SRC, 'X1290 (S301 D6 a) tested, passed (W12): Duke Town (Akwa Akpa), 1786–1891 (D1 a, D2 a)')

CRK = ADD(dict(name_en='Creek Town', name_zh='克里克镇', founder_en='', founder_zh='', evidence_tier='B', enwiki='Timeline of Old Calabar history', wikidata=''),
    [SP(1790, 1891, EX, EX, PB, CT_SRC,
        'The Efik city-state of Obioko (Ikot Itunko, "Creek Town") up the Calabar river (X1290; S297 C036), the oldest of the Efik towns, under the Edidem of '
        'the Eyo Honesty house; one of the towns of the Ekpe federation of Old Calabar, with its own king and its own treaty with the British (D2 a). Counted '
        'from Eyo Honesty I (1790, WorldStatesmen: "1790 Independence"); enwiki has no list before Eyo Honesty II, so the earlier rows are `probable` at most. '
        'Traditional (nominal) start: early 17th century (the five founding fathers of Creek Town, Latham via the Cambridge extract). The throne was vacant '
        'from 1820 to 1835, when Great Duke Ephraim of Duke Town dominated Old Calabar, and in 1861–1865. Eyo Honesty II (1835–1858) signed the treaty '
        'against the slave trade (1841) and invited the Presbyterian mission (1846). Ends with the regular protectorate government of 1891 (' + R3E[0] + '). '
        'Evidence tier B (I4 v1.24): first contemporary record King Eyo\'s treaty of 1841 and his letter to Commander Raymond, within 25 years of the midpoint '
        '(1840) and borderline; the list before them is WorldStatesmen\'s tradition.',
        '卡拉巴尔河上游奥比奥科（伊科特伊通科，“克里克镇”）之埃菲克城邦（X1290；S297 C036），埃菲克诸镇中最古者，由埃约·霍内斯蒂家族之埃迪德姆统治；旧卡拉巴尔埃克佩联盟诸镇之一，'
        '有其自己之王及与英国之条约（D2 a）。自埃约·霍内斯蒂一世（1790年，WorldStatesmen：“1790年独立”）起算；英文维基于埃约·霍内斯蒂二世以前无王表，故此前诸行至多为`可能`。'
        '传统（名义）起始：17世纪初（克里克镇五位开基之祖，拉瑟姆，据剑桥摘要）。1820至1835年公爵镇之大埃弗雷姆公爵主宰旧卡拉巴尔，王位空缺，1861—1865年亦然。埃约·霍内斯蒂二世'
        '（1835—1858年）订禁奴贸条约（1841年）并邀长老会传教（1846年）。1891年保护地正式政府建立而止（' + R3E[1] + '）。证据等级B（I4 v1.24）：最早同时代记载为埃约王1841年之条约'
        '及其致雷蒙德中校之信，距中点（1840年）25年内，属临界；其前王表为WorldStatesmen所载之传说。')],
    [P(1790, 1835, 'Eyo Honesty I and the vacancy', '埃约·霍内斯蒂一世与空位',
       'From Eyo Honesty I (1790): Creek Town\'s own Edidem, his death (1820) and fifteen years without a king under Duke Town\'s ascendancy, until Eyo Honesty II (1835).',
       '自埃约·霍内斯蒂一世（1790年）起：克里克镇自有埃迪德姆，其卒（1820年）及公爵镇称雄下十五年无王，至埃约·霍内斯蒂二世（1835年）止。'),
     P(1835, 1858, 'Eyo Honesty II', '埃约·霍内斯蒂二世',
       'From Eyo Honesty II (1835): the richest trader of Calabar, the treaty against the slave trade (1841), the mission (1846), the end of twin killing and human sacrifice, until his death (1858).',
       '自埃约·霍内斯蒂二世（1835年）起：卡拉巴尔首富商人，禁奴贸条约（1841年），传教站（1846年），废杀双生儿与人祭，至其卒（1858年）止。'),
     P(1858, 1891, 'The later Eyo kings', '后期埃约诸王',
       'From Eyo Honesty III (1858): a vacancy (1861–1865), short reigns in 1871, Eyo Honesty VII (1874), the treaty of protection (1884), until the protectorate government (1891).',
       '自埃约·霍内斯蒂三世（1858年）起：空位（1861—1865年），1871年诸王在位短促，埃约·霍内斯蒂七世（1874年），保护条约（1884年），至保护地政府（1891年）止。')],
    CT_SRC, 'X1290 (S301 D6 a) tested, passed (W12): Creek Town (Obioko), 1790–1891 (D1 a, D2 a)')

# ------------------------------------------------------------------ 3. Ningi (X1293), Hadejia under Buhari (X1294), Wukari (X1296), Yauri (X1297; D3 a)
NIN_ = ADD(dict(name_en='Ningi Chiefdom', name_zh='宁吉酋邦', founder_en='Hamza', founder_zh='哈姆扎', evidence_tier='B', enwiki='Ningi Chiefdom', wikidata='Q16933676'),
    [SP(1847, 1902, CI, EX, PB, NI_SRC,
        'The state in the Kabara hills founded by Malam Hamza, a Kano Qur\'anic scholar who fled a purge of the malams, with the Butawa, Warjawa and other '
        'non-Muslim mountaineers (X1293; S297 C067): fighting from the hills it kept its independence from Bauchi, Zaria and Kano and raided them through the '
        '19th century (Africa abstract; enwiki "Ningi Chiefdom"). Counted from Hamza (c. 1847, enwiki: "existed from around 1847 to 1902"); WorldStatesmen '
        'dates Hamza\'s migration from 1827 (his reign 1827–1850), which enwiki "Ningi, Nigeria" gives as the legend of the move from Tsakuwar Kano. Ends with '
        'the British conquest (1902), in which Usman Danyaya died. Evidence tier B (I4 v1.24): no contemporary written record of Ningi\'s rulers in the '
        'sources read before the British (1902), after the midpoint (1874).',
        '卡诺古兰经学者马拉姆·哈姆扎因学者遭清洗而出走，率布塔瓦、瓦尔贾瓦等非穆斯林山民于卡巴拉山中所建之国（X1293；S297 C067）：据山而战，19世纪始终独立于包奇、扎里亚与卡诺，'
        '并袭扰之（《非洲》摘要；英文维基《宁吉酋邦》）。自哈姆扎（约1847年，英文维基：“约1847年至1902年存在”）起算；WorldStatesmen定哈姆扎之迁徙于1827年（在位1827—1850年），'
        '英文维基《宁吉（尼日利亚）》以之为自察库瓦尔卡诺迁来之传说。英国征服（1902年）而止，乌斯曼·丹亚亚死于此役。证据等级B（I4 v1.24）：所读资料中，英国人到来（1902年）'
        '以前无宁吉统治者之同时代文字记载，在中点（1874年）之后。')],
    [P(1847, 1870, 'Hamza, Ahmadu and Dan Maji', '哈姆扎、艾哈迈杜与丹马吉',
       'From Hamza (c. 1847): the malams and the mountaineers in the Kabara hills, the wars with Bauchi and Kano, Ahmadu (1850), Abubakar Dan Maji (1855), until Haruna Karami (1870).',
       '自哈姆扎（约1847年）起：卡巴拉山中之学者与山民，与包奇及卡诺之战，艾哈迈杜（1850年），阿布巴卡尔·丹马吉（1855年），至哈鲁纳·卡拉米（1870年）止。'),
     P(1870, 1902, 'Haruna Karami and his successors', '哈鲁纳·卡拉米及其继任者',
       'From Haruna Karami (1870): Ningi\'s raids on Kano and Bauchi at their height, Abubakar Gajigi (1886), Usman Danyaya (1890), until the British conquest (1902).',
       '自哈鲁纳·卡拉米（1870年）起：宁吉袭扰卡诺与包奇之鼎盛，阿布巴卡尔·加吉吉（1886年），乌斯曼·丹亚亚（1890年），至英国征服（1902年）止。')],
    NI_SRC, 'X1293 (S301 D6 a) tested, passed (W12): the Ningi Chiefdom, c. 1847–1902')

HAD = ADD(dict(name_en='Hadejia under Buhari', name_zh='布哈里治下之哈德贾', founder_en='Buhari', founder_zh='布哈里', evidence_tier='A', enwiki='Hadejia', wikidata=''),
    [SP(1851, 1863, EX, EX, PB, HA_SRC,
        'The emirate of Hadejia outside the Sokoto Caliphate under Emir Buhari (X1294; S297 C067, R1 a). Turbaned with the caliph\'s sanction in 1848, '
        'Buhari threatened the vizier Abd al-Qadir with his troops, was declared a rebel and replaced by his brother Ahmadu (enwiki "Abd al-Qadir (Sokoto)"); '
        'he "renounced Hadejia\'s allegiance" to Sokoto in 1851 (Britannica), killed Ahmadu and retook Hadejia, defeated two Sokoto expeditions, sought '
        'help from Bornu and raided Kano, Katagum, Gumel, Bedde and Jama\'are. Starts in 1851 (Britannica; WorldStatesmen has Ahmadu 1851–1852 and Buhari\'s '
        'second reign from 1852); the emirate before and after is a member of the caliphate (X1286). Ends with Buhari\'s death (1863), when Hadejia was '
        '"brought back into the Fulani empire" (Britannica). Evidence tier A (I4 v1.24): first contemporary record Barth, who passed through the region in 1851 '
        '("The Rebel Chief Bokhári. — His Exploits", vol. 2, 1857), before the midpoint (1857).',
        '埃米尔布哈里治下、脱离索科托哈里发国之哈德贾埃米尔国（X1294；S297 C067，R1 a）。布哈里1848年经哈里发认可受缠头，后以兵胁维齐尔阿卜杜·卡迪尔，被宣布为叛者，其弟艾哈迈杜'
        '代立（英文维基《阿卜杜·卡迪尔（索科托）》）；1851年“宣布哈德贾不再效忠”索科托（大英百科），杀艾哈迈杜、复取哈德贾，两败索科托讨伐军，求援于博尔努，并袭卡诺、卡塔古姆、'
        '古梅尔、贝德与贾马阿雷。始于1851年（大英百科；WorldStatesmen作艾哈迈杜1851—1852年，布哈里第二次在位始于1852年）；此前此后之埃米尔国为哈里发国成员（X1286）。布哈里卒'
        '（1863年），哈德贾“复归富拉尼帝国”（大英百科）而止。证据等级A（I4 v1.24）：最早同时代记载为1851年途经该地之巴尔特（“叛酋博哈里及其事迹”，第2卷，1857年），在中点'
        '（1857年）之前。')],
    [P(1851, 1863, 'Buhari\'s revolt', '布哈里之叛',
       'From Buhari\'s break with Sokoto (1851): Ahmadu killed, the caliph\'s expeditions defeated (the encounter at Kaffur, 1853), raids on Kano, Katagum and Bornu\'s borderlands, until Buhari\'s death (1863).',
       '自布哈里与索科托决裂（1851年）起：杀艾哈迈杜，败哈里发之讨伐军（卡富尔之役，1853年），袭卡诺、卡塔古姆与博尔努边地，至布哈里之卒（1863年）止。')],
    HA_SRC, 'X1294 (S301 D6 a) tested, passed (W12): Hadejia under Buhari, 1851–1863')

WUK = ADD(dict(name_en='Kingdom of Wukari', name_zh='武卡里王国', founder_en='', founder_zh='', evidence_tier='B', enwiki='Wukari Federation', wikidata='Q15043630'),
    [SP(1820, 1900, CI, EX, DI, WU_SRC,
        'The Jukun kingdom of the Aku Uka in the Benue valley, successor of the Kwararafa confederacy (X1296; S300 X1282): after Kwararafa\'s fall in the '
        'wars of the jihad the Aku Uka became the regional power from the 1840s, perhaps pushed by the Chamba moving down the Benue, and endorsed rulers '
        'such as the Sarkin Lafia (enwiki "Wukari Federation"). Counted from Angyu Zikenyu (c. 1820, WorldStatesmen, after Ashu Manu I, d. 1820); enwiki '
        'dates him 1833–1845 and his successors differently, so the reigns are `disputed`. Traditional (nominal) start: c. 1600 (WorldStatesmen: "bf.1600 '
        'Jukun state founded and centered at Kwararafa"). The court moved to Wukari in 1855. Ends with the British protectorate (1900, WorldStatesmen; '
        'enwiki "around 1900"). Evidence tier B (I4 v1.24): no contemporary written record of the Aku Uka in the sources read before the British, after '
        'the midpoint (1860).',
        '贝努埃河谷阿库·乌卡之朱昆王国，夸拉拉法联盟之继承者（X1296；S300 X1282）：夸拉拉法于圣战诸役中衰亡后，阿库·乌卡于1840年代起为地区强权，或受沿贝努埃河西进之查姆巴人所迫，'
        '并认可拉菲亚王等统治者（英文维基《武卡里联邦》）。自安久·齐肯尤（约1820年，WorldStatesmen，继卒于1820年之阿舒·马努一世）起算；英文维基定其为1833—1845年，继任者年代亦异，'
        '故诸王在位列为`存疑`。传统（名义）起始：约1600年（WorldStatesmen：“1600年以前朱昆国家建立，以夸拉拉法为中心”）。1855年宫廷迁武卡里。英国保护（1900年，WorldStatesmen；'
        '英文维基“约1900年”）而止。证据等级B（I4 v1.24）：所读资料中，英国人到来以前无阿库·乌卡之同时代文字记载，在中点（1860年）之后。')],
    [P(1820, 1855, 'Angyu Zikenyu after Kwararafa', '夸拉拉法之后之安久·齐肯尤',
       'From Angyu Zikenyu (c. 1820): the Jukun after the fall of Kwararafa, the Chamba advance, the Aku Uka the regional power (1840s), until the move to Wukari (1855).',
       '自安久·齐肯尤（约1820年）起：夸拉拉法衰亡后之朱昆人，查姆巴人推进，阿库·乌卡称雄地区（1840年代），至迁都武卡里（1855年）止。'),
     P(1855, 1900, 'The Aku Uka at Wukari', '武卡里之阿库·乌卡',
       'From the move to Wukari (1855): Agbu Manu I, Ashu Manu II, Agudu Manu, the Tiv allied against the Hausa-Fulani, until the British protectorate (1900).',
       '自迁都武卡里（1855年）起：阿格布·马努一世，阿舒·马努二世，阿古杜·马努，蒂夫人联手抗豪萨-富拉尼，至英国保护（1900年）止。')],
    WU_SRC, 'X1296 (S301 D6 a) tested, passed (W12): the Kingdom of Wukari, c. 1820–1900')

YAU = ADD(dict(name_en='Kingdom of Yauri', name_zh='亚乌里王国', founder_en='', founder_zh='', evidence_tier='B', enwiki='Yauri Emirate', wikidata='Q8050352'),
    [SP(1560, 1810, CI, CI, PB, YA_SRC,
        'The Hausa-speaking kingdom of Yauri on the islands and banks of the Niger, ruled from Bin Yauri by a dynasty of Gungawa (Reshe) origin over the '
        'Kamberi and other peoples (enwiki "Yauri Emirate"; Britannica "Yauri"). Noticed in S312 with X1297 and tested on I1–I4 and V1–V3 (D3 a): before '
        'the jihad Yauri made its own wars and paid tribute to Kebbi only from Kanta\'s conquest to the mid-18th century (Britannica). Counted from Jerabana I '
        '(1560), the first king after the break in enwiki\'s list (Harris, History of Yauri Kingdom), which coincides with Kanta\'s conquest of the mid-16th '
        'century; the kings from Tafiraulu (1411) and the eponymous Yauri (1505–1531) and Kisagari (1531–1536) are in this note. Traditional (nominal) start: '
        '1411 (Tafiraulu made king of Gungun Kafa, enwiki). WorldStatesmen lists the 18th-century kings without years in the same order (Lafiya II to Mustafa '
        'Gazari) and dates Muhammadu Dan Ayi (Albishir) from March 1799, enwiki from 1793. Ends when Albishir pledged allegiance to the emir of Gwandu and '
        'became the first emir of Yauri (about 1810, Britannica; WorldStatesmen "1810 Within realm of Fulbe jihad"); Yauri then paid tribute to Gwandu as one '
        'of the western emirates (recorded, R1 a). Evidence tier B (I4 v1.24): no contemporary written record of Yauri\'s kings in the sources read before '
        'the 19th century, after the midpoint (1685).',
        '尼日尔河诸岛及两岸之说豪萨语王国亚乌里，由出自贡加瓦（雷谢）之王朝自宾亚乌里统治坎贝里等民族（英文维基《亚乌里埃米尔国》；大英百科《亚乌里》）。S312随X1297注意到，'
        '依I1—I4与V1—V3检验（D3 a）：圣战前亚乌里自行作战，仅自坎塔征服至18世纪中叶向凯比纳贡（大英百科）。自杰拉巴纳一世（1560年）起算，为英文维基王表（哈里斯《亚乌里王国史》）'
        '断档后首王，断档与16世纪中叶坎塔之征服相合；自塔菲拉乌卢（1411年）、同名之亚乌里（1505—1531年）与基萨加里（1531—1536年）诸王载于此注。传统（名义）起始：1411年'
        '（塔菲拉乌卢立为贡贡卡法王，英文维基）。WorldStatesmen按同一次序列18世纪诸王而无年代（自拉菲亚二世至穆斯塔法·加扎里），定穆罕默杜·丹阿伊（阿尔比希尔）始于1799年3月，'
        '英文维基作1793年。阿尔比希尔向关杜埃米尔效忠、成为亚乌里首位埃米尔（约1810年，大英百科；WorldStatesmen“1810年入富尔贝圣战范围”）而止；此后亚乌里作为西部诸埃米尔国之一'
        '向关杜纳贡（已记录，R1 a）。证据等级B（I4 v1.24）：所读资料中，19世纪以前无亚乌里诸王之同时代文字记载，在中点（1685年）之后。')],
    [P(1560, 1663, 'The Jerabana and Gimba kings under Kebbi', '凯比治下之杰拉巴纳与金巴诸王',
       'From Jerabana I (c. 1560): Yauri restored after Kanta\'s conquest, tribute to Kebbi, Gimba I, Kasafaugi, Jerabana II\'s long reign, until Gimba III (1663).',
       '自杰拉巴纳一世（约1560年）起：坎塔征服后亚乌里复立，向凯比纳贡，金巴一世，卡萨法乌吉，杰拉巴纳二世之长期在位，至金巴三世（1663年）止。'),
     P(1663, 1745, 'Short reigns and slave raids', '短促在位与掠奴',
       'From Gimba III (1663): a run of short reigns, Kada, Gandi and Lafiya II, slave raiding wearing down the kingdom, until Yanzu (1745).',
       '自金巴三世（1663年）起：一连串短促在位，卡达、甘迪与拉菲亚二世，掠奴削弱王国，至扬祖（1745年）止。'),
     P(1745, 1810, 'Free of Kebbi', '脱离凯比',
       'From Yanzu (1745): the tribute to Kebbi ended (mid-18th century), Suleiman Jarabana, Amadu Jarabana, Albishir (1793), until his allegiance to Gwandu (c. 1810).',
       '自扬祖（1745年）起：停止向凯比纳贡（18世纪中叶），苏莱曼·贾拉巴纳，阿马杜·贾拉巴纳，阿尔比希尔（1793年），至其向关杜效忠（约1810年）止。')],
    YA_SRC, 'X1297 (S301 D6 a) tested (D3 a): the Kingdom of Yauri before the jihad, c. 1560–1810, passes and is added (W12)')

ALL = [IGA, BON, KAL, NEM, OKR, OPO, DUK, CRK, NIN_, HAD, WUK, YAU]
SRC = {IGA: IG_SRC, BON: BO_SRC, KAL: KA_SRC, NEM: NE_SRC, OKR: OK_SRC, OPO: OP_SRC, DUK: DT_SRC, CRK: CT_SRC, NIN_: NI_SRC, HAD: HA_SRC, WUK: WU_SRC, YAU: YA_SRC}

for p_ in ALL:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ relations
d.add_relation(OPO, BON, 'split_from', start='1869', certainty=CT, source=OP_SRC,
               note_en='Jaja and the Anna Pepple house left Bonny after the battle of 1869 and founded Opobo (enwiki "Kingdom of Bonny", "Jaja of Opobo")',
               note_zh='1869年之战后贾贾与安娜·佩普尔商号离邦尼而建奥波博（英文维基《邦尼王国》《奥波博之贾贾》）')
d.add_relation(HAD, SOK, 'split_from', start='1851', certainty=PB, source=HA_SRC,
               note_en='Buhari renounced Hadejia\'s allegiance to Sokoto (1851, Britannica); declared a rebel by the vizier Abd al-Qadir (enwiki)',
               note_zh='布哈里宣布哈德贾不再效忠索科托（1851年，大英百科）；维齐尔阿卜杜·卡迪尔宣布其为叛者（英文维基）')
d.add_relation(HAD, SOK, 'merged_into', start='1863', certainty=PB, source=HA_SRC,
               note_en='Hadejia was brought back into the caliphate after Buhari\'s death (1863, Britannica)', note_zh='布哈里卒后哈德贾复归哈里发国（1863年，大英百科）')
d.add_relation(YAU, KEB, 'vassal_of', start='1561', end='1750', certainty=DI, source=YA_SRC,
               note_en='Conquered by Kanta in the mid-16th century; "although essentially independent after Kanta\'s death (c. 1561), paid tribute to Kebbi until the mid-18th century" (Britannica "Yauri")',
               note_zh='16世纪中叶为坎塔所征服；“坎塔卒（约1561年）后虽基本独立，仍向凯比纳贡至18世纪中叶”（大英百科《亚乌里》）')

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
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

# --- Igala: enwiki "Igala Kingdom" § List of Àtá = WorldStatesmen "Igala" (Ata)
rows(IGA, [
    ('Ameh Ocheje', '阿梅·奥切杰', 1835, 1856, EX, EX, PB, f'{EW}: "1835–1856: Amẹh Ocheje Ọm Ìtódó"; {WW} "1835 – 1856 Amoceje om Itodo", after Ekalaga (".... – 1835")',
     f'{EWZ}：“1835—1856年 阿梅·奥切杰·奥姆·伊托多”；{WWZ}作“1835—1856年 阿莫切杰·奥姆·伊托多”，继埃卡拉加（“…—1835年”）', 'monarch', dict(alt_name_en='Amoceje', alt_name_zh='阿莫切杰')),
    ('Akwu Odiba', '阿库·奥迪巴', 1856, 1870, EX, EX, PB, f'{EW}: "1856–1870: Akwu Odiba Ọm Ìdoko"; {WW} "1856 – 1870 Odiba om Idoko"', f'{EWZ}：“1856—1870年 阿库·奥迪巴·奥姆·伊多科”；{WWZ}作“1856—1870年 奥迪巴·奥姆·伊多科”'),
    ('Okoliko', '奥科利科', 1870, 1876, EX, EX, PB, f'{EW}: "1870–1876: Okolíko Ọm Onuchẹ"; {WW} "1870 – 1876 Okoliko om Onuce"', f'{EWZ}：“1870—1876年 奥科利科·奥姆·奥努切”；{WWZ}作“1870—1876年 奥科利科·奥姆·奥努切”'),
    ('Ameh Agah', '阿梅·阿加', 1876, 1900, EX, EX, PB, f'{EW}: "1876–1900: Amẹh Agah Ọm Ẹkẹlẹ Agah"; {WW} "1876 – 1900 Amaga om Ekalaga"; died 1900 (Seshat after Erim)',
     f'{EWZ}：“1876—1900年 阿梅·阿加·奥姆·埃凯莱·阿加”；{WWZ}作“1876—1900年 阿马加·奥姆·埃卡拉加”；卒于1900年（Seshat据埃里姆）', 'monarch', dict(alt_name_en='Amaga', alt_name_zh='阿马加'))],
    'title.ata')

# --- Bonny: enwiki "Kingdom of Bonny" § Rulers (table) = WorldStatesmen "Okolo-Ama"; the consul's regency of 1855–1861 (Anne Pepple, Ada Allison,
#     Captain Hart, Manilla Pepple; WorldStatesmen names Iloli, Dapu Adda Allison, Oju Adango Hart, Wogu Dappa and Jack Gboboitemegha) not entered as rows
rows(BON, [
    ('Awusa', '阿乌萨', 1759, 1760, EX, EX, PB, f'{EW} and {WW}: "1759 – 1760 Awusa \'King Halliday\'"; {WW} adds Igbani, Bupuor and Ipuor beside him', f'{EWZ}与{WWZ}：“1759—1760年 阿乌萨‘哈利迪王’”；{WWZ}另列伊巴尼、布普奥尔与伊普奥尔与之并立',
     'monarch', dict(alt_name_en='King Halliday', alt_name_zh='哈利迪王')),
    ('Perekule I', '佩雷库莱一世', 1760, '', EX, UN, PB, f'{EW} and {WW}: "1760 – 17.. Perekule I \'Captain Pepple\'", crowned by Chief Adapa Alagbariya, founder of the Pepple dynasty; end of reign not dated',
     f'{EWZ}与{WWZ}：“1760—17..年 佩雷库莱一世‘佩普尔船长’”，由阿达帕·阿拉格巴里亚酋长加冕，佩普尔王朝之祖；在位终年无考', 'monarch', dict(alt_name_en='Captain Pepple', alt_name_zh='佩普尔船长')),
    ('Fubara I Agbaa', '富巴拉一世·阿格巴', '', 1792, UN, EX, PB, f'{EW}: "– 1792 Fubara I Agbaa \'Manilla Pepple\'"; {WW} "17.. – 1792 Fubara I Agbaa Pepple"; start of reign not dated',
     f'{EWZ}：“—1792年 富巴拉一世·阿格巴‘曼尼拉·佩普尔’”；{WWZ}作“17..—1792年 富巴拉一世·阿格巴·佩普尔”；即位年无考', 'monarch', dict(alt_name_en='Manilla Pepple', alt_name_zh='曼尼拉·佩普尔')),
    ('Opubo', '奥普博', 1792, 1828, EX, EX, PB, f'{EW}: "1792 – 1828 Opubo \'Annie Pepple the Great\'"; {WW} "1792 – 1828 Opubo Fubara Pepple"', f'{EWZ}：“1792—1828年 奥普博‘大安妮·佩普尔’”；{WWZ}作“1792—1828年 奥普博·富巴拉·佩普尔”',
     'monarch', dict(alt_name_en='Annie Pepple the Great', alt_name_zh='大安妮·佩普尔')),
    ('Bereibibo', '贝雷伊比博', 1828, 1830, EX, EX, PB, f'{EW}: "1828 – 1830 Adumtaye-Bereibibo Adapa Bristol-Alagbariya (Pepple IV?)"; {WW} "1828 – 1830 Bere-ibibo Pepple"; then a regency (1830) of Ibaniburufigha and Maduka',
     f'{EWZ}：“1828—1830年 阿敦塔耶-贝雷伊比博·阿达帕·布里斯托尔-阿拉格巴里亚（佩普尔四世？）”；{WWZ}作“1828—1830年 贝雷-伊比博·佩普尔”；其后（1830年）伊巴尼布鲁菲加与马杜卡摄政'),
    ('William Dappa Pepple', '威廉·达帕·佩普尔', 1830, 1854, EX, EX, CT, f'{EW} and {WW}: "1830 – 23 Jan 1854 Dappa Perekule (1st time) (installed Jan 1837)"; deported by the British (1854)',
     f'{EWZ}与{WWZ}：“1830—1854年1月23日 达帕·佩雷库莱（第一次）（1837年1月即位礼）”；为英国放逐（1854年）', 'monarch', dict(alt_name_en='Dappa Perekule', alt_name_zh='达帕·佩雷库莱')),
    ('Alali', '阿拉利', 1830, 1836, EX, EX, PB, f'{WW}: "1830 – 1836 Alali -Regent [Opubo Anna Pepple]", for the young Dappa Perekule; not in {EW}', f'{WWZ}：“1830—1836年 阿拉利（摄政）[奥普博·安娜·佩普尔]”，为年幼之达帕·佩雷库莱摄政；{EWZ}未载',
     'regent', dict(title_id='title.regent')),
    ('Dapu Fubara II Pepple', '达普·富巴拉二世·佩普尔', 1854, 1855, EX, EX, CT, f'{EW} and {WW}: "23 Jan 1854 – 13 Aug 1855 Dapu Fubara II Pepple \'King Dappo\'", appointed in William\'s place; then the consul\'s regency (11 September 1855 – 18 August 1861)',
     f'{EWZ}与{WWZ}：“1854年1月23日—1855年8月13日 达普·富巴拉二世·佩普尔‘达波王’”，代威廉而立；其后为领事所设摄政（1855年9月11日—1861年8月18日）', 'monarch', dict(alt_name_en='King Dappo', alt_name_zh='达波王')),
    ('William Dappa Pepple', '威廉·达帕·佩普尔', 1861, 1866, EX, EX, CT, f'{EW} and {WW}: "18 Aug 1861 – 30 Sep 1866 William Dappa Pepple I (2nd time)", restored by the British', f'{EWZ}与{WWZ}：“1861年8月18日—1866年9月30日 威廉·达帕·佩普尔一世（第二次）”，英国复立之',
     'monarch', dict(alt_name_en='Dappa Perekule', alt_name_zh='达帕·佩雷库莱')),
    ('George Oruigbiji Pepple', '乔治·奥鲁伊格比吉·佩普尔', 1866, 1883, EX, EX, CT, f'{EW} and {WW}: "30 Sep 1866 – 14 Dec 1883 George Oruigbiji Pepple (1st time)", deposed; restored under the treaty of 1886 ({WW}: 22 January 1887), after this polity\'s end',
     f'{EWZ}与{WWZ}：“1866年9月30日—1883年12月14日 乔治·奥鲁伊格比吉·佩普尔（第一次）”，被废；依1886年条约复位（{WWZ}：1887年1月22日），在本政体终止之后')],
    'title.amanyanabo')

# --- Kalabari: enwiki "Kalabari Kingdom" § Independent state (Stewart 1989) for the rows, WorldStatesmen "Kalabari" in each note
KW_ = lambda y: (f'; {WW} "{y}"', f'；{WWZ}作“{y}”')
for en, zh, s, e, sp, ep, cert, ws, alt in [
        ('Mangi Suku', '曼吉·苏库', 1680, 1720, CI, CI, PB, 'c.1680 – c.1720 Mangi Suku', None),
        ('Igonibaw', '伊戈尼鲍', 1720, 1726, CI, CI, PB, '1720? – c.1726 Igonibaw', None),
        ('Ngbesa', '恩格贝萨', 1726, 1733, CI, CI, PB, 'c.1726 – c.1733 Ngbesa', None),
        ('Omuye', '奥穆耶', 1733, 1740, CI, CI, PB, 'c.1733 – c.1740 Omuye', None),
        ('Bokoye', '博科耶', 1740, 1745, CI, CI, PB, 'c.1740 – c.1745 Bokoye', None),
        ('Daba', '达巴', 1745, 1750, CI, CI, PB, 'c.1745 – c.1750 Daba', None),
        ('Kalagba', '卡拉格巴', 1750, 1770, CI, CI, PB, 'c.1750 – c.1770 Kalagba (d. 1769)', None),
        ('Amakiri I', '阿马基里一世', 1770, 1790, CI, CI, DI, 'c.1770 – 1775 Amakiri I (Amachree)', ('Amachree I', '阿马奇里一世')),
        ('Amakiri II', '阿马基里二世', 1790, 1835, CI, CI, DI, '1775 – 1782 Amakiri II (= Amakuru)', ('Amakuru', '阿马库鲁')),
        ('Karibo', '卡里博', 1835, 1863, CI, EX, DI, '1782 – Apr 1863 Amakiri III (= Karibo)', ('Amakiri III', '阿马基里三世')),
        ('Abbe Princewill', '阿贝·普林斯威尔', 1863, 1891, EX, EX, PB, 'Apr 1863 – 1900 Amakiri IV (= Abbe Princewill)', ('Amakiri IV', '阿马基里四世'))]:
    w_en, w_zh = KW_(ws)
    nen = f'{EW} (Stewart 1989): "{"c." if sp == CI else ""}{s} – {"c." if ep == CI else ""}{e if e != 1891 else "c.1900"}"' + w_en
    nzh = f'{EWZ}（斯图尔特1989年）：“{"约" if sp == CI else ""}{s}—{"约" if ep == CI else ""}{e if e != 1891 else "约1900"}年”' + w_zh
    if e == 1891:
        nen += '; entered to the protectorate government (1891), reigning on under British rule'
        nzh += '；录至保护地政府（1891年），此后在英国治下仍在位'
    if en == 'Amakiri I':
        nen += '; founder of the Amachree dynasty (enwiki: Alagoa dates him 1669–1757, elsewhere "died around 1800")'
        nzh += '；阿马奇里王朝之祖（英文维基：阿拉戈亚定为1669—1757年，另处称“约1800年卒”）'
    extra = dict(alt_name_en=alt[0], alt_name_zh=alt[1]) if alt else {}
    add(KAL, en, zh, s, e, cert, nen, nzh, 'title.amanyanabo', sp=sp, ep=ep, **extra)

# --- Nembe: enwiki "Nembe Kingdom" § Ogbolomabiri (table) = WorldStatesmen "Ogbolomab'iri"; Ebifa of Bassambiri (enwiki table and "Frederick William Koko")
NW_ = lambda y: (f'{EW} and {WW}: "{y}"', f'{EWZ}与{WWZ}：“{y}”')
for en, zh, s, e, ws, alt, xen, xzh in [
        ('Mingi I', '明吉一世', 1745, 1766, '1745 – 1766 Mingi I "the Great"', None, '', ''),
        ('Ikata Mingi II', '伊卡塔·明吉二世', 1766, 1788, '1766 – 1788 Ikata Mingi II', None, '', ''),
        ('Gboro Mingi III', '格博罗·明吉三世', 1788, 1800, '1788 – 1800 Gboro Mingi III', None, '', ''),
        ('Kulo Mingi IV', '库洛·明吉四世', 1800, 1832, '1800 – 1832 Kulo Mingi IV "King Forday"', ('King Forday', '福尔戴王'), '; Kuko in enwiki', '；英文维基作库科'),
        ('Amain Mingi V', '阿迈因·明吉五世', 1832, 1846, '1832 – 1846 Amain Mingi V "King Boy"', ('King Boy', '博伊王'), '', ''),
        ('Kuki', '库基', 1846, 1846, '1846 Kuki', None, '', ''),
        ('Kien Mingi VI', '基恩·明吉六世', 1846, 1863, '1846 – 1863 Kien Mingi VI', None, '', ''),
        ('Ockiya', '奥基亚', 1863, 1879, '1863 – 1879 Joshua Constantine Ockiya Mingi VII', ('Joshua Constantine Ockiya Mingi VII', '约书亚·康斯坦丁·奥基亚·明吉七世'),
         '; the throne then vacant 1879–1889', '；其后王位1879—1889年空缺'),
        ('Koko', '科科', 1889, 1895, '1889 – 1896 Frederick William Koko Mingi VIII (d. 1898)', ('Frederick William Koko Mingi VIII', '弗雷德里克·威廉·科科·明吉八世'),
         '; a Christian schoolteacher chosen by the Christian chiefs, led the Akassa raid (1895); entered to the British expedition (1895), deposed 1896, died in exile 1898',
         '；基督徒教师，由信基督教之诸酋推立，率阿卡萨袭击（1895年）；录至英国讨伐（1895年），1896年被废，1898年卒于流亡')]:
    nen, nzh = NW_(ws)
    extra = dict(alt_name_en=alt[0], alt_name_zh=alt[1]) if alt else {}
    add(NEM, en, zh, s, e, CT if s >= 1846 else PB, nen + xen, nzh + xzh, 'title.amanyanabo', sp=EX, ep=EX, **extra)
add(NEM, 'Ebifa', '埃比法', 1870, 1894, PB, f'{EW}: Bassambiri "1870 – 1894 Ebifa", "a coparcenary king, the elderly Ebifa, who ruled at Bassambiri and was Commander-in-Chief until his death in 1894" ("Frederick William Koko"); {WW} "1870 – 1894 Ebifa"; after Arisimo "King Peter" (to 1870)',
    f'{EWZ}：巴桑比里“1870—1894年 埃比法”，“共治之王、年迈之埃比法，统治巴桑比里，任统帅至1894年卒”（《弗雷德里克·威廉·科科》）；{WWZ}作“1870—1894年 埃比法”；继阿里西莫“彼得王”（至1870年）',
    'title.amanyanabo', sp=EX, ep=EX)

# --- Okrika: WorldStatesmen "Okrika" (Amanyanabo); no list in enwiki ("Okrika"); rows `probable`
OW_ = lambda y: (f'{WW} "{y}"; no list in {EW} ("Okrika")', f'{WWZ}作“{y}”；{EWZ}（《奥克里卡》）无王表')
for en, zh, s, e, sp, ep, ws, role, title in [
        ('Boka Ado II', '博卡·阿多二世', 1690, 1750, CI, CI, 'c.1690 – c.1750 Boka Ado II', 'monarch', 'title.amanyanabo'),
        ('Okpokorubu Dokube Ado III', '奥克波科鲁布·多库贝·阿多三世', 1750, 1760, CI, CI, 'c.1750 – c.1760 Okpokorubu Dokube Ado III', 'monarch', 'title.amanyanabo'),
        ('Nemiduko Ado IV', '内米杜科·阿多四世', 1760, 1815, CI, CI, 'c.1760 – c.1815 Nemiduko Ado IV', 'monarch', 'title.amanyanabo'),
        ('Ebete', '埃贝特', 1815, 1832, CI, EX, 'c.1815 – 1832 Regency - Ebete', 'regent', 'title.regent'),
        ('Mianene', '米亚内内', 1815, 1830, CI, EX, 'c.1815 – 1832 Regency - Mianene (to 1830)', 'regent', 'title.regent'),
        ('Fibika Ado V', '菲比卡·阿多五世', 1832, 1874, EX, EX, '1832 – 1874 Fibika Ado V; then a regency 1874 – 1876', 'monarch', 'title.amanyanabo'),
        ('Ibanichuka Ado VI', '伊巴尼丘卡·阿多六世', 1876, 1891, EX, EX, '1876 – 1896 Ibanichuka Ado VI', 'monarch', 'title.amanyanabo')]:
    nen, nzh = OW_(ws)
    if e == 1891:
        nen += '; entered to the protectorate government (1891)'
        nzh += '；录至保护地政府（1891年）'
    add(OKR, en, zh, s, e, PB, nen, nzh, title, sp=sp, ep=ep, role=role)

# --- Opobo: enwiki "Opobo" § Rulers = WorldStatesmen "Opobo"
add(OPO, 'Jaja', '贾贾', 1869, 1887, CT, f'{EW}: "25 December 1870 – September 1887 Jubo Jubogha \'Jaja I\'"; {WW} "25 Dec 1870 – 19 Sep 1887"; leader of the Anna Pepple house from Bonny and founder of Opobo (1869); seized and deported by the British (1887), died 1891',
    f'{EWZ}：“1870年12月25日—1887年9月 朱博·朱博加‘贾贾一世’”；{WWZ}作“1870年12月25日—1887年9月19日”；自邦尼率安娜·佩普尔商号建奥波博（1869年）；为英国扣押放逐（1887年），1891年卒',
    'title.amanyanabo', sp=EX, ep=EX, alt_name_en='Jubo Jubogha', alt_name_zh='朱博·朱博加')

# --- Duke Town: enwiki "Duke Town" § Independent rulers = WorldStatesmen "Akwa Akpa" (Edidem) to 1879; then the lists differ (WorldStatesmen: Basil
#     Ebrero 1879, Eyo Honesty VII 1879–1892, Orok Edem 1892–1896; enwiki: Orok Edem 1880–1896): the rows follow enwiki
DW_ = lambda e_, w_: (f'{EW}: "{e_}"; {WW} "{w_}"', f'{EWZ}：“{e_}”；{WWZ}作“{w_}”')
for en, zh, s, e, sp, ep, e_, w_, alt, cert in [
        ('Ekpenyong Offiong Okoho', '埃克彭永·奥菲昂·奥科霍', 1786, 1805, EX, EX, 'Ekpenyong Offiong Okoho (1786–1805)', '1786 – 1805 Ekpenyong Offiong Okoho', None, PB),
        ('Eyamba III', '埃扬巴三世', 1805, 1814, EX, EX, 'Ekpenyong Effiom Okoho Eyamba III (1805–1814)', '1805 – 1814 Ekpenyong Effiom Okoho Eyamba III', ('Ekpenyong Effiom Okoho', '埃克彭永·埃菲奥姆·奥科霍'), PB),
        ('Effiom Edem', '埃菲奥姆·埃德姆', 1814, 1834, EX, EX, 'Effiom Edem Ekpo Effiom I Eyamba IV (1814–1834)', '1814 – 14 Oct 1834 ... Eyamba IV ("the Great Duke")', ('Great Duke Ephraim', '大埃弗雷姆公爵'), CT),
        ('Eyamba V', '埃扬巴五世', 1834, 1847, EX, EX, 'Edem Ekpenyong Offiong Okoho Eyamba V (1834–1847)', '1834 – 1847 Edem Ekpenyong Offiong Okoho Eyamba V', ('Edem Ekpenyong Offiong Okoho', '埃德姆·埃克彭永·奥菲昂·奥科霍'), CT),
        ('Archibong I', '阿奇邦一世', 1849, 1852, EX, EX, 'Efio-Okoho Asibong Ekpo (May 1849 – February 1852)', 'May 1849 – 4 Feb 1852 Effiom Okoho Asibong I Ekpo Minika', ('Effiom Okoho Asibong', '埃菲奥姆·奥科霍·阿西邦'), CT),
        ('Duke Ephraim II', '埃弗雷姆二世', 1852, 1858, EX, EX, 'Ededem Effiom II (April 1852 – August 1858)', 'Apr 1852 – Aug 1858 Ededem Effiom II', ('Ededem Effiom II', '埃德德姆·埃菲奥姆二世'), CT),
        ('Archibong II', '阿奇邦二世', 1859, 1872, EX, EX, 'Eyo Asibong II (March 1859 – August 1872)', 'Mar 1859 – 26 Aug 1872 Eyo Asibong II', ('Eyo Asibong II', '埃约·阿西邦二世'), CT),
        ('Archibong III', '阿奇邦三世', 1872, 1879, EX, EX, 'Edem Asibong III Eyamba VIII (1872 – May 1879); crowned 1878 with regalia sent by Queen Victoria', '1872 – 5 May 1879 Edem Asibong III Eyamba VIII', ('Edem Asibong III', '埃德姆·阿西邦三世'), CT),
        ('Orok Edem', '奥罗克·埃德姆', 1880, 1891, EX, EX, 'Orok Edem-Odo Eyamba IX (1880–1896)', '1892 – 19 Nov 1896 Orok Edem Eyamba IX (Duke Ephraim V), after Basil Ebrero (1879) and Eyo Honesty VII (1879 – 26 Mar 1892)', ('Duke Ephraim V', '埃弗雷姆五世'), DI)]:
    nen, nzh = DW_(e_, w_)
    if en == 'Eyamba V':
        nen += '; on his death the Duke Town chiefs chose Archibong Duke, against the proposal to make King Eyo sole ruler (enwiki)'
        nzh += '；其卒后公爵镇诸酋拒以埃约王为唯一统治者之议，另选阿奇邦·杜克（英文维基）'
    if e == 1891:
        nen += '; entered to the protectorate government (1891)'
        nzh += '；录至保护地政府（1891年）'
    extra = dict(alt_name_en=alt[0], alt_name_zh=alt[1]) if alt else {}
    add(DUK, en, zh, s, e, cert, nen, nzh, 'title.edidem', sp=sp, ep=ep, **extra)

# --- Creek Town: WorldStatesmen "Obioko" (Edidem); enwiki "Eyo Honesty II" for his reign; short reigns of 1871 (the regent Nsa Okoho Eyo Nsa) in a note
CW_ = lambda y: (f'{WW} "{y}"', f'{WWZ}作“{y}”')
for en, zh, s, e, ws, cert, xen, xzh in [
        ('Eyo Honesty I', '埃约·霍内斯蒂一世', 1790, 1820, '1790 – 1820 Eyo Honesty I', PB, '; then vacant 1820 – 1835', '；其后1820—1835年空缺'),
        ('Eyo Honesty II', '埃约·霍内斯蒂二世', 1835, 1858, '1835 – 1858 Eyo Honesty II', CT, f'; {EW} "Eyo Honesty II": ruler of Creek Town from 1835 until his death on 3 December 1858', f'；{EWZ}《埃约·霍内斯蒂二世》：1835年起统治克里克镇，至1858年12月3日卒'),
        ('Eyo Honesty III', '埃约·霍内斯蒂三世', 1858, 1861, '1858 – May 1861 Eyo Honesty III', CT, f'; his son Eyo Eyo Ita ({EW}); then vacant May 1861 – 1865', f'；其子埃约·埃约·伊塔（{EWZ}）；其后1861年5月—1865年空缺'),
        ('Eyo Honesty IV', '埃约·霍内斯蒂四世', 1865, 1871, '1865 – Jun 1871 Eyo Honesty IV', PB, '; then the regent Nsa Okoho Eyo Nsa (1871)', '；其后摄政恩萨·奥科霍·埃约·恩萨（1871年）'),
        ('Eyo Honesty V', '埃约·霍内斯蒂五世', 1871, 1871, '1871 Eyo Honesty V', PB, '', ''),
        ('Eyo Honesty VI', '埃约·霍内斯蒂六世', 1871, 1874, '1871 – 1874 Eyo Honesty VI', PB, '', ''),
        ('Eyo Honesty VII', '埃约·霍内斯蒂七世', 1874, 1891, '1874 – 1892 Eyo Honesty VII', PB, '; entered to the protectorate government (1891)', '；录至保护地政府（1891年）')]:
    nen, nzh = CW_(ws)
    add(CRK, en, zh, s, e, cert, nen + xen, nzh + xzh, 'title.edidem', sp=EX, ep=EX)

# --- Ningi: enwiki "Ningi, Nigeria" § List of rulers and WorldStatesmen "Ningi" (Emir, Mallam)
for en, zh, s, e, ew, ws, cert in [
        ('Hamza', '哈姆扎', 1847, 1849, '1847–1849', '1827 – 1850', DI),
        ('Ahmadu', '艾哈迈杜', 1850, 1855, '1850–1855', '1850 – 1855', PB),
        ('Abubakar Dan Maji', '阿布巴卡尔·丹马吉', 1855, 1870, '1855–1870 Abubakar Danmaje', '1855 – 1870 Dan Maji dan Hamza (d. 1870)', PB),
        ('Haruna Karami', '哈鲁纳·卡拉米', 1870, 1886, '1870–1886', '1870 – 1886 Haruna I Karami (d. 1886)', PB),
        ('Abubakar Gajigi', '阿布巴卡尔·加吉吉', 1886, 1890, '1886–1890', '1886 – 1890 Abubakar II Gajigi', PB),
        ('Usman Danyaya', '乌斯曼·丹亚亚', 1890, 1902, '1890–1902', '1890 – 1902 Usman Danyaya (d. 1902)', PB)]:
    add(NIN_, en, zh, s, e, cert, f'{EW} "Ningi, Nigeria": "{ew}"; {WW} "{ws}"', f'{EWZ}《宁吉（尼日利亚）》：“{ew}”；{WWZ}作“{ws}”', 'title.malam',
        sp=CI if en == 'Hamza' else EX, ep=EX)

# --- Hadejia: WorldStatesmen "Hadejia" (Sarkin Hadejia, emir); Britannica "Buhari"; enwiki "Abd al-Qadir (Sokoto)"
add(HAD, 'Buhari', '布哈里', 1851, 1863, PB, f'{WW}: "1848 – 1851 Buhari dan Sambo Digimsa (1st time) (d. 1863)", "1852 – 1863 Buhari dan Sambo Digimsa (2nd time)"; Britannica: "reigned 1848–50, 1851–63"; entered from his break with Sokoto (1851)',
    f'{WWZ}：“1848—1851年 布哈里·丹·桑博·迪吉姆萨（第一次）（卒于1863年）”，“1852—1863年（第二次）”；大英百科：“1848—1850、1851—1863年在位”；自其与索科托决裂（1851年）录起',
    'title.emir', sp=EX, ep=EX, alt_name_en='Bukhari', alt_name_zh='布哈里')

# --- Wukari: WorldStatesmen "Wukari" (Aku Uka) for the rows; enwiki "Wukari Federation" (table) in each note (the reigns `disputed`)
for en, zh, s, e, ws, ew, alt in [
        ('Angyu Zikenyu', '安久·齐肯尤', 1820, 1854, '1820 – 1854 Angyu Zikenyu', '1833–1845 Zikenyu Tsokwa Tasefu', None),
        ('Agbu Manu I', '阿格布·马努一世', 1854, 1866, '1854 – 1866 Agbu Manu I', '1845–1860 Agbumanu I Agbu', None),
        ('Ashu Manu II', '阿舒·马努二世', 1866, 1871, '1866 – 1871 Ashu Manu II', '1860–1871 Ashumanu II Jibo Kindonya', None),
        ('Agudu Manu', '阿古杜·马努', 1871, 1900, '1871 – 1902 Agudu Manu', '1871–1903 Awudumanu I Abite', ('Awudumanu I', '阿武杜马努一世'))]:
    nen, nzh = f'{WW} "{ws}"; {EW} "{ew}"', f'{WWZ}作“{ws}”；{EWZ}作“{ew}”'
    if e == 1900:
        nen += '; entered to the British protectorate (1900)'
        nzh += '；录至英国保护（1900年）'
    extra = dict(alt_name_en=alt[0], alt_name_zh=alt[1]) if alt else {}
    add(WUK, en, zh, s, e, DI, nen, nzh, 'title.aku_uka', sp=CI if s == 1820 else EX, ep=EX, **extra)

# --- Yauri: enwiki "Yauri Emirate" § kings list (Harris) for the rows; WorldStatesmen "Yawuri" (undated before 1799) in the notes from Lafiya II
YW = {'Lafiya II': 'Lafiya II', 'Yanzu': 'Yanazu', 'Umaru Gandi': '`Umaru Gamdi', 'Suleiman Jarabana': 'Sulaymana Jerabana', 'Aliyu Lafiya': '`Aliyu Lafiya',
      'Amadu Jarabana': 'Ahmadu Jerabana', 'Shu\'aibu Madara': 'Shu`aybu Madara', 'Mustafa Gazari': '.... – 1799 Mustafa Gazari'}
for en, zh, s, e in [
        ('Jerabana I', '杰拉巴纳一世', 1560, 1572), ('Gimba I', '金巴一世', 1572, 1600), ('Gimba II', '金巴二世', 1600, 1601), ('Kasafaugi', '卡萨法乌吉', 1601, 1620),
        ('Jerabana II', '杰拉巴纳二世', 1620, 1663), ('Gimba III', '金巴三世', 1663, 1663), ('Kasagurbi', '卡萨古尔比', 1663, 1665), ('Kana', '卡纳', 1665, 1666),
        ('Janrina', '詹里纳', 1666, 1670), ('Dutsi', '杜奇', 1670, 1674), ('Lafiya I', '拉菲亚一世', 1674, 1675), ('Kada', '卡达', 1675, 1689),
        ('Gandi', '甘迪', 1689, 1709), ('Dan Ibrahim', '丹易卜拉欣', 1709, 1714), ('Muhammadu', '穆罕默杜', 1714, 1723), ('Lafiya II', '拉菲亚二世', 1723, 1745),
        ('Yanzu', '扬祖', 1745, 1745), ('Umaru Gandi', '乌马鲁·甘迪', 1745, 1748), ('Suleiman Jarabana', '苏莱曼·贾拉巴纳', 1748, 1770),
        ('Aliyu Lafiya', '阿利尤·拉菲亚', 1770, 1773), ('Amadu Jarabana', '阿马杜·贾拉巴纳', 1773, 1790), ('Shu\'aibu Madara', '舒艾布·马达拉', 1790, 1790),
        ('Mustafa Gazari', '穆斯塔法·加扎里', 1790, 1793), ('Muhammadu Albishir', '穆罕默杜·阿尔比希尔', 1793, 1810)]:
    enw = 'Lafiya' if en == 'Lafiya I' else en
    nen, nzh = f'{EW} (Harris): "{s} – {e} {enw}"', f'{EWZ}（哈里斯）：“{s}—{e}年 {zh}”'
    if en in YW:
        nen += f'; {WW} names him without years ("{YW[en]}") in the same order'
        nzh += f'；{WWZ}以同一次序列之而无年代（“{YW[en]}”）'
    elif en == 'Muhammadu Albishir':
        nen += f' ("1793 – 1838 Muhammadu Albashir Dan A\'i"); {WW} "Mar 1799 – Nov 1829 Muhammadu Dan Ayi dan Ahmadu Jerabana (Albishir)"; entered to his allegiance to Gwandu (c. 1810), reigning on as the first emir'
        nzh += f'（“1793—1838年 穆罕默杜·阿尔巴希尔·丹阿伊”）；{WWZ}作“1799年3月—1829年11月 穆罕默杜·丹阿伊·丹·艾哈迈杜·杰拉巴纳（阿尔比希尔）”；录至其效忠关杜（约1810年），此后为首位埃米尔仍在位'
    else:
        nen += f'; {WW} has no names before Lafiya II'
        nzh += f'；{WWZ}于拉菲亚二世以前无名'
    if en == 'Jerabana I':
        nen += '; the first king after the break in the list (Kisagari to 1536), which coincides with Kanta\'s conquest (Britannica)'
        nzh += '；王表断档（基萨加里至1536年）后首王，断档与坎塔之征服相合（大英百科）'
    extra = dict(alt_name_en='Dan Ayi', alt_name_zh='丹阿伊') if en == 'Muhammadu Albishir' else {}
    add(YAU, en, zh, s, e, PB if s >= 1723 else DI, nen, nzh, 'title.sarkin', sp=CI if s == 1560 else EX, ep=CI if e == 1810 else EX, **extra)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
DELTA_GOV = ('gov.mon', 'An amanyanabo chosen from the royal house with the heads of the trading (canoe) houses, each ruling his own house (enwiki)',
             '自王族推立之阿曼亚纳博，与各商业（独木舟）商号首领共治，各首领自治其商号（英文维基）')
GOV = {IGA: ('gov.mon.elective', 'An Ata chosen in turn from four royal houses and confirmed by the Igala Mela kingmakers, with the Ach\'adu as chief minister (enwiki)',
             '自四王族轮流推立、经伊加拉梅拉拥立者确认之阿塔，以阿查杜为首席大臣（英文维基）'),
       BON: DELTA_GOV, KAL: DELTA_GOV, NEM: DELTA_GOV, OKR: DELTA_GOV,
       OPO: ('gov.mon', 'King Jaja over the war-canoe houses of Opobo (enwiki)', '贾贾王统领奥波博诸战船商号（英文维基）'),
       DUK: ('gov.mon', 'An Edidem of the Duke and Eyamba houses, holding the highest grades of the Ekpe society (enwiki "Eyamba V")', '出自公爵与埃扬巴两家之埃迪德姆，据埃克佩会社最高等级（英文维基《埃扬巴五世》）'),
       CRK: ('gov.mon', 'An Edidem of the Eyo Honesty house, with the Ekpe society', '出自埃约·霍内斯蒂家族之埃迪德姆，与埃克佩会社'),
       NIN_: ('gov.mon', 'A malam (later styled emir) of Hamza\'s house over the malams and the hill peoples (WorldStatesmen; Africa abstract)', '哈姆扎家族之马拉姆（后称埃米尔）统领诸学者与山民（WorldStatesmen；《非洲》摘要）'),
       HAD: ('gov.mon', 'An emir of the Fulani house of Hadejia ruling without the caliph\'s investiture', '哈德贾富拉尼王族之埃米尔，未受哈里发授职而治'),
       WUK: ('gov.mon', 'A sacral Aku Uka, son of a god, ruling through the Abo and the court titles (enwiki)', '神圣之阿库·乌卡，神之子，经阿博及宫廷诸职施治（英文维基）'),
       YAU: ('gov.mon', 'A Sarkin Yauri of the royal house with Hausa court titles (enwiki; Britannica)', '王族之亚乌里王，设豪萨宫廷诸职（英文维基；大英百科）')}
LANG = {IGA: ('lang.igala', 'Igala', '伊加拉语'), BON: ('lang.kalabari', 'Ibani (an Eastern Ijo variety close to Kalabari)', '伊巴尼语（近卡拉巴里语之东伊乔变体）'),
        KAL: ('lang.kalabari', 'Kalabari', '卡拉巴里语'), NEM: ('lang.nembe', 'Nembe (Southeast Ijo)', '嫩贝语（东南伊乔语）'),
        OKR: ('lang.kalabari', 'Okrika (Kirike), mutually intelligible with Kalabari and Ibani (enwiki)', '奥克里卡语（基里凯），与卡拉巴里语及伊巴尼语可互通（英文维基）'),
        OPO: ('lang.kalabari', 'Ibani, as in Bonny', '伊巴尼语，同邦尼'), DUK: ('lang.efik', 'Efik', '埃菲克语'), CRK: ('lang.efik', 'Efik', '埃菲克语'),
        NIN_: ('lang.hausa', 'Hausa of the malams; the hill peoples spoke their own languages (Gamo-Ningi and others)', '诸学者之豪萨语；山民各操其语（加莫-宁吉语等）'),
        HAD: ('lang.hausa', 'Hausa', '豪萨语'), WUK: ('lang.wapan', 'Wapan (Jukun of Wukari)', '瓦潘语（武卡里朱昆语）'), YAU: ('lang.hausa', 'Hausa at court', '宫廷用豪萨语')}
ETH = {IGA: ('eth.igala', 'the Igala', '伊加拉人'), BON: ('eth.ijaw', 'the Ibani Ijaw', '伊巴尼伊乔人'), KAL: ('eth.ijaw', 'the Kalabari Ijaw', '卡拉巴里伊乔人'),
       NEM: ('eth.ijaw', 'the Nembe Ijaw', '嫩贝伊乔人'), OKR: ('eth.ijaw', 'the Okrika Ijaw', '奥克里卡伊乔人'),
       OPO: ('eth.ijaw', 'the Ibani Ijaw of the Anna Pepple house, Jaja himself Igbo-born and adopted (enwiki)', '安娜·佩普尔商号之伊巴尼伊乔人，贾贾本人生为伊博人而被收养（英文维基）'),
       DUK: ('eth.efik', 'the Efik', '埃菲克人'), CRK: ('eth.efik', 'the Efik', '埃菲克人'),
       NIN_: ('eth.hausa', 'the Hausa malams, over Butawa, Warjawa and other hill peoples', '豪萨学者，统领布塔瓦、瓦尔贾瓦等山民'),
       HAD: ('eth.fula', 'the Fulani house of Hadejia over Hausa and Kanuri subjects', '哈德贾富拉尼王族，统治豪萨与卡努里臣民'),
       WUK: ('eth.jukun', 'the Jukun', '朱昆人'), YAU: ('eth.hausa', 'a Gungawa (Reshe) dynasty assimilated to the Hausa (enwiki)', '同化于豪萨之贡加瓦（雷谢）王朝（英文维基）')}
REL = {IGA: ('rel.igala_religion', 'official', 'Igala religion, the Ata its spiritual head (enwiki)', '伊加拉宗教，阿塔为其宗教首领（英文维基）'),
       BON: ('rel.ijaw_religion', 'official', 'Ijaw religion; the monitor lizard Bonny\'s deity until 1867 (enwiki)', '伊乔宗教；巨蜥为邦尼之神至1867年（英文维基）'),
       KAL: ('rel.ijaw_religion', 'official', 'Ijaw religion; Awoamenakaso the mother of the Kalabari deities (enwiki)', '伊乔宗教；阿沃阿梅纳卡索为卡拉巴里诸神之母（英文维基）'),
       NEM: ('rel.ijaw_religion', 'official', 'Ijaw religion; Christianity at Ogbolomabiri from 1867 (enwiki)', '伊乔宗教；1867年起奥格博洛马比里有基督教（英文维基）'),
       OKR: ('rel.ijaw_religion', 'official', 'Ijaw religion; Finibeso the chief god (enwiki "Okrika")', '伊乔宗教；菲尼贝索为主神（英文维基《奥克里卡》）'),
       OPO: ('rel.ijaw_religion', 'official', 'Ijaw religion; Jaja barred missionaries (enwiki)', '伊乔宗教；贾贾拒传教士（英文维基）'),
       DUK: ('rel.efik_religion', 'official', 'Efik religion and the Ekpe society', '埃菲克宗教与埃克佩会社'),
       CRK: ('rel.efik_religion', 'official', 'Efik religion and the Ekpe society', '埃菲克宗教与埃克佩会社'),
       NIN_: ('rel.islam', 'ruling', 'Islam of the malams; the hill peoples kept their own religions', '诸学者之伊斯兰教；山民保有其宗教'),
       HAD: ('rel.sunni_islam', 'official', 'Sunni Islam (Maliki)', '伊斯兰教逊尼派（马立克派）'),
       WUK: ('rel.jukun_religion', 'official', 'Jukun religion and sacral kingship (enwiki)', '朱昆宗教与神圣王权（英文维基）'),
       YAU: ('rel.islam', 'ruling', 'Islam at court', '宫廷之伊斯兰教')}
CAP = {IGA: [('place.idah', 'Idah', '伊达', None, None)], BON: [('place.bonny', 'Bonny (Okoloama)', '邦尼（奥科洛阿马）', None, None)],
       KAL: [('place.elem_kalabari', 'Elem Kalabari', '埃莱姆卡拉巴里', None, 1882), ('place.abonnema', 'Abonnema', '阿邦内马', 1882, 1884), ('place.buguma', 'Buguma', '布古马', 1884, None)],
       NEM: [('place.nembe', 'Nembe (Ogbolomabiri)', '嫩贝（奥格博洛马比里）', None, None)], OKR: [('place.okrika', 'Okrika (Kirike)', '奥克里卡（基里凯）', None, None)],
       OPO: [('place.opobo', 'Opobo', '奥波博', None, None)], DUK: [('place.calabar', 'Duke Town', '公爵镇', None, None)], CRK: [('place.creek_town', 'Creek Town', '克里克镇', None, None)],
       NIN_: [('place.ningi', 'Old Ningi in the Kabara hills', '卡巴拉山中之旧宁吉', None, None)], HAD: [('place.hadejia', 'Hadejia', '哈德贾', None, None)],
       WUK: [('place.wukari', 'Wukari (from 1855; the earlier seat not located in the sources read)', '武卡里（1855年起；此前驻地所读资料未能确定）', 1855, None)],
       YAU: [('place.bin_yauri', 'Bin Yauri (Birnin Yauri), on the island', '岛上之宾亚乌里（比尔宁亚乌里）', None, None)]}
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
            A(pid_, 'capital', cap, 'seat', cs or s_, ce or e_, cen, czh, cert=CT if pid_ not in (WUK,) else PB)
A(NIN_, 'religion', 'rel.african_traditional', 'majority', 1847, 1902, 'The traditional religions of the Butawa, Warjawa and other hill peoples (rough estimate)', '布塔瓦、瓦尔贾瓦等山民之传统宗教（粗略估计）', cert=DI, primary=F)
A(YAU, 'religion', 'rel.hausa_animism', 'majority', 1560, 1810, 'The traditional religions of the Kamberi, Gungawa and Hausa commoners (rough estimate)', '坎贝里、贡加瓦与豪萨平民之传统宗教（粗略估计）', cert=DI, primary=F)
A(YAU, 'language', 'lang.reshe', 'major', 1560, 1810, 'Reshe of the Gungawa islanders (rough estimate)', '贡加瓦岛民之雷谢语（粗略估计）', cert=DI, primary=F)
A(OPO, 'language', 'lang.igbo', 'major', 1869, 1887, 'Igbo of the house slaves and the hinterland markets (rough estimate)', '商号奴隶与内陆市场之伊博语（粗略估计）', cert=DI, primary=F)
A(HAD, 'ethnic_group', 'eth.hausa', 'majority', 1851, 1863, 'Hausa subjects of the old kingdom of Biram (rough estimate)', '旧比拉姆王国之豪萨臣民（粗略估计）', cert=DI, primary=F)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (IGA, 'alternative', 'Igala Land', '伊加拉地区', 1835, 1900, 'Anẹ Igáláà (enwiki)', '阿内·伊加拉（英文维基）'),
        (IGA, 'alternative', 'Idah', '伊达', 1835, 1900, 'After its capital; also Iddah, Attah\'s kingdom in European accounts', '以其都城为名；欧洲记述亦作Iddah、阿塔之王国'),
        (BON, 'alternative', 'Grand Bonny', '大邦尼', 1759, 1886, 'Also Ibani, Ubani, Okoloama ("curlew town") (enwiki; WorldStatesmen "Okolo-Ama")', '亦作伊巴尼、乌巴尼、奥科洛阿马（“杓鹬城”）（英文维基；WorldStatesmen“奥科洛-阿马”）'),
        (KAL, 'alternative', 'New Calabar', '新卡拉巴尔', 1680, 1891, 'The European name; also Elem Kalabari (enwiki)', '欧洲人之称；亦作埃莱姆卡拉巴里（英文维基）'),
        (NEM, 'alternative', 'Brass', '布拉斯', 1745, 1895, 'The European name of the Nembe state in the treaties of 1884 and 1886 (enwiki "Brass River")', '1884、1886年条约中嫩贝国之欧洲名称（英文维基《布拉斯河》）'),
        (OKR, 'alternative', 'Wakirike', '瓦基里凯', 1690, 1891, 'Also Kirike, Okirika (enwiki)', '亦作基里凯、奥基里卡（英文维基）'),
        (DUK, 'alternative', 'Akwa Akpa', '阿夸阿克帕', 1786, 1891, 'Also Atakpa; "Old Calabar" in British usage (enwiki; WorldStatesmen)', '亦作阿塔克帕；英国人称“旧卡拉巴尔”（英文维基；WorldStatesmen）'),
        (CRK, 'alternative', 'Obioko', '奥比奥科', 1790, 1891, 'Also Ikot Itunko (enwiki "Duke Town"; WorldStatesmen)', '亦作伊科特伊通科（英文维基《公爵镇》；WorldStatesmen）'),
        (WUK, 'alternative', 'Wukari Federation', '武卡里联邦', 1820, 1900, 'The name of the traditional state (enwiki); also the Jukun kingdom, Kororofa', '传统国家之名（英文维基）；亦称朱昆王国、科罗罗法'),
        (YAU, 'alternative', 'Yawuri', '亚武里', 1560, 1810, 'Also Kasar Yauri (enwiki; WorldStatesmen)', '亦作亚乌里之地（英文维基；WorldStatesmen）'),
        (HAD, 'alternative', 'Emirate of Hadejia', '哈德贾埃米尔国', 1851, 1863, 'The emirate outside the caliphate (Britannica)', '哈里发国外之埃米尔国（大英百科）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer for any of them
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh):
    return (a, ay, 'estimate', W, DI, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', W, DI, pen, pzh)
DLT = ('a delta city-state: the town and its trading creeks; no published figure', '三角洲城邦：城镇及其贸易水道；无公开数字')
EFK = ('an Efik town and its farms; no published figure', '埃菲克城镇及其农地；无公开数字')
SAV = ('the Middle Belt savanna, about 10–20 per km²; no published figure', '中部地带稀树草原，每平方公里约10—20人；无公开数字')
MEAS = {
    IGA: [E(12, 1850, 'Igala land east of the confluence', '汇流处以东之伊加拉地区', 0.2, 1850, *SAV),
          E(12, 1890, 'Igala land under the Niger Company\'s posts', '尼日尔公司商站下之伊加拉地区', 0.22, 1890, *SAV)],
    BON: [E(1, 1780, 'Bonny island and its creeks', '邦尼岛及其水道', 0.02, 1780, *DLT),
          E(1, 1810, 'Bonny and its creeks', '邦尼及其水道', 0.025, 1810, *DLT),
          E(1, 1840, 'Bonny and its creeks', '邦尼及其水道', 0.025, 1840, *DLT),
          E(1, 1860, 'Bonny and its creeks', '邦尼及其水道', 0.025, 1860, *DLT),
          E(0.8, 1875, 'Bonny after the loss of the Imo markets to Opobo', '伊莫河市场为奥波博所夺后之邦尼', 0.02, 1875, *DLT)],
    KAL: [E(1.2, 1720, 'Elem Kalabari and the New Calabar river', '埃莱姆卡拉巴里与新卡拉巴尔河', 0.015, 1720, *DLT),
          E(1.5, 1800, 'Kalabari and its river markets', '卡拉巴里及其河上市场', 0.02, 1800, *DLT),
          E(1.5, 1850, 'Kalabari and its river markets', '卡拉巴里及其河上市场', 0.025, 1850, *DLT),
          E(1.5, 1870, 'Kalabari and the Sombreiro and New Calabar rivers', '卡拉巴里与松布雷罗河、新卡拉巴尔河', 0.025, 1870, *DLT),
          E(1.2, 1886, 'Abonnema, Buguma and Bakana', '阿邦内马、布古马与巴卡纳', 0.025, 1886, *DLT)],
    NEM: [E(1, 1770, 'Nembe and the Brass river', '嫩贝与布拉斯河', 0.01, 1770, *DLT),
          E(1.5, 1820, 'Nembe, Bassambiri and the Brass river', '嫩贝、巴桑比里与布拉斯河', 0.015, 1820, *DLT),
          E(1.5, 1860, 'Nembe and Twon-Brass', '嫩贝与特翁-布拉斯', 0.02, 1860, *DLT),
          E(1.5, 1890, 'Nembe and Twon-Brass', '嫩贝与特翁-布拉斯', 0.02, 1890, *DLT)],
    OKR: [E(0.5, 1750, 'the nine towns of Okrika', '奥克里卡九镇', 0.01, 1750, *DLT),
          E(0.5, 1850, 'the nine towns of Okrika', '奥克里卡九镇', 0.012, 1850, *DLT),
          E(0.5, 1885, 'the nine towns of Okrika', '奥克里卡九镇', 0.015, 1885, *DLT)],
    OPO: [E(2, 1878, 'Opobo and the Imo river markets', '奥波博与伊莫河市场', 0.03, 1878, *DLT)],
    DUK: [E(1, 1800, 'Duke Town and its farms and markets on the Calabar and Cross rivers', '公爵镇及其于卡拉巴尔河与克罗斯河之农地市场', 0.015, 1800, *EFK),
          E(1, 1825, 'Duke Town under Great Duke Ephraim', '大埃弗雷姆公爵时之公爵镇', 0.02, 1825, *EFK),
          E(1, 1840, 'Duke Town', '公爵镇', 0.02, 1840, *EFK),
          E(1, 1860, 'Duke Town', '公爵镇', 0.02, 1860, *EFK),
          E(1, 1885, 'Duke Town, seat of the protectorate', '保护地驻地公爵镇', 0.02, 1885, *EFK)],
    CRK: [E(0.5, 1800, 'Creek Town and its farms', '克里克镇及其农地', 0.008, 1800, *EFK),
          E(0.5, 1845, 'Creek Town and its plantations', '克里克镇及其种植园', 0.01, 1845, *EFK),
          E(0.5, 1875, 'Creek Town and its plantations', '克里克镇及其种植园', 0.01, 1875, *EFK)],
    NIN_: [E(5, 1860, 'the Ningi hills, about 1,950 square miles (Kirk-Greene)', '宁吉山地，约1950平方英里（柯克-格林）', 0.03, 1860, 'the 1935 population of the area 33,032 (Kirk-Greene)', '该地1935年人口33032（柯克-格林）'),
           E(5, 1885, 'the Ningi hills (Kirk-Greene)', '宁吉山地（柯克-格林）', 0.035, 1885, 'the 1935 population of the area 33,032 (Kirk-Greene)', '该地1935年人口33032（柯克-格林）')],
    HAD: [E(7, 1855, 'Hadejia with the lands taken from its neighbours', '含取自邻国之地之哈德贾', 0.15, 1855, 'Hadejia emirate 276,000 in 1959 (WorldStatesmen), fewer in the 1850s', '哈德贾埃米尔国1959年27.6万（WorldStatesmen），1850年代较少')],
    WUK: [E(10, 1840, 'the Jukun lands south of the Benue', '贝努埃河以南之朱昆地区', 0.08, 1840, *SAV),
          E(10, 1880, 'the Wukari kingdom', '武卡里王国', 0.08, 1880, 'Wukari 137,000 in 1959 (WorldStatesmen), fewer in the 19th century', '武卡里1959年13.7万（WorldStatesmen），19世纪较少')],
    YAU: [E(5, 1600, 'Yauri on the Niger islands and banks', '尼日尔河诸岛及两岸之亚乌里', 0.05, 1600, 'Yauri 112,000 on 3,380 km² in 1972 (enwiki), fewer before', '亚乌里1972年于3380平方公里有11.2万（英文维基），此前较少'),
          E(4, 1700, 'Yauri reduced by slave raids', '为掠奴所削弱之亚乌里', 0.045, 1700, 'Yauri 112,000 in 1972 (enwiki), fewer before', '亚乌里1972年11.2万（英文维基），此前较少'),
          E(4.5, 1780, 'Yauri free of Kebbi', '脱离凯比之亚乌里', 0.05, 1780, 'Yauri 112,000 in 1972 (enwiki), fewer before', '亚乌里1972年11.2万（英文维基），此前较少')]}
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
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
ev('British deportation of William Dappa Pepple', '英国放逐威廉·达帕·佩普尔', 'evt.succession', 1854, 1854, [(BON, 'affected', '')],
   'Weakened by a stroke (1852) and opposed by rival chiefs, King William Dappa Pepple of Bonny was deported by the British in 1854; Dapu Fubara II ("King Dappo") was appointed in his place, and after his death the acting consul Lynslager named a regency of four chiefs (11 September 1855) (enwiki "Kingdom of Bonny", "Oko Jumbo").',
   '邦尼国王威廉·达帕·佩普尔因中风（1852年）而衰弱，又遭对立诸酋反对，1854年为英国放逐；达普·富巴拉二世（“达波王”）代立，其卒后代理领事林斯拉格任命四酋摄政（1855年9月11日）（英文维基《邦尼王国》《奥科·江博》）。', BO_SRC, **XEX)
ev('Bonny civil war', '邦尼内战', 'evt.civil_war', 1869, 1869, [(BON, 'affected', PH_), (OPO, 'party', ST_)],
   'In 1869 the long rivalry between the Manilla Pepple house of Oko Jumbo and the Anna Pepple house of Jubo Jubogha (Jaja) broke into open battle in Bonny; Jaja withdrew to the mouth of the Imo river and founded Opobo, taking much of Bonny\'s palm-oil trade with him (enwiki "Kingdom of Bonny", "Oko Jumbo", "Jaja of Opobo").',
   '1869年奥科·江博之曼尼拉·佩普尔商号与朱博·朱博加（贾贾）之安娜·佩普尔商号长期对立，于邦尼爆发公开战斗；贾贾退至伊莫河口建奥波博，携走邦尼大部分棕榈油贸易（英文维基《邦尼王国》《奥科·江博》《奥波博之贾贾》）。', X2(BO_SRC, OP_SRC), **XEX)
ev('Kalabari–Nembe war of 1863', '1863年卡拉巴里—嫩贝战争', 'evt.war', 1863, 1863, [(KAL, 'party', ''), (NEM, 'party', '')],
   'In July 1863 the feud between Kalabari and the Nembe of Brass flared into war, the Nembe being the decisive victors (enwiki "Kalabari Kingdom").',
   '1863年7月卡拉巴里与布拉斯之嫩贝人之宿怨爆发为战争，嫩贝人大胜（英文维基《卡拉巴里王国》）。', X2(KA_SRC, NE_SRC), **XEX)
ev('Bonny–Kalabari peace treaty of 1873', '1873年邦尼—卡拉巴里和约', 'evt.treaty', 1873, 1873, [(BON, 'party', ''), (KAL, 'party', '')],
   'After Bonny pushed into the rivers controlled by Kalabari to recover the trade lost to Opobo, the British consul forced a perpetual treaty of peace between Bonny and Kalabari (1873), signed on the same day as a treaty between two Kalabari factions; neither was observed, and the consul intervened again in 1882 (enwiki "Kalabari Kingdom", "Kingdom of Bonny").',
   '邦尼为补偿为奥波博所夺之贸易而侵入卡拉巴里控制之河道，英国领事迫使邦尼与卡拉巴里订永久和约（1873年），同日卡拉巴里两派亦订约；二者皆未遵守，领事于1882年再度干预（英文维基《卡拉巴里王国》《邦尼王国》）。', X2(BO_SRC, KA_SRC), **XEX)
ev('Kalabari civil war and the move to Buguma', '卡拉巴里内战与迁往布古马', 'evt.civil_war', 1882, 1884, [(KAL, 'affected', PH_)],
   'From 1882 to 1884 two factions of the Kalabari royal family fought for control; the Barboy (Will Braide) group moved to Bakana (1881), and the victorious Amachree faction left Elem Kalabari for Abonnema (1882) and Buguma (1884); a council of chiefs and princes governed under the king (enwiki "Kalabari Kingdom").',
   '1882至1884年卡拉巴里王室两派争权；巴博伊（威尔·布雷德）派迁巴卡纳（1881年），得胜之阿马奇里派弃埃莱姆卡拉巴里，先迁阿邦内马（1882年），后迁布古马（1884年）；由国王统领之酋长与王子议会治理（英文维基《卡拉巴里王国》）。', KA_SRC)
ev('Bonny protectorate treaty of 1886', '1886年邦尼保护条约', 'evt.treaty', 1886, 1886, [(BON, 'affected', EN_)],
   'In February 1886 a protectorate treaty was concluded between Bonny and Britain: a ruling council was established and King George Pepple, deposed in 1883, was restored; Oko Jumbo was publicly degraded (enwiki "Kingdom of Bonny"). R3 a counts it as the first act of the protecting power on the treaty of 1884.',
   '1886年2月邦尼与英国订保护条约：设统治议会，复立1883年被废之乔治·佩普尔王；奥科·江博被公开贬黜（英文维基《邦尼王国》）。R3 a以之为保护国首次依1884年条约行事。', BO_SRC, start_month='2', **XEX)
ev('Deportation of Jaja of Opobo', '奥波博之贾贾被放逐', 'evt.annexation', 1887, 1887, [(OPO, 'affected', EN_)],
   'When Jaja refused to stop taxing British traders, the vice-consul Henry Hamilton Johnston invited him to negotiations (1887) and had him seized aboard a British ship; he was tried at Accra and exiled to London and the West Indies, and died on his way home (1891). A council of chiefs and political agents governed Opobo (enwiki "Jaja of Opobo"; WorldStatesmen: 19 September 1887).',
   '贾贾拒停对英国商人征税，副领事亨利·汉密尔顿·约翰斯顿邀其谈判（1887年）并于英船上扣押之；贾贾受审于阿克拉，流放伦敦与西印度群岛，归途中卒（1891年）。此后奥波博由酋长议会与政治代理人治理（英文维基《奥波博之贾贾》；WorldStatesmen：1887年9月19日）。', OP_SRC, start_month='9', **XEX)
ev('Oil Rivers Protectorate government of 1891', '1891年油河保护地政府', 'evt.annexation', 1891, 1891,
   [(KAL, 'affected', EN_), (OKR, 'affected', EN_), (DUK, 'affected', EN_), (CRK, 'affected', EN_)],
   'Under the treaties of 1884 (and Okrika\'s of 1888) the protectorate was governed by consuls until 1891, when Claude Macdonald arrived at Old Calabar as Imperial Commissioner and consul-general with vice-consuls in the rivers; protectorate customs replaced the comey the kings had levied on the trade ("since the year 1891 the kings of the Oil Rivers have been relieved of the duty of collecting comey", de Cardi; Statesman\'s Year Book 1898). D1 a counts it as the first act on the treaties for these states.',
   '依1884年诸条约（及奥克里卡1888年之约），保护地至1891年由领事管理；是年克劳德·麦克唐纳以帝国专员兼总领事抵旧卡拉巴尔，于各河设副领事；保护地关税取代诸王向贸易征收之“科梅”（“自1891年起油河诸王免除征收科梅之责”，德卡尔迪；《政治家年鉴》1898年）。D1 a以之为保护国对此诸国首次依条约行事。',
   X2(KA_SRC, OK_SRC, DT_SRC, CT_SRC), **XEX)
ev('Interregnum at Nembe', '嫩贝空位', 'evt.succession', 1879, 1889, [(NEM, 'affected', PH_)],
   'After the death of King Ockiya (1879) the throne of Ogbolomabiri stayed vacant for ten years, the Christian chiefs Spiff, Sambo and Cameroon and the coparcenary king Ebifa of Bassambiri holding power, until the chiefs chose the Christian schoolteacher Koko (1889) (enwiki "Nembe Kingdom", "Frederick William Koko"; WorldStatesmen "1879 – 1889 Vacant").',
   '奥基亚王卒（1879年）后奥格博洛马比里王位空缺十年，由信基督教之斯皮夫、桑博、卡梅伦诸酋与巴桑比里共治之王埃比法掌权，至诸酋推立基督徒教师科科（1889年）（英文维基《嫩贝王国》《弗雷德里克·威廉·科科》；WorldStatesmen“1879—1889年空缺”）。', NE_SRC, **XEX)
ev('Akassa raid', '阿卡萨袭击', 'evt.battle', 1895, 1895, [(NEM, 'party', '')],
   'On 29 January 1895 King Koko of Nembe led about a thousand men in war canoes against the Royal Niger Company\'s depot at Akassa, destroying it and taking hostages, many of whom were killed; he wrote to the consul-general Macdonald that his quarrel was with the Company, not the Queen (enwiki "Frederick William Koko"; Hansard 19 February 1895).',
   '1895年1月29日嫩贝国王科科率约千人乘战船袭皇家尼日尔公司阿卡萨货栈，毁之并掠人质，多遭杀害；科科致函总领事麦克唐纳，称其所争在公司而非女王（英文维基《弗雷德里克·威廉·科科》；英国议会议事录1895年2月19日）。', NE_SRC, start_month='1', start_day='29', **XEX)
ev('British expedition against Nembe', '英国讨伐嫩贝', 'evt.invasion', 1895, 1895, [(NEM, 'affected', EN_)],
   'In February 1895 an expeditionary force under Admiral Sir Frederick Bedford captured and sacked Nembe in retaliation for the Akassa raid, during an outbreak of smallpox; the British administered the area from their consulate at Twon-Brass, and Koko, refusing the settlement offered after Kirk\'s report (1896), was deposed and died in exile (1898) (enwiki "Nembe Kingdom", "Frederick William Koko").',
   '1895年2月贝德福德海军上将所率讨伐军为报复阿卡萨袭击，攻掠嫩贝，时天花流行；英国自特翁-布拉斯领事馆管理该地，科科拒绝柯克报告（1896年）后所提之和解条件，被废，1898年卒于流亡（英文维基《嫩贝王国》《弗雷德里克·威廉·科科》）。', NE_SRC, start_month='2', **XEX)
ev('Old Calabar treaty against the slave trade', '旧卡拉巴尔禁奴贸条约', 'evt.treaty', 1841, 1841, [(DUK, 'party', ''), (CRK, 'party', '')],
   'King Eyamba V of Duke Town and King Eyo Honesty II of Creek Town signed a treaty with Britain agreeing to end their part in the slave trade (1841); palm oil and kernels became the main exports (enwiki "Duke Town").',
   '公爵镇国王埃扬巴五世与克里克镇国王埃约·霍内斯蒂二世与英国订约，同意终止参与奴隶贸易（1841年）；棕榈油与棕榈仁成为主要出口品（英文维基《公爵镇》）。', X2(DT_SRC, CT_SRC), **XEX)
ev('Presbyterian mission at Calabar', '卡拉巴尔长老会传教站', 'evt.religious', 1846, 1846, [(DUK, 'affected', ''), (CRK, 'party', '')],
   'With King Eyo Honesty II\'s support, the United Presbyterian Church established a mission between Duke Town and Henshaw Town under Hope Masterton Waddell (1846); the Duke Town school opened the same year (enwiki "Duke Town", "Timeline of Old Calabar history").',
   '在埃约·霍内斯蒂二世支持下，联合长老会于公爵镇与亨肖镇之间设传教站，由霍普·马斯特顿·沃德尔主持（1846年）；同年公爵镇学校开办（英文维基《公爵镇》《旧卡拉巴尔历史年表》）。', X2(DT_SRC, CT_SRC), **XEX)
ev('Old Calabar protection treaty of 1884', '1884年旧卡拉巴尔保护条约', 'evt.treaty', 1884, 1884, [(DUK, 'party', ''), (CRK, 'party', '')],
   'On 10 September 1884 the king and chiefs of Old Calabar signed a treaty of protection with Consul Hewett, and Old Calabar became the headquarters of the protectorate (enwiki "Duke Town"; 1911 Britannica "Calabar"); a separate treaty was made with the king and chiefs of Creek Town (APPELLAC 1989).',
   '1884年9月10日旧卡拉巴尔国王与诸酋与休伊特领事订保护条约，旧卡拉巴尔成为保护地总部（英文维基《公爵镇》；1911年大英百科《卡拉巴尔》）；另与克里克镇国王及诸酋订约（APPELLAC 1989年）。', X2(DT_SRC, CT_SRC), start_month='9', start_day='10', **XEX)
ev('British takeover of Igalaland', '英国接管伊加拉地区', 'evt.annexation', 1900, 1900, [(IGA, 'affected', EN_)],
   'With the end of the Royal Niger Company\'s charter (1 January 1900) the British began to take over effective political and security control of Igalaland; Ata Amaga died the same year, and in 1901 the first colonial Ata, Ocheje, was installed by the British administrator without the traditional election (Seshat after Erim).',
   '皇家尼日尔公司特许状终止（1900年1月1日）后，英国开始接管伊加拉地区之实际政治与安全控制；阿塔阿马加同年卒，1901年英国行政官不经传统推选立首位殖民时期之阿塔奥切杰（Seshat据埃里姆）。', IG_SRC)
ev('British conquest of Ningi', '英国征服宁吉', 'evt.invasion', 1902, 1902, [(NIN_, 'affected', EN_)],
   'Ningi was defeated by the British in 1902 (enwiki "Ningi Chiefdom"), in the year Bauchi was occupied; its ruler Usman Danyaya died in 1902 and the British installed Mamuda Lolo (WorldStatesmen).',
   '宁吉于1902年为英国所败（英文维基《宁吉酋邦》），与包奇被占领同年；其统治者乌斯曼·丹亚亚卒于1902年，英国立马穆达·洛洛（WorldStatesmen）。', NI_SRC)
ev('Buhari\'s revolt in Hadejia', '哈德贾布哈里之叛', 'evt.revolt', 1851, 1863, [(HAD, 'party', ST_), (SOK, 'party', '')],
   'Declared a rebel after threatening the vizier Abd al-Qadir, Emir Buhari of Hadejia renounced his allegiance to Sokoto (1851), killed his brother Ahmadu whom the caliph had installed, defeated two Sokoto expeditions and raided Kano, Katagum, Gumel, Bedde and Jama\'are until his death (1863), when Hadejia returned to the caliphate (Britannica; enwiki "Abd al-Qadir (Sokoto)"; Barth).',
   '哈德贾埃米尔布哈里以兵胁维齐尔阿卜杜·卡迪尔，被宣布为叛者，遂宣布不再效忠索科托（1851年），杀哈里发所立之弟艾哈迈杜，两败索科托讨伐军，袭卡诺、卡塔古姆、古梅尔、贝德与贾马阿雷，至其卒（1863年）哈德贾复归哈里发国（大英百科；英文维基《阿卜杜·卡迪尔（索科托）》；巴尔特）。', HA_SRC, **XEX)
ev('Death of Buhari of Hadejia', '哈德贾之布哈里卒', 'evt.succession', 1863, 1863, [(HAD, 'affected', EN_)],
   'Buhari died in 1863; his son Umaru succeeded (WorldStatesmen) and Hadejia was brought back into the Sokoto Caliphate (Britannica).',
   '布哈里卒于1863年；其子乌马鲁继位（WorldStatesmen），哈德贾复归索科托哈里发国（大英百科）。', HA_SRC, **XEX)
ev('British occupation of Wukari', '英国占领武卡里', 'evt.annexation', 1900, 1900, [(WUK, 'affected', EN_)],
   'The British incorporated the Wukari kingdom into the protectorate of Northern Nigeria around 1900 (enwiki "Wukari Federation"; WorldStatesmen: "1900 Part of British Northern Nigeria Protectorate").',
   '约1900年英国将武卡里王国并入北尼日利亚保护地（英文维基《武卡里联邦》；WorldStatesmen：“1900年并入英属北尼日利亚保护地”）。', WU_SRC)
ev('Yauri\'s allegiance to Gwandu', '亚乌里效忠关杜', 'evt.annexation', 1810, 1810, [(YAU, 'affected', EN_), (SOK, 'party', '')],
   'About 1810 King Albishir (Muhammadu Dan Ayi) of Yauri pledged allegiance to the emir of Gwandu, overlord of the western emirates of the Sokoto Caliphate, and became the first emir of Yauri, paying tribute to Gwandu until 1903 (Britannica "Yauri", "Gwandu"; WorldStatesmen "1810 Within realm of Fulbe jihad").',
   '约1810年亚乌里国王阿尔比希尔（穆罕默杜·丹阿伊）向索科托哈里发国西部诸埃米尔国之宗主关杜埃米尔效忠，成为亚乌里首位埃米尔，向关杜纳贡至1903年（大英百科《亚乌里》《关杜》；WorldStatesmen“1810年入富尔贝圣战范围”）。', YA_SRC)

# ------------------------------------------------------------------ 9. records (exclusions.csv): X1288, X1290, X1293, X1294, X1296, X1297 closed; D2 a, D3 a
XS = []
for xid, ren, rzh in [
        ('X1288', 'Igala decided (S312): passes from the first dated Ata (1835) and is added, 1835–1900 (W12)', '伊加拉已定（S312）：自首位有年代之阿塔（1835年）起符合，增补为1835—1900年（W12）'),
        ('X1290', 'The Niger Delta and Cross River states decided (S312): Bonny, Kalabari, Nembe, Okrika, Opobo, Duke Town and Creek Town are added (D1 a, D2 a); '
         'Aboh is recorded with the Igbo kingdoms (X1292) and the Ekpe federation of Old Calabar is recorded', '尼日尔三角洲与克罗斯河诸国已定（S312）：增补邦尼、卡拉巴里、嫩贝、奥克里卡、'
         '奥波博、公爵镇与克里克镇（D1 a、D2 a）；阿博随伊博诸王国记录（X1292），旧卡拉巴尔之埃克佩联盟另行记录'),
        ('X1293', 'Ningi decided (S312): added, c. 1847–1902 (W12)', '宁吉已定（S312）：增补为约1847—1902年（W12）'),
        ('X1294', 'Hadejia under Buhari decided (S312): added, 1851–1863 (W12)', '布哈里治下之哈德贾已定（S312）：增补为1851—1863年（W12）'),
        ('X1296', 'Wukari decided (S312): added, c. 1820–1900 (W12)', '武卡里已定（S312）：增补为约1820—1900年（W12）'),
        ('X1297', 'Yauri and Say decided (S312 D3 a): both emirates of the caliphate from about 1810 and 1825 (recorded); the Kingdom of Yauri before the jihad '
         'is added, c. 1560–1810', '亚乌里与萨伊已定（S312 D3 a）：分别自约1810年与1825年起为哈里发国之埃米尔国（已记录）；圣战前之亚乌里王国增补为约1560—1810年')]:
    src_ = SRC[{'X1288': IGA, 'X1290': BON, 'X1293': NIN_, 'X1294': HAD, 'X1296': WUK, 'X1297': YAU}[xid]]
    d.delete_exclusion(xid, reason=ren, source=src_)
    for r_ in d.t['retired_ids']:
        if r_['id'] == xid and not r_['reason_zh']:
            r_['reason_zh'] = rzh
            d._touch('retired_ids')
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Yauri as an emirate of Gwandu (1810–1901)', '作为关杜属下埃米尔国之亚乌里（1810—1901年）', 1810, 1901, CI, EX, 'i5_v1', SOK,
         'R1 a (v1.60; S312 D3 a): about 1810 King Albishir (Muhammadu Dan Ayi) pledged allegiance to the emir of Gwandu and became the first emir of Yauri '
         '(Britannica); the emir of Gwandu appointed and disciplined the western emirs on the caliph\'s behalf and received their tribute, Yauri\'s among them, '
         'until 1903 (JAH note; Britannica "Gwandu"); Yauri is listed among the emirates of the caliphate (enwiki, after Usman). Though its house kept no '
         'jihad flag, it was a member, not a tributary only; the kingdom before 1810 is added (S312)',
         'R1 a（v1.60；S312 D3 a）：约1810年国王阿尔比希尔（穆罕默杜·丹阿伊）向关杜埃米尔效忠，成为亚乌里首位埃米尔（大英百科）；关杜埃米尔代哈里发任免、惩戒西部诸埃米尔并受其贡，'
         '亚乌里在其列，至1903年（《非洲史杂志》注；大英百科《关杜》）；亚乌里列为哈里发国诸埃米尔国之一（英文维基，据乌斯曼）。其王室虽未领圣战之旗，仍为成员而非仅纳贡者；1810年'
         '以前之王国已增补（S312）', YA_SRC),
        ('Emirate of Say (1825–1897)', '萨伊埃米尔国（1825—1897年）', 1825, 1897, EX, EX, 'i5_v1', SOK,
         'R1 a (v1.60; S312 D3 a): founded at Say on the Niger by the Qadiri scholar Alfa Mohamed Diobo (1825), who was no conqueror and held the town by his '
         'clerical renown and "the diplomatic protection of the Sokoto Empire"; under his successor Boubacar "Say acquired real political power and '
         'represented Sokoto\'s authority in the region", and Say is listed among the emirates of the caliphate (enwiki "Emirate of Say", "Alfa Mohamed '
         'Diobo", "Emirates of the Sokoto Caliphate"; S297 C060). Occupied by France on 9 May 1897 (enwiki "Say, Niger"). A member of the caliphate (S312)',
         'R1 a（v1.60；S312 D3 a）：卡迪里派学者阿尔法·穆罕默德·迪奥博于尼日尔河畔萨伊所建（1825年），其人非征服者，凭宗教声望与“索科托帝国之外交保护”据有此城；其继任者布巴卡尔'
         '时“萨伊获得实际政治权力，代表索科托在该地区之权威”，萨伊并列为哈里发国诸埃米尔国之一（英文维基《萨伊埃米尔国》《阿尔法·穆罕默德·迪奥博》《索科托哈里发国诸埃米尔国》；'
         'S297 C060）。1897年5月9日为法国占领（英文维基《萨伊（尼日尔）》）。哈里发国之成员（S312）', ';'.join((W, NN, NIN))),
        ('Old Calabar (the Ekpe federation of the Efik towns)', '旧卡拉巴尔（埃菲克诸镇之埃克佩联盟）', 1786, 1891, EX, EX, 'non_polity', DUK,
         'Tested on I5 v1.12 and I1 (S312 D2 a): Duke Town, Creek Town, Old Town (Obutong) and Henshaw Town were "forcibly united into the loosely knit state '
         'of Old Calabar by the Ekpe secret society, which was controlled by the towns\' merchant houses" (Britannica), "a loose federation with no paramount '
         'ruler" (enwiki "Duke Town"); each town had its own king, and the British made separate treaties with the kings of Old Calabar (Duke Town) and Creek '
         'Town (APPELLAC 1989). An association of towns without a common ruler; Duke Town and Creek Town are added, Old Town has no dated succession (S312)',
         '依I5 v1.12与I1检验（S312 D2 a）：公爵镇、克里克镇、老镇（奥布通）与亨肖镇“由各镇商号所控制之埃克佩秘密会社强行结为松散之旧卡拉巴尔国家”（大英百科），“无最高统治者之松散'
         '联盟”（英文维基《公爵镇》）；各镇自有其王，英国分别与旧卡拉巴尔（公爵镇）国王及克里克镇国王订约（APPELLAC 1989年）。无共同统治者之城镇联合；公爵镇与克里克镇已增补，老镇'
         '无纪年继承（S312）', ';'.join((W, ND, DIN)))]:
    kw = dict(related_polity_id=rel_) if rel_ else {}
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              reason_en=ren, reason_zh=rzh, source=src, **kw))

# ------------------------------------------------------------------ 10. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
NOC = L('no major campaigns recorded.', '无重大征战记载。')
CAN = g('C', 'Canoe building and imported firearms.', '独木舟制造与进口火器。')
DSL = g('D', 'Slave trading and house slavery.', '奴隶贸易与商号奴隶制。')
HSE = g('C', 'Canoe houses absorbing slaves and freemen.', '吸纳奴隶与自由民之独木舟商号。')
IJR = g('C', 'Ijaw town deities and masquerades.', '伊乔城镇神祇与假面舞。')
EKP = g('B', 'The Ekpe society and its masks and nsibidi signs.', '埃克佩会社及其面具与恩西比迪符号。')
SVT = g('C', 'Savanna crafts, iron and cloth.', '稀树草原工艺、铁器与布匹。')
STR = g('C', 'A society of royals, chiefs, commoners and slaves.', '王族、酋长、平民与奴隶之社会。')
WSL = g('D', 'Wars, enslavement and refugees.', '战乱、奴役与难民。')
RT = {
  IGA: [CC(g('C', 'River trade and farming at the confluence.', '汇流处之河运贸易与农耕。'), NOC, g('B', 'The Ata\'s court, masks and the Ifa cult.', '阿塔宫廷、面具与伊法崇拜。'), SVT,
           g('C', 'Rotation among four royal houses.', '四王族之轮替。'), STR),
        CC(g('C', 'Trade cut by the Niger Company.', '贸易为尼日尔公司所断。'), NOC, g('B', 'The Ata\'s court, masks and the Ifa cult.', '阿塔宫廷、面具与伊法崇拜。'), SVT,
           g('C', 'The Ata\'s treasury ruined.', '阿塔之府库凋敝。'), STR)],
  BON: [CC(g('A', 'A chief slave port of the Bight of Biafra.', '比夫拉湾主要奴隶港之一。'), g('B', 'War canoes with bow cannon.', '装有船首炮之战船。'), IJR, CAN,
           g('C', 'A new dynasty and new house chiefs.', '新王朝与新商号酋长。'), DSL),
        CC(g('A', 'Peak slave trade, then palm oil.', '奴隶贸易鼎盛，继以棕榈油。'), g('B', 'War canoes guarding the trade routes.', '护卫商路之战船。'), IJR, CAN,
           g('B', 'Opubo\'s long and strong reign.', '奥普博长期而强势之在位。'), DSL),
        CC(g('B', 'Palm oil under British pressure.', '英国压力下之棕榈油贸易。'), g('C', 'Navy of war canoes.', '战船船队。'), IJR, CAN,
           g('D', 'A king deported by the British.', '国王为英国放逐。'), HSE),
        CC(g('B', 'The palm-oil trade of the delta.', '三角洲之棕榈油贸易。'), g('C', 'House wars within the town.', '城内商号之战。'), g('C', 'Mission schools; the lizard cult ended.', '教会学校；巨蜥崇拜之废。'), CAN,
           g('D', 'A consul\'s regency; house rivalry.', '领事所设摄政；商号对立。'), HSE),
        CC(g('C', 'Trade lost to Opobo.', '贸易为奥波博所夺。'), g('C', 'Wars with Kalabari.', '与卡拉巴里之战。'), g('C', 'Christianity at court.', '宫廷之基督教。'), CAN,
           g('D', 'A king deposed; Oko Jumbo\'s rule.', '国王被废；奥科·江博擅权。'), HSE)],
  KAL: [CC(g('B', 'A slave entrepôt for Igboland.', '伊博地区之奴隶集散地。'), NOC, IJR, CAN, L('short reigns.', '在位短促。'), DSL),
        CC(g('B', 'The great houses expanded.', '诸大商号扩张。'), g('C', 'Wars with Bonny and Okrika.', '与邦尼及奥克里卡之战。'), IJR, CAN, g('C', 'A new dynasty.', '新王朝。'), DSL),
        CC(g('B', 'Palm oil and salt for the interior.', '输往内陆之棕榈油与盐。'), g('C', 'Rivalry with Okrika.', '与奥克里卡之争。'), IJR, CAN, L('a long reign.', '长期在位。'), HSE),
        CC(g('B', 'Palm oil on the river markets.', '河上市场之棕榈油。'), g('D', 'Defeated by Nembe; ambushed by Okrika.', '败于嫩贝；遭奥克里卡伏击。'), IJR, CAN,
           g('C', 'Factions in the royal family.', '王室之派系。'), HSE),
        CC(g('C', 'Trade followed to Abonnema.', '贸易随迁至阿邦内马。'), g('D', 'Civil war.', '内战。'), IJR, CAN, g('C', 'A council of chiefs under the king.', '国王统领之酋长议会。'), HSE)],
  NEM: [CC(L('a poor trading state.', '贫弱之商业国家。'), NOC, IJR, CAN, L('the Mingi line.', '明吉世系。'), STR),
        CC(g('B', 'Slave trade moved to the Brass river.', '奴隶贸易转至布拉斯河。'), NOC, IJR, CAN, g('C', 'The split with Bassambiri.', '与巴桑比里分立。'), DSL),
        CC(g('B', 'Palm oil through Twon-Brass.', '经特翁-布拉斯之棕榈油。'), g('B', 'Defeated Kalabari (1863).', '击败卡拉巴里（1863年）。'), g('C', 'A Christian mission (1867).', '基督教传教站（1867年）。'), CAN,
           g('C', 'Twin kings at Nembe.', '嫩贝之双王。'), HSE),
        CC(g('C', 'Trade squeezed by the Niger Company.', '贸易受尼日尔公司挤压。'), g('B', 'Destroyed the Company\'s depot at Akassa.', '摧毁公司之阿卡萨货栈。'), IJR, CAN,
           g('D', 'A decade without a king.', '十年无王。'), WSL)],
  OKR: [CC(L('fishing, salt and the slave trade.', '渔业、制盐与奴隶贸易。'), NOC, IJR, CAN, L('the Ado line.', '阿多世系。'), STR),
        CC(g('C', 'Palm oil after the slave trade.', '奴隶贸易后之棕榈油。'), g('C', 'Ambushes on Kalabari canoes.', '伏击卡拉巴里独木舟。'), IJR, CAN, L('a long reign.', '长期在位。'), HSE),
        CC(g('C', 'A smaller palm-oil port.', '较小之棕榈油港。'), g('C', 'Wars of the eastern delta.', '东三角洲诸战。'), IJR, CAN, L('a treaty of protection.', '保护条约。'), HSE)],
  OPO: [CC(g('A', 'A palm-oil monopoly selling direct to Britain.', '直售英国之棕榈油垄断。'), g('B', 'War canoes holding the Imo markets.', '据有伊莫河市场之战船。'),
           g('C', 'Ijaw religion; missionaries barred.', '伊乔宗教；拒传教士。'), g('B', 'A secular school staffed from Britain.', '聘英人任教之世俗学校。'),
           g('B', 'Jaja\'s strong rule over the houses.', '贾贾对诸商号之强势统治。'), HSE)],
  DUK: [CC(g('A', 'A chief slave port of the Bight of Biafra.', '比夫拉湾主要奴隶港之一。'), NOC, EKP, CAN, g('C', 'Kings of the Duke and Eyamba houses.', '公爵与埃扬巴两家之王。'), DSL),
        CC(g('A', 'Great Duke Ephraim dominated the trade.', '大埃弗雷姆公爵主宰贸易。'), NOC, EKP, CAN, g('B', 'Duke Town\'s ascendancy in Calabar.', '公爵镇称雄卡拉巴尔。'), DSL),
        CC(g('B', 'The turn to palm oil.', '转向棕榈油。'), NOC, g('B', 'The Ekpe society; the first mission school.', '埃克佩会社；首所教会学校。'), CAN,
           g('C', 'A disputed succession.', '继位之争。'), DSL),
        CC(g('B', 'Palm oil and kernels.', '棕榈油与棕榈仁。'), NOC, EKP, CAN, g('C', 'The traders\' Court of Equity.', '商人衡平法院。'), g('C', 'Human sacrifice banned (1850).', '禁人祭（1850年）。')),
        CC(g('B', 'Palm-oil port and protectorate seat.', '棕榈油港与保护地驻地。'), NOC, EKP, CAN, g('C', 'The king under a consul\'s eye.', '领事监视下之国王。'), HSE)],
  CRK: [CC(g('B', 'Trade on the upper Calabar river.', '卡拉巴尔河上游之贸易。'), NOC, EKP, CAN, g('D', 'Fifteen years without a king.', '十五年无王。'), DSL),
        CC(g('A', 'Eyo Honesty II the richest trader of Calabar.', '埃约·霍内斯蒂二世为卡拉巴尔首富商人。'), NOC, g('B', 'The mission invited (1846).', '邀请传教（1846年）。'), CAN,
           g('B', 'A strong and reforming king.', '强势而改革之国王。'), g('B', 'Twin killing and human sacrifice ended.', '废杀双生儿与人祭。')),
        CC(g('C', 'Palm oil and plantations.', '棕榈油与种植园。'), NOC, g('C', 'Christianity and Ekpe side by side.', '基督教与埃克佩并存。'), CAN,
           g('C', 'Vacancies and short reigns.', '空位与短促在位。'), HSE)],
  NIN_: [CC(L('hill farming and raiding.', '山地农耕与劫掠。'), g('B', 'Held the hills against Bauchi and Kano.', '据山抗包奇与卡诺。'), L('malams among hill peoples.', '山民中之学者。'), SVT,
            g('C', 'A malam house over the hill peoples.', '统领山民之学者家族。'), WSL),
         CC(L('raiding the emirates.', '劫掠诸埃米尔国。'), g('A', 'Repeated defeats of Kano and Bauchi.', '屡败卡诺与包奇。'), L('malams among hill peoples.', '山民中之学者。'), SVT,
            g('C', 'Successive malams.', '历代学者君主。'), WSL)],
  HAD: [CC(g('C', 'Farming, cattle and raids.', '农耕、畜牧与劫掠。'), g('A', 'Defeated the caliph\'s armies.', '击败哈里发之军。'), g('C', 'Islamic learning of the emirate.', '埃米尔国之伊斯兰学术。'), SVT,
           g('C', 'An emir defying the caliph.', '抗命哈里发之埃米尔。'), WSL)],
  WUK: [CC(L('farming and the salt trade.', '农耕与盐业贸易。'), g('C', 'Pressed by the Chamba.', '受查姆巴人所迫。'), g('B', 'Sacral kingship and the crocodile shrine.', '神圣王权与鳄鱼神祠。'), SVT,
           g('C', 'A regional power of the Benue.', '贝努埃河之地区强权。'), STR),
        CC(g('C', 'A southern centre of the Bauchi route.', '包奇商路之南方中心。'), g('C', 'Allied with the Tiv against the Hausa-Fulani.', '联合蒂夫人抗豪萨-富拉尼。'), g('B', 'Sacral kingship and the crocodile shrine.', '神圣王权与鳄鱼神祠。'), SVT,
           g('C', 'A multi-ethnic kingdom.', '多民族王国。'), STR)],
  YAU: [CC(g('C', 'Farming on fertile river land.', '肥沃河地之农耕。'), g('D', 'Conquered by Kanta; tribute to Kebbi.', '为坎塔所征服；向凯比纳贡。'), L('a Hausa court culture.', '豪萨宫廷文化。'), SVT,
           g('C', 'Long reigns under Kebbi.', '凯比治下之长期在位。'), STR),
        CC(g('C', 'An economy clipped by slave raids.', '为掠奴所削弱之经济。'), g('D', 'Exposed to slave raiders.', '易受掠奴者侵袭。'), L('a Hausa court culture.', '豪萨宫廷文化。'), SVT,
           g('D', 'Short reigns.', '在位短促。'), WSL),
        CC(g('C', 'Farming and river trade.', '农耕与河运贸易。'), NOC, L('a Hausa court culture.', '豪萨宫廷文化。'), SVT, g('C', 'Free of Kebbi.', '脱离凯比。'), STR)]}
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

# ------------------------------------------------------------------ 11. nominal years asserted (V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1])
