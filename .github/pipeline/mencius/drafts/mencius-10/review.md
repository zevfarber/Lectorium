# mencius-10 (2B.7–14) — review

Reviewer pass, two passes over all 38 units, about.txt and the mencius-10 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_011.txt, lines 407–542) and Zhao Qi (source/witness/KR1h0002_004.txt,
lines 142–297). Collation redone with difflib (Han characters only, Zhao's commentary and markup
stripped): the only non-graphic differences are 吾聞之也 / Zhao 吾聞之 (noted, unit 4), 古之為市者 / Zhao
古之為市也 (noted, unit 17), 使已…亦己 / Zhao 使已…亦巳 (emended, unit 16), 宿於書 / Zhao 宿於晝 (emended,
unit 18) and the scroll title 孟子巻二, which Zhao lacks (his 卷第四 ends here, marked 卷末; noted, unit 37).
Everything else is graphic (為/爲, 告/吿, 庻/庶, 世/丗, 面/靣, 已/巳, 兹/玆, 况/況, 絶/絕, 隠/隱, 栁/柳). No modern
translation opened; 2B.9, 2B.10, 2B.12 and 2B.13 checked against memory of the familiar English versions.

Second pass: every Zhu Xi and Zhao Qi attribution in the notes re-read against the sources; every
polyphone checked against Zhu Xi's marks; `l` line count = `^` breaks + 1 in all 38 units (script).

`python3 build_mencius.py mencius-10 --check`: **PASS** (the glossary keys have meanwhile been supplied
by the glosser).

## Emendations — both verified, kept
- unit 16 使已為政不用則亦己矣 → 使己為政不用則亦已矣 (one span entry). Zhu Xi's print (Kanripo) has the
  two characters exchanged. Zhao Qi's print has 使已爲政…則亦巳矣 — 已 then 巳, i.e. 已 in both places by
  graphic form — so it cannot decide; his paraphrase 齊王使我爲政不用則亦自止矣 reads 'myself … stop'. The
  sense admits only 己 'oneself' first and 已 'to stop' second, and the house allows 己/已 emends on sense
  even where Zhao's print shares the confusion (mencius-08 unit 17). Note opens exactly "The print has
  使已為政不用則亦己矣, a misprint for 使己為政不用則亦已矣, corrected here." The note and `why` said Zhao
  writes "已 for both" while quoting 巳 in the second place — now "已 in the first place and 巳 (a graphic
  form of 已) in the second, so it cannot decide". Cross-references 1A.7, 1B.5–6, 2A.4, 2A.7 confirmed in
  emend.json (mencius-02, -04, -07, -08).
- unit 18 宿於書 → 宿於晝. Verified: Zhu Xi's comment on the word is 晝如字 (or 當作畫), Zhao Qi reads 宿於晝,
  and Kanripo's own Zhu Xi prints 出晝 three times in 2B.12. Note opens exactly "The print has 書, a misprint
  for 晝, corrected here." Kept.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| header | readings | trivial | 為 lists left out 2 (何為, wèi), 6 ×2 and 15 (wéi) | lists completed |
| 0 | n | minor | "This is the funeral that Zang Cang held against him in 1B.16" stated as fact; neither commentator links the chapters | "This is evidently the funeral …" |
| 1 | i | trivial | "This held for everyone from the Son of Heaven down to the common people" follows a familiar sentence | "So it was for all, from the Son of Heaven to the common people" |
| 4 | i | minor | "does not skimp on his parents" sits on a familiar modern wording | "will not stint on his parents to save what the world could use" (l already has 'stint') |
| 6 | i | minor | "one Yan has attacked another. Why would I have urged that?" close to a familiar version | "But what happened was Yan attacking Yan. What reason could I have had to urge it?" |
| 8 | i | trivial | "should not let it trouble you" a familiar phrasing | "has no cause for distress" |
| 9 | i | minor | "Was it not natural that he should make that mistake?" follows a famous version's sentence | "Surely a mistake like his was only to be expected?" |
| 10 | i | minor | "persist in it … eclipses of the sun or moon … not only persist in their errors" follows a famous version's shape throughout | recast: "keep on in the same way … like an eclipse of the sun or the moon … do not stop at keeping on in their errors; they go on to dress them up with excuses" |
| 12 | i | minor | 不敢請耳，固所願也 "I would not dare to ask it, but it is certainly what I would wish" echoes a familiar rendering | "It is not something I would presume to ask … but it is what I hope for." |
| 13 | n | minor | Zhao Qi's different reading of 弟子 (the young men of the whole state) not given | added: 養敎一國君臣之子弟 |
| 16 | n + emend why | minor | "writing 已 for both" while quoting 巳 | "已 in the first place and 巳 (a graphic form of 已) in the second, so it cannot decide" |
| 17 | i | trivial | "always looked for a high mound and climbed it" follows a familiar sentence | "made a point of finding a high mound to climb" |
| 19 | w, n, header | minor | 隠 'to lean on' left at the glossary's yǐn; Zhu Xi marks 於靳反 = yìn, and the dictionaries keep yìn for this sense (隠几 yìn jī), distinct from yǐn 'to hide' — unlike 袒 (mencius-08), where the modern reading is the only one | w 隠=yìn (pinyin only; Chinese unchanged); note and header say yìn |
| 20 | n | minor | Zhao Qi's 齊敬宿素也 rendered "keep a reverent heart overnight": 宿 here is 素 'beforehand', not 'overnight' | "齊 is reverence and 宿 'beforehand' … he came having kept a reverent heart from the start" |
| 21 | i | minor | "Is it you who have broken with the old man, or …" follows a familiar version's shape | "Which of us has broken with the other — you with this old man, or this old man with you?" |
| 24 | i | minor | "What does Yin Shi know of me? To come a thousand li … was my wish … I had no choice" close to a familiar version | "Yin Shi does not understand me at all. I came a thousand li … because I wanted to … I could not help it." |
| 29 | n | minor | Analects cross-reference "14.35": the house Analects (Zhu Xi's count, analects-14.json ln 37) numbers it 14.37 | "14.37 …, as numbered in this collection" |
| 29 | l, i | style | 不尤人 "does not blame men"; the house Analects renders the same words "do not blame others" | "does not blame others" / "lays no blame on others" |
| 29 | i | minor | "Master, you look somewhat unhappy" a familiar wording | "Master, you seem out of spirits." |
| 31 | i | minor | "Every five hundred years a true king …" opens exactly as a famous version | "Once in five hundred years a true king is bound to arise, and in the years between …" |
| 31 | n | trivial | 閒 called "the edition's form of 間"; it is the older form | "the older form of 間" |
| 32 | i | minor | "the moment is ripe" sits on a familiar "the time is ripe" | "it is ready for one" |
| 33 | i | trivial | "Why then should I be unhappy?" a familiar phrasing | "What reason have I, then, to be unhappy?" |
| 34 | i | trivial | "Was it the custom of the ancients to hold office without taking a salary?" follows a familiar question | "Did the ancients serve in office without taking pay?" |
| 36 | i | trivial | "To stay so long in Qi was never my intention" close to a familiar sentence | "I never meant to stay in Qi so long." |
| about | — | minor | "the border town of Zhou": Zhu Xi and Zhao Qi call it 齊西南近邑, a town near the capital, not on the border | "the town of Zhou, not far from the capital" |
| about | — | trivial | "who first made the market pay taxes": the tax fell on the fellow, then on merchants | "whose greed first brought a tax on trade" |

Counts: major 0, minor 17, style 1, trivial 9 (27 changes).

## Checked and kept (refused or confirmed findings)
- **Polyphones** against Zhu Xi's marks: 稱 chèn (稱去聲), 比 bì (必二反), 恔 xiào (音效), 與 yú (平聲) / yǔ, 夫 fú
  (音扶), 惡 wū (平聲, ×3), 監 jiān (平聲), 更 gēng (平聲), 朝 cháo (音潮), 為 wèi (去聲, 13, 19, 21), 龍 lǒng (音壟),
  晝 zhòu (如字), 齊 zhāi (側皆反), 復 fù (扶又反), 語 yù (去聲), 長 zhǎng (上聲), 悻 xìng (形頂反), 見 xiàn (音現,
  unit 27), 舍 shě (上聲). All right.
- 宿 in 三宿 'three nights' kept as sù: Zhu Xi gives no mark; the counting reading xiǔ is a later colloquial
  one. Refused as a change; owner question below.
- 繆公 mù: Zhu Xi writes 穆公 in his comment; kept.
- Scroll-end unit 37 孟子巻二: handled exactly as mencius-05's 孟子卷一 (token 孟子 = the book, l "The
  Mencius, scroll two.", i "(End of) …", note says it is not Mencius' words). Zhao Qi's 卷第四 ends at this
  point (卷末) — the note is true.
- Quotation scheme (continuations after Zhu Xi's comments left unquoted; ‘ ’ inside) — consistent with the
  header and earlier parts. Kept.
- Historical claims: 316/314 BC hedged ("by the usual dating"); li "a few hundred metres" hedged; 壟斷
  'monopolize' in modern Chinese is a plain fact; Zisi = Kong Ji standard. Kept.
- Lin's note (unit 7: 若以第二篇十章十一章置之前章之後此章之前) correctly reported as reading 2B.9 after 1B.10–11.
  Cross-references 1B.16, 1B.10–11, 2A.2, 2A.5, 2B.3, 2B.5, 7B.38 (Zhu Xi's 7B has 38 chapters) and
  Analects 19.21 (house numbering) confirmed.
- Grammar notes confirmed: 未之盡 and 不予追 (pronoun object before the verb after a negative); 有諸 = 之乎;
  諸 = 之於 (unit 29); 諸 = 之 (unit 25); 有 = 又 in 七百有餘; 由 = 猶; 獨…乎 expecting 'yes'; 其 in 舍我其誰.
- Unit 30 "That was then, and this is now" for 彼一時此一時: the plain English idiom, kept. Unit 28 "Truly, I
  am a small man": the only natural rendering of 士誠小人也, kept.
- Unit 16 l "He had himself conduct the government" is literal for 使己為政 (with 己 restored); the i gives
  the idiomatic sense. Kept.

## Owner questions
1. Unit 16: the 己/已 exchange rests on sense (and Zhao Qi's paraphrase); no witness here prints 使己…亦已.
   Accepted under the mencius-08 precedent; flag if a printed 集注 is to hand.
2. Unit 19 隠 is now printed yìn (Zhu Xi's 於靳反; dictionary reading for 'to lean on'), unlike 袒, where the
   house kept the modern tǎn against Zhu Xi. Confirm the line: follow Zhu Xi where a dictionary still keeps
   his reading for the sense.
3. 宿 in 三宿 (units 22, 25): sù kept, against the modern counting reading xiǔ. Confirm.

## Glossary notes
(For the glosser; I did not edit glossary_seed.py. Broaden only.)
- 隠: add "read yìn 'to lean on' (隠几 'to lean on the armrest', 2B.11; Zhu Xi: 隠憑也, 於靳反)" in place of
  the unmarked "to lean on" sense, and add 隠 to POLY (the unit now states yìn).
- 中國: the added sense reads "國中 'the middle of the capital'" — the text has 中國, not 國中. Write "· in the
  middle of the capital (我欲中國而授孟子室, 2B.10; Zhu Xi: 中國當國之中也)". (The unit does not bind 中國, so
  this entry is not used by this part; fix the wording anyway.)
- 尤: "fault, blame; to blame; to blame (…)" repeats 'to blame'; and the 2B.13 example should read "不尤人
  'does not blame others'" to match the house Analects and unit 29.
- 繆公: "the edition's form of 穆公" — 繆 for 穆 is an old loan, not an edition variant: "繆 standing for 穆,
  as in the posthumous name; Zhu Xi writes 穆公".
- 巻: example "'Mencius, scroll two'" → "'the Mencius, scroll two'" (as the unit).
- 齊宿: if the glosser keeps Zhao Qi under 齊, his gloss is 齊敬宿素也 (宿 = 'beforehand'), not 'overnight'.
- Checked and fine: 龍 (lǒng in 龍斷, POLY has it), 龍斷, 晝, 宿, 齊 zhāi, 子叔疑, 季孫 (rewritten for 2B.10),
  子思, 髙子 (not 告子), 丈夫, 比, 稱 chèn, 恔, 敦, 閒, 時子, 陳子, 管叔, 長者, 悻悻, 濡滯, 化, 庻人, 嬴, 鍾, 浩然,
  豫, 由.
