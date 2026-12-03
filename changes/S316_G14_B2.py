"""S316 — S3-G14-B2: Bagirmi, Mandara, Wadai and their neighbours — the Sultanate of Bagirmi (P00777), the Mandara Kingdom (P00759) and the
Sultanate of Wadai (P00830) re-dated where needed, re-phased and their ruler lists checked; the Masalit Sultanate (X1249, re-tested: passes, W12),
the Sultanate of Dar al-Kuti (S314 C035, tested: passes from 1891) and the Mangbetu Kingdom (S314 C033, tested: passes) added; the Kotoko towns
(C011), the border sultanates of Dar Sila, Dar Tama and Dar Qimr (C019), Dar Runga (C035), the Bandia sultanates (C031), the Zande kingdoms of
the Uele and the Mangbetu successor kingdoms (C033) recorded; French-protected Bagirmi, French Chad and Ubangi-Shari as administrations (W10).
Standards v1.61.
Every ruler row checked against the English Wikipedia ("List of rulers of Bagirmi", "List of rulers of Wadai", "Mandara Kingdom" (its table after
Stewart, African States and Rulers, 2006), "Wadai Sultanate", "Sultanate of Bagirmi", "Dud Murra of Wadai", "Wadai War", "Dar al Kuti", "Masalit
people", "Mangbetu people") and an independent list: WorldStatesmen "Chad traditional states" (Bagirmi from 1676, Wadai from 1681), "Cameroon
traditional states" (Mandara from c. 1715, Logone Birni), "Central African Republic traditional states" (Dar al-Kuti, Bangassou, Rafai, Zemio),
"Sudan traditional states" (Dar al-Masalit, Dar Qimr), "Congo (Kinshasa) traditional states" (Mangbetu), read 2026-11-29; rulers.org (Chad,
Central African Republic); independent extracts: Britannica "Kingdom of Bagirmi" and "Wadai", Forkl (IRD) on the Wandala chronology, Kapteijns
(1985) as cited, the London Gazette (27 May 1919), Cordell (Dar al-Kuti), Universalis and Encyclopedia.com "Mangbetu", africanhistoryextra.com
(Kotoko after Holl, Denham and Nachtigal; Mangbetu after Keim); Cliopatria v0.21 ("Wadai Empire").
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk, administrations and ratings (rubric v2.1).
No flags (§7c: none attested as a state flag in the sources read).
PROPOSED 2026-11-29 (S316). Report notes/sessions/2026-11-29-S316-G14-B2.md. Templates: changes/S315_G14_B1.py, changes/S313_G13_G1b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Wadai's start and the Bilala event of c. 1630 (E06909): 'a' keep 1635 (Abd al-Karim's overthrow of the Tunjur king Daud: enwiki, the list,
     WorldStatesmen), precision circa (Britannica "about 1630", other accounts 1611–1635); E06909 stays linked to the Bilala only | 'b' c. 1630,
     linking E06909 to Wadai as party (the Maba revolt E06312, dated 1635, would then fall inside the first phase).
  D2 The Masalit Sultanate (X1249): 'a' a polity 1884–1919: Ismail Abd al-Nabi's sultanate from 1883/84; the Mahdists detained him (1888) and
     his son Abu Bakr succeeded; the sultans fought the Mahdists (1895), Ali Dinar (1903–1908) and France (Wadi Kaja and Dorothé, 1910) until the
     Gilani agreement placed Dar Masalit under the Sudan Government (end of 1919) | 'b' from 1898 (the Mahdist detention of Ismail read as a
     removal by the overlord, V1; 1884–1898 recorded as a member of the Mahdist state).
  D3 The end of Wadai: 'a' keep 1909 (Fiegenschuh took Abéché, France proclaimed Wadai French and installed Adam Asil: V1/T2); Dud Murra fought
     on as a "shadow" kolak from Kapka, the Senussi lands and Dar Masalit until his surrender (1911), without governing a part of Wadai of his own
     (§3.3a) | 'b' 1911 (his resistance read as holding territory, as Kyari at Geidam, S315 D1 a).
  D4 Dar al-Kuti (C035): 'a' a polity 1891–1912: Rabih installed Muhammad al-Sanusi (1890; V1) and al-Sanusi ended his dependence with the
     Crampel mission's arms (April 1891); the French treaty (28 August 1897) and its revisions (1903, 1908) left him to rule and raid, a French
     resident at Ndélé from about 1901 notwithstanding (R4 a: no act on the treaty that he obeyed), until the French killed him (12 January 1911);
     his son Kamun held out at Ouanda Djallé to 17 December 1912 (§3.3a) | 'b' 1891–1897 (the treaty year as the end).
Run from the repo root:  python changes/S316_G14_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S316')
DATE = '2026-11-29'
W, CLIO = 'enwiki', 'cliopatria'
BAG, MAN, WAD = 'P00777', 'P00759', 'P00830'
KB, RAB, BIL, DAR, SOK = 'P00301', 'P02325', 'P02323', 'P00817', 'P00922'
FRA3, FRA4, FRA5, GER = 'P01033', 'P01115', 'P01157', 'P01035'
TAG = ('S3-G14-B2 (S316): ', 'S3-G14-B2（S316）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    BGW=('enwiki_bagirmi_wadai_g14b2', 'English Wikipedia, "Sultanate of Bagirmi", "List of rulers of Bagirmi", "Wadai Sultanate", "List of rulers of Wadai", '
         '"Dud Murra of Wadai", "Wadai War", "Gustav Nachtigal" (read through the API in the built-in browser, S316)',
         'https://en.wikipedia.org/wiki/Sultanate_of_Bagirmi',
         'Bagirmi founded 1522 (some lists: Abd al-Mahmud Begli 1493–1503), first named "Bakarmi" in a Bornu chronicle of 1578; Massenya the capital; Idris Alooma '
         'absorbed Bagirmi; Abdullah (1568–1608) converted the court and rebelled; Burkumanda I (1635–1665) raided Bornu; Muhammad al-Amin (1751–1785) regained '
         'independence from Bornu; Wadai invaded 1805, killed the mbang, placed his son Burkomanda on the throne; Wadai again 1870; Rabih took and burnt Massenya '
         '1893; French protectorate by treaty 1897, colony 1902; Massenya 15,000 people in 1850. List of mbangs 1522–1897 (= the legacy dates). Wadai: Abd al-'
         'Karim overthrew the Tunjur king Daud 1635 (the list: expelled the Tunjur 1611, kolak 1635), Wara the capital; tributary of Darfur in the 17th century '
         'until Ya\'qub Arus; Joda took Mondo; Sabun (1804–c. 1815) conquered Bagirmi 1805, Dar Sila and Dar Runga, the Benghazi road; six sultans in the 1820s–'
         '1830s; Darfur installed Muhammad al-Sharif 1838; Sharif sacked Kukawa 1846, made Abéché the capital; Ali (1858–1874) and Yusuf (1874–1898) stable; Ali '
         'cast 12 cannon; 5–6,000 cavalry; Ahmad al-Ghazali installed with Ali Dinar\'s support 1898/1901; Dud Murra deposed him November 1901, executed him June '
         '1902; French war from 1906; Fiegenschuh took Abéché 2 or 12 June 1909, Adam Asil installed; Dud Murra a "shadow" kolak, Wadi Kadja 4 January 1910, '
         'surrender 1911. List of kolaks 1635–1912 (= the legacy dates).'),
    MDW=('enwiki_mandara_g14b2', 'English Wikipedia, "Mandara Kingdom" (with its table after Stewart, African States and Rulers, 2006), "Mandara people", "Kotoko '
         'Kingdom", "Logone-Birni" (built-in browser, S316)', 'https://en.wikipedia.org/wiki/Mandara_Kingdom',
         'Mandara founded shortly before 1500 by the queen Soukda (tradition); named by Fra Mauro 1459 and Leo Africanus 1526 ("Medra"); Dulo taken and made the '
         'capital c. 1580, Sankre\'s dynasty; Bornu installed Aldawa Nanda of Sankre\'s house (1614, "Idris Alaoma" in the text); Bukar Aji the 25th king made it a '
         'sultanate c. 1715; golden age under Bukar and Bukar Guiana (1773–1828); defeated Bornu c. 1781; tribute from 15 chiefdoms; Adama seized Dulo 1809 and was '
         'driven out; Bornu attacked c. 1850; Dulo destroyed 1895/1896; German conquest 1902; capitals Doulo and Mora. Kotoko: over 20 city-states, Logone and '
         'Makari confederations after Idris Alooma; Logone neutral (Denham 1824), tributary of Bornu by 1830; 8,000 km² and 250,000 people (Nachtigal); Rabih 1893.'),
    NBW=('enwiki_ubangi_uele_g14b2', 'English Wikipedia, "Dar al Kuti", "Sultanate of Dar Runga", "Sultanate of Dar Sila", "Masalit people", "Sultanate of '
         'Bangassou", "Azande people", "Mangbetu people", "French Chad", "Ubangi-Shari"; frwiki "Royaume du Baguirmi", "Mohamed es-Senoussi" (built-in browser, S316)',
         'https://en.wikipedia.org/wiki/Dar_al_Kuti',
         'Dar al-Kuti: Djougoultoum sent by Wadai to Dar Runga, governor of Dar al-Kuti from 1830 (appointed by Wadai); Kobur governor c. 1870–1890; Rabih deposed '
         'Kobur and installed al-Sanusi 1890; Crampel killed April 1891; Wadai destroyed Chá October 1894, Ndélé founded after two itinerant years; treaty with '
         'Gentil 28 August 1897, revised 18 February 1903 and 26 January 1908, independence retained to al-Sanusi\'s death 12 January 1911; Kamun at Ouanda Djallé to '
         '17 December 1912. Dar Runga a tributary of Wadai, annexed to Dar al-Kuti 1890. Dar Sila: a "wandering sultanate", sultans listed without dates, Goz Beïda. '
         'Masalit: Hajjam united them after 1874, Ismail Abd al-Nabi from 1883, Mahdist invasion 1895 and Wadai protection, Ali Dinar executed the sultan 1903, '
         'Taj al-Din drove him out, peace of 1908 (de jure vassalage to Darfur). Bangassou c. 1780, 2,500 firearms, French zone from 1887, abolished 1917. Azande '
         'kingdoms of the Vungara, divided among sons. Mangbetu: kingdom in the late 18th century, Nabiembali killed by his sons 1859, Schweinfurth 1870, '
         'Egyptian rule, Free State 1892. French Chad: Military Territory 1900, civil 1920, Free France 1940, independence 1960; Ubangi-Shari 29 December 1903 '
         'from Upper Ubangi and Upper Shari, Central African Republic 1 December 1958, independence 13 August 1960.'),
    WSC=('worldstatesmen_chad_native_g14b2', 'WorldStatesmen, "Chad traditional states": Baghirmi, Wada\'i (built-in browser, S316); rulers.org "Chad" (the same lists)',
         'https://www.worldstatesmen.org/Chad_native.html',
         'Baghirmi founded c. 1480, French protectorate 20 September 1897; mbangs from `Abd al-Kadir Woli 1676–1704, Bar 1704–1719, Wanga 1719–1734, Bourkomanda Tad '
         'Lele 1734–1739, Loel 1739–1749, Muhamad II al-Amin 1749–1784, `Abd ar-Rahman Gawrang I 1784–1806, then as the enwiki list to `Abd ar-Rahman II Gawrang '
         '1885 – 24 Jan 1918. Wada\'i 1635, French protectorate 3 June 1909; kolaks from Yakob Arous 1681–1707 as the enwiki list to Yusuf Kharifayn 1813–1829, Raqib '
         '1829, `Abd al-`Aziz 1829–1835, Adham 1835, Muhammad al-Sharif 1835–1858, `Ali 1858–1874, Yusuf 1874 – Aug 1898, Ibrahim Aug 1898 – Feb 1901, Ahmad Abu al-'
         'Ghazali Feb 1901 – Jan 1903, Muhammad Da\'ud Murra Jan 1903 – 2 Jun 1909, `Asil 3 Jun 1909 – 9 Jun 1912.'),
    WSO=('worldstatesmen_cameroon_car_sudan_g14b2', 'WorldStatesmen, "Cameroon traditional states" (Mandara, Longone Birni), "Central African Republic traditional '
         'states" (Dar al-Kuti, Bangassou, Rafai, Zemio), "Sudan traditional states" (Dar al-Masalit, Dar Qimr), "Congo (Kinshasa) traditional states" (Mangbetu) '
         '(built-in browser, S316)', 'https://www.worldstatesmen.org/Cameroon_native.html',
         'Mandara: undated kings Dabara, Ajawa Kossa, Chivakala, Digra, Naldawa Nazariza (to c. 1715); sultans Mai Bukar Aaji c. 1715–c. 1737, Mahmadi Makirza c. '
         '1737–1757, T\'Kse Bidi 1757–1773, Bukar D\'Gjiama 1773–1828, Hiassae 1828–1842, Bukar Narbanha 1842–1894, Umar Adjara 1894–1911. Longone Birni: Brua Miara '
         'c. 1700 and fifteen undated rulers, Ma Salih IV d. c. 1820, Yusuf d. c. 1850, Ma\'arouf c. 1869, Mohammedou IV 1900–1914. Dar al-Kuti: Djougoultoum c. '
         '1830 – c. 1870, Muhammad Kobur c. 1870–1890, Muhammad al-Sanusi 1890 – 12 Jan 1911, Kamun Jan 1911 – 17 Dec 1912; French protectorate 28 Aug 1897. '
         'Bangassou: chiefs c. 1780 – c. 1878 (generation dates), Bangassou c. 1878 – 8 Jun 1907; Congo Free State protectorate 14 Jun 1890, French 1894. Rafai: '
         'Rafai c. 1875 – 15 Jun 1900; Free State protectorate 8 Apr 1892. Zemio: Zemio c. 1872 – 12 Oct 1912; Free State protectorate 11 Dec 1894. Dar al-Masalit '
         '1884–1921: Isma`il 1884–1889 (Mahdist prisoner from 1888), Abu Bakr 1889–1907, Taj ad-Din 1907–1910, Bahr ad-Din 1910–1921. Dar Qimr: Abu Bakr to 1879, '
         'Idris 1879–1935. Mangbetu: Manzika to 1815, Nabiembali 1815–1859, Tuba 1859–1867, Mbunza 1867–1873, then branches (Niangara 1873–1895); Egyptian '
         'occupation Nov 1881–1883.'),
    IND=('central_africa_independent_g14b2', 'Encyclopaedia Britannica, "Kingdom of Bagirmi" and "Wadai"; Forkl, "La chronologie et le problème de la succession '
         'légitime des rois wandala" (IRD colloquium); MacEachern, "What was the Wandala state?"; Kapteijns, Mahdist Faith and Sudanic Tradition: the History of the '
         'Masalit Sultanate 1870–1930 (1985), as cited; London Gazette suppl. 31358 (27 May 1919); Cordell, Dar al-Kuti and the last years of the trans-Saharan '
         'slave trade (1985) and "Warlords and enslavement" (UW digital collections); Encyclopaedia Universalis and Encyclopedia.com "Mangbetu"; Encyclopaedia '
         'Africana "Nabiembali"; africanhistoryextra.com, "A political history of the Kotoko city states" (after Holl, Denham, Nachtigal) and "Kingdoms at the '
         'forest\'s edge: a history of Mangbetu" (after Keim); Tourneux, "Le nom du souverain dans les parlers kotoko" (HAL); historyfiles.co.uk on the Bandia '
         'sultanates; Biographie coloniale belge "Semio" (search extracts and pages, S316)', 'https://www.britannica.com/place/Kingdom-of-Bagirmi',
         'Independent: Bagirmi\'s dynasty "appears to have been established in 1522"; "a vassal of Bornu in the 17th and 18th centuries, it fell to Wadai early in the '
         '19th century and was repeatedly sacked by and forced to pay tribute to both states" (Britannica). Wadai "founded in the 16th century, and a Muslim dynasty '
         'was established there about 1630" (Britannica). Bukar Aaji introduced Islam 1723/24 (Forkl). Masalit: the posts at Adre and Kereinik placed by agreement '
         'on the borders of Dar Masalit, Sultan Bahr al-Din "Endoka" (Gazette 1919); Geneina joined British Sudan at the end of 1919 through the Gilani agreement; '
         'incorporated 1922. Julien French resident at Ndélé in 1901; al-Sanusi\'s raids to 1910 (Cordell). Nabiembali 1815–1860, Schweinfurth at Mbunza\'s court '
         '1869/1870 (Universalis); "thousands of subjects" at Mbunza\'s court (Encyclopedia.com); Nabiembali overthrown 1859, Tuba (1859–1867) held the core '
         '(africanhistoryextra after Keim). Logone tributary of Bornu c. 1830 (100 tobes, 10 captives); Ma\'aruf under Umar of Bornu allied with Makari against Bagirmi '
         '(1870s); Kusseri a Bornu vassal from the 1560s (africanhistoryextra after Holl and Nachtigal). Zemio\'s court had a Congo Free State resident from 11 '
         'December 1894 (historyfiles); Rafai and Zemio in Egyptian service until 1884 (Biographie coloniale belge; "Sultan Djabir").'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
for f_, wiki in [
        (dict(id='place.abeche', en='Abéché', zh='阿贝歇', note_en='Capital of Wadai from Muhammad al-Sharif (c. 1850) to the French conquest (1909)', note_zh='穆罕默德·谢里夫（约1850年）起至法国征服（1909年）为瓦代都城',
              modern_en='Abéché', modern_zh='阿贝歇', country='TCD'), 'Abéché'),
        (dict(id='place.mora_cameroon', en='Mora', zh='莫拉', note_en='Seat of the Mandara sultans after the loss of Dulo (1890s)', note_zh='失杜洛后曼达拉苏丹之驻地（1890年代）',
              modern_en='Mora, Cameroon', modern_zh='喀麦隆莫拉', country='CMR'), 'Mora, Cameroon'),
        (dict(id='place.ndele', en='Ndélé', zh='恩代莱', note_en='Muhammad al-Sanusi\'s fortified seat (tata) from 1896', note_zh='1896年起穆罕默德·萨努西之设防驻地（塔塔）',
              modern_en='N\'Délé', modern_zh='恩代莱', country='CAF'), 'N\'Délé')]:
    d.add_term('places', source=NBW, **f_)
    d.request_wikidata('places', f_['id'], wiki)
for vid, en, zh, par, iso, wiki in [('lang.masalit', 'Masalit', '马萨利特语', 'lang.maban', 'mls', 'Masalit language'),
                                    ('lang.mangbetu', 'Mangbetu', '曼贝图语', 'lang.central_sudanic', 'mdj', 'Mangbetu language')]:
    d.add_term('languages', source=NBW, id=vid, en=en, zh=zh, parent=par, level='language', iso639_3=iso)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, par, wiki in [('eth.masalit', 'Masalit', '马萨利特', '', 'Masalit people'), ('eth.mangbetu', 'Mangbetu', '曼贝图', 'eth.central_sudanic_peoples', 'Mangbetu people')]:
    d.add_term('ethnic_groups', source=NBW, id=vid, en=en, zh=zh, parent=par, level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


SRC_BAG = ';'.join((W, BGW, WSC, IND))
SRC_WAD = ';'.join((W, BGW, WSC, IND, CLIO))
SRC_MAN = ';'.join((W, MDW, WSO, IND))

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for p_ in (BAG, MAN, WAD):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == p_]:
        d.delete_attribute(p_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(p_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. labels and spans
d.set_polity(BAG, source=SRC_BAG, enwiki='Sultanate of Bagirmi', wikidata='Q1472873', evidence_tier='A', present_day_codes='TCD')
assert [(s['start'], s['end']) for s in d.spans(BAG)] == [('1522', '1897')]
d.set_span(BAG, 1, start=1522, end=1897, start_precision=CA, end_precision=XA, certainty=DP, source=SRC_BAG,
           note_en=TAG[0] + 'The kingdom of the mbangs at Massenya, south-east of Lake Chad. Counted from 1522, the accession of Birni Besse, with whom the king '
           'lists of Barth and Nachtigal begin their reigns (Britannica: the dynasty "appears to have been established in 1522"); Bagirmi is first named, as '
           '"Bakarmi", in Ibn Furtu\'s chronicle of Idris Alooma (1578). Abdallah (1568–1608), perhaps helped to the throne by Bornu, brought the court to Islam '
           'and rebelled against Idris Alooma; Bagirmi stayed a tributary of Bornu, raiding Bornu under Burkomanda I (1635–1665) and making its own wars against '
           'Wadai and the peoples to the south, until Muhammad al-Amin (1751–1785) ended the tribute. Wadai sacked Massenya (1805), killed the mbang and placed '
           'his son Burkomanda on the throne, and again (1870–1871) set Abd ar-Rahman against Abu Sekkin; an overlord\'s choice among the princes of the house '
           'is investiture (I5 V1, v1.21), and Bagirmi kept its own army, revenue and wars (Britannica: "repeatedly sacked by and forced to pay tribute to both '
           'states"), so these are phases, not a gap. Rabih took and burnt Massenya (1893); Abd ar-Rahman Gawrang II held the south and accepted a French '
           'protectorate by the treaty with Gentil (20 September 1897, WorldStatesmen; 20 October in frwiki), with a French resident (Prins) at his court: the '
           'state ends there (R4 a; the S297 R3 a reading). Traditional (nominal) start: c. 1480 (WorldStatesmen; Abd al-Mahmud Begli, 1493–1503, in some '
           'lists). Nominal end: 1918 (Gawrang II died under French rule; the protectorate a colony from 1902; the mbangs restored as traditional rulers in 1970). '
           'Evidence tier A (I4 v1.24): first contemporary record 1578 (Ibn Furtu), within the first half (midpoint 1710).',
           note_zh=TAG[1] + '马塞尼亚之姆邦王国，在乍得湖东南。自1522年比尔尼·贝塞即位起算，巴特与纳赫蒂加尔之王表自此始列在位年（不列颠百科：王朝“似建于1522年”）；巴吉尔米'
           '首见于伊本·富尔图所撰伊德里斯·阿卢马编年史（1578年），作“巴卡尔米”。阿卜杜拉（1568—1608年）或得博尔努之助即位，使宫廷皈依伊斯兰，并反抗伊德里斯·阿卢马；'
           '巴吉尔米仍为博尔努之纳贡国，布尔科曼达一世（1635—1665年）时劫掠博尔努，并自行与瓦代及南方诸族交战，至穆罕默德·阿明（1751—1785年）停贡。瓦代洗劫马塞尼亚'
           '（1805年），杀姆邦而立其子布尔科曼达，又于1870—1871年立阿卜杜勒-拉赫曼以敌阿布·塞金；宗主于王族诸子中择立属册封（I5 V1，v1.21），巴吉尔米保有自身之军队、'
           '税收与战争（不列颠百科：“屡遭二国洗劫并被迫向其纳贡”），故为阶段而非中断。拉比赫攻取并焚毁马塞尼亚（1893年）；阿卜杜勒-拉赫曼·高朗二世据南方，与让蒂订约'
           '接受法国保护（1897年9月20日，WorldStatesmen；法文维基作10月20日），法国驻扎官（普兰斯）驻其宫廷：国家至此而止（R4 a；S297 R3 a之解读）。传统（名义）起始：'
           '约1480年（WorldStatesmen；部分王表作阿卜杜勒-马哈茂德·贝格利，1493—1503年）。名义终止：1918年（高朗二世卒于法国统治下；保护国1902年改为殖民地；姆邦1970年'
           '恢复为传统统治者）。证据等级A（I4 v1.24）：最早同时代记载为1578年（伊本·富尔图），在前半期内（中点1710年）。')

d.set_polity(WAD, source=SRC_WAD, enwiki='Wadai Sultanate', wikidata='Q1132786', evidence_tier='B', present_day_codes='TCD;CAF;SDN')
assert [(s['start'], s['end']) for s in d.spans(WAD)] == [('1635', '1909')]
d.set_span(WAD, 1, start=1635, end=1909, start_precision=CA, end_precision=XA, certainty=PB, source=SRC_WAD,
           note_en=TAG[0] + 'The Maba sultanate of the kolaks east of Lake Chad. D1 a: counted from c. 1635, when Abd al-Karim, rallying the Maba to Islam, overthrew '
           'the Tunjur king Daud and founded his capital at Wara (enwiki, WorldStatesmen; Britannica: a Muslim dynasty "about 1630"; the list has him expel the '
           'Tunjur in 1611 and reign from 1635); Wadai\'s war on the Bilala of Kanem (c. 1630, E06909) is dated to its rise. A tributary of Darfur in the 17th '
           'century until Ya\'qub Arus refused the tribute and defeated Darfur\'s army; Joda took the Tunjur heartland of Mondo; Sabun (1803–1813) conquered '
           'Bagirmi (1805), Dar Sila and Dar Runga and opened the road to Benghazi. In the succession crisis of 1838 Darfur put Muhammad al-Sharif, a son of Salih '
           'Derret, on the throne for tribute (investiture: a prince of the house), and he soon made Wadai independent again, sacked Kukawa (1846) and moved the '
           'capital to Abéché; under Ali (1858–1874) and Yusuf (1874–1898) Wadai held the Benghazi road with the Senussi and extended south to Dar al-Kuti. D3 a: '
           'ends when Fiegenschuh took Abéché (June 1909), France proclaimed Wadai French territory and installed Adam Asil (V1, T2). Dud Murra fought on as a '
           '"shadow" kolak from Kapka, the Senussi lands and Dar Masalit, winning at Wadi Kadja (4 January 1910), until his surrender (1911), without governing a '
           'part of Wadai of his own (§3.3a). Nominal end: 1912 (Adam Asil deposed and the sultanate suppressed; restored under French suzerainty in 1935). '
           'Evidence tier B (I4 v1.24): the first contemporary record in the sources read is W. G. Browne\'s account of "Bergoo" from Darfur (1790s), '
           'borderline (within 25 years of the midpoint, 1772): the kolak list before it is tradition, so tier B.',
           note_zh=TAG[1] + '乍得湖以东科拉克之马巴苏丹国。D1 a：自约1635年起算，时阿卜杜勒·卡里姆聚马巴人于伊斯兰旗下，推翻通朱尔王达伍德，建都瓦拉（英文维基，WorldStatesmen；'
           '不列颠百科：穆斯林王朝“约1630年”；列表作1611年逐通朱尔人，1635年起在位）；瓦代对加涅姆比拉拉人之战（约1630年，E06909）系于其兴起之时。17世纪为达尔富尔之纳贡国，'
           '至雅库布·阿鲁斯拒贡并败达尔富尔军；焦达取通朱尔腹地蒙多；萨本（1803—1813年）征服巴吉尔米（1805年）、达尔西拉与达尔伦加，开通往班加西之路。1838年继承危机中达尔富尔'
           '立萨利赫·德雷特之子穆罕默德·谢里夫以换取贡赋（册封：王族之子），其旋即恢复独立，洗劫库卡瓦（1846年），迁都阿贝歇；阿里（1858—1874年）与优素福（1874—1898年）时瓦代'
           '与赛努西教团共掌班加西商路，南扩至达尔库提。D3 a：菲根舒攻取阿贝歇（1909年6月），法国宣布瓦代为法国领土并立阿当·阿西勒而止（V1，T2）。杜德·穆拉以“影子”科拉克身份'
           '自卡普卡、赛努西地区与达尔马萨利特继续抗战，胜于卡贾干谷（1910年1月4日），至其投降（1911年），然未自治瓦代之任何地区（§3.3a）。名义终止：1912年（阿当·阿西勒被废，'
           '苏丹国被撤销；1935年于法国宗主下重建）。证据等级B（I4 v1.24）：所读资料中最早之同时代记载为布朗自达尔富尔所记之“贝尔古”（1790年代），'
           '临界（距中点1772年不足25年）：此前之科拉克表为传说，故为B级。')

d.set_polity(MAN, source=SRC_MAN, enwiki='Mandara Kingdom', wikidata='Q1796221', evidence_tier='A', founder_en='', founder_zh='', present_day_codes='CMR;NGA')
assert [(s['start'], s['end']) for s in d.spans(MAN)] == [('1500', '1902')]
d.set_span(MAN, 1, start=1500, end=1902, start_precision=CA, end_precision=XA, certainty=DP, source=SRC_MAN,
           note_en=TAG[0] + 'The Wandala kingdom of the Mandara Mountains, south of Bornu. Counted from c. 1500, the founding in tradition by the queen Soukda and the '
           'hunter Gaya (S49 rule 1: a narrative tradition, and the kingdom is attested at the time: Fra Mauro\'s map names it in 1459 and Leo Africanus describes '
           'the kingdom of "Medra" in 1526); Soukda herself is not entered (S49 rule 3). The kings conquered Dulo and made it their capital (c. 1580); when a '
           'Dulo faction claimed the throne, Bornu installed Aldawa Nanda of Sankre\'s house (c. 1614–1619): an overlord\'s choice among the princes of the house '
           'is investiture (I5 V1, v1.21). Bukar Aji, the 25th king, accepted Islam (1723/24, Forkl) and took the style of sultan (c. 1715); Mandara defeated '
           'Bornu (1781), received tribute from some 15 chiefdoms and drove Adama\'s jihad from Dulo (1809). After Bukar D\'Gjiama (d. 1828) its tributaries '
           'rose, the Fulani and Bornu attacked, and Dulo was destroyed in the 1890s; the sultans held Mora until the German occupation (1902). Nominal end: 1911 '
           '(Umar Adjara deposed by the Germans; the sultanate continues as a traditional office). Evidence tier A (I4 v1.24): first contemporary record 1459 (Fra '
           'Mauro\'s map; Leo Africanus 1526), within the first half (midpoint 1701).',
           note_zh=TAG[1] + '曼达拉山区之万达拉王国，在博尔努之南。自约1500年起算，传说女王苏克达与猎人加亚于是年立国（S49规则1：有叙事传说，且其国同时代已有记载：弗拉·毛罗地图'
           '1459年已标其名，非洲人利奥1526年述“梅德拉”王国）；苏克达本人不录入（S49规则3）。诸王征服杜洛并以之为都（约1580年）；杜洛一派争位时，博尔努立桑克雷家族之阿尔达瓦·'
           '南达（约1614—1619年）：宗主于王族诸子中择立属册封（I5 V1，v1.21）。第二十五代王布卡尔·阿吉皈依伊斯兰（1723/24年，福克尔）并称苏丹（约1715年）；曼达拉败博尔努'
           '（1781年），受约十五酋邦之贡，并将阿达马之圣战逐出杜洛（1809年）。布卡尔·德吉亚马（卒于1828年）之后诸附庸叛离，富拉尼人与博尔努相继来攻，杜洛于1890年代被毁；'
           '苏丹据守莫拉至德国占领（1902年）。名义终止：1911年（奥马尔·阿贾拉为德国所废；苏丹国作为传统职位延续）。证据等级A（I4 v1.24）：最早同时代记载为1459年（弗拉·'
           '毛罗地图；非洲人利奥1526年），在前半期内（中点1701年）。')


# ------------------------------------------------------------------ 3. new polities: Masalit (X1249, D2 a), Dar al-Kuti (C035, D4 a), Mangbetu (C033)
def ADD(fields, spans, phases, src, reason, codes, region='reg.central_africa'):
    f = dict(region_id=region, present_day_codes=codes)
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


SRC_MAS = ';'.join((W, NBW, WSO, IND))
SRC_DAK = ';'.join((W, NBW, WSO, IND))
SRC_MGB = ';'.join((W, NBW, WSO, IND))

MAS = ADD(dict(name_en='Masalit Sultanate', name_zh='马萨利特苏丹国', founder_en='Ismail Abd al-Nabi', founder_zh='伊斯梅尔·阿卜杜勒-纳比', evidence_tier='A'),
    [SP(1884, 1919, CA, XA, PB, SRC_MAS,
        'The sultanate of Dar Masalit between Wadai and Darfur (X1249; S314 C019; D2 a). After the Egyptian conquest of Darfur (1874) Hajjam Hasab Allah united '
        'the Masalit, and Ismail Abd al-Nabi, the faqih who ousted him (1883), founded the sultanate (1883/84). The Mahdists detained Ismail when he went to '
        'them (1888) and his son Abu Bakr succeeded; he fled from a Mahdist invasion to Wadai\'s protection (1895) and returned after the Mahdist state fell '
        '(1898). Ali Dinar of the restored Darfur defeated the Masalit and executed their sultan (1903, enwiki after Kapteijns; WorldStatesmen has Abu Bakr to '
        '1907), but Taj al-Din drove the Darfur army out and the peace of 1908 left him at the head of a state that was Darfur\'s vassal only in law. Taj al-Din '
        'and Dud Murra destroyed Fiegenschuh\'s column at Wadi Kadja (4 January 1910) and Taj al-Din fell at Dorothé (November 1910), where the French commander '
        'Maillard was also killed; Bahr al-Din ("Endoka") made peace with the French and the Sudan Government, whose posts stood at Adre and Kereinik on his '
        'borders (Gazette 1919). The sultans made their own wars and treaties throughout (V3), and the house kept the succession (V1; who confirmed Abu Bakr in '
        '1888 is not in the sources read). Ends with the Gilani agreement, by which Dar Masalit passed under the Sudan Government at the end of 1919. Nominal '
        'start: 1874 (Hajjam\'s union of the Masalit). Nominal end: 1922 (incorporated in the Anglo-Egyptian Sudan after the boundary settlement; the sultanate '
        'continues as a traditional office). Evidence tier A (I4 v1.24): first contemporary record in the sources read 1910 (the French reports of Wadi Kadja '
        'and Dorothé), borderline (midpoint 1901): Kapteijns\'s history (1985) rests on the Mahdist and Darfur correspondence of the 1880s–1900s, as cited, '
        'so tier A.',
        '瓦代与达尔富尔之间之达尔马萨利特苏丹国（X1249；S314 C019；D2 a）。埃及征服达尔富尔（1874年）后哈贾姆·哈萨布·阿拉统一马萨利特人，逐之之法基赫伊斯梅尔·阿卜杜勒-纳比'
        '（1883年）建苏丹国（1883/84年）。马赫迪派于伊斯梅尔往见时扣留之（1888年），其子阿布·巴克尔继位；1895年避马赫迪派入侵投瓦代保护，马赫迪国灭亡（1898年）后返回。复建之'
        '达尔富尔之阿里·迪纳尔败马萨利特人并处死其苏丹（1903年，英文维基据卡普泰恩斯；WorldStatesmen作阿布·巴克尔至1907年），然塔吉丁逐出达尔富尔军，1908年之和约使之仅在法理上'
        '为达尔富尔附庸。塔吉丁与杜德·穆拉于卡贾干谷歼灭菲根舒纵队（1910年1月4日），塔吉丁战死于多罗泰（1910年11月），法军指挥官马亚尔亦阵亡；巴赫尔丁（“恩多卡”）与法国及苏丹'
        '政府媾和，其边境设阿德雷与凯雷尼克二哨（《伦敦公报》1919年）。诸苏丹始终自主交战与订约（V3），王族保有继承（V1；1888年何人确认阿布·巴克尔，所读资料未载）。以吉拉尼协定'
        '而止，据之达尔马萨利特于1919年末归苏丹政府管辖。名义起始：1874年（哈贾姆统一马萨利特人）。名义终止：1922年（边界确定后并入英埃苏丹；苏丹国作为传统职位延续）。'
        '证据等级A（I4 v1.24）：所读资料中最早之同时代记载为1910年（法方关于卡贾干谷与多罗泰之报告），临界（中点1901年）：'
        '卡普泰恩斯之史著（1985年）据1880—1900年代马赫迪派与达尔富尔之往来文书（据引述），故为A级。')],
    [P(1884, 1898, 'Ismail and Abu Bakr between the Mahdists and Wadai', '马赫迪派与瓦代之间之伊斯梅尔与阿布·巴克尔',
       'From the founding of the sultanate (1883/84): Ismail\'s detention by the Mahdists (1888), Abu Bakr\'s flight to Wadai from the Mahdist invasion (1895), until the fall of the Mahdist state (1898).',
       '自苏丹国建立（1883/84年）起：伊斯梅尔为马赫迪派扣留（1888年），阿布·巴克尔避马赫迪派入侵投瓦代（1895年），至马赫迪国灭亡（1898年）止。'),
     P(1898, 1910, 'Wars with Ali Dinar and France', '与阿里·迪纳尔及法国之战',
       'From the restoration of Darfur (1898): Ali Dinar\'s claims, the sultan executed (1903), Taj al-Din\'s victory and the peace of 1908, Wadi Kadja, until Taj al-Din\'s death at Dorothé (1910).',
       '自达尔富尔复建（1898年）起：阿里·迪纳尔之宗主要求，苏丹被处死（1903年），塔吉丁之胜与1908年和约，卡贾干谷之战，至塔吉丁战死于多罗泰（1910年）止。'),
     P(1910, 1919, 'Reign of Bahr al-Din (Endoka)', '巴赫尔丁（恩多卡）之治',
       'From Bahr al-Din\'s accession (1910): peace with France, the French and Sudan posts on his borders, the Gilani agreement, until Dar Masalit passed under the Sudan Government (1919).',
       '自巴赫尔丁即位（1910年）起：与法国媾和，法国与苏丹之边境哨所，吉拉尼协定，至达尔马萨利特归苏丹政府管辖（1919年）止。',
       short=('the last nine years before the Gilani agreement', '吉拉尼协定前之最后九年'))],
    SRC_MAS, 'X1249 (S284 C083; S294 D7 a; S314 C019) re-tested, passed (D2 a, W12): the Masalit Sultanate, 1884–1919', 'SDN;TCD', region='reg.north_africa')

DAK = ADD(dict(name_en='Sultanate of Dar al-Kuti', name_zh='达尔库提苏丹国', founder_en='Muhammad al-Sanusi', founder_zh='穆罕默德·萨努西', evidence_tier='A',
               enwiki='Dar al Kuti', wikidata='Q21590889'),
    [SP(1891, 1912, CA, XA, PB, SRC_DAK,
        'The slave-raiding sultanate of Muhammad al-Sanusi in the north of the present Central African Republic (S314 C035; D4 a). Dar al-Kuti, the raiding '
        'frontier south of the Aouk, was a province under governors sent by Wadai through Dar Runga — Djougoultoum, an exiled prince of Bagirmi (from c. 1830), '
        'and Kobur (c. 1870–1890) — and so a member of Wadai (V1). Rabih az-Zubayr deposed Kobur and installed his nephew al-Sanusi over Dar al-Kuti and Dar '
        'Runga (1890; V1); al-Sanusi had Paul Crampel\'s mission destroyed (April 1891) and with its arms ended his dependence on Rabih, who left for Bagirmi '
        'and Bornu. He fought Wadai, whose aguid destroyed Chá (October 1894), founded the tata of Ndélé (1896) and raided the Banda lands for slaves; by Julien\'s '
        'estimate he took some 40,000 people in a decade. The treaty with Gentil (28 August 1897), revised in 1903 and 1908, and a French resident at Ndélé (Julien, '
        'from about 1901) left him to rule and raid: no act on the treaty that he obeyed (R4 a). The French killed him (12 January 1911); his son Kamun held out at '
        'Ouanda Djallé until it fell (17 December 1912), the end (§3.3a: governing a populated territory). Nominal start: c. 1830 (Djougoultoum, as Wadai\'s '
        'governor). Evidence tier A (I4 v1.24): first contemporary record 1891 (the reports on the Crampel mission), within the first half.',
        '穆罕默德·萨努西于今中非共和国北部所建之劫奴苏丹国（S314 C035；D4 a）。达尔库提为阿乌克河以南之劫掠边区，原为瓦代经达尔伦加所派总督治理之省——巴吉尔米流亡王子朱古尔图姆'
        '（约1830年起）与科布尔（约1870—1890年）——故为瓦代之成员（V1）。拉比赫·祖拜尔废科布尔，立其侄萨努西统辖达尔库提与达尔伦加（1890年；V1）；萨努西命人歼灭保罗·克朗佩尔'
        '使团（1891年4月），以其军械摆脱对拉比赫之依附，拉比赫遂往巴吉尔米与博尔努。其与瓦代交战，瓦代将领毁沙城（1894年10月），乃建恩代莱塔塔（1896年），劫掠班达人地区以取奴隶；'
        '据朱利安估计，十年间掳约四万人。与让蒂之约（1897年8月28日）经1903与1908年修订，恩代莱之法国驻扎官（朱利安，约1901年起）亦任其统治与劫掠：无其所服从之履约行为（R4 a）。'
        '法国杀之（1911年1月12日）；其子卡蒙据守万达贾莱至城陷（1912年12月17日）而止（§3.3a：治理有人口之领土）。名义起始：约1830年（朱古尔图姆，为瓦代总督）。证据等级A（I4 v1.24）：'
        '最早同时代记载为1891年（克朗佩尔使团之报告），在前半期内。')],
    [P(1891, 1911, 'Muhammad al-Sanusi at Chá and Ndélé', '沙城与恩代莱之穆罕默德·萨努西',
       'From the end of Rabih\'s hold (1891): the Crampel mission\'s arms, the war with Wadai, the tata of Ndélé, the slave raids into the Banda lands, the French treaties of 1897, 1903 and 1908, until al-Sanusi\'s death (1911).',
       '自摆脱拉比赫控制（1891年）起：克朗佩尔使团之军械，与瓦代之战，恩代莱塔塔，劫掠班达人地区，1897、1903与1908年之法国条约，至萨努西之死（1911年）止。'),
     P(1911, 1912, 'Kamun at Ouanda Djallé', '万达贾莱之卡蒙',
       'From al-Sanusi\'s death (January 1911): Kamun\'s flight east and resistance, until Ouanda Djallé fell (December 1912).',
       '自萨努西之死（1911年1月）起：卡蒙东逃与抵抗，至万达贾莱陷落（1912年12月）止。', short=('the last two years of resistance', '最后两年之抵抗'))],
    SRC_DAK, 'S314 C035 tested, passed (D4 a, W12): the Sultanate of Dar al-Kuti, 1891–1912', 'CAF;TCD')

MGB = ADD(dict(name_en='Mangbetu Kingdom', name_zh='曼贝图王国', founder_en='Nabiembali', founder_zh='纳比恩巴利', evidence_tier='B'),
    [SP(1815, 1873, CA, XA, DP, SRC_MGB,
        'The conquest kingdom of the Mangbetu in the Uele basin of the north-eastern Congo (S314 C033). Mangbetu-speaking elites of the Mabiti clan united the '
        'clans in the late 18th century (Manzika); Nabiembali (c. 1815–1859; Universalis 1815–1860) conquered the Madi, Bangba, Mayogo and others and placed '
        'his sons over their mothers\' peoples. His sons revolted and killed him (1859); Tuba held the core (1859–1867, Keim) and his son Mbunza (1867–1873) '
        'ruled the court that Schweinfurth visited (1870), with thousands of subjects, a great hall and a monopoly of ivory, in alliance with the Khartoum '
        'traders. Ends when Mbunza was killed (1873) and the kingdom divided among branches of the house, Niangara\'s the largest (recorded); the Egyptians held '
        'the main line in 1881–1883 and the Congo Free State took the Uele from 1892. A dated succession of three rulers in the independent list (WorldStatesmen, '
        'with Universalis and Keim) passes I4; tribute or alliance with the traders is no failure. Traditional (nominal) start: c. 1750 (the kingship of Manzika\'s '
        'forebears, WorldStatesmen). Evidence tier B (I4 v1.24): first contemporary record 1870 (Schweinfurth; Piaggia\'s reports of the 1860s are second-hand), '
        'after the midpoint (1844).',
        '东北刚果韦莱河流域曼贝图人之征服王国（S314 C033）。马比蒂氏族之曼贝图语精英于18世纪末统一诸氏族（曼齐卡）；纳比恩巴利（约1815—1859年；《环球百科》作1815—1860年）征服'
        '马迪、班巴、马约戈等族，并以其子分治各自母族。其子叛而杀之（1859年）；图巴据核心（1859—1867年，凯姆），其子姆本扎（1867—1873年）之宫廷为施魏因富特所访（1870年），臣民数千，'
        '有大殿与象牙专营，与喀土穆商人结盟。姆本扎被杀（1873年），王国为王族诸支分据（以尼安加拉为最大，已记录）而止；埃及人于1881—1883年控制主系，刚果自由邦自1892年取韦莱。'
        '独立王表（WorldStatesmen，并《环球百科》与凯姆）载三位有年代之相继统治者，符合I4；向商人纳贡或与之结盟不构成不符。传统（名义）起始：约1750年（曼齐卡先辈之王权，'
        'WorldStatesmen）。证据等级B（I4 v1.24）：最早同时代记载为1870年（施魏因富特；皮亚贾1860年代之报告为转述），在中点（1844年）之后。')],
    [P(1815, 1859, 'Reign of Nabiembali', '纳比恩巴利之治',
       'From Nabiembali\'s accession (c. 1815): the conquest of the Madi, Bangba and Mayogo, his sons placed over their mothers\' peoples, until his sons killed him (1859).',
       '自纳比恩巴利即位（约1815年）起：征服马迪、班巴与马约戈诸族，以诸子分治其母族，至其子弑之（1859年）止。'),
     P(1859, 1873, 'Tuba and Mbunza', '图巴与姆本扎',
       'From Nabiembali\'s death (1859): Tuba\'s hold on the core, the Khartoum traders, Schweinfurth at Mbunza\'s court (1870), until Mbunza\'s death and the division of the kingdom (1873).',
       '自纳比恩巴利之死（1859年）起：图巴据核心，喀土穆商人，施魏因富特至姆本扎宫廷（1870年），至姆本扎之死与王国分裂（1873年）止。')],
    SRC_MGB, 'S314 C033 tested, passed (W12): the Mangbetu Kingdom, c. 1815–1873', 'COD')

ALL_NEW = [MAS, DAK, MGB]
ALL = [BAG, WAD, MAN] + ALL_NEW
SRC = {BAG: SRC_BAG, WAD: SRC_WAD, MAN: SRC_MAN, MAS: SRC_MAS, DAK: SRC_DAK, MGB: SRC_MGB}
for p_ in ALL_NEW:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 4. re-phasing (§1a)
d.rephase(BAG, [
    P(1522, 1568, 'Founding mbangs at Massenya', '马塞尼亚之开国姆邦',
      'From Birni Besse (1522): the chiefdoms around Massenya united, the palace and the court, small neighbours made tributaries, until Abdallah (1568).',
      '自比尔尼·贝塞（1522年）起：马塞尼亚周围诸酋邦统一，宫殿与朝廷，小邻邦纳贡，至阿卜杜拉（1568年）止。'),
    P(1568, 1635, 'Abdallah and Bornu\'s suzerainty', '阿卜杜拉与博尔努之宗主权',
      'From Abdallah\'s accession (1568): the court\'s conversion to Islam, Idris Alooma\'s wars and Bagirmi\'s tribute to Bornu, the first record (1578), until Burkomanda I (1635).',
      '自阿卜杜拉即位（1568年）起：宫廷皈依伊斯兰，伊德里斯·阿卢马之战争与巴吉尔米向博尔努纳贡，首见记载（1578年），至布尔科曼达一世（1635年）止。'),
    P(1635, 1751, 'From Burkomanda I', '自布尔科曼达一世起',
      'From Burkomanda I (1635): influence north to Lake Chad, raids into Bornu, expansion up the Chari, the slave and eunuch trade, Wadai\'s rise checking Bagirmi, until Muhammad al-Amin (1751).',
      '自布尔科曼达一世（1635年）起：势力北及乍得湖，劫掠博尔努，沿沙里河扩张，奴隶与阉奴贸易，瓦代兴起遏制巴吉尔米，至穆罕默德·阿明（1751年）止。'),
    P(1751, 1805, 'Independence from Bornu', '脱离博尔努',
      'From Muhammad al-Amin\'s accession (1751): the end of Bornu\'s tribute, the pilgrimage of the mbang, decline and the loss of tributaries under Gawrang I, until the Wadai conquest (1805).',
      '自穆罕默德·阿明即位（1751年）起：停止向博尔努纳贡，姆邦之朝觐，高朗一世时衰落并失诸附庸，至瓦代征服（1805年）止。'),
    P(1805, 1871, 'Tributary of Wadai', '瓦代之纳贡国',
      'From the Wadai conquest (1805): Burkomanda III placed on the throne, the wars of succession, tribute to Wadai and Bornu, Barth\'s visit (1852), until Wadai\'s second sack of Massenya (1870–1871).',
      '自瓦代征服（1805年）起：布尔科曼达三世被立，继承之争，向瓦代与博尔努纳贡，巴特到访（1852年），至瓦代第二次洗劫马塞尼亚（1870—1871年）止。'),
    P(1871, 1893, 'Abu Sekkin\'s return and Gawrang II', '阿布·塞金复位与高朗二世',
      'From Abu Sekkin\'s return (1871): Nachtigal\'s stay (1872), the rebuilding of Massenya, Gawrang II\'s accession (1885), until Rabih\'s conquest of Massenya (1893).',
      '自阿布·塞金复位（1871年）起：纳赫蒂加尔逗留（1872年），重建马塞尼亚，高朗二世即位（1885年），至拉比赫攻取马塞尼亚（1893年）止。'),
    P(1893, 1897, 'War with Rabih', '对拉比赫之战',
      'From the fall of Massenya (1893): Gawrang II in the south, the war against Rabih, the appeal to France, until the protectorate treaty (1897).',
      '自马塞尼亚陷落（1893年）起：高朗二世据南方，对拉比赫之战，求援法国，至保护条约（1897年）止。', short=('the last four years before the protectorate', '保护国前之最后四年'))],
    source=SRC_BAG, reason='S316: re-cut under §1a')
d.rephase(WAD, [
    P(1635, 1681, 'Abd al-Karim and the tributary kolaks', '阿卜杜勒·卡里姆与纳贡诸科拉克',
      'From the overthrow of the Tunjur (c. 1635): Islam the state religion at Wara, marriage alliances with the Tunjur, Masalit and Dajo, tribute to Darfur, until Ya\'qub Arus (1681).',
      '自推翻通朱尔人（约1635年）起：伊斯兰于瓦拉立为国教，与通朱尔、马萨利特及达朱诸族联姻，向达尔富尔纳贡，至雅库布·阿鲁斯（1681年）止。'),
    P(1681, 1747, 'Ya\'qub Arus and Kharut', '雅库布·阿鲁斯与哈鲁特',
      'From Ya\'qub Arus\'s accession (1681): the tribute to Darfur refused and Darfur\'s army defeated, the great drought, wars with Bornu and Darfur (the war of c. 1739), until Joda (1747).',
      '自雅库布·阿鲁斯即位（1681年）起：拒向达尔富尔纳贡并败其军，大旱，与博尔努及达尔富尔之战（约1739年之战），至焦达（1747年）止。'),
    P(1747, 1803, 'Joda and Salih Derret', '焦达与萨利赫·德雷特',
      'From Joda\'s accession (1747): expansion south and into the Tunjur heartland of Mondo, the slave raids, until Sabun (1803).',
      '自焦达即位（1747年）起：南扩并取通朱尔腹地蒙多，劫掠奴隶，至萨本（1803年）止。'),
    P(1803, 1813, 'Reign of Sabun', '萨本之治',
      'From Sabun\'s accession (1803): the conquest of Bagirmi (1805), Dar Sila and Dar Runga, the road to Benghazi, coinage, chain mail and North African advisers, until his death (1813).',
      '自萨本即位（1803年）起：征服巴吉尔米（1805年）、达尔西拉与达尔伦加，通往班加西之路，铸币、锁子甲与北非顾问，至其卒（1813年）止。'),
    P(1813, 1838, 'Years of instability', '动荡年代',
      'From Sabun\'s death (1813): six sultans in rapid succession, civil wars, until Darfur installed Muhammad al-Sharif (1838).',
      '自萨本之死（1813年）起：六位苏丹相继，内战，至达尔富尔立穆罕默德·谢里夫（1838年）止。'),
    P(1838, 1858, 'Muhammad al-Sharif', '穆罕默德·谢里夫',
      'From Muhammad al-Sharif\'s installation (1838): independence regained, the sack of Kukawa (1846), the Senussi link, the capital moved to Abéché, until his death (1858).',
      '自穆罕默德·谢里夫被立（1838年）起：恢复独立，洗劫库卡瓦（1846年），与赛努西教团之联系，迁都阿贝歇，至其卒（1858年）止。'),
    P(1858, 1898, 'Ali and Yusuf', '阿里与优素福',
      'From Ali\'s accession (1858): the Senussi alliance and the Benghazi road, cannon cast at Abéché, the sack of Massenya (1870), Nachtigal\'s visit (1873), expansion to Dar al-Kuti, until Yusuf\'s death (1898).',
      '自阿里即位（1858年）起：与赛努西教团结盟与班加西商路，阿贝歇铸炮，洗劫马塞尼亚（1870年），纳赫蒂加尔到访（1873年），南扩至达尔库提，至优素福之死（1898年）止。'),
    P(1898, 1909, 'Succession wars and the French war', '继承之争与对法战争',
      'From Yusuf\'s death (1898): Ali Dinar\'s and the Senussi\'s candidates, Dud Murra\'s accession (1901), the French war from 1906, until the fall of Abéché (1909).',
      '自优素福之死（1898年）起：阿里·迪纳尔与赛努西教团各立其人，杜德·穆拉即位（1901年），1906年起对法战争，至阿贝歇陷落（1909年）止。')],
    source=SRC_WAD, reason='S316: re-cut under §1a')
d.rephase(MAN, [
    P(1500, 1580, 'Early kings of Mandara', '曼达拉早期诸王',
      'From the founding in tradition (c. 1500): wars with neighbouring groups, Leo Africanus\'s kingdom of "Medra" (1526), until the conquest of Dulo (c. 1580).',
      '自传说之立国（约1500年）起：与邻近诸族交战，非洲人利奥之“梅德拉”王国（1526年），至征服杜洛（约1580年）止。'),
    P(1580, 1715, 'Sankre\'s dynasty at Dulo', '杜洛之桑克雷王朝',
      'From the conquest of Dulo (c. 1580): Sankre\'s house, Bornu\'s installation of Aldawa Nanda (c. 1614–1619) and its influence, until Bukar Aji (c. 1715).',
      '自征服杜洛（约1580年）起：桑克雷家族，博尔努立阿尔达瓦·南达（约1614—1619年）及其影响，至布卡尔·阿吉（约1715年）止。'),
    P(1715, 1781, 'The first sultans', '首批苏丹',
      'From Bukar Aji (c. 1715): the sultanate, the court\'s conversion to Islam (1723/24), Arabic chronicles, until the victory over Bornu (1781).',
      '自布卡尔·阿吉（约1715年）起：改称苏丹国，宫廷皈依伊斯兰（1723/24年），阿拉伯文编年史，至胜博尔努（1781年）止。'),
    P(1781, 1828, 'Bukar D\'Gjiama\'s reign', '布卡尔·德吉亚马之治',
      'From the victory over Bornu (1781): tribute from some 15 chiefdoms, Adama\'s jihad driven from Dulo (1809), the alliance with Bornu, Denham\'s visit (1823), until Bukar D\'Gjiama\'s death (1828).',
      '自胜博尔努（1781年）起：受约十五酋邦之贡，将阿达马之圣战逐出杜洛（1809年），与博尔努结盟，德纳姆到访（1823年），至布卡尔·德吉亚马之卒（1828年）止。'),
    P(1828, 1893, 'Under Fulani and Bornu pressure', '富拉尼与博尔努压力之下',
      'From Hiassae\'s accession (1828): the tributaries\' risings, Fulani raids, Bornu\'s war (c. 1850), Bukar Narbanha\'s long reign, until the loss of Dulo (1893).',
      '自希亚萨即位（1828年）起：附庸叛离，富拉尼人劫掠，博尔努之战（约1850年），布卡尔·纳尔班哈之长期统治，至失杜洛（1893年）止。'),
    P(1893, 1902, 'The sultans at Mora', '莫拉之苏丹',
      'From the loss of Dulo (1893): Rabih\'s and the Fulani\'s wars, Umar Adjara at Mora, until the German occupation (1902).',
      '自失杜洛（1893年）起：拉比赫与富拉尼人之战，奥马尔·阿贾拉据莫拉，至德国占领（1902年）止。', short=('the last nine years before the German occupation', '德国占领前之最后九年'))],
    source=SRC_MAN, reason='S316: re-cut under §1a')

# ------------------------------------------------------------------ 5. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Bagirmi: enwiki "List of rulers of Bagirmi" (= the legacy dates); WorldStatesmen from 1676 (its dates run 2–4 years earlier to 1785)
MB = 'title.mbang'
for rid, s, e, cert, nen, nzh in [
        ('R015145', 1522, 1536, DP, 'enwiki 1522–1536, the first mbang of the Kenga dynasty in the lists (Britannica: dynasty from 1522); not in WorldStatesmen, which begins in 1676', '英文维基作1522—1536年，王表中肯加王朝首位姆邦（不列颠百科：王朝始于1522年）；WorldStatesmen自1676年始列，未载'),
        ('R015146', 1536, 1548, DP, 'enwiki 1536–1548; not in WorldStatesmen', '英文维基作1536—1548年；WorldStatesmen未载'),
        ('R015147', 1548, 1568, DP, 'enwiki 1548–1568 (frwiki 1546–1568: perhaps the first to bear the title mbang); not in WorldStatesmen', '英文维基作1548—1568年（法文维基作1546—1568年：或为首位称姆邦者）；WorldStatesmen未载'),
        ('R015148', 1568, 1608, PB, 'enwiki 1568–1608; brought the court to Islam, perhaps helped to the throne by Bornu, rebelled against Idris Alooma; not in WorldStatesmen', '英文维基作1568—1608年；使宫廷皈依伊斯兰，或得博尔努之助即位，反抗伊德里斯·阿卢马；WorldStatesmen未载'),
        ('R015149', 1608, 1625, DP, 'enwiki 1608–1625; not in WorldStatesmen', '英文维基作1608—1625年；WorldStatesmen未载'),
        ('R015150', 1625, 1635, DP, 'enwiki 1625–1635; not in WorldStatesmen', '英文维基作1625—1635年；WorldStatesmen未载'),
        ('R015151', 1635, 1665, PB, 'enwiki 1635–1665; extended Bagirmi\'s influence to Lake Chad and raided Bornu (enwiki, frwiki); not in WorldStatesmen', '英文维基作1635—1665年；势力及乍得湖并劫掠博尔努（英文与法文维基）；WorldStatesmen未载'),
        ('R015152', 1665, 1674, DP, 'enwiki 1665–1674; not in WorldStatesmen', '英文维基作1665—1674年；WorldStatesmen未载'),
        ('R015153', 1674, 1680, DP, 'enwiki 1674–1680; not in WorldStatesmen', '英文维基作1674—1680年；WorldStatesmen未载'),
        ('R015154', 1680, 1707, PB, 'enwiki 1680–1707; WorldStatesmen 1676–1704 (`Abd al-Kadir Woli)', '英文维基作1680—1707年；WorldStatesmen作1676—1704年（阿卜杜勒-卡迪尔·沃利）'),
        ('R015155', 1707, 1722, PB, 'enwiki 1707–1722; WorldStatesmen 1704–1719', '英文维基作1707—1722年；WorldStatesmen作1704—1719年'),
        ('R015156', 1722, 1736, PB, 'enwiki 1722–1736; WorldStatesmen 1719–1734 (Wanga)', '英文维基作1722—1736年；WorldStatesmen作1719—1734年（万加）'),
        ('R015157', 1736, 1741, PB, 'enwiki 1736–1741; WorldStatesmen 1734–1739', '英文维基作1736—1741年；WorldStatesmen作1734—1739年'),
        ('R015158', 1741, 1751, PB, 'enwiki 1741–1751; WorldStatesmen 1739–1749', '英文维基作1741—1751年；WorldStatesmen作1739—1749年'),
        ('R015159', 1751, 1785, PB, 'enwiki 1751–1785; WorldStatesmen 1749–1784 (Muhamad II al-Amin); ended Bornu\'s tribute', '英文维基作1751—1785年；WorldStatesmen作1749—1784年（穆罕默德二世·阿明）；停止向博尔努纳贡'),
        ('R015160', 1785, 1806, PB, 'enwiki 1785–1806; WorldStatesmen 1784–1806, rulers.org 1785–1806; killed when Wadai sacked Massenya (1805–1806)', '英文维基作1785—1806年；WorldStatesmen作1784—1806年，rulers.org作1785—1806年；瓦代洗劫马塞尼亚时被杀（1805—1806年）')]:
    chk(BAG, rid, s, e, cert, nen, nzh, MB)
for rid, s, e, nen, nzh in [
        ('R015161', 1806, 1806, 'enwiki and WorldStatesmen 1806 (first time)', '英文维基与WorldStatesmen作1806年（第一次）'),
        ('R015162', 1806, 1807, 'enwiki and WorldStatesmen 1806–1807 (first time); the son placed on the throne by Wadai (investiture: a prince of the house)', '英文维基与WorldStatesmen作1806—1807年（第一次）；瓦代所立之姆邦之子（册封：王族之子）'),
        ('R015163', 1807, 1807, 'enwiki and WorldStatesmen 1807 (second time)', '英文维基与WorldStatesmen作1807年（第二次）'),
        ('R015164', 1807, 1807, 'enwiki and WorldStatesmen 1807 (second time)', '英文维基与WorldStatesmen作1807年（第二次）'),
        ('R015165', 1807, 1807, 'enwiki and WorldStatesmen 1807', '英文维基与WorldStatesmen作1807年'),
        ('R015166', 1807, 1846, 'enwiki and WorldStatesmen 1807–1846 (third time)', '英文维基与WorldStatesmen作1807—1846年（第三次）'),
        ('R015167', 1846, 1858, 'enwiki and WorldStatesmen 1846–1858; received Barth (1852)', '英文维基与WorldStatesmen作1846—1858年；接待巴特（1852年）'),
        ('R015168', 1858, 1870, 'enwiki and WorldStatesmen 1858–1870 (first time); driven from Massenya by Wadai (1870)', '英文维基与WorldStatesmen作1858—1870年（第一次）；为瓦代逐出马塞尼亚（1870年）'),
        ('R015169', 1870, 1871, 'enwiki and WorldStatesmen 1870–1871; set up by Wadai against Abu Sekkin (investiture: a prince of the house)', '英文维基与WorldStatesmen作1870—1871年；瓦代所立以敌阿布·塞金（册封：王族之人）'),
        ('R015170', 1871, 1884, 'enwiki and WorldStatesmen 1871–1884 (second time); Nachtigal with him in 1872', '英文维基与WorldStatesmen作1871—1884年（第二次）；1872年纳赫蒂加尔随之'),
        ('R015171', 1884, 1885, 'enwiki and WorldStatesmen 1884–1885', '英文维基与WorldStatesmen作1884—1885年')]:
    chk(BAG, rid, s, e, CT, nen, nzh, MB, sp=XA, ep=XA)
chk(BAG, 'R015172', 1885, 1885, PB, 'enwiki and WorldStatesmen: regent in 1885', '英文维基与WorldStatesmen：1885年摄政', 'title.regent_shezheng', sp=XA, ep=XA)
chk(BAG, 'R015173', 1885, 1897, CT, 'enwiki 1885–1912 (then under French suzerainty to 1918), WorldStatesmen 1885 – 24 January 1918; the row ends with the polity (1897, R4 a)', '英文维基作1885—1912年（其后于法国宗主下至1918年），WorldStatesmen作1885年—1918年1月24日；本行止于政体终止（1897年，R4 a）', MB, sp=XA, ep=XA)

# --- Wadai: enwiki "List of rulers of Wadai" and "Wadai Sultanate"; WorldStatesmen from 1681
KO = 'title.kolak'
for rid, s, e, cert, nen, nzh in [
        ('R015870', 1635, 1655, PB, 'enwiki 1635–1655; overthrew the Tunjur king Daud (the list: expelled the Tunjur in 1611); not in WorldStatesmen, which begins in 1681', '英文维基作1635—1655年；推翻通朱尔王达伍德（列表：1611年逐通朱尔人）；WorldStatesmen自1681年始列，未载'),
        ('R015871', 1655, 1678, DP, 'enwiki 1655–1678 (also Kharut al-Khabir); not in WorldStatesmen', '英文维基作1655—1678年（亦称哈鲁特·卡比尔）；WorldStatesmen未载'),
        ('R015872', 1678, 1681, DP, 'enwiki 1678–1681 (also Kharif); not in WorldStatesmen', '英文维基作1678—1681年（亦称哈里夫）；WorldStatesmen未载'),
        ('R015873', 1681, 1707, PB, 'enwiki and WorldStatesmen 1681–1707; refused Darfur\'s tribute', '英文维基与WorldStatesmen作1681—1707年；拒向达尔富尔纳贡'),
        ('R015874', 1707, 1747, PB, 'enwiki and WorldStatesmen 1707–1747', '英文维基与WorldStatesmen作1707—1747年'),
        ('R015875', 1747, 1795, PB, 'enwiki and WorldStatesmen 1747–1795 (Joda)', '英文维基与WorldStatesmen作1747—1795年（焦达）'),
        ('R015876', 1795, 1803, PB, 'enwiki and WorldStatesmen 1795–1803', '英文维基与WorldStatesmen作1795—1803年'),
        ('R015877', 1803, 1813, CT, 'enwiki and WorldStatesmen 1803–1813 (Sabun; enwiki text: 1804 – c. 1815, WorldStatesmen: died 1815)', '英文维基与WorldStatesmen作1803—1813年（萨本；英文维基正文作1804年—约1815年，WorldStatesmen：卒于1815年）'),
        ('R015878', 1813, 1813, PB, 'enwiki and WorldStatesmen 1813', '英文维基与WorldStatesmen作1813年'),
        ('R015879', 1813, 1829, PB, 'enwiki and WorldStatesmen 1813–1829', '英文维基与WorldStatesmen作1813—1829年'),
        ('R015880', 1829, 1829, PB, 'enwiki and WorldStatesmen 1829', '英文维基与WorldStatesmen作1829年'),
        ('R015881', 1829, 1835, PB, 'WorldStatesmen 1829–1835; enwiki list 1829–1834', 'WorldStatesmen作1829—1835年；英文维基列表作1829—1834年'),
        ('R015882', 1835, 1838, DP, 'WorldStatesmen 1835 (Adham); enwiki list 1834–1843; the enwiki text has Darfur install Muhammad al-Sharif in the succession dispute of 1838', 'WorldStatesmen作1835年（阿德汉）；英文维基列表作1834—1843年；英文维基正文载达尔富尔于1838年继承之争中立穆罕默德·谢里夫'),
        ('R015883', 1838, 1858, DP, 'enwiki text: installed by Darfur in 1838 (a son of Salih Derret: investiture), soon independent; WorldStatesmen 1835–1858; enwiki list 1843–1858', '英文维基正文：1838年由达尔富尔所立（萨利赫·德雷特之子：册封），旋即独立；WorldStatesmen作1835—1858年；英文维基列表作1843—1858年'),
        ('R015884', 1858, 1874, CT, 'enwiki and WorldStatesmen 1858–1874', '英文维基与WorldStatesmen作1858—1874年'),
        ('R015885', 1874, 1898, CT, 'enwiki 1874–1898; WorldStatesmen 1874 – August 1898', '英文维基作1874—1898年；WorldStatesmen作1874年—1898年8月')]:
    chk(WAD, rid, s, e, cert, nen, nzh, KO, sp=CA if s < 1681 else XA, ep=XA if e >= 1681 else CA)
chk(WAD, 'R015886', 1898, 1901, CT, 'enwiki 1898–1901; WorldStatesmen August 1898 – February 1901', '英文维基作1898—1901年；WorldStatesmen作1898年8月—1901年2月', KO, sp=XA, ep=XA)
chk(WAD, 'R015887', 1901, 1901, PB, 'enwiki list 1901 – December 1901; enwiki "Dud Murra of Wadai": Ali Dinar\'s candidate, deposed by Dud Murra in November 1901, captured and executed June 1902; WorldStatesmen February 1901 – January 1903', '英文维基列表作1901年—1901年12月；英文维基《瓦代之杜德·穆拉》：阿里·迪纳尔所立，1901年11月为杜德·穆拉所废，1902年6月被擒处死；WorldStatesmen作1901年2月—1903年1月', KO, sp=XA, ep=XA, alt_name_en='Ahmad Abu al-Ghazali', alt_name_zh='艾哈迈德·阿布·加扎利')
chk(WAD, 'R015888', 1901, 1909, CT, 'enwiki "Dud Murra of Wadai": deposed Ahmad al-Ghazali in November 1901 (the list: 1902 – 3 June 1909; WorldStatesmen January 1903 – 2 June 1909); lost Abéché in June 1909 and surrendered in 1911 (D3 a)', '英文维基《瓦代之杜德·穆拉》：1901年11月废艾哈迈德·加扎利（列表作1902年—1909年6月3日；WorldStatesmen作1903年1月—1909年6月2日）；1909年6月失阿贝歇，1911年投降（D3 a）', KO, sp=XA, ep=XA, alt_name_en='Muhammad Salih Dud Murra', alt_name_zh='穆罕默德·萨利赫·杜德·穆拉')

# --- Mandara: enwiki table (after Stewart 2006) and WorldStatesmen (sultans from c. 1715)
d.delete_ruler('R014854', reason='Soukda, the founding queen of tradition, is known only from legend (S49 rule 3); the span note keeps the tradition', source=SRC_MAN)
N_DEL += 1
KG, SU = 'title.king', 'title.sultan'
chk(MAN, 'R014855', '', 1600, DP, 'enwiki (Stewart) "?–c. 1600"; not in WorldStatesmen, whose undated kings (Dabara, Ajawa Kossa, Chivakala, Digra) do not match', '英文维基（斯图尔特）作“？—约1600年”；WorldStatesmen未载，其无年代之王（达巴拉、阿贾瓦·科萨、奇瓦卡拉、迪格拉）不相合', KG, sp=UN)
chk(MAN, 'R014856', 1600, 1619, DP, 'enwiki (Stewart) c. 1600 – c. 1619; the war leader whose dynasty began with the conquest of Dulo (c. 1580, enwiki text); not in WorldStatesmen', '英文维基（斯图尔特）作约1600年—约1619年；其王朝始于征服杜洛（约1580年，英文维基正文）之战争首领；WorldStatesmen未载', KG)
chk(MAN, 'R014857', 1619, '', DP, 'enwiki (Stewart) c. 1619 –; installed by Bornu against a Dulo claimant (enwiki text: 1614), a member of Sankre\'s house (investiture); end unknown; not in WorldStatesmen', '英文维基（斯图尔特）作约1619年起；博尔努所立以敌杜洛争位者（英文维基正文：1614年），为桑克雷家族之人（册封）；终年不详；WorldStatesmen未载', KG, ep=UN)
chk(MAN, 'R014858', '', 1715, DP, 'enwiki (Stewart) and WorldStatesmen: to c. 1715; start unknown; Forkl: Bukar Aji\'s predecessor (Degera) was not a king\'s son', '英文维基（斯图尔特）与WorldStatesmen：至约1715年；起年不详；福克尔：布卡尔·阿吉之前任（德格拉）非王子', KG, sp=UN)
chk(MAN, 'R014859', 1715, 1737, PB, 'enwiki and WorldStatesmen c. 1715 – c. 1737; the 25th king, the first sultan; Forkl: introduced Islam in 1723/24', '英文维基与WorldStatesmen作约1715年—约1737年；第二十五代王，首位苏丹；福克尔：1723/24年引入伊斯兰', SU)
chk(MAN, 'R014860', 1737, 1757, PB, 'enwiki and WorldStatesmen c. 1737–1757 (Mahmadi Makirza)', '英文维基与WorldStatesmen作约1737—1757年（马赫马迪·马基尔扎）', SU, ep=XA)
chk(MAN, 'R014861', 1757, 1773, PB, 'enwiki and WorldStatesmen 1757–1773 (T\'Kse Bidi)', '英文维基与WorldStatesmen作1757—1773年（特克塞·比迪）', SU, sp=XA, ep=XA)
chk(MAN, 'R014862', 1773, 1828, CT, 'enwiki and WorldStatesmen 1773–1828; victor over Bornu (1781), drove Adama from Dulo (1809), received Denham (1823)', '英文维基与WorldStatesmen作1773—1828年；胜博尔努（1781年），逐阿达马出杜洛（1809年），接待德纳姆（1823年）', SU, sp=XA, ep=XA)
chk(MAN, 'R014863', 1828, 1842, PB, 'enwiki and WorldStatesmen 1828–1842', '英文维基与WorldStatesmen作1828—1842年', SU, sp=XA, ep=XA)
chk(MAN, 'R014864', 1842, 1894, PB, 'enwiki and WorldStatesmen 1842–1894; Forkl: "Bukaran ArGaana" reigning in 1844', '英文维基与WorldStatesmen作1842—1894年；福克尔：1844年“布卡兰·阿尔加纳”在位', SU, sp=XA, ep=XA)
chk(MAN, 'R014865', 1894, 1902, PB, 'WorldStatesmen 1894–1911 (first time), enwiki 1895–1911; at Mora; the row ends with the polity (German occupation, 1902)', 'WorldStatesmen作1894—1911年（第一次），英文维基作1895—1911年；驻莫拉；本行止于政体终止（德国占领，1902年）', SU, sp=XA, ep=XA)

# --- the Masalit (1884–1919): WorldStatesmen "Dar al-Masalit"; enwiki "Masalit people" (after Kapteijns 1985)
add(MAS, 'Ismail Abd al-Nabi', '伊斯梅尔·阿卜杜勒-纳比', 1884, 1888, PB, 'WorldStatesmen 1884–1889 (a Mahdist prisoner from 1888); enwiki: ousted Hajjam in 1883 and took control of the sultanate', 'WorldStatesmen作1884—1889年（1888年起为马赫迪派囚徒）；英文维基：1883年逐哈贾姆而掌苏丹国', SU, sp=CA, ep=XA)
add(MAS, 'Abu Bakr Ismail', '阿布·巴克尔·伊斯梅尔', 1888, 1903, DP, 'WorldStatesmen 1889–1907; enwiki (after Kapteijns): the sultan captured and executed by Ali Dinar in 1903; fled to Wadai\'s protection from the Mahdists (1895)', 'WorldStatesmen作1889—1907年；英文维基（据卡普泰恩斯）：苏丹1903年为阿里·迪纳尔所擒处死；1895年避马赫迪派投瓦代保护', SU, sp=XA, ep=XA)
add(MAS, 'Taj al-Din Ismail', '塔吉丁·伊斯梅尔', 1903, 1910, DP, 'enwiki: the late sultan\'s brother, drove the Darfur army out (1903), peace with Ali Dinar (1908); WorldStatesmen 1907–1910; killed at Dorothé (November 1910)', '英文维基：故苏丹之弟，逐出达尔富尔军（1903年），与阿里·迪纳尔媾和（1908年）；WorldStatesmen作1907—1910年；战死于多罗泰（1910年11月）', SU, sp=XA, ep=XA)
add(MAS, 'Muhammad Bahr al-Din', '穆罕默德·巴赫尔丁', 1910, 1919, CT, 'WorldStatesmen 1910–1921 (Bahr ad-Din bin Abi Bakr); "Endoka" in the Gazette (1919); ruled to 1951; the row ends with the polity (the Gilani agreement, 1919)', 'WorldStatesmen作1910—1921年（巴赫尔丁·本·阿比·巴克尔）；《伦敦公报》（1919年）作“恩多卡”；在位至1951年；本行止于政体终止（吉拉尼协定，1919年）', SU, sp=XA, ep=XA, alt_name_en='Endoka', alt_name_zh='恩多卡')
# --- Dar al-Kuti (1891–1912): WorldStatesmen "Dar al-Kuti"; enwiki "Dar al Kuti"; frwiki "Mohamed es-Senoussi"
add(DAK, 'Muhammad al-Sanusi', '穆罕默德·萨努西', 1891, 1911, CT, 'WorldStatesmen and enwiki 1890 – 12 January 1911 (installed by Rabih in 1890, V1; the row starts with the polity, 1891); killed by the French', 'WorldStatesmen与英文维基作1890年—1911年1月12日（1890年由拉比赫所立，V1；本行始于政体起始，1891年）；为法国人所杀', SU, sp=CA, ep=XA, alt_name_en='Mohammed es-Senoussi', alt_name_zh='穆罕默德·赛努西')
add(DAK, 'Kamun', '卡蒙', 1911, 1912, CT, 'WorldStatesmen January 1911 – 17 December 1912; enwiki: took the throne, resisted at Ouanda Djallé until it fell (17 December 1912) and went into exile in Sudan', 'WorldStatesmen作1911年1月—1912年12月17日；英文维基：继位，据守万达贾莱至城陷（1912年12月17日），流亡苏丹', SU, sp=XA, ep=XA, alt_name_en='Abdallah Kamun', alt_name_zh='阿卜杜拉·卡蒙')
# --- the Mangbetu (c. 1815–1873): WorldStatesmen "Mangbetu"; Universalis; africanhistoryextra (after Keim)
add(MGB, 'Nabiembali', '纳比恩巴利', 1815, 1859, PB, 'WorldStatesmen 1815–1859; Universalis 1815–1860; Encyclopaedia Africana c. 1815–1860; africanhistoryextra "r. 1800–1859"; killed by his sons', 'WorldStatesmen作1815—1859年；《环球百科》作1815—1860年；《非洲百科》作约1815—1860年；africanhistoryextra作“1800—1859年在位”；为其子所杀', KG, sp=CA, ep=XA)
add(MGB, 'Tuba', '图巴', 1859, 1867, PB, 'WorldStatesmen 1859–1867; africanhistoryextra (Keim): the most powerful of the sons, controlling the core regions (1859–1867)', 'WorldStatesmen作1859—1867年；africanhistoryextra（凯姆）：诸子中最强者，据核心地区（1859—1867年）', KG, sp=XA, ep=XA)
add(MGB, 'Mbunza', '姆本扎', 1867, 1873, CT, 'WorldStatesmen 1867–1873; Schweinfurth at his court (1870; Universalis: 1869, "Bunza"); son of Tuba (Biographie coloniale belge "Nenzima"); killed in 1873', 'WorldStatesmen作1867—1873年；施魏因富特至其宫廷（1870年；《环球百科》作1869年，“本扎”）；图巴之子（《比利时殖民传记》“嫩齐马”条）；1873年被杀', KG, sp=XA, ep=XA, alt_name_en='Munza', alt_name_zh='蒙扎')


# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=CA, ep=CA):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Bagirmi
A(BAG, 'government_type', 'gov.mon', '', 1522, 1897, 'Mbangs of the Kenga house with the queen mother (magira) and great officials (the maladonoge); tributaries governed by ngars', '肯加家族之姆邦，有王太后（马吉拉）与大臣（马拉多诺格）；属地由恩加尔治理', cert=CT, ep=XA)
A(BAG, 'language', 'lang.bagirmi', 'official', 1522, 1897, 'Bagirmi (Barma), the language of the court and the core', '巴吉尔米语（巴尔马语），宫廷与核心地区之语言', cert=CT, ep=XA)
A(BAG, 'language', 'lang.classical_arabic', 'official', 1568, 1897, 'Arabic of the Muslim court and its scholars (Barth\'s Fulani scholar at Massenya)', '穆斯林宫廷及其学者之阿拉伯语（巴特于马塞尼亚所遇之富拉尼学者）', primary=F, ep=XA)
A(BAG, 'ethnic_group', 'eth.bagirmi', 'ruling', 1522, 1897, 'The Barma (Bagirmi) house; Fula, Kanuri and Shuwa Arabs among the subjects', '巴尔马（巴吉尔米）王族；臣民中有富拉尼、卡努里与舒瓦阿拉伯人', cert=CT, ep=XA)
A(BAG, 'religion', 'rel.african_traditional', 'official', 1522, 1568, 'Traditional religion before Abdallah\'s conversion', '阿卜杜拉皈依前之传统宗教', cert=DP)
A(BAG, 'religion', 'rel.sunni_islam', 'official', 1568, 1897, 'Islam at court from Abdallah (1568–1608); most of the population kept traditional religions', '阿卜杜拉（1568—1608年）起宫廷奉伊斯兰；多数人口仍奉传统宗教', primary=F, ep=XA)
A(BAG, 'capital', 'place.massenya', 'seat', 1522, 1893, 'Massenya, with a palace and mosque of stone (15,000 people in 1850); burnt by Rabih (1893)', '马塞尼亚，有石砌宫殿与清真寺（1850年1.5万人）；1893年为拉比赫所焚', cert=CT, ep=XA)
# Wadai
A(WAD, 'government_type', 'gov.mon', '', 1635, 1909, 'Kolaks of the house of Abd al-Karim with a council of title-holders (aqids, kamkolaks) governing the provinces', '阿卜杜勒·卡里姆家族之科拉克，与诸爵（阿吉德、坎科拉克）会议共治诸省', cert=CT, ep=XA)
A(WAD, 'language', 'lang.maba', 'official', 1635, 1909, 'Maba, the language of the ruling people', '马巴语，统治民族之语言', cert=CT, ep=XA)
A(WAD, 'language', 'lang.classical_arabic', 'official', 1635, 1909, 'Arabic of the court, the chancery and the Senussi trade', '宫廷、文书与赛努西贸易之阿拉伯语', primary=F, ep=XA)
A(WAD, 'ethnic_group', 'eth.maba', 'ruling', 1635, 1909, 'The Maba, who dominated the administration of a many-peopled kingdom', '马巴人，主导多民族王国之行政', cert=CT, ep=XA)
A(WAD, 'religion', 'rel.sunni_islam', 'official', 1635, 1909, 'Islam the state religion from Abd al-Karim; the Senussi order from the 1840s; traditional practices common', '阿卜杜勒·卡里姆起伊斯兰为国教；1840年代起赛努西教团；传统习俗普遍', cert=CT, ep=XA)
A(WAD, 'capital', 'place.ouara', 'seat', 1635, 1850, 'Wara (Ouara), Abd al-Karim\'s capital', '瓦拉，阿卜杜勒·卡里姆之都', cert=PB)
A(WAD, 'capital', 'place.abeche', 'seat', 1850, 1909, 'Abéché, the capital from Muhammad al-Sharif', '阿贝歇，穆罕默德·谢里夫起为都', cert=PB, primary=F, ep=XA)
# Mandara
A(MAN, 'government_type', 'gov.mon', '', 1500, 1902, 'Kings and from c. 1715 sultans of the Wandala, with titled officials and tributary chiefdoms', '万达拉之王，约1715年起称苏丹，有封号官员与纳贡酋邦', ep=XA)
A(MAN, 'language', 'lang.mandara', 'official', 1500, 1902, 'Wandala (Mandara), Chadic', '万达拉语（曼达拉语），乍得语族', cert=CT, ep=XA)
A(MAN, 'language', 'lang.classical_arabic', 'official', 1715, 1902, 'Arabic of the Muslim court\'s chronicles (Forkl)', '穆斯林宫廷编年史之阿拉伯语（福克尔）', primary=F, ep=XA)
A(MAN, 'ethnic_group', 'eth.mandara', 'ruling', 1500, 1902, 'The Wandala', '万达拉人', cert=CT, ep=XA)
A(MAN, 'religion', 'rel.african_traditional', 'official', 1500, 1715, 'Traditional religion before Bukar Aji', '布卡尔·阿吉以前之传统宗教', cert=PB)
A(MAN, 'religion', 'rel.sunni_islam', 'official', 1715, 1902, 'Islam from Bukar Aji (1723/24, Forkl), spreading through the 18th century', '布卡尔·阿吉起奉伊斯兰（1723/24年，福克尔），18世纪间传布', primary=F, ep=XA)
A(MAN, 'capital', 'place.dulo', 'seat', 1580, 1893, 'Dulo, taken c. 1580; seized briefly by Adama (1809); lost in the 1890s', '杜洛，约1580年取之；1809年曾为阿达马短暂攻占；1890年代失之', cert=PB)
A(MAN, 'capital', 'place.mora_cameroon', 'seat', 1893, 1902, 'Mora, the sultans\' seat after Dulo', '莫拉，失杜洛后苏丹之驻地', cert=PB, primary=F, ep=XA)
# Masalit
A(MAS, 'government_type', 'gov.mon', '', 1884, 1919, 'Sultans of Ismail\'s house in the Sudanic tradition, with district chiefs (firsha)', '苏丹地区传统之伊斯梅尔家族苏丹，有地区酋长（菲尔沙）', cert=CT, ep=XA)
A(MAS, 'language', 'lang.masalit', 'official', 1884, 1919, 'Masalit (Maban); Arabic widely known', '马萨利特语（马班语系）；阿拉伯语通行', cert=CT, ep=XA)
A(MAS, 'ethnic_group', 'eth.masalit', 'ruling', 1884, 1919, 'The Masalit', '马萨利特人', cert=CT, ep=XA)
A(MAS, 'religion', 'rel.sunni_islam', 'official', 1884, 1919, 'Islam; the founder a faqih, the sultans long close to Mahdism (Kapteijns)', '伊斯兰；开国者为法基赫，诸苏丹久近马赫迪主义（卡普泰恩斯）', cert=CT, ep=XA)
# Dar al-Kuti
A(DAK, 'government_type', 'gov.mon', '', 1891, 1912, 'A sultan with his slave soldiers and Muslim merchant community at the tata', '苏丹与其奴隶兵及塔塔之穆斯林商人社群', ep=XA)
A(DAK, 'language', 'lang.arabic', 'official', 1891, 1912, 'Arabic of the court and the trans-Saharan traders', '宫廷与跨撒哈拉商人之阿拉伯语', ep=XA)
A(DAK, 'religion', 'rel.sunni_islam', 'official', 1891, 1912, 'Islam; al-Sanusi a member of the Sanusiyya; his subjects mostly Banda and others of traditional religion', '伊斯兰；萨努西为赛努西教团成员；臣民多为奉传统宗教之班达等族', cert=CT, ep=XA)
A(DAK, 'capital', 'place.ndele', 'seat', 1896, 1911, 'The tata of Ndélé after Chá was destroyed (1894) and two itinerant years', '沙城被毁（1894年）并流动两年后之恩代莱塔塔', cert=CT, ep=XA)
# Mangbetu
A(MGB, 'government_type', 'gov.mon', '', 1815, 1873, 'A king of the Mabiti line ruling conquered peoples through his sons and kin', '马比蒂系之王经其诸子与亲族统治被征服诸族', ep=XA)
A(MGB, 'language', 'lang.mangbetu', 'official', 1815, 1873, 'Mangbetu (Central Sudanic), with much Bantu vocabulary', '曼贝图语（中苏丹语系），多班图借词', cert=CT, ep=XA)
A(MGB, 'ethnic_group', 'eth.mangbetu', 'ruling', 1815, 1873, 'The Mangbetu aristocracy over Madi, Bangba, Mayogo and other peoples', '曼贝图贵族统治马迪、班巴、马约戈等族', cert=CT, ep=XA)
A(MGB, 'religion', 'rel.african_traditional', 'official', 1815, 1873, 'Traditional religion and sacred kingship', '传统宗教与神圣王权', cert=CT, ep=XA)

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (BAG, 'alternative', 'Kingdom of Baguirmi', '巴吉尔米王国', 1522, 1897, 'The French form (Royaume du Baguirmi)', '法文名（巴吉尔米王国）'),
        (WAD, 'alternative', 'Ouaddaï', '瓦代', 1635, 1909, 'The French form (royaume du Ouaddaï)', '法文名（瓦代王国）'),
        (MAN, 'alternative', 'Wandala', '万达拉', 1500, 1902, 'The people\'s own name for the kingdom', '其民族对该国之自称'),
        (MAN, 'historiographic', 'Medra', '梅德拉', 1500, 1580, 'Leo Africanus\'s name (1526)', '非洲人利奥之称（1526年）'),
        (MAS, 'alternative', 'Dar Masalit', '达尔马萨利特', 1884, 1919, 'The land of the Masalit', '马萨利特人之地'),
        (DAK, 'alternative', 'Dar el-Kouti', '达尔库提', 1891, 1912, 'The French form', '法文名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W):
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', asrc, DP, pen, pzh)
def G(a, ay, yrs_, name, zname, p, py, pen, pzh):
    return (a, ay, 'gis', CLIO, PB, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{zname}”{yrs_}年', p, py, 'estimate', W, DP, pen, pzh)
SAV = ('the savanna south-east of Lake Chad, about 3–5 per km²; no census', '乍得湖东南之稀树草原，每平方公里约3—5人；无普查')
WDP = ('Wadai and its provinces, about 2–3 per km² over the whole; no census', '瓦代及其诸省，全境每平方公里约2—3人；无普查')
MNT = ('the Mandara Mountains and plains, about 8–10 per km²; no census', '曼达拉山区及平原，每平方公里约8—10人；无普查')
WA = ('Wadai Empire', 'Wadai Empire')
MEAS = {
    BAG: [E(30, 1540, 'Massenya and the chiefdoms around it', '马塞尼亚及其周围酋邦', 0.15, 1540, *SAV),
          E(50, 1600, 'the core with its tributaries under Bornu\'s suzerainty', '博尔努宗主下之核心与属地', 0.25, 1600, *SAV),
          E(150, 1700, 'to Lake Chad and up the Chari (the legacy figure; enwiki infobox about 181 thousand km² at its height)', '北及乍得湖、沿沙里河上溯（旧有数字；英文维基信息框极盛时约18.1万平方公里）', 0.6, 1700, *SAV),
          E(140, 1780, 'the same lands, its tributaries falling away', '疆土大致同前，属地渐失', 0.6, 1780, *SAV),
          E(100, 1850, 'the core under Wadai (Barth)', '瓦代治下之核心（巴特）', 0.5, 1850, 'Massenya 15,000 in 1850 (enwiki); frwiki cites Barth\'s 1.5 million as an upper figure', '1850年马塞尼亚1.5万人（英文维基）；法文维基引巴特150万为上限'),
          E(80, 1880, 'the core after the Wadai sack', '瓦代洗劫后之核心', 0.4, 1880, 'war, flight and drought (frwiki)', '战乱、逃亡与干旱（法文维基）'),
          E(40, 1895, 'the south held by Gawrang II', '高朗二世所据之南方', 0.2, 1895, 'the people scattered by Rabih\'s war', '拉比赫之战使人口离散')],
    WAD: [G(279.0, 1650, '1636–1894', *WA, 0.3, 1650, *WDP),
          G(279.0, 1700, '1636–1894', *WA, 0.4, 1700, *WDP),
          G(279.0, 1780, '1636–1894', *WA, 0.5, 1780, *WDP),
          G(279.0, 1810, '1636–1894', *WA, 0.7, 1810, *WDP),
          G(279.0, 1820, '1636–1894', *WA, 0.6, 1820, *WDP),
          G(279.0, 1850, '1636–1894', *WA, 0.7, 1850, *WDP),
          G(279.0, 1880, '1636–1894', *WA, 0.8, 1880, *WDP),
          G(278.6, 1905, '1905–1910', *WA, 0.7, 1905, *WDP)],
    MAN: [E(5, 1526, 'the kingdom of "Medra" in the mountains', '山区之“梅德拉”王国', 0.05, 1526, *MNT),
          E(10, 1650, 'Dulo and the plains to its north', '杜洛及其北方平原', 0.1, 1650, *MNT),
          E(15, 1750, 'the sultanate with its first tributaries', '苏丹国连同其初期属地', 0.15, 1750, *MNT),
          E(35, 1800, 'with some 15 tributary chiefdoms (the legacy figure)', '连同约十五纳贡酋邦（旧有数字）', 0.3, 1800, *MNT),
          E(15, 1850, 'the core after the tributaries\' risings', '附庸叛离后之核心', 0.15, 1850, *MNT),
          E(5, 1898, 'Mora and the country around it', '莫拉及其周围', 0.05, 1898, *MNT)],
    MAS: [E(25, 1890, 'Dar Masalit between Wadai and Darfur', '瓦代与达尔富尔之间之达尔马萨利特', 0.15, 1890, 'no published figure; about 6 per km²', '无公开数字；每平方公里约6人'),
          E(25, 1905, 'the same lands', '疆土同前', 0.15, 1905, 'no published figure; about 6 per km²', '无公开数字；每平方公里约6人'),
          E(25, 1915, 'the same lands', '疆土同前', 0.15, 1915, 'no published figure; about 6 per km²', '无公开数字；每平方公里约6人')],
    DAK: [E(100, 1905, 'Dar al-Kuti and the raided lands to its south ("much of the modern Central African Republic" in its sphere, enwiki)', '达尔库提及其南方受劫掠之地（其势力范围“及今中非共和国大部”，英文维基）', 0.08, 1905,
            'Ndélé and the settled captives (Cordell, after Julien); the raided lands depopulated', '恩代莱及安置之俘虏（科德尔据朱利安）；受劫掠之地人口锐减'),
          E(30, 1912, 'the east around Ouanda Djallé', '万达贾莱周围之东部', 0.02, 1912, 'Kamun\'s followers', '卡蒙之部众')],
    MGB: [E(20, 1840, 'the Mangbetu core with the conquered Madi, Bangba and Mayogo lands', '曼贝图核心连同被征服之马迪、班巴与马约戈之地', 0.3, 1840, 'no figure; Schweinfurth\'s estimate of about a million is for the whole Mangbetu country', '无数字；施魏因富特约百万之估计系指整个曼贝图地区'),
          E(10, 1870, 'Tuba\'s and Mbunza\'s core', '图巴与姆本扎之核心', 0.2, 1870, '"thousands of subjects" at Mbunza\'s court (Encyclopedia.com)', '姆本扎宫廷“臣民数千”（Encyclopedia.com）')]}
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
d.set_crosswalk(WAD, 'Wadai Empire', relation='same', wikidata='Q1132786', source=CLIO,
                note_en='Snapshots 1636–1910 (279.0, 278.6, 278.9, 278.6 thousand km²); the data runs 1635–1909 (date_check: end −1, the data ends at the fall of Abéché, D3 a)',
                note_zh='快照1636—1910年（27.90万、27.86万、27.89万、27.86万平方公里）；本数据为1635—1909年（date_check：终止−1，本数据止于阿贝歇陷落，D3 a）')

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', CA); kw.setdefault('end_precision', CA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=XA, end_precision=XA)
ev('Wadai conquest of Bagirmi', '瓦代征服巴吉尔米', 'evt.invasion', 1805, 1805, [(BAG, 'affected', PH_), (WAD, 'party', '')],
   'Kolak Sabun of Wadai invaded Bagirmi, sacked Massenya, killed the mbang Gawrang I and his family and carried off some 20,000 captives; he placed the mbang\'s son Burkomanda on the throne and made Bagirmi a tributary.',
   '瓦代科拉克萨本入侵巴吉尔米，洗劫马塞尼亚，杀姆邦高朗一世及其家人，掳约两万人；立姆邦之子布尔科曼达为王，使巴吉尔米成为纳贡国。', X2(SRC_BAG, SRC_WAD))
ev('Darfur installation of Muhammad al-Sharif in Wadai', '达尔富尔于瓦代立穆罕默德·谢里夫', 'evt.succession', 1838, 1838, [(WAD, 'affected', PH_), (DAR, 'party', '')],
   'In a disputed succession Darfur put Muhammad al-Sharif, a son of the kolak Salih Derret, on the throne of Wadai in return for tribute; he soon threw off Darfur\'s claim.',
   '于继承之争中，达尔富尔立科拉克萨利赫·德雷特之子穆罕默德·谢里夫为瓦代之君以换取贡赋；其旋即摆脱达尔富尔之宗主要求。', SRC_WAD, certainty=DP)
ev('Wadai sack of Kukawa', '瓦代洗劫库卡瓦', 'evt.invasion', 1846, 1846, [(WAD, 'party', ''), (KB, 'affected', '')],
   'Muhammad al-Sharif of Wadai invaded Bornu during its civil war of 1846 and sacked the shehus\' capital Kukawa before withdrawing.',
   '瓦代之穆罕默德·谢里夫于博尔努1846年内战中入侵，洗劫谢胡之都库卡瓦后撤回。', SRC_WAD, **XEX)
ev('Wadai sack of Massenya', '瓦代洗劫马塞尼亚', 'evt.siege', 1870, 1871, [(BAG, 'affected', PH_), (WAD, 'party', '')],
   'Kolak Ali of Wadai besieged Massenya, breaching its walls with a gunpowder mine, drove out the mbang Abu Sekkin and set up Abd ar-Rahman; Abu Sekkin held out in the south and returned in 1871.',
   '瓦代科拉克阿里围攻马塞尼亚，以火药地雷炸开城墙，逐姆邦阿布·塞金，立阿卜杜勒-拉赫曼；阿布·塞金据南方，1871年复位。', X2(SRC_BAG, SRC_WAD))
ev('Rabih\'s sack of Massenya', '拉比赫洗劫马塞尼亚', 'evt.invasion', 1893, 1893, [(BAG, 'affected', PH_), (RAB, 'party', '')],
   'After besieging the mbang Gawrang II, Rabih az-Zubayr took and burnt Massenya on his way to Bornu; Gawrang withdrew to the south and appealed to the French.',
   '拉比赫·祖拜尔围困姆邦高朗二世后，于进军博尔努途中攻取并焚毁马塞尼亚；高朗退往南方并求援于法国。', X2(SRC_BAG, 'enwiki_kanem_bornu_g14b1'))
ev('Franco-Bagirmi protectorate treaty', '法国—巴吉尔米保护条约', 'evt.treaty', 1897, 1897, [(BAG, 'party', EN_), (FRA3, 'party', '')],
   'Mbang Abd ar-Rahman Gawrang II signed a treaty with Émile Gentil placing Bagirmi under French protection (20 September 1897 in WorldStatesmen, 20 October in frwiki); a French resident joined his court, and Bagirmi\'s forces fought beside the French against Rabih.',
   '姆邦阿卜杜勒-拉赫曼·高朗二世与埃米尔·让蒂订约，置巴吉尔米于法国保护之下（WorldStatesmen作1897年9月20日，法文维基作10月20日）；法国驻扎官入驻其宫廷，巴吉尔米军随法军对拉比赫作战。', SRC_BAG, **XEX)
ev('French capture of Abéché', '法国攻取阿贝歇', 'evt.invasion', 1909, 1909, [(WAD, 'affected', EN_), (FRA3, 'party', '')],
   'A French column of 180 men under Captain Fiegenschuh occupied Abéché (2 or 12 June 1909); France proclaimed Wadai French territory and installed Adam Asil as kolak, while Dud Murra withdrew to Kapka.',
   '菲根舒上尉所率180人之法军纵队占领阿贝歇（1909年6月2日或12日）；法国宣布瓦代为法国领土，立阿当·阿西勒为科拉克，杜德·穆拉退往卡普卡。', SRC_WAD, start_month='6', **XEX)
ev('Bornu installation of Aldawa Nanda in Mandara', '博尔努于曼达拉立阿尔达瓦·南达', 'evt.succession', 1614, 1614, [(MAN, 'affected', ''), (KB, 'party', '')],
   'When a faction of Dulo tried to seize the throne of Mandara, the mai of Bornu supported Aldawa Nanda of Sankre\'s house and installed him as king (enwiki: 1614; its table: c. 1619), gaining an influential position in Mandara.',
   '杜洛一派图夺曼达拉王位时，博尔努之迈支持桑克雷家族之阿尔达瓦·南达并立之为王（英文维基：1614年；其表作约1619年），由此于曼达拉取得影响地位。', X2(SRC_MAN, 'enwiki_kanem_bornu_g14b1'), certainty=DP)
ev('Adama\'s jihad against Mandara', '阿达马对曼达拉之圣战', 'evt.invasion', 1809, 1809, [(MAN, 'affected', ''), (SOK, 'party', '')],
   'Modibo Adama, the flag-bearer of Usman dan Fodio\'s jihad, attacked Mandara and briefly seized Dulo; the Mandara counter-attack drove him out, and Bornu allied with Mandara against the Fulani.',
   '乌斯曼·丹·福迪奥圣战之旗手莫迪博·阿达马进攻曼达拉并短暂攻占杜洛；曼达拉反击将其逐出，博尔努遂与曼达拉结盟以抗富拉尼人。', SRC_MAN)
ev('German occupation of Mandara', '德国占领曼达拉', 'evt.annexation', 1902, 1902, [(MAN, 'affected', EN_), (GER, 'party', '')],
   'German troops advancing into northern Kamerun after the fall of Rabih\'s state occupied Mora and brought the Mandara sultanate under German rule (1902).',
   '拉比赫之国灭亡后，德军进入北喀麦隆，占领莫拉，使曼达拉苏丹国归德国统治（1902年）。', SRC_MAN)
ev('Battle of Dorothé', '多罗泰之战', 'evt.battle', 1910, 1910, [(MAS, 'party', PH_), (FRA3, 'party', '')],
   'A French column under Colonel Maillard attacked the Masalit; Sultan Taj al-Din and Maillard were both killed (November 1910), and Taj al-Din\'s successor Bahr al-Din made peace with France.',
   '马亚尔上校所率法军纵队进攻马萨利特人；苏丹塔吉丁与马亚尔皆阵亡（1910年11月），塔吉丁之继任者巴赫尔丁与法国媾和。', SRC_MAS, start_month='11', **XEX)
ev('Gilani agreement', '吉拉尼协定', 'evt.treaty', 1919, 1919, [(MAS, 'party', EN_), (FRA3, 'party', '')],
   'An agreement between Sultan Bahr al-Din of Dar Masalit and the French, witnessed by the Sudan Government, by which Geneina and most of Dar Masalit passed under the Anglo-Egyptian Sudan at the end of 1919; the incorporation was completed in 1922.',
   '达尔马萨利特苏丹巴赫尔丁与法国订立、由苏丹政府见证之协定，据之吉尼纳与达尔马萨利特大部于1919年末归英埃苏丹；1922年完成并入。', SRC_MAS)
ev('Destruction of the Crampel mission', '克朗佩尔使团之覆灭', 'evt.battle', 1891, 1891, [(DAK, 'party', ST_)],
   'Muhammad al-Sanusi had the French explorer Paul Crampel killed (9 April 1891) and soon attacked Biscarrat\'s column; the captured arms freed him from dependence on Rabih.',
   '穆罕默德·萨努西命人杀法国探险家保罗·克朗佩尔（1891年4月9日），旋袭比斯卡拉纵队；所获军械使其摆脱对拉比赫之依附。', SRC_DAK, start_month='4', start_day='9', **XEX)
ev('Fall of Ouanda Djallé', '万达贾莱陷落', 'evt.siege', 1912, 1912, [(DAK, 'affected', EN_), (FRA3, 'party', '')],
   'Captain Souclier took Ouanda Djallé (17 December 1912), where Kamun, al-Sanusi\'s son, had held out since his father\'s death; Kamun fled to the Sudan and Dar al-Kuti became a circonscription of Ubangi-Shari.',
   '苏克利耶上尉攻取万达贾莱（1912年12月17日），萨努西之子卡蒙自其父死后据守于此；卡蒙逃往苏丹，达尔库提成为乌班吉—沙里之一区。', SRC_DAK, start_month='12', start_day='17', **XEX)
ev('Revolt against Nabiembali', '反纳比恩巴利之叛', 'evt.revolt', 1859, 1859, [(MGB, 'affected', PH_)],
   'The sons whom Nabiembali had set over their mothers\' peoples rose against him and killed him (1859); Tuba held the core of the Mangbetu kingdom while his brothers ruled semi-independent kingdoms.',
   '纳比恩巴利所立分治其母族之诸子叛而杀之（1859年）；图巴据曼贝图王国核心，其兄弟分治半独立王国。', SRC_MGB)
ev('Death of Mbunza', '姆本扎之死', 'evt.battle', 1873, 1873, [(MGB, 'affected', EN_)],
   'Mbunza, the Mangbetu king visited by Schweinfurth, was killed in 1873 in the wars involving the Khartoum traders and his kinsman Niangara, and the kingdom divided among branches of the house.',
   '施魏因富特所访之曼贝图王姆本扎于1873年在涉及喀土穆商人及其族人尼安加拉之战中被杀，王国为王族诸支分据。', SRC_MGB, certainty=DP)

d.link_event('E06310', MAS, 'affected', 'phase', note_en='Ali Dinar\'s restored Darfur claimed the frontier states; the Masalit wars with Darfur began', note_zh='阿里·迪纳尔复建之达尔富尔主张对边境诸国之宗主权；马萨利特与达尔富尔之战由此开始', source=SRC_MAS)

# ------------------------------------------------------------------ 10. records (exclusions.csv): X1249 passed (D2 a); new records
d.delete_exclusion('X1249', reason='S316 D2 a: re-tested and added as the Masalit Sultanate, 1884–1919 (W12)', source=SRC_MAS)
for r_ in d.t['retired_ids']:
    if r_['id'] == 'X1249' and not r_['reason_zh']:
        r_['reason_zh'] = 'S316 D2 a：重检后增补为马萨利特苏丹国，1884—1919年（W12）'
        d._touch('retired_ids')
XS = []
def X(**kw):
    XS.append(d.add_exclusion(**kw))
X(name_en='Kingdom of Logone (Lagwan) and the southern Kotoko towns (c. 1570–1893)', name_zh='洛贡（拉格万）王国及科托科南部诸城（约1570—1893年）', start=1570, end=1893,
  start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i4', related_polity_id=KB, source=';'.join((W, MDW, WSO, IND)),
  reason_en='Tested on I4 and V1–V3 (S314 C011): the southern Kotoko confederation under the mra of Logone formed against Bornu\'s expansion after Idris '
            'Alooma; Logone-Birni (founded c. 1700) was a walled town of 12–15,000 people, neutral in the Bornu–Bagirmi wars (Denham 1824), tributary to Bornu '
            'from about 1830 and in the 1870s allied with Makari for the shehu against Bagirmi (Nachtigal); Rabih took it in 1893. WorldStatesmen lists Brua '
            'Miara (c. 1700) and fifteen undated rulers before Ma Salih IV (d. c. 1820) and Yusuf (d. c. 1850), and dates the sultans again only from c. 1869: '
            'no succession of two dated rulers before the 19th century (I4), as Yao (X1375) and Nikki (X1289) (S316)',
  reason_zh='依I4与V1—V3检验（S314 C011）：伊德里斯·阿卢马之后为抗博尔努扩张而成之洛贡姆拉治下科托科南部联盟；洛贡—比尔尼（约1700年建）为1.2万至1.5万人之筑城城镇，'
            '于博尔努—巴吉尔米之战中中立（德纳姆1824年），约1830年起向博尔努纳贡，1870年代与马卡里同为谢胡抗巴吉尔米（纳赫蒂加尔）；1893年为拉比赫所取。WorldStatesmen列'
            '布鲁阿·米阿拉（约1700年）及马·萨利赫四世（约卒于1820年）与优素福（约卒于1850年）以前之十五位无年代统治者，至约1869年方再有年代：19世纪以前无两位有年代之相继统治者'
            '（I4），同亚奥（X1375）与尼基（X1289）（S316）')
X(name_en='Northern Kotoko towns under Bornu (Makari, Afade, Kousseri, Goulfey and others, c. 1570–1893)', name_zh='博尔努治下之科托科北部诸城（马卡里、阿法德、库塞里、古尔费等，约1570—1893年）',
  start=1570, end=1893, start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i5_v3', related_polity_id=KB, source=';'.join((W, MDW, IND)),
  reason_en='Tested on V3 (S314 C011): Idris Alooma\'s armies captured the king of Kousseri and made his town a vassal (1560s–1570s); the northern '
            'confederation under Makari stayed under Bornu\'s suzerainty and joined its campaigns, and in the 1870s Goulfey, Kousseri and Wulki took the side of '
            'Bornu\'s rival shehu or of Bagirmi in Bornu\'s and Bagirmi\'s wars (Nachtigal, after africanhistoryextra); none is shown making war or treaties on its '
            'own account. Goulfey\'s "great sultanate" allied with the French (c. 1900) falls after Rabih\'s conquest (S316)',
  reason_zh='依V3检验（S314 C011）：伊德里斯·阿卢马之军俘库塞里王并使其城为附庸（1560—1570年代）；马卡里所领北部联盟仍在博尔努宗主之下并随其出征，1870年代古尔费、库塞里与'
            '武尔基于博尔努与巴吉尔米之战中分附博尔努敌对之谢胡或巴吉尔米（纳赫蒂加尔，据africanhistoryextra）；无一显示自主交战或订约。古尔费与法国结盟之“大苏丹国”（约1900年）'
            '在拉比赫征服之后（S316）')
X(name_en='Border sultanates of Dar Sila, Dar Tama and Dar Qimr (c. 1700–1916)', name_zh='边境苏丹国达尔西拉、达尔塔马与达尔吉姆尔（约1700—1916年）', start=1700, end=1916,
  start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i4', related_polity_id=WAD, source=';'.join((W, NBW, BGW, WSO)),
  reason_en='Tested on I4 and V1 (S314 C019): the Daju "wandering sultanate" of Dar Sila (Goz Beïda) lists fourteen sultans without dates (enwiki), Dar Tama '
            'has no list in the sources read, and WorldStatesmen dates the sultans of Dar Qimr only from 1879; all three were tributaries disputed between Wadai '
            'and Darfur, and in 1910 Ali Dinar, Dud Murra and Taj al-Din replaced the rulers of Dar Tama and Dar Qimr that France had set up (V1) ("Dud Murra of '
            'Wadai"). No succession of two dated rulers before the late 19th century (I4) (S316)',
  reason_zh='依I4与V1检验（S314 C019）：达尔西拉（戈兹贝达）达朱人之“游动苏丹国”列十四位无年代苏丹（英文维基），达尔塔马于所读资料中无王表，WorldStatesmen仅自1879年起为达尔'
            '吉姆尔苏丹系年；三者皆为瓦代与达尔富尔相争之纳贡国，1910年阿里·迪纳尔、杜德·穆拉与塔吉丁更换法国所立之达尔塔马与达尔吉姆尔统治者（V1）（《瓦代之杜德·穆拉》）。'
            '19世纪末以前无两位有年代之相继统治者（I4）（S316）')
X(name_en='Sultanate of Dar Runga (c. 1800–1890)', name_zh='达尔伦加苏丹国（约1800—1890年）', start=1800, end=1890, start_precision=CA, end_precision=XA,
  region_id='reg.central_africa', outcome='i4', related_polity_id=WAD, source=';'.join((W, NBW, WSO)),
  reason_en='Tested on I4 and V1 (S314 C035): the military frontier between the Azoum and the Aouk, a tributary of Wadai, whose kolak sent Djougoultoum there '
            'and named the governors of its province Dar al-Kuti; only one sultan (Boker, c. 1830) is named, without dates, until Rabih annexed it to Dar al-Kuti '
            '(1890) (enwiki "Sultanate of Dar Runga", "Dar al Kuti"). No dated succession (I4) (S316)',
  reason_zh='依I4与V1检验（S314 C035）：阿祖姆河与阿乌克河之间之军事边区，瓦代之纳贡国，其科拉克遣朱古尔图姆至此并任命其属省达尔库提之总督；仅一位苏丹（博凯尔，约1830年）'
            '有名而无年代，至拉比赫将其并入达尔库提（1890年）（英文维基《达尔伦加苏丹国》《达尔库提》）。无有年代之继承（I4）（S316）')
X(name_en='Bandia sultanates of the Mbomou: Bangassou, Rafai and Zemio (c. 1780–1894)', name_zh='姆博穆河之班迪亚诸苏丹国：班加苏、拉法伊与泽米奥（约1780—1894年）', start=1780, end=1894,
  start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i4', related_polity_id=MGB, source=';'.join((W, NBW, WSO, IND)),
  reason_en='Tested on I4 and V3 (S314 C031; R4 a): the Bandia houses of the Nzakara and Zande are dated by generations before their conquering sultans '
            '(WorldStatesmen: chiefs of Bangassou c. 1780 – c. 1878, of Rafai c. 1800 – c. 1875, of Zemio c. 1830 – c. 1872). The sultans Rafai and Zemio served '
            'the Egyptian government of the Bahr al-Ghazal until 1884, and the Congo Free State took Bangassou (14 June 1890), Rafai (8 April 1892) and Zemio (11 '
            'December 1894, with a resident at his court) under its protection, France following in 1894–1909. Each sovereign span holds one dated ruler only: no '
            'succession of two dated rulers (I4). Bangassou\'s 2,500 firearms and wars with Rabih\'s and the Mahdists\' raiders are in the note (S316)',
  reason_zh='依I4与V3检验（S314 C031；R4 a）：恩扎卡拉与赞德之班迪亚诸家族于其征服苏丹以前皆以世代推年（WorldStatesmen：班加苏诸酋约1780—约1878年，拉法伊约1800—约1875年，'
            '泽米奥约1830—约1872年）。苏丹拉法伊与泽米奥至1884年为埃及加扎勒河政府效力，刚果自由邦将班加苏（1890年6月14日）、拉法伊（1892年4月8日）与泽米奥（1894年12月11日，'
            '有驻扎官驻其宫廷）置于保护之下，法国于1894—1909年继之。每一主权时期仅一位有年代之统治者：无两位有年代之相继统治者（I4）。班加苏之2500支火器及其与拉比赫及马赫迪派'
            '劫掠者之战见注（S316）')
X(name_en='Zande kingdoms of the Vungara in the Uele (Wando, Ndoruma and others, c. 1800–1895)', name_zh='韦莱河流域冯加拉之赞德诸王国（万多、恩多鲁马等，约1800—1895年）', start=1800, end=1895,
  start_precision=CA, end_precision=XA, region_id='reg.central_africa', outcome='i4', related_polity_id=MGB, source=';'.join((W, NBW)),
  reason_en='Tested on I4 (S314 C033): the Vungara princes divided the Zande lands into some fifteen kingdoms at once, the sons of each king fighting for the '
            'succession and founding kingdoms of their own (enwiki "Azande people"); the kingdoms in the Congo appear in the travellers\' records only from the '
            '1860s–1880s, each with one dated ruler, and no list in the sources read gives a dated succession (I4). The kingdoms centred in South Sudan (Gbudwe at '
            'Yambio) go to G15 (S316)',
  reason_zh='依I4检验（S314 C033）：冯加拉诸王子同时将赞德地区分为约十五王国，每王之子争位并自立王国（英文维基《阿赞德人》）；刚果境内诸王国仅自1860—1880年代见于旅行者记载，'
            '各仅一位有年代之统治者，所读资料中无王表载有年代之继承（I4）。以南苏丹为中心之诸王国（扬比奥之布德韦）移交G15（S316）')
X(name_en='Mangbetu successor kingdoms after 1873 (Niangara, Mambanga and others, 1873–1895)', name_zh='1873年后之曼贝图继承诸王国（尼安加拉、曼班加等，1873—1895年）', start=1873, end=1895,
  start_precision=XA, end_precision=XA, region_id='reg.central_africa', outcome='i4', related_polity_id=MGB, source=';'.join((W, NBW, WSO)),
  reason_en='Tested on I4 and V1 (S314 C033): after Mbunza\'s death the house divided into branches (WorldStatesmen: Niangara 1873–1895 "establishes a separate '
            'polity", Mambanga, Koi Mbunza); the main line was under Egyptian occupation (November 1881–1883, Mbittima installed: V1) and the Free State took the '
            'Uele from 1892. Each branch has a single dated ruler in its independent years (I4) (S316)',
  reason_zh='依I4与V1检验（S314 C033）：姆本扎死后王族分为诸支（WorldStatesmen：尼安加拉1873—1895年“另立政体”，曼班加，科伊·姆本扎）；主系受埃及占领（1881年11月—1883年，'
            '立姆比蒂马：V1），自由邦自1892年取韦莱。每支独立期间仅一位有年代之统治者（I4）（S316）')

# ------------------------------------------------------------------ 11. relations
d.add_relation(BAG, KB, 'vassal_of', start='1575', end='1751', certainty=PB, source=SRC_BAG,
               note_en='Tributary from Idris Alooma\'s wars to Muhammad al-Amin (Britannica: a vassal of Bornu in the 17th and 18th centuries); its own wars and succession', note_zh='自伊德里斯·阿卢马之战至穆罕默德·阿明为纳贡国（不列颠百科：17—18世纪为博尔努附庸）；自有战争与继承')
d.add_relation(BAG, WAD, 'vassal_of', start='1805', end='1893', certainty=PB, source=SRC_BAG,
               note_en='Tributary after the conquest of 1805, again forced in 1870–1871; the mbangs chosen from the house (investiture)', note_zh='1805年征服后纳贡，1870—1871年再遭强制；姆邦择自王族（册封）')
d.add_relation(MAN, KB, 'vassal_of', start='1614', end='1781', certainty=DP, source=SRC_MAN,
               note_en='Bornu\'s influence after it installed Aldawa Nanda, until Mandara\'s victory (1781)', note_zh='博尔努立阿尔达瓦·南达后之影响，至曼达拉获胜（1781年）')
d.add_relation(WAD, DAR, 'vassal_of', start='1635', end='1700', certainty=DP, source=SRC_WAD,
               note_en='Tributary of Darfur in the 17th century until Ya\'qub Arus refused the tribute (towards the end of the century)', note_zh='17世纪为达尔富尔之纳贡国，至雅库布·阿鲁斯拒贡（该世纪末）')
d.add_relation(MAS, DAR, 'vassal_of', start='1908', end='1916', certainty=DP, source=SRC_MAS,
               note_en='Darfur\'s vassal in law after the peace of 1908, a state of its own in practice (enwiki after Kapteijns)', note_zh='1908年和约后法理上为达尔富尔附庸，实际自成一国（英文维基据卡普泰恩斯）')
d.add_relation(DAK, WAD, 'split_from', start='1891', certainty=PB, source=SRC_DAK,
               note_en='A province under governors named by Wadai through Dar Runga until 1890; al-Sanusi, installed by Rabih, ruled on his own from 1891', note_zh='至1890年为瓦代经达尔伦加任命总督之省；拉比赫所立之萨努西自1891年起自主统治')

# ------------------------------------------------------------------ 12. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='French-protected Bagirmi (1897–1900)', name_zh='法国保护下之巴吉尔米（1897—1900年）', type='protectorate', start=1897, end=1900,
    admin_polity_ids=FRA3, native_polity_id=BAG, present_day_codes='TCD', certainty=CT, source=SRC_BAG,
    note_en='W10 (S316): Bagirmi under the treaty with Gentil (1897), with a French resident at the mbang\'s court, until the Military Territory of Chad (1900, the next row); the protectorate became a colony in 1902',
    note_zh='W10（S316）：依与让蒂之约（1897年）之巴吉尔米，法国驻扎官驻姆邦宫廷，至乍得军事领地（1900年，见下行）；保护国1902年改为殖民地'))
AD.append(d.add_administration(name_en='French Chad (1900–1960)', name_zh='法属乍得（1900—1960年）', type='colony', start=1900, end=1960,
    admin_polity_ids=';'.join((FRA3, FRA4, FRA5)), present_day_codes='TCD', wikidata='Q5501708', certainty=CT, source=';'.join((W, NBW, BGW)),
    note_en='W10 (S316): the Military Territory of Chad (5 September 1900) after Rabih\'s defeat, which absorbed Bagirmi, Kanem and from 1909–1912 Wadai and its '
            'vassals (Dar Sila 1916); joined to Ubangi-Shari as Ubangi-Shari-Chad (1906–1920), a civil colony (1920) in French Equatorial Africa, the first '
            'colony to rally to Free France under Félix Éboué (26 August 1940), an overseas territory (1946) and the autonomous Republic of Chad (28 November 1958), '
            'until independence (11 August 1960)',
    note_zh='W10（S316）：拉比赫败亡后之乍得军事领地（1900年9月5日），并入巴吉尔米、加涅姆及1909—1912年之瓦代及其附庸（达尔西拉1916年）；与乌班吉—沙里合为乌班吉—沙里—乍得'
            '（1906—1920年），1920年改为法属赤道非洲之文治殖民地，1940年8月26日在费利克斯·埃布埃治下首个归附自由法国，1946年为海外领地，1958年11月28日为自治之乍得共和国，'
            '至独立（1960年8月11日）止'))
AD.append(d.add_administration(name_en='Ubangi-Shari (1894–1960)', name_zh='乌班吉—沙里（1894—1960年）', type='colony', start=1894, end=1960,
    admin_polity_ids=';'.join((FRA3, FRA4, FRA5)), present_day_codes='CAF', wikidata='Q1421888', certainty=CT, source=';'.join((W, NBW)),
    note_en='W10 (S316): the Upper Ubangi (1894, after the Franco-Congolese agreement placed the Bandia sultanates north of the Mbomou in France\'s zone) and '
            'the Upper Shari (1900), united as the colony of Ubangi-Shari (29 December 1903; with Chad 1906–1920); the Bandia sultanates under protectorate '
            '(1909) and suppressed (Bangassou 1917, Zemio 1923, Rafai 1939), Dar al-Kuti a circonscription from 1912; Free French from August 1940, the Central '
            'African Republic (1 December 1958), until independence (13 August 1960)',
    note_zh='W10（S316）：上乌班吉（1894年，法刚协定将姆博穆河以北班迪亚诸苏丹国划入法国势力范围后）与上沙里（1900年），合为乌班吉—沙里殖民地（1903年12月29日；1906—1920年'
            '与乍得合一）；班迪亚诸苏丹国受保护（1909年）后被撤销（班加苏1917年，泽米奥1923年，拉法伊1939年），达尔库提1912年起为一区；1940年8月起归自由法国，1958年12月1日为'
            '中非共和国，至独立（1960年8月13日）止'))

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TSA = g('C', 'Sahelian farming, herding, iron and cavalry of the period.', '当时之萨赫勒农牧、冶铁与骑兵。')
SLV = g('C', 'Free subjects, nobles and many slaves; slave raiding on the frontier.', '自由民、贵族与众多奴隶；边疆劫奴。')
ISL = g('C', 'A Muslim court with scholars; traditional religion in the countryside.', '有学者之穆斯林宫廷；乡村奉传统宗教。')
TRD = g('C', 'Slaves exchanged for horses, cloth and arms on the Saharan routes.', '于撒哈拉商路以奴隶换马匹、布匹与兵器。')
RT = {
  BAG: [CC(L('farming and raiding around Massenya.', '马塞尼亚周围之农耕与劫掠。'), L('small neighbours made tributaries.', '小邻邦纳贡。'), L('oral tradition; a stone palace.', '口述传统；石砌宫殿。'), TSA,
           L('mbangs with a queen mother and court.', '姆邦与王太后及朝廷。'), SLV),
        CC(TRD, g('C', 'Tributary to Bornu; rebelled under Abdallah.', '向博尔努纳贡；阿卜杜拉时反叛。'), ISL, TSA, g('C', 'A Muslim court under Bornu\'s suzerainty.', '博尔努宗主下之穆斯林宫廷。'), SLV),
        CC(g('B', 'Slaves, eunuchs, ivory and cloth to Bornu and the north.', '向博尔努及北方输出奴隶、阉奴、象牙与布匹。'), g('B', 'Raids into Bornu; expansion to Lake Chad and up the Chari.', '劫掠博尔努；扩张至乍得湖并沿沙里河上溯。'),
           ISL, TSA, g('B', 'Tributaries governed by ngars; officials and guilds.', '属地由恩加尔治理；官员与行会。'), SLV),
        CC(g('B', 'A centre of the eunuch trade to Bornu, Wadai and Istanbul.', '向博尔努、瓦代与伊斯坦布尔输出阉奴之中心。'), g('C', 'Ended Bornu\'s tribute; lost tributaries later.', '停止向博尔努纳贡；其后失诸附庸。'),
           ISL, TSA, g('C', 'Orderly successions, then decline.', '继承有序，其后衰落。'), SLV),
        CC(g('C', 'Weaving and the slave trade under Wadai\'s tribute.', '瓦代纳贡下之纺织与奴隶贸易。'), g('D', 'Massenya sacked; 20,000 carried off (1805).', '马塞尼亚遭劫；两万人被掳（1805年）。'),
           g('B', 'A Fulani scholar reading Aristotle at Massenya (Barth).', '马塞尼亚有读亚里士多德之富拉尼学者（巴特）。'), TSA, g('C', 'Wars of succession; tribute to two overlords.', '继承之战；向两宗主纳贡。'), SLV),
        CC(g('C', 'Trade revived; cowries and copper as money.', '贸易复苏；以贝币与铜为货币。'), g('C', 'Abu Sekkin\'s return; raids to the south.', '阿布·塞金复位；南方劫掠。'), ISL, TSA,
           g('C', 'Massenya rebuilt; the mbang\'s court restored.', '重建马塞尼亚；恢复姆邦宫廷。'), g('D', 'Drought and flight from the country (frwiki).', '干旱与人口外逃（法文维基）。')),
        CC(g('D', 'Massenya burnt; the economy wrecked by war.', '马塞尼亚被焚；经济为战争所毁。'), g('D', 'Lost the core to Rabih; survived with French help.', '核心失于拉比赫；赖法国之助得存。'), ORDY, TSA,
           g('D', 'A court in flight in the south.', '流亡南方之朝廷。'), g('D', 'War and dispersal of the people.', '战乱与人口离散。'))],
  WAD: [CC(TRD, g('C', 'Overthrew the Tunjur; drove the Bilala from Kanem.', '推翻通朱尔人；逐比拉拉人出加涅姆。'), ISL, TSA, g('C', 'Marriage alliances; tribute to Darfur.', '联姻；向达尔富尔纳贡。'), SLV),
        CC(TRD, g('B', 'Refused Darfur\'s tribute and defeated its army.', '拒向达尔富尔纳贡并败其军。'), ISL, TSA, g('C', 'Long reigns; wars with Bornu and Darfur.', '在位长久；与博尔努及达尔富尔交战。'),
           g('D', 'A terrible drought under Ya\'qub Arus.', '雅库布·阿鲁斯时之大旱。')),
        CC(TRD, g('B', 'Took the Tunjur heartland of Mondo; expanded south.', '取通朱尔腹地蒙多；南扩。'), ISL, TSA, g('C', 'Joda\'s long reign; provinces under aqids.', '焦达之长期统治；诸省由阿吉德治理。'), SLV),
        CC(g('B', 'Opened the road to Benghazi; minted coin.', '开通往班加西之路；铸币。'), g('A', 'Conquered Bagirmi, Dar Sila and Dar Runga.', '征服巴吉尔米、达尔西拉与达尔伦加。'), ISL,
           g('B', 'Chain mail, firearms and North African advisers.', '锁子甲、火器与北非顾问。'), g('B', 'A strong kolak and royal caravans.', '强势之科拉克与王家商队。'), SLV),
        CC(g('C', 'Trade disrupted by civil war.', '贸易为内战所扰。'), g('D', 'Six sultans; Darfur intervened.', '六位苏丹相继；达尔富尔干预。'), ISL, TSA, g('D', 'Civil wars and a disputed succession.', '内战与继承之争。'), SLV),
        CC(g('B', 'The Benghazi road with the Senussi merchants.', '与赛努西商人共掌班加西商路。'), g('B', 'Sacked Kukawa (1846); enforced Bagirmi\'s tribute.', '洗劫库卡瓦（1846年）；强制巴吉尔米纳贡。'),
           g('B', 'The Senussi order at court; Abéché founded as capital.', '赛努西教团入宫廷；建阿贝歇为都。'), TSA, g('B', 'Independence regained; close control of trade.', '恢复独立；严控贸易。'), SLV),
        CC(g('A', 'The only safe Saharan road; slaves, ivory and feathers north.', '唯一安全之撒哈拉商路；向北输出奴隶、象牙与羽毛。'), g('A', 'The dominant power of the eastern Chad Basin; 4,000 muskets.', '乍得盆地东部之主导强国；四千支火枪。'),
           g('B', 'Senussi learning; Nachtigal\'s detailed account.', '赛努西学术；纳赫蒂加尔之详述。'), g('B', 'Bronze cannon cast by Turkish and Egyptian mechanics.', '土耳其与埃及工匠铸造青铜炮。'),
           g('B', 'Stable reigns of Ali and Yusuf.', '阿里与优素福之稳定统治。'), SLV),
        CC(g('C', 'Free trade for the Senussi; war losses.', '赛努西自由贸易；战争损耗。'), g('B', 'About 10,000 guns; defeated French columns before Abéché fell.', '约一万支枪；阿贝歇陷落前曾败法军纵队。'), ISL,
           g('B', 'Martini–Henry, Remington and Gras rifles.', '马蒂尼—亨利、雷明顿与格拉斯步枪。'), g('D', 'Succession wars; puppet rivals.', '继承之战；傀儡对手。'), SLV)],
  MAN: [CC(L('mountain farming and iron.', '山区农耕与冶铁。'), L('wars with neighbouring groups.', '与邻近诸族交战。'), L('Leo\'s praise of its justice.', '利奥称其公正。'),
           g('C', 'Iron traded to the Kotoko towns (d\'Anania).', '向科托科诸城输出铁（达纳尼亚）。'), L('kings of Soukda\'s line.', '苏克达一系之王。'), ORDY),
        CC(L('iron and slaves to Bornu.', '向博尔努输出铁与奴隶。'), g('C', 'Took Dulo; under Bornu\'s influence after 1614.', '取杜洛；1614年后受博尔努影响。'), ORDY, TSA,
           g('C', 'A Dulo faction against the house; Bornu intervened.', '杜洛一派与王族相争；博尔努干预。'), ORDY),
        CC(L('trade with Bornu.', '与博尔努贸易。'), g('C', 'Wars with Bornu and the plains peoples.', '与博尔努及平原诸族交战。'), g('C', 'Islam and Arabic chronicles at court.', '宫廷之伊斯兰与阿拉伯文编年史。'), TSA,
           g('C', 'The sultanate; titled officials.', '苏丹国；封号官员。'), ORDY),
        CC(g('C', 'Tribute from some 15 chiefdoms.', '受约十五酋邦之贡。'), g('B', 'Defeated Bornu (1781); drove Adama from Dulo (1809).', '败博尔努（1781年）；逐阿达马出杜洛（1809年）。'), ISL, TSA,
           g('C', 'A long reign; alliance with Bornu.', '长期统治；与博尔努结盟。'), SLV),
        CC(L('tributaries lost.', '失诸附庸。'), g('D', 'Tributaries rose; Fulani and Bornu attacks.', '附庸叛离；富拉尼与博尔努来攻。'), ISL, TSA, g('C', 'A long reign under pressure.', '压力下之长期统治。'), SLV),
        CC(L('war economy.', '战时经济。'), g('D', 'Dulo lost; held Mora until the Germans.', '失杜洛；据莫拉至德国人至。'), ORDY, TSA, g('D', 'A court displaced to Mora.', '迁往莫拉之朝廷。'), g('D', 'War and raids.', '战乱与劫掠。'))],
  MAS: [CC(L('millet farming; tribute from the districts.', '粟作；诸区纳贡。'), g('C', 'Resisted the Mahdists; fled to Wadai (1895).', '抵抗马赫迪派；投瓦代（1895年）。'), ISL, TSA,
           g('C', 'A new sultanate under a faqih\'s house.', '法基赫家族之新苏丹国。'), g('C', 'Slaves in farming and war (Kapteijns).', '奴隶用于农耕与战争（卡普泰恩斯）。')),
        CC(L('war economy between Darfur and Wadai.', '达尔富尔与瓦代之间之战时经济。'), g('B', 'Drove out Darfur; destroyed a French column at Wadi Kadja.', '逐出达尔富尔军；于卡贾干谷歼灭法军纵队。'), ISL, TSA,
           g('C', 'A sultan executed (1903); the peace of 1908.', '苏丹被处死（1903年）；1908年和约。'), g('C', 'Slaves in farming and war (Kapteijns).', '奴隶用于农耕与战争（卡普泰恩斯）。')),
        CC(L('recovery under peace.', '和平下之恢复。'), g('C', 'Peace with France; a rising foiled (1918).', '与法国媾和；挫败一次起事（1918年）。'), ISL, TSA,
           g('C', 'Bahr al-Din\'s long reign; the Gilani agreement.', '巴赫尔丁之长期统治；吉拉尼协定。'), ORDY)],
  DAK: [CC(g('C', 'Slaves and ivory sent north to Wadai and the Sahara.', '向北输送奴隶与象牙至瓦代与撒哈拉。'), g('B', 'Raided much of the Central African interior; fought Wadai.', '劫掠中非内地大部；与瓦代交战。'),
           g('C', 'A Muslim trading town at Ndélé.', '恩代莱之穆斯林商城。'), g('C', 'Firearms taken from the Crampel mission.', '取自克朗佩尔使团之火器。'), g('C', 'A personal sultanate of slave soldiers.', '奴隶兵之个人苏丹国。'),
           g('D', 'Some 40,000 people taken in a decade (Julien).', '十年间掳约四万人（朱利安）。')),
        CC(L('raiding ended.', '劫掠终止。'), g('D', 'A last stand at Ouanda Djallé.', '万达贾莱之最后抵抗。'), ORDY, ORDY, g('D', 'A court in flight.', '流亡之朝廷。'), g('D', 'War and flight.', '战乱与逃亡。'))],
  MGB: [CC(L('farming, iron and copper working.', '农耕与铜铁加工。'), g('B', 'Conquered the Madi, Bangba, Mayogo and others.', '征服马迪、班巴、马约戈等族。'), g('B', 'Renowned court arts and music.', '著名之宫廷艺术与音乐。'),
           g('C', 'Iron and copper forging gave a military edge.', '铜铁锻造带来军事优势。'), g('C', 'Sons placed over their mothers\' peoples.', '以诸子分治其母族。'), ORDY),
        CC(g('B', 'Ivory traded with the Khartoum merchants.', '与喀土穆商人交易象牙。'), g('C', 'The core held; rival brothers\' kingdoms.', '据核心；兄弟各立王国。'),
           g('B', 'A great hall, musicians and court arts (Schweinfurth).', '大殿、乐师与宫廷艺术（施魏因富特）。'), g('C', 'Fine ironwork and architecture.', '精良之铁器与建筑。'),
           g('C', 'Brothers\' revolts; the court of Mbunza.', '兄弟叛乱；姆本扎之宫廷。'), ORDY)]}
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

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
