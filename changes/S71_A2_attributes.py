"""S71 — Stage 3 A2 applied: schema v1.6, standards v1.28 (Xuhui approved S70 D1–D16, 2026-11-08; D2 with a 5% cutoff and a `small` band).

What this script changes (data and vocabularies; the schema, validator and docs change with it):
  1. vocab/ideologies.csv (new, S70 D5) with 15 seed terms; enums for the new attribute, roles, bands and vocabulary levels.
  2. vocab/government_types.csv: parent nodes (monarchy, republic, authoritarian regime), gov.personalist, "Autocratic monarchy",
     definitions written as tests (D11).
  3. vocab/places.csv: place.itinerant (D10).
  4. One pass over the three vocabularies (D7–D9): levels, parents, labels, ISO 639-3 and Glottolog codes; stage terms without their
     own ISO 639-3 code merged into their language (D8), e.g. the seven Latin terms into lang.latin; "Musikism" -> Shona traditional
     religion; ethnic groupings by language (not descent).
  5. Religion rows that are ideologies move to the new attribute (D5): Confucianism (28) and Legalism (1) as they were; State atheism
     in 20 communist party-states -> Marxism–Leninism; State atheism in the Comoros 1975–1978 and the Republic of Afghanistan 1987–1992
     removed (neither Marxist–Leninist; checked in the batch); the 41 "Secularity" rows removed (not a religion, and wrong in several
     cases, e.g. the United Kingdom has an established church): state secularism is entered as an ideology, per polity, in the batches.
Moved rows keep an empty source: they are legacy values, re-assessed in the Stage 3 batches like every other legacy attribute row.
Wikidata QIDs are not filled here (the workspace cannot reach Wikidata); they are added in the batches.

Run from the repo root:  python changes/S71_A2_attributes.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))

# the new vocabulary file must exist before the data are loaded
if not os.path.exists('vocab/ideologies.csv'):
    with open('vocab/ideologies.csv', 'w', encoding='utf-8', newline='') as f:
        f.write('id,en,zh,parent,note_en,note_zh,wikidata\n')
from edit_ops import Data

d = Data('.', session='S71')
d.add_source('iso6393', 'SIL International, ISO 639-3 code tables (via the iso-codes data in pycountry 26.2.16)',
             'https://iso639-3.sil.org/', '2026-11-08')
d.add_source('glottolog', 'Hammarström, Forkel, Haspelmath & Bank, Glottolog 5.2.1 (glottolog-cldf)', 'https://glottolog.org/', '2026-11-08')
W, LG = 'enwiki', 'iso6393;glottolog'

LANG = """# id | action | en | zh | iso639_3 | glottocode | level | parent | note
## new parent terms (families and branches)
lang.indo_european|new|Indo-European|印欧语系||indo1319|family||
lang.afro_asiatic|new|Afro-Asiatic|亚非语系||afro1255|family||
lang.sino_tibetan|new|Sino-Tibetan|汉藏语系||sino1245|family||
lang.turkic|new|Turkic|突厥语系||turk1311|family||
lang.mongolic_khitan|new|Mongolic-Khitan|蒙古-契丹语系||mong1349|family||
lang.tungusic|new|Tungusic|通古斯语系||tung1282|family||
lang.japonic|new|Japonic|日本语系||japo1237|family||
lang.koreanic|new|Koreanic|朝鲜语系||kore1284|family||
lang.austronesian|new|Austronesian|南岛语系||aust1307|family||
lang.austroasiatic|new|Austroasiatic|南亚语系||aust1305|family||
lang.tai_kadai|new|Tai-Kadai|壮侗语系||taik1256|family||
lang.dravidian|new|Dravidian|达罗毗荼语系||drav1251|family||
lang.uralic|new|Uralic|乌拉尔语系||ural1272|family||
lang.kartvelian|new|Kartvelian|南高加索语系||kart1248|family||
lang.abkhaz_adyge|new|Abkhaz-Adyge|西北高加索语系||abkh1242|family||
lang.hurro_urartian|new|Hurro-Urartian|胡里-乌拉尔图语系||hurr1239|family||
lang.atlantic_congo|new|Atlantic-Congo|大西洋-刚果语系||atla1278|family||
lang.mande|new|Mande|曼德语系||mand1469|family||
lang.nilotic|new|Nilotic|尼罗语系||nilo1247|family||
lang.central_sudanic|new|Central Sudanic|中苏丹语系||cent2225|family||
lang.maban|new|Maban|马班语系||maba1274|family||
lang.nubian|new|Nubian|努比亚语系||nubi1251|family||
lang.ta_ne_omotic|new|Ta-Ne-Omotic|奥摩语系||gong1255|family||
lang.mayan|new|Mayan|玛雅语系||maya1287|family||
lang.uto_aztecan|new|Uto-Aztecan|犹他-阿兹特克语系||utoa1244|family||
lang.north_halmahera|new|North Halmahera|北哈马黑拉语系||nort2923|family||
lang.germanic|new|Germanic|日耳曼语族||germ1287|branch|lang.indo_european|
lang.italic|new|Italic|意大利语族||ital1284|branch|lang.indo_european|
lang.romance|new|Romance|罗曼语族||roma1334|branch|lang.italic|
lang.slavic|new|Slavic|斯拉夫语族||slav1255|branch|lang.indo_european|
lang.celtic|new|Celtic|凯尔特语族||celt1248|branch|lang.indo_european|
lang.hellenic|new|Greek (Hellenic)|希腊语族||gree1276|branch|lang.indo_european|
lang.indo_aryan|new|Indo-Aryan|印度-雅利安语支||indo1321|branch|lang.indo_european|
lang.iranian|new|Iranian|伊朗语支||iran1269|branch|lang.indo_european|
lang.anatolian|new|Anatolian|安纳托利亚语族||anat1257|branch|lang.indo_european|
lang.semitic|new|Semitic|闪米特语族||semi1276|branch|lang.afro_asiatic|
lang.aramaic|new|Aramaic|阿拉米语支||aram1259|branch|lang.semitic|
lang.berber|new|Berber|柏柏尔语族||berb1260|branch|lang.afro_asiatic|
lang.cushitic|new|Cushitic|库希特语族||cush1243|branch|lang.afro_asiatic|
lang.chadic|new|Chadic|乍得语族||chad1250|branch|lang.afro_asiatic|
lang.sinitic|new|Sinitic|汉语族||sini1245|branch|lang.sino_tibetan|
lang.oghuz|new|Oghuz|乌古斯语支||oghu1243|branch|lang.turkic|
lang.mongolic|new|Mongolic|蒙古语族||mong1329|branch|lang.mongolic_khitan|
lang.bantu|new|Bantu (Narrow Bantu)|班图语支||narr1281|branch|lang.atlantic_congo|
lang.vietic|new|Vietic|越芒语支||viet1250|branch|lang.austroasiatic|
lang.polynesian|new|Polynesian|波利尼西亚语支||poly1242|branch|lang.austronesian|
## new language terms
lang.egyptian|new|Egyptian (Ancient)|古埃及语|egy|egyp1246|language|lang.afro_asiatic|ISO 639-3 codes Egyptian as one language (Old, Middle, Late Egyptian and Demotic are stages without their own code; Coptic is separate)
lang.literary_chinese|new|Literary Chinese|文言文|lzh|lite1248|language|lang.sinitic|Written standard of administration in China and the Sinosphere until the early 20th century (S70 D8: official rows)
lang.classical_tibetan|new|Classical Tibetan|古典藏语|xct|clas1254|language|lang.sino_tibetan|
lang.old_tibetan|new|Old Tibetan|古藏语|otb||language|lang.sino_tibetan|
lang.cebuano|new|Cebuano|宿务语|ceb|cebu1242|language|lang.austronesian|
lang.balinese|new|Balinese|巴厘语|ban|bali1278|language|lang.austronesian|
lang.tagalog|new|Tagalog|他加禄语|tgl|taga1270|language|lang.austronesian|
lang.scots|new|Scots|苏格兰语|sco|scot1243|language|lang.germanic|
lang.afrikaans|new|Afrikaans|阿非利卡语|afr|afri1274|language|lang.germanic|
## merges (stage or variant without its own ISO 639-3 code -> language)
lang.classical_latin|merge:lang.latin|||||||Latin is one language in ISO 639-3 (lat)
lang.ecclesiastical_latin|merge:lang.latin|||||||
lang.late_latin|merge:lang.latin|||||||
lang.medieval_latin|merge:lang.latin|||||||
lang.renaissance_latin|merge:lang.latin|||||||
lang.old_latin|merge:lang.latin|||||||
lang.archaic_egyptian|merge:lang.egyptian|||||||
lang.old_egyptian|merge:lang.egyptian|||||||
lang.middle_egyptian|merge:lang.egyptian|||||||
lang.late_egyptian|merge:lang.egyptian|||||||
lang.demotic_egyptian|merge:lang.egyptian|||||||
lang.koine_greek|merge:lang.ancient_greek|||||||
lang.medieval_greek|merge:lang.ancient_greek|||||||
lang.old_arabic|merge:lang.arabic|||||||
lang.classical_malay|merge:lang.malay|||||||
lang.classical_cebuano|merge:lang.cebuano|||||||
lang.early_nahuatl|merge:lang.classical_nahuatl|||||||
lang.early_middle_japanese|merge:lang.japanese|||||||
lang.late_middle_japanese|merge:lang.japanese|||||||
lang.early_modern_irish|merge:lang.irish|||||||
lang.early_modern_spanish|merge:lang.spanish|||||||
lang.early_new_high_german|merge:lang.german|||||||
lang.middle_danish|merge:lang.danish|||||||
lang.middle_polish|merge:lang.polish|||||||
lang.middle_burmese|merge:lang.burmese|||||||
lang.middle_georgian|merge:lang.georgian|||||||
lang.middle_javanese|merge:lang.javanese|||||||
lang.middle_tamil|merge:lang.tamil|||||||
lang.middle_vietnamese|merge:lang.vietnamese|||||||
lang.old_vietnamese|merge:lang.vietnamese|||||||
lang.proto_vietnamese|merge:lang.vietnamese|||||||
lang.old_albanian|merge:lang.albanian|||||||
lang.old_thai|merge:lang.thai|||||||
lang.old_balinese|merge:lang.balinese|||||||
lang.old_tagalog|merge:lang.tagalog|||||||
lang.old_church_slavonic|merge:lang.church_slavonic|||||||
lang.old_russian|merge:lang.old_east_slavic|||||||
lang.orkhon_turkic|merge:lang.old_turkic|||||||
lang.kalmyk_oirat|merge:lang.oirat|||||||
lang.old_anatolian_turkish|merge:lang.ottoman_turkish|||||||
lang.proto_khmeric|merge:lang.old_khmer|||||||
lang.elu|merge:lang.sinhala|||||||
lang.hindavi|merge:lang.hindi|||||||
lang.khasa|merge:lang.nepali|||||||
lang.proto_slavic|merge:lang.slavic|||||||A reconstructed proto-language is not a recorded language; the Slavic branch is used with a note in the batch
lang.old_berber|merge:lang.berber|||||||No code; the Berber branch is used until the batch names a language
lang.afrikaan|merge:lang.afrikaans|||||||Label typo (Afrikaan); the language is Afrikaans
lang.scot|merge:lang.scots|||||||Label fix (Scot); the language is Scots
## existing terms (keep): label changes, codes, level, parent
lang.abkhaz|keep|||abk|abkh1244|language|lang.abkhaz_adyge|
lang.acehnese|keep|||ace|achi1257|language|lang.austronesian|
lang.afar|keep|||aar|afar1241|language|lang.cushitic|
lang.african_romance|keep|||||language|lang.romance|No ISO 639-3 or Glottolog code (poorly attested)
lang.aja|keep|Aja (Gbe)||ajg|ajab1235|language|lang.atlantic_congo|
lang.akan|keep|||aka|akan1250|language|lang.atlantic_congo|
lang.akkadian|keep|||akk|akka1240|language|lang.semitic|
lang.albanian|keep|||sqi|alba1267|language|lang.indo_european|ISO 639-3 macrolanguage
lang.amharic|keep|||amh|amha1245|language|lang.semitic|
lang.ammonite|keep||||ammo1234|language|lang.semitic|
lang.amorite|keep||||amor1239|language|lang.semitic|
lang.ancient_greek|keep|Ancient Greek (to 1453)|古希腊语（至1453年）|grc|anci1242|language|lang.hellenic|ISO 639-3 grc covers Archaic, Classical, Koine and Medieval (Byzantine) Greek to 1453
lang.arabic|keep|||ara||language|lang.semitic|ISO 639-3 macrolanguage (spoken varieties); the written standard is Standard Arabic
lang.ardhamagadhi_prakrit|keep|||pka||language|lang.indo_aryan|
lang.armenian|keep|||hye|nucl1235|language|lang.indo_european|
lang.avestan|keep|||ave|aves1237|language|lang.iranian|
lang.azerbaijani|keep|||aze||language|lang.oghuz|ISO 639-3 macrolanguage
lang.bactrian|keep|||xbc|bact1239|language|lang.iranian|
lang.bagirmi|keep|||bmi|bagi1246|language|lang.central_sudanic|
lang.balhae|keep|||||language||Language of Balhae; no ISO 639-3 or Glottolog code (unattested)
lang.bambara|keep|||bam|bamb1269|language|lang.mande|
lang.bamum|keep|||bax|bamu1253|language|lang.atlantic_congo|
lang.banjarese|keep|||bjn|banj1239|language|lang.austronesian|
lang.belarusian|keep|||bel|bela1254|language|lang.slavic|
lang.bengali|keep|||ben|beng1280|language|lang.indo_aryan|
lang.biblical_hebrew|keep|Biblical (Ancient) Hebrew||hbo|anci1244|language|lang.semitic|
lang.bislama|keep|||bis|bisl1239|language|lang.germanic|
lang.brunei_malay|keep|||kxd|brun1242|language|lang.austronesian|
lang.bulgar|keep|Bulgar (Bolgarian)||xbo|bolg1250|language|lang.turkic|
lang.bulgarian|keep|||bul|bulg1262|language|lang.slavic|
lang.burmese|keep|||mya|nucl1310|language|lang.sino_tibetan|
lang.bushong|keep|||buf|bush1247|language|lang.bantu|
lang.cantonese|keep|Cantonese (Yue)||yue|yuec1235|language|lang.sinitic|
lang.catalan|keep|||cat|stan1289|language|lang.romance|
lang.chagatai_turkic|keep|||chg|chag1247|language|lang.turkic|
lang.cham|keep||||cham1328|language|lang.austronesian|Western and Eastern Cham have separate ISO codes (cja, cjm)
lang.chewa|keep|||nya|nyan1308|language|lang.bantu|
lang.chinese|keep|||zho||language|lang.sinitic|ISO 639-3 macrolanguage
lang.church_slavonic|keep|Church Slavonic (incl. Old Church Slavonic)||chu|chur1257|language|lang.slavic|
lang.classical_arabic|keep|Standard Arabic (Classical and Modern)|标准阿拉伯语（古典及现代）|arb|stan1318|language|lang.semitic|ISO 639-3 arb: the written standard (S70 D8: official rows)
lang.classical_armenian|keep|||xcl|clas1249|language|lang.indo_european|
lang.classical_maya|keep|Classic Maya (Epigraphic Mayan)||emy|epig1241|language|lang.mayan|
lang.classical_nahuatl|keep|||nci|clas1250|language|lang.uto_aztecan|
lang.comorian|keep|||||language|lang.bantu|Four Comorian languages have separate ISO codes (zdj, wni, swb, wlc)
lang.crimean_tatar|keep|||crh|crim1257|language|lang.turkic|
lang.cumbric|keep|||xcb||language|lang.celtic|
lang.czech|keep|||ces|czec1258|language|lang.slavic|
lang.dacian|keep|||xdc|daci1234|language|lang.indo_european|
lang.dahalik|keep|||dlk|daha1247|language|lang.semitic|
lang.danish|keep|||dan|dani1285|language|lang.germanic|
lang.dardanian|keep|||||language||No ISO 639-3 or Glottolog code (unattested)
lang.dhundari|keep|||dhd|dhun1238|language|lang.indo_aryan|
lang.di|keep|Di (氐)||||language||Language of the Di people; no ISO 639-3 or Glottolog code (unattested)
lang.dutch|keep|||nld|dutc1256|language|lang.germanic|
lang.dyula|keep|||dyu|dyul1238|language|lang.mande|
lang.dzongkha|keep|||dzo|dzon1239|language|lang.sino_tibetan|
lang.edo|keep|Edo (Bini)||bin|bini1246|language|lang.atlantic_congo|
lang.edomite|keep|||xdm|edom1234|language|lang.semitic|
lang.english|keep|||eng|stan1293|language|lang.germanic|
lang.estonian|keep|||est||language|lang.uralic|ISO 639-3 macrolanguage
lang.fiji|keep|Fijian||fij|fiji1243|language|lang.austronesian|
lang.filipino|keep|||fil|fili1244|language|lang.austronesian|
lang.finnish|keep|||fin|finn1318|language|lang.uralic|
lang.fon|keep|||fon|fonn1241|language|lang.atlantic_congo|
lang.fula|keep|||ful|fula1264|language|lang.atlantic_congo|ISO 639-3 macrolanguage
lang.gandhari|keep|||pgd|gand1259|language|lang.indo_aryan|
lang.geez|keep|||gez|geez1241|language|lang.semitic|
lang.georgian|keep|||kat|nucl1302|language|lang.kartvelian|
lang.gilaki|keep|||glk|gila1241|language|lang.iranian|
lang.gilbertese|keep|||gil|gilb1244|language|lang.austronesian|
lang.gonga|keep|Gonga (Kefoid)|||gong1256|branch|lang.ta_ne_omotic|Language group; recode to a specific language in the batch if known
lang.gothic|keep|||got|goth1244|language|lang.germanic|
lang.greek|keep|Modern Greek|现代希腊语|ell|mode1248|language|lang.hellenic|ISO 639-3 ell (1453–)
lang.guarani|keep|||grn||language||ISO 639-3 macrolanguage (Tupian)
lang.gujarati|keep|||guj|guja1252|language|lang.indo_aryan|
lang.gutian|keep||||guti1235|language||Unclassified (Glottolog)
lang.haitian_creole|keep|||hat|hait1244|language|lang.romance|
lang.hakka_chinese|keep|||hak|hakk1236|language|lang.sinitic|
lang.harari|keep|||har|hara1271|language|lang.semitic|
lang.hatra_aramaic|keep|||||language|lang.aramaic|No ISO 639-3 or Glottolog code
lang.hausa|keep|||hau|haus1257|language|lang.chadic|
lang.hawaiian|keep|||haw|hawa1245|language|lang.polynesian|
lang.hebrew|keep|||heb|hebr1245|language|lang.semitic|
lang.himyarite|keep|Himyaritic||||language|lang.semitic|No ISO 639-3 or Glottolog code (poorly attested)
lang.hindi|keep|||hin|hind1269|language|lang.indo_aryan|
lang.hittite|keep|||hit|hitt1242|language|lang.anatolian|
lang.hungarian|keep|||hun|hung1274|language|lang.uralic|
lang.hunnic|keep|||xhc||language||Unclassified
lang.hurrian|keep|||xhu|hurr1240|language|lang.hurro_urartian|
lang.icelandic|keep|||isl|icel1247|language|lang.germanic|
lang.igbo|keep|||ibo|nucl1417|language|lang.atlantic_congo|
lang.illyrian|keep|||xil|illy1234|language||Unclassified (Glottolog)
lang.imperial_aramaic|keep|||arc|impe1235|language|lang.aramaic|
lang.indonesian|keep|||ind|indo1316|language|lang.austronesian|
lang.irish|keep|||gle|iris1253|language|lang.celtic|
lang.italian|keep|||ita|ital1282|language|lang.romance|
lang.japanese|keep|||jpn|nucl1643|language|lang.japonic|
lang.javanese|keep|||jav|java1254|language|lang.austronesian|
lang.jie|keep|Jie (羯)||||language||Language of the Jie (羯) of the Sixteen Kingdoms; no ISO 639-3 or Glottolog code (unattested). Not the Nilotic Jie
lang.kafa|keep|||kbr|kafa1242|language|lang.ta_ne_omotic|
lang.kalanga|keep|||kck|kala1384|language|lang.bantu|
lang.kannada|keep|||kan|nucl1305|language|lang.dravidian|
lang.kanuri|keep|||kau||language||ISO 639-3 macrolanguage (Saharan)
lang.karakhanid|keep|||xqa||language|lang.turkic|
lang.kazakh|keep|||kaz|kaza1248|language|lang.turkic|
lang.khitan|keep|||zkt|kita1247|language|lang.mongolic_khitan|
lang.khmer|keep|||khm|cent1989|language|lang.austroasiatic|
lang.kinyarwanda|keep|||kin|kiny1244|language|lang.bantu|
lang.kirundi|keep|||run|rund1242|language|lang.bantu|
lang.kokborok|keep|||trp|kokb1239|language|lang.sino_tibetan|
lang.kongo|keep|||kon||language|lang.bantu|ISO 639-3 macrolanguage
lang.korean|keep|||kor|kore1280|language|lang.koreanic|
lang.kurdish|keep|||kur|kurd1259|language|lang.iranian|ISO 639-3 macrolanguage
lang.kyrgyz|keep|||kir|kirg1245|language|lang.turkic|
lang.lao|keep|||lao|laoo1244|language|lang.tai_kadai|
lang.latin|keep|||lat|lati1261|language|lang.italic|ISO 639-3 lat covers Old, Classical, Late, Medieval, Ecclesiastical and Renaissance Latin
lang.latvian|keep|||lav|latv1249|language|lang.indo_european|
lang.lithuanian|keep|||lit|lith1251|language|lang.indo_european|
lang.lozi|keep|||loz|lozi1239|language|lang.bantu|
lang.luba_katanga|keep|||lub|luba1250|language|lang.bantu|
lang.luganda|keep|||lug|gand1255|language|lang.bantu|
lang.lunda|keep|||lun|lund1266|language|lang.bantu|
lang.luri|keep|||||language|lang.iranian|Northern and Southern Luri have separate ISO codes (lrc, luz)
lang.luwian|keep|||xlu|cune1239|language|lang.anatolian|
lang.luxembourgish|keep|||ltz|luxe1241|language|lang.germanic|
lang.lydian|keep|||xld|lydi1241|language|lang.anatolian|
lang.maba|keep|||mde|maba1277|language|lang.maban|
lang.macedonian|keep|||mkd|mace1250|language|lang.slavic|
lang.magadhi_prakrit|keep|||||language|lang.indo_aryan|No ISO 639-3 or Glottolog code
lang.maguindanao|keep|||mdh|magu1243|language|lang.austronesian|
lang.maharashtri_prakrit|keep|||pmh|maha1305|language|lang.indo_aryan|
lang.malagasy|keep|||mlg||language|lang.austronesian|ISO 639-3 macrolanguage
lang.malay|keep|||msa||language|lang.austronesian|ISO 639-3 macrolanguage; Classical Malay has no code of its own
lang.maldivian|keep|||div|dhiv1236|language|lang.indo_aryan|
lang.maltese|keep|||mlt|malt1254|language|lang.semitic|
lang.manchu|keep|||mnc|manc1252|language|lang.tungusic|
lang.mandara|keep|Mandara (Wandala)||mfi|wand1278|language|lang.chadic|
lang.mandinka|keep|||mnk|mand1436|language|lang.mande|
lang.marathi|keep|||mar|mara1378|language|lang.indo_aryan|
lang.marshallese|keep|||mah|mars1254|language|lang.austronesian|
lang.marwari|keep|||mwr||language|lang.indo_aryan|ISO 639-3 macrolanguage
lang.mazanderani|keep|||mzn|maza1291|language|lang.iranian|
lang.mbunda|keep|||mck|mbun1249|language|lang.bantu|
lang.mbundu|keep|Kimbundu (Mbundu)||kmb|kimb1241|language|lang.bantu|
lang.median|keep|||xme||language|lang.iranian|
lang.mewari|keep|||mtr|mewa1249|language|lang.indo_aryan|
lang.mewati|keep|||wtm|mewa1250|language|lang.indo_aryan|
lang.middle_aramaic|keep||||midd1366|language|lang.aramaic|
lang.middle_armenian|keep|||axm||language|lang.indo_european|
lang.middle_chinese|keep|||ltc|midd1344|language|lang.sinitic|ISO 639-3 ltc (Late Middle Chinese); spoken stage, not the written standard (see Literary Chinese)
lang.middle_english|keep|||enm|midd1317|language|lang.germanic|
lang.middle_high_german|keep|||gmh|midd1343|language|lang.germanic|
lang.middle_khmer|keep|||xhm|midd1376|language|lang.austroasiatic|
lang.middle_korean|keep|||okm|midd1372|language|lang.koreanic|
lang.middle_mongol|keep|||xng|midd1351|language|lang.mongolic|
lang.middle_persian|keep|Middle Persian (Pahlavi)||pal|pahl1241|language|lang.iranian|
lang.middle_welsh|keep|||wlm|midd1363|language|lang.celtic|
lang.min_chinese|keep|Min Chinese|闽语||minn1248|branch|lang.sinitic|Language group; recode to Min Nan, Min Dong etc. in the batch if known
lang.minangkabau|keep|||min|mina1268|language|lang.austronesian|
lang.moabite|keep|||obm|moab1234|language|lang.semitic|
lang.mochica|keep|||omc|moch1259|language||Isolate
lang.mon|keep|||mnw|monn1252|language|lang.austroasiatic|
lang.mongolian|keep|||mon|mong1331|language|lang.mongolic|ISO 639-3 macrolanguage
lang.moore|keep|||mos|moss1236|language|lang.atlantic_congo|
lang.nabataean_aramaic|keep|||||language|lang.aramaic|No ISO 639-3 or Glottolog code
lang.nauruan|keep|||nau|naur1243|language|lang.austronesian|
lang.nepali|keep|||npi|nepa1254|language|lang.indo_aryan|
lang.newar|keep|Newar (Nepal Bhasa)||new|newa1246|language|lang.sino_tibetan|
lang.niuean|keep|||niu|niue1239|language|lang.polynesian|
lang.nogai|keep|||nog|noga1249|language|lang.turkic|
lang.northern_ndebele|keep|||nde|nort2795|language|lang.bantu|
lang.northern_thai|keep|||nod|nort2740|language|lang.tai_kadai|
lang.norwegian|keep|||nor|norw1258|language|lang.germanic|
lang.numidian|keep|||nxm|numi1241|language||Unclassified (Glottolog)
lang.nuosu|keep|||iii|sich1238|language|lang.sino_tibetan|
lang.nyoro|keep|||nyo|nyor1246|language|lang.bantu|
lang.odia|keep|||ory|oriy1255|language|lang.indo_aryan|
lang.oghuz_turkic|keep|Oghuz Turkic|乌古斯语||oghu1243|branch|lang.turkic|Language group; prefer a specific language in the batch
lang.oirat|keep|Oirat (Kalmyk-Oirat)||xal|kalm1243|language|lang.mongolic|
lang.old_aramaic|keep|||oar|olda1245|language|lang.aramaic|
lang.old_burmese|keep|||obr|oldb1235|language|lang.sino_tibetan|
lang.old_chinese|keep|||och|oldc1244|language|lang.sinitic|
lang.old_east_slavic|keep|Old East Slavic (Old Russian)||orv|oldr1238|language|lang.slavic|
lang.old_english|keep|||ang|olde1238|language|lang.germanic|
lang.old_frisian|keep|||ofs|oldf1241|language|lang.germanic|
lang.old_georgian|keep|||oge|oldg1234|language|lang.kartvelian|
lang.old_hungarian|keep|||ohu|oldh1242|language|lang.uralic|
lang.old_irish|keep|||sga|oldi1245|language|lang.celtic|
lang.old_japanese|keep|||ojp|oldj1239|language|lang.japonic|
lang.old_javanese|keep|Old Javanese (Kawi)||kaw|kawi1241|language|lang.austronesian|
lang.old_khmer|keep|||okz||language|lang.austroasiatic|
lang.old_korean|keep|||oko||language|lang.koreanic|
lang.old_malay|keep|||omy||language|lang.austronesian|
lang.old_mon|keep|||omx|oldm1242|language|lang.austroasiatic|
lang.old_norse|keep|||non|oldn1244|language|lang.germanic|
lang.old_nubian|keep|||onw|oldn1245|language|lang.nubian|
lang.old_persian|keep|||peo|oldp1254|language|lang.iranian|
lang.old_sundanese|keep|||osn|sund1255|language|lang.austronesian|
lang.old_tamil|keep|||oty|oldt1248|language|lang.dravidian|
lang.old_turkic|keep|||otk|oldt1247|language|lang.turkic|
lang.old_uyghur|keep|||oui|oldu1238|language|lang.turkic|
lang.old_welsh|keep|||owl|oldw1239|language|lang.celtic|
lang.old_yue|keep|Old Yue (Baiyue)||||language||Language(s) of the ancient Yue (Baiyue), not Cantonese; no ISO 639-3 or Glottolog code
lang.oromo|keep|||orm||language|lang.cushitic|ISO 639-3 macrolanguage
lang.ossetian|keep|||oss|iron1242|language|lang.iranian|
lang.ottoman_turkish|keep|Ottoman Turkish (incl. Old Anatolian Turkish)||ota|otto1234|language|lang.oghuz|ISO 639-3 ota (1500–1928) is the nearest code; Old Anatolian Turkish (11th–15th c.) has none
lang.palauan|keep|||pau|pala1344|language|lang.austronesian|
lang.parthian|keep|||xpr|part1239|language|lang.iranian|
lang.pashto|keep|||pus|nucl1276|language|lang.iranian|ISO 639-3 macrolanguage
lang.persian|keep|||fas||language|lang.iranian|ISO 639-3 macrolanguage (incl. Classical Persian)
lang.phrygian|keep|||xpg|phry1239|language|lang.indo_european|
lang.pijin|keep|||pis|piji1239|language|lang.germanic|
lang.pohnpeian|keep|||pon|pohn1238|language|lang.austronesian|
lang.polish|keep|||pol|poli1260|language|lang.slavic|
lang.pontic_greek|keep|||pnt|pont1253|language|lang.hellenic|
lang.portuguese|keep|||por|port1283|language|lang.romance|
lang.punic|keep|||xpu|puni1241|language|lang.semitic|
lang.punjabi|keep|||pan|panj1256|language|lang.indo_aryan|
lang.purepecha|keep|||tsz|pure1242|language||Isolate (Tarascan)
lang.pyu|keep|||pby|pyuu1245|language|lang.sino_tibetan|
lang.qiang|keep|Qiangic|羌语支||qian1263|branch|lang.sino_tibetan|Language group
lang.quechuan|keep|Quechua|克丘亚语|que||language||ISO 639-3 macrolanguage (Quechuan)
lang.rajasthani|keep|||raj||language|lang.indo_aryan|ISO 639-3 macrolanguage
lang.rakhine|keep|||rki|rakh1245|language|lang.sino_tibetan|
lang.romanian|keep|||ron|roma1327|language|lang.romance|
lang.rouran|keep|||||language||No ISO 639-3 or Glottolog code (unattested)
lang.russian|keep|||rus|russ1263|language|lang.slavic|
lang.ruthenian|keep|Ruthenian (Old Belarusian–Ukrainian)||||language|lang.slavic|Chancery language of the Grand Duchy of Lithuania; no ISO 639-3 or Glottolog code
lang.ryukyuan|keep||||ryuk1243|branch|lang.japonic|Language group
lang.sabaic|keep|||xsa|saba1279|language|lang.semitic|
lang.samoan|keep|||smo|samo1305|language|lang.polynesian|
lang.sango|keep|||sag|sang1328|language|lang.atlantic_congo|
lang.sanskrit|keep|||san|sans1269|language|lang.indo_aryan|
lang.scythian|keep|||xsc||language|lang.iranian|
lang.senufo|keep||||senu1239|branch|lang.atlantic_congo|Language group
lang.serbo_croatian|keep|||hbs|sout1528|language|lang.slavic|
lang.serer|keep|||srr|sere1260|language|lang.atlantic_congo|
lang.seychellois_creole|keep|||crs|sese1246|language|lang.romance|
lang.shauraseni_prakrit|keep|||psu|saur1252|language|lang.indo_aryan|
lang.shilluk|keep|||shk|shil1265|language|lang.nilotic|
lang.shona|keep|||sna|shon1251|language|lang.bantu|
lang.sikkimese_bhutia|keep|||sip|sikk1242|language|lang.sino_tibetan|
lang.sindhi|keep|||snd|sind1272|language|lang.indo_aryan|
lang.sinhala|keep|||sin|sinh1246|language|lang.indo_aryan|Includes Elu (Old Sinhala Prakrit), which has no code of its own
lang.slovak|keep|||slk|slov1269|language|lang.slavic|
lang.slovene|keep|||slv|slov1268|language|lang.slavic|
lang.sogdian|keep|||sog|sogd1245|language|lang.iranian|
lang.somali|keep|||som|soma1255|language|lang.cushitic|
lang.songhay|keep||||song1307|branch||Language family (Songhay); recode to a specific language in the batch if known
lang.soninke|keep|||snk|soni1259|language|lang.mande|
lang.sotho|keep|Sotho (Southern Sotho)||sot|sout2807|language|lang.bantu|
lang.southern_min|keep|Min Nan|闽南语|nan|minn1241|language|lang.sinitic|
lang.spanish|keep|||spa|stan1288|language|lang.romance|
lang.suebi|keep|Suebian||||language|lang.germanic|No ISO 639-3 or Glottolog code (unattested)
lang.sumerian|keep|||sux|sume1241|language||Isolate
lang.sundanese|keep|||sun|sund1252|language|lang.austronesian|
lang.swahili|keep|||swh|swah1253|language|lang.bantu|
lang.swazi|keep|Swati (Swazi)||ssw|swat1243|language|lang.bantu|
lang.swedish|keep|||swe|swed1254|language|lang.germanic|
lang.tahitian|keep|||tah|tahi1242|language|lang.polynesian|
lang.tajik|keep|||tgk|taji1245|language|lang.iranian|
lang.tamil|keep|||tam|tami1289|language|lang.dravidian|
lang.tangut|keep|||txg|tang1334|language|lang.sino_tibetan|
lang.tausug|keep|Tausug||tsg|taus1251|language|lang.austronesian|
lang.telugu|keep|||tel|telu1262|language|lang.dravidian|
lang.temne|keep|||tem|timn1235|language|lang.atlantic_congo|
lang.ternate|keep|||tft|tern1247|language|lang.north_halmahera|
lang.tetum|keep|||tet|tetu1245|language|lang.austronesian|
lang.thai|keep|||tha|thai1261|language|lang.tai_kadai|
lang.thracian|keep|||txh|thra1250|language|lang.indo_european|
lang.tibetic|keep|||||branch|lang.sino_tibetan|Language group; recode to Old or Classical Tibetan in the batch
lang.tidore|keep|||tvo|tido1248|language|lang.north_halmahera|
lang.tigrinya|keep|||tir|tigr1271|language|lang.semitic|
lang.tok_pisin|keep|||tpi|tokp1240|language|lang.germanic|
lang.tongan|keep|||ton|tong1325|language|lang.polynesian|
lang.tsonga|keep|||tso|tson1249|language|lang.bantu|
lang.tuareg|keep|||tmh|tuar1240|language|lang.berber|ISO 639-3 macrolanguage
lang.turkish|keep|||tur|nucl1301|language|lang.oghuz|
lang.turkmen|keep|||tuk|turk1304|language|lang.oghuz|
lang.tuvaluan|keep|||tvl|tuva1244|language|lang.polynesian|
lang.tuvan|keep|||tyv|tuvi1240|language|lang.turkic|
lang.tuyuhun|keep|||||language||No ISO 639-3 or Glottolog code (unattested)
lang.ukrainian|keep|||ukr|ukra1253|language|lang.slavic|
lang.urartian|keep|||xur|urar1245|language|lang.hurro_urartian|
lang.urdu|keep|||urd|urdu1245|language|lang.indo_aryan|
lang.uzbek|keep|||uzb|uzbe1247|language|lang.turkic|ISO 639-3 macrolanguage
lang.vietnamese|keep|||vie|viet1252|language|lang.vietic|ISO 639-3 vie only; Old and Middle Vietnamese have no codes of their own
lang.west_semitic|keep||||west2786|branch|lang.semitic|Language group
lang.wolaytta|keep|||wal|wola1242|language|lang.ta_ne_omotic|
lang.wolof|keep|||wol|nucl1347|language|lang.atlantic_congo|
lang.wu_chinese|keep|||wuu|wuch1236|language|lang.sinitic|
lang.xianbei|keep|||||language||No ISO 639-3 or Glottolog code (unattested)
lang.xiang_chinese|keep|||hsn|xian1251|language|lang.sinitic|
lang.xiongnu|keep|||||language||No ISO 639-3 or Glottolog code (unattested)
lang.yapese|keep|||yap|yape1248|language|lang.austronesian|
lang.yeke|keep|||||language|lang.bantu|No ISO 639-3 or Glottolog code
lang.yemaek|keep|||||language||No ISO 639-3 or Glottolog code (unattested)
lang.yoruba|keep|||yor|yoru1245|language|lang.atlantic_congo|
lang.yucatec_maya|keep|||yua|yuca1254|language|lang.mayan|
lang.zan|keep||||zann1245|branch|lang.kartvelian|Language group (Mingrelian and Laz)
lang.zulu|keep|||zul|zulu1248|language|lang.bantu|
lang.french|keep|||fra|stan1290|language|lang.romance|
lang.german|keep|||deu|stan1295|language|lang.germanic|
"""
REL = """# id | action | en | zh | level | parent | note
rel.abrahamic|new|Abrahamic religions|亚伯拉罕诸教|family||
rel.indian_religions|new|Indian religions|印度宗教|family||
rel.iranian_religions|new|Iranian religions|伊朗宗教|family||
rel.east_asian_religions|new|East Asian religions|东亚宗教|family||
rel.african_traditional|new|Traditional African religions|非洲传统宗教|family||Regional grouping of ethnic religions (geographic, not genealogical)
rel.american_indigenous|new|Indigenous religions of the Americas|美洲原住民宗教|family||Regional grouping
rel.ancient_near_eastern|new|Ancient Near Eastern religions|古代近东宗教|family||Regional grouping (incl. Egypt, Anatolia and the Caucasus)
rel.ancient_mediterranean|new|Ancient Greek and Roman religions|古希腊罗马宗教|family||Regional grouping
rel.european_pre_christian|new|Pre-Christian European religions|欧洲前基督教宗教|family||Regional grouping
rel.steppe_siberian|new|Turco-Mongol and Northeast Asian traditional religions|突厥-蒙古及东北亚传统宗教|family||Regional grouping (Tengrism and the shamanic traditions of the steppe and Manchuria)
rel.austronesian_pacific|new|Austronesian and Pacific traditional religions|南岛及太平洋传统宗教|family||Regional grouping
rel.vajrayana_buddhism|new|Vajrayana (Tibetan) Buddhism|佛教（藏传佛教 / 金刚乘）|branch|rel.buddhism|
rel.shona_religion|new|Shona traditional religion|绍纳传统宗教|tradition|rel.african_traditional|Mwari (Musikavanhu) cult and ancestral spirits (mhondoro); replaces the coinage "Musikism" (S71)
rel.west_semitic_polytheism|keep|West Semitic religion|西闪米特宗教|tradition|rel.ancient_near_eastern|
rel.canaanite_polytheism|keep|Canaanite religion|迦南宗教|branch|rel.west_semitic_polytheism|
rel.punic_religion|keep|Punic religion|迦太基宗教|branch|rel.canaanite_polytheism|
rel.christianity|keep||基督教|tradition|rel.abrahamic|
rel.catholicism|keep|Catholic Christianity|基督教（天主教）|branch|rel.christianity|
rel.eastern_orthodoxy|keep|Eastern Orthodox Christianity|基督教（东正教）|branch|rel.christianity|
rel.oriental_orthodoxy|keep|Oriental Orthodox Christianity|基督教（东方正统教会）|branch|rel.christianity|
rel.nestorian_christianity|keep|Church of the East (Nestorian)|基督教（东方教会 / 聂斯托里派）|branch|rel.christianity|
rel.protestantism|keep|Protestant Christianity|基督教（新教）|branch|rel.christianity|
rel.arianism|keep|Arian Christianity|基督教（阿利乌斯派）|branch|rel.christianity|
rel.god_worshipping_society|keep|God Worshipping Society (Taiping)|拜上帝会（太平天国）|branch|rel.christianity|Christian-derived new religious movement; its Christian status is disputed
rel.islam|keep|||tradition|rel.abrahamic|
rel.sunni_islam|keep|||branch|rel.islam|
rel.shia_islam|keep|||branch|rel.islam|Use a school (Twelver, Ismaili, Zaydi) where it matters for status; terms added in the batches
rel.ibadi_islam|keep|||branch|rel.islam|
rel.sufri_islam|keep|||branch|rel.islam|A Kharijite sect
rel.judaism|keep|||tradition|rel.abrahamic|
rel.yahwism|keep|Yahwism|雅威信仰|branch|rel.judaism|Historical stage: the religion of ancient Israel and Judah before rabbinic Judaism
rel.hinduism|keep|||tradition|rel.indian_religions|
rel.vedism|keep|Vedic religion|吠陀宗教|branch|rel.hinduism|Historical stage; the term Hinduism is not used for the period before c. 300 CE
rel.brahmanism|keep|||branch|rel.hinduism|Historical stage (late Vedic and early classical Brahmanical religion)
rel.buddhism|keep|||tradition|rel.indian_religions|
rel.theravada_buddhism|keep|||branch|rel.buddhism|
rel.mahayana_buddhism|keep|||branch|rel.buddhism|
rel.jainism|keep|||tradition|rel.indian_religions|
rel.sikhism|keep|||tradition|rel.indian_religions|
rel.zoroastrianism|keep|||tradition|rel.iranian_religions|
rel.manichaeism|keep|||tradition|rel.iranian_religions|
rel.ancient_iranian_polytheism|keep|Ancient Iranian religion|古伊朗宗教|tradition|rel.iranian_religions|Pre-Zoroastrian or non-Zoroastrian Iranian cults
rel.zunism|keep|Zun cult|樽神崇拜|tradition|rel.iranian_religions|Cult of the god Zun in Zabulistan; affiliation (Iranian or Indian) disputed
rel.chinese_folk_religion|keep|||tradition|rel.east_asian_religions|
rel.daoism|keep|||tradition|rel.east_asian_religions|
rel.shinto|keep|||tradition|rel.east_asian_religions|
rel.shinbutsu_shugo|keep|||branch|rel.shinto|Syncretism of kami worship and Buddhism (to 1868)
rel.state_shinto|keep|||branch|rel.shinto|
rel.korean_shamanism|keep|Korean shamanism (Muism)|朝鲜巫俗|tradition|rel.east_asian_religions|
rel.vietnamese_folk_religion|keep|||tradition|rel.east_asian_religions|
rel.ryukyuan_religion|keep|||tradition|rel.east_asian_religions|
rel.tengrism|keep|||tradition|rel.steppe_siberian|
rel.xianbei_shamanism|keep|||tradition|rel.steppe_siberian|
rel.tuyuhun_shamanism|keep|||tradition|rel.steppe_siberian|
rel.jurchen_shamanism|keep|||tradition|rel.steppe_siberian|
rel.ancient_egyptian_religion|keep|||tradition|rel.ancient_near_eastern|
rel.mesopotamia_polytheism|keep|Mesopotamian religion|美索不达米亚宗教|tradition|rel.ancient_near_eastern|
rel.anatolian_polytheism|keep|Anatolian religion (Hittite and Luwian)|安纳托利亚宗教|tradition|rel.ancient_near_eastern|
rel.urartu_polytheism|keep|Urartian religion|乌拉尔图宗教|tradition|rel.ancient_near_eastern|
rel.ancient_georgian_polytheism|keep|Ancient Georgian religion|古格鲁吉亚宗教|tradition|rel.ancient_near_eastern|
rel.north_arabian_polytheism|keep|Pre-Islamic North Arabian religion|前伊斯兰北阿拉伯宗教|tradition|rel.ancient_near_eastern|
rel.south_arabian_polytheism|keep|Ancient South Arabian religion|古南阿拉伯宗教|tradition|rel.ancient_near_eastern|
rel.ancient_greek_polytheism|keep|Ancient Greek religion|古希腊宗教|tradition|rel.ancient_mediterranean|
rel.roman_polytheism|keep|Ancient Roman religion|古罗马宗教|tradition|rel.ancient_mediterranean|
rel.germanic_paganism|keep|||tradition|rel.european_pre_christian|
rel.anglo_saxon_paganism|keep|||branch|rel.germanic_paganism|
rel.slavic_paganism|keep|||tradition|rel.european_pre_christian|
rel.illyrian_polytheism|keep|Illyrian religion|伊利里亚宗教|tradition|rel.european_pre_christian|
rel.thracian_polytheism|keep|Thracian religion|色雷斯宗教|tradition|rel.european_pre_christian|
rel.traditional_berber_religion|keep|||tradition|rel.african_traditional|
rel.akan_religion|keep|||tradition|rel.african_traditional|
rel.baganda_religion|keep|||tradition|rel.african_traditional|
rel.bambara_religion|keep|||tradition|rel.african_traditional|
rel.bamum_religion|keep|||tradition|rel.african_traditional|
rel.burundian_traditional_religion|keep|||tradition|rel.african_traditional|
rel.bushongo_religion|keep|||tradition|rel.african_traditional|
rel.chewa_traditional_religion|keep|||tradition|rel.african_traditional|
rel.edo_religion|keep|||tradition|rel.african_traditional|
rel.fula_religion|keep|||tradition|rel.african_traditional|
rel.hausa_animism|keep|Hausa traditional religion (Maguzanci)|豪萨传统宗教|tradition|rel.african_traditional|
rel.igbo_religion|keep|||tradition|rel.african_traditional|
rel.kongo_religion|keep|||tradition|rel.african_traditional|
rel.lozi_religion|keep|||tradition|rel.african_traditional|
rel.luba_religion|keep|||tradition|rel.african_traditional|
rel.lunda_religion|keep|||tradition|rel.african_traditional|
rel.malagasy_traditional_religion|keep||马尔加什传统宗教|tradition|rel.african_traditional|
rel.mandinka_religion|keep|||tradition|rel.african_traditional|
rel.mbunda_religion|keep|||tradition|rel.african_traditional|
rel.nguni_religion|keep|||tradition|rel.african_traditional|
rel.zulu_religion|keep|||branch|rel.nguni_religion|
rel.nyoro_religion|keep|||tradition|rel.african_traditional|
rel.traditional_rwandan_religion|keep|||tradition|rel.african_traditional|
rel.senufo_religion|keep|||tradition|rel.african_traditional|
rel.serer_religion|keep|||tradition|rel.african_traditional|
rel.shilluk_imperial_cult|keep|Shilluk religion (cult of Nyikang)|希卢克宗教（尼康崇拜）|tradition|rel.african_traditional|
rel.songhay_religion|keep|||tradition|rel.african_traditional|
rel.soninke_religion|keep|||tradition|rel.african_traditional|
rel.temne_religion|keep|||tradition|rel.african_traditional|
rel.vodun|keep|||tradition|rel.african_traditional|
rel.yeke_religion|keep|||tradition|rel.african_traditional|
rel.yoruba_religion|keep|||tradition|rel.african_traditional|
rel.aztec_polytheism|keep|Aztec religion|阿兹特克宗教|tradition|rel.american_indigenous|
rel.chimu_polytheism|keep|Chimú religion|奇穆宗教|tradition|rel.american_indigenous|
rel.inca_religion|keep|||tradition|rel.american_indigenous|
rel.maya_polytheism|keep|Maya religion|玛雅宗教|tradition|rel.american_indigenous|
rel.purepecha_polytheism|keep|Purépecha religion|普雷佩查宗教|tradition|rel.american_indigenous|
rel.toltec_polytheism|keep|Toltec religion|托尔特克宗教|tradition|rel.american_indigenous|
rel.hawaiian_kapu|keep|Hawaiian religion (kapu system)|夏威夷宗教（卡普制度）|tradition|rel.austronesian_pacific|
rel.tahitian_polytheism|keep|Tahitian religion|塔希提宗教|tradition|rel.austronesian_pacific|
rel.tongan_animism|keep|Tongan traditional religion|汤加传统宗教|tradition|rel.austronesian_pacific|
rel.pohnpeian_animism|keep|Pohnpeian traditional religion|波纳佩传统宗教|tradition|rel.austronesian_pacific|
rel.yapese_animism|keep|Yapese traditional religion|雅浦传统宗教|tradition|rel.austronesian_pacific|
rel.tagalog_polytheism|keep|Tagalog religion (Anitism)|他加禄宗教（安尼托信仰）|tradition|rel.austronesian_pacific|
rel.musikism|merge:rel.shona_religion|||||"Musikism" is not an attested term; the religion is Shona traditional religion (Mwari cult)
rel.ptolemaic_cult|merge:rel.ancient_greek_polytheism|||||The Ptolemaic ruler cult is part of Greek religion; recorded in the row's note
rel.secularity|ideology:delete|||||Not a religion; state secularism is recorded as ideology where declared (S70 D5), checked per polity in the batches
rel.state_atheism|ideology:ideo.marxism_leninism|||||
rel.confucianism|ideology:ideo.confucianism|||||
rel.legalisim|ideology:ideo.legalism|||||
"""
ETH = """# id | action | en | zh | level | parent | note
eth.semitic_peoples|new|Semitic peoples|闪米特诸民族|grouping||
eth.cushitic_peoples|new|Cushitic peoples|库希特诸民族|grouping||
eth.chadic_peoples|new|Chadic peoples|乍得诸民族|grouping||
eth.omotic_peoples|new|Omotic peoples|奥摩诸民族|grouping||
eth.iranian_peoples|new|Iranian peoples|伊朗诸民族|grouping||
eth.germanic_peoples|new|Germanic peoples|日耳曼诸民族|grouping||
eth.slavic_peoples|new|Slavic peoples|斯拉夫诸民族|grouping||
eth.celtic_peoples|new|Celtic peoples|凯尔特诸民族|grouping||
eth.romance_peoples|new|Romance-speaking peoples|罗曼语诸民族|grouping||
eth.anatolian_peoples|new|Anatolian peoples|安纳托利亚诸民族|grouping||
eth.baltic_peoples|new|Baltic peoples|波罗的诸民族|grouping||
eth.mongolic_peoples|new|Mongolic peoples|蒙古语族诸民族|grouping||
eth.tungusic_peoples|new|Tungusic peoples|通古斯诸民族|grouping||
eth.sino_tibetan_peoples|new|Sino-Tibetan peoples|汉藏诸民族|grouping||
eth.sinitic_peoples|new|Sinitic (Chinese) peoples|汉语族诸民族|grouping|eth.sino_tibetan_peoples|
eth.polynesian_peoples|new|Polynesian peoples|波利尼西亚诸民族|grouping|eth.austronesian|
eth.austroasiatic_peoples|new|Austroasiatic peoples|南亚语系诸民族|grouping||
eth.tai_peoples|new|Tai peoples|泰语诸民族|grouping||
eth.dravidian_peoples|new|Dravidian peoples|达罗毗荼诸民族|grouping||
eth.uralic_peoples|new|Uralic peoples|乌拉尔诸民族|grouping||
eth.kartvelian_peoples|new|Kartvelian peoples|南高加索诸民族|grouping||
eth.atlantic_congo_peoples|new|Atlantic-Congo peoples|大西洋-刚果诸民族|grouping||
eth.mande_peoples|new|Mande peoples|曼德诸民族|grouping||
eth.nilotic_peoples|new|Nilotic peoples|尼罗诸民族|grouping||
eth.central_sudanic_peoples|new|Central Sudanic peoples|中苏丹诸民族|grouping||
eth.hurro_urartian_peoples|new|Hurro-Urartian peoples|胡里-乌拉尔图诸民族|grouping||
eth.japonic_peoples|new|Japonic peoples|日本语系诸民族|grouping||
eth.koreanic_peoples|new|Koreanic peoples|朝鲜语系诸民族|grouping||
eth.north_halmaheran_peoples|new|North Halmaheran peoples|北哈马黑拉诸民族|grouping||
eth.nahua_peoples|new|Nahua peoples|纳瓦诸民族|grouping||
eth.northwest_caucasian_peoples|new|Northwest Caucasian peoples|西北高加索诸民族|grouping||
eth.abkhazian|keep|||people|eth.northwest_caucasian_peoples|
eth.acehnese|keep|||people|eth.austronesian|
eth.afar|keep|||people|eth.cushitic_peoples|
eth.african|keep|||||Not a valid value: a continental or racial label (S70 D9). Recode in the Stage 3 batch (ruling: none for republics unless reserved; prevalence: census categories)
eth.agaw|keep|||people|eth.cushitic_peoples|
eth.aja|keep|||people|eth.atlantic_congo_peoples|
eth.akan|keep|||people|eth.atlantic_congo_peoples|
eth.akkadian|keep|||people|eth.semitic_peoples|
eth.aksumite|keep|||people|eth.semitic_peoples|
eth.albanian|keep|||people||
eth.americo_liberian|keep|||people||Settler-descended ruling group of Liberia (1847–1980)
eth.amhara|keep|||people|eth.semitic_peoples|
eth.ammonite|keep|||people|eth.semitic_peoples|
eth.amorite|keep|||people|eth.semitic_peoples|
eth.ancient_egyptian|keep|||people||
eth.ancient_libyan|keep|||people|eth.berber|
eth.anglo_saxon|keep|||people|eth.germanic_peoples|
eth.arab|keep|||people|eth.semitic_peoples|
eth.aramean|keep|||people|eth.semitic_peoples|
eth.armenian|keep|||people||
eth.assamese|keep|||people|eth.indo_aryan|
eth.assyrian|keep|||people|eth.semitic_peoples|
eth.austrian_german|keep|||people|eth.german|
eth.austronesian|keep|Austronesian peoples|南岛诸民族|grouping||Grouping; allowed as a value only where no specific people is attested (note why)
eth.azerbaijani|keep|||people|eth.oghuz_turk|
eth.baganda|keep|||people|eth.bantu|
eth.bagirmi|keep|||people|eth.central_sudanic_peoples|
eth.bai|keep|||people|eth.sino_tibetan_peoples|
eth.baiyue|keep|||people||
eth.balinese|keep|||people|eth.austronesian|
eth.bamar|keep|||people|eth.sino_tibetan_peoples|
eth.bambara|keep|||people|eth.mande_peoples|
eth.bamileke|keep|||people|eth.atlantic_congo_peoples|
eth.bamum|keep|||people|eth.atlantic_congo_peoples|
eth.banjarese|keep|||people|eth.austronesian|
eth.bantenese|keep|||people|eth.austronesian|
eth.bantu|keep|Bantu peoples|班图诸民族|grouping|eth.atlantic_congo_peoples|Grouping; allowed as a value only where no specific people is attested (note why)
eth.basque|keep|||people||
eth.belarusian|keep|||people|eth.slavic_peoples|
eth.bengali|keep|||people|eth.indo_aryan|
eth.berber|keep|Berbers (Amazigh peoples)|柏柏尔人（阿马齐格诸民族）|grouping||Grouping; allowed as a value where no specific Berber people is attested
eth.bhutia|keep|||people|eth.sino_tibetan_peoples|
eth.boer|keep|||people|eth.germanic_peoples|
eth.bosniak|keep|||people|eth.slavic_peoples|
eth.bosnjani|keep|||people|eth.slavic_peoples|
eth.bulgar|keep|||people|eth.turkic|
eth.bulgarian|keep|||people|eth.slavic_peoples|
eth.burgundian|keep|||people|eth.germanic_peoples|
eth.bushongo|keep|||people|eth.bantu|
eth.catalan|keep|||people|eth.romance_peoples|
eth.celtic_briton|keep|||people|eth.celtic_peoples|
eth.chaldean|keep|||people|eth.semitic_peoples|
eth.cham|keep|||people|eth.austronesian|
eth.chewa|keep|||people|eth.bantu|
eth.chimu|keep|||people||
eth.chuukese|keep|||people|eth.austronesian|
eth.circassian|keep|||people|eth.northwest_caucasian_peoples|
eth.colchian|keep|||people|eth.kartvelian_peoples|
eth.comorian|keep|||people|eth.bantu|
eth.cook_islands_maori|keep|||people|eth.polynesian_peoples|
eth.crimean_tatar|keep|||people|eth.turkic|
eth.croat|keep|||people|eth.slavic_peoples|
eth.czech|keep|||people|eth.west_slav|
eth.dacian|keep|||people||
eth.dahalik|keep|||people|eth.semitic_peoples|
eth.dalmatian_italian|keep|||people|eth.romance_peoples|
eth.dane|keep|||people|eth.germanic_peoples|
eth.dardani|keep|||people||
eth.daylamite|keep|||people|eth.iranian_peoples|
eth.di|keep|||people||
eth.dinka|keep|||people|eth.nilotic_peoples|
eth.dutch|keep|||people|eth.germanic_peoples|
eth.dyula|keep|||people|eth.mande_peoples|
eth.edo|keep|||people|eth.atlantic_congo_peoples|
eth.edomite|keep|||people|eth.semitic_peoples|
eth.english|keep|||people|eth.germanic_peoples|
eth.estonian|keep|||people|eth.uralic_peoples|
eth.european|keep|||||Not a valid value: a continental or racial label (S70 D9). Recode in the Stage 3 batch
eth.ewe|keep|||people|eth.atlantic_congo_peoples|
eth.fang|keep|||people|eth.bantu|
eth.fijian|keep|||people|eth.austronesian|
eth.finn|keep|||people|eth.uralic_peoples|
eth.flemish|keep|||people|eth.germanic_peoples|
eth.fon|keep|||people|eth.atlantic_congo_peoples|
eth.forro|keep|||people|eth.romance_peoples|
eth.frank|keep|||people|eth.germanic_peoples|
eth.french|keep|||people|eth.romance_peoples|
eth.frisii|keep|||people|eth.germanic_peoples|
eth.fula|keep|||people|eth.atlantic_congo_peoples|
eth.funj|keep|||people||
eth.fur|keep|||people||
eth.gael|keep|||people|eth.celtic_peoples|
eth.ganwa|keep|||people|eth.bantu|
eth.gbaya|keep|||people|eth.atlantic_congo_peoples|
eth.georgian|keep|||people|eth.kartvelian_peoples|
eth.gepid|keep|||people|eth.germanic_peoples|
eth.german|keep|||people|eth.germanic_peoples|
eth.gilak|keep|||people|eth.iranian_peoples|
eth.gilbertese|keep|||people|eth.austronesian|
eth.gokturks|keep|||people|eth.turkic|
eth.gonga|keep|||people|eth.omotic_peoples|
eth.greek|keep|||people||
eth.guti|keep|||people||
eth.han|keep|||people|eth.sinitic_peoples|
eth.harari|keep|||people|eth.semitic_peoples|
eth.haratin|keep|||people|eth.semitic_peoples|
eth.harla|keep|||people||
eth.hausa|keep|||people|eth.chadic_peoples|
eth.hephthalite|keep|||people|eth.iranian_peoples|
eth.himyarite|keep|||people|eth.semitic_peoples|
eth.hispano_roman|keep|||people|eth.romance_peoples|
eth.hittite|keep|||people|eth.anatolian_peoples|
eth.huaxia|keep|||people|eth.sinitic_peoples|
eth.hun|keep|||people||
eth.huna|keep|||people|eth.iranian_peoples|
eth.hurrian|keep|||people|eth.hurro_urartian_peoples|
eth.hutu|keep|||people|eth.bantu|
eth.hyksos|keep|||people|eth.semitic_peoples|
eth.icelander|keep|||people|eth.germanic_peoples|
eth.igbo|keep|||people|eth.atlantic_congo_peoples|
eth.illyrian|keep|||people||
eth.inca|keep|||people||
eth.indian|keep|||people||Origin category (Indian diaspora); recode to a census category or specific group in the batch
eth.indo_aryan|keep|Indo-Aryan peoples|印度-雅利安诸民族|grouping||Grouping; allowed as a value only where no specific people is attested (note why)
eth.irish|keep|||people|eth.celtic_peoples|
eth.israelite|keep|||people|eth.semitic_peoples|
eth.italian|keep|||people|eth.romance_peoples|
eth.italic|keep|Italic peoples|古意大利诸民族|grouping||Grouping; allowed as a value only where no specific people is attested (note why)
eth.javanese|keep|||people|eth.austronesian|
eth.jew|keep|||people|eth.semitic_peoples|
eth.jie|keep|||people||
eth.jingman|keep|||people||
eth.jurchen|keep|||people|eth.tungusic_peoples|
eth.kafficho|keep|||people|eth.omotic_peoples|
eth.kalanga|keep|||people|eth.bantu|
eth.kanaka_maoli|keep|||people|eth.polynesian_peoples|
eth.kannadiga|keep|||people|eth.dravidian_peoples|
eth.kanuri|keep|||people||
eth.kassite|keep|||people||
eth.kazakh|keep|||people|eth.turkic|
eth.khalaj|keep|||people|eth.turkic|
eth.khasa|keep|||people|eth.indo_aryan|
eth.khitan|keep|||people|eth.mongolic_peoples|
eth.khmer|keep|||people|eth.austroasiatic_peoples|
eth.kikuyu|keep|||people|eth.bantu|
eth.kongo|keep|||people|eth.bantu|
eth.korean|keep|||people|eth.koreanic_peoples|
eth.kpelle|keep|||people|eth.mande_peoples|
eth.kurdish|keep|||people|eth.iranian_peoples|
eth.kyrgyz|keep|||people|eth.turkic|
eth.lao|keep|||people|eth.tai_peoples|
eth.latin|keep|||people|eth.italic|
eth.latvian|keep|||people|eth.baltic_peoples|
eth.lithuanian|keep|||people|eth.baltic_peoples|
eth.lombard|keep|||people|eth.germanic_peoples|
eth.lozi|keep|||people|eth.bantu|
eth.luba|keep|||people|eth.bantu|
eth.lunda|keep|||people|eth.bantu|
eth.lur|keep|||people|eth.iranian_peoples|
eth.luwian|keep|||people|eth.anatolian_peoples|
eth.luxembourger|keep|||people|eth.germanic_peoples|
eth.lydian|keep|||people|eth.anatolian_peoples|
eth.maba|keep|||people||
eth.macedonian|keep|||people|eth.slavic_peoples|
eth.maguindanao|keep|||people|eth.austronesian|
eth.magyar|keep|||people|eth.uralic_peoples|
eth.malagasy|keep|||people|eth.austronesian|
eth.malay|keep|||people|eth.austronesian|
eth.maldivian|keep|||people|eth.indo_aryan|
eth.maltese|keep|||people|eth.semitic_peoples|
eth.manchu|keep|||people|eth.tungusic_peoples|
eth.mandara|keep|||people|eth.chadic_peoples|
eth.mandinka|keep|||people|eth.mande_peoples|
eth.marathi|keep|||people|eth.indo_aryan|
eth.marshallese|keep|||people|eth.austronesian|
eth.maya|keep|||people||
eth.mazandrani|keep|||people|eth.iranian_peoples|
eth.mbunda|keep|||people|eth.bantu|
eth.mbundu|keep|||people|eth.bantu|
eth.medes|keep|||people|eth.iranian_peoples|
eth.melanesian|keep|||people||Regional label; recode to a specific people in the batch where possible
eth.merina|keep|||people|eth.malagasy|
eth.mestizo|keep|||people||Census or casta category: prevalence rows only, with the census as source (S70 D9)
eth.mewati|keep|||people|eth.indo_aryan|
eth.mexica|keep|||people|eth.nahua_peoples|
eth.minangkabau|keep|||people|eth.austronesian|
eth.moabite|keep|||people|eth.semitic_peoples|
eth.mohe|keep|||people|eth.tungusic_peoples|
eth.moldovan|keep|||people|eth.romance_peoples|
eth.mon|keep|||people|eth.austroasiatic_peoples|
eth.monegasque|keep|||people|eth.romance_peoples|
eth.mongol|keep|||people|eth.mongolic_peoples|
eth.montenegrin|keep|||people|eth.slavic_peoples|
eth.mossi|keep|||people|eth.atlantic_congo_peoples|
eth.mulatto|keep|||people||Census or casta category: prevalence rows only, with the census as source (S70 D9)
eth.nauruan|keep|||people|eth.austronesian|
eth.newar|keep|||people|eth.sino_tibetan_peoples|
eth.ngalop|keep|||people|eth.sino_tibetan_peoples|
eth.nguni|keep|Nguni peoples|恩古尼诸民族|grouping|eth.bantu|Grouping; allowed as a value only where no specific people is attested (note why)
eth.ni_vanuatu|keep|||people||National label; recode to a specific people in the batch where possible
eth.niuean|keep|||people|eth.polynesian_peoples|
eth.nogai|keep|||people|eth.turkic|
eth.norman|keep|||people|eth.romance_peoples|
eth.norse|keep|||people|eth.germanic_peoples|
eth.norse_gael|keep|||people||
eth.northern_ndebele|keep|||people|eth.nguni|
eth.northern_thai|keep|||people|eth.tai_peoples|
eth.norwegian|keep|||people|eth.germanic_peoples|
eth.nubian|keep|||people||
eth.nyamwezi|keep|||people|eth.bantu|
eth.nyoro|keep|||people|eth.bantu|
eth.odia|keep|||people|eth.indo_aryan|
eth.oghuz_turk|keep|Oghuz Turks|乌古斯突厥人|grouping|eth.turkic|Grouping; allowed as a value where no specific Oghuz people is attested
eth.oirats|keep|||people|eth.mongolic_peoples|
eth.old_uyghur|keep|||people|eth.turkic|
eth.oromo|keep|||people|eth.cushitic_peoples|
eth.ossetian|keep|||people|eth.iranian_peoples|
eth.ostrogoth|keep|||people|eth.germanic_peoples|
eth.ovambo|keep|||people|eth.bantu|
eth.ovimbundu|keep|||people|eth.bantu|
eth.palauan|keep|||people|eth.austronesian|
eth.pannovian_avar|keep|Pannonian Avar||people||
eth.papuan|keep|||people||Regional label; recode to a specific people in the batch where possible
eth.pardo|keep|||people||Census or casta category: prevalence rows only, with the census as source (S70 D9)
eth.parthian|keep|||people|eth.iranian_peoples|
eth.pashtun|keep|||people|eth.iranian_peoples|
eth.persian|keep|||people|eth.iranian_peoples|
eth.phoenician|keep|||people|eth.semitic_peoples|
eth.phrygian|keep|||people||
eth.pohnpeian|keep|||people|eth.austronesian|
eth.pole|keep|||people|eth.west_slav|
eth.portuguese|keep|||people|eth.romance_peoples|
eth.punjabi|keep|||people|eth.indo_aryan|
eth.purepecha|keep|||people||
eth.pyu|keep|||people|eth.sino_tibetan_peoples|
eth.qiang|keep|||people|eth.sino_tibetan_peoples|
eth.rajasthani|keep|||people|eth.indo_aryan|
eth.rakhine|keep|||people|eth.sino_tibetan_peoples|
eth.romaioi|keep|||people|eth.greek|
eth.romanian|keep|||people|eth.romance_peoples|
eth.rouran|keep|||people||Language affiliation unknown
eth.rus|keep|||people|eth.slavic_peoples|
eth.russian|keep|||people|eth.slavic_peoples|
eth.ryukyuan|keep|||people|eth.japonic_peoples|
eth.sabaean|keep|||people|eth.semitic_peoples|
eth.sakalava|keep|||people|eth.malagasy|
eth.sammarinese|keep|||people|eth.romance_peoples|
eth.samoan|keep|||people|eth.polynesian_peoples|
eth.sara|keep|||people|eth.central_sudanic_peoples|
eth.sardinian|keep|||people|eth.romance_peoples|
eth.sciri|keep|||people|eth.germanic_peoples|
eth.scot|keep|||people|eth.germanic_peoples|
eth.scythian|keep|||people|eth.iranian_peoples|
eth.senufo|keep|||people|eth.atlantic_congo_peoples|
eth.serb|keep|||people|eth.slavic_peoples|
eth.serer|keep|||people|eth.atlantic_congo_peoples|
eth.seychellois_creole|keep|||people|eth.romance_peoples|
eth.shan|keep|||people|eth.tai_peoples|
eth.shatuo_turk|keep|||people|eth.turkic|
eth.shilluk|keep|||people|eth.nilotic_peoples|
eth.shona|keep|||people|eth.bantu|
eth.sindhi|keep|||people|eth.indo_aryan|
eth.sinhala|keep|||people|eth.indo_aryan|
eth.slovak|keep|||people|eth.west_slav|
eth.slovene|keep|||people|eth.slavic_peoples|
eth.sogdian|keep|||people|eth.iranian_peoples|
eth.somali|keep|||people|eth.cushitic_peoples|
eth.songhai|keep|||people||
eth.soninke|keep|||people|eth.mande_peoples|
eth.sotho|keep|||people|eth.bantu|
eth.spaniard|keep|||people|eth.romance_peoples|
eth.suebi|keep|||people|eth.germanic_peoples|
eth.sumer|keep|||people||
eth.sundanese|keep|||people|eth.austronesian|
eth.swahili|keep|||people|eth.bantu|
eth.swazi|keep|||people|eth.nguni|
eth.swede|keep|||people|eth.germanic_peoples|
eth.swiss_german|keep|||people|eth.german|
eth.tagalog|keep|||people|eth.austronesian|
eth.tahitian|keep|||people|eth.polynesian_peoples|
eth.tajik|keep|||people|eth.iranian_peoples|
eth.tamil|keep|||people|eth.dravidian_peoples|
eth.tangut|keep|||people|eth.sino_tibetan_peoples|
eth.tatar|keep|||people|eth.turkic|
eth.tausug|keep|||people|eth.austronesian|
eth.telugu|keep|||people|eth.dravidian_peoples|
eth.temne|keep|||people|eth.atlantic_congo_peoples|
eth.ternate|keep|||people|eth.north_halmaheran_peoples|
eth.thai|keep|||people|eth.tai_peoples|
eth.thracian|keep|||people||
eth.tibetan|keep|||people|eth.sino_tibetan_peoples|
eth.tidore|keep|||people|eth.north_halmaheran_peoples|
eth.tigrinya|keep|||people|eth.semitic_peoples|
eth.toltec|keep|||people|eth.nahua_peoples|
eth.tongan|keep|||people|eth.polynesian_peoples|
eth.tripura|keep|||people|eth.sino_tibetan_peoples|
eth.tswana|keep|||people|eth.bantu|
eth.tuareg|keep|||people|eth.berber|
eth.tunjur|keep|||people||
eth.turkic|keep|Turkic peoples|突厥诸民族|grouping||Grouping; allowed as a value only where no specific people is attested (note why)
eth.turkish|keep|||people|eth.oghuz_turk|
eth.turkmen|keep|||people|eth.oghuz_turk|
eth.turkoman|keep|||people|eth.oghuz_turk|
eth.tutsi|keep|||people|eth.bantu|
eth.tuvaluan|keep|||people|eth.polynesian_peoples|
eth.tuvan|keep|||people|eth.turkic|
eth.tuyuhun|keep|||people|eth.xianbei|
eth.ukrainian|keep|||people|eth.slavic_peoples|
eth.urartean|keep|||people|eth.hurro_urartian_peoples|
eth.uyghur|keep|||people|eth.turkic|
eth.uzbek|keep|||people|eth.turkic|
eth.vandal|keep|||people|eth.germanic_peoples|
eth.vietnamese|keep|||people|eth.austroasiatic_peoples|
eth.visayan|keep|||people|eth.austronesian|
eth.visigoth|keep|||people|eth.germanic_peoples|
eth.vlach|keep|||people|eth.romance_peoples|
eth.welsh|keep|||people|eth.celtic_peoples|
eth.west_slav|keep|West Slavs|西斯拉夫人|grouping|eth.slavic_peoples|Grouping; allowed as a value only where no specific people is attested (note why)
eth.wolaytta|keep|||people|eth.omotic_peoples|
eth.wolof|keep|||people|eth.atlantic_congo_peoples|
eth.xianbei|keep|||people||Language affiliation debated (no Glottolog classification)
eth.xiongnu|keep|||people||Language affiliation unknown
eth.yamato|keep|||people|eth.japonic_peoples|
eth.yapese|keep|||people|eth.austronesian|
eth.yemaek|keep|||people|eth.koreanic_peoples|
eth.yenisei_kyrgyz|keep|||people|eth.turkic|
eth.yi|keep|||people|eth.sino_tibetan_peoples|
eth.yoruba|keep|||people|eth.atlantic_congo_peoples|
eth.yuezhi|keep|||people||
eth.zachlumian|keep|||people|eth.slavic_peoples|
eth.zulu|keep|||people|eth.nguni|
"""
ZH = {
"ISO 639-3 codes Egyptian as one language (Old, Middle, Late Egyptian and Demotic are stages without their own code; Coptic is separate)": "ISO 639-3将古埃及语作为一种语言编码（古、中、新埃及语及世俗体为无独立代码的阶段；科普特语另列）",
"Written standard of administration in China and the Sinosphere until the early 20th century (S70 D8: official rows)": "20世纪初以前中国及汉字文化圈的行政书面标准语（S70 D8：用于官方语言行）",
"No ISO 639-3 or Glottolog code (poorly attested)": "无ISO 639-3或Glottolog代码（文献稀少）",
"ISO 639-3 macrolanguage": "ISO 639-3宏语言",
"ISO 639-3 grc covers Archaic, Classical, Koine and Medieval (Byzantine) Greek to 1453": "ISO 639-3 grc涵盖1453年以前的古风、古典、通用及中古（拜占庭）希腊语",
"ISO 639-3 macrolanguage (spoken varieties); the written standard is Standard Arabic": "ISO 639-3宏语言（口语变体）；书面标准语为标准阿拉伯语",
"Language of Balhae; no ISO 639-3 or Glottolog code (unattested)": "渤海国的语言；无ISO 639-3或Glottolog代码（无文献存世）",
"Western and Eastern Cham have separate ISO codes (cja, cjm)": "西占语与东占语各有ISO代码（cja、cjm）",
"ISO 639-3 arb: the written standard (S70 D8: official rows)": "ISO 639-3 arb：书面标准语（S70 D8：用于官方语言行）",
"Four Comorian languages have separate ISO codes (zdj, wni, swb, wlc)": "四种科摩罗语各有ISO代码（zdj、wni、swb、wlc）",
"No ISO 639-3 or Glottolog code (unattested)": "无ISO 639-3或Glottolog代码（无文献存世）",
"Language of the Di people; no ISO 639-3 or Glottolog code (unattested)": "氐人的语言；无ISO 639-3或Glottolog代码（无文献存世）",
"Language group; recode to a specific language in the batch if known": "语言类群；如已知具体语言，于分区批次中改记",
"ISO 639-3 ell (1453–)": "ISO 639-3 ell（1453年—）",
"ISO 639-3 macrolanguage (Tupian)": "ISO 639-3宏语言（图皮语系）",
"Unclassified (Glottolog)": "未分类（Glottolog）",
"No ISO 639-3 or Glottolog code": "无ISO 639-3或Glottolog代码",
"Unclassified": "未分类",
"Language of the Jie (羯) of the Sixteen Kingdoms; no ISO 639-3 or Glottolog code (unattested). Not the Nilotic Jie": "十六国时期羯人的语言；无ISO 639-3或Glottolog代码（无文献存世）。非尼罗语族的杰语",
"ISO 639-3 macrolanguage (Saharan)": "ISO 639-3宏语言（撒哈拉语系）",
"ISO 639-3 lat covers Old, Classical, Late, Medieval, Ecclesiastical and Renaissance Latin": "ISO 639-3 lat涵盖古、古典、晚期、中世纪、教会及文艺复兴拉丁语",
"Northern and Southern Luri have separate ISO codes (lrc, luz)": "北卢尔语与南卢尔语各有ISO代码（lrc、luz）",
"ISO 639-3 macrolanguage; Classical Malay has no code of its own": "ISO 639-3宏语言；古典马来语无独立代码",
"ISO 639-3 ltc (Late Middle Chinese); spoken stage, not the written standard (see Literary Chinese)": "ISO 639-3 ltc（晚期中古汉语）；口语阶段，非书面标准语（见文言文）",
"Language group; recode to Min Nan, Min Dong etc. in the batch if known": "语言类群；如已知，于分区批次中改记为闽南语、闽东语等",
"Isolate": "孤立语言",
"Language group; prefer a specific language in the batch": "语言类群；分区批次中宜改记具体语言",
"Language(s) of the ancient Yue (Baiyue), not Cantonese; no ISO 639-3 or Glottolog code": "古越人（百越）的语言，非粤语；无ISO 639-3或Glottolog代码",
"ISO 639-3 ota (1500–1928) is the nearest code; Old Anatolian Turkish (11th–15th c.) has none": "最接近的代码为ISO 639-3 ota（1500—1928年）；古安纳托利亚突厥语（11—15世纪）无代码",
"ISO 639-3 macrolanguage (incl. Classical Persian)": "ISO 639-3宏语言（含古典波斯语）",
"Isolate (Tarascan)": "孤立语言（塔拉斯坎语）",
"Language group": "语言类群",
"ISO 639-3 macrolanguage (Quechuan)": "ISO 639-3宏语言（克丘亚语系）",
"Chancery language of the Grand Duchy of Lithuania; no ISO 639-3 or Glottolog code": "立陶宛大公国的公文语言；无ISO 639-3或Glottolog代码",
"Includes Elu (Old Sinhala Prakrit), which has no code of its own": "含无独立代码的埃卢语（古僧伽罗俗语）",
"Language family (Songhay); recode to a specific language in the batch if known": "语系（桑海语系）；如已知具体语言，于分区批次中改记",
"Language group; recode to Old or Classical Tibetan in the batch": "语言类群；于分区批次中改记为古藏语或古典藏语",
"ISO 639-3 vie only; Old and Middle Vietnamese have no codes of their own": "ISO 639-3仅有vie；古越南语与中古越南语无独立代码",
"Language group (Mingrelian and Laz)": "语言类群（明格列尔语与拉兹语）",
"Regional grouping of ethnic religions (geographic, not genealogical)": "民族宗教的地区分组（按地理而非源流）",
"Regional grouping": "地区分组",
"Regional grouping (incl. Egypt, Anatolia and the Caucasus)": "地区分组（含埃及、安纳托利亚及高加索）",
"Regional grouping (Tengrism and the shamanic traditions of the steppe and Manchuria)": "地区分组（腾格里信仰及草原与东北的萨满传统）",
"Mwari (Musikavanhu) cult and ancestral spirits (mhondoro); replaces the coinage \"Musikism\" (S71)": "姆瓦里（穆西卡万胡）崇拜与祖灵（姆洪多罗）信仰；取代自造词“穆西克教”（S71）",
"Christian-derived new religious movement; its Christian status is disputed": "源于基督教的新兴宗教运动；是否属基督教有争议",
"Use a school (Twelver, Ismaili, Zaydi) where it matters for status; terms added in the batches": "在关乎地位时记具体派别（十二伊玛目派、伊斯玛仪派、栽德派）；相关词条于分区批次中增补",
"A Kharijite sect": "哈瓦利吉派分支",
"Historical stage: the religion of ancient Israel and Judah before rabbinic Judaism": "历史阶段：拉比犹太教形成以前古以色列与犹大的宗教",
"Historical stage; the term Hinduism is not used for the period before c. 300 CE": "历史阶段；约公元300年以前不使用“印度教”一词",
"Historical stage (late Vedic and early classical Brahmanical religion)": "历史阶段（晚期吠陀及早期古典婆罗门宗教）",
"Pre-Zoroastrian or non-Zoroastrian Iranian cults": "琐罗亚斯德教以前或其外的伊朗诸神崇拜",
"Cult of the god Zun in Zabulistan; affiliation (Iranian or Indian) disputed": "扎布尔斯坦的樽神崇拜；归属（伊朗或印度）有争议",
"Syncretism of kami worship and Buddhism (to 1868)": "神祇崇拜与佛教的习合（至1868年）",
"Not a valid value: a continental or racial label (S70 D9). Recode in the Stage 3 batch (ruling: none for republics unless reserved; prevalence: census categories)": "无效取值：洲别或种族标签（S70 D9）。于第三阶段批次中改记（统治集团：共和国除非权力专属某族群否则不记；占比：用人口普查类别）",
"Settler-descended ruling group of Liberia (1847–1980)": "利比里亚的移民后裔统治集团（1847—1980年）",
"Grouping; allowed as a value only where no specific people is attested (note why)": "分组；仅在无具体民族可考时可作取值（须注明原因）",
"Grouping; allowed as a value where no specific Berber people is attested": "分组；无具体柏柏尔民族可考时可作取值",
"Not a valid value: a continental or racial label (S70 D9). Recode in the Stage 3 batch": "无效取值：洲别或种族标签（S70 D9）。于第三阶段批次中改记",
"Origin category (Indian diaspora); recode to a census category or specific group in the batch": "来源类别（印度裔侨民）；于分区批次中改记为人口普查类别或具体群体",
"Regional label; recode to a specific people in the batch where possible": "地区标签；分区批次中尽可能改记具体民族",
"Census or casta category: prevalence rows only, with the census as source (S70 D9)": "人口普查或种姓（casta）类别：仅用于占比行，并以普查为来源（S70 D9）",
"National label; recode to a specific people in the batch where possible": "国别标签；分区批次中尽可能改记具体民族",
"Grouping; allowed as a value where no specific Oghuz people is attested": "分组；无具体乌古斯民族可考时可作取值",
"Language affiliation unknown": "语言归属不明",
"Language affiliation debated (no Glottolog classification)": "语言归属有争议（Glottolog未分类）",
}

def rows(spec):
    return [l.split('|') for l in spec.splitlines() if l.strip() and not l.startswith('#')]

def zh(note):
    return ZH.get(note, '') if note else ''

# ---------------------------------------------------------------- 1. enums
E = d.t['vocab/enums']
def enum(field, value, en, zh_, sort):
    for r in E:
        if r['field'] == field and r['value'] == value:
            if (r['en'], r['zh']) != (en, zh_):
                d._note('set_enum', f'{field}.{value}', f'{r["en"]} / {r["zh"]} -> {en} / {zh_}', 'enwiki')
                r['en'], r['zh'] = en, zh_
            return
    E.append({'field': field, 'value': value, 'en': en, 'zh': zh_, 'sort': str(sort)})
    d._note('add_enum', f'{field}.{value}', f'{en} / {zh_}', 'enwiki')
enum('attribute', 'religion', 'Religion', '宗教', 3)
enum('attribute', 'ideology', 'State ideology', '国家意识形态', 6)
enum('attribute_role', 'ruling', 'Ruling (ruler or ruling house)', '统治者/统治家族', 6)
enum('attribute_role', 'majority', 'Majority (50–79%)', '多数（50—79%）', 7)
enum('attribute_role', 'official', 'Official', '官方', 8)
enum('attribute_role', 'symbolic', 'Principal capital (legacy)', '主要首都（旧数据）', 11)
enum('attribute_role', 'liturgical', 'Liturgical', '礼拜用语', 12)
enum('attribute_role', 'predominant', 'Predominant (80% or more)', '绝大多数（80%以上）', 13)
enum('attribute_role', 'major', 'Major (20–49%)', '主要少数（20—49%）', 14)
enum('attribute_role', 'minor', 'Minor (10–19%)', '少数（10—19%）', 15)
enum('attribute_role', 'small', 'Small (5–9%)', '小众（5—9%）', 16)
enum('attribute_role', 'minimal', 'Under 5% (with a status)', '不足5%（具官方或统治地位）', 17)
for i, (v, en, z) in enumerate([('family', 'Family', '大类'), ('tradition', 'Tradition', '宗教传统'), ('branch', 'Branch', '分支'),
                                ('school', 'School', '派别'), ('language', 'Language', '语言'), ('stage', 'Historical stage', '历史阶段'),
                                ('grouping', 'Grouping', '族群分组'), ('people', 'People', '民族')], 1):
    enum('vocab_level', v, en, z, i)
d._touch('vocab/enums')

# ---------------------------------------------------------------- 2. ideologies (D5)
IDEO = [
    ('ideo.confucianism', 'Confucian state orthodoxy', '儒家正统', '', "Confucianism as the doctrine of the state (examinations, ritual code); the population's religious affiliation is recorded under religion", '儒家作为国家学说（科举、礼制）；民众的宗教归属记于宗教项'),
    ('ideo.legalism', 'Legalism', '法家', '', '', ''),
    ('ideo.marxism_leninism', 'Marxism–Leninism', '马克思列宁主义', '', 'State ideology of the communist party-states', '共产党执政国家的国家意识形态'),
    ('ideo.maoism', 'Mao Zedong Thought', '毛泽东思想', 'ideo.marxism_leninism', '', ''),
    ('ideo.juche', 'Juche', '主体思想', 'ideo.marxism_leninism', '', ''),
    ('ideo.state_atheism', 'State atheism', '国家无神论', '', 'Declared atheist state (e.g. Albania 1967–1990)', '宣布为无神论国家（如1967—1990年的阿尔巴尼亚）'),
    ('ideo.secularism', 'Secularism (separation of religion and state)', '世俗主义（政教分离）', '', 'Recorded only where the state declares itself secular or separates religion and state by law (S70 D5)', '仅在国家宣布世俗或以法律规定政教分离时记录（S70 D5）'),
    ('ideo.kemalism', 'Kemalism', '凯末尔主义', '', '', ''),
    ('ideo.baathism', "Ba'athism", '复兴党主义', '', '', ''),
    ('ideo.arab_socialism', 'Arab socialism', '阿拉伯社会主义', '', '', ''),
    ('ideo.fascism', 'Fascism', '法西斯主义', '', '', ''),
    ('ideo.national_socialism', 'National Socialism', '国家社会主义（纳粹主义）', '', '', ''),
    ('ideo.islamism', 'Islamic government (Islamism)', '伊斯兰政府（伊斯兰主义）', '', 'State built on a doctrine of Islamic government (e.g. Iran from 1979)', '以伊斯兰政府学说立国（如1979年后的伊朗）'),
    ('ideo.pancasila', 'Pancasila', '潘查希拉（建国五基）', '', '', ''),
    ('ideo.three_principles', 'Three Principles of the People', '三民主义', '', '', ''),
]
for i, en, z, p, ne, nz in IDEO:
    d.add_term('ideologies', id=i, en=en, zh=z, parent=p, note_en=ne, note_zh=nz, source=W)

# ---------------------------------------------------------------- 3. government types (D11)
for i, en, z, roles in [('gov.mon', 'Monarchy', '君主制', 'monarch;regent;rival_claimant;effective_ruler;governor_general;head_of_government'),
                        ('gov.rep', 'Republic', '共和制', 'head_of_state;head_of_government'),
                        ('gov.auth', 'Authoritarian regime', '威权政体', 'head_of_state;head_of_government;party_leader;effective_ruler')]:
    d.add_term('government_types', id=i, en=en, zh=z, roles=roles, source=W)
d.add_term('government_types', id='gov.personalist', en='Personalist dictatorship', zh='个人独裁', parent='gov.auth',
           roles='head_of_state;effective_ruler;head_of_government',
           definition_en='Power rests on one ruler outside party or military institutions (Trujillo, the Duvaliers, Gaddafi)',
           definition_zh='权力集中于一人，而非政党或军队机构（如特鲁希略、杜瓦利埃父子、卡扎菲）', source=W)
GOV = {
    'gov.mon.absolute': ('gov.mon', 'Autocratic monarchy', '君主专制', 'Monarch without institutional limits; the default for monarchies that meet none of the other tests (absolute monarchy in the narrow, early-modern sense included)', '君主权力不受制度约束；不符合其他君主制检验时的默认类型（含近代早期狭义的绝对君主制）'),
    'gov.mon.constitutional': ('gov.mon', None, None, 'Written constitution or binding charter limiting the monarch, with a separate head of government', '成文宪法或有约束力的宪章限制君主，另设政府首脑'),
    'gov.mon.elective': ('gov.mon', None, None, 'Succession by election as the rule (HRE, Poland–Lithuania)', '王位以选举继承为常规（如神圣罗马帝国、波兰-立陶宛）'),
    'gov.mon.feudal': ('gov.mon', None, None, 'Royal authority exercised through hereditary lords holding their own jurisdiction', '王权通过拥有自身司法权的世袭领主行使'),
    'gov.mon.dual': ('gov.mon', None, None, 'An effective ruler beside a nominal sovereign (Kamakura shogunate)', '名义君主之外另有实际统治者（如镰仓幕府）'),
    'gov.mon.realm': ('gov.mon', None, None, None, None),
    'gov.rep.classical_democracy': ('gov.rep', None, None, None, None),
    'gov.rep.directorial': ('gov.rep', None, None, None, None),
    'gov.rep.oligarchic': ('gov.rep', None, None, None, None),
    'gov.rep.parliamentary': ('gov.rep', None, None, None, None),
    'gov.rep.presidential': ('gov.rep', None, None, None, None),
    'gov.rep.semi_presidential': ('gov.rep', None, None, None, None),
    'gov.theo_republic': ('gov.rep', None, None, None, None),
    'gov.military': ('gov.auth', None, None, 'The armed forces rule as an institution (junta)', '军队作为机构执政（军政府）'),
    'gov.party': ('gov.auth', None, None, None, None),
}
for i, (p, en, z, de, dz) in GOV.items():
    f = {'parent': p}
    if en: f.update(en=en, zh=z)
    if de: f.update(definition_en=de, definition_zh=dz)
    d.set_term('government_types', i, source=W, reason='S70 D11', **f)

# ---------------------------------------------------------------- 4. places (D10)
d.add_term('places', id='place.itinerant', en='Itinerant court', zh='巡行宫廷',
           note_en='No fixed capital: the ruler moved between residences (recorded as secondary capitals)',
           note_zh='无固定首都：君主巡行于各驻地之间（各驻地记为陪都）', source=W)

# ---------------------------------------------------------------- 5. vocabularies (D7–D9)
def apply(vocab, spec, cols):
    src = LG if vocab == 'languages' else W
    merges = []
    for f in rows(spec):
        rec = dict(zip(cols, f))
        i, act = rec['id'], rec['action']
        note = rec.get('note', '')
        fields = {k: rec[k] for k in cols if k not in ('id', 'action', 'note') and rec[k]}
        if act == 'new':
            d.add_term(vocab, id=i, note_en=note, note_zh=zh(note), source=src, **fields)
        elif act == 'keep':
            fields.update(level=rec['level'], parent=rec['parent'])
            if note:
                fields.update(note_en=note, note_zh=zh(note))
            d.set_term(vocab, i, source=src, reason='S70 D7–D9', **fields)
        elif act.startswith('merge:'):
            merges.append((i, act[6:], note))
    for old, new, note in merges:
        d.recode_term(vocab, old, new, reason=note or ('stage or variant without its own ISO 639-3 code (S70 D8)' if vocab == 'languages' else 'S70 D7'), source=src)

apply('languages', LANG, ['id', 'action', 'en', 'zh', 'iso639_3', 'glottocode', 'level', 'parent', 'note'])

# religions: the ideology rows first (D5), then the vocabulary
A = d.t['polity_attributes']
ML_EXCLUDE = {'P01249': 'Comoros 1975–1978 (Ali Soilih): a revolutionary regime, not Marxist–Leninist; checked in the batch',
              'P01418': 'Republic of Afghanistan 1987–1992: Marxism–Leninism abandoned under National Reconciliation; checked in the batch'}
for f in rows(REL):
    if not f[1].startswith('ideology:'):
        continue
    old, target = f[0], f[1][9:]
    for r in [r for r in A if r['attribute'] == 'religion' and r['value_id'] == old]:
        pid = r['polity_id']
        if target == 'delete' or (old == 'rel.state_atheism' and pid in ML_EXCLUDE):
            why = ML_EXCLUDE.get(pid, f[6])
            d.delete_attribute(pid, 'religion', old, r['role'], r['start'], reason=why, source=W)
        else:
            d.set_attribute(pid, 'religion', old, r['role'], r['start'], attribute='ideology', value_id=target,
                            is_primary='true', reason='S70 D5: a state ideology, not a religion', source=W)
for r in [r for r in A if r['value_id'] == 'rel.ptolemaic_cult']:
    d.set_attribute(r['polity_id'], 'religion', 'rel.ptolemaic_cult', r['role'], r['start'],
                    note_en='Legacy value "Ptolemaic cult" (the ruler cult); Egyptian temple religion was also state-supported. Reassess in the batch',
                    note_zh='旧值“托勒密崇拜”（统治者崇拜）；埃及神庙宗教亦受国家支持。于分区批次中重新评估', source=W, reason='S70 D7')
apply('religions', REL, ['id', 'action', 'en', 'zh', 'level', 'parent', 'note'])
for f in rows(REL):
    if f[1].startswith('ideology:'):
        d.delete_term('religions', f[0], reason='moved to ideology or removed (S70 D5)', source=W)

apply('ethnic_groups', ETH, ['id', 'action', 'en', 'zh', 'level', 'parent', 'note'])

# ---------------------------------------------------------------- 6. exactly one primary row per (polity, attribute) (V8)
def years(r):
    s = int(r['start']) if r['start'] else -10**6
    e = int(r['end']) if r['end'] else 10**6
    return e - s
groups = {}
for r in A:
    groups.setdefault((r['polity_id'], r['attribute']), []).append(r)
for (pid, att), rs in sorted(groups.items()):
    if sum(r['is_primary'] == 'true' for r in rs) == 1:
        continue
    best = max(rs, key=years)
    for r in list(rs):
        want = 'true' if r is best else 'false'
        if r['is_primary'] != want:
            d.set_attribute(pid, att, r['value_id'], r['role'], r['start'], is_primary=want,
                            reason='one primary row (V8) after the S71 changes', source=W)

d.save()
print('S71 done')
