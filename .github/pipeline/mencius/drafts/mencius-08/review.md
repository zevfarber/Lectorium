# mencius-08 (2A.5–9) — review

Reviewer pass, two passes over all 26 units, about.txt and the mencius-08 entries of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_011.txt, lines 219–310) and Zhao Qi (source/witness/KR1h0002_003.txt,
lines 236–340). Collation redone with difflib (Han characters only, commentary stripped): the only
non-graphic differences are 自生民以來 / Zhao 自有生民以來 (noted, unit 5), 取詩人 / Zhao 取諸人 (emended,
unit 22) and Zhao's 已 for 己 in 求諸已 and 舍已 (his print's confusion). No modern translation opened;
2A.6 and the rest checked against memory of the familiar English versions.

`python3 build_mencius.py mencius-08 --check`: every non-glossary gate passes. The only failures are the
41 missing glossary keys, which belong to the glosser working at the same time.

## Emendations — both verified, kept
- unit 17 正已…勝已 → 正己…勝己 (one span entry). **Neither witness prints 己 here**: Zhao Qi's text has
  正已, 勝已 too (and 求諸已, 舍已, where Kanripo's Zhu Xi has 己), so it cannot decide. Accepted on sense alone:
  正已而後發 has no object for 正 and 已 cannot stand there as 'already' or 'stop'; 勝已者 gives no sense;
  Zhu Xi's comment 為仁由己 turns on 己; the same line prints 求諸己 correctly. The note and the `why` now say
  plainly that the correction rests on sense alone and that neither witness prints 己. (From memory, not
  checked here: the Record of Rites, 射義, has the same saying with 己正而後發 … 不怨勝己者 — the owner may
  wish to add it if a copy is to hand.)
- unit 22 取詩人 → 取諸人: Zhao Qi reads 取諸人以為善 — verified. The `why` and the note said the clause
  repeats 取於人以為善 "two clauses earlier"/"two lines back"; it stands in unit 20, with unit 21 between —
  now "from Shun's praise (just) above".

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 8 | i | minor | "Let anyone today catch sight": the note says 今 "sets up a case" (a supposition), so "today" contradicts it — and echoes the familiar "even nowadays" | "Let anyone catch sight, all at once, …" |
| 9 | i | minor | "whoever lacks … is not human" ×4 follows the shape of a famous modern version | "to have no heart that … is not to be human" ×4 |
| 10 | l | style | first line "humaneness' beginning", the other three "the beginning of X" — the four Chinese lines are exactly parallel | "the beginning of humaneness" |
| 11 | i | minor | "People have these four beginnings just as they have arms and legs" follows a famous version's sentence shape | "These four beginnings are as much a part of people as their arms and legs." |
| 12 | i | minor | "keep the whole world within the four seas safe … not be enough even for the service of …" echoes a familiar "the whole realm within the Four Seas … not … even to serve his parents" | "keep safe everything the four seas enclose; … fall short of what it takes to serve his own father and mother" |
| 13 | i | minor | "the arrow-maker's one fear is that …" echoes a famous "the arrow-maker's only fear is lest …" | "all the arrow-maker worries about is that …" |
| 14 | i | major | Analects 4.1 not rendered "as it is there", as the note claims: analects-04 has "the humaneness of the people in it" | matched to analects-04 |
| 14 | i | minor | "When nothing stands in the way" (莫之禦) is a famous modern phrasing; "noblest rank in Heaven's gift" close to a familiar "most honourable dignity conferred by Heaven" | "highest title of honour that Heaven bestows … No one is holding you back; if you still are not humane, that is a failure of wisdom." |
| 14 | n | minor | Zhu Xi's 里有仁厚之俗者猶以為美 given as "is still counted fine": 猶 here is "even (a village)" | "even a village is counted fine for its humane and generous ways" |
| 14 | n | minor | 兼統四者 given as "takes in the other three" | "takes in all four" |
| 17 | n + emend why | major | the note did not say plainly that neither witness prints 己 (the drafter's flag asked for it); "set stop straight" was an odd gloss; "this time the other way round" ignored 2A.4 (mencius-07), which is the same direction | parenthesis rewritten: "Neither witness prints 己 in these two places: the correction rests on the sense, which allows only 己 'oneself' …"; `why` likewise, and 2A.4 added |
| 18 | i | trivial | "pointed out a fault in him" sits on a familiar wording | "Whenever anyone told Zilu of a fault in him, he was glad." |
| 22 | n + emend why | minor | "two lines back / two clauses earlier" — 取於人以為善 is in unit 20, with unit 21 between | "from Shun's praise above" |
| 23 | i | minor | "He carried his loathing of the bad so far that, if …" follows a famous version's "pushed his dislike … to the extent that" | "Such was his loathing of the bad, followed to its end, that if he imagined standing beside …" |
| 24 | i | minor | "kept company with such men quite at his ease" echoes a famous "quite happy to be in the company of such men" | "went about among them easy and content" |
| 24 | n | minor | "卑 'to think low', a verb made from the adjective, as 羞 is 'to be ashamed of'" — 羞 is not an adjective made a verb; the real parallel is the putative use with an object | "卑 'low' is used as a verb, 'to count (a thing) low', as 羞 is 'to count (a thing) shameful': each takes its object, 汙君 and 小官." |
| about | — | minor | "no fines on the people's homes" — the levies fell on those living on the market lots | "no extra cloth levies on those who live by the market" |
| about | — | minor | "feels alarm and pain" sits on a familiar "alarm and distress"; and the text's own words are 怵惕惻隠 | "is startled and pained" |
| about | — | trivial | "Two slips … are corrected": three characters in two places | "Slips … are corrected in two places" |

Counts: major 2, minor 14, style 1, trivial 2 (19 changes).

## Checked and kept (refused or confirmed findings)
- 聲 = reputation (unit 8): both Zhu Xi (聲名也) and Zhao Qi (非惡有不仁之聲名) read it so; the note
  mentions the other reading (the child's cry). Kept.
- 袒 tǎn (unit 24): Zhu Xi marks 音但 (dàn, the regular reflex of 徒旱切); tǎn is the modern standard reading.
  Kept, with the note stating Zhu Xi's mark. Owner decision below.
- 内交 nà (unit 8): Zhu Xi 内讀為納 — correct. The glossary entry 内 lacks the reading (see below).
- 勝 shèng 'to beat' (unit 17) agrees with QUESTIONS.md's interim rule (shēng only for 'to bear').
- Binding: 四端 bound (the text names it) — fine; the four named hearts 惻隠, 羞惡, 辭讓, 是非 bound with
  char glosses on first use — fine; craft names 矢人, 函人, 弓人 bound (人 'the maker') while 鄉人, 人役 stay
  split — consistent with the header's rule. 鄉黨 bound, as a fixed term. Kept.
- House renderings: 不忍人之心 "a heart that cannot bear (to see) others suffer" (l) / "… to see others
  suffer" (i) throughout; 四端 "the four beginnings"; 仁 humaneness, 義 what is right, 禮 the rites, 君子 the
  gentleman. All correct.
- Analects 4.1 in unit 14: l now and before matches analects-04 line for line; i now matches. The note's
  "the Analects writes 知 for 智" is true of analects-04.
- Every Zhu Xi and Zhao Qi attribution in the notes checked against the sources (including Zhang Zai, Zheng
  Xuan, Lü, Cheng, Xie Liangzuo, Zhou Dunyi quotations, Zhao Qi on 俊/傑, 法而不廛, 王制/周禮, 天使, 轉丸,
  孺子, 端者首也, 函人為甲, 讜言, 孤竹, 望望 慙愧, 由由 浩然, Liuxia Hui's names): true.
- Cross-references checked: 1A.7 (未之有也; the ox), 1B.5 (譏/征; well-field), 1B.8 (賊), 2A.2 (自有生民以來;
  Boyi beside Yi Yin and Confucius), 3A.3 (助). True.
- Unit 6 i "Every human being has a heart that cannot bear to see others suffer" is close to a famous old
  version but is the house rendering — kept. Unit 19 "Yu bowed whenever he heard good words" is the only
  natural English — kept.

## Owner decisions
1. Unit 17 emend 正已/勝已 → 己 rests on sense alone: no witness in the repository prints 己 there (Zhao Qi's
   print confuses 己/已 through the whole passage). Accepted; flag if a printed 集注 is to hand.
2. 袒: modern tǎn printed against Zhu Xi's 音但 (dàn). Kept as drafted, noted in the unit.

## Glossary fixes
(For the glosser; I did not edit glossary_seed.py. Broaden only — the published entries are kept whole.)
- 内: "nèi — inside, within, inwardly (the edition's form of 內); read nà = 納 'to bring in, to form (ties)' (内交於孺子之父母 'form ties with the child's parents', 2A.6; Zhu Xi: 内讀為納, 内結也)" — and add 内 to POLY.
- 端: "duān — a beginning, the first tip that shows, a thread-end (惻隠之心仁之端也 'the beginning of humaneness'; 四端 'the four beginnings', 2A.6; Zhu Xi: 端緒也; Zhao Qi: 首也); end, strand, a thread of teaching (一端 'one strand')"
- 然: "rán — so, thus, it is so; to burn, to catch fire, later written 燃 (若火之始然 'like a fire first catching', 2A.6)"
- 與: "yǔ — with, and; to give, to grant, to approve of; to side with (Zhu Xi: 與猶歸也); to help, to back (與人為善 'help others do good', 2A.8; Zhu Xi: 與猶許也助也); read yú, final question particle (later written 歟); read yù 'to take part in'"
- 聲: "shēng — sound, cry, note (聲音 'sounds and tones'); music, a mode; fame; a name, a reputation (非惡其聲而然也, 2A.6; Zhu Xi: 聲名也)"
- 布: "bù — cloth, of hemp or ramie; cloth as payment, a levy paid in cloth (廛無夫里之布 'no man-cloth or village-cloth on the lots', 2A.5; Zhao Qi: 布錢也)" (drop the Analects 10.7 / Kong Anguo citation; first Mencius use)
- 里: "lǐ — a li, a measure of distance (in Zhou measure about a quarter of a mile: 不逺千里 'not counting a thousand li far'; 方百里 'a hundred li square'); a village, a ward (里仁為美, 2A.7); 里布 'the village cloth', a levy on an unplanted homestead (2A.5)"
- 夫: "fū — a man, a husband, a fellow (匹夫, 一夫); 夫布 'the man-cloth', a levy on a man without regular work (夫里之布, 2A.5); read fú as an opening particle, 'now, as for' (夫仁天之尊爵也, 2A.7); fú as a demonstrative, 'that, those, this'"
- 濟: "jì — to bring across, to relieve; to succeed, to bring off (未有能濟者也, 2A.5; Zhao Qi: 濟成)" (drop 濟衆 if it is the Analects' only)
- 術: "shù — a technique, a method, a skilful way; one's craft, one's calling (術不可不慎也, 2A.7)"
- 發: "fā — to put forth, to send out; to open (發倉 'to open the granaries'); to set out, to begin; to let fly the arrow, to shoot (正己而後發, 2A.7)"
- 塗: "tú — a road, a way (= 途); to daub, to plaster over; mud (坐於塗炭 'sit in mud and charcoal', 2A.9; Zhu Xi: 塗泥也)"
- 卑: "bēi — low; to make low, to keep humble (卑宫室 'to keep his dwellings low'); to count low, to look down on (不卑小官, 2A.9)"
- 命: "mìng — a command, an order (a ruler's decree); a message (辭命 'words and messages', an invitation, 2A.9); what Heaven allots, destiny; one's lot, one's life"
- 宅: "zhái — a homestead, a dwelling and its plot (五畝之宅 'a homestead of five mu'); a dwelling, a house (安宅 'the safe dwelling', of humaneness, 2A.7)"
- 達: "dá — to get through, to make one's way, to succeed; of a spring, to break through, to flow out (泉之始達, 2A.6); to understand thoroughly"
- 佚: "yì — idle, at ease, dissipated; cast aside, neglected (遺佚 'left aside and cast off', 2A.9; Zhu Xi: 遺佚放棄也, 佚音逸)" (drop the Analects 16.5 citation)
- 要: "yāo — to seek, to try to get (要譽 'to seek praise', 2A.6; Zhu Xi: 要求也, 要平聲); to coerce, to hold to ransom; read yào 'to want, to need'" (drop Analects 14.15, 14.13)
- 羞: "xiū — shame, disgrace; to be ashamed (of oneself) (羞惡之心, 2A.6; Zhu Xi: 羞恥己之不善也); to count shameful (不羞汙君 'not ashamed of a sullied lord', 2A.9)" (drop Analects 13.22)
- 辭: "cí — to decline, to refuse, to put away from oneself (辭讓之心, 2A.6; Zhu Xi: 辭解使去己也); words, a speech; the wording of a message (辭命, 2A.9); an excuse" (drop Analects 16.1, 17.20)
- 讓: "ràng — to yield, to give way, to pass a thing on to others (辭讓, 2A.6; Zhu Xi: 讓推以與人也); yielding, deferential"
- 體: "tǐ — the body, a limb (四體 'the four limbs', 2A.6; Zhu Xi: 四體四肢)"
- 孺: "rú — a child, the young (孺子 'a small child', 2A.6)" (drop Analects 17.20 孺悲)
- 陶: "táo — to make pottery, a potter (陶漁 'potting and fishing', 2A.8); read yáo in the name Gao Yao 臯陶" (drop Analects 12.22)
- 稼: "jià — to sow grain, grain-growing (耕稼 'ploughing and sowing', 2A.8)" (drop Analects 13.4)
- 冠: "guān — a cap (朝冠 'the court cap', 2A.9; 其冠不正 'his cap not straight'); read guàn 'to put on the cap, to be capped' (as a verb)" (drop Analects 10.6)
- 鄉: "xiāng — one's home village, a district (鄉人 'a man of one's village', 2A.9; 鄉黨 'village and neighbourhood', 2A.6); a district of 12,500 households (Zhu Xi: 萬二千五百家為鄉); read xiàng 'a while ago, formerly', = 嚮" (drop Analects 12.22)
- 栁下惠: "liǔ xià huì — Liuxia Hui: Zhan Qin 展禽 (Zhan Huo 展獲, courtesy name Qin), a grandee of Lu; Liuxia where he lived, Hui his posthumous name (Zhu Xi on 2A.9: 魯大夫展禽…諡惠; Zhao Qi: 魯公族大夫也，姓展名禽字季，柳下是其號); the easygoing counterpart of Boyi" (drop Analects 15.13 / Kong Anguo)
- 伯夷: "bó yí — Boyi: the elder son of the lord of Guzhu 孤竹, who gave up the state and lived in retirement (Zhao Qi on 2A.9: 孤竹君之長子讓國而隱居者); a model of purity, set against Liuxia Hui (2A.9)"
- 自: "zì — from (a place, a time: 自生民以來 'since people were born', 2A.5); oneself (自賊 'harms oneself', 2A.6)" (drop Analects 14.41)
- 保: "bǎo — to protect, to keep safe (保四海 'keep safe the four seas', 2A.6); to vouch for, to answer for (不保其往 'does not vouch for his past')" (broaden; published entry kept whole)
- 帝: "dì — the High Lord, the god of Heaven (上帝); a sage emperor of antiquity, a sovereign (以至為帝 'on to becoming sovereign', of Shun, 2A.8)"
- New keys to check when written (the drafter's header gives the senses; check against these): 吏 lì 'an officer' (天吏, Zhao Qi 天使); 爵 jué 'a rank, a title of honour' (尊爵); 役 yì 'one who serves at another's bidding' (人役); 屑 xiè must carry Zhu Xi's two glosses, Zhao Qi 潔也 and Shuowen 動作切切, under 不屑 'not count it clean'; 望望 wàng wàng with both Zhu Xi 去而不顧之貌 and Zhao Qi 慙愧之貌; 由由 yóu yóu Zhu Xi 自得之貌, Zhao Qi 浩然之貌; 袒 tǎn with "Zhu Xi: 音但"; 阨 è (Zhu Xi 困也); 憫 mǐn (Zhu Xi 憂也); 氓 méng (氓民也, 音盲); 函 hán 'armour' (音含); 四端 sì duān 'the four beginnings' (never "sprouts"/"germs").
