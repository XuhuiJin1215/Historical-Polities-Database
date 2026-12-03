"""S86 — S3-G01-S, the East Asia screening (standards v1.33 §2a, v1.34 §10). PROPOSED: run only after Xuhui approves.

The screen itself is notes/review/S3-G01-screening.csv (170 candidates, one outcome each; written by
notes/scripts/s86_screening.py) and the report notes/sessions/2026-11-08-S86-G01-screening.md. Adds get full treatment in the
G01 gap-filling batches; `part` findings go to the batch of the polity concerned. This script records only what is decided
now and backed by an independent source read in S86:
  1. data/sources.csv: four independent references read in S86.
  2. data/exclusions.csv: 34 screened-out candidates (Zhou filter 11, Eighteen Kingdoms appointees 14, Samhan leagues 3,
     Samhan statelets 1, Dongye and Okjeo 2, Da Qi, Manchukuo and the Wang Jingwei regime 3). The other failures in the screen
     are recorded in the gap batches once an independent source has been read (V44).
  3. polities.region_id: the Mongolian-plateau khaganates join East Asia (D8), so the steppe succession is treated in one region.

Switches (recommendation first; every alternative tested with 0 errors):
  D2 Eighteen Kingdoms appointees: 'a' record as i5_v1 (kings installed by the hegemon) | 'b' record nothing (test in G1)
  D6 Samhan: 'a' Mahan, Jinhan, Byeonhan non_polity and the statelets filtered | 'b' record nothing (defer to G1)
  D8 regions: 'a' P00250, P00294, P00663 -> reg.east_asia (old region kept as region2) | 'b' unchanged

Run from the repo root:  python changes/S86_G01_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

D2 = os.environ.get('S86_D2', 'a')
D6 = os.environ.get('S86_D6', 'a')
D8 = os.environ.get('S86_D8', 'a')

d = Data('.', session='S86')

# ---- 1. sources read in S86 (standards v1.34 §10 S7)
d.add_source('gardiner2012', 'Kenneth H. J. Gardiner (trans.), "Chinese Accounts of Koguryŏ and its Neighbours: From the Sanguozhi '
             'Ch. 30, Description of the Eastern Barbarians", The Review of Korean Studies 15(2), 2012, 91–113',
             'https://doi.org/10.25024/review.2012.15.2.004', '2026-11-08', 'Translation of Sanguozhi 30 (Puyŏ, Koguryŏ, Okchŏ)')
d.add_source('ihp2025', '張業祥、孔令偉 等，〈《通典》〈邊防典〉譯注（三）〈東夷上〉〉，《古今論衡》44 (2025)，中央研究院歷史語言研究所',
             'https://www1.ihp.sinica.edu.tw//storage/publish3L/44-8.pdf', '2026-11-08', 'Annotated translation of Tongdian 185 (Ye, Mahan, Chinhan, Pyŏnhan)')
d.add_source('loc', 'Library of Congress, Federal Research Division, Country Studies (South Korea: The Three Kingdoms Period)',
             'https://countrystudies.us/south-korea/3.htm', '2026-11-08', 'Official overview (US Library of Congress)')
d.add_source('cbdb', 'China Biographical Database (CBDB), Harvard University, Academia Sinica and Peking University',
             'https://cbdb.fas.harvard.edu/', '2026-11-08', 'Prosopographical database (CC BY-NC-SA: cited, not copied)')

# ---- 2. exclusions
ZHOU = ('A Zhou fief not in the Shiji tables (Twelve Feudal Lords; Six States) and not Yue or Zhongshan: below the Zhou filter '
        '(I5 filter table; I6) (S86)',
        '周代封国，不见于《史记》十二诸侯年表与六国年表，亦非越或中山：未达周代筛选标准（I5筛选表；I6）（S86）')
for en, zh, s, e in [('Teng', '滕', -1046, -414), ('Zhu (Zou)', '邾（邹）', -1012, -350), ('Xu (Henan)', '许', -1046, -375),
                     ('Eastern Guo', '东虢', -1046, -767), ('Western Guo', '西虢', -1046, -655), ('Huang', '黄', -891, -648),
                     ('Pi', '邳', -1046, -418), ('Tan', '谭', -1046, -684), ('Xing', '邢', -1046, -632),
                     ('Han (Western Zhou state)', '韩（西周封国）', -1046, -764), ('Quan', '权', -1250, -704)]:
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision='circa', region_id='reg.east_asia', outcome='filter',
                    related_polity_id='P00043', reason_en=ZHOU[0], reason_zh=ZHOU[1], source='enwiki;ctext')

if D2 == 'a':
    for en, zh, s, e, king, king_zh in [
            ('Yong', '雍', -206, -205, 'Zhang Han', '章邯'), ('Sai', '塞', -206, -206, 'Sima Xin', '司马欣'),
            ('Zhai', '翟', -206, -206, 'Dong Yi', '董翳'), ('Henan', '河南', -206, -205, 'Shen Yang', '申阳'),
            ('Yin', '殷', -206, -205, 'Sima Ang', '司马卬'), ('Changshan', '常山', -206, -205, 'Zhang Er', '张耳'),
            ('Jiujiang', '九江', -206, -204, 'Ying Bu', '英布'), ('Hengshan', '衡山', -206, -202, 'Wu Rui', '吴芮'),
            ('Linjiang', '临江', -206, -202, 'Gong Ao', '共敖'), ('Liaodong', '辽东', -206, -206, 'Han Guang', '韩广'),
            ('Jiaodong', '胶东', -206, -206, 'Tian Fu', '田市'), ('Jibei', '济北', -206, -206, 'Tian An', '田安'),
            ('Qi (Tian Du)', '齐（田都）', -206, -206, 'Tian Du', '田都'), ('Yan (Zang Tu)', '燕（臧荼）', -206, -202, 'Zang Tu', '臧荼')]:
        d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id='reg.east_asia', outcome='i5_v1', related_polity_id='P00121',
                        reason_en=f'One of the Eighteen Kingdoms: Xiang Yu, Hegemon-King of Western Chu, installed {king} as its king in '
                                  f'206 BCE, so it never had its own succession (I5 V1); it was conquered, absorbed or made a Han vassal '
                                  f'within four years (S86)',
                        reason_zh=f'十八国之一：西楚霸王项羽于前206年立{king_zh}为王，并非本国自主继承（I5 V1）；四年内即被征服、'
                                  f'并入或成为汉之藩属（S86）',
                        source='enwiki;britannica')

if D6 == 'a':
    for en, zh, n, rel in [('Mahan', '马韩', 54, 'P00143'), ('Jinhan', '辰韩', 12, 'P00139'), ('Byeonhan', '弁韩', 12, 'P01396')]:
        d.add_exclusion(name_en=en, name_zh=zh, start=-100, end=300, start_precision='century', end_precision='century',
                        region_id='reg.east_asia', outcome='non_polity', related_polity_id=rel,
                        reason_en=f'A league of about {n} walled-town statelets without standing common institutions acting for its members '
                                  f'(S27; I5 v1.12); Mahan\'s "Jin king" was a nominal head. The kingdom in the data grew out of it (S86)',
                        reason_zh=f'由约{n}个城邑小国组成的松散联盟，无代表成员对外行事的常设共同机构（S27；I5 v1.12）；马韩“辰王”'
                                  f'仅为名义首领。数据中的相应王国由其发展而来（S86）',
                        source='enwiki;britannica;loc')
    d.add_exclusion(name_en='Samhan statelets (e.g. Siljik)', name_zh='三韩小国（如悉直）', start=-100, end=300,
                    start_precision='century', end_precision='century', region_id='reg.east_asia', outcome='filter',
                    reason_en='About 78 statelets existed at once (Sanguozhi), so the I6 filter applies; there is no rank or canonical '
                              'list (F2), and none besides Baekje, Silla and Gaya held others as dependants (F3) (S86)',
                    reason_zh='同时并存约78个小国（《三国志》），适用I6筛选；无等级或公认名单（F2），除百济、新罗、伽倻外无一以他国'
                              '为附庸（F3）（S86）',
                    source='enwiki;loc')

d.add_exclusion(name_en='Dongye (Ye)', name_zh='东濊', start=-200, end=400, start_precision='century', end_precision='century',
                region_id='reg.east_asia', outcome='non_polity', related_polity_id='P00141',
                reason_en='No supreme ruler: marquises, township lords and elders under the Han commanderies and later Goguryeo '
                          '(Sanguozhi 30; Tongdian 185) (S86)',
                reason_zh='无强大君长：侯、邑君、三老分治，先后隶属汉郡与高句丽（《三国志》卷三十；《通典》卷一百八十五）（S86）',
                source='enwiki;ihp2025')
d.add_exclusion(name_en='Okjeo', name_zh='沃沮', start=-200, end=400, start_precision='century', end_precision='century',
                region_id='reg.east_asia', outcome='non_polity', related_polity_id='P00141',
                reason_en='No supreme ruler, each settlement under its own hereditary elder; subject to Goguryeo (Sanguozhi 30) (S86)',
                reason_zh='无大君王，邑落各有长帅世袭；臣属高句丽（《三国志》卷三十）（S86）',
                source='enwiki;gardiner2012')
d.add_exclusion(name_en='Da Qi (Liu Yu)', name_zh='大齐（刘豫）', start=1130, end=1137, region_id='reg.east_asia', outcome='i2_t3',
                related_polity_id='P00507',
                reason_en='A buffer state created and abolished by the Jin, who installed Liu Yu as its ruler (I2 T3) (S86)',
                reason_zh='金所设立并废除的缓冲国，刘豫由金扶立（I2 T3）（S86）', source='enwiki;cbdb')
d.add_exclusion(name_en='Manchukuo', name_zh='满洲国', start=1932, end=1945, region_id='reg.east_asia', outcome='i2_t3',
                related_polity_id='P01032',
                reason_en='A puppet state created by Japan out of the three provinces of Manchuria (I2 T3) (S86)',
                reason_zh='日本以东北三省所建立的傀儡国（I2 T3）（S86）', source='enwiki;britannica')
d.add_exclusion(name_en='Reorganized National Government of the Republic of China (Wang Jingwei regime)', name_zh='汪精卫政权',
                start=1940, end=1945, region_id='reg.east_asia', outcome='i2_t3', related_polity_id='P01032',
                reason_en='Set up with the Japanese in 1940 to govern occupied China from Nanjing (I2 T3); it absorbed the Provisional '
                          '(1937) and Reformed (1938) governments (S86)',
                reason_zh='1940年在日本扶持下于南京成立，统治沦陷区（I2 T3）；并入临时政府（1937）与维新政府（1938）（S86）',
                source='enwiki;britannica')

# ---- 3. regions (D8)
if D8 == 'a':
    for pid, old in [('P00250', 'reg.central_asia'), ('P00294', 'reg.central_asia'), ('P00663', 'reg.north_asia')]:
        assert d.polity(pid)['region_id'] == old, pid
        d.set_polity(pid, region_id='reg.east_asia', region2_id=old, source='enwiki')

d.save()
