# mencius-02 (1A.7) — review

Reviewer (adversarial). I checked the draft against Zhu Xi's comment (`source/kanripo/KR1h0015_010.txt`, 8b–14b), Zhao Qi's text and comment (`source/witness/KR1h0002_001.txt`, 9b–16b), Zhu Xi's 1A.3 comment (for the unit 23 repeat), Mencius 3A.3 (`KR1h0015_012.txt`), the published Analects JSON (to check passage numbers) and the parallel drafts mencius-01/03/04 (binding and 寡人 usage). I made two passes.

`python3 build_mencius.py mencius-02 --check`: the emend, text and chapter gates pass, and so do polyphones, pinyin and NFC. The only failures left are glossary coverage, which the glosser is still writing.

## Changes

| unit | field | severity | what | done |
|---|---|---|---|---|
| 15 | w, n; emend.json | major | 可知己: emended 己 to 已 via `emend.json` (`mencius-02`, unit 15, count 1). The token is now `已：=yǐ`. The note opens with the required sentence, then says the slip is the transcription's, that Zhu Xi's gloss (printed 己語助辭 by the same confusion) calls the word a particle, and that Zhao Qi reads 巳 (= 已). The old in-note explanation ("the edition prints 己, which here is…") is replaced by a plain grammar remark. | done |
| 19 | w, n; emend.json | major | 無不為己: emended the same way (unit 19). The token is now `已。=yǐ`. The note opens with the required sentence, then names the transcription's slip and Zhao Qi's 巳. | done |
| header | comment | minor | NEW KEYS told the glosser to "add yǐ to 己". Replaced with a warning that 己 is not used here (it is emended). | done |
| 23 | w, l, n | major | 雞豚狗彘之畜 was read xù with "(as in the last units)". Zhu Xi refers 1A.7's last unit back to 1A.3 for its readings (音見前篇), and there he marks 畜 勅六反 = chù. mencius-01 prints the same line as `畜=chù/keeping`. Changed to chù "keeping". The l now says "the keeping of…", and the note explains the reading and how it differs from 畜妻子 xù. | done |
| 23 | w | major | Gloss error: 庠序's sub-glosses said 庠 was the Yin name and 序 the Zhou. Mencius himself (3A.3) says the reverse: 殷曰序，周曰庠. Fixed by the next change, and the note now cites 3A.3 correctly. | done |
| 23 | w | minor | Binding: in mencius-01's identical 1A.3 line, 庠 \| 序, 孝 \| 悌 and 道 \| 路 are separate tokens. Here they were bound as 庠序, 孝悌 and 道路. I unbound all three to match, using mencius-01's token wording. (Glossary keys 庠序, 孝悌 and 道路 are therefore no longer needed. See below.) | done |
| 23 | w, l | style | 孝悌之義 義 was "meaning". It is now the house rendering "what is right": the l reads "drive home to them what is right in filial devotion and deference". | done |
| 23 | n | minor | "八口之家 — Zhao Qi and Zhu Xi's source call it the size of a good farmer's family" was inaccurate. Zhu Xi's "□氏曰" quotation repeats Zhao Qi's words exactly (次上農夫), so it is Zhao Qi. 次上農夫 is a farmer one grade below the best. Corrected. | done |
| 23 | n | minor | "A 畝 was a strip of field": 畝 is a measure of area. Fixed. The details of homestead, mulberries, ages, 庠序皆學名, 申重也, 負/戴 and 黎黑也 all come from Zhu Xi's **1A.3** comment, not 1A.7, so they are now attributed "Zhu Xi at 1A.3". "Breeding seasons, when they were not to be killed" is narrowed to Zhu Xi's actual point: breeding *females* were not to be killed. | done |
| 23 | i | style | "Do not take a farm of a hundred mu away from its seasons" was unclear. Now: "Do not take the farmer of a hundred mu away from his fields in their seasons". | done |
| 1 | n | minor | "Confucius did speak of Duke Huan and his minister Guan Zhong (Analects 14.16–18)": in our Analects numbering, 14.16 is 晉文公譎而不正，齊桓公正而不譎, which names *both* hegemons. Rewritten to quote 14.16 and to cite 14.17–18 for Guan Zhong. | done |
| 1 | n | style | The rule "after a negative (未, 莫, 不) a pronoun object goes in front" overstated the case for 不. Now: "(未, 莫, often 不) … usually". | done |
| 0 | n | style | "The king's question is a hint: he would like to be the next" is now attributed to Zhao Qi (欲庶幾齊桓公…晉文公). | done |
| 7 | n | minor | The note had Zhu Xi say "not to avoid knowing", which is not in his comment. Replaced with what he says: 預養是心而廣為仁之術. | done |
| 7 | i | style | Echo check (the ox passage). "It was humaneness finding its way" lost 術's sense of skill and is now "humaneness finding a skilful way out". The gentleman-and-animals sentence ("who has seen them living cannot bear to see them die … cannot bear to eat their flesh") ran close to a well-known modern wording and has been rephrased. The l stays literal. | done |
| 9 | l | minor | After the king's "No", Mencius goes on speaking with no new 曰. The l now marks the change of speaker with "(Mencius:)". | done |
| 9 | n | style | "Zhu Xi on why the order is hard" now reads "why this is upside down", which matches what the note goes on to say. | done |
| 11 | w | minor | 善推其所為: the token for 其 was glossed "what". It is "their" (所 + 為 are "that which (they) did"). | done |
| 11 | n | minor | Zhao Qi on the Ode was incomplete. Added that he reads 刑 as 正 'set right' and 御 as 享, and gave his gloss 寡少也. | done |
| 13 | n | minor | The Zhu Xi paraphrase "to be made to suffer them is worse than for the trembling ox to be killed" misread his line. He says the three things are themselves worse than killing the ox (有甚於殺觳觫之牛者). Corrected. | done |
| 15 | n | minor | Zhu Xi marks both 便 *and* 令 平聲 (便令皆平聲). The note gave only 便. Added that he marks 令 líng, which modern reading does not keep, so the text gives lìng. | done |
| 16 | n | minor | "Zhao Qi reads 蓋 as 'should'" overstated a paraphrase (蓋當反王道之本). Now quoted as a paraphrase. | done |
| 18 | n | style | Zhao Qi's 木敏 was called "a slip of the Song blocks", which cannot be checked. Now "a misprint". | done |
| 19 | n | style | "The text coins them as terms" (恒產/恒心) cannot be checked. Now "uses them as set terms". | done |
| about | — | minor | "The speakers after the first exchange are not named in the Chinese" is false: the text names the speaker 王曰 at least six times. Now: "many speeches open only with 曰 'said'…". | done |

**Count:** major 4 (the two emends, the 畜 reading, the 庠/序 gloss error), minor 13, style 8.

## Checked and found correct (no change)

- Identifications: King Xuan (Tian Bijiang; Zhu Xi's 諸侯僭稱王), Duke Huan (685–643), Duke Wen (636–628), Hu He (Zhu Xi: 齊臣; Zhao Qi: 左右近臣), Zou beside Lu, Qin and Chu, 北海, Zhao Qi's 大山 and his remark that Mount Tai and the North Sea lay near Qi.
- Odes: 巧言 (Mao 198, Lesser Odes) and 思齊 (Mao 240, Greater Odes) both match Zhu Xi and Zhao Qi.
- Analects 2.6 (唯其疾之憂) is the right parallel for object-fronting with 之. Analects 戚戚 'anxious' is 7.36.
- Every Zhu Xi reading quoted in the notes matches the print: 齕音核, 觳音斛, 觫音速, 舍上聲, 惡平聲, 逺去聲, 說音悅, 忖七本反, 度待洛反, 夫音扶, 為不之為去聲, 語去聲, 為長之為去聲, 長上聲, 朝音潮, 賈音古, 辟與闢同 and 辟與僻同, 恒胡登反, 焉於虔反, 畜許六反, 惛與昏同, 愬與訴同. So do the glosses 道言也, 保愛護也, 愛猶吝也, 異怪也, 隠痛也, 復白也, 鈞三十斤, 許可也, 形狀也, 挾以腋持物, 超躍而過, 權稱錘, 度丈尺, 抑發語辭, 士戰士, 構結也, 莅臨也, 若如此也, 殆/蓋發語辭, 罔, 輕猶易也, 贍足也 and 盍何不也. His Dong Zhongshu quotation is also accurate.
- House renderings: 不忍人之心 (unit 4 note), 仁 humaneness, 君子 the gentleman, 禮義 the rites and what is right, King/Your Majesty, and 心 the heart are used throughout. No "benevolence", "righteousness" or "mind".
- Famous lines: the ox, 緣木求魚 ("going up a tree to hunt for fish"), 老吾老以及人之老, 恒產/恒心 ("steady livelihood / steady heart") and 不為也非不能也 are all distinct from well-known modern wordings in the i. The l lines are literal by design.
- The 「」『』 nesting in w, and the quotation marks in l and i, balance across units 10–12, 16–17 and 19–23.

## Findings refused

- 寡人 in the l is "the lesser man", while mencius-01 uses plain "I" and mencius-03 "I, the lesser man". This is not a house rendering, and the note explains the choice, so I left it. The owner may want one l rendering across parts.
- 妻子 is bound here and in 03/04 but split in mencius-01 (1A.5). Ours is the majority; the inconsistency is mencius-01's, and I did not touch it.
- 治禮義 (unit 21): Zhu Xi marks 治 平聲 (chí). 治 is not in POLY, and modern reading zhì is the house practice. No change.
- 百鈞 ≈ "three quarters of a tonne" (unit 9) is plausible from the Warring States jin of about 250 g. Kept.

## Glossary fixes

`glossary_seed.py` has no entries yet for this part's new keys, so I could only check the Analects-seeded entries this part uses for the first time. Please make the following changes. They are additions to existing seed entries (per conventions, rewrite them for the Mencius).

- **Do not add** the keys 庠序, 孝悌 or 道路. They are no longer bound (they would fail the unused-key gate). 庠, 序 and 悌 are needed as single characters; 道 and 路 already exist.
- **Do not add** a yǐ sense to 己. 可知己 and 無不為己 are emended to 已 (`emend.json`), and 已 already has the final-particle sense.
- 庠: xiáng — a school; the Zhou name for it (Mencius 3A.3: 周曰庠; Zhu Xi at 1A.3: 庠序皆學名也)
- 序: xù — a school; the Yin name for it (Mencius 3A.3: 殷曰序; Zhu Xi at 1A.3: 庠序皆學名也); order, sequence
- 隠: yǐn — the edition's form of 隱: to hide, to keep hidden; to be pained at, to grieve for (1A.7 王若隠其無罪而就死地; Zhu Xi and Zhao Qi: 痛也)
- 異: yì — different, to differ; something different, special; to find strange, to wonder at (1A.7 王無異於百姓之以王為愛也; Zhu Xi and Zhao Qi: 異怪也)
- 罔: wǎng — a net; to net, to entrap (1A.7 罔民; Zhu Xi: 罔猶羅網，欺其不見而取之也); lost, in the dark, bewildered
- 刑: xíng — punishment; to punish (1A.7 從而刑之); to be a model, a pattern for (Ode in 1A.7 刑于寡妻; Zhu Xi: 刑法也)
- 御: yù — to drive (a chariot or horses); to manage, to control; to govern (Ode in 1A.7 以御于家邦; Zhu Xi: 御治也)
- 集: jí — to alight, to settle; to gather together (1A.7 齊集有其一; Zhu Xi: 集合)
- 申: shēn — to repeat, to impress again and again (1A.3, 1A.7 申之以孝悌之義; Zhu Xi: 申重也); Shen (a surname)
- 輿: yú — a carriage, the body of a cart; a cartload (1A.7 輿薪; Zhu Xi: 以車載薪)
- 戚戚: qī qī — stirred, moved (of the heart: 1A.7 於我心有戚戚焉; Zhu Xi: 心動貌); anxious, full of cares
- 度: dù — a measuring rule, the standard of length (1A.7 度然後知長短; Zhu Xi: 度丈尺也); a standard, a regulation; read duó 'to measure' (1A.7 王請度之; Zhu Xi: 待洛反)
- 王: wáng — a king; read wàng 'to be king, to rule as king' (1A.7 保民而王; Zhu Xi at 1A.3: 據其身臨天下而言曰王則去聲)
- 愛: ài — to love, to cherish; to grudge, to be stingy with (1A.7 百姓皆以王為愛也; Zhu Xi: 愛猶吝也; Zhao Qi: 嗇也)
