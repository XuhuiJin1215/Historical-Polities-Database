"""S293 — S3-G12-B9: the Ottoman Maghreb and the northern Sahara 1516–1847 — the Regency of Algiers (P01416), the Beylik of Tunis
(P00858), Karamanli Tripolitania (P01417), the Kingdom of Beni Abbas (P00767) and the Emirate of Mascara (P00978); the Regency of Tunis
under the deys and the Muradid beys (S284 C071, extended to the dey regime under R1 a), the Kingdom of Kuku (C064), the Sultanate of
Tuggurt (C058), the Kel Ahaggar (C073, R2 a) and Ahmed Bey's Beylik of Constantine (C077) added; Barbarossa's Algiers (C065), Tripoli
under the deys (C069), the Fezzan (C066), Ouargla, the Mzab (C058) and the Kel Ajjer (C073) recorded. Standards v1.59.
Every ruler row checked against English Wikipedia (the lists and articles named in the sources; read in the built-in browser through the
API, 2026-11-24) and against an independent list: WorldStatesmen "Algeria", "Tunisia", "Libya" (built-in browser) and Bosworth, *The New
Islamic Dynasties* nos 22 (Husaynid Beys) and 23 (Qaramanlis) (erenow, built-in browser). Kuku, Beni Abbas and the Kel Ahaggar have no
independent dated list in the sources read: their rows are probable at most.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, five added polities, relations, administrations (W10:
Ottoman Algiers 1519–1659, Ottoman Tunis 1574–1591, Ottoman Tripolitania 1551–1711, 1793–1795 and 1835–1912), crosswalk (Cliopatria
v0.21, cloned 2026-11-24), one flag (the beylical flag of Tunis from 1831, §7c) and ratings (rubric v2.1).
PROPOSED 2026-11-24 (S293). Report notes/sessions/2026-11-24-S293-G12-B9.md. Template: changes/S292_G12_B8.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Barbarossa's Algiers 1516–1519 (C065): 'a' recorded i3 (the sources put the submission to the Porte in 1517 or 1519) | 'b' added.
  D2 Tunis before 1705 (C071, R1 a): 'a' the Regency of Tunis added 1591–1705 (the deys elected by the diwan from 1591; the Muradid beys
     from 1640 and Ibrahim Sharif 1702–1705 phases) | 'b' Muradid Tunis 1640–1702 as screened; the deys 1591–1640 recorded i5_v1.
  D3 Ahmed Bey's Constantine 1830–1837 (C077): 'a' added | 'b' the Regency of Algiers continues to 1837 (capital lost, territory held).
  D4 The Emirate of Mascara's end: 'a' 1843 (the Smala taken; Abdelkader in Morocco, I3) | 'b' 1847 (his surrender) kept.
  D5 Beni Abbas's end: 'a' 1783 (the bey of Constantine recognising whichever Mokrani sent tribute, V1) | 'b' 1839 kept.
  D6 The Kingdom of Kuku (C064): 'a' added c. 1515–c. 1730 (the Boukhtouche line of the same house to the Turkish bordjs) | 'b' to 1638.
  D7 The Sultanate of Tuggurt (C058): 'a' added c. 1414–1854 (a tributary house, V1–V3 pass) | 'b' recorded defer.
  D8 The Kel Ahaggar (C073, R2 a): 'a' added c. 1750–1903, tier B | 'b' recorded i4.
  D9 Tripoli under the deys (C069): 'a' recorded i5_v1 (the Porte kept naming governors) | 'b' P01417 from 1611, the deys a phase.
  D10 The Fezzan under the Awlad Muhammad (C066): 'a' recorded defer | 'b' added with four spans (c. 1550–1811).
Run from the repo root:  python changes/S293_G12_B9.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S293')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
ALG, TNB, KAR, BAB, MAS = 'P01416', 'P00858', 'P01417', 'P00767', 'P00978'
OTT, HAF, SPN, FRB, FRJ, USA, GBR, MOR, DEN = 'P00621', 'P00578', 'P00579', 'P00949', 'P00972', 'P00895', 'P00859', 'P00845', 'P00409'
VEN, TLM = 'P00297', 'P00581'
TAG = ('S3-G12-B9 (S293): ', 'S3-G12-B9（S293）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
AG, DY, BY, PA, SU, SNA, EM, SH = 'title.agha', 'title.dey', 'title.bey', 'title.pasha', 'title.sultan', 'title.sultana', 'title.emir', 'title.sheikh'
AM, PM = 'title.amenokal', 'title.prime_minister'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    AL=('enwiki_algiers_g12b9', 'English Wikipedia, "Regency of Algiers", "List of governors and rulers of the Regency of Algiers", "Aruj '
        'Barbarossa", "Hayreddin Barbarossa", "Beylik of Constantine", "Ahmed Bey", "Emirate of Abdelkader", "Emir Abdelkader", "Treaty of '
        'Tafna", "Desmichels Treaty", "Battle of the Smala", "Invasion of Algiers (1830)" (read through the API in the built-in browser, S293)',
        'https://en.wikipedia.org/wiki/List_of_governors_and_rulers_of_the_Regency_of_Algiers',
        'Beylerbeys 1517–1588 (Oruç 1517–1518, Hayreddin 1518–1545 …), pashas 1588–1659, aghas 1659–1671 (Khalil, Ramadan, Chabane, Ali), deys '
        '1671–1830 (Trik 1671–1682 … Hussein 1818–1830); the infobox: "1516–1519 Sultanate, 1519–1659 Pashalik, 1659 (de facto in 1626)–1830 '
        'military republic"; population 2.5–3 million (1830). Ahmed Bey, bey of Constantine 1826–1837, took the title of pasha (1833); '
        'Constantine taken 13 October 1837. Abdelkader proclaimed 27 November 1832; Desmichels 1834; Tafna 30 May 1837; the Smala taken 16 May '
        '1843; surrender 23 December 1847.'),
    WA=('worldstatesmen_algeria', 'WorldStatesmen, "Algeria" (B. Cahoon; read in the built-in browser, S293)', 'https://www.worldstatesmen.org/Algeria.html',
        'Independent list: Oruç ruler of Algiers 1516–1517, Ottoman governor 1517–1518; Ahmed Belkadi 1520–1525; aghas 1659–1671; deys with month '
        'dates (Trik 1671–1677, Hassan I 1677–Jul 1683, Mezzomorto Jul 1683–1685, Ibrahim I 1686–Dec 1688, Shaban Dec 1688–Jul 1695 … Hüseyin III '
        '1 Mar 1818–5 Jul 1830); Abd-el-Kader emir of Mascara 22 Nov 1832–Dec 1843 (in exile in Morocco to 23 Dec 1847); beys of Constantine '
        '(Ahmed Bey 1826–15 Dec 1837); the Kel Ahaggar amenokals (c. 1750 confederation; Yunus to 1790, Ag Mama 1790–1830, al-Hajj Ahmad 1830–1877, '
        'Ahitaghel 1877–1900, Attisi with Mokhammed ag Urzig 1900–1905; French suzerainty 1903); the sultans of Tuggurt (founded 1414, vassal '
        'of Algiers from 1552, abolished 2 Dec 1854).'),
    TU=('enwiki_tunis_g12b9', 'English Wikipedia, "Ottoman Tunisia", "Deys of Tunis", "Muradid dynasty", "Murad I Bey", "Hammuda Pasha Bey", '
        '"List of beys of Tunis", "Husainid dynasty", "Beylik of Tunis", "Flag of Tunisia", "Treaty of Bardo" (read through the API in the '
        'built-in browser, S293)', 'https://en.wikipedia.org/wiki/List_of_beys_of_Tunis',
        'The dey chosen by the diwan from 1591, "almost absolute power" 1593–1647 (Ibrahim Roudesli 1591–1593, Moussa 1593, Uthman 1593–1610, '
        'Yusuf 1610–1637, Usta Murad 1637–1640); the beyship hereditary under Murad I (1613); Hammuda controlled the dey\'s election from 1640 '
        'and was named pasha (1659); Murad II 1666–1675, Mohamed 1675–1696, Ramadan 1696–1699, Murad III 1699–9 June 1702, Ibrahim Sharif '
        '9 June 1702–15 July 1705; the Husainid beys 1705–1957 with day dates; the constitution 1861–1864; the flag adopted 1831 (1835 in '
        'other sources); the Treaty of Bardo 12 May 1881.'),
    WT=('worldstatesmen_tunisia', 'WorldStatesmen, "Tunisia" (B. Cahoon; read in the built-in browser, S293)', 'https://www.worldstatesmen.org/Tunisia.html',
        'Independent list: Ottoman pashas 1574–1587; deys "titular after 1666" (Ibrahim Ruzili 1587–1591, Musa 1591–1593, Kara Osman '
        '1593–Sep 1610, Yusuf 1610–1637, Usta Murad 1637–Jun 1640 …); beys "subordinated to the deys until 1666, regents 1666–1705" (Ramadan '
        '1591–1613, Murad 1613–1631, Hammuda 1631–1666, Murad II 1666–1675, Muhammad 1675–14 Oct 1696, Muhammad bin Choukr in rebellion '
        'Nov 1694–Apr 1695, Ramadan II 14 Oct 1696–Mar 1699, Murad III 16 Mar 1699–9 Jun 1702, Ibrahim ash-Sharif 10 Jun 1702–15 Jul 1705); '
        'the Husainids with day dates; "1726–1821 subordinated to Algiers"; tribute to the Porte ended 25 Oct 1871.'),
    BO=('bosworth_nid_tunis_tripoli', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 1996), nos 22 and 23: the Husaynid Beys and the '
        'Qaramanlis (erenow.org, read in the built-in browser, S293)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/23.php',
        'Independent lists: Husaynids 1117/1705 al-Husayn I … 1196/1782 Hammuda, 1229/1814 Uthman and Mahmud, 1239/1824 al-Husayn II, '
        '1251/1835 Mustafa, 1253/1837 Ahmad I, 1271/1855 Muhammad II, 1276/1859 Muhammad III al-Sadiq (French occupation 1298/1881); tribute to '
        'Istanbul thrown off 1261/1845. Qaramanlis 1123/1711 Ahmad I, 1157/1745 Muhammad, 1167/1754 Ali I, 1209/1795 Ahmad II, 1210/1796 Yusuf, '
        '1248–51/1832–5 Ali II, 1251/1835 Ottoman direct rule.'),
    TR=('enwiki_tripoli_g12b9', 'English Wikipedia, "Ottoman Tripolitania", "Pasha of Tripoli" (list of governors), "Karamanli dynasty", '
        '"Awlad Muhammad", "Fezzan" (read through the API in the built-in browser, S293)', 'https://en.wikipedia.org/wiki/Karamanli_dynasty',
        'Ottoman beylerbeys from 1551 (Safer Dey 1603–1614, Sherif Pasha 1614–1626, Osman Saqizli 1631–1672, rapid changes 1672–1711); '
        'the 1711 coup; Ahmed I 29 July 1711–4 November 1745, Mehmed to 24 July 1754, Ali I to 30 July 1793, Ali Burghul 30 July 1793–20 January '
        '1795, Ahmed II 20 January–11 June 1795, Yusuf 11 June 1795–20 August 1832, Ali II to 26 May 1835; the Awlad Muhammad of the Fezzan '
        'c. 1550–1812 with repeated Ottoman expeditions.'),
    WL=('worldstatesmen_libya', 'WorldStatesmen, "Libya" (B. Cahoon; read in the built-in browser, S293)', 'https://www.worldstatesmen.org/Libya.htm',
        'Independent list: Ottoman beylerbeys 1551–1711; "Sultans" Ahmad I 29 Jul 1711–2 Nov 1745, Mehmed to 24 Jul 1754, Ali I to 30 Jul 1793, '
        'Seydi Ali (usurper) 30 Jul 1793–Nov 1794, Ahmad II Nov 1794–24 Jan 1796, Yusuf 24 Jan 1796–5 Aug 1832, Ali II 5 Aug 1832–26 May 1835; '
        'the sultans of the Fezzan c. 1566–1842 with Tripolitan governors in 1577–1582, 1612–1614, 1623–1626, 1689 and 1690.'),
    KA=('enwiki_kabylia_g12b9', 'English Wikipedia, "Kingdom of Beni Abbas", "Kingdom of Kuku", "Ahmed ou el Kadhi", "Ait Lqadi", "Ait Mokran", '
        '"Ahmed Ait Mokran", "Second Battle of Kalaa of the Beni Abbes (1559)" (API and search extracts, S293)', 'https://en.wikipedia.org/wiki/Kingdom_of_Kuku',
        'Beni Abbas: Abdelaziz sultan of the Kalâa (1510–1559), Ahmed Amokrane 1559–1600 (1596 in his own article), Sidi Naceur to his '
        'murder (1620), Si Betka (sheikh of the Medjana; d. 1680), Bouzid 1680–1734, El Hadj Bouzid 1734–1783; then vassals of the bey of '
        'Constantine. Kuku: Ahmed ou el Kadhi c. 1515–1527 (Algiers 1520–1525/27), Si Amar 1546–1618 (letter to Philip II, 1598), the usurper '
        'Mohamed (1618), Si Ahmed Atounsi Boukhtouche (d. 1696), Si Ali Boukhtouche 1696–1730; the lead dates the dynasty to "1632 or 1638", '
        'the infobox to c. 1730.'),
    KX=('kabylia_kingdoms_independent', 'Independent extracts on the Kabyle kingdoms: Haut Commissariat à l\'Amazighité, colloquium "Les '
        'royaumes amazighs: Koukou" (hcamazighite.dz: the kingdom "lasted almost two centuries"); Revue d\'histoire méditerranéenne, Université '
        'de Béjaïa (Algiers under the Ath al-Qadi to 1525); Algérie 360 "Le royaume de Koukou (1514–1730)"; Hugh Roberts, Berber Government '
        '(I.B. Tauris 2014), as cited (search extracts, S293)', 'https://hcamazighite.dz/',
        'Secondary confirmation of Kuku\'s span and of its hold on Algiers; no dated list of the kings of Kuku or the Mokrani sheikhs.'),
    SA=('enwiki_sahara_g12b9', 'English Wikipedia, "Sultanate of Tuggurt", "Touggourt", "Kel Ahaggar", "Amenukal", "Kel Ajjer", "Ouargla", '
        '"M\'zab", "Moussa Ag Amastan", "List of rulers of Kel Ahaggar" (API and search extracts, S293)', 'https://en.wikipedia.org/wiki/Sultanate_of_Tuggurt',
        'Tuggurt: founded 1414 by Sulayman ibn Djellab; vassal of Algiers after Salah Raïs\'s expedition (1552); sultans dated from 1756 (Umar I) to '
        'Sulayman IV (1852–1854), with Aisha (1833–1840); French occupation 1854. Kel Ahaggar: an amenokal from c. 1750, French suzerainty 1903; '
        'Kel Ajjer at war with the Kel Ahaggar 1874–1878; the Mzab annexed 1882.'),
    XI=('ottoman_maghreb_independent', 'Independent extracts on the Ottoman Maghreb: Britannica "Abdelkader"; EBSCO Research Starters '
        '"Abdelkader" (proclaimed 22 November 1832; forced into Morocco late in 1843); Larousse "Abd el-Kader"; Hérodote.net (surrender '
        '23 December 1847); Hathaway and Güner via the S284 screening for R1 (search extracts, S293)', 'https://www.britannica.com/biography/Abdelkader',
        'Secondary confirmation of the Emirate\'s chronology (the Smala 16 May 1843, refuge in Morocco, return in 1845–1846, surrender 1847).'),
    PO=('maghreb_population_note_g12b9', 'Population literature for the Ottoman Maghreb: English Wikipedia "Regency of Algiers" (infobox: '
        '2.5–3 million in 1830), "Beylik of Tunis", "Ottoman Tripolitania" (search extracts and reading, S293)', 'https://en.wikipedia.org/wiki/Regency_of_Algiers',
        'No census exists before French rule; modern estimates put Algeria at about 2–3 million, Tunisia at about 1 million and Tripolitania '
        'with the Fezzan at about half a million in the 18th and early 19th centuries, with heavy losses in the plagues of 1620–1622, 1784–1787 '
        'and 1817–1822. Basis for the statement that these populations are rough estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCA = ';'.join((W, AL, WA))
SRCT = ';'.join((W, TU, WT))
SRCH = ';'.join((W, TU, WT, BO))
SRCK = ';'.join((W, TR, WL, BO))
SRCB = ';'.join((W, KA, KX))
SRCS = ';'.join((W, SA, WA))
SRCM = ';'.join((W, AL, WA, XI))
POPS = ';'.join((W, PO))

# ------------------------------------------------------------------ vocabulary
for pid_, f_ in [
        ('place.kuku', dict(en='Kuku', zh='库库', note_en='Promontory town of the Ait Yahia in Greater Kabylia, capital of the Ath l-Qadi kings (Aourir before)',
                            note_zh='大卡比利亚艾特叶海亚部之岬角城镇，卡迪家族诸王之都（此前为奥里尔）', modern_en='Koukou', modern_zh='库库')),
        ('place.medjana', dict(en='Medjana', zh='迈贾纳', note_en='Fortress (Borj Medjana) on the Medjana plain, seat of the Mokrani sheikhs from the 17th century',
                               note_zh='迈贾纳平原之堡（迈贾纳堡），17世纪起为穆克拉尼谢赫之驻地', modern_en='Medjana', modern_zh='迈贾纳')),
        ('place.touggourt', dict(en='Touggourt', zh='图古尔特', note_en='Oasis town of the Oued Righ, seat of the Banu Djellab sultans',
                                 note_zh='里尔河谷之绿洲城镇，杰拉卜家族苏丹之驻地', modern_en='Touggourt', modern_zh='图古尔特')),
        ('place.mascara', dict(en='Mascara', zh='马斯卡拉', note_en='Town of western Algeria where Abdelkader was proclaimed emir; his first capital (1832–1835)',
                               note_zh='阿尔及利亚西部城镇，阿卜杜卡迪尔于此被拥为埃米尔；其首都（1832—1835年）', modern_en='Mascara', modern_zh='马斯卡拉'))]:
    d.add_term('places', id=pid_, country='DZA', source=W, **f_)
d.add_term('titles', id=AM, en='Amenokal', zh='阿梅诺卡尔', gender='m',
           note_en='Supreme chief of a Tuareg confederation (drum group, ettebel), chosen among the close kin of the last',
           note_zh='图阿雷格联盟（鼓群）之最高首领，自前任之近亲中推选', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND = ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
WHOLE = ('the whole polity', '整个政权')

# ------------------------------------------------------------------ 1. labels, spans, fields (legacy polities)
EXP = {ALG: [('1659', '1830')], TNB: [('1705', '1881')], KAR: [('1711', '1793'), ('1795', '1835')], BAB: [('1510', '1839')], MAS: [('1832', '1847')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))

d.set_polity(ALG, source=SRCA, enwiki='Regency of Algiers', wikidata='Q3045696', present_day_codes='DZA', founder_en='Khalil Agha', founder_zh='哈利勒·阿迦')
d.set_span(ALG, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Regency (Deylik) of Algiers as a state of its own (S284 R1 a: the office that holds effective power counts as the '
           'governorship). In 1659 the janissary diwan stripped the Porte\'s pasha of power and chose its own agha to govern; after four aghas the '
           'corsairs raised the first dey (1671), elected thereafter by the diwan for life; from 1710 the deys refused the pasha sent from Istanbul '
           'and took his title themselves. The deys made their own treaties and wars with the European powers, Morocco and Tunis, ruled the beyliks '
           'of the West, Titteri and Constantine through beys they appointed, and remitted only gifts to the Porte (nominal Ottoman suzerainty, I1). '
           'Ends with the French capture of Algiers and Hussein Dey\'s capitulation (5 July 1830); Ahmed Bey\'s government at Constantine is its own '
           'polity (S293 D3 a). Nominal start: 1516 (Oruç Barbarossa\'s capture of Algiers; the beylerbeys and pashas appointed by the Porte governed '
           'it until 1659, recorded i5_v1). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '作为自主国家之阿尔及尔摄政国（德伊国）（S284 R1 a：掌实权之职位视为总督职）。1659年近卫军议会夺奥斯曼所派帕夏之权，自选阿迦理政；'
           '经四任阿迦后，海盗首领拥立首任德伊（1671年），此后由议会终身选任；1710年起德伊拒纳伊斯坦布尔所派之帕夏而自兼其衔。德伊自行与欧洲诸国、摩洛哥及突尼斯'
           '订约开战，经其任命之贝伊统治西部、提特里与君士坦丁三贝伊辖区，对奥斯曼仅致礼品（名义宗主权，I1）。以法军攻取阿尔及尔、侯赛因德伊投降（1830年7月5日）'
           '终；君士坦丁之艾哈迈德贝伊政府另为政权（S293 D3 a）。名义起始：1516年（奥鲁奇·巴巴罗萨攻取阿尔及尔；至1659年由奥斯曼任命之贝勒贝伊与帕夏统治，'
           '记为i5_v1）。证据等级A（I4 v1.24）。')

d.set_polity(TNB, source=SRCH, enwiki='Beylik of Tunis', wikidata='Q4899891', present_day_codes='TUN')
d.set_span(TNB, 1, start_precision='', end_precision='', certainty=C, source=SRCH,
           note_en=TAG[0] + 'The Beylik of Tunis under the Husainid beys. Al-Husayn ibn Ali, an officer of Ibrahim Sharif, was proclaimed bey when the '
           'Algerians carried Ibrahim off (15 July 1705); historiography treats the Husainid beylik as a state of its own (a separate state article; '
           '§3.1 R2 internal-takeover test), so it does not continue the Regency of Tunis of the deys and Muradid beys (S293 D2 a). The Porte '
           'recognised the beys as beylerbeys with hereditary succession; they made their own treaties, kept their own army and from 1845 ceased '
           'the tribute (nominal suzerainty, I1). Tributary to Algiers 1756–1807; a constitutional monarchy 1861–1864. Ends with the Treaty of Bardo '
           '(12 May 1881), a French protectorate (I2; X1180). Nominal end: 1957 (the Husainid beys reigned under the protectorate; Muhammad VIII '
           'took the title of king at independence in 1956 and was deposed on 25 July 1957). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '侯赛因王朝贝伊治下之突尼斯贝伊国。易卜拉欣·谢里夫之部将侯赛因·本·阿里于阿尔及尔人掳走易卜拉欣时被拥为贝伊（1705年7月15日）；史学视'
           '侯赛因贝伊国为独立之国家（有单独国家条目；§3.1 R2内部夺权检验），故不延续德伊与穆拉德贝伊之突尼斯摄政国（S293 D2 a）。奥斯曼承认诸贝伊为世袭之'
           '贝勒贝伊；其自行订约、拥有己军，1845年起停纳贡赋（名义宗主权，I1）。1756—1807年向阿尔及尔纳贡；1861—1864年为君主立宪制。以《巴尔杜条约》'
           '（1881年5月12日）成为法国保护国终（I2；X1180）。名义终止：1957年（保护国时期侯赛因贝伊在位；穆罕默德八世于1956年独立时称王，1957年7月25日被废）。'
           '证据等级A（I4 v1.24）。')

d.set_polity(KAR, source=SRCK, enwiki='Karamanli dynasty', wikidata='Q1929987', present_day_codes='LBY', founder_en='Ahmed Karamanli', founder_zh='艾哈迈德·卡拉曼利')
d.set_span(KAR, 1, start_precision='', end_precision='', certainty=C, source=SRCK,
           note_en=TAG[0] + 'Tripoli under the Karamanli pashas. Ahmed Karamanli, a Kouloughli cavalry officer, killed the Ottoman governor and seized '
           'Tripoli (29 July 1711); the Porte recognised him as pasha. A hereditary house under nominal Ottoman suzerainty, with its own treaties, '
           'corsair wars and Saharan expeditions to the Fezzan and Cyrenaica (I1). The years of the deys before 1711 are recorded i5_v1 (S293 D9 a). '
           'The span ends when the Ottoman officer Ali Burghul deposed the Karamanli and restored Ottoman rule (30 July 1793). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '卡拉曼利帕夏治下之的黎波里。库卢格利骑兵军官艾哈迈德·卡拉曼利杀奥斯曼总督而据的黎波里（1711年7月29日）；奥斯曼承认其为帕夏。名义奥斯曼'
           '宗主下之世袭家族，自行订约、行海盗之战并出兵费赞与昔兰尼加（I1）。1711年前诸德伊之年代记为i5_v1（S293 D9 a）。本时段以奥斯曼军官阿里·布尔古勒废'
           '卡拉曼利、恢复奥斯曼统治（1793年7月30日）终。证据等级A（I4 v1.24）。')
d.set_span(KAR, 2, start_precision='', end_precision='', certainty=C, source=SRCK,
           note_en='After a gap (1793–1795: Ali Burghul\'s Ottoman restoration), Ali I\'s sons Ahmed II and Yusuf retook Tripoli with the help of the bey '
           'of Tunis (January 1795): the same house and title return within two years (§3.3). Yusuf seized power from his brother (June 1795), fought '
           'the First Barbary War with the United States (1801–1805) and brought the Fezzan under direct rule (1811). Ends when an Ottoman fleet landed, '
           'deposed Ali II and restored direct rule (26 May 1835; X1177).',
           note_zh='经中断（1793—1795年：阿里·布尔古勒恢复奥斯曼统治）后，阿里一世之子艾哈迈德二世与优素福借突尼斯贝伊之助收复的黎波里（1795年1月）：同一家族与'
           '称号于两年内复归（§3.3）。优素福自其兄手中夺权（1795年6月），与美国进行第一次巴巴里战争（1801—1805年），并使费赞归于直辖（1811年）。以奥斯曼舰队'
           '登陆、废阿里二世并恢复直辖（1835年5月26日；X1177）终。')

d.set_polity(BAB, source=SRCB, enwiki='Kingdom of Beni Abbas', wikidata='Q3446243', present_day_codes='DZA', founder_en='Abdelaziz Labes', founder_zh='阿卜杜勒阿齐兹·拉贝斯')
d.set_span(BAB, 1, end=1783, start_precision='', end_precision='', certainty=PR, source=SRCB, drop_phases=True,
           note_en=TAG[0] + 'The Kabyle sultanate of the Mokrani (Ait Mokran) at the Kalâa of the Ait Abbas in the Biban mountains. After the Spanish '
           'took Béjaïa (1510) the tribes of Lesser Kabylia gathered at the Kalâa under its sultans, who fought Algiers (1550–1559, 1590, 1598), '
           'reached Biskra and Touggourt and kept their own army of arquebusiers; from Si Betka the head of the house ruled from Borj Medjana as '
           'sheikh of the Medjana, and Algiers paid the ouadia for passage through the Iron Gates. After El Hadj Bouzid\'s death (1783) the house broke '
           'into factions and the bey of Constantine recognised as sheikh whichever Mokrani sent him tribute (V1; S293 D5 a): the later sheikhs are '
           'recorded i5_v1. Nominal end: 1872 (the Mokrani served the bey and then France as khalifa and bachagha of the Medjana until the revolt of '
           '1871–1872). Evidence tier A (I4 v1.24): Mármol\'s description (1573) before the midpoint.',
           note_zh=TAG[1] + '比班山中艾特阿巴斯堡之穆克拉尼家族卡比利亚苏丹国。西班牙取贝贾亚（1510年）后，小卡比利亚诸部聚于该堡之苏丹麾下；诸苏丹与阿尔及尔交战'
           '（1550—1559、1590、1598年），兵至比斯克拉与图古尔特，拥有己之火绳枪兵；自西·贝特卡起家族首领以迈贾纳谢赫之名据迈贾纳堡统治，阿尔及尔须付通行费以过'
           '“铁门”。哈吉·布齐德卒（1783年）后家族分裂为数派，君士坦丁贝伊承认能向其纳贡之穆克拉尼为谢赫（V1；S293 D5 a）：此后之谢赫记为i5_v1。名义终止：1872年'
           '（穆克拉尼先后为贝伊与法国效力，任迈贾纳之哈里发与巴沙加，至1871—1872年起义）。证据等级A（I4 v1.24）：马尔莫尔之记述（1573年）在中点之前。')

d.set_polity(MAS, source=SRCM, enwiki='Emirate of Abdelkader', wikidata='Q3591817', present_day_codes='DZA')
d.set_span(MAS, 1, end=1843, start_precision='', end_precision='', certainty=PR, source=SRCM, drop_phases=True,
           note_en=TAG[0] + 'The emirate of Abd al-Qadir (Abdelkader), proclaimed commander of the faithful by the tribes of western Algeria on the '
           'Ghriss plain (22–27 November 1832). With a council, eight khalifaliks, a standing army, arms factories and a mint, it held most of the '
           'interior of western and central Algeria; France recognised it by the Desmichels treaty (1834) and the Treaty of Tafna (1837), which left '
           'it two-thirds of Algeria. War resumed in 1839; the French took Tagdemt and Mascara (1841) and Tlemcen (1842) and captured the Smala '
           '(16 May 1843), after which Abdelkader held no territory and withdrew into Morocco (late 1843; I3, S293 D4 a). His campaigns from Morocco '
           'and the rising of 1845–1846 are recorded i3. Nominal end: 1847 (Abdelkader\'s surrender to Lamoricière on 23 December 1847). '
           'Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '阿卜杜卡迪尔之埃米尔国，1832年11月22—27日于盖里斯平原被阿尔及利亚西部诸部拥为信士之长官。其设议会、八个哈里发辖区、常备军、兵工厂与'
           '造币厂，据阿尔及利亚西部与中部内陆之大部；法国以德米谢尔条约（1834年）与塔夫纳条约（1837年）承认之，后者予其阿尔及利亚三分之二之地。1839年战事再起；'
           '法军取塔格丹普特与马斯卡拉（1841年）及特莱姆森（1842年），并于1843年5月16日俘获其营帐，此后阿卜杜卡迪尔已无领土，退入摩洛哥（1843年末；I3，'
           'S293 D4 a）。其自摩洛哥之征战与1845—1846年之起事记为i3。名义终止：1847年（阿卜杜卡迪尔于1847年12月23日向拉莫里西埃投降）。证据等级A（I4 v1.24）。')

# ------------------------------------------------------------------ 1b. added polities (D2, D3, D6, D7, D8 a)
TUN = d.add_polity(
    fields=dict(name_en='Regency of Tunis', name_zh='突尼斯摄政国', region_id='reg.north_africa', present_day_codes='TUN;DZA',
                founder_en='The janissary diwan of Tunis', founder_zh='突尼斯近卫军议会', evidence_tier='A', enwiki='Ottoman Tunisia', wikidata='Q20018403'),
    spans=[dict(start=1591, end=1705, start_precision='', end_precision='', certainty=PR, source=SRCT,
                note_en=TAG[0] + 'Tunis under the deys and the Muradid beys (S293 D2 a). The janissaries rose against their officers and the Porte\'s '
                'pasha (1591) and their military council (diwan) chose a dey who governed with "almost absolute power" (Uthman Dey, Yusuf Dey), the '
                'pasha keeping only a nominal precedence (S284 R1 a, as for Algiers from 1659). The deys created the office of bey to collect the '
                'taxes of the interior; it became hereditary under Murad I (1613), and his son Hammuda controlled the election of the deys from 1640 '
                'and was named pasha (1659): the Muradid beys are a phase of the same state (an internal takeover with the capital and institutions; '
                'no separate state article). The succession war among Murad II\'s heirs (1675–1702) brought Algerian invasions (1686, 1694); Ibrahim '
                'Sharif, agha of the janissaries, killed the last Muradid and took the titles of dey, bey and pasha (1702). Ends when the Algerians '
                'carried Ibrahim off and al-Husayn ibn Ali was proclaimed bey (15 July 1705), the start of the Husainid Beylik (P00858). '
                'Nominal start: 1574 (the Ottoman conquest of Tunis; pashas appointed by the Porte governed until the janissary revolt, recorded i5_v1). '
                'Evidence tier A (I4 v1.24).',
                note_zh=TAG[1] + '诸德伊与穆拉德王朝贝伊治下之突尼斯（S293 D2 a）。近卫军起而反抗其长官与奥斯曼帕夏（1591年），其军事议会选出德伊，以“近乎绝对之权力”'
                '理政（奥斯曼德伊、优素福德伊），帕夏仅保名义上之尊位（S284 R1 a，与1659年起之阿尔及尔同）。德伊设贝伊一职以征内地赋税；穆拉德一世时（1613年）该职'
                '世袭，其子哈穆达自1640年起操纵德伊之选举，并受封帕夏（1659年）：穆拉德王朝贝伊为同一国家之阶段（携首都与制度之内部夺权；无单独国家条目）。穆拉德'
                '二世诸继承人之争（1675—1702年）引来阿尔及尔之入侵（1686、1694年）；近卫军阿迦易卜拉欣·谢里夫杀末代穆拉德贝伊，兼德伊、贝伊与帕夏之衔（1702年）。'
                '以阿尔及尔人掳走易卜拉欣、侯赛因·本·阿里被拥为贝伊（1705年7月15日）终，侯赛因贝伊国（P00858）由此开始。名义起始：1574年（奥斯曼征服突尼斯；至'
                '近卫军起事前由奥斯曼任命之帕夏统治，记为i5_v1）。证据等级A（I4 v1.24）。')],
    phases=[P(1591, 1640, 'The deys', '诸德伊',
              'From the janissary revolt in Tunis (1591): Uthman Dey and Yusuf Dey, the Andalusian settlement (1609–1610), the hereditary beyship of '
              'Murad I (1613), until Hammuda Bey\'s control of the deylik (1640).', '自突尼斯近卫军起事（1591年）起：奥斯曼德伊与优素福德伊，安达卢斯移民之定居'
              '（1609—1610年），穆拉德一世之世袭贝伊职（1613年），至哈穆达贝伊控制德伊职（1640年）止。'),
            P(1640, 1675, 'Hammuda and Murad II', '哈穆达与穆拉德二世',
              'From Hammuda Bey\'s control of the deylik (1640): the pasha\'s title (1659), Murad II\'s defeat of the janissary rising (1673), until '
              'his death (1675).', '自哈穆达贝伊控制德伊职（1640年）起：帕夏之衔（1659年），穆拉德二世平近卫军之乱（1673年），至其卒（1675年）止。'),
            P(1675, 1702, 'Revolutions of Tunis', '突尼斯革命',
              'From the death of Murad II (1675): the war between his sons and brother, the Algerian invasions of 1686 and 1694, Mohamed Bey\'s '
              'recovery and Murad III, until Ibrahim Sharif\'s coup (1702).', '自穆拉德二世卒（1675年）起：其子与其弟之战，1686年与1694年阿尔及尔之入侵，'
              '穆罕默德贝伊之收复与穆拉德三世，至易卜拉欣·谢里夫之政变（1702年）止。'),
            P(1702, 1705, 'Ibrahim Sharif', '易卜拉欣·谢里夫',
              'From Ibrahim Sharif\'s coup (1702): the agha of the janissaries as dey, bey and pasha, until his capture by the Algerians (1705).',
              '自易卜拉欣·谢里夫之政变（1702年）起：近卫军阿迦兼任德伊、贝伊与帕夏，至其为阿尔及尔人所俘（1705年）止。',
              short=('a mandatory boundary (Ph2 b: a change of ruling house)', '强制分界（Ph2 b：统治家族更替）'))],
    ratings={}, source=SRCT, reason_en='D2 a (S293): S284 C071 tested and extended to the dey regime under R1 a')

KUK = d.add_polity(
    fields=dict(name_en='Kingdom of Kuku', name_zh='库库王国', region_id='reg.north_africa', present_day_codes='DZA',
                founder_en='Ahmed ou el Kadhi', founder_zh='艾哈迈德·乌·卡迪', evidence_tier='A', enwiki='Kingdom of Kuku', wikidata='Q3446186'),
    spans=[dict(start=1515, end=1730, start_precision=CI, end_precision=CI, certainty=DI, source=SRCB,
                note_en=TAG[0] + 'The kingdom (sultanate) of the Ath l-Qadi in Greater Kabylia (S293 D6 a). Ahmed ou el Kadhi, a judge of the Hafsid court '
                'of Béjaïa, led the Kabyle tribes against the Spanish and, after breaking with the Barbarossas, made Aourir and then Kuku his seat; he '
                'defeated Hayreddin on the Isser (1519) and held Algiers (1520–1525/27). His successors ruled the Zwawa confederation through its village '
                'assemblies with an army of arquebusiers, allied in turn with Spain (letters to Philip II and Philip III, 1598–1604) and with Algiers, and '
                'paid Algiers only tribute. After the murder of Si Amar (1618) the house continued under the Boukhtouche line (Rinn\'s "Ouled '
                'Boukhetouch", a new family name, not a new house) until the Turkish bordjs in the Sebaou and the makhzen of the Amraoua ended their '
                'independence (c. 1730). Start and end disputed: enwiki\'s lead ends the dynasty in "1632 or 1638", its infobox and the HCA colloquium '
                'about 1730. Evidence tier A (I4 v1.24): Mármol (1573) and the Spanish letters (1598) before the midpoint.',
                note_zh=TAG[1] + '大卡比利亚卡迪家族之王国（苏丹国）（S293 D6 a）。贝贾亚哈夫斯朝廷之法官艾哈迈德·乌·卡迪率卡比利亚诸部抗击西班牙，与巴巴罗萨兄弟决裂'
                '后先以奥里尔、后以库库为驻地；其于伊塞尔河败海雷丁（1519年），据阿尔及尔（1520—1525/27年）。其继承者经村社议会统治祖瓦瓦联盟，拥火绳枪兵，先后与'
                '西班牙（致腓力二世与腓力三世之书信，1598—1604年）及阿尔及尔结盟，对阿尔及尔仅纳贡。西·阿马尔被杀（1618年）后，家族以布赫图什一支延续（林恩所谓'
                '“布赫图什氏”为新姓氏而非新家族），至土耳其人于塞巴乌河谷筑堡、设阿姆拉瓦部马赫赞而终其独立（约1730年）。起止有争议：英文维基导言以王朝止于“1632或'
                '1638年”，其信息框与HCA研讨会作约1730年。证据等级A（I4 v1.24）：马尔莫尔（1573年）与西班牙书信（1598年）在中点之前。')],
    phases=[P(1515, 1527, 'Ahmed ou el Kadhi and Algiers', '艾哈迈德·乌·卡迪与阿尔及尔',
              'From the foundation of the kingdom at Aourir and Kuku (c. 1515): the war with the Barbarossas, the Isser (1519) and the rule over Algiers '
              '(1520–1525), until Ahmed\'s death (1527).', '自于奥里尔与库库立国（约1515年）起：与巴巴罗萨兄弟之战，伊塞尔河之役（1519年）与统治阿尔及尔'
              '（1520—1525年），至艾哈迈德卒（1527年）止。'),
            P(1527, 1618, 'Si Amar and the Spanish alliance', '西·阿马尔与西班牙联盟',
              'From the death of Ahmed ou el Kadhi (1527): the Zwawa troops in Algiers\' wars, the marriage alliance with Hasan Pasha, the letters to '
              'Spain (1598–1604), until the murder of Si Amar (1618).', '自艾哈迈德·乌·卡迪卒（1527年）起：祖瓦瓦兵参与阿尔及尔之战，与哈桑帕夏之联姻，'
              '致西班牙之书信（1598—1604年），至西·阿马尔被杀（1618年）止。'),
            P(1618, 1730, 'The Boukhtouche', '布赫图什家族',
              'From the murder of Si Amar (1618): the usurper Mohamed, Si Ahmed Atounsi Boukhtouche\'s return with Tunisian help, Si Ali\'s wars with the '
              'Turks, until the Turkish bordjs and the Amraoua makhzen (c. 1730).', '自西·阿马尔被杀（1618年）起：篡位者穆罕默德，西·艾哈迈德·图恩西·'
              '布赫图什借突尼斯之助归来，西·阿里与土耳其人之战，至土耳其人筑堡与设阿姆拉瓦部马赫赞（约1730年）止。')],
    ratings={}, source=SRCB, reason_en='D6 a (S293): S284 C064 add, the span to c. 1730')

TUG = d.add_polity(
    fields=dict(name_en='Sultanate of Tuggurt', name_zh='图古尔特苏丹国', region_id='reg.north_africa', present_day_codes='DZA',
                founder_en='Sulayman ibn Djellab', founder_zh='苏莱曼·伊本·杰拉卜', evidence_tier='A', enwiki='Sultanate of Tuggurt', wikidata='Q18415401'),
    spans=[dict(start=1414, end=1854, start_precision=CI, end_precision='', certainty=PR, source=SRCS,
                note_en=TAG[0] + 'The sultanate of the Banu Djellab at Touggourt and the Oued Righ oases (S293 D7 a). Sulayman ibn Djellab, said to be '
                'of Marinid descent, was recognised as ruler with the help of the nomads (traditionally 1414), kept the oases\' council and a guard of '
                'black slaves, and allied with the Douaouda of the Ziban. Salah Raïs\'s expedition (1552) made the sultans tributaries of Algiers; they '
                'kept their own succession, army and wars (I5: tribute alone does not end a polity), and the beys of Constantine marched on them several '
                'times. After the fall of Algiers (1830) they paid tribute to no one; the French took Touggourt (2 December 1854). Sultans are dated '
                'only from the 1750s; the founding year is traditional. Evidence tier A (I4 v1.24): Leo Africanus and the Algerian expedition (1552) '
                'before the midpoint.',
                note_zh=TAG[1] + '图古尔特与里尔河谷诸绿洲之杰拉卜家族苏丹国（S293 D7 a）。据称为马林王朝后裔之苏莱曼·伊本·杰拉卜借游牧部落之助被承认为统治者（传统'
                '作1414年），保留绿洲议会并设黑奴卫队，与齐班之杜阿乌达家族结盟。萨拉赫·赖斯之远征（1552年）使诸苏丹成为阿尔及尔之纳贡者；其保有己之继承、军队与'
                '战争（I5：仅纳贡不终止政权），君士坦丁诸贝伊屡次征之。阿尔及尔陷落（1830年）后不再向任何人纳贡；法军于1854年12月2日取图古尔特。诸苏丹仅自1750年代'
                '起有纪年；建国之年出自传统。证据等级A（I4 v1.24）：利奥·阿非利加努斯与阿尔及尔之远征（1552年）在中点之前。')],
    phases=[P(1414, 1552, 'The Banu Djellab', '杰拉卜家族',
              'From the foundation of the Sultanate of Tuggurt (c. 1414): Sulayman ibn Djellab, the Oued Righ oases and the Hafsid wars, until the '
              'Tuggurt expedition of Salah Raïs (1552).', '自图古尔特苏丹国建立（约1414年）起：苏莱曼·伊本·杰拉卜，里尔河谷诸绿洲与哈夫斯王朝之战，至萨拉赫·'
              '赖斯之图古尔特远征（1552年）止。'),
            P(1552, 1830, 'Tributaries of Algiers', '阿尔及尔之纳贡者',
              'From the Tuggurt expedition of Salah Raïs (1552): tribute to Algiers, the Mokrani and Constantine expeditions, the sultans of the 18th '
              'century, until the end of the Regency\'s overlordship (1830).', '自萨拉赫·赖斯之图古尔特远征（1552年）起：向阿尔及尔纳贡，穆克拉尼与君士坦丁'
              '之远征，18世纪诸苏丹，至摄政国宗主权终结（1830年）止。',
              long_=('no datable turning point is recorded in the sources read between the expedition of 1552 and the fall of Algiers', '所读资料于1552年远征与阿尔及尔陷落之间未记可资断代之转折点')),
            P(1830, 1854, 'The last sultans', '末代诸苏丹',
              'From the end of the Regency\'s overlordship (1830): Aisha\'s reign (1833–1840), the succession quarrels and the French advance, '
              'until the French capture of Touggourt (1854).', '自摄政国宗主权终结（1830年）起：阿伊莎之在位（1833—1840年），继承之争与法军推进，至法军攻取'
              '图古尔特（1854年）止。')],
    ratings={}, source=SRCS, reason_en='D7 a (S293): S284 C058 tested; a tributary house with its own succession and army')

AHG = d.add_polity(
    fields=dict(name_en='Kel Ahaggar', name_zh='凯尔阿哈加尔联盟', region_id='reg.north_africa', present_day_codes='DZA',
                founder_en='Salah', founder_zh='萨拉赫', evidence_tier='B', enwiki='Kel Ahaggar', wikidata='Q1738137'),
    spans=[dict(start=1750, end=1903, start_precision=CI, end_precision='', certainty=PR, source=SRCS,
                note_en=TAG[0] + 'The Tuareg confederation (drum group, ettebel) of the Hoggar mountains under its amenokal (S284 R2 a; S293 D8 a). The '
                'amenokal, chosen among the close kin of the last from the Kel Ghela, commanded the confederation\'s war, raids and caravan protection '
                'and treated with its neighbours, with a council of the elders of the noble and vassal tribes. It fought the Kel Ajjer (1874–1878), '
                'destroyed the Flatters mission (1881) and was defeated at Tit (1902); the amenokal accepted French suzerainty (1903; Moussa ag '
                'Amastan\'s submission 1904–1905), which ends the polity (I2). The amenokals before Yunus ag Sidi are known only from the oral '
                'succession; the confederation\'s start (c. 1750) follows the enwiki article and WorldStatesmen. Evidence tier B (I4 v1.24, the '
                'foreign-records note): no record of its own; the first dated outside records are Duveyrier\'s (1860s), after the midpoint.',
                note_zh=TAG[1] + '霍加尔山区由阿梅诺卡尔统领之图阿雷格联盟（鼓群）（S284 R2 a；S293 D8 a）。阿梅诺卡尔自凯尔盖拉部前任之近亲中推选，统领联盟之战争、劫掠与'
                '商队护卫并与邻部交涉，另有贵族与附庸诸部长老之议会。其与凯尔阿杰尔交战（1874—1878年），歼灭弗拉泰尔考察团（1881年），于蒂特败北（1902年）；阿梅诺'
                '卡尔接受法国宗主权（1903年；穆萨·阿格·阿马斯坦于1904—1905年归顺），政权由此终（I2）。尤努斯·阿格·西迪之前之诸阿梅诺卡尔仅见于口传世系；联盟之始'
                '（约1750年）依英文维基与WorldStatesmen。证据等级B（I4 v1.24，外国记载注）：无自身记载；最早有纪年之外部记载为杜韦里耶（1860年代），在中点之后。')],
    phases=[P(1750, 1877, 'The early amenokals', '早期诸阿梅诺卡尔',
              'From the formation of the Kel Ahaggar confederation (c. 1750): Yunus ag Sidi, Ag Mama and al-Hajj Ahmad, until the accession of Ahitaghel '
              '(1877).', '自凯尔阿哈加尔联盟形成（约1750年）起：尤努斯·阿格·西迪、阿格·马马与哈吉·艾哈迈德，至阿伊塔格勒继位（1877年）止。'),
            P(1877, 1903, 'Ahitaghel and the French advance', '阿伊塔格勒与法军推进',
              'From the accession of Ahitaghel (1877): the end of the Kel Ajjer war (1878), the Flatters mission (1881), the Battle of Tit (1902), until '
              'French suzerainty (1903).', '自阿伊塔格勒继位（1877年）起：与凯尔阿杰尔之战结束（1878年），弗拉泰尔考察团（1881年），蒂特之战（1902年），至法国'
              '宗主权（1903年）止。')],
    ratings={}, source=SRCS, reason_en='D8 a (S293): S284 C073 tested under R2 a')

CON = d.add_polity(
    fields=dict(name_en='Beylik of Constantine', name_zh='君士坦丁贝伊国', region_id='reg.north_africa', present_day_codes='DZA',
                founder_en='Ahmed Bey', founder_zh='艾哈迈德贝伊', evidence_tier='A', enwiki='Beylik of Constantine', wikidata='Q12195985'),
    spans=[dict(start=1830, end=1837, start_precision='', end_precision='', certainty=PR, source=SRCA,
                note_en=TAG[0] + 'Ahmed Bey\'s government at Constantine after the fall of Algiers (S293 D3 a). The last bey of the East, appointed by '
                'the dey in 1826, rejected the capitulation of 1830 and French investiture, ruled the eastern beylik "as head of state" with his own '
                'army, factories and treasury, styled himself pasha of Algiers (1833) and defeated Clauzel before Constantine (November 1836). The '
                'dey\'s government and diwan had dissolved at the capitulation, so the beylik is a new polity, not the Regency continued from a '
                'provincial capital. Ends with the French capture of Constantine (13 October 1837); Ahmed Bey\'s resistance in the Aurès to 1848 held '
                'no territory of its own (I3). Evidence tier A (I4 v1.24).',
                note_zh=TAG[1] + '阿尔及尔陷落后艾哈迈德贝伊于君士坦丁之政府（S293 D3 a）。1826年由德伊任命之末代东部贝伊拒绝1830年之投降与法国之册封，以“国家元首”'
                '身份统治东部贝伊辖区，拥有己之军队、工场与财库，自称阿尔及尔帕夏（1833年），并于君士坦丁城下败克洛泽尔（1836年11月）。德伊政府与议会已于投降时'
                '解散，故贝伊国为新政权，而非摄政国自省会延续。以法军攻取君士坦丁（1837年10月13日）终；艾哈迈德贝伊于奥雷斯山之抵抗（至1848年）无自有之领土（I3）。'
                '证据等级A（I4 v1.24）。')],
    phases=[P(1830, 1837, 'Ahmed Bey\'s beylik', '艾哈迈德贝伊之贝伊国',
              'From the fall of Algiers (1830): Ahmed Bey\'s rule over the East, his pasha\'s title (1833) and the victory over Clauzel (1836), until '
              'the French capture of Constantine (1837).', '自阿尔及尔陷落（1830年）起：艾哈迈德贝伊统治东部，其帕夏之衔（1833年）与胜克洛泽尔（1836年），至法军'
              '攻取君士坦丁（1837年）止。', short=WHOLE)],
    ratings={}, source=SRCA, reason_en='D3 a (S293): S284 C077 tested; seven years of an independent government after the Regency\'s fall')
NEW = (TUN, KUK, TUG, AHG, CON)
OLD = (ALG, TNB, KAR, BAB, MAS)
ALL = OLD + NEW
SRC = {ALG: SRCA, TNB: SRCH, KAR: SRCK, BAB: SRCB, MAS: SRCM, TUN: SRCT, KUK: SRCB, TUG: SRCS, AHG: SRCS, CON: SRCA}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[ALG] = d.rephase(ALG, [
    P(1659, 1671, 'Rule of the aghas', '阿迦统治',
      'From the janissary revolution in Algiers (1659): four aghas chosen by the diwan, the pasha reduced to ceremony, until the election of the first '
      'dey (1671).', '自阿尔及尔近卫军革命（1659年）起：议会所选之四任阿迦，帕夏沦为礼仪性职位，至首任德伊当选（1671年）止。'),
    P(1671, 1710, 'The early deys', '早期诸德伊',
      'From the election of the first dey (1671): the wars with France and the bombardments of Algiers (1681–1688), the Maghrebi war with Tunis '
      'and Morocco (1699–1702), Oran taken from Spain (1708), until the deys took the pasha\'s title (1710).', '自首任德伊当选（1671年）起：对法国之战与'
      '阿尔及尔遭炮击（1681—1688年），与突尼斯及摩洛哥之马格里布战争（1699—1702年），自西班牙取奥兰（1708年），至德伊兼任帕夏（1710年）止。'),
    P(1710, 1792, 'Dey-pashas of Algiers', '阿尔及尔德伊帕夏',
      'From the deys\' assumption of the pasha\'s title (1710): Baba Ali Chaouch\'s reforms, the loss of Oran (1732), the Danish and Spanish attacks '
      '(1770, 1775), Mohammed ben-Osman\'s reign, until the recovery of Oran (1792).', '自德伊兼任帕夏（1710年）起：巴巴·阿里·乔乌什之改革，失奥兰'
      '（1732年），丹麦与西班牙之攻击（1770、1775年），穆罕默德·本·奥斯曼之统治，至收复奥兰（1792年）止。'),
    P(1792, 1830, 'From Oran to the French conquest', '自奥兰至法国征服',
      'From the recovery of Oran (1792): famine and the Darqawa revolt, the deys murdered by the janissaries, the Second Barbary War and the '
      'bombardment of 1816, Hussein Dey and the fan affair (1827), until the invasion of Algiers (1830).', '自收复奥兰（1792年）起：饥荒与达尔卡瓦起事，'
      '德伊屡为近卫军所杀，第二次巴巴里战争与1816年之炮击，侯赛因德伊与扇击事件（1827年），至入侵阿尔及尔（1830年）止。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[TNB] = d.rephase(TNB, [
    P(1705, 1735, 'Husayn ibn Ali', '侯赛因·本·阿里',
      'From the proclamation of al-Husayn ibn Ali (1705): the Algerian siege repelled, the Ottoman envoy refused (1715), olive planting and building, '
      'until his deposition by his nephew Ali (1735).', '自侯赛因·本·阿里被拥立（1705年）起：击退阿尔及尔之围，拒纳奥斯曼所遣之人（1715年），植橄榄与'
      '营建，至为其侄阿里所废（1735年）止。'),
    P(1735, 1756, 'Ali Pasha and the civil war', '阿里帕夏与内战',
      'From Ali Pasha\'s seizure of the beylik (1735): the war with Husayn\'s sons (to 1740), Ali\'s rule, until the Algerian capture of Tunis '
      '(1756).', '自阿里帕夏夺取贝伊国（1735年）起：与侯赛因诸子之战（至1740年），阿里之统治，至阿尔及尔攻取突尼斯（1756年）止。'),
    P(1756, 1807, 'Under the tribute to Algiers', '向阿尔及尔纳贡',
      'From the Algerian capture of Tunis (1756): Muhammad and Ali II restored, tribute to Algiers, Hammuda Pasha\'s reign and the war with Venice, '
      'until the Tunisian victory over Algiers (1807).', '自阿尔及尔攻取突尼斯（1756年）起：穆罕默德与阿里二世复位，向阿尔及尔纳贡，哈穆达帕夏之统治与'
      '对威尼斯之战，至突尼斯战胜阿尔及尔（1807年）止。'),
    P(1807, 1861, 'From Hammuda to the reforms', '自哈穆达至改革',
      'From the Tunisian victory over Algiers (1807): the janissaries suppressed (1811), the flag (1831), Ahmad Bey\'s army and abolition of '
      'slavery, the end of tribute to the Porte (1845), the Fundamental Pact (1857), until the constitution (1861).', '自突尼斯战胜阿尔及尔（1807年）起：'
      '镇压近卫军（1811年），国旗（1831年），艾哈迈德贝伊之军队与废奴，停纳对奥斯曼之贡（1845年），《基本公约》（1857年），至宪法（1861年）止。'),
    P(1861, 1864, 'The constitution of 1861', '1861年宪法',
      'From the constitution of 1861: a constitutional monarchy with a Supreme Council, until the revolt of 1864 and the suspension of the '
      'constitution.', '自1861年宪法起：设最高议会之君主立宪制，至1864年起事与宪法中止止。', short=('a mandatory boundary (Ph2 a: a change of government type)', '强制分界（Ph2 a：政体变更）')),
    P(1864, 1881, 'Bankruptcy and the protectorate', '破产与保护国',
      'From the suspension of the constitution (1864): the International Financial Commission (1869), Khayr al-Din\'s ministry, until the Treaty of '
      'Bardo (1881).', '自宪法中止（1864年）起：国际财政委员会（1869年），海尔丁之内阁，至《巴尔杜条约》（1881年）止。')],
    source=SRCH, reason='re-phased (§1a)')
PHS[KAR] = d.rephase(KAR, [
    P(1711, 1745, 'Ahmed Karamanli', '艾哈迈德·卡拉曼利',
      'From the Karamanli coup (1711): Ahmed\'s corsair fleet, the Fezzan and Cyrenaica brought under tribute, until his death (1745).',
      '自卡拉曼利政变（1711年）起：艾哈迈德之海盗舰队，使费赞与昔兰尼加纳贡，至其卒（1745年）止。'),
    P(1745, 1793, 'Mehmed and Ali I', '穆罕默德与阿里一世',
      'From the death of Ahmed Karamanli (1745): Mehmed and Ali I, the plague of 1785, the war between Ali\'s sons (from 1790), until Ali Burghul\'s '
      'seizure of Tripoli (1793).', '自艾哈迈德·卡拉曼利卒（1745年）起：穆罕默德与阿里一世，1785年之瘟疫，阿里诸子之战（1790年起），至阿里·布尔古勒'
      '夺取的黎波里（1793年）止。'),
    P(1795, 1835, 'Yusuf Karamanli and the Barbary Wars', '优素福·卡拉曼利与巴巴里战争',
      'From the Karamanli recovery of Tripoli (1795): Yusuf\'s seizure of power, the First Barbary War (1801–1805), the Fezzan under direct rule (1811), '
      'the civil war after his abdication (1832), until the Ottoman reoccupation of Tripoli (1835).', '自卡拉曼利收复的黎波里（1795年）起：优素福夺权，'
      '第一次巴巴里战争（1801—1805年），费赞归于直辖（1811年），其退位后之内战（1832年），至奥斯曼重占的黎波里（1835年）止。')],
    source=SRCK, reason='re-phased (§1a)')
PHS[BAB] = d.rephase(BAB, [
    P(1510, 1559, 'Abdelaziz and the Kalâa', '阿卜杜勒阿齐兹与卡拉堡',
      'From the foundation of the sultanate at the Kalâa (1510): Abdelaziz\'s arms workshops and army, the alliance and wars with Algiers (1550–1553), '
      'until his death in the battle of the Kalâa (1559).', '自于卡拉堡建立苏丹国（1510年）起：阿卜杜勒阿齐兹之兵器工场与军队，与阿尔及尔之结盟与交战'
      '（1550—1553年），至其战死于卡拉堡之役（1559年）止。'),
    P(1559, 1620, 'Ahmed Amokrane and the south', '艾哈迈德·阿穆克兰与南方',
      'From the battle of the Kalâa (1559): Ahmed Amokrane\'s conquests to Biskra, Touggourt and the Ouled Naïl, the siege of Algiers (1598), Sidi '
      'Naceur, until Naceur\'s murder (1620).', '自卡拉堡之役（1559年）起：艾哈迈德·阿穆克兰征服比斯克拉、图古尔特与乌莱德纳伊勒，围阿尔及尔（1598年），'
      '西迪·纳塞尔，至纳塞尔被杀（1620年）止。'),
    P(1620, 1740, 'Sheikhs of the Medjana', '迈贾纳诸谢赫',
      'From the murder of Sidi Naceur (1620): Si Betka at Borj Medjana, the battle of Guidjel (1638), Bouzid\'s ouadia from Algiers, until the Algerian '
      'defeat of the Mokrani (1740).', '自西迪·纳塞尔被杀（1620年）起：西·贝特卡据迈贾纳堡，吉杰尔之役（1638年），布齐德向阿尔及尔收取通行费，至阿尔及尔'
      '败穆克拉尼（1740年）止。'),
    P(1740, 1783, 'El Hadj Bouzid', '哈吉·布齐德',
      'From the Algerian defeat of the Mokrani (1740): the Turkish fort at Bordj Bou Arreridj destroyed and independence recognised, until El Hadj '
      'Bouzid\'s death (1783).', '自阿尔及尔败穆克拉尼（1740年）起：毁博尔吉布阿雷里季之土耳其堡，独立获承认，至哈吉·布齐德卒（1783年）止。')],
    source=SRCB, reason='re-phased (§1a)')
PHS[MAS] = d.rephase(MAS, [
    P(1832, 1839, 'From the proclamation to Tafna', '自拥立至塔夫纳',
      'From the proclamation of Abdelkader (1832): Mascara and the Desmichels treaty (1834), the Macta (1835), the Treaty of Tafna (1837) and '
      'Tagdemt, until the resumption of the war with France (1839).', '自阿卜杜卡迪尔被拥立（1832年）起：马斯卡拉与德米谢尔条约（1834年），马克塔之役'
      '（1835年），塔夫纳条约（1837年）与塔格丹普特，至与法国重开战端（1839年）止。',
      short=('the years of the treaties, which historiography treats as the building of the emirate, apart from the war that destroyed it', '条约年代，史学视之为埃米尔国之建设期，与毁灭它之战争有别')),
    P(1839, 1843, 'The war of 1839–1843', '1839—1843年之战',
      'From the resumption of the war with France (1839): Bugeaud\'s columns, Tagdemt and Mascara (1841) and Tlemcen (1842) lost, until the capture '
      'of the Smala (1843).', '自与法国重开战端（1839年）起：比若之纵队，失塔格丹普特与马斯卡拉（1841年）及特莱姆森（1842年），至营帐被俘（1843年）止。',
      short=('a war that suspended the emirate\'s ordinary government (Ph3)', '中止埃米尔国常规统治之战争（Ph3）'))],
    source=SRCM, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=BY, alt=None, role='monarch', sp='', ep='', src=None):
    """rid None = add; e None = floruit row (end unknown). name/zh None = keep the legacy name. lst, ind, x: (en, zh) pairs."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    elif e == 'u':
        sp_, ep_, e_ = sp, 'unknown', ''
    else:
        sp_, ep_, e_ = sp, ep, str(e)
    s_ = '' if s == 'u' else str(s)
    if s == 'u':
        sp_ = 'unknown'
    f = dict(start=s_, end=e_, start_precision=sp_, end_precision=ep_, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh)
    if alt is not None:
        f.update(alt_name_en=alt[0], alt_name_zh=alt[1])
    if rid:
        r_ = RUL[rid]
        assert r_['polity_id'] == pid_, (rid, pid_)
        if name is not None:
            f.update(name_en=name, name_zh=zh)
        d.set_ruler(rid, source=src or SRC[pid_], title_id=title, role=role, **f)
        N_SET += 1
    else:
        f.setdefault('alt_name_en', ''); f.setdefault('alt_name_zh', '')
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
def zhd(t):
    """English list dates to Chinese: '17 June 1710' -> '1710年6月17日', 'July 1695' -> '1695年7月', 'March–' -> '3月—'."""
    t = re.sub(r'(\d{1,2}) (%s) (\d{4})' % '|'.join(MON), lambda m: f'{m[3]}年{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s) (\d{4})' % '|'.join(MON), lambda m: f'{m[2]}年{MON[m[1]]}月', t)
    t = re.sub(r'(\d{1,2}) (%s)' % '|'.join(MON), lambda m: f'{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s)' % '|'.join(MON), lambda m: f'{MON[m[1]]}月', t)
    t = re.sub(r'(\d{4})(?![\d年])', r'\1年', t)
    return t.replace('–', '—').replace(', then Ibrahim I ', '，其后易卜拉欣一世').replace(', then ', '，其后')
WS_ = lambda en, zh: (f'WorldStatesmen: {en}', f'WorldStatesmen：{zh}')
BW = lambda en, zh: (f'Bosworth: {en}', f'博斯沃思：{zh}')
XB = lambda en, zh: (f'independent: {en}', f'独立来源：{zh}')
NOI = ('no independent list found (probable at most)', '未见独立名单（至多为可能）')
SAME = ('the same', '同')

# --- the Regency of Algiers: 31 legacy rows checked against the enwiki list and WorldStatesmen
assert len(d.rulers(ALG)) == 31
ALGR = [  # rid, s, e, cert, list, WorldStatesmen, remark, title
    ('R023779', 1659, 1660, C, '1659–1660', '1659–1660', 'Chosen by the diwan after the janissary revolution; killed 1660', AG),
    ('R023780', 1660, 1661, C, '1660–1661', '1660–1661', '', AG),
    ('R023781', 1661, 1665, C, '1661–1665', '1661–1665', '', AG),
    ('R023782', 1665, 1671, C, '1665–1671', '1665–1671', 'Killed in the corsairs\' revolt after the English attack on the fleet (1671)', AG),
    ('R023783', 1671, 1682, DI, '1671–1682', '1671–1677', 'The first dey, raised by the corsairs', DY),
    ('R023784', 1682, 1683, DI, '1682–1683', '1677–July 1683', 'Removed under the peace imposed by the Ottomans after the French bombardments', DY),
    ('R023785', 1683, 1688, DI, '1683–1688', 'July 1683–1685, then Ibrahim I 1686–December 1688', 'Hüseyin Mezzomorto; ousted by a revolt (1688); WorldStatesmen\'s Ibrahim I (1686–1688) is in no other list read', DY),
    ('R023786', 1688, 1695, C, '1688–1695', 'December 1688–July 1695', 'Strangled by the janissaries', DY),
    ('R023787', 1695, 1698, C, '1695–1698', 'July 1695–December 1698', '', DY),
    ('R023788', 1699, 1700, PR, '1699–1700', 'December 1698–1700', 'Resigned after the defeat by Tunis', DY),
    ('R023789', 1700, 1705, C, '1700–1705', '1700–October 1705', 'Killed by his janissaries after the failed siege of Tunis', DY),
    ('R023790', 1705, 1707, PR, '1705–1707', 'October 1705–April 1706', '', DY),
    ('R023791', 1707, 1710, PR, '1707–1710', 'April 1706–March 1710', 'Took Oran from Spain (1708)', DY),
    ('R023792', 1710, 1710, C, '1710', 'March–17 June 1710', 'Killed after about five months', DY),
    ('R023793', 1710, 1718, C, '1710–1718', '17 June 1710–4 April 1718', 'Refused the pasha sent from Istanbul and received the title himself', DY),
    ('R023794', 1718, 1724, C, '1718–1724', '4 April 1718–18 May 1724', '', DY),
    ('R023795', 1724, 1732, PR, '1724–1732', '18 May 1724–1731', '', DY),
    ('R023796', 1732, 1745, PR, '1732–1745', '1731–November 1745', '', DY),
    ('R023797', 1745, 1748, C, '1745–1748', 'November 1745–February 1748', '', DY),
    ('R023798', 1748, 1754, C, '1748–1754', 'February 1748–11 December 1754', '', DY),
    ('R023799', 1754, 1766, C, '1754–1766', '11 December 1754–February 1766', '', DY),
    ('R023800', 1766, 1791, C, '1766–1791', 'February 1766–12 July 1791', 'Repulsed the Spanish landing (1775)', DY),
    ('R023801', 1791, 1798, C, '1791–1798', '12 July 1791–June 1798', 'Retook Oran (1792)', DY),
    ('R023802', 1798, 1805, C, '1798–1805', 'June 1798–1 July 1805', 'Killed by the janissaries', DY),
    ('R023803', 1805, 1808, C, '1805–1808', '1 July 1805–15 November 1808', '', DY),
    ('R023804', 1808, 1809, C, '1808–1809', '15 November 1808–February 1809', '', DY),
    ('R023805', 1809, 1815, C, '1809–1815', 'February 1809–March 1815', 'Assassinated', DY),
    ('R023806', 1815, 1815, C, '1815', 'March–11 April 1815', 'A full dey for about a month; assassinated', DY),
    ('R023807', 1815, 1817, C, '1815–1817', '11 April 1815–2 May 1817', 'Dey during the Second Barbary War and the bombardment of 1816', DY),
    ('R023808', 1817, 1818, C, '1817–1818', '2 May 1817–1 March 1818', 'Moved the government to the Casbah', DY),
    ('R023809', 1818, 1830, C, '1818–1830', '1 March 1818–5 July 1830', 'Capitulated to the French (5 July 1830)', DY)]
for rid, s, e, cert, le, we, xe, title in ALGR:
    zh_x = {'R023779': '1660年被杀', 'R023782': '英军攻击舰队后死于海盗之乱（1671年）', 'R023783': '首任德伊，由海盗首领拥立',
            'R023784': '法军炮击后依奥斯曼强加之和约被撤换', 'R023785': '侯赛因·梅佐莫尔托；1688年为起事所逐；WorldStatesmen之易卜拉欣一世（1686—1688年）不见于所读其他名单',
            'R023786': '为近卫军所缢', 'R023788': '败于突尼斯后辞职', 'R023789': '围突尼斯失败后为其近卫军所杀', 'R023791': '自西班牙取奥兰（1708年）',
            'R023792': '在位约五月后被杀', 'R023793': '拒纳伊斯坦布尔所派之帕夏而自受其衔', 'R023800': '击退西班牙登陆（1775年）', 'R023801': '收复奥兰（1792年）',
            'R023802': '为近卫军所杀', 'R023805': '遇刺', 'R023806': '在任约一月之正式德伊；遇刺', 'R023807': '第二次巴巴里战争与1816年炮击时之德伊',
            'R023808': '迁政府于卡斯巴', 'R023809': '向法军投降（1830年7月5日）'}.get(rid, '')
    alt = ('Hussein Dey', '侯赛因德伊') if rid == 'R023809' else (('Mezzomorto', '梅佐莫尔托') if rid == 'R023785' else None)
    R(ALG, rid, None, None, s, e, cert, (le, zhd(le)), WS_(we, zhd(we)), x=(xe, zh_x), title=title, alt=alt)

# --- the Regency of Tunis (new): five deys and six beys (enwiki "Deys of Tunis", "List of beys of Tunis"; WorldStatesmen)
for nm, zh, s, e, cert, le, lz, we, wz, xe, xz, title in [
        ('Ibrahim Roudesli', '易卜拉欣·鲁德斯利', 1591, 1593, DI, 'elected 1591, resigned 1593', '1591年当选，1593年辞职', 'Ibrahim Ruzili 1587–1591',
         '易卜拉欣·鲁齐利1587—1591年', 'A janissary from Rhodes, the first dey of the diwan', '来自罗得岛之近卫军，议会之首任德伊', DY),
        ('Moussa Dey', '穆萨德伊', 1593, 1593, PR, 'a few months in 1593', '1593年在任数月', 'Musa 1591–1593', '穆萨1591—1593年', '', '', DY),
        ('Uthman Dey', '奥斯曼德伊', 1593, 1610, C, '1593–1610', '1593—1610年', 'Kara Osman 1593–September 1610', '卡拉·奥斯曼1593—1610年9月',
         'Welcomed the Andalusian refugees and created the office of bey', '接纳安达卢斯难民并设贝伊一职', DY),
        ('Yusuf Dey', '优素福德伊', 1610, 1637, C, '1610–1637', '1610—1637年', '1610–1637', '1610—1637年', '', '', DY),
        ('Usta Murad', '乌斯塔·穆拉德', 1637, 1640, C, '1637–1640', '1637—1640年', '1637–June 1640', '1637—1640年6月',
         'A renegade corsair captain, founder of Porto Farina', '叛教之海盗船长，波尔图法里纳之建立者', DY),
        ('Hammuda Pasha Bey', '哈穆达帕夏贝伊', 1640, 1666, C, 'bey 1631–1666 (controlled the dey\'s election from 1640)', '1631—1666年为贝伊（1640年起操纵德伊之选举）',
         'bey 1631–1666', '1631—1666年为贝伊', 'The row starts with his control of the deylik; bey from 1631, named pasha by the Porte (1659)',
         '本行自其控制德伊职起；1631年起为贝伊，1659年受奥斯曼册封为帕夏', BY),
        ('Murad II Bey', '穆拉德二世贝伊', 1666, 1675, C, '1666–1675', '1666—1675年', '1666–1675', '1666—1675年', 'Crushed the janissary rising of 1673', '平1673年近卫军之乱', BY),
        ('Mohamed Bey El Mouradi', '穆罕默德贝伊·穆拉迪', 1675, 1696, C, '1675–14 October 1696', '1675—1696年10月14日', '1675–14 October 1696', '1675—1696年10月14日',
         'Contested by his brother Ali and his uncle Muhammad al-Hafsi; Muhammad bin Choukr held Tunis with Algerian support (November 1694–April 1695)',
         '遭其弟阿里与其叔穆罕默德·哈夫西之争夺；穆罕默德·本·舒克尔借阿尔及尔之助据突尼斯（1694年11月—1695年4月）', BY),
        ('Ramadan Bey', '拉马丹贝伊', 1696, 1699, C, '14 October 1696–16 March 1699', '1696年10月14日—1699年3月16日', '14 October 1696–March 1699', '1696年10月14日—1699年3月', '', '', BY),
        ('Murad III Bey', '穆拉德三世贝伊', 1699, 1702, C, '16 March 1699–9 June 1702', '1699年3月16日—1702年6月9日', '16 March 1699–9 June 1702', '1699年3月16日—1702年6月9日',
         'Killed by Ibrahim Sharif', '为易卜拉欣·谢里夫所杀', BY),
        ('Ibrahim Sharif', '易卜拉欣·谢里夫', 1702, 1705, C, '9 June 1702–15 July 1705', '1702年6月9日—1705年7月15日', '10 June 1702–15 July 1705', '1702年6月10日—1705年7月15日',
         'Agha of the janissaries; dey, bey and pasha; captured by the Algerians (1705)', '近卫军阿迦；兼德伊、贝伊与帕夏；为阿尔及尔人所俘（1705年）', BY)]:
    R(TUN, None, nm, zh, s, e, cert, (le, lz), WS_(we, wz), x=(xe, xz), title=title)

# --- the Husainid beys: 12 legacy rows checked (enwiki list, Bosworth no. 22, WorldStatesmen); the prime minister of 1861–1864 added
assert len(d.rulers(TNB)) == 12
for rid, s, e, le, lz, be, bz, xe, xz in [
        ('R016146', 1705, 1735, '15 July 1705–7 September 1735', '1705年7月15日—1735年9月7日', '1117/1705', '1117/1705年', 'Deposed by his nephew', '为其侄所废'),
        ('R016147', 1735, 1756, '7 September 1735–22 September 1756', '1735年9月7日—1756年9月22日', '1148/1735', '1148/1735年', 'Killed after the Algerian capture of Tunis', '阿尔及尔攻取突尼斯后被杀'),
        ('R016148', 1756, 1759, '22 September 1756–12 February 1759', '1756年9月22日—1759年2月12日', '1170/1756', '1170/1756年', 'Restored by the army of Algiers', '借阿尔及尔之军复位'),
        ('R016149', 1759, 1782, '12 February 1759–26 May 1782', '1759年2月12日—1782年5月26日', '1172/1759', '1172/1759年', '', ''),
        ('R016150', 1782, 1814, '26 May 1782–15 September 1814', '1782年5月26日—1814年9月15日', '1196/1782', '1196/1782年',
         'Co-ruler with his father from 1777 (WorldStatesmen); defeated Algiers (1807) and suppressed the janissaries (1811)', '1777年起与其父共治（WorldStatesmen）；败阿尔及尔（1807年），镇压近卫军（1811年）'),
        ('R016151', 1814, 1814, '15 September–20 December 1814', '1814年9月15日—12月20日', '1229/1814', '1229/1814年', 'Murdered', '被杀'),
        ('R016152', 1814, 1824, '20 December 1814–28 March 1824', '1814年12月20日—1824年3月28日', '1229/1814', '1229/1814年', '', ''),
        ('R016153', 1824, 1835, '28 March 1824–20 May 1835', '1824年3月28日—1835年5月20日', '1239/1824', '1239/1824年', 'Adopted the flag (1831)', '采用国旗（1831年）'),
        ('R016154', 1835, 1837, '20 May 1835–10 October 1837', '1835年5月20日—1837年10月10日', '1251/1835', '1251/1835年', '', ''),
        ('R016155', 1837, 1855, '10 October 1837–30 May 1855', '1837年10月10日—1855年5月30日', '1253/1837', '1253/1837年', 'Abolished slavery (1846) and ended the tribute to the Porte (1845)', '废奴（1846年），停纳对奥斯曼之贡（1845年）'),
        ('R016156', 1855, 1859, '30 May 1855–22 September 1859', '1855年5月30日—1859年9月22日', '1271/1855', '1271/1855年', 'Granted the Fundamental Pact (1857)', '颁布《基本公约》（1857年）'),
        ('R016157', 1859, 1881, '22 September 1859–27 October 1882', '1859年9月22日—1882年10月27日', '1276/1859', '1276/1859年',
         'Granted the constitution (1861); signed the Treaty of Bardo; the row ends with the polity (1881), his reign under the protectorate to 1882', '颁布宪法（1861年）；签订《巴尔杜条约》；本行随政权止于1881年，其在保护国下在位至1882年')]:
    R(TNB, rid, None, None, s, e, C, (le, lz), BW(be, bz), x=(xe, xz), title=BY)
R(TNB, None, 'Mustapha Khaznadar', '穆斯塔法·哈兹纳达尔', 1861, 1864, C, ('prime minister 1855–1873 (the constitutional years 1861–1864)', '1855—1873年任首相（立宪年代1861—1864年）'),
  XB('WorldStatesmen, prime ministers of Tunisia', 'WorldStatesmen，突尼斯首相'), x=('Head of government under the constitution of 1861 (A.3); the row covers the constitutional years', '1861年宪法下之政府首脑（A.3）；本行涵盖立宪年代'),
  title=PM, role='head_of_government', src=SRCT)

# --- the Karamanli: 6 legacy rows checked (enwiki "Karamanli dynasty", Bosworth no. 23, WorldStatesmen)
assert len(d.rulers(KAR)) == 6
for rid, s, e, cert, le, lz, be, bz, xe, xz in [
        ('R023810', 1711, 1745, C, '29 July 1711–4 November 1745', '1711年7月29日—1745年11月4日', '1123/1711', '1123/1711年', 'Recognised as pasha by the Porte', '获奥斯曼承认为帕夏'),
        ('R023811', 1745, 1754, C, '4 November 1745–24 July 1754', '1745年11月4日—1754年7月24日', '1157/1745', '1157/1745年', '', ''),
        ('R023812', 1754, 1793, C, '24 July 1754–30 July 1793', '1754年7月24日—1793年7月30日', '1167/1754', '1167/1754年', 'Deposed by Ali Burghul', '为阿里·布尔古勒所废'),
        ('R023813', 1795, 1795, DI, '20 January–11 June 1795', '1795年1月20日—6月11日', '1209/1795 (WorldStatesmen: November 1794–24 January 1796)', '1209/1795年（WorldStatesmen：1794年11月—1796年1月24日）',
         'Deposed by his brother Yusuf', '为其弟优素福所废'),
        ('R023814', 1795, 1832, DI, '11 June 1795–20 August 1832', '1795年6月11日—1832年8月20日', '1210/1796 (WorldStatesmen: 24 January 1796–5 August 1832)', '1210/1796年（WorldStatesmen：1796年1月24日—1832年8月5日）',
         'Abdicated in favour of his son', '让位于其子'),
        ('R023815', 1832, 1835, C, '20 August 1832–26 May 1835', '1832年8月20日—1835年5月26日', '1248–51/1832–5', '1248—51/1832—5年', 'Deposed by the Ottoman expedition; his cousin Mehmed in rebellion', '为奥斯曼远征军所废；其堂兄弟穆罕默德叛乱')]:
    R(KAR, rid, None, None, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=PA)

# --- Beni Abbas: 6 legacy rows checked; Ahmed Mokrani (French khalifa 1838–1839) deleted with the span cut at 1783 (D5 a)
assert len(d.rulers(BAB)) == 7
d.delete_ruler('R014974', reason='outside the span cut at 1783 (S293 D5 a); the French khalifa of the Medjana is recorded with the later sheikhs', source=SRCB)
N_DEL += 1
for rid, s, e, cert, le, lz, xe, xz, title, sp in [
        ('R014968', 1510, 1559, C, 'sultan 1510–1559 (grandson of Abderrahmane)', '1510—1559年为苏丹（阿卜杜拉赫曼之孙）', 'Killed in the second battle of the Kalâa (1559)', '战死于第二次卡拉堡之役（1559年）', SU, ''),
        ('R014969', 1559, 1600, DI, '1559–1600 in the kingdom article (1559–1596 in his own)', '王国条作1559—1600年（本人条作1559—1596年）', 'The first to bear the title amokrane; killed fighting the pasha of Algiers', '首位称“阿穆克兰”者；与阿尔及尔帕夏作战时阵亡', SU, ''),
        ('R014970', 1600, 1620, PR, '1600 to his murder in 1620', '1600年至1620年被杀', '', '', SU, ''),
        ('R014971', 1620, 1680, DI, 'regained his father\'s rank after 1620 (undated); died 1680', '1620年后（年份不详）复其父之位；1680年卒', 'Took the title of sheikh of the Medjana; the row starts at his father\'s death', '称迈贾纳谢赫；本行自其父之死起', SH, ''),
        ('R014972', 1680, 1734, PR, '1680–1734/35', '1680—1734/35年', 'Imposed the ouadia on Algiers', '向阿尔及尔征收通行费', SH, ''),
        ('R014973', 1734, 1783, PR, '1734–1783', '1734—1783年', '', '', SH, '')]:
    R(BAB, rid, None, None, s, e, cert, (le, lz), NOI, x=(xe, xz), title=title, sp=sp)

# --- Kuku (new): five rows (enwiki "Kingdom of Kuku", "Ahmed ou el Kadhi"; HCA and Béjaïa extracts)
for nm, zh, s, e, cert, le, lz, xe, xz, sp, ep in [
        ('Ahmed ou el Kadhi', '艾哈迈德·乌·卡迪', 1515, 1527, PR, 'c. 1515–1527 (Algiers 1520–1525/27)', '约1515—1527年（阿尔及尔1520—1525/27年）',
         'Killed after a battle with the Ait Abbas; WorldStatesmen has him at Algiers 1520–1525', '与艾特阿巴斯交战后被杀；WorldStatesmen作其据阿尔及尔1520—1525年', CI, ''),
        ('Si Amar ou el Kadhi', '西·阿马尔·乌·卡迪', 1546, 1618, PR, 'succeeded his father 1546, murdered 1618', '1546年继其父，1618年被杀',
         'Wrote to Philip II (16 June 1598); the ruler of 1527–1546 is not named in the sources read', '致书腓力二世（1598年6月16日）；1527—1546年之统治者所读资料未载', '', ''),
        ('Mohamed ou el Kadhi', '穆罕默德·乌·卡迪', 1618, None, DI, 'killed his brother and seized power (1618)', '杀其兄而夺权（1618年）',
         'A usurper of the same house, later overthrown by his nephew', '同一家族之篡位者，后为其侄所推翻', '', ''),
        ('Si Ahmed Atounsi Boukhtouche', '西·艾哈迈德·图恩西·布赫图什', 'u', 1696, PR, 'returned as a youth with troops from Tunis, reigned until his death (1696)', '少年时借突尼斯之兵归来，在位至其卒（1696年）',
         'Son of Si Amar; the start of his reign is not dated', '西·阿马尔之子；其即位年份不详', '', ''),
        ('Si Ali Boukhtouche', '西·阿里·布赫图什', 1696, 1730, PR, '1696–1730', '1696—1730年', 'Defeated by Ali Khodja\'s columns (1720s)', '为阿里·霍贾之纵队所败（1720年代）', '', CI)]:
    R(KUK, None, nm, zh, s, e, cert, (le, lz), XB('HCA colloquium and Université de Béjaïa (no dated list)', 'HCA研讨会与贝贾亚大学（无纪年名单）'), x=(xe, xz), title=SU, sp=sp, ep=ep)

# --- Tuggurt (new): 18 rows (enwiki list; WorldStatesmen)
for nm, zh, s, e, cert, le, we, sp, title in [
        ('Sulayman ibn Djellab', '苏莱曼·伊本·杰拉卜', 1414, 1431, PR, 'Sulayman I, 1414–1431 (infobox)', 'founding 1414 (no reign dates)', CI, SU),
        ('Ahmad', '艾哈迈德', 1729, None, PR, 'Ahmad II, from 1729', 'Ahmad III, 1729', 'floruit', SU),
        ('Umar bin Bu-Kumetin', '欧麦尔·本·布库梅廷', 1756, 1759, PR, '175?–1759', '1756–1759', '', SU),
        ('Muhammad II', '穆罕默德二世', 1759, 1765, PR, '1759–1765', SAME[0], '', SU),
        ('Umar II bin Muhammad', '欧麦尔二世·本·穆罕默德', 1765, 1766, PR, '1765–1766', SAME[0], '', SU),
        ('Ahmad VI', '艾哈迈德六世', 1766, 1778, PR, '1766–1778', SAME[0], '', SU),
        ('Abd al-Qadir II', '阿卜杜勒-卡迪尔二世', 1778, 1782, PR, '1778–1782', SAME[0], '', SU),
        ('Farhat II', '法尔哈特二世', 1782, 1792, PR, '1782–1792', SAME[0], '', SU),
        ('Ibrahim II', '易卜拉欣二世', 1792, 1804, PR, '1792–1804', SAME[0], '', SU),
        ('al-Khazan', '哈赞', 1804, 1804, PR, '1804', SAME[0], '', SU),
        ('Muhammad III', '穆罕默德三世', 1804, 1822, PR, '1804–1822', SAME[0], '', SU),
        ('Amar II', '阿马尔二世', 1822, 1830, PR, '1822–1830', SAME[0], '', SU),
        ('Ibrahim III', '易卜拉欣三世', 1830, 1831, PR, '1830–1831', SAME[0], '', SU),
        ('Ali IV bin al-Kabir', '阿里四世·本·卡比尔', 1831, 1833, PR, '1831–1833', SAME[0], '', SU),
        ('Aisha', '阿伊莎', 1833, 1840, PR, 'Aisha (Aichouch), 1833–1840', SAME[0], '', SNA),
        ('Abd ar-Rahman', '阿卜杜勒-拉赫曼', 1840, 1852, PR, '1840–1852', SAME[0], '', SU),
        ('Abd al-Qadir III', '阿卜杜勒-卡迪尔三世', 1852, 1852, PR, '1852', '1852–1853', '', SU),
        ('Sulayman IV', '苏莱曼四世', 1852, 1854, PR, '1852–1854', '1853–1854', '', SU)]:
    wz = '同' if we == SAME[0] else we.replace('–', '—').replace('founding 1414 (no reign dates)', '1414年建国（无在位年代）')
    lz = le.replace('–', '—').replace(' (infobox)', '（信息框）').replace('Aisha (Aichouch), ', '阿伊莎（艾舒什），')
    lz = re.sub(r'(\d{3}[\d?])(?![\d年])', r'\1年', lz).replace('Ahmad II, from 1729年', '艾哈迈德二世，自1729年').replace('Sulayman I, ', '苏莱曼一世，')
    wz = re.sub(r'(\d{3}[\d?])(?![\d年])', r'\1年', wz).replace('Ahmad III, 1729年', '艾哈迈德三世，1729年')
    xe, xz = ('The founder; the date is traditional', '建国者；年代出自传统') if s == 1414 else (('The only female ruler of the house', '该家族唯一之女性统治者') if title == SNA else
              (('Fled before the French (1854)', '于法军到来前出走（1854年）') if nm == 'Sulayman IV' else ('', '')))
    R(TUG, None, nm, zh, s, e, cert, (le, lz), WS_(we, wz), x=(xe, xz), title=title, sp=sp)

# --- the Kel Ahaggar (new): six rows (WorldStatesmen; enwiki articles and the mirrored "List of rulers of Kel Ahaggar")
for nm, zh, s, e, le, lz, sp, xe, xz in [
        ('Yunus ag Sidi', '尤努斯·阿格·西迪', 'u', 1790, '17?? to 1790 (one mirror: 1750–1790)', '17??年至1790年（一镜像作1750—1790年）', '', 'Earlier amenokals (Salah, Muhammad al-Khir, Sidi) are undated', '更早之阿梅诺卡尔（萨拉赫、穆罕默德·海尔、西迪）无纪年'),
        ('Ag Mama ag Sidi', '阿格·马马·阿格·西迪', 1790, 1830, '1790–1830', '1790—1830年', '', '', ''),
        ('Al-Hajj Ahmad', '哈吉·艾哈迈德', 1830, 1877, '1830–1877', '1830—1877年', '', '', ''),
        ('Ahitaghel ag Mokhammed Biska', '阿伊塔格勒·阿格·穆罕默德·比斯卡', 1877, 1900, '1877–1900 (Aytarel ag Muhammad Biskra)', '1877—1900年（艾塔雷勒·阿格·穆罕默德·比斯克拉）', '', 'Amenokal at the Flatters massacre (1881)', '弗拉泰尔考察团遇害时之阿梅诺卡尔（1881年）'),
        ('Attisi ag Amellal', '阿蒂西·阿格·阿迈拉勒', 1900, 1903, '1900–1903 (continuing under French suzerainty to 1905)', '1900—1903年（法国宗主下续任至1905年）', '', 'Jointly with Mokhammed ag Urzig (WorldStatesmen); the row ends with the polity', '与穆罕默德·阿格·乌尔齐格共治（WorldStatesmen）；本行随政权终'),
        ('Mokhammed ag Urzig', '穆罕默德·阿格·乌尔齐格', 1900, 1903, 'not in the enwiki list', '英文维基名单未列', '', 'Joint amenokal in WorldStatesmen only', '仅WorldStatesmen作共治阿梅诺卡尔')]:
    R(AHG, None, nm, zh, s, e, PR, (le, lz), WS_('Kel Ahaggar amenokals (the same dates)', '凯尔阿哈加尔诸阿梅诺卡尔（年代同）'), x=(xe, xz), title=AM, sp=sp)

# --- Abdelkader (checked) and Ahmed Bey (new)
assert len(d.rulers(MAS)) == 1
R(MAS, 'R017658', None, None, 1832, 1843, C, ('emir 1832–1847 (infobox)', '1832—1847年为埃米尔（信息框）'), WS_('Emir of Mascara 22 November 1832–December 1843, in exile to 23 December 1847', '1832年11月22日—1843年12月为马斯卡拉埃米尔，流亡至1847年12月23日'),
  x=('Amir al-mu\'minin; the row ends with the span (S293 D4 a)', '信士之长官；本行随时段终（S293 D4 a）'), title=EM, alt=('Abd al-Qadir al-Jaza\'iri', '阿卜杜·卡迪尔·贾扎伊里'))
R(CON, None, 'Ahmed Bey', '艾哈迈德贝伊', 1830, 1837, C, ('bey of Constantine 1826–1837, "dey" 1831–1848 (infobox)', '1826—1837年为君士坦丁贝伊，1831—1848年称“德伊”（信息框）'),
  WS_('1826–15 December 1837 (in opposition to 10 September 1842)', '1826年—1837年12月15日（反抗至1842年9月10日）'),
  x=('Bey from 1826; the row starts with the fall of Algiers; styled pasha of Algiers (1833)', '1826年起为贝伊；本行自阿尔及尔陷落起；自称阿尔及尔帕夏（1833年）'), title=BY,
  alt=('Hadj Ahmed Bey', '哈吉·艾哈迈德贝伊'))

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
FRK, FR3, FR2, NLD = 'P00339', 'P01033', 'P01008', 'P00950'
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AR = ('Arabic, the language of religion, law and the chancery', '阿拉伯语，宗教、法律与文书之语言')
OT = ('Ottoman Turkish, the language of the janissary government', '奥斯曼土耳其语，近卫军政府之语言')
BE_ = ('Berber (Kabyle, Shawiya and the Saharan varieties)', '柏柏尔语（卡拜尔语、沙维亚语与撒哈拉诸方言）')
SUN = ('Sunni Islam (Maliki, with the Hanafi school of the Turkish elite)', '逊尼派伊斯兰教（马利基派，土耳其精英奉哈乃斐派）')
MAL = ('Maliki Sunni Islam', '马利基派逊尼派伊斯兰教')
ATT = []
def LANGREL(pid_, s, e, arabic=True, turkish=None, berber=False, rel=SUN):
    if turkish == 'official':
        ATT.append((pid_, 'language', 'lang.ottoman_turkish', 'official', s, e, OT[0], OT[1], C))
    if arabic:
        ATT.append((pid_, 'language', 'lang.classical_arabic', 'official', s, e, AR[0], AR[1], C))
    if turkish == 'major':
        ATT.append((pid_, 'language', 'lang.ottoman_turkish', 'major', s, e, OT[0] + ' (the court and the army)', OT[1] + '（宫廷与军队）', PR))
    if berber:
        ATT.append((pid_, 'language', 'lang.berber', 'major', s, e, BE_[0], BE_[1], PR))
    ATT.append((pid_, 'religion', 'rel.sunni_islam', 'official', s, e, rel[0], rel[1], C))
GOV = lambda pid_, s, e, g, en, zh, cert=C: ATT.append((pid_, 'government_type', g, '', s, e, en, zh, cert))
ETH = lambda pid_, s, e, v, en, zh, cert=PR: ATT.append((pid_, 'ethnic_group', v, 'ruling', s, e, en, zh, cert))
GOV(ALG, 1659, 1830, 'gov.mon.elective', 'An agha, from 1671 a dey, chosen for life by the janissary diwan', '近卫军议会终身推选之阿迦，1671年起为德伊')
LANGREL(ALG, 1659, 1830, turkish='official', berber=True)
ETH(ALG, 1659, 1830, 'eth.turkish', 'The Turkish janissary corps (ojaq) and the corsair captains', '土耳其近卫军团与海盗船长', C)
GOV(TUN, 1591, 1640, 'gov.mon.elective', 'A dey chosen by the janissary diwan', '近卫军议会推选之德伊')
GOV(TUN, 1640, 1705, 'gov.mon.absolute', 'Hereditary Muradid beys controlling the dey\'s office; Ibrahim Sharif dey, bey and pasha 1702–1705', '操纵德伊职之世袭穆拉德贝伊；1702—1705年易卜拉欣·谢里夫兼德伊、贝伊与帕夏')
LANGREL(TUN, 1591, 1705, turkish='official')
ETH(TUN, 1591, 1705, 'eth.turkish', 'The Turkish janissaries and the Muradid beys (of Corsican origin)', '土耳其近卫军与穆拉德贝伊（科西嘉出身）')
GOV(TNB, 1705, 1861, 'gov.mon.absolute', 'Hereditary Husainid beys', '世袭侯赛因贝伊')
GOV(TNB, 1861, 1864, 'gov.mon.constitutional', 'The constitution of 1861: the bey with a Supreme Council and responsible ministers', '1861年宪法：贝伊与最高议会及负责之大臣')
GOV(TNB, 1864, 1881, 'gov.mon.absolute', 'Hereditary Husainid beys after the suspension of the constitution', '宪法中止后之世袭侯赛因贝伊')
LANGREL(TNB, 1705, 1881, turkish='major')
ETH(TNB, 1705, 1881, 'eth.turkish', 'The Husainid house, of Turkish (Cretan) origin, with a Turkish and mamluk elite', '侯赛因家族，土耳其（克里特）出身，统治精英为土耳其人与马穆鲁克')
for s, e in ((1711, 1793), (1795, 1835)):
    GOV(KAR, s, e, 'gov.mon.absolute', 'Hereditary Karamanli pashas', '世袭卡拉曼利帕夏')
    LANGREL(KAR, s, e, turkish='major', berber=True)
    ETH(KAR, s, e, 'eth.turkish', 'The Karamanli, a Kouloughli house of Turkish descent', '卡拉曼利，土耳其后裔之库卢格利家族')
GOV(BAB, 1510, 1783, 'gov.mon', 'Hereditary sultans, then sheikhs of the Medjana, ruling through the tribal assemblies', '世袭苏丹，后为迈贾纳谢赫，经部落议会统治', PR)
LANGREL(BAB, 1510, 1783, berber=True, rel=MAL)
ETH(BAB, 1510, 1783, 'eth.berber', 'The Mokrani (Ait Mokran), a Kabyle house', '穆克拉尼（艾特穆克兰），卡比利亚家族', C)
GOV(KUK, 1515, 1730, 'gov.mon', 'Hereditary sultans of a maraboutic house over the Zwawa village assemblies', '马拉布特家族之世袭苏丹统领祖瓦瓦村社议会', PR)
LANGREL(KUK, 1515, 1730, berber=True, rel=MAL)
ETH(KUK, 1515, 1730, 'eth.berber', 'The Ath l-Qadi of the Ait Ghobri, a Kabyle house', '艾特古布里之卡迪家族，卡比利亚家族', C)
GOV(TUG, 1414, 1854, 'gov.mon.absolute', 'Hereditary sultans of the Banu Djellab', '杰拉卜家族之世袭苏丹', PR)
LANGREL(TUG, 1414, 1854, berber=True, rel=MAL)
ETH(TUG, 1414, 1854, 'eth.berber', 'The Banu Djellab, a Berber house claiming Marinid descent', '杰拉卜家族，自称马林王朝后裔之柏柏尔家族')
GOV(AHG, 1750, 1903, 'gov.confed.tribal', 'An amenokal chosen from the Kel Ghela with a council of tribal elders', '自凯尔盖拉部推选之阿梅诺卡尔与部落长老议会')
ATT.append((AHG, 'language', 'lang.tuareg', 'predominant', 1750, 1903, 'Tamahaq (Tuareg)', '塔马哈克语（图阿雷格语）', C))
ATT.append((AHG, 'religion', 'rel.sunni_islam', 'predominant', 1750, 1903, MAL[0], MAL[1], C))
ETH(AHG, 1750, 1903, 'eth.tuareg', 'The Kel Ghela and the noble tribes of the Kel Ahaggar', '凯尔盖拉部与凯尔阿哈加尔之贵族诸部', C)
GOV(MAS, 1832, 1843, 'gov.theocracy', 'Abdelkader as commander of the faithful, with a council of ministers and a majlis of ulama', '阿卜杜卡迪尔为信士之长官，设大臣会议与乌莱玛议会', PR)
LANGREL(MAS, 1832, 1843, rel=MAL)
ETH(MAS, 1832, 1843, 'eth.arab', 'The Hashim of the Ghriss, a sharifian family', '盖里斯之哈希姆部，谢里夫家族', C)
GOV(CON, 1830, 1837, 'gov.mon.absolute', 'The bey ruling alone after the fall of the dey', '德伊倒台后独自统治之贝伊')
LANGREL(CON, 1830, 1837, berber=True)
ETH(CON, 1830, 1837, 'eth.turkish', 'Ahmed Bey, a Kouloughli, and the Turkish officers of the beylik', '库卢格利人艾哈迈德贝伊与贝伊辖区之土耳其军官')
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(ALG, 'place.algiers', 1659, 1830, 'Algiers', '阿尔及尔', C),
       (TUN, 'place.tunis', 1591, 1705, 'Tunis (the Kasbah of the deys, the Bardo of the beys)', '突尼斯（德伊之卡斯巴，贝伊之巴尔杜）', C),
       (TNB, 'place.tunis', 1705, 1881, 'Tunis, with the beys\' Bardo palace', '突尼斯，及贝伊之巴尔杜宫', C),
       (KAR, 'place.tripoli_libya', 1711, 1793, 'Tripoli', '的黎波里', C), (KAR, 'place.tripoli_libya', 1795, 1835, 'Tripoli', '的黎波里', C),
       (BAB, 'place.kalaa_of_ait_abbas', 1510, 1620, 'The Kalâa of the Ait Abbas', '艾特阿巴斯堡', C),
       (BAB, 'place.medjana', 1620, 1783, 'Borj Medjana (Si Betka would not return to the Kalâa)', '迈贾纳堡（西·贝特卡不返卡拉堡）', PR),
       (KUK, 'place.kuku', 1515, 1730, 'Kuku (Aourir at the start and under the Boukhtouche)', '库库（初期与布赫图什时期为奥里尔）', PR),
       (TUG, 'place.touggourt', 1414, 1854, 'Touggourt', '图古尔特', C),
       (MAS, 'place.mascara', 1832, 1835, 'Mascara, burned by the French (1835)', '马斯卡拉，1835年为法军所焚', C),
       (MAS, 'place.tagdemt', 1835, 1841, 'Tagdemt, taken by the French (1841); the mobile Smala afterwards', '塔格丹普特，1841年为法军所取；此后为流动营帐', C),
       (CON, 'place.cirta', 1830, 1837, 'Constantine', '君士坦丁', C)]
for pid_, pl, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ALG, 'alternative', 'Deylik of Algiers', '阿尔及尔德伊国', 1671, 1830, 'After the deys (enwiki list)', '因德伊而名（英文维基名单）'),
        (TUN, 'historiographic', 'Ottoman Tunisia', '奥斯曼突尼斯', 1591, 1705, 'The enwiki title', '英文维基标题'),
        (TUN, 'alternative', 'Eyalet of Tunis', '突尼斯省', 1591, 1705, 'The Ottoman province', '奥斯曼行省'),
        (TUN, 'historiographic', 'Muradid Tunisia', '穆拉德王朝突尼斯', 1640, 1702, 'After the Muradid beys', '因穆拉德王朝贝伊而名'),
        (TNB, 'alternative', 'Kingdom of Tunis', '突尼斯王国', 1705, 1881, 'The beys\' own style (al-Mamlaka al-Tunisiyya) and the motto', '诸贝伊之自称（突尼斯王国）与箴言'),
        (KAR, 'alternative', 'Regency of Tripoli', '的黎波里摄政国', 1711, 1793, 'The European usage', '欧洲之称'),
        (KAR, 'alternative', 'Regency of Tripoli', '的黎波里摄政国', 1795, 1835, 'The European usage', '欧洲之称'),
        (BAB, 'alternative', 'Kingdom of Ait Abbas', '艾特阿巴斯王国', 1510, 1783, 'The Kabyle form; "reino de Labes" in Spanish sources', '卡比利亚语形式；西班牙史料作“拉贝斯王国”'),
        (KUK, 'alternative', 'Kingdom of Koukou', '库库王国', 1515, 1730, 'French spelling; "reyes de Couco" in Spanish sources', '法语拼法；西班牙史料作“库科诸王”'),
        (TUG, 'historiographic', 'Banu Djellab', '杰拉卜家族', 1414, 1854, 'The ruling house', '统治家族'),
        (AHG, 'alternative', 'Ahaggar Tuareg confederation', '阿哈加尔图阿雷格联盟', 1750, 1903, 'Descriptive', '描述性名称'),
        (MAS, 'historiographic', 'Emirate of Abdelkader', '阿卜杜卡迪尔埃米尔国', 1832, 1843, 'The enwiki title', '英文维基标题'),
        (CON, 'alternative', 'Beylik of the East', '东部贝伊国', 1830, 1837, 'The official designation of the beylik', '贝伊辖区之正式称谓')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
NP = ('no census exists; modern estimates (S293)', '无户口数据；据今人估计（S293）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
G = lambda name, frm, to, a, y: (a, y, 'gis', CLIO, PR, *cg(f'{name}" {frm} to {to}', f'{name}”{frm}—{to}年'))
EA = lambda pid, a, y, en, zh: (a, y, 'estimate', SRC[pid], DI, en, zh)
EST = lambda p, y, en='', zh='': (p, y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
NOC = ('; no Cliopatria layer', '；Cliopatria无图层')
MEAS = {}
MEAS[ALG] = [(*EA(ALG, 205, 1665, 'northern Algeria from Tlemcen to Constantine; Cliopatria draws the Ottoman Empire here before 1706', '自特莱姆森至君士坦丁之阿尔及利亚北部；Cliopatria于1706年前在此绘奥斯曼帝国'), *EST(2.0, 1665)),
             (*EA(ALG, 207, 1690, 'as before, with the Tell and the high plains', '同前，含泰勒与高原'), *EST(2.1, 1690)),
             (*G('Regency of Algiers', 1709, 1791, 210.9, 1750), *EST(2.3, 1750)),
             (*G('Regency of Algiers', 1792, 1829, 212.0, 1810), *EST(2.6, 1810, '; the infobox has 2.5–3 million for 1830', '；信息框作1830年2.5—3百万'))]
MEAS[TUN] = [(*EA(TUN, 85, 1615, 'the Regency from Tabarka to Djerba; Cliopatria draws the Ottoman Empire', '自塔巴尔卡至杰尔巴之摄政国；Cliopatria绘奥斯曼帝国'), *EST(0.9, 1615)),
             (*EA(TUN, 86, 1660, 'as before', '同前'), *EST(1.0, 1660)),
             (*EA(TUN, 84, 1690, 'as before, with Algerian incursions', '同前，有阿尔及尔之侵入'), *EST(0.8, 1690, '; civil war and plague', '；内战与瘟疫')),
             (*EA(TUN, 83, 1704, 'as before', '同前'), *EST(0.85, 1704))]
MEAS[TNB] = [(*G('Beylik of Tunis', 1709, 1756, 79.5, 1720), *EST(0.9, 1720)),
             (*G('Beylik of Tunis', 1709, 1756, 79.5, 1745), *EST(0.85, 1745, '; civil war', '；内战')),
             (*G('Beylik of Tunis', 1762, 1793, 79.5, 1780), *EST(1.0, 1780)),
             (*G('Beylik of Tunis', 1796, 1829, 87.8, 1820), *EST(1.05, 1820, '; after the plague of 1818–1820', '；1818—1820年瘟疫之后')),
             (*G('Beylik of Tunis', 1859, 1869, 88.1, 1862), *EST(1.1, 1862)),
             (*G('Beylik of Tunis', 1870, 1879, 87.9, 1875), *EST(1.15, 1875))]
MEAS[KAR] = [(*G('Karamanli Dynasty', 1713, 1756, 85.5, 1730), *EST(0.5, 1730, '; Tripolitania, Cyrenaica and the Fezzan', '；的黎波里塔尼亚、昔兰尼加与费赞')),
             (*G('Karamanli Dynasty', 1762, 1793, 85.5, 1770), *EST(0.45, 1770, '; before the plague of 1785', '；1785年瘟疫之前')),
             (*G('Karamanli Dynasty', 1796, 1835, 76.3, 1810), *EST(0.55, 1810))]
MEAS[BAB] = [(*EA(BAB, 15, 1540, 'the Bibans, the Medjana and the Soummam valley' + NOC[0], '比班山、迈贾纳与苏马姆河谷' + NOC[1]), *EST(0.2, 1540, '; the Kalâa about 80,000 at its height', '；卡拉堡极盛时约8万')),
             (*EA(BAB, 25, 1580, 'with the Hodna and the oases to Biskra' + NOC[0], '兼霍德纳与至比斯克拉之绿洲' + NOC[1]), *EST(0.3, 1580)),
             (*EA(BAB, 14, 1680, 'the Medjana and the Bibans' + NOC[0], '迈贾纳与比班山' + NOC[1]), *EST(0.22, 1680)),
             (*EA(BAB, 12, 1760, 'as before' + NOC[0], '同前' + NOC[1]), *EST(0.18, 1760))]
MEAS[KUK] = [(*EA(KUK, 25, 1522, 'Greater Kabylia with Algiers and the Mitidja' + NOC[0], '大卡比利亚兼阿尔及尔与米蒂贾' + NOC[1]), *EST(0.3, 1522)),
             (*EA(KUK, 10, 1580, 'Greater Kabylia' + NOC[0], '大卡比利亚' + NOC[1]), *EST(0.25, 1580)),
             (*EA(KUK, 8, 1680, 'the upper Sebaou and the Djurdjura' + NOC[0], '塞巴乌河上游与朱尔朱拉山' + NOC[1]), *EST(0.2, 1680))]
MEAS[TUG] = [(*EA(TUG, 12, 1500, 'Touggourt and the Oued Righ oases' + NOC[0], '图古尔特与里尔河谷诸绿洲' + NOC[1]), *EST(0.04, 1500)),
             (*EA(TUG, 13, 1750, 'as before' + NOC[0], '同前' + NOC[1]), *EST(0.05, 1750)),
             (*EA(TUG, 11, 1840, 'as before' + NOC[0], '同前' + NOC[1]), *EST(0.045, 1840))]
MEAS[AHG] = [(*EA(AHG, 450, 1800, 'the Hoggar and its grazing range' + NOC[0], '霍加尔及其牧地' + NOC[1]), *EST(0.01, 1800, '; nobles, vassals and slaves', '；贵族、附庸与奴隶')),
             (*EA(AHG, 440, 1890, 'as before' + NOC[0], '同前' + NOC[1]), *EST(0.012, 1890))]
MEAS[MAS] = [(*EA(MAS, 250, 1838, 'the interior left to the emir by the Treaty of Tafna, about two-thirds of Algeria' + NOC[0], '塔夫纳条约留予埃米尔之内陆，约阿尔及利亚三分之二' + NOC[1]), *EST(1.5, 1838)),
             (*EA(MAS, 150, 1841, 'the interior still held during the war' + NOC[0], '战时仍据之内陆' + NOC[1]), *EST(1.0, 1841))]
MEAS[CON] = [(*EA(CON, 80, 1834, 'the eastern beylik without the French-held coast (Bône from 1832); Cliopatria draws the Regency', '除法军所据海岸（1832年起之波尼）外之东部贝伊辖区；Cliopatria绘摄政国'), *EST(1.0, 1834))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
d.link_event('E05743', TNB, 'affected', '', source=SRCH)   # Navarino: the Tunisian squadron lost (1827)
# Algiers
ev('Janissary revolution in Algiers', '阿尔及尔近卫军革命', 'evt.revolution', 1659, 1659, [(ALG, 'party', ST_), (OTT, 'affected', '')],
   'The janissary diwan stripped the pasha Ibrahim of his powers and gave the government to its own agha, leaving the Porte\'s pasha a ceremonial role.',
   '近卫军议会褫夺帕夏易卜拉欣之权，将政府交予其自选之阿迦，奥斯曼所派帕夏仅存礼仪性职位。', SRCA, certainty=C)
ev('Election of the first dey of Algiers', '阿尔及尔首任德伊当选', 'evt.succession', 1671, 1671, [(ALG, 'party', PH_)],
   'After an English squadron burned the corsair fleet and the corsairs killed Agha Ali, the rais chose Mohamed Trik as dey.',
   '英国舰队焚毁海盗船队、海盗首领杀阿迦阿里后，船长们推举穆罕默德·特里克为德伊。', SRCA, certainty=C)
ev('Franco-Algerian war (1681–1688)', '法国—阿尔及尔战争（1681—1688年）', 'evt.war', 1681, 1688, [(ALG, 'party', ''), (FRK, 'party', '')],
   'Louis XIV\'s fleets bombarded Algiers (1682, 1683, 1688); the deys Baba Hassan and Mezzomorto resisted until peace was made in 1689.',
   '路易十四之舰队炮击阿尔及尔（1682、1683、1688年）；德伊巴巴·哈桑与梅佐莫尔托抵抗至1689年议和。', SRCA, certainty=C)
ev('Maghrebi war (1699–1702)', '马格里布战争（1699—1702年）', 'evt.war', 1699, 1702, [(ALG, 'party', ''), (TUN, 'party', ''), (MOR, 'party', '')],
   'Algiers defeated the Tunisian army near Skikda and stopped Moulay Ismail\'s offensive on the Moulouya (1701).',
   '阿尔及尔于斯基克达附近败突尼斯军，并于穆卢耶河阻挡伊斯梅尔之攻势（1701年）。', SRCA)
ev('Deys\' assumption of the pasha\'s title', '德伊兼任帕夏', 'evt.reform', 1710, 1711, [(ALG, 'party', PH_), (OTT, 'affected', '')],
   'Baba Ali Chaouch refused to admit the pasha sent from Istanbul; the Porte thereafter named the elected dey pasha, ending the dual government.',
   '巴巴·阿里·乔乌什拒纳伊斯坦布尔所派之帕夏；此后奥斯曼册封当选德伊为帕夏，二元政府告终。', SRCA, certainty=C)
ev('Spanish expedition to Algiers (1775)', '西班牙远征阿尔及尔（1775年）', 'evt.invasion', 1775, 1775, [(ALG, 'party', ''), (SPN, 'party', '')],
   'O\'Reilly\'s Spanish army landed east of Algiers (July 1775) and was driven back to its ships with heavy losses.',
   '奥赖利之西班牙军于阿尔及尔以东登陆（1775年7月），伤亡惨重而被逐回船上。', SRCA, certainty=C)
ev('Recovery of Oran (1792)', '收复奥兰（1792年）', 'evt.siege', 1790, 1792, [(ALG, 'party', PH_), (SPN, 'affected', '')],
   'After the earthquake of 1790 and a siege by the bey of the West, Spain evacuated Oran and Mers el-Kébir (1792).',
   '1790年地震与西部贝伊之围攻后，西班牙撤出奥兰与凯比尔港（1792年）。', SRCA, certainty=C)
ev('Second Barbary War', '第二次巴巴里战争', 'evt.war', 1815, 1815, [(ALG, 'party', ''), (USA, 'party', '')],
   'Decatur\'s squadron captured Algerian ships and forced Omar Agha to a treaty ending the tribute paid by the United States (June 1815).',
   '迪凯特之舰队俘阿尔及尔船只，迫奥马尔·阿迦订约，终止美国所纳之贡（1815年6月）。', SRCA, certainty=C, wikidata='Q233505')
ev('Bombardment of Algiers (1816)', '炮击阿尔及尔（1816年）', 'evt.battle', 1816, 1816, [(ALG, 'affected', ''), (GBR, 'party', ''), (NLD, 'party', '')],
   'An Anglo-Dutch fleet under Lord Exmouth bombarded Algiers (27 August 1816) and freed the Christian slaves.',
   '埃克斯茅斯勋爵率英荷舰队炮击阿尔及尔（1816年8月27日），释放基督徒奴隶。', SRCA, certainty=C, wikidata='Q891806')
ev('Invasion of Algiers (1830)', '入侵阿尔及尔（1830年）', 'evt.invasion', 1830, 1830, [(ALG, 'affected', EN_), (FRB, 'party', ''), (CON, 'party', ST_)],
   'A French army landed at Sidi Ferruch, defeated the dey\'s forces at Staouéli and took Algiers; Hussein Dey capitulated (5 July 1830).',
   '法军于西迪费鲁什登陆，于斯塔乌埃利败德伊之军并取阿尔及尔；侯赛因德伊投降（1830年7月5日）。', SRCA, certainty=C, wikidata='Q3317226')
# Tunis
ev('Janissary revolt in Tunis (1591)', '突尼斯近卫军起事（1591年）', 'evt.revolt', 1591, 1591, [(TUN, 'party', ST_), (OTT, 'affected', '')],
   'The janissaries rose against their senior officers and the pasha and gave the government to a dey chosen by their diwan.',
   '近卫军起而反抗其高级军官与帕夏，将政府交予其议会所选之德伊。', SRCT, certainty=C)
ev('Hammuda Bey\'s control of the deylik', '哈穆达贝伊控制德伊职', 'evt.succession', 1640, 1640, [(TUN, 'party', PH_)],
   'On the death of Usta Murad Dey, Hammuda Bey secured the election of his own candidate and thereafter controlled the appointments to the deylik.',
   '乌斯塔·穆拉德德伊卒后，哈穆达贝伊使其所荐之人当选，此后控制德伊职之任命。', SRCT)
ev('Janissary rising against Murad II (1673)', '近卫军反穆拉德二世之起事（1673年）', 'evt.revolt', 1673, 1673, [(TUN, 'affected', '')],
   'The janissary deys rose against Murad II Bey; the bey\'s rural forces and the notables of Tunis defeated them.', '近卫军德伊起而反抗穆拉德二世贝伊；贝伊之乡村兵力与突尼斯显贵败之。', SRCT)
ev('Revolutions of Tunis', '突尼斯革命', 'evt.civil_war', 1675, 1702, [(TUN, 'party', PH_), (ALG, 'party', '')],
   'After Murad II\'s death his sons Mohamed and Ali and his brother Muhammad al-Hafsi fought for the beylik, with Algerian interventions, until Ibrahim Sharif\'s coup.',
   '穆拉德二世卒后，其子穆罕默德与阿里及其弟穆罕默德·哈夫西争夺贝伊职，阿尔及尔屡加干预，至易卜拉欣·谢里夫政变止。', SRCT, wikidata='Q3458428')
ev('Algerian invasion of Tunis (1694)', '阿尔及尔入侵突尼斯（1694年）', 'evt.invasion', 1694, 1695, [(TUN, 'affected', ''), (ALG, 'party', '')],
   'Dey Chabane placed Muhammad bin Choukr in Tunis (November 1694); Mohamed Bey defeated him near Kairouan and retook the city (April 1695).',
   '德伊沙班扶穆罕默德·本·舒克尔入突尼斯（1694年11月）；穆罕默德贝伊于凯鲁万附近败之并收复该城（1695年4月）。', SRCT, certainty=C)
ev('Ibrahim Sharif\'s coup', '易卜拉欣·谢里夫之政变', 'evt.coup', 1702, 1702, [(TUN, 'party', PH_)],
   'The agha of the janissaries killed Murad III Bey and the Muradid princes (9 June 1702) and was proclaimed dey and bey.', '近卫军阿迦杀穆拉德三世贝伊与穆拉德诸王子（1702年6月9日），被拥为德伊与贝伊。', SRCT, certainty=C)
ev('Accession of al-Husayn ibn Ali', '侯赛因·本·阿里即位', 'evt.succession', 1705, 1705, [(TUN, 'affected', EN_), (TNB, 'party', ST_), (ALG, 'party', '')],
   'The Algerians defeated and carried off Ibrahim Sharif; the army and notables proclaimed his officer al-Husayn ibn Ali bey (15 July 1705), who repelled the Algerian siege.',
   '阿尔及尔人败而掳走易卜拉欣·谢里夫；军队与显贵拥其部将侯赛因·本·阿里为贝伊（1705年7月15日），后者击退阿尔及尔之围。', SRCH, certainty=C)
# the Husainids
ev('Husainid civil war (1728–1740)', '侯赛因家族内战（1728—1740年）', 'evt.civil_war', 1728, 1740, [(TNB, 'party', '')],
   'Husayn\'s nephew Ali rose against him (1728), took Tunis with Algerian help (1735) and had Husayn killed (1740).', '侯赛因之侄阿里起而反之（1728年），借阿尔及尔之助取突尼斯（1735年），并杀侯赛因（1740年）。', SRCH)
ev('Algerian capture of Tunis (1756)', '阿尔及尔攻取突尼斯（1756年）', 'evt.siege', 1756, 1756, [(TNB, 'affected', PH_), (ALG, 'party', '')],
   'The bey of Constantine took Tunis for Husayn\'s sons Muhammad and Ali; Tunis paid tribute to Algiers thereafter.', '君士坦丁贝伊为侯赛因之子穆罕默德与阿里攻取突尼斯；此后突尼斯向阿尔及尔纳贡。', SRCH, certainty=C)
ev('Tunisian–Algerian war (1807)', '突尼斯—阿尔及尔战争（1807年）', 'evt.war', 1807, 1807, [(TNB, 'party', PH_), (ALG, 'party', '')],
   'Hammuda Pasha\'s army defeated the Algerians before Constantine and on the frontier, ending the tribute to Algiers.', '哈穆达帕夏之军于君士坦丁城下与边境败阿尔及尔军，终止对阿尔及尔之贡。', SRCH)
ev('Tunisian constitution of 1861', '突尼斯1861年宪法', 'evt.constitution', 1861, 1861, [(TNB, 'party', PH_)],
   'Muhammad III as-Sadiq put into force the first constitution of the Arab world, with a Supreme Council (26 April 1861).', '穆罕默德三世·萨迪克施行阿拉伯世界第一部宪法，设最高议会（1861年4月26日）。', SRCH, certainty=C, wikidata='Q12232059')
ev('Revolt of 1864 in Tunisia', '1864年突尼斯起事', 'evt.revolt', 1864, 1864, [(TNB, 'affected', PH_)],
   'The doubling of the poll tax (mejba) raised the tribes under Ali ben Ghedhahem; the bey suspended the constitution.', '人头税（梅杰巴）加倍激起阿里·本·盖达赫姆率诸部起事；贝伊中止宪法。', SRCH, certainty=C)
ev('International Financial Commission of Tunisia', '突尼斯国际财政委员会', 'evt.economic_crisis', 1869, 1869, [(TNB, 'affected', '')],
   'Bankrupt, the bey accepted a commission of France, Britain and Italy to manage the state\'s revenues and debt.', '财政破产之贝伊接受法、英、意三国委员会管理国家岁入与债务。', SRCH, certainty=C)
ev('Treaty of Bardo', '《巴尔杜条约》', 'evt.treaty', 1881, 1881, [(TNB, 'affected', EN_), (FR3, 'party', '')],
   'After a French invasion from Algeria, Muhammad III as-Sadiq signed a treaty placing Tunisia under French protection (12 May 1881).', '法军自阿尔及利亚入侵后，穆罕默德三世·萨迪克签约使突尼斯受法国保护（1881年5月12日）。', SRCH, certainty=C, wikidata='Q808027')
# the Karamanli
ev('1711 Karamanli coup', '1711年卡拉曼利政变', 'evt.coup', 1711, 1711, [(KAR, 'party', ST_), (OTT, 'affected', '')],
   'Ahmed Karamanli killed the Ottoman governor, seized Tripoli (29 July 1711) and was recognised by the Porte as pasha.', '艾哈迈德·卡拉曼利杀奥斯曼总督，夺取的黎波里（1711年7月29日），获奥斯曼承认为帕夏。', SRCK, certainty=C, wikidata='Q4552433')
ev('Karamanli succession war (1790–1793)', '卡拉曼利继承之战（1790—1793年）', 'evt.civil_war', 1790, 1793, [(KAR, 'party', '')],
   'Yusuf killed his brother Hasan (1790) and fought his brother Ahmed for the succession of their father Ali I.', '优素福杀其兄哈桑（1790年），与其兄艾哈迈德争其父阿里一世之位。', SRCK, certainty=C)
ev('Ali Burghul\'s seizure of Tripoli', '阿里·布尔古勒夺取的黎波里', 'evt.invasion', 1793, 1793, [(KAR, 'affected', EN_), (OTT, 'party', '')],
   'The Ottoman officer Ali Burghul landed with a fleet, deposed the Karamanli (30 July 1793) and governed Tripoli for the Porte.', '奥斯曼军官阿里·布尔古勒率舰队登陆，废卡拉曼利（1793年7月30日），为奥斯曼治的黎波里。', SRCK, certainty=C)
ev('Karamanli recovery of Tripoli (1795)', '卡拉曼利收复的黎波里（1795年）', 'evt.restoration', 1795, 1795, [(KAR, 'party', ST_), (TNB, 'party', '')],
   'Ali I\'s sons returned with an army from the bey of Tunis and expelled Ali Burghul (January 1795).', '阿里一世诸子率突尼斯贝伊之兵归来，逐阿里·布尔古勒（1795年1月）。', SRCK, certainty=C)
ev('First Barbary War', '第一次巴巴里战争', 'evt.war', 1801, 1805, [(KAR, 'party', ''), (USA, 'party', '')],
   'Yusuf Karamanli declared war on the United States over tribute; after the blockade, the loss of the Philadelphia and the march on Derna, peace was made (June 1805).',
   '优素福·卡拉曼利因贡金对美国宣战；经封锁、费城号之失与进军德尔纳，于1805年6月议和。', SRCK, certainty=C, wikidata='Q468293')
ev('Ottoman reoccupation of Tripoli (1835)', '奥斯曼重占的黎波里（1835年）', 'evt.invasion', 1835, 1835, [(KAR, 'affected', EN_), (OTT, 'party', '')],
   'An Ottoman fleet landed at Tripoli during the civil war between Ali II and his cousin Mehmed, deposed Ali II and restored direct rule (26 May 1835).',
   '阿里二世与其堂兄弟穆罕默德内战之际，奥斯曼舰队于的黎波里登陆，废阿里二世，恢复直辖（1835年5月26日）。', SRCK, certainty=C)
# Beni Abbas and Kuku
ev('Foundation of the sultanate of the Kalâa', '卡拉堡苏丹国之建立', 'evt.independence', 1510, 1510, [(BAB, 'party', ST_), (HAF, 'affected', '')],
   'After the Spanish took Béjaïa, the tribes of Lesser Kabylia gathered at the Kalâa of the Ait Abbas, whose lord took the title of sultan.', '西班牙取贝贾亚后，小卡比利亚诸部聚于艾特阿巴斯堡，其领主称苏丹。', SRCB)
ev('Battles of the Kalâa of the Beni Abbes', '贝尼阿巴斯堡之役', 'evt.battle', 1553, 1559, [(BAB, 'party', PH_), (OTT, 'party', '')],
   'Algerian armies attacked the Kalâa in 1553 and 1559; Sultan Abdelaziz was killed in the second battle and his brother Ahmed Amokrane drove the Turks back.',
   '阿尔及尔之军于1553年与1559年攻卡拉堡；苏丹阿卜杜勒阿齐兹战死于第二役，其弟艾哈迈德·阿穆克兰击退土耳其人。', SRCB, certainty=C)
ev('Siege of Algiers by Ahmed Amokrane', '艾哈迈德·阿穆克兰围阿尔及尔', 'evt.siege', 1598, 1598, [(BAB, 'party', ''), (OTT, 'affected', '')],
   'The sultan of the Kalâa broke into Algiers through Bab Azoun with the help of townspeople but could not hold it; the siege lasted eleven days.', '卡拉堡苏丹借城民之助自巴布阿祖恩攻入阿尔及尔，然不能守；围城历十一日。', SRCB)
ev('Battle of Guidjel', '吉杰尔之役', 'evt.battle', 1638, 1638, [(BAB, 'party', ''), (OTT, 'affected', '')],
   'The tribes and the beylik of Constantine, with Si Betka Mokrani, defeated the pasha of Algiers (20 September 1638).', '诸部与君士坦丁贝伊辖区偕西·贝特卡·穆克拉尼败阿尔及尔帕夏（1638年9月20日）。', SRCB)
ev('Algerian defeat of the Mokrani (1740)', '阿尔及尔败穆克拉尼（1740年）', 'evt.invasion', 1740, 1740, [(BAB, 'affected', PH_), (ALG, 'party', '')],
   'Allied with a dissident Mokrani faction, the Turks defeated the sheikh of the Medjana and garrisoned Bordj Bou Arreridj, until the reconciled Mokrani drove them out.',
   '土耳其人与穆克拉尼异见一派结盟，败迈贾纳谢赫并驻军博尔吉布阿雷里季，后为和解之穆克拉尼所逐。', SRCB)
ev('Death of El Hadj Bouzid Mokrani', '哈吉·布齐德·穆克拉尼卒', 'evt.succession', 1783, 1783, [(BAB, 'affected', EN_), (ALG, 'party', '')],
   'His death split the Mokrani into factions, and the bey of Constantine recognised as sheikh whichever sent him tribute.', '其卒后穆克拉尼分裂为数派，君士坦丁贝伊承认能向其纳贡者为谢赫。', SRCB)
ev('Foundation of the Kingdom of Kuku', '库库王国之建立', 'evt.independence', 1515, 1515, [(KUK, 'party', ST_), (HAF, 'affected', '')],
   'Ahmed ou el Kadhi, a Hafsid judge of Béjaïa, gathered the Kabyle tribes of the Djurdjura and set up his rule at Aourir and Kuku.', '贝贾亚之哈夫斯法官艾哈迈德·乌·卡迪聚朱尔朱拉山之卡比利亚诸部，于奥里尔与库库立其统治。', SRCB, sp=CI, ep=CI)
ev('Battle of Issers', '伊塞尔之役', 'evt.battle', 1519, 1519, [(KUK, 'party', ''), (OTT, 'affected', '')],
   'Ahmed ou el Kadhi, with Hafsid reinforcements, defeated Hayreddin Barbarossa on the Oued Isser.', '艾哈迈德·乌·卡迪得哈夫斯援军，于伊塞尔河败海雷丁·巴巴罗萨。', SRCB, wikidata='Q28494267')
ev('Kuku capture of Algiers (1520)', '库库攻取阿尔及尔（1520年）', 'evt.siege', 1520, 1520, [(KUK, 'party', ''), (OTT, 'affected', '')],
   'The Kabyle troops of Kuku took Algiers from Hayreddin, who held only Jijel until he recovered the city (1525).', '库库之卡比利亚军自海雷丁手中取阿尔及尔，后者仅据吉杰勒，至1525年收复该城。', SRCB, certainty=C)
ev('Death of Ahmed ou el Kadhi', '艾哈迈德·乌·卡迪之死', 'evt.battle', 1527, 1527, [(KUK, 'affected', PH_), (BAB, 'party', '')],
   'The founder of Kuku was captured after a battle and killed by the troops of the Ait Abbas; his head was paraded in Algiers.', '库库之建立者战后被俘，为艾特阿巴斯之兵所杀；其首级于阿尔及尔示众。', SRCB)
ev('Murder of Si Amar ou el Kadhi', '西·阿马尔·乌·卡迪被杀', 'evt.assassination', 1618, 1618, [(KUK, 'affected', PH_)],
   'The king of Kuku was killed by his brother Mohamed, who seized power; his widow took refuge in Tunis with their unborn son.', '库库国王为其弟穆罕默德所杀，后者夺权；其遗孀携遗腹子避居突尼斯。', SRCB)
ev('Turkish bordjs in the Sebaou', '塞巴乌河谷之土耳其诸堡', 'evt.invasion', 1720, 1730, [(KUK, 'affected', EN_), (ALG, 'party', '')],
   'Ali Khodja built forts in the Sebaou (1720) and Boghni (1724) valleys, defeated Si Ali Boukhtouche and organised the Amraoua makhzen (1730).',
   '阿里·霍贾于塞巴乌（1720年）与博格尼（1724年）河谷筑堡，败西·阿里·布赫图什，并组建阿姆拉瓦部马赫赞（1730年）。', SRCB, ep=CI)
# Tuggurt and the Kel Ahaggar
ev('Foundation of the Sultanate of Tuggurt', '图古尔特苏丹国之建立', 'evt.independence', 1414, 1414, [(TUG, 'party', ST_), (HAF, 'affected', '')],
   'Sulayman ibn Djellab, back from the hajj, founded a mosque at Touggourt and with the nomads\' help was recognised as ruler of the Oued Righ.',
   '苏莱曼·伊本·杰拉卜朝觐归来，于图古尔特建清真寺，借游牧部落之助被承认为里尔河谷之统治者。', SRCS, sp=CI, ep=CI, certainty=DI)
ev('Tuggurt expedition (1552)', '图古尔特远征（1552年）', 'evt.siege', 1552, 1552, [(TUG, 'affected', PH_), (BAB, 'party', ''), (OTT, 'party', '')],
   'Salah Raïs with the sultan of the Kalâa brought artillery against Touggourt; the Banu Djellab surrendered and paid tribute to Algiers.', '萨拉赫·赖斯偕卡拉堡苏丹以火炮攻图古尔特；杰拉卜家族投降并向阿尔及尔纳贡。', SRCS, certainty=C)
ev('French capture of Touggourt', '法军攻取图古尔特', 'evt.invasion', 1854, 1854, [(TUG, 'affected', EN_), (FR2, 'party', '')],
   'After the battle of Meggarine a French column entered Touggourt (2 December 1854); Sulayman IV fled and the sultanate was abolished.', '梅加林之战后法军纵队进入图古尔特（1854年12月2日）；苏莱曼四世出走，苏丹国被废。', SRCS, certainty=C)
ev('Formation of the Kel Ahaggar confederation', '凯尔阿哈加尔联盟之形成', 'evt.unification', 1750, 1750, [(AHG, 'party', ST_)],
   'The drum groups of the Hoggar came under one amenokal from the Kel Ghela (oral tradition).', '霍加尔诸鼓群归于凯尔盖拉部之一位阿梅诺卡尔（口传）。', SRCS, sp=CI, ep=CI, certainty=DI)
ev('Kel Ajjer–Kel Ahaggar war', '凯尔阿杰尔—凯尔阿哈加尔战争', 'evt.war', 1874, 1878, [(AHG, 'party', '')],
   'Three battles between the two confederations, the Kel Ahaggar winning the first and third, until peace in 1878.', '两联盟间三战，凯尔阿哈加尔胜第一与第三战，至1878年议和。', SRCS)
ev('Destruction of the Flatters mission', '弗拉泰尔考察团覆灭', 'evt.battle', 1881, 1881, [(AHG, 'party', ''), (FR3, 'affected', '')],
   'The Kel Ahaggar attacked Colonel Flatters\'s railway survey in the Hoggar (February 1881); France made no further advance south for two decades.',
   '凯尔阿哈加尔袭击弗拉泰尔上校于霍加尔之铁路勘察队（1881年2月）；此后二十年法国未再南进。', SRCS, certainty=C)
ev('Battle of Tit', '蒂特之战', 'evt.battle', 1902, 1902, [(AHG, 'affected', ''), (FR3, 'party', '')],
   'A French camel corps from In Salah defeated the Kel Ahaggar at Tit (7 May 1902).', '来自因萨拉赫之法国骆驼兵团于蒂特败凯尔阿哈加尔（1902年5月7日）。', SRCS, certainty=C)
ev('French suzerainty over the Kel Ahaggar', '法国对凯尔阿哈加尔之宗主权', 'evt.treaty', 1903, 1903, [(AHG, 'affected', EN_), (FR3, 'party', '')],
   'The amenokal accepted French suzerainty (1903); Moussa ag Amastan made his formal submission at In Salah (1904) and was invested amenokal (1905).',
   '阿梅诺卡尔接受法国宗主权（1903年）；穆萨·阿格·阿马斯坦于因萨拉赫正式归顺（1904年），1905年受封为阿梅诺卡尔。', SRCS)
# Abdelkader and Constantine
ev('Proclamation of Abdelkader as emir', '阿卜杜卡迪尔被拥为埃米尔', 'evt.succession', 1832, 1832, [(MAS, 'party', ST_)],
   'The tribes of the Oran region swore allegiance to Abdelkader as commander of the faithful on the Ghriss plain (November 1832).', '奥兰地区诸部于盖里斯平原向阿卜杜卡迪尔宣誓效忠，奉其为信士之长官（1832年11月）。', SRCM, certainty=C)
ev('Desmichels Treaty', '德米谢尔条约', 'evt.treaty', 1834, 1834, [(MAS, 'party', ''), (FRJ, 'party', '')],
   'General Desmichels recognised Abdelkader\'s authority over western Algeria outside the French-held ports (26 February 1834).', '德米谢尔将军承认阿卜杜卡迪尔对法军所据港口以外之阿尔及利亚西部之权力（1834年2月26日）。', SRCM, certainty=C, wikidata='Q7837034')
ev('Battle of the Macta', '马克塔之战', 'evt.battle', 1835, 1835, [(MAS, 'party', ''), (FRJ, 'party', '')],
   'Abdelkader routed General Trézel\'s column in the Macta marshes (28 June 1835).', '阿卜杜卡迪尔于马克塔沼泽击溃特雷泽尔将军之纵队（1835年6月28日）。', SRCM, certainty=C)
ev('Treaty of Tafna', '塔夫纳条约', 'evt.treaty', 1837, 1837, [(MAS, 'party', ''), (FRJ, 'party', '')],
   'Bugeaud recognised the emir\'s rule over about two-thirds of Algeria, France keeping the coastal enclaves (30 May 1837).', '比若承认埃米尔对阿尔及利亚约三分之二地方之统治，法国保留沿海飞地（1837年5月30日）。', SRCM, certainty=C, wikidata='Q3536929')
ev('Resumption of the war between Abdelkader and France', '阿卜杜卡迪尔与法国重开战端', 'evt.war', 1839, 1839, [(MAS, 'party', PH_), (FRJ, 'party', '')],
   'After the French march through the Iron Gates, Abdelkader declared the Treaty of Tafna broken and attacked the Mitidja (November 1839).', '法军穿越“铁门”后，阿卜杜卡迪尔宣布塔夫纳条约已破，进攻米蒂贾（1839年11月）。', SRCM, certainty=C)
ev('Battle of the Smala', '营帐之战', 'evt.battle', 1843, 1843, [(MAS, 'affected', EN_), (FRJ, 'party', '')],
   'The Duke of Aumale captured Abdelkader\'s mobile capital, its treasury and library (16 May 1843); the emir withdrew into Morocco.', '奥马勒公爵俘获阿卜杜卡迪尔之流动都城及其财库与图书（1843年5月16日）；埃米尔退入摩洛哥。', SRCM, certainty=C, wikidata='Q3403872')
ev('First French siege of Constantine', '法军首次围攻君士坦丁', 'evt.siege', 1836, 1836, [(CON, 'party', ''), (FRJ, 'party', '')],
   'Marshal Clauzel\'s army failed before Constantine and retreated with heavy losses (November 1836).', '克洛泽尔元帅之军攻君士坦丁失利，伤亡惨重而退（1836年11月）。', SRCA, certainty=C)
ev('Siege of Constantine (1837)', '围攻君士坦丁（1837年）', 'evt.siege', 1837, 1837, [(CON, 'affected', EN_), (FRJ, 'party', '')],
   'Damrémont\'s army took Constantine by storm (13 October 1837); Ahmed Bey withdrew to the Aurès.', '达姆雷蒙之军强攻取君士坦丁（1837年10月13日）；艾哈迈德贝伊退往奥雷斯山。', SRCA, certainty=C, wikidata='Q636772')

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', **kw))
X(name_en='Barbarossa\'s Algiers (1516–1519)', name_zh='巴巴罗萨之阿尔及尔（1516—1519年）', start=1516, end=1519, outcome='i3', related_polity_id=OTT, source=SRCA,
  reason_en='Tested (S293 D1 a, S284 C065): the corsair Oruç Barbarossa seized Algiers from the Tha\'aliba shaykh (1516), ruled it as "sultan" and was killed '
  'at Tlemcen (1518); his brother Hayreddin placed the city under the Ottoman sultan. The sources differ on the submission (WorldStatesmen: Oruç '
  'Ottoman governor from 1517; enwiki: 1519), so the independent years may fall short of the year I3 asks, and no state article covers them; the '
  'beylerbeys and pashas appointed by the Porte that followed are a separate record (i5_v1). Kuku\'s hold on Algiers (1520–1525) is a phase of the Kingdom of Kuku (added in this batch)',
  reason_zh='检验（S293 D1 a，S284 C065）：海盗奥鲁奇·巴巴罗萨自塔阿利巴谢赫手中夺取阿尔及尔（1516年），以“苏丹”治之，1518年死于特莱姆森；其弟海雷丁将该城'
  '置于奥斯曼苏丹之下。诸来源于归附之年有异（WorldStatesmen：奥鲁奇自1517年为奥斯曼总督；英文维基：1519年），故独立之年或不足I3所要求之一年，亦无国家'
  '条目；其后由奥斯曼任命之贝勒贝伊与帕夏另记（i5_v1）。库库据阿尔及尔（1520—1525年）为库库王国之阶段')
X(name_en='Ottoman Algiers under the beylerbeys and pashas (1519–1659)', name_zh='贝勒贝伊与帕夏治下之奥斯曼阿尔及尔（1519—1659年）', start=1519, end=1659,
  outcome='i5_v1', related_polity_id=OTT, source=SRCA,
  reason_en='Tested (S293, S284 R1 a): Hayreddin and his successors governed Algiers as beylerbeys and, from 1587, pashas appointed and rotated by the Porte '
  '(Hasan Pasha three times, Kılıç Ali, Hasan Veneziano, 26 pashas 1588–1659); the janissaries\' diwan and the corsair taifa grew in power (de facto '
  'from about 1626 in the enwiki infobox) but no office passed by its own succession before the revolution of 1659 (V1)',
  reason_zh='检验（S293，S284 R1 a）：海雷丁及其继任者以贝勒贝伊、1587年起以帕夏身份治阿尔及尔，皆由奥斯曼任命与轮换（哈桑帕夏三任、克勒奇·阿里、威尼斯人哈桑，'
  '1588—1659年二十六任帕夏）；近卫军议会与海盗团之势力渐长（英文维基信息框作约1626年起实际掌权），然1659年革命前无职位依其自身之继承传递（V1）')
X(name_en='Ottoman Tunis under the pashas (1574–1591)', name_zh='帕夏治下之奥斯曼突尼斯（1574—1591年）', start=1574, end=1591, outcome='i5_v1', related_polity_id=OTT, source=SRCT,
  reason_en='Tested (S293 D2 a): after Sinan Pasha\'s conquest (1574) Tunis was governed by pashas sent from Istanbul (Sinan, Kılıç Ali) until the janissary '
  'revolt of 1591 raised the deys (V1)',
  reason_zh='检验（S293 D2 a）：锡南帕夏征服（1574年）后，突尼斯由伊斯坦布尔所遣之帕夏（锡南、克勒奇·阿里）统治，至1591年近卫军起事拥立德伊（V1）')
X(name_en='Ottoman Tripoli under the pashas and deys (1551–1711)', name_zh='帕夏与德伊治下之奥斯曼的黎波里（1551—1711年）', start=1551, end=1711,
  outcome='i5_v1', related_polity_id=OTT, source=SRCK,
  reason_en='Tested (S293 D9 a, S284 C069): the janissaries raised their own deys from 1603/1611 (Safer Dey), and Osman Saqizli governed as dey and pasha '
  '(1631/1649–1672), but the Porte kept naming the governors (Sherif Pasha 1614–1626; more than twenty beylerbeys 1672–1711) and no office passed by its '
  'own succession for about 25 years; WorldStatesmen and Bosworth begin the regency with the Karamanli (1711). Expected under R1 a unless a household line '
  'was found: none was (V1)',
  reason_zh='检验（S293 D9 a，S284 C069）：近卫军自1603/1611年起自立德伊（萨费尔德伊），奥斯曼·萨克兹利以德伊兼帕夏治之（1631/1649—1672年），然奥斯曼仍任命'
  '总督（谢里夫帕夏1614—1626年；1672—1711年二十余任贝勒贝伊），无职位依其自身之继承传递约25年；WorldStatesmen与博斯沃思皆以卡拉曼利（1711年）为摄政国之始。'
  'R1 a下除非见家族世系方可入选：未见（V1）')
X(name_en='Fezzan under the Awlad Muhammad (c. 1550–1811)', name_zh='阿瓦拉德·穆罕默德治下之费赞（约1550—1811年）', start=1550, end=1811, outcome='defer',
  related_polity_id=KAR, source=SRCK, start_precision=CI,
  reason_en='Tested (S293 D10 a, S284 C066): a sharifian house ruled the Fezzan from Murzuq, paying tribute to Tripoli, with its own succession (WorldStatesmen '
  'lists the sultans c. 1566–1811); but Tripoli\'s expeditions replaced them with governors in 1577–1582 (1574–1585 in enwiki), 1612–1614, 1623–1626, after '
  '1639, 1682, 1689 and 1690, and the two lists disagree on these years and on the 18th-century reigns (1709 or 1718). The spans cannot be drawn without a '
  'dated account of which years the house ruled: deferred',
  reason_zh='检验（S293 D10 a，S284 C066）：一谢里夫家族自穆尔祖格统治费赞，向的黎波里纳贡，自有继承（WorldStatesmen列约1566—1811年诸苏丹）；然的黎波里之远征于'
  '1577—1582年（英文维基作1574—1585年）、1612—1614年、1623—1626年、1639年后、1682、1689与1690年以总督取代之，两名单于此诸年及18世纪诸王（1709或1718年）'
  '互异。无载明该家族统治年代之纪年记述，则无法划定时段：暂缓')
X(name_en='Sultanate of Ouargla (to 1872)', name_zh='瓦尔格拉苏丹国（至1872年）', start=1500, end=1872, outcome='defer', source=SRCS, start_precision='century',
  reason_en='Tested (S293, S284 C058): Ouargla had sultans of its own, tributary at times to Touggourt and Algiers, until the French occupation (1872); the '
  'enwiki article has no history of the sultanate and no dated list was found: deferred',
  reason_zh='检验（S293，S284 C058）：瓦尔格拉自有苏丹，时向图古尔特与阿尔及尔纳贡，至法国占领（1872年）；英文维基条目无该苏丹国之历史，亦未见纪年名单：暂缓')
X(name_en='Mzab confederation (to 1882)', name_zh='姆扎卜联盟（至1882年）', start=1500, end=1882, outcome='defer', source=SRCS, start_precision='century',
  reason_en='Tested (S293, S284 C058): the seven Ibadi towns of the Mzab were governed by their councils of clerics (azzaba) and paid tribute to Algiers '
  'through their agent in the capital; they treated with France as one body (1853) and were annexed in 1882. Whether a common government above the towns '
  'acted for them (I1, the assembly-community reading) is not settled by the sources read: deferred',
  reason_zh='检验（S293，S284 C058）：姆扎卜之七座伊巴德派城镇由各自之教士议会治理，经其驻都城之代表向阿尔及尔纳贡；1853年作为一体与法国订约，1882年被吞并。'
  '城镇之上是否有代表其行事之共同政府（I1，议会共同体读法），所读资料未能定论：暂缓')
X(name_en='Kel Ajjer confederation (to 1913)', name_zh='凯尔阿杰尔联盟（至1913年）', start=1750, end=1913, outcome='defer', source=SRCS, start_precision='century',
  reason_en='Tested (S293, S284 C073, R2 a): the Kel Ajjer of Ghat and the Tassili n\'Ajjer had an amenokal (the Flatters mission of 1880 was refused passage '
  'by him) and fought the Kel Ahaggar (1874–1878), but no succession of their amenokals was found in the sources read; tier B needs the list with a dated '
  'outside record: deferred',
  reason_zh='检验（S293，S284 C073，R2 a）：加特与阿杰尔高原之凯尔阿杰尔有阿梅诺卡尔（1880年弗拉泰尔考察团为其拒绝通行），曾与凯尔阿哈加尔交战（1874—1878年），'
  '然所读资料未见其阿梅诺卡尔之世系；等级B须有附外部纪年记载之名单：暂缓')
X(name_en='Mokrani sheikhs of the Medjana under Constantine and France (1783–1871)', name_zh='君士坦丁与法国治下之迈贾纳穆克拉尼谢赫（1783—1871年）', start=1783, end=1871,
  outcome='i5_v1', related_polity_id=ALG, source=SRCB,
  reason_en='Tested (S293 D5 a): after 1783 the Mokrani factions became vassals of the bey of Constantine, who recognised as sheikh whichever sent him tribute; '
  'Ahmed Bey appointed Ahmed Mokrani sheikh in place of Ben Abdallah (1830s); France made him khalifa of the Medjana (1838) and abolished the khalifalik '
  '(1845); the bachagha Mohamed el-Mokrani led the revolt of 1871. The overlord chose the sheikh (V1)',
  reason_zh='检验（S293 D5 a）：1783年后穆克拉尼诸派成为君士坦丁贝伊之附庸，贝伊承认能纳贡者为谢赫；艾哈迈德贝伊任命艾哈迈德·穆克拉尼取代本·阿卜杜拉为谢赫'
  '（1830年代）；法国任其为迈贾纳哈里发（1838年），1845年废哈里发辖区；巴沙加穆罕默德·穆克拉尼领导1871年起义。谢赫由宗主选定（V1）')
X(name_en='Abdelkader\'s war from Morocco (1843–1847)', name_zh='阿卜杜卡迪尔自摩洛哥之战（1843—1847年）', start=1843, end=1847, outcome='i3', related_polity_id=MAS, source=SRCM,
  reason_en='Tested (S293 D4 a): after the loss of the Smala Abdelkader kept a camp (deira) on Moroccan soil, raised the Dahra and Ouarsenis risings of '
  '1845–1846 and was driven back into Morocco (July 1846) until his surrender (23 December 1847); his forces held guerrilla zones that changed hands with '
  'the campaigns, not a territory (I3 v1.57)',
  reason_zh='检验（S293 D4 a）：失营帐后阿卜杜卡迪尔于摩洛哥境内设营（代拉），发动1845—1846年达赫拉与瓦尔塞尼斯之起事，1846年7月被逐回摩洛哥，至1847年12月23日投降；'
  '其兵所据为随征战易手之游击区，而非领土（I3 v1.57）')
X(name_en='Boumezrag\'s deylik at Médéa (1830)', name_zh='布梅兹拉格于梅迪亚之德伊政权（1830年）', start=1830, end=1830, outcome='i3', related_polity_id=ALG, source=SRCA,
  reason_en='Tested (S293): Mustapha Boumezrag, bey of Titteri, rejected the capitulation, declared himself dey and was forced to submit when the French took '
  'Médéa (November 1830): months, not the year I3 asks',
  reason_zh='检验（S293）：提特里贝伊穆斯塔法·布梅兹拉格拒绝投降，自称德伊，法军取梅迪亚（1830年11月）时被迫归顺：仅数月，不足I3所要求之一年')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (ALG, OTT, 'vassal_of', 1659, 1830, PR, 'Nominal Ottoman suzerainty: gifts to the Porte, recruitment in Anatolia, the pasha\'s title for the deys from 1710/11', '名义奥斯曼宗主权：向奥斯曼致礼，于安纳托利亚募兵，1710/11年起德伊兼帕夏之衔'),
        (TUN, OTT, 'vassal_of', 1591, 1705, PR, 'Nominal Ottoman suzerainty: the Porte\'s pasha kept a ceremonial precedence; Hammuda named pasha (1659)', '名义奥斯曼宗主权：奥斯曼所派帕夏保有礼仪上之尊位；哈穆达受封帕夏（1659年）'),
        (TUN, TNB, 'succeeded_by', 1705, '', C, 'Al-Husayn ibn Ali proclaimed bey after Ibrahim Sharif\'s capture', '易卜拉欣·谢里夫被俘后侯赛因·本·阿里被拥为贝伊'),
        (TNB, OTT, 'vassal_of', 1705, 1881, PR, 'Nominal Ottoman suzerainty: the beys as beylerbeys and later mushirs; tribute ended 1845 (Bosworth) or 1871 (WorldStatesmen)', '名义奥斯曼宗主权：诸贝伊为贝勒贝伊，后为穆希尔；贡赋止于1845年（博斯沃思）或1871年（WorldStatesmen）'),
        (TNB, ALG, 'vassal_of', 1756, 1807, PR, 'Tribute to Algiers after the Algerian capture of Tunis, until Hammuda\'s victory', '阿尔及尔攻取突尼斯后向其纳贡，至哈穆达战胜'),
        (KAR, OTT, 'vassal_of', 1711, 1793, PR, 'Nominal Ottoman suzerainty: the Porte\'s recognition of the pashas', '名义奥斯曼宗主权：奥斯曼承认诸帕夏'),
        (KAR, OTT, 'vassal_of', 1795, 1835, PR, 'Nominal Ottoman suzerainty', '名义奥斯曼宗主权'),
        (BAB, ALG, 'merged_into', 1783, '', PR, 'The Mokrani factions became vassals of the bey of Constantine', '穆克拉尼诸派成为君士坦丁贝伊之附庸'),
        (KUK, ALG, 'merged_into', 1730, '', PR, 'The Turkish bordjs and the Amraoua makhzen in the Sebaou', '塞巴乌河谷之土耳其诸堡与阿姆拉瓦部马赫赞'),
        (TUG, OTT, 'vassal_of', 1552, 1659, PR, 'Tribute to the beylerbeys and pashas of Algiers after Salah Raïs\'s expedition', '萨拉赫·赖斯远征后向阿尔及尔贝勒贝伊与帕夏纳贡'),
        (TUG, ALG, 'vassal_of', 1659, 1830, PR, 'Tribute to the Regency, collected by the bey of Constantine', '向摄政国纳贡，由君士坦丁贝伊征收'),
        (CON, ALG, 'split_from', 1830, '', C, 'The eastern beylik held out after the dey\'s capitulation', '德伊投降后东部贝伊辖区坚守')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Ottoman Algiers (1519–1659)', '奥斯曼阿尔及尔（1519—1659年）', 'colony', 1519, 1659, OTT, '', 'DZA', C,
         'Algiers and its hinterland as an Ottoman beylerbeylik and, from 1587, a pashalik with governors appointed by the Porte, until the janissary revolution '
         'of 1659 (the Regency of Algiers, P01416; X record).', '阿尔及尔及其腹地为奥斯曼贝勒贝伊辖区，1587年起为帕夏辖区，总督由奥斯曼任命，至1659年近卫军革命（阿尔及尔摄政国，P01416）。', SRCA),
        ('Ottoman Tunis (1574–1591)', '奥斯曼突尼斯（1574—1591年）', 'colony', 1574, 1591, OTT, HAF, 'TUN', C,
         'Tunis under pashas sent from Istanbul after the Ottoman conquest of 1574, until the janissary revolt raised the deys (1591; the Regency of Tunis).',
         '1574年奥斯曼征服后由伊斯坦布尔所遣帕夏治理之突尼斯，至近卫军起事拥立德伊（1591年；突尼斯摄政国）。', SRCT),
        ('Ottoman Tripolitania (1551–1711)', '奥斯曼的黎波里塔尼亚（1551—1711年）', 'colony', 1551, 1711, OTT, '', 'LBY', C,
         'Tripoli under Ottoman beylerbeys and pashas, with janissary deys beside them from 1603/1611, until the Karamanli coup (1711).',
         '奥斯曼贝勒贝伊与帕夏治下之的黎波里，1603/1611年起旁有近卫军德伊，至卡拉曼利政变（1711年）。', SRCK),
        ('Ottoman Tripoli under Ali Burghul (1793–1795)', '阿里·布尔古勒治下之奥斯曼的黎波里（1793—1795年）', 'colony', 1793, 1795, OTT, KAR, 'LBY', C,
         'Ali Burghul governed Tripoli for the Porte after deposing the Karamanli, until their return with Tunisian help (January 1795).',
         '阿里·布尔古勒废卡拉曼利后为奥斯曼治的黎波里，至后者借突尼斯之助归来（1795年1月）。', SRCK),
        ('Ottoman Tripolitania (1835–1912)', '奥斯曼的黎波里塔尼亚（1835—1912年）', 'colony', 1835, 1912, OTT, KAR, 'LBY', C,
         'Tripolitania, Cyrenaica and the Fezzan under governors appointed by the Porte (a vilayet from 1864), until the Italian conquest and the Treaty of Ouchy '
         '(1912; X1177). The Italian and later administrations are for B12.', '的黎波里塔尼亚、昔兰尼加与费赞由奥斯曼任命之总督治理（1864年起为州），至意大利征服与乌希条约（1912年；X1177）。'
         '意大利及其后之治理属B12。', SRCK)]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c)
for pid_, name, rel_, q, nen, nzh in [
        (ALG, 'Regency of Algiers', 'same', 'Q3045696', 'Snapshots 1706 to 1845 (210.9–212.0 thousand km² to 1829; 207.5 to 163.3 for 1830–1845, drawn beside "French Algeria"); '
         'before 1706 Cliopatria draws the Ottoman Empire; the data has 1659–1830 (date_check)', '快照1706—1845年（至1829年为21.09万—21.20万平方公里；1830—1845年为20.75万至16.33万，与“法属阿尔及利亚”并绘）；'
         '1706年前Cliopatria绘奥斯曼帝国；本数据为1659—1830年（date_check）'),
        (TNB, 'Beylik of Tunis', 'same', 'Q4899891', 'Snapshots 1706 to 1884 (79.4–88.1 thousand km²); the data has 1705–1881 (date_check)', '快照1706—1884年（7.94万—8.81万平方公里）；本数据为1705—1881年（date_check）'),
        (KAR, 'Karamanli Dynasty', 'same', 'Q1929987', 'Snapshots 1713 to 1839 (85.5, then 76.3 from 1796, 49.8 for 1836–1839); the gap of 1793–1795 is drawn (76.4); the data has '
         '1711–1793 and 1795–1835 (date_check)', '快照1713—1839年（85.5千，1796年起76.3千，1836—1839年49.8千）；1793—1795年之中断亦绘（76.4千）；本数据为1711—1793与1795—1835年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)
d.add_flag(TNB, start=1831, end=1881, commons_file='Flag of the Beylik of Tunis (1831–1881) and Tunisia (1881–1959).svg', evidence='official', source=';'.join((W, TU)),
           name_en='Flag of the Beylik of Tunis', name_zh='突尼斯贝伊国国旗', certainty=PR,
           note_en='Created by Husayn II for the fleet after Navarino (1827) and adopted for the state in 1831 (the Tunisian government\'s date; 1835 in other sources); '
           'kept under the protectorate. Earlier Ottoman and beylical flags in the enwiki gallery have no contemporary source in the sources read.',
           note_zh='侯赛因二世于纳瓦里诺之战（1827年）后为舰队所制，1831年定为国旗（突尼斯政府之说；他说作1835年）；保护国时期沿用。英文维基所示更早之奥斯曼与贝伊旗帜，所读资料中无同时代来源。')

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the Marinid, Hafsid and Saadi phases graded in S291–S292.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
IT = g('C', 'Early modern Maghrebi farming, irrigation and building.', '近代早期马格里布之农耕、灌溉与营建。')
NT = g('C', 'Pastoral and oasis techniques.', '游牧与绿洲技术。')
RT = {
  ALG: [CC(g('B', 'Corsair prizes and ransoms at their height.', '海盗战利品与赎金正盛。'), g('B', 'A strong corsair fleet and janissary army.', '强大之海盗舰队与近卫军。'), OR, IT,
           g('C', 'Four aghas, each killed in office.', '四任阿迦，皆死于任上。'), g('C', 'Slave markets and plague.', '奴隶市场与瘟疫。')),
        CC(g('B', 'Corsairing and European tribute.', '海盗活动与欧洲之贡金。'), g('B', 'Withstood the French bombardments; took Oran.', '经受法国炮击；取奥兰。'), OR, IT,
           g('C', 'Deys elected and murdered by the militia.', '德伊由军队选立亦为其所杀。'), OR),
        CC(g('B', 'Tribute from European states and grain exports.', '欧洲诸国之贡金与谷物出口。'), g('B', 'Repulsed Denmark and Spain (1770, 1775).', '击退丹麦与西班牙（1770、1775年）。'),
           g('B', 'Mosques and palaces of Algiers.', '阿尔及尔之清真寺与宫殿。'), IT, g('B', 'Stable dey-pashas; ben-Osman\'s long reign.', '稳定之德伊帕夏；本·奥斯曼之长期统治。'), OR),
        CC(g('C', 'Corsairing ended; famine years.', '海盗活动终结；饥荒之年。'), g('C', 'Retook Oran; defeated by the US and Britain.', '收复奥兰；败于美英。'), OR, IT,
           g('D', 'Deys murdered in quick succession.', '德伊接连被杀。'), g('D', 'Famine, plague and the Darqawa revolt.', '饥荒、瘟疫与达尔卡瓦起事。'))],
  TUN: [CC(g('B', 'Corsairs and Andalusian crafts.', '海盗活动与安达卢斯手工业。'), OR, g('B', 'Andalusian settlement and new mosques.', '安达卢斯人定居与新建清真寺。'), IT,
           g('B', 'Long, stable deys.', '长期而稳定之德伊。'), g('B', 'Refugees settled peacefully.', '难民和平定居。')),
        CC(g('B', 'Trade and the beys\' tax columns.', '贸易与贝伊之征税纵队。'), OR, g('B', 'Hammuda\'s building in Tunis.', '哈穆达于突尼斯之营建。'), IT,
           g('B', 'Hereditary beys over the deys.', '世袭贝伊凌驾德伊之上。'), g('C', 'The janissary rising of 1673.', '1673年近卫军之乱。')),
        CC(g('C', 'Trade disrupted by civil war.', '内战扰乱贸易。'), g('D', 'Invaded by Algiers twice.', '两遭阿尔及尔入侵。'), OR, IT,
           g('D', 'Princes at war for the beylik.', '诸王子争夺贝伊职。'), g('D', 'Civil war and plague.', '内战与瘟疫。')),
        CC(OR, g('D', 'Defeated and its ruler taken by Algiers.', '战败，其统治者为阿尔及尔所俘。'), L('a short phase.', '一短阶段。'), IT,
           g('C', 'A janissary usurper as dey and bey.', '近卫军篡位者兼德伊与贝伊。'), OR)],
  TNB: [CC(g('B', 'Olive planting and Mediterranean trade.', '种植橄榄与地中海贸易。'), g('B', 'Repelled Algiers (1705) and the Porte\'s envoy.', '击退阿尔及尔（1705年）并拒奥斯曼之使。'),
           g('B', 'Mosques and madrasas founded.', '兴建清真寺与经学院。'), IT, g('B', 'A popular hereditary monarchy.', '受拥戴之世袭君主制。'), OR),
        CC(OR, g('C', 'Civil war; Algerian intervention.', '内战；阿尔及尔干预。'), g('B', 'Ali Pasha\'s madrasas.', '阿里帕夏之经学院。'), IT,
           g('C', 'A usurping nephew and a family war.', '篡位之侄与家族战争。'), g('C', 'Twelve years of civil war.', '十二年内战。')),
        CC(g('B', 'Hammuda\'s trade and finances.', '哈穆达之贸易与财政。'), g('B', 'War with Venice; defeated Algiers (1807).', '与威尼斯之战；败阿尔及尔（1807年）。'),
           g('B', 'Court patronage of letters and building.', '宫廷对文学与营建之赞助。'), IT, g('B', 'Hammuda\'s firm rule.', '哈穆达之稳固统治。'), g('C', 'Plague of 1784–1785.', '1784—1785年瘟疫。')),
        CC(g('C', 'Reform spending and rising debts.', '改革支出与债务上升。'), g('B', 'A new army and the Bardo military school.', '新军与巴尔杜军校。'),
           g('B', 'Zaytuna reform and printing.', '宰图纳改革与印刷。'), g('B', 'Military school, factories and a mint.', '军校、工场与造币厂。'),
           g('B', 'Ahmad Bey\'s reforms; the Fundamental Pact.', '艾哈迈德贝伊之改革；《基本公约》。'), g('B', 'Slavery abolished; Jews\' disabilities removed.', '废除奴隶制；取消对犹太人之限制。')),
        CC(g('C', 'Taxes raised to service debt.', '为偿债而加税。'), OR, g('B', 'The first Arab constitution.', '阿拉伯世界第一部宪法。'), g('B', 'Telegraph and press.', '电报与报刊。'),
           g('A', 'A constitution with a Supreme Council.', '设最高议会之宪法。'), g('C', 'Tax burden led to revolt.', '赋税负担引发起事。')),
        CC(g('D', 'Bankruptcy and the financial commission.', '破产与财政委员会。'), g('D', 'Occupied by France in 1881.', '1881年为法国占领。'), g('B', 'Sadiki College founded (1875).', '创立萨迪基学院（1875年）。'), IT,
           g('C', 'Khayr al-Din\'s reforms, then misrule.', '海尔丁之改革，继而弊政。'), g('C', 'Famine and cholera (1867).', '饥荒与霍乱（1867年）。'))],
  KAR: [CC(g('B', 'Corsairing and Saharan trade.', '海盗活动与撒哈拉贸易。'), g('B', 'Brought the Fezzan and Cyrenaica to tribute.', '使费赞与昔兰尼加纳贡。'), OR, IT,
           g('B', 'A founder\'s firm hereditary rule.', '开国者之稳固世袭统治。'), OR),
        CC(OR, OR, OR, IT, g('C', 'Weak pashas; war between the sons.', '帕夏孱弱；诸子之战。'), g('D', 'Plague of 1785 and civil war.', '1785年瘟疫与内战。')),
        CC(g('B', 'Tribute from the United States and the slave trade.', '美国之贡金与奴隶贸易。'), g('B', 'Held off the US navy; ruled the Fezzan.', '抵御美国海军；统治费赞。'), OR, IT,
           g('C', 'Yusuf\'s autocracy, then civil war.', '优素福之独裁，继而内战。'), g('D', 'The Jawazi massacre (1817).', '贾瓦齐屠杀（1817年）。'))],
  BAB: [CC(g('B', 'Arms workshops and a large hill city.', '兵器工场与山城之繁盛。'), g('B', 'Repelled Algiers (1550, 1553).', '击退阿尔及尔（1550、1553年）。'), g('B', 'Andalusian and Jewish crafts at the Kalâa.', '卡拉堡之安达卢斯与犹太手工业。'),
           g('B', 'Firearms and cannon making.', '火器与火炮制造。'), g('C', 'A sultan over tribal assemblies.', '统领部落议会之苏丹。'), OR),
        CC(g('B', 'Tribute of the southern tribes.', '南方诸部之贡赋。'), g('A', 'Victory of 1559; conquests to Touggourt.', '1559年之胜；征服至图古尔特。'), g('C', 'Mausoleums and a scholarly milieu.', '陵墓与学术氛围。'),
           g('B', 'Arms making continued.', '兵器制造延续。'), g('B', 'Ahmed Amokrane\'s signal network and khalifas.', '艾哈迈德·阿穆克兰之烽燧网与诸哈里发。'), OR),
        CC(g('C', 'Tolls on the Iron Gates road.', '铁门道路之通行费。'), g('B', 'Guidjel (1638); Algiers paid for passage.', '吉杰尔之役（1638年）；阿尔及尔付费过境。'), OR, IT,
           g('C', 'Sheikhs of the Medjana.', '迈贾纳诸谢赫。'), OR),
        CC(OR, g('C', 'Defeated in 1740, then recovered.', '1740年败北，后得恢复。'), L('a reduced principality.', '一缩小之公国。'), IT, g('C', 'Factions within the house.', '家族内之派系。'), OR)],
  KUK: [CC(OR, g('A', 'Beat Hayreddin; held Algiers.', '败海雷丁；据阿尔及尔。'), L('a new kingdom.', '一新王国。'), IT, g('C', 'A judge\'s family leading tribes.', '法官家族领导部落。'), OR),
        CC(OR, g('B', 'Arquebusiers; Zwawa mercenaries abroad.', '火绳枪兵；祖瓦瓦雇佣兵远征。'), OR, IT, g('C', 'Sultans over village assemblies.', '统领村社议会之苏丹。'), OR),
        CC(OR, g('C', 'Resisted the janissaries for a century.', '抵御近卫军百年。'), L('a mountain principality.', '一山地公国。'), IT, g('C', 'A usurper and a divided house.', '篡位者与分裂之家族。'), OR)],
  TUG: [CC(g('C', 'Date palms and the Saharan caravans.', '椰枣与撒哈拉商队。'), OR, L('an oasis sultanate.', '一绿洲苏丹国。'), NT, OR, OR),
        CC(g('C', 'Dates and caravan trade.', '椰枣与商队贸易。'), g('D', 'Forced to tribute by Algiers.', '被迫向阿尔及尔纳贡。'), L('an oasis sultanate.', '一绿洲苏丹国。'), NT, OR, OR),
        CC(OR, g('D', 'Fell to a French column.', '陷于法军纵队。'), L('an oasis sultanate.', '一绿洲苏丹国。'), NT, g('C', 'A female ruler; disputed successions.', '女性统治者；继承之争。'), OR)],
  AHG: [CC(g('C', 'Caravan protection and raiding.', '商队护卫与劫掠。'), g('B', 'Dominant raiders of the central Sahara.', '撒哈拉中部之强势劫掠者。'), g('C', 'Tifinagh script and oral poetry.', '提非纳文字与口传诗歌。'), NT,
           g('C', 'An elected amenokal and a council.', '推选之阿梅诺卡尔与议会。'), g('C', 'A society of nobles, vassals and slaves.', '贵族、附庸与奴隶之社会。')),
        CC(g('C', 'Caravans and salt trade.', '商队与盐贸易。'), g('B', 'Destroyed the Flatters mission; beaten at Tit.', '歼灭弗拉泰尔考察团；败于蒂特。'), g('C', 'Tifinagh script and oral poetry.', '提非纳文字与口传诗歌。'), NT,
           g('C', 'An amenokal facing rivals.', '面对对手之阿梅诺卡尔。'), g('C', 'War with the Kel Ajjer.', '与凯尔阿杰尔之战。'))],
  MAS: [CC(g('C', 'Taxes in kind and a new currency.', '实物赋税与新币。'), g('A', 'The Macta; two treaties forced on France.', '马克塔之胜；迫法国订两约。'), g('B', 'Religious learning and Tagdemt.', '宗教学术与塔格丹普特。'),
           g('B', 'Arms factories and foundries.', '兵工厂与铸造厂。'), g('B', 'Khalifaliks and a standing army.', '哈里发辖区与常备军。'), g('C', 'Tribes bound by allegiance and force.', '以效忠与武力维系之诸部。')),
        CC(g('D', 'Fields and stores destroyed.', '田地与仓储被毁。'), g('C', 'Guerrilla war against superior armies.', '对优势之军行游击战。'), OR, OR,
           g('C', 'Government on the move.', '流动之政府。'), g('D', 'Razzias and devastation.', '劫掠与蹂躏。'))],
  CON: [CC(OR, g('B', 'Defeated Clauzel before Constantine (1836).', '于君士坦丁城下败克洛泽尔（1836年）。'), OR, g('C', 'Workshops on Muhammad Ali\'s model.', '仿穆罕默德·阿里之工场。'),
           g('B', 'An organised beylik under siege.', '被围之下仍井然之贝伊国。'), g('C', 'Tribal revolts in the province.', '辖区内之部落起事。'))]}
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
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
