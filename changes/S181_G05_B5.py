"""S181 — S3-G05-B5: the khanates of Transoxiana and the steppe, 1465–1920. PROPOSED 2026-11-16 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-16-S181-G05-B5.md. Template: changes/S180_G05_B4.py. Central and North Asia Rules R1–R7 a (standards v1.50).

Batch (S176 plan): Kazakh Khanate (P00733; ends 1718 under R2 a), Khanate of Bukhara (P00762; "Shaybanids" crosswalk, C049),
Emirate of Bukhara (P00901; second span 1917–1920, C080), Khanate of Khiva (P00768; second span 1917–1920, C079), Khanate of
Kokand (P00863), Tashkent State (P00900), Kenesary's khanate (P01369), Kara-Kyrgyz Khanate (P00996). Adds (R2 a): the Junior,
Middle and Senior jüz khanates (C053–C055). Tested: Merv under the Tekke khans (C077: recorded), Balkh under the Ashtarkhanid
heirs (C058: a phase). Administrations (W10): the Russian protectorates of Bukhara, Khiva and Kokand; the Afsharid years of
Bukhara and Khiva; the Russian-appointed jüz khans; Russian Turkestan and the Kazakh Steppe (D6).

Switches (recommendation first; see the report):
  D1 Kokand end: 'a' 1868, the trade treaty that made the khanate a "de facto Russian protectorate" (Iranica "Kokand"); nominal
     end 1876 (annexation as Fergana Province) | 'b' 1876: the treaty was commercial (Schuyler) and the khanate fought its last
     war with Russia in 1875–1876.
  D2 Bukhara 1740–1747: 'a' a dependency gap: Nadir Shah conquered the khanate (1740), kept Abu'l-Fayz as his vassal and took
     its troops into his own wars; the Janid house and its administration remained | 'b' no gap: tribute and troops to an
     overlord (V2), the khanate continuous.
  D3 Junior jüz end: 'a' 1786: Catherine II deposed Nurali and suspended the khanship (the Igelström reform); later khans were
     appointed by Russia (V1); nominal end 1824 | 'b' 1824: the khanship abolished by the Orenburg statute.
  D4 Middle jüz end: 'a' 1815: the Russian border administration appointed Bukey khan beside Vali (Russia's choice of a khan,
     S176 R2); nominal end 1822 | 'b' 1822: the Statute on the Siberian Kirghiz abolished the khanship (Bukey treated as
     investiture of a prince of the house) | 'c' 1781: Vali's confirmation by Russia (the legacy reading).
  D5 Senior jüz: 'a' a polity 1718–1740: the khans at Tashkent (Abdulla, Zholbarys), Dzungar tributaries from 1723 who kept their
     own wars and embassies; ends with Zholbarys's murder (1740), after which the Dzungars deposed his son | 'b' recorded `i5_v3`.
  D6 Russian rule over the steppe and Turkestan: 'a' two colony rows (Russian Turkestan 1865–1917; the Kazakh Steppe 1822–1917),
     as the British-Indian provinces (v1.46; standards §7b: annexed land governed as a colony stays a dependency) | 'b' none:
     the Russian Empire's own territory.
  D7 Kara-Kyrgyz end: 'a' 1854: the khanate disintegrated at Ormon's death (the Bugu went over to Russia, 1855); nominal end
     1867 | 'b' 1867: Umetaaly as khan of the remnant until he submitted to Russia.

Run from the repo root:  python changes/S181_G05_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S181_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for k, v in SW.items() if k != 'D4') and SW['D4'] in 'abc', SW
A1, A2, A3, _, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
D4 = SW['D4']
d = Data('.', session='S181')
DATE = '2026-11-16'
W = 'enwiki'
CA = 'reg.central_asia'
KAZ, BKH, EMB, KHV, KOK, TSH, KEN, KKY = 'P00733', 'P00762', 'P00901', 'P00768', 'P00863', 'P00900', 'P01369', 'P00996'
RUS, RSFSR, AFS, DZU, QING, SAF, QAJ, KALM, NOG, SIB, UZK, TSM, WMG, TFG, TIM, DUR, YET = (
    'P00600', 'P01068', 'P00879', 'P00828', 'P00831', 'P00761', 'P00903', 'P00827', 'P00744', 'P00736', 'P00706',
    'P01791', 'P01792', 'P01793', 'P00666', 'P00883', 'P01541')
TAG = ('S3-G05-B5 (S181): ', 'S3-G05-B5（S181）：')
CLIO = 'cliopatria'
RU, IR_KOK, IR_CHOR, KELLER, EHIST, FOTW_KH, SCH, WS, ENC = (
    'ruwiki', 'iranica_kokand', 'iranica_chorasmia_ii', 'keller_khanates', 'ehistory_kz', 'fotw_khiva', 'schuyler1876_kokand',
    'worldstatesmen_central_asia', 'deweese_bukhara')
KOK_END = 1868 if A1 else 1876
JUN_END = 1786 if A3 else 1824
MID_END = {'a': 1815, 'b': 1822, 'c': 1781}[D4]
KKY_END = 1854 if A7 else 1867

# ------------------------------------------------------------------ sources
for args in [
        (RU, 'Russian Wikipedia (ru.wikipedia.org), articles read through the API', 'https://ru.wikipedia.org/', DATE,
         'Read (S181): Старший жуз, Младший жуз, Средний жуз (khan lists), Список казахских ханов, Жолбарыс-хан, Болат-хан, Самеке-хан, Вали-хан, Нуралы-хан, Хивинское ханство (section "Ханы Хорезма"), Хан Бухарского ханства (list), Кокандское ханство (section "Список правителей"), Ташкентское государство.'),
        (IR_KOK, 'Encyclopaedia Iranica, "Kokand, Khanate of" (read through the web-fetch tool)', 'https://www.iranicaonline.org/?p=44987', DATE,
         'Read: Šāhroḵ Biy founded the khanate in 1709; reigns of ʿAbd-al-Raḥim (1722–34), ʿAbd-al-Karim (1734–51), Erdāna (1751–52, 1753–69; Bābā Biy enthroned by the Jungars c. 1752–53), Solaymān (1769–70), Nārbuta (1770–99), ʿĀlem Khan (1799–1811; took Tashkent and abolished the Khoja theocracy 1224/1809–10), ʿOmar (1811–22), Moḥammad ʿAli (1822–42); the Bukharan conquest of Farḡāna (May 1842, about ten weeks); Ḵodāyār (1844–58, 1862–63, 1865–75), Mosolmānqol (1844–52), ʿAlemqol under Sultan Sayyed Khan (1863–65); the trade treaty of 1868 reduced the khanate to a "de facto Russian protectorate"; Naṣr-al-Din (1875–76); annexed as Farḡāna Province (1876).'),
        (KELLER, 'S. Keller, "Russia expands east" and "Soviet Central Asia" (Central Asian history course pages, Hamilton College; read through the web-fetch tool and search extracts)', 'https://academics.hamilton.edu/central-asian-history/keller-russia-expands-east', DATE,
         'Read: dynasty tables of the Manghits of Bukhara (Muhammad Hakim c. 1740–1743 … Alim Khan 1910–1920), the Qongrats of Khiva (Iltuzar 1804–1806 … Isfendiyar 1910–1918, Sayyid Abdulla 1918–1920) and the Ming dynasty of Kokand; the Russians made Bukhara their protectorate in 1868; Khiva conquered in 1873; Kokand broken up in 1876; Junaid Khan had Khan Isfendiyar murdered in 1918 and installed Sayyid Abdulla.'),
        (EHIST, 'e-history.kz (portal of the history of Kazakhstan), biographies of Zholbarys Khan and Uali Khan and the articles on Syrym Datuly\'s rising (read through search extracts)', 'https://e-history.kz/en/prominent-figures/show/12789', DATE,
         'Read: Zholbarys (1690–1740), khan of the Great (Senior) jüz with his seat at Tashkent, accepted dependence on the Dzungar ruler for his tribes and Tashkent in 1723, was confirmed as a Russian subject by Empress Anna (1738), fought the Dzungars with Abylai (1739) and was killed in a Tashkent mosque on 5 April 1740; Catherine II signed Uali\'s diploma as khan of the Middle jüz on 25 February 1782; Nuraly Khan was expelled in the spring of 1786.'),
        (FOTW_KH, 'Flags of the World, "Khanate of Khiva, Uzbekistan" (after J. Renault and H. Calvarin, Franciae Vexilla 5/51, 1997; read through a search extract)', 'https://www.crwflags.com/fotw/flags/uz-khiva.html', DATE,
         'Read: the museum of Khiva displays the flag used by the khanate during the civil war (1917–1922); the khanate proclaimed independence on 13 February 1917; in 1918 the khan was overthrown by a Turkmen chief.'),
        (SCH, 'E. Schuyler, Turkistan (1876), on the Russian treaty of commerce with Khokand of 1868 (read through a search extract of the University of Wisconsin digital edition)', 'https://search.library.wisc.edu/digital/A2B6RPH7FWO2WK8Y', DATE,
         'Read: a treaty of commerce was concluded with Khokan in 1868 giving Russian merchants protection and free movement; St Petersburg had the impression that Khokan was in a perfectly vassal position, "but this is far from being the case".'),
        (WS, 'B. Cahoon, WorldStatesmen.org, pages "Uzbekistan" and "Kyrgyzstan" (read through search extracts)', 'https://www.worldstatesmen.org/Uzbekistan.html', DATE,
         'Read: the independence of Bukhara confirmed by the Russian S.F.S.R. on 25 March 1918; Soviet troops occupied Bukhara city on 2 September 1920; the Kyrgyz khanate established by the northern Kyrgyz in 1842 in opposition to Kokand "disintegrated 1854"; Ormon Khan 1842–1854.'),
        (ENC, 'D. DeWeese, "Bukhara, Khanate and Emirate of", in The Oxford Encyclopedia of the Islamic World (2009), as served by encyclopedia.com (read through a search extract)', 'https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/bukhara-khanate-and-emirate', DATE,
         'Read: Shah Murad (1785–1800) abolished the khanate and ruled with the caliphal title amir al-muʾminin; already under Nasrallah (1826–1860) the emirate felt the conflicting imperial interests of Russia and Britain.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('titles', id='title.mingbashi', en='Mingbashi', zh='明巴什', gender='m', source=W,
           note_en='"Commander of a thousand", the chief minister of the khanate of Kokand', note_zh='“千夫长”，浩罕汗国之首席大臣')
d.add_term('titles', id='title.serdar', en='Serdar', zh='谢尔达尔', gender='m', source=W,
           note_en='Turkmen war leader (from Persian sardār)', note_zh='土库曼部落军事首领（源自波斯语sardār）')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(KAZ, enwiki='Kazakh Khanate', wikidata='Q1433867', present_day_codes='KAZ;UZB;KGZ', founder_en='Kerei and Janibek', founder_zh='克烈与贾尼别克', source=W)
d.set_polity(BKH, enwiki='Khanate of Bukhara', wikidata='Q577668', present_day_codes='UZB;TJK;TKM;AFG;KAZ', source=W)
d.set_polity(EMB, enwiki='Emirate of Bukhara', wikidata='Q746558', present_day_codes='UZB;TJK;TKM', source=W)
d.set_polity(KHV, enwiki='Khanate of Khiva', wikidata='Q491106', present_day_codes='UZB;TKM;KAZ', source=W)
d.set_polity(KOK, enwiki='Khanate of Kokand', wikidata='Q696241', present_day_codes='UZB;KGZ;TJK;KAZ', source=W)
d.set_polity(TSH, enwiki='Tashkent (state)', wikidata='Q4453003', present_day_codes='UZB;KAZ', source=W)
d.set_polity(KEN, enwiki='Kenesary Qasymuly', wikidata='Q2997636', present_day_codes='KAZ;KGZ', source=W)
d.set_polity(KKY, enwiki='Kara-Kyrgyz Khanate', wikidata='Q56314483', present_day_codes='KGZ;KAZ', source=W)
for pid, typ, en, zh, nen, nzh, s_, e_ in [
        (KAZ, 'alternative', 'Kazakh Orda', '哈萨克汗帐', 'Kazakh Orda in Russian sources of the 15th–16th centuries (Kazatskaya Orda); Uzbek-Kazakhs in the Persian chronicles', '15—16世纪俄文史料称哈萨克汗帐；波斯编年史称乌兹别克-哈萨克', '', ''),
        (BKH, 'historiographic', 'Shaybanid Khanate', '昔班尼汗国', 'The khanate under the Shaybanid (Abu\'l-Khayrid) khans', '昔班尼（阿布勒海尔）系诸汗治下之汗国', '1501', '1599'),
        (BKH, 'historiographic', 'Janid Khanate', '札尼汗国', 'Also Ashtarkhanid or Toqay-Timurid: the khanate under the house of Jani Muhammad', '又称阿斯特拉罕王朝或脱哈帖木儿系：札尼·穆罕默德家族治下之汗国', '1599', '1740' if A2 else '1785'),
        (EMB, 'historiographic', 'Manghit Emirate', '曼格特酋长国', 'The emirate of the Manghit dynasty', '曼格特王朝之酋长国', '', ''),
        (KHV, 'alternative', 'Khwarazm', '花剌子模', 'The khanate\'s own name (vilayat-i Khwarazm); "Khanate of Khiva" is a calque of the Russian term', '汗国自称（花剌子模省）；“希瓦汗国”系俄文称谓之仿译', '', ''),
        (KOK, 'alternative', 'Khoqand', '浩罕', 'Also spelt Khoqand or Khokand; Haohan (浩罕) in the Qing records', '亦拼作Khoqand或Khokand；清代文献称浩罕', '', ''),
        (KKY, 'alternative', 'Ormon Khanate', '奥尔蒙汗国', 'The khanate of the northern Kyrgyz under Ormon Khan', '奥尔蒙汗治下之北吉尔吉斯汗国', '', '')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh, **({'start': s_, 'end': e_} if s_ else {}))
if A2:   # V10: a dated name row is split across the gap of 1740–1747
    d.add_name(BKH, 'historiographic', 'Janid Khanate', '札尼汗国', start='1747', end='1785', source=W, note_en='The Janid khans as figureheads of the Manghit ataliqs after the Afsharid years', note_zh='阿夫沙尔时期后作为曼格特诸阿塔利克傀儡之札尼系诸汗')

# ------------------------------------------------------------------ 2. adds (R2 a: the jüz khanates)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

JZ = ('After Tauke Khan\'s death the Kazakh Khanate split into the khanates of the three jüz, each with its own khan, wars and diplomacy (S176 R2 a, standards v1.50 §3.1; enwiki "List of Kazakh khans"; e-history.kz). ',
      '陶克汗卒后哈萨克汗国分裂为三玉兹汗国，各有其汗、战争与外交（S176 R2 a，标准v1.50 §3.1；英文维基“哈萨克汗列表”；e-history.kz）。')
# --- Junior jüz
JUN_S_EN = ('Ends 1786 (S181 D3 a): Nurali, his authority broken by Syrym Datuly\'s rising, fled to Orenburg in April and was deposed by Catherine II in June 1786, who suspended the khanship under the Igelström reform; the khans Russia later appointed (Eraly 1791, Esim 1795, Aishuaq 1797, Zhantore 1806, Shergazy 1812) fail V1. Nominal end: 1824 (the Orenburg statute abolished the khanship after Shergazy). '
            if A3 else 'Ends 1824 (S181 D3 b): the Orenburg statute abolished the khanship after Shergazy; Nurali\'s deposition (1786) and the Russian-appointed khans who followed (Eraly 1791, Esim 1795, Aishuaq 1797, Zhantore 1806, Shergazy 1812) are counted as investiture within the house of Abu\'l-Khayr. ')
JUN_S_ZH = ('1786年止（S181 D3 a）：努拉利之权威为瑟雷姆·达图勒起义所破，四月逃奔奥伦堡，六月为叶卡捷琳娜二世废黜，伊格尔斯特伦改革中止汗位；其后俄国所立诸汗（叶拉利1791年、叶希姆1795年、艾舒阿克1797年、詹托烈1806年、舍尔加兹1812年）不合V1。名义终止：1824年（舍尔加兹之后奥伦堡条例废除汗位）。'
            if A3 else '1824年止（S181 D3 b）：舍尔加兹之后奥伦堡条例废除汗位；努拉利被废（1786年）及其后俄国所立诸汗（叶拉利1791年、叶希姆1795年、艾舒阿克1797年、詹托烈1806年、舍尔加兹1812年）计为阿布勒海尔家族内之册封。')
JUN = add('junior', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KAZ;RUS', 'name_en': 'Junior Jüz Khanate', 'name_zh': '小玉兹汗国',
                     'enwiki': 'Jüz', 'founder_en': 'Abu\'l-Khayr Khan', 'founder_zh': '阿布勒海尔汗'},
          [{'start': 1718, 'end': JUN_END, 'certainty': 'probable', 'source': 'enwiki;' + RU + ';' + EHIST,
            'note_en': TAG[0] + 'S176 C053–C055 (R2 a): the khanate of the Junior (Lesser) jüz, the Alimuly, Baiuly and Zhetiru tribes of the western steppe. ' + JZ[0]
                       + 'Abu\'l-Khayr, elected khan in 1718, led the Kazakh militia against the Dzungars (Bulanty 1727, Anrakay 1730) and swore allegiance to Anna of Russia (1731); the oath is tested on its practice and passes V3: he and his sons kept their own wars with the Kalmyks, the Bashkirs and Khiva (Nurali took the Khivan throne in 1741) and their own embassies (Nurali\'s to Beijing, 1763). Abu\'l-Khayr was killed by Sultan Barak (1748); Russia granted Nurali the title (1749) after part of the jüz elected him, while others raised Batyr (investiture of a prince of the house, not a Russian choice). '
                       + JUN_S_EN + 'Labelled Junior Jüz Khanate (a working label; no enwiki article of its own, so `enwiki` is "Jüz" and no Wikidata item is set). ' + T_A[0] + 'Russian official correspondence and the khans\' letters (Erofeeva 2014).',
            'note_zh': TAG[1] + 'S176 C053—C055（R2 a）：小玉兹汗国，西部草原之阿利姆、拜乌勒与杰季鲁诸部。' + JZ[1]
                       + '阿布勒海尔1718年被推为汗，率哈萨克民军抗准噶尔（布兰特1727年、阿内拉凯1730年），1731年向俄国安娜女皇宣誓效忠；此誓依实践检验而合V3：其父子自与卡尔梅克、巴什基尔及希瓦交战（努拉利1741年取希瓦汗位），自遣使节（努拉利1763年遣使北京）。阿布勒海尔为巴拉克苏丹所杀（1748年）；部分部众推努拉利、另一部推巴特尔，俄国授努拉利汗号（1749年）（属对家族王子之册封，非俄国择立）。'
                       + JUN_S_ZH + '以“小玉兹汗国”为名（工作名；英文维基无专条，故enwiki作“Jüz”，不设维基数据项）。' + T_A[1] + '俄国官方文书与诸汗书信（叶罗费耶娃2014）。'}],
          [P(1718, 1748, 'Abu\'l-Khayr Khan', '阿布勒海尔汗',
             'From Abu\'l-Khayr\'s election (1718): the Dzungar invasion of 1723 and the flight of the tribes, the victories at Bulanty (1727) and Anrakay (1730), the oath to Russia (1731), the founding of Orenburg (1735), the Khivan episode (1740–1741), until his murder by Sultan Barak (1748).',
             '自阿布勒海尔被推立（1718年）起：1723年准噶尔入侵与诸部逃亡，布兰特（1727年）与阿内拉凯（1730年）之胜，向俄国宣誓（1731年），奥伦堡建城（1735年），希瓦插曲（1740—1741年），至其为巴拉克苏丹所杀（1748年）止。'),
           P(1748, 1786 if A3 else 1824, 'Nurali Khan' if A3 else 'Nurali and the Russian-appointed khans', '努拉利汗' if A3 else '努拉利与俄国所立诸汗',
             'From Nurali\'s election (1748): the rival khan Batyr, the pursuit of the Kalmyks (1771), the embassy to Beijing (1763), Pugachev\'s rising (1773–1775), Syrym Datuly\'s rising (from 1783), until Nurali\'s flight and deposition (1786).' if A3 else
             'Long phase: the khanship under Russian confirmation, with no turning point the sources treat as a new regime before the abolition. From Nurali\'s election (1748): Batyr, the Kalmyk flight (1771), Syrym Datuly\'s rising (1783–1797), Nurali\'s deposition (1786), the appointed khans from Eraly (1791) to Shergazy (1812), until the abolition (1824).',
             '自努拉利被推立（1748年）起：敌汗巴特尔，追击卡尔梅克（1771年），遣使北京（1763年），普加乔夫起义（1773—1775年），瑟雷姆·达图勒起义（1783年起），至努拉利出逃被废（1786年）止。' if A3 else
             '长阶段：俄国确认下之汗位，废除前无史家视为新政权之转折。自努拉利被推立（1748年）起：巴特尔，卡尔梅克东归（1771年），瑟雷姆·达图勒起义（1783—1797年），努拉利被废（1786年），叶拉利（1791年）至舍尔加兹（1812年）诸受命之汗，至汗位废除（1824年）止。')],
          'enwiki;' + RU + ';' + EHIST, 'S3-G05-B5 (S181): S176 C055 added under R2 a')
d.add_name(JUN, 'alternative', 'Lesser Horde', '小帐', source=W, note_en='Little or Lesser Horde (Malaya Orda) in Russian sources; Kishi Zhuz in Kazakh', note_zh='俄文史料称小帐（小帐汗国）；哈萨克语称基希玉兹')

# --- Middle jüz
MID_S_EN = {'a': 'Ends 1815 (S181 D4 a): the Russian border administration appointed Bukey khan of the Middle jüz and co-ruler beside Vali, Russia\'s choice of a khan (V1; S176 R2). Nominal end: 1822 (after Vali\'s death in 1819 Russia confirmed no successor, and the Statute on the Siberian Kirghiz abolished the khanship). ',
            'b': 'Ends 1822 (S181 D4 b): the Statute on the Siberian Kirghiz replaced the khanship with Russian districts (okrugs); Russia\'s appointment of Bukey as co-khan (1815) is counted as investiture of a prince of the house, and Gubaidulla, elected on Vali\'s death (1819), as the last khan, though Russia did not confirm him. ',
            'c': 'Ends 1781 (S181 D4 c; the legacy reading): on Abylai\'s death his son Vali was elected and confirmed by Russia (diploma of 1782); the later khans are counted as Russian-confirmed (V1). Nominal end: 1822 (the Statute on the Siberian Kirghiz). '}[D4]
MID_S_ZH = {'a': '1815年止（S181 D4 a）：俄国边防当局立布凯为中玉兹汗，与瓦利共治，属俄国择立之汗（V1；S176 R2）。名义终止：1822年（1819年瓦利卒后俄国未确认继任者，西伯利亚吉尔吉斯条例废除汗位）。',
            'b': '1822年止（S181 D4 b）：西伯利亚吉尔吉斯条例以俄国区（奥克鲁格）取代汗位；俄国立布凯为共治汗（1815年）计为对家族王子之册封，瓦利卒（1819年）后所推之古拜杜拉为末代之汗，虽未获俄国确认。',
            'c': '1781年止（S181 D4 c；旧数据之读法）：阿布赉卒，其子瓦利被推立并获俄国确认（1782年敕书）；此后诸汗计为俄国确认（V1）。名义终止：1822年（西伯利亚吉尔吉斯条例）。'}[D4]
MID_PH = [P(1718, 1771, 'Sameke and Abilmambet', '萨梅克与阿比勒曼别特',
            'From Tauke\'s death (1718): Bolat\'s nominal great khanship at Turkestan, Sameke\'s khanate (from c. 1719), the Dzungar invasion (1723) and the campaigns against the Kalmyks (1726), Abilmambet\'s succession, the oath to Russia (1740), Abylai\'s captivity among the Dzungars (1741–1743), the fall of the Dzungars and the tribute to the Qing (1757), until Abilmambet\'s death (1771).',
            '自陶克卒（1718年）起：博拉特于突厥斯坦之名义大汗位，萨梅克之汗国（约1719年起），准噶尔入侵（1723年）与征卡尔梅克（1726年），阿比勒曼别特继位，向俄国宣誓（1740年），阿布赉被准噶尔所俘（1741—1743年），准噶尔覆亡与向清朝纳贡（1757年），至阿比勒曼别特卒（1771年）止。')]
if D4 != 'c':
    MID_PH.append(P(1771, 1781, 'Abylai Khan of the three jüz', '三玉兹之汗阿布赉',
                    'From Abylai\'s election as khan of all three jüz at Turkestan (1771): the pursuit of the Kalmyks, the wars with the Kyrgyz and Kokand over Tashkent, the balance between Russia and the Qing, until his death (1781).',
                    '自阿布赉于突厥斯坦被推为三玉兹之汗（1771年）起：追击卡尔梅克，与吉尔吉斯及浩罕争塔什干，周旋于俄国与清朝之间，至其卒（1781年）止。'))
    MID_PH.append(P(1781, MID_END, 'Vali Khan' if D4 == 'a' else 'Vali, Bukey and Gubaidulla', '瓦利汗' if D4 == 'a' else '瓦利、布凯与古拜杜拉',
                    'From Vali\'s election (1781): his confirmation by the Qing and Russia (1782), the rival khan Dair (1781–1784), the embassies to Beijing and St Petersburg, the clans\' petition against him (1795), until Russia appointed Bukey beside him (1815).' if D4 == 'a' else
                    'From Vali\'s election (1781): his confirmation by the Qing and Russia (1782), the rival khan Dair, the embassies to Beijing and St Petersburg, Bukey\'s appointment (1815), Vali\'s death and Gubaidulla\'s election (1819), until the Statute on the Siberian Kirghiz (1822).',
                    '自瓦利被推立（1781年）起：获清朝与俄国确认（1782年），敌汗达伊尔（1781—1784年），遣使北京与圣彼得堡，诸部请愿反对之（1795年），至俄国立布凯与之共治（1815年）止。' if D4 == 'a' else
                    '自瓦利被推立（1781年）起：获清朝与俄国确认（1782年），敌汗达伊尔，遣使北京与圣彼得堡，布凯受命（1815年），瓦利卒与古拜杜拉被推立（1819年），至西伯利亚吉尔吉斯条例（1822年）止。'))
else:
    MID_PH.append(P(1771, 1781, 'Abylai Khan of the three jüz', '三玉兹之汗阿布赉',
                    'Short phase: Abylai\'s ten years over all three jüz (R2 a). From his election at Turkestan (1771): the pursuit of the Kalmyks, the wars with the Kyrgyz and Kokand over Tashkent, the balance between Russia and the Qing, until his death (1781).',
                    '短阶段：阿布赉统领三玉兹之十年（R2 a）。自其于突厥斯坦被推立（1771年）起：追击卡尔梅克，与吉尔吉斯及浩罕争塔什干，周旋于俄国与清朝之间，至其卒（1781年）止。'))
MID = add('middle', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KAZ;RUS', 'name_en': 'Middle Jüz Khanate', 'name_zh': '中玉兹汗国',
                     'enwiki': 'Jüz', 'founder_en': 'Sameke Khan', 'founder_zh': '萨梅克汗'},
          [{'start': 1718, 'end': MID_END, 'certainty': 'probable', 'source': 'enwiki;' + RU + ';' + EHIST,
            'note_en': TAG[0] + 'S176 C054 (R2 a): the khanate of the Middle jüz, the Argyn, Naiman, Kerei, Qypshaq, Qongyrat and Uaq tribes of the central and northern steppe. ' + JZ[0]
                       + 'Bolat, elected khan of all the Kazakhs at Turkestan in 1718, was obeyed only by part of the Middle and Senior jüz (ruwiki "Болат-хан"), while Sameke, Tauke\'s son, ruled the Middle jüz tribes from Turkestan (c. 1719–1738); Bolat\'s son Abilmambet followed (1738), with the sultan Abylai as the leading warlord. The jüz swore allegiance to Russia (1740) and paid tribute to the Dzungars (1740s) and the Qing (from 1757), keeping its own wars and embassies (V2: tribute is no failure). Abylai\'s rule over all three jüz (1771–1781) is a phase of this khanate (R2 a). '
                       + MID_S_EN + 'Labelled Middle Jüz Khanate (a working label; `enwiki` is "Jüz" and no Wikidata item is set). ' + T_A[0] + 'Russian and Qing records and the khans\' letters (Erofeeva 2014).',
            'note_zh': TAG[1] + 'S176 C054（R2 a）：中玉兹汗国，中部与北部草原之阿尔根、乃蛮、克烈、钦察、弘吉剌与瓦克诸部。' + JZ[1]
                       + '博拉特1718年于突厥斯坦被推为全哈萨克之汗，仅中、大玉兹部分部众奉之（俄文维基“博拉特汗”）；陶克之子萨梅克以突厥斯坦为驻地统领中玉兹诸部（约1719—1738年）；博拉特之子阿比勒曼别特继之（1738年），苏丹阿布赉为首要军事首领。该玉兹向俄国宣誓（1740年），向准噶尔（1740年代）与清朝（1757年起）纳贡，自主用兵遣使（V2：纳贡不为不合）。阿布赉统领三玉兹（1771—1781年）为本汗国之一阶段（R2 a）。'
                       + MID_S_ZH + '以“中玉兹汗国”为名（工作名；enwiki作“Jüz”，不设维基数据项）。' + T_A[1] + '俄国与清朝档案及诸汗书信（叶罗费耶娃2014）。'}],
          MID_PH, 'enwiki;' + RU + ';' + EHIST, 'S3-G05-B5 (S181): S176 C054 added under R2 a')
d.add_name(MID, 'alternative', 'Middle Horde', '中帐', source=W, note_en='Middle Horde (Srednyaya Orda) in Russian sources; Orta Zhuz in Kazakh', note_zh='俄文史料称中帐；哈萨克语称奥尔塔玉兹')

# --- Senior jüz (D5 a)
SEN = None
if A5:
    SEN = add('senior', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;KAZ', 'name_en': 'Senior Jüz Khanate', 'name_zh': '大玉兹汗国',
                         'enwiki': 'Jüz', 'founder_en': 'Zholbarys Khan', 'founder_zh': '若勒巴尔斯汗'},
              [{'start': 1718, 'end': 1740, 'certainty': 'probable', 'source': 'enwiki;' + RU + ';' + EHIST,
                'note_en': TAG[0] + 'S176 C053 (R2 a; S181 D5 a): the khanate of the Senior (Great) jüz, the Dulat, Alban, Suan, Jalayir, Qangly and Sary-Uisun tribes of the Chu, Talas and Ili, with its seat at Tashkent. ' + JZ[0]
                           + 'Abdulla, khan at Tashkent since 1712, was followed by his son Zholbarys (from 1720), who ruled Tashkent and the towns of the Chirchik and Angren valleys with the Dulat elder Tole Bi. In 1723 he accepted dependence on the Dzungar ruler for his tribes and Tashkent (e-history.kz) and from 1735 gave a son as hostage; tribute and hostages are no failure (V2), and he kept his own embassies to Russia (1733–1738; Empress Anna confirmed him as a subject, 1738) and his own war, retaking Tashkent and Sayram from the Dzungars with Abylai (1739). '
                           + 'Ends 1740: Zholbarys was killed in a Tashkent mosque by local khojas (5 April 1740); his son Abulgazy was soon removed by the Dzungar overlord (V1), and Tashkent passed to Tole Bi under the Dzungars. Nominal end: 1826 (the last khans of the Senior jüz, Adil and Togai, under Kokand and Tashkent). Labelled Senior Jüz Khanate (a working label; `enwiki` is "Jüz" and no Wikidata item is set). ' + T_A[0] + 'Russian correspondence (Zholbarys\'s letters of 1733–1738) and Central Asian chronicles.',
                'note_zh': TAG[1] + 'S176 C053（R2 a；S181 D5 a）：大玉兹汗国，楚河、塔拉斯河与伊犁河之杜拉特、阿勒班、苏安、札剌亦儿、康里与萨雷乌孙诸部，以塔什干为驻地。' + JZ[1]
                           + '1712年起为塔什干之汗之阿卜杜拉，由其子若勒巴尔斯继之（1720年起），后者与杜拉特长老托列比共治塔什干及奇尔奇克、安格连河谷诸城。1723年其为部众与塔什干接受准噶尔统治者之宗主（e-history.kz），1735年起以子为质；纳贡与质子不为不合（V2），且其自遣使俄国（1733—1738年；安娜女皇1738年确认其为臣民），自主用兵，1739年偕阿布赉自准噶尔手中收复塔什干与赛兰。'
                           + '1740年止：若勒巴尔斯为当地和卓杀于塔什干清真寺（1740年4月5日）；其子阿布勒加齐旋为准噶尔宗主所废（V1），塔什干归准噶尔治下之托列比。名义终止：1826年（大玉兹末代诸汗阿迪勒与托盖，处浩罕与塔什干之下）。以“大玉兹汗国”为名（工作名；enwiki作“Jüz”，不设维基数据项）。' + T_A[1] + '俄国文书（若勒巴尔斯1733—1738年书信）与中亚编年史。'}],
              [P(1718, 1740, 'Abdulla and Zholbarys at Tashkent', '塔什干之阿卜杜拉与若勒巴尔斯',
                 'From Tauke\'s death (1718): Abdulla and then Zholbarys (1720) at Tashkent, the Dzungar invasion and the dependence of 1723, the Ordabasy council (1726), the embassies to Russia (1733–1738), the second Dzungar occupation (1735), the liberation of Tashkent and Sayram with Abylai (1739), until Zholbarys\'s murder (1740).',
                 '自陶克卒（1718年）起：阿卜杜拉、继而若勒巴尔斯（1720年）据塔什干，准噶尔入侵与1723年之依附，奥尔达巴瑟会议（1726年），遣使俄国（1733—1738年），准噶尔再度占领（1735年），偕阿布赉收复塔什干与赛兰（1739年），至若勒巴尔斯遇害（1740年）止。')],
              'enwiki;' + RU + ';' + EHIST, 'S3-G05-B5 (S181): S176 C053 tested and added (D5 a)')
    d.add_name(SEN, 'alternative', 'Great Horde', '大帐', source=W, note_en='Great Horde (Bolshaya Orda) in Russian sources; Uly Zhuz in Kazakh', note_zh='俄文史料称大帐；哈萨克语称乌勒玉兹')

# ------------------------------------------------------------------ 3. spans of the existing polities (D1, D2, D7; second spans after dependency gaps; nominal years in the standard form)
d.set_span(KAZ, 1, start=1465, end=1718, start_precision='', end_precision='', certainty='probable', source='enwiki;' + RU + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Kazakh Khanate of the descendants of Urus Khan. Starts 1465: the sultans Kerei and Janibek, who had left Abu\'l-Khayr\'s Uzbeks for Moghulistan, were raised khans in the Chu valley (the date of the Tarikh-i Rashidi, accepted in Kazakh historiography; Russian historiography dates the khanate from Abu\'l-Khayr\'s death, 1470–1471, and Cliopatria from 1468; the enwiki list gives Kerei from 1456). Under Burunduk and Qasim the Kazakhs held the steppe from the Syr Darya to the Urals; after the civil wars of the 1520s–1530s Haqnazar restored the khanate, Tauekel took Tashkent (1598), and Esim, Jangir and Tauke fought the Oirats and Dzungars; Tauke issued the Zheti Zhargy code. '
                   + 'Ends 1718 (S176 R2 a, standards v1.50): after Tauke\'s and Qaiyp\'s deaths the three jüz became independent khanates, each with its own khan (the Junior, Middle and Senior Jüz Khanates). Nominal end: 1781 (Bolat, Abilmambet and Abylai kept the title of khan of all the Kazakhs at Turkestan, recognised in practice by part of the jüz only; Abylai\'s rule over all three jüz is a phase of the Middle Jüz Khanate). ' + T_A[0] + 'Muhammad Haidar Dughlat\'s Tarikh-i Rashidi (1540s) and the Shaybanid chronicles.',
           note_zh=TAG[1] + '兀鲁思汗后裔之哈萨克汗国。1465年为始：离开阿布勒海尔之乌兹别克而迁往蒙兀儿斯坦之苏丹克烈与贾尼别克于楚河流域被立为汗（《拉失德史》之年代，为哈萨克史学所采；俄国史学以阿布勒海尔卒年1470—1471年为始，Cliopatria自1468年，英文维基汗表作克烈1456年起）。布伦杜克与卡西姆时哈萨克人据锡尔河至乌拉尔之草原；1520—1530年代内战后哈克纳扎尔重振汗国，太乌克勒取塔什干（1598年），叶斯木、让吉尔与陶克抗击瓦剌与准噶尔；陶克颁《七法典》。'
                   + '1718年止（S176 R2 a，标准v1.50）：陶克与卡依普卒后三玉兹成为各有其汗之独立汗国（小玉兹、中玉兹与大玉兹汗国）。名义终止：1781年（博拉特、阿比勒曼别特与阿布赉于突厥斯坦保有全哈萨克之汗号，实际仅部分玉兹奉之；阿布赉统领三玉兹为中玉兹汗国之一阶段）。' + T_A[1] + '穆罕默德·海达尔·杜格拉特《拉失德史》（1540年代）与昔班尼朝编年史。')

BKH_S1_EN = (TAG[0] + 'the Uzbek khanate of Transoxiana under the Shaybanid (1501–1599) and Janid (1599–1785) khans. Starts 1501: Muhammad Shaybani, grandson of Abu\'l-Khayr, who had taken Samarkand and Bukhara in 1500, defeated Babur at Sar-i Pul and retook Samarkand (the end of Timurid Samarkand); he took Tashkent and Ferghana (1503), Khwarazm (1505), Balkh (1506) and Herat (1507), and fell at Merv against Shah Ismail (1510). Under Kuchkunji and his successors the khanate was a confederation of appanages (Samarkand, Bukhara, Tashkent, Balkh) under a supreme khan; Abdullah II, de facto ruler from 1557 and khan from 1583, made Bukhara the capital and took Khorasan and Khwarazm. '
             + 'The Janids, related to the Shaybanids by marriage, followed (1599); the heir\'s appanage at Balkh (Nadr Muhammad, 1612–1642) and the Mughal occupation of Balkh (1646–1647) are phases (S176 C058). After Ubaydullah\'s murder (1711) the khanate broke into principalities (Balkh, Shahrisabz and the eastern beyliks: tested in B6 under R3 a). '
             + ('Interrupted 1740 (S181 D2 a): Nadir Shah crossed the Oxus, received Abu\'l-Fayz\'s submission and annexed the lands south of the river; Abu\'l-Fayz ruled as his vassal while Bukharan troops under Muhammad Rahim served in Nadir\'s wars.' if A2 else
                'Nadir Shah\'s conquest (1740) is counted as overlordship with tribute and troops (S181 D2 b): Abu\'l-Fayz kept his throne and the Manghit ataliq Muhammad Hakim the administration. From 1747 the Manghit ataliqs (Muhammad Rahim, Daniyal) ruled through Janid figurehead khans (title rule v1.10); Muhammad Rahim took the title khan 1756–1758, a reversed assumption that does not split. Ends 1785: Shah Murad, Daniyal\'s son, took the title emir (the Emirate of Bukhara). ' + T_A[0] + 'the Shibani-nama, Hafiz Tanish\'s Sharaf-nama-yi shahi and the Abdullah-nama.'))
BKH_S1_ZH = (TAG[1] + '昔班尼（1501—1599年）与札尼（1599—1785年）诸汗治下之河中乌兹别克汗国。1501年为始：1500年已取撒马尔罕与布哈拉之阿布勒海尔之孙穆罕默德·昔班尼于萨里普勒败巴布尔而复取撒马尔罕（撒马尔罕帖木儿王国告终）；其取塔什干与费尔干纳（1503年）、花剌子模（1505年）、巴尔赫（1506年）与赫拉特（1507年），于梅尔夫战死于沙·伊斯玛仪之手（1510年）。库丘孔吉及其后继者时汗国为大汗统领下之封地联合（撒马尔罕、布哈拉、塔什干、巴尔赫）；1557年起掌实权、1583年即汗位之阿卜杜拉二世以布哈拉为都，取呼罗珊与花剌子模。'
             + '与昔班尼家族联姻之札尼家族继之（1599年）；储君封地巴尔赫（纳德尔·穆罕默德，1612—1642年）与莫卧儿占领巴尔赫（1646—1647年）为阶段（S176 C058）。乌拜杜拉遇刺（1711年）后汗国分裂为诸公国（巴尔赫、沙赫里萨布兹与东部诸伯克领：依R3 a于B6检验）。'
             + ('1740年中断（S181 D2 a）：纳迪尔沙渡阿姆河，受阿布勒法伊兹之降，兼并河南之地；阿布勒法伊兹为其藩臣，穆罕默德·拉希姆所率布哈拉军随纳迪尔征战。' if A2 else
                '纳迪尔沙之征服（1740年）计为纳贡出兵之宗主关系（S181 D2 b）：阿布勒法伊兹保其王位，曼格特阿塔利克穆罕默德·哈基姆主行政。1747年起曼格特诸阿塔利克（穆罕默德·拉希姆、达尼亚尔）借札尼系傀儡汗统治（名号规则v1.10）；穆罕默德·拉希姆1756—1758年称汗，属撤回之称号，不致分立。1785年止：达尼亚尔之子沙·穆拉德称埃米尔（布哈拉酋长国）。' + T_A[1] + '《昔班尼传》、哈菲兹·塔尼什《王者荣誉书》与《阿卜杜拉传》。'))
d.set_span(BKH, 1, start=1501, end=1785, start_precision='', end_precision='', certainty='probable', source='enwiki;zhwiki;' + RU + ';' + CLIO, drop_phases=True,
           note_en=BKH_S1_EN, note_zh=BKH_S1_ZH)
if A2:
    d.add_gap(BKH, last_year=1740, resume_year=1747, source='enwiki;' + KELLER,
              reason_en='S181 D2 a: Nadir Shah\'s suzerainty (1740–1747); the Janid khan and the Manghit ataliqs kept the administration (dependency gap, §3.3a)',
              reason_zh='S181 D2 a：纳迪尔沙之宗主统治（1740—1747年）；札尼系之汗与曼格特诸阿塔利克保有行政（依附中断，§3.3a）',
              note_en='After a dependency gap (1740–1747: Nadir Shah\'s suzerainty; Abu\'l-Fayz kept his throne as Nadir\'s vassal and Muhammad Hakim and his son Muhammad Rahim the administration, while Bukhara\'s troops fought in Nadir\'s wars, §3.3a), the khanate regained its own external action on Nadir\'s murder (1747): Muhammad Rahim killed Abu\'l-Fayz and ruled as ataliq through Janid figurehead khans (title rule v1.10); he took the title khan 1756–1758, a reversed assumption that does not split, and Daniyal followed as ataliq. Ends 1785: Shah Murad, Daniyal\'s son, took the title emir (the Emirate of Bukhara). ' + T_A[0] + 'the Shibani-nama, Hafiz Tanish\'s Sharaf-nama-yi shahi and the Abdullah-nama.',
              note_zh='经依附中断（1740—1747年：纳迪尔沙之宗主统治；阿布勒法伊兹以纳迪尔藩臣身份保其王位，穆罕默德·哈基姆及其子穆罕默德·拉希姆主行政，布哈拉军随纳迪尔征战，§3.3a）后，纳迪尔遇刺（1747年）时汗国复得自主对外之权：穆罕默德·拉希姆杀阿布勒法伊兹，以阿塔利克之名借札尼系傀儡汗统治（名号规则v1.10）；其1756—1758年称汗，属撤回之称号，不致分立，达尼亚尔继为阿塔利克。1785年止：达尼亚尔之子沙·穆拉德称埃米尔（布哈拉酋长国）。' + T_A[1] + '《昔班尼传》、哈菲兹·塔尼什《王者荣誉书》与《阿卜杜拉传》。')

d.set_span(EMB, 1, start=1785, end=1868, start_precision='', end_precision='', certainty='probable', source='enwiki;' + KELLER + ';' + ENC,
           note_en=TAG[0] + 'the emirate of the Manghit dynasty. Starts 1785: on Daniyal\'s death his son Shah Murad abolished the Janid khanate and ruled with the title emir (amir al-mu\'minin; DeWeese), so the Manghit house takes the title for good (title rule v1.10; split kept at 1785, S25). Haydar and Nasrullah held Samarkand, Shahrisabz intermittently and Merv until the Qajars and Khiva contested it; Nasrullah conquered Kokand (1842) and executed the British officers Stoddart and Conolly. '
                   + 'Ends 1868: defeated at Irjar (1866) and on the Zerabulak heights (June 1868), Muzaffar ceded Samarkand and accepted Russian overlordship in the peace of 1868, confirmed as a protectorate in 1873 (I2; Keller: "the Russians made Bukhara their protectorate in 1868"); the emirate kept its internal government under the Russian political agency (dependency gap, §3.3a). ' + T_A[0] + 'Bukharan court histories (Muhammad Ya\'qub, Mirza Shams Bukhari) and Russian and British reports.',
           note_zh=TAG[1] + '曼格特王朝之酋长国。1785年为始：达尼亚尔卒，其子沙·穆拉德废札尼系汗位，以埃米尔（信士之长；德威斯）之号统治，曼格特家族遂永久取得君主称号（名号规则v1.10；分立仍定于1785年，S25）。海达尔与纳斯鲁拉据撒马尔罕，时据沙赫里萨布兹，并据梅尔夫至卡扎尔与希瓦争夺之；纳斯鲁拉征服浩罕（1842年），处死英国军官斯托达特与康诺利。'
                   + '1868年止：穆扎法尔败于伊尔贾尔（1866年）与泽拉布拉克高地（1868年6月），于1868年和约割让撒马尔罕并接受俄国宗主权，1873年确认为保护国（I2；凯勒：“俄国于1868年使布哈拉成为保护国”）；酋长国于俄国政治代表处之下保有内政（依附中断，§3.3a）。' + T_A[1] + '布哈拉宫廷史（穆罕默德·雅库布、米尔扎·沙姆斯·布哈里）与俄英报告。')
d.add_span(EMB, start=1917, end=1920, source='enwiki;' + WS + ';' + KELLER,
           phase={'name_en': 'Alim Khan\'s independence', 'name_zh': '阿利姆汗之独立'},
           note_en='After a dependency gap (1868–1917: the Russian protectorate, under which the emirs Muzaffar, Abdul-Ahad and Alim Khan kept their internal government; S176 §3.3a), the protectorate lapsed with the Russian state: the Provisional Government reaffirmed the emirate\'s independence (1917), the Soviet government renounced the protectorate, and Alim Khan defeated Kolesov\'s Red Guards and the Young Bukharans, after which the RSFSR confirmed Bukhara\'s independence by the agreement of Kyzyl-Tepe (25 March 1918). Ends 1920: the Red Army under Frunze took Bukhara (2 September 1920) and the Bukharan People\'s Soviet Republic was proclaimed. Nominal end: 1921 (Alim Khan held eastern Bukhara from Dushanbe until he fled to Afghanistan). Cliopatria\'s snapshots of 1918–1919 match this span.',
           note_zh='经依附中断（1868—1917年：俄国保护国，其间埃米尔穆扎法尔、阿卜杜勒-阿哈德与阿利姆汗保有内政；S176 §3.3a）后，保护关系随俄国国家瓦解而失效：临时政府重申酋长国独立（1917年），苏维埃政府放弃保护权，阿利姆汗击败科列索夫之赤卫队与青年布哈拉党，其后俄罗斯苏维埃联邦社会主义共和国以克孜勒-捷佩协定确认布哈拉独立（1918年3月25日）。1920年止：伏龙芝所率红军攻取布哈拉（1920年9月2日），布哈拉人民苏维埃共和国成立。名义终止：1921年（阿利姆汗据杜尚别保有东布哈拉，后逃往阿富汗）。Cliopatria之1918—1919年快照与此段相符。')

d.set_span(KHV, 1, start=1511, end=1873, start_precision='', end_precision='', certainty='probable', source='enwiki;' + RU + ';' + IR_CHOR + ';' + KELLER, drop_phases=True,
           note_en=TAG[0] + 'the khanate of Khwarazm (Khiva) under the Arabshahid khans (1511–c. 1728), steppe khans raised by the Uzbek tribal leaders, and the Qongrat dynasty. Starts 1511: the people of Khwarazm expelled Shah Ismail\'s garrison and raised Ilbars, of the Arabshahid branch of the Shaybanids. Bukhara occupied Khwarazm briefly after Avniq\'s death (1538–1539, under two years: noted, no gap). Interrupted 1593: Abdullah II of Bukhara conquered Khwarazm and Haji Muhammad fled to Persia.',
           note_zh=TAG[1] + '阿拉布沙王朝诸汗（1511—约1728年）、乌兹别克部落首领所立之草原诸汗及弘吉剌王朝治下之花剌子模（希瓦）汗国。1511年为始：花剌子模人逐沙·伊斯玛仪之驻军，立昔班尼家族阿拉布沙支之伊尔巴尔斯。阿夫尼克死后布哈拉一度占领花剌子模（1538—1539年，不足两年：仅注明，不设中断）。1593年中断：布哈拉之阿卜杜拉二世征服花剌子模，哈吉·穆罕默德逃往波斯。')
d.add_gap(KHV, last_year=1593, resume_year=1598, source='enwiki;' + RU,
          reason_en='S181: Abdullah II of Bukhara conquered Khwarazm (1593); Haji Muhammad returned on Abdullah\'s death (1598)',
          reason_zh='S181：布哈拉之阿卜杜拉二世征服花剌子模（1593年）；阿卜杜拉卒后哈吉·穆罕默德归国（1598年）',
          note_en='After a gap (1593–1598: the Bukharan conquest of Khwarazm, the khan in exile in Persia), Haji Muhammad returned on Abdullah II\'s death (1598) and restored the same Arabshahid khanate within the 25 years of §3.3; his son Arab Muhammad moved the capital to Khiva as the western branch of the Oxus dried up, and Abu al-Ghazi Bahadur defeated the Kalmyks and Bukhara and wrote the Shajara-i Turk. Bukhara\'s choice of two khans of the house (from 1695) is investiture of princes of the house. Interrupted 1740: Nadir Shah took Khiva and beheaded Ilbars II.',
          note_zh='经中断（1593—1598年：布哈拉征服花剌子模，汗流亡波斯）后，阿卜杜拉二世卒（1598年）时哈吉·穆罕默德归国，于§3.3之二十五年内恢复同一阿拉布沙汗国；因阿姆河西支干涸，其子阿拉伯·穆罕默德迁都希瓦，阿布勒加齐·巴哈杜尔败卡尔梅克与布哈拉，著《突厥世系》。布哈拉自1695年起择立王室二人为汗，属对家族王子之册封。1740年中断：纳迪尔沙取希瓦，斩伊尔巴尔斯二世。')
d.add_gap(KHV, last_year=1740, resume_year=1747, source='enwiki;' + IR_CHOR + ';' + RU,
          reason_en='S181: Nadir Shah\'s occupation of Khiva (1740–1747): khans of his choice (Tahir, a Janid of Bukhara; Abu Muhammad) with a Persian garrison (V1)',
          reason_zh='S181：纳迪尔沙占领希瓦（1740—1747年）：其所立之汗（布哈拉札尼家族之塔希尔；阿布·穆罕默德）与波斯驻军（V1）',
          note_en='After a gap (1740–1747: Nadir Shah\'s occupation; enwiki "except for a period of Afsharid occupation … between 1740 and 1746"; the khans of his choice and the brief seizure by the Kazakh Nurali, 1741–1742, are not stored), the khanate resumed on Nadir\'s murder (1747) under the Kazakh sultan Ghaib, summoned by the Uzbek begs; from c. 1763 the Qongrat inaqs Muhammad Amin and Avaz held power through steppe khans (title rule v1.10), and Eltuzar took the title khan in 1804 (the split kept inside the polity, S25). Muhammad Rahim I and Allah Quli took the lower delta, Merv and Sarakhs; after Muhammad Amin fell before Sarakhs (1855) the Turkmen rebellion lasted to 1867. '
                  + 'Ends 1873: von Kaufman took Khiva (10 June 1873) and the treaty of Gandumian (12 August 1873) made the khanate a Russian protectorate (I2); Muhammad Rahim II kept the internal government (dependency gap, §3.3a). ' + T_A[0] + 'the court histories of Munis and Agahi (Firdaws al-iqbal) and Abu al-Ghazi\'s works.',
          note_zh='经中断（1740—1747年：纳迪尔沙之占领；英文维基“除1740至1746年阿夫沙尔占领期外”；其所立之汗及哈萨克努拉利1741—1742年之短暂据城不予存录）后，纳迪尔遇刺（1747年）时汗国恢复，由乌兹别克诸伯克召来之哈萨克苏丹盖卜即位；约1763年起弘吉剌伊纳克穆罕默德·阿敏与阿瓦兹借草原诸汗掌权（名号规则v1.10），伊勒图泽尔1804年称汗（分立保留于政权之内，S25）。穆罕默德·拉希姆一世与阿拉·库利取下游三角洲、梅尔夫与萨拉赫斯；穆罕默德·阿明于萨拉赫斯城下阵亡（1855年）后土库曼叛乱延续至1867年。'
                  + '1873年止：考夫曼取希瓦（1873年6月10日），甘杜米扬条约（1873年8月12日）使汗国成为俄国保护国（I2）；穆罕默德·拉希姆二世保有内政（依附中断，§3.3a）。' + T_A[1] + '穆尼斯与阿伽希之宫廷史（《幸福乐园》）与阿布勒加齐著作。')
d.add_span(KHV, start=1917, end=1920, source='enwiki;' + FOTW_KH + ';' + KELLER,
           phase={'name_en': 'Junaid Khan and the last Qongrats', 'name_zh': '朱奈德汗与末代弘吉剌汗'},
           note_en='After a dependency gap (1873–1917: the Russian protectorate, under which Muhammad Rahim II and Isfandiyar kept their internal government; S176 §3.3a), the protectorate lapsed with the Russian state and the khanate proclaimed its independence (1917; FOTW after Franciae Vexilla), recognised by the Provisional Government and the RSFSR (S176 C079). The Yomut chief Junaid Khan seized Khiva (January 1918), had Isfandiyar killed (October 1918) and ruled through his brother Sayid Abdullah (Keller). Ends 1920: the Young Khivans and the Red Army defeated Junaid and Sayid Abdullah abdicated (2 February 1920); the Khorezm People\'s Soviet Republic followed. Cliopatria\'s snapshots of 1918–1919 match this span.',
           note_zh='经依附中断（1873—1917年：俄国保护国，其间穆罕默德·拉希姆二世与伊斯凡迪亚尔保有内政；S176 §3.3a）后，保护关系随俄国国家瓦解而失效，汗国宣布独立（1917年；FOTW引《法国旗帜》），获临时政府与俄罗斯苏维埃联邦社会主义共和国承认（S176 C079）。约穆特部首领朱奈德汗夺取希瓦（1918年1月），杀伊斯凡迪亚尔（1918年10月），借其弟赛义德·阿卜杜拉统治（凯勒）。1920年止：青年希瓦党与红军击败朱奈德，赛义德·阿卜杜拉退位（1920年2月2日）；其后为花剌子模人民苏维埃共和国。Cliopatria之1918—1919年快照与此段相符。')

d.set_span(KOK, 1, start=1709, end=KOK_END, start_precision='', end_precision='', certainty='probable', source='enwiki;' + IR_KOK + ';' + RU + ';' + SCH,
           note_en=TAG[0] + 'the khanate of the Ming Uzbeks in the Ferghana valley. Starts 1709: Shahrukh Biy, chief of the Ming, founded the fortress of Eski Qurghan near Kokand and broke from Bukhara (Iranica). The biys held off the Dzungars (1745; Baba Biy, enthroned by them for a year, c. 1752–1753, is stored with a note), entered relations with the Qing (Irdana) and fought Bukhara over Ura-Tyube; Alim took the title khan, built a standing army of highlanders and took Khujand (1805–1806) and Tashkent (1808–1810); Umar took Turkestan (1816) and Madali extended the khanate to the Pamirs and Semirechye. The Bukharan occupation of 1842 lasted about ten weeks (noted, no gap). '
                   + ('Ends 1868 (S181 D1 a): after the loss of Tashkent (1865) and Khujand (1866), Khudayar Khan accepted the trade treaty of January 1868 imposed by von Kaufman, which reduced the khanate to a "de facto Russian protectorate" (Iranica; enwiki "effectively reduced Kokand to a vassal"). Nominal end: 1876 (after the rising of 1875–1876 against Khudayar and Russia, the khanate was annexed as Fergana Province by the edict of February 1876). Schuyler (1876) doubted that the treaty made Kokand a vassal (switch D1 b). '
                    if A1 else 'Ends 1876 (S181 D1 b): the trade treaty of 1868 was commercial (Schuyler: the impression of a "perfectly vassal position … is far from being the case"), and the khanate fought its own war with Russia in the rising of 1875–1876 under Nasruddin and the pretender Pulad, until Skobelev\'s winter campaign and the annexation as Fergana Province (February 1876). ')
                   + T_A[0] + 'the Kokand chronicles (Muntakhab al-tawarikh, Tarikh-i Shahrukhi) and Qing records.',
           note_zh=TAG[1] + '费尔干纳河谷明格部乌兹别克之汗国。1709年为始：明格部首领沙赫鲁赫·比于浩罕附近筑旧堡，脱离布哈拉（伊朗百科）。诸比抵御准噶尔（1745年；准噶尔所立约一年之巴巴·比，约1752—1753年，附注存录），与清朝建立关系（伊尔达纳），与布哈拉争乌拉秋别；阿里木称汗，以山民建常备军，取忽毡（1805—1806年）与塔什干（1808—1810年）；乌马尔取突厥斯坦（1816年），马达里拓地至帕米尔与七河。1842年布哈拉之占领约十周（仅注明，不设中断）。'
                   + ('1868年止（S181 D1 a）：失塔什干（1865年）与忽毡（1866年）后，胡达雅尔汗接受考夫曼所迫之1868年1月贸易条约，汗国沦为“事实上之俄国保护国”（伊朗百科；英文维基“实际使浩罕沦为附庸”）。名义终止：1876年（1875—1876年反胡达雅尔与俄国之起义后，1876年2月敕令将汗国并为费尔干纳省）。斯凯勒（1876年）不以条约使浩罕成为附庸（开关D1 b）。'
                    if A1 else '1876年止（S181 D1 b）：1868年条约为商约（斯凯勒：“完全附庸之印象……与事实相去甚远”），汗国于1875—1876年纳斯尔丁与觊觎者普拉德领导之起义中自与俄国交战，至斯科别列夫冬季战役及并为费尔干纳省（1876年2月）止。')
                   + T_A[1] + '浩罕编年史（《史选》《沙赫鲁赫史》）与清朝档案。')

d.set_span(TSH, 1, start=1784, end=1808, start_precision='', end_precision='', certainty='probable', source='enwiki;' + RU + ';' + IR_KOK,
           note_en=TAG[0] + 'the Tashkent state of Yunus Khoja and his sons. Starts 1784: in the fighting of the four quarters (daha) of Tashkent the Sheikhantaur hakim Yunus Khoja, of the Khovendi Tahur khoja family, won with Kazakh support and was proclaimed ruler of the city (wali; he styled himself ishan), abolishing the four hakims; he subdued Chimkent, Sayram, Turkestan and much of the Senior jüz (1798), coined copper in his own name, sent embassies to Russia and defeated Kokand on the Karasu (1799), but was routed at Punkan (1801). '
                   + 'Ends 1808: after four Kokandi invasions Umar Beg forced Hamid Khoja to accept vassalage (1807), and Alim Khan took the city and ruled it through a beglerbegi (1808; Iranica dates the conquest 1224/1809–1810). ' + T_A[0] + 'the reports of the Russian envoys Telyatnikov and Pospelov and the Kokand chronicles.',
           note_zh=TAG[1] + '尤努斯·和卓及其诸子之塔什干国。1784年为始：塔什干四区（达哈）相争中，霍文迪·塔胡尔和卓家族之谢赫汉陶尔哈基姆尤努斯·和卓借哈萨克之助获胜，被推为城主（瓦利；自称伊禅），废四哈基姆之制；其征服奇姆肯特、赛兰、突厥斯坦及大玉兹大部（1798年），以己名铸铜钱，遣使俄国，于卡拉苏败浩罕（1799年），然于蓬坎大败（1801年）。'
                   + '1808年止：浩罕四度入侵后乌马尔·伯克迫哈米德·和卓称臣（1807年），阿里木汗取其城并以别克列尔别吉治之（1808年；伊朗百科系于1224/1809—1810年）。' + T_A[1] + '俄国使者捷利亚特尼科夫与波斯佩洛夫之报告及浩罕编年史。')

d.set_span(KEN, 1, start=1841, end=1847, start_precision='', end_precision='', certainty='probable', source='enwiki;' + RU,
           note_en=TAG[0] + 'Kenesary\'s rising and khanate. Starts 1841: Kenesary, Abylai\'s grandson, in revolt against Russian rule since 1837, was proclaimed khan by the clans of the three jüz (September 1841); he set up a council, collected taxes (zaket), appointed his own officials and fought the Russian forts and Kokand. Ends 1847: driven south to Semirechye, he attacked the Kyrgyz and was defeated and killed by Ormon Khan near Tokmok (April 1847). Labelled Kazakh Khanate with the qualifier Kenesary (S176). ' + T_A[0] + 'first contemporary record 1841 (Russian official correspondence).',
           note_zh=TAG[1] + '克涅萨雷之起义与汗国。1841年为始：1837年起反抗俄国统治之阿布赉之孙克涅萨雷被三玉兹诸部推为汗（1841年9月）；其设议事会，征收扎克特税，任命官员，与俄国诸堡及浩罕交战。1847年止：被逐至七河后攻吉尔吉斯，于托克马克附近为奥尔蒙汗所败杀（1847年4月）。以“哈萨克汗国”加限定词“克涅萨雷”为名（S176）。' + T_A[1] + '最早同时代记载为1841年（俄国官方文书）。')

d.set_span(KKY, 1, start=1842, end=KKY_END, start_precision='', end_precision='', certainty='probable', source='enwiki;' + WS,
           note_en=TAG[0] + 'the khanate of the northern Kyrgyz. Starts 1842: as Bukhara\'s conquest shook Kokand, a kurultai near Kochkor raised the Sarybagysh chief Ormon Niyazbek uulu khan of the northern Kyrgyz tribes (summer 1842; the enwiki lead gives 1841); he issued a code (the Ormon ukuu), kept a guard, destroyed the Kokand forts on the Issyk-Kul and Naryn (1842–1843), took Bishkek (1844), defeated and killed Kenesary (1847) and sent envoys to Russia. '
                   + ('Ends 1854 (S181 D7 a): Ormon was captured and killed in his war with the Bugu, and the confederation disintegrated (WorldStatesmen: "disintegrated 1854"; enwiki "Ormon Khan": the khanate collapsed on his death); the Bugu became Russian subjects (1855). Nominal end: 1867 (his son Umetaaly, a disputed khan of the Sarybagysh remnant, submitted to Russia). '
                    if A7 else 'Ends 1867 (S181 D7 b): Ormon was killed in his war with the Bugu (1854) and his son Umetaaly led the fragmented khanate, resisting Russia (1863), until he submitted to Severtsov (autumn 1867). ')
                   + T_A[0] + 'Russian official records (Ormon\'s letter to Nicholas I, 1852) and the accounts of Semyonov and Valikhanov.',
           note_zh=TAG[1] + '北吉尔吉斯之汗国。1842年为始：布哈拉征服动摇浩罕之际，科奇科尔附近之忽里台推萨雷巴格什部首领奥尔蒙·尼亚兹别克乌卢为北吉尔吉斯诸部之汗（1842年夏；英文维基导言作1841年）；其颁法典（奥尔蒙法），置亲卫，毁浩罕于伊塞克湖与纳伦之诸堡（1842—1843年），取比什凯克（1844年），败杀克涅萨雷（1847年），并遣使俄国。'
                   + ('1854年止（S181 D7 a）：奥尔蒙于对布古部之战中被擒杀，联盟瓦解（WorldStatesmen：“1854年瓦解”；英文维基“奥尔蒙汗”：其死后汗国崩溃）；布古部成为俄国臣民（1855年）。名义终止：1867年（其子乌梅塔利为萨雷巴格什残部之有争议之汗，后降俄）。'
                    if A7 else '1867年止（S181 D7 b）：奥尔蒙于对布古部之战中被杀（1854年），其子乌梅塔利统领分裂之汗国，抗俄（1863年），至1867年秋向谢韦尔佐夫投降。')
                   + T_A[1] + '俄国官方档案（奥尔蒙致尼古拉一世书，1852年）与谢苗诺夫、瓦利汉诺夫之记述。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(KAZ, [P(1465, 1511, 'Kerei, Janibek and Burunduk', '克烈、贾尼别克与布伦杜克',
           'From the raising of Kerei and Janibek (1465): the gathering of the Uzbek-Kazakhs in Moghulistan, the war with Abu\'l-Khayr\'s heirs and with Muhammad Shaybani over the Syr Darya towns, Burunduk\'s khanate, until Qasim took the supreme title (1511).',
           '自克烈与贾尼别克被立（1465年）起：乌兹别克-哈萨克人聚于蒙兀儿斯坦，与阿布勒海尔后裔及穆罕默德·昔班尼争锡尔河诸城，布伦杜克之汗国，至卡西姆取大汗之号（1511年）止。'),
         P(1511, 1538, 'Qasim Khan and the civil wars', '卡西姆汗与内战',
           'From Qasim\'s accession (1511): his rule from the Syr Darya to the Urals, the embassy of Vasili III, his death (1518), the civil wars of Muhammad (Mamash), Tahir, Ahmed, Buidash and Toghym against the Nogais and Moghuls, until Haqnazar\'s accession (1538).',
           '自卡西姆即位（1511年）起：其统治自锡尔河至乌拉尔，瓦西里三世遣使，其卒（1518年），穆罕默德（马马什）、塔希尔、艾哈迈德、布达什与托吉姆之内战及与诺盖、蒙兀儿之战，至哈克纳扎尔即位（1538年）止。'),
         P(1538, 1598, 'Haqnazar to Tauekel', '哈克纳扎尔至太乌克勒',
           'From Haqnazar\'s accession (1538): the subjection of the Nogais and the Bashkirs, the wars with Moghulistan, Shygai, Tauekel\'s alliance and break with Abdullah II of Bukhara, the embassy to Moscow (1594), until Tauekel took Tashkent and Samarkand (1598).',
           '自哈克纳扎尔即位（1538年）起：征服诺盖与巴什基尔，与蒙兀儿斯坦交战，斯盖，太乌克勒与布哈拉之阿卜杜拉二世结盟而复决裂，遣使莫斯科（1594年），至太乌克勒取塔什干与撒马尔罕（1598年）止。'),
         P(1598, 1652, 'Esim and Jangir', '叶斯木与让吉尔',
           'From Esim\'s accession (1598): the peace with Bukhara and the Kazakh hold on Tashkent and Turkestan, the rivalry with Tursun Muhammad of Tashkent (to 1627), the Oirat wars, Jangir\'s victory at Orbulaq (1643), until his death in battle with the Dzungars (1652).',
           '自叶斯木即位（1598年）起：与布哈拉议和，哈萨克据塔什干与突厥斯坦，与塔什干之图尔孙·穆罕默德争衡（至1627年），与瓦剌交战，让吉尔于奥尔布拉克之胜（1643年），至其于准噶尔之战阵亡（1652年）止。'),
         P(1652, 1718, 'Batyr and Tauke', '巴特尔与陶克',
           'From Batyr\'s accession (1652): the Dzungar wars under Sengge and Galdan, Tauke\'s rule from Turkestan with the council of biys, the Zheti Zhargy code, the Dzungar raids of 1708, Tauke\'s death (1715) and Qaiyp, until the jüz became separate khanates (1718).',
           '自巴特尔即位（1652年）起：僧格与噶尔丹时期之准噶尔战争，陶克以突厥斯坦为驻地与诸比议政，《七法典》，1708年准噶尔袭掠，陶克卒（1715年）与卡依普，至诸玉兹成为各自之汗国（1718年）止。')],
   src='enwiki;' + RU)
BKH_PH = [P(1501, 1510, 'Muhammad Shaybani', '穆罕默德·昔班尼',
            'Short phase: the founder\'s ten years of conquest are a mandatory boundary before the appanage khanate. From Sar-i Pul (1501): Tashkent and Ferghana (1503), Khwarazm (1505), Balkh (1506) and Herat (1507), the war with the Kazakhs, until his death at Merv against Shah Ismail (1510).',
            '短阶段：创业者十年之征服为分封汗国前之必要界线。自萨里普勒（1501年）起：塔什干与费尔干纳（1503年），花剌子模（1505年），巴尔赫（1506年）与赫拉特（1507年），与哈萨克交战，至其于梅尔夫战死于沙·伊斯玛仪（1510年）止。'),
          P(1510, 1557, 'The appanage khans', '分封诸汗',
            'From Muhammad Shaybani\'s death (1510): the Safavid and Timurid offensive, Babur\'s second Samarkand and Ghazdewan (1512), Kuchkunji\'s supreme khanate and the kurultai\'s division of appanages, Ubaydullah\'s wars in Khorasan (Jam 1528) and his occupation of Khwarazm (1538–1539), until Abdullah took Bukhara (1557).',
            '自穆罕默德·昔班尼卒（1510年）起：萨非与帖木儿王公之反攻，巴布尔二取撒马尔罕与吉日杜万之战（1512年），库丘孔吉之大汗位与忽里台分封，乌拜杜拉征呼罗珊（贾姆之战1528年）及占领花剌子模（1538—1539年），至阿卜杜拉取布哈拉（1557年）止。'),
          P(1557, 1599, 'Abdullah II', '阿卜杜拉二世',
            'From Abdullah\'s capture of Bukhara (1557): the reign of his father Iskandar in his name, the reunion of the appanages, Bukhara as the capital (1562), the conquest of Badakhshan, Herat (1588) and Khwarazm (1593), Abdullah\'s khanate from 1583, until the end of the Shaybanids (1599).',
            '自阿卜杜拉取布哈拉（1557年）起：其父伊斯坎达尔以其名义在位，统一诸封地，定都布哈拉（1562年），征服巴达赫尚、赫拉特（1588年）与花剌子模（1593年），1583年起阿卜杜拉即汗位，至昔班尼王朝告终（1599年）止。'),
          P(1599, 1645, 'The first Janids', '札尼王朝前期',
            'From Baqi Muhammad\'s victory (1599): Jani Muhammad and Baqi Muhammad\'s reforms, Vali Muhammad, Imam Quli\'s long reign with Nadr Muhammad at Balkh, the madrasas of the Registan (Sher-Dor, 1619–1636), until Nadr Muhammad\'s deposition (1645).',
            '自巴基·穆罕默德获胜（1599年）起：札尼·穆罕默德与巴基·穆罕默德之改革，瓦利·穆罕默德，伊玛目·库利长期在位而纳德尔·穆罕默德镇巴尔赫，雷吉斯坦诸经学院（希尔多尔，1619—1636年），至纳德尔·穆罕默德被废（1645年）止。'),
          P(1645, 1711, 'Abd al-Aziz to Ubaydullah', '阿卜杜勒-阿齐兹至乌拜杜拉',
            'From Abd al-Aziz\'s accession (1645): the Mughal occupation of Balkh (1646–1647), the Khivan raids of Abu al-Ghazi and Anusha, Subhan Quli at Balkh and Bukhara, Ubaydullah\'s reforms, until his murder (1711).',
            '自阿卜杜勒-阿齐兹即位（1645年）起：莫卧儿占领巴尔赫（1646—1647年），希瓦之阿布勒加齐与阿努沙来袭，苏布汉·库利据巴尔赫与布哈拉，乌拜杜拉之改革，至其遇刺（1711年）止。')]
if A2:
    BKH_PH += [P(1711, 1740, 'Abu\'l-Fayz and the Manghit ataliqs', '阿布勒法伊兹与曼格特诸阿塔利克',
                 'From Abu\'l-Fayz\'s accession (1711): the break-up into principalities, the Manghit ataliqs Khudayar and Muhammad Hakim, the Kazakh flight from the Dzungars into Transoxiana (1723), until Nadir Shah crossed the Oxus (1740).',
                 '自阿布勒法伊兹即位（1711年）起：汗国分裂为诸公国，曼格特阿塔利克胡达雅尔与穆罕默德·哈基姆，哈萨克人避准噶尔而入河中（1723年），至纳迪尔沙渡阿姆河（1740年）止。'),
               P(1747, 1785, 'The Manghit ataliqs', '曼格特诸阿塔利克',
                 'From Nadir\'s murder (1747): Muhammad Rahim\'s rule through Janid figureheads, his conquests of Hisar, Shahrisabz and Ura-Tyube, his title of khan (1756–1758), Daniyal\'s ataliqate under Abu\'l-Ghazi Khan, until Shah Murad took the title emir (1785).',
                 '自纳迪尔遇刺（1747年）起：穆罕默德·拉希姆借札尼系傀儡统治，征服希萨尔、沙赫里萨布兹与乌拉秋别，其称汗（1756—1758年），阿布勒加齐汗时达尼亚尔任阿塔利克，至沙·穆拉德称埃米尔（1785年）止。')]
else:
    BKH_PH += [P(1711, 1747, 'Abu\'l-Fayz and Nadir Shah', '阿布勒法伊兹与纳迪尔沙',
                 'From Abu\'l-Fayz\'s accession (1711): the break-up into principalities, the Manghit ataliqs, the Kazakh flight into Transoxiana (1723), Nadir Shah\'s overlordship (1740), until Abu\'l-Fayz\'s murder (1747).',
                 '自阿布勒法伊兹即位（1711年）起：汗国分裂为诸公国，曼格特诸阿塔利克，哈萨克人逃入河中（1723年），纳迪尔沙之宗主权（1740年），至阿布勒法伊兹遇刺（1747年）止。'),
               P(1747, 1785, 'The Manghit ataliqs', '曼格特诸阿塔利克',
                 'From Abu\'l-Fayz\'s murder (1747): Muhammad Rahim\'s rule through Janid figureheads, his conquests, his title of khan (1756–1758), Daniyal\'s ataliqate under Abu\'l-Ghazi Khan, until Shah Murad took the title emir (1785).',
                 '自阿布勒法伊兹遇刺（1747年）起：穆罕默德·拉希姆借札尼系傀儡统治，其征服，其称汗（1756—1758年），阿布勒加齐汗时达尼亚尔任阿塔利克，至沙·穆拉德称埃米尔（1785年）止。')]
rp(BKH, BKH_PH, src='enwiki;zhwiki;' + RU)
rp(EMB, [P(1785, 1826, 'Shah Murad and Haydar', '沙·穆拉德与海达尔',
           'From Shah Murad\'s assumption of the emirate (1785): his religious and fiscal reforms, the war with the Afghans over Merv and Balkh, Haydar\'s accession (1799/1800) and his wars with Kokand and Khiva, until his death (1826).',
           '自沙·穆拉德称埃米尔（1785年）起：其宗教与财政改革，与阿富汗争梅尔夫与巴尔赫，海达尔即位（1799/1800年）及其与浩罕、希瓦之战，至其卒（1826年）止。'),
         P(1826, 1860, 'Nasrullah', '纳斯鲁拉',
           'From the succession war on Haydar\'s death (1826): Nasrullah\'s accession (1827), the reduction of the Uzbek begs, the conquest of Kokand (1842) and the execution of Stoddart and Conolly (1842), the wars over Shahrisabz, until his death (1860).',
           '自海达尔卒后之继承战争（1826年）起：纳斯鲁拉即位（1827年），压服乌兹别克诸伯克，征服浩罕（1842年），处死斯托达特与康诺利（1842年），争夺沙赫里萨布兹，至其卒（1860年）止。'),
         P(1860, 1868, 'Muzaffar and the Russian war', '穆扎法尔与对俄战争',
           'Short phase: the eight years of war with Russia end the independent emirate. From Muzaffar\'s accession (1860): the restoration of Khudayar at Kokand (1865), the defeat at Irjar (1866), the loss of Jizzakh and Ura-Tyube, until the fall of Samarkand and the peace (1868).',
           '短阶段：对俄八年之战终结独立之酋长国。自穆扎法尔即位（1860年）起：扶胡达雅尔复位浩罕（1865年），伊尔贾尔之败（1866年），失吉扎克与乌拉秋别，至撒马尔罕陷落与议和（1868年）止。'),
         P(1917, 1920, 'Alim Khan\'s independence', '阿利姆汗之独立',
           'Short phase: the restored emirate lasted three years. From the lapse of the protectorate (1917): Alim Khan\'s reform manifesto, Kolesov\'s campaign and the agreement of Kyzyl-Tepe (1918), the emir\'s support of the Basmachi, until the Red Army took Bukhara (1920).',
           '短阶段：恢复之酋长国仅存三年。自保护关系失效（1917年）起：阿利姆汗之改革宣言，科列索夫之役与克孜勒-捷佩协定（1918年），埃米尔支持巴斯马奇，至红军攻取布哈拉（1920年）止。')],
   src='enwiki;' + KELLER)
rp(KHV, [P(1511, 1593, 'The Arabshahids at Urgench', '玉龙杰赤之阿拉布沙王朝',
           'From the expulsion of the Safavid garrison (1511): Ilbars I and the raids on Khorasan, the feuds of the Arabshahid princes, the Bukharan invasion of 1538, Haji Muhammad\'s long reign and Jenkinson\'s visit (1558), until Abdullah II\'s conquest (1593).',
           '自驱逐萨非驻军（1511年）起：伊尔巴尔斯一世与袭掠呼罗珊，阿拉布沙诸王子之世仇，1538年布哈拉入侵，哈吉·穆罕默德长期在位与詹金森来访（1558年），至阿卜杜拉二世之征服（1593年）止。'),
         P(1598, 1663, 'Khiva as the capital', '以希瓦为都',
           'From Haji Muhammad\'s return (1598): the drying of the Daryaliq and the move to Khiva under Arab Muhammad, the Cossack and Kalmyk raids, Isfandiyar, Abu al-Ghazi Bahadur\'s victories over the Kalmyks and Bukhara and his histories, until his abdication (1663).',
           '自哈吉·穆罕默德归国（1598年）起：达里亚利克河干涸，阿拉伯·穆罕默德迁都希瓦，哥萨克与卡尔梅克来袭，伊斯凡迪亚尔，阿布勒加齐·巴哈杜尔败卡尔梅克与布哈拉并著史，至其退位（1663年）止。'),
         P(1663, 1740, 'Anusha to Ilbars II', '阿努沙至伊尔巴尔斯二世',
           'From Anusha\'s accession (1663): his attacks on Bukhara, his blinding (1685), the khans chosen by Bukhara, Shir Ghazi and the destruction of Bekovich-Cherkassky\'s expedition (1717), Ilbars II, until Nadir Shah took Khiva (1740).',
           '自阿努沙即位（1663年）起：其攻布哈拉，被刺瞎（1685年），布哈拉所择之汗，希尔·加齐与歼灭别科维奇-切尔卡斯基远征军（1717年），伊尔巴尔斯二世，至纳迪尔沙取希瓦（1740年）止。'),
         P(1747, 1763, 'The steppe khans after Nadir', '纳迪尔之后之草原诸汗',
           'From Ghaib\'s accession (1747): the khans summoned from the Kazakh and Karakalpak steppe by the Uzbek begs, Ghaib\'s expulsion, Timur Ghazi and the Yomut raids, until the Qongrat Muhammad Amin became inaq (c. 1763).',
           '自盖卜即位（1747年）起：乌兹别克诸伯克自哈萨克与卡拉卡尔帕克草原召来之诸汗，盖卜被逐，帖木儿·加齐与约穆特袭掠，至弘吉剌部穆罕默德·阿敏为伊纳克（约1763年）止。'),
         P(1763, 1804, 'The Qongrat inaqs', '弘吉剌诸伊纳克',
           'From Muhammad Amin\'s rise as inaq (c. 1763): the steppe khans as figureheads, the defeat of the Yomuts (1770) and of Bukhara (1782), Avaz Inaq and the delta rising (1793), until Eltuzar took the title khan (1804).',
           '自穆罕默德·阿敏任伊纳克（约1763年）起：草原诸汗为傀儡，败约穆特（1770年）与布哈拉（1782年），阿瓦兹伊纳克与三角洲之乱（1793年），至伊勒图泽尔称汗（1804年）止。'),
         P(1804, 1855, 'The Qongrat khans to Muhammad Amin', '弘吉剌诸汗至穆罕默德·阿明',
           'From Eltuzar\'s accession (1804): Muhammad Rahim I\'s conquest of the delta, Allah Quli\'s campaigns to Merv and Sarakhs, the failed Russian expedition of 1839–1840, Muhammad Amin\'s wars with the Tekke and Persia, until his death before Sarakhs (1855).',
           '自伊勒图泽尔即位（1804年）起：穆罕默德·拉希姆一世征服三角洲，阿拉·库利征梅尔夫与萨拉赫斯，俄国1839—1840年远征失败，穆罕默德·阿明与帖克部及波斯交战，至其于萨拉赫斯城下阵亡（1855年）止。'),
         P(1855, 1873, 'The Turkmen rebellion and the Russian conquest', '土库曼叛乱与俄国征服',
           'From Muhammad Amin\'s death (1855): the khans killed by the Turkmens, Sayyid Muhammad, the Ignatiev mission (1858) and Vámbéry\'s visit (1863), Muhammad Rahim II, until von Kaufman\'s campaign and the treaty of Gandumian (1873).',
           '自穆罕默德·阿明阵亡（1855年）起：数汗为土库曼人所杀，赛义德·穆罕默德，伊格纳季耶夫使团（1858年）与万贝里来访（1863年），穆罕默德·拉希姆二世，至考夫曼远征与甘杜米扬条约（1873年）止。'),
         P(1917, 1920, 'Junaid Khan and the last Qongrats', '朱奈德汗与末代弘吉剌汗',
           'Short phase: the restored khanate lasted three years. From the proclamation of independence (1917): Junaid Khan\'s seizure of Khiva (1918), the murder of Isfandiyar, Sayid Abdullah under Junaid, the Young Khivan rising and the Red Army, until Sayid Abdullah\'s abdication (1920).',
           '短阶段：恢复之汗国仅存三年。自宣布独立（1917年）起：朱奈德汗夺取希瓦（1918年），伊斯凡迪亚尔遇害，朱奈德治下之赛义德·阿卜杜拉，青年希瓦党起事与红军，至赛义德·阿卜杜拉退位（1920年）止。')],
   src='enwiki;' + RU)
KOK_PH = [P(1709, 1751, 'Shahrukh Biy and his sons', '沙赫鲁赫·比及其诸子',
            'From Shahrukh\'s fortress near Kokand (1709): Abd al-Rahim\'s campaigns to Khujand and Samarkand, Abd al-Karim\'s new capital at Kokand (1740), the Dzungar invasions and the siege of Kokand (1745), until Abd al-Karim\'s death (1751).',
            '自沙赫鲁赫于浩罕附近筑堡（1709年）起：阿卜杜勒-拉希姆征忽毡与撒马尔罕，阿卜杜勒-卡里姆以浩罕为新都（1740年），准噶尔入侵与浩罕之围（1745年），至阿卜杜勒-卡里姆卒（1751年）止。'),
          P(1751, 1799, 'Irdana and Narbuta', '伊尔达纳与纳尔布塔',
            'From Irdana\'s accession (1751): Baba Biy set up by the Dzungars (c. 1752–1753), relations with the Qing after their conquest of Kashgaria (1759), the wars over Ura-Tyube and Tashkent, Narbuta\'s reign and his defeat by Tashkent (1799), until his death (1799).',
            '自伊尔达纳即位（1751年）起：准噶尔所立之巴巴·比（约1752—1753年），清朝征服喀什噶尔后与之建立关系（1759年），争乌拉秋别与塔什干，纳尔布塔在位及其败于塔什干（1799年），至其卒（1799年）止。'),
          P(1799, 1842, 'Alim, Umar and Madali', '阿里木、乌马尔与马达里',
            'From Alim\'s accession (1799): the standing army of highlanders and the title of khan, the conquest of Khujand and Tashkent, Umar\'s court and the capture of Turkestan (1816), Madali\'s expansion to the Pamirs and Semirechye and his support of the Kashgar khojas, until the Bukharan conquest (1842).',
            '自阿里木即位（1799年）起：山民常备军与汗号，征服忽毡与塔什干，乌马尔之宫廷与取突厥斯坦（1816年），马达里拓地至帕米尔与七河并支持喀什噶尔和卓，至布哈拉之征服（1842年）止。'),
          P(1842, 1868 if A1 else 1868, 'Civil wars and the Russian conquest', '内战与俄国征服',
            'From the liberation from Bukhara (1842): Shir Ali, the Qipchaq regency of Musulmonqul (1844–1852), Khudayar\'s reigns and Malla Khan, the Kyrgyz secession under Ormon, the loss of Ak-Mechet (1853), Alimqul\'s regency and death at Tashkent (1865), until the treaty of 1868.',
            '自摆脱布哈拉（1842年）起：希尔·阿里，钦察部穆苏尔曼库尔摄政（1844—1852年），胡达雅尔数度在位与马拉汗，奥尔蒙治下吉尔吉斯分离，失阿克麦切特（1853年），阿里姆库尔摄政及其死于塔什干（1865年），至1868年条约止。')]
if not A1:
    KOK_PH.append(P(1868, 1876, 'Khudayar under Russian pressure', '俄国压力下之胡达雅尔',
                    'Short phase: the last eight years of the khanate. From the trade treaty (1868): Khudayar\'s taxes and palace, the Kyrgyz uprising (1874), Nasruddin and Pulad Khan, the war with Russia, until the annexation (1876).',
                    '短阶段：汗国之最后八年。自贸易条约（1868年）起：胡达雅尔之重税与宫殿，吉尔吉斯起义（1874年），纳斯尔丁与普拉德汗，对俄战争，至被兼并（1876年）止。'))
rp(KOK, KOK_PH, src='enwiki;' + IR_KOK)
rp(TSH, [P(1784, 1808, 'Yunus Khoja and his sons', '尤努斯·和卓及其诸子',
           'From Yunus Khoja\'s victory in the war of the quarters (1784): the subjection of the Kazakh tribes and the Syr Darya towns, the embassies to Russia, the wars with Kokand (1794, 1799, 1801), Muhammad Khoja, Sultan Khoja and Hamid Khoja, until Alim Khan\'s conquest (1808).',
           '自尤努斯·和卓于四区之战获胜（1784年）起：征服哈萨克诸部与锡尔河诸城，遣使俄国，与浩罕交战（1794、1799、1801年），穆罕默德·和卓、苏丹·和卓与哈米德·和卓，至阿里木汗之征服（1808年）止。')],
   src='enwiki;' + RU)
rp(KEN, [P(1841, 1847, 'Kenesary Khan', '克涅萨雷汗',
           'From Kenesary\'s proclamation (1841): the council and taxes of the khanate, the attacks on the Russian forts and on Kokand\'s Syr Darya posts, the Russian expeditions from Orenburg and Omsk, the retreat to Semirechye, until his death in the war with the Kyrgyz (1847).',
           '自克涅萨雷称汗（1841年）起：汗国之议事会与赋税，攻俄国诸堡与浩罕锡尔河诸据点，俄国自奥伦堡与鄂木斯克出兵，退往七河，至其死于对吉尔吉斯之战（1847年）止。')],
   src='enwiki')
rp(KKY, [P(1842, 1854, 'Ormon Khan', '奥尔蒙汗',
           'From the kurultai near Kochkor (1842): the Ormon code, the destruction of the Kokand forts (1842–1843), Bishkek (1844), the victory over Kenesary (1847), the letter to Nicholas I (1852), until Ormon\'s death in the war with the Bugu (1854).',
           '自科奇科尔附近之忽里台（1842年）起：奥尔蒙法典，毁浩罕诸堡（1842—1843年），比什凯克（1844年），胜克涅萨雷（1847年），致尼古拉一世书（1852年），至奥尔蒙死于对布古部之战（1854年）止。')]
   + ([] if A7 else [P(1854, 1867, 'Umetaaly', '乌梅塔利',
                       'From Ormon\'s death (1854): the war with the Bugu and their submission to Russia (1855), the Russian forts on the Issyk-Kul and the Chu, the attack on Zubarev\'s convoy (1863), until Umetaaly submitted to Russia (1867).',
                       '自奥尔蒙卒（1854年）起：与布古部交战及其降俄（1855年），俄国于伊塞克湖与楚河筑堡，袭祖巴列夫之辎重队（1863年），至乌梅塔利降俄（1867年）止。')]),
   src='enwiki')

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; ruwiki and zhwiki cross-check; Iranica, Keller and e-history.kz where readable)
B5 = [KAZ, BKH, EMB, KHV, KOK, TSH, KEN, KKY]
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in B5}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' and sp != 'floruit' else ''),
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KHAN, EMIR, BIY, HAKIM, ATALIQ, INAQ, AMIR = 'title.khan', 'title.emir', 'title.biy', 'title.hakim', 'title.ataliq', 'title.inaq', 'title.amir'

# --- Kazakh Khanate (enwiki "List of Kazakh khans"; ruwiki "Список казахских ханов")
LK = ('enwiki "List of Kazakh khans"; ruwiki "Список казахских ханов"', '英文维基“哈萨克汗列表”；俄文维基“哈萨克汗列表”')
SK = 'enwiki;' + RU
R(KAZ, 'R014498', 'Kerei', '克烈', 1465, 1473, KHAN, lst=LK, src=SK, x_en='son of Bolat Sultan, descendant of Urus Khan; raised khan c. 1465 (the enwiki list gives 1456; ruwiki 1465–1482)', x_zh='博拉特苏丹之子，兀鲁思汗后裔；约1465年被立为汗（英文维基表作1456年；俄文维基作1465—1482年）', cert='disputed')
R(KAZ, 'R014499', 'Janibek', '贾尼别克', 1473, 1480, KHAN, lst=LK, src=SK, x_en='co-founder with Kerei; ruwiki counts him as co-ruler, not a separate khan', x_zh='与克烈共同创立；俄文维基计为共治者，非单独之汗', cert='disputed')
R(KAZ, 'R014500', 'Burunduk', '布伦杜克', 1480, 1511, KHAN, lst=LK, src=SK, x_en='son of Kerei; ruwiki 1482–1513; displaced by Qasim', x_zh='克烈之子；俄文维基作1482—1513年；为卡西姆所取代', cert='disputed')
R(KAZ, 'R014501', 'Qasim', '卡西姆', 1511, 1518, KHAN, lst=LK, src=SK, x_en='son of Janibek; held the steppe from the Syr Darya to the Urals; ruwiki 1513–1521', x_zh='贾尼别克之子；据锡尔河至乌拉尔之草原；俄文维基作1513—1521年', cert='disputed')
R(KAZ, 'R014502', 'Muhammad', '穆罕默德', 1518, 1523, KHAN, lst=LK, src=SK, alt_en='Mamash', alt_zh='马马什', x_en='son of Qasim; ruwiki "Mamash" 1521–1522', x_zh='卡西姆之子；俄文维基作“马马什”1521—1522年', cert='disputed')
R(KAZ, 'R014503', 'Tahir', '塔希尔', 1523, 1533, KHAN, lst=LK, src=SK, x_en='son of Adik Sultan; defeated by the Nogais and Moghuls; ruwiki 1522–1530', x_zh='阿迪克苏丹之子；为诺盖与蒙兀儿所败；俄文维基作1522—1530年', cert='disputed')
R(KAZ, 'R014504', 'Ahmed', '艾哈迈德', 1533, 1535, KHAN, lst=LK, src=SK, x_en='son of Janish Sultan, a rival khan during the civil wars; ruwiki 1533–1536', x_zh='贾尼什苏丹之子，内战中之敌汗；俄文维基作1533—1536年')
R(KAZ, 'R014505', 'Buidash', '布达什', 1533, 1538, KHAN, lst=LK, src=SK, x_en='son of Adik Sultan; ruwiki places him 1521–1522 beside Mamash', x_zh='阿迪克苏丹之子；俄文维基系于1521—1522年，与马马什并立', cert='disputed')
R(KAZ, 'R014506', 'Toghym', '托吉姆', 1535, 1537, KHAN, lst=LK, src=SK, x_en='son of Jadik Sultan; killed in the war with the Moghuls (1537); ruwiki 1530–1537', x_zh='贾迪克苏丹之子；死于与蒙兀儿之战（1537年）；俄文维基作1530—1537年')
R(KAZ, 'R014507', 'Haqnazar', '哈克纳扎尔', 1538, 1580, KHAN, lst=LK, src=SK, x_en='son of Qasim; restored the khanate, subdued the Nogais and Bashkirs; ruwiki: contested from 1530s, sole khan 1551–1580', x_zh='卡西姆之子；重振汗国，征服诺盖与巴什基尔；俄文维基：1530年代起争位，1551—1580年为唯一之汗')
R(KAZ, 'R014508', 'Shygai', '斯盖', 1580, 1582, KHAN, lst=LK, src=SK, x_en='son of Jadik Sultan; ally of Abdullah II of Bukhara', x_zh='贾迪克苏丹之子；布哈拉阿卜杜拉二世之盟友')
R(KAZ, 'R014509', 'Tauekel', '太乌克勒', 1582, 1598, KHAN, lst=LK, src=SK, x_en='son of Shygai; embassy to Moscow (1594); took Tashkent and Samarkand (1598), died of wounds', x_zh='斯盖之子；遣使莫斯科（1594年）；取塔什干与撒马尔罕（1598年），伤重而卒')
R(KAZ, 'R014510', 'Esim', '叶斯木', 1598, 1628, KHAN, lst=LK, src=SK, x_en='son of Shygai; rivalled by Tursun Muhammad at Tashkent, whom he killed (1627); ruwiki 1598–1613 and 1627–1628', x_zh='斯盖之子；与据塔什干之图尔孙·穆罕默德争衡，1627年杀之；俄文维基作1598—1613年与1627—1628年')
R(KAZ, '', 'Tursun Muhammad', '图尔孙·穆罕默德', 1613, 1627, KHAN, lst=('ruwiki "Список казахских ханов"', '俄文维基“哈萨克汗列表”'), src=RU, x_en='son of Jalym Sultan; khan at Tashkent beside Esim, killed by him (1627); not in the enwiki list', x_zh='贾雷姆苏丹之子；与叶斯木并立为塔什干之汗，1627年为其所杀；英文维基汗表不载', cert='disputed')
R(KAZ, 'R014511', 'Jangir', '让吉尔', 1628, 1652, KHAN, lst=LK, src=SK, alt_en='Salqam Jangir', alt_zh='萨勒卡姆·让吉尔', x_en='son of Esim; victor over the Dzungars at Orbulaq (1643); killed fighting them (1652); ruwiki gives Janibek II 1628–1643 and Jangir 1643–1652', x_zh='叶斯木之子；1643年于奥尔布拉克胜准噶尔；1652年与之交战阵亡；俄文维基作贾尼别克二世1628—1643年、让吉尔1643—1652年', cert='disputed')
R(KAZ, 'R014512', 'Batyr', '巴特尔', 1652, 1680, KHAN, lst=LK, src=SK, x_en='origin uncertain; ruwiki 1652–1672', x_zh='出身不详；俄文维基作1652—1672年', cert='disputed')
R(KAZ, 'R014513', 'Tauke', '陶克', 1680, 1715, KHAN, lst=LK, src=SK, x_en='son of Jangir; issued the Zheti Zhargy code; ruwiki 1672–1715', x_zh='让吉尔之子；颁《七法典》；俄文维基作1672—1715年', cert='disputed')
R(KAZ, 'R014514', 'Qaiyp', '卡依普', 1715, 1718, KHAN, lst=LK, src=SK, x_en='son of Kusrau Sultan; the last khan of the united khanate', x_zh='库斯劳苏丹之子；统一汗国之末代汗')
# Bolat, Abilmambet and Abylai: khans after 1718, moved to the Middle Jüz Khanate (R2 a)
d.move_rulers(['R014515', 'R014516', 'R014517'], MID, reason='S181: khans after 1718 belong to the Middle Jüz Khanate (S176 R2 a)', source=W)
LJ = ('enwiki "List of Kazakh khans" (jüz tables); ruwiki "Средний жуз", "Болат-хан", "Самеке-хан", "Вали-хан"', '英文维基“哈萨克汗列表”（玉兹表）；俄文维基“中玉兹”“博拉特汗”“萨梅克汗”“瓦利汗”')
R(MID, 'R014515', 'Bolat', '博拉特', 1718, 1729, KHAN, lst=LJ, src=SK, x_en='son of Tauke; elected khan of all the Kazakhs at Turkestan (1718), obeyed in practice by part of the Middle and Senior jüz (moved from the Kazakh Khanate)', x_zh='陶克之子；1718年于突厥斯坦被推为全哈萨克之汗，实际仅中、大玉兹部分部众奉之（自哈萨克汗国移入）')
R(MID, '', 'Sameke', '萨梅克', 1719, 1738, KHAN, lst=LJ, src=SK, sp='circa', alt_en='Shah Muhammad', alt_zh='沙·穆罕默德', x_en='son of Tauke; first khan of the Middle jüz, seated at Turkestan; enwiki list 1719–1734, ruwiki c. 1724–1738', x_zh='陶克之子；中玉兹首位之汗，驻突厥斯坦；英文维基表作1719—1734年，俄文维基作约1724—1738年', cert='disputed')
R(MID, 'R014516', 'Abilmambet', '阿比勒曼别特', 1729, 1771, KHAN, lst=LJ, src=SK, x_en='son of Bolat; great khan at Turkestan from 1729 and khan of the Middle jüz after Sameke (enwiki jüz table 1734, ruwiki 1738/1739); moved from the Kazakh Khanate', x_zh='博拉特之子；1729年起为突厥斯坦之大汗，萨梅克后为中玉兹之汗（英文维基玉兹表作1734年，俄文维基作1738/1739年）；自哈萨克汗国移入')
R(MID, 'R014517', 'Abylai', '阿布赉', 1771, 1781, KHAN, lst=LJ, src=SK + ';' + EHIST, alt_en='Abu\'l-Mansur', alt_zh='阿布勒曼苏尔', x_en='elected khan of the three jüz at Turkestan (1771), confirmed by the Qing; the leading sultan of the Middle jüz from the 1740s; died 1781 (moved from the Kazakh Khanate)', x_zh='1771年于突厥斯坦被推为三玉兹之汗，获清朝确认；1740年代起为中玉兹首要苏丹；1781年卒（自哈萨克汗国移入）')
if D4 != 'c':
    R(MID, '', 'Vali', '瓦利', 1781, 1815 if D4 == 'a' else 1819, KHAN, lst=LJ, src=SK + ';' + EHIST, x_en='son of Abylai; elected 1781, confirmed by the Qianlong emperor (January 1782) and by Catherine II\'s diploma (25 February 1782); died 1819' + (' (row ended at the khanate\'s end, 1815)' if D4 == 'a' else ''),
      x_zh='阿布赉之子；1781年被推立，获乾隆帝（1782年1月）与叶卡捷琳娜二世敕书（1782年2月25日）确认；1819年卒' + ('（行止于汗国之终，1815年）' if D4 == 'a' else ''))
    R(MID, '', 'Dair', '达伊尔', 1781, 1784, KHAN, 'rival_claimant', lst=('ruwiki "Вали-хан"', '俄文维基“瓦利汗”'), src=RU, x_en='son of Sultan Barak; raised khan by the Naiman Tortuyl and Argyn Karakesek clans against Vali', x_zh='巴拉克苏丹之子；乃蛮托尔图勒与阿尔根卡拉凯塞克诸氏族推为汗以抗瓦利', cert='disputed')
if D4 == 'b':
    R(MID, '', 'Bukey', '布凯', 1815, 1817, KHAN, lst=LJ, src=RU, x_en='younger brother of Dair; appointed khan and co-ruler beside Vali by the Russian border administration (1815)', x_zh='达伊尔之弟；1815年俄国边防当局立为汗，与瓦利共治')
    R(MID, '', 'Gubaidulla', '古拜杜拉', 1819, 1822, KHAN, lst=LJ, src=SK, x_en='son of Vali; elected on his father\'s death, not confirmed by Russia; the khanship abolished by the Statute on the Siberian Kirghiz (1822)', x_zh='瓦利之子；父卒后被推立，未获俄国确认；西伯利亚吉尔吉斯条例废除汗位（1822年）', cert='disputed')
LJU = ('enwiki "List of Kazakh khans" (Junior jüz); ruwiki "Младший жуз", "Нуралы-хан"', '英文维基“哈萨克汗列表”（小玉兹）；俄文维基“小玉兹”“努拉利汗”')
R(JUN, '', 'Abu\'l-Khayr', '阿布勒海尔', 1718, 1748, KHAN, lst=LJU, src=SK, x_en='son of Qazhy Sultan; commander of the Kazakh militia against the Dzungars; swore allegiance to Russia (1731); killed by Sultan Barak (1748)', x_zh='卡济苏丹之子；抗准噶尔之哈萨克民军统帅；1731年向俄国宣誓；1748年为巴拉克苏丹所杀')
R(JUN, '', 'Nurali', '努拉利', 1748, 1786, KHAN, lst=LJU, src=SK + ';' + EHIST, x_en='eldest son of Abu\'l-Khayr; khan of Khiva 1741–1742; granted the title by Russia (1749); fled to Orenburg and deposed by Catherine II (1786); died at Ufa 1790', x_zh='阿布勒海尔长子；1741—1742年为希瓦之汗；1749年获俄国授汗号；1786年逃奔奥伦堡，为叶卡捷琳娜二世所废；1790年卒于乌法')
R(JUN, '', 'Batyr', '巴特尔', 1748, 1771, KHAN, 'rival_claimant', lst=('ruwiki "Младший жуз"', '俄文维基“小玉兹”'), src=RU, x_en='raised khan by part of the jüz against Nurali ("chosen by the people", ruwiki)', x_zh='部分部众推为汗以抗努拉利（俄文维基：“由人民选出”）', cert='disputed')
R(JUN, '', 'Gaip', '盖卜', 1771, JUN_END if A3 else 1789, KHAN, 'rival_claimant', lst=('ruwiki "Младший жуз"', '俄文维基“小玉兹”'), src=RU, x_en='son of Batyr, raised khan against Nurali; earlier khan of Khiva (1747–1757); ruwiki 1771–1789', x_zh='巴特尔之子，被推为汗以抗努拉利；先前为希瓦之汗（1747—1757年）；俄文维基作1771—1789年', cert='disputed')
if not A3:
    for en_, zh_, s_, e_, xe, xz in [('Eraly', '叶拉利', 1791, 1794, 'son of Abu\'l-Khayr, appointed by Russia', '阿布勒海尔之子，俄国所立'),
                                     ('Esim', '叶希姆', 1795, 1797, 'son of Nurali, appointed by Russia; killed by Syrym Datuly\'s followers (1797)', '努拉利之子，俄国所立；1797年为瑟雷姆·达图勒部众所杀'),
                                     ('Aishuaq', '艾舒阿克', 1797, 1805, 'son of Abu\'l-Khayr, appointed by Russia', '阿布勒海尔之子，俄国所立'),
                                     ('Zhantore', '詹托烈', 1806, 1810, 'son of Aishuaq, appointed by Russia; killed (1810)', '艾舒阿克之子，俄国所立；1810年被杀'),
                                     ('Shergazy', '舍尔加兹', 1812, 1824, 'son of Aishuaq, appointed by Russia; the last khan', '艾舒阿克之子，俄国所立；末代之汗')]:
        R(JUN, '', en_, zh_, s_, e_, KHAN, lst=LJU, src=SK, x_en=xe, x_zh=xz)
if A5:
    LSE = ('ruwiki "Старший жуз", "Жолбарыс-хан"; e-history.kz "Zholbarys Khan"', '俄文维基“大玉兹”“若勒巴尔斯汗”；e-history.kz“若勒巴尔斯汗”')
    R(SEN, '', 'Abdulla', '阿卜杜拉', 1718, 1719, KHAN, lst=LSE, src=RU + ';' + EHIST, ep='circa', x_en='son of Irysh; khan at Tashkent from 1712 (died c. 1719)', x_zh='伊雷什之子；1712年起为塔什干之汗（约1719年卒）', cert='disputed')
    R(SEN, '', 'Zholbarys', '若勒巴尔斯', 1720, 1740, KHAN, lst=LSE, src=RU + ';' + EHIST, x_en='son of Abdulla; khan of the Senior jüz at Tashkent; accepted Dzungar overlordship (1723); confirmed as a Russian subject (1738); killed in a Tashkent mosque, 5 April 1740', x_zh='阿卜杜拉之子；驻塔什干之大玉兹汗；1723年接受准噶尔宗主权；1738年获确认为俄国臣民；1740年4月5日遇害于塔什干清真寺')

# --- Khanate of Bukhara (enwiki "Khanate of Bukhara" (list); zhwiki "布哈拉汗国" (tables); ruwiki "Хан Бухарского ханства")
LB = ('enwiki "Khanate of Bukhara" (list of rulers); zhwiki "布哈拉汗国"; ruwiki "Хан Бухарского ханства"', '英文维基“布哈拉汗国”（君主表）；中文维基“布哈拉汗国”；俄文维基“布哈拉汗国之汗”')
SB = 'enwiki;zhwiki;' + RU
R(BKH, 'R014879', 'Muhammad Shaybani', '穆罕默德·昔班尼', 1501, 1510, KHAN, lst=LB, src=SB, x_en='grandson of Abu\'l-Khayr; took Samarkand and Bukhara 1500 (ruwiki and zhwiki date the reign from 1500); killed at Merv, 2 December 1510', x_zh='阿布勒海尔之孙；1500年取撒马尔罕与布哈拉（俄文与中文维基自1500年计）；1510年12月2日死于梅尔夫')
R(BKH, 'R014880', 'Suyunjuk', '速云赤', 1510, 1512, KHAN, lst=LB, src=SB, alt_en='Suyunch Khwaja', alt_zh='速云赤·火者', x_en='son of Abu\'l-Khayr; supreme khan at Tashkent during the Safavid and Timurid offensive (enwiki 1511–1512)', x_zh='阿布勒海尔之子；萨非与帖木儿王公反攻时驻塔什干之大汗（英文维基作1511—1512年）')
R(BKH, 'R014881', 'Kuchkunji', '库丘孔吉', 1512, 1530, KHAN, lst=LB, src=SB, x_en='son of Abu\'l-Khayr; elected supreme khan, seated at Samarkand (zhwiki 1512–1531)', x_zh='阿布勒海尔之子；被推为大汗，驻撒马尔罕（中文维基作1512—1531年）')
R(BKH, 'R014882', 'Abu Sa\'id', '阿布·赛义德', 1530, 1533, KHAN, lst=LB, src=SB, x_en='son of Kuchkunji (zhwiki 1531–1534)', x_zh='库丘孔吉之子（中文维基作1531—1534年）')
R(BKH, 'R014883', 'Ubaydullah', '乌拜杜拉', 1533, 1540, KHAN, lst=LB, src=SB, x_en='nephew of Muhammad Shaybani; moved the capital to Bukhara (1533); fought the Safavids at Jam (1528) and occupied Khwarazm (1538); zhwiki 1534–1539', x_zh='穆罕默德·昔班尼之侄；1533年迁都布哈拉；于贾姆与萨非交战（1528年），占领花剌子模（1538年）；中文维基作1534—1539年')
R(BKH, 'R014884', 'Abdullah I', '阿卜杜拉一世', 1540, 1540, KHAN, lst=LB, src=SB, x_en='son of Kuchkunji; reigned some months (zhwiki 1539–1540)', x_zh='库丘孔吉之子；在位数月（中文维基作1539—1540年）')
R(BKH, 'R014885', 'Abdullatif', '阿卜杜勒-拉提夫', 1540, 1552, KHAN, lst=LB, src=SB, x_en='son of Kuchkunji; supreme khan at Samarkand while Abdulaziz held Bukhara as an appanage (ruwiki 1540–1551)', x_zh='库丘孔吉之子；驻撒马尔罕之大汗，阿卜杜勒-阿齐兹以布哈拉为封地（俄文维基作1540—1551年）')
R(BKH, 'R014886', 'Nawruz Ahmad', '纳兀鲁兹·艾哈迈德', 1552, 1556, KHAN, lst=LB, src=SB, alt_en='Baraq Khan', alt_zh='八剌汗', x_en='son of Suyunjuk; supreme khan from Tashkent (ruwiki 1551–1556)', x_zh='速云赤之子；驻塔什干之大汗（俄文维基作1551—1556年）')
R(BKH, 'R014887', 'Pir Muhammad I', '皮儿·穆罕默德一世', 1556, 1561, KHAN, lst=LB, src=SB, x_en='son of Jani Beg; supreme khan at Balkh', x_zh='扎尼伯克之子；驻巴尔赫之大汗')
R(BKH, 'R014888', 'Iskandar', '伊斯坎达尔', 1561, 1583, KHAN, lst=LB, src=SB, x_en='son of Jani Beg; raised khan by his son Abdullah, who ruled in his name', x_zh='扎尼伯克之子；其子阿卜杜拉立之并以其名义统治')
R(BKH, '', 'Abdullah', '阿卜杜拉', 1557, 1583, KHAN, 'effective_ruler', lst=LB, src=SB, x_en='son of Iskandar; took Bukhara (1557) and ruled in his father\'s name (zhwiki "real power from 1557"; enwiki "de facto ruled since 1561")', x_zh='伊斯坎达尔之子；取布哈拉（1557年），以其父名义统治（中文维基“1557年起掌握实权”；英文维基“1561年起实际统治”）')
R(BKH, 'R014889', 'Abdullah II', '阿卜杜拉二世', 1583, 1598, KHAN, lst=LB, src=SB, x_en='khan in his own name from his father\'s death; conquered Herat (1588) and Khwarazm (1593); died February 1598', x_zh='父卒后以己名即汗位；征服赫拉特（1588年）与花剌子模（1593年）；1598年2月卒')
R(BKH, 'R014890', 'Abd al-Mumin', '阿卜杜勒-穆敏', 1598, 1598, KHAN, lst=LB, src=SB, x_en='son of Abdullah II; murdered within months', x_zh='阿卜杜拉二世之子；数月后遇刺')
R(BKH, 'R014891', 'Pir Muhammad II', '皮儿·穆罕默德二世', 1598, 1599, KHAN, lst=LB, src=SB, x_en='grandson of Jani Beg, the last Shaybanid; defeated by Baqi Muhammad (1599; ruwiki to 1601)', x_zh='扎尼伯克之孙，末代昔班尼系；为巴基·穆罕默德所败（1599年；俄文维基作至1601年）')
R(BKH, '', 'Yar Muhammad', '亚尔·穆罕默德', 1599, 1600, KHAN, lst=LB, src='enwiki', x_en='of the Astrakhan Toqay-Timurids, son-in-law of Iskandar; raised and abdicated (enwiki list)', x_zh='阿斯特拉罕脱哈帖木儿系，伊斯坎达尔之婿；被立而退位（英文维基表）', cert='disputed')
R(BKH, '', 'Jani Muhammad', '札尼·穆罕默德', 1600, 1603, KHAN, lst=LB, src='enwiki;' + RU, x_en='son of Yar Muhammad, eponym of the Janids; nominal khan while his son Baqi Muhammad ruled (ruwiki 1601–1603)', x_zh='亚尔·穆罕默德之子，札尼王朝得名之人；其子巴基·穆罕默德掌权时为名义之汗（俄文维基作1601—1603年）', cert='disputed')
R(BKH, 'R014892', 'Baqi Muhammad', '巴基·穆罕默德', 1599, 1605, KHAN, lst=LB, src=SB, x_en='son of Jani Muhammad; real founder of the Janid house, de facto ruler from 1599 and khan in his own name (ruwiki 1603–1606; enwiki 1600–1606)', x_zh='札尼·穆罕默德之子；札尼王朝之实际创立者，1599年起实掌大权并以己名称汗（俄文维基作1603—1606年；英文维基作1600—1606年）')
R(BKH, 'R014893', 'Vali Muhammad', '瓦利·穆罕默德', 1605, 1611, KHAN, lst=LB, src=SB, x_en='brother of Baqi Muhammad; deposed by Imam Quli and killed (1611)', x_zh='巴基·穆罕默德之弟；为伊玛目·库利所废并被杀（1611年）')
R(BKH, 'R014894', 'Imam Quli', '伊玛目·库利', 1611, 1642, KHAN, lst=LB, src=SB, x_en='son of Din Muhammad; the longest Janid reign; abdicated (1641/1642)', x_zh='丁·穆罕默德之子；札尼王朝在位最久者；退位（1641/1642年）')
R(BKH, 'R014895', 'Nadr Muhammad', '纳德尔·穆罕默德', 1642, 1645, KHAN, lst=LB, src=SB, x_en='brother of Imam Quli, ruler of Balkh 1612–1642; deposed by the begs in favour of his son', x_zh='伊玛目·库利之弟，1612—1642年为巴尔赫之主；为诸伯克所废，立其子')
R(BKH, 'R014896', 'Abd al-Aziz', '阿卜杜勒-阿齐兹', 1645, 1681, KHAN, lst=LB, src=SB, x_en='son of Nadr Muhammad; abdicated, died on the hajj (1683); zhwiki to 1680', x_zh='纳德尔·穆罕默德之子；退位，朝觐途中卒（1683年）；中文维基作至1680年')
R(BKH, 'R014897', 'Subhan Quli', '苏布汉·库利', 1681, 1702, KHAN, lst=LB, src=SB, x_en='brother of Abd al-Aziz, earlier ruler of Balkh', x_zh='阿卜杜勒-阿齐兹之弟，先前为巴尔赫之主')
R(BKH, 'R014898', 'Ubaydullah II', '乌拜杜拉二世', 1702, 1711, KHAN, lst=LB, src=SB, x_en='son of Subhan Quli; murdered 18 March 1711 (zhwiki 1702–1705)', x_zh='苏布汉·库利之子；1711年3月18日遇刺（中文维基作1702—1705年）')
if A2:
    R(BKH, 'R014899', 'Abu\'l-Fayz', '阿布勒法伊兹', 1711, 1740, KHAN, lst=LB, src=SB, x_en='brother of Ubaydullah II; submitted to Nadir Shah (1740) and reigned as his vassal (in the dependency gap, not stored); killed by Muhammad Rahim in 1747 (second row)', x_zh='乌拜杜拉二世之弟；1740年降纳迪尔沙，此后以其藩臣身份在位（处依附中断内，不存录）；1747年为穆罕默德·拉希姆所杀（见第二行）')
    R(BKH, '', 'Abu\'l-Fayz', '阿布勒法伊兹', 1747, 1747, KHAN, lst=LB, src=SB, x_en='after Nadir\'s murder (June 1747) killed by the ataliq Muhammad Rahim with his son', x_zh='纳迪尔遇刺（1747年6月）后与其子为阿塔利克穆罕默德·拉希姆所杀')
else:
    R(BKH, 'R014899', 'Abu\'l-Fayz', '阿布勒法伊兹', 1711, 1747, KHAN, lst=LB, src=SB, x_en='brother of Ubaydullah II; Nadir Shah\'s vassal from 1740; killed by the ataliq Muhammad Rahim (1747)', x_zh='乌拜杜拉二世之弟；1740年起为纳迪尔沙之藩臣；1747年为阿塔利克穆罕默德·拉希姆所杀')
R(BKH, 'R014900', 'Abd al-Mumin', '阿卜杜勒-穆敏', 1747, 1751, KHAN, lst=LB, src=SB, x_en='son of Abu\'l-Fayz, a child; figurehead khan under Muhammad Rahim (title rule v1.10; enwiki 1747–1750)', x_zh='阿布勒法伊兹之子，幼年；穆罕默德·拉希姆治下之傀儡汗（名号规则v1.10；英文维基作1747—1750年）')
R(BKH, 'R014901', 'Muhammad Rahim', '穆罕默德·拉希姆', 1747, 1756, ATALIQ, 'effective_ruler', lst=LB, src=SB + ';' + KELLER, x_en='Manghit, son of Muhammad Hakim; ataliq from 1747 and emir from 1753, ruling through figurehead khans until he took the title khan himself (1756; monarch row)', x_zh='曼格特部，穆罕默德·哈基姆之子；1747年起为阿塔利克，1753年起称埃米尔，借傀儡汗统治，至其自称汗（1756年；见君主行）')
R(BKH, 'R014902', 'Ubaydullah III', '乌拜杜拉三世', 1751, 1754, KHAN, lst=LB, src=SB, x_en='figurehead khan under Muhammad Rahim (enwiki 1750–1753)', x_zh='穆罕默德·拉希姆治下之傀儡汗（英文维基作1750—1753年）')
R(BKH, 'R014903', 'Abu\'l-Ghazi', '阿布勒加齐', 1754, 1756, KHAN, lst=LB, src=SB, x_en='Janid, figurehead khan until Muhammad Rahim took the title (ruwiki 1754–1756; the navbox calls the khan of these years Shirgazi); restored 1758 (second row)', x_zh='札尼系，傀儡汗，至穆罕默德·拉希姆自称汗（俄文维基作1754—1756年；导航框称此数年之汗为希尔加齐）；1758年复立（见第二行）', cert='disputed')
R(BKH, 'R023549', 'Muhammad Rahim Khan', '穆罕默德·拉希姆汗', 1756, 1758, KHAN, lst=LB, src=SB, x_en='Manghit; took the title khan (1756), a reversed assumption that does not split the khanate (title rule v1.10); died 1758', x_zh='曼格特部；1756年称汗，属撤回之称号，不致汗国分立（名号规则v1.10）；1758年卒')
R(BKH, '', 'Fazil Biy', '法齐勒·比', 1758, 1758, KHAN, lst=('ruwiki "Хан Бухарского ханства"', '俄文维基“布哈拉汗国之汗”'), src=RU, x_en='grandson of Muhammad Rahim through his daughter; raised khan and soon replaced by the Janid Abu\'l-Ghazi', x_zh='穆罕默德·拉希姆之外孙；被立为汗，旋为札尼系阿布勒加齐所取代', cert='disputed')
R(BKH, '', 'Abu\'l-Ghazi', '阿布勒加齐', 1758, 1785, KHAN, lst=LB, src=SB, x_en='the last Janid khan, figurehead under the ataliq Daniyal; died 1785', x_zh='末代札尼系之汗，阿塔利克达尼亚尔治下之傀儡；1785年卒')
R(BKH, 'R014904', 'Daniyal Biy', '达尼亚尔·比', 1758, 1785, ATALIQ, 'effective_ruler', lst=LB, src=SB + ';' + KELLER, x_en='Manghit, uncle of Muhammad Rahim; ataliq ruling through Abu\'l-Ghazi Khan', x_zh='曼格特部，穆罕默德·拉希姆之叔；以阿塔利克身份借阿布勒加齐汗统治')

# --- Emirate of Bukhara (enwiki "Emirate of Bukhara" (list); zhwiki "布哈拉酋长国"; Keller)
LE = ('enwiki "Emirate of Bukhara" (list of rulers); zhwiki "布哈拉酋长国"; Keller', '英文维基“布哈拉酋长国”（君主表）；中文维基“布哈拉酋长国”；凯勒')
SE = 'enwiki;zhwiki;' + KELLER
R(EMB, 'R016640', 'Shah Murad', '沙·穆拉德', 1785, 1799, EMIR, lst=LE, src=SE + ';' + ENC, alt_en='Amir Ma\'sum', alt_zh='无罪埃米尔', x_en='son of Daniyal Biy; took the title emir (amir al-mu\'minin); died December 1799 (the list gives 1800)', x_zh='达尼亚尔·比之子；称埃米尔（信士之长）；1799年12月卒（列表作1800年）')
R(EMB, 'R016641', 'Haydar', '海达尔', 1799, 1826, EMIR, lst=LE, src=SE, alt_en='Haydar Tora', alt_zh='海达尔·图拉', x_en='son of Shah Murad; died 12 November 1826', x_zh='沙·穆拉德之子；1826年11月12日卒')
R(EMB, 'R016642', 'Mir Hussein', '米尔·侯赛因', 1826, 1826, EMIR, lst=LE, src=SE, x_en='son of Haydar; reigned some months (enwiki 1826–1827)', x_zh='海达尔之子；在位数月（英文维基作1826—1827年）', cert='disputed')
R(EMB, 'R016643', 'Umar', '乌马尔', 1826, 1827, EMIR, lst=LE, src=SE, x_en='son of Haydar; deposed by his brother Nasrullah (enwiki 1827; zhwiki 1826)', x_zh='海达尔之子；为其弟纳斯鲁拉所废（英文维基作1827年；中文维基作1826年）', cert='disputed')
R(EMB, 'R016644', 'Nasrullah', '纳斯鲁拉', 1827, 1860, EMIR, lst=LE, src=SE + ';' + ENC, x_en='son of Haydar; conquered Kokand (1842); executed Stoddart and Conolly (1842)', x_zh='海达尔之子；征服浩罕（1842年）；处死斯托达特与康诺利（1842年）')
R(EMB, 'R016645', 'Muzaffar', '穆扎法尔', 1860, 1868, EMIR, lst=LE, src=SE, x_en='son of Nasrullah; reigned to 1885 (the protectorate years are a dependency gap, not stored)', x_zh='纳斯鲁拉之子；在位至1885年（保护国时期属依附中断，不存录）')
R(EMB, '', 'Alim Khan', '阿利姆汗', 1917, 1920, EMIR, lst=LE, src=SE + ';' + WS, alt_en='Sayyid Mir Muhammad Alim Khan', alt_zh='赛义德·米尔·穆罕默德·阿利姆汗', x_en='son of Abdul-Ahad; emir from 1910; fled Bukhara (31 August 1920) for eastern Bukhara and Afghanistan; died in Kabul 1944', x_zh='阿卜杜勒-阿哈德之子；1910年起为埃米尔；1920年8月31日离布哈拉赴东布哈拉，后逃往阿富汗；1944年卒于喀布尔')

# --- Khanate of Khiva (Bregel/Munis list in enwiki "Khanate of Khiva" to rev. 1287799239 (June 2025); ruwiki "Хивинское ханство" ("Ханы Хорезма"); Keller)
LKH = ('enwiki "Khanate of Khiva" (Bregel/Munis list, rev. 1287799239); ruwiki "Хивинское ханство"', '英文维基“希瓦汗国”（布雷格尔/穆尼斯表，修订版1287799239）；俄文维基“希瓦汗国”')
SKH = 'enwiki;' + RU
KH = [  # rid, en, zh, s, e, x_en, x_zh, cert, sp, ep
    ('R014977', 'Ilbars I', '伊尔巴尔斯一世', 1511, 1518, 'son of Bereke; raised by the people of Khwarazm, who expelled the Persian garrison; raided Khorasan', '别勒克之子；花剌子模人逐波斯驻军后立之；袭掠呼罗珊', 'probable', 'exact', 'exact'),
    ('R014978', 'Sultan Hajji', '苏丹·哈吉', 1518, 1519, 'nephew of Ilbars I; power in the hands of his cousin Sultan Ghazi', '伊尔巴尔斯一世之侄；实权在其堂兄苏丹·加齐手中', 'probable', 'exact', 'exact'),
    ('R014979', 'Hasan Quli', '哈桑·库利', 1519, 1524, 'cousin of Ilbars I; killed by Ilbars\'s sons after a siege of Urgench (ruwiki 1519)', '伊尔巴尔斯一世之堂弟；伊尔巴尔斯诸子围玉龙杰赤后杀之（俄文维基作1519年）', 'disputed', 'exact', 'exact'),
    ('R014980', 'Bujugha', '布贾加', 1524, 1529, 'son of Aminek; raided Persia and married his niece to Tahmasp I (Bregel\'s order; ruwiki 1522–1526)', '阿米内克之子；袭掠波斯，以侄女嫁塔赫玛斯普一世（布雷格尔之次序；俄文维基作1522—1526年）', 'disputed', 'exact', 'exact'),
    ('R014981', 'Sufyan', '苏富延', 1529, 1535, 'son of Aminek; fought the Turkmens on the Uzboy (ruwiki 1519–1522)', '阿米内克之子；于乌兹博伊河与土库曼人交战（俄文维基作1519—1522年）', 'disputed', 'exact', 'exact'),
    ('R014982', 'Avniq', '阿夫尼克', 1535, 1538, 'son of Aminek; his feud with Ilbars\'s house brought the Bukharan invasion in which he died (ruwiki 1526–1538)', '阿米内克之子；与伊尔巴尔斯家族之世仇引来布哈拉入侵，死于其中（俄文维基作1526—1538年）', 'disputed', 'exact', 'exact'),
    ('R014983', 'Qal', '卡尔', 1539, 1549, 'son of Avniq; drove out the Bukharans with his brother Din Muhammad (ruwiki 1541–1547)', '阿夫尼克之子；与其弟丁·穆罕默德逐出布哈拉人（俄文维基作1541—1547年）', 'disputed', 'exact', 'exact'),
    ('R014984', 'Aqatay', '阿喀泰', 1549, 1557, 'son of Aminek; fought his nephews and was impaled (ruwiki 1547–1557)', '阿米内克之子；与诸侄交战，被处刺刑（俄文维基作1547—1557年）', 'probable', 'exact', 'exact'),
    ('R014985', 'Dust Muhammad', '都斯特·穆罕默德', 1557, 1558, 'son of Bujugha; killed fighting his brother Ish', '布贾加之子；与其兄弟伊什交战而死', 'probable', 'exact', 'exact'),
    ('R014986', 'Haji Muhammad I', '哈吉·穆罕默德一世', 1558, 1593, 'son of Aqatay; received Jenkinson (1558); fled to Persia when Abdullah II took Khwarazm (1593); restored 1598 (second row)', '阿喀泰之子；接见詹金森（1558年）；阿卜杜拉二世取花剌子模时逃往波斯（1593年）；1598年复位（见第二行）', 'probable', 'exact', 'exact'),
    ('', 'Haji Muhammad I', '哈吉·穆罕默德一世', 1598, 1602, 'returned on Abdullah II\'s death and retook his homeland', '阿卜杜拉二世卒后归国，收复故土', 'probable', 'exact', 'exact'),
    ('R014987', 'Arab Muhammad I', '阿拉伯·穆罕默德一世', 1602, 1623, 'son of Haji Muhammad; moved the capital to Khiva; defeated a Cossack raid; blinded by rebel sons (ruwiki 1603–1621)', '哈吉·穆罕默德之子；迁都希瓦；击退哥萨克来袭；为叛子所刺瞎（俄文维基作1603—1621年）', 'probable', 'exact', 'exact'),
    ('R014988', 'Isfandiyar', '伊斯凡迪亚尔', 1623, 1643, 'son of Arab Muhammad; killed his rebellious brothers; relied on the Turkmens', '阿拉伯·穆罕默德之子；杀其叛乱之兄弟；倚重土库曼人', 'probable', 'exact', 'exact'),
    ('R014989', 'Abu al-Ghazi Bahadur', '阿布勒加齐·巴哈杜尔', 1643, 1663, 'son of Arab Muhammad; defeated the Kalmyks and Bukhara; wrote the Shajara-i Turk and Shajara-i Tarakima', '阿拉伯·穆罕默德之子；败卡尔梅克与布哈拉；著《突厥世系》与《土库曼世系》', 'probable', 'exact', 'exact'),
    ('R014990', 'Anusha', '阿努沙', 1663, 1685, 'son of Abu al-Ghazi; took Bukhara (or Samarkand) briefly; overthrown and blinded (ruwiki 1663–1686)', '阿布勒加齐之子；一度取布哈拉（或撒马尔罕）；被推翻并刺瞎（俄文维基作1663—1686年）', 'probable', 'exact', 'exact'),
    ('R014991', 'Khudaydad', '胡达伊达德', 1685, 1687, 'son of Anusha, enthroned at fifteen and killed (ruwiki 1686–1689)', '阿努沙之子，十五岁即位而被杀（俄文维基作1686—1689年）', 'disputed', 'exact', 'exact'),
    ('R014992', 'Muhammad Awrang I', '穆罕默德·奥朗一世', 1687, 1694, 'son of Anusha (Erenk); died in a fall from his horse (ruwiki 1689–1694)', '阿努沙之子（埃伦克）；坠马而卒（俄文维基作1689—1694年）', 'disputed', 'exact', 'exact'),
    ('R014993', 'Chuchaq', '楚恰克', 1694, 1697, 'descendant of Haji Muhammad I (ruwiki "Jochi Khan"); Khiva a vassal of Bukhara from 1695, which chose its khans among the house (investiture)', '哈吉·穆罕默德一世之后裔（俄文维基作“术赤汗”）；1695年起希瓦为布哈拉之藩属，后者于王室中择立其汗（册封）', 'probable', 'exact', 'exact'),
    ('R014994', 'Vali', '瓦利', 1697, 1698, 'descendant of Haji Muhammad I; removed', '哈吉·穆罕默德一世之后裔；被废', 'probable', 'exact', 'exact'),
    ('R014995', 'Ishaq Agha Shah Niyaz', '伊沙克·阿加·沙赫尼亚兹', 1698, 1701, 'son of Chuchaq; appointed by Bukhara (Howorth), letter to the tsar (1700); ruwiki 1698–1703', '楚恰克之子；布哈拉所立（霍沃思），1700年致书沙皇；俄文维基作1698—1703年', 'probable', 'exact', 'exact'),
    ('R014996', 'Muhammad Awrang II', '穆罕默德·奥朗二世', 1701, 1702, 'not in the ruwiki list (which has Shahbakht and Sayyid Ali, sons of Shah Niyaz, 1702–1703)', '俄文维基表不载（其列沙赫尼亚兹之子沙赫巴赫特与赛义德·阿里，1702—1703年）', 'disputed', 'exact', 'exact'),
    ('R014997', 'Musa', '穆萨', 1702, 1712, 'son of Chuchaq; fled to Merv (ruwiki 1703–1704)', '楚恰克之子；逃往梅尔夫（俄文维基作1703—1704年）', 'disputed', 'exact', 'exact'),
    ('R014998', 'Yadigar I', '亚迪加尔一世', 1712, 1713, 'son of Haji Muhammad (ruwiki 1704–1714)', '哈吉·穆罕默德之子（俄文维基作1704—1714年）', 'disputed', 'exact', 'exact'),
    ('R014999', 'Muhammad Awrang III', '穆罕默德·奥朗三世', 1713, 1714, 'c. 1713–1714 (Bregel); not in the ruwiki list', '约1713—1714年（布雷格尔）；俄文维基表不载', 'disputed', 'circa', 'circa'),
    ('R015000', 'Haji Muhammad II', '哈吉·穆罕默德二世', 1714, 1714, 'grandson of Abu al-Ghazi; envoy to the tsar (1714)', '阿布勒加齐之孙；1714年遣使沙皇', 'disputed', 'circa', 'circa'),
    ('R015001', 'Shir Ghazi', '希尔·加齐', 1714, 1727, 'from Bukhara; destroyed Bekovich-Cherkassky\'s expedition (1717); killed by slaves (ruwiki 1714–1728)', '来自布哈拉；歼灭别科维奇-切尔卡斯基远征军（1717年）；为奴隶所杀（俄文维基作1714—1728年）', 'probable', 'exact', 'exact'),
    ('R015002', 'Sarigh Ayghir', '萨里格·艾格尔', 1727, 1727, 'ruwiki names the khans of 1728 Mamai and Batyr (Bahadur), Kazakh princes', '俄文维基称1728年之汗为马麦与巴特尔（巴哈杜尔），皆哈萨克王子', 'disputed', 'exact', 'exact'),
    ('R015003', 'Bahadur', '巴哈杜尔', 1727, 1728, 'son of the Kazakh khan Qaiyp (ruwiki)', '哈萨克汗卡依普之子（俄文维基）', 'disputed', 'exact', 'exact'),
    ('R015004', 'Ilbars II', '伊尔巴尔斯二世', 1728, 1740, 'son of Shah Niyaz; killed Nadir Shah\'s envoys; surrendered and was executed (November 1740)', '沙赫尼亚兹之子；杀纳迪尔沙之使者；投降后被处死（1740年11月）', 'probable', 'exact', 'exact'),
    ('R015009', 'Ghaib', '盖卜', 1747, 1758, 'Kazakh sultan, son of Batyr, summoned by the Uzbek begs; driven out, later khan in the Junior jüz (ruwiki 1747–1757)', '哈萨克苏丹，巴特尔之子，乌兹别克诸伯克召之；被逐，后为小玉兹之汗（俄文维基作1747—1757年）', 'probable', 'exact', 'exact'),
    ('R015010', 'Abdullah Qara Beg', '阿卜杜拉·卡拉别格', 1758, 1758, 'son of Batyr, Ghaib\'s brother (ruwiki "Abdallah Karabai", 1757)', '巴特尔之子，盖卜之弟（俄文维基作“阿卜杜拉·卡拉拜”，1757年）', 'disputed', 'exact', 'exact'),
    ('R015011', 'Timur Ghazi', '帖木儿·加齐', 1758, 1764, 'kinsman of the Bukharan khan Abu\'l-Ghazi, or an Arabshahid (ruwiki 1757–1764)', '布哈拉汗阿布勒加齐之族人，或为阿拉布沙系（俄文维基作1757—1764年）', 'disputed', 'exact', 'exact'),
    ('R015012', 'Tawke', '陶克', 1764, 1766, 'son of the Kazakh khan Abilmambet (ruwiki "Tauke Sultan Khudaidad")', '哈萨克汗阿比勒曼别特之子（俄文维基作“陶克苏丹·胡达伊达德”）', 'probable', 'exact', 'exact'),
    ('R015013', 'Shah Ghazi', '沙赫·加齐', 1766, 1768, 'son of Abu al-Ghazi II', '阿布勒加齐二世之子', 'probable', 'exact', 'exact'),
    ('R015014', 'Abu al-Ghazi III', '阿布勒加齐三世', 1768, 1769, 'son of Ghaib; later khan of the Karakalpaks', '盖卜之子；后为卡拉卡尔帕克之汗', 'probable', 'exact', 'exact'),
    ('R015015', 'Nurali II', '努尔阿里二世', 1769, 1769, 'son of Sultan Barak (ruwiki)', '巴拉克苏丹之子（俄文维基）', 'probable', 'exact', 'exact'),
    ('R015016', 'Jahangir', '贾汉吉尔', 1769, 1770, 'son of Ghaib', '盖卜之子', 'probable', 'exact', 'exact'),
    ('R015017', 'Bolekey', '博勒凯', 1770, 1770, 'Kazakh from the lower Syr Darya, son of Eraly Sultan; soon driven out', '锡尔河下游之哈萨克人，叶拉利苏丹之子；旋被逐', 'probable', 'exact', 'exact'),
    ('R015018', 'Aqim', '阿基姆', 1770, 1771, 'son of Adil Sultan, grandson of Abu\'l-Khayr; first reign (ruwiki 1770–1772)', '阿迪勒苏丹之子，阿布勒海尔之孙；首次在位（俄文维基作1770—1772年）', 'probable', 'exact', 'exact'),
    ('R015019', 'Abd al-Aziz', '阿卜杜勒-阿齐兹', 1771, 1771, 'son of Ghaib (c. 1771, Bregel; ruwiki 1772–1773)', '盖卜之子（约1771年，布雷格尔；俄文维基作1772—1773年）', 'disputed', 'circa', 'circa'),
    ('R015020', 'Artuq Ghazi', '阿尔图克·加齐', 1772, 1772, 'c. 1772 (Bregel; ruwiki 1774–1775, son of Nurali)', '约1772年（布雷格尔；俄文维基作1774—1775年，努拉利之子）', 'disputed', 'circa', 'circa'),
    ('R015021', 'Abdullah', '阿卜杜拉', 1772, 1772, 'c. 1772 (Bregel); not in the ruwiki list', '约1772年（布雷格尔）；俄文维基表不载', 'disputed', 'circa', 'circa'),
    ('R015022', 'Aqim', '阿基姆', 1772, 1773, 'second reign, c. 1772–1773 (ruwiki 1775–1776)', '第二次在位，约1772—1773年（俄文维基作1775—1776年）', 'disputed', 'circa', 'circa'),
    ('R015023', 'Yadigar II', '亚迪加尔二世', 1773, 1775, 'descendant of Kuchum of Sibir; first reign from c. 1773', '西伯利亚库楚汗之后裔；约1773年起首次在位', 'disputed', 'circa', 'exact'),
    ('R015024', 'Abu\'l-Fayz', '阿布勒法伊兹', 1775, 1779, 'son of Ghaib', '盖卜之子', 'probable', 'exact', 'exact'),
    ('R015025', 'Yadigar II', '亚迪加尔二世', 1779, 1781, 'second reign', '第二次在位', 'probable', 'exact', 'exact'),
    ('R015026', 'Pulad Ghazi', '普拉德·加齐', 1781, 1783, 'son of Safar Sultan, grandson of Ilbars II', '萨法尔苏丹之子，伊尔巴尔斯二世之孙', 'probable', 'exact', 'exact'),
    ('R015027', 'Yadigar II', '亚迪加尔二世', 1783, 1790, 'third reign (ruwiki 1783–1790)', '第三次在位（俄文维基作1783—1790年）', 'probable', 'exact', 'exact'),
    ('R015028', 'Abu al-Ghazi IV', '阿布勒加齐四世', 1790, 1802, 'descendant of Kuchum, a figurehead under Avaz Inaq; visit of Dr Blankenagel (1793)', '库楚汗之后裔，阿瓦兹伊纳克治下之傀儡；布兰肯纳格尔医生来访（1793年）', 'probable', 'exact', 'exact'),
    ('R015029', 'Abu al-Ghazi V', '阿布勒加齐五世', 1802, 1804, 'son of Ghaib (Bregel) or of Yadigar (ruwiki); the last steppe khan, exiled by Eltuzar', '盖卜之子（布雷格尔）或亚迪加尔之子（俄文维基）；末代草原之汗，为伊勒图泽尔所逐', 'probable', 'exact', 'exact'),
    ('R015030', 'Eltuzar', '伊勒图泽尔', 1804, 1806, 'son of Avaz Inaq; took the title khan (1804); drowned fleeing the Bukharans across the Oxus (1806)', '阿瓦兹伊纳克之子；1804年称汗；1806年败于布哈拉，渡阿姆河时溺死', 'probable', 'exact', 'exact'),
    ('R015031', 'Muhammad Rahim I', '穆罕默德·拉希姆一世', 1806, 1825, 'son of Avaz; conquered the lower delta (1811); visited by Muraviev (1820)', '阿瓦兹之子；征服下游三角洲（1811年）；穆拉维约夫来访（1820年）', 'probable', 'exact', 'exact'),
    ('R015032', 'Allah Quli', '阿拉·库利', 1825, 1842, 'son of Muhammad Rahim I; took Merv and Sarakhs; repelled Perovsky\'s expedition (1839–1840)', '穆罕默德·拉希姆一世之子；取梅尔夫与萨拉赫斯；挫败佩罗夫斯基之远征（1839—1840年）', 'probable', 'exact', 'exact'),
    ('R015033', 'Muhammad Rahim Quli', '穆罕默德·拉希姆·库利', 1842, 1846, 'son of Allah Quli (ruwiki 1842–1845)', '阿拉·库利之子（俄文维基作1842—1845年）', 'probable', 'exact', 'exact'),
    ('R015034', 'Muhammad Amin', '穆罕默德·阿明', 1846, 1855, 'son of Allah Quli; killed before Sarakhs, 19 March 1855 (ruwiki 1845–1855)', '阿拉·库利之子；1855年3月19日阵亡于萨拉赫斯城下（俄文维基作1845—1855年）', 'probable', 'exact', 'exact'),
    ('R015035', 'Abdullah', '阿卜杜拉', 1855, 1855, 'grandson of Eltuzar\'s brother; enthroned by the defeated army, killed by Turkmen rebels', '伊勒图泽尔兄弟之孙；为败军所立，为土库曼叛军所杀', 'probable', 'exact', 'exact'),
    ('R015036', 'Qutlugh Murad', '库特鲁格·穆拉德', 1855, 1856, 'brother of Abdullah; assassinated', '阿卜杜拉之弟；遇刺', 'probable', 'exact', 'exact'),
    ('R015037', 'Mahmud', '马哈茂德', 1856, 1856, 'commented out in the enwiki list as perhaps the same as Qutlugh Murad; kept as legacy, disputed', '英文维基表注释为或即库特鲁格·穆拉德；作旧数据保留，有争议', 'disputed', 'exact', 'exact'),
    ('R015038', 'Sayyid Muhammad', '赛义德·穆罕默德', 1856, 1864, 'son of Muhammad Rahim I; civil war, famine and plague; Vámbéry\'s visit (1863)', '穆罕默德·拉希姆一世之子；内战、饥荒与瘟疫；万贝里来访（1863年）', 'probable', 'exact', 'exact'),
    ('R015039', 'Muhammad Rahim II', '穆罕默德·拉希姆二世', 1864, 1873, 'son of Sayyid Muhammad, from 10 September 1864; reigned to 1910 (the protectorate years are a dependency gap, not stored)', '赛义德·穆罕默德之子，1864年9月10日即位；在位至1910年（保护国时期属依附中断，不存录）', 'probable', 'exact', 'exact'),
]
for rid, en_, zh_, s_, e_, xe, xz, c_, sp_, ep_ in KH:
    R(KHV, rid, en_, zh_, s_, e_, KHAN, lst=LKH, src=SKH, x_en=xe, x_zh=xz, cert=c_, sp=sp_, ep=ep_)
for rid, why in [('R015005', 'S181: Tahir (1740–1742), a Janid of Bukhara appointed by Nadir Shah, reigned in the Afsharid gap (1740–1747), not stored'),
                 ('R015006', 'S181: Nurali I (1741–1742), the Kazakh who expelled Nadir\'s garrison for some months, reigned in the Afsharid gap, not stored'),
                 ('R015007', 'S181: Abu Muhammad (1742), appointed by the returning Persians, reigned in the Afsharid gap, not stored'),
                 ('R015008', 'S181: Abu al-Ghazi II (1742–1745/1747), son of Ilbars II under the Persian occupation, reigned in the Afsharid gap, not stored')]:
    DROP(rid, why)
R(KHV, 'R023550', 'Muhammad Amin Inaq', '穆罕默德·阿敏·伊纳克', 1763, 1790, INAQ, 'effective_ruler', lst=LKH, src=SKH, sp='circa', x_en='Qongrat biy, inaq of Khwarazm c. 1763–1790 (ruwiki; Howorth 1755–1782); defeated the Turkmens (1770) and Bukhara (1782); ruled through steppe khans (title rule v1.10; legacy 1770)', x_zh='弘吉剌部比伊，约1763—1790年任花剌子模伊纳克（俄文维基；霍沃思作1755—1782年）；败土库曼人（1770年）与布哈拉（1782年）；借草原诸汗统治（名号规则v1.10；旧数据作1770年）', cert='disputed')
R(KHV, 'R023551', 'Avaz Inaq', '阿瓦兹·伊纳克', 1790, 1804, INAQ, 'effective_ruler', lst=LKH, src=SKH, x_en='son of Muhammad Amin; suppressed the delta rising (1793)', x_zh='穆罕默德·阿敏之子；平定三角洲之乱（1793年）')
R(KHV, '', 'Isfandiyar', '伊斯凡迪亚尔', 1917, 1918, KHAN, lst=LKH, src=SKH + ';' + KELLER, alt_en='Isfandiyar Jurji Bahadur', alt_zh='伊斯凡迪亚尔·朱尔吉·巴哈杜尔', x_en='son of Muhammad Rahim II; khan from 1910; killed on Junaid Khan\'s orders (1 October 1918)', x_zh='穆罕默德·拉希姆二世之子；1910年起为汗；1918年10月1日奉朱奈德汗之命被杀')
R(KHV, '', 'Sayid Abdullah', '赛义德·阿卜杜拉', 1918, 1920, KHAN, lst=LKH, src=SKH + ';' + KELLER, x_en='brother of Isfandiyar, installed by Junaid Khan; abdicated 2 February 1920', x_zh='伊斯凡迪亚尔之弟，朱奈德汗所立；1920年2月2日退位')
R(KHV, '', 'Junaid Khan', '朱奈德汗', 1918, 1920, 'title.serdar', 'effective_ruler', lst=('enwiki "Khanate of Khiva", "Junaid Khan (Basmachi leader)"; Keller', '英文维基“希瓦汗国”“朱奈德汗（巴斯马奇首领）”；凯勒'), src='enwiki;' + KELLER, x_en='Yomut Turkmen chief; seized Khiva (January 1918) and ruled through Sayid Abdullah until defeated by the Red Army (1920)', x_zh='约穆特土库曼首领；1918年1月夺取希瓦，借赛义德·阿卜杜拉统治，至为红军所败（1920年）')

# --- Khanate of Kokand (enwiki "Khanate of Kokand" (rulers); Iranica "Kokand"; ruwiki "Кокандское ханство" (list))
LKO = ('enwiki "Khanate of Kokand" (rulers); Iranica "Kokand"; ruwiki "Кокандское ханство"', '英文维基“浩罕汗国”（君主）；伊朗百科“浩罕”；俄文维基“浩罕汗国”')
SKO = 'enwiki;' + IR_KOK + ';' + RU
R(KOK, 'R016201', 'Shahrukh', '沙赫鲁赫', 1709, 1722, BIY, lst=LKO, src=SKO, x_en='chief of the Ming; founded Eski Qurghan near Kokand (1709)', x_zh='明格部首领；于浩罕附近筑旧堡（1709年）')
R(KOK, 'R016202', 'Abd al-Rahim', '阿卜杜勒-拉希姆', 1722, 1734, BIY, lst=LKO, src=SKO, x_en='son of Shahrukh; took Khujand and briefly Samarkand; murdered at Khujand (1734; legacy 1733)', x_zh='沙赫鲁赫之子；取忽毡，一度据撒马尔罕；1734年遇刺于忽毡（旧数据作1733年）')
R(KOK, 'R016203', 'Abd al-Karim', '阿卜杜勒-卡里姆', 1734, 1751, BIY, lst=LKO, src=SKO, x_en='son of Shahrukh; built the new capital Kokand (1740); defended it against the Dzungars (1745)', x_zh='沙赫鲁赫之子；建新都浩罕（1740年）；抵御准噶尔（1745年）')
R(KOK, 'R016204', 'Irdana', '伊尔达纳', 1751, 1752, BIY, lst=LKO, src=SKO, x_en='son of Abd al-Rahim; ousted when the Dzungars enthroned Baba Biy; restored 1753 (second row)', x_zh='阿卜杜勒-拉希姆之子；准噶尔立巴巴·比时被逐；1753年复位（见第二行）')
R(KOK, '', 'Baba Biy', '巴巴·比', 1752, 1753, BIY, lst=LKO, src=SKO, x_en='son of Abd al-Karim, a hostage of the Dzungars, who enthroned him; executed by the Kokandis as their puppet (a year, too short for a gap)', x_zh='阿卜杜勒-卡里姆之子，准噶尔之人质，为其所立；浩罕人视为傀儡而处死之（仅一年，不足以设中断）')
R(KOK, '', 'Irdana', '伊尔达纳', 1753, 1769, BIY, lst=LKO, src=SKO, x_en='second reign; relations with the Qing; took Tashkent briefly (1765)', x_zh='第二次在位；与清朝建立关系；一度取塔什干（1765年）')
R(KOK, '', 'Sulayman', '苏莱曼', 1769, 1770, BIY, lst=LKO, src=SKO, x_en='grandson of Shahrukh; murdered after three or six months', x_zh='沙赫鲁赫之孙；在位三或六个月后遇刺')
R(KOK, 'R016205', 'Narbuta', '纳尔布塔', 1770, 1799, BIY, lst=LKO, src=SKO + ';' + KELLER, x_en='grandson of Abd al-Karim (legacy 1769)', x_zh='阿卜杜勒-卡里姆之孙（旧数据作1769年）')
R(KOK, 'R016206', 'Alim', '阿里木', 1799, 1811, KHAN, lst=LKO, src=SKO, x_en='son of Narbuta; took the title khan (before 1809–1810, Iranica gives no year); conquered Khujand and Tashkent; murdered 1810–1811 (legacy 1810)', x_zh='纳尔布塔之子；称汗（1809—1810年前，伊朗百科未载年份）；征服忽毡与塔什干；1810—1811年遇刺（旧数据作1810年）')
R(KOK, 'R016207', 'Umar', '乌马尔', 1811, 1822, KHAN, lst=LKO, src=SKO, x_en='brother of Alim, whom he killed; took Turkestan (1816) (legacy from 1810)', x_zh='阿里木之弟，杀之；取突厥斯坦（1816年）（旧数据自1810年）')
R(KOK, 'R016208', 'Madali', '马达里', 1822, 1842, KHAN, lst=LKO, src=SKO, alt_en='Muhammad Ali Khan', alt_zh='穆罕默德·阿里汗', x_en='son of Umar, aged twelve at his accession; executed by Nasrullah of Bukhara (May 1842)', x_zh='乌马尔之子，即位时十二岁；1842年5月为布哈拉之纳斯鲁拉所杀')
R(KOK, 'R016209', 'Sultan Mahmud', '苏丹·马哈茂德', 1841, 1842, KHAN, lst=('Keller; ruwiki "Кокандское ханство"', '凯勒；俄文维基“浩罕汗国”'), src=KELLER + ';' + RU, x_en='son of Umar; khan for weeks in April 1842, killed with his brother (Keller 1841–1842)', x_zh='乌马尔之子；1842年4月为汗数周，与其兄同被杀（凯勒作1841—1842年）', cert='disputed')
R(KOK, 'R016210', 'Shir Ali', '希尔·阿里', 1842, 1844, KHAN, lst=LKO, src=SKO, x_en='great-grandson of Abd al-Karim; raised by the Kokandis who expelled the Bukharan governor (June 1842); killed (ruwiki to February 1845; legacy 1845)', x_zh='阿卜杜勒-卡里姆之曾孙；逐布哈拉总督后浩罕人立之（1842年6月）；被杀（俄文维基作至1845年2月；旧数据作1845年）')
R(KOK, '', 'Murad Beg', '穆拉德·伯克', 1844, 1844, KHAN, lst=LKO, src=SKO, x_en='son of Alim Khan; reigned eleven days (ruwiki 1845)', x_zh='阿里木汗之子；在位十一日（俄文维基作1845年）')
R(KOK, 'R016211', 'Khudayar', '胡达雅尔', 1844, 1858, KHAN, lst=LKO, src=SKO, x_en='son of Shir Ali; proclaimed by the Qipchaq leader Musulmonqul (1844); first reign (legacy from 1845)', x_zh='希尔·阿里之子；为钦察首领穆苏尔曼库尔所立（1844年）；首次在位（旧数据自1845年）')
R(KOK, '', 'Musulmonqul', '穆苏尔曼库尔', 1844, 1852, 'title.mingbashi', 'effective_ruler', lst=LKO, src=SKO, x_en='Qipchaq chief and mingbashi, regent for Khudayar until Khudayar\'s coup routed the Qipchaqs (October 1852)', x_zh='钦察部首领、明巴什，胡达雅尔之摄政，至胡达雅尔政变击溃钦察人（1852年10月）')
R(KOK, 'R016212', 'Malla', '马拉', 1858, 1862, KHAN, lst=LKO, src=SKO, alt_en='Muhammad Malla Beg', alt_zh='穆罕默德·马拉·伯克', x_en='brother of Khudayar, whom he overthrew; killed (1862)', x_zh='胡达雅尔之兄，推翻之；1862年被杀')
R(KOK, '', 'Shah Murad', '沙·穆拉德', 1862, 1862, KHAN, lst=LKO, src=SKO, x_en='son of Sarymsak Khan; puppet khan February–June 1862', x_zh='萨雷姆萨克汗之子；1862年2—6月之傀儡汗')
R(KOK, 'R016213', 'Khudayar', '胡达雅尔', 1862, 1863, KHAN, lst=LKO, src=SKO, x_en='second reign', x_zh='第二次在位')
R(KOK, 'R016214', 'Sultan Sayyid', '苏丹·赛义德', 1863, 1865, KHAN, lst=LKO, src=SKO, x_en='son of Malla; nominal khan under Alimqul', x_zh='马拉之子；阿里姆库尔治下之名义之汗')
R(KOK, 'R016215', 'Alimqul', '阿里姆库尔', 1863, 1865, ATALIQ, 'effective_ruler', lst=LKO, src=SKO, x_en='Kyrgyz commander, regent (ataliq) under Sultan Sayyid; fell defending Tashkent (May 1865); never took the title khan (Iranica; legacy role monarch corrected)', x_zh='吉尔吉斯将领，苏丹·赛义德之摄政（阿塔利克）；1865年5月守塔什干阵亡；从未称汗（伊朗百科；旧数据之角色“君主”已改正）')
R(KOK, '', 'Khudayqoli', '胡代库利', 1865, 1865, KHAN, lst=LKO, src=SKO, alt_en='Bil Bahchi Khan', alt_zh='比勒·巴赫奇汗', x_en='grandson of Alim Khan; khan May–July 1865, driven out by Muzaffar of Bukhara', x_zh='阿里木汗之孙；1865年5—7月为汗，为布哈拉之穆扎法尔所逐')
R(KOK, 'R016216', 'Khudayar', '胡达雅尔', 1865, KOK_END if A1 else 1875, KHAN, lst=LKO, src=SKO, x_en='third reign, restored by Muzaffar of Bukhara (1865); accepted the trade treaty of 1868; ' + ('reigned to his flight to Tashkent (July 1875; the protectorate years are not stored)' if A1 else 'fled to Tashkent (July 1875)'),
  x_zh='第三次在位，布哈拉之穆扎法尔扶其复位（1865年）；接受1868年贸易条约；' + ('在位至其逃往塔什干（1875年7月；保护国时期不存录）' if A1 else '逃往塔什干（1875年7月）'))
if not A1:
    R(KOK, '', 'Nasruddin', '纳斯尔丁', 1875, 1875, KHAN, lst=LKO, src=SKO, x_en='son of Khudayar, raised by the insurgents (July 1875); recognised himself as Russia\'s vassal de jure; first reign', x_zh='胡达雅尔之子，为起事者所立（1875年7月）；在法律上承认为俄国藩属；首次在位')
    R(KOK, '', 'Pulad', '普拉德', 1875, 1876, KHAN, lst=LKO, src=SKO, x_en='pretender who led the rising against Russia; captured and executed by Skobelev (1876)', x_zh='领导反俄起义之觊觎者；为斯科别列夫所擒处死（1876年）', cert='disputed')
    R(KOK, '', 'Nasruddin', '纳斯尔丁', 1876, 1876, KHAN, lst=LKO, src=SKO, x_en='second reign, January–February 1876, until the annexation', x_zh='第二次在位，1876年1—2月，至汗国被兼并')

# --- Tashkent State (enwiki "Tashkent (state)"; ruwiki "Ташкентское государство")
LT = ('enwiki "Tashkent (state)"; ruwiki "Ташкентское государство"', '英文维基“塔什干（国家）”；俄文维基“塔什干国”')
ST = 'enwiki;' + RU
R(TSH, 'R016636', 'Yunus Khoja', '尤努斯·和卓', 1784, 1801, HAKIM, lst=LT, src=ST, x_en='hakim of Sheikhantaur, of the Khovendi Tahur khoja family; ruler (wali) of Tashkent, styled ishan; died 1215 AH (1800/1801)', x_zh='谢赫汉陶尔之哈基姆，霍文迪·塔胡尔和卓家族；塔什干之主（瓦利），自称伊禅；伊斯兰历1215年（1800/1801年）卒')
R(TSH, 'R016637', 'Muhammad Khoja', '穆罕默德·和卓', 1801, 1805, HAKIM, lst=LT, src=ST, x_en='eldest son of Yunus Khoja; four Kokandi invasions', x_zh='尤努斯·和卓长子；浩罕四度入侵')
R(TSH, 'R016638', 'Sultan Khoja', '苏丹·和卓', 1805, 1807, HAKIM, lst=LT, src=ST, x_en='son of Yunus Khoja', x_zh='尤努斯·和卓之子')
R(TSH, 'R016639', 'Hamid Khoja', '哈米德·和卓', 1807, 1808, HAKIM, lst=LT, src=ST, x_en='son of Yunus Khoja; confirmed by Umar Beg as Kokand\'s vassal (1807) before Alim Khan took the city (1808)', x_zh='尤努斯·和卓之子；1807年获乌马尔·伯克确认为浩罕藩臣，1808年阿里木汗取其城')

# --- Kenesary and the Kara-Kyrgyz Khanate
R(KEN, 'R014518', 'Kenesary', '克涅萨雷', 1841, 1847, KHAN, lst=('enwiki "Kenesary Qasymuly", "List of Kazakh khans"', '英文维基“克涅萨雷·卡瑟姆勒”“哈萨克汗列表”'), src='enwiki', x_en='grandson of Abylai; in revolt from 1837, proclaimed khan in September 1841; killed by the Kyrgyz (April 1847)', x_zh='阿布赉之孙；1837年起反抗，1841年9月称汗；1847年4月为吉尔吉斯人所杀')
LKK = ('enwiki "Kara-Kyrgyz Khanate", "Ormon Khan", "Umetaaly"; WorldStatesmen', '英文维基“喀喇吉尔吉斯汗国”“奥尔蒙汗”“乌梅塔利”；WorldStatesmen')
R(KKY, 'R018252', 'Ormon', '奥尔蒙', 1842, 1854, KHAN, lst=LKK, src='enwiki;' + WS, alt_en='Ormon Niyazbek uulu', alt_zh='奥尔蒙·尼亚兹别克乌卢', x_en='Sarybagysh chief, raised khan at a kurultai near Kochkor (summer 1842); captured and killed by the Bugu (1854)', x_zh='萨雷巴格什部首领，1842年夏于科奇科尔附近之忽里台被立为汗；1854年为布古部所擒杀')
if A7:
    DROP('R018253', 'S181 D7 a: Umetaaly (1854–1867), a disputed khan of the Sarybagysh remnant after the khanate disintegrated (1854), outside the span; noted in the span note')
else:
    R(KKY, 'R018253', 'Umetaaly', '乌梅塔利', 1854, 1867, KHAN, lst=LKK, src='enwiki', x_en='son of Ormon; a disputed khan of the fragmented khanate; submitted to Russia (autumn 1867)', x_zh='奥尔蒙之子；分裂汗国之有争议之汗；1867年秋降俄', cert='disputed')
assert USED == LEGACY, (sorted(LEGACY - USED), sorted(USED - LEGACY))

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in B5:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='', ep=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W, primary=True):
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, e, 'true' if (i == 0 and primary) else 'false', nen, nzh, cert, src)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo < hi or (lo == hi and a == b):
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
ABS, FEUD, DUAL, TRIB = 'gov.mon.absolute', 'gov.mon.feudal', 'gov.mon.dual', 'gov.confed.tribal'
SUN = 'rel.sunni_islam'
CHT, PER, KAZL, KYRL = 'lang.chagatai_turkic', 'lang.persian', 'lang.kazakh', 'lang.kyrgyz'
KZ_GOV = ('Elected Chinggisid (töre) khans over the tribes, with the sultans and the councils of biys', '由成吉思汗系（托列）诸汗统领诸部，诸苏丹与比伊议事会辅之')
KZ_LANG = ('Turki (Chagatai) of the khans\' letters and chancery', '诸汗书信与文书所用突厥语（察合台语）')
KZ_SPOKEN = ('Kazakh, spoken by the tribes', '诸部所操之哈萨克语')
KZ_REL = ('Sunni Islam (Hanafi), with steppe customary law and older beliefs', '逊尼派伊斯兰教（哈乃斐派），兼草原习惯法与旧有信仰')
KZ_ETH = ('Kazakh tribes under khans of the töre (Chinggisid) house', '托列（成吉思汗系）诸汗统领之哈萨克诸部')
for pid, cap_rows in ((KAZ, [('place.turkistan', 1465, 1718, 'Turkestan (Yasi), with the shrine of Ahmad Yasawi; the khans also moved with their ordas (Sighnaq and Sauran earlier)', '突厥斯坦（雅西），有艾哈迈德·亚萨维陵；诸汗亦随斡耳朵迁徙（早期驻昔格纳黑与扫兰）')]),
                      (JUN, [('place.itinerant', 1718, JUN_END, 'The khan\'s mobile orda in the western steppe; no fixed seat', '西部草原上汗之流动斡耳朵；无固定驻地')]),
                      (MID, [('place.turkistan', 1718, 1771, 'Turkestan, seat of Bolat, Sameke and Abilmambet', '突厥斯坦，博拉特、萨梅克与阿比勒曼别特之驻地')] + ([('place.itinerant', 1771, MID_END, 'The ordas of Abylai and Vali in the northern steppe (Kokshetau, Syrymbet)', '阿布赉与瓦利于北部草原之斡耳朵（科克舍套、瑟雷姆别特）')] if MID_END > 1771 else []))):
    att_all(pid, 'government_type', TRIB, '', *KZ_GOV)
    for i, (pl, s, e, nen, nzh) in enumerate(cap_rows):
        att(pid, 'capital', pl, 'seat', s, e, 'true' if i == 0 else 'false', nen, nzh)
    att_all(pid, 'religion', SUN, 'official', *KZ_REL)
    att_all(pid, 'language', CHT, 'official', *KZ_LANG)
    att_all(pid, 'language', KAZL, 'predominant', *KZ_SPOKEN, primary=False)
    att_all(pid, 'ethnic_group', 'eth.kazakh', 'ruling', *KZ_ETH)
if A5:
    att_all(SEN, 'government_type', TRIB, '', 'Khans at Tashkent over the Senior jüz tribes, with the Dulat elder Tole Bi', '驻塔什干之汗统领大玉兹诸部，杜拉特长老托列比辅之')
    att_all(SEN, 'capital', 'place.tashkent', 'seat', 'Tashkent', '塔什干')
    att_all(SEN, 'religion', SUN, 'official', *KZ_REL)
    att_all(SEN, 'language', CHT, 'official', *KZ_LANG)
    att_all(SEN, 'language', KAZL, 'predominant', *KZ_SPOKEN, primary=False)
    att_all(SEN, 'ethnic_group', 'eth.kazakh', 'ruling', *KZ_ETH)
# Khanate of Bukhara
att_rng(BKH, 'government_type', FEUD, '', 1501, 1599, 'true', 'A supreme khan over appanages held by the Shaybanid lineages (Samarkand, Bukhara, Tashkent, Balkh)', '大汗统领昔班尼诸支所据之封地（撒马尔罕、布哈拉、塔什干、巴尔赫）')
att_rng(BKH, 'government_type', ABS, '', 1599, 1747, 'false', 'Janid khans at Bukhara with the heir at Balkh and the Uzbek tribal begs', '驻布哈拉之札尼系诸汗，储君镇巴尔赫，乌兹别克部落诸伯克辅之')
att_rng(BKH, 'government_type', DUAL, '', 1747, 1785, 'false', 'Manghit ataliqs ruling through Janid figurehead khans (title rule v1.10)', '曼格特诸阿塔利克借札尼系傀儡汗统治（名号规则v1.10）')
att(BKH, 'capital', 'place.samarkand', 'seat', 1501, 1533, 'true', 'Samarkand, the seat of Muhammad Shaybani and Kuchkunji (the appanage capitals shifted)', '撒马尔罕，穆罕默德·昔班尼与库丘孔吉之驻地（诸封地之都屡移）')
att_rng(BKH, 'capital', 'place.bukhara', 'seat', 1533, 1785, 'false', 'Bukhara, capital from Ubaydullah (1533) and permanently from Abdullah II (1562)', '布哈拉，乌拜杜拉时（1533年）为都，阿卜杜拉二世起（1562年）为永久之都')
att_all(BKH, 'religion', SUN, 'official', 'Sunni Islam (Hanafi), with the Naqshbandi order', '逊尼派伊斯兰教（哈乃斐派），纳克什班迪教团')
att_all(BKH, 'language', PER, 'official', 'Persian of the court, chancery and histories', '宫廷、文书与史书所用波斯语')
att_all(BKH, 'language', CHT, 'official', 'Chagatai Turkic of the Uzbek dynasty and tribes (Shaybani\'s divan)', '乌兹别克王朝与诸部之察合台突厥语（昔班尼之诗集）', primary=False)
att_all(BKH, 'ethnic_group', 'eth.uzbek', 'ruling', 'The Shaybanid and Janid khans and the Manghit ataliqs with the Uzbek tribes', '昔班尼与札尼诸汗、曼格特诸阿塔利克及乌兹别克诸部')
# Emirate of Bukhara
att_all(EMB, 'government_type', ABS, '', 'Manghit emirs ruling with Islamic legitimacy (amir al-mu\'minin), the qushbegi and the begs of the provinces', '以伊斯兰正统（信士之长）统治之曼格特埃米尔，库什别吉与诸省伯克辅之')
att_all(EMB, 'capital', 'place.bukhara', 'seat', 'Bukhara (the Ark)', '布哈拉（阿克城堡）')
att_all(EMB, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(EMB, 'language', PER, 'official', 'Persian of the court and chancery', '宫廷与文书所用波斯语')
att_all(EMB, 'language', CHT, 'official', 'Chagatai (Uzbek) Turkic of the dynasty and tribes', '王朝与诸部之察合台（乌兹别克）突厥语', primary=False)
att_all(EMB, 'ethnic_group', 'eth.uzbek', 'ruling', 'The Manghit dynasty of the Uzbek Manghit tribe', '乌兹别克曼格特部之曼格特王朝')
# Khanate of Khiva
att_rng(KHV, 'government_type', ABS, '', 1511, 1763, 'true', 'Arabshahid khans and later khans of the Uzbek begs\' choice, with the Uzbek tribes and Turkmen auxiliaries', '阿拉布沙系诸汗及后来乌兹别克诸伯克所择之汗，乌兹别克诸部与土库曼辅军')
att_rng(KHV, 'government_type', DUAL, '', 1763, 1804, 'false', 'Qongrat inaqs ruling through steppe khans (title rule v1.10)', '弘吉剌伊纳克借草原诸汗统治（名号规则v1.10）')
att_rng(KHV, 'government_type', ABS, '', 1804, 1917, 'false', 'Qongrat khans with a court bureaucracy (the inaq and the mehtar)', '弘吉剌诸汗，宫廷官僚（伊纳克与梅赫塔尔）辅之')
att_rng(KHV, 'government_type', DUAL, '', 1917, 1920, 'false', 'Junaid Khan ruling through the Qongrat khans (1918–1920)', '朱奈德汗借弘吉剌诸汗统治（1918—1920年）')
att_rng(KHV, 'capital', 'place.gurganj', 'seat', 1511, 1598, 'true', 'Urgench (Konye-Urgench) on the Daryaliq', '达里亚利克河畔之玉龙杰赤（库尼亚-乌尔根奇）')
att_rng(KHV, 'capital', 'place.khiva', 'seat', 1598, 1920, 'false', 'Khiva, the capital from Arab Muhammad (c. 1600) as the western branch of the Oxus dried up', '希瓦，阿拉伯·穆罕默德时（约1600年）阿姆河西支干涸后为都')
att_all(KHV, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(KHV, 'language', CHT, 'official', 'Chagatai (Uzbek) Turkic of the chancery and the court histories (Abu al-Ghazi, Munis)', '文书与宫廷史（阿布勒加齐、穆尼斯）所用察合台（乌兹别克）突厥语')
att_all(KHV, 'language', PER, 'official', 'Persian in scholarship and poetry', '学术与诗歌所用波斯语', primary=False)
att_all(KHV, 'ethnic_group', 'eth.uzbek', 'ruling', 'The Arabshahid (Shaybanid) khans and the Qongrat dynasty of the Uzbek tribes; Turkmen and Karakalpak subjects', '阿拉布沙（昔班尼）系诸汗与乌兹别克诸部之弘吉剌王朝；土库曼与卡拉卡尔帕克臣民')
# Khanate of Kokand
att_all(KOK, 'government_type', ABS, '', 'Biys and from Alim khans of the Ming house, with a standing army and the mingbashi', '明格家族之比、阿里木起为汗，常备军与明巴什辅之')
att_rng(KOK, 'capital', 'place.kokand', 'seat', 1709, KOK_END, 'true', 'Kokand, rebuilt by Abd al-Karim (1740); Eski Qurghan and Dehkan-Tuda before', '浩罕，阿卜杜勒-卡里姆重建（1740年）；此前为旧堡与德赫坎-图达')
att_all(KOK, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(KOK, 'language', PER, 'official', 'Persian of the court, chancery and histories', '宫廷、文书与史书所用波斯语')
att_all(KOK, 'language', CHT, 'official', 'Chagatai Turkic, the second language of the court', '察合台突厥语，宫廷之第二语言', primary=False)
att_all(KOK, 'ethnic_group', 'eth.uzbek', 'ruling', 'The Shahrukhid house of the Ming Uzbeks', '明格部乌兹别克之沙赫鲁赫家族')
# Tashkent, Kenesary, Kara-Kyrgyz
att_all(TSH, 'government_type', ABS, '', 'A hereditary khoja ruler with a council of the elders of the four quarters (Iranica calls it a "Khoja theocracy")', '世袭和卓统治者，四区长老议事会辅之（伊朗百科称“和卓神权政治”）')
att_all(TSH, 'capital', 'place.tashkent', 'seat', 'Tashkent', '塔什干')
att_all(TSH, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(TSH, 'language', CHT, 'official', 'Turki (Uzbek) in the state correspondence (ruwiki)', '国书所用突厥语（乌兹别克语）（俄文维基）')
att_all(TSH, 'ethnic_group', 'eth.uzbek', 'ruling', 'The khoja family of Shaykh Khovendi Tahur; Uzbek, Tajik and Kazakh subjects', '谢赫·霍文迪·塔胡尔之和卓家族；乌兹别克、塔吉克与哈萨克臣民', cert='disputed')
att_all(KEN, 'government_type', TRIB, '', 'A khan elected by the clans of the three jüz, with a council and his own officials', '三玉兹诸部所推之汗，有议事会与官员')
att_all(KEN, 'capital', 'place.itinerant', 'seat', 'The khan\'s camp in the Turgai and Syr Darya steppe, later Semirechye', '汗之营帐，在图尔盖与锡尔河草原，后在七河')
att_all(KEN, 'religion', SUN, 'official', *KZ_REL)
att_all(KEN, 'language', CHT, 'official', *KZ_LANG)
att_all(KEN, 'language', KAZL, 'predominant', *KZ_SPOKEN, primary=False)
att_all(KEN, 'ethnic_group', 'eth.kazakh', 'ruling', *KZ_ETH)
att_all(KKY, 'government_type', TRIB, '', 'A khan over the northern Kyrgyz tribes with a council of biys and the Ormon code', '统领北吉尔吉斯诸部之汗，比伊议事会与奥尔蒙法典辅之')
att_all(KKY, 'capital', 'place.ormon_korgon', 'seat', 'Ormon\'s fortress at the San-Tash pass (summer seat), with Baisoorun', '奥尔蒙于桑塔什山口之堡（夏季驻地），兼拜索伦')
att_all(KKY, 'religion', SUN, 'official', 'Sunni Islam, advocated by Ormon', '逊尼派伊斯兰教，奥尔蒙倡导之')
att_all(KKY, 'language', KYRL, 'official', 'Kyrgyz', '吉尔吉斯语')
att_all(KKY, 'ethnic_group', 'eth.kyrgyz', 'ruling', 'The Sarybagysh and the northern Kyrgyz tribes', '萨雷巴格什部与北吉尔吉斯诸部')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
GIS = ('gis', CLIO, 'probable')
EST = ('estimate', W, 'disputed')
def MZ(a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    return (a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh)
def EZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, 'estimate', W, 'disputed', p, py, *EST, nen, nzh)
def GZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, *GIS, p, py, *EST, nen, nzh)
POPE = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
KZG = ('Area: Cliopatria polygon "Kazakh Khanate" {} (the steppe range, larger than effective control; calibration list). ', '面积：Cliopatria“Kazakh Khanate”{}年多边形（草原范围，大于实控；列入校准清单）。')
def kzg(span_, a, ay, p):
    return GZ(a, ay, p, ay, KZG[0].format(span_) + POPE[0], KZG[1].format(span_) + POPE[1])
MEAS = {
    KAZ: [kzg('1487–1491', 2323.4, 1490, 0.8), kzg('1521–1528', 2400.4, 1525, 1.0), kzg('1588–1594', 2559.8, 1590, 1.2),
          kzg('1600–1608', 2652.4, 1605, 1.4), kzg('1687–1717', 2213.7, 1700, 1.6)],
    JUN: [EZ(850, 1735, 0.5, 1735, 'Area: estimate for the steppe between the Ural, the Aral Sea and the Turgai (Cliopatria draws one "Kazakh Khanate" to 1847). ' + POPE[0], '面积：乌拉尔河、咸海与图尔盖之间草原之估计（Cliopatria至1847年只绘一个“Kazakh Khanate”）。' + POPE[1]),
          EZ(800, 1770, 0.55, 1770, 'Area: estimate after the Russian line on the Ural and the Orenburg forts. ' + POPE[0], '面积：俄国乌拉尔防线与奥伦堡诸堡建立后之估计。' + POPE[1])],
    MID: [EZ(1300, 1740, 0.6, 1740, 'Area: estimate for the central and northern steppe from the Syr Darya to the Irtysh. ' + POPE[0], '面积：自锡尔河至额尔齐斯河之中部与北部草原之估计。' + POPE[1])]
         + [EZ(1500, 1775, 0.9, 1775, 'Area: estimate for Abylai\'s Middle and Senior jüz lands (the Junior jüz under Nurali not counted). ' + POPE[0], '面积：阿布赉之中、大玉兹领地之估计（努拉利之小玉兹不计）。' + POPE[1])]
         + ([EZ(1200, 1800, 0.7, 1800, 'Area: estimate for the Middle jüz under Vali. ' + POPE[0], '面积：瓦利治下中玉兹之估计。' + POPE[1])] if D4 != 'c' else []),
    BKH: [GZ(1747.8, 1508, 5.0, 1508, 'Area: Cliopatria polygon "Shaybanids" 1507–1511 (with Khorasan and Khwarazm). ' + POPE[0], '面积：Cliopatria“Shaybanids”1507—1511年多边形（含呼罗珊与花剌子模）。' + POPE[1]),
          EZ(600, 1535, 3.5, 1535, 'Area: estimate for the appanage khanate from Tashkent to Balkh (Cliopatria\'s "Khanate of Bukhara" alternates 384 and 767 thousand km² in these decades). ' + POPE[0], '面积：自塔什干至巴尔赫之分封汗国之估计（Cliopatria“Khanate of Bukhara”此数十年间在38.4万与76.7万平方公里之间交替）。' + POPE[1]),
          EZ(850, 1595, 4.5, 1595, 'Area: estimate under Abdullah II with Khorasan, Badakhshan and Khwarazm (Cliopatria 430 thousand km², without the conquests of 1588–1595). ' + POPE[0], '面积：阿卜杜拉二世治下含呼罗珊、巴达赫尚与花剌子模之估计（Cliopatria 43万平方公里，未计1588—1595年之征服）。' + POPE[1]),
          GZ(430.4, 1620, 3.6, 1620, 'Area: Cliopatria polygon "Khanate of Bukhara" 1609–1635. ' + POPE[0], '面积：Cliopatria“Khanate of Bukhara”1609—1635年多边形。' + POPE[1]),
          GZ(427.6, 1660, 3.8, 1660, 'Area: Cliopatria polygon 1636–1686. ' + POPE[0], '面积：Cliopatria 1636—1686年多边形。' + POPE[1]),
          GZ(342.0, 1725, 2.5, 1725, 'Area: Cliopatria polygon 1721–1737 (the khan\'s effective authority was much smaller). ' + POPE[0], '面积：Cliopatria 1721—1737年多边形（汗之实权范围远小于此）。' + POPE[1]),
          GZ(266.1, 1770, 2.4, 1770, 'Area: Cliopatria polygon 1757–1782. ' + POPE[0], '面积：Cliopatria 1757—1782年多边形。' + POPE[1])],
    EMB: [GZ(368.7, 1801, 2.6, 1801, 'Area: Cliopatria polygon "Emirate of Bukhara" 1800–1802. ' + POPE[0], '面积：Cliopatria“Emirate of Bukhara”1800—1802年多边形。' + POPE[1]),
          GZ(268.2, 1840, 2.45, 1840, 'Area: Cliopatria polygon 1822–1863. ' + POPE[0], '面积：Cliopatria 1822—1863年多边形。' + POPE[1]),
          GZ(218.8, 1865, 2.2, 1865, 'Area: Cliopatria polygon 1864–1867. ' + POPE[0], '面积：Cliopatria 1864—1867年多边形。' + POPE[1]),
          GZ(219.0, 1918, 1.5, 1918, 'Area: Cliopatria polygon 1918. Population: estimate (enwiki gives about 1.2 million for 1908).', '面积：Cliopatria 1918年多边形。人口：估计（英文维基载1908年约120万）。')],
    KHV: [GZ(125.5, 1550, 0.5, 1550, 'Area: Cliopatria polygon "Khanate of Khiva" 1521–1587. ' + POPE[0], '面积：Cliopatria“Khanate of Khiva”1521—1587年多边形。' + POPE[1]),
          GZ(125.3, 1630, 0.55, 1630, 'Area: Cliopatria polygon 1588–1717. ' + POPE[0], '面积：Cliopatria 1588—1717年多边形。' + POPE[1]),
          GZ(125.6, 1730, 0.6, 1730, 'Area: Cliopatria polygon 1721–1737. ' + POPE[0], '面积：Cliopatria 1721—1737年多边形。' + POPE[1]),
          GZ(334.1, 1750, 0.62, 1750, 'Area: Cliopatria polygon 1748–1751 (with the Turkmen and Kazakh margins). ' + POPE[0], '面积：Cliopatria 1748—1751年多边形（含土库曼与哈萨克边缘）。' + POPE[1]),
          GZ(334.3, 1780, 0.65, 1780, 'Area: Cliopatria polygon 1752–1790 (with the Turkmen and Kazakh margins). ' + POPE[0], '面积：Cliopatria 1752—1790年多边形（含土库曼与哈萨克边缘）。' + POPE[1]),
          GZ(847.8, 1840, 0.8, 1840, 'Area: Cliopatria polygon 1822–1855 (the Karakum and Ustyurt deserts with Merv). ' + POPE[0], '面积：Cliopatria 1822—1855年多边形（卡拉库姆与乌斯秋尔特沙漠，含梅尔夫）。' + POPE[1]),
          GZ(384.8, 1865, 0.75, 1865, 'Area: Cliopatria polygon 1864–1872. ' + POPE[0], '面积：Cliopatria 1864—1872年多边形。' + POPE[1]),
          GZ(384.8, 1918, 0.6, 1918, 'Area: Cliopatria polygon 1918 (the khanate as reduced in 1873). Population: estimate (enwiki gives 550,000 for 1911).', '面积：Cliopatria 1918年多边形（1873年缩减后之汗国）。人口：估计（英文维基载1911年55万）。')],
    KOK: [GZ(86.0, 1730, 0.6, 1730, 'Area: Cliopatria polygon "Khanate of Kokand" 1709–1787 (the Ferghana valley). ' + POPE[0], '面积：Cliopatria“Khanate of Kokand”1709—1787年多边形（费尔干纳河谷）。' + POPE[1]),
          GZ(85.8, 1790, 0.8, 1790, 'Area: Cliopatria polygon 1788–1802. ' + POPE[0], '面积：Cliopatria 1788—1802年多边形。' + POPE[1]),
          GZ(475.8, 1830, 5.0, 1830, 'Area: Cliopatria polygon 1822–1847 (with Tashkent, Turkestan and the Kyrgyz mountains). Population: estimate (enwiki: "more than 5 million" in the 1830s, nomads included).', '面积：Cliopatria 1822—1847年多边形（含塔什干、突厥斯坦与吉尔吉斯山地）。人口：估计（英文维基：1830年代“逾500万”，含游牧民）。'),
          GZ(411.8, 1860, 4.0, 1860, 'Area: Cliopatria polygon 1856–1863. ' + POPE[0], '面积：Cliopatria 1856—1863年多边形。' + POPE[1])]
         + ([] if A1 else [GZ(71.3, 1870, 2.0, 1870, 'Area: Cliopatria polygon 1868–1872 (the khanate reduced to the Ferghana valley). ' + POPE[0], '面积：Cliopatria 1868—1872年多边形（汗国缩减至费尔干纳河谷）。' + POPE[1])]),
    TSH: [EZ(45, 1798, 0.2, 1798, 'Area: estimate for Tashkent, the Syr Darya towns and the Senior jüz pastures (enwiki infobox c. 45,000 km²; no Cliopatria polygon). Population: estimate (enwiki 150,000–200,000).', '面积：塔什干、锡尔河诸城与大玉兹牧地之估计（英文维基信息框约4.5万平方公里；Cliopatria无多边形）。人口：估计（英文维基15万至20万）。')],
    KEN: [EZ(500, 1844, 0.3, 1844, 'Area: estimate for the steppe under Kenesary\'s control between the Turgai and the Syr Darya (Cliopatria\'s one "Kazakh Khanate" polygon to 1847 is not used). ' + POPE[0], '面积：克涅萨雷所控图尔盖至锡尔河之间草原之估计（不采用Cliopatria至1847年之单一“Kazakh Khanate”多边形）。' + POPE[1])],
    KKY: [EZ(120, 1848, 0.25, 1848, 'Area: estimate for the Issyk-Kul, Chu, Kochkor and Naryn valleys (no Cliopatria polygon). ' + POPE[0], '面积：伊塞克湖、楚河、科奇科尔与纳伦诸河谷之估计（Cliopatria无多边形）。' + POPE[1])]
         + ([] if A7 else [EZ(65, 1860, 0.15, 1860, 'Area: estimate for the Sarybagysh remnant on the Naryn and At-Bashy. ' + POPE[0], '面积：纳伦河与阿特巴什之萨雷巴格什残部之估计。' + POPE[1])])}
if A5:
    MEAS[SEN] = [EZ(320, 1730, 0.35, 1730, 'Area: estimate for Tashkent and the Senior jüz pastures on the Chu, Talas and Ili. ' + POPE[0], '面积：塔什干与楚河、塔拉斯河、伊犁河之大玉兹牧地之估计。' + POPE[1])]
ALL = B5 + [p for p in (JUN, MID, SEN) if p]
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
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
def _links(links, s, e):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    return out
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = _links(links, s, e)
    if not any(p in ALL for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, links):
    ev_ = d.event(eid)
    s, e = int(ev_['start']), int(ev_['end'] or ev_['start'])
    for pid, role, mark in _links(links, s, e):
        d.link_event(eid, pid, role, mark, source=W)
C = dict(start_precision='circa', end_precision='circa')
EVS = [
 ev('Raising of Kerei and Janibek', '克烈与贾尼别克被立为汗', 'evt.independence', 1465, 1465, [(KAZ, 'party', 'start'), (UZK, 'affected', '')],
    'The sultans Kerei and Janibek, who had left Abu\'l-Khayr\'s Uzbeks for Moghulistan with many tribes, were raised khans in the Chu valley (Tarikh-i Rashidi).', '离开阿布勒海尔之乌兹别克、率众多部落迁往蒙兀儿斯坦之苏丹克烈与贾尼别克于楚河流域被立为汗（《拉失德史》）。', src='enwiki;' + RU, **C),
 ev('Battle of Merv (1510)', '梅尔夫之战（1510年）', 'evt.battle', 1510, 1510, [(BKH, 'affected', 'phase'), (SAF, 'party', '')],
    'Shah Ismail I defeated and killed Muhammad Shaybani near Merv on 2 December 1510 and took Khorasan.', '1510年12月2日沙·伊斯玛仪一世于梅尔夫附近败杀穆罕默德·昔班尼，取呼罗珊。', wikidata='Q4132831', start_month=12, start_day=2),
 ev('Expulsion of the Safavid garrison from Khwarazm', '花剌子模驱逐萨非驻军', 'evt.revolt', 1511, 1511, [(KHV, 'party', 'start'), (SAF, 'affected', '')],
    'The people of Khwarazm rose against Shah Ismail\'s garrison, expelled it after months of fighting and raised the Arabshahid Ilbars as khan.', '花剌子模人起而反抗沙·伊斯玛仪之驻军，经数月战斗逐之，立阿拉布沙系之伊尔巴尔斯为汗。'),
 ev('Battle of Ghazdewan', '吉日杜万之战', 'evt.battle', 1512, 1512, [(BKH, 'party', ''), (SAF, 'party', '')],
    'Ubaydullah\'s Uzbeks destroyed the Safavid army of Najm-i Sani near Ghijduvan (12 November 1512), ending Babur\'s second rule in Samarkand.', '乌拜杜拉之乌兹别克军于吉日杜万附近歼萨非将领纳吉姆·萨尼之军（1512年11月12日），终结巴布尔第二次据撒马尔罕。', wikidata='Q4138186', start_month=11, start_day=12),
 ev('Battle of Jam', '贾姆之战', 'evt.battle', 1528, 1528, [(BKH, 'party', ''), (SAF, 'party', '')],
    'Shah Tahmasp I defeated Ubaydullah Khan near Jam in Khorasan (24 September 1528), relieving Herat.', '1528年9月24日沙·塔赫玛斯普一世于呼罗珊贾姆附近败乌拜杜拉汗，解赫拉特之围。', wikidata='Q12824074', start_month=9, start_day=24),
 ev('Bukharan conquest of Khwarazm (1593)', '布哈拉征服花剌子模（1593年）', 'evt.invasion', 1593, 1593, [(KHV, 'affected', 'end'), (BKH, 'party', '')],
    'Abdullah II of Bukhara conquered Khwarazm; the Arabshahid Haji Muhammad fled to Persia and returned only after Abdullah\'s death (1598).', '布哈拉之阿卜杜拉二世征服花剌子模；阿拉布沙系之哈吉·穆罕默德逃往波斯，阿卜杜拉卒（1598年）后方归。', src='enwiki;' + RU),
 ev('Tauekel\'s capture of Tashkent', '太乌克勒取塔什干', 'evt.invasion', 1598, 1598, [(KAZ, 'party', 'phase'), (BKH, 'affected', '')],
    'After Abdullah II\'s death Tauekel Khan took Tashkent, Turkestan and briefly Samarkand; he died of wounds, and Esim\'s peace left Tashkent with the Kazakhs.', '阿卜杜拉二世卒后太乌克勒汗取塔什干、突厥斯坦并一度据撒马尔罕；其伤重而卒，叶斯木议和后塔什干归哈萨克。', src='enwiki;' + RU),
 ev('Mughal occupation of Balkh', '莫卧儿占领巴尔赫', 'evt.invasion', 1646, 1647, [(BKH, 'affected', ''), ('P00782', 'party', '')],
    'Shah Jahan\'s armies occupied Balkh and Badakhshan, the Janid heir\'s appanage, but withdrew in 1647 after the Uzbek resistance (S176 C058: a phase of the khanate).', '沙贾汗之军占领札尼储君之封地巴尔赫与巴达赫尚，因乌兹别克之抵抗于1647年撤退（S176 C058：汗国之一阶段）。'),
 ev('Destruction of Bekovich-Cherkassky\'s expedition', '歼灭别科维奇-切尔卡斯基远征军', 'evt.battle', 1717, 1717, [(KHV, 'party', ''), (RUS, 'party', '')],
    'Shir Ghazi Khan defeated Peter I\'s expedition under Alexander Bekovich-Cherkassky, persuaded it to disperse and had its men killed or enslaved.', '希尔·加齐汗击败彼得一世所遣别科维奇-切尔卡斯基之远征军，诱其分散后尽杀或奴役之。'),
 ev('Kazakh–Dzungar War (1723–1730)', '哈萨克—准噶尔战争（1723—1730年）', 'evt.war', 1723, 1730, [(JUN, 'party', ''), (MID, 'party', ''), (SEN, 'party', ''), (DZU, 'party', '')],
    'Tsewang Rabtan\'s invasion (the "barefoot flight") overran the Syr Darya towns and Tashkent; the jüz united under Abu\'l-Khayr and won at Bulanty (1727) and Anrakay (1730).', '策妄阿拉布坦入侵（“赤脚逃难”）蹂躏锡尔河诸城与塔什干；诸玉兹合兵于阿布勒海尔之下，胜于布兰特（1727年）与阿内拉凯（1730年）。', src='enwiki;' + RU, wikidata='Q138545403'),
 ev('Abu\'l-Khayr\'s oath to Russia', '阿布勒海尔向俄国宣誓', 'evt.treaty', 1731, 1731, [(JUN, 'party', ''), (RUS, 'party', '')],
    'Before the envoy Tevkelev, Abu\'l-Khayr and his elders swore allegiance to Empress Anna (October 1731); the khan kept his own wars and embassies (tested, S176 R2).', '阿布勒海尔及诸长老于使者捷夫克列夫前向安娜女皇宣誓效忠（1731年10月）；汗仍自主用兵遣使（已检验，S176 R2）。', src='enwiki;' + RU, start_month=10),
 ev('Nadir Shah\'s conquest of Bukhara', '纳迪尔沙征服布哈拉', 'evt.invasion', 1740, 1740, [(BKH, 'affected', 'end' if A2 else ''), (AFS, 'party', '')],
    'Nadir Shah crossed the Oxus; Abu\'l-Fayz submitted at Chaharjui, ceded the lands south of the river and gave Bukharan troops to Nadir\'s army.', '纳迪尔沙渡阿姆河；阿布勒法伊兹于查尔朱降，割让河南之地，并以布哈拉军隶纳迪尔之军。', src='enwiki;' + KELLER),
 ev('Nadir Shah\'s conquest of Khiva', '纳迪尔沙征服希瓦', 'evt.invasion', 1740, 1740, [(KHV, 'affected', 'end'), (AFS, 'party', '')],
    'Nadir Shah took Khiva, executed Ilbars II for killing his envoys and freed thousands of Persian slaves; he set up the Janid Tahir as khan.', '纳迪尔沙取希瓦，以伊尔巴尔斯二世杀其使者而处死之，释放数千波斯奴隶；立札尼系之塔希尔为汗。', src='enwiki;' + IR_CHOR, start_month=11),
 ev('Murder of Abu\'l-Khayr Khan', '阿布勒海尔汗遇害', 'evt.assassination', 1748, 1748, [(JUN, 'affected', 'phase')],
    'Abu\'l-Khayr was killed by Sultan Barak of the Middle jüz, an opponent of the rapprochement with Russia; part of the jüz elected Nurali, others Batyr.', '阿布勒海尔为反对亲俄之中玉兹苏丹巴拉克所杀；部分部众推努拉利，另一部推巴特尔。', src='enwiki;' + EHIST),
 ev('Election of Abylai as khan of the three jüz', '阿布赉被推为三玉兹之汗', 'evt.congress', 1771, 1771, [(MID, 'party', 'phase')],
    'On Abilmambet\'s death the sultans and biys of the three jüz raised Abylai khan at Turkestan; the Qianlong emperor confirmed him.', '阿比勒曼别特卒，三玉兹诸苏丹与比伊于突厥斯坦推阿布赉为汗；乾隆帝确认之。', src='enwiki;' + RU),
 ev('Syrym Datuly\'s rising', '瑟雷姆·达图勒起义', 'evt.revolt', 1783, 1797, [(JUN, 'affected', 'end' if A3 else ''), (RUS, 'party', '')],
    'The batyr Syrym Datuly led the Junior jüz against the Russian line and against Nurali, whom the elders asked Russia to remove; the khan fled in 1786.', '巴特尔瑟雷姆·达图勒率小玉兹反抗俄国防线与努拉利，诸长老请俄国废之；1786年汗出逃。', src='enwiki;' + EHIST, wikidata='Q4448148'),
 ev('Battle of Jangob', '詹戈布之战', 'evt.battle', 1784, 1784, [(TSH, 'party', 'start')],
    'In the war of the four quarters of Tashkent, Yunus Khoja and the Sheikhantaur faction won by the Bozsu canal, and the four hakims\' rule ended.', '塔什干四区之战中，尤努斯·和卓与谢赫汉陶尔派于博兹苏渠畔获胜，四哈基姆之治告终。', src=RU),
 ev('Kokand\'s conquest of Tashkent', '浩罕征服塔什干', 'evt.invasion', 1807, 1808, [(TSH, 'affected', 'end'), (KOK, 'party', '')],
    'Umar Beg forced Hamid Khoja into vassalage (1807); Alim Khan then took and sacked Tashkent and governed it through a beglerbegi (1808; Iranica 1809–1810).', '乌马尔·伯克迫哈米德·和卓称臣（1807年）；阿里木汗继而攻取并洗劫塔什干，以别克列尔别吉治之（1808年；伊朗百科作1809—1810年）。', src='enwiki;' + RU + ';' + IR_KOK),
 ev('Russian appointment of Bukey in the Middle jüz', '俄国立布凯为中玉兹之汗', 'evt.succession', 1815, 1815, [(MID, 'affected', 'end' if D4 == 'a' else '')],
    'The Russian border administration appointed Bukey, Dair\'s brother, khan of the Middle jüz and co-ruler beside Vali.', '俄国边防当局立达伊尔之弟布凯为中玉兹之汗，与瓦利共治。', src=RU, certainty='disputed'),
 ev('Statute on the Siberian Kirghiz', '西伯利亚吉尔吉斯条例', 'evt.annexation', 1822, 1822, [(MID, 'affected', 'end' if D4 == 'b' else ''), (RUS, 'party', '')],
    'Speransky\'s statute abolished the khanship in the Middle jüz and divided the steppe into Russian districts (okrugs) under elected sultans; the Orenburg statute followed for the Junior jüz (1824).', '斯佩兰斯基之条例废除中玉兹汗位，将草原划为由选任苏丹管理之俄国区（奥克鲁格）；小玉兹继以奥伦堡条例（1824年）。', src='enwiki'),
 ev('Kenesary\'s rising', '克涅萨雷起义', 'evt.revolt', 1837, 1847, [(KEN, 'party', ''), (RUS, 'party', ''), (KOK, 'party', '')],
    'Kenesary, Abylai\'s grandson, rose against the Russian administration of the steppe, was proclaimed khan (1841), and fought the Russian forts and Kokand until his death.', '阿布赉之孙克涅萨雷起而反抗俄国对草原之治理，称汗（1841年），与俄国诸堡及浩罕交战至死。'),
 ev('Kara-Kyrgyz kurultai at Kochkor', '科奇科尔之喀喇吉尔吉斯忽里台', 'evt.congress', 1842, 1842, [(KKY, 'party', 'start')],
    'The northern Kyrgyz elites met near Kochkor and raised the Sarybagysh chief Ormon khan on a white felt, with envoys of Kokand present.', '北吉尔吉斯诸首领会于科奇科尔附近，以白毡推萨雷巴格什部首领奥尔蒙为汗，浩罕使者在场。'),
 ev('Bukharan conquest of Kokand', '布哈拉征服浩罕', 'evt.invasion', 1842, 1842, [(KOK, 'affected', 'phase'), (EMB, 'party', '')],
    'Nasrullah of Bukhara took Kokand (May 1842) and executed Madali Khan and the poet Nodira; Bukharan rule lasted about ten weeks before the Kokandis raised Shir Ali (Iranica).', '布哈拉之纳斯鲁拉取浩罕（1842年5月），处死马达里汗与女诗人诺迪拉；布哈拉之治约十周，浩罕人立希尔·阿里（伊朗百科）。', src='enwiki;' + IR_KOK, start_month=5),
 ev('Execution of Stoddart and Conolly', '斯托达特与康诺利被处决', 'evt.assassination', 1842, 1842, [(EMB, 'party', '')],
    'Emir Nasrullah had the British officers Charles Stoddart and Arthur Conolly beheaded in Bukhara on 24 June 1842.', '1842年6月24日埃米尔纳斯鲁拉于布哈拉斩英国军官查尔斯·斯托达特与亚瑟·康诺利。', start_month=6, start_day=24),
 ev('Battle of Mykan', '米坎之战', 'evt.battle', 1847, 1847, [(KEN, 'affected', 'end'), (KKY, 'party', '')],
    'Ormon Khan\'s Kyrgyz encircled Kenesary\'s army near Tokmok; two sultans deserted, Kenesary was captured and executed and his head sent to Omsk (April 1847).', '奥尔蒙汗之吉尔吉斯军于托克马克附近围克涅萨雷之军；二苏丹叛去，克涅萨雷被擒处死，首级送鄂木斯克（1847年4月）。', start_month=4),
 ev('Siege of Ak-Mechet', '阿克麦切特之围', 'evt.siege', 1853, 1853, [(KOK, 'affected', ''), (RUS, 'party', '')],
    'Perovsky took Kokand\'s fortress of Ak-Mechet on the Syr Darya (July 1853), renamed Fort Perovsky.', '佩罗夫斯基攻取浩罕于锡尔河畔之阿克麦切特要塞（1853年7月），改名佩罗夫斯基堡。', wikidata='Q97006770', start_month=7),
 ev('Death of Ormon Khan', '奥尔蒙汗之死', 'evt.battle', 1854, 1854, [(KKY, 'affected', 'end' if A7 else 'phase')],
    'In his war with the Bugu tribe Ormon was defeated near Semyonovka, captured and speared by the Bugu leader Balbay; the confederation broke up.', '奥尔蒙于对布古部之战中于谢苗诺夫卡附近败北被擒，为布古首领巴尔拜刺死；联盟瓦解。', src='enwiki;' + WS),
 ev('Death of Muhammad Amin Khan before Sarakhs', '穆罕默德·阿明汗死于萨拉赫斯城下', 'evt.battle', 1855, 1855, [(KHV, 'affected', 'phase'), (QAJ, 'party', '')],
    'Muhammad Amin Khan of Khiva, besieging Sarakhs against the Tekke and Persia, was surprised in his camp and beheaded (19 March 1855); the Turkmen rebellion followed.', '希瓦之穆罕默德·阿明汗围萨拉赫斯以攻帖克部与波斯，于营中遇袭被斩（1855年3月19日）；土库曼叛乱随之而起。', start_month=3, start_day=19),
 ev('Battle of Uzynagash', '乌泽纳加什之战', 'evt.battle', 1860, 1860, [(KOK, 'party', ''), (RUS, 'party', '')],
    'Kolpakovsky\'s detachment defeated a large Kokandi army at Uzynagash in Semirechye (October 1860), securing the Russian hold on the Ili region.', '科尔帕科夫斯基部于七河之乌泽纳加什败浩罕大军（1860年10月），巩固俄国对伊犁地区之控制。', wikidata='Q21644778', start_month=10),
 ev('Siege of Tashkent (1865)', '塔什干之围（1865年）', 'evt.siege', 1865, 1865, [(KOK, 'affected', ''), (RUS, 'party', '')],
    'Chernyaev took Tashkent from Kokand (June 1865); the regent Alimqul fell in its defence (May 1865).', '切尔尼亚耶夫自浩罕手中取塔什干（1865年6月）；摄政阿里姆库尔守城阵亡（1865年5月）。', wikidata='Q4527027', start_month=6),
 ev('Battle of Irjar', '伊尔贾尔之战', 'evt.battle', 1866, 1866, [(EMB, 'party', ''), (RUS, 'party', '')],
    'Romanovsky routed Emir Muzaffar\'s army at Irjar on the Syr Darya (May 1866), opening the way to Khujand, Ura-Tyube and Jizzakh.', '罗曼诺夫斯基于锡尔河畔伊尔贾尔击溃埃米尔穆扎法尔之军（1866年5月），打开通往忽毡、乌拉秋别与吉扎克之路。', wikidata='Q4203120', start_month=5),
 ev('Kokand–Russian trade treaty (1868)', '浩罕—俄国贸易条约（1868年）', 'evt.treaty', 1868, 1868, [(KOK, 'party', 'end' if A1 else 'phase'), (RUS, 'party', '')],
    'Von Kaufman imposed on Khudayar Khan a treaty giving Russian merchants residence and free movement (January 1868), which reduced Kokand to a de facto Russian protectorate (Iranica; Schuyler disagreed).', '考夫曼迫胡达雅尔汗订约，予俄国商人居留与通行之权（1868年1月），使浩罕沦为事实上之俄国保护国（伊朗百科；斯凯勒持异议）。', src='enwiki;' + IR_KOK + ';' + SCH, start_month=1),
 ev('Russian conquest of Samarkand and the peace of 1868', '俄国取撒马尔罕与1868年和约', 'evt.treaty', 1868, 1868, [(EMB, 'affected', 'end'), (RUS, 'party', '')],
    'Von Kaufman took Samarkand (May 1868) and defeated the emir on the Zerabulak heights; by the peace of June 1868 Muzaffar ceded Samarkand and accepted Russian overlordship (protectorate confirmed 1873).', '考夫曼取撒马尔罕（1868年5月），于泽拉布拉克高地败埃米尔；依1868年6月和约穆扎法尔割让撒马尔罕并接受俄国宗主权（1873年确认为保护国）。', src='enwiki;' + KELLER, start_month=6),
 ev('Khivan campaign of 1873', '1873年希瓦战役', 'evt.invasion', 1873, 1873, [(KHV, 'affected', 'end'), (RUS, 'party', '')],
    'Von Kaufman\'s columns took Khiva (10 June 1873); the treaty of Gandumian (12 August 1873) made the khanate a Russian protectorate and abolished the slave trade.', '考夫曼诸路军取希瓦（1873年6月10日）；甘杜米扬条约（1873年8月12日）使汗国成为俄国保护国并废除奴隶贸易。', wikidata='Q4497452', start_month=6, start_day=10),
 ev('Kolesov\'s campaign', '科列索夫之役', 'evt.war', 1918, 1918, [(EMB, 'party', ''), (RSFSR, 'party', '')],
    'Fyodor Kolesov\'s Red Guards and the Young Bukharans attacked Bukhara (March 1918) and were repulsed; the agreement of Kyzyl-Tepe (25 March 1918) confirmed Bukhara\'s independence.', '费奥多尔·科列索夫之赤卫队与青年布哈拉党进攻布哈拉（1918年3月）被击退；克孜勒-捷佩协定（1918年3月25日）确认布哈拉独立。', src='enwiki;' + WS, wikidata='Q4227865', start_month=3),
 ev('Junaid Khan\'s seizure of Khiva', '朱奈德汗夺取希瓦', 'evt.coup', 1918, 1918, [(KHV, 'affected', '')],
    'The Yomut chief Junaid Khan took Khiva (January 1918), had Khan Isfandiyar killed (October 1918) and installed his brother Sayid Abdullah (Keller).', '约穆特首领朱奈德汗取希瓦（1918年1月），杀伊斯凡迪亚尔汗（1918年10月），立其弟赛义德·阿卜杜拉（凯勒）。', src='enwiki;' + KELLER, start_month=1),
 ev('Khivan Revolution', '希瓦革命', 'evt.revolution', 1919, 1920, [(KHV, 'affected', 'end'), (RSFSR, 'party', '')],
    'The Young Khivans and Turkmen opponents of Junaid, backed by the Red Army, defeated his forces; Sayid Abdullah abdicated on 2 February 1920.', '青年希瓦党与反朱奈德之土库曼人在红军支持下击败其部；赛义德·阿卜杜拉于1920年2月2日退位。', wikidata='Q4391832'),
 ev('Bukhara operation (1920)', '布哈拉战役（1920年）', 'evt.invasion', 1920, 1920, [(EMB, 'affected', 'end'), (RSFSR, 'party', '')],
    'Frunze\'s Red Army and the Young Bukharans stormed Bukhara (2 September 1920); Alim Khan fled east and the Bukharan People\'s Soviet Republic was proclaimed.', '伏龙芝之红军与青年布哈拉党攻破布哈拉（1920年9月2日）；阿利姆汗东逃，布哈拉人民苏维埃共和国宣告成立。', src='enwiki;' + WS, wikidata='Q4100487', start_month=9, start_day=2)]
if not A1:
    EVS.append(ev('Kokand campaign (1875–1876)', '浩罕战役（1875—1876年）', 'evt.war', 1875, 1876, [(KOK, 'affected', 'end'), (RUS, 'party', '')],
                  'The rising against Khudayar Khan turned against Russia under Nasruddin and the pretender Pulad; Kaufman and Skobelev crushed it and the khanate was annexed (February 1876).', '反胡达雅尔汗之起义在纳斯尔丁与觊觎者普拉德领导下转而反俄；考夫曼与斯科别列夫镇压之，汗国于1876年2月被兼并。', src='enwiki;' + IR_KOK, wikidata='Q133091466'))
lk('E02614', [(BKH, 'party', 'start')])
lk('E00655', [(BKH, 'party', '')])
lk('E02613', [(BKH, 'party', '')])

# ------------------------------------------------------------------ 9. records (exclusions.csv): tested and recorded (S176 C077; D5 b)
REC = [dict(name_en='Merv under the Tekke khans', name_zh='帖克部诸汗治下之梅尔夫', start=1856, end=1884, outcome='non_polity', region_id=CA, source='enwiki;' + W,
            reason_en='The Tekke Turkmens of the Merv oasis under Kaushut Khan (to 1877/1878) and his successors defeated Khiva (1855) and Persia (1860–1861), but the khans were war leaders of a tribal confederation whose decisions lay with the assembly of elders (maslahat), without a standing government or succession; studied as an "unachieved attempt at statification" (dergipark article on Koushut Khan, 1846–1877); the elders submitted to Russia in 1884 (S176 C077; I1; S181)',
            reason_zh='梅尔夫绿洲之帖克土库曼人在考舒特汗（至1877/1878年）及其后继者治下败希瓦（1855年）与波斯（1860—1861年），然诸汗为部落联盟之军事首领，决策在长老会议（马斯拉哈特），无常设政府与继承制度；研究者称之为“未竟之建国尝试”（dergipark所载考舒特汗研究，1846—1877年）；1884年诸长老降俄（S176 C077；I1；S181）')]
if not A5:
    REC.append(dict(name_en='Senior jüz khanate at Tashkent', name_zh='塔什干之大玉兹汗国', start=1718, end=1740, outcome='i5_v3', region_id=CA, related_polity_id=DZU, source='enwiki;' + RU + ';' + EHIST,
                    reason_en='The khans of the Senior jüz at Tashkent (Abdulla, Zholbarys) accepted dependence on the Dzungar ruler in 1723, gave hostages and fought in the Dzungar sphere; after Zholbarys\'s murder (1740) the Dzungars deposed his son (S181 D5 b; S176 C053; I5 V3)',
                    reason_zh='驻塔什干之大玉兹诸汗（阿卜杜拉、若勒巴尔斯）1723年接受准噶尔统治者之宗主，纳质子，于准噶尔势力范围内用兵；若勒巴尔斯遇害（1740年）后准噶尔废其子（S181 D5 b；S176 C053；I5 V3）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **{k: v for k, v in r.items()})

# ------------------------------------------------------------------ 10. administrations (W10)
AD = lambda **kw: d.add_administration(**kw)
AD(name_en='Russian protectorate of Bukhara', name_zh='俄国保护下之布哈拉', type='protectorate', start=1868, end=1917, admin_polity_ids=RUS, native_polity_id=EMB, present_day_codes='UZB;TJK;TKM',
   certainty='probable', source='enwiki;' + KELLER, note_en='The Emirate of Bukhara under Russian overlordship from the peace of 1868 (protectorate treaty 1873), with a Russian political agency from 1886; the emirs kept their internal government until the protectorate lapsed (1917; S181, the dependency gap of P00901).',
   note_zh='1868年和约起（1873年保护条约）俄国宗主下之布哈拉酋长国，1886年起设俄国政治代表处；埃米尔保有内政，至保护关系失效（1917年；S181，P00901之依附中断）。')
AD(name_en='Russian protectorate of Khiva', name_zh='俄国保护下之希瓦', type='protectorate', start=1873, end=1917, admin_polity_ids=RUS, native_polity_id=KHV, present_day_codes='UZB;TKM',
   certainty='probable', source='enwiki;' + KELLER, note_en='The Khanate of Khiva, reduced to the left bank of the Amu Darya, under Russian protection from the treaty of Gandumian (1873) until the protectorate lapsed (1917; S181, the dependency gap of P00768).',
   note_zh='缩减至阿姆河左岸之希瓦汗国，自甘杜米扬条约（1873年）起受俄国保护，至保护关系失效（1917年；S181，P00768之依附中断）。')
if A1:
    AD(name_en='Russian protectorate of Kokand', name_zh='俄国保护下之浩罕', type='protectorate', start=1868, end=1876, admin_polity_ids=RUS, native_polity_id=KOK, present_day_codes='UZB;KGZ;TJK',
       certainty='probable', source='enwiki;' + IR_KOK, note_en='The Khanate of Kokand as a de facto Russian protectorate after the trade treaty of 1868 (Iranica), until its annexation as Fergana Province (1876) (S181 D1 a).',
       note_zh='1868年贸易条约后作为事实上之俄国保护国之浩罕汗国（伊朗百科），至并为费尔干纳省（1876年）（S181 D1 a）。')
if A2:
    AD(name_en='Afsharid suzerainty over Bukhara', name_zh='阿夫沙尔宗主下之布哈拉', type='protectorate', start=1740, end=1747, admin_polity_ids=AFS, native_polity_id=BKH, present_day_codes='UZB;TJK;TKM',
       certainty='probable', source='enwiki;' + KELLER, note_en='The Khanate of Bukhara as Nadir Shah\'s vassal after his crossing of the Oxus (1740) until his murder (1747); the Janid khan and the Manghit ataliqs kept the administration (S181 D2 a, the dependency gap of P00762).',
       note_zh='纳迪尔沙渡阿姆河（1740年）后至其遇刺（1747年）作为其藩属之布哈拉汗国；札尼系之汗与曼格特诸阿塔利克保有行政（S181 D2 a，P00762之依附中断）。')
AD(name_en='Afsharid khans of Khiva', name_zh='阿夫沙尔所立之希瓦诸汗', type='client_state', start=1740, end=1747, admin_polity_ids=AFS, native_polity_id=KHV, present_day_codes='UZB;TKM',
   certainty='probable', source='enwiki;' + IR_CHOR, note_en='Khwarazm under khans appointed by Nadir Shah (Tahir, Abu Muhammad, Abu al-Ghazi II) with a Persian garrison, interrupted by the Kazakh Nurali\'s seizure (1741–1742), until Nadir\'s murder (1747) (S181, the gap of P00768).',
   note_zh='纳迪尔沙所立诸汗（塔希尔、阿布·穆罕默德、阿布勒加齐二世）与波斯驻军治下之花剌子模，其间哈萨克努拉利一度据之（1741—1742年），至纳迪尔遇刺（1747年）（S181，P00768之中断）。')
if A3:
    AD(name_en='Junior jüz under Russian-appointed khans', name_zh='俄国所立诸汗治下之小玉兹', type='protectorate', start=1786, end=1824, admin_polity_ids=RUS, native_polity_id=JUN, present_day_codes='KAZ;RUS',
       certainty='probable', source='enwiki;' + RU, note_en='The Junior jüz after Nurali\'s deposition (1786): the khanship suspended, then khans appointed by Russia (Eraly 1791, Esim 1795, Aishuaq 1797, Zhantore 1806, Shergazy 1812) until the Orenburg statute abolished it (1824) (S181 D3 a).',
       note_zh='努拉利被废（1786年）后之小玉兹：汗位中止，继由俄国任命诸汗（叶拉利1791年、叶希姆1795年、艾舒阿克1797年、詹托烈1806年、舍尔加兹1812年），至奥伦堡条例废除之（1824年）（S181 D3 a）。')
if D4 in 'ac':
    AD(name_en='Middle jüz under Russian-appointed khans', name_zh='俄国所立诸汗治下之中玉兹', type='protectorate', start=MID_END, end=1822, admin_polity_ids=RUS, native_polity_id=MID, present_day_codes='KAZ',
       certainty='probable', source='enwiki;' + RU, note_en=('The Middle jüz from Bukey\'s appointment beside Vali (1815)' if D4 == 'a' else 'The Middle jüz under the Russian-confirmed khan Vali (from 1781)') + ' until the Statute on the Siberian Kirghiz (1822) (S181 D4).',
       note_zh=('自布凯受命与瓦利共治（1815年）起之中玉兹' if D4 == 'a' else '俄国确认之汗瓦利治下之中玉兹（1781年起）') + '，至西伯利亚吉尔吉斯条例（1822年）（S181 D4）。')
if A6:
    AD(name_en='Kazakh Steppe (Russian Empire)', name_zh='哈萨克草原（俄罗斯帝国）', type='colony', start=1822, end=1917, admin_polity_ids=RUS, present_day_codes='KAZ;RUS',
       certainty='probable', source='enwiki', note_en='The Kazakh steppe governed under the statutes on the Siberian (1822) and Orenburg (1824) Kirghiz and the Provisional Statute of 1868 (the Akmolinsk, Semipalatinsk, Turgai and Uralsk oblasts), with its own military administration and the Kazakhs as inorodtsy, until the fall of the Russian Empire (1917); the Soviet years are treated in B7 (S181 D6 a; standards §7b: annexed land governed as a colony stays a dependency).',
       note_zh='依西伯利亚（1822年）与奥伦堡（1824年）吉尔吉斯条例及1868年临时条例（阿克莫林斯克、塞米巴拉金斯克、图尔盖与乌拉尔斯克诸州）治理之哈萨克草原，自有军政管理，哈萨克人为异族，至俄罗斯帝国覆亡（1917年）；苏维埃时期于B7处理（S181 D6 a；标准§7b：并入而以殖民地方式治理之土地仍为属地）。')
    AD(name_en='Russian Turkestan', name_zh='俄属突厥斯坦', type='colony', start=1865, end=1917, admin_polity_ids=RUS, present_day_codes='UZB;KAZ;KGZ;TJK;TKM',
       certainty='probable', source='enwiki', note_en='The Turkestan Oblast (1865) and Governorate-General (1867) under a military governor-general at Tashkent: Syr Darya, Semirechye, Samarkand (1868), Fergana (the former Khanate of Kokand, 1876) and from 1898 the Transcaspian oblast, until the fall of the Russian Empire (1917); the Soviet years are treated in B7 (S181 D6 a).',
       note_zh='塔什干军事总督治下之突厥斯坦州（1865年）与总督区（1867年）：锡尔河、七河、撒马尔罕（1868年）、费尔干纳（原浩罕汗国，1876年），1898年起含外里海州，至俄罗斯帝国覆亡（1917年）；苏维埃时期于B7处理（S181 D6 a）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16) and flags
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(KAZ, 'Kazakh Khanate', 'same', 'Q1433867', 'Snapshots 1468–1717 (0.16–2.65 million km², the steppe range) are this khanate; the polygon continues to 1847 over the jüz khanates and Kenesary (part); the data has 1465–1718 (date_check)', '快照1468—1717年（16万至265万平方公里，草原范围）即本汗国；该多边形延续至1847年，覆盖诸玉兹汗国与克涅萨雷（part）；本数据作1465—1718年（date_check）')
for pid in [p for p in (JUN, MID, SEN, KEN) if p]:
    CW(pid, 'Kazakh Khanate', 'part', 'Q1433867', 'Cliopatria draws one "Kazakh Khanate" polygon to 1847; this khanate is part of its later snapshots (S176 R2 a)', 'Cliopatria至1847年只绘一个“Kazakh Khanate”多边形；本汗国为其后期快照之一部分（S176 R2 a）')
CW(BKH, 'Shaybanids', 'same', 'Q856361', 'Snapshots 1497–1511 (0.40–1.75 million km²): Muhammad Shaybani\'s conquests, the start of this khanate (S176 C049); the data has 1501 (date_check)', '快照1497—1511年（40万至175万平方公里）：穆罕默德·昔班尼之征服，本汗国之始（S176 C049）；本数据自1501年（date_check）')
CW(BKH, 'Khanate of Bukhara', 'same', 'Q577668', 'Snapshots 1516–1787 (0.27–0.77 million km²); the data has 1501–1785' + (' with the dependency gap 1740–1747' if A2 else '') + ' (date_check)', '快照1516—1787年（27万至77万平方公里）；本数据作1501—1785年' + ('，含1740—1747年依附中断' if A2 else '') + '（date_check）')
CW(EMB, 'Emirate of Bukhara', 'same', 'Q746558', 'Snapshots 1788–1867 and 1918–1919 (0.22–0.37 million km²): the two spans of the data (1785–1868, 1917–1920); the protectorate years are not drawn', '快照1788—1867年与1918—1919年（22万至37万平方公里）：本数据之两段（1785—1868年、1917—1920年）；保护国时期未绘')
CW(KHV, 'Khanate of Khiva', 'same', 'Q491106', 'Snapshots 1512–1872 and 1918–1919 (0.09–0.85 million km²); the data has 1511–1873 with gaps 1593–1598 and 1740–1747 and a second span 1917–1920 (date_check: Cliopatria draws the Afsharid and Bukharan years)', '快照1512—1872年与1918—1919年（9万至85万平方公里）；本数据作1511—1873年，含1593—1598年与1740—1747年中断及1917—1920年第二段（date_check：Cliopatria绘入阿夫沙尔与布哈拉占领期）')
CW(KOK, 'Khanate of Kokand', 'same', 'Q696241', f'Snapshots 1709–1876 (0.07–0.48 million km²); the data has 1709–{KOK_END}' + (' (date_check: the protectorate years 1868–1876)' if A1 else ''), f'快照1709—1876年（7万至48万平方公里）；本数据作1709—{KOK_END}年' + ('（date_check：1868—1876年保护国时期）' if A1 else ''))
d.add_flag(KHV, start=1917, end=1920, commons_file='Flag of the Khanate of Khiva.svg', evidence='attested', source='enwiki;' + FOTW_KH, certainty='probable',
           name_en='Flag of the Khanate of Khiva', name_zh='希瓦汗国旗',
           note_en='The flag used by the khanate during the civil war, displayed in the museum of Khiva (FOTW after Renault and Calvarin, Franciae Vexilla 5/51, 1997); the enwiki infobox shows it as the flag of 1917–1920. No earlier Khivan flag is attested.',
           note_zh='汗国于内战期间所用之旗，陈列于希瓦博物馆（FOTW引勒诺与卡尔瓦兰，《法国旗帜》5/51，1997年）；英文维基信息框列为1917—1920年之旗。此前希瓦无可考之旗。')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #12 Rouran (steppe, low), #13 Mongol Empire,
#     #8 Mughal Empire (1557–1707), #6 Western Qin (typical small state), #11 Ottoman Empire (for Abdullah II's and Nasrullah's armies). No S grade.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE_ = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE_[0] + en, LE_[1] + zh)
ORD = le('C', 'ordinary for the region and time.', '本地区当时一般水平。')
STD = le('C', 'standard technology of the time.', '当时通行技术。')
NOMAD_T = g('C', 'Mounted archery and felt-yurt pastoralism of the steppe.', '草原骑射与毡帐游牧。')
OASIS_T = g('C', 'Canal irrigation, brick building and minting of the oases.', '绿洲之渠道灌溉、砖砌建筑与铸币。')
GUN_T = g('C', 'Matchlocks and some cannon, behind Russian and Persian arms.', '火绳枪与少量火炮，落后于俄国与波斯军械。')
KZ_E = le('C', 'pastoralism and trade with the Syr Darya towns.', '游牧经济与锡尔河诸城之贸易。')
RT = {}
RT[KAZ] = [CC(KZ_E, g('B', 'Won the Syr Darya towns from Shaybani\'s heirs; Burunduk\'s wars with the Uzbeks.', '自昔班尼后裔手中夺锡尔河诸城；布伦杜克与乌兹别克交战。'), ORD, NOMAD_T, g('C', 'Elected khans with sultans and biys.', '选立之汗与诸苏丹、比伊。'), ORD),
           CC(KZ_E, g('B', 'Qasim fielded a large host and held the steppe to the Urals.', '卡西姆拥众甚多，据草原至乌拉尔。'), ORD, NOMAD_T, g('D', 'Civil war among rival khans after 1518.', '1518年后诸敌汗内战。'), ORD),
           CC(g('C', 'Control of the Syr Darya towns and caravan trade.', '控制锡尔河诸城与商队贸易。'), g('B', 'Subdued the Nogais; Tauekel took Tashkent and Samarkand.', '征服诺盖；太乌克勒取塔什干与撒马尔罕。'), ORD, NOMAD_T, g('C', 'Haqnazar restored the khan\'s authority.', '哈克纳扎尔重振汗权。'), ORD),
           CC(g('C', 'Tashkent and Turkestan in Kazakh hands.', '塔什干与突厥斯坦归哈萨克。'), g('B', 'Jangir defeated the Dzungars at Orbulaq (1643).', '让吉尔于奥尔布拉克败准噶尔（1643年）。'), ORD, NOMAD_T, g('C', 'Rival khans at Tashkent and in the steppe.', '塔什干与草原之敌汗并立。'), ORD),
           CC(KZ_E, g('C', 'Defensive wars against Galdan and Tsewang Rabtan.', '抵御噶尔丹与策妄阿拉布坦之战。'), g('B', 'Tauke\'s Zheti Zhargy code of steppe law.', '陶克之草原法典《七法典》。'), NOMAD_T, g('B', 'Tauke ruled with a council of biys from Turkestan.', '陶克于突厥斯坦与比伊议事会共治。'), ORD)]
RT[JUN] = [CC(KZ_E, g('B', 'Led the Kazakh militia at Bulanty (1727) and Anrakay (1730).', '统哈萨克民军战于布兰特（1727年）与阿内拉凯（1730年）。'), ORD, NOMAD_T, g('C', 'A khan over the tribes and their biys.', '统领诸部及其比伊之汗。'), ORD),
           CC(g('C', 'Trade with Orenburg on the Russian line.', '与俄国防线上之奥伦堡贸易。'), g('C', 'Pursued the Kalmyks (1771); raids on the Russian line.', '追击卡尔梅克（1771年）；袭俄国防线。'), ORD, NOMAD_T, g('D', 'Rival khans; the khan expelled by his own tribes.', '敌汗并立；汗为本部所逐。'), ORD)]
RT[MID] = [CC(KZ_E, g('B', 'Fought the Dzungars and the Volga Kalmyks.', '与准噶尔及伏尔加卡尔梅克交战。'), ORD, NOMAD_T, g('C', 'Khans at Turkestan with Abylai as warlord.', '驻突厥斯坦之汗，阿布赉为军事首领。'), ORD),
           CC(g('C', 'Trade with Russia and the Qing at Yili and Tarbagatai.', '与俄国及清朝于伊犁、塔尔巴哈台互市。'), g('B', 'Abylai warred with the Kyrgyz and Kokand over Tashkent.', '阿布赉与吉尔吉斯及浩罕争塔什干。'), ORD, NOMAD_T, g('B', 'Abylai united the jüz between Russia and the Qing.', '阿布赉统一诸玉兹，周旋于俄清之间。'), ORD)]
if D4 != 'c':
    RT[MID].append(CC(g('C', 'Border trade with the Russian forts.', '与俄国诸堡之边境贸易。'), le('C', 'no major wars of its own recorded.', '未见自主之大战。'), ORD, NOMAD_T, g('D', 'Vali opposed by sultans and clans; Russian appointments.', '瓦利受诸苏丹与氏族反对；俄国任命。'), ORD))
if A5:
    RT[SEN] = [CC(g('C', 'Tashkent\'s trade and the Senior jüz pastures.', '塔什干之商贸与大玉兹牧地。'), g('C', 'Lost Tashkent to the Dzungars; retook it with Abylai (1739).', '塔什干失于准噶尔；偕阿布赉收复（1739年）。'), ORD, NOMAD_T, g('C', 'A khan sharing power with the Dulat elder Tole Bi.', '与杜拉特长老托列比分权之汗。'), ORD)]
RT[BKH] = [CC(g('B', 'Samarkand, Bukhara and Herat under one ruler; Shaybani\'s coin reform.', '撒马尔罕、布哈拉与赫拉特归一主；昔班尼之币制改革。'), g('A', 'Conquered Transoxiana, Khwarazm and Khorasan in seven years.', '七年间征服河中、花剌子模与呼罗珊。'), g('B', 'Shaybani\'s Turkic divan and court histories.', '昔班尼之突厥语诗集与宫廷史。'), OASIS_T, g('C', 'Conquest state of Uzbek tribal chiefs.', '乌兹别克部落首领之征服国家。'), ORD),
           CC(g('B', 'Silk and caravan trade of Bukhara and Samarkand.', '布哈拉与撒马尔罕之丝绸与商队贸易。'), g('B', 'Ghazdewan (1512) and the wars for Khorasan.', '吉日杜万（1512年）与争夺呼罗珊之战。'), g('B', 'Ubaydullah\'s court; Mir-i Arab madrasa (1536).', '乌拜杜拉之宫廷；米里·阿拉伯经学院（1536年）。'), OASIS_T, g('C', 'Appanages under a supreme khan by seniority.', '依长幼统领诸封地之大汗。'), ORD),
           CC(g('B', 'Caravanserais, bridges and cisterns; trade with Muscovy and India.', '商队客栈、桥梁与水窖；与莫斯科及印度贸易。'), g('B', 'Took Herat (1588) and Khwarazm (1593).', '取赫拉特（1588年）与花剌子模（1593年）。'), g('B', 'Bukhara rebuilt as capital; Kosh madrasa.', '布哈拉重建为都；对经学院。'), OASIS_T, g('B', 'Abdullah II centralised the appanages.', '阿卜杜拉二世收拢诸封地。'), g('C', 'Public works offset by heavy taxation.', '公共工程为重税所抵。')),
           CC(g('B', 'Trade with India, Russia and the Ottomans.', '与印度、俄国及奥斯曼之贸易。'), g('C', 'Held Balkh; wars with Khiva and the Kazakhs.', '保巴尔赫；与希瓦及哈萨克交战。'), g('B', 'Registan madrasas of Sher-Dor and Tilya-Kori.', '雷吉斯坦之希尔多尔与提拉-卡里经学院。'), OASIS_T, g('C', 'Khans with the heir at Balkh and tribal begs.', '汗与镇巴尔赫之储君及部落伯克。'), ORD),
           CC(g('C', 'Trade shrank with the decline of overland routes.', '陆路商道衰退，贸易萎缩。'), g('C', 'Lost Balkh to the Mughals briefly; Khivan raids.', '一度失巴尔赫于莫卧儿；希瓦来袭。'), g('B', 'Abd al-Aziz madrasa (1652) and court poetry.', '阿卜杜勒-阿齐兹经学院（1652年）与宫廷诗。'), OASIS_T, g('C', 'Uzbek begs increasingly autonomous.', '乌兹别克诸伯克日益自主。'), ORD)]
RT[BKH] += ([CC(le('C', 'trade disrupted by the break-up.', '贸易为分裂所扰。'), g('D', 'Could not defend the oases against the Kazakhs and Nadir.', '无力保卫绿洲以御哈萨克与纳迪尔。'), ORD, OASIS_T, g('D', 'The khan\'s writ barely beyond Bukhara.', '汗令几不出布哈拉。'), g('D', 'Famine and depopulation in the Zarafshan.', '泽拉夫尚饥荒与人口锐减。'))] if A2 else
            [CC(le('C', 'trade disrupted by the break-up.', '贸易为分裂所扰。'), g('D', 'Could not defend the oases against the Kazakhs and Nadir.', '无力保卫绿洲以御哈萨克与纳迪尔。'), ORD, OASIS_T, g('D', 'The khan\'s writ barely beyond Bukhara; Nadir\'s overlordship.', '汗令几不出布哈拉；纳迪尔之宗主权。'), g('D', 'Famine and depopulation in the Zarafshan.', '泽拉夫尚饥荒与人口锐减。'))]) + [
           CC(g('C', 'Recovery of the Bukhara oasis under the Manghits.', '曼格特治下布哈拉绿洲之复苏。'), g('C', 'Muhammad Rahim retook Hisar, Shahrisabz and Ura-Tyube.', '穆罕默德·拉希姆收复希萨尔、沙赫里萨布兹与乌拉秋别。'), ORD, OASIS_T, g('C', 'Ataliqs rule through figurehead khans.', '阿塔利克借傀儡汗统治。'), ORD)]
RT[EMB] = [CC(g('C', 'Bukhara the main market between Russia, India and Iran.', '布哈拉为俄国、印度与伊朗间之主要市场。'), g('C', 'Wars with Afghans, Khiva and Kokand over Merv and Ura-Tyube.', '与阿富汗、希瓦及浩罕争梅尔夫与乌拉秋别。'), g('B', 'Bukhara a centre of Islamic learning; hundreds of madrasas.', '布哈拉为伊斯兰学术中心；经学院数以百计。'), OASIS_T, g('C', 'Emirs with religious legitimacy and provincial begs.', '具宗教正统之埃米尔与诸省伯克。'), ORD),
           CC(g('C', 'Cotton and caravan trade with Russia.', '与俄国之棉花与商队贸易。'), g('B', 'Nasrullah\'s regular troops conquered Kokand (1842).', '纳斯鲁拉之常备军征服浩罕（1842年）。'), g('C', 'Conservative clerical culture.', '保守之宗教文化。'), GUN_T, g('B', 'Nasrullah broke the Uzbek begs and centralised rule.', '纳斯鲁拉压服乌兹别克诸伯克，集中统治。'), g('D', 'Reign of terror; slavery and public executions.', '恐怖统治；奴隶制与公开处决。')),
           CC(g('C', 'Trade turning to Russian markets.', '贸易转向俄国市场。'), g('D', 'Routed at Irjar (1866) and Zerabulak (1868).', '败于伊尔贾尔（1866年）与泽拉布拉克（1868年）。'), ORD, GUN_T, g('C', 'Emir and clergy divided over the war.', '埃米尔与宗教界于战事分歧。'), ORD),
           CC(g('C', 'Cotton economy tied to the collapsed Russian market.', '棉花经济依附于崩溃之俄国市场。'), g('C', 'Repulsed Kolesov (1918); fell to the Red Army (1920).', '击退科列索夫（1918年）；亡于红军（1920年）。'), ORD, GUN_T, g('C', 'Autocratic emir resisting the Young Bukharans\' reforms.', '专制之埃米尔抗拒青年布哈拉党之改革。'), g('D', 'Repression of reformers; civil strife.', '镇压改革者；内乱。'))]
RT[KHV] = [CC(g('C', 'Irrigated agriculture of the Oxus delta.', '阿姆河三角洲之灌溉农业。'), g('C', 'Raids on Khorasan; repeated Bukharan invasions.', '袭掠呼罗珊；屡遭布哈拉入侵。'), ORD, OASIS_T, g('D', 'Feuds among the Arabshahid princes.', '阿拉布沙诸王子之世仇。'), ORD),
           CC(g('C', 'Khiva rebuilt as the capital.', '希瓦重建为都。'), g('B', 'Abu al-Ghazi defeated the Kalmyks and Bukhara.', '阿布勒加齐败卡尔梅克与布哈拉。'), g('B', 'Abu al-Ghazi\'s Shajara-i Turk, a major Turkic history.', '阿布勒加齐之《突厥世系》，突厥史学要著。'), OASIS_T, g('C', 'Khans balancing Uzbek and Turkmen factions.', '诸汗周旋于乌兹别克与土库曼诸派之间。'), ORD),
           CC(g('C', 'Slave trade and caravan tolls.', '奴隶贸易与商队税。'), g('C', 'Destroyed Bekovich-Cherkassky\'s expedition (1717).', '歼灭别科维奇-切尔卡斯基远征军（1717年）。'), ORD, OASIS_T, g('D', 'Rapid turnover of khans, some chosen by Bukhara.', '诸汗更迭频繁，有为布哈拉所择者。'), g('D', 'Slave markets fed by Turkmen raids.', '土库曼掠奴供给之奴隶市场。')),
           CC(le('C', 'oasis agriculture after the Persian years.', '波斯占领后之绿洲农业。'), g('D', 'Yomut raids; khans expelled by their own begs.', '约穆特袭掠；诸汗为本国伯克所逐。'), ORD, OASIS_T, g('D', 'Khans summoned and expelled by the Uzbek begs.', '乌兹别克诸伯克召立而复逐诸汗。'), g('D', 'Slavery and Turkmen raids.', '奴隶制与土库曼掠袭。')),
           CC(g('C', 'Agriculture restored by the inaqs.', '伊纳克恢复农业。'), g('C', 'Wars with the Yomuts and Bukhara (1782).', '与约穆特及布哈拉交战（1782年）。'), ORD, OASIS_T, g('C', 'Inaqs ruling through steppe khans.', '伊纳克借草原诸汗统治。'), g('D', 'Slavery and Turkmen raids.', '奴隶制与土库曼掠袭。')),
           CC(g('B', 'New canals and the Khiva slave and caravan trade.', '新渠与希瓦之奴隶与商队贸易。'), g('B', 'Conquered the delta; took Merv and Sarakhs; repelled Perovsky.', '征服三角洲；取梅尔夫与萨拉赫斯；挫败佩罗夫斯基。'), g('B', 'Munis\'s and Agahi\'s histories; Itchan Kala monuments.', '穆尼斯与阿伽希之史书；伊钦卡拉古迹。'), OASIS_T, g('B', 'Qongrat khans centralised the state.', '弘吉剌诸汗集中国家权力。'), g('D', 'Thousands of Persian and Russian slaves.', '数千波斯与俄国奴隶。')),
           CC(le('C', 'famine and plague during the Turkmen war.', '土库曼战争期间之饥荒与瘟疫。'), g('D', 'Khans killed by Turkmens; fell to Russia (1873).', '数汗为土库曼人所杀；亡于俄国（1873年）。'), ORD, OASIS_T, g('D', 'Civil war with the Turkmen tribes.', '与土库曼诸部之内战。'), g('D', 'Famine, plague and slavery.', '饥荒、瘟疫与奴隶制。')),
           CC(le('C', 'cotton economy disrupted by civil war.', '棉花经济为内战所扰。'), g('C', 'Junaid\'s Turkmen horsemen held Khiva until 1920.', '朱奈德之土库曼骑兵据希瓦至1920年。'), ORD, GUN_T, g('D', 'A Turkmen warlord ruling through a puppet khan.', '土库曼军阀借傀儡汗统治。'), g('D', 'Civil war between Uzbeks and Turkmens.', '乌兹别克与土库曼之内战。'))]
RT[KOK] = [CC(g('C', 'Ferghana agriculture and refugees from the west.', '费尔干纳之农业与西来之难民。'), g('C', 'Held Kokand against the Dzungars (1745).', '守浩罕以抗准噶尔（1745年）。'), ORD, OASIS_T, g('C', 'Ming biys over the valley\'s begs and khojas.', '明格诸比统领河谷之伯克与和卓。'), ORD),
           CC(g('C', 'Trade with Kashgar under Qing relations.', '与清朝建立关系后与喀什噶尔之贸易。'), g('C', 'Wars over Ura-Tyube; defeated by Tashkent (1799).', '争乌拉秋别；败于塔什干（1799年）。'), ORD, OASIS_T, g('C', 'Biys backed by the Uzbek nobility.', '乌兹别克贵族支持之比。'), ORD),
           CC(g('B', 'Yangi Ariq canal and silver coinage; Kashgar trade.', '扬吉渠与银币；喀什噶尔贸易。'), g('B', 'Standing army; conquests from Tashkent to the Pamirs.', '常备军；自塔什干至帕米尔之征服。'), g('B', 'Umar\'s court of poets; the poet Nodira.', '乌马尔之诗人宫廷；女诗人诺迪拉。'), GUN_T, g('B', 'Khans with a standing army and new daftar.', '拥常备军与新账册之汗。'), ORD),
           CC(le('C', 'trade disrupted by civil war.', '贸易为内战所扰。'), g('D', 'Lost Ak-Mechet, Tashkent and Khujand to Russia.', '失阿克麦切特、塔什干与忽毡于俄国。'), ORD, GUN_T, g('D', 'Coups of Qipchaq and Kyrgyz chiefs; khans deposed.', '钦察与吉尔吉斯首领政变；诸汗被废。'), g('D', 'Massacres of the Qipchaqs (1852).', '屠杀钦察人（1852年）。'))]
if not A1:
    RT[KOK].append(CC(g('C', 'Khudayar\'s heavy taxes and palace building.', '胡达雅尔之重税与宫殿营造。'), g('D', 'Crushed by Kaufman and Skobelev (1875–1876).', '为考夫曼与斯科别列夫所平（1875—1876年）。'), ORD, GUN_T, g('D', 'Revolt against the khan and Russia.', '反汗与反俄之起义。'), ORD))
RT[TSH] = [CC(g('C', 'Caravan trade to Russia; copper coinage.', '通俄国之商队贸易；铜币。'), g('C', 'Beat Kokand (1799); routed at Punkan (1801).', '败浩罕（1799年）；于蓬坎大败（1801年）。'), ORD, OASIS_T, g('C', 'A khoja ruler with the council of four quarters.', '和卓统治者与四区议事会。'), ORD)]
RT[KEN] = [CC(le('C', 'pastoral economy and zaket taxes.', '游牧经济与扎克特税。'), g('C', 'Raided Russian forts; defeated by the Kyrgyz (1847).', '袭俄国诸堡；败于吉尔吉斯（1847年）。'), ORD, NOMAD_T, g('C', 'Khan with a council and appointed officials.', '有议事会与任命官员之汗。'), ORD)]
RT[KKY] = [CC(le('C', 'pastoralism of the Issyk-Kul and Chu valleys.', '伊塞克湖与楚河河谷之游牧。'), g('C', 'Destroyed Kokand forts; defeated Kenesary (1847).', '毁浩罕诸堡；败克涅萨雷（1847年）。'), ORD, NOMAD_T, g('C', 'Khan with a code (Ormon ukuu) and a council of biys.', '有法典（奥尔蒙法）与比伊议事会之汗。'), ORD)]
if not A7:
    RT[KKY].append(CC(le('C', 'pastoralism disrupted by war.', '游牧经济为战争所扰。'), g('D', 'Lost tribes to Russia; raids on caravans.', '诸部归俄；劫掠商队。'), ORD, NOMAD_T, g('D', 'A disputed khan over a fragmented confederation.', '分裂联盟之有争议之汗。'), ORD))
RSRC = {KAZ: 'enwiki;' + RU, JUN: 'enwiki;' + RU, MID: 'enwiki;' + RU, BKH: 'enwiki;' + KELLER, EMB: 'enwiki;' + KELLER, KHV: 'enwiki;' + RU,
        KOK: 'enwiki;' + IR_KOK, TSH: 'enwiki;' + RU, KEN: 'enwiki', KKY: 'enwiki;' + WS}
if A5:
    RSRC[SEN] = 'enwiki;' + EHIST
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
