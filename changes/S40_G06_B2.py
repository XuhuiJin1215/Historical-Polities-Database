"""S40 — Stage 2.9, regional pass G06 West, Central and Southern Africa, batch B2: polities starting 1500–1799 (29).

Senegambia and the western Sudan after Danki (Koya, Great Fulo, Kaabu, Cayor, Jolof, Kaarta, Trarza, Kénédougou, Ségou,
Kong, Futa Jallon, Futa Toro), the Akan and Slave Coast states (Akwamu, Denkyira, Asante, Whydah, Dahomey, Oyo), the
central Sudan and Congo basin (Mandara, Bagirmi, Wadai, Loango, Luba, Kuba, Lunda) and the south (Mbunda, Ndongo, Lozi,
Rozvi). Spans checked against English Wikipedia.
Rules: I1–I5 (+ I4 case note S34), I5 V1 (overlord installs the ruler → the polity ends; Kongo 1859, S39), I2 end notes
(v1.11), R3, §3.3, §3.3a (+ v1.13 gap notes), Rus model for tributaries (S30).
Decisions are switches below (see notes/sessions/2026-11-04-S40-G06-B2.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S40_G06_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S40) -----------------------------------------------------------------------------------------
NOTES = True          # D1: precision, certainty, source and a note on every B2 span; alternative names; relations (D12)
CAYOR = 1882          # D2: 'Cayor-Baol' is the Kingdom of Cayor (Baol was a separate kingdom, in personal union only at
                      #     times): renamed; 1882 = the French drive Lat Dior out and install Amari Ngoné Fall (1883; V1);
                      #     1886 = enwiki (death of Samba Laobe Fall and Lat Dior); 1872 = keep (rename only)
ASANTE_END = 1896     # D3: Asante: 1896 = British occupation of Kumasi, Prempeh I arrested and exiled, protectorate (I2);
                      #     1901 = keep (annexation after the War of the Golden Stool)
OYO_END = 1836        # D4: Oyo: 1836 = fall of Oyo-Ile (keep; Law's "Oyo Empire c. 1600–c. 1836"); Atiba's New Oyo
                      #     (1837–) is a successor state (R3) → Stage 7. 1888 = continue to the British treaty
LUNDA_START = 1665    # D5: Lunda: 1665 = the Mwaant Yav kingship (enwiki "c. 1665", "established 17th century"; earlier
                      #     rulers legendary, S34; 6 rows removed); 1600 = older enwiki infobox; 1500 = keep
NDONGO_END = 1626     # D6: Ndongo: 1626 = the Portuguese install Hari a Kiluanje, then Ngola Hari (V1), Njinga moves to
                      #     Matamba (a separate kingdom, Stage 7); 1671 = fall of Pungo Andongo (enwiki: kingdom ceased);
                      #     1683 = keep
LOZI_GAP = True       # D7: Lozi: gap c. 1840–1864 (Kololo conquest; Sipopa, Mulambwa's grandson, restored the kingship:
                      #     "the Restoration", 23 years, §3.3); the 4 Kololo kings removed (Kololo kingdom → Stage 7)
WADAI_END = 1909      # D8: Wadai: 1909 = French take Abéché and install Adam Asil (V1; enwiki list "Direct French rule"
                      #     after 1912); 1911 = Dud Murra's surrender; 1912 = keep (enwiki infobox)
KUBA_END = 1900       # D9: Kuba: 1900 = Congo Free State conquest (5 kings in 1900); 3 kings added 1885–1900 (enwiki list);
                      #     1884 = keep (enwiki infobox; Wissmann's first visit, no control)
ROZVI_START = 1683    # D10: Rozvi: 1683 = conquest of Butua by Changamire Dombo (enwiki "c. 1683–1866"); 1660 = keep
FUTA_TORO = True      # D11: Futa Toro ends 1859 (French annexation; keep year) with nominal note to 1891; Great Fulo start
                      #     c. 1512 disputed (enwiki "early 16th century"; 1495 and 1526 also given)

d = Data('.', session='S40')
W = 'enwiki'
C, DIS = 'circa', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def drop(pid, names, why):
    for n in names:
        d.delete_ruler(rid(pid, n), source=W, reason=why)


B2 = ['P00764', 'P00769', 'P00790', 'P00795', 'P00796', 'P00797', 'P00806', 'P00809', 'P00815', 'P00822', 'P00829', 'P00833',
      'P00841', 'P00857', 'P00865', 'P00866', 'P00875', 'P00894', 'P00758', 'P00759', 'P00777', 'P00798', 'P00811', 'P00825',
      'P00830', 'P00760', 'P00801', 'P00842', 'P00844']

# ---- D2 Cayor -----------------------------------------------------------------------------------------------------------
if CAYOR:
    d.set_polity('P00795', source=W, name_en='Kingdom of Cayor', name_zh='卡约尔王国')
    d.add_name('P00795', 'alternative', 'Cayor-Baol', '卡约尔-包尔', source=W,
               note_en='Former label: the damels of Cayor were at times also teignes of Baol (Damel-Teigne, personal union)',
               note_zh='旧标签：卡约尔达梅尔有时兼任包尔泰涅（达梅尔-泰涅，君合）')
    if CAYOR != 1872:
        span('P00795', end=CAYOR)
        d.set_ruler(rid('P00795', 'Lat-Dyor Diop', 1868), end=1882, source=W,
                    reason='the French accepted his restoration by 1871; driven out over the Dakar–Saint-Louis railway (1882)',
                    note_en='Restored 1868 (accepted by the French by 1871); driven out by the French in 1882; killed at Dekhelé (1886)',
                    note_zh='1868年复位（1871年前获法国承认）；1882年为法军所逐；1886年战死于德凯莱')

# ---- D3 Asante ----------------------------------------------------------------------------------------------------------
if ASANTE_END != 1901:
    span('P00857', end=ASANTE_END)
    d.set_ruler(rid('P00857', 'Prempeh I'), end=1896, source=W, reason='arrested by the British in January 1896 and exiled',
                note_en='Arrested at Kumasi (20 January 1896) and exiled (Seychelles from 1900); returned 1924, Kumasehene 1926; died 1931',
                note_zh='1896年1月20日于库马西被捕流放（1900年起塞舌尔）；1924年获释，1926年为库马西王；1931年卒')

# ---- D4 Oyo -------------------------------------------------------------------------------------------------------------
if OYO_END != 1836:
    span('P00806', end=OYO_END)

# ---- D5 Lunda -----------------------------------------------------------------------------------------------------------
if LUNDA_START != 1500:
    span('P00758', start=LUNDA_START, start_precision=C, certainty=DIS)
    for r in list(d.rulers('P00758')):
        if int(r['end']) <= LUNDA_START:
            d.delete_ruler(r['ruler_id'], source=W,
                           reason='legendary ruler before the documented kingdom (I4 case note S34; enwiki: traditions before Nawej uncertain)')
        elif int(r['start']) < LUNDA_START:
            d.set_ruler(r['ruler_id'], start=LUNDA_START, start_precision=C, source=W, reason='clipped to the start of the kingdom')

# ---- D6 Ndongo ----------------------------------------------------------------------------------------------------------
if NDONGO_END != 1683:
    span('P00801', end=NDONGO_END, drop_phases=True)
    if NDONGO_END == 1626:
        drop('P00801', ['Hari a Kiluanje', 'Felipe I de Sousa', 'João Hari'],
             'king installed by the Portuguese as their vassal (V1)')
        d.delete_ruler(rid('P00801', 'Njinga Ana de Sousa Mbande', 1657), source=W,
                       reason='Njinga ruled from Matamba (a separate kingdom, not yet in the data); her 1657–1663 row belongs there')
    else:
        for r in list(d.rulers('P00801')):
            if int(r['end']) > NDONGO_END:
                d.set_ruler(r['ruler_id'], end=NDONGO_END, source=W, reason='end of the kingdom (1671)')

# ---- D7 Lozi ------------------------------------------------------------------------------------------------------------
if LOZI_GAP:
    drop('P00842', ['Sebetwane', 'Mamochisane', 'Sekeletu', 'Mbololo'],
         'king of the Kololo, who conquered the Lozi kingdom (c. 1840–1864): a separate polity, not yet in the data')
    d.add_gap('P00842', last_year=1840, resume_year=1864, source=W,
              note_en='After a gap (1840–1864: conquest by the Kololo under Sebetwane), the Lozi revolted and invited Sipopa Lutangu, '
                      'son of Mubukwanu and grandson of Mulambwa, to the kingship ("the Restoration"; same house and title, 23 years, '
                      '§3.3). Capital Lealui from 1878. Lewanika accepted British South Africa Company protection (Lochner Concession, '
                      '1890); ends with the Barotziland–North-Western Rhodesia protectorate (1899, I2). Nominally continued: the Litunga '
                      'remains a traditional ruler in Zambia',
              note_zh='经中断（1840—1864年：为塞贝特瓦内率领之科洛洛人所征服）后，洛齐人起义，迎立穆兰布瓦之孙、穆布夸努之子西波帕·卢坦古为王'
                      '（"复辟"；同王室同王号，23年，§3.3）。1878年起都莱阿卢伊。勒瓦尼卡接受英属南非公司保护（洛赫纳特许，1890年）；'
                      '1899年设巴罗兹兰—西北罗得西亚保护国而止（I2）。名义上延续：利通加至今为赞比亚传统统治者')
    span('P00842', 1, end_precision=C)

# ---- D8 Wadai -----------------------------------------------------------------------------------------------------------
if WADAI_END != 1912:
    span('P00830', end=WADAI_END)
    d.delete_ruler(rid('P00830', 'Acyl'), source=W,
                   reason='Adam Asil, installed by the French after they took Abéché (June 1909; V1); dethroned by them in 1911')
    if WADAI_END == 1911:
        d.set_ruler(rid('P00830', 'Muhammad Doud Mourrah'), end=1911, source=W, reason='surrendered October 1911')

# ---- D9 Kuba ------------------------------------------------------------------------------------------------------------
if KUBA_END != 1884:
    span('P00825', end=KUBA_END, end_precision=C)
    d.set_ruler(rid('P00825', 'Bope Mobinji'), end=1885, end_precision=C, source=W,
                reason='enwiki list: c. 1835 – late 1885/1886', alt_name_en='Mbop Mabiinc máMbúl', alt_name_zh='姆博普·马宾奇·马姆布尔')
    for n, z, s, e, alt, altz, sp, ep in (
            ('Mikope Mobinji', '米科佩·莫宾吉', 1885, 1890, '', '', C, C),
            ('Koto Mboke', '科托·姆博克', 1890, 1896, "Kot áMbweeky II", '科特·阿姆布韦基二世', C, ''),
            ('Mishanga Pelenge', '米尚加·佩伦格', 1896, 1900, 'Misháápe II', '米沙佩二世', '', '')):
        d.add_ruler('P00825', role='monarch', title_id='title.nyim', name_en=n, name_zh=z, start=s, end=e, source=W,
                    reason='nyim of Kuba per the enwiki list', alt_name_en=alt, alt_name_zh=altz, start_precision=sp, end_precision=ep)

# ---- D10 Rozvi ----------------------------------------------------------------------------------------------------------
if ROZVI_START != 1660:
    span('P00844', start=ROZVI_START, start_precision=C)
    d.set_ruler(rid('P00844', 'Changamire Dombo'), start=ROZVI_START, start_precision=C, source=W,
                reason='enwiki: Changamire Dombo c. 1683 – c. 1696; rise in the 1670s/80s')

# ---- D1 notes --------------------------------------------------------------------------------------------------------
if NOTES:
    N = {
        'P00764': dict(start_precision=C, certainty=DIS,
            note_en='Temne kingdom of Koya around the Sierra Leone estuary; early kings traditional. Ceded the Freetown peninsula to the '
                    'Sierra Leone Company (1788/1807); ends with the Sierra Leone Protectorate over the hinterland (1896, I2)',
            note_zh='塞拉利昂河口一带之滕内人科亚王国；早期诸王为传说。将弗里敦半岛割予塞拉利昂公司（1788/1807年）；1896年内陆设塞拉利昂保护国而止（I2）'),
        'P00769': dict(start_precision=C, certainty=DIS,
            note_en='Denianke kingdom of Futa Toro founded by Koli Tenguella (early 16th century: 1495, 1512 and 1526 are given); '
                    'received tribute from Jolof, Waalo and others by 1600. Overthrown by the Torodbe revolution of Sulayman Bal (1776)',
            note_zh='科利·滕圭拉所建富塔托罗德尼安凯王国（16世纪初：有1495、1512、1526年诸说）；1600年前已受沃洛夫、瓦洛等国纳贡。1776年为苏莱曼·巴尔之托罗德革命所推翻'),
        'P00790': dict(start_precision=C, certainty=DIS,
            note_en='Mandinka kingdom, formerly a western province of Mali; independent by tradition from 1537. Ends with the fall of '
                    'Kansala to Futa Jallon (1867)',
            note_zh='曼丁卡王国，原为马里西部行省；据传说1537年独立。1867年坎萨拉为富塔贾隆攻陷而止'),
        'P00795': dict(
            note_en=('Wolof kingdom that broke away from the Jolof Empire at Danki (1549); its damels were at times also teignes of '
                     'Baol (personal union, e.g. Amari Ngoné Sobel, Lat Sukaabe), but Baol remained a separate kingdom (not yet in the '
                     'data). Ends when the French drove out Lat Dior over the Dakar–Saint-Louis railway (1882) and installed Amari '
                     'Ngoné Fall (1883; V1). Nominally continued until 1886 (Samba Laobe Fall killed; Lat Dior killed at Dekhelé)')
            if CAYOR == 1882 else
            ('Wolof kingdom that broke away from the Jolof Empire at Danki (1549); its damels were at times also teignes of Baol. '
             'Ceased to exist as an independent, united state in 1886 (enwiki)') if CAYOR == 1886 else
            'Wolof kingdom that broke away from the Jolof Empire at Danki (1549); at times in personal union with Baol',
            note_zh=('1549年丹基之战脱离沃洛夫帝国之沃洛夫王国；其达梅尔有时兼任包尔泰涅（君合，如阿马里·恩戈内·索贝尔、拉特·苏卡贝），然包尔仍为另一王国（尚未收录）。'
                     '1882年法国因达喀尔—圣路易铁路逐走拉特·迪奥尔，并于1883年立阿马里·恩戈内·法尔而止（V1）。名义上延续至1886年（桑巴·拉奥贝·法尔被杀；拉特·迪奥尔战死于德凯莱）')
            if CAYOR == 1882 else
            '1549年丹基之战脱离沃洛夫帝国之沃洛夫王国；其达梅尔有时兼任包尔泰涅。1886年不复为独立统一国家（英文维基）' if CAYOR == 1886 else
            '1549年丹基之战脱离沃洛夫帝国之沃洛夫王国；有时与包尔君合'),
        'P00796': dict(
            note_en='Rump of the Jolof Empire after Danki (1549), ruled by the Buurba Jolof. Ends with the French occupation (1890; '
                    'Alboury Ndiaye fled east)',
            note_zh='丹基之战（1549年）后沃洛夫帝国之残余，由沃洛夫布尔巴统治。1890年法国占领而止（阿尔布里·恩迪亚耶东逃）'),
        'P00797': dict(start_precision=C,
            note_en='Akan kingdom founded in the 16th century (first ruler c. 1560); dominated the eastern Gold Coast after taking '
                    'Accra (1677–1681) and Christiansborg (1693). Conquered by Akyem (1730)',
            note_zh='16世纪所建阿坎王国（首位君主约1560年）；攻取阿克拉（1677—1681年）与克里斯蒂安堡（1693年）后称霸黄金海岸东部。1730年为阿基姆所灭'),
        'P00806': dict(start_precision=C, certainty=DIS,
            note_en=('Yoruba empire of the Alaafin. Earlier Oyo-Ile (c. 1300–c. 1535) and the exile at Igboho are traditional; the '
                     'span starts with Abipa\'s generation (Oyo-Ile reoccupied c. 1610; Law: "Oyo Empire c. 1600–c. 1836"). Dahomey '
                     'was tributary 1730–1823. Collapsed with the revolt of Ilorin and the abandonment of Oyo-Ile (1835–1836); Atiba\'s '
                     'New Oyo (from 1837) is a successor kingdom (R3), not yet in the data')
            if OYO_END == 1836 else
            'Yoruba empire of the Alaafin; Oyo-Ile abandoned 1836, the Alaafin continued at New Oyo until the British treaty (1888)',
            note_zh=('阿拉芬之约鲁巴帝国。此前之奥约伊莱（约1300—约1535年）与流亡伊格博霍时期为传说；本跨度始于阿比帕一代（约1610年重据奥约伊莱；'
                     '劳："奥约帝国约1600—约1836年"）。达荷美1730—1823年纳贡。伊洛林叛乱、奥约伊莱被弃（1835—1836年）而崩溃；阿提巴之新奥约（1837年起）为继承王国（R3），尚未收录')
            if OYO_END == 1836 else '阿拉芬之约鲁巴帝国；1836年弃奥约伊莱，阿拉芬于新奥约延续至英国条约（1888年）'),
        'P00809': dict(start_precision=C,
            note_en='Kingdom of Whydah (Hueda, capital Savi), founded c. 1580 by tradition; a major slave-trade port. Conquered by '
                    'Dahomey under Agaja (1727)',
            note_zh='维达（胡埃达，都萨维）王国，据传说约1580年建立；奴隶贸易大港。1727年为达荷美阿加贾所灭'),
        'P00815': dict(start_precision=C,
            note_en='Fon kingdom of Abomey (c. 1600, traditional). Tributary to Oyo 1730–1823 with its own succession and army (I5). '
                    'Ends with the French conquest and protectorate (January 1894; Béhanzin surrendered). Nominally continued under '
                    'Agoli-agbo until 1900',
            note_zh='阿波美之丰人王国（约1600年，传统年代）。1730—1823年向奥约纳贡，自有继承与军队（I5）。1894年1月法国征服并设保护国而止（贝汉津投降）。名义上在阿戈利-阿博下延续至1900年'),
        'P00822': dict(start_precision=C,
            note_en='Akan kingdom, dominant in the western Gold Coast in the 17th century. Defeated by the Asante at Feyiase (1701)',
            note_zh='阿坎王国，17世纪称霸黄金海岸西部。1701年费亚瑟之战为阿散蒂所败'),
        'P00829': dict(start_precision=C, certainty=DIS,
            note_en='Bambara kingdom of the Massassi (founded c. 1635 by tradition; capital Nioro from the 1750s). Conquered by Umar '
                    'Tall (1854)',
            note_zh='马萨西氏之班巴拉王国（据传说约1635年建立；1750年代起都尼奥罗）。1854年为乌马尔·塔勒所灭'),
        'P00833': dict(start_precision=C,
            note_en='Moorish emirate of the Trarza on the lower Senegal (c. 1640). Ends with the French protectorate (1902)',
            note_zh='塞内加尔河下游特拉尔扎摩尔人酋长国（约1640年）。1902年成为法国保护国而止'),
        'P00841': dict(start_precision=C, certainty=DIS,
            note_en='Kingdom of the Traoré dynasty (17th century by tradition; rulers known from Daoula Ba Traoré, c. 1840); capital '
                    'Sikasso from 1876. Ends with the French capture of Sikasso (1898)',
            note_zh='特拉奥雷王朝之王国（据传说17世纪；君主自约1840年达乌拉·巴·特拉奥雷起可知）；1876年起都锡卡索。1898年法国攻陷锡卡索而止'),
        'P00857': dict(start_precision=C,
            note_en=('Akan union founded by Osei Tutu with Okomfo Anokye; independent from Denkyira after Feyiase (1701). Ends with '
                     'the British occupation of Kumasi and the exile of Prempeh I (1896, protectorate, I2); annexed after the War of '
                     'the Golden Stool (1901). Nominally continued: the Asantehene was restored in 1935')
            if ASANTE_END == 1896 else
            'Akan union founded by Osei Tutu; independent from Denkyira after Feyiase (1701). Annexed by Britain (1901)',
            note_zh=('奥塞·图图与奥孔福·阿诺基所建阿坎联合体；1701年费亚瑟之战后脱离登基拉独立。1896年英军占领库马西、流放普雷姆佩一世而止（保护国，I2）；'
                     '金凳之战后于1901年被吞并。名义上延续：1935年复立阿散蒂王') if ASANTE_END == 1896 else
            '奥塞·图图所建阿坎联合体；1701年费亚瑟之战后独立。1901年为英国吞并'),
        'P00865': dict(start_precision=C,
            note_en='Dyula state of the Watara (Ouattara) at Kong (c. 1710). Destroyed by Samori Ture (1897–1898)',
            note_zh='孔格之瓦塔拉氏迪尤拉国家（约1710年）。1897—1898年为萨摩里·图雷所毁'),
        'P00866': dict(start_precision=C,
            note_en='Bambara empire founded by Biton (Mamary) Coulibaly (c. 1712); the Ngolosi dynasty from 1766 (internal, a phase). '
                    'Conquered by Umar Tall (1861)',
            note_zh='比通（马马里）·库利巴利所建班巴拉帝国（约1712年）；1766年起恩戈洛西王朝（内部易主，为阶段）。1861年为乌马尔·塔勒所灭'),
        'P00875': dict(start_precision=C,
            note_en='Fula theocracy founded by the jihad of Karamoko Alfa (1725/1727); alternating almamys of the Alfaya and Soriya. '
                    'Ends with the French occupation of Timbo after Porédaka (1896); nominally continued under French rule',
            note_zh='卡拉莫科·阿尔法圣战所建富拉神权国家（1725/1727年）；阿尔法亚与索里亚两系轮任阿尔马米。1896年波雷达卡之战后法军占领廷博而止；名义上在法治下延续'),
        'P00894': dict(
            note_en='Almamyate founded by the Torodbe revolution (1776). Annexed by France (1859; enwiki 1859, older versions 1861); '
                    'nominal almamys until Abdul Bokar Kan (killed 1891)',
            note_zh='托罗德革命所建阿尔马米国（1776年）。1859年为法国吞并（英文维基1859年，旧版1861年）；名义阿尔马米延续至阿卜杜勒·博卡尔·坎（1891年被杀）'),
        'P00758': dict(
            note_en=('Lunda kingdom of the Mwaant Yav, created when the son of Chibinda Ilunga and Lueji took the title (c. 1665, '
                     'enwiki; first well-attested ruler Nawej c. 1695); earlier rulers are legendary (I4 case note S34). Capital '
                     'Musumba. Ends with the Chokwe invasion and the Congo Free State (1887)') if LUNDA_START != 1500 else
            'Lunda kingdom of the Mwaant Yav; early rulers legendary. Ends 1887',
            note_zh=('姆瓦安特·亚夫之隆达王国，奇宾达·伊伦加与卢埃吉之子称此号时建立（约1665年，英文维基；首位确证君主纳韦吉约1695年）；此前诸王属传说（I4案例S34）。'
                     '都穆松巴。1887年乔奎人入侵、刚果自由邦而止') if LUNDA_START != 1500 else '姆瓦安特·亚夫之隆达王国；早期诸王属传说。1887年止'),
        'P00759': dict(start_precision=C, certainty=DIS,
            note_en='Wandala kingdom of Mandara (c. 1500 by tradition; Islamic from the 18th century). Ends with German occupation '
                    '(1902)',
            note_zh='曼达拉之万达拉王国（据传说约1500年；18世纪起伊斯兰化）。1902年德国占领而止'),
        'P00777': dict(start_precision=C,
            note_en='Sultanate of Bagirmi at Massenya (1522, traditional). Tributary at times to Bornu and Wadai, which sacked Massenya '
                    '(1871), keeping its own succession (I5). Ends with the French protectorate (1897)',
            note_zh='马塞尼亚之巴吉尔米苏丹国（1522年，传统年代）。时向博尔努、瓦达伊纳贡（瓦达伊1871年洗劫马塞尼亚），然自有继承（I5）。1897年成为法国保护国而止'),
        'P00798': dict(start_precision=C,
            note_en='Vili kingdom of Loango on the coast north of the Congo (16th century). Ends with the French protectorate (1883)',
            note_zh='刚果河以北沿海之维利人卢安果王国（16世纪）。1883年成为法国保护国而止'),
        'P00811': dict(start_precision=C,
            note_en='Luba kingdom of the mulopwe (c. 1585, traditional). Ends with the division of the royal line and the Congo Free '
                    'State (1889)',
            note_zh='穆洛普韦之卢巴王国（约1585年，传统年代）。1889年王系分裂、刚果自由邦而止'),
        'P00825': dict(start_precision=C,
            note_en=('Kingdom united by Shyaam a-Mbul a Ngoong (c. 1625); kings before the 19th century dated by tradition (an eclipse in '
                     'the reign of Bo Kama Bomanchala). First European visit Wissmann (1884–1885); ends with the Congo Free State '
                     'conquest (1900, five kings in that year). Nominally continued: the nyim remains a traditional ruler')
            if KUBA_END != 1884 else 'Kingdom united by Shyaam a-Mbul a Ngoong (c. 1625); enwiki ends it in 1884',
            note_zh=('沙姆·阿姆布尔·阿恩贡统一之王国（约1625年）；19世纪以前诸王年代出自传说（博·卡马·博曼查拉在位时有日食）。'
                     '1884—1885年维斯曼首访；1900年刚果自由邦征服而止（是年五王更迭）。名义上延续：尼姆至今为传统统治者')
            if KUBA_END != 1884 else '沙姆·阿姆布尔·阿恩贡统一之王国（约1625年）；英文维基止于1884年'),
        'P00830': dict(
            note_en=('Maba sultanate founded when Abd al-Karim overthrew the Tunjur (1635). Ends when the French took Abéché and '
                     'installed Adam Asil (June 1909; V1); Dud Murra fought on until his surrender (October 1911). Reconstituted under '
                     'French suzerainty (1935) as a traditional sultanate') if WADAI_END == 1909 else
            'Maba sultanate founded when Abd al-Karim overthrew the Tunjur (1635); French conquest (1909–1912)',
            note_zh=('阿卜杜勒·卡里姆推翻通朱尔人所建马巴苏丹国（1635年）。1909年6月法国攻取阿贝歇并立阿当·阿西勒而止（V1）；杜德·穆拉抗战至1911年10月投降。'
                     '1935年在法国宗主下重建为传统苏丹国') if WADAI_END == 1909 else '阿卜杜勒·卡里姆推翻通朱尔人所建马巴苏丹国（1635年）；1909—1912年法国征服'),
        'P00760': dict(start_precision=C, certainty=DIS,
            note_en='Mbunda kingdom in south-east Angola (c. 1500 in the enwiki infobox; the text places the settlement in the 17th '
                    'century); rulers known from c. 1870. King Mbandu Lyondthzi Kapova captured by the Portuguese (1914, Kolongongo '
                    'War); conquered 1917',
            note_zh='安哥拉东南之姆本达王国（英文维基信息框约1500年；正文定其定居于17世纪）；君主自约1870年起可知。1914年科隆贡戈战争中国王姆班杜·利翁齐·卡波瓦为葡人所俘；1917年被征服'),
        'P00801': dict(
            note_en=('Kingdom of the ngola, first recorded in the 16th century, independent of Kongo from 1556. Ends when the Portuguese '
                     'installed Hari a Kiluanje and then Ngola Hari (Felipe I) as their vassals (1626; V1); Njinga continued the war '
                     'from Matamba (separate kingdom). Nominally continued under Portuguese-installed kings until the fall of Pungo '
                     'Andongo (1671)') if NDONGO_END == 1626 else
            'Kingdom of the ngola, independent of Kongo from 1556; destroyed with the fall of Pungo Andongo (1671)',
            note_zh=('恩戈拉之王国，16世纪始有记载，1556年脱离刚果独立。1626年葡萄牙立哈里·阿·基卢安杰、继立恩戈拉·哈里（费利佩一世）为附庸而止（V1）；'
                     '恩津加自马坦巴（另一王国）继续抗战。名义上在葡立诸王下延续至蓬戈安东戈陷落（1671年）') if NDONGO_END == 1626 else
            '恩戈拉之王国，1556年脱离刚果独立；1671年蓬戈安东戈陷落而亡'),
        'P00842': dict(start_precision='century', certainty=DIS,
            note_en='Luyana (Lozi) kingdom of the Barotse floodplain, founded in the 17th century (enwiki); kings known from Mulambwa '
                    '(c. 1780). Weakened by succession war after Mulambwa and conquered by the Kololo (c. 1840)',
            note_zh='巴罗策泛滥平原之卢亚纳（洛齐）王国，17世纪建立（英文维基）；君主自穆兰布瓦（约1780年）起可知。穆兰布瓦卒后继承战争削弱国力，约1840年为科洛洛人所征服'),
        'P00844': dict(
            note_en=('Empire of the Changamire, founded when Changamire Dombo conquered Butua (c. 1683); drove the Portuguese from the '
                     'plateau (1693–1695). Broken by the Nguni invasions of the 1830s; ends with the surrender of Tohwechipi (1866)'),
            note_zh=('昌加米雷之帝国，昌加米雷·东博征服布图阿（约1683年）时建立；1693—1695年将葡人逐出高原。1830年代恩古尼人入侵后瓦解；1866年托赫韦奇皮投降而止')),
    }
    for pid, kw in N.items():
        span(pid, **kw)
    for pid in B2:
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))
    for pid, en, zh in (('P00769', 'Denianke Kingdom', '德尼安凯王国'), ('P00857', 'Ashanti Empire', '阿散蒂帝国'),
                        ('P00842', 'Barotseland', '巴罗策兰'), ('P00894', 'Almamyate of Futa Toro', '富塔托罗阿尔马米国'),
                        ('P00830', 'Maba Sultanate', '马巴苏丹国'), ('P00825', 'Kingdom of the Bakuba', '巴库巴王国')):
        d.add_name(pid, 'alternative', en, zh, source=W)
    # D12 relations
    d.add_relation('P00769', 'P00894', 'succeeded_by', start=1776, source=W, note_en='Torodbe revolution', note_zh='托罗德革命')
    d.add_relation('P00822', 'P00857', 'succeeded_by', start=1701, source=W, note_en='Battle of Feyiase', note_zh='费亚瑟之战')
    d.add_relation('P00829', 'P01009', 'succeeded_by', start=1854, source=W, note_en='Conquest by Umar Tall', note_zh='乌马尔·塔勒征服')
    d.add_relation('P00866', 'P01009', 'succeeded_by', start=1861, source=W, note_en='Conquest by Umar Tall', note_zh='乌马尔·塔勒征服')
    d.add_relation('P00815', 'P00806', 'vassal_of', start=1730, end=1823, source=W, note_en='Tribute to Oyo', note_zh='向奥约纳贡')

d.save()
