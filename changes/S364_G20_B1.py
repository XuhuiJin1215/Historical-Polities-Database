"""S364 — S3-G20-B1: indigenous and colonial North America. The Haudenosaunee Confederacy (R1 a), the Powhatan paramount chiefdom and the
Calusa added as planned (W12); Cahokia (tier C), the Wendat Confederacy, the Wampanoag and the Narragansett added from their tests; the other
tier C centres, the Mississippian, Timucua and Pequot chiefdoms, the Natchez, the Beaver Wars nations, the Mohegan, the Wabanaki and Caddo, the
southeastern nations, Comanchería, the Pueblo Revolt and Muskogee recorded; the Haudenosaunee member nations (R1 a) and the treaty nations of
1785–1907 (R2 a) recorded; New Netherland, New France, Louisiana, the Floridas, northern New Spain, British North America, Rupert's Land and
Russian America as administrations (W10).
Standards v1.67 (I1: the Oceania case note S147 R1 a, as the S345 R2 a and S352 R1 a notes apply it; I5 v1.12 step 1 and the S363 R1 a note;
the S363 R2 a note and the S297 R3 a reading of protection treaties; I4 tier C T-C1–T-C7; S49 traditional starts; the S328 labels).
Every ruler row checked against the English Wikipedia and an independent list: WorldStatesmen "United States Native American Nations"
(US_NativeAM.html: the grand chiefs of the Powhatan under Pamunkey, of the Narragansett, of the Wampanoag under Aquinnah) and the independent
sources in source XNA; the Calusa kings against the enwiki "Calusa" and "Carlos (Calusa)" and Worth (UWF) and FHQ 59(4).
PROPOSED 2026-12-02 (S364). Report notes/sessions/2026-12-02-S364-G20-B1.md. Templates: changes/S362_G19_B6.py, S357_G19_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Haudenosaunee Confederacy (C006, R1 a): 'a' added c. 1450 – 1777 (Cliopatria and "many archaeologists"; traditional (nominal) start 1142),
     three phases (to 1609, 1609–1701, 1701–1777), no ruler rows (the Grand Council; as the Old Swiss Confederacy); the British "protection" of
     1755 (WorldStatesmen) read as nominal: Britain never conducted the League's relations (it treated with France to 1760 and made Fort Stanwix
     1768 as a party) | 'b' end 1755 (S297 R3 a: Johnson's superintendency as the first act on the Covenant Chain; −22 years).
  D2 Powhatan paramount chiefdom (C014): 'a' added c. 1570 – 1646, two phases, Wahunsenacawh, Opitchapam (1618–c. 1629, WorldStatesmen) with
     Opechancanough as effective ruler, Opechancanough to his capture (1646); the treaty of October 1646 ends it | 'b' Opitchapam 1618–1619 only
     (enwiki "Tsenacommacah" infobox; −10 years on his row).
  D3 Calusa (C009): 'a' added c. 1513 – c. 1711, two phases (to the Spanish withdrawal of 1569), Senquene, Carlos, Felipe and Pedro | 'b' end
     1569 (the polity known only while the Spanish record lasts; −142 years).
  D4 Tier C (C002, C004, C005): 'a' Cahokia added c. 1050 – c. 1200 (the Lohmann and Stirling phases; central administration shown by the
     planned centre and the reorganised American Bottom); Chaco with Aztec, Moundville, Etowah and Spiro non_polity (one valley or a ritual
     system; T-C1, T-C4) | 'b' Cahokia to c. 1350 (+150 years).
  D5 The Mississippian paramount chiefdoms of the Spanish record and the Timucua (C012, C013): 'a' non_polity: no predecessor or dated conquest
     shows 25 years (the S352 R1 a reading; Coosa's record runs 1540–1560 without a named ruler) | 'b' Coosa and Cofitachequi added c. 1540 –
     c. 1567 (+2).
  D6 The Wendat Confederacy (C015): 'a' added c. 1590 – 1649 (I5 v1.12 step 1: the confederacy council at Ossossane, the French alliance of 1609
     and 1615 made as a unit; traditional (nominal) start in the 15th century); the Petun, Neutral, Erie and Susquehannock non_polity | 'b'
     the Wendat non_polity too (−1).
  D7 The New England sachemships (C016): 'a' the Wampanoag added c. 1620 – 1671 (Massasoit, Wamsutta, Metacom; ends at the Taunton agreement,
     the first act on the 1621 treaty), the Narragansett added c. 1620 – 1645 (Canonicus with Miantonomi and Pessicus; ends at the United
     Colonies' treaty of 1645, the first act on the Hartford arbitration clause of 1638), the Pequot non_polity (about 15 years of record), the
     Mohegan i2_t1 with England | 'b' the Wampanoag and the Narragansett to 1676 (King Philip's War; +5 and +31 years).
  D8 Other tests (C017–C021, C031): 'a' the Wabanaki and Caddo, the Natchez, the Pueblo Revolt, Comanchería and the southeastern nations before
     their treaties non_polity; the State of Muskogee i3 | 'b' the Natchez added 1682–1731 (+1).
  D9 Records under R1 a and R2 a (C007, C028): 'a' the member nations i5_v3 with the Confederacy; the treaty nations i2_t1 with the United States
     | no b (decided in S363).
  D10 Administrations (C011; W10): 'a' twelve rows: New Netherland, New France (Canada and Acadia), French Louisiana, Spanish Louisiana, Spanish
      Florida, British East and West Florida, Santa Fe de Nuevo México, Spanish Texas, the Californias, British North America to 1867, Rupert's
      Land and Russian America | 'b' the British rows left to B2 with the Thirteen Colonies (−2).
Run from the repo root:  python changes/S364_G20_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S364')
DATE = '2026-12-02'
W = 'enwiki'
USA, ENG, CWE, GBR, CAS, FRA, DUT, RUS, SWE, MEX = 'P00895', 'P00487', 'P01429', 'P00859', 'P00579', 'P00339', 'P00812', 'P00600', 'P00432', 'P00999'
TAG = ('S3-G20-B1 (S364): ', 'S3-G20-B1（S364）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.north_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-02)
S = dict(
    POW=('enwiki_powhatan_g20b1', 'English Wikipedia, "Powhatan Confederacy", "Powhatan (Native American leader)", "Opechancanough", "Tsenacommacah", '
         '"Anglo-Powhatan Wars", "Indian massacre of 1622", "Werowocomoco", "Jamestown" (built-in browser, through the API, S364)',
         'https://en.wikipedia.org/wiki/Powhatan_Confederacy',
         'The confederacy "led by a Mamanatowick and a council of advisors", each member nation under its own weroance; 14,000 to 21,000 people in '
         '1607, "around thirty members at its peak"; Powhatan "apparently inherited the leadership of about 4–6 tribes" and formed the confederacy '
         '"from about 30 tribes"; "Upon the death of Wahunsunacock in 1618, his next younger brother Opitchapam officially became Mamanatowick. '
         'However, Opchanacanough ... effectively became the Powhatan"; Opechancanough "Mamanatowick ... from 1618 until his death", captured in 1646 '
         'by Berkeley\'s forces; the treaty of 1646 "established the payment of a yearly tribute to the English"; the Tsenacommacah infobox gives '
         'Opichapum 1618–1619.'),
    CAL=('enwiki_calusa_g20b1', 'English Wikipedia, "Calusa", "Carlos (Calusa)", "Mound Key Archaeological State Park", "Juan Ponce de León" '
         '(built-in browser, through the API, S364)', 'https://en.wikipedia.org/wiki/Calusa',
         'The leaders "included the paramount chief or \'king\', a military leader ... and a chief priest"; the capital at Mound Key, a "king\'s house" '
         'for 2,000 people (1566); "The Spanish documented four cases of known succession ... Senquene succeeded his brother (name unknown), and was '
         'in turn succeeded by his son Carlos. Carlos was succeeded by his cousin (and brother-in-law) Felipe, who was in turn succeeded by another '
         'cousin of Carlos, Pedro"; Ponce de León attacked in 1513 and mortally wounded in 1521; Menéndez\'s garrison and mission 1566–1569; a '
         'Franciscan mission in 1697; slave raids from 1702; 270 Indians evacuated to Cuba in 1711; Carlos "c. 1556 - 1567" (infobox).'),
    IRQ=('enwiki_iroquoians_g20b1', 'English Wikipedia, "Haudenosaunee", "Great Law of Peace", "Tadodaho", "Great Peace of Montreal", "Covenant '
         'Chain", "Beaver Wars", "Treaty of Fort Stanwix (1768)", "Tuscarora War", "Wendat people", "Samuel de Champlain", "Neutral Confederacy", '
         '"Onondaga (village)" (built-in browser, through the API, S364)', 'https://en.wikipedia.org/wiki/Haudenosaunee',
         'The Confederacy formed "likely between 1142 and 1660"; "Many archaeologists and anthropologists believe that the League was formed about '
         '1450 CE, though arguments have been made for dates as early as ... 1142"; "In 1609, the League began the decades-long Beaver Wars"; the '
         'Great Peace of Montreal (1701); the Tuscarora "sixth nation in the confederacy in 1722"; Fort Stanwix (1768); in the Revolution "League '
         'unity broke down"; Lescarbot\'s 8,000 warriors (1609), Lahontan\'s 70,000 (1690), "More recent ... estimates have been about 20,000". '
         'The Wendat Confederacy "one of the principal Indigenous powers of the Great Lakes region in the early 17th century"; "The Attinniaoenten '
         'and Hatingeennonniahak first confederated in the 15th century. Arendaenronnon joined them about 1590, and the Atahontaenrat joined around '
         '1610"; the capital at Ossossane; 20,000 to 40,000 people at contact; epidemics 1634–1640; dispersed by the Haudenosaunee.'),
    NEN=('enwiki_new_england_g20b1', 'English Wikipedia, "Narragansett people", "Canonicus", "Miantonomi", "Wampanoag", "Massasoit", "Wamsutta", '
         '"Metacomet", "King Philip\'s War", "Pequot", "Pequot War", "Mohegan", "Uncas", "Treaty of Hartford (1638)", "Plymouth Colony" (built-in '
         'browser, through the API, S364)', 'https://en.wikipedia.org/wiki/Canonicus',
         'Canonicus "(c. 1565 – June 4, 1647) was the senior sachem of the Narragansett"; "When Miantonomi was executed in 1643, the aged Canonicus '
         'shared the leadership with another nephew, Pessicus, and in 1644 the two sachems placed the Narragansetts directly under King Charles I"; '
         'Roger Williams: "Their Government is Monarchicall"; after Pessicus renewed the war on the Mohegans "the colonists then threatened to invade '
         'Narragansett territory, so Canonicus and his son Mixanno signed a peace treaty"; Massasoit "(c. 1581 – 1661) was the sachem or leader of '
         'the Wampanoag confederacy"; "He held the allegiance of lesser Pokanoket sachems"; the Wampanoag "as many as 40,000 people living in 67 '
         'villages" before contact; the Dutch "executed the principal Pequot sachem, Tatobem ... His successor was Sassacus".'),
    MSP=('enwiki_screened_g20b1', 'English Wikipedia, "Cahokia", "Mississippian period (archaeology)", "Moundville Archaeological Site", "Etowah '
         'Indian Mounds", "Spiro Mounds", "Chaco Culture National Historical Park", "Aztec Ruins National Monument", "Coosa chiefdom", '
         '"Cofitachequi", "Ocute", "Apalachee", "Timucua", "Saturiwa", "Natchez people", "Caddo", "Hasinai", "Kadohadacho", "Wabanaki Confederacy", '
         '"Pueblo Revolt", "Po\'pay", "Comancheria", "State of Muskogee", "Cherokee", "Alexander McGillivray", "Choctaw", "Chickasaw" (built-in '
         'browser, through the API, S364)', 'https://en.wikipedia.org/wiki/Cahokia',
         'Cahokia "a Native American city which existed c. 1050 – c. 1350", at its apex about 1100 covering 16 km² with about 120 earthworks and '
         '15,000–20,000 people; around 1050 "the city-proper\'s three urban precincts: St. Louis, East St. Louis, and Cahokia were constructed"; '
         'Moundville "the political and ceremonial center of a regionally organized Mississippian culture chiefdom polity", 1,000–3,000 within the '
         'walls and 10,000 in the valley; Etowah "occupied by a series of cycling chiefdoms"; Spiro\'s mound area abandoned about 1450; Coosa '
         '"dominated several smaller chiefdoms", visited in 1540 and 1560; Cofitachequi "much diminished" when Pardo came in 1566.'),
    COL=('enwiki_colonial_na_g20b1', 'English Wikipedia, "New Netherland", "New France", "Canada (New France)", "Acadia", "Louisiana (New France)", '
         '"Louisiana (New Spain)", "Spanish Florida", "West Florida", "East Florida", "Santa Fe de Nuevo México", "Spanish Texas", "The Californias", '
         '"British North America", "Rupert\'s Land", "Russian colonization of North America" (introductions, built-in browser, S364)',
         'https://en.wikipedia.org/wiki/New_France', 'Introductions and infoboxes of the colonial articles: their founding, transfers and ends.'),
    WSN=('worldstatesmen_us_native_g20b1', 'WorldStatesmen, "United States Native American Nations" (US_NativeAM.html: Pamunkey, Narragansett, Wampanoag '
         'of Aquinnah, Mashantucket Pequot, Mohegan, Onondaga, Cayuga, Oneida, Wyandotte), read 2026-12-02 (S364)',
         'https://www.worldstatesmen.org/US_NativeAM.html',
         '"1614 Powhatans an ally (from 1646, subject) of the English"; "Grand Chiefs of the Powhatan: 15.. - 1618 Wahunsonacock; 1618 – 1629 '
         'Opitchapam; 1629 - 1646 Opechancanough"; "1646 - 1649 Necotowance"; Narragansett "Grand Chiefs: c.1524 Tashtasuck; c.15.. Canonicus I; bf.1615 '
         '- 1647 Canonicus II; 1647 – 1676 Canonchet"; "1621 Wampanoags an ally (later subject) of the English"; "Grand Chiefs of Wampanoag: bf.1620 – '
         '1661 Massasoit; 1661 – 1662 Alexander (Wamsutta); 1662 – 1676 Philip (Metacomet)"; Pequot "bf.1590 - 1631 Wopigwooit (Tatobem); 1631 – 1637 '
         'Sassacus"; "1635 Separated from the Pequot, an ally (later subject) of the English", Uncas 1635–1683; Onondaga: "31 Aug 1142 Likely founding '
         'date of the Five Nations"; "1664 Allied (from 1755, under protection) with the English"; "1777 ... the Grand Council of the confederacy '
         'suspends (to 1784) meeting"; "22 Oct 1784 Under the U.S. protection"; Wyandotte: "1649 Huron confederacy ... is destroyed by the Five Nations".'),
    XNA=('north_america_independent_g20b1', 'Independent sources (search extracts, 2026-12-02): Encyclopedia Virginia, "Powhatan (d. 1618)", '
         '"Opechancanough (d. 1646)" and "Anglo-Powhatan War, Second (1622–1632)"; NPS, Chronology of Powhatan Indian Activity; Virtual Jamestown, '
         '"Opechancanough"; Gleach, "Powhatan Confederacy" (Encyclopedia.com); J. E. Worth, SAA papers 2006 and 2008 (University of West Florida); '
         'Florida Historical Quarterly 59(4), "A Marriage of Expedience: The Calusa Indians and Their Relations with Pedro Menéndez de Avilés"; '
         'Florida Museum, "To enslave or not to enslave"; Britannica, "Wendat Confederacy"; M. Pointurier, "The Wendat People: a self-designating '
         'community or a confederacy of nations?" (Leaves, Bordeaux Montaigne, after Trigger 1976); L. V. Benson, T. R. Pauketat and E. R. Cook, '
         '"Cahokia\'s Boom and Bust in the Context of Climate Change", American Antiquity 74 (2009); T. R. Pauketat (core.ac.uk), on the Lohmann and '
         'Stirling paramountcy; A. M. Betzenhauser, "Creating the Cahokian Community" (Illinois, 2011); OUP, "Narragansett Act of Submission to '
         'Charles I (1644)"; UConn, the Treaty of Hartford (1638); the records of the United Colonies on the Narragansett and Mohegan (Indian and '
         'Colonial Research Center); National Humanities Center and ABC-CLIO on the Taunton agreement (1671); World History Encyclopedia and '
         'Encyclopedia.com on Tatobem and the Pequot', 'https://encyclopediavirginia.org/entries/opechancanough-d-1646/',
         'Encyclopedia Virginia: Powhatan "stepped aside as paramount chief in 1617 in favor of his brother (or close kinsman) Opitchapam"; '
         'Opechancanough "did not immediately become paramount chief upon Powhatan\'s death in 1618"; Worth: "the Calusa, whose political dominance '
         'of South Florida seems unquestionable"; Britannica: "a confederacy of four Iroquois-speaking bands of the Huron nation"; Pointurier: "five '
         'nations sharing a common territory and a common council"; Benson et al.: "During the early Mississippian Lohmann phase (A.D. 1050-1100), the '
         'American Bottom experienced a political and economic transformation"; OUP: "PESSICUS, his marke, Chief Sachem, and successor of that late '
         'deceased Miantonomy"; ABC-CLIO: failure to carry out the agreement "subjected Philip in September to a fine of 100 pounds".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
for tid, en, zh, nen, nzh, men, mzh, req in [
        ('place.cahokia', 'Cahokia', '卡霍基亚', 'Mississippian city of the American Bottom', '美国河谷之密西西比文化城市', 'Collinsville, Illinois', '伊利诺伊州柯林斯维尔', 'Cahokia'),
        ('place.onondaga_village', 'Onondaga', '奥农达加', 'The principal town of the Onondaga, seat of the Haudenosaunee council fire', '奥农达加人之主镇，豪德诺索尼议火所在',
         'Onondaga County, New York', '纽约州奥农达加县', 'Onondaga (village)'),
        ('place.mound_key', 'Mound Key (Calos)', '芒德岛（卡洛斯）', 'The Calusa capital in Estero Bay', '埃斯特罗湾之卡卢萨都城', 'Mound Key, Florida', '佛罗里达州芒德岛',
         'Mound Key Archaeological State Park'),
        ('place.werowocomoco', 'Werowocomoco', '韦罗沃科莫科', 'Powhatan\'s seat on the York River (to 1609)', '波瓦坦于约克河畔之驻地（至1609年）', 'Gloucester County, Virginia',
         '弗吉尼亚州格洛斯特县', 'Werowocomoco'),
        ('place.ossossane', 'Ossossane', '奥索萨内', 'The principal town of the Attignawantan and capital of the Wendat Confederacy in the Jesuit period',
         '阿廷尼亚万坦人之主镇，耶稣会时期温达特联盟之都', 'Tiny, Ontario', '安大略省泰尼', '~Tiny, Ontario'),
        ('place.sowams', 'Sowams', '索瓦姆斯', 'Massasoit\'s village at Pokanoket', '马萨索伊特于波卡诺基特之村', 'Warren, Rhode Island', '罗得岛州沃伦', '~Warren, Rhode Island')]:
    d.add_term('places', source=W, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='CAN' if 'Ontario' in men else 'USA')
    d.request_wikidata('places', tid, req)
for tid, en, zh, par, lvl, nen, nzh, req in [
        ('lang.algonquian', 'Algonquian', '阿尔冈昆语族', '', 'family', 'The Algonquian languages of the Atlantic coast, the Great Lakes and the Plains', '大西洋沿岸、五大湖与平原之阿尔冈昆诸语', 'Algonquian languages'),
        ('lang.iroquoian', 'Iroquoian', '易洛魁语族', '', 'family', 'The Northern and Southern Iroquoian languages (Mohawk, Oneida, Onondaga, Cayuga, Seneca, Tuscarora, Wendat, Cherokee)',
         '北部与南部易洛魁诸语（莫霍克、奥奈达、奥农达加、卡尤加、塞内卡、图斯卡罗拉、温达特、切罗基）', 'Iroquoian languages'),
        ('lang.powhatan', 'Powhatan', '波瓦坦语', 'lang.algonquian', 'language', 'The Eastern Algonquian language of Tsenacommacah', '策纳科马卡之东阿尔冈昆语', 'Powhatan language'),
        ('lang.massachusett', 'Massachusett (Wampanoag)', '马萨诸塞语（万帕诺亚格语）', 'lang.algonquian', 'language', 'The Southern New England Algonquian language of the '
         'Wampanoag and Massachusett', '万帕诺亚格人与马萨诸塞人之南新英格兰阿尔冈昆语', 'Massachusett language'),
        ('lang.narragansett', 'Narragansett', '纳拉甘西特语', 'lang.algonquian', 'language', 'The Southern New England Algonquian language of the Narragansett',
         '纳拉甘西特人之南新英格兰阿尔冈昆语', 'Narragansett language'),
        ('lang.wyandot', 'Wendat (Huron)', '温达特语（休伦语）', 'lang.iroquoian', 'language', 'The Northern Iroquoian language of the Wendat Confederacy and the Wyandot',
         '温达特联盟与怀恩多特人之北部易洛魁语', 'Wyandot language'),
        ('lang.calusa', 'Calusa', '卡卢萨语', '', 'language', 'The unclassified language of the Calusa of southwest Florida', '佛罗里达西南部卡卢萨人之未分类语言', 'Calusa language')]:
    d.add_term('languages', source=W, id=tid, en=en, zh=zh, parent=par, note_en=nen, note_zh=nzh, level=lvl)
    d.request_wikidata('languages', tid, req)
for tid, en, zh, nen, nzh, req in [
        ('eth.haudenosaunee', 'Haudenosaunee (Iroquois)', '豪德诺索尼人（易洛魁人）', 'The Mohawk, Oneida, Onondaga, Cayuga and Seneca, with the Tuscarora from 1722',
         '莫霍克、奥奈达、奥农达加、卡尤加与塞内卡人，1722年起加图斯卡罗拉人', 'Haudenosaunee'),
        ('eth.powhatan', 'Powhatan', '波瓦坦人', 'The Algonquian peoples of Tsenacommacah (Tidewater Virginia)', '策纳科马卡（弗吉尼亚潮水区）之阿尔冈昆诸民族', 'Powhatan'),
        ('eth.calusa', 'Calusa', '卡卢萨人', 'The people of the Caloosahatchee culture of southwest Florida', '佛罗里达西南部卡卢萨哈奇文化之人群', 'Calusa'),
        ('eth.wendat', 'Wendat (Huron)', '温达特人（休伦人）', 'The nations of the Wendat Confederacy of southern Ontario', '安大略南部温达特联盟之诸族', 'Wendat people'),
        ('eth.wampanoag', 'Wampanoag', '万帕诺亚格人', 'The Algonquian people of southeastern Massachusetts and eastern Rhode Island (Pokanoket)', '马萨诸塞东南部与罗得岛东部之阿尔冈昆民族（波卡诺基特）', 'Wampanoag'),
        ('eth.narragansett', 'Narragansett', '纳拉甘西特人', 'The Algonquian people west of Narragansett Bay', '纳拉甘西特湾以西之阿尔冈昆民族', 'Narragansett people')]:
    d.add_term('ethnic_groups', source=W, id=tid, en=en, zh=zh, parent='', note_en=nen, note_zh=nzh, level='people')
    d.request_wikidata('ethnic_groups', tid, req)
d.add_term('titles', source=W, id='title.mamanatowick', en='Mamanatowick', zh='马马纳托维克', note_en='Paramount chief of the Powhatan (Tsenacommacah); kept '
           'untranslated (A.4)', note_zh='波瓦坦（策纳科马卡）之最高酋长；保留原称（A.4）', gender='m')
d.add_term('titles', source=W, id='title.grand_sachem', en='Grand sachem', zh='大酋长（萨切姆）', note_en='Chief sachem of a southern New England people over its '
           'lesser sachems (the Wampanoag massasoit, the Narragansett chief sachem)', note_zh='南新英格兰民族统辖诸小萨切姆之首席萨切姆（万帕诺亚格之马萨索伊特、纳拉甘西特之首席萨切姆）', gender='m')


def P(s, e, en, zh, nen, nzh, short=None, long=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if long:
        nen, nzh = f'Long phase: {long[0]} ({n} years). ' + nen, f'长阶段：{long[1]}（{n}年）。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPAN(s, e, sp, ep, cert, src, nen, nzh):
    return [dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)]
def NEW(fields, spans, phases, src):
    fields = dict(region_id=REG, **fields)
    pid = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src)
    d.delete_rating(pid, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=src)
    return pid

# ------------------------------------------------------------------ 1. adds (D1–D4, D6, D7)
SRC = {}
TC = ('Evidence tier C (I4 v1.24): no readable contemporary record; ', '证据等级C（I4 v1.24）：无可释读的同时代记载；')
# Cahokia (D4 a)
SC_ = X2(W, MSP, XNA)
CAH = NEW(dict(evidence_tier='C', name_en='Cahokia', name_zh='卡霍基亚', present_day_codes='USA', enwiki='Cahokia', wikidata='Q333661'),
    SPAN(1050, 1200, CA, CA, DP, SC_,
        'The paramount centre of the American Bottom, the largest Mississippian city (S363 C005; named in T-C2; D4 a). The stored start is the '
        '"Big Bang" of the Lohmann phase (c. 1050), when central Cahokia was built to a plan and the villages of the floodplain were abandoned; '
        'no earlier start is claimed. ' + TC[0] + 'hierarchy: the city of 10,000–20,000 people over about 16 km² with its three precincts '
        '(Cahokia, East St. Louis, St. Louis), the multi-mound centres of the floodplain (Mitchell, Pulcher) and the upland farming villages; '
        'monuments: Monks Mound, the Grand Plaza and about 120 earthworks; administration: the planned grid and the reorganisation of farming '
        'and settlement across the American Bottom in the Lohmann phase (Benson, Pauketat and Cook 2009: "a political and economic '
        'transformation"), a regional paramountcy that Pauketat reads as centralised and a minority as an early state (D4 a; the majority '
        'reading of a paramount chiefdom over several districts also passes the Oceania reading of I1). Ends c. 1200, at the end of the Stirling '
        'phase, when the population had fallen by half behind the palisade around the Grand Plaza and the outlying centres went their own way '
        '(D4 b: c. 1350, the city\'s abandonment). The city lived on as a dwindling town to about 1350; no later end is recorded. No rulers are '
        'known by name, so none are entered (T-C5).',
        '美国河谷之最高中心，密西西比文化最大之城市（S363 C005；T-C2列名；D4 a）。所存起始为洛曼期之“大爆发”（约1050年），时卡霍基亚中心依规划营建，河漫滩诸村被弃；'
        '不另立更早之起始。' + TC[1] + '聚落层级：约十六平方公里、一万至两万人之城市及其三区（卡霍基亚、东圣路易斯、圣路易斯），河漫滩之多土丘中心（米切尔、普尔彻）与高地农村；'
        '纪念性建筑：僧侣丘、大广场及约一百二十座土工建筑；中央管理：洛曼期之规划网格与美国河谷农业及聚落之重组（本森、波克塔特与库克2009年：“政治与经济之转型”），'
        '波克塔特视为集权之区域性最高酋邦，少数学者视为早期国家（D4 a；多数学者所称统辖数区之最高酋邦亦合乎I1大洋洲解读）。约1200年斯特林期末终：时人口已减半，大广场周围筑起栅栏，'
        '外围诸中心各自为政（D4 b：约1350年，城市废弃）。城市以衰落之镇延续至约1350年；不另记其后之终止。统治者姓名不详，故不录（T-C5）。'),
    [P(1050, 1200, 'The paramount centre of the American Bottom', '美国河谷之最高中心', 'One phase (T-C5): from the planned centre of the Lohmann phase '
       '(c. 1050) through the Stirling phase, Monks Mound and the Grand Plaza, the woodhenges and the Mound 72 burials, until the palisade and the '
       'decline (c. 1200).', '单一阶段（T-C5）：自洛曼期之规划中心（约1050年）起，历斯特林期、僧侣丘与大广场、木阵与72号丘墓葬，至栅栏与衰落（约1200年）止。')], SC_)
SRC[CAH] = SC_
# the Haudenosaunee Confederacy (D1 a; R1 a)
SH_ = X2(W, IRQ, WSN, XNA, CLIO)
HAU = NEW(dict(evidence_tier='A', name_en='Haudenosaunee Confederacy', name_zh='豪德诺索尼联盟', founder_en='Deganawida and Hiawatha (tradition)',
               founder_zh='德加纳维达与海华沙（传说）', present_day_codes='USA;CAN', enwiki='Haudenosaunee', wikidata='Q68518'),
    SPAN(1450, 1777, CA, XA, DP, SH_,
        'Added under R1 a (S363; I5 v1.12 step 1; D1 a): the Mohawk, Oneida, Onondaga, Cayuga and Seneca, bound by the Great Law of Peace, met '
        'in the Grand Council of fifty hereditary sachems at Onondaga, which made peace, war and treaties for the League (the Great Peace of '
        'Montreal, 1701; the Covenant Chain with New York; Fort Stanwix, 1768); the Tuscarora joined in 1722. Traditional (nominal) start: 1142 '
        '(the solar eclipse of the founding narrative of Deganawida, Hiawatha and Jigonhsasee; WorldStatesmen\'s "likely founding date"); '
        'enwiki gives "likely between 1142 and 1660". The stored start, c. 1450, is the date "many archaeologists and anthropologists" give and '
        'Cliopatria\'s first layer (S49 rule 1: a founding narrative the references treat as possibly historical, with archaeology). Evidence tier A '
        '(I4 v1.24): first contemporary record 1609 (Champlain\'s battle with the Mohawk), before the midpoint. The British "protection" from 1755 '
        '(WorldStatesmen; Sir William Johnson as superintendent) is read as nominal: Britain did not conduct the League\'s relations, which treated '
        'with France to 1760 and sold land at Fort Stanwix as a party (D1 a; D1 b: end 1755). Ends 1777, when the council, unable to agree on the '
        'war between Britain and the colonies, covered its fire and the nations fought on both sides. Nominal end: 1784 (the council fire '
        'rekindled at Buffalo Creek and on the Grand River, under American and British protection; recorded i2_t1 under R2 a).',
        '依R1 a列入（S363；I5 v1.12第一步；D1 a）：莫霍克、奥奈达、奥农达加、卡尤加与塞内卡人受《和平大法》约束，于奥农达加之五十位世袭酋长大议会集议，代表联盟媾和、宣战与'
        '缔约（1701年《蒙特利尔大和约》；与纽约之“盟约之链”；1768年斯坦威克斯堡条约）；图斯卡罗拉人于1722年加入。传统（名义）起始：1142年（德加纳维达、海华沙与吉贡萨西建盟传说中'
        '之日食；WorldStatesmen之“可能建立日期”）；英文维基作“可能在1142至1660年之间”。所存起始约1450年为“许多考古学家与人类学家”所定之年，亦为Cliopatria首个图层（S49规则1：'
        '参考文献视为可能属实之建盟叙事，辅以考古）。证据等级A（I4 v1.24）：最早同时代记载为1609年（尚普兰与莫霍克人之战），早于中点。1755年起英国之“保护”（WorldStatesmen；'
        '威廉·约翰逊爵士任总监）视为名义：英国未主持联盟之外交，联盟至1760年仍与法国交涉，并以缔约方身份于斯坦威克斯堡出让土地（D1 a；D1 b：终于1755年）。1777年终：时议会'
        '未能就英国与殖民地之战达成一致，遂掩盖议火，各族分属两方作战。名义终止：1784年（议火于布法罗溪与格兰德河重燃，受美国与英国保护；依R2 a记为i2_t1）。'),
    [P(1450, 1609, 'The League before the colonial record', '殖民记载以前之联盟', 'From the formation of the League (c. 1450): the five nations under the '
       'Great Law, the palisaded towns of the Mohawk valley and the Finger Lakes, until Champlain\'s battle with the Mohawk (1609).', '自联盟形成（约1450年）起：'
       '《和平大法》下之五族，莫霍克河谷与五指湖之栅栏城镇，至尚普兰与莫霍克人之战（1609年）止。', long=('the League known from tradition and archaeology', '据传说与考古所知之联盟')),
     P(1609, 1701, 'The Beaver Wars', '海狸战争', 'From 1609: the Dutch and English alliances, the destruction of the Wendat, Petun, Neutral and Erie, the wars '
       'with New France and the westward reach to the Illinois country, until the Great Peace of Montreal (1701).', '自1609年起：与荷兰及英国结盟，摧毁温达特、'
       '佩通、中立与伊利诸族，与新法兰西交战，西及伊利诺伊地区，至《蒙特利尔大和约》（1701年）止。'),
     P(1701, 1777, 'The Six Nations between the empires', '列强之间之六族', 'From the Great Peace (1701): neutrality between France and Britain, the '
       'Covenant Chain, the Tuscarora (1722), the Seven Years\' War and Fort Stanwix (1768), until the covering of the council fire (1777).',
       '自大和约（1701年）起：在法英之间中立，“盟约之链”，图斯卡罗拉人加入（1722年），七年战争与斯坦威克斯堡条约（1768年），至掩盖议火（1777年）止。')], SH_)
SRC[HAU] = SH_
# the Calusa (D3 a)
SL_ = X2(W, CAL, XNA)
CLU = NEW(dict(evidence_tier='A', name_en='Calusa', name_zh='卡卢萨', qualifier_en='Escampaba', qualifier_zh='埃斯坎帕巴', present_day_codes='USA'),
    SPAN(1513, 1711, CA, CA, PB, SL_,
        'Planned add (S363 C009; W12; D3 a), under the Oceania reading of I1 (S147 R1 a): a paramount "king" at Mound Key (Calos), with a military '
        'leader and a chief priest, over the towns from Charlotte Harbor to Marco Island and inland to Lake Okeechobee, receiving tribute from the '
        'Mayaimi, Tequesta and Jaega; the Spanish recorded four successions (Senquene, Carlos, Felipe, Pedro); Worth: their "political dominance of '
        'South Florida seems unquestionable". The stored start is the first record, Ponce de León\'s battle with the Calusa fleet (1513); the '
        'Caloosahatchee society had been complex since about 880, but no ruler is known before Senquene, so no earlier start is claimed. Evidence '
        'tier A (I4 v1.24): first contemporary record 1513 (Ponce de León), before the midpoint. Menéndez\'s alliance and garrison (1566–1569) '
        'ended with the killing of Carlos and Felipe and the Spanish withdrawal, and the Calusa kept the missions out (1697). Ends c. 1711, when the '
        'Creek and Yamasee slave raids from Carolina (from 1704) had broken the chiefdom and the survivors fled to the Keys and Cuba (D3 b: 1569, the '
        'end of the Spanish record). The remnant did not live on as a polity, so no later end is recorded.',
        '计划列入（S363 C009；W12；D3 a），依I1大洋洲解读（S147 R1 a）：芒德岛（卡洛斯）之最高“国王”，下有军事首领与大祭司，统辖自夏洛特港至马可岛、内及奥基乔比湖之诸镇，'
        '并受马亚米、特奎斯塔与杰加人之贡；西班牙人记载四次继位（森克内、卡洛斯、费利佩、佩德罗）；沃思：其“对南佛罗里达之政治支配似无疑问”。所存起始为最早记载，即庞塞·德莱昂与'
        '卡卢萨船队之战（1513年）；卡卢萨哈奇社会约自880年即已复杂，然森克内以前无已知之统治者，故不另立更早之起始。证据等级A（I4 v1.24）：最早同时代记载为1513年（庞塞·德莱昂），'
        '早于中点。梅嫩德斯之结盟与驻军（1566—1569年）以卡洛斯与费利佩被杀、西班牙人撤离告终，卡卢萨人拒传教团于外（1697年）。约1711年终：时卡罗来纳之克里克与雅马西奴隶劫掠'
        '（1704年起）已摧毁该酋邦，幸存者逃往群岛与古巴（D3 b：1569年，西班牙记载中断）。余众未以政体延续，故不另记其后之终止。'),
    [P(1513, 1569, 'Escampaba of the contact era', '接触时期之埃斯坎帕巴', 'From Ponce de León\'s landing (1513): the defeat of his colony (1521), the '
       'captives and wrecks of the 1540s, Senquene and Carlos, Menéndez\'s alliance, the mission of San Antón de Carlos and the killing of Carlos '
       'and Felipe, until the Spanish withdrawal (1569).', '自庞塞·德莱昂登陆（1513年）起：击败其殖民（1521年），1540年代之俘虏与沉船，森克内与卡洛斯，梅嫩德斯之结盟，'
       '圣安东德卡洛斯传教所及卡洛斯与费利佩被杀，至西班牙人撤离（1569年）止。'),
     P(1569, 1711, 'The independent kingdom of Calos', '独立之卡洛斯王国', 'From the Spanish withdrawal (1569): Pedro and the later kings, the war with '
       'the Tocobaga and Spain\'s attack of 1614, the failed ransom expedition (1680) and the Franciscans\' brief mission (1697), until the slave '
       'raids broke the kingdom (c. 1711).', '自西班牙人撤离（1569年）起：佩德罗与其后诸王，与托科巴加人之战及西班牙1614年之进攻，失败之赎俘远征（1680年）与方济各会之短暂传教'
       '（1697年），至奴隶劫掠摧毁该王国（约1711年）止。', long=('the kingdom beyond the Spanish record', '西班牙记载以外之王国'))], SL_)
SRC[CLU] = SL_
# Powhatan (D2 a)
SP_ = X2(W, POW, WSN, XNA)
POWH = NEW(dict(evidence_tier='A', name_en='Powhatan paramount chiefdom', name_zh='波瓦坦最高酋邦', founder_en='Wahunsenacawh (Powhatan)',
                founder_zh='瓦洪塞纳考（波瓦坦）', present_day_codes='USA', enwiki='Powhatan Confederacy', wikidata='Q141444878'),
    SPAN(1570, 1646, CA, XA, PB, SP_,
        'Planned add (S363 C014; W12; D2 a), under the Oceania reading of I1 (S147 R1 a): Wahunsenacawh, the mamanatowick, inherited "about 4–6 '
        'tribes" at the falls of the James and built a paramountcy of about thirty tribes and petty chiefdoms whose weroances paid him tribute, '
        'from Werowocomoco and later Orapax and Matchut; 14,000–21,000 people in 1607. The stored start, c. 1570, is the first attested ruler\'s '
        'inheritance (Encyclopedia.com: he "consolidates his power" by 1590); no earlier start is claimed. Evidence tier A (I4 v1.24): first '
        'contemporary record 1607 (the Jamestown colonists), before the midpoint. Ends 1646: Berkeley\'s forces captured Opechancanough, who was '
        'shot at Jamestown, and his successor Necotowance made the treaty of October 1646, which made the remaining tribes tributary to Virginia '
        '(WorldStatesmen: "from 1646, subject"). Nominal end: 1677 (Cockacoeske of the Pamunkey recognised over the tributary tribes by the Treaty '
        'of Middle Plantation).',
        '计划列入（S363 C014；W12；D2 a），依I1大洋洲解读（S147 R1 a）：马马纳托维克瓦洪塞纳考于詹姆斯河瀑布处继承“约四至六个部落”，建立约三十个部落与小酋邦之最高统辖，'
        '诸部首领（weroance）向其纳贡，驻于韦罗沃科莫科，后迁奥拉帕克斯与马丘特；1607年人口一万四千至两万一千。所存起始约1570年为首位可考统治者之继承（百科全书网：1590年'
        '前“巩固其权力”）；不另立更早之起始。证据等级A（I4 v1.24）：最早同时代记载为1607年（詹姆斯敦殖民者），早于中点。1646年终：伯克利之部队擒获奥佩坎卡诺，其于詹姆斯敦遭枪杀，'
        '继任者内科托万斯于1646年10月订约，使余下诸部成为弗吉尼亚之纳贡者（WorldStatesmen：“1646年起为臣属”）。名义终止：1677年（《中种植园条约》承认帕芒基之科卡科斯克统辖纳贡诸部）。'),
    [P(1570, 1618, 'Wahunsenacawh\'s paramountcy', '瓦洪塞纳考之最高统辖', 'From Wahunsenacawh\'s inheritance (c. 1570): the conquests and alliances that '
       'built Tsenacommacah, the destruction of the Chesapeake, Jamestown (1607), the First Anglo-Powhatan War and the peace of Pocahontas\'s marriage '
       '(1614), until his death (1618).', '自瓦洪塞纳考继位（约1570年）起：以征服与联盟建立策纳科马卡，消灭切萨皮克人，詹姆斯敦（1607年），第一次英国—波瓦坦战争与波卡洪塔斯'
       '婚姻带来之和平（1614年），至其去世（1618年）止。'),
     P(1618, 1646, 'Opechancanough\'s wars', '奥佩坎卡诺之战争', 'From Wahunsenacawh\'s death (1618): Opitchapam as mamanatowick with Opechancanough as '
       'war chief, the attack of 1622 and the Second Anglo-Powhatan War, Opechancanough\'s rule from about 1629 and the attack of 1644, until his '
       'capture and the treaty of 1646.', '自瓦洪塞纳考去世（1618年）起：奥皮查帕姆任马马纳托维克，奥佩坎卡诺任战争首领，1622年之袭击与第二次英国—波瓦坦战争，约1629年起奥佩坎卡诺'
       '执政及1644年之袭击，至其被擒与1646年条约止。')], SP_)
SRC[POWH] = SP_
# the Wendat Confederacy (D6 a)
SW_ = X2(W, IRQ, WSN, XNA)
WEN = NEW(dict(evidence_tier='A', name_en='Wendat Confederacy', name_zh='温达特联盟', qualifier_en='Huron Confederacy', qualifier_zh='休伦联盟',
               present_day_codes='CAN'),
    SPAN(1590, 1649, CA, XA, PB, SW_,
        'Tested in B1 (S363 C015) and added under I5 v1.12 step 1 (D6 a): the Attignawantan (Bear), Attigneenongnahac (Cord), Arendarhonon (Rock) and '
        'Tahontaenrat (Deer) nations of Wendake shared "a common territory and a common council" (Pointurier, after Trigger), whose capital in the '
        'Jesuit period was Ossossane; the French treated with them as one ally (Champlain 1609, 1615–1616) and they were "one of the principal '
        'Indigenous powers of the Great Lakes region" (enwiki), 20,000–40,000 people at contact. Traditional (nominal) start: 15th century (the '
        'union of the Bear and the Cord, the Jesuits\' tradition). The stored start, c. 1590, is the Rock\'s joining, which made the confederacy of '
        'the colonial record (Champlain: their arrival about 1590). Evidence tier A (I4 v1.24): first contemporary record 1609 (Champlain\'s alliance '
        'with Atironta of the Arendarhonon), before the midpoint. Ends 1649, when the Haudenosaunee destroyed Saint-Ignace and Saint-Louis and the '
        'Wendat burned their towns and scattered to Gahoendoe, Quebec and the Petun (D6 b: non_polity). The refugees did not restore the '
        'confederacy, so no later end is recorded. No ruler rows: the council had no single head.',
        '于B1检验（S363 C015），依I5 v1.12第一步列入（D6 a）：温达克之阿廷尼亚万坦（熊）、阿廷尼农纳哈克（绳）、阿伦达洪农（岩）与塔洪坦拉特（鹿）诸族共享“共同领土与共同议会”'
        '（普安蒂里耶，据特里格），耶稣会时期以奥索萨内为都；法国人视之为同一盟友（尚普兰1609、1615—1616年），为“五大湖地区主要原住民势力之一”（英文维基），接触时人口两万至四万。'
        '传统（名义）起始：15世纪（熊族与绳族之联合，耶稣会士所记传说）。所存起始约1590年为岩族加入之年，由此成为殖民记载中之联盟（尚普兰：其约于1590年迁入）。证据等级A（I4 v1.24）：'
        '最早同时代记载为1609年（尚普兰与阿伦达洪农之阿蒂龙塔结盟），早于中点。1649年终：时豪德诺索尼人摧毁圣伊尼亚斯与圣路易，温达特人焚其城镇，散往加洪多埃岛、魁北克与佩通人'
        '（D6 b：非政体）。流亡者未恢复联盟，故不另记其后之终止。不录统治者：议会无单一首领。'),
    [P(1590, 1649, 'The confederacy of Wendake', '温达克联盟', 'From the Rock\'s joining (c. 1590): the Deer (c. 1610), the French alliance and trade, the '
       'Récollet and Jesuit missions, the epidemics of 1634–1640 and the Beaver Wars, until the destruction of Huronia (1649).', '自岩族加入（约1590年）起：'
       '鹿族加入（约1610年），与法国结盟通商，方济各会与耶稣会传教，1634—1640年之瘟疫与海狸战争，至休伦尼亚覆灭（1649年）止。')], SW_)
SRC[WEN] = SW_
# the Wampanoag (D7 a)
SM_ = X2(W, NEN, WSN, XNA)
WAM = NEW(dict(evidence_tier='A', name_en='Wampanoag', name_zh='万帕诺亚格', qualifier_en='Pokanoket', qualifier_zh='波卡诺基特', founder_en='Massasoit (Ousamequin)',
               founder_zh='马萨索伊特（乌萨梅昆）', present_day_codes='USA'),
    SPAN(1620, 1671, CA, XA, PB, SM_,
        'Tested in B1 (S363 C016) and added under the Oceania reading of I1 (D7 a): Massasoit Ousamequin, the "great sachem" at Sowams, "held the '
        'allegiance of lesser Pokanoket sachems" from Cape Cod and Martha\'s Vineyard to Narragansett Bay and dealt with Plymouth for them, followed '
        'by his sons Wamsutta and Metacom: some fifty years of paramount rule in the record. The stored start, c. 1620, is the first attested ruler '
        'at the Pilgrims\' arrival (WorldStatesmen: "bf.1620"); no earlier start is claimed. Evidence tier A (I4 v1.24): first contemporary record '
        '1621 (Mourt\'s Relation and Bradford), before the midpoint. The peace of 1621 with Plymouth was an alliance; the colony first acted on it '
        'as protector in the Taunton agreement of April 1671, under which Metacom acknowledged himself subject, gave up his guns and was fined by '
        'the Plymouth court for failing to (the S297 R3 a reading, S363 R2 a; D7 b: 1676). Ends 1671. Nominal end: 1676 (Metacom led the '
        'Wampanoag in King Philip\'s War until he was killed at Mount Hope).',
        '于B1检验（S363 C016），依I1大洋洲解读列入（D7 a）：驻于索瓦姆斯之“大萨切姆”马萨索伊特乌萨梅昆“得诸小波卡诺基特萨切姆之效忠”，自科德角与玛莎葡萄园岛至纳拉甘西特湾，'
        '并代表彼等与普利茅斯交涉，其后为其子万苏塔与梅塔科姆：记载中约五十年之最高统辖。所存起始约1620年为清教徒抵达时之首位可考统治者（WorldStatesmen：“1620年以前”）；不另立更早之'
        '起始。证据等级A（I4 v1.24）：最早同时代记载为1621年（《莫特记述》与布拉德福德），早于中点。1621年与普利茅斯之和约为同盟；殖民地首次以保护者身份执行之，为1671年4月之汤顿协议，'
        '梅塔科姆承认自身为臣属并交出枪械，因未履行而遭普利茅斯法庭罚款（S297 R3 a解读，S363 R2 a；D7 b：1676年）。1671年终。名义终止：1676年（梅塔科姆率万帕诺亚格人进行菲利普王'
        '战争，至于霍普山被杀）。'),
    [P(1620, 1671, 'The great sachems of Pokanoket', '波卡诺基特之大萨切姆', 'From Massasoit\'s paramountcy at the Pilgrims\' arrival (c. 1620): the treaty '
       'of 1621, the rivalry with the Narragansett, Wamsutta (1661–1662) and Metacom, until the Taunton agreement (1671).', '自清教徒抵达时马萨索伊特之最高统辖'
       '（约1620年）起：1621年条约，与纳拉甘西特人之争，万苏塔（1661—1662年）与梅塔科姆，至汤顿协议（1671年）止。')], SM_)
SRC[WAM] = SM_
# the Narragansett (D7 a)
NAR = NEW(dict(evidence_tier='A', name_en='Narragansett', name_zh='纳拉甘西特', founder_en='', founder_zh='', present_day_codes='USA'),
    SPAN(1620, 1645, CA, XA, PB, SM_,
        'Tested in B1 (S363 C016) and added under the Oceania reading of I1 (D7 a): the chief sachems Canonicus and, from the early 1630s, '
        'Miantonomi ruled the Narragansett and their tributaries (the Eastern Niantic, Block Island, the Shawomet and Pawtuxet sachems) from the '
        'west of Narragansett Bay; Roger Williams: "Their Government is Monarchicall"; WorldStatesmen names Canonicus\'s predecessors (Tashtasuck, '
        'Canonicus I). The stored start, c. 1620, is the first attested ruler at the English arrival (WorldStatesmen: Canonicus "bf.1615"); '
        'Traditional (nominal) start: c. 1524 (Tashtasuck, in the genealogy recorded in 1703). Evidence tier A (I4 v1.24): first contemporary '
        'record 1622 (Canonicus\'s challenge to Plymouth, Bradford), before the midpoint. The Treaty of Hartford (1638) made the English arbiters of '
        'the Narragansett\'s quarrels with the Mohegan; the United Colonies acted on it in 1643–1645, approving Miantonomi\'s execution and, when '
        'Pessicus renewed the war, forcing the treaty of August 1645 with its wampum indemnity and hostages (the S297 R3 a reading, S363 R2 a; D7 '
        'b: 1676). The submission of 1644 to Charles I was not acted on by the crown. Ends 1645. Nominal end: 1676 (the chief sachems Pessicus and '
        'Canonchet until the Great Swamp Fight and Canonchet\'s capture).',
        '于B1检验（S363 C016），依I1大洋洲解读列入（D7 a）：首席萨切姆卡诺尼库斯及1630年代初起之米安托诺米自纳拉甘西特湾以西统治纳拉甘西特人及其纳贡者（东尼安蒂克、布洛克岛、'
        '沙沃梅特与帕图克塞特之萨切姆）；罗杰·威廉斯：“其政体为君主制”；WorldStatesmen载卡诺尼库斯之前任（塔什塔萨克、卡诺尼库斯一世）。所存起始约1620年为英国人抵达时之首位可考'
        '统治者（WorldStatesmen：卡诺尼库斯“1615年以前”）；传统（名义）起始：约1524年（塔什塔萨克，见1703年所录世系）。证据等级A（I4 v1.24）：最早同时代记载为1622年（卡诺尼库斯向'
        '普利茅斯挑战，布拉德福德），早于中点。《哈特福德条约》（1638年）使英国人成为纳拉甘西特与莫希干争端之仲裁者；联合殖民地于1643—1645年执行之，批准处决米安托诺米，并于佩西库斯'
        '重启战端时强加1645年8月之条约，索取贝币赔偿与人质（S297 R3 a解读，S363 R2 a；D7 b：1676年）。1644年向查理一世之归顺未经王室执行。1645年终。名义终止：1676年（首席萨切姆'
        '佩西库斯与卡农切特，至大沼泽之战与卡农切特被擒）。'),
    [P(1620, 1645, 'The chief sachems of Narragansett', '纳拉甘西特之首席萨切姆', 'From Canonicus\'s rule at the English arrival (c. 1620): the challenge to '
       'Plymouth (1622), the land for Providence (1636), the Pequot War with the English, Miantonomi\'s war on the Mohegan and his death (1643), the '
       'submission to Charles I, until the treaty of 1645.', '自英国人抵达时卡诺尼库斯之统治（约1620年）起：向普利茅斯挑战（1622年），授地建普罗维登斯（1636年），与英国人共战'
       '佩克特战争，米安托诺米攻莫希干人及其死（1643年），归顺查理一世，至1645年条约止。')], SM_)
SRC[NAR] = SM_
NEWP = (CAH, HAU, CLU, POWH, WEN, WAM, NAR)
PH = {p: [x['phase_id'] for x in d.phases(p)] for p in NEWP}

# ------------------------------------------------------------------ 2. RULERS (a source on every row)
N_ADD = 0
def add(pid_, en, zh, s, e, title, nen, nzh, cert=PB, role='monarch', sp=XA, ep=XA, acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
MW, GS, KG = 'title.mamanatowick', 'title.grand_sachem', 'title.king'
# Powhatan (D2 a): enwiki against WorldStatesmen (Pamunkey) and Encyclopedia Virginia
add(POWH, 'Wahunsenacawh', '瓦洪塞纳考', 1570, 1618, MW, 'Mamanatowick, c. 1570 – April 1618; "Powhatan" to the English; inherited four to six tribes and '
    'built the paramountcy; stepped aside in 1617 (Encyclopedia Virginia) and died in April 1618 (WorldStatesmen "15.. - 1618")', '马马纳托维克，约1570年—'
    '1618年4月；英国人称之为“波瓦坦”；继承四至六个部落并建立最高统辖；1617年退位（《弗吉尼亚百科全书》），1618年4月去世（WorldStatesmen“15..—1618”）', sp=CA,
    alt_name_en='Powhatan', alt_name_zh='波瓦坦')
add(POWH, 'Opitchapam', '奥皮查帕姆', 1618, 1629, MW, 'Mamanatowick, 1618 – c. 1629; took the name Otiotan (Itoyatin) as paramount chief, the "peace chief" '
    'while Opechancanough held power (WorldStatesmen 1618–1629; the Tsenacommacah infobox 1618–1619, D2 b)', '马马纳托维克，1618年—约1629年；任最高酋长后改名'
    '奥蒂奥坦（伊托亚廷），为“和平首领”而奥佩坎卡诺掌权（WorldStatesmen 1618—1629年；策纳科马卡信息框1618—1619年，D2 b）', ep=CA, alt_name_en='Otiotan', alt_name_zh='奥蒂奥坦')
add(POWH, 'Opechancanough', '奥佩坎卡诺', 1618, 1629, MW, 'War chief and effective ruler, 1618 – c. 1629, under Opitchapam (enwiki: he "effectively became the '
    'Powhatan"; led the attack of 1622)', '战争首领与实际统治者，1618年—约1629年，于奥皮查帕姆之下（英文维基：“实际成为波瓦坦”；领导1622年之袭击）', role='effective_ruler', ep=CA)
add(POWH, 'Opechancanough', '奥佩坎卡诺', 1629, 1646, MW, 'Mamanatowick, c. 1629 – 1646; led the attack of April 1644; captured by Berkeley\'s forces in '
    '1646 and shot by a guard at Jamestown (WorldStatesmen 1629–1646)', '马马纳托维克，约1629—1646年；领导1644年4月之袭击；1646年为伯克利之部队所擒，于詹姆斯敦为守卫枪杀'
    '（WorldStatesmen 1629—1646年）', sp=CA)
# the Calusa (D3 a): enwiki "Calusa" and "Carlos (Calusa)" against Worth and FHQ 59(4)
add(CLU, 'Senquene', '森克内', 1545, 1556, KG, 'King, fl. c. 1545 – c. 1556; succeeded his brother (name unknown) and ruled as regent for Felipe, then passed '
    'the throne to his son Carlos (Fontaneda; "Carlos I" in some Spanish sources)', '国王，约1545—约1556年在位；继其兄（名不详），先为费利佩摄政，后传位于其子卡洛斯'
    '（丰塔内达；部分西班牙资料称“卡洛斯一世”）', sp='floruit', ep=CA, cert=DP)
add(CLU, 'Carlos', '卡洛斯', 1556, 1567, KG, 'King, c. 1556 – 1567; Caalus, called Carlos by the Spanish; allied with Menéndez (1566), who married his '
    'sister Antonia; killed by the Spanish officers at San Antón (1567)', '国王，约1556—1567年；名卡卢斯，西班牙人称卡洛斯；与梅嫩德斯结盟（1566年），后者娶其妹安东尼娅；'
    '于圣安东为西班牙军官所杀（1567年）', sp=CA, alt_name_en='Caalus', alt_name_zh='卡卢斯')
add(CLU, 'Felipe', '费利佩', 1567, 1569, KG, 'King, 1567 – 1569; cousin and brother-in-law of Carlos, installed with Spanish support; killed with about '
    'twenty supporters by Menéndez Márquez (1569)', '国王，1567—1569年；卡洛斯之堂兄弟兼姻亲，经西班牙人支持即位；与约二十名支持者为梅嫩德斯·马尔克斯所杀（1569年）')
add(CLU, 'Pedro', '佩德罗', 1569, '', KG, 'King from 1569; another cousin of Carlos; the end of his reign and the later kings\' names are not in the sources '
    'read', '国王，1569年起；卡洛斯之另一堂兄弟；其在位之终及其后诸王之名未见于所读资料', ep='unknown')
# the Wampanoag (D7 a): enwiki against WorldStatesmen (Aquinnah)
add(WAM, 'Massasoit', '马萨索伊特', 1620, 1661, GS, 'Grand sachem, c. 1620 – 1661; Ousamequin, "Massasoit" being his title; made the treaty of 1621 with '
    'Plymouth (WorldStatesmen "bf.1620 – 1661")', '大萨切姆，约1620—1661年；名乌萨梅昆，“马萨索伊特”为其称号；与普利茅斯订1621年条约（WorldStatesmen“1620年以前—1661”）',
    sp=CA, alt_name_en='Ousamequin', alt_name_zh='乌萨梅昆')
add(WAM, 'Wamsutta', '万苏塔', 1661, 1662, GS, 'Grand sachem, 1661 – 1662; called Alexander by the English; died after being taken to Plymouth to answer '
    'for his land sales', '大萨切姆，1661—1662年；英国人称亚历山大；被带往普利茅斯就其出售土地一事质询后去世', alt_name_en='Alexander', alt_name_zh='亚历山大')
add(WAM, 'Metacom', '梅塔科姆', 1662, 1671, GS, 'Grand sachem, 1662 – 1671 in the polity\'s span; called Philip by the English; accepted the Taunton '
    'agreement (April 1671) and led King Philip\'s War until he was killed (12 August 1676)', '大萨切姆，1662—1671年（本政体存续期内）；英国人称菲利普；接受汤顿协议'
    '（1671年4月），领导菲利普王战争至被杀（1676年8月12日）', alt_name_en='Philip', alt_name_zh='菲利普')
# the Narragansett (D7 a): enwiki against WorldStatesmen and the act of 1644 (OUP)
add(NAR, 'Canonicus', '卡诺尼库斯', 1620, 1645, GS, 'Chief sachem, c. 1620 – 1645 in the polity\'s span (WorldStatesmen "bf.1615 - 1647"); senior partner of '
    'Miantonomi and then of Pessicus; died 4 June 1647', '首席萨切姆，约1620—1645年（本政体存续期内；WorldStatesmen“1615年以前—1647”）；先后为米安托诺米与佩西库斯之'
    '资深共治者；1647年6月4日去世', sp=CA)
add(NAR, 'Miantonomi', '米安托诺米', 1632, 1643, GS, 'Chief sachem jointly with his uncle Canonicus, c. 1632 – September 1643 ("the sachem, who was joined '
    'with Canonicus", Winthrop 1632); captured by Uncas and killed with the United Colonies\' approval', '与其叔卡诺尼库斯共为首席萨切姆，约1632年—1643年9月'
    '（温思罗普1632年：“与卡诺尼库斯共治之萨切姆”）；为昂卡斯所擒，经联合殖民地批准处死', sp=CA)
add(NAR, 'Pessicus', '佩西库斯', 1643, 1645, GS, 'Chief sachem jointly with Canonicus, 1643 – 1645 in the polity\'s span; "Chief Sachem, and successor of '
    'that late deceased Miantonomy" (the act of 1644); renewed the war on the Mohegan (1644–1645)', '与卡诺尼库斯共为首席萨切姆，1643—1645年（本政体存续期内）；'
    '“已故米安托诺米之继任者首席萨切姆”（1644年文书）；重启对莫希干人之战（1644—1645年）')

# ------------------------------------------------------------------ 3. attributes (§7): dated rows
SPANS = {CAH: (1050, 1200), HAU: (1450, 1777), CLU: (1513, 1711), POWH: (1570, 1646), WEN: (1590, 1649), WAM: (1620, 1671), NAR: (1620, 1645)}
def A(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None):
    s0, e0 = SPANS[pid_]
    s1, e1 = (s0 if s is None else s), (e0 if e is None else e)
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s1), end=str(e1), start_precision=CA if s1 == s0 and s0 in (1050, 1450, 1513, 1570, 1590, 1620) else '',
                    end_precision=CA if (e1 == e0 and e0 in (1200, 1711)) else '', is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])
IND = 'rel.american_indigenous'
A(CAH, 'capital', 'place.cahokia', 'seat', 'Cahokia, Monks Mound and the Grand Plaza', '卡霍基亚，僧侣丘与大广场', CT)
A(CAH, 'government_type', 'gov.mon', '', 'A paramount chief (or sacred ruler) at Cahokia; the literature divides over a chiefdom and an early state', '卡霍基亚之最高酋长'
  '（或神圣统治者）；学界对酋邦与早期国家看法分歧', DP)
A(CAH, 'religion', IND, 'predominant', 'The Mississippian cults of Cahokia (the woodhenges, the Mound 72 offerings)', '卡霍基亚之密西西比崇拜（木阵、72号丘之献祭）', PB)
A(HAU, 'capital', 'place.onondaga_village', 'seat', 'Onondaga, the firekeepers\' town where the Grand Council met', '奥农达加，守火者之镇，大议会集会之所', CT)
A(HAU, 'government_type', 'gov.confed.tribal', '', 'The Grand Council of fifty hereditary sachems of the member nations, deciding by consensus', '各成员族五十位世袭酋长之'
  '大议会，以共识决策', CT)
A(HAU, 'language', 'lang.iroquoian', 'predominant', 'The Mohawk, Oneida, Onondaga, Cayuga, Seneca and Tuscarora languages', '莫霍克、奥奈达、奥农达加、卡尤加、塞内卡与'
  '图斯卡罗拉诸语', CT)
A(HAU, 'ethnic_group', 'eth.haudenosaunee', 'predominant', 'The five (from 1722 six) nations, with adopted captives of the Beaver Wars', '五族（1722年起六族），并有'
  '海狸战争中收养之俘虏', PB)
A(HAU, 'religion', IND, 'predominant', 'The Longhouse ceremonies and the Condolence; Catholic converts among the Mohawk from the 1660s (Kahnawake)', '长屋仪式与'
  '吊唁仪式；1660年代起莫霍克人中有天主教皈依者（卡纳瓦克）', PB)
A(CLU, 'capital', 'place.mound_key', 'seat', 'Calos on Mound Key, with the king\'s house', '芒德岛之卡洛斯，有王宫', CT)
A(CLU, 'government_type', 'gov.mon', '', 'A paramount king with a military leader and a chief priest, succeeding within the royal lineage', '最高国王，下有军事首领'
  '与大祭司，于王族内继承', CT)
A(CLU, 'language', 'lang.calusa', 'predominant', 'Calusa, known from a few words recorded by Fontaneda and the Jesuits', '卡卢萨语，仅见于丰塔内达与耶稣会士所记少数词语', PB)
A(CLU, 'ethnic_group', 'eth.calusa', 'predominant', 'The Calusa and their tributaries of south Florida', '卡卢萨人及南佛罗里达之纳贡诸族', PB)
A(CLU, 'religion', IND, 'predominant', 'The Calusa cult of the chief priest and the three souls; the missions of 1567–1569 and 1697 failed', '卡卢萨人之大祭司崇拜与'
  '三魂信仰；1567—1569年与1697年之传教失败', CT)
A(POWH, 'capital', 'place.werowocomoco', 'seat', 'Werowocomoco on the York River, until Wahunsenacawh moved to Orapax (1609)', '约克河畔之韦罗沃科莫科，'
  '至瓦洪塞纳考迁往奥拉帕克斯（1609年）', CT, e=1609)
A(POWH, 'government_type', 'gov.mon', '', 'The mamanatowick over the weroances of about thirty tribes, with a council of advisers (cockarouses)', '马马纳托维克统辖'
  '约三十个部落之首领，有顾问议会（cockarouse）', CT)
A(POWH, 'language', 'lang.powhatan', 'predominant', 'Powhatan, an Eastern Algonquian language', '波瓦坦语，一种东阿尔冈昆语', CT)
A(POWH, 'ethnic_group', 'eth.powhatan', 'predominant', 'The Algonquian tribes of Tsenacommacah (Pamunkey, Mattaponi, Chickahominy and others)', '策纳科马卡之阿尔冈昆'
  '诸部（帕芒基、马塔波尼、奇卡霍米尼等）', CT)
A(POWH, 'religion', IND, 'predominant', 'The Powhatan religion of Okeus and the quiocosuks (priests)', '奥克乌斯与祭司（quiocosuk）之波瓦坦宗教', CT)
A(WEN, 'capital', 'place.ossossane', 'seat', 'Ossossane, the principal Attignawantan town, the capital in the Jesuit period', '奥索萨内，阿廷尼亚万坦之主镇，耶稣会时期之都', PB)
A(WEN, 'government_type', 'gov.confed.tribal', '', 'The confederacy council of the civil chiefs of the member nations', '成员诸族民事首领之联盟议会', CT)
A(WEN, 'language', 'lang.wyandot', 'predominant', 'Wendat, a Northern Iroquoian language', '温达特语，一种北部易洛魁语', CT)
A(WEN, 'ethnic_group', 'eth.wendat', 'predominant', 'The Bear, Cord, Rock and Deer nations', '熊、绳、岩与鹿诸族', CT)
A(WEN, 'religion', IND, 'predominant', 'The Wendat religion and the Feast of the Dead; Christian converts of the Jesuit missions in the 1640s', '温达特宗教与亡灵节；'
  '1640年代耶稣会传教所之基督教皈依者', PB)
A(WAM, 'capital', 'place.sowams', 'seat', 'Sowams at Pokanoket; Metacom at Mount Hope (Montaup)', '波卡诺基特之索瓦姆斯；梅塔科姆驻霍普山（蒙陶普）', PB)
A(WAM, 'government_type', 'gov.mon', '', 'The great sachem over the lesser sachems of the Pokanoket confederacy', '大萨切姆统辖波卡诺基特联盟诸小萨切姆', CT)
A(WAM, 'language', 'lang.massachusett', 'predominant', 'Massachusett (Wôpanâak)', '马萨诸塞语（沃帕纳克语）', CT)
A(WAM, 'ethnic_group', 'eth.wampanoag', 'predominant', 'The Wampanoag of Pokanoket, Cape Cod and the islands', '波卡诺基特、科德角与诸岛之万帕诺亚格人', CT)
A(WAM, 'religion', IND, 'predominant', 'The Wampanoag religion; the "praying towns" of converts from the 1650s', '万帕诺亚格宗教；1650年代起皈依者之“祈祷镇”', PB)
A(NAR, 'government_type', 'gov.mon', '', 'Chief sachems ruling jointly over the lesser sachems ("Their Government is Monarchicall", Williams)', '首席萨切姆共同统辖诸小'
  '萨切姆（威廉斯：“其政体为君主制”）', CT)
A(NAR, 'language', 'lang.narragansett', 'predominant', 'Narragansett, recorded in Williams\'s Key into the Language of America (1643)', '纳拉甘西特语，见于威廉斯'
  '《美洲语言入门》（1643年）', CT)
A(NAR, 'ethnic_group', 'eth.narragansett', 'predominant', 'The Narragansett and their tributaries', '纳拉甘西特人及其纳贡者', CT)
A(NAR, 'religion', IND, 'predominant', 'The Narragansett religion of Cautantowwit', '考坦托维特之纳拉甘西特宗教', CT)

# ------------------------------------------------------------------ 4. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (CAH, 'historiographic', 'Greater Cahokia', '大卡霍基亚', '', '', 'The polity of the American Bottom (Pauketat)', '美国河谷之政体（波克塔特）'),
        (HAU, 'alternative', 'Iroquois Confederacy', '易洛魁联盟', '', '', 'The French and English name', '法国人与英国人之称'),
        (HAU, 'alternative', 'Five Nations', '五族', 1450, 1722, 'Before the Tuscarora joined', '图斯卡罗拉人加入以前'),
        (HAU, 'alternative', 'Six Nations', '六族', 1722, 1777, 'From the Tuscarora\'s admission (1722)', '自图斯卡罗拉人加入（1722年）起'),
        (HAU, 'alternative', 'League of Peace', '和平联盟', '', '', 'The Great League of Peace of the Great Law', '《和平大法》之和平大联盟'),
        (CLU, 'alternative', 'Escampaba', '埃斯坎帕巴', '', '', 'The kingdom\'s name in Rogel\'s letters', '罗赫尔书信中之王国名'),
        (POWH, 'alternative', 'Tsenacommacah', '策纳科马卡', '', '', 'The Powhatan name of their land ("densely inhabited land")', '波瓦坦人对其土地之称（“人烟稠密之地”）'),
        (POWH, 'alternative', 'Powhatan Confederacy', '波瓦坦联盟', '', '', 'The common English name', '常用英文名'),
        (WEN, 'alternative', 'Wendake', '温达克', '', '', 'The Wendat name of their land', '温达特人对其土地之称'),
        (WEN, 'alternative', 'Huronia', '休伦尼亚', '', '', 'The French name of the Wendat country', '法国人对温达特地区之称'),
        (WAM, 'alternative', 'Pokanoket confederacy', '波卡诺基特联盟', '', '', 'After Massasoit\'s own people', '以马萨索伊特本族为名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 5. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
MEAS = {
  CAH: [(3, 1100, 'estimate', DP, 'rough: the American Bottom floodplain and its uplands around Cahokia', '粗略：卡霍基亚周围之美国河谷河漫滩及高地',
         0.03, 1100, 'estimate', DP, 'rough: the city of 10,200–15,300 (Benson et al.) to 15,000–20,000 (enwiki) and the floodplain centres', '粗略：城市一万零二百至'
         '一万五千三百人（本森等）至一万五千至两万人（英文维基），及河漫滩诸中心')],
  HAU: [(72.383, 1580, 'gis', CT, 'Cliopatria\'s "Haudenosaunee" layer for 1572–1639, 72,383 km²', 'Cliopatria“Haudenosaunee”1572—1639年图层，72,383平方公里',
         0.03, 1600, 'estimate', DP, 'rough: about 20,000 in recent estimates, 40,000 by Lescarbot\'s 8,000 warriors (1609)', '粗略：晚近估计约两万，据莱斯卡博所记八千战士'
         '（1609年）约四万'),
        (570.376, 1685, 'gis', DP, 'Cliopatria\'s "Haudenosaunee" layer for 1683–1686, 570,376 km², the hunting and war range of the Beaver Wars at its widest',
         'Cliopatria“Haudenosaunee”1683—1686年图层，570,376平方公里，海狸战争时期狩猎与征战范围之极', 0.025, 1660, 'estimate', DP, 'rough: about 25,000 in 1650 (Morgan) '
         'after the epidemics, with adopted captives', '粗略：瘟疫后1650年约两万五千（摩根），含收养之俘虏'),
        (72.578, 1740, 'gis', CT, 'Cliopatria\'s "Haudenosaunee" layer for 1734–1740, 72,578 km²', 'Cliopatria“Haudenosaunee”1734—1740年图层，72,578平方公里',
         0.012, 1740, 'estimate', DP, 'rough: about 10,000–12,000 in the mid-18th century (colonial counts of warriors)', '粗略：18世纪中叶约一万至一万二千（殖民地战士统计）')],
  CLU: [(15, 1566, 'estimate', DP, 'rough: southwest Florida from Charlotte Harbor to Marco Island and inland to Lake Okeechobee (Fontaneda)', '粗略：佛罗里达西南部，'
         '自夏洛特港至马可岛、内及奥基乔比湖（丰塔内达）', 0.02, 1566, 'estimate', DP, 'rough: "10,000 to several times that" at contact (enwiki)', '粗略：接触时“一万至数倍”'
         '（英文维基）'),
        (15, 1650, 'estimate', DP, 'rough: the same domain', '粗略：同一领域', 0.008, 1650, 'estimate', DP,
         'rough: reduced by epidemics; 1,700 people of several peoples left in the Keys in 1711 (enwiki)', '粗略：因瘟疫减少；1711年群岛尚余数族共一千七百人（英文维基）')],
  POWH: [(16, 1607, 'estimate', DP, 'rough: the coastal plain of Virginia between the James and the Potomac held by the tributary tribes', '粗略：纳贡诸部所据之'
          '詹姆斯河与波托马克河之间弗吉尼亚沿海平原', 0.015, 1607, 'estimate', PB, '14,000–21,000 in 1607 (enwiki)', '1607年一万四千至两万一千（英文维基）'),
         (12, 1630, 'estimate', DP, 'rough: the coastal plain less the English settlements along the James', '粗略：沿海平原扣除詹姆斯河沿岸之英国定居点',
          0.008, 1630, 'estimate', DP, 'rough: after the wars and the epidemics (enwiki: at least 75 per cent died in the 17th century)', '粗略：战争与瘟疫之后'
          '（英文维基：17世纪死亡至少百分之七十五）')],
  WEN: [(2.5, 1620, 'estimate', DP, 'rough: Wendake between Georgian Bay and Lake Simcoe', '粗略：乔治亚湾与锡姆科湖之间之温达克', 0.03, 1620, 'estimate', DP,
         '20,000–40,000 at contact (enwiki)', '接触时两万至四万（英文维基）')],
  WAM: [(5, 1630, 'estimate', DP, 'rough: southeastern Massachusetts and eastern Rhode Island from Pokanoket to Cape Cod', '粗略：自波卡诺基特至科德角之马萨诸塞东南部与'
         '罗得岛东部', 0.005, 1630, 'estimate', DP, 'rough: after the epidemic of 1615–1619, which killed most of a population of up to 40,000 (enwiki)', '粗略：1615—1619年'
         '瘟疫之后，原多达四万之人口大半死亡（英文维基）')],
  NAR: [(2.5, 1635, 'estimate', DP, 'rough: the west side of Narragansett Bay and the tributary lands', '粗略：纳拉甘西特湾西岸及纳贡地', 0.008, 1635, 'estimate', DP, 'rough: the Narragansett, spared by the epidemic of 1616–1619, the largest people of southern New '
         'England', '粗略：纳拉甘西特人未受1616—1619年瘟疫波及，为南新英格兰最大之民族')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for pid_ in NEWP:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)

OURS = {sid for p in NEWP for sid, _, _ in ph_rows(p)}
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same rough estimate in another polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一政体之同一粗略估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 6. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
d.link_event('E04221', HAU, 'party', source=SH_)          # the Seven Years' War
ev('Rise of central Cahokia', '卡霍基亚中心之兴起', 'evt.unification', 1050, 1050, [(CAH, 'party', ST_)],
   'The "Big Bang" of the Lohmann phase: the planned construction of central Cahokia with its precincts at East St. Louis and St. Louis, the '
   'influx of people and the abandonment of the floodplain villages (c. 1050).', '洛曼期之“大爆发”：卡霍基亚中心及东圣路易斯、圣路易斯两区之规划营建，人口涌入，河漫滩诸村被弃'
   '（约1050年）。', SC_, certainty=PB, start_precision=CA, end_precision=CA)
ev('Droughts and the decline of Cahokia', '旱灾与卡霍基亚之衰落', 'evt.natural_disaster', 1175, 1200, [(CAH, 'affected', EN_)],
   'In a series of droughts (Benson, Pauketat and Cook) a palisade of some 20,000 logs went up around Monks Mound and the Grand Plaza; by the end of the Stirling phase (c. 1200) the population had '
   'fallen by about half (Benson, Pauketat and Cook).', '连年旱灾中（本森、波克塔特与库克）僧侣丘与大广场周围筑起约两万根原木之栅栏；至斯特林期末（约1200年）人口约减半（本森、波克塔特与库克）。', SC_, certainty=PB,
   start_precision=CA, end_precision=CA)
ev('Formation of the Haudenosaunee Confederacy', '豪德诺索尼联盟之形成', 'evt.unification', 1450, 1450, [(HAU, 'party', ST_)],
   'The Peacemaker Deganawida, Hiawatha and Jigonhsasee united the Mohawk, Oneida, Onondaga, Cayuga and Seneca under the Great Law of Peace and '
   'won over Tadodaho of the Onondaga (dated between 1142 and the 16th century; c. 1450 by most archaeologists).', '和平使者德加纳维达、海华沙与吉贡萨西依《和平大法》'
   '联合莫霍克、奥奈达、奥农达加、卡尤加与塞内卡人，并争取奥农达加之塔多达霍（年代在1142年至16世纪之间；多数考古学家定为约1450年）。', SH_, certainty=DP, start_precision=CA,
   end_precision=CA)
ev('Arendarhonon joining of the Wendat Confederacy', '阿伦达洪农加入温达特联盟', 'evt.unification', 1590, 1590, [(WEN, 'party', ST_)],
   'The Rock nation moved into Wendake and joined the Bear and the Cord (about 1590, Champlain); the Deer followed about 1610.', '岩族迁入温达克并加入熊族与绳族'
   '（约1590年，尚普兰）；鹿族约于1610年继之。', SW_, certainty=PB, start_precision=CA, end_precision=CA)
ev('Champlain\'s battle with the Mohawk', '尚普兰与莫霍克人之战', 'evt.battle', 1609, 1609, [(HAU, 'party', PH_), (WEN, 'party', '')],
   'Champlain, with Wendat, Algonquin and Innu allies, routed a Mohawk war party on Lake Champlain (30 July 1609), killing two war chiefs with '
   'his arquebus.', '尚普兰率温达特、阿尔冈昆与因努盟友于尚普兰湖击溃一支莫霍克战队（1609年7月30日），以火绳枪击毙两名战争首领。', SH_)
ev('Beaver Wars', '海狸战争', 'evt.war', 1609, 1701, [(HAU, 'party', ''), (WEN, 'party', '')],
   'The wars of the Haudenosaunee for the fur trade and captives against the Wendat, Petun, Neutral, Erie, Susquehannock and the French and their '
   'allies, from 1609 to the Great Peace of 1701.', '豪德诺索尼人为皮毛贸易与俘虏而对温达特、佩通、中立、伊利、萨斯奎汉诺克人及法国人与其盟友之诸战，自1609年至1701年大和约。',
   SH_, wikidata='Q856216')
ev('Destruction of Huronia', '休伦尼亚之覆灭', 'evt.invasion', 1649, 1649, [(WEN, 'party', EN_), (HAU, 'party', '')],
   'A Haudenosaunee army of about 1,000 took Saint-Ignace and Saint-Louis (March 1649) and killed Brébeuf and Lalemant; the Wendat burned their '
   'towns and scattered.', '约一千人之豪德诺索尼军攻取圣伊尼亚斯与圣路易（1649年3月），杀布雷伯夫与拉勒芒；温达特人焚其城镇而散。', SW_)
ev('Wendat epidemics of 1634–1640', '1634—1640年温达特瘟疫', 'evt.epidemic', 1634, 1640, [(WEN, 'affected', '')],
   'Measles and smallpox carried from the French settlements killed about half the Wendat.', '自法国定居点传入之麻疹与天花致约半数温达特人死亡。', SW_)
ev('Great Peace of Montreal', '蒙特利尔大和约', 'evt.treaty', 1701, 1701, [(HAU, 'party', PH_)],
   'The Haudenosaunee and some thirty-nine nations of the Great Lakes made peace with New France at Montreal (4 August 1701); with the Nanfan '
   'Treaty with the English the League kept neutral between the empires.', '豪德诺索尼人与五大湖约三十九族于蒙特利尔与新法兰西媾和（1701年8月4日）；连同与英国人之南凡条约，'
   '联盟于列强之间保持中立。', SH_, wikidata='Q326028')
ev('Admission of the Tuscarora', '图斯卡罗拉人加入', 'evt.unification', 1722, 1722, [(HAU, 'party', '')],
   'After the Tuscarora War the Tuscarora moved north from Carolina and were admitted as the sixth nation under the Oneida (1722).', '图斯卡罗拉战争后，图斯卡罗拉人自'
   '卡罗来纳北迁，在奥奈达人支持下成为第六族（1722年）。', SH_, certainty=PB, start_precision=CA, end_precision=CA)
ev('Treaty of Fort Stanwix (1768)', '1768年斯坦威克斯堡条约', 'evt.treaty', 1768, 1768, [(HAU, 'party', '')],
   'Sir William Johnson and the Six Nations fixed the boundary line west of the colonies; the League ceded the lands south of the Ohio (5 November '
   '1768).', '威廉·约翰逊爵士与六族划定殖民地以西之界线；联盟割让俄亥俄河以南之地（1768年11月5日）。', SH_, wikidata='Q246501')
ev('Covering of the Haudenosaunee council fire', '豪德诺索尼议火之掩盖', 'evt.partition', 1777, 1777, [(HAU, 'party', EN_)],
   'Unable to agree on the war between Britain and the colonies, the Grand Council covered its fire at Onondaga after the epidemic of January '
   '1777; the Mohawk, Onondaga, Cayuga and Seneca fought with Britain and the Oneida and Tuscarora with the Americans (Oriskany, August 1777).',
   '大议会未能就英国与殖民地之战达成一致，于1777年1月瘟疫后在奥农达加掩盖议火；莫霍克、奥农达加、卡尤加与塞内卡人助英，奥奈达与图斯卡罗拉人助美（奥里斯卡尼，1777年8月）。', SH_)
ev('Ponce de León\'s battle with the Calusa', '庞塞·德莱昂与卡卢萨人之战', 'evt.battle', 1513, 1513, [(CLU, 'party', ST_)],
   'Twenty and then eighty Calusa war canoes attacked Ponce de León\'s ships on the southwest coast of Florida (June 1513).', '二十艘、继而八十艘卡卢萨战船袭击'
   '庞塞·德莱昂于佛罗里达西南海岸之船队（1513年6月）。', SL_)
ev('Defeat of Ponce de León\'s colony', '庞塞·德莱昂殖民之失败', 'evt.battle', 1521, 1521, [(CLU, 'party', '')],
   'The Calusa drove off Ponce de León\'s attempt to plant a colony and mortally wounded him (1521).', '卡卢萨人击退庞塞·德莱昂之殖民尝试并使其受致命伤（1521年）。', SL_)
ev('Menéndez\'s alliance with the Calusa', '梅嫩德斯与卡卢萨人之结盟', 'evt.treaty', 1566, 1566, [(CLU, 'party', '')],
   'Pedro Menéndez de Avilés made peace with Carlos at Mound Key, married his sister Antonia and left a garrison and the Jesuit mission of San '
   'Antón de Carlos (1566).', '佩德罗·梅嫩德斯·德阿维莱斯于芒德岛与卡洛斯媾和，娶其妹安东尼娅，留驻军与圣安东德卡洛斯耶稣会传教所（1566年）。', SL_)
ev('Spanish withdrawal from Calos', '西班牙人撤离卡洛斯', 'evt.succession', 1567, 1569, [(CLU, 'party', PH_)],
   'The Spanish officers killed Carlos (1567) and installed Felipe, then killed Felipe and about twenty of his men; the Calusa burned their town and '
   'the last garrison was withdrawn (June 1569).', '西班牙军官杀卡洛斯（1567年）并扶立费利佩，继而杀费利佩及其约二十人；卡卢萨人焚其镇，最后之驻军撤离（1569年6月）。', SL_)
ev('Slave raids on the Florida peninsula', '佛罗里达半岛之奴隶劫掠', 'evt.invasion', 1704, 1711, [(CLU, 'affected', EN_)],
   'Creek and Yamasee raiders armed by Carolina carried off thousands of the peoples of the peninsula; in 1711 the Spanish took 270 refugees, many '
   'of them Calusa, from the Keys to Cuba.', '卡罗来纳武装之克里克与雅马西劫掠者掳走半岛诸族数千人；1711年西班牙人自群岛将二百七十名难民（多为卡卢萨人）运往古巴。', SL_,
   certainty=PB, start_precision=CA)
ev('Founding of Jamestown', '詹姆斯敦之建立', 'evt.invasion', 1607, 1607, [(POWH, 'affected', '')],
   'The Virginia Company\'s colonists landed at Jamestown Island in the land of the Paspahegh (14 May 1607).', '弗吉尼亚公司之殖民者于帕斯帕赫人之地詹姆斯敦岛登陆'
   '（1607年5月14日）。', SP_)
ev('First Anglo-Powhatan War', '第一次英国—波瓦坦战争', 'evt.war', 1609, 1614, [(POWH, 'party', '')],
   'The war that began with the siege of Jamestown in the "Starving Time" (1609–1610) and ended with the marriage of Pocahontas and John Rolfe '
   '(1614).', '始于“饥饿时期”围困詹姆斯敦（1609—1610年）、终于波卡洪塔斯与约翰·罗尔夫成婚（1614年）之战争。', SP_)
ev('Death of Wahunsenacawh', '瓦洪塞纳考之死', 'evt.succession', 1618, 1618, [(POWH, 'party', PH_)],
   'The mamanatowick died in April 1618; Opitchapam succeeded him and Opechancanough held the real power.', '马马纳托维克于1618年4月去世；奥皮查帕姆继位，实权在奥佩坎卡诺。', SP_)
ev('Second Anglo-Powhatan War', '第二次英国—波瓦坦战争', 'evt.war', 1622, 1632, [(POWH, 'party', '')],
   'Opechancanough\'s attack of 22 March 1622 killed 347 colonists; the war of raids that followed ended with a peace in 1632.', '奥佩坎卡诺于1622年3月22日之袭击'
   '杀死三百四十七名殖民者；其后之袭扰战以1632年之和约告终。', SP_, wikidata='Q616307')
ev('Third Anglo-Powhatan War', '第三次英国—波瓦坦战争', 'evt.war', 1644, 1646, [(POWH, 'party', EN_)],
   'Opechancanough\'s attack of 18 April 1644, his capture by Governor Berkeley (1646) and the treaty of October 1646 with Necotowance, which '
   'made the tribes tributary to Virginia.', '奥佩坎卡诺1644年4月18日之袭击，其为伯克利总督所擒（1646年），及1646年10月与内科托万斯所订条约，使诸部成为弗吉尼亚之纳贡者。', SP_)
ev('Plymouth–Wampanoag treaty', '普利茅斯—万帕诺亚格条约', 'evt.treaty', 1621, 1621, [(WAM, 'party', '')],
   'Massasoit and Governor Carver agreed on peace and mutual defence (22 March 1621); Massasoit was content to be the subject of King James.',
   '马萨索伊特与卡弗总督议定和平与共同防御（1621年3月22日）；马萨索伊特同意为詹姆斯王之臣属。', SM_)
ev('Pequot War', '佩克特战争', 'evt.war', 1636, 1638, [(NAR, 'party', '')],
   'Massachusetts Bay and Connecticut, with the Narragansett and Mohegan, destroyed the Pequot (the Mystic massacre, 26 May 1637); Sassacus was '
   'killed by the Mohawk.', '马萨诸塞湾与康涅狄格联合纳拉甘西特与莫希干人消灭佩克特人（神秘河屠杀，1637年5月26日）；萨萨卡斯为莫霍克人所杀。', SM_, wikidata='Q1207617')
ev('Treaty of Hartford (1638)', '1638年哈特福德条约', 'evt.treaty', 1638, 1638, [(NAR, 'party', '')],
   'The Connecticut towns, Miantonomi and Uncas divided the Pequot survivors and agreed that their quarrels would go to the English (21 September '
   '1638).', '康涅狄格诸镇、米安托诺米与昂卡斯瓜分佩克特幸存者，并约定其争端交英国人裁决（1638年9月21日）。', SM_, wikidata='Q27958272')
ev('Death of Miantonomi', '米安托诺米之死', 'evt.assassination', 1643, 1643, [(NAR, 'party', '')],
   'Captured by Uncas at the battle of the Great Plain, Miantonomi was handed to the Commissioners of the United Colonies, who sent him back to be '
   'killed by Uncas\'s brother (September 1643).', '米安托诺米于大平原之战为昂卡斯所擒，交联合殖民地专员，后者将其送回由昂卡斯之弟处死（1643年9月）。', SM_)
ev('Narragansett submission to Charles I', '纳拉甘西特归顺查理一世', 'evt.treaty', 1644, 1644, [(NAR, 'party', '')],
   'Pessicus and Canonicus placed the Narragansett under King Charles I to escape the authority of Massachusetts (19 April 1644).', '佩西库斯与卡诺尼库斯将纳拉甘西特'
   '置于查理一世之下，以摆脱马萨诸塞之管辖（1644年4月19日）。', SM_)
ev('Narragansett treaty of 1645', '1645年纳拉甘西特条约', 'evt.treaty', 1645, 1645, [(NAR, 'party', EN_)],
   'Threatened with invasion by the United Colonies, the Narragansett sachems agreed at Boston to end their war on the Mohegan, pay 2,000 fathoms '
   'of wampum and give hostages (August 1645).', '受联合殖民地入侵之威胁，纳拉甘西特诸萨切姆于波士顿同意停止对莫希干人之战，交付两千寻贝币并交出人质（1645年8月）。', SM_)
ev('Death of Massasoit', '马萨索伊特之死', 'evt.succession', 1661, 1661, [(WAM, 'party', '')],
   'Massasoit died (1661); his sons Wamsutta (to 1662) and Metacom succeeded him.', '马萨索伊特去世（1661年）；其子万苏塔（至1662年）与梅塔科姆相继继位。', SM_)
ev('Taunton agreement', '汤顿协议', 'evt.treaty', 1671, 1671, [(WAM, 'party', EN_)],
   'At Taunton (10 April 1671) Metacom renewed his submission to the king and agreed to surrender the Wampanoag\'s guns to Plymouth; for failing to, '
   'the Plymouth court fined him £100 (September 1671).', '梅塔科姆于汤顿（1671年4月10日）重申归顺国王，同意向普利茅斯交出万帕诺亚格人之枪械；因未履行而遭普利茅斯法庭罚款一百镑'
   '（1671年9月）。', SM_)

# ------------------------------------------------------------------ 7. records (D4–D9)
REC = []
def X(en, zh, s, e, out, ren, rzh, src, rel='', sp=CA, ep=CA):
    REC.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=out,
                               related_polity_id=rel, reason_en=ren + ' (S364)', reason_zh=rzh + '（S364）', source=src))
SX = X2(W, MSP, XNA)
X('Chaco Canyon and its successor at Aztec (the Chaco and Aztec regional systems, c. 850 – c. 1300)', '查科峡谷及其后继之阿兹特克遗址（查科与阿兹特克区域体系，约850—约1300年）',
  850, 1300, 'non_polity', 'Tested in B1 under tier C (S363 C002; D4 a). The great houses of Chaco Canyon (Pueblo Bonito, 828–1126), the roads and some '
  '150 outliers, and Aztec after about 1110, show a hierarchy and monuments, but the literature reads the system as a ritual and pilgrimage centre '
  'whose great houses held few residents, with no evidence that Chaco governed the outliers (T-C1, T-C4: central administration not shown); '
  'Cliopatria\'s layers (65,020 km² for 1040–1151) map the system\'s reach', '于B1依C级检验（S363 C002；D4 a）。查科峡谷之大屋（普韦布洛博尼托，828—1126年）、道路与约一百五十处'
  '外围点，及约1110年后之阿兹特克，显示层级与纪念性建筑，然学界多视该体系为祭祀与朝圣中心，大屋居民甚少，无证据表明查科管辖外围点（T-C1、T-C4：未见中央管理）；Cliopatria之图层'
  '（1040—1151年65,020平方公里）所示为该体系之影响范围', SX)
X('Moundville, Etowah and Spiro (c. 1000 – c. 1550)', '蒙德维尔、埃托瓦与斯皮罗（约1000—约1550年）', 1000, 1550, 'non_polity',
  'Tested in B1 under tier C and the Oceania reading (S363 C004; D4 a). Each was the paramount centre of one river valley (the Black Warrior, the '
  'Etowah, the Arkansas): Moundville of 1,000–3,000 people within its walls and 10,000 in the valley, Etowah "a series of cycling chiefdoms", '
  'Spiro a ceremonial and mortuary centre abandoned about 1450. A chiefdom of one district or valley is not a polity (I1, S147 R1 a), and no '
  'central administration beyond the valley is shown (T-C4)', '于B1依C级与大洋洲解读检验（S363 C004；D4 a）。三者各为一条河谷（黑勇士河、埃托瓦河、阿肯色河）之最高中心：'
  '蒙德维尔墙内一千至三千人，河谷中一万人；埃托瓦为“一系列循环之酋邦”；斯皮罗为祭祀与墓葬中心，约1450年废弃。一区或一谷之酋邦非政体（I1，S147 R1 a），亦未见河谷以外之中央管理（T-C4）', SX)
X('Mississippian paramount chiefdoms of the Spanish record (Coosa, Cofitachequi, Ocute, Apalachee, Tascalusa, Chiaha, Pacaha, Casqui, Quigualtam; 1539 – c. 1670)',
  '西班牙记载中之密西西比最高酋邦（库萨、科菲塔切奇、奥库特、阿帕拉奇、塔斯卡卢萨、奇亚哈、帕卡哈、卡斯基、基瓜尔塔姆；1539—约1670年）', 1539, 1670, 'non_polity',
  'Tested singly in B1 (S363 C012; D5 a) under the Oceania reading as the S352 R1 a note applies it (a paramount over several districts with '
  'tribute and a seat for about 25 years, shown by a predecessor or a dated conquest). Coosa "dominated several smaller chiefdoms" along 400 '
  'miles of the Appalachians when de Soto came (1540), and Luna\'s men found it diminished and its Napochies tributaries in revolt (1560): twenty '
  'years without a named ruler, a predecessor or a dated conquest. Cofitachequi was "much diminished, usurped by its subordinates" when Pardo '
  'came (1566); the others are known only from the de Soto year, and Apalachee became a mission province of Spanish Florida (1633). Under D5 b '
  'Coosa and Cofitachequi would be added', '于B1依S352 R1 a注释所用之大洋洲解读逐一检验（S363 C012；D5 a）（最高首领统辖数区，有贡赋与驻地约二十五年，须以前任或有年代之征服证明）。'
  '德索托到来时（1540年）库萨“支配数个较小之酋邦”，沿阿巴拉契亚山四百英里，卢纳之部下发现其已衰落而其纳波奇纳贡者叛离（1560年）：二十年，无具名统治者、前任或有年代之征服。'
  '帕尔多到来时（1566年）科菲塔切奇“已大为衰落，为其下属所篡”；其余仅见于德索托之年，阿帕拉奇则成为西属佛罗里达之传教省（1633年）。若取D5 b，库萨与科菲塔切奇将列入', SX)
X('Timucua chiefdoms (Saturiwa, Utina or Agua Dulce, Potano; 1562 – c. 1600)', '提姆夸诸酋邦（萨图里瓦、乌蒂纳即阿瓜杜尔塞、波塔诺；1562—约1600年）', 1562, 1600,
  'non_polity', 'Tested in B1 (S363 C013; D5 a). The French of Fort Caroline and the Spanish describe Saturiwa and Utina as chiefs over thirty or forty '
  'village chiefs, but each held one district of the St. Johns or the interior and their alliances shifted with the Europeans; the Timucua '
  '"consisted of about 35 chiefdoms" and entered the missions of Spanish Florida from the 1590s. No paramountcy over several districts for about '
  '25 years is shown (I1, S147 R1 a)', '于B1检验（S363 C013；D5 a）。卡罗琳堡之法国人与西班牙人称萨图里瓦与乌蒂纳统辖三四十名村长，然二者各据圣约翰斯河或内陆之一区，其联盟'
  '随欧洲人而变；提姆夸人“由约三十五个酋邦组成”，1590年代起进入西属佛罗里达之传教区。未见统辖数区约二十五年之最高统辖（I1，S147 R1 a）', SX)
X('Iroquoian nations of the Beaver Wars other than the Wendat (the Petun to 1650, the Neutral Confederacy to 1651, the Erie to 1657, the Susquehannock to 1675)',
  '温达特以外之海狸战争易洛魁语系诸族（佩通至1650年、中立联盟至1651年、伊利至1657年、萨斯奎汉诺克至1675年）', 1600, 1675, 'non_polity',
  'Tested in B1 (S363 C015; D6 a). They are known mainly from French, Dutch and Swedish traders: the Petun and Erie as peoples of autonomous '
  'villages, the Neutral under the war chief Souharissen (fl. 1626) without a council shown to act for its members, the Susquehannock in town '
  'alliances with Maryland (1652) and New Sweden. No standing common government acting for the members is shown (I5 v1.12 step 1; S345 R2 a)',
  '于B1检验（S363 C015；D6 a）。其事主要见于法国、荷兰与瑞典商人之记载：佩通与伊利为自治村落之民族，中立人由战争首领苏阿里森（约1626年）率领，未见代表成员之议会，萨斯奎汉诺克'
  '以城镇与马里兰（1652年）及新瑞典结盟。未见代表成员之常设共同政府（I5 v1.12第一步；S345 R2 a）', X2(W, IRQ, MSP))
X('Member nations of the Haudenosaunee (Mohawk, Oneida, Onondaga, Cayuga, Seneca; Tuscarora from 1722)', '豪德诺索尼各成员族（莫霍克、奥奈达、奥农达加、卡尤加、塞内卡；1722年起图斯卡罗拉）',
  1450, 1777, 'i5_v3', 'Recorded under R1 a (S363 C007; D9 a): members of the Haudenosaunee Confederacy (P02463), the Swiss-canton reading of S230 R4 a; '
  'their separate wars and treaties (the Mohawk with the Dutch, the Seneca with New France) fell within the League or were its quarrels',
  '依R1 a记录（S363 C007；D9 a）：豪德诺索尼联盟（P02463）之成员，依S230 R4 a瑞士州之解读；其各自之战争与条约（莫霍克与荷兰人、塞内卡与新法兰西）属联盟之内或为其内争', SH_,
  rel=HAU, ep=XA)
X('Pequot paramountcy (Tatobem and Sassacus, c. 1622 – 1637)', '佩克特最高统辖（塔托贝姆与萨萨卡斯，约1622—1637年）', 1622, 1637, 'non_polity',
  'Tested in B1 (S363 C016; D7 a). The Pequot under Tatobem and from 1633 Sassacus held the Connecticut River tribes and the Western Niantic as '
  'tributaries and the Dutch wampum trade, but the record runs only from the Dutch post of 1622 to the Mystic massacre (1637), about fifteen years; '
  'the earlier grand chiefs (Woipequand and others in WorldStatesmen) come from later genealogy, and the Mohegan broke away under Uncas (1633–1635). '
  'No 25 years of paramount rule are shown (the S352 R1 a reading); under D7 b the Pequot would be added', '于B1检验（S363 C016；D7 a）。佩克特人在塔托贝姆及1633年起萨萨卡斯治下'
  '以康涅狄格河诸部与西尼安蒂克人为纳贡者，并控制荷兰贝币贸易，然记载仅自1622年荷兰商站至神秘河屠杀（1637年），约十五年；此前之大首领（WorldStatesmen所列沃伊佩宽等）出自后世世系，'
  '莫希干人则在昂卡斯率领下脱离（1633—1635年）。未见二十五年之最高统辖（S352 R1 a解读）；若取D7 b，佩克特将列入', SM_, ep=XA)
X('Mohegan under Uncas (1635 – 1683)', '昂卡斯治下之莫希干（1635—1683年）', 1635, 1683, 'i2_t1',
  'Tested in B1 (S363 C016; D7 a). Uncas broke from the Pequot as an ally of Connecticut (WorldStatesmen: "an ally (later subject) of the English"), '
  'fought for it in the Pequot War and under the Treaty of Hartford (1638) left his quarrels to the English, who protected him against the '
  'Narragansett (Shantok, 1645): another state conducted his foreign relations from the start (I2 T1; the S297 R3 a reading, S363 R2 a)',
  '于B1检验（S363 C016；D7 a）。昂卡斯以康涅狄格盟友身份脱离佩克特人（WorldStatesmen：“英国人之盟友（后为臣属）”），在佩克特战争中为其作战，并依《哈特福德条约》（1638年）将争端'
  '交英国人裁决，后者保护其免受纳拉甘西特人攻击（尚托克，1645年）：自始即由他国主持其对外关系（I2 T1；S297 R3 a解读，S363 R2 a）', X2(W, NEN, WSN), rel=ENG, sp=XA, ep=XA)
X('Wabanaki Confederacy and the Caddo confederacies (the Wabanaki, c. 1680 – 1862; the Hasinai and Kadohadacho, c. 1690 – 1800)', '瓦巴纳基联盟与卡多诸联盟（瓦巴纳基，约1680—1862年；'
  '哈西奈与卡多哈达乔，约1690—1800年）', 1680, 1862, 'non_polity',
  'Tested in B1 (S363 C017; D8 a) under I5 v1.12 step 1. The Wabanaki nations made their treaties with Massachusetts and New France tribe by tribe '
  '(Casco 1678, Pemaquid 1693, Dummer\'s Treaty 1725) and their Grand Council at Kahnawake is recorded only from the 1750s, by which time they '
  'were allies of New France; the Hasinai and Kadohadacho were groups of autonomous communities whose caddí and the religious xinesí are known '
  'from the Spanish missions of Texas, without a common government acting for them. Alliances of this kind are not polities (S345 R2 a)',
  '于B1依I5 v1.12第一步检验（S363 C017；D8 a）。瓦巴纳基诸族与马萨诸塞及新法兰西逐部缔约（1678年卡斯科、1693年佩马奎德、1725年达默条约），其于卡纳瓦克之大议会仅见于1750年代之记载，'
  '时已为新法兰西之盟友；哈西奈与卡多哈达乔为自治社群之群体，其卡迪与宗教领袖西内西见于得克萨斯之西班牙传教记载，未见代表彼等之共同政府。此类同盟非政体（S345 R2 a）', SX)
X('Natchez (the Great Sun, c. 1682 – 1731)', '纳奇兹（大太阳，约1682—1731年）', 1682, 1731, 'non_polity',
  'Tested in B1 (S363 C019; D8 a). The Great Sun ruled some nine villages from the Grand Village on St. Catherine Creek, a single district, and the '
  'villages of White Apple, Grigra and Jenzenaque made war and peace with the French on their own (1716, 1722–1723); the French fort Rosalie '
  'stood among them from 1716. A chiefdom of one district is not a polity (I1, S147 R1 a); under D8 b it would be added', '于B1检验（S363 C019；D8 a）。'
  '大太阳自圣凯瑟琳溪之大村统治约九村，仅一区，白苹果、格里格拉与詹泽纳克诸村自行与法国人战和（1716、1722—1723年）；1716年起法国之罗莎莉堡立于其间。一区之酋邦非政体（I1，S147 R1 a）；'
  '若取D8 b则列入', SX, ep=XA)
X('Pueblo Revolt and the pueblos of New Mexico (1680 – 1692)', '普韦布洛起义与新墨西哥诸普韦布洛（1680—1692年）', 1680, 1692, 'non_polity',
  'Tested in B1 (S363 C018; D8 a). Po\'pay\'s rising expelled the Spanish from Santa Fe (August 1680), but after 1681 the pueblos returned to their '
  'own councils and fought one another and the Apache; Po\'pay\'s authority did not outlast the first years, and Vargas retook the province town '
  'by town (1692–1696). No common government held the territory for about a year (I3; the Kīngitanga reading, S147 R3 a); the land counts to '
  'nobody in 1680–1692 (A0924 notes the gap)', '于B1检验（S363 C018；D8 a）。波佩之起义将西班牙人逐出圣菲（1680年8月），然1681年后诸普韦布洛回归各自议会，并互相及与阿帕奇人交战；'
  '波佩之权威未及数年，巴尔加斯逐镇收复该省（1692—1696年）。未见共同政府据地约一年（I3；基英加运动解读，S147 R3 a）；1680—1692年其地不计入任何政体（A0924注明此空缺）', SX,
  sp=XA, ep=XA)
X('Comanchería (the Comanche divisions, c. 1750 – 1875)', '科曼奇里亚（科曼奇诸部，约1750—1875年）', 1750, 1875, 'non_polity',
  'Tested in B1 (S363 C020; D8 a). The Comanche lived in "three independent divisions" (WorldStatesmen, 1784), later the Penateka, Kotsoteka, '
  'Yamparika, Nokoni and Quahadi, whose principal chiefs made peace with Spain (Ecueracapa, 1786), Texas and the United States division by '
  'division; their power over the southern Plains (Hämäläinen\'s "empire") rested on raiding and trade, not a common government. A frontier '
  'people is a polity only under a common ruler or standing government (S345 R2 a); after 1846 the divisions are recorded under R2 a', '于B1检验'
  '（S363 C020；D8 a）。科曼奇人分为“三个独立之部”（WorldStatesmen，1784年），后为佩纳特卡、科措特卡、扬帕里卡、诺科尼与夸哈迪诸部，其主要首领逐部与西班牙（埃库埃拉卡帕，1786年）、'
  '得克萨斯及美国媾和；其对南部平原之支配（哈马莱宁所称“帝国”）基于劫掠与贸易，而非共同政府。边疆民族仅在有共同统治者或常设政府时方为政体（S345 R2 a）；1846年后诸部依R2 a记录', SX,
  ep=XA)
X('Southeastern nations before their treaties with the United States (the Cherokee, Creek, Choctaw and Chickasaw towns and divisions, 1753 – 1794)',
  '与美国缔约以前之东南诸民族（切罗基、克里克、乔克托与奇克索之城镇与诸部，1753—1794年）', 1753, 1794, 'non_polity',
  'Tested in B1 (S363 C021; D8 a). "Before 1794, the Cherokee had no standing national government" (enwiki); the speaker of the council dated '
  'from 1753 by WorldStatesmen spoke for the Overhill towns in their dealings with Carolina. The Creek towns of the Upper and Lower divisions '
  'accepted McGillivray as "Head of the Nation" only in treaties, the first of them the treaty of Pensacola (1784) by which they took Spain\'s '
  'protection; the Choctaw and Chickasaw lived in divisions under their own chiefs. No common ruler or standing government acting for the towns '
  'is shown before the protection treaties (S345 R2 a), after which R2 a applies (the treaty nations row)', '于B1检验（S363 C021；D8 a）。'
  '“1794年以前切罗基人无常设之全国政府”（英文维基）；WorldStatesmen所列1753年起之议会发言人代表上游诸镇与卡罗来纳交涉。克里克上下两部诸镇仅在条约中承认麦吉利夫雷为“民族首领”，'
  '其中首约为彭萨科拉条约（1784年），据此接受西班牙保护；乔克托与奇克索人分部而居，各有首领。保护条约以前未见代表诸镇之共同统治者或常设政府（S345 R2 a），其后适用R2 a（条约民族一行）',
  X2(W, MSP, WSN), sp=XA, ep=XA)
X('State of Muskogee (1799 – 1803)', '马斯科吉国（1799—1803年）', 1799, 1803, 'i3',
  'Tested in B1 (S363 C031; D8 a). William Augustus Bowles, "Director General", proclaimed the state among some Seminole and Lower Creek towns, '
  'declared war on Spain and held the fort of San Marcos de Apalache for about five weeks (1800); the Creek national council disowned him and '
  'handed him to the Spanish (1803). No territory was held under its own administration for about a year (I3, v1.57)', '于B1检验（S363 C031；D8 a）。'
  '“总监”威廉·奥古斯塔斯·鲍尔斯于若干塞米诺尔与下克里克城镇中宣布建国，对西班牙宣战，据圣马科斯德阿帕拉切堡约五周（1800年）；克里克全国议会否认之并将其交予西班牙人（1803年）。'
  '未以自身之行政据地约一年（I3，v1.57）', SX, sp=XA, ep=XA)
X('Self-governing nations under treaties of protection with the United States and Britain (the Cherokee Nation, 1794 – 1907; the Choctaw, '
  'Chickasaw, Muscogee and Seminole nations to 1898/1907; the Six Nations councils at Buffalo Creek and Grand River after 1784; the Comanche '
  'divisions after 1846)', '受美国与英国保护条约约束之自治民族（1794—1907年切罗基民族；乔克托、奇克索、马斯科吉与塞米诺尔诸民族，至1898/1907年；1784年后布法罗溪与格兰德河之'
  '六族议会；1846年后之科曼奇诸部）', 1784, 1907, 'i2_t1',
  'Recorded under R2 a (S363 C028; D9 a): the Treaties of Fort Stanwix (1784), Hopewell (1785–1786), New York (1790), Holston (1791) and Canandaigua '
  '(1794) placed the nations "under the protection of the United States" and of no other sovereign, with its exclusive right to their trade and '
  'land, and Britain settled the Six Nations of the Grand River under the Haldimand Proclamation (1784); Marshall C.J.: "domestic dependent '
  'nations". Another state conducted their foreign relations, so their constitutions, councils and courts do not make them states (I2 T1, as '
  'the Grand Duchy of Finland, S227 R3 a)', '依R2 a记录（S363 C028；D9 a）：斯坦威克斯堡（1784年）、霍普韦尔（1785—1786年）、纽约（1790年）、霍尔斯顿（1791年）与卡南代瓜（1794年）'
  '诸条约将各民族置于“美国保护之下”，不受其他主权者保护，美国独享其贸易与土地之权，英国则依哈尔迪曼德公告安置格兰德河六族（1784年）；马歇尔首席大法官：“国内依附民族”。其对外关系由他国'
  '主持，故其宪法、议会与法院不使其成为国家（I2 T1，同芬兰大公国，S227 R3 a）', X2(W, MSP, WSN, XNA), rel=USA, sp=XA, ep=XA)

# ------------------------------------------------------------------ 8. administrations (W10; D10 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA); k.setdefault('source', X2(W, COL))
    AD.append(d.add_administration(**k))
ADM(name_en='New Netherland (1614–1674)', name_zh='新尼德兰（1614—1674年）', type='colony', start=1614, end=1674, admin_polity_ids=DUT, present_day_codes='USA',
    wikidata='Q382593', note_en='W10 (S364; X1598; D10 a): the Dutch trading posts on the Hudson from Fort Nassau (1614), the province of the Dutch West India '
    'Company from 1624 with New Amsterdam, Fort Orange and the Delaware forts (New Sweden taken in 1655, A0410), surrendered to the English (1664) '
    'and briefly retaken (1673–1674); allied with the Mohawk. Counted with the Dutch Republic.',
    note_zh='W10（S364；X1598；D10 a）：自拿骚堡（1614年）起荷兰人于哈德逊河之商站，1624年起为荷兰西印度公司之省，有新阿姆斯特丹、奥兰治堡与特拉华诸堡（1655年取新瑞典，A0410），'
    '1664年降英，1673—1674年一度收复；与莫霍克人结盟。计入荷兰共和国。')
ADM(name_en='New France: Canada and Acadia (1608–1763)', name_zh='新法兰西：加拿大与阿卡迪亚（1608—1763年）', type='colony', start=1608, end=1763, admin_polity_ids=FRA,
    present_day_codes='CAN;USA', wikidata='Q2569593', note_en='W10 (S364; X1598; D10 a): from Champlain\'s Quebec (1608), the colony of Canada on the St. '
    'Lawrence under the Company of One Hundred Associates and from 1663 a royal province with Montreal (1642), the Pays d\'en Haut of the Great Lakes '
    'posts, and Acadia (Port-Royal, 1605; mainland Acadia ceded in 1713, Île Royale to 1758); allied with the Wendat (P02466) and, after 1701, at peace '
    'with the Haudenosaunee (P02463); ceded to Britain by the Treaty of Paris (1763).',
    note_zh='W10（S364；X1598；D10 a）：自尚普兰之魁北克（1608年）起，圣劳伦斯河上之加拿大殖民地，先属百人公司，1663年起为王家省，有蒙特利尔（1642年）、五大湖诸哨所之上地区，'
    '及阿卡迪亚（皇家港，1605年；大陆阿卡迪亚1713年割让，皇家岛至1758年）；与温达特人（P02466）结盟，1701年后与豪德诺索尼人（P02463）和平；依巴黎条约（1763年）割让英国。')
ADM(name_en='French Louisiana (1682–1763; 1800–1803)', name_zh='法属路易斯安那（1682—1763年；1800—1803年）', type='colony', start=1682, end=1803, admin_polity_ids=FRA,
    present_day_codes='USA', wikidata='Q658054', note_en='W10 (S364; X1598; D10 a): claimed by La Salle (1682) and settled from Biloxi (1699), Mobile and '
    'New Orleans (1718), with Fort Rosalie among the Natchez; ceded to Spain (1762–1763, A0921); retroceded by the Treaty of San Ildefonso (1800) and '
    'sold to the United States (1803) without a French government taking it over until 30 November 1803. Counted with the Kingdom of France and '
    'in 1800–1803 with France (no polity for the Consulate is in G20).',
    note_zh='W10（S364；X1598；D10 a）：拉萨尔宣布占有（1682年），自比洛克西（1699年）、莫比尔与新奥尔良（1718年）开拓，于纳奇兹人中设罗莎莉堡；1762—1763年割让西班牙（A0921）；'
    '依圣伊尔德丰索条约（1800年）归还，1803年售予美国，法国政府至1803年11月30日方行接收。计入法兰西王国，1800—1803年计入法国（G20不涉执政府之政体）。')
ADM(name_en='Spanish Louisiana (1763–1800)', name_zh='西属路易斯安那（1763—1800年）', type='colony', start=1763, end=1800, admin_polity_ids=CAS, present_day_codes='USA',
    wikidata='Q748300', note_en='W10 (S364; X1598; D10 a): received from France by the Treaty of Fontainebleau (1762), governed from New Orleans after '
    'O\'Reilly put down the rising of 1768, retroceded to France by the Treaty of San Ildefonso (1800). Counted with the Crown of Castile.',
    note_zh='W10（S364；X1598；D10 a）：依枫丹白露条约（1762年）自法国接收，奥莱利平定1768年起事后由新奥尔良治理，依圣伊尔德丰索条约（1800年）归还法国。计入卡斯蒂利亚王国。')
ADM(name_en='Spanish Florida (1565–1763; 1783–1821)', name_zh='西属佛罗里达（1565—1763年；1783—1821年）', type='colony', start=1565, end=1821, admin_polity_ids=CAS,
    present_day_codes='USA', wikidata='Q555528', note_en='W10 (S364; X1598; D10 a): from Menéndez\'s St. Augustine (1565), the presidio and the missions of '
    'Guale, Timucua and Apalachee, Pensacola (1698), the Calusa (P02464) outside its rule until the raids of 1704–1711; ceded to Britain (1763, A0923), '
    'returned by the Peace of Paris (1783) and ceded to the United States by the Adams–Onís Treaty (in force 1821). Counted with the Crown of Castile.',
    note_zh='W10（S364；X1598；D10 a）：自梅嫩德斯之圣奥古斯丁（1565年）起，要塞及瓜莱、提姆夸与阿帕拉奇传教区，彭萨科拉（1698年），卡卢萨（P02464）在其治外直至1704—1711年之劫掠；'
    '1763年割让英国（A0923），依1783年巴黎和约归还，依亚当斯—奥尼斯条约割让美国（1821年生效）。计入卡斯蒂利亚王国。')
ADM(name_en='British East and West Florida (1763–1783)', name_zh='英属东佛罗里达与西佛罗里达（1763—1783年）', type='colony', start=1763, end=1783, admin_polity_ids=GBR,
    present_day_codes='USA', wikidata='Q1770351', note_en='W10 (S364; X1598; D10 a): the two provinces formed from Spanish Florida and the French lands east '
    'of the Mississippi by the Proclamation of 1763, with capitals at St. Augustine and Pensacola; West Florida taken by Gálvez (1779–1781), both '
    'returned to Spain by the Peace of Paris (1783).',
    note_zh='W10（S364；X1598；D10 a）：依1763年公告由西属佛罗里达及密西西比河以东之法国土地组成之两省，首府为圣奥古斯丁与彭萨科拉；西佛罗里达为加尔韦斯所取（1779—1781年），'
    '二者依1783年巴黎和约归还西班牙。')
ADM(name_en='Santa Fe de Nuevo México (1598–1821)', name_zh='新墨西哥圣菲（1598—1821年）', type='colony', start=1598, end=1821, admin_polity_ids=CAS, present_day_codes='USA',
    wikidata='Q921283', note_en='W10 (S364; X1598, X1614; D10 a): from Oñate\'s settlement among the Pueblos (1598), with Santa Fe as capital (1610), a '
    'province of New Spain; the Spanish were expelled by the Pueblo Revolt (1680–1692), when the land counted to nobody (X1614), and Vargas retook it; '
    'passed to independent Mexico (1821). Counted with the Crown of Castile.',
    note_zh='W10（S364；X1598、X1614；D10 a）：自奥尼亚特于普韦布洛人中定居（1598年）起，以圣菲为首府（1610年），为新西班牙之省；西班牙人为普韦布洛起义所逐（1680—1692年），'
    '其间该地不计入任何政体（X1614），后由巴尔加斯收复；1821年归独立之墨西哥。计入卡斯蒂利亚王国。')
ADM(name_en='Spanish Texas (1690–1821)', name_zh='西属得克萨斯（1690—1821年）', type='colony', start=1690, end=1821, admin_polity_ids=CAS, present_day_codes='USA',
    wikidata='Q2505587', note_en='W10 (S364; X1598; D10 a): the missions among the Hasinai (1690–1693, again from 1716), the presidio and town of San Antonio '
    '(1718) and the capital at Los Adaes (1729–1772), a province of New Spain until independent Mexico (1821). Counted with the Crown of Castile.',
    note_zh='W10（S364；X1598；D10 a）：于哈西奈人中之传教所（1690—1693年，1716年再设），圣安东尼奥要塞与镇（1718年）及洛斯阿代斯首府（1729—1772年），为新西班牙之省，至独立之'
    '墨西哥（1821年）。计入卡斯蒂利亚王国。')
ADM(name_en='The Californias (1769–1821)', name_zh='加利福尼亚诸省（1769—1821年）', type='colony', start=1769, end=1821, admin_polity_ids=CAS, present_day_codes='USA;MEX',
    wikidata='Q301467', note_en='W10 (S364; X1598; D10 a): Alta California from the expedition of Portolá and Serra (1769), with the presidios and missions '
    'from San Diego to Sonoma and Monterey as capital, a province of New Spain until independent Mexico (1821); Baja California from the Jesuit '
    'missions (1697) is counted with New Spain (A0897 covers central Mexico only). Counted with the Crown of Castile.',
    note_zh='W10（S364；X1598；D10 a）：上加利福尼亚自波托拉与塞拉之远征（1769年）起，有自圣迭戈至索诺马之要塞与传教所，以蒙特雷为首府，为新西班牙之省，至独立之墨西哥（1821年）；'
    '下加利福尼亚自耶稣会传教所（1697年）起计入新西班牙（A0897仅含墨西哥中部）。计入卡斯蒂利亚王国。')
ADM(name_en='British North America: Nova Scotia, Quebec and the Canadas (1713–1867)', name_zh='英属北美：新斯科舍、魁北克与上下加拿大（1713—1867年）', type='colony',
    start=1713, end=1867, admin_polity_ids=GBR, present_day_codes='CAN', wikidata='Q248452', note_en='W10 (S364; X1598; D10 a): Nova Scotia from the Treaty '
    'of Utrecht (1713), the Province of Quebec from the conquest of New France (1763), Upper and Lower Canada (1791), the Province of Canada (1841) and '
    'the Maritime colonies, until Confederation (1 July 1867), when the Dominion of Canada continues the row (B2). Newfoundland is X1602.',
    note_zh='W10（S364；X1598；D10 a）：自乌得勒支条约（1713年）起之新斯科舍，征服新法兰西后（1763年）之魁北克省，上下加拿大（1791年），加拿大省（1841年）与沿海诸殖民地，至联邦成立'
    '（1867年7月1日），其后由加拿大自治领续之（B2）。纽芬兰为X1602。')
ADM(name_en='Rupert\'s Land under the Hudson\'s Bay Company (1670–1870)', name_zh='哈德逊湾公司治下之鲁珀特地（1670—1870年）', type='colony', start=1670, end=1870,
    admin_polity_ids=f'{ENG};{GBR}', present_day_codes='CAN', wikidata='Q738395', note_en='W10 (S364; X1598; D10 a): the drainage basin of Hudson Bay granted '
    'to the Hudson\'s Bay Company by the charter of 2 May 1670, governed from its posts and later through the North-Western Territory, and surrendered '
    'to Canada (15 July 1870); the Red River government of 1869–1870 is tested in B2.',
    note_zh='W10（S364；X1598；D10 a）：依1670年5月2日特许状授予哈德逊湾公司之哈德逊湾流域，由其哨所治理，后并西北领地，1870年7月15日移交加拿大；1869—1870年红河政府于B2检验。')
ADM(name_en='Russian America (1784–1867)', name_zh='俄属美洲（1784—1867年）', type='colony', start=1784, end=1867, admin_polity_ids=RUS, present_day_codes='USA',
    wikidata='Q2345070', note_en='W10 (S364; X1598; D10 a): from Shelikhov\'s settlement on Kodiak (1784), governed by the Russian-American Company under its '
    'charter of 1799 from New Archangel (Sitka), with Fort Ross in California (1812–1841); sold to the United States (18 October 1867). Counted with the '
    'Russian Empire.',
    note_zh='W10（S364；X1598；D10 a）：自舍利霍夫于科迪亚克岛定居（1784年）起，依1799年特许状由俄美公司自新阿尔汉格尔斯克（锡特卡）治理，另有加利福尼亚之罗斯堡（1812—1841年）；'
    '1867年10月18日售予美国。计入俄罗斯帝国。')

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21)
d.set_crosswalk(HAU, 'Haudenosaunee', relation='same', wikidata='Q68518', source=CLIO,
                note_en='Layers 1450–1782 (72.4 thousand km² to 1639, up to 570.4 in 1683–1686, 15.2 from 1769) (date_check: end +5)',
                note_zh='图层1450—1782年（至1639年7.24万平方公里，1683—1686年最高57.04万，1769年起1.52万）（date_check：终止+5）')

# ------------------------------------------------------------------ 10. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
LIM = g('C', 'Limited evidence (G5).', '证据有限（G5）。')
RT = {
  CAH: [CC(g('B', 'Maize surplus and long-distance exchange.', '玉米剩余与远程交换。'), LIM, g('A', 'Monks Mound, woodhenges, Mississippian cults.', '僧侣丘、木阵与密西西比崇拜。'),
           g('B', 'Largest earthworks north of Mexico.', '墨西哥以北最大之土工建筑。'), g('B', 'Planned centre over the American Bottom.', '统辖美国河谷之规划中心。'), LIM)],
  HAU: [CC(g('C', 'Maize, beans and squash in longhouse towns.', '长屋城镇中之玉米、豆与南瓜。'), g('B', 'Feared war parties.', '令人畏惧之战队。'),
           g('B', 'The Great Law and the Condolence.', '《和平大法》与吊唁仪式。'), OR, g('B', 'Council of fifty sachems by consensus.', '五十位酋长之共识议会。'),
           g('B', 'Clan mothers choose the sachems.', '氏族母亲推选酋长。')),
        CC(g('B', 'Fur trade with the Dutch and English.', '与荷兰人及英国人之皮毛贸易。'), g('A', 'Destroyed Wendat, Erie; reached the Illinois.', '摧毁温达特与伊利；远及伊利诺伊。'),
           OR, g('C', 'Firearms adopted.', '采用火器。'), g('B', 'Council acts for the League.', '议会代表联盟行事。'), g('D', 'Epidemics and constant war.', '瘟疫与连年战争。')),
        CC(g('B', 'Trade at Albany and Niagara.', '奥尔巴尼与尼亚加拉之贸易。'), g('B', 'Balance between empires.', '在列强之间保持均势。'), OR, OR,
           g('B', 'Neutrality and the Covenant Chain.', '中立与“盟约之链”。'), g('C', 'Land losses.', '土地流失。'))],
  CLU: [CC(g('C', 'Fishing economy with tribute.', '以渔业为本，兼收贡赋。'), g('B', 'Repelled Ponce de León twice.', '两次击退庞塞·德莱昂。'), g('B', 'Wood carving and shell mounds.', '木雕与贝丘。'),
           g('C', 'Canals and shell works.', '运河与贝壳建筑。'), g('B', 'King, war leader and priest.', '国王、军事首领与祭司。'), OR),
        CC(g('C', 'Estuarine fishing; wreck goods.', '河口渔业；沉船货物。'), g('C', 'Held off Spain, fell to slave raids.', '抵御西班牙，终亡于奴隶劫掠。'), OR, OR,
           g('C', 'Royal lineage keeps rule.', '王族维持统治。'), g('D', 'Epidemics and enslavement.', '瘟疫与奴役。'))],
  POWH: [CC(g('C', 'Maize farming and tribute in kind.', '玉米农业与实物贡赋。'), g('B', 'Conquests built the paramountcy.', '以征服建立最高统辖。'), OR, OR,
            g('B', 'Some thirty tributary tribes.', '约三十个纳贡部落。'), OR),
         CC(g('D', 'Lands lost to tobacco planters.', '土地丧于烟草种植者。'), g('C', 'Attacks of 1622 and 1644 failed.', '1622与1644年之袭击失败。'), OR, OR,
            g('C', 'Dual leadership, then Opechancanough.', '双重领导，后为奥佩坎卡诺。'), g('D', 'Epidemics and war losses.', '瘟疫与战争伤亡。'))],
  WEN: [CC(g('B', 'Maize surplus; hub of the French fur trade.', '玉米剩余；法国皮毛贸易枢纽。'), g('D', 'Destroyed by the Haudenosaunee.', '为豪德诺索尼人所灭。'),
           g('B', 'Feast of the Dead; Jesuit records.', '亡灵节；耶稣会记录。'), OR, g('C', 'Council of the four nations.', '四族议会。'), g('D', 'Half died in epidemics.', '半数死于瘟疫。'))],
  WAM: [CC(g('C', 'Farming and fishing.', '农业与渔业。'), g('C', 'Weak after the epidemic.', '瘟疫后势弱。'), OR, OR, g('C', 'Great sachem over lesser sachems.', '大萨切姆统辖诸小萨切姆。'),
           g('D', 'Epidemic of 1616–1619.', '1616—1619年瘟疫。'))],
  NAR: [CC(g('B', 'Wampum production and trade.', '贝币制作与贸易。'), g('B', 'Largest force in southern New England.', '南新英格兰最强之武力。'), OR, OR,
           g('B', 'Joint chief sachems; "Monarchicall".', '共治之首席萨切姆；“君主制”。'), OR)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in NEWP:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])

# ------------------------------------------------------------------ 11. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert NEWP == ('P02462', 'P02463', 'P02464', 'P02465', 'P02466', 'P02467', 'P02468'), NEWP
assert REC == [f'X{n}' for n in range(1604, 1619)], REC
assert AD == [f'A{n:04d}' for n in range(918, 930)], AD
for pid_ in NEWP:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
d.save()
print(f'S364: polities {NEWP}; rulers added {N_ADD}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', REC[0], '–', REC[-1], '; administrations', AD[0], '–', AD[-1], '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in NEWP})
