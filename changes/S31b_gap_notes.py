"""S31b — Gap explanations (standards v1.13, §3.3a).

Every span that follows a gap now opens with the gap and its cause, so the polity page on the website explains why the
polity was interrupted: "After a gap (A–B: cause), …" / "经中断（A—B年：原因）后，…"; for v1.9 dependency gaps
"After a dependency gap (A–B: …), …" / "经依附中断（A—B年：……）后，…". A and B are the last year of the earlier span and
the first year of the later one (the years shown on the page). Causes come from the add_gap / merge entries in
changes/log.csv (S12–S30) and the standing notes. Also moves two end notes that sat on the first span (Cappadocia,
Arsacid Armenia restored) to the last span.

Run from the repo root:  python changes/S31b_gap_notes.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S31b')
W = 'enwiki'


def yrs(a, b):
    if a < 0 and b < 0:
        return f'{-a}–{-b} BCE', f'前{-a}—前{-b}年'
    if a < 0:
        return f'{-a} BCE–{b} CE', f'前{-a}—{b}年'
    return f'{a}–{b}', f'{a}—{b}年'


# (polity, span_no, cause_en, cause_zh, rest_en, rest_zh, dependency). rest None = keep the current note as the rest.
G = [
    ('P00046', 2, 'annexed by Chu', '为楚所灭', 'King Ping of Chu restored Duke Hui of the Chen house (529 BCE)', '楚平王复立陈惠公（前529年）'),
    ('P00047', 2, 'annexed by Chu', '为楚所灭', 'King Ping of Chu restored Marquis Ping of the Cai house (529 BCE)', '楚平王复立蔡平侯（前529年）'),
    ('P00048', 2, 'conquered by Qi after the crisis of Kuai\'s abdication to Zizhi', '燕王哙让位子之致乱，为齐所破',
     'King Zhao, Kuai\'s son, installed with Zhao\'s help (311 BCE)', '哙之子燕昭王得赵国扶立即位（前311年）'),
    ('P00103', 2, 'Perdiccas conquered Cappadocia and executed Ariarathes I; Eumenes ruled it as satrap', '佩尔狄卡斯征服卡帕多细亚、处死阿里阿拉特斯一世，欧迈尼斯任总督',
     'Ariarathes II recovered his father\'s kingdom c. 301 (same house and title, §3.3). Ends 36 BCE, when Antony deposed Ariarathes X and '
     'appointed Archelaus. Nominally continued until 17 CE (annexed by Tiberius)',
     '约前301年阿里阿拉特斯二世收复父国（同一王室与称号，§3.3）。前36年安东尼废阿里阿拉特斯十世、立阿基劳斯而止。名义上延续至17年（提比略吞并）'),
    ('P00107', 2, 'Qin deposed the king and made Minyue the Minzhong commandery', '秦废其王，置闽中郡',
     'the Han restored the same king, Wuzhu (202 BCE)', '汉复立无诸为闽越王（前202年）'),
    ('P00153', 2, 'Khmer occupation; a Khmer province under a puppet government', '高棉占领，以傀儡政府为高棉行省',
     'Jaya Paramesvaravarman II restored independence after the Khmer withdrawal (1220). Ends with the Nguyễn conquest of Panduranga '
     '(1692–1693). The Principality of Thuận Thành (1695–1832) was a Nguyễn client state whose kings were crowned by the Nguyễn (I5 V1)',
     '高棉撤军后阇耶波罗密首罗跋摩二世复国（1220年）。1692—1693年阮主征服宾童龙而止。顺城镇（1695—1832）为阮主附庸，国王由阮主册立（I5 V1）'),
    ('P00188', 2, 'Qifu Qiangui surrendered to Later Qin', '乞伏乾归降于后秦', 'Qifu Qiangui re-established Western Qin himself (409)', '乞伏乾归自行复国（409年）'),
    ('P00255', 2, 'Alauddin Khalji took Chittor', '阿拉丁·卡尔吉攻陷奇托尔', None, None),
    ('P00266', 2, 'Wu Zetian proclaimed her own Zhou dynasty', '武则天自立武周', 'Zhongzong restored the Tang (705): same house, title and order (§3.3)',
     '中宗复唐（705年）：同一皇室、国号与制度（§3.3）'),
    ('P00282', 2, 'Mazyar of the Qarinvand killed Shapur and held the Bavand lands', '卡伦家族之马兹亚尔杀沙普尔，据巴万德领地',
     'Bavand rule resumed after Mazyar\'s fall (839). Kayusiyya line to c. 1006 (then Ziyarid vassals), Ispahbadiyya line 1074–1210 at Sari; '
     'ended when Rustam V was murdered and Tabaristan annexed by the Khwarazmshah (1210)',
     '马兹亚尔败亡后巴万德统治恢复（839年）。卡尤斯支至约1006年（其后附庸齐亚尔王朝），伊斯帕赫巴德支1074—1210年都萨里；鲁斯塔姆五世遇害、塔巴里斯坦并入花剌子模而止（1210年）'),
    ('P00327', 2, 'the Vietnamese province of Trấn Tây, with Ang Mey as a puppet queen', '越南镇西省，安眉为傀儡女王',
     'Ang Duong, brother of Ang Chan II, restored the kingdom; joint Siamese–Vietnamese suzerainty from 1845, coronation 1848 (§3.3); '
     'French protectorate 1863 (I2). Nominally continued under the French protectorate until 1953',
     '安赞二世之弟安东复国；1845年起暹越共同宗主，1848年加冕（§3.3）；1863年成为法国保护国（I2）。名义上在法国保护下延续至1953年'),
    ('P00350', 2, 'Samanid occupation of Sistan', '萨曼王朝占领锡斯坦', None, None),
    ('P00402', 2, 'Buyid occupation of Gorgan and Tabaristan; Qabus in exile with the Samanids', '布韦希王朝占领戈尔甘与塔巴里斯坦；卡布斯流亡萨曼王朝', None, None),
    ('P00411', 2, 'Gao Shengtai\'s Dazhong regime', '高升泰建大中国', 'Duan Zhengchun restored the Duan house and the Dali title (1096; §3.3)',
     '段正淳复段氏与大理国号（1096年；§3.3）'),
    ('P00460', 2, 'Sulayhid conquest of Zabid', '苏莱希王朝攻占扎比德', None, None),
    ('P00460', 3, 'Sulayhid reconquest', '苏莱希王朝再度攻占', None, None),
    ('P00462', 2, 'Fatimid rule of Aleppo; from 1042 Thimal was a Fatimid-appointed governor', '法蒂玛王朝统治阿勒颇；1042年起帖马尔为法蒂玛所任总督', None, None),
    ('P00462', 3, 'Thimal exchanged Aleppo for Fatimid governorships', '帖马尔以阿勒颇换取法蒂玛官职', None, None),
    ('P00522', 2, 'the confederation broke up after Yesügei\'s death', '也速该死后部众离散',
     'his son Temüjin was elected khan (1189): same house and title (§3.3)', '其子铁木真被推举为汗（1189年）：同一家族与称号（§3.3）'),
    ('P00550', 2, 'John II Komnenos retook Cilicia and carried off Leo I and his sons', '约翰二世·科穆宁收复奇里乞亚，掳利翁一世父子', None, None),
    ('P00565', 2, 'conquered by Kotte (Sapumal Kumaraya)', '为科特王国（萨普马尔王子）征服', None, None),
    ('P00591', 2, 'Ottoman annexation', '奥斯曼吞并', None, None),
    ('P00599', 2, 'Ottoman annexation', '奥斯曼吞并', None, None),
    ('P00611', 2, 'Toungoo conquest of Pegu', '东吁攻占勃固',
     'Smim Sawhtut and Smim Htaw restored the kingdom (1550–1552; §3.3: same house claimed, same title, gap ≤ 25)',
     '斯敏梭都、斯敏陶复国（1550—1552年；§3.3：自称同一王室、同一称号、间隔不超过25年）'),
    ('P00655', 2, 'Toungoo vassal after the fall of Ayutthaya', '阿瑜陀耶陷落后为东吁藩属', 'Naresuan declared independence (1584; §3.3a)',
     '纳黎萱宣布独立（1584年；§3.3a）', True),
    ('P00657', 2, 'Burmese-appointed kings and interregnum', '缅甸所立国王及空位期', 'Setthathirath\'s son Nokeo Koumane restored the kingdom (1591; §3.3a)',
     '塞塔提拉之子诺乔·古曼复国（1591年；§3.3a）', True),
    ('P00392', 2, 'Yuan dependency: kings married to Yuan princesses, Yuan resident officials', '元朝附属：国王尚元公主，元朝设官驻守',
     'Gongmin restored full independence (1356; §3.3a)', '恭愍王恢复完全独立（1356年；§3.3a）', True),
    ('P00708', 2, 'Mạc Đăng Dung usurped the throne', '莫登庸篡位',
     'Revival Lê: Lê Trang Tông, son of Lê Chiêu Tông, enthroned (1533; §3.3); effective power with the Trịnh lords',
     '黎中兴：黎昭宗之子黎庄宗即位（1533年；§3.3）；实权在郑主'),
    ('P00723', 2, 'Dutch vassal treaty; sultans appointed by the VOC (V1)', '荷兰附庸条约，苏丹由荷兰东印度公司任命（V1）',
     'Nuku, son of Sultan Jamaluddin, took Tidore with British help (1797; §3.3); his successor Zainal Abidin was driven out by 1810',
     '贾马鲁丁苏丹之子努库借英国之助取蒂多雷（1797年；§3.3）；继任者再纳·阿比丁至1810年被逐'),
    ('P00725', 2, 'French conquest; the Cispadane and Cisalpine Republics, then the Napoleonic Kingdom of Italy', '法军征服；奇斯帕达纳与奇萨尔皮尼共和国，继为拿破仑意大利王国',
     'Francis IV, legal heir of Ercole III through his mother Maria Beatrice d\'Este, restored (1814; §3.3)',
     '经其母玛丽亚·贝亚特丽切·德斯特为埃尔科莱三世合法继承人之弗朗切斯科四世复位（1814年；§3.3）'),
    ('P00785', 2, 'Raja Kecil of Siak seized the throne', '锡亚克之拉惹基吉夺位',
     'Sulaiman, son of Abdul Jalil IV, restored with Bugis help (1722; §3.3)', '阿卜杜勒·贾里勒四世之子苏莱曼借布吉斯人之助复位（1722年；§3.3）'),
    ('P00805', 2, 'French occupation; the Kingdom of Etruria, then annexation to France', '法国占领；伊特鲁里亚王国，继而并入法国',
     'Ferdinand III himself returned (1814; §3.3)', '斐迪南三世本人复位（1814年；§3.3）'),
    ('P00855', 2, 'Napoleon installed Joseph Bonaparte; the Peninsular War', '拿破仑立约瑟夫·波拿巴；半岛战争',
     'Ferdinand VII returned and restored the absolute monarchy (1813–1814; §3.3)', '斐迪南七世归国，恢复君主专制（1813—1814年；§3.3）'),
    ('P00927', 2, 'Faustin Soulouque\'s Second Empire of Haiti', '苏卢克之海地第二帝国',
     'the republic re-established and the Constitution of 1846 put back in force (1859; §3.3)', '共和国重建，恢复1846年宪法（1859年；§3.3）'),
    ('P00965', 2, 'British occupation; Shah Shuja installed at Kabul (First Anglo-Afghan War)', '英国占领；沙·舒贾被立于喀布尔（第一次英阿战争）', None, None),
    ('P00979', 2, 'the Second Hellenic Republic', '希腊第二共和国',
     'George II returned and the monarchical Constitution of 1911 was put back in force (1935; §3.3)', '乔治二世复位，恢复1911年君主宪法（1935年；§3.3）'),
    ('P00999', 2, 'French intervention and the Second Mexican Empire', '法国干涉与墨西哥第二帝国',
     'the Restored Republic under the Constitution of 1857 (1867; §3.3)', '依1857年宪法恢复共和（1867年；§3.3）'),
    ('P01061', 2, 'Chinese occupation', '中国占领', 'the Bogd Khan restored (1921), then under the People\'s Government; one polity per §3.3 (S12)',
     '博格达汗复位（1921年），继在人民政府下；按§3.3视为同一政权（S12）'),
    ('P01166', 2, 'Bokassa\'s Central African Empire', '博卡萨之中非帝国',
     'David Dacko, the first president, returned and the republic was restored (1979; §3.3)', '首任总统达科复任，恢复共和（1979年；§3.3）'),
    ('P01359', 2, 'the Islamic Republic of Afghanistan', '阿富汗伊斯兰共和国', None, None),
    ('P01376', 2, 'Rinchan\'s seizure of power', '林钦夺权', None, None),
    ('P01381', 2, 'Mirza Haidar Dughlat ruled for Humayun through puppet sultans (V1)', '米尔扎·海达尔·杜格拉特以傀儡苏丹为胡马雍统治（V1）', None, None),
    ('P01391', 2, 'Burmese occupation (the Seven Years Devastation)', '缅甸占领（七年浩劫）', None, None),
    ('P01401', 2, 'Pontic occupation under Mithridates VI', '米特拉达梯六世之本都占领', None, None),
    ('P01404', 2, 'Shapur II occupied Armenia after capturing Arshak II', '沙普尔二世俘阿尔沙克二世后占领亚美尼亚',
     'Pap, son of Arshak II, restored by Valens (370). Ended by the partition between Rome and Persia (387). Nominally continued in Persarmenia '
     'until 428 under kings named by the Sasanians (Khosrov IV, Vramshapuh, Artaxias IV)',
     '阿尔沙克二世之子帕普由瓦伦斯扶立复位（370年）。387年罗马与波斯瓜分而止。名义上在波斯亚美尼亚延续至428年，诸王由萨珊所立（霍斯罗夫四世、弗拉姆沙普赫、阿尔塔什斯四世）'),
]

# end notes that sat on the first span: give span 1 a note of its own (the end note moves to the last span above)
d.set_span('P00103', 1, source=W, note_en='Ariarathes I ruled Cappadocia in his own right after the fall of the Achaemenids (c. 331)',
           note_zh='阿契美尼德覆灭后阿里阿拉特斯一世自主统治卡帕多细亚（约前331年）')
d.set_span('P01404', 1, source=W, note_en='Tiridates III, son of Khosrov II, restored with Roman help after 35 years of Sasanian rule (287; Peace of Nisibis 298)',
           note_zh='霍斯罗夫二世之子梯里达底三世于萨珊统治35年后借罗马之助复国（287年；298年尼西比斯和约）')

for pid, n, cen, czh, ren, rzh, *dep in G:
    sp = {s['span_no']: s for s in d.spans(pid)}
    prev, s = sp[str(n - 1)], sp[str(n)]
    a, b = int(prev['end']), int(s['start'])
    ye, yz = yrs(a, b)
    ren = s['note_en'] if ren is None else ren
    if ren.startswith('Restored'):
        ren = 'r' + ren[1:]
    rzh = s['note_zh'] if rzh is None else rzh
    if dep and dep[0]:
        en, zh = f'After a dependency gap ({ye}: {cen}), {ren}', f'经依附中断（{yz}：{czh}）后，{rzh}'
    else:
        en, zh = f'After a gap ({ye}: {cen}), {ren}', f'经中断（{yz}：{czh}）后，{rzh}'
    d.set_span(pid, n, source=s['source'] or W, note_en=en, note_zh=zh)

# Chinese wording of the existing dependency-gap notes: 经dependency gap（ → 经依附中断（
for s in list(d.t['spans']):
    if s['note_zh'].startswith('经dependency gap（'):
        d.set_span(s['polity_id'], int(s['span_no']), source=s['source'] or W, note_zh='经依附中断（' + s['note_zh'][len('经dependency gap（'):])

d.save()
