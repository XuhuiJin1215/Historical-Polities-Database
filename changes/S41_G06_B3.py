"""S41 — Stage 2.9, regional pass G06 West, Central and Southern Africa, batch B3: polities starting 1800–1959 (19).

The jihad states (Sokoto, Hamdullahi, Tukulor, Samori), Liberia and Maryland, the Fante Confederacy, Ghana (realm) and
Guinea, the Yeke kingdom and Tippu Tip's state, the Zulu and Ndebele kingdoms, the Boer republics (Natalia, Zoutpansberg,
South African Republic, Orange Free State, Nieuwe Republiek) and the Union of South Africa. Spans checked against English
Wikipedia.
Rules: I1–I5, I5 V1 (S39–S40), I2 end notes (v1.11), §3.3, §3.3a (+ v1.13 gap notes), v1.9 republics, v1.14 communist
party-states (Guinea checked), R1 realm → republic.
Decisions are switches below (see notes/sessions/2026-11-04-S41-G06-B3.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S41_G06_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S41) -----------------------------------------------------------------------------------------
NOTES = True          # D1: precision, certainty, source and a note on every B3 span; names; relations
ZULU_END = 1879       # D2: Zulu: 1879 = Anglo-Zulu War, Cetshwayo captured, the kingdom divided into 13 chiefdoms under
                      #     British-appointed chiefs; Cetshwayo's restoration (1883) and Dinuzulu's installation with Boer
                      #     help (1884) were imposed by outsiders (V1) → nominal; 1887 = keep (British annexation)
ZAR_GAP = True        # D3: South African Republic: gap 1877–1881 (British annexation; the republic and its Volksraad
                      #     restored by the Pretoria Convention, §3.3); official name Transvaal State 1881–1884
UTETERA_END = 1887    # D4: Tippu Tip's state (Sultanate of Utetera): 1887 = Tippu Tip accepts appointment as Congo Free
                      #     State governor of Stanley Falls with a Free State resident (enwiki infobox 1860–1887; cf. Beni
                      #     Abbas 1839); 1894 = keep (end of the Congo Arab war)
MTHWAKAZI = 1823      # D5: Mthwakazi (Ndebele kingdom): 1823 = Mzilikazi breaks with Shaka and founds the kingdom (enwiki:
                      #     House of Khumalo, reign c. 1823; moved from the Transvaal to Matabeleland 1838–1840, the same
                      #     state); 1840 = keep (enwiki infobox, settlement in Matabeleland)
GUINEA_SPLIT = False  # D6: Guinea under Sékou Touré: PDG party-state (People's Revolutionary Republic 1978–1984) but not
                      #     constitutionally Marxist–Leninist (Touré rejected class struggle; "non-capitalist path") →
                      #     no split under v1.14 (v1.9 republic rule). True = treat as a communist party-state built by the
                      #     founding regime (clause 3) ending with the 1984 coup (clause 1): split at 1984 — NOT scripted

d = Data('.', session='S41')
W = 'enwiki'
C, DIS = 'circa', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


B3 = ['P00922', 'P00958', 'P01000', 'P01009', 'P01012', 'P01031', 'P01039', 'P01152', 'P01158', 'P01016', 'P01019', 'P00957',
      'P00987', 'P00993', 'P01005', 'P01010', 'P01013', 'P01044', 'P01058']

# Sokoto: the sultan installed by the British after the conquest
d.delete_ruler(rid('P00922', 'Muhammadu Attahiru II'), source=W,
               reason='installed by Lugard after the British took Sokoto (March 1903; I2/V1)')

# ---- D2 Zulu ----------------------------------------------------------------------------------------------------------
if ZULU_END != 1887:
    span('P00957', end=ZULU_END, drop_phases=True)
    d.set_ruler(rid('P00957', 'Cetshwayo kaMpande'), end=1879, source=W, reason='captured after Ulundi (August 1879)',
                note_en='Captured after Ulundi (1879) and exiled; restored by the British over central Zululand (1883); died 1884',
                note_zh='乌伦迪之战后被俘流放（1879年）；1883年英国使其复位统治祖鲁兰中部；1884年卒')
    d.delete_ruler(rid('P00957', 'Dinuzulu kaCetshwayo'), source=W,
                   reason='installed in 1884 with the help of Boer volunteers, who took land for the Nieuwe Republiek in return (V1)')

# ---- D3 South African Republic ---------------------------------------------------------------------------------------
if ZAR_GAP:
    d.add_gap('P01010', last_year=1877, resume_year=1881, source=W,
              note_en='After a gap (1877–1881: British annexation as the Transvaal Colony), the Boers proclaimed the restoration of '
                      'the republic (December 1880) and won the First Boer War; the Pretoria Convention (1881) restored '
                      'self-government under British suzerainty as the "Transvaal State", and the London Convention (1884) the name '
                      'South African Republic (same republic and Volksraad, §3.3). British forces took Pretoria (1900) and annexed it, '
                      'but the government fought on in the field until the Treaty of Vereeniging (1902)',
              note_zh='经中断（1877—1881年：被英国吞并为德兰士瓦殖民地）后，布尔人宣布恢复共和国（1880年12月）并赢得第一次布尔战争；'
                      '《比勒陀利亚协定》（1881年）在英国宗主权下恢复自治，称"德兰士瓦国"，《伦敦协定》（1884年）复名南非共和国（同一共和国与人民议会，§3.3）。'
                      '1900年英军取比勒陀利亚并宣布吞并，然政府在野战中坚持至《弗里尼欣和约》（1902年）')
    d.add_name('P01010', 'official', 'Transvaal State', '德兰士瓦国', start=1881, end=1884, source=W,
               note_en='Name imposed by the Pretoria Convention (1881) until the London Convention (1884)',
               note_zh='《比勒陀利亚协定》（1881年）所定之名，至《伦敦协定》（1884年）止')

# ---- D4 Utetera ---------------------------------------------------------------------------------------------------------
if UTETERA_END != 1894:
    span('P01019', end=UTETERA_END)
    d.set_ruler(rid('P01019', 'Tippu Tip'), end=1887, source=W,
                reason='accepted appointment as Congo Free State governor of Stanley Falls (24 February 1887)')
    d.delete_ruler(rid('P01019', 'Sefu bin Hamad'), source=W,
                   reason='ruled at Kasongo for his father under the Free State arrangement and led the revolt of 1892–1893')

# ---- D5 Mthwakazi -------------------------------------------------------------------------------------------------------
if MTHWAKAZI != 1840:
    span('P00993', start=MTHWAKAZI, start_precision=C)
    d.set_ruler(rid('P00993', 'Mzilikazi'), start=MTHWAKAZI, start_precision=C, source=W, reason='enwiki: reign c. 1823–1868')

# ---- D1 notes --------------------------------------------------------------------------------------------------------
if NOTES:
    N = {
        'P00922': dict(
            note_en='Caliphate founded by Usman dan Fodio\'s jihad against Gobir (1804); the emirates (Kano, Zaria and others) were '
                    'governed by emirs appointed or confirmed by the caliph; Gwandu was the western co-capital. Ends with the British '
                    'conquest of Kano and Sokoto (1903). Nominally continued: the Sultan of Sokoto remains a traditional ruler',
            note_zh='乌斯曼·丹·福迪奥讨伐戈比尔之圣战所建哈里发国（1804年）；各酋长国（卡诺、扎里亚等）由哈里发任命或确认之埃米尔治理；关杜为西部副都。'
                    '1903年英国攻取卡诺与索科托而止。名义上延续：索科托苏丹至今为传统统治者'),
        'P00958': dict(
            note_en='Massina caliphate founded by Seku Amadu (1818), capital Hamdullahi. Conquered by Umar Tall (1862)',
            note_zh='塞库·阿马杜所建马西纳哈里发国（1818年），都哈姆杜拉希。1862年为乌马尔·塔勒所灭'),
        'P01000': dict(
            note_en='Independence of the American Colonization Society colony declared 26 July 1847. One polity under the republic rule '
                    '(v1.9): the coup of 1980 (People\'s Redemption Council), the civil wars of 1989–1997 and 1999–2003 and the interim '
                    'governments are phases; the state never ceased',
            note_zh='美国殖民协会殖民地于1847年7月26日宣布独立。依共和国规则（v1.9）为同一政体：1980年政变（人民救赎委员会）、1989—1997与1999—2003年内战及历届过渡政府均为阶段；国家未曾中断'),
        'P01009': dict(
            note_en='Tijaniyya state of Umar Tall, from his jihad at Dinguiraye (1852); took Kaarta (1854), Ségou (1861) and Hamdullahi '
                    '(1862). Ahmadu ruled from Ségou after 1864. The French took Ségou (1890) and Bandiagara (1893)',
            note_zh='乌马尔·塔勒之提贾尼教团国家，始于其丁吉拉耶圣战（1852年）；取卡尔塔（1854年）、塞古（1861年）、哈姆杜拉希（1862年）。1864年后艾哈迈杜都塞古。法军取塞古（1890年）与班贾加拉（1893年）'),
        'P01012': dict(
            note_en='Maryland in Africa declared independence from the Maryland State Colonization Society (1854); annexed by Liberia '
                    'after a war with the Grebo (1857)',
            note_zh='非洲马里兰脱离马里兰州殖民协会宣布独立（1854年）；与格雷博人交战后于1857年并入利比里亚'),
        'P01031': dict(
            note_en='Confederation of the Fante states with a constitution, council and rotating king-presidents (I5 confederation, '
                    'v1.12). Suppressed by the British and absorbed into the Gold Coast Colony (1873–1874)',
            note_zh='范特诸邦之邦联，有宪法、议会与轮任王-总统（I5邦联，v1.12）。为英国压制，1873—1874年并入黄金海岸殖民地'),
        'P01039': dict(
            note_en='Wassoulou state of Samori Ture (faama from 1878, almami from 1884); moved east to Kong and Bouna in the 1890s. Ends '
                    'with his capture by the French (September 1898)',
            note_zh='萨摩里·图雷之瓦苏卢国家（1878年起为法马，1884年起为阿尔马米）；1890年代东迁至孔格与布纳。1898年9月为法国所俘而止'),
        'P01152': dict(
            note_en='Commonwealth realm from independence (6 March 1957) until the republic (1 July 1960, R1)',
            note_zh='自独立（1957年3月6日）至共和国成立（1960年7月1日，R1）为英联邦王国'),
        'P01158': dict(
            note_en='Independence by referendum (2 October 1958). Sékou Touré\'s PDG party-state (People\'s Revolutionary Republic '
                    '1978–1984) was not constitutionally Marxist–Leninist, so v1.14 does not apply; one polity under the republic '
                    'rule (v1.9) through the coups of 1984, 2008 and 2021',
            note_zh='经公投独立（1958年10月2日）。塞古·杜尔之几内亚民主党党国体制（1978—1984年人民革命共和国）宪法上非马列主义，故不适用v1.14；依共和国规则（v1.9），历经1984、2008、2021年政变仍为同一政体'),
        'P01016': dict(start_precision=C,
            note_en='Garanganze (Yeke) kingdom of Msiri in Katanga (c. 1856). Ends when Msiri was killed by the Stairs expedition of the '
                    'Congo Free State (December 1891)',
            note_zh='加兰甘泽（耶凯）王国，姆西里建于加丹加（约1856年）。1891年12月姆西里为刚果自由邦斯泰尔斯远征队所杀而止'),
        'P01019': dict(start_precision=C, certainty=DIS,
            note_en=('Tippu Tip\'s state at Kasongo, built on the Sultanate of Utetera (enwiki: 1860; his rule there dates between 1867 '
                     'and 1874), loyal in name to the Sultan of Zanzibar. Ends when he accepted appointment as Congo Free State governor '
                     'of Stanley Falls, with a Free State resident (February 1887). His son Sefu led the revolt of the Congo Arab war '
                     '(1892–1893); the Free State took Kasongo (1893)') if UTETERA_END == 1887 else
            'Tippu Tip\'s state at Kasongo; ends with the Congo Arab war (1894)',
            note_zh=('蒂普·蒂普于卡松戈之国家，建于乌特特拉苏丹国之上（英文维基：1860年；其统治始于1867至1874年间），名义上忠于桑给巴尔苏丹。'
                     '1887年2月接受任命为刚果自由邦斯坦利瀑布总督并设自由邦驻扎官而止。其子塞富领导刚果阿拉伯战争之反抗（1892—1893年）；1893年自由邦攻取卡松戈')
            if UTETERA_END == 1887 else '蒂普·蒂普于卡松戈之国家；1894年刚果阿拉伯战争结束而止'),
        'P00957': dict(start_precision=C,
            note_en=('Zulu kingdom of Shaka (from 1816). Ends with the Anglo-Zulu War (1879): Cetshwayo captured and the kingdom divided '
                     'into 13 chiefdoms. Nominally continued until British annexation (1887): Cetshwayo restored by the British over '
                     'central Zululand (1883), Dinuzulu installed with Boer help (1884)') if ZULU_END == 1879 else
            'Zulu kingdom of Shaka (from 1816); annexed by Britain (1887)',
            note_zh=('沙卡之祖鲁王国（1816年起）。1879年英祖战争而止：塞奇瓦约被俘，王国被分为13个酋长领。名义上延续至英国吞并（1887年）：'
                     '1883年英国使塞奇瓦约复位统治祖鲁兰中部，1884年迪努祖鲁借布尔人之助即位') if ZULU_END == 1879 else '沙卡之祖鲁王国（1816年起）；1887年为英国吞并'),
        'P00987': dict(
            note_en='Voortrekker republic in Natal (October 1839, after the Battle of Blood River); annexed by Britain (1843)',
            note_zh='纳塔尔之布尔迁徙者共和国（1839年10月，血河之战后）；1843年为英国吞并'),
        'P00993': dict(
            note_en=('Ndebele kingdom founded when Mzilikazi broke with Shaka (c. 1823); in the Transvaal until defeated by the Boers '
                     '(1837), then moved across the Limpopo and settled around Bulawayo (1838–1840) — the same state. Ends with the '
                     'First Matabele War (Bulawayo taken November 1893; Lobengula died January 1894)') if MTHWAKAZI != 1840 else
            'Ndebele kingdom in Matabeleland (1840); ends with the First Matabele War (1893–1894)',
            note_zh=('姆济利卡济与沙卡决裂所建恩德贝莱王国（约1823年）；在德兰士瓦至1837年为布尔人所败，后越林波波河定居布拉瓦约一带（1838—1840年）——同一国家。'
                     '第一次马塔贝莱战争而止（1893年11月布拉瓦约陷落；1894年1月洛本古拉卒）') if MTHWAKAZI != 1840 else
            '马塔贝莱兰之恩德贝莱王国（1840年）；第一次马塔贝莱战争（1893—1894年）而止'),
        'P01005': dict(
            note_en='Boer republic of the Zoutpansberg (Schoemansdal), semi-independent of the Transvaal; incorporated into the South '
                    'African Republic after the Transvaal Civil War (1864)',
            note_zh='佐特潘斯贝格布尔共和国（舒曼斯达尔），半独立于德兰士瓦；德兰士瓦内战后于1864年并入南非共和国'),
        'P01010': dict(
            note_en='Recognised by Britain in the Sand River Convention (17 January 1852); constitution and name Zuid-Afrikaansche '
                    'Republiek 1858; Lydenburg, Utrecht (1860) and Zoutpansberg (1864) incorporated. Annexed by Britain (1877)'
            if ZAR_GAP else 'Recognised by Britain in the Sand River Convention (1852); ends with the Treaty of Vereeniging (1902)',
            note_zh='《沙河协定》（1852年1月17日）获英国承认；1858年制宪并定名南非共和国；并入莱登堡、乌得勒支（1860年）与佐特潘斯贝格（1864年）。1877年为英国吞并'
            if ZAR_GAP else '《沙河协定》（1852年）获英国承认；《弗里尼欣和约》（1902年）而止'),
        'P01013': dict(
            note_en='Recognised by the Bloemfontein Convention (23 February 1854). British forces took Bloemfontein and annexed it as '
                    'the Orange River Colony (1900), but President Steyn\'s government fought on until the Treaty of Vereeniging (1902)',
            note_zh='《布隆方丹协定》（1854年2月23日）获承认。1900年英军取布隆方丹并吞并为奥兰治河殖民地，然斯泰恩总统政府坚持至《弗里尼欣和约》（1902年）'),
        'P01044': dict(
            note_en='Boer republic on land granted by Dinuzulu for Boer help (1884), capital Vryheid; merged into the South African '
                    'Republic (1888)',
            note_zh='迪努祖鲁为酬布尔人之助所让土地上建立之布尔共和国（1884年），都弗赖海德；1888年并入南非共和国'),
        'P01058': dict(
            note_en='Self-governing dominion uniting the Cape, Natal, Transvaal and Orange River colonies (31 May 1910); full '
                    'legislative independence by the Statute of Westminster (1931) and the Status of the Union Act (1934). Counted '
                    'from 1910 like the other dominions (Canada 1867, Australia 1901). Ends with the republic (31 May 1961, R1)',
            note_zh='联合开普、纳塔尔、德兰士瓦与奥兰治河殖民地之自治领（1910年5月31日）；经《威斯敏斯特法》（1931年）与《联邦地位法》（1934年）取得完全立法独立。'
                    '与其他自治领同样自1910年计（加拿大1867年、澳大利亚1901年）。1961年5月31日成立共和国而止（R1）'),
    }
    for pid, kw in N.items():
        span(pid, **kw)
    for pid in B3:
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))
    for pid, en, zh in (('P01039', 'Wassoulou Empire', '瓦苏卢帝国'), ('P01016', 'Garanganze', '加兰甘泽'),
                        ('P01019', "Tippu Tip's state", '蒂普·蒂普国'), ('P00993', 'Ndebele Kingdom', '恩德贝莱王国'),
                        ('P00958', 'Massina Empire', '马西纳帝国')):
        d.add_name(pid, 'alternative', en, zh, source=W)
    # relations
    d.add_relation('P00958', 'P01009', 'succeeded_by', start=1862, source=W, note_en='Conquest by Umar Tall', note_zh='乌马尔·塔勒征服')
    d.add_relation('P01012', 'P01000', 'merged_into', start=1857, source=W, note_en='Annexed by Liberia', note_zh='并入利比里亚')
    d.add_relation('P01005', 'P01010', 'merged_into', start=1864, source=W, note_en='Transvaal Civil War', note_zh='德兰士瓦内战')
    d.add_relation('P01044', 'P01010', 'merged_into', start=1888, source=W)
    d.add_relation('P01152', 'P01174', 'succeeded_by', start=1960, source=W, note_en='Realm → republic (R1)', note_zh='王国→共和国（R1）')
    d.add_relation('P01058', 'P01181', 'succeeded_by', start=1961, source=W, note_en='Realm → republic (R1)', note_zh='王国→共和国（R1）')

d.save()
