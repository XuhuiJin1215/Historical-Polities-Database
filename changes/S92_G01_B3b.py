"""S92 — S3-G01-B3b: early Korea: Wiman Chosŏn, Goguryeo, Baekje, Silla and the Gaya confederacy.
PROPOSED 2026-11-09; APPLIED 2026-11-09 with D1 a, D2 a, D3 a (Xuhui: all approved) (report notes/sessions/2026-11-09-S92-G01-B3b.md). Template: changes/S91_G01_B3a.py.

Work order (docs/workflow.md, Stage 3): names -> spans (starts under I6, Baekje's end) -> re-phasing (§1a) -> rulers -> attributes ->
codes -> measures (§7b) -> events (§4a) -> relations -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45). Also: exclusion of An Seung's Goguryeo restoration and Bodeok (I2 T3, a screening find).

Switches (recommendation first; every alternative tested, see the report):
  D1 Starts of Baekje, Silla and Gaya (the Samhan successors):
      'a' I6 applied to all three. The Samhan had about 78 statelets at once (S86, X0033: F1 filter; only Baekje, Silla and Gaya pass by
          F3, holding others as dependants), so each is counted from when it held its neighbours, as v1.18 does for every filter-cut
          start: Baekje from Goi (c. 234; Britannica: "emerged as a fully developed kingdom"), Silla from Naemul (c. 356; Britannica:
          the hereditary Kim monarchy; first contemporary record 382), Gaya from c. 300 (the Byeonhan statelets are recorded as a
          non-polity league to c. 300, X0032). Traditional (nominal) starts 18 BCE, 57 BCE and 42 CE go into the notes; the
          rulers before the new starts (Baekje 7, Silla 16) are deleted and named in the notes (v1.16 rule 3).
    | 'b' traditional starts kept for Baekje (18 BCE) and Silla (57 BCE), as the v1.16 case note lists them; Gaya from c. 300 (Suro's
          42 CE is legend, and the Byeonhan exclusion runs to c. 300)
    | 'c' all three traditional: Baekje 18 BCE, Silla 57 BCE, Gaya 42 CE (Stage 2 as it stands; X0032 then overlaps Gaya 42–300)
  D2 End of Baekje:
      'a' 663: after Sabi fell (660) the Baekje generals held Juryu and the west and proclaimed Prince Buyeo Pung king; no gap (§3.3a:
          losing the capital while holding territory, as the Southern Ming), until the defeat at Baekgang and the fall of Juryu (663)
    | 'b' 660 (the conventional date): Uija's surrender; "Nominally continued until 663" in the end note
  D3 An Seung's Goguryeo restoration and the Kingdom of Bodeok (670–683):
      'a' exclusion, I2 T3: Silla recognised An Seung as King of Goguryeo (670), gave him land at Iksan as King of Bodeok (674)
          and abolished it (683)
    | 'b' not recorded now (left for gap-filling batch G2)

Run from the repo root:  python changes/S92_G01_B3b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S92_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'))}   # Xuhui 2026-11-09: D1 a, D2 a, D3 a
d = Data('.', session='S92')
W = 'enwiki;zhwiki'
WC, SL, GG, BJ, GY = 'P00127', 'P00139', 'P00141', 'P00143', 'P01396'
ALL = (WC, SL, GG, BJ, GY)
WHAN, XIN, CWEI, FYAN, SUI, TANG, LBJ, GOR, YAM = 'P00124', 'P00144', 'P00154', 'P00177', 'P00262', 'P00266', 'P00363', 'P00392', 'P00160'
I6 = SW['D1'] == 'a'                       # Baekje and Silla counted from hegemony
GY42 = SW['D1'] == 'c'                     # Gaya from the traditional 42
BJ0 = 234 if I6 else -18
SL0 = 356 if I6 else -57
GY0 = 42 if GY42 else 300
BJ1 = 663 if SW['D2'] == 'a' else 660

d.add_source('samguksagi_ws', 'Kim Busik, Samguk sagi (三国史记), geography chapters 35–37 (Goguryeo, Baekje), read on Korean Wikisource (ko.wikisource.org) through search extracts',
             'https://ko.wikisource.org/wiki/삼국사기/지리/백제', '2026-11-09',
             'Primary compilation (1145); Baekje capitals Wirye, Hanseong (371), Ungjin (475), Sabi (538, state name Nambuyeo), 760,000 households at the fall; '
             'Goguryeo at Gungnae 425 years, Pyongyang from Jangsu 15 (427), Jangan-seong from 586')
d.add_source('taipingyulan783_ws', 'Taiping yulan (太平御览), ch. 783, Eastern Barbarians: Goguryeo, quoting the Weilüe (魏略), read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/太平御覽/0783', '2026-11-09',
             'Weilüe (3rd century): Goguryeo\'s king at the foot of Hwando, land 2,000 li square, 30,000 households; Okjeo and Eastern Ye subject to it; Wang Mang renamed it "Lower Guli"')
d.add_source('jiutangshu_ws', 'Jiu Tangshu (旧唐书), ch. 199a, Eastern Barbarians (东夷: 高丽, 百济, 新罗), read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/舊唐書/卷199上', '2026-11-09',
             'Primary compilation (945); Yeon Gaesomun killed King Jianwu (Yeongnyu) in 642, enthroned Zang (Bojang) and made himself Mangniji, "and from then on ran the state"')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(WC, 'Wiman Chosŏn'), (GG, 'Goguryeo'), (BJ, 'Baekje'), (SL, 'Silla'), (GY, 'Gaya confederacy')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.add_name(WC, 'official', 'Chosŏn', '朝鲜', start=-194, end=-108, source=W,
           note_en='The state\'s own name; "Wiman" is the historians\' label for the dynasty', note_zh='国名为朝鲜；“卫满”为史家对其王朝之称')
d.add_name(BJ, 'official', 'Nambuyeo', '南扶余', start=538, end=BJ1, source='enwiki;samguksagi_ws',
           note_en='State name adopted by King Seong on the move to Sabi (538)', note_zh='圣王迁都泗沘时所改国号（538年）')
d.add_name(SL, 'alternative', 'Saro', '斯卢', start=SL0, end=503, source='enwiki;britannica',
           note_en='Earlier renderings of the name (斯卢, 斯罗, 徐罗伐) until Jijeung fixed the characters 新罗 (503)', note_zh='503年智证王定国号新罗以前，国名有斯卢、斯罗、徐罗伐等写法')
d.add_name(GY, 'alternative', 'Garak', '加洛', source='enwiki;britannica', note_en='After Geumgwan Gaya, its largest unit (Britannica: Karak)', note_zh='得名于其最大成员金官伽倻（大英百科：加洛）')
d.add_name(GY, 'alternative', 'Mimana', '任那', source='enwiki;britannica', note_en='Name in Japanese sources (Nihon shoki)', note_zh='日本史料（《日本书纪》）中之称')

# ------------------------------------------------------------------ 2. spans
d.set_span(WC, 1, source='enwiki;hanshu28',
           note_en='From Wiman\'s seizure of the throne of King Jun of Gojoseon (194 BCE) to the fall of Wanggeom-seong to Han (108 BCE). '
                   'Wiman, a commander of the Han kingdom of Yan, fled east with about a thousand followers (195 BCE); the Han governor of Liaodong made him '
                   'an outer vassal (191 or 192 BCE), a nominal tie (I1 not breached). Gojoseon before Wiman (Kings Bu and Jun) is a G1 candidate. '
                   'Evidence tier A (I4 v1.24): first contemporary record 191 BCE (the Liaodong governor\'s agreement, in the Shiji ch. 115 from Han records). '
                   'Only Wikipedia was read for this record.',
           note_zh='自卫满夺古朝鲜王准之位（前194年）起，至前108年王险城为汉所破而止。卫满本汉燕国将，前195年率千余人东走；辽东太守约以为外臣（前191或前192年），'
                   '仅为名义关系（未违I1）。卫满以前之古朝鲜（否王、准王）为G1候选。证据等级A（I4 v1.24）：最早同时代记载为前191年（辽东太守与卫满之约，见《史记》卷一百一十五，据汉代档案）。此记载仅据维基百科。')
d.set_span(GG, 1, start_precision='circa', certainty='disputed', source='enwiki;britannica;samguksagi_ws',
           note_en='Traditional start kept (I4 v1.16 rule 1): the Samguk sagi\'s narrative of Jumong (Chumo, named as founder on the Gwanggaeto stele of 414). '
                   'Not part of the Samhan system, so I6 does not apply. Ends with the fall of Pyongyang to Tang and Silla and the capture of Bojang (668); '
                   'Geom Mojam\'s restoration movement to 673 and An Seung\'s Bodeok (Silla client) are recorded in exclusions.csv. '
                   'Evidence tier A (I4 v1.24): first contemporary record 12 CE (Wang Mang\'s general killed Zou, marquis of Goguryeo; Hanshu ch. 99).',
           note_zh='保留传统起始（I4 v1.16第1条）：《三国史记》关于朱蒙之叙事（414年广开土王碑称始祖邹牟）。不属三韩体系，不适用I6。'
                   '668年唐与新罗攻陷平壤、俘宝藏王而止；剑牟岑复国运动（至673年）与新罗所立之报德国另见exclusions.csv。'
                   '证据等级A（I4 v1.24）：最早同时代记载为公元12年（王莽将严尤诱杀高句丽侯驺，《汉书》卷九十九）。')
BJ_END_EN = ('Ends 663: after Tang and Silla took Sabi and King Uija surrendered (18 July 660), the generals Gwisil Boksin and Dochim held Juryu and the '
             'western provinces and proclaimed Prince Buyeo Pung king; losing the capital while holding territory is not a gap (§3.3a, as the Southern Ming). '
             'The restoration ended with the defeat of the Baekje and Yamato fleet at Baekgang and the surrender of Juryu (663).') if SW['D2'] == 'a' else (
             'Ends 660, when Tang and Silla took Sabi and King Uija surrendered (18 July 660). Nominally continued until 663: the generals Gwisil Boksin '
             'and Dochim held Juryu with Prince Buyeo Pung as king until the defeat at Baekgang.')
BJ_END_ZH = ('663年止：唐与新罗攻陷泗沘、义慈王出降（660年7月18日）后，鬼室福信与道琛据周留城及西部诸城，奉王子扶余丰为王；失都城而仍据领土不构成中断（§3.3a，如南明）。'
             '663年白江口百济与倭国水军覆没、周留城降，复国运动终结。') if SW['D2'] == 'a' else (
             '660年唐与新罗攻陷泗沘、义慈王出降（660年7月18日）而止。名义上延续至663年：鬼室福信与道琛奉王子扶余丰据周留城，至白江口之败。')
if I6:
    d.set_span(BJ, 1, start=BJ0, end=BJ1, start_precision='circa', certainty='disputed', source='enwiki;britannica;samguksagi_ws',
               note_en='Counted from Goi (234–286), under whom Baekje "emerged as a fully developed kingdom" (Britannica), holding neighbouring Mahan '
                       'statelets (I6 F3; the about 78 Samhan statelets are filtered, S86 X0033). Traditional (nominal) start: 18 BCE (Onjo at Wiryeseong, '
                       'Samguk sagi); Baekje was then one of the 54 Mahan statelets (伯济, Sanguozhi ch. 30). The Samguk sagi\'s seven kings before Goi '
                       '(Onjo, Daru, Giru, Gaeru, Chogo, Gusu, Saban) are not entered (v1.16 rule 3). ' + BJ_END_EN +
                       ' Evidence tier A (I4 v1.24): first contemporary record 372 (King Yeogu, i.e. Geunchogo, sent envoys to Eastern Jin; Jin shu).',
               note_zh='自古尔王（234—286年）起算，大英百科称百济此时“发展为成熟王国”，统辖邻近马韩诸国（I6 F3；三韩约78小国适用筛选，S86 X0033）。'
                       '传统（名义）起始：前18年（温祚都慰礼城，《三国史记》）；其时百济为马韩54国之一（伯济，《三国志》卷三十）。古尔王以前七王（温祚、多娄、己娄、盖娄、肖古、仇首、沙伴）不录（v1.16第3条）。'
                       + BJ_END_ZH + '证据等级A（I4 v1.24）：最早同时代记载为372年（百济王余句即近肖古王遣使东晋，《晋书》）。')
    d.set_span(SL, 1, start=SL0, start_precision='circa', certainty='disputed', source='enwiki;britannica;zhwiki',
               note_en='Counted from Naemul (356–402), with whom the hereditary monarchy of the Kim house was established (Britannica) and Silla held the '
                       'neighbouring Jinhan statelets (I6 F3; the Samhan statelets are filtered, S86 X0033). Traditional (nominal) start: 57 BCE (Hyeokgeose, '
                       'Samguk sagi); Saro was then one of the 12 Jinhan statelets (斯卢, Sanguozhi ch. 30). The Samguk sagi\'s sixteen rulers of the Pak, Seok '
                       'and Kim houses before Naemul are not entered (v1.16 rule 3). Ends 935, when King Gyeongsun surrendered the kingdom to Goryeo. '
                       'Evidence tier A (I4 v1.24): first contemporary record 382 (envoy of "King Louhan" of Silla, i.e. Naemul, to Former Qin, as reported '
                       'from the Qin shu in zhwiki and enwiki; not read).',
               note_zh='自奈勿王（356—402年）起算，大英百科称金氏世袭王权自此确立，新罗统辖邻近辰韩诸国（I6 F3；三韩小国适用筛选，S86 X0033）。'
                       '传统（名义）起始：前57年（赫居世，《三国史记》）；其时斯卢为辰韩十二国之一（《三国志》卷三十）。奈勿以前朴、昔、金三姓十六王不录（v1.16第3条）。'
                       '935年敬顺王降高丽而止。证据等级A（I4 v1.24）：最早同时代记载为382年（新罗王楼寒即奈勿遣使前秦，据中英文维基所引《秦书》，未读原文）。')
else:
    d.set_span(BJ, 1, end=BJ1, start_precision='circa', certainty='disputed', source='enwiki;britannica;samguksagi_ws',
               note_en='Traditional start kept (I4 v1.16 rule 1): Onjo at Wiryeseong (Samguk sagi); Britannica dates the developed kingdom to Goi (234–286). '
                       + BJ_END_EN + ' Evidence tier A (I4 v1.24): first contemporary record c. 250 (伯济 among the Mahan statelets, Sanguozhi ch. 30).',
               note_zh='保留传统起始（I4 v1.16第1条）：温祚都慰礼城（《三国史记》）；大英百科以古尔王（234—286年）时为成熟王国。'
                       + BJ_END_ZH + '证据等级A（I4 v1.24）：最早同时代记载约250年（《三国志》卷三十马韩诸国中之伯济）。')
    d.set_span(SL, 1, start_precision='circa', certainty='disputed', source='enwiki;britannica;zhwiki',
               note_en='Traditional start kept (I4 v1.16 rule 1): Hyeokgeose (Samguk sagi); Britannica dates the hereditary Kim monarchy to Naemul (356–402). '
                       'Ends 935, when King Gyeongsun surrendered the kingdom to Goryeo. Evidence tier A (I4 v1.24): first contemporary record c. 250 '
                       '(斯卢 among the Jinhan statelets, Sanguozhi ch. 30).',
               note_zh='保留传统起始（I4 v1.16第1条）：赫居世（《三国史记》）；大英百科以奈勿王（356—402年）时确立金氏世袭王权。'
                       '935年敬顺王降高丽而止。证据等级A（I4 v1.24）：最早同时代记载约250年（《三国志》卷三十辰韩诸国中之斯卢）。')
GY_TAIL_EN = ('A league of Gaya kingdoms with joint external action (I5, S27): led by Geumgwan Gaya at Gimhae, then from the 5th century by Daegaya at '
              'Goryeong, which joined Baekje against Silla (554). Silla annexed Geumgwan Gaya (532) and conquered Daegaya (562). The member statelets are not '
              'recorded separately. Evidence tier A (I4 v1.24): first contemporary record 400 (任那加罗 on the Gwanggaeto stele of 414).')
GY_TAIL_ZH = ('伽倻诸国之联盟，对外共同行动（I5，S27）：先由金海金官伽倻主导，5世纪起由高灵大伽倻主导，与百济联合对抗新罗（554年）。新罗于532年并金官伽倻，562年灭大伽倻。'
              '成员小国不单列。证据等级A（I4 v1.24）：最早同时代记载为400年（414年广开土王碑之“任那加罗”）。')
if GY42:
    d.set_span(GY, 1, start_precision='circa', certainty='disputed', source='enwiki;britannica',
               note_en='Traditional start kept: Suro of Geumgwan Gaya (42, Samguk yusa); Britannica calls the date "highly unreliable", the league having formed '
                       'before the 3rd century. ' + GY_TAIL_EN,
               note_zh='保留传统起始：金官伽倻首露王（42年，《三国遗事》）；大英百科称此年“极不可靠”，联盟形成于3世纪以前。' + GY_TAIL_ZH)
else:
    d.set_span(GY, 1, start=GY0, start_precision='circa', certainty='disputed', source='enwiki;britannica',
               note_en='Counted from c. 300, when the Byeonhan statelets, recorded as a league without standing common institutions to c. 300 (S86, X0032), '
                       'formed the Gaya league under Geumgwan Gaya. Traditional (nominal) start: 42 (Suro of Geumgwan Gaya, born from a golden egg in the '
                       'Samguk yusa); Britannica calls the date "highly unreliable". The Samguk yusa\'s early kings of Geumgwan Gaya (Suro 42–199 and his '
                       'successors) are not entered (v1.16 rule 3). ' + GY_TAIL_EN,
               note_zh='自约300年起算：此前弁韩诸国为无常设共同机构之联盟（至约300年，S86，X0032），其后在金官伽倻主导下结成伽倻联盟。传统（名义）起始：42年'
                       '（《三国遗事》金卵所生之金官伽倻首露王）；大英百科称此年“极不可靠”。《三国遗事》所载金官伽倻早期诸王（首露王42—199年及其后继者）不录（v1.16第3条）。' + GY_TAIL_ZH)

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[WC] = d.rephase(WC, [P(-194, -108, 'Wiman to Ugeo', '卫满至右渠',
    'The whole polity. From Wiman\'s seizure of the throne (194 BCE): an outer vassal of Han that subdued Jinbeon and Imdun, lost the Ye of Nan Lü (128 BCE) '
    'and fell to Han after a year\'s war (108 BCE).',
    '政权全期。自卫满夺位（前194年）起：为汉外臣，降服真番、临屯，前128年濊君南闾叛附汉，经一年战争于前108年为汉所灭。')], source=W)
PH[GG] = d.rephase(GG, [
    P(-37, 53, 'Founding kings', '建国诸王',
      'From Jumong\'s traditional founding at Jolbon (37 BCE): the court moved to Gungnae (3 CE), the kings fought Buyeo and the Han commanderies, '
      'and Wang Mang\'s general killed the marquis Zou (12 CE), until Taejo\'s accession (53).',
      '自朱蒙于卒本传统建国（前37年）起：迁都国内城（公元3年），与夫余及汉郡交战，王莽将严尤杀高句丽侯驺（12年），至太祖王即位（53年）。'),
    P(53, 197, 'From Taejo\'s accession', '太祖王即位以后',
      'From the accession of Taejo (53), with whom hereditary kingship in the Go house was established: Okjeo and Dongye made tributary, raids on Liaodong '
      'and Xuantu, and Gogukcheon\'s grain-loan law (194), until the succession war of 197.',
      '自太祖王即位（53年）、高氏世袭王位确立起：臣服沃沮、东濊，侵扰辽东、玄菟，故国川王行赈贷法（194年），至197年王位之争。'),
    P(197, 313, 'From the succession war of 197', '197年王位之争以后',
      'From the accession of Sansang (197), after his brother Balgi\'s revolt with Gongsun Du\'s help: the court at Hwando, sacked by the Wei general '
      'Guanqiu Jian (244), until the conquest of Lelang (313).',
      '自山上王即位（197年）、其兄发岐借公孙度之兵作乱后起：都丸都，为魏将毌丘俭攻破（244年），至灭乐浪（313年）。'),
    P(313, 371, 'From the conquest of Lelang', '灭乐浪以后',
      'From Micheon\'s conquest of Lelang (313) and Daifang (314): Former Yan sacked Hwando (342), and Baekje killed King Gogugwon at Pyongyang (371).',
      '自美川王灭乐浪（313年）、带方（314年）起：前燕攻破丸都（342年），百济于平壤城杀故国原王（371年）。'),
    P(371, 391, 'Reforms of Sosurim', '小兽林王改革',
      'From the accession of Sosurim (371): Buddhism adopted and the Taehak founded (372), a code of laws issued (373); Gogugyang fought Later Yan for '
      'Liaodong (385).', '自小兽林王即位（371年）起：受容佛教、立太学（372年），颁律令（373年）；故国壤王与后燕争夺辽东（385年）。'),
    P(391, 427, 'Reign of Gwanggaeto', '广开土王时期',
      'From the accession of Gwanggaeto (391): Baekje forced to submit (396), Silla relieved from Wa and Gaya (400), Liaodong and Buyeo lands taken, '
      'until the move to Pyongyang (427).', '自广开土王即位（391年）起：迫降百济（396年），救新罗于倭与伽倻（400年），取辽东与夫余之地，至迁都平壤（427年）。'),
    P(427, 545, 'From the move to Pyongyang', '迁都平壤以后',
      'From Jangsu\'s move of the capital to Pyongyang (427): Hanseong taken from Baekje (475) and the widest extent under Jangsu and Munja, until the '
      'succession war of 545.', '自长寿王迁都平壤（427年）起：攻取百济汉城（475年），长寿王、文咨明王时疆域最广，至545年王位之争。'),
    P(545, 642, 'From the succession war of 545', '545年王位之争以后',
      'From the war of two aristocratic factions over Yangwon\'s succession (545): the Han River basin lost (551) and four Sui invasions defeated '
      '(598–614, Salsu 612), until Yeon Gaesomun\'s coup (642).',
      '自两派贵族争立阳原王之战（545年）起：失汉江流域（551年），四败隋军（598—614年，萨水612年），至渊盖苏文政变（642年）。'),
    P(642, 668, 'Dictatorship of Yeon Gaesomun', '渊盖苏文专政',
      'From Yeon Gaesomun\'s coup (642), who killed Yeongnyu and ruled through Bojang as Dae Mangniji: Tang invasions (645, 661), his sons\' feud (666) and '
      'the fall of Pyongyang (668).', '自渊盖苏文政变（642年）、弑荣留王、以大莫离支挟宝藏王执政起：唐军来犯（645、661年），诸子内讧（666年），至平壤陷落（668年）。')], source=W)
BJ_PH = ([P(-18, 234, 'Early kings at Wiryeseong', '慰礼城诸王',
             'Long phase: no datable turning point in the traditional record. From Onjo\'s traditional founding at Wiryeseong (18 BCE), one of the Mahan '
             'statelets, to the accession of Goi (234).', '长阶段：传统记载中无可确定年代之转折。自温祚传统上建都慰礼城（前18年）、为马韩诸国之一起，至古尔王即位（234年）。')]
         if not I6 else []) + [
    P(234, 346, 'From Goi\'s accession', '古尔王即位以后',
      ('From the accession of Goi (234): ' if not I6 else 'From the accession of Goi (234), under whom Baekje became a developed kingdom: ')
      + 'six ministers and sixteen grades (260, Samguk sagi) and the absorption of neighbouring Mahan statelets, until Geunchogo\'s accession (346).',
      '自古尔王即位（234年）起：置六佐平、十六官品（260年，《三国史记》），兼并邻近马韩诸国，至近肖古王即位（346年）。'),
    P(346, 384, 'Reigns of Geunchogo and Geungusu', '近肖古王与近仇首王时期',
      'From the accession of Geunchogo (346): the rest of Mahan conquered (369), King Gogugwon killed at Pyongyang and the court at Hanseong (371), envoys '
      'to Eastern Jin (372).', '自近肖古王即位（346年）起：征服马韩余部（369年），于平壤城杀故国原王、移都汉城（371年），遣使东晋（372年）。'),
    P(384, 475, 'From the adoption of Buddhism', '受容佛教以后',
      'From Chimnyu\'s adoption of Buddhism (384): Gwanggaeto\'s attacks (396), the alliance with Silla (433), until Jangsu took Hanseong and killed '
      'King Gaero (475).', '自枕流王受容佛教（384年）起：广开土王来攻（396年），与新罗结盟（433年），至长寿王攻陷汉城、杀盖卤王（475年）。'),
    P(475, 538, 'Ungjin period', '熊津时期',
      'From the move to Ungjin after the fall of Hanseong (475): recovery under Dongseong and Muryeong, until the move to Sabi (538).',
      '自汉城陷落后迁都熊津（475年）起：东城王、武宁王时国势恢复，至迁都泗沘（538年）。'),
    P(538, 660, 'Sabi period', '泗沘时期',
      'From Seong\'s move to Sabi and the state name Nambuyeo (538): the Han River basin won and lost to Silla (551–553), Seong killed at Gwansan (554), '
      'wars with Silla, until the fall of Sabi (660).',
      '自圣王迁都泗沘、改国号南扶余（538年）起：得而复失汉江流域于新罗（551—553年），圣王战死管山城（554年），与新罗连年交战，至泗沘陷落（660年）。')] + (
    [P(660, 663, 'Restoration war', '复国战争',
       'Short phase: a war that suspended normal government (§1a Ph3). From the fall of Sabi (660): Gwisil Boksin and Dochim held Juryu and the west and '
       'proclaimed Buyeo Pung king, until the defeat at Baekgang and the fall of Juryu (663).',
       '短阶段：战争中断正常统治（§1a Ph3）。自泗沘陷落（660年）起：鬼室福信、道琛据周留城及西部，奉扶余丰为王，至白江口之败与周留城陷落（663年）。')]
    if SW['D2'] == 'a' else [])
PH[BJ] = d.rephase(BJ, BJ_PH, source=W)
SL_EARLY = [
    P(-57, 57, 'Founding Pak kings', '朴氏始祖诸王',
      'From Hyeokgeose\'s traditional founding (57 BCE): Saro, one of the twelve Jinhan statelets, under kings of the Pak house (traditional dates), until '
      'Talhae of the Seok house (57 CE).', '自赫居世传统建国（前57年）起：辰韩十二国之一斯卢，由朴氏诸王统治（传统纪年），至昔氏脱解即位（57年）。'),
    P(57, 80, 'Reign of Talhae', '脱解尼师今时期',
      'From the accession of Talhae of the Seok house (57), a change of ruling house (§1a Ph2b), to the return of the Pak house under Pasa (80).',
      '自昔氏脱解即位（57年，王族更替，§1a Ph2b）起，至朴氏婆娑复位（80年）。'),
    P(80, 184, 'Later Pak kings', '朴氏后期诸王',
      'From the accession of Pasa (80): wars with neighbouring statelets and with Gaya in the traditional record, until Beolhyu of the Seok house (184).',
      '自婆娑尼师今即位（80年）起：传统记载中与邻近小国及伽倻交战，至昔氏伐休即位（184年）。'),
    P(184, 262, 'Seok kings', '昔氏诸王',
      'From the accession of Beolhyu (184) to Michu, the first king of the Kim house (262).', '自伐休尼师今即位（184年）起，至金氏首位国王味邹即位（262年）。'),
    P(262, 284, 'Reign of Michu', '味邹尼师今时期',
      'From the accession of Michu (262), the first Kim king, to the return of the Seok house under Yurye (284).', '自金氏味邹即位（262年）起，至昔氏儒礼复位（284年）。'),
    P(284, 356, 'Later Seok kings', '昔氏后期诸王',
      'From the accession of Yurye (284) to the accession of Naemul (356).', '自儒礼尼师今即位（284年）起，至奈勿即位（356年）。')]
SL_PH = ([] if I6 else SL_EARLY) + [
    P(356, 503, 'Maripgan period', '麻立干时期',
      ('From Naemul\'s accession (356), when the Kim house became hereditary: ' if I6 else 'From Naemul\'s accession (356), when the Kim house became hereditary: ')
      + 'Goguryeo relieved Silla from Wa and Gaya (400) and kept troops in it, the alliance with Baekje (433), until Jijeung took the royal title (503).',
      '自奈勿即位（356年）、金氏世袭起：高句丽救新罗于倭与伽倻（400年）并驻军其地，与百济结盟（433年），至智证王称王（503年）。'),
    P(503, 540, 'Reforms of Jijeung and Beopheung', '智证王与法兴王改革',
      'From Jijeung\'s adoption of the title king and the state name Silla (503): provinces under governors (505), a code of laws (520), Buddhism '
      'recognised (528) and Geumgwan Gaya annexed (532).', '自智证王称王、定国号新罗（503年）起：设州置军主（505年），颁律令（520年），公认佛教（528年），并金官伽倻（532年）。'),
    P(540, 576, 'Reign of Jinheung', '真兴王时期',
      'From the accession of Jinheung (540): the Han River basin taken (551–553), Baekje defeated at Gwansan (554), Daegaya conquered (562) and the Hwarang organised.',
      '自真兴王即位（540年）起：取汉江流域（551—553年），管山城大败百济（554年），灭大伽倻（562年），组织花郎。'),
    P(576, 654, 'Jinji to Jindeok', '真智王至真德女王',
      'From the accession of Jinji (576): wars on two fronts with Baekje and Goguryeo, Daeya fortress lost (642), the alliance with Tang (648), until the '
      'accession of Muyeol (654).', '自真智王即位（576年）起：两面与百济、高句丽交战，失大耶城（642年），与唐结盟（648年），至武烈王即位（654年）。'),
    P(654, 668, 'Wars of unification', '统一战争',
      'From Muyeol\'s accession (654), the first king of true-bone rank: the Silla–Tang conquest of Baekje (660) and of Goguryeo (668).',
      '自真骨出身之武烈王即位（654年）起：罗唐联军灭百济（660年）、高句丽（668年）。'),
    P(668, 780, 'From the fall of Goguryeo', '灭高句丽以后',
      'From the fall of Pyongyang (668): the war that expelled Tang (670–676), the nine provinces and five secondary capitals (685), until King Hyegong was '
      'killed in the revolt of 780.', '自平壤陷落（668年）起：逐唐之战（670—676年），设九州五小京（685年），至780年叛乱中惠恭王被杀。'),
    P(780, 892, 'Late period', '下代',
      'From the accession of Seondeok (780), after Hyegong\'s death: succession struggles among the true-bone nobles, Kim Heonchang\'s revolt (822) and the '
      'peasant risings of 889, until Later Baekje broke away (892).', '自惠恭王死、宣德王即位（780年）起：真骨贵族争位，金宪昌之乱（822年），889年农民起义，至后百济自立（892年）。'),
    P(892, 912, 'Later Three Kingdoms', '后三国时期',
      'From Gyeon Hwon\'s rising in the south-west (892): Later Baekje and Gung Ye\'s state took most of the kingdom, until the accession of the Pak house (912).',
      '自甄萱起兵西南（892年）起：后百济与弓裔之国据其大半，至朴氏即位（912年）。'),
    P(912, 927, 'Kings of the Pak house', '朴氏诸王',
      'From the accession of Sindeok of the Pak house (912), a change of ruling house: Silla confined to the Gyeongju region between Later Baekje and Goryeo, '
      'until Gyeon Hwon sacked Gyeongju (927).', '自朴氏神德王即位（912年，王族更替）起：新罗仅据庆州一带，处后百济与高丽之间，至甄萱攻破庆州（927年）。'),
    P(927, 935, 'Reign of Gyeongsun', '敬顺王时期',
      'Short phase: a change of ruling house (§1a Ph2b). From Gyeon Hwon\'s sack of Gyeongju and enthronement of Gyeongsun of the Kim house (927) to his '
      'surrender to Goryeo (935).', '短阶段：王族更替（§1a Ph2b）。自甄萱攻破庆州、立金氏敬顺王（927年）起，至其降高丽（935年）。')]
PH[SL] = d.rephase(SL, SL_PH, source=W)
GY_PH = [
    P(GY0, 400, 'League led by Geumgwan Gaya', '金官伽倻主导时期',
      ('Long phase: before the 4th century only the Samguk yusa\'s tradition and the Sanguozhi\'s list of Byeonhan statelets. From Suro\'s traditional '
       'founding (42): ' if GY42 else 'From the formation of the league out of the Byeonhan statelets (c. 300): ')
      + 'Geumgwan Gaya at Gimhae led the league and traded iron to Lelang and Wa, until Goguryeo\'s campaign of 400.',
      ('长阶段：4世纪以前仅有《三国遗事》之传说与《三国志》弁辰诸国名录。自首露王传统建国（42年）起：' if GY42 else '自弁韩诸国结成联盟（约300年）起：')
      + '金海金官伽倻主导联盟，向乐浪与倭输出铁器，至400年高句丽南征。'),
    P(400, 532, 'League led by Daegaya', '大伽倻主导时期',
      'From Goguryeo\'s campaign against Wa and Gaya (400), which broke Geumgwan Gaya: leadership passed to Daegaya at Goryeong, whose king Haji sent '
      'envoys to Southern Qi (479), until Silla annexed Geumgwan Gaya (532).',
      '自高句丽南征倭与伽倻（400年）、金官伽倻受挫起：主导权移至高灵大伽倻，其王荷知遣使南齐（479年），至新罗并金官伽倻（532年）。'),
    P(532, 562, 'From the fall of Geumgwan Gaya', '金官伽倻亡后',
      'From Silla\'s annexation of Geumgwan Gaya (532): conferences with Baekje at Sabi (541, 544) and the defeat with Baekje at Gwansan (554), until '
      'Silla conquered Daegaya (562).', '自新罗并金官伽倻（532年）起：与百济会于泗沘（541、544年），随百济败于管山城（554年），至新罗灭大伽倻（562年）。')]
PH[GY] = d.rephase(GY, GY_PH, source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki "List of monarchs of Korea"; zhwiki 朝鲜半岛君主列表 for Silla)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', 'enwiki'), **f)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src='enwiki'):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
def ren(rid, src='enwiki', why='enwiki list of monarchs of Korea', **f):
    d.rename_ruler(rid, source=src, reason=why, **f)
NEW_T = [('title.maripgan', 'Maripgan', '麻立干'), ('title.dae_mangniji', 'Dae Mangniji', '大莫离支')]
if not I6:
    NEW_T += [('title.geoseogan', 'Geoseogan', '居西干'), ('title.chachaung', 'Chachaung', '次次雄'), ('title.isageum', 'Isageum', '尼师今')]
for tid, en, zh in NEW_T:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n' if tid == 'title.dae_mangniji' else 'm', source='enwiki',
               note_en='Kept untranslated as in English historiography (A.4)', note_zh='依英文史学惯例保留原称（A.4）')

# Wiman Chosŏn
R('R002888', end='', end_precision='unknown', source='enwiki;hanshu28')
note('R002888', 'Took the throne from King Jun (194 BCE); made an outer vassal by the Han governor of Liaodong (191 or 192 BCE); his son and successor is not named in the sources',
     '前194年夺准王之位；辽东太守约为外臣（前191或前192年）；其子继位，史失其名')
ren('R002889', name_en='Wi Ugeo', name_zh='卫右渠', alt_name_en='King Ugeo', alt_name_zh='右渠王', why='personal name with the house name Wi (enwiki: Wi Ugeo)')
R('R002889', start='', start_precision='unknown')
note('R002889', 'Grandson of Wi Man; killed by his own ministers during the Han siege of Wanggeom-seong (108 BCE)', '卫满之孙；前108年汉军围王险城时为其臣所杀')

# Goguryeo: titles (King for the early kings; Taewang from Gogugwon, as the inscriptions use it)
GG_ROWS = [f'R{n:06d}' for n in range(3009, 3037)]
for rid in GG_ROWS:
    R(rid, source='enwiki;britannica')
for rid in GG_ROWS[:15]:
    d.set_ruler(rid, title_id='title.king', source='enwiki', reason='Taewang is attested only from the 4th century (Moduru epitaph, Gwanggaeto stele); the stele calls the founders 王 (A.4)')
note('R003024', 'Taewang is first attested for him (Moduru epitaph) and for Gwanggaeto (stele of 414); earlier kings are styled King (王)',
     '太王之称始见于其人（牟头娄墓志）及广开土王（414年碑）；此前诸王称王')
ren('R003010', name_en='Hae Yuri', name_zh='解琉璃', why='enwiki lists the personal name under the Hae house (解琉璃; also Yuryu 孺留 on the stele)')
ren('R003011', name_en='Hae Muhyul', name_zh='解无恤', why='enwiki lists the personal name under the Hae house (解无恤)')
note('R003014', 'With Taejo hereditary kingship in the Go house was established (Britannica)', '太祖王时高氏世袭王位确立（大英百科）', src='enwiki;britannica')
note('R003027', 'Died 412 (Samguk sagi; Britannica dates Jangsu from 413); buried 414 (stele)', '412年卒（《三国史记》；大英百科作长寿王413年即位）；414年葬（碑）', src='enwiki;britannica')
ren('R003035', alt_name_en='Yeongnyu of Goguryeo', why='enwiki spelling Yeongnyu')
note('R003036', 'Enthroned by Yeon Gaesomun (642); captured when Pyongyang fell (668)', '642年为渊盖苏文所立；668年平壤陷落被俘')
add(GG, 'Yeon Gaesomun', '渊盖苏文', 642, 666, title='title.dae_mangniji', role='effective_ruler', ep='', cert='probable',
    nen='Killed King Yeongnyu and over a hundred ministers (642) and ruled as Dae Mangniji through Bojang (Jiu Tangshu ch. 199a); died 666 (enwiki; his son Namsaeng\'s epitaph gives 665)',
    nzh='642年弑荣留王及大臣百余人，以大莫离支挟宝藏王执政（《旧唐书》卷一百九十九上）；666年卒（英文维基；其子男生墓志作665年）', src='enwiki;jiutangshu_ws')
add(GG, 'Yeon Namsaeng', '渊男生', 666, 666, title='title.dae_mangniji', role='effective_ruler',
    nen='Eldest son, succeeded as Dae Mangniji; ousted by his brothers while inspecting the frontier and fled to Tang (666)', nzh='长子，继为大莫离支；巡边时为诸弟所逐，投唐（666年）')
add(GG, 'Yeon Namgeon', '渊男建', 666, 668, title='title.dae_mangniji', role='effective_ruler',
    nen='Seized Pyongyang and the court from Namsaeng (666); held out until the fall of Pyongyang (668)', nzh='666年夺平壤与朝政；守城至平壤陷落（668年）')

# Baekje
BJ_ROWS = [f'R{n:06d}' for n in range(3105, 3136)]
if I6:
    for rid in BJ_ROWS[:7]:
        d.delete_ruler(rid, reason='before Goi (234): Baekje is counted from its hegemony under I6 F3 (S92 D1 a); the traditional kings are named in the span note (v1.16 rule 3)',
                       source='enwiki;britannica')
    BJ_ROWS = BJ_ROWS[7:]
else:
    for rid, en, zh, aen, azh in [('R003106', 'Buyeo Daru', '扶余多娄', 'Daru of Baekje', '多娄王'), ('R003107', 'Buyeo Giru', '扶余己娄', 'Giru of Baekje', '己娄王'),
                                  ('R003108', 'Buyeo Gaeru', '扶余盖娄', 'Gaeru of Baekje', '盖娄王'), ('R003109', 'Buyeo Chogo', '扶余肖古', 'Chogo of Baekje', '肖古王'),
                                  ('R003110', 'Buyeo Gusu', '扶余仇首', 'Gusu of Baekje', '仇首王'), ('R003111', 'Buyeo Saban', '扶余沙泮', 'Saban of Baekje', '沙泮王')]:
        ren(rid, name_en=en, name_zh=zh, alt_name_en=aen, alt_name_zh=azh, why='Sinosphere rule (A.5): personal name main, designation alternative')
    for rid in BJ_ROWS[:7]:
        note(rid, 'Traditional dates (Samguk sagi)', '传统纪年（《三国史记》）')
for rid in BJ_ROWS:
    R(rid, source='enwiki')
for rid, en, zh, aen, azh in [('R003112', 'Buyeo Goi', '扶余古尔', 'Goi of Baekje', '古尔王'), ('R003113', 'Buyeo Chaekgye', '扶余责稽', 'Chaekgye of Baekje', '责稽王'),
                              ('R003114', 'Buyeo Bunseo', '扶余汾西', 'Bunseo of Baekje', '汾西王'), ('R003115', 'Buyeo Biryu', '扶余比流', 'Biryu of Baekje', '比流王'),
                              ('R003116', 'Buyeo Gye', '扶余契', 'Gye of Baekje', '契王'), ('R003119', 'Buyeo Chimnyu', '扶余枕流', 'Chimnyu of Baekje', '枕流王'),
                              ('R003120', 'Buyeo Jinsa', '扶余辰斯', 'Jinsa of Baekje', '辰斯王'), ('R003121', 'Buyeo Asin', '扶余阿莘', 'Asin of Baekje', '阿莘王'),
                              ('R003127', 'Buyeo Samgeun', '扶余三斤', 'Samgeun of Baekje', '三斤王')]:
    ren(rid, name_en=en, name_zh=zh, alt_name_en=aen, alt_name_zh=azh, why='Sinosphere rule (A.5): personal name main, designation alternative (enwiki list)')
ren('R003122', name_en='Buyeo Yeong', name_zh='扶余映', why='enwiki: Buyeo Yeong (映)')
ren('R003123', name_en='Guisin', name_zh='久尔辛', alt_name_en='Guisin of Baekje', alt_name_zh='久尔辛王', why='personal name not recorded (enwiki): the designation without the title (A.5)')
ren('R003126', name_en='Buyeo Modo', name_zh='扶余牟都', why='enwiki: Buyeo Do, Buyeo Modo (牟都)')
ren('R003128', name_en='Buyeo Modae', name_zh='扶余牟大', why='enwiki: Buyeo Modae (牟大)')
ren('R003129', name_en='Buyeo Sama', name_zh='扶余斯摩', why='enwiki: Buyeo Sama (斯摩)')
ren('R003132', name_en='Buyeo Gye', name_zh='扶余季', why='enwiki: Buyeo Gye (季)')
note('R003117', 'Envoys to Eastern Jin as King Yeogu (余句, 372); moved the court to Hanseong (371)', '以百济王余句之名遣使东晋（372年）；371年移都汉城', src='enwiki;samguksagi_ws')
note('R003130', 'Killed at Gwansan fortress (554)', '战死于管山城（554年）')
note('R003135', 'Surrendered to Tang and Silla (18 July 660); taken to Tang', '660年7月18日降唐与新罗；被押往唐')
if SW['D2'] == 'a':
    add(BJ, 'Buyeo Pung', '扶余丰', 660, 663, alt_en='', nen='Son of Uija, a hostage at the Yamato court; proclaimed king by Gwisil Boksin (660), returned with Yamato troops (661), had Boksin killed and fled to Goguryeo after Baekgang (663)',
        nzh='义慈王之子，质于倭国；660年为鬼室福信所奉立，661年随倭军返国，后杀福信，白江口之败后奔高句丽', src='enwiki')

# Silla (enwiki list for dates and designations; zhwiki 朝鲜半岛君主列表 / 新罗君主列表 for personal names)
SL_ROWS = [f'R{n:06d}' for n in range(2952, 3008)]
if I6:
    for rid in SL_ROWS[:16]:
        d.delete_ruler(rid, reason='before Naemul (356): Silla is counted from its hegemony under I6 F3 (S92 D1 a); the traditional rulers are named in the span note (v1.16 rule 3)',
                       source='enwiki;britannica')
    SL_ROWS = SL_ROWS[16:]
else:
    d.set_ruler('R002952', title_id='title.geoseogan', source=W, reason='A.4: Silla\'s own title, kept untranslated as in enwiki')
    d.set_ruler('R002953', title_id='title.chachaung', source=W, reason='A.4')
    for rid in SL_ROWS[2:16]:
        d.set_ruler(rid, title_id='title.isageum', source=W, reason='A.4: Isageum (尼师今), Silla\'s title from Yuri to Heulhae')
    ren('R002957', src=W, alt_name_en='Jima of Silla', why='enwiki spelling Jima')
    ren('R002959', src=W, alt_name_en='Adalla of Silla', why='enwiki spelling Adalla')
    note('R002963', 'zhwiki ends his reign in 262', '中文维基作262年', src=W)
    for rid in SL_ROWS[:16]:
        note(rid, 'Traditional dates (Samguk sagi)', '传统纪年（《三国史记》）', src=W)
for rid in SL_ROWS:
    R(rid, source=W)
for rid in ('R002968', 'R002969', 'R002970', 'R002971', 'R002972'):
    d.set_ruler(rid, title_id='title.maripgan', source=W, reason='A.4: Maripgan (麻立干), Silla\'s title from Naemul to Soji (enwiki)')
note('R002968', 'Recorded as King Louhan (楼寒) in his envoy to Former Qin (382, the Qin shu as cited in zhwiki); the hereditary Kim monarchy dates from him (Britannica)',
     '其382年遣使前秦，《秦书》作新罗王楼寒（据中文维基所引）；金氏世袭王权自其始（大英百科）', src='enwiki;zhwiki;britannica')
ren('R002970', src=W, alt_name_en='Nulji of Silla', why='enwiki spelling Nulji')
ren('R002973', src=W, name_en='Kim Jidaero', name_zh='金智大路', why='personal name Jidaero 智大路 (zhwiki; the Naengsu-ri stele of 503 writes 至都卢)')
d.set_ruler('R002973', title_id='title.maripgan', end=503, source=W, reason='took the title wang in 503 (A.2: a new title is a new row)')
add(SL, 'Kim Jidaero', '金智大路', 503, 514, alt_en='Jijeung of Silla', alt_zh='智证王', src=W,
    nen='Adopted the Chinese royal title wang and fixed the state name Silla (503)', nzh='503年始称王，定国号新罗')
for rid, en, zh, why in [('R002974', 'Kim Wonjong', '金原宗', 'zhwiki 金原宗'), ('R002975', 'Kim Sammaekjong', '金彡麦宗', 'zhwiki 金彡麦宗'),
                         ('R002976', 'Kim Saryun', '金舍轮', 'zhwiki 金舍轮'), ('R002977', 'Kim Baekjeong', '金伯净', 'zhwiki 金伯净'),
                         ('R002983', 'Kim Ihong', '金理洪', 'zhwiki 金理洪 (the legacy English form did not match the Chinese)'),
                         ('R002984', 'Kim Heunggwang', '金兴光', 'romanisation'), ('R002985', 'Kim Seunggyeong', '金承庆', 'romanisation'),
                         ('R002986', 'Kim Heonyeong', '金宪英', 'romanisation'), ('R002990', 'Kim Junong', '金俊邕', 'romanisation'),
                         ('R002994', 'Kim Jeryung', '金悌隆', 'romanisation'), ('R002998', 'Kim Uijeong', '金谊靖', 'romanisation'),
                         ('R002999', 'Kim Eungnyeom', '金膺廉', 'romanisation')]:
    ren(rid, src=W, name_en=en, name_zh=zh, why=f'personal name ({why})')
for rid, aen in [('R002978', 'Queen Seondeok of Silla'), ('R002979', 'Queen Jindeok of Silla'), ('R003002', 'Queen Jinseong of Silla'), ('R002980', 'Muyeol of Silla')]:
    ren(rid, src=W, alt_name_en=aen, why='enwiki article title (A.1 alternative-name pattern)')
note('R002974', 'Inscriptions style him 法兴太王 (Taewang); the chronicles use King', '碑铭称法兴太王；史书称王', src=W)
note('R002989', 'zhwiki ends his reign in 799', '中文维基作799年', src=W)
note('R002993', 'Renamed Gyeonghwi 景徽', '后改名景徽', src=W)
note('R002991', 'Later renamed Junghui 重熙', '后改名重熙', src=W)
note('R003007', 'Enthroned by Gyeon Hwon after the sack of Gyeongju (927); surrendered to Goryeo (935)', '927年甄萱破庆州后所立；935年降高丽', src=W)

# Gaya: only dated kings of the leading state (Daegaya); the Samguk yusa's Geumgwan list is genealogical (v1.16 rule 3)
add(GY, 'Haji', '荷知', 479, 479, sp='floruit', ep='floruit', alt_en='King of Gara', alt_zh='加罗国王',
    nen='Sent an envoy to Southern Qi and was made General Who Supports the State and King of his country (Nan Qi shu, 479); usually identified as a king of Daegaya',
    nzh='479年遣使南齐，受封辅国将军、本国王（《南齐书》）；一般认为系大伽倻之王')
add(GY, 'Inoe', '异脑', 522, 522, sp='floruit', ep='floruit', alt_en='King Inoe', alt_zh='异脑王',
    nen='King of Daegaya who married a Silla princess (522, Samguk sagi)', nzh='大伽倻王，522年娶新罗王女（《三国史记》）')
add(GY, 'Doseolji', '道设智', '', 562, sp='unknown', alt_en='King Doseolji', alt_zh='道设智王', cert='disputed',
    nen='Last king of Daegaya when Silla conquered it (562); enwiki gives "Wolgwang or Doseolji"', nzh='562年新罗灭大伽倻时之末王；英文维基作“月光或道设智”')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, groups
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='KOR'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
term('place.jolbon', 'Jolbon', '卒本', 'Huanren', '桓仁', 'zh:五女山城 || ~Huanren Manchu Autonomous County', 'Usually identified with Wunü Mountain City', '一般比定为五女山城', country='CHN')
term('place.hanseong_baekje', 'Hanseong (Baekje)', '汉城（百济）', 'Songpa District, Seoul', '首尔松坡区', 'Mongchontoseong || ~Songpa District',
     'Baekje\'s capital 371–475 (the Pungnap and Mongchon earthworks); not Joseon\'s Hanseong', '百济371—475年之都（风纳土城与梦村土城）；非朝鲜王朝之汉城')
term('place.ungjin', 'Ungjin', '熊津', 'Gongju', '公州', 'Gongsanseong || ~Gongju')
term('place.sabi', 'Sabi', '泗沘', 'Buyeo County', '扶余郡', 'Sabi (Korea) || ~Buyeo County')
term('place.juryu', 'Juryu', '周留城', 'Buan County', '扶安郡', '~Buan County', 'Location disputed (Buan, or Hansan in Seocheon)', '地望有争议（扶安或舒川韩山）')
term('place.goryeong', 'Goryeong', '高灵', 'Goryeong County', '高灵郡', '~Goryeong County', 'Seat of Daegaya', '大伽倻都城')
d.set_term('places', 'place.wiryeswong', en='Wiryeseong', source='enwiki', reason='spelling (the ID is kept)')
for pid_, req in [('place.wanggeom_seong', 'Wanggeom-seong || ~Pyongyang'), ('place.gungnae', 'Gungnae City || ~Ji\'an, Jilin'), ('place.pyongyang', '~Pyongyang'),
                  ('place.seorabeol', 'zh:月城 (庆州) || ~Gyeongju'), ('place.wiryeswong', 'Pungnaptoseong || ~Songpa District'), ('place.gimhae', '~Gimhae')]:
    d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, sp='', ep='', cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert,
                    is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert=''):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source='enwiki;britannica')
def redate(pid, attr, val, role, s, e, src='enwiki', **kw):
    r = d._attr_row(pid, attr, val, role, '')
    ch = [f'{k} {r[k] or "∅"} -> {v}' for k, v in [('start', str(s)), ('end', str(e)), ('source', src)] + [(k, str(v)) for k, v in kw.items()] if r[k] != v]
    r.update({'start': str(s), 'end': str(e), 'source': src, **{k: str(v) for k, v in kw.items()}})
    d._touch('polity_attributes')
    d._note('set_attribute', pid, f'{d.label(pid)}: {attr} {val} {role}: ' + '; '.join(ch) + ' (dated in the batch)', src)
FEUD = ('Kings ruling with the hereditary chiefs of the constituent bu, who kept their own officials', '国王与各部世袭首领共治，各部自置官属')
for pid in ALL:
    drop_symbolic(pid)
# Wiman Chosŏn
cap(WC, 'place.wanggeom_seong', -194, -108, primary='true', cert='disputed', nen='Generally placed at Pyongyang; some historians place it in Liaodong', nzh='一般比定于平壤；亦有学者主张在辽东')
gov(WC, 'gov.mon.absolute', -194, -108, 'true', 'A king with ministers (相) and generals; regional lords such as the Ye of Nan Lü submitted to him', '国王设相与将军；南闾等濊君臣属')
d.delete_attribute(WC, 'ethnic_group', 'eth.yemaek', 'ruling', '', reason='the ruling house came from Yan (Shiji ch. 115); the population was Yemaek (re-added as majority)', source='enwiki')
d.add_attribute(WC, 'ethnic_group', 'eth.yemaek', 'majority', start=-194, end=-108, certainty='probable', source='enwiki',
                note_en='The population of Gojoseon; no share is recorded', note_zh='古朝鲜之民；无比例记载')
d.add_attribute(WC, 'ethnic_group', 'eth.huaxia', 'ruling', start=-194, end=-108, is_primary='true', certainty='disputed', source='enwiki',
                note_en='Wiman and his followers were refugees from Yan (Shiji ch. 115); some Korean historians argue he was of Joseon origin', note_zh='卫满及其部众为燕地流亡者（《史记》卷一百一十五）；亦有韩国学者主张其为朝鲜人')
# Goguryeo
cap(GG, 'place.jolbon', -37, 3, nen='First capital in tradition (Samguk sagi)', nzh='传统所载之初都（《三国史记》）', src='enwiki;samguksagi_ws')
cap(GG, 'place.gungnae', 3, 427, primary='true', nen='Gungnae and the nearby mountain fortress of Hwando, the wartime seat (209–342); 425 years (Samguk sagi)', nzh='国内城及附近山城丸都（209—342年战时所居）；历四百二十五年（《三国史记》）', src='enwiki;samguksagi_ws')
cap(GG, 'place.pyongyang', 427, 668, nen='Moved by Jangsu (427); the walled Jangan-seong from 586 (Samguk sagi)', nzh='长寿王迁都（427年）；586年起居长安城（《三国史记》）', src='enwiki;samguksagi_ws')
gov(GG, 'gov.mon.feudal', -37, 371, 'true', *FEUD)
gov(GG, 'gov.mon.absolute', 371, 642, nen='Centralised by Sosurim\'s code of laws (373); the bu became administrative districts', nzh='小兽林王颁律令（373年）后集权；各部转为行政区')
gov(GG, 'gov.mon.dual', 642, 668, nen='Yeon Gaesomun and his sons ruled as Dae Mangniji in the name of King Bojang (dual rule)', nzh='渊盖苏文及其子以大莫离支之位假宝藏王之名执政（二元统治）')
redate(GG, 'religion', 'rel.mahayana_buddhism', 'official', 372, 668, src='enwiki;britannica', note_en='Adopted 372 (monk Sundo from Former Qin)', note_zh='372年受容（前秦僧顺道）')
d.add_attribute(GG, 'religion', 'rel.korean_shamanism', 'official', start=-37, end=372, source='enwiki', note_en='State rites to Heaven (Dongmaeng) and the founder', note_zh='祭天（东盟）与祭始祖之国家祭祀')
d.add_attribute(GG, 'language', 'lang.literary_chinese', 'official', start=372, end=668, source='enwiki', note_en='Written administration; the Taehak (372) and the stele of 414', note_zh='书面行政；太学（372年）与414年碑')
# Baekje
BJW = 371
cap(BJ, 'place.wiryeswong', BJ0, BJW, src='enwiki;samguksagi_ws')
cap(BJ, 'place.hanseong_baekje', BJW, 475, src='enwiki;samguksagi_ws', nen='Geunchogo moved the court to Hanseong after taking Pyongyang (371, Samguk sagi)', nzh='近肖古王取平壤后移都汉城（371年，《三国史记》）')
cap(BJ, 'place.ungjin', 475, 538, src='enwiki;samguksagi_ws')
cap(BJ, 'place.sabi', 538, 660, src='enwiki;samguksagi_ws')
if SW['D2'] == 'a':
    cap(BJ, 'place.juryu', 660, 663, cert='disputed', nen='Headquarters of the restoration', nzh='复国运动之根据地')
caps = [(BJW - BJ0, 'place.wiryeswong'), (475 - BJW, 'place.hanseong_baekje'), (122, 'place.sabi')]
prim = max(caps)[1]
for r in d.attributes(BJ, 'capital'):
    if r['value_id'] == prim:
        r['is_primary'] = 'true'
gov(BJ, 'gov.mon.feudal', BJ0, 346, 'true' if 346 - BJ0 > BJ1 - 346 else 'false', *FEUD)
gov(BJ, 'gov.mon.absolute', 346, BJ1, 'false' if 346 - BJ0 > BJ1 - 346 else 'true', 'Kings ruling through six ministers and sixteen grades, with five provinces (bang) under the Sabi court',
    '国王以六佐平、十六官品治国，泗沘时期置五方')
redate(BJ, 'religion', 'rel.mahayana_buddhism', 'official', 384, BJ1, src='enwiki;britannica', note_en='Adopted 384 (the monk Marananta from Eastern Jin)', note_zh='384年受容（东晋僧摩罗难陀）')
d.add_attribute(BJ, 'religion', 'rel.korean_shamanism', 'official', start=BJ0, end=384, source='enwiki')
d.add_attribute(BJ, 'language', 'lang.literary_chinese', 'official', start=346, end=BJ1, source='enwiki', note_en='Written administration; the history Seogi (375)', note_zh='书面行政；史书《书记》（375年）')
d.add_term('ethnic_groups', id='eth.samhan', en='Samhan', zh='三韩', parent='eth.koreanic_peoples', level='people', source='enwiki',
           note_en='The Han peoples of southern Korea (Mahan, Jinhan, Byeonhan)', note_zh='朝鲜半岛南部之韩人（马韩、辰韩、弁韩）')
d.request_wikidata('ethnic_groups', 'eth.samhan', 'Samhan')
d.add_attribute(BJ, 'ethnic_group', 'eth.samhan', 'majority', start=BJ0, end=BJ1, certainty='probable', source='enwiki',
                note_en='Mahan people under a royal house that claimed descent from Buyeo', note_zh='马韩之民，王室自称出于夫余')
# Silla
cap(SL, 'place.seorabeol', SL0, 935, primary='true', nen='Geumseong and the Wolseong palace (Gyeongju) throughout', nzh='始终都金城（庆州月城）')
gov(SL, 'gov.mon.feudal', SL0, 503, 'true' if 503 - SL0 > 935 - 503 else 'false', 'Kings ruling with the six bu of Saro and the Hwabaek council of nobles', '国王与斯卢六部及和白会议共治')
gov(SL, 'gov.mon.absolute', 503, 935, 'false' if 503 - SL0 > 935 - 503 else 'true', 'From Jijeung and Beopheung: royal title, provinces under governors, a code of laws (520) and the bone-rank order',
    '智证王、法兴王以后：称王，设州置军主，颁律令（520年），骨品制')
redate(SL, 'religion', 'rel.mahayana_buddhism', 'official', 528, 935, src='enwiki;britannica', note_en='Recognised by Beopheung after the martyrdom of Ichadon (528)', note_zh='异次顿殉教后法兴王公认佛教（528年）')
d.add_attribute(SL, 'religion', 'rel.korean_shamanism', 'official', start=SL0, end=528, source='enwiki')
d.add_attribute(SL, 'language', 'lang.literary_chinese', 'official', start=503, end=935, source='enwiki', note_en='Written administration; idu and hyangchal for Korean', note_zh='书面行政；吏读与乡札记录朝鲜语')
d.set_attribute(SL, 'ethnic_group', 'eth.yemaek', 'ruling', '', value_id='eth.samhan', source='enwiki', reason='Silla grew out of the Jinhan statelets (Samhan), not the Yemaek of the north')
# Gaya
if GY42:
    cap(GY, 'place.gimhae', GY0, 400, primary='true', nen='Geumgwan Gaya, the leading state', nzh='主导之金官伽倻')
    cap(GY, 'place.goryeong', 400, 562, nen='Daegaya, the leading state from the 5th century', nzh='5世纪起主导之大伽倻')
else:
    cap(GY, 'place.gimhae', GY0, 400, nen='Geumgwan Gaya, the leading state', nzh='主导之金官伽倻')
    cap(GY, 'place.goryeong', 400, 562, primary='true', nen='Daegaya, the leading state from the 5th century', nzh='5世纪起主导之大伽倻')
gov(GY, 'gov.mon.feudal', GY0, 562, 'true', 'A league of hereditary kings under the leading king of Geumgwan Gaya, then of Daegaya', '世袭诸王之联盟，先后以金官伽倻、大伽倻之王为盟主')
d.add_attribute(GY, 'ethnic_group', 'eth.samhan', 'ruling', start=GY0, end=562, is_primary='true', source='enwiki', note_en='Byeonhan people', note_zh='弁韩之民')
for pid in (GG, BJ, SL):  # §7.5: the primary religion is the official value covering most years
    rows = [r for r in d.attributes(pid, 'religion') if r['role'] == 'official']
    best = max(rows, key=lambda r: int(r['end']) - int(r['start']))
    for r in rows:
        want = 'true' if r is best else 'false'
        if r['is_primary'] != want:
            r['is_primary'] = want; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{d.label(pid)}: religion {r['value_id']}: is_primary -> {want} (§7.5, most years)", 'enwiki')
for pid in ALL:          # routine status rows checked against the enwiki infoboxes (§10 S2)
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and r['source'] in ('',):
            r['source'] = 'enwiki'; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> enwiki (checked)", 'enwiki')
# present-day codes (§8 v1.30): Goguryeo's core at Gungnae (Ji'an) for most years; KOR ≥ 10% of its area for 163 years (A4 sheet)
d.set_polity(GG, present_day_codes='CHN;PRK;KOR', source='enwiki;cliopatria')
d.set_polity(SL, present_day_codes='KOR;PRK', source='enwiki;cliopatria')
for pid in (WC, BJ, GY):
    d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
d.add_relation(WC, WHAN, 'vassal_of', start=-191, end=-109, source='enwiki',
               note_en='Outer vassal by agreement with the governor of Liaodong (191 or 192 BCE): own king, army and lands (I1 not breached); Ugeo stopped the tribute',
               note_zh='与辽东太守约为外臣（前191或前192年）：自有君主、军队与土地（未违I1）；右渠时不复朝贡')
d.add_relation(SL, GG, 'vassal_of', start=400, end=450, certainty='probable', source='enwiki',
               note_en='After Gwanggaeto\'s relief (400) Silla sent hostages and tribute and a Goguryeo garrison stayed (Gwanggaeto and Jungwon steles); own kings and administration (I1 not breached); ended with the killing of a Goguryeo commander (c. 450)',
               note_zh='广开土王救援（400年）后新罗纳质朝贡，高句丽驻军其地（广开土王碑、中原高句丽碑）；自有君主与行政（未违I1）；约450年新罗杀高句丽将领后终止')
d.add_relation(SL, GOR, 'merged_into', start=935, source='enwiki', note_en='King Gyeongsun surrendered the kingdom to Wang Geon (935)', note_zh='935年敬顺王以国降王建')
if SW['D3'] == 'a':
    d.add_exclusion(name_en='Goguryeo (An Seung) and Bodeok', name_zh='高句丽（安胜）与报德国', start=670, end=683, region_id='reg.east_asia', outcome='i2_t3',
                    related_polity_id=GG,
                    reason_en='After Geom Mojam enthroned An Seung, a member of the royal house, at Hanseong (Chaeryong) in 670, Silla recognised him as King of '
                              'Goguryeo, settled him at Geumma-jeo (Iksan) and made him King of Bodeok (674), then abolished the kingdom (683): a state created and '
                              'held by Silla as its patron (I2 T3); Geom Mojam\'s resistance in the Taedong basin was crushed by 673 (S92)',
                    reason_zh='670年剑牟岑于汉城（载宁）奉高句丽王族安胜为王后，新罗册封其为高句丽王，安置于金马渚（益山），674年改封报德王，683年废其国：'
                              '由新罗扶植并控制之国家（I2 T3）；剑牟岑在大同江流域之抵抗至673年平定（S92）', source='enwiki')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    ay = ph['start'] if ay == '' else ay
    py = ay if py == '' else py
    asrc = asrc or 'cliopatria;enwiki'
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
CL = 'Cliopatria (gis)'
M(PH[WC][0], 81.3, -110, 'gis', 'cliopatria', 'probable', 0.63, -108, 'derived', 'hanshu28;enwiki', 'disputed',
  f'{CL}: "Gojoseon" snapshots 197–92 BCE (81.2–81.3 thousand km²; legacy 110). Population: the Hanshu census of 2 CE for Lelang (406,748) and Xuantu (221,845), '
  'the commanderies on its former lands (as reported in enwiki), used as a proxy for 108 BCE; 280,000 Ye left with Nan Lü in 128 BCE.',
  'Cliopatria（gis）：“古朝鲜”前197—前92年快照（8.12—8.13万平方公里；旧值11万）。人口：《汉书》公元2年乐浪（406,748人）、玄菟（221,845人）二郡户口，均设于其故地（据英文维基），用作前108年之近似值；前128年濊君南闾率二十八万口附汉。')
SGZ_EN = 'the Weilüe (3rd century, quoted in the Taiping yulan ch. 783) counts 30,000 households, about 0.15 M at five a household'
SGZ_ZH = '《魏略》（三世纪，《太平御览》卷七百八十三引）记高句丽户三万，以每户五口计约15万'
GGM = [(156.7, 23, 0.15, 'estimate', 'taipingyulan783_ws;enwiki', f'{CL}: peak in its 23–42 CE snapshot. Population: {SGZ_EN}.', f'Cliopatria（gis）：23—42年快照为期内最大。人口：{SGZ_ZH}。'),
       (126.7, 154, 0.15, 'estimate', 'taipingyulan783_ws;enwiki', f'{CL}: 154–237 CE snapshot. Population: {SGZ_EN}.', f'Cliopatria（gis）：154—237年快照。人口：{SGZ_ZH}。'),
       (133.7, 306, 0.15, 'derived', 'taipingyulan783_ws;enwiki', f'{CL}: 306–312 CE snapshot. Population: {SGZ_EN}.', f'Cliopatria（gis）：306—312年快照。人口：{SGZ_ZH}。'),
       (184.9, 313, 1.0, 'estimate', 'hanshu28;enwiki', f'{CL}: 313–382 CE snapshot. Population estimate: Goguryeo\'s own people with Lelang and Daifang (Lelang had 406,748 people in 2 CE, Hanshu).',
        'Cliopatria（gis）：313—382年快照。人口估计：高句丽本部加乐浪、带方（乐浪公元2年406,748人，《汉书》）。'),
       (185.0, 387, 1.0, 'estimate', 'enwiki', f'{CL}: 383–391 CE snapshots. Population estimate as the phase before.', 'Cliopatria（gis）：383—391年快照。人口估计同前期。'),
       (382.2, 410, 2.5, 'estimate', 'enwiki', f'{CL}: 410–425 CE snapshot after Gwanggaeto\'s conquests. Population estimate: between the 4th-century level and the 3.5 M of the 7th century.',
        'Cliopatria（gis）：广开土王征服后410—425年快照。人口估计：介于4世纪水平与7世纪350万之间。'),
       (408.9, 480, 3.5, 'estimate', 'enwiki', f'{CL}: 480–554 CE snapshots, its widest extent (legacy 600). Population: the 7th-century 697,000 households (3.5 M; Jiu Tangshu, as reported in enwiki) applied to the peak.',
        'Cliopatria（gis）：480—554年快照，疆域最广（旧值60万）。人口：以7世纪697,000户（350万；《旧唐书》，据英文维基）用于盛期。'),
       (408.9, 545, 3.5, 'estimate', 'enwiki', f'{CL}: its 523–554 CE snapshot, before the loss of the Han basin (551); 360.6 thousand km² after. Population as the 7th-century count.',
        'Cliopatria（gis）：523—554年快照，失汉江流域（551年）前；其后36.06万平方公里。人口依7世纪户口。'),
       (360.6, 642, 3.5, 'published', 'enwiki', f'{CL}: 634–673 CE snapshot. Population: 697,000 households at the fall (Jiu Tangshu, as reported in enwiki), 3.5 M at five a household.',
        'Cliopatria（gis）：634—673年快照。人口：亡国时697,000户（《旧唐书》，据英文维基），以每户五口计350万。')]
for sid, (a, ay, p, pm, psrc, nen, nzh) in zip(PH[GG], GGM):
    M(sid, a, ay, 'gis', 'cliopatria', 'probable', p, '', pm, psrc, 'disputed', nen, nzh)
MH_EN = 'Mahan\'s 54 statelets had over 100,000 households in the mid-3rd century, a large one over 10,000 (Sanguozhi ch. 30, as commonly cited; not read)'
MH_ZH = '马韩54国三世纪中叶总十余万户，大国万余家（《三国志》卷三十，通行引述，未读原文）'
BJM = ([(10, -18, 'estimate', '', 0.05, 'estimate', f'Area estimate: the Wiryeseong statelet in the lower Han basin. Population: {MH_EN}.',
         f'面积估计：汉江下游慰礼城一带之小国。人口：{MH_ZH}。')] if not I6 else []) + [
    (20, 260, 'estimate', '', 0.3, 'estimate', f'Area estimate: the lower Han basin (Seoul and Gyeonggi), a part of Cliopatria\'s "Mahan" polygon (49.7 thousand km²). Population: {MH_EN}.',
     f'面积估计：汉江下游（首尔、京畿），为Cliopatria“马韩”多边形（4.97万平方公里）之一部分。人口：{MH_ZH}。'),
    (49.7, 347, 'gis', 'cliopatria', 1.0, 'estimate', f'{CL}: 347–391 snapshot (its Mahan polygon carried over). Population estimate: between Mahan\'s 3rd-century count and the 7th-century figure.',
     'Cliopatria（gis）：347—391年快照（沿用其马韩多边形）。人口估计：介于三世纪马韩户口与7世纪数字之间。'),
    (49.7, 384, 'gis', 'cliopatria', 1.5, 'estimate', f'{CL}: 347–391 snapshot (47.9 in 392–394, 43.3 in 395–475). Population estimate.',
     'Cliopatria（gis）：347—391年快照（392—394年4.79万，395—475年4.33万）。人口估计。'),
    (34.8, 476, 'gis', 'cliopatria', 2.0, 'estimate', f'{CL}: 476–566 snapshot. Population estimate.', 'Cliopatria（gis）：476—566年快照。人口估计。'),
    (34.8, 538, 'gis', 'cliopatria', 3.8, 'published', f'{CL}: 476–566 snapshot (34.6 thousand km² in 567–660). Population: 760,000 households at the fall (Samguk sagi geography; '
     'Jiu Tangshu), 3.8 M at five a household as in enwiki; about 110 a km², implausibly dense, hence disputed.',
     'Cliopatria（gis）：476—566年快照（567—660年3.46万平方公里）。人口：亡国时七十六万户（《三国史记·地理志》；《旧唐书》），依英文维基以每户五口计380万；每平方公里约110人，过密，故有争议。')] + (
    [(15, 661, 'estimate', '', 0.5, 'estimate', 'Area estimate: Juryu and the western provinces at the height of the restoration (661). Population estimate.',
      '面积估计：复国运动盛时（661年）之周留城及西部诸城。人口估计。')] if SW['D2'] == 'a' else [])
for sid, (a, ay, am, asrc, p, pm, nen, nzh) in zip(PH[BJ], BJM):
    psrc = 'samguksagi_ws;enwiki' if pm == 'published' else 'enwiki'
    M(sid, a, ay, am, asrc, 'probable' if am == 'gis' else 'disputed', p, '', pm, psrc, 'disputed', nen, nzh)
SLI_EN = 'enwiki\'s Silla infobox gives 250,000 (200 CE), 1.0 M (660) and 4.5 M (676)'
SLI_ZH = '英文维基新罗信息框：25万（200年）、100万（660年）、450万（676年）'
SLM = ([(10, '', 'estimate', '', 0.25, 'estimate', f'Area estimate: Saro and the statelets it absorbed, inside Cliopatria\'s "Jinhan" polygon (23.5 thousand km²). Population: {SLI_EN}.',
         f'面积估计：斯卢及其兼并之小国，在Cliopatria“辰韩”多边形（2.35万平方公里）以内。人口：{SLI_ZH}。')] * 6 if not I6 else []) + [
    (23.5, 378, 'gis', 'cliopatria', 0.5, 'estimate', f'{CL}: 378–533 snapshot (its Jinhan polygon carried over). Population estimate: {SLI_EN}.', f'Cliopatria（gis）：378—533年快照（沿用其辰韩多边形）。人口估计：{SLI_ZH}。'),
    (26.6, 534, 'gis', 'cliopatria', 0.6, 'estimate', f'{CL}: 534–554 snapshot. Population estimate: {SLI_EN}.', f'Cliopatria（gis）：534—554年快照。人口估计：{SLI_ZH}。'),
    (86.6, 567, 'gis', 'cliopatria', 0.8, 'estimate', f'{CL}: 567–660 snapshot (75.5 in 555–566). Population estimate: {SLI_EN}.', f'Cliopatria（gis）：567—660年快照（555—566年7.55万）。人口估计：{SLI_ZH}。'),
    (86.6, 600, 'gis', 'cliopatria', 1.0, 'published', f'{CL}: 567–660 snapshot. Population: {SLI_EN}.', f'Cliopatria（gis）：567—660年快照。人口：{SLI_ZH}。'),
    (86.6, 666, 'gis', 'cliopatria', 1.0, 'published', f'{CL}: 666–673 snapshot (Baekje\'s lands were still under Tang). Population: {SLI_EN}.', f'Cliopatria（gis）：666—673年快照（百济故地尚在唐手）。人口：{SLI_ZH}。'),
    (149.9, 682, 'gis', 'cliopatria', 6.0, 'published', f'{CL}: "Unified Silla" 682–891 snapshot. Population: 6,000,000 in the 8th century (enwiki, Unified Silla); {SLI_EN}.',
     f'Cliopatria（gis）：“统一新罗”682—891年快照。人口：8世纪600万（英文维基统一新罗条）；{SLI_ZH}。'),
    (149.9, 780, 'gis', 'cliopatria', 6.0, 'estimate', f'{CL}: 682–891 snapshot. Population: the 8th-century figure carried over (no later count).', 'Cliopatria（gis）：682—891年快照。人口：沿用8世纪数字（无后来户口）。'),
    (125.1, 892, 'gis', 'cliopatria', 5.0, 'derived', f'{CL}: 892–910 snapshot. Population derived: 6.0 M × 125.1/149.9.', 'Cliopatria（gis）：892—910年快照。人口推算：600万×125.1/149.9。'),
    (38.4, 912, 'gis', 'cliopatria', 1.5, 'derived', f'{CL}: 911–935 snapshots. Population derived: 6.0 M × 38.4/149.9.', 'Cliopatria（gis）：911—935年快照。人口推算：600万×38.4/149.9。'),
    (38.4, 927, 'gis', 'cliopatria', 1.5, 'derived', f'{CL}: 926–935 snapshot. Population derived as the phase before.', 'Cliopatria（gis）：926—935年快照。人口推算同前期。')]
for sid, (a, ay, am, asrc, p, pm, nen, nzh) in zip(PH[SL], SLM):
    M(sid, a, ay, am, asrc, 'probable' if am == 'gis' else 'disputed', p, '', pm, 'enwiki', 'disputed', nen, nzh)
BH_EN = 'Byeonhan and Jinhan together counted 40,000–50,000 households in the mid-3rd century (Sanguozhi ch. 30, as commonly cited; not read)'
BH_ZH = '弁辰与辰韩三世纪中叶合计四五万户（《三国志》卷三十，通行引述，未读原文）'
GYM = [(13.6, 300 if not GY42 else 42, 0.2, f'{CL}: Cliopatria maps the Gaya lands as "Byeonhan confederacy" (91 BCE–566 CE); 13.6 thousand km² to 533. Population estimate: {BH_EN}.',
        f'Cliopatria（gis）：Cliopatria将伽倻之地绘为“弁韩联盟”（前91—公元566年）；533年以前1.36万平方公里。人口估计：{BH_ZH}。'),
       (13.6, 450, 0.3, f'{CL}: "Byeonhan confederacy" snapshot to 533. Population estimate.', 'Cliopatria（gis）：“弁韩联盟”533年以前快照。人口估计。'),
       (10.5, 534, 0.2, f'{CL}: "Byeonhan confederacy" 534–566 snapshot, after Geumgwan Gaya. Population estimate.', 'Cliopatria（gis）：“弁韩联盟”534—566年快照，金官伽倻亡后。人口估计。')]
for sid, (a, ay, p, nen, nzh) in zip(PH[GY], GYM):
    M(sid, a, ay, 'gis', 'cliopatria', 'disputed', p, '', 'estimate', 'enwiki', 'disputed', nen, nzh)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
ev('Wiman\'s seizure of Gojoseon', '卫满夺朝鲜', 'evt.coup', -194, -194, [(WC, 'party', 'start')],
   'Wiman, a refugee commander from Yan set to guard the frontier, drove out King Jun of Gojoseon and took the throne at Wanggeom-seong.', '燕亡人卫满受命守边，逐古朝鲜王准，据王险城称王。')
ev('Canghai Commandery', '设苍海郡', 'evt.revolt', -128, -126, [(WC, 'affected'), (WHAN, 'party')],
   'Nan Lü, a Ye lord subject to Wiman Chosŏn, went over to Han with 280,000 people; Han set up the Canghai commandery and abandoned it in 126 BCE.', '臣属卫满朝鲜之濊君南闾率二十八万口降汉；汉置苍海郡，前126年罢。')
ev('Han–Gojoseon War', '汉灭朝鲜之战', 'evt.war', -109, -108, [(WC, 'party', 'end'), (WHAN, 'party')],
   'Emperor Wu\'s armies besieged Wanggeom-seong; Ugeo\'s ministers killed him and the city fell (108 BCE), and Han set up four commanderies.', '汉武帝发兵围王险城；右渠为其臣所杀，城破（前108年），汉置四郡。')
ev('Killing of the marquis of Goguryeo', '王莽诱杀高句丽侯驺', 'evt.assassination', 12, 12, [(GG, 'affected'), (XIN, 'party')],
   'Wang Mang\'s general Yan You lured and killed Zou, marquis of Goguryeo, after Goguryeo refused to fight the Xiongnu; Xin renamed the people "Lower Gouli".', '高句丽拒征匈奴，王莽将严尤诱杀高句丽侯驺，新朝更名为“下句丽”。')
ev('Goguryeo–Wei War', '毌丘俭征高句丽', 'evt.war', 244, 245, [(GG, 'party'), (CWEI, 'party')],
   'The Wei general Guanqiu Jian took and sacked Hwando; King Dongcheon fled to Okjeo.', '魏将毌丘俭攻破丸都；东川王逃至沃沮。')
ev('Conquest of Lelang', '高句丽灭乐浪', 'evt.annexation', 313, 314, [(GG, 'party', 'phase')],
   'Micheon took the Lelang commandery (313) and Daifang (314), ending four centuries of Chinese commanderies in Korea.', '美川王攻取乐浪郡（313年）与带方郡（314年），终结中原王朝在朝鲜半岛四百年之郡县。')
ev('Former Yan sack of Hwando', '前燕破丸都', 'evt.invasion', 342, 342, [(GG, 'affected'), (FYAN, 'party')],
   'Murong Huang\'s army took Hwando, dug up King Micheon\'s tomb and carried off the queen mother and 50,000 captives.', '慕容皝攻破丸都，掘美川王墓，掳王母及五万余口而还。')
ev('Battle of Pyongyang fortress', '平壤城之战', 'evt.battle', 371, 371, [(BJ, 'party'), (GG, 'party')],
   'Geunchogo\'s army attacked Pyongyang fortress and King Gogugwon of Goguryeo was killed by an arrow.', '近肖古王率军攻平壤城，高句丽故国原王中流矢而死。')
ev('Adoption of Buddhism in Goguryeo', '高句丽受容佛教', 'evt.conversion', 372, 372, [(GG, 'party')],
   'Former Qin sent the monk Sundo with images and scriptures; Sosurim founded the Taehak the same year.', '前秦遣僧顺道送佛像经文；小兽林王同年立太学。', src='enwiki;britannica')
ev('Gwanggaeto\'s southern campaign', '广开土王南征', 'evt.war', 400, 400, [(GG, 'party'), (SL, 'party'), (GY, 'party', 'phase')],
   'Gwanggaeto sent 50,000 troops to relieve Silla from Wa and Gaya and pursued them to Imna-Gara (stele of 414); Geumgwan Gaya\'s primacy ended.',
   '广开土王遣步骑五万救新罗，击退倭与伽倻，追至任那加罗（414年碑）；金官伽倻盟主地位自此终结。')
ev('Adoption of Buddhism in Baekje', '百济受容佛教', 'evt.conversion', 384, 384, [(BJ, 'party', 'phase')],
   'The Serindian monk Marananta arrived from Eastern Jin and King Chimnyu received him at court.', '胡僧摩罗难陀自东晋来，枕流王迎入宫中。', src='enwiki;britannica')
ev('Conquest of the Mahan remnant', '近肖古王征服马韩', 'evt.annexation', 369, 369, [(BJ, 'party')],
   'Geunchogo subdued the remaining Mahan statelets of the south-west, giving Baekje most of western Korea.', '近肖古王征服西南马韩余部，百济据有朝鲜半岛西部大半。')
ev('Silla–Baekje alliance', '罗济同盟', 'evt.treaty', 433, 433, [(BJ, 'party'), (SL, 'party')],
   'Biyu of Baekje and Nulji of Silla allied against Goguryeo; the alliance lasted until 553.', '百济毗有王与新罗讷祇王结盟抗高句丽，维持至553年。')
ev('Fall of Hanseong', '汉城陷落', 'evt.siege', 475, 475, [(GG, 'party'), (BJ, 'party', 'phase')],
   'Jangsu took Hanseong and killed King Gaero; Baekje moved its court south to Ungjin.', '长寿王攻陷汉城，杀盖卤王；百济南迁熊津。')
ev('Jijeung\'s reforms', '智证王改革', 'evt.reform', 503, 503, [(SL, 'party', 'phase')],
   'Jijeung took the Chinese royal title wang and fixed the state name Silla; provinces under governors followed (505).', '智证王始称王，定国号新罗；505年设州置军主。')
ev('Adoption of Buddhism in Silla', '新罗公认佛教', 'evt.conversion', 528, 528, [(SL, 'party')],
   'After the martyrdom of the courtier Ichadon, Beopheung recognised Buddhism.', '近臣异次顿殉教后，法兴王公认佛教。', src='enwiki;britannica')
ev('Annexation of Geumgwan Gaya', '新罗并金官伽倻', 'evt.annexation', 532, 532, [(SL, 'party'), (GY, 'party', 'phase')],
   'King Guhyeong of Geumgwan Gaya surrendered to Silla with his family and treasures.', '金官伽倻仇衡王率王族与国帑降新罗。', src='enwiki;britannica')
ev('Succession war of 545', '545年王位之争', 'evt.succession', 545, 546, [(GG, 'party', 'phase')],
   'Two aristocratic factions fought over the succession to King Anwon; over two thousand died (Nihon shoki) and Yangwon was enthroned.', '两派贵族争立安原王之嗣，死者二千余人（《日本书纪》），阳原王即位。')
ev('Loss of the Han River basin', '高句丽失汉江流域', 'evt.invasion', 551, 553, [(GG, 'affected'), (BJ, 'party'), (SL, 'party')],
   'Baekje and Silla took the Han River basin from Goguryeo (551); Silla seized Baekje\'s share in 553, ending their alliance.', '百济与新罗夺取高句丽之汉江流域（551年）；553年新罗夺百济所得，罗济同盟破裂。')
ev('Battle of Gwansan fortress', '管山城之战', 'evt.battle', 554, 554, [(BJ, 'party'), (SL, 'party'), (GY, 'party')],
   'King Seong attacked Silla\'s Gwansan fortress with Gaya and Wa troops and was killed; Baekje lost about 30,000 men.', '圣王率伽倻、倭兵攻新罗管山城，战死；百济折兵约三万。')
ev('Conquest of Daegaya', '新罗灭大伽倻', 'evt.invasion', 562, 562, [(SL, 'party'), (GY, 'party', 'end')],
   'Silla\'s general Isabu and the young Sadaham took Daegaya; the remaining Gaya states fell.', '新罗将异斯夫与少年斯多含攻灭大伽倻，余下伽倻诸国皆亡。', src='enwiki;britannica')
ev('Goguryeo–Sui War', '隋丽战争', 'evt.war', 598, 614, [(GG, 'party'), (SUI, 'party')],
   'Four Sui invasions failed; at the Salsu river (612) Eulji Mundeok destroyed the main Sui army.', '隋四征高句丽皆败；612年乙支文德于萨水大破隋军主力。')
ev('Yeon Gaesomun\'s coup', '渊盖苏文政变', 'evt.coup', 642, 642, [(GG, 'party', 'phase')],
   'Yeon Gaesomun killed King Yeongnyu and over a hundred ministers, enthroned Bojang and made himself Dae Mangniji.', '渊盖苏文杀荣留王及大臣百余人，立宝藏王，自为大莫离支。', src='enwiki;jiutangshu_ws')
ev('Silla–Tang alliance', '罗唐同盟', 'evt.treaty', 648, 648, [(SL, 'party'), (TANG, 'party')],
   'Kim Chunchu\'s mission to Emperor Taizong secured a military alliance against Baekje and Goguryeo.', '金春秋入唐见太宗，缔结共伐百济、高句丽之盟。')
ev('Goguryeo–Tang War', '唐丽战争', 'evt.war', 645, 668, [(GG, 'party'), (TANG, 'party'), (SL, 'party')],
   'Taizong\'s invasion failed at Ansi (645); later Tang and Silla campaigns wore Goguryeo down until Pyongyang fell.', '唐太宗亲征受挫于安市城（645年）；其后唐与新罗屡次进攻，至平壤陷落。')
FS = ev('Fall of Sabi', '泗沘陷落', 'evt.invasion', 660, 660, [(BJ, 'party', 'phase' if SW['D2'] == 'a' else 'end'), (SL, 'party'), (TANG, 'party')],
        'Gyebaek\'s army fell at Hwangsanbeol; Tang and Silla took Sabi and King Uija surrendered (18 July 660).', '阶伯军败于黄山伐；唐与新罗攻陷泗沘，义慈王出降（660年7月18日）。')
ev('Battle of Baekgang', '白江口之战', 'evt.battle', 663, 663, ([(BJ, 'party', 'end')] if SW['D2'] == 'a' else []) + [(TANG, 'party'), (SL, 'party'), (YAM, 'party')],
   'Tang and Silla fleets destroyed the Yamato and Baekje fleet at the mouth of the Baek river; Juryu surrendered and Buyeo Pung fled to Goguryeo.', '唐与新罗水军于白江口大破倭与百济水军；周留城降，扶余丰奔高句丽。')
ev('Fall of Pyongyang', '平壤陷落', 'evt.siege', 668, 668, [(GG, 'party', 'end'), (SL, 'party', 'phase'), (TANG, 'party')],
   'Tang and Silla took Pyongyang after Yeon Namsaeng\'s defection; King Bojang and Yeon Namgeon were captured.', '渊男生降唐后，唐与新罗攻陷平壤；宝藏王与渊男建被俘。')
ev('Silla–Tang War', '罗唐战争', 'evt.war', 670, 676, [(SL, 'party'), (TANG, 'party')],
   'Silla drove Tang from the peninsula south of the Taedong river, winning at Maesoseong (675) and Gibeolpo (676).', '新罗将唐军逐出大同江以南，胜于买肖城（675年）与伎伐浦（676年）。')
ev('Revolt of 780', '780年金志贞之乱', 'evt.revolt', 780, 780, [(SL, 'party', 'phase')],
   'In the revolt of Kim Ji-jeong King Hyegong was killed, and Kim Yangsang took the throne as Seondeok, ending Muyeol\'s line.', '金志贞之乱中惠恭王被杀，金良相即位为宣德王，武烈王一系断绝。')
ev('Revolt of Kim Heonchang', '金宪昌之乱', 'evt.revolt', 822, 822, [(SL, 'party')],
   'The governor Kim Heonchang proclaimed the state of Jangan at Ungjin; the revolt was crushed within weeks.', '都督金宪昌于熊川州建国号长安起兵；数旬而平。')
ev('Peasant risings of 889', '889年农民起义', 'evt.revolt', 889, 889, [(SL, 'party')],
   'Wonjong and Aeno rose in Sabeol province when the court pressed for taxes; risings spread across the kingdom.', '朝廷督征赋税，元宗、哀奴起于沙伐州；起义遍及全国。')
ev('Rising of Gyeon Hwon', '甄萱起兵', 'evt.independence', 892, 892, [(SL, 'affected', 'phase'), (LBJ, 'party')],
   'Gyeon Hwon, a Silla officer, rose in the south-west and founded Later Baekje.', '新罗将领甄萱起兵西南，建后百济。')
ev('Sack of Gyeongju', '甄萱破庆州', 'evt.invasion', 927, 927, [(SL, 'party', 'phase'), (LBJ, 'party')],
   'Gyeon Hwon took Gyeongju, forced King Gyeongae to kill himself and enthroned Gyeongsun.', '甄萱攻入庆州，逼景哀王自尽，立敬顺王。')
ev('Surrender of Silla to Goryeo', '新罗降高丽', 'evt.annexation', 935, 935, [(SL, 'party', 'end'), (GOR, 'party')],
   'King Gyeongsun surrendered the kingdom to Wang Geon of Goryeo.', '敬顺王以国降高丽王建。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
for pid, name, rel, qid, nen, nzh in [
        (WC, 'Gojoseon', 'same', 'Q28405', 'Snapshots 197–92 BCE (the Wiman state); Cliopatria gives it the Wikidata item of Joseon (1392–1897), a dataset error',
         '快照为前197—前92年（卫满朝鲜）；Cliopatria误用朝鲜王朝（1392—1897年）之维基数据条目'),
        (GG, 'Goguryeo', 'same', 'Q28370', 'Snapshots 36 BCE–681 CE; the 674–681 snapshot (148 km²) is the restoration movement', '快照为前36—公元681年；674—681年快照（148平方公里）为复国运动'),
        (BJ, 'Baekje', 'same', 'Q28428', 'Snapshots 347–660', '快照为347—660年'),
        (BJ, 'Mahan', 'part', 'Q421372', 'Cliopatria\'s Mahan league (91 BCE–346 CE) holds Baekje before 347', 'Cliopatria之马韩联盟（前91—公元346年）包含347年以前之百济'),
        (SL, 'Silla', 'same', 'Q28456', 'Snapshots 378–681', '快照为378—681年'),
        (SL, 'Unified Silla', 'part', 'Q715257', 'Snapshots 682–935, the later part of Silla', '快照为682—935年，新罗之后期'),
        (SL, 'Jinhan', 'part', 'Q701273', 'Cliopatria\'s Jinhan league (91 BCE–377 CE) holds Silla before 378', 'Cliopatria之辰韩联盟（前91—公元377年）包含378年以前之新罗'),
        (GY, 'Byeonhan', 'part', 'Q1378584', 'Cliopatria maps the Gaya lands as the "Byeonhan confederacy" to 566, with no separate Gaya entity', 'Cliopatria将伽倻之地绘为“弁韩联盟”至566年，无单独之伽倻实体')]:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02),
#     #4 Joseon (P00681-01), #6 Western Qin (P00188-02); S90a Military yardstick). Duration/Area/Population computed.
LE, LZ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZ + zh)
TRAD = dict(econ=C_LE('known only from the traditional record.', '仅见于传统记载。'), mil=C_LE('wars with neighbouring statelets in the traditional record.', '传统记载中与邻国交战。'),
            cult=C_LE(), tech=C_LE('iron-age farming and tools.', '铁器时代之农业与工具。'), gov=C_LE('a statelet among the Samhan.', '三韩诸国之一。'), soc=C_LE())
RAT = {}
RAT[WC] = [dict(econ=G('C', 'Controlled the trade between Han and the southern statelets, blocking Jin\'s envoys.', '控制汉与南方诸国之贸易，阻遏辰国使者。'),
                mil=G('B', 'Subdued Jinbeon and Imdun and held off Han\'s first assaults for a year (109–108 BCE).', '降服真番、临屯，抵御汉军一年（前109—前108年）。'),
                cult=C_LE(), tech=C_LE('iron-age weapons and tools.', '铁器时代之兵器与工具。'),
                gov=G('C', 'A king with ministers and generals over subject Ye lords.', '国王设相与将军，统辖臣服之濊君。'), soc=C_LE())]
RAT[GG] = [
    dict(econ=C_LE('mountain farming and hunting.', '山地农耕与狩猎。'), mil=C_LE('wars with Buyeo and the Han commanderies.', '与夫余及汉郡交战。'), cult=C_LE(),
         tech=C_LE('iron-age tools and walled hill sites.', '铁器与山城。'), gov=C_LE('five bu under a king.', '五部共奉一王。'), soc=C_LE()),
    dict(econ=G('C', 'Tribute from Okjeo and the Eastern Ye, which the Weilüe calls its subjects.', '《魏略》称沃沮、东濊皆属之，向其纳贡。'),
         mil=G('B', 'Taejo\'s repeated raids on Liaodong and Xuantu; the Han commanderies withdrew.', '太祖王屡侵辽东、玄菟；汉郡退缩。'),
         cult=C_LE(), tech=C_LE('the stone fortresses of the Hun river valley.', '浑江流域之石城。'),
         gov=G('C', 'Hereditary kingship over the five bu, each with its own officials.', '五部之上世袭王权，各部自置官属。'),
         soc=G('B', 'Gogukcheon\'s grain-loan law (194), lending seed grain in spring.', '故国川王行赈贷法（194年），春贷谷种。')),
    dict(econ=G('C', 'Hill farming and plunder from Liaodong.', '山地农耕与辽东之掳掠。'), mil=G('C', 'Raided Liaodong (242) but lost Hwando to Guanqiu Jian (244).', '侵辽东（242年），丸都为毌丘俭所破（244年）。'),
         cult=C_LE(), tech=G('C', 'Mountain fortresses such as Hwando.', '丸都等山城。'), gov=G('C', 'A succession war (197) split the royal house.', '王位之争（197年）分裂王室。'), soc=C_LE()),
    dict(econ=G('C', 'Gained the farmland of Lelang and Daifang.', '得乐浪、带方之农田。'),
         mil=G('B', 'Took Lelang and Daifang (313–314) but lost Hwando (342) and Gogugwon (371).', '取乐浪、带方（313—314年），然丸都被破（342年）、故国原王战死（371年）。'),
         cult=C_LE(), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'), gov=G('C', 'Aristocratic bu still held power.', '贵族诸部仍握实权。'), soc=C_LE()),
    dict(econ=G('C', 'An ordinary agrarian economy.', '一般农业经济。'), mil=G('C', 'Lost Liaodong back to Later Yan (385).', '辽东复为后燕所夺（385年）。'),
         cult=G('B', 'Buddhism adopted and the Taehak founded (372), Korea\'s first state academy.', '受容佛教、立太学（372年），朝鲜半岛首所国学。'),
         tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'Sosurim\'s code of laws (373) centralised the state (Britannica: a full-fledged aristocratic state).', '小兽林王颁律令（373年）集权（大英百科：成熟之贵族国家）。'), soc=C_LE()),
    dict(econ=G('B', 'Tribute from Baekje, Silla and Buyeo; the iron of Liaodong.', '百济、新罗、夫余之贡纳；辽东之铁。'),
         mil=G('A', 'Gwanggaeto subdued Baekje (396), routed Wa and Gaya (400) and took Liaodong.', '广开土王降百济（396年），破倭与伽倻（400年），取辽东。'),
         cult=G('B', 'The Gwanggaeto stele (414) and the Ji\'an tomb murals.', '广开土王碑（414年）与集安壁画墓。'),
         tech=G('B', 'Armoured cavalry and stone mountain fortresses.', '重装骑兵与石筑山城。'),
         gov=G('B', 'Guardian households for the royal tombs and a Taewang order recorded on the stele.', '碑载守墓烟户制度与太王之制。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('B', 'The Taedong plain and trade with both Northern Wei and the southern courts.', '大同江平原农业，与北魏及南朝通商。'),
         mil=G('A', 'Jangsu took Hanseong (475) and held the Han basin for 76 years.', '长寿王攻陷汉城（475年），据汉江流域七十六年。'),
         cult=G('B', 'Tomb murals, Buddhist temples and the Chungju stele.', '壁画墓、佛寺与中原高句丽碑。'), tech=G('B', 'Mountain-fortress networks and armoured cavalry.', '山城体系与重装骑兵。'),
         gov=G('B', 'Pyongyang court with provinces under appointed governors (yoksal).', '平壤朝廷，地方设褥萨。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('C', 'Drained by the Sui wars and the loss of the Han basin.', '隋战与失汉江流域致国力损耗。'),
         mil=G('A', 'Defeated four Sui invasions; Eulji Mundeok destroyed the army at Salsu (612).', '四败隋军；乙支文德萨水大捷（612年）。'),
         cult=G('B', 'Damjing\'s painting and the monk Hyeja carried its culture to Japan.', '昙征之画与僧慧慈将其文化传入日本。'), tech=G('B', 'Fortress defence that withstood siege engines.', '能抗攻城器械之城防。'),
         gov=G('C', 'Aristocratic factions fought over the throne (545).', '贵族派系争夺王位（545年）。'), soc=G('C', 'War levies on a large scale.', '大规模战争征发。')),
    dict(econ=G('D', 'Years of war with Tang; famine and flight before the fall.', '与唐连年交战；亡国前饥荒流散。'),
         mil=G('B', 'Repelled Taizong at Ansi (645) but fell to Tang and Silla (668).', '安市城击退唐太宗（645年），终为唐与新罗所灭（668年）。'),
         cult=G('C', 'Daoism promoted at court; little new output.', '朝廷崇道教；新成就甚少。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'A military dictatorship whose sons\' feud (666) opened the gates to Tang.', '军事独裁，诸子内讧（666年）引唐入国。'), soc=G('D', 'War, famine and mass defection.', '战争、饥荒与大量叛降。'))]
RAT[BJ] = ([dict(TRAD)] if not I6 else []) + [
    dict(econ=C_LE('farming in the lower Han basin.', '汉江下游之农业。'), mil=C_LE('wars with Mahan neighbours and the Daifang commandery.', '与马韩邻国及带方郡交战。'),
         cult=C_LE(), tech=C_LE('iron-age tools and earthen walls.', '铁器与土城。'),
         gov=G('C', 'Goi\'s six ministers and sixteen grades (260; Samguk sagi date disputed).', '古尔王置六佐平、十六官品（260年，《三国史记》纪年有争议）。'), soc=C_LE()),
    dict(econ=G('B', 'Trade with Eastern Jin and Wa; the Seven-Branched Sword sent to Wa.', '与东晋、倭通商；赠倭七支刀。'),
         mil=G('B', 'Conquered the Mahan remnant (369) and killed Gogugwon at Pyongyang (371).', '征服马韩余部（369年），于平壤城杀故国原王（371年）。'),
         cult=G('B', 'Go Heung\'s history Seogi (375) and Chinese learning at court.', '高兴撰《书记》（375年），朝中兴汉学。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'A centralised kingdom ruling all of western Korea.', '集权王国，据有朝鲜半岛西部。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('B', 'Sea trade with the southern Chinese courts and Wa.', '与南朝及倭之海上贸易。'),
         mil=G('C', 'Forced to submit to Gwanggaeto (396); Hanseong lost to Jangsu (475).', '被迫臣服广开土王（396年）；汉城为长寿王所破（475年）。'),
         cult=G('B', 'Buddhism (384) and scholars such as Wani carried learning to Wa.', '受容佛教（384年），王仁等将学术传入倭。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('C', 'Noble clans contested the court.', '贵族门阀争权于朝。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('C', 'Recovery around Ungjin; trade with Liang.', '熊津一带之复苏；与梁通商。'), mil=G('C', 'Dongseong and Muryeong held off Goguryeo.', '东城王、武宁王抵御高句丽。'),
         cult=G('B', 'Muryeong\'s tomb, with its Liang-style brick vault and gold crowns.', '武宁王陵之梁式砖室与金冠饰。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('C', 'Twenty-two damno districts under royal kin (Muryeong).', '武宁王置二十二檐鲁，以王族镇守。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('B', 'Rich agriculture and sea trade; the Mireuksa temple complex.', '富庶农业与海上贸易；弥勒寺。'),
         mil=G('C', 'Seong killed at Gwansan (554); Daeya fortress taken from Silla (642).', '圣王战死管山城（554年）；夺新罗大耶城（642年）。'),
         cult=G('A', 'Brought Buddhism, writing and temple arts to Japan (538/552); the gilt-bronze incense burner.', '将佛教、文字与寺院艺术传入日本（538/552年）；金铜大香炉。'),
         tech=G('B', 'Temple builders, tile-makers and metalworkers sent to Asuka Japan.', '向飞鸟时代日本派遣寺工、瓦工与金工。'),
         gov=G('B', 'Twenty-two ministries and five provinces (bang) under the Sabi court.', '泗沘朝廷设二十二部司与五方。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。'))] + (
    [dict(econ=G('D', 'War in the remaining provinces.', '余部各地战乱。'), mil=G('C', 'Held out three years; lost at Baekgang (663).', '坚持三年；白江口战败（663年）。'),
          cult=C_LE(), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
          gov=G('D', 'Boksin killed Dochim and was killed by Buyeo Pung.', '福信杀道琛，又为扶余丰所杀。'), soc=G('D', 'War and occupation.', '战争与占领。'))]
    if SW['D2'] == 'a' else [])
RAT[SL] = ([dict(TRAD) for _ in range(6)] if not I6 else []) + [
    dict(econ=G('C', 'Gold and iron of the Gyeongju basin.', '庆州盆地之金与铁。'), mil=G('D', 'Needed Goguryeo\'s army against Wa and Gaya (400); a Goguryeo garrison stayed.', '赖高句丽军抗倭与伽倻（400年）；高句丽驻军其地。'),
         cult=G('B', 'Gold crowns and belts of the Maripgan royal tombs.', '麻立干王陵之金冠与金带。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('C', 'Maripgan kings with the six bu and the Hwabaek council.', '麻立干与六部及和白会议共治。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('B', 'Ox ploughing (502) and the capital market (509).', '牛耕（502年）与京都东市（509年）。'), mil=G('B', 'Took Usan (512) and annexed Geumgwan Gaya (532).', '取于山国（512年），并金官伽倻（532年）。'),
         cult=G('B', 'Buddhism recognised (528) and the first temples built.', '公认佛教（528年），始建佛寺。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'Code of laws (520), seventeen grades and an era name (536).', '颁律令（520年），定十七官等，建年号（536年）。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('B', 'The Han basin\'s farmland and a port on the Yellow Sea.', '汉江流域之农田与黄海港口。'),
         mil=G('A', 'Jinheung took the Han basin (553), beat Baekje at Gwansan (554) and conquered Daegaya (562).', '真兴王取汉江流域（553年），管山城败百济（554年），灭大伽倻（562年）。'),
         cult=G('B', 'Hwangnyongsa begun (553); Ureuk\'s gayageum music adopted.', '始建皇龙寺（553年）；采用于勒之伽倻琴乐。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'The Hwarang corps and a national history (545).', '组织花郎，修国史（545年）。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('C', 'Strained by wars on two fronts.', '两面作战之负担。'), mil=G('C', 'Lost forty fortresses including Daeya to Baekje (642).', '失大耶城等四十余城于百济（642年）。'),
         cult=G('B', 'Hwangnyongsa\'s nine-storey pagoda (645) and Bunhwangsa.', '皇龙寺九层塔（645年）与芬皇寺。'),
         tech=G('B', 'Cheomseongdae (c. 633–647), among the oldest surviving observatories.', '瞻星台（约633—647年），现存最古天文台之一。'),
         gov=G('B', 'Ministries for war, finance and rites; the Sangdaedeung office.', '设兵部、仓部、礼部；置上大等。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('C', 'Mobilised for war.', '为战争动员。'), mil=G('A', 'With Tang destroyed Baekje (660) and Goguryeo (668).', '与唐灭百济（660年）、高句丽（668年）。'),
         cult=G('C', 'Little new output in the war years.', '战争年间新成就甚少。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'Muyeol\'s Tang-style codes and court dress.', '武烈王仿唐律令与官服。'), soc=G('C', 'War levies on a large scale.', '大规模战争征发。')),
    dict(econ=G('B', 'Sea trade with Tang and Japan; Gyeongju one of East Asia\'s great cities.', '与唐、日本之海上贸易；庆州为东亚大城之一。'),
         mil=G('A', 'Expelled Tang from the peninsula (670–676: Maesoseong, Gibeolpo).', '逐唐出半岛（670—676年：买肖城、伎伐浦）。'),
         cult=G('A', 'Seokguram and Bulguksa, Wonhyo\'s and Uisang\'s Buddhist thought, hyangga poetry.', '石窟庵与佛国寺，元晓、义湘之佛学，乡歌。'),
         tech=G('A', 'The Mugujeonggwang Dharani, among the oldest woodblock prints, and the Divine Bell (771).', '《无垢净光大陀罗尼经》为最古雕版印刷品之一；圣德大王神钟（771年）。'),
         gov=G('B', 'Nine provinces, five secondary capitals and the National Academy (682).', '九州五小京与国学（682年）。'),
         soc=G('B', 'Village registers (minjeong munseo) and a long peace.', '村落帐籍（民政文书）与长期和平。')),
    dict(econ=G('B', 'Jang Bogo\'s Cheonghaejin dominated East Asian sea trade (828–841).', '张保皋清海镇称雄东亚海上贸易（828—841年）。'),
         mil=G('C', 'Fought its own rebels (822) and pirates.', '征讨叛乱（822年）与海盗。'),
         cult=G('B', 'The Nine Mountain schools of Seon; Choe Chiwon\'s writings.', '禅宗九山；崔致远之诗文。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'Twenty kings in 155 years, many killed in succession struggles.', '一百五十五年间二十王，多死于争位。'), soc=G('D', 'Famine and the peasant risings of 889.', '饥荒与889年农民起义。')),
    dict(econ=G('D', 'Lost the taxes of most provinces.', '失大部分州郡之赋税。'), mil=G('D', 'Lost most of the kingdom to Later Baekje and Taebong.', '国土大半为后百济与泰封所夺。'),
         cult=G('C', 'Choe Chiwon\'s later works; little else.', '崔致远晚年著述；余少。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'Royal authority confined to the capital region.', '王权仅及京畿。'), soc=G('D', 'Civil war across the provinces.', '各地内战。')),
    dict(econ=G('D', 'A rump around Gyeongju.', '仅余庆州一隅。'), mil=G('D', 'Could not defend itself against Later Baekje.', '无力抵御后百济。'),
         cult=C_LE('little new output.', '新成就甚少。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'Kings of the Pak house dependent on Goryeo\'s support.', '朴氏诸王依赖高丽支援。'), soc=G('D', 'War on its borders.', '边境战乱。')),
    dict(econ=G('D', 'Gyeongju sacked (927).', '庆州遭劫掠（927年）。'), mil=G('D', 'Gyeongju fell to Later Baekje (927).', '庆州为后百济攻破（927年）。'),
         cult=C_LE('little new output.', '新成就甚少。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'A king installed by Gyeon Hwon who surrendered to Goryeo (935).', '甄萱所立之王，终降高丽（935年）。'), soc=G('D', 'War and the sack of the capital.', '战争与京城被劫。'))]
RAT[GY] = [
    dict(econ=G('B', 'Iron exported to Lelang, Wa and its neighbours (Sanguozhi).', '向乐浪、倭及邻国输出铁（《三国志》）。'), mil=C_LE('wars with Silla in the traditional record.', '传统记载中与新罗交战。'),
         cult=C_LE(), tech=G('B', 'Iron production and iron armour.', '冶铁与铁甲。'), gov=G('C', 'A league of kings under Geumgwan Gaya.', '以金官伽倻为盟主之诸王联盟。'), soc=C_LE()),
    dict(econ=G('B', 'Iron and stoneware trade; Daegaya\'s envoy to Southern Qi (479).', '铁与陶器贸易；大伽倻遣使南齐（479年）。'), mil=G('C', 'Joined Baekje and Wa against Silla.', '联合百济与倭对抗新罗。'),
         cult=G('B', 'Gaya stoneware, a model for Japanese Sue ware.', '伽倻陶器为日本须惠器之范本。'), tech=G('B', 'Iron armour and high-fired stoneware.', '铁甲与高温陶器。'),
         gov=G('C', 'A loose league under Daegaya.', '以大伽倻为首之松散联盟。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。')),
    dict(econ=G('C', 'Lost the Gimhae ports to Silla.', '金海港口为新罗所夺。'), mil=G('D', 'Defeated with Baekje at Gwansan (554); conquered by Silla (562).', '随百济败于管山城（554年）；为新罗所灭（562年）。'),
         cult=G('B', 'The gayageum zither created under King Gasil and taken to Silla by Ureuk.', '嘉实王时创伽倻琴，于勒携至新罗。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'The league split between Baekje and Silla.', '联盟分裂于百济与新罗之间。'), soc=G('C', 'Ordinary for its time.', '当时一般水平。'))]
for pid, rows in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows), (pid, len(ids), len(rows))
    for sid, g in zip(ids, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki;britannica', rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
