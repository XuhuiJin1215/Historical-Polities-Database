"""S130 — S3-G02-B2: Java, Sumatra and Bali to 1527 — the second Southeast Asia batch.
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S130-G02-B2.md. Template: changes/S129_G02_B1.py (adds as S125_G01_G6c.py).

Polities (10): Tarumanagara P00183, Sunda Kingdom P00289, Srivijaya P00290, Mataram Kingdom P00306, Bali Kingdom P00389,
Kahuripan P00457, Kediri Kingdom P00473, Janggala P00475, Singhasari P00570, Majapahit P00616.
Adds (4, S128 plan; R4 a): Kantoli, Kutai Martadipura, Kalingga, Melayu (Dharmasraya). Records: Kanjuruhan (i4), Pannai (i4, R4).
Galuh (C039) stays part of Sunda (S128 "part"); Cliopatria's "Galuh Kingdom" is a crosswalk row of Sunda.
Section 0 enters the coordinates that the S129 fetch could not find (Isanapura, Vyadhapura).

Switches (recommendation first; see the report):
  D1 West Java under the I4 case note (v1.16) — the dates before c. 1030 rest on the Wangsakerta manuscripts:
      'a' Tarumanagara from Purnawarman's inscriptions (c. 400, century) to 669 (traditional end kept, disputed); Sunda from the
          Kebon Kopi II inscription (932) to 1579; the 27 ruler rows that rest only on Wangsakerta dates are deleted (the 19 kings
          669–1030 and eight kings 1042–1175 and 1297–1340 who are not in enwiki's list); traditional starts in the span notes.
    | 'b' keep the legacy spans (358–669, 669–1579) and all rows, marked disputed, with the Wangsakerta caveat in the notes.
  D2 Kalingga's end:
      'a' c. 716, the accession of Sanjaya of Mataram (the Xin Tangshu's "Heling" embassies of 766–873 are the Mataram court).
    | 'b' 818, the last "Heling" embassy of the S128 screening (overlaps Mataram 716–818).
  D3 Jayakatwang's Kediri (1292–1293):
      'a' recorded as an exclusion (i3: under a year, ended by the Yuan army and Raden Wijaya); it cannot continue Kediri, whose
          interruption 1222–1292 exceeds §3.3's 25 years.
    | 'b' its own polity "Gelang-gelang" 1292–1293 (enwiki: "second Kingdom of Kediri, also known as Gelang-Gelang"), restoration_of Kediri.
  D4 Bali after Singhasari's conquest (1284): Javanese governors administered the island until the Warmadewa line returned (before
     1324); a gap of 39 years with the administration taken over, so §3.3 criterion 5 (25 years) applies:
      'a' the Bali Kingdom ends 1284; the second Warmadewa line (c. 1324–1343) is its own polity, restoration_of P00389.
    | 'b' no gap: the governors' years are a phase of the Bali Kingdom (legacy reading; conflicts with A.3 and §3.3a).
  Melayu (no switch): the S128 plan gave Melayu two spans (645–692, 1028–1347); the gap of 335 years fails §3.3 criterion 5, so the
     Jambi–Dharmasraya kingdom (1028–1347) is its own polity, restoration_of Yijing's Malayu (645–692).
  D5 Majapahit's controlled area (§7b: tributaries and paper claims not counted):
      'a' the Javanese core (Cliopatria's East and Central Java polygon) plus Bali from 1343, derived: 78–94 thousand km², Area D.
    | 'b' Cliopatria's polygons as drawn (they include Sumatra from 1294 and the Nagarakretagama's tributaries 1352–1474):
          405–1,001.5 thousand km², Area C, and B for 1352–1474.

Run from the repo root:  python changes/S130_G02_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S130_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S130')
DATE = '2026-11-11'
W = 'enwiki'
WZ = 'enwiki;zhwiki'
TAR, SUN, SRI, MAT, BAL, KAH, KED, JAN, SIN, MAJ = ('P00183', 'P00289', 'P00290', 'P00306', 'P00389', 'P00457', 'P00473',
                                                     'P00475', 'P00570', 'P00616')
OLD = (TAR, SUN, SRI, MAT, BAL, KAH, KED, JAN, SIN, MAJ)
SEA = 'reg.southeast_asia'

# ------------------------------------------------------------------ 0. S129 fetch follow-up: coordinates entered by hand (W5)
d.set_term('places', 'place.isanapura', source='enwiki', lat='12.8708', lon='105.0431',
           reason='S129 fetch found no coordinates: Sambor Prei Kuk (enwiki), the site of Isanapura')
d.set_term('places', 'place.vyadhapura', source='enwiki', lat='11.2333', lon='105.3667',
           reason='S129 fetch found no coordinates: Ba Phnum District (enwiki), the probable site of Vyadhapura')

# ------------------------------------------------------------------ sources
for args in [
        ('xintangshu222c_ws', 'Ouyang Xiu et al., Xin Tangshu (新唐书), ch. 222c, Southern Man (南蛮下: 诃陵, 室利佛逝, 单单 …), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/新唐書/卷222下', DATE,
         'Heling: embassies in the Zhenguan era, Queen Ximo (悉莫) in the Shangyuan era (674–676), the ancestor Jiyan\'s move east, embassies in the Dali era, 813, to the Dahe era and in the Xiantong era; Shilifoshi: embassies from Xianheng to Kaiyuan; Duoluomo named only as a direction in the Dandan entry'),
        ('britannica_majapahit', 'Encyclopaedia Britannica, "Majapahit empire"', 'https://www.britannica.com/place/Majapahit-empire', DATE,
         'Read through a search extract: Vijaya controlled Bali, Madura, Malayu and Tanjungpura; "others maintain that its territory was confined to eastern Java and Bali"'),
        ('britannica_srivijaya', 'Encyclopaedia Britannica, "Srivijaya empire"', 'https://www.britannica.com/place/Srivijaya-empire', DATE,
         'Read through a search extract: the Chola seizure of Palembang (1025); by the end of the 12th century Srivijaya reduced and its role taken by Malayu (Jambi)'),
        ('sastrawan2020', 'Wayan Jarrah Sastrawan, "Was Majapahit really an empire?", New Mandala (2020)', 'https://www.newmandala.org/was-majapahit-really-an-empire/', DATE,
         'Read through a search extract: the Balawi inscription (1305), Jayanagara\'s wars in Java 1309–1323, the outer islands as dependencies paying homage'),
        ('lubis2002', 'Nina H. Lubis, "Kontroversi tentang naskah Wangsakerta", Humaniora 14 (2002), 20–26', 'https://journal.ugm.ac.id/jurnal-humaniora', DATE,
         'Not read directly: cited by enwiki ("History of Sunda Kingdom", talk page of "Galuh Kingdom") for the view that the Wangsakerta manuscripts are a 20th-century forgery')]:
    d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): contemporary records (inscriptions, Chinese embassy records) at the midpoint.',
       '证据等级A（I4 v1.24）：中点有同时代记载（碑铭、中国史籍所载遣使）。')
WANG = ('The Wangsakerta manuscripts (Cirebon, said to date from 1677–1698) give exact years for the kings before c. 1030; historians now discount them as a probable 20th-century forgery (enwiki, citing Lubis 2002).',
        '旺萨克尔塔抄本（井里汶，自称1677—1698年成书）给出约1030年前诸王之确切年份；史家今多视为20世纪伪作而不采（英文维基，引卢比斯2002年）。')

# ------------------------------------------------------------------ 1. polities: enwiki titles, codes (A4: Cliopatria × Natural Earth), founders
d.set_polity(TAR, enwiki='Tarumanagara', name_zh='多罗磨', source='enwiki;xintangshu222c_ws')
d.set_polity(SUN, enwiki='Sunda Kingdom', source=W, **({'founder_en': '', 'founder_zh': ''} if SW['D1'] == 'a' else {}))
d.set_polity(SRI, enwiki='Srivijaya', present_day_codes='IDN;MYS;THA', founder_en='Dapunta Hyang Sri Jayanasa', founder_zh='阇耶那沙', source=W)
d.set_polity(MAT, enwiki='Mataram kingdom', source=W)
d.set_polity(BAL, enwiki='Bali Kingdom', source=W)
d.set_polity(KAH, enwiki='Kahuripan', source=W)
d.set_polity(KED, enwiki='Kediri kingdom', source=W)
d.set_polity(JAN, enwiki='Janggala', source=W)
d.set_polity(SIN, enwiki='Singhasari', source=W)
d.set_polity(MAJ, enwiki='Majapahit', present_day_codes='IDN' if SW['D5'] == 'a' else 'IDN;MYS', source=W)

# ------------------------------------------------------------------ 2. adds (S128 screening, R4 a)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason):
    pid = d.add_polity(fields={'region_id': SEA, 'evidence_tier': 'A', 'present_day_codes': 'IDN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

KAN = newp('kantoli', fields={'name_en': 'Kantoli', 'name_zh': '干陀利', 'enwiki': 'Kantoli'},
    spans=[{'start': 455, 'end': 563, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;liangshu54_ws',
            'note_en': 'S3-G02-B2 (S130), R4 a: a South Sumatran kingdom (Kuntala) known from Chinese embassy records — Song (455), Liang (502, 518, 520) — that name three kings. Span from the first embassy read (455; the S128 screen listed 441, not confirmed) to the last one listed in the screen (563, Chen; not reread). The Xin Tangshu\'s "Sanfoqi was formerly Kantoli" makes it a predecessor of Srivijaya; the centre (Jambi or Palembang) is unknown. ' + T_A[0],
            'note_zh': 'S3-G02-B2（S130），R4 a：南苏门答腊之国（Kuntala），见于中国遣使记载——宋（455年）、梁（502、518、520年）——载三王之名。时段自所读首次遣使（455年；S128筛查列441年，未能核实）至筛查所列末次（563年，陈；未复核）。《新唐书》“三佛齐，本干陀利”，故为室利佛逝之前身；中心（占碑或巨港）不明。' + T_A[1]}],
    phases=[P(455, 563, 'Kantoli embassies', '干陀利遣使时期',
              'From the embassy of King Sri Varanarendra to the Liu Song (455): kings of Indian name, a Buddhist court whose king dreamt of the Liang emperor (502), and embassies until the Chen.',
              '自释婆罗那怜陁王遣使刘宋（455年）起：诸王用天竺名，王廷崇佛，其王梦见梁武帝（502年），遣使至陈。')],
    src='enwiki;zhwiki;liangshu54_ws', reason='S3-G02-B2 (S130), S128 R4 a')

KUT = newp('kutai', fields={'name_en': 'Kutai Martadipura', 'name_zh': '古泰马塔迪普拉', 'founder_en': 'Aśwawarman', 'founder_zh': '阿湿婆跋摩'},
    spans=[{'start': 350, 'end': 450, 'start_precision': 'century', 'end_precision': 'century', 'certainty': 'probable', 'source': 'enwiki',
            'note_en': 'S3-G02-B2 (S130): the kingdom of the seven yūpa inscriptions of Mūlavarman at Muara Kaman on the Mahakam, in Sanskrit and Pallava script of the later 4th century; they name three generations (Kudungga, Aśwawarman "founder of the dynasty", Mūlavarman). The span is the generation of the inscriptions (floruit, c. 350–450); the later history is unknown, and the Kutai Martapura of local tradition (to 1635) is not counted. Evidence tier A (I4 v1.24): the polity\'s own inscriptions.',
            'note_zh': 'S3-G02-B2（S130）：马哈坎河畔木阿拉卡曼之牟罗跋摩七方祭柱（yūpa）碑铭所载之国，梵文、帕拉瓦字体，属4世纪后期；载三代（昆冬加、“王统之创立者”阿湿婆跋摩、牟罗跋摩）。时段为碑铭之世代（在位约350—450年）；其后历史不明，地方传说之古泰马塔普拉（至1635年）不计。证据等级A（I4 v1.24）：本国碑铭。'}],
    phases=[P(350, 450, 'Kingdom of Mūlavarman', '牟罗跋摩之国',
              'The generation of the yūpa inscriptions: Mūlavarman, "lord of kings", conquered his neighbours, performed Vedic sacrifices and gave gold and cattle to the Brahmins.',
              '祭柱碑铭之世代：“诸王之主”牟罗跋摩征服邻邦，行吠陀祭祀，以金、牛施婆罗门。')],
    src='enwiki', reason='S3-G02-B2 (S130), S128 screening (own inscriptions)')

KAL_END = 716 if SW['D2'] == 'a' else 818
KAL = newp('kalingga', fields={'name_en': 'Kalingga', 'name_zh': '诃陵', 'enwiki': 'Kalingga kingdom'},
    spans=[{'start': 640, 'end': KAL_END, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;xintangshu222c_ws',
            'note_en': ('S3-G02-B2 (S130), R4 a: the north Central Javanese kingdom of Heling (诃陵, also 阇婆) in the Tang histories: an embassy in the Zhenguan era (c. 640), Queen Ximo (Shima) in the Shangyuan era (674–676), the monk Huining\'s stay (664–667); the Sojomerto inscription (7th century). '
                        + ('Ends c. 716 (S130 D2 a) with the accession of Sanjaya of Mataram, whom tradition makes Shima\'s descendant; the Xin Tangshu continues to call Java "Heling" for embassies until the Xiantong era (860–873), which belong to the Mataram court.' if SW['D2'] == 'a'
                           else 'Ends 818 (S130 D2 b), the last Heling embassy of the S128 screen; the Xin Tangshu records Heling embassies until the Xiantong era (860–873), and the years after 716 overlap Mataram.') + ' ' + T_A[0]),
            'note_zh': ('S3-G02-B2（S130），R4 a：唐史所载中爪哇北部之诃陵（又名阇婆）：贞观中遣使（约640年），上元间（674—676年）女王悉莫，僧会宁留居（664—667年）；索若默托碑铭（7世纪）。'
                        + ('约716年止（S130 D2 a），即马打兰珊阇耶即位，传说其为悉莫之后裔；《新唐书》至咸通间（860—873年）仍称爪哇遣使为“诃陵”，此属马打兰王廷。' if SW['D2'] == 'a'
                           else '818年止（S130 D2 b），即S128筛查所列末次诃陵遣使；《新唐书》载诃陵遣使至咸通间（860—873年），716年后与马打兰重叠。') + T_A[1])}],
    phases=[P(640, KAL_END, 'Kingdom of Heling', '诃陵国',
              'From the first Tang embassy (Zhenguan era, c. 640): a coastal kingdom of Central Java with letters and astronomy, Queen Shima\'s strict rule (674) and Buddhist translation under Jnanabhadra.',
              '自首次遣使于唐（贞观中，约640年）起：中爪哇沿海之国，有文字、知星历，女王悉莫令行禁止（674年），若那跋陀罗助译佛经。')],
    src='enwiki;xintangshu222c_ws', reason='S3-G02-B2 (S130), S128 R4 a')

MEL = newp('malayu', fields={'name_en': 'Malayu', 'name_zh': '末罗瑜'},
    spans=[{'start': 645, 'end': 692, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki',
            'note_en': 'S3-G02-B2 (S130), R4 a: Malayu (末罗瑜) of the Xin Tangshu (envoys c. 645) and of Yijing (671, 688–695), on the Batanghari (Jambi). Absorbed by Srivijaya by 692 (Yijing: "now changed to Shilifoshi"; Srivijaya\'s expedition of 682–686). The Jambi–Dharmasraya kingdom of 1028–1347 is a separate polity (§3.3 criterion 5: a gap of 335 years). No article of its own: enwiki "Melayu Kingdom" covers both. ' + T_A[0],
            'note_zh': 'S3-G02-B2（S130），R4 a：《新唐书》（约645年遣使）与义净（671、688—695年）所记之末罗瑜，在巴当哈里河（占碑）。至692年为室利佛逝所并（义净：“今改为室利佛逝”；室利佛逝682—686年之远征）。1028—1347年之占碑—达摩斯拉耶王国另为一政权（§3.3第5条：间隔335年）。无独立条目：英文维基“末罗瑜王国”兼述二者。' + T_A[1]}],
    phases=[P(645, 692, 'Malayu of Yijing', '义净所记末罗瑜',
              'From the Tang embassy (c. 645): a Buddhist port on the Batanghari visited by Yijing (671), until Srivijaya absorbed it (by 692).',
              '自遣使于唐（约645年）起：巴当哈里河之佛教港口，义净到访（671年），至为室利佛逝所并（692年前）止。')],
    src='enwiki;zhwiki', reason='S3-G02-B2 (S130), S128 R4 a')

MEL2 = newp('melayu', fields={'name_en': 'Melayu Kingdom', 'name_zh': '末罗瑜王国', 'enwiki': 'Melayu Kingdom'},
    spans=[{'start': 1028, 'end': 1347, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;britannica_srivijaya',
            'note_en': 'S3-G02-B2 (S130): the Jambi kingdom that the Chinese still called Sanfoqi, from the embassy of 1028, sent from Jambi after the Chola sack of Palembang (1025) (enwiki "Melayu Kingdom": "independence restored 1028"; Britannica: by the end of the 12th century Malayu, based in Jambi, had taken Srivijaya\'s role). The Mauli dynasty at Dharmasraya from 1183 (Grahi inscription); Singhasari\'s Pamalayu expedition (1275) and the Padang Roco statue (1286). Ends 1347, when Adityawarman moved the court to Pagaruyung (P00649). Own polity, restoration_of Malayu (645–692; §3.3 criterion 5). ' + T_A[0],
            'note_zh': 'S3-G02-B2（S130）：中国仍称“三佛齐”之占碑王国，自朱罗攻破巨港（1025年）后由占碑所遣之1028年使起（英文维基“末罗瑜王国”：“1028年恢复独立”；大英百科：至12世纪末，以占碑为中心之末罗瑜取代室利佛逝之地位）。1183年起达摩斯拉耶之毛利王朝（猜耶碑）；新柯沙里之“征末罗瑜”（1275年）与巴东罗科造像（1286年）。1347年阿迭多跋摩迁王廷至帕加鲁永（P00649）而止。另为一政权，restoration_of 末罗瑜（645—692年；§3.3第5条）。' + T_A[1]}],
    phases=[P(1028, 1183, 'Sanfoqi at Jambi', '占碑之三佛齐',
              'Long phase: no datable turning point. From the Sanfoqi embassy of 1028, sent from Jambi after the Chola raids: embassies from Jambi (1079, 1082, 1088) as the trade centre moved from Palembang.',
              '长阶段：无可确定年份之转折点。自朱罗袭击后由占碑所遣之三佛齐使（1028年）起：占碑遣使（1079、1082、1088年），贸易中心自巨港移至占碑。'),
            P(1183, 1275, 'Mauli dynasty at Dharmasraya', '达摩斯拉耶之毛利王朝',
              'From the Grahi inscription (1183) of Trailokyaraja Maulibhushana Warmadewa, who gave orders to a regent at Grahi on the peninsula: the Mauli kings at Dharmasraya on the upper Batanghari.',
              '自特赖洛迦罗阇·毛利布沙那·跋摩提婆之猜耶碑（1183年）起，其令半岛猜耶之摄政造像：毛利诸王都巴当哈里河上游之达摩斯拉耶。'),
            P(1275, 1347, 'From the Pamalayu expedition', '自“征末罗瑜”起',
              'From Kertanegara\'s Pamalayu expedition (1275): the Amoghapasa statue sent to King Tribhuwanaraja (Padang Roco, 1286), Javanese suzerainty under Singhasari and Majapahit, Akarendrawarman and Adityawarman.',
              '自格尔塔纳加拉之“征末罗瑜”（1275年）起：赠特里布瓦那罗阇王不空羂索像（巴东罗科，1286年），先后受新柯沙里、满者伯夷宗主，阿卡伦德拉跋摩与阿迭多跋摩。')],
    src='enwiki;britannica_srivijaya', reason='S3-G02-B2 (S130), S128 R4 a; own polity under §3.3 criterion 5')

if SW['D4'] == 'a':
    BAL2 = newp('bali2', fields={'name_en': 'Bali Kingdom', 'name_zh': '巴厘王国', 'qualifier_en': 'Second Warmadewa line', 'qualifier_zh': '第二跋摩提婆王系',
                                 'founder_en': 'Mahaguru Dharmottungga Warmadewa', 'founder_zh': '摩诃古鲁·达摩东伽·跋摩提婆'},
        spans=[{'start': 1324, 'end': 1343, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki',
                'note_en': 'S130 D4 a. After Singhasari\'s conquest (1284) and the Javanese governors (Kebo Parud, fl. 1296–1324), the second Warmadewa line ruled Bali from before 1324 (Mahaguru Dharmottungga Warmadewa) until the Majapahit conquest (1343) (enwiki "List of monarchs of Bali"). Its own polity, restoration_of the Bali Kingdom (P00389): the interruption of about 39 years, with the administration in Javanese hands, exceeds §3.3\'s 25 years. Evidence tier A (I4 v1.24): inscriptions of the kings.',
                'note_zh': 'S130 D4 a。新柯沙里征服（1284年）及爪哇总督（凯博·帕鲁德，1296—1324年在任）之后，第二跋摩提婆王系自1324年前（摩诃古鲁·达摩东伽·跋摩提婆）统治巴厘，至满者伯夷征服（1343年）止（英文维基“巴厘君主列表”）。另为一政权，restoration_of 巴厘王国（P00389）：约39年之中断且行政归爪哇，超过§3.3之25年。证据等级A（I4 v1.24）：诸王碑铭。'}],
        phases=[P(1324, 1343, 'Second Warmadewa line', '第二跋摩提婆王系',
                  'From the return of the Warmadewa line (before 1324): Mahaguru Dharmottungga, Walajayakertaningrat and Astasura Ratna Bumi Banten, until the Majapahit conquest (1343).',
                  '自跋摩提婆王系复位（1324年前）起：摩诃古鲁·达摩东伽、瓦拉阇耶克尔塔宁拉特与阿斯塔苏拉·拉特纳·布米·班滕，至满者伯夷征服（1343年）止。')],
        src='enwiki', reason='S130 D4 a: restored line after a 39-year interruption (§3.3 criterion 5)')
else:
    BAL2 = None
if SW['D3'] == 'b':
    GEL = newp('gelang', fields={'name_en': 'Gelang-gelang', 'name_zh': '格朗格朗', 'founder_en': 'Jayakatwang', 'founder_zh': '阇耶卡特旺'},
        spans=[{'start': 1292, 'end': 1293, 'certainty': 'probable', 'source': 'enwiki',
                'note_en': 'S130 D3 b. Jayakatwang, ruler of Gelang-gelang and descendant of Kertajaya, killed Kertanegara (1292) and ruled from Daha as king of Kediri (enwiki: "second Kingdom of Kediri, also known as Gelang-Gelang"); the Yuan army and Raden Wijaya defeated him (1293). restoration_of Kediri (P00473): the interruption of 69 years exceeds §3.3\'s 25. Evidence tier A (I4 v1.24).',
                'note_zh': 'S130 D3 b。格朗格朗之主、克尔塔阇耶后裔阇耶卡特旺杀格尔塔纳加拉（1292年），以谏义里王之名都达哈（英文维基：“第二谏义里王国，又称格朗格朗”）；元军与罗登·韦查耶败之（1293年）。restoration_of 谏义里（P00473）：69年之中断超过§3.3之25年。证据等级A（I4 v1.24）。'}],
        phases=[P(1292, 1293, 'Jayakatwang\'s restoration', '阇耶卡特旺复国',
                  'Short phase: the whole polity. From Jayakatwang\'s rebellion (1292), which killed Kertanegara and restored the kingdom at Daha, to his defeat by the Yuan army and Raden Wijaya (1293).',
                  '短阶段：即整个政权。自阇耶卡特旺起事（1292年）、杀格尔塔纳加拉并于达哈复国起，至其为元军与罗登·韦查耶所败（1293年）止。')],
        src='enwiki', reason='S130 D3 b')
else:
    GEL = None

# ------------------------------------------------------------------ 3. names
NAMES = [
    (SRI, 'alternative', 'Shilifoshi', '室利佛逝', 671, 1025, 'Tang name; Song sources use Sanfoqi (三佛齐)', '唐代译名；宋代称三佛齐'),
    (SUN, 'historiographic', 'Pajajaran', '巴查查兰', 1482, 1579, 'After the capital Pakuan Pajajaran (Bogor), the name of the kingdom in Sundanese tradition', '得名于都城帕库安巴查查兰（茂物），巽他传统中之国名'),
    (SUN, 'historiographic', 'Sunda–Galuh', '巽他—加卢', '', '', 'The kingdom with its eastern part, Galuh (capital Kawali), under one king for most of its history', '与其东部加卢（都卡瓦利）合称，大部分时期同属一王'),
    (KED, 'alternative', 'Panjalu', '班查卢', 1042, 1135, 'Name of the western kingdom of Airlangga\'s partition', '艾尔朗加分国之西部王国之名'),
    (KED, 'alternative', 'Daha', '达哈', '', '', 'After the capital Dahanapura (Kediri)', '得名于都城达哈纳普拉（谏义里）'),
    (MAJ, 'alternative', 'Wilwatikta', '维尔瓦蒂克塔', '', '', 'Sanskritised form of the name in the Nagarakretagama', '《爪哇史颂》中之梵化国名'),
    (KAN, 'alternative', 'Kuntala', '昆塔拉', '', '', 'Sanskrit name proposed for Kantoli', '干陀利之梵名（推定）'),
    (KUT, 'alternative', 'Kutai Martapura', '古泰马塔普拉', '', '', 'Name in Indonesian historiography', '印尼史学中之名称'),
    (KAL, 'alternative', 'Shepo', '阇婆', '', '', 'Second Chinese name in the Xin Tangshu ("Heling, also called Shepo")', '《新唐书》所载别称（“诃陵，亦曰社婆，曰阇婆”）'),
    (MEL2, 'historiographic', 'Dharmasraya', '达摩斯拉耶', 1183, 1347, 'After its capital on the upper Batanghari (Padang Roco inscription)', '得名于巴当哈里河上游之都城（巴东罗科碑）'),
    (MEL, 'alternative', 'Malayu', '末罗游', '', '', 'Spelling of Yijing\'s Mo-lo-yu', '义净所记“末罗游”'),
]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source='enwiki;xintangshu222c_ws' if pid in (SRI, KAL) else W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans
if SW['D1'] == 'a':
    d.set_span(TAR, 1, start=400, start_precision='century', end_precision='circa', certainty='disputed', source='enwiki;xintangshu222c_ws;lubis2002',
               note_en='S130 D1 a. From Purnawarman, whose undated Sanskrit inscriptions (Ciaruteun, Tugu and others, Pallava script of the 5th century) are the polity\'s first record (I4 v1.16: the first attested ruler). Traditional (nominal) start: 358 (the Wangsakerta manuscripts). End 669 is also traditional: the Tang records name Duoluomo (多罗磨) only as a direction in the Dandan entry, so no Chinese embassy confirms it (enwiki\'s embassies of 528–669 are flagged as unreliable). ' + WANG[0] + ' ' + T_A[0],
               note_zh='S130 D1 a。自补尔那跋摩起：其无纪年之梵文碑铭（芝阿鲁腾、图古等，5世纪帕拉瓦字体）为该政权之最早记录（I4 v1.16：首位有据之君主）。传统（名义）起始：358年（旺萨克尔塔抄本）。669年之终亦属传统：唐史仅于“单单”条以方位提及“多罗磨”，并无遣使可证（英文维基所列528—669年遣使已标为不可靠）。' + WANG[1] + T_A[1])
    d.set_span(SUN, 1, start=932, start_precision='', certainty='', source='enwiki;lubis2002',
               note_en='S130 D1 a. From the Kebon Kopi II inscription (932, near Bogor), in which Rakryan Juru Pangambat declares the authority restored to the king of Sunda (read by Guillot as a declaration of independence, probably from Srivijaya); the first named king is Jayabupati (Sanghyang Tapak inscription, 1030). Traditional (nominal) start: 669 (Tarusbawa, Wangsakerta manuscripts). Galuh (Kawali) in the east was under the same king for most of the period and is part of this polity (S128 C039). Ends 1579 with the fall of the last king to Banten. ' + WANG[0] + ' ' + T_A[0],
               note_zh='S130 D1 a。自凯本科皮第二碑（932年，茂物附近）起，碑中拉克里安·朱鲁·庞安巴宣称王权归于巽他国王（吉约解为独立宣言，或系脱离室利佛逝）；首位有名之王为阇耶布帕蒂（桑扬达帕碑，1030年）。传统（名义）起始：669年（塔鲁斯巴瓦，旺萨克尔塔抄本）。东部加卢（卡瓦利）大部分时期同属一王，计入本政权（S128 C039）。1579年末王亡于万丹而止。' + WANG[1] + T_A[1])
else:
    d.set_span(TAR, 1, certainty='disputed', source='enwiki;lubis2002',
               note_en='S130 D1 b. Traditional dates 358–669 (Wangsakerta manuscripts), kept and marked disputed; the polity\'s first record is Purnawarman\'s undated 5th-century inscriptions. ' + WANG[0],
               note_zh='S130 D1 b。传统年代358—669年（旺萨克尔塔抄本），保留并标为有争议；该政权之最早记录为补尔那跋摩无纪年之5世纪碑铭。' + WANG[1])
    d.set_span(SUN, 1, start_precision='circa', certainty='disputed', source='enwiki;lubis2002',
               note_en='S130 D1 b. Traditional start 669 (Tarusbawa, Wangsakerta manuscripts), kept and marked disputed; first contemporary record the Kebon Kopi II inscription (932), first named king Jayabupati (1030). Galuh is part of this polity (S128 C039). Ends 1579. ' + WANG[0],
               note_zh='S130 D1 b。传统起始669年（塔鲁斯巴瓦，旺萨克尔塔抄本），保留并标为有争议；首个同时代记录为凯本科皮第二碑（932年），首位有名之王为阇耶布帕蒂（1030年）。加卢计入本政权（S128 C039）。1579年止。' + WANG[1])
d.set_span(SRI, 1, source='enwiki;britannica_srivijaya;xintangshu222c_ws',
           note_en='From Yijing\'s stay (671) and the Tang embassies from the Xianheng era (670–674); the Kedukan Bukit inscription (682) records Dapunta Hyang\'s siddhayatra. Ends with the Chola raids (1025), which captured Sangrama Vijayatunggavarman; the later "Sanfoqi" of the Chinese records is the Jambi kingdom (Melayu, span 2), as in Cliopatria\'s continuation to 1293. ' + T_A[0],
           note_zh='自义净留居（671年）及咸亨（670—674年）以来遣使于唐起；格度干武吉碑（682年）记达普恩塔·扬之“成功之旅”。1025年朱罗袭击、俘僧伽罗摩·毗阇耶东伽跋摩而止；此后中国记载之“三佛齐”为占碑王国（末罗瑜第二时段），即Cliopatria延至1293年之部分。' + T_A[1])
d.set_span(MAT, 1, end_precision='circa', source='enwiki',
           note_en='From Sanjaya\'s accession (716; Canggal inscription 732) to the attack of Haji Wurawari of Lwaram that destroyed the court of Dharmawangsa (1016; the Calcutta Stone of 1041 gives the year as 1016, enwiki "Kahuripan" as 1006). ' + T_A[0],
           note_zh='自珊阇耶即位（716年；坎加尔碑732年）至卢瓦兰之瓦拉瓦里王攻毁达摩旺萨之王廷（1016年；1041年加尔各答碑作1016年，英文维基“卡胡里潘”作1006年）。' + T_A[1])
d.set_span(BAL, 1, source='enwiki',
           note_en='From Sri Kesari Warmadewa\'s Belanjong pillar (914), the oldest Balinese inscription naming its king, to the Majapahit conquest (1343). ' + T_A[0],
           note_zh='自室利·克萨利·跋摩提婆之贝兰钟石柱（914年，巴厘最早载王名之碑铭）至满者伯夷征服（1343年）。' + T_A[1])
d.set_span(KAH, 1, source='enwiki',
           note_en='From Airlangga\'s consecration after the fall of Mataram (1019) to his division of the kingdom between Janggala and Panjalu (Kediri) (November 1042, Pamwatan inscription; some accounts 1045). ' + T_A[0],
           note_zh='自马打兰覆亡后艾尔朗加即位（1019年）至其分国为重迦罗与班查卢（谏义里）（1042年11月，帕姆瓦坦碑；一说1045年）。' + T_A[1])
d.set_span(KED, 1, source='enwiki',
           note_en='Panjalu (Kediri) from Airlangga\'s partition (1042); reunited with Janggala under Jayabhaya (1135); ended by Ken Arok\'s victory at Genter (1222). ' + T_A[0],
           note_zh='自艾尔朗加分国（1042年）之班查卢（谏义里）起；阇耶跋耶时与重迦罗复合（1135年）；1222年肯·阿罗克于根特尔之战获胜而止。' + T_A[1])
d.set_span(JAN, 1, source='enwiki',
           note_en='The eastern kingdom of Airlangga\'s partition (1042), capital Kahuripan/Hujung Galuh; known from few inscriptions after Samarotsaha (1059); taken by Jayabhaya of Kediri (1135; enwiki\'s infobox ends 1136). ' + T_A[0],
           note_zh='艾尔朗加分国（1042年）之东部王国，都卡胡里潘／胡宗加卢；萨马罗查哈（1059年）之后碑铭甚少；为谏义里阇耶跋耶所并（1135年；英文维基信息框作1136年止）。' + T_A[1])
d.set_span(SIN, 1, source='enwiki',
           note_en='From Ken Arok\'s victory over Kertajaya of Kediri at Genter (1222) to Jayakatwang\'s rebellion, in which Kertanegara was killed (1292). ' + T_A[0],
           note_zh='自肯·阿罗克于根特尔之战败谏义里克尔塔阇耶（1222年）至阇耶卡特旺起事、格尔塔纳加拉被杀（1292年）。' + T_A[1])
d.set_span(MAJ, 1, source='enwiki;britannica_majapahit',
           note_en='From the expulsion of the Yuan army and Raden Wijaya\'s coronation (10 November 1293) to the fall of Daha to Demak (1527). The capital moved from Trowulan to Daha after 1478. ' + T_A[0],
           note_zh='自逐走元军、罗登·韦查耶加冕（1293年11月10日）至达哈陷于淡目（1527年）。1478年后都城自多乌兰迁达哈。' + T_A[1])
if SW['D4'] == 'a':
    d.set_span(BAL, 1, end=1284, source='enwiki', drop_phases=True,
               note_en='From Sri Kesari Warmadewa\'s Belanjong pillar (914), the oldest Balinese inscription naming its king, to Kertanegara of Singhasari\'s conquest and the capture of the queen (1284; S130 D4 a); Javanese governors then administered the island, and the second Warmadewa line (c. 1324–1343) is its own polity. ' + T_A[0],
               note_zh='自室利·克萨利·跋摩提婆之贝兰钟石柱（914年，巴厘最早载王名之碑铭）至新柯沙里格尔塔纳加拉征服并俘其女王（1284年；S130 D4 a）；其后爪哇总督治理该岛，第二跋摩提婆王系（约1324—1343年）另为一政权。' + T_A[1])

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

if SW['D1'] == 'a':
    rp(TAR, [P(400, 669, 'Taruma kingdom', '多罗磨国',
               'Long phase: no datable turning point. From Purnawarman\'s inscriptions (5th century): his canal works on the coast near Jakarta, his Vaishnava kingship and the brick stupas of Batujaya; the later kings are known only from tradition.',
               '长阶段：无可确定年份之转折点。自补尔那跋摩碑铭（5世纪）起：雅加达附近沿海之运河工程，毗湿奴派王权，巴图贾亚之砖塔；其后诸王仅见于传说。')])
else:
    rp(TAR, [P(358, 669, 'Taruma kingdom', '多罗磨国',
               'Long phase: no datable turning point. The traditional period of the Wangsakerta manuscripts (358–669), with Purnawarman\'s inscriptions (5th century) the only contemporary record.',
               '长阶段：无可确定年份之转折点。旺萨克尔塔抄本所述之传统时期（358—669年），补尔那跋摩碑铭（5世纪）为唯一同时代记录。')])

SUN_PH = []
if SW['D1'] == 'b':
    SUN_PH.append(P(669, 932, 'Traditional Sunda kings', '传统所载巽他诸王',
                    'Long phase: the period of the Wangsakerta manuscripts\' list from Tarusbawa (669); no contemporary record until the Kebon Kopi II inscription (932).',
                    '长阶段：旺萨克尔塔抄本所列自塔鲁斯巴瓦（669年）起之时期；至凯本科皮第二碑（932年）无同时代记录。'))
SUN_PH += [
    P(932, 1175, 'From Kebon Kopi II to the Pakuan kings', '自凯本科皮第二碑至帕库安诸王',
      'Long phase: no datable turning point. From the Kebon Kopi II inscription (932): Jayabupati\'s sanctuary of Sanghyang Tapak (1030) in East Javanese style, and the pepper port of Sunda under Srivijayan influence (Zhao Rukuo).',
      '长阶段：无可确定年份之转折点。自凯本科皮第二碑（932年）起：阇耶布帕蒂以东爪哇风格建桑扬达帕圣所（1030年），巽他胡椒港受室利佛逝影响（赵汝适）。'),
    P(1175, 1340, 'Dharmasiksa and his successors', '达摩西克萨及其继承者',
      'Long phase: no datable turning point. From Dharmasiksa\'s accession (1175, Carita Parahyangan), ruling from Saunggalah and Pakuan; his grandson Raden Wijaya founded Majapahit.',
      '长阶段：无可确定年份之转折点。自达摩西克萨即位（1175年，《帕拉扬安故事》）起，都绍加拉与帕库安；其孙罗登·韦查耶创立满者伯夷。'),
    P(1340, 1357, 'Kawali court to Bubat', '卡瓦利王廷至布巴特',
      'From Ragamulya\'s court at Kawali (1340): Prabu Maharaja Lingga Buana, until his death with the royal party at Bubat (1357).',
      '自拉加穆利亚都卡瓦利（1340年）起：林伽布瓦纳王，至其与王室一行死于布巴特（1357年）止。'),
    P(1357, 1482, 'Wastu Kancana\'s Kawali kingdom', '瓦斯图·坎查纳之卡瓦利王国',
      'From the Battle of Bubat (1357): Bunisora\'s regency, Niskala Wastu Kancana\'s long reign at Kawali (1371–1475; Kawali inscriptions) and the division between Susuk Tunggal at Pakuan and Dewa Niskala at Kawali (1475–1482).',
      '自布巴特之战（1357年）起：布尼索拉摄政，尼斯卡拉·瓦斯图·坎查纳久居卡瓦利（1371—1475年；卡瓦利碑铭），苏苏克·东加尔都帕库安、德瓦·尼斯卡拉都卡瓦利之分治（1475—1482年）。'),
    P(1482, 1527, 'Sri Baduga\'s Pakuan Pajajaran', '斯里·巴杜加之帕库安巴查查兰',
      'From Sri Baduga Maharaja\'s accession and return of the capital to Pakuan (1482): the Batutulis inscription, the Portuguese treaty (1522), until Demak took Sunda Kelapa (1527).',
      '自斯里·巴杜加·摩诃罗阇即位并还都帕库安（1482年）起：巴图图利斯碑，与葡萄牙订约（1522年），至淡目取巽他加拉巴（1527年）止。'),
    P(1527, 1579, 'Loss of the ports', '失去港口',
      'From Demak\'s capture of Sunda Kelapa (1527): Cirebon and Banten took the coast, the capital Pakuan fell to Banten, and the last king Raja Mulya ruled from Pulasari until 1579.',
      '自淡目取巽他加拉巴（1527年）起：井里汶与万丹据沿海，都城帕库安陷于万丹，末王拉贾·穆利亚据普拉萨里至1579年。')]
rp(SUN, SUN_PH, src='enwiki')

rp(SRI, [
    P(671, 775, 'Dapunta Hyang\'s dynasty', '达普恩塔·扬王朝',
      'From Yijing\'s stay (671): Dapunta Hyang Sri Jayanasa\'s expedition (682–686) took Malayu, Bangka and Kedah, the siddhayatra inscriptions, embassies to the Tang and to the caliphs.',
      '自义净留居（671年）起：达普恩塔·扬·室利·阇耶那沙之远征（682—686年）取末罗瑜、邦加与吉打，成功之旅碑铭，遣使于唐及哈里发。'),
    P(775, 835, 'Sailendra overlordship', '夏连特拉宗主时期',
      'From Dharmasetu and the Ligor inscription (775): Srivijaya under the kings of the Javanese Sailendra dynasty (Dharanindra, Samaragrawira, Samaratungga), who ruled both Java and Sumatra.',
      '自达摩塞图与六坤碑（775年）起：室利佛逝在爪哇夏连特拉王朝诸王（陀罗尼陀罗、娑摩罗诃毗罗、娑摩罗东伽）治下，兼领爪哇与苏门答腊。'),
    P(835, 990, 'Balaputradewa\'s line', '巴拉普特拉提婆一系',
      'Long phase: no datable turning point. From Balaputradewa (c. 835), the Sailendra prince ousted from Java who ruled at Palembang (Nalanda inscription, 860), and the Song embassies from 960.',
      '长阶段：无可确定年份之转折点。自被逐出爪哇之夏连特拉王子巴拉普特拉提婆（约835年）据巨港起（那烂陀碑，860年），960年起遣使于宋。'),
    P(990, 1025, 'Wars with Mataram and the Chola raid', '与马打兰之战及朱罗袭击',
      'From Dharmawangsa of Mataram\'s invasion (990): Cudamani Warmadewa\'s Song embassies and the Chudamani Vihara at Nagapattinam (1006), until Rajendra Chola\'s raids (1025).',
      '自马打兰达摩旺萨入侵（990年）起：朱达摩尼·跋摩提婆遣使于宋，于纳加帕蒂南建朱达摩尼寺（1006年），至拉金德拉·朱罗之袭击（1025年）止。')])

rp(MAT, [
    P(716, 746, 'Reign of Sanjaya', '珊阇耶时期',
      'From Sanjaya\'s accession (716), who declared himself chakravartin after Sanna: the Shaivite linga of the Canggal inscription (732).',
      '自珊阇耶继萨纳之后即位、自称转轮王（716年）起：坎加尔碑（732年）所记湿婆林伽。'),
    P(746, 847, 'Sailendra period', '夏连特拉时期',
      'From Panangkaran\'s accession (746), identified with the Buddhist Sailendras: Kalasan (778), Sewu and Borobudur (completed 825) under Samaratungga.',
      '自帕南卡兰即位（746年）起，学者多视为信佛之夏连特拉王朝：卡拉散（778年），塞武寺与婆罗浮屠（825年于娑摩罗东伽时竣工）。'),
    P(847, 929, 'From Pikatan to Wawa', '自皮卡坦至瓦瓦',
      'From Rakai Pikatan\'s accession (847), married to the Sailendra heiress Pramodhawardhani: Prambanan (856), Balitung\'s Mantyasih inscription (907) and the short reigns of the 880s.',
      '自娶夏连特拉女继承人普拉莫达瓦尔达尼之拉凯·皮卡坦即位（847年）起：普兰巴南（856年），巴利通之曼蒂亚西碑（907年），880年代诸王短祚。'),
    P(929, 1016, 'East Javanese period (Isyana dynasty)', '东爪哇时期（伊沙纳王朝）',
      'From Mpu Sindok\'s move of the court to East Java (929): Queen Isyana and Makutawangsawardhana, Dharmawangsa\'s war with Srivijaya, until Haji Wurawari\'s attack (1016).',
      '自姆普·辛多克迁都东爪哇（929年）起：伊沙纳女王与马库塔旺萨瓦尔达那，达摩旺萨与室利佛逝之战，至瓦拉瓦里王之袭击（1016年）止。')])

BAL_PH = [
    P(914, 989, 'Early Warmadewa kings', '早期跋摩提婆诸王',
      'From Sri Kesari Warmadewa\'s Belanjong pillar (914): Ugrasena, Tabanendra and Janasadhu, inscriptions in Old Balinese and Buddhist and Shaivite cults around Pejeng.',
      '自室利·克萨利·跋摩提婆之贝兰钟石柱（914年）起：乌格拉塞纳、塔巴南德拉与贾纳沙杜，古巴厘文碑铭，佩琼一带之佛教与湿婆派信仰。'),
    P(989, 1049, 'Udayana and his sons', '乌达亚纳及其诸子',
      'From Udayana and his Javanese queen Mahendradatta (989), sister of Dharmawangsa of Mataram: Old Javanese replaces Old Balinese in the charters, and their son Airlangga becomes king in Java.',
      '自乌达亚纳与其爪哇王后马亨德拉达塔（989年，马打兰达摩旺萨之妹）起：诰敕改用古爪哇文，其子艾尔朗加入主爪哇。'),
    P(1049, 1133, 'Anak Wungsu and his successors', '阿纳克·翁苏及其继承者',
      'From Anak Wungsu (1049), whose rock-cut tombs are at Gunung Kawi: Walaprabhu, Queen Sakalendukirana and Suradhipa.',
      '自阿纳克·翁苏（1049年）起，其崖墓在古农卡威：瓦拉普拉布、萨卡伦杜基拉纳女王与苏拉迪帕。'),
    P(1133, 1284, 'Jaya dynasty', '阇耶王朝',
      'Long phase: no datable turning point. From Jayasakti (fl. 1133): Jayapangus\'s charters (1178–1181), Arjayadengjayaketana and her son, until Singhasari\'s conquest (1284).',
      '长阶段：无可确定年份之转折点。自阇耶萨克提（1133年在位）起：阇耶庞古斯之诰敕（1178—1181年），阿尔阇耶登阇耶克塔那及其子，至新柯沙里征服（1284年）止。')]
if SW['D4'] == 'b':
    BAL_PH.append(P(1284, 1324, 'Javanese governors', '爪哇总督时期',
                    'From Kertanegara\'s conquest (1284): Bali governed by Javanese appointees such as Kebo Parud (fl. 1296–1324).',
                    '自格尔塔纳加拉征服（1284年）起：巴厘由凯博·帕鲁德（1296—1324年在任）等爪哇所派官员治理。'))
if SW['D4'] == 'b':
    BAL_PH.append(P(1324, 1343, 'Second Warmadewa line', '第二跋摩提婆王系',
                    'From the return of the Warmadewa line (before 1324): Mahaguru Dharmottungga, Walajayakertaningrat and Astasura Ratna Bumi Banten, until the Majapahit conquest (1343).',
                    '自跋摩提婆王系复位（1324年前）起：摩诃古鲁·达摩东伽、瓦拉阇耶克尔塔宁拉特与阿斯塔苏拉·拉特纳·布米·班滕，至满者伯夷征服（1343年）止。'))
rp(BAL, BAL_PH)

rp(KAH, [P(1019, 1042, 'Reign of Airlangga', '艾尔朗加时期',
           'From Airlangga\'s consecration after the fall of Mataram (1019): the reconquest of East Java (1029–1037), the court at Kahuripan, peace with Srivijaya through his queen, until the partition (1042).',
           '自马打兰覆亡后艾尔朗加即位（1019年）起：重新征服东爪哇（1029—1037年），都卡胡里潘，借王后与室利佛逝议和，至分国（1042年）止。')])

KED_PH = [
    P(1042, 1135, 'Panjalu after the partition', '分国后之班查卢',
      'From Airlangga\'s partition (1042): Samarawijaya, Jitendrakara (Mataji inscription, 1051) and Bameswara, beside Janggala in the east.',
      '自艾尔朗加分国（1042年）起：萨马拉维阇耶、吉滕德拉卡拉（马塔吉碑，1051年）与巴梅斯瓦拉，与东部重迦罗并立。'),
    P(1135, 1222, 'Jayabhaya and his successors', '阇耶跋耶及其继承者',
      'From Jayabhaya\'s accession and the reunion with Janggala (1135): the Kakawin Bharatayuddha (1157), a navy under Gandra, Kameswara\'s court of the Smaradahana, until Genter (1222).',
      '自阇耶跋耶即位并复合重迦罗（1135年）起：《婆罗多大战诗》（1157年），甘德拉时有水师，卡梅斯瓦拉之宫廷（《爱神焚身记》），至根特尔之战（1222年）止。')]
rp(KED, KED_PH)

rp(JAN, [
    P(1042, 1059, 'Garasakan and Alanjung Ahyes', '加拉萨坎与阿兰琼·阿赫耶斯',
      'From Airlangga\'s partition (1042): the war with Panjalu after Airlangga\'s death (1049) under Mapanji Garasakan and Alanjung Ahyes.',
      '自艾尔朗加分国（1042年）起：艾尔朗加死（1049年）后，马潘吉·加拉萨坎与阿兰琼·阿赫耶斯与班查卢交战。'),
    P(1059, 1136, 'From Samarotsaha', '自萨马罗查哈起',
      'From Samarotsaha\'s accession (1059), Airlangga\'s son-in-law; the kingdom is almost unrecorded until Jayabhaya of Kediri took it (1135).',
      '自艾尔朗加之婿萨马罗查哈即位（1059年）起；其后几无记载，至谏义里阇耶跋耶并之（1135年）止。')])

rp(SIN, [
    P(1222, 1268, 'Ken Arok to Vishnuvardhana', '自肯·阿罗克至毗湿奴瓦尔达那',
      'From Genter (1222): the Rajasa house\'s violent successions (Anusapati 1227, Tohjaya 1248) and Vishnuvardhana\'s joint rule with Narasimhamurti.',
      '自根特尔之战（1222年）起：罗阇沙王族之流血继承（阿奴沙帕提1227年、托贾亚1248年），毗湿奴瓦尔达那与那罗僧诃穆尔提共治。'),
    P(1268, 1292, 'Reign of Kertanegara', '格尔塔纳加拉时期',
      'From Kertanegara\'s accession (1268): the Pamalayu expedition (1275), the conquest of Bali (1284), the defiance of Kublai Khan\'s envoy (1289), until Jayakatwang killed him (1292).',
      '自格尔塔纳加拉即位（1268年）起：“征末罗瑜”（1275年），征服巴厘（1284年），黥面忽必烈之使（1289年），至为阇耶卡特旺所杀（1292年）止。')])

rp(MAJ, [
    P(1293, 1328, 'Raden Wijaya and Jayanagara', '罗登·韦查耶与阇耶那加拉',
      'From Raden Wijaya\'s coronation (1293) after expelling the Yuan army: the rebellions of Ranggalawe (1295), Nambi (1316) and Kuti (1319), until Jayanagara\'s murder (1328).',
      '自罗登·韦查耶逐元军后加冕（1293年）起：朗加拉威（1295年）、楠比（1316年）、古提（1319年）之乱，至阇耶那加拉被杀（1328年）止。'),
    P(1328, 1389, 'Gajah Mada and Hayam Wuruk', '加查·马达与哈奄·武禄',
      'From Tribhuwana Wijayatunggadewi\'s accession (1328): Gajah Mada\'s Palapa oath, the conquest of Bali (1343), Bubat (1357), the Nagarakretagama (1365) and the punitive attack on Palembang (1377).',
      '自特里布瓦那·韦查耶东加德维即位（1328年）起：加查·马达之帕拉帕誓言，征服巴厘（1343年），布巴特之战（1357年），《爪哇史颂》（1365年），征讨巨港（1377年）。'),
    P(1389, 1429, 'Reign of Wikramawardhana', '维克拉马瓦尔达纳时期',
      'From Wikramawardhana\'s accession (1389): the attack on Singapura (1398), the Regreg civil war against Bhre Wirabhumi (1404–1406) and Zheng He\'s fleets.',
      '自维克拉马瓦尔达纳即位（1389年）起：攻新加坡拉（1398年），与布雷·维拉布米之雷格雷格内战（1404—1406年），郑和船队来访。'),
    P(1429, 1478, 'Suhita to Singhawikramawardhana', '自苏希塔至辛哈维克拉马瓦尔达纳',
      'From Queen Suhita\'s accession (1429): short reigns, an interregnum (1453–1456) and the rise of Muslim ports on the north coast, until the loss of Trowulan (1478).',
      '自苏希塔女王即位（1429年）起：诸王短祚，空位（1453—1456年），北岸穆斯林港口兴起，至失多乌兰（1478年）止。'),
    P(1478, 1527, 'Daha period', '达哈时期',
      'From the Demak–Majapahit conflicts and the move of the court to Daha (1478): Girindrawardhana and the patih Udara, until Demak took Daha (1527).',
      '自淡目—满者伯夷之争及王廷迁达哈（1478年）起：吉林德拉瓦尔达纳与宰相乌达拉，至淡目取达哈（1527年）止。')])

NEWP = tuple(x for x in (KAN, KUT, KAL, MEL, MEL2, BAL2, GEL) if x)
for pid in NEWP:
    PH[pid] = [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 6. RULERS (enwiki lists: "List of monarchs of Java", "List of monarchs of Bali", the
#     ruler tables of "Sunda Kingdom", "Srivijaya" (after Munoz 2006), "Mataram kingdom", "Kediri kingdom", "Majapahit"; zhwiki; Liang shu ch. 54 and
#     Xin Tangshu ch. 222c for Kantoli and Kalingga; about 80 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.maharaja', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
def drop(rid, why):
    d.delete_ruler(rid, reason=why, source=W)
JL = 'enwiki'    # "List of monarchs of Java" and the polity articles

# --- Tarumanagara
if SW['D1'] == 'a':
    R('R023526', src='enwiki;lubis2002', start='400', end='', start_precision='century', end_precision='unknown', certainty='',
      note_en='Known from his undated inscriptions in Pallava script of the 5th century (Ciaruteun, Tugu, Kebon Kopi I, Cidanghiang); the reign 395–434 comes from the Wangsakerta manuscripts', note_zh='见于其无纪年之5世纪帕拉瓦字体碑铭（芝阿鲁腾、图古、凯本科皮第一、芝当香）；在位395—434年之说出自旺萨克尔塔抄本',
      reason='395–434 (Wangsakerta) -> 5th century, end unknown (S130 D1 a)')
else:
    R('R023526', src='enwiki;lubis2002', note_en='Reign 395–434 from the Wangsakerta manuscripts; his inscriptions are undated (5th century)', note_zh='在位395—434年出自旺萨克尔塔抄本；其碑铭无纪年（5世纪）', reason='note (S130 D1 b)')

# --- Sunda (enwiki "Sunda Kingdom" § List of rulers; "List of monarchs of Java")
SUN_WANG_ONLY = ['R005125', 'R005126', 'R005127', 'R005128', 'R005129', 'R005130', 'R005131', 'R005132', 'R005133', 'R005134', 'R005135',
                 'R005136', 'R005137', 'R005138', 'R005139', 'R005140', 'R005141', 'R005142', 'R005143',
                 'R005145', 'R005146', 'R005147', 'R005148', 'R005150', 'R005151', 'R005152', 'R005153']
CP = ('Carita Parahyangan (16th century) reign; years as in enwiki\'s list', '《帕拉扬安故事》（16世纪）所载；年份从英文维基列表')
if SW['D1'] == 'a':
    for rid in SUN_WANG_ONLY:
        drop(rid, 'S130 D1 a: dates only from the Wangsakerta manuscripts (A.2); not in enwiki\'s list of Sunda rulers')
else:
    for rid in SUN_WANG_ONLY:
        R(rid, src='enwiki;lubis2002', certainty='disputed', note_en='Name and years from the Wangsakerta manuscripts (probable 20th-century forgery, Lubis 2002)', note_zh='名号与年份出自旺萨克尔塔抄本（或为20世纪伪作，卢比斯2002年）', reason='S130 D1 b: kept, disputed')
R('R005144', start_precision='floruit', certainty='', alt_name_en='Prabu Detya Maharaja', alt_name_zh='德提亚大王',
  note_en='Sanghyang Tapak inscription (1030), in East Javanese script and language; son-in-law of Dharmawangsa of Mataram (enwiki list)', note_zh='桑扬达帕碑（1030年），用东爪哇文字与语言；马打兰达摩旺萨之婿（英文维基列表）', reason='start 1030 floruit (inscription)')
R('R005149', certainty='disputed', note_en=CP[0] + '; a reign of 122 years is impossible as given', note_zh=CP[1] + '；所载122年在位不可信', reason='checked; disputed')
R('R005154', certainty='disputed', alt_name_en='Aki Kolot', alt_name_zh='阿基·科洛特', note_en=CP[0] + '; at Kawali', note_zh=CP[1] + '；都卡瓦利', reason='checked; disputed')
R('R005155', alt_name_en='Prabu Wangi', alt_name_zh='香王', note_en='Prabu Maharaja of the Carita Parahyangan and Pararaton; killed at Bubat (1357)', note_zh='《帕拉扬安故事》与《诸王志》之“大王”；死于布巴特（1357年）', reason='checked; alternative name')
R('R005156', role='regent', alt_name_en='Mangkubumi Suradipati', alt_name_zh='曼库布米·苏拉迪帕蒂', note_en='Ruled for the child Niskala Wastu Kancana (enwiki list)', note_zh='代幼主尼斯卡拉·瓦斯图·坎查纳理政（英文维基列表）', reason='role monarch -> regent (enwiki list)')
R('R005157', note_en='At Kawali; Kawali (Astana Gede) inscriptions', note_zh='都卡瓦利；卡瓦利（阿斯塔纳格德）碑铭', reason='checked (1371–1475)')
R('R005158', note_en='King at Pakuan (Sunda) while Dewa Niskala ruled Galuh (Kawali)', note_zh='都帕库安（巽他），德瓦·尼斯卡拉治加卢（卡瓦利）', reason='checked')
R('R005159', alt_name_en='Ningrat Kancana', alt_name_zh='宁格拉特·坎查纳', note_en='King of Galuh at Kawali beside Susuk Tunggal (enwiki list); deposed after seven years (Carita Parahyangan)', note_zh='与苏苏克·东加尔并立之加卢王，都卡瓦利（英文维基列表）；七年后被废（《帕拉扬安故事》）', reason='checked; note')
R('R005160', alt_name_en='Ratu Jayadewata', alt_name_zh='拉图·阇耶德瓦塔', note_en='Returned the capital to Pakuan; Batutulis inscription (1533) in his memory', note_zh='还都帕库安；巴图图利斯碑（1533年）为纪念之作', reason='checked')
R('R005161', note_en='Sought Portuguese help (treaty of 1522); lost Sunda Kelapa to Demak (1527)', note_zh='求助于葡萄牙（1522年条约）；失巽他加拉巴于淡目（1527年）', reason='checked')
for rid in ('R005162', 'R005163'):
    R(rid, reason='checked against the enwiki list')
R('R005164', alt_name_en='Tohaan di Majaya', alt_name_zh='托汉·迪·马贾亚', reason='checked; alternative name')
R('R005165', alt_name_en='Prabu Surya Kencana', alt_name_zh='苏利亚·肯查纳王', note_en='Ruled from Pulasari (Pandeglang) after the fall of Pakuan; Nusiya Mulya in the Carita Parahyangan', note_zh='帕库安陷落后据普拉萨里（潘德格朗）；《帕拉扬安故事》作努西亚·穆利亚', reason='checked')

# --- Srivijaya (enwiki "Srivijaya" § List of kings, after Munoz 2006; Xin Tangshu ch. 222c)
SR = 'enwiki;xintangshu222c_ws'
R('R005166', src=SR, start='682', start_precision='floruit', end_precision='circa', alt_name_en='Dapunta Hyang Sri Jayanasa', alt_name_zh='达普恩塔·扬·室利·阇耶那沙', name_zh='阇耶那沙',
  note_en='Kedukan Bukit (682), Talang Tuwo (684) and Kota Kapur (686) inscriptions', note_zh='格度干武吉碑（682年）、塔朗图沃碑（684年）、哥打卡普尔碑（686年）', reason='start 671 -> 682 floruit (first inscription)')
R('R005167', src=SR, start_precision='circa', end_precision='circa', alt_name_en='Che-li-t\'o-lo-pa-mo', alt_name_zh='尸利陀罗跋摩', note_en='Chinese embassies 702, 716 and 724; letters to the caliphs', note_zh='702、716、724年遣使于唐；致书哈里发', reason='circa (embassy years)')
R('R005168', src=SR, start_precision='circa', end_precision='circa', alt_name_en='Liu-t\'eng-wei-kung', alt_name_zh='刘滕未恭', note_en='Chinese embassies 728 and 742', note_zh='728、742年遣使于唐', reason='circa (embassy years)')
R('R005169', end='', end_precision='unknown', start_precision='circa', certainty='disputed', alt_name_en='Vishnu', alt_name_zh='毗湿奴', note_en='Ligor inscription (775); list: "Dharmasetu or Vishnu", under Sailendra overlordship', note_zh='六坤碑（775年）；列表作“达摩塞图或毗湿奴”，受夏连特拉宗主', reason='775–782 -> 775–unknown (list)')
R('R005170', start='775', end='782', start_precision='circa', end_precision='circa', certainty='disputed', note_en='Sailendra king of Java; Kelurak inscription (782)', note_zh='爪哇夏连特拉王；克鲁拉克碑（782年）', reason='782–792 -> 775–782 (list)')
R('R005171', start='782', end='792', start_precision='circa', end_precision='circa', certainty='disputed', note_en='Sailendra king; Krom and Coedès identify him with Samaratungga', note_zh='夏连特拉王；克罗姆、戈岱司以为即娑摩罗东伽', reason='792–835 -> 782–792 (list)')
add(SRI, 'Samaratungga', '娑摩罗东伽', 792, 835, sp='circa', ep='circa', cert='disputed', nen='Sailendra king; Karangtengah inscription (824), Borobudur completed (825)', nzh='夏连特拉王；卡朗腾加碑（824年），婆罗浮屠竣工（825年）')
R('R005172', start_precision='circa', certainty='disputed', note_en='Sailendra prince ousted from Java; Nalanda inscription (860)', note_zh='被逐出爪哇之夏连特拉王子；那烂陀碑（860年）', reason='checked; circa')
R('R005173', src=SR, start_precision='floruit', end_precision='floruit', alt_name_en='Shih-li Wu-yeh', alt_name_zh='室利乌耶', note_en='Song embassies 960 and 962', note_zh='960、962年遣使于宋', reason='floruit (embassies)')
R('R005174', src=SR, start_precision='floruit', end_precision='floruit', note_en='Song embassies 980 and 983', note_zh='980、983年遣使于宋', reason='floruit (embassies)')
R('R005175', src=SR, start_precision='floruit', end_precision='floruit', note_en='Song embassies 988–1004; attacked by Dharmawangsa of Mataram', note_zh='988—1004年遣使于宋；受马打兰达摩旺萨攻击', reason='floruit (embassies)')
R('R005176', src=SR, start_precision='floruit', end_precision='floruit', note_en='Chudamani Vihara at Nagapattinam (1006); Song embassies 1008 and 1016', note_zh='于纳加帕蒂南建朱达摩尼寺（1006年）；1008、1016年遣使于宋', reason='floruit')
add(SRI, 'Haji Sumatrabhumi', '霞迟苏勿吒蒲迷', 1017, 1017, title='title.raja', sp='floruit', ep='floruit', nen='Song embassy of 1017 (Xu Zizhi Tongjian Changbian); "Haji" marks a vassal title', nzh='1017年遣使于宋（《续资治通鉴长编》）；“霞迟”为藩王之号')
R('R005177', start_precision='floruit', note_en='Captured by Rajendra Chola in the raids of 1025 (Tanjore inscription)', note_zh='1025年为拉金德拉·朱罗所俘（坦焦尔碑）', reason='floruit')

# --- Mataram (enwiki "Mataram kingdom" § List of rulers; the infobox differs for Balitung and Daksa)
for rid in ('R005592', 'R005593', 'R005594', 'R005595', 'R005596', 'R005597', 'R005598', 'R005599', 'R005600', 'R005601', 'R005602', 'R005603',
            'R005604', 'R005606', 'R005607', 'R005608', 'R005610', 'R005611'):
    R(rid, reason='checked against the enwiki list (inscriptions of Wanua Tengah III, Mantyasih and Pucangan)')
R('R005605', note_en='Infobox: Daksa 910–c. 919, Balitung to 910', note_zh='信息框：达克萨910—约919年，巴利通至910年', reason='checked; infobox variant noted')
R('R005609', title_id='title.maharani', note_en='Queen regnant, daughter of Mpu Sindok; co-reigned with her consort Sri Lokapala (enwiki "Queen Isyana")', note_zh='女王，姆普·辛多克之女；与夫室利·洛卡帕拉共治（英文维基“伊沙纳女王”）', reason='title maharaja -> maharani (queen regnant)')

# --- Bali (enwiki "List of monarchs of Bali"; "Warmadewa dynasty")
LB = 'enwiki'
R('R006801', start_precision='floruit', end='', end_precision='unknown', note_en='Belanjong pillar (914) and three other inscriptions', note_zh='贝兰钟石柱（914年）及另三方碑铭', reason='914–914 -> fl. 914, end unknown')
R('R006802', start_precision='floruit', end_precision='floruit', reason='floruit (list: fl. 915–942)')
R('R006803', start_precision='floruit', end_precision='floruit', reason='floruit (list: fl. 955–967)')
add(BAL, 'Indrajayasingha Warmadewa', '因陀罗阇耶僧诃·跋摩提婆', 960, '', sp='floruit', ep='unknown', nen='Co-regent (list: fl. 960; "Warmadewa dynasty": c. 962)', nzh='共治者（列表：960年在位；“跋摩提婆王朝”：约962年）')
R('R006804', name_en='Janasadhu Warmadewa', name_zh='贾纳沙杜·跋摩提婆', start='975', end='', start_precision='floruit', end_precision='unknown', reason='"Janashraya Warmadewa 967–975" -> Janasadhu Warmadewa, fl. 975 (list)')
drop('R006805', 'Chandrabhasma Warmadewa 975–983 is in neither enwiki list; the ruler attested in 983 is Queen Sri Wijaya Mahadewi (added)')
add(BAL, 'Sri Wijaya Mahadewi', '室利·韦查耶·摩诃提毗', 983, '', title='title.queen', sp='floruit', ep='unknown', nen='Queen (list: fl. 983)', nzh='女王（列表：983年在位）')
add(BAL, 'Gunapriya Dharmapatni', '古那普里亚·达摩帕特尼', 989, 1007, title='title.queen', sp='floruit', alt_en='Mahendradatta', alt_zh='马亨德拉达塔', nen='Queen, a princess of the Isyana dynasty of Mataram; reigned with her husband Udayana (list: before 989–1007)', nzh='女王，马打兰伊沙纳王朝公主；与夫乌达亚纳共治（列表：989年前—1007年）')
R('R006806', name_en='Dharma Udayana Warmadewa', name_zh='达摩·乌达亚纳·跋摩提婆', end='1011', start_precision='floruit', end_precision='floruit', reason='"Sri Udayadityavarman 989–1001" -> Dharma Udayana Warmadewa, fl. 989–1011 (list)')
drop('R006807', 'Dharmawangsawardhana is Marakata\'s own name (Dharmawangsa Wardhana Marakatapangkaja): a duplicate of R006808')
add(BAL, 'Sri Ajnadewi', '室利·阿若提毗', 1016, '', title='title.queen', sp='floruit', ep='unknown', nen='Queen (list: fl. 1016)', nzh='女王（列表：1016年在位）')
R('R006808', alt_name_en='Dharmawangsa Wardhana Marakatapangkaja', alt_name_zh='达摩旺萨·瓦尔达那·马拉卡塔潘卡阇', start='1022', end='1025', start_precision='floruit', end_precision='floruit', reason='1011–1022 -> fl. 1022–1025 (list)')
add(BAL, 'Airlangga', '艾尔朗加', 1025, 1042, sp='circa', ep='circa', cert='probable', nen='Son of Udayana; king in Java from 1019, listed as ruler of Bali c. 1025–1042 (list)', nzh='乌达亚纳之子；1019年起为爪哇之王，列表作约1025—1042年兼统巴厘')
R('R006809', start_precision='floruit', end_precision='floruit', reason='floruit (list: fl. 1049–1077)')
R('R006810', start_precision='circa', end_precision='circa', reason='circa (list: between 1079 and 1088)')
R('R006811', title_id='title.queen', end='1101', start_precision='floruit', end_precision='floruit', alt_name_en='Sakalendukirana Laksmidhara Wijayottunggadewi', alt_name_zh='萨卡伦杜基拉纳·拉克什米达拉·韦查约东加提毗', reason='queen; 1088–1098 -> fl. 1088–1101 (list)')
R('R006812', start_precision='floruit', end_precision='floruit', reason='floruit (list: fl. 1115–1119)')
R('R006813', start='1133', start_precision='floruit', end_precision='floruit', reason='1146–1150 -> fl. 1133–1150 (list)')
R('R006814', end='', start='1155', start_precision='floruit', end_precision='unknown', reason='1150–1155 -> fl. 1155 (list)')
R('R006815', start_precision='floruit', end_precision='floruit', reason='floruit (list: fl. 1178–1181)')
R('R006816', title_id='title.queen', end='', start_precision='floruit', end_precision='unknown', reason='queen; 1200–1204 -> fl. 1200 (list)')
add(BAL, 'Haji Ekajayalancana', '哈吉·埃卡阇耶兰查那', 1200, '', title='title.raja', sp='floruit', ep='unknown', nen='Co-regent with his mother (list: fl. 1200)', nzh='与其母共治（列表：1200年在位）')
add(BAL, 'Bhatara Guru Sri Adikuntiketana', '巴塔拉·古鲁·室利·阿迪昆提克塔那', 1204, '', sp='floruit', ep='unknown', nen='List: fl. 1204', nzh='列表：1204年在位')
add(BAL, 'Adidewalancana', '阿迪德瓦兰查那', 1260, 1284, sp='circa', ep='circa' if SW['D4'] == 'a' else '', cert='probable', nen='List: 1260–1286; an unnamed queen was captured by Kertanegara in 1284', nzh='列表作1260—1286年；1284年格尔塔纳加拉俘一佚名女王')
if SW['D4'] == 'b':
    add(BAL, 'Kebo Parud', '凯博·帕鲁德', 1296, 1324, title='title.governor', role='effective_ruler', sp='floruit', ep='floruit', nen='Rajapatih Makakasar, Javanese governor (list: fl. 1296–1324)', nzh='拉阇帕提·马卡卡萨尔，爪哇总督（列表：1296—1324年在任）')
BB = BAL2 or BAL
add(BB, 'Mahaguru Dharmottungga Warmadewa', '摩诃古鲁·达摩东伽·跋摩提婆', 1324, 1328, sp='circa', nen='List: before 1324–1328', nzh='列表：1324年前—1328年')
add(BB, 'Walajayakertaningrat', '瓦拉阇耶克尔塔宁拉特', 1328, 1332, nen='Son of Mahaguru (list)', nzh='摩诃古鲁之子（列表）')
R('R006817', start='1332', reason='1337–1343 -> 1332–1343 (list)')
if BAL2:
    d.move_rulers(['R006817'], BAL2, reason='S130 D4 a: the second Warmadewa line is its own polity', source=W)

# --- Kahuripan, Kediri, Janggala, Singhasari
R('R007687', note_en='Abdicated at the partition (1042; some accounts 1045) and died 1049', note_zh='分国时（1042年；一说1045年）退位，1049年卒', reason='checked')
R('R007926', reason='checked (1042–1051, enwiki list)')
R('R007927', name_en='Sri Jitendrakara', name_zh='斯里·吉滕德拉卡拉', reason='checked; spelling as the enwiki list')
R('R007928', name_en='Sri Bameswara', name_zh='斯里·巴梅斯瓦拉', reason='checked; spelling as the enwiki list')
R('R007929', note_en='Reunited Janggala with Panjalu (Hantang inscription, 1135)', note_zh='复合重迦罗与班查卢（汉堂碑，1135年）', reason='checked')
R('R007930', name_en='Sri Sarweswara', name_zh='斯里·萨尔维斯瓦拉', end='1169', reason='1159–1171 -> 1159–1169 (enwiki list)')
R('R007931', name_en='Sri Aryyeswara', name_zh='斯里·阿里耶斯瓦拉', start='1169', end='1180', reason='1171–1181 -> 1169–1180 (enwiki list)')
R('R007932', alt_name_en='Kroncaryadipa', alt_name_zh='克隆查利亚迪帕', start='1180', end='1182', reason='1181–1194 -> 1180–1182 (enwiki list)')
R('R007933', name_en='Sri Kameswara', name_zh='斯里·卡梅斯瓦拉', start='1182', end='1194', reason='1194–1194 -> 1182–1194 (enwiki list)')
R('R007934', alt_name_en='Dandang Gendis', alt_name_zh='当当·根迪斯', note_en='Defeated by Ken Arok at Genter (1222)', note_zh='根特尔之战为肯·阿罗克所败（1222年）', reason='checked')
if SW['D3'] == 'b':
    add(GEL, 'Jayakatwang', '阇耶卡特旺', 1292, 1293, title='title.raja', nen='Ruler of Gelang-gelang, descendant of Kertajaya; killed Kertanegara (1292), defeated by the Yuan army and Raden Wijaya (1293)', nzh='格朗格朗之主，克尔塔阇耶后裔；杀格尔塔纳加拉（1292年），为元军与罗登·韦查耶所败（1293年）')
R('R007950', reason='checked (1042–1052, enwiki infobox and list)')
R('R007951', reason='checked (1052–1059)')
add(JAN, 'Samarotsaha', '萨马罗查哈', 1059, '', title='title.raja', sp='floruit', ep='unknown', nen='Airlangga\'s son-in-law (enwiki "Kahuripan"; list: fl. 1059)', nzh='艾尔朗加之婿（英文维基“卡胡里潘”；列表：1059年在位）')
R('R009411', alt_name_en='Rajasa', alt_name_zh='罗阇沙', reason='checked; alternative name')
R('R009412', reason='checked (1227–1248)')
R('R009413', note_en='Infobox: 1248–1250', note_zh='信息框作1248—1250年', reason='checked; infobox variant noted')
R('R009414', alt_name_en='Ranggawuni', alt_name_zh='朗加武尼', note_en='Ruled with his cousin Narasimhamurti', note_zh='与其堂兄弟那罗僧诃穆尔提共治', reason='checked; alt_name_zh added')
R('R009415', reason='checked (1268–1292)')

# --- Majapahit (enwiki "Majapahit" § List of rulers; "List of monarchs of Java")
for rid in ('R012960', 'R012961', 'R012962', 'R012963', 'R012964', 'R012966', 'R012967'):
    R(rid, reason='checked against the enwiki list')
R('R012965', title_id='title.maharani', reason='title maharaja -> maharani (queen regnant)')
R('R012968', alt_name_en='Suryavikrama Girishawardhana', alt_name_zh='苏利耶维克拉马·吉利沙瓦尔达纳', reason='checked; alternative name as the enwiki list')
R('R012969', end='1478', alt_name_en='Suraprabhava', alt_name_zh='苏拉普拉巴瓦', reason='1466–1468 -> 1466–1478 (enwiki list; "List of monarchs of Java": to 1474)')
drop('R012970', 'Kertabhumi ("Brawijaya V", 1468–1478) is a figure of the later Babad tradition, not in either enwiki list')
R('R012971', start='1486', start_precision='circa', certainty='disputed', alt_name_en='Ranawijaya', alt_name_zh='拉纳韦查耶',
  note_en='Jiyu inscription: "ruler of Wilwatikta, Janggala and Kediri"; enwiki "Majapahit" c. 1486–1527, "List of monarchs of Java" 1474–1498', note_zh='吉尤碑：“维尔瓦蒂克塔、重迦罗、谏义里之主”；英文维基“满者伯夷”作约1486—1527年，“爪哇君主列表”作1474—1498年',
  reason='1478–1527 -> c. 1486–1527 (enwiki list)')
add(MAJ, 'Patih Udara', '宰相乌达拉', 1498, 1527, title='title.regent', role='effective_ruler', cert='probable', nen='The patih who led the government at Daha (enwiki infobox note; "List of monarchs of Java" 1498–1527)', nzh='于达哈主持朝政之宰相（英文维基信息框注；“爪哇君主列表”1498—1527年）')

# --- adds
add(KAN, 'Sri Varanarendra', '释婆罗那怜陁', 455, '', title='title.king', sp='floruit', ep='unknown', src='enwiki;zhwiki;liangshu54_ws', nen='Sent the envoy Rudra to the Liu Song in the reign of Emperor Xiaowu (454–464); zhwiki dates the embassy to 455', nzh='宋孝武帝世（454—464年）遣长史留陁献金银宝器；中文维基系于455年')
add(KAN, 'Gautama Subhadra', '瞿昙修跋陁罗', 502, '', title='title.king', sp='floruit', ep='unknown', src='liangshu54_ws', nen='Sent an embassy and a painter to Liang in 502 after a dream (Liang shu)', nzh='天监元年（502年）因梦遣使并画工入梁（《梁书》）')
add(KAN, 'Vijayavarman', '毗邪跋摩', 518, 520, title='title.king', sp='floruit', ep='floruit', src='enwiki;liangshu54_ws', nen='Son of Gautama Subhadra; embassies to Liang (518, 520) (Liang shu; enwiki: 519)', nzh='瞿昙修跋陁罗之子；遣使于梁（天监十七年、普通元年）（《梁书》；英文维基作519年）')
add(KUT, 'Mulavarman', '牟罗跋摩', 400, '', title='title.raja', sp='floruit', ep='unknown', alt_en='Mūlawarman', alt_zh='穆拉跋摩', nen='Grandson of Kudungga and son of Aśwawarman; issued the yūpa inscriptions (script of the later 4th century)', nzh='昆冬加之孙、阿湿婆跋摩之子；立祭柱碑铭（4世纪后期字体）')
add(KAL, 'Shima', '悉莫', 674, '', title='title.queen', sp='floruit', ep='unknown', src='enwiki;xintangshu222c_ws', alt_en='Queen Sima', alt_zh='悉莫女王', nen='Raised to the throne in the Shangyuan era (674–676) (Xin Tangshu)', nzh='上元间（674—676年）国人推为王（《新唐书》）')
add(MEL2, 'Sri Deva', '室离叠华', 1028, '', sp='floruit', ep='unknown', cert='probable', alt_en='Shih-li Tieh-hua', alt_zh='室离叠华', nen='Sanfoqi embassy of 1028, which enwiki assigns to Jambi (Malayu)', nzh='1028年三佛齐之使，英文维基归于占碑（末罗瑜）')
add(MEL2, 'Trailokyaraja Maulibhushana Warmadewa', '特赖洛迦罗阇·毛利布沙那·跋摩提婆', 1183, '', sp='floruit', ep='unknown', nen='Grahi inscription (1183)', nzh='猜耶碑（1183年）')
add(MEL2, 'Tribhuwanaraja Mauli Warmadewa', '特里布瓦那罗阇·毛利·跋摩提婆', 1286, 1316, sp='floruit', ep='circa', nen='Padang Roco inscription (1286); enwiki infobox 1286–1316', nzh='巴东罗科碑（1286年）；英文维基信息框1286—1316年')
add(MEL2, 'Akarendrawarman', '阿卡伦德拉跋摩', 1316, 1347, sp='circa', ep='circa', cert='probable', nen='enwiki infobox: 1316–1347', nzh='英文维基信息框：1316—1347年')

# V14: an English alternative name needs a Chinese one (as S129)
ALL = OLD + NEWP
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)')

# ------------------------------------------------------------------ 7. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country='IDN', source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.kawali', 'Kawali', '卡瓦利', 'Kawali, Ciamis', '卡瓦利（芝亚米斯）', 'Kawali', 'Capital of Galuh and of the Sunda kings c. 1333–1482 (Astana Gede inscriptions)', '加卢及巽他诸王之都，约1333—1482年（阿斯塔纳格德碑铭）')
term('place.muara_kaman', 'Muara Kaman', '木阿拉卡曼', 'Muara Kaman', '木阿拉卡曼', 'Muara Kaman', 'Site of the yūpa inscriptions of Mūlavarman', '牟罗跋摩祭柱碑铭出土地')
term('place.dharmasraya', 'Dharmasraya', '达摩斯拉耶', 'Siguntur (Dharmasraya Regency)', '西贡都尔（达摩斯拉耶县）', 'Dharmasraya')
term('place.muaro_jambi', 'Muaro Jambi', '穆阿拉占碑', 'Muaro Jambi', '穆阿拉占碑', 'Muaro Jambi Temple Compounds', 'Temple compounds on the Batanghari near Jambi, centre of the Malayu kingdom', '占碑附近巴当哈里河畔之寺庙群，末罗瑜王国之中心')
for pid_, req in [('place.pakuan_pajajaran', 'Pakuan Pajajaran'), ('place.bedulu', 'Bedulu'), ('place.majapahit', 'Trowulan'), ('place.dahanapura', 'Kediri (city)')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)

for pid in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source=W)

def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep=''):
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    pieces = [(max(s, a), min(e, b)) for a, b in spans_ if not (e < a or s > b)]
    for k, (s1, e1) in enumerate(pieces):
        kw = {kk: v for kk, v in dict(certainty=cert, note_en=nen if k == 0 else '', note_zh=nzh if k == 0 else '',
                                      start_precision=sp if s1 == s else '', end_precision=ep if e1 == e else '').items() if v}
        d.add_attribute(pid, attr, val, role, start=s1, end=e1, is_primary=primary if k == 0 else 'false', source=src, **kw)
def span_of(pid):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    return int(sp_[0]['start']), int(sp_[-1]['end'])

# Tarumanagara
ts, te = span_of(TAR)
att(TAR, 'government_type', 'gov.mon', '', ts, te, 'true', 'A king (Purnawarman) whose inscriptions record conquests and canal works; nothing is known of the institutions', '国王（补尔那跋摩）之碑铭记征伐与开渠；制度不详', 'probable')
att(TAR, 'capital', 'place.sundapura', 'seat', ts, te, 'true', 'Sundapura, placed between North Jakarta and Bekasi; the location is unsourced in enwiki', '巽他普拉，推定在北雅加达与勿加泗之间；英文维基未注来源', 'disputed')
att(TAR, 'ethnic_group', 'eth.sundanese', 'ruling', ts, te, 'true', cert='probable')
att(TAR, 'language', 'lang.sanskrit', 'official', ts, te, 'true', 'All inscriptions are in Sanskrit (Pallava script)', '诸碑皆用梵文（帕拉瓦字体）')
att(TAR, 'religion', 'rel.hinduism', 'official', ts, te, 'true', 'Purnawarman compared his footprints to Vishnu\'s; Brahmins received gifts of cattle', '补尔那跋摩以足迹比毗湿奴；赐婆罗门牛只')
att(TAR, 'religion', 'rel.buddhism', 'minor', ts, te, 'false', 'Brick stupas at Batujaya (5th–7th centuries)', '巴图贾亚砖塔（5—7世纪）', 'probable')
# Sunda
ss, se = span_of(SUN)
att(SUN, 'government_type', 'gov.mon.absolute', '', ss, se, 'true', 'Maharaja over the Sunda and Galuh lands with appointed lords and religious foundations (enwiki infobox: absolute monarchy)', '摩诃罗阇统辖巽他与加卢，设诸领主与宗教基金（英文维基信息框：君主专制）', 'probable')
att(SUN, 'capital', 'place.pakuan_pajajaran', 'seat', ss, 1340, 'true', 'Pakuan (Bogor), with Saunggalah under Dharmasiksa', '帕库安（茂物），达摩西克萨时兼绍加拉', 'probable')
att(SUN, 'capital', 'place.kawali', 'seat', 1340, 1482, 'false', 'Kawali in Galuh (Astana Gede inscriptions)', '加卢之卡瓦利（阿斯塔纳格德碑铭）')
att(SUN, 'capital', 'place.pakuan_pajajaran', 'seat', 1482, 1567, 'false', 'Pakuan Pajajaran until it fell to Banten; then Pulasari (Pandeglang)', '帕库安巴查查兰，至陷于万丹；此后普拉萨里（潘德格朗）', 'probable')
att(SUN, 'ethnic_group', 'eth.sundanese', 'ruling', ss, se, 'true')
att(SUN, 'language', 'lang.old_sundanese', 'official', 1340, se, 'true', 'Old Sundanese inscriptions (Kawali, Batutulis) and manuscripts (Bujangga Manik, Carita Parahyangan)', '古巽他文碑铭（卡瓦利、巴图图利斯）与抄本（《布章加·马尼克》《帕拉扬安故事》）')
att(SUN, 'language', 'lang.old_javanese', 'official', 1030, 1030, 'false', 'Jayabupati\'s Sanghyang Tapak inscription (1030) is in Old Javanese', '阇耶布帕蒂之桑扬达帕碑（1030年）用古爪哇文')
att(SUN, 'religion', 'rel.hinduism', 'official', ss, se, 'true', 'Hindu-Buddhist court religion with the native Sunda Wiwitan (no separate vocabulary term)', '宫廷信奉印度教—佛教，兼本土巽他维威坦信仰（词表无单列条目）', 'probable')
# Srivijaya
att(SRI, 'government_type', 'gov.mon.feudal', '', 671, 1025, 'true', 'A kadatuan: the maharaja over datus bound by oaths (Telaga Batu, Kota Kapur) and dependent ports (mandala)', '王都（kadatuan）：摩诃罗阇统辖以誓文约束之诸达图（特拉加巴图碑、哥打卡普尔碑）及属港（曼陀罗）', 'probable')
att(SRI, 'capital', 'place.palembang', 'seat', 671, 1025, 'true', 'Palembang (Kedukan Bukit); Chaiya and Jambi have been proposed for later periods', '巨港（格度干武吉碑）；后期或在猜耶、占碑', 'probable')
att(SRI, 'ethnic_group', 'eth.malay', 'ruling', 671, 1025, 'true')
att(SRI, 'language', 'lang.old_malay', 'official', 671, 1025, 'true', 'Old Malay inscriptions of the 7th century', '7世纪古马来文碑铭')
att(SRI, 'language', 'lang.sanskrit', 'official', 671, 1025, 'false', 'Sanskrit in the Ligor and Nalanda inscriptions', '六坤碑、那烂陀碑用梵文')
att(SRI, 'religion', 'rel.buddhism', 'official', 671, 1025, 'true', 'Yijing studied in Srivijaya (Mulasarvastivada, with some Mahayana); Mahayana under the Sailendras', '义净于此习佛（根本说一切有部，兼有大乘）；夏连特拉时期大乘')
# Mataram
att(MAT, 'government_type', 'gov.mon.feudal', '', 716, 1016, 'true', 'The maharaja over rakai, lords of watak domains, who appear in the charters', '摩诃罗阇统辖诰敕所载之诸领地（watak）领主（rakai）', 'probable')
att(MAT, 'capital', 'place.mamratipura', 'seat', 716, 929, 'true', 'Medang in Central Java; Pikatan\'s palace at Mamratipura; the location is not known', '中爪哇之墨棠；皮卡坦建宫于马姆拉蒂普拉；确址不明', 'disputed')
att(MAT, 'ethnic_group', 'eth.javanese', 'ruling', 716, 1016, 'true')
att(MAT, 'language', 'lang.old_javanese', 'official', 804, 1016, 'true', 'Old Javanese charters from the Sukabumi inscription (804)', '自苏卡布米碑（804年）起之古爪哇文诰敕')
att(MAT, 'language', 'lang.sanskrit', 'official', 716, 1016, 'false', 'Canggal (732), Kalasan (778) and Shivagrha (856) inscriptions', '坎加尔（732年）、卡拉散（778年）、湿婆屋（856年）碑铭')
att(MAT, 'religion', 'rel.hinduism', 'official', 716, 746, 'true', 'Shaivism (Canggal inscription)', '湿婆派（坎加尔碑）')
att(MAT, 'religion', 'rel.mahayana_buddhism', 'official', 746, 847, 'false', 'Sailendra Buddhism: Kalasan, Sewu, Borobudur', '夏连特拉佛教：卡拉散、塞武、婆罗浮屠')
att(MAT, 'religion', 'rel.hinduism', 'major', 746, 847, 'false')
att(MAT, 'religion', 'rel.hinduism', 'official', 847, 1016, 'false', 'Pikatan\'s Shivagrha (Prambanan, 856)', '皮卡坦之湿婆屋（普兰巴南，856年）')
att(MAT, 'religion', 'rel.mahayana_buddhism', 'major', 847, 1016, 'false', 'Plaosan and continued Buddhist foundations', '普劳桑及持续之佛教寺院', 'probable')
# Bali
bs, be = span_of(BAL)
att(BAL, 'government_type', 'gov.mon.absolute', '', bs, be, 'true', 'Kings issuing charters to villages through a royal council', '国王经王室会议向村落颁赐诰敕', 'probable')
att(BAL, 'capital', 'place.bedulu', 'seat', bs, be, 'true', 'The centre was probably around Bedulu and Pejeng (Gianyar); not known precisely', '中心或在贝杜鲁与佩琼（吉安雅）一带；确址不明', 'probable')
att(BAL, 'ethnic_group', 'eth.balinese', 'ruling', bs, be, 'true')
att(BAL, 'language', 'lang.balinese', 'official', 914, 1011, 'true', 'Old Balinese charters until Udayana\'s reign', '乌达亚纳时以前之古巴厘文诰敕')
att(BAL, 'language', 'lang.old_javanese', 'official', 1016, be, 'false', 'Old Javanese charters from the early 11th century', '11世纪初起之古爪哇文诰敕')
att(BAL, 'language', 'lang.sanskrit', 'official', 914, 1011, 'false', 'Sanskrit in the Belanjong pillar (with Old Balinese)', '贝兰钟石柱兼用梵文与古巴厘文')
att(BAL, 'religion', 'rel.hinduism', 'official', bs, be, 'true', 'Shaivism', '湿婆派')
att(BAL, 'religion', 'rel.mahayana_buddhism', 'major', bs, be, 'false', 'Buddhist stupikas and Goa Gajah', '佛教小塔与象窟', 'probable')
# Kahuripan, Kediri, Janggala, Singhasari
for pid, cap, cnote in [(KAH, 'place.kahuripan', ('Watan Mas, then Kahuripan (from 1037)', '先都瓦坦马斯，1037年起都卡胡里潘')),
                        (KED, 'place.dahanapura', ('Daha (Dahanapura, modern Kediri)', '达哈（达哈纳普拉，今谏义里）')),
                        (JAN, 'place.hujung_galuh', ('Kahuripan or Hujung Galuh near Surabaya; not known precisely', '泗水附近之卡胡里潘或胡宗加卢；确址不明')),
                        (SIN, 'place.kutaraja_singhasari', ('Tumapel, later Kutaraja Singhasari (near Malang)', '杜马坂，后称库塔拉阇信诃沙里（玛琅附近）'))]:
    a_, b_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon.absolute', '', a_, b_, 'true', 'A maharaja ruling through royal princes and officials named in the charters', '摩诃罗阇经诰敕所载王子与官员施治', 'probable')
    att(pid, 'capital', cap, 'seat', a_, b_, 'true', cnote[0], cnote[1], 'disputed' if pid == JAN else '')
    att(pid, 'ethnic_group', 'eth.javanese', 'ruling', a_, b_, 'true')
    att(pid, 'language', 'lang.old_javanese', 'official', a_, b_, 'true')
    att(pid, 'religion', 'rel.hinduism', 'official', a_, b_, 'true')
att(KAH, 'religion', 'rel.mahayana_buddhism', 'major', 1019, 1042, 'false', 'Buddhist foundations (Srivijayasrama, 1035)', '佛教寺院（室利佛逝寺，1035年）')
att(SIN, 'religion', 'rel.vajrayana_buddhism', 'official', 1268, 1292, 'false', 'Kertanegara\'s Tantric Shiva-Buddha cult', '格尔塔纳加拉之密教湿婆—佛陀崇拜')
# Majapahit
att(MAJ, 'government_type', 'gov.mon.absolute', '', 1293, 1527, 'true', 'Maharaja with a mahapatih; the provinces of Java ruled by bhre, royal relatives', '摩诃罗阇设宰相（mahapatih）；爪哇诸省由王族（bhre）治理', '', 'enwiki;britannica_majapahit')
att(MAJ, 'capital', 'place.majapahit', 'seat', 1293, 1478, 'true', 'Majapahit (Trowulan)', '满者伯夷（多乌兰）')
att(MAJ, 'capital', 'place.dahanapura', 'seat', 1478, 1527, 'false', 'Daha (Kediri), after the loss of Trowulan', '失多乌兰后都达哈（谏义里）', 'probable')
att(MAJ, 'ethnic_group', 'eth.javanese', 'ruling', 1293, 1527, 'true')
att(MAJ, 'language', 'lang.old_javanese', 'official', 1293, 1527, 'true')
att(MAJ, 'religion', 'rel.hinduism', 'official', 1293, 1527, 'true', 'Shaivism and Buddhism both official (enwiki infobox)', '湿婆派与佛教同为官方宗教（英文维基信息框）')
att(MAJ, 'religion', 'rel.buddhism', 'official', 1293, 1527, 'false')
att(MAJ, 'religion', 'rel.islam', 'minor', 1400, 1527, 'false', 'Muslim graves at Trowulan and the Muslim ports of the north coast', '多乌兰之穆斯林墓葬与北岸穆斯林港口', 'probable', sp='circa')
# adds
att(KAN, 'government_type', 'gov.mon', '', 455, 563, 'true', 'Kings of Indian name known only from embassy records', '仅见于遣使记载之天竺名诸王', 'probable')
att(KAN, 'religion', 'rel.buddhism', 'official', 455, 563, 'true', 'The king\'s Buddhist letters to the Liang emperor (Liang shu)', '其王致梁帝之佛教表文（《梁书》）', 'probable', 'liangshu54_ws')
att(KAN, 'ethnic_group', 'eth.malay', 'ruling', 455, 563, 'true', cert='probable')
att(KUT, 'government_type', 'gov.mon', '', 350, 450, 'true', 'A king ("lord of kings") with Brahmin priests (yūpa inscriptions)', '有婆罗门祭司之国王（“诸王之主”，祭柱碑铭）', 'probable')
att(KUT, 'capital', 'place.muara_kaman', 'seat', 350, 450, 'true', cert='probable')
att(KUT, 'language', 'lang.sanskrit', 'official', 350, 450, 'true', 'The yūpa inscriptions are in Sanskrit', '祭柱碑铭用梵文')
att(KUT, 'religion', 'rel.hinduism', 'official', 350, 450, 'true', 'Vedic sacrifices and gifts to Brahmins', '吠陀祭祀，施予婆罗门')
att(KAL, 'government_type', 'gov.mon', '', 640, KAL_END, 'true', 'A ruler over 28 small states with 32 great officers (Xin Tangshu)', '统二十八小国，置三十二大夫（《新唐书》）', 'probable', 'xintangshu222c_ws')
att(KAL, 'ethnic_group', 'eth.javanese', 'ruling', 640, KAL_END, 'true', cert='probable')
att(KAL, 'religion', 'rel.hinduism', 'official', 640, KAL_END, 'true', 'Shaivite Tukmas inscription', '湿婆派图克马斯碑', 'probable')
att(KAL, 'religion', 'rel.buddhism', 'major', 640, KAL_END, 'false', 'The monk Jnanabhadra translated scriptures with Huining (664–667)', '若那跋陀罗与会宁合译佛经（664—667年）')
att(MEL, 'government_type', 'gov.mon', '', 645, 692, 'true', 'A king of a river port, known from Chinese records', '见于中国记载之河港国王', 'probable')
att(MEL, 'ethnic_group', 'eth.malay', 'ruling', 645, 692, 'true')
att(MEL, 'religion', 'rel.buddhism', 'official', 645, 692, 'true', 'Yijing: Hinayana with some Mahayana in Malayu', '义净：末罗瑜行小乘，兼有大乘', 'probable')
att(MEL2, 'government_type', 'gov.mon.feudal', '', 1028, 1347, 'true', 'A maharaja over river ports and regents (bhupati) such as Grahi', '摩诃罗阇统辖诸河港及猜耶等地之摄政（bhupati）', 'probable')
att(MEL2, 'capital', 'place.muaro_jambi', 'seat', 1028, 1183, 'true', 'Jambi (Muaro Jambi)', '占碑（穆阿拉占碑）', 'probable')
att(MEL2, 'capital', 'place.dharmasraya', 'seat', 1183, 1347, 'false', 'Dharmasraya (Padang Roco inscription)', '达摩斯拉耶（巴东罗科碑）')
att(MEL2, 'ethnic_group', 'eth.malay', 'ruling', 1028, 1347, 'true')
att(MEL2, 'language', 'lang.old_malay', 'official', 1028, 1347, 'true')
att(MEL2, 'religion', 'rel.buddhism', 'official', 1028, 1347, 'true', 'Mahayana and Vajrayana (Muaro Jambi, the Amoghapasa statue)', '大乘与金刚乘（穆阿拉占碑，不空羂索像）')
if BAL2:
    att(BAL2, 'government_type', 'gov.mon.absolute', '', 1324, 1343, 'true', cert='probable')
    att(BAL2, 'capital', 'place.bedulu', 'seat', 1324, 1343, 'true', 'Bedulu (Badahulu of the Nagarakretagama)', '贝杜鲁（《爪哇史颂》之巴达胡卢）', 'probable')
    att(BAL2, 'ethnic_group', 'eth.balinese', 'ruling', 1324, 1343, 'true')
    att(BAL2, 'language', 'lang.old_javanese', 'official', 1324, 1343, 'true')
    att(BAL2, 'religion', 'rel.hinduism', 'official', 1324, 1343, 'true')
if GEL:
    att(GEL, 'government_type', 'gov.mon.absolute', '', 1292, 1293, 'true', cert='probable')
    att(GEL, 'capital', 'place.dahanapura', 'seat', 1292, 1293, 'true')
    att(GEL, 'ethnic_group', 'eth.javanese', 'ruling', 1292, 1293, 'true')
    att(GEL, 'language', 'lang.old_javanese', 'official', 1292, 1293, 'true')
    att(GEL, 'religion', 'rel.hinduism', 'official', 1292, 1293, 'true')

# ------------------------------------------------------------------ 8. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe and int(ph['start']) <= int(py) <= pe, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    ids = PH[pid]
    assert len(ids) == len(spec), (pid, len(ids), len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
G = ('gis', 'cliopatria', 'probable')
DV = ('derived', 'enwiki', 'probable')
EST = ('estimate', 'enwiki', 'probable')
POPN = ('Population: estimate; no published figure for the polity, and every credible value is far below the 3 M threshold (D).',
        '人口：估计值；该政权无已刊估计，任何可信数值均远低于300万门槛（D）。')
def n(a_en, a_zh):
    return (a_en + ' ' + POPN[0], a_zh + POPN[1])

if SW['D1'] == 'a':
    rows(TAR, [(33.4, 550, *G, 0.3, 500, *EST, *n('Area: Cliopatria\'s Tarumanagara 534–611 (17.4 thousand to 533, 62.5 from 612).', '面积：Cliopatria之多罗磨534—611年（533年前1.74万，612年起6.25万）。'))])
else:
    rows(TAR, [(33.4, 550, *G, 0.3, 500, *EST, *n('Area: Cliopatria\'s Tarumanagara 534–611.', '面积：Cliopatria之多罗磨534—611年。'))])
SUNG = ('Area: Cliopatria\'s Sunda Kingdom with Galuh Kingdom (drawn separately to 1027 and in 1475–1481; part of this polity, S128 C039).',
        '面积：Cliopatria之巽他王国加加卢王国（1027年前及1475—1481年单独绘出；属本政权，S128 C039）。')
SUN_M = []
if SW['D1'] == 'b':
    SUN_M.append((62.6, 900, 'gis', 'cliopatria', 'disputed', 0.5, 900, *EST, *n(SUNG[0] + ' 26.8 + 35.8 thousand (896–1027).', SUNG[1] + '2.68万＋3.58万（896—1027年）。')))
SUN_M += [(62.6, 1000, *G, 0.5, 1000, *EST, *n(SUNG[0] + ' 26.8 + 35.8 thousand (896–1027); 62.0 from 1028.', SUNG[1] + '2.68万＋3.58万（896—1027年）；1028年起6.20万。')),
          (62.0, 1250, *G, 0.6, 1250, *EST, *n('Area: Cliopatria 1028–1293 (Sunda and Galuh in one shape).', '面积：Cliopatria 1028—1293年（巽他与加卢同一形状）。')),
          (62.3, 1350, *G, 0.7, 1350, *EST, *n('Area: Cliopatria 1294–1474.', '面积：Cliopatria 1294—1474年。')),
          (62.6, 1478, *G, 0.8, 1450, *EST, *n('Area: Cliopatria 1294–1474 (62.3), and Sunda 26.8 + Galuh 35.8 thousand in 1475–1481.', '面积：Cliopatria 1294—1474年（6.23万），1475—1481年巽他2.68万＋加卢3.58万。')),
          (54.1, 1500, *G, 0.8, 1500, *EST, *n('Area: Cliopatria 1482–1518.', '面积：Cliopatria 1482—1518年。')),
          (53.9, 1528, *G, 0.6, 1550, *EST, *n('Area: Cliopatria 1519–1528 (53.9), 44.3 from 1529 and 22.1 from 1572.', '面积：Cliopatria 1519—1528年（5.39万），1529年起4.43万，1572年起2.21万。'))]
rows(SUN, SUN_M)
SRP = ('Population: estimate; no published figure (legacy 2 M, unsourced); below the 3 M threshold (D).', '人口：估计值；无已刊数字（原数据200万，无出处）；低于300万门槛（D）。')
rows(SRI, [(483.6, 700, *G, 1.0, 700, *EST, 'Area: Cliopatria 692–717 (southern Sumatra, Bangka and the peninsula to Kedah); 170.1 in 682–691. ' + SRP[0], '面积：Cliopatria 692—717年（苏门答腊南部、邦加及半岛至吉打）；682—691年为17.01万。' + SRP[1]),
           (537.6, 800, *G, 1.5, 800, *EST, 'Area: Cliopatria 718–859, with the peninsula to Ligor. ' + SRP[0], '面积：Cliopatria 718—859年，含半岛至六坤。' + SRP[1]),
           (537.6, 900, *G, 1.5, 900, *EST, 'Area: Cliopatria 860–1138. ' + SRP[0], '面积：Cliopatria 860—1138年。' + SRP[1]),
           (537.6, 1000, *G, 1.5, 1000, *EST, 'Area: Cliopatria 860–1138. ' + SRP[0], '面积：Cliopatria 860—1138年。' + SRP[1])])
MATP = ('Population: estimate; no published figure (legacy 0.2 M, too low for the temple-building of the Kedu plain); below the 3 M threshold (D).', '人口：估计值；无已刊数字（原数据20万，与克杜平原之造寺规模不符）；低于300万门槛（D）。')
rows(MAT, [(59.6, 741, *G, 0.8, 740, *EST, 'Area: Cliopatria 741–1002 (one shape for Central and East Java). ' + MATP[0], '面积：Cliopatria 741—1002年（中、东爪哇同一形状）。' + MATP[1]),
           (59.6, 800, *G, 1.0, 825, *EST, 'Area: Cliopatria 741–1002. ' + MATP[0], '面积：Cliopatria 741—1002年。' + MATP[1]),
           (59.6, 900, *G, 1.0, 900, *EST, 'Area: Cliopatria 741–1002. ' + MATP[0], '面积：Cliopatria 741—1002年。' + MATP[1]),
           (59.6, 1000, *G, 1.0, 1000, *EST, 'Area: Cliopatria 741–1009. ' + MATP[0], '面积：Cliopatria 741—1009年。' + MATP[1])])
BALN = n('Area: Cliopatria\'s Early Balinese Kingdoms (the island, 7.7 thousand km² with the coast).', '面积：Cliopatria之早期巴厘诸王国（全岛连海岸7.7千平方公里）。')
rows(BAL, [(7.7, 950, *G, 0.2, 950, *EST, *BALN), (7.7, 1000, *G, 0.2, 1000, *EST, *BALN), (7.7, 1100, *G, 0.25, 1100, *EST, *BALN),
           (7.7, 1200, *G, 0.3, 1200, *EST, *BALN)] + ([(7.7, 1300, *G, 0.3, 1300, *EST, *BALN), (7.7, 1335, *G, 0.3, 1335, *EST, *BALN)] if SW['D4'] == 'b' else []))
if BAL2:
    rows(BAL2, [(7.7, 1335, *G, 0.32, 1335, *EST, *BALN)])
rows(KAH, [(80.8, 1030, *G, 1.0, 1030, *EST, *n('Area: Cliopatria 1028–1045 (East and part of Central Java).', '面积：Cliopatria 1028—1045年（东爪哇及中爪哇一部）。'))])
KED_M = [(39.2, 1100, *G, 0.6, 1100, *EST, *n('Area: Cliopatria 1046–1138 (Panjalu, west of the Brantas).', '面积：Cliopatria 1046—1138年（班查卢，布兰塔斯河以西）。')),
         (73.2, 1150, *G, 0.9, 1150, *EST, *n('Area: Cliopatria 1139–1226 (with Janggala).', '面积：Cliopatria 1139—1226年（并重迦罗）。'))]
if GEL:
    rows(GEL, [(39.2, 1292, 'derived', 'cliopatria', 'disputed', 0.6, 1292, *EST, *n('Area: derived: Daha and the western Brantas valley, taken as Panjalu\'s extent (Cliopatria 1046–1138).', '面积：推算：达哈及布兰塔斯河谷西部，按班查卢之范围计（Cliopatria 1046—1138年）。'))])
rows(KED, KED_M)
rows(JAN, [(34.4, 1050, *G, 0.5, 1050, *EST, *n('Area: Cliopatria\'s Kingdom of Janggala 1046–1138.', '面积：Cliopatria之重迦罗王国1046—1138年。')),
           (34.4, 1100, *G, 0.5, 1100, *EST, *n('Area: Cliopatria 1046–1138.', '面积：Cliopatria 1046—1138年。'))])
rows(SIN, [(73.2, 1250, *G, 1.0, 1250, *EST, *n('Area: Cliopatria 1227–1284.', '面积：Cliopatria 1227—1284年。')),
           (78.2, 1290, *G, 1.2, 1290, *EST, *n('Area: Cliopatria 1285–1293, with Bali (conquered 1284). Malayu after the Pamalayu expedition kept its king and is not counted (§7b).', '面积：Cliopatria 1285—1293年，含巴厘（1284年征服）。“征末罗瑜”后末罗瑜仍有其王，不计（§7b）。'))])
MAJP = ('Population: estimate; no published figure (legacy 2.5 M, unsourced). Java\'s population before 1600 is not known; the total for the core may approach the 3 M threshold.',
        '人口：估计值；无已刊数字（原数据250万，无出处）。1600年前爪哇人口不详；核心地区总数或接近300万门槛。')
MPE = ('estimate', 'enwiki', 'disputed')
if SW['D5'] == 'a':
    CORE = ('Area (D5 a): derived under §7b — the Javanese core of Cliopatria\'s polygon (East and Central Java with Madura; Sunda was independent)', '面积（D5 a）：依§7b推算——Cliopatria多边形之爪哇核心（东、中爪哇及马都拉；巽他独立）')
    TRIB = ('; the overseas lands of the Nagarakretagama are tributaries and claims, not counted (Britannica: "others maintain that its territory was confined to eastern Java and Bali"). ', '；《爪哇史颂》所列海外诸地为朝贡国与名义主张，不计（大英百科：“另有学者认为其领土限于东爪哇与巴厘”）。')
    MM = [(78.2, 1300, 'derived', 'cliopatria;britannica_majapahit', 'disputed', 1.5, 1300, *MPE, CORE[0] + ', 78.2 thousand km² (Cliopatria 1294–1343 adds southern Sumatra, 303 thousand)' + TRIB[0] + MAJP[0], CORE[1] + '7.82万平方公里（Cliopatria 1294—1343年另绘苏门答腊南部30.3万）' + TRIB[1] + MAJP[1]),
          (93.7, 1365, 'derived', 'cliopatria;britannica_majapahit', 'disputed', 2.5, 1365, *MPE, CORE[0] + ' (86.0) plus Bali from 1343 (7.7)' + TRIB[0] + MAJP[0], CORE[1] + '（8.60万）加1343年起之巴厘（0.77万）' + TRIB[1] + MAJP[1]),
          (93.7, 1400, 'derived', 'cliopatria;britannica_majapahit', 'disputed', 2.5, 1400, *MPE, CORE[0] + ' (86.0) plus Bali (7.7)' + TRIB[0] + MAJP[0], CORE[1] + '（8.60万）加巴厘（0.77万）' + TRIB[1] + MAJP[1]),
          (93.7, 1450, 'derived', 'cliopatria;britannica_majapahit', 'disputed', 2.5, 1450, *MPE, CORE[0] + ' (86.0) plus Bali (7.7)' + TRIB[0] + MAJP[0], CORE[1] + '（8.60万）加巴厘（0.77万）' + TRIB[1] + MAJP[1]),
          (86.1, 1490, *G, 2.0, 1490, *MPE, 'Area: Cliopatria 1482–1515 (Java east of Sunda, with Madura; Bali had its own Gelgel kings). ' + MAJP[0], '面积：Cliopatria 1482—1515年（巽他以东之爪哇及马都拉；巴厘已有格尔格尔诸王）。' + MAJP[1])]
else:
    MM = [(404.9, 1300, 'gis', 'cliopatria', 'disputed', 1.5, 1300, *MPE, 'Area (D5 b): Cliopatria 1294–1343 as drawn (Java 78 thousand and southern Sumatra 303). ' + MAJP[0], '面积（D5 b）：Cliopatria 1294—1343年原绘（爪哇7.8万与苏门答腊南部30.3万）。' + MAJP[1]),
          (1001.5, 1365, 'gis', 'cliopatria', 'disputed', 2.5, 1365, *MPE, 'Area (D5 b): Cliopatria 1363–1401 as drawn, with the Nagarakretagama\'s tributaries (858.3 in 1352–1362). ' + MAJP[0], '面积（D5 b）：Cliopatria 1363—1401年原绘，含《爪哇史颂》之朝贡国（1352—1362年为85.83万）。' + MAJP[1]),
          (1001.5, 1400, 'gis', 'cliopatria', 'disputed', 2.5, 1400, *MPE, 'Area (D5 b): Cliopatria 1363–1474 as drawn. ' + MAJP[0], '面积（D5 b）：Cliopatria 1363—1474年原绘。' + MAJP[1]),
          (1001.5, 1450, 'gis', 'cliopatria', 'disputed', 2.5, 1450, *MPE, 'Area (D5 b): Cliopatria 1402–1474 as drawn. ' + MAJP[0], '面积（D5 b）：Cliopatria 1402—1474年原绘。' + MAJP[1]),
          (86.1, 1490, *G, 2.0, 1490, *MPE, 'Area: Cliopatria 1482–1515. ' + MAJP[0], '面积：Cliopatria 1482—1515年。' + MAJP[1])]
rows(MAJ, MM)
rows(KAN, [(50, 500, 'estimate', 'enwiki', 'disputed', 0.2, 500, *EST, *n('Area: estimate; no map. A river kingdom between Jambi and Palembang; the provinces of Jambi (50 thousand km²) or South Sumatra (91) bound it.', '面积：估计值；无地图。占碑与巨港之间之河流王国；占碑省（5万平方公里）或南苏门答腊省（9.1万）为其上限。'))])
rows(KUT, [(10, 400, 'estimate', 'enwiki', 'disputed', 0.04, 400, *EST, *n('Area: estimate; no map. The lower Mahakam around Muara Kaman.', '面积：估计值；无地图。木阿拉卡曼一带之马哈坎河下游。'))])
rows(KAL, [(25, 674, 'estimate', 'enwiki', 'disputed', 0.4, 674, *EST, *n('Area: estimate; no map. The north coast of Central Java between Pekalongan and Jepara with the Dieng hinterland.', '面积：估计值；无地图。北加浪岸至哲帕拉之中爪哇北岸及迪延高原腹地。'))])
rows(MEL, [(50, 670, 'derived', 'enwiki', 'disputed', 0.12, 670, *EST, *n('Area: derived: the Batanghari basin, taken as the province of Jambi (50 thousand km²).', '面积：推算：巴当哈里河流域，按占碑省（5万平方公里）计。'))])
rows(MEL2, [(50, 1100, 'derived', 'enwiki', 'disputed', 0.25, 1100, *EST, *n('Area: derived: the province of Jambi (50 thousand km²); Cliopatria keeps the whole Srivijaya polygon to 1293 (456.8 thousand from 1139).', '面积：推算：占碑省（5万平方公里）；Cliopatria至1293年仍绘整个室利佛逝多边形（1139年起45.68万）。')),
            (92, 1250, 'derived', 'enwiki', 'disputed', 0.4, 1250, *EST, *n('Area: derived: Jambi (50) and West Sumatra (42 thousand km²); the peninsular regent of Grahi is not counted (one inscription).', '面积：推算：占碑（5万）与西苏门答腊（4.2万平方公里）；半岛猜耶之摄政不计（仅一碑）。')),
            (92, 1300, 'derived', 'enwiki', 'disputed', 0.45, 1300, *EST, *n('Area: derived: Jambi and West Sumatra (92 thousand km²). Cliopatria\'s "Malaya" (1294–1351, 143 thousand) is drawn on the Malay peninsula and is not this polity.', '面积：推算：占碑与西苏门答腊（9.2万平方公里）。Cliopatria之“Malaya”（1294—1351年，14.3万）绘于马来半岛，非本政权。'))])
for pid in OLD + NEWP:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
if SW['D1'] == 'a':
    EV['932'] = ev('Kebon Kopi II declaration', '凯本科皮第二碑宣言', 'evt.independence', 932, 932, [(SUN, 'party', 'start')],
       'An inscription near Bogor records Rakryan Juru Pangambat\'s declaration that authority was restored to the king of Sunda; Guillot reads it as independence, probably from Srivijaya (enwiki "Sunda Kingdom").',
       '茂物附近碑铭载拉克里安·朱鲁·庞安巴宣称王权归于巽他国王；吉约解为独立，或系脱离室利佛逝（英文维基“巽他王国”）。', certainty='disputed')
EV['686'] = ev('Srivijayan conquest of Malayu', '室利佛逝兼并末罗瑜', 'evt.invasion', 682, 692, [(SRI, 'party'), (MEL, 'affected', 'end')],
   'Dapunta Hyang Sri Jayanasa\'s siddhayatra (682–686) took Malayu and Bangka (Kota Kapur) and sailed against Bhumi Jawa; by 692 Malayu was "now changed to Shilifoshi" in Yijing\'s account (enwiki "Srivijaya", "Melayu Kingdom").',
   '达普恩塔·扬·室利·阇耶那沙之“成功之旅”（682—686年）取末罗瑜、邦加（哥打卡普尔碑），并出兵“爪哇之地”；至692年义净称末罗瑜“今改为室利佛逝”（英文维基“室利佛逝”“末罗瑜王国”）。', src='enwiki;xintangshu222c_ws', end_precision='circa')
EV['kedah'] = ev('Srivijayan conquest of Kedah', '室利佛逝征服吉打', 'evt.invasion', 682, 685, [(SRI, 'party')],
   'Srivijaya took Kedah on the peninsula, giving it both ends of the Malacca Strait (enwiki "Srivijayan conquest of Kedah").', '室利佛逝取半岛之吉打，兼控马六甲海峡南北两端（英文维基“室利佛逝征服吉打”）。', start_precision='circa', end_precision='circa')
EV['ms'] = ev('Mataram–Srivijayan wars', '马打兰—室利佛逝战争', 'evt.war', 990, 1016, [(SRI, 'party', 'phase'), (MAT, 'party')],
   'Dharmawangsa of Mataram attacked Srivijaya (990) and failed to take Palembang; Srivijaya\'s retaliation is linked to the fall of Mataram (1016) (enwiki "Mataram–Srivijayan wars").',
   '马打兰达摩旺萨进攻室利佛逝（990年），未能取巨港；室利佛逝之报复与马打兰之覆亡（1016年）相关（英文维基“马打兰—室利佛逝战争”）。', start_precision='circa')
EV['1016'] = ev('Attack of Haji Wurawari', '瓦拉瓦里王之袭', 'evt.revolt', 1016, 1016, [(MAT, 'affected', 'end')],
   'Haji Wurawari of Lwaram sacked the court at Wwatan and killed Dharmawangsa and his family; only Airlangga escaped (the "pralaya" of the Calcutta Stone) (enwiki "Kahuripan").',
   '卢瓦兰之瓦拉瓦里王攻毁瓦坦王廷，杀达摩旺萨及其家族，仅艾尔朗加脱身（加尔各答碑之“大劫”）（英文维基“卡胡里潘”）。')
EV['1025'] = ev('Chola invasion of Srivijaya', '朱罗入侵室利佛逝', 'evt.invasion', 1025, 1025, [(SRI, 'affected', 'end')],
   'Rajendra Chola\'s fleet raided Palembang, Malayu, Tumasik, Pannai and Kedah and captured King Sangrama Vijayatunggavarman (Tanjore inscription; enwiki "Chola invasion of Srivijaya"; Britannica).',
   '拉金德拉·朱罗之舰队袭击巨港、末罗瑜、淡马锡、班乃与吉打，俘僧伽罗摩·毗阇耶东伽跋摩王（坦焦尔碑；英文维基“朱罗入侵室利佛逝”；大英百科）。', src='enwiki;britannica_srivijaya')
EV['1042'] = ev('Partition of Airlangga\'s kingdom', '艾尔朗加分国', 'evt.partition', 1042, 1042, [(KAH, 'party', 'end'), (KED, 'party', 'start'), (JAN, 'party', 'start')],
   'Airlangga divided his kingdom between Panjalu (Kediri) and Janggala and withdrew as a hermit (Pamwatan inscription, November 1042; enwiki "Kahuripan").',
   '艾尔朗加分国为班查卢（谏义里）与重迦罗，隐修而去（帕姆瓦坦碑，1042年11月；英文维基“卡胡里潘”）。', start_month=11)
EV['1135'] = ev('Jayabhaya\'s reunification of Janggala and Panjalu', '阇耶跋耶复合重迦罗与班查卢', 'evt.unification', 1135, 1136, [(KED, 'party', 'phase'), (JAN, 'affected', 'end')],
   'Jayabhaya of Kediri took Janggala and reunited Airlangga\'s kingdom (Hantang inscription, 1135; enwiki "Kediri kingdom", "Janggala").', '谏义里阇耶跋耶取重迦罗，复合艾尔朗加之国（汉堂碑，1135年；英文维基“谏义里王国”“重迦罗”）。')
EV['1222'] = ev('Battle of Genter', '根特尔之战', 'evt.battle', 1222, 1222, [(SIN, 'party', 'start'), (KED, 'affected', 'end')],
   'Ken Arok of Tumapel defeated and killed Kertajaya of Kediri and founded the kingdom of Singhasari (enwiki "Battle of Genter").', '杜马坂之肯·阿罗克败杀谏义里克尔塔阇耶，建新柯沙里王国（英文维基“根特尔之战”）。')
EV['1275'] = ev('Pamalayu expedition', '征末罗瑜', 'evt.invasion', 1275, 1286, [(SIN, 'party'), (MEL2, 'affected', 'phase')],
   'Kertanegara sent an expedition to Malayu (1275); in 1286 he sent an Amoghapasa statue to King Tribhuwanaraja at Dharmasraya, recorded on the Padang Roco inscription (enwiki "Pamalayu").',
   '格尔塔纳加拉遣军征末罗瑜（1275年）；1286年赠达摩斯拉耶之特里布瓦那罗阇王不空羂索像，见巴东罗科碑（英文维基“征末罗瑜”）。')
EV['1284'] = ev('Singhasari conquest of Bali', '新柯沙里征服巴厘', 'evt.invasion', 1284, 1284, [(SIN, 'party'), (BAL, 'affected', 'end' if SW['D4'] == 'a' else 'phase')],
   'Kertanegara attacked Bali and captured its queen (enwiki "List of monarchs of Bali"; Nagarakretagama).', '格尔塔纳加拉攻巴厘，俘其女王（英文维基“巴厘君主列表”；《爪哇史颂》）。')
EV['1292'] = ev('Jayakatwang\'s rebellion', '阇耶卡特旺起事', 'evt.revolt', 1292, 1292, [(SIN, 'affected', 'end'), (GEL, 'party', 'start')],
   'Jayakatwang of Gelang-gelang attacked Singhasari while its army was abroad, killed Kertanegara and ruled from Daha (enwiki "Jayakatwang rebellion").', '格朗格朗之阇耶卡特旺乘新柯沙里军队在外，攻杀格尔塔纳加拉，据达哈称王（英文维基“阇耶卡特旺起事”）。')
EV['1293'] = ev('Mongol invasion of Java', '元朝征爪哇', 'evt.invasion', 1292, 1293, [(MAJ, 'party', 'start'), (GEL, 'affected', 'end')],
   'A Yuan fleet sent to punish Kertanegara joined Raden Wijaya against Jayakatwang, who surrendered; Wijaya then turned on the Mongols and drove them out, founding Majapahit (enwiki "Mongol invasion of Java").',
   '元朝为惩格尔塔纳加拉所遣之舰队与罗登·韦查耶合击阇耶卡特旺，后者投降；韦查耶旋即反击元军并逐之，创满者伯夷（英文维基“元朝征爪哇”）。')
EV['1343'] = ev('Majapahit conquest of Bali', '满者伯夷征服巴厘', 'evt.invasion', 1342, 1343, [(MAJ, 'party'), (BAL2 or BAL, 'affected', 'end')],
   'Gajah Mada and Arya Damar conquered Bali (the Pabali); Majapahit installed the Kepakisan dynasty at Samprangan (enwiki "Majapahit"; Babad Dalem).', '加查·马达与阿利亚·达马尔征服巴厘；满者伯夷立克帕基桑王朝于桑普朗安（英文维基“满者伯夷”；《达朗编年史》）。')
EV['1357'] = ev('Battle of Bubat', '布巴特之战', 'evt.battle', 1357, 1357, [(SUN, 'affected', 'phase'), (MAJ, 'party')],
   'The Sunda king Lingga Buana, who had brought his daughter to marry Hayam Wuruk, was killed with most of his party when Gajah Mada demanded submission (Pararaton, Kidung Sunda; enwiki "Battle of Bubat").',
   '巽他王林伽布瓦纳携女嫁哈奄·武禄，加查·马达要求称臣，王与一行大多被杀（《诸王志》《巽他颂》；英文维基“布巴特之战”）。')
EV['1328'] = ev('Assassination of Jayanagara', '阇耶那加拉遇刺', 'evt.assassination', 1328, 1328, [(MAJ, 'affected', 'phase')],
   'The court physician Tanca killed King Jayanagara and was killed by Gajah Mada; Tribhuwana Wijayatunggadewi succeeded (enwiki "Majapahit", "Jayanegara").', '御医坦查刺杀阇耶那加拉王，旋为加查·马达所杀；特里布瓦那·韦查耶东加德维继位（英文维基“满者伯夷”“阇耶那加拉”）。')
EV['1404'] = ev('Regreg War', '雷格雷格战争', 'evt.civil_war', 1404, 1406, [(MAJ, 'affected')],
   'Wikramawardhana defeated his rival Bhre Wirabhumi of the eastern court; Zheng He\'s envoys were caught in the fighting (enwiki "Regreg War").', '维克拉马瓦尔达纳击败东宫之布雷·维拉布米；郑和使团遭波及（英文维基“雷格雷格战争”）。')
EV['1478'] = ev('Demak–Majapahit conflicts', '淡目—满者伯夷之争', 'evt.war', 1478, 1527, [(MAJ, 'affected', 'phase')],
   'Wars between Majapahit and the Muslim sultanate of Demak; after the loss of Trowulan (1478) the Majapahit court ruled from Daha (enwiki "Demak–Majapahit conflicts").', '满者伯夷与穆斯林之淡目苏丹国交战；失多乌兰（1478年）后满者伯夷王廷都达哈（英文维基“淡目—满者伯夷之争”）。')
EV['1527'] = ev('Fall of Daha', '达哈陷落', 'evt.invasion', 1527, 1527, [(MAJ, 'affected', 'end')],
   'Demak under Sultan Trenggana took Daha, ending Majapahit; nobles and priests fled to Bali (enwiki "Majapahit", "Bali Kingdom").', '淡目苏丹特伦加纳取达哈，满者伯夷亡；贵族与祭司逃往巴厘（英文维基“满者伯夷”“巴厘王国”）。')
EV['1527s'] = ev('Conquest of Sunda Kelapa', '攻取巽他加拉巴', 'evt.invasion', 1527, 1527, [(SUN, 'affected', 'phase')],
   'Fatahillah\'s Demak forces took the Sunda port of Kelapa (Jayakarta), ending the Sunda–Portuguese treaty of 1522 (enwiki "Conquest of Sunda Kelapa").', '法塔希拉率淡目军取巽他港口加拉巴（查雅加达），1522年巽他—葡萄牙条约随之落空（英文维基“攻取巽他加拉巴”）。')
EV['1579'] = ev('Banten\'s conquest of Sunda', '万丹灭巽他', 'evt.invasion', 1579, 1579, [(SUN, 'affected', 'end')],
   'Maulana Yusuf of Banten defeated the last Sunda king Raja Mulya at Pulasari; the regalia passed to Sumedang Larang (enwiki "Sunda Kingdom").', '万丹毛拉纳·优素福于普拉萨里败巽他末王拉贾·穆利亚；王权信物转入苏默当拉朗（英文维基“巽他王国”）。')

# ------------------------------------------------------------------ 10. relations (new polities; existing links kept)
d.add_relation(KAN, SRI, 'succeeded_by', certainty='disputed', source='enwiki;xintangshu222c_ws', note_en='Xin Tangshu: "Sanfoqi was formerly Kantoli" (a gap 563–671)', note_zh='《新唐书》：“三佛齐，本干陀利”（间隔563—671年）')
d.add_relation(KAL, MAT, 'succeeded_by', start=716, certainty='disputed', source='enwiki', note_en='Tradition (Carita Parahyangan) makes Sanjaya a descendant of Queen Shima', note_zh='传说（《帕拉扬安故事》）以珊阇耶为悉莫女王之后裔')
d.add_relation(MEL, SRI, 'merged_into', start=692, certainty='probable', source='enwiki', note_en='Absorbed by Srivijaya (Yijing)', note_zh='为室利佛逝所并（义净）')
d.add_relation(MEL2, MEL, 'restoration_of', certainty='disputed', source='enwiki', note_en='enwiki "Melayu Kingdom": "independence restored 1028"; §3.3 criterion 5 makes it a new polity', note_zh='英文维基“末罗瑜王国”：“1028年恢复独立”；依§3.3第5条为新政权')
d.add_relation(SRI, MEL2, 'succeeded_by', certainty='probable', source='enwiki;britannica_srivijaya', note_en='The Chinese "Sanfoqi" after 1025 is the Jambi kingdom', note_zh='1025年后中国所称“三佛齐”即占碑王国')
d.add_relation(MEL2, 'P00649', 'succeeded_by', start=1347, certainty='certain', source='enwiki', note_en='Adityawarman moved the court to Pagaruyung (1347)', note_zh='阿迭多跋摩迁王廷至帕加鲁永（1347年）')
if BAL2:
    d.add_relation(BAL, SIN, 'merged_into', start=1284, certainty='certain', source='enwiki', note_en='Conquered by Kertanegara (1284); Javanese governors', note_zh='为格尔塔纳加拉所征服（1284年）；爪哇总督治理')
    d.add_relation(BAL2, BAL, 'restoration_of', certainty='probable', source='enwiki', note_en='The Warmadewa line returned before 1324', note_zh='跋摩提婆王系于1324年前复位')
    d.add_relation(BAL2, MAJ, 'merged_into', start=1343, certainty='certain', source='enwiki', note_en='Conquered by Gajah Mada; a Majapahit vassal dynasty at Samprangan', note_zh='为加查·马达所征服；满者伯夷于桑普朗安立藩属王朝')
else:
    d.add_relation(BAL, MAJ, 'merged_into', start=1343, certainty='certain', source='enwiki', note_en='Conquered by Gajah Mada; a Majapahit vassal dynasty at Samprangan', note_zh='为加查·马达所征服；满者伯夷于桑普朗安立藩属王朝')
if GEL:
    d.add_relation(GEL, KED, 'restoration_of', certainty='probable', source='enwiki', note_en='Jayakatwang, descendant of Kertajaya, restored the kingdom at Daha', note_zh='克尔塔阇耶后裔阇耶卡特旺于达哈复国')
    d.add_relation(GEL, MAJ, 'succeeded_by', start=1293, certainty='certain', source='enwiki', note_en='Jayakatwang defeated by the Yuan army and Raden Wijaya', note_zh='阇耶卡特旺为元军与罗登·韦查耶所败')

# ------------------------------------------------------------------ 11. exclusions (S128 screen: records of B2)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Kanjuruhan', name_zh='坎朱鲁汉', start=760, end=760, outcome='i4', source='enwiki',
  reason_en='Known from the single Dinoyo inscription (760, King Gajayana near Malang): one dated record, no span can be shown (S128 C040, recorded in S130)',
  reason_zh='仅见于一方迪诺约碑（760年，玛琅附近之伽阇耶那王）：一条纪年记录，无法确定时段（S128 C040，S130记录）')
X(name_en='Pannai', name_zh='班乃', start=1025, end=1365, outcome='i4', source='enwiki',
  reason_en='A Sumatran port named in the Tanjore inscription (1025) and the Nagarakretagama (1365); no ruler or embassy recorded, so it fails R4 a (S128 C050, recorded in S130)',
  reason_zh='见于坦焦尔碑（1025年）与《爪哇史颂》（1365年）之苏门答腊港口；无君主或遣使记录，不合R4 a（S128 C050，S130记录）')
if SW['D3'] == 'a':
    X(name_en='Kediri (Jayakatwang)', name_zh='谏义里（阇耶卡特旺）', start=1292, end=1293, outcome='i3', related_polity_id=KED, source='enwiki',
      reason_en='S130 D3 a: Jayakatwang\'s restoration of Kediri at Daha lasted under a year before the Yuan army and Raden Wijaya defeated him; it cannot continue Kediri after an interruption of 69 years (§3.3)',
      reason_zh='S130 D3 a：阇耶卡特旺于达哈复兴谏义里，不足一年即为元军与罗登·韦查耶所败；中断69年，不能延续谏义里（§3.3）')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (§2a)
XW = [(TAR, 'Tarumanagara', 'same', 'Q2247225', 'Snapshots 367–673', '快照为367—673年'),
      (SUN, 'Sunda Kingdom', 'same', 'Q1469742', 'Snapshots 674–1578; Cliopatria starts with the traditional date', '快照为674—1578年；Cliopatria从传统年代起'),
      (SUN, 'Galuh Kingdom', 'contains', 'Q5519387', 'Snapshots 674–1027 and 1475–1481; Galuh is part of Sunda here (S128 C039)', '快照为674—1027年及1475—1481年；本数据中加卢属巽他（S128 C039）'),
      (SRI, 'Srivijaya', 'same', 'Q234197', 'Snapshots 674–1293; Cliopatria continues the entity after 1025, which is Melayu (span 2) here', '快照为674—1293年；Cliopatria于1025年后延续该实体，本数据作末罗瑜（第二时段）'),
      (MEL2, 'Srivijaya', 'part', 'Q234197', 'Cliopatria\'s Srivijaya after 1028 covers the Jambi kingdom', 'Cliopatria之室利佛逝1028年后涵盖占碑王国'),
      (MAT, 'Mataram Kingdom', 'same', 'Q402580', 'Snapshots 741–1009', '快照为741—1009年'),
      (BAL, 'Early Balinese Kingdoms', 'same', 'Q12491027', 'Snapshots 922–1343', '快照为922—1343年'),
      (KAH, 'Kahuripan', 'same', 'Q12491034', 'Snapshots 1028–1045', '快照为1028—1045年'),
      (KED, 'Kediri Kingdom', 'same', 'Q756895', 'Snapshots 1046–1226', '快照为1046—1226年'),
      (JAN, 'Kingdom of Janggala', 'same', 'Q13093931', 'Snapshots 1046–1138', '快照为1046—1138年'),
      (SIN, 'Singhasari', 'same', 'Q2060657', 'Snapshots 1227–1293', '快照为1227—1293年'),
      (MAJ, 'Majapahit', 'same', 'Q49326', 'Snapshots 1294–1518; the polygons of 1294–1474 include tributaries (S130 D5)', '快照为1294—1518年；1294—1474年之多边形含朝贡国（S130 D5）')]
if BAL2:
    XW.append((BAL2, 'Early Balinese Kingdoms', 'part', 'Q12491027', 'Snapshot 1333–1343 of Cliopatria\'s entity (922–1343)', 'Cliopatria该实体（922—1343年）之1333—1343年快照'))
for pid, name, rel, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #4 Joseon 1392–1592,
#     #5 Kamakura, #6 Western Qin (typical small state), #16 Aksum 301–600, #18 Benin 1440–1600, #21 Venice (small, rich).
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice farming, iron and boats: the ordinary technology of island Southeast Asia.', '水稻、铁器与舟船：海岛东南亚通行技术。')
SOC0 = g('C', L + 'no evidence of welfare beyond ordinary village life.', LZ + '除一般村落生活外无民生记载。')
RAT = {}
RAT[TAR] = [dict(econ=g('C', L + 'trade in rhino horn, ivory, gold and silver; irrigated coastal rice land.', LZ + '贸易犀角、象牙、金银；沿海水田。'),
                 mil=g('C', L + 'Purnawarman claims to destroy enemy fortresses (Ciaruteun).', LZ + '补尔那跋摩自称摧毁敌垒（芝阿鲁腾碑）。'),
                 cult=g('C', 'The earliest Sanskrit inscriptions of Java and brick stupas at Batujaya.', '爪哇最早之梵文碑铭与巴图贾亚砖塔。'),
                 tech=g('C', 'The Gomati canal of 6,122 bow-lengths dug in 21 days (Tugu inscription).', '二十一日开挖长六千余弓之戈默蒂运河（图古碑）。'),
                 gov=g('C', L + 'a Vaishnava kingship with Brahmin rituals; no institutions known.', LZ + '毗湿奴派王权与婆罗门仪式；制度不详。'),
                 soc=g('C', L + 'gifts of a thousand cattle to Brahmins (Tugu).', LZ + '赐婆罗门千牛（图古碑）。'))]
SUN_R = [
    dict(econ=g('C', 'The pepper port of Sunda, "of the best quality" (Zhao Rukuo).', '巽他胡椒港，品质“为上”（赵汝适）。'), mil=g('C', L + 'raids into East Java ("enemy from Sunda", Horren).', LZ + '侵扰东爪哇（霍伦碑“巽他之敌”）。'),
         cult=g('C', 'Bojongmenje temple and Jayabupati\'s sanctuary inscription (1030).', '博戎门杰神庙与阇耶布帕蒂圣所碑（1030年）。'), tech=TECH,
         gov=g('C', L + 'kings under Srivijayan and then Javanese influence.', LZ + '诸王先后受室利佛逝与爪哇影响。'), soc=SOC0),
    dict(econ=g('C', L + 'pepper exports from the ports of Banten and Kelapa.', LZ + '万丹、加拉巴港输出胡椒。'), mil=g('C', L + 'no wars recorded.', LZ + '无战事记载。'),
         cult=g('C', L + 'known only through the Carita Parahyangan.', LZ + '仅见于《帕拉扬安故事》。'), tech=TECH, gov=g('C', L + 'a king list without records of rule.', LZ + '仅有王表，无治理记载。'), soc=SOC0),
    dict(econ=g('C', 'Taking part in archipelago trade; named in the Palapa oath list (Pararaton).', '参与群岛贸易；列于帕拉帕誓言（《诸王志》）。'), mil=g('D', 'The king and his party were destroyed at Bubat (1357).', '国王与随行于布巴特覆没（1357年）。'),
         cult=g('C', 'Kawali court; the Bubat story became the Kidung Sunda.', '卡瓦利王廷；布巴特事成《巽他颂》。'), tech=TECH, gov=g('C', 'Ordinary kingship at Kawali.', '卡瓦利之一般王权。'), soc=SOC0),
    dict(econ=g('C', 'Pepper and rice; Wastu Kancana exempted religious communities from tax (Kebantenan I).', '胡椒与稻米；瓦斯图·坎查纳免宗教社群赋税（克班滕第一铜版）。'), mil=g('C', 'Moats and walls at Kawali; no lost wars.', '卡瓦利筑壕墙；未失战。'),
         cult=g('C', 'Astana Gede inscriptions in Old Sundanese.', '古巽他文阿斯塔纳格德碑铭。'), tech=TECH,
         gov=g('C', 'A century-long reign "remembered as peace and prosperity"; the kingdom divided 1475–1482.', '近百年之治“以太平繁荣见称”；1475—1482年分治。'), soc=g('C', 'Tax exemptions for religious communities.', '宗教社群免税。')),
    dict(econ=g('B', 'Pepper exports of about 1,000 bahar a year through Kelapa and Banten (Suma Oriental).', '经加拉巴、万丹年输胡椒约千巴哈尔（《东方志》）。'), mil=g('C', 'Held the coast against Cirebon and Demak until 1527.', '至1527年守沿海以抗井里汶与淡目。'),
         cult=g('B', 'Batutulis inscription, Bujangga Manik and the Sanghyang Siksakanda ng Karesian.', '巴图图利斯碑、《布章加·马尼克》与《桑扬训言》。'), tech=TECH,
         gov=g('B', 'Sri Baduga\'s reign, the remembered age of Pajajaran; a treaty with Portugal (1522).', '斯里·巴杜加之治为巴查查兰之盛世记忆；与葡萄牙订约（1522年）。'), soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('D', 'The ports lost to Demak, Cirebon and Banten; cut off from trade.', '港口失于淡目、井里汶与万丹；断绝贸易。'), mil=g('D', 'Kelapa lost (1527), Pakuan sacked by Banten, the last king driven to Pulasari.', '失加拉巴（1527年），帕库安为万丹所破，末王退守普拉萨里。'),
         cult=g('C', 'Court culture continued until the fall of Pakuan.', '宫廷文化延续至帕库安陷落。'), tech=TECH, gov=g('D', 'Kings remembered as incompetent and self-indulgent (Carita Parahyangan).', '诸王被记为昏庸纵乐（《帕拉扬安故事》）。'), soc=SOC0)]
if SW['D1'] == 'b':
    SUN_R.insert(0, dict(econ=g('C', L + 'traditional period without records.', LZ + '无记载之传统时期。'), mil=g('C', L + 'none recorded.', LZ + '无记载。'),
                         cult=g('C', L + 'Bojongmenje temple (7th century).', LZ + '博戎门杰神庙（7世纪）。'), tech=TECH, gov=g('C', L + 'a traditional king list only.', LZ + '仅有传统王表。'), soc=SOC0))
RAT[SUN] = SUN_R
RAT[SRI] = [
    dict(econ=g('A', 'Controlled both ends of the Malacca Strait and the China–India trade; abundant gold (Yijing).', '控马六甲海峡两端及中印贸易；黄金丰盈（义净）。'), mil=g('B', 'A fleet that took Malayu, Bangka and Kedah (682–686).', '舰队取末罗瑜、邦加与吉打（682—686年）。'),
         cult=g('A', 'A Buddhist centre of a thousand monks where Yijing studied Sanskrit.', '僧逾千人之佛教中心，义净于此习梵文。'), tech=g('B', 'Large ocean-going ships of the archipelago.', '海岛之大型远洋船舶。'),
         gov=g('B', 'Oath inscriptions binding datus and officials (Telaga Batu).', '以誓文约束诸达图与官员（特拉加巴图碑）。'), soc=g('C', 'Talang Tuwo park founded "for the welfare of all beings".', '为“一切众生之福”建塔朗图沃园。')),
    dict(econ=g('A', 'The strait trade continued under Sailendra kings ruling Java and Sumatra.', '夏连特拉诸王兼领爪哇与苏门答腊，海峡贸易延续。'), mil=g('B', 'Raids on Champa and Water Chenla (767–787).', '袭占婆与水真腊（767—787年）。'),
         cult=g('A', 'Ligor inscription (775); the Sailendra kings built Borobudur.', '六坤碑（775年）；夏连特拉诸王建婆罗浮屠。'), tech=g('B', 'Seafaring of the strait thalassocracy.', '海峡海上强权之航海技术。'),
         gov=g('C', L + 'rule from Java; the Sumatran centre is not attested.', LZ + '自爪哇遥治；苏门答腊中心无考。'), soc=SOC0),
    dict(econ=g('A', 'Song embassies and the strait trade; "Zabaj" of the Arab geographers.', '遣使于宋，海峡贸易；阿拉伯地理家之“扎巴吉”。'), mil=g('C', L + 'no campaigns recorded.', LZ + '无征战记载。'),
         cult=g('A', 'Balaputradewa\'s monastery at Nalanda (860).', '巴拉普特拉提婆于那烂陀建寺（860年）。'), tech=g('B', 'Seafaring of the strait thalassocracy.', '海峡海上强权之航海技术。'),
         gov=g('C', L + 'no records of rule 835–960.', LZ + '835—960年无治理记载。'), soc=SOC0),
    dict(econ=g('A', 'Cudamani Warmadewa\'s embassies and his vihara at Nagapattinam endowed with Chola revenue.', '朱达摩尼·跋摩提婆遣使，于纳加帕蒂南建寺，享朱罗赋入。'), mil=g('C', 'Repelled Dharmawangsa (990) but fell to the Chola raid (1025).', '击退达摩旺萨（990年），终为朱罗所破（1025年）。'),
         cult=g('B', 'Atisha studied in Sumatra under Dharmakirti.', '阿底峡于苏门答腊从法称习法。'), tech=g('B', 'Seafaring of the strait thalassocracy.', '海峡海上强权之航海技术。'),
         gov=g('C', 'Mandala kingship over ports.', '以曼陀罗王权统辖诸港。'), soc=SOC0)]
RAT[MAT] = [
    dict(econ=g('C', L + 'rice of the Kedu plain.', LZ + '克杜平原稻作。'), mil=g('C', 'Sanjaya claimed conquests as chakravartin.', '珊阇耶以转轮王自称征服四方。'), cult=g('C', 'Canggal inscription and the Dieng temples.', '坎加尔碑与迪延神庙。'),
         tech=TECH, gov=g('C', L + 'kingship over rakai lords.', LZ + '王权统辖诸领主。'), soc=SOC0),
    dict(econ=g('B', 'An agrarian surplus able to build Borobudur and Sewu.', '农业剩余足以营建婆罗浮屠与塞武寺。'), mil=g('B', 'Sailendra power over Srivijaya and raids on mainland coasts.', '夏连特拉宗主室利佛逝并袭扰大陆沿海。'),
         cult=g('A', 'Borobudur (825), the largest Buddhist monument in the world.', '婆罗浮屠（825年），世界最大之佛教建筑。'), tech=g('B', 'Stone architecture on a monumental scale.', '巨型石构建筑。'),
         gov=g('C', 'Royal charters to temple domains.', '王室向寺院领地颁赐诰敕。'), soc=g('C', 'Temple foundations supported by village grants.', '以村落赐地供养寺院。')),
    dict(econ=g('B', 'Prambanan built; many sima charters of tax-free land.', '营建普兰巴南；多颁免税领地诰敕。'), mil=g('C', 'Expulsion of Balaputradewa; turbulent successions in the 880s.', '逐巴拉普特拉提婆；880年代继承纷乱。'),
         cult=g('A', 'Prambanan (856) and the Old Javanese Ramayana.', '普兰巴南（856年）与古爪哇文《罗摩衍那》。'), tech=g('B', 'Stone architecture on a monumental scale.', '巨型石构建筑。'),
         gov=g('C', 'Mantyasih inscription lists the royal succession; rakai power.', '曼蒂亚西碑列王统；诸领主势强。'), soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('B', 'East Javanese rice and the Brantas ports.', '东爪哇稻作与布兰塔斯河港口。'), mil=g('C', 'Attacked Srivijaya (990) and was destroyed by Wurawari (1016).', '攻室利佛逝（990年），终为瓦拉瓦里所灭（1016年）。'),
         cult=g('B', 'Old Javanese prose of the Mahabharata under Dharmawangsa.', '达摩旺萨时古爪哇文《摩诃婆罗多》散文本。'), tech=TECH, gov=g('C', 'Isyana kings with charters to the east.', '伊沙纳诸王向东方颁诰。'), soc=SOC0)]
RAT[BAL] = [
    dict(econ=g('C', L + 'rice farming and irrigation societies.', LZ + '稻作与灌溉组织。'), mil=g('C', 'Kesari\'s inscriptions record campaigns in the interior.', '克萨利碑铭记内陆征战。'), cult=g('C', 'Old Balinese charters and Buddhist stupikas.', '古巴厘文诰敕与佛教小塔。'),
         tech=TECH, gov=g('C', 'Royal charters to village communities.', '王室向村社颁诰。'), soc=SOC0),
    dict(econ=g('C', 'Ordinary island economy.', '一般海岛经济。'), mil=g('C', L + 'none recorded.', LZ + '无记载。'), cult=g('C', 'Goa Gajah and the shift to Old Javanese.', '象窟及改用古爪哇文。'),
         tech=TECH, gov=g('C', 'Joint rule of Udayana and Mahendradatta.', '乌达亚纳与马亨德拉达塔共治。'), soc=SOC0),
    dict(econ=g('C', 'Ordinary island economy.', '一般海岛经济。'), mil=g('C', L + 'none recorded.', LZ + '无记载。'), cult=g('B', 'The rock-cut royal tombs of Gunung Kawi.', '古农卡威之崖凿王陵。'),
         tech=TECH, gov=g('C', 'Anak Wungsu\'s many charters.', '阿纳克·翁苏颁诰甚多。'), soc=SOC0),
    dict(econ=g('C', 'Subak irrigation recorded in charters.', '诰敕载苏巴克灌溉。'), mil=g('D', 'Conquered by Singhasari (1284).', '为新柯沙里所征服（1284年）。'), cult=g('C', 'Jayapangus\'s charters.', '阇耶庞古斯之诰敕。'),
         tech=TECH, gov=g('C', 'Ordinary kingship.', '一般王权。'), soc=SOC0)]
if SW['D4'] == 'b':
    RAT[BAL].append(dict(econ=g('C', 'Ordinary island economy.', '一般海岛经济。'), mil=g('D', 'Under Javanese governors.', '受爪哇总督治理。'), cult=g('C', L + 'none recorded.', LZ + '无记载。'),
                         tech=TECH, gov=g('D', 'Rule by Javanese appointees.', '由爪哇所派官员治理。'), soc=SOC0))
LASTBAL = dict(econ=g('C', 'Ordinary island economy.', '一般海岛经济。'), mil=g('D', 'Conquered by Majapahit (1343).', '为满者伯夷所征服（1343年）。'), cult=g('C', L + 'few records.', LZ + '记载甚少。'),
               tech=TECH, gov=g('C', L + 'a short restored line.', LZ + '短暂复位之王系。'), soc=SOC0)
if BAL2:
    RAT[BAL2] = [LASTBAL]
else:
    RAT[BAL].append(LASTBAL)
RAT[KAH] = [dict(econ=g('B', 'Restored trade through the Brantas port of Hujung Galuh; dams on the Brantas (Kamalagyan, 1037).', '经布兰塔斯河港胡宗加卢恢复贸易；筑布兰塔斯河堤（卡玛拉吉安碑，1037年）。'),
                 mil=g('B', 'Reconquered East Java in a decade of campaigns (1029–1037).', '十年征战重新统一东爪哇（1029—1037年）。'), cult=g('B', 'The Arjunawiwaha (c. 1030) and the Calcutta Stone.', '《阿周那的婚礼》（约1030年）与加尔各答碑。'),
                 tech=g('B', 'River dams to control the Brantas floods.', '筑堤以治布兰塔斯河水患。'), gov=g('B', 'Airlangga\'s restoration of the kingdom.', '艾尔朗加重建王国。'), soc=g('C', 'Flood control for the villages.', '为村落治水。'))]
KED_R = [dict(econ=g('C', 'Brantas rice and trade beside a rival Janggala.', '布兰塔斯稻作与贸易，与重迦罗并立。'), mil=g('C', 'War with Janggala after 1049.', '1049年后与重迦罗交战。'), cult=g('C', L + 'few inscriptions.', LZ + '碑铭甚少。'),
              tech=TECH, gov=g('C', 'Ordinary kingship.', '一般王权。'), soc=SOC0),
         dict(econ=g('B', 'Prosperous agrarian and trading kingdom (Zhou Qufei, Zhao Rukuo).', '富庶之农商王国（周去非、赵汝适）。'), mil=g('C', 'A navy under Gandra; defeated at Genter (1222).', '甘德拉时有水师；败于根特尔（1222年）。'),
              cult=g('A', 'Kakawin Bharatayuddha, Smaradahana: the classic age of Old Javanese poetry.', '《婆罗多大战诗》《爱神焚身记》：古爪哇诗歌之经典时代。'), tech=TECH, gov=g('B', 'Many royal charters; officials with titles.', '王室诰敕甚多；官员有衔。'), soc=g('C', 'Ordinary for its time.', '同时代一般水平。'))]
if GEL:
    RAT[GEL] = [dict(econ=g('C', L + 'a reign of a year.', LZ + '仅一年之治。'), mil=g('C', 'Took Singhasari, then lost to the Yuan army and Wijaya.', '取新柯沙里，旋败于元军与韦查耶。'), cult=g('C', L + 'none recorded.', LZ + '无记载。'),
                      tech=TECH, gov=g('C', L + 'a restored court at Daha.', LZ + '达哈复建之王廷。'), soc=SOC0)]
RAT[KED] = KED_R
RAT[JAN] = [dict(econ=g('C', 'The port of Hujung Galuh on the Brantas delta.', '布兰塔斯河三角洲之胡宗加卢港。'), mil=g('C', 'War with Panjalu (1049–1052).', '与班查卢交战（1049—1052年）。'), cult=g('C', L + 'few inscriptions.', LZ + '碑铭甚少。'),
                 tech=TECH, gov=g('C', 'Ordinary kingship.', '一般王权。'), soc=SOC0),
            dict(econ=g('C', L + 'the delta port.', LZ + '三角洲港口。'), mil=g('C', L + 'none recorded.', LZ + '无记载。'), cult=g('C', L + 'none recorded.', LZ + '无记载。'),
                 tech=TECH, gov=g('C', L + 'almost unrecorded.', LZ + '几无记载。'), soc=SOC0)]
RAT[SIN] = [dict(econ=g('C', 'East Javanese rice and the Brantas trade.', '东爪哇稻作与布兰塔斯河贸易。'), mil=g('B', 'Overthrew Kediri at Genter (1222).', '于根特尔推翻谏义里（1222年）。'), cult=g('B', 'Kidal and Jago temples.', '基达尔神庙与贾戈神庙。'),
                 tech=TECH, gov=g('C', 'Succession by murder (Pararaton).', '以弑继位（《诸王志》）。'), soc=SOC0),
            dict(econ=g('B', 'Control of the Java Sea trade and the Malayu link.', '控爪哇海贸易并联结末罗瑜。'), mil=g('B', 'Pamalayu (1275) and the conquest of Bali (1284).', '“征末罗瑜”（1275年）与征服巴厘（1284年）。'),
                 cult=g('B', 'Tantric Shiva-Buddha cult; Singhasari temple; Prajnaparamita statue.', '密教湿婆—佛陀崇拜；新柯沙里神庙；般若波罗蜜多像。'), tech=TECH,
                 gov=g('C', 'Ambitious king, but the realm fell to an internal revolt (1292).', '雄主，然国亡于内乱（1292年）。'), soc=SOC0)]
RAT[MAJ] = [
    dict(econ=g('B', 'Rice of East Java and the Brantas ports.', '东爪哇稻作与布兰塔斯河港口。'), mil=g('B', 'Expelled the Yuan army (1293) and put down revolts.', '逐元军（1293年），平诸乱。'), cult=g('C', 'Early Majapahit temples.', '满者伯夷早期神庙。'),
         tech=TECH, gov=g('C', 'Repeated revolts until 1319 (Britannica).', '叛乱频仍至1319年（大英百科）。'), soc=SOC0),
    dict(econ=g('A', 'The leading port economy of the archipelago; royal trade monopoly.', '群岛首要之港口经济；王室贸易专营。'), mil=g('A', 'Conquered Bali (1343) and Palembang (1377); fleets enforced tribute.', '征服巴厘（1343年）与巨港（1377年）；舰队督责朝贡。'),
         cult=g('A', 'Nagarakretagama (1365) and Sutasoma; Trowulan\'s brick architecture.', '《爪哇史颂》（1365年）与《苏多梭摩》；多乌兰砖构建筑。'), tech=g('B', 'Bronze cannon (cetbang) and brick urbanism.', '青铜火炮（cetbang）与砖构都市。'),
         gov=g('A', 'Gajah Mada\'s administration: mahapatih, bhre governors and law codes.', '加查·马达之治：宰相、亲王总督与法典。'), soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('B', 'Trade continued; Ming tribute and Zheng He\'s visits.', '贸易延续；朝贡于明，郑和来访。'), mil=g('B', 'Attacked Singapura (1398).', '攻新加坡拉（1398年）。'), cult=g('B', 'Court culture of Trowulan.', '多乌兰宫廷文化。'),
         tech=g('B', 'Bronze cannon (cetbang) and brick urbanism.', '青铜火炮与砖构都市。'), gov=g('C', 'The Regreg civil war (1404–1406).', '雷格雷格内战（1404—1406年）。'), soc=SOC0),
    dict(econ=g('B', 'Trade shifted to the Muslim ports of the north coast.', '贸易转向北岸穆斯林港口。'), mil=g('C', L + 'no major campaigns.', LZ + '无大征伐。'), cult=g('B', 'Sukuh and Cetho temples on Mount Lawu.', '拉武山之苏库与切托神庙。'),
         tech=TECH, gov=g('C', 'Short reigns and an interregnum (1453–1456).', '诸王短祚，空位（1453—1456年）。'), soc=SOC0),
    dict(econ=g('C', 'Inland Daha cut off from the ports.', '内陆达哈与港口隔绝。'), mil=g('D', 'Lost Trowulan and finally Daha to Demak.', '先失多乌兰，终失达哈于淡目。'), cult=g('C', 'Hindu culture carried to Bali.', '印度教文化转入巴厘。'),
         tech=TECH, gov=g('D', 'The king a figurehead; the patih Udara governed (enwiki).', '国王徒具虚位；宰相乌达拉执政（英文维基）。'), soc=SOC0)]
RAT[KAN] = [dict(econ=g('C', 'Areca of the finest quality and trade with China (Liang shu).', '槟榔“为诸国之极”，与中国贸易（《梁书》）。'), mil=g('C', L + 'none recorded.', LZ + '无记载。'),
                 cult=g('C', 'A Buddhist court; the king painted the Liang emperor\'s likeness.', '崇佛之王廷；其王绘梁帝之像。'), tech=TECH, gov=g('C', L + 'kings known only by name.', LZ + '诸王仅知其名。'), soc=SOC0)]
RAT[KUT] = [dict(econ=g('C', L + 'gifts of gold and 20,000 cattle (yūpa).', LZ + '施金及二万头牛（祭柱碑）。'), mil=g('C', 'Mūlavarman "conquered the kings in battle".', '牟罗跋摩“于战阵中征服诸王”。'),
                 cult=g('C', 'The oldest inscriptions of the archipelago (yūpa).', '群岛最早之碑铭（祭柱碑）。'), tech=TECH, gov=g('C', L + 'a king with Brahmin priests.', LZ + '国王与婆罗门祭司。'), soc=SOC0)]
RAT[KAL] = [dict(econ=g('C', '"The country is very rich": gold, silver, ivory and tortoiseshell (Xin Tangshu).', '“国最富”：金银、象牙、玳瑁（《新唐书》）。'), mil=g('C', L + '28 small states acknowledged the king.', LZ + '旁小国二十八莫不臣服。'),
                 cult=g('C', 'Letters, astronomy and Buddhist translation (Jnanabhadra).', '有文字，知星历，若那跋陀罗译经。'), tech=TECH,
                 gov=g('B', 'Queen Shima\'s strict rule: "nothing dropped on the road was picked up".', '悉莫女王令行禁止，“道不举遗”。'), soc=SOC0)]
RAT[MEL] = [dict(econ=g('C', 'Gold of the hinterland and the Batanghari trade.', '腹地黄金与巴当哈里河贸易。'), mil=g('C', L + 'absorbed by Srivijaya.', LZ + '为室利佛逝所并。'), cult=g('C', 'A Buddhist port on Yijing\'s route.', '义净行程中之佛教港口。'),
                 tech=TECH, gov=g('C', L + 'none recorded.', LZ + '无记载。'), soc=SOC0)]
RAT[MEL2] = [
            dict(econ=g('B', 'Inherited the strait trade as Sanfoqi (embassies 1028–1088).', '以“三佛齐”之名承接海峡贸易（1028—1088年遣使）。'), mil=g('C', L + 'none recorded.', LZ + '无记载。'),
                 cult=g('B', 'Muaro Jambi, one of the largest Buddhist temple complexes of the region.', '穆阿拉占碑，区内最大佛寺群之一。'), tech=TECH, gov=g('C', L + 'kings unrecorded.', LZ + '诸王无载。'), soc=SOC0),
            dict(econ=g('B', 'The paramount of Sanfoqi (Zhao Rukuo); gold and forest products.', '三佛齐之盟主（赵汝适）；黄金与林产。'), mil=g('C', 'A regent at Grahi on the peninsula (1183).', '于半岛猜耶设摄政（1183年）。'),
                 cult=g('B', 'Buddhist art of Muaro Jambi and Grahi.', '穆阿拉占碑与猜耶之佛教艺术。'), tech=TECH, gov=g('C', 'Mauli kingship over river ports.', '毛利王权统辖河港。'), soc=SOC0),
            dict(econ=g('C', 'Gold of the Minangkabau hinterland.', '米南佳保腹地黄金。'), mil=g('D', 'Under Javanese suzerainty after Pamalayu.', '“征末罗瑜”后受爪哇宗主。'), cult=g('B', 'The Amoghapasa statue and Adityawarman\'s inscriptions.', '不空羂索像与阿迭多跋摩碑铭。'),
                 tech=TECH, gov=g('C', 'Kings under Singhasari and Majapahit suzerainty.', '受新柯沙里与满者伯夷宗主之诸王。'), soc=SOC0)]

RSRC = {TAR: 'enwiki', SUN: 'enwiki', SRI: 'enwiki;xintangshu222c_ws;britannica_srivijaya', MAT: 'enwiki', BAL: 'enwiki', KAH: 'enwiki', KED: 'enwiki', JAN: 'enwiki',
        SIN: 'enwiki', MAJ: 'enwiki;britannica_majapahit;sastrawan2020', KAN: 'enwiki;liangshu54_ws', KUT: 'enwiki', KAL: 'enwiki;xintangshu222c_ws', MEL: 'enwiki', MEL2: 'enwiki;britannica_srivijaya'}
if BAL2: RSRC[BAL2] = 'enwiki'
if GEL: RSRC[GEL] = 'enwiki'
for pid in ALL:
    ids, rows_ = PH[pid], RAT[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, gr in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

# Wikidata for the new polities (enwiki titles; Kutai Martadipura has no article of its own)
d.save()
print('S130: switches', SW, 'new', NEW, 'phases', PH)
