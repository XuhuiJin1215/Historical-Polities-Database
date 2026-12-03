"""S187 — S3-G06-B3: Bronze Age Syria, Anatolia and Cyprus, c. 1880–1180 BCE. PROPOSED 2026-11-17 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-17-S187-G06-B3.md. Template: changes/S186_G06_B2.py.
West Asia Rules R1–R8 a (standards v1.51; R2 a: the great kings of the Mari letter, of the Kanesh texts and of the Amarna letters
pass F2(a), F3 open, filters).

Batch (S184 plan): Yamhad (P00013), Arzawa (P00024), the Hittite Empire (P00017), Mitanni (P00023). Adds (S184 C027, C031, C033,
C037, C041): Purushanda, Qatna, Kussara (Pithana and Anitta's Kanesh), Kizzuwatna, Alashiya. Records: the Anatolian city-states of the
kārum period (C024, filter), the Late Bronze Age Levantine kingdoms with Qatna's last kings (C036, filter), Amurru under Abdi-Ashirta and
Aziru (C042, tested: filter). Carried from S186: the later kings of Hana (X0627, D6). Span questions (S184): Anitta's Kanesh against the
Hittite Old Kingdom (D2), the end of Mitanni and Hanigalbat (D3). Administrations (W10): none. Fetch lines: none.

All dates on the middle chronology; Hittite reigns follow Freu (2007) as the legacy rows and enwiki's "List of Hittite kings" do.

Switches (recommendation first; see the report):
  D1 Kingdoms recorded before their first named ruler: 'a' start at the first contemporary record of the kingdom (Arzawa c. 1620 in
     Hattusili I's annals; Mitanni c. 1595, the "king of the Hurrians" of Mursili I's time; Purushanda c. 1880 in the Kanesh texts,
     added without a named ruler) | 'b' start at the first named ruler (Arzawa c. 1400 with Kupanta-Kurunta; Mitanni c. 1540 with
     Kirta; Purushanda, whose rulers are never named, recorded i4).
  D2 Kussara and the Hittite Old Kingdom: 'a' two polities: Kussara under Pithana and Anitta (c. 1750–1720) and the Hittite kingdom
     from Labarna (c. 1650); Anitta's line is not linked to Labarna's and Kanesh passed to Zuzzu of Alahzina | 'b' one polity: the
     Hittite kingdom from Pithana (c. 1750), the Kussaran house read as continuous to Labarna and Hattusili I ("man of Kussara").
  D3 End of Mitanni: 'a' c. 1330 BCE, when Suppiluliuma I's treaty made Shattiwaza a Hittite vassal (V3); Hanigalbat to c. 1260 is the
     nominal end | 'b' one span to c. 1260 (Shattiwaza a prince of the house, investiture; Shattuara I, Wasashatta and Shattuara II
     rebelled against Assyria), vassal relations to Hatti and Assyria.
  D4 End of Kizzuwatna: 'a' c. 1450 BCE, Sunassura's treaty with Tudhaliya I (Kizzuwatna's wars and foreign relations bound to Hatti:
     V3) | 'b' c. 1400 BCE, the Hittite annexation (Hittite princes as priests of Kizzuwatna), the treaty read as a privileged one.
  D5 End of Qatna (Middle Bronze kingdom): 'a' c. 1650 BCE, when Yarim-Lim III of Yamhad defeated Qatna and imposed his hegemony |
     'b' c. 1750 BCE, the death of Amut-pi'el II, the last named king; the unrecorded later kingdom recorded defer.
  D6 The later kings of Hana (X0627, S186): 'a' closed as filter (R2 a: neither great kings nor hegemons; Kashtiliashu probably
     Samsu-iluna's deputy, Sinia and Qish-Addu under Mitanni) | 'b' kept defer to the Stage 3 close.

Run from the repo root:  python changes/S187_G06_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S187_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S187')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
YAM, ARZ, HIT, MIT, ASY, BAB, KAS, EGY, HANA = 'P00013', 'P00024', 'P00017', 'P00023', 'P00026', 'P00012', 'P00020', 'P00022', 'P01831'
TAG = ('S3-G06-B3 (S187): ', 'S3-G06-B3（S187）：')
CLIO = 'cliopatria'
BHI, BMI, BAR = 'britannica_hittites_rise', 'britannica_mitanni', 'britannica_arzawa'
TRA, KZB, ALB = 'trameri_kizzuwatna', 'core_hatti_kizzuwatna', 'bas_alashiya'
TQA, HFA, KUZ, BAN = 'tuebingen_qatna', 'historyfiles_aleppo', 'kuzuoglu_acemhoyuk', 'banberorient_anitta'
MC = ('Middle chronology. ', '中年代学。')
FR = ('Hittite reigns after Freu (2007), as in enwiki\'s "List of Hittite kings". ', '赫梯诸王年代依弗勒（2007年），同英文维基“赫梯国王列表”。')

# ------------------------------------------------------------------ sources (independent sources read through search extracts, 2026-11-17)
for args in [
        (BHI, 'Encyclopaedia Britannica, "Anatolia: The rise and fall of the Hittites" (read through a search extract)', 'https://www.britannica.com/place/Anatolia/The-rise-and-fall-of-the-Hittites', DATE,
         'Read through a search extract: quotes the Telipinu proclamation ("Formerly Labarnas was Great King ... Afterward Hattusilis became King").'),
        (BMI, 'Encyclopaedia Britannica, "Mitanni" (read through a search extract)', 'https://www.britannica.com/place/Mitanni', DATE,
         'Read through a search extract: Mitanni flourished from about 1500 to about 1360 BCE; Saustatar looted the Assyrian palace in Ashur; the last independent king was Tushratta; after his assassination Mattiwaza, aided by Suppiluliumas, made Mitanni part of the Hittite empire, called Hanigalbat; Adad-nirari I and Shalmaneser I captured it and made the land east of the Euphrates an Assyrian province.'),
        (BAR, 'Encyclopaedia Britannica, "Arzawa" (read through a search extract)', 'https://www.britannica.com/place/Arzawa', DATE,
         'Read through a search extract: Arzawa, western Anatolia (key people Labarnas I, Mursilis II), was reconquered by the Hittite Mursilis II.'),
        (TRA, 'A. Trameri, Kizzuwatna: History of Cilicia in the Middle and Late Bronze Age (Brill 2024), contents (read through a search extract)', 'https://ce.visuallibrary.net/ubpb/download/pdf/1315462', DATE,
         'Read through a search extract of the contents: "The Age of Kizzuwatna (late 16th – late 15th c.)", "The Seal of Ispudahsu, Great King", "Kizzuwatna, a Great Kingdom?", "Kizzuwatna and Mittani", "A Silent Demise: Kizzuwatna and the Hittite New Kingdom in the late 15th to mid-14th c.".'),
        (KZB, 'Paper on the Hatti–Kizzuwatna frontier, core.ac.uk PDF 96773876 (read through a search extract)', 'https://core.ac.uk/download/96773876.pdf', DATE,
         'Read through a search extract: Kizzuwatna had only been annexed to the Hittite power-sphere since the reign of Tudhaliya I in the mid 15th century BC, as outlined in the treaty with Sunassura; treaties of Paddatissu (CTH 26) and of Idrimi with Pilliya (AlT 3).'),
        (ALB, 'Biblical Archaeology Society library, article on Alashiya (library.biblicalarchaeology.org ?p=69778; read through a search extract)', 'https://library.biblicalarchaeology.org/?p=69778', DATE,
         'Read through a search extract: letters from the Alashiyan king Kushmeshusha found at Ugarit; petrographic analyses place the clay of the Amarna letters from Alashiya on Cyprus; Suppiluliuma II defeated ships of Alashiya at sea.'),
        (TQA, 'University of Tübingen, Institut für die Kulturen des Alten Orients, Qatna excavation project page (read through a search extract)', 'https://uni-tuebingen.de/fakultaeten/philosophische-fakultaet/fachbereiche/altertums-und-kunstwissenschaften/ianes/forschung/vorderasiatische-archaeologie/projekte/grabungsprojekt-qatna.html', DATE,
         'Read through a search extract: the royal palace was built in a time of powerful rulers, Išḫi-Addu (c. 1750–1730 BC) and Amut-pi\'el of Qatna (c. 1720–1700 BC) (a lower chronology than the middle chronology used here).'),
        (HFA, 'History Files, "Alep / Aleppo / Yamkhad" (after the Columbia Encyclopaedia and the Britannica Concise Encyclopaedia; read through a search extract)', 'https://www.historyfiles.co.uk/KingListsMiddEast/SyriaAlep.htm', DATE,
         'Read through a search extract: the city-state expanded into the kingdom of Yamkhad centred on Alep, with Qatna as its stubborn rival; Yarim-Lim I c. 1780–1765.'),
        (KUZ, 'R. Kuzuoğlu, "Two cuneiform texts found in Acemhöyük from the Old Assyrian period", Belleten 80/289 (2016) (read through a search extract)', 'https://belleten.gov.tr/tam-metin-pdf/286/eng', DATE,
         'Read through a search extract: Acemhöyük (Burušhaddum) in the Assyrian Trading Colonies Period, four building layers in the first quarter of the 2nd millennium BC; Old Assyrian texts and bullae from the site.'),
        (BAN, 'Article on Anitta and the Old Hittite kingdom, Banber Orient (banberorient.sci.am; read through a search extract)', 'https://banberorient.sci.am/index.php/bios/article/download/46/18', DATE,
         'Read through a search extract: Pithana, king of Kussar, conquered Kanesh (Nesa); his son Anitta (second half of the 18th century BC) conquered Zalpuwa, Purushanda, Salatiwara and Hattusa; a dagger from Kanesh reads "Palace of Anitta, the king"; the unified state of Kanesh-Kussar.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.qatna', 'Qatna', '卡特纳', 'Tell el-Mishrife', '米什里费丘', 'SYR', '34.835', '36.866', 'Q630734',
         'Royal city of the kingdom of Qatna on the Orontes plain north-east of Homs', '霍姆斯东北奥龙特斯平原上卡特纳王国之王城'),
        ('place.kanesh', 'Kanesh', '卡内什', 'Kültepe', '屈尔泰佩', 'TUR', '38.85', '35.633', 'Q538605',
         'Kanesh (Neša), seat of the Assyrian kārum and Anitta\'s capital', '卡内什（内沙），亚述商站所在与阿尼塔之都'),
        ('place.kussara', 'Kussara', '库萨拉', 'Unlocated, south-east of Kanesh', '未定位，在卡内什东南', 'TUR', '', '', '',
         'Seat of Pithana\'s house and the ancestral city of the Hittite kings; the site has not been found', '皮坦纳家族之驻地与赫梯诸王之故城；遗址未发现'),
        ('place.purushanda', 'Purushanda', '普鲁山达', 'Unlocated; probably Acemhöyük', '未定位；或为阿杰姆丘', 'TUR', '', '', '',
         'Purušhaddum of the Old Assyrian texts, seat of the "great ruler"; most scholars place it at Acemhöyük', '古亚述文献之普鲁什哈杜姆，“大统治者”之驻地；多数学者定于阿杰姆丘'),
        ('place.kummanni', 'Kummanni', '库曼尼', 'Unlocated, in the highlands of Cilicia', '未定位，在奇里乞亚高地', 'TUR', '', '', '',
         'Chief city of Kizzuwatna, a cult centre of Hebat and Teshub', '基祖瓦特纳之首要城市，赫巴特与特舒卜之祭祀中心'),
        ('place.tarhuntassa', 'Tarhuntassa', '塔尔浑塔沙', 'Unlocated, in southern Anatolia', '未定位，在安纳托利亚南部', 'TUR', '', '', '',
         'Muwatalli II\'s capital (c. 1285–1272 BCE), later an appanage kingdom', '穆瓦塔里二世之都（约前1285—前1272年），后为封国')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.hattusa', '40.02', '34.615', 'Q181007'), ('place.halab', '36.2', '37.16', ''), ('place.apasa', '37.941', '27.342', '')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates (and QID where the place has its own item) from the English Wikipedia API (S187)')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(YAM, enwiki='Yamhad', wikidata='Q617218', source=W)
d.set_polity(ARZ, enwiki='Arzawa', wikidata='Q649262', source=W + ';' + BAR)
d.set_polity(HIT, enwiki='Hittites', wikidata='Q5406', source=W + ';' + CLIO, **({} if A2 else {'founder_en': 'Pithana', 'founder_zh': '皮坦纳'}))
d.set_polity(MIT, enwiki='Mitanni', wikidata='Q178665', source=W + ';' + CLIO)
for pid, typ, en, zh, nen, nzh in [
        (YAM, 'alternative', 'Halab', '哈拉卜', 'The kingdom named after its capital (Aleppo); the name Yamhad fell out of use after Mursili I', '以都城（阿勒颇）为名；穆尔西里一世之后亚姆哈德之名不再使用'),
        (HIT, 'alternative', 'Hatti', '哈梯', 'The land of Hatti, the kingdom\'s own name in its texts', '“哈梯之地”，王国文献中之自称'),
        (MIT, 'alternative', 'Hanigalbat', '哈尼加尔巴特', 'The Assyrian name of the kingdom, used for its remnant after c. 1330 BCE', '亚述人对该王国之称，约前1330年后用以称其残余'),
        (MIT, 'alternative', 'Naharin', '纳哈林', 'The Egyptian and West Semitic name ("land of the rivers")', '埃及与西闪米特语之称（“河流之地”）'),
        (MIT, 'alternative', 'Hurri', '胡里', '"The land of the Hurrians" in Hittite texts', '赫梯文献中之“胡里安人之地”')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. adds (S184 C027, C031, C033, C037, C041; R2 a; D1, D2, D4, D5)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
GK = ('R2 a (standards v1.51 I6: the great kings pass F2(a)): ', 'R2 a（标准v1.51 I6：诸“大王”依F2(a)通过）：')
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# --- Purushanda (C027; D1)
PUR = None
if A1:
    PUR = add('purushanda', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Purushanda', 'name_zh': '普鲁山达', 'enwiki': 'Purushanda', 'wikidata': 'Q908494'},
              [SP(-1880, -1730, 'enwiki;' + KUZ + ';' + BAN,
                  'S184 C027. ' + GK[0] + 'the ruler of Purushanda is the only "great ruler" (rubā\'um rabi\'um) of the Old Assyrian Kanesh texts, the other rulers being "rulers". The kingdom of Purušhaddum on the central Anatolian plateau, probably at Acemhöyük, with access to the Taurus silver and the Cilician Gates. Starts c. 1880 BCE, its first record in the Kanesh texts (S187 D1 a: a kingdom recorded before its first named ruler starts at its first contemporary record; no ruler of Purushanda is named in any source). Ends c. 1730 BCE when its king submitted to Anitta of Kussara, gave him an iron throne and sceptre and was taken to Kanesh to sit at his right hand (the Anitta text); later the Hittite kings set their sons over its lands (the Telipinu proclamation). ' + MC[0] + T_A[0] + 'first contemporary record c. 1880 (the Old Assyrian texts of Kanesh and the bullae of Acemhöyük).',
                  'S184 C027。' + GK[1] + '古亚述卡内什文献中唯普鲁山达之统治者称“大统治者”（rubā\'um rabi\'um），余者仅称“统治者”。安纳托利亚中部高原之普鲁什哈杜姆王国，或在阿杰姆丘，控托罗斯山之银与奇里乞亚门。约前1880年为始，即其首见于卡内什文献（S187 D1 a：首位具名统治者之前已有记载之王国，以最早同时代记载为始；普鲁山达之统治者无一见名于史料）。约前1730年止：其王降于库萨拉之阿尼塔，献铁王座与铁权杖，被带至卡内什坐于其右（阿尼塔文献）；其后赫梯诸王以诸子统其地（铁利皮努诏令）。' + MC[1] + T_A[1] + '最早同时代记载约为前1880年（卡内什古亚述文献与阿杰姆丘之封泥）。', cert='disputed')],
              [P(-1880, -1730, 'The great ruler of Purushaddum', '普鲁什哈杜姆之大统治者',
                 'Long phase: no ruler is named and no datable turning point is recorded. The whole polity: from its first record in the Kanesh texts (c. 1880 BCE), the palace of Acemhöyük with its seal impressions from Mari, Carchemish and Assur, until its king submitted to Anitta (c. 1730 BCE).',
                 '长阶段：无统治者见名，亦无可考年代之转折。政权全期：自首见于卡内什文献（约前1880年）起，阿杰姆丘王宫及其所藏马里、卡尔凯美什与亚述之印痕，至其王降于阿尼塔（约前1730年）止。')],
              'enwiki;' + KUZ, TAG[0] + 'S184 C027 added (R2 a; D1 a)')

# --- Kussara, Pithana and Anitta (C033; D2)
KUS_EN = ('The kingdom of Kussara under Pithana and his son Anitta. Starts c. 1750 BCE when Pithana, king of Kussara, took Kanesh (Neša) by night after the reign of Warshama; Anitta put down a revolt of Neša, made it his capital, defeated Huzziya of Zalpuwa and Piyusti of Hatti, destroyed Hattusa and cursed its site, received the submission of the great ruler of Purushanda and called himself "great king" (the Anitta text, the oldest text in Hittite; a dagger from Kültepe inscribed "palace of Anitta, the king"). ')
KUS_ZH = ('皮坦纳及其子阿尼塔治下之库萨拉王国。约前1750年为始：瓦尔沙马在位之后，库萨拉王皮坦纳夜取卡内什（内沙）；阿尼塔平内沙之叛，以之为都，败扎尔普瓦之胡兹亚与哈梯之皮尤斯提，毁哈图沙并诅咒其地，受普鲁山达大统治者之降，自称“大王”（阿尼塔文献，最古之赫梯语文献；屈尔泰佩出土铭“阿尼塔王之宫”之匕首）。')
KUS = None
if A2:
    KUS = add('kussara', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kussara', 'name_zh': '库萨拉', 'enwiki': 'Kussara', 'wikidata': 'Q372292',
                          'founder_en': 'Pithana', 'founder_zh': '皮坦纳'},
              [SP(-1750, -1720, 'enwiki;' + BAN,
                  'S184 C033. ' + GK[0] + 'Anitta took the title great king. ' + KUS_EN + 'Ends c. 1720 BCE, after Anitta: Kanesh then passed to Zuzzu, "great king of Alahzina", and the end of the kārum (level Ib) followed; Anitta\'s line is not linked to the later Hittite kings, whose founder Labarna (c. 1650) came from Kussara (S187 D2 a: two polities, more than 25 years apart). ' + MC[0] + T_A[0] + 'first contemporary record c. 1750 (Kanesh texts naming Pithana and Anitta; Anitta\'s dagger).',
                  'S184 C033。' + GK[1] + '阿尼塔称大王。' + KUS_ZH + '约前1720年止：阿尼塔之后，卡内什归“阿拉赫兹纳大王”祖祖，商站（Ib层）随即终结；阿尼塔一系与此后之赫梯诸王无可考之联系，赫梯开国者拉巴尔纳（约前1650年）出自库萨拉（S187 D2 a：两政权，相隔逾25年）。' + MC[1] + T_A[1] + '最早同时代记载约为前1750年（卡内什文献载皮坦纳与阿尼塔；阿尼塔之匕首）。', cert='disputed')],
              [P(-1750, -1720, 'Pithana and Anitta', '皮坦纳与阿尼塔',
                 'The whole polity: from Pithana\'s capture of Kanesh (c. 1750 BCE), Anitta\'s conquests of Zalpuwa, Hattusa and Purushanda and his great kingship, until Kanesh passed to Zuzzu of Alahzina (c. 1720 BCE).',
                 '政权全期：自皮坦纳取卡内什（约前1750年）起，阿尼塔征服扎尔普瓦、哈图沙与普鲁山达，称大王，至卡内什归阿拉赫兹纳之祖祖（约前1720年）止。')],
              'enwiki;' + BAN, TAG[0] + 'S184 C033 added (R2 a; D2 a)')
KUN = KUS if A2 else HIT   # the polity that holds Pithana and Anitta

# --- Qatna (C031; D5)
QE = -1650 if A5 else -1750
QAT = add('qatna', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Qatna', 'name_zh': '卡特纳', 'enwiki': 'Qatna', 'wikidata': 'Q630734',
                    'founder_en': 'Amut-pi\'el I', 'founder_zh': '阿穆特-皮埃勒一世'},
          [SP(-1810, QE, 'enwiki;' + TQA,
              'S184 C031. ' + GK[0] + 'Amut-pi\'el of Qatna is one of the five great kings of the Mari letter. The Amorite kingdom of Qatna on the Orontes plain. Starts c. 1810 BCE with Amut-pi\'el I, its first known king (a tablet from Tuttul of Yahdun-Lim\'s early reign); under Ishi-Addu (c. 1783–1772), Shamshi-Adad\'s ally, it reached from the upper Orontes to Qadesh and Palmyra, with Hazor and the kingdoms of Amurru as vassals; Amut-pi\'el II (c. 1772–1762) yielded to Yamhad\'s supremacy in form. ' + (
                  'Ends c. 1650 BCE, when Yarim-Lim III of Yamhad defeated Qatna and imposed his hegemony; no king of Qatna is named between Amut-pi\'el II and the Late Bronze Age (S187 D5 a). Qatna\'s Late Bronze kings (Naplimma to Akizzi, c. 1450–1340), vassals of Mitanni, Egypt and Hatti, are recorded with the Levantine kingdoms (filter). ' if A5 else
                  'Ends c. 1750 BCE with Amut-pi\'el II, the last named king of the Middle Bronze Age (S187 D5 b); the unrecorded later kingdom to Yarim-Lim III\'s victory (c. 1650) is recorded as deferred, and the Late Bronze kings (Naplimma to Akizzi), vassals of Mitanni, Egypt and Hatti, with the Levantine kingdoms (filter). ') + MC[0] + 'The Tübingen project dates Išḫi-Addu and Amut-pi\'el about 30 years later (a lower chronology). ' + T_A[0] + 'first contemporary record c. 1810 (a tablet from Tuttul) and the Mari letters.',
              'S184 C031。' + GK[1] + '卡特纳之阿穆特-皮埃勒为马里书信所列五大王之一。奥龙特斯平原之亚摩利人卡特纳王国。约前1810年为始，以其首位已知之王阿穆特-皮埃勒一世为首（亚赫敦-利姆在位初年之图图勒泥板）；沙姆希-阿达德之盟友伊什希-阿杜（约前1783—前1772年）时，其地自奥龙特斯河上游至卡迭石与帕尔米拉，以夏琐与阿穆鲁诸王国为附庸；阿穆特-皮埃勒二世（约前1772—前1762年）名义上承认亚姆哈德之优势。' + (
                  '约前1650年止：亚姆哈德之亚里姆-利姆三世败卡特纳，加以霸权；阿穆特-皮埃勒二世之后至晚期青铜时代无卡特纳王见名（S187 D5 a）。卡特纳晚期青铜时代诸王（纳普利马至阿基齐，约前1450—前1340年）为米坦尼、埃及与赫梯之附庸，列入黎凡特诸王国之记录（filter）。' if A5 else
                  '约前1750年止，以中期青铜时代末位具名之王阿穆特-皮埃勒二世为终（S187 D5 b）；其后无记载之王国至亚里姆-利姆三世得胜（约前1650年）列为暂缓，晚期青铜时代诸王（纳普利马至阿基齐）为米坦尼、埃及与赫梯之附庸，列入黎凡特诸王国之记录（filter）。') + MC[1] + '蒂宾根项目将伊什希-阿杜与阿穆特-皮埃勒定于约晚30年（较低年代学）。' + T_A[1] + '最早同时代记载约为前1810年（图图勒泥板）及马里书信。', cert='disputed')],
          [P(-1810, -1772, 'Amut-pi\'el I and Ishi-Addu', '阿穆特-皮埃勒一世与伊什希-阿杜',
             'From Amut-pi\'el I (c. 1810 BCE): the alliance with Mari against Yamhad, Ishi-Addu\'s kingdom from the Orontes to Palmyra with Hazor and Amurru as vassals, and Shamshi-Adad\'s troops at Qadesh, until Amut-pi\'el II (c. 1772 BCE).',
             '自阿穆特-皮埃勒一世（约前1810年）起：与马里结盟以抗亚姆哈德，伊什希-阿杜之王国自奥龙特斯河至帕尔米拉，以夏琐与阿穆鲁为附庸，沙姆希-阿达德之兵驻卡迭石，至阿穆特-皮埃勒二世（约前1772年）止。'),
           P(-1772, QE, 'Amut-pi\'el II and the later kingdom' if A5 else 'Reign of Amut-pi\'el II', '阿穆特-皮埃勒二世与其后之王国' if A5 else '阿穆特-皮埃勒二世在位时期',
             'From Amut-pi\'el II (c. 1772 BCE): peace with Yamhad on its terms and the loss of the Palmyra trade, ' + ('then an unrecorded century, until Yarim-Lim III of Yamhad defeated Qatna (c. 1650 BCE).' if A5 else 'until his death (c. 1750 BCE).'),
             '自阿穆特-皮埃勒二世（约前1772年）起：依亚姆哈德之条件议和，失帕尔米拉商路，' + ('继以百年无载，至亚姆哈德之亚里姆-利姆三世败卡特纳（约前1650年）止。' if A5 else '至其卒（约前1750年）止。'))],
          'enwiki;' + TQA, TAG[0] + 'S184 C031 added (R2 a; D5 ' + SW['D5'] + ')')

# --- Kizzuwatna (C037; D4)
KE = -1450 if A4 else -1400
KIZ = add('kizzuwatna', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kizzuwatna', 'name_zh': '基祖瓦特纳', 'enwiki': 'Kizzuwatna', 'wikidata': 'Q1047069',
                         'founder_en': 'Isputahsu', 'founder_zh': '伊什普塔赫舒'},
          [SP(-1530, KE, 'enwiki;' + TRA + ';' + KZB,
              'S184 C037. ' + GK[0] + 'Isputahsu called himself great king on his seal. The kingdom of Kizzuwatna in Cilicia, with Kummanni in the highlands as its chief city, known earlier as Adaniya. Starts c. 1530 BCE with Isputahsu, son of Pariyawatri, who made a treaty with the Hittite king Telipinu; Eheya, Paddatissu and Pilliya treated with the Hittite kings (Pilliya a parity treaty with Zidanta II) and Pilliya also with Idrimi of Alalakh, a subject of Mitanni, as Kizzuwatna turned to Mitanni. ' + (
                  'Ends c. 1450 BCE, when Sunassura\'s treaty with Tudhaliya I took Kizzuwatna out of Mitanni\'s sphere and bound its wars and foreign relations to Hatti (V3; S187 D4 a); Hittite princes later held it as priests (Kantuzili, Telipinu). ' if A4 else
                  'Ends c. 1400 BCE, when the Hittite kings annexed Kizzuwatna and set Hittite princes over it as priests (Kantuzili, Telipinu); Sunassura\'s treaty with Tudhaliya I (c. 1450) is read as a privileged treaty (S187 D4 b). ') + MC[0] + FR[0] + T_A[0] + 'first contemporary record c. 1530 (Isputahsu\'s seal on a cretula from Tarsus and his treaty with Telipinu).',
              'S184 C037。' + GK[1] + '伊什普塔赫舒于其印章自称大王。奇里乞亚之基祖瓦特纳王国，以高地之库曼尼为首要城市，旧称阿达尼亚。约前1530年为始，以帕里亚瓦特里之子伊什普塔赫舒为首，其与赫梯王铁利皮努立约；埃赫亚、帕达提苏与皮利亚与赫梯诸王立约（皮利亚与兹丹塔二世立对等之约），皮利亚亦与米坦尼之臣阿拉拉赫王伊德里米立约，基祖瓦特纳转向米坦尼。' + (
                  '约前1450年止：苏纳苏拉与图达利亚一世之约使基祖瓦特纳脱离米坦尼之势力，其战事与对外关系受赫梯约束（V3；S187 D4 a）；后由赫梯王子以祭司身份治之（坎图兹利、铁利皮努）。' if A4 else
                  '约前1400年止：赫梯诸王吞并基祖瓦特纳，以赫梯王子为其祭司（坎图兹利、铁利皮努）；苏纳苏拉与图达利亚一世之约（约前1450年）视为优待之约（S187 D4 b）。') + MC[1] + FR[1] + T_A[1] + '最早同时代记载约为前1530年（塔尔苏斯封泥上伊什普塔赫舒之印及其与铁利皮努之约）。', cert='disputed')],
          [P(-1530, -1485, 'Isputahsu to Paddatissu', '伊什普塔赫舒至帕达提苏',
             'From Isputahsu (c. 1530 BCE): the great king\'s seal, treaties with Telipinu and his successors, Eheya and Paddatissu between Hatti and the rising Mitanni, until Pilliya (c. 1485 BCE).',
             '自伊什普塔赫舒（约前1530年）起：大王之印，与铁利皮努及其后继者立约，埃赫亚与帕达提苏处于赫梯与新兴之米坦尼之间，至皮利亚（约前1485年）止。'),
           P(-1485, KE, 'Pilliya and Sunassura', '皮利亚与苏纳苏拉',
             'From Pilliya (c. 1485 BCE): the parity treaty with Zidanta II and the treaty with Idrimi of Alalakh under Mitanni, then Sunassura, ' + ('until his treaty with Tudhaliya I bound Kizzuwatna to Hatti (c. 1450 BCE).' if A4 else 'his treaty with Tudhaliya I, until the Hittite annexation (c. 1400 BCE).'),
             '自皮利亚（约前1485年）起：与兹丹塔二世立对等之约，与米坦尼治下之阿拉拉赫王伊德里米立约，继以苏纳苏拉，' + ('至其与图达利亚一世之约使基祖瓦特纳附于赫梯（约前1450年）止。' if A4 else '其与图达利亚一世立约，至赫梯吞并（约前1400年）止。'))],
          'enwiki;' + TRA + ';' + KZB, TAG[0] + 'S184 C037 added (R2 a; D4 ' + SW['D4'] + ')')

# --- Alashiya (C041)
ALA = add('alashiya', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Alashiya', 'name_zh': '阿拉西亚', 'enwiki': 'Alashiya', 'wikidata': 'Q1760729'},
          [SP(-1400, -1180, 'enwiki;' + ALB,
              'S184 C041. ' + GK[0] + 'the king of Alashiya writes to Pharaoh as a brother in the Amarna letters (EA 33–40), a great king of the Amarna correspondence. The Late Bronze Age kingdom of Cyprus, the great copper supplier of the eastern Mediterranean; petrography places its letters on Cyprus (the Troodos clays; Kalavasos or Alassa), but whether it ruled the whole island and where its capital lay (Enkomi, Kalavasos, Alassa) is unknown. Starts c. 1400 BCE with its first record as a land with its own ruler (the Indictment of Madduwatta, under Arnuwanda I); the Amarna king (unnamed) exchanged copper for silver with Amenhotep III and Akhenaten, and later kings corresponded with Ugarit (Kushmeshusha, 13th century). Tudhaliya IV seized its king and made it tributary (c. 1220) and Suppiluliuma II fought its ships three times at sea; the kingdom continued to write to Ugarit to the eve of the collapse. Ends c. 1180 BCE with the Late Bronze Age collapse (no later record of a king). ' + MC[0] + T_A[0] + 'first contemporary record c. 1400 (the Indictment of Madduwatta) and the Amarna letters.',
              'S184 C041。' + GK[1] + '阿拉西亚王于阿马尔纳书信（EA 33—40）中以兄弟称法老，为阿马尔纳通信中之大王。晚期青铜时代之塞浦路斯王国，东地中海之大铜供应者；岩相分析定其书信之泥土出自塞浦路斯（特罗多斯黏土；卡拉瓦索斯或阿拉萨），然其是否统辖全岛、都于何处（恩科米、卡拉瓦索斯、阿拉萨）皆不明。约前1400年为始，即首见为有其统治者之地（阿努万达一世时之《马杜瓦塔起诉书》）；阿马尔纳时代之王（佚名）与阿蒙霍特普三世及埃赫那吞以铜易银，后来诸王与乌加里特通信（库什梅舒沙，前13世纪）。图达利亚四世擒其王，令其纳贡（约前1220年），苏庇路里乌玛二世三度与其舰队海战；该国直至崩溃前夕仍与乌加里特通信。约前1180年止：晚期青铜时代崩溃（此后无王之记载）。' + MC[1] + T_A[1] + '最早同时代记载约为前1400年（《马杜瓦塔起诉书》）及阿马尔纳书信。', cert='disputed')],
          [P(-1400, -1220, 'The copper kingdom of the Amarna age', '阿马尔纳时代之铜之王国',
             'Long phase: the kingdom\'s rulers are unnamed until the 13th century and no datable turning point is recorded. From its first record (c. 1400 BCE): Madduwatta\'s raids, the Amarna letters on copper and silver and the Lukka raiders, until Tudhaliya IV seized its king (c. 1220 BCE).',
             '长阶段：13世纪以前诸王佚名，无可考年代之转折。自首见记载（约前1400年）起：马杜瓦塔之侵掠，阿马尔纳书信所载铜银往来与卢卡海盗，至图达利亚四世擒其王（约前1220年）止。'),
           P(-1220, -1180, 'Hittite wars and the last records', '赫梯之战与末期记载',
             'From Tudhaliya IV\'s seizure of its king (c. 1220 BCE): tribute to Hatti, Suppiluliuma II\'s three sea battles, King Kushmeshusha\'s letters to Ugarit and the raids of the Sea Peoples, until the collapse (c. 1180 BCE).',
             '自图达利亚四世擒其王（约前1220年）起：向赫梯纳贡，苏庇路里乌玛二世三度海战，库什梅舒沙王致乌加里特之书信与海上民族之侵掠，至崩溃（约前1180年）止。')],
          'enwiki;' + ALB, TAG[0] + 'S184 C041 added (R2 a)')

NEW = ([PUR] if A1 else []) + ([KUS] if A2 else []) + [QAT, KIZ, ALA]
LEG = [YAM, ARZ, HIT, MIT]
for pid, typ, en, zh, nen, nzh in ([(PUR, 'alternative', 'Purushhattum', '普鲁什哈图姆', 'Purušhaddum, the Old Assyrian form of the name', '古亚述文献之名称形式')] if A1 else []) + (
        [(KUS, 'alternative', 'Kanesh (Neša)', '卡内什（内沙）', 'Anitta\'s capital, after which the Hittites called their language nešili', '阿尼塔之都，赫梯人据以称其语言为“内沙语”')] if A2 else []) + [
        (KIZ, 'alternative', 'Adaniya', '阿达尼亚', 'The earlier name in the Telipinu proclamation', '铁利皮努诏令中之旧称'),
        (ALA, 'alternative', 'Alasiya', '阿拉西亚', 'Alternative spelling', '异写')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Yamhad (end moved to c. 1524)
SPN(YAM, 1, 'enwiki;' + HFA,
    'the Amorite kingdom of Yamhad, centred on Halab (Aleppo). Starts c. 1810 BCE with Sumu-Epuh, first attested as ruler of the land of Yamhad on a seal from Mari; his son Yarim-Lim I (c. 1780–1764) made it the greatest kingdom of Syria, with twenty kings following him (the Mari letter), and his successors were great kings with Alalakh as an appanage of the house. Hattusili I\'s wars reduced it and Mursili I took Halab (c. 1600); after Mursili\'s death Sarra-El restored the kingdom as king of Halab with Alalakh. Ends c. 1524 BCE, when Ilim-Ilimma I was killed in a revolt raised by the king of Mitanni, who took Halab; his son Idrimi took Alalakh (c. 1517) as Mitanni\'s vassal (enwiki gives c. 1517 as the end in its infobox). ' + MC[0] + T_A[0] + 'first contemporary record c. 1810 (Sumu-Epuh\'s seal and the Mari letters).',
    '以哈拉卜（阿勒颇）为中心之亚摩利人亚姆哈德王国。约前1810年为始，以苏穆-埃普为首，马里出土印章首载其为亚姆哈德之地之统治者；其子亚里姆-利姆一世（约前1780—前1764年）使之为叙利亚最大之王国，有二十王追随（马里书信），其后继者皆为大王，以阿拉拉赫为王族封地。哈图西里一世之战削弱之，穆尔西里一世取哈拉卜（约前1600年）；穆尔西里卒后萨拉-埃勒以哈拉卜王之号复国，兼领阿拉拉赫。约前1524年止：伊利姆-伊利马一世死于米坦尼王所策动之叛乱，米坦尼取哈拉卜；其子伊德里米取阿拉拉赫（约前1517年），为米坦尼之附庸（英文维基信息框以约前1517年为终）。' + MC[1] + T_A[1] + '最早同时代记载约为前1810年（苏穆-埃普之印与马里书信）。',
    certainty='disputed', start_precision='circa', end_precision='circa', end=-1524)
rp(YAM, [P(-1810, -1780, 'Sumu-Epuh', '苏穆-埃普',
           'From Sumu-Epuh (c. 1810 BCE): the kingdom of Halab, Alalakh and Tuba against Yahdun-Lim of Mari, Qatna and Shamshi-Adad\'s Upper Mesopotamia, until his death in war (c. 1780 BCE).',
           '自苏穆-埃普（约前1810年）起：哈拉卜、阿拉拉赫与图巴之王国，与马里之亚赫敦-利姆、卡特纳及沙姆希-阿达德之上美索不达米亚相抗，至其战死（约前1780年）止。'),
         P(-1780, -1720, 'The great kingdom of Yarim-Lim I', '亚里姆-利姆一世之大王国',
           'From Yarim-Lim I (c. 1780 BCE): Zimri-Lim restored at Mari, twenty kings following Halab, Hammurabi I\'s hold on Carchemish and the Khabur, and Abba-El I\'s appanage at Alalakh, until Yarim-Lim II (c. 1720 BCE).',
           '自亚里姆-利姆一世（约前1780年）起：扶齐姆里-利姆复位于马里，二十王追随哈拉卜，汉谟拉比一世控卡尔凯美什与哈布尔河，阿巴-埃勒一世封阿拉拉赫，至亚里姆-利姆二世（约前1720年）止。'),
         P(-1720, -1625, 'The later great kings', '后期诸大王',
           'From Yarim-Lim II (c. 1720 BCE): poorly recorded great kings, wars with the Hurrian principalities, Yarim-Lim III\'s victory over Qatna and Alalakh\'s drift to independence, until Hammurabi III (c. 1625 BCE).',
           '自亚里姆-利姆二世（约前1720年）起：记载甚少之诸大王，与胡里安诸公国交战，亚里姆-利姆三世胜卡特纳，阿拉拉赫渐成独立，至汉谟拉比三世（约前1625年）止。'),
         P(-1625, -1600, 'Hammurabi III and the Hittite wars', '汉谟拉比三世与赫梯之战',
           'From Hammurabi III (c. 1625 BCE): Hattusili I\'s campaigns against Halab\'s allies and his failed siege, the king no longer a great king, until Mursili I took Halab (c. 1600 BCE).',
           '自汉谟拉比三世（约前1625年）起：哈图西里一世攻哈拉卜之盟国而围城不克，王不复称大王，至穆尔西里一世取哈拉卜（约前1600年）止。'),
         P(-1600, -1524, 'Kings of Halab', '哈拉卜诸王',
           'From the Hittite capture of Halab (c. 1600 BCE): the city rebuilt after Mursili\'s death, Sarra-El, Abba-El II and Ilim-Ilimma I ruling Halab and Alalakh, until Mitanni took Halab (c. 1524 BCE).',
           '自赫梯取哈拉卜（约前1600年）起：穆尔西里卒后重建，萨拉-埃勒、阿巴-埃勒二世与伊利姆-伊利马一世统治哈拉卜与阿拉拉赫，至米坦尼取哈拉卜（约前1524年）止。')], src='enwiki;' + HFA)

# Arzawa (D1: start c. 1620 or c. 1400)
AS = -1620 if A1 else -1400
SPN(ARZ, 1, 'enwiki;' + BAR,
    'Arzawa Minor, the chief kingdom of the Arzawa lands of western Anatolia, with Apasa (Ephesus) as its capital. ' + (
        'Starts c. 1620 BCE, its first record (Hattusili I raided Arzawiya; S187 D1 a: a kingdom recorded before its first named ruler starts at its first contemporary record); it joined the rising against Ammuna (c. 1560). Kupanta-Kurunta (fl. c. 1400) is its first named king. ' if A1 else
        'Starts c. 1400 BCE with Kupanta-Kurunta, its first named king (S187 D1 b). Nominal start: c. 1620 BCE (Hattusili I raided Arzawiya, the first record of the kingdom). ') +
    'Kupanta-Kurunta fought Madduwatta and kept his land against the Hittites; under Tarhuntaradu (fl. c. 1370) Arzawa overran the Hittite Lower Land and Amenhotep III wrote to him as a great king (EA 31–32). Ends c. 1316 BCE, when Mursili II took Apasa and Uhha-Ziti fled to the islands of Ahhiyawa; the Arzawa lands became Hittite vassal kingdoms (Mira, Seha, Hapalla: recorded S184). ' + MC[0] + FR[0] + T_A[0] + ('first contemporary record c. 1620 (Hattusili I\'s annals).' if A1 else 'first contemporary record c. 1400 (the Indictment of Madduwatta).'),
    '西安纳托利亚阿尔萨瓦诸地之首要王国“小阿尔萨瓦”，都阿帕沙（以弗所）。' + (
        '约前1620年为始，即其首见记载（哈图西里一世侵掠阿尔萨维亚；S187 D1 a：首位具名统治者之前已有记载之王国，以最早同时代记载为始）；其参与反阿穆纳之起事（约前1560年）。库潘塔-库伦塔（约前1400年在位）为首位具名之王。' if A1 else
        '约前1400年为始，以首位具名之王库潘塔-库伦塔为首（S187 D1 b）。名义起始：约前1620年（哈图西里一世侵掠阿尔萨维亚，王国首见记载）。') +
    '库潘塔-库伦塔与马杜瓦塔交战，保其国于赫梯；塔尔浑塔拉杜（约前1370年在位）时阿尔萨瓦席卷赫梯下地，阿蒙霍特普三世以大王称之（EA 31—32）。约前1316年止：穆尔西里二世取阿帕沙，乌哈-兹提逃往阿希亚瓦诸岛；阿尔萨瓦诸地成为赫梯附庸王国（米拉、塞哈、哈帕拉：S184已记录）。' + MC[1] + FR[1] + T_A[1] + ('最早同时代记载约为前1620年（哈图西里一世年代记）。' if A1 else '最早同时代记载约为前1400年（《马杜瓦塔起诉书》）。'),
    certainty='disputed', start=AS, start_precision='circa', end_precision='circa', end=-1316)
ARZ_P = ([P(-1620, -1400, 'Early Arzawa', '早期阿尔萨瓦',
            'Long phase: no ruler is named and no datable turning point is recorded. From the first record (c. 1620 BCE): Hattusili I\'s raid and the rising against Ammuna, until Kupanta-Kurunta (c. 1400 BCE).',
            '长阶段：无统治者见名，亦无可考年代之转折。自首见记载（约前1620年）起：哈图西里一世之侵掠与反阿穆纳之起事，至库潘塔-库伦塔（约前1400年）止。')] if A1 else []) + [
         P(-1400, -1370, 'Kupanta-Kurunta', '库潘塔-库伦塔',
           'From Kupanta-Kurunta (c. 1400 BCE): wars with Madduwatta and the Hittite general Pisheni, Arzawa kept against Tudhaliya II and Arnuwanda I, until Tarhuntaradu (c. 1370 BCE).',
           '自库潘塔-库伦塔（约前1400年）起：与马杜瓦塔及赫梯将军皮舍尼交战，于图达利亚二世与阿努万达一世之世保有阿尔萨瓦，至塔尔浑塔拉杜（约前1370年）止。'),
         P(-1370, -1316, 'Tarhuntaradu and Uhha-Ziti', '塔尔浑塔拉杜与乌哈-兹提',
           'From Tarhuntaradu (c. 1370 BCE): the invasion of the Hittite Lower Land, the marriage letters with Amenhotep III, Suppiluliuma I\'s counter-attacks and Uhha-Ziti\'s alliance with Ahhiyawa, until Mursili II took Apasa (c. 1316 BCE).',
           '自塔尔浑塔拉杜（约前1370年）起：侵入赫梯下地，与阿蒙霍特普三世通婚之书信，苏庇路里乌玛一世之反击，乌哈-兹提与阿希亚瓦结盟，至穆尔西里二世取阿帕沙（约前1316年）止。')]
rp(ARZ, ARZ_P, src='enwiki;' + BAR)

# Hittites (D2)
HIT_EN = ('the Hittite kingdom of Hatti, with Hattusa as its capital. ' + (
    'Starts c. 1650 BCE with Labarna I, the traditional founder named first in the Telipinu proclamation (his existence is disputed; Freu 1650–1625; Kuhrt and Bryce c. 1680–1650, after a Huzziya who may have been his father); Hattusili I, "man of Kussara", made Hattusa his capital and fought in Syria. ' if A2 else
    'Starts c. 1750 BCE with Pithana of Kussara (S187 D2 b: the Kussaran house is read as continuous from Pithana and Anitta to Labarna and Hattusili I, "man of Kussara"). ' + KUS_EN + 'The decades after Anitta are unrecorded; Labarna I (c. 1650) and Hattusili I made Hattusa the capital. ') +
    'Mursili I took Halab and sacked Babylon (1595); after the murders and decline of the Old Kingdom, Telipinu\'s edict fixed the succession. Tudhaliya I began the New Kingdom; Suppiluliuma I destroyed Mitanni and made Carchemish and Aleppo appanages, Mursili II conquered Arzawa, Muwatalli II fought Ramesses II at Kadesh (1274) and Hattusili III made peace with him (1259). Ends c. 1180 BCE, when Hattusa was abandoned under Suppiluliuma II in the Late Bronze Age collapse; the line continued at Carchemish (G06-B6). ')
HIT_ZH = ('以哈图沙为都之赫梯哈梯王国。' + (
    '约前1650年为始，以铁利皮努诏令所首列之传统开国者拉巴尔纳一世为首（其存在有争议；弗勒作前1650—前1625年；库尔特与布赖斯作约前1680—前1650年，之前有或为其父之胡兹亚）；“库萨拉人”哈图西里一世以哈图沙为都，用兵叙利亚。' if A2 else
    '约前1750年为始，以库萨拉之皮坦纳为首（S187 D2 b：库萨拉王室视为自皮坦纳与阿尼塔延续至拉巴尔纳与“库萨拉人”哈图西里一世）。' + KUS_ZH + '阿尼塔之后数十年无记载；拉巴尔纳一世（约前1650年）与哈图西里一世以哈图沙为都。') +
    '穆尔西里一世取哈拉卜，洗劫巴比伦（前1595年）；古王国经弑杀与衰落之后，铁利皮努诏令确定继承之法。图达利亚一世开新王国；苏庇路里乌玛一世灭米坦尼，以卡尔凯美什与阿勒颇为王族封国，穆尔西里二世征服阿尔萨瓦，穆瓦塔里二世与拉美西斯二世战于卡迭石（前1274年），哈图西里三世与之议和（前1259年）。约前1180年止：晚期青铜时代崩溃中，苏庇路里乌玛二世时弃哈图沙；其支系延续于卡尔凯美什（G06-B6）。')
SPN(HIT, 1, 'enwiki;' + BHI + ';' + CLIO, HIT_EN + MC[0] + FR[0] + T_A[0] + ('first contemporary record c. 1625 (Hattusili I\'s annals and edicts).' if A2 else 'first contemporary record c. 1750 (Kanesh texts naming Pithana and Anitta).'),
    HIT_ZH + MC[1] + FR[1] + T_A[1] + ('最早同时代记载约为前1625年（哈图西里一世之年代记与诏令）。' if A2 else '最早同时代记载约为前1750年（卡内什文献载皮坦纳与阿尼塔）。'),
    start=-1650 if A2 else -1750, start_precision='circa', end_precision='circa', certainty='probable' if A2 else 'disputed')
HIT_P = ([P(-1750, -1650, 'Kussara and Kanesh', '库萨拉与卡内什',
            'From Pithana\'s capture of Kanesh (c. 1750 BCE): Anitta\'s conquests and great kingship, then an unrecorded age of the Kussaran house, until Labarna I (c. 1650 BCE).',
            '自皮坦纳取卡内什（约前1750年）起：阿尼塔之征服与大王之号，继以库萨拉王室无记载之时期，至拉巴尔纳一世（约前1650年）止。')] if not A2 else []) + [
         P(-1650, -1530, 'The Old Kingdom', '古王国',
           'From Labarna I (c. 1650 BCE): Hattusili I\'s capital at Hattusa and his Syrian wars, Mursili I\'s capture of Halab and sack of Babylon, the murders and losses under Hantili I to Huzziya I, and Telipinu\'s edict, until Alluwamna (c. 1530 BCE).',
           '自拉巴尔纳一世（约前1650年）起：哈图西里一世都哈图沙并用兵叙利亚，穆尔西里一世取哈拉卜、洗劫巴比伦，汉提里一世至胡兹亚一世间之弑杀与失地，铁利皮努诏令，至阿卢万纳（约前1530年）止。'),
         P(-1530, -1465, 'The Middle Kingdom', '中王国',
           'From Alluwamna (c. 1530 BCE): weak kings between Kizzuwatna and Mitanni, the treaties of Zidanta II and Pilliya, until Tudhaliya I (c. 1465 BCE).',
           '自阿卢万纳（约前1530年）起：处于基祖瓦特纳与米坦尼之间之诸弱王，兹丹塔二世与皮利亚之约，至图达利亚一世（约前1465年）止。'),
         P(-1465, -1350, 'The early New Kingdom', '新王国前期',
           'From Tudhaliya I (c. 1465 BCE): the Assuwa war, Kizzuwatna bound by treaty, Arnuwanda I\'s Kaska wars, and the invasions from all sides under Tudhaliya III that burned Hattusa, until Suppiluliuma I (c. 1350 BCE).',
           '自图达利亚一世（约前1465年）起：阿苏瓦之战，以约束基祖瓦特纳，阿努万达一世之卡斯卡战争，图达利亚三世时四面受侵、哈图沙被焚，至苏庇路里乌玛一世（约前1350年）止。'),
         P(-1350, -1295, 'Suppiluliuma I and Mursili II', '苏庇路里乌玛一世与穆尔西里二世',
           'From Suppiluliuma I (c. 1350 BCE): the destruction of Mitanni, Syria held through Carchemish and Aleppo, Mursili II\'s conquest of Arzawa and his Kaska wars, until Muwatalli II (c. 1295 BCE).',
           '自苏庇路里乌玛一世（约前1350年）起：灭米坦尼，以卡尔凯美什与阿勒颇控叙利亚，穆尔西里二世征服阿尔萨瓦并与卡斯卡交战，至穆瓦塔里二世（约前1295年）止。'),
         P(-1295, -1215, 'Kadesh, the treaty and Nihriya', '卡迭石、和约与尼赫里亚',
           'From Muwatalli II (c. 1295 BCE): the capital at Tarhuntassa, the battle of Kadesh, Hattusili III\'s usurpation and peace with Egypt, Tudhaliya IV\'s defeat at Nihriya and his Yazılıkaya, until Arnuwanda III (c. 1215 BCE).',
           '自穆瓦塔里二世（约前1295年）起：迁都塔尔浑塔沙，卡迭石之战，哈图西里三世篡位并与埃及议和，图达利亚四世败于尼赫里亚并营亚泽勒卡亚，至阿努万达三世（约前1215年）止。'),
         P(-1215, -1180, 'The last kings', '末代诸王',
           'From Arnuwanda III (c. 1215 BCE): Suppiluliuma II\'s sea battles off Alashiya, famine and the Sea Peoples, until Hattusa was abandoned (c. 1180 BCE).',
           '自阿努万达三世（约前1215年）起：苏庇路里乌玛二世于阿拉西亚外海之海战，饥荒与海上民族，至弃哈图沙（约前1180年）止。')]
rp(HIT, HIT_P, src='enwiki;' + BHI + ';' + CLIO)

# Mitanni (D1 start, D3 end)
MS = -1595 if A1 else -1540
ME = -1330 if A3 else -1260
MIT_EN = ('the Hurrian kingdom of Mitanni (Hanigalbat, Naharin) in Upper Mesopotamia, with Washukanni as its capital. ' + (
    'Starts c. 1595 BCE, its first record: a Hittite text of Mursili I\'s time names a "king of the Hurrians" (S187 D1 a: a kingdom recorded before its first named ruler starts at its first contemporary record); Kirta (c. 1540), named as father of Shuttarna I on a seal, is the first known king. ' if A1 else
    'Starts c. 1540 BCE with Kirta, the first known king, named as father of Shuttarna I on a seal (S187 D1 b). Nominal start: c. 1595 BCE (a Hittite text of Mursili I\'s time names a "king of the Hurrians"). ') +
    'Parattarna I and Shaushtatar ruled from Kizzuwatna and Alalakh to Arrapha and took tribute from Assur; the kingdom fought Egypt for Syria until Artatama I made peace with Thutmose IV, and its princesses married Amenhotep III. Suppiluliuma I\'s wars broke it and Tushratta was murdered (c. 1335); Artatama II and Shuttarna III held Washukanni with Assyrian support. ')
MIT_ZH = ('上美索不达米亚之胡里安人米坦尼王国（哈尼加尔巴特、纳哈林），都瓦舒卡尼。' + (
    '约前1595年为始，即其首见记载：穆尔西里一世时之赫梯文献载“胡里安人之王”（S187 D1 a：首位具名统治者之前已有记载之王国，以最早同时代记载为始）；印章载为舒塔尔纳一世之父之基尔塔（约前1540年）为首位已知之王。' if A1 else
    '约前1540年为始，以首位已知之王基尔塔为首，印章载其为舒塔尔纳一世之父（S187 D1 b）。名义起始：约前1595年（穆尔西里一世时之赫梯文献载“胡里安人之王”）。') +
    '帕拉塔尔纳一世与绍什塔塔尔之疆域自基祖瓦特纳与阿拉拉赫至阿拉法，并向亚述城征贡；王国与埃及争叙利亚，至阿尔塔塔玛一世与图特摩斯四世议和，其公主嫁阿蒙霍特普三世。苏庇路里乌玛一世之战使之破碎，图什拉塔遇弑（约前1335年）；阿尔塔塔玛二世与舒塔尔纳三世得亚述之助据瓦舒卡尼。')
if A3:
    MIT_EN += ('Ends c. 1330 BCE, when Suppiluliuma I placed Tushratta\'s son Shattiwaza on the throne as his vassal by a treaty that gave Hatti his foreign relations (V3; S187 D3 a; Britannica: Tushratta the last independent king). Nominal end: c. 1260 BCE (Hanigalbat under Shattiwaza, Shattuara I, Wasashatta and Shattuara II, vassals of Hatti and then of Assyria, until Shalmaneser I made it an Assyrian province). ')
    MIT_ZH += ('约前1330年止：苏庇路里乌玛一世立图什拉塔之子沙提瓦扎为其附庸，条约以其对外关系归赫梯（V3；S187 D3 a；大英百科：图什拉塔为末位独立之王）。名义终止：约前1260年（沙提瓦扎、沙图阿拉一世、瓦萨沙塔与沙图阿拉二世治下之哈尼加尔巴特，先后为赫梯与亚述之附庸，至沙尔马那塞尔一世以之为亚述行省）。')
else:
    MIT_EN += ('Suppiluliuma I placed Tushratta\'s son Shattiwaza on the throne (c. 1330), a prince of the house (investiture) bound to Hatti by treaty; Shattuara I became Assyria\'s vassal under Adad-nirari I and rebelled, Wasashatta sought Hittite help and lost Taidu and Washukanni, and Shattuara II rose with Hittite and Ahlamu support (S187 D3 b: one span with vassal relations). Ends c. 1260 BCE, when Shalmaneser I defeated Shattuara II and made Hanigalbat an Assyrian province. ')
    MIT_ZH += ('苏庇路里乌玛一世立图什拉塔之子沙提瓦扎为王（约前1330年），为本家王子（册封），以约附于赫梯；沙图阿拉一世为阿达德-尼拉里一世之附庸而叛，瓦萨沙塔求赫梯之援，失泰杜与瓦舒卡尼，沙图阿拉二世得赫梯与阿赫拉穆之助起事（S187 D3 b：一段，以附庸关系记之）。约前1260年止：沙尔马那塞尔一世败沙图阿拉二世，以哈尼加尔巴特为亚述行省。')
SPN(MIT, 1, 'enwiki;' + BMI + ';' + CLIO, MIT_EN + MC[0] + T_A[0] + ('first contemporary record c. 1595 (a Hittite text of Mursili I\'s time).' if A1 else 'first contemporary record c. 1520 (Shuttarna I\'s seal at Alalakh naming Kirta).'),
    MIT_ZH + MC[1] + T_A[1] + ('最早同时代记载约为前1595年（穆尔西里一世时之赫梯文献）。' if A1 else '最早同时代记载约为前1520年（阿拉拉赫出土载基尔塔之舒塔尔纳一世印章）。'),
    start=MS, end=ME, start_precision='circa', end_precision='circa', certainty='disputed')
MIT_P = [P(MS, -1500, 'The rise of Mitanni', '米坦尼之兴起',
           ('From the first record of a king of the Hurrians (c. 1595 BCE): ' if A1 else 'From Kirta (c. 1540 BCE): ') + 'the Hurrian kingdom east of the Euphrates, Kirta and Shuttarna I, the Egyptian raids to Naharin under Thutmose I, until Parattarna I (c. 1500 BCE).',
           ('自胡里安人之王首见记载（约前1595年）起：' if A1 else '自基尔塔（约前1540年）起：') + '幼发拉底河以东之胡里安王国，基尔塔与舒塔尔纳一世，图特摩斯一世远征纳哈林，至帕拉塔尔纳一世（约前1500年）止。'),
         P(-1500, -1400, 'Parattarna I to Shaitarna', '帕拉塔尔纳一世至沙伊塔尔纳',
           'From Parattarna I (c. 1500 BCE): Halab, Alalakh and Kizzuwatna in the west, Arrapha in the east, the sack of Assur, and the wars with Thutmose III and Amenhotep II for Syria, until Artatama I (c. 1400 BCE).',
           '自帕拉塔尔纳一世（约前1500年）起：西有哈拉卜、阿拉拉赫与基祖瓦特纳，东有阿拉法，洗劫亚述城，与图特摩斯三世及阿蒙霍特普二世争叙利亚，至阿尔塔塔玛一世（约前1400年）止。'),
         P(-1400, -1358, 'Alliance with Egypt', '与埃及结盟',
           'From Artatama I (c. 1400 BCE): the treaty with Thutmose IV dividing Syria, Shuttarna II\'s daughter married to Amenhotep III, and Artashumara\'s murder, until Tushratta (c. 1358 BCE).',
           '自阿尔塔塔玛一世（约前1400年）起：与图特摩斯四世立约分叙利亚，舒塔尔纳二世嫁女于阿蒙霍特普三世，阿尔塔舒马拉遇弑，至图什拉塔（约前1358年）止。'),
         P(-1358, -1330, 'Tushratta and the fall', '图什拉塔与覆亡',
           'From Tushratta (c. 1358 BCE): the Amarna letters and the marriage of Tadukhipa, Suppiluliuma I\'s Syrian wars, Tushratta\'s murder and the rival kings with Assyrian support, until Shattiwaza (c. 1330 BCE).',
           '自图什拉塔（约前1358年）起：阿马尔纳书信与塔杜希帕之婚，苏庇路里乌玛一世之叙利亚战争，图什拉塔遇弑及得亚述支持之争立诸王，至沙提瓦扎（约前1330年）止。')] + ([] if A3 else [
         P(-1330, -1260, 'Hanigalbat', '哈尼加尔巴特',
           'From Shattiwaza (c. 1330 BCE): the remnant kingdom between Hatti and Assyria, Shattuara I\'s oath to Adad-nirari I, Wasashatta\'s revolt and the loss of Washukanni, until Shalmaneser I defeated Shattuara II (c. 1260 BCE).',
           '自沙提瓦扎（约前1330年）起：处于赫梯与亚述之间之残余王国，沙图阿拉一世向阿达德-尼拉里一世立誓，瓦萨沙塔之叛与瓦舒卡尼之失，至沙尔马那塞尔一世败沙图阿拉二世（约前1260年）止。')])
rp(MIT, MIT_P, src='enwiki;' + BMI + ';' + CLIO)

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row; the independent sources above for the decisive facts; zhwiki has no usable lists)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.king', role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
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
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', lst=('enwiki', '英文维基'), src=W, alt_en='', alt_zh='', rid=None):
    return R(pid, rid, en, zh, y, '', sp='floruit', cert=cert, x_en=x_en, x_zh=x_zh, lst=lst, src=src, alt_en=alt_en, alt_zh=alt_zh)

# --- Yamhad (legacy; enwiki "Yamhad" (Kings of Yamhad, middle chronology) and "List of monarchs of Aleppo")
LYA = ('enwiki "Yamhad" (kings, middle chronology)', '英文维基“亚姆哈德”（诸王，中年代学）')
YS = 'enwiki;' + HFA
for rid, en, zh, s, e, cert, x_en, x_zh in [
        ('R000166', 'Sumu-Epuh', '苏穆-埃普', -1810, -1780, 'probable', 'c. 1810–1780; first attested on a seal from Mari; killed in war with Shamshi-Adad', '约前1810—前1780年；首见于马里出土印章；与沙姆希-阿达德交战而死'),
        ('R000167', 'Yarim-Lim I', '亚里姆-利姆一世', -1780, -1764, 'certain', 'c. 1780–1764; son; great king, twenty kings followed him (Mari letter)', '约前1780—前1764年；其子；大王，二十王追随（马里书信）'),
        ('R000168', 'Hammurabi I', '汉谟拉比一世', -1764, -1750, 'certain', 'c. 1764–1750; son; great king; Carchemish subdued', '约前1764—前1750年；其子；大王；征服卡尔凯美什'),
        ('R000169', 'Abba-El I', '阿巴-埃勒一世', -1750, -1720, 'probable', 'c. 1750–1720; son; great king; gave Alalakh to his brother Yarim-Lim', '约前1750—前1720年；其子；大王；以阿拉拉赫封其弟亚里姆-利姆'),
        ('R000170', 'Yarim-Lim II', '亚里姆-利姆二世', -1720, -1700, 'probable', 'c. 1720–1700; son; great king', '约前1720—前1700年；其子；大王'),
        ('R000171', 'Niqmi-Epuh', '尼克米-埃普', -1700, -1675, 'probable', 'c. 1700–1675; son; great king', '约前1700—前1675年；其子；大王'),
        ('R000172', 'Irkabtum', '伊尔卡布图姆', -1675, -1660, 'probable', 'c. 1675 – mid-17th century; son; great king', '约前1675年至前17世纪中叶；其子；大王'),
        ('R000173', 'Yarim-Lim III', '亚里姆-利姆三世', -1655, -1625, 'probable', 'mid-17th century – c. 1625; brother of Irkabtum; defeated Qatna; called great king by the Hittites', '前17世纪中叶至约前1625年；伊尔卡布图姆之弟；败卡特纳；赫梯人称之为大王'),
        ('R000174', 'Hammurabi III', '汉谟拉比三世', -1625, -1600, 'probable', 'c. 1625–1600; son; styled king, not great king; Halab taken by Mursili I', '约前1625—前1600年；其子；称王而非大王；哈拉卜为穆尔西里一世所取')]:
    R(YAM, rid, en, zh, s, e, cert=cert, lst=LYA, x_en=x_en, x_zh=x_zh, src=YS,
      alt_en={'R000166': 'Sumu-epuh', 'R000171': 'Niqmepuh'}.get(rid, ''), alt_zh={'R000166': '苏穆埃普', 'R000171': '尼克梅普'}.get(rid, ''))
FL(YAM, 'Hammurabi II', '汉谟拉比二世', -1658, 'mid-17th century; possibly brother of Irkabtum; named in Alalakh tablets', '前17世纪中叶；或为伊尔卡布图姆之弟；见于阿拉拉赫泥板', lst=LYA, src=YS)
FL(YAM, 'Sarra-El', '萨拉-埃勒', -1585, 'early 16th century; possibly son of Yarim-Lim III; restored the kingdom after Mursili I\'s death as king of Halab', '前16世纪初；或为亚里姆-利姆三世之子；穆尔西里一世卒后以哈拉卜王之号复国', lst=LYA, src=YS)
FL(YAM, 'Abba-El II', '阿巴-埃勒二世', -1550, 'mid-16th century; son; his seal survives', '前16世纪中叶；其子；其印存世', lst=LYA, src=YS, cert='probable')
FL(YAM, 'Ilim-Ilimma I', '伊利姆-伊利马一世', -1524, 'mid-16th century to c. 1524; possibly son; killed in a revolt raised by Mitanni; father of Idrimi', '前16世纪中叶至约前1524年；或为其子；死于米坦尼所策动之叛乱；伊德里米之父', lst=LYA, src=YS, cert='probable', rid='R000175')

# --- Arzawa (legacy)
LAZ = ('enwiki "Arzawa" (kings) and the kings\' articles', '英文维基“阿尔萨瓦”（诸王）及诸王条目')
FL(ARZ, 'Kupanta-Kurunta', '库潘塔-库伦塔', -1400, 'fl. c. 1400; first recorded king; fought Madduwatta under Tudhaliya II and Arnuwanda I', '约前1400年在位；首位见载之王；图达利亚二世与阿努万达一世时与马杜瓦塔交战', lst=LAZ, cert='probable', rid='R000330', src='enwiki;' + BAR)
FL(ARZ, 'Tarhuntaradu', '塔尔浑塔拉杜', -1370, 'fl. c. 1370; great king to Amenhotep III (EA 31–32); invaded the Hittite Lower Land', '约前1370年在位；阿蒙霍特普三世以大王称之（EA 31—32）；侵入赫梯下地', lst=LAZ, cert='probable', rid='R000331', src='enwiki;' + BAR,
   alt_en='Tarhundaradu', alt_zh='塔尔浑达拉杜')
FL(ARZ, 'Uhha-Ziti', '乌哈-兹提', -1320, 'ruled at Mursili II\'s accession; fled to the islands of Ahhiyawa when Apasa fell (c. 1316) and died in exile', '穆尔西里二世即位时在位；阿帕沙陷落（约前1316年）时逃往阿希亚瓦诸岛，卒于流亡', lst=LAZ, cert='probable', rid='R000333', src='enwiki;' + BAR)
d.delete_ruler('R000332', reason='Tarkasnawa was king of Mira, a Hittite vassal kingdom of the Arzawa lands, in the reign of Tudhaliya IV (enwiki "Tarkasnawa", the Karabel inscription), not a king of Arzawa Minor (S187)', source=W)
DROP.add('R000332')

# --- Hittites (legacy; enwiki "List of Hittite kings", Freu 2007 column, with Kuhrt and Bryce in notes)
LHK = ('enwiki "List of Hittite kings" (Freu; Kuhrt and Bryce)', '英文维基“赫梯国王列表”（弗勒；库尔特与布赖斯）')
HS = 'enwiki;' + BHI
for rid, en, zh, s, e, cert, x_en, x_zh in [
        ('R000204', 'Labarna I', '拉巴尔纳一世', -1650, -1625, 'disputed', 'Freu 1650–1625 (Kuhrt, Bryce c. 1680–1650); traditional founder, son or son-in-law of Huzziya; existence disputed', '弗勒前1650—前1625年（库尔特、布赖斯约前1680—前1650年）；传统开国者，胡兹亚之子或婿；存在有争议'),
        ('R000205', 'Hattusili I', '哈图西里一世', -1625, -1600, 'certain', 'Freu 1625–1600 (Kuhrt, Bryce c. 1650–1620); "man of Kussara"; capital at Hattusa; Syrian wars', '弗勒前1625—前1600年（库尔特、布赖斯约前1650—前1620年）；“库萨拉人”；都哈图沙；叙利亚之战'),
        ('R000206', 'Mursili I', '穆尔西里一世', -1600, -1585, 'certain', 'Freu 1600–1585; grandson of Hattusili I; took Halab and sacked Babylon (1595); murdered', '弗勒前1600—前1585年；哈图西里一世之孙；取哈拉卜，洗劫巴比伦（前1595年）；遇弑'),
        ('R000207', 'Hantili I', '汉提里一世', -1585, -1570, 'certain', 'Freu 1585–1570; brother-in-law and murderer of Mursili I', '弗勒前1585—前1570年；穆尔西里一世之妹夫及弑君者'),
        ('R000208', 'Zidanta I', '兹丹塔一世', -1570, -1570, 'probable', 'Freu c. 1570; son-in-law of Hantili I', '弗勒约前1570年；汉提里一世之婿'),
        ('R000209', 'Ammuna', '阿穆纳', -1570, -1550, 'certain', 'Freu 1570–1550; son of Zidanta I; Adaniya and Arzawa rose', '弗勒前1570—前1550年；兹丹塔一世之子；阿达尼亚与阿尔萨瓦起事'),
        ('R000210', 'Huzziya I', '胡兹亚一世', -1550, -1550, 'probable', 'Freu c. 1550; son of Ammuna (?); deposed by Telipinu', '弗勒约前1550年；阿穆纳之子（？）；为铁利皮努所废'),
        ('R000211', 'Telipinu', '铁利皮努', -1550, -1530, 'certain', 'Freu 1550–1530; brother-in-law of Huzziya I; his edict fixed the succession; treaty with Isputahsu', '弗勒前1550—前1530年；胡兹亚一世之妹夫；其诏令确定继承之法；与伊什普塔赫舒立约'),
        ('R000212', 'Alluwamna', '阿卢万纳', -1530, -1515, 'probable', 'Freu 1530–1515; son-in-law of Telipinu', '弗勒前1530—前1515年；铁利皮努之婿'),
        ('R000213', 'Hantili II', '汉提里二世', -1515, -1505, 'probable', 'Freu 1515–1505; son of Alluwamna', '弗勒前1515—前1505年；阿卢万纳之子'),
        ('R000214', 'Tahurwaili', '塔胡尔瓦里', -1505, -1500, 'disputed', 'Freu 1505–1500; cousin of Telipinu; placement uncertain; treaty with Eheya of Kizzuwatna', '弗勒前1505—前1500年；铁利皮努之堂兄弟；位次不定；与基祖瓦特纳之埃赫亚立约'),
        ('R000215', 'Zidanta II', '兹丹塔二世', -1500, -1485, 'probable', 'Freu 1500–1485; parity treaty with Pilliya of Kizzuwatna', '弗勒前1500—前1485年；与基祖瓦特纳之皮利亚立对等之约'),
        ('R000216', 'Huzziya II', '胡兹亚二世', -1485, -1470, 'probable', 'Freu 1485–1470; son or son-in-law of Zidanta II (?)', '弗勒前1485—前1470年；兹丹塔二世之子或婿（？）'),
        ('R000217', 'Muwatalli I', '穆瓦塔里一世', -1470, -1465, 'probable', 'Freu 1470–1465; lineage unclear; murdered', '弗勒前1470—前1465年；世系不明；遇弑'),
        ('R000218', 'Tudhaliya I', '图达利亚一世', -1465, -1440, 'probable', 'Freu 1465–1440 (Kuhrt c. 1430–1410); son of Kantuzili; treaty with Sunassura; Assuwa war; identity with Tudhaliya II disputed', '弗勒前1465—前1440年（库尔特约前1430—前1410年）；坎图兹利之子；与苏纳苏拉立约；阿苏瓦之战；与图达利亚二世是否同一人有争议'),
        ('R000219', 'Hattusili II', '哈图西里二世', -1440, -1425, 'disputed', 'Freu 1440–1425; existence disputed', '弗勒前1440—前1425年；存在有争议'),
        ('R000220', 'Tudhaliya II', '图达利亚二世', -1425, -1390, 'probable', 'Freu 1425–1390; identity with Tudhaliya I disputed', '弗勒前1425—前1390年；与图达利亚一世是否同一人有争议'),
        ('R000221', 'Arnuwanda I', '阿努万达一世', -1390, -1370, 'certain', 'Freu 1390–1370; adopted son and son-in-law of Tudhaliya II; the Indictment of Madduwatta', '弗勒前1390—前1370年；图达利亚二世之养子及婿；《马杜瓦塔起诉书》'),
        ('R000222', 'Tudhaliya III', '图达利亚三世', -1370, -1350, 'certain', 'Freu 1370–1350; the invasions from all sides; a son, Tudhaliya the Younger, may have ruled briefly (omitted by all three chronologies)', '弗勒前1370—前1350年；四面受侵；其子小图达利亚或曾短暂在位（三种年代学皆不列）'),
        ('R000223', 'Suppiluliuma I', '苏庇路里乌玛一世', -1350, -1319, 'certain', 'Freu 1350–1319 (Bryce 1350–1322); destroyed Mitanni; the Amarna letters', '弗勒前1350—前1319年（布赖斯前1350—前1322年）；灭米坦尼；阿马尔纳书信'),
        ('R000224', 'Arnuwanda II', '阿努万达二世', -1319, -1318, 'certain', 'Freu 1319–1318; son; died of the plague', '弗勒前1319—前1318年；其子；死于瘟疫'),
        ('R000225', 'Mursili II', '穆尔西里二世', -1318, -1295, 'certain', 'Freu 1318–1295 (Bryce 1321–1295); son of Suppiluliuma I; conquered Arzawa', '弗勒前1318—前1295年（布赖斯前1321—前1295年）；苏庇路里乌玛一世之子；征服阿尔萨瓦'),
        ('R000226', 'Muwatalli II', '穆瓦塔里二世', -1295, -1272, 'certain', 'Freu 1295–1272; son; moved the capital to Tarhuntassa; fought at Kadesh', '弗勒前1295—前1272年；其子；迁都塔尔浑塔沙；战于卡迭石'),
        ('R000227', 'Mursili III', '穆尔西里三世', -1272, -1265, 'certain', 'Freu 1272–1265; son (Urhi-Teshub); deposed by his uncle', '弗勒前1272—前1265年；其子（乌尔希-特舒卜）；为其叔所废'),
        ('R000228', 'Hattusili III', '哈图西里三世', -1265, -1240, 'certain', 'Freu 1265–1240; son of Mursili II; peace treaty with Ramesses II (1259)', '弗勒前1265—前1240年；穆尔西里二世之子；与拉美西斯二世之和约（前1259年）'),
        ('R000229', 'Tudhaliya IV', '图达利亚四世', -1240, -1215, 'certain', 'Freu 1240–1215; son; defeated at Nihriya; seized the king of Alashiya', '弗勒前1240—前1215年；其子；败于尼赫里亚；擒阿拉西亚王'),
        ('R000230', 'Arnuwanda III', '阿努万达三世', -1215, -1210, 'certain', 'Freu 1215–1210; son', '弗勒前1215—前1210年；其子'),
        ('R000231', 'Suppiluliuma II', '苏庇路里乌玛二世', -1209, -1180, 'certain', 'Freu 1209–1185; son of Tudhaliya IV; sea battles off Alashiya; last known king, his end unknown', '弗勒前1209—前1185年；图达利亚四世之子；阿拉西亚外海之海战；末位已知之王，结局不明')]:
    R(HIT, rid, en, zh, s, e, cert=cert, lst=LHK, x_en=x_en, x_zh=x_zh, src=HS,
      alt_en={'R000227': 'Urhi-Teshub', 'R000210': 'Huzziya II (in Kuhrt and Bryce)', 'R000216': 'Huzziya III'}.get(rid, '').replace(' (in Kuhrt and Bryce)', ''),
      alt_zh={'R000227': '乌尔希-特舒卜', 'R000210': '胡兹亚二世', 'R000216': '胡兹亚三世'}.get(rid, ''))

# --- Pithana and Anitta (Kussara under D2 a; the Hittite kingdom under D2 b)
LKU = ('enwiki "Kussara", "Pithana" and "Anitta (king)"', '英文维基“库萨拉”“皮坦纳”与“阿尼塔（国王）”')
FL(KUN, 'Pithana', '皮坦纳', -1750, 'king of Kussara; took Kanesh by night after Warshama (c. 1775–1750); a servant\'s seal at Tell al-Rimah ties him to c. 1727 (Samsu-iluna 22–23)', '库萨拉王；瓦尔沙马（约前1775—前1750年）之后夜取卡内什；拉玛丘出土其臣之印将其与约前1727年（萨姆苏-伊卢纳第22—23年）相联', lst=LKU, src='enwiki;' + BAN, cert='probable')
R(KUN, None, 'Anitta', '阿尼塔', -1740, -1725, cert='disputed', lst=LKU, src='enwiki;' + BAN, x_en='c. 1740–1725 (middle chronology; c. 1700 on another reading); son of Pithana; great king; conquered Zalpuwa, Hattusa and Purushanda; his dagger reads "palace of Anitta, the king"', x_zh='约前1740—前1725年（中年代学；另说约前1700年）；皮坦纳之子；大王；征服扎尔普瓦、哈图沙与普鲁山达；其匕首铭“阿尼塔王之宫”')

# --- Mitanni (legacy; enwiki "Mitanni" (rulers) and the kings' articles; Britannica)
LMI = ('enwiki "Mitanni" (rulers; all dates by synchronisms)', '英文维基“米坦尼”（诸王；年代皆据同步关系）')
MS_ = 'enwiki;' + BMI
FL(MIT, 'Kirta', '基尔塔', -1540, 'c. 1540; first known king, named as father of Shuttarna I on his seal; may be legendary', '约前1540年；首位已知之王，舒塔尔纳一世之印载为其父；或属传说', lst=LMI, src=MS_, rid='R000313')
FL(MIT, 'Shuttarna I', '舒塔尔纳一世', -1520, 'son of Kirta; his seal from Alalakh was later used by Shaushtatar', '基尔塔之子；其印出自阿拉拉赫，后为绍什塔塔尔所用', lst=LMI, src=MS_, cert='probable', rid='R000314')
for rid, en, zh, s, e, cert, x_en, x_zh in [
        ('R000315', 'Parattarna I', '帕拉塔尔纳一世', -1500, -1486, 'probable', 'c. 1500–1480 (enwiki text); Idrimi of Alalakh became his vassal', '约前1500—前1480年（英文维基正文）；阿拉拉赫之伊德里米为其附庸'),
        ('R000316', 'Parshatatar', '帕尔沙塔塔尔', -1485, -1466, 'disputed', 'c. 1485; father of Shaushtatar; taken as a king distinct from Parattarna by Maidman, von Dassow and Mladjov', '约前1485年；绍什塔塔尔之父；麦德曼、冯·达索与姆拉朱夫以之为不同于帕拉塔尔纳之王'),
        ('R000317', 'Shaushtatar', '绍什塔塔尔', -1465, -1436, 'certain', 'c. 1465 (enwiki list; Britannica c. 1500–1450); sacked Assur; ruled from Alalakh to Nuzi', '约前1465年（英文维基列表；大英百科约前1500—前1450年）；洗劫亚述城；统治自阿拉拉赫至努济'),
        ('R000318', 'Parattarna II', '帕拉塔尔纳二世', -1435, -1426, 'probable', 'c. 1435; contemporary of Qish-Addu of Terqa', '约前1435年；与泰尔卡之基什-阿杜同时'),
        ('R000319', 'Shaitarna', '沙伊塔尔纳', -1425, -1401, 'disputed', 'c. 1425; known from contracts of Terqa', '约前1425年；见于泰尔卡契约'),
        ('R000320', 'Artatama I', '阿尔塔塔玛一世', -1400, -1381, 'certain', 'c. 1400; treaty with Thutmose IV', '约前1400年；与图特摩斯四世立约'),
        ('R000321', 'Shuttarna II', '舒塔尔纳二世', -1380, -1361, 'certain', 'c. 1380; his daughter Gilukhipa married Amenhotep III in his year 10', '约前1380年；其女吉卢希帕于阿蒙霍特普三世第10年嫁之'),
        ('R000322', 'Artashumara', '阿尔塔舒马拉', -1360, -1359, 'probable', 'c. 1360–1358; son; murdered', '约前1360—前1358年；其子；遇弑'),
        ('R000323', 'Tushratta', '图什拉塔', -1358, -1335, 'certain', 'c. 1358–1335; brother; the Amarna letters; murdered by a son; the last independent king (Britannica)', '约前1358—前1335年；其弟；阿马尔纳书信；为其子所弑；末位独立之王（大英百科）'),
        ('R000324', 'Artatama II', '阿尔塔塔玛二世', -1335, -1330, 'disputed', 'c. 1335; brother of Tushratta, a rival king in treaty with Suppiluliuma I', '约前1335年；图什拉塔之弟，与苏庇路里乌玛一世立约之争立之王'),
        ('R000325', 'Shuttarna III', '舒塔尔纳三世', -1335, -1330, 'disputed', 'c. 1330; son of Artatama II; held Washukanni with Assyrian help', '约前1330年；阿尔塔塔玛二世之子；得亚述之助据瓦舒卡尼')]:
    R(MIT, rid, en, zh, s, e, cert=cert, lst=LMI, x_en=x_en, x_zh=x_zh, src=MS_,
      alt_en={'R000315': 'Barattarna', 'R000317': 'Saushtatar'}.get(rid, ''), alt_zh={'R000315': '巴拉塔尔纳', 'R000317': '绍斯塔塔尔'}.get(rid, ''))
if not A3:
    for en, zh, s, e, cert, x_en, x_zh in [
            ('Shattiwaza', '沙提瓦扎', -1330, -1305, 'probable', 'c. 1330–1305; son of Tushratta, placed on the throne by Suppiluliuma I as his vassal (investiture: a prince of the house)', '约前1330—前1305年；图什拉塔之子，苏庇路里乌玛一世立为附庸（册封：本家王子）'),
            ('Shattuara I', '沙图阿拉一世', -1305, -1285, 'probable', 'c. 1305–1285; vassal of Adad-nirari I, rebelled and renewed his oath', '约前1305—前1285年；阿达德-尼拉里一世之附庸，叛而复誓'),
            ('Wasashatta', '瓦萨沙塔', -1285, -1265, 'probable', 'c. 1285–1265; son; rebelled, lost Taidu and Washukanni to Assyria', '约前1285—前1265年；其子；叛，失泰杜与瓦舒卡尼于亚述'),
            ('Shattuara II', '沙图阿拉二世', -1265, -1260, 'disputed', 'c. 1265; rose with Hittite and Ahlamu support; defeated by Shalmaneser I', '约前1265年；得赫梯与阿赫拉穆之助起事；为沙尔马那塞尔一世所败')]:
        R(MIT, None, en, zh, s, e, cert=cert, lst=LMI, x_en=x_en, x_zh=x_zh, src=MS_, alt_en='Mattiwaza' if en == 'Shattiwaza' else '', alt_zh='马提瓦扎' if en == 'Shattiwaza' else '')
assert USED | DROP == LEGACY, LEGACY - USED - DROP

# --- Qatna (enwiki "Qatna" (kings) and the kings' articles)
LQA = ('enwiki "Qatna" (kings) and the kings\' articles', '英文维基“卡特纳”（诸王）及诸王条目')
FL(QAT, 'Amut-pi\'el I', '阿穆特-皮埃勒一世', -1805, 'first known king, in a tablet from Tuttul of Yahdun-Lim\'s early reign; allied with Mari against Yamhad; died c. 1783', '首位已知之王，见于亚赫敦-利姆在位初年之图图勒泥板；与马里结盟以抗亚姆哈德；约前1783年卒', lst=LQA, cert='probable', src='enwiki;' + TQA)
R(QAT, None, 'Ishi-Addu', '伊什希-阿杜', -1783, -1772, cert='probable', lst=LQA, src='enwiki;' + TQA, x_en='c. 1783–1772; ally of Shamshi-Adad; overlord of Hazor and Amurru; the Tübingen project c. 1750–1730 (lower chronology)', x_zh='约前1783—前1772年；沙姆希-阿达德之盟友；夏琐与阿穆鲁之宗主；蒂宾根项目作约前1750—前1730年（较低年代学）', alt_en='Išḫi-Addu', alt_zh='伊什希阿杜')
R(QAT, None, 'Amut-pi\'el II', '阿穆特-皮埃勒二世', -1772, -1762 if A5 else -1750, cert='probable', lst=LQA, src='enwiki;' + TQA, x_en='c. 1772–1762 in the Mari record; died c. 1750; great king of the Mari letter', x_zh='马里记载约前1772—前1762年；约前1750年卒；马里书信之大王')

# --- Kizzuwatna (enwiki "Kizzuwatna", kings after Trameri 2020)
LKZ = ('enwiki "Kizzuwatna" (kings after Trameri 2020)', '英文维基“基祖瓦特纳”（诸王依特拉梅里2020年）')
KZS = 'enwiki;' + TRA + ';' + KZB
FL(KIZ, 'Isputahsu', '伊什普塔赫舒', -1530, 'son of Pariyawatri (perhaps also king); "great king" on his seal; treaty with Telipinu', '帕里亚瓦特里（或亦为王）之子；印章称“大王”；与铁利皮努立约', lst=LKZ, cert='probable', src=KZS, alt_en='Išpudaḫšu', alt_zh='伊什普达赫舒')
FL(KIZ, 'Eheya', '埃赫亚', -1505, 'contemporary of Tahurwaili of Hatti and Shuttarna I of Mitanni', '与赫梯之塔胡尔瓦里及米坦尼之舒塔尔纳一世同时', lst=LKZ, src=KZS)
FL(KIZ, 'Paddatissu', '帕达提苏', -1495, 'treaty with a Hittite king (CTH 26)', '与一赫梯王立约（CTH 26）', lst=LKZ, src=KZS)
FL(KIZ, 'Pilliya', '皮利亚', -1485, 'parity treaty with Zidanta II; treaty with Idrimi of Alalakh (AlT 3)', '与兹丹塔二世立对等之约；与阿拉拉赫之伊德里米立约（AlT 3）', lst=LKZ, cert='probable', src=KZS)
FL(KIZ, 'Sunassura', '苏纳苏拉', -1460, 'treaty with Tudhaliya I (CTH 41) that took Kizzuwatna from Mitanni to Hatti', '与图达利亚一世立约（CTH 41），基祖瓦特纳由米坦尼转附赫梯', lst=LKZ, cert='probable', src=KZS, alt_en='Šunaššura', alt_zh='舒纳舒拉')

# --- Alashiya
FL(ALA, 'Kushmeshusha', '库什梅舒沙', -1215, 'the first king of Alashiya known by name, from his letters to Niqmaddu III of Ugarit (13th century); the Amarna-age kings are unnamed', '首位见名之阿拉西亚王，见于其致乌加里特之尼克马杜三世书信（前13世纪）；阿马尔纳时代诸王佚名',
   lst=('enwiki "Alashiya"', '英文维基“阿拉西亚”'), src='enwiki;' + ALB)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows of the batch polities replaced by dated rows
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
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
ABS, MON, AKL = 'gov.mon.absolute', 'gov.mon', 'lang.akkadian'
CAN, ANA, HUR = 'rel.canaanite_polytheism', 'rel.anatolian_polytheism', 'rel.hurrian_religion'
def std(pid, seat, gov_n, rel, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), gov=ABS, cap_cert='probable'):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n, cert=cap_cert)
    att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n)
    att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n)
    if eth:
        att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert)
GKG = ('Hereditary kingship; the king a "great king" with vassal kings bound by oath', '世袭王权；王为“大王”，以誓约统附庸诸王')
std(YAM, 'place.halab', GKG, CAN, ('Hadad (Addu) of Halab, the storm god of northern Syria, with Hurrian Hebat and Teshub', '哈拉卜之哈达德（阿杜），北叙利亚之风暴神，并有胡里安之赫巴特与特舒卜'),
    'lang.amorite', ('Amorite, the language of the kings\' names; Akkadian in the archives of Alalakh and Mari', '亚摩利语，诸王名之语言；阿拉拉赫与马里档案用阿卡德语'), 'eth.amorite', ('The Yamhad dynasty was Amorite', '亚姆哈德王朝为亚摩利人'))
att_rng(YAM, 'language', AKL, 'official', -1810, -1524, 'false', 'Akkadian in letters, treaties and the Alalakh tablets', '书信、条约与阿拉拉赫泥板用阿卡德语')
std(ARZ, 'place.apasa', ('Hereditary kingship over Arzawa Minor, at times leading the Arzawa lands', '小阿尔萨瓦之世袭王权，有时统领阿尔萨瓦诸地'), ANA, ('Anatolian (Luwian) cults', '安纳托利亚（卢维）诸神'),
    'lang.luwian', ('Luwian or a related Anatolian language; its court had no Akkadian scribes and wrote to Egypt in Hittite', '卢维语或相近之安纳托利亚语；其宫廷无阿卡德语书吏，以赫梯语致书埃及'), 'eth.luwian', ('Luwian-speakers in most accounts (Bryce)', '多数论述以为卢维语人群（布赖斯）'), 'disputed',
    cap_n=('Apasa (Ephesus), the capital in Mursili II\'s annals; Tarhuntaradu\'s seat is not known', '阿帕沙（以弗所），见于穆尔西里二世年代记；塔尔浑塔拉杜之驻地不明'))
HGOV = ('Hereditary kingship (the Labarna/Tabarna) with the royal family\'s council (panku), governors and appanage kings at Carchemish and Aleppo; succession fixed by Telipinu\'s edict',
        '世袭王权（拉巴尔纳/塔巴尔纳），有王族会议（潘库）、总督与卡尔凯美什、阿勒颇之王族封王；继承之法由铁利皮努诏令确定')
std(HIT, 'place.hattusa' if A2 else '', HGOV, ANA, ('The "thousand gods of Hatti": the Storm God and the Sun Goddess of Arinna, with Hurrian gods (Teshub, Hebat) from Kizzuwatna', '“哈梯千神”：风暴神与阿林纳之太阳女神，并有来自基祖瓦特纳之胡里安诸神（特舒卜、赫巴特）'),
    'lang.hittite', ('Hittite (nešili), the language of the royal archives', '赫梯语（内沙语），王室档案之语言'), 'eth.hittite',
    cap_n=('Hattusa, the capital from Hattusili I' if A2 else 'Hattusa from Hattusili I; earlier Kussara and Kanesh', '哈图西里一世起都哈图沙' if A2 else '哈图西里一世起都哈图沙；此前为库萨拉与卡内什'))
if not A2:
    att_rng(HIT, 'capital', 'place.hattusa', 'seat', -1650, -1180, 'true', 'Hattusa from Hattusili I; earlier Kussara and Kanesh', '哈图西里一世起都哈图沙；此前为库萨拉与卡内什')
    att_rng(HIT, 'capital', 'place.kanesh', 'seat', -1750, -1650, 'false', 'Kanesh, Anitta\'s capital (Kussara the seat of the house)', '卡内什，阿尼塔之都（库萨拉为王室驻地）', cert='disputed')
    att_rng(HIT, 'capital', 'place.kussara', 'secondary', -1750, -1650, 'false', 'Kussara, the city of the house', '库萨拉，王室之城', cert='disputed')
att_rng(HIT, 'capital', 'place.tarhuntassa', 'seat', -1285, -1272, 'false', 'Tarhuntassa, Muwatalli II\'s capital until Mursili III returned to Hattusa', '塔尔浑塔沙，穆瓦塔里二世之都，穆尔西里三世还都哈图沙', cert='probable')
att_rng(HIT, 'language', AKL, 'official', -1650, -1180, 'false', 'Akkadian for treaties and international letters', '条约与国际书信用阿卡德语')
att_rng(HIT, 'language', 'lang.luwian', 'official', -1400, -1180, 'false', 'Luwian, widely spoken and written in hieroglyphic inscriptions of the empire', '卢维语，广泛使用，帝国之象形文字铭文所用')
std(MIT, 'place.wassukanni', ('Hereditary kingship of the "king of the Hurrians" with a maryannu chariot nobility and vassal kings (Alalakh, Arrapha, Assur)', '“胡里安人之王”之世袭王权，有马里亚努战车贵族与附庸诸王（阿拉拉赫、阿拉法、亚述城）'),
    HUR, ('Hurrian religion (Teshub, Shaushka); the Indic gods Mitra, Varuna, Indra and the Nasatyas are invoked in the Shattiwaza treaty', '胡里安宗教（特舒卜、绍什卡）；沙提瓦扎条约中援引印度诸神密多罗、伐楼那、因陀罗与双马童'),
    'lang.hurrian', ('Hurrian, the language of Tushratta\'s long letter (EA 24)', '胡里安语，图什拉塔长信（EA 24）之语言'), 'eth.hurrian', ('Hurrian kings with Indo-Aryan throne names', '有印度-雅利安王名之胡里安诸王'),
    cap_n=('Washukanni, not yet located (perhaps Tell Fakhariya)', '瓦舒卡尼，尚未定位（或为法哈里亚丘）'))
s_, e_ = whole(MIT)
att_rng(MIT, 'language', AKL, 'official', s_, e_, 'false', 'Akkadian in letters and treaties', '书信与条约用阿卡德语')
if A1:
    std(PUR, 'place.purushanda', ('Hereditary rulership of the "great ruler" (rubā\'um rabi\'um)', '“大统治者”（rubā\'um rabi\'um）之世袭统治'), ANA, ('Anatolian cults', '安纳托利亚诸神'),
        'lang.luwian', ('Probably Luwian (the name Puruš-, the region later Luwian)', '或为卢维语（名称Puruš-，其地后为卢维之地）'), 'eth.luwian', ('A Luwian elite is suggested by the name (enwiki)', '名称示其有卢维精英（英文维基）'), 'disputed', cap_cert='disputed')
    att_rng(PUR, 'language', AKL, 'official', -1880, -1730, 'false', 'Old Assyrian Akkadian in the texts and bullae of Acemhöyük', '阿杰姆丘文献与封泥所用古亚述阿卡德语', cert='disputed')
if A2:
    std(KUS, 'place.kanesh', ('Hereditary kingship of Kussara, its king a "great king" under Anitta', '库萨拉之世袭王权，阿尼塔时王为“大王”'), ANA, ('Anatolian cults: the Storm God of Heaven and Siusummi of Neša', '安纳托利亚诸神：天之风暴神与内沙之西乌苏米'),
        'lang.hittite', ('Hittite, the language of the Anitta text', '赫梯语，阿尼塔文献之语言'), 'eth.hittite', cap_n=('Kanesh (Neša), made capital by Anitta; Kussara the seat of the house', '卡内什（内沙），阿尼塔定为都城；库萨拉为王室驻地'))
    att_rng(KUS, 'capital', 'place.kussara', 'secondary', -1750, -1720, 'false', 'Kussara, the city of the house', '库萨拉，王室之城')
    att_rng(KUS, 'language', AKL, 'official', -1750, -1720, 'false', 'Old Assyrian Akkadian, the written language at Kanesh', '古亚述阿卡德语，卡内什之书面语言')
std(QAT, 'place.qatna', GKG, CAN, ('Belet-Ekallim, "lady of the palace", and the gods of the Amorite kings', '“王宫女主”贝莱特-埃卡利姆与亚摩利诸王之神'), 'lang.amorite', ('Amorite; Akkadian in letters', '亚摩利语；书信用阿卡德语'), 'eth.amorite')
std(KIZ, 'place.kummanni', ('Hereditary kingship; Isputahsu a great king, later kings bound by treaties with Hatti and Mitanni', '世袭王权；伊什普塔赫舒为大王，后来诸王受与赫梯及米坦尼之约约束'), HUR, ('Hurrian and Luwian cults of Hebat and Teshub at Kummanni', '库曼尼之赫巴特与特舒卜之胡里安与卢维祭祀'),
    'lang.luwian', ('Kizzuwatna Luwian, a Hurrian-influenced dialect', '基祖瓦特纳卢维语，受胡里安影响之方言'), 'eth.luwian', ('A Luwian and Hurrian population; Isputahsu\'s name is Hittite', '卢维与胡里安人口；伊什普塔赫舒之名为赫梯语'), 'disputed', cap_cert='disputed')
s_, e_ = whole(KIZ)
att_rng(KIZ, 'language', 'lang.hurrian', 'official', s_, e_, 'false', 'Hurrian in rituals and names', '仪式与人名用胡里安语')
std(ALA, '', ('A king with governors (the "governor of Alashiya" writes beside him)', '国王与总督（“阿拉西亚总督”与王同致书）'), 'rel.ancient_near_eastern', ('Late Bronze Age Cypriot cults (the horned god of Enkomi); no closer term in the vocabulary', '晚期青铜时代塞浦路斯诸神（恩科米之有角神）；词表无更切之项'),
    AKL, ('Akkadian in its letters; the local language, written in Cypro-Minoan, is unread', '其书信用阿卡德语；本地语言以塞浦路斯-米诺斯文字书写，尚未释读'), '', gov=MON)

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
EPOP = ('Population: estimate (order of magnitude; no published figure was found; every credible value gives Population D).',
        '人口：估计（数量级；未见已发表数字；一切可信数值所得人口等级均为D）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, py, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, py, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, py, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, py, f'Area: Cliopatria polygon "{name}" {yrs} BCE, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”前{yrs.replace("–", "—前")}年多边形，{a:g}千平方公里。' + azh)
MEAS = {
    YAM: [E(18, -1795, 0.15, -1795, 'Halab, Alalakh and Tuba with their lands.', '哈拉卜、阿拉拉赫与图巴及其土地。'),
          E(43, -1750, 0.32, -1750, 'the kingdom with its direct possessions c. 1750 (enwiki infobox estimate, vassals excluded).', '约前1750年王国直辖之地（英文维基信息框估计，不含附庸）。'),
          E(35, -1680, 0.26, -1680, 'the kingdom without the lost vassals.', '失去部分附庸后之王国。'),
          E(24, -1615, 0.19, -1615, 'Halab and its hinterland under the Hittite wars.', '赫梯战争中之哈拉卜及其腹地。'),
          E(12, -1560, 0.12, -1560, 'Halab and Alalakh after the Hittite conquest.', '赫梯征服后之哈拉卜与阿拉拉赫。')],
    ARZ: ([E(21, -1550, 0.12, -1550, 'Arzawa Minor round Apasa and the Kaystros valley.', '阿帕沙与凯斯特罗斯河谷一带之小阿尔萨瓦。')] if A1 else []) + [
          E(32, -1390, 0.18, -1390, 'Arzawa Minor with its western Anatolian dependants.', '小阿尔萨瓦及其西安纳托利亚属地。'),
          E(58, -1360, 0.28, -1360, 'Arzawa with the Lower Land overrun under Tarhuntaradu.', '塔尔浑塔拉杜时连同所侵之下地之阿尔萨瓦。')],
    HIT: ([E(38, -1725, 0.28, -1725, 'Anitta\'s kingdom from Kanesh to Hattusa and Purushanda.', '阿尼塔自卡内什至哈图沙与普鲁山达之王国。')] if not A2 else []) + [
          G(58.9, -1580, 0.6, -1580, 'Hittites', '1600–1501', 'Drawn after the Old Kingdom\'s Syrian conquests were lost.', '绘于古王国失去叙利亚征服地之后。', 'disputed'),
          G(57.8, -1490, 0.55, -1490, 'Hittites', '1500–1401'),
          G(167.2, -1380, 1.0, -1380, 'Hittites', '1400–1301', 'The polygon includes conquests of the later 14th century.', '多边形含14世纪后期之征服地。', 'disputed'),
          G(321.6, -1300, 1.5, -1300, 'Hittites', '1300–1241', 'With Arzawa, Kizzuwatna and Syria to Carchemish and Aleppo.', '含阿尔萨瓦、基祖瓦特纳及至卡尔凯美什与阿勒颇之叙利亚。'),
          G(320.5, -1230, 1.6, -1230, 'Hittites', '1240–1221'),
          G(300.8, -1210, 1.4, -1210, 'Hittites', '1220–1201')],
    MIT: [E(64, -1520, 0.4, -1520, 'the Hurrian kingdom of the Khabur and the upper Tigris.', '哈布尔河与底格里斯河上游之胡里安王国。'),
          G(189.1, -1450, 1.2, -1450, 'Mitanni', '1500–1401', 'From the Mediterranean coast to the Zagros foothills, vassals included.', '自地中海沿岸至扎格罗斯山麓，含附庸。'),
          G(181.3, -1380, 1.3, -1380, 'Mitanni', '1400–1301'),
          G(181.3, -1355, 1.1, -1355, 'Mitanni', '1400–1301', 'The same polygon; the western vassals were lost to Suppiluliuma I within the phase.', '同一多边形；本阶段内西部附庸失于苏庇路里乌玛一世。', 'disputed')] + (
          [] if A3 else [G(48.7, -1280, 0.4, -1280, 'Mitanni', '1300–1241', 'Hanigalbat between the Khabur and the Balikh.', '哈布尔河与巴利赫河间之哈尼加尔巴特。')]),
    QAT: [E(27, -1780, 0.21, -1780, 'from the upper Orontes to Qadesh and Palmyra (vassals excluded).', '自奥龙特斯河上游至卡迭石与帕尔米拉（不含附庸）。'),
          E(14, -1760, 0.11, -1760, 'Qatna and the middle Orontes after the loss of Palmyra\'s route.', '失帕尔米拉商路后之卡特纳与奥龙特斯河中游。')],
    KIZ: [E(31, -1510, 0.19, -1510, 'the Cilician plain with the highlands of Kummanni.', '奇里乞亚平原及库曼尼高地。'),
          E(31, -1470, 0.21, -1470, 'the Cilician plain with the highlands of Kummanni.', '奇里乞亚平原及库曼尼高地。')],
    ALA: [E(9.3, -1350, 0.1, -1350, 'the island of Cyprus, if the kingdom ruled all of it (disputed).', '塞浦路斯岛，若王国统辖全岛（有争议）。'),
          E(9.3, -1200, 0.09, -1200, 'the island of Cyprus, if the kingdom ruled all of it (disputed).', '塞浦路斯岛，若王国统辖全岛（有争议）。')],
}
if A1:
    MEAS[PUR] = [E(16, -1800, 0.09, -1800, 'the plain of Aksaray and the routes to the Taurus.', '阿克萨赖平原及通往托罗斯山之路。')]
if A2:
    MEAS[KUS] = [E(38, -1725, 0.28, -1725, 'Anitta\'s kingdom from Kanesh to Hattusa and Purushanda.', '阿尼塔自卡内什至哈图沙与普鲁山达之王国。')]
GRADED = LEG + NEW
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 7. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
ev('Pithana\'s capture of Kanesh', '皮坦纳取卡内什', 'evt.invasion', -1750, -1750, [(KUN, 'party', 'start')],
   'Pithana, king of Kussara, took Neša (Kanesh) by night, captured its king and did no harm to its people (the Anitta text).',
   '库萨拉王皮坦纳夜取内沙（卡内什），擒其王而不害其民（阿尼塔文献）。', src='enwiki;' + BAN, certainty='disputed')
ev('Anitta\'s campaigns', '阿尼塔之征战', 'evt.war', -1735, -1730, [(KUN, 'party', ''), (PUR, 'affected', 'end')],
   'Anitta defeated Huzziya of Zalpuwa and Piyusti of Hatti, destroyed Hattusa and cursed its site, and received the submission of the great ruler of Purushanda, who gave him an iron throne and sceptre.',
   '阿尼塔败扎尔普瓦之胡兹亚与哈梯之皮尤斯提，毁哈图沙并诅咒其地，普鲁山达之大统治者降，献铁王座与铁权杖。', src='enwiki;' + BAN, certainty='disputed')
ev('Hattusili I\'s Syrian wars', '哈图西里一世之叙利亚战争', 'evt.war', -1623, -1605, [(HIT, 'party', ''), (YAM, 'affected', '')],
   'Hattusili I destroyed Alalakh, defeated Yamhad at Mount Atalur, sacked Hassum and Urshu and besieged Halab without success.',
   '哈图西里一世毁阿拉拉赫，于阿塔卢尔山败亚姆哈德，洗劫哈苏姆与乌尔舒，围哈拉卜而不克。', src='enwiki;' + HFA)
ev('Mursili I\'s conquest of Halab', '穆尔西里一世取哈拉卜', 'evt.invasion', -1600, -1600, [(HIT, 'party', ''), (YAM, 'affected', 'phase')],
   'Mursili I took Halab and ended Yamhad\'s power before marching on Babylon; the city was rebuilt after his murder.',
   '穆尔西里一世取哈拉卜，终结亚姆哈德之霸权，继而进军巴比伦；其遇弑后该城重建。', src='enwiki;' + HFA)
ev('Edict of Telipinu', '铁利皮努诏令', 'evt.constitution', -1540, -1540, [(HIT, 'party', '')],
   'Telipinu set out the rule of succession to the Hittite throne and the duties of the council (panku) after the murders of the Old Kingdom; the text also lists the conquests of the early kings.',
   '铁利皮努于古王国诸弑杀之后确定王位继承之法与王族会议（潘库）之职责；文中亦列早期诸王之征服。', src='enwiki;' + BHI)
ev('Mitanni\'s capture of Halab', '米坦尼取哈拉卜', 'evt.invasion', -1524, -1524, [(MIT, 'party', ''), (YAM, 'affected', 'end')],
   'Ilim-Ilimma I was killed in a revolt raised by the king of Mitanni, who took Halab; his son Idrimi fled to Emar and later ruled Alalakh as Mitanni\'s vassal.',
   '伊利姆-伊利马一世死于米坦尼王所策动之叛乱，米坦尼取哈拉卜；其子伊德里米逃往埃马尔，后以米坦尼附庸之身份统治阿拉拉赫。', certainty='disputed')
ev('Thutmose III\'s Euphrates campaign', '图特摩斯三世之幼发拉底河远征', 'evt.invasion', -1447, -1447, [(EGY, 'party', ''), (MIT, 'affected', '')],
   'In his year 33 Thutmose III crossed the Euphrates at Carchemish, raided Mitanni\'s land and set up a stele beside his grandfather\'s.',
   '图特摩斯三世于其第33年自卡尔凯美什渡幼发拉底河，侵掠米坦尼之地，立碑于其祖父之碑旁。')
ev('Sunassura treaty', '苏纳苏拉条约', 'evt.treaty', -1450, -1450, [(HIT, 'party', ''), (KIZ, 'party', 'end' if A4 else '')],
   'Tudhaliya I\'s treaty with Sunassura of Kizzuwatna drew the border, took Kizzuwatna from Mitanni and bound it to Hatti, with privileges for its king.',
   '图达利亚一世与基祖瓦特纳之苏纳苏拉立约，划定边界，使基祖瓦特纳脱离米坦尼而附于赫梯，并予其王特权。', src='enwiki;' + KZB)
ev('Treaty of Artatama I and Thutmose IV', '阿尔塔塔玛一世与图特摩斯四世之约', 'evt.treaty', -1400, -1400, [(MIT, 'party', 'phase'), (EGY, 'party', '')],
   'After long negotiations Mitanni and Egypt made peace, divided Syria and sealed the alliance with the marriage of Artatama\'s daughter to Thutmose IV.',
   '经长期谈判，米坦尼与埃及议和，划分叙利亚，以阿尔塔塔玛之女嫁图特摩斯四世为盟。', certainty='disputed')
ev('Arzawan invasion of the Lower Land', '阿尔萨瓦侵入下地', 'evt.invasion', -1370, -1360, [(ARZ, 'party', 'phase'), (HIT, 'affected', '')],
   'Under Tarhuntaradu, Arzawa overran the Hittite Lower Land to Tuwanuwa while the Kaska burned Hattusa; Amenhotep III sought a marriage alliance with Arzawa.',
   '塔尔浑塔拉杜治下阿尔萨瓦席卷赫梯下地至图瓦努瓦，卡斯卡人焚哈图沙；阿蒙霍特普三世求与阿尔萨瓦联姻。')
ev('Suppiluliuma I\'s Great Syrian War', '苏庇路里乌玛一世之叙利亚大战', 'evt.war', -1340, -1335, [(HIT, 'party', ''), (MIT, 'affected', '')],
   'Suppiluliuma I crossed the Euphrates, sacked Washukanni and took Mitanni\'s Syrian vassals (Aleppo, Nuhashshe, Qatna, Kadesh); Tushratta was later murdered by a son.',
   '苏庇路里乌玛一世渡幼发拉底河，洗劫瓦舒卡尼，取米坦尼在叙利亚之附庸（阿勒颇、努哈谢、卡特纳、卡迭石）；图什拉塔后为其子所弑。')
ev('Shattiwaza treaty', '沙提瓦扎条约', 'evt.treaty', -1330, -1330, [(HIT, 'party', ''), (MIT, 'affected', 'end' if A3 else 'phase')],
   'Suppiluliuma I placed Tushratta\'s son Shattiwaza on the throne of Mitanni as his vassal, gave him his daughter and made his son Piyassili king of Carchemish.',
   '苏庇路里乌玛一世立图什拉塔之子沙提瓦扎为米坦尼王，为其附庸，嫁以其女，并立其子皮亚西利为卡尔凯美什王。', src='enwiki;' + BMI)
ev('Mursili II\'s conquest of Arzawa', '穆尔西里二世征服阿尔萨瓦', 'evt.invasion', -1316, -1316, [(HIT, 'party', ''), (ARZ, 'affected', 'end')],
   'In his third year Mursili II defeated Arzawa at Walma, took Apasa and the fortress of Puranda; Uhha-Ziti fled to the islands of Ahhiyawa and the Arzawa lands became Hittite vassal kingdoms.',
   '穆尔西里二世于其第3年在瓦尔马败阿尔萨瓦，取阿帕沙与普兰达要塞；乌哈-兹提逃往阿希亚瓦诸岛，阿尔萨瓦诸地成为赫梯附庸王国。', src='enwiki;' + BAR)
ev('Battle of Kadesh', '卡迭石战役', 'evt.battle', -1274, -1274, [(HIT, 'party', ''), (EGY, 'party', '')],
   'Muwatalli II\'s chariots surprised Ramesses II\'s army near Kadesh on the Orontes; the battle was indecisive and Kadesh stayed Hittite.',
   '穆瓦塔里二世之战车于奥龙特斯河畔卡迭石附近突袭拉美西斯二世之军；战事胜负未决，卡迭石仍属赫梯。', wikidata='Q203729', certainty='certain')
ev('Egyptian–Hittite peace treaty', '埃及-赫梯和约', 'evt.treaty', -1259, -1259, [(HIT, 'party', ''), (EGY, 'party', '')],
   'Hattusili III and Ramesses II made a treaty of peace, brotherhood and mutual defence, the earliest whose texts survive from both parties.',
   '哈图西里三世与拉美西斯二世订立和平、兄弟与互助之约，为双方文本皆存世之最早条约。', wikidata='Q253155', certainty='certain')
ev('Shalmaneser I\'s conquest of Hanigalbat', '沙尔马那塞尔一世征服哈尼加尔巴特', 'evt.annexation', -1260, -1260, [(ASY, 'party', ''), (MIT if not A3 else None, 'affected', 'end')],
   'Shalmaneser I defeated Shattuara II and his Hittite and Ahlamu allies, took the cities from Taidu to Irridu and made Hanigalbat an Assyrian province.',
   '沙尔马那塞尔一世败沙图阿拉二世及其赫梯与阿赫拉穆盟军，取自泰杜至伊里杜诸城，以哈尼加尔巴特为亚述行省。', src='enwiki;' + BMI)
ev('Battle of Nihriya', '尼赫里亚战役', 'evt.battle', -1237, -1237, [(HIT, 'party', ''), (ASY, 'party', '')],
   'Tukulti-Ninurta I of Assyria defeated Tudhaliya IV near Nihriya on the upper Tigris, ending Hittite claims east of the Euphrates.',
   '亚述之图库尔蒂-尼努尔塔一世于底格里斯河上游尼赫里亚附近败图达利亚四世，赫梯对幼发拉底河以东之主张告终。', wikidata='Q906834', certainty='disputed')
ev('Tudhaliya IV\'s conquest of Alashiya', '图达利亚四世征服阿拉西亚', 'evt.invasion', -1220, -1220, [(HIT, 'party', ''), (ALA, 'affected', 'phase')],
   'Tudhaliya IV seized the king of Alashiya with his family and made the land tributary (his inscription recopied under Suppiluliuma II).',
   '图达利亚四世擒阿拉西亚王及其家属，令其地纳贡（其铭文于苏庇路里乌玛二世时重抄）。', src='enwiki;' + ALB, certainty='disputed')
ev('Battles of Alashiya', '阿拉西亚之战', 'evt.battle', -1205, -1200, [(HIT, 'party', ''), (ALA, 'affected', '')],
   'Suppiluliuma II defeated the ships of Alashiya three times at sea and fought a landing on Cyprus, among the earliest recorded sea battles.',
   '苏庇路里乌玛二世三度于海上败阿拉西亚舰队，并登陆塞浦路斯作战，为最早见载之海战之一。', src='enwiki;' + ALB, certainty='disputed')
ev('Fall of Hattusa', '哈图沙陷落', 'evt.invasion', -1180, -1180, [(HIT, 'affected', 'end')],
   'Amid famine and the Late Bronze Age collapse the court left Hattusa under Suppiluliuma II; the emptied city was burned, perhaps by the Kaska, and the kingdom ended.',
   '饥荒与晚期青铜时代崩溃之中，苏庇路里乌玛二世时宫廷离弃哈图沙；空城被焚，或为卡斯卡人所为，王国终结。', certainty='disputed')

# ------------------------------------------------------------------ 8. records (exclusions.csv)
REC = [dict(name_en='Anatolian city-states of the kārum period (Kanesh before Pithana, Hattush, Zalpuwa, Wahshushana, Mama, Shalatuwar …)', name_zh='kārum时期安纳托利亚诸城邦（皮坦纳以前之卡内什、哈图什、扎尔普瓦、瓦赫舒沙纳、马马、沙拉图瓦尔……）',
            start=-1950, end=-1730, outcome='filter', region_id=WA, source='enwiki;' + KUZ, related_polity_id=KUN,
            reason_en='The kingdoms of the Old Assyrian Kanesh texts, each a "ruler" (rubā\'um) below the great ruler of Purushanda and, later, Anitta\'s great kingship; Kanesh had its own kings (Hurmili, Paḫanu, Inar, Warshama) before Pithana took it (R2 a: F2(a); none shown to hold others for about 25 years, F3) (S184 C024; S187)',
            reason_zh='古亚述卡内什文献所载诸王国，各为“统治者”（rubā\'um），位在普鲁山达之大统治者与后来阿尼塔之大王之下；皮坦纳取卡内什以前，卡内什有其诸王（胡尔米利、帕哈努、伊纳尔、瓦尔沙马）（R2 a：F2(a)；无证据表明其以他国为附属达约25年，F3）（S184 C024；S187）'),
       dict(name_en='Late Bronze Age Levantine kingdoms under Egypt, Mitanni and Hatti (Ugarit, Qatna under Naplimma to Akizzi, Kadesh, Nuhashshe, Alalakh–Mukish, Byblos, Tyre, Sidon, Jerusalem, Shechem, Gezer, Megiddo, Hazor …)', name_zh='埃及、米坦尼与赫梯治下之晚期青铜时代黎凡特诸王国（乌加里特、纳普利马至阿基齐之卡特纳、卡迭石、努哈谢、阿拉拉赫-穆基什、比布鲁斯、推罗、西顿、耶路撒冷、示剑、基色、米吉多、夏琐……）',
            start=-1550, end=-1180, outcome='filter', region_id=WA, source=W, related_polity_id=MIT,
            reason_en='More than 30 kings at once in the Amarna letters, vassals of Egypt, Mitanni or Hatti: rulers installed or confirmed by the overlord (Idrimi with Parattarna\'s consent), Egyptian commissioners and garrisons, Hittite treaties that gave Hatti their foreign relations (Ugarit, Amurru, Qatna under Idanda). R2 a admits only the great kings and F3; Qatna\'s Late Bronze kings (Naplimma, Sinadu, Adad-nirari, Idanda, Akizzi) wrote as servants of Pharaoh or held their throne under Mitanni and Hatti until Suppiluliuma I sacked the city (c. 1340) (S184 C036; S187)',
            reason_zh='阿马尔纳书信所见同时之王逾30，皆为埃及、米坦尼或赫梯之附庸：其统治者由宗主所立或认可（伊德里米得帕拉塔尔纳之许），有埃及专员与驻军，赫梯之约以其对外关系归赫梯（乌加里特、阿穆鲁、伊丹达之卡特纳）。R2 a仅纳入大王与F3；卡特纳晚期青铜时代诸王（纳普利马、西纳杜、阿达德-尼拉里、伊丹达、阿基齐）以法老之臣自称，或在米坦尼与赫梯之下保有王位，至苏庇路里乌玛一世洗劫其城（约前1340年）（S184 C036；S187）'),
       dict(name_en='Amurru under Abdi-Ashirta and Aziru', name_zh='阿卜迪-阿什尔塔与阿齐鲁治下之阿穆鲁', start=-1365, end=-1340, outcome='filter', region_id=WA, source=W, related_polity_id=HIT,
            reason_en='Tested by F3 (S184 C042): Abdi-Ashirta united the Habiru of the Akkar plain and his sons took Sumur and the hinterland of Byblos, but he styled himself Pharaoh\'s governor of Amurru, his hold on the other towns lasted about 20 years, and Aziru then made Amurru a Hittite vassal by treaty with Suppiluliuma I (c. 1340), with its foreign relations bound to Hatti (V3) until the collapse (F3 not met; S187)',
            reason_zh='依F3检验（S184 C042）：阿卜迪-阿什尔塔联合阿卡尔平原之哈比鲁，其诸子取苏穆尔与比布鲁斯腹地，然其自称法老之阿穆鲁总督，控制他城约20年，继而阿齐鲁与苏庇路里乌玛一世立约使阿穆鲁为赫梯附庸（约前1340年），其对外关系受赫梯约束（V3）直至崩溃（F3不成立；S187）')]
if not A1:
    REC.append(dict(name_en='Purushanda', name_zh='普鲁山达', start=-1880, end=-1730, outcome='i4', region_id=WA, source='enwiki;' + KUZ, related_polity_id=KUN,
                    reason_en='The kingdom of the "great ruler" of Purušhaddum in the Old Assyrian Kanesh texts (probably Acemhöyük), whose king submitted to Anitta; no ruler of Purushanda is named in any source, so it has no first named ruler to start from (S187 D1 b; S184 C027)',
                    reason_zh='古亚述卡内什文献中普鲁什哈杜姆“大统治者”之王国（或在阿杰姆丘），其王降于阿尼塔；普鲁山达之统治者无一见名于史料，故无首位具名统治者可为起始（S187 D1 b；S184 C027）'))
if not A5:
    REC.append(dict(name_en='Qatna after Amut-pi\'el II', name_zh='阿穆特-皮埃勒二世之后之卡特纳', start=-1750, end=-1650, outcome='defer', region_id=WA, source='enwiki;' + TQA, related_polity_id=QAT,
                    reason_en='The Middle Bronze kingdom of Qatna after the death of its last named king (c. 1750): no ruler is named until the Late Bronze Age, and Yarim-Lim III of Yamhad defeated it (c. 1650); deferred to the Stage 3 close (S187 D5 b)',
                    reason_zh='末位具名之王卒（约前1750年）后之中期青铜时代卡特纳王国：至晚期青铜时代无统治者见名，亚姆哈德之亚里姆-利姆三世败之（约前1650年）；暂缓至第三阶段收尾（S187 D5 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)
if A6:
    d.set_exclusion('X0627', outcome='filter', source='enwiki;buccellati_khana;' + BMI,
                    reason_en='After Samsu-iluna\'s victory (1723) Kashtiliashu was probably his deputy (V1); the later kings of the land of Hana (Sunuhru-Ammu, Ammi-madar, then after a gap Iddin-Kakka, Ishar-Lim, Iggid-Lim, Isih-Dagan, Hammurapih) are dated only by contract typology (Podany 2002), and Sinia and Qish-Addu were contemporaries of the Mitanni kings Saushtatar and Parattarna II, when Mitanni held the middle Euphrates; none was a great king or held other kingdoms as dependants for about 25 years (R2 a: F2(a), F3; settled with Mitanni in S187 D6 a)',
                    reason_zh='萨姆苏-伊卢纳得胜（前1723年）后，卡什提利亚舒或为其代理人（V1）；哈纳之地后期诸王（苏努赫鲁-阿穆、阿米-马达尔，中断后伊丁-卡卡、伊沙尔-利姆、伊吉德-利姆、伊西赫-达干、哈穆拉皮赫）仅依契约类型定年（波达尼2002年），西尼亚与基什-阿杜与米坦尼王绍什塔塔尔及帕拉塔尔纳二世同时，时米坦尼据幼发拉底河中游；无一为大王，亦无以他国为附属达约25年者（R2 a：F2(a)、F3；S187 D6 a随米坦尼裁定）',
                    reason='closed with Mitanni (S187 D6 a)')
else:
    d.set_exclusion('X0627', source='enwiki;buccellati_khana;' + BMI,
                    reason_en='After Samsu-iluna\'s victory (1723) Kashtiliashu was probably his deputy (V1); the later kings of the land of Hana (Sunuhru-Ammu, Ammi-madar, then after a gap Iddin-Kakka, Ishar-Lim, Iggid-Lim, Isih-Dagan, Hammurapih) are dated only by contract typology (Podany 2002), and Sinia and Qish-Addu were contemporaries of the Mitanni kings Saushtatar and Parattarna II; deferred to the Stage 3 close (S186 D6 a; S187 D6 b)',
                    reason_zh='萨姆苏-伊卢纳得胜（前1723年）后，卡什提利亚舒或为其代理人（V1）；哈纳之地后期诸王（苏努赫鲁-阿穆、阿米-马达尔，中断后伊丁-卡卡、伊沙尔-利姆、伊吉德-利姆、伊西赫-达干、哈穆拉皮赫）仅依契约类型定年（波达尼2002年），西尼亚与基什-阿杜与米坦尼王绍什塔塔尔及帕拉塔尔纳二世同时；暂缓至第三阶段收尾（S186 D6 a；S187 D6 b）',
                    reason='kept deferred (S187 D6 b)')

# ------------------------------------------------------------------ 9. administrations (W10): none — the Hittite appanages (Carchemish, Aleppo, Tarhuntassa) are parts of the Hittite polity

# ------------------------------------------------------------------ 10. relations
REL = [(YAM, MIT, 'merged_into', -1524, '', 'Mitanni took Halab after Ilim-Ilimma I\'s death.', '伊利姆-伊利马一世死后米坦尼取哈拉卜。', 'probable'),
       (ARZ, HIT, 'merged_into', -1316, '', 'Mursili II conquered Arzawa and divided the Arzawa lands into vassal kingdoms.', '穆尔西里二世征服阿尔萨瓦，分阿尔萨瓦诸地为附庸王国。', 'probable'),
       (KIZ, HIT, 'merged_into', KE, '', 'Kizzuwatna bound to Hatti by Sunassura\'s treaty (D4 a).' if A4 else 'The Hittite kings annexed Kizzuwatna (D4 b).', '苏纳苏拉之约使基祖瓦特纳附于赫梯（D4 a）。' if A4 else '赫梯诸王吞并基祖瓦特纳（D4 b）。', 'probable'),
       (KIZ, MIT, 'vassal_of', -1490, -1460, 'Pilliya and Sunassura stood in Mitanni\'s sphere (the treaty with Idrimi under Parattarna) while keeping treaties with Hatti.', '皮利亚与苏纳苏拉处于米坦尼之势力范围（与帕拉塔尔纳治下之伊德里米立约），同时与赫梯维持条约。', 'disputed')]
if A1:
    REL.append((PUR, KUN, 'merged_into', -1730, '', 'Purushanda\'s king submitted to Anitta.', '普鲁山达之王降于阿尼塔。', 'probable'))
if A2:
    REL.append((HIT, KUS, 'claims_succession_of', '', '', 'Hattusili I called himself "man of Kussara" and the Hittite scribes copied the Anitta text.', '哈图西里一世自称“库萨拉人”，赫梯书吏传抄阿尼塔文献。', 'probable'))
if not A3:
    REL += [(MIT, HIT, 'vassal_of', -1330, -1305, 'Shattiwaza a vassal of Suppiluliuma I by treaty (D3 b).', '沙提瓦扎依约为苏庇路里乌玛一世之附庸（D3 b）。', 'probable'),
            (MIT, ASY, 'vassal_of', -1305, -1260, 'Shattuara I took an oath as Adad-nirari I\'s vassal and paid tribute; his successors rebelled (D3 b).', '沙图阿拉一世向阿达德-尼拉里一世立誓为附庸并纳贡；其后继者叛（D3 b）。', 'disputed'),
            (MIT, ASY, 'merged_into', -1260, '', 'Shalmaneser I made Hanigalbat an Assyrian province (D3 b).', '沙尔马那塞尔一世以哈尼加尔巴特为亚述行省（D3 b）。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(HIT, 'Hittites', 'same', 'Q5406', 'Snapshots 1600–1151 BCE (58.9–321.6 thousand km²); the data has c. ' + ('1650' if A2 else '1750') + '–1180 BCE (date_check: start ' + ('50' if A2 else '150') + ' years late, end 29 years later in Cliopatria)',
   '快照前1600—前1151年（5.89万至32.16万平方公里）；本数据为约前' + ('1650' if A2 else '1750') + '—前1180年（date_check：起始晚' + ('50' if A2 else '150') + '年，Cliopatria之终止晚29年）')
CW(MIT, 'Mitanni', 'same', 'Q178665', f'Snapshots 1500–1241 BCE (189.1, 181.3 and 48.7 thousand km²; the last is Hanigalbat); the data has c. {-MS}–{-ME} BCE (date_check: start {-MS - 1500} years earlier and end {-ME - 1241} years earlier in the data)',
   f'快照前1500—前1241年（18.91万、18.13万与4.87万平方公里；末者为哈尼加尔巴特）；本数据为约前{-MS}—前{-ME}年（date_check：本数据起始早{-MS - 1500}年，终止早{-ME - 1241}年）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (A C A A A B), #6 Western Qin (typical small state);
#     the Old Babylonian Empire under Hammurabi and the Kassites (S186) for the Bronze Age great kings; small kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
CT = g('C', 'Bronze-working, chariots and fortification standard for the region.', '青铜冶炼、战车与筑城为本地区通行技术。')
SC = g('C', 'Palace economy with dependent labour; literacy confined to scribes.', '王宫经济与依附劳力；识字限于书吏。')
CU = g('C', 'Palace and temple building in the common tradition.', '王宫与神庙营建，属共同传统。')
GC = g('C', 'Hereditary kingship with governors and vassal oaths.', '世袭王权，设总督，以誓约统附庸。')
EC = g('C', 'Farming and herding with palace trade.', '农牧与王宫贸易。')
RT = {}
RT[YAM] = [CC(g('B', 'Trade between Mesopotamia, Anatolia and the coast through Emar and Alalakh.', '经埃马尔与阿拉拉赫之美索不达米亚、安纳托利亚与沿海贸易。'), g('B', 'Held off Mari, Qatna and Shamshi-Adad.', '抵御马里、卡特纳与沙姆希-阿达德。'), CU, CT, GC, SC),
           CC(g('B', 'Copper and caravan trade secured by the Babylon alliance.', '与巴比伦结盟以保铜与商队贸易。'), g('A', 'Twenty kings followed Yarim-Lim; armies sent to Der and Babylon.', '二十王追随亚里姆-利姆；遣军至德尔与巴比伦。'),
              g('B', 'The Yamhad style and Aegean painters at Alalakh.', '亚姆哈德风格与阿拉拉赫之爱琴画师。'), CT, g('B', 'Great king over vassal kingdoms with an appanage at Alalakh.', '大王统附庸诸国，以阿拉拉赫为封地。'), SC),
           CC(g('B', 'Copper from Cyprus and Anatolia through its markets.', '其市场转运塞浦路斯与安纳托利亚之铜。'), g('B', 'Yarim-Lim III defeated Qatna.', '亚里姆-利姆三世败卡特纳。'), CU, CT, g('B', 'Still great kings, though Alalakh drifted away.', '仍为大王，然阿拉拉赫渐离。'), SC),
           CC(EC, g('C', 'Lost its allies; withstood one Hittite siege.', '失其盟国；挡住一次赫梯之围。'), CU, CT, g('C', 'No longer a great king.', '不复为大王。'), SC),
           CC(EC, le('C', 'no recorded wars until Mitanni.', '至米坦尼前无战争记载。'), le('C', 'seals of the kings only.', '仅存诸王印章。'), CT, le('C', 'kings known by name only.', '诸王仅存其名。'), SC)]
RT[ARZ] = ([CC(EC, le('C', 'a rising against Ammuna.', '参与反阿穆纳之起事。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'no ruler named.', '无统治者见名。'), SC)] if A1 else []) + [
           CC(EC, g('C', 'Kupanta-Kurunta repelled Madduwatta.', '库潘塔-库伦塔击退马杜瓦塔。'), le('C', 'no records of its own.', '无自身记载。'), CT, GC, SC),
           CC(g('C', 'Aegean contacts at Apasa.', '阿帕沙之爱琴联系。'), g('B', 'Overran the Hittite Lower Land.', '席卷赫梯下地。'), le('C', 'two letters in Hittite.', '两封赫梯语书信。'), CT,
              g('B', 'Led the Arzawa lands; treated with Egypt as a great king.', '统领阿尔萨瓦诸地；以大王身份与埃及往来。'), SC)]
HO = g('B', 'Royal archives in Hittite, Akkadian, Luwian and Hurrian.', '赫梯语、阿卡德语、卢维语与胡里安语之王室档案。')
RT[HIT] = ([CC(EC, g('B', 'Anitta took Hattusa, Zalpuwa and Purushanda.', '阿尼塔取哈图沙、扎尔普瓦与普鲁山达。'), g('C', 'The Anitta text, the oldest in Hittite.', '阿尼塔文献，最古之赫梯语文献。'), CT, le('C', 'an unrecorded century follows.', '其后百年无载。'), SC)] if not A2 else []) + [
           CC(g('B', 'Plunder and tribute from Syria; silver of the Taurus.', '叙利亚之战利品与贡赋；托罗斯山之银。'), g('A', 'Took Halab and sacked Babylon.', '取哈拉卜，洗劫巴比伦。'),
              g('B', 'Hattusili I\'s annals and testament; Telipinu\'s edict.', '哈图西里一世之年代记与遗诏；铁利皮努诏令。'), CT, g('B', 'Royal council (panku) and a written succession law.', '王族会议（潘库）与成文继承法。'), SC),
           CC(EC, g('C', 'Lost Kizzuwatna and Syria; treaties instead of wars.', '失基祖瓦特纳与叙利亚；以约代战。'), CU, CT, g('C', 'Weak kings and short reigns.', '诸王孱弱，在位短暂。'), SC),
           CC(EC, g('B', 'Assuwa and Kizzuwatna won, then invasions from all sides.', '得阿苏瓦与基祖瓦特纳，继而四面受侵。'), HO, CT, g('B', 'Vassal treaties and frontier governors.', '附庸条约与边境总督。'), SC),
           CC(g('B', 'Tribute of Syria and Arzawa; the Ugarit trade.', '叙利亚与阿尔萨瓦之贡赋；乌加里特贸易。'), g('A', 'Destroyed Mitanni and conquered Arzawa.', '灭米坦尼，征服阿尔萨瓦。'), HO,
              g('B', 'Chariotry and the Kikkuli horse-training texts.', '战车与基库利驯马文献。'), g('B', 'Appanage kings at Carchemish and Aleppo; vassal treaties.', '卡尔凯美什与阿勒颇之封王；附庸条约。'), SC),
           CC(g('B', 'Grain imports from Egypt through Ugarit; Taurus silver.', '经乌加里特自埃及输入粮食；托罗斯山之银。'), g('A', 'Kadesh fought to a draw against Ramesses II.', '卡迭石与拉美西斯二世战成平局。'),
              g('A', 'Yazılıkaya reliefs and the first parity peace treaty.', '亚泽勒卡亚浮雕与首部对等和约。'), g('B', 'Iron working and fortified Hattusa.', '炼铁与设防之哈图沙。'),
              g('B', 'An empire of vassal treaties and diplomacy.', '以附庸条约与外交维系之帝国。'), SC),
           CC(g('C', 'Famine and grain shipments begged from Ugarit.', '饥荒，求粮于乌加里特。'), g('B', 'Sea victories off Alashiya.', '阿拉西亚外海之海战胜利。'), CU, CT, g('C', 'Vassals breaking away; Tarhuntassa a rival.', '附庸离散；塔尔浑塔沙相抗。'), SC)]
RT[MIT] = [CC(EC, le('C', 'Hurrians fought Hattusili I.', '胡里安人与哈图西里一世交战。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'little known of the government.', '政府所知甚少。'), SC),
           CC(g('B', 'Tribute of Syria, Assur and Arrapha; Nuzi\'s estates.', '叙利亚、亚述城与阿拉法之贡赋；努济之庄园。'), g('A', 'Ruled from the Mediterranean to the Zagros; sacked Assur.', '统治自地中海至扎格罗斯山；洗劫亚述城。'),
              g('B', 'Hurrian art: Nuzi ware and Shaushtatar\'s seal.', '胡里安艺术：努济陶与绍什塔塔尔之印。'), g('B', 'Chariot warfare and horse training of the maryannu.', '马里亚努之战车战与驯马。'), g('B', 'Great king over vassal kings from Alalakh to Arrapha.', '大王统自阿拉拉赫至阿拉法之附庸诸王。'), SC),
           CC(g('B', 'Gold from Egypt in exchange for princesses.', '以公主易埃及之金。'), g('B', 'Held Syria in peace with Egypt.', '与埃及和平而保叙利亚。'), g('B', 'Hurrian the language of royal letters.', '胡里安语为王室书信之语言。'), CT, GC, SC),
           CC(EC, g('D', 'Lost Syria and Washukanni to Suppiluliuma I.', '失叙利亚与瓦舒卡尼于苏庇路里乌玛一世。'), g('B', 'Tushratta\'s Hurrian and Akkadian letters.', '图什拉塔之胡里安语与阿卡德语书信。'), CT, g('D', 'Murder of the king and rival kings.', '国王遇弑，诸王争立。'), SC)] + (
          [] if A3 else [CC(EC, g('C', 'Revolts against Assyria, each crushed.', '反亚述之叛，皆被平定。'), CU, CT, g('C', 'Vassal kings of Hatti, then of Assyria.', '先后为赫梯与亚述之附庸王。'), SC)])
RT[QAT] = [CC(g('B', 'The Palmyra route to Mari; elephant ivory.', '通往马里之帕尔米拉商路；象牙。'), g('B', 'Wars with Yamhad; Hazor and Amurru as vassals.', '与亚姆哈德交战；以夏琐与阿穆鲁为附庸。'), g('B', 'The royal palace and hypogeum of Qatna.', '卡特纳王宫与王陵地宫。'), CT, g('B', 'Great king over vassal kings.', '大王统附庸诸王。'), SC),
           CC(g('C', 'The Palmyra trade lost to Yamhad\'s routes.', '帕尔米拉贸易为亚姆哈德之路所夺。'), g('C', 'Yielded to Yamhad.', '屈从亚姆哈德。'), CU, CT, GC, SC)]
RT[KIZ] = [CC(g('B', 'Taurus silver and the Cilician plain.', '托罗斯山之银与奇里乞亚平原。'), le('C', 'no recorded wars.', '无战争记载。'), g('B', 'Hurrian and Luwian rituals later taken into Hittite religion.', '后为赫梯宗教所吸收之胡里安与卢维仪式。'), CT, g('B', 'Treaties as an equal with Hatti.', '与赫梯平等立约。'), SC),
           CC(g('B', 'Taurus silver and the Cilician plain.', '托罗斯山之银与奇里乞亚平原。'), le('C', 'no recorded wars.', '无战争记载。'), g('B', 'Kummanni\'s cults of Hebat and Teshub.', '库曼尼之赫巴特与特舒卜祭祀。'), CT, g('C', 'Bound by treaties to Mitanni and Hatti.', '受与米坦尼及赫梯之约约束。'), SC)]
RT[ALA] = [CC(g('A', 'The copper of the eastern Mediterranean: hundreds of talents to Egypt.', '东地中海之铜：数百塔兰特输往埃及。'), le('C', 'ships against the Lukka raiders.', '以船御卢卡海盗。'), g('B', 'Cypro-Minoan writing and the Enkomi bronzes.', '塞浦路斯-米诺斯文字与恩科米青铜器。'), g('B', 'Copper smelting on an industrial scale.', '规模化炼铜。'), le('C', 'king and governor in the letters only.', '王与总督仅见于书信。'), SC),
           CC(g('B', 'Copper trade continued under Hittite pressure.', '赫梯压力下铜贸易持续。'), g('B', 'Fought the Hittite fleet three times.', '三度与赫梯舰队交战。'), g('B', 'Cypro-Minoan writing and the Enkomi bronzes.', '塞浦路斯-米诺斯文字与恩科米青铜器。'), g('B', 'Copper smelting on an industrial scale.', '规模化炼铜。'), le('C', 'king and governor in the letters only.', '王与总督仅见于书信。'), SC)]
if A1:
    RT[PUR] = [CC(g('B', 'Copper, silver and Assyrian trade at Acemhöyük.', '阿杰姆丘之铜、银与亚述贸易。'), le('C', 'surrendered to Anitta without battle.', '不战而降于阿尼塔。'), g('B', 'Palace ivories and seal impressions of Acemhöyük.', '阿杰姆丘王宫之象牙与印痕。'), CT, g('B', 'The only "great ruler" of the Kanesh texts.', '卡内什文献中唯一之“大统治者”。'), SC)]
if A2:
    RT[KUS] = [CC(EC, g('B', 'Anitta took Hattusa, Zalpuwa and Purushanda.', '阿尼塔取哈图沙、扎尔普瓦与普鲁山达。'), g('C', 'The Anitta text, the oldest in Hittite.', '阿尼塔文献，最古之赫梯语文献。'), CT, g('B', 'Anitta a great king over the lords of central Anatolia.', '阿尼塔为统领安纳托利亚中部诸主之大王。'), SC)]
RSRC = {YAM: 'enwiki;' + HFA, ARZ: 'enwiki;' + BAR, HIT: 'enwiki;' + BHI, MIT: 'enwiki;' + BMI, QAT: 'enwiki;' + TQA, KIZ: 'enwiki;' + TRA, ALA: 'enwiki;' + ALB}
if A1:
    RSRC[PUR] = 'enwiki;' + KUZ
if A2:
    RSRC[KUS] = 'enwiki;' + BAN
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

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
