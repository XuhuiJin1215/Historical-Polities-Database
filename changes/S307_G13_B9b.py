"""S307 — S3-G13-B9b: the Yoruba kingdoms — the Ijebu Kingdom (S297 C025), the Kingdom of Ilesa (Ijesa), the Ondo Kingdom, the Owo Kingdom,
the Akure Kingdom and the Kingdom of Ketu added (S297 C026 tested, W12); the Kingdom of Ife added for the Oonis after 1420 (X1298);
Sabe, Owu, Dassa, Icha, the Ekiti Parapo, the undated Ekiti kingdoms, Ife under Ibadan, the towns of metropolitan Oyo, Ilaro, Remo and Badagry
tested and recorded; Ado-Odo and Ota deferred to the G13 close. B9 was split by Xuhui (S306, 2026-11-25: "two parts, larger"). Standards v1.60.
Every ruler row checked against the English Wikipedia ("Awujale" § Revised Chronology after Oduwobi 2017; "Ilesa" and "Ijesha" § rulers; "Akure
Kingdom" § List of Dejis; "Olowo of Owo"; "List of rulers of Ife") and an independent list: WorldStatesmen "Nigerian Traditional States" (Ijebu,
Ilesa, Ondo, Owo, Akure, Ile Ife) and "Benin traditional states" (Ketu, Sabe, Dassa, Icha), read 2026-11-25. Where enwiki has no list (Ondo, Ketu)
the rows rest on WorldStatesmen alone and stay at most `probable`.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations and ratings (rubric v2.1).
PROPOSED 2026-11-25 (S307). Report notes/sessions/2026-11-25-S307-G13-B9b.md. Templates: changes/S306_G13_B9a.py, changes/S305_G13_B8.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Ife after 1420: 'a' the Kingdom of Ife added, c. 1780–1849, from the first dated Ooni to the first fall of Ife (a second span of the Ife
     Empire is impossible: a gap of more than 25 years makes a new polity, §3.3 and V6), `succeeded_by` from P00503; Ife under Ibadan recorded |
     'b' the Ife Empire (P00503) extended without a break to 1849 (S301's end of c. 1420 read as an eclipse only), with an undated long phase
     1420–1780.
  D2 Ibadan's rule over the Ekiti and Ijesa kingdoms: 'a' dependency gaps (§3.3a: Ibadan's ajele collected the taxes and levied the towns'
     soldiers while the kings reigned on): Akure 1854–1877, Ilesa 1870–1877, both resumed with the Ekiti Parapo revolt (1877) | 'b' no gaps
     (the ajele read as tribute): Akure c. 1678–1893 and Ilesa c. 1681–1893 in one span each.
  D3 The start of Ijebu: 'a' c. 1450 with Oduwobi's revised list (enwiki "Awujale"; rows before Tewogbuwa `disputed`) | 'b' c. 1505, the first
     contemporary record (Pacheco Pereira's "Geebu" and its ruler "Agusale"), the five Awujales before Obalofin in the note.
  D4 The end of Ondo: 'a' 1899 (the order in council extending the Lagos protectorate over Yorubaland, enwiki; the 1889 agreement was a
     free-trade and arbitration treaty, not a protectorate) | 'b' 1893, with Ilesa, Akure and Owo (Governor Carter's expedition).
  D5 Ado-Odo and Ota (Awori kingdoms with dated WorldStatesmen lists, noticed in S307): 'a' deferred to the G13 close (W12 (3): whether the
     British protectorate of Ado (17 June 1863) was acted on, and Ota's relation to the Egba, cannot be settled from the sources read) | 'b'
     tested now (Ado-Odo would be added c. 1680–1863 or –1891).
Run from the repo root:  python changes/S307_G13_B9b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S307')
DATE = '2026-11-25'
W = 'enwiki'
IFE, OYO, BEN, DAH, IBA, EGB = 'P00503', 'P00806', 'P00542', 'P00815', 'P02281', 'P02282'
TAG = ('S3-G13-B9b (S307): ', 'S3-G13-B9b（S307）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE, DE = 'circa', 'floruit', 'unknown', 'exact', 'century', 'decade'
WNG, WBJ = 'worldstatesmen_nigeria_native_b4', 'worldstatesmen_benin_native'
YO9A, LN4 = 'enwiki_oyo_g13b9a', 'enwiki_lower_niger_g13b4'

# ------------------------------------------------------------------ sources (2026-11-25); keys must not shadow the precision constants (S304)
S = dict(
    YB=('enwiki_yoruba_g13b9b', 'English Wikipedia, "Ijebu Kingdom", "Awujale", "Ilesa", "Ijesha", "Ondo Kingdom", "Olowo of Owo", "Owo", "Akure Kingdom", '
        '"List of rulers of Ife", "Ifẹ", "Modakeke", "Owu Kingdom", "Kiriji War", "Kétou", "Savè", "Oyo Empire", "Ogbomosho", "Ilaro", "Ado-Odo", "Badagry" '
        '(read through the API in the built-in browser, S307)', 'https://en.wikipedia.org/wiki/Ijebu_Kingdom',
        'Ijebu: formed around the 15th century (Obanta), Sungbo\'s Eredo, "Geebu ... the ruler of this land in our days is called Agusale" (Pacheco Pereira, '
        '1508 writing), "Xabu ... a kingdom small but very warlike" (1620), the Osugbo council beside the Awujale, trade monopoly between Lagos and Ibadan, '
        'British war of 1892; Awujale: four regnal lists, Oduwobi\'s revised chronology (2017) from Obanta 1450, all lists agree from Tewogbuwa (1778). '
        'Ilesa/Ijesha: the Owa Obokun of four royal houses; lists with gaps before 1646, continuous from Biladu I (1653) and Bilaro (1681). Ondo: founded by '
        'Pupupu, wars 1845–1872 and 1865–1885 at Oke Opa, Glover\'s peace with Ife (1872), agreement of 20 February 1889 (free trade, disputes to an '
        'arbitrator appointed by the governor), order in council 1899. Owo: Olowo list from 1019 (enwiki), "virtual independence" from Benin with tribute on '
        'occasion, "came under British rule in 1893". Akure: Deji list from 1150, Benin\'s capture (1818) and Osupa I placed with Benin\'s support (1834), '
        'Odundun broke the tribute to Benin, "after 1854" under Ibadan until the rising of 1876, the Ekiti Parapo (1877). Ife: Oonis dated from Akinmoyero '
        '(1770–1800), Modakeke (1845), "the first fall of Ife" (1849), Orayegba imposed by Ibadan (1878), the second fall (1882), Derin never crowned at Ife. '
        'Kiriji War: Ibadan administered Ibarapa, Osun, Ife, Ijesa, Ekiti, Igbomina, Yagba and Akoko through ajele who collected tribute and levied men; '
        'the Ekiti Parapo revolt (1877–1878), the peace of 1886. Owu: devastated by Ijebu and Ife (1821–1826), at Abeokuta from about 1834, Pawu the first '
        'Olowu there (1855) after a 21-year interregnum. Ketu: conquered by Dahomey 1886, restored by the French protectorate 1893. Oyo Empire: metropolitan '
        'Oyo in six provinces under governors appointed by the Alaafin; the Olu of Ilaro Oyo\'s lead representative in the Egbado Corridor. Ado-Odo: never '
        'under Oyo (Asiwaju 1976). Badagry: wards under autonomous chiefs, treaty of cession 1863.'),
    YIN=('yoruba_independent_g13b9b', 'OnWar.com, "Consolidation of the Ibadan Empire 1847–1870" and "The Yoruba War 1877–1893" (after Akintoye 1971); S. Johnson, '
         'The History of the Yorubas, ch. "Governor Carter\'s progress up country" (Cambridge abstract); "Ekiti under the British military officers" (CORE, 2017); '
         'Penn Museum, Expedition "New treasures from Nigeria" (Owo); "Owo: a frontier Yoruba kingdom" (2006 abstract); "Akure–Benin War" (search extracts, S307)',
         'https://onwar.com/data/ibadanwars1847.html',
         'Independent: between 1847 and 1870 large areas of Ijesa, Igbomina, Ekiti and Akoko came under Ibadan control; Ibadan captured Ilesa in 1870; '
         'subordinate towns administered through ajele under a babakekere at Ibadan; the revolt of 1878 against Ibadan rule; Governor Carter left Lagos on 3 '
         'January 1893 with Captain Bower and Hausa troops, the Egba treaty of 18 January 1893; Bower as travelling commissioner for the Yoruba interior '
         '(1893–1894); the Oba of Benin confirmed the Olowo of Owo; Owo "never ceased to be a prosperous and independent kingdom"; Akure brought under '
         'Benin authority with tribute after 1818.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms (and Wikidata requests, S304a)
PLACES = [dict(id='place.ijebu_ode', en='Ijebu-Ode', zh='伊杰布-奥德', note_en='Capital of the Awujale of Ijebu', note_zh='伊杰布阿乌贾莱之都',
               modern_en='Ijebu Ode', modern_zh='伊杰布-奥德', country='NGA', wiki='Ijebu Ode'),
          dict(id='place.ilesa', en='Ilesa', zh='伊莱沙', note_en='Capital of the Owa Obokun of Ijesa', note_zh='伊杰沙奥瓦·奥博昆之都',
               modern_en='Ilesa', modern_zh='伊莱沙', country='NGA', wiki='Ilesa'),
          dict(id='place.ondo', en='Ondo', zh='翁多', note_en='Ode Ondo, seat of the Osemawe', note_zh='奥德翁多，奥塞马韦之驻地',
               modern_en='Ondo City', modern_zh='翁多城', country='NGA', wiki='Ondo City'),
          dict(id='place.owo', en='Owo', zh='奥沃', note_en='', note_zh='', modern_en='Owo', modern_zh='奥沃', country='NGA', wiki='Owo'),
          dict(id='place.akure', en='Akure', zh='阿库雷', note_en='', note_zh='', modern_en='Akure', modern_zh='阿库雷', country='NGA', wiki='Akure'),
          dict(id='place.ketu', en='Ketu', zh='凯图', note_en='Seat of the Alaketu', note_zh='阿拉凯图之驻地', modern_en='Kétou', modern_zh='凯图', country='BEN', wiki='Kétou')]
for p_ in PLACES:
    wiki = p_.pop('wiki')
    d.add_term('places', source=YB, **p_)
    d.request_wikidata('places', p_['id'], wiki)
for tid, en, zh, nen, nzh, g_ in [
        ('title.awujale', 'Awujale', '阿乌贾莱', 'King of Ijebu at Ijebu-Ode; two women held it (Ore-Yeye, Ore-Geje)', '伊杰布-奥德之伊杰布王；曾有两位女性在位（奥雷-耶耶、奥雷-格杰）', 'n'),
        ('title.owa_obokun', 'Owa Obokun', '奥瓦·奥博昆', 'King of the Ijesa at Ilesa (Owa Obokun Adimula); women held it in the 17th and 18th centuries', '伊莱沙伊杰沙人之王（奥瓦·奥博昆·阿迪穆拉）；17、18世纪曾有女性在位', 'n'),
        ('title.osemawe', 'Osemawe', '奥塞马韦', 'King of Ondo', '翁多之王', 'm'),
        ('title.olowo', 'Olowo', '奥洛沃', 'King of Owo (Oba of Owo)', '奥沃之王', 'm'),
        ('title.deji', 'Deji', '德吉', 'King of Akure (also Ajapada); women held it', '阿库雷之王（亦称阿贾帕达）；曾有女性在位', 'n'),
        ('title.alaketu', 'Alaketu', '阿拉凯图', 'King of Ketu', '凯图之王', 'm'),
        ('title.ooni', 'Ooni', '奥尼', 'King of Ile-Ife', '伊莱-伊费之王', 'n')]:
    d.add_term('titles', source=YB, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. the Ife Empire after 1420 (X1298; D1 a): the Kingdom of Ife added
#     (§3.3 and V6: a gap of more than 25 years between spans makes a new polity; the Oonis are undated 1420–1780)
IF_SRC = ';'.join((W, YB, WNG, LN4))
sp1 = d.spans(IFE)
assert [(s['start'], s['end']) for s in sp1] == [('1000', '1420')]
old_en = 'the Ooni kingdom continued as a smaller state, tested in B9 with the other Yoruba kingdoms.'
old_zh = '奥尼王国以小邦延续，于B9与其他约鲁巴王国一并检验。'
assert old_en in sp1[0]['note_en'] and old_zh in sp1[0]['note_zh']
d.set_span(IFE, 1, source=sp1[0]['source'],
           note_en=sp1[0]['note_en'].replace(old_en, 'the Ooni kingdom continued as a smaller state, whose Oonis are dated again from c. 1780 (the Kingdom of Ife, S307 D1 a).'),
           note_zh=sp1[0]['note_zh'].replace(old_zh, '奥尼王国以小邦延续，约1780年起诸奥尼复有年代（伊费王国，S307 D1 a）。'))
IFK = d.add_polity(
    fields=dict(name_en='Kingdom of Ife', name_zh='伊费王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Akinmoyero',
                founder_zh='阿金莫耶罗', evidence_tier='B', enwiki='List of rulers of Ife', wikidata=''),
    spans=[dict(start=1780, end=1849, start_precision=CI, end_precision=EX, certainty=DI, source=IF_SRC,
                note_en=TAG[0] + 'The Ooni kingdom of Ile-Ife after the classical period (X1298; S301 D6 a), the spiritual centre of the Yoruba that Oyo\'s Alaafins '
                'swore never to attack (enwiki "Oyo Empire"). The Oonis went on under the same title and houses after the eclipse of c. 1420 that ends the Ife '
                'Empire (P00503), but none is dated before Akinmoyero; with a gap of more than 25 years the later kingdom is a polity of its own (§3.3, V6; D1 a), '
                'counted from Akinmoyero (c. 1780: "1780–1800 Odunle Akinmoyero" in WorldStatesmen; 1770–1800 in enwiki\'s "List of rulers of Ife"). Ife joined '
                'Ijebu in destroying Owu (1821–1826); Ooni Abewela settled Oyo refugees in a separate township, Modakeke (1845). Ends with "the first fall of Ife" '
                'in Degbin\'s reign (1849, enwiki list); afterwards Ife was among the kingdoms Ibadan administered through its agents, and Ibadan imposed Ooni '
                'Orayegba (1878) (recorded). Evidence tier B (I4 v1.24): the first contemporary written records of Ife are missionary and Lagos reports of the '
                '1850s, after the midpoint (1815).',
                note_zh=TAG[1] + '古典时期后伊莱-伊费之奥尼王国（X1298；S301 D6 a），约鲁巴之精神中心，奥约诸阿拉芬誓不攻之（英文维基《奥约帝国》）。约1420年伊费帝国（P00503）因见掩而止，'
                '此后诸奥尼仍以同一称号与王族相承，然阿金莫耶罗之前无一有年代；中断逾25年，后期王国自为一政体（§3.3，V6；D1 a），自阿金莫耶罗起算（约1780年：WorldStatesmen作“1780—1800年 '
                '奥敦莱·阿金莫耶罗”；英文维基《伊费统治者列表》作1770—1800年）。伊费与伊杰布共毁奥武（1821—1826年）；奥尼阿贝韦拉另置城区莫达克克以安奥约难民（1845年）。德格宾在位时'
                '“伊费之第一次陷落”（1849年，英文维基列表）而止；此后伊费为伊巴丹经其代理人治理之诸国之一，伊巴丹并强立奥尼奥拉耶格巴（1878年）（已记录）。证据等级B（I4 v1.24）：伊费最早之'
                '同时代文字记载为1850年代传教士与拉各斯之报告，在中点（1815年）之后。')],
    phases=[P(1780, 1823, 'Akinmoyero and Gbanlare', '阿金莫耶罗与格班拉雷',
              'From Akinmoyero (c. 1780): the first dated Oonis, Ife the spiritual centre spared by Oyo, Gbanlare, until Gbegbaje (1823).',
              '自阿金莫耶罗（约1780年）起：首批有年代之奥尼，奥约所不攻之精神中心伊费，格班拉雷，至格贝格巴杰（1823年）止。'),
            P(1823, 1849, 'Gbegbaje to Abeweela: Owu and Modakeke', '自格贝格巴杰至阿贝韦埃拉：奥武与莫达克克',
              'From Gbegbaje (1823): the end of the Owu war (1826), Oyo refugees settled at Modakeke (1845), Abeweela, until the first fall of Ife (1849).',
              '自格贝格巴杰（1823年）起：奥武战争之终（1826年），奥约难民安置于莫达克克（1845年），阿贝韦埃拉，至伊费之第一次陷落（1849年）止。')],
    ratings={}, source=IF_SRC, reason_en='X1298 (S301 D6 a) tested, passed (W12): the Kingdom of Ife (D1 a, c. 1780–1849)')
SRC = {IFK: IF_SRC}
d.add_relation(IFE, IFK, 'succeeded_by', certainty=DI, source=IF_SRC,
               note_en='The same Ooni title and houses at Ile-Ife; the Oonis of c. 1420–1780 undated (the Kingdom of Ife from c. 1780) (enwiki "List of rulers of Ife")',
               note_zh='伊莱-伊费同一奥尼称号与王族；约1420—1780年诸奥尼无年代（约1780年起为伊费王国）（英文维基《伊费统治者列表》）')

# ------------------------------------------------------------------ 2. new polities (S297 C025, C026; W12; D2 a, D3 a, D4 a)
IJ_SRC = ';'.join((W, YB, WNG))
IL_SRC = ';'.join((W, YB, WNG, YIN))
ON_SRC = ';'.join((W, YB, WNG))
OW_SRC = ';'.join((W, YB, WNG, YIN))
AK_SRC = ';'.join((W, YB, WNG, YIN))
KE_SRC = ';'.join((W, YB, WBJ))
IJB = d.add_polity(
    fields=dict(name_en='Ijebu Kingdom', name_zh='伊杰布王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Obanta',
                founder_zh='奥班塔', evidence_tier='A', enwiki='Ijebu Kingdom', wikidata='Q1658023'),
    spans=[dict(start=1450, end=1892, start_precision=CI, end_precision=EX, certainty=PR, source=IJ_SRC,
                note_en=TAG[0] + 'The Yoruba kingdom of the Awujale at Ijebu-Ode (S297 C025), formed around the 15th century by Obanta (Ogborogan) of Ile-Ife '
                '(enwiki) within the great earthwork of Sungbo\'s Eredo. Counted from Obanta (c. 1450) on Oduwobi\'s revised chronology of the Awujales (2017; '
                'enwiki "Awujale"; D3 a): the four regnal lists of 1893–1947 agree on the succession only from Tewogbuwa (1778), and the reigns before him are '
                '`disputed`. Pacheco Pereira (writing 1508) described "a great city, called Geebu, surrounded by a great ditch" whose ruler "is called Agusale" '
                '(the Awujale), and a Portuguese trader called "Xabu" "a kingdom small but very warlike" (1620). The Awujale reigned with the Osugbo, the council '
                'of titled freemen; Ijebu held the Remo towns as vassals (recorded). With Ife it destroyed Owu (1821–1826); in the 19th century its merchants '
                'monopolised the trade between Lagos and Ibadan, and it sided with the Egba and the Ekiti Parapo against Ibadan. Ends with the British war on '
                'Ijebu and the capture of Ijebu-Ode (May 1892; WorldStatesmen: "20 May 1892 Part of Niger River Protectorate"). Evidence tier A (I4 v1.24): '
                'first contemporary record Pacheco Pereira (c. 1505), within the first half (midpoint 1671).',
                note_zh=TAG[1] + '伊杰布-奥德阿乌贾莱之约鲁巴王国（S297 C025），约15世纪由伊莱-伊费之奥班塔（奥格博罗甘）所建（英文维基），在松博之埃雷多大土垣之内。依奥杜沃比'
                '修订之阿乌贾莱年表（2017年；英文维基《阿乌贾莱》；D3 a）自奥班塔（约1450年）起算：1893—1947年之四种王表仅自特沃格布瓦（1778年）起继承次序一致，其前诸王在位列为'
                '`存疑`。帕切科·佩雷拉（1508年著）记“一大城名吉布，环以大壕”，其王“名阿古萨莱”（即阿乌贾莱）；葡萄牙商人称“沙布”为“小而极好战之王国”（1620年）。阿乌贾莱与有衔自由民之'
                '会议奥苏格博共治；伊杰布以雷莫诸镇为藩属（已记录）。与伊费共毁奥武（1821—1826年）；19世纪其商人垄断拉各斯与伊巴丹间之贸易，并与埃格巴及埃基蒂联盟共抗伊巴丹。英国对伊杰布'
                '开战、攻占伊杰布-奥德（1892年5月；WorldStatesmen：“1892年5月20日并入尼日尔河保护地”）而止。证据等级A（I4 v1.24）：最早同时代记载为帕切科·佩雷拉（约1505年），在前半期内'
                '（中点1671年）。')],
    phases=[P(1450, 1552, 'Obanta and the first Awujales', '奥班塔与早期诸阿乌贾莱',
              'From Obanta (c. 1450): the Awujale and the Osugbo, Sungbo\'s Eredo, Pacheco Pereira\'s Geebu and its ruler "Agusale" (c. 1505), the three branches in turn, until Lapengbuwa (1552).',
              '自奥班塔（约1450年）起：阿乌贾莱与奥苏格博，松博之埃雷多，帕切科·佩雷拉所记之吉布及其王“阿古萨莱”（约1505年），三支轮替，至拉彭格布瓦（1552年）止。'),
            P(1552, 1680, 'The succession cycle and Xabu', '继承轮替与沙布',
              'From Lapengbuwa (1552), the first break in the cycle of branches: Ajuwakale\'s usurpation, "Xabu ... small but very warlike" (1620), Ore-Yeye, until Jadiara (1680).',
              '自拉彭格布瓦（1552年），轮替首度中断起：阿朱瓦卡莱篡位，“沙布……小而极好战”（1620年），奥雷-耶耶，至贾迪阿拉（1680年）止。'),
            P(1680, 1780, 'Ijebu-Ode in the age of Oyo', '奥约时代之伊杰布-奥德',
              'From Jadiara (1680): a fourth royal branch, Boyejo\'s aberrant succession (1745), Ore-Geje, short reigns, until Gbelegbuwa (1780).',
              '自贾迪阿拉（1680年）起：第四王支，博耶乔之非常继位（1745年），奥雷-格杰，诸王在位短促，至格贝莱格布瓦（1780年）止。'),
            P(1780, 1854, 'Gbelegbuwa, Fusengbuwa and the Owu war', '格贝莱格布瓦、富森格布瓦与奥武战争',
              'From Gbelegbuwa (1780): reigns in living memory, Fusengbuwa\'s thirty years, the destruction of Owu with Ife (1821–1826), Anikilaya, until Fidipote (1854).',
              '自格贝莱格布瓦（1780年）起：在世人记忆中之诸王，富森格布瓦之三十年，与伊费共毁奥武（1821—1826年），阿尼基拉亚，至菲迪波特（1854年）止。'),
            P(1854, 1892, 'The trade monopoly and the British conquest', '贸易垄断与英国征服',
              'From Fidipote (1854): the Ijebu middlemen between Lagos and Ibadan, the alliance against Ibadan in the Kiriji War, the regency and Tunwase, until the British war (1892).',
              '自菲迪波特（1854年）起：拉各斯与伊巴丹间之伊杰布中间商，基里吉战争中联合抗伊巴丹，摄政与通瓦塞，至英国之战（1892年）止。')],
    ratings={}, source=IJ_SRC, reason_en='S297 C025 add (W12): the Ijebu Kingdom (D3 a, c. 1450–1892)')
ILE = d.add_polity(
    fields=dict(name_en='Kingdom of Ilesa', name_zh='伊莱沙王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Bilaro',
                founder_zh='比拉罗', evidence_tier='B', enwiki='Ilesa', wikidata=''),
    spans=[dict(start=1681, end=1870, start_precision=CI, end_precision=EX, certainty=DI, source=IL_SRC,
                note_en=TAG[0] + 'The Ijesa kingdom of the Owa Obokun at Ilesa (S297 C026 tested; W12), whose four royal houses (Biladu, Bilagbayo, Bilaro, '
                'Bilayirere) were meant to rotate the throne (enwiki "Ilesa"). Counted from Bilaro (1681), from which the enwiki lists ("Ilesa", "Ijesha") and '
                'WorldStatesmen run without a long break; the Owas before him are dated only in part (enwiki: Owari 1466–1522, Atakunmosa 1526–1546, then gaps '
                'to 1646). From 1796 to 1867 the lists disagree on order and years: the rows follow WorldStatesmen, with enwiki\'s years in the notes (`disputed`). '
                'During the Ijaye war the Ijesa attacked Ibadan from the east; Ibadan, which brought much of Ijesa, Ekiti and Igbomina under its control between '
                '1847 and 1870, captured Ilesa in 1870 (OnWar after Akintoye; WorldStatesmen: the throne vacant from 4 June 1870). Ends there (D2 a). '
                'Traditional (nominal) start: 1300 (Ajibogun Ajaka, a son of Oduduwa, enwiki "Ilesa": "founded c. 1300"). Evidence tier B (I4 v1.24): first '
                'contemporary record the missionary William Clark at Ilesa (1854), after the midpoint (1776).',
                note_zh=TAG[1] + '伊莱沙奥瓦·奥博昆之伊杰沙王国（S297 C026检验；W12），其四王族（比拉杜、比拉格巴约、比拉罗、比拉伊雷雷）本应轮流继位（英文维基《伊莱沙》）。自比拉罗'
                '（1681年）起算，此后英文维基诸表（《伊莱沙》《伊杰沙》）与WorldStatesmen皆无长缺；其前诸奥瓦仅部分有年代（英文维基：奥瓦里1466—1522年，阿塔昆莫萨1526—1546年，此后至'
                '1646年有缺）。1796至1867年诸表次序与年代不一：诸行从WorldStatesmen，英文维基之年代见注（`存疑`）。伊贾耶战争时伊杰沙自东攻伊巴丹；伊巴丹于1847至1870年间控制伊杰沙、'
                '埃基蒂与伊格博米纳之大部，1870年攻占伊莱沙（OnWar据阿金托耶；WorldStatesmen：1870年6月4日起王位空缺）。于此而止（D2 a）。传统（名义）起始：1300年（奥杜杜瓦之子阿吉'
                '博贡·阿贾卡，英文维基《伊莱沙》：“约1300年建立”）。证据等级B（I4 v1.24）：最早同时代记载为传教士威廉·克拉克于伊莱沙之记述（1854年），在中点（1776年）之后。'),
           dict(start=1877, end=1893, start_precision=EX, end_precision=CI, certainty=DI, source=IL_SRC,
                note_en='After a dependency gap (1870–1877: Ilesa under Ibadan\'s ajele, who collected the taxes and levied the town\'s men while the Owa reigned on; '
                'WorldStatesmen\'s list unbroken; §3.3a, `disputed`), the Ijesa rose with the Ekiti against Ibadan (1877) and formed the Ekiti Parapo, with '
                'Ogedengbe of Ilesa as its commander (enwiki "Kiriji War"). The peace of 1886 left the armies in their camps; Governor Carter\'s expedition '
                '(from January 1893) broke up the camps and Captain Bower, the travelling commissioner, held the Ekiti Parapo chiefs under British authority '
                '(1893–1894). Ends in 1893 (R3 a: the first act of the British administration).',
                note_zh='经依附中断（1870—1877年：伊莱沙处于伊巴丹代理人“阿杰莱”之下，其征税并征兵，而奥瓦仍在位；WorldStatesmen王表不断；§3.3a，`存疑`）后，伊杰沙人与埃基蒂人起而'
                '抗伊巴丹（1877年），结成埃基蒂联盟，伊莱沙之奥格登格贝为其统帅（英文维基《基里吉战争》）。1886年之和约后诸军仍驻营；卡特总督之远征（1893年1月起）解散诸营，巡回专员鲍尔'
                '上尉将埃基蒂联盟诸酋置于英国权力之下（1893—1894年）。1893年止（R3 a：英国行政之首次行动）。')],
    phases=[P(1681, 1749, 'Bilaro and the four royal houses', '比拉罗与四王族',
              'From Bilaro (1681): the rotation among the four houses, the female Owas Waji, Waiye and Waiyero (enwiki), Bilagbayo, Yeyeori, until Bilajagodo (1749).',
              '自比拉罗（1681年）起：四王族之轮替，女奥瓦瓦吉、瓦伊耶与瓦伊耶罗（英文维基），比拉格巴约，耶耶奥里，至比拉贾戈多（1749年）止。'),
            P(1749, 1796, 'Bilajagodo to Akesan', '自比拉贾戈多至阿克桑',
              'From Bilajagodo (1749): Bilatutu, Bilasa and Akesan, reigns agreed in both lists, until Bilajara (1796).',
              '自比拉贾戈多（1749年）起：比拉图图、比拉萨与阿克桑，两表一致之诸王，至比拉贾拉（1796年）止。'),
            P(1796, 1839, 'Bilajara to Gbegbaaje', '自比拉贾拉至格贝格巴阿杰',
              'From Bilajara (1796): the lists disagree on order and years, Ogbagba, Obara and Odundun, Oyo\'s collapse to the north, until Ofokutu (1839).',
              '自比拉贾拉（1796年）起：诸表次序与年代不一，奥格巴格巴、奥巴拉与奥东东，北方奥约之崩溃，至奥福库图（1839年）止。'),
            P(1839, 1870, 'Ofokutu and the Ibadan wars', '奥福库图与伊巴丹诸战',
              'From Ofokutu (1839): two regencies of Ariyasunle, the Ijesa attacks on Ibadan, Ponlose, Alobe and Agunlejika I, until Ibadan captured Ilesa (1870).',
              '自奥福库图（1839年）起：阿里亚孙莱两度摄政，伊杰沙攻伊巴丹，蓬洛塞、阿洛贝与阿贡莱吉卡一世，至伊巴丹攻占伊莱沙（1870年）止。'),
            P(1877, 1893, 'Ogedengbe and the Ekiti Parapo', '奥格登格贝与埃基蒂联盟',
              'From the rising against Ibadan (1877): Agunloye, the Kiriji War under Ogedengbe, the peace of 1886, until Carter\'s expedition (1893).',
              '自起而抗伊巴丹（1877年）起：阿贡洛耶，奥格登格贝统领之基里吉战争，1886年之和约，至卡特之远征（1893年）止。')],
    ratings={}, source=IL_SRC, reason_en='S297 C026 tested, passed (W12): the Kingdom of Ilesa (D2 a: c. 1681–1870 and 1877–1893)')
OND = d.add_polity(
    fields=dict(name_en='Ondo Kingdom', name_zh='翁多王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Liyen',
                founder_zh='利延', evidence_tier='B', enwiki='Ondo Kingdom', wikidata='Q7092204'),
    spans=[dict(start=1685, end=1899, start_precision=EX, end_precision=EX, certainty=PR, source=ON_SRC,
                note_en=TAG[0] + 'The Yoruba kingdom of the Osemawe at Ode Ondo (S297 C026 tested; W12), founded by tradition by Pupupu, exiled with her twins from '
                'Ile-Ife, and organised by her son Airo, from whose four houses the Osemawe is chosen; it ruled with six high chiefs and a women\'s council (enwiki). '
                'Counted from Liyen (1685), the first Osemawe in WorldStatesmen\'s dated list (enwiki has no list; the rows stay `probable`). Ondo kept its '
                'independence from the regional powers; the slave trade and the Yoruba wars brought civil war from 1845 to 1872, the capital moving three times, '
                'the court at Oke Opa (1865–1885). Glover, the Lagos administrator, made peace between Ondo and Ife (1872) to open the Ondo road to Lagos; by '
                'the agreement of 20 February 1889 the Osemawe guaranteed free trade and accepted the governor\'s arbitrator in disputes (not a protectorate). '
                'Ends with the order in council of 1899 extending the Lagos protectorate over Yorubaland (enwiki; D4 a). Traditional (nominal) start: 1510 (the '
                'kingdom\'s 500th anniversary, 2010; "the 16th century" for Pupupu). Evidence tier B (I4 v1.24): first contemporary record British trade '
                'reports of the 1870s–1880s ("Report on the Trade of Ondo", 1881), after the midpoint (1792).',
                note_zh=TAG[1] + '奥德翁多奥塞马韦之约鲁巴王国（S297 C026检验；W12），依传说由携孪生子自伊莱-伊费被逐之普普普所建，其子艾罗立制，奥塞马韦自其四王族中选立；与六位高级'
                '酋长及妇女议会共治（英文维基）。自利延（1685年）起算，为WorldStatesmen纪年王表之首位奥塞马韦（英文维基无王表；诸行列为`可能`）。翁多保持对诸地区强国之独立；奴隶贸易与约鲁巴'
                '诸战致1845至1872年之内战，都城三迁，宫廷驻奥克奥帕（1865—1885年）。拉各斯行政长官格洛弗促成翁多与伊费议和（1872年），以开通至拉各斯之翁多道；依1889年2月20日之协定，'
                '奥塞马韦保证自由贸易并接受总督所派之仲裁人（非保护）。1899年枢密院令将拉各斯保护地扩及约鲁巴地区而止（英文维基；D4 a）。传统（名义）起始：1510年（王国五百周年，2010年；'
                '普普普在“16世纪”）。证据等级B（I4 v1.24）：最早同时代记载为1870—1880年代英国贸易报告（《翁多贸易报告》，1881年），在中点（1792年）之后。')],
    phases=[P(1685, 1731, 'Liyen to Lamele', '自利延至拉梅莱',
              'From Liyen (1685): Bajumu, Olu-Okun Aperuwa, Gbedegbede and Lamele, until Lamele\'s death (1731).',
              '自利延（1685年）起：巴朱穆、奥卢-奥昆·阿佩鲁瓦、格贝德格贝德与拉梅莱，至拉梅莱去世（1731年）止。'),
            P(1731, 1802, 'Iganmunde to Ajisowo', '自伊甘蒙德至阿吉索沃',
              'From Iganmunde (1731): the forest kingdom of the four houses, the land of the king farmed by permission, until Arobiere (1802).',
              '自伊甘蒙德（1731年）起：四王族之林地王国，王土经许可而耕，至阿罗比埃雷（1802年）止。'),
            P(1802, 1844, 'Arobiere to Jilalu', '自阿罗比埃雷至吉拉卢',
              'From Arobiere (1802): short reigns, Oyo\'s collapse and the refugees of the Yoruba wars, until Jisomosun I (1844).',
              '自阿罗比埃雷（1802年）起：诸王在位短促，奥约之崩溃与约鲁巴诸战之难民，至吉索莫松一世（1844年）止。'),
            P(1844, 1873, 'Jisomosun I and the civil wars', '吉索莫松一世与内战',
              'From Jisomosun I (1844): slaveholding and civil war (1845–1872), the capital moved three times, the court at Oke Opa, until Glover\'s peace with Ife (1872).',
              '自吉索莫松一世（1844年）起：蓄奴与内战（1845—1872年），都城三迁，宫廷驻奥克奥帕，至格洛弗促成与伊费之和（1872年）止。'),
            P(1873, 1899, 'The Ondo road and the missions', '翁多道与传教',
              'From Ayibikitiwodi (1873): the Ondo road to Lagos, the missions (1875), the Kiriji War\'s supply route, the agreement of 1889, until the protectorate (1899).',
              '自阿伊比基提沃迪（1873年）起：通拉各斯之翁多道，传教（1875年），基里吉战争之补给路线，1889年之协定，至保护（1899年）止。')],
    ratings={}, source=ON_SRC, reason_en='S297 C026 tested, passed (W12): the Ondo Kingdom (D4 a, 1685–1899)')
OWO = d.add_polity(
    fields=dict(name_en='Owo Kingdom', name_zh='奥沃王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Ajagbusi Ekun',
                founder_zh='阿贾格布西·埃昆', evidence_tier='B', enwiki='Owo', wikidata=''),
    spans=[dict(start=1719, end=1893, start_precision=EX, end_precision=CI, certainty=PR, source=OW_SRC,
                note_en=TAG[0] + 'The Yoruba kingdom of the Olowo at Owo on the edge of Benin (S297 C026 tested; W12), famed for its ivory carvers. Owo kept "virtual '
                'independence" from Benin but was on occasion required to give tribute (enwiki "Owo"; tribute is no failure); the Oba of Benin confirmed the '
                'Olowo (Penn Museum, a formality under V1), and Owo "never ceased to be a prosperous and independent kingdom" (2006). Counted from Ajagbusi Ekun '
                '(1719), the first Olowo of WorldStatesmen\'s list, with which enwiki\'s list agrees to 1833; from 1870 to 1889 the two disagree (`disputed`). '
                'Owo "came under British rule in 1893" (enwiki "Owo"; R3 a). Traditional (nominal) start: 1019 (Ojugbelu Arere; enwiki\'s list dates every '
                'Olowo from 1019). Evidence tier B (I4 v1.24): first contemporary record European reports of the 1890s, after the midpoint (1806).',
                note_zh=TAG[1] + '贝宁边缘奥沃城奥洛沃之约鲁巴王国（S297 C026检验；W12），以象牙雕工著称。奥沃对贝宁保持“实际独立”，然偶须纳贡（英文维基《奥沃》；纳贡不构成不符）；'
                '贝宁奥巴确认奥洛沃（宾大博物馆，依V1为形式），奥沃“始终为富庶而独立之王国”（2006年）。自阿贾格布西·埃昆（1719年）起算，为WorldStatesmen王表之首位奥洛沃，英文维基王表至'
                '1833年与之一致；1870至1889年两表不一（`存疑`）。奥沃“1893年归英国统治”（英文维基《奥沃》；R3 a）。传统（名义）起始：1019年（奥朱格贝卢·阿雷雷；英文维基王表自1019年'
                '起逐一纪年）。证据等级B（I4 v1.24）：最早同时代记载为1890年代欧洲报告，在中点（1806年）之后。')],
    phases=[P(1719, 1781, 'Ajagbusi Ekun and Ajaka', '阿贾格布西·埃昆与阿贾卡',
              'From Ajagbusi Ekun (1719): Owo between Benin and the Yoruba, ivory carving for the Benin court, until Elewuokun (1781).',
              '自阿贾格布西·埃昆（1719年）起：介于贝宁与约鲁巴之间之奥沃，为贝宁宫廷雕刻象牙，至埃莱武奥昆（1781年）止。'),
            P(1781, 1833, 'Elewuokun', '埃莱武奥昆',
              'From Adedipe Elewuokun (1781): his long reign, the ancestor of the later Olowos (enwiki), until his death (1833).',
              '自阿德迪佩·埃莱武奥昆（1781年）起：其长期在位，后世诸奥洛沃之祖（英文维基），至其去世（1833年）止。'),
            P(1833, 1893, 'Aghagunghaiye and the coming of the British', '阿加贡海耶与英国人之到来',
              'From Aghagunghaiye (1833): his sons\' reigns, the disputed succession of Adara and Aladetohun, Atanleye I, until British rule (1893).',
              '自阿加贡海耶（1833年）起：其诸子在位，阿达拉与阿拉德托洪之争议继位，阿坦莱耶一世，至英国统治（1893年）止。')],
    ratings={}, source=OW_SRC, reason_en='S297 C026 tested, passed (W12): the Owo Kingdom (1719–1893)')
AKU = d.add_polity(
    fields=dict(name_en='Akure Kingdom', name_zh='阿库雷王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Amayabekun',
                founder_zh='阿马亚贝昆', evidence_tier='B', enwiki='Akure Kingdom', wikidata='Q4701969'),
    spans=[dict(start=1678, end=1854, start_precision=EX, end_precision=CI, certainty=DI, source=AK_SRC,
                note_en=TAG[0] + 'The Ekiti Yoruba kingdom of the Deji at Akure (S297 C026 tested; W12), Benin\'s trading link with Ife and at times within '
                'Benin\'s western frontier, with a Benin-descended community, the Ado-Akure (enwiki). Counted from Amayabekun (1678), the first Deji of '
                'WorldStatesmen\'s list, which agrees with enwiki\'s from then on; under him vassal towns broke away, and Ogoro (1748) regained them. Benin captured '
                'Akure (1818), executed Arakale and took tribute; it backed Osupa I, a son of Arakale, as Deji (1834), a choice within the royal house '
                '(investiture, not a failure of V1; `vassal_of` 1818–1882, `disputed`). Ends "after 1854", when Akure and the other Ekiti towns came under the '
                'rule of Ibadan (enwiki; D2 a). Traditional (nominal) start: 1150 (Omoremilekun Asodeboyede; enwiki\'s list dates the Dejis from 1150). Evidence '
                'tier B (I4 v1.24): first contemporary record Benin\'s war with Akure (1818) in Benin and European accounts, after the midpoint (1766).',
                note_zh=TAG[1] + '阿库雷德吉之埃基蒂约鲁巴王国（S297 C026检验；W12），为贝宁与伊费间之贸易枢纽，时处贝宁西部边疆之内，有贝宁裔群体“阿多-阿库雷”（英文维基）。自阿马亚'
                '贝昆（1678年）起算，为WorldStatesmen王表之首位德吉，此后与英文维基王表一致；其时诸附庸城镇离去，奥戈罗（1748年）复收之。贝宁攻占阿库雷（1818年），杀阿拉卡莱并取贡；'
                '1834年扶立阿拉卡莱之子奥苏帕一世为德吉，系于王族内择立（属授职，不构成V1不符；`藩属` 1818—1882年，`存疑`）。“1854年后”阿库雷与其他埃基蒂城镇归伊巴丹统治而止'
                '（英文维基；D2 a）。传统（名义）起始：1150年（奥莫雷米莱昆·阿索德博耶德；英文维基王表自1150年起纪年）。证据等级B（I4 v1.24）：最早同时代记载为贝宁与欧洲关于贝宁攻阿库雷'
                '（1818年）之记述，在中点（1766年）之后。'),
           dict(start=1877, end=1893, start_precision=EX, end_precision=CI, certainty=DI, source=AK_SRC,
                note_en='After a dependency gap (1854–1877: Akure under Ibadan\'s ajele, who collected the taxes and levied men while Ojijigogun reigned on; §3.3a, '
                '`disputed`), Akure joined the Ekiti Parapo against Ibadan (1877, enwiki). Odundun I (1882–1890) broke the tribute to Benin. Ends in 1893 with '
                'the British authority over the Ekiti Parapo states (Governor Carter\'s expedition and Captain Bower\'s commission, 1893–1894; R3 a); the Deji '
                'Arosoye reigned to January 1897.',
                note_zh='经依附中断（1854—1877年：阿库雷处于伊巴丹代理人“阿杰莱”之下，其征税并征兵，而奥吉吉戈贡仍在位；§3.3a，`存疑`）后，阿库雷加入埃基蒂联盟抗伊巴丹（1877年，英文'
                '维基）。奥东东一世（1882—1890年）停止向贝宁纳贡。1893年英国对埃基蒂联盟诸国施权（卡特总督之远征与鲍尔上尉之巡回专员职，1893—1894年；R3 a）而止；德吉阿罗索耶在位至'
                '1897年1月。')],
    phases=[P(1678, 1748, 'Amayabekun to Orudu', '自阿马亚贝昆至奥鲁杜',
              'From Amayabekun (1678): the breakaway of the vassal towns, Eyemoin, Orudu\'s failure to regain Igbara-Odo and his abdication, until Ogoro (1748).',
              '自阿马亚贝昆（1678年）起：诸附庸城镇离去，埃耶莫因，奥鲁杜未能收复伊格巴拉-奥多而退位，至奥戈罗（1748年）止。'),
            P(1748, 1818, 'Ogoro and Arakale', '奥戈罗与阿拉卡莱',
              'From Ogoro (1748): the vassal towns regained, Arakale\'s fifty years, refugees from the wars, until Benin\'s capture of Akure (1818).',
              '自奥戈罗（1748年）起：收复诸附庸城镇，阿拉卡莱之五十年，避战之移民，至贝宁攻占阿库雷（1818年）止。'),
            P(1818, 1854, 'Under Benin\'s tribute', '向贝宁纳贡',
              'From Benin\'s capture of Akure (1818): the court on Oke-Oge, Osupa I with Benin\'s support (1834), the Ado-Akure, until Ibadan\'s rule (1854).',
              '自贝宁攻占阿库雷（1818年）起：宫廷避居奥克-奥格，奥苏帕一世得贝宁支持（1834年），阿多-阿库雷，至伊巴丹统治（1854年）止。'),
            P(1877, 1893, 'Akure in the Ekiti Parapo', '埃基蒂联盟中之阿库雷',
              'From the rising against Ibadan (1877): Ojijigogun, the Kiriji War, Odundun I and the end of Benin\'s tribute, Arosoye, until British authority (1893).',
              '自起而抗伊巴丹（1877年）起：奥吉吉戈贡，基里吉战争，奥东东一世与停贡于贝宁，阿罗索耶，至英国施权（1893年）止。')],
    ratings={}, source=AK_SRC, reason_en='S297 C026 tested, passed (W12): the Akure Kingdom (D2 a: 1678–1854 and 1877–1893)')
KET = d.add_polity(
    fields=dict(name_en='Kingdom of Ketu', name_zh='凯图王国', region_id='reg.west_africa', present_day_codes='BEN;NGA', founder_en='Ajibolu',
                founder_zh='阿吉博卢', evidence_tier='B', enwiki='Kétou', wikidata=''),
    spans=[dict(start=1795, end=1886, start_precision=EX, end_precision=EX, certainty=PR, source=KE_SRC,
                note_en=TAG[0] + 'The western Yoruba kingdom of the Alaketu at Ketu (S297 C026 tested; W12), founded by tradition by Ede, a grandson of Oduduwa; the '
                'Gbe peoples trace their origins to Ketu (enwiki "Kétou"). Counted from Ajibolu (1795), the first Alaketu of WorldStatesmen\'s dated list (enwiki '
                'has no list; the rows stay `probable`). Ketu lay between Oyo and Dahomey and was raided by Dahomey after Oyo\'s fall. Ends with Dahomey\'s '
                'conquest and destruction of Ketu (1886); the French restored it under their protectorate (1893), not counted (R3 a). Traditional (nominal) '
                'start: 1500 (WorldStatesmen: "c.1500 Yoruba state moved its capital to Ketu"). Evidence tier B (I4 v1.24): first contemporary record Dahomean '
                'and European reports of the 19th century, after the midpoint (1840).',
                note_zh=TAG[1] + '凯图阿拉凯图之西部约鲁巴王国（S297 C026检验；W12），依传说由奥杜杜瓦之孙埃德所建；格贝诸民族溯源于凯图（英文维基《凯图》）。自阿吉博卢（1795年）起算，为'
                'WorldStatesmen纪年王表之首位阿拉凯图（英文维基无王表；诸行列为`可能`）。凯图介于奥约与达荷美之间，奥约衰后屡遭达荷美劫掠。达荷美征服并毁凯图（1886年）而止；法国于其保护下'
                '复立之（1893年），不计（R3 a）。传统（名义）起始：1500年（WorldStatesmen：“约1500年约鲁巴国迁都凯图”）。证据等级B（I4 v1.24）：最早同时代记载为19世纪达荷美与欧洲之报告，'
                '在中点（1840年）之后。')],
    phases=[P(1795, 1853, 'Ajibolu and Adebiya', '阿吉博卢与阿德比亚',
              'From Ajibolu (1795): Ketu between Oyo and Dahomey, Adebiya\'s long reign, until Adegbede (1853).',
              '自阿吉博卢（1795年）起：介于奥约与达荷美之间之凯图，阿德比亚之长期在位，至阿德格贝德（1853年）止。'),
            P(1853, 1886, 'Adegbede to the Dahomean conquest', '自阿德格贝德至达荷美征服',
              'From Adegbede (1853): Dahomey\'s raids, Adiro and Osun Ojeku, the regency of Agidigbo Hungbo, until Dahomey destroyed Ketu (1886).',
              '自阿德格贝德（1853年）起：达荷美之劫掠，阿迪罗与奥松·奥杰库，阿吉迪格博·洪博之摄政，至达荷美毁凯图（1886年）止。')],
    ratings={}, source=KE_SRC, reason_en='S297 C026 tested, passed (W12): the Kingdom of Ketu (1795–1886)')
NEW = (IFK, IJB, ILE, OND, OWO, AKU, KET)
for p_ in NEW:
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
ALL = NEW
for k_, v_ in dict(IJB=IJ_SRC, ILE=IL_SRC, OND=ON_SRC, OWO=OW_SRC, AKU=AK_SRC, KET=KE_SRC).items():
    SRC[globals()[k_]] = v_

# relations
d.add_relation(AKU, BEN, 'vassal_of', start='1818', end='1882', certainty=DI, source=';'.join((W, YB, YIN)),
               note_en='Tribute after Benin\'s capture of Akure (1818); Benin backed Osupa I (1834); Odundun I (1882–1890) broke the tribute (enwiki "Akure Kingdom")',
               note_zh='贝宁攻占阿库雷（1818年）后纳贡；贝宁扶立奥苏帕一世（1834年）；奥东东一世（1882—1890年）停贡（英文维基《阿库雷王国》）')

# ------------------------------------------------------------------ 4. RULERS: rows added (a source on every row)
N_ADD = 0
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', acting=F, src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def rows(pid_, data, title, src=None):
    """data: (name_en, name_zh, start, end, sp, ep, cert, note_en, note_zh[, role, acting, extra])"""
    for x in data:
        en, zh, s, e, sp, ep, cert, nen, nzh = x[:9]
        role = x[9] if len(x) > 9 else 'monarch'
        acting = x[10] if len(x) > 10 else F
        extra = x[11] if len(x) > 11 else {}
        add(pid_, en, zh, s, e, cert, nen, nzh, extra.pop('title_id', title), sp=sp, ep=ep, role=role, acting=acting, src=src, **extra)
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'
EW, EWZ = 'enwiki', '英文维基'

# --- Ife (D1 a): enwiki "List of rulers of Ife" (dates from Akinmoyero) = WorldStatesmen "Ile Ife" (Ooni Ife); Degbin (1849–1878) in the span note
rows(IFK, [
    ('Akinmoyero', '阿金莫耶罗', 1780, 1800, CI, CI, PR, f'{EW}: "1770−1800 Akínmóyèró"; {WW} "1780 – 1800 Odunle Akinmoyero", after Ojigidiri (".... – c.1780")',
     f'{EWZ}：“1770—1800年 阿金莫耶罗”；{WWZ}作“1780—1800年 奥敦莱·阿金莫耶罗”，继奥吉吉迪里（“…—约1780年”）', 'monarch', F, dict(alt_name_en='Odunle', alt_name_zh='奥敦莱')),
    ('Gbanlare', '格班拉雷', 1800, 1823, CI, CI, PR, f'{EW}: "1800−1823 Gbániárè", from Ilare ward; {WW} "1800 – 1823 Gbanlare"', f'{EWZ}：“1800—1823年 格巴尼阿雷”，出自伊拉雷区；{WWZ}作“1800—1823年 格班拉雷”'),
    ('Gbegbaje', '格贝格巴杰', 1823, 1835, CI, CI, PR, f'{EW}: "1823−1835 Gbégbáajé"; {WW} "1823 – 1835 Gbegbaje"', f'{EWZ}：“1823—1835年 格贝格巴阿杰”；{WWZ}作“1823—1835年 格贝格巴杰”'),
    ('Wunmonije', '文莫尼杰', 1835, 1839, CI, CI, PR, f'{EW}: "1835−1839 Wúnmọníjẹ̀", a descendant of Lafogido; {WW} "1835 – 1839 Winmolaje"', f'{EWZ}：“1835—1839年 文莫尼杰”，拉福吉多之后；{WWZ}作“1835—1839年 温莫拉杰”',
     'monarch', F, dict(alt_name_en='Winmolaje', alt_name_zh='温莫拉杰')),
    ('Adegunle Abeweela', '阿德贡莱·阿贝韦埃拉', 1839, 1849, CI, EX, PR, f'{EW}: "1839−1849", died at about 35; settled the Oyo refugees at Modakeke (1845, enwiki "Modakeke"); {WW} "1839 – 1849"',
     f'{EWZ}：“1839—1849年”，约35岁卒；安置奥约难民于莫达克克（1845年，英文维基《莫达克克》）；{WWZ}作“1839—1849年”')], 'title.ooni')

# --- Ijebu (D3 a): enwiki "Awujale" § Revised Chronology (Oduwobi 2017, after Adebonojo 1947); WorldStatesmen "Ijebu (Ijebu-Ode)" from 1692
#     (about 20 years earlier in the 18th century); the regency of 1883–1886 (unnamed) not entered
OD, ODZ = f'{EW} (Oduwobi 2017)', f'{EWZ}（奥杜沃比2017年）'
def ijw(w, wz):
    return (f'; {WW} "{w}"' if w else f'; not in {WW} (from 1692)'), (f'；{WWZ}作“{wz}”' if wz else f'；{WWZ}未载（始于1692年）')
IJ = [  # name, zh, s, e, WS en, WS zh, extra note en, zh
    ('Obanta', '奥班塔', 1450, 1465, '', '', 'founder, also Ogborogan of Ile-Ife', '开国者，即伊莱-伊费之奥格博罗甘'),
    ('Obaguru', '奥巴古鲁', 1465, 1475, '', '', '', ''), ('Munigbuwa', '穆尼格布瓦', 1475, 1480, '', '', '', ''),
    ('Obanla', '奥班拉', 1480, 1490, '', '', 'only in list D', '仅见于D表'), ('Obaloja', '奥巴洛贾', 1490, 1502, '', '', '', ''),
    ('Obalofin', '奥巴洛芬', 1502, 1516, '', '', 'the reign of Pacheco Pereira\'s "Agusale" (c. 1505)', '帕切科·佩雷拉所记“阿古萨莱”（约1505年）之在位期'),
    ('Apasa', '阿帕萨', 1516, 1528, '', '', '', ''), ('Obaganju', '奥巴甘朱', 1528, 1536, '', '', '', ''), ('Tewogboye', '特沃格博耶', 1536, 1540, '', '', '', ''),
    ('Obaruwa', '奥巴鲁瓦', 1540, 1549, '', '', 'the tenth king on every list, a warrior who set up the dynasties of Ode and Makun at Remo', '诸表皆列为第十王，于雷莫立奥德与马昆两王系之武王'),
    ('Ofiran', '奥菲兰', 1549, 1552, '', '', '', ''),
    ('Lapengbuwa', '拉彭格布瓦', 1552, 1557, '', '', 'his accession the first break in the cycle of branches', '其即位为诸支轮替之首度中断'),
    ('Otutubiosun', '奥图图比奥松', 1557, 1560, '', '', 'his brother Ajuwakale usurped the throne', '其弟阿朱瓦卡莱篡位'),
    ('Ajuwakale', '阿朱瓦卡莱', 1560, 1572, '', '', '', ''), ('Gbadisa', '格巴迪萨', 1572, 1581, '', '', '', ''), ('Obajewo', '奥巴杰沃', 1581, 1596, '', '', '', ''),
    ('Elewu Ileke', '埃莱武·伊莱克', 1596, 1610, '', '', '', ''), ('Olumodan', '奥卢莫丹', 1610, 1640, '', '', 'brother of Mase', '马塞之兄'),
    ('Mase', '马塞', 1640, 1645, '', '', '', ''), ('Olutoyese', '奥卢托耶塞', 1645, 1655, '', '', '', ''), ('Mola', '莫拉', 1655, 1662, '', '', 'also Omila; only in list D', '亦称奥米拉；仅见于D表'),
    ('Ajana', '阿贾纳', 1662, 1664, '', '', '', ''), ('Ore-Yeye', '奥雷-耶耶', 1664, 1674, '', '', 'a woman', '女性'), ('Agunwaja', '阿贡瓦贾', 1674, 1680, '', '', '', ''),
    ('Jadiara', '贾迪阿拉', 1680, 1695, '', '', '', ''), ('Sapoku', '萨波库', 1695, 1707, '', '', '', ''), ('Folajoye', '福拉乔耶', 1707, 1712, '', '', '', ''),
    ('Mekun', '梅昆', 1712, 1722, '1692 – 1702 Mekun', '1692—1702年 梅昆', '', ''),
    ('Gbodogi', '格博多吉', 1722, 1730, '1702 – 1710 Gbodogi', '1702—1710年 格博多吉', '', ''),
    ('Ojigi Moyegeso', '奥吉吉·莫耶格索', 1730, 1745, '1710 – 1730 Ojigi Amoyegeso', '1710—1730年 奥吉吉·阿莫耶格索', '', ''),
    ('Boyejo', '博耶乔', 1745, 1745, '', '', 'refused to be properly installed and died shortly after his accession; not in list D', '拒行正式即位礼，即位后不久卒；D表未载'),
    ('Oniyewe', '奥尼耶韦', 1745, 1750, '1730 Obaliyewe Arojofaye', '1730年 奥巴利耶韦·阿罗乔法耶', '', ''),
    ('Olope Oluyoruwa', '奥洛佩·奥卢约鲁瓦', 1750, 1755, '1730 – 1735 Moyegeso Olope', '1730—1735年 莫耶格索·奥洛佩', '', ''),
    ('Ayora', '阿约拉', 1755, 1765, '1735 – 1745 Ojora', '1735—1745年 奥乔拉', '', ''),
    ('Fesojoye', '费索乔耶', 1765, 1769, '1745 – 1749 Fesojoye', '1745—1749年 费索乔耶', '', ''),
    ('Ore-Geje', '奥雷-格杰', 1769, 1770, '1749 – 1750 Geje (f)', '1749—1750年 格杰（女）', 'a woman', '女性'),
    ('Sapenuwa Rubakoye', '萨佩努瓦·鲁巴科耶', 1770, 1775, '1750 – 1755 Saponuwa Rubakoya', '1750—1755年 萨波努瓦·鲁巴科亚', '', ''),
    ('Orodudujoye', '奥罗杜杜乔耶', 1775, 1778, '1755 – 1758 Orodudujoye', '1755—1758年 奥罗杜杜乔耶', '', '')]
for i_, (en, zh, s, e, ws, wsz, xen, xzh) in enumerate(IJ, 1):
    w_en, w_zh = ijw(ws, wsz)
    rows(IJB, [(en, zh, s, e, CI, CI, DI, f'{OD}: no. {i_}, "{s}–{e}"' + (f', {xen}' if xen else '') + f'; the lists agree on the succession only from Tewogbuwa{w_en}',
                f'{ODZ}：第{i_}位，“{s}—{e}年”' + (f'，{xzh}' if xzh else '') + f'；诸表仅自特沃格布瓦起继承一致{w_zh}')], 'title.awujale')
rows(IJB, [
    ('Tewogbuwa', '特沃格布瓦', 1778, 1780, CI, CI, PR, f'{OD}: no. 39, "1778–1780", from whom all lists agree; {WW} "1758 – 1760"', f'{ODZ}：第39位，“1778—1780年”，自此诸表一致；{WWZ}作“1758—1760年”'),
    ('Gbelegbuwa I', '格贝莱格布瓦一世', 1780, 1790, CI, CI, PR, f'{OD}: "1780–1790" (Payne 1893 "c. 1760"); {WW} "1760 – 1790"', f'{ODZ}：“1780—1790年”（佩恩1893年作“约1760年”）；{WWZ}作“1760—1790年”'),
    ('Fusengbuwa', '富森格布瓦', 1790, 1820, CI, CI, PR, f'{OD}: "1790–1820"; {WW} "1790 – 1820"', f'{ODZ}：“1790—1820年”；{WWZ}作“1790—1820年”'),
    ('Setejoye', '塞特乔耶', 1820, 1821, CI, CI, PR, f'{OD}: "1820–1821"; {WW} "1820 – 1821"', f'{ODZ}：“1820—1821年”；{WWZ}作“1820—1821年”'),
    ('Anikilaya', '阿尼基拉亚', 1821, 1854, CI, CI, PR, f'{OD}: "1821–1854"; {WW} "1821 – 1850 Fugbajoye Anikilaya Aboogunsa"', f'{ODZ}：“1821—1854年”；{WWZ}作“1821—1850年 富格巴乔耶·阿尼基拉亚·阿博贡萨”',
     'monarch', F, dict(alt_name_en='Fugbajoye Anikilaya', alt_name_zh='富格巴乔耶·阿尼基拉亚')),
    ('Fidipote', '菲迪波特', 1854, 1885, CI, CI, PR, f'{OD}: "1854–1885" (list D 1850, Payne c. 1852); {WW} "1850 – 1883 Ademuyewo Afioipotemole (d. 1885)", then a regency 1883–1886',
     f'{ODZ}：“1854—1885年”（D表1850年，佩恩约1852年）；{WWZ}作“1850—1883年 阿德穆耶沃·阿菲奥波特莫莱（卒于1885年）”，其后1883—1886年摄政', 'monarch', F,
     dict(alt_name_en='Ademuyewo', alt_name_zh='阿德穆耶沃')),
    ('Tunwase', '通瓦塞', 1886, 1892, EX, EX, PR, f'{OD}: "1886–1895"; {WW} "1886 – 1895 Adesinbo Tunwase"; entered to the British conquest (May 1892), reigning on under British rule',
     f'{ODZ}：“1886—1895年”；{WWZ}作“1886—1895年 阿德辛博·通瓦塞”；录至英国征服（1892年5月），此后在英国治下仍在位', 'monarch', F, dict(alt_name_en='Adesinbo Tunwase', alt_name_zh='阿德辛博·通瓦塞'))],
    'title.awujale')

# --- Ilesa (D2 a): WorldStatesmen "Ilesa" (Owa) for the rows; enwiki "Ilesa" and "Ijesha" (tables) in each note; the rulers of the gap
#     1870–1877 (Oweweniye, 1871–1875) not entered (§3.3a); Ariyasunle's regencies (1839, 1853) without a length, in the notes
rows(ILE, [
    ('Bilaro', '比拉罗', 1681, 1690, EX, EX, PR, f'{EW} "Ilesa" and "Ijesha": "1681–1690"; {WW} "1681 – 1690 Bilaro"', f'{EWZ}《伊莱沙》与《伊杰沙》：“1681—1690年”；{WWZ}作“1681—1690年 比拉罗”'),
    ('Bilayiarere', '比拉伊阿雷雷', 1691, 1692, EX, EX, DI, f'{WW} "1691 – 1692 Bilayiarere"; {EW} "Ilesa": "Owa Obokun Waji (female) 1691–1692" (a Bilayi-Arere is dated 1588–1590)',
     f'{WWZ}作“1691—1692年 比拉伊阿雷雷”；{EWZ}《伊莱沙》：“女奥瓦瓦吉1691—1692年”（另一比拉伊-阿雷雷系于1588—1590年）'),
    ('Waiye', '瓦伊耶', 1692, 1693, EX, EX, DI, f'{EW} "Ilesa": "Owa Obokun Waiye (female) 1692–1693"; {WW} "1692 – 1713 ...." (unnamed)', f'{EWZ}《伊莱沙》：“女奥瓦瓦伊耶1692—1693年”；{WWZ}作“1692—1713年 ……”（无名）'),
    ('Waiyero', '瓦伊耶罗', 1698, 1712, EX, EX, DI, f'{EW} "Ilesa": "Owa Obokun Waiyero (female) 1698–1712"; {WW} "1692 – 1713 ...." (unnamed)', f'{EWZ}《伊莱沙》：“女奥瓦瓦伊耶罗1698—1712年”；{WWZ}作“1692—1713年 ……”（无名）'),
    ('Bilagbayo', '比拉格巴约', 1713, 1734, EX, EX, PR, f'{WW} "1713 – 1734"; {EW} "1713–1733"', f'{WWZ}作“1713—1734年”；{EWZ}作“1713—1733年”'),
    ('Yeyeori', '耶耶奥里', 1734, 1749, EX, EX, DI, f'{WW} "1734 – 1749 Yeyeori", then "Ori Abejoye" undated; {EW} "Ilesa": "Ori-Abejoyo (female) 1734–1749", one person',
     f'{WWZ}作“1734—1749年 耶耶奥里”，其后“奥里·阿贝乔耶”无年代；{EWZ}《伊莱沙》：“女奥里-阿贝乔约1734—1749年”，视为一人', 'monarch', F, dict(alt_name_en='Ori Abejoye', alt_name_zh='奥里·阿贝乔耶')),
    ('Bilajagodo', '比拉贾戈多', 1749, 1771, EX, EX, PR, f'{EW}: "1749–1771", "Arijelesin"; {WW} "17.. – 17.." (undated)', f'{EWZ}：“1749—1771年”，“阿里杰莱辛”；{WWZ}作“17..—17..年”（无年代）'),
    ('Bilatutu', '比拉图图', 1772, 1776, EX, EX, PR, f'{EW} and {WW}: "1772 – 1776", "Otutu bi Osin"', f'{EWZ}与{WWZ}：“1772—1776年”，“奥图图·比·奥辛”'),
    ('Bilasa', '比拉萨', 1776, 1788, EX, EX, PR, f'{EW} and {WW}: "1776 – 1788", "Asa abodofunfun"', f'{EWZ}与{WWZ}：“1776—1788年”，“阿萨·阿博多丰丰”'),
    ('Akesan', '阿克桑', 1788, 1795, EX, EX, PR, f'{WW} "1788 – 1795"; {EW} "1789–1795"', f'{WWZ}作“1788—1795年”；{EWZ}作“1789—1795年”'),
    ('Bilajara', '比拉贾拉', 1796, 1807, CI, EX, DI, f'{WW} ".... – 1807"; {EW} "1796–1803"', f'{WWZ}作“…—1807年”；{EWZ}作“1796—1803年”'),
    ('Ogbagba', '奥格巴格巴', 1807, 1813, EX, EX, DI, f'{WW} "1807 – 1813"; not in {EW}\'s tables (which have Odundun 1804–1814)', f'{WWZ}作“1807—1813年”；{EWZ}诸表未载（列奥东东1804—1814年）'),
    ('Obara', '奥巴拉', 1813, 1828, EX, EX, DI, f'{WW} "1813 – 1828 Obara \\"Bilajila\\""; {EW} "1814–1832"', f'{WWZ}作“1813—1828年 奥巴拉‘比拉吉拉’”；{EWZ}作“1814—1832年”', 'monarch', F,
     dict(alt_name_en='Bilajila', alt_name_zh='比拉吉拉')),
    ('Odundun', '奥东东', 1828, 1833, EX, EX, DI, f'{WW} "1828 – 1833"; {EW} "1804–1814" (before Obara)', f'{WWZ}作“1828—1833年”；{EWZ}作“1804—1814年”（在奥巴拉之前）'),
    ('Gbegbaaje', '格贝格巴阿杰', 1833, 1839, EX, EX, DI, f'{WW} "1833 – 1839"; {EW} "1832–1846"', f'{WWZ}作“1833—1839年”；{EWZ}作“1832—1846年”'),
    ('Ofokutu', '奥福库图', 1839, 1853, EX, EX, DI, f'{WW} "1839 – 1853", after and before a regency of Ariyasunle (1839, 1853); {EW} "1846–1858"', f'{WWZ}作“1839—1853年”，前后各有阿里亚孙莱之摄政（1839、1853年）；{EWZ}作“1846—1858年”'),
    ('Ponlose', '蓬洛塞', 1853, 1867, EX, EX, DI, f'{WW} "1853 – 1867"; {EW} "Aponlese 1858–1867"', f'{WWZ}作“1853—1867年”；{EWZ}作“阿蓬莱塞1858—1867年”', 'monarch', F, dict(alt_name_en='Aponlese', alt_name_zh='阿蓬莱塞')),
    ('Alobe', '阿洛贝', 1867, 1869, EX, EX, PR, f'{WW} "1867 – 1869"; {EW} "1867–1868"', f'{WWZ}作“1867—1869年”；{EWZ}作“1867—1868年”'),
    ('Agunlejika I', '阿贡莱吉卡一世', 1869, 1870, EX, EX, PR, f'{WW} "1869 – 4 Jun 1870", the throne vacant after him (Ibadan\'s capture of Ilesa); {EW} "1868–1869"',
     f'{WWZ}作“1869—1870年6月4日”，其后王位空缺（伊巴丹攻占伊莱沙）；{EWZ}作“1868—1869年”'),
    ('Agunloye', '阿贡洛耶', 1877, 1892, EX, EX, PR, f'{WW} "1875 – Sep 1892 Adimula Agunloye-bi-Oyinbo \\"Bepolonun\\"", entered from the end of the dependency gap (1877); {EW} "1875–1893"',
     f'{WWZ}作“1875—1892年9月 阿迪穆拉·阿贡洛耶-比-奥因博‘贝波洛农’”，自依附中断终止（1877年）录入；{EWZ}作“1875—1893年”', 'monarch', F,
     dict(alt_name_en='Adimula Agunloye-bi-Oyinbo', alt_name_zh='阿迪穆拉·阿贡洛耶-比-奥因博')),
    ('Alowolodu', '阿洛沃洛杜', 1893, 1893, EX, CI, PR, f'{WW} "Mar 1893 – Nov 1894"; {EW} "Mar 1893 – Nov 1894" ("Ilesa"), "1894–1895" ("Ijesha"); entered to the span end (1893)',
     f'{WWZ}作“1893年3月—1894年11月”；{EWZ}《伊莱沙》同，《伊杰沙》作“1894—1895年”；录至时段终止（1893年）')], 'title.owa_obokun')

# --- Ondo: WorldStatesmen "Ondo" (Osemawe); enwiki "Ondo Kingdom" has no list (rows `probable`)
OW_ = lambda y: (f'{WW} "{y}"; no list in {EW} ("Ondo Kingdom": the Osemawe of 2008 the 44th)', f'{WWZ}作“{y}”；{EWZ}无王表（《翁多王国》：2008年之奥塞马韦为第44位）')
for en, zh, s, e, sp, ep, cert, ws, extra in [
        ('Liyen', '利延', 1685, 1702, EX, EX, PR, '1685 – 1702', {}), ('Bajumu', '巴朱穆', 1702, 1711, EX, EX, PR, '1702 – 1711', {}),
        ('Olu-Okun Aperuwa', '奥卢-奥昆·阿佩鲁瓦', 1711, 1716, EX, EX, PR, '1711 – 1716', {}), ('Gbedegbede', '格贝德格贝德', 1716, 1717, EX, EX, PR, '1716 – 1717', {}),
        ('Lamele', '拉梅莱', 1717, 1731, EX, EX, PR, '1717 – 1731, d. 1731', {}), ('Iganmunde', '伊甘蒙德', 1731, 1748, EX, EX, PR, '1731 – 1748, d. 1748', {}),
        ('Aganmude', '阿甘穆德', 1748, 1759, EX, EX, PR, '1748 – 1759, d. 1759', {}), ('Jogunde', '乔贡德', 1759, 1777, EX, EX, PR, '1759 – 1777, d. 1777', {}),
        ('Terere', '特雷雷', 1777, 1786, EX, EX, PR, '1777 – 1786, d. 1786', {}), ('Ajisowo', '阿吉索沃', 1786, 1802, EX, EX, PR, '1786 – 1802, d. 1802', {}),
        ('Arobiere', '阿罗比埃雷', 1802, 1811, EX, EX, PR, '1802 – 1811, d. 1811', {}), ('Iyanlola', '伊扬洛拉', 1811, 1814, EX, EX, PR, '1811 – 1814, d. 1814', {}),
        ('Odunola', '奥杜诺拉', 1814, 1817, EX, EX, PR, '1814 – 1817', {}),
        ('Jilu', '吉卢', 1817, 1823, EX, CI, DI, '1817 – 1826, d. 1826', {}),
        ('Olowolakun', '奥洛沃拉昆', 1823, 1833, EX, EX, PR, '1823 – 1833', {}), ('Jilalu', '吉拉卢', 1833, 1844, EX, EX, PR, '1833 – 1844', {}),
        ('Jisomosun I', '吉索莫松一世', 1844, 1853, EX, EX, PR, '1844 – 1853', {}),
        ('Odundun', '奥东东', 1853, 1861, EX, EX, PR, '1853 – 1861 Odundun a s\'ode d\'ero Afunbiiye', {}),
        ('Arilekolasi', '阿里莱科拉西', 1861, 1866, EX, EX, PR, '1861 – 1866', {}), ('Totemolejoye', '托特莫莱乔耶', 1866, 1870, EX, EX, PR, '1866 – 1870', {}),
        ('Osungbedelola I', '奥松格贝德洛拉一世', 1870, 1873, EX, EX, PR, '1870 – 1873', {}), ('Ayibikitiwodi', '阿伊比基提沃迪', 1873, 1876, EX, EX, PR, '1873 – 1876', {}),
        ('Afaidunjoye', '阿法伊敦乔耶', 1876, 1881, EX, EX, PR, '1876 – 1881', {}),
        ('Ojikutupekun', '奥吉库图佩昆', 1881, 1894, EX, EX, PR, '1881 – 1894 Ojikutupekun Jimekun', dict(alt_name_en='Jimekun', alt_name_zh='吉梅昆')),
        ('Ajiboro Jilo I', '阿吉博罗·吉洛一世', 1894, 1896, EX, EX, PR, '1894 – 1896', {}),
        ('Fidipote I', '菲迪波特一世', 1896, 1899, EX, EX, PR, '1896 – 1901 Dedeniunola Fidipote I', dict(alt_name_en='Dedeniunola', alt_name_zh='德德纽诺拉'))]:
    nen, nzh = OW_(ws)
    if en == 'Jilu':
        nen += '; his years overlap Olowolakun\'s (from 1823): ended here at his successor\'s accession'
        nzh += '；其年代与奥洛沃拉昆（1823年起）重叠：止于继任者即位'
    if en == 'Fidipote I':
        nen += '; entered to the protectorate (1899)'
        nzh += '；录至保护（1899年）'
    add(OND, en, zh, s, e, cert, nen, nzh, 'title.osemawe', sp=sp, ep=ep, **extra)

# --- Owo: WorldStatesmen "Owo" (Oba, Olowo) and enwiki "Olowo of Owo" (agreeing to 1833); 1870–1889 disputed; Aralepo Olubila (1889, enwiki only, months) in a note
rows(OWO, [
    ('Ajagbusi Ekun', '阿贾格布西·埃昆', 1719, 1760, EX, EX, PR, f'{WW} "1719 – 1760"; {EW} "Olowo Ajagbusiekon (1719–1760)"', f'{WWZ}作“1719—1760年”；{EWZ}作“奥洛沃阿贾格布西埃孔（1719—1760年）”'),
    ('Ajaka', '阿贾卡', 1760, 1781, EX, EX, PR, f'{WW} and {EW}: "1760 – 1781"', f'{WWZ}与{EWZ}：“1760—1781年”'),
    ('Elewuokun', '埃莱武奥昆', 1781, 1833, EX, EX, PR, f'{WW} "1781 – 1833 Adedipe Elewuokun"; {EW} "1781–1833", the ancestor of the ruling princes', f'{WWZ}作“1781—1833年 阿德迪佩·埃莱武奥昆”；{EWZ}作“1781—1833年”，后世王子之祖',
     'monarch', F, dict(alt_name_en='Adedipe', alt_name_zh='阿德迪佩')),
    ('Aghagunghaiye', '阿加贡海耶', 1833, 1870, EX, EX, DI, f'{WW} "1833 – 1870"; {EW} "Olowo Aghagunghaye & Sons (1833–1876)"', f'{WWZ}作“1833—1870年”；{EWZ}作“奥洛沃阿加贡海耶及诸子（1833—1876年）”'),
    ('Adara', '阿达拉', 1870, 1870, EX, EX, DI, f'{WW} "1870 Adara (1st time?)"; not in {EW} before 1876', f'{WWZ}作“1870年 阿达拉（第一次？）”；{EWZ}1876年前未载'),
    ('Aladetohun', '阿拉德托洪', 1870, 1876, EX, EX, DI, f'{WW} "1807 [read 1870] – 1876"; {EW} "Aladetoun (1880–1889)", after Adaraloye', f'{WWZ}作“1807［当为1870］—1876年”；{EWZ}作“阿拉德通（1880—1889年）”，在阿达拉洛耶之后'),
    ('Adara', '阿达拉', 1876, 1889, EX, EX, DI, f'{WW} "1876 – 1889 Adara (2nd time?)"; {EW} "Adaraloye (1876–1880)"; then Aralepo Olubila (1889, enwiki only)', f'{WWZ}作“1876—1889年 阿达拉（第二次？）”；{EWZ}作“阿达拉洛耶（1876—1880年）”；其后阿拉莱波·奥卢比拉（1889年，仅英文维基）',
     'monarch', F, dict(alt_name_en='Adaraloye', alt_name_zh='阿达拉洛耶')),
    ('Atanleye I', '阿坦莱耶一世', 1889, 1893, EX, CI, PR, f'{WW} "1889 – 1902 Atanleye I (d. 1902)"; {EW} "Atanneye I (1889–1902)"; entered to British rule (1893)', f'{WWZ}作“1889—1902年 阿坦莱耶一世（卒于1902年）”；{EWZ}作“阿坦内耶一世（1889—1902年）”；录至英国统治（1893年）')],
    'title.olowo')

# --- Akure (D2 a): enwiki "Akure Kingdom" § List = WorldStatesmen "Akure" (Deji); Ojijigogun in two rows across the gap 1854–1877
AW = lambda: (f'{EW} = {WW}', f'{EWZ}与{WWZ}同')
rows(AKU, [
    ('Amayabekun', '阿马亚贝昆', 1678, 1705, EX, EX, PR, f'{EW} and {WW}: "1678 – 1705", the 25th Deji (Adelakun), who let vassal towns break away', f'{EWZ}与{WWZ}：“1678—1705年”，第25位德吉（阿德拉昆），任诸附庸城镇离去',
     'monarch', F, dict(alt_name_en='Adelakun', alt_name_zh='阿德拉昆')),
    ('Eyemoin', '埃耶莫因', 1705, 1735, EX, EX, PR, f'{EW} and {WW}: "1705 – 1735", the second female Deji', f'{EWZ}与{WWZ}：“1705—1735年”，第二位女德吉'),
    ('Orudu', '奥鲁杜', 1735, 1748, EX, EX, PR, f'{EW} and {WW}: "1735 – 1748"; abdicated, the first to do so', f'{EWZ}与{WWZ}：“1735—1748年”；退位，为首例'),
    ('Ogoro', '奥戈罗', 1748, 1768, EX, EX, PR, f'{EW}: "1748–1768 Ògóró", regained the vassal towns; {WW} "1748 – 1768 Odoro"', f'{EWZ}：“1748—1768年 奥戈罗”，收复诸附庸城镇；{WWZ}作“1748—1768年 奥多罗”', 'monarch', F,
     dict(alt_name_en='Odoro', alt_name_zh='奥多罗')),
    ('Arakale', '阿拉卡莱', 1768, 1818, EX, EX, PR, f'{EW} and {WW}: "1768 – 1818"; executed in the Akure–Benin War', f'{EWZ}与{WWZ}：“1768—1818年”；死于阿库雷—贝宁战争'),
    ('Ogunlegboju', '奥贡莱格博朱', 1819, 1823, EX, EX, PR, f'{EW} and {WW}: "1819 – 1823", the first Deji after Benin\'s conquest', f'{EWZ}与{WWZ}：“1819—1823年”，贝宁征服后之首位德吉'),
    ('Ausi', '奥西', 1823, 1828, EX, EX, PR, f'{EW} and {WW}: "1823 – 1828", reigned on Oke-Oge', f'{EWZ}与{WWZ}：“1823—1828年”，于奥克-奥格在位'),
    ('Ajalaga', '阿贾拉加', 1828, 1832, EX, EX, PR, f'{EW} and {WW}: "1828 – 1832"', f'{EWZ}与{WWZ}：“1828—1832年”'),
    ('Osuan', '奥苏安', 1832, 1834, EX, EX, DI, f'{EW} and {WW}: "1832 – 1834"; killed or a suicide when Benin chose Osupa', f'{EWZ}与{WWZ}：“1832—1834年”；贝宁择立奥苏帕时被杀或自尽'),
    ('Osupa I', '奥苏帕一世', 1834, 1846, EX, EX, PR, f'{EW}: "1834–1846", a son of Arakale, captured by Benin in 1818, reigned "with the support of Benin"; {WW} "1834 – 1846 Osupa I Adelabu"',
     f'{EWZ}：“1834—1846年”，阿拉卡莱之子，1818年为贝宁所俘，“得贝宁支持”在位；{WWZ}作“1834—1846年 奥苏帕一世·阿德拉布”', 'monarch', F, dict(alt_name_en='Adesoro', alt_name_zh='阿德索罗')),
    ('Agboyere', '阿格博耶雷', 1846, 1849, EX, EX, PR, f'{EW} and {WW}: "1846 – 1849"', f'{EWZ}与{WWZ}：“1846—1849年”'),
    ('Amorobiojo', '阿莫罗比奥乔', 1850, 1851, EX, EX, PR, f'{EW}: "1850–1851 Amọ́robíòjò (Eye Aro)", the third female Deji; {WW} "1850 – 1851 Eye Aro Amarop (f)"', f'{EWZ}：“1850—1851年 阿莫罗比奥乔（埃耶·阿罗）”，第三位女德吉；{WWZ}作“1850—1851年 埃耶·阿罗·阿马罗普（女）”',
     'monarch', F, dict(alt_name_en='Eye Aro', alt_name_zh='埃耶·阿罗')),
    ('Omoremiosun', '奥莫雷米奥松', 1851, 1852, EX, EX, PR, f'{EW} and {WW}: "1851 – 1852"', f'{EWZ}与{WWZ}：“1851—1852年”'),
    ('Ojijigogun', '奥吉吉戈贡', 1852, 1854, EX, CI, PR, f'{EW} and {WW}: "1852 – 1882"; this row to Ibadan\'s rule (1854), the next from 1877', f'{EWZ}与{WWZ}：“1852—1882年”；本行至伊巴丹统治（1854年），下行自1877年起'),
    ('Ojijigogun', '奥吉吉戈贡', 1877, 1882, EX, EX, PR, f'{EW} and {WW}: "1852 – 1882"; entered from the end of the dependency gap (1877); joined the Ekiti Parapo', f'{EWZ}与{WWZ}：“1852—1882年”；自依附中断终止（1877年）录入；加入埃基蒂联盟'),
    ('Odundun I', '奥东东一世', 1882, 1890, EX, EX, PR, f'{EW} and {WW}: "1882 – 1890", broke the tribute to Benin', f'{EWZ}与{WWZ}：“1882—1890年”，停止向贝宁纳贡'),
    ('Arosoye', '阿罗索耶', 1890, 1893, EX, CI, PR, f'{EW}: "1890 – 8 January 1897", the first Deji to meet Europeans; {WW} "1890 – 1897"; entered to the span end (1893)',
     f'{EWZ}：“1890—1897年1月8日”，首位接触欧洲人之德吉；{WWZ}作“1890—1897年”；录至时段终止（1893年）')], 'title.deji')

# --- Ketu: WorldStatesmen "Ketu" (Oba, Alaketu); enwiki "Kétou" has no list (rows `probable`)
KW = lambda y: (f'{WW} "{y}"; no list in {EW} ("Kétou")', f'{WWZ}作“{y}”；{EWZ}（《凯图》）无王表')
for en, zh, s, e, ws, role, title in [('Ajibolu', '阿吉博卢', 1795, 1816, '1795 – 1816, d. 1816', 'monarch', 'title.alaketu'),
                                      ('Adebiya', '阿德比亚', 1816, 1853, '1816 – 1853, d. 1853', 'monarch', 'title.alaketu'),
                                      ('Adegbede', '阿德格贝德', 1853, 1858, '1853 – Dec 1858, d. 1858', 'monarch', 'title.alaketu'),
                                      ('Adiro', '阿迪罗', 1858, 1867, 'Dec 1858 – 1867', 'monarch', 'title.alaketu'),
                                      ('Osun Ojeku', '奥松·奥杰库', 1867, 1883, '1867 – 1883, d. 1883', 'monarch', 'title.alaketu'),
                                      ('Agidigbo Hungbo', '阿吉迪格博·洪博', 1883, 1886, '1883 – 1886 Agidigbo Hungbo -Regent', 'regent', 'title.regent')]:
    nen, nzh = KW(ws)
    if role == 'regent':
        nen += '; regent to the Dahomean conquest (1886)'
        nzh += '；摄政至达荷美征服（1886年）'
    add(KET, en, zh, s, e, PR, nen, nzh, title, sp=EX, ep=EX, role=role)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
YOR = ('Yoruba religion (the orisa cults)', '约鲁巴宗教（奥里沙崇拜）')
GOV = {IFK: ('gov.mon.elective', 'An Ooni chosen by the kingmakers from the ruling houses in turn (as in the Ife Empire)', '由拥立者自诸王族轮流选立之奥尼（同伊费帝国）'),
       IJB: ('gov.mon', 'An Awujale chosen in turn from the royal branches, counterbalanced by the Osugbo council of titled freemen (enwiki)', '自诸王支轮流选立之阿乌贾莱，与有衔自由民之奥苏格博议会相制衡（英文维基）'),
       ILE: ('gov.mon', 'An Owa Obokun chosen in rotation from four royal houses, with the Odole and the chiefs (enwiki)', '自四王族轮流选立之奥瓦·奥博昆，与奥多莱及诸酋共治（英文维基）'),
       OND: ('gov.mon', 'An Osemawe chosen from the four houses, ruling through six high chiefs, with a women\'s council (enwiki)', '自四王族选立之奥塞马韦，经六位高级酋长施治，另有妇女议会（英文维基）'),
       OWO: ('gov.mon', 'An Olowo appointed by the kingmakers and installed by the Iloro chiefs, confirmed by the Oba of Benin (enwiki; Penn Museum)', '由拥立者推举、伊洛罗诸酋安立、贝宁奥巴确认之奥洛沃（英文维基；宾大博物馆）'),
       AKU: ('gov.mon', 'A Deji with six high chiefs (iwarefa); a princess regent between reigns (enwiki)', '与六位高级酋长（伊瓦雷法）共治之德吉；两王之间由公主摄政（英文维基）'),
       KET: ('gov.mon', 'An Alaketu of the royal houses of Ketu', '凯图诸王族之阿拉凯图')}
CAP = {IFK: ('place.ife', 'Ile-Ife', '伊莱-伊费'), IJB: ('place.ijebu_ode', 'Ijebu-Ode', '伊杰布-奥德'), ILE: ('place.ilesa', 'Ilesa', '伊莱沙'),
       OND: ('place.ondo', 'Ode Ondo (the court at Oke Opa 1865–1885)', '奥德翁多（宫廷1865—1885年驻奥克奥帕）'), OWO: ('place.owo', 'Owo', '奥沃'),
       AKU: ('place.akure', 'Akure (the court on Oke-Oge after 1818)', '阿库雷（1818年后宫廷避居奥克-奥格）'), KET: ('place.ketu', 'Ketu', '凯图')}
ETH = {IFK: ('the Ife Yoruba', '伊费约鲁巴人'), IJB: ('the Ijebu Yoruba', '伊杰布约鲁巴人'), ILE: ('the Ijesa Yoruba', '伊杰沙约鲁巴人'), OND: ('the Ondo Yoruba', '翁多约鲁巴人'),
       OWO: ('the Owo Yoruba', '奥沃约鲁巴人'), AKU: ('the Ekiti Yoruba of Akure, with the Benin-descended Ado-Akure', '阿库雷之埃基蒂约鲁巴人，另有贝宁裔阿多-阿库雷'), KET: ('the Ketu (Anago) Yoruba', '凯图（阿纳戈）约鲁巴人')}
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        s_, e_ = int(sp_['start']), int(sp_['end'])
        g_, gen, gzh = GOV[pid_]
        A(pid_, 'government_type', g_, '', s_, e_, gen, gzh, cert=DI if pid_ == IFK else PR)
        A(pid_, 'language', 'lang.yoruba', 'official', s_, e_, 'Yoruba' + (' (Ekiti dialect of Akure)' if pid_ == AKU else ''), '约鲁巴语' + ('（阿库雷之埃基蒂方言）' if pid_ == AKU else ''), cert=C)
        A(pid_, 'ethnic_group', 'eth.yoruba', 'ruling', s_, e_, *ETH[pid_], cert=C)
        A(pid_, 'religion', 'rel.yoruba_religion', 'official', s_, e_, *YOR, cert=C)
        cap, cen, czh = CAP[pid_]
        A(pid_, 'capital', cap, 'seat', s_, e_, cen, czh, cert=C)
A(IJB, 'religion', 'rel.islam', 'minor', 1850, 1892, 'Islam spreading among Ijebu traders in the 19th century', '19世纪伊斯兰在伊杰布商人中传播', cert=DI, primary=F)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (IFK, 'alternative', 'Ooni kingdom of Ile-Ife', '伊莱-伊费奥尼王国', 1780, 1849, 'The kingdom of the Ooni (enwiki "List of rulers of Ife")', '奥尼之王国（英文维基《伊费统治者列表》）'),
        (IJB, 'alternative', 'Geebu', '吉布', 1450, 1892, 'Also Jebu, Xabu (Portuguese records of 1508 and 1620, enwiki)', '亦作杰布、沙布（1508、1620年葡萄牙记载，英文维基）'),
        (IJB, 'alternative', 'Ijebuland', '伊杰布兰', 1450, 1892, 'The land of the Awujale', '阿乌贾莱之地'),
        (ILE, 'alternative', 'Ijesa', '伊杰沙', 1681, 1870, 'Also Ijesha, Ijeshaland (enwiki)', '亦作伊杰沙兰（英文维基）'),
        (ILE, 'alternative', 'Ijesa', '伊杰沙', 1877, 1893, 'Also Ijesha, Ijeshaland (enwiki)', '亦作伊杰沙兰（英文维基）'),
        (KET, 'alternative', 'Kétou', '凯图', 1795, 1886, 'The French spelling; also Ketou', '法文拼法；亦作Ketou')]:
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
FOR = ('the Yoruba forest kingdoms, about 15–25 per km²; no published figure', '约鲁巴林地诸王国，每平方公里约15—25人；无公开数字')
EKT = ('the Ekiti and Ijesa hills, about 15–20 per km²; no published figure', '埃基蒂与伊杰沙山地，每平方公里约15—20人；无公开数字')
MEAS = {
    IFK: [E(2.5, 1800, 'Ile-Ife and its towns to the Ijesa border', '伊莱-伊费及至伊杰沙边界之诸镇', 0.05, 1800, *FOR),
          E(3, 1840, 'Ife with the Modakeke settlers\' land to Alakowe', '含莫达克克移民之地、至阿拉科韦之伊费', 0.07, 1840, *FOR)],
    IJB: [E(5, 1500, 'Ijebu within Sungbo\'s Eredo', '松博之埃雷多以内之伊杰布', 0.1, 1500, *FOR),
          E(6, 1620, 'Ijebu with the Remo towns', '含雷莫诸镇之伊杰布', 0.12, 1620, *FOR),
          E(6.5, 1730, 'Ijebu and Remo', '伊杰布与雷莫', 0.15, 1730, *FOR),
          E(7, 1820, 'Ijebu with Remo and the lagoon towns', '含雷莫与潟湖诸镇之伊杰布', 0.18, 1820, *FOR),
          E(7, 1870, 'Ijebu between Lagos and Ibadan', '拉各斯与伊巴丹之间之伊杰布', 0.2, 1870, *FOR)],
    ILE: [E(4, 1710, 'Ilesa and the Ijesa towns', '伊莱沙及伊杰沙诸镇', 0.08, 1710, *EKT),
          E(4.5, 1770, 'Ijesaland', '伊杰沙兰', 0.09, 1770, *EKT),
          E(4.5, 1815, 'Ijesaland', '伊杰沙兰', 0.1, 1815, *EKT),
          E(4, 1855, 'Ijesaland at war with Ibadan', '与伊巴丹交战之伊杰沙兰', 0.09, 1855, *EKT),
          E(3.5, 1885, 'Ijesaland in the Ekiti Parapo, land lost in the wars (enwiki)', '埃基蒂联盟中之伊杰沙兰，战中失地（英文维基）', 0.08, 1885, *EKT)],
    OND: [E(2.5, 1710, 'the Ondo forest kingdom', '翁多林地王国', 0.04, 1710, *FOR),
          E(3, 1770, 'Ondo and its villages', '翁多及其村落', 0.05, 1770, *FOR),
          E(3, 1820, 'Ondo with the refugees of the wars', '含战乱难民之翁多', 0.06, 1820, *FOR),
          E(3, 1860, 'Ondo in the civil wars', '内战中之翁多', 0.06, 1860, *FOR),
          E(3.5, 1885, 'Ondo on the road to Lagos', '通拉各斯道上之翁多', 0.07, 1885, *FOR)],
    OWO: [E(2, 1750, 'Owo and its towns', '奥沃及其诸镇', 0.04, 1750, *FOR),
          E(2, 1810, 'Owo under Elewuokun', '埃莱武奥昆时之奥沃', 0.045, 1810, *FOR),
          E(2, 1860, 'Owo between Benin and the Yoruba', '介于贝宁与约鲁巴之间之奥沃', 0.05, 1860, *FOR)],
    AKU: [E(1.5, 1700, 'Akure after its vassal towns broke away', '诸附庸城镇离去后之阿库雷', 0.025, 1700, *EKT),
          E(2, 1790, 'Akure with Ipogun, Ilara, Iju, Itaogbolu and Igbara-Oke (enwiki)', '含伊波贡、伊拉拉、伊朱、伊塔奥格博卢与伊格巴拉-奥克之阿库雷（英文维基）', 0.035, 1790, *EKT),
          E(1.5, 1835, 'Akure under Benin\'s tribute', '向贝宁纳贡之阿库雷', 0.03, 1835, *EKT),
          E(1.5, 1885, 'Akure in the Ekiti Parapo', '埃基蒂联盟中之阿库雷', 0.03, 1885, *EKT)],
    KET: [E(2, 1820, 'Ketu and its villages', '凯图及其村落', 0.03, 1820, *FOR),
          E(2, 1870, 'Ketu under Dahomey\'s raids', '遭达荷美劫掠之凯图', 0.03, 1870, *FOR)]}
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
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=EX, end_precision=EX)
ev('Owu War', '奥武战争', 'evt.war', 1821, 1826, [(IJB, 'party', ''), (IFK, 'party', '')],
   'The armies of Ijebu and Ife attacked and devastated Owu Ipole (1821–1826); the Owu abandoned their fortified city and its neighbour Erunmu and fled towards Ibadan and later Abeokuta (enwiki "Owu Kingdom").',
   '伊杰布与伊费之军攻毁奥武伊波莱（1821—1826年）；奥武人弃其设防之城及邻城埃伦穆，逃往伊巴丹，后至阿贝奥库塔（英文维基《奥武王国》）。', X2(SRC[IJB], SRC[IFK]), **XEX)
ev('First fall of Ife', '伊费之第一次陷落', 'evt.siege', 1849, 1849, [(IFK, 'affected', EN_)],
   'The first fall of Ife in Ooni Degbin\'s reign (1849, enwiki "List of rulers of Ife"); Ife later counted among the kingdoms Ibadan administered through its ajele, and Ibadan imposed Ooni Orayegba (1878).',
   '奥尼德格宾在位时伊费第一次陷落（1849年，英文维基《伊费统治者列表》）；此后伊费为伊巴丹经其“阿杰莱”治理之诸国之一，伊巴丹并强立奥尼奥拉耶格巴（1878年）。', SRC[IFK], certainty=DI, **XEX)
ev('Akure–Benin War', '阿库雷—贝宁战争', 'evt.war', 1818, 1818, [(BEN, 'party', ''), (AKU, 'affected', PH_)],
   'After the Deji Arakale killed the Benin emissary Osague, Benin\'s army destroyed the palace and took Akure (1818); Arakale was executed, the Akure fled to Oke-Oge and paid tribute to the Oba (enwiki "Akure Kingdom", "Akure–Benin War").',
   '德吉阿拉卡莱杀贝宁使者奥萨圭后，贝宁军毁其宫、取阿库雷（1818年）；阿拉卡莱被处死，阿库雷人避居奥克-奥格并向奥巴纳贡（英文维基《阿库雷王国》《阿库雷—贝宁战争》）。', X2(SRC[AKU], LN4), **XEX)
ev('Ibadan rule over the Ekiti towns', '伊巴丹统治埃基蒂诸城', 'evt.annexation', 1854, 1854, [(IBA, 'party', ''), (AKU, 'affected', EN_)],
   'After 1854 Akure and the other Ekiti towns came under the rule of Ibadan (enwiki "Akure Kingdom"), administered by a babakekere at Ibadan through an ajele in each town, who collected tribute and levied men (enwiki "Kiriji War").',
   '1854年后阿库雷与其他埃基蒂城镇归伊巴丹统治（英文维基《阿库雷王国》），由伊巴丹之“巴巴凯凯雷”经驻各城之“阿杰莱”治理，征贡并征兵（英文维基《基里吉战争》）。', X2(SRC[AKU], YO9A), certainty=DI)
ev('Ibadan capture of Ilesa', '伊巴丹攻占伊莱沙', 'evt.invasion', 1870, 1870, [(IBA, 'party', ''), (ILE, 'affected', EN_)],
   'After the Ijesa had attacked Ibadan from the east during the Ijaye war, Ibadan captured Ilesa (1870), the high point of Ibadan power (OnWar after Akintoye); WorldStatesmen has the Owa\'s throne vacant from 4 June 1870.',
   '伊贾耶战争时伊杰沙自东攻伊巴丹，伊巴丹遂攻占伊莱沙（1870年），为伊巴丹势力之顶点（OnWar据阿金托耶）；WorldStatesmen载奥瓦之位自1870年6月4日空缺。', X2(SRC[ILE], YO9A), **XEX)
ev('Glover\'s peace between Ondo and Ife', '格洛弗促成翁多与伊费之和', 'evt.treaty', 1872, 1872, [(OND, 'party', '')],
   'John Hawley Glover, administrator of Lagos, negotiated peace between Ondo and Ife (1872), opening trade on the Ondo road to Lagos; missions followed in 1875 (enwiki "Ondo Kingdom").',
   '拉各斯行政长官约翰·霍利·格洛弗促成翁多与伊费议和（1872年），开通翁多道通往拉各斯之贸易；1875年传教继之（英文维基《翁多王国》）。', SRC[OND], **XEX)
ev('Ondo–Lagos agreement of 1889', '1889年翁多—拉各斯协定', 'evt.treaty', 1889, 1889, [(OND, 'party', '')],
   'By the agreement of 20 February 1889 with the governor of Lagos the Osemawe guaranteed free trade with the colony and the referral of disputes to an arbitrator appointed by the governor (enwiki "Ondo Kingdom").',
   '依1889年2月20日与拉各斯总督之协定，奥塞马韦保证与殖民地自由贸易，争端交总督所派之仲裁人裁决（英文维基《翁多王国》）。', SRC[OND], start_month='2', start_day='20', **XEX)
ev('Extension of the Lagos protectorate over Yorubaland', '拉各斯保护地扩及约鲁巴地区', 'evt.annexation', 1899, 1899, [(OND, 'affected', EN_)],
   'An order in council of 1899 extended the Lagos protectorate over Yoruba land, making Ondo formally subject to the British crown; Ekiti and Ilesa formed the north-eastern division (enwiki "Ondo Kingdom", "Akure Kingdom").',
   '1899年枢密院令将拉各斯保护地扩及约鲁巴地区，翁多正式臣属英王；埃基蒂与伊莱沙组成东北区（英文维基《翁多王国》《阿库雷王国》）。', X2(SRC[OND], SRC[AKU]), **XEX)
ev('Carter\'s expedition of 1893', '1893年卡特之远征', 'evt.annexation', 1893, 1893, [(ILE, 'affected', EN_), (AKU, 'affected', EN_), (OWO, 'affected', EN_)],
   'Governor Carter left Lagos on 3 January 1893 with Captain Bower and Hausa troops, signed the Egba treaty (18 January) and broke up the war camps; Bower as travelling commissioner held the Ekiti Parapo chiefs under British authority (1893–1894); Owo "came under British rule in 1893" (enwiki "Owo").',
   '卡特总督偕鲍尔上尉与豪萨部队于1893年1月3日离拉各斯，订埃格巴条约（1月18日）并解散诸战营；鲍尔以巡回专员将埃基蒂联盟诸酋置于英国权力之下（1893—1894年）；奥沃“1893年归英国统治”（英文维基《奥沃》）。',
   X2(SRC[ILE], SRC[AKU], SRC[OWO]), certainty=DI)
ev('British conquest of Ijebu', '英国征服伊杰布', 'evt.invasion', 1892, 1892, [(IJB, 'affected', EN_)],
   'Britain declared war on Ijebu over its barriers to trade; its troops, using the Maxim gun, defeated the Ijebu and took Ijebu-Ode (May 1892), burning the Osugbo hall; Ijebu became part of the protectorate (20 May 1892, WorldStatesmen).',
   '英国以伊杰布阻碍贸易为由宣战；英军以马克沁机枪击败伊杰布、攻取伊杰布-奥德（1892年5月），焚奥苏格博会堂；伊杰布并入保护地（1892年5月20日，WorldStatesmen）。', SRC[IJB], **XEX)
ev('Dahomean conquest of Ketu', '达荷美征服凯图', 'evt.invasion', 1886, 1886, [(DAH, 'party', ''), (KET, 'affected', EN_)],
   'Dahomey under Glele conquered and destroyed Ketu (1886); the French restored it under their protectorate in 1893 (enwiki "Kétou"; WorldStatesmen).',
   '格莱莱治下之达荷美征服并毁凯图（1886年）；法国于1893年在其保护下复立之（英文维基《凯图》；WorldStatesmen）。', X2(SRC[KET], 'enwiki_bight_g13b9a'), **XEX)
# the Kiriji War (E06643, S306): the Ijesa and Akure rose against Ibadan (the start of their second spans); Ijebu in the alliance
KIR = next(e['event_id'] for e in d.t['events'] if e['name_en'] == 'Kiriji War')
d.link_event(KIR, ILE, 'party', 'start', 'The Ijesa under Ogedengbe at the head of the Ekiti Parapo', '奥格登格贝率伊杰沙人统领埃基蒂联盟', source=SRC[ILE])
d.link_event(KIR, AKU, 'party', 'start', 'Akure joined the Ekiti Parapo (1877)', '阿库雷加入埃基蒂联盟（1877年）', source=SRC[AKU])
d.link_event(KIR, IJB, 'party', '', 'Ijebu sided with the Egba and the Ekiti Parapo against Ibadan', '伊杰布与埃格巴及埃基蒂联盟共抗伊巴丹', source=SRC[IJB])

# ------------------------------------------------------------------ 9. records (exclusions.csv): S297 C026; X1298; D1 a, D5 a
XS = []
d.delete_exclusion('X1298', reason='Ife after 1420 decided (S307 D1 a): the Kingdom of Ife is added, c. 1780–1849, from the first dated '
                   'Ooni (a gap of more than 25 years after the Ife Empire, §3.3); the years after 1849 are recorded under Ibadan', source=IF_SRC)
for r_ in d.t['retired_ids']:
    if r_['id'] == 'X1298' and not r_['reason_zh']:
        r_['reason_zh'] = '1420年后之伊费已定（S307 D1 a）：增补伊费王国，自首位有年代之奥尼起，约1780—1849年（距伊费帝国中断逾25年，§3.3）；1849年后诸年录为伊巴丹治下'
        d._touch('retired_ids')
R_YB = ';'.join((W, YB))
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Ife under Ibadan and in exile (1849–1894)', '伊巴丹治下及流亡之伊费（1849—1894年）', 1849, 1894, EX, EX, 'i5_v3', IFK,
         'Tested on V1–V3 (S307 D1 a): after the first fall of Ife (1849) Ife was among the kingdoms Ibadan administered through its ajele, who collected '
         'tribute and levied men; Ibadan imposed Ooni Orayegba (1878–1880), and in the Kiriji War Ife sided with the Ekiti Parapo until Ibadan and Modakeke '
         'destroyed it (1882), Ooni Derin dying in exile at Okeigbo, never crowned at Ife; Ife was reoccupied under Olubuse I (1894) under the British '
         '(enwiki "List of rulers of Ife", "Kiriji War"; WorldStatesmen). No own external action, then no territory (S307)',
         '依V1—V3检验（S307 D1 a）：伊费第一次陷落（1849年）后，为伊巴丹经“阿杰莱”治理之诸国之一，征贡并征兵；伊巴丹强立奥尼奥拉耶格巴（1878—1880年），基里吉战争中伊费附埃基蒂联盟，'
         '至伊巴丹与莫达克克毁之（1882年），奥尼德林卒于奥克伊格博流亡地，未尝于伊费加冕；奥卢布塞一世时（1894年）于英国治下重居伊费（英文维基《伊费统治者列表》《基里吉战争》；'
         'WorldStatesmen）。无自主对外行动，其后无领土（S307）', ';'.join((W, YB, WNG))),
        ('Sabe (Savè), c. 1738–1894', '萨贝（萨韦），约1738—1894年', 1738, 1894, CI, EX, 'i4', '',
         'Tested on I4 (S297 C026): WorldStatesmen calls the records of this Yoruba state "fragmentary and conflicting" and gives two lists (one from 1803, one from '
         '1738 with a usurper and an interregnum of 1852–1880); enwiki "Savè" has only the French protectorate treaty with Oba Akenmu (30 January 1894). No '
         'continuous dated succession (S307)',
         '依I4检验（S297 C026）：WorldStatesmen称此约鲁巴国之记载“零碎而互相矛盾”，列两表（一始于1803年，一始于1738年，有篡位者及1852—1880年之空位）；英文维基《萨韦》仅载与奥巴'
         '阿肯穆之法国保护条约（1894年1月30日）。无连续纪年之继承（S307）', ';'.join((W, YB, WBJ))),
        ('Dassa and Icha', '达萨与伊恰', 1600, 1889, CE, EX, 'i4', '',
         'Tested on I4 (S297 C026): the Yoruba kingdoms of Dassa (c. 1600; conquered by Dahomey c. 1800, a French protectorate 1889) and Icha (c. 1800) '
         'have only undated lists of rulers before 1889 (WorldStatesmen "Benin traditional states"). No dated succession (S307)',
         '依I4检验（S297 C026）：约鲁巴王国达萨（约1600年；约1800年为达荷美征服，1889年为法国保护国）与伊恰（约1800年）1889年前仅有无年代之君主表（WorldStatesmen“贝宁传统国家”）。'
         '无纪年继承（S307）', ';'.join((W, WBJ))),
        ('Owu Kingdom (Owu Ipole) to the Owu War', '奥武战争前之奥武王国（奥武伊波莱）', 1400, 1826, CE, EX, 'i4', '',
         'Tested on I4 (S297 C026): the Olowu of Owu Ipole are not dated before the kingdom\'s destruction by Ijebu and Ife (1821–1826); "the history of the '
         'Owus was first documented following their first settlement in Ago-Owu in 1820" (enwiki "Owu Kingdom"). No dated succession (S307)',
         '依I4检验（S297 C026）：奥武伊波莱之诸奥洛武于王国为伊杰布与伊费所毁（1821—1826年）前皆无年代；“奥武人之历史始见于其1820年首次定居阿戈-奥武之后”（英文维基《奥武王国》）。'
         '无纪年继承（S307）', R_YB),
        ('Owu at Abeokuta (1834–1914)', '阿贝奥库塔之奥武（1834—1914年）', 1834, 1914, CI, EX, 'i5_v3', EGB,
         'Tested on V3 (S297 C026): the Owu settled in Abeokuta about 1834 at Sodeke\'s invitation; after a 21-year interregnum Pawu was crowned the first Olowu at '
         'Ago-Owu (1855), one of the townships of the Egba (enwiki "Owu Kingdom"; WorldStatesmen "Owu" from 1855). A township within the Egba state (S307)',
         '依V3检验（S297 C026）：奥武人约1834年应索德克之邀定居阿贝奥库塔；经21年空位，帕武于阿戈-奥武加冕为首位奥洛武（1855年），为埃格巴诸镇之一（英文维基《奥武王国》；'
         'WorldStatesmen“奥武”自1855年起）。埃格巴国内之一镇（S307）', ';'.join((W, YB, WNG))),
        ('Ekiti Parapo (1877–1893)', '埃基蒂联盟（1877—1893年）', 1877, 1893, EX, CI, 'non_polity', ILE,
         'Tested on I5 v1.12 (S297 C026): the Ekiti Parapo was the military alliance of the Ekiti, Ijesa, Igbomina and Akoko kingdoms against Ibadan, with a '
         'Balogun (Fabunmi) and a commander-in-chief (Ogedengbe) and the Ekiti Parapo Society of Lagos behind it; its kingdoms kept their own kings and the Ekiti '
         'wanted "a loose confederation" (enwiki "Kiriji War"). An alliance without a common government; Ilesa and Akure are added (S307)',
         '依I5 v1.12检验（S297 C026）：埃基蒂联盟为埃基蒂、伊杰沙、伊格博米纳与阿科科诸王国抗伊巴丹之军事同盟，有巴洛贡（法本米）与总司令（奥格登格贝），背后有拉各斯之埃基蒂联盟协会；'
         '诸王国各有其王，埃基蒂人所求为“松散之邦联”（英文维基《基里吉战争》）。无共同政府之同盟；伊莱沙与阿库雷已增补（S307）', ';'.join((W, YB, YIN))),
        ('The Ekiti kingdoms without a dated succession (Ado-Ekiti, Ikere, Otun, Ijero, Efon, Ise-Ekiti and others)', '无纪年继承之埃基蒂诸王国（阿多-埃基蒂、伊凯雷、奥通、伊杰罗、埃丰、伊塞-埃基蒂等）',
         1600, 1893, CE, CI, 'i4', '',
         'Tested on I4 (S297 C026): the "16 or so kingdoms of the Ekiti" (enwiki "Akure Kingdom") have no dated lists before the late 19th century in WorldStatesmen '
         '(Ado-Ekiti from 1902, Ise-Ekiti from 1871, Aramoko from 1854, Awo from 1860); Akure, with a list from 1678, is added (S307)',
         '依I4检验（S297 C026）：“埃基蒂约十六王国”（英文维基《阿库雷王国》）于WorldStatesmen中19世纪后期以前皆无纪年王表（阿多-埃基蒂自1902年，伊塞-埃基蒂自1871年，阿拉莫科自1854年，'
         '阿沃自1860年）；王表始于1678年之阿库雷已增补（S307）', ';'.join((W, YB, WNG))),
        ('The towns of metropolitan Oyo with dated lists (Iwo, Ogbomoso, Ila-Orangun)', '有纪年王表之奥约本部诸城（伊沃、奥格博莫索、伊拉-奥兰贡）', 1610, 1893, EX, CI, 'i5_v3', OYO,
         'Tested on V1–V3 (noticed in S307): WorldStatesmen dates the rulers of Iwo from 1610, Ogbomoso from c. 1659 and Ila-Orangun from 1680; all lay in '
         'metropolitan Oyo, whose six provinces were each supervised by a governor appointed by the Alaafin (enwiki "Oyo Empire"), and after 1836 they '
         'depended on Ibadan for their security (enwiki "Ogbomosho"; the Igbomina among the kingdoms Ibadan administered, enwiki "Kiriji War"). Not their own '
         'external action (S307)',
         '依V1—V3检验（S307所注意）：WorldStatesmen载伊沃统治者自1610年、奥格博莫索自约1659年、伊拉-奥兰贡自1680年起有年代；诸城皆在奥约本部，其六省各由阿拉芬所派总督监治（英文维基'
         '《奥约帝国》），1836年后其安全仰赖伊巴丹（英文维基《奥格博莫索》；伊格博米纳为伊巴丹所治诸国之一，英文维基《基里吉战争》）。无自主对外行动（S307）', ';'.join((W, YB, WNG))),
        ('Ilaro (the Olu of the Egbado Corridor)', '伊拉罗（埃格巴多走廊之奥卢）', 1812, 1891, EX, EX, 'i5_v3', OYO,
         'Tested on V3 (noticed in S307): the Olu of Ilaro (dated from 1812 in WorldStatesmen) was Oyo\'s lead representative in the Egbado Corridor, whose '
         'tributaries ruled themselves under Oyo\'s ajele (enwiki "Oyo Empire"); after Oyo\'s fall the Egbado were contested by the Egba and Dahomey, and a treaty '
         'placed Ilaro under British protection (13 August 1891, enwiki "Ado-Odo"). Not its own external action (S307)',
         '依V3检验（S307所注意）：伊拉罗之奥卢（WorldStatesmen自1812年起有年代）为奥约于埃格巴多走廊之首席代表，走廊诸纳贡国于奥约“阿杰莱”监督下自治（英文维基《奥约帝国》）；奥约衰后'
         '埃格巴多为埃格巴与达荷美所争，1891年8月13日之条约使伊拉罗受英国保护（英文维基《阿多-奥多》）。无自主对外行动（S307）', ';'.join((W, YB, WNG))),
        ('Badagry (the Akran and the ward chiefs)', '巴达格里（阿克兰与诸区酋长）', 1677, 1863, EX, EX, 'i1', '',
         'Tested on I1 (noticed in S307): Badagry grew as a slave port and outlet for Oyo after 1736, its eight wards headed by "commercial and political autonomous '
         'chiefs", "a fragmented political structure" (enwiki "Badagry"); the Akran of the Jegba ward has a broken list from 1677 (WorldStatesmen). Sacked by '
         'Whydah, Oyo and Lagos (1784); ceded to Britain (7 July 1863). No government over the town as a whole (S307)',
         '依I1检验（S307所注意）：巴达格里于1736年后发展为奴隶港及奥约之出海口，其八区由“商业与政治上自主之酋长”主管，“政治结构分散”（英文维基《巴达格里》）；杰格巴区之阿克兰自1677年起'
         '有断续之王表（WorldStatesmen）。为维达、奥约与拉各斯所攻掠（1784年）；割让英国（1863年7月7日）。无统辖全城之政府（S307）', ';'.join((W, YB, WNG))),
        ('Remo (the Akarigbo and the Remo towns)', '雷莫（阿卡里格博与雷莫诸镇）', 1550, 1892, CE, EX, 'i5_v3', IJB,
         'Tested on V3 (noticed in S307): Remo, whose dynasties of Ode and Makun the Awujale Obaruwa set up (enwiki "Awujale"), was a vassal of Ijebu until it '
         'became a separate native authority (1937, WorldStatesmen); its Akarigbo are undated before the 20th century (S307)',
         '依V3检验（S307所注意）：雷莫之奥德与马昆两王系由阿乌贾莱奥巴鲁瓦所立（英文维基《阿乌贾莱》），为伊杰布之藩属，至1937年另为土著当局（WorldStatesmen）；其阿卡里格博于20世纪以前'
         '无年代（S307）', ';'.join((W, YB, WNG))),
        ('Ado-Odo and Ota (the Awori kingdoms)', '阿多-奥多与奥塔（阿沃里诸王国）', 1621, 1891, EX, EX, 'defer', '',
         'Tested (noticed in S307; D5 a): WorldStatesmen dates the Oba of Ado from c. 1680 (with vacancies, and "17 Jun 1863 Ado a British protectorate (and Aug '
         '1891)") and the Olota of Ota from 1621 (vacant 1680–1701 and 1786–1794); Ado was "not at any time under Oyo imperial control" (Asiwaju, via enwiki '
         '"Ado-Odo"). Whether the protectorate of 1863 was acted on, and Ota\'s relation to the Egba, are not settled by the sources read. Decided at the G13 '
         'close (S307)',
         '检验（S307所注意；D5 a）：WorldStatesmen载阿多之奥巴自约1680年起有年代（有空位，并载“1863年6月17日阿多为英国保护国（又1891年8月）”），奥塔之奥洛塔自1621年起有年代'
         '（1680—1701年与1786—1794年空位）；阿多“从未受奥约帝国控制”（阿西瓦朱，据英文维基《阿多-奥多》）。1863年之保护是否付诸实施、奥塔与埃格巴之关系，所读资料皆未能判定。于G13'
         '收尾时决定（S307）', ';'.join((W, YB, WNG)))]:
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
TYB = g('C', 'Yoruba ironwork, weaving and dyeing of the period.', '当时之约鲁巴铁器、纺织与染色。')
TGN = g('C', 'Yoruba crafts; firearms from the coast.', '约鲁巴工艺；来自海岸之火器。')
STR = g('C', 'A society of royals, chiefs, commoners and slaves.', '王族、酋长、平民与奴隶之社会。')
WSL = g('D', 'Wars, enslavement and refugees.', '战乱、奴役与难民。')
YRC = g('C', 'Yoruba orisa cults and festivals.', '约鲁巴奥里沙崇拜与节庆。')
ORDY = L('ordinary for the period.', '同期一般水平。')
NOC = L('no major campaigns recorded.', '无重大征战记载。')
RT = {
  IFK: [CC(L('farming and the bead and cloth trade.', '农耕与珠、布贸易。'), NOC, g('B', 'The spiritual centre of the Yoruba, spared by Oyo.', '约鲁巴之精神中心，奥约所不攻。'), TYB,
           L('Oonis chosen in turn from the houses.', '诸奥尼自各王族轮流选立。'), STR),
        CC(g('C', 'Farming; refugees from Oyo.', '农耕；奥约难民。'), g('C', 'Destroyed Owu with Ijebu.', '与伊杰布共毁奥武。'), g('B', 'The sacred city; the Ifa and orisa shrines.', '圣城；伊法与奥里沙神祠。'), TGN,
           g('C', 'A divided city with Modakeke.', '与莫达克克分立之城。'), WSL)],
  IJB: [CC(L('farming and the lagoon trade.', '农耕与潟湖贸易。'), L('a kingdom within a vast earthwork.', '巨大土垣之内之王国。'), YRC,
           g('B', 'Sungbo\'s Eredo, among Africa\'s largest earthworks.', '松博之埃雷多，非洲最大土垣之一。'), g('B', 'The Awujale balanced by the Osugbo.', '阿乌贾莱与奥苏格博相制衡。'), STR),
        CC(g('C', 'Trade with the Portuguese coast.', '与葡萄牙海岸之贸易。'), g('B', '"Small but very warlike" (1620).', '“小而极好战”（1620年）。'), YRC, TYB,
           g('C', 'Rotating branches; a usurpation.', '诸支轮替；一度篡位。'), STR),
        CC(g('C', 'Farming and the coastal trade.', '农耕与沿海贸易。'), NOC, YRC, TYB, g('C', 'Short reigns among four branches.', '四支间之短促在位。'), STR),
        CC(g('B', 'Trade between Lagos and the interior.', '拉各斯与内陆间之贸易。'), g('B', 'Destroyed Owu with Ife.', '与伊费共毁奥武。'), YRC, TGN,
           g('B', 'Long reigns; the Osugbo courts.', '长期在位；奥苏格博法庭。'), WSL),
        CC(g('A', 'A trade monopoly between Lagos and Ibadan.', '拉各斯与伊巴丹间之贸易垄断。'), g('C', 'Allied against Ibadan; defeated by Britain.', '联合抗伊巴丹；败于英国。'), YRC, TGN,
           g('B', 'A highly organised government (enwiki).', '高度组织化之政府（英文维基）。'), g('D', 'Slave labour and the wars of the trade routes.', '奴隶劳动与商路之战。'))],
  ILE: [CC(L('farming of the forest hills.', '林地山区之农耕。'), NOC, YRC, TYB, g('C', 'Rotation among four royal houses.', '四王族之轮替。'), STR),
        CC(L('farming and trade.', '农耕与贸易。'), NOC, YRC, TYB, L('orderly successions.', '有序继位。'), STR),
        CC(L('farming and trade.', '农耕与贸易。'), L('Oyo\'s collapse to the north.', '北方奥约之崩溃。'), YRC, TYB, g('C', 'Lists disagree; short reigns.', '诸表不一；在位短促。'), STR),
        CC(g('C', 'Farming; trade cut by the wars.', '农耕；贸易为战所断。'), g('C', 'Attacked Ibadan; Ilesa taken (1870).', '攻伊巴丹；伊莱沙被攻占（1870年）。'), YRC, TGN,
           g('C', 'Regencies and short reigns.', '摄政与短促在位。'), WSL),
        CC(g('C', 'Arms bought through Lagos and the Ondo road.', '经拉各斯与翁多道购械。'), g('A', 'Led the Ekiti Parapo; held Ibadan at Kiriji.', '统领埃基蒂联盟；于基里吉阻伊巴丹。'), YRC, TGN,
           g('C', 'War chiefs beside the Owa.', '奥瓦之旁有诸战酋。'), WSL)],
  OND: [CC(L('forest farming.', '林地农耕。'), NOC, YRC, TYB, g('C', 'Osemawes from four houses.', '自四王族出之奥塞马韦。'), STR),
        CC(L('farming; land of the king by permission.', '农耕；王土经许可而耕。'), NOC, YRC, TYB, g('B', 'Councils rotating among houses; a women\'s council.', '诸王族间轮替之议会；妇女议会。'),
           g('B', 'Some political status for women (enwiki).', '妇女有一定政治地位（英文维基）。')),
        CC(L('farming; refugees from the wars.', '农耕；避战之难民。'), NOC, YRC, TYB, L('short reigns.', '在位短促。'), STR),
        CC(g('C', 'Wealth turned to slaveholdings.', '财富转向蓄奴。'), g('D', 'Civil war; the capital moved three times.', '内战；都城三迁。'), g('C', 'Orisa cults with human sacrifice.', '伴有人祭之奥里沙崇拜。'), TGN,
           g('D', 'Rapid changes of regime.', '政权更迭频繁。'), WSL),
        CC(g('B', 'The Ondo road to Lagos.', '通拉各斯之翁多道。'), g('C', 'Neutral in the Kiriji War.', '基里吉战争中中立。'), g('C', 'Missions from 1875.', '1875年起之传教。'), TGN,
           g('C', 'Peace with Ife; the 1889 agreement.', '与伊费议和；1889年协定。'), STR)],
  OWO: [CC(g('B', 'Ivory carving for the Benin court.', '为贝宁宫廷雕刻象牙。'), NOC, g('B', 'Ivory and courtly arts shared with Benin.', '与贝宁共享之象牙与宫廷艺术。'), TYB,
           L('Olowo confirmed by the Oba of Benin.', '奥洛沃由贝宁奥巴确认。'), STR),
        CC(g('C', 'Trade between Benin and the Yoruba.', '贝宁与约鲁巴间之贸易。'), NOC, g('B', 'Ivory carving and the Igogo festival.', '象牙雕刻与伊戈戈节。'), TYB,
           g('C', 'A long reign.', '长期在位。'), STR),
        CC(g('C', 'Prosperous trade.', '繁盛之贸易。'), NOC, g('B', 'Ivory carving and the Igogo festival.', '象牙雕刻与伊戈戈节。'), TGN,
           g('C', 'Disputed successions.', '争议之继位。'), STR)],
  AKU: [CC(L('farming of the Ekiti hills.', '埃基蒂山地之农耕。'), g('C', 'Vassal towns broke away.', '诸附庸城镇离去。'), YRC, TYB, g('C', 'An abdication; lost towns.', '退位；失城。'), STR),
        CC(g('C', 'A trading link between Benin and Ife.', '贝宁与伊费间之贸易枢纽。'), g('C', 'Vassal towns regained; taken by Benin.', '收复附庸城镇；为贝宁所取。'), YRC, TYB,
           L('long reigns.', '长期在位。'), STR),
        CC(g('C', 'Tribute to Benin; famine.', '向贝宁纳贡；饥荒。'), g('D', 'Taken by Benin.', '为贝宁所取。'), YRC, TYB, g('D', 'Treachery; a Deji placed by Benin.', '背叛；贝宁所立之德吉。'), WSL),
        CC(L('farming during the wars.', '战时农耕。'), g('C', 'In the Ekiti Parapo.', '在埃基蒂联盟中。'), YRC, TGN, g('C', 'Tribute to Benin broken.', '停止向贝宁纳贡。'), WSL)],
  KET: [CC(L('farming and trade.', '农耕与贸易。'), NOC, g('C', 'The ancestral town of the Gbe peoples.', '格贝诸民族之祖城。'), TYB, L('long reigns.', '长期在位。'), STR),
        CC(L('farming under raids.', '劫掠下之农耕。'), g('D', 'Destroyed by Dahomey.', '为达荷美所毁。'), YRC, TGN, g('C', 'A regency before the conquest.', '征服前之摄政。'), WSL)]}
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
