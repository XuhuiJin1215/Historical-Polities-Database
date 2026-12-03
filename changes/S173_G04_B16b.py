"""S173 — S3-G04-B16b: the Hindu Kush states, c. 1620–1926. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S173-G04-B16b.md. Template: changes/S172_G04_B16a.py. South Asia Rules R1–R7 a (standards v1.49).

Batch (B16 split by Xuhui under W6, 2026-11-16): the S151 tests of Chitral, Hunza and Nagar (C148) and of Swat, Dir and Amb (C190);
the Kalat feudatories Las Bela, Kharan and Makran recorded (C170). No legacy polities.

Switches (recommendation first; see the report):
  D1 Chitral end: 'a' 1891 (the agreement by which the British were to be consulted in all matters of foreign policy and defence: T1)
     | 'b' 1895 (Robertson replaced Amir ul-Mulk by Shuja ul-Mulk during the siege: T2/V1).
  D2 Hunza and Nagar starts: 'a' at the first ruler attested outside the genealogies (Hunza c. 1750, Shah Khusro Khan, whose son
     brought tribute to the Qing at Yarkand in 1761; Nagar 1839, Jaffar Zahid Khan, the first definite date) | 'b' at the first
     names of the enwiki lists (Hunza c. 1680, Salim Khan II; Nagar c. 1660, Fazil Khan).
  D3 Kingdom of Swat (Sayyid Akbar Shah): 'a' 1849–1857 (the elected king's state; it lapsed at his death) | 'b' 1849–1877 (with the
     Akhund's rule to his death, EB 1911: "ruled practically undisputed in Swat").
  D4 Swat State (Miangul house): 'a' added 1915–1926 (own wars until the British recognition of 3 May 1926) | 'b' recorded i2_t1.
  D5 Khanate of Dir: 'a' added 1822–1890 (from Ghazan Khan to Umra Khan's conquest) | 'b' recorded defer.

Run from the repo root:  python changes/S173_G04_B16b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S173_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S173')
DATE = '2026-11-16'
W = 'enwiki'
ZW = 'zhwiki'
SA = 'reg.south_asia'
UK, DOMP, PAKR, QING, AFG, SKE, KLT = 'P00859', 'P01123', 'P01150', 'P00831', 'P00965', 'P00911', 'P01757'
TAG = ('S3-G04-B16b (S173): ', 'S3-G04-B16b（S173）：')
EBH = 'eb1911_hindu_kush'
CHI_E = 1891 if A1 else 1895
HUN_S = 1750 if A2 else 1680
NAG_S = 1839 if A2 else 1660
SWA_E = 1857 if A3 else 1877

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
d.add_source(EBH, 'Encyclopaedia Britannica, 11th ed. (1911), "Chitral", "Gilgit", "Swat", "Dir", "Makran" (read at en.wikisource)', EB + 'Chitral', DATE,
             'Read: Chitral — "for some years before 1895 it had been the object of the policy of the government of India to control the external affairs of Chitral in a direction friendly to British interests", with an agency at Gilgit and a subordinate agency in Chitral (Mastuj); the mehtar murdered and the British garrison besieged (4 March–20 April 1895); "Chitral was restored to British political control as a dependency of Kashmir"; Shuja-ul-Mulk installed in September 1895; Chitral under Chinese domination in the middle of the 18th century; the mehtar assesses his fighting strength at 8000, population about 35,000. Gilgit — the Sikhs entered Gilgit about 1842; Kashmir took over the Gilgit claims (1846); the Dogras driven out by Gaur Rahman (1852) and back in 1860; the Gilgit agency (1889); Hunza, Nagar, Ashkuman, Yasin and Ghizar under the British political agent, acknowledging the suzerainty of Kashmir with an annual tribute but forming no part of its territory. Swat — the Akhund Abdul Ghafur, born 1794, "ruled practically undisputed in Swat for the last 30 years of his life, and died in 1877"; after the Umbeyla campaign (1863) he favoured peace with the British; succeeded by his son Mian Gul. Dir — "an independent state"; the quarrels of the khan of Dir and Umra Khan of Jandol led to the Chitral campaign; in 1895 the khan agreed with the British to keep the road to Chitral open for a subsidy; population about 100,000. Makran — subject to the khan of Kalat under British political supervision.')
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in [
        ('place.chitral', 'Chitral', '吉德拉尔', 'Chitral', '吉德拉尔', '35.84611', '71.78583', 'Q12126543', 'Seat of the mehtars, with the Chitral fort on the Kunar river', '诸梅塔尔之驻地，库纳尔河畔之吉德拉尔堡'),
        ('place.baltit', 'Baltit', '巴勒提特', 'Baltit Fort, Karimabad', '巴勒提特堡（卡里马巴德）', '36.32556', '74.66972', 'Q1247039', 'Seat of the mirs of Hunza (Baltit fort)', '罕萨诸米尔之驻地（巴勒提特堡）'),
        ('place.nagar', 'Nagar', '那格尔', 'Nagarkhas', '那格尔卡斯', '36.2764', '74.72', 'Q301999', 'Seat of the mirs of Nagar', '那格尔诸米尔之驻地'),
        ('place.saidu_sharif', 'Saidu Sharif', '塞杜沙里夫', 'Saidu Sharif', '塞杜沙里夫', '34.75', '72.35722', 'Q378879', 'The Akhund\'s seat, capital of the Miangul rulers of Swat', '阿洪德之驻地，斯瓦特米安古尔诸统治者之都城'),
        ('place.dir', 'Dir', '迪尔', 'Dir, Upper Dir District', '迪尔（上迪尔县）', '35.20667', '71.87667', 'Q654483', 'Seat of the khans of Dir in the upper Panjkora valley', '迪尔诸汗于潘杰戈拉河上游之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='PAK', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
for lid, en, zh, par, iso, glot in [('lang.khowar', 'Khowar', '科瓦尔语', 'lang.indo_aryan', 'khw', 'khow1242'), ('lang.burushaski', 'Burushaski', '布鲁夏斯基语', '', 'bsk', 'buru1296')]:
    d.add_term('languages', id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso, glottocode=glot, source=W)
for eid, en, zh, par, nen, nzh in [
        ('eth.kho', 'Kho', '科人', 'eth.indo_aryan', 'The Khowar-speaking people of the Chitral valley', '吉德拉尔河谷操科瓦尔语之人'),
        ('eth.burusho', 'Burusho', '布鲁绍人', '', 'The Burushaski-speaking people of Hunza and Nagar', '罕萨与那格尔操布鲁夏斯基语之人')]:
    d.add_term('ethnic_groups', id=eid, en=en, zh=zh, parent=par, level='people', note_en=nen, note_zh=nzh, source=W)
for tid, en, zh, nen, nzh in [
        ('title.mehtar', 'Mehtar', '梅塔尔', 'Ruler of Chitral (Khowar mitar)', '吉德拉尔之统治者（科瓦尔语mitar）'),
        ('title.mir', 'Mir', '米尔', 'Ruler of Hunza or Nagar (earlier Thum)', '罕萨或那格尔之统治者（早期称图姆）'),
        ('title.badshah', 'Badshah', '巴德沙', 'King; title of the elected rulers of Swat (1849, 1918)', '王；斯瓦特民选统治者之称号（1849、1918年）'),
        ('title.akhund', 'Akhund', '阿洪德', 'Religious teacher; the Akhund of Swat', '宗教导师；斯瓦特之阿洪德')]:
    if tid == 'title.akhund' and A3:
        continue
    d.add_term('titles', id=tid, en=en, zh=zh, gender='m', source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 1. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B16b (S173): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}

# --- Kingdom of Chitral (C148)
CHT = TIER('A', 'Shah Babur is named as ruler of Chitral in 1620 in the Bahr al-Asrar (a court chronicle of Balkh) and as a tributary of Kashgar in 1641 in the Tarikh-i-Kashgar; the Qing annals record Chitral in the 1760s; the local chronicles (Shahnamah-i-Chitral of Baba Siyar, early 19th century; Nai Tarikh-i-Chitral) are later and their chronology before Mohtarim Shah II (1788) is unreliable (Holzwarth, cited in enwiki).',
          '沙·巴布尔于1620年见于《秘海》（巴尔赫宫廷编年）为吉德拉尔之统治者，1641年见于《喀什噶尔史》为喀什噶尔之纳贡者；清代档案记1760年代之吉德拉尔；本地编年（巴巴·西亚尔之《吉德拉尔列王纪》，19世纪初；《新吉德拉尔史》）较晚，莫赫塔里姆·沙二世（1788年）以前之年代不可靠（霍尔茨瓦特，英文维基所引）。')
CHI_END_EN = ('to the agreement of 1891, by which the British were to be consulted in all matters of foreign policy and defence in return for a doubled subsidy (T1; EB 1911: the government of India sought "to control the external affairs of Chitral" before 1895) (S173 D1 a). Nominal end: 1969 (the war of succession after Aman ul-Mulk\'s death in 1892, the siege of 1895 and the British installation of Shuja ul-Mulk; a princely state under Kashmir\'s suzerainty to 1911, then in direct relations with the British; acceded to Pakistan in 1947 and merged in 1969).'
              if A1 else 'to the siege of Chitral (March–April 1895), when the British agent Robertson replaced Amir ul-Mulk by his twelve-year-old brother Shuja ul-Mulk, installed in September 1895 (T2, V1; EB 1911); the agreement of 1891 on consulting the British in foreign policy and defence read as a limit, since the mehtars kept their wars and successions until the siege (S173 D1 b). Nominal end: 1969 (a princely state under Kashmir\'s suzerainty to 1911, then in direct relations with the British; acceded to Pakistan in 1947 and merged in 1969).')
CHI_END_ZH = ('至1891年协定止：凡外交与防务事宜须与英国商议，以换取加倍之津贴（T1；《大英百科全书》1911年版：1895年前印度政府谋“控制吉德拉尔之对外事务”）（S173 D1 a）。名义终止：1969年（1892年阿曼·乌尔·穆尔克卒后之继承战争，1895年之围与英国所立之舒贾·乌尔·穆尔克；至1911年为克什米尔宗主下之土邦，其后直接与英国往来；1947年加入巴基斯坦，1969年并入）。'
              if A1 else '至吉德拉尔之围（1895年3—4月）止：英国代表罗伯逊废阿米尔·乌尔·穆尔克而立其十二岁之弟舒贾·乌尔·穆尔克，1895年9月就位（T2，V1；《大英百科全书》1911年版）；1891年外交与防务须与英国商议之协定视为限制，因诸梅塔尔至围城前仍自主征战与继承（S173 D1 b）。名义终止：1969年（至1911年为克什米尔宗主下之土邦，其后直接与英国往来；1947年加入巴基斯坦，1969年并入）。')
CHI_PH = [P(1620, 1720, 'The Rais rulers', '拉伊斯诸王', 'From the first attested ruler, Shah Babur (1620): tribute to the khans of Kashgar (1641), the Rais house in Chitral and Yasin, until the Kator ascendancy (c. 1720).',
            '自首位见于记载之统治者沙·巴布尔（1620年）起：向喀什噶尔诸汗纳贡（1641年），拉伊斯家族据吉德拉尔与亚辛，至卡托尔家族崛起（约1720年）止。'),
          P(1720, 1788, 'Kator and Khushwaqt', '卡托尔与胡什瓦克特', 'From the Kator ascendancy (c. 1720): Shah Mahmud Rais\'s return with Kashgari help, the wars of the Kator and Khushwaqt branches and the rapid successions, until Mohtarim Shah II took Chitral (1788).',
            '自卡托尔家族崛起（约1720年）起：沙·马哈茂德·拉伊斯借喀什噶尔之助复位，卡托尔与胡什瓦克特两支之战与频繁更替，至莫赫塔里姆·沙二世取吉德拉尔（1788年）止。'),
          P(1788, 1857, 'Mohtarim Shah II and his sons', '莫赫塔里姆·沙二世及其诸子', 'From Mohtarim Shah II\'s capture of Chitral (1788): the long struggle with the Khushwaqts of Yasin and Mastuj, Shah Afzal II and Mohtarim Shah III, until Aman ul-Mulk (1857).',
            '自莫赫塔里姆·沙二世取吉德拉尔（1788年）起：与亚辛及马斯图杰之胡什瓦克特长期相争，沙·阿夫扎尔二世与莫赫塔里姆·沙三世，至阿曼·乌尔·穆尔克（1857年）止。'),
          P(1857, CHI_E, 'Aman ul-Mulk', '阿曼·乌尔·穆尔克',
            'From Aman ul-Mulk\'s accession (1857): the kingdom from Asmar and Bashgal to Punial, the siege of the Dogra garrison at Gilgit and the treaty with Kashmir (1877), the Lockhart mission (1885–1886) and the British subsidy (1889), ' + ('until the agreement of 1891.' if A1 else 'the agreement of 1891, his death (1892), the war of succession and the siege of Chitral, until Shuja ul-Mulk\'s installation (1895).'),
            '自阿曼·乌尔·穆尔克即位（1857年）起：王国自阿斯马尔与巴什加尔至普尼亚尔，围吉尔吉特多格拉驻军及与克什米尔订约（1877年），洛克哈特使团（1885—1886年）与英国津贴（1889年），' + ('至1891年协定止。' if A1 else '1891年协定，其卒（1892年），继承战争与吉德拉尔之围，至舒贾·乌尔·穆尔克就位（1895年）止。'))]
CHI = ADD('CHI', 'Kingdom of Chitral', '吉德拉尔王国', 'PAK;AFG', W + ';' + EBH, 'Kingdom of Chitral', 'Q11317232', ('Shah Babur', '沙·巴布尔'),
          [SP(1620, CHI_E, W + ';' + EBH,
              'the mountain kingdom of the mehtars in the Kunar (Chitral) valley, counted from its first attested ruler, Shah Babur, named as ruler of Chitral in 1620 (Bahr al-Asrar) and a tributary of the khans of Kashgar from 1641 (tribute is no failure of I5), through the Rais house, the rise of the Kator house and its Khushwaqt branch in Yasin and Mastuj (Kator rule probably established only in the 18th century: Holzwarth), Mohtarim Shah II\'s capture of Chitral (1788) and Aman ul-Mulk\'s kingdom from Asmar to Punial, with tribute from Upper Swat, Upper Dir, Kohistan and Kafiristan, his treaty accepting the suzerainty of Kashmir (1877: tribute and subsidy, an agent; his own wars kept, I5), ' + CHI_END_EN + ' Traditional (nominal) start: 1320 (the Rais house in the Nai Tarikh-i-Chitral; the first seven Rais rulers are probably a later invention). ' + CHT[0],
              '诸梅塔尔于库纳尔（吉德拉尔）河谷之山国，自首位见于记载之统治者沙·巴布尔起计：1620年见于《秘海》为吉德拉尔之统治者，1641年起向喀什噶尔诸汗纳贡（纳贡不违I5）；经拉伊斯家族，卡托尔家族及其于亚辛与马斯图杰之胡什瓦克特支系之兴起（卡托尔之统治或迟至18世纪方确立：霍尔茨瓦特），莫赫塔里姆·沙二世取吉德拉尔（1788年），阿曼·乌尔·穆尔克之王国自阿斯马尔至普尼亚尔，上斯瓦特、上迪尔、科希斯坦与卡菲里斯坦向其纳贡，其与克什米尔之条约承认克什米尔宗主（1877年：纳贡与津贴，设代表；仍自主征战，I5），' + CHI_END_ZH + '传统（名义）起始：1320年（《新吉德拉尔史》所载拉伊斯家族；拉伊斯前七王或为后世附会）。' + CHT[1],
              cert='disputed', sp='circa', ep='')],
          CHI_PH, reason='added (S151 C148 test)')
# --- Hunza (C148)
HUT = TIER('A', 'the Qing records of the tribute brought to Yarkand in July 1761 by the son of Mir Shah Khusro Khan (黑斯娄), and the triennial tribute after it (Pingding Zhungeer fanglüe, Qing shi gao, cited in zhwiki); the Dogra and British records from the 1840s; the mirs\' genealogy before Shah Khusro Khan is tradition (Biddulph 1880).',
          '乾隆二十六年（1761年）七月弥尔沙阿·希斯洛汗（黑斯娄）遣子至叶尔羌入贡及其后三年一贡之清代记载（《平定准噶尔方略》、《清史稿》，中文维基所引）；1840年代起之多格拉与英国记录；沙阿·希斯洛汗以前之诸米尔世系为传说（比达尔夫1880年）。')
HUN_ST_EN = ('counted from Mir Shah Khusro Khan (c. 1750), the first ruler attested outside the genealogy: his son brought tribute to the Qing at Yarkand in 1761 (S173 D2 a)'
             if A2 else 'counted from Salim Khan II (c. 1680), the first name of the enwiki list of mirs (S173 D2 b)')
HUN_ST_ZH = ('自弥尔沙阿·希斯洛汗（约1750年）起计，乃世系以外首位见于记载之统治者：其子于1761年至叶尔羌向清朝入贡（S173 D2 a）'
             if A2 else '自萨利姆汗二世（约1680年）起计，乃英文维基诸米尔列表之首位（S173 D2 b）')
HUN_PH = ([] if A2 else [P(1680, 1750, 'The early mirs', '早期诸米尔', 'From Salim Khan II (c. 1680): the mirs of the list known from tradition (Shah Sultan Khan, Shahbaz Khan, Shahbeg Khan), until Shah Khusro Khan (c. 1750).',
                           '自萨利姆汗二世（约1680年）起：传说所载诸米尔（沙·苏丹汗、沙赫巴兹汗、沙赫贝格汗），至沙阿·希斯洛汗（约1750年）止。')]) + [
          P(1750, 1825, 'Tribute to the Qing', '向清朝纳贡', 'From Shah Khusro Khan (c. 1750): the embassy to Yarkand (1761) and the triennial tribute of gold dust, the raids on the Kirghiz and the caravans, Mirza Khan and Salim Khan III, until Ghazanfur Khan (1825).',
            '自沙阿·希斯洛汗（约1750年）起：遣使叶尔羌（1761年）与三年一贡之砂金，袭掠柯尔克孜与商队，米尔扎汗与萨利姆汗三世，至加赞法尔汗（1825年）止。'),
          P(1825, 1891, 'Between the Qing, Kashmir and the British', '介于清朝、克什米尔与英国之间', 'From Ghazanfur Khan (1825): help to the Qing against the Khojas and the Yarkand jagir (1847), the wars with the Dogras of Gilgit and the tribute to Kashmir (1869), Ghazan Khan I and Safdar Ali Khan, until the Hunza–Nagar campaign (1891).',
            '自加赞法尔汗（1825年）起：助清平和卓之乱而获叶尔羌外产（1847年），与吉尔吉特多格拉之战及向克什米尔纳贡（1869年），加赞汗一世与萨法尔·阿里汗，至罕萨—那格尔战役（1891年）止。')]
HUN = ADD('HUN', 'Hunza', '罕萨', 'PAK;CHN', W + ';' + ZW + ';' + EBH, 'Hunza (princely state)', 'Q14957246', ('Shah Khusro Khan' if A2 else 'Salim Khan II', '沙阿·希斯洛汗' if A2 else '萨利姆汗二世'),
          [SP(HUN_S, 1891, W + ';' + ZW + ';' + EBH,
              'the Burusho kingdom of the mirs of Hunza (Kanjut) at Baltit, ' + HUN_ST_EN + ', through the Qing suzerainty (tribute of gold dust every three years and Qing gifts in return: tribute is no failure of I5), the raids into the Raskam and the Taghdumbash Pamir, Ghazanfur Khan\'s help against the Khoja revolts and his Yarkand jagir (1847), the wars with the Dogras of Gilgit and the tributary relation with Kashmir mediated by the British (1869), the agreement of 1889 on the free passage of the mail, and the visits of Grombchevsky and Younghusband (1888–1889), to the Hunza–Nagar campaign (December 1891), when Safdar Ali Khan fled to China and the British installed his brother Muhammad Nazim Khan as mir (September 1892; T2, V1). Nominal end: 1974 (a princely state in subsidiary alliance with British India and under the suzerainty of Kashmir, still sending tribute to China until 1938; acceded to Pakistan in 1947, abolished in 1974). Traditional (nominal) start: 1200 (the mirs\' tradition of a principality founded about 1200). ' + HUT[0],
              '罕萨（坎巨提）诸米尔于巴勒提特之布鲁绍王国，' + HUN_ST_ZH + '；经清朝之宗主（三年一贡砂金，清廷回赐：纳贡不违I5），袭掠喇斯库穆与塔克敦巴什帕米尔，加赞法尔汗助平和卓之乱而获叶尔羌外产（1847年），与吉尔吉特多格拉之战及英国居间之向克什米尔纳贡（1869年），1889年关于邮路通行之协定，及格罗姆切夫斯基与荣赫鹏之来访（1888—1889年），至罕萨—那格尔战役（1891年12月）止：萨法尔·阿里汗逃往中国，英国立其弟穆罕默德·纳齐姆汗为米尔（1892年9月；T2，V1）。名义终止：1974年（与英属印度结附属同盟并受克什米尔宗主之土邦，至1938年仍向中国纳贡；1947年加入巴基斯坦，1974年被废）。传统（名义）起始：1200年（诸米尔传说其公国约1200年建立）。' + HUT[1],
              cert='disputed', sp='circa', ep='')],
          HUN_PH, reason='added (S151 C148 test)')
d.add_name(HUN, 'alternative', 'Kanjut', '坎巨提', source=W + ';' + ZW, note_en='The name used by the Kanjutis themselves and in Qing records (坎巨提)', note_zh='坎巨提人自称及清代记载所用之名')
# --- Nagar (C148)
NAT = (TIER('A', 'the Dogra and British records of Gilgit from the 1840s (Vans Agnew and Young, 1847; Biddulph 1880; the Hunza–Nagar campaign, 1891); the mirs before 1839 are known only from the genealogy.',
            '1840年代起吉尔吉特之多格拉与英国记录（范斯·阿格纽与扬，1847年；比达尔夫，1880年；罕萨—那格尔战役，1891年）；1839年以前诸米尔仅见于世系。')
       if A2 else TIER('B', 'the mirs from Fazil Khan (c. 1660) to Rahim Khan II are known only from the genealogy, without definite dates before 1839; the Dogra and British records begin in the 1840s, after the midpoint.',
                       '自法齐尔汗（约1660年）至拉希姆汗二世诸米尔仅见于世系，1839年以前无确切年代；多格拉与英国记录始于1840年代，在中点之后。'))
NAG_ST_EN = ('counted from 1839, the accession of Jaffar Zahid Khan and the first definite date of the house (S173 D2 a)' if A2
             else 'counted from Fazil Khan (c. 1660), the first name of the enwiki list of mirs (S173 D2 b)')
NAG_ST_ZH = ('自1839年贾法尔·扎希德汗即位起计，乃该家族之首个确切年代（S173 D2 a）' if A2 else '自法齐尔汗（约1660年）起计，乃英文维基诸米尔列表之首位（S173 D2 b）')
NAG_PH = ([] if A2 else [P(1660, 1839, 'The early mirs', '早期诸米尔', 'Long phase: the mirs of the genealogy from Fazil Khan (c. 1660) to Rahim Khan II, with no dated event before 1839.',
                           '长阶段：自法齐尔汗（约1660年）至拉希姆汗二世之世系诸米尔，1839年以前无纪年事件。')]) + [
          P(1839, 1891, 'Jaffar Zahid Khan', '贾法尔·扎希德汗', 'From Jaffar Zahid Khan\'s accession (1839): the Sikh and Dogra advance to Gilgit, the wars of the Dard states with the Dogras (1852–1860), the tribute to Kashmir, until the Hunza–Nagar campaign (1891).',
            '自贾法尔·扎希德汗即位（1839年）起：锡克与多格拉进抵吉尔吉特，达尔德诸邦与多格拉之战（1852—1860年），向克什米尔纳贡，至罕萨—那格尔战役（1891年）止。')]
NAG = ADD('NAG', 'Nagar', '那格尔', 'PAK', W + ';' + EBH, 'Nagar (princely state)', 'Q372426', ('Jaffar Zahid Khan' if A2 else 'Fazil Khan', '贾法尔·扎希德汗' if A2 else '法齐尔汗'),
          [SP(NAG_S, 1891, W + ';' + EBH,
              'the Burusho kingdom of the Maglot mirs of Nagar across the Hunza river from Hunza, ' + NAG_ST_EN + ', through the Sikh occupation of Gilgit (about 1842) and its transfer to Kashmir (1846), the risings of the Dard states that drove the Dogras from Gilgit (1852–1860), and the annual tribute to Kashmir (no failure of I5: the mirs kept their own wars and succession), to the Hunza–Nagar campaign (December 1891): Nagar was taken, Uzur Khan, the mir\'s son who led the resistance, fled, and the state was placed under the British political agent at Gilgit (T1, T2). Nominal end: 1972 (a princely state under the agent at Gilgit and the suzerainty of Kashmir; acceded to Pakistan in 1947, abolished in 1972). Traditional (nominal) start: 1300 (the principality established in the 14th century). ' + NAT[0],
              '那格尔马格洛特诸米尔隔罕萨河与罕萨相望之布鲁绍王国，' + NAG_ST_ZH + '；经锡克占领吉尔吉特（约1842年）及其移交克什米尔（1846年），达尔德诸邦起事逐多格拉于吉尔吉特之外（1852—1860年），每年向克什米尔纳贡（不违I5：诸米尔仍自主征战与继承），至罕萨—那格尔战役（1891年12月）止：那格尔被攻取，领导抵抗之米尔之子乌祖尔汗出逃，该国置于吉尔吉特英国政治代表之下（T1，T2）。名义终止：1972年（吉尔吉特代表与克什米尔宗主下之土邦；1947年加入巴基斯坦，1972年被废）。传统（名义）起始：1300年（公国建于14世纪）。' + NAT[1],
              cert='disputed' if not A2 else 'probable', sp='circa' if not A2 else '', ep='')],
          NAG_PH, tier='A' if A2 else 'B', reason='added (S151 C148 test)')
# --- Kingdom of Swat under Sayyid Akbar Shah (C190)
SWT = TIER('A', 'the Company\'s Punjab records of the Sitana Sayyids and the "king of Swat" (the expeditions of 1853 and 1857–1858), and the British accounts of the Akhund of Swat (Umbeyla, 1863; EB 1911).',
           '公司旁遮普记录中之锡塔纳赛义德与“斯瓦特王”（1853年与1857—1858年之征伐），及英国关于斯瓦特阿洪德之记述（安贝拉，1863年；《大英百科全书》1911年版）。')
SWA_END_EN = ('to the death of Sayyid Akbar Shah (11 May 1857), after which no king was chosen: the Akhund\'s religious ascendancy over the Yusufzai tribes (to 1877) had no ruler, treasury or army of a state, and his son Mubarak Shah\'s claim did not hold (S173 D3 a).'
              if A3 else 'to the death of the Akhund Abdul Ghafur (1877), who after Akbar Shah\'s death (1857) "ruled practically undisputed in Swat" (EB 1911), led the tribes at Umbeyla (1863) and then kept the peace with the British; his son Mian Gul "never possessed the same influence" (S173 D3 b).')
SWA_END_ZH = ('至赛义德·阿克巴尔·沙卒（1857年5月11日）止，此后未再推举国王：阿洪德对优素福扎伊诸部之宗教威望（至1877年）并无国家之君主、库藏或军队，其子穆巴拉克·沙之主张未能成立（S173 D3 a）。'
              if A3 else '至阿洪德阿卜杜勒·加富尔卒（1877年）止：阿克巴尔·沙卒（1857年）后其“于斯瓦特几无异议地统治”（《大英百科全书》1911年版），于安贝拉率诸部作战（1863年），其后与英国维持和平；其子米安·古尔“从未有同等之影响”（S173 D3 b）。')
SWA_PH = [P(1849, 1857, 'Sayyid Akbar Shah', '赛义德·阿克巴尔·沙', 'Short phase: the whole reign of the elected king, from his election by the Swat jirga (1849) to his death (1857).',
            '短阶段：民选国王之全部在位期，自斯瓦特部落会议推举（1849年）至其卒（1857年）。')]
if not A3:
    SWA_PH.append(P(1857, 1877, 'The Akhund of Swat', '斯瓦特之阿洪德', 'From Akbar Shah\'s death (1857): the Akhund\'s rule, the refuge of the Hindustani mujahidin and the Umbeyla campaign (1863), until his death (1877).',
                    '自阿克巴尔·沙卒（1857年）起：阿洪德之统治，印度斯坦圣战者之庇护与安贝拉之役（1863年），至其卒（1877年）止。'))
SWK = ADD('SWK', 'Kingdom of Swat', '斯瓦特王国', 'PAK', W + ';' + EBH, '', '', ('Sayyid Akbar Shah', '赛义德·阿克巴尔·沙'),
          [SP(1849, SWA_E, W + ';' + EBH,
              'the state of the Yusufzai tribes of Swat under Sayyid Akbar Shah of Sitana, a descendant of Pir Baba and once treasurer of Sayyid Ahmad Barelvi, chosen king (badshah) by the tribes at the Akhund\'s proposal in 1849, after the British annexation of the Punjab, with a treasury, a standing force and Sharia courts (I3: a proclaimed state holding the valley for more than a year), ' + SWA_END_EN + ' The Akhund had been recognised as ruler of Swat by Dost Muhammad Khan during the Afghan campaign against the Sikhs (1835), without a state of his own. ' + SWT[0],
              '斯瓦特优素福扎伊诸部在锡塔纳之赛义德·阿克巴尔·沙治下之国：其为皮尔·巴巴之后裔，曾任赛义德·艾哈迈德·巴雷尔维之司库，英国吞并旁遮普后于1849年经阿洪德提议被诸部推为国王（巴德沙），设库藏、常备武力与教法法庭（I3：宣告之国家据有河谷逾一年），' + SWA_END_ZH + '阿洪德曾于阿富汗抗锡克之役（1835年）获多斯特·穆罕默德汗承认为斯瓦特之统治者，然未自立国家。' + SWT[1],
              cert='disputed', sp='', ep='')],
          SWA_PH, reason='added (S151 C190 test, D3 ' + SW['D3'] + ')')
ADD_IDS = [CHI, HUN, NAG, SWK]
# --- Swat State (C190 test), D4 a
SWS = None
if A4:
    SST = TIER('A', 'the British records of the North-West Frontier (Malakand agency reports; the agreement of 3 May 1926) and the Swat State papers (Sultan-i-Rome 2008).', '西北边境之英国记录（马拉根德特区报告；1926年5月3日协定）与斯瓦特邦文书（苏丹-伊-罗姆，2008年）。')
    SWS = ADD('SWS', 'Swat State', '斯瓦特邦', 'PAK', W, 'Swat (princely state)', 'Q3246260', ('Sayyid Abdul Jabbar Shah', '赛义德·阿卜杜勒·贾巴尔·沙'),
              [SP(1915, 1926, W,
                  'the state of the Yusufzai of Swat founded in April 1915, when the tribal elders chose Sayyid Abdul Jabbar Shah, formerly prime minister of Amb, as ruler (amir-e shariyat) in their war with the Nawab of Dir, and continued by Miangul Abdul Wadud, the Akhund\'s grandson, elected by the jirga in September 1917 (badshah from 1918), who took Buner, the Malakand and parts of Dir, conquered Swat Kohistan (1922–1923) and the Kohistanis of Besham and Kormung (1926) by his own wars outside the British administrative border (I1), to the agreement of 3 May 1926, by which the British recognised him as Wali of Swat with an allowance, delimited his sphere and conducted all dealings with the tribes of Upper Swat through him, on condition that the state would not act against the British Government (T1). Nominal end: 1969 (a princely state under the Malakand agency; acceded to Pakistan on 3 November 1947 and merged in 1969). ' + SST[0],
                  '斯瓦特优素福扎伊人之国：1915年4月部落长老于与迪尔纳瓦卜交战之际推前安布首相赛义德·阿卜杜勒·贾巴尔·沙为统治者（教法埃米尔），1917年9月部落会议改推阿洪德之孙米安古尔·阿卜杜勒·瓦杜德（1918年起称巴德沙），其于英国行政边界外自主征战，取布内尔、马拉根德与迪尔部分地区，征服斯瓦特科希斯坦（1922—1923年）及贝沙姆与科尔蒙之科希斯坦人（1926年）（I1），至1926年5月3日协定止：英国承认其为斯瓦特瓦利并给津贴，划定其势力范围，上斯瓦特诸部之一切交涉经由瓦利，以该邦不与英国政府为敌为条件（T1）。名义终止：1969年（马拉根德特区下之土邦；1947年11月3日加入巴基斯坦，1969年并入）。' + SST[1],
                  cert='disputed', sp='exact', ep='exact')],
              [P(1915, 1926, 'Abdul Jabbar Shah and Miangul Abdul Wadud', '阿卜杜勒·贾巴尔·沙与米安古尔·阿卜杜勒·瓦杜德', 'From the choice of Abdul Jabbar Shah (1915): the war with Dir, the election of Miangul Abdul Wadud (1917), the conquest of Buner and Kohistan, until the British recognition (1926).',
                 '自推举阿卜杜勒·贾巴尔·沙（1915年）起：与迪尔之战，推举米安古尔·阿卜杜勒·瓦杜德（1917年），征服布内尔与科希斯坦，至英国承认（1926年）止。')],
              reason='added (S151 C190 test, D4 a)')
    ADD_IDS.append(SWS)
# --- Khanate of Dir (C190 test), D5 a
DIR = None
if A5:
    DRT = TIER('B', 'the khans before 1890 are known from the genealogy and later gazetteers (McMahon and Ramsay 1897; General Staff of India 1901); the first contemporary record found is Ghazan Khan\'s contingent at Umbeyla in 1863, borderline (within 25 years of the midpoint, 1856) and decided by the list before it, which is tradition.',
              '1890年以前诸汗见于世系与较晚之地方志（麦克马洪与拉姆齐1897年；印度总参谋部1901年）；所见最早同时代记载为1863年加赞汗之部众参与安贝拉之役，属边界情形（距中点1856年25年以内），以其前之列表为传说而定。')
    DIR = ADD('DIR', 'Khanate of Dir', '迪尔汗国', 'PAK', W + ';' + EBH, 'Dir (princely state)', 'Q3243592', ('Ghazan Khan', '加赞汗'),
              [SP(1822, 1890, W + ';' + EBH,
                  'the khanate of the Akhund Khel of the Painda Khel Yusufzai in the upper Panjkora valley, counted from the accession of Ghazan Khan (1822), the first khan attested outside the genealogy, who rebuilt the army and recovered the lands lost by his predecessors, with tribute from Panjkora Kohistan and wars with Chitral, Bajaur, Swat and Jandol on its own account (EB 1911: "an independent state"), through Rahmatullah Khan and the advance of Umra Khan of Jandol, who held more than half of Dir by 1884, to Umra Khan\'s conquest of Dir and the exile of Muhammad Sharif Khan (1890). Nominal end: 1969 (Sharif Khan restored by the British after the Chitral campaign with a subsidy for keeping the road open (1895) and made Nawab (1897); acceded to Pakistan in 1948 and merged in 1969). Traditional (nominal) start: 1626 (Akhund Ilyas Baba; the reigns of the list before 1822, one of 76 years, are genealogy). ' + DRT[0],
                  '潘达·赫尔优素福扎伊之阿洪德·赫尔于潘杰戈拉河谷上游之汗国，自加赞汗即位（1822年）起计，乃世系以外首位见于记载之汗：其重整军队，收复前任所失之地，潘杰戈拉科希斯坦向其纳贡，自主与吉德拉尔、巴焦尔、斯瓦特及詹多尔交战（《大英百科全书》1911年版：“独立之国”）；经拉赫马图拉汗及詹多尔之乌姆拉汗之进逼（至1884年据迪尔过半），至乌姆拉汗征服迪尔、穆罕默德·谢里夫汗流亡（1890年）止。名义终止：1969年（吉德拉尔之役后谢里夫汗由英国扶回，受津贴以保通道（1895年），封纳瓦卜（1897年）；1948年加入巴基斯坦，1969年并入）。传统（名义）起始：1626年（阿洪德·伊利亚斯·巴巴；1822年以前列表诸王之在位期，有长达76年者，属世系）。' + DRT[1],
                  cert='disputed', sp='', ep='')],
              [P(1822, 1868, 'Ghazan Khan', '加赞汗', 'From Ghazan Khan\'s accession (1822): the army rebuilt, the lost lands recovered, the contingent at Umbeyla (1863), until his death (1868).',
                 '自加赞汗即位（1822年）起：重整军队，收复失地，部众参与安贝拉之役（1863年），至其卒（1868年）止。'),
               P(1868, 1890, 'Rahmatullah Khan and Sharif Khan', '拉赫马图拉汗与谢里夫汗', 'From Ghazan Khan\'s death (1868): Rahmatullah Khan, the wars with Umra Khan of Jandol, Muhammad Sharif Khan, until Umra Khan took Dir (1890).',
                 '自加赞汗卒（1868年）起：拉赫马图拉汗，与詹多尔之乌姆拉汗之战，穆罕默德·谢里夫汗，至乌姆拉汗取迪尔（1890年）止。')],
              tier='B', reason='added (S151 C190 test, D5 a)')
    ADD_IDS.append(DIR)
BATCH = ADD_IDS

# ------------------------------------------------------------------ 2. measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
MTN = g('D', 'Subsistence farming and herding in high valleys; slave and caravan trade.', '高山河谷之自给农牧；奴隶与商队贸易。')
SOC_C = g('C', 'Ordinary for the time: tribal and caste strata, recurrent dearth.', '同时代一般水平：部落与等级分层，时有饥荒。')
SOC_D = g('D', 'Slave raiding and sale of captives; harsh mountain subsistence.', '掠奴贩卖俘虏；高山生计艰苦。')
T_MTN = g('C', 'Matchlocks, swords and mountain forts.', '火绳枪、刀剑与山堡。')
T_RIF = g('C', 'Breech-loading rifles in small numbers; forts.', '少量后装步枪；堡垒。')
CUL_D = g('D', 'Mainly oral culture; little written record.', '以口述文化为主；书面记载甚少。')
def M(a, y, asrc, nen, nzh, p, dens=None, amethod='estimate', acert='disputed', pmethod='estimate', psrc=W, pcert='disputed', pnote=None):
    pe = pnote or ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).'.format(d=dens),
                   '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。'.format(d=dens))
    return (a, y, amethod, asrc, acert, p, y, pmethod, psrc, pcert, 'Area: ' + nen + ' ' + pe[0], '面积：' + nzh + pe[1])
def EST(a, y, en, zh, p, src=W):
    return M(a, y, src, f'estimate for {en} (order of magnitude).', f'据{zh}估计（数量级）。', p, dens=round(p * 1000 / a, 1))
ADDSPEC = {}
CHI_G = g('C', 'Mehtar ruling through appointed officials and a daily durbar of notables.', '梅塔尔经委任官员及每日之贵人议事会统治。')
ADDSPEC[CHI] = [
    (EST(10, 1641, 'the Chitral valley under the Rais rulers', '拉伊斯诸王治下之吉德拉尔河谷', 0.03),
     CC(MTN, LIM, CUL_D, T_MTN, g('C', 'Small mountain kingship paying tribute to Kashgar.', '向喀什噶尔纳贡之小型山地王权。'), SOC_D)),
    (EST(11, 1750, 'Chitral with Mastuj, contested by the Kator and Khushwaqt branches', '吉德拉尔兼马斯图杰，卡托尔与胡什瓦克特两支相争', 0.035),
     CC(MTN, g('D', 'Dynastic wars; the throne lost to Kashgari-backed claimants.', '王族内战；王位为喀什噶尔支持之争位者所夺。'), CUL_D, T_MTN,
        g('D', 'Rapid successions and fratricide.', '更替频繁，兄弟相残。'), SOC_D)),
    (EST(14, 1830, 'Chitral after Mohtarim Shah II\'s conquest', '莫赫塔里姆·沙二世征服后之吉德拉尔', 0.045),
     CC(MTN, ORD, g('C', 'Court chronicle (Shahnamah-i-Chitral); Persian and Khowar letters.', '宫廷编年（《吉德拉尔列王纪》）；波斯语与科瓦尔语文书。'), T_MTN, CHI_G, SOC_D)),
    (EST(25 if A1 else 24, 1880, 'Aman ul-Mulk\'s kingdom from Asmar to Punial (EB 1911: somewhat larger than Wales)', '阿曼·乌尔·穆尔克自阿斯马尔至普尼亚尔之王国（《大英百科全书》1911年版：略大于威尔士）', 0.06 if A1 else 0.065, src=W + ';' + EBH),
     CC(MTN, g('C', 'Besieged Gilgit and held Punial; tribute from Kafiristan and Upper Swat.', '围吉尔吉特，据普尼亚尔；卡菲里斯坦与上斯瓦特纳贡。'), ORD, T_RIF, CHI_G, SOC_D))]
HUN_G = g('C', 'Mir with a wazir and village headmen; tribute to the Qing.', '米尔与维齐尔及村长；向清朝纳贡。')
ADDSPEC[HUN] = ([] if A2 else [(EST(7, 1720, 'the Hunza valley under the early mirs', '早期诸米尔治下之罕萨河谷', 0.006),
                                CC(MTN, LIM, CUL_D, T_MTN, LIM, SOC_D))]) + [
    (EST(8, 1790, 'the Hunza valley with the Raskam and Taghdumbash grazing grounds', '罕萨河谷兼喇斯库穆与塔克敦巴什牧地', 0.008),
     CC(MTN, g('C', 'Raids on the Kirghiz and the Yarkand caravans.', '袭掠柯尔克孜与叶尔羌商队。'), CUL_D, T_MTN, HUN_G, SOC_D)),
    (EST(10, 1870, 'Hunza (1941: 10,000 km², 15,341 people)', '罕萨（1941年：1万平方公里，15,341人）', 0.011),
     CC(MTN, g('C', 'Defeated Dogra expeditions; held Chalt until 1891.', '击败多格拉之征伐；据查尔特至1891年。'), CUL_D, T_MTN, HUN_G, SOC_D))]
NAG_G = g('C', 'Mir with a wazir and village headmen; tribute to Kashmir.', '米尔与维齐尔及村长；向克什米尔纳贡。')
ADDSPEC[NAG] = ([] if A2 else [(EST(3.5, 1750, 'the Nagar valley under the early mirs', '早期诸米尔治下之那格尔河谷', 0.009),
                                CC(MTN, LIM, CUL_D, T_MTN, LIM, SOC_D))]) + [
    (EST(4, 1865, 'Nagar (1941: 4,100 km², 14,874 people)', '那格尔（1941年：4,100平方公里，14,874人）', 0.012),
     CC(MTN, g('C', 'Joined the Dard risings against the Dogras; fought the British in 1891.', '参与达尔德诸邦反多格拉之起事；1891年与英军交战。'), CUL_D, T_MTN, NAG_G, SOC_D))]
SWK_G = g('C', 'Elected king with a treasury, a small standing force and qazis.', '民选国王，设库藏、小规模常备军与卡迪。')
ADDSPEC[SWK] = [(EST(5.2, 1853, 'the Swat valley above the Malakand', '马拉根德以上之斯瓦特河谷', 0.2),
                 CC(ORD, g('C', 'Raised lashkars against the British frontier posts.', '组织部落兵攻英国边防据点。'), CUL_D, T_MTN, SWK_G, SOC_C))]
if not A3:
    ADDSPEC[SWK].append((EST(5.5, 1863, 'the Swat valley with the Akhund\'s influence in Buner', '斯瓦特河谷兼阿洪德于布内尔之影响', 0.22),
                         CC(ORD, g('B', 'Led the tribes that held the British at Umbeyla (1863).', '率诸部于安贝拉阻击英军（1863年）。'), g('C', 'The Akhund\'s shrine and teaching at Saidu.', '阿洪德于塞杜之圣祠与讲学。'), T_MTN,
                            g('D', 'No standing government: the Akhund\'s religious authority and tribal jirgas.', '无常设政府：阿洪德之宗教权威与部落会议。'), SOC_C)))
if SWS:
    ADDSPEC[SWS] = [(EST(8.2, 1924, 'Swat with Buner and Kohistan (enwiki: 8,250 km² for the later state)', '斯瓦特兼布内尔与科希斯坦（英文维基：后来之邦8,250平方公里）', 0.35),
                     CC(ORD, g('C', 'Conquered Buner, Swat Kohistan and the Kohistanis of Besham.', '征服布内尔、斯瓦特科希斯坦与贝沙姆之科希斯坦人。'), ORD, T_RIF,
                        g('B', 'A ruler with a standing army, forts, qazis and appointed hakims.', '统治者拥常备军、堡垒、卡迪与委任之哈基姆。'), SOC_C))]
if DIR:
    DIR_G = g('C', 'Khan ruling with a standing army over Yusufzai clans and tributaries.', '汗以常备军统治优素福扎伊诸氏族与纳贡者。')
    ADDSPEC[DIR] = [(EST(4.2, 1845, 'the upper Panjkora valley with Panjkora Kohistan', '潘杰戈拉河谷上游兼潘杰戈拉科希斯坦', 0.07),
                     CC(ORD, g('C', 'Recovered the lost lands; tribute from Panjkora Kohistan.', '收复失地；潘杰戈拉科希斯坦纳贡。'), CUL_D, T_MTN, DIR_G, SOC_C)),
                    (EST(4.5, 1878, 'Dir before Umra Khan\'s conquest (EB 1911: about 100,000 people later)', '乌姆拉汗征服以前之迪尔（《大英百科全书》1911年版：后约10万人）', 0.08, src=W + ';' + EBH),
                     CC(ORD, g('D', 'Lost more than half of Dir to Umra Khan of Jandol.', '迪尔过半失于詹多尔之乌姆拉汗。'), CUL_D, T_MTN, DIR_G, SOC_C))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[0] for x in lst] for pid, lst in ADDSPEC.items()}
RATE = {pid: [x[1] for x in lst] for pid, lst in ADDSPEC.items()}
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e, (sid, v[1])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)

# ------------------------------------------------------------------ 3. RULERS (enwiki lists checked row by row; zhwiki for Hunza; EB 1911)
def R(pid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基')):
    return d.add_ruler(pid, source=src, name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
                       start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else 'unknown', is_acting='false',
                       alt_name_en='', alt_name_zh='', note_en=lst[0] + (f': {x_en}' if x_en else ''), note_zh=lst[1] + (f'：{x_zh}' if x_zh else ''))
MEH, MIR, KHAN = 'title.mehtar', 'title.mir', 'title.khan'
# --- Chitral (enwiki "Kingdom of Chitral": list of Kator rulers and text, with Holzwarth's reconstruction)
LC = ('enwiki "Kingdom of Chitral" (list of rulers and text)', '英文维基“吉德拉尔王国”（统治者列表与正文）')
R(CHI, 'Shah Babur', '沙·巴布尔', 1620, 1641, MEH, sp='floruit', ep='floruit', cert='disputed', lst=LC, x_en='named as ruler of Chitral in 1620 (Bahr al-Asrar) and a tributary of Kashgar in 1641 (Tarikh-i-Kashgar), after Holzwarth; not in the Kator list', x_zh='据霍尔茨瓦特：1620年见于《秘海》为吉德拉尔之统治者，1641年见于《喀什噶尔史》为喀什噶尔之纳贡者；不见于卡托尔列表')
R(CHI, 'Shah Mahmud Rais', '沙·马哈茂德·拉伊斯', 1713, 1720, MEH, sp='floruit', ep='floruit', cert='disputed', lst=LC, x_en='son of Shah Nasir; regained the throne from the Kators with an army from Kashgar and Yarkand; dated 1713–1720 by Holzwarth (the Nai Tarikh-i-Chitral: 1630)', x_zh='沙·纳西尔之子；借喀什噶尔与叶尔羌之军自卡托尔复位；霍尔茨瓦特定为1713—1720年（《新吉德拉尔史》：1630年）')
for en, zh, s, e, xe, xz in [('Shah Afzal I', '沙·阿夫扎尔一世', 1724, 1754, 'list date of accession; historicity and dates before 1788 disputed', '列表之即位年；1788年以前之真实性与年代有争议'),
                             ('Shah Fazil', '沙·法齐尔', 1754, 1757, 'list date of accession', '列表之即位年'),
                             ('Shah Nawaz Khan', '沙·纳瓦兹汗', 1757, 1761, 'list date of accession', '列表之即位年'),
                             ('Shah Khairullah', '沙·海鲁拉', 1761, 1788, 'list date of accession; the text has Farmurz Shah Khushwaqt enthroned in 1775', '列表之即位年；正文称法尔穆尔兹·沙·胡什瓦克特于1775年即位')]:
    R(CHI, en, zh, s, e, MEH, cert='disputed', sp='circa', ep='circa', lst=LC, x_en=xe, x_zh=xz)
R(CHI, 'Mohtarim Shah II Kator', '莫赫塔里姆·沙二世·卡托尔', 1788, 1838, MEH, lst=LC, x_en='took Chitral in 1788 (or 1778); supreme over the Khushwaqts in 1833; died 1838', x_zh='1788年（或1778年）取吉德拉尔；1833年胜胡什瓦克特而独尊；1838年卒')
R(CHI, 'Shah Afzal II', '沙·阿夫扎尔二世', 1838, 1853, MEH, lst=LC, x_en='fifth son of Mohtarim Shah II; died 1853 (the list has his successor from 1854)', x_zh='莫赫塔里姆·沙二世第五子；1853年卒（列表作其继任者1854年即位）')
R(CHI, 'Mohtarim Shah III', '莫赫塔里姆·沙三世', 1853, 1857, MEH, lst=LC, x_en='the list has 1854–1856', x_zh='列表作1854—1856年')
R(CHI, 'Aman ul-Mulk', '阿曼·乌尔·穆尔克', 1857, CHI_E if A1 else 1892, MEH, lst=LC, src=W + ';' + EBH, x_en=('reigned to his death in 1892; the list has 1856' if A1 else 'died 1892; the list has 1856'), x_zh=('在位至1892年卒；列表作1856年' if A1 else '1892年卒；列表作1856年'))
if not A1:
    R(CHI, 'Afzal ul-Mulk', '阿夫扎尔·乌尔·穆尔克', 1892, 1892, MEH, lst=LC, x_en='seized the throne and killed several brothers; killed by Sher Afzal', x_zh='夺位并杀数兄弟；为谢尔·阿夫扎尔所杀')
    R(CHI, 'Sher Afzal', '谢尔·阿夫扎尔', 1892, 1892, MEH, cert='disputed', lst=LC, x_en='held Chitral for under a month, then fled to Afghanistan', x_zh='据吉德拉尔不足一月，旋逃往阿富汗')
    R(CHI, 'Nizam ul-Mulk', '尼扎姆·乌尔·穆尔克', 1892, 1895, MEH, lst=LC, x_en='took the throne with British support (December 1892); murdered on the orders of Amir ul-Mulk (January 1895)', x_zh='得英国支持即位（1892年12月）；为阿米尔·乌尔·穆尔克所令杀害（1895年1月）')
    R(CHI, 'Amir ul-Mulk', '阿米尔·乌尔·穆尔克', 1895, 1895, MEH, lst=LC, src=W + ';' + EBH, x_en='replaced by Robertson with Shuja ul-Mulk (1895)', x_zh='为罗伯逊所废，改立舒贾·乌尔·穆尔克（1895年）')
# --- Hunza (enwiki "Hunza (princely state)", mirs; zhwiki 坎巨提 for the Qing names)
LH = ('enwiki "Hunza (princely state)" (mirs of Hunza)', '英文维基“罕萨（土邦）”（罕萨诸米尔）')
if not A2:
    for en, zh, s, e in [('Salim Khan II', '萨利姆汗二世', 1680, 1697), ('Shah Sultan Khan', '沙·苏丹汗', 1697, 1710), ('Shahbaz Khan', '沙赫巴兹汗', 1710, 1735), ('Shahbeg Khan', '沙赫贝格汗', 1735, 1750)]:
        R(HUN, en, zh, s, e, MIR, sp='circa', ep='circa', cert='disputed', lst=LH, x_en='list dates (tradition)', x_zh='列表年代（传说）')
R(HUN, 'Shah Khusro Khan', '沙阿·希斯洛汗', 1750, 1790, MIR, sp='circa', cert='disputed', lst=LH, src=W + ';' + ZW, x_en='黑斯娄 of the Qing records: sent his son with tribute to Yarkand in July 1761 (zhwiki)', x_zh='清代记载之“黑斯娄”：1761年7月遣子至叶尔羌入贡（中文维基）')
R(HUN, 'Mirza Khan', '米尔扎汗', 1790, 1804, MIR, cert='disputed', lst=LH, x_en='the list has 1790–1804 and his successor from 1803', x_zh='列表作1790—1804年，而继任者自1803年')
R(HUN, 'Salim Khan III', '萨利姆汗三世', 1804, 1825, MIR, cert='disputed', lst=LH, x_en='the list has 1803–1825', x_zh='列表作1803—1825年')
R(HUN, 'Ghazanfur Khan', '加赞法尔汗', 1825, 1863, MIR, lst=LH, src=W + ';' + ZW, x_en='夏孜牌尔 of the Qing records: helped the Qing against the Khojas and received a jagir at Yarkand (1847)', x_zh='清代记载之“夏孜牌尔”：助清平七和卓之乱，获叶尔羌外产（1847年）')
R(HUN, 'Mohammad Ghazan Khan I', '穆罕默德·加赞汗一世', 1863, 1886, MIR, lst=LH, src=W + ';' + ZW, x_en='俄则项 of the Qing records, who resumed the tribute after the Qing reconquest of Xinjiang', x_zh='清代记载之“俄则项”，清朝收复新疆后循例贡金')
R(HUN, 'Safdar Ali Khan', '萨法尔·阿里汗', 1886, 1891, MIR, lst=LH, src=W + ';' + ZW + ';' + EBH, x_en='赛必德艾里罕; fled to China after the British invasion (December 1891)', x_zh='赛必德艾里罕；英军入侵后逃往中国（1891年12月）')
# --- Nagar (enwiki "Nagar (princely state)", mirs)
LN = ('enwiki "Nagar (princely state)" (mirs of Nagar)', '英文维基“那格尔（土邦）”（那格尔诸米尔）')
if not A2:
    for en, zh, s, e in [('Fazil Khan', '法齐尔汗', 1660, 1700), ('Daud Khan', '达乌德汗', 1700, 1750), ('Ali Dad Khan', '阿里·达德汗', 1750, 1758), ('Hari Tham Khan', '哈里·塔姆汗', 1758, 1761),
                         ('Ali Dad Khan', '阿里·达德汗', 1761, 1770), ('Kamal Khan', '卡迈勒汗', 1770, 1780), ('Rahim Khan I', '拉希姆汗一世', 1780, 1800), ('Rahim Khan II', '拉希姆汗二世', 1800, 1839)]:
        R(NAG, en, zh, s, e, MIR, sp='circa', ep='circa' if e != 1839 else 'exact', cert='disputed', lst=LN, x_en='list dates; no definite dates before 1839', x_zh='列表年代；1839年以前无确切年代')
R(NAG, 'Jaffar Zahid Khan', '贾法尔·扎希德汗', 1839, 1891, MIR, lst=LN, src=W + ';' + EBH, x_en='also Zafar Khan; submitted in 1891 while his son Uzur Khan led the resistance; restored 1892–1904 under the British', x_zh='又称扎法尔汗；1891年投降，其子乌祖尔汗领导抵抗；1892—1904年在英国治下复位')
# --- Kingdom of Swat (enwiki "Swat (princely state)" history and earlier list; "Saidu Baba"; EB 1911 "Swat")
LS = ('enwiki "Swat (princely state)" and "Saidu Baba"', '英文维基“斯瓦特（土邦）”与“赛杜·巴巴”')
R(SWK, 'Sayyid Akbar Shah', '赛义德·阿克巴尔·沙', 1849, 1857, 'title.badshah', lst=LS, x_en='elected king of Swat in 1849; died 11 May 1857', x_zh='1849年被推为斯瓦特国王；1857年5月11日卒')
if not A3:
    R(SWK, 'Abdul Ghafur', '阿卜杜勒·加富尔', 1857, 1877, 'title.akhund', 'effective_ruler', lst=LS, src=W + ';' + EBH, x_en='the Akhund of Swat (Saidu Baba); enwiki has his death in 1876, EB 1911 in 1877', x_zh='斯瓦特之阿洪德（赛杜·巴巴）；英文维基作1876年卒，《大英百科全书》1911年版作1877年')
if SWS:
    LSS = ('enwiki "Swat (princely state)" (rulers) and "Wadud of Swat"', '英文维基“斯瓦特（土邦）”（统治者）与“斯瓦特之瓦杜德”')
    R(SWS, 'Sayyid Abdul Jabbar Shah', '赛义德·阿卜杜勒·贾巴尔·沙', 1915, 1917, 'title.amir', lst=LSS, x_en='chosen by the tribal elders (April 1915); deposed (September 1917)', x_zh='由部落长老推举（1915年4月）；被废（1917年9月）')
    R(SWS, 'Miangul Abdul Wadud', '米安古尔·阿卜杜勒·瓦杜德', 1917, 1926, 'title.badshah', lst=LSS, x_en='elected by the jirga (September 1917; "Wadud of Swat": November 1918); Badshah from 1918, recognised as Wali on 3 May 1926', x_zh='由部落会议推举（1917年9月；“斯瓦特之瓦杜德”作1918年11月）；1918年起称巴德沙，1926年5月3日获承认为瓦利')
if DIR:
    LD = ('enwiki "Dir (princely state)" (list of rulers)', '英文维基“迪尔（土邦）”（统治者列表）')
    R(DIR, 'Ghazan Khan', '加赞汗', 1822, 1868, KHAN, lst=LD, x_en='his contingent at Umbeyla (1863) in the contemporary accounts', x_zh='其部众参与安贝拉之役（1863年）见于同时代记述')
    R(DIR, 'Ghasan Khan', '加桑汗', 1868, 1870, KHAN, cert='disputed', lst=LD, x_en='a two-year reign in the list, not in the other accounts read', x_zh='列表载在位两年，所读其他记述未见')
    R(DIR, 'Rahmatullah Khan', '拉赫马图拉汗', 1870, 1884, KHAN, lst=LD)
    R(DIR, 'Muhammad Sharif Khan', '穆罕默德·谢里夫汗', 1884, 1890, KHAN, lst=LD, src=W + ';' + EBH, x_en='succeeded on his father\'s death (1884; the list has 1886); driven out by Umra Khan (1890)', x_zh='其父卒而继位（1884年；列表作1886年）；为乌姆拉汗所逐（1890年）')

# ------------------------------------------------------------------ 4. attributes (§7)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS = 'gov.mon.absolute'
SUN, SHI, ISM = 'rel.sunni_islam', 'rel.shia_islam', 'rel.ismaili_islam'
def basic(pid, govs, seats, rels, langs, eths):
    s0, e0 = span_all(pid)
    for i, (val, a, b, nen, nzh) in enumerate(govs):
        att(pid, 'government_type', val, '', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh)
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            role = x[6] if len(x) > 6 else {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
basic(CHI, [(ABS, None, None, 'Hereditary mehtar without a law of succession; durbar of notables', '世袭梅塔尔，无继承法；贵人议事会')], [('place.chitral', None, None, 'Chitral (the fort)', '吉德拉尔（堡）')],
      [(SUN, None, None, 'Sunni rulers; Ismaili communities in the upper valleys', '逊尼派统治者；上游河谷有伊斯玛仪派社群')],
      [('lang.persian', None, None, 'Persian in correspondence and literature', '书信与文学用波斯语'), ('lang.khowar', None, None, 'Khowar, the dynasty\'s and most subjects\' language', '科瓦尔语，王朝与多数臣民之语', 'probable', 'majority')],
      [('eth.kho', None, None, 'the Kator house and the Ronas over the Kho', '卡托尔家族与罗纳贵族统治科人', 'disputed')])
basic(HUN, [(ABS, None, None, 'Hereditary mir (earlier thum) with a wazir', '世袭米尔（早期称图姆）与维齐尔')], [('place.baltit', None, None, 'Baltit', '巴勒提特')],
      [(SHI, None, None, 'Shia; the mirs Ismaili (Nizari) in the 19th century', '什叶派；19世纪诸米尔为伊斯玛仪派（尼扎里）', 'disputed')],
      [('lang.burushaski', None, None, 'Burushaski; Persian in correspondence', '布鲁夏斯基语；书信用波斯语', 'probable', 'predominant')],
      [('eth.burusho', None, None, 'the Ayash house of the mirs', '诸米尔之阿亚什家族')])
basic(NAG, [(ABS, None, None, 'Hereditary mir of the Maglot house', '马格洛特家族之世袭米尔')], [('place.nagar', None, None, 'Nagar', '那格尔')],
      [(SHI, None, None, 'Twelver Shia', '十二伊玛目派')], [('lang.burushaski', None, None, 'Burushaski; Shina also spoken', '布鲁夏斯基语；亦通行希纳语', 'probable', 'majority')],
      [('eth.burusho', None, None, 'the Maglot house', '马格洛特家族')])
basic(SWK, [('gov.mon.elective', None, 1857, 'King chosen by the tribal jirga at the Akhund\'s proposal', '经阿洪德提议由部落会议推举之国王')] + ([] if A3 else [('gov.theocracy', 1857, None, 'The Akhund\'s religious rule through tribal jirgas', '阿洪德经部落会议之宗教统治')]),
      [] if A3 else [('place.saidu_sharif', 1857, None, 'Saidu, the Akhund\'s seat', '塞杜，阿洪德之驻地')],
      [(SUN, None, None, 'Sunni; Sharia courts', '逊尼派；教法法庭')], [('lang.pashto', None, None, 'Pashto; Persian in correspondence', '普什图语；书信用波斯语')],
      [('eth.pashtun', None, None, 'Yusufzai tribes under a Sayyid king', '赛义德国王统辖之优素福扎伊诸部')])
if SWS:
    basic(SWS, [('gov.mon.elective', None, None, 'Ruler chosen by the tribal jirga (1915, 1917), ruling with a standing army and appointed hakims', '由部落会议推举之统治者（1915、1917年），拥常备军与委任之哈基姆')],
          [('place.saidu_sharif', None, None, 'Saidu Sharif', '塞杜沙里夫')], [(SUN, None, None, 'Sunni', '逊尼派')], [('lang.pashto', None, None, 'Pashto; Urdu and Persian in records', '普什图语；文书用乌尔都语与波斯语')],
          [('eth.pashtun', None, None, 'the Miangul house over the Yusufzai of Swat', '米安古尔家族统治斯瓦特优素福扎伊人')])
if DIR:
    basic(DIR, [(ABS, None, None, 'Hereditary khan of the Akhund Khel', '阿洪德·赫尔之世袭汗')], [('place.dir', None, None, 'Dir', '迪尔')], [(SUN, None, None, 'Sunni', '逊尼派')],
          [('lang.pashto', None, None, 'Pashto; Persian in correspondence', '普什图语；书信用波斯语')], [('eth.pashtun', None, None, 'the Painda Khel Yusufzai house', '潘达·赫尔优素福扎伊家族')])

# ------------------------------------------------------------------ 5. events (§4a)
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not any(p['polity_id'] == pid for p in d.t['polities']) or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'exact'); kw.setdefault('end_precision', 'exact')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
def E(x):
    if x:
        EVS.append(x)
E(ev('Hunza\'s first tribute to the Qing', '坎巨提首次入贡清朝', 'evt.treaty', 1761, 1761, [(HUN, 'party', ''), (QING, 'party', '')],
     'Mir Shah Khusro Khan sent his son with tribute to Yarkand (July 1761); Hunza then sent gold dust every three years and received Qing gifts.', '弥尔沙阿·希斯洛汗遣其子至叶尔羌入贡（1761年7月）；其后坎巨提三年一贡砂金，清廷回赐。',
     src=ZW, start_month=7))
E(ev('Battle of Danin', '达宁之战', 'evt.battle', 1720, 1720, [(CHI, 'party', 'phase')],
     'Shah Mahmud Rais, returning with an army from Kashgar and Yarkand, defeated the Kators at Danin, where Shah Khushwaqt was killed; dated 1630 in the Nai Tarikh-i-Chitral and to the 18th century by Holzwarth.', '沙·马哈茂德·拉伊斯率喀什噶尔与叶尔羌之军返回，于达宁击败卡托尔，沙·胡什瓦克特阵亡；《新吉德拉尔史》定为1630年，霍尔茨瓦特定于18世纪。',
     certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Hunza\'s help against the Khojas', '坎巨提助平七和卓之乱', 'evt.war', 1847, 1847, [(HUN, 'party', ''), (QING, 'party', '')],
     'Mir Ghazanfur Khan helped the Qing against the Khoja revolt at Yarkand and received a village there as a jagir.', '弥尔加赞法尔汗助清平叶尔羌和卓之乱，获当地一村为外产。', src=W + ';' + ZW))
E(ev('Rising of the Dard states against the Dogras (1852)', '达尔德诸邦反多格拉起事（1852年）', 'evt.revolt', 1852, 1852, [(NAG, 'party', ''), (HUN, 'party', ''), (CHI, 'party', '')],
     'Gaur Rahman of Yasin and a combination of the Dard states destroyed the Dogra garrison of Gilgit; the Dogras stayed out until 1860 (EB 1911).', '亚辛之高尔·拉赫曼与达尔德诸邦联合歼灭吉尔吉特之多格拉驻军；多格拉至1860年方返（《大英百科全书》1911年版）。',
     src=W + ';' + EBH, certainty='disputed'))
E(ev('Hunza\'s tributary agreement with Kashmir', '坎巨提与克什米尔之纳贡协定', 'evt.treaty', 1869, 1869, [(HUN, 'party', '')],
     'Mediated by the British, Hunza agreed to send tribute to Maharaja Ranbir Singh of Kashmir and received a subsidy in return.', '经英国居间，坎巨提同意向克什米尔摩诃罗阇兰比尔·辛格纳贡并受津贴。'))
E(ev('Treaty between Chitral and Kashmir', '吉德拉尔与克什米尔之条约', 'evt.treaty', 1877, 1877, [(CHI, 'party', '')],
     'After besieging the Dogra garrison at Gilgit, Aman ul-Mulk accepted the suzerainty of the Maharaja of Kashmir, with tribute, a subsidy and an agent.', '围吉尔吉特多格拉驻军之后，阿曼·乌尔·穆尔克承认克什米尔摩诃罗阇之宗主，纳贡、受津贴并设代表。',
     certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Lockhart mission to Chitral', '洛克哈特使团访吉德拉尔', 'evt.treaty', 1885, 1886, [(CHI, 'party', ''), (UK, 'party', '')],
     'A British mission under Colonel Lockhart visited Chitral and the Hindu Kush passes.', '洛克哈特上校率英国使团访吉德拉尔及兴都库什诸山口。'))
E(ev('Anglo-Chitral agreement (1891)', '英国与吉德拉尔之协定（1891年）', 'evt.treaty', 1891, 1891, [(CHI, 'affected', 'end' if A1 else ''), (UK, 'party', '')],
     'Aman ul-Mulk agreed that the British be consulted in all matters of foreign policy and defence, for a subsidy raised to 12,000 rupees.', '阿曼·乌尔·穆尔克同意凡外交与防务事宜皆与英国商议，津贴增至12,000卢比。'))
E(ev('Hunza–Nagar campaign', '罕萨—那格尔战役', 'evt.war', 1891, 1891, [(HUN, 'affected', 'end'), (NAG, 'affected', 'end'), (UK, 'party', '')],
     'A British, Gurkha and Kashmiri force under Algernon Durand stormed Nilt and took Nagar and Hunza (December 1891); Safdar Ali Khan fled to China.', '阿尔杰农·杜兰德率英国、廓尔喀与克什米尔军攻破尼尔特，取那格尔与罕萨（1891年12月）；萨法尔·阿里汗逃往中国。',
     src=W + ';' + EBH, start_month=12))
E(ev('Chitral Expedition', '吉德拉尔远征', 'evt.siege', 1895, 1895, [(CHI, 'affected', 'end'), (UK, 'party', '')],
     'The British garrison was besieged in Chitral fort (4 March–20 April 1895) by Sher Afzal and Umra Khan until relieved from Gilgit and Peshawar; Shuja ul-Mulk was installed (EB 1911).', '英国驻军被谢尔·阿夫扎尔与乌姆拉汗围于吉德拉尔堡（1895年3月4日—4月20日），至自吉尔吉特与白沙瓦来援方解；舒贾·乌尔·穆尔克被立（《大英百科全书》1911年版）。',
     src=W + ';' + EBH, start_month=3, start_day=4))
E(ev('Election of Sayyid Akbar Shah', '推举赛义德·阿克巴尔·沙', 'evt.election', 1849, 1849, [(SWK, 'party', 'start')],
     'The tribes of Swat, at the Akhund\'s proposal, chose Sayyid Akbar Shah of Sitana as their king after the British annexation of the Punjab.', '英国吞并旁遮普后，斯瓦特诸部经阿洪德提议推锡塔纳之赛义德·阿克巴尔·沙为国王。', certainty='disputed'))
E(ev('Umbeyla campaign', '安贝拉之役', 'evt.war', 1863, 1863, [(SWK, 'party', ''), (DIR, 'party', ''), (UK, 'party', '')],
     'A British expedition against the Hindustani mujahidin was held at the Umbeyla pass by the tribes under the Akhund of Swat, with contingents from Dir and Bajaur, before a settlement.', '英国讨伐印度斯坦圣战者之远征于安贝拉山口为斯瓦特阿洪德所率诸部阻击，迪尔与巴焦尔亦遣部众，后议和。',
     src=W + ';' + EBH))
E(ev('Election of Miangul Abdul Wadud', '推举米安古尔·阿卜杜勒·瓦杜德', 'evt.succession', 1917, 1917, [(SWS, 'party', '')],
     'The Swat jirga deposed Sayyid Abdul Jabbar Shah and chose Miangul Abdul Wadud, the Akhund\'s grandson, as ruler (September 1917).', '斯瓦特部落会议废赛义德·阿卜杜勒·贾巴尔·沙，推阿洪德之孙米安古尔·阿卜杜勒·瓦杜德为统治者（1917年9月）。', start_month=9))
E(ev('Swat conquest of Kohistan', '斯瓦特征服科希斯坦', 'evt.invasion', 1922, 1926, [(SWS, 'party', '')],
     'Miangul Abdul Wadud conquered Swat Kohistan (1922–1923) and the Kohistanis of Besham and Kormung (1926) and settled Yusufzai in Shangla.', '米安古尔·阿卜杜勒·瓦杜德征服斯瓦特科希斯坦（1922—1923年）及贝沙姆与科尔蒙之科希斯坦人（1926年），并移优素福扎伊人于香拉。'))
E(ev('British recognition of Swat State', '英国承认斯瓦特邦', 'evt.treaty', 1926, 1926, [(SWS, 'affected', 'end'), (UK, 'party', '')],
     'By the agreement of 3 May 1926 the British recognised Miangul Abdul Wadud as Wali of Swat with an allowance of 10,000 rupees and delimited his sphere.', '依1926年5月3日协定，英国承认米安古尔·阿卜杜勒·瓦杜德为斯瓦特瓦利，给津贴1万卢比并划定其势力范围。', start_month=5, start_day=3))
E(ev('Umra Khan\'s conquest of Dir', '乌姆拉汗征服迪尔', 'evt.invasion', 1890, 1890, [(DIR, 'affected', 'end')],
     'Umra Khan of Jandol drove out Muhammad Sharif Khan and annexed Dir to Jandol, holding it until the Chitral campaign (1895).', '詹多尔之乌姆拉汗逐穆罕默德·谢里夫汗，并迪尔于詹多尔，据之至吉德拉尔之役（1895年）。', certainty='probable'))

# ------------------------------------------------------------------ 6. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Amb (Tanawal, the Tanoli chiefs)', '安布（塔纳瓦尔，塔诺利诸首领）', 1800, 1849, 'i1', SKE,
   'The Tanoli chiefs of Upper Tanawal in Hazara (Nawab Khan, killed 1818; Painda Khan, 1818–1844; Jehandad Khan): tribal chiefs in rebellion against the Durrani and then the Sikh governors of Hazara, who held forts in Tanawal (Hari Singh Nalwa), without a proclaimed state or de facto independence; from 1849 under British suzerainty, recognised as the state of Amb in the 1870s (I1; the enwiki list before 1800 is a genealogy; S151 C190 test; S173)',
   '哈扎拉上塔纳瓦尔之塔诺利诸首领（纳瓦卜汗，1818年被杀；派因达汗，1818—1844年；贾汉达德汗）：反抗杜兰尼及其后锡克哈扎拉总督之部落首领，锡克于塔纳瓦尔设堡（哈里·辛格·纳尔瓦），无宣告之国家亦无事实独立；1849年起受英国宗主，1870年代被承认为安布邦（I1；英文维基1800年以前之列表为世系；S151 C190检验；S173）')
XC('Las Bela (Jams of Lasbela)', '拉斯贝拉（拉斯贝拉诸贾姆）', 1742, 1839, 'i5_v3', KLT,
   'The Jamot jams of Las Bela from Jam Ali Khan I (1742), feudatories of the khans of Kalat (contingents and tribute), whose wars were Kalat\'s; after the end of the Khanate of Kalat (1839) under British protection, then Pakistan to 1955 (I5 V3; S151 C170; S173)',
   '自贾姆·阿里汗一世（1742年）起拉斯贝拉之贾莫特诸贾姆，卡拉特诸汗之封臣（出兵与纳贡），其战事属卡拉特之战；卡拉特汗国终结（1839年）后受英国保护，后属巴基斯坦至1955年（I5 V3；S151 C170；S173）')
XC('Kharan (Nausherwani chiefs)', '哈兰（瑙谢尔瓦尼诸首领）', 1740, 1839, 'i5_v3', KLT,
   'The Nausherwani chiefs of Kharan, conquered by Kalat in alliance with Nadir Shah in the 18th century and feudatories of the khans of Kalat, at times in revolt; after 1839 under British protection, then Pakistan to 1955 (I5 V3; S151 C170; S173)',
   '哈兰之瑙谢尔瓦尼诸首领，18世纪为卡拉特联合纳迪尔·沙所征服，为卡拉特诸汗之封臣，时有反叛；1839年后受英国保护，后属巴基斯坦至1955年（I5 V3；S151 C170；S173）')
XC('Makran (Gichki nawabs)', '莫克兰（吉奇基诸纳瓦卜）', 1740, 1839, 'i5_v3', KLT,
   'The Gichki chiefs of Kech and Panjgur, who drove out the Buledis after 1740 under Mulla Murad and were forced to pay half their revenue to Nasir Khan I of Kalat after nine invasions; feudatories of Kalat (the interval before Nasir Khan\'s conquest is not dated in the sources read); after 1839 under British protection, then Pakistan to 1955 (I5 V3; S151 C170; S173)',
   '凯奇与潘杰古尔之吉奇基诸首领：1740年后在穆拉·穆拉德率领下逐布莱迪人，经九次入侵后被迫以岁入之半纳予卡拉特之纳西尔汗一世；为卡拉特之封臣（纳西尔汗征服前之间隔所读资料未纪年）；1839年后受英国保护，后属巴基斯坦至1955年（I5 V3；S151 C170；S173）', src=W + ';' + EBH)
if not A4:
    XC('Swat State (Miangul house)', '斯瓦特邦（米安古尔家族）', 1915, 1969, 'i2_t1', '',
       'The state of Sayyid Abdul Jabbar Shah (1915) and Miangul Abdul Wadud (1917), recognised by the British as a princely state with the Wali\'s title (1926): within the British sphere of the Malakand agency from 1895, its relations conducted through the Political Agent (I2 T1; S151 C190 test; S173 D4 b)',
       '赛义德·阿卜杜勒·贾巴尔·沙（1915年）与米安古尔·阿卜杜勒·瓦杜德（1917年）之国，1926年获英国承认为土邦并授瓦利之号：自1895年起属马拉根德特区之英国势力范围，其对外关系经由政治代表（I2 T1；S151 C190检验；S173 D4 b）')
if not A5:
    XC('Khanate of Dir', '迪尔汗国', 1822, 1890, 'defer', '',
       'The khans of the Akhund Khel in the upper Panjkora valley, from Ghazan Khan (1822) to Umra Khan\'s conquest (1890), described in EB 1911 as "an independent state": possibly a polity, but its khans before 1890 are known mainly from the genealogy and later gazetteers; deferred (S151 C190 test; S173 D5 b)',
       '潘杰戈拉河谷上游阿洪德·赫尔诸汗，自加赞汗（1822年）至乌姆拉汗征服（1890年），《大英百科全书》1911年版称“独立之国”：或为政权，然1890年以前诸汗主要见于世系与较晚之地方志；暂缓（S151 C190检验；S173 D5 b）', src=W + ';' + EBH)

# ------------------------------------------------------------------ 6b. relations
if SWS:
    d.add_relation(SWK, SWS, 'succeeded_by', start='', certainty='disputed', source=W, note_en='The Swat state revived under a Sayyid ruler and then the Akhund\'s grandson, after the interruption since ' + str(SWA_E), note_zh='斯瓦特之国于赛义德统治者及阿洪德之孙治下复兴，此前自' + str(SWA_E) + '年中断')

# ------------------------------------------------------------------ 7. flags (§7c, strict; see notes/scripts/s173_flag_check.py): none recorded

# ------------------------------------------------------------------ 8. administrations (W10)
ADM = [
    ('Chitral under British protection', '英国保护下之吉德拉尔', 'protectorate', CHI_E, 1947, UK, CHI, 'PAK', 'probable',
     'The mehtars under the agreement of 1891 and the British political agent, a dependency of Kashmir until 1911 and then in direct relations with the British, until independence (S173).', '1891年协定与英国政治代表下之诸梅塔尔，至1911年为克什米尔之属邦，其后直接与英国往来，至独立（S173）。'),
    ('Chitral State under Pakistan', '巴基斯坦下之吉德拉尔邦', 'protectorate', 1947, 1969, DOMP + ';' + PAKR, CHI, 'PAK', 'probable',
     'The accession to Pakistan (6 November 1947), the federated state of 1954 and the merger of 28 July 1969 (S173).', '加入巴基斯坦（1947年11月6日），1954年之联邦邦与1969年7月28日之并入（S173）。'),
    ('Hunza under British protection', '英国保护下之罕萨', 'protectorate', 1891, 1947, UK, HUN, 'PAK', 'probable',
     'Hunza in subsidiary alliance with British India under the political agent at Gilgit and the suzerainty of Kashmir, Muhammad Nazim Khan installed by the British (1892), still sending tribute to China until 1938 (S173).', '吉尔吉特政治代表与克什米尔宗主下与英属印度结附属同盟之罕萨，英国立穆罕默德·纳齐姆汗（1892年），至1938年仍向中国纳贡（S173）。'),
    ('Hunza State under Pakistan', '巴基斯坦下之罕萨邦', 'protectorate', 1947, 1974, DOMP + ';' + PAKR, HUN, 'PAK', 'probable',
     'The accession to Pakistan (November 1947) until the abolition of the state (1974) (S173).', '加入巴基斯坦（1947年11月）至该邦被废（1974年）（S173）。'),
    ('Nagar under British protection', '英国保护下之那格尔', 'protectorate', 1891, 1947, UK, NAG, 'PAK', 'probable',
     'Nagar under the political agent at Gilgit and the suzerainty of Kashmir after the campaign of 1891 (S173).', '1891年战役后吉尔吉特政治代表与克什米尔宗主下之那格尔（S173）。'),
    ('Nagar State under Pakistan', '巴基斯坦下之那格尔邦', 'protectorate', 1947, 1972, DOMP + ';' + PAKR, NAG, 'PAK', 'probable',
     'The accession to Pakistan (November 1947) until the abolition of the state (1972) (S173).', '加入巴基斯坦（1947年11月）至该邦被废（1972年）（S173）。')]
if SWS:
    ADM += [('Swat State under British protection', '英国保护下之斯瓦特邦', 'protectorate', 1926, 1947, UK, SWS, 'PAK', 'probable',
             'The Wali of Swat under the agreement of 1926 and the Malakand agency, until independence (S173).', '1926年协定与马拉根德特区下之斯瓦特瓦利，至独立（S173）。'),
            ('Swat State under Pakistan', '巴基斯坦下之斯瓦特邦', 'protectorate', 1947, 1969, DOMP + ';' + PAKR, SWS, 'PAK', 'probable',
             'The accession to Pakistan (3 November 1947) until the merger of 28 July 1969 (S173).', '加入巴基斯坦（1947年11月3日）至1969年7月28日并入（S173）。')]
if DIR:
    ADM += [('Dir under British protection', '英国保护下之迪尔', 'protectorate', 1895, 1947, UK, DIR, 'PAK', 'probable',
             'Muhammad Sharif Khan restored after the Chitral campaign with a subsidy for keeping the road to Chitral open (1895), Nawab from 1897, under the Malakand agency until independence (S173).', '吉德拉尔之役后穆罕默德·谢里夫汗复位，受津贴以保通往吉德拉尔之路（1895年），1897年起称纳瓦卜，属马拉根德特区至独立（S173）。'),
            ('Dir State under Pakistan', '巴基斯坦下之迪尔邦', 'protectorate', 1948, 1969, DOMP + ';' + PAKR, DIR, 'PAK', 'probable',
             'The accession to Pakistan, accepted on 8 February 1948, until the merger of 28 July 1969 (S173).', '加入巴基斯坦（1948年2月8日获接受）至1969年7月28日并入（S173）。')]
for name_en, name_zh, typ, s, e, adm, native, cc, cert, note_en, note_zh in ADM:
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes=cc, certainty=cert,
                         source=W + ';' + EBH, note_en=note_en, note_zh=note_zh, native_polity_id=native)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk: no polygons for Chitral, Hunza, Nagar, Swat or Dir (v0.21, checked 2026-11-16)

# ------------------------------------------------------------------ 10. ratings, rubric v2.1 (prompt rating-v1). Anchor compared: #6 Western Qin (typical small state)
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=W, rated_on=DATE, **f)
for pid in BATCH:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 11. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in BATCH:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
