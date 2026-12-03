"""S358 — S3-G19-B2: Epiclassic, Postclassic and colonial-era indigenous polities of Mesoamerica (R1 a, R2 a; standards v1.66).
The Toltec state (P00234), the League of Mayapan (P00443), the Purépecha (P00623) and the Triple Alliance (P00707) re-phased and their
ruler lists checked; Azcapotzalco, Tututepec, the Kʼicheʼ kingdom, the Kaqchikel kingdom and the Itza kingdom of Nojpetén added as planned
(W12); from the tests Acolhua Tetzcoco (to 1418), Culhuacan, Tlaxcallan, Zaachila, the Chajoma kingdom, the kuchkabalob of Maní and Ah
Kin Chel and the Mosquito Kingdom added; the other Epiclassic centres, city-states, highland and lowland Maya polities, kuchkabalob,
lower Central American chiefdoms and the Nayar recorded; New Spain, Guatemala, Yucatán and the two British protectorates on the Mosquito
Coast as administrations (W10).
Every ruler row checked against the English Wikipedia and an independent source (sources CMX, OXX, MYX, MQX).
PROPOSED 2026-12-01 (S358). Report notes/sessions/2026-12-01-S358-G19-B2.md. Templates: changes/S357_G19_B1.py, S355_G18_B3.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Toltec state: 'a' span c. 900–1122 kept, two phases, six rows kept with Huemac to 1122 | 'b' end c. 1150 (archaeology).
  D2 Purépecha: 'a' span c. 1300–1530 kept (S56 D5), three phases, seven rows with Pollard's dates | 'b' Tariácuri c. 1350–1390 (the
     later chronology; the start moves to c. 1350).
  D3 Triple Alliance: 'a' four phases; Moctezuma II from 1502, Cuauhtémoc 1520–1521 | 'b' Atotoztli added as ruler 1466–1472.
  D4 Mayapan: 'a' span c. 1200–1441 kept, two phases | 'b' start 1221 (the revolt dated 1221 in some sources).
  D5 Azcapotzalco (C018): 'a' added c. 1367–1428 from Tezozomoc's accession (Five Reed) | 'b' from 1353 (the earlier date).
  D6 Tututepec (C012): 'a' added 1083–1522 from Eight Deer's founding | 'b' from c. 1100 (the Late Postclassic city of the archaeology).
  D7 Acolhua Tetzcoco (C013): 'a' added c. 1337–1418 (F3: the Acolhua domain of Quinatzin, Techotlalatzin and Ixtlilxochitl I) | 'b' `filter`.
  D8 Culhuacan (C013): 'a' added c. 1281–1377 (F3: Ocuilan, Malinalco, Xochimilco, Cuitlahuac and the Mexica held) | 'b' `filter`.
  D9 Tlaxcallan (C013): 'a' added 1348–1521 as a confederation of four altepetl under a council | 'b' end 1519 (the oath to Charles V).
  D10 Zaachila (C013): 'a' added c. 1386–1521 (F3: Tehuantepec and the valley) | 'b' `filter` (an Aztec garrison at Huaxyacac from 1486).
  D11 the other central Mexican and Oaxacan candidates (C008, C013, C014, C026): 'a' recorded X1578–X1580, X1583 | 'b' El Tajín added (C008).
  D12 Kʼicheʼ (C015): 'a' added c. 1225–1524, eleven rulers of the schematic generations | 'b' from c. 1400 (Qʼumarkaj founded).
  D13 Kaqchikel (C024): 'a' added 1470–1524 | 'b' end 1530 (the kings' surrender after the revolt).
  D14 Chajoma (C016): 'a' added c. 1450–1524 (Lajuj Noʼj over the Motagua vassals; two rulers) | 'b' `i4`.
  D15 the other highland polities (C016): 'a' recorded X1584 | no b.
  D16 Itza (C021): 'a' added c. 1450–1697 | 'b' from 1194 (the traditional migration from Chichen Itza).
  D17 Kuchkabalob (C020): 'a' Maní (Tutul Xiu) and Ah Kin Chel added 1441–1542; Sotuta and the others recorded X1585, X1586 | 'b' Sotuta added.
  D18 the southern lowland groups and the lower Central American chiefdoms (C022, C023): 'a' recorded X1587, X1588 | no b.
  D19 Mosquito Kingdom (C029): 'a' added c. 1655–1749 and 1787–1844 with dependency gaps under the British protectorates | 'b' end of the
     second span 1841 (Macdonald's regency).
  D20 Tenochtitlan and Tlatelolco before 1428, Texcoco and Tlacopan as members (C017, C019): recorded X1581, X1582 (R2 a) | no b.
Run from the repo root:  python changes/S358_G19_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S358')
DATE = '2026-12-01'
W = 'enwiki'
TOL, MAY, PUR, AZT = 'P00234', 'P00443', 'P00623', 'P00707'
TAG = ('S3-G19-B2 (S358): ', 'S3-G19-B2（S358）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, FL = 'circa', 'exact', 'floruit'
REG = 'reg.central_america'
CLIO = 'cliopatria'
SPAIN, UK = 'P00579', 'P00859'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    CMW=('enwiki_central_mexico_g19b2', 'English Wikipedia, "Toltec Empire", "Azcapotzalco (altepetl)", "Tezozomoc (Azcapotzalco)", "Maxtla", '
         '"Tepanec", "Tetzcoco (altepetl)", "List of tlatoque of Tetzcoco", "Techotlalatzin", "Ixtlilxochitl I", "Colhuacan (altepetl)", '
         '"Tlaxcala (Nahua state)", "Tepeticpac", "Aztec Empire", "List of tlatoque of Tenochtitlan", "Tlacopan", "Tlatelolco (altepetl)", '
         '"Purépecha Empire", "Hiripan", "Tangaxuan II", "Xaltocan", "Chalco (altépetl)", "Huejotzingo", "Cholula (Mesoamerican site)", '
         '"Metztitlán", "Coixtlahuaca", "Xochicalco", "Cacaxtla", "El Tajín", "Cora people", "Nayarit" (built-in browser, S358)',
         'https://en.wikipedia.org/wiki/Azcapotzalco_(altepetl)',
         'The Toltec king lists (Ixtlilxochitl, Anales de Cuauhtitlan) and the fall of Tollan (defeat of 1116, Huemac hanged at Chapultepec in '
         '1122, Tula abandoned by 1150); Tezozomoc of Azcapotzalco from 1353, 1367 or 1370 to 1426, "Azcapotzalco\'s dominance in the Valley", the '
         'conquest of Culhuacan (1377 or 1385) and Texcoco (1418), Tayatzin and Maxtla (1426-1428), the sack of 1428; Tetzcoco the Acolhua capital '
         'from c. 1337, Quinatzin, Techotlalatzin and Ixtlilxochitl I (to 1418), co-rulers appointed by Tezozomoc 1418-1431; Culhuacan "subjugated '
         'a number of towns including Ocuilan, Malinalco, Xochimilco and Cuitlahuac", its rulers from Coxcoxtli (1281), subdued by Azcapotzalco '
         'in 1377; Tlaxcala 1348-1520, "a republic ruled by a council", founded by Culhuatecuhtli Quanex at Tepeticpac, never conquered by the '
         'Aztecs; the tlatoque of Tenochtitlan; the Purépecha cazonci from Tariácuri (c. 1300) to Tangáxuan II, executed 14 February 1530.'),
    OXW=('enwiki_oaxaca_g19b2', 'English Wikipedia, "Tututepec", "Eight Deer Jaguar Claw", "Mixtec monarchs", "Tilantongo", "Cosijoeza", '
         '"Cosijopii I", "Villa de Zaachila" (built-in browser, S358)', 'https://en.wikipedia.org/wiki/Tututepec',
         'Tututepec founded by Eight Deer in 1083 (Codices Bodley, Nuttall, Colombino-Becker), "the capital of a tributary Mixtec empire" whose '
         'influence "extended over an area of more than 25,000 km2"; Four Wind ruled Tututepec 1115-1164; the city "drops from the historical '
         'record" until the Relaciones geográficas; conquered by Pedro de Alvarado by 4 March 1522, its ruler Coaxintecuhtli captured; the '
         'Zaachila kings Zaachila I (1386-1415), Zaachila II (1415-1454), Zaachila III (1454-1487) and Cosijoeza (1487-1529), Zaachila II '
         '"defeated the Mixes and other peoples on the road to Tehuantepec", Cosijoeza\'s wars with Ahuitzotl (1497) and alliance with the Spaniards.'),
    CMX=('central_mexico_independent_g19b2', 'Independent sources (search extracts, 2026-12-01): R. Barlow, "La fundación de la Triple Alianza '
         '(1427-1433)", Anales del INAH; I. Bueno Bravo, "La guerra tepaneca: un nuevo orden político" (Universidad Complutense, Dialnet); '
         'World History Encyclopedia, "Texcoco"; L. Reyes García, "Los cuatro señoríos tlaxcaltecas" (UNAM, Instituto de Investigaciones '
         'Históricas); R. Santacruz Cano and A. López Corral, "El origen del altepetl de Tepeticpac" (INAH Tlaxcala, Teccalli); INAH, '
         '"Tzintzuntzan, last capital of the Tarascan state"; H. P. Pollard, Tariacuri\'s Legacy (Oklahoma 1993; eHRAF abstract); Ciudad de '
         'México, "Historical timeline: Triple Alliance"', 'https://revistas.inah.gob.mx/index.php/anales/article/view/7155/7998',
         'Tezozomoc died in 1426 and Maxtla governed three years (1426-1428), Azcapotzalco destroyed in 1428 (Barlow); the Tepanec war as the end '
         'of Azcapotzalco\'s hegemony (Bueno Bravo); the Acolhua domain of Texcoco and its conquest in 1418 (WHE); the federation of the four '
         'cabeceras Tepeticpac, Ocotelulco, Tizatlán and Quiahuiztlan forming the tlahtocayotl of Tlaxcala (Reyes García; Santacruz and López); '
         'Tzitzispandacuare 1454-1479 and Zuangua 1479-1520 as lords of Tzintzuntzan (INAH); the Triple Alliance from 1428 (CDMX timeline).'),
    OXX=('oaxaca_independent_g19b2', 'Independent sources (search extracts, 2026-12-01): A. A. Joyce et al., "Lord 8 Deer \'Jaguar Claw\' and the '
         'Land of the Sky: the archaeology and history of Tututepec", Latin American Antiquity 15 (2004); A. A. Joyce and M. N. Levine, '
         '"Tututepec (Yucu Dzaa): un imperio del Posclásico en la Mixteca de la Costa", Arqueología Mexicana 90 (2008); M. N. Levine, '
         '"Negotiating political economy at Late Postclassic Tututepec", American Anthropologist 113 (2011); "Tututepec: a Postclassic-period '
         'Mixtec conquest state", Ancient Mesoamerica; UNAM IIH, Lecturas históricas de México, on Zaachila and Cosijoeza',
         'https://www.colorado.edu/rioverdearchaeology/sites/default/files/attached-files/joyce_levine_2008.pdf',
         'Tututepec "continued to expand through the Late Postclassic" to "an empire extending over 25,000 km2" (Joyce et al.); Late Postclassic '
         'Tututepec C.E. 1100-1522 (Levine); Alvarado\'s army reached Tututepec soon after February 1522 and its ruler was taken in early March '
         '(Joyce and Levine); the empire was "smaller but more tightly integrated than the Culhua-Mexica empire" with "a three- to four-level '
         'political hierarchy" (Ancient Mesoamerica); the Mexica garrison at Huaxyacac near Zaachila and Ahuitzotl\'s campaigns from 1486 (UNAM).'),
    MYW=('enwiki_maya_postclassic_g19b2', 'English Wikipedia, "Mayapan", "Kʼicheʼ kingdom of Qʼumarkaj", "Qʼumarkaj", "Kʼicheʼ people", '
         '"Iximche", "Oxlahuh-Tzʼiʼ", "Chajoma", "Tzʼutujil people", "Zaculeu", "Cuzcatlan", "Rabinal", "Peten Itza kingdom", "Kan Ekʼ", '
         '"Nojpetén", "Kowoj", "Tutul-Xiu", "Sotuta", "Nachi Cocom", "Ah Kin Chel", "Ceh Pech", "Can Pech", "Ah Canul", "Cupul", "Cochuah", '
         '"Hocabá-Homún", "Ekab", "Chakan (Maya province)", "Chikinchel", "Chakán Putum", "Chetumal province", "Dzuluinicob", "Kuchkabal", '
         '"Lakandon Chʼol", "Manche Chʼol", "Kejache", "Mopan territory" (built-in browser, S358)', 'https://en.wikipedia.org/wiki/Iximche',
         'Mayapan "ruled by a council", the Cocom chief chosen king, sacked in 1441; the Kʼicheʼ rulers in generations from Bʼalam Kitze (c. 1225) '
         'to Oxib Keh (to 1524), Kʼiqʼab c. 1425-1475, the vassalage to the Aztecs from 1510, the lords burned by Alvarado (March 1524); Iximche '
         'capital "from 1470 until its abandonment in 1524", the paired Ahpo Sotzʼil and Ahpo Xahil (Oxlahuh-Tzʼiʼ died 23 July 1508, '
         'Kablahuh-Tihax 4 February 1509, Cahi Imox and Belehe Qat chosen 11 August 1521); the Chajoma kings Lajuj Noʼj (c. 1450-1480) and Achi '
         'Qʼalel; the Itza kings titled Kan Ekʼ met by Cortés (1525) and the Franciscans (1618-1619), Nojpetén taken on 13 March 1697; the '
         'kuchkabalob after 1441 (Maní of the Xiu, Sotuta of the Cocom, Ah Kin Chel founded by Mo-Chel with Namux Chel ruling in 1527); Nachi Cocom '
         'defeated at Tʼho on 10-11 June 1542.'),
    MYX=('maya_postclassic_independent_g19b2', 'Independent sources (search extracts, 2026-12-01): R. M. Carmack, The Quiché Mayas of Utatlán '
         '(Oklahoma 1981), as cited by Encyclopedia.com, "Utatlan"; the Kʼicheʼ ruler table of the HMdb marker at Qʼumarkaj (Quicab 1425-1475, '
         'Vahxaqui-Caam 1475-1500, Oxib-Queh 1500-1524); Dialnet, on the Kʼicheʼ state under Qʼuikʼab (1425-1475); D. G. Brinton, The Annals of the '
         'Cakchiquels (1885; Project Gutenberg); G. D. Jones, The Conquest of the Last Maya Kingdom (Stanford 1998; publisher and Penn Museum '
         'catalogue descriptions); D. de Landa, Yucatan before and after the Conquest, trans. W. Gates (1937; sacred-texts); Indiana (Berlin), on '
         'the Xiu and the Cocom in the ethnohistorical sources; UNAM, "Political entities of the northern lowlands while the Spanish invasion"; '
         'INAH, on Cehpech under Naum Pech', 'https://sup.org/books/history/conquest-last-maya-kingdom',
         'Utatlán "the capital of the Late Postclassic highland Maya Kʼicheʼ polity" (Carmack); "Durante el reinado del gobernante Qʼuikʼab '
         '(1425-1475), el estado kʼicheʼ era la entidad más extensa y poderosa en Guatemala" (Dialnet); "It was Jan. 23, 1542, when the Lord Tutul '
         'Xiu came to Tiho" (Landa/Gates); on 13 March 1697 Spanish troops "attacked and occupied Nojpeten" (Jones); the cuchcabalob as '
         'jurisdictions between the halach uinic and his batabob (UNAM).'),
    LCW=('enwiki_lower_central_america_g19b2', 'English Wikipedia, "Kingdom of Nicoya", "Western Huetar Kingdom", "Eastern Huetar Kingdom", '
         '"Kingdom of Pacaca", "Cacicazgo of Talamanca", "Kingdom of Parita", "Nicarao (cacique)", "Lordship of Sulaco-Manianí" (built-in browser, S358)',
         'https://en.wikipedia.org/wiki/Kingdom_of_Nicoya',
         'Nicoya named after "the monarch who ruled this nation at the time of contact"; Garabito\'s domain and vassal peoples at the conquest; El '
         'Guarco and his son Correque; Talamanca "subdivided into autonomous tribes"; Parita\'s Antataura (died 1519), conquered by Spain in 1522; '
         'Macuilmiquiztli of Kwawkapolkan (1522-1524); Sulaco-Manianí "a Lenca-affiliated Indigenous province, rather than a state".'),
    MQW=('worldstatesmen_mosquito_g19b2', 'WorldStatesmen, "Nicaragua: Mosquito (Mosquito Coast)" (Nicaragua.htm, read in the built-in browser); '
         'English Wikipedia, "Mosquito Coast", "Oldman (king)", "Jeremy I", "Jeremy II", "Peter I of the Miskito nation", "House of Miskito", '
         '"Miskito Governor" (S358)', 'https://www.worldstatesmen.org/Nicaragua.htm',
         'Kings Oldman I (1661-1677), Oldman II (1677-1686), Jeremy I (1686-1720), Jeremy II (1720-1729), Peter (king-regent 1729-1739), Edward I '
         '(1739-1755), George I (1755-1776), George II Augustus (1776-1800), Stephen (regent 1800-1815, 1824-1825), George III Frederick Augustus '
         '(1815-1824), Robert Charles Frederick (1824-1841), Macdonald\'s regency commission (1841-1843), the regency (1843-1845), George IV (1845-1861); '
         'first formal agreement with the British 25 June 1720; British protectorate 16 March 1740, under the superintendent at Black River 1749 - '
         '1 September 1786; the Mosquito Convention (14 July 1786); protectorate re-established 9 April 1844; the Treaty of Managua (28 January 1860) '
         'and the Mosquito Reserve (12 September 1861 - 7 August 1894).'),
    MQX=('mosquito_independent_g19b2', 'Independent sources (search extracts, 2026-12-01): M. D. Olien, "The Miskito kings and the line of '
         'succession", Journal of Anthropological Research 39 (1983), as summarised in a core.ac.uk paper and on royalark.net; M. D. Olien, '
         '"General, governor, and admiral: three Miskito lines of succession", Ethnohistory 45 (1998); H. Sloane, A Voyage to Jamaica (1707)',
         'https://core.ac.uk/download/149242611.pdf',
         '"for about 240 years, from at least 1655 to 1894, the line of Miskito kings was consistently derived from one and the same kin group" '
         '(Olien 1983); Jeremy "visited Jamaica in February 1688 and placed himself and his people under English protection. Thereafter, all his '
         'successors were confirmed in their successions by virtue of a certificate of recognition from the Governor of Jamaica" (royalark).'),
    COLW=('enwiki_colonies_g19b2', 'English Wikipedia, "New Spain", "Captaincy General of Guatemala", "Captaincy General of Yucatán", '
          '"Spanish conquest of the Aztec Empire", "Spanish conquest of Guatemala", "Spanish conquest of Yucatán", "Spanish conquest of Petén" '
          '(built-in browser, S358)', 'https://en.wikipedia.org/wiki/New_Spain',
          'The Viceroyalty of New Spain from 1521; the Kingdom (Captaincy General) of Guatemala from the conquest of 1524 to independence (15 '
          'September 1821); the Captaincy General of Yucatán from the conquest of 1542-1547; Petén taken from the Itza in 1697.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CM_ = X2(W, CMW, CMX)
OX_ = X2(W, OXW, OXX)
MY_ = X2(W, MYW, MYX)
MQ_ = X2(W, MQW, MQX)
LC_ = X2(W, LCW)
CO_ = X2(W, COLW)

# ------------------------------------------------------------------ vocabulary (26 Wikidata requests)
for tid, en, zh, nen, nzh in [
        ('title.tlatoani', 'Tlatoani', '特拉托阿尼', 'Ruler ("speaker") of a Nahua altepetl', '纳瓦城邦（altepetl）之统治者（“言者”）'),
        ('title.ahpop', 'Ajpop', '阿赫波普', 'Ruler ("he of the mat") of the Kʼicheʼ and Kaqchikel kingdoms (Ahpo Sotzʼil, Ahpo Xahil)',
         '基切与卡克奇克尔王国之统治者（“席上之人”；索齐尔与夏希尔两系之阿赫波）'),
        ('title.halach_uinik', 'Halach uinik', '哈拉赫·乌伊尼克', 'Ruler ("true man") of a Yucatec kuchkabal over its batabob',
         '尤卡坦库奇卡巴尔之统治者（“真人”），统辖诸巴塔布')]:
    d.add_term('titles', source=W, id=tid, en=en, zh=zh, parent='', note_en=nen, note_zh=nzh, gender='m')
for src, tid, en, zh, par, nen, nzh, req in [
        (CMW, 'eth.tepanec', 'Tepanec', '特帕内克', 'eth.nahua_peoples', 'The Nahua people of Azcapotzalco and the western Basin of Mexico', '墨西哥盆地西部阿斯卡波察尔科之纳瓦民族', 'Tepanec'),
        (CMW, 'eth.acolhua', 'Acolhua', '阿科尔瓦', 'eth.nahua_peoples', 'The Nahua people of Tetzcoco and the eastern Basin of Mexico', '墨西哥盆地东部特斯科科之纳瓦民族', 'Acolhua'),
        (CMW, 'eth.tlaxcaltec', 'Tlaxcaltec', '特拉斯卡拉人', 'eth.nahua_peoples', 'The Nahua people of Tlaxcallan', '特拉斯卡兰之纳瓦民族', 'Tlaxcaltec'),
        (OXW, 'eth.mixtec', 'Mixtec', '米斯特克人', '', 'The Mixtec-speaking peoples of Oaxaca', '瓦哈卡讲米斯特克语诸民族', 'Mixtec'),
        (MYW, 'eth.kiche', 'Kʼicheʼ', '基切人', 'eth.maya', 'The Kʼicheʼ Maya of the Guatemalan highlands', '危地马拉高地之基切玛雅人', 'Kʼicheʼ people'),
        (MYW, 'eth.kaqchikel', 'Kaqchikel', '卡克奇克尔人', 'eth.maya', 'The Kaqchikel Maya of the Guatemalan highlands', '危地马拉高地之卡克奇克尔玛雅人', 'Kaqchikel people'),
        (MYW, 'eth.itza', 'Itza', '伊察人', 'eth.maya', 'The Itza Maya of Lake Petén Itzá', '佩滕伊察湖之伊察玛雅人', 'Itza people'),
        (MQW, 'eth.miskito', 'Miskito', '米斯基托人', '', 'The Miskito people of the Mosquito Coast', '莫斯基托海岸之米斯基托人', 'Miskito people')]:
    d.add_term('ethnic_groups', source=src, id=tid, en=en, zh=zh, parent=par, note_en=nen, note_zh=nzh, level='people')
    d.request_wikidata('ethnic_groups', tid, req)
for src, tid, en, zh, par, nen, nzh, req in [
        (OXW, 'lang.mixtec', 'Mixtec', '米斯特克语', '', 'The Mixtec languages of Oaxaca (Oto-Manguean)', '瓦哈卡之米斯特克诸语（奥托-曼格语系）', 'Mixtec languages'),
        (MYW, 'lang.kiche', 'Kʼicheʼ', '基切语', 'lang.mayan', 'The Kʼicheʼ language (Mayan)', '基切语（玛雅语系）', 'Kʼicheʼ language'),
        (MYW, 'lang.kaqchikel', 'Kaqchikel', '卡克奇克尔语', 'lang.mayan', 'The Kaqchikel language (Mayan)', '卡克奇克尔语（玛雅语系）', 'Kaqchikel language'),
        (MYW, 'lang.itza', 'Itzaʼ', '伊察语', 'lang.mayan', 'The Itzaʼ language of Petén (Yucatecan)', '佩滕之伊察语（尤卡坦语支）', 'Itzaʼ language'),
        (MQW, 'lang.miskito', 'Miskito', '米斯基托语', '', 'The Miskito language (Misumalpan)', '米斯基托语（米苏马尔潘语系）', 'Miskito language')]:
    d.add_term('languages', source=src, id=tid, en=en, zh=zh, parent=par, note_en=nen, note_zh=nzh, level='language')
    d.request_wikidata('languages', tid, req)
for src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (CMW, 'place.azcapotzalco', 'Azcapotzalco', '阿斯卡波察尔科', 'The Tepanec capital on the western shore of Lake Texcoco', '特斯科科湖西岸之特帕内克都城', 'Azcapotzalco', '阿斯卡波察尔科', 'MEX', 'Azcapotzalco'),
        (CMW, 'place.tetzcoco', 'Tetzcoco', '特斯科科', 'The Acolhua capital on the eastern shore of Lake Texcoco', '特斯科科湖东岸之阿科尔瓦都城', 'Texcoco de Mora', '特斯科科', 'MEX', 'Texcoco de Mora'),
        (CMW, 'place.culhuacan', 'Culhuacan', '库尔瓦坎', 'The Culhua city on the shore of Lake Xochimilco', '霍奇米尔科湖畔之库尔瓦城', 'Culhuacán (Mexico City)', '库尔瓦坎', 'MEX', 'Colhuacan (altepetl)'),
        (CMW, 'place.tepeticpac', 'Tepeticpac', '特佩蒂克帕克', 'The first of the four altepetl of Tlaxcallan', '特拉斯卡兰四城邦之首', 'Tepeticpac', '特佩蒂克帕克', 'MEX', 'Tepeticpac'),
        (OXW, 'place.tututepec', 'Tututepec (Yucu Dzaa)', '图图特佩克（尤库萨）', 'The Mixtec capital of the lower Río Verde', '下里奥韦尔德之米斯特克都城', 'Villa de Tututepec', '图图特佩克', 'MEX', 'Tututepec'),
        (OXW, 'place.zaachila', 'Zaachila', '萨阿奇拉', 'The Zapotec royal seat of the Valley of Oaxaca', '瓦哈卡谷地之萨波特克王都', 'Villa de Zaachila', '萨阿奇拉', 'MEX', 'Villa de Zaachila'),
        (MYW, 'place.qumarkaj', 'Qʼumarkaj (Utatlán)', '库马尔卡赫（乌塔特兰）', 'The Kʼicheʼ capital from about 1400', '约1400年起之基切都城', 'Santa Cruz del Quiché', '圣克鲁斯德尔基切', 'GTM', 'Qʼumarkaj'),
        (MYW, 'place.iximche', 'Iximche', '伊希姆切', 'The Kaqchikel capital, 1470-1524', '卡克奇克尔都城，1470—1524年', 'Tecpán Guatemala', '特克潘', 'GTM', 'Iximche'),
        (MYW, 'place.mixco_viejo', 'Saqikʼajol Kaqapek (Mixco Viejo)', '萨基卡霍尔·卡卡佩克（老米斯科）', 'The Chajoma capital from about 1450', '约1450年起之查霍马都城', 'Mixco Viejo', '老米斯科', 'GTM', 'Mixco Viejo'),
        (MYW, 'place.nojpeten', 'Nojpetén', '诺赫佩滕', 'The Itza island capital on Lake Petén Itzá', '佩滕伊察湖之伊察岛都', 'Flores', '弗洛雷斯', 'GTM', 'Nojpetén'),
        (MYW, 'place.mani', 'Maní', '马尼', 'The Xiu capital of the kuchkabal of Maní', '马尼库奇卡巴尔之修氏都城', 'Maní', '马尼', 'MEX', 'Maní, Yucatán'),
        (MYW, 'place.tecoh', 'Tecoh', '特科赫', 'The Chel capital of Ah Kin Chel', '阿金切尔之切尔氏都城', 'Tecoh', '特科赫', 'MEX', 'Tecoh'),
        (MQW, 'place.cabo_gracias_a_dios', 'Sandy Bay (Cape Gracias a Dios)', '桑迪湾（格拉西亚斯—阿迪奥斯角）', 'The seat of the Miskito kings to 1844', '1844年前米斯基托诸王之驻地', 'Cabo Gracias a Dios', '格拉西亚斯—阿迪奥斯角', 'NIC', 'Cabo Gracias a Dios')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)


def P(s, e, en, zh, nen, nzh, short=None, long=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if long:
        nen, nzh = f'Long phase: {long[0]} ({n} years). ' + nen, f'长阶段：{long[1]}（{n}年）。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def NEW(fields, spans, phases, src):
    return d.add_polity(fields=dict(region_id=REG, **fields), spans=spans, phases=phases, ratings={}, source=src)


def SPAN(s, e, sp, ep, cert, src, nen, nzh, tag=True):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src,
                note_en=(TAG[0] if tag else '') + nen, note_zh=(TAG[1] if tag else '') + nzh)


R1 = ('Admitted under R1 a (v1.66, the Postclassic city-states and kingdoms of central Mexico and Oaxaca: F1 applies, F3 alone) while it held '
      'other city-states as dependants for about 25 years and passed V1–V3 against the hegemon of its time. ',
      '依R1 a（v1.66，墨西哥中部与瓦哈卡之后古典期城邦与王国：适用F1，仅以F3准入）列入：以其他城邦为附庸约二十五年，并对同时期之霸主通过V1—V3。')
OC = ('Tested singly under the Oceania reading of I1 (S147 R1 a; the S345 R2 a and S352 R1 a readings): one ruler over several districts or '
      'towns through subordinate lords for about 25 years. ', '依I1之大洋洲解读单独检验（S147 R1 a；S345 R2 a与S352 R1 a之解读）：一位统治者经由下属领主统辖数个地区或城镇约二十五年。')
TB = lambda yr, what_en, what_zh: (f'Evidence tier B (I4 v1.24): later written tradition; first contemporary record {yr} ({what_en}).',
                                   f'证据等级B（I4 v1.24）：后世文献传统；最早同时代记载为{yr}年（{what_zh}）。')
TA = lambda yr, what_en, what_zh: (f'Evidence tier A (I4 v1.24): first contemporary record {yr} ({what_en}).',
                                   f'证据等级A（I4 v1.24）：最早同时代记载为{yr}年（{what_zh}）。')

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in (TOL, MAY, PUR, AZT):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(m['scope_id'] == pid_ for m in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. the four legacy polities: spans and re-phasing (D1–D4)
SRC = {TOL: CM_, PUR: CM_, AZT: CM_, MAY: MY_}
d.set_polity(TOL, source=CM_, name_en='Toltec state', name_zh='托尔特克国', enwiki='Toltec Empire', wikidata='Q17523945')
d.set_span(TOL, 1, start=900, end=1122, start_precision=CA, end_precision=CA, certainty=DP, source=CM_,
    note_en=TAG[0] + 'The Toltec state of Tollan (Tula, Hidalgo). The stored start is c. 900, when Tula Grande was laid out and the city became '
    'the centre of a regional state (the Tollan phase, c. 900–1150; D1 a). Traditional (nominal) start: 510 or 674 (Ixtlilxochitl\'s king list '
    'from Chalchiuhtlanetzin with schematic 52-year reigns, and the arrival at Tollan in 674 of the Anales de Cuauhtitlan); these earlier rulers are '
    'not entered (I4 v1.16). The rulers come from the narrative tradition of the Aztec period, whose lists disagree (Ixtlilxochitl, the Anónimo '
    'Mexicano, the Anales de Cuauhtitlan, the Memorial Breve); Chavero already read the 52-year reigns as epic. Ends c. 1122: the Toltecs were '
    'defeated by northern peoples in 1116, Huemac abandoned Tollan and hanged himself at Chapultepec in 1122 (D1 a; D1 b: c. 1150, when archaeology '
    'finds Tula virtually abandoned); the Toltec diaspora founded or ruled Culhuacan and other altepetl, and no state continued. Evidence tier B '
    '(I4 v1.24): later written tradition with archaeological support; no contemporary record.',
    note_zh=TAG[1] + '托兰（伊达尔戈州图拉）之托尔特克国。所存起始为约900年，是年图拉大城兴建，城市成为区域国家之中心（托兰期，约900—1150年；D1 a）。'
    '传统（名义）起始：510年或674年（伊斯特利尔索奇特尔王表自查尔丘特拉内钦始，每王程式化为52年；《夸乌蒂特兰年鉴》载674年抵托兰）；此等更早之君主不予收录（I4 v1.16）。'
    '君主出自阿兹特克时期之叙事传统，诸王表互相抵牾（伊斯特利尔索奇特尔、《无名墨西哥人》、《夸乌蒂特兰年鉴》、《简要回忆录》）；查韦罗早已将52年之在位视为史诗。'
    '约1122年终：1116年托尔特克人为北方民族所败，韦马克弃托兰，1122年自缢于查普尔特佩克（D1 a；D1 b：约1150年，考古所见图拉几近废弃）；托尔特克流散者建立或统治库尔瓦坎等城邦，'
    '国家未延续。证据等级B（I4 v1.24）：后世文献传统并有考古佐证；无同时代记载。')
d.rephase(TOL, [
    P(900, 1031, 'Tula Grande and the early kings', '图拉大城与早期诸王', 'From the laying out of Tula Grande (c. 900): the Burnt Palace, the Atlantean '
      'columns and the Pyramid of Tlahuizcalpantecuhtli, the reigns of Ce Acatl Topiltzin Quetzalcoatl (923–947 in the Anales) and of the kings of '
      'Ixtlilxochitl\'s list, until Topiltzin\'s accession (1031).', '自图拉大城兴建（约900年）起：焚宫、亚特兰蒂斯石柱与晨星神金字塔，策·阿卡特尔·托皮尔钦·克察尔科亚特尔'
      '（《年鉴》作923—947年）及伊斯特利尔索奇特尔王表诸王之在位，至托皮尔钦即位（1031年）止。'),
    P(1031, 1122, 'Topiltzin, Huemac and the dispersal', '托皮尔钦、韦马克与流散', 'From Topiltzin (1031): the religious wars of the followers of '
      'Quetzalcoatl and Tezcatlipoca (1046–1110), the famine of 1070–1077 and the migrations to the south, the defeat of 1116, until Huemac\'s death '
      '(1122).', '自托皮尔钦（1031年）起：克察尔科亚特尔与特斯卡特利波卡信徒之宗教战争（1046—1110年），1070—1077年之饥荒与南迁，1116年之败，至韦马克之死（1122年）止。')],
    source=CM_, reason='two phases (A.3): the early kings, the dispersal')

d.set_polity(MAY, source=MY_, enwiki='Mayapan', wikidata='Q567966')
d.set_span(MAY, 1, start=1200, end=1441, start_precision=CA, end_precision=XA, certainty=DP, source=MY_,
    note_en=TAG[0] + 'Confederation of the northern Yucatec Maya lords with a joint capital at Mayapan (I5 v1.12: the lords resided at Mayapan and '
    'governed jointly under the Cocom king; "Mayapan was ruled by a council"). Counted from c. 1200: Hunac Ceel of the Cocom overthrew Chichen Itza '
    '(traditionally 1194; some sources date the revolt to 1221, D4 b) and the lords founded the new capital; Xiu prominence at first, Cocom '
    'dominance from about 1300. Traditional (nominal) start: 987/1007, when Ah Mekat Tutul Xiu is said to have united Chichen Itza, Uxmal and '
    'Mayapan (doubted by modern scholarship). Ends 1441: Ah Xiu Xupan\'s revolt killed the Cocom and Mayapan was sacked and abandoned; Yucatán broke '
    'up into some sixteen kuchkabalob, of which Maní (P02454) and Ah Kin Chel (P02455) are in the data (S358). No state continued the league. '
    'Evidence tier B (I4 v1.24): chronicle tradition (the Books of Chilam Balam, Landa) with archaeological support.',
    note_zh=TAG[1] + '尤卡坦北部玛雅诸领主之联盟，共都玛雅潘（I5 v1.12：诸领主居于玛雅潘，在科科姆王下共治；“玛雅潘由议会统治”）。约1200年起算：科科姆氏胡纳克·塞尔推翻奇琴伊察'
    '（传统定为1194年；一些史料定此起事于1221年，D4 b），诸领主营建新都；初由修氏显要，约1300年起科科姆氏主导。传统（名义）起始：987/1007年，相传阿·梅卡特·图图尔·修联合奇琴伊察、'
    '乌斯马尔与玛雅潘（现代学界存疑）。1441年终：阿·修·修潘起事屠灭科科姆氏，玛雅潘遭洗劫并废弃；尤卡坦分裂为约十六个库奇卡巴尔，其中马尼（P02454）与阿金切尔（P02455）列入本数据（S358）。'
    '无国家延续此联盟。证据等级B（I4 v1.24）：编年传统（《契兰·巴兰之书》、兰达）并有考古佐证。')
d.rephase(MAY, [
    P(1200, 1300, 'The founding lords and the Xiu', '开创诸领主与修氏', 'From the founding of Mayapan (c. 1200): Hunac Ceel, the lords\' residence at '
      'the capital and the first century of Xiu prominence, until the Cocom took control (c. 1300).', '自玛雅潘之建立（约1200年）起：胡纳克·塞尔，诸领主驻于都城，'
      '修氏显要之首个世纪，至科科姆氏掌权（约1300年）止。'),
    P(1300, 1441, 'The Cocom hegemony', '科科姆霸权', 'From the Cocom ascendancy (c. 1300): the Canul mercenaries, the walled city and its Castillo, the '
      'expulsion of the Xiu (c. 1400), until Ah Xiu Xupan\'s revolt and the sack (1441).', '自科科姆氏主导（约1300年）起：卡努尔雇佣军，城墙与城堡金字塔，'
      '逐修氏（约1400年），至阿·修·修潘起事与洗劫（1441年）止。')],
    source=MY_, reason='two phases (A.3): the founding lords, the Cocom hegemony')

d.set_polity(PUR, source=CM_, enwiki='Purépecha Empire', wikidata='Q2605410')
d.set_span(PUR, 1, start=1300, end=1530, start_precision=CA, end_precision=XA, certainty=PB, source=CM_,
    note_en=TAG[0] + 'The Tarascan kingdom of the Purépecha around Lake Pátzcuaro (the Iréchikwa), from 1435 seated at Tzintzuntzan. Traditional '
    '(nominal) start: c. 1300, when Tariácuri, the founder in the Relación de Michoacán, began the conquests around the lake (the stored start; D2 a; '
    'D2 b follows the later chronology, Tariácuri c. 1350–1390). After his death his son Hiquingaje (Pátzcuaro) and his nephews Hiripan (Ihuatzio) '
    'and Tangáxuan (Tzintzuntzan) ruled the three seats; Tzintzuntzan gained the supremacy under Tangáxuan I. Defeated the Triple Alliance under '
    'Axayacatl (1479). Tangáxuan II submitted to Cristóbal de Olid (1522) and pledged vassalage (1525) but stayed the de facto ruler, with tribute '
    'paid to him and to Cortés (the S30 Rus model; S56 D5). Ends 1530: Nuño de Guzmán had him tried and executed (14 February 1530) and Spanish '
    'rule replaced the kingdom. Nominal end: 1545 (the cazonci\'s sons and kin as Spanish-appointed governors of Michoacán, Francisco Tariácuri '
    'and Antonio Huitziméngari, to 1562). Evidence tier B (I4 v1.24): first contemporary record 1521 (the Spanish contact of 1521–1522); the '
    'Relación de Michoacán (c. 1540) records the tradition.',
    note_zh=TAG[1] + '帕茨夸罗湖周边普雷佩查人之塔拉斯坎王国（伊雷奇夸），1435年起都于钦宗灿。传统（名义）起始：约1300年，《米却肯纪事》所载开创者塔里亚库里始征湖区（即所存起始；D2 a；'
    'D2 b依较晚之年代学，塔里亚库里约1350—1390年）。其死后，其子伊金加赫（帕茨夸罗）与其侄伊里潘（伊瓦齐奥）、坦加苏安（钦宗灿）分治三都；坦加苏安一世时钦宗灿居首。1479年击败阿哈亚卡特尔'
    '之三方同盟。坦加苏安二世于1522年向克里斯托瓦尔·德奥利德投降，1525年称臣，然仍为实际统治者，民众兼向其与科尔特斯纳贡（S30罗斯模式；S56 D5）。1530年终：努尼奥·德古斯曼审判并处死之'
    '（1530年2月14日），西班牙统治取代王国。名义终止：1545年（卡松西之子与族人任西班牙所任命之米却肯总督，弗朗西斯科·塔里亚库里与安东尼奥·维齐门加里，至1562年）。'
    '证据等级B（I4 v1.24）：最早同时代记载为1521年（1521—1522年与西班牙人之接触）；《米却肯纪事》（约1540年）载其传统。')
d.rephase(PUR, [
    P(1300, 1435, 'Tariácuri and the lords of the lake', '塔里亚库里与湖区诸领主', 'From Tariácuri\'s first conquests (c. 1300): the gathering of the '
      'lake communities, the division among Hiquingaje, Hiripan and Tangáxuan, the conquest of the Cuitzeo basin and the first tributary system, '
      'until Tangáxuan I made Tzintzuntzan the capital (1435).', '自塔里亚库里之初征（约1300年）起：整合湖区诸社群，伊金加赫、伊里潘与坦加苏安分治，征服奎采奥盆地，初建纳贡体系，'
      '至坦加苏安一世以钦宗灿为都（1435年）止。'),
    P(1435, 1520, 'The kingdom of Tzintzuntzan', '钦宗灿王国', 'From Tangáxuan I (1435): the centralised kingdom, Tzitzipandáquare\'s conquests to the '
      'Pacific (1460), the defeat of Axayacatl\'s army (1479), the fortified frontier and Zuangua\'s wars, until Zuangua\'s death of smallpox (1520).',
      '自坦加苏安一世（1435年）起：中央集权之王国，齐齐潘达夸雷征至太平洋（1460年），击败阿哈亚卡特尔之军（1479年），设防之边疆与苏安瓜之战，至苏安瓜死于天花（1520年）止。'),
    P(1520, 1530, 'Tangáxuan II and the Spanish', '坦加苏安二世与西班牙人', 'From Tangáxuan II\'s accession (1520): the embassy to the Spanish victors, '
      'Olid\'s entry (1522), the vassalage of 1525 with the cazonci still ruling, until his execution (1530).', '自坦加苏安二世即位（1520年）起：遣使西班牙胜利者，'
      '奥利德进入（1522年），1525年称臣而卡松西仍治国，至其被处死（1530年）止。')],
    source=CM_, reason='three phases (A.3): the lords of the lake, the kingdom of Tzintzuntzan, the Spanish years')

d.set_polity(AZT, source=CM_, evidence_tier='B', name_en='Aztec Triple Alliance', name_zh='阿兹特克三方同盟', enwiki='Aztec Empire', wikidata='Q2608489')
d.set_span(AZT, 1, start=1428, end=1521, start_precision=XA, end_precision=XA, certainty=CT, source=CM_,
    note_en=TAG[0] + 'The Triple Alliance of Tenochtitlan, Tetzcoco and Tlacopan, formed in 1428 after the defeat of Tepanec Azcapotzalco (P02444): '
    'a confederation with joint conquests and tribute (I5 v1.12), divided 2:2:1, whose wars were led from Tenochtitlan by its huey tlatoani (the '
    'ruler rows). Under R2 a (v1.66) Tetzcoco and Tlacopan are members (X1582) and Tenochtitlan and Tlatelolco before 1428 Tepanec tributaries '
    '(X1581). The stored start is the founding of the alliance (1428); no earlier start is claimed (Tenochtitlan\'s traditional founding, c. 1325, '
    'falls in X1581). Ends 1521: the fall of Tenochtitlan to Cortés and his Tlaxcalan and Tetzcocan allies (13 August 1521). Nominal end: 1525 '
    '(Cuauhtémoc kept the title in Spanish custody until he was hanged on 28 February 1525). Evidence tier B (I4 v1.24; D21 a): first contemporary record c. 1485 '
    '(the Stone of Tizoc with his name glyph; the Dedication Stone of 1487 names Tizoc and Ahuitzotl), about 11 years after the span\'s midpoint (1474): borderline, decided '
    'by the list before it being tradition (the annals and codices written after 1521); D21 b keeps the legacy tier A.',
    note_zh=TAG[1] + '特诺奇蒂特兰、特斯科科与特拉科潘之三方同盟，1428年击败特帕内克之阿斯卡波察尔科（P02444）后结成：共同征服并按二、二、一分享贡赋之联盟（I5 v1.12），'
    '其战事由特诺奇蒂特兰之大特拉托阿尼主导（君主条目）。依R2 a（v1.66），特斯科科与特拉科潘为成员（X1582），1428年前之特诺奇蒂特兰与特拉特洛尔科为特帕内克之纳贡者（X1581）。'
    '所存起始为同盟之建立（1428年）；不另立更早之起始（特诺奇蒂特兰之传统建城，约1325年，归入X1581）。1521年终：特诺奇蒂特兰陷于科尔特斯及其特拉斯卡拉与特斯科科盟军（1521年8月13日）。'
    '名义终止：1525年（夸乌特莫克在西班牙人羁押下保有称号，至1525年2月28日被绞死）。证据等级B（I4 v1.24；D21 a）：最早同时代记载为约1485年（带名字符号之蒂索克石；1487年之献祭石载蒂索克与阿维特索特尔之名），'
    '在区间中点（1474年）后约十一年：属边缘，以其前之王表为传统（1521年后所写之年鉴与抄本）而定；依D21 b则保留原证据等级A。')
d.rephase(AZT, [
    P(1428, 1469, 'Itzcoatl and Moctezuma I', '伊茨科阿特尔与蒙特祖马一世', 'From the victory over Azcapotzalco (1428): the founding of the alliance, '
      'the conquest of the Basin and of Morelos, Moctezuma I\'s campaigns to the Gulf and Oaxaca (Coixtlahuaca, c. 1458) and the first flower wars, '
      'until Axayacatl\'s accession (1469).', '自战胜阿斯卡波察尔科（1428年）起：同盟之建立，征服盆地与莫雷洛斯，蒙特祖马一世征至海湾与瓦哈卡（科伊斯特拉瓦卡，约1458年）及最初之“花之战争”，'
      '至阿哈亚卡特尔即位（1469年）止。'),
    P(1469, 1502, 'Axayacatl, Tizoc and Ahuitzotl', '阿哈亚卡特尔、蒂索克与阿维特索特尔', 'From Axayacatl (1469): the annexation of Tlatelolco (1473), the '
      'defeat by the Purépecha (1479), Tizoc\'s short reign and Ahuitzotl\'s conquests to Soconusco and the Guatemalan border, until his death in the '
      'flood (1502).', '自阿哈亚卡特尔（1469年）起：吞并特拉特洛尔科（1473年），败于普雷佩查（1479年），蒂索克之短暂在位与阿维特索特尔征至索科努斯科与危地马拉边境，至其死于洪水（1502年）止。'),
    P(1502, 1519, 'Moctezuma II', '蒙特祖马二世', 'From Moctezuma II\'s accession (1502): the centralisation of the court, the pressure on Tetzcoco '
      '(Cacamatzin\'s election, 1515–1516), the wars with Tlaxcallan and the vassalage of the Kʼicheʼ (1510), until Cortés landed (1519).',
      '自蒙特祖马二世即位（1502年）起：宫廷之集权，对特斯科科之压力（卡卡马钦之推举，1515—1516年），对特拉斯卡兰之战与基切之称臣（1510年），至科尔特斯登陆（1519年）止。'),
    P(1519, 1521, 'The Spanish conquest', '西班牙征服', 'From Cortés\'s landing and entry into Tenochtitlan (1519): Moctezuma II\'s captivity and death, '
      'the Noche Triste, Cuitláhuac\'s defence and the smallpox, the siege, until the fall of the city (13 August 1521).',
      '自科尔特斯登陆并入特诺奇蒂特兰（1519年）起：蒙特祖马二世被俘而死，“悲伤之夜”，奎特拉瓦克之守与天花，围城，至城陷（1521年8月13日）止。',
      short=('the Spanish conquest is a mandatory boundary (the end of the polity follows within two years)', '西班牙征服为强制分界（两年内政权终结）'))],
    source=CM_, reason='four phases (A.3): Itzcoatl and Moctezuma I, the expansion, Moctezuma II, the conquest')

# ------------------------------------------------------------------ 3. new polities (D5–D19)
t = TB(1519, 'the Spanish accounts of the Basin', '西班牙人对盆地之记述')
AZC = NEW(dict(evidence_tier='B', name_en='Azcapotzalco', name_zh='阿斯卡波察尔科', qualifier_en='Tepanec kingdom', qualifier_zh='特帕内克王国',
               founder_en='Tezozomoc', founder_zh='特索索莫克', present_day_codes='MEX', enwiki='Azcapotzalco (altepetl)', wikidata='Q796651'),
    [SPAN(1367, 1428, CA, XA, PB, CM_,
        R1[0] + 'The Tepanec altepetl of Azcapotzalco on the western shore of Lake Texcoco (S356 C018; D5 a). The stored start is the accession of '
        'Tezozomoc in the year Five Reed (1367; D5 b: 1353; others give Eight Rabbit, 1370). Nominal start: 995 (the founding by Chichimecs in '
        'Chimalpahin; Acolnahuacatl and the earlier lords are not entered). F3: Tezozomoc made Tenochtitlan, Tlatelolco and the Acolhua towns '
        'tributaries, conquered Culhuacan (1377) and Xaltocan (c. 1395), installed his sons in Tlatelolco, Tlacopan, Coyoacan and other altepetl and '
        'took Tetzcoco (1418), controlling "at least 40 altépetl" and from 1414–1418 "the entire Valley of Mexico". Ends 1428: Maxtla, who had '
        'seized the throne from his brother Tayatzin (1426), was defeated by Tenochtitlan, Tetzcoco and Tlacopan, Azcapotzalco was sacked and Maxtla '
        'killed; the Triple Alliance (P00707) took its place. No state continued. ' + t[0],
        R1[1] + '特斯科科湖西岸特帕内克人之城邦阿斯卡波察尔科（S356 C018；D5 a）。所存起始为特索索莫克于“五芦苇”年（1367年）即位（D5 b：1353年；另说“八兔”年，1370年）。'
        '名义起始：995年（奇马尔帕因所载奇奇梅克人建城；阿科尔纳瓦卡特尔及更早之领主不予收录）。F3：特索索莫克使特诺奇蒂特兰、特拉特洛尔科与阿科尔瓦诸镇纳贡，征服库尔瓦坎（1377年）'
        '与哈尔托坎（约1395年），立诸子于特拉特洛尔科、特拉科潘、科约阿坎等城邦，并取特斯科科（1418年），控制“至少四十个城邦”，1414—1418年间“全墨西哥谷地”。1428年终：'
        '自其兄塔亚钦手中夺位（1426年）之马克斯特拉为特诺奇蒂特兰、特斯科科与特拉科潘所败，阿斯卡波察尔科遭洗劫，马克斯特拉被杀；三方同盟（P00707）取而代之。国家未延续。' + t[1])],
    [P(1367, 1414, 'Tezozomoc\'s rise', '特索索莫克之崛起', 'From Tezozomoc\'s accession (1367): the Mexica as tributaries and mercenaries, the conquest of '
       'Culhuacan (1377) and Xaltocan (c. 1395), his sons installed in the lakeside altepetl, until the war with Tetzcoco (1414).',
       '自特索索莫克即位（1367年）起：墨西加人为纳贡者与佣兵，征服库尔瓦坎（1377年）与哈尔托坎（约1395年），立诸子于湖畔诸城邦，至与特斯科科开战（1414年）止。'),
     P(1414, 1428, 'The Tepanec hegemony and Maxtla', '特帕内克霸权与马克斯特拉', 'From the war with Tetzcoco (1414): the conquest of Tetzcoco and the death '
       'of Ixtlilxochitl I (1418), the whole Basin under Azcapotzalco, Tezozomoc\'s death (1426), Maxtla\'s usurpation and the murder of Chimalpopoca, '
       'until the Tepanec War and the sack (1428).', '自与特斯科科开战（1414年）起：征服特斯科科，伊斯特利尔索奇特尔一世之死（1418年），全盆地归阿斯卡波察尔科，特索索莫克之死（1426年），'
       '马克斯特拉篡位与奇马尔波波卡被害，至特帕内克战争与洗劫（1428年）止。')], CM_)

t = TB(1522, 'the Spanish conquest of the coast', '西班牙人征服海岸')
TUT = NEW(dict(evidence_tier='B', name_en='Tututepec', name_zh='图图特佩克', qualifier_en='Mixtec kingdom', qualifier_zh='米斯特克王国',
               founder_en='Eight Deer Jaguar Claw', founder_zh='八鹿美洲豹爪', present_day_codes='MEX', enwiki='Tututepec', wikidata='Q1189077'),
    [SPAN(1083, 1522, XA, XA, PB, OX_,
        R1[0] + 'The Mixtec kingdom of Yucu Dzaa on the lower Río Verde, "the capital of a tributary Mixtec empire" (S356 C012; D6 a). Traditional '
        '(nominal) start: 1083, when Eight Deer Jaguar Claw founded the city in the Codices Bodley, Nuttall and Colombino-Becker (the stored start; '
        'D6 b: c. 1100, the start of the Late Postclassic city in the archaeology). F3: Eight Deer conquered dozens of coastal towns and in 1097 '
        'allied with the Toltec Four Jaguar to take Tilantongo; his murderer Four Wind held Tututepec to 1164; the city drops from the record until the '
        'Relaciones geográficas, while the archaeology shows it growing through the Late Postclassic to 21.85 km² and an empire of more than 25,000 '
        'km², with governors left in conquered towns (Huatulco, Jamiltepec, Juquila, Huamelula). It resisted the Triple Alliance through proxy wars '
        'and was never conquered by it (V1–V3). Ends 1522: Pedro de Alvarado took the city by 4 March 1522 and captured its ruler Coaxintecuhtli, who '
        'died in captivity. No state continued. ' + t[0],
        R1[1] + '下里奥韦尔德之米斯特克王国尤库萨，“纳贡制米斯特克帝国之都”（S356 C012；D6 a）。传统（名义）起始：1083年，博德利、努塔尔与科隆比诺—贝克尔抄本载八鹿美洲豹爪建城'
        '（即所存起始；D6 b：约1100年，考古所见后古典晚期城市之始）。F3：八鹿征服沿海数十镇，1097年与托尔特克之四美洲豹结盟取蒂兰通戈；杀其者四风据图图特佩克至1164年；此后城市不见于记载，'
        '至《地理纪事》方复见，而考古显示其于后古典晚期持续扩展至21.85平方公里、帝国逾二万五千平方公里，于所征服诸镇（瓦图尔科、哈米尔特佩克、胡基拉、瓦梅卢拉）留驻总督。'
        '以代理战争抵御三方同盟，未被其征服（V1—V3）。1522年终：佩德罗·德阿尔瓦拉多于1522年3月4日前取城，俘其统治者科阿辛特库特利，后者死于羁押。国家未延续。' + t[1])],
    [P(1083, 1115, 'Eight Deer\'s foundation', '八鹿之建国', 'From the founding of Tututepec (1083): Eight Deer\'s conquests on the coast, the Toltec '
       'alliance (1097) and the conquest of Tilantongo, until his death (1115).', '自图图特佩克之建立（1083年）起：八鹿征服海岸，与托尔特克结盟（1097年）并征服蒂兰通戈，至其死（1115年）止。'),
     P(1115, 1458, 'The coastal kingdom', '沿海王国', 'From Four Wind (1115): the kingdom of the codices\' later generations and the growth of the city '
       'known from archaeology, until the Triple Alliance entered Oaxaca (c. 1458).', '自四风（1115年）起：抄本后世诸代之王国与考古所见之城市扩展，至三方同盟进入瓦哈卡（约1458年）止。'),
     P(1458, 1522, 'Tututepec against the Triple Alliance', '图图特佩克对抗三方同盟', 'From the Aztec advance into Oaxaca (c. 1458): the empire of over '
       '25,000 km², the proxy wars at Coatlan and Yanhuitlan and the neutral market at Putla, until Alvarado\'s conquest (1522).',
       '自阿兹特克进入瓦哈卡（约1458年）起：逾二万五千平方公里之帝国，在科阿特兰与扬维特兰之代理战争及普特拉之中立集市，至阿尔瓦拉多之征服（1522年）止。')], OX_)

t = TB(1519, 'the Spanish accounts of the Basin', '西班牙人对盆地之记述')
TEX = NEW(dict(evidence_tier='B', name_en='Acolhuacan', name_zh='阿科尔瓦坎', qualifier_en='Tetzcoco to 1418', qualifier_zh='至1418年之特斯科科',
               founder_en='Quinatzin', founder_zh='基纳钦', present_day_codes='MEX', enwiki='Tetzcoco (altepetl)', wikidata='Q2047652'),
    [SPAN(1337, 1418, CA, XA, DP, CM_,
        R1[0] + 'The Acolhua domain of Tetzcoco in the eastern Basin of Mexico, before the Triple Alliance (S356 C013; Cliopatria "Texcoco"; D7 a). The '
        'stored start is c. 1337, when the Acolhua, with Tepanec help, expelled the Chichimecs from Tetzcoco and made it their capital in place of '
        'Coatlinchan. Nominal start: 1298 (Quinatzin\'s accession; Alva Ixtlilxóchitl\'s list goes back to Xolotl, 1115). F3: Techotlalatzin "was able '
        'to build a small Acolhua-dominated domain on the eastern side of Lake Texcoco" over Coatlinchan, Huexotla and the other Acolhua altepetl '
        '(Offner\'s "empire of Techotlalatzin"), and Ixtlilxochitl I took the title chichimecatecuhtli in 1414; the domain paid tribute to '
        'Azcapotzalco at times, which does not break the span while it kept its own succession and war (V1–V3; the Rus model, S30; D7 b: `filter`). '
        'Ends 1418: Tezozomoc conquered Tetzcoco, Ixtlilxochitl I was killed and Tezozomoc appointed Yancuiltzin and Tochpilli as co-rulers under '
        'Tepanec suzerainty (V1; X1582). Nominal end: 1521 (the house returned in 1431 under Nezahualcoyotl as a member of the Triple Alliance, '
        'R2 a, X1582, and ruled as Spanish governors to 1564). ' + t[0],
        R1[1] + '三方同盟前墨西哥盆地东部特斯科科之阿科尔瓦领地（S356 C013；Cliopatria“Texcoco”；D7 a）。所存起始为约1337年，是年阿科尔瓦人借特帕内克之助逐奇奇梅克人出特斯科科，'
        '以之代科阿特林钱为都。名义起始：1298年（基纳钦即位；阿尔瓦·伊斯特利尔索奇特尔之王表上溯至肖洛特尔，1115年）。F3：特乔特拉拉钦“得以在特斯科科湖东岸建立一个阿科尔瓦人主导之小领地”，'
        '统辖科阿特林钱、韦霍特拉等阿科尔瓦城邦（奥夫纳所谓“特乔特拉拉钦之帝国”），伊斯特利尔索奇特尔一世于1414年称“奇奇梅克之主”；领地时向阿斯卡波察尔科纳贡，只要保有自身继承与战争即不中断存续'
        '（V1—V3；罗斯模式，S30；D7 b：`filter`）。1418年终：特索索莫克征服特斯科科，伊斯特利尔索奇特尔一世被杀，特索索莫克任命扬奎尔钦与托奇皮利在特帕内克宗主权下共治（V1；X1582）。'
        '名义终止：1521年（该家族于1431年在内萨瓦尔科约特尔治下复归，为三方同盟成员，R2 a，X1582，并以西班牙之总督身份统治至1564年）。' + t[1])],
    [P(1337, 1418, 'The Acolhua domain of Tetzcoco', '特斯科科之阿科尔瓦领地', 'One phase: from the move of the Acolhua capital to Tetzcoco (c. 1337): '
       'Quinatzin, Techotlalatzin\'s domain over the Acolhua altepetl and the adoption of Nahuatl, Ixtlilxochitl I\'s claim to the Chichimec title and '
       'the war with Azcapotzalco (1414), until the conquest (1418).', '单一阶段：自阿科尔瓦都城迁至特斯科科（约1337年）起：基纳钦，特乔特拉拉钦统辖阿科尔瓦诸城邦并采纳纳瓦特尔语，'
       '伊斯特利尔索奇特尔一世自称奇奇梅克之主及对阿斯卡波察尔科之战（1414年），至被征服（1418年）止。')], CM_)

t = TB(1519, 'the Spanish accounts of the Basin', '西班牙人对盆地之记述')
CUL = NEW(dict(evidence_tier='B', name_en='Culhuacan', name_zh='库尔瓦坎', founder_en='', founder_zh='', present_day_codes='MEX',
               enwiki='Colhuacan (altepetl)', wikidata='Q11680795'),
    [SPAN(1281, 1377, CA, XA, DP, CM_,
        R1[0] + 'The Culhua altepetl on Lake Xochimilco, by tradition the first Toltec city and the first to call its ruler tlatoani (S356 C013; D8 a). The '
        'stored start is Coxcoxtli\'s accession (1281), the first ruler under whom the hegemony is datable: in 1299 he helped expel the Mexica from '
        'Chapultepec and made them vassals at Tizaapan. Nominal start: 717 (Huehue Topiltzin Nauhyotzin, the first of the traditional list in '
        'Chimalpahin; the Chichimec dynasty from 1186). F3: the Culhua "subjugated a number of towns including Ocuilan, Malinalco, Xochimilco and '
        'Cuitlahuac" and kept their prestige "until the mid-14th century"; the Mexica served them as mercenaries. Ends 1377: Azcapotzalco subdued '
        'Culhuacan, largely with Mexica troops, and many Culhua fled (D8 b: `filter`). Nominal end: 1521 (the dynasty went on as tributaries of '
        'Azcapotzalco and then of the Triple Alliance, whose tlatoani Itzcoatl took the title "Ruler of the Culhua", to Tezozomoctli, 1482–1521). ' + t[0],
        R1[1] + '霍奇米尔科湖畔之库尔瓦城邦，传统上为第一座托尔特克城市，亦为首个称其统治者为特拉托阿尼之城邦（S356 C013；D8 a）。所存起始为科斯科斯特利即位（1281年），其霸权自此可考：'
        '1299年助逐墨西加人出查普尔特佩克，并使之为蒂萨阿潘之附庸。名义起始：717年（奇马尔帕因所载传统王表之首，老托皮尔钦·瑙约钦；奇奇梅克王朝自1186年）。F3：库尔瓦人“征服了包括奥奎兰、'
        '马利纳尔科、霍奇米尔科与奎特拉瓦克在内之若干城镇”，其威望保持“至14世纪中叶”；墨西加人为其佣兵。1377年终：阿斯卡波察尔科主要借墨西加之军征服库尔瓦坎，众多库尔瓦人出逃（D8 b：`filter`）。'
        '名义终止：1521年（王朝作为阿斯卡波察尔科及其后三方同盟之纳贡者延续，三方同盟之特拉托阿尼伊茨科阿特尔取“库尔瓦之主”称号，至特索索莫克特利，1482—1521年）。' + t[1])],
    [P(1281, 1377, 'The Culhua hegemony', '库尔瓦霸权', 'One phase: from Coxcoxtli (1281): the Mexica as vassals at Tizaapan (1299), the subject towns of '
       'the southern lakes, the war of 1323 and the Culhua lineage of Acamapichtli, until the Tepanec conquest (1377).', '单一阶段：自科斯科斯特利（1281年）起：'
       '墨西加人为蒂萨阿潘之附庸（1299年），南部湖区之属镇，1323年之战与阿卡马皮奇特利之库尔瓦血统，至特帕内克之征服（1377年）止。')], CM_)

t = TB(1519, 'Cortés\'s second letter and Bernal Díaz', '科尔特斯第二封信与贝尔纳尔·迪亚斯')
TLX = NEW(dict(evidence_tier='B', name_en='Tlaxcallan', name_zh='特拉斯卡兰', founder_en='Culhuatecuhtli Quanex', founder_zh='库尔瓦特库特利·夸内克斯',
               present_day_codes='MEX', enwiki='Tlaxcala (Nahua state)', wikidata='Q614072'),
    [SPAN(1348, 1521, CA, XA, PB, CM_,
        R1[0] + 'The confederation of the four altepetl of Tlaxcallan (Tepeticpac, Ocotelulco, Tizatlán, Quiahuiztlan) in the Puebla–Tlaxcala valley, '
        'governed by "a council of between 50 and 200 chief political officials" with the four tlatoque (I5 v1.12 step 1; S356 C013; D9 a). '
        'Traditional (nominal) start: 1348, when the Teochichimec under Culhuatecuhtli Quanex founded Tepeticpac, his brother Teyohualminqui '
        'founding Ocotelulco (the stored start). F3: the confederation held the towns of the valley, settled Otomi refugees on its frontier and '
        'counted Cholula among its allies until 1517. Surrounded by the Triple Alliance, it was "never conquered by the Aztec Empire" but fought the '
        'flower wars and suffered a trade embargo from the reign of Moctezuma I (V1–V3). It allied with Cortés in September 1519 and supplied the '
        'largest contingent against Tenochtitlan. Ends 1521: with the fall of Tenochtitlan Tlaxcallan passed under Spanish rule as a privileged '
        'province of New Spain; Cortés had already hanged Xicotencatl the Younger, condemned by the council, in April 1521 (D9 b: 1519, the oath of '
        'vassalage). Nominal end: 1545 (the four señoríos recognised by the corregidor Gómez de Santillán, and the cabildo of the four lords). ' + t[0],
        R1[1] + '普埃布拉—特拉斯卡拉谷地特拉斯卡兰四城邦（特佩蒂克帕克、奥科特卢尔科、蒂萨特兰、基亚维斯特兰）之联盟，由“五十至二百名主要官员组成之议会”与四位特拉托阿尼共治'
        '（I5 v1.12第一步；S356 C013；D9 a）。传统（名义）起始：1348年，库尔瓦特库特利·夸内克斯率特奥奇奇梅克人建特佩蒂克帕克，其弟特约瓦尔明基建奥科特卢尔科（即所存起始）。'
        'F3：联盟统辖谷地诸镇，于边地安置奥托米难民，并以乔卢拉为盟邦至1517年。为三方同盟所包围，“从未为阿兹特克帝国所征服”，然自蒙特祖马一世起与之进行“花之战争”并遭贸易封锁（V1—V3）。'
        '1519年9月与科尔特斯结盟，为攻特诺奇蒂特兰提供最大之兵力。1521年终：随特诺奇蒂特兰陷落，特拉斯卡兰作为新西班牙之特权省份归于西班牙统治；1521年4月科尔特斯已绞死为议会所定罪之'
        '小希科滕卡特尔（D9 b：1519年，称臣之誓）。名义终止：1545年（四领主国为地方长官戈麦斯·德桑蒂利安所承认，及四领主之市政会）。' + t[1])],
    [P(1348, 1440, 'The four altepetl', '四城邦', 'From the founding of Tepeticpac (1348): Ocotelulco, Tizatlán and Quiahuiztlan, the council of '
       'teteuctin and the conquest of the valley, until Moctezuma I\'s accession (1440).', '自特佩蒂克帕克之建立（1348年）起：奥科特卢尔科、蒂萨特兰与基亚维斯特兰，'
       '诸特库特利之议会与征服谷地，至蒙特祖马一世即位（1440年）止。'),
     P(1440, 1521, 'The flower wars and the alliance with Cortés', '“花之战争”与同科尔特斯之结盟', 'From Moctezuma I (1440): the flower wars and the Aztec '
       'embargo, the Otomi refugees from Xaltocan, the alliance with the Spaniards (1519) and the siege of Tenochtitlan, until its fall (1521).',
       '自蒙特祖马一世（1440年）起：“花之战争”与阿兹特克之封锁，来自哈尔托坎之奥托米难民，与西班牙人结盟（1519年）及围攻特诺奇蒂特兰，至其陷落（1521年）止。')], CM_)

t = TB(1521, 'the Zapotec embassy to Cortés', '萨波特克人遣使科尔特斯')
ZAA = NEW(dict(evidence_tier='B', name_en='Zaachila', name_zh='萨阿奇拉', qualifier_en='Zapotec kingdom', qualifier_zh='萨波特克王国',
               founder_en='', founder_zh='', present_day_codes='MEX', enwiki='', wikidata=''),
    [SPAN(1386, 1521, CA, XA, DP, OX_,
        R1[0] + 'The Zapotec kingdom of the Valley of Oaxaca seated at Zaachila (S356 C013; D10 a). Enwiki has no article for the kingdom ("Kingdom of '
        'Zaachila" redirects to the civilisation), so `enwiki` is left blank (S312a). The stored start is the accession of Zaachila I (Six Water, '
        '1386), the first of the five kings of the "house of Zaachila" known from about 1400. Nominal start: 1328 (Five Flower and Three Alligator, '
        'the earlier kings of the Mixtec genealogies; the city "began to grow in power to dominate much of the surrounding valley" late in the 13th '
        'century). F3: Zaachila II "defeated the Mixes and other peoples on the road to Tehuantepec", which the Zapotec kings held, with the valley '
        'towns. V1–V3: the Mexica set a garrison at Huaxyacac (1486), but Cosijoeza resisted Ahuitzotl with Mixtec help (1494–1497), held the siege '
        'of Guiengola and made peace by a marriage with Ahuitzotl\'s daughter (D10 b: `filter`). Ends 1521: Cosijoeza submitted to Cortés after the '
        'fall of Tenochtitlan and his son Cosijopii guided Alvarado through Tehuantepec (1522). Nominal end: 1563 (Cosijopii, baptised Juan Cortés, '
        'ruled Tehuantepec under the Spanish). ' + t[0],
        R1[1] + '都于萨阿奇拉之瓦哈卡谷地萨波特克王国（S356 C013；D10 a）。英文维基无该王国之条目（“Kingdom of Zaachila”重定向至该文明），故`enwiki`留空（S312a）。'
        '所存起始为萨阿奇拉一世（六水，1386年）即位，乃约1400年起可知之“萨阿奇拉家族”五王之首。名义起始：1328年（米斯特克谱系中更早之五花与三鳄二王；13世纪末该城“开始强大，主导周围谷地之大部”）。'
        'F3：萨阿奇拉二世“击败米赫人及通往特万特佩克路上之其他民族”，萨波特克诸王连同谷地诸镇统辖特万特佩克。V1—V3：墨西加人于瓦哈亚卡克驻军（1486年），然科西霍埃萨借米斯特克之助抵御'
        '阿维特索特尔（1494—1497年），坚守吉恩戈拉之围，并以娶阿维特索特尔之女议和（D10 b：`filter`）。1521年终：特诺奇蒂特兰陷落后科西霍埃萨归顺科尔特斯，其子科西霍皮引阿尔瓦拉多经特万特佩克'
        '（1522年）。名义终止：1563年（受洗为胡安·科尔特斯之科西霍皮在西班牙人治下统治特万特佩克）。' + t[1])],
    [P(1386, 1487, 'The house of Zaachila', '萨阿奇拉家族', 'From Zaachila I (1386): the kingdom of the valley, Zaachila II\'s conquests on the road to '
       'Tehuantepec, the wars with the Mixtecs and the Mexica garrison at Huaxyacac, until Cosijoeza\'s accession (1487).', '自萨阿奇拉一世（1386年）起：谷地之王国，'
       '萨阿奇拉二世在通往特万特佩克路上之征服，与米斯特克人之战及墨西加人驻军于瓦哈亚卡克，至科西霍埃萨即位（1487年）止。'),
     P(1487, 1521, 'Cosijoeza', '科西霍埃萨', 'From Cosijoeza (1487): the killing of the Aztec spies (1494), the war with Ahuitzotl and the siege of '
       'Guiengola (1497), the marriage peace and Tehuantepec under Cosijopii, until the submission to Cortés (1521).', '自科西霍埃萨（1487年）起：处死阿兹特克探子（1494年），'
       '对阿维特索特尔之战与吉恩戈拉之围（1497年），联姻之和平及科西霍皮治下之特万特佩克，至归顺科尔特斯（1521年）止。')], OX_)

t = TB(1524, 'Alvarado\'s letters to Cortés', '阿尔瓦拉多致科尔特斯书信')
KIC = NEW(dict(evidence_tier='B', name_en='Kʼicheʼ kingdom', name_zh='基切王国', founder_en='Bʼalam Kitze', founder_zh='巴兰·基切',
               present_day_codes='GTM;MEX', enwiki='Kʼicheʼ kingdom of Qʼumarkaj', wikidata='Q2121220'),
    [SPAN(1225, 1524, CA, XA, PB, MY_,
        'The Kʼicheʼ kingdom of the Guatemalan highlands, from about 1400 seated at Qʼumarkaj (Utatlán) (S356 C015; the highland kingdoms are fewer than '
        '30, so I6 does not apply). Traditional (nominal) start: c. 1225, the conquests of Bʼalam Kitze and the "Kʼicheʼ forefathers" who entered the '
        'highlands from the Gulf coast and founded Jakawitz (the stored start; D12 a; D12 b: c. 1400, the founding of Qʼumarkaj). The rulers (ajpop) '
        'are the generations of the Popol Vuh and the Título de Totonicapán, dated schematically at 25 years. Under Qʼuqʼumatz and Kʼiqʼab (c. '
        '1400–1475) the kingdom ruled the Kaqchikel, Tzʼutujil, Rabinal and Mam and reached Soconusco and the Motagua. In 1510 it accepted vassalage to '
        'the Aztecs, sending tribute and marrying Moctezuma\'s daughters, while keeping its own succession and wars (V1–V3; the Rus model). Ends 1524: '
        'after Tecún Umán\'s defeat near Quetzaltenango Alvarado entered Qʼumarkaj on 7 March 1524 at the lords\' invitation, burned the kings Oxib '
        'Keh and Beleheb Tzi and installed two lesser lords as his puppets; the city was razed and no state continued. ' + t[0],
        '危地马拉高地之基切王国，约1400年起都于库马尔卡赫（乌塔特兰）（S356 C015；高地王国不足三十个，故不适用I6）。传统（名义）起始：约1225年，巴兰·基切与自海湾沿岸进入高地之'
        '“基切先祖”之征服，建贾卡维茨（即所存起始；D12 a；D12 b：约1400年，库马尔卡赫之建立）。诸统治者（阿赫波普）为《波波尔·乌》与《托托尼卡潘契据》所载世代，以每代二十五年程式化纪年。'
        '库库马茨与基卡布时（约1400—1475年）王国统辖卡克奇克尔、楚图希尔、拉比纳尔与马姆，远及索科努斯科与莫塔瓜河。1510年接受阿兹特克之宗主权，纳贡并娶蒙特祖马之女，'
        '然保有自身继承与战争（V1—V3；罗斯模式）。1524年终：特昆·乌曼于克萨尔特南戈附近战败后，阿尔瓦拉多于1524年3月7日应诸领主之邀入库马尔卡赫，焚死奥希布·凯赫与贝莱赫布·齐二王，'
        '立二低级领主为傀儡；城被夷平，国家未延续。' + t[1])],
    [P(1225, 1400, 'Jakawitz and Pismachiʼ', '贾卡维茨与皮斯马奇', 'From Bʼalam Kitze (c. 1225): the conquest of the highlands from Jakawitz, the move to '
       'Pismachiʼ, the revolt of the Ilokʼab and Kʼotuja\'s marriage alliances, until the founding of Qʼumarkaj (c. 1400).', '自巴兰·基切（约1225年）起：'
       '自贾卡维茨征服高地，迁皮斯马奇，伊洛卡布之叛与科图哈之联姻，至库马尔卡赫之建立（约1400年）止。'),
     P(1400, 1475, 'Qʼumarkaj under Qʼuqʼumatz and Kʼiqʼab', '库库马茨与基卡布治下之库马尔卡赫', 'From the founding of Qʼumarkaj (c. 1400): Qʼuqʼumatz\'s '
       'conquests and death against the Kʼoja, Kʼiqʼab\'s campaigns to Soconusco and the Motagua, the revolt of 1470 and the Kaqchikel exodus, until '
       'Kʼiqʼab\'s death (c. 1475).', '自库马尔卡赫之建立（约1400年）起：库库马茨之征服及其战死于科哈，基卡布征至索科努斯科与莫塔瓜河，1470年之叛与卡克奇克尔之出走，至基卡布之死（约1475年）止。'),
     P(1475, 1524, 'The wars with the Kaqchikel', '与卡克奇克尔之战', 'From Kʼiqʼab\'s death (c. 1475): the wars with Iximche and the defeat of c. 1491, '
       'the vassalage to the Aztecs (1510), the smallpox and the Spanish invasion, until the burning of the kings (1524).', '自基卡布之死（约1475年）起：与伊希姆切之战及约1491年之败，'
       '向阿兹特克称臣（1510年），天花与西班牙入侵，至诸王被焚（1524年）止。')], MY_)

t = TB(1524, 'Alvarado\'s letters to Cortés', '阿尔瓦拉多致科尔特斯书信')
KAQ = NEW(dict(evidence_tier='B', name_en='Kaqchikel kingdom', name_zh='卡克奇克尔王国', founder_en='Wuqu-Batzʼ and Hun-Toh', founder_zh='武库·巴茨与胡恩·托',
               present_day_codes='GTM', enwiki='Iximche', wikidata='Q263509'),
    [SPAN(1470, 1524, CA, XA, PB, MY_,
        'The Late Postclassic Kaqchikel kingdom seated at Iximche, under the paired kings Ahpo Sotzʼil and Ahpo Xahil (S356 C024). Enwiki has no article '
        'for the kingdom; "Iximche", the article on its capital, which tells the kingdom\'s history, is linked as the Classic kingdoms link their site '
        'articles (S357). Traditional (nominal) start: c. 1470, when the four lords led the Kaqchikel out of Qʼumarkaj on the day 13 '
        'Iqʼ and founded Iximche (the stored start; the year is placed between 1470 and 1485). Hun-Toh and Wuqu-Batzʼ had received the royal titles '
        'from Kʼiqʼab as his allies; the new kingdom defeated the Kʼicheʼ (c. 1491), crushed the Akahal and Tukuche rebellion (20 May 1493) and was '
        '"still expanding into areas formerly controlled by the Kʼicheʼ" in 1524. Ends 1524: the kings allied with Alvarado, who declared Iximche the '
        'first capital of Guatemala (27 July 1524) and demanded tribute in gold; the Kaqchikel abandoned the city (28 August 1524) and rose against the '
        'Spanish. Nominal end: 1530 (the kings surrendered at the new Spanish capital on 9 May 1530; D13 b would end there). ' + t[0],
        '都于伊希姆切之后古典晚期卡克奇克尔王国，由索齐尔之阿赫波与夏希尔之阿赫波二王共治（S356 C024）。英文维基无该王国之条目；其都城条目“Iximche”叙述王国之历史，'
        '如古典期诸王国链接其遗址条目般链接之（S357）。传统（名义）起始：约1470年，四领主于“十三伊克”日率卡克奇克尔人出库马尔卡赫，建伊希姆切（即所存起始；年份定于1470至1485年间）。'
        '胡恩·托与武库·巴茨作为基卡布之盟友受其王号；新王国击败基切（约1491年），平定阿卡哈尔与图库切之叛（1493年5月20日），至1524年“仍在向原属基切之地扩张”。1524年终：二王与阿尔瓦拉多结盟，'
        '后者宣布伊希姆切为危地马拉首都（1524年7月27日）并索取黄金为贡；卡克奇克尔人弃城（1524年8月28日）而起兵反抗西班牙人。名义终止：1530年（二王于1530年5月9日至新西班牙都城投降；'
        '依D13 b则于此终止）。' + t[1])],
    [P(1470, 1491, 'The founding of Iximche', '伊希姆切之建立', 'From the exodus from Qʼumarkaj (c. 1470): the new capital, the paired kings and the '
       'peace that Kʼiqʼab kept, until the victory over the Kʼicheʼ (c. 1491).', '自出走库马尔卡赫（约1470年）起：新都，二王共治与基卡布所保之和平，至战胜基切（约1491年）止。'),
     P(1491, 1524, 'Oxlahuh-Tzʼiʼ and his successors', '奥斯拉胡·齐及其后继者', 'From the capture of the Kʼicheʼ kings Tepepul and Itzayul (c. 1491): '
       'the rebellion of 1493, the locusts, fire and plague, the embassies to the Aztecs and to Cortés, until the alliance with Alvarado and the '
       'flight from Iximche (1524).', '自俘基切王特佩普尔与伊察尤尔（约1491年）起：1493年之叛，蝗灾、火灾与瘟疫，遣使阿兹特克与科尔特斯，至与阿尔瓦拉多结盟及弃伊希姆切（1524年）止。')], MY_)

t = TB(1524, 'the Spanish conquest of the highlands', '西班牙人征服高地')
CHJ = NEW(dict(evidence_tier='B', name_en='Chajoma kingdom', name_zh='查霍马王国', founder_en='', founder_zh='', present_day_codes='GTM',
               enwiki='', wikidata=''),
    [SPAN(1450, 1524, CA, XA, DP, MY_,
        OC[0] + 'One of the "three principal Postclassic highland kingdoms" (S356 C016; D14 a), of the Kaqchikel-speaking Chajoma (enwiki "Chajoma" is the people\'s article, so `enwiki` is left blank, S312a), covering 900–1000 '
        'km² with 15,000–20,000 people in 15–20 clans. The stored start is c. 1450, when Lajuj Noʼj put down a rebellion of his vassals along the '
        'Motagua and moved the capital from Ochʼal to Saqikʼajol Kaqapek (Mixco Viejo); he ruled to about 1480, and Achi Qʼalel in the early 16th '
        'century (I4: two rulers, the Título de los de San Martín Jilotepeque of 1555). Nominal start: c. 1425 (the earlier capital at Zacualpa, seized '
        'by the Kʼicheʼ about 1425). The Kaqchikel took Chajoma villages for their Kʼicheʼ overlords in the late 15th century, without installing its '
        'kings (V1). Ends 1524: the Spanish conquest of the highlands (D14 b: `i4`). Nominal end: 1526 (the Chajoma revolt and the battle at Ukubʼil). ' + t[0],
        OC[1] + '“三大后古典期高地王国”之一（S356 C016；D14 a），讲卡克奇克尔语之查霍马人之国（英文维基“Chajoma”为该民族之条目，故`enwiki`留空，S312a），九百至一千平方公里，一万五千至二万人，分十五至二十个氏族。所存起始为约1450年，'
        '是年拉胡·诺赫平定其沿莫塔瓜河之附庸之叛，迁都奥查尔至萨基卡霍尔·卡卡佩克（老米斯科）；其在位至约1480年，16世纪初为阿奇·卡莱尔（I4：二君，1555年之《圣马丁希洛特佩克契据》）。'
        '名义起始：约1425年（更早之都城萨夸尔帕，约1425年为基切所夺）。15世纪末卡克奇克尔人为其基切宗主夺取查霍马村落，然未扶立其王（V1）。1524年终：西班牙征服高地（D14 b：`i4`）。'
        '名义终止：1526年（查霍马之叛与乌库比尔之战）。' + t[1])],
    [P(1450, 1524, 'Lajuj Noʼj and his successors', '拉胡·诺赫及其后继者', 'One phase: from the Motagua rebellion and the new capital (c. 1450): Lajuj '
       'Noʼj, the alliance and the war with the Kaqchikel, Achi Qʼalel, until the Spanish conquest (1524).', '单一阶段：自莫塔瓜河之叛与新都（约1450年）起：拉胡·诺赫，'
       '与卡克奇克尔之结盟与战争，阿奇·卡莱尔，至西班牙征服（1524年）止。')], MY_)

t = TA(1525, 'Cortés\'s fifth letter, on his meeting with the Kan Ekʼ', '科尔特斯第五封信所载与坎·埃克之会见')
ITZ = NEW(dict(evidence_tier='A', name_en='Itza kingdom', name_zh='伊察王国', qualifier_en='Nojpetén', qualifier_zh='诺赫佩滕', founder_en='',
               founder_zh='', present_day_codes='GTM;MEX;BLZ', enwiki='Peten Itza kingdom', wikidata='Q18387824'),
    [SPAN(1450, 1697, CA, XA, PB, MY_,
        'The kingdom of the Itza on Lake Petén Itzá, seated on the island of Nojpetén under kings titled Kan Ekʼ with a council of lords (S356 C021; '
        'Cliopatria "Itza Mayans"). The stored start is c. 1450, when the Itza, who traced their origin to Chichen Itza, are placed in the lake basin '
        'after the fall of Mayapan (D16 a). Traditional (nominal) start: 1194 (the flight of the Itza from Chichen Itza to Tayasal in the chronicles; '
        'D16 b). Cortés met the Kan Ekʼ on the north shore on 13 March 1525; the Franciscans Fuensalida and Orbita visited in 1618 and 1619 and were '
        'expelled; the Itza destroyed Mirones\'s force (1622–1624) and fought the Kowoj, who sacked Nojpetén in 1696. Ends 1697: Martín de Ursúa '
        'stormed Nojpetén on 13 March 1697, the Kan Ekʼ was captured and taken to Santiago de Guatemala, where he died under house arrest; "the last '
        'independent and unconquered native kingdom in the Americas". Itza resistance in the forests continued for '
        'years, but no state continued. ' + t[0],
        '佩滕伊察湖之伊察王国，都于诺赫佩滕岛，诸王号坎·埃克，并有领主议会（S356 C021；Cliopatria“Itza Mayans”）。所存起始为约1450年，自称源于奇琴伊察之伊察人于玛雅潘陷落后见于湖区（D16 a）。'
        '传统（名义）起始：1194年（编年史所载伊察人自奇琴伊察逃至塔亚萨尔；D16 b）。1525年3月13日科尔特斯于北岸会见坎·埃克；1618与1619年方济各会士富恩萨利达与奥尔维塔来访而被逐；'
        '伊察人歼灭米罗内斯之军（1622—1624年），并与科沃赫人交战，后者于1696年劫掠诺赫佩滕。1697年终：马丁·德乌尔苏亚于1697年3月13日攻取诺赫佩滕，坎·埃克被俘并押至危地马拉圣地亚哥，'
        '于软禁中去世；“美洲最后一个独立且未被征服之原住民王国”。伊察人在森林中之抵抗持续数年，然国家未延续。' + t[1])],
    [P(1450, 1525, 'The Itza on Lake Petén Itzá', '佩滕伊察湖之伊察人', 'From the settlement of the lake basin after the fall of Mayapan (c. 1450): the '
       'island capital, the Kan Ekʼ line and the rivalry with the Kowoj, until Cortés\'s visit (1525).', '自玛雅潘陷落后定居湖区（约1450年）起：岛都，坎·埃克王系与科沃赫之争，'
       '至科尔特斯来访（1525年）止。'),
     P(1525, 1695, 'The independent kingdom', '独立王国', 'From Cortés\'s visit (1525): a century without Spanish contact, the Franciscan missions of '
       '1618–1619, the destruction of Delgado\'s party and Mirones\'s force (1622–1624), until Avendaño\'s mission and Ursúa\'s road (1695).',
       '自科尔特斯来访（1525年）起：一个世纪未与西班牙人接触，1618—1619年之方济各会传教，歼灭德尔加多一行与米罗内斯之军（1622—1624年），至阿文达尼奥之传教与乌尔苏亚之道路（1695年）止。',
       long=('the record between Cortés\'s visit and the missions of 1618 is empty, and no datable turning point divides the century before 1695', '科尔特斯来访与1618年传教之间记载空白，1695年前之百年无可据以分期之转折')),
     P(1695, 1697, 'Ajaw Kan Ekʼ and the conquest', '阿哈乌·坎·埃克与征服', 'From Avendaño\'s visit and the embassy to Mérida (1695): the attack on '
       'Zubiaur, the Kowoj sack of Nojpetén (1696), until Ursúa\'s assault (13 March 1697).', '自阿文达尼奥来访与遣使梅里达（1695年）起：袭击苏比奥尔，科沃赫劫掠诺赫佩滕（1696年），'
       '至乌尔苏亚之攻击（1697年3月13日）止。', short=('the Spanish entry and the conquest are a mandatory boundary (the end follows within two years)', '西班牙之进入与征服为强制分界（两年内终结）'))], MY_)

t = TB(1517, 'the Spanish landings on the coast of Yucatán', '西班牙人登陆尤卡坦海岸')
MAN = NEW(dict(evidence_tier='B', name_en='Maní', name_zh='马尼', qualifier_en='Tutul Xiu', qualifier_zh='图图尔·修', founder_en='Ah Xiu Xupan',
               founder_zh='阿·修·修潘', present_day_codes='MEX', enwiki='Tutul-Xiu', wikidata='Q3915811'),
    [SPAN(1441, 1542, XA, XA, PB, MY_,
        OC[0] + 'The kuchkabal of the Xiu with its capital at Maní in central Yucatán, under a halach uinik over the batabob of its towns (S356 C020; D17 a; '
        'the kuchkabalob are fewer than 30, so I6 does not apply). Traditional (nominal) start: 1441, when Ah Xiu Xupan led the revolt that destroyed '
        'the Cocom and Mayapan and the Xiu settled at Maní (the stored start). The province conquered Calotmul and warred with Sotuta and Hocabá; in '
        '1536 the Cocom killed the Xiu embassy at Otzmal, including Ah Dzun Xiu. Ends 1542: the lord Tutul Xiu (Ah Kukum Xiu) came to Montejo the '
        'Younger at Tʼho on 23 January 1542 and submitted to Spain, and his alliance carried the western provinces into Spanish rule (the act and the '
        'founding of Mérida in the same year; the S297 R3 a reading). Nominal end: 1557 (the Maní land treaty under the Xiu as Spanish governors). ' + t[0],
        OC[1] + '尤卡坦中部修氏之库奇卡巴尔，都于马尼，由哈拉赫·乌伊尼克统辖其诸镇之巴塔布（S356 C020；D17 a；库奇卡巴尔不足三十个，故不适用I6）。传统（名义）起始：1441年，'
        '阿·修·修潘率众起事，覆灭科科姆氏与玛雅潘，修氏定居马尼（即所存起始）。该省征服卡洛特穆尔，并与索图塔、奥卡瓦交战；1536年科科姆氏于奥茨马尔杀修氏使团，阿·尊·修在内。1542年终：'
        '图图尔·修领主（阿·库库姆·修）于1542年1月23日至特霍谒见小蒙特霍并归顺西班牙，其结盟使西部诸省归于西班牙统治（归顺之举与同年梅里达之建立；S297 R3 a之解读）。'
        '名义终止：1557年（修氏任西班牙总督时之马尼土地条约）。' + t[1])],
    [P(1441, 1542, 'The kuchkabal of the Xiu', '修氏之库奇卡巴尔', 'One phase: from the fall of Mayapan (1441): the Xiu at Maní, the wars with the Cocom '
       'of Sotuta, the conquest of Calotmul, the Otzmal massacre (1536), until the submission to Montejo (1542).', '单一阶段：自玛雅潘陷落（1441年）起：修氏驻马尼，'
       '与索图塔科科姆氏之战，征服卡洛特穆尔，奥茨马尔屠杀（1536年），至归顺蒙特霍（1542年）止。')], MY_)

t = TB(1527, 'Montejo\'s first entry into Yucatán', '蒙特霍首次进入尤卡坦')
AKC = NEW(dict(evidence_tier='B', name_en='Ah Kin Chel', name_zh='阿金切尔', founder_en='Mo-Chel', founder_zh='莫·切尔', present_day_codes='MEX',
               enwiki='Ah Kin Chel', wikidata='Q4694872'),
    [SPAN(1441, 1542, XA, XA, PB, MY_,
        OC[0] + 'The kuchkabal of the Chel family with its capital at Tecoh near Izamal, under a halach uinik over the batabob of its towns (S356 C020; '
        'D17 a). Traditional (nominal) start: 1441, when Mo-Chel, son-in-law of a priest of Mayapan, founded the state at Tecoh as the league fell (the '
        'stored start). The Chel family ruled it throughout; Namux Chel, the last ruler, was in power when Francisco de Montejo passed through in 1527 '
        '(I4: two rulers). Ends 1542: the Chel joined the Xiu in submitting to Montejo the Younger at the founding of Mérida (1542); no state '
        'continued. ' + t[0],
        OC[1] + '切尔家族之库奇卡巴尔，都于伊萨马尔附近之特科赫，由哈拉赫·乌伊尼克统辖其诸镇之巴塔布（S356 C020；D17 a）。传统（名义）起始：1441年，玛雅潘祭司之婿莫·切尔于联盟崩溃时'
        '在特科赫立国（即所存起始）。切尔家族始终统治之；末代统治者纳穆什·切尔于1527年弗朗西斯科·德蒙特霍过境时在位（I4：二君）。1542年终：切尔氏随修氏于梅里达建城时归顺小蒙特霍（1542年）；'
        '国家未延续。' + t[1])],
    [P(1441, 1542, 'The kuchkabal of the Chel', '切尔氏之库奇卡巴尔', 'One phase: from Mo-Chel\'s foundation at Tecoh (1441): the Chel halach uinik over '
       'Izamal and the northern towns, the wars with Cupul and Chikinchel, Namux Chel and Montejo\'s passage (1527), until the submission (1542).',
       '单一阶段：自莫·切尔于特科赫立国（1441年）起：切尔氏哈拉赫·乌伊尼克统辖伊萨马尔与北部诸镇，与库普尔、奇金切尔之战，纳穆什·切尔与蒙特霍过境（1527年），至归顺（1542年）止。')], MY_)

t = TA(1699, 'the account of the Englishman "M. W."', '英国人“M. W.”之记述')
MSQ = NEW(dict(evidence_tier='A', name_en='Mosquito Kingdom', name_zh='莫斯基托王国', founder_en='Oldman', founder_zh='老人王',
               present_day_codes='NIC;HND', enwiki='', wikidata=''),
    [SPAN(1655, 1749, CA, XA, PB, MQ_,
        'The kingdom of the Miskito on the Caribbean coast of Nicaragua and Honduras, with its seat at Sandy Bay near Cape Gracias a Dios (S356 C029; '
        'handed over by G17, S345 §8). Enwiki has no article for the kingdom ("Miskito Kingdom" redirects to the region "Mosquito Coast"), so `enwiki` '
        'is left blank (S312a). The stored start is c. 1655, from which Olien traces the line of kings: Oldman, who had received a commission from '
        'the governor of Jamaica "to kindly use and relieve such straggling Englishmen". Nominal start: 1625 (Oldman\'s reign in some accounts; '
        'WorldStatesmen dates the kingdom from 1661). I1: one king over the Miskito communities with hereditary governors and generals in the south and '
        'north (Olien 1998). V1: from Jeremy I, who placed himself under English protection in Jamaica (February 1688), every king was confirmed by a '
        'certificate of the governor of Jamaica; the line stayed in one kin group, so this is investiture, not appointment. The formal agreement of '
        '25 June 1720 bound the king to send men against the Jamaican maroons. Ends 1749: Britain declared a protectorate (16 March 1740) and from 1749 '
        'a superintendent at Black River governed the shore settlements (the S297 R3 a reading: the first act on the treaty); the kings kept their '
        'internal rule, a dependency gap (§3.3a; A0900). ' + t[0],
        '尼加拉瓜与洪都拉斯加勒比海岸米斯基托人之王国，驻格拉西亚斯—阿迪奥斯角附近之桑迪湾（S356 C029；自G17移交，S345 §8）。英文维基无该王国之条目（“Miskito Kingdom”重定向至地区条目'
        '“Mosquito Coast”），故`enwiki`留空（S312a）。所存起始为约1655年，奥利恩自此追溯王系：老人王，曾受牙买加总督委任“善待并救助流落之英国人”。名义起始：1625年（一些记述中老人王之在位；'
        'WorldStatesmen定王国始于1661年）。I1：一王统辖米斯基托诸社群，南北各有世袭之总督与将军（奥利恩1998年）。V1：自杰里米一世于牙买加置身英国保护之下（1688年2月）起，每位国王皆由牙买加总督颁证确认；'
        '王系始终出自同一亲族，故属册封而非任命。1720年6月25日之正式协定约定国王出兵追剿牙买加逃奴。1749年终：英国宣布保护（1740年3月16日），1749年起黑河之监督官治理海岸定居点'
        '（S297 R3 a之解读：首次依条约行事）；诸王保有内政，属依附中断（§3.3a；A0900）。' + t[1], tag=True),
     SPAN(1787, 1844, XA, XA, PB, MQ_,
        'After a dependency gap (1749–1787: the British protectorate under the superintendent of the Black River settlements, A0900), the kingdom resumed '
        'when Britain evacuated the shore under the Mosquito Convention (14 July 1786, ratified 1 September 1786) and recognised Spanish sovereignty, '
        'which Spain could not enforce: its settlements at Río Tinto, Cape Gracias a Dios and the mouth of the San Juan were given up by 1800. ' + TAG[0] +
        'The same line ruled: George II Augustus (from 1776), the regent Stephen, George III Frederick Augustus and Robert Charles Frederick, who '
        'granted the Poyais lands and was crowned at Belize. Ends 1844: after Macdonald\'s British-led regency (1841–1843), Britain re-established the '
        'protectorate under the governor of Jamaica (9 April 1844) with an agent at Bluefields (D19 a; D19 b: 1841). Nominal end: 1894 (George IV under '
        'the protectorate to 1860, then the hereditary chiefs of the Mosquito Reserve under Nicaraguan sovereignty from 12 September 1861 until its '
        'abolition on 7 August 1894; B5).',
        '经依附中断（1749—1787年：黑河定居点监督官治下之英国保护，A0900）后，英国依《莫斯基托协定》（1786年7月14日签订，9月1日批准）撤离海岸并承认西班牙之主权，然西班牙无力实施：'
        '其于里奥廷托、格拉西亚斯—阿迪奥斯角与圣胡安河口之定居点至1800年尽弃，王国遂恢复。' + TAG[1] + '同一王系统治：乔治二世·奥古斯都（自1776年），摄政斯蒂芬，乔治三世·弗雷德里克·奥古斯都'
        '与罗伯特·查尔斯·弗雷德里克，后者授出波亚伊斯之地并于伯利兹加冕。1844年终：麦克唐纳之英人主导摄政（1841—1843年）后，英国于1844年4月9日在牙买加总督之下重建保护，派代表驻布卢菲尔兹'
        '（D19 a；D19 b：1841年）。名义终止：1894年（乔治四世在保护下至1860年，其后自1861年9月12日起为尼加拉瓜主权下莫斯基托保留地之世袭酋长，至1894年8月7日保留地废除；B5）。', tag=False)],
    [P(1655, 1720, 'Oldman and Jeremy I', '老人王与杰里米一世', 'From Oldman\'s commission (c. 1655): the Miskito Sambo and the buccaneers, Jeremy I\'s '
       'protection and coronation in Jamaica (1687–1688), the raids on the Spanish frontier, until the formal agreement with Jamaica (1720).',
       '自老人王之委任（约1655年）起：米斯基托桑博人与海盗，杰里米一世在牙买加受保护并加冕（1687—1688年），袭击西班牙边境，至与牙买加之正式协定（1720年）止。'),
     P(1720, 1749, 'The alliance with Jamaica', '与牙买加之同盟', 'From the agreement of 25 June 1720: Jeremy II, Peter\'s commissions for a governor and a '
       'general, Edward I and the protectorate of 1740, until the Black River superintendent (1749).', '自1720年6月25日之协定起：杰里米二世，彼得为总督与将军求取委任，'
       '爱德华一世与1740年之保护，至黑河监督官（1749年）止。'),
     P(1787, 1824, 'The kingdom after the British evacuation', '英国撤离后之王国', 'From the evacuation (1787): George II Augustus, the failed Spanish '
       'settlements, the regency of Stephen and George III Frederick Augustus, until Robert Charles Frederick (1824).', '自英国撤离（1787年）起：乔治二世·奥古斯都，'
       '西班牙定居之失败，斯蒂芬之摄政与乔治三世·弗雷德里克·奥古斯都，至罗伯特·查尔斯·弗雷德里克（1824年）止。'),
     P(1824, 1844, 'Robert Charles Frederick and the regency', '罗伯特·查尔斯·弗雷德里克与摄政', 'From Robert Charles Frederick (1824): the Poyais grants, '
       'the coronation at Belize, Macdonald\'s regency commission (1841), until the British protectorate (1844).', '自罗伯特·查尔斯·弗雷德里克（1824年）起：'
       '波亚伊斯之授地，伯利兹之加冕，麦克唐纳之摄政委员会（1841年），至英国保护（1844年）止。')], MQ_)

NEWP = [AZC, TUT, TEX, CUL, TLX, ZAA, KIC, KAQ, CHJ, ITZ, MAN, AKC, MSQ]
for p_ in NEWP:
    SRC[p_] = MY_ if p_ in (KIC, KAQ, CHJ, ITZ, MAN, AKC) else MQ_ if p_ == MSQ else OX_ if p_ in (TUT, ZAA) else CM_
ALL = [TOL, MAY, PUR, AZT] + NEWP

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = 0
def chk(pid_, rid, s, e, cert, nen, nzh, sp=XA, ep=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title='title.king', sp=XA, ep=XA, role='monarch', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def rows(pid_, lst):
    """lst: (name_en, name_zh, s, e, sp, ep, cert, note_en, note_zh[, title[, extra dict]])"""
    for x in lst:
        en, zh, s, e, sp, ep, cert, nen, nzh = x[:9]
        title = x[9] if len(x) > 9 else 'title.king'
        extra = x[10] if len(x) > 10 else {}
        add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=sp, ep=ep, **extra)
TL, AP, HU, RG, QN = 'title.tlatoani', 'title.ahpop', 'title.halach_uinik', 'title.regent', 'title.queen'
GEN = ('One of the Kʼicheʼ generations of the Popol Vuh and the Título de Totonicapán, dated schematically at 25 years', '《波波尔·乌》与《托托尼卡潘契据》所载基切世代之一，以每代二十五年程式化纪年')

# --- Toltec state: the six legacy rows checked (Ixtlilxochitl's list; Huemac from the Anales and the narrative of the fall)
for rid, s, e, sp, ep, cert, nen, nzh, f in [
    ('R004435', 900, 927, CA, CA, DP, 'Meconetzin, son of Tecpancaltzin Iztaccaltzin and Xochitl; 875–927 in Ixtlilxochitl\'s list, entered from the span\'s start',
     '梅科内钦，特克潘卡尔钦·伊斯塔克卡尔钦与霍奇特尔之子；伊斯特利尔索奇特尔王表作875—927年，自区间起始录入', {}),
    ('R004436', 927, 979, CA, CA, DP, 'Mitl; 927–979 in Ixtlilxochitl\'s list (a schematic 52-year reign)', '米特尔；伊斯特利尔索奇特尔王表作927—979年（程式化之52年在位）', {}),
    ('R004437', 979, 983, CA, CA, DP, 'Xiuhtlaltzin, a queen; 979–983 in Ixtlilxochitl\'s list, followed by an interregnum in the Anónimo Mexicano',
     '修特拉尔钦，女王；伊斯特利尔索奇特尔王表作979—983年，《无名墨西哥人》载其后有空位期', {'title_id': QN}),
    ('R004438', 983, 1031, CA, CA, DP, 'Tecpancaltzin; 983–1031 in Ixtlilxochitl\'s list', '特克潘卡尔钦；伊斯特利尔索奇特尔王表作983—1031年', {}),
    ('R004439', 1031, 1063, CA, CA, DP, 'Topiltzin; 1031–1063, the last king in Ixtlilxochitl\'s list', '托皮尔钦；1031—1063年，伊斯特利尔索奇特尔王表之末王', {}),
    ('R004440', 1063, 1122, CA, XA, DP, 'Huemac, the last priest-king of Tollan: defeated in 1116, he abandoned the city and hanged himself at Chapultepec in 1122 '
     '(the Anales de Cuauhtitlan and the Memorial Breve date him earlier)', '韦马克，托兰末代祭司王：1116年战败，弃城，1122年自缢于查普尔特佩克（《夸乌蒂特兰年鉴》与《简要回忆录》定其年代较早）', {})]:
    chk(TOL, rid, s, e, cert, nen + ' (enwiki "Toltec Empire").', nzh + '（英文维基“Toltec Empire”）。', sp=sp, ep=ep, **f)
# --- Mayapan: the legacy row checked
chk(MAY, 'R007531', 1200, 1210, DP, 'Hunac Ceel Cauich, the Cocom leader who overthrew Chichen Itza (traditionally 1194) and with the lords founded Mayapan; '
    'the dates of his rule are not known (enwiki "Mayapan", "Peten Itza kingdom"; Landa).', '胡纳克·塞尔·考伊奇，推翻奇琴伊察（传统定为1194年）并与诸领主共建玛雅潘之科科姆首领；'
    '其统治年份不详（英文维基“Mayapan”“Peten Itza kingdom”；兰达）。', sp=CA, ep=CA)
# --- Purépecha: the seven legacy rows checked (Pollard's sequence; INAH for the later cazonci)
for rid, s, e, sp, ep, cert, nen, nzh in [
    ('R013042', 1300, 1350, CA, CA, DP, 'Tariácuri, lord of Pátzcuaro and founder; c. 1300–1350 (c. 1350–1390 in the later chronology, D2 b)', '塔里亚库里，帕茨夸罗之主与开创者；约1300—1350年（较晚之年代学作约1350—1390年，D2 b）'),
    ('R013043', 1350, 1420, CA, CA, DP, 'Hiquingaje, Tariácuri\'s son, lord of Pátzcuaro', '伊金加赫，塔里亚库里之子，帕茨夸罗之主'),
    ('R013044', 1420, 1435, CA, CA, DP, 'Hiripan, Tariácuri\'s nephew, lord of Ihuatzio and "the most influential of the three"; his rule ended c. 1435', '伊里潘，塔里亚库里之侄，伊瓦齐奥之主，“三人中最具影响者”；其统治约1435年终'),
    ('R013045', 1435, 1454, XA, XA, PB, 'Tangáxuan I, lord of Tzintzuntzan, which he made the capital', '坦加苏安一世，钦宗灿之主，以之为都'),
    ('R013046', 1454, 1479, XA, XA, PB, 'Tzitzipandáquare; brought the god Curicaueri to Tzintzuntzan and reached the Pacific (1460)', '齐齐潘达夸雷；迎库里卡韦里神至钦宗灿，征至太平洋（1460年）'),
    ('R013047', 1479, 1520, XA, XA, PB, 'Zuangua; defeated Axayacatl (1479) and died of smallpox in 1520', '苏安瓜；击败阿哈亚卡特尔（1479年），1520年死于天花'),
    ('R013048', 1520, 1530, XA, XA, CT, 'Tangáxuan II (Tzintzicha); submitted to the Spanish (1522, 1525) and was executed by Nuño de Guzmán on 14 February 1530', '坦加苏安二世（钦齐查）；归顺西班牙人（1522、1525年），1530年2月14日为努尼奥·德古斯曼所处死')]:
    chk(PUR, rid, s, e, cert, nen + ' (enwiki "Purépecha Empire" and the cazonci articles; Pollard 1993; INAH).', nzh + '（英文维基“Purépecha Empire”及诸卡松西条目；波拉德1993年；墨西哥国家人类学与历史研究所）。', sp=sp, ep=ep)
# --- Triple Alliance: the eight legacy rows checked (enwiki "List of tlatoque of Tenochtitlan"); Moctezuma II and Cuauhtémoc re-dated
for rid, s, e, sp, ep, cert, nen, nzh in [
    ('R014025', 1428, 1440, XA, XA, CT, 'Itzcoatl; tlatoani of Tenochtitlan from 1427, from 1428 leader of the alliance he founded after killing Maxtla', '伊茨科阿特尔；1427年起为特诺奇蒂特兰之特拉托阿尼，1428年杀马克斯特拉后建同盟并为其首'),
    ('R014026', 1440, 1469, XA, XA, PB, 'Moctezuma I Ilhuicamina; 1440–1469 in most accounts (to 1466 in the enwiki list, which places Atotoztli 1466–1472 on two '
     'late documents; D3 b)', '蒙特祖马一世·伊尔维卡米纳；多数记载作1440—1469年（英文维基列表作至1466年，据两份晚出文献列阿托托斯特利于1466—1472年；D3 b）'),
    ('R014027', 1469, 1481, XA, XA, PB, 'Axayacatl; grandson of Itzcoatl; annexed Tlatelolco (1473), defeated by the Purépecha (1479)', '阿哈亚卡特尔；伊茨科阿特尔之孙；吞并特拉特洛尔科（1473年），败于普雷佩查（1479年）'),
    ('R014028', 1481, 1486, XA, XA, CT, 'Tizoc; named on the Stone of Tizoc and the Dedication Stone of 1487', '蒂索克；见于蒂索克石与1487年之献祭石'),
    ('R014029', 1486, 1502, XA, XA, CT, 'Ahuitzotl; rededicated the Templo Mayor (1487); killed in the flood of Tenochtitlan (1502)', '阿维特索特尔；重新献祭大神庙（1487年）；死于特诺奇蒂特兰之洪水（1502年）'),
    ('R014030', 1502, 1520, XA, XA, CT, 'Moctezuma II Xocoyotzin; acceded 1502 (was 1503); died in Spanish captivity in June 1520', '蒙特祖马二世·霍科约钦；1502年即位（原作1503年）；1520年6月死于西班牙人之羁押'),
    ('R014031', 1520, 1520, XA, XA, CT, 'Cuitláhuac; elected after Moctezuma II\'s death, ruled about 80 days and died of smallpox in December 1520', '奎特拉瓦克；蒙特祖马二世死后被推举，在位约八十日，1520年12月死于天花'),
    ('R014032', 1520, 1521, XA, XA, CT, 'Cuauhtémoc; elected late in 1520 (was 1521), captured at the fall of Tenochtitlan (13 August 1521); hanged by Cortés in 1525',
     '夸乌特莫克；1520年末被推举（原作1521年），特诺奇蒂特兰陷落时被俘（1521年8月13日）；1525年为科尔特斯所绞死')]:
    chk(AZT, rid, s, e, cert, nen + ' (enwiki "List of tlatoque of Tenochtitlan"; CDMX timeline).', nzh + '（英文维基“List of tlatoque of Tenochtitlan”；墨西哥城历史年表）。', sp=sp, ep=ep)

# --- new polities
rows(AZC, [
    ('Tezozomoc', '特索索莫克', 1367, 1426, CA, XA, PB, 'Son of Acolnahuacatl; acceded in Five Reed (1367; 1353 or 1370 in other sources), died 1426; the maker of the Tepanec hegemony (enwiki "Tezozomoc (Azcapotzalco)"; Barlow).',
     '阿科尔纳瓦卡特尔之子；“五芦苇”年即位（1367年；他说1353或1370年），1426年卒；特帕内克霸权之缔造者（英文维基“Tezozomoc (Azcapotzalco)”；巴洛）。', TL),
    ('Tayatzin', '塔亚钦', 1426, 1426, XA, XA, PB, 'Tezozomoc\'s heir, displaced by his brother Maxtla and killed (enwiki "Maxtla"; Barlow: Quetzalayatzin).',
     '特索索莫克之继承人，为其弟马克斯特拉所废并被杀（英文维基“Maxtla”；巴洛作克察拉亚钦）。', TL),
    ('Maxtla', '马克斯特拉', 1426, 1428, XA, XA, CT, 'Lord of Coyoacán who seized Azcapotzalco (1426); defeated and sacrificed by Nezahualcoyotl when the city fell (1428) (enwiki "Maxtla"; Barlow: three years).',
     '科约阿坎之主，夺取阿斯卡波察尔科（1426年）；城陷时战败，为内萨瓦尔科约特尔所献祭（1428年）（英文维基“Maxtla”；巴洛：三年）。', TL)])
rows(TUT, [
    ('Eight Deer Jaguar Claw', '八鹿美洲豹爪', 1083, 1115, XA, XA, PB, 'Founder of Tututepec (1083) and from 1097 also king of Tilantongo; killed 10 November 1115 (enwiki "Mixtec monarchs", "Eight Deer Jaguar Claw"; Joyce et al. 2004).',
     '图图特佩克之开创者（1083年），1097年起兼为蒂兰通戈王；1115年11月10日被杀（英文维基“Mixtec monarchs”“Eight Deer Jaguar Claw”；乔伊斯等2004年）。'),
    ('Four Wind \'Fire Serpent\'', '四风“火蛇”', 1115, 1164, XA, XA, PB, 'Eight Deer\'s murderer and later son-in-law, who took Tututepec (1115–1164) (enwiki "Mixtec monarchs").',
     '八鹿之杀害者，后为其婿，据有图图特佩克（1115—1164年）（英文维基“Mixtec monarchs”）。'),
    ('Coaxintecuhtli', '科阿辛特库特利', 1522, 1522, FL, XA, PB, 'Ruler at the Spanish conquest, captured by Alvarado in March 1522 and left to die in captivity; reign length unknown (enwiki "Tututepec"; Joyce and Levine 2008).',
     '西班牙征服时之统治者，1522年3月为阿尔瓦拉多所俘，死于羁押；在位年数不详（英文维基“Tututepec”；乔伊斯与莱文2008年）。')])
rows(TEX, [
    ('Quinatzin', '基纳钦', 1337, 1357, CA, XA, DP, 'First tlatoani of Tetzcoco; ruled from 1298, entered from the move of the capital (c. 1337) (enwiki "List of tlatoque of Tetzcoco"; WHE).',
     '特斯科科首位特拉托阿尼；1298年起统治，自迁都（约1337年）录入（英文维基“List of tlatoque of Tetzcoco”；世界历史百科）。', TL),
    ('Techotlalatzin', '特乔特拉拉钦', 1357, 1409, XA, XA, PB, 'Son of Quinatzin; 1357 (or 1377) to 1409; built the Acolhua domain east of the lake (enwiki "Techotlalatzin").',
     '基纳钦之子；1357（或1377）至1409年；于湖东建立阿科尔瓦领地（英文维基“Techotlalatzin”）。', TL),
    ('Ixtlilxochitl I', '伊斯特利尔索奇特尔一世', 1409, 1418, XA, XA, CT, 'Son of Techotlalatzin; took the Chichimec title (1414) and was killed when Tezozomoc took Tetzcoco (1418) (enwiki "Ixtlilxochitl I"; WHE).',
     '特乔特拉拉钦之子；自称奇奇梅克之主（1414年），特索索莫克取特斯科科时被杀（1418年）（英文维基“Ixtlilxochitl I”；世界历史百科）。', TL)])
rows(CUL, [
    ('Coxcoxtli', '科斯科斯特利', 1281, 1307, XA, XA, DP, 'Tlatoani 1281–1307; helped expel the Mexica from Chapultepec and settled them as vassals at Tizaapan (1299) (enwiki "Colhuacan (altepetl)", after Chimalpahin).',
     '1281—1307年为特拉托阿尼；助逐墨西加人出查普尔特佩克，并使之为蒂萨阿潘之附庸（1299年）（英文维基“Colhuacan (altepetl)”，据奇马尔帕因）。', TL),
    ('Cuauhtlahtolloc', '夸乌特拉托洛克', 1307, 1323, XA, XA, DP, 'Rule by a war leader (caudillaje) 1307–1323 between tlatoque (enwiki "Colhuacan (altepetl)").',
     '1307—1323年两位特拉托阿尼之间之军事首领统治（caudillaje）（英文维基“Colhuacan (altepetl)”）。', TL, dict(role='effective_ruler')),
    ('Huehue Acamapichtli', '老阿卡马皮奇特利', 1323, 1336, XA, XA, DP, 'Tlatoani 1323–1336; the year of the war with the Mexica (enwiki "Colhuacan (altepetl)").',
     '1323—1336年为特拉托阿尼；即与墨西加人开战之年（英文维基“Colhuacan (altepetl)”）。', TL),
    ('Achitomecatl Teomecatl II', '阿奇托梅卡特尔·特奥梅卡特尔二世', 1336, 1347, XA, XA, DP, 'Tlatoani 1336–1347 (enwiki "Colhuacan (altepetl)").',
     '1336—1347年为特拉托阿尼（英文维基“Colhuacan (altepetl)”）。', TL),
    ('Nauhyotzin III', '瑙约钦三世', 1347, 1377, XA, XA, DP, 'Nauhyotl Teuctli Tlamacazqui, tlatoani from 1347; went on as a Tepanec tributary after the conquest of 1377 to 1413 (enwiki "Colhuacan (altepetl)").',
     '瑙约特尔·特乌克特利·特拉马卡斯基，1347年起为特拉托阿尼；1377年被征服后作为特帕内克之纳贡者延续至1413年（英文维基“Colhuacan (altepetl)”）。', TL)])
rows(TLX, [
    ('Culhuatecuhtli Quanex', '库尔瓦特库特利·夸内克斯', 1348, 1348, XA, CA, DP, 'Founder of Tepeticpac and "the first ruler of the new political entity" (1348); reign length unknown (enwiki "Tepeticpac", "Tlaxcala (Nahua state)"; Santacruz and López).',
     '特佩蒂克帕克之开创者，“新政治实体之首位统治者”（1348年）；在位年数不详（英文维基“Tepeticpac”“Tlaxcala (Nahua state)”；圣克鲁斯与洛佩斯）。', TL),
    ('Xicotencatl the Elder', '老希科滕卡特尔', 1519, 1521, FL, XA, PB, 'Tlatoani of Tizatlán and one of the four lords of the council in 1519; persuaded the war leader to ally with Cortés (enwiki "Tlaxcala (Nahua state)"; Reyes García).',
     '蒂萨特兰之特拉托阿尼，1519年议会四领主之一；说服军事首领与科尔特斯结盟（英文维基“Tlaxcala (Nahua state)”；雷耶斯·加西亚）。', TL),
    ('Maxixcatzin', '马希斯卡钦', 1519, 1520, FL, XA, PB, 'Tlatoani of Ocotelulco and one of the four lords of the council; died of smallpox in 1520 (enwiki "Tlaxcala (Nahua state)"; CIESAS on the Maxixcatzin of Ocotelulco).',
     '奥科特卢尔科之特拉托阿尼，议会四领主之一；1520年死于天花（英文维基“Tlaxcala (Nahua state)”；墨西哥社会人类学高等研究中心关于奥科特卢尔科马希斯卡钦家族之论文）。', TL)])
rows(ZAA, [
    ('Zaachila I', '萨阿奇拉一世', 1386, 1415, XA, XA, DP, 'Six Water \'Cracked Boards\', first of the five kings of the house of Zaachila (enwiki "Mixtec monarchs", "Villa de Zaachila").',
     '六水“裂板”，萨阿奇拉家族五王之首（英文维基“Mixtec monarchs”“Villa de Zaachila”）。'),
    ('Zaachila II', '萨阿奇拉二世', 1415, 1454, XA, XA, DP, 'Three Reed \'Smoked Eye\'; defeated the Mixes on the road to Tehuantepec (enwiki "Villa de Zaachila").',
     '三芦苇“烟眼”；在通往特万特佩克路上击败米赫人（英文维基“Villa de Zaachila”）。'),
    ('Zaachila III', '萨阿奇拉三世', 1454, 1487, XA, XA, DP, 'Five Reed (Cosijopii I); fought the Mixtecs (enwiki "Mixtec monarchs", "Villa de Zaachila").',
     '五芦苇（科西霍皮一世）；与米斯特克人作战（英文维基“Mixtec monarchs”“Villa de Zaachila”）。'),
    ('Cosijoeza', '科西霍埃萨', 1487, 1521, XA, XA, PB, 'Coquitao of Zaachila 1487–1529; resisted Ahuitzotl (1494–1497) and submitted to the Spanish (enwiki "Cosijoeza"; UNAM IIH).',
     '萨阿奇拉之科基陶，1487—1529年；抵御阿维特索特尔（1494—1497年），归顺西班牙人（英文维基“Cosijoeza”；墨西哥国立自治大学历史研究所）。')])
rows(KIC, [(en, zh, s, e, CA, CA, DP, f'{GEN[0]}; c. {s}–{e} ({nen}) (enwiki "Kʼicheʼ people", "Kʼicheʼ kingdom of Qʼumarkaj"; Carmack 1981).',
            f'{GEN[1]}；约{s}—{e}年（{nzh}）（英文维基“Kʼicheʼ people”“Kʼicheʼ kingdom of Qʼumarkaj”；卡马克1981年）。', AP) for en, zh, s, e, nen, nzh in [
    ('Bʼalam Kitze', '巴兰·基切', 1225, 1250, 'founder of Jakawitz', '贾卡维茨之开创者'), ('Kʼokʼoja', '科科哈', 1250, 1275, 'the second generation', '第二代'),
    ('E Tzʼikin', '埃·齐金', 1275, 1300, 'expanded into Rabinal and subdued the Poqomam', '扩张至拉比纳尔，征服波科马姆'), ('Ajkan', '阿赫坎', 1300, 1325, 'the fourth generation', '第四代'),
    ('Kʼokaibʼ', '科凯布', 1325, 1350, 'ruled at Pismachiʼ', '统治于皮斯马奇'), ('Kʼonache', '科纳切', 1350, 1375, 'ruled at Pismachiʼ', '统治于皮斯马奇'),
    ('Kʼotuja', '科图哈', 1375, 1400, 'defeated the Ilokʼab and bound the Kaqchikel and Tzʼutujil by marriages', '击败伊洛卡布，以联姻笼络卡克奇克尔与楚图希尔')]] +
    [('Qʼuqʼumatz', '库库马茨', 1400, 1425, CA, CA, DP, 'Founder of Qʼumarkaj; died in battle against the Kʼoja; c. 1400–1425 (c. 1400–1435 in the infobox of the kingdom article) (enwiki "Qʼumarkaj"; HMdb marker).',
      '库马尔卡赫之建立者；战死于科哈；约1400—1425年（王国条目信息框作约1400—1435年）（英文维基“Qʼumarkaj”；HMdb标牌）。', AP),
     ('Kʼiqʼab', '基卡布', 1425, 1475, CA, CA, PB, 'The greatest Kʼicheʼ king, c. 1425–1475, under whom the kingdom reached Soconusco and the Motagua (enwiki "Kʼicheʼ kingdom of Qʼumarkaj"; Dialnet; HMdb marker).',
      '最伟大之基切王，约1425—1475年，其时王国远及索科努斯科与莫塔瓜河（英文维基“Kʼicheʼ kingdom of Qʼumarkaj”；Dialnet；HMdb标牌）。', AP),
     ('Vahxakʼ i-Kaam', '瓦夏基·卡姆', 1475, 1500, CA, CA, DP, 'c. 1475–1500; the wars with Iximche (enwiki "Qʼumarkaj"; HMdb marker).', '约1475—1500年；与伊希姆切之战（英文维基“Qʼumarkaj”；HMdb标牌）。', AP),
     ('Oxib Keh', '奥希布·凯赫', 1500, 1524, CA, XA, PB, 'c. 1500–1524; accepted Aztec vassalage (1510) and was burned by Alvarado with Beleheb Tzi (March 1524) (enwiki "Kʼicheʼ kingdom of Qʼumarkaj"; HMdb marker).',
      '约1500—1524年；接受阿兹特克之宗主权（1510年），1524年3月与贝莱赫布·齐同为阿尔瓦拉多所焚死（英文维基“Kʼicheʼ kingdom of Qʼumarkaj”；HMdb标牌）。', AP)])
SZ = ('Ahpo Sotzʼil', '索齐尔之阿赫波')
XH = ('Ahpo Xahil', '夏希尔之阿赫波')
AK = ('(enwiki "Iximche", "Oxlahuh-Tzʼiʼ"; Brinton, Annals of the Cakchiquels)', '（英文维基“Iximche”“Oxlahuh-Tzʼiʼ”；布林顿《卡克奇克尔年鉴》）')
rows(KAQ, [
    ('Wuqu-Batzʼ', '武库·巴茨', 1470, 1480, CA, CA, DP, f'{SZ[0]}; one of the founders of Iximche, honoured by Kʼiqʼab; died before 1488 {AK[0]}.', f'{SZ[1]}；伊希姆切建立者之一，受基卡布之荣宠；1488年前卒{AK[1]}。', AP),
    ('Hun-Toh', '胡恩·托', 1470, 1480, CA, CA, DP, f'{XH[0]}; co-founder with Wuqu-Batzʼ; succeeded by his son Lahuh-Ah {AK[0]}.', f'{XH[1]}；与武库·巴茨同为建立者；其子拉胡·阿继位{AK[1]}。', AP),
    ('Oxlahuh-Tzʼiʼ', '奥斯拉胡·齐', 1480, 1508, CA, XA, PB, f'{SZ[0]}; son of Wuqu-Batzʼ; captured the Kʼicheʼ kings (c. 1491); died 23 July 1508 {AK[0]}.', f'{SZ[1]}；武库·巴茨之子；俘基切二王（约1491年）；1508年7月23日卒{AK[1]}。', AP),
    ('Lahuh-Ah', '拉胡·阿', 1480, 1488, CA, XA, PB, f'{XH[0]}; son of Hun-Toh; died 1488 {AK[0]}.', f'{XH[1]}；胡恩·托之子；1488年卒{AK[1]}。', AP),
    ('Kablahuh-Tihax', '卡布拉胡·蒂哈什', 1488, 1509, XA, XA, PB, f'{XH[0]}; crushed the rebellion of 20 May 1493 with Oxlahuh-Tzʼiʼ; died 4 February 1509 {AK[0]}.', f'{XH[1]}；与奥斯拉胡·齐平定1493年5月20日之叛；1509年2月4日卒{AK[1]}。', AP),
    ('Hun-Iqʼ', '胡恩·伊克', 1508, 1521, XA, XA, PB, f'{SZ[0]}; son of Oxlahuh-Tzʼiʼ; died in the plague of 1519–1521 {AK[0]}.', f'{SZ[1]}；奥斯拉胡·齐之子；死于1519—1521年之瘟疫{AK[1]}。', AP),
    ('Lahuh-Noh', '拉胡·诺', 1509, 1521, XA, XA, PB, f'{XH[0]}; son of Kablahuh-Tihax; died in the plague {AK[0]}.', f'{XH[1]}；卡布拉胡·蒂哈什之子；死于瘟疫{AK[1]}。', AP),
    ('Cahi Imox', '卡伊·伊莫什', 1521, 1524, XA, XA, CT, f'{SZ[0]}; chosen 11 August 1521; allied with Alvarado and led the revolt of 1524–1530 {AK[0]}.', f'{SZ[1]}；1521年8月11日被推举；与阿尔瓦拉多结盟，并领导1524—1530年之起事{AK[1]}。', AP),
    ('Belehe Qat', '贝莱赫·卡特', 1521, 1524, XA, XA, CT, f'{XH[0]}; chosen 11 August 1521 with Cahi Imox {AK[0]}.', f'{XH[1]}；1521年8月11日与卡伊·伊莫什同被推举{AK[1]}。', AP)])
rows(CHJ, [
    ('Lajuj Noʼj', '拉胡·诺赫', 1450, 1480, CA, CA, DP, 'Also Ichalkan Chi Kumkwat; put down the Motagua rebellion and moved the capital to Mixco Viejo (c. 1450–1480) (enwiki "Chajoma", after the Título de los de San Martín Jilotepeque).',
     '亦名伊查尔坎·奇·库姆夸特；平定莫塔瓜河之叛，迁都老米斯科（约1450—1480年）（英文维基“Chajoma”，据《圣马丁希洛特佩克契据》）。'),
    ('Achi Qʼalel', '阿奇·卡莱尔', 1500, 1524, FL, XA, DP, 'King in the early 16th century; reign length unknown (enwiki "Chajoma").', '16世纪初之王；在位年数不详（英文维基“Chajoma”）。')])
JN = ('(enwiki "Peten Itza kingdom", "Kan Ekʼ"; Jones 1998)', '（英文维基“Peten Itza kingdom”“Kan Ekʼ”；琼斯1998年）')
rows(ITZ, [
    ('Kan Ekʼ', '坎·埃克', 1525, 1525, FL, FL, PB, f'The king who met Cortés on 13 March 1525 and received him at Nojpetén; reign length unknown {JN[0]}.', f'1525年3月13日会见科尔特斯并于诺赫佩滕接待之国王；在位年数不详{JN[1]}。'),
    ('Kan Ekʼ', '坎·埃克', 1618, 1619, FL, FL, PB, f'The king who received the Franciscans Fuensalida and Orbita (1618) and expelled them (1619); reign length unknown {JN[0]}.', f'接待（1618年）并驱逐（1619年）方济各会士富恩萨利达与奥尔维塔之国王；在位年数不详{JN[1]}。'),
    ('Ajaw Kan Ekʼ', '阿哈乌·坎·埃克', 1695, 1697, FL, XA, CT, f'The last king; received Avendaño (1695), captured after the fall of Nojpetén (1697) and died under house arrest in Santiago de Guatemala {JN[0]}.',
     f'末代国王；接待阿文达尼奥（1695年），诺赫佩滕陷落后被俘（1697年），于危地马拉圣地亚哥软禁中去世{JN[1]}。')])
rows(MAN, [
    ('Ah Xiu Xupan', '阿·修·修潘', 1441, 1441, FL, FL, PB, 'Leader of the Xiu revolt of 1441 and founder of the Xiu state at Maní; reign length unknown (enwiki "Tutul-Xiu"; Indiana).',
     '1441年修氏起事之领袖，马尼修氏国家之建立者；在位年数不详（英文维基“Tutul-Xiu”；《印第安纳》）。', HU),
    ('Ah Dzun Xiu', '阿·尊·修', 1536, 1536, FL, XA, PB, 'Napot Xiu, halach uinik of Maní, killed with the Xiu embassy by Nachi Cocom at Otzmal (1536) (enwiki "Nachi Cocom", "Tutul-Xiu"; Landa).',
     '纳波特·修，马尼之哈拉赫·乌伊尼克，1536年与修氏使团同在奥茨马尔为纳奇·科科姆所杀（英文维基“Nachi Cocom”“Tutul-Xiu”；兰达）。', HU),
    ('Ah Kukum Xiu', '阿·库库姆·修', 1536, 1542, XA, XA, PB, 'Lord of Maní who came to Montejo at Tʼho on 23 January 1542 and submitted; baptised in 1543 (enwiki "Tutul-Xiu"; Landa, trans. Gates).',
     '马尼领主，1542年1月23日至特霍谒见蒙特霍并归顺；1543年受洗（英文维基“Tutul-Xiu”；兰达，盖茨译）。', HU)])
rows(AKC, [
    ('Mo-Chel', '莫·切尔', 1441, 1441, FL, FL, PB, 'First halach uinik of Ah Kin Chel, who founded the state at Tecoh as the league fell; reign length unknown (enwiki "Ah Kin Chel").',
     '阿金切尔首任哈拉赫·乌伊尼克，于联盟崩溃时在特科赫立国；在位年数不详（英文维基“Ah Kin Chel”）。', HU),
    ('Namux Chel', '纳穆什·切尔', 1527, 1542, FL, XA, PB, 'The last ruler, already in power when Montejo passed through in 1527; submitted with the Xiu (1542) (enwiki "Ah Kin Chel"; Landa).',
     '末代统治者，1527年蒙特霍过境时已在位；随修氏归顺（1542年）（英文维基“Ah Kin Chel”；兰达）。', HU)])
WS = ('(WorldStatesmen; Olien 1983)', '（WorldStatesmen；奥利恩1983年）')
rows(MSQ, [
    ('Oldman', '老人王', 1655, 1687, CA, XA, PB, f'Son of a Miskito leader, commissioned by the governor of Jamaica; died 1687 (c. 1625, c. 1650 or 1661 in other accounts) {WS[0]}.', f'米斯基托首领之子，受牙买加总督委任；1687年卒（他说约1625、约1650或1661年起）{WS[1]}。'),
    ('Jeremy I', '杰里米一世', 1687, 1720, XA, CA, PB, f'Son of Oldman; placed himself under English protection in Jamaica (February 1688); about 60 in 1699; perhaps two kings of this name (Olien) {WS[0]}.', f'老人王之子；1688年2月于牙买加置身英国保护之下；1699年约六十岁；或为同名二王（奥利恩）{WS[1]}。'),
    ('Jeremy II', '杰里米二世', 1720, 1729, CA, XA, PB, f'Signed the agreement of 25 June 1720 with Governor Nicholas Lawes; died October 1729 {WS[0]}.', f'1720年6月25日与总督尼古拉斯·劳斯签订协定；1729年10月卒{WS[1]}。'),
    ('Peter', '彼得', 1729, 1739, XA, XA, PB, f'King (king-regent in WorldStatesmen) after his brother; sought commissions for a governor and a general {WS[0]}.', f'继其兄为王（WorldStatesmen作摄政王）；为总督与将军求取委任{WS[1]}。'),
    ('Edward I', '爱德华一世', 1739, 1749, XA, XA, PB, f'King from May 1739 to his death in January 1755; entered to the start of the dependency gap (1749) {WS[0]}.', f'1739年5月至1755年1月卒为王；录至依附中断之始（1749年）{WS[1]}。'),
    ('George II Augustus', '乔治二世·奥古斯都', 1787, 1800, XA, XA, PB, f'King from January 1776 (suspended by the British 1778–1779) to October 1800; entered from the resumption (1787) {WS[0]}.', f'1776年1月至1800年10月为王（1778—1779年为英国人停职）；自恢复（1787年）录入{WS[1]}。'),
    ('Stephen', '斯蒂芬', 1800, 1815, XA, XA, PB, f'King-regent October 1800 – 14 November 1815 {WS[0]}.', f'1800年10月至1815年11月14日为摄政王{WS[1]}。', RG, dict(role='regent')),
    ('George III Frederick Augustus', '乔治三世·弗雷德里克·奥古斯都', 1815, 1824, XA, XA, PB, f'King 14 November 1815 – 9 March 1824 {WS[0]}.', f'1815年11月14日至1824年3月9日为王{WS[1]}。'),
    ('Robert Charles Frederick', '罗伯特·查尔斯·弗雷德里克', 1824, 1841, XA, XA, PB, f'King 9 March 1824 – 8 October 1841; granted the Poyais lands and was crowned at Belize {WS[0]}.', f'1824年3月9日至1841年10月8日为王；授出波亚伊斯之地，于伯利兹加冕{WS[1]}。'),
    ('Stephen', '斯蒂芬', 1824, 1825, XA, XA, PB, f'Regent for Robert Charles Frederick, 9 March 1824 – 23 April 1825 {WS[0]}.', f'1824年3月9日至1825年4月23日为罗伯特·查尔斯·弗雷德里克摄政{WS[1]}。', RG, dict(role='regent')),
    ('Archibald Alexander Macdonald', '阿奇博尔德·亚历山大·麦克唐纳', 1841, 1843, XA, XA, PB, f'British superintendent of Belize and chairman of the regency commission, 8 October 1841 – 4 May 1843 (D19 b would end the span at 1841) {WS[0]}.',
     f'英国伯利兹监督官，摄政委员会主席，1841年10月8日至1843年5月4日（依D19 b则区间止于1841年）{WS[1]}。', RG, dict(role='regent')),
    ('Regency council', '摄政会议', 1843, 1844, XA, XA, PB, f'Regency of Prince Wellington and Lowry Robinson for George IV from 4 May 1843 (to 17 April 1845); entered to the protectorate (1844) {WS[0]}.',
     f'1843年5月4日起威灵顿亲王与洛里·鲁宾逊为乔治四世摄政（至1845年4月17日）；录至保护（1844年）{WS[1]}。', RG, dict(role='regent', alt_name_en='Prince Wellington and Lowry Robinson', alt_name_zh='威灵顿亲王与洛里·鲁宾逊'))])

# ------------------------------------------------------------------ 5. attributes (§7): dated rows over each span
def A(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, sp=None, ep=None, span=1):
    s_ = [x for x in d.spans(pid_) if x['span_no'] == str(span)][0]
    s0, e0, sp0, ep0 = int(s_['start']), int(s_['end']), s_['start_precision'], s_['end_precision']
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s if s is not None else s0), end=str(e if e is not None else e0), start_precision=sp if sp is not None else sp0,
                    end_precision=ep if ep is not None else ep0, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])
GOV = {
    TOL: ('gov.mon', 'Priest-kings of Tollan in the narrative tradition', '叙事传统中托兰之祭司王', DP),
    MAY: ('gov.rep.oligarchic', 'A council of the lords resident at Mayapan under the Cocom king and the high priest', '居于玛雅潘之诸领主议会，在科科姆王与大祭司之下', DP),
    PUR: ('gov.mon', 'The cazonci (irecha) with a bureaucracy of lords and nobles', '卡松西（伊雷查）及由领主与贵族组成之官僚体系', CT),
    AZT: ('gov.mon', 'The huey tlatoani of Tenochtitlan at the head of a confederation of three altepetl (I5 v1.12)', '特诺奇蒂特兰之大特拉托阿尼统领三城邦之联盟（I5 v1.12）', PB),
    AZC: ('gov.mon', 'The tlatoani of Azcapotzalco with his sons installed in subject altepetl', '阿斯卡波察尔科之特拉托阿尼，其子分立于属邦', PB),
    TUT: ('gov.mon', 'Mixtec kings with governors in conquered towns', '米斯特克诸王，于所征服诸镇设总督', PB),
    TEX: ('gov.mon', 'The tlatoani of Tetzcoco over the Acolhua altepetl', '特斯科科之特拉托阿尼统辖阿科尔瓦诸城邦', PB),
    CUL: ('gov.mon', 'The tlatoani of Culhuacan, with an interregnum under a war leader', '库尔瓦坎之特拉托阿尼，其间有军事首领主政之空位期', DP),
    TLX: ('gov.rep.oligarchic', 'A council of 50–200 teteuctin with the four tlatoque', '五十至二百名特库特利之议会与四位特拉托阿尼', PB),
    ZAA: ('gov.mon', 'The coquitao of Zaachila', '萨阿奇拉之科基陶', PB),
    KIC: ('gov.mon', 'The ajpop and the king-elect chosen by the four ruling lineages', '由四大统治世系推选之阿赫波普与储王', PB),
    KAQ: ('gov.mon.dual', 'Two kings, the Ahpo Sotzʼil and the Ahpo Xahil', '二王：索齐尔之阿赫波与夏希尔之阿赫波', CT),
    CHJ: ('gov.mon', 'A king over some 15–20 clans', '一王统辖约十五至二十个氏族', DP),
    ITZ: ('gov.mon', 'The Kan Ekʼ king with a council of lords and the high priest', '坎·埃克王与领主议会及大祭司', PB),
    MAN: ('gov.mon', 'The halach uinik over the batabob of the towns', '哈拉赫·乌伊尼克统辖诸镇之巴塔布', PB),
    AKC: ('gov.mon', 'The halach uinik of the Chel over the batabob', '切尔氏之哈拉赫·乌伊尼克统辖诸巴塔布', PB),
    MSQ: ('gov.mon', 'Hereditary kings with hereditary governors, generals and admirals', '世袭国王，并有世袭之总督、将军与海军上将', PB)}
for pid_, (g_, nen, nzh, c_) in GOV.items():
    for sp_ in d.spans(pid_):
        A(pid_, 'government_type', g_, '', nen, nzh, c_, span=int(sp_['span_no']))
CAP = [(TOL, 'place.tollan_xicocotitlan', 'Tollan (Tula)', '托兰（图拉）', CT, None, None), (MAY, 'place.mayapan', 'Mayapan', '玛雅潘', CT, None, None),
       (PUR, 'place.tzintzuntzan', 'Tzintzuntzan, the capital from Tangáxuan I (Pátzcuaro and Ihuatzio before)', '钦宗灿，坦加苏安一世起为都（此前为帕茨夸罗与伊瓦齐奥）', CT, 1435, 1530),
       (AZT, 'place.tenochtitlan', 'Tenochtitlan', '特诺奇蒂特兰', CT, None, None), (AZC, 'place.azcapotzalco', 'Azcapotzalco', '阿斯卡波察尔科', CT, None, None),
       (TUT, 'place.tututepec', 'Tututepec (Yucu Dzaa)', '图图特佩克（尤库萨）', CT, None, None), (TEX, 'place.tetzcoco', 'Tetzcoco', '特斯科科', CT, None, None),
       (CUL, 'place.culhuacan', 'Culhuacan', '库尔瓦坎', CT, None, None), (TLX, 'place.tepeticpac', 'Tepeticpac, the first of the four altepetl', '特佩蒂克帕克，四城邦之首', PB, None, None),
       (ZAA, 'place.zaachila', 'Zaachila', '萨阿奇拉', CT, None, None), (KIC, 'place.qumarkaj', 'Qʼumarkaj (Utatlán) from about 1400', '约1400年起之库马尔卡赫（乌塔特兰）', CT, 1400, 1524),
       (KAQ, 'place.iximche', 'Iximche', '伊希姆切', CT, None, None), (CHJ, 'place.mixco_viejo', 'Saqikʼajol Kaqapek (Mixco Viejo)', '萨基卡霍尔·卡卡佩克（老米斯科）', PB, None, None),
       (ITZ, 'place.nojpeten', 'Nojpetén', '诺赫佩滕', CT, None, None), (MAN, 'place.mani', 'Maní', '马尼', CT, None, None), (AKC, 'place.tecoh', 'Tecoh', '特科赫', CT, None, None)]
for pid_, pl, nen, nzh, c_, s_, e_ in CAP:
    sp_ = [x for x in d.spans(pid_)][0]
    A(pid_, 'capital', pl, 'seat', nen, nzh, c_, s=s_, e=e_, sp=(CA if s_ else None), ep=(XA if e_ else None))
for n_ in (1, 2):
    A(MSQ, 'capital', 'place.cabo_gracias_a_dios', 'seat', 'Sandy Bay near Cape Gracias a Dios', '格拉西亚斯—阿迪奥斯角附近之桑迪湾', PB, span=n_)
ETH = {TOL: [('eth.toltec', 'ruling', 'The Toltecs (Nonoalca and Chichimec groups)', '托尔特克人（诺诺瓦尔卡与奇奇梅克诸群体）'), ('lang.classical_nahuatl', 'official', 'Nahuatl', '纳瓦特尔语'), ('rel.toltec_polytheism', 'official', 'The cults of Quetzalcoatl and Tezcatlipoca', '克察尔科亚特尔与特斯卡特利波卡之崇拜')],
       MAY: [('eth.maya', 'ruling', 'The Yucatec Maya lords', '尤卡坦玛雅诸领主'), ('lang.yucatec_maya', 'official', 'Yucatec Maya', '尤卡坦玛雅语'), ('rel.maya_polytheism', 'official', 'The cult of Kukulcan and the Maya gods', '库库尔坎与玛雅诸神之崇拜')],
       PUR: [('eth.purepecha', 'ruling', 'The Purépecha (Uacúsecha lineage)', '普雷佩查人（瓦库塞查世系）'), ('lang.purepecha', 'official', 'Purépecha', '普雷佩查语'), ('rel.purepecha_polytheism', 'official', 'The cult of Curicaueri', '库里卡韦里之崇拜')],
       AZT: [('eth.mexica', 'ruling', 'The Mexica of Tenochtitlan with the Acolhua and Tepanec allies', '特诺奇蒂特兰之墨西加人与阿科尔瓦、特帕内克盟友'), ('lang.classical_nahuatl', 'official', 'Classical Nahuatl', '古典纳瓦特尔语'), ('rel.aztec_polytheism', 'official', 'The cult of Huitzilopochtli and Tlaloc', '维齐洛波奇特利与特拉洛克之崇拜')],
       AZC: [('eth.tepanec', 'ruling', 'The Tepanec', '特帕内克人'), ('lang.classical_nahuatl', 'official', 'Nahuatl (Otomi also spoken)', '纳瓦特尔语（亦讲奥托米语）'), ('rel.aztec_polytheism', 'official', 'The Nahua gods of the Basin', '盆地之纳瓦诸神')],
       TUT: [('eth.mixtec', 'ruling', 'The Mixtec', '米斯特克人'), ('lang.mixtec', 'official', 'Coastal Mixtec', '海岸米斯特克语'), ('rel.american_indigenous', 'official', 'The Mixtec religion', '米斯特克宗教')],
       TEX: [('eth.acolhua', 'ruling', 'The Acolhua', '阿科尔瓦人'), ('lang.classical_nahuatl', 'official', 'Nahuatl, adopted under Techotlalatzin', '纳瓦特尔语，特乔特拉拉钦时采纳'), ('rel.aztec_polytheism', 'official', 'The Nahua gods of the Basin', '盆地之纳瓦诸神')],
       CUL: [('eth.nahua_peoples', 'ruling', 'The Culhua', '库尔瓦人'), ('lang.classical_nahuatl', 'official', 'Nahuatl', '纳瓦特尔语'), ('rel.aztec_polytheism', 'official', 'The cults of Cinteotl and Cihuacoatl', '辛特奥特尔与西瓦科亚特尔之崇拜')],
       TLX: [('eth.tlaxcaltec', 'ruling', 'The Tlaxcaltec', '特拉斯卡拉人'), ('lang.classical_nahuatl', 'official', 'Nahuatl, with Otomi and Pinome', '纳瓦特尔语，并有奥托米语与皮诺梅语'), ('rel.aztec_polytheism', 'official', 'The cult of Camaxtli', '卡马斯特利之崇拜')],
       ZAA: [('eth.zapotec', 'ruling', 'The Zapotec', '萨波特克人'), ('lang.zapotec', 'official', 'Zapotec', '萨波特克语'), ('rel.american_indigenous', 'official', 'The Zapotec religion', '萨波特克宗教')],
       KIC: [('eth.kiche', 'ruling', 'The Kʼicheʼ (Kaweq, Nijaib, Saqik and Ajaw Kʼicheʼ lineages)', '基切人（卡维克、尼哈伊布、萨基克与阿哈乌基切世系）'), ('lang.kiche', 'official', 'Classical Kʼicheʼ', '古典基切语'), ('rel.maya_polytheism', 'official', 'The cult of Tohil', '托希尔之崇拜')],
       KAQ: [('eth.kaqchikel', 'ruling', 'The Kaqchikel (Sotzʼil and Xahil lineages)', '卡克奇克尔人（索齐尔与夏希尔世系）'), ('lang.kaqchikel', 'official', 'Kaqchikel', '卡克奇克尔语'), ('rel.maya_polytheism', 'official', 'The highland Maya gods', '高地玛雅诸神')],
       CHJ: [('eth.kaqchikel', 'ruling', 'The Kaqchikel-speaking Chajoma', '讲卡克奇克尔语之查霍马人'), ('lang.kaqchikel', 'official', 'Kaqchikel', '卡克奇克尔语'), ('rel.maya_polytheism', 'official', 'The highland Maya gods', '高地玛雅诸神')],
       ITZ: [('eth.itza', 'ruling', 'The Itza', '伊察人'), ('lang.itza', 'official', 'Itzaʼ', '伊察语'), ('rel.maya_polytheism', 'official', 'The Itza gods and prophecies of the kʼatun', '伊察诸神与卡吞预言')],
       MAN: [('eth.maya', 'ruling', 'The Xiu and the Yucatec Maya', '修氏与尤卡坦玛雅人'), ('lang.yucatec_maya', 'official', 'Yucatec Maya', '尤卡坦玛雅语'), ('rel.maya_polytheism', 'official', 'The Maya gods', '玛雅诸神')],
       AKC: [('eth.maya', 'ruling', 'The Chel and the Yucatec Maya', '切尔氏与尤卡坦玛雅人'), ('lang.yucatec_maya', 'official', 'Yucatec Maya', '尤卡坦玛雅语'), ('rel.maya_polytheism', 'official', 'The Maya gods (the shrine of Izamal)', '玛雅诸神（伊萨马尔之圣所）')],
       MSQ: [('eth.miskito', 'ruling', 'The Miskito (Tawira and Sambo)', '米斯基托人（塔维拉与桑博）'), ('lang.miskito', 'official', 'Miskito, with English at the court', '米斯基托语，宫廷兼用英语'), ('rel.american_indigenous', 'official', 'The Miskito religion', '米斯基托宗教')]}
ATTR = {'eth': 'ethnic_group', 'lan': 'language', 'rel': 'religion'}
for pid_, lst in ETH.items():
    for sp_ in d.spans(pid_):
        for val, role, nen, nzh in lst:
            A(pid_, ATTR[val[:3]], val, role, nen, nzh, CT if role == 'ruling' else PB, span=int(sp_['span_no']))

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (TOL, 'historiographic', 'Toltec Empire', '托尔特克帝国', 900, 1122, 'The former name in the data and the enwiki title', '本数据原名，亦英文维基标题'),
        (PUR, 'historiographic', 'Purépecha Empire', '普雷佩查帝国', 1300, 1530, 'The enwiki title', '英文维基标题'),
        (PUR, 'alternative', 'Iréchikwa', '伊雷奇夸', 1300, 1530, 'The kingdom in Purépecha', '普雷佩查语之王国名'),
        (AZT, 'historiographic', 'Aztec Empire', '阿兹特克帝国', 1428, 1521, 'The former name in the data and the enwiki title', '本数据原名，亦英文维基标题'),
        (AZC, 'historiographic', 'Tepanec Empire', '特帕内克帝国', 1367, 1428, 'The hegemony of Azcapotzalco (enwiki)', '阿斯卡波察尔科之霸权（英文维基）'),
        (TUT, 'alternative', 'Yucu Dzaa', '尤库萨', 1083, 1522, 'The Mixtec name ("Hill of the Bird")', '米斯特克语名（“鸟之山”）'),
        (TEX, 'historiographic', 'Tetzcoco', '特斯科科', 1337, 1418, 'The capital\'s name, Cliopatria "Texcoco"', '都城之名，Cliopatria作“Texcoco”'),
        (TLX, 'historiographic', 'Confederacy of Tlaxcala', '特拉斯卡拉联盟', 1348, 1521, 'The enwiki name of the state', '英文维基对该国之称呼'),
        (KIC, 'alternative', 'Qʼumarkaj (Utatlán)', '库马尔卡赫（乌塔特兰）', 1400, 1524, 'The kingdom by its capital', '以都城称王国'),
        (KAQ, 'alternative', 'Iximche', '伊希姆切', 1470, 1524, 'The kingdom by its capital', '以都城称王国'),
        (ITZ, 'alternative', 'Kan Ekʼ', '坎·埃克', 1450, 1697, 'The kingdom by its kings\' title (Jones)', '以其王号称王国（琼斯）'),
        (MAN, 'historiographic', 'Tutul-Xiu', '图图尔—修', 1441, 1542, 'The enwiki title', '英文维基标题'),
        (MSQ, 'alternative', 'Miskito Kingdom', '米斯基托王国', 1655, 1749, 'The usual modern spelling', '常见之现代拼法'),
        (MSQ, 'alternative', 'Miskito Kingdom', '米斯基托王国', 1787, 1844, 'The usual modern spelling', '常见之现代拼法')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, aen, azh, p, py, psrc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=psrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NC = ('no Cliopatria layer', 'Cliopatria无该图层')
K = lambda en, zh: (en + '; ' + NC[0], zh + '；' + NC[1])
MEAS = {
    TOL: [(5.6, 1000, 'gis', 'Cliopatria\'s "Toltec" 875–1187, peak 5,605 km²', 'Cliopatria“Toltec”875—1187年，峰值5,605平方公里', 0.08, 1000, 'Tula of 30,000–60,000 and its hinterland', '三至六万人之图拉及其腹地'),
          (3, 1080, 'estimate', *K('the reduced state of the famine years', '饥荒年间缩小之国家'), 0.05, 1080, 'the dispersing city', '人口流散之城市')],
    MAY: [(30, 1250, 'estimate', *K('the northern Yucatán towns of the founding lords', '开创诸领主之尤卡坦北部诸镇'), 0.3, 1250, 'Mayapan and the league\'s towns', '玛雅潘及联盟诸镇'),
          (40, 1400, 'estimate', *K('northern Yucatán under the Cocom', '科科姆氏治下之尤卡坦北部'), 0.4, 1400, 'Mayapan of 15,000–17,000 and the league', '一万五千至一万七千人之玛雅潘及联盟')],
    PUR: [(6, 1400, 'estimate', *K('the Pátzcuaro and Cuitzeo basins', '帕茨夸罗与奎采奥盆地'), 0.2, 1400, 'the lake communities', '湖区诸社群'),
          (75, 1500, 'gis', 'Cliopatria\'s "Michoacán" 1305–1533, peak 74,593 km²; enwiki 75,000 km² (1450)', 'Cliopatria“Michoacán”1305—1533年，峰值74,593平方公里；英文维基作75,000平方公里（1450年）', 1.3, 1500, 'the kingdom at contact', '接触时之王国'),
          (72, 1525, 'estimate', *K('the kingdom under Spanish vassalage', '西班牙宗主权下之王国'), 0.9, 1525, 'after the smallpox of 1520', '1520年天花之后')],
    AZT: [(40, 1460, 'estimate', *K('the Basin, Morelos and the first conquests', '盆地、莫雷洛斯与初期征服'), 1.5, 1460, 'the Basin and its tributaries', '盆地及其纳贡者'),
          (150, 1490, 'estimate', *K('the empire after Axayacatl and Ahuitzotl', '阿哈亚卡特尔与阿维特索特尔之后之帝国'), 4, 1490, 'the empire\'s tributary provinces', '帝国之纳贡诸省'),
          (210, 1515, 'gis', 'Cliopatria\'s "Aztec Triple Alliance" 1429–1520, peak 211,714 km²', 'Cliopatria“Aztec Triple Alliance”1429—1520年，峰值211,714平方公里', 5, 1515, 'the empire at contact', '接触时之帝国'),
          (200, 1520, 'estimate', *K('the empire in the conquest years', '征服年间之帝国'), 4.5, 1520, 'after the smallpox of 1520', '1520年天花之后')],
    AZC: [(3, 1390, 'estimate', *K('the western Basin and its tributaries', '盆地西部及其纳贡者'), 0.25, 1390, 'the Tepanec altepetl', '特帕内克诸城邦'),
          (8, 1420, 'estimate', *K('the whole Basin of Mexico', '全墨西哥盆地'), 0.6, 1420, 'the Basin under Azcapotzalco', '阿斯卡波察尔科治下之盆地')],
    TUT: [(5, 1100, 'estimate', *K('Eight Deer\'s coastal conquests', '八鹿之沿海征服'), 0.05, 1100, 'the new kingdom', '新王国'),
          (12, 1300, 'estimate', *K('the coastal kingdom', '沿海王国'), 0.12, 1300, 'the growing city and its towns', '扩展中之城市及其诸镇'),
          (25, 1500, 'estimate', *K('an empire of more than 25,000 km² (Joyce)', '逾二万五千平方公里之帝国（乔伊斯）'), 0.25, 1500, 'the city of 10,925–21,850 and its empire', '一万零九百二十五至二万一千八百五十人之城市及其帝国')],
    TEX: [(2.6, 1400, 'gis', 'Cliopatria\'s "Texcoco" 1202–1428, peak 2,632 km²', 'Cliopatria“Texcoco”1202—1428年，峰值2,632平方公里', 0.15, 1400, 'Tetzcoco and the Acolhua altepetl', '特斯科科与阿科尔瓦诸城邦')],
    CUL: [(1.2, 1320, 'estimate', *K('Culhuacan and its subject towns on the southern lakes', '库尔瓦坎及其南部湖区属镇'), 0.08, 1320, 'the Culhua towns', '库尔瓦诸镇')],
    TLX: [(1.5, 1400, 'estimate', *K('the four altepetl and the valley', '四城邦与谷地'), 0.12, 1400, 'the confederation', '联盟'),
          (1.6, 1500, 'estimate', *K('the enclave surrounded by the Triple Alliance', '为三方同盟所包围之飞地'), 0.2, 1500, 'Tlaxcallan before the conquest (enwiki gives 300,000 in 1519)', '征服前之特拉斯卡兰（英文维基作1519年三十万）')],
    ZAA: [(3.5, 1420, 'estimate', *K('the Valley of Oaxaca', '瓦哈卡谷地'), 0.12, 1420, 'the Zapotec valley towns', '萨波特克谷地诸镇'),
          (10, 1500, 'estimate', *K('the valley with Tehuantepec', '谷地连同特万特佩克'), 0.2, 1500, 'the kingdom with Tehuantepec', '含特万特佩克之王国')],
    KIC: [(3, 1300, 'estimate', *K('the Chujuyup valley and the first conquests', '丘胡尤普谷地与初期征服'), 0.05, 1300, 'the early kingdom', '早期王国'),
          (25, 1450, 'estimate', *K('the highlands from Soconusco to the Motagua', '自索科努斯科至莫塔瓜河之高地'), 0.4, 1450, 'the kingdom at its widest', '疆域最广之王国'),
          (10, 1500, 'estimate', *K('the reduced kingdom', '缩小之王国'), 0.25, 1500, 'Qʼumarkaj of about 15,000 and its realm', '约一万五千人之库马尔卡赫及其领地')],
    KAQ: [(3, 1480, 'estimate', *K('the Iximche region', '伊希姆切地区'), 0.08, 1480, 'the new kingdom', '新王国'),
          (6, 1510, 'estimate', *K('the kingdom with its conquests from the Kʼicheʼ', '含自基切所取之地之王国'), 0.15, 1510, 'Iximche and its towns', '伊希姆切及其诸镇')],
    CHJ: [(1, 1480, 'estimate', *K('900–1000 km² (enwiki)', '九百至一千平方公里（英文维基）'), 0.018, 1480, '15,000–20,000 people (enwiki)', '一万五千至二万人（英文维基）')],
    ITZ: [(5, 1500, 'estimate', *K('the Petén lake basin', '佩滕湖区'), 0.05, 1500, 'the Itza towns', '伊察诸镇'),
          (6, 1620, 'estimate', *K('the Itza lands around the lake', '湖周伊察之地'), 0.06, 1620, 'the Itza (Jones)', '伊察人（琼斯）'),
          (5.5, 1696, 'estimate', *K('the kingdom on the eve of the conquest', '征服前夕之王国'), 0.055, 1696, 'after the Kowoj war', '科沃赫之战后')],
    MAN: [(4, 1500, 'estimate', *K('the province of Maní', '马尼省'), 0.06, 1500, 'the Xiu towns', '修氏诸镇')],
    AKC: [(3, 1500, 'estimate', *K('the province from Izamal to the coast', '自伊萨马尔至海岸之省'), 0.045, 1500, 'the Chel towns', '切尔氏诸镇')],
    MSQ: [(10, 1690, 'estimate', *K('the coast from Cape Gracias a Dios', '自格拉西亚斯—阿迪奥斯角起之海岸'), 0.008, 1690, 'the Miskito and Sambo', '米斯基托人与桑博人'),
          (15, 1740, 'estimate', *K('the coast under the governor and the general', '总督与将军治下之海岸'), 0.01, 1740, 'the Miskito communities', '米斯基托诸社群'),
          (20, 1800, 'estimate', *K('the shore after the British evacuation', '英国撤离后之海岸'), 0.012, 1800, 'the Miskito communities', '米斯基托诸社群'),
          (25, 1835, 'estimate', *K('the coast to Bluefields', '至布卢菲尔兹之海岸'), 0.015, 1835, 'the Miskito and their dependants', '米斯基托人及其附属')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), m in zip(rows_, MEAS[pid_]):
        a, ay, am, aen, azh, p, py, pen, pzh = m
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        MS(sid, a, ay, am, asrc, aen, azh, p, py, SRC[pid_], pen, pzh)
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a)
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
ev('Fall of Tollan', '托兰之陷落', 'evt.invasion', 1116, 1122, [(TOL, 'affected', EN_)],
   'Northern peoples defeated the Toltecs at Nextalpan and Texcalapan (1116); Huemac abandoned Tollan and hanged himself at Chapultepec (1122)',
   '北方民族于内克斯塔尔潘与特斯卡拉潘击败托尔特克人（1116年）；韦马克弃托兰，自缢于查普尔特佩克（1122年）', CM_, start_precision=CA, end_precision=CA, certainty=DP)
ev('Founding of Mayapan', '玛雅潘之建立', 'evt.unification', 1200, 1200, [(MAY, 'party', ST_)],
   'After Hunac Ceel\'s overthrow of Chichen Itza the lords agreed to found a new capital at Mayapan and chose the Cocom chief as king',
   '胡纳克·塞尔推翻奇琴伊察后，诸领主议定于玛雅潘建新都，推科科姆首领为王', MY_, start_precision=CA, end_precision=CA, certainty=DP)
ev('Tepanec conquest of Culhuacan', '特帕内克征服库尔瓦坎', 'evt.invasion', 1377, 1377, [(AZC, 'party', ''), (CUL, 'affected', EN_)],
   'Azcapotzalco subdued Culhuacan largely with Mexica troops (1377; 1385 in another account)', '阿斯卡波察尔科主要借墨西加之军征服库尔瓦坎（1377年；另说1385年）', CM_, certainty=DP)
ev('Tepanec conquest of Tetzcoco', '特帕内克征服特斯科科', 'evt.war', 1414, 1418, [(AZC, 'party', PH_), (TEX, 'affected', EN_)],
   'Ixtlilxochitl I claimed the Chichimec title (1414); Tezozomoc defeated and killed him and appointed co-rulers at Tetzcoco (1418)',
   '伊斯特利尔索奇特尔一世自称奇奇梅克之主（1414年）；特索索莫克败而杀之，并于特斯科科任命共治者（1418年）', CM_)
ev('Tepanec War', '特帕内克战争', 'evt.war', 1428, 1428, [(AZT, 'party', ST_), (AZC, 'affected', EN_)],
   'Tenochtitlan under Itzcoatl, Tetzcoco under Nezahualcoyotl and Tlacopan defeated Maxtla and sacked Azcapotzalco, founding the Triple Alliance',
   '伊茨科阿特尔之特诺奇蒂特兰、内萨瓦尔科约特尔之特斯科科与特拉科潘击败马克斯特拉，洗劫阿斯卡波察尔科，建立三方同盟', CM_, certainty=CT)
ev('Fall of Mayapan', '玛雅潘之陷落', 'evt.revolt', 1441, 1441, [(MAY, 'affected', EN_), (MAN, 'party', ST_), (AKC, 'party', ST_)],
   'Ah Xiu Xupan\'s revolt killed the Cocom at Mayapan; the city was sacked and abandoned and Yucatán split into kuchkabalob',
   '阿·修·修潘起事，屠灭玛雅潘之科科姆氏；城遭洗劫并废弃，尤卡坦分裂为诸库奇卡巴尔', MY_)
ev('Kaqchikel exodus from Qʼumarkaj', '卡克奇克尔人出走库马尔卡赫', 'evt.revolt', 1470, 1470, [(KIC, 'affected', ''), (KAQ, 'party', ST_)],
   'After the revolt of Kʼiqʼab\'s sons the Kʼicheʼ lords turned on their Kaqchikel allies, who left Qʼumarkaj on the day 13 Iqʼ and founded Iximche',
   '基卡布诸子叛乱后，基切领主转而对付其卡克奇克尔盟友，后者于“十三伊克”日离开库马尔卡赫并建伊希姆切', MY_, start_precision=CA, end_precision=CA)
ev('Purépecha victory over Axayacatl', '普雷佩查战胜阿哈亚卡特尔', 'evt.battle', 1479, 1479, [(PUR, 'party', ''), (AZT, 'affected', '')],
   'An army of the Triple Alliance under Axayacatl invaded the Purépecha kingdom and was destroyed', '阿哈亚卡特尔所率三方同盟之军入侵普雷佩查王国而被歼', CM_)
ev('Kaqchikel victory over the Kʼicheʼ', '卡克奇克尔战胜基切', 'evt.battle', 1491, 1491, [(KAQ, 'party', PH_), (KIC, 'affected', '')],
   'Oxlahuh-Tzʼiʼ and Kablahuh-Tihax captured the Kʼicheʼ kings Tepepul and Itzayul with the idol of Tohil and sacrificed them',
   '奥斯拉胡·齐与卡布拉胡·蒂哈什俘基切王特佩普尔与伊察尤尔及托希尔神像，并将其献祭', MY_, start_precision=CA, end_precision=CA)
ev('Zapotec war with Ahuitzotl', '萨波特克对阿维特索特尔之战', 'evt.war', 1494, 1497, [(ZAA, 'party', ''), (AZT, 'party', '')],
   'Cosijoeza killed the Aztec spies (1494); with Mixtec help the Zapotecs held Guiengola through a seven-month siege and made peace by marriage (1497)',
   '科西霍埃萨处死阿兹特克探子（1494年）；萨波特克人借米斯特克之助坚守吉恩戈拉七月之围，以联姻议和（1497年）', OX_, certainty=DP)
ev('Kʼicheʼ vassalage to the Aztecs', '基切向阿兹特克称臣', 'evt.treaty', 1510, 1510, [(KIC, 'affected', ''), (AZT, 'party', '')],
   'Moctezuma II\'s envoys demanded tribute at Qʼumarkaj and the Kʼicheʼ accepted vassalage; their lord married two daughters of the Aztec ruler',
   '蒙特祖马二世之使者至库马尔卡赫索贡，基切人接受宗主权；其领主娶阿兹特克统治者之二女', MY_)
ev('Cocom ascendancy at Mayapan', '科科姆氏主导玛雅潘', 'evt.succession', 1300, 1300, [(MAY, 'party', PH_)],
   'The Xiu lost control of Mayapan, which was in the hands of the Cocom and their Canul mercenaries by 1300', '修氏失去对玛雅潘之控制，至1300年该城已在科科姆氏及其卡努尔雇佣军之手', MY_, start_precision=CA, end_precision=CA, certainty=DP)
ev('Accession of Moctezuma I', '蒙特祖马一世即位', 'evt.succession', 1440, 1440, [(AZT, 'party', ''), (TLX, 'affected', PH_)],
   'Moctezuma I Ilhuicamina succeeded Itzcoatl; his reign opened the flower wars and the trade embargo against Tlaxcallan', '蒙特祖马一世·伊尔维卡米纳继伊茨科阿特尔；其在位开启对特拉斯卡兰之“花之战争”与贸易封锁', CM_)
ev('Aztec conquest of Coixtlahuaca', '阿兹特克征服科伊斯特拉瓦卡', 'evt.invasion', 1458, 1458, [(AZT, 'party', ''), (TUT, 'affected', PH_)],
   'Moctezuma I conquered Coixtlahuaca after its ruler Atonal killed the Mexica merchants, bringing the Triple Alliance into Oaxaca on Tututepec\'s northern frontier',
   '科伊斯特拉瓦卡统治者阿托纳尔杀墨西加商人后，蒙特祖马一世征服之，三方同盟由此进入瓦哈卡，抵图图特佩克之北境', X2(CM_, OXW), start_precision=CA, end_precision=CA, certainty=DP)
ev('Landing of Cortés', '科尔特斯登陆', 'evt.invasion', 1519, 1519, [(AZT, 'affected', PH_)],
   'Hernán Cortés landed on the Gulf coast (April 1519), founded Veracruz and marched inland to Tenochtitlan', '埃尔南·科尔特斯登陆海湾沿岸（1519年4月），建韦拉克鲁斯，向内陆进军特诺奇蒂特兰', CO_, start_month='4', certainty=CT)
ev('Tlaxcalan alliance with Cortés', '特拉斯卡拉与科尔特斯结盟', 'evt.treaty', 1519, 1519, [(TLX, 'party', '')],
   'After the battles of September 1519 Xicotencatl the Elder and Maxixcatzin persuaded the council to ally with the Spaniards',
   '1519年9月诸战之后，老希科滕卡特尔与马希斯卡钦说服议会与西班牙人结盟', CM_, start_month='9')
ev('Spanish conquest of the Aztec Empire', '西班牙征服阿兹特克帝国', 'evt.invasion', 1519, 1521, [(AZT, 'affected', EN_), (TLX, 'party', EN_)],
   'Cortés entered Tenochtitlan (November 1519), was driven out (June 1520) and with Tlaxcalan and other allies besieged and took the city (13 August 1521)',
   '科尔特斯入特诺奇蒂特兰（1519年11月），被逐（1520年6月），后率特拉斯卡拉等盟军围攻并攻取该城（1521年8月13日）', CO_, certainty=CT)
ev('Zapotec submission to Cortés', '萨波特克归顺科尔特斯', 'evt.treaty', 1521, 1521, [(ZAA, 'affected', EN_)],
   'After the fall of Tenochtitlan Cosijoeza sent envoys to Cortés and the Zapotecs of Tehuantepec guided Alvarado to the coast',
   '特诺奇蒂特兰陷落后科西霍埃萨遣使科尔特斯，特万特佩克之萨波特克人引阿尔瓦拉多至海岸', OX_, certainty=DP)
ev('Spanish conquest of Tututepec', '西班牙征服图图特佩克', 'evt.invasion', 1522, 1522, [(TUT, 'affected', EN_)],
   'Pedro de Alvarado reached Tututepec in February 1522 and took it by 4 March, capturing Coaxintecuhtli', '佩德罗·德阿尔瓦拉多1522年2月抵图图特佩克，3月4日前取之，俘科阿辛特库特利', OX_, start_month='3')
ev('Spanish conquest of Qʼumarkaj', '西班牙征服库马尔卡赫', 'evt.invasion', 1524, 1524, [(KIC, 'affected', EN_), (KAQ, 'party', ''), (CHJ, 'affected', EN_)],
   'Alvarado defeated Tecún Umán near Quetzaltenango, entered Qʼumarkaj on 7 March 1524 and burned its kings; the highland kingdoms fell to the Spanish and their Kaqchikel allies',
   '阿尔瓦拉多于克萨尔特南戈附近击败特昆·乌曼，1524年3月7日入库马尔卡赫并焚死其王；高地诸王国落入西班牙人及其卡克奇克尔盟友之手', CO_, start_month='3', start_day='7')
ev('Kaqchikel revolt', '卡克奇克尔起事', 'evt.revolt', 1524, 1530, [(KAQ, 'party', EN_)],
   'The Kaqchikel abandoned Iximche on 28 August 1524 and fought the Spanish until their kings surrendered on 9 May 1530', '卡克奇克尔人于1524年8月28日弃伊希姆切，与西班牙人作战，至1530年5月9日其王投降', MY_)
ev('Execution of Tangáxuan II', '坦加苏安二世被处死', 'evt.assassination', 1530, 1530, [(PUR, 'affected', EN_)],
   'Nuño de Guzmán had the cazonci tried and executed on 14 February 1530', '努尼奥·德古斯曼审判卡松西，并于1530年2月14日处死之', CM_, start_month='2', start_day='14', certainty=CT)
ev('Otzmal massacre', '奥茨马尔屠杀', 'evt.mass_atrocity', 1536, 1536, [(MAN, 'affected', '')],
   'Nachi Cocom of Sotuta killed the Xiu embassy, with Ah Dzun Xiu, on its pilgrimage to Chichen Itza', '索图塔之纳奇·科科姆于修氏使团赴奇琴伊察朝圣途中杀之，阿·尊·修在内', MY_)
ev('Submission of western Yucatán to Montejo', '尤卡坦西部归顺蒙特霍', 'evt.treaty', 1542, 1542, [(MAN, 'party', EN_), (AKC, 'party', EN_)],
   'Montejo the Younger founded Mérida (6 January 1542); the lord of Maní came to Tʼho on 23 January and the western kuchkabalob submitted; Nachi Cocom was defeated on 10–11 June',
   '小蒙特霍建梅里达（1542年1月6日）；马尼领主于1月23日至特霍，西部诸库奇卡巴尔归顺；纳奇·科科姆于6月10—11日战败', MY_)
ev('Kowoj attack on Nojpetén', '科沃赫袭击诺赫佩滕', 'evt.war', 1696, 1696, [(ITZ, 'affected', '')],
   'The Kowoj attacked Nojpetén and burned nine temples before the Itza drove them out', '科沃赫人袭击诺赫佩滕，焚毁九座神庙，后为伊察人所逐', MY_)
ev('Fall of Nojpetén', '诺赫佩滕之陷落', 'evt.invasion', 1697, 1697, [(ITZ, 'affected', EN_)],
   'Martín de Ursúa stormed the Itza capital on 13 March 1697; the Kan Ekʼ was captured', '马丁·德乌尔苏亚于1697年3月13日攻取伊察都城；坎·埃克被俘', MY_, start_month='3', start_day='13', certainty=CT)
ev('Jamaica–Mosquito agreement of 1720', '1720年牙买加—莫斯基托协定', 'evt.treaty', 1720, 1720, [(MSQ, 'party', PH_)],
   'Governor Nicholas Lawes and King Jeremy agreed that the Miskito would send fifty men against the maroons of the Blue Mountains (25 June 1720)',
   '总督尼古拉斯·劳斯与杰里米王约定米斯基托人出兵五十追剿蓝山逃奴（1720年6月25日）', MQ_, start_month='6', start_day='25')
ev('British protectorate over the Mosquito Shore', '英国对莫斯基托海岸之保护', 'evt.treaty', 1740, 1740, [(MSQ, 'affected', '')],
   'Britain declared its protection of the Miskito (16 March 1740); from 1749 a superintendent at Black River governed the settlements',
   '英国宣布保护米斯基托人（1740年3月16日）；1749年起黑河监督官治理诸定居点', MQ_, start_month='3', start_day='16')
ev('British evacuation of the Mosquito Shore', '英国撤离莫斯基托海岸', 'evt.treaty', 1787, 1787, [(MSQ, 'party', ST_)],
   'Under the Mosquito Convention (1786) the British settlers and superintendent left the shore; Spain\'s attempted settlements failed by 1800',
   '依《莫斯基托协定》（1786年）英国定居者与监督官撤离海岸；西班牙之定居尝试至1800年失败', MQ_)
ev('Re-establishment of the British protectorate over Mosquitia', '英国重建对莫斯基蒂亚之保护', 'evt.treaty', 1844, 1844, [(MSQ, 'affected', EN_)],
   'Britain re-established the protectorate under the governor of Jamaica with an agent and consul-general at Bluefields (9 April 1844)',
   '英国在牙买加总督之下重建保护，派代表兼总领事驻布卢菲尔兹（1844年4月9日）', MQ_, start_month='4', start_day='9', certainty=CT)

# ------------------------------------------------------------------ 9. records (exclusions.csv): D11, D15, D17, D18, D20
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S358)', reason_zh=rzh + '（S358）'))
X('Epiclassic and Classic centres of central Mexico and the Gulf coast: Xochicalco (c. 650–900), Cacaxtla with Xochitécatl (c. 650–900), El Tajín (c. 600–1200) and Cholula before c. 1200',
  '墨西哥中部与海湾沿岸之后古典早期与古典期中心：霍奇卡尔科（约650—900年）、卡卡斯特拉及霍奇特卡特尔（约650—900年）、埃尔塔欣（约600—1200年）与约1200年前之乔卢拉',
  600, 1200, CA, CA, 'non_polity', '', CM_,
  'Tested under tier C, T-C1–T-C7 (S356 C008; S358 D11 a). Each shows a centre over a settlement hierarchy and monuments (Xochicalco\'s Temple of the '
  'Feathered Serpent, whose taluds "depict towns that paid tribute to Xochicalco", and a city of up to 20,000; Cacaxtla\'s palace and murals, "probably '
  'controlling important trade routes" with an enclave of no more than 10,000; El Tajín\'s Pyramid of the Niches and twenty ballcourts over 1,056 ha; the '
  'Great Pyramid of Cholula and the Olmeca-Xicallanca dual rulership), but none shows central administration (T-C4) to the standard of the Monte Albán '
  'slabs or the Teotihuacan grid, and the Classic Veracruz culture as such is recorded with the cultures of X1568. Under D11 b El Tajín would be added '
  '(c. 600–1200, tier C). Cholula after c. 1200 falls under X1579',
  '依证据等级C之T-C1—T-C7检验（S356 C008；S358 D11 a）。各有统辖聚落层级之中心与纪念性建筑（霍奇卡尔科之羽蛇神庙，其斜壁“描绘向霍奇卡尔科纳贡之城镇”，城市至多二万人；卡卡斯特拉之宫殿与壁画，'
  '“或控制重要商路”，飞地人口不过一万；埃尔塔欣之壁龛金字塔与二十座球场，占地1,056公顷；乔卢拉大金字塔与奥尔梅卡—希卡兰卡之双王制），然无一显示达到阿尔班山石板或特奥蒂瓦坎网格水准之'
  '中央管理（T-C4），古典期韦拉克鲁斯文化本身已与X1568诸文化一并记录。依D11 b则埃尔塔欣列入（约600—1200年，证据等级C）。约1200年后之乔卢拉归X1579')
X('Other Postclassic city-states and kingdoms of central Mexico and Oaxaca tested under R1 a: Xaltocan, Chalco, Huexotzinco, Cholula after c. 1200, Metztitlan, Yopitzinco, Coixtlahuaca, Tilantongo with Teozacoalco, and Tehuantepec',
  '依R1 a检验之墨西哥中部与瓦哈卡其他后古典期城邦与王国：哈尔托坎、查尔科、韦霍钦戈、约1200年后之乔卢拉、梅兹蒂特兰、约皮钦科、科伊斯特拉瓦卡、蒂兰通戈连同特奥萨夸尔科，以及特万特佩克',
  1200, 1522, CA, XA, 'filter', AZT, X2(CM_, OXW),
  'Tested on F3 under R1 a (v1.66; S356 C013; S358 D11 a): none held other city-states as dependants for about 25 years on the evidence read, or none '
  'passes I4 with it. Xaltocan "is thought to have been a local center of power capable of exacting tribute", but no rulers are dated and it fell to '
  'Cuauhtitlan and Azcapotzalco (c. 1395); Chalco was a confederacy of four sub-altepetl, each with its own tlatoani, conquered c. 1465; enwiki has no '
  'article on the state of Huexotzinco and its hegemony over the Puebla valley rests on later chronicles; Cholula was a religious centre under two '
  'priest-rulers, allied to Tlaxcallan to 1517 and then to the Aztecs; Metztitlan was "a powerful, independent Otomi state, unconquered by the Aztec '
  'Empire", but no rulers or subject towns are named; Yopitzinco had no state organisation in the sources; Coixtlahuaca names one ruler (Atonal) '
  'before the Mexica conquest (c. 1458); Tilantongo has a full Mixtec dynasty, but after Eight Deer (whose realm is in Tututepec, P02445) it held '
  'other ñuu only by marriage unions with Teozacoalco, not as dependants; Tehuantepec was held by the Zapotec kings of Zaachila (P02449). Metztitlan '
  'and Huexotzinco are the borderline cases',
  '依R1 a（v1.66；S356 C013；S358 D11 a）检验F3：依所读证据，无一以其他城邦为附庸约二十五年，或虽有而不能通过I4。哈尔托坎“被认为是能索取贡赋之地方权力中心”，然无可纪年之统治者，'
  '约1395年为夸乌蒂特兰与阿斯卡波察尔科所灭；查尔科为四个子城邦之联盟，各有特拉托阿尼，约1465年被征服；英文维基无韦霍钦戈国家之条目，其对普埃布拉谷地之霸权仅见于后世编年史；'
  '乔卢拉为二祭司王治下之宗教中心，至1517年与特拉斯卡兰结盟，其后附阿兹特克；梅兹蒂特兰为“强大而独立、未被阿兹特克帝国征服之奥托米国家”，然无具名之统治者或属镇；约皮钦科在史料中无国家组织；'
  '科伊斯特拉瓦卡于墨西加征服（约1458年）前仅载一位统治者（阿托纳尔）；蒂兰通戈有完整之米斯特克王朝，然八鹿（其领地归图图特佩克，P02445）之后仅以与特奥萨夸尔科之联姻合并他邦，而非以之为附庸；'
  '特万特佩克为萨阿奇拉之萨波特克诸王所有（P02449）。梅兹蒂特兰与韦霍钦戈为边缘案例')
X('Other altepetl, ñuu and señoríos of central and western Mexico and Oaxaca (Coyoacan, Xochimilco, Cuauhtitlan, Amecameca, Cuauhnahuac, Huaxtepec and the other city-states of the Basin and Morelos; Cempoala and the Totonac señoríos; the Huastec señoríos; the Matlatzinca of Toluca; the Mixtec ñuu and the Zapotec, Mixe and Chocho señoríos; Ameca, Xalisco, Ayotlan and the western señoríos)',
  '墨西哥中部、西部与瓦哈卡之其他城邦与领主国（科约阿坎、霍奇米尔科、夸乌蒂特兰、阿梅卡梅卡、夸乌纳瓦克、瓦斯特佩克及盆地与莫雷洛斯之其他城邦；森波阿拉与托托纳克诸领主国；瓦斯特克诸领主国；托卢卡之马特拉钦卡；'
  '米斯特克诸邦与萨波特克、米赫、乔乔诸领主国；阿梅卡、哈利斯科、阿约特兰与西部诸领主国）', 1200, 1522, CA, XA, 'filter', AZT, CM_,
  'R1 a (v1.66; S356 C014): several hundred altepetl at once in the Aztec landscape and some 74 city-states in Oaxaca alone, so F1 applies; these held '
  'no other city-states as dependants for about 25 years (most were tributaries whose rulers the hegemons confirmed or installed: Coyoacan under '
  'Maxtla and his son, Tlatelolco and Tlacopan under Tezozomoc\'s sons). Checked by name against the enwiki articles read; none is a borderline case',
  'R1 a（v1.66；S356 C014）：阿兹特克地域同时有数百城邦，仅瓦哈卡即有约七十四个城邦，故适用F1；此等城邦未以其他城邦为附庸约二十五年（多为纳贡者，其统治者由霸主认可或扶立：'
  '科约阿坎由马克斯特拉及其子统治，特拉特洛尔科与特拉科潘由特索索莫克诸子统治）。已逐一对照所读英文维基条目；无边缘案例')
X('Tenochtitlan and Tlatelolco before 1428 (Cliopatria "Tenochtitlan" 1326–1428)', '1428年前之特诺奇蒂特兰与特拉特洛尔科（Cliopatria“Tenochtitlan”1326—1428年）',
  1325, 1428, CA, XA, 'i5_v3', AZC, CM_,
  'S356 C017; S358 D20. The Mexica founded Tenochtitlan (c. 1325) and Tlatelolco (1337) on Tepanec land; their tlatoque from Acamapichtli (c. 1375) '
  'and Cuacuauhpitzahuac (Tezozomoc\'s son, installed at Tlatelolco) paid tribute to Azcapotzalco (P02444) and fought its wars against Culhuacan, '
  'Xaltocan and Tetzcoco, sharing the spoils (V3), until the war of 1428 that founded the Triple Alliance (P00707)',
  'S356 C017；S358 D20。墨西加人在特帕内克之地建特诺奇蒂特兰（约1325年）与特拉特洛尔科（1337年）；自阿卡马皮奇特利（约1375年）与库亚夸乌皮查瓦克（特索索莫克之子，立于特拉特洛尔科）起，'
  '其特拉托阿尼向阿斯卡波察尔科（P02444）纳贡，并为之征战库尔瓦坎、哈尔托坎与特斯科科，分享战利品（V3），至1428年建立三方同盟（P00707）之战止')
X('Tetzcoco (1418–1521) and Tlacopan (1428–1521) under the Tepanecs and as members of the Triple Alliance', '特帕内克治下及作为三方同盟成员之特斯科科（1418—1521年）与特拉科潘（1428—1521年）',
  1418, 1521, XA, XA, 'i5_v3', AZT, CM_,
  'S356 C019; R2 a (v1.66); S358 D20. Tetzcoco 1418–1431 was ruled by Yancuiltzin and Tochpilli, appointed by Tezozomoc under Tepanec suzerainty (V1). '
  'From 1431 under Nezahualcoyotl (to 1472) and Nezahualpilli (to 1515) Tetzcoco kept its own succession, councils, law and the eastern Basin and took '
  'two-fifths of the joint tribute, Tlacopan one-fifth, while the alliance\'s wars were led from Tenochtitlan and Cacamatzin\'s election (1515–1516) '
  'was made under Moctezuma II\'s pressure: under R2 a they are members (I5 v1.12 step 2, the Swiss-canton reading). The Acolhua domain before 1418 is '
  'P02446',
  'S356 C019；R2 a（v1.66）；S358 D20。1418—1431年特斯科科由特索索莫克在特帕内克宗主权下任命之扬奎尔钦与托奇皮利统治（V1）。1431年起在内萨瓦尔科约特尔（至1472年）与内萨瓦尔皮利（至1515年）治下，'
  '特斯科科保有自身继承、议会、法律与盆地东部，分得共同贡赋五分之二，特拉科潘五分之一，而同盟之战事由特诺奇蒂特兰主导，卡卡马钦之推举（1515—1516年）在蒙特祖马二世之压力下进行：'
  '依R2 a二者为成员（I5 v1.12第二步，瑞士州之解读）。1418年前之阿科尔瓦领地为P02446')
X('Kingdom of Nayar, the Cora of the Mesa del Nayar (c. 1530–1722)', '纳亚尔王国，纳亚尔台地之科拉人（约1530—1722年）', 1530, 1722, CA, XA, 'non_polity', '', CM_,
  'Tested under the Kīngitanga reading (S147 R3 a) and I4 (S356 C026; S358 D11 a). The Cora resisted Spanish rule until the conquest of 1722, but the '
  'sources read describe "the last independent Cora communities", whose highest authority was the priesthood of the sun god (the tonatí); no common '
  'ruler with a succession is named. Recorded as a people without a common ruler',
  '依基英伊坦加之解读（S147 R3 a）与I4检验（S356 C026；S358 D11 a）。科拉人抵抗西班牙统治至1722年之征服，然所读史料所述为“最后独立之科拉诸社群”，其最高权威为太阳神之祭司（托纳蒂）；'
  '未载具继承之共同统治者。作为无共同统治者之民族记录')
X('Other Postclassic highland kingdoms and confederations: the Tzʼutujil of Chuitinamit, the Mam of Zaculeu, the Poqomam, the Rabinal and the Pipil confederation of Cuzcatlan',
  '其他后古典期高地王国与联盟：奇蒂纳米特之楚图希尔、萨库莱乌之马姆、波科马姆、拉比纳尔与库斯卡特兰之皮皮尔联盟', 1250, 1528, CA, XA, 'i4', KIC, MY_,
  'Tested on I1 and I4 (S356 C016; S358 D15). The sources read name no succession of two rulers of the Tzʼutujil, the Poqomam or the Rabinal kingdoms; '
  'the Mam capital "was conquered by the Kʼicheʼ Kingdom of Qʼumarkaj", which placed subject kingdoms under its own lineages, and only its last ruler, '
  'Kaybʼil Bʼalam (1525), is named; Cuzcatlan "did not form a unified political system" and its lordships were bound only "in times of war or natural '
  'disasters" (I5 v1.12 step 1 fails)',
  '依I1与I4检验（S356 C016；S358 D15）。所读史料未载楚图希尔、波科马姆或拉比纳尔王国二代相继之统治者；马姆都城“为库马尔卡赫之基切王国所征服”，后者以其自身世系统治属国，仅载末代统治者'
  '卡伊比尔·巴兰（1525年）；库斯卡特兰“未形成统一之政治体系”，其诸领地仅“在战争或天灾之时”联合（I5 v1.12第一步不通过）')
X('Kuchkabalob with one named halach uinik: Sotuta of the Cocom, Ceh Pech, Hocabá-Homún, Can Pech, Chakán Putum, Cochuah and Chetumal (1441–1547)',
  '仅载一位哈拉赫·乌伊尼克之库奇卡巴尔：科科姆氏之索图塔、塞赫佩奇、奥卡瓦—奥蒙、坎佩奇、查坎普图姆、科丘阿与切图马尔（1441—1547年）', 1441, 1547, XA, XA, 'i4', MAY, MY_,
  'Tested singly under the Oceania reading of I1 and on I4 (S356 C020; S358 D17 a). Each had a halach uinik over the batabob, but the sources read name '
  'only one ruler before the conquest: Nachi Cocom of Sotuta (defeated 1542; the Cocom survivor of 1441 is unnamed), Naum Pech of Ceh Pech (from 1470, '
  'capital taken 1538), the Luit family of Hocabá, Ah Kʼiin Peech of Can Pech, Moch Couoh of Chakán Putum (1517), Nakahum Cochuah (1579) and Nachan Kan '
  'of Chetumal (c. 1514–1544). Under D17 b Sotuta would be added (1441–1542)',
  '依I1之大洋洲解读与I4单独检验（S356 C020；S358 D17 a）。各有哈拉赫·乌伊尼克统辖巴塔布，然所读史料于征服前仅载一位统治者：索图塔之纳奇·科科姆（1542年战败；1441年幸存之科科姆氏者未具名）、'
  '塞赫佩奇之瑙姆·佩奇（1470年起，都城1538年陷落）、奥卡瓦之卢伊特家族、坎佩奇之阿·金·佩奇、查坎普图姆之莫奇·科乌奥赫（1517年）、纳卡胡姆·科丘阿（1579年）与切图马尔之纳昌·坎（约1514—1544年）。'
  '依D17 b则索图塔列入（1441—1542年）')
X('Kuchkabalob without a halach uinik: Ah Canul, Cupul, Ekab, Chakan, Chikinchel, Tazes, Uaymil and Dzuluinicob (1441–1547)',
  '无哈拉赫·乌伊尼克之库奇卡巴尔：阿卡努尔、库普尔、埃卡布、查坎、奇金切尔、塔塞斯、瓦伊米尔与苏卢伊尼科布（1441—1547年）', 1441, 1547, XA, XA, 'non_polity', MAY, MY_,
  'Tested under the Oceania reading of I1 (S356 C020; S358 D17 a). These provinces were confederacies of batabil without one ruler: Ah Canul had "no '
  'halach uinik" but a senate of batabob; Cupul "did not have a halach uinik" and its batabil warred with one another; in Ekab the batabob "were '
  'supposed to have equal power"; Chakan "did not seem to have a centralized government"; Chikinchel "does not appear to have been a united province"; '
  'Tazes, Uaymil and Dzuluinicob are barely known',
  '依I1之大洋洲解读检验（S356 C020；S358 D17 a）。此等省份为无单一统治者之巴塔比尔联合：阿卡努尔“无哈拉赫·乌伊尼克”而有巴塔布之元老会；库普尔“无哈拉赫·乌伊尼克”，其诸巴塔比尔互相攻伐；'
  '埃卡布之诸巴塔布“本应权力相等”；查坎“似无中央政府”；奇金切尔“似非统一之省”；塔塞斯、瓦伊米尔与苏卢伊尼科布所知甚少')
X('Maya polities of the southern lowlands: the Kowoj, the Kejache, the Lakandon Chʼol of Lakam Tun, the Manche Chʼol, the Mopan and Muzul territories and the Chinamita (c. 1450–1697)',
  '南部低地之玛雅政体：科沃赫、克哈切、拉卡姆通之拉坎冬乔尔、曼切乔尔、莫潘与穆苏尔之地及奇纳米塔（约1450—1697年）', 1450, 1697, CA, XA, 'non_polity', ITZ, MY_,
  'Tested on I1 (the Oceania reading) and I4 (S356 C022; S358 D18). The Kowoj were "a Maya group and polity" of Zacpetén, Ixlu and Topoxte, rivals of the '
  'Itza, but their leaders are known only from the conquest years (1690s); the Lakandon Chʼol, Manche Chʼol, Kejache, Mopan and Muzul are known as groups '
  'or territories in the Spanish entradas, without a common ruler with a succession (the S352 R1 a reading: leaders known only for the conquest years are '
  '`non_polity`)',
  '依I1（大洋洲解读）与I4检验（S356 C022；S358 D18）。科沃赫为萨克佩滕、伊斯卢与托波克斯特之“玛雅群体与政体”，为伊察之敌，然其首领仅见于征服年间（17世纪90年代）；拉坎冬乔尔、曼切乔尔、'
  '克哈切、莫潘与穆苏尔在西班牙远征中作为群体或地域见载，无具继承之共同统治者（S352 R1 a之解读：仅见于征服年间之首领为`non_polity`）')
X('Chiefdoms of lower Central America: Nicoya, the Nicarao of Kwawkapolkan, the Western Huetar of Garabito, the Eastern Huetar of El Guarco, Pacaca, the cacicazgo of Talamanca, Parita, Natá, Coclé, Veragua and Sulaco-Manianí (c. 1450–1570)',
  '中美洲南部之酋邦：尼科亚、夸乌卡波尔坎之尼加劳、加拉维托之西韦塔尔、埃尔瓜尔科之东韦塔尔、帕卡卡、塔拉曼卡酋长国、帕里塔、纳塔、科克莱、贝拉瓜与苏拉科—马尼亚尼（约1450—1570年）',
  1450, 1570, CA, CA, 'non_polity', '', LC_,
  'Tested singly under the Oceania reading of I1 (S356 C023; S358 D18), with the S352 R1 a reading of the Taíno cacicazgos. The conquerors (1519–1570) '
  'met paramount chiefs with tributary villages, but each is known only for the conquest years: Nicoya, named after its ruler at contact; Garabito with '
  'his vassal peoples; El Guarco and his son Correque; Huetara of Pacaca (1522); Antataura of Parita, who conquered four neighbouring chiefdoms and '
  'died in 1519; Macuilmiquiztli of Kwawkapolkan (1522–1524). Talamanca was "subdivided into autonomous tribes", and Sulaco-Manianí was "a '
  'Lenca-affiliated Indigenous province, rather than a state". No predecessor or dated conquest shows about 25 years of rule',
  '依I1之大洋洲解读单独检验（S356 C023；S358 D18），并参S352 R1 a对泰诺酋长国之解读。征服者（1519—1570年）遇见统辖纳贡村落之最高酋长，然各仅见于征服年间：以其接触时统治者命名之尼科亚；'
  '加拉维托及其附庸诸族；埃尔瓜尔科及其子科雷克；帕卡卡之韦塔拉（1522年）；帕里塔之安塔陶拉，征服四邻酋邦，卒于1519年；夸乌卡波尔坎之马奎尔米基斯特利（1522—1524年）。塔拉曼卡“分为自治诸部落”，'
  '苏拉科—马尼亚尼为“与伦卡相关之原住民省份，而非国家”。无前任或可纪年之征服显示约二十五年之统治')

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
for k in [
    dict(name_en='New Spain: central Mexico, Oaxaca and Michoacán (1521–1821)', name_zh='新西班牙：墨西哥中部、瓦哈卡与米却肯（1521—1821年）', type='colony', start=1521, end=1821,
         admin_polity_ids=SPAIN, native_polity_id=AZT, present_day_codes='MEX', wikidata='Q170603', certainty=CT, source=CO_,
         note_en='W10 (S358): from the fall of Tenochtitlan (1521) the Viceroyalty of New Spain (1535) governed the lands of the Triple Alliance (P00707), '
                 'Tlaxcallan (P02448, a privileged province), Tututepec (P02445, 1522), Zaachila (P02449) and the Purépecha kingdom (P00623, 1530), until '
                 'independence (1821; B3).',
         note_zh='W10（S358）：自特诺奇蒂特兰陷落（1521年）起，新西班牙总督辖区（1535年）治理三方同盟（P00707）、特拉斯卡兰（P02448，特权省份）、图图特佩克（P02445，1522年）、'
                 '萨阿奇拉（P02449）与普雷佩查王国（P00623，1530年）之地，至独立（1821年；B3）。'),
    dict(name_en='Kingdom of Guatemala (1524–1821)', name_zh='危地马拉王国（1524—1821年）', type='colony', start=1524, end=1821, admin_polity_ids=SPAIN,
         native_polity_id=KIC, present_day_codes='GTM;SLV;HND;NIC;CRI', wikidata='Q2077243', certainty=CT, source=CO_,
         note_en='W10 (S358): the conquest of the Kʼicheʼ (P02450), Kaqchikel (P02451) and Chajoma (P02452) kingdoms (1524) began the Spanish province, from '
                 '1543 the Audiencia and Captaincy General of Guatemala, which took in Petén after the fall of the Itza (P02453, 1697), until the '
                 'declaration of independence (15 September 1821; B4).',
         note_zh='W10（S358）：征服基切（P02450）、卡克奇克尔（P02451）与查霍马（P02452）诸王国（1524年）始建西班牙省份，1543年起为危地马拉检审法院与都督府，伊察（P02453）陷落后（1697年）'
                 '并入佩滕，至宣布独立（1821年9月15日；B4）。'),
    dict(name_en='Yucatán (1542–1821)', name_zh='尤卡坦（1542—1821年）', type='colony', start=1542, end=1821, admin_polity_ids=SPAIN, native_polity_id=MAN,
         present_day_codes='MEX', wikidata='Q2556639', certainty=CT, source=CO_,
         note_en='W10 (S358): from the founding of Mérida and the submission of Maní (P02454) and Ah Kin Chel (P02455) in 1542 the Spanish province, later '
                 'the Captaincy General of Yucatán, governed the peninsula (the east by 1547), until independence (1821; B3).',
         note_zh='W10（S358）：自梅里达之建立与马尼（P02454）、阿金切尔（P02455）于1542年归顺起，西班牙省份（后为尤卡坦都督府）治理半岛（东部至1547年），至独立（1821年；B3）。'),
    dict(name_en='British protectorate on the Mosquito Shore (1749–1787)', name_zh='莫斯基托海岸之英国保护地（1749—1787年）', type='protectorate', start=1749, end=1787,
         admin_polity_ids=UK, native_polity_id=MSQ, present_day_codes='NIC;HND', certainty=PB, source=MQ_,
         note_en='W10 (S358): the protectorate declared on 16 March 1740, with a superintendent of the Black River settlements from 1749 until the '
                 'evacuation under the Mosquito Convention (1786–1787); the Miskito kings kept their internal rule (the dependency gap of P02456).',
         note_zh='W10（S358）：1740年3月16日宣布之保护，1749年起设黑河定居点监督官，至依《莫斯基托协定》撤离（1786—1787年）；米斯基托诸王保有内政（P02456之依附中断）。'),
    dict(name_en='British protectorate of the Mosquito Coast (1844–1860)', name_zh='莫斯基托海岸之英国保护地（1844—1860年）', type='protectorate', start=1844, end=1860,
         admin_polity_ids=UK, native_polity_id=MSQ, present_day_codes='NIC;HND', certainty=CT, source=MQ_,
         note_en='W10 (S358): the protectorate re-established under the governor of Jamaica (9 April 1844), with an agent and consul-general at Bluefields '
                 'and Greytown given to the Miskito (1848), until the Treaty of Managua (28 January 1860); the Mosquito Reserve under Nicaraguan sovereignty '
                 'followed (1861–1894; B5).',
         note_zh='W10（S358）：1844年4月9日在牙买加总督之下重建之保护，派代表兼总领事驻布卢菲尔兹，格雷敦归米斯基托人（1848年），至《马那瓜条约》（1860年1月28日）；其后为尼加拉瓜主权下之'
                 '莫斯基托保留地（1861—1894年；B5）。')]:
    AD.append(d.add_administration(**k))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21; the A7 screen, S356)
for pid_, name, rel, qid, nen, nzh in [
    (TOL, 'Toltec', 'same', 'Q187897', 'The layer 875–1187 (peak 5.6 thousand km²); the data has c. 900–1122 (date_check: start 25 years later, end 65 years earlier)', '图层875—1187年（峰值5.6千平方公里）；本数据作约900—1122年（date_check：起始晚25年，终止早65年）'),
    (PUR, 'Michoacán', 'same', 'Q79861', 'The layer 1305–1533 (peak 74.6 thousand km²); the data has c. 1300–1530', '图层1305—1533年（峰值74.6千平方公里）；本数据作约1300—1530年'),
    (AZT, 'Aztec Triple Alliance', 'same', 'Q2608489', 'The layer 1429–1520 (peak 211.7 thousand km²); the data has 1428–1521', '图层1429—1520年（峰值211.7千平方公里）；本数据作1428—1521年'),
    (MAY, 'Later Mayan City-States', 'part', 'Q28567', 'Mayapan lies within Cliopatria\'s later lowland entity (850–1546)', '玛雅潘属Cliopatria之后期低地实体（850—1546年）'),
    (MAN, 'Later Mayan City-States', 'part', 'Q28567', 'Maní lies within Cliopatria\'s later lowland entity (850–1546)', '马尼属Cliopatria之后期低地实体（850—1546年）'),
    (AKC, 'Later Mayan City-States', 'part', 'Q28567', 'Ah Kin Chel lies within Cliopatria\'s later lowland entity (850–1546)', '阿金切尔属Cliopatria之后期低地实体（850—1546年）'),
    (TEX, 'Texcoco', 'same', 'Q1178043', 'The layer 1202–1428 (peak 2.6 thousand km²); the data has c. 1337–1418 (date_check: start 135 years later, end 10 years earlier)', '图层1202—1428年（峰值2.6千平方公里）；本数据作约1337—1418年（date_check：起始晚135年，终止早10年）'),
    (ITZ, 'Itza Mayans', 'same', 'Q606377', 'The layer 1547–1699 (peak 33.2 thousand km²); the data has c. 1450–1697 (date_check: start 97 years earlier)', '图层1547—1699年（峰值33.2千平方公里）；本数据作约1450—1697年（date_check：起始早97年）'),
    (MSQ, 'Mosquito Kingdom', 'same', 'Q1165546', 'The layer 1853–1859 falls in the second British protectorate (A0901), after the data\'s second span (date_check: no overlap)', '图层1853—1859年落在第二次英国保护期（A0901），在本数据第二区间之后（date_check：无重叠）')]:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=qid, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
ME = g('C', 'Maize farming, markets and tribute.', '玉米农业、集市与贡赋。')
MW = g('C', 'Raids and captive-taking wars.', '劫掠与俘虏之战。')
TW = g('B', 'Conquests of neighbouring city-states.', '征服邻近城邦。')
NC_ = g('C', 'Codices, temples and local crafts.', '抄本、神庙与本地工艺。')
NT = g('C', 'Mesoamerican stone and chinampa technique.', '中美洲石构与浮园技术。')
KG = g('C', 'A tlatoani or king with a small court.', '特拉托阿尼或国王与小宫廷。')
HG = g('B', 'A king ruling tributary city-states.', '统辖纳贡城邦之王。')
SO = g('C', 'Nobles over commoner farmers.', '贵族统治平民农夫。')
CH = g('C', 'Chiefly rule over kin communities.', '酋长统治亲族社群。')
RT = {
  TOL: [CC(g('B', 'Obsidian and long-distance trade.', '黑曜石与远程贸易。'), TW, g('B', 'The Atlanteans and the Burnt Palace.', '亚特兰蒂斯石柱与焚宫。'), NT, HG, g('B', 'A multi-ethnic city of migrants.', '多民族移民之城。')),
        CC(g('C', 'Famine of 1070–1077.', '1070—1077年之饥荒。'), g('C', 'Civil and religious wars; defeat in 1116.', '内战与宗教战争；1116年战败。'), NC_, NT, KG, g('C', 'Factions and emigration.', '派系与外迁。'))],
  MAY: [CC(ME, MW, NC_, NT, g('C', 'A council of resident lords.', '驻都诸领主之议会。'), SO),
        CC(g('B', 'Coastal trade and tribute of the league.', '海岸贸易与联盟之贡赋。'), g('C', 'Canul mercenaries; civil strife.', '卡努尔雇佣军；内乱。'), g('B', 'The Castillo and the codices of the league.', '城堡金字塔与联盟之抄本。'), NT,
           g('B', 'Joint rule of the northern lords.', '北部诸领主之共治。'), SO)],
  PUR: [CC(g('C', 'Lake fishing and farming.', '湖区渔业与农业。'), TW, NC_, NT, g('C', 'Three lords of the lake seats.', '湖区三都之领主。'), SO),
        CC(g('B', 'Tribute, markets and metal goods.', '贡赋、集市与金属制品。'), g('A', 'Defeated the Aztec army in 1479.', '1479年击败阿兹特克之军。'), g('B', 'The yácatas of Tzintzuntzan.', '钦宗灿之雅卡塔。'),
           g('A', 'Copper, bronze and silver metallurgy.', '铜、青铜与银冶金。'), g('A', 'A centralised territorial state.', '中央集权之领土国家。'), g('B', 'Multi-ethnic frontier settlers.', '多民族之边疆移民。')),
        CC(g('C', 'Tribute shared with Cortés.', '与科尔特斯分享贡赋。'), g('D', 'Submitted without battle.', '未战而降。'), NC_, g('A', 'Copper, bronze and silver metallurgy.', '铜、青铜与银冶金。'), g('C', 'A cazonci under Spanish vassalage.', '西班牙宗主权下之卡松西。'), g('C', 'Smallpox and disorder.', '天花与动乱。'))],
  AZT: [CC(g('B', 'Chinampas and tribute of the Basin.', '浮园与盆地之贡赋。'), g('A', 'Conquest of the Basin and Morelos.', '征服盆地与莫雷洛斯。'), g('B', 'Nezahualcoyotl\'s poetry and law.', '内萨瓦尔科约特尔之诗与法。'),
           g('B', 'Aqueducts and causeways of Tenochtitlan.', '特诺奇蒂特兰之引水渠与堤道。'), g('B', 'A three-city alliance with joint tribute.', '共享贡赋之三城同盟。'), SO),
        CC(g('A', 'Tribute of dozens of provinces.', '数十省之贡赋。'), g('A', 'Ahuitzotl\'s conquests to Soconusco.', '阿维特索特尔征至索科努斯科。'), g('A', 'The Templo Mayor and the Sun Stone.', '大神庙与太阳石。'),
           g('B', 'Aqueducts and causeways of Tenochtitlan.', '特诺奇蒂特兰之引水渠与堤道。'), g('A', 'A hegemonic tributary empire.', '霸权式纳贡帝国。'), g('B', 'Merchants, nobles and commoners in calpolli.', '商人、贵族与卡尔波利之平民。')),
        CC(g('A', 'The great market of Tlatelolco.', '特拉特洛尔科之大集市。'), g('A', 'Wars on every frontier.', '各边疆之战事。'), g('A', 'Codices, poetry and sculpture.', '抄本、诗歌与雕塑。'),
           g('B', 'Aqueducts and causeways of Tenochtitlan.', '特诺奇蒂特兰之引水渠与堤道。'), g('A', 'A centralised imperial court.', '中央集权之帝国宫廷。'), g('B', 'A large city of some 200,000.', '约二十万人之大城。')),
        CC(g('C', 'Tribute collapsed in the war.', '贡赋于战争中崩溃。'), g('C', 'Lost Tenochtitlan in 1521.', '1521年失特诺奇蒂特兰。'), g('A', 'Codices, poetry and sculpture.', '抄本、诗歌与雕塑。'),
           g('B', 'Aqueducts and causeways of Tenochtitlan.', '特诺奇蒂特兰之引水渠与堤道。'), g('C', 'Three rulers in two years.', '两年内三易其主。'), g('D', 'Smallpox and siege famine.', '天花与围城之饥。'))],
  AZC: [CC(ME, TW, NC_, NT, HG, SO),
        CC(g('B', 'Tribute of the whole Basin.', '全盆地之贡赋。'), g('B', 'Conquered Tetzcoco in 1418.', '1418年征服特斯科科。'), NC_, NT, g('B', 'Sons installed in subject cities.', '诸子分立于属邦。'), SO)],
  TUT: [CC(ME, g('B', 'Eight Deer\'s conquests.', '八鹿之征服。'), g('B', 'Founding rites in the codices.', '抄本所载之建国仪式。'), NT, KG, SO),
        CC(g('B', 'Cotton, cacao and feather tribute.', '棉花、可可与羽毛贡赋。'), MW, NC_, NT, KG, SO),
        CC(g('B', 'Cotton exports and metallurgy.', '棉花输出与冶金。'), g('B', 'Held the coast against the Aztecs.', '抵御阿兹特克保有海岸。'), g('B', 'The Codex Colombino and carved monuments.', '《科隆比诺抄本》与石刻。'),
           g('B', 'Lost-wax casting moulds.', '失蜡铸造模具。'), g('B', 'Governors in conquered towns.', '于所征服诸镇设总督。'), g('B', 'Commoners with access to luxuries.', '平民亦可得奢侈品。'))],
  TEX: [CC(ME, TW, NC_, NT, HG, SO)],
  CUL: [CC(ME, TW, g('B', 'The prestige of Toltec descent.', '托尔特克血统之威望。'), NT, HG, SO)],
  TLX: [CC(ME, TW, NC_, NT, g('B', 'A council of teteuctin and four lords.', '特库特利议会与四领主。'), SO),
        CC(g('D', 'Under an Aztec trade embargo.', '遭阿兹特克贸易封锁。'), g('B', 'Held out against the flower wars.', '于“花之战争”中坚守。'), NC_, NT,
           g('B', 'A council of teteuctin and four lords.', '特库特利议会与四领主。'), g('B', 'Otomi refugees settled on the frontier.', '奥托米难民定居边疆。'))],
  ZAA: [CC(ME, TW, NC_, NT, KG, SO),
        CC(g('B', 'Salt, gold and cochineal.', '盐、金与胭脂虫。'), g('B', 'Held Guiengola against Ahuitzotl.', '坚守吉恩戈拉抵御阿维特索特尔。'), NC_, NT, g('B', 'Kingdom with Tehuantepec.', '含特万特佩克之王国。'), SO)],
  KIC: [CC(ME, TW, NC_, NT, KG, SO),
        CC(g('B', 'Tribute of the highland peoples.', '高地诸族之贡赋。'), g('A', 'Kʼiqʼab\'s conquests to Soconusco.', '基卡布征至索科努斯科。'), g('B', 'Qʼumarkaj\'s temples and the Popol Vuh tradition.', '库马尔卡赫之神庙与《波波尔·乌》传统。'), NT,
           g('B', 'Four ruling lineages choose the king.', '四大世系推选国王。'), SO),
        CC(ME, g('C', 'Defeated by the Kaqchikel.', '败于卡克奇克尔。'), NC_, NT, KG, SO)],
  KAQ: [CC(ME, MW, NC_, NT, g('C', 'Two kings of two lineages.', '二世系之二王。'), SO),
        CC(ME, g('B', 'Defeated and captured the Kʼicheʼ kings.', '击败并俘获基切诸王。'), g('B', 'Iximche and the Annals of the Kaqchikels.', '伊希姆切与《卡克奇克尔年鉴》。'), NT, g('C', 'Two kings of two lineages.', '二世系之二王。'), SO)],
  CHJ: [CC(ME, MW, NC_, NT, KG, SO)],
  ITZ: [CC(ME, MW, NC_, NT, KG, SO),
        CC(ME, g('B', 'Destroyed Spanish expeditions.', '歼灭西班牙远征队。'), NC_, NT, g('C', 'King and council of lords.', '国王与领主议会。'), SO),
        CC(ME, g('C', 'Lost Nojpetén to Ursúa.', '诺赫佩滕为乌尔苏亚所夺。'), NC_, NT, g('C', 'King and council of lords.', '国王与领主议会。'), g('C', 'War with the Kowoj.', '与科沃赫交战。'))],
  MAN: [CC(ME, MW, NC_, NT, g('C', 'A halach uinik over town batabob.', '哈拉赫·乌伊尼克统辖诸镇巴塔布。'), SO)],
  AKC: [CC(ME, MW, NC_, NT, g('C', 'A halach uinik over town batabob.', '哈拉赫·乌伊尼克统辖诸镇巴塔布。'), SO)],
  MSQ: [CC(g('C', 'Turtle, slaving and trade with the English.', '玳瑁、掳奴与对英贸易。'), g('B', 'Raids on the Spanish frontier.', '袭击西班牙边境。'), g('D', 'Little lasting culture recorded.', '少有持久之文化记载。'),
           g('C', 'Firearms and canoes.', '火器与独木舟。'), CH, CH),
        CC(g('C', 'Turtle, slaving and trade with the English.', '玳瑁、掳奴与对英贸易。'), g('B', 'Raids and hunts for maroons.', '袭掠并追剿逃奴。'), g('D', 'Little lasting culture recorded.', '少有持久之文化记载。'),
           g('C', 'Firearms and canoes.', '火器与独木舟。'), g('C', 'King with governor and general.', '国王与总督、将军。'), CH),
        CC(g('C', 'Turtle and the Belize trade.', '玳瑁与伯利兹贸易。'), g('C', 'Held off Spanish settlement.', '阻止西班牙定居。'), g('D', 'Little lasting culture recorded.', '少有持久之文化记载。'),
           g('C', 'Firearms and canoes.', '火器与独木舟。'), g('C', 'King with governor and general.', '国王与总督、将军。'), CH),
        CC(g('C', 'Land grants and the Belize trade.', '授地与伯利兹贸易。'), OR, g('D', 'Little lasting culture recorded.', '少有持久之文化记载。'),
           g('C', 'Firearms and canoes.', '火器与独木舟。'), g('C', 'Regencies under British influence.', '英国影响下之摄政。'), CH)]}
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
    if pid_ in NEWP:
        d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert NEWP == ['P02444', 'P02445', 'P02446', 'P02447', 'P02448', 'P02449', 'P02450', 'P02451', 'P02452', 'P02453', 'P02454', 'P02455', 'P02456'], NEWP
assert XS == ['X1578', 'X1579', 'X1580', 'X1581', 'X1582', 'X1583', 'X1584', 'X1585', 'X1586', 'X1587', 'X1588'], XS
assert AD == ['A0897', 'A0898', 'A0899', 'A0900', 'A0901'], AD

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
