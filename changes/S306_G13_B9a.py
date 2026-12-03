"""S306 — S3-G13-B9a: the Bight of Benin, Oyo and Borgu — the Kingdom of Ardra (P00717), the Kingdom of Whydah (P00809), the Kingdom
of Dahomey (P00815) and the Oyo Empire (P00806, with New Oyo, D3); the Kingdom of Porto-Novo, the Kingdom of Glidji, Anlo (X1334, S305 D3),
the Ibadan Republic, the Egba of Abeokuta (S297 C064, C065), the Kingdom of Bussa, the Kingdom of Kaiama and the Kingdom of Kouandé added
(S297 C035, C054, W12); Lagos, the Popo coast, the Borgu states without a dated succession and the minor states of Dahomey's borders tested.
B9 was split by Xuhui (S306, 2026-11-25: "two parts, larger"): B9a the coast with Oyo and Borgu, B9b the other Yoruba kingdoms (Ijebu, Ife
after 1420 X1298, Ilesa, Ondo, Owo, Akure, Ketu, Sabe, Owu, the Ekiti Parapo). Standards v1.60.
Every ruler row checked against the English Wikipedia ("King of Dahomey"; "Kingdom of Ardra" § List of kings; "Kingdom of Whydah"; "List of
rulers of the Yoruba state of Oyo"; "List of rulers of Hogbonu (Porto-Novo)"; "Egba Ake"; "List of rulers of the Bariba state of Kwande") and
an independent list: WorldStatesmen "Benin traditional states" (Alada, Savi Hweda, Danhome, Ajache Ipo, Nikki, Kwande, Agwe), "Nigerian
Traditional States" (Oyo, Ibadan, Abeokuta, Bussa, Kaiama, Ijaye, Lagos), "Togo traditional states" (Genyigba, Aneho) and "Ghana traditional
states" (Anlo), read 2026-11-25; Britannica (search extracts); Cliopatria v0.21 ("Oyo Empire").
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, flags, a crosswalk row and ratings (rubric v2.1).
PROPOSED 2026-11-25 (S306). Report notes/sessions/2026-11-25-S306-G13-B9a.md. Templates: changes/S305_G13_B8.py, changes/S304_G13_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The starts of Ardra and Whydah: 'a' from their first historical kings: Ardra c. 1550 (WorldStatesmen; Kopon "first historical king",
     enwiki), its 17 traditional kings from c. 1440 (Stewart) named in the span note and deleted as rows; Whydah c. 1670 (independent of
     Allada in the late 17th century, Agbangla attested in the 1680s, enwiki), Haholo and Kpasse in the note | 'b' the legacy starts (1440,
     1580) with the traditional rows kept `disputed`.
  D2 The end of Porto-Novo: 'a' 1882 (the protectorate of 14 April 1882 with a resident from June 1882, the R3 a example); the protectorate
     of 1863–1865 had only a merchant agent and was abandoned (not acted on) | 'b' 1863 with a gap 1863–1865 and a second span 1865–1882.
  D3 New Oyo: 'a' a continuation of the Oyo Empire (§3.3: the same title and house; Atiba son of Abiodun): a gap 1836–1837 (Oyo-Ile
     abandoned), a second span 1837–1895 at Ago-Oja | 'b' a new polity "New Oyo" (restoration_of P00806), 1837–1895.
  D4 The end of the Egba: 'a' 1914 (the British treaty of 1893 recognised Egba independence; the Egba United Government of 1898 kept the
     Alake and council; abrogated 16 September 1914) | 'b' 1898 (the Lagos governor "established" the EUG and appointed its secretary).
  D5 Lagos: 'a' recorded `i5_v1` (the Oba of Benin crowned or confirmed the Lagos kings to the British arrival, enwiki; from 1851 kings
     installed by Britain, R3 a) | 'b' added for c. 1830–1851 (tribute to Benin stopped about 1830).
  D6 Borgu: 'a' Bussa, Kaiama and Kouandé added (continuous dated successions; Nikki's patronage not shown to install their rulers); Nikki,
     Illo, Parakou, Kandi and the other Bariba states recorded `i4` (X1289 re-read) | 'b' Bussa alone added, Kaiama and Kouandé recorded as
     Nikki's satellites.
Run from the repo root:  python changes/S306_G13_B9a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S306')
DATE = '2026-11-25'
W, CLIO = 'enwiki', 'cliopatria'
ARD, WHY, DAH, OYO = 'P00717', 'P00809', 'P00815', 'P00806'
BEN = 'P00542'
TAG = ('S3-G13-B9a (S306): ', 'S3-G13-B9a（S306）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE, DE = 'circa', 'floruit', 'unknown', 'exact', 'century', 'decade'
WNG, WGH = 'worldstatesmen_nigeria_native_b4', 'worldstatesmen_ghana_native'

# ------------------------------------------------------------------ sources (2026-11-25); keys must not shadow the precision constants (S304)
S = dict(
    BB=('enwiki_bight_g13b9a', 'English Wikipedia, "Dahomey", "King of Dahomey", "Kingdom of Ardra", "Kingdom of Whydah", "Porto-Novo", "List of rulers of '
        'Hogbonu (Porto-Novo)", "Gen-Mina people", "Glidji", "Anlo Ewe", "Anloga", "Keta", "Sagbadre War", "Oba of Lagos", "Grand-Popo", "Agoué", "Flag of '
        'Benin" (read through the API in the built-in browser, S306)', 'https://en.wikipedia.org/wiki/Dahomey',
        'Dahomey: c. 1600–1904 (infobox), founded from the Allada dynasty, Houegbadja the founder in most accounts, Agaja took Allada (1724) and Whydah (1727), '
        'war with Oyo 1728–1740 and tribute (1730–1823, infobox), Ghezo ended the tribute (1823; Paonignan 1827), defeats at Abeokuta, the Franco-Dahomean wars '
        '(1890, 1892–1894), protectorate 1894; King of Dahomey list = WorldStatesmen (Hangbe 1716–1718 "Queen or Regent", Adandozan "excluded in some lists"). '
        'Ardra: Aja from Tado, Kopon (c. 1590–1610) "first historical king", tributary to Oyo, 125,000 slaves sold 1640–1690, weakened by the late 1690s, '
        'conquered by Dahomey 1724; list of kings after Stewart from c. 1440. Whydah: Haholo and Kpasse by tradition, independent in the late 17th century, '
        'Agbangla attested in the 1680s, Haffon from 1708, conquered 1727, refugee kings on fortified islands to 1774. Porto-Novo: Te-Agbanlin, Oyo\'s '
        'tributary, British bombardment 1861, French protection 1863, incorporated 1883; list of the Hogbonu kings 1688–1908. Glidji: founded 1683–1687 by '
        'Ofori, the "displaced king of Accra" (Carter, 1687). Anlo: Anloga the capital, the Awoamefia elected from two clans; Sagbadre War 1784; Fort '
        'Prinzenstein sold 1850, Anloga taken into the colony about 25 years later; Hausa constabulary at Keta from 1874. Lagos: the Oba of Benin crowned or '
        'confirmed the Lagos kings, tribute to about 1830, Kosoko defeated by Britain 28 December 1851, Akitoye reinstalled.'),
    YO=('enwiki_oyo_g13b9a', 'English Wikipedia, "Oyo Empire", "List of rulers of the Yoruba state of Oyo", "Atiba Atobatele", "Adeyemi I Alowolodu", "Ibadan", '
        '"Ibadan Republic", "Egba United Government", "Egba Ake", "Ijaye", "Borgu", "Nikki, Benin", "Kouandé", "List of rulers of the Bariba state of Kwande", '
        '"Kaiama, Kwara State" (built-in browser, S306)', 'https://en.wikipedia.org/wiki/Oyo_Empire',
        'Oyo: founding regarded as c. 1300, Nupe occupation c. 1535, Igboho, Abipa reoccupied Oyo-Ile, raids from 1682, Allada under Oyo 1698, Dahomey '
        'tributary from 1728–1730 (subjugated 1748), Gaha 1754–1774, Abiodun\'s defeats by Borgu (1783) and Nupe (1789), Afonja and Ilorin (1793–1823), '
        'Oyo-Ile destroyed 1835, Atiba at Ago d\'Oyo, Adelu 1859–1875, Adeyemi I 1876–1905, treaty of 3 July 1888; Cliopatria not cited there. Ibadan: '
        'founded 1829 as a war camp, Osogbo 1840 (1838 in "Ibadan Republic"), a military republic, treaty of 15 August 1893 signed by Fijabi. Egba: '
        'Abeokuta 1830, Sodeke, Dahomey defeated 1851, the EUG 1893/1898, Alakes from 1854. Borgu: Kisra legend, Songhai attacks 1505, 1558, 1563, Oyo '
        'vassalage to Gberegburu (1783), tribute to 1818, the 1837 war, race for Nikki 1894, partition 1898; Nikki\'s princes founded Kandi, Kaiama, Parakou.'),
    WBJ=('worldstatesmen_benin_native', 'WorldStatesmen, "Benin traditional states": Agwe, Ajache Ipo (Porto Novo), Alada, Danhome, Nikki, Kwande, Kandi, '
         'Paraku, Bouay, Kika, Sandiro, Savi Hweda, Fitta, Savalu, Jugu (built-in browser, S306)', 'https://www.worldstatesmen.org/Benin_native.html',
         'The independent list: Ajache Ipo kings 1688–1908 (French protectorate 23 Feb 1863 – 2 Jan 1865 and from 14 Apr 1882); Alada kings from c. 1590 '
         '(founded c. 1550; conquered Mar 1724; subordinate royalty from 1734); Danhome kings c. 1600–1894 and the flag of Gezó (1818–1858); Savi Hweda kings c. '
         '1580–1727 and later under Danhome; Kwande from 1790; Nikki undated before 1837; Agwe 1812–1895.'),
    WTG=('worldstatesmen_togo_native', 'WorldStatesmen, "Togo traditional states": Genyigba (Gliji), Aneho (built-in browser, S306)',
         'https://www.worldstatesmen.org/Togo_native.html',
         'Genyigba founded c. 1680 at Gliji; dependent administration at Aneho c. 1750; Lawson\'s parallel chieftaincy 3 Apr 1821; protectorate agreement with a '
         'French agent 17 Apr 1885, effective without a French presence until the Germans took over (26 Oct 1886); Fio rulers from Ofori (c. 1680).'),
    IND=('bight_independent_g13b9a', 'Encyclopaedia Britannica, "Benin: History" and "Dahomey (historical kingdom)"; WorldStatesmen "Benin" (colonial '
         'chronology); Flags of the World "Kingdom of Dahomey" (bj-dah); Evening Post and Manawatu Herald (Papers Past, 21–23 November 1895); The Guardian '
         '(Nigeria) on the 1895 "Ogun Pepe" (search extracts, S306)', 'https://www.britannica.com/place/Benin/History',
         'Independent: Dahomean attacks on Abeokuta in 1851 and 1864 decisively defeated; a protectorate briefly over Porto-Novo 1863–65, definitively '
         're-established 1882; Tegbesu 1732–74, Kpengla 1774–89, Agonglo 1789–97, Behanzin 1889–94; WorldStatesmen: Marius Daumas French agent at Whydah 23 '
         'Feb 1863 – 2 Jan 1865, Porto-Novo a French protectorate 14 Apr 1882, a colony 22 Jun 1893; FOTW: the flag of King Ghezo (1818–1858) and the light-blue '
         'flag of Béhanzin captured by Dodds at Abomey (1892); November 1895: Captain Bower, British Resident at Ibadan, attacked Oyo (12 November 1895).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms (and Wikidata requests, S304a)
PLACES = [dict(id='place.glidji', en='Glidji', zh='格利吉', note_en='Capital of the Gen kingdom founded by Ofori (1683–1687)', note_zh='奥福里所建格恩王国之都（1683—1687年）',
               modern_en='Glidji', modern_zh='格利吉', country='TGO', wiki='Glidji'),
          dict(id='place.anloga', en='Anloga', zh='安洛加', note_en='Traditional and ritual capital of the Anlo Ewe', note_zh='安洛埃维人之传统与礼仪都城',
               modern_en='Anloga', modern_zh='安洛加', country='GHA', wiki='Anloga'),
          dict(id='place.igboho', en='Igboho', zh='伊格博霍', note_en='Oyo-Igboho, the capital of the Alaafins in exile after the Nupe occupation', note_zh='奥约-伊格博霍，努佩占领后阿拉芬流亡期之都',
               modern_en='Igboho', modern_zh='伊格博霍', country='NGA', wiki='Igboho'),
          dict(id='place.oyo_ago', en='Oyo (Ago-Oja)', zh='奥约（阿戈-奥贾）', note_en='New Oyo, Atiba\'s capital at Ago d\'Oyo from 1837', note_zh='新奥约，1837年起阿提巴之都阿戈德奥约',
               modern_en='Oyo', modern_zh='奥约', country='NGA', wiki='Oyo City'),
          dict(id='place.ibadan', en='Ibadan', zh='伊巴丹', note_en='', note_zh='', modern_en='Ibadan', modern_zh='伊巴丹', country='NGA', wiki='Ibadan'),
          dict(id='place.abeokuta', en='Abeokuta', zh='阿贝奥库塔', note_en='', note_zh='', modern_en='Abeokuta', modern_zh='阿贝奥库塔', country='NGA', wiki='Abeokuta'),
          dict(id='place.bussa', en='Bussa', zh='布萨', note_en='The old town of the Kibe on the Niger, flooded by Kainji Lake (1968); New Bussa replaced it',
               note_zh='尼日尔河畔基贝之旧城，为卡因吉湖淹没（1968年），新布萨代之', modern_en='New Bussa', modern_zh='新布萨', country='NGA', wiki='~New Bussa'),
          dict(id='place.kaiama', en='Kaiama', zh='凯亚马', note_en='', note_zh='', modern_en='Kaiama', modern_zh='凯亚马', country='NGA', wiki='Kaiama, Kwara State'),
          dict(id='place.kouande', en='Kouandé', zh='宽代', note_en='', note_zh='', modern_en='Kouandé', modern_zh='宽代', country='BEN', wiki='Kouandé')]
for p_ in PLACES:
    wiki = p_.pop('wiki')
    d.add_term('places', source=BB if p_['country'] in ('TGO', 'GHA', 'BEN') else YO, **p_)
    d.request_wikidata('places', p_['id'], wiki)
for vid, en, zh, iso, wiki in [('lang.ewe', 'Ewe', '埃维语', 'ewe', 'Ewe language'), ('lang.gun', 'Gun', '贡语', 'guw', 'Gun language'),
                               ('lang.gen', 'Gen (Mina)', '格恩语（米纳语）', 'gej', 'Gen language'), ('lang.bariba', 'Bariba (Baatonum)', '巴里巴语', 'bba', 'Bariba language')]:
    d.add_term('languages', source=BB, id=vid, en=en, zh=zh, parent='lang.atlantic_congo', level='language', iso639_3=iso)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, wiki in [('eth.gun', 'Gun', '贡', 'Gun people'), ('eth.gen_mina', 'Gen (Mina)', '格恩（米纳）', 'Gen-Mina people'), ('eth.bariba', 'Bariba', '巴里巴', 'Bariba people')]:
    d.add_term('ethnic_groups', source=BB, id=vid, en=en, zh=zh, parent='eth.atlantic_congo_peoples', level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)
for tid, en, zh, nen, nzh, g_ in [
        ('title.ajahutonon', 'Ajahutonon', '阿贾胡托农', 'King of Allada (Ardra), also Alada hosu', '阿拉达（阿尔德拉）之王，亦称阿拉达霍苏', 'm'),
        ('title.fio', 'Fio', '菲奥', 'King of the Gen of Glidji (Genyi)', '格利吉格恩人之王', 'm'),
        ('title.awoamefia', 'Awoamefia', '阿沃阿梅菲亚', 'King of Anlo, elected from the Adzovia and Bate clans', '安洛之王，自阿佐维亚与巴特两氏中选立', 'm'),
        ('title.basorun', 'Basorun', '巴索伦', 'Head of the Oyo Mesi, the council of Oyo, regent in a vacancy', '奥约议会“奥约梅西”之首，空位时摄政', 'm'),
        ('title.baale', 'Baale', '巴阿莱', 'Civil head of Ibadan; some holders titled Aare-Ona-Kakanfo, Basorun or Balogun', '伊巴丹之民政首领；部分兼有阿雷-奥纳-卡坎福、巴索伦或巴洛贡之衔', 'n'),
        ('title.alake', 'Alake', '阿拉克', 'King of the Egba at Abeokuta (from 1854)', '阿贝奥库塔埃格巴人之王（1854年起）', 'm'),
        ('title.kibe', 'Kibe', '基贝', 'King of Bussa (also Sarkin Bussa)', '布萨之王（亦称布萨萨尔基）', 'm'),
        ('title.bangana', 'Bangana', '班加纳', 'King of Kouandé (Kwande)', '宽代之王', 'm')]:
    d.add_term('titles', source=BB, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_)
# place.yagbum (S305): the Wikidata item has no coordinates (V43, S306 baseline); the point of Damongo, 20 km away, entered by hand
d.set_term('places', 'place.yagbum', source='enwiki_volta_g13b8', reason='fetch_wikidata.py found no coordinates (V43); approximate point entered by hand',
           lat='9.0833', lon='-1.8167', note_en='Seat of the Yagbongwura of Gonja (with Old Buipe); point of Damongo, about 20 km away (approximate, S306)',
           note_zh='贡贾亚邦乌拉驻地（与旧布伊佩）；取约20公里外之达蒙戈之点（近似，S306）')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {ARD: ';'.join((W, BB, WBJ)), WHY: ';'.join((W, BB, WBJ)), DAH: ';'.join((W, BB, WBJ, IND)), OYO: ';'.join((W, YO, WNG, IND, CLIO))}
LEG = (ARD, WHY, DAH, OYO)

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. labels and spans (legacy)
d.set_polity(ARD, source=SRC[ARD], enwiki='Kingdom of Ardra', wikidata='Q640010', evidence_tier='A', founder_en='Kopon', founder_zh='科蓬', present_day_codes='BEN')
d.set_polity(WHY, source=SRC[WHY], enwiki='Kingdom of Whydah', wikidata='Q1716449', evidence_tier='A', founder_en='Agbangla', founder_zh='阿格班格拉', present_day_codes='BEN')
d.set_polity(DAH, source=SRC[DAH], enwiki='Dahomey', wikidata='Q468814', evidence_tier='A', founder_en='Do-Aklin', founder_zh='多阿克林', present_day_codes='BEN;TGO')
d.set_polity(OYO, source=SRC[OYO], enwiki='Oyo Empire', wikidata='Q849623', evidence_tier='A', founder_en='Abipa', founder_zh='阿比帕', present_day_codes='NGA;BEN')

assert [(s['start'], s['end']) for s in d.spans(ARD)] == [('1440', '1724')]
d.set_span(ARD, 1, start=1550, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[ARD],
           note_en=TAG[0] + 'The Aja kingdom of Great Ardra (Allada), founded by migrants from Tado on the Mono, whose kings "ruled with the consent of the elders" '
           '(enwiki). Counted from c. 1550 (WorldStatesmen: "Fon kingdom of Alada founded by emigrants from Tado"; first direct Portuguese contact 1553, on '
           'Portuguese maps from 1570) under the historical kings from Kopon (c. 1590–1610, "first historical king", enwiki; D1 a). By tradition three '
           'brothers divided the land about 1600: Kokpon kept Great Ardra, Do-Aklin founded Abomey and Te-Agbanlin Little Ardra (Porto-Novo). Allada was '
           'tributary to Oyo, held the ports of Offra, Jaquin and Whydah, and sold about 125,000 slaves in 1640–1690; Oyo\'s cavalry attacked it twice and '
           'brought it under Oyo in 1698, and Whydah outgrew it. Ends with Agaja of Dahomey\'s conquest (March 1724); Dahomey allowed a subordinate royalty '
           'from 1734 (recorded). Traditional (nominal) start: 1440 (the list after Stewart from Ayossoh Aholuho Adja; its 17 kings to Akolu, c. 1440–1590, '
           'are not entered: no contemporary record, D1 a). Evidence tier A (I4 v1.24): first contemporary record 1553 (Portuguese contact), within the '
           'first half (midpoint 1637).',
           note_zh=TAG[1] + '大阿尔德拉（阿拉达）之阿贾王国，由莫诺河畔塔多之移民所建，其王“经长老同意而治”（英文维基）。自约1550年起算（WorldStatesmen：“塔多移民建丰人阿拉达王国”；'
           '1553年与葡萄牙人首次直接接触，1570年起见于葡萄牙地图），历史诸王始于科蓬（约1590—1610年，“首位历史上之王”，英文维基；D1 a）。依传说约1600年三兄弟分地：科科蓬留大阿尔德拉，'
           '多阿克林建阿波美，特阿格班林建小阿尔德拉（波多诺伏）。阿拉达向奥约纳贡，据奥弗拉、贾昆与维达诸港，1640—1690年售奴约十二万五千；奥约骑兵两度来攻，1698年使之服属奥约，维达亦'
           '超越之。达荷美阿加贾征服（1724年3月）而止；达荷美1734年起准立附属王室（已记录）。传统（名义）起始：1440年（斯图尔特王表自阿约索·阿霍卢霍·阿贾起；其至阿科卢之17王，约1440—'
           '1590年，未录入：无同时代记载，D1 a）。证据等级A（I4 v1.24）：最早同时代记载为1553年（与葡萄牙人接触），在前半期内（中点1637年）。')

assert [(s['start'], s['end']) for s in d.spans(WHY)] == [('1580', '1727')]
d.set_span(WHY, 1, start=1670, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[WHY], drop_phases=True,
           note_en=TAG[0] + 'The Hueda kingdom of Savi on the coast west of Allada, a principal market of the Atlantic slave trade: by tradition Haholo came from '
           'Tado and founded Savi (c. 1580) and his successor Kpasse founded the port of Glehue (Ouidah), but the kingdom became independent of Allada only in '
           'the late 17th century (enwiki). Counted from c. 1670 (D1 a), under Agbangla (Ayohwan, "1670?–1703" in WorldStatesmen), the third king, attested in '
           'European sources in the 1680s; European companies kept lodges by the palace at Savi and forts at Glehue. Under Haffon (from 1708) its coast grew '
           'from 16 to 64 km. Ends with Agaja of Dahomey\'s conquest (9 March 1727, WorldStatesmen); the refugee kings on fortified islands off the coast to 1775 '
           'and the later chiefs under Dahomey are recorded. Traditional (nominal) start: 1580 (Haholo and Kpasse by tradition, D1 a). Evidence tier A (I4 '
           'v1.24): first contemporary record European accounts of the 1680s (Agbangla), within the first half (midpoint 1698).',
           note_zh=TAG[1] + '阿拉达以西沿海萨维之胡埃达王国，大西洋奴隶贸易之主要市场：依传说哈霍洛自塔多来建萨维（约1580年），其继者克帕塞建港口格莱乌埃（维达），然王国至17世纪后期方'
           '脱离阿拉达而独立（英文维基）。自约1670年起算（D1 a），时为第三王阿格班格拉（阿约万，WorldStatesmen作“1670?—1703年”），见于1680年代欧洲记载；欧洲诸公司于萨维王宫旁设商馆，'
           '于格莱乌埃筑堡。哈丰（1708年起）时海岸自16公里扩至64公里。达荷美阿加贾征服（1727年3月9日，WorldStatesmen）而止；至1775年据守近海设防岛屿之流亡诸王及其后达荷美治下诸酋'
           '已记录。传统（名义）起始：1580年（依传说之哈霍洛与克帕塞，D1 a）。证据等级A（I4 v1.24）：最早同时代记载为1680年代欧洲记载（阿格班格拉），在前半期内（中点1698年）。')

assert [(s['start'], s['end']) for s in d.spans(DAH)] == [('1600', '1894')]
d.set_span(DAH, 1, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[DAH],
           note_en=TAG[0] + 'The Fon kingdom of Danhome at Abomey, founded about 1600 by a branch of the royal house of Allada (Do-Aklin, then Dakodonou on the '
           'Abomey plateau); Houegbadja (1645–1685), its founder in most accounts, built the palaces of Abomey. Agaja conquered Allada (1724) and Whydah (1727); '
           'after Oyo\'s invasions (1726–1730) Dahomey paid tribute to Oyo to 1823 with its own succession, army and wars (tribute is no failure; enwiki infobox '
           '"vassal state of the Oyo Empire (1730–1823)"). Ghezo ended the tribute (1823) and defeated Oyo at Paonignan (1827); the attacks on Abeokuta failed '
           '(1851, 1864). After the First Franco-Dahomean War (1890) the second war ended with Béhanzin\'s defeat and the French protectorate (15 January 1894, '
           'WorldStatesmen; Abomey and a restored Allada as protectorates). Nominal end: 1900 (Agoli-agbo, installed by the French, reigned at Abomey until '
           'his deposition and the annexation of 12 February 1900). Evidence tier A (I4 v1.24): first contemporary record European accounts of Agaja\'s '
           'conquests (1724–1727), within the first half (midpoint 1747).',
           note_zh=TAG[1] + '阿波美之丰人达荷美王国，约1600年由阿拉达王族一支所建（多阿克林，继为阿波美高原上之达科多努）；韦格巴贾（1645—1685年），多数记载以之为开国者，建阿波美诸宫。'
           '阿加贾征服阿拉达（1724年）与维达（1727年）；奥约入侵（1726—1730年）后达荷美向奥约纳贡至1823年，而自有继承、军队与战事（纳贡不构成不符；英文维基信息框“奥约帝国之藩属国'
           '（1730—1823年）”）。盖佐停贡（1823年），于帕奥尼昂败奥约（1827年）；攻阿贝奥库塔皆败（1851、1864年）。第一次法达战争（1890年）后，第二次战争以贝汉津败亡与法国保护（1894年1月15日，'
           'WorldStatesmen；阿波美与复立之阿拉达皆为保护国）而止。名义终止：1900年（法国所立之阿戈利-阿博于阿波美在位，至1900年2月12日被废及吞并）。证据等级A（I4 v1.24）：最早同时代记载为'
           '欧洲人对阿加贾征服之记述（1724—1727年），在前半期内（中点1747年）。')

assert [(s['start'], s['end']) for s in d.spans(OYO)] == [('1570', '1836')]
d.set_span(OYO, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRC[OYO],
           note_en=TAG[0] + 'The Yoruba empire of the Alaafin. Oyo-Ile was founded, by tradition, by Oranmiyan (regarded as c. 1300); the Nupe occupied it about '
           '1535 and the dynasty lived in exile at Igboho for some 80 years. Counted from Abipa (c. 1570), who reoccupied Oyo-Ile (Law: "the Oyo Empire c. '
           '1600–c. 1836"). Its cavalry raided south from 1682, brought Allada under Oyo (1698) and made Dahomey tributary (1730; subjugated 1748); Oyo ruled '
           'about 150,000 km² by 1680 (enwiki infobox). The Basorun Gaha forced Alaafins to suicide (1754–1774) until Abiodun; Borgu (1783) and Nupe (1789) '
           'defeated it, Afonja\'s Ilorin seceded (1817) and joined the Sokoto Caliphate (1823), Dahomey ended its tribute (1823). Ends with Oluewu\'s death in '
           'the Eleduwe war and the abandonment of Oyo-Ile, destroyed by Ilorin (1835–1836). Traditional (nominal) start: 1300 (Oranmiyan; the Alaafins before '
           'Abipa from Ajaka to Ajiboyede are traditional). Evidence tier A (I4 v1.24): first contemporary record European reports of Oyo\'s cavalry on the '
           'coast (1698), within the first half (midpoint 1732).',
           note_zh=TAG[1] + '阿拉芬之约鲁巴帝国。依传说奥约伊莱为奥兰米扬所建（推定约1300年）；约1535年为努佩所占，王朝流亡伊格博霍约80年。自阿比帕（约1570年）起算，其重据奥约伊莱'
           '（劳：“奥约帝国约1600—约1836年”）。其骑兵自1682年南掠，使阿拉达服属奥约（1698年），使达荷美纳贡（1730年；1748年降服）；1680年奥约统治约15万平方公里（英文维基信息框）。'
           '巴索伦加哈迫诸阿拉芬自尽（1754—1774年），至阿比奥敦方止；奥约败于博尔古（1783年）与努佩（1789年），阿丰贾之伊洛林自立（1817年）并归索科托哈里发国（1823年），达荷美停贡（1823年）。'
           '奥卢埃武死于埃莱杜韦战争、奥约伊莱为伊洛林所毁而被弃（1835—1836年）而止。传统（名义）起始：1300年（奥兰米扬；阿比帕之前自阿贾卡至阿吉博耶德诸阿拉芬属传说）。证据等级A'
           '（I4 v1.24）：最早同时代记载为欧洲人关于奥约骑兵至海岸之报告（1698年），在前半期内（中点1732年）。')
d.add_span(OYO, start=1837, end=1895, start_precision=EX, end_precision=EX, certainty=PR, source=SRC[OYO],
           phase=dict(name_en='Atiba at Ago-Oja', name_zh='阿戈-奥贾之阿提巴', note_en='', note_zh=''),
           note_en='After a gap (1836–1837: Oyo-Ile destroyed by Ilorin and abandoned, the throne vacant "due to relocation", WorldStatesmen), the same title and '
           'house continued: Atiba Atobatele, a son of Alaafin Abiodun, refounded the Alaafinate at Ago d\'Oyo (New Oyo) and kept the claim over the Yoruba '
           'through titles given to the chiefs of Ibadan and Ijaye (§3.3: a continuation, D3 a; enwiki "Oyo Empire" § Ago d\'Oyo). Adelu (1859–1875) and '
           'Adeyemi I (from 1876) reigned through the Yoruba wars; Adeyemi signed a treaty with Britain (3 July 1888), not acted on before 1895 (R3 a). Ends '
           'when Captain Bower, the British Resident at Ibadan, attacked and burnt Oyo and wounded the Alaafin (12 November 1895, "Ogun Pepe"; contemporary '
           'press of 21–23 November 1895; enwiki\'s list has "12 November 1894"). Evidence tier A (I4 v1.24): the CMS missionaries and the Lagos government\'s '
           'records.',
           note_zh='经中断（1836—1837年：奥约伊莱为伊洛林所毁而被弃，王位“因迁徙而空缺”，WorldStatesmen）后，同一称号与王族延续：阿拉芬阿比奥敦之子阿提巴·阿托巴特莱于阿戈德奥约'
           '（新奥约）重建阿拉芬之位，并以授予伊巴丹与伊贾耶诸酋之衔维持对约鲁巴之宗主名义（§3.3：延续，D3 a；英文维基《奥约帝国》§阿戈德奥约）。阿德卢（1859—1875年）与阿德耶米一世'
           '（1876年起）历约鲁巴诸战；阿德耶米与英国订约（1888年7月3日），1895年前未付诸实施（R3 a）。驻伊巴丹英国专员鲍尔上尉攻焚奥约、伤阿拉芬（1895年11月12日，“佩佩之战”；1895年'
           '11月21—23日之当时报刊；英文维基王表作“1894年11月12日”）而止。证据等级A（I4 v1.24）：英国圣公会传教士与拉各斯政府之记载。')

# --- new polities (S297 C035, C054, C064, C065; X1334; W12; D2 a, D4 a, D6 a)
PN_SRC = ';'.join((W, BB, WBJ, IND))
GL_SRC = ';'.join((W, BB, WTG))
AN_SRC = ';'.join((W, BB, WGH))
IB_SRC = ';'.join((W, YO, WNG))
EG_SRC = ';'.join((W, YO, WNG))
BU_SRC = ';'.join((W, YO, WNG))
KA_SRC = ';'.join((W, YO, WNG))
KW_SRC = ';'.join((W, YO, WBJ))
PNO = d.add_polity(
    fields=dict(name_en='Kingdom of Porto-Novo', name_zh='波多诺伏王国', region_id='reg.west_africa', present_day_codes='BEN', founder_en='Te-Agbanlin',
                founder_zh='特阿格班林', evidence_tier='A', enwiki='List of rulers of Hogbonu (Porto-Novo)', wikidata=''),
    spans=[dict(start=1688, end=1882, start_precision=CI, end_precision=EX, certainty=PR, source=PN_SRC,
                note_en=TAG[0] + 'The Gun kingdom of Hogbonu (Ajashe to the Yoruba, Ajache Ipo, Little Ardra), founded by a branch of the royal house of '
                'Allada under Te-Agbanlin among Yoruba-speaking inhabitants (S297 C054; 1688 in WorldStatesmen and the enwiki list); named Porto-Novo by '
                'the Portuguese (1730). A tributary of Oyo, which protected it against Dahomey (tribute is no failure), and a rival port of the slave and '
                'palm-oil trade; Dahomey counted it its tributary in the 19th century. After the British bombardment (1861) King Sodji accepted French '
                'protection (23 February 1863), but France kept only a merchant agent, Daumas, and abandoned it (2 January 1865): not acted on (R3 a, D2 a). '
                'Ends with the protectorate of 14 April 1882 under Tofa, enforced with a resident from June 1882 (R3 a; the rule\'s example); Porto-Novo was '
                'incorporated into the colony of Dahomey (1883) and the kings continued as chefs supérieurs from 1908. Evidence tier A (I4 v1.24): first '
                'contemporary record European trade records of the 1730s, within the first half (midpoint 1785).',
                note_zh=TAG[1] + '霍格博努之贡人王国（约鲁巴人称阿贾谢，阿贾切伊波，小阿尔德拉），阿拉达王族一支于特阿格班林率领下在操约鲁巴语之居民中所建（S297 C054；WorldStatesmen与'
                '英文维基王表作1688年）；葡萄牙人名之曰波多诺伏（1730年）。奥约之纳贡国，受其保护以抗达荷美（纳贡不构成不符），为奴隶与棕榈油贸易之竞争港口；19世纪达荷美视之为其纳贡国。'
                '英军炮击（1861年）后，索吉王接受法国保护（1863年2月23日），然法国仅留商人代理人多马，旋即放弃（1865年1月2日）：未付诸实施（R3 a，D2 a）。托法时1882年4月14日之保护'
                '（1882年6月起驻扎专员，已付诸实施；R3 a之例）而止；波多诺伏1883年并入达荷美殖民地，1908年起诸王为“高级酋长”。证据等级A（I4 v1.24）：最早同时代记载为1730年代欧洲贸易记录，'
                '在前半期内（中点1785年）。')],
    phases=[P(1688, 1794, 'Hogbonu under Oyo\'s protection', '奥约保护下之霍格博努',
              'From Te-Agbanlin (1688): the kingdom of the Allada exiles, Oyo\'s protection against Dahomey, Porto-Novo named (1730), the interregnum of 1765–1775, until Huffon (1794).',
              '自特阿格班林（1688年）起：阿拉达流亡者之王国，奥约保护以抗达荷美，得名波多诺伏（1730年），1765—1775年之空位，至胡丰（1794年）止。'),
            P(1794, 1848, 'Ajache Ipo and the lagoon trade', '阿贾切伊波与潟湖贸易',
              'From Huffon (1794): the slave and palm-oil trade of the lagoon, the decline of Oyo, short reigns, until Sodji (1848).',
              '自胡丰（1794年）起：潟湖之奴隶与棕榈油贸易，奥约之衰，诸王在位短促，至索吉（1848年）止。'),
            P(1848, 1882, 'Sodji, Tofa and the protectorates', '索吉、托法与保护',
              'From Sodji (1848): the British bombardment (1861), the abandoned protectorate (1863–1865), the wars with Dahomey, until the French protectorate (1882).',
              '自索吉（1848年）起：英军炮击（1861年），被放弃之保护（1863—1865年），与达荷美之战，至法国保护（1882年）止。')],
    ratings={}, source=PN_SRC, reason_en='S297 C054 add (W12): the Kingdom of Porto-Novo (D2 a, to 1882)')
GLI = d.add_polity(
    fields=dict(name_en='Kingdom of Glidji', name_zh='格利吉王国', region_id='reg.west_africa', present_day_codes='TGO;BEN', founder_en='Ofori',
                founder_zh='奥福里', evidence_tier='A', enwiki='Gen-Mina people', wikidata=''),
    spans=[dict(start=1683, end=1886, start_precision=CI, end_precision=EX, certainty=PR, source=GL_SRC,
                note_en=TAG[0] + 'The Gen kingdom of Little Popo (Genyi): Ga refugees from the Akwamu conquest of Accra (1677–1681) were joined by Ofori, '
                '"the displaced king of Accra", who founded Glidji between 1683 and 1687 (enwiki; John Carter, the Royal African Company\'s factor at Ouidah, '
                'described it in 1687). Its Fio ruled the Ané town of Aného, a dependent administration from about 1750 (WorldStatesmen); Little Popo sent the '
                'largest contingent of the Danish coalition against Anlo (1784) and its prince negotiated the peace. The Lawson family set up a parallel '
                'chieftaincy at Aného (1821). A French agent\'s protectorate agreement (17 April 1885) was never acted on, the French keeping no presence '
                '(R3 a); ends when the Germans took over Little Popo (26 October 1886, WorldStatesmen) as part of Togo. Evidence tier A (I4 v1.24): first '
                'contemporary record Carter\'s description (1687), within the first half (midpoint 1784).',
                note_zh=TAG[1] + '小波波之格恩王国（格尼）：阿克瓦穆征服阿克拉（1677—1681年）后之加人难民，与“被逐之阿克拉王”奥福里会合，其于1683至1687年间建格利吉（英文维基；皇家'
                '非洲公司驻维达代理人约翰·卡特1687年有记述）。其菲奥统辖阿内人之阿内霍，约1750年起为附属治所（WorldStatesmen）；小波波为丹麦联军攻安洛（1784年）出兵最多，其王子主持议和。'
                '劳森家族于阿内霍另立并行酋长职（1821年）。法国代理人之保护协议（1885年4月17日）始终未付诸实施，法国未驻人（R3 a）；德国接管小波波（1886年10月26日，WorldStatesmen）'
                '并入多哥而止。证据等级A（I4 v1.24）：最早同时代记载为卡特之记述（1687年），在前半期内（中点1784年）。')],
    phases=[P(1683, 1725, 'Ofori and the Accra exiles', '奥福里与阿克拉流亡者',
              'From the founding of Glidji (c. 1683): the Ga exiles\' kingdom over the Ané of Aného, Folio Bebe I, until Assiongbon Dandje (1725).',
              '自建格利吉（约1683年）起：加人流亡者统辖阿内霍阿内人之王国，福利奥·贝贝一世，至阿西翁本·丹杰（1725年）止。'),
            P(1725, 1821, 'The Foli Bebe kings and Little Popo', '福利·贝贝诸王与小波波',
              'From Assiongbon Dandje (1725): the regencies between reigns, Aného\'s administration, the Sagbadre War (1784), until Lawson\'s chieftaincy at Aného (1821).',
              '自阿西翁本·丹杰（1725年）起：两王之间之摄政，阿内霍之治理，萨格巴德雷战争（1784年），至劳森于阿内霍立酋长职（1821年）止。'),
            P(1821, 1886, 'Glidji, Aného and the Germans', '格利吉、阿内霍与德国人',
              'From Lawson\'s parallel chieftaincy (1821): the emigrations to Agbodrafo and Agoué, the palm-oil trade, the French agreement (1885), until the German takeover (1886).',
              '自劳森之并行酋长职（1821年）起：向阿格博德拉福与阿古埃之迁徙，棕榈油贸易，法国协议（1885年），至德国接管（1886年）止。')],
    ratings={}, source=GL_SRC, reason_en='Add (W12, tested with the Popo kingdoms, S297 C054): the Kingdom of Glidji (to 1886)')
ANL = d.add_polity(
    fields=dict(name_en='Anlo Kingdom', name_zh='安洛王国', region_id='reg.west_africa', present_day_codes='GHA', founder_en='Togbui Sri I',
                founder_zh='托布伊·斯里一世', evidence_tier='A', enwiki='Anlo Ewe', wikidata=''),
    spans=[dict(start=1780, end=1874, start_precision=EX, end_precision=EX, certainty=PR, source=AN_SRC,
                note_en=TAG[0] + 'The Ewe state of the Anlo under the Awoamefia at Anloga on the Keta lagoon (X1334, S305 D3; W12): the Anlo came from Notsé in the '
                'later 17th century; their king, elected in turn from the Adzovia and Bate clans, lived in seclusion and ruled through the three wing chiefs '
                'of a military organisation taken from Akwamu (enwiki "Anlo Ewe"). Counted from Atsa (1780), the first Awoamefia with dated reigns '
                '(WorldStatesmen). Anlo acquired territory from its neighbours in its wars; the Danes and their allies razed Anloga in the Sagbadre War and '
                'built Fort Prinzenstein at Keta (1784), without power beyond its guns; a Danish-incited war with Keta followed (1790–1794). Britain bought '
                'the Danish forts (1850) and took Anloga into the Gold Coast colony about 25 years later (enwiki "Anloga"); a Hausa constabulary was based at '
                'Keta from 1874. Ends in 1874. Traditional (nominal) start: 1650 (Togbui Sri I, WorldStatesmen: "c.1650 Anlo state founded"; eight '
                'undated kings to Axolu Nunya, d. 1780). Evidence tier A (I4 v1.24): first contemporary record Danish reports and Isert\'s account (1784), '
                'within the first half (midpoint 1827).',
                note_zh=TAG[1] + '凯塔潟湖畔安洛加之阿沃阿梅菲亚治下安洛人之埃维国家（X1334，S305 D3；W12）：安洛人于17世纪后期自诺采迁来；其王由阿佐维亚与巴特两氏轮流选立，'
                '深居简出，经取法阿克瓦穆之军事组织中三翼酋长施治（英文维基《安洛埃维人》）。自阿察（1780年）起算，为首位在位有年代之阿沃阿梅菲亚（WorldStatesmen）。安洛于诸战中自邻邦'
                '取地；丹麦人及其盟军于萨格巴德雷战争中焚安洛加，于凯塔筑普林岑斯坦堡（1784年），其力不出炮射程；继以丹麦挑起之与凯塔之战（1790—1794年）。英国购丹麦诸堡（1850年），约'
                '25年后将安洛加纳入黄金海岸殖民地（英文维基《安洛加》）；1874年起凯塔驻豪萨警察队。1874年止。传统（名义）起始：1650年（托布伊·斯里一世，WorldStatesmen：“约1650年建'
                '安洛国”；至阿霍卢·努尼亚（卒于1780年）有八王无年代）。证据等级A（I4 v1.24）：最早同时代记载为丹麦报告及伊塞特之记述（1784年），在前半期内（中点1827年）。')],
    phases=[P(1780, 1850, 'Atsa, the Sagbadre War and Letsa Gbagba', '阿察、萨格巴德雷战争与莱察·格巴格巴',
              'From Atsa (1780): the Sagbadre War and Fort Prinzenstein (1784), the war with Keta (1790–1794), Letsa Gbagba, the acting rule of Awadada Anlo, until the Danish forts passed to Britain (1850).',
              '自阿察（1780年）起：萨格巴德雷战争与普林岑斯坦堡（1784年），与凯塔之战（1790—1794年），莱察·格巴格巴，阿瓦达达·安洛之代理，至丹麦诸堡归英（1850年）止。'),
            P(1850, 1874, 'Amedo Kpengla and the British', '阿梅多·克彭格拉与英国人',
              'From the British purchase of the Danish forts (1850): Amedo Kpengla, the Bremen mission at Keta (1853), British claims on the coast, until Anloga was taken into the colony (1874).',
              '自英国购丹麦诸堡（1850年）起：阿梅多·克彭格拉，不来梅传教会至凯塔（1853年），英国对海岸之主张，至安洛加纳入殖民地（1874年）止。')],
    ratings={}, source=AN_SRC, reason_en='X1334 (S305 D3) add, W12: Anlo (from 1780, the first dated reign; to 1874)')
IBA = d.add_polity(
    fields=dict(name_en='Ibadan Republic', name_zh='伊巴丹共和国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Maye Okunade',
                founder_zh='马耶·奥库纳德', evidence_tier='A', enwiki='Ibadan Republic', wikidata='Q131443094'),
    spans=[dict(start=1829, end=1893, start_precision=CI, end_precision=EX, certainty=PR, source=IB_SRC,
                note_en=TAG[0] + 'The Yoruba military republic of Ibadan (S297 C064): founded in 1829 as a war camp of warriors from Oyo, Ife and Ijebu, it '
                'grew into the leading Yoruba power after defeating Ilorin at Osogbo (1840 in enwiki "Ibadan"; c. 1838 in the "Ibadan Republic" infobox), '
                'halting the jihad, and between the 1860s and 1890s ruled much of northern and eastern Yorubaland. It had no crowned ruler: the Alaafin was '
                'recognised as king only nominally, with "practically zero control" (enwiki), and four lines of chiefs (civil under the Baale, the Balogun\'s '
                'military line, the Seriki and the Iyalode) held office by merit. It destroyed Ijaye (1862) and fought the Ekiti Parapo in the Kiriji War '
                '(1877–1886). Ends with the treaty of 15 August 1893, signed by the Baale Fijabi with the acting governor of Lagos, which placed it under '
                'British protection with a Resident, Captain Bower (R3 a: acted on). Counted from the foundation (1829; enwiki "Ibadan"). Evidence tier A (I4 '
                'v1.24): first contemporary record the CMS mission of the Hinderers (1852–1853), within the first half (midpoint 1861).',
                note_zh=TAG[1] + '伊巴丹之约鲁巴军事共和国（S297 C064）：1829年作为奥约、伊费与伊杰布诸战士之战营而建，于奥绍博败伊洛林（英文维基《伊巴丹》作1840年；《伊巴丹共和国》'
                '信息框作约1838年）、遏止圣战后成为约鲁巴首强，1860至1890年代统治约鲁巴北部与东部大片地区。其无加冕之君：阿拉芬名义上被奉为王，实则“几无控制”（英文维基），四系酋长'
                '（巴阿莱之民政系、巴洛贡之军事系、塞里基系与伊亚洛德系）以功任职。其灭伊贾耶（1862年），于基里吉战争中与埃基蒂联盟交战（1877—1886年）。1893年8月15日巴阿莱菲贾比与拉各斯'
                '代理总督所订条约置之于英国保护之下，驻专员鲍尔上尉（R3 a：已付诸实施）而止。自建城（1829年；英文维基《伊巴丹》）起算。证据等级A（I4 v1.24）：最早同时代记载为欣德勒夫妇之'
                '圣公会传教团（1852—1853年），在前半期内（中点1861年）。')],
    phases=[P(1829, 1851, 'The war camp and Osogbo', '战营与奥绍博',
              'From the foundation (1829): the war camp of the Oyo, Ife and Ijebu warriors, Oluyedun and Oluyole, the victory over Ilorin at Osogbo (1840), until Olugbode (1851).',
              '自建城（1829年）起：奥约、伊费与伊杰布战士之战营，奥卢耶敦与奥卢约莱，奥绍博之胜伊洛林（1840年），至奥卢戈博德（1851年）止。'),
            P(1851, 1871, 'Olugbode, Ogunmola and the Ijaye War', '奥卢戈博德、奥贡莫拉与伊贾耶战争',
              'From Olugbode (1851): the Hinderers\' mission, the Ijaye War and Ijaye\'s destruction (1860–1862), Ogunmola, until Latosa (1871).',
              '自奥卢戈博德（1851年）起：欣德勒夫妇之传教团，伊贾耶战争与伊贾耶之毁（1860—1862年），奥贡莫拉，至拉托萨（1871年）止。'),
            P(1871, 1893, 'Latosa and the Kiriji War', '拉托萨与基里吉战争',
              'From Latosa (1871): the empire over northern and eastern Yorubaland, the Kiriji War against the Ekiti Parapo (1877–1886), until the British treaty (1893).',
              '自拉托萨（1871年）起：统辖约鲁巴北部与东部之帝国，与埃基蒂联盟之基里吉战争（1877—1886年），至英国条约（1893年）止。')],
    ratings={}, source=IB_SRC, reason_en='S297 C064 add: the Ibadan Republic (1829–1893)')
EGB = d.add_polity(
    fields=dict(name_en='Egba of Abeokuta', name_zh='阿贝奥库塔之埃格巴', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Sodeke',
                founder_zh='索德克', evidence_tier='A', enwiki='Egba United Government', wikidata='Q5347700'),
    spans=[dict(start=1830, end=1914, start_precision=CI, end_precision=EX, certainty=PR, source=EG_SRC,
                note_en=TAG[0] + 'The Egba state of Abeokuta (S297 C065): after the Owu war and the break-up of the Egba forest towns, the Egba under Sodeke '
                'founded Abeokuta (1830; "1829" in WorldStatesmen) as a confederacy of townships led by a council of chiefs; it fought Dahomey (1843–1851) and '
                'defeated Dahomey\'s attacks (1851, 1864; Britannica), and from 1854 had an Alake (Okukenu) with the Ogboni council. The Egba United Board of '
                'Management (1865) and, after the British treaty of 1893 that recognised Egba independence, the Egba United Government (1898) with the Alake, '
                'a council and a secretary (William Alfred Allen, an Egba man) organised the state; the Lagos governor recognised it and appointed its first '
                'secretary, but did not install the Alake or govern (D4 a). Ends when Britain abrogated the treaty after the Ijemo disturbances and annexed '
                'Egbaland to Southern Nigeria (16 September 1914, WorldStatesmen). Evidence tier A (I4 v1.24): first contemporary record the CMS missionaries '
                'at Abeokuta (from 1846), within the first half (midpoint 1872).',
                note_zh=TAG[1] + '阿贝奥库塔之埃格巴国家（S297 C065）：奥武战争与埃格巴林地诸镇瓦解后，埃格巴人在索德克率领下建阿贝奥库塔（1830年；WorldStatesmen作“1829年”），为酋长'
                '会议所领之诸镇联合；其与达荷美交战（1843—1851年），击退达荷美之进攻（1851、1864年；不列颠百科），1854年起有阿拉克（奥库克努）与奥格博尼会议。埃格巴联合管理委员会（1865年），'
                '及英国1893年承认埃格巴独立之条约后之埃格巴联合政府（1898年），以阿拉克、议会与秘书（埃格巴人威廉·阿尔弗雷德·艾伦）组织国家；拉各斯总督承认之并委任首任秘书，然未立阿拉克，'
                '亦未施治（D4 a）。伊杰莫骚乱后英国废约、将埃格巴兰并入南尼日利亚（1914年9月16日，WorldStatesmen）而止。证据等级A（I4 v1.24）：最早同时代记载为阿贝奥库塔之圣公会传教士'
                '（1846年起），在前半期内（中点1872年）。')],
    phases=[P(1830, 1854, 'Sodeke and the council of chiefs', '索德克与酋长会议',
              'From the founding of Abeokuta (1830): Sodeke\'s leadership, the regencies, the wars with Dahomey and the victory of 1851, until the first Alake (1854).',
              '自建阿贝奥库塔（1830年）起：索德克之领导，诸摄政，与达荷美之战及1851年之胜，至首任阿拉克（1854年）止。'),
            P(1854, 1898, 'The Alakes and the Board of Management', '诸阿拉克与管理委员会',
              'From Okukenu (1854): Dahomey\'s second defeat (1864), the Egba United Board of Management (1865), the Yoruba wars, the treaty of 1893, until the Egba United Government (1898).',
              '自奥库克努（1854年）起：达荷美再败（1864年），埃格巴联合管理委员会（1865年），约鲁巴诸战，1893年条约，至埃格巴联合政府（1898年）止。'),
            P(1898, 1914, 'The Egba United Government', '埃格巴联合政府',
              'From the Egba United Government and Gbadebo I (1898): the Alake, council and secretaries, the railway and the Ijemo disturbances, until the annexation (1914).',
              '自埃格巴联合政府与格巴德博一世（1898年）起：阿拉克、议会与秘书，铁路与伊杰莫骚乱，至并入（1914年）止。')],
    ratings={}, source=EG_SRC, reason_en='S297 C065 add: the Egba of Abeokuta (D4 a, to 1914)')
BUS = d.add_polity(
    fields=dict(name_en='Kingdom of Bussa', name_zh='布萨王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Yerima Bussa',
                founder_zh='耶里马·布萨', evidence_tier='A', enwiki='Borgu', wikidata=''),
    spans=[dict(start=1730, end=1897, start_precision=CI, end_precision=EX, certainty=PR, source=BU_SRC,
                note_en=TAG[0] + 'The kingdom of the Kibe of Bussa on the Niger, the "older brother" and spiritual centre of the Borgu kingdoms founded by the '
                'Wasangari horsemen of the Kisra legend (X1289, S297 C035; D6 a). Bussa was attacked by Askia Muhammad (1505) and Askia Daoud (1558, 1563). '
                'Counted from Yerima Bussa (1730), the first king with dated reigns (WorldStatesmen; Kiseru Brodi before him undated). Borgu was reduced to '
                'vassalhood by Oyo after 1591 (tribute is no failure), regained its independence by defeating Oyo at Gberegburu (1783) and paid tribute until '
                '1818 (enwiki "Borgu"). Mungo Park died at Bussa (1806); Kitoro Gani Zara took the style of emir. Ends when Bussa was made part of the British '
                'Niger protectorate (18 February 1897, WorldStatesmen), ahead of the Anglo-French partition of Borgu (1898). Evidence tier A (I4 v1.24): first '
                'contemporary record Park\'s last journey (1806), within the first half (midpoint 1813).',
                note_zh=TAG[1] + '尼日尔河畔布萨之基贝王国，基斯拉传说中瓦桑加里骑士所建博尔古诸王国之“兄长”与精神中心（X1289，S297 C035；D6 a）。布萨曾遭阿斯基亚·穆罕默德'
                '（1505年）与阿斯基亚·达乌德（1558、1563年）攻击。自耶里马·布萨（1730年）起算，为首位在位有年代之王（WorldStatesmen；其前之基塞鲁·布罗迪无年代）。1591年后博尔古为奥约'
                '降为藩属（纳贡不构成不符），于格贝雷格布鲁败奥约（1783年）复独立，纳贡至1818年（英文维基《博尔古》）。芒戈·帕克死于布萨（1806年）；基托罗·加尼·扎拉改称埃米尔。布萨并入英国'
                '尼日尔保护地（1897年2月18日，WorldStatesmen）而止，在英法瓜分博尔古（1898年）之前。证据等级A（I4 v1.24）：最早同时代记载为帕克之最后旅程（1806年），在前半期内（中点1813年）。')],
    phases=[P(1730, 1783, 'Yerima Bussa and Oyo\'s overlordship', '耶里马·布萨与奥约之宗主权',
              'From Yerima Bussa (1730): the Kibe under Oyo\'s overlordship, Kigera I and Jibrim, until the victory over Oyo at Gberegburu (1783).',
              '自耶里马·布萨（1730年）起：奥约宗主权下之基贝，基格拉一世与吉布林，至于格贝雷格布鲁胜奥约（1783年）止。'),
            P(1783, 1835, 'Gberegburu, Park and Kitoro', '格贝雷格布鲁、帕克与基托罗',
              'From the victory at Gberegburu (1783): the end of the tribute (1818), Park\'s death at Bussa (1806), Kitoro Gani Zara\'s long reign, until his death (1835).',
              '自格贝雷格布鲁之胜（1783年）起：贡赋之止（1818年），帕克死于布萨（1806年），基托罗·加尼·扎拉之长治，至其去世（1835年）止。'),
            P(1835, 1897, 'The Ilorin wars and the Niger protectorate', '伊洛林诸战与尼日尔保护地',
              'From Kisaru Kisan Dogo (1835): the war of 1837 against Ilorin, Waruko Gajere, Kigera II, the Royal Niger Company, until the British protectorate (1897).',
              '自基萨鲁·基桑·多戈（1835年）起：1837年抗伊洛林之战，瓦鲁科·加杰雷，基格拉二世，皇家尼日尔公司，至英国保护（1897年）止。')],
    ratings={}, source=BU_SRC, reason_en='X1289 (S301 D6 a) re-read: the Kingdom of Bussa added (W12, D6 a)')
KAI = d.add_polity(
    fields=dict(name_en='Kingdom of Kaiama', name_zh='凯亚马王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Sabi Agba',
                founder_zh='萨比·阿格巴', evidence_tier='B', enwiki='Kaiama, Kwara State', wikidata=''),
    spans=[dict(start=1770, end=1897, start_precision=CI, end_precision=EX, certainty=DI, source=KA_SRC,
                note_en=TAG[0] + 'A Borgu kingdom of the Bariba (Bokobaru) between Bussa and Oyo (X1289; D6 a): an offshoot of Bussa (WorldStatesmen) or one of the '
                'petty kingdoms founded by princes of Nikki in the 18th century (enwiki "Nikki, Benin"); its kings are dated without a break from Sabi Agba '
                '(c. 1770). Its leader fell with Nikki\'s and the Alaafin in the war against Ilorin (1837, enwiki "Borgu"). No act of Nikki or Bussa installing '
                'its kings is recorded in the sources read (D6 a). Ends with Bussa\'s under the British Niger protectorate (1897; the British West African '
                'Frontier Force in Borgu and the partition of 1898), `disputed`: the first British act at Kaiama is not in the sources read. Evidence tier B '
                '(I4 v1.24): no contemporary record read before the 19th century.',
                note_zh=TAG[1] + '介于布萨与奥约之间之巴里巴（博科巴鲁）人博尔古王国（X1289；D6 a）：布萨之分支（WorldStatesmen），或为18世纪尼基王子所建诸小王国之一（英文维基《尼基》）；'
                '其王自萨比·阿格巴（约1770年）起连续有年代。其首领与尼基之首领及阿拉芬同殁于抗伊洛林之战（1837年，英文维基《博尔古》）。所读资料未载尼基或布萨立其王（D6 a）。与布萨同时'
                '入英国尼日尔保护地（1897年；英国西非边防军驻博尔古及1898年之瓜分）而止，`disputed`：所读资料未载英国在凯亚马之首次行动。证据等级B（I4 v1.24）：所读资料中无19世纪前之同时代记载。')],
    phases=[P(1770, 1830, 'Sabi Agba to Yaru Iloride', '自萨比·阿格巴至亚鲁·伊洛里德',
              'From Sabi Agba (c. 1770): the Bariba kingdom between Bussa and Oyo, Mora Kato and Mora Amali, until Kitaru I (1830).',
              '自萨比·阿格巴（约1770年）起：介于布萨与奥约之间之巴里巴王国，莫拉·卡托与莫拉·阿马利，至基塔鲁一世（1830年）止。'),
            P(1830, 1897, 'Kitaru, Kimora and the colonial race', '基塔鲁、基莫拉与殖民争夺',
              'From Kitaru I (1830): the war of 1837, Kimora I\'s long reign, the race for Borgu, until the British protectorate (1897).',
              '自基塔鲁一世（1830年）起：1837年之战，基莫拉一世之长治，博尔古之争夺，至英国保护（1897年）止。')],
    ratings={}, source=KA_SRC, reason_en='X1289 re-read: the Kingdom of Kaiama added (W12, D6 a)')
KWA = d.add_polity(
    fields=dict(name_en='Kingdom of Kouandé', name_zh='宽代王国', region_id='reg.west_africa', present_day_codes='BEN', founder_en='Woru Wari I',
                founder_zh='沃鲁·瓦里一世', evidence_tier='B', enwiki='List of rulers of the Bariba state of Kwande', wikidata=''),
    spans=[dict(start=1790, end=1898, start_precision=EX, end_precision=EX, certainty=DI, source=KW_SRC,
                note_en=TAG[0] + 'The Bariba kingdom of Kwande (Kouandé) in western Borgu, once part of the Borgu federation, "a monarchy since at least the 18th '
                'century" (enwiki "Kouandé"; X1289, D6 a). Counted from Woru Wari I (1790), the first Bangana in the lists, which are dated without a break '
                '(enwiki list = WorldStatesmen, "1790 Bariba state of Kwande founded"). No act of Nikki installing its kings is recorded in the sources read. '
                'Ends with the Anglo-French convention dividing Borgu (1898), which left Kouandé in French Dahomey; Woru Wari II died in 1897 and Suanru '
                'reigned from 5 March 1898 under the French (`disputed`: the first French act at Kouandé is not in the sources read). Traditional (nominal) '
                'start: 1709 (enwiki list: "Foundation of Kwanda state"). Evidence tier B (I4 v1.24): no contemporary record read before the colonial period.',
                note_zh=TAG[1] + '博尔古西部之巴里巴人宽代王国，曾属博尔古联盟，“至迟18世纪即有王国”（英文维基《宽代》；X1289，D6 a）。自沃鲁·瓦里一世（1790年）起算，为诸表中首位班加纳，'
                '其后连续有年代（英文维基王表与WorldStatesmen同，“1790年建巴里巴人宽代国”）。所读资料未载尼基立其王。英法分博尔古之协定（1898年）将宽代划入法属达荷美而止；沃鲁·瓦里二世'
                '1897年卒，苏安鲁1898年3月5日起在法国治下在位（`disputed`：所读资料未载法国在宽代之首次行动）。传统（名义）起始：1709年（英文维基王表：“宽达国建立”）。证据等级B（I4 v1.24）：'
                '所读资料中无殖民时期前之同时代记载。')],
    phases=[P(1790, 1833, 'Woru Wari I to Soru I', '自沃鲁·瓦里一世至索鲁一世',
              'From Woru Wari I (1790): the Bariba kingdom of western Borgu, Woru Suru I and Soru I, until Soru I\'s death (1833).',
              '自沃鲁·瓦里一世（1790年）起：博尔古西部之巴里巴王国，沃鲁·苏鲁一世与索鲁一世，至索鲁一世去世（1833年）止。'),
            P(1833, 1898, 'Buku Ya Dari to Woru Wari II', '自布库·亚·达里至沃鲁·瓦里二世',
              'From Bio Doko and Buku Ya Dari (1833): the long reigns of Wonkuru and Woru Wari II, the race for Borgu, until the partition (1898).',
              '自比奥·多科与布库·亚·达里（1833年）起：翁库鲁与沃鲁·瓦里二世之长治，博尔古之争夺，至瓜分（1898年）止。')],
    ratings={}, source=KW_SRC, reason_en='X1289 re-read: the Kingdom of Kouandé added (W12, D6 a)')
NEW = (PNO, GLI, ANL, IBA, EGB, BUS, KAI, KWA)
for p_ in NEW:
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
ALL = LEG + NEW
for k_, v_ in dict(PNO=PN_SRC, GLI=GL_SRC, ANL=AN_SRC, IBA=IB_SRC, EGB=EG_SRC, BUS=BU_SRC, KAI=KA_SRC, KWA=KW_SRC).items():
    SRC[globals()[k_]] = v_

# relations (the legacy P00815 vassal_of P00806, 1730–1823, is kept)
d.add_relation(ARD, DAH, 'merged_into', start='1724', certainty=C, source=SRC[ARD], note_en='Conquered by Agaja (March 1724)', note_zh='为阿加贾所征服（1724年3月）')
d.add_relation(WHY, DAH, 'merged_into', start='1727', certainty=C, source=SRC[WHY], note_en='Conquered by Agaja (9 March 1727)', note_zh='为阿加贾所征服（1727年3月9日）')
d.add_relation(ARD, OYO, 'vassal_of', start='1698', end='1724', certainty=PR, source=SRC[ARD], note_en='Under Oyo after its cavalry\'s attacks (1698; enwiki list of Alaafins)',
               note_zh='奥约骑兵来攻后服属奥约（1698年；英文维基阿拉芬列表）')
d.add_relation(BUS, OYO, 'vassal_of', start='1730', end='1783', certainty=DI, source=SRC[BUS], note_en='Borgu reduced to vassalhood by Oyo after 1591 until Gberegburu (1783); tribute to 1818 (enwiki "Borgu")',
               note_zh='1591年后博尔古为奥约降为藩属，至格贝雷格布鲁（1783年）；纳贡至1818年（英文维基《博尔古》）')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[ARD] = d.rephase(ARD, [
    P(1550, 1610, 'Kopon\'s kingdom and the Portuguese', '科蓬之王国与葡萄牙人',
      'From the kingdom of the Tado emigrants (c. 1550): the first Portuguese contact (1553), Allada on Portuguese maps (1570), Kopon, until his death (1610).',
      '自塔多移民之王国（约1550年）起：与葡萄牙人首次接触（1553年），阿拉达见于葡萄牙地图（1570年），科蓬，至其去世（1610年）止。'),
    P(1610, 1698, 'Great Ardra and the slave trade', '大阿尔德拉与奴隶贸易',
      'From Hunungungu (1610): the succession dispute and the emigrations, the ports of Offra, Jaquin and Whydah, the slave trade of 1640–1690, until Oyo\'s conquest (1698).',
      '自胡农贡古（1610年）起：继位之争与外迁，奥弗拉、贾昆与维达诸港，1640—1690年之奴隶贸易，至奥约征服（1698年）止。'),
    P(1698, 1724, 'Under Oyo to the Dahomean conquest', '奥约之下至达荷美征服',
      'From Oyo\'s conquest (1698): Allada under Oyo, Whydah\'s rise and Dahomey\'s pressure from the north, until Agaja\'s conquest (1724).',
      '自奥约征服（1698年）起：奥约治下之阿拉达，维达之兴与达荷美自北方之压迫，至阿加贾征服（1724年）止。')], source=SRC[ARD])
PH[WHY] = d.rephase(WHY, [
    P(1670, 1708, 'Agbangla and the slave port', '阿格班格拉与奴隶港',
      'From Agbangla (c. 1670): independence from Allada, the European lodges at Savi and the forts at Glehue, Aysan, until Haffon (1708).',
      '自阿格班格拉（约1670年）起：脱离阿拉达而独立，萨维之欧洲商馆与格莱乌埃之诸堡，阿伊桑，至哈丰（1708年）止。'),
    P(1708, 1727, 'Haffon and the Dahomean conquest', '哈丰与达荷美征服',
      'From Haffon (1708): the French and English gifts at his accession, the coast extended to 64 km, until Agaja\'s conquest (1727).',
      '自哈丰（1708年）起：其即位时法英之赠礼，海岸扩至64公里，至阿加贾征服（1727年）止。')], source=SRC[WHY])
PH[DAH] = d.rephase(DAH, [
    P(1600, 1645, 'Do-Aklin and Dakodonou on the Abomey plateau', '阿波美高原之多阿克林与达科多努',
      'From the Aja settlement on the Abomey plateau (c. 1600): Do-Aklin, Dakodonou\'s conquests among the Gedevi chiefs, until Houegbadja (1645).',
      '自阿贾人定居阿波美高原（约1600年）起：多阿克林，达科多努征服格德维诸酋，至韦格巴贾（1645年）止。'),
    P(1645, 1718, 'Houegbadja and Akaba', '韦格巴贾与阿卡巴',
      'From Houegbadja (1645): the palaces of Abomey, raids beyond the plateau, Akaba and Hangbe, until Agaja (1718).',
      '自韦格巴贾（1645年）起：阿波美诸宫，高原以外之劫掠，阿卡巴与汉格贝，至阿加贾（1718年）止。'),
    P(1718, 1740, 'Agaja\'s conquests', '阿加贾之征服',
      'From Agaja (1718): the standing army, Allada (1724) and Whydah (1727) conquered, Oyo\'s invasions and the tribute (1726–1730), until his death (1740).',
      '自阿加贾（1718年）起：常备军，征服阿拉达（1724年）与维达（1727年），奥约入侵与纳贡（1726—1730年），至其去世（1740年）止。'),
    P(1740, 1818, 'Tribute to Oyo from Tegbesu to Adandozan', '自特格贝苏至阿丹多赞之向奥约纳贡',
      'From Tegbesu (1740): the administration of the conquests, the kpojito, the slave trade at Whydah, Kpengla and Agonglo, Adandozan, until his deposition (1818).',
      '自特格贝苏（1740年）起：治理所征之地，王母“克波吉托”，维达之奴隶贸易，克彭格拉与阿贡格洛，阿丹多赞，至其被废（1818年）止。'),
    P(1818, 1858, 'Ghezo and independence', '盖佐与独立',
      'From Ghezo (1818): the end of Oyo\'s tribute (1823), the Agojie, the palm-oil trade, the defeat at Abeokuta (1851), until his death (1858).',
      '自盖佐（1818年）起：停止向奥约纳贡（1823年），女兵“阿戈吉”，棕榈油贸易，阿贝奥库塔之败（1851年），至其去世（1858年）止。'),
    P(1858, 1894, 'Glele, Béhanzin and the French wars', '格莱莱、贝汉津与法国战争',
      'From Glele (1858): the second defeat at Abeokuta (1864), Porto-Novo and Cotonou disputed with France, the Franco-Dahomean wars (1890, 1892–1894), until the protectorate (1894).',
      '自格莱莱（1858年）起：阿贝奥库塔再败（1864年），与法国争波多诺伏与科托努，法达战争（1890年、1892—1894年），至保护（1894年）止。')], source=SRC[DAH])
PH[OYO] = d.rephase(OYO, [
    P(1570, 1659, 'Abipa and the return to Oyo-Ile', '阿比帕与重返奥约伊莱',
      'From Abipa (c. 1570): Oyo-Ile reoccupied (c. 1610), the failed attack on Benin, Obalokun and the coming of salt from the Europeans, until Odarawu\'s overthrow (1659).',
      '自阿比帕（约1570年）起：重据奥约伊莱（约1610年），攻贝宁未果，奥巴洛昆与欧洲人之盐，至奥达拉乌被废（1659年）止。'),
    P(1659, 1724, 'The Oyo Mesi and the cavalry empire', '奥约梅西与骑兵帝国',
      'From Kanran (1659): Alaafins rejected by the Oyo Mesi, raids to the coast from 1682, Allada brought under Oyo (1698), until Ojigi (c. 1724).',
      '自坎兰（1659年）起：诸阿拉芬为奥约梅西所弃，1682年起掠至海岸，阿拉达服属奥约（1698年），至奥吉吉（约1724年）止。'),
    P(1724, 1774, 'Ojigi, the Dahomey wars and Gaha', '奥吉吉、达荷美之战与加哈',
      'From Ojigi (c. 1724): the invasions of Dahomey and its tribute (1730, 1748), the Basorun Gaha\'s ascendancy (1754–1774), until Abiodun (1774).',
      '自奥吉吉（约1724年）起：入侵达荷美及其纳贡（1730、1748年），巴索伦加哈专权（1754—1774年），至阿比奥敦（1774年）止。'),
    P(1774, 1796, 'Abiodun and Awole', '阿比奥敦与阿沃莱',
      'From Abiodun\'s overthrow of Gaha (1774): the peak of the empire, the defeats by Borgu (1783) and Nupe (1789), Awole and Afonja, until Awole\'s suicide (1796).',
      '自阿比奥敦除加哈（1774年）起：帝国之极盛，败于博尔古（1783年）与努佩（1789年），阿沃莱与阿丰贾，至阿沃莱自尽（1796年）止。'),
    P(1796, 1836, 'Afonja, Ilorin and the fall of Oyo-Ile', '阿丰贾、伊洛林与奥约伊莱之陷',
      'From Adebo (1796): short reigns and the interregnum (1797–1802), Ilorin\'s secession (1817) and its jihad, Dahomey\'s independence (1823), until the Eleduwe war and Oyo-Ile abandoned (1836).',
      '自阿德博（1796年）起：在位短促与空位（1797—1802年），伊洛林自立（1817年）及其圣战，达荷美独立（1823年），至埃莱杜韦战争与奥约伊莱被弃（1836年）止。'),
    P(1837, 1859, 'Atiba at Ago-Oja', '阿戈-奥贾之阿提巴',
      'From Atiba\'s refoundation at Ago d\'Oyo (1837): titles for the chiefs of Ibadan and Ijaye, the Ijaye quarrel, until his death (1859).',
      '自阿提巴于阿戈德奥约重建（1837年）起：授伊巴丹与伊贾耶诸酋以衔，与伊贾耶之争，至其去世（1859年）止。'),
    P(1859, 1895, 'Adelu, Adeyemi I and the Yoruba wars', '阿德卢、阿德耶米一世与约鲁巴诸战',
      'From Adelu (1859): the Ijaye War, Adeyemi I through the Kiriji War, the British treaty (1888), until Bower\'s attack on Oyo (1895).',
      '自阿德卢（1859年）起：伊贾耶战争，阿德耶米一世历基里吉战争，英国条约（1888年），至鲍尔攻奥约（1895年）止。')], source=SRC[OYO])

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CI, ep=CI, acting=F, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', acting=F, src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(pid_, rid, en):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=en, source=SRC[pid_])
    N_DEL += 1
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'
EW, EWZ = 'enwiki', '英文维基'
def rows(pid_, data, title, src=None):
    """data: (name_en, name_zh, start, end, sp, ep, cert, note_en, note_zh[, role, acting])"""
    for x in data:
        en, zh, s, e, sp, ep, cert, nen, nzh = x[:9]
        role = x[9] if len(x) > 9 else 'monarch'
        acting = x[10] if len(x) > 10 else F
        add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=sp, ep=ep, role=role, acting=acting, src=src)

# --- Ardra (D1 a): the 17 traditional kings before Kopon (c. 1440–1590, Stewart via enwiki) are outside the span and deleted; 5 kept, 1 added
for rid in ['R0142%02d' % i for i in range(25, 42)]:
    dele(ARD, rid, f'{rid}: a traditional king of Stewart\'s list before Kopon ("first historical king", enwiki), before the span start c. 1550 (S306 D1 a); named in the span note')
chk(ARD, 'R014242', 1590, 1610, PR, f'{EW}: "c. 1590–1610, first historical king"; {WW} "De Kokpon c.1590 – 1610"', f'{EWZ}：“约1590—1610年，首位历史上之王”；{WWZ}作“德科科蓬约1590—1610年”',
    'title.ajahutonon', ep=EX, name_en='Kopon', name_zh='科蓬', alt_name_en='De Kokpon', alt_name_zh='德科科蓬')
chk(ARD, 'R014243', 1610, '', DI, f'{EW}: "c. 1610–?"; {WW} "1610 – 16.." (Hounou Gouingoin), after Avessou Dangawa and Lamadje Pokonu in 1610', f'{EWZ}：“约1610年—？”；{WWZ}作“1610—16..年”，列于1610年之阿韦苏·丹加瓦与拉马杰·波科努之后',
    'title.ajahutonon', ep=UN)
chk(ARD, 'R014244', '', 1660, DI, f'{EW}: "?–c. 1660"; {WW} places him in 1610 (Kpokponou da Vomadje), before Hunungungu', f'{EWZ}：“？—约1660年”；{WWZ}置之于1610年（科波科波努·达沃马杰），在胡农贡古之前',
    'title.ajahutonon', sp=UN)
chk(ARD, 'R014245', 1660, '', DI, f'{EW}: "c. 1660–?"; not in {WW}', f'{EWZ}：“约1660年—？”；{WWZ}未载', 'title.ajahutonon', ep=UN)
add(ARD, 'gBagwe', '格巴格韦', '', 1703, DI, f'{EW}: "gBagwe Amar agomê-yewa, c. 1620–1703" (dates overlapping his predecessors); {WW} ".... – ...." (Gba Goue)', f'{EWZ}：“格巴格韦·阿马尔·阿戈梅-耶瓦，约1620—1703年”（与前王年代重叠）；{WWZ}作“…—…”（格巴·古埃）',
    'title.ajahutonon', sp=UN, ep=CI)
chk(ARD, 'R014246', '', 1724, PR, f'{EW}: "?–March 1724"; {WW} ".... – Mar 1724 De Adjara (De Chada), d. 1724", killed in Agaja\'s conquest', f'{EWZ}：“？—1724年3月”；{WWZ}作“…—1724年3月 德阿贾拉（德查达），卒于1724年”，死于阿加贾之征服',
    'title.ajahutonon', sp=UN, ep=EX)

# --- Whydah (D1 a): 3 legacy rows = WorldStatesmen; Haholo and Kpasse (before independence) in the span note
chk(WHY, 'R015590', 1670, 1703, PR, f'{EW}: Agbangla, the third king, attested in European sources in the 1680s; {WW} "1670? – 1703 Ayohuan (Ayohwan) (or Agbangla)"', f'{EWZ}：第三王阿格班格拉，见于1680年代欧洲记载；{WWZ}作“1670?—1703年 阿约万（或阿格班格拉）”',
    'title.ahosu', ep=EX, alt_name_en='Agbangla', alt_name_zh='阿格班格拉')
chk(WHY, 'R015591', 1703, 1708, PR, f'{WW} "1703 – 1708 Aysan (= Amah)"; the legacy start 1704', f'{WWZ}作“1703—1708年 阿伊桑（=阿马）”；旧行起始1704年', 'title.ahosu', sp=EX, ep=EX)
chk(WHY, 'R015592', 1708, 1727, C, f'{EW}: rose to power in 1708, deposed when Dahomey conquered Whydah (1727); {WW} "1708 – 1727 Hufon (Huffon), d. 1733"', f'{EWZ}：1708年掌权，1727年达荷美征服维达时被废；{WWZ}作“1708—1727年 胡丰，卒于1733年”',
    'title.ahosu', sp=EX, ep=EX)

# --- Dahomey: 13 legacy rows = enwiki "King of Dahomey" and WorldStatesmen (Hangbe a regent, `disputed`)
for rid, s, e, sp, ep, cert, nen, nzh, extra in [
        ('R015668', 1600, 1625, CI, CI, PR, f'{EW}: "c. 1600", leader of the Fon settlement on the Abomey plateau; {WW} "c.1600 – c.1625 Do-Aklin (Gangnihessou)"', f'{EWZ}：“约1600年”，丰人定居阿波美高原之首领；{WWZ}作“约1600—约1625年 多阿克林（甘尼赫苏）”', {}),
        ('R015669', 1625, 1645, CI, EX, PR, f'{EW}: "c. 1625 to 1645", founder of the Kingdom of Abomey; {WW} "c.1625 – 1645, d. 1645"', f'{EWZ}：“约1625至1645年”，阿波美王国之建立者；{WWZ}作“约1625—1645年，卒于1645年”', {}),
        ('R015670', 1645, 1685, EX, EX, PR, f'{EW} list "1645 to 1685" (the "Dahomey" table: 1680); {WW} "1645 – 1685"', f'{EWZ}列表作“1645至1685年”（《达荷美》表作1680年）；{WWZ}作“1645—1685年”', {}),
        ('R015671', 1685, 1716, EX, EX, PR, f'{EW} list "1685 to 1716" (the "Dahomey" table: 1680–1708); {WW} "1685 – 1716"', f'{EWZ}列表作“1685至1716年”（《达荷美》表作1680—1708年）；{WWZ}作“1685—1716年”', {}),
        ('R015672', 1716, 1718, EX, EX, DI, f'{EW}: "Queen or Regent"; ruled between Akaba and Agaja for three months or three years (Bay) and is in no king list; {WW} "Hangbe (f) - Regent"',
         f'{EWZ}：“女王或摄政”；于阿卡巴与阿加贾之间执政三月或三年（贝），不见于诸王表；{WWZ}作“汉格贝（女）摄政”', dict(role='regent', title_id='title.queen_regent')),
        ('R015673', 1718, 1740, EX, EX, PR, f'{EW} list "1718 to 1740" (the "Dahomey" article: from 1708); {WW} "1718 – 1740"', f'{EWZ}列表作“1718至1740年”（《达荷美》正文：1708年起）；{WWZ}作“1718—1740年”', {}),
        ('R015674', 1740, 1774, EX, EX, C, f'{EW} "1740 to 1774"; {WW} "1740 – 17 May 1774"; Britannica 1732–74', f'{EWZ}作“1740至1774年”；{WWZ}作“1740—1774年5月17日”；不列颠百科作1732—1774年', {}),
        ('R015675', 1774, 1789, EX, EX, C, f'{EW} "1774 to 1789"; {WW} "1774 – 17 Apr 1789"', f'{EWZ}作“1774至1789年”；{WWZ}作“1774—1789年4月17日”', {}),
        ('R015676', 1789, 1797, EX, EX, C, f'{EW} "1789 to 1797"; {WW} "1789 – 1 May 1797"', f'{EWZ}作“1789至1797年”；{WWZ}作“1789—1797年5月1日”', {}),
        ('R015677', 1797, 1818, EX, EX, PR, f'{EW} "1797 to 1818, Ahosu or Regent; excluded in some lists"; {WW} "possibly originally regent to 1804"', f'{EWZ}作“1797至1818年，国王或摄政；部分王表不载”；{WWZ}作“或初为摄政至1804年”', {}),
        ('R015678', 1818, 1858, EX, EX, C, f'{EW} "1818 to 1858"; {WW} "1818 – Dec 1858"', f'{EWZ}作“1818至1858年”；{WWZ}作“1818—1858年12月”', {}),
        ('R015679', 1858, 1889, EX, EX, C, f'{EW} "1858 to 1889"; {WW} "Dec 1858 – 29 Dec 1889"', f'{EWZ}作“1858至1889年”；{WWZ}作“1858年12月—1889年12月29日”', {}),
        ('R015680', 1889, 1894, EX, EX, C, f'{EW} "1889 to 1894, final independent King"; {WW} "30 Dec 1889 – 15 Jan 1894"', f'{EWZ}作“1889至1894年，末代独立之王”；{WWZ}作“1889年12月30日—1894年1月15日”', {})]:
    chk(DAH, rid, s, e, cert, nen, nzh, extra.pop('title_id', 'title.ahosu'), sp=sp, ep=ep, **extra)

# --- Oyo: 21 legacy rows checked against enwiki "List of rulers of the Yoruba state of Oyo" (Johnson; "dates before the 19th century are
#     speculative") and WorldStatesmen (from 1692: a different succession to 1754); Oluodo and Ajagbo (undated, 1599–1659) and Labisi (17 days in
#     July 1754, never formally installed) in the notes; 6 rows added (a regent, the Basorun Gaha, the three Alaafins of New Oyo and a regent)
OYW = f'{WW} has another succession from 1692 (Onisile I 1692–1698, Ojigi 1698–1708, Agaza 1708–1732, Amuniwaiye 1732–1746)'
OYWZ = f'{WWZ}自1692年起另有一序（奥尼西莱一世1692—1698年，奥吉吉1698—1708年，阿加扎1708—1732年，阿穆尼瓦耶1732—1746年）'
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R015555', 1570, 1588, CI, CI, DI, f'{EW}: "1570–1588", also Ogbolu; rebuilt Oyo-Ile as capital; not in {WW} (from 1692)', f'{EWZ}：“1570—1588年”，亦称奥格博卢；重建奥约伊莱为都；{WWZ}未载（始于1692年）'),
        ('R015556', 1588, 1599, CI, CI, DI, f'{EW}: "1588–1599", Europeans bringing salt arrive; his successors Oluodo and Ajagbo are undated (not entered)', f'{EWZ}：“1588—1599年”，携盐之欧洲人来到；其后之奥卢奥多与阿贾格博无年代（未录入）'),
        ('R015557', '', 1659, UN, CI, DI, f'{EW}: "???? to 1659", the first Alaafin recorded as overthrown by the Oyo Mesi; the legacy start 1659 has no source', f'{EWZ}：“？—1659年”，首位见载为奥约梅西所废之阿拉芬；旧行起始1659年无出处'),
        ('R015558', 1659, 1665, CI, CI, DI, f'{EW}: "1659–1665", killed in a mutiny after refusing to commit suicide', f'{EWZ}：“1659—1665年”，拒自尽后死于兵变'),
        ('R015559', 1665, 1676, CI, CI, DI, f'{EW}: "1665–1676", overthrown by the Oyo Mesi', f'{EWZ}：“1665—1676年”，为奥约梅西所废'),
        ('R015560', 1676, 1690, CI, CI, DI, f'{EW}: "1676–1690", a minor under the Basorun\'s regency, later rejected', f'{EWZ}：“1676—1690年”，幼时由巴索伦摄政，后被弃'),
        ('R015561', 1690, 1692, CI, CI, DI, f'{EW}: "1690–1692", assassinated; {OYW}', f'{EWZ}：“1690—1692年”，遇刺；{OYWZ}'),
        ('R015562', 1724, 1735, CI, CI, DI, f'{EW}: "c. 1724 to 1735", conquered Dahomey (1730); {WW} "1698 – 1708 Ojigi (2nd time)"; the years 1692–1724 are a gap in {EW}', f'{EWZ}：“约1724至1735年”，征服达荷美（1730年）；{WWZ}作“1698—1708年 奥吉吉（第二次）”；1692—1724年{EWZ}空缺'),
        ('R015563', 1735, 1746, CI, CI, DI, f'{EW}: "c. 1735–1746"; {OYW}', f'{EWZ}：“约1735—1746年”；{OYWZ}'),
        ('R015564', 1746, 1746, CI, CI, DI, f'{EW}: "c. 1746", assassinated; {WW} "1732 – 1746"', f'{EWZ}：“约1746年”，遇刺；{WWZ}作“1732—1746年”'),
        ('R015565', 1746, 1754, CI, EX, PR, f'{EW}: "c. 1746 to 1754", rejected by the Oyo Mesi; {WW} "1746 – 1754 Onisile II"', f'{EWZ}：“约1746至1754年”，为奥约梅西所弃；{WWZ}作“1746—1754年 奥尼西莱二世”'),
        ('R015566', 1754, 1754, EX, EX, PR, f'{EW}: "July 1754 to October 1754", about 130 days, compelled to suicide by Gaha; Labisi (17 days before him, never formally installed) not entered; {WW} "1754 Awonbiioju"', f'{EWZ}：“1754年7月至10月”，约130日，为加哈迫令自尽；其前之拉比西（17日，未正式即位）未录入；{WWZ}作“1754年 阿翁比约朱”'),
        ('R015567', 1754, 1768, EX, CI, PR, f'{EW}: "1754 to c. 1768", forced to suicide by Gaha; {WW} "1754 Agboluaje"', f'{EWZ}：“1754至约1768年”，为加哈迫令自尽；{WWZ}作“1754年 阿格博卢阿杰”'),
        ('R015568', 1768, 1774, CI, EX, PR, f'{EW}: "c. 1768 to 1774"; {WW} "1754 – 1770 Maajeogbe (Ojo Areserena)", then Gaha regent 1770–1774', f'{EWZ}：“约1768至1774年”；{WWZ}作“1754—1770年 马阿杰奥格贝（奥乔·阿雷塞雷纳）”，其后加哈摄政1770—1774年'),
        ('R015569', 1774, 1789, EX, EX, C, f'{EW}: "1774 to April 1789", defeated Gaha with Oyabi\'s support; {WW} "1774 – 1789"', f'{EWZ}：“1774至1789年4月”，借奥亚比之助败加哈；{WWZ}作“1774—1789年”'),
        ('R015570', 1789, 1796, EX, EX, C, f'{EW}: "1789 to 1796", overthrown by Afonja, suicide; {WW} "1789 – 1796 Awole Arogangan (Asamu)"', f'{EWZ}：“1789至1796年”，为阿丰贾所逐，自尽；{WWZ}作“1789—1796年 阿沃莱·阿罗甘甘（阿萨穆）”'),
        ('R015571', 1796, 1797, EX, EX, PR, f'{EW}: "1796 to 1797", about 130 days; {WW} "1796 – 1797"', f'{EWZ}：“1796至1797年”，约130日；{WWZ}作“1796—1797年”'),
        ('R015572', 1797, 1797, EX, EX, PR, f'{EW}: "1797", two months; {WW} "1797 (2 months) Maaku, d. 1797"', f'{EWZ}：“1797年”，两个月；{WWZ}作“1797年（两个月）马阿库，卒于1797年”'),
        ('R015573', 1802, 1831, EX, EX, PR, f'{EW}: "1802 to 1831", Ilorin seceded and Dahomey became independent in his reign; {WW} "1802 – 1830"', f'{EWZ}：“1802至1831年”，其在位时伊洛林自立、达荷美独立；{WWZ}作“1802—1830年”'),
        ('R015574', 1831, 1833, EX, EX, PR, f'{EW}: "1831 to 1833", Ilorin sacked the palace; {WW} "1830 – 1833"', f'{EWZ}：“1831至1833年”，伊洛林劫王宫；{WWZ}作“1830—1833年”'),
        ('R015575', 1833, 1835, EX, EX, PR, f'{EW}: "1833 to 1835", killed in the Eleduwe war; {WW} "1833 – 1835, d. 1835"; enwiki "Borgu" dates the war to 1837', f'{EWZ}：“1833至1835年”，死于埃莱杜韦战争；{WWZ}作“1833—1835年，卒于1835年”；英文维基《博尔古》定其战于1837年')]:
    chk(OYO, rid, s, e, cert, nen, nzh, 'title.alaafin', sp=sp, ep=ep)
rows(OYO, [
    ('Gaha', '加哈', 1754, 1774, EX, EX, PR, f'{EW}: the Basorun who forced four successive Alaafins to ritual suicide (1754–1774) until Abiodun executed him; {WW} "Gaha - Regent" five times 1754–1774',
     f'{EWZ}：迫令连续四位阿拉芬自尽之巴索伦（1754—1774年），至阿比奥敦处死之；{WWZ}作“加哈摄政”，1754—1774年间五次', 'effective_ruler'),
    ('Asamu', '阿萨穆', 1797, 1802, EX, EX, DI, f'{EW}: "1797 to 1802, vacant; the Bashorun Ashamu served as regent"; {WW} "Ojo Aburumaku - Regent 1797", then "1797 – 1802 Interregnum"',
     f'{EWZ}：“1797至1802年空位；巴索伦阿沙穆摄政”；{WWZ}作“1797年 奥乔·阿布鲁马库摄政”，其后“1797—1802年空位”', 'regent'),
], 'title.basorun')
rows(OYO, [
    ('Atiba Atobatele', '阿提巴·阿托巴特莱', 1837, 1859, EX, EX, C, f'{EW}: "1837 to 1859 (at new capital)", son of Abiodun; {WW} "1837 – Mar 1859, d. 1859"', f'{EWZ}：“1837至1859年（于新都）”，阿比奥敦之子；{WWZ}作“1837—1859年3月，卒于1859年”'),
    ('Adelu', '阿德卢', 1859, 1875, EX, EX, C, f'{EW}: "1859 to 1875", Olujide Adelu Agunloye, eldest son of Atiba; {WW} "1859 – 1875 Adelu \\"Agunloye dii Oyibo\\""', f'{EWZ}：“1859至1875年”，奥卢吉德·阿德卢·阿贡洛耶，阿提巴长子；{WWZ}作“1859—1875年”'),
    ('Ogunsoro', '奥贡索罗', 1875, 1876, EX, EX, PR, f'{WW} "1875 – 1876 Ogunsoro - Regent"; not in {EW}', f'{WWZ}作“1875—1876年 奥贡索罗摄政”；{EWZ}未载', 'regent'),
    ('Adeyemi I Alowolodu', '阿德耶米一世·阿洛沃洛杜', 1876, 1895, EX, EX, C, f'{EW}: "1876 to 12 November 1894", the last independent Alaafin; the attack on Oyo was on 12 November 1895 (contemporary press); reigned under Britain to 1905; {WW} "1876 – 1905"',
     f'{EWZ}：“1876至1894年11月12日”，末代独立阿拉芬；攻奥约在1895年11月12日（当时报刊）；其后在英国治下在位至1905年；{WWZ}作“1876—1905年”'),
], 'title.alaafin')
for x in d.t['rulers']:
    if x['polity_id'] == OYO and x['name_en'] == 'Ogunsoro':
        d.set_ruler(x['ruler_id'], source=SRC[OYO], title_id='title.regent', reason='a regent between reigns')

# --- Porto-Novo: enwiki "List of rulers of Hogbonu (Porto-Novo)" (after Stewart and rulers.org) and WorldStatesmen; 19 rows
PNW = lambda w: f'{WW} "{w}"'
rows(PNO, [
    ('Te-Agbanlin', '特阿格班林', 1688, 1729, CI, EX, DI, f'{EW}: "1688 to 1729"; {PNW("1688 – 1723")}', f'{EWZ}：“1688至1729年”；{WWZ}作“1688—1723年”'),
    ('Hiakpon', '希亚克蓬', 1729, 1739, EX, EX, DI, f'{EW}: "1729 to 1739"; {PNW("1723 – 1739")}', f'{EWZ}：“1729至1739年”；{WWZ}作“1723—1739年”'),
    ('Lokpon', '洛克蓬', 1739, 1746, EX, EX, PR, f'{EW} = {WW}: "1739 – 1746"', f'{EWZ}与{WWZ}同：“1739—1746年”'),
    ('Hude', '胡德', 1746, 1752, EX, EX, PR, f'{EW}: "1746 to 1752, Queen"; {PNW("1746 – 1752 Hude (Houde)")}', f'{EWZ}：“1746至1752年，女王”；{WWZ}作“1746—1752年 胡德”'),
    ('Messe', '梅塞', 1752, 1757, EX, EX, PR, f'{EW}: "1752 to 1757, Messe (Messi)"; {PNW("1752 – 1757 Mesi I")}', f'{EWZ}：“1752至1757年，梅塞（梅西）”；{WWZ}作“1752—1757年 梅西一世”'),
    ('Huyi', '胡伊', 1757, 1761, EX, EX, PR, f'{EW} = {WW}: "1757 – 1761"', f'{EWZ}与{WWZ}同：“1757—1761年”'),
    ('Gbeyon', '格贝永', 1761, 1765, EX, EX, DI, f'{EW}: "1761 to 1765", then an interregnum to 1775; {PNW("1761 – 1775")}', f'{EWZ}：“1761至1765年”，其后空位至1775年；{WWZ}作“1761—1775年”'),
    ('Ayikpe', '阿伊克佩', 1775, 1783, EX, EX, PR, f'{EW} = {WW}: "1775 – 1783"', f'{EWZ}与{WWZ}同：“1775—1783年”'),
    ('Ayaton', '阿亚通', 1783, 1794, EX, EX, PR, f'{EW} = {WW}: "1783 – 1794"', f'{EWZ}与{WWZ}同：“1783—1794年”'),
    ('Huffon', '胡丰', 1794, 1807, EX, EX, PR, f'{EW} = {WW}: "1794 – 1807", d. 1807', f'{EWZ}与{WWZ}同：“1794—1807年”，卒于1807年'),
    ('Ajohan', '阿乔汉', 1807, 1816, EX, EX, PR, f'{EW} = {WW}: "1807 – 1816", d. 1816', f'{EWZ}与{WWZ}同：“1807—1816年”，卒于1816年'),
    ('Toyi Tofa I', '托伊·托法一世', 1816, 1818, EX, EX, PR, f'{EW}: "1816 to 1818, Toyi"; {PNW("1816 – 1818 Toyi Tofa I")}', f'{EWZ}：“1816至1818年，托伊”；{WWZ}作“1816—1818年 托伊·托法一世”'),
    ('Hueze', '韦泽', 1818, 1828, EX, EX, PR, f'{EW} = {WW}: "1818 – 1828", d. 1828', f'{EWZ}与{WWZ}同：“1818—1828年”，卒于1828年'),
    ('Toyon', '托永', 1828, 1836, EX, EX, PR, f'{EW} = {WW}: "1828 – 1836", d. 1836', f'{EWZ}与{WWZ}同：“1828—1836年”，卒于1836年'),
    ('Meyi', '梅伊', 1836, 1848, EX, EX, C, f'{EW} = {WW}: "1836 – 8 September 1848"', f'{EWZ}与{WWZ}同：“1836—1848年9月8日”'),
    ('Sodji', '索吉', 1848, 1864, EX, EX, C, f'{EW} = {WW}: "8 September 1848 – 3 February 1864"; accepted French protection (1863)', f'{EWZ}与{WWZ}同：“1848年9月8日—1864年2月3日”；接受法国保护（1863年）'),
    ('Mikpon', '米克蓬', 1864, 1872, EX, EX, C, f'{EW} = {WW}: "11 February 1864 – 23 May 1872"', f'{EWZ}与{WWZ}同：“1864年2月11日—1872年5月23日”'),
    ('Messi II', '梅西二世', 1872, 1874, EX, EX, C, f'{EW} = {WW}: "4 June 1872 – 26 June 1874"', f'{EWZ}与{WWZ}同：“1872年6月4日—1874年6月26日”'),
    ('Tofa', '托法', 1874, 1882, EX, EX, C, f'{EW} "Toffa I", {WW} "Tofa II": "16 September 1874 – 7 February 1908"; under the French protectorate from 1882 (row ends with the span)', f'{EWZ}作“托法一世”，{WWZ}作“托法二世”：“1874年9月16日—1908年2月7日”；1882年起在法国保护下（本行随跨度止）'),
], 'title.ahosu')

# --- Glidji: WorldStatesmen "Genyigba (Gliji)" (the Fio); enwiki "Gen-Mina people" for Ofori; regencies without names not entered
GW = lambda w: f'{WW} "{w}"'
rows(GLI, [
    ('Ofori', '奥福里', 1683, 1693, CI, CI, PR, f'{EW}: the displaced king of Accra who founded Glidji between 1683 and 1687 (Carter 1687); {GW("c.1680 – c.1693 Ofori")}', f'{EWZ}：1683至1687年间建格利吉之被逐阿克拉王（卡特1687年）；{WWZ}作“约1680—约1693年 奥福里”'),
    ('Folio Bebe I', '福利奥·贝贝一世', 1693, 1722, CI, EX, PR, f'{GW("c.1693 – 1722 Togbe Folio Bebe I")}; regency 1722–1725', f'{WWZ}作“约1693—1722年 托贝·福利奥·贝贝一世”；1722—1725年摄政'),
    ('Assiongbon Dandje', '阿西翁本·丹杰', 1725, 1745, EX, EX, PR, f'{GW("1725 – 1745 Assiongbon Dandje (Folio Bebe II)")}; regency 1745–1748', f'{WWZ}作“1725—1745年 阿西翁本·丹杰（福利奥·贝贝二世）”；1745—1748年摄政'),
    ('Ekwe Adjalo', '埃克韦·阿贾洛', 1748, 1754, EX, EX, PR, f'{GW("1748 – 1754 Ekwe Adjalo (Folio Bebe III)")}; regency 1754–1760', f'{WWZ}作“1748—1754年 埃克韦·阿贾洛（福利奥·贝贝三世）”；1754—1760年摄政'),
    ('Ekwe Azankpo', '埃克韦·阿赞克波', 1760, 1785, EX, EX, PR, GW('1760 – 1785 Ekwe Azankpo (Folio Bebe IV)'), '{0}作“1760—1785年 埃克韦·阿赞克波（福利奥·贝贝四世）”'.format(WWZ)),
    ('Foli Dékpo', '福利·德克波', 1785, 1813, EX, EX, PR, GW('1785 – 1813 Foli Dékpo (Folio Bebe V)'), '{0}作“1785—1813年 福利·德克波（福利奥·贝贝五世）”'.format(WWZ)),
    ('Foli Tosu', '福利·托苏', 1813, 1815, EX, EX, PR, f'{GW("1813 – 1815 Foli Tosu - Regent, d. 1815")}, king in 1815 (Folio Bebe VI)', f'{WWZ}作“1813—1815年 福利·托苏摄政，卒于1815年”，1815年为王（福利奥·贝贝六世）'),
    ('Ekwe Sowu', '埃克韦·索武', 1815, 1846, EX, EX, PR, f'{GW("1815 – 1846 Ekwe Sowu (Folio Bebe VII)")}; regency 1846–1849', f'{WWZ}作“1815—1846年 埃克韦·索武（福利奥·贝贝七世）”；1846—1849年摄政'),
    ('Ekwe Danku Agbanon I', '埃克韦·丹库·阿格巴农一世', 1849, 1852, EX, EX, PR, f'{GW("1849 – Jan 1852 (Folio Bebe VIII)")}; regency 1852–1854', f'{WWZ}作“1849—1852年1月（福利奥·贝贝八世）”；1852—1854年摄政'),
    ('Ekwe Seddo', '埃克韦·塞多', 1854, 1856, EX, EX, PR, GW('1854 – 1856 Ekwe Seddo (= Ganli) (Folio Bebe IX), d. 1856'), '{0}作“1854—1856年 埃克韦·塞多（=甘利）（福利奥·贝贝九世），卒于1856年”'.format(WWZ)),
    ('Foli Kpove Aloffa', '福利·克波韦·阿洛法', 1857, 1866, EX, EX, PR, f'{GW("29 Jun 1857 – 1866 (Folio Bebe X)")}; regency 1866–1868', f'{WWZ}作“1857年6月29日—1866年（福利奥·贝贝十世）”；1866—1868年摄政'),
    ('Foli Awoussi Tonyo', '福利·阿武西·托尼奥', 1868, 1883, EX, EX, PR, GW('10 Oct 1868 – 1883 (Folio Bebe XI), d. 1883'), '{0}作“1868年10月10日—1883年（福利奥·贝贝十一世），卒于1883年”'.format(WWZ)),
    ('Foli Adjeoda Houégbo', '福利·阿杰奥达·韦格博', 1884, 1886, EX, EX, PR, f'{GW("14 Jul 1884 – 14 May 1922 (Folio Bebe XII)")}; under the Germans from 1886 (row ends with the span)', f'{WWZ}作“1884年7月14日—1922年5月14日（福利奥·贝贝十二世）”；1886年起在德国治下（本行随跨度止）'),
], 'title.fio')

# --- Anlo: WorldStatesmen "Anlo" (the Awoamefia); the kings before Atsa undated (span note)
rows(ANL, [
    ('Atsa', '阿察', 1780, 1783, EX, EX, PR, f'{WW} "1780 – 1783 Togbui Atsa", after Axolu Nunya (d. 1780)', f'{WWZ}作“1780—1783年 托布伊·阿察”，继阿霍卢·努尼亚（卒于1780年）'),
    ('Atiasa', '阿蒂亚萨', 1783, 1810, EX, EX, PR, f'{WW} "1783 – 1810 Togbui Atiasa (regent to 1784)"; Anloga razed in the Sagbadre War (1784)', f'{WWZ}作“1783—1810年 托布伊·阿蒂亚萨（至1784年为摄政）”；萨格巴德雷战争中安洛加被焚（1784年）'),
    ('Letsa Gbagba', '莱察·格巴格巴', 1810, 1840, EX, EX, PR, f'{WW} "1810 – 1840 Togbui Letsa Gbagba, d. 1840"', f'{WWZ}作“1810—1840年 托布伊·莱察·格巴格巴，卒于1840年”'),
    ('Awadada Anlo', '阿瓦达达·安洛', 1840, 1849, EX, EX, PR, f'{WW} "1840 – 1849 Awadada Anlo (acting)"; the awadada is the war chief of the central wing', f'{WWZ}作“1840—1849年 阿瓦达达·安洛（代理）”；阿瓦达达为中翼之战酋', 'monarch', T),
    ('Amedo Kpengla', '阿梅多·克彭格拉', 1849, 1874, EX, EX, PR, f'{WW} "1849 – 22 Jan 1906 Togbui Amedo Kpengla"; under the Gold Coast colony from 1874 (row ends with the span)', f'{WWZ}作“1849—1906年1月22日 托布伊·阿梅多·克彭格拉”；1874年起在黄金海岸殖民地治下（本行随跨度止）'),
], 'title.awoamefia')

# --- Ibadan: WorldStatesmen "Ibadan" (the Baales and their titles); enwiki "Ibadan" for the treaty signed by Fijabi (1893)
IW = lambda w: f'{WW} "{w}"'
rows(IBA, [
    ('Maye Okunade', '马耶·奥库纳德', 1829, 1830, CI, CI, DI, f'{IW("c.1820 – c.1830 Maye Okunade, d. c.1830")}; Ibadan founded in 1829 (enwiki)', f'{WWZ}作“约1820—约1830年 马耶·奥库纳德”；伊巴丹建于1829年（英文维基）'),
    ('Oluyedun', '奥卢耶敦', 1830, 1835, CI, CI, PR, IW('c.1830 – c.1835 Oluyedun (Labosinde), titled Aare-Ona-Kakanfo'), '{0}作“约1830—约1835年 奥卢耶敦（拉博辛德），衔阿雷-奥纳-卡坎福”'.format(WWZ)),
    ('Lakanle', '拉坎莱', 1835, 1836, CI, CI, PR, IW('c.1835 – c.1836 Lakanle (Agbeni)'), '{0}作“约1835—约1836年 拉坎莱（阿格贝尼）”'.format(WWZ)),
    ('Oluyole', '奥卢约莱', 1836, 1850, CI, EX, PR, f'{IW("c.1836 – 1850 Oluyole (Oja\'ba), d. 1850, title Basorun")}; Osogbo (1840) in his time', f'{WWZ}作“约1836—1850年 奥卢约莱（奥贾巴），卒于1850年，衔巴索伦”；奥绍博之战（1840年）在其时'),
    ('Oderinlo', '奥德林洛', 1850, 1851, EX, EX, PR, IW('1850 – 1851 Oderinlo (Idi Omo/Kure)'), '{0}作“1850—1851年 奥德林洛”'.format(WWZ)),
    ('Oyeshile Olugbode', '奥耶希莱·奥卢戈博德', 1851, 1864, EX, EX, PR, IW('1851 – 1864 Oyeshile Olugbode (Ita Baale)'), '{0}作“1851—1864年 奥耶希莱·奥卢戈博德”'.format(WWZ)),
    ('Ibikunle', '伊比昆莱', 1864, 1864, EX, EX, PR, IW('1864 Ibikunle'), '{0}作“1864年 伊比昆莱”'.format(WWZ)),
    ('Ogunmola', '奥贡莫拉', 1865, 1867, EX, EX, PR, IW('1865 – 1867 Ogunmola (Mapo)'), '{0}作“1865—1867年 奥贡莫拉（马波）”'.format(WWZ)),
    ('Beyioku Akere I', '贝约库·阿克雷一世', 1867, 1869, EX, EX, PR, IW('1867 – 1869 Beyioku Akere I, d. 1869, title Balogun'), '{0}作“1867—1869年 贝约库·阿克雷一世，卒于1869年，衔巴洛贡”'.format(WWZ)),
    ('Orowusi', '奥罗乌西', 1869, 1871, EX, EX, PR, IW('1869 – 1871 Orowusi (Awarun), d. 1871'), '{0}作“1869—1871年 奥罗乌西（阿瓦伦），卒于1871年”'.format(WWZ)),
    ('Latosa', '拉托萨', 1871, 1885, EX, EX, C, IW('3 Oct 1871 – 11 Aug 1885 Mohammed Iyanda Latoosa, titled Aare-Ona-Kakanfo'), '{0}作“1871年10月3日—1885年8月11日 穆罕默德·伊扬达·拉托萨，衔阿雷-奥纳-卡坎福”'.format(WWZ)),
    ('Ajayi Osungbekun', '阿贾伊·奥松贝昆', 1885, 1893, EX, EX, PR, IW('1885 – 1893 Ajayi Osungbekun, d. 1893, title Balogun'), '{0}作“1885—1893年 阿贾伊·奥松贝昆，卒于1893年，衔巴洛贡”'.format(WWZ)),
    ('Fijabi', '菲贾比', 1893, 1893, EX, EX, C, f'{EW} "Ibadan": the Baale who signed the treaty of 15 August 1893; {IW("1893 – 1895 Fijabi I")} (row ends with the span)', f'{EWZ}《伊巴丹》：签1893年8月15日条约之巴阿莱；{WWZ}作“1893—1895年 菲贾比一世”（本行随跨度止）'),
], 'title.baale')
for x in d.t['rulers']:
    if x['polity_id'] == IBA:
        d.set_ruler(x['ruler_id'], source=SRC[IBA], role='head_of_state', reason='the Baale, civil head of a military republic without a crowned ruler (enwiki "Ibadan Republic")')

# --- Egba: enwiki "Egba Ake" (= WorldStatesmen "Abeokuta"); vacancies not entered
rows(EGB, [
    ('Sodeke', '索德克', 1830, 1845, CI, EX, PR, f'{EW} "Egba Ake": "1829 – 1845 Shodeke"; Abeokuta founded 1830 (enwiki); the commander who led the Egba to Abeokuta', f'{EWZ}《埃格巴阿克》：“1829—1845年 肖德克”；阿贝奥库塔建于1830年（英文维基）；率埃格巴人至阿贝奥库塔之统帅', 'monarch', F),
    ('Shomoye', '肖莫耶', 1845, 1846, EX, EX, PR, f'{EW} = {WW}: "1845 – 1846 Shomoye - Regent (1st time)"', f'{EWZ}与{WWZ}同：“1845—1846年 肖莫耶摄政（第一次）”', 'regent'),
    ('Sagbua Okukenu', '萨格布阿·奥库克努', 1846, 1854, EX, EX, PR, f'{EW} = {WW}: "1846 – 1854 Sagbua Okukenun - Regent"', f'{EWZ}与{WWZ}同：“1846—1854年 萨格布阿·奥库克努摄政”', 'regent'),
], 'title.chieftain')
for x in d.t['rulers']:
    if x['polity_id'] == EGB and x['name_en'] in ('Shomoye', 'Sagbua Okukenu'):
        d.set_ruler(x['ruler_id'], source=SRC[EGB], title_id='title.regent', reason='regents of the Egba before the first Alake')
rows(EGB, [
    ('Okukenu', '奥库克努', 1854, 1862, EX, EX, C, f'{EW} = {WW}: "8 Aug 1854 – 1862", the first Alake (= Sagbua Okukenun)', f'{EWZ}与{WWZ}同：“1854年8月8日—1862年”，首任阿拉克（即萨格布阿·奥库克努）'),
    ('Shomoye', '肖莫耶', 1862, 1868, EX, EX, PR, f'{EW} = {WW}: "1862 – 1868 Shomoye - Regent (2nd time)"', f'{EWZ}与{WWZ}同：“1862—1868年 肖莫耶摄政（第二次）”', 'regent'),
    ('Ademola I', '阿德莫拉一世', 1869, 1877, EX, EX, C, f'{EW} = {WW}: "28 Nov 1869 – 20 Dec 1877"', f'{EWZ}与{WWZ}同：“1869年11月28日—1877年12月20日”'),
    ('Oyekan', '奥耶坎', 1879, 1881, EX, EX, PR, f'{EW}: "Jan 1879 – 15 Sep 1881"; {WW} "1 Jan 1878 – 18 Sep 1881 Oyeekan"', f'{EWZ}：“1879年1月—1881年9月15日”；{WWZ}作“1878年1月1日—1881年9月18日 奥耶坎”'),
    ('Oluwajin', '奥卢瓦金', 1885, 1889, EX, EX, C, f'{EW} = {WW}: "9 Feb 1885 – 27 Jan 1889"', f'{EWZ}与{WWZ}同：“1885年2月9日—1889年1月27日”'),
    ('Oshokalu', '奥肖卡卢', 1891, 1898, EX, EX, C, f'{EW} = {WW}: "18 Sep 1891 – 11 Jun 1898"', f'{EWZ}与{WWZ}同：“1891年9月18日—1898年6月11日”'),
    ('Gbadebo I', '格巴德博一世', 1898, 1914, EX, EX, C, f'{EW} = {WW}: "8 Aug 1898 – 28 May 1920"; the Egba United Government from 1898 (row ends with the span)', f'{EWZ}与{WWZ}同：“1898年8月8日—1920年5月28日”；1898年起埃格巴联合政府（本行随跨度止）'),
], 'title.alake')
for x in d.t['rulers']:
    if x['polity_id'] == EGB and x['name_en'] == 'Shomoye' and x['start'] == '1862':
        d.set_ruler(x['ruler_id'], source=SRC[EGB], title_id='title.regent', reason='regent between Alakes')

# --- Bussa: WorldStatesmen "Bussa" (Kibe, Sarkin Bussa); Kiseru Brodi (".... – 1730") in the span note
BW = lambda w: f'{WW} "{w}"'
rows(BUS, [
    ('Yerima Bussa', '耶里马·布萨', 1730, 1750, CI, EX, PR, BW('1730 – 1750 Yerima Bussa dan Kiseru Brodi'), '{0}作“1730—1750年 耶里马·布萨”'.format(WWZ)),
    ('Kigera I', '基格拉一世', 1750, 1766, EX, EX, PR, BW('1750 – 1766 Kigera I dan Kiseru Brodi'), '{0}作“1750—1766年 基格拉一世”'.format(WWZ)),
    ('Jibrim', '吉布林', 1766, 1791, EX, EX, PR, BW('1766 – 1791 Jibrim dan Yerima Bussa, d. 1791'), '{0}作“1766—1791年 吉布林，卒于1791年”'.format(WWZ)),
    ('Yerima Ibrahim', '耶里马·易卜拉欣', 1791, 1792, EX, EX, PR, BW('1791 – 1792 Yerima Ibrahim dan Jibrim'), '{0}作“1791—1792年 耶里马·易卜拉欣”'.format(WWZ)),
    ('Kitoro Gani Zara', '基托罗·加尼·扎拉', 1793, 1835, EX, EX, PR, BW('1793 – 1835 Kitoro Gani Zara dan Jibrim, d. 1835; styled emir from 180.'), '{0}作“1793—1835年 基托罗·加尼·扎拉，卒于1835年；180.年起称埃米尔”'.format(WWZ)),
    ('Kisaru Kisan Dogo', '基萨鲁·基桑·多戈', 1835, 1843, EX, EX, PR, BW('1835 – 1843 Kisaru Kisan Dogo dan Jibrim'), '{0}作“1835—1843年 基萨鲁·基桑·多戈”'.format(WWZ)),
    ('Beraki', '贝拉基', 1843, 1844, EX, EX, PR, BW('1843 – 1844 Beraki dan Jibrim'), '{0}作“1843—1844年 贝拉基”'.format(WWZ)),
    ('Waruko Gajere', '瓦鲁科·加杰雷', 1844, 1862, EX, EX, PR, BW('1844 – 1862 Waruko Gajere dan Maikuka, d. 1862'), '{0}作“1844—1862年 瓦鲁科·加杰雷，卒于1862年”'.format(WWZ)),
    ('Kigera II', '基格拉二世', 1862, 1895, EX, EX, PR, BW('1862 – 1895 Kigera II Jibrim Dan Toro, d. 1895'), '{0}作“1862—1895年 基格拉二世，卒于1895年”'.format(WWZ)),
    ('Wuru Yaro', '乌鲁·亚罗', 1895, 1897, EX, EX, PR, f'{BW("1895 – Nov 1903 Wuru Yaro Kisaru Kisan Dogo, d. 1903")}; under the British protectorate from 1897 (row ends with the span)', f'{WWZ}作“1895—1903年11月 乌鲁·亚罗，卒于1903年”；1897年起在英国保护下（本行随跨度止）'),
], 'title.kibe')

# --- Kaiama: WorldStatesmen "Kaiama" (Sarkin Kaiama)
rows(KAI, [
    ('Sabi Agba', '萨比·阿格巴', 1770, 1775, CI, EX, PR, BW('c.1770 – 1775 Sabi Agba, d. 1775'), '{0}作“约1770—1775年 萨比·阿格巴，卒于1775年”'.format(WWZ)),
    ('Mora Kato', '莫拉·卡托', 1776, 1810, EX, EX, PR, BW('1776 – 1810 Mora Kato'), '{0}作“1776—1810年 莫拉·卡托”'.format(WWZ)),
    ('Mora Amali', '莫拉·阿马利', 1810, 1827, EX, EX, PR, BW('1810 – 1827 Mora Amali'), '{0}作“1810—1827年 莫拉·阿马利”'.format(WWZ)),
    ('Yaru Iloride', '亚鲁·伊洛里德', 1827, 1830, EX, EX, PR, BW('1827 – 1830 Yaru Iloride'), '{0}作“1827—1830年 亚鲁·伊洛里德”'.format(WWZ)),
    ('Sendo', '森多', 1830, 1830, EX, EX, PR, BW('1830 Sendo'), '{0}作“1830年 森多”'.format(WWZ)),
    ('Kitaru I', '基塔鲁一世', 1830, 1851, EX, EX, PR, BW('1830 – 1851 Kitaru I'), '{0}作“1830—1851年 基塔鲁一世”'.format(WWZ)),
    ('Kimora I', '基莫拉一世', 1851, 1884, EX, EX, PR, BW('1851 – 1884 Kimora I'), '{0}作“1851—1884年 基莫拉一世”'.format(WWZ)),
    ('Kimora II', '基莫拉二世', 1884, 1885, EX, EX, PR, BW('1884 – 1885 Kimora II (Mora Amali Dogo Yerima Bakaru)'), '{0}作“1884—1885年 基莫拉二世”'.format(WWZ)),
    ('Mora Bannade', '莫拉·班纳德', 1885, 1885, EX, EX, PR, BW('1885 Mora Bannade'), '{0}作“1885年 莫拉·班纳德”'.format(WWZ)),
    ('Mora Tasude', '莫拉·塔苏德', 1885, 1897, EX, EX, PR, f'{BW("1885 – 1901 Mora Tasude (Abubakar Mora Bagarbabe-Kilishi Yerima)")}; under the British from 1897 (row ends with the span)', f'{WWZ}作“1885—1901年 莫拉·塔苏德”；1897年起在英国治下（本行随跨度止）'),
], 'title.sarkin')

# --- Kouandé: enwiki "List of rulers of the Bariba state of Kwande" (= WorldStatesmen "Kwande")
KWN = lambda w: f'{EW} = {WW}: "{w}"'
KWZ = lambda w: f'{EWZ}与{WWZ}同：“{w}”'
rows(KWA, [
    ('Woru Wari I', '沃鲁·瓦里一世', 1790, 1804, EX, EX, PR, KWN('1790 – 1804 Woru Wari I Taburufa'), KWZ('1790—1804年 沃鲁·瓦里一世')),
    ('Woru Suru I', '沃鲁·苏鲁一世', 1804, 1816, EX, EX, PR, KWN('1804 – 1816 Woru Suru I Baba Tantame'), KWZ('1804—1816年 沃鲁·苏鲁一世')),
    ('Soru I', '索鲁一世', 1816, 1833, EX, EX, PR, KWN('1816 – 1833 Soru I'), KWZ('1816—1833年 索鲁一世')),
    ('Bio Doko', '比奥·多科', 1833, 1833, EX, EX, PR, KWN('1833 Bio Doko'), KWZ('1833年 比奥·多科')),
    ('Buku Ya Dari', '布库·亚·达里', 1833, 1852, EX, EX, PR, KWN('1833 – 1852 Buku Ya Dari Ginimu Siku'), KWZ('1833—1852年 布库·亚·达里')),
    ('Wonkuru', '翁库鲁', 1852, 1883, EX, EX, PR, KWN('1852 – 1883 Wonkuru Tabuko'), KWZ('1852—1883年 翁库鲁')),
    ('Woru Wari II', '沃鲁·瓦里二世', 1883, 1897, EX, EX, PR, KWN('1883 – 1897 Woru Wari II'), KWZ('1883—1897年 沃鲁·瓦里二世')),
], 'title.bangana')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
VOD = ('Vodun (enwiki infobox)', '伏都教（英文维基信息框）')
YOR = ('Yoruba religion (the orisa cults)', '约鲁巴宗教（奥里沙崇拜）')
# Ardra
A(ARD, 'government_type', 'gov.mon', '', 1550, 1724, 'A king who "ruled with the consent of the elders of the people" (enwiki)', '“经人民长老同意而治”之王（英文维基）')
A(ARD, 'language', 'lang.aja', 'official', 1550, 1724, 'Aja (Gbe)', '阿扎语（格贝语）', cert=C)
A(ARD, 'ethnic_group', 'eth.aja', 'ruling', 1550, 1724, 'The Aja (enwiki infobox)', '阿贾人（英文维基信息框）', cert=C)
A(ARD, 'religion', 'rel.vodun', 'official', 1550, 1724, 'Vodun of the Aja', '阿贾人之伏都教', cert=PR)
A(ARD, 'capital', 'place.allada', 'seat', 1550, 1724, 'Allada (Great Ardra)', '阿拉达（大阿尔德拉）', cert=C)
# Whydah
A(WHY, 'government_type', 'gov.mon', '', 1670, 1727, 'A king (ahosu) with judicial authority, governors over 26 districts (enwiki)', '握有司法权之王（阿霍苏），26区各设总督（英文维基）')
A(WHY, 'language', 'lang.aja', 'official', 1670, 1727, 'Xwela-Xweda (Gbe); the enwiki infobox "Yoruba" is not followed', '胡埃拉-胡埃达语（格贝语）；不从英文维基信息框之“约鲁巴语”', cert=PR)
A(WHY, 'ethnic_group', 'eth.aja', 'ruling', 1670, 1727, 'The Xwela-Xweda (Hueda), a Gbe people', '胡埃拉-胡埃达人，格贝诸民族之一', cert=PR)
A(WHY, 'religion', 'rel.vodun', 'official', 1670, 1727, 'Vodun; the python cult, trees and the sea (enwiki)', '伏都教；蟒蛇、树木与海之崇拜（英文维基）', cert=C)
A(WHY, 'capital', 'place.savi', 'seat', 1670, 1727, 'Savi (enwiki infobox)', '萨维（英文维基信息框）', cert=C)
# Dahomey
A(DAH, 'government_type', 'gov.mon', '', 1600, 1894, 'An ahosu of the Alladaxonou dynasty chosen in the Great Council, with the migan, mehu and kpojito (enwiki)', '阿拉达霍努王朝之阿霍苏，经大议会选定，有米甘、梅胡与王母（英文维基）')
A(DAH, 'language', 'lang.fon', 'official', 1600, 1894, 'Fon (enwiki infobox)', '丰语（英文维基信息框）', cert=C)
A(DAH, 'ethnic_group', 'eth.fon', 'ruling', 1600, 1894, 'The Fon', '丰人', cert=C)
A(DAH, 'religion', 'rel.vodun', 'official', 1600, 1894, *VOD, cert=C)
A(DAH, 'capital', 'place.abomey', 'seat', 1600, 1894, 'Abomey (enwiki infobox)', '阿波美（英文维基信息框）', cert=C)
# Oyo (two spans)
for s_, e_ in ((1570, 1836), (1837, 1895)):
    A(OYO, 'government_type', 'gov.mon.elective', '', s_, e_, 'An Alaafin chosen by the Oyo Mesi, which could compel him to suicide; the Ogboni beside it (enwiki infobox: hereditary monarchy with elective features)',
      '由奥约梅西选立之阿拉芬，议会可迫其自尽；另有奥格博尼（英文维基信息框：具选举特征之世袭君主制）')
    A(OYO, 'language', 'lang.yoruba', 'official', s_, e_, 'Yoruba', '约鲁巴语', cert=C)
    A(OYO, 'ethnic_group', 'eth.yoruba', 'ruling', s_, e_, 'The Oyo Yoruba', '奥约约鲁巴人', cert=C)
    A(OYO, 'religion', 'rel.yoruba_religion', 'official', s_, e_, *YOR, cert=C)
A(OYO, 'religion', 'rel.islam', 'minor', 1787, 1836, 'Muslim officials and communities, Arabic writers reported in 1787 (enwiki)', '穆斯林官员与社群，1787年有通阿拉伯文者之报告（英文维基）', cert=PR, primary=F)
A(OYO, 'religion', 'rel.islam', 'minor', 1837, 1895, 'Atiba and the Ago people had taken Muslim names under Ilorin (enwiki "Atiba Atobatele")', '阿提巴与阿戈人曾在伊洛林治下取穆斯林名（英文维基《阿提巴·阿托巴特莱》）', cert=PR, primary=F)
A(OYO, 'capital', 'place.igboho', 'seat', 1570, 1610, 'Oyo-Igboho, the capital in exile (enwiki infobox c. 1550–1615)', '流亡之都奥约-伊格博霍（英文维基信息框约1550—1615年）', cert=PR)
A(OYO, 'capital', 'place.old_oyo', 'seat', 1610, 1836, 'Oyo-Ile (Old Oyo), reoccupied under Abipa (c. 1610), destroyed 1835', '奥约伊莱（旧奥约），阿比帕时重据（约1610年），1835年被毁', cert=PR)
A(OYO, 'capital', 'place.oyo_ago', 'seat', 1837, 1895, 'Ago d\'Oyo (Ago-Oja), New Oyo', '阿戈德奥约（阿戈-奥贾），新奥约', cert=C)
# Porto-Novo
A(PNO, 'government_type', 'gov.mon', '', 1688, 1882, 'An ahosu of the Allada royal line (Agasuvi dynasty)', '阿拉达王系（阿加苏维王朝）之阿霍苏')
A(PNO, 'language', 'lang.gun', 'official', 1688, 1882, 'Gun (Gbe)', '贡语（格贝语）', cert=PR)
A(PNO, 'language', 'lang.yoruba', 'major', 1688, 1882, 'Yoruba of the original inhabitants (enwiki)', '原住民之约鲁巴语（英文维基）', cert=PR, primary=F)
A(PNO, 'ethnic_group', 'eth.gun', 'ruling', 1688, 1882, 'The Gun, with the Yoruba the two original groups of the city (enwiki)', '贡人，与约鲁巴人为城中两大原住民群体（英文维基）', cert=PR)
A(PNO, 'religion', 'rel.vodun', 'official', 1688, 1882, 'Vodun', '伏都教', cert=PR)
A(PNO, 'capital', 'place.porto_novo', 'seat', 1688, 1882, 'Hogbonu (Porto-Novo)', '霍格博努（波多诺伏）', cert=C)
# Glidji
A(GLI, 'government_type', 'gov.mon', '', 1683, 1886, 'A Fio of the Gen with regencies between reigns, over the Ané town of Aného', '格恩人之菲奥，两王之间有摄政，统辖阿内人之阿内霍')
A(GLI, 'language', 'lang.gen', 'official', 1683, 1886, 'Gen (Mina), a Gbe language adopted by the Ga settlers; Ga spoken at Glidji to the late 19th century (enwiki)', '格恩语（米纳语），加人移民所采之格贝语；格利吉至19世纪后期仍说加语（英文维基）', cert=PR)
A(GLI, 'ethnic_group', 'eth.gen_mina', 'ruling', 1683, 1886, 'The Gen (Ga of Accra origin) over the Ané (Mina)', '格恩人（源出阿克拉之加人）统辖阿内人（米纳人）', cert=C)
A(GLI, 'religion', 'rel.vodun', 'official', 1683, 1886, 'Vodun and the Gen cults', '伏都教与格恩人崇拜', cert=DI)
A(GLI, 'capital', 'place.glidji', 'seat', 1683, 1886, 'Glidji', '格利吉', cert=C)
# Anlo
A(ANL, 'government_type', 'gov.mon.elective', '', 1780, 1874, 'An Awoamefia elected in turn from the Adzovia and Bate clans by their elders, ruling through three wing chiefs and two councils (enwiki)', '由阿佐维亚与巴特两氏长老轮流选立之阿沃阿梅菲亚，经三翼酋长与两会议施治（英文维基）')
A(ANL, 'language', 'lang.ewe', 'official', 1780, 1874, 'Ewe (Anlo dialect)', '埃维语（安洛方言）', cert=C)
A(ANL, 'ethnic_group', 'eth.ewe', 'ruling', 1780, 1874, 'The Anlo Ewe', '安洛埃维人', cert=C)
A(ANL, 'religion', 'rel.african_traditional', 'official', 1780, 1874, 'Ewe religion: Mawu with the Yewe and Afa cults (enwiki)', '埃维宗教：马武与耶韦、阿法崇拜（英文维基）', cert=C)
A(ANL, 'capital', 'place.anloga', 'seat', 1780, 1874, 'Anloga, the traditional and ritual capital', '安洛加，传统与礼仪之都', cert=C)
# Ibadan
A(IBA, 'government_type', 'gov.rep.oligarchic', '', 1829, 1893, 'A military republic (enwiki infobox): four lines of chiefs holding office by merit, the Baale as civil head, the Alaafin nominal king', '军事共和国（英文维基信息框）：四系酋长以功任职，巴阿莱为民政之首，阿拉芬为名义之王')
A(IBA, 'language', 'lang.yoruba', 'official', 1829, 1893, 'Yoruba', '约鲁巴语', cert=C)
A(IBA, 'ethnic_group', 'eth.yoruba', 'ruling', 1829, 1893, 'Yoruba of Oyo, Ife and Ijebu origin', '源出奥约、伊费与伊杰布之约鲁巴人', cert=C)
A(IBA, 'religion', 'rel.yoruba_religion', 'official', 1829, 1893, *YOR, cert=PR)
A(IBA, 'religion', 'rel.islam', 'major', 1829, 1893, 'Islam of the Oyo refugees and traders', '奥约难民与商人之伊斯兰', cert=DI, primary=F)
A(IBA, 'capital', 'place.ibadan', 'seat', 1829, 1893, 'Ibadan', '伊巴丹', cert=C)
# Egba
A(EGB, 'government_type', 'gov.rep.oligarchic', '', 1830, 1854, 'A confederacy of the Egba townships under a council of chiefs led by Sodeke (enwiki)', '索德克所领酋长会议下之埃格巴诸镇联合（英文维基）')
A(EGB, 'government_type', 'gov.mon', '', 1854, 1898, 'An Alake with the Ogboni and the township chiefs; the Board of Management from 1865', '阿拉克与奥格博尼及诸镇酋长共治；1865年起有管理委员会')
A(EGB, 'government_type', 'gov.mon.constitutional', '', 1898, 1914, 'The Egba United Government: the Alake, a council and a secretary (enwiki infobox: constitutional monarchy with a representative assembly)', '埃格巴联合政府：阿拉克、议会与秘书（英文维基信息框：具代议机构之立宪君主制）')
A(EGB, 'language', 'lang.yoruba', 'official', 1830, 1914, 'Yoruba (Egba)', '约鲁巴语（埃格巴方言）', cert=C)
A(EGB, 'ethnic_group', 'eth.yoruba', 'ruling', 1830, 1914, 'The Egba Yoruba', '埃格巴约鲁巴人', cert=C)
A(EGB, 'religion', 'rel.yoruba_religion', 'official', 1830, 1914, *YOR, cert=PR)
A(EGB, 'religion', 'rel.christianity', 'minor', 1846, 1914, 'The CMS mission at Abeokuta from 1846 (enwiki infobox: Christianity)', '1846年起阿贝奥库塔之圣公会传教团（英文维基信息框：基督教）', cert=PR, primary=F)
A(EGB, 'religion', 'rel.islam', 'minor', 1830, 1914, 'Islam (enwiki infobox)', '伊斯兰（英文维基信息框）', cert=PR, primary=F)
A(EGB, 'capital', 'place.abeokuta', 'seat', 1830, 1914, 'Abeokuta', '阿贝奥库塔', cert=C)
# Borgu
for pid_, s_, e_, cap, cen, czh in [(BUS, 1730, 1897, 'place.bussa', 'Bussa on the Niger (the old town, flooded in 1968)', '尼日尔河畔布萨（旧城，1968年被淹）'),
                                    (KAI, 1770, 1897, 'place.kaiama', 'Kaiama', '凯亚马'), (KWA, 1790, 1898, 'place.kouande', 'Kouandé', '宽代')]:
    A(pid_, 'government_type', 'gov.mon', '', s_, e_, 'A king of the Wasangari ruling class chosen among the royal princes', '自王子中选立之瓦桑加里统治阶层之王')
    A(pid_, 'language', 'lang.bariba', 'official', s_, e_, 'Bariba (Baatonum) of the Wasangari' + ('; Busa (Bokobaru) spoken in the towns' if pid_ in (BUS, KAI) else ''),
      '瓦桑加里人之巴里巴语' + ('；城镇中通行布萨语（博科巴鲁语）' if pid_ in (BUS, KAI) else ''), cert=DI if pid_ in (BUS, KAI) else PR)
    A(pid_, 'ethnic_group', 'eth.bariba', 'ruling', s_, e_, 'The Wasangari (Bariba) ruling class', '瓦桑加里（巴里巴）统治阶层', cert=PR)
    A(pid_, 'religion', 'rel.african_traditional', 'official', s_, e_, 'The Wasangari were "committed pagans"; the Gaani festival (enwiki "Borgu")', '瓦桑加里为“坚定之异教徒”；加尼节（英文维基《博尔古》）', cert=C)
    A(pid_, 'religion', 'rel.islam', 'minor', s_, e_, 'Muslim Wangara traders without political power (enwiki "Borgu")', '无政治权力之穆斯林万加拉商人（英文维基《博尔古》）', cert=PR, primary=F)
    A(pid_, 'capital', cap, 'seat', s_, e_, cen, czh, cert=C)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (WHY, 'alternative', 'Hueda', '胡埃达', 1670, 1727, 'Also Xweda, Glexwe; Juda, Ajuda in old records (enwiki; WorldStatesmen)', '亦作胡埃达、格莱胡埃；旧载作朱达、阿茹达（英文维基；WorldStatesmen）'),
        (DAH, 'alternative', 'Danhome', '丹霍美', 1600, 1894, 'The Fon name, "in the belly of Dan" (enwiki); the kingdom of Abomey before c. 1700 (WorldStatesmen)', '丰语名，“在丹之腹中”（英文维基）；约1700年前称阿波美王国（WorldStatesmen）'),
        (OYO, 'alternative', 'New Oyo', '新奥约', 1837, 1895, 'Oyo-Atiba, Ago d\'Oyo (enwiki)', '奥约-阿提巴，阿戈德奥约（英文维基）'),
        (PNO, 'alternative', 'Hogbonu', '霍格博努', 1688, 1882, 'The Gun name; Ajashe (Yoruba), Ajache Ipo, Little Ardra (WorldStatesmen; enwiki)', '贡语名；约鲁巴语作阿贾谢，阿贾切伊波，小阿尔德拉（WorldStatesmen；英文维基）'),
        (GLI, 'alternative', 'Genyi', '格尼', 1683, 1886, 'The Gen kingdom; Little Popo for Glidji and Aného together (Carter 1687; WorldStatesmen "Genyigba")', '格恩王国；格利吉与阿内霍合称小波波（卡特1687年；WorldStatesmen作“Genyigba”）'),
        (ANL, 'alternative', 'Anlo State', '安洛国', 1780, 1874, 'The state of the Anlo Ewe (WorldStatesmen "Anlo")', '安洛埃维人之国（WorldStatesmen作“Anlo”）'),
        (EGB, 'alternative', 'Egba United Government', '埃格巴联合政府', 1898, 1914, 'The official name of 1898–1914 (enwiki)', '1898—1914年之正式名称（英文维基）'),
        (EGB, 'alternative', 'Egbaland', '埃格巴兰', 1830, 1914, 'The Egba country of Abeokuta', '阿贝奥库塔之埃格巴地区'),
        (BUS, 'alternative', 'Busa', '布萨', 1730, 1897, 'Also Boussa; the Borgu kingdom of the Kibe', '亦作Boussa；基贝之博尔古王国'),
        (KAI, 'alternative', 'Kiama', '基亚马', 1770, 1897, 'The spelling of the 19th-century travellers', '19世纪旅行者之拼法'),
        (KWA, 'alternative', 'Kwande', '宽德', 1790, 1898, 'Also Kuande (WorldStatesmen; enwiki list)', '亦作Kuande（WorldStatesmen；英文维基王表）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh):
    return (a, ay, 'estimate', W, DI, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', W, DI, pen, pzh)
def GO(yrs_, xen='', xzh=''):
    return (f'Cliopatria "Oyo Empire" {yrs_}' + (f'; {xen}' if xen else ''), f'Cliopatria“奥约帝国”{yrs_}年' + (f'；{xzh}' if xzh else ''))
CST = ('the coast and lagoons of the Slave Coast, about 15–25 per km²; no published figure', '奴隶海岸之海岸与潟湖地区，每平方公里约15—25人；无公开数字')
DHP = ('the Abomey plateau and the coast, about 15 per km²; enwiki infobox 350,000 for 1700', '阿波美高原与海岸，每平方公里约15人；英文维基信息框1700年作35万')
YRB = ('the Yoruba savanna and forest edge, about 10–15 per km²; no published figure', '约鲁巴草原与林缘，每平方公里约10—15人；无公开数字')
YTW = ('a Yoruba city-state with its farm villages; no published figure for the state', '含农村之约鲁巴城邦；国家无公开数字')
BRG = ('the Borgu savanna, about 5–8 per km²; no published figure', '博尔古草原，每平方公里约5—8人；无公开数字')
MEAS = {
    ARD: [E(5, 1580, 'the Allada plateau and its ports', '阿拉达高原及其港口', 0.1, 1580, *CST),
          E(8, 1660, 'Allada with Offra, Jaquin and Whydah', '含奥弗拉、贾昆与维达之阿拉达', 0.2, 1660,
            'enwiki infobox "~200,000" for the 16th century', '英文维基信息框16世纪作“约20万”'),
          E(6, 1710, 'Allada after Whydah\'s independence', '维达独立后之阿拉达', 0.15, 1710, *CST)],
    WHY: [E(1.5, 1690, 'Savi and a coast of about 16 km', '萨维及约16公里之海岸', 0.05, 1690, *CST),
          E(2.5, 1720, 'a coast of 64 km and 40 km inland (enwiki)', '64公里海岸、纵深40公里（英文维基）', 0.08, 1720, *CST)],
    DAH: [E(2, 1620, 'the Abomey plateau', '阿波美高原', 0.03, 1620, *DHP),
          E(5, 1690, 'Abomey with the towns raided beyond the plateau', '含高原外所掠诸城之阿波美', 0.1, 1690, *DHP),
          (10, 1730, 'published', W, DI, 'enwiki infobox 10,000 km² for 1700, taken after the conquests', '英文维基信息框1700年作1万平方公里，取于征服之后', 0.3, 1730, 'estimate', W, DI, *DHP),
          E(15, 1780, 'Dahomey with Allada, Whydah and the Mahi frontier', '含阿拉达、维达与马希边地之达荷美', 0.35, 1780, *DHP),
          E(20, 1840, 'Dahomey after independence from Oyo', '脱离奥约独立后之达荷美', 0.4, 1840, *DHP),
          E(25, 1880, 'Dahomey at its widest before the French wars', '法国战争前最广时之达荷美', 0.45, 1880, *DHP)],
    OYO: [(6.0, 1630, 'gis', CLIO, PR, *GO('1609–1669'), 0.1, 1630, 'estimate', W, DI, *YRB),
          (43.7, 1700, 'gis', CLIO, PR, *GO('1683–1733', '29.9 for 1670–1682; enwiki infobox 150,000 for 1680', '1670—1682年为2.99万；英文维基信息框1680年作15万'), 0.5, 1700, 'estimate', W, DI, *YRB),
          (70.0, 1765, 'gis', CLIO, PR, *GO('1762–1768', '49.1 for 1734–1751, 69.9 for 1752–1761', '1734—1751年为4.91万，1752—1761年为6.99万'), 0.9, 1765, 'estimate', W, DI, *YRB),
          (88.2, 1785, 'gis', CLIO, PR, *GO('1769–1804'), 1.1, 1785, 'estimate', W, DI, *YRB),
          (66.3, 1825, 'gis', CLIO, PR, *GO('1820–1833', '88.0 for 1805–1819', '1805—1819年为8.80万'), 0.8, 1825, 'estimate', W, DI, *YRB),
          E(15, 1845, 'New Oyo and the towns that acknowledged Atiba directly', '新奥约及直接奉阿提巴之诸城', 0.3, 1845, *YRB),
          E(12, 1880, 'New Oyo during the Yoruba wars', '约鲁巴诸战中之新奥约', 0.25, 1880, *YRB)],
    PNO: [E(1.5, 1730, 'Hogbonu and the lagoon towns', '霍格博努及潟湖诸镇', 0.05, 1730, *CST),
          E(2, 1820, 'Porto-Novo and its lagoon', '波多诺伏及其潟湖', 0.07, 1820, *CST),
          E(2, 1870, 'Porto-Novo before the protectorate', '保护前之波多诺伏', 0.08, 1870, *CST)],
    GLI: [E(0.8, 1700, 'Glidji and Aného (Little Popo)', '格利吉与阿内霍（小波波）', 0.02, 1700, *CST),
          E(1.2, 1780, 'Little Popo between the lagoon and the sea', '潟湖与海之间之小波波', 0.03, 1780, *CST),
          E(1.5, 1860, 'Glidji, Aného and Agbodrafo', '格利吉、阿内霍与阿格博德拉福', 0.04, 1860, *CST)],
    ANL: [E(2.5, 1800, 'Anloga and the towns of the Keta lagoon', '安洛加及凯塔潟湖诸镇', 0.06, 1800, *CST),
          E(2.5, 1860, 'Anlo between the Volta and Keta', '沃尔特河与凯塔之间之安洛', 0.07, 1860, *CST)],
    IBA: [E(5, 1840, 'Ibadan and its farm villages', '伊巴丹及其农村', 0.1, 1840, '60,000–100,000 in the capital by 1851 (enwiki), taken low', '1851年都城6万至10万（英文维基），取低值'),
          E(15, 1860, 'Ibadan with the northern towns under its war chiefs', '含其战酋所辖北方诸城之伊巴丹', 0.3, 1860, *YTW),
          E(30, 1880, 'Ibadan\'s empire over northern and eastern Yorubaland', '统辖约鲁巴北部与东部之伊巴丹帝国', 0.5, 1880, *YTW)],
    EGB: [(6, 1840, 'published', W, DI, 'enwiki infobox 6,000 km² for 1830 (Fenske)', '英文维基信息框1830年作6000平方公里（芬斯克）', 0.1, 1840, 'estimate', W, DI, *YTW),
          E(7, 1870, 'Egba and Egbado land of Abeokuta', '阿贝奥库塔之埃格巴与埃格巴多地区', 0.15, 1870, *YTW),
          E(7.5, 1905, 'Egbaland under the Egba United Government', '埃格巴联合政府下之埃格巴兰', 0.2, 1905, *YTW)],
    BUS: [E(8, 1750, 'Bussa and the towns of the Niger bank', '布萨及尼日尔河岸诸镇', 0.04, 1750, *BRG),
          E(8, 1810, 'Bussa at Park\'s death', '帕克殁时之布萨', 0.05, 1810, *BRG),
          E(7, 1870, 'Bussa under Kigera II', '基格拉二世时之布萨', 0.04, 1870, *BRG)],
    KAI: [E(5, 1800, 'Kaiama and its villages', '凯亚马及其村落', 0.03, 1800, *BRG),
          E(5, 1860, 'Kaiama under Kimora I', '基莫拉一世时之凯亚马', 0.035, 1860, *BRG)],
    KWA: [E(4, 1810, 'Kouandé in western Borgu', '博尔古西部之宽代', 0.02, 1810, *BRG),
          E(4, 1870, 'Kouandé under Wonkuru', '翁库鲁时之宽代', 0.025, 1870, *BRG)]}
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
d.set_crosswalk(OYO, 'Oyo Empire', relation='same', wikidata='Q849623', source=CLIO,
                note_en='Snapshots 1609–1835 (6.0, 29.9, 43.7, 49.1, 69.9, 70.0, 88.2, 88.0, 66.3, 66.3 thousand km²); the data has c. 1570–1836 and New Oyo 1837–1895, '
                'not drawn (date_check: start +39, end −1)', note_zh='快照1609—1835年（0.60万、2.99万、4.37万、4.91万、6.99万、7.00万、8.82万、8.80万、6.63万、6.63万平方公里）；本数据为约1570—1836年'
                '及1837—1895年之新奥约，后者未绘（date_check：起始+39，终止−1）')

# ------------------------------------------------------------------ 7c. flags (strict): Dahomey's royal flags (enwiki infobox; FOTW "Kingdom of Dahomey")
d.add_flag(DAH, start='1818', end='1858', commons_file='Dahomey flag 1889.svg', evidence='depicted', source=SRC[DAH], start_precision=EX, end_precision=EX,
           name_en='Flag of King Ghezo', name_zh='盖佐王旗', certainty=DI,
           note_en='The royal flag of Ghezo: a white field with a red border and an elephant (enwiki "Flag of Benin"; FOTW "Kingdom of Dahomey", after a flag in a museum; '
           'the same museum\'s engraving of Ghezo receiving a French mission shows another flag, so each king may have had his own). The Commons file\'s "1889" is its '
           'drawing\'s caption, not the years of use. Glele (1858–1889) is not known to have used a flag.',
           note_zh='盖佐之王旗：白底红边，中有象（英文维基《贝宁国旗》；FOTW“达荷美王国”，据博物馆藏旗；同馆所藏盖佐接见法国使团之版画另绘一旗，或每王各有其旗）。共享资源文件所标'
           '“1889”乃图题，非使用年代。格莱莱（1858—1889年）未知用旗。')
d.add_flag(DAH, start='1889', end='1894', commons_file='Royal banner of Béhanzin of Dahomey.svg', evidence='attested', source=SRC[DAH], start_precision=CI, end_precision=EX,
           name_en='Royal banner of Béhanzin', name_zh='贝汉津王旗', certainty=PR,
           note_en='Béhanzin\'s banner: a light-blue field with his arms (the shark, the egg, a captive on a flagpole), ratio 43:59 (FOTW); Dodds captured a flag in the '
           'palace at Abomey (18 November 1892, FOTW); enwiki infobox "Flag of Béhanzin (c. 1890 – c. 1894)".',
           note_zh='贝汉津之王旗：浅蓝底，饰其纹章（鲨、蛋、旗杆上之俘虏），比例43:59（FOTW）；多兹于阿波美王宫缴获一旗（1892年11月18日，FOTW）；英文维基信息框作“贝汉津之旗'
           '（约1890—约1894年）”。')

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=EX, end_precision=EX)
# the coast
ev('Oyo conquest of Allada', '奥约征服阿拉达', 'evt.invasion', 1698, 1698, [(OYO, 'party', ''), (ARD, 'affected', PH_)],
   'At the appeal of Allada\'s people against their king, Oyo\'s cavalry attacked Allada twice and brought it under Oyo (1698; enwiki list of Alaafins, reign of Ayibi\'s successors).',
   '应阿拉达人民对其王之申诉，奥约骑兵两度攻阿拉达，使之服属奥约（1698年；英文维基阿拉芬列表）。', X2(SRC[OYO], SRC[ARD]))
ev('Dahomean conquest of Allada', '达荷美征服阿拉达', 'evt.annexation', 1724, 1724, [(DAH, 'party', ''), (ARD, 'affected', EN_)],
   'Agaja\'s army took Allada in three days (March 1724), killing thousands and selling more than 8,000 captives; King De Adjara died and Dahomey later allowed a subordinate royalty (from 1734).',
   '阿加贾之军三日取阿拉达（1724年3月），杀数千人，售俘八千余；德阿贾拉王死，达荷美其后准立附属王室（1734年起）。', X2(SRC[DAH], SRC[ARD]), **XEX)
ev('Dahomean conquest of Whydah', '达荷美征服维达', 'evt.annexation', 1727, 1727, [(DAH, 'party', ''), (WHY, 'affected', EN_)],
   'Agaja conquered Whydah (9 March 1727, WorldStatesmen); King Haffon fled and the Hueda fortified islands off the coast, raiding Dahomey until a causeway took their refuge (1774).',
   '阿加贾征服维达（1727年3月9日，WorldStatesmen）；哈丰王出逃，胡埃达人据近海岛屿设防，袭扰达荷美，至筑堤道取其据点（1774年）。', X2(SRC[DAH], SRC[WHY]), start_month='3', start_day='9', **XEX)
ev('Oyo invasions of Dahomey', '奥约入侵达荷美', 'evt.war', 1726, 1730, [(OYO, 'party', ''), (DAH, 'affected', '')],
   'Oyo\'s cavalry invaded Dahomey repeatedly from 1726; after the campaign of 1728 Dahomey paid tribute (1730), and after eleven invasions Oyo subjugated it (1748).',
   '奥约骑兵自1726年屡次入侵达荷美；1728年之役后达荷美纳贡（1730年），历十一次入侵，奥约于1748年使之降服。', X2(SRC[OYO], SRC[DAH]))
ev('Dahomey\'s revolt against Oyo', '达荷美反抗奥约', 'evt.independence', 1823, 1823, [(DAH, 'party', ''), (OYO, 'affected', '')],
   'After Oyo demanded a huge tribute for Dahomey\'s raids on its protected villages, peace talks through the Chacha failed; the Oyo army was decisively defeated, ending Oyo\'s hegemony over Dahomey (1823; Paonignan 1827).',
   '奥约因达荷美劫其所护村落而索巨贡，经“查查”之和谈破裂；奥约军大败，奥约对达荷美之霸权遂终（1823年；帕奥尼昂1827年）。', X2(SRC[DAH], SRC[OYO]), **XEX)
ev('Dahomean attack on Abeokuta (1851)', '达荷美攻阿贝奥库塔（1851年）', 'evt.battle', 1851, 1851, [(DAH, 'party', ''), (EGB, 'party', '')],
   'Ghezo\'s army, with the Agojie, attacked Abeokuta and was decisively defeated by the Egba (Britannica), ending the Egba–Dahomey wars of 1843–1851 (enwiki).',
   '盖佐之军携女兵攻阿贝奥库塔，为埃格巴人大败（不列颠百科），1843—1851年之埃格巴—达荷美诸战遂告结束（英文维基）。', X2(SRC[DAH], SRC[EGB]), **XEX)
ev('Dahomean attack on Abeokuta (1864)', '达荷美攻阿贝奥库塔（1864年）', 'evt.battle', 1864, 1864, [(DAH, 'party', ''), (EGB, 'party', '')],
   'Glele renewed the attack on Abeokuta and was again decisively defeated (Britannica).', '格莱莱再攻阿贝奥库塔，复大败（不列颠百科）。', X2(SRC[DAH], SRC[EGB]), **XEX)
ev('First Franco-Dahomean War', '第一次法达战争', 'evt.war', 1890, 1890, [(DAH, 'party', '')],
   'Disputes over Porto-Novo and Cotonou led to war (21 February – 4 October 1890); Dahomey recognised Porto-Novo as a French protectorate and gave up Cotonou\'s customs for a yearly payment (3 October 1890).',
   '因波多诺伏与科托努之争而开战（1890年2月21日—10月4日）；达荷美承认波多诺伏为法国保护国，以岁费放弃科托努关税（1890年10月3日）。', X2(SRC[DAH], SRC[PNO]), **XEX)
ev('Second Franco-Dahomean War', '第二次法达战争', 'evt.invasion', 1892, 1894, [(DAH, 'affected', EN_)],
   'After renewed raids Dodds\'s column defeated Dahomey and took Abomey (November 1892); Béhanzin surrendered and France made Dahomey a protectorate (15 January 1894) under Agoli-agbo.',
   '袭扰复起后多兹纵队败达荷美、取阿波美（1892年11月）；贝汉津投降，法国以达荷美为保护国（1894年1月15日），立阿戈利-阿博。', SRC[DAH], **XEX)
ev('British bombardment of Porto-Novo', '英军炮击波多诺伏', 'evt.siege', 1861, 1861, [(PNO, 'affected', '')],
   'The Royal Navy bombarded Porto-Novo (1861), which led King Sodji to accept French protection (1863).', '英国皇家海军炮击波多诺伏（1861年），索吉王因而接受法国保护（1863年）。', SRC[PNO], **XEX)
ev('First French protectorate over Porto-Novo', '法国首次保护波多诺伏', 'evt.treaty', 1863, 1865, [(PNO, 'party', '')],
   'Sodji accepted French protection (23 February 1863); France kept only a merchant agent, Daumas, and abandoned the protectorate (2 January 1865) (WorldStatesmen; Britannica "briefly established").',
   '索吉接受法国保护（1863年2月23日）；法国仅留商人代理人多马，旋放弃保护（1865年1月2日）（WorldStatesmen；不列颠百科“短暂设立”）。', SRC[PNO], **XEX)
ev('French protectorate over Porto-Novo', '法国保护波多诺伏', 'evt.annexation', 1882, 1882, [(PNO, 'affected', EN_)],
   'Tofa placed Porto-Novo under French protection (14 April 1882), with a French resident from June 1882; it was merged into the colony of Dahomey (1883) and declared a colony (1893).',
   '托法置波多诺伏于法国保护之下（1882年4月14日），1882年6月起驻法国专员；其后并入达荷美殖民地（1883年），1893年宣布为殖民地。', SRC[PNO], start_month='4', start_day='14', **XEX)
ev('Lawson chieftaincy at Aného', '阿内霍之劳森酋长职', 'evt.succession', 1821, 1821, [(GLI, 'affected', PH_)],
   'The Lawson family established a chieftaincy at Aného parallel to Glidji\'s administration there (3 April 1821, WorldStatesmen); Aného\'s emigrants founded Agbodrafo and Agoué in the following decades.',
   '劳森家族于阿内霍另立与格利吉治所并行之酋长职（1821年4月3日，WorldStatesmen）；其后数十年阿内霍移民建阿格博德拉福与阿古埃。', SRC[GLI], **XEX)
ev('German takeover of Little Popo', '德国接管小波波', 'evt.annexation', 1886, 1886, [(GLI, 'affected', EN_)],
   'After a protectorate agreement with a French agent (17 April 1885) that the French never acted on, the Germans took over Little Popo (26 October 1886, WorldStatesmen) as part of Togoland.',
   '与法国代理人订保护协议（1885年4月17日）而法国始终未付诸实施后，德国接管小波波（1886年10月26日，WorldStatesmen），并入多哥兰。', SRC[GLI], **XEX)
ev('Sagbadre War', '萨格巴德雷战争', 'evt.war', 1784, 1784, [(ANL, 'affected', ''), (GLI, 'party', '')],
   'A Danish-led coalition of 4,000 (Little Popo 1,100, Ada and others) razed Woe, Tegbi and the Anlo capital Anloga; Prince Ofoly Bussum of Glidji negotiated the treaty (18 June 1784), which returned Anlo\'s conquests, gave Denmark a trade monopoly and Fort Prinzenstein at Keta.',
   '丹麦人所领四千联军（小波波一千一百人、阿达等）焚沃埃、特格比与安洛都城安洛加；格利吉王子奥福利·布苏姆主持订约（1784年6月18日），安洛归还所征之地，丹麦得贸易专营与凯塔之普林岑斯坦堡。',
   X2(SRC[ANL], SRC[GLI]), wikidata='Q104879437', **XEX)
ev('Sale of the Danish forts to Britain', '丹麦诸堡售予英国', 'evt.treaty', 1850, 1850, [(ANL, 'affected', PH_)],
   'Denmark sold Fort Prinzenstein at Keta and its other Gold Coast forts to Britain (1850), which claimed the Anlo coast and took Anloga into its colony about 25 years later.',
   '丹麦将凯塔之普林岑斯坦堡及其黄金海岸诸堡售予英国（1850年），英国遂主张安洛海岸，约25年后将安洛加纳入其殖民地。', SRC[ANL], **XEX)
ev('British annexation of Anlo', '英国吞并安洛', 'evt.annexation', 1874, 1874, [(ANL, 'affected', EN_)],
   'After the Asante war of 1873–1874 Britain took Anlo into the Gold Coast colony (1874); a Hausa constabulary was based at Keta from 1874 (enwiki "Keta").',
   '1873—1874年阿散蒂战争后英国将安洛纳入黄金海岸殖民地（1874年）；1874年起凯塔驻豪萨警察队（英文维基《凯塔》）。', SRC[ANL], certainty=DI, **XEX)
# Oyo, Ibadan and the Egba
ev('Execution of the Basorun Gaha', '处死巴索伦加哈', 'evt.coup', 1774, 1774, [(OYO, 'affected', '')],
   'Alaafin Abiodun, with the support of the Aare Ona Kakanfo Oyabi, overthrew and executed the Basorun Gaha, who had forced four Alaafins to ritual suicide since 1754.',
   '阿拉芬阿比奥敦借阿雷·奥纳·卡坎福奥亚比之助推翻并处死巴索伦加哈，后者自1754年起迫令四位阿拉芬自尽。', SRC[OYO], **XEX)
ev('Battle of Gberegburu', '格贝雷格布鲁之战', 'evt.battle', 1783, 1783, [(BUS, 'party', PH_), (OYO, 'affected', '')],
   'Borgu defeated Oyo at Gberegburu (1783), regaining complete independence after Oyo\'s overlordship since the late 16th century; Abiodun lost the equivalent of eleven generals and their men (enwiki).',
   '博尔古于格贝雷格布鲁败奥约（1783年），自16世纪末奥约宗主权下完全复独立；阿比奥敦损失相当于十一员将领及其部众（英文维基）。', X2(SRC[BUS], SRC[OYO]), **XEX)
ev('Secession of Ilorin', '伊洛林自立', 'evt.revolt', 1817, 1823, [(OYO, 'affected', '')],
   'The Aare Ona Kakanfo Afonja, who had driven Awole to suicide (1796), seceded Ilorin from Oyo with the help of Oyo\'s Muslims (1817); after his death Ilorin joined the Sokoto Caliphate (1823) and raided Oyo.',
   '曾逼阿沃莱自尽（1796年）之阿雷·奥纳·卡坎福阿丰贾借奥约穆斯林之助使伊洛林脱离奥约（1817年）；其死后伊洛林归附索科托哈里发国（1823年）并劫掠奥约。', SRC[OYO], **XEX)
ev('Eleduwe War and the fall of Oyo-Ile', '埃莱杜韦战争与奥约伊莱之陷', 'evt.war', 1835, 1836, [(OYO, 'affected', EN_), (BUS, 'party', '')],
   'Alaafin Oluewu, allied with the Borgu kings under Siru Kpera of Nikki, attacked Ilorin; the alliance was routed and Oluewu killed, and Ilorin destroyed Oyo-Ile, which was abandoned (1835–1836; enwiki "Borgu" dates the war to 1837).',
   '阿拉芬奥卢埃武联合尼基之西鲁·克佩拉所领博尔古诸王攻伊洛林；联军大败，奥卢埃武战死，伊洛林毁奥约伊莱，城遂被弃（1835—1836年；英文维基《博尔古》定其战于1837年）。', X2(SRC[OYO], SRC[BUS]), certainty=DI)
ev('Battle of Osogbo', '奥绍博之战', 'evt.battle', 1840, 1840, [(IBA, 'party', '')],
   'The army of Ibadan decisively defeated the Ilorin forces of the Sokoto Caliphate at Osogbo (1840; c. 1838 in enwiki "Ibadan Republic"), halting the jihad\'s advance into southern Yorubaland.',
   '伊巴丹军于奥绍博大败索科托哈里发国之伊洛林军（1840年；英文维基《伊巴丹共和国》作约1838年），遏止圣战南进约鲁巴南部。', SRC[IBA], certainty=DI, **XEX)
ev('Ijaye War', '伊贾耶战争', 'evt.war', 1860, 1862, [(IBA, 'party', ''), (OYO, 'party', ''), (EGB, 'party', '')],
   'Ibadan, supporting the Alaafin Adelu against Kurunmi of Ijaye, besieged and destroyed Ijaye (1860–1862); the Egba fought on Ijaye\'s side, and Ijaye was reinhabited only in 1895.',
   '伊巴丹支持阿拉芬阿德卢攻伊贾耶之库伦米，围毁伊贾耶（1860—1862年）；埃格巴人助伊贾耶，伊贾耶至1895年方有人复居。', X2(SRC[IBA], SRC[OYO], SRC[EGB]))
ev('Kiriji War', '基里吉战争', 'evt.war', 1877, 1886, [(IBA, 'party', ''), (OYO, 'party', '')],
   'The Ekiti Parapo and Ijesha confederates rose against Ibadan\'s empire; the war, part of the sixteen-year Yoruba civil war (1877–1893), ended with the British-brokered peace of 1886.',
   '埃基蒂联盟与伊杰沙诸邦起而反抗伊巴丹之帝国；此战为十六年约鲁巴内战（1877—1893年）之一部，至1886年英国斡旋之和约而止。', X2(SRC[IBA], SRC[OYO]), wikidata='Q96386035', **XEX)
ev('Ibadan treaty with Britain', '伊巴丹与英国之条约', 'evt.annexation', 1893, 1893, [(IBA, 'affected', EN_)],
   'The Baale Fijabi signed a treaty with George C. Denton, acting governor of Lagos (15 August 1893), placing Ibadan under British protection with a Resident, Captain Bower.',
   '巴阿莱菲贾比与拉各斯代理总督乔治·C·登顿签约（1893年8月15日），置伊巴丹于英国保护之下，驻专员鲍尔上尉。', SRC[IBA], start_month='8', start_day='15', **XEX)
ev('Oyo treaty with Britain', '奥约与英国之条约', 'evt.treaty', 1888, 1888, [(OYO, 'party', '')],
   'Alaafin Adeyemi I signed a treaty with Britain (3 July 1888) to bring Oyo under British protection; Britain did not act on it before 1895 (R3 a).',
   '阿拉芬阿德耶米一世与英国签约（1888年7月3日），欲置奥约于英国保护之下；英国至1895年前未付诸实施（R3 a）。', SRC[OYO], start_month='7', start_day='3', **XEX)
ev('British attack on Oyo', '英军攻奥约', 'evt.invasion', 1895, 1895, [(OYO, 'affected', EN_)],
   'Captain Bower, British Resident at Ibadan, demanded two palace servants punished by the Alaafin and, refused, attacked Oyo with about 60 soldiers, burning the town and wounding Adeyemi I (12 November 1895, "Ogun Pepe").',
   '驻伊巴丹英国专员鲍尔上尉索阿拉芬所惩之两名宫人，遭拒后率约60兵攻奥约，焚城并伤阿德耶米一世（1895年11月12日，“佩佩之战”）。', SRC[OYO], start_month='11', start_day='12', **XEX)
ev('Egba United Board of Management', '埃格巴联合管理委员会', 'evt.reform', 1865, 1865, [(EGB, 'party', '')],
   'Educated Egba led by G. W. Johnson set up the Egba United Board of Management at Abeokuta (1865) to organise customs, a postal service and relations with Lagos.',
   '以G·W·约翰逊为首之受教育埃格巴人于阿贝奥库塔设埃格巴联合管理委员会（1865年），以办理关税、邮政及与拉各斯之关系。', SRC[EGB], **XEX)
ev('Anglo-Egba treaty of 1893', '1893年英国—埃格巴条约', 'evt.treaty', 1893, 1893, [(EGB, 'party', '')],
   'At the end of the Yoruba civil wars Britain concluded a treaty with the Egba (1893) that recognised their independence (enwiki "Egba United Government").',
   '约鲁巴内战结束时英国与埃格巴人订约（1893年），承认其独立（英文维基《埃格巴联合政府》）。', SRC[EGB], **XEX)
ev('Establishment of the Egba United Government', '埃格巴联合政府之设立', 'evt.reform', 1898, 1898, [(EGB, 'party', PH_)],
   'At a meeting with Governor McCallum of Lagos the Egba United Government was formally established (1898), with the Alake as head, a council of chiefs and William Alfred Allen as secretary.',
   '于拉各斯总督麦卡勒姆主持之会议上正式设立埃格巴联合政府（1898年），以阿拉克为首，有酋长会议，威廉·阿尔弗雷德·艾伦任秘书。', SRC[EGB], **XEX)
ev('Annexation of Egbaland', '埃格巴兰被并', 'evt.annexation', 1914, 1914, [(EGB, 'affected', EN_)],
   'After the Ijemo disturbances Britain abrogated the treaty of 1893 and made Egbaland part of the southern provinces of Nigeria (16 September 1914, WorldStatesmen).',
   '伊杰莫骚乱后英国废1893年条约，以埃格巴兰为尼日利亚南方诸省之一部（1914年9月16日，WorldStatesmen）。', SRC[EGB], start_month='9', start_day='16', **XEX)
# Borgu
ev('British protectorate over Bussa and Kaiama', '英国保护布萨与凯亚马', 'evt.annexation', 1897, 1897, [(BUS, 'affected', EN_), (KAI, 'affected', EN_)],
   'Bussa was made part of the British Niger protectorate (18 February 1897, WorldStatesmen); British West African Frontier Force posts were set up in Borgu ahead of the partition with France (1898).',
   '布萨并入英国尼日尔保护地（1897年2月18日，WorldStatesmen）；英国西非边防军于博尔古设哨所，先于与法国之瓜分（1898年）。', X2(SRC[BUS], SRC[KAI]), certainty=DI, **XEX)
ev('Anglo-French partition of Borgu', '英法瓜分博尔古', 'evt.partition', 1898, 1898, [(KWA, 'affected', EN_)],
   'After the "race for Nikki" (1894) and rival occupations, the Anglo-French Convention of 1898 divided Borgu; the western kingdoms, Nikki and Kouandé among them, fell to French Dahomey.',
   '经“尼基之争”（1894年）与相互占领，1898年英法协定瓜分博尔古；西部诸王国，尼基与宽代在内，归法属达荷美。', SRC[KWA], certainty=DI, **XEX)

# ------------------------------------------------------------------ 9. records (exclusions.csv): S297 C035, C054; X1289, X1298, X1334; D5 a, D6 a
XS = []
d.delete_exclusion('X1334', reason='Anlo passes I4 and V1–V3 from 1780 (the first dated Awoamefia, WorldStatesmen; its own wars with Denmark and Keta) and is added in '
                   'S3-G13-B9a (S306, W12)', source=SRC[ANL])
for r_ in d.t['retired_ids']:
    if r_['id'] == 'X1334' and not r_['reason_zh']:
        r_['reason_zh'] = '安洛自1780年起（首位有年代之阿沃阿梅菲亚，WorldStatesmen；自与丹麦及凯塔交战）符合I4与V1—V3，于S3-G13-B9a增补（S306，W12）'
        d._touch('retired_ids')
d.set_exclusion('X1289', source=';'.join((W, YO, WNG, WBJ)), reason='S306 D6 a: Bussa, Kaiama and Kouandé added; the rest recorded i4',
                name_en='Nikki and the Borgu states without a dated succession (Illo, Parakou, Kandi, Bouay, Kika, Sandiro)',
                name_zh='尼基及无纪年继承之博尔古诸国（伊洛、帕拉库、坎迪、布艾、基卡、桑迪罗）', start='1500', end='1898', start_precision=CE, end_precision=EX, outcome='i4',
                related_polity_id=BUS,
                reason_en='Tested on I4 (S297 C035; S301 D6 a; S306 D6 a): Nikki, the political centre of Borgu, has sixteen undated kings before Sero Kpera III '
                '(d. 1837) and is dated again only from 1897 (WorldStatesmen; enwiki "Nikki, Benin" has no list); Illo has no list; Parakou, Kandi, Bouay, Kika '
                'and Sandiro have undated lists before the 1890s (WorldStatesmen). No continuous dated succession. Bussa (from 1730), Kaiama (c. 1770) and '
                'Kouandé (1790), with continuous dated lists, are added in S3-G13-B9a (S306)',
                reason_zh='依I4检验（S297 C035；S301 D6 a；S306 D6 a）：博尔古之政治中心尼基于塞罗·克佩拉三世（卒于1837年）前有十六王无年代，至1897年方复有年代（WorldStatesmen；英文维基'
                '《尼基》无王表）；伊洛无王表；帕拉库、坎迪、布艾、基卡与桑迪罗1890年代前之王表无年代（WorldStatesmen）。无连续纪年之继承。王表连续有年代之布萨（1730年起）、凯亚马（约1770年起）'
                '与宽代（1790年起）于S3-G13-B9a（S306）增补')
d.set_exclusion('X1298', source=';'.join((W, YO, WNG)), reason='B9 split (S306): Ife after 1420 goes to B9b with the other Yoruba kingdoms',
                reason_en=next(x for x in d.t['exclusions'] if x['exclusion_id'] == 'X1298')['reason_en'].replace('carried to B9 with the other Yoruba kingdoms (S301 D6 a)',
                'carried to S3-G13-B9b with the other Yoruba kingdoms (S301 D6 a; B9 split in S306)'),
                reason_zh=next(x for x in d.t['exclusions'] if x['exclusion_id'] == 'X1298')['reason_zh'] + '（S306拆分B9后移交S3-G13-B9b）')
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Kingdom of Lagos (Eko), c. 1600–1861', '拉各斯（埃科）王国，约1600—1861年', 1600, 1861, CI, EX, 'i5_v1', BEN,
         'Tested on V1 (S297 C026; S306 D5 a): the Obas of Lagos descend from Ashipa, a war captain who governed Lagos for the Oba of Benin, and the Oba of Benin had '
         '"the undisputed right to crown or confirm" the king the people of Lagos elected until the British arrived; tribute stopped about 1830, then gifts, until '
         'Britain defeated Kosoko (28 December 1851) and reinstalled Akitoye, who repudiated Benin (R3 a: a ruler installed by the protecting power); annexed as a '
         'colony (6 August 1861). Its kings are dated from Ashipa (c. 1600, WorldStatesmen; enwiki "Oba of Lagos") (S306)',
         '依V1检验（S297 C026；S306 D5 a）：拉各斯诸奥巴出自代贝宁奥巴治理拉各斯之战将阿希帕，至英国人到来前贝宁奥巴对拉各斯人所选之王有“无可争议之加冕或确认之权”；约1830年停贡，'
         '其后仅馈赠，至英国败科索科（1851年12月28日）并复立阿基托耶，后者与贝宁断绝（R3 a：保护国所立之君）；1861年8月6日并为殖民地。其王自阿希帕（约1600年，WorldStatesmen；英文维基'
         '《拉各斯奥巴》）起有年代（S306）', ';'.join((W, BB, WNG))),
        ('Grand-Popo (the Hula kingdom of the Mono mouth)', '大波波（莫诺河口之胡拉王国）', 1600, 1885, CE, CI, 'i4', '',
         'Tested on I4 (S297 C054): a trading post of the slave coast from the 17th century under Fon-speaking kings and war leaders of Djanglanmey (enwiki '
         '"Grand-Popo"); no list of rulers in enwiki or WorldStatesmen. No dated succession (S306)',
         '依I4检验（S297 C054）：17世纪起为奴隶海岸之商站，由詹格兰梅之操丰语诸王与战酋统治（英文维基《大波波》）；英文维基与WorldStatesmen皆无君主表。无纪年继承（S306）', ';'.join((W, BB, WBJ))),
        ('Agwe (Agoué), 1812–1895', '阿圭（阿古埃），1812—1895年', 1812, 1895, EX, EX, 'defer', GLI,
         'Tested (noticed in S306): an Ewe or Mina town founded from Aného (WorldStatesmen: Komlagan, its first ruler, moved there from Aného in 1821) with rulers '
         'dated without a break 1812–1895 (I4 met); whether it was independent of Glidji and of Dahomey\'s coast (V1–V3) cannot be settled from the sources read '
         '(enwiki "Agoué" is a stub; Strickrodt and Law not read). Decided at the G13 close (S306)',
         '检验（S306所注意）：自阿内霍分出之埃维或米纳城镇（WorldStatesmen：其首任统治者科姆拉甘1821年自阿内霍迁此），1812—1895年统治者连续有年代（符合I4）；其是否独立于格利吉与'
         '达荷美海岸（V1—V3）无法据所读资料判定（英文维基《阿古埃》为小作品；施特里克罗特与劳未读）。于G13收尾时决定（S306）', ';'.join((W, BB, WBJ))),
        ('The kings of Whydah in exile, 1727–1775', '流亡之维达诸王，1727—1775年', 1727, 1775, EX, EX, 'i4', WHY,
         'Tested on I4 (noticed in S306): after Dahomey\'s conquest the Hueda fortified islands off the coast and raided Dahomey until a causeway reached them (1774, '
         'enwiki); WorldStatesmen leaves the kings of 1727–1753 blank and dates only Sagbe (1753–1774) and Agbami (1774–1775). No continuous dated succession (S306)',
         '依I4检验（S306所注意）：达荷美征服后胡埃达人据近海岛屿设防，袭扰达荷美，至堤道通达其地（1774年，英文维基）；WorldStatesmen于1727—1753年诸王空缺，仅萨格贝（1753—1774年）'
         '与阿格巴米（1774—1775年）有年代。无连续纪年之继承（S306）', ';'.join((W, BB, WBJ))),
        ('Allada and Savi under Dahomey (1724/1727–1894)', '达荷美治下之阿拉达与萨维（1724/1727—1894年）', 1724, 1894, EX, EX, 'i5_v1', DAH,
         'Tested on V1 (noticed in S306): Dahomey permitted a subordinate royalty at Allada from 1734 (of the original dynasty from 1780) whose infantry and boats '
         'served Dahomey, and kept governors at Whydah beside later Hueda chiefs (WorldStatesmen); France restored Allada as a protectorate (1894). Rulers '
         'permitted and served by Dahomey (S306)',
         '依V1检验（S306所注意）：达荷美自1734年起准阿拉达立附属王室（1780年起为原王朝），其步兵与船只为达荷美效力；维达则有达荷美总督与其后之胡埃达诸酋并存（WorldStatesmen）；法国1894年'
         '复立阿拉达为保护国。君主由达荷美准立并为其效力（S306）', ';'.join((W, BB, WBJ))),
        ('Ijaye under Kurunmi (1833–1862)', '库伦米治下之伊贾耶（1833—1862年）', 1833, 1862, EX, EX, 'i4', OYO,
         'Tested on I4 (noticed in S306): Oyo refugee warriors under Dado and then Kurunmi took Ijaye (1833) and made it a city-state comparable to Ibadan and '
         'Abeokuta; Ibadan destroyed it (1862). One ruler only (Kurunmi, 1836–1861 in WorldStatesmen): no succession (S306)',
         '依I4检验（S306所注意）：达多、继而库伦米所领之奥约难民战士取伊贾耶（1833年），使之成为可比伊巴丹与阿贝奥库塔之城邦；伊巴丹毁之（1862年）。仅一位统治者（库伦米，WorldStatesmen作'
         '1836—1861年）：无继承（S306）', ';'.join((W, YO, WNG))),
        ('The Mahi and northern states of Dahomey\'s borders (Fitta, Savalu, Jugu)', '达荷美边地之马希及北方诸国（菲塔、萨瓦卢、朱古）', 1700, 1899, CI, EX, 'i4', DAH,
         'Tested on I4 (noticed in S306): Fitta (Mahi, c. 1700) and Savalu have undated lists; Jugu (Djougou, c. 1750) is dated only in 1800–1815 and from 1880 '
         '(WorldStatesmen). No continuous dated succession (S306)',
         '依I4检验（S306所注意）：菲塔（马希，约1700年）与萨瓦卢之王表无年代；朱古（朱古，约1750年）仅1800—1815年及1880年起有年代（WorldStatesmen）。无连续纪年之继承（S306）', ';'.join((W, WBJ)))]:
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
ORDY = L('ordinary for the period.', '同期一般水平。')
TCO = g('C', 'Coastal farming, fishing, salt and canoe crafts of the period.', '当时之沿海农耕、渔业、制盐与独木舟工艺。')
TGN = g('C', 'Firearms bought on the coast beside local crafts.', '沿海购入之火器，兼本地工艺。')
TCV = g('C', 'Cavalry, iron and savanna crafts of the period.', '当时之骑兵、冶铁与草原工艺。')
TYB = g('C', 'Yoruba ironwork, weaving and dyeing; firearms from the coast.', '约鲁巴之铁器、纺织与染色；来自海岸之火器。')
STR = g('C', 'A society of royals, commoners and slaves.', '王族、平民与奴隶之社会。')
SLV = g('D', 'Slave raiding and the Atlantic slave trade; many enslaved.', '劫掠奴隶与大西洋奴隶贸易；被奴役者众。')
WSL = g('D', 'Wars, enslavement and slave farms.', '战乱、奴役与奴隶农庄。')
VOD = g('C', 'Vodun cults and royal ceremonies.', '伏都崇拜与王室仪典。')
YRC = g('C', 'Yoruba orisa cults and festivals.', '约鲁巴奥里沙崇拜与节庆。')
RT = {
  ARD: [CC(L('early trade with the Portuguese.', '与葡萄牙人之早期贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), VOD, TCO, L('a king ruling with the elders.', '与长老共治之王。'), STR),
        CC(g('B', 'Ports of Offra, Jaquin and Whydah; 125,000 slaves sold 1640–1690.', '奥弗拉、贾昆与维达诸港；1640—1690年售奴十二万五千。'), L('the founding of rival kingdoms.', '诸敌国之建立。'), VOD, TGN,
           g('C', 'A succession dispute and emigrations.', '继位之争与外迁。'), SLV),
        CC(g('C', 'Trade lost to Whydah.', '贸易为维达所夺。'), g('D', 'Conquered by Oyo, then by Dahomey.', '先为奥约、后为达荷美所征服。'), VOD, TGN, g('D', 'Under Oyo; weakened before the conquest.', '服属奥约；征服前已衰。'), SLV)],
  WHY: [CC(g('A', 'A principal slave market, about a thousand a month (1692–1700).', '奴隶主要市场，每月约千人（1692—1700年）。'), L('large armies of little cohesion.', '人多而散之军。'),
           g('C', 'The python cult; lofty trees and the sea.', '蟒蛇崇拜；高树与海。'), TGN, g('C', 'Governors of 26 districts; anarchy between reigns.', '26区总督；两王之间之乱。'), SLV),
        CC(g('A', 'European companies dependent on the king\'s favour.', '欧洲诸公司仰仗王之青睐。'), g('C', 'Musketeers and archers; overrun by Dahomey.', '火枪手与弓手；为达荷美所破。'),
           g('C', 'The python cult; a Louis XIV throne as a gift.', '蟒蛇崇拜；受赠路易十四式王座。'), TGN, g('C', 'The court at Savi among the company lodges.', '萨维宫廷与诸公司商馆比邻。'), SLV)],
  DAH: [CC(L('farming of the Abomey plateau.', '阿波美高原之农耕。'), L('conquest among the Gedevi chiefs.', '征服格德维诸酋。'), VOD, TCO, L('a kingdom of Allada\'s exiles.', '阿拉达流亡者之王国。'), STR),
        CC(g('C', 'Farming and raids for captives.', '农耕与掠俘。'), g('B', 'Raids beyond the plateau.', '高原以外之劫掠。'), g('B', 'The royal palaces of Abomey.', '阿波美诸王宫。'), TGN,
           g('B', 'Succession rules and offices set by Houegbadja and Akaba.', '韦格巴贾与阿卡巴所定之继承与官制。'), SLV),
        CC(g('B', 'Direct access to the coastal trade.', '直通沿海贸易。'), g('A', 'A standing army; conquered Allada and Whydah.', '常备军；征服阿拉达与维达。'), VOD,
           g('B', 'Firearms and field fortifications against cavalry.', '火器与抗骑兵之野战工事。'), g('B', 'A centralised military state.', '中央集权之军事国家。'), SLV),
        CC(g('A', 'The slave trade the largest royal income; Whydah\'s port.', '奴隶贸易为王室最大收入；维达港。'), g('B', 'Wars with the Mahi; tribute to Oyo.', '与马希人之战；向奥约纳贡。'),
           g('B', 'Vodun reformed under the kpojito; the Annual Customs.', '王母主持下之伏都改革；年度大典。'), TGN, g('A', 'A centralised administration, taxation and appointed chiefs.', '中央行政、赋税与委任酋长。'),
           g('D', 'Human sacrifice at the Customs; the slave trade.', '大典之人祭；奴隶贸易。')),
        CC(g('B', 'Palm oil beside the slave trade.', '棕榈油兼奴隶贸易。'), g('A', 'Defeated Oyo; the Agojie.', '败奥约；女兵“阿戈吉”。'), g('B', 'Royal appliqué and bas-reliefs; Vodun.', '王室贴布与浮雕；伏都教。'), TGN,
           g('A', 'Ghezo\'s reforms; the viceroy at Whydah.', '盖佐之改革；维达之副王。'), g('D', 'Raids for slaves on the Yoruba.', '掠约鲁巴人为奴。')),
        CC(g('C', 'The slave trade closed; palm oil.', '奴隶贸易终止；棕榈油。'), g('C', 'Defeated at Abeokuta and by France.', '败于阿贝奥库塔与法国。'), g('B', 'Royal arts and the Abomey palaces.', '王室工艺与阿波美诸宫。'), TGN,
           g('B', 'A strong court until the French wars.', '至法国战争前宫廷强固。'), g('D', 'Raids and sacrifice of captives.', '劫掠与俘虏献祭。'))],
  OYO: [CC(g('B', 'Farming and the trade to the north; salt from the coast.', '农耕与北方贸易；来自海岸之盐。'), g('B', 'Rebuilt cavalry; Oyo-Ile regained.', '重建骑兵；收复奥约伊莱。'), YRC, TCV,
           g('B', 'A more centralised government (enwiki).', '更集权之政府（英文维基）。'), STR),
        CC(g('B', 'Trans-Saharan trade and tribute.', '跨撒哈拉贸易与贡赋。'), g('A', 'Cavalry raids to the coast; Allada brought under Oyo.', '骑兵掠至海岸；使阿拉达服属。'), YRC, TCV,
           g('C', 'Alaafins deposed by the Oyo Mesi.', '诸阿拉芬为奥约梅西所废。'), SLV),
        CC(g('A', 'Tribute of Dahomey and the coast; the slave trade.', '达荷美与海岸之贡赋；奴隶贸易。'), g('A', 'Eleven invasions subjugated Dahomey.', '十一次入侵降服达荷美。'), YRC, TCV,
           g('D', 'Gaha forced Alaafins to suicide.', '加哈迫令诸阿拉芬自尽。'), SLV),
        CC(g('A', 'The empire at its height; about 88,000 km² (Cliopatria).', '帝国之极盛；约8.8万平方公里（Cliopatria）。'), g('C', 'Defeated by Borgu and Nupe.', '败于博尔古与努佩。'), YRC, TCV,
           g('B', 'Abiodun restored royal power.', '阿比奥敦恢复王权。'), SLV),
        CC(g('C', 'Trade lost to the south and Ilorin.', '贸易流向南方与伊洛林。'), g('D', 'Lost Ilorin and Dahomey; capital destroyed.', '失伊洛林与达荷美；都城被毁。'), YRC, TCV,
           g('D', 'Interregnum, secession and collapse.', '空位、分裂与崩溃。'), g('D', 'Yoruba captives flooded the Atlantic trade.', '约鲁巴俘虏大量流入大西洋贸易。')),
        CC(g('C', 'A smaller farming kingdom.', '较小之农业王国。'), g('C', 'Relied on Ibadan and Ijaye.', '依赖伊巴丹与伊贾耶。'), YRC, TYB, g('C', 'Titles granted to the war chiefs.', '授诸战酋以衔。'), STR),
        CC(g('C', 'Trade cut by the Yoruba wars.', '贸易为约鲁巴诸战所断。'), g('C', 'Raids by Dahomey; no resistance to Britain.', '遭达荷美劫掠；对英国无力抵抗。'), YRC, TYB,
           g('C', 'Treaties with Britain; a nominal overlordship.', '与英国订约；名义宗主权。'), g('D', 'Civil war and slavery.', '内战与奴役。'))],
  PNO: [CC(g('B', 'A rival slave port of the lagoon.', '潟湖上之竞争性奴隶港。'), L('protected by Oyo.', '受奥约保护。'), VOD, TCO, g('C', 'Kings of the Allada line; an interregnum.', '阿拉达系诸王；一度空位。'), SLV),
        CC(g('B', 'Slave and palm-oil trade.', '奴隶与棕榈油贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), VOD, TCO, g('C', 'Short reigns.', '在位短促。'), SLV),
        CC(g('B', 'Palm-oil trade and Afro-Brazilian merchants.', '棕榈油贸易与非裔巴西商人。'), g('C', 'Bombarded by Britain; wars with Dahomey.', '遭英军炮击；与达荷美交战。'),
           g('C', 'Afro-Brazilian building and Vodun.', '非裔巴西建筑与伏都教。'), TGN, g('C', 'Protection sought from France.', '求法国保护。'), STR)],
  GLI: [CC(L('trade of Little Popo.', '小波波之贸易。'), L('refugees from Akwamu.', '避阿克瓦穆之难民。'), ORDY, TCO, L('a kingdom of exiles over Aného.', '统辖阿内霍之流亡者王国。'), STR),
        CC(g('C', 'Slave and canoe trade of Little Popo.', '小波波之奴隶与独木舟贸易。'), g('C', 'The largest contingent against Anlo (1784).', '攻安洛之最大分队（1784年）。'), ORDY, TCO,
           g('C', 'Regencies between reigns.', '两王之间摄政。'), SLV),
        CC(g('C', 'Palm-oil trade; emigrants to Agbodrafo and Agoué.', '棕榈油贸易；移民阿格博德拉福与阿古埃。'), L('no major campaigns recorded.', '无重大征战记载。'), ORDY, TCO,
           g('C', 'Aného\'s parallel chieftaincy.', '阿内霍之并行酋长职。'), STR)],
  ANL: [CC(g('C', 'Fishing, salt and the lagoon trade.', '渔业、制盐与潟湖贸易。'), g('C', 'Conquests; Anloga razed in 1784.', '有所征服；1784年安洛加被焚。'), g('C', 'The Yewe and Afa cults.', '耶韦与阿法崇拜。'), TCO,
           g('B', 'An elective kingship with wings and councils.', '设三翼与会议之选举王制。'), SLV),
        CC(g('C', 'Lagoon trade under British pressure.', '英国压迫下之潟湖贸易。'), L('conflict with the colony.', '与殖民地冲突。'), g('C', 'The Yewe and Afa cults; the Bremen mission.', '耶韦与阿法崇拜；不来梅传教会。'), TCO,
           g('B', 'An elective kingship with wings and councils.', '设三翼与会议之选举王制。'), STR)],
  IBA: [CC(g('C', 'A war camp grown into a trading city.', '由战营发展为商城。'), g('A', 'Halted the jihad at Osogbo.', '于奥绍博遏止圣战。'), YRC, g('B', 'About 70 blacksmith workshops making guns and swords.', '约70处铁匠作坊制枪与刀。'),
           g('B', 'Lines of chiefs holding office by merit.', '诸系酋长以功任职。'), WSL),
        CC(g('B', 'Farm villages and the palm-oil trade.', '农村与棕榈油贸易。'), g('A', 'Destroyed Ijaye; the leading Yoruba power.', '毁伊贾耶；约鲁巴首强。'), YRC, g('B', 'Gun-making and smelting.', '制枪与冶炼。'),
           g('B', 'An inclusive system of chiefs\' lines.', '包容之诸系酋长制度。'), WSL),
        CC(g('B', 'Trade routes of an empire.', '帝国之商路。'), g('B', 'An empire; the Kiriji stalemate.', '帝国；基里吉之僵持。'), YRC, g('B', 'Gun-making and smelting.', '制枪与冶炼。'),
           g('B', 'Orderly transitions among the lines.', '诸系间之有序交接。'), WSL)],
  EGB: [CC(g('C', 'Farming of Egbaland.', '埃格巴兰之农耕。'), g('A', 'Defeated Dahomey (1851).', '败达荷美（1851年）。'), YRC, TYB, g('C', 'A council of township chiefs.', '诸镇酋长会议。'), WSL),
        CC(g('B', 'Palm-oil trade with Lagos.', '与拉各斯之棕榈油贸易。'), g('B', 'Defeated Dahomey again (1864).', '再败达荷美（1864年）。'), g('C', 'Missions and schools beside the orisa cults.', '传教与学校，兼奥里沙崇拜。'), TYB,
           g('B', 'The Board of Management: customs and post.', '管理委员会：关税与邮政。'), g('C', 'Slavery on the farms.', '农庄之奴隶制。')),
        CC(g('C', 'Customs revenue and farming.', '关税收入与农耕。'), L('no major campaigns recorded.', '无重大征战记载。'), g('C', 'An educated Egba elite.', '受教育之埃格巴精英。'), TYB,
           g('B', 'A recognised government with council and secretary.', '设议会与秘书之受承认政府。'), STR)],
  BUS: [CC(L('farming and river trade.', '农耕与河运贸易。'), L('a vassal of Oyo.', '奥约之藩属。'), g('C', 'The Kisra legend and the Gaani festival.', '基斯拉传说与加尼节。'), TCV,
           L('the senior Borgu kingdom.', '博尔古诸国之长。'), STR),
        CC(g('C', 'Niger trade; kola routes.', '尼日尔河贸易；可乐果商路。'), g('B', 'Defeated Oyo at Gberegburu.', '于格贝雷格布鲁败奥约。'), g('C', 'The Kisra legend and the Gaani festival.', '基斯拉传说与加尼节。'), TCV,
           g('C', 'A long reign.', '长期在位。'), STR),
        CC(g('C', 'Niger trade disrupted.', '尼日尔河贸易受扰。'), g('C', 'Fought Ilorin with Oyo (1837).', '与奥约共抗伊洛林（1837年）。'), g('C', 'The Kisra legend and the Gaani festival.', '基斯拉传说与加尼节。'), TCV,
           g('C', 'Orderly successions.', '有序继位。'), STR)],
  KAI: [CC(L('savanna farming.', '草原农耕。'), L('no major campaigns recorded.', '无重大征战记载。'), g('C', 'The Gaani festival.', '加尼节。'), TCV, L('a Borgu kingdom.', '博尔古王国。'), STR),
        CC(L('savanna farming and trade.', '草原农耕与贸易。'), g('C', 'Fought Ilorin (1837).', '抗伊洛林（1837年）。'), g('C', 'The Gaani festival.', '加尼节。'), TCV, g('C', 'A long reign.', '长期在位。'), STR)],
  KWA: [CC(L('savanna farming.', '草原农耕。'), L('no major campaigns recorded.', '无重大征战记载。'), g('C', 'The Gaani festival.', '加尼节。'), TCV, L('a Borgu kingdom.', '博尔古王国。'), STR),
        CC(L('savanna farming.', '草原农耕。'), L('no major campaigns recorded.', '无重大征战记载。'), g('C', 'The Gaani festival.', '加尼节。'), TCV, g('C', 'Long reigns.', '长期在位。'), STR)]}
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1])
