# mencius-20 (5A.1–3) — review

Reviewer pass, two passes over all 12 units, about.txt and the mencius-20 entries of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_014.txt, lines 15–95) and Zhao Qi (source/witness/KR1h0002_009.txt, lines 10–108).
Collation redone with difflib (Han characters only, commentary stripped; &KR0763; read as 庳). The only differences are
graphic (為/爲, 既/旣, 告/吿, 偽/僞, 產/産, 宫/宮, 廪/廩) and the emended unit 10. Unit 7's 殺已 is the same in both prints. No
modern translation was opened. 5A.1 (Shun weeping), 5A.2 (the marriage, the granary and well, Zichan's fish) and 5A.3
were checked against memory of the familiar English versions. A script confirmed that `w` and `pas` are unchanged by
this review and that the line counts of `l` are unchanged.

`python3 build_mencius.py mencius-20 --check`: every non-glossary gate passes (12 units, 3 passages, 788 tap-units).
The only failures are missing glossary keys, which belong to the glosser.

## Emendations: both verified and kept
- **unit 7 將殺已與 → 己, corrected by sense against the witness.** Zhao Qi's print has 已, but his comment paraphrases
  不知象之將殺之與 and writes 象惡已 for 'Xiang hated him' in the next comment. In 5A.1 he writes 解巳之憂 for 解己之憂.
  Zhu Xi's comment prints 舜非不知其將殺已 by the same confusion. 已 after 將 gives no sense. The note opening is exact, and
  the `why` cites the places.
- **unit 10 而己矣 → 已**: Zhao Qi 而巳矣, comment 親愛之而巳. The note opening is exact.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| about | — | major | "did Shun not see through Xiang's show of affection? He saw, says Mencius, but… a gentleman can be deceived" conflated the two questions and contradicted the text. Shun knew Xiang meant to kill him (奚而不知也), but he believed Xiang's show of brotherly love and was truly glad (誠信而喜之, Zhu Xi 舜本不知其偽) | "did Shun not know that Xiang meant to kill him? He knew, says Mencius; but when Xiang came to him with a brother's love Shun believed it and was glad — as Zichan…" |
| 5 | i | minor | the whole of the question and answer sat on the shape of a familiar version: "Why then did Shun marry without telling his parents?", "he would not have been allowed to marry", "the greatest of human bonds… would have had to give up" | rewritten from the grammar: "How is it that he took a wife without a word to his parents?"; "Had he told them, they would never have let him take a wife. Man and woman sharing one house is the first of the great bonds among men. To tell them would have meant setting that bond aside, and turning against his parents in bitterness. So he did not tell them." |
| 8 | i | minor | "Then was Shun only pretending to be glad?", "Once someone sent a live fish as a present to Zichan of Zheng" and "When I first let it go it was sluggish" were near a familiar version | "Then was Shun's gladness a pretence?"; "Once a live fish was sent to Zichan of Zheng as a gift…"; "When I first set it loose it hung there, cramped and listless; after a while it grew easier; and then it was off, content, into the distance" (Zhu Xi 困而未舒, 稍縱, 悠然…自得而逺去) |
| 10 | i | minor | "store up anger… or nurse a grudge against him" echoes a familiar version | "does not hide away his anger against his younger brother, or keep his resentment overnight" (Zhu Xi 藏匿其怒, 留畜其怨) |
| 11 | n | minor | "Zhao Qi: words of a lost chapter of the Documents" was placed as if Zhao Qi's claim covered only 不及貢…; he says everything from 常常 on is quotation (此常常巳下皆尚書逸篇之辭) | Zhao's claim stated in full; the note says the quotation marks follow Zhu Xi |
| 4 | i | style | "A son of the greatest filial devotion longs for his father and mother all his life" is on a familiar shape | "But the greatly filial son longs for his father and mother till the end of his days." |
| 7 | i | style | "I wonder —" is a familiar opening of the question | "I cannot tell:" |
| 7 | n | style | Zhao Qi's reading of 惟 (惟念此臣衆 'I am thinking of these officers') not given | added |
| 8 | n | style | "The bare 曰 alternate" (agreement) | "The two bare 曰 are Wan Zhang's, then Mencius'." |

Counts: major 1, minor 4, style 4 (9 changes).

## Checked and kept (findings refused or confirmed)
- **Drafter's doubts settled.** 長息 **cháng**: kept. 長 as a surname is read cháng (cf. 長沮), and Zhu Xi marks none.
  好色 **hǎo** in unit 3 and **hào** in unit 4: kept. Zhu Xi's 少好皆去聲 stands after unit 4 and marks only its 好. In
  unit 3, 好色 is a noun beside 富 and 貴 ('beauty'). **Fanqie set aside for the dictionary reading**: 恝 jiá (苦八反 →
  qià), 懟 duì (直類反 → zhuì), 忸 niǔ (女六反 → nù). Each note prints the modern reading and says what the spelling
  would give, as the house does (mencius-18 澮). 庳 bí agrees with 音鼻 directly. 校 xiào (音效又音教): the first reading
  is kept. Quotation in **unit 11**: kept. Wan Zhang's question has no 曰 and stays unquoted (a mark cannot open a unit).
  The old-book words are quoted at Zhu Xi's extent (不及貢以政接于有庳, 葢古書之辭), and Zhao Qi's wider claim is now noted.
- **Unit 1, 恝 and 於我何哉**: kept. The i reads 我竭力…於我何哉 as the filial son's (Shun's) self-reproach. Both
  commentators read it so (Zhu Xi 自責不知已有何罪耳非怨父母也; Zhao Qi 自求責於已而悲感焉), and the note says so. The other
  common reading, "what is that to me?", the words of an unconcerned son, is not the crib's.
- **Every Zhu Xi / Zhao Qi attribution** re-checked: true. Commentators quoted by Zhu Xi are so attributed: Yang (1),
  Master Cheng (6, 7), Wu (11). The Shiji paraphrases in 2 and 7 are Zhu Xi's quotations, given as such.
- **Grammar claims**, each true of its line: 何為; 不我愛 (pronoun before the verb under negation); 以…為; 不足以; 富有天下 /
  貴為天子; 之 nominalising (舜之不告而娶, 帝之妻舜); 如之何; 琴 as a verb; 其 softening a command; 不識; 與 question particle;
  罪 as a verb; 欲其貴 (其 as the clause subject); 富貴之 (adjectives as verbs); 此之謂也 (object fronted).
- **Never bowdlerized**: Xiang's claim on Shun's wives ("shall see to my bed"; note: "he wanted them for his own wives") is
  kept as the text has it.
- **Echo checks with no change:** 5A.1 opening (differs), 5A.1 unit 4 "the young and lovely" (forced by 少艾), 5A.2 "How
  could he not know?" (forced), "Who says Zichan is wise?" (forced), 5A.3 opening (differs).

## Owner decisions
1. Dictionary readings printed against Zhu Xi's fanqie, each noted: 恝 jiá, 懟 duì, 忸 niǔ (as mencius-18's 澮 kuài).
2. 長息 read Cháng Xī (surname reading; no mark in Zhu Xi).

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's NEW KEYS, new-character and "please also note" lists are accurate. Additions:
- 共: add **gōng** = 恭 'respectfully' (5A.1; Zhu Xi 共平聲). The current entry has gòng and gǒng only. 共工 gòng gōng is a
  new key.
- 號: new. háo 'to cry aloud' (5A.1; 號平聲); note it is a POLY (hào 'name, title' elsewhere).
- 少: add shǎo 'a little while' (少則洋洋焉, 5A.2), besides shào 'young' (5A.1; 少好皆去聲).
- 惟: add Zhao Qi's reading 'to think of' (惟念此臣衆, 5A.2) beside 'here are'.
- 都: the existing dū 'city' covers 都君 (Zhu Xi 三年成都). Zhao Qi reads 都 = 於 here (都於也), which may be noted.
- 方: = 道 (Zhu Xi 方亦道也); Zhao Qi 方類也.
- 子產: broaden for 5A.2 (Zhao Qi 子産鄭子國之子公孫僑).
- 艾 ('lovely'), 封 ('to enfeoff'), 流 ('to exile'), 罪 (verb), 象 (Xiang), 洋洋 ('a little freer'), 妻 qì, 好 hǎo: as the
  drafter lists. The existing entries lack these senses.

## Pass 2 — glossary

Glosser wave 6 was reviewed for mencius-19 and mencius-20 together. The method and the overall findings are in mencius-19/review.md, "Pass 2 — glossary". In short, every quotation after "Zhu Xi:" / "Zhao Qi:" is verbatim and is the man's own words. In 5A.2, Zhu Xi's 按史記曰… quotation ends at 即其事也, and 象舜異母弟也, 謨謀也, 蓋蓋井也, 都君…, 績功也, 琴…, 弤琱弓也, 二嫂堯二女也, 棲牀也, 鬱陶…, 忸怩慙色也 and 臣庶謂其百官也 all follow it and are his own. Zhao Qi's 惟念此臣衆 and 爾辭也 stand inside his paraphrase of the speakers and are rightly his. Published prefixes are intact. Pinyin is right: 號 háo (號平聲), 恝 jiá, 懟 duì, 忸 niǔ (each entry names what the fanqie would give), 弤 dǐ, 庳 bí (音鼻), 共 gōng (共平聲), 校 xiào (音效又音教), 畜 xù (許六反), 妻 qì (妻去聲), 少/好 shào/hào (少好皆去聲). Unit notes: none contradicts an entry after the fixes, so units.py is unchanged.

Glosser's doubts settled (5A part): the unquoted senses 圉 'a pen', 洋 'broad' and 兜 'a helmet' (兜鍪) are sound classical senses and stand. 都 = 於, 惟 'to think of' and 方 = 類 are rightly set as Zhao Qi's readings beside Zhu Xi's.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 朕 | 5A.2 | CONTRADICTED UNIT: quoted 朕琴朕弤朕二嫂 as 'my zither, my carved bow, my two sisters-in-law', but unit 7 reads 干戈朕，琴朕，弤朕；二嫂使治朕棲 ('the zither — mine' …) | example re-cut to the unit's reading |
| 琴 | 5A.2 | CONTRADICTED UNIT: 朕琴 'my zither' | 琴朕 'the zither — mine' |
| 弤 | 5A.2 | CONTRADICTED UNIT: 朕弤 'my carved bow' | 弤朕 'the carved bow — mine' |
| 爾 | 5A.2 | CONTRADICTED UNIT: example translated '…so I came', which is the commentators' paraphrase (故來), not the text; unit 7 reads 爾 'that is all' (appended part only) | "a final particle, 'just, that is all'", example per the unit |
| 攸然 | 5A.2 | "written 攸然 by Zhao Qi and 悠然 by Zhu Xi": the printed text (Zhu Xi's) has 攸然 too, and only his comment writes 悠然 (as unit 8's note says) | "攸然 in the text of both editions; Zhu Xi's comment writes 悠然" |
| 有庳 | 5A.3 | 或曰今道州鼻亭… set after "Zhu Xi:" as if his own view; it is an opinion he reports | "some say, Zhu Xi reports, that it was the Bi Pavilion of Daozhou in his day (或曰…)" |
| 方 | 5A.2 | Zhao Qi's 方類也 glossed 'what is of its own kind', unclear (appended part only) | "'a like kind': one is deceived by what is of a kind with the truth (君子可以事類欺)", verbatim Zhao Qi |
| 共 | 5A.1 | 'to perform dutifully' against the unit's 'respectfully' (appended part only) | "'respectfully, dutifully'" |
| 都 | 5A.2 | missing comma in the citation (謨蓋都君 5A.2) | punctuated |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..20 after the fixes.
