"""S131 — S3-G02-B3: Pyu, Mon, Arakan and Pagan — the third Southeast Asia batch.
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S131-G02-B3.md. Template: changes/S130_G02_B2.py.

Polities (8): Tagaung Kingdom P00062, Sri Ksetra Kingdom P00197, Thaton Kingdom P00098, Lavo Kingdom P00277, Pagan Kingdom P00344,
Myinsaing Kingdom P00619, Pinya Kingdom P00628, Sagaing Kingdom P00630.
Adds (S128 plan): Waithali, Lemro Kingdom, Dvaravati, Haripuñjaya; Halin and Beikthano (tested, D2); Lavo (11th–12th century) (D4 a).
Records: Dhanyawadi (i4), Maingmaw and Binnaka (i4), the Tang-record names (i4), Canasapura (i4); Pyu City-States crosswalk (composite).
Section 0 enters the coordinates that the S130 fetch could not find (Kawali, Dharmasraya, Pakuan Pajajaran).

Switches (recommendation first; see the report):
  D1 Pagan's end:
      'a' 1297 (enwiki, Britannica "849–c. 1300"): Kyawswa (1289–1297), recognised by the Yuan as a vassal, ruled the rump kingdom until
          the Myinsaing brothers deposed him (17 December 1297); a last phase 1287–1297.
    | 'b' 1287 (legacy): the kingdom ends with Narathihapate's death and the acknowledgement of Mongol suzerainty; Kyawswa noted only.
  D2 Halin and Beikthano (S128 C012, C013), Pyu walled cities beside Sri Ksetra:
      'a' both added as tier C polities (T-C1: enwiki and UNESCO treat the Pyu cities as city-states, each tested on its own):
          Halin c. 100–832, Beikthano c. 200 BCE–c. 400 CE.
    | 'b' both recorded in exclusions.csv (i4: no evidence of a government separate from the other Pyu centres).
  D3 Thaton (Aung-Thwin 2005 argues that no Mon polity existed in Lower Burma before Pagan; Stadtner 2008 replies):
      'a' kept, tier B, 9th century–1057, certainty disputed, with King Manuha (fl. 1057).
    | 'b' removed and recorded as non_polity.
  D4 Lavo and Dvaravati (Britannica: Dvaravati late 6th–late 11th century; Lopburi a Khmer province from the 10th/11th century; Coedès:
     Lavo detached from Cambodia at the end of the 13th century, embassies 1289–1299; enwiki: Khmer governors c. 1005–1052,
     independent 1052–1181 with the Song embassies of 1115 and 1155, Jayavarman VII's reconquest 1181):
      'a' Dvaravati added (c. 600–c. 1050); Lavo split under §3.3 (criterion 5): Lavo (11th–12th century) 1052–1181 a new polity,
          P00277 = the Lavo of the Yuan embassies, 1289–1351; the legacy ruler list (the Xian/Ayodhya line) deleted.
    | 'b' Dvaravati added; P00277 = 1052–1351 in one span, the Angkorian periods (1117–1155, 1181–1218) as phases (disputed).
    | 'c' Dvaravati recorded as non_polity; P00277 keeps its legacy span 648–1351 and its rulers (disputed).
  D5 Haripuñjaya's start:
      'a' c. 750 (enwiki: "the actual beginning is placed at around 750 AD"; the chronicles' 662 is the traditional start).
    | 'b' 662, the Camadevi foundation of the Jinakalamali (a narrative tradition about a possibly historical founder, I4 v1.16).

Run from the repo root:  python changes/S131_G02_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S131_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S131')
DATE = '2026-11-11'
W = 'enwiki'
TAG, SRI, THA, LAV, PAG, MYI, PIN, SAG = 'P00062', 'P00197', 'P00098', 'P00277', 'P00344', 'P00619', 'P00628', 'P00630'
AVA, HAN, AYU, LANNA, MRAUK, NANZHAO, YUAN, KHMER = 'P00662', 'P00611', 'P00655', 'P00618', 'P00709', 'P00307', 'P00603', 'P00327'
SEA = 'reg.southeast_asia'

# ------------------------------------------------------------------ 0. S130 fetch follow-up: coordinates entered by hand (W5)
d.set_term('places', 'place.kawali', source='enwiki', lat='-7.19', lon='108.3629',
           reason='S130 fetch found no coordinates: enwiki "Kawali" (7.1900 S, 108.3629 E)')
d.set_term('places', 'place.dharmasraya', source='enwiki', lat='-1.05', lon='101.367',
           note_en='Point approximate: Dharmasraya Regency (enwiki); the temple sites of Padang Roco and Pulau Sawah lie near Siguntur in the regency',
           note_zh='坐标为近似值：达摩斯拉耶县（英文维基）；巴东罗科与普劳萨瓦寺址在该县西贡都尔附近',
           reason='S130 fetch found no coordinates: regency point, marked approximate')
d.set_term('places', 'place.pakuan_pajajaran', source='enwiki', lat='-6.5966', lon='106.7972',
           note_en='Point approximate: Bogor (enwiki); the Batutulis inscription stands on the site of Pakuan in South Bogor',
           note_zh='坐标为近似值：茂物（英文维基）；巴图图利斯碑立于南茂物之帕库安旧址',
           reason='S130 fetch found no coordinates: city point, marked approximate')

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_myanmar', 'Encyclopaedia Britannica, "Myanmar: History — The unification of Myanmar" (Pagan, 849–c. 1300)',
         'https://www.britannica.com/place/Myanmar/The-unification-of-Myanmar', DATE,
         'Read: Pagan 849–c. 1300; Anawrahta from 1044; Thaton taken 1057; "by 1300 Pagan no longer was the center of power"; Ava the seat of authority from 1364'),
        ('britannica_dvaravati', 'Encyclopaedia Britannica, "Dvaravati"', 'https://www.britannica.com/place/Dvaravati', DATE,
         'Read through a search extract: independent from late in the 6th century until late in the 11th; Khmer domination from the 11th to the 13th century'),
        ('britannica_lopburi', 'Encyclopaedia Britannica, "Lop Buri"', 'https://www.britannica.com/place/Lop-Buri', DATE,
         'Read through a search extract: founded as Lavo in the 5th–7th century; incorporated into the Khmer empire of Angkor in the 10th or 11th century as a provincial capital'),
        ('britannica_thailand', 'Encyclopaedia Britannica, "Thailand: Mon and Khmer civilizations"', 'https://www.britannica.com/place/Thailand/Mon-Khmer-civilizations', DATE,
         'Read through a search extract: Mon kingdoms of the 6th–9th centuries from Nakhon Pathom and Lop Buri; Mangrai conquered Haripunjaya and built Chiang Mai'),
        ('aungthwin2005', 'Michael Aung-Thwin, The Mists of Rāmañña: The Legend that was Lower Burma (University of Hawai\'i Press, 2005; open access)',
         'https://library.oapen.org/handle/20.500.12657/31683', DATE,
         'Read: publisher\'s abstract and contents only — finds no contemporary evidence of an early Theravada Mon polity in Lower Burma or of a conquest of Thaton (ch. 5 "The Conquest of Thatôn, an Imagined Event")'),
        ('stadtner2008', 'Donald M. Stadtner, "The Mon of Lower Burma", Journal of the Siam Society 96 (2008)', 'https://www.newmandala.org/wp-content/uploads/2008/09/donald-m-stadtner.pdf', DATE,
         'Read through a search extract: many Mon inscriptions found at and around Thaton argue for a Mon presence in Lower Burma in the first millennium'),
        ('apjrc2019', '"Sri Ksetra" article, Asia Pacific Journal of Religions and Cultures 3:2 (2019), 50–52', 'https://so06.tci-thaijo.org/index.php/ajrc/article/download/242046/164431', DATE,
         'Read through a search extract: the Khin Ba silver casket names the royal donors Sri Prabhuvarman and Sri Prabhudevi (5th–7th century, Varman dynasty); the urn inscriptions; Jayacandravarman and Harivikrama on a Buddha pedestal'),
        ('stargardt2016', 'Janice Stargardt, "From the Iron Age to Early Cities at Sri Ksetra and Beikthano, Myanmar" (2016)', 'https://zenodo.org/records/4593811/files/Stargardt%202016.pdf', DATE,
         'Read through a search extract: a Prakrit clay seal from Beikthano (3rd–4th century, K. R. Norman); the Sri Ksetra golden Pali text, silver reliquary and urns dated 4th–6th century (Falk, Strauch)')]:
    d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')

# ------------------------------------------------------------------ 1. polities: enwiki titles, tiers, founders
d.set_polity(TAG, enwiki='Tagaung Kingdom', evidence_tier='C', source='enwiki;stargardt2016')
d.set_polity(SRI, enwiki='Sri Ksetra kingdom', source='enwiki;apjrc2019')
if SW['D3'] == 'a':
    d.set_polity(THA, enwiki='Thaton kingdom', founder_en='', founder_zh='', source='enwiki;aungthwin2005;stadtner2008')
d.set_polity(PAG, enwiki='Pagan Kingdom', source='enwiki;britannica_myanmar')
d.set_polity(MYI, enwiki='Myinsaing Kingdom', source=W)
d.set_polity(PIN, enwiki='Pinya kingdom', source=W)
d.set_polity(SAG, enwiki='Sagaing kingdom', source=W)
if SW['D4'] == 'c':
    d.set_polity(LAV, enwiki='Lavo Kingdom', source='enwiki;britannica_lopburi')
else:
    d.set_polity(LAV, enwiki='Lavo Kingdom', founder_en='', founder_zh='', source='enwiki;britannica_lopburi')

# ------------------------------------------------------------------ 2. adds (S128 screening)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='MMR'):
    pid = d.add_polity(fields={'region_id': SEA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

if SW['D2'] == 'a':
    HAL = newp('halin', tier='C', fields={'name_en': 'Halin', 'name_zh': '汉林', 'enwiki': 'Hanlin, Burma'},
        spans=[{'start': 100, 'end': 832, 'start_precision': 'century', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;stargardt2016',
                'note_en': 'S3-G02-B3 (S131) D2 a: the northern Pyu walled city in the Mu valley, founded in the 1st century CE and the largest Pyu city until Sri Ksetra overtook it in the 7th–8th century (enwiki "Pyu city-states"); the Chinese record Nanzhao\'s sack of the Pyu capital and the removal of 3,000 people (832), generally placed at Halin, though radiocarbon dates show activity to c. 870. Evidence tier C (I4 v1.24): no readable contemporary record (its Pyu inscriptions, the oldest in Burma, are only partly deciphered); hierarchy: the largest walled city of the northern Pyu realm with satellite settlements; monuments: brick walls and moat enclosing about 600 hectares, a central palace enclosure, stupas; administration: salt production and a palace citadel. One of the three Pyu Ancient Cities on the UNESCO list (2014).',
                'note_zh': 'S3-G02-B3（S131）D2 a：穆河谷之北部骠人城池，建于公元1世纪，至7—8世纪为室利差呾罗所超越前为最大之骠城（英文维基“骠人城邦”）；汉籍载南诏破骠国、掳三千人（832年），一般以为即汉林，惟碳十四测年显示人类活动延至约870年。证据等级C（I4 v1.24）：无可释读的同时代记载（其骠文碑铭为缅甸最早，仅部分可解）；聚落层级：北部骠地最大之城，附有卫星聚落；纪念性建筑：砖墙与城壕环绕约600公顷，中央宫城，佛塔；中央管理：产盐与宫城。2014年列入联合国教科文组织“骠国古城”三城之一。'}],
        phases=[P(100, 832, 'Pyu city of Halin', '骠城汉林',
                  'Long phase: no datable turning point. From the founding of the walled city (1st century) to the Nanzhao raid on the Pyu (832): salt, the earliest Pyu script and a palace city in the Mu valley.',
                  '长阶段：无可确定年份之转折点。自城池之建（1世纪）至南诏破骠（832年）：产盐，最早之骠文，穆河谷之宫城。')],
        src='enwiki;stargardt2016', reason='S3-G02-B3 (S131) D2 a: Pyu city tested singly (T-C1–T-C7)')
    BEI = newp('beikthano', tier='C', fields={'name_en': 'Beikthano', 'name_zh': '毗湿奴城', 'enwiki': 'Beikthano'},
        spans=[{'start': -200, 'end': 400, 'start_precision': 'century', 'end_precision': 'century', 'certainty': 'disputed', 'source': 'enwiki;stargardt2016',
                'note_en': 'S3-G02-B3 (S131) D2 a: the oldest excavated Pyu walled city, near Taungdwingyi, named after Vishnu; its remains date from c. 200 BCE to 100 CE and its walls are radiocarbon dated to between 180 BCE and 610 CE (enwiki "Beikthano"); enwiki calls it possibly "the first capital of a culturally and perhaps even politically uniform state". The span takes the main occupation (2nd century BCE) to the 4th century, when Sri Ksetra and Halin dominate (S128 C013). Evidence tier C (I4 v1.24): no readable contemporary record (a Prakrit clay seal of the 3rd–4th century, Stargardt 2016); hierarchy: a 300-hectare walled city with access to the Kyaukse plains; monuments: walls six metres thick, an east-facing palace, stupas and monasteries; administration: the palace citadel and irrigated fields. One of the three Pyu Ancient Cities on the UNESCO list (2014).',
                'note_zh': 'S3-G02-B3（S131）D2 a：最古老之已发掘骠人城池，近东敦枝，以毗湿奴为名；遗存年代约前200年至公元100年，城墙碳十四测年在前180年至公元610年之间（英文维基“毗湿奴城”）；英文维基称其或为“文化上乃至政治上统一之国家之第一座都城”。时段取主要居住期（前2世纪）至4世纪，其后室利差呾罗与汉林居主导（S128 C013）。证据等级C（I4 v1.24）：无可释读的同时代记载（3—4世纪俗语泥印，斯塔加特2016年）；聚落层级：300公顷之城池，通皎施平原；纪念性建筑：厚六米之城墙，朝东之宫殿，佛塔与僧院；中央管理：宫城与灌溉田。2014年列入联合国教科文组织“骠国古城”三城之一。'}],
        phases=[P(-200, 400, 'Pyu city of Beikthano', '骠城毗湿奴城',
                  'Long phase: no datable turning point. From the founding of the walled city (2nd century BCE): an irrigated Pyu centre with a palace, stupas and the earliest Buddhist monasteries of Burma.',
                  '长阶段：无可确定年份之转折点。自城池之建（前2世纪）起：有宫殿、佛塔及缅甸最早佛教僧院之灌溉骠城。')],
        src='enwiki;stargardt2016', reason='S3-G02-B3 (S131) D2 a: Pyu city tested singly (T-C1–T-C7)')
else:
    HAL = BEI = None

WAI = newp('waithali', fields={'name_en': 'Waithali', 'name_zh': '韦沙里', 'enwiki': 'Waithali kingdom', 'founder_en': 'Dvenchandra', 'founder_zh': '德文旃陀罗'},
    spans=[{'start': 370, 'end': 818, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;aungthwin2005',
            'note_en': 'S3-G02-B3 (S131): the Arakanese kingdom with its capital at Waithali (Vesali) on a tributary of the Kaladan, founded according to the chronicle tradition by Dvenchandra (c. 370; enwiki infobox 370–818) and ended with the move of the political centre to the Lemro valley (818, traditional). The Anandacandra inscription (729, Shitthaung pillar) lists the kings before Anandacandra, and coins with the bull and srivatsa name the Chandra kings in Sanskrit. ' + T_A[0] + 'the Chandra kings\' coins naming them in Sanskrit (undated; Gupta-style, generally placed in the 6th–7th century, before the midpoint of 594 at the latest by the earlier attributions — borderline, rule 3); the Anandacandra inscription (729) lists the same kings.',
            'note_zh': 'S3-G02-B3（S131）：都于加拉丹河支流畔韦沙里之若开王国，依编年传统由德文旃陀罗所建（约370年；英文维基信息框370—818年），以政治中心移至勒茂河谷而止（818年，传统年代）。阿难陀旃陀罗碑（729年，悉都昂寺石柱）列其前诸王，铸有牛与吉祥纹之钱币以梵文载旃陀罗诸王之名。' + T_A[1] + '以梵文载王名之旃陀罗诸王钱币（无纪年；笈多风格，一般定于6—7世纪，依较早之断代在中点594年之前——临界，第3条）；729年阿难陀旃陀罗碑列同一诸王。'}],
    phases=[P(370, 700, 'Chandra dynasty', '旃陀罗王朝',
              'Long phase: no datable turning point. From Dvenchandra\'s foundation (c. 370, tradition): kings of the Chandra line known from their coins, a trading port linking Bengal and the Irrawaddy.',
              '长阶段：无可确定年份之转折点。自德文旃陀罗建国（约370年，传说）起：以钱币知名之旃陀罗诸王，连接孟加拉与伊洛瓦底江之贸易港。'),
            P(700, 818, 'From Vajrasakti to the Lemro move', '自金刚力至迁勒茂',
              'From the accession of Vajrasakti (c. 700), founder of a new house according to some readings of the Anandacandra inscription: Anandacandra\'s Mahayana and Shaiva court (729), until the centre moved to the Lemro (818).',
              '自金刚力即位（约700年；依阿难陀旃陀罗碑之一种读法为新王系之祖）起：阿难陀旃陀罗之大乘与湿婆派王廷（729年），至政治中心迁勒茂河（818年）止。')],
    src='enwiki', reason='S3-G02-B3 (S131), S128 C009 add')

LEM = newp('lemro', tier='B', fields={'name_en': 'Lemro Kingdom', 'name_zh': '勒茂王国', 'founder_en': 'Khittathin', 'founder_zh': '吉达丁'},
    spans=[{'start': 818, 'end': 1406, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki',
            'note_en': 'S3-G02-B3 (S131): the Arakanese kingdom of the Lemro period, its capital moving along the Lemro valley — Pyinsa (818–1103), Parein (1103–1167), Hkrit (1167–1180), Nyeinzara Toungoo (1180–1237) and Launggyet (1251–1406) — under one dynastic line with usurpations (enwiki "List of Arakanese monarchs"; S128 C041: one polity with capital moves). Traditional start 818 (Khittathin, Arakanese chronicles); enwiki notes that the same reign is also dated from 380 ME (1018). Pagan restored Letya Min Nan (1103) and held suzerainty in the 12th–13th centuries without taking over the administration. Ends with Ava\'s invasion (November 1406), which drove Min Saw Mon into exile in Bengal; his restoration in 1429 is Mrauk-U (P00709). ' + T_B[0] + 'no contemporary record of the Lemro kings was read for this batch; they are known from the Arakanese chronicles (Rakhine Razawin Thit).',
            'note_zh': 'S3-G02-B3（S131）：勒茂时期之若开王国，都城沿勒茂河谷迁移——平沙（818—1103年）、帕连（1103—1167年）、克里特（1167—1180年）、聂因扎拉东吁（1180—1237年）与朗吉（1251—1406年）——同一王统，间有篡立（英文维基“若开君主列表”；S128 C041：一政权而都城屡迁）。传统起始818年（吉达丁，若开编年史）；英文维基注明同一王世亦作缅历380年（1018年）。蒲甘复立勒迪亚敏南（1103年），12—13世纪为其宗主而未接管行政。1406年11月阿瓦入侵、敏梭蒙流亡孟加拉而止；1429年其复国即妙乌（P00709）。' + T_B[1] + '本批未读到勒茂诸王之同时代记载；诸王见于若开编年史（《新若开史》）。'}],
    phases=[P(818, 1103, 'Pyinsa dynasty', '平沙王朝',
              'From Khittathin\'s foundation at Pyinsa (818, tradition): a line of Arakanese kings on the Lemro, with the Thet chief Thinkhaya\'s usurpation (1068).',
              '自吉达丁建都平沙（818年，传说）起：勒茂河畔之若开王统，其间有特族首领丁卡亚篡位（1068年）。'),
            P(1103, 1180, 'Parein and Hkrit', '帕连与克里特',
              'From the restoration of Letya Min Nan by Kyansittha of Pagan (1103): the capital at Parein and then Hkrit (1167), Kawliya\'s Mahati temple and Datharaza\'s reign under Pagan suzerainty.',
              '自蒲甘江喜陀复立勒迪亚敏南（1103年）起：都帕连，1167年迁克里特，高利耶建摩诃提寺，达塔拉扎在位，受蒲甘宗主。'),
            P(1180, 1251, 'Nyeinzara Toungoo dynasty', '聂因扎拉东吁王朝',
              'From Misuthin\'s accession (1180): a succession of short reigns at Nyeinzara Toungoo until Nganalon (to 1250).',
              '自弥苏丁即位（1180年）起：聂因扎拉东吁诸王短祚相继，至额那隆（至1250年）止。'),
            P(1251, 1406, 'Launggyet dynasty', '朗吉王朝',
              'From Alawmaphyu\'s foundation of Launggyet (1251): the long reign of Min Hti (1283–1389 in the chronicle), then usurpations and Ava\'s invasion (1406).',
              '自阿劳马漂建朗吉（1251年）起：敏底之长期在位（编年史作1283—1389年），其后篡立相继及阿瓦入侵（1406年）。')],
    src='enwiki', reason='S3-G02-B3 (S131), S128 C041 add (one polity with capital moves)')

if SW['D4'] in ('a', 'b'):
    DVA = newp('dvaravati', codes='THA', fields={'name_en': 'Dvaravati', 'name_zh': '堕罗钵底', 'enwiki': 'Dvaravati'},
        spans=[{'start': 600, 'end': 1050, 'start_precision': 'century', 'end_precision': 'century', 'certainty': 'disputed', 'source': 'enwiki;britannica_dvaravati;xintangshu222c_ws',
                'note_en': 'S3-G02-B3 (S131) D4: the Mon kingdom of the lower Chao Phraya, To-lo-po-ti (堕罗钵底) of the Chinese pilgrims west of Isanapura and east of Sri Ksetra, with Tang embassies in the 7th century; silver coins read "merit of the king of Śrī Dvāravatī" (S128 C024, R4 a). Britannica: independent from late in the 6th century until late in the 11th; enwiki also calls it "a disparate conglomeration of principalities". The polity is taken as the kingdom of the coins and embassies, with Nakhon Pathom its main centre (T-C1 by analogy: one primary centre with Lopburi, U Thong and Si Thep as other centres); Haripuñjaya in the north is separate. Ends with the Khmer conquest of the central plain (11th century). ' + T_A[0] + 'the Tang embassies (7th century) and the inscribed coins.',
                'note_zh': 'S3-G02-B3（S131）D4：湄南河下游之孟人王国，求法僧所记伊赏那补罗以西、室利差呾罗以东之堕罗钵底，7世纪遣使于唐；银币铭“室利堕罗钵底王之功德”（S128 C024，R4 a）。大英百科：6世纪末独立，至11世纪末止；英文维基亦称之为“诸公国之松散集合”。本政权取钱币与遣使所见之王国，以佛统为主要中心（类比T-C1：一主中心，华富里、乌通、诗贴为他中心）；北方之哈里奔猜另计。以高棉征服中部平原（11世纪）而止。' + T_A[1] + '唐代遣使（7世纪）与铭文钱币。'}],
        phases=[P(600, 1050, 'Kingdom of Dvaravati', '堕罗钵底国',
                  'Long phase: no datable turning point. From the late 6th century: Mon Buddhist city-kingdoms of the Chao Phraya plain under the kings of the "Śrī Dvāravatī" coins, with Tang embassies, until the Khmer conquest.',
                  '长阶段：无可确定年份之转折点。自6世纪末起：铸“室利堕罗钵底”钱币之诸王治下湄南平原之孟人佛教城邦，遣使于唐，至高棉征服止。')],
        src='enwiki;britannica_dvaravati;xintangshu222c_ws', reason='S3-G02-B3 (S131) D4, S128 C024 add (R4 a)')
else:
    DVA = None

HAR_START = 750 if SW['D5'] == 'a' else 662
HAR = newp('haripunjaya', tier='B', codes='THA', fields={'name_en': 'Haripuñjaya', 'name_zh': '哈里奔猜', 'enwiki': 'Haripuñjaya', 'founder_en': 'Camadevi', 'founder_zh': '佳玛黛维'},
    spans=[{'start': HAR_START, 'end': 1292, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;britannica_thailand',
            'note_en': ('S3-G02-B3 (S131) D5 ' + SW['D5'] + ': the Mon kingdom at Lamphun in northern Thailand, founded according to the chronicles (Cāmadevivaṃsa, Jinakalamali) by Queen Camadevi from Lavo. '
                        + ('Start c. 750 (D5 a): enwiki "the actual beginning is placed at around 750 AD"; traditional (nominal) start 662 (Jinakalamali), with proposals from the 7th century to the 12th.' if SW['D5'] == 'a'
                           else 'Start 662 (D5 b), the Jinakalamali\'s date for Camadevi\'s arrival, kept as a narrative tradition about a possibly historical founder (I4 v1.16); enwiki places the actual beginning around 750.')
                        + ' Ends with Mangrai\'s capture of Lamphun (1292; enwiki\'s infobox gives 1281, the Thai chronicle date); Phraya Yi Ba fled to Lampang. ' + T_B[0] + 'first contemporary record the Old Mon steles of Lamphun (11th–13th century; King Sabbadhisiddhi 1213–1219), after the midpoint; the earlier kings are known from chronicles of the 15th–16th century.'),
            'note_zh': ('S3-G02-B3（S131）D5 ' + SW['D5'] + '：泰国北部南奔之孟人王国，依编年史（《佳玛黛维传》《胜者时鬘论》）为自罗涡北来之佳玛黛维女王所建。'
                        + ('起始约750年（D5 a）：英文维基“实际起始约在公元750年”；传统（名义）起始662年（《胜者时鬘论》），学者所推自7世纪至12世纪不等。' if SW['D5'] == 'a'
                           else '起始662年（D5 b），即《胜者时鬘论》所载佳玛黛维到来之年，作为关于可能真实之开国者之叙事传统保留（I4 v1.16）；英文维基以实际起始约在750年。')
                        + '1292年孟莱攻取南奔而止（英文维基信息框作1281年，即泰国编年史之年）；帕耶·伊巴逃往南邦。' + T_B[1] + '最早同时代记载为南奔之古孟文碑（11—13世纪；萨巴提悉提王1213—1219年），晚于中点；此前诸王见于15—16世纪之编年史。')}],
    phases=[P(HAR_START, 1000, 'Camadevi\'s line', '佳玛黛维王统',
              'From the foundation of Camadevi\'s kingdom at Lamphun (tradition): Mon kings in the art of the Dvaravati world, wars with Lavo and the Lawa of the north.',
              '自佳玛黛维于南奔立国（传说）起：属堕罗钵底艺术圈之孟人诸王，与罗涡及北方拉瓦人交战。'),
            P(1000, 1292, 'Lamphun Mon kingdom', '南奔孟人王国',
              'From the 11th century, when the art of Haripuñjaya diverges from Dvaravati (Sarasawadee Ongsakul\'s periods): the Old Mon steles, Ādityarāja\'s relic shrine and Sabbadhisiddhi\'s endowments (1213–1219), until Mangrai\'s conquest (1292).',
              '自11世纪起，哈里奔猜艺术与堕罗钵底分途（萨拉萨瓦迪·翁沙军之分期）：古孟文碑，阿迭多罗阇之舍利塔与萨巴提悉提之布施（1213—1219年），至孟莱征服（1292年）止。')],
    src='enwiki;britannica_thailand', reason='S3-G02-B3 (S131), S128 C025 add (R3 b, tested singly)')

if SW['D4'] == 'a':
    LAV1 = newp('lavo1', codes='THA', fields={'name_en': 'Lavo Kingdom', 'name_zh': '罗涡', 'qualifier_en': '11th–12th century', 'qualifier_zh': '11—12世纪'},
        spans=[{'start': 1052, 'end': 1181, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;britannica_lopburi;cliopatria',
                'note_en': 'S131 D4 a. Lavo (Lopburi) between the Khmer governors of Suryavarman I (c. 1005–1052) and Jayavarman VII\'s reconquest (1181): enwiki "Lavo Kingdom" — "in 1052, Lavo passed out of Angkorian control"; the Song records an embassy from Luohu (罗斛) in 1115 and Lavo "gained independence and sent tribute to China in 1155"; Cliopatria draws Lavo apart from the Khmer Empire 1056–1187. Suryavarman II\'s overlordship (1117–1155) is a phase: Lavo troops appear on the Angkor Wat reliefs and the local line continued (disputed). The later Lavo of the Yuan embassies (1289–1351, P00277) is a separate polity under §3.3 criterion 5 (an interruption of more than a century). Britannica and Coedès (cited in enwiki "History of Lopburi") treat Lopburi as a Khmer province from the 11th century to the late 13th. ' + T_A[0] + 'the Song embassy of 1115.',
                'note_zh': 'S131 D4 a。介于苏利耶跋摩一世之高棉总督（约1005—1052年）与阇耶跋摩七世再征服（1181年）之间之罗涡（华富里）：英文维基“罗涡王国”——“1052年罗涡脱离吴哥控制”；宋代记罗斛于1115年遣使，并于1155年“独立并向中国进贡”；Cliopatria于1056—1187年将罗涡与高棉帝国分绘。苏利耶跋摩二世之宗主时期（1117—1155年）作一阶段：吴哥窟浮雕有罗涡军队，本地王统延续（有争议）。元代遣使之后期罗涡（1289—1351年，P00277）依§3.3第5条另为一政权（中断逾百年）。大英百科与戈岱司（英文维基“华富里史”所引）以华富里自11世纪至13世纪末为高棉行省。' + T_A[1] + '1115年遣使于宋。'}],
        phases=[P(1052, 1117, 'Chandrachota to Dharmasokaraja I', '自旃陀罗绰多至达摩输迦罗阇一世',
                  'From the end of Angkorian control (1052): Chandrachota\'s line at Lopburi, the move of a royal seat south to Ayodhya (1080s), and the embassy of Luohu to the Song (1115).',
                  '自脱离吴哥控制（1052年）起：华富里之旃陀罗绰多王统，王座南迁阿约达（1080年代），罗斛遣使于宋（1115年）。'),
                P(1117, 1155, 'Angkorian overlordship', '吴哥宗主时期',
                  'From Suryavarman II\'s overlordship (1117): Lavo contingents in the Angkor Wat reliefs; whether Lopburi was governed or only tributary is disputed.',
                  '自苏利耶跋摩二世宗主（1117年）起：吴哥窟浮雕之罗涡军队；华富里系直辖抑或仅为朝贡，尚有争议。'),
                P(1155, 1181, 'Embassy of 1155 to the reconquest', '自1155年遣使至再征服',
                  'From Lavo\'s embassy to the Song (1155): Sri Dharmasokaraja II\'s kingdom, until Jayavarman VII took Lopburi (1181).',
                  '自罗涡遣使于宋（1155年）起：室利达摩输迦罗阇二世之国，至阇耶跋摩七世取华富里（1181年）止。')],
        src='enwiki;britannica_lopburi;cliopatria', reason='S131 D4 a: new polity (§3.3 criterion 5)')
else:
    LAV1 = None

# ------------------------------------------------------------------ 3. names
NAMES = [
    (SRI, 'alternative', 'Shilichadaluo', '室利差呾罗', '', '', 'Name in Xuanzang (648) and Yijing (675)', '玄奘（648年）与义净（675年）所记之名'),
    (SRI, 'historiographic', 'Piao', '骠国', '', '', 'The Pyu state of the Tang records (embassies of 802 and 807); its capital is identified with Sri Ksetra or Halin', '唐代史籍之骠国（802、807年遣使）；其都城或指室利差呾罗，或指汉林'),
    (SRI, 'alternative', 'Thayekhittaya', '德耶吉达亚', '', '', 'Burmese form of Sri Ksetra', '室利差呾罗之缅语读法'),
    (PAG, 'alternative', 'Arimaddanapura', '阿利摩陀那补罗', '', '', 'Classical Pali name of the capital, "the city that tramples on enemies"', '都城之巴利古名，意为“践敌之城”'),
    (PAG, 'historiographic', 'First Burmese Empire', '第一缅甸帝国', 1044, 1287, 'Historiographic name for the unified kingdom from Anawrahta', '自阿奴律陀起统一王国之史学名称'),
    (PAG, 'alternative', 'Mian', '缅', '', '', 'Name in the Song and Yuan records (Mian, from Mranma)', '宋元史籍之称（缅，源自Mranma）'),
    (SAG, 'alternative', 'Jeyyapura', '胜利城', '', '', 'Classical Pali name of Sagaing, "victorious city"', '实皆之巴利古名，意为“胜利之城”'),
    (WAI, 'alternative', 'Vesali', '毗舍离', '', '', 'Pali name of the capital', '都城之巴利名'),
    (LEM, 'historiographic', 'Launggyet', '朗吉', 1251, 1406, 'Name of the last dynasty and capital', '末代王朝与都城之名'),
    (LEM, 'historiographic', 'Pyinsa', '平沙', 818, 1103, 'Name of the first dynasty and capital', '首代王朝与都城之名'),
    (HAR, 'alternative', 'Hariphunchai', '哈利奔猜', '', '', 'Thai form of the name', '泰语读法'),
]
if THA and SW['D3'] == 'a':
    NAMES.append((THA, 'alternative', 'Suvannabhumi', '金地', '', '', 'Mon tradition\'s name for the kingdom ("land of gold")', '孟人传统所称之国名（“金地”）'))
if DVA:
    NAMES.append((DVA, 'alternative', 'To-lo-po-ti', '堕和罗', '', '', 'Chinese forms in the Tang records (堕罗钵底, 堕和罗, 独和罗)', '唐代史籍之汉译（堕罗钵底、堕和罗、独和罗）'))
NAMES.append((LAV, 'alternative', 'Luohu', '罗斛', '', '', 'Name in the Song and Yuan records', '宋元史籍之称'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source='enwiki;xintangshu222c_ws' if (pid in (SRI, DVA) and zh in ('骠国', '堕和罗')) else W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans
d.set_span(TAG, 1, source='enwiki;stargardt2016',
           note_en='A Pyu city-state of the first millennium CE at Tagaung on the upper Irrawaddy, which became part of the Pagan Empire c. 1050 (enwiki: c. 1055). The founding by Abhiyaza in 850 BCE and the two Tagaung dynasties are a legend first recorded in 1832 (Hmannan Yazawin); earlier chronicles do not mention Abhiyaza, so no ruler is attested (I4 v1.16: the polity starts with its archaeological state phase). Evidence tier C (I4 v1.24): no readable contemporary record; hierarchy: the northernmost walled Pyu centre, with Neolithic and Bronze Age antecedents; monuments: city walls and stupas of the Pyu period; administration: a walled city with a palace area named in tradition. Tier B before S131: corrected under T-C7 (no ruler in a contemporary or near-contemporary record).',
           note_zh='公元1千纪伊洛瓦底江上游太公之骠人城邦，约1050年并入蒲甘（英文维基：约1055年）。前850年阿毗罗阇建国及太公两朝之说为1832年《琉璃宫史》首载之传说；更早之编年史不载阿毗罗阇，故无可考之君主（I4 v1.16：政权自其考古所见之国家阶段起）。证据等级C（I4 v1.24）：无可释读的同时代记载；聚落层级：最北之骠人城池，有新石器与青铜时代先导；纪念性建筑：骠代城墙与佛塔；中央管理：传说中有宫区之城池。S131前为B级：依T-C7改正（同时代或近同时代记载中无君主）。')
d.set_span(SRI, 1, source='enwiki;apjrc2019;stargardt2016',
           note_en='The largest Pyu city, at Hmawza near Pyay (1,477–1,857 hectares within its walls), occupied from the first centuries CE (radiocarbon 50–200; Pyu cremations c. 270) and the premier Pyu city from the 7th century. The span runs from its kingdom phase (c. 300) to its decline in the 9th century, after the Nanzhao raids on the Pyu (832); the chronicle founding of 484 BCE is legendary. Xuanzang (648) and Yijing (675) name it Shilichadaluo; the Tang Piao embassies (802, 807) are usually ascribed to it. ' + T_A[0] + 'the Khin Ba silver casket naming the royal donors Sri Prabhuvarman and Sri Prabhudevi (5th–7th century; Pali and Pyu, Stargardt 2016 dates the reliquary to the 4th–6th century), before the midpoint (575); the urn inscriptions of the Vikrama kings follow (673–718).',
           note_zh='最大之骠城，在卑谬附近之莫莎（城内1477—1857公顷），自公元初数世纪有人居住（碳十四50—200年；约270年之骠人火葬），7世纪起为首要骠城。时段自其王国阶段（约300年）至南诏破骠（832年）后之9世纪衰落；前484年建城之说属传说。玄奘（648年）与义净（675年）称之为室利差呾罗；唐代骠国遣使（802、807年）一般归之于此。' + T_A[1] + '欣巴银函载王室施主室利·波罗普跋摩与室利·波罗普提婆（5—7世纪；巴利文与骠文，斯塔加特2016年定该舍利函为4—6世纪），早于中点（575年）；其后有毗讫罗摩诸王之骨灰瓮铭（673—718年）。')
if SW['D3'] == 'a':
    d.set_span(THA, 1, source='enwiki;aungthwin2005;stadtner2008',
               note_en='S131 D3 a. The Mon kingdom centred on Thaton on the Gulf of Martaban, probably formed in the 9th century (enwiki); Mon tradition\'s 59 kings from the Buddha\'s time are legendary. Ends with Anawrahta\'s conquest (siege of three months; 17 May 1057 in the chronicles). Aung-Thwin (2005) finds no contemporary evidence of an early Mon polity in Lower Burma or of the conquest, which he reads as a post-Pagan legend; Stadtner (2008) points to the Mon inscriptions at and around Thaton. Kept as disputed. ' + T_B[0] + 'no contemporary record names the kingdom or King Manuha; the 11th-century Old Mon inscriptions at Thaton and the Burmese chronicles are later.',
               note_zh='S131 D3 a。以马达班湾畔直通为中心之孟人王国，约形成于9世纪（英文维基）；孟人传说自佛陀时代59王属传说。以阿奴律陀征服而止（围城三月；编年史作1057年5月17日）。昂杜温（2005年）认为下缅甸并无早期孟人政权亦无此征服之同时代证据，视之为蒲甘以后之传说；斯塔德纳（2008年）举直通及其附近之孟文碑铭为证。存疑保留。' + T_B[1] + '无同时代记载载此国或摩奴哈王；直通之11世纪古孟文碑与缅甸编年史均较晚。')
PAG_END = 1297 if SW['D1'] == 'a' else 1287
d.set_span(PAG, 1, end=PAG_END, source='enwiki;britannica_myanmar', drop_phases=True,
           note_en=('From the fortification of Pagan by Pyinbya (849, chronicle date; the oldest radiocarbon dates at Pagan point to c. 980 and c. 1020) to '
                    + ('the deposition of Kyawswa by the Myinsaing brothers (17 December 1297; S131 D1 a): after Narathihapate\'s death (1287) and an interregnum, Kyawswa (1289–1297) ruled the rump kingdom, recognised by the Yuan as a vassal (20 March 1297). Britannica dates Pagan 849–c. 1300.' if SW['D1'] == 'a'
                       else 'the acknowledgement of Mongol suzerainty and Narathihapate\'s assassination (1287; S131 D1 b); Kyawswa\'s rump kingdom (1289–1297) is not counted. Nominally continued until 1297.'))
                    + ' ' + T_A[0] + 'the inscriptions of Nyaung-u Sawrahan and Kunhsaw Kyaunghpyu (10th century), before the midpoint; verified history begins with Anawrahta (1044).',
           note_zh=('自彬比亚筑蒲甘城（849年，编年史年代；蒲甘最早之碳十四测年约在980年与1020年）至'
                    + ('敏象三兄弟废觉苏瓦（1297年12月17日；S131 D1 a）：那腊西哈帕德死（1287年）及空位之后，觉苏瓦（1289—1297年）统治残余王国，为元朝认可为藩属（1297年3月20日）。大英百科定蒲甘为849—约1300年。' if SW['D1'] == 'a'
                       else '承认蒙古宗主权及那腊西哈帕德遇刺（1287年；S131 D1 b）；觉苏瓦之残余王国（1289—1297年）不计。名义上延续至1297年。')
                    + T_A[1] + '娘乌·索拉汉与昆绍·江白之碑铭（10世纪），早于中点；可信历史始于阿奴律陀（1044年）。'))
d.set_span(MYI, 1, source=W,
           note_en='From the Myinsaing brothers\' deposition of Kyawswa of Pagan (17 December 1297) to the foundation of Pinya by Thihathu (7 February 1313). The three brothers ruled as co-regents with a puppet king at Pagan (Saw Hnit, from 1299); they repelled the second Mongol invasion (1300–1301) and Thihathu proclaimed himself king (1309). ' + T_A[0] + 'the brothers\' inscriptions (1297 onwards).',
           note_zh='自敏象三兄弟废蒲甘觉苏瓦（1297年12月17日）至底哈都建彬牙（1313年2月7日）。三兄弟共同摄政，于蒲甘立傀儡王（苏尼，1299年起）；击退第二次蒙古入侵（1300—1301年），底哈都于1309年自立为王。' + T_A[1] + '三兄弟之碑铭（1297年起）。')
d.set_span(PIN, 1, source=W,
           note_en='From Thihathu\'s foundation of Pinya as the de jure successor of Pagan (7 February 1313) to Thado Minbya\'s seizure of the devastated capital after the Maw raids (1364) and the foundation of Ava (26 February 1365). Sagaing broke away in 1315–1317 (formally 1325). ' + T_A[0] + 'inscriptions checked by Than Tun and Luce.',
           note_zh='自底哈都建彬牙为蒲甘之法统继承者（1313年2月7日）至孟卯掠后他拖弥婆夺取残破之都城（1364年）及阿瓦建立（1365年2月26日）。实皆于1315—1317年分离（1325年正式）。' + T_A[1] + '丹吞与卢斯所核碑铭。')
d.set_span(SAG, 1, source=W,
           note_en='From Saw Yun\'s proclamation of autonomy at Sagaing (15 May 1315; de facto 1315–1317, formal secession 1325) to Thado Minbya\'s seizure of Sagaing after the Maw sack (1364) and the foundation of Ava (26 February 1365). ' + T_A[0] + 'inscriptions of the period.',
           note_zh='自苏云于实皆宣布自治（1315年5月15日；1315—1317年事实分离，1325年正式脱离）至孟卯攻破实皆后他拖弥婆据之（1364年）及阿瓦建立（1365年2月26日）。' + T_A[1] + '同期碑铭。')

# Lavo (D4)
LAVN = {
 'a': ('S131 D4 a. The Lavo (Luohu, 罗斛) of the Yuan records: Lopburi "became detached from Cambodia" at the end of the 13th century and sent embassies to China from 1289 to 1299 (Coedès, cited in enwiki "History of Lopburi"; enwiki "Lavo Kingdom": independence after the weak rule at Angkor in the 1280s). Merged into Ayutthaya at its foundation (1351); Ramesuan ruled Lopburi for Ayutthaya until 1388. The earlier Lavo (1052–1181) is a separate polity (§3.3 criterion 5); before c. 1005 Lavapura was a centre of Dvaravati. Traditional (nominal) start: 648 (Kalavarnadisharaja, Northern Chronicle). ' + T_A[0] + 'the embassy to the Yuan of 1289.',
       'S131 D4 a。元代史籍之罗斛：华富里于13世纪末“脱离柬埔寨”，1289至1299年遣使中国（戈岱司，英文维基“华富里史”所引；英文维基“罗涡王国”：1280年代吴哥衰弱后独立）。阿瑜陀耶建立时并入（1351年）；拉梅萱为阿瑜陀耶治华富里至1388年。早期罗涡（1052—1181年）另为一政权（§3.3第5条）；约1005年前罗涡城为堕罗钵底之一中心。传统（名义）起始：648年（迦罗婆那提沙罗阇，北方编年史）。' + T_A[1] + '1289年遣使于元。'),
 'b': ('S131 D4 b. Lavo (Lopburi) from the end of Suryavarman I\'s governors (1052; enwiki "Lavo Kingdom") to its merger into Ayutthaya (1351), counted in one span: the Angkorian periods (1117–1155 under Suryavarman II, 1181–1218 under Jayavarman VII) are phases of overlordship, not interruptions (disputed: Britannica and Coedès treat Lopburi as a Khmer province from the 11th century to the late 13th). Song embassies 1115 and 1155, Yuan embassies 1289–1299. Traditional (nominal) start: 648. ' + T_A[0] + 'the Song embassy of 1115.',
       'S131 D4 b。罗涡（华富里）自苏利耶跋摩一世之总督时期结束（1052年；英文维基“罗涡王国”）至并入阿瑜陀耶（1351年），计为一个时段：吴哥时期（1117—1155年苏利耶跋摩二世，1181—1218年阇耶跋摩七世）作宗主阶段而非中断（有争议：大英百科与戈岱司以华富里自11世纪至13世纪末为高棉行省）。1115、1155年遣使于宋，1289—1299年遣使于元。传统（名义）起始：648年。' + T_A[1] + '1115年遣使于宋。'),
 'c': ('S131 D4 c (legacy span kept). Lavo from its traditional foundation (648, Kalavarnadisharaja) to its merger into Ayutthaya (1351); the Khmer periods (c. 1005–1052, 1117–1155, 1181–1218) are not separated (disputed: Britannica and Coedès treat Lopburi as a Khmer province from the 11th century to the late 13th). Lavapura was one of the centres of Dvaravati before the 11th century. ' + T_B[0] + 'the early kings are known from the Northern Chronicle; contemporary records (Khmer inscriptions at Lopburi, Song embassies 1115 and 1155) come after the midpoint.',
       'S131 D4 c（保留原时段）。罗涡自传统建国（648年，迦罗婆那提沙罗阇）至并入阿瑜陀耶（1351年）；高棉时期（约1005—1052、1117—1155、1181—1218年）未分出（有争议：大英百科与戈岱司以华富里自11世纪至13世纪末为高棉行省）。11世纪前罗涡城为堕罗钵底诸中心之一。' + T_B[1] + '早期诸王见于北方编年史；同时代记载（华富里高棉文碑、1115与1155年遣使于宋）晚于中点。')}
LAV_START = {'a': 1289, 'b': 1052, 'c': 648}[SW['D4']]
d.set_span(LAV, 1, start=LAV_START, start_precision='circa' if SW['D4'] != 'c' else '', certainty='disputed', drop_phases=True,
           source='enwiki;britannica_lopburi;cliopatria', note_en=LAVN[SW['D4']][0], note_zh=LAVN[SW['D4']][1])
if SW['D4'] == 'c':
    d.set_polity(LAV, evidence_tier='B', source='enwiki;britannica_lopburi')
else:
    d.set_polity(LAV, evidence_tier='A', source='enwiki;britannica_lopburi')
if SW['D3'] == 'b':
    d.remove_polity(THA, reason_en='S131 D3 b: no contemporary evidence of a Mon polity at Thaton before Pagan (Aung-Thwin 2005); recorded as non_polity',
                    reason_zh='S131 D3 b：蒲甘以前直通并无孟人政权之同时代证据（昂杜温2005年）；记为非政权', source='enwiki;aungthwin2005')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

rp(TAG, [P(100, 1050, 'Pyu city of Tagaung', '骠城太公',
           'Long phase: no datable turning point. From the Pyu city-state\'s emergence (early centuries CE): the northernmost walled Pyu centre on the upper Irrawaddy, until it became part of Pagan.',
           '长阶段：无可确定年份之转折点。自骠人城邦兴起（公元初数世纪）起：伊洛瓦底江上游最北之骠人城池，至并入蒲甘止。')], 'enwiki;stargardt2016')
rp(SRI, [P(300, 640, 'Varman kings', '跋摩诸王',
           'Long phase: no datable turning point. From the kingdom phase of the city (c. 300): kings with the dynastic name Varman (the Khin Ba casket of Sri Prabhuvarman), the golden Pali text and the great stupas.',
           '长阶段：无可确定年份之转折点。自城邦之王国阶段（约300年）起：王号“跋摩”之诸王（室利·波罗普跋摩之欣巴银函），金叶巴利经与大佛塔。'),
         P(640, 739, 'Vikrama dynasty', '毗讫罗摩王朝',
           'From the epoch of the Pyu calendar (638, launched in 640), attributed to the Vikrama dynasty: the urn inscriptions of Suriya, Hari and Siha Vikrama (688–718) and the visits recorded by Xuanzang and Yijing.',
           '自骠历纪元（638年，640年颁行）起，一般归之于毗讫罗摩王朝：苏利耶、诃利、僧诃毗讫罗摩之骨灰瓮铭（688—718年），玄奘与义净之记载。'),
         P(739, 850, 'From Duttabaung to the Nanzhao raids', '自杜达保至南诏之侵',
           'From the second dynasty founded by Duttabaung (739, chronicle date): the Piao embassies to the Tang (802, 807), the Nanzhao raids on the Pyu (832) and the city\'s decline.',
           '自杜达保建第二王朝（739年，编年史年代）起：骠国遣使于唐（802、807年），南诏破骠（832年），城邦衰落。')], 'enwiki;apjrc2019')
if SW['D3'] == 'a':
    rp(THA, [P(850, 1057, 'Mon kingdom of Thaton', '直通孟人王国',
               'Long phase: no datable turning point. From the 9th century: a Mon port on the Gulf of Martaban trading with South India and Sri Lanka, until Anawrahta\'s conquest of Thaton (1057).',
               '长阶段：无可确定年份之转折点。自9世纪起：马达班湾畔与南印度、斯里兰卡贸易之孟人港国，至阿奴律陀征服直通（1057年）止。')], 'enwiki;aungthwin2005')
PAG_PH = [
    P(849, 1044, 'Early Pagan', '早期蒲甘',
      'Long phase: no datable turning point. From the fortification of Pagan (849, chronicle): a Mranma principality in the dry zone among the Pyu cities; kings known from the chronicles, two from inscriptions.',
      '长阶段：无可确定年份之转折点。自筑蒲甘城（849年，编年史）起：骠城之间干旱区之缅人公国；诸王见于编年史，二王见于碑铭。'),
    P(1044, 1084, 'Anawrahta and Saw Lu', '阿奴律陀与苏卢',
      'From Anawrahta\'s accession (1044): the unification of the Irrawaddy valley, the conquest of Thaton (1057), Theravada Buddhism and the Kyaukse irrigation works.',
      '自阿奴律陀即位（1044年）起：统一伊洛瓦底江流域，征服直通（1057年），推行上座部佛教，兴修皎施水利。'),
    P(1084, 1174, 'Kyansittha to Naratheinkha', '自江喜陀至那腊丁卡',
      'From Kyansittha\'s accession (1084): the Ananda temple, the Myazedi inscription in four languages (1113) and Sithu I\'s long reign.',
      '自江喜陀即位（1084年）起：阿难陀寺，四语妙齐提碑（1113年），悉都一世之长期在位。'),
    P(1174, 1235, 'Sithu II and Htilominlo', '悉都二世与提洛明洛',
      'From Sithu II\'s accession (1174): the widest extent of the kingdom, the Sinhalese Theravada reform, the Burmese script in general use and the great temples of the 13th century.',
      '自悉都二世即位（1174年）起：王国疆域最广，僧伽罗系上座部改革，缅文通行，13世纪之大寺。'),
    P(1235, 1287, 'Kyaswa to Narathihapate', '自觉苏瓦至那腊西哈帕德',
      'From Kyaswa\'s accession (1235): growing tax-free religious estates, and the first Mongol invasion of Burma (1277–1287) ending with Narathihapate\'s assassination.',
      '自觉苏瓦即位（1235年）起：免税宗教田产日增，第一次蒙古侵缅（1277—1287年），以那腊西哈帕德遇刺告终。')]
if SW['D1'] == 'a':
    PAG_PH.append(P(1287, 1297, 'Reign of Kyawswa', '觉苏瓦在位时期',
                    'From the first Mongol invasion\'s end and Narathihapate\'s death (1287): an interregnum, then Kyawswa\'s rump kingdom at Pagan as a Yuan vassal, until the Myinsaing brothers deposed him (1297).',
                    '自第一次蒙古侵缅结束、那腊西哈帕德死（1287年）起：空位，其后觉苏瓦于蒲甘之残余王国为元朝藩属，至敏象三兄弟废之（1297年）止。'))
rp(PAG, PAG_PH, 'enwiki;britannica_myanmar')
rp(MYI, [P(1297, 1303, 'Myinsaing regency and the Mongol war', '敏象摄政与蒙古之战',
           'Short phase: the regency to the end of the Mongol threat. From the deposition of Kyawswa (1297): the three brothers\' co-regency, the second Mongol invasion of Burma (1300–1301) and the Mongol withdrawal (1303).',
           '短阶段：摄政至蒙古威胁解除。自废觉苏瓦（1297年）起：三兄弟共同摄政，第二次蒙古侵缅（1300—1301年），蒙古撤军（1303年）。'),
         P(1303, 1313, 'Unification of central Burma', '统一缅甸中部',
           'From the Mongol withdrawal from Upper Burma (1303): central Burma from Tagaung to Prome under the brothers, Thihathu\'s proclamation as king (1309) and the move to Pinya.',
           '自蒙古撤出上缅甸（1303年）起：三兄弟统辖自太公至卑谬之缅甸中部，底哈都称王（1309年），迁都彬牙。')])
rp(PIN, [P(1313, 1325, 'Reign of Thihathu', '底哈都在位时期',
           'From the foundation of Pinya (1313): Thihathu as heir of Pagan, and the breakaway of Sagaing under his son Saw Yun (1315–1317).',
           '自建彬牙（1313年）起：底哈都以蒲甘继承者自居，其子苏云据实皆分离（1315—1317年）。'),
         P(1325, 1344, 'Uzana I and the regency', '乌扎那一世与摄政',
           'From Uzana I\'s accession (1325): his rivalry with his half-brother Kyawswa, Sagaing\'s formal secession and Sithu\'s regency (1340–1344).',
           '自乌扎那一世即位（1325年）起：与异母弟觉苏瓦相争，实皆正式脱离，悉都摄政（1340—1344年）。'),
         P(1344, 1365, 'Kyawswa I to the fall of Pinya', '自觉苏瓦一世至彬牙之亡',
           'From Kyawswa I\'s accession (1344): a brief return of central authority, then the Maw raids (1358–1364), Toungoo\'s breakaway and Thado Minbya\'s seizure of Pinya.',
           '自觉苏瓦一世即位（1344年）起：中央权威短暂恢复，其后孟卯入侵（1358—1364年），东吁分离，他拖弥婆夺取彬牙。')])
rp(SAG, [P(1315, 1335, 'Saw Yun and Tarabya I', '苏云与德拉勃一世',
           'From Saw Yun\'s proclamation at Sagaing (1315): the war for autonomy against Pinya (1315–1317), formal secession (1325) and Tarabya I\'s reign.',
           '自苏云于实皆宣布自治（1315年）起：对彬牙之自治战争（1315—1317年），正式脱离（1325年），德拉勃一世在位。'),
         P(1335, 1365, 'Court rule and the Maw raids', '权臣当政与孟卯入侵',
           'From Shwetaungtet\'s accession (1335): weak kings under the court led by Nanda Pakyan, alliance with Pinya, the Maw raids (1356–1364) and Thado Minbya\'s seizure of Sagaing.',
           '自瑞东德即位（1335年）起：南达巴坚为首之朝臣控制弱主，与彬牙结盟，孟卯入侵（1356—1364年），他拖弥婆据实皆。')])
if SW['D4'] == 'a':
    rp(LAV, [P(1289, 1351, 'Lavo of the Yuan embassies', '元代遣使之罗斛',
               'From Lavo\'s first embassy to the Yuan (1289): a kingdom at Lopburi detached from Angkor, with five embassies to 1299, until it joined Ayutthaya (1351).',
               '自罗斛首次遣使于元（1289年）起：脱离吴哥之华富里王国，至1299年遣使五次，至并入阿瑜陀耶（1351年）止。')], 'enwiki;britannica_lopburi')
elif SW['D4'] == 'b':
    rp(LAV, [P(1052, 1117, 'Chandrachota to Dharmasokaraja I', '自旃陀罗绰多至达摩输迦罗阇一世',
               'From the end of Angkorian control (1052): Chandrachota\'s line at Lopburi and the embassy of Luohu to the Song (1115).', '自脱离吴哥控制（1052年）起：华富里之旃陀罗绰多王统，罗斛遣使于宋（1115年）。'),
             P(1117, 1155, 'Angkorian overlordship of Suryavarman II', '苏利耶跋摩二世之宗主时期',
               'From Suryavarman II\'s overlordship (1117): Lavo contingents in the Angkor Wat reliefs (disputed: governed or tributary).', '自苏利耶跋摩二世宗主（1117年）起：吴哥窟浮雕之罗涡军队（有争议：直辖抑或朝贡）。'),
             P(1155, 1181, 'Embassy of 1155 to the reconquest', '自1155年遣使至再征服',
               'From Lavo\'s embassy to the Song (1155): Sri Dharmasokaraja II\'s kingdom until Jayavarman VII\'s reconquest (1181).', '自罗涡遣使于宋（1155年）起：室利达摩输迦罗阇二世之国，至阇耶跋摩七世再征服（1181年）止。'),
             P(1181, 1218, 'Angkorian overlordship of Jayavarman VII', '阇耶跋摩七世之宗主时期',
               'From Jayavarman VII\'s reconquest (1181): Lopburi under a Khmer prince (Nripendravarman), disputed as province or vassal.', '自阇耶跋摩七世再征服（1181年）起：高棉王子（那哩宾陀罗跋摩）治华富里，属行省抑或藩属尚有争议。'),
             P(1218, 1289, 'After Jayavarman VII', '阇耶跋摩七世以后',
               'From Jayavarman VII\'s death (1218): kings linked to Phraek Si Racha, and Sukhothai\'s rise in the north.', '自阇耶跋摩七世卒（1218年）起：与帕叻室利拉差相关之诸王，北方素可泰兴起。'),
             P(1289, 1351, 'Lavo of the Yuan embassies', '元代遣使之罗斛',
               'From the first embassy to the Yuan (1289): five embassies to 1299, until Lavo joined Ayutthaya (1351).', '自首次遣使于元（1289年）起：至1299年遣使五次，至并入阿瑜陀耶（1351年）止。')], 'enwiki;britannica_lopburi')
else:
    rp(LAV, [P(648, 1001, 'Lavapura', '罗涡城时期',
               'Long phase: no datable turning point. From the traditional foundation (648): Lavapura as a Mon centre of the Dvaravati world.', '长阶段：无可确定年份之转折点。自传统建国（648年）起：作为堕罗钵底世界孟人中心之罗涡城。'),
             P(1001, 1052, 'Khmer governors', '高棉总督时期',
               'From Suryavarman I\'s conquest (c. 1001–1005): Lopburi under Khmer governors such as Lakshmipativarman.', '自苏利耶跋摩一世征服（约1001—1005年）起：拉克希米帕提跋摩等高棉总督治华富里。'),
             P(1052, 1181, 'Embassies to the Song', '遣使于宋时期',
               'From the end of Angkorian control (1052): the Luohu embassies to the Song (1115, 1155).', '自脱离吴哥控制（1052年）起：罗斛遣使于宋（1115、1155年）。'),
             P(1181, 1351, 'Jayavarman VII to Ayutthaya', '自阇耶跋摩七世至阿瑜陀耶',
               'From Jayavarman VII\'s reconquest (1181): Khmer overlordship, the Yuan embassies (1289–1299) and the merger into Ayutthaya (1351).', '自阇耶跋摩七世再征服（1181年）起：高棉宗主，遣使于元（1289—1299年），并入阿瑜陀耶（1351年）。')], 'enwiki;britannica_lopburi')

NEWP = tuple(x for x in (HAL, BEI, WAI, LEM, DVA, HAR, LAV1) if x)
for pid in NEWP:
    PH[pid] = [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OLD = tuple(x for x in (TAG, SRI, THA if SW['D3'] == 'a' else None, LAV, PAG, MYI, PIN, SAG) if x)

# ------------------------------------------------------------------ 6. RULERS (enwiki "List of Burmese monarchs", "List of Arakanese monarchs", the ruler tables of
#     "Lavo Kingdom", "Haripuñjaya", "Sri Ksetra kingdom"; the polity articles; Xin Tangshu ch. 222c for the Piao king; about 75 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
def drop(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src)

# --- Sri Ksetra (enwiki "Sri Ksetra kingdom" § Royal names: urn inscriptions, Standard Pyu Era; apjrc2019; Xin Tangshu ch. 222c)
URN = ('Date of death on a stone burial urn outside the walls (Blagden 1917), read in the Standard Pyu Era (from 638); the Early Pyu Era reading would put it in the 2nd century CE', '城外石骨灰瓮所载卒年（布拉格登1917年），按标准骠历（自638年起）读；如按早期骠历则在公元2世纪')
add(SRI, 'Sri Prabhuvarman', '室利·波罗普跋摩', 550, '', sp='century', ep='unknown', cert='probable', src='enwiki;apjrc2019',
    nen='Royal donor named with Queen Sri Prabhudevi on the Khin Ba silver casket (5th–7th century; Varman dynasty)', nzh='与王后室利·波罗普提婆同载于欣巴银函之王室施主（5—7世纪；跋摩王朝）')
add(SRI, 'Suriya Vikrama', '苏利耶·毗讫罗摩', 673, 688, sp='circa', cert='disputed', alt_en='Thuriya Wikyama', alt_zh='杜利亚·威嘉玛', src='enwiki;apjrc2019', nen=URN[0] + ' (July 688)', nzh=URN[1] + '（688年7月）')
add(SRI, 'Hari Vikrama', '诃利·毗讫罗摩', 688, 695, cert='disputed', alt_en='Hayi Wikyama', alt_zh='哈伊·威嘉玛', src='enwiki;apjrc2019', nen=URN[0] + ' (13 April 695)', nzh=URN[1] + '（695年4月13日）')
add(SRI, 'Siha Vikrama', '僧诃·毗讫罗摩', 695, 718, cert='disputed', alt_en='Thiha Wikyama', alt_zh='提哈·威嘉玛', src='enwiki;apjrc2019', nen=URN[0] + ' (8 April 718)', nzh=URN[1] + '（718年4月8日）')
add(SRI, 'Duttabaung', '杜达保', 739, '', ep='unknown', cert='disputed',
    nen='Founder of the second Sri Ksetra dynasty on 25 March 739 in the chronicles (enwiki infobox); the chronicles also make him a king of the 5th century BCE', nzh='编年史作739年3月25日建室利差呾罗第二王朝（英文维基信息框）；编年史又以其为前5世纪之王')
add(SRI, 'Yongqiang', '雍羌', 802, 802, sp='floruit', ep='floruit', cert='probable', src='enwiki;xintangshu222c_ws',
    nen='King of Piao who sent his brother Shunantuo, lord of Xiliyi, with musicians to Chang\'an (802; Xin Tangshu ch. 222c); identified with Sri Ksetra by most scholars', nzh='骠国王，遣弟悉利移城主舒难陀献其国乐于长安（802年；《新唐书》卷222下）；多数学者以为即室利差呾罗')

# --- Thaton (D3 a)
if SW['D3'] == 'a':
    add(THA, 'Manuha', '摩奴哈', 1057, 1057, sp='floruit', ep='floruit', cert='disputed', src='enwiki;aungthwin2005',
        nen='Surrendered to Anawrahta after a three-month siege (17 May 1057, chronicles); Manuha temple at Myinkaba (1067) attributed to him; Aung-Thwin (2005) reads the story as legend',
        nzh='围城三月后降于阿奴律陀（1057年5月17日，编年史）；敏卡巴之摩奴哈寺（1067年）传为其所建；昂杜温（2005年）以为传说')

# --- Pagan (enwiki "List of Burmese monarchs": early kings per Zatadawbon Yazawin; the empire per the chronicles and inscriptions)
ZT = ('Reign per Zatadawbon Yazawin; Maha Yazawin', '在位年份据《王统史》；《大史》作')
EARLY = {'R006292': ('846–858; Hmannan 846–878. Fortified Pagan in 849 (Hmannan)', '846—858年；《琉璃宫史》846—878年。849年筑蒲甘城（《琉璃宫史》）'),
         'R006293': ('858–876; Hmannan 878–906', '858—876年；《琉璃宫史》878—906年'),
         'R006294': ('876–901; Hmannan 906–915. A usurper', '876—901年；《琉璃宫史》906—915年。篡位者'),
         'R006295': ('901–917; Hmannan 915–931', '901—917年；《琉璃宫史》915—931年'),
         'R006296': ('917–950; Hmannan 931–964. A usurper; attested in an inscription', '917—950年；《琉璃宫史》931—964年。篡位者；见于碑铭'),
         'R006297': ('950–971; Hmannan 964–986. Son of Tannet; attested in an inscription', '950—971年；《琉璃宫史》964—986年。丹内特之子；见于碑铭'),
         'R006298': ('971–977; Hmannan 986–992', '971—977年；《琉璃宫史》986—992年'),
         'R006299': ('977–1002; Hmannan 992–1017. Killed by Anawrahta in single combat (1044)', '977—1002年；《琉璃宫史》992—1017年。1044年为阿奴律陀单挑所杀')}
for rid, (en, zh) in EARLY.items():
    R(rid, certainty='probable' if rid in ('R006296', 'R006297') else 'disputed', note_en=ZT[0] + ' ' + en, note_zh=ZT[1] + zh,
      reason='checked against the enwiki table (Zatadawbon dates kept; alternatives in the note)')
R('R006300', note_en='11 August 1044 – 11 April 1077; crowned 16 December 1044. "Historically verifiable Burmese history begins with his accession" (enwiki)', note_zh='1044年8月11日—1077年4月11日；1044年12月16日加冕。“可证之缅甸历史始于其即位”（英文维基）', reason='checked')
R('R006301', note_en='11 April 1077 – c. 21 April 1084; killed after the Yamankan rebellion', note_zh='1077年4月11日—约1084年4月21日；耶曼甘之乱后被杀', reason='checked')
R('R006302', note_en='21 April 1084 – 1112/13; half-brother of Saw Lu', note_zh='1084年4月21日—1112/13年；苏卢之异母兄', reason='checked')
R('R006303', alt_name_en='Sithu I', alt_name_zh='悉都一世', note_en='1112/13–1167; grandson of Kyansittha', note_zh='1112/13—1167年；江喜陀之外孙', reason='checked; alternative name (enwiki list)')
add(PAG, 'Min Shin Saw', '敏欣苏', 1167, 1167, cert='probable', nen='Consecrated king in 1167 and killed the same day by his brother Narathu (enwiki list)', nzh='1167年受灌顶为王，同日为其弟那腊图所杀（英文维基列表）')
R('R006304', note_en='1167 – c. February 1171', note_zh='1167—约1171年2月', reason='checked')
R('R006305', certainty='probable', note_en='c. February 1171 – c. May 1174; G. H. Luce does not recognise him and proposes an interregnum 1165–1174, which is questioned', note_zh='约1171年2月—约1174年5月；卢斯不承认其在位，提出1165—1174年空位之说，此说受质疑', reason='checked; Luce\'s alternative noted')
R('R006306', alt_name_en='Sithu II', alt_name_zh='悉都二世', note_en='c. May 1174 – 18 August 1211', note_zh='约1174年5月—1211年8月18日', reason='checked; alternative name (enwiki list)')
R('R006307', note_en='18 August 1211 – 19 July 1235', note_zh='1211年8月18日—1235年7月19日', reason='checked')
add(PAG, 'Naratheinga Uzana', '那腊丁卡·乌扎那', 1231, 1235, title='title.regent', role='regent', sp='circa', cert='disputed',
    nen='Regent for his father Htilominlo, c. 1231?/35–1235 (enwiki list); proposed by Luce and not universally accepted', nzh='为其父提洛明洛摄政，约1231?/35—1235年（英文维基列表）；卢斯所提，未获公认')
R('R006308', note_en='19 July 1235 – c. May 1251', note_zh='1235年7月19日—约1251年5月', reason='checked')
R('R006309', note_en='c. May 1251 – c. 6 May 1256', note_zh='约1251年5月—约1256年5月6日', reason='checked')
R('R006310', note_en='6 May 1256 – 1 July 1287; fled before the Mongols and was assassinated at Prome', note_zh='1256年5月6日—1287年7月1日；避蒙古而出奔，于卑谬遇害', reason='checked')
if SW['D1'] == 'a':
    add(PAG, 'Kyawswa', '觉苏瓦', 1289, 1297, cert='certain', src='enwiki;britannica_myanmar',
        nen='30 May 1289 – 17 December 1297; recognised by the Yuan as a vassal (20 March 1297); deposed by the Myinsaing brothers (enwiki list)', nzh='1289年5月30日—1297年12月17日；元朝认可为藩属（1297年3月20日）；为敏象三兄弟所废（英文维基列表）')

# --- Myinsaing (enwiki "List of Burmese monarchs"; "Myinsaing Kingdom")
CO = ('Co-regent with his brothers (enwiki: "founders, brothers and co-regents")', '与兄弟共同摄政（英文维基：“开国者，兄弟，共同摄政”）')
R('R012989', note_en=CO[0] + '; died 13 April 1310 (inscription)', note_zh=CO[1] + '；1310年4月13日卒（碑铭）', reason='checked (1297–1310)')
R('R012990', end_precision='circa', note_en=CO[0] + '; died 1312/13, before 7 February 1313', note_zh=CO[1] + '；1312/13年卒，早于1313年2月7日', reason='checked; end circa')
R('R012991', note_en=CO[0] + '; proclaimed himself king (20 October 1309); founded Pinya (7 February 1313)', note_zh=CO[1] + '；1309年10月20日自立为王；1313年2月7日建彬牙', reason='checked')
add(MYI, 'Saw Hnit', '苏尼', 1299, 1313, cert='probable', ep='circa',
    nen='Son of Kyawswa, placed on the throne at Pagan by the brothers (8 May 1299) as a nominal king; he lived at Pagan as a governor until 1325', nzh='觉苏瓦之子，1299年5月8日为三兄弟立于蒲甘为名义之王；其后以总督身份居蒲甘至1325年')

# --- Pinya (enwiki list; dates checked by Than Tun and Luce)
for rid, en, zh in [('R013095', '7 February 1313 – c. February 1325', '1313年2月7日—约1325年2月'),
                    ('R013096', 'c. February 1325 – 1 September 1340; son of Kyawswa of Pagan, adopted by Thihathu', '约1325年2月—1340年9月1日；蒲甘觉苏瓦之子，底哈都之养子'),
                    ('R013097', '1 September 1340 – 29 March 1344', '1340年9月1日—1344年3月29日'),
                    ('R023512', '12 December 1350 – 19 March 1359', '1350年12月12日—1359年3月19日'),
                    ('R013100', 'June – September 1364', '1364年6月—9月')]:
    R(rid, note_en=en, note_zh=zh, reason='checked against the enwiki list')
R('R013098', alt_name_en='Thihathu II', alt_name_zh='底哈都二世', note_en='29 March 1344 – 12 December 1350; nephew and son-in-law of Uzana I', note_zh='1344年3月29日—1350年12月12日；乌扎那一世之侄与婿', reason='checked; alternative name')
R('R013099', alt_name_en='Thihathu III', alt_name_zh='底哈都三世', note_en='19 March 1359 – June 1364; aided the Maw attack on Sagaing (1363–1364)', note_zh='1359年3月19日—1364年6月；助孟卯攻实皆（1363—1364年）', reason='checked; alternative name')

# --- Sagaing (enwiki list)
R('R013108', note_en='15 May 1315 – 5 February 1327; son of Thihathu', note_zh='1315年5月15日—1327年2月5日；底哈都之子', reason='checked')
R('R013109', note_en='5 February 1327 – 1335/36', note_zh='1327年2月5日—1335/36年', reason='checked')
R('R013110', end='1339', end_precision='circa', note_en='1335/36 – c. August 1339; king under the court of Nanda Pakyan', note_zh='1335/36年—约1339年8月；南达巴坚当政下之王', reason='end 1335 -> 1339 (enwiki list)')
R('R013111', start='1339', end='1349', start_precision='circa', end_precision='circa', alt_name_en='Kyaswa of Sagaing', alt_name_zh='实皆觉苏瓦', note_en='c. August 1339 – c. March 1349; son of Saw Yun', note_zh='约1339年8月—约1349年3月；苏云之子', reason='1335–1339 -> 1339–1349 (enwiki list)')
d.rename_ruler('R013112', name_en='Nawrahta Minye', name_zh='那腊塔敏耶', alt_name_en='Anawrahta I', alt_name_zh='阿那律陀一世', reason='name per the enwiki list (legacy "Anawrahta I")', source=W)
R('R013112', start='1349', end='1349', start_precision='circa', end_precision='circa', note_en='c. April – c. November 1349; brother of Kyaswa', note_zh='约1349年4月—约1349年11月；觉苏瓦之弟', reason='1339–1349 -> 1349 (enwiki list)')
R('R013113', start_precision='circa', note_en='c. November 1349 – 23 February 1352', note_zh='约1349年11月—1352年2月23日', reason='checked')
d.rename_ruler('R013114', name_en='Minbyauk Thihapate', name_zh='敏标·提哈帕德', alt_name_en='Thihapate', alt_name_zh='提哈帕德', reason='name per the enwiki list', source=W)
R('R013114', note_en='23 February 1352 – April 1364; brother-in-law of Tarabya II; Sagaing sacked by the Maw (April 1364)', note_zh='1352年2月23日—1364年4月；德拉勃二世之姊妹夫；1364年4月孟卯破实皆', reason='checked')

# --- Lavo (D4; enwiki "Lavo Kingdom" ruler tables: the legacy rows R004911–R004918 are the Xian/Ayodhya column, not Lopburi's)
XIAN = 'S131 D4: the Xian (Ayodhya) line of enwiki\'s table, not the rulers of Lavo (Lopburi); Ayodhya is considered with Ayutthaya (B7)'
if SW['D4'] in ('a', 'b'):
    LT = LAV1 if SW['D4'] == 'a' else LAV
    for rid in ('R004911', 'R004912', 'R004913', 'R004914', 'R004915', 'R004916', 'R004917', 'R004918'):
        drop(rid, XIAN)
    drop('R004907', 'S131 D4: Kalavarnadisharaja (648–700, Northern Chronicle) belongs to Lavapura of the Dvaravati period, before the span (A.2)')
    drop('R004908', 'S131 D4: Lakshmipativarman was the governor appointed by Suryavarman I of Angkor (A.3: not a ruler of the polity)')
    if SW['D4'] == 'a':
        d.move_rulers(['R004909', 'R004910'], LAV1, reason='S131 D4 a: Lavo (11th–12th century)', source=W)
    R('R004909', certainty='disputed', note_en='Prince of Suphannabhum who took Lavo from Haripuñjaya\'s hands (1052); Thai chronicle tradition (enwiki table)', note_zh='素攀武里王子，1052年自哈里奔猜手中得罗涡；泰国编年传统（英文维基表）', reason='checked (1052–1069)')
    R('R004910', end='1085', end_precision='circa', certainty='disputed', note_en='1082 – mid-1080s at Lopburi; moved the royal seat south to Ayodhya (enwiki table)', note_zh='1082年—1080年代中期在华富里；王座南迁阿约达（英文维基表）', reason='1082–1087 -> 1082–c. 1085 (enwiki table, Lavo column)')
    add(LT, 'Sri Dharmasokaraja I', '室利达摩输迦罗阇一世', 1110, 1117, sp='circa', cert='disputed', nen='1110s–1117 (enwiki table); also at Suphannabhum–Phraek', nzh='1110年代—1117年（英文维基表）；兼领素攀武里—帕叻')
    add(LT, 'Sri Dharmasokaraja II', '室利达摩输迦罗阇二世', 1155, 1180, sp='circa', cert='disputed', nen='1155 or 1157–1180 (enwiki table); also king of Tambralinga', nzh='1155或1157—1180年（英文维基表）；兼丹眉流王')
else:
    for rid in ('R004907', 'R004908', 'R004909', 'R004910', 'R004911', 'R004912', 'R004913', 'R004914', 'R004915', 'R004916', 'R004917', 'R004918'):
        R(rid, certainty='disputed', note_en='S131 D4 c: legacy row kept; enwiki\'s table gives most of these kings to the Xian (Ayodhya) line or to Khmer governors', note_zh='S131 D4 c：保留原行；英文维基表将其中多数归于暹（阿约达）王统或高棉总督', reason='S131 D4 c: kept, disputed')

# --- Waithali (enwiki "Waithali", "Waithali kingdom")
add(WAI, 'Dvenchandra', '德文旃陀罗', 370, '', sp='circa', ep='unknown', cert='disputed', nen='Founder of the Chandra dynasty in 370 according to the chronicle tradition; the Saccabandra inscription records his rites', nzh='依编年传统于370年建旃陀罗王朝；萨查班德拉碑载其仪礼')
add(WAI, 'Vajrasakti', '金刚力', 700, '', sp='circa', ep='unknown', cert='disputed', nen='Founder of the Dharmaraja-andaja (Deva) dynasty in some readings of the Anandacandra inscription; grandfather of Anandacandra', nzh='依阿难陀旃陀罗碑之一种读法为法王卵生（天）王朝之祖；阿难陀旃陀罗之祖父')
add(WAI, 'Anandacandra', '阿难陀旃陀罗', 729, 729, sp='floruit', ep='floruit', cert='probable', nen='Issued the Anandacandra inscription (729) on the Shitthaung pillar, listing his predecessors', nzh='立阿难陀旃陀罗碑（729年，悉都昂寺石柱），列其先王')

# --- Lemro Kingdom (enwiki "List of Arakanese monarchs", after the Rakhine Razawin Thit; first Western year of each Burmese year)
LEMR = [
    ('Khittathin', '吉达丁', 818, 828, 'Founder at Pyinsa; the same reign is also dated 1018–1028 (380 ME)', '建都平沙；同一王世亦作1018—1028年（缅历380年）'),
    ('Sandathin', '桑达丁', 828, 843, '', ''), ('Min Yin Phyu', '敏因漂', 843, 873, '', ''), ('Naga Thuriya', '那伽杜利亚', 873, 904, '', ''),
    ('Thuriya Raza', '杜利亚罗阇', 904, 936, '', ''), ('Ponnaka', '本那伽', 936, 969, '', ''), ('Min Gyiphyu', '敏基漂', 969, 984, '', ''),
    ('Sithabin', '悉达宾', 984, 986, 'Usurper', '篡位者'), ('Min Nangyi', '敏南基', 986, 1014, '', ''), ('Min Lade', '敏拉德', 1014, 1034, '', ''),
    ('Min Kala', '敏卡拉', 1043, 1062, 'The list leaves 1034–1043 open', '列表空缺1034—1043年'), ('Min Bilu', '敏比卢', 1062, 1068, '', ''),
    ('Thinkhaya', '丁卡亚', 1068, 1076, 'Chief of the Thet people; usurper', '特族首领；篡位者'), ('Min Than', '敏丹', 1076, 1090, '', ''),
    ('Min Pati', '敏巴蒂', 1090, 1103, 'The list prints "1190–1103"', '列表误作“1190—1103”'),
    ('Letya Min Nan', '勒迪亚敏南', 1103, 1109, 'Grandson of Min Bilu, restored by Kyansittha of Pagan (1118 in the Pagan dates)', '敏比卢之孙，蒲甘江喜陀复立之（依蒲甘纪年为1118年）'),
    ('Thihaba', '提哈巴', 1109, 1110, '', ''), ('Razagyi', '罗阇基', 1110, 1112, '', ''), ('Thagiwin I', '达基温一世', 1112, 1115, '', ''),
    ('Thagiwin II', '达基温二世', 1115, 1133, '', ''), ('Kawliya', '高利耶', 1133, 1153, 'Built the Mahati temple', '建摩诃提寺'),
    ('Datharaza', '达塔拉扎', 1153, 1165, '', ''), ('Ananthiri', '阿南提利', 1165, 1167, '', ''),
    ('Minpunsa', '敏本萨', 1167, 1174, 'At Hkrit; son of Datharaza', '都克里特；达塔拉扎之子'), ('Pyinsakawa', '平萨卡瓦', 1174, 1176, '', ''),
    ('Danayupok', '达那由波', 1176, 1179, '', ''), ('Salinkabo', '萨林卡波', 1179, 1180, 'Usurper', '篡位者'),
    ('Misuthin', '弥苏丁', 1180, 1191, 'At Nyeinzara Toungoo; son of Danayupok', '都聂因扎拉东吁；达那由波之子'), ('Ngaranman', '额拉南曼', 1191, 1193, '', ''),
    ('Ngapogan', '额波甘', 1193, 1195, '', ''), ('Ngarakhaing', '额拉凯', 1195, 1198, '', ''), ('Ngakyon', '额觉', 1198, 1201, '', ''),
    ('Ngasu', '额苏', 1201, 1205, '', ''), ('Swe Thin', '瑞丁', 1205, 1206, '', ''), ('Minkhaung I', '敏康一世', 1206, 1207, '', ''),
    ('Minkhaung II', '敏康二世', 1207, 1208, '', ''), ('Kabalaung I', '卡巴隆一世', 1208, 1209, '', ''), ('Kabalaung II', '卡巴隆二世', 1209, 1210, '', ''),
    ('Letya I', '勒迪亚一世', 1210, 1218, '', ''), ('Letya II', '勒迪亚二世', 1218, 1229, '', ''), ('Thanabin', '达那宾', 1229, 1232, '', ''),
    ('Nganathin', '额那丁', 1232, 1234, '', ''), ('Nganalon', '额那隆', 1234, 1250, '', ''),
    ('Alawmaphyu', '阿劳马漂', 1250, 1256, 'Founder of Launggyet', '朗吉之建立者'), ('Razathu I', '罗阇都一世', 1256, 1258, '', ''),
    ('Saw Lu', '苏卢', 1258, 1261, '', ''), ('Uzana I', '乌扎那一世', 1261, 1269, '', ''), ('Saw Mon I', '梭蒙一世', 1269, 1273, '', ''),
    ('Nankyargyi', '南嘉基', 1273, 1277, '', ''), ('Min Bilu', '敏比卢', 1277, 1280, '', ''),
    ('Min Hti', '敏底', 1283, 1389, 'A reign of 106 years in the chronicle cannot be right as given; the list leaves 1280–1283 to the usurper Sithabin I', '编年史所载在位106年不可信；列表以1280—1283年属篡位者悉达宾一世'),
    ('Uzana II', '乌扎那二世', 1389, 1391, '', ''), ('Thiwarit', '提瓦利', 1391, 1392, '', ''), ('Thinhse', '丁塞', 1392, 1394, '', ''),
    ('Razathu II', '罗阇都二世', 1394, 1395, 'Restored 1397–1401', '1397—1401年复位'), ('Sithabin II', '悉达宾二世', 1395, 1397, 'Usurper', '篡位者'),
    ('Myinhseingyi', '明盛基', 1397, 1397, 'Usurper', '篡位者'), ('Razathu II', '罗阇都二世', 1397, 1401, 'Restored', '复位'),
    ('Theinkhathu', '丁卡都', 1401, 1404, '', ''),
    ('Min Saw Mon', '敏梭蒙', 1404, 1406, 'Saw Mon II; driven out by Ava (1406), restored as Narameikhla, founder of Mrauk-U (1429)', '梭蒙二世；1406年为阿瓦所逐，1429年复国为那罗弥迦罗，即妙乌之建立者')]
CH = ('Arakanese chronicle reign (Rakhine Razawin Thit), as in enwiki\'s list', '若开编年史所载在位年份（《新若开史》），据英文维基列表')
for en, zh, s, e, nen, nzh in LEMR:
    add(LEM, en, zh, s, e, cert='disputed', nen=(CH[0] + ('; ' + nen if nen else '')), nzh=(CH[1] + ('；' + nzh if nzh else '')))
add(LEM, 'Sithabin I', '悉达宾一世', 1280, 1283, role='monarch', sp='circa', ep='circa', cert='disputed', nen=CH[0] + '; usurper ("1283–" in the list)', nzh=CH[1] + '；篡位者（列表作“1283—”）')

# --- Haripuñjaya (enwiki "Haripuñjaya": the Jinakalamali list and the Lamphun inscriptions)
add(HAR, 'Ādityarāja', '阿迭多罗阇', 1039, 1119, cert='disputed', alt_en='Adhijja', alt_zh='阿提阇',
    nen='Jinakalamali list 1039–1119; Coedès places him in the 12th century; enshrined the relic at Lamphun and fought Lavo', nzh='《胜者时鬘论》列表1039—1119年；戈岱司定于12世纪；于南奔奉安舍利，与罗涡交战')
add(HAR, 'Sabbadhisiddhi', '萨巴提悉提', 1213, 1219, sp='floruit', ep='floruit', cert='probable', alt_en='Sapphasith', alt_zh='萨帕悉',
    nen='Lamphun inscriptions of 1213, 1218 and 1219 (the Mon Vat Don inscription: briefly ordained a monk on 28 May 1219)', nzh='南奔1213、1218、1219年碑铭（孟文瓦东碑：1219年5月28日短期出家）')
add(HAR, 'Yi Ba', '伊巴', 1270, 1292, sp='circa', cert='probable', alt_en='Ñiba', alt_zh='尼巴',
    nen='Last king (Jinakalamali list 1270–1292); fled to Lampang when Mangrai took Lamphun (1292)', nzh='末代国王（《胜者时鬘论》列表1270—1292年）；孟莱取南奔时逃往南邦（1292年）')

# V14: an English alternative name needs a Chinese one
ALL = OLD + NEWP
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)', source=W)

# ------------------------------------------------------------------ 7. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
if HAL:
    term('place.halin', 'Halin', '汉林', 'Hanlin, Shwebo District', '汉林（瑞冒县）', 'MMR', 'Hanlin, Burma', 'Pyu walled city in the Mu valley', '穆河谷之骠人城池', '22.4817', '95.8')
if BEI:
    term('place.beikthano', 'Beikthano', '毗湿奴城', 'Beikthano, near Taungdwingyi', '毗湿奴城（东敦枝附近）', 'MMR', 'Beikthano', 'Pyu walled city', '骠人城池', '20.0039', '95.3794')
term('place.waithali', 'Waithali', '韦沙里', 'Waithali, Mrauk-U Township', '韦沙里（妙乌镇区）', 'MMR', 'Waithali', 'Capital of the Waithali kingdom', '韦沙里王国都城', '20.6627', '93.1503')
term('place.pyinsa', 'Pyinsa', '平沙', 'Pyinsa, Mrauk-U Township', '平沙（妙乌镇区）', 'MMR', 'Pyinsa', 'First capital of the Lemro period', '勒茂时期首都')
term('place.parein', 'Parein', '帕连', 'Parein, Rakhine State', '帕连（若开邦）', 'MMR', 'Parein', 'Capital of Arakan 1103–1167', '1103—1167年若开都城')
term('place.launggyet', 'Launggyet', '朗吉', 'Launggyet, Mrauk-U Township', '朗吉（妙乌镇区）', 'MMR', 'Launggyet', 'Capital of Arakan 1251–1406', '1251—1406年若开都城')
term('place.lamphun', 'Haripuñjaya', '哈里奔猜', 'Lamphun', '南奔', 'THA', 'Lamphun', '', '', '18.5864', '99.0119')
if DVA:
    term('place.nakhon_pathom', 'Nakhon Pathom', '佛统', 'Nakhon Pathom', '佛统', 'THA', 'Nakhon Pathom', 'Main centre of Dvaravati (Phra Pathom Chedi)', '堕罗钵底主要中心（佛统大塔）', '13.8206', '100.0625')
for pid_, req in [('place.tagaung', 'Tagaung'), ('place.sri_ksetra', 'Sri Ksetra'), ('place.thaton', 'Thaton'), ('place.lopburi', 'Lopburi'),
                  ('place.pagan', 'Bagan'), ('place.myinsaing', 'Myinsaing'), ('place.pinya', 'Pinya'), ('place.sagaing', 'Sagaing')]:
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
MON = ('A king over a city and its hinterland; nothing is known of the institutions', '国王统辖城邑及其腹地；制度不详')

# Pyu cities (tier C: government type and capital from the site; T-C5)
for pid, cap in [(TAG, 'place.tagaung'), (HAL, 'place.halin'), (BEI, 'place.beikthano')]:
    if not pid:
        continue
    a_, b_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', a_, b_, 'true', 'A palace city; Pyu kingship is attested at Sri Ksetra, not here', '宫城；骠人王权见于室利差呾罗，此地无直接证据', 'probable')
    att(pid, 'capital', cap, 'seat', a_, b_, 'true')
    att(pid, 'ethnic_group', 'eth.pyu', 'ruling', a_, b_, 'true', cert='probable')
    att(pid, 'religion', 'rel.theravada_buddhism', 'official', a_, b_, 'true', 'Buddhist stupas and monasteries; the school is not known', '佛塔与僧院；所属部派不详', 'probable')
    if pid != TAG:
        att(pid, 'language', 'lang.pyu', 'official', a_, b_, 'true', 'Pyu inscriptions (Halin\'s are the earliest)' if pid == HAL else 'Pyu and Prakrit seals', '骠文碑铭（汉林者最早）' if pid == HAL else '骠文与俗语印章', 'probable')
# Sri Ksetra
att(SRI, 'government_type', 'gov.mon', '', 300, 850, 'true', 'Kings of the Varman and Vikrama dynasties (urns, the Khin Ba casket); the institutions are not known', '跋摩与毗讫罗摩王朝之诸王（骨灰瓮、欣巴银函）；制度不详', 'probable')
att(SRI, 'capital', 'place.sri_ksetra', 'seat', 300, 850, 'true', 'Hmawza near Pyay', '卑谬附近之莫莎')
att(SRI, 'ethnic_group', 'eth.pyu', 'ruling', 300, 850, 'true')
att(SRI, 'language', 'lang.pyu', 'official', 300, 850, 'true', 'Pyu urn and reliquary inscriptions', '骠文骨灰瓮与舍利函铭')
att(SRI, 'language', 'lang.pali', 'liturgical', 300, 850, 'false', 'The golden Pali text of Khin Ba (one of the oldest Pali manuscripts)', '欣巴之金叶巴利经（最古之巴利文写本之一）')
att(SRI, 'language', 'lang.sanskrit', 'official', 300, 850, 'false', 'Sanskrit royal names and inscriptions', '梵文王号与碑铭', 'probable')
att(SRI, 'religion', 'rel.theravada_buddhism', 'official', 300, 850, 'true', 'Pali canon texts; Xuanzang and Yijing call it a Buddhist country', '巴利三藏经文；玄奘与义净称之为佛国')
att(SRI, 'religion', 'rel.hinduism', 'minor', 300, 850, 'false', 'Vishnu images', '毗湿奴造像', 'probable')
# Thaton
if SW['D3'] == 'a':
    att(THA, 'government_type', 'gov.mon', '', 850, 1057, 'true', *MON, 'disputed')
    att(THA, 'capital', 'place.thaton', 'seat', 850, 1057, 'true')
    att(THA, 'ethnic_group', 'eth.mon', 'ruling', 850, 1057, 'true', cert='disputed')
    att(THA, 'language', 'lang.old_mon', 'official', 850, 1057, 'true', 'Old Mon inscriptions at Thaton (11th century)', '直通之古孟文碑（11世纪）', 'probable')
    att(THA, 'religion', 'rel.theravada_buddhism', 'official', 850, 1057, 'true', 'Remembered as the source of Pagan\'s Theravada (chronicles)', '编年史以之为蒲甘上座部之源', 'probable')
# Pagan
ps, pe = span_of(PAG)
att(PAG, 'government_type', 'gov.mon.absolute', '', ps, pe, 'true', 'A king ruling the irrigated core directly through ministers and appointed governors, with tributary peripheries (enwiki "Pagan Kingdom" § Government)', '国王经大臣与委任之总督直辖灌溉核心区，外围为朝贡地（英文维基“蒲甘王国”§政府）', 'probable')
att(PAG, 'capital', 'place.pagan', 'seat', ps, pe, 'true')
att(PAG, 'ethnic_group', 'eth.bamar', 'ruling', ps, pe, 'true')
att(PAG, 'language', 'lang.old_burmese', 'official', 1035, pe, 'true', 'Old Burmese inscriptions from the 11th century (earliest evidence of the script 1035); general from the 12th century', '11世纪起之古缅文碑铭（缅文最早证据为1035年）；12世纪起通行')
att(PAG, 'language', 'lang.old_mon', 'official', 1057, 1200, 'false', 'Court language beside Burmese (Kyansittha\'s inscriptions; the Myazedi pillar, 1113)', '与缅语并用之宫廷语言（江喜陀碑铭；妙齐提碑，1113年）')
att(PAG, 'language', 'lang.pyu', 'official', ps, 1113, 'false', 'Pyu used until the Myazedi pillar (1113)', '骠语用至妙齐提碑（1113年）', 'probable')
att(PAG, 'language', 'lang.pali', 'liturgical', 1056, pe, 'false')
att(PAG, 'religion', 'rel.theravada_buddhism', 'official', 1056, pe, 'true', 'Royal patronage from Anawrahta\'s conversion by Shin Arahan (1056); the Sinhalese order from the 1180s', '自阿奴律陀为信阿罗汉所化（1056年）起受王室护持；1180年代起僧伽罗派')
att(PAG, 'religion', 'rel.mahayana_buddhism', 'major', ps, pe, 'false', 'Mahayana and Ari practices remained entrenched (enwiki)', '大乘与阿利僧之习俗根深蒂固（英文维基）', 'probable')
att(PAG, 'religion', 'rel.hinduism', 'minor', ps, pe, 'false', 'Vishnu temple (Nathlaung Kyaung) and Brahmin court rituals', '毗湿奴神庙（那特拉昂寺）与宫廷婆罗门仪式', 'probable')
# Myinsaing, Pinya, Sagaing
SHAN = ('The brothers are "Shan" in older histories (their father a Shan, in the chronicles); Aung-Thwin argues they were Burmans of the Pagan elite', '旧史称三兄弟为“掸人”（编年史谓其父为掸人）；昂杜温认为其为蒲甘之缅人贵族')
for pid, cap, cnote in [(MYI, 'place.myinsaing', ('Myinsaing, Mekkhaya and Pinle (the brothers\' seats)', '敏象、美卡耶与宾雷（三兄弟之驻地）')),
                        (PIN, 'place.pinya', ('Pinya', '彬牙')), (SAG, 'place.sagaing', ('Sagaing (Jeyyapura)', '实皆（胜利城）'))]:
    a_, b_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon.absolute' if pid != MYI else 'gov.mon', '', a_, b_, 'true',
        *(('A co-regency of three brothers with a nominal king at Pagan', '三兄弟共同摄政，蒲甘另立名义之王') if pid == MYI else ('A king ruling by decree, with vassal governors (enwiki infobox: "Rule by decree")', '国王以诏令施治，设藩属总督（英文维基信息框：“以诏令施治”）')), 'probable')
    att(pid, 'capital', cap, 'seat', a_, b_, 'true', *cnote)
    att(pid, 'ethnic_group', 'eth.shan', 'ruling', a_, b_, 'true', *SHAN, 'disputed')
    att(pid, 'language', 'lang.old_burmese', 'official', a_, b_, 'true')
    att(pid, 'religion', 'rel.theravada_buddhism', 'official', a_, b_, 'true')
# Lavo
if LAV1:
    att(LAV1, 'government_type', 'gov.mon', '', 1052, 1181, 'true', *MON, 'probable')
    att(LAV1, 'capital', 'place.lopburi', 'seat', 1052, 1181, 'true', 'Lopburi; a second royal seat at Ayodhya from the 1080s (enwiki)', '华富里；1080年代起另有王座于阿约达（英文维基）', 'probable')
    att(LAV1, 'ethnic_group', 'eth.mon', 'ruling', 1052, 1181, 'true', 'Mon, Khmer and Tai elements; the ruling line\'s language is not known', '孟、高棉、泰诸成分；王统所操语言不详', 'disputed')
    att(LAV1, 'language', 'lang.old_khmer', 'official', 1052, 1181, 'true', 'Khmer inscriptions at Lopburi', '华富里之高棉文碑铭', 'probable')
    att(LAV1, 'religion', 'rel.theravada_buddhism', 'official', 1052, 1181, 'true', cert='probable')
    att(LAV1, 'religion', 'rel.mahayana_buddhism', 'major', 1052, 1181, 'false', 'Khmer Mahayana and Hindu shrines (Prang Khaek)', '高棉大乘与印度教神祠（帕朗克）', 'probable')
ls, le = span_of(LAV)
att(LAV, 'government_type', 'gov.mon', '', ls, le, 'true', *MON, 'probable')
att(LAV, 'capital', 'place.lopburi', 'seat', ls, le, 'true')
att(LAV, 'ethnic_group', 'eth.thai' if SW['D4'] == 'a' else 'eth.mon', 'ruling', ls, le, 'true',
    *(('Siamese (Xian) by the late 13th century; "Khmer" in the Thai chronicles', '13世纪末已为暹人；泰国编年史称“高棉”') if SW['D4'] == 'a' else ('Mon, Khmer and Tai elements', '孟、高棉、泰诸成分')), 'disputed')
att(LAV, 'language', 'lang.old_khmer', 'official', ls, le, 'true', 'Khmer inscriptions at Lopburi', '华富里之高棉文碑铭', 'probable')
att(LAV, 'religion', 'rel.theravada_buddhism', 'official', ls, le, 'true', cert='probable')
# Dvaravati
if DVA:
    att(DVA, 'government_type', 'gov.mon', '', 600, 1050, 'true', 'Kings of the "Śrī Dvāravatī" coins; enwiki: "little is known about the administration"', '“室利堕罗钵底”钱币之诸王；英文维基：“行政所知甚少”', 'probable')
    att(DVA, 'capital', 'place.nakhon_pathom', 'seat', 600, 1050, 'true', 'Nakhon Pathom, the main centre; U Thong and Lopburi have also been proposed', '佛统为主要中心；亦有乌通、华富里之说', 'disputed')
    att(DVA, 'ethnic_group', 'eth.mon', 'ruling', 600, 1050, 'true')
    att(DVA, 'language', 'lang.old_mon', 'official', 600, 1050, 'true', 'Old Mon inscriptions', '古孟文碑铭')
    att(DVA, 'language', 'lang.sanskrit', 'official', 600, 1050, 'false', 'Sanskrit coin legends', '梵文钱铭')
    att(DVA, 'religion', 'rel.theravada_buddhism', 'official', 600, 1050, 'true', 'Wheels of the Law and Pali inscriptions', '法轮与巴利文碑铭')
    att(DVA, 'religion', 'rel.hinduism', 'minor', 600, 1050, 'false', cert='probable')
# Haripuñjaya
hs, he = span_of(HAR)
att(HAR, 'government_type', 'gov.mon', '', hs, he, 'true', *MON, 'probable')
att(HAR, 'capital', 'place.lamphun', 'seat', hs, he, 'true', 'Haripuñjaya (Lamphun)', '哈里奔猜（南奔）')
att(HAR, 'ethnic_group', 'eth.mon', 'ruling', hs, he, 'true', 'Mon as the language of literacy and the elite; Lawa speakers may have ruled at times (Swearer)', '孟语为文字与精英之语言；拉瓦人或曾一度为王（斯维尔）', 'probable')
att(HAR, 'language', 'lang.old_mon', 'official', 1000, he, 'true', 'The Old Mon steles of Lamphun (11th–13th century)', '南奔古孟文碑（11—13世纪）')
att(HAR, 'language', 'lang.pali', 'liturgical', hs, he, 'false')
att(HAR, 'religion', 'rel.theravada_buddhism', 'official', hs, he, 'true')
# Waithali, Lemro
att(WAI, 'government_type', 'gov.mon', '', 370, 818, 'true', 'Kings claiming descent from Shiva (Anandacandra inscription)', '自称湿婆后裔之诸王（阿难陀旃陀罗碑）', 'probable')
att(WAI, 'capital', 'place.waithali', 'seat', 370, 818, 'true')
att(WAI, 'language', 'lang.sanskrit', 'official', 370, 818, 'true', 'Sanskrit coin legends and the Anandacandra inscription', '梵文钱铭与阿难陀旃陀罗碑')
att(WAI, 'religion', 'rel.mahayana_buddhism', 'official', 370, 818, 'true', 'Anandacandra inscription: Mahayana practised; ye dhamma inscriptions', '阿难陀旃陀罗碑：行大乘；“诸法从缘起”偈铭', 'probable')
att(WAI, 'religion', 'rel.hinduism', 'major', 370, 818, 'false', 'Shaiva dynastic claims and the bull emblem', '湿婆派王统之说与牛形徽记', 'probable')
att(LEM, 'government_type', 'gov.mon', '', 818, 1406, 'true', 'Kings at successive capitals on the Lemro', '勒茂河畔历代都城之诸王', 'probable')
att(LEM, 'capital', 'place.pyinsa', 'seat', 818, 1103, 'true', cert='probable')
att(LEM, 'capital', 'place.parein', 'seat', 1103, 1167, 'false', cert='probable')
att(LEM, 'capital', 'place.launggyet', 'seat', 1251, 1406, 'false', 'Hkrit (1167–1180) and Nyeinzara Toungoo (1180–1237) between Parein and Launggyet have no place entry', '帕连与朗吉之间之克里特（1167—1180年）与聂因扎拉东吁（1180—1237年）未立地名条目')
att(LEM, 'ethnic_group', 'eth.rakhine', 'ruling', 818, 1406, 'true')
att(LEM, 'language', 'lang.rakhine', 'official', 818, 1406, 'true', cert='probable')
att(LEM, 'religion', 'rel.theravada_buddhism', 'official', 818, 1406, 'true', cert='probable')

# ------------------------------------------------------------------ 8. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe_ and int(ph['start']) <= int(py) <= pe_, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    ids = PH[pid]
    assert len(ids) == len(spec), (pid, len(ids), len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
G = ('gis', 'cliopatria', 'probable')
EA = ('estimate', 'enwiki', 'disputed')
EST = ('estimate', 'enwiki', 'probable')
POPN = ('Population: estimate; no published figure for the polity, and every credible value is far below the 3 M threshold (D).',
        '人口：估计值；该政权无已刊估计，任何可信数值均远低于300万门槛（D）。')
def n(a_en, a_zh):
    return (a_en + ' ' + POPN[0], a_zh + POPN[1])
PYU = ('Cliopatria draws the Pyu realm as one composite ("Pyu City-States", 116.2 thousand km² in 84–849)', 'Cliopatria将骠地绘为一个复合实体（“骠人城邦”，84—849年11.62万平方公里）')

rows(TAG, [(5, 600, *EA, 0.05, 600, *EST, *n('Area: estimate; no map. The walled city and its hinterland on the upper Irrawaddy; ' + PYU[0] + '.', '面积：估计值；无地图。伊洛瓦底江上游之城池及其腹地；' + PYU[1] + '。'))])
SRIN = n('Area: estimate, derived from ' + PYU[0] + ': the southern Pyu realm around Prome, Sri Ksetra\'s share taken as about 40–50 thousand km².',
         '面积：估计值，据' + PYU[1] + '推算：卑谬一带之南部骠地，室利差呾罗所占约4万至5万平方公里。')
rows(SRI, [(40, 500, *EA, 0.25, 500, *EST, *SRIN), (50, 700, *EA, 0.4, 700, *EST, *SRIN), (50, 800, *EA, 0.4, 800, *EST, *SRIN)])
if HAL:
    rows(HAL, [(20, 500, *EA, 0.15, 500, *EST, *n('Area: estimate; the Mu valley around Halin within ' + PYU[0] + '.', '面积：估计值；' + PYU[1] + '中汉林周围之穆河谷。'))])
if BEI:
    rows(BEI, [(9, 1, *EA, 0.04, 1, *EST, *n('Area: estimate; the city and its irrigated plain near Taungdwingyi.', '面积：估计值；东敦枝附近之城池及其灌溉平原。'))])
if SW['D3'] == 'a':
    rows(THA, [(30, 1000, *EA, 0.3, 1000, *EST, *n('Area: estimate; no map. The coast of the Gulf of Martaban around Thaton (part of present Mon State, 12.3 thousand km², and the Salween delta).', '面积：估计值；无地图。直通周围马达班湾沿岸（今孟邦1.23万平方公里之一部及萨尔温江三角洲）。'))])
PAGP = ('Population: estimate; enwiki gives 1.5 to 2 million c. 1210; below the 3 M threshold (D).', '人口：估计值；英文维基作约1210年150万至200万；低于300万门槛（D）。')
PAG_M = [(44.6, 1000, *G, 0.5, 1000, *EST, 'Area: Cliopatria 960–1045 (26.8 in 860–959). ' + PAGP[0], '面积：Cliopatria 960—1045年（860—959年为2.68万）。' + PAGP[1]),
         (439.5, 1070, *G, 1.2, 1070, *EST, 'Area: Cliopatria 1066–1187 (122.7 in 1046–1055, 273.2 in 1056–1065). ' + PAGP[0], '面积：Cliopatria 1066—1187年（1046—1055年12.27万，1056—1065年27.32万）。' + PAGP[1]),
         (439.5, 1100, *G, 1.5, 1100, *EST, 'Area: Cliopatria 1066–1187. ' + PAGP[0], '面积：Cliopatria 1066—1187年。' + PAGP[1]),
         (439.6, 1210, *G, 2.0, 1210, 'estimate', 'enwiki', 'probable', 'Area: Cliopatria 1188–1284. ' + PAGP[0], '面积：Cliopatria 1188—1284年。' + PAGP[1]),
         (439.6, 1250, *G, 1.8, 1250, *EST, 'Area: Cliopatria 1188–1284. ' + PAGP[0], '面积：Cliopatria 1188—1284年。' + PAGP[1])]
if SW['D1'] == 'a':
    PAG_M.append((439.6, 1290, 'gis', 'cliopatria', 'disputed', 1.0, 1290, *EST, 'Area: Cliopatria 1285–1293 keeps the earlier shape; the rump after 1287 was smaller (Lower Burma independent under Wareru from 1287), Area C either way. ' + PAGP[0], '面积：Cliopatria 1285—1293年仍沿用旧形状；1287年后残余王国较小（下缅甸自1287年由伐丽流独立），面积皆为C级。' + PAGP[1]))
rows(PAG, PAG_M)
MP = ('Population: estimate (legacy 0.9 M, unsourced); below the 3 M threshold (D).', '人口：估计值（原数据90万，无出处）；低于300万门槛（D）。')
rows(MYI, [(193.6, 1300, *G, 0.9, 1300, *EST, 'Area: Cliopatria 1294–1304 (central Burma from Tagaung to Prome). ' + MP[0], '面积：Cliopatria 1294—1304年（自太公至卑谬之缅甸中部）。' + MP[1]),
           (193.6, 1310, *G, 1.0, 1310, *EST, 'Area: Cliopatria 1305–1313. ' + MP[0], '面积：Cliopatria 1305—1313年。' + MP[1])])
rows(PIN, [(193.6, 1314, *G, 0.8, 1314, *EST, *n('Area: Cliopatria 1314–1325, which includes Sagaing (autonomous from 1315; 95.1 thousand without it).', '面积：Cliopatria 1314—1325年，含实皆（1315年起自治；不计实皆为9.51万）。')),
           (95.1, 1330, *G, 0.5, 1330, *EST, *n('Area: Cliopatria 1326–1362.', '面积：Cliopatria 1326—1362年。')),
           (95.1, 1350, *G, 0.5, 1350, *EST, *n('Area: Cliopatria 1326–1374.', '面积：Cliopatria 1326—1374年。'))])
rows(SAG, [(98.1, 1326, *G, 0.4, 1326, *EST, *n('Area: Cliopatria 1326–1362 (drawn inside Pinya to 1325).', '面积：Cliopatria 1326—1362年（1325年前绘于彬牙内）。')),
           (98.1, 1350, *G, 0.4, 1350, *EST, *n('Area: Cliopatria 1326–1374.', '面积：Cliopatria 1326—1374年。'))])
LAVA = n('Area: Cliopatria\'s Lavo Kingdom 1241–1351.', '面积：Cliopatria之罗涡王国1241—1351年。')
if SW['D4'] == 'a':
    rows(LAV, [(42.7, 1300, *G, 0.3, 1300, *EST, *LAVA)])
    rows(LAV1, [(143.1, 1060, *G, 0.5, 1060, *EST, *n('Area: Cliopatria\'s Lavo Kingdom 1056–1065.', '面积：Cliopatria之罗涡王国1056—1065年。')),
                (140.8, 1120, 'gis', 'cliopatria', 'disputed', 0.5, 1120, *EST, *n('Area: Cliopatria 1066–1187 (Cliopatria counts no Angkorian overlordship).', '面积：Cliopatria 1066—1187年（Cliopatria未计吴哥宗主）。')),
                (140.8, 1160, *G, 0.5, 1160, *EST, *n('Area: Cliopatria 1066–1187.', '面积：Cliopatria 1066—1187年。'))])
elif SW['D4'] == 'b':
    rows(LAV, [(143.1, 1060, *G, 0.5, 1060, *EST, *n('Area: Cliopatria 1056–1065.', '面积：Cliopatria 1056—1065年。')),
               (140.8, 1120, 'gis', 'cliopatria', 'disputed', 0.5, 1120, *EST, *n('Area: Cliopatria 1066–1187.', '面积：Cliopatria 1066—1187年。')),
               (140.8, 1160, *G, 0.5, 1160, *EST, *n('Area: Cliopatria 1066–1187.', '面积：Cliopatria 1066—1187年。')),
               (42.7, 1200, 'derived', 'cliopatria', 'disputed', 0.3, 1200, *EST, *n('Area: derived: Cliopatria draws no Lavo in 1188–1240 (Khmer Empire); the Lopburi core of 1241 taken.', '面积：推算：Cliopatria 1188—1240年未绘罗涡（属高棉帝国）；取1241年之华富里核心。')),
               (42.7, 1250, *G, 0.3, 1250, *EST, *LAVA), (42.7, 1300, *G, 0.3, 1300, *EST, *LAVA)])
else:
    rows(LAV, [(127.8, 650, *G, 0.5, 650, *EST, *n('Area: Cliopatria 641–660.', '面积：Cliopatria 641—660年。')),
               (126.4, 1010, *G, 0.5, 1010, *EST, *n('Area: Cliopatria 1003–1027.', '面积：Cliopatria 1003—1027年。')),
               (143.1, 1060, *G, 0.5, 1060, *EST, *n('Area: Cliopatria 1056–1065.', '面积：Cliopatria 1056—1065年。')),
               (42.7, 1300, *G, 0.3, 1300, *EST, *LAVA)])
if DVA:
    rows(DVA, [(127.8, 650, 'gis', 'cliopatria', 'disputed', 0.8, 700, *EST, *n('Area: Cliopatria\'s "Lavo Kingdom" in 641–660 (126.4 in 806–1027), which covers the Dvaravati plain; Cliopatria has no Dvaravati entity.', '面积：Cliopatria之“罗涡王国”641—660年（806—1027年12.64万），覆盖堕罗钵底平原；Cliopatria无堕罗钵底实体。'))])
HARN = ('Area: Cliopatria\'s Haripuñjaya', '面积：Cliopatria之哈里奔猜')
rows(HAR, [(143.0, 900, 'gis', 'cliopatria', 'disputed', 0.3, 900, *EST, *n(HARN[0] + ' 666–1065 (the whole upper Ping and Wang basins; the kingdom\'s reach beyond Lamphun is not known).', HARN[1] + '666—1065年（宾河、汪河上游全域；王国于南奔以外之所及不详）。')),
           (141.8, 1100, 'gis', 'cliopatria', 'disputed', 0.3, 1100, *EST, *n(HARN[0] + ' 1066–1187 (54.8 in 1188–1293).', HARN[1] + '1066—1187年（1188—1293年5.48万）。'))])
ARK = ('Area: estimate; no map (Cliopatria has no Arakanese entity before Mrauk-U). The Kaladan and Lemro valleys of northern Rakhine (Rakhine State: 36.8 thousand km²).',
       '面积：估计值；无地图（Cliopatria于妙乌之前无若开实体）。若开北部之加拉丹河与勒茂河谷（若开邦3.68万平方公里）。')
rows(WAI, [(20, 500, *EA, 0.2, 500, *EST, *n(*ARK)), (20, 729, *EA, 0.2, 729, *EST, *n(*ARK))])
rows(LEM, [(20, 1000, *EA, 0.22, 1000, *EST, *n(*ARK)), (20, 1150, *EA, 0.24, 1150, *EST, *n(*ARK)), (20, 1200, *EA, 0.25, 1200, *EST, *n(*ARK)),
           (32, 1350, *EA, 0.3, 1350, *EST, *n(ARK[0] + ' The Launggyet kings also held Sandoway in the south.', ARK[1] + '朗吉诸王兼领南部之山多威。'))])
for pid in OLD + NEWP:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
# existing event E00409 "Nanzhao invasion of Pyu" (832): link the Pyu polities of this batch
d.link_event('E00409', SRI, 'affected', '', source='enwiki')
if HAL:
    d.link_event('E00409', HAL, 'affected', 'end', source='enwiki')
EV['640'] = ev('Launch of the Pyu calendar', '骠历颁行', 'evt.reform', 640, 640, [(SRI, 'party', 'phase')],
   'Sri Ksetra launched the calendar whose epoch is 22 March 638, attributed by Luce and Than Tun to the Vikrama dynasty; it became the Burmese calendar (enwiki "Sri Ksetra kingdom", "Burmese calendar").',
   '室利差呾罗颁行以638年3月22日为纪元之历法，卢斯与丹吞归之于毗讫罗摩王朝；后成为缅历（英文维基“室利差呾罗王国”“缅历”）。', certainty='probable')
EV['802'] = ev('Pyu embassy to the Tang', '骠国遣使献乐', 'evt.treaty', 802, 802, [(SRI, 'party')],
   'King Yongqiang of Piao sent his brother Shunantuo with 35 musicians to Chang\'an through Nanzhao; Bai Juyi wrote a poem on the performance (Xin Tangshu ch. 222c; enwiki "Pyu city-states").',
   '骠国王雍羌遣弟舒难陀率乐工三十五人经南诏至长安献乐；白居易有诗咏之（《新唐书》卷222下；英文维基“骠人城邦”）。', src='enwiki;xintangshu222c_ws')
EV['1057'] = ev('Conquest of Thaton', '征服直通', 'evt.invasion', 1057, 1057, [(PAG, 'party'), (THA if SW['D3'] == 'a' else None, 'affected', 'end')],
   'Anawrahta besieged Thaton for three months; King Manuha surrendered and was taken to Pagan with monks and artisans (chronicles; Britannica). Aung-Thwin (2005) reads the conquest as a later legend.',
   '阿奴律陀围直通三月；摩奴哈王投降，与僧侣、工匠被掳至蒲甘（编年史；大英百科）。昂杜温（2005年）以此征服为后起之传说。', src='enwiki;britannica_myanmar;aungthwin2005', certainty='disputed')
EV['1277'] = ev('First Mongol invasion of Burma', '第一次蒙古侵缅', 'evt.invasion', 1277, 1287, [(PAG, 'affected', 'phase' if SW['D1'] == 'a' else 'end'), (YUAN, 'party')],
   'After Pagan refused tribute, Yuan armies defeated the Burmese at Ngasaunggyan (1277) and took the north; Narathihapate fled, Pagan acknowledged Mongol suzerainty (January 1287) and the king was assassinated (1 July 1287) (enwiki "First Mongol invasion of Burma").',
   '蒲甘拒绝纳贡后，元军于牙嵩羌败缅军（1277年）并取北部；那腊西哈帕德出奔，蒲甘承认蒙古宗主权（1287年1月），国王遇刺（1287年7月1日）（英文维基“第一次蒙古侵缅”）。')
EV['1277b'] = ev('Battle of Ngasaunggyan', '牙嵩羌之战', 'evt.battle', 1277, 1277, [(PAG, 'affected'), (YUAN, 'party')],
   'Yuan cavalry and archers routed Pagan\'s elephant army near the Yunnan frontier (enwiki "Battle of Ngasaunggyan"; Marco Polo describes it).',
   '元朝骑射于云南边境附近大破蒲甘象军（英文维基“牙嵩羌之战”；马可·波罗有记）。')
if SW['D1'] == 'a':
    EV['1297'] = ev('Deposition of Kyawswa', '觉苏瓦被废', 'evt.coup', 1297, 1297, [(PAG, 'affected', 'end'), (MYI, 'party', 'start')],
       'The Myinsaing brothers deposed Kyawswa, recently recognised by the Yuan, and ruled as co-regents; Kyawswa was executed in 1299 (enwiki "Myinsaing Kingdom", "Kyawswa of Pagan").',
       '敏象三兄弟废黜刚获元朝认可之觉苏瓦，共同摄政；觉苏瓦于1299年被杀（英文维基“敏象王国”“蒲甘觉苏瓦”）。', start_month=12, start_day=17)
EV['1300'] = ev('Second Mongol invasion of Burma', '第二次蒙古侵缅', 'evt.invasion', 1300, 1301, [(MYI, 'affected'), (YUAN, 'party')],
   'A Yuan army sent to restore Kyawswa\'s line besieged Myinsaing (1301) and withdrew after a payment; the Mongols evacuated Upper Burma in 1303 (enwiki "Second Mongol invasion of Burma").',
   '元军为恢复觉苏瓦一系围敏象（1301年），受贿后撤；蒙古于1303年撤出上缅甸（英文维基“第二次蒙古侵缅”）。')
EV['1303'] = ev('Mongol withdrawal from Upper Burma', '蒙古撤出上缅甸', 'evt.treaty', 1303, 1303, [(MYI, 'party', 'phase'), (YUAN, 'party')],
   'The Yuan abolished the province of Zhengmian and evacuated Tagaung (4 April 1303), leaving central Burma to the Myinsaing brothers (enwiki "Myinsaing Kingdom").',
   '元朝罢征缅行省，撤离太公（1303年4月4日），缅甸中部归敏象三兄弟（英文维基“敏象王国”）。', start_month=4, start_day=4)
EV['1315'] = ev('Sagaing secession', '实皆分立', 'evt.independence', 1315, 1317, [(SAG, 'party', 'start'), (PIN, 'affected')],
   'Saw Yun proclaimed autonomy at Sagaing (15 May 1315) and held it against his father Thihathu\'s campaigns; formal secession followed in 1325 (enwiki "Sagaing kingdom").',
   '苏云于实皆宣布自治（1315年5月15日），抵御其父底哈都之征讨；1325年正式脱离（英文维基“实皆王国”）。')
EV['1356'] = ev('Maw invasions of Upper Burma', '孟卯入侵上缅甸', 'evt.invasion', 1356, 1364, [(SAG, 'affected'), (PIN, 'affected')],
   'Raids by the Shan state of Maw (Möng Mao) devastated Sagaing and Pinya and sacked both capitals in 1364 (enwiki "Pinya kingdom", "Sagaing kingdom").',
   '掸人孟卯国之侵掠蹂躏实皆与彬牙，1364年攻破两都（英文维基“彬牙王国”“实皆王国”）。', start_precision='circa')
EV['1364'] = ev('Foundation of Ava', '阿瓦建立', 'evt.unification', 1364, 1365, [(PIN, 'affected', 'end'), (SAG, 'affected', 'end'), (AVA, 'party', 'start')],
   'Thado Minbya of Sagaing seized the devastated capitals of Sagaing and Pinya (1364) and founded Ava (26 February 1365), reuniting central Burma (enwiki "Ava Kingdom"; Britannica: Ava the seat of authority from 1364).',
   '实皆之他拖弥婆夺取残破之实皆与彬牙两都（1364年），建阿瓦（1365年2月26日），复统缅甸中部（英文维基“阿瓦王国”；大英百科：1364年起以阿瓦为政治中心）。', src='enwiki;britannica_myanmar')
EV['1103'] = ev('Restoration of Letya Min Nan', '勒迪亚敏南复位', 'evt.restoration', 1103, 1103, [(LEM, 'affected', 'phase'), (PAG, 'party')],
   'Kyansittha of Pagan sent an army that restored the exiled Arakanese prince Letya Min Nan, who ruled from Parein under Pagan\'s suzerainty (enwiki "List of Arakanese monarchs": "Pagan nominee"; 1118 in the Pagan dates).',
   '蒲甘江喜陀遣军复立流亡之若开王子勒迪亚敏南，都帕连，受蒲甘宗主（英文维基“若开君主列表”：“蒲甘所立”；依蒲甘纪年为1118年）。', certainty='disputed')
EV['1406'] = ev('Ava\'s invasion of Arakan', '阿瓦入侵若开', 'evt.invasion', 1406, 1406, [(LEM, 'affected', 'end'), (AVA, 'party')],
   'Ava\'s forces took Launggyet (November 1406); Min Saw Mon fled to Bengal, and Arakan was contested by Ava and Hanthawaddy until his restoration in 1429 (enwiki "List of Arakanese monarchs", "Mrauk U Kingdom").',
   '阿瓦军取朗吉（1406年11月）；敏梭蒙出奔孟加拉，若开为阿瓦与勃固所争，至1429年其复国止（英文维基“若开君主列表”“妙乌王国”）。', start_month=11)
EV['1292'] = ev('Mangrai\'s conquest of Haripuñjaya', '孟莱攻取哈里奔猜', 'evt.invasion', 1292, 1292, [(HAR, 'affected', 'end'), (LANNA, 'party')],
   'Mangrai, after undermining the kingdom through his agent Ai Fa, captured Lamphun; King Yi Ba fled to Lampang, and Mangrai built Chiang Mai (enwiki "Haripuñjaya"; Britannica).',
   '孟莱遣细作艾法离间之后攻取南奔；伊巴王逃往南邦，孟莱筑清迈（英文维基“哈里奔猜”；大英百科）。', src='enwiki;britannica_thailand')
if LAV1:
    EV['1155'] = ev('Lavo embassy to the Song', '罗斛遣使于宋', 'evt.treaty', 1155, 1155, [(LAV1, 'party', 'phase')],
       'Lavo (Luohu) sent tribute to the Song court, an assertion of independence from Angkor after Suryavarman II (enwiki "Lavo Kingdom"; Coedès withdrew his attribution of the Dong Mae Nang Mueang inscription on this evidence).',
       '罗斛向宋朝进贡，于苏利耶跋摩二世之后表明脱离吴哥（英文维基“罗涡王国”；戈岱司据此撤回其对东麦南孟碑之归属）。')
    EV['1181'] = ev('Jayavarman VII\'s reconquest of Lavo', '阇耶跋摩七世再取罗涡', 'evt.invasion', 1181, 1181, [(LAV1, 'affected', 'end'), (KHMER, 'party')],
       'After expelling the Cham, Jayavarman VII regained Lavapura and placed his son Nripendravarman (Indravarman II) over Lopburi (enwiki "Lavo Kingdom"; Britannica "Lop Buri": a Khmer provincial capital).',
       '阇耶跋摩七世逐占婆后再取罗涡城，以其子那哩宾陀罗跋摩（因陀罗跋摩二世）治华富里（英文维基“罗涡王国”；大英百科“华富里”：高棉行省首府）。', src='enwiki;britannica_lopburi', certainty='disputed')
    EV['1117'] = ev('Angkorian overlordship over Lavo', '吴哥宗主罗涡', 'evt.invasion', 1117, 1117, [(LAV1, 'affected', 'phase'), (KHMER, 'party')],
       'Lavo came under Suryavarman II of Angkor, whose reliefs at Angkor Wat show a Lavo contingent; enwiki\'s table gives Lopburi to "Sri Jayasinghavarman" 1117–1154 (disputed: governor or overlord).',
       '罗涡归吴哥苏利耶跋摩二世，吴哥窟浮雕有罗涡军队；英文维基表以“室利阇耶僧诃跋摩”治华富里1117—1154年（有争议：总督抑或宗主）。', certainty='disputed')
if SW['D4'] in ('a', 'b'):
    EV['1289'] = ev('Lavo embassies to the Yuan', '罗斛遣使于元', 'evt.treaty', 1289, 1299, [(LAV, 'party', 'start' if SW['D4'] == 'a' else 'phase')],
       'Lavo sent five embassies to the Yuan court between 1289 and 1299, after it "became detached from Cambodia" (Coedès, cited in enwiki "History of Lopburi").',
       '罗斛于1289至1299年间五次遣使元廷，时已“脱离柬埔寨”（戈岱司，英文维基“华富里史”所引）。')
if SW['D4'] == 'b':
    EV['1181b'] = ev('Jayavarman VII\'s reconquest of Lavo', '阇耶跋摩七世再取罗涡', 'evt.invasion', 1181, 1181, [(LAV, 'affected', 'phase'), (KHMER, 'party')],
       'Jayavarman VII regained Lavapura and placed his son over Lopburi (enwiki "Lavo Kingdom").', '阇耶跋摩七世再取罗涡城，以其子治华富里（英文维基“罗涡王国”）。', certainty='disputed')
    EV['1117b'] = ev('Angkorian overlordship over Lavo', '吴哥宗主罗涡', 'evt.invasion', 1117, 1117, [(LAV, 'affected', 'phase'), (KHMER, 'party')],
       'Lavo came under Suryavarman II of Angkor (enwiki "Lavo Kingdom"; disputed).', '罗涡归吴哥苏利耶跋摩二世（英文维基“罗涡王国”；有争议）。', certainty='disputed')
    EV['1155b'] = ev('Lavo embassy to the Song', '罗斛遣使于宋', 'evt.treaty', 1155, 1155, [(LAV, 'party', 'phase')],
       'Lavo (Luohu) sent tribute to the Song court (enwiki "Lavo Kingdom").', '罗斛向宋朝进贡（英文维基“罗涡王国”）。')
EV['1351'] = ev('Foundation of Ayutthaya', '阿瑜陀耶建立', 'evt.unification', 1351, 1351, [(LAV, 'affected', 'end'), (AYU, 'party', 'start')],
   'Ramathibodi I founded Ayutthaya, uniting the Lavo and Suphannaphum houses; Lopburi was held for Ayutthaya by his son Ramesuan (enwiki "Lavo Kingdom", "Ayutthaya Kingdom").',
   '罗摩铁菩提一世建阿瑜陀耶，联合罗涡与素攀武里两系；其子拉梅萱为阿瑜陀耶镇守华富里（英文维基“罗涡王国”“阿瑜陀耶王国”）。')

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(SAG, PIN, 'split_from', start=1315, certainty='certain', source=W, note_en='Saw Yun\'s autonomy (1315–1317), formal secession 1325', note_zh='苏云自治（1315—1317年），1325年正式脱离')
rel(SRI, PAG, 'succeeded_by', certainty='disputed', source=W, note_en='The Pyu realm was absorbed by the expanding Mranma of Pagan; Pagan\'s kings claimed descent from Sri Ksetra', note_zh='骠地为扩张之蒲甘缅人所吸收；蒲甘诸王自称室利差呾罗之后')
rel(TAG, PAG, 'merged_into', start=1050, certainty='probable', source=W, note_en='Part of the Pagan Empire c. 1050–1055', note_zh='约1050—1055年并入蒲甘')
if SW['D3'] == 'a':
    rel(THA, PAG, 'merged_into', start=1057, certainty='disputed', source='enwiki;britannica_myanmar', note_en='Anawrahta\'s conquest (1057)', note_zh='阿奴律陀征服（1057年）')
rel(HAL, SRI, 'succeeded_by', certainty='disputed', source=W, note_en='Sri Ksetra overtook Halin as the premier Pyu city (7th–8th century)', note_zh='室利差呾罗取代汉林为首要骠城（7—8世纪）')
rel(BEI, SRI, 'succeeded_by', certainty='disputed', source=W, note_en='Beikthano was superseded by Sri Ksetra and Halin', note_zh='毗湿奴城为室利差呾罗与汉林所取代')
rel(WAI, LEM, 'succeeded_by', start=818, certainty='probable', source=W, note_en='The political centre moved from Waithali to the Lemro valley', note_zh='政治中心自韦沙里移至勒茂河谷')
rel(LEM, PAG, 'vassal_of', start=1103, end=1287, certainty='disputed', source=W, note_en='Pagan restored Letya Min Nan (1103) and held suzerainty over northern Arakan', note_zh='蒲甘复立勒迪亚敏南（1103年），宗主若开北部')
rel(MRAUK, LEM, 'restoration_of', certainty='probable', source=W, note_en='Min Saw Mon, the last Lemro king, restored as Narameikhla; a new polity because historiography counts Mrauk-U as a new kingdom, founded behind a Bengal army (§3.3 criterion 4)', note_zh='勒茂末王敏梭蒙复国为那罗弥迦罗；因史学视妙乌为新王国且借孟加拉军复国，另为一政权（§3.3第4条）')
rel(DVA, LAV1 or LAV, 'succeeded_by', certainty='disputed', source='enwiki;britannica_dvaravati', note_en='Lopburi, a Dvaravati centre, became the seat of Lavo after the Khmer period', note_zh='堕罗钵底中心之一华富里于高棉时期后成为罗涡之都')
rel(DVA, HAR, 'succeeded_by', certainty='disputed', source=W, note_en='Chronicle tradition: Camadevi came from Lavo to found Haripuñjaya', note_zh='编年传说：佳玛黛维自罗涡北来建哈里奔猜')
rel(DVA, KHMER, 'merged_into', start=1050, certainty='probable', source='britannica_dvaravati', note_en='Khmer domination of the central plain from the 11th century (Britannica)', note_zh='11世纪起高棉统治中部平原（大英百科）')
rel(HAR, LANNA, 'merged_into', start=1292, certainty='certain', source='enwiki;britannica_thailand', note_en='Mangrai took Lamphun (1292)', note_zh='孟莱取南奔（1292年）')
if LAV1:
    rel(LAV1, KHMER, 'merged_into', start=1181, certainty='disputed', source='enwiki;britannica_lopburi', note_en='Jayavarman VII\'s reconquest; Lopburi a Khmer provincial capital', note_zh='阇耶跋摩七世再征服；华富里为高棉行省首府')
    rel(LAV, LAV1, 'restoration_of', certainty='disputed', source='enwiki;britannica_lopburi', note_en='Lavo detached again from Angkor in the late 13th century; a new polity under §3.3 criterion 5', note_zh='罗涡于13世纪末再脱离吴哥；依§3.3第5条另为一政权')

# ------------------------------------------------------------------ 11. exclusions (S128 screen: records of B3)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Dhanyawadi', name_zh='达尼亚瓦底', start=-3325, end=326, outcome='i4', source='enwiki',
  reason_en='The first Arakanese kingdom of the chronicles (from 3325 BCE, ending with Waithali c. 326/370); the kings and dates are legendary and no record of a ruler survives (S128 C010, recorded in S131)',
  reason_zh='编年史中之首个若开王国（自前3325年起，约326/370年为韦沙里所继）；诸王与年代属传说，无君主之记载存世（S128 C010，S131记录）')
X(name_en='Maingmaw and Binnaka', name_zh='曼茂与宾纳卡', start=-200, end=900, start_precision='century', end_precision='century', outcome='i4', related_polity_id=SRI, source='enwiki',
  reason_en='Pyu walled cities in the Kyaukse plains, little excavated: walls but no evidence of a separate administration or a primary centre (T-C1); the chronicles name Binnaka\'s ruler only in the Tagaung legend (S128 C014, recorded in S131)',
  reason_zh='皎施平原之骠人城池，发掘甚少：有城墙而无独立行政或主中心之证据（T-C1）；编年史仅于太公传说中提及宾纳卡之主（S128 C014，S131记录）')
X(name_en='Tang-record names of mainland Southeast Asia (Xiu Luo Fen, Qian Zhi Fu, Zhu Jiang, Jin Lin, Nü Wang, Ju Lou Mi, Yamanadvipa, Kamalanka, Tou Yuan)', name_zh='唐代史籍所见中南半岛诸国（修罗分、千支弗、朱江、金邻、女王、拘蒌蜜、阎摩那洲、迦摩浪迦、投和）',
  start=600, end=900, start_precision='century', end_precision='century', outcome='i4', source='enwiki;xintangshu222c_ws',
  reason_en='Names in the Xin Tangshu, Cefu yuangui and Xuanzang with no agreed location and at most one dated embassy each: no polity can be placed or dated under R4 (S128 C032, recorded in S131)',
  reason_zh='见于《新唐书》《册府元龟》与玄奘之名，位置无定论，各至多一次纪年遣使：依R4无法定位或定年（S128 C032，S131记录）')
X(name_en='Canasapura', name_zh='迦那沙补罗', start=868, end=937, outcome='i4', source='enwiki',
  reason_en='A line of princes in the Mun valley known from two inscriptions (868, 937; Bhagadatta to Sundaravarman); nothing shows it acting independently of Angkor (I1/I2 cannot be shown) (S128 C033, recorded in S131)',
  reason_zh='见于两方碑铭（868、937年；自婆伽达多至孙陀罗跋摩）之蒙河谷王系；无证据显示其独立于吴哥行事（无法证明I1/I2）（S128 C033，S131记录）')
if SW['D2'] == 'b':
    X(name_en='Halin', name_zh='汉林', start=100, end=832, start_precision='century', outcome='i4', related_polity_id=SRI, source='enwiki;stargardt2016',
      reason_en='S131 D2 b: a Pyu walled city with the earliest Pyu inscriptions and the reported Nanzhao sack of 832, but no ruler or government of its own can be shown apart from the Pyu realm led by Sri Ksetra (T-C1)',
      reason_zh='S131 D2 b：有最早骠文碑铭及南诏832年攻破之记载之骠城，但无法证明其在室利差呾罗所领骠地之外另有君主或政府（T-C1）')
    X(name_en='Beikthano', name_zh='毗湿奴城', start=-200, end=400, start_precision='century', end_precision='century', outcome='i4', related_polity_id=SRI, source='enwiki;stargardt2016',
      reason_en='S131 D2 b: the oldest excavated Pyu walled city, with no readable record and no evidence of a government of its own (T-C1)',
      reason_zh='S131 D2 b：最古老之已发掘骠城，无可释读记载，亦无其自有政府之证据（T-C1）')
if SW['D3'] == 'b':
    X(name_en='Thaton Kingdom', name_zh='直通王国', start=850, end=1057, start_precision='century', outcome='non_polity', source='enwiki;aungthwin2005;stadtner2008',
      reason_en='S131 D3 b: no contemporary record names a Thaton kingdom or King Manuha; Aung-Thwin (2005) reads the Mon kingdom and its conquest in 1057 as a post-Pagan legend (Stadtner 2008 disagrees)',
      reason_zh='S131 D3 b：无同时代记载载直通王国或摩奴哈王；昂杜温（2005年）以孟人王国及1057年之征服为蒲甘以后之传说（斯塔德纳2008年持异议）')
if SW['D4'] == 'c':
    X(name_en='Dvaravati', name_zh='堕罗钵底', start=600, end=1050, start_precision='century', end_precision='century', outcome='non_polity', related_polity_id=LAV, source='enwiki;britannica_dvaravati',
      reason_en='S131 D4 c: "a culture, an art style, and a disparate conglomeration of principalities of Mon people" (enwiki); its centres (Nakhon Pathom, U Thong, Lopburi, Si Thep) are not shown to form one polity',
      reason_zh='S131 D4 c：“一种文化、一种艺术风格及孟人诸公国之松散集合”（英文维基）；其诸中心（佛统、乌通、华富里、诗贴）未能证明为同一政权')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (§2a)
XW = [(TAG, 'Pyu City-States', 'part', 'Q1627675', 'Cliopatria draws the Pyu cities as one composite, 84–1045', 'Cliopatria将骠人诸城绘为一个复合实体，84—1045年'),
      (SRI, 'Pyu City-States', 'part', 'Q1627675', 'Sri Ksetra, the largest member of Cliopatria\'s Pyu composite (S128 C011)', '室利差呾罗为Cliopatria骠人复合实体之最大成员（S128 C011）'),
      (PAG, 'Pagan Kingdom', 'same', 'Q888574', 'Snapshots 850–1293', '快照为850—1293年'),
      (MYI, 'Myinsaing Kingdom', 'same', 'Q3446205', 'Snapshots 1294–1313', '快照为1294—1313年'),
      (PIN, 'Kingdom of Pinya', 'same', 'Q3446213', 'Snapshots 1314–1374', '快照为1314—1374年'),
      (SAG, 'Sagaing Kingdom', 'same', 'Q3446223', 'Snapshots 1326–1374', '快照为1326—1374年'),
      (HAR, 'Haripuñjaya', 'same', 'Q255931', 'Snapshots 661–1293', '快照为661—1293年')]
if HAL:
    XW.append((HAL, 'Pyu City-States', 'part', 'Q1627675', 'Member of Cliopatria\'s Pyu composite', 'Cliopatria骠人复合实体之成员'))
if BEI:
    XW.append((BEI, 'Pyu City-States', 'part', 'Q1627675', 'Member of Cliopatria\'s Pyu composite (its snapshots start in 84)', 'Cliopatria骠人复合实体之成员（其快照自84年起）'))
if SW['D4'] == 'c':
    XW.append((LAV, 'Lavo Kingdom', 'same', 'Q1332305', 'Snapshots 638–1394', '快照为638—1394年'))
else:
    XW.append((LAV, 'Lavo Kingdom', 'part', 'Q1332305', 'Cliopatria\'s Lavo Kingdom (638–1394) in its snapshots from 1241' if SW['D4'] == 'a' else 'Cliopatria\'s Lavo Kingdom in its snapshots from 1056', 'Cliopatria之罗涡王国（638—1394年）1241年以后之快照' if SW['D4'] == 'a' else 'Cliopatria之罗涡王国1056年以后之快照'))
if LAV1:
    XW.append((LAV1, 'Lavo Kingdom', 'part', 'Q1332305', 'Cliopatria\'s snapshots 1056–1187', 'Cliopatria之1056—1187年快照'))
if DVA:
    XW.append((DVA, 'Lavo Kingdom', 'part', 'Q1332305', 'Cliopatria\'s "Lavo Kingdom" 638–1027 covers the Dvaravati plain; Cliopatria has no Dvaravati entity', 'Cliopatria之“罗涡王国”638—1027年覆盖堕罗钵底平原；Cliopatria无堕罗钵底实体'))
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #4 Joseon 1392–1592,
#     #5 Kamakura, #6 Western Qin (typical small state), #16 Aksum 301–600, #18 Benin 1440–1600; Angkor Wat (S129) and Borobudur (S130) phases A in Culture.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice farming, iron and brick building: the ordinary technology of mainland Southeast Asia.', '水稻、铁器与砖构：中南半岛通行技术。')
SOC0 = g('C', L + 'no evidence of welfare beyond ordinary village life.', LZ + '除一般村落生活外无民生记载。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC0):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
GOVL = g('C', L + 'kingship known only from monuments; no institutions recorded.', LZ + '王权仅见于遗迹；无制度记载。')
MILL = g('C', L + 'no wars recorded.', LZ + '无战事记载。')
RAT = {}
RAT[TAG] = [CC(g('C', L + 'rice and river trade on the upper Irrawaddy.', LZ + '伊洛瓦底江上游之稻作与河运贸易。'), MILL,
               g('C', L + 'Pyu walls and stupas; its later fame is legend.', LZ + '骠代城墙与佛塔；后世声名出于传说。'), GOVL)]
RAT[SRI] = [CC(g('C', L + 'overland trade between India and China.', LZ + '印中陆路贸易。'), MILL,
               g('B', 'The golden Pali text, among the oldest Pali manuscripts, and the great stupas of Baw Baw Gyi and Payama.', '金叶巴利经为最古巴利写本之一；包包枝、帕亚玛大塔。'),
               GOVL, tech=g('B', 'The largest walled city of Southeast Asia before Angkor, about 1,400–1,850 hectares, with irrigation.', '吴哥以前东南亚最大城池，约1400—1850公顷，兼有灌溉。')),
            CC(g('B', 'Premier Pyu city on the India–China route; gold and silver currency (Man shu).', '印中通道上之首要骠城；以金银为币（《蛮书》）。'), MILL,
               g('B', 'Pyu urn inscriptions, Buddhist art and the pilgrims\' Buddhist country (Xuanzang, Yijing).', '骠文骨灰瓮铭、佛教艺术；玄奘、义净所记佛国。'),
               g('C', 'Dynastic kingship with dated royal burials; no administration recorded.', '有纪年王陵之王统；无行政记载。'),
               tech=g('B', 'Launched the calendar of 638 that became the Burmese calendar.', '颁行638年纪元之历法，后为缅历。')),
            CC(g('B', 'Wealth displayed by the embassy of 802 with 35 musicians.', '802年遣使率乐工三十五人，显其富庶。'),
               g('D', 'Unable to resist the Nanzhao raids that overran the Pyu (832).', '无力抵御南诏破骠（832年）。'),
               g('B', 'Pyu music performed at Chang\'an (802), celebrated by Bai Juyi.', '骠国乐献于长安（802年），白居易有诗。'),
               g('C', L + 'a king and city lords (Xiliyi) named by the Tang.', LZ + '唐史所载国王与城主（悉利移）。'))]
if HAL:
    RAT[HAL] = [CC(g('C', 'Salt production, a prized commodity of the first millennium.', '产盐，为1千纪之珍贵商品。'),
                   g('C', L + 'its sack by Nanzhao (832) ends the polity.', LZ + '南诏攻破（832年）而亡。'),
                   g('C', 'The earliest Pyu inscriptions in Burma.', '缅甸最早之骠文碑铭。'), GOVL)]
if BEI:
    RAT[BEI] = [CC(g('C', L + 'irrigated rice on the edge of the Kyaukse plains.', LZ + '皎施平原边缘之灌溉稻作。'), MILL,
                   g('C', 'Early Buddhist monasteries and a Prakrit seal.', '早期佛教僧院与俗语印章。'), GOVL)]
if SW['D3'] == 'a':
    RAT[THA] = [CC(g('C', L + 'a port trading with South India and Sri Lanka (tradition).', LZ + '与南印度、斯里兰卡贸易之港口（传说）。'),
                   g('C', L + 'taken by Pagan after a siege (1057).', LZ + '围城后为蒲甘所取（1057年）。'),
                   g('C', L + 'remembered as a Theravada centre; disputed by Aung-Thwin.', LZ + '传为上座部中心；昂杜温有异议。'), GOVL)]
PAGR = [CC(g('C', L + 'a dry-zone principality among the Pyu cities.', LZ + '骠城之间之干旱区公国。'), MILL,
           g('C', L + 'kings known from later chronicles; few early monuments.', LZ + '诸王见于后世编年史；早期遗迹甚少。'), GOVL),
        CC(g('B', 'Kyaukse and Minbu irrigation and the ports of Lower Burma.', '皎施、敏巫灌溉与下缅甸诸港。'),
           g('A', 'Anawrahta unified the Irrawaddy valley and took Thaton, founding the first Burmese empire.', '阿奴律陀统一伊洛瓦底江流域、取直通，建第一缅甸帝国。'),
           g('A', 'Theravada established at court; the Shwezigon and the start of the temple age.', '上座部入主宫廷；瑞西光塔，造寺时代之始。'),
           g('B', 'A royal administration that all later Pagan kings followed (enwiki).', '王室行政体系为后世蒲甘诸王所承（英文维基）。'),
           tech=g('B', 'Irrigation works of the Kyaukse plain.', '皎施平原之水利工程。')),
        CC(g('B', 'Agrarian surplus funding temples; trade with Sri Lanka and India.', '农业盈余供造寺；与斯里兰卡、印度通商。'),
           g('B', 'Kyansittha held the empire after the Yamankan rebellion.', '江喜陀于耶曼甘之乱后保全帝国。'),
           g('A', 'The Ananda temple and the Myazedi inscription in four languages (1113).', '阿难陀寺与四语妙齐提碑（1113年）。'),
           g('B', 'Stable succession and royal courts of justice.', '继承稳定，设王室法庭。'),
           tech=g('B', 'Vaulted brick temple architecture of the Ananda type.', '阿难陀式拱顶砖构寺庙建筑。')),
        CC(g('B', 'The widest cultivated area and tax revenue of the dynasty.', '王朝耕地与税收最盛。'),
           g('B', 'The kingdom\'s widest extent, to the upper peninsula and the Salween.', '疆域最广，南至半岛北部、东至萨尔温江。'),
           g('A', 'Sulamani and Gawdawpalin temples; Burmese becomes the literary language.', '苏拉玛尼寺、高道帕林寺；缅文成为书面语。'),
           g('A', 'Sithu II\'s reforms: the palace guard, the Dhammathat law codes and the Sinhalese order.', '悉都二世之改革：宫廷卫队、法典与僧伽罗派。'),
           tech=g('B', 'Mature vaulted architecture and irrigation.', '成熟之拱顶建筑与水利。'),
           soc=g('B', 'Monastic schools spread literacy to the villages.', '寺院教育使识字普及乡村。')),
        CC(g('C', 'Tax-free religious estates eroded crown revenue (enwiki).', '免税宗教田产侵蚀王室收入（英文维基）。'),
           g('D', 'Defeated by the Yuan at Ngasaunggyan and lost the north (1277–1287).', '牙嵩羌败于元军，失北部（1277—1287年）。'),
           g('B', 'Temple building continued until the 1280s.', '造寺延续至1280年代。'),
           g('C', 'Weakening loyalty of courtiers and servicemen.', '朝臣与军役之忠诚日衰。'), tech=g('B', 'Inherited architecture and irrigation.', '承袭之建筑与水利。'))]
if SW['D1'] == 'a':
    PAGR.append(CC(g('D', 'Lower Burma lost to Wareru; revenue in religious hands.', '下缅甸失于伐丽流；财赋归宗教。'),
                   g('D', 'Dependent on Yuan recognition; deposed by his own commanders.', '依赖元朝认可；为部将所废。'),
                   g('C', 'Court culture continued at Pagan.', '蒲甘宫廷文化延续。'),
                   g('D', 'Real power held by the Myinsaing brothers (Britannica: Pagan no longer the centre by 1300).', '实权在敏象三兄弟（大英百科：1300年前蒲甘已非中心）。')))
RAT[PAG] = PAGR
RAT[MYI] = [CC(g('C', 'The Kyaukse granary under the brothers\' control.', '三兄弟掌皎施粮仓。'),
               g('B', 'Repelled the second Mongol invasion at Myinsaing (1301).', '于敏象击退第二次蒙古入侵（1301年）。'),
               g('C', 'Inscriptions in Burmese; Pagan traditions kept.', '缅文碑铭；承袭蒲甘传统。'),
               g('C', 'A co-regency of three brothers with a puppet king.', '三兄弟共同摄政，另立傀儡王。')),
            CC(g('C', 'Central Burma from Tagaung to Prome.', '自太公至卑谬之缅甸中部。'),
               g('B', 'Unified central Burma after the Mongol withdrawal.', '蒙古撤军后统一缅甸中部。'),
               g('C', 'Inscriptions in Burmese; Pagan traditions kept.', '缅文碑铭；承袭蒲甘传统。'),
               g('C', 'Thihathu\'s kingship (1309) ended the co-regency.', '底哈都称王（1309年），共同摄政告终。'))]
RAT[PIN] = [CC(g('C', 'Two of Burma\'s three main granaries.', '掌缅甸三大粮仓之二。'), g('C', 'Failed to prevent Sagaing\'s breakaway.', '未能阻止实皆分离。'),
               g('C', 'Pagan\'s court traditions continued.', '延续蒲甘宫廷传统。'), g('C', 'A de jure heir of Pagan with weak hold on vassals.', '名义上继承蒲甘，难制藩属。')),
            CC(g('C', 'Granaries of Kyaukse.', '皎施粮仓。'), g('D', 'Civil strife between Uzana I and Kyawswa.', '乌扎那一世与觉苏瓦内争。'),
               g('C', 'Ordinary court culture.', '一般宫廷文化。'), g('D', 'Little control over Toungoo and Prome (enwiki).', '难制东吁与卑谬（英文维基）。')),
            CC(g('D', 'The countryside devastated by the Maw raids.', '孟卯入侵蹂躏乡野。'), g('D', 'Sacked by the Maw (1364).', '为孟卯所破（1364年）。'),
               g('C', 'Ordinary court culture.', '一般宫廷文化。'), g('C', 'Brief central authority under Kyawswa I, then breakdown.', '觉苏瓦一世时中央权威短暂恢复，旋即崩解。'))]
RAT[SAG] = [CC(g('C', 'The northern dry zone around Sagaing.', '实皆一带之北部干旱区。'), g('C', 'Won autonomy against Pinya (1315–1317).', '对彬牙争得自治（1315—1317年）。'),
               g('C', 'Ordinary court culture.', '一般宫廷文化。'), g('C', 'A junior branch of the Myinsaing house.', '敏象王室之支系。')),
            CC(g('C', 'Ordinary for its time.', '同时代一般水平。'), g('D', 'Bore the Maw invasions; sacked in 1364.', '首当孟卯入侵；1364年被破。'),
               g('C', 'Ordinary court culture.', '一般宫廷文化。'), g('D', 'Weak kings under the court of Nanda Pakyan.', '南达巴坚当政，诸王羸弱。'))]
LAVG = CC(g('C', L + 'rice of the lower Chao Phraya and trade with China.', LZ + '湄南河下游稻米与对华贸易。'), MILL,
          g('C', 'Lopburi-style Khmer and Mon art.', '华富里式高棉与孟人艺术。'), GOVL)
LAVO = CC(g('C', L + 'rice of the lower Chao Phraya.', LZ + '湄南河下游稻米。'), g('D', 'Under Angkorian overlordship.', '受吴哥宗主。'),
          g('C', 'Lopburi-style Khmer and Mon art.', '华富里式高棉与孟人艺术。'), g('C', 'A local line under Khmer overlordship (disputed).', '吴哥宗主下之本地王统（有争议）。'))
RAT[LAV] = {'a': [LAVG], 'b': [LAVG, LAVO, LAVG, LAVO, LAVG, LAVG], 'c': [LAVG, LAVO, LAVG, LAVO]}[SW['D4']]
if LAV1:
    RAT[LAV1] = [LAVG, LAVO, LAVG]
if DVA:
    RAT[DVA] = [CC(g('B', 'Moated cities, coinage and maritime trade reaching the Mediterranean (a Roman coin at U Thong).', '护城河城池、铸币与远及地中海之海上贸易（乌通出土罗马钱）。'), MILL,
                   g('A', 'Dvaravati Buddhist art and the Mon as "teachers of their conquerors" (Britannica).', '堕罗钵底佛教艺术；孟人为“征服者之师”（大英百科）。'),
                   g('C', L + 'little is known of the administration.', LZ + '行政所知甚少。'))]
RAT[HAR] = [CC(g('C', L + 'rice of the Lamphun basin.', LZ + '南奔盆地稻作。'), g('C', 'Wars with Lavo and the Lawa of the north (chronicles).', '与罗涡及北方拉瓦人交战（编年史）。'),
               g('B', 'Buddhist art in the Dvaravati tradition.', '堕罗钵底传统之佛教艺术。'), GOVL),
            CC(g('C', L + 'rice of the Lamphun basin.', LZ + '南奔盆地稻作。'), g('C', 'Wars with Lavo (12th century).', '与罗涡交战（12世纪）。'),
               g('B', 'The Old Mon steles and the Kukut and Mahabalaram chedis.', '古孟文碑与库库塔、摩诃巴兰塔。'),
               g('C', 'Kings endowing monasteries (Sabbadhisiddhi, 1213–1219).', '诸王布施寺院（萨巴提悉提，1213—1219年）。'))]
RAT[WAI] = [CC(g('B', 'A trading port between Bengal and the Irrawaddy with the earliest coinage of Burma.', '孟加拉与伊洛瓦底江间之贸易港，缅境最早铸币。'), MILL,
               g('B', 'Gupta-style coins and the colossal Buddha of Vesali.', '笈多风格钱币与毗舍离巨佛。'), GOVL),
            CC(g('B', 'Coinage and maritime trade continued.', '铸币与海上贸易延续。'), MILL,
               g('B', 'The Anandacandra inscription, the unique Sanskrit text of Burma.', '阿难陀旃陀罗碑，缅境独有之梵文文献。'),
               g('C', 'A dynasty claiming descent from Shiva, with ties to Sri Lanka.', '自称湿婆后裔之王统，与斯里兰卡有往来。'))]
LEMG = CC(g('C', L + 'rice of the Lemro and Kaladan valleys.', LZ + '勒茂河与加拉丹河谷稻作。'), MILL,
          g('C', L + 'known from the chronicles.', LZ + '见于编年史。'), g('C', L + 'a chronicle king list with usurpations.', LZ + '编年王表，间有篡立。'))
RAT[LEM] = [LEMG,
            CC(g('C', L + 'rice of the Lemro valley.', LZ + '勒茂河谷稻作。'), g('C', 'A king restored by Pagan\'s army (1103).', '借蒲甘军复位（1103年）。'),
               g('C', 'Kawliya\'s Mahati temple.', '高利耶之摩诃提寺。'), g('C', 'Kings under Pagan\'s suzerainty.', '受蒲甘宗主之诸王。')),
            LEMG,
            CC(g('C', L + 'rice of the Lemro valley and the Sandoway coast.', LZ + '勒茂河谷与山多威沿岸稻作。'), g('D', 'Taken by Ava (1406).', '为阿瓦所取（1406年）。'),
               g('C', L + 'known from the chronicles.', LZ + '见于编年史。'), g('C', 'Usurpations after Min Hti\'s death (1389).', '敏底死后篡立相继（1389年）。'))]

RSRC = {TAG: 'enwiki', SRI: 'enwiki;apjrc2019;xintangshu222c_ws', PAG: 'enwiki;britannica_myanmar', MYI: 'enwiki', PIN: 'enwiki', SAG: 'enwiki',
        LAV: 'enwiki;britannica_lopburi', WAI: 'enwiki', LEM: 'enwiki', HAR: 'enwiki;britannica_thailand'}
for k in (HAL, BEI):
    if k: RSRC[k] = 'enwiki;stargardt2016'
if SW['D3'] == 'a': RSRC[THA] = 'enwiki;aungthwin2005'
if DVA: RSRC[DVA] = 'enwiki;britannica_dvaravati'
if LAV1: RSRC[LAV1] = 'enwiki;britannica_lopburi'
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

d.save()
print('S131: switches', SW, 'new', NEW, 'phases', PH)
