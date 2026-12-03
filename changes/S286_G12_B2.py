"""S286 — S3-G12-B2: Egypt c. 1580–332 BCE — the New Kingdom with the Theban kingdom of the Seventeenth Dynasty (P00022), the Twenty-first
(P00040) and Twenty-second (P00055) Dynasties, the Twenty-third Dynasty at Thebes (P00063), the Twenty-fourth Dynasty at Sais (P00070), the
Twenty-sixth Dynasty (P00077) and the Twenty-eighth to Thirtieth Dynasties (P00093, P00100, P00101); the Theban high priests of Amun, the Third
Intermediate kingdoms and chiefdoms, Inaros and Khababash tested (S284 C012, C013, C021, C023); the rest of the Elam-reading check (S284 §4:
the 21st, 22nd, 26th and 28th–30th Dynasties). Standards v1.59.
Every ruler row checked against the English Wikipedia "List of pharaohs" (rendered tables, sections Seventeenth Dynasty to the Thirty-first
Dynasty's native rebels) and the infobox of each king's article, and against the king lists of UCL Digital Egypt for Universities (New Kingdom,
Third Intermediate Period, Late Period, First Persian Period, Late Dynastic Period, Second Persian Period), read in the built-in browser
(2026-11-24). Dates follow the low chronology of the data (UCL, the enwiki infoboxes) and are circa throughout.
Spans, merges (D5 a, D6 a), re-phasing, dated attributes, per-phase measures, events, names, records, two added polities (D2 a Hermopolis,
D4 a Khababash), relations, crosswalk (Cliopatria v0.21, cloned 2026-11-24) and ratings (rubric v2.1; no anchor in the batch). No flags
(none attested, §7c); no administrations (W10: the land passes from polity to polity, and the Kushite, Assyrian and Persian periods are
polities in the data).
PROPOSED 2026-11-24 (S286). Report notes/sessions/2026-11-24-S286-G12-B2.md. Template: changes/S285_G12_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Theban high priests of Amun, c. 1080–943 (S284 C012): 'a' recorded i5_v3 (they dated by the Tanite kings' years, intermarried
     with them and made no war or treaty of their own) | 'b' a polity "Theban theocracy" for the years of royal title (Herihor, Pinedjem I).
  D2 The Third Intermediate kingdoms and chiefdoms (S284 C013): 'a' the Kingdom of Hermopolis added (Nimlot and Djehutyemhat, two
     successive kings in contemporary records; Nimlot king from c. 749, own war in Tefnakht's coalition, submitted to Piye 728);
     Herakleopolis and Leontopolis recorded i4 (one king each); the Great Chiefs of the Ma i5_v3 | 'b' Hermopolis recorded i4 too.
  D3 Inaros and the elder Amyrtaeus, 460–449 (S284 C021): 'a' recorded i3 (no state proclaimed: "king of the Libyans", the Persian
     garrison held the White Wall of Memphis throughout) | 'b' a polity 460–454.
  D4 Khababash, c. 338–336 (S284 C023): 'a' a polity (pharaoh dated by his years 1 and 2 at Thebes and Memphis) | 'b' recorded i3.
  D5 The Twenty-first → Twenty-second Dynasty cut against the Elam reading: 'a' merged (P00055 into P00040, 1077–712; Shoshenq I's
     peaceful accession is an internal succession inside the Third Intermediate Period, as the Twelfth Dynasty inside the Middle Kingdom,
     S285) | 'b' the S33 cut stands.
  D6 The Twenty-eighth → Twenty-ninth → Thirtieth Dynasty cuts against the Elam reading: 'a' merged (P00100 and P00101 into P00093,
     404–343; usurpations by generals of the same state, which UCL treats as one "Late Dynastic Period") | 'b' the S33 cuts stand.
Run from the repo root:  python changes/S286_G12_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S286')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
NK, D21, D22, D23, D24, D26, D28, D29, D30 = 'P00022', 'P00040', 'P00055', 'P00063', 'P00070', 'P00077', 'P00093', 'P00100', 'P00101'
KUSH, ACH, PTO = 'P00066', 'P00085', 'P00108'
TAG = ('S3-G12-B2 (S286): ', 'S3-G12-B2（S286）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
PH_T, QR = 'title.pharaoh', 'title.queen_regent'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    LP=('enwiki_pharaohs_g12b2', 'English Wikipedia, "List of pharaohs" (sections Seventeenth Dynasty to Thirty-first Dynasty, rendered tables), the '
        'infoboxes of 115 king articles, and the introductions of "Seventeenth Dynasty of Egypt", "New Kingdom of Egypt", "Eighteenth Dynasty of Egypt", '
        '"Amarna Period", "Nineteenth Dynasty of Egypt", "Twentieth Dynasty of Egypt", "Third Intermediate Period of Egypt", "Twenty-first Dynasty of '
        'Egypt", "High Priest of Amun", "Twenty-second Dynasty of Egypt", "Twenty-third Dynasty of Egypt", "Twenty-fourth Dynasty of Egypt", "Late Period of '
        'Egypt", "Twenty-sixth Dynasty of Egypt", "Twenty-seventh Dynasty of Egypt", "Twenty-eighth Dynasty of Egypt", "Twenty-ninth Dynasty of Egypt", '
        '"Thirtieth Dynasty of Egypt", "Inaros II", "Khabash", "Nimlot of Hermopolis", "Djehutyemhat", "Peftjauawybast", "Iuput II", "Herihor", "Pinedjem I", '
        '"Necho I" (read through the API in the built-in browser, S286)', 'https://en.wikipedia.org/wiki/List_of_pharaohs',
        'The Seventeenth Dynasty c. 1580–1550 (Rahotep to Kamose); the New Kingdom c. 1550–1077 (Eighteenth to Twentieth Dynasties); the Third '
        'Intermediate Period from the death of Ramesses XI (1077) to 664; the Twenty-first Dynasty 1077–943 at Tanis with the high priests of Amun ruling '
        'Upper Egypt; Shoshenq I (943–922), nephew of Osorkon the Elder and son-in-law of Psusennes II; the Theban line of the Twenty-third Dynasty '
        '(Takelot II to Ini) and the local kings of Herakleopolis, Hermopolis and Leontopolis on Piye\'s stela; the Twenty-fourth Dynasty (Tefnakht, '
        'Bakenranef, 727–712); the Twenty-sixth Dynasty 664–525; Amyrtaeus 404–399, the Twenty-ninth Dynasty 399–380, the Thirtieth 380–343; Inaros '
        '(c. 460–454) and Khabash (c. 338–336; a demotic contract of his year 1 at Thebes, an Apis sarcophagus of his year 2).'),
    UC=('ucl_digitalegypt_kings_late', 'UCL, Digital Egypt for Universities, chronology: "Kings of the New Kingdom", "Third Intermediate Period" (kings and '
        'the introduction "Egypt in the Third Intermediate Period"), "Late Period" (Dynasty 26), "27th Dynasty", "Late Dynastic Kings" and "Late Dynastic '
        'Period", "Second Persian Period" (kings and introduction) (read in the built-in browser, S286)',
        'https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/index.html',
        'The independent list for every row: Dynasty 18 1550–1292 (Ahmose 1550–1525 … Horemheb 1319–1292), 19 1292–1185, 20 1186–1069; Dynasty 21 '
        '1070/69–946/45 with the high priests of Amun "ruling almost independently in Upper Egypt"; Sheshonq I "established direct control over the entire '
        'country"; after Osorkon II "Egypt is no longer united": the Tanite kings and the Upper Egyptian line (Horsiese, Takelot II, Padibast, Iuput I, '
        'Sheshonq IV, Osorkon III, Takelot III, Rudamun, Ini); Dynasty 23 "numerous local kings"; Dynasty 24 727–715; Dynasty 26 664–525; Dynasties 28–30 '
        'as one "Late Dynastic Period" (404–343: Amyrtaeus, Nefaarud, Hakor, Nakhtnebef, Djedher, Nakhthorhebyt); Khababash (about 338/37–336/35), "an '
        'Egyptian rebel against the Persians, who ruled parts of Egypt for about two years".'),
    PY=('ritner_piye_stela', 'The Stela of Piye (Cairo JE 48862, 47086–47089), translated by R. K. Ritner, attalus.org "Egyptian Texts 8.1" (search '
        'extract, S286)', 'https://www.attalus.org/egypt/piye.html',
        'The list of the counts and kings of Lower Egypt: "King Namlot and King Iuput, Chief of the Ma, Sheshonq, of Busiris, Great Chief of the Ma …"; '
        'Namlot of Hermopolis "has gone to be a subordinate at Tefnakht\'s heels, having shrugged off allegiance to His Majesty". Independent source for '
        'the Third Intermediate kings and chiefs (D2).'),
    PF=('uca_peftjauawybast', '"Peftjauawybast, king of Nen-nesut", repositorio.uca.edu.ar (Pontificia Universidad Católica Argentina) (search extract, '
        'S286)', 'https://repositorio.uca.edu.ar/bitstream/123456789/7223/1/peftjauawybast-king-nen-nesut.pdf',
        'Piye\'s Victory Stela names "no less than four northern kings" (Nimlot, Osorkon, Iuput and Peftjauawybast) besides the chiefs; Peftjauawybast '
        'of Herakleopolis was "a loyal vassal of Piye", besieged by Tefnakht\'s army.'),
    BR=('britannica_egypt_achaemenid', 'Encyclopaedia Britannica, "ancient Egypt: Egypt under Achaemenid rule" and "Inaros" (search extracts, S286)',
        'https://www.britannica.com/place/ancient-Egypt/Egypt-under-Achaemenid-rule',
        'The revolt after Xerxes\' murder "was led by a dynast, Inaros, who acquired control over the delta and was supported by Athenian forces"; '
        'Inaros was crucified in 454 "when they regained control of most of the delta"; the attack of 350 was repulsed and Egypt reconquered in 343.'),
    TH=('thucydides_1_104', 'Thucydides, History of the Peloponnesian War 1.104 and 1.109–110 (Perseus, search extract, S286)',
        'https://fgh.perseids.org/read/greekLit/tlg0003/tlg001/1st1K-eng1/1.104.1-1.104.2',
        'Inaros, son of Psammetichus, "a Libyan and king of the Libyans who are adjacent to Egypt", setting out from Mareia "caused the greater part of '
        'Egypt to revolt" (460); the Athenians took two parts of Memphis and besieged the White Wall. With the JHS article on Philochoros (Cambridge Core): '
        'Amyrtaios, "king in the marshes", fought on after Inaros\'s capture until about 450.'),
    JZ=('janzen_egypt_population', 'M. Janzen, "Ancient Egypt Population Estimates: Slaves and Citizens", TheTorah.com (2016) (search extract, S286)',
        'https://thetorah.com/article/ancient-egypt-population-estimates-slaves-and-citizens',
        'New Kingdom population about 2.5–3 million (after Butzer); D. O\'Connor 2.9–4.5 million in the New Kingdom. Independent source for the New '
        'Kingdom population range.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SN, ZK = 'snape_population_butzer', 'zakrzewski_2003'
SRCW = ';'.join((W, LP, UC))

for pid_, f_, nm in [('place.akhetaten', dict(en='Akhetaten', zh='埃赫塔吞', note_en='Royal city founded by Akhenaten (c. 1346), abandoned after his death',
                                                 note_zh='阿肯那顿所建王城（约前1346年），其卒后废弃', modern_en='Amarna', modern_zh='阿马尔那', lat='27.645', lon='30.896',
                                                 wikidata='Q5736'), 'Amarna'),
                     ('place.pi_ramesses', dict(en='Pi-Ramesses', zh='培尔—拉美西斯', note_en='Residence of Ramesses II and his successors near Avaris',
                                                    note_zh='拉美西斯二世及其后诸王之居所，近阿瓦里斯', modern_en='Qantir', modern_zh='坎提尔', lat='30.799', lon='31.836',
                                                    wikidata='Q937930'), 'Pi-Ramesses'),
                     ('place.hermopolis', dict(en='Hermopolis', zh='赫尔莫波利斯', note_en='Khemenu, capital of the Hare nome (15th of Upper Egypt)',
                                                   note_zh='赫梅努，兔诺姆（上埃及第十五诺姆）首府', modern_en='el-Ashmunein', modern_zh='艾什穆奈因', lat='27.781',
                                                   lon='30.803', wikidata='Q732908'), 'Hermopolis')]:
    d.add_term('places', id=pid_, country='EGY', source=W, **f_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# edit_ops.merge() also re-joins touching union_members ranges of *other* polities (U0015, U0017, U0049, U0072 in the test run),
# dropping their notes and sources, and logs the joins under the kept ID. No polity of this batch is in a union, so the union table
# is restored after each merge and those log rows are dropped (S286; reported for an edit_ops fix).
def safe_merge(keep, absorb, **kw):
    um = [dict(r) for r in d.t['union_members']]
    assert not any(r['polity_id'] in (keep, absorb) for r in um), (keep, absorb, 'in a union')
    n0 = len(d.log)
    d.merge(keep, absorb, **kw)
    d.t['union_members'] = um
    d.log[n0:] = [e for e in d.log[n0:] if e['op'] != 'join_union_member']
    k = 0
    for e in d.log:
        if e['session'] == d.session:
            k += 1; e['seq'] = str(k)
    d.seq = k


# ------------------------------------------------------------------ 1. merges (D5 a, D6 a), labels, spans
assert [(s['start'], s['end']) for s in d.spans(D21)] == [('-1077', '-943')]
assert [(s['start'], s['end']) for s in d.spans(D22)] == [('-943', '-716')]
safe_merge(D21, D22, reason_en='D5 a (S286): the Twenty-first and Twenty-second Dynasties are one polity under the Elam reading (S184 R1 a): Shoshenq I, '
        'Great Chief of the Ma, army commander, nephew of the Twenty-first Dynasty king Osorkon the Elder and son-in-law of Psusennes II, succeeded '
        'peacefully at Tanis (an internal succession, v1.11 R2); both dynasties fall inside the Third Intermediate Period',
        reason_zh='D5 a（S286）：依埃兰读法（S184 R1 a），第二十一与第二十二王朝为同一政体：舍顺克一世为马人大酋长、军队统帅，第二十一王朝老奥索尔孔之侄、普苏森尼斯二世之婿，'
        '于塔尼斯和平继位（内部继承，v1.11 R2）；两王朝均在第三中间期之内', source=SRCW)
d.join_spans(D21, source=SRCW, reason='D5 a: the merged dynasties touch at 943')
assert [(s['start'], s['end']) for s in d.spans(D28)] == [('-404', '-398')]
assert [(s['start'], s['end']) for s in d.spans(D29)] == [('-398', '-380')]
assert [(s['start'], s['end']) for s in d.spans(D30)] == [('-380', '-343')]
for absorb, en_, zh_ in [(D29, 'Nepherites I of Mendes, a general, captured and executed Amyrtaeus and took the existing state with its capital at Memphis',
                          '门德斯之尼斐利提斯一世以将领身份俘杀阿米尔塔伊奥斯，取得既有国家及其孟菲斯都城'),
                         (D30, 'Nectanebo I of Sebennytos, a general, overthrew Nepherites II and took the existing state',
                          '塞本尼托斯之内克塔内布一世以将领身份推翻尼斐利提斯二世，取得既有国家')]:
    safe_merge(D28, absorb, reason_en=f'D6 a (S286): the Twenty-eighth to Thirtieth Dynasties are one polity under the Elam reading (S184 R1 a): {en_} (an '
            'internal takeover, v1.11 R2); UCL treats 404–343 as one "Late Dynastic Period"',
            reason_zh=f'D6 a（S286）：依埃兰读法（S184 R1 a），第二十八至第三十王朝为同一政体：{zh_}（内部夺权，v1.11 R2）；UCL以前404—前343年为同一“晚期王朝时期”', source=SRCW)
d.join_spans(D28, source=SRCW, reason='D6 a: the merged dynasties touch at 398 and 380')
assert [(s['start'], s['end']) for s in d.spans(D21)] == [('-1077', '-716')], d.spans(D21)
assert [(s['start'], s['end']) for s in d.spans(D28)] == [('-404', '-343')], d.spans(D28)
d.delete_relation(D28, PTO, 'succeeded_by', '', reason='the Ptolemies followed the Persian reconquest (343) and Alexander, not the Thirtieth Dynasty; '
                  'replaced by the Persian conquest (merged_into the Achaemenid Empire)', source=SRCW)

d.set_polity(NK, source=SRCW, enwiki='New Kingdom of Egypt', wikidata='Q180568')
d.set_polity(D21, source=SRCW, name_en='Twenty-first and Twenty-second Dynasties of Egypt', name_zh='古埃及（第二十一至第二十二王朝）',
             enwiki='Twenty-first Dynasty of Egypt', wikidata='Q748151')
d.set_polity(D23, source=SRCW, enwiki='Twenty-third Dynasty of Egypt', wikidata='Q748170', founder_en='Takelot II', founder_zh='塔克洛特二世')
d.set_polity(D24, source=SRCW, enwiki='Twenty-fourth Dynasty of Egypt', wikidata='Q754749')
d.set_polity(D26, source=SRCW, enwiki='Twenty-sixth Dynasty of Egypt', wikidata='Q662410')
d.set_polity(D28, source=SRCW, name_en='Twenty-eighth to Thirtieth Dynasties of Egypt', name_zh='古埃及（第二十八至第三十王朝）',
             enwiki='Twenty-eighth Dynasty of Egypt', wikidata='Q833118', founder_zh='阿米尔塔伊奥斯')

assert [(s['start'], s['end']) for s in d.spans(NK)] == [('-1580', '-1077')]
d.set_span(NK, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Theban kingdom of the Seventeenth Dynasty (from Rahotep, c. 1580), whose last kings Seqenenre Tao and Kamose fought the '
           'Hyksos, and the New Kingdom that Kamose\'s brother Ahmose I founded by taking Avaris and reuniting Egypt (c. 1550; S33: one house, the '
           'Seventeenth Dynasty kept inside it). The Eighteenth to Twentieth Dynasties followed by internal succession (Horemheb, the general chosen by Ay\'s '
           'court; Ramesses I, Horemheb\'s vizier and heir; Setnakhte, probably of the royal house), so they are phases (v1.11 R2). The empire reached the '
           'Euphrates and the Fourth Cataract. Ends with the death of Ramesses XI (c. 1077), when Smendes, governor of the north, took the throne at Tanis '
           'while the high priests of Amun governed the Thebaid: historiography begins the Third Intermediate Period there, so the S33 cut stands (S284 §4).',
           note_zh=TAG[1] + '第十七王朝之底比斯王国（自拉霍特普，约前1580年），其末王塞格嫩拉·陶与卡摩斯抗击希克索斯；卡摩斯之弟雅赫摩斯一世攻取阿瓦里斯、重新统一埃及而建新王国'
           '（约前1550年；S33：同一王室，第十七王朝并入）。第十八至第二十王朝以内部继承相续（霍伦赫布为阿伊朝廷所择之将领；拉美西斯一世为霍伦赫布之维齐尔与继承人；塞特纳赫特或出王室），'
           '故为阶段（v1.11 R2）。帝国远及幼发拉底河与第四瀑布。以拉美西斯十一世卒（约前1077年）终：北方总督斯门代斯于塔尼斯登基，阿蒙大祭司治理底比斯地区，史学自此起算第三中间期，'
           '故S33之切分保留（S284 §4）。')
d.set_span(D21, 1, end='-712', start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The kingdom of the Twenty-first and Twenty-second Dynasties at Tanis (D5 a). Smendes, governor of Lower Egypt under Ramesses XI, '
           'took the throne at his death (c. 1077); the high priests of Amun, a branch of the same military family of Libyan origin, governed Upper Egypt '
           'and dated their documents by the Tanite kings\' years (recorded i5_v3, D1 a). Shoshenq I, Great Chief of the Ma at Bubastis, army commander, '
           'nephew of Osorkon the Elder and son-in-law of Psusennes II, succeeded peacefully (c. 943) and brought Thebes under direct control by '
           'appointing his son high priest; the Elam reading (S184 R1 a) makes this an internal succession and a phase. From Takelot II\'s rule at Thebes '
           '(c. 834) the kingdom held only the Delta and Memphis (the Upper Egyptian line is P00063), and the Great Chiefs of the Ma ruled their towns '
           'under it. Ends when the Kushites under Shabaka took Lower Egypt (c. 712); Osorkon IV, last attested in 716, had submitted to Piye in 728 but '
           'kept his own diplomacy (a gift to Sargon II in 716). The S33 polity P00055 (the Twenty-second Dynasty, from 943) is retired into this one.',
           note_zh=TAG[1] + '塔尼斯之第二十一、第二十二王朝王国（D5 a）。斯门代斯为拉美西斯十一世之下埃及总督，于其卒时登基（约前1077年）；阿蒙大祭司出同一利比亚裔军人家族之一支，'
           '治理上埃及，其文书以塔尼斯诸王纪年（记为i5_v3，D1 a）。舍顺克一世为布巴斯提斯之马人大酋长、军队统帅、老奥索尔孔之侄、普苏森尼斯二世之婿，和平继位（约前943年），'
           '并以其子为大祭司而直辖底比斯；依埃兰读法（S184 R1 a）此为内部继承，即阶段。自塔克洛特二世据底比斯（约前834年）起王国仅有三角洲与孟菲斯（上埃及一系为P00063），'
           '马人大酋长于其下统治各城。以沙巴卡统率之库施人攻取下埃及（约前712年）终；奥索尔孔四世末见于前716年，前728年曾臣服皮耶，然仍自行外交（前716年致礼萨尔贡二世）。'
           'S33之政体P00055（第二十二王朝，自前943年）并入本政体并停用。')
d.set_span(D23, 1, start='-834', end='-730', start_precision=CI, end_precision=CI, certainty=DI, source=SRCW,
           note_en=TAG[0] + 'The Twenty-third Dynasty as the Upper Egyptian line of Libyan kings at Thebes (UCL; enwiki\'s list): from Takelot II (c. 834; '
           'UCL c. 841), whose son Osorkon fought the Theban rebels, through the rival Pedubast I and Shoshenq VI, Osorkon III, Takelot III, Rudamun and '
           'Ini, ruling from Herakleopolis to Elephantine. The older view placing a dynasty at Leontopolis (Kitchen) is not followed; Harsiese, a rival king '
           'at Thebes c. 870–860, preceded the line. Ends when the Kushites took Thebes, where Kashta\'s daughter Amenirdis I became God\'s Wife of Amun '
           '(c. 730; UCL\'s last date for Ini). Peftjauawybast of Herakleopolis, Rudamun\'s son-in-law, and Iuput II of Leontopolis are recorded i4 (D2 a). '
           'Dates disputed.',
           note_zh=TAG[1] + '第二十三王朝为底比斯之利比亚裔上埃及王系（UCL；英文维基列表）：自塔克洛特二世（约前834年；UCL约前841年），其子奥索尔孔征讨底比斯叛众，历对立之'
           '佩杜巴斯特一世与舍顺克六世、奥索尔孔三世、塔克洛特三世、鲁达蒙与伊尼，统治自赫拉克利奥波利斯至象岛。旧说置一王朝于勒翁托波利斯（基钦），不从；约前870—前860年底比斯'
           '之对立王哈尔西斯在此系之前。以库施人取得底比斯、卡施塔之女阿蒙尼尔迪斯一世为阿蒙神妻（约前730年；UCL伊尼之末年）终。鲁达蒙之婿、赫拉克利奥波利斯之佩夫特贾瓦伊巴斯特与'
           '勒翁托波利斯之伊乌普特二世记为i4（D2 a）。年代有争议。')
d.set_span(D24, 1, end='-712', start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Twenty-fourth Dynasty at Sais: Tefnakht, Chief of the Ma and "Great Chief of the West", held the western Delta and Memphis '
           'from c. 732 (UCL: about 740), led the coalition that Piye defeated (728) and took the royal titles (c. 727); his successor Bakenranef '
           '(Bocchoris) was killed by the Kushite Shabaka (c. 712; enwiki 718–712, UCL 722–712; the S33 end of 720 moved). The Saite princes who followed '
           'under the Kushite and Assyrian kings are recorded i5_v3; the Twenty-sixth Dynasty (P00077) is a new polity after more than 25 years (§3.3).',
           note_zh=TAG[1] + '塞易斯之第二十四王朝：特夫纳克特为马人酋长、“西方大酋长”，约前732年起（UCL：约前740年）据西三角洲与孟菲斯，率联军为皮耶所败（前728年），继而称王'
           '（约前727年）；其继承者巴肯拉内夫（波克霍利斯）为库施之沙巴卡所杀（约前712年；英文维基前718—前712年，UCL前722—前712年；S33之止年前720年移后）。其后库施与亚述诸王治下之'
           '塞易斯王公记为i5_v3；第二十六王朝（P00077）相隔逾25年，为新政体（§3.3）。')
assert [(s['start'], s['end']) for s in d.spans(D26)] == [('-664', '-525')]
d.set_span(D26, 1, start_precision=CI, end_precision='', certainty=C, source=SRCW,
           note_en=TAG[0] + 'The Twenty-sixth (Saite) Dynasty: Psamtik I, son of Necho I of Sais, succeeded as an Assyrian vassal king (664), reunified Egypt '
           'by his ninth year (656, the adoption of his daughter Nitocris at Thebes) and ended Assyrian suzerainty; vassal status with hereditary '
           'succession does not end a polity (I5, Rus model). Necho I and the Saite princes before him, installed or confirmed by the Kushite and Assyrian '
           'kings, are recorded i5_v3. Amasis, a general, seized the throne from Apries (570): an internal takeover and a phase (v1.11 R2). Ended by '
           'Cambyses II\'s conquest (525).',
           note_zh=TAG[1] + '第二十六（塞易斯）王朝：塞易斯之尼科一世之子普萨美提克一世以亚述附庸王继位（前664年），至其第九年（前656年，其女尼托克丽丝于底比斯受立）统一埃及，'
           '并结束亚述宗主权；世袭继承之附庸身份不终止政体（I5，罗斯模式）。尼科一世及其前之塞易斯王公为库施与亚述诸王所立或所认，记为i5_v3。将领雅赫摩斯二世自阿普里埃斯夺取王位'
           '（前570年）：内部夺权，为阶段（v1.11 R2）。为冈比西斯二世所灭（前525年）。')
d.set_span(D28, 1, end='-343', start_precision=CI, end_precision='', certainty=C, source=SRCW,
           note_en=TAG[0] + 'Independent Egypt of the Late Dynastic Period (UCL), 404–343 BCE (D6 a): Amyrtaeus of Sais revolted at the death of Darius II '
           '(404) and was recognised at Elephantine by 400; Nepherites I of Mendes, a general, captured and executed him (399); Nectanebo I of Sebennytos '
           'overthrew Nepherites II (380); Nectanebo II deposed his uncle Teos (360). The three dynasties are usurpations by generals of the same state, '
           'each keeping its institutions, so they are phases (v1.11 R2; the 29th → 30th change was already read as internal in S284). Persian attacks '
           'were repelled in 385–383, 373 and 351; ended by Artaxerxes III\'s reconquest (343). The S33 polities P00100 (from 398) and P00101 (from 380) are '
           'retired into this one.',
           note_zh=TAG[1] + '晚期王朝时期（UCL）之独立埃及，前404—前343年（D6 a）：塞易斯之阿米尔塔伊奥斯于大流士二世卒时起事（前404年），至前400年已为象岛所承认；门德斯之'
           '将领尼斐利提斯一世俘而杀之（前399年）；塞本尼托斯之内克塔内布一世推翻尼斐利提斯二世（前380年）；内克塔内布二世废其叔泰奥斯（前360年）。三王朝均为同一国家之将领篡位，'
           '各承其制度，故为阶段（v1.11 R2；第二十九至第三十王朝之更替于S284已读为内部）。前385—前383年、前373年与前351年击退波斯进攻；为阿尔塔薛西斯三世重新征服（前343年）所终。'
           'S33之政体P00100（自前398年）与P00101（自前380年）并入本政体并停用。')

# ------------------------------------------------------------------ 1b. added polities (D2 a Hermopolis, D4 a Khababash)
HER = d.add_polity(
    fields=dict(name_en='Kingdom of Hermopolis', name_zh='赫尔莫波利斯王国', region_id='reg.north_africa', present_day_codes='EGY', founder_en='Nimlot',
                founder_zh='尼姆罗特', evidence_tier='A', enwiki='Nimlot of Hermopolis'),
    spans=[dict(start=-749, end=-728, start_precision=CI, end_precision=CI, certainty=DI, source=';'.join((W, LP, PY, PF)),
                note_en=TAG[0] + 'Hermopolis (Khemenu) in Middle Egypt under its own kings (D2 a, S284 C013): Nimlot, probably a son of Osorkon III installed '
                'as governor (c. 754), proclaimed himself king (c. 749); he was Piye\'s nominal ally, then joined Tefnakht\'s coalition (own war), and '
                'submitted to Piye after a siege (728), who reconfirmed him as a vassal. Djehutyemhat, with the full royal titulary on a block statue and '
                'an amulet, followed him under Kushite rule (c. 725; enwiki\'s list gives the order the other way). Two successive kings in contemporary '
                'records pass the Levant I4 reading (S184 R3 a); V1–V3 pass until 728. Evidence tier A (I4 v1.24): first contemporary record 728 (Piye\'s '
                'Victory Stela), borderline (within 25 years of the midpoint; the stela and the kings\' own monuments are contemporary). Dates disputed.',
                note_zh=TAG[1] + '中埃及赫尔莫波利斯（赫梅努）之自有王系（D2 a，S284 C013）：尼姆罗特或为奥索尔孔三世之子，受立为总督（约前754年），自立为王（约前749年）；先为皮耶'
                '名义上之盟友，后加入特夫纳克特联军（自行作战），经围城后臣服皮耶（前728年），皮耶确认其为附庸。杰胡提姆哈特之完整王衔见于方形雕像与护身符，于库施统治下继之（约前725年；'
                '英文维基列表次序相反）。同时代记载有相继二王，符合黎凡特I4读法（S184 R3 a）；至前728年合于V1—V3。证据等级A（I4 v1.24）：最早同时代记载为前728年（皮耶胜利碑），'
                '属临界（距中点25年内；该碑与诸王自身之纪念物均为同时代）。年代有争议。')],
    phases=[P(-749, -728, 'The kingdom of Nimlot', '尼姆罗特之王国',
              'From Nimlot\'s assumption of the kingship (c. 749): the Hare nome of Middle Egypt under a king of the Libyan royal house, between Herakleopolis '
              'and the Theban line, until his submission to Piye (728).', '自尼姆罗特称王（约前749年）起：利比亚王室之王治下之中埃及兔诺姆，介于赫拉克利奥波利斯与底比斯王系之间，'
              '至其臣服皮耶（前728年）止。')],
    ratings={}, source=';'.join((W, LP, PY, PF)), reason_en='D2 a (S286): S284 C013 tested; two successive kings in contemporary records, own war until 728')
KHA = d.add_polity(
    fields=dict(name_en='Kingdom of Khababash', name_zh='哈巴巴什王国', region_id='reg.north_africa', present_day_codes='EGY', founder_en='Khababash',
                founder_zh='哈巴巴什', evidence_tier='A', enwiki='Khabash'),
    spans=[dict(start=-338, end=-336, start_precision=CI, end_precision=CI, certainty=DI, source=SRCW,
                note_en=TAG[0] + 'Khababash (Khabash), a pharaoh of non-Egyptian name, led a revolt against the second Persian occupation (D4 a, S284 C023): a '
                'demotic contract of his year 1 written at Thebes and an Apis sarcophagus of his year 2 at Saqqara show his rule from Memphis to Thebes, and '
                'Ptolemy\'s Satrap Stela (312) calls him "lord of both lands" who went as king to Buto. He held Egypt for about two years (UCL: about 338/37 '
                'to 336/35) until the Persians under Darius III recovered it; Alexander took Egypt from the Persians in 332. Passes I3 (a proclaimed king '
                'with a governed territory for about two years). Evidence tier A (I4 v1.24): first contemporary record his year 1 (the demotic contract). '
                'Dates disputed.',
                note_zh=TAG[1] + '哈巴巴什（哈巴什），名非埃及语之法老，领导反抗波斯第二次占领之起事（D4 a，S284 C023）：其第一年于底比斯所书之世俗体契约与第二年萨卡拉之阿皮斯石棺'
                '显示其统治自孟菲斯至底比斯，托勒密之《总督碑》（前312年）称其为“两地之主”，曾以王者身份赴布托。据有埃及约两年（UCL：约前338/37至前336/35年），至大流士三世治下之波斯人'
                '收复；前332年亚历山大自波斯人手中取得埃及。合于I3（称王并治理领土约两年）。证据等级A（I4 v1.24）：最早同时代记载为其第一年（世俗体契约）。年代有争议。')],
    phases=[P(-338, -336, 'Khababash\'s revolt', '哈巴巴什之起事',
              'From the revolt against Artaxerxes III\'s satrapy (c. 338): a pharaoh at Memphis recognised at Thebes, an Apis burial in his year 2, until the '
              'Persian recovery (c. 336).', '自反抗阿尔塔薛西斯三世之总督辖地起事（约前338年）起：孟菲斯之法老为底比斯所承认，其第二年葬阿皮斯神牛，至波斯收复（约前336年）止。',
              short=('the whole kingdom lasted about two years', '整个王国仅存约两年'))],
    ratings={}, source=SRCW, reason_en='D4 a (S286): S284 C023 tested; a proclaimed pharaoh dated by his years 1 and 2 with a governed territory (I3)')
NEW = (HER, KHA)
ALL = (NK, D21, D23, D24, D26, D28, HER, KHA)
SRC = {p: SRCW for p in ALL}
SRC[HER] = ';'.join((W, LP, PY, PF))

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[NK] = d.rephase(NK, [
    P(-1580, -1550, 'The Theban kingdom of the Seventeenth Dynasty', '第十七王朝之底比斯王国',
      'From Rahotep (c. 1580): Upper Egypt from Thebes beside the Hyksos of Avaris and Kerma in Nubia, the Coptos decree of Intef V, Seqenenre Tao\'s war '
      'and death against Apepi, Kamose\'s campaigns into Middle Egypt, until Ahmose I\'s accession (c. 1550).',
      '自拉霍特普（约前1580年）起：以底比斯据上埃及，北邻阿瓦里斯之希克索斯、南邻努比亚之凯尔迈，因特夫五世之科普托斯敕令，塞格嫩拉·陶与阿佩皮交战而死，卡摩斯进军中埃及，'
      '至雅赫摩斯一世即位（约前1550年）止。'),
    P(-1550, -1479, 'Reunification and the early Eighteenth Dynasty', '重新统一与第十八王朝前期',
      'From Ahmose I\'s accession (c. 1550; Ph3: the expulsion of the Hyksos and the reunited country): the fall of Avaris, the conquest of Nubia to '
      'Kurgus under Thutmose I and his raid to the Euphrates, the royal tombs in the Valley of the Kings, until Thutmose III\'s accession (1479).',
      '自雅赫摩斯一世即位（约前1550年；Ph3：驱逐希克索斯与国家重新统一）起：阿瓦里斯陷落，图特摩斯一世征服努比亚至库尔古斯并远袭幼发拉底河，帝王谷王陵，至图特摩斯三世即位'
      '（前1479年）止。'),
    P(-1479, -1353, 'The Thutmosid empire', '图特摩斯王朝之帝国',
      'From Thutmose III\'s accession under Hatshepsut\'s regency (1479): Hatshepsut\'s reign and the Punt expedition, Thutmose III\'s seventeen campaigns '
      'from Megiddo to the Euphrates, the peace with Mitanni, Amenhotep III\'s prosperous reign and the Amarna correspondence, until Akhenaten\'s accession '
      '(c. 1353).', '自哈特谢普苏特摄政下之图特摩斯三世即位（前1479年）起：哈特谢普苏特之统治与蓬特远航，图特摩斯三世自美吉多至幼发拉底河之十七次远征，与米坦尼之和约，'
      '阿蒙霍特普三世之繁盛与阿马尔那书信，至阿肯那顿即位（约前1353年）止。'),
    P(-1353, -1292, 'The Amarna period and the restoration', '阿马尔那时期与复辟',
      'From Akhenaten\'s accession (c. 1353; Ph3: the Atenist reform): the new capital at Akhetaten, the loss of influence in Syria, Tutankhamun\'s '
      'restoration of the old cults and return to Memphis, Ay and Horemheb\'s reforming edict, until Ramesses I\'s accession (c. 1292).',
      '自阿肯那顿即位（约前1353年；Ph3：阿吞改革）起：新都埃赫塔吞，在叙利亚之影响衰退，图坦卡蒙恢复旧祭祀并返孟菲斯，阿伊与霍伦赫布之改革敕令，至拉美西斯一世即位（约前1292年）止。'),
    P(-1292, -1189, 'The Nineteenth Dynasty', '第十九王朝',
      'From Ramesses I\'s accession (c. 1292; Ph2 b: a new ruling house): Seti I\'s Syrian wars, Ramesses II\'s battle of Kadesh, the Hittite peace treaty '
      'and the new residence at Pi-Ramesses, Merneptah\'s victory over the Libyans and Sea Peoples, the strife of Seti II and Amenmesse and Tausret\'s '
      'reign, until Setnakhte\'s accession (c. 1189).', '自拉美西斯一世即位（约前1292年；Ph2 b：新王室）起：塞提一世之叙利亚战争，拉美西斯二世之卡迭石之战、与赫梯之和约及新居所'
      '培尔—拉美西斯，麦伦普塔击败利比亚人与海上民族，塞提二世与阿蒙麦西斯之争及塔沃斯塔之统治，至塞特纳赫特即位（约前1189年）止。'),
    P(-1189, -1077, 'The Twentieth Dynasty', '第二十王朝',
      'From Setnakhte\'s accession (c. 1189; Ph2 b: a new line): Ramesses III\'s victories over the Sea Peoples and the Libyans, the Deir el-Medina strikes '
      'and the harem conspiracy, the loss of Canaan, the tomb robberies and the rise of the high priests of Amun under Ramesses XI, until his death '
      '(c. 1077).', '自塞特纳赫特即位（约前1189年；Ph2 b：新王系）起：拉美西斯三世击败海上民族与利比亚人，代尔麦地那之罢工与后宫阴谋，失迦南，盗墓案与拉美西斯十一世时阿蒙大祭司之兴起，'
      '至其卒（约前1077年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D21] = d.rephase(D21, [
    P(-1077, -943, 'The Twenty-first Dynasty at Tanis', '塔尼斯之第二十一王朝',
      'From Smendes\' accession (c. 1077): the residence at Tanis, the Thebaid governed by the high priests of Amun under the Tanite kings\' years, the '
      'reburial of the royal mummies, Psusennes I\'s intact tomb, Siamun\'s campaign into Philistia, until Psusennes II\'s death (c. 943).',
      '自斯门代斯即位（约前1077年）起：居塔尼斯，底比斯地区由阿蒙大祭司以塔尼斯诸王纪年治理，王室木乃伊之改葬，普苏森尼斯一世之完整陵墓，西阿蒙用兵非利士，至普苏森尼斯二世卒'
      '（约前943年）止。'),
    P(-943, -834, 'The united kingdom of the Libyan kings', '利比亚诸王之统一王国',
      'From Shoshenq I\'s accession (c. 943; Ph2 b: a new ruling house, D5 a): Thebes under the king\'s sons as high priests, Shoshenq I\'s campaign in '
      'Canaan (c. 925), Osorkon I\'s temple gifts, Osorkon II\'s long reign and the Egyptian contingent at Qarqar (853), until the division of the '
      'country under Takelot II at Thebes (c. 834).', '自舍顺克一世即位（约前943年；Ph2 b：新王室，D5 a）起：底比斯由王子任大祭司，舍顺克一世远征迦南（约前925年），'
      '奥索尔孔一世之神庙献礼，奥索尔孔二世之长期在位与卡尔卡尔之埃及援军（前853年），至塔克洛特二世据底比斯、国家分裂（约前834年）止。'),
    P(-834, -712, 'The Tanite kingdom after the division', '分裂后之塔尼斯王国',
      'From the division of Egypt (c. 834; Ph3: the loss of Upper Egypt): Shoshenq III\'s long reign, the Great Chiefs of the Ma ruling their towns, '
      'Shoshenq V\'s works at Tanis, Osorkon IV\'s submission to Piye (728) and gift to Sargon II (716), until the Kushite conquest of the Delta (c. 712).',
      '自埃及分裂（约前834年；Ph3：失上埃及）起：舍顺克三世之长期在位，马人大酋长治理各城，舍顺克五世之塔尼斯工程，奥索尔孔四世臣服皮耶（前728年）并致礼萨尔贡二世（前716年），'
      '至库施征服三角洲（约前712年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D23] = d.rephase(D23, [
    P(-834, -730, 'The Theban kingdom of the Twenty-third Dynasty', '第二十三王朝之底比斯王国',
      'From Takelot II\'s rule at Thebes (c. 834): the Theban revolts against the high priest Osorkon, the rival kings Pedubast I and Shoshenq VI, '
      'Osorkon III\'s recovery of Thebes and his daughter Shepenupet I as God\'s Wife, Takelot III and Rudamun, until the Kushites took Thebes (c. 730).',
      '自塔克洛特二世据底比斯（约前834年）起：底比斯反抗大祭司奥索尔孔之叛乱，对立王佩杜巴斯特一世与舍顺克六世，奥索尔孔三世收复底比斯并立其女谢佩努佩特一世为神妻，塔克洛特三世与'
      '鲁达蒙，至库施人取得底比斯（约前730年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D24] = d.rephase(D24, [
    P(-732, -712, 'The Saite kingdom of Tefnakht and Bakenranef', '特夫纳克特与巴肯拉内夫之塞易斯王国',
      'From Tefnakht\'s rise at Sais (c. 732): the western Delta and Memphis, the coalition against Piye and its defeat (728), Tefnakht\'s kingship and '
      'Bakenranef\'s laws remembered by the Greeks, until Shabaka killed Bakenranef (c. 712).',
      '自特夫纳克特于塞易斯兴起（约前732年）起：西三角洲与孟菲斯，反抗皮耶之联军及其失败（前728年），特夫纳克特称王与希腊人所记巴肯拉内夫之法律，至沙巴卡杀巴肯拉内夫（约前712年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D26] = d.rephase(D26, [
    P(-664, -610, 'Psamtik I and the Saite restoration', '普萨美提克一世与塞易斯复兴',
      'From Psamtik I\'s accession as an Assyrian vassal (664): the reunification of Egypt (656), Greek and Carian mercenaries, the Greek trading post at '
      'Naukratis, independence from Assyria and help to it against Babylon, until Psamtik I\'s death (610).',
      '自普萨美提克一世以亚述附庸即位（前664年）起：统一埃及（前656年），希腊与卡里亚雇佣兵，瑙克拉提斯之希腊商站，脱离亚述并助之抗巴比伦，至普萨美提克一世卒（前610年）止。'),
    P(-610, -570, 'Necho II to Apries', '尼科二世至阿普里埃斯',
      'From Necho II\'s accession (610): the victory at Megiddo and the defeat at Carchemish, the Nile–Red Sea canal and the circumnavigation of Africa, '
      'Psamtik II\'s Nubian campaign (592), Apries\' Levantine wars and the failed Cyrene expedition, until Amasis took the throne (570).',
      '自尼科二世即位（前610年）起：美吉多之胜与卡尔凯美什之败，尼罗河—红海运河与环航非洲，普萨美提克二世远征努比亚（前592年），阿普里埃斯之黎凡特战争与远征昔兰尼之失败，'
      '至雅赫摩斯二世夺位（前570年）止。'),
    P(-570, -525, 'Amasis and the end of the Saite Dynasty', '雅赫摩斯二世与塞易斯王朝之终',
      'From Amasis\' seizure of the throne (570; Ph3: a general\'s takeover): the alliance with Croesus, Polycrates and Cyrene, Greek trade confined to '
      'Naukratis, the conquest of Cyprus, until Cambyses II\'s conquest (525).',
      '自雅赫摩斯二世夺位（前570年；Ph3：将领夺权）起：与克罗伊斯、波利克拉特斯及昔兰尼结盟，希腊贸易限于瑙克拉提斯，征服塞浦路斯，至冈比西斯二世征服（前525年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D28] = d.rephase(D28, [
    P(-404, -399, 'Amyrtaeus\' revolt', '阿米尔塔伊奥斯之起事',
      'From Amyrtaeus\' revolt at the death of Darius II (404): the Persians driven out of the Delta and then of Upper Egypt (recognised at Elephantine '
      'by 400), until Nepherites I overthrew him (399).', '自阿米尔塔伊奥斯于大流士二世卒时起事（前404年）起：逐波斯人出三角洲，继而出上埃及（前400年已为象岛所承认），'
      '至尼斐利提斯一世推翻之（前399年）止。', short=('the Twenty-eighth Dynasty is one reign of about five years, ended by a usurpation',
                                                       '第二十八王朝仅一王约五年，以篡位终')),
    P(-399, -380, 'The Mendesian kings of the Twenty-ninth Dynasty', '第二十九王朝之门德斯诸王',
      'From Nepherites I\'s seizure of power (399; Ph2 b: a new ruling house): the alliances with Sparta, Evagoras of Salamis and Athens, Hakor\'s defeat of '
      'the Persian invasion (385–383), the brief usurpation of Psammuthes, until Nectanebo I overthrew Nepherites II (380).',
      '自尼斐利提斯一世夺权（前399年；Ph2 b：新王室）起：与斯巴达、萨拉米斯之埃瓦戈拉斯及雅典结盟，哈科尔击退波斯入侵（前385—前383年），普萨穆提斯之短暂篡位，至内克塔内布一世'
      '推翻尼斐利提斯二世（前380年）止。'),
    P(-380, -360, 'Nectanebo I and Teos', '内克塔内布一世与泰奥斯',
      'From Nectanebo I\'s seizure of power (380; Ph2 b): the Persian invasion stopped at Mendes (373), temple building from Philae to the Delta, Teos\' '
      'campaign in Syria with Agesilaus and his heavy taxes, until Nectanebo II took the throne (360).',
      '自内克塔内布一世夺权（前380年；Ph2 b）起：于门德斯阻止波斯入侵（前373年），自菲莱至三角洲之神庙营建，泰奥斯偕阿格西劳斯远征叙利亚及其重税，至内克塔内布二世登基（前360年）止。'),
    P(-360, -343, 'Nectanebo II', '内克塔内布二世',
      'From Nectanebo II\'s coup against Teos (360): the last native pharaoh, wide temple building, the Persian attack repelled (351), until Artaxerxes III '
      'defeated him at Pelusium and took Egypt (343).', '自内克塔内布二世发动政变推翻泰奥斯（前360年）起：末代本土法老，广建神庙，击退波斯进攻（前351年），至阿尔塔薛西斯三世于培琉喜阿姆'
      '击败之并取得埃及（前343年）止。')],
    source=SRCW, reason='re-phased (§1a)')
for p_ in NEW:
    PH[p_] = [x['phase_id'] for x in d.phases(p_)]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
SAME = ('same order', '同序')
def _note(no, ien, izh, u, xen='', xzh=''):
    a_en = f'enwiki list no. {no}' if no else 'enwiki list (position uncertain)'
    a_zh = f'英文维基列表第{no}位' if no else '英文维基列表（位置未定）'
    en = a_en + (f', infobox {ien}' if ien else '') + f'; UCL Digital Egypt: {u[0]}' + (f'. {xen}' if xen else '')
    zh = a_zh + (f'，信息框{izh}' if izh else '') + f'；UCL数字埃及：{u[1]}' + (f'。{xzh}' if xzh else '')
    return en, zh
def chk(pid_, rid, s, e, cert, no, ien, izh, u=SAME, xen='', xzh='', sp=CI, ep=CI, src=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_, r_['polity_id'])
    nen, nzh = _note(no, ien, izh, u, xen, xzh)
    d.set_ruler(rid, source=src or SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, no, ien, izh, u, xen='', xzh='', role='monarch', title=PH_T, src=None, **f):
    global N_ADD
    nen, nzh = _note(no, ien, izh, u, xen, xzh)
    if e == '':
        sp, ep = 'floruit', 'unknown'
    else:
        sp, ep = CI, CI
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
FL_EN, FL_ZH = 'floruit placed in the list order; no reign dates are known', '依列表次序定其在位可考年份；在位年代不详'

# --- the New Kingdom with the Seventeenth Dynasty: 42 legacy rows, 3 regencies added
assert len(d.rulers(NK)) == 42, len(d.rulers(NK))
U17 = ('the Seventeenth Dynasty in the second-intermediate lists (S285)', '第二中间期列表之第十七王朝（S285）')
for rid, s, e, cert, no, ien, izh, xen, xzh in [
        ('R000271', -1580, -1576, PR, 1, '1580–1576', '前1580—前1576年', 'Founder after Ryholt; close to the Abydos kings Pantjeny and Wepwawetemsaf',
         '赖霍尔特以为开国之君；与阿拜多斯诸王潘杰尼、韦普瓦韦特姆萨夫相近'),
        ('R000272', -1576, -1574, DI, 2, 'year 7 the highest attested', '最高可考为第7年', 'May belong to the Sixteenth Dynasty; dates compressed to the list order',
         '或属第十六王朝；年代依列表次序压缩'),
        ('R000277', -1574, -1573, DI, 3, 'c. 1570s, about 7 years', '约前1570年代，约7年', 'May belong to the Sixteenth Dynasty; his tomb was robbed under Ramesses IX; '
         'dates compressed to the list order (the legacy row put him after Intef VI)', '或属第十六王朝；其墓于拉美西斯九世时遭盗；年代依列表次序压缩（旧数据置于因特夫六世之后）'),
        ('R000273', -1573, -1571, PR, 4, 'c. 1573?–1571', '约前1573？—前1571年', 'Issued the Coptos decree', '颁科普托斯敕令'),
        ('R000274', -1571, -1566, PR, 5, 'year 3 attested, c. 1571 to the mid-1560s', '可考第3年，约前1571年至前1560年代中', '', ''),
        ('R000279', -1566, -1562, DI, 6, 'late Seventeenth Dynasty, length unknown', '第十七王朝晚期，在位年数不详', 'Moved before Senakhtenre Ahmose (the legacy row placed '
         'him after Kamose); probably his father', '移至塞纳赫特恩拉·阿赫摩斯之前（旧数据置于卡摩斯之后）；或为其父'),
        ('R000275', -1562, -1560, PR, 7, '1–2 years?', '1—2年？', 'Tomb and name found in 2012', '其墓与名于2012年发现'),
        ('R000276', -1560, -1555, PR, 8, '1560–1555', '前1560—前1555年', 'Killed in the war against the Hyksos king Apepi', '于抗击希克索斯王阿佩皮之战中阵亡'),
        ('R000278', -1555, -1550, PR, 9, '1555–1550', '前1555—前1550年', 'Campaigned against the Hyksos (the Kamose stelae)', '征讨希克索斯（卡摩斯石碑）')]:
    chk(NK, rid, s, e, cert, no, ien, izh, U17, xen, xzh)
U18 = lambda t: (t, t)
add(NK, 'Ahhotep I', '雅赫霍特普一世', -1550, -1540, DI, None, '', '', ('not listed (a queen)', '未列（王后）'),
    'Listed under Ahmose I: he "began his rule as a child and ruled for a decade under the regency of his mother Ahhotep I"; regent (A.3)',
    '列于雅赫摩斯一世之下：其“幼年即位，于其母雅赫霍特普一世摄政下统治十年”；摄政（A.3）', role='regent', title=QR)
for rid, s, e, cert, no, ien, izh, u, xen, xzh, kw in [
        ('R000280', -1550, -1525, PR, 1, '25 regnal years; 1560–1537, 1551–1527 or 1539–1514 by chronology', '在位25年；依年表为前1560—前1537、前1551—前1527或前1539—前1514年',
         ('Ahmose Nebpehtire 1550–1525, first of Dynasty 18', '雅赫摩斯·奈布佩赫提拉，前1550—前1525年，第十八王朝首王'), 'Start moved from 1570 to UCL\'s 1550, which follows Kamose',
         '始年由前1570年移至UCL之前1550年，以接卡摩斯', {'name_zh': '雅赫摩斯一世'}),
        ('R000281', -1525, -1504, PR, 2, '20 regnal years; 1525–1506 (low chronology)', '在位20年；前1525—前1506年（低年表）', U18(('1525–1504', '前1525—前1504年')), '', '', {}),
        ('R000282', -1504, -1492, PR, 3, '10–12 regnal years; 1506–1493 (low)', '在位10—12年；前1506—前1493年（低年表）', ('1504–1492', '前1504—前1492年'),
         'UCL\'s dates, which follow Amenhotep I', '采UCL年代以接阿蒙霍特普一世', {}),
        ('R000283', -1492, -1479, PR, 4, '13–14 or 2–3 regnal years; 1493–1480 (low)', '在位13—14年或2—3年；前1493—前1480年（低年表）', ('1492–1479', '前1492—前1479年'),
         '', '', {}),
        ('R000285', -1479, -1425, C, 5, '28 April 1479 – 11 March 1425 (low)', '前1479年4月28日—前1425年3月11日（低年表）', ('1479–1425', '前1479—前1425年'),
         'King from 1479, under Hatshepsut\'s regency and then her co-reign', '自前1479年为王，先在哈特谢普苏特摄政下，后与之共治', {}),
        ('R000284', -1473, -1458, PR, 6, '1479–1457 with the regency', '前1479—前1457年（含摄政）', ('1479/1473–1458/57', '前1479/1473—前1458/57年'),
         'Reigned as king from about her year 7 (1473), beside Thutmose III; the regency is a separate row', '约自其第7年（前1473年）称王，与图特摩斯三世并立；摄政另列一行', {}),
        ('R000286', -1427, -1401, PR, 7, '11 March 1425 – c. 1401, with a co-regency of about two years', '前1425年3月11日—约前1401年，另有约两年共治', ('1428–1397', '前1428—前1397年'),
         'Starts with the co-regency', '自共治起算', {}),
        ('R000287', -1401, -1391, PR, 8, 'c. 1401 – c. 1391', '约前1401—约前1391年', ('1397–1388', '前1397—前1388年'), '', '', {}),
        ('R000288', -1391, -1353, PR, 9, 'c. 1391 – c. 1353', '约前1391—约前1353年', ('1388–1351/50', '前1388—前1351/50年'), 'The infobox dates, which follow Thutmose IV',
         '采信息框年代以接图特摩斯四世', {}),
        ('R000289', -1353, -1336, PR, 10, 'c. 1353 – c. 1336 (16 years, 10 months)', '约前1353—约前1336年（16年10个月）', ('1351–1334', '前1351—前1334年'), '', '', {}),
        ('R000290', -1336, -1334, DI, 11, 'c. 1335 – c. 1334', '约前1335—约前1334年', ('Semenkhkare 1337–1334', '斯门卡拉，前1337—前1334年'),
         'Identity and sex disputed (perhaps Neferneferuaten)', '身份与性别有争议（或即奈费尔奈费鲁阿顿）', {}),
        ('R000291', -1334, -1332, DI, 12, 'a few years, c. 1334–1333', '数年，约前1334—前1333年', ('not listed separately', '未单列'),
         'Usually identified with Nefertiti', '通常认定为奈费尔提蒂', {}),
        ('R000292', -1332, -1323, C, 13, 'about a decade, c. 1333–1324', '约十年，约前1333—前1324年', ('1333–1323', '前1333—前1323年'), '', '', {}),
        ('R000293', -1323, -1319, PR, 14, '1323–1319 or 1327–1323', '前1323—前1319或前1327—前1323年', ('1323–1319', '前1323—前1319年'), '', '', {}),
        ('R000294', -1319, -1292, PR, 15, '27 regnal years (disputed), 1319–1292 (low)', '在位27年（有争议），前1319—前1292年（低年表）', ('1319–1292', '前1319—前1292年'),
         'The army commander chosen by the court; last of Dynasty 18', '朝廷所择之军队统帅；第十八王朝末王', {}),
        ('R000295', -1292, -1290, PR, 1, '2 regnal years, 1292–1290', '在位2年，前1292—前1290年', ('1292–1290, first of Dynasty 19', '前1292—前1290年，第十九王朝首王'),
         'Horemheb\'s vizier and chosen heir', '霍伦赫布之维齐尔与所择继承人', {}),
        ('R000296', -1290, -1279, PR, 2, '11 regnal years, 1294/1290–1279', '在位11年，前1294/1290—前1279年', ('1290–1279/8', '前1290—前1279/8年'), '', '', {}),
        ('R000297', -1279, -1213, C, 3, '31 May 1279 – 27 July 1213', '前1279年5月31日—前1213年7月27日', ('1279–1213', '前1279—前1213年'), '', '', {}),
        ('R000298', -1213, -1203, C, 4, '10 regnal years, 1213–1203', '在位10年，前1213—前1203年', ('1213–1203', '前1213—前1203年'), '', '', {}),
        ('R000300', -1203, -1197, PR, 5, '1203–1197', '前1203—前1197年', ('1200/1199–1194/93', '前1200/1199—前1194/93年'), 'Faced Amenmesse\'s rival kingship in the south',
         '于南方面对阿蒙麦西斯之对立王权', {}),
        ('R000299', -1203, -1200, DI, 6, '1201–1198', '前1201—前1198年', ('1203–1200/1199', '前1203—前1200/1199年'),
         'Rival king in Upper Egypt against Seti II; chronology disputed (the legacy end 1198 moved to UCL\'s 1200)', '与塞提二世对立之上埃及之王；年代有争议（旧止年前1198年移至UCL之前1200年）', {}),
        ('R000301', -1197, -1191, PR, 7, '1197–1191', '前1197—前1191年', ('1194/93–1186/85', '前1194/93—前1186/85年'), 'Installed by the chancellor Bay under Tausret\'s regency',
         '由大臣巴伊于塔沃斯塔摄政下所立', {}),
        ('R000302', -1191, -1189, PR, 8, '1191–1188 as sole ruler', '前1191—前1188年独自统治', ('Tausret 1194/93–1186/85', '塔沃斯塔，前1194/93—前1186/85年'),
         'Seti II\'s widow; regent for Siptah (a separate row), then queen regnant; the end follows Setnakhte\'s accession', '塞提二世之遗孀；为西普塔摄政（另列一行），后为在位女王；止年以塞特纳赫特即位为准',
         {'name_en': 'Tausret', 'name_zh': '塔沃斯塔', 'alt_name_en': 'Twosret', 'alt_name_zh': '塔乌塞勒特'}),
        ('R000303', -1189, -1186, PR, 1, '1188–1185; c. 1190–1188 in the list', '前1188—前1185年；列表约前1190—前1188年', ('Setnakht 1186/85–1183/82, first of Dynasty 20', '塞特纳赫特，前1186/85—前1183/82年，第二十王朝首王'),
         'Of unknown origin, perhaps a descendant of Ramesses II', '出身不明，或为拉美西斯二世之后裔', {}),
        ('R000304', -1186, -1155, C, 2, '31 years, 48 days (c. 1187–1157 in the list)', '31年48日（列表约前1187—前1157年）', ('1183/82–1152/51', '前1183/82—前1152/51年'), '', '', {}),
        ('R000305', -1154, -1148, PR, 3, '1154–1148', '前1154—前1148年', ('1152/51–1145/44', '前1152/51—前1145/44年'), '', '', {}),
        ('R000306', -1148, -1144, PR, 4, '4 regnal years, 1148–1144', '在位4年，前1148—前1144年', ('1145/4–1142/40', '前1145/4—前1142/40年'), '', '', {}),
        ('R000307', -1144, -1136, PR, 5, '8 regnal years, mid 12th century (c. 1145–1139 in the list)', '在位8年，前12世纪中（列表约前1145—前1139年）', ('1142/40–1134/32', '前1142/40—前1134/32年'),
         'Start moved from 1145 to follow Ramesses V', '始年由前1145年移后以接拉美西斯五世', {}),
        ('R000308', -1136, -1129, PR, 6, '8 regnal years, c. 1136–1129', '在位8年，约前1136—前1129年', ('1134/32–1126/23', '前1134/32—前1126/23年'), '', '', {}),
        ('R000309', -1129, -1128, PR, 7, '1–2 regnal years, 1129–1128', '在位1—2年，前1129—前1128年', ('1126/23–1125/21', '前1126/23—前1125/21年'), '', '', {}),
        ('R000310', -1128, -1110, C, 8, '18 years, 4 months and 6 days, 1128–1110', '18年4个月6日，前1128—前1110年', ('1125/21–1107/03', '前1125/21—前1107/03年'), '', '', {}),
        ('R000311', -1110, -1106, PR, 9, '3–4 regnal years, 1110–1106', '在位3—4年，前1110—前1106年', ('1107/03–1103/1099', '前1107/03—前1103/1099年'), '', '', {}),
        ('R000312', -1106, -1077, PR, 10, '1106–1077/1073', '前1106—前1077/1073年', ('1103/1099–1070/1069', '前1103/1099—前1070/1069年'),
         'Start moved from 1107 to follow Ramesses X; the high priests Herihor and Piankh governed the Thebaid in his last years', '始年由前1107年移后以接拉美西斯十世；其末年大祭司赫里霍尔与皮安赫治理底比斯地区', {})]:
    chk(NK, rid, s, e, cert, no, ien, izh, u, xen, xzh, **kw)
add(NK, 'Hatshepsut', '哈特谢普苏特', -1479, -1473, PR, 6, '1479–1457 with the regency', '前1479—前1457年（含摄政）', ('1479/1473', '前1479/1473年'),
    'Regent for her stepson Thutmose III before she took the kingship (A.3)', '于称王之前为其继子图特摩斯三世摄政（A.3）', role='regent', title=QR)
add(NK, 'Tausret', '塔沃斯塔', -1197, -1191, PR, 8, 'regency included in 1198–1191', '前1198—前1191年含摄政', ('1194/93', '前1194/93年'),
    'Regent for Siptah with the chancellor Bay (A.3); queen regnant after his death', '与大臣巴伊共为西普塔摄政（A.3）；其卒后为在位女王', role='regent', title=QR,
    alt_name_en='Twosret', alt_name_zh='塔乌塞勒特')

# --- the Twenty-first and Twenty-second Dynasties (D5 a): 7 + 11 legacy rows, 2 added
assert len(d.rulers(D21)) == 18, len(d.rulers(D21))
for rid, s, e, cert, no, ien, izh, u, xen, xzh, kw in [
        ('R000417', -1077, -1052, PR, 1, 'c. 1077/1076–1052; 26 years (Manetho)', '约前1077/1076—前1052年；26年（曼涅托）', ('Nesbanebdjed (Smendes) 1070/69–1044/43', '奈斯巴奈布杰德（斯门代斯），前1070/69—前1044/43年'),
         'End moved from 1051 to the infobox', '止年由前1051年移至信息框所载', {}),
        ('R000418', -1051, -1047, DI, 2, '4 regnal years, 1051–1047', '在位4年，前1051—前1047年', ('Amenemnisut 1044/43–1040/39', '阿蒙涅姆尼苏特，前1044/43—前1040/39年'),
         'Perhaps a co-ruler; possibly a son of Herihor', '或为共治者；或为赫里霍尔之子', {}),
        ('R000419', -1047, -998, C, 3, '1047–998 (49 years)', '前1047—前998年（49年）', ('Pasebakhenniut I 1044/43–994/93', '帕塞巴赫恩尼乌特一世，前1044/43—前994/93年'),
         'Son of the high priest Pinedjem I; his tomb at Tanis was found intact', '大祭司皮努杰姆一世之子；其塔尼斯陵墓完整出土', {}),
        ('R000420', -1000, -991, PR, 4, '9 years, 1001–992 or 1000–991', '9年，前1001—前992或前1000—前991年', ('Amenemipet 996/95–985/84', '阿蒙涅米佩特，前996/95—前985/84年'),
         'Co-ruler with Psusennes I for about two years', '与普苏森尼斯一世共治约两年', {}),
        ('R000421', -991, -985, PR, 5, '991–985', '前991—前985年', ('Osorkon (Osochor) 985/84–979/78', '奥索尔孔（奥索霍尔），前985/84—前979/78年'),
         'A Libyan, uncle of Shoshenq I', '利比亚人，舍顺克一世之叔', {}),
        ('R000422', -985, -966, C, 6, '985–966', '前985—前966年', ('Saamun 979/78–960/59', '萨阿蒙，前979/78—前960/59年'), '', '', {}),
        ('R000423', -966, -943, C, 7, '966–943', '前966—前943年', ('Pasebakhenniut II 960/59–946/45', '帕塞巴赫恩尼乌特二世，前960/59—前946/45年'),
         'Probably the same person as the high priest Psusennes III', '或与大祭司普苏森尼斯三世为同一人', {}),
        ('R001006', -943, -922, C, 1, '21 regnal years, 943–922', '在位21年，前943—前922年', ('Sheshonq I 946/45–925/24', '舍顺克一世，前946/45—前925/24年'),
         'Great Chief of the Ma, nephew of Osorkon the Elder (D5 a)', '马人大酋长，老奥索尔孔之侄（D5 a）', {}),
        ('R001007', -922, -887, C, 2, '[35] regnal years, 922–887', '在位[35]年，前922—前887年', ('925/24–about 890', '前925/24—约前890年'), '', '', {}),
        ('R001009', -887, -873, DI, 3, '885–872 (at least 13 years); 887–873 in the list', '前885—前872年（至少13年）；列表前887—前873年', ('about 890–877', '约前890—前877年'),
         'Moved before Shoshenq II after the list and UCL (the legacy rows had Shoshenq II first)', '依列表与UCL移至舍顺克二世之前（旧数据以舍顺克二世在先）', {}),
        ('R001008', -873, -872, DI, 4, 'uncertain, possibly c. 873', '不详，或约前873年', ('Sheshonq II about 877–875', '舍顺克二世，约前877—前875年'),
         'Heqakheperre Shoshenq, first a high priest of Amun; perhaps a co-ruler of Osorkon I or Takelot I', '赫卡赫佩拉·舍顺克，初任阿蒙大祭司；或为奥索尔孔一世或塔克洛特一世之共治者',
         {'name_zh': '舍顺克二世'}),
        ('R001010', -872, -837, C, 7, '872–837', '前872—前837年', ('about 875–837', '约前875—前837年'), 'The last king of the united country (UCL)', '统一国家之末王（UCL）', {}),
        ('R001011', -837, -798, PR, 8, 'regnal year 39 the highest attested; c. 831–791/788 or to 803/799', '最高可考第39年；约前831—前791/788年或至前803/799年', ('about 837–798/785?', '约前837—前798/785？年'),
         '', '', {}),
        ('R001012', -798, -785, PR, 9, '798–785', '前798—前785年', ('Sheshonq IIIa about 798–785?', '舍顺克三世a，约前798—前785？年'), 'Called Shoshenq IIIa by Beckerath and Hornung',
         '贝克拉特与霍尔农称舍顺克三世a', {}),
        ('R001013', -785, -778, PR, 10, '785–778', '前785—前778年', ('Pamui about 785–774', '帕穆伊，约前785—前774年'), '', '', {}),
        ('R001014', -767, -730, PR, 11, 'c. 767–730', '约前767—前730年', ('about 774–736', '约前774—前736年'), 'The gap 778–767 is the sources\' (UCL closes it: Pami to 774)',
         '前778—前767年之空缺出于史料（UCL无此空缺：帕米至前774年）', {}),
        ('R001015', -730, -725, DI, None, '743–733 or 736–731; c. 730–725 in the list (the Tanite kings after Shoshenq V)', '前743—前733或前736—前731年；列表约前730—前725年（舍顺克五世后之塔尼斯诸王）',
         ('Padibast II (Bubastis/Tanis) about 756–732/30', '帕迪巴斯特二世（布巴斯提斯/塔尼斯），约前756—前732/30年'), 'Order and dates disputed; placed after Shoshenq V as in the list',
         '次序与年代有争议；依列表置于舍顺克五世之后', {}),
        ('R001016', -725, -716, PR, None, '730–716; c. 725–716 in the list', '前730—前716年；列表约前725—前716年', ('Osorkon IV 732/730–722', '奥索尔孔四世，前732/730—前722年'),
         'Submitted to Piye (728); last attested sending a gift to Sargon II (716)', '臣服皮耶（前728年）；末见于致礼萨尔贡二世（前716年）', {})]:
    chk(D21, rid, s, e, cert, no, ien, izh, u, xen, xzh, **kw)
for en, zh, y, no, xen, xzh in [('Tutkheperre Shoshenq', '图特赫佩拉·舍顺克', -872, 5, 'Existence confirmed in the 2000s; Hornung places him fourth',
                                 '其存在于2000年代确证；霍尔农置之为第四王'),
                                ('Maatkheperre Shoshenq', '玛阿特赫佩拉·舍顺克', -871, 6, 'Perhaps a co-ruler in Upper Egypt or a short-lived rival; placement uncertain',
                                 '或为上埃及之共治者或短命之对立王；位置不详')]:
    add(D21, en, zh, y, '', DI, no, 'uncertain, briefly', '不详，甚短', ('not listed', '未列'), xen + '; ' + FL_EN, xzh + '；' + FL_ZH)

# --- the Twenty-third Dynasty at Thebes: 3 legacy rows, 6 added
assert len(d.rulers(D23)) == 3, len(d.rulers(D23))
UUE = lambda t: (f'the Upper Egyptian line: {t[0]}', f'上埃及王系：{t[1]}')
chk(D23, 'R001192', -834, -809, PR, 2, '845/834 – 820/809', '前845/834—前820/809年', UUE(('Takelot II about 841–816', '塔克洛特二世，约前841—前816年')),
    'Father of Osorkon III; his son the high priest Osorkon fought the Theban revolts', '奥索尔孔三世之父；其子大祭司奥索尔孔征讨底比斯叛乱')
chk(D23, 'R001193', -822, -799, DI, '(1)', '835/824 – 810/799', '前835/824—前810/799年', UUE(('Padibast about 830–800', '帕迪巴斯特，约前830—前800年')),
    'Rival king who revolted in Takelot II\'s year 11 and held Thebes between his years 15 and 25 (start moved from 824 to the list)',
    '于塔克洛特二世第11年起事之对立王，于其第15至第25年间据底比斯（始年由前824年移至列表所载）')
add(D23, 'Iuput I', '伊乌普特一世', -809, -798, DI, 3, 'uncertain, late 9th century', '不详，前9世纪末', UUE(('about 816–800', '约前816—前800年')),
    'Most likely Takelot II\'s successor; formerly thought Pedubast I\'s co-ruler', '最可能为塔克洛特二世之继承者；旧以为佩杜巴斯特一世之共治者')
add(D23, 'Shoshenq VI', '舍顺克六世', -799, -793, DI, '(2)', '6 years', '6年', UUE(('Sheshonq IV about 805/00–790', '舍顺克四世，约前805/00—前790年')),
    'Likely Pedubast I\'s son; Hornung\'s Shoshenq IV', '或为佩杜巴斯特一世之子；霍尔农之舍顺克四世')
add(D23, 'Osorkon III', '奥索尔孔三世', -791, -764, PR, 4, '28 years, 8th century', '28年，前8世纪', UUE(('about 790–762', '约前790—前762年')),
    'Son of Takelot II; recovered Thebes and proclaimed himself king; his daughter Shepenupet I became God\'s Wife of Amun', '塔克洛特二世之子；收复底比斯并称王；其女谢佩努佩特一世为阿蒙神妻')
chk(D23, 'R001194', -774, -759, PR, 5, '774–759', '前774—前759年', UUE(('about 767–755', '约前767—前755年')),
    'Son and co-ruler of Osorkon III (c. 768–756 in the list)', '奥索尔孔三世之子与共治者（列表约前768—前756年）')
add(D23, 'Rudamun', '鲁达蒙', -756, -750, PR, 6, '2–3 years, mid-8th century; c. 756–750 in the list', '2—3年，前8世纪中；列表约前756—前750年', UUE(('about 755–735', '约前755—前735年')),
    'Son of Osorkon III and brother of Takelot III', '奥索尔孔三世之子，塔克洛特三世之弟')
add(D23, 'Ini', '伊尼', -745, -730, DI, 7, 'c. 740; 750–745 or 720–715 in the list', '约前740年；列表前750—前745或前720—前715年', UUE(('about 735–730', '约前735—前730年')),
    'An obscure Theban king who ruled as far as Elephantine; dates disputed (set between the list and UCL)', '一位隐微之底比斯王，统治远至象岛；年代有争议（介于列表与UCL之间）')

# --- the Twenty-fourth Dynasty: 2 legacy rows
assert len(d.rulers(D24)) == 2, len(d.rulers(D24))
chk(D24, 'R001291', -732, -718, PR, 1, '727/726–718', '前727/726—前718年', ('Tefnakht about 740–719/17', '特夫纳克特，约前740—前719/17年'),
    'Chief of the Ma and Great Chief of the West from c. 732, king from c. 727; the end moved from 725 to the infobox', '约前732年起为马人酋长与西方大酋长，约前727年起称王；止年由前725年移至信息框所载')
chk(D24, 'R001292', -718, -712, PR, 2, '718–713; 718–712 in the list', '前718—前713年；列表前718—前712年', ('Bakenrenef (Bocchoris) about 722–712', '巴肯拉内夫（波克霍利斯），约前722—前712年'),
    'Killed by Shabaka; Manetho\'s Bocchoris (dates moved from 725–720)', '为沙巴卡所杀；曼涅托之波克霍利斯（年代由前725—前720年移后）')

# --- the Twenty-sixth Dynasty: 6 legacy rows
assert len(d.rulers(D26)) == 6, len(d.rulers(D26))
for rid, s, e, no, ien, izh, u, kw in [
        ('R001297', -664, -610, 1, '664–610', '前664—前610年', ('Psamtek I 664–610', '普萨美提克一世，前664—前610年'), {}),
        ('R001298', -610, -595, 2, '610–595', '前610—前595年', ('Nekau 610–595', '尼科，前610—前595年'), {}),
        ('R001299', -595, -589, 3, '595–589', '前595—前589年', ('Psamtek II 595–589', '普萨美提克二世，前595—前589年'), {}),
        ('R001300', -589, -570, 4, '589–570', '前589—前570年', ('Wahibre (Apries) 589–570', '瓦伊布拉（阿普里埃斯），前589—前570年'), {}),
        ('R001301', -570, -526, 5, '570–526', '前570—前526年', ('Ahmose (Amasis) 570–526', '雅赫摩斯（阿马西斯），前570—前526年'), {'name_zh': '雅赫摩斯二世'}),
        ('R001302', -526, -525, 6, '526–525', '前526—前525年', ('Psamtek III 526–525', '普萨美提克三世，前526—前525年'), {})]:
    chk(D26, rid, s, e, C, no, ien, izh, u, **kw)

# --- the Twenty-eighth to Thirtieth Dynasties (D6 a): 1 + 4 + 3 legacy rows
assert len(d.rulers(D28)) == 8, len(d.rulers(D28))
for rid, s, e, cert, no, ien, izh, u, xen, xzh, kw in [
        ('R002498', -404, -399, C, 1, '5 years, 404 to October 399', '5年，前404年至前399年10月', ('Amyrtaeus (Amenirdis) 404–399, Dynasty 28', '阿米尔塔伊奥斯（阿蒙尼尔迪斯），前404—前399年，第二十八王朝'),
         'Executed by Nepherites I at Memphis (end moved from 398)', '为尼斐利提斯一世处死于孟菲斯（止年由前398年移前）', {'alt_name_en': 'Amenirdisu', 'alt_name_zh': '阿蒙尼尔迪苏'}),
        ('R002570', -399, -393, C, 1, '399–393', '前399—前393年', ('Nefaarud about 399–393, Dynasty 29', '奈法阿鲁德，约前399—前393年，第二十九王朝'), '', '', {}),
        ('R002571', -393, -393, DI, 3, '392/1 (1 year or less)', '前392/1年（一年或更短）', ('not listed', '未列'), 'Briefly usurped the throne from the heir Hakor (the legacy end 392 set to 393)',
         '自继承人哈科尔短暂篡位（旧止年前392年改为前393年）', {}),
        ('R002572', -393, -380, C, 2, '392/1–379/8', '前392/1—前379/8年', ('Hakor 393–380', '哈科尔，前393—前380年'), '', '', {}),
        ('R002573', -380, -380, PR, 4, 'summer 380 (4 months)', '前380年夏（4个月）', ('not listed', '未列'), 'Overthrown by Nectanebo I', '为内克塔内布一世所推翻', {}),
        ('R002574', -380, -362, C, 1, '379/378–361/360; c. 380–362 in the list', '前379/378—前361/360年；列表约前380—前362年', ('Nakhtnebef 380–363, Dynasty 30', '纳赫特奈贝夫，前380—前363年，第三十王朝'),
         '', '', {}),
        ('R002575', -362, -360, PR, 2, '361/0–359/8', '前361/0—前359/8年', ('Djedher 362–360', '杰德霍尔，前362—前360年'), 'Forced out by Nectanebo II\'s coup', '为内克塔内布二世之政变所逐', {}),
        ('R002576', -360, -343, C, 3, '358–c. 340; c. 360–342 in the list', '前358—约前340年；列表约前360—前342年', ('Nakhthorhebyt 360–343', '纳赫特霍尔赫布伊特，前360—前343年'),
         'Fled to Nubia after Pelusium (343)', '培琉喜阿姆之败后奔努比亚（前343年）', {})]:
    chk(D28, rid, s, e, cert, no, ien, izh, u, xen, xzh, **kw)

# --- the added polities
add(HER, 'Nimlot', '尼姆罗特', -749, -728, DI, 2, 'c. 754–725', '约前754—前725年', ('not listed (Piye\'s stela: "King Namlot")', '未列（皮耶碑：“国王纳姆罗特”）'),
    'King from c. 749 (governor from c. 754); the row ends at his submission to Piye (728), after which he ruled as a Kushite vassal to c. 725; his '
    'successor Djehutyemhat (c. 725) falls outside the span', '约前749年起为王（约前754年起为总督）；此行止于其臣服皮耶（前728年），其后为库施附庸至约前725年；其继承者杰胡提姆哈特'
    '（约前725年）在本政体年代之外', src=SRC[HER], alt_name_en='Namlot', alt_name_zh='纳姆罗特')
add(KHA, 'Khababash', '哈巴巴什', -338, -336, DI, None, '338–335', '前338—前335年', ('Khababash about 338/37–336/35', '哈巴巴什，约前338/37—前336/35年'),
    'Throne name Senensetepenptah (Satrap Stela); years 1 and 2 attested', '王名塞嫩塞特普恩普塔赫（《总督碑》）；可考第1、第2年', alt_name_en='Khabash', alt_name_zh='哈巴什')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPAN = {p: (int(d.spans(p)[0]['start']), int(d.spans(p)[0]['end'])) for p in ALL}
GOV = ('Divine kingship: the king as the living Horus, ruling through viziers, the treasury, the temples and royal estates; no council or law limited him',
       '神圣王权：国王为在世之荷鲁斯，经维齐尔、府库、神庙与王家地产施政；无议会或法律限制其权')
GOV_TIP = ('Divine kingship over a divided country: the Thebaid under the high priests of Amun or rival kings, the Delta towns under hereditary chiefs',
           '分裂国家之神圣王权：底比斯地区由阿蒙大祭司或对立王统治，三角洲诸城由世袭酋长统治')
GOV_L = ('Divine kingship of a local line over a few nomes', '地方王系对少数诺姆之神圣王权')
REL = ('The Egyptian gods and the cult of Amun-Ra at Karnak and the local temples', '埃及诸神与卡纳克阿蒙—拉崇拜及各地神庙')
LAN = ('Egyptian (Late Egyptian, later Demotic), written in hieroglyphs, hieratic and demotic', '埃及语（晚期埃及语，后为世俗体），以象形文字、僧侣体与世俗体书写')
for pid_ in ALL:
    s, e = SPAN[pid_]
    A(pid_, 'government_type', 'gov.mon.absolute', '', s, e, *(GOV if pid_ in (NK, D26, D28) else GOV_TIP if pid_ == D21 else GOV_L), cert=C if pid_ in (NK, D26) else PR)
    A(pid_, 'language', 'lang.egyptian', 'official', s, e, *LAN, cert=C)
    A(pid_, 'religion', 'rel.ancient_egyptian_religion', 'official', s, e, *REL, cert=C)
ETH = [(NK, 'eth.ancient_egyptian', 'ruling', -1580, -1077, 'Egyptian kings of Theban origin and their successors', '底比斯出身之埃及诸王及其后继者', C),
       (D21, 'eth.ancient_egyptian', 'ruling', -1077, -943, 'Smendes and his successors; UCL calls the dynasty "a military family originally from the western deserts '
        '(\'Libyans\')"', '斯门代斯及其后继者；UCL称本王朝为“原出西部沙漠之军人家族（‘利比亚人’）”', DI),
       (D21, 'eth.ancient_libyan', 'ruling', -943, -712, 'The Meshwesh (Ma) Libyan house of Shoshenq I', '舍顺克一世之麦什韦什（马人）利比亚王室', C),
       (D21, 'eth.ancient_egyptian', 'predominant', -1077, -712, 'The Egyptian population of the Delta and the valley', '三角洲与河谷之埃及居民', C),
       (D23, 'eth.ancient_libyan', 'ruling', -834, -730, 'Kings of the Libyan royal house (Takelot II\'s line)', '利比亚王室之诸王（塔克洛特二世一系）', PR),
       (D23, 'eth.ancient_egyptian', 'predominant', -834, -730, 'The Egyptian population of Upper Egypt', '上埃及之埃及居民', C),
       (D24, 'eth.ancient_libyan', 'ruling', -732, -712, 'Tefnakht, Chief of the Ma, and his successor', '马人酋长特夫纳克特及其继承者', PR),
       (D24, 'eth.ancient_egyptian', 'predominant', -732, -712, 'The Egyptian population of the western Delta', '西三角洲之埃及居民', C),
       (D26, 'eth.ancient_egyptian', 'ruling', -664, -525, 'The Saite kings, of Libyan descent but wholly Egyptian in culture', '塞易斯诸王，利比亚裔而文化全然埃及化', PR),
       (D28, 'eth.ancient_egyptian', 'ruling', -404, -343, 'Egyptian kings of Sais, Mendes and Sebennytos', '塞易斯、门德斯与塞本尼托斯之埃及诸王', C),
       (HER, 'eth.ancient_libyan', 'ruling', -749, -728, 'Nimlot of the Libyan royal house', '利比亚王室之尼姆罗特', PR),
       (HER, 'eth.ancient_egyptian', 'predominant', -749, -728, 'The Egyptian population of the Hare nome', '兔诺姆之埃及居民', C),
       (KHA, 'eth.ancient_egyptian', 'predominant', -338, -336, 'The Egyptian population; Khababash\'s own name is not Egyptian (Libyan or Nubian origin suggested)',
        '埃及居民；哈巴巴什之名非埃及语（或谓利比亚或努比亚出身）', C)]
for pid_, val, role, s, e, nen, nzh, cert in ETH:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=cert)
CAP = [(NK, 'place.thebes', 'seat', -1580, -1346, 'Thebes, the seat of the Seventeenth and Eighteenth Dynasties and of the cult of Amun', '底比斯，第十七、第十八王朝之驻地与阿蒙崇拜中心', C),
       (NK, 'place.memphis', 'secondary', -1550, -1346, 'Memphis, the northern capital and base of the army', '孟菲斯，北方都城与军队基地', PR),
       (NK, 'place.akhetaten', 'seat', -1346, -1332, 'Akhetaten (Amarna), founded by Akhenaten', '埃赫塔吞（阿马尔那），阿肯那顿所建', C),
       (NK, 'place.memphis', 'seat', -1332, -1279, 'Memphis, where Tutankhamun and Horemheb resided after leaving Akhetaten', '孟菲斯，图坦卡蒙与霍伦赫布离开埃赫塔吞后之居所', PR),
       (NK, 'place.pi_ramesses', 'seat', -1279, -1077, 'Pi-Ramesses in the eastern Delta, the Ramesside residence', '东三角洲之培尔—拉美西斯，拉美西斯诸王之居所', PR),
       (NK, 'place.thebes', 'secondary', -1332, -1077, 'Thebes, the religious capital and royal burial place', '底比斯，宗教都城与王陵所在', C),
       (D21, 'place.tanis', 'seat', -1077, -712, 'Tanis, the royal residence and burial place of both dynasties', '塔尼斯，两王朝之王居与王陵所在', C),
       (D21, 'place.bubastis', 'secondary', -943, -712, 'Bubastis, the home of the Twenty-second Dynasty', '布巴斯提斯，第二十二王朝之故乡', PR),
       (D23, 'place.thebes', 'seat', -834, -730, 'Thebes (the legacy row\'s Leontopolis follows Kitchen\'s older model)', '底比斯（旧数据之勒翁托波利斯从基钦旧说）', PR),
       (D24, 'place.sais', 'seat', -732, -712, 'Sais', '塞易斯', C),
       (D26, 'place.sais', 'seat', -664, -525, 'Sais, the royal city and burial place', '塞易斯，王城与王陵所在', C),
       (D26, 'place.memphis', 'secondary', -664, -525, 'Memphis, the administrative capital', '孟菲斯，行政都城', PR),
       (D28, 'place.sais', 'seat', -404, -399, 'Sais, Amyrtaeus\' city', '塞易斯，阿米尔塔伊奥斯之城', PR),
       (D28, 'place.mendes', 'seat', -399, -380, 'Mendes, the city of the Twenty-ninth Dynasty', '门德斯，第二十九王朝之城', C),
       (D28, 'place.sebennytos', 'seat', -380, -343, 'Sebennytos, the city of the Thirtieth Dynasty', '塞本尼托斯，第三十王朝之城', C),
       (D28, 'place.memphis', 'secondary', -404, -343, 'Memphis, the administrative capital', '孟菲斯，行政都城', PR),
       (HER, 'place.hermopolis', 'seat', -749, -728, 'Hermopolis (Khemenu)', '赫尔莫波利斯（赫梅努）', C),
       (KHA, 'place.memphis', 'seat', -338, -336, 'Memphis (the Apis burial of his year 2)', '孟菲斯（其第二年之阿皮斯葬礼）', PR)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)
d.delete_term('places', 'place.leontopolis', reason='unused after the Twenty-third Dynasty\'s capital was corrected to Thebes (V12); Iuput II of Leontopolis is a record (X-row) without a place link', source=SRCW)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (NK, 'historiographic', 'Egyptian Empire', '埃及帝国', -1550, -1077, 'The New Kingdom "also called the Egyptian Empire" (enwiki)', '新王国“亦称埃及帝国”（英文维基）'),
        (NK, 'historiographic', 'Amarna Period', '阿马尔那时期', -1353, -1332, 'The years of the residence at Akhetaten', '居埃赫塔吞之年'),
        (NK, 'historiographic', 'Ramesside Period', '拉美西斯时期', -1292, -1077, 'The Nineteenth and Twentieth Dynasties', '第十九、第二十王朝'),
        (D21, 'historiographic', 'Twenty-first Dynasty (Tanite)', '第二十一王朝（塔尼斯）', -1077, -943, 'The S33 polity P00040', 'S33之政体P00040'),
        (D21, 'historiographic', 'Twenty-second Dynasty (Bubastite, Libyan)', '第二十二王朝（布巴斯提斯，利比亚）', -943, -712, 'The S33 polity P00055 (retired)', 'S33之政体P00055（已停用）'),
        (D26, 'historiographic', 'Saite Period', '塞易斯时期', -664, -525, 'From the dynasty\'s city of Sais', '因王朝之城塞易斯而名'),
        (D28, 'historiographic', 'Late Dynastic Period', '晚期王朝时期', -404, -343, 'UCL\'s name for the independent kingdom of 404–343', 'UCL对前404—前343年独立王国之称'),
        (D28, 'historiographic', 'Twenty-ninth Dynasty (Mendesian)', '第二十九王朝（门德斯）', -399, -380, 'The S33 polity P00100 (retired)', 'S33之政体P00100（已停用）'),
        (D28, 'historiographic', 'Thirtieth Dynasty (Sebennytic)', '第三十王朝（塞本尼托斯）', -380, -343, 'The S33 polity P00101 (retired)', 'S33之政体P00101（已停用）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
EGY = 93.3
EG_EN = ('Egypt proper: the valley, the Delta and the desert margins as drawn in the Cliopatria layer "Middle Kingdom of Egypt" −2000 to −1801, the basis '
         'used in B1; the later Egyptian layers draw the deserts to the Red Sea and the oases (340.6 for −1000 to −801, 429.6–577.7 for the Late Period) '
         'and are not used')
EG_ZH = ('埃及本土：河谷、三角洲与沙漠边缘，依Cliopatria“Middle Kingdom of Egypt”前2000—前1801年图层，与B1同一基准；其后之埃及图层计入至红海之沙漠与诸绿洲'
         '（前1000—前801年为34.06万，晚期为42.96—57.77万），不用')
def nk(levant, yrs_):
    a = round(EGY + 123.2 + levant, 1)
    return (a, f'derived: Egypt proper {EGY:g} (B1 basis) plus the Nubian part (123.2) and the Levantine part ({levant:g}) of the Cliopatria layer "New Kingdom of '
            f'Egypt" {yrs_}; the layer\'s Egyptian part (495.7) draws the deserts', f'推算：埃及本土{EGY:g}（B1基准）加Cliopatria“New Kingdom of Egypt”{yrs_}年图层之努比亚部分（123.2）'
            f'与黎凡特部分（{levant:g}）；该图层之埃及部分（495.7）计入沙漠')
def bz(y):
    return round(2.9 + 2.0 * (y + 1250) / 1100, 1)
BZI = ('derived: linear between Butzer\'s 2.9 million (1250 BC) and 4.9 million (150 BC), through Snape', '推算：据斯内普，于布策尔之290万（前1250年）与490万（前150年）间线性插值')
BZS = SN
MEAS = {}
MEAS[NK] = [(34.7, -1580, 'gis', CLIO, PR, 'Cliopatria "Seventeenth Dynasty of Egypt" −1600 to −1501: Upper Egypt from Thebes to Cusae', 'Cliopatria“Seventeenth Dynasty of Egypt”前1600—前1501年：自底比斯至库塞之上埃及',
             0.6, -1580, 'estimate', SN, DI, 'Upper Egypt, about a quarter of Butzer\'s 2 million (1800 BC)', '上埃及，约布策尔200万（前1800年）之四分之一'),
            (*nk(16.9, '−1500 to −1401')[:1], -1500, 'derived', CLIO, PR, *nk(16.9, '−1500 to −1401')[1:],
             2.5, -1500, 'derived', SN, DI, 'Egypt only, between Butzer\'s 2.0 million (1800 BC) and 2.9 million (1250 BC); Nubia and Canaan not counted', '仅埃及，介于布策尔200万（前1800年）与290万（前1250年）之间；不计努比亚与迦南'),
            (*nk(90.1, '−1400 to −1301')[:1], -1400, 'derived', CLIO, PR, *nk(90.1, '−1400 to −1301')[1:],
             2.6, -1400, 'derived', ';'.join((SN, JZ)), DI, 'Egypt only, between Butzer\'s 2.0 and 2.9 million; Janzen: 2.5–3 million in the New Kingdom', '仅埃及，介于布策尔200万与290万之间；扬岑：新王国250万—300万'),
            (*nk(81.8, '−1300 to −1241')[:1], -1300, 'derived', CLIO, PR, *nk(81.8, '−1300 to −1241')[1:],
             2.8, -1300, 'derived', ';'.join((SN, JZ)), DI, 'Egypt only, close to Butzer\'s 2.9 million for 1250 BC', '仅埃及，近布策尔前1250年之290万'),
            (*nk(81.8, '−1240 to −1151')[:1], -1250, 'derived', CLIO, PR, *nk(81.8, '−1240 to −1151')[1:],
             2.9, -1250, 'published', ';'.join((SN, JZ)), PR, 'Butzer: about 2.9 million in the reign of Ramesses II (1250 BC); Janzen 2.5–3, O\'Connor 2.9–4.5', '布策尔：拉美西斯二世时（前1250年）约290万；扬岑250万—300万，奥康纳290万—450万'),
            (*nk(17.0, '−1150 to −1001')[:1], -1150, 'derived', CLIO, PR, *nk(17.0, '−1150 to −1001')[1:],
             2.9, -1180, 'derived', SN, DI, 'Butzer\'s 2.9 million (1250 BC) held under Ramesses III', '布策尔之290万（前1250年）延至拉美西斯三世')]
MEAS[D21] = [(EGY, -1050, 'gis', CLIO, PR, EG_EN, EG_ZH, bz(-1050), -1050, 'derived', BZS, DI, *BZI),
             (EGY, -900, 'gis', CLIO, PR, EG_EN, EG_ZH, bz(-900), -900, 'derived', BZS, DI, *BZI),
             (30, -834, 'estimate', W, DI, 'the Delta and Memphis without the Thebaid, Sais and the Middle Egyptian kingdoms; Cliopatria\'s "Twenty-third Dynasty of Egypt" '
              '(61.6, −800 to −701) draws a Leontopolitan realm over the same land', '不含底比斯地区、塞易斯与中埃及诸王国之三角洲与孟菲斯；Cliopatria“Twenty-third Dynasty of Egypt”'
              '（6.16万，前800—前701年）于同一地域绘勒翁托波利斯辖境',
              1.6, -834, 'estimate', BZS, DI, 'about 45% of the interpolated Butzer figure (3.5 million), the Delta\'s share', '约为布策尔插值（350万）之45%，即三角洲所占')]
MEAS[D23] = [(30, -790, 'estimate', W, DI, 'Upper Egypt from Herakleopolis to Elephantine along the valley; Cliopatria\'s "Twenty-second Dynasty of Egypt" (166.1, −800 to −701) '
              'draws the same Upper Egyptian realm with the deserts', '自赫拉克利奥波利斯至象岛之上埃及河谷；Cliopatria“Twenty-second Dynasty of Egypt”（16.61万，前800—前701年）'
              '于同一上埃及辖境计入沙漠',
              1.3, -790, 'estimate', BZS, DI, 'about 35% of the interpolated Butzer figure (3.6 million)', '约为布策尔插值（360万）之35%')]
MEAS[D24] = [(15, -728, 'estimate', W, DI, 'the western Delta and Memphis', '西三角洲与孟菲斯', 0.8, -728, 'estimate', BZS, DI, 'a fifth of the interpolated Butzer figure', '布策尔插值之五分之一')]
MEAS[D26] = [(EGY, -656, 'gis', CLIO, PR, EG_EN, EG_ZH, bz(-656), -656, 'derived', BZS, DI, *BZI),
             (EGY, -600, 'gis', CLIO, PR, EG_EN + '; Necho II\'s hold on Syria (609–605) was a campaign, not an administration', EG_ZH + '；尼科二世据叙利亚（前609—前605年）为征战而非治理',
              bz(-600), -600, 'derived', BZS, DI, *BZI),
             (round(EGY + 9.3, 1), -545, 'derived', CLIO, PR, f'Egypt proper {EGY:g} (B1 basis) plus Cyprus (9.3), conquered by Amasis (Herodotus 2.182)', f'埃及本土{EGY:g}（B1基准）加雅赫摩斯二世所征服之塞浦路斯（9.3）（希罗多德2.182）',
              bz(-545), -545, 'derived', BZS, DI, *BZI)]
MEAS[D28] = [(EGY, -400, 'gis', CLIO, PR, EG_EN, EG_ZH, bz(-400), -400, 'derived', BZS, DI, *BZI),
             (EGY, -390, 'gis', CLIO, PR, EG_EN, EG_ZH, bz(-390), -390, 'derived', BZS, DI, *BZI),
             (EGY, -370, 'gis', CLIO, PR, EG_EN + '; Cliopatria "Thirtieth Dynasty of Egypt" −383 to −338 has 687.2 with the Western Desert', EG_ZH + '；Cliopatria“Thirtieth Dynasty of Egypt”前383—前338年计入西部沙漠为68.72万',
              bz(-370), -370, 'derived', BZS, DI, *BZI),
             (EGY, -350, 'gis', CLIO, PR, EG_EN, EG_ZH, bz(-350), -350, 'derived', BZS, DI, *BZI)]
MEAS[HER] = [(5, -740, 'estimate', W, DI, 'the Hare nome and its neighbours in Middle Egypt; no Cliopatria layer', '中埃及兔诺姆及其邻近；Cliopatria无图层',
              0.2, -740, 'estimate', BZS, DI, 'one or two nomes of Middle Egypt', '中埃及一二诺姆')]
MEAS[KHA] = [(EGY, -337, 'gis', CLIO, DI, EG_EN + '; Khababash held Memphis and Thebes, perhaps not all the Delta', EG_ZH + '；哈巴巴什据孟菲斯与底比斯，或未尽有三角洲',
              4.0, -337, 'estimate', BZS, DI, 'most of the interpolated Butzer figure (4.5 million)', '布策尔插值（450万）之大部')]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_ or r['scope_id'] in (D22, D29, D30)]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=CI, end_precision=CI, note_en=nen, note_zh=nzh,
                              source=SRCW, links=links, **kw))
d.link_event('E05993', NK, 'party', PH_, source=SRCW)                  # the expulsion of the Hyksos opens the reunified phase (c. 1550)
d.link_event('E02887', D28, 'party', ST_, source=SRCW)                 # Amyrtaeus' revolt starts the merged polity (404)
ev('Accession of Thutmose III', '图特摩斯三世即位', 'evt.succession', -1479, -1479, [(NK, 'party', PH_)],
   'Thutmose III succeeded his father Thutmose II as a child under the regency of his stepmother Hatshepsut, who took the kingship about 1473.',
   '图特摩斯三世幼年继其父图特摩斯二世之位，由继母哈特谢普苏特摄政，后者约于前1473年称王。', certainty=C)
ev('Battle of Megiddo (1457 BC)', '美吉多之战（前1457年）', 'evt.battle', -1457, -1457, [(NK, 'party', '')],
   'Thutmose III defeated a Canaanite coalition led by the king of Kadesh and besieged Megiddo, beginning his seventeen campaigns in the Levant.',
   '图特摩斯三世击败卡迭石王所率迦南联军并围美吉多，开其于黎凡特之十七次远征。')
ev('Atenist reform of Akhenaten', '阿肯那顿之阿吞改革', 'evt.religious', -1353, -1336, [(NK, 'party', PH_)],
   'Amenhotep IV took the name Akhenaten, raised the Aten above the other gods, closed their temples and moved the residence to Akhetaten.',
   '阿蒙霍特普四世改名阿肯那顿，尊阿吞于诸神之上，关闭其神庙，并迁居埃赫塔吞。', place_id='place.akhetaten')
ev('Accession of Ramesses I', '拉美西斯一世即位', 'evt.succession', -1292, -1292, [(NK, 'party', PH_)],
   'Horemheb\'s vizier Paramessu succeeded him as Ramesses I and founded the Nineteenth Dynasty.', '霍伦赫布之维齐尔帕拉美苏继位为拉美西斯一世，开第十九王朝。')
ev('Accession of Setnakhte', '塞特纳赫特即位', 'evt.succession', -1189, -1189, [(NK, 'party', PH_)],
   'Setnakhte ended the strife after Tausret\'s reign and founded the Twentieth Dynasty.', '塞特纳赫特结束塔沃斯塔统治后之纷争，开第二十王朝。')
ev('Battle of the Delta', '三角洲之战', 'evt.battle', -1175, -1175, [(NK, 'party', '')],
   'Ramesses III defeated the Sea Peoples at the mouths of the Nile, as shown at Medinet Habu.', '拉美西斯三世于尼罗河口击败海上民族，见于麦地那哈布神庙。', certainty=PR)
ev('Accession of Smendes', '斯门代斯即位', 'evt.succession', -1077, -1077, [(NK, 'affected', EN_), (D21, 'party', ST_)],
   'At Ramesses XI\'s death Smendes, governor of the north, took the throne at Tanis, while the high priests of Amun ruled the Thebaid.',
   '拉美西斯十一世卒，北方总督斯门代斯于塔尼斯登基，阿蒙大祭司则统治底比斯地区。', place_id='place.tanis')
ev('Accession of Shoshenq I', '舍顺克一世即位', 'evt.succession', -943, -943, [(D21, 'party', PH_)],
   'Shoshenq I, Great Chief of the Ma and son-in-law of Psusennes II, succeeded him and founded the Twenty-second Dynasty.', '马人大酋长、普苏森尼斯二世之婿舍顺克一世继其位，开第二十二王朝。')
ev('Shoshenq I\'s campaign in Canaan', '舍顺克一世远征迦南', 'evt.invasion', -925, -925, [(D21, 'party', '')],
   'Shoshenq I campaigned through Judah and Israel, recorded in the Bubastite Portal at Karnak.', '舍顺克一世用兵犹大与以色列，载于卡纳克之布巴斯提斯门。', certainty=PR)
ev('Division of Egypt under Takelot II', '塔克洛特二世时之埃及分裂', 'evt.partition', -834, -834, [(D21, 'affected', PH_), (D23, 'party', ST_)],
   'After Osorkon II, Takelot II ruled at Thebes as a king of the Libyan house beside Shoshenq III at Tanis; Egypt was no longer united.',
   '奥索尔孔二世之后，塔克洛特二世以利比亚王室之王据底比斯，与塔尼斯之舍顺克三世并立；埃及不再统一。', certainty=DI)
ev('Nimlot\'s kingship at Hermopolis', '尼姆罗特于赫尔莫波利斯称王', 'evt.revolt', -749, -749, [(HER, 'party', ST_), (D23, 'affected', '')],
   'Nimlot, governor of Hermopolis, proclaimed himself king after Osorkon III\'s death.', '赫尔莫波利斯总督尼姆罗特于奥索尔孔三世卒后自立为王。', certainty=DI)
ev('Rise of Tefnakht of Sais', '塞易斯之特夫纳克特兴起', 'evt.revolt', -732, -732, [(D24, 'party', ST_), (D21, 'affected', '')],
   'Tefnakht, Chief of the Ma at Sais, took the western Delta and Memphis as Great Chief of the West.', '塞易斯之马人酋长特夫纳克特以西方大酋长身份取得西三角洲与孟菲斯。', certainty=DI)
ev('Kushite takeover of Thebes', '库施人取得底比斯', 'evt.annexation', -730, -730, [(D23, 'affected', EN_), (KUSH, 'party', '')],
   'Under Kashta and Piye the Kushites took Thebes, where Kashta\'s daughter Amenirdis I became God\'s Wife of Amun.', '卡施塔与皮耶治下库施人取得底比斯，卡施塔之女阿蒙尼尔迪斯一世为阿蒙神妻。',
   place_id='place.thebes', certainty=DI)
ev('Piye\'s campaign in Egypt', '皮耶远征埃及', 'evt.invasion', -728, -728, [(KUSH, 'party', ''), (HER, 'affected', EN_), (D24, 'affected', ''), (D21, 'affected', '')],
   'Piye of Kush defeated Tefnakht\'s coalition, took Hermopolis and Memphis and received the submission of the kings and chiefs of the north (the Victory Stela).',
   '库施之皮耶击败特夫纳克特联军，攻取赫尔莫波利斯与孟菲斯，受北方诸王与酋长之臣服（胜利碑）。', place_id='place.hermopolis')
ev('Kushite conquest of Lower Egypt', '库施征服下埃及', 'evt.invasion', -712, -712, [(KUSH, 'party', ''), (D24, 'affected', EN_), (D21, 'affected', EN_)],
   'Shabaka took Lower Egypt, killed Bakenranef of Sais and ended the Tanite line; Egypt came under the Kushite Twenty-fifth Dynasty.',
   '沙巴卡取得下埃及，杀塞易斯之巴肯拉内夫，终结塔尼斯一系；埃及归库施第二十五王朝。', place_id='place.sais', certainty=DI)
ev('Accession of Psamtik I', '普萨美提克一世即位', 'evt.succession', -664, -664, [(D26, 'party', ST_)],
   'Psamtik I succeeded his father Necho I, killed by the Kushites, as king of Sais under the Assyrians.', '普萨美提克一世继为库施人所杀之其父尼科一世，于亚述治下为塞易斯王。', certainty=C)
ev('Reunification of Egypt by Psamtik I', '普萨美提克一世统一埃及', 'evt.unification', -656, -656, [(D26, 'party', '')],
   'Psamtik I won Upper Egypt peacefully: his daughter Nitocris was adopted as heir of the God\'s Wife of Amun at Thebes.', '普萨美提克一世和平取得上埃及：其女尼托克丽丝于底比斯被收养为阿蒙神妻之继承人。',
   place_id='place.thebes', certainty=C)
ev('Accession of Necho II', '尼科二世即位', 'evt.succession', -610, -610, [(D26, 'party', PH_)],
   'Necho II succeeded Psamtik I and led Egypt\'s army to the Euphrates in support of Assyria.', '尼科二世继普萨美提克一世之位，率埃及军至幼发拉底河援亚述。', certainty=C)
ev('Amasis\' seizure of the throne', '雅赫摩斯二世夺位', 'evt.coup', -570, -570, [(D26, 'party', PH_)],
   'The general Amasis, proclaimed by the army after the failed expedition to Cyrene, defeated and replaced Apries.', '将领雅赫摩斯二世于远征昔兰尼失败后为军队拥立，击败并取代阿普里埃斯。', certainty=C)
ev('Nepherites I\'s seizure of power', '尼斐利提斯一世夺权', 'evt.coup', -399, -399, [(D28, 'party', PH_)],
   'Nepherites I of Mendes defeated Amyrtaeus, executed him at Memphis and founded the Twenty-ninth Dynasty.', '门德斯之尼斐利提斯一世击败阿米尔塔伊奥斯，处死于孟菲斯，开第二十九王朝。',
   place_id='place.memphis', certainty=C)
ev('Nectanebo I\'s seizure of power', '内克塔内布一世夺权', 'evt.coup', -380, -380, [(D28, 'party', PH_)],
   'Nectanebo I, a general from Sebennytos, overthrew Nepherites II and founded the Thirtieth Dynasty.', '塞本尼托斯之将领内克塔内布一世推翻尼斐利提斯二世，开第三十王朝。', certainty=C)
ev('Persian invasion of 373 BC', '前373年波斯入侵', 'evt.invasion', -373, -373, [(D28, 'affected', ''), (ACH, 'party', '')],
   'Pharnabazus and Iphicrates invaded the Delta; Nectanebo I held Memphis and the Nile flood forced them back.', '法尔纳巴佐斯与伊菲克拉特斯入侵三角洲；内克塔内布一世据守孟菲斯，尼罗河泛滥迫其退兵。')
ev('Nectanebo II\'s coup', '内克塔内布二世之政变', 'evt.coup', -360, -360, [(D28, 'party', PH_)],
   'While Teos campaigned in Syria, his nephew Nectanebo was proclaimed king with Agesilaus\' support; Teos fled to Persia.', '泰奥斯远征叙利亚时，其侄内克塔内布在阿格西劳斯支持下被拥立为王；泰奥斯奔波斯。',
   certainty=C)
ev('Revolt of Khababash', '哈巴巴什起事', 'evt.revolt', -338, -338, [(KHA, 'party', ST_), (ACH, 'affected', '')],
   'Khababash rose against the Persian satrapy and was recognised as pharaoh from Memphis to Thebes.', '哈巴巴什起事反抗波斯总督辖地，自孟菲斯至底比斯被承认为法老。', certainty=DI)
ev('Persian recovery of Egypt from Khababash', '波斯自哈巴巴什收复埃及', 'evt.invasion', -336, -336, [(KHA, 'affected', EN_), (ACH, 'party', '')],
   'The Persians recovered Egypt after about two years of Khababash\'s rule; it stayed Persian until Alexander (332).', '哈巴巴什统治约两年后波斯收复埃及；至亚历山大（前332年）仍属波斯。', certainty=DI)
for eid in ('E02821', 'E02820'):                                       # Megiddo 609 and Carchemish 605: Necho II's wars
    if not any(x['event_id'] == eid and x['polity_id'] == D26 for x in d.t['event_polities']):
        d.link_event(eid, D26, 'party', '', source=SRCW)

# ------------------------------------------------------------------ 8. records (exclusions.csv): S284 C012, C013, C021 (D1 a, D2 a, D3 a) and the Saite princes
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', start_precision=CI, end_precision=CI, **kw))
X(name_en='Theban high priests of Amun as rulers of Upper Egypt (Herihor, Piankh, Pinedjem I, Menkheperre, Pinedjem II …), c. 1080–943 BCE',
  name_zh='作为上埃及统治者之底比斯阿蒙大祭司（赫里霍尔、皮安赫、皮努杰姆一世、门赫佩拉、皮努杰姆二世……），约前1080—前943年', start=-1080, end=-943, outcome='i5_v3',
  related_polity_id=D21, source=';'.join((W, LP, UC)),
  reason_en='Tested (S284 C012, D1 a): generals and high priests of the same military family as the Tanite kings, with their own army and revenue, who '
  '"ruled almost independently in Upper Egypt" (UCL) and at times took royal titles (Herihor, Pinedjem I); but they dated their documents by the Tanite '
  'kings\' years, intermarried with them (Psusennes I was Pinedjem I\'s son) and made no war or treaty of their own outside the Thebaid (I5 V3). The '
  'Thebaid counts to P00040 (§7b D1.2) (S286)',
  reason_zh='检验（S284 C012，D1 a）：与塔尼斯诸王同一军人家族之将领与大祭司，自有军队与财源，“几乎独立地统治上埃及”（UCL），间或称王（赫里霍尔、皮努杰姆一世）；然其文书以'
  '塔尼斯诸王纪年，与之通婚（普苏森尼斯一世为皮努杰姆一世之子），且于底比斯地区之外无自行之战争或条约（I5 V3）。底比斯地区计入P00040（§7b D1.2）（S286）')
X(name_en='Kings of Herakleopolis (Peftjauawybast) and Leontopolis (Iuput II), c. 750–715 BCE', name_zh='赫拉克利奥波利斯（佩夫特贾瓦伊巴斯特）与勒翁托波利斯（伊乌普特二世）诸王，约前750—前715年',
  start=-750, end=-715, outcome='i4', related_polity_id=D23, source=';'.join((W, LP, PY, PF)),
  reason_en='Tested (S284 C013, D2 a): Piye\'s Victory Stela names four northern kings; Peftjauawybast of Herakleopolis (king from c. 749, Rudamun\'s '
  'son-in-law, "a loyal vassal of Piye") and Iuput II of Leontopolis are each the only king of their town attested in contemporary records, so they '
  'fail the Levant I4 reading (two successive rulers, S184 R3 a); Hermopolis passes and is added (S286)',
  reason_zh='检验（S284 C013，D2 a）：皮耶胜利碑列北方四王；赫拉克利奥波利斯之佩夫特贾瓦伊巴斯特（约前749年起为王，鲁达蒙之婿，“皮耶忠实之附庸”）与勒翁托波利斯之伊乌普特二世各为其城'
  '同时代记载中唯一之王，不合黎凡特I4读法（相继二王，S184 R3 a）；赫尔莫波利斯合格而增补（S286）')
X(name_en='Great Chiefs of the Ma and other Libyan chiefs of the Delta (Mendes, Sebennytos, Busiris, Pi-Sopdu, Sais before Tefnakht), c. 850–664 BCE',
  name_zh='马人大酋长及三角洲其他利比亚酋长（门德斯、塞本尼托斯、布西里斯、皮索普杜、特夫纳克特之前之塞易斯），约前850—前664年', start=-850, end=-664, outcome='i5_v3',
  related_polity_id=D21, source=';'.join((W, LP, PY)),
  reason_en='Tested (S284 C013, D2 a): hereditary chiefs of their towns (Mendes has a list of chiefs) without royal titles, who acknowledged the Tanite '
  'kings and later the Kushite and Assyrian kings and fought only in coalitions led by others (Tefnakht 728): I5 V3; fewer than the F1 threshold, so '
  'each was tested singly and none made war or treaties on its own account (S286)',
  reason_zh='检验（S284 C013，D2 a）：各城之世袭酋长（门德斯有酋长世系），无王号，承认塔尼斯诸王，后承认库施与亚述诸王，仅参与他人所率之联军（前728年之特夫纳克特）：I5 V3；'
  '数目未及F1门槛，逐一检验，皆无自行之战争或条约（S286）')
X(name_en='Egyptian revolt of Inaros and the elder Amyrtaeus in the marshes, 460–449 BCE', name_zh='伊纳罗斯与沼泽中之老阿米尔塔尤斯之埃及起事，前460—前449年',
  start=-460, end=-449, outcome='i3', related_polity_id=ACH, source=';'.join((W, LP, BR, TH)),
  reason_en='Tested (S284 C021, D3 a): Inaros, "king of the Libyans" from Mareia (Thucydides 1.104), led the Delta in revolt with an Athenian fleet, '
  'defeated the satrap at Papremis and besieged Memphis, but the Persian garrison held the White Wall throughout and Megabyzus took the rebels\' base at '
  'Prosopitis (454); no pharaonic titulary or own state is recorded for him (Chauveau\'s demotic ostraca of Ayn Manawir not read), and Amyrtaeus held '
  'only the marshes until about 449: fails I3 (no proclaimed state; a campaign zone, the v1.57 note) (S286)',
  reason_zh='检验（S284 C021，D3 a）：伊纳罗斯为出自马雷亚之“利比亚人之王”（修昔底德1.104），率三角洲起事，得雅典舰队之助，于帕普雷米斯击败总督并围孟菲斯，然波斯守军始终据守'
  '白城，麦加比佐斯攻取叛军据点普罗索皮提斯（前454年）；其无法老王衔或自立国家之记载（未读肖沃之艾因马纳维尔世俗体陶片），阿米尔塔尤斯仅据沼泽至约前449年：不合I3（未称国家；'
  '属战区，v1.57注）（S286）')
X(name_en='Saite princes under Kushite and Assyrian overlords (Tefnakht II, Nekauba, Necho I), c. 712–664 BCE', name_zh='库施与亚述宗主下之塞易斯王公（特夫纳克特二世、内卡乌巴、尼科一世），约前712—前664年',
  start=-712, end=-664, outcome='i5_v3', related_polity_id=D26, source=';'.join((W, LP, UC)),
  reason_en='The rulers of Sais between Bakenranef\'s death and Psamtik I ("Proto-Saite Dynasty", Manetho; Necho I "local ruler, founder of Dynasty 26", '
  'UCL) held their city under the Kushite kings and were installed or reinstated by Esarhaddon and Ashurbanipal (I5 V1, V3); the gap of more than 25 '
  'years makes the Twenty-sixth Dynasty a new polity (§3.3, the Elam-reading check) (S286)',
  reason_zh='巴肯拉内夫卒后至普萨美提克一世间之塞易斯统治者（曼涅托之“原塞易斯王朝”；尼科一世为“地方统治者，第二十六王朝之奠基者”，UCL）于库施诸王下据其城，并为'
  '以撒哈顿与亚述巴尼拔所立或复立（I5 V1、V3）；相隔逾25年，故第二十六王朝为新政体（§3.3，埃兰读法之核查）（S286）')

# ------------------------------------------------------------------ 9. relations; administrations (W10): none
for f_, t_, typ, s_, e_, nen, nzh in [
        (NK, D21, 'succeeded_by', -1077, '', None, None),
        (D21, KUSH, 'merged_into', -712, '', 'Shabaka took Lower Egypt', '沙巴卡取得下埃及'),
        (D23, KUSH, 'merged_into', -730, '', 'The Kushites took Thebes', '库施人取得底比斯'),
        (D24, KUSH, 'merged_into', -712, '', 'Shabaka killed Bakenranef', '沙巴卡杀巴肯拉内夫'),
        (HER, D23, 'split_from', -749, '', 'Nimlot, governor under Osorkon III, proclaimed himself king', '奥索尔孔三世治下之总督尼姆罗特自立为王'),
        (HER, KUSH, 'vassal_of', -728, -725, 'Nimlot submitted to Piye and was reconfirmed', '尼姆罗特臣服皮耶并获确认'),
        (D26, ACH, 'merged_into', -525, '', 'Cambyses II conquered Egypt', '冈比西斯二世征服埃及'),
        (D28, ACH, 'merged_into', -343, '', 'Artaxerxes III reconquered Egypt', '阿尔塔薛西斯三世重新征服埃及'),
        (KHA, ACH, 'split_from', -338, '', 'Khababash revolted against the satrapy', '哈巴巴什起事反抗总督辖地'),
        (KHA, ACH, 'merged_into', -336, '', 'The Persians recovered Egypt', '波斯收复埃及')]:
    if any((r['from_id'], r['to_id'], r['type']) == (f_, t_, typ) for r in d.t['relations']):
        continue
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=PR, source=SRCW, note_en=nen or '', note_zh=nzh or '')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags: none attested (§7c strict)
for pid_, name, rel_, q, nen, nzh in [
        (NK, 'Seventeenth Dynasty of Egypt', 'part', 'Q642301', 'Snapshot −1600 to −1501 (34.7 thousand km²), the Theban kingdom of the first phase', '快照前1600—前1501年（3.47万平方公里），即第一阶段之底比斯王国'),
        (NK, 'New Kingdom of Egypt', 'same', 'Q180568', 'Snapshots −1500 to −1001 (635.8–708.8 thousand km² with the deserts, Nubia and the Levant); the data has c. 1580–1077; '
         'the −1000 to −801 snapshots under the same name are the Third Intermediate Period (date_check)', '快照前1500—前1001年（含沙漠、努比亚与黎凡特，63.58万—70.88万平方公里）；本数据为约前1580—前1077年；'
         '同名之前1000—前801年快照属第三中间期（date_check）'),
        (D21, 'New Kingdom of Egypt', 'part', 'Q180568', 'The −1000 to −801 snapshots (340.6 thousand km²), Egypt under the Twenty-first and Twenty-second Dynasties drawn under the New Kingdom\'s name (date_check)',
         '前1000—前801年快照（34.06万平方公里），以新王国之名所绘之第二十一、第二十二王朝埃及（date_check）'),
        (D21, 'Twenty-third Dynasty of Egypt', 'part', 'Q748170', 'Snapshots −800 to −701 (61.6 thousand km²): a Delta and Middle Egyptian realm after Kitchen\'s Leontopolis model, over the land of the Tanite kingdom',
         '快照前800—前701年（6.16万平方公里）：依基钦勒翁托波利斯模型所绘之三角洲与中埃及辖境，覆盖塔尼斯王国之地'),
        (D23, 'Twenty-second Dynasty of Egypt', 'part', 'Q737629', 'Snapshots −800 to −701 (166.1 thousand km² with the deserts): Upper Egypt, the Theban line that the data calls the Twenty-third Dynasty (name differs)',
         '快照前800—前701年（含沙漠16.61万平方公里）：上埃及，即本数据所称第二十三王朝之底比斯王系（名称不同）'),
        (D26, 'Twenty-sixth Dynasty of Egypt', 'same', 'Q662410', 'Snapshots −615 to −501 (452.8–464.3 thousand km² with the deserts); the data has 664–525 (date_check)',
         '快照前615—前501年（含沙漠45.28万—46.43万平方公里）；本数据为前664—前525年（date_check）'),
        (D28, 'Thirtieth Dynasty of Egypt', 'part', 'Q386303', 'Snapshots −383 to −338 (687.2 thousand km² with the Western Desert); the data has 404–343 with the Twenty-eighth and Twenty-ninth Dynasties (date_check)',
         '快照前383—前338年（含西部沙漠68.72万平方公里）；本数据为前404—前343年，含第二十八、第二十九王朝（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with anchors no. 9 (Achaemenid Empire, A A A B A B), 14 (Old Kingdom) and 15 (Eighth Dynasty) and with S285.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ET = g('C', 'Standard Egyptian techniques of the period.', '当时埃及通行技术。')
RT = {
  NK: [CC(g('C', 'A Theban economy cut off from the Delta trade.', '与三角洲贸易隔绝之底比斯经济。'), g('B', 'Seqenenre and Kamose took the war to the Hyksos.', '塞格嫩拉与卡摩斯对希克索斯开战。'),
          g('C', 'Royal tombs at Dra Abu el-Naga and the Coptos decree.', '德拉阿布纳加王陵与科普托斯敕令。'), ET, g('C', 'A Theban royal line with local officials.', '有地方官吏之底比斯王系。'),
          g('C', 'Ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Recovery and Nubian gold after the reunification.', '重新统一后之复苏与努比亚黄金。'), g('A', 'Expelled the Hyksos, conquered Nubia and raided to the Euphrates.', '驱逐希克索斯，征服努比亚并远袭幼发拉底河。'),
          g('B', 'Temples at Karnak and the Valley of the Kings begun.', '卡纳克神庙与帝王谷之始。'), g('B', 'Chariot armies and composite bows in Egyptian service.', '战车军团与复合弓为埃及所用。'),
          g('B', 'Viziers and a viceroy of Kush.', '维齐尔与库施总督。'), g('B', 'Order and prosperity restored.', '秩序与繁荣恢复。')),
       CC(g('A', 'Tribute of an empire from Nubia to Syria and Punt trade.', '自努比亚至叙利亚之帝国贡赋与蓬特贸易。'), g('A', 'Thutmose III\'s seventeen campaigns made Egypt a great power.', '图特摩斯三世之十七次远征使埃及成为强国。'),
          g('A', 'Deir el-Bahari, Karnak and Luxor; the Amarna letters\' great-king diplomacy.', '代尔拜赫里、卡纳克与卢克索；阿马尔那书信之大王外交。'), g('B', 'Large stone temples and glass making.', '大型石构神庙与玻璃制造。'),
          g('A', 'Two viziers, a provincial system and governors in Canaan and Kush.', '两维齐尔、地方体制与迦南、库施之总督。'), g('B', 'Wide prosperity in the core.', '核心区普遍繁荣。')),
       CC(g('B', 'Still rich, disrupted by the move to Akhetaten.', '仍富庶，迁都埃赫塔吞致扰乱。'), g('C', 'Influence lost in Syria to the Hittites.', '在叙利亚之影响为赫梯所夺。'),
          g('A', 'Amarna art, the Hymn to the Aten and Tutankhamun\'s tomb.', '阿马尔那艺术、《阿吞颂》与图坦卡蒙墓。'), g('B', 'Talatat block building and fine metalwork.', '塔拉塔特石块建筑与精美金属工艺。'),
          g('C', 'Religious upheaval, then Horemheb\'s reforming edict.', '宗教动荡，后有霍伦赫布之改革敕令。'), g('C', 'Disruption of the temples and their economy.', '神庙及其经济受扰。')),
       CC(g('A', 'Peak prosperity under Ramesses II.', '拉美西斯二世时之繁荣顶峰。'), g('A', 'Kadesh and a treaty of equals with the Hittites.', '卡迭石之战与赫梯之对等和约。'),
          g('A', 'Abu Simbel, the Ramesseum and Pi-Ramesses.', '阿布辛拜勒、拉美西姆与培尔—拉美西斯。'), g('B', 'Monumental building on the largest scale.', '最大规模之纪念性营建。'),
          g('A', 'An effective state across Egypt, Nubia and Canaan.', '于埃及、努比亚与迦南有效治理之国家。'), g('B', 'Prosperity for the workmen of Deir el-Medina.', '代尔麦地那工匠之富足。')),
       CC(g('C', 'Grain shortages, strikes and tomb robberies.', '粮荒、罢工与盗墓。'), g('B', 'Ramesses III repelled the Sea Peoples and the Libyans.', '拉美西斯三世击退海上民族与利比亚人。'),
          g('B', 'Medinet Habu and the Great Harris Papyrus.', '麦地那哈布与《大哈里斯纸草》。'), ET, g('C', 'Weak kings and rising high priests.', '王权衰弱，大祭司兴起。'),
          g('C', 'The first recorded strike; famine at the end.', '首次有记载之罢工；末期饥荒。'))],
  D21: [CC(g('C', 'A smaller economy with trade through Tanis.', '经塔尼斯贸易之较小经济。'), g('C', 'Siamun\'s raid into Philistia; no lasting conquest.', '西阿蒙袭非利士；无持久征服。'),
           g('B', 'The silver burials of Tanis and the royal caches.', '塔尼斯之银棺葬与王室木乃伊窖藏。'), ET, g('C', 'The Thebaid under the high priests.', '底比斯地区由大祭司治理。'), g('C', 'Ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Reunified revenues and temple wealth.', '统一后之财源与神庙财富。'), g('B', 'Shoshenq I\'s campaign in Canaan; troops at Qarqar.', '舍顺克一世远征迦南；援军赴卡尔卡尔。'),
           g('B', 'The Bubastite Portal and Osorkon II\'s Bubastis hall.', '布巴斯提斯门与奥索尔孔二世之布巴斯提斯大厅。'), ET, g('B', 'Royal sons as high priests held Thebes.', '王子任大祭司以控底比斯。'),
           g('C', 'Ordinary for the period.', '同期一般水平。')),
        CC(g('C', 'Revenue shared with the Delta chiefs.', '财源与三角洲酋长分享。'), g('C', 'No wars of its own beyond the Delta; submitted to Piye.', '三角洲之外无自身战事；臣服皮耶。'),
           g('C', 'Building at Tanis continued.', '塔尼斯营建延续。'), ET, g('D', 'Authority fragmented among chiefs and rival kings.', '权力分散于酋长与对立王之间。'), g('C', 'Ordinary for the period.', '同期一般水平。'))],
  D23: [CC(g('C', 'A Theban economy shared with the temple of Amun.', '与阿蒙神庙共享之底比斯经济。'), g('C', 'Civil wars around Thebes.', '底比斯周边之内战。'),
           g('C', 'Theban temple building and God\'s Wives.', '底比斯神庙营建与神妻制度。'), ET, g('D', 'Rival kings and repeated revolts.', '对立王与反复叛乱。'), g('C', 'Ordinary for the period.', '同期一般水平。'))],
  D24: [CC(L('a western Delta economy.', '西三角洲经济。'), g('C', 'Led a coalition and lost to Piye.', '率联军而败于皮耶。'), g('C', 'Bocchoris\' laws remembered by the Greeks.', '希腊人所记波克霍利斯之法律。'), ET,
           g('C', 'A chief turned king with allied chiefs.', '由酋长称王，倚盟友酋长。'), g('C', 'Ordinary for the period.', '同期一般水平。'))],
  D26: [CC(g('A', 'Grain, trade with Greece and the port of Naukratis.', '谷物、对希腊贸易与瑙克拉提斯港。'), g('B', 'Reunited Egypt with Greek and Carian mercenaries.', '以希腊与卡里亚雇佣兵统一埃及。'),
           g('A', 'The Saite renaissance of classical forms.', '复兴古典形式之塞易斯文艺复兴。'), g('B', 'Fine stone working and early demotic.', '精湛石作与早期世俗体。'),
           g('A', 'A restored central administration with Thebes held through the God\'s Wife.', '恢复之中央行政，以神妻控底比斯。'), g('B', 'Prosperity after the wars.', '战后之繁荣。')),
        CC(g('A', 'The Nile–Red Sea canal and wide trade.', '尼罗河—红海运河与广泛贸易。'), g('B', 'Megiddo won, Carchemish lost; a Nubian campaign.', '胜于美吉多，败于卡尔凯美什；远征努比亚。'),
           g('B', 'Continued Saite art and temples.', '塞易斯艺术与神庙延续。'), g('B', 'A trireme navy and the circumnavigation of Africa.', '三列桨舰队与环航非洲。'),
           g('B', 'Effective rule, strained by mercenary revolts.', '统治有效，受雇佣兵兵变所困。'), g('B', 'Ordinary prosperity for Egypt.', '埃及一般之富庶。')),
        CC(g('A', 'Herodotus\' twenty thousand towns; trade through Naukratis.', '希罗多德所谓两万城镇；经瑙克拉提斯之贸易。'), g('C', 'Took Cyprus but lost to Persia.', '取得塞浦路斯而败于波斯。'),
           g('B', 'Temples at Sais and Memphis; ties with Greek sanctuaries.', '塞易斯与孟菲斯之神庙；与希腊圣所之联系。'), g('B', 'Fine stone working.', '精湛石作。'),
           g('B', 'Amasis\' strong rule and laws.', '雅赫摩斯二世之强力统治与法律。'), g('B', 'Prosperity remembered by the Greeks.', '为希腊人所记之繁荣。'))],
  D28: [CC(L('a Delta economy in revolt.', '起事中之三角洲经济。'), g('C', 'Drove the Persians out of Egypt.', '逐波斯人出埃及。'), L('few monuments.', '纪念物甚少。'), ET,
           g('C', 'One king, overthrown after five years.', '仅一王，五年后被推翻。'), g('C', 'Ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Recovery and grain supplies to Greek allies.', '复苏并向希腊盟友供粮。'), g('B', 'Repelled the Persian invasion of 385–383.', '击退前385—前383年之波斯入侵。'),
           g('B', 'Temples restored by Hakor.', '哈科尔修复神庙。'), ET, g('C', 'Usurpations and short reigns.', '篡位与短暂在位。'), g('C', 'Ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Temple wealth and Greek trade.', '神庙财富与希腊贸易。'), g('B', 'Stopped the Persians at Mendes (373); Teos\' Syrian campaign.', '于门德斯阻止波斯人（前373年）；泰奥斯远征叙利亚。'),
           g('B', 'Temple building from Philae to the Delta.', '自菲莱至三角洲之神庙营建。'), ET, g('B', 'Stable rule under Nectanebo I.', '内克塔内布一世治下统治稳定。'), g('C', 'Teos\' heavy taxes caused unrest.', '泰奥斯之重税引发动荡。')),
        CC(g('B', 'A prosperous Delta and temple economy.', '繁荣之三角洲与神庙经济。'), g('B', 'Repelled Persia in 351, lost at Pelusium in 343.', '前351年击退波斯，前343年败于培琉喜阿姆。'),
           g('B', 'The last great native temple builder.', '最后一位大规模营建神庙之本土君主。'), ET, g('B', 'Effective rule until the conquest.', '征服前统治有效。'), g('C', 'Ordinary for the period.', '同期一般水平。'))],
  HER: [CC(L('a Middle Egyptian nome economy.', '中埃及诺姆经济。'), g('C', 'Joined Tefnakht\'s coalition and lost a siege to Piye.', '加入特夫纳克特联军，于围城中败于皮耶。'),
           L('few monuments.', '纪念物甚少。'), ET, L('a local royal line.', '地方王系。'), L('ordinary for the period.', '同期一般水平。'))],
  KHA: [CC(L('a revolt economy under Persian pressure.', '波斯压力下之起事经济。'), L('held Egypt about two years.', '据埃及约两年。'), g('C', 'An Apis burial in his year 2.', '其第二年之阿皮斯葬礼。'), ET,
           L('a pharaoh recognised from Memphis to Thebes.', '自孟菲斯至底比斯被承认之法老。'), L('ordinary for the period.', '同期一般水平。'))]}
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
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW)
