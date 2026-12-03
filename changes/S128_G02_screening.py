"""S128 — S3-G02-S, the Southeast Asia screening (standards v1.33 §2a, v1.41 §10; workflow W2/W3, S127). PROPOSED: run only
after Xuhui approves the screening and decides the Rules R1–R7.

The screen is notes/review/S3-G02-screening.csv (154 candidates, one outcome each, written by notes/scripts/s128_screening.py)
and the report notes/sessions/2026-11-11-S128-G02-screening.md. The Rules (R1–R7) change no data now: their standards text is
written by notes/scripts/s128_apply_rules.py with the decided switches, and the batches apply them. This script records only what
no rule question touches:
  1. data/exclusions.csv: 23 screened-out candidates (Japanese- and Dutch-created states 6 i2_t3; risings and short-lived
     republics 9 i3; Siamese and Nguyễn dependencies 5 i5_v1; Yogyakarta and Surakarta 2 i2_t1; the Twelve Warlords i1; UNTAC
     non_polity). Sources: enwiki (v1.41 §10 S4: a Wikipedia-only source is itself the S4 statement).
  2. data/crosswalk_cliopatria.csv: Maynila (S126 hand-over) `same` with P00757.
No switches: every row holds under each option of R1–R7.

Run from the repo root:  python changes/S128_G02_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S128')

ROWS = [
    ("Lady Triệu's rising", '赵妪起义', 248, 248, 'i3', 'P00157',
     'A rising against Eastern Wu in Jiuzhen suppressed within months in 248; no state held for about a year (S128)',
     '248年九真反吴之起事，数月即被平定；未能保有国家约一年（S128）'),
    ("Mai Thúc Loan's rising", '梅叔鸾起义', 722, 722, 'i3', 'P00266',
     'The "Black Emperor" took Annan in 722 and was crushed by the Tang general Yang Sixu the same year: no state held for about a year (S128)',
     '“黑帝”梅叔鸾722年据安南，同年为唐将杨思勖所平；未能保有国家约一年（S128）'),
    ('Kediri under Jayakatwang', '谏义里（查耶卡旺）', 1292, 1293, 'i3', 'P00570',
     'Jayakatwang of Gelang-gelang killed Kertanegara in 1292 and was overthrown by Raden Wijaya and the Mongol force in 1293: under a year (S20 candidate) (S128)',
     '葛郎（谏义里）之查耶卡旺1292年弑格尔塔纳加拉，1293年为拉登·威查耶与元军所灭：不足一年（S20候选）（S128）'),
    ('Twelve Warlords', '十二使君', 965, 968, 'i1', 'P00412',
     'The twelve sứ quân of 965–968 each held a district or two around the Red River delta, not a region (S114 D4 rule); fewer than 30, so tested together and recorded as one row (S128)',
     '965—968年十二使君各据红河三角洲一二州县，未据一方（S114 D4规则）；不足30，合为一条记录（S128）'),
    ('Yogyakarta Sultanate', '日惹苏丹国', 1755, 1950, 'i2_t1', 'P00810',
     "Founded by the Treaty of Giyanti (1755) on lands whose sovereignty Pakubuwono II had ceded to the VOC in 1749; it held them as a VOC fief (I2 T1, as Mataram's end in S20) (S128)",
     '依吉扬提条约（1755年）建于帕库布沃诺二世1749年已割让予荷兰东印度公司主权之土地；以公司封地领有（I2 T1，同S20马打兰之止）（S128）'),
    ('Surakarta Sunanate', '梭罗苏南国', 1745, 1945, 'i2_t1', 'P00810',
     "Mataram's court at Surakarta from 1745; after the cession of 1749 its rulers held the realm from the VOC (I2 T1) (S128)",
     '1745年起马打兰之梭罗朝廷；1749年割让后其君主自荷兰东印度公司受封领国（I2 T1）（S128）'),
    ('Reman', '勒曼', 1810, 1902, 'i5_v1', 'P00899',
     'One of the seven provinces into which Siam split Patani (1808–1810); Siam appointed its rajas (I5 V1) (S128)',
     '暹罗将北大年析为七府（1808—1810年）之一；其拉惹由暹罗任命（I5 V1）（S128）'),
    ('Kubang Pasu', '古邦巴苏', 1839, 1864, 'i5_v1', 'P00899',
     'Carved out of Kedah by Siam (1839) for Tunku Anum, a Siamese client (I5 V1) (S128)',
     '暹罗于1839年自吉打析出予东姑阿努姆，为暹罗附庸（I5 V1）（S128）'),
    ('Perlis (to 1909)', '玻璃市', 1843, 1909, 'i5_v1', 'P00899',
     'Siam made Syed Hussein Jamalullail raja of Perlis (1843) when it restored Kedah; a Siamese dependency until the 1909 transfer (I5 V1) (S128)',
     '暹罗于复吉打时（1843年）立赛义德·侯赛因·贾马卢莱尔为玻璃市拉惹；至1909年移交前为暹罗属地（I5 V1）（S128）'),
    ('Nakhon Chiang Mai (1775/1802–1899)', '清迈（暹罗属国）', 1775, 1899, 'i5_v1', 'P00899',
     'A Siamese tributary whose rulers Bangkok appointed (I5 V1; consistent with S19 D3) (S128)',
     '暹罗朝贡属国，其统治者由曼谷任命（I5 V1；与S19 D3一致）（S128）'),
    ('Principality of Thuận Thành', '顺城镇', 1695, 1832, 'i5_v1', 'P00153',
     'Panduranga after 1695, a Nguyễn client whose kings were crowned with a Vietnamese title (S19 D2) (S128)',
     '1695年后之宾童龙，为阮主附庸，其王受越南封号（S19 D2）（S128）'),
    ('Republic of Biak-na-Bato', '破石洞共和国', 1897, 1897, 'i3', 'P01121',
     "Aguinaldo's republic of 1 November to 14 December 1897, ended by the Pact of Biak-na-Bato (S128)",
     '阿奎纳多之共和国，1897年11月1日至12月14日，以破石洞协定告终（S128）'),
    ('Tagalog Republic (Katipunan)', '他加禄共和国', 1896, 1897, 'i3', 'P01121',
     "The Katipunan's revolutionary government (August 1896 – May 1897), held parts of Cavite for about nine months (S128)",
     '卡蒂普南之革命政府（1896年8月至1897年5月），据甲米地部分地区约九个月（S128）'),
    ('State of Burma', '缅甸国', 1943, 1945, 'i2_t3', 'P01032',
     "Ba Maw's state created by Japan in occupied Burma (I2 T3, as Manchukuo) (S128)",
     '日本于占领下缅甸所建巴莫之国（I2 T3，同满洲国）（S128）'),
    ('Second Philippine Republic', '第二菲律宾共和国', 1943, 1945, 'i2_t3', 'P01032',
     "Laurel's republic created under the Japanese occupation (I2 T3) (S128)",
     '日本占领下所建劳雷尔之共和国（I2 T3）（S128）'),
    ('Empire of Vietnam', '越南帝国', 1945, 1945, 'i2_t3', 'P01032',
     "Bảo Đại's state sponsored by Japan after its coup against the French (March–August 1945; I2 T3) (S128)",
     '日本推翻法国统治后扶植之保大政权（1945年3—8月；I2 T3）（S128）'),
    ('Kingdom of Kampuchea (1945)', '柬埔寨王国（1945年）', 1945, 1945, 'i2_t3', 'P01032',
     "Sihanouk's kingdom proclaimed under Japanese sponsorship (March–October 1945; I2 T3) (S128)",
     '日本扶植下宣告之西哈努克王国（1945年3—10月；I2 T3）（S128）'),
    ('Kingdom of Luang Prabang (1945)', '琅勃拉邦王国（1945年）', 1945, 1945, 'i2_t3', 'P01032',
     'Proclaimed under Japanese sponsorship (April–October 1945; I2 T3) (S128)',
     '日本扶植下宣告（1945年4—10月；I2 T3）（S128）'),
    ('Lao Issara government', '自由老挝政府', 1945, 1946, 'i3', 'P01124',
     'Held Vientiane from October 1945 to the French return in April 1946 (about six months), then in exile in Bangkok to 1949 (S128)',
     '1945年10月至1946年4月法军返回期间据万象（约六个月），其后流亡曼谷至1949年（S128）'),
    ('State of East Indonesia and the other Dutch-created federal states', '东印度尼西亚邦等荷兰所建联邦邦', 1946, 1950, 'i2_t3', 'P00950',
     'Created by the Netherlands during the revolution with Dutch reserved powers (I2 T3); merged into the Republic of Indonesia in 1950 (S128)',
     '荷兰于印尼革命期间所建、荷方保留权力之诸邦（I2 T3）；1950年并入印度尼西亚共和国（S128）'),
    ('Republic of South Maluku', '南马鲁古共和国', 1950, 1950, 'i3', 'P01141',
     'Proclaimed at Ambon (25 April 1950); Ambon fell in November 1950, then guerrilla resistance on Seram and an exile government (S128)',
     '1950年4月25日于安汶宣告；同年11月安汶失守，其后于斯兰岛游击并有流亡政府（S128）'),
    ('Democratic Republic of East Timor (1975)', '东帝汶民主共和国（1975年）', 1975, 1975, 'i3', 'P01345',
     "FRETILIN's proclamation of 28 November 1975, ended by the Indonesian invasion of 7 December (S128)",
     '革阵1975年11月28日宣告，12月7日为印尼入侵所终（S128）'),
    ('UNTAC', '联合国柬埔寨过渡时期权力机构', 1992, 1993, 'non_polity', 'P01337',
     'The UN Transitional Authority administered Cambodia under the Paris Agreements while the Supreme National Council embodied its sovereignty: an international administration, not a polity (S128)',
     '依巴黎协定由联合国过渡时期权力机构管理柬埔寨，主权由全国最高委员会体现：国际管理机构，非政治实体（S128）'),
]
for en, zh, s, e, out, rel, why, why_zh in ROWS:
    extra = {'start_precision': 'circa'} if en in ('Twelve Warlords',) else {}
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id='reg.southeast_asia', outcome=out, related_polity_id=rel,
                    reason_en=why, reason_zh=why_zh, source='enwiki', **extra)

d.set_crosswalk('P00757', 'Maynila', relation='same', wikidata='Q4401247',
                note_en='Snapshots 1521–1599 (Cliopatria continues the polygon past the Spanish conquest of 1571); the A7 screen had placed '
                        'the row in East Asia (S126 hand-over)',
                note_zh='快照为1521—1599年（Cliopatria之多边形延至1571年西班牙征服之后）；A7筛查误置于东亚（S126移交）', source='cliopatria')
d.save()
