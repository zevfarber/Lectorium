# mencius-01 (1A.1–6) — reviewer's report

Two passes over `units.py` and `about.txt`, checked against Zhu Xi (`source/kanripo/KR1h0015_010.txt`),
Zhao Qi (`source/witness/KR1h0002_001.txt`), `emend.json` and the house conventions. I re-ran the
collation (difflib, markup, parentheses and commentary stripped). It matches the drafter's list
exactly: 殺 for 弑 (unit 3), 皆 for 偕 ×2 (unit 9), 矣 for 矢 (unit 32), the rest graphic, and Zhao
Qi's leaf 3b is missing. The emendation is right and its note opens in the required form.
`python3 build_mencius.py mencius-01 --check` → **PASS** (glossary 381 entries, all present).

Counts: **major 5 · minor 21 · style 4**.

## Changes

| # | Unit · field | Sev. | What was wrong | What was done |
|---|---|---|---|---|
| 1 | 25 · n, l, w | major | The note gave Zhao Qi's reading as Zhu Xi's. Zhu Xi's paraphrase is 誰與我為敵哉 'who would make himself my enemy', so 與王敵 means 'be an enemy against the king'. Joining 'with them' (與共) is Zhao Qi's reading. The l ("who will stand with them as the king's enemy") followed Zhao Qi, against the rule that Zhu Xi's crib comes first. | Note rewritten to give Zhu Xi's reading, then Zhao Qi's. l: "then who will be an enemy against (you,) the king?"; 與 token "against, with". |
| 2 | 10 · n | major | It put 河内 and 河東 "on either side of the Yellow River". In fact both lie north of the river: Hedong east of its north–south course, Henei inside its bend. | Corrected. Added Zhao Qi's remark that Wei began in Hedong and later took Henei (魏舊在河東…兼得河內). |
| 3 | 13 · i | major | The 1A.3 mulberry passage followed Legge's sentence pattern closely: "Let mulberry trees be planted round … and those of fifty can be clothed in silk … Let … not be missed … Let no one take away the seasons of the hundred-mu field…" | The whole i rewritten ("Plant mulberries round a homestead of five mu, and people of fifty can wear silk. Keep chickens…"). |
| 4 | 9 · i | major | "O sun, when will you die? We will gladly die with you!" echoed Legge and Lau on a famous line. | "This sun — when will it be gone? Let it go, and we will gladly go down with it!" This follows Zhu Xi's reading. |
| 5 | 11 · i | major | In the fifty-paces passage, "cast off their armour and flee, trailing their weapons" was close to Lau. | "fling away their armour and run, dragging their weapons behind them". |
| 6 | 1 · i | minor | "Venerable sir, you have not thought a thousand li too far to come" echoed Legge and Van Norden. | "Honoured elder, a thousand li was not too far for you to come. Surely you bring something that will profit my state?" |
| 7 | 2 · w | minor | The 亦 token gloss "(there) is, after all" repeated the "there is" of the next token, 有. | 亦 "after all". |
| 8 | 3 · i | minor | "If the king says" broke the house rule for 王 in Mencius' speech to the king (i "Your Majesty"). | "If Your Majesty says". |
| 9 | 5 · l | minor | The l "King, you too say…" lost the exhortation that the i and the note give it. | "King, you too (should) say…". |
| 10 | 6 · n | minor | It identified 麋 flatly as "the elk". | "the milu, Père David's deer; 'elk' is the customary English". |
| 11 | 8 · i | minor | "the does so sleek and glossy" echoed Legge, and "ah, how it teemed with leaping fish" followed Lau's shape. | "sleek and glossy were the does, and the white birds shone white … oh, the water brimmed, and everywhere fish were leaping!" |
| 12 | 10 · n | minor | It said Zhao Qi called all three particles words of earnestness. His gloss is on 焉耳 only (焉耳者懇至之辭). | Corrected, with the quotation. |
| 13 | 11, 14, 23, 25 · l, w | minor | In l, 王 as the subject of Mencius' speech to the king was rendered "the king" ("The king is fond of war", "If the king does not blame the year", "If the king extends…", "if the king goes…"). Units 2, 5, 11b, 26 and 32 already use the house "King, (you)…". | Made consistent: "King, (you) are fond of war", "King, if (you) do not blame the year … will come to (you)", "King, if (you) extend … (you) can make them…", "King, if (you) go…". Token glosses changed to match. |
| 14 | 14 · w | minor | The 焉 token "to him" did not fit the vocative l. | "to it, there", which also matches the note. |
| 15 | 12 · i | minor | "keep their living" is not idiomatic. "have nothing to grieve over" in a sentence about funerals misreads 憾 (Zhu Xi 恨 'grievance'). | "feed their living and bury their dead and have no grievance", and the same in the next sentence. |
| 16 | 13 · l | minor | "drive it home with what is right for the filial and the deferent" was garbled. | "drive it home with what is right in filial devotion and deference". |
| 17 | 13 · n | minor | It gave Zhu Xi's 悌 as serving "elder brothers" only; his gloss is 兄長, elder brothers and elders. | Corrected, with the quotation 善事父母為孝善事兄長為悌. |
| 18 | 14 · n | minor | "lets the people's grain go to animals in a good year and keeps nothing back" was set next to Zhu Xi's gloss but is not his. | "lets food fit for people go to dogs and swine and puts no check on it" (檢制也). |
| 19 | 19 · i | minor | "Men loathe it when beasts so much as eat one another" echoed Lau's "Men loathe the very sight of animals devouring one another". | "Even when beasts devour one another, men find it hateful." |
| 20 | 26 · n | minor | "feared the king would think a state of a hundred li too small and the advice too remote from affairs" is not what Zhu Xi says (百里可王以此而已恐王疑其迂濶). | "this alone is how a hundred li can become king; Mencius feared the king would think it impractical (迂濶)". |
| 21 | 28 · w | minor | Token typo "人/a men's". | 人 "(of) men", 君 "a lord". |
| 22 | 28 · n | minor | Zhao Qi's reading of 一 was not given, though it changes the sense. | Added: "Zhao Qi takes 'one' as the one way of humane government (孟子謂仁政為一也)". |
| 23 | 32 · n | minor | It called the 5th–6th Xia months "early summer"; they are midsummer. | "midsummer". |
| 24 | 32 · w | minor | 天下 was glossed "all under Heaven's" before 之 "'s", giving a double possessive. | 天下 "all under Heaven". |
| 25 | 32 · i | minor | "Does Your Majesty know how it is with the young grain?" followed Legge's shape, and "in a rush that no one could hold back" was close to Legge's "with a rush, which no one can repress". | "Has Your Majesty seen what happens to young grain?" and "as water finds the low ground, pouring down in a flood — and who could stop it?" |
| 26 | about.txt | minor | Two things the conventions require were missing: Mencius' dates and the statement of how the book was compiled. "every book … The book records" was ambiguous. | Added (c. 372–289 BC; a century after Confucius; tradition vs most scholars on compilation; seven books in two halves). Reworded so "Book 1" and "the Mencius" are distinct. |
| 27 | 11 · i | style | "He may not." | "He has no right to." (Zhao Qi: 不足以相笑) |
| 28 | 17 · n | style | "the next unit springs it": the reader never sees units. | "what follows springs it". |
| 29 | 21 · i | style | "venerable sir" | "honoured elder", consistent with unit 1. |
| 30 | 32 · n | style | "as in unit 31": the reader never sees unit numbers. | "as in the king's question just before". |

## Considered and refused

- **仁義 bound while 孝悌, 忠信 and 刑罰 are not.** Kept. 仁義 is a fixed pair in the house-rendering
  table and the book's key term, like the bound 父母 and 兄弟 of the Analects. **Owner may decide.**
- **勝 (unit 12) and 率 (units 18–19) carry no `=pinyin`.** Neither is in `POLY`. Each has one modern
  reading in this sense (shèng, shuài), and the unit 12 note states the 勝 shēng → shèng choice once.
  The glossary fix below makes the 勝 entry agree with it.
- **比 bǐ (Zhu Xi bì), 養 yǎng (yàng), 斂 liǎn (liàn), 勝 shèng (shēng).** Kept, under the Analects
  tone rule, and each note states the choice. **畜 chù** follows Zhu Xi's 勅六反 against the modern
  xù 'to rear'. That is defensible because the mark changes the word. The note states it.
- **Fanqie quoted next to modern readings (莩 平表反 piǎo, 梃 徒頂反 tǐng).** Kept. The notes quote
  them as Zhu Xi's marks; they do not claim the fanqie equal the modern reading.
- **里 "roughly a quarter of a mile" (unit 1).** Kept. A Zhou li is about 415 m. The glossary said "a
  third of a mile", which is the modern li, and is fixed below.
- **Unit 4 i "No one who is humane has ever abandoned his parents; … put his lord last."** Its shape is
  close to Lau's, but this is the literal sense of 未有…者也 / 後, with no distinctive wording to
  remove.
- **Unit 9 note: Zhao Qi's 時日 is "the day of battle".** Kept. Zhao Qi names the yimao day on which
  Tang swore before his troops (湯臨士衆而誓之).
- **Unit 21: the l says "my eldest son died there", but the note quotes Zhu Xi's 虜 'captured'.**
  Kept. The text says 死 and the note reports Zhu Xi's history faithfully, so the reader sees both.
- **Unit 32 quotes Zhu Xi's 牧民之君, where the transcription prints 乏 for 之.** This is a slip in
  the commentary, not in the text, so it needs no emend.json entry. Silently normalizing the quotation
  is correct.
- **Unit 13 notes Zhao Qi's 飢 for 饑**, although the header calls the variant graphic. This is harmless
  and was left alone.

## Glossary fixes

These are against `glossary_seed.py` as I read it during this review. The glosser was editing it at
the same time, so recheck before applying. Most are Analects residue the conventions say to drop.
The rest are wrong facts, house-rendering violations, or senses this part uses that are missing.

- 庠: xiáng — a school: the Zhou name for it (殷曰序周曰庠, Zhao Qi; 3A.3); 庠序 'the schools'
- 序: xù — a school: the Yin (Shang) name for it (殷曰序, Zhao Qi; 3A.3); 庠序 'the schools'; order, sequence
- 悌: tì — deference to elder brothers and elders (Zhu Xi: 善事兄長為悌); the same word the Analects writes 弟
- 比: bǐ — to compare, to match; for, on behalf of (願比死者一洒之 'for the dead, to wash it clean'; Zhu Xi: 比猶為也, reading it bì); to be close to, to side with
- 勝: shèng — to overcome, to win, to outdo; to bear, to be equal to: 不可勝食 'cannot be eaten up', more than can be eaten (Zhu Xi reads this sense shēng, 勝音升; modern shèng)
- 里: lǐ — a li, a measure of distance (in Zhou measure about a quarter of a mile: 不逺千里 'not counting a thousand li far'; 方百里 'a hundred li square'); a village, a ward
- 孟子: mèng zǐ — Mencius: Meng Ke 孟軻, of Zou 鄒, the teacher whose sayings the book records (later tradition gives him a courtesy name, Ziyu 子輿); 孟 his clan name + 子 'master'
- 孟: mèng — Meng, Mencius' clan name (孟子); Meng, a surname (the Mengsun house of Lu: 孟獻子); eldest, first-born; the first month of a season (孟春)
- 亦: yì — also, too; after all, just (softening: 亦有仁義而已矣 'there is, after all, just humaneness and what is right'); surely (亦將有以利吾國乎 'surely you will have something to profit my state?'); indeed (in 不亦…乎 'is it not indeed…?')
- 交: jiāo — mutually, each with the other (上下交征利 'high and low take profit from each other'); to associate with, to deal with; to meet, to cross
- 萬乘: wàn shèng — ten thousand chariots: the Son of Heaven's own domain (Zhu Xi, Zhao Qi), by Mencius' day also said of the greatest states; 萬乘之國 'a state of ten thousand chariots'
- 靈臺: líng tái — the Spirit Terrace: King Wen's terrace, which the people built for him, coming 'like sons' to the work (the Ode 靈臺, Greater Odes)
- 靈囿: líng yòu — the Spirit Park: King Wen's park below the Spirit Terrace, where the does lay at rest
- 在: zài — to be in, to be at (王在靈囿 'the king was in the Spirit Park'); to be present; to be alive; to lie in, to depend on (惡在 'where is it?')
- 日: rì — the sun (時日害喪 'this sun, when will it perish?'); a day; daily, every day
- 加: jiā — to add; more, further (不加少 'grow no fewer', 不加多 'grow no more'); to lay upon, to put on (不使不仁者加乎其身 'lets nothing inhumane be laid on his person')
- 河東: hé dōng — Hedong, 'east of the River': Wei's lands east of the Yellow River's north–south course (south-west of modern Shanxi), where Wei began
- 麋: mí — the milu, Père David's deer, the larger deer (Zhu Xi: 鹿之大者); in English usually 'elk' (麋鹿 'elk and deer')
- 鶴: hè — a crane; in 鶴鶴, written for 翯 'gleaming white' (Zhu Xi: 鶴詩作翯)
- 義: yì — what is right, what fits the case, what duty requires (Zhu Xi: 心之制事之宜); meaning (義 as 'the meaning of a thing') — drops "righteousness", which the house avoids
- 忠: zhōng — wholehearted, giving all of oneself (Zhu Xi: 盡己之謂忠); 忠信 'wholeheartedness and good faith' — drops "loyalty", which the house avoids
- 信: xìn — good faith, being true to one's word (Zhu Xi: 以實之謂信; 忠信); to trust, to believe; truly — drops "trustworthiness", which the house avoids
- 敗: bài — to be defeated (東敗於齊 'defeated by Qi in the east'); to ruin, to defeat — drops the Analects 司敗
- 入: rù — to enter, to go in; at home (入以事其父兄 'at home, to serve their fathers and elder brothers'); to bring in — replaces the Analects 入則孝
- 堅: jiān — hard, solid, stout (堅甲 'stout armour') — replaces the Analects 鑚之彌堅
- 寒: hán — cold; to be cold (不饑不寒 'neither hungry nor cold') — replaces the Analects 歲寒
- 雲: yún — a cloud (油然作雲 'clouds gather thick') — replaces the Analects 浮雲
- 沛: pèi — abundant, pouring (沛然 'in torrents, in a flood') — replaces the Analects 顛沛
- 于: yú — in, at, to (= 於: 定于一 'settled in one') — replaces the Analects 友于兄弟
- 由: yóu — to follow, to go by; from; like (= 猶: 由水之就下 'like water going to the low ground'; Zhu Xi: 由當作猶古字借用) — drops the Analects personal name
- 禦: yù — to stop, to withstand, to hold off (Zhu Xi: 禦禁止也); to ward off (誰能禦之 'who could stop it?') — corrects the Zhu Xi quotation
- 洒: sǎ — to sprinkle; read xǐ 'to wash' (= 洗, Zhu Xi: 洒與洗同; 一洒之 'to wash it clean once and for all')
- 莫: mò — none, no one, nothing (莫强焉 'none stronger than it'; 莫不 'none not, all') — the entry ended in a stray semicolon
- 且: qiě — and moreover, besides; even, still (獸相食且人惡之 'even when beasts eat one another, men hate it')
- 畜: xù — to rear, to keep; to restrain, to hold in check; read chù 'livestock, a domestic animal', and so Zhu Xi reads 雞豚狗彘之畜 'the keeping of chickens, piglets, dogs and swine' (勅六反; 畜養也)
- 易: yì — to exchange, to change, to substitute (以羊易之 'to exchange it for a sheep'); to tend well, to keep in order (易耨 'to weed well', Zhu Xi: 易治也; 易其田疇); easy — drops the doubtful "read yí 'to level'"
- 苗: miáo — a sprout, the young shoot, young grain (苗槁 'the sprouts wither') — drops "a shoot of rice"
- 襄: xiāng — Xiang, a posthumous title (梁襄王 'King Xiang of Liang'); to help — drops the unsupported gloss 'the successful'
- 教: jiào — to teach, to instruct, instruction (the edition's other form is 敎) — drops the modern jiāo note (classical senses only)
- 方: fāng — square, a square (方百里 'a hundred li square'); a region, a quarter; a direction; a method; to compare; then, just at that time; to go against (方命 'to defy orders') — drops the Analects 仁之方
