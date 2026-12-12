# mencius-15 (3B.9–10) — review

Reviewer pass, two passes over all 21 units, about.txt and the mencius-15 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_012.txt, lines 437–560) and Zhao Qi (source/witness/KR1h0002_006.txt,
lines 200–295). Collation redone with difflib (Han characters only, commentary stripped). The non-graphic
differences are exactly the drafter's list: 驅蛇龍 / Zhao 驅龍蛇 (unit 3), 知我者 / Zhao 知我 (7), 率獸 / Zhao
率禽獸 (8), 楊 / Zhao 揚 throughout (noted once, 8), 辟兄 / Zhao 避兄 (18), 孟子卷三 / Zhao 孟子卷第六 (20), and the two
emended places. Everything else is in the header's graphic list (為/爲, 既/旣, 啟/啓, 世/丗, 横/橫, 荆/荊, 黄/黃,
祿/禄, 鵞/鵝/䳘, 汜/氾, 已/巳). No modern translation opened. 3B.9 ("am I fond of disputing?", the flood, Yang
and Mo) and 3B.10 (Chen Zhongzi, the earthworm) were checked against memory of the familiar English versions.

`python3 build_mencius.py mencius-15 --check`: every non-glossary gate passes (21 units, 2 passages, 814
tap-units). The only failures are the missing glossary keys, which belong to the glosser working at the same time.
The `w` text is unchanged (checked by diff against a copy taken before the review).

## Emendations — both verified, kept
- unit 16 百夷 → 伯夷: the same sentence prints 伯夷之所築與 two clauses before; Zhao Qi's text reads 伯夷 in both
  places; Zhu Xi's comment has 未必伯夷之所為. The note opens exactly "The print has 百, a misprint for 伯, corrected
  here."; `count: 1` is right (the 百 of 百姓 is in unit 10).
- unit 18 已頻顣 → 己: Zhu Xi's comment prints 已仲子也 (the same confusion); Zhao Qi's text has 巳, but his comment
  reads 見兄受人之䳘而非之己仲子也. Verified. The note opens exactly "The print has 已, a misprint for 己, corrected
  here." emend.json not changed.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 8 | n (+ header) | minor | "莩 … (Zhu Xi: 皮表反, a reading now given as piǎo)": 皮 is a voiced 並 initial, and 並 + 上聲 regularly gives biào, not piǎo | "皮表反; by rule that spelling would give biào, but the word is read piǎo, as in 1A.3–4"; header line likewise |
| 8 | l | minor | "gentlemen out of office debate unruly" is not English, and w has 横 'unruly' 議 'debate' (noun) | "gentlemen out of office (hold) unruly debate" |
| 18 | n | minor | Zhu Xi quoted as 顣與蹙同: the print of his comment has 頗與蹙同, and the quotation silently corrected it | quotation kept; "the print of his comment has 頗 for 顣 in the second phrase" added |
| 4 | i | minor | sentence by sentence on a familiar version ("tyrants arose one after another", "pulled down houses …, and the people had nowhere to rest", "turned fields into parks", "By the time of Zhou, the Empire was again in great disorder") | "…fell into decline, and one tyrant followed another on the throne. They knocked down the people's homes for ponds and pools and left them no place to rest; they made the fields over into parks and hunting grounds and left them without food or clothes. … In Zhou's own reign the world fell once more into great disorder." |
| 5 | i | minor | "helped King Wu to punish Zhou … after three years … to the edge of the sea and put him to death" follows a familiar version closely | "The Duke of Zhou stood at King Wu's side. Together they struck down Zhou, made war on Yan and in three years' time brought its lord to justice; they chased Feilian to the furthest shore and killed him there; …" |
| 14 | i | minor | "Surely Chen Zhongzi is a man of true scruple?" sits on a famous "Is not Ch'en Chung-tzu truly a man of scruples?"; "only after three mouthfuls did his hearing and sight come back" also close | "Chen Zhongzi — isn't he clean-handed through and through?" (the house word of l); "till his ears heard nothing …"; "it took three gulps before he could hear and see again" |
| 15 | i | minor | "I would certainly count Zhongzi the thumb … a man would have to be an earthworm" follows a familiar version's shape | "Of all the gentlemen of Qi, Zhongzi is to my mind the thumb among the fingers. … Carry what he holds to through to the end, and one would have to be an earthworm." |
| 18 | i | minor | "What does anyone want with that gabbling thing?" follows the shape of a familiar "What does one want this honking creature for?" | "And what is the good of that gabbling thing?" |
| 19 | i | minor | "could only carry his principle through by turning into an earthworm" is close to a familiar closing sentence | "For one like Zhongzi, nothing short of being an earthworm would let him carry his principle all the way." |
| 3 | i | style | "cut channels through the ground and led the water off into the sea" is close to a familiar "dug channels to lead the flood into the sea" | "cut through the ground and opened a way for the water to the sea" |
| 8 | i | style | "the feudal lords do as they please" is a familiar version's phrase | "follow their every whim" |
| 7 | n | trivial | Mr Hu's 存天理於既滅 given as "where it was all but gone"; 既滅 is "already extinguished" | "after it had died out (存天理於既滅)" |
| 11 | n | trivial | "Zhao Qi: 欲伐擊 'to attack'" — his words gloss 所膺 in the last sentence, 'what he wished to attack' | "Zhao Qi on the last sentence: 是周公所欲伐擊也 'it is what the Duke of Zhou wished to attack'" |
| 17 | i | trivial | "What harm is there in that?" is a familiar version's exact sentence | "Where is the harm in that?" |
| 19 | l | trivial | "he will not live in it" against w 弗/(he) does not | "he does not live in it" |

Counts: major 0, minor 9, style 2, trivial 4 (15 changes). about.txt unchanged.

## Checked and kept (refused or confirmed findings)
- **Published quotations.** Unit 8 庖有肥肉…此率獸而食人也: l matches mencius-01 (1A.4) line for line (joined into
  two lines), and i matches mencius-01's i less the "your" Mencius used to the king ("herding beasts on to feed on
  men" kept). Unit 11 戎狄是膺，荆舒是懲: l and i match mencius-12 (3A.4) exactly, with the next line 則莫我敢承
  added; the note's cross-reference to 3A.4 is true.
- **Cross-references.** 1B.8 誅一夫紂 (unit 5); 1A.7 逺去聲 for 君子逺庖廚 (unit 5; verified in KR1h0015_010 l.172);
  2A.2 生於其心害於其政，發於其政害於其事 and 聖人復起必從吾言矣 (unit 9 — the order 政/事 is indeed reversed);
  2A.2 淫辭, 邪辭 (units 9, 12); 3A.4 天下猶未平 (unit 10); 3A.5 Yi Zhi (unit 8); 2B.6 蓋 gě, as mencius-09 prints it
  (unit 18); 2B.10 萬鍾 (unit 18); 2A.2/2A.9 Boyi (unit 16); 4B.30 Kuang Zhang (unit 14). True.
- **Polyphones against Zhu Xi's marks.** 好去聲; 治去聲; 洚音降 (first of three readings); 菹側魚反; 壞音怪
  (guài, the transitive 古壞切 reading; huài printed, noted); 行去聲 (暴行, 詖行); 沛蒲内反 (bèi; pèi printed, noted);
  相去聲 / 相食 xiāng; 有讀為又; 横為皆去聲; 為去聲 (為此); 復扶又反; 於音烏 (於陵 wū líng); 螬音曹; 咽音宴; 擘薄厄反 (bó;
  bò printed, noted); 惡平聲 (×2); 蚓音引; 夫音扶; 與平聲; 辟音壁 / 辟音避; 纑音盧; 蓋音閤 (gé; gě printed as 2B.6,
  noted); 顣子六反; 鶃魚一反; 哇音蛙. Fanqie outcomes stated in the notes are right.
- **奄 yǎn vs Zhu Xi's 奄平聲 (yān).** Decided: keep yǎn. The state's name has a settled modern reading yǎn (商奄),
  and the house prints the modern reading where it differs from Zhu Xi's mark, stating the mark in the note (as 袒,
  皜, 睨, 匐, 沛, 壞 here). The note already says so. Owner question 1.
- **食 shí vs sì.** Every 食 in the part is shí. In 與之食之 (unit 18) the second 食 is "he ate it": the brother's
  remark and Mencius' 以母則不食 (unit 19) both treat it as Zhongzi's own eating. Zhao Qi's paraphrase 母食以䳘 uses
  食 sì 'to feed', and the note mentions it. Kept.
- **Grammar claims**, each true of its line: 豈…哉 expecting no, 豈不…哉 expecting yes; 者…也 'as for X, it is Y'
  (洚水者洪水也); the place word after 注 and after 居 with no preposition (注之海; 居於陵, where 於 is part of the name);
  X是也; predicate-first exclamations (丕顯哉文王謨); 其惟…乎; 氏 after a surname; 戎狄是膺 (object fronted,
  taken up by 是); 莫我敢承 (pronoun object before the verb in a negated sentence); 有…者; 惡用…為哉; 弗 before a
  verb whose object is understood; 之 in X之所築.
- **Unit 12, 以承三聖者.** The note's reading (者 'one who', Mencius naming himself) is the drafter's and neither
  commentary's; the l "(that is the one I would be)" is awkward but keeps the 者. Kept; the alternative (者 as a pause
  before 豈好辯哉) would also do.
- **Echo checks with no change:** unit 0 (Gongduzi's question — "May I ask why?" is ordinary), 1, 2, 6, 7 (the
  Spring and Autumn sayings), 9, 10, 12, 13, 16 ("built by a Boyi, or by a Robber Zhi": the indefinite article
  follows Zhao Qi's 伯夷之徒 and sets it apart), 17, 18 remainder.
- **Scroll end, unit 20.** Handled as mencius-05 and mencius-10: w, l, i in the same pattern; the note says it is not
  Mencius' words and gives Zhao Qi's 孟子卷第六. Juan 012 of KR1h0015 holds 3A and 3B, so "holds both halves of
  Book 3" is true.
- **Every Zhu Xi / Zhao Qi attribution** checked against the sources, including 生謂生民也 / 生民以來, 水逆行下流壅塞,
  虞書大禹謨 / 尚書逸篇, 洚洞無涯, 鑿岸而營度之, 掘去壅塞, 兩涯之間, 水去故鳥獸害人者消盡, 夏太康孔甲履癸商武乙,
  羿桀之時, 民居也, 草木之所生 / 水所鍾, 田疇不墾, 助紂為虐, 奄大國故特伐之, 孟津還歸二年復伐, 紂諛臣…猶舜放四罪,
  周書君牙, 成康, 周室東遷, 胡氏 on the Spring and Autumn, 因魯史記設素王之法, 時人見彈貶者, 布衣處士游說, 魯賢人,
  公明儀之言義見首篇, 邪說徧滿妨於仁義, 閑衛也 / 閑習也, 說與上篇同, 程子 on 申韓, 抑止也 / 抑治也, 兼并之也 /
  兼懷夷狄之人, 承當也, 承繼也 / 奉, 詖淫解見前篇, 辭者說之詳也, the closing 不必士師, 孟子自謂, 皆齊人, 窮不苟求,
  廉有分辨不苟取, 目不能擇, 無力不能行, 非大器也, 推而滿之, 所守也, 乾土 / 濁水, 發語辭, 惡人作之何傷, 緝績其麻曰辟,
  以易食宅, 世卿之家, 食采於蓋, 事非其君行非其道, 歸自於陵, 鵝聲也, 母食以䳘, 范氏 on 人倫, the 章指 on 激濁.
  True after the fixes above.
- House renderings: 仁義 "humaneness and what is right", 心 "the heart", 道 "the Way", 聖人 "the sage", 天子 "the Son of
  Heaven", 百姓 "the hundred clans" (l). Correct throughout.
- l line count = "^" breaks + 1 in every unit (the build checks it); Chinese → l → i read against each other unit by
  unit.
- about.txt: book, chapters ("the last two of its ten, which close Book 3"), speakers, argument, the scroll-end card,
  no punctuation, two emendations — all true. Authorship sentence matches mencius-10's. Kept unchanged.

## Owner decisions
1. 奄 printed yǎn (the state's modern reading) against Zhu Xi's 奄平聲 (yān); the note states his mark. Kept as drafted.
2. Modern readings printed against Zhu Xi's marks, each stated in its note: 壞 huài (音怪), 沛 pèi (蒲内反 bèi), 擘 bò
   (薄厄反 bó), 蓋 gě (音閤 gé; as 2B.6), 莩 piǎo (皮表反, biào by rule). Kept.
3. Unit 12 以承三聖者: 者 read as 'one who' (Mencius naming himself); neither commentary decides it.

## Glossary notes
(For the glosser; I did not edit glossary_seed.py. Broaden only. The drafter's header lists most needs in full —
see "Glosser, please also note" and "NEW KEYS" in units.py; these are additions or corrections to it.)
- 莩: add the 3B.9 citation (野有餓莩) with "Zhu Xi: 皮表反" — and do not say it gives piǎo: by rule it gives biào.
- 奄 (new): "Yan, a state of the east that helped Zhou of the Shang (伐奄, 3B.9; Zhu Xi 東方之國助紂為虐者也; Zhao Qi
  東方無道國); Zhu Xi marks 奄平聲 (yān); read yǎn". Add a general sense ('to cover; suddenly') only if the glosser's
  sources give one.
- 顣 (new): cite Zhu Xi as "顣與蹙同, 子六反 (the print of his comment has 頗 for 顣)".
- 承: make sure both senses carry their places: 'to withstand' (莫我敢承, Zhu Xi 承當也) and 'to carry on' (以承三聖,
  Zhu Xi 承繼也; Zhao Qi 奉).
- 膺: add "是周公所膺也 (3B.9; Zhao Qi 所欲伐擊也)" to the 3A.4 sense.
- 壞: add Zhu Xi's 壞音怪 as the old reading of the transitive verb (guài).
- 洚 (new): give all three of Zhu Xi's readings (音降, 又胡貢胡工反) and his gloss 洚洞無涯之水.
