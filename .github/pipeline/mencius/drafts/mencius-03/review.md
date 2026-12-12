# mencius-03 (1B.1–4): review

Reviewer: adversarial pass, done twice. Every note checked against Zhu Xi (KR1h0015_010, lines 265–345) and
Zhao Qi (KR1h0002_002, lines 10–140). Modern translations were not opened. Echoes were caught from memory only.
`python3 build_mencius.py mencius-03 --check`: every non-glossary gate passes. The only failures left are
glossary coverage, which is the glosser's work in progress.

## Emendations (emend.json): all three verified and kept

- **unit 5 下今 → 今**: certain. The Kanripo line reads `(為去聲○此以皆孟子之言也)下今王鼓樂`. Zhu Xi's phrase
  is 此以下皆…, and the 下 has slipped out of the brackets. Zhao Qi has no 下. The wording is correct.
- **unit 11 場 → 湯**: certain. Zhu Xi's own comment on the line reads 湯事見後篇, Zhao Qi reads 湯, and 場事葛
  is not sense. The wording is correct.
- **unit 15 詩 → 請**: certain. Zhao Qi reads 王請大之, which answers the 王請無好小勇 that opens the speech.
  The wording is correct.
- **unit 25 為之荒 (Zhao Qi 謂之荒)**: **not emended (owner decision).** The other three clauses all have 謂,
  so a slip is likely. But 為 does stand for 謂 'to call' in early texts (Wang Yinzhi, 經傳釋詞: 為猶謂也),
  and no witness from Zhu Xi's own tradition is at hand to show that the Siku copy reads 謂. The slip is
  therefore not "clear". The note keeps the print, gives Zhao Qi's 謂, and says it may be a slip. The token
  glosses 為 as wéi 'is called (= 謂)'. If the owner can check a printed 集注 that reads 謂, emend it then.

## 畜 in 畜君 (unit 28): chù (owner decision)

The draft gave xù and said modern practice reads xù. I changed it to **chù**. Zhu Xi's 敕六反 gives a 徹-initial
syllable, chù. chù and xù are not tone variants of one word, so the house rule for tones does not apply. xù is
畜 'to rear, to nurture'. Zhu Xi reads the word in the sense 'to check, restrain' (畜止其君之欲), and that is
the sense our l and i translate ("restraining the lord"). Taking his sense and reading together gives chù. The
note now says this, and that xù would go with a 'cherish/please the lord' reading close to Zhao Qi's
(臣說君謂之好君). The draft's claim about "modern reading practice for this line" could not be verified, so it
was dropped.

## Changes

| unit | field | severity | what | done |
|---|---|---|---|---|
| 16 | w, l, i, n | high | The l and i followed Zhao Qi's reading of 莒 as the state of Ju ("the advance on Ju"), while the note quoted Zhu Xi's reading (莒 = Odes 旅; 徂莒 = the host of Mi on the march). Crib precedence is Zhu Xi. The note also listed 斯 'thus' among Zhu Xi's glosses, but he does not gloss 斯. | Token 莒 is now "host (Zhu Xi: = 旅)" and 徂 is "marching". l: "to stop the host on the march". i: "to halt the invaders on their march". The note says we translate by Zhu Xi's reading and gives Zhao Qi's 'those going to attack Ju'. 斯 is moved out of the Zhu Xi list. |
| 28 | w, n | high | 畜 was given as xù, against the sense the line is translated in (see above). | Both tokens are now 畜=chù. The note is rewritten. |
| 2 | n | medium | Fan Zuyu's remarks (the music of now and of old cannot be the same; Mencius met the king where he stood; Confucius would use the Shao and banish Zheng) were presented as Zhu Xi's comment on this line ("he says"). Zhu Xi's gloss here is only 今樂世俗之樂古樂先王之樂, and Fan is quoted at the end of the chapter. | Rewritten with the correct attributions. Zhao Qi's reading (古今何異) added. |
| 11 | n | medium | "the later Xiongnu" was given as Zhu Xi's. It is Zhao Qi's (今匈奴也). Zhu Xi says only 所謂狄人即獯鬻也. | Re-attributed. |
| 19 | n | medium | "Zhu Xi [reads the question] as an opening" has no support in his comment. "樂 lè … and so through the chapter" is false: he marks 君臣相說之樂 as 樂如字 (yuè) in unit 28. | Cut the first claim. Corrected the second to 下同 "until unit 28". |
| 7 | i | medium | A stray closing ” with no opener: Mencius' speech is unquoted from unit 4, as the header and the Chinese have it. "you would be a true king" is a distinctive echo of a modern 1B.1 rendering. | ” removed. Now reads "and you will rule as king over all the world." |
| 7 | n | low | A meta sentence about the closing mark "in the reader's mind". | Replaced with a plain statement that the speech, begun without 曰 in unit 4, ends here, unquoted in both languages. |
| 7 | l | low | "then (you would) be king" after "the King" in the third person. | Now "(he would)". |
| 5 | l | medium | "all with aching heads and knitted brows" is a distinctive echo of a famous modern 1B.1 rendering. "this extremity" is Legge-like. | Now "all, heads aching, brows drawn together" and "this extreme" (both scenes). |
| 5 | w | low | The second scene lacks the comma after 吾王之好田獵 that the first scene has after 鼓樂. | 田獵，added. |
| 6 | i | medium | "Our king must be in good health … how else could he …" is a distinctive echo. | Now "There can be nothing wrong with our king's health, surely, or how could he …" (both scenes). |
| 6 | n | low | Zhao Qi "no levies": his word is 賦斂 'exactions'. | Corrected. |
| 9, 10 | i | low | "Is it any wonder …" is an echo of a modern 1B.2 rendering. | Now "Can you be surprised that …". |
| 10 | n | low | "the Record of Rites says": Zhu Xi writes only 禮. | Now "by the rites". |
| 14 | i | low | "But I have a weakness" is a modern 1B.3 echo. | Now "But there is a flaw in me". |
| 15 | w, l, i | medium | "How dare he stand up to me!" and "the valour of a common fellow" are distinctive modern 1B.3 echoes. | 當 is now "face, withstand" and 匹夫 "an ordinary man". l: "How dare he face me!", "an ordinary man's valour". i: "‘Who is he to take me on?’ — that is the valour of a mere commoner, good against a single foe." |
| 17 | w | low | 下 glossed "(to) the world below", which misparses 天降下民 (下民 = the people below). | Now "below — of the world below". |
| 17 | i | low | "overreach his station" is not Zhu Xi's sense (過越其心志 'let his will go beyond (bounds) and make disorder'). | Now "let his will overstep its bounds". |
| 18 | i | low | "their only fear would be that you might not love valour" is close to a modern rendering. | Now "the people's one worry would be that you might not care for valour after all". |
| 23 | n | low | "some editions close it after 何以助" could not be verified. | Now "it could also be closed after 何以助". |
| 24 | n | low | "heads of towns along the route, who must supply the royal train" is not in Zhu Xi (附庸之國縣邑之長). | Now gives his words plus Zhao Qi's reading (the lords who ought to set him right). |
| 25 | n | low | Zhu Xi marks 厭 平聲 (yān). The note did not say that we give the modern yàn. | Added. |

Checked and found right: the identifications and dates (Zhuang Bao 齊臣; King Xuan c. 319–301 and Tian Bijiang;
Duke Jing 547–490; Yan Ying; Goujian 494; Tai Wang as Danfu, great-grandfather of King Wu; Tang/Ge → 3B.5;
the Di people → 1B.15), Odes 272 我將 and 241 皇矣, Documents 泰誓 (Zhu Xi) or a lost chapter (Zhao Qi), every
Zhu Xi fanqie quoted (現, 洛, 扶, 又, 直戀, 鉤, 舒救, 悉井, 古縣, 陟里, 潮, 上聲 for 放), and Zhang Shi = 張敬夫.
Polyphones: every reading is stated, and the build finds none missing. Binding is consistent with earlier parts.
about.txt: checked, no change.

## Refused or left alone

- 麋 'elk' / "usually identified as Père David's deer": a standard identification. Kept.
- Unit 0, Qi "the great state of the north-east": loose (Qi is east), but it is defensible relative to the Zhou
  centre. Kept.
- 由 = 猶 (unit 2): noted as a reading, with Zhao Qi's 猶. Not an emendation.
- 昆夷/混夷 (unit 11): a variant already noted with Zhao Qi and the Odes. Kept.
- Unit 12, "delights in Heaven" in l: a literal rendering of 樂天 and unavoidable. The i already varies it.
- Unit 28, "Restraining the lord is loving the lord" in l: the literal sense of 畜君者好君也. Kept.

## Glossary fixes

Owner of glossary_seed.py: the glosser. Each item is `key: full corrected entry`.

- 畜: "xù — to rear, to nurture, to keep; read chù 'livestock, a domestic animal'; read chù 'to restrain, to check' (畜君何尤 'restraining the lord — what fault (is that)?', 1B.4; Zhu Xi: 畜止其君之欲, 敕六反)"
- 莒: "jǔ — Ju, an old state of the east; in the Odes quotation of 1B.3 (以遏徂莒) Zhu Xi takes it as the Odes' 旅 'host, troops' (莒詩作旅; 徂莒 'the host on the march'), Zhao Qi as the state of Ju"
- 衡: "héng — the yoke-bar of a carriage; = 橫 'crosswise, defiant' (衡行 'to go about defiantly, to make disorder', 1B.3; Zhu Xi: 衡與橫同)"
- 厭: "yàn — to have one's fill, to be sated (無厭 'insatiably', 1B.4; Zhu Xi marks it 平聲); to tire of, to be sick of; to cast off, reject"
- 殺: "shā — to kill (殺其麋鹿者如殺人之罪, 1B.2); read shài 'to taper, to narrow'" (the seed's first reading is shài, so every shā must be stated. It is, but in the Mencius shā is the running sense.)
- 為: add the sense "wéi = 謂 'to call' (從獸無厭為之荒, 1B.4)" to the existing entry, keeping its other senses and rewriting the Analects citations as the conventions require
- 由: add "= 猶 'to be like, as good as' (今之樂由古之樂也, 1B.1; Zhao Qi's text writes 猶)"
- 放: make sure it has "fǎng — to reach, to go as far as (放於琅邪, 1B.4; Zhu Xi: 放上聲, 放至也)"
- 戒: add "to proclaim, to give orders (大戒於國, 1B.4; Zhu Xi: 告命也)"
- 連: add "to haul, to tow (a boat) upstream (從流上而忘反謂之連, 1B.4; Zhao Qi: 連者引也)"
- 流: add "to drift downstream (從流下而忘反謂之流, 1B.4)"
- 方: add "to go against (方命 'going against the command', 1B.4; Zhu Xi: 方逆也; Zhao Qi: 方猶放也)"
- 亡: add "wáng — to lose all, to be ruined (樂酒無厭謂之亡, 1B.4; Zhu Xi: 亡猶失也)"
- 匹夫: the entry is fine. The token now reads "an ordinary man".
