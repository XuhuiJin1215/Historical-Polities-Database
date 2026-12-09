"""S449 (Stage M1g-5), step 2: flags of modern polities (S444 D10 a; S449 plan D4–D9 a).

Scope: the 64 polities in force or ended from 1900 without a flag row and the 11 gaps after 1900 in 9 polities
(notes/review/S449-M1g5-flags-scope.csv). A row is added only for a design attested in use at the time (standards §7c),
checked against enwiki and Flags of the World (FOTW) or a contemporary description; a new row covers the whole period in
which the design is attested within the polity's span, before 1900 too. "None attested" findings are in the report
(notes/review/S449-M1g5-flags-findings.csv); nothing is stored for them.
Run from repo/ after changes/S449_log_split.py:   python changes/S449_M1g5_flags.py
"""
import sys
sys.path.insert(0, 'scripts')
import edit_ops

SES = 'S449'
d = edit_ops.Data('.', session=SES)

SOURCES = [
    ('fotw_oman_muscat', 'Flags of the World, "Sultanate of Muscat and Oman until 1970", "Imamate of Oman 1913-1957" (after W. Smith, The Flag Bulletin 167, 1995)',
     'https://www.crwflags.com/fotw/flags/om_musca.html', '2026-12-05',
     'Plain red flag of Muscat until 17 December 1970; the plain white imamate flag served under Azzam bin Qais 1868–1871; the imam of Oman flew a plain white flag (a variant with a red inscription is also reported).'),
    ('fotw_oman', 'Flags of the World, "Oman"', 'https://www.crwflags.com/fotw/flags/om.html', '2026-12-05',
     'Flag adopted 18 October 1995 (directive of 25 April 1995: stripes of equal width, ratio 1:2).'),
    ('enwiki_flag_oman', 'English Wikipedia, "Flag of Oman"', 'https://en.wikipedia.org/wiki/Flag_of_Oman', '2026-12-05', ''),
    ('fotw_morocco_hist', 'Flags of the World, "Moroccan Historical Flags" (red flags from the 17th century)',
     'https://www.crwflags.com/fotw/flags/ma_hist.html', '2026-12-05',
     'The Alawites introduced the plain red flag, raised daily on the fortresses of Rabat and Salé; the green star was added in 1912–1915; Norie & Hobbs (1848) and Crampton (1990) cited.'),
    ('enwiki_alawi_sultanate', 'English Wikipedia, "Alawi Sultanate" (section Flag)', 'https://en.wikipedia.org/wiki/Alawi_Sultanate', '2026-12-05', ''),
    ('enwiki_flag_montenegro', 'English Wikipedia, "Flag of Montenegro" (section Historical)', 'https://en.wikipedia.org/wiki/Flag_of_Montenegro', '2026-12-05',
     'Before 1905 the principal flag was the alaj-barjak; under Danilo the cross gave way to the double-headed eagle with the initials DI; the 1905 constitution made the red-blue-white tricolour the national flag; about 1910 a tricolour with the eagle and the initials NI appeared.'),
    ('enwiki_flag_nepal', 'English Wikipedia, "Flag of Nepal"', 'https://en.wikipedia.org/wiki/Flag_of_Nepal', '2026-12-05',
     'Until 1962 the sun and moon had human faces; a 1928 French book shows the double pennant; some historians attribute the faces to Jung Bahadur Rana.'),
    ('fotw_nepal_1928', 'Flags of the World, "Historical Nepalese flags (circa 1928)"', 'https://www.crwflags.com/fotw/flags/np_hist.html', '2026-12-05', ''),
    ('enwiki_flag_iran', 'English Wikipedia, "Flag of Iran" (Qajar and Pahlavi eras)', 'https://en.wikipedia.org/wiki/Flag_of_Iran', '2026-12-05',
     'In 1896 a white flag with green borders and the lion and sun was created; the Supplementary Fundamental Laws of 7 October 1907 described the tricolour.'),
    ('fotw_iran_qajar', 'Flags of the World, "Iranian Empire (Qajar dynasty, 1905-1925)" (after the British Admiralty flag books of 1907 and 1910)',
     'https://www.crwflags.com/fotw/flags/ir_imp05.html', '2026-12-05', ''),
    ('enwiki_flag_saudi', 'English Wikipedia, "Flag of Saudi Arabia"', 'https://en.wikipedia.org/wiki/Flag_of_Saudi_Arabia', '2026-12-05',
     'From 1902 to 1921 a different inscription; the design not standardised before 15 March 1973; by 1938 the flag had basically its present form.'),
    ('fotw_saudi_hist', 'Flags of the World, "The Evolution of the Flag of Saudi Arabia", "Emirate of Nejd and Hasa" and "Kingdom of Hejaz"',
     'https://www.crwflags.com/fotw/flags/sa_hist.html', '2026-12-05',
     'Green flag with the shahada and a white hoist; in use in 1911 (photograph in R. Lacey, The Kingdom, 1981); the field-filling inscription from about 1927; 1938–1973 design; Royal decree of 1973.'),
    ('enwiki_flag_eqguinea', 'English Wikipedia, "Flag of Equatorial Guinea"', 'https://en.wikipedia.org/wiki/Flag_of_Equatorial_Guinea', '2026-12-05',
     'The flag without the coat of arms was raised at independence on 12 October 1968; the arms were added to the flag later.'),
    ('enwiki_flag_somaliland', 'English Wikipedia, "Flag of Somaliland"', 'https://en.wikipedia.org/wiki/Flag_of_Somaliland', '2026-12-05',
     'The present flag adopted on 15 October 1996, replacing the flag of 1991–1996.'),
    ('jacob_kings_of_arabia', 'Harold F. Jacob, Kings of Arabia: the rise and set of the Turkish sovranty in the Arabian peninsula (London: Mills & Boon, 1923), p. 134 (quoted on the Commons file page)',
     'https://commons.wikimedia.org/wiki/File:Flag_of_the_Emirate_of_Asir.svg', '2026-12-05',
     'The Idrisi\'s flag is of green cloth with the Muslim Kalima and the words "wa\'l Idrisi Waliulla".'),
    ('fotw_qatar_hist', 'Flags of the World, "Historical Flags (Qatar)"', 'https://www.crwflags.com/fotw/flags/qa_his.html', '2026-12-05',
     'Plain red until about 1860, then a narrow serrated white stripe at the hoist until about 1916 (and again after a short-lived flag of about 1916) until about 1932.'),
    ('enwiki_flag_qatar', 'English Wikipedia, "Flag of Qatar"', 'https://en.wikipedia.org/wiki/Flag_of_Qatar', '2026-12-05', ''),
    ('fotw_anjouan_hist', 'Flags of the World, "Historical flags of Anjouan" and "Anjouan / Nzwani"', 'https://www.crwflags.com/fotw/flags/km-nz_h.html', '2026-12-05',
     'The separatists of 1997 hoisted the flag of the last sultan (red with a white hand and crescent), used c. 1850–1893 and by the separatist state 1997–2000.'),
    ('enwiki_anjouan_state', 'English Wikipedia, "State of Anjouan"', 'https://en.wikipedia.org/wiki/State_of_Anjouan', '2026-12-05', ''),
    ('enwiki_rwenzururu', 'English Wikipedia, "Rwenzururu" (infobox flag, citing Kasese Guide Radio on the kingdom\'s signs)',
     'https://en.wikipedia.org/wiki/Rwenzururu', '2026-12-05', ''),
]
for s in SOURCES:
    d.add_source(*s)

# (pid, start, end, file, name_en, name_zh, evidence, certainty, source, note_en, note_zh, extra)
ROWS = [
    # Oman: plain red, the imamate's white flag 1868–1871, red again, and the 1995 flag (the open gap after 1995 was an error)
    ('P01015', 1856, 1868, 'Flag of Muscat.svg', 'Red flag of Muscat', '马斯喀特红旗', 'attested', 'probable', 'fotw_oman_muscat;enwiki_flag_oman',
     'The plain red flag of the sultans of Muscat, flown on land and at sea; the imamate\'s white flag replaced it under Azzam bin Qais (1868).',
     '马斯喀特苏丹之纯红旗，陆上海上通用；阿扎姆·本·盖斯时（1868年）改用伊玛目之白旗。', {}),
    ('P01015', 1868, 1871, 'WhiteFlag.png', 'White flag of the imamate', '伊玛目白旗', 'attested', 'probable', 'fotw_oman_muscat',
     'The plain white flag of the imamate, which served as the national flag while Azzam bin Qais ruled as imam (1868–1871).',
     '伊玛目之纯白旗，阿扎姆·本·盖斯以伊玛目身份统治期间（1868—1871年）用作国旗。', {}),
    ('P01015', 1871, 1970, 'Flag of Muscat.svg', 'Red flag of Muscat', '马斯喀特红旗', 'attested', 'probable', 'fotw_oman_muscat;enwiki_flag_oman',
     'The plain red flag, restored when Turki bin Said took power (1871) and used until the new flag of 17 December 1970.',
     '纯红旗，图尔基·本·赛义德掌权时（1871年）恢复，沿用至1970年12月17日新国旗启用。', {'end_precision': 'exact'}),
    ('P01015', 1995, '', 'Flag of Oman.svg', 'Flag of Oman', '阿曼国旗', 'official', 'certain', 'fotw_oman;enwiki_flag_oman',
     'The 1970 design with stripes of equal width in the ratio 1:2, set by the sultan\'s directive of 25 April 1995 and adopted on 18 October 1995.',
     '1970年图样改为三条等宽、比例1:2，据1995年4月25日苏丹指令，1995年10月18日采用。', {'start_precision': 'exact'}),
    ('P01997', 1913, 1955, 'WhiteFlag.png', 'White flag of the imamate', '伊玛目白旗', 'attested', 'probable', 'fotw_oman_muscat',
     'The plain white flag of the imam of Oman, in contrast to the red flag of Muscat; a variant with a red inscription is also reported, and the sword and inscription were added after the imamate fell (1959).',
     '阿曼伊玛目之纯白旗，与马斯喀特之红旗相对；另有饰红色铭文之变体之说，剑与铭文为伊玛目国亡后（1959年）所加。', {}),
    # Morocco: the Alawi red flag
    ('P00845', 1666, 1912, 'Flag of Morocco (1666–1915).svg', 'Red flag of the Alawi sultans', '阿拉维苏丹红旗', 'attested', 'probable',
     'fotw_morocco_hist;enwiki_alawi_sultanate',
     'The plain red flag that the Alawi sultans introduced in the 17th century, raised daily on the fortresses of Rabat and Salé and still in use when the protectorate began (1912); the start is circa, from the reunification under al-Rashid.',
     '阿拉维苏丹于17世纪启用之纯红旗，每日升于拉巴特与萨累之要塞，保护国开始时（1912年）仍在使用；起始为约数，自拉希德统一时起算。',
     {'start_precision': 'circa'}),
    # Montenegro: the alaj-barjak of Danilo and Nikola, then the tricolour of the 1905 constitution
    ('P01011', 1852, 1860, 'Flag of Montenegro (1852–1860).svg', 'Banner of Prince Danilo', '达尼洛亲王旗', 'attested', 'probable', 'enwiki_flag_montenegro',
     'The alaj-barjak, then the principal flag: red with a white border, the double-headed eagle with the initials DI and the lion passant.',
     '当时之主旗阿拉伊旗：红底白边，饰带DI字母之双头鹰与行走之狮。', {}),
    ('P01011', 1860, 1905, 'Flag of Montenegro (1860–1905).svg', 'Banner of Prince Nikola', '尼古拉亲王旗', 'attested', 'probable', 'enwiki_flag_montenegro',
     'The alaj-barjak under Nikola: the same design with his initials NI on the eagle.',
     '尼古拉时之阿拉伊旗：图样相同，鹰胸饰其字母NI。', {}),
    ('P01011', 1905, 1910, 'Civil Flag of Montenegro 1905–1910.png', 'Flag of Montenegro', '黑山国旗', 'official', 'probable', 'enwiki_flag_montenegro',
     'The red, blue and white tricolour that the constitution of 1905 made the national flag.',
     '1905年宪法定为国旗之红蓝白三色旗。', {}),
    ('P01011', 1910, 1916, 'Flag of Montenegro (1905–1918).svg', 'Flag of Montenegro', '黑山国旗', 'attested', 'probable', 'enwiki_flag_montenegro',
     'The tricolour with the double-headed eagle bearing the initials NI, which appeared about 1910 when the principality became a kingdom.',
     '饰带NI字母双头鹰之三色旗，约1910年公国升为王国时出现。', {'start_precision': 'circa'}),
    # Nepal before 1962
    ('P00892', 1846, 1962, 'Flag of Nepal (1743–1962).svg', 'Flag of Nepal', '尼泊尔国旗', 'attested', 'disputed', 'enwiki_flag_nepal;fotw_nepal_1928',
     'The double pennant with a moon and sun bearing human faces, used until the constitution of 16 December 1962; shown in a French book of 1928; the faces are attributed by some historians to Jung Bahadur Rana (in power from 1846), so the start is disputed.',
     '双三角旗，日月带人面，沿用至1962年12月16日宪法；见于1928年一部法文书；人面或归于忠格·巴哈杜尔·拉纳（1846年掌权），故起始有争议。',
     {'start_precision': 'circa'}),
    # Iran
    ('P00903', 1896, 1907, 'Early 20th Century Qajar Flag.svg', 'Flag of Persia', '波斯国旗', 'attested', 'probable', 'enwiki_flag_iran;fotw_iran_qajar',
     'White with green borders and the lion and sun, created in 1896 and replaced by the tricolour of the constitutional laws (1906–1907).',
     '白底绿边饰狮与太阳，1896年制定，宪法诸法（1906—1907年）定三色旗后取代。', {}),
    ('P01094', 1925, 1933, 'State flag of Persia (1907–1933).svg', 'Flag of Persia', '波斯国旗', 'official', 'probable', 'enwiki_flag_iran',
     'The tricolour with the crowned lion and sun of the Supplementary Fundamental Law of 1907, kept under the Pahlavis until the new state flag of 1933.',
     '1907年《补充基本法》所定饰加冕狮与太阳之三色旗，巴列维王朝沿用至1933年新国家旗。', {}),
    # Saudi Arabia: the green flag with the shahada
    ('P01050', 1902, 1915, 'Flag of the Third Saudi State-01.svg', 'Flag of Nejd', '内志旗', 'attested', 'probable', 'fotw_saudi_hist;enwiki_flag_saudi',
     'Green with the shahada and a white stripe at the hoist, the Wahhabi banner of the Al Saud; in use in 1911 (contemporary photograph); some sources add a sword from 1902.',
     '绿底饰清真言、旗杆侧白条，沙特家族之瓦哈比旗；1911年在用（当时照片）；或谓1902年起加剑。', {}),
    ('P01050', 1927, 1932, 'Flag of the Kingdom of Hejaz and Nejd.svg', 'Flag of Hejaz and Nejd', '汉志和内志旗', 'attested', 'probable', 'fotw_saudi_hist;enwiki_flag_saudi',
     'Green with the shahada and a white hoist stripe under the Kingdom of Hejaz and Nejd; the design was not fixed and variants were in use.',
     '汉志和内志王国时绿底饰清真言、旗杆侧白条；图样未定，诸变体并用。', {}),
    ('P01050', 1932, 1938, 'Flag of Saudi Arabia (1932–1934).svg', 'Flag of Saudi Arabia', '沙特阿拉伯国旗', 'attested', 'disputed', 'fotw_saudi_hist;enwiki_flag_saudi',
     'Green with the shahada over a curved sword and a white hoist stripe, as photographed in 1932–1934; one-sword and two-sword variants were in use until the 1938 form.',
     '绿底清真言下饰弯剑、旗杆侧白条，见于1932—1934年之照片；单剑双剑诸变体并用至1938年之式样。', {}),
    ('P01050', 1938, 1973, 'Flag of Saudi Arabia (1938–1973).svg', 'Flag of Saudi Arabia', '沙特阿拉伯国旗', 'attested', 'probable', 'fotw_saudi_hist;enwiki_flag_saudi',
     'The shahada over a curved sword, filling more of the field than today, in use until the royal decree of 15 March 1973 fixed the design.',
     '清真言下饰弯剑，所占旗面大于今式，沿用至1973年3月15日王室法令定式。', {'end_precision': 'exact'}),
    # Equatorial Guinea, Somaliland
    ('P01219', 1968, 1973, 'Flag of Equatorial Guinea (without coat of arms).svg', 'Flag of Equatorial Guinea', '赤道几内亚国旗', 'official', 'probable', 'enwiki_flag_eqguinea',
     'The tricolour with the blue triangle, without the arms, raised at independence on 12 October 1968; the arms were added later.',
     '带蓝色三角之三色旗，无国徽，1968年10月12日独立时升起；国徽为后来所加。', {'start_precision': 'exact'}),
    ('P01320', 1991, 1996, 'Flag of Somaliland until 1996.svg', 'Flag of Somaliland', '索马里兰国旗', 'official', 'probable', 'enwiki_flag_somaliland',
     'White with a green disc and the shahada, the first flag of the republic, replaced on 15 October 1996.',
     '白底饰绿色圆盘与清真言，共和国之首面国旗，1996年10月15日更换。', {}),
    # Asir, Qatar, Anjouan, Rwenzururu
    ('P01053', 1907, 1926, 'Flag of the Emirate of Asir.svg', 'Flag of the Idrisi', '伊德里斯旗', 'attested', 'probable', 'jacob_kings_of_arabia',
     'Green cloth with the shahada and the words "and the Idrisi, the saint of God", as Harold Jacob, a British officer in Arabia, described it (1923).',
     '绿布饰清真言及“伊德里斯为真主之圣徒”字样，据驻阿拉伯之英国军官哈罗德·雅各布所述（1923年）。', {}),
    ('P01996', 1868, 1916, 'Flag of Qatar (1860–1916, 1916–1932).svg', 'Flag of Qatar', '卡塔尔旗', 'attested', 'probable', 'fotw_qatar_hist;enwiki_flag_qatar',
     'Red with a narrow serrated white stripe at the hoist, added to the plain red flag about 1860.',
     '红底、旗杆侧窄白锯齿条，约1860年加于纯红旗之上。', {}),
    ('P02370', 1997, 2002, 'Flag of Anjouan (1997-2012).svg', 'Flag of Anjouan', '昂儒昂旗', 'attested', 'probable', 'fotw_anjouan_hist;enwiki_anjouan_state',
     'Red with a white open hand and crescent, the flag of the last sultan that the separatists hoisted in 1997.',
     '红底饰白色张开之手与新月，末代苏丹之旗，1997年为分离派升起。', {}),
    ('P02369', 1962, 1982, 'Rwenzururu Flag (1962–1982).svg', 'Flag of Rwenzururu', '鲁文佐鲁鲁旗', 'attested', 'probable', 'enwiki_rwenzururu',
     'Blue, green and yellow with a white disc, the flag of the kingdom proclaimed in 1962 and used until the settlement of 1982.',
     '蓝绿黄三色饰白色圆盘，1962年所宣布王国之旗，沿用至1982年和解。', {}),
]
for pid, s, e, f, ne, nz, ev, cert, src, note_en, note_zh, extra in ROWS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev, source=src, name_en=ne, name_zh=nz,
               certainty=cert, note_en=note_en, note_zh=note_zh, **extra)

# notes of existing rows that said the earlier flags were not entered
d.set_flag('P01320', 1996, source='enwiki_flag_somaliland', reason='the 1991–1996 flag now entered',
           note_en='Green, white and red with a black star and the shahada, adopted on 14–15 October 1996 and in art. 7 of the constitution of 2001.',
           note_zh='绿白红三色加黑星与清真言，1996年10月14—15日采用，载于2001年宪法第7条。')
d.set_flag('P01219', 1973, source='enwiki_flag_eqguinea', reason='the 1968–1973 flag now entered',
           note_en="The tricolour with Macías Nguema's arms (1973–21 August 1979).",
           note_zh='三色旗饰马西埃·恩圭马之国徽（1973年至1979年8月21日）。')
d.save()
