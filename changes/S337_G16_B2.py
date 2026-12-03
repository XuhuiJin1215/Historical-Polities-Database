"""S337 — S3-G16-B2: Angola. The Kingdom of Ndongo (P00801) and the Mbunda Kingdom (P00760) re-phased and their ruler lists checked; the
planned adds of S335 (C010 the Kingdom of Matamba, C012 the Kasanje Kingdom); the tests of C009 (Kasanze, Libolo, the Kingdom of Benguela,
Kisama), C017 (the Ovimbundu kingdoms: Bailundo and Viye pass and are added, the others recorded) and C018 (Humbe and the Nyaneka kingdoms)
under R3 a; Portuguese Angola and Dutch Loango-Angola as administrations (W10). Standards v1.63 (R3: an auto de vassalagem is tribute and
nominal suzerainty; a state ends in the year Portugal first installed or deposed its ruler, posted a capitão-mor or garrison whose orders the
ruler obeyed, or conducted or barred its wars in fact).
Every ruler row checked against the English Wikipedia (the polity articles and lists named in the sources below) and an independent list:
WorldStatesmen "Angola Traditional states" (read 2026-11-30); Matamba also against Campos (2006/07), the Guterres chronology from the
Portuguese and Angolan archives.
PROPOSED 2026-11-30 (S337). Report notes/sessions/2026-11-30-S337-G16-B2.md. Templates: changes/S336_G16_B1.py, changes/S334_G15_B11.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of Ndongo: 'a' c. 1515, the first ngola in a record of his time (Ngola Kiluanje's embassy to Portugal, 1518); Kongo's claim
     (Angola among the Kongo king's titles, 1535) was tribute and titles, no installed ruler | 'b' 1556 as now (the "war of independence"
     from Kongo, which enwiki after Thornton calls a misreading of the sources) (-1 phase, -1 row).
  D2 The end of Ndongo under R3 a: 'a' 1626 kept, when Governor Fernão de Sousa declared Njinga deposed and had sobas elect Hari a Kiluanje,
     then Ngola Hari (Filipe I), as Portuguese vassals; Njinga's war goes on in the Kingdom of Matamba from 1631; the Pungo a Ndongo line
     recorded `i5_v1` | 'b' 1629, when Njinga lost Kindonga (+3 years).
  D3 The Kingdom of Matamba (C010, add): 'a' c. 1530–1909 in one span (first record 1530; Njinga's conquest of 1631 a change of house;
     the autos of 1683 and 1744 and the treaty of 1765 tribute under R3 a; ended by the Portuguese expedition of 1909) | 'b' end 1765, when
     the treaty reduced Matamba to subordinate status in practice (Campos) (-1 phase, -2 rows).
  D4 The Kasanje Kingdom (C012, add): 'a' c. 1620–1850 and 1857–1912 (R3 a: the Portuguese invaded in 1850, drove out Mbumba a Kinguri
     and installed Kalunga ka Kisanga, a baptised candidate not elected by the makota; Mbumba returned in 1857; the kingdom ended with
     Ngwangwa's revolt in 1912) | 'b' one span c. 1620–1912 (the puppet "could not gather a following"; +7 years, +2 rows).
  D5 The Mbunda Kingdom: 'a' kept as tier B, re-dated c. 1650–1917 (the settlement in the 17th century in enwiki's text; the oral list of
     21 monarchs before Mbandu I undated; the Portuguese war of 1914–1917 the dated outside record) | 'b' removed and recorded `i4` (no
     record of two successive kings in their own time read; the history rests on Mbunda community works) (-1 polity, -2 phases, -2 rows).
  D6 The Ovimbundu kingdoms (C017): 'a' Bailundo and Viye pass and are added — Bailundo c. 1700–1776 and 1780–1902, Viye c. 1750–1776 and
     1795–1890 (R3 a: the Portuguese captured Chingui and installed Chingui II and Kapangano in Bailundo, and set Kangombe over Viye, in
     1776; Bailundo's own Ekuikui I from 1780 and Viye's elected Kawewe from 1795 begin second spans) — the other Ovimbundu kingdoms
     recorded `i4` | 'b' Bailundo and Viye in one span each, the vassal years as phases (-2 spans, +1 phase each).
  D7 The other tests (C009, C018): 'a' Kasanze, Libolo, the Kingdom of Benguela and Kisama `i4`; Humbe with Mulondo and Camba `i4` | 'b'
     Kasanze added for c. 1548–1622 and 1641–1648 (+1 polity, 2 phases, no named ruler).
Run from the repo root:  python changes/S337_G16_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S337')
DATE = '2026-11-30'
W = 'enwiki'
NDG, MBD = 'P00801', 'P00760'
POR, NLD, KON = 'P00528', 'P00812', 'P00679'
TAG = ('S3-G16-B2 (S337): ', 'S3-G16-B2（S337）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    NDW=('enwiki_ndongo_g16b2', 'English Wikipedia, "Kingdom of Ndongo" and "List of Ngolas of Ndongo" (read through the API in the built-in browser, S337)',
         'https://en.wikipedia.org/wiki/Kingdom_of_Ndongo',
         'First recorded in the 16th century, the most powerful of Kongo\'s vassals; "Angola" among the Kongo king\'s titles in 1535; Ngola Kiluanji sent '
         'ambassadors to Portugal in 1518 and a mission came in 1520; the "war of independence" of 1556 "appears to have been a misreading of the sources" '
         '(Ravenstein, Vansina); Dias de Novais in 1560 and 1575; the first Portuguese–Ndongo war from 1579, Massangano founded 1582, the Portuguese '
         'crushed at the Lukala in 1590 with Matamba\'s help, the border formalised in 1599; Cambambe 1602; Mendes de Vasconcelos and the Imbangala '
         'sacked Kabasa (1617–1621); Njinga\'s treaty of 1621; Ngola Mbandi\'s suicide (1624), Njinga\'s succession; in 1626 Fernão de Sousa declared '
         'her deposed and had sobas elect Hari a Kiluanji, then Filipe Hari a Ngola; Njinga driven from Kindonga in 1628, took Matamba; Filipe I '
         'served Portugal; his son revolted in 1670 and Pungo a Ndongo fell in 1671. List of Ngolas: Ngola Kiluanji kia Samba c. 1515–1556 as a '
         'tributary of Kongo; Ndambi a Ngola 1556–1561 … Njinga 1624–1626; Hari a Kiluanje 1626, Ngola Hari 1626–1657.'),
    MTW=('enwiki_matamba_g16b2', 'English Wikipedia, "Kingdom of Matamba", "List of rulers of Matamba", "Battle of Katole", "Battle of Kombi", "Francisco I of '
         'Matamba", "Njinga a Mona", "Verónica I of Matamba" (built-in browser and search extracts, S337)', 'https://en.wikipedia.org/wiki/Kingdom_of_Matamba',
         'First documentary mention 1530 (tribute to Afonso I of Kongo), among Kongo\'s titles in 1535, but "its rulers were probably quite independent"; '
         'Ngola Njinga mid-16th century; Kambolo Matamba sent an army that routed the Portuguese at the Lukala (1590); Njinga captured Queen Mwongo '
         'Matamba and made Matamba her capital from 1631; the Dutch alliance (1641), Kombi (1647), the peace treaty of 1657 (1656 in Britannica); after '
         'her death civil war: Barbara, Njinga Mona, João Guterres (1669), Francisco I (1671); Katole 4 September 1681, Francisco killed; Verónica I '
         '1681–1721, the treaty of 7 September 1683 (nominal vassalage, Kasanje\'s independence acknowledged), wars with Portugal 1689 and 1692–1693; '
         'Afonso I to 1741; Ana II and the invasion of 1744 and treaty of vassalage that "had little effect on the real sovereignty of Matamba"; the '
         'division of 1767 (Francisco II at Matamba, Kamana at Kindonga); reunited c. 1810; "integrated into Portuguese Angola in the late nineteenth '
         'century".'),
    KJW=('enwiki_kasanje_g16b2', 'English Wikipedia, "Kasanje Kingdom" (with Miller\'s compiled list of kinguri) and "Imbangala" (built-in browser, S337)',
         'https://en.wikipedia.org/wiki/Kasanje_Kingdom',
         'Formed in 1620 by an Imbangala band that deserted the Portuguese, settled on the upper Kwango under Kasanje; the kinguri elected from three '
         'founding clans; wars with Njinga and conquests of Lubolo, Haku and Bembe (1657); Cadornega\'s estimate of 300,000 people (1680, perhaps '
         'exaggerated); eclipsed by the Ovimbundu routes in the 1850s; incorporated into Portuguese Angola in 1910–1911. Miller\'s list: Kasanje ka '
         'Kulashingo c. 1616–1622 … Mbumba a Kinguri c. 1840–1850, expelled by a Portuguese force in 1850; Kalunga ka Kisanga 1850 "ruled as a '
         'Portuguese vassal", assassinated; Kambolo ka Ngonga 1851–1856; Mbumba again 1857–1873; civil war 1873–1883; Kwango 1883–1885 swore fealty '
         'to Luís I; stalemates; Ngwangwa 1911–1912, whose failed revolt ended the kingdom.'),
    MBW=('enwiki_mbunda_g16b2', 'English Wikipedia, "Mbunda Kingdom", "Rulers of Mbundaland", "Kolongongo War", "Mbunda people" (built-in browser, S337)',
         'https://en.wikipedia.org/wiki/Mbunda_Kingdom',
         'Infobox c. 1500–1917, but the text: "In the 17th century, the Mbunda tribe moved southeast into what is now Angola"; expansion under the 12th '
         'and 13th monarchs to the Lungwebungu and the capital at Lumbala N\'guimbo; war with the Chokwe; Mbunda chiefs in Barotseland under Mulambwa; '
         'war with the Luvale c. 1890 under Mbandu I Lyondthzi Kapova; treaty with the Aluyi 1893; the Kolongongo War (1914), Mbandu I captured, '
         'Mbandu II Kathzungo Shanda to 1917; "Rulers of Mbundaland" gives 23 monarchs without dates (Nkuungu … Katavola II, Mbandu I, Mbandu II, '
         'Mbandu III crowned 2008).'),
    BLW=('enwiki_bailundo_g16b2', 'English Wikipedia, "Bailundo (kingdom)", "First Portuguese–Ovimbundu War", "Second Portuguese–Ovimbundu War" (built-in browser, S337)',
         'https://en.wikipedia.org/wiki/Bailundo_(kingdom)',
         'Emerged c. 1700 as Halavala under Katyavala I; Jahulu I\'s wars; conquests towards the Kwanza against Portuguese vassals; the war of 1773/4–1776: '
         'Chingui captured in the Lumbanganda mountains (1776); "The Portuguese invested Chiliva Bambangulu Chingui II … demanding loyalty"; in 1778 '
         'they tried to install Kapangano, overthrown; Ekuikui I from 1780; a Portuguese local governor with limited powers; 3,800 guns (1785), 82 '
         'chiefdoms and 2,056 villages (1799); revolts to the 1830s; Ekuikui II (1876–1890) kept the Portuguese in check and asked in vain for a '
         'capitão-mor; Numa II killed by Captain Teixeira da Silva; the revolt of 1902 (Kalandula crowned 7 April 1902, Mutu ya Kevela killed 4 August '
         '1902) and incorporation by 1904. The monarch list Katyavala I (~1700–1720) … Kalandula (1900–1902).'),
    VYW=('enwiki_viye_g16b2', 'English Wikipedia, "Viye" and "Portuguese conquest of Viye" (built-in browser, S337)', 'https://en.wikipedia.org/wiki/Viye',
         'Founded by a ruler named Viye in the early or mid-18th century (the investiture of 1750 in "First Portuguese–Ovimbundu War"); known to the '
         'Portuguese from Negrão\'s journey (1755); tributary states listed at the end of the 18th century; in the war of 1774–1778 the Portuguese brought '
         'Kangombe, sold into slavery by his brother King Jahulu, and helped him overthrow Jahulu (1778 in the war article); Kangombe\'s wars; his son '
         'Kawewe killed in revolts; Moma c. 1797; kings chosen by the mocotas and nobles among the sons and brothers of the last (Correia, 1797); 2,000 '
         'guns (1785); "In 1810, the local captain-major appointed to Viye reported that the Soba (king) ruled Viye and he simply followed orders"; '
         'about 80,000 people in the 1840s; the succession war of 1848; Ndunduma\'s defiance, Silva Porto\'s death (31 March 1890), Artur de Paiva\'s '
         'column razed Ecovongo (4 November 1890), Ndunduma captured 4 December 1890; Fort Silva Porto with 100 soldiers. Monarch list Viye … Ndunduma '
         '(1888–1890).'),
    OVW=('enwiki_angola_tests_g16b2', 'English Wikipedia, "Ovimbundu", "Ciyaka", "Ngalangi", "Kalukembe", "Cingolo", "Kakonda", "Civula", "Citata", "Ekekete", '
         '"Kingdom of Ndulu", "Sambu Kingdom", "Kasanze Kingdom", "Kingdom of Libolo", "Kingdom of Benguela", "Quiçama", "Kingdom of Humbe" (built-in browser, S337)',
         'https://en.wikipedia.org/wiki/Ovimbundu',
         'The Ovimbundu kingdoms stubs (Childs 1964); 22 Ovimbundu kingdoms in 1902; Kasanze c. 1500–1648 (ManiKasanze in 1548, king executed by '
         'Correia de Sousa in 1622, the panji a ndona from 1641, destroyed 1648); Libolo\'s hango, confined south of the Kwanza by the mid-16th '
         'century, "no longer a functioning ethnic or political entity" by the 17th; Benguela, recorded 1546, its king killed by Ndongo in 1563, Hombi '
         'a Njimbe c. 1600 over 100 chiefs, destroyed by the Imbangala by 1617; Kisama\'s Kafuxi ka Mbari in the 1580s–1594; Humbe one of three '
         'Nyaneka-Humbe kingdoms, the fort of 1859 at chief Chingue\'s request, his nephew\'s parricide, Onkole acclaimed under Portuguese '
         'arms, the fort abandoned and refounded 1880, wars 1885–1888, 1891, 1897–1898, reoccupied 1915.'),
    PAW=('enwiki_portuguese_angola_g16b2', 'English Wikipedia, "Portuguese Angola", "Dutch Loango-Angola" (built-in browser, S337)', 'https://en.wikipedia.org/wiki/Portuguese_Angola',
         'Paulo Dias de Novais at Luanda in 1575 (city founded 1576) as lord-proprietor of the "Kingdom of Angola"; a royal colony from 1589; Benguela '
         'founded 1617 as a separate kingdom, merged into Angola 1869; the Dutch West India Company held Luanda from 26 August 1641 to 21/24 August '
         '1648 while the Portuguese held Massangano; the campaigns of occupation 1890–1920s; overseas province 1951; independence 11 November 1975.'),
    WSA=('worldstatesmen_angola_native', 'WorldStatesmen, "Angola Traditional states" (Angola_native.html), read 2026-11-30 (S337)', 'https://www.worldstatesmen.org/Angola_native.html',
         'Kasanzi (= Kasanje): founded c. 1616, extinguished 1912; rulers Ngongo a Mbande c. 1650–1680 … Mbumba a Kinguri c. 1840–1850, Kalunga ka '
         'Kisanga 1850, Kambolo ka Ngonga 1851–1856, Kamweje ka Kalunga 1856–1857, Mbumba 1857–1873, civil war 1873–1883, Kwango 1883–1885, Kasanje '
         'ka Kalanyi 1888, Kinguri kya Kiluanje 1896, Ngwangwa 1911–1912. Matamba (title muhongo): Kambolo Matamba 1590s, Mwongo Matamba 1631, Nzinga '
         '1631–1663, Mukambu 1663–1666, Nzinga a Mona 1666–1669 and 1670–1680, João 1669–1670, Francisco I 1680–1681, Verónica I 1681–1721 … '
         'Francisco II 1767–1810, Ndala Kamana 1810–1833. Ndongo: Ndambi a Ngola 1556–1561 … Nzinga 1624–1626, Hari 1626–1657. Ovimbundu: Mbailundu '
         '(Katiavala I c. 1700 … Kalandula 1900–1902), Viye (Kawewe 1795–1810, Moma Vasovãvã 1810–1833 … Cikunyu Ndunduma 1888–1890), Wambu (extinguished '
         '1902; Kahala I c. 1800 … Livonge 1894–1902), Cingolo, Ciyaka, Gumba, Kalembe, Kalukembe, Ndulu, Ngalangi, Sambu (rulers mostly from c. 1800, '
         'dates with question marks).'),
    CMP=('campos_guterres_chronology', 'F. Campos, "Conflitos na dinastia Guterres através da sua cronologia", África (São Paulo) 27–28 (2006/2007), 23–43, '
         'from the documents in the archives of Portugal and Angola, Cadornega and Cavazzi (USP journal PDF, read through the web fetch tool, 2026-11-30)',
         'https://revistas.usp.br/africa/article/view/96061',
         'The Guterres dynasty began in 1669 with the election of D. João I (João Guterres Ngola Kanini), d. 1670; Luís I a few months; António I '
         '(Carrasco, Njinga a Mona) c. 1666–1669 and 1670–1671; Francisco I 1671–1681 (killed at Katole, 4 September 1681); Verónica I 1681–1721 (died '
         'December 1721); Afonso I 1721–c. 1741; Juliana I 1741–1742; Ana II 1742–1756; Verónica II from 1756 to between 1759 and 1764; Ana III to '
         '1767, killed in Kaluete ka Mbandi\'s coup; Francisco II at Matamba and Kamana at the Kwanza islands, both to c. 1810, the Portuguese '
         'recognising Francisco; Ndala a Kamana sole king c. 1810–c. 1833; the treaty of 1765 reduced Jinga in practice to "um estatuto de '
         'subalternidade"; Ndongo absorbed by the crown in 1671.'),
    BRT=('britannica_matamba', 'Encyclopaedia Britannica, "Matamba" (historical kingdom), read through the web fetch tool and search extracts, 2026-11-30',
         'https://www.britannica.com/place/Matamba-historical-kingdom-Africa',
         'Conquered by Nzinga in 1630–1632; the treaty of 1656 fixed the boundary with the colony; after the civil war of 1666 ruled by the descendants '
         'of João Guterres Ngola Kanini; Verónica settled the border with Kasanje; the Portuguese invasion of 1744 imposed "a nominal relationship of '
         'vassalage"; the split of 1767 reunited by Kamana\'s son; from about 1830 the Portuguese pushed into the western provinces for coffee and built '
         'a fort at Duque de Bragança (1838); wars against Portuguese expansion in the 1890s; "the focus of a Portuguese expedition in 1909".'),
    LOC=('loc_angola_country_study', 'Library of Congress, Angola: A Country Study (1989), "Matamba and Kasanje Kingdoms" (countrystudies.us, read 2026-11-30)',
         'https://countrystudies.us/angola/8.htm',
         'Nzinga moved east and became ruler of Matamba, dominating Mbundu politics until 1663; her Dutch alliance (1641–1648); after 1663 a succession '
         'struggle (the study says Portugal installed Kanini; Campos and Thornton have him elected by the royal council in 1669); Kanini attacked '
         'Kasanje in 1680 and defeated a Portuguese expedition; in 1683 Portugal negotiated with the new queen to halt attacks on Kasanje.'),
    KWN=('kwanissa_kassanje_2023', 'Kwanissa (São Luís) 6, no. 14 (2023), "Espaço, lugar e apropriação em narrativas coloniais: o caso da feira de Kassanje" '
         '(after the memoir of the fair\'s director Rodrigues Neves, 1854, and Pélissier) (PDF read through the web fetch tool, 2026-11-30)',
         'https://www.periodicoseletronicos.ufma.br/index.php/kwanissa/article/view/20484',
         'The Kassanje campaigns of 1850–1862 (Pélissier): after the killing of Captain Simão da Cruz at the Cafuxe fair, Salles Ferreira invaded the '
         'Jaga\'s country in 1850 and Mbumba a Kinguri fled; the Portuguese installed Kaluunga ka Kissanga, a baptised "fantoche" Jaga who "não tinha '
         'apoio da elite local", was not elected by the makota, lacked the rituals and the malunga objects; the fair a ruin in the 1880s.'),
    EHR=('ehraf_ovimbundu_wheeler', 'D. Wheeler and C. D. Christensen, "To Rise with One Mind: The Bailundo War of 1902", in F.-W. Heimer (ed.), Social Change in '
         'Angola (1973), as summarised in eHRAF World Cultures (Ovimbundu, document 012; search extract, 2026-11-30); with Moncada, A campanha do Bailundo '
         'de 1902 (1902), as quoted in an ANPUH 2024 paper (search extract)', 'https://ehrafworldcultures.yale.edu/cultures/fp13/documents/012',
         '"The Portuguese overthrew the rulers of the kingdoms of Bailundu and Bihe (Bié, Viye) in 1776, but the kingdoms strong trade position underwrote '
         'their quasi independence. In 1890 the Portuguese again invaded and subjugated Bihe"; in 1896 they built a fort near the Bailundu capital but '
         'were defeated, and their attempts to influence the succession failed with the election of a hostile king; Moncada: Mutu ya Kevela refused to '
         'pay and to recognise the authority of the capitão-mor (1902).'),
    HZE=('heintze_vassalage_independent', 'B. Heintze, "Der portugiesisch-afrikanische Vasallenvertrag in Angola im 17. Jahrhundert", Paideuma 25 (1979); '
         'A. Carvalho da Cruz, "Os autos de vassalagem …", Cadernos de Estudos Africanos 30 (2015); J. C. Miller, Kings and Kinsmen: Early Mbundu States '
         'in Angola (1976) (search extracts, as read for S335 R3 and again 2026-11-30)', 'https://journals.openedition.org/cea/',
         'The autos de vassalagem were imposed on defeated sobas and "often used as a resource for the development of business interests"; "the '
         'coexistence of Portuguese and African powers and hierarchies was a prerequisite for the maintenance of the Portuguese rule"; Miller on the '
         'Mbundu states and the Imbangala kinguri.'),
    PAP=('papstein_mbunda_1994', 'R. J. Papstein (with the Cheke Cultural Writers Association), The History and Cultural Life of the Mbunda Speaking Peoples '
         '(Lusaka, 1994), ch. 14 "The Kolongongo War Against the Portuguese", as cited by enwiki; L. Figueira, Princesa Negra (Coimbra, 1932), as cited '
         '(catalogue entries, Glottolog; 2026-11-30)', 'https://glottolog.org/resource/reference/id/hh:e:Papstein:Mbunda',
         'A community history edited with a historian of the upper Zambezi; the Kolongongo War and the capture of Mbandu Lyondthzi Kapova (1914). No '
         'other independent record of the Mbunda kings read.'))
for k, (sid, cit, url, note) in S.items():
    if cit:
        d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (6 Wikidata requests)
d.add_term('titles', source=KJW, id='title.kinguri', en='Kinguri', zh='金古里', note_en='The elected king of Kasanje (Portuguese "jaga"); kept untranslated (A.4)',
           note_zh='卡桑杰民选国王之称（葡语“贾加”）；保留原称（A.4）', gender='m')
d.add_term('titles', source=BLW, id='title.soma_inene', en='Soma inene', zh='索马伊内内', note_en='The "great king" of an Ovimbundu kingdom (osoma, Portuguese soba); kept untranslated (A.4)',
           note_zh='奥文本杜王国之“大王”（奥索马，葡语索巴）；保留原称（A.4）', gender='m')
d.add_term('languages', source=BLW, id='lang.umbundu', en='Umbundu', zh='翁本杜语', parent='lang.bantu', note_en='The Bantu language of the Ovimbundu of the central highlands of Angola',
           note_zh='安哥拉中部高原奥文本杜人之班图语言', level='language', iso639_3='umb', glottocode='umbu1257')
d.request_wikidata('languages', 'lang.umbundu', 'Umbundu')
d.add_term('ethnic_groups', source=KJW, id='eth.imbangala', en='Imbangala', zh='因班加拉', parent='eth.bantu', note_en='The war bands of the kilombo, who founded Kasanje and fought for and against the Portuguese',
           note_zh='基隆博战团，建卡桑杰，时而为葡人作战、时而与之为敌', level='people')
d.request_wikidata('ethnic_groups', 'eth.imbangala', 'Imbangala')
d.add_term('places', source=MTW, id='place.matamba', en='Matamba (Santa Maria de Matamba)', zh='马坦巴（圣母马坦巴）', note_en='The royal town of Matamba in the Baixa de Cassange (no article; point of the province requested)',
           note_zh='卡桑杰低地之马坦巴王城（无条目；请求所在省之坐标）', modern_en='Malanje Province', modern_zh='马兰热省', country='AGO')
d.request_wikidata('places', 'place.matamba', '~Malanje Province')
d.add_term('places', source=KJW, id='place.kasanje', en='Kasanje (Cassange)', zh='卡桑杰', note_en='The kinguri\'s court on the upper Kwango and the Portuguese fair beside it (no article; point of the Baixa de Cassanje requested)',
           note_zh='宽果河上游之金古里王廷及其旁之葡萄牙集市（无条目；请求卡桑杰低地之坐标）', modern_en='Baixa de Cassanje', modern_zh='卡桑杰低地', country='AGO')
d.request_wikidata('places', 'place.kasanje', '~Baixa de Cassanje')
d.add_term('places', source=BLW, id='place.bailundo', en='Bailundo (Halavala)', zh='拜伦杜（哈拉瓦拉）', note_en='The ombala of the kings of Bailundo in Huambo Province',
           note_zh='万博省拜伦杜诸王之王都', modern_en='Bailundo', modern_zh='拜伦杜', country='AGO')
d.request_wikidata('places', 'place.bailundo', 'Bailundo')
d.add_term('places', source=VYW, id='place.ecovongo', en='Ecovongo', zh='埃科冯戈', note_en='The capital of Viye, about 30 km from Belmonte (Cuíto) (no article; point of Cuíto requested)',
           note_zh='维耶之都，距贝尔蒙特（奎托）约30公里（无条目；请求奎托之坐标）', modern_en='Cuíto', modern_zh='奎托', country='AGO')
d.request_wikidata('places', 'place.ecovongo', '~Cuíto')

SRC = {NDG: X2(W, NDW, WSA, HZE), MBD: X2(W, MBW, PAP)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n + 1 > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [NDG, MBD]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (§1a)
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh, drop=True):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=drop)
PH = {}

# --- Ndongo (D1 a, D2 a)
d.set_polity(NDG, source=SRC[NDG], enwiki='Kingdom of Ndongo', wikidata='Q1796232', founder_en='Ngola Kiluanje kia Samba', founder_zh='恩戈拉·基卢安热·基亚·桑巴')
SP(NDG, 1, 1515, 1626, CA, YR, PB,
   'The Mbundu kingdom of the ngola between the Lukala and the Kwanza, ruled from the kabasa near N\'dalatando through sobas who held their murinda '
   'and paid tribute, with the tendala, the ngolambole and the makota at court. Start c. 1515 (D1 a): Ngola Kiluanje kia Samba, the first ngola in '
   'a record of his time, sent his own embassy to Portugal (1518) and received a mission (1520); Kongo counted "Angola" among its king\'s titles '
   '(1535) and recalled the missionaries, but installed no ngola, so the link was tribute and titles (S297 reading). The "war of independence" from '
   'Kongo in 1556 (Ravenstein, Vansina) is now read as a misreading of the sources (Thornton), and the Kongo years are a phase. Ndongo hired Dias de '
   'Novais\'s soldiers (1575), massacred the Portuguese traders at Kabasa (1579) and fought the colony for twenty years, crushing its army at the Lukala '
   '(1590) with Matamba; the border was fixed in 1599. Mendes de Vasconcelos and his Imbangala sacked Kabasa (1617–1621); Njinga\'s treaty (1621) was '
   'never carried out. Ends under R3 a in 1626 (D2 a), when Governor Fernão de Sousa drove Njinga from Kindonga, declared her deposed and had the sobas '
   'loyal to Portugal elect Hari a Kiluanje, lord of Pungo a Ndongo, then Ngola Hari (Filipe I) as vassals (Portugal installed the ruler); Njinga '
   'fought on from Kindonga (to 1629) and from Matamba (P02374, from 1631), whose kings kept the title of Ndongo. Nominal end: 1671 (the Portuguese-'
   'installed ngolas at Pungo a Ndongo, recorded `i5_v1`, until Ngola Hari II\'s revolt and the fall of his fortress). Evidence tier A (I4 v1.24): '
   'first contemporary record 1518 (the embassy of the "king of Angola" to Manuel I; Barreira\'s Jesuit reports from the 1570s).',
   '恩戈拉之姆本杜王国，据卢卡拉河与宽扎河之间，自恩达拉坦多附近之卡巴萨统治，索巴各据其穆林达并纳贡，宫廷有坦达拉、恩戈兰博莱与马科塔。起始约1515年（D1 a）：恩戈拉·基卢安热·基亚·桑巴为首位'
   '见于同时代记载之恩戈拉，自遣使赴葡萄牙（1518年）并接纳传教团（1520年）；刚果将“安哥拉”列入其王号（1535年）并召回传教士，然未立恩戈拉，故其关系属纳贡与名号（S297解读）。1556年脱离刚果之'
   '“独立战争”说（拉文斯坦、万西纳）今被视为误读史料（桑顿），刚果时期作一阶段。恩东戈雇用迪亚斯·德·诺瓦伊斯之兵（1575年），于卡巴萨屠葡萄牙商人（1579年），与殖民地交战二十年，偕马坦巴于卢卡拉'
   '河大败其军（1590年）；1599年定界。门德斯·德·瓦斯孔塞洛斯偕因班加拉人洗劫卡巴萨（1617—1621年）；恩津加之条约（1621年）未得履行。依R3 a止于1626年（D2 a）：总督费尔南·德·索萨逐恩津加出'
   '金东加，宣布废黜之，令亲葡索巴推举蓬戈·阿·恩东戈之主哈里·阿·基卢安热，继立恩戈拉·哈里（费利佩一世）为附庸（葡萄牙所立）；恩津加自金东加（至1629年）与马坦巴（P02374，1631年起）继续抗战，'
   '马坦巴诸王保留恩东戈王号。名义终止：1671年（蓬戈·阿·恩东戈之葡立恩戈拉，录为`i5_v1`，至恩戈拉·哈里二世起事与其要塞陷落）。证据等级A（I4 v1.24）：最早同时代记载为1518年（“安哥拉国王”'
   '遣使至曼努埃尔一世；16世纪70年代起巴雷拉之耶稣会报告）。')
PH[NDG] = d.rephase(NDG, [
    P(1515, 1556, 'Ngola Kiluanje kia Samba', '恩戈拉·基卢安热·基亚·桑巴',
      'From the first ngola in records (c. 1515): the embassy to Portugal (1518), the mission of 1520 recalled under Kongo pressure and Angola among '
      'the Kongo king\'s titles (1535), until his death and the accession of Ndambi a Ngola (1556).',
      '自首位见于记载之恩戈拉（约1515年）起：遣使葡萄牙（1518年），1520年传教团因刚果施压撤回，安哥拉列入刚果王号（1535年），至其卒与恩丹比·阿·恩戈拉即位（1556年）止。'),
    P(1556, 1579, 'Embassies and the Portuguese alliance', '遣使与葡萄牙同盟',
      'From Ndambi a Ngola\'s accession and the second embassy (1556): Dias de Novais\'s mission (1560–1564), Gouveia\'s stay, Luanda (1575–1576) and '
      'the Portuguese soldiers in Ndongo\'s service, until the massacre at Kabasa (1579).',
      '自恩丹比·阿·恩戈拉即位与第二次遣使（1556年）起：迪亚斯·德·诺瓦伊斯之使团（1560—1564年），戈韦亚之留驻，罗安达（1575—1576年）与为恩东戈效力之葡萄牙士兵，至卡巴萨之屠杀（1579年）止。'),
    P(1579, 1599, 'First Portuguese–Ndongo War', '第一次葡萄牙—恩东戈战争',
      'From the massacre of the Portuguese at Kabasa (1579): the Kongo invasion (1580), Massangano (1582), the sobas lost on the coast, the victory '
      'at the Lukala with Matamba (1590) and the counter-offensive, until the border agreed in 1599.',
      '自卡巴萨屠杀葡人（1579年）起：刚果入侵（1580年），马桑加诺（1582年），沿海索巴之失，偕马坦巴于卢卡拉河获胜（1590年）与反攻，至1599年议定边界止。'),
    P(1599, 1626, 'Imbangala wars and Njinga', '因班加拉之战与恩津加',
      'From the border of 1599: Cambambe (1602), the Imbangala in Portuguese service, the sack of Kabasa (1617–1621), Njinga\'s treaty of 1621, Ngola '
      'Mbandi\'s death and Njinga\'s succession (1624), until the Portuguese installed Hari a Kiluanje (1626).',
      '自1599年定界起：坎班贝（1602年），因班加拉人为葡人效力，卡巴萨被洗劫（1617—1621年），恩津加之1621年条约，恩戈拉·姆班迪卒与恩津加继位（1624年），至葡人立哈里·阿·基卢安热（1626年）止。')],
    source=SRC[NDG], reason='S337: re-cut under §1a; start c. 1515 (D1 a), end 1626 kept (D2 a)')

# --- Mbunda (D5 a)
d.set_polity(MBD, source=SRC[MBD], enwiki='Mbunda Kingdom', wikidata='Q17166174', founder_en='', founder_zh='')
SP(MBD, 1, 1650, 1917, CA, YR, DP,
   'The kingdom of the Mbunda mwene in south-eastern Angola, from Mithimoyi in Moxico to the Cuando and Cubango, whose capital was set at Lumbala '
   'N\'guimbo during the southward expansion; its kings conquered the Chokwe intruders, sent chiefs to Barotseland under Mulambwa (late 18th century), '
   'fought the Luvale (c. 1890) and made a treaty with the Aluyi (1893). Start c. 1650 (D5 a): enwiki\'s text puts the settlement in Angola in the 17th '
   'century (its infobox\'s c. 1500 is the date of the migration tradition); the oral list of 21 monarchs from Nkuungu, Naama and Yamvu (the Lunda '
   'founders) to Katavola II carries no dates, so the earlier rulers are not entered. Ends in 1917, when the Portuguese, who had captured Mbandu I '
   'Lyondthzi Kapova in the Kolongongo War (1914), finished the conquest under Mbandu II Kathzungo Shanda. Nominal end: none (the mwene reigned on as '
   'a traditional ruler; Mbandu III Mbandu Lifuti was crowned at Lumbala N\'guimbo in 2008). Evidence tier B (I4 v1.24): known from the Mbunda '
   'traditions collected by Papstein (1994) and the community histories; the dated outside record is the Portuguese war of 1914–1917 (Figueira '
   '1932), so the polity and its first span stay `disputed`.',
   '安哥拉东南姆本达姆韦内之王国，自莫希科之米蒂莫伊至宽多与库邦戈，南扩时定都伦巴拉恩吉姆博；其王征服入侵之乔克韦人，于穆兰布瓦时遣酋长入巴罗策兰（18世纪末），与卢瓦莱人交战（约1890年）并'
   '与阿卢伊人订约（1893年）。起始约1650年（D5 a）：英文维基正文定其于17世纪定居安哥拉（信息框之约1500年为迁徙传说之年代）；自恩库翁古、纳阿马与亚姆武（隆达始祖）至卡塔沃拉二世之21位君主口传名单'
   '无年代，故早期统治者不录。止于1917年：葡人于科隆贡戈战争中俘姆班杜一世·廖恩齐·卡波瓦（1914年），并于姆班杜二世·卡琼戈·尚达时完成征服。名义终止：无（姆韦内作为传统统治者延续；姆班杜三世·'
   '姆班杜·利富蒂2008年于伦巴拉恩吉姆博加冕）。证据等级B（I4 v1.24）：据帕普斯坦（1994年）所辑姆本达传说与社群史；有年代之外部记载为1914—1917年之葡萄牙战争（菲格拉1932年），故该政体及其首时段'
   '定为`disputed`。')
PH[MBD] = d.rephase(MBD, [
    P(1650, 1870, 'Mwene of tradition', '传说之姆韦内',
      'From the settlement in south-eastern Angola (17th century): the southward expansion to the Lungwebungu and Lumbala N\'guimbo, the Chokwe war and '
      'the Mbunda chiefs in Barotseland, until Mbandu I Lyondthzi Kapova\'s accession (c. 1870).',
      '自定居安哥拉东南（17世纪）起：南扩至伦圭本古河与伦巴拉恩吉姆博，乔克韦之战与姆本达酋长入巴罗策兰，至姆班杜一世·廖恩齐·卡波瓦即位（约1870年）止。',
      long_=('a tier B polity whose kings before Mbandu I are known only from an undated oral list', '姆班杜一世之前诸王仅见于无年代口传名单之B级政体')),
    P(1870, 1917, 'Mbandu I and the Kolongongo War', '姆班杜一世与科隆贡戈战争',
      'From Mbandu I\'s accession (c. 1870): the Luvale war (c. 1890), the alliance with the Aluyi (1893), the missions, the Kolongongo War and his '
      'capture (1914), until the Portuguese conquest (1917).',
      '自姆班杜一世即位（约1870年）起：卢瓦莱之战（约1890年），与阿卢伊人结盟（1893年），传教团，科隆贡戈战争与其被俘（1914年），至葡萄牙征服（1917年）止。')],
    source=SRC[MBD], reason='S337: re-cut under §1a as a tier B polity; re-dated c. 1650 (D5 a)')

# ------------------------------------------------------------------ 2b. new polities: Matamba (C010, D3 a), Kasanje (C012, D4 a), Bailundo and Viye (C017, D6 a)
MTSRC = X2(W, MTW, WSA, CMP, BRT, LOC)
MTB = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Kingdom of Matamba', name_zh='马坦巴王国',
                               founder_en='', founder_zh='', present_day_codes='AGO', enwiki='Kingdom of Matamba', wikidata='Q973988'),
    spans=[dict(start=1530, end=1909, start_precision=CA, end_precision=YR, certainty=PB, source=MTSRC, note_en=TAG[0] +
        'The Mbundu kingdom of the Baixa de Cassange between the Lukala and the Kwango, planned as an add in S335 (C010, carried from G14 C014). It '
        'paid tribute to Kongo (1530) and appeared among the Kongo king\'s titles (1535), but its rulers were "probably quite independent" (V2: tribute '
        'is no failure); Kambolo Matamba sent the army that routed the Portuguese at the Lukala with Ndongo (1590). Start c. 1530, the first record. '
        'Njinga of Ndongo, driven from Kindonga, routed and captured Queen Mwongo Matamba and made Matamba her kingdom from 1631 (a change of house; '
        'its rulers kept the title of Ndongo and Matamba): she allied with the Dutch (1641), beat the Portuguese at Kombi (1647) and made peace in '
        '1656–1657. After the civil war (1666–1671) the royal council chose the Guterres house (João, 1669; Francisco I, 1671); Francisco fell at '
        'Katole (1681) but the Portuguese army withdrew. The autos of vassalage of 1683 (Verónica I) and 1744 (Ana II, after an invasion) and the '
        'treaty of 1765 were tribute and nominal suzerainty under R3 a (D3 a): Portugal installed no ruler, posted no capitão-mor at the court and '
        'did not conduct Matamba\'s wars (Verónica fought it in 1689 and 1692–1693; Ana II kept the Lunda trade from Portuguese agents), and in 1767 it '
        'recognised Francisco II while refusing Kamana\'s plea. Divided between Francisco II at Matamba and Queen Kamana at Kindonga (1767), reunited '
        'by her son Ndala Kamana (c. 1810); from about 1830 the Portuguese took its western provinces for coffee and built Duque de Bragança (1838), '
        'and it fought them in the 1890s. Ends in 1909 with the Portuguese expedition that integrated it into Angola (Britannica). No ruler after Ndala '
        'Kamana (to c. 1833) is dated in the sources read. Evidence tier A (I4 v1.24): first contemporary record 1530 (Afonso I of Kongo\'s letter on '
        'Matamba\'s tribute).',
        note_zh=TAG[1] + '卡桑杰低地之姆本杜王国，介于卢卡拉河与宽果河之间，S335计划增补（C010，自G14 C014移交）。其向刚果纳贡（1530年）并列入刚果王号（1535年），然其统治者“或颇为自主”（V2：'
        '纳贡不构成不符）；坎博洛·马坦巴偕恩东戈于卢卡拉河击溃葡人（1590年）。起始约1530年，即最早记载。恩东戈之恩津加被逐出金东加后，击溃并俘获姆翁戈·马坦巴女王，自1631年以马坦巴为其王国'
        '（王室更替；其君保留恩东戈与马坦巴之号）：联合荷兰人（1641年），于孔比败葡人（1647年），1656—1657年议和。内战（1666—1671年）后王室议事会择立古特雷斯家族（若昂，1669年；弗朗西斯科一世，'
        '1671年）；弗朗西斯科战死于卡托莱（1681年），然葡军撤退。1683年（韦罗妮卡一世）与1744年（安娜二世，遭入侵后）之附庸文书及1765年条约依R3 a属纳贡与名义宗主权（D3 a）：葡萄牙未立其君，未于'
        '宫廷派驻总长官，亦未主导马坦巴之战（韦罗妮卡于1689年与1692—1693年与之交战；安娜二世阻葡人代理人染指隆达贸易），1767年葡人承认弗朗西斯科二世而拒卡马纳之请。1767年分裂为马坦巴之弗朗西斯科'
        '二世与金东加之卡马纳女王，约1810年由其子恩达拉·卡马纳重新统一；约1830年起葡人夺其西部诸省种植咖啡并建杜克·德·布拉干萨堡（1838年），19世纪90年代与之交战。止于1909年葡萄牙远征，并入安哥拉'
        '（不列颠百科）。所读资料中恩达拉·卡马纳（至约1833年）之后无有年代之君主。证据等级A（I4 v1.24）：最早同时代记载为1530年（刚果阿方索一世关于马坦巴纳贡之信）。')],
    phases=[P(1530, 1631, 'Kings and queens of Matamba', '马坦巴诸王与女王',
              'From the first record (c. 1530): tribute to Kongo, Ngola Njinga and the Kongo missionaries, Kambolo Matamba\'s army at the Lukala (1590) and '
              'the Portuguese and Imbangala raids (1618–1620), until Njinga captured Queen Mwongo Matamba (1631).',
              '自最早记载（约1530年）起：向刚果纳贡，恩戈拉·恩津加与刚果传教士，坎博洛·马坦巴之军战于卢卡拉河（1590年）与葡人及因班加拉人之袭掠（1618—1620年），至恩津加俘姆翁戈·马坦巴女王（1631年）止。'),
            P(1631, 1663, 'Njinga', '恩津加',
              'From Njinga\'s conquest (1631): the wars on Kasanje, the Dutch alliance and Kombi (1647), the peace of 1656–1657 and the Capuchin mission, until '
              'her death (1663).', '自恩津加征服（1631年）起：攻卡桑杰之战，荷兰同盟与孔比之战（1647年），1656—1657年之和约与嘉布遣会传教，至其卒（1663年）止。'),
            P(1663, 1681, 'Succession wars and Katole', '继承之战与卡托莱',
              'From Njinga\'s death (1663): Barbara, Njinga a Mona\'s usurpation, the council\'s election of João Guterres (1669) and Francisco I (1671), the war '
              'on Kasanje and the battle of Katole (1681).', '自恩津加卒（1663年）起：芭芭拉，恩津加·阿·莫纳篡位，议事会推举若昂·古特雷斯（1669年）与弗朗西斯科一世（1671年），攻卡桑杰之战与卡托莱之战（1681年）。'),
            P(1681, 1767, 'Verónica I to Ana III', '韦罗妮卡一世至安娜三世',
              'From Verónica I\'s accession (1681): the treaty of 1683, the wars of 1689 and 1692–1693, the Holo refugees, the invasion and treaty of 1744 and '
              'the treaty of 1765, until Ana III was killed in Kaluete ka Mbandi\'s coup (1767).',
              '自韦罗妮卡一世即位（1681年）起：1683年条约，1689年与1692—1693年之战，霍洛难民，1744年之入侵与条约及1765年条约，至安娜三世死于卡卢埃特·卡·姆班迪之政变（1767年）止。'),
            P(1767, 1810, 'Divided kingdom', '分裂之王国',
              'From Kaluete ka Mbandi\'s coup (1767): Francisco II at Matamba and Queen Kamana at Kindonga, Kamana\'s appeal to Governor Sousa Coutinho, until '
              'her son reunited the kingdom (c. 1810).', '自卡卢埃特·卡·姆班迪政变（1767年）起：弗朗西斯科二世据马坦巴，卡马纳女王据金东加，卡马纳求助于总督索萨·科蒂尼奥，至其子统一王国（约1810年）止。'),
            P(1810, 1909, 'Reunited kingdom and Portuguese encroachment', '重新统一之王国与葡萄牙之侵逼',
              'From Ndala Kamana\'s coronation (c. 1810): the loss of the western provinces to coffee planters, Duque de Bragança (1838), the wars of the 1890s, '
              'until the Portuguese expedition (1909).', '自恩达拉·卡马纳加冕（约1810年）起：西部诸省为咖啡种植者所夺，杜克·德·布拉干萨堡（1838年），19世纪90年代之战，至葡萄牙远征（1909年）止。')],
    ratings={}, source=MTSRC, reason_en='S335 C010 planned add: the Kingdom of Matamba, c. 1530–1909')

KJSRC = X2(W, KJW, WSA, KWN, HZE)
KSJ = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Kasanje Kingdom', name_zh='卡桑杰王国',
                               founder_en='Kasanje ka Kulashingo', founder_zh='卡桑杰·卡·库拉申戈', present_day_codes='AGO', enwiki='Kasanje Kingdom', wikidata='Q2941209'),
    spans=[dict(start=1620, end=1850, start_precision=CA, end_precision=YR, certainty=PB, source=KJSRC, note_en=TAG[0] +
        'The Imbangala kingdom on the upper Kwango, planned as an add in S335 (C012, carried from G14 C014): an Imbangala band that deserted the '
        'Portuguese settled among the Mbundu under its leader Kasanje (c. 1620), and its kinguri was elected from the three founding clans by the '
        'makota and installed with the malunga relics. Traditional (nominal) start: c. 1620 (Kasanje ka Kulashingo, after whom the kingdom is named; the '
        'stored start; the court historians of the 1650s traced the line to Zimbo and Tembandumba). It fought Njinga, conquered Lubolo, Haku and Bembe '
        '(1657) and controlled the slave route from the Lunda to Luanda through the Portuguese fair at its court; Matamba attacked it (1680), and the '
        'treaty of 1683 bound Matamba to acknowledge its independence. Ends under R3 a in 1850 (D4 a), when Salles Ferreira\'s column invaded, Mbumba a '
        'Kinguri fled with the relics and the Portuguese installed Kalunga ka Kisanga, a baptised "puppet" not elected by the makota (Portugal '
        'installed the ruler). Evidence tier A (I4 v1.24): first contemporary record c. 1622 (the Portuguese reports of Kasanje\'s desertion and '
        'settlement; Kalunga ka Kilombo and Ngonga a Mbande in Cavazzi and Cadornega).',
        note_zh=TAG[1] + '宽果河上游之因班加拉王国，S335计划增补（C012，自G14 C014移交）：一支叛离葡人之因班加拉战团在首领卡桑杰率领下定居于姆本杜人中（约1620年），其金古里由马科塔自三个建国'
        '氏族中推举，并以马伦加圣物即位。传统（名义）起始：约1620年（王国以之命名之卡桑杰·卡·库拉申戈；即所存起始；17世纪50年代之宫廷史家将其世系上溯至津博与滕班敦巴）。其与恩津加交战，征服卢博洛、'
        '哈库与本贝（1657年），并经其宫廷旁之葡萄牙集市控制自隆达至罗安达之奴隶商路；马坦巴攻之（1680年），1683年条约约束马坦巴承认其独立。依R3 a止于1850年（D4 a）：萨莱斯·费雷拉之军入侵，姆本巴·'
        '阿·金古里携圣物出逃，葡人立受洗之卡伦加·卡·基桑加，此“傀儡”未经马科塔推举（葡萄牙所立）。证据等级A（I4 v1.24）：最早同时代记载为约1622年（葡萄牙关于卡桑杰叛离与定居之报告；卡瓦齐与卡多内'
        '加记卡伦加·卡·基隆博与恩贡加·阿·姆班德）。'),
        dict(start=1857, end=1912, start_precision=YR, end_precision=YR, certainty=DP, source=KJSRC, note_en=
        'After a dependency gap (1850–1857: Kalunga ka Kisanga, the Portuguese-installed kinguri, was assassinated by Mbumba\'s loyalists late in 1850; '
        'Kambolo ka Ngonga, "Dom Fernando Accacio Ferreira" to the Portuguese, reigned 1851–1856 and Kamweje ka Kalunga died in 1857), Mbumba a Kinguri '
        'returned and reigned again (1857–1873) while the Portuguese campaigns against Kasanje petered out (1862, Pélissier) and the Ovimbundu routes '
        'took its trade (§3.3: the same kingdom after seven years). After his death the electoral clans fought a civil war (1873–1883); Kwango swore '
        'fealty to Luís I of Portugal (1883–1885), an act of tribute under R3 a; long vacancies followed (1888–1896, 1896–1911), the clans failing to agree '
        'on a kinguri. Ends in 1912, when Ngwangwa, who had defeated both factions, led a revolt against the Portuguese and was crushed (WorldStatesmen: '
        'the state extinguished in 1912). Nominal end: none.',
        note_zh='经依附中断（1850—1857年：葡立之金古里卡伦加·卡·基桑加于1850年末为姆本巴之拥护者所刺；坎博洛·卡·恩贡加，葡人称“多姆·费尔南多·阿卡西奥·费雷拉”，1851—1856年在位，卡姆韦热·卡·'
        '卡伦加卒于1857年）后，姆本巴·阿·金古里归来复位（1857—1873年），葡人对卡桑杰之征讨渐息（1862年，佩利西耶），其贸易为奥文本杜商路所夺（§3.3：七年后之同一王国）。其卒后诸选举氏族内战'
        '（1873—1883年）；宽果向葡萄牙国王路易一世宣誓效忠（1883—1885年），依R3 a属纳贡；此后长期空位（1888—1896年、1896—1911年），诸氏族未能议定金古里。止于1912年：击败两派之恩关瓜率众抗葡而被'
        '镇压（WorldStatesmen：1912年国亡）。名义终止：无。')],
    phases=[P(1620, 1655, 'Kasanje and Kalunga ka Kilombo', '卡桑杰与卡伦加·卡·基隆博',
              'From the settlement on the upper Kwango (c. 1620): the founding wars, Njinga\'s attacks (1634–1635) and the conquests of Lubolo and Haku, until '
              'Kalunga ka Kilombo was killed by his adopted son (1655).',
              '自定居宽果河上游（约1620年）起：建国之战，恩津加之进攻（1634—1635年）与征服卢博洛及哈库，至卡伦加·卡·基隆博为其养子所杀（1655年）止。'),
            P(1655, 1680, 'Ngonga a Mbande', '恩贡加·阿·姆班德',
              'From Ngonga a Mbande\'s accession (1655): the conquest of Bembe (1657), the six languages of the kingdom, the Portuguese traders at court and '
              'Cadornega\'s 300,000 subjects, until he was killed in the attack of Matamba and the Mbundu (c. 1680).',
              '自恩贡加·阿·姆班德即位（1655年）起：征服本贝（1657年），王国之六种语言，宫廷之葡萄牙商人与卡多内加所称之三十万臣民，至其死于马坦巴与姆本杜人之进攻（约1680年）止。'),
            P(1680, 1750, 'After Katole', '卡托莱之后',
              'From the usurpation of Kingwangwa kya Kima (c. 1680): the battle of Katole and the treaty of 1683 recognising Kasanje, the fair and the Lunda '
              'trade, until Ngunza a Kambamba\'s accession (c. 1750).',
              '自金关瓜·基亚·基马篡位（约1680年）起：卡托莱之战与承认卡桑杰之1683年条约，集市与隆达贸易，至恩贡扎·阿·坎班巴即位（约1750年）止。'),
            P(1750, 1792, 'Ngunza a Kambamba and his successors', '恩贡扎·阿·坎班巴及其继任者',
              'From Ngunza a Kambamba\'s accession (c. 1750): the height of the slave trade to Luanda and the short reigns of the 1770s–1780s, until Malenge a '
              'Ngonga\'s accession (1792).', '自恩贡扎·阿·坎班巴即位（约1750年）起：输往罗安达之奴隶贸易鼎盛与18世纪70—80年代之短暂诸王，至马伦盖·阿·恩贡加即位（1792年）止。'),
            P(1792, 1850, 'Malenge a Ngonga to Mbumba a Kinguri', '马伦盖·阿·恩贡加至姆本巴·阿·金古里',
              'From Malenge a Ngonga\'s accession (1792): his defeat by the commander of Pungo Andongo (1805), the decline of the slave trade and Mbumba a '
              'Kinguri\'s first reign, until the Portuguese invasion and installation of Kalunga ka Kisanga (1850).',
              '自马伦盖·阿·恩贡加即位（1792年）起：其为蓬戈安东戈司令所败（1805年），奴隶贸易之衰落与姆本巴·阿·金古里首次在位，至葡人入侵并立卡伦加·卡·基桑加（1850年）止。'),
            P(1857, 1873, 'Mbumba a Kinguri restored', '姆本巴·阿·金古里复位',
              'From Mbumba a Kinguri\'s return (1857): the end of the Portuguese campaigns (1862), the decline of the fair and the rise of the Ovimbundu '
              'routes, until his death (1873).', '自姆本巴·阿·金古里归来（1857年）起：葡人征讨结束（1862年），集市衰落与奥文本杜商路兴起，至其卒（1873年）止。'),
            P(1873, 1912, 'Civil wars and vacancies', '内战与空位',
              'From Mbumba\'s death (1873): the civil war of the clans (1873–1883), Kwango\'s fealty to Portugal (1883–1885), the vacancies of 1888–1896 and '
              '1896–1911, until Ngwangwa\'s revolt was crushed (1912).',
              '自姆本巴卒（1873年）起：诸氏族内战（1873—1883年），宽果向葡萄牙效忠（1883—1885年），1888—1896年与1896—1911年之空位，至恩关瓜起事被镇压（1912年）止。')],
    ratings={}, source=KJSRC, reason_en='S335 C012 planned add: the Kasanje Kingdom, c. 1620–1850 and 1857–1912')

BLSRC = X2(W, BLW, WSA, EHR)
BLD = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Kingdom of Bailundo', name_zh='拜伦杜王国',
                               founder_en='Katyavala I', founder_zh='卡蒂亚瓦拉一世', present_day_codes='AGO', enwiki='Bailundo (kingdom)', wikidata='Q4848487'),
    spans=[dict(start=1700, end=1776, start_precision=CA, end_precision=YR, certainty=PB, source=BLSRC, note_en=TAG[0] +
        'The largest of the Ovimbundu kingdoms of the central highlands, at the ombala of Bailundo (Halavala), tested in G16 B2 (S335 C017) and passing '
        '(D6 a): its kings took tribute from chiefdoms around it and made their own wars on Cilemo, Sambo and the Portuguese vassals of Sumbe, Haku and '
        'Tambo. Traditional (nominal) start: c. 1700 (Katyavala I, who took Halavala with a gun, according to tradition and archival evidence; the '
        'stored start). Ends under R3 a in 1776, when António de Lencastre\'s army defeated Chingui and his allies (the war of 1773/4–1776), captured him '
        'in the Lumbanganda mountains and invested his son Chingui II, "demanding loyalty" (Portugal deposed and installed the ruler; Wheeler: "the '
        'Portuguese overthrew the rulers of the kingdoms of Bailundu and Bihe in 1776"). Evidence tier A (I4 v1.24): first contemporary record c. 1770 '
        '(the Portuguese reports of Samandalu and Chingui and the war of 1773–1776).',
        note_zh=TAG[1] + '中部高原奥文本杜诸王国中最大者，王都在拜伦杜（哈拉瓦拉），于G16 B2检验（S335 C017）并通过（D6 a）：其王向周边酋邦征贡，自行攻伐奇莱莫、桑博及葡人附庸松贝、哈库与坦博。'
        '传统（名义）起始：约1700年（据传说与档案证据，卡蒂亚瓦拉一世持枪据哈拉瓦拉；即所存起始）。依R3 a止于1776年：安东尼奥·德·兰卡斯特之军击败钦吉及其盟友（1773/4—1776年之战），于伦班甘达山中俘之，'
        '并立其子钦吉二世，“要求效忠”（葡萄牙废立其君；惠勒：“1776年葡人推翻拜伦杜与比耶两国之君”）。证据等级A（I4 v1.24）：最早同时代记载为约1770年（葡萄牙关于萨曼达卢、钦吉及1773—1776年之战之报告）。'),
        dict(start=1780, end=1902, start_precision=YR, end_precision=YR, certainty=PB, source=BLSRC, note_en=
        'After a dependency gap (1776–1780: Chingui II, invested by the Portuguese, and Kapangano, whom they installed in 1778), Kapangano was overthrown '
        'and Ekuikui I, son of the captive Chingui, took the throne (1780; §3.3: the same kingdom after four years). A Portuguese local governor sat beside '
        'the king with limited powers, but the kings fought Viye and their neighbours, held 3,800 guns (1785), 82 chiefdoms and 2,056 villages (1799) and '
        'rebelled into the 1830s, so the vassalage was tribute (R3 a). Ekuikui II (1876–1890) kept the Portuguese at bay and asked in vain for a '
        'capitão-mor to raise his rank; under Numa II the Portuguese pressed in (Numa killed by Captain Teixeira da Silva), built a fort near the capital '
        '(1896) and were beaten, and their candidate for the succession failed (Wheeler). Ends in 1902, when Kalandula, crowned on 7 April 1902, and his '
        'councillor Mutu ya Kevela, who refused to recognise the capitão-mor, led the Ovimbundu kingdoms in revolt and were defeated (Mutu ya Kevela killed '
        '4 August 1902, Kalandula captured); the kingdom lost its autonomy by 1903–1904. Nominal end: none (the kings of Bailundo reign on as traditional '
        'authorities; Tchongolola Tchongonga Ekuikui VI elected in 2021).',
        note_zh='经依附中断（1776—1780年：葡人所立之钦吉二世与1778年所立之卡潘加诺）后，卡潘加诺被推翻，被俘之钦吉之子埃奎奎一世即位（1780年；§3.3：四年后之同一王国）。葡萄牙地方官驻于国王之侧而'
        '权力有限，然诸王与维耶及邻邦交战，拥枪三千八百支（1785年）、酋邦82个与村落2056座（1799年），反叛至19世纪30年代，故附庸属纳贡（R3 a）。埃奎奎二世（1876—1890年）遏制葡人，并徒然请求派驻总'
        '长官以提高其地位；努马二世时葡人进逼（努马为特谢拉·达席尔瓦上尉所杀），于王都附近筑堡（1896年）而战败，其扶立继承人之图谋亦失败（惠勒）。止于1902年：1902年4月7日加冕之卡兰杜拉与拒认总长官'
        '权威之谋臣穆图·亚·凯韦拉率奥文本杜诸国起事而败（穆图·亚·凯韦拉1902年8月4日被杀，卡兰杜拉被俘）；1903—1904年王国丧失自治。名义终止：无（拜伦杜诸王作为传统权威延续；2021年推举冲戈洛拉·'
        '冲贡加·埃奎奎六世）。')],
    phases=[P(1700, 1776, 'Katyavala I to Chingui', '卡蒂亚瓦拉一世至钦吉',
              'From Katyavala I\'s seizure of Halavala (c. 1700): Jahulu I\'s wars on Cilemo and Sambo, the raids on the Portuguese vassals towards the Kwanza and '
              'the war of 1773/4–1776, until Chingui\'s capture (1776).',
              '自卡蒂亚瓦拉一世据哈拉瓦拉（约1700年）起：贾胡卢一世攻奇莱莫与桑博，袭掠宽扎河方向之葡人附庸与1773/4—1776年之战，至钦吉被俘（1776年）止。'),
            P(1780, 1876, 'Ekuikui I and his successors', '埃奎奎一世及其继任者',
              'From Ekuikui I\'s accession (1780): the wars with Viye, the Portuguese local governor, the revolts to the 1830s and the caravan trade, until '
              'Ekuikui II\'s accession (1876).', '自埃奎奎一世即位（1780年）起：与维耶之战，葡萄牙地方官，至19世纪30年代之反叛与商队贸易，至埃奎奎二世即位（1876年）止。'),
            P(1876, 1890, 'Ekuikui II', '埃奎奎二世',
              'From Ekuikui II\'s accession (1876): the rubber boom, the American mission (1881), Esele, Viye and Bukusu subservient, until his death (1890).',
              '自埃奎奎二世即位（1876年）起：橡胶繁荣，美国传教团（1881年），埃塞莱、维耶与布库苏臣服，至其卒（1890年）止。'),
            P(1890, 1902, 'Numa II to Kalandula', '努马二世至卡兰杜拉',
              'From Numa II\'s accession and the fall of Viye (1890): the Portuguese pressure, the fort of 1896 and the failed Portuguese candidate, the rubber '
              'crash, until the revolt of 1902 and its defeat.', '自努马二世即位与维耶陷落（1890年）起：葡人进逼，1896年之堡与葡人扶立继承人之失败，橡胶价格暴跌，至1902年起事及其失败止。')],
    ratings={}, source=BLSRC, reason_en='S335 C017 tested and passed (D6 a): the Kingdom of Bailundo, c. 1700–1776 and 1780–1902')

VYSRC = X2(W, VYW, WSA, EHR)
VYE = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Kingdom of Viye', name_zh='维耶王国',
                               founder_en='Viye', founder_zh='维耶', present_day_codes='AGO', enwiki='Viye', wikidata='Q7937982'),
    spans=[dict(start=1750, end=1776, start_precision=CA, end_precision=YR, certainty=PB, source=VYSRC, note_en=TAG[0] +
        'The Ovimbundu kingdom of Viye (Bié) on the Kukema, with its capital at Ecovongo, a crossroads of the caravan trade, tested in G16 B2 (S335 C017) '
        'and passing (D6 a): its kings had tributary states (Kabanda, Kapollo, Kakiongo and others in the 1790s) and made their own wars. Traditional '
        '(nominal) start: c. 1750 (Viye, the hunter-founder of tradition, invested c. 1750; the stored start). Ends under R3 a in 1776, when the '
        'Portuguese, at war with Bailundo and Viye, brought back Kangombe, whom his brother King Njilahulu had sold into slavery, and set him over Viye '
        '(1776 in Wheeler; 1778 in the war article) (Portugal installed the ruler). Evidence tier A (I4 v1.24): first contemporary record 1755 (Domingos '
        'da Fonseca Negrão\'s journey).',
        note_zh=TAG[1] + '库克马河畔之奥文本杜王国维耶（比耶），都于埃科冯戈，商队贸易之枢纽，于G16 B2检验（S335 C017）并通过（D6 a）：其王有纳贡诸国（18世纪90年代之卡班达、卡波洛、卡基翁戈等）'
        '并自行攻伐。传统（名义）起始：约1750年（传说中之猎人开创者维耶，约1750年即位；即所存起始）。依R3 a止于1776年：葡人与拜伦杜及维耶交战，带回被其兄恩吉拉胡卢国王卖为奴隶之坎贡贝，立之治维耶'
        '（惠勒为1776年；战争条目为1778年）（葡萄牙所立）。证据等级A（I4 v1.24）：最早同时代记载为1755年（多明戈斯·达丰塞卡·内格朗之行程）。'),
        dict(start=1795, end=1890, start_precision=CA, end_precision=YR, certainty=PB, source=VYSRC, note_en=
        'After a dependency gap (1776–1795: Kangombe, installed by the Portuguese, reigned and made wars on his neighbours under their suzerainty), his son '
        'Kawewe, chosen by the mocotas and nobles among the late king\'s sons and brothers (Correia, 1797), succeeded (c. 1795; §3.3: the same kingdom '
        'after nineteen years). The captain-major posted to Viye reported in 1810 that the king ruled and he "simply followed orders" (R3 a: a capitão-mor '
        'whose orders the ruler did not obey); Viye fought Bailundo, numbered about 80,000 people in the 1840s and hosted Silva Porto\'s caravans. Ends '
        'in 1890, when King Ndunduma ordered Paiva Couceiro\'s soldiers out, Silva Porto killed himself, and Artur de Paiva\'s column razed Ecovongo (4 '
        'November) and took Ndunduma prisoner (4 December 1890); Fort Silva Porto was built with a garrison and the sub-chiefs elected a king under '
        'Portuguese rule (a "puppet state"). Nominal end: none (the kings of Viye continued as traditional authorities; Soma Afonso Viti today).',
        note_zh='经依附中断（1776—1795年：葡人所立之坎贡贝在其宗主权下在位并攻伐邻邦）后，其子卡韦韦由莫科塔与贵族自先王诸子与兄弟中推举（科雷亚，1797年）而继位（约1795年；§3.3：十九年后之同一王国）。'
        '1810年派驻维耶之总长官报告称国王统治而己“仅奉命行事”（R3 a：君主不从其令之总长官）；维耶与拜伦杜交战，19世纪40年代人口约八万，接待席尔瓦·波尔图之商队。止于1890年：恩敦杜马国王令派瓦·'
        '库塞罗之兵离境，席尔瓦·波尔图自尽，阿图尔·德·派瓦之军夷平埃科冯戈（11月4日）并俘恩敦杜马（1890年12月4日）；建席尔瓦·波尔图堡驻军，诸副酋长于葡萄牙统治下另立国王（“傀儡国”）。名义终止：无'
        '（维耶诸王作为传统权威延续；今为索马·阿丰索·维蒂）。')],
    phases=[P(1750, 1776, 'Viye to Njilahulu', '维耶至恩吉拉胡卢',
              'From Viye\'s investiture (c. 1750): Negrão\'s journey (1755), Ulundo\'s conquests to the Kukema and the expulsion of the Ganguela, Njilahulu\'s '
              'reign and the war with the Portuguese, until Kangombe was set over Viye (1776).',
              '自维耶即位（约1750年）起：内格朗之行（1755年），乌伦多扩疆至库克马河并逐甘格拉人，恩吉拉胡卢在位与对葡之战，至坎贡贝被立为维耶之君（1776年）止。'),
            P(1795, 1848, 'Kawewe and Moma to Kayangula', '卡韦韦与莫马至卡扬古拉',
              'From Kawewe\'s election (c. 1795): the revolts and Moma\'s accession, the tributaries, the powerless captain-major (1810), the wars with Bailundo, '
              'until the succession war of 1848.', '自卡韦韦被推举（约1795年）起：叛乱与莫马即位，纳贡诸国，无权之总长官（1810年），与拜伦杜之战，至1848年继承之战止。'),
            P(1848, 1890, 'Succession war to Ndunduma', '继承之战至恩敦杜马',
              'From the succession war of 1848: Magyar\'s stay (1848–1857), Mukinda\'s regency, Konya Cilemo\'s long reign and Silva Porto\'s trade, the missions, '
              'until Ndunduma\'s capture (1890).', '自1848年继承之战起：马扎尔之居留（1848—1857年），穆金达摄政，孔亚·奇莱莫之长期在位与席尔瓦·波尔图之贸易，传教团，至恩敦杜马被俘（1890年）止。')],
    ratings={}, source=VYSRC, reason_en='S335 C017 tested and passed (D6 a): the Kingdom of Viye, c. 1750–1776 and 1795–1890')
NEWP = [MTB, KSJ, BLD, VYE]
SRC[MTB], SRC[KSJ], SRC[BLD], SRC[VYE] = MTSRC, KJSRC, BLSRC, VYSRC
d.add_relation(NDG, KON, 'vassal_of', start=1515, end=1556, certainty=DP, source=SRC[NDG], note_en='Tribute and titles: "Angola" among the Kongo king\'s titles (1535); no ngola installed by Kongo', note_zh='纳贡与名号：“安哥拉”列入刚果王号（1535年）；刚果未立恩戈拉')
d.add_relation(MTB, NDG, 'claims_succession_of', start=1626, certainty=CT, source=MTSRC, note_en='Njinga, deposed in Ndongo by the Portuguese (1626), carried her claim to Matamba (1631); she and her successors ruled as kings of Ndongo and Matamba', note_zh='恩津加于恩东戈为葡人所废（1626年），携其王统入马坦巴（1631年）；其与继任者以恩东戈与马坦巴之王为号')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
NG, QN, MW, KG, SM = 'title.ngola', 'title.queen', 'title.mwene', 'title.kinguri', 'title.soma_inene'
EW = ('enwiki', '英文维基'); WS_ = ('WorldStatesmen', 'WorldStatesmen')
def both(x='', y=''):
    return ('enwiki and WorldStatesmen' + (f'; {x}' if x else ''), '英文维基与WorldStatesmen' + (f'；{y}' if y else ''))

# --- Ndongo: enwiki (main article and List of Ngolas) against WorldStatesmen
add(NDG, 'Ngola Kiluanje kia Samba', '恩戈拉·基卢安热·基亚·桑巴', 1515, 1556, PB, 'Sent ambassadors to Portugal in 1518 (enwiki); "as a BaKongo tributary" in the List of Ngolas; not in WorldStatesmen',
    '1518年遣使葡萄牙（英文维基）；恩戈拉名单列为“刚果之纳贡者”；WorldStatesmen未列', NG, sp=CA)
n, z = both(); chk(NDG, 'R015507', 1556, 1561, PB, n, z, NG)
n, z = both(); chk(NDG, 'R015508', 1561, 1575, PB, n, z, NG)
n, z = both('WorldStatesmen to 1595, overlapping his successor; Njinga Ndambi Kilombo kia Kasenda in the main article, who began the war of 1579', 'WorldStatesmen至1595年，与继任者重叠；正文称恩津加·恩丹比·基隆博·基亚·卡森达，1579年开战')
chk(NDG, 'R015509', 1575, 1592, PB, n, z, NG)
d.rename_ruler('R015510', source=SRC[NDG], name_en='Mbandi Ngola Kiluanje', name_zh='姆班迪·恩戈拉·基卢安热', alt_name_en='Mbandi a Ngola', alt_name_zh='姆班迪·阿·恩戈拉', reason='WorldStatesmen\'s fuller name; enwiki\'s as alternative')
n, z = both('father of Ngola Mbandi and Njinga', '恩戈拉·姆班迪与恩津加之父'); chk(NDG, 'R015510', 1592, 1617, PB, n, z, NG)
d.rename_ruler('R015511', source=SRC[NDG], name_en='Ngola Mbandi', name_zh='恩戈拉·姆班迪', alt_name_en='Mbandi', alt_name_zh='姆班迪', reason='enwiki and WorldStatesmen')
n, z = both('took refuge on Kindonga after the sack of Kabasa; died by his own hand (1624)', '卡巴萨被洗劫后避居金东加；1624年自尽'); chk(NDG, 'R015511', 1617, 1624, PB, n, z, NG)
d.rename_ruler('R015512', source=SRC[NDG], name_en='Njinga Mbande', name_zh='恩津加·姆班德', alt_name_en='Ana de Sousa Nzinga Mbande', alt_name_zh='安娜·德索萨·恩津加·姆班德', reason='enwiki\'s article name; her baptismal name as alternative')
n, z = both('regent for her brother\'s son, then queen; deposed by the Portuguese (1626), she fought on and ruled Matamba from 1631', '先为其侄摄政，继而为女王；1626年为葡人所废，继续抗战，1631年起统治马坦巴')
chk(NDG, 'R015512', 1624, 1626, CT, n, z, NG)

# --- Mbunda: the enwiki infobox and article against the Kolongongo War article (no independent dated list)
chk(MBD, 'R014866', 1870, 1914, DP, 'The 21st mwene of the oral list; dates from the enwiki infobox ("1800s" in his own article); captured by the Portuguese in the Kolongongo War (1914) (enwiki; Papstein as cited)',
    '口传名单第21位姆韦内；年代据英文维基信息框（其本人条目作“19世纪”）；1914年科隆贡戈战争中为葡人所俘（英文维基；引帕普斯坦）', MW, sp=CA)
d.rename_ruler('R014867', source=SRC[MBD], name_en='Mbandu II Kathzungo Shanda', name_zh='姆班杜二世·卡琼戈·尚达', alt_name_en='Mbandu II Kathzungo Xaanda', alt_name_zh='姆班杜二世·卡琼戈·夏安达', reason='spelling of the enwiki infobox; the list\'s as alternative')
chk(MBD, 'R014867', 1914, 1917, DP, 'Son of Mbandu I; king during the Kolongongo War until the Portuguese conquest (enwiki "Kolongongo War", "Rulers of Mbundaland")',
    '姆班杜一世之子；科隆贡戈战争期间至葡萄牙征服在位（英文维基《科隆贡戈战争》《姆本达兰统治者》）', MW)

# --- Matamba: enwiki (list and article) against WorldStatesmen and Campos (archival chronology)
add(MTB, 'Ngola Njinga', '恩戈拉·恩津加', 1550, '', DP, 'Ruler of Matamba in the mid-16th century who received Kongo missionaries sent by Diogo I (1545–1561) (enwiki); not in WorldStatesmen',
    '16世纪中叶之马坦巴统治者，接待刚果迪奥戈一世（1545—1561年）所遣传教士（英文维基）；WorldStatesmen未列', NG, sp=FL, ep=UN)
add(MTB, 'Kambolo Matamba', '坎博洛·马坦巴', 1590, '', PB, 'Fl. 1590s; probably the king who sent the army to the Lukala (1590) (enwiki; WorldStatesmen "1590\'s")', '16世纪90年代在位；或即遣军赴卢卡拉河之王（1590年）（英文维基；WorldStatesmen“16世纪90年代”）', NG, sp=FL, ep=UN)
add(MTB, 'Mwongo Matamba', '姆翁戈·马坦巴', 1631, 1631, PB, 'Queen, routed and captured by Njinga (enwiki; WorldStatesmen 1631)', '女王，为恩津加所败并俘（英文维基；WorldStatesmen 1631年）', QN, sp=FL)
n, z = both('Campos: the joint kingdom from 1631; queen of Ndongo from 1624 (P00801)', '坎波斯：1631年起之联合王国；1624年起为恩东戈女王（P00801）')
add(MTB, 'Njinga Mbande', '恩津加·姆班德', 1631, 1663, CT, n, z, NG, alt_name_en='Ana de Sousa Nzinga Mbande', alt_name_zh='安娜·德索萨·恩津加·姆班德')
n, z = both('Campos: Bárbara I, died 1666', '坎波斯：芭芭拉一世，1666年卒'); add(MTB, 'Mukambu Mbandi', '穆坎布·姆班迪', 1663, 1666, CT, n, z, QN, alt_name_en='Barbara', alt_name_zh='芭芭拉')
add(MTB, 'Njinga a Mona', '恩津加·阿·莫纳', 1666, 1669, PB, 'First reign; the Imbangala general, not of royal blood (Campos: António I Carrasco; enwiki; WorldStatesmen)', '首次在位；因班加拉将领，非王族（坎波斯：安东尼奥一世·卡拉斯科；英文维基；WorldStatesmen）', NG, alt_name_en='António Carrasco', alt_name_zh='安东尼奥·卡拉斯科')
n, z = both('Campos: D. João I, elected by the royal council in 1669, died 1670 (the 1989 Library of Congress study says Portugal installed him; Campos and Thornton do not)', '坎波斯：若昂一世，1669年由王室议事会推举，1670年卒（1989年美国国会图书馆国别研究称葡人立之；坎波斯与桑顿不从）')
add(MTB, 'João Guterres Ngola Kanini', '若昂·古特雷斯·恩戈拉·卡尼尼', 1669, 1670, CT, n, z, NG)
add(MTB, 'Luís Guterres', '路易斯·古特雷斯', 1670, 1670, PB, 'Eldest son of João; reigned a few months until Njinga a Mona drove him out (Campos; enwiki "Njinga a Mona"); not in WorldStatesmen', '若昂之长子；在位数月，为恩津加·阿·莫纳所逐（坎波斯；英文维基《恩津加·阿·莫纳》）；WorldStatesmen未列', NG)
add(MTB, 'Njinga a Mona', '恩津加·阿·莫纳', 1670, 1671, PB, 'Second reign (Campos and enwiki to 1671; WorldStatesmen to 1680, the year Francisco killed him in battle)', '第二次在位（坎波斯与英文维基至1671年；WorldStatesmen至1680年，即弗朗西斯科于战中杀之之年）', NG, alt_name_en='António Carrasco', alt_name_zh='安东尼奥·卡拉斯科')
add(MTB, 'Francisco I Guterres Ngola Kanini', '弗朗西斯科一世·古特雷斯·恩戈拉·卡尼尼', 1671, 1681, CT, 'Installed by the royal council (1671); killed at Katole on 4 September 1681 (Campos; enwiki; WorldStatesmen from 1680)', '1671年由王室议事会拥立；1681年9月4日战死于卡托莱（坎波斯；英文维基；WorldStatesmen自1680年）', NG)
n, z = both('Campos: died in early December 1721', '坎波斯：1721年12月初卒'); add(MTB, 'Verónica I Guterres Kandala Kingwanga', '韦罗妮卡一世·古特雷斯·坎达拉·金关加', 1681, 1721, CT, n, z, QN)
n, z = both('Campos: to c. 1741', '坎波斯：至约1741年'); add(MTB, 'Afonso I Álvares de Pontes', '阿丰索一世·阿尔瓦雷斯·德蓬特斯', 1721, 1741, CT, n, z, NG)
add(MTB, 'Juliana I', '茹莉安娜一世', 1741, 1742, PB, 'Reigned briefly (Campos); not in enwiki or WorldStatesmen', '短暂在位（坎波斯）；英文维基与WorldStatesmen未列', QN)
add(MTB, 'Ana II Guterres', '安娜二世·古特雷斯', 1742, 1756, CT, 'Campos (1742–1756; enwiki and WorldStatesmen from 1741); signed the treaty of vassalage after the invasion of 1744', '坎波斯（1742—1756年；英文维基与WorldStatesmen自1741年）；1744年入侵后签订附庸条约', QN)
add(MTB, 'Verónica II', '韦罗妮卡二世', 1756, 1759, PB, 'Overthrown between 1759 and 1764 (Campos); 1756–1758 in enwiki and WorldStatesmen', '于1759至1764年间被推翻（坎波斯）；英文维基与WorldStatesmen作1756—1758年', QN, ep=CA)
add(MTB, 'Ana III', '安娜三世', 1759, 1767, PB, 'Killed in her nephew Kaluete ka Mbandi\'s coup (1767) (Campos; enwiki and WorldStatesmen from 1758)', '死于其侄卡卢埃特·卡·姆班迪之政变（1767年）（坎波斯；英文维基与WorldStatesmen自1758年）', QN, sp=CA)
n, z = both('Campos: Kaluete ka Mbandi, recognised by the Portuguese, reigned at Matamba to c. 1810', '坎波斯：卡卢埃特·卡·姆班迪，为葡人所承认，于马坦巴在位至约1810年')
add(MTB, 'Francisco II Kaluete ka Mbandi', '弗朗西斯科二世·卡卢埃特·卡·姆班迪', 1767, 1810, PB, n, z, NG, ep=CA)
add(MTB, 'Kamana', '卡马纳', 1767, 1810, PB, 'Daughter of Ana III; queen of the rival kingdom at the Kindonga islands (Campos; enwiki); not in WorldStatesmen', '安娜三世之女；金东加诸岛对立王国之女王（坎波斯；英文维基）；WorldStatesmen未列', QN, ep=CA, role='rival_claimant')
n, z = both('Campos: Ndala a Kamana, sole king c. 1810–c. 1833', '坎波斯：恩达拉·阿·卡马纳，约1810—约1833年为唯一国王')
add(MTB, 'Ndala Kamana', '恩达拉·卡马纳', 1810, 1833, PB, n, z, NG, sp=CA, ep=CA)

# --- Kasanje: enwiki (Miller's compiled list) against WorldStatesmen (from c. 1650, the same compilation)
KL = [('Kasanje ka Kulashingo', '卡桑杰·卡·库拉申戈', 1620, 1622, CA, YR, DP, 'Founder; captured and executed by the Portuguese (enwiki c. 1616–1622); not in WorldStatesmen', '开创者；为葡人所俘并处决（英文维基约1616—1622年）；WorldStatesmen未列'),
      ('Kalunga ka Kilombo', '卡伦加·卡·基隆博', 1622, 1655, YR, YR, PB, 'Killed by his adopted son (enwiki); not in WorldStatesmen', '为其养子所杀（英文维基）；WorldStatesmen未列'),
      ('Ngonga a Mbande', '恩贡加·阿·姆班德', 1655, 1680, YR, CA, PB, 'Pascoal Machado; killed in an attack of Matamba and the Mbundu (enwiki 1655–1679; WorldStatesmen c. 1650–1680)', '帕斯夸尔·马沙多；死于马坦巴与姆本杜人之进攻（英文维基1655—1679年；WorldStatesmen约1650—1680年）'),
      ('Kingwangwa kya Kima', '金关瓜·基亚·基马', 1680, 1681, CA, YR, DP, 'Usurper (both lists)', '篡位者（两名单）'),
      ('Kitamba kya Keta', '基坦巴·基亚·凯塔', 1681, 1690, YR, CA, DP, 'Possibly "Luiz Dala" (both lists; end "1690?")', '或即“路易斯·达拉”（两名单；终年“1690?”）'),
      ('Kiluanje kya Ngonga', '基卢安热·基亚·恩贡加', 1695, '', CA, UN, DP, 'c. 1690s–1700s (both lists); Mwanya a Kasanje before him in enwiki only', '约17世纪90年代—18世纪初（两名单）；其前之姆瓦尼亚·阿·卡桑杰仅见于英文维基'),
      ('Kinguri kya Kasombe', '金古里·基亚·卡松贝', 1705, '', CA, UN, DP, 'c. 1700s (both lists)', '约18世纪初（两名单）'),
      ('Kitumba kya Kalunga', '基通巴·基亚·卡伦加', 1715, '', CA, UN, DP, 'c. 1710s (both lists)', '约18世纪10年代（两名单）'),
      ('Kambamba ka Kinguri', '坎班巴·卡·金古里', 1725, '', CA, UN, DP, 'c. 1720s? (both lists)', '约18世纪20年代？（两名单）'),
      ('Kasanje ka Kiluanje', '卡桑杰·卡·基卢安热', 1735, '', CA, UN, DP, 'c. 1730s? (both lists)', '约18世纪30年代？（两名单）'),
      ('Lubame lwa Kipungo', '卢巴梅·卢瓦·基蓬戈', 1739, 1750, CA, CA, DP, 'c. 1739–1750s (both lists)', '约1739—18世纪50年代（两名单）'),
      ('Ngunza a Kambamba', '恩贡扎·阿·坎班巴', 1750, 1770, CA, YR, PB, '"Extremely powerful" (enwiki); both lists c. 1750–1770', '“极为强大”（英文维基）；两名单约1750—1770年'),
      ('Lukala lwa Njinje', '卢卡拉·卢瓦·恩金热', 1771, '', CA, UN, DP, 'Early 1770s? (both lists)', '18世纪70年代初？（两名单）'),
      ('Kalunga ka Luhame', '卡伦加·卡·卢哈梅', 1775, '', CA, UN, DP, 'Mid-1770s? (both lists)', '18世纪70年代中？（两名单）'),
      ('Kitumba kya Wanga', '基通巴·基亚·万加', 1778, 1782, CA, CA, DP, 'Late 1770s–early 1780s (both lists)', '18世纪70年代末—80年代初（两名单）'),
      ('Kisweya kya Kambamba', '基斯韦亚·基亚·坎班巴', 1784, '', CA, UN, DP, 'Mid-1780s? (both lists)', '18世纪80年代中？（两名单）'),
      ('Kitamba kya Shiba', '基坦巴·基亚·希巴', 1785, 1792, CA, YR, PB, 'Both lists c. 1785–1792', '两名单约1785—1792年'),
      ('Malenge a Ngonga', '马伦盖·阿·恩贡加', 1792, 1810, YR, CA, PB, 'Defeated by Félix Velazco Galiano, commander of Pungo Andongo (1805) (both lists)', '为蓬戈安东戈司令费利克斯·贝拉斯科·加利亚诺所败（1805年）（两名单）'),
      ('Kitumba kya Ngonga', '基通巴·基亚·恩贡加', 1810, 1820, CA, CA, PB, 'Both lists', '两名单'),
      ('Kasanje kya Kambolo', '卡桑杰·基亚·坎博洛', 1820, '', CA, UN, DP, 'c. 1820s (both lists)', '约19世纪20年代（两名单）'),
      ('Kihengo kya Kambolo', '基亨戈·基亚·坎博洛', 1830, '', CA, UN, DP, 'Early 1830s (enwiki; WorldStatesmen c. 1830)', '19世纪30年代初（英文维基；WorldStatesmen约1830年）'),
      ('Kamasa ka Kiwende', '卡马萨·卡·基文德', 1835, '', CA, UN, DP, 'Mid-1830s (both lists)', '19世纪30年代中（两名单）'),
      ('Mbumba a Kinguri', '姆本巴·阿·金古里', 1840, 1850, CA, YR, PB, 'First reign; expelled by the Portuguese expedition of 1850 (both lists; Kwanissa after Rodrigues Neves)', '首次在位；为1850年葡萄牙远征所逐（两名单；《宽尼萨》据罗德里格斯·内维斯）'),
      ('Mbumba a Kinguri', '姆本巴·阿·金古里', 1857, 1873, YR, YR, PB, 'Second reign, after the Portuguese-installed kinguri (both lists); his death began the civil war', '第二次在位，继葡立之金古里之后（两名单）；其卒引发内战'),
      ('Malenge a Kitumba', '马伦盖·阿·基通巴', 1873, 1873, YR, YR, PB, 'Killed in battle (both lists)', '战死（两名单）'),
      ('Kwango', '宽果', 1883, 1885, YR, YR, PB, 'Swore fealty to Luís I of Portugal (both lists)', '向葡萄牙国王路易一世宣誓效忠（两名单）'),
      ('Kasanje ka Kalanyi', '卡桑杰·卡·卡兰伊', 1888, 1888, YR, YR, PB, 'Had little authority; a stalemate followed until 1896 (both lists)', '权威甚微；其后僵局至1896年（两名单）'),
      ('Kinguri kya Kiluanje', '金古里·基亚·基卢安热', 1896, 1896, YR, YR, PB, 'Mushabata; expelled at once, another stalemate to 1911 (both lists)', '穆沙巴塔；旋即被逐，复陷僵局至1911年（两名单）'),
      ('Ngwangwa', '恩关瓜', 1911, 1912, YR, YR, PB, 'Defeated both factions; his failed revolt against the Portuguese ended the kingdom (both lists)', '击败两派；其抗葡起事失败，王国告终（两名单）')]
for en, zh, s, e, sp, ep, c, nen, nzh in KL:
    add(KSJ, en, zh, s, e, c, nen + ' (enwiki after Miller)', nzh + '（英文维基据米勒）', KG, sp=sp, ep=ep)

# --- Bailundo: enwiki (monarch list) against WorldStatesmen (inside the spans only; the vassal kings of 1776–1780 not entered)
BL = [('Katyavala I', '卡蒂亚瓦拉一世', 1700, 1720, CA, CA, DP, 'Founder of tradition; took Halavala (enwiki ~1700–1720; WorldStatesmen c. 1700)', '传说之开创者；据哈拉瓦拉（英文维基约1700—1720年；WorldStatesmen约1700年）'),
      ('Jahulu I', '贾胡卢一世', 1720, '', CA, UN, DP, 'Wars with Cilemo and Sambo (enwiki ~1720; WorldStatesmen Njahulu I c. 1720)', '攻奇莱莫与桑博（英文维基约1720年；WorldStatesmen恩贾胡卢一世约1720年）'),
      ('Samandalu', '萨曼达卢', 1771, 1774, YR, YR, PB, 'enwiki 1771–1774; WorldStatesmen Somandulo, undated', '英文维基1771—1774年；WorldStatesmen作索曼杜洛，无年代'),
      ('Chingui', '钦吉', 1774, 1776, YR, YR, CT, 'Led the coalition of 1774; captured by the Portuguese in the Lumbanganda mountains (1776) (enwiki; WorldStatesmen Cingi I 1774?–1776?)', '领导1774年之联盟；于伦班甘达山中为葡人所俘（1776年）（英文维基；WorldStatesmen钦吉一世1774?—1776?年）'),
      ('Ekuikui I', '埃奎奎一世', 1780, 1800, YR, YR, PB, 'Elanga Ngongo, son of the captive Chingui (enwiki 1780–1800; WorldStatesmen 1780?)', '埃兰加·恩贡戈，被俘之钦吉之子（英文维基1780—1800年；WorldStatesmen 1780?年）'),
      ('Numa I', '努马一世', 1800, 1800, YR, YR, DP, 'enwiki 1800; WorldStatesmen undated', '英文维基1800年；WorldStatesmen无年代'),
      ('Hundungulu I', '洪敦古卢一世', 1800, 1810, YR, YR, DP, 'enwiki 1800–1810; WorldStatesmen undated', '英文维基1800—1810年；WorldStatesmen无年代'),
      ('Cisende I', '奇森德一世', 1810, 1811, YR, YR, DP, 'Tchissende the Elder (enwiki 1810–1811; WorldStatesmen undated)', '老奇森德（英文维基1810—1811年；WorldStatesmen无年代）'),
      ('Jungulo', '容古洛', 1811, 1818, YR, YR, DP, 'enwiki 1811–1818; WorldStatesmen Njunjulu, undated', '英文维基1811—1818年；WorldStatesmen作恩准朱卢，无年代'),
      ('Gunji', '贡吉', 1818, 1818, YR, YR, DP, 'enwiki 1818; WorldStatesmen Ngungi, undated', '英文维基1818年；WorldStatesmen作恩贡吉，无年代'),
      ('Civukuvuku', '奇武库武库', 1818, 1818, YR, YR, DP, 'Tchivukuvuku Tchama Tchongonga (enwiki 1818; WorldStatesmen undated)', '奇武库武库·查马·冲贡加（英文维基1818年；WorldStatesmen无年代）'),
      ('Utondosi I', '乌通多西一世', 1818, 1832, YR, YR, PB, 'Both lists 1818–1832', '两名单1818—1832年'),
      ('Bonji', '邦吉', 1833, 1842, YR, YR, PB, 'Both lists 1833–1842 (WorldStatesmen Bungi)', '两名单1833—1842年（WorldStatesmen作邦吉）'),
      ('Bonge', '邦热', 1842, 1861, YR, YR, PB, 'Both lists 1842–1861 (Bongue, Mbonge)', '两名单1842—1861年（邦盖、姆邦热）'),
      ('Cisende II', '奇森德二世', 1861, 1869, YR, YR, PB, 'WorldStatesmen 1861–1869 (enwiki "1816–1869", a misprint)', 'WorldStatesmen 1861—1869年（英文维基“1816—1869年”，误植）'),
      ('Vasovava', '瓦索瓦瓦', 1869, 1872, YR, YR, PB, 'Both lists 1869–1872', '两名单1869—1872年'),
      ('Katyavala II', '卡蒂亚瓦拉二世', 1872, 1875, YR, YR, DP, 'enwiki 1872–1875; WorldStatesmen places a Katiavala II in 1893–1895 and has Ekongo-liohombo 1872–1876', '英文维基1872—1875年；WorldStatesmen将卡蒂亚瓦拉二世置于1893—1895年，并作埃孔戈-利奥洪博1872—1876年'),
      ('Ekongo-liohombo', '埃孔戈-利奥洪博', 1875, 1876, YR, YR, DP, 'enwiki 1875–1876; WorldStatesmen 1872–1876', '英文维基1875—1876年；WorldStatesmen 1872—1876年'),
      ('Ekuikui II', '埃奎奎二世', 1876, 1890, YR, YR, CT, 'Cikundiakundia Cipuka Kaliwa la Njila; the height of the kingdom (both lists 1876–1890; d. 1893 in WorldStatesmen)', '奇昆迪亚昆迪亚·奇普卡·卡利瓦·拉·恩吉拉；王国之鼎盛（两名单1876—1890年；WorldStatesmen称1893年卒）'),
      ('Numa II', '努马二世', 1890, 1892, YR, YR, PB, 'Killed by Captain Justino Teixeira da Silva (enwiki 1890–1892/1896; WorldStatesmen 1890–1892)', '为尤斯蒂诺·特谢拉·达席尔瓦上尉所杀（英文维基1890—1892/1896年；WorldStatesmen 1890—1892年）'),
      ('Moma', '莫马', 1895, 1896, YR, YR, DP, 'enwiki Morna 1895–1896; WorldStatesmen Moma 1895–1896', '英文维基作莫尔纳1895—1896年；WorldStatesmen作莫马1895—1896年'),
      ('Kangovi', '坎戈维', 1897, 1898, YR, YR, PB, 'Both lists 1897–1898', '两名单1897—1898年'),
      ('Hundungulu II', '洪敦古卢二世', 1898, 1900, YR, YR, PB, 'Both lists 1898–1900', '两名单1898—1900年'),
      ('Kalandula', '卡兰杜拉', 1900, 1902, YR, YR, CT, 'Crowned on 7 April 1902 (the war article; both lists 1900–1902); captured in the revolt of 1902', '1902年4月7日加冕（战争条目；两名单1900—1902年）；于1902年起事中被俘')]
for en, zh, s, e, sp, ep, c, nen, nzh in BL:
    add(BLD, en, zh, s, e, c, nen, nzh, SM, sp=sp, ep=ep)

# --- Viye: enwiki (monarch list) against WorldStatesmen (from 1795)
VL = [('Viye', '维耶', 1750, '', CA, UN, DP, 'Founder of tradition (enwiki c. 1700/50; investiture 1750 in the war article); not in WorldStatesmen', '传说之开创者（英文维基约1700/50年；战争条目为1750年即位）；WorldStatesmen未列'),
      ('Njilahulu', '恩吉拉胡卢', 1770, 1776, YR, YR, PB, 'Jahulu; overthrown by his brother Kangombe with Portuguese help (enwiki 1770–1774/8; Wheeler 1776); not in WorldStatesmen', '贾胡卢；为其弟坎贡贝借葡人之助推翻（英文维基1770—1774/8年；惠勒1776年）；WorldStatesmen未列'),
      ('Kawewe', '卡韦韦', 1795, 1797, YR, CA, PB, 'Son of Kangombe; killed in mass revolts (enwiki; WorldStatesmen 1795–1810)', '坎贡贝之子；死于大规模叛乱（英文维基；WorldStatesmen 1795—1810年）'),
      ('Moma', '莫马', 1797, 1813, CA, YR, PB, 'Basso-Baba, brother of Kawewe (enwiki c. 1797–1813; WorldStatesmen Moma Vasovãvã 1810–1833)', '巴索-巴巴，卡韦韦之弟（英文维基约1797—1813年；WorldStatesmen作莫马·瓦索瓦瓦1810—1833年）'),
      ('Vasovava', '瓦索瓦瓦', 1813, 1833, YR, YR, DP, 'enwiki 1813–1833 (WorldStatesmen joins him to Moma)', '英文维基1813—1833年（WorldStatesmen与莫马合为一人）'),
      ('Mbandua', '姆班杜瓦', 1833, 1839, YR, YR, PB, 'Both lists 1833–1839', '两名单1833—1839年'),
      ('Kakembembe', '卡肯本贝', 1839, 1841, YR, YR, PB, 'enwiki 1839–1841; WorldStatesmen Kakembembe Hundungulu 1839–1842', '英文维基1839—1841年；WorldStatesmen作卡肯本贝·洪敦古卢1839—1842年'),
      ('Hundungulu', '洪敦古卢', 1841, 1842, YR, YR, DP, 'enwiki 1841–1842 (WorldStatesmen joins him to Kakembembe)', '英文维基1841—1842年（WorldStatesmen与卡肯本贝合为一人）'),
      ('Lyambula', '利安布拉', 1842, 1847, YR, YR, PB, 'Both lists 1842–1847', '两名单1842—1847年'),
      ('Kayangula', '卡扬古拉', 1847, 1850, YR, YR, PB, 'Father-in-law of László Magyar (both lists 1847–1850)', '马扎尔·拉斯洛之岳父（两名单1847—1850年）'),
      ('Mukinda', '穆金达', 1850, 1857, YR, YR, PB, 'Regent in WorldStatesmen, king in enwiki (1850–1857)', 'WorldStatesmen作摄政，英文维基作国王（1850—1857年）'),
      ('Nguvenge', '恩古文热', 1857, 1859, YR, YR, PB, 'Both lists 1857–1859', '两名单1857—1859年'),
      ('Konya Cilemo', '孔亚·奇莱莫', 1860, 1883, YR, YR, PB, 'Both lists 1860–1883', '两名单1860—1883年'),
      ('Ciponge', '奇蓬热', 1883, 1886, YR, YR, PB, 'Njamba ya Mina I (both lists 1883–1886)', '恩詹巴·亚·米纳一世（两名单1883—1886年）'),
      ('Ciyoka', '奇约卡', 1886, 1888, YR, YR, PB, 'Both lists 1886–1888', '两名单1886—1888年'),
      ('Ndunduma', '恩敦杜马', 1888, 1890, YR, YR, CT, 'Cikunyu Ndunduma; captured on 4 December 1890 and exiled (both lists 1888–1890; the conquest article)', '奇昆尤·恩敦杜马；1890年12月4日被俘并流放（两名单1888—1890年；征服条目）')]
for en, zh, s, e, sp, ep, c, nen, nzh in VL:
    add(VYE, en, zh, s, e, c, nen, nzh, SM, sp=sp, ep=ep)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows (split at gaps, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
def spans_of(pid_):
    return [(int(s['start']), int(s['end']), s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
TRADR = ('Ancestor cults (zumbi) and the ilundu spirits; the nganga diviners', '祖先崇拜（祖姆比）与伊伦杜神灵；恩甘加占卜师')
AT = {
    NDG: [('language', 'lang.mbundu', 'predominant', 'Kimbundu (many also spoke Kikongo)', '金本杜语（多人兼通刚果语）', CT),
          ('religion', 'rel.african_traditional', 'official', *TRADR, PB),
          ('ethnic_group', 'eth.mbundu', 'ruling', 'The Mbundu (northern Mbundu) of the Ngola dynasty', '恩戈拉王朝之姆本杜人（北姆本杜）', CT)],
    MBD: [('language', 'lang.mbunda', 'predominant', 'Mbunda', '姆本达语', CT),
          ('religion', 'rel.mbunda_religion', 'official', 'Mbunda religion; Protestant missions from the 1880s', '姆本达宗教；19世纪80年代起有新教传教团', PB),
          ('ethnic_group', 'eth.mbunda', 'ruling', 'The Mbunda royal house', '姆本达王室', CT)],
    MTB: [('language', 'lang.mbundu', 'predominant', 'Kimbundu', '金本杜语', CT),
          ('religion', 'rel.african_traditional', 'official', 'Mbundu and Imbangala cults; the court Catholic from the 1650s (Capuchin mission)', '姆本杜与因班加拉之崇拜；17世纪50年代起宫廷奉天主教（嘉布遣会传教）', PB),
          ('ethnic_group', 'eth.mbundu', 'ruling', 'Matamba kings, then Njinga\'s Ndongo line and the Guterres', '马坦巴诸王，继为恩津加之恩东戈世系与古特雷斯家族', CT)],
    KSJ: [('language', 'lang.mbundu', 'predominant', 'Kimbundu of the Mbundu subjects; six languages in the 1650s', '姆本杜臣民之金本杜语；17世纪50年代有六种语言', PB),
          ('religion', 'rel.african_traditional', 'official', 'The Imbangala kilombo rites and the malunga relics of the kinguri', '因班加拉基隆博仪式与金古里之马伦加圣物', PB),
          ('ethnic_group', 'eth.imbangala', 'ruling', 'The three Imbangala founding clans that elected the kinguri', '推举金古里之三个因班加拉建国氏族', CT),
          ('ethnic_group', 'eth.mbundu', 'majority', 'The Mbundu of the upper Kwango', '宽果河上游之姆本杜人', PB)],
    BLD: [('language', 'lang.umbundu', 'predominant', 'Umbundu', '翁本杜语', CT),
          ('religion', 'rel.african_traditional', 'official', 'Royal ancestor cults (the skulls kept at the ombala); the ABCFM mission from 1881', '王室祖先崇拜（头骨存于王都）；1881年起有美部会传教团', PB),
          ('ethnic_group', 'eth.ovimbundu', 'ruling', 'The Mbalundu kings', '姆巴伦杜诸王', CT)],
    VYE: [('language', 'lang.umbundu', 'predominant', 'Umbundu', '翁本杜语', CT),
          ('religion', 'rel.african_traditional', 'official', 'Royal ancestors, the double royal burial and Imbangala rites', '王室祖先、王之双重葬礼与因班加拉仪式', PB),
          ('ethnic_group', 'eth.ovimbundu', 'ruling', 'Ovimbundu with Imbangala ancestry', '具因班加拉血统之奥文本杜人', CT)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
for pid_, nen, nzh in [(NDG, 'Ngola with the tendala, the ngolambole and the makota; sobas over the murinda', '恩戈拉与坦达拉、恩戈兰博莱及马科塔；索巴治穆林达'),
                       (MBD, 'Mwene of the royal house with autonomous chiefdoms', '王室之姆韦内与自治之酋邦'),
                       (MTB, 'Kings and queens of Ndongo and Matamba chosen by the royal council', '由王室议事会择立之恩东戈与马坦巴诸王与女王'),
                       (KSJ, 'Kinguri elected by the makota from three founding clans', '由马科塔自三个建国氏族推举之金古里'),
                       (BLD, 'Soma inene chosen by the elders from the royal descendants', '由长老自王室后裔中择立之索马伊内内'),
                       (VYE, 'Soma chosen by the mocotas and nobles among the late king\'s sons and brothers', '由莫科塔与贵族自先王诸子与兄弟中择立之索马')]:
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(NDG, 'capital', 'place.kabasa', 'seat', 1515, 1617, 'Kabasa (Caculo Cabaça) near N\'dalatando, up to 50,000 people in its district; sacked in 1617', '恩达拉坦多附近之卡巴萨（卡库洛·卡巴萨），其区人口多达五万；1617年被洗劫', cert=CT, sp=CA)
A(MBD, 'capital', 'place.lumbala_nguimbo', 'seat', 1870, 1917, 'Lumbala N\'guimbo, set as capital during the southward expansion (enwiki; the year is not known)', '伦巴拉恩吉姆博，南扩时定为都城（英文维基；年份不详）', cert=DP, sp=CA)
A(MTB, 'capital', 'place.matamba', 'seat', 1631, 1909, 'Santa Maria de Matamba, the real capital beside the symbolic Kindonga (enwiki); Kavanga in the 1640s', '圣母马坦巴为实际都城，金东加为象征之都（英文维基）；17世纪40年代在卡万加', cert=PB)
A(KSJ, 'capital', 'place.kasanje', 'seat', 1620, 1850, 'The kinguri\'s court on the upper Kwango', '宽果河上游之金古里王廷', cert=PB, sp=CA)
A(KSJ, 'capital', 'place.kasanje', 'seat', 1857, 1912, 'The kinguri\'s court on the upper Kwango', '宽果河上游之金古里王廷', cert=PB)
A(BLD, 'capital', 'place.bailundo', 'seat', 1700, 1776, 'Halavala, the ombala of Bailundo', '哈拉瓦拉，拜伦杜之王都', cert=CT, sp=CA)
A(BLD, 'capital', 'place.bailundo', 'seat', 1780, 1902, 'The ombala of Bailundo', '拜伦杜之王都', cert=CT)
A(VYE, 'capital', 'place.ecovongo', 'seat', 1750, 1776, 'Ecovongo ("call of the oxen")', '埃科冯戈（“牛之召唤”）', cert=PB, sp=CA)
A(VYE, 'capital', 'place.ecovongo', 'seat', 1795, 1890, 'Ecovongo, razed on 4 November 1890', '埃科冯戈，1890年11月4日被夷平', cert=CT, sp=CA)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (NDG, 'alternative', 'Angola', '安哥拉', 1515, 1626, 'The Portuguese name after the royal title ngola (enwiki)', '源自王号恩戈拉之葡语名称（英文维基）'),
        (NDG, 'alternative', 'Dongo', '东戈', 1515, 1626, 'enwiki', '英文维基'),
        (MTB, 'alternative', 'Ndongo and Matamba', '恩东戈与马坦巴', 1631, 1909, 'The joint kingdom\'s style from Njinga (enwiki)', '自恩津加起联合王国之称（英文维基）'),
        (MTB, 'alternative', 'Jinga', '金加', 1663, 1909, 'The Portuguese "Reino de Jinga" after Njinga (Campos)', '葡语“金加王国”，源自恩津加（坎波斯）'),
        (KSJ, 'alternative', 'Jaga Kingdom', '贾加王国', 1620, 1912, 'enwiki; after the Portuguese title of the kinguri', '英文维基；源自葡人对金古里之称'),
        (KSJ, 'alternative', 'Cassange', '卡桑热', 1620, 1912, 'The Portuguese spelling', '葡语拼法'),
        (MBD, 'alternative', 'Mbundaland', '姆本达兰', 1650, 1917, 'enwiki', '英文维基'),
        (MBD, 'alternative', 'Reino dos Bundas', '本达斯王国', 1650, 1917, 'The Portuguese name (enwiki)', '葡语名称（英文维基）'),
        (BLD, 'alternative', 'Mbalundu', '姆巴伦杜', 1700, 1902, 'enwiki; Umbundu Vusoma wa Mbalundu', '英文维基；翁本杜语作武索马·瓦·姆巴伦杜'),
        (BLD, 'alternative', 'Halavala', '哈拉瓦拉', 1700, 1776, 'Its first name (enwiki)', '其初名（英文维基）'),
        (VYE, 'alternative', 'Bié', '比耶', 1750, 1890, 'The Portuguese name (enwiki)', '葡语名称（英文维基）'),
        (VYE, 'alternative', 'Bihe', '比赫', 1750, 1890, 'enwiki', '英文维基')]:
    for a_, b_, _, _ in spans_of(pid_):
        if a_ <= e and s <= b_:
            d.add_name(pid_, typ, en, zh, start=max(s, a_), end=min(e, b_), source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    NDG: [(55, 1540, 'the highlands between the Lukala and the Kwanza with Kisama', '卢卡拉河与宽扎河间之高地连同基萨马', 0.5, 1540, 'Kabasa\'s district alone up to 50,000 (enwiki)', '仅卡巴萨一区多达五万（英文维基）'),
          (65, 1570, 'with the coastal provinces before the colony', '殖民地建立前连同沿海诸省', 0.6, 1570, *NF),
          (50, 1590, 'after the loss of the coastal sobas', '失沿海索巴之后', 0.5, 1590, *NF),
          (40, 1610, 'east of the Portuguese presidios', '葡萄牙要塞以东', 0.4, 1610, *NF)],
    MBD: [(60, 1780, 'Moxico and the upper Cuando', '莫希科与宽多河上游', 0.06, 1780, *NF),
          (90, 1890, 'from Mithimoyi to the Cuando and Cubango (enwiki)', '自米蒂莫伊至宽多与库邦戈（英文维基）', 0.1, 1890, *NF)],
    MTB: [(40, 1580, 'the Baixa de Cassange west of the Kwango', '宽果河以西之卡桑杰低地', 0.2, 1580, *NF),
          (80, 1650, 'Matamba with Njinga\'s Ndongo followers', '马坦巴连同恩津加之恩东戈追随者', 0.35, 1650, *NF),
          (70, 1672, 'after the civil war', '内战之后', 0.3, 1672, *NF),
          (75, 1720, 'Matamba and Ndongo under the Guterres', '古特雷斯家族治下之马坦巴与恩东戈', 0.4, 1720, *NF),
          (60, 1790, 'the divided kingdom', '分裂之王国', 0.3, 1790, *NF),
          (45, 1850, 'without the western provinces', '不含西部诸省', 0.25, 1850, *NF)],
    KSJ: [(30, 1640, 'the upper Kwango valley', '宽果河上游河谷', 0.15, 1640, *NF),
          (50, 1670, 'with Lubolo, Haku and Bembe', '连同卢博洛、哈库与本贝', 0.3, 1670, 'Cadornega: 300,000 (1680), perhaps exaggerated', '卡多内加：三十万（1680年），或有夸大'),
          (45, 1720, 'the kingdom after Katole', '卡托莱之后之王国', 0.25, 1720, *NF),
          (50, 1770, 'the slave-trade kingdom at its height', '奴隶贸易鼎盛之王国', 0.28, 1770, *NF),
          (40, 1820, 'the upper Kwango', '宽果河上游', 0.2, 1820, *NF),
          (35, 1865, 'after the campaigns of 1850–1862', '1850—1862年征讨之后', 0.15, 1865, *NF),
          (25, 1890, 'the divided clans', '分裂之诸氏族', 0.1, 1890, *NF)],
    BLD: [(15, 1750, 'Halavala and its neighbours', '哈拉瓦拉及其邻地', 0.1, 1750, *NF),
          (25, 1820, '82 chiefdoms and 2,056 villages (1799)', '酋邦82个与村落2056座（1799年）', 0.2, 1820, *NF),
          (30, 1885, 'with Esele and Bukusu subservient', '连同臣服之埃塞莱与布库苏', 0.25, 1885, *NF),
          (24, 1895, 'the kingdom under Portuguese pressure', '葡人进逼下之王国', 0.18, 1895, *NF)],
    VYE: [(12, 1765, 'Viye on the Kukema', '库克马河畔之维耶', 0.05, 1765, *NF),
          (20, 1820, 'with its tributaries', '连同其纳贡诸国', 0.07, 1820, *NF),
          (22, 1870, 'Viye in its caravan age', '商队时代之维耶', 0.08, 1870, 'about 80,000 in the 1840s (enwiki)', '19世纪40年代约八万（英文维基）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v, asrc=SRC[pid_]); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
ST_, EN_, PH_ = 'start', 'end', 'phase'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
CAx = dict(start_precision=CA, end_precision=CA)
ev('First Portuguese–Ndongo War', '第一次葡萄牙—恩东戈战争', 'evt.war', 1579, 1599, [(NDG, 'party', PH_), (POR, 'party', ''), (KON, 'party', '')],
   'After Ngola Kilombo kia Kasenda had the Portuguese traders at Kabasa massacred (1579), Kongo invaded and was beaten (1580), the Portuguese advanced up the Kwanza and founded Massangano (1582) and won over coastal sobas; their army sent against Kabasa was crushed at the Lukala (1590) by Ndongo and Matamba, and the border was formalised in 1599.',
   '恩戈拉·基隆博·基亚·卡森达于卡巴萨屠葡萄牙商人（1579年）后，刚果入侵而败（1580年），葡人溯宽扎河而上建马桑加诺（1582年）并争取沿海索巴；其攻卡巴萨之军于卢卡拉河为恩东戈与马坦巴所歼（1590年），1599年正式定界。', X2(SRC[NDG], MTW))
ev('Battle of the Lukala', '卢卡拉河之战', 'evt.battle', 1590, 1590, [(NDG, 'party', ''), (MTB, 'party', ''), (POR, 'party', '')],
   'A Portuguese army marching on Kabasa was routed on the Lukala by Ndongo and the army sent by Kambolo Matamba (1590); Ndongo then won back many sobas.',
   '进军卡巴萨之葡军于卢卡拉河为恩东戈与坎博洛·马坦巴所遣之军击溃（1590年）；恩东戈随即夺回众多索巴。', X2(SRC[NDG], MTW))
ev('Portuguese–Imbangala invasion of Ndongo', '葡萄牙与因班加拉入侵恩东戈', 'evt.invasion', 1617, 1621, [(NDG, 'affected', ''), (POR, 'party', '')],
   'Governor Luís Mendes de Vasconcelos, with the Imbangala bands of Kasanje, Kasa and others, invaded Ndongo, sacked Kabasa and drove Ngola Mbandi to the Kindonga islands (1617–1618); his son raided Matamba, and thousands were enslaved, until Njinga\'s treaty of 1621.',
   '总督路易斯·门德斯·德·瓦斯孔塞洛斯偕卡桑杰、卡萨等因班加拉战团入侵恩东戈，洗劫卡巴萨，逐恩戈拉·姆班迪至金东加诸岛（1617—1618年）；其子袭掠马坦巴，数千人被掳为奴，至1621年恩津加之条约止。', X2(SRC[NDG], MTW), start_precision=XA, end_precision=XA)
ev('Treaty of Luanda (1621)', '罗安达条约（1621年）', 'evt.treaty', 1621, 1621, [(NDG, 'party', ''), (POR, 'party', '')],
   'Njinga, sent to Luanda by her brother Ngola Mbandi, negotiated a peace: Portugal was to withdraw the fort of Ambaca, return the captive ijiko and expel the Imbangala, and the ngola to return to Kabasa as a vassal paying 100 slaves a year; it was never carried out.',
   '恩津加受其兄恩戈拉·姆班迪之遣赴罗安达议和：葡萄牙撤安巴卡堡、归还被俘之伊吉科并逐因班加拉人，恩戈拉则返卡巴萨为附庸，岁贡奴隶百人；条约从未履行。', X2(SRC[NDG], LOC))
ev('Portuguese installation of Hari a Kiluanje', '葡萄牙扶立哈里·阿·基卢安热', 'evt.succession', 1626, 1626, [(NDG, 'affected', EN_), (POR, 'party', '')],
   'Governor Fernão de Sousa\'s army drove Njinga from Kindonga (1626); he declared her deposed and had the sobas who supported Portugal elect Hari a Kiluanje, lord of Pungo a Ndongo, and after his death in the smallpox epidemic Ngola Hari (Filipe I), as vassal kings.',
   '总督费尔南·德·索萨之军逐恩津加出金东加（1626年）；其宣布废黜之，令亲葡索巴推举蓬戈·阿·恩东戈之主哈里·阿·基卢安热为附庸之王，其死于天花后继立恩戈拉·哈里（费利佩一世）。', X2(SRC[NDG], HZE), certainty=CT)
ev('Njinga\'s conquest of Matamba', '恩津加征服马坦巴', 'evt.invasion', 1631, 1631, [(MTB, 'affected', PH_)],
   'Driven from Kindonga for the second time (1628–1629), Njinga rebuilt her army with Imbangala allies, routed the army of Queen Mwongo Matamba, captured her and made Matamba her base and capital from at least 1631.',
   '恩津加第二次被逐出金东加（1628—1629年）后借因班加拉盟友重建军队，击溃姆翁戈·马坦巴女王之军并俘之，至迟自1631年以马坦巴为根据地与都城。', X2(MTSRC, BRT), certainty=CT, start_precision=CA, end_precision=CA)
ev('Founding of Kasanje', '卡桑杰建国', 'evt.independence', 1620, 1620, [(KSJ, 'party', ST_)],
   'The Imbangala band of Kasanje, which had fought for the Portuguese against Ndongo, deserted their ranks, ravaged Matamba and settled among the Mbundu on the upper Kwango, where its leader founded the kingdom (c. 1620).',
   '曾为葡人攻恩东戈之卡桑杰因班加拉战团叛离葡军，蹂躏马坦巴后定居宽果河上游之姆本杜人中，其首领于此建国（约1620年）。', KJSRC, **CAx)
ev('Dutch occupation of Luanda', '荷兰占领罗安达', 'evt.invasion', 1641, 1648, [(POR, 'affected', ''), (NLD, 'party', ''), (MTB, 'party', ''), (KON, 'party', '')],
   'The Dutch West India Company\'s fleet under Cornelis Jol took Luanda (26 August 1641); the Portuguese fell back to Massangano, Njinga and Kongo allied with the Dutch, and Salvador Correia de Sá\'s fleet from Brazil retook Luanda (August 1648).',
   '荷兰西印度公司舰队在科内利斯·约尔率领下攻取罗安达（1641年8月26日）；葡人退守马桑加诺，恩津加与刚果联合荷兰人，萨尔瓦多·科雷亚·德·萨自巴西率舰队收复罗安达（1648年8月）。', X2(PAW, MTSRC), certainty=CT)
ev('Battle of Kombi', '孔比之战', 'evt.battle', 1647, 1647, [(MTB, 'party', ''), (POR, 'party', ''), (NLD, 'party', ''), (KON, 'party', '')],
   'Njinga\'s army with a Kongo force and 400–500 Dutch soldiers surprised and routed the Portuguese captain-major Gaspar Borges Madureira\'s army north of Massangano (1647); he was killed and almost all the sobas loyal to Portugal defected.',
   '恩津加之军偕刚果军与四五百荷兰士兵于马桑加诺以北突袭并击溃葡萄牙总长官加斯帕尔·博尔热斯·马杜雷拉之军（1647年）；其战死，忠于葡萄牙之索巴几乎尽数倒戈。', X2(MTSRC, PAW), wikidata='Q4871476')
ev('Peace of 1656 between Njinga and Portugal', '恩津加与葡萄牙之1656年和约', 'evt.treaty', 1656, 1657, [(MTB, 'party', ''), (POR, 'party', '')],
   'Njinga made peace with Portugal (treaty of 1656, signed 1657): the boundary between Matamba and the colony was fixed, her sister Barbara was released, Capuchin missionaries entered Matamba, and Portugal recognised her as queen of Ndongo and Matamba.',
   '恩津加与葡萄牙议和（1656年和约，1657年签署）：定马坦巴与殖民地之界，其妹芭芭拉获释，嘉布遣会传教士入马坦巴，葡萄牙承认其为恩东戈与马坦巴之女王。', X2(MTSRC, BRT), certainty=CT)
ev('Matamba succession war', '马坦巴继承之战', 'evt.civil_war', 1666, 1671, [(MTB, 'affected', '')],
   'After Queen Barbara\'s death (1666) the Imbangala general Njinga a Mona seized power; the royal council elected João Guterres Ngola Kanini (1669), Njinga a Mona returned (1670), and João\'s sons defeated him, the council installing Francisco I (1671).',
   '芭芭拉女王卒（1666年）后因班加拉将领恩津加·阿·莫纳夺权；王室议事会推举若昂·古特雷斯·恩戈拉·卡尼尼（1669年），恩津加·阿·莫纳复归（1670年），若昂诸子败之，议事会拥立弗朗西斯科一世（1671年）。', X2(MTSRC, CMP))
ev('Battle of Katole', '卡托莱之战', 'evt.battle', 1681, 1681, [(MTB, 'party', PH_), (POR, 'party', ''), (KSJ, 'party', '')],
   'After Francisco I invaded Kasanje to place his own candidate and robbed the Portuguese agents, Luís Lopes de Sequeira\'s army invaded Matamba; Francisco attacked at dawn at Katole (4 September 1681) and was killed, but the Portuguese, with heavy losses, withdrew to Ambaca and Massangano.',
   '弗朗西斯科一世入侵卡桑杰欲立其候选人并劫掠葡萄牙代理人后，路易斯·洛佩斯·德·塞凯拉之军入侵马坦巴；弗朗西斯科于卡托莱拂晓进攻（1681年9月4日）而战死，然葡军损失惨重，退往安巴卡与马桑加诺。', X2(MTSRC, CMP), wikidata='Q4871401', certainty=CT)
ev('Treaty of 1683 between Matamba and Portugal', '马坦巴与葡萄牙之1683年条约', 'evt.treaty', 1683, 1683, [(MTB, 'party', ''), (POR, 'party', ''), (KSJ, 'affected', '')],
   'Queen Verónica I\'s embassy signed a treaty at Luanda (7 September 1683): nominal vassalage, the Katole prisoners returned, missionaries and Portuguese agents admitted, Kasanje\'s independence acknowledged and 200 slaves paid over four years.',
   '韦罗妮卡一世女王之使团于罗安达签约（1683年9月7日）：名义附庸，归还卡托莱战俘，接纳传教士与葡萄牙代理人，承认卡桑杰之独立，并于四年内付奴隶二百人。', X2(MTSRC, LOC, HZE), certainty=CT)
ev('Portuguese invasion of Matamba (1744)', '葡萄牙入侵马坦巴（1744年）', 'evt.invasion', 1744, 1744, [(MTB, 'affected', ''), (POR, 'party', '')],
   'One of Portugal\'s largest operations of the 18th century: Matamba\'s army inflicted a serious defeat, but a remnant reached the capital, and Ana II signed a treaty of vassalage renewing the terms of 1683, which had "little effect on the real sovereignty" of Matamba.',
   '葡萄牙18世纪最大规模之军事行动之一：马坦巴军予以重创，然残部抵达都城，安娜二世签订附庸条约，重申1683年之条款，对马坦巴“实际主权影响甚微”。', X2(MTSRC, BRT))
ev('Division of Matamba', '马坦巴之分裂', 'evt.civil_war', 1767, 1810, [(MTB, 'affected', PH_)],
   'Kaluete ka Mbandi killed his aunt Ana III and reigned as Francisco II (1767); her daughters Kamana and Murili held the Kindonga islands, where Kamana set up a rival kingdom; Kamana\'s son Ndala ended the division and was crowned at Matamba (c. 1810).',
   '卡卢埃特·卡·姆班迪杀其姑安娜三世而以弗朗西斯科二世之号在位（1767年）；其女卡马纳与穆里利据金东加诸岛，卡马纳于此立对立王国；卡马纳之子恩达拉结束分裂，于马坦巴加冕（约1810年）。', X2(MTSRC, CMP), end_precision=CA)
ev('Portuguese expedition to Matamba (1909)', '葡萄牙远征马坦巴（1909年）', 'evt.invasion', 1909, 1909, [(MTB, 'affected', EN_), (POR, 'party', '')],
   'After wars against Portuguese expansion in the 1890s, Matamba (Jinga) became the focus of a Portuguese expedition in 1909 and was integrated into the colony of Angola.',
   '19世纪90年代抗葡扩张之战后，马坦巴（金加）于1909年成为葡萄牙远征之目标，并入安哥拉殖民地。', X2(BRT, MTSRC))
ev('Portuguese invasion of Kasanje (1850)', '葡萄牙入侵卡桑杰（1850年）', 'evt.invasion', 1850, 1850, [(KSJ, 'affected', EN_), (POR, 'party', '')],
   'After Captain Simão da Cruz was killed at the Cafuxe fair, Major Francisco de Salles Ferreira invaded the Jaga\'s country (1850); Mbumba a Kinguri fled with the relics and the Portuguese installed the baptised Kalunga ka Kisanga, who was not elected by the makota and was assassinated by Mbumba\'s loyalists before the year was out.',
   '西芒·达克鲁斯上尉于卡富谢集市被杀后，弗朗西斯科·德·萨莱斯·费雷拉少校入侵贾加之地（1850年）；姆本巴·阿·金古里携圣物出逃，葡人立受洗之卡伦加·卡·基桑加，其未经马科塔推举，当年即为姆本巴之拥护者所刺。', KJSRC, certainty=CT)
ev('Return of Mbumba a Kinguri', '姆本巴·阿·金古里归来', 'evt.restoration', 1857, 1857, [(KSJ, 'party', ST_)],
   'Mbumba a Kinguri, expelled by the Portuguese in 1850, returned to the throne of Kasanje (1857), probably arranging Kamweje ka Kalunga\'s death, and reigned until 1873 while the Portuguese campaigns against Kasanje came to an end (1862).',
   '1850年为葡人所逐之姆本巴·阿·金古里重登卡桑杰王位（1857年），或系其安排卡姆韦热·卡·卡伦加之死，在位至1873年，其间葡人对卡桑杰之征讨告终（1862年）。', KJSRC)
ev('Kasanje civil war', '卡桑杰内战', 'evt.civil_war', 1873, 1883, [(KSJ, 'affected', PH_)],
   'After Mbumba a Kinguri\'s death the electoral clans of Kasanje fought for the kingship (1873–1883); Malenge a Kitumba was killed in battle, and Kwango emerged and swore fealty to the king of Portugal.',
   '姆本巴·阿·金古里卒后卡桑杰诸选举氏族争夺王位（1873—1883年）；马伦盖·阿·基通巴战死，宽果胜出并向葡萄牙国王宣誓效忠。', KJSRC)
ev('Ngwangwa\'s revolt', '恩关瓜起事', 'evt.revolt', 1912, 1912, [(KSJ, 'party', EN_), (P_REP := 'P01059', 'party', '')],
   'Ngwangwa, who had defeated both warring factions of Kasanje (1911), led a revolt against the Portuguese (1912); its failure ended the kingdom.',
   '击败卡桑杰交战两派（1911年）之恩关瓜率众抗葡（1912年）；起事失败，王国告终。', KJSRC)
ev('First Portuguese–Ovimbundu War', '第一次葡萄牙—奥文本杜战争', 'evt.war', 1774, 1778, [(BLD, 'party', EN_), (VYE, 'party', EN_), (POR, 'party', '')],
   'After the Galangue war (1768–1769), Bailundo, Cingolo and Viye allied (1774) against the Portuguese advance from Caconda; António de Lencastre\'s army attacked Viye\'s villages (1774–1775), defeated Bailundo and captured King Chingui in the Lumbanganda mountains (1776), and set up Chingui II and Kangombe as vassal kings (1776–1778).',
   '加兰盖之战（1768—1769年）后，拜伦杜、钦戈洛与维耶结盟（1774年）抵御自卡孔达推进之葡人；安东尼奥·德·兰卡斯特之军袭击维耶村落（1774—1775年），败拜伦杜并于伦班甘达山中俘钦吉国王（1776年），立钦吉二世与坎贡贝为附庸之王（1776—1778年）。',
   X2(BLSRC, VYSRC), wikidata='Q65165803', start_precision=XA, end_precision=XA)
ev('Accession of Ekuikui I', '埃奎奎一世即位', 'evt.restoration', 1780, 1780, [(BLD, 'party', ST_)],
   'Kapangano, whom the Portuguese had tried to install in Bailundo (1778), was overthrown, and Ekuikui I (Elanga Ngongo), son of the captive King Chingui, took the throne (1780).',
   '葡人欲立于拜伦杜之卡潘加诺（1778年）被推翻，被俘之钦吉国王之子埃奎奎一世（埃兰加·恩贡戈）即位（1780年）。', BLSRC)
ev('Succession war in Viye (1848)', '维耶继承之战（1848年）', 'evt.succession', 1848, 1848, [(VYE, 'affected', PH_)],
   'A war of succession broke out in Viye (1848), the year the Hungarian László Magyar arrived and married Princess Omoro, daughter of King Kayangula.',
   '维耶爆发继承之战（1848年），是年匈牙利人马扎尔·拉斯洛抵达并娶卡扬古拉国王之女奥莫罗公主。', VYSRC)
ev('Portuguese conquest of Viye', '葡萄牙征服维耶', 'evt.invasion', 1890, 1890, [(VYE, 'affected', EN_), (POR, 'party', ''), (BLD, 'party', '')],
   'After King Ndunduma ordered Paiva Couceiro\'s soldiers out and Silva Porto killed himself (March 1890), Artur de Paiva\'s column of 591 men, with Bailundo\'s help, razed Ecovongo (4 November) and captured Ndunduma (4 December 1890); Fort Silva Porto was built and the sub-chiefs elected a king under Portuguese rule.',
   '恩敦杜马国王令派瓦·库塞罗之兵离境、席尔瓦·波尔图自尽（1890年3月）后，阿图尔·德·派瓦率591人之军在拜伦杜协助下夷平埃科冯戈（11月4日）并俘恩敦杜马（1890年12月4日）；建席尔瓦·波尔图堡，诸副酋长于葡萄牙统治下另立国王。', X2(VYSRC, EHR), wikidata='Q135276043', certainty=CT)
ev('Bailundo revolt', '拜伦杜起事', 'evt.revolt', 1902, 1904, [(BLD, 'party', EN_), (POR, 'party', '')],
   'King Kalandula\'s councillor Mutu ya Kevela, summoned over a trader\'s debt, refused to recognise the capitão-mor and raised Bailundo, Viye, Huambo, Civula and others (April 1902); the Portuguese under Cabral Moncada killed him (4 August 1902), captured Kalandula and finished the campaign by 1904.',
   '卡兰杜拉国王之谋臣穆图·亚·凯韦拉因商人债务被传唤，拒认总长官权威，发动拜伦杜、维耶、万布、奇武拉等起事（1902年4月）；葡人在卡布拉尔·蒙卡达率领下杀之（1902年8月4日），俘卡兰杜拉，至1904年结束战事。', X2(BLSRC, EHR), wikidata='Q4314901', certainty=CT)
ev('Mbunda–Luvale war', '姆本达—卢瓦莱之战', 'evt.war', 1890, 1890, [(MBD, 'party', '')],
   'Mwene Mbandu I Lyondthzi Kapova led the Mbunda against the Luvale, who sought Mbunda slaves; the Luvale leader Masambo was killed and his people driven out (c. 1890).',
   '姆韦内姆班杜一世·廖恩齐·卡波瓦率姆本达人抗击欲掠姆本达人为奴之卢瓦莱人；卢瓦莱首领马桑博被杀，其众被逐（约1890年）。', SRC[MBD], certainty=DP, **CAx)
ev('Kolongongo War', '科隆贡戈战争', 'evt.war', 1914, 1917, [(MBD, 'party', EN_), (P_REP, 'party', '')],
   'Portugal made war on the Mbunda kingdom (1914), captured Mwene Mbandu I Lyondthzi Kapova and, against Mbandu II Kathzungo Shanda\'s resistance, completed the conquest of Mbundaland (1917); many Mbunda fled to Barotseland.',
   '葡萄牙攻姆本达王国（1914年），俘姆韦内姆班杜一世·廖恩齐·卡波瓦，克服姆班杜二世·卡琼戈·尚达之抵抗，完成对姆本达兰之征服（1917年）；众多姆本达人逃往巴罗策兰。', SRC[MBD], wikidata='Q110722623', certainty=DP)

# ------------------------------------------------------------------ 8. records (exclusions.csv): C009, C017 (the others), C018, Pungo a Ndongo
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S337)', reason_zh=rzh + '（S337）'))
X('Ndongo of the Portuguese-installed ngolas at Pungo a Ndongo (1626–1671)', '蓬戈·阿·恩东戈之葡立恩戈拉治下之恩东戈（1626—1671年）', 1626, 1671, YR, YR, 'i5_v1', NDG, X2(W, NDW, WSA, CMP),
  'Recorded with Ndongo (S337 D2 a). Hari a Kiluanje and Ngola Hari (Filipe I) were elected at the governor\'s order by the sobas loyal to Portugal and '
  'served it: Filipe\'s troops were the core of the Portuguese army in the Dembos and at Massangano (1647). His son, slighted by the treaty of 1656 '
  'that recognised Njinga as queen of Ndongo and Matamba, revolted in 1670 and Pungo a Ndongo fell after a siege in 1671 (a revolt of about a year, '
  'I3). Under D2 b Ndongo would end in 1629 instead',
  '与恩东戈同录（S337 D2 a）。哈里·阿·基卢安热与恩戈拉·哈里（费利佩一世）系奉总督之命由亲葡索巴推举并为葡萄牙效力：费利佩之军为葡军在登博斯与马桑加诺（1647年）之主力。其子因1656年承认恩津加为恩东戈与马坦巴'
  '女王之条约而感受辱，于1670年起事，蓬戈·阿·恩东戈经围困于1671年陷落（约一年之叛乱，I3）。依D2 b则恩东戈止于1629年')
X('Kasanze Kingdom (c. 1548–1648)', '卡桑泽王国（约1548—1648年）', 1548, 1648, CA, YR, 'i4', NDG, X2(W, OVW, HZE),
  'Tested (S335 C009; S337 D7 a). The kingdom of the ManiKasanze on the Bengo, recorded in 1548 as a Kongo client, autonomous by 1600, which beat '
  'Castanho Veles (1576) and resisted Portugal until Correia de Sousa captured and executed its king (1622); the panji a ndona revived it (1641) '
  'until Salvador de Sá\'s forces destroyed it (1648–1649). No two successive rulers are named in a record of their time in the sources read (the '
  'ManiKasanze and the panji a ndona are titles; WorldStatesmen\'s "Kasanzi" list is the Kasanje kingdom of the upper Kwango). Under D7 b it would '
  'be added for c. 1548–1622 and 1641–1648 without rulers',
  '已检验（S335 C009；S337 D7 a）。本戈河畔马尼卡桑泽之王国，1548年作为刚果之附庸见于记载，1600年已自主，击败卡斯塔尼奥·韦莱斯（1576年）并抗葡至科雷亚·德·索萨俘杀其王（1622年）；潘吉·阿·恩多纳复兴之'
  '（1641年），至萨尔瓦多·德·萨之军灭之（1648—1649年）。所读资料未见两位相继之君见于其当时记载（马尼卡桑泽与潘吉·阿·恩多纳为称号；WorldStatesmen之“卡桑齐”名单实为宽果河上游之卡桑杰王国）。依D7 b'
  '则增补约1548—1622年与1641—1648年而不录统治者')
X('Kingdom of Libolo (16th century)', '利博洛王国（16世纪）', 1500, 1600, CE, CE, 'i4', NDG, X2(W, OVW),
  'Tested (S335 C009; S337 D7 a). The Mbundu kingdom of the hango south of the Kwanza, which appointed regional governors with insignia and briefly '
  'expanded north of the river; Ndongo confined it to the south bank by the mid-16th century, and by the 17th it was "no longer a functioning ethnic or '
  'political entity" (the Portuguese campaigns of 1677–1678 and 1687 were against its region). No hango is named in a record of his time',
  '已检验（S335 C009；S337 D7 a）。宽扎河以南汉戈之姆本杜王国，委任佩徽之地方总督，一度扩至河北；16世纪中叶为恩东戈压回南岸，至17世纪已“不再为运作之族群或政治实体”（1677—1678年与1687年之葡萄牙征讨'
  '系针对其地域）。无汉戈之名见于其当时记载')
X('Kingdom of Benguela (16th century – c. 1617)', '本格拉王国（16世纪—约1617年）', 1546, 1617, YR, CA, 'i4', '', X2(W, OVW),
  'Tested (S335 C009; S337 D7 a). The earliest highland kingdom in the records, known for its copper (a Portuguese mission in 1546), whose king Ndongo '
  'killed in 1563, partitioning it between two sons, before it recovered; c. 1600 its ruler Hombi a Njimbe (Battel\'s "Hombiangymbe") was said to '
  'rule over 100 chiefs; the Imbangala wiped it out before Cerveira Pereira arrived (1617). Only Hombi a Njimbe is named in a record of his time (I4)',
  '已检验（S335 C009；S337 D7 a）。见于记载之最早高原王国，以铜闻名（1546年葡萄牙使团），1563年其王为恩东戈所杀，国分予二子，后复统一；约1600年其君洪比·阿·恩金贝（巴特尔之“洪比安金贝”）据称统辖百名'
  '酋长；切尔韦拉·佩雷拉抵达（1617年）前已为因班加拉人所灭。仅洪比·阿·恩金贝见于其当时记载（I4）')
X('Kisama (Quiçama) chiefs (16th–17th century)', '基萨马（基萨马）诸酋长（16—17世纪）', 1580, 1700, CA, CE, 'i4', NDG, X2(W, OVW, NDW),
  'Tested (S335 C009; S337 D7 a). The lords of Kisama south of the lower Kwanza, contested between Ndongo and Portugal; Kafuxi ka Mbari, its recognised '
  'defender, defeated Francisco de Almeida\'s campaign (1594), and Filipe I\'s troops were later beaten there. The sources read show several '
  'independent lords, not one kingdom, and no succession of rulers in records (I4)',
  '已检验（S335 C009；S337 D7 a）。宽扎河下游以南基萨马之领主，为恩东戈与葡萄牙所争；其公认之守护者卡富希·卡·姆巴里击败弗朗西斯科·德·阿尔梅达之征讨（1594年），后费利佩一世之军亦败于此。所读资料'
  '显示为数位自主领主而非一王国，且无统治者相继之记载（I4）')
X('Other Ovimbundu kingdoms (Wambu, Ciyaka, Ngalangi, Ndulu, Sambu, Kalukembe, Cingolo, Kakonda, Civula, Citata, Ekekete, Kalembe, Gumba; c. 1700–1904)',
  '其他奥文本杜王国（万布、奇亚卡、恩加兰吉、恩杜卢、桑布、卡卢肯贝、钦戈洛、卡孔达、奇武拉、奇塔塔、埃凯凯特、卡伦贝、贡巴；约1700—1904年）', 1700, 1904, CA, YR, 'i4', BLD, X2(W, OVW, WSA, EHR),
  'Tested (S335 C017; S337 D6 a). Some 22 Ovimbundu kingdoms held the highlands in 1902, Bailundo, Viye and Wambu the strongest. Bailundo and Viye pass '
  'and are added. For the others the lists are oral, collected by Childs (1964) and in WorldStatesmen with question-marked dates mostly from c. 1800, '
  'and the sources read name no two successive kings in a record of their time: Cingolo fought beside Bailundo (1774–1776) and Galangue\'s king '
  'Caconda in 1768–1769, Wambu was "extinguished" in 1902 after joining the revolt. Wambu (Kahala I c. 1800 … Livonge 1894–1902) is the strongest '
  'candidate if records of its 19th-century kings are found (Magyar, the missionaries)',
  '已检验（S335 C017；S337 D6 a）。1902年约有22个奥文本杜王国据高原，拜伦杜、维耶与万布最强。拜伦杜与维耶通过并增补。其余诸国之名单为口传，由蔡尔兹（1964年）与WorldStatesmen辑录，年代多自约1800年起且'
  '带问号，所读资料未见两位相继之王见于其当时记载：钦戈洛曾与拜伦杜并肩作战（1774—1776年），加兰盖之王卡孔达见于1768—1769年，万布参与起事后于1902年“覆灭”。若发现其19世纪诸王之记载（马扎尔、传教士），'
  '则以万布（卡哈拉一世约1800年……利翁热1894—1902年）最有可能')
X('Kingdom of Humbe and the Nyaneka kingdoms of Mulondo and Camba (c. 1700–1915)', '洪贝王国与尼亚内卡之穆隆多及坎巴诸王国（约1700—1915年）', 1700, 1915, CA, YR, 'i4', '', X2(W, OVW),
  'Tested (S335 C018; S337 D7 a). The pastoral Nyaneka-Humbe kingdoms of the upper Cunene, founded by Ovimbundu, raiding the highlands for slaves '
  'sold at Benguela. Chief Chingue of Humbe asked for a Portuguese fort (1859) to keep him in power; his nephew killed him and the Portuguese '
  'expelled the nephew and had Onkole acclaimed (R3 a: Portugal installed the ruler); the fort was abandoned and refounded (1880), and Humbe fought '
  'Portugal in 1885–1888, 1891 and 1897–1898 until its reoccupation (1915). Before 1859 no Humbe king is named in a record of his time in the sources '
  'read, and Mulondo and Camba have none (I4)',
  '已检验（S335 C018；S337 D7 a）。库内内河上游由奥文本杜人所建之尼亚内卡-洪贝游牧王国，袭掠高原掠奴售于本格拉。洪贝酋长钦盖请葡人筑堡（1859年）以保其位；其侄杀之，葡人逐其侄并拥立翁科莱（R3 a：葡萄牙'
  '所立）；堡废后重建（1880年），洪贝于1885—1888年、1891年与1897—1898年与葡交战，至被重新占领（1915年）。所读资料中1859年前无洪贝之王见于其当时记载，穆隆多与坎巴则全无（I4）')

# ------------------------------------------------------------------ 9. administrations (W10): Portuguese Angola, Dutch Loango-Angola
AD = []
AD.append(d.add_administration(name_en='Portuguese Angola (1575–1975)', name_zh='葡属安哥拉（1575—1975年）', type='colony', start=1575, end=1975, start_precision=XA, end_precision=XA,
    admin_polity_ids=X2(POR, 'P01059'), native_polity_id='', present_day_codes='AGO', wikidata='Q2826232', certainty=CT, source=X2(W, PAW, HZE),
    note_en='W10 (S337; S335): the colony from Paulo Dias de Novais\'s landing at Luanda (1575; the city founded 1576) as lord-proprietor of the "Kingdom of '
            'Angola", a royal colony from 1589, held at Massangano during the Dutch occupation of Luanda (1641–1648); the separate Kingdom of Benguela '
            '(1617) merged into it in 1869; its governors ruled through presidios, capitães-mores and autos de vassalagem over the sobas, which R3 a '
            'reads as tribute until Portugal installed rulers or posted obeyed officials (Ndongo 1626, Kasanje 1850, Bailundo and Viye 1776, Viye 1890, '
            'Bailundo 1902, Matamba 1909, Kasanje 1912, Mbundaland 1917); an overseas province from 1951, until independence (11 November 1975).',
    note_zh='W10（S337；S335）：自保罗·迪亚斯·德·诺瓦伊斯作为“安哥拉王国”之领主登陆罗安达（1575年；城建于1576年）起之殖民地，1589年起为王室殖民地，荷兰占领罗安达期间（1641—1648年）据守马桑加诺；'
            '独立之本格拉王国（1617年）于1869年并入；其总督经要塞、总长官与对索巴之附庸文书统治，R3 a将其视为纳贡，直至葡萄牙立君或派驻受命之官员（恩东戈1626年、卡桑杰1850年、拜伦杜与维耶1776年、'
            '维耶1890年、拜伦杜1902年、马坦巴1909年、卡桑杰1912年、姆本达兰1917年）；1951年起为海外省，至独立（1975年11月11日）。'))
AD.append(d.add_administration(name_en='Dutch Loango-Angola (1641–1648)', name_zh='荷属罗安果-安哥拉（1641—1648年）', type='military_occupation', start=1641, end=1648, start_precision=XA, end_precision=XA,
    admin_polity_ids=NLD, native_polity_id='', present_day_codes='AGO', wikidata='Q2442581', certainty=CT, source=X2(W, PAW),
    note_en='W10 (S337): the Dutch West India Company\'s government at Luanda after Cornelis Jol took the city (26 August 1641), allied with Kongo, Soyo and '
            'Njinga, which left the Portuguese the interior presidios by the agreement of 1643; Salvador Correia de Sá\'s fleet from Brazil retook Luanda '
            '(21–24 August 1648).',
    note_zh='W10（S337）：科内利斯·约尔攻取罗安达（1641年8月26日）后荷兰西印度公司于该城之政府，与刚果、索约及恩津加结盟，依1643年之协议将内地要塞留予葡人；萨尔瓦多·科雷亚·德·萨自巴西率舰队收复罗安达'
            '（1648年8月21—24日）。'))

# ------------------------------------------------------------------ 10. flags (§7c): none attested

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TRAD = L('oral tradition only.', '仅有口述传说。')
SLAVE = g('D', 'Slave raiding and sale to the Atlantic trade.', '掠奴并售予大西洋奴隶贸易。')
SLAVC = g('C', 'Slavery regulated; serfs (ijiko) tied to land.', '奴隶制受规管；伊吉科农奴附着于土地。')
IRONW = g('C', 'Ironworking, salt and raffia cloth.', '冶铁、制盐与酒椰布。')
ANCES = g('C', 'Ancestor and spirit cults; diviners.', '祖先与神灵崇拜；占卜师。')
COUNCIL = g('C', 'King with council and tributary chiefs.', '国王与议事会及纳贡酋长。')
CARAV = g('B', 'Caravan trade in slaves, wax, ivory and rubber.', '奴隶、蜂蜡、象牙与橡胶之商队贸易。')
GUNS = g('C', 'Firearms bought through the caravan trade.', '经商队贸易购入火器。')
RT = {
  NDG: [CC(g('C', 'Farming, salt and cloth; tribute in kind.', '农耕、盐与布；实物贡赋。'), g('C', 'Wars with Libolo and Benguela.', '与利博洛及本格拉交战。'), ANCES, IRONW, COUNCIL, SLAVC),
        CC(g('B', 'Kabasa a town of tens of thousands; slave trade begins.', '卡巴萨为数万人之城；奴隶贸易兴起。'), g('B', 'Hired Portuguese soldiers; beat Benguela (1563).', '雇用葡萄牙士兵；败本格拉（1563年）。'), ANCES, IRONW,
           g('B', 'Tendala, makota and great officers at Kabasa.', '卡巴萨之坦达拉、马科塔与大员。'), SLAVC),
        CC(g('C', 'War economy; coastal sobas lost.', '战时经济；失沿海索巴。'), g('A', 'Twenty-year war; routed the Portuguese at the Lukala.', '二十年战争；于卢卡拉河击溃葡军。'), ANCES,
           g('B', 'Musketeers, field forts and war canoes.', '火枪手、野战工事与战船。'), COUNCIL, SLAVE),
        CC(g('D', 'Kabasa sacked; thousands enslaved.', '卡巴萨被洗劫；数千人被掳为奴。'), g('C', 'Defeated by the Portuguese and Imbangala.', '为葡人与因班加拉人所败。'), ANCES, IRONW,
           g('D', 'King fled to Kindonga; succession disputed.', '国王逃往金东加；继承有争。'), SLAVE)],
  MBD: [CC(g('C', 'Iron, copper, hunting and fishing.', '铁、铜、狩猎与捕鱼。'), TRAD, TRAD, IRONW, TRAD, ORDY),
        CC(g('C', 'Wax, ivory and rubber traded for guns and cloth.', '以蜂蜡、象牙与橡胶换取枪械与布匹。'), g('C', 'Beat the Luvale; fell to Portugal.', '败卢瓦莱人；为葡萄牙所灭。'), L('missions from the 1880s.', '19世纪80年代起有传教团。'), IRONW,
           g('C', 'Mwene with autonomous chiefdoms.', '姆韦内与自治之酋邦。'), ORDY)],
  MTB: [CC(g('C', 'Farming and cloth; tribute to Kongo.', '农耕与布；向刚果纳贡。'), g('B', 'Routed the Portuguese at the Lukala (1590).', '于卢卡拉河击溃葡人（1590年）。'), ANCES, IRONW, COUNCIL, ORDY),
        CC(g('B', 'Slave trade with the Dutch and Portuguese.', '与荷兰人及葡萄牙人之奴隶贸易。'), g('A', 'Njinga\'s wars; victory at Kombi (1647).', '恩津加之战；孔比大捷（1647年）。'),
           g('B', 'Capuchin mission; Njinga\'s legend.', '嘉布遣会传教；恩津加之传奇。'), IRONW, g('B', 'Queen ruling two kingdoms with Imbangala army.', '统治两国并拥因班加拉军之女王。'), SLAVE),
        CC(g('C', 'Trade disrupted by civil war.', '内战扰乱贸易。'), g('B', 'Inflicted heavy losses at Katole (1681).', '于卡托莱予敌重创（1681年）。'), ANCES, IRONW,
           g('D', 'Usurpation and civil war.', '篡位与内战。'), SLAVE),
        CC(g('B', 'Controlled the Lunda trade route.', '控制隆达商路。'), g('B', 'Wars with Portugal; beat the 1744 army.', '与葡萄牙交战；败1744年之军。'), g('C', 'Christian court without a mission.', '无传教团之基督教宫廷。'), IRONW,
           g('B', 'Guterres queens; female rule institutionalised.', '古特雷斯诸女王；女性统治制度化。'), SLAVE),
        CC(g('C', 'Trade shared with Portuguese agents.', '与葡萄牙代理人分享贸易。'), g('C', 'Civil war between rival courts.', '对立王廷之内战。'), ANCES, IRONW,
           g('D', 'Kingdom split between two rulers.', '王国分裂于两君之间。'), SLAVE),
        CC(g('C', 'Western provinces lost to coffee planters.', '西部诸省为咖啡种植者所夺。'), g('C', 'Wars against Portuguese expansion.', '抵抗葡萄牙扩张之战。'), ANCES, IRONW, L('rulers after c. 1833 unknown.', '约1833年后之君主不详。'), ORDY)],
  KSJ: [CC(g('C', 'Plunder and tribute from conquered Mbundu.', '掠夺与被征服姆本杜人之贡赋。'), g('B', 'Imbangala war bands; conquests.', '因班加拉战团；征服。'), g('C', 'Kilombo initiation and malunga relics.', '基隆博入会仪式与马伦加圣物。'), IRONW,
           g('C', 'Kinguri elected from three clans.', '自三氏族推举金古里。'), SLAVE),
        CC(g('B', 'Slave market of the interior; Portuguese traders.', '内陆奴隶市场；葡萄牙商人。'), g('B', 'Conquered Bembe (1657); feared army.', '征服本贝（1657年）；军威可畏。'),
           g('C', 'Court history of Zimbo and Tembandumba.', '津博与滕班敦巴之宫廷史。'), IRONW, COUNCIL, SLAVE),
        CC(g('B', 'Portuguese fair; Lunda–Luanda route.', '葡萄牙集市；隆达至罗安达商路。'), g('C', 'Wars with Matamba; Katole.', '与马坦巴交战；卡托莱。'), ANCES, IRONW, COUNCIL, SLAVE),
        CC(g('B', 'Height of the slave trade to Luanda.', '输往罗安达之奴隶贸易鼎盛。'), g('B', '"Extremely powerful" kinguri.', '“极为强大”之金古里。'), ANCES, IRONW,
           g('C', 'Short reigns among the electoral clans.', '诸选举氏族间之短暂在位。'), SLAVE),
        CC(g('C', 'Slave trade in decline.', '奴隶贸易衰落。'), g('C', 'Defeated by Pungo Andongo (1805).', '为蓬戈安东戈所败（1805年）。'), ANCES, IRONW, COUNCIL, SLAVE),
        CC(g('C', 'Trade lost to the Ovimbundu routes.', '贸易为奥文本杜商路所夺。'), g('C', 'Outlasted the campaigns of 1850–1862.', '挺过1850—1862年之征讨。'), ANCES, IRONW, COUNCIL, ORDY),
        CC(g('D', 'Fair in ruins by the 1880s.', '19世纪80年代集市已成废墟。'), g('D', 'Civil war; revolt crushed (1912).', '内战；起事被镇压（1912年）。'), ANCES, IRONW,
           g('D', 'Long vacancies; clans could not agree.', '长期空位；诸氏族无法议定。'), ORDY)],
  BLD: [CC(g('C', 'Farming, cattle raids and tribute.', '农耕、掠牛与贡赋。'), g('B', 'Conquests to the Kwanza; war with Portugal.', '征伐至宽扎河；与葡萄牙交战。'), TRAD, GUNS, COUNCIL, SLAVE),
        CC(CARAV, g('B', '3,800 guns (1785); wars with Viye.', '拥枪三千八百支（1785年）；与维耶交战。'), ANCES, GUNS,
           g('B', '82 chiefdoms and 2,056 villages (1799).', '酋邦82个与村落2056座（1799年）。'), SLAVE),
        CC(g('A', 'Rubber boom; unprecedented prosperity.', '橡胶繁荣；空前富庶。'), g('C', 'No major wars; diplomacy with Portugal.', '无大战；与葡萄牙周旋。'), g('B', 'American mission and Umbundu texts (1881).', '美国传教团与翁本杜文献（1881年）。'), GUNS,
           g('B', 'Neighbouring kingdoms subservient.', '邻国臣服。'), ORDY),
        CC(g('D', 'Rubber price crash (1902).', '橡胶价格暴跌（1902年）。'), g('B', 'Led the Ovimbundu revolt of 1902.', '领导1902年奥文本杜起事。'), ANCES, GUNS,
           g('D', 'Kings killed or contested under Portuguese pressure.', '葡人进逼下诸王被杀或受争。'), ORDY)],
  VYE: [CC(g('C', 'Cattle and the early caravan trade.', '牛与早期商队贸易。'), g('C', 'Conquests to the Kukema; war with Portugal.', '扩疆至库克马河；与葡萄牙交战。'), TRAD, GUNS, COUNCIL, SLAVE),
        CC(CARAV, g('B', '2,000 guns (1785); wars with Bailundo.', '拥枪二千支（1785年）；与拜伦杜交战。'), ANCES, GUNS,
           g('B', 'Elected kings; tributary states; captain-major ignored.', '推举之王；纳贡诸国；无视总长官。'), SLAVE),
        CC(g('B', 'Silva Porto\'s caravans to the Zambezi.', '席尔瓦·波尔图通往赞比西之商队。'), g('C', 'Succession war (1848); fell in 1890.', '继承之战（1848年）；1890年陷落。'), g('C', 'Missions and Magyar\'s account.', '传教团与马扎尔之记述。'), GUNS, COUNCIL, SLAVE)]}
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
for pid_ in NEWP:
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
    print(pid_, d.label(pid_), 'spans:', [(s['start'], s['end']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))],
          'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
