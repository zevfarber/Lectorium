# mencius-29 (6B.5–8) — review

Reviewer pass. Two passes were made over all 25 units, about.txt and the mencius-29 entries of emend.json. They were checked
against Zhu Xi (KR1h0015_015.txt, lines 359–440) and Zhao Qi (KR1h0002_012.txt, lines 103–217). The difflib collation was
redone with commentary stripped. The non-graphic differences are exactly the drafter's: 不見 (2; small characters in Zhao
Qi's print), 秦繆公 (9), 𣏌梁 (10), 入其疆土地 (13). All are noted. No modern translation was opened. The Han characters of
`w` and `pas` are unchanged, and no token boundary moved.

`python3 build_mencius.py mencius-29 --check`: every non-glossary gate passes. Only glossary keys are missing.

## Emendations: verified
- **unit 10 把梁 → 杞梁**: kept. 把梁 is not a name. Zhu Xi's own comment repeats the slip (華周把梁二人), the same 把-for-杞
  error as 把柳 (6A.1). Zhao Qi reads 𣏌梁, and his comment names Qi Zhi 杞殖. The note opens with the required sentence.
- **unit 13 人其疆上地 → 入其疆土地**: kept. 人 and 上 give no sense. The parallel 入其疆土地荒蕪 stands one line later, and
  Zhao Qi reads 入其疆土地辟. Using one span for both slips is right, given the one-opening rule.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 14 | n | minor | Zhao Qi's different reading of 曲防 was missing. He takes 防 as 'prohibitions' set up at one's own crooked will, not dikes. | Added with his words (無敢違王法而以巳曲意設防禁也, 巳 for 己). |
| about | — | minor | "he quotes the Documents … for Ji Ren could not leave his post, but Chuzi could have come" made Mencius give the explanation. In the text Wuluzi gives it (unit 5). | "… and Wuluzi works out the rest: Ji Ren could not leave his post, but Chuzi could have come". |
| 17 | i | style | "To send the people to war without first teaching them is …" has the shape of the familiar English. | "To use the people in war when they have not been taught is called bringing ruin on them." |
| 21 | w | style | 不 was glossed "(it was) not" twice after 非 "(it was) not (that)". This doubled the bracket. | 不/not (both). |
| about | — | style | "Lu has grown five times beyond the hundred li" is ambiguous. | "grown to five times the hundred li". |

Counts: major 0, minor 2, style 3.

## Checked and kept (drafter's doubts first)
- **6B.5 Zhao Qi quotation scope (0)**: right. Zhu Xi's 趙氏曰 runs through 儲子齊相也. Zhao Qi's own comment has 季任任君季弟也
  … 儲子齊相也 and nothing like 不報者來見則當報之. That sentence is Zhu Xi's, and the note gives it as his.
- **趨 qū (7)**: Zhu Xi's 惡趨並去聲 gives the old qù ('to tend towards', = 趣). The modern reading is printed with a note,
  following the house rule (as 先 xiān, unit 6).
- **好 hǎo (14, 言歸于好)**: kept. Zhu Xi's 好去聲 is the old hào 'friendship'. The modern reading of the phrase is hǎo
  (言歸于好), and the note says both.
- **Fanqie / 音**: 㰱所洽反 → shà, 糴音狄 dí, 税音脱 tuō, 滑音骨 gǔ, 華去聲 huà, 任平聲 rén, 相去聲 xiàng, 朝音潮 cháo,
  辟與闢同 pì, 治去聲 zhì, 長上聲 zhǎng. All right.
- **Grammar claims**, each true of its line: 由…之…; 為其…與 (wèi … yú); 曰不享; 自為 (reflexive object before the verb); 若是乎…也
  (predicate first); 何可得與; 諸 = 之於 (10, 23); 以為為肉 (wéi / wèi); 無 = 毋 in the commands; 然且; 况於.
- **Speakers**: units 8 and 10 are Chunyu Kun (髠 naming himself), 9 and 11 are Mencius, and 7's 曰仁也 is Mencius
  answering himself (Zhao Qi's reading, Kun asking, is noted). 5 is Wuluzi.
- **Quotation**: unquoted continuations (4, 13–15, 18, 21–24) as the header says. 『』 is used for the Documents (3) and the
  covenant (14). Marks balance in every unit, Chinese and English. There are no marks in gloss slots. Lines of t = lines of l.
- **Attributions**: Zhao Qi quoted by Zhu Xi (0, 12), Xu (5), Yang (7), Yin (11), Ding (12), Lin quoting Shao Yong (15),
  and the Records of the Historian via Zhu Xi (11). Each matches the commentary. Every Zhao Qi item was checked against
  his comment: 齊相, 物事也, 儲子本禮不足, 淳于姓髡名, 齊大國有三卿, 髡問一者何也, 伊尹五就, 師傅之臣, 河西 and 淇, 齊右, 華旋 / 杞殖 and
  the wall, 燔肉不至我黨從祭之禮不僃有微罪乎, 不復歃血言畏桓公, 不吿盟主, 無搆怨, 逢迎也, 善用丘(兵)者, 岱山之南, 儉而不足, 文王武王.
- **Cross-references**: 2B.4 (Pinglu), 4B.32 (Chuzi), 4A.17 (Chunyu Kun), 栁 in 2A.9 / 5B.1 (verified in the transcription),
  2B.11 / 5B.6 (Duke Mu, Zisi, Xie Liu), 5A.9 (Yu, Baili Xi), 1B.4 (巡狩 / 述職), 2A.5 (俊傑), Duke Xi 9 = 651 BC.
- **House renderings**: humaneness, what is right, the gentleman, the Way, virtue, filial ("the unfilial").
- **Echo checks with no change**: 6B.6 "The three men did not walk the same way, but they all made for one end"; "What a
  gentleman does is something the common run of men are bound not to understand"; 6B.7 "To abet a lord in his wickedness …".
- **about.txt**: otherwise accurate. It names both emendations.

## Glossary notes (for the glosser)
The drafter's lists stand. Additions:
- 防: add Zhao Qi's 'prohibition' reading of 曲防 (6B.7) beside Zhu Xi's 'dike'.
- 好: hǎo 'good terms' in 言歸于好 (6B.7; Zhu Xi 好去聲, the old hào; modern hǎo printed).
- 趨: add qū 'to tend towards' (6B.6 其趨一也; Zhu Xi 趨去聲, the old qù; modern qū printed).
- 逢: féng 'to go out to meet, to anticipate' (逢君之惡, 6B.7; Zhao Qi 逢迎也).
- 季子: broaden for Ji Ren (6B.5). Do not merge it with Meng Jizi (6A.5).

## Pass 2 — glossary

Glosser wave 9 (107 added, 32 rewritten, 428 published keys broadened; POLY + 貉 拂) was reviewed for mencius-29 to mencius-32 together. This section gives the method and the overall findings. The other three parts' sections give only their own fixes. The entries were diffed against the pre-wave seed (/tmp/mg29/seed_orig.py). Each added, rewritten and broadened entry was read against its tokens in parts 29–32 for sense, pinyin and classical senses only. Every pinyin that a unit states (=…) for these keys is in the entry, and every POLY token has a stated reading. All fanqie and 音 readings in the added entries were worked out and are right: 㰱 所洽反 shà, 疢 丑刃反 chèn, 盎 烏浪反 àng, 皥 胡老反 hào, 餐 七丹反 cān, 墊 丁念反 diàn, 欿 音坎 kǎn, 睟 音粹 suì, 蹝 音徙 xǐ, 軔 音刃 rèn, 滑 音骨 gǔ, 訑 音移 yí.

Quotations: 502 Chinese runs after "Zhu Xi:", "Zhao Qi:", "X, quoted by Zhu Xi:" and "Zhu Xi at N.N:" (after the fixes) were matched against the commentary only, not the text, of source/kanripo (KR1h0015) and source/witness (KR1h0002). All of them are verbatim. Each run was also checked against the commentary of the chapter that the entry cites. Both editions were split into chapters 6B.5–7A.46 by script. Two edition quirks were handled: the Kanripo file has no ○ before 6B.5 but has a stray ○ inside 6B.9, and Zhao Qi divides Zhu Xi's 7A.36 into two chapters, so his 7A numbers run one ahead from 7A.37. With those corrected, every run lies in the chapter that is cited. Every Zhu Xi run with a 曰 before it in the same comment was read in place. The labels "Zhao Qi, quoted by Zhu Xi" (季任 儲子 五霸 三王 恥 囂囂 滕更), "Master Cheng" (仁 佚 殺 聲 愧 怍 良能 皥皥 間), "Yang" (伊尹 驩虞 分), "Li" (欲), "Xu" (季子), "Ding" (五霸) and "Shiji" (司宼 燔) are all right.

The glosser's doubts:
- The 6B.7 passage 然五霸得罪於三王…何其謬哉 runs on from 林氏曰…孟子此章之義其亦若此也與 with no break, so it cannot be told apart from Lin's words. No entry quotes it, and that is right.
- 不報者來見則當報之但以幣交則不必報也 (報, 幣) is Zhu Xi's own. Zhao Qi's 6B.5 comment, which Zhu Xi has just quoted, has nothing like it (it has 未報 / 未荅).
- In 6B.6 the Shiji quotation closes at 孔子遂行. 孟子言以為… and 盖聖人於父母之國… (孔子, 識, 茍) are Zhu Xi's own.
- 此所謂皡皡如也 (如) opens the next comment of 7A.13, after Yang's quotation closes, so it is Zhu Xi's own.
- 税: one entry with tuō (6B.6, 税音脱 = 脫) and shuì (7A.23). This is right, and it agrees with units 29/11 and 31/56.
- 豕 shǐ, with Zhao Qi's two paraphrases cited to 7A.16 and 7A.37. Both are verbatim and in the right chapters. The entry agrees with units 31/36 and 32/34.

The unit notes on 訑 (Zhao Qi's 人), 貉 mò, 拂 fú / bì, 呼 hù / hū, 好 hǎo, 趨 qū and 良 agree with the entries. No unit note needed a change. The published prefixes are intact, before and after the fixes.

**Restating broadens trimmed.** 136 published keys had wave-9 additions that only repeated a sense the entry already gives, such as 來 'to come', 弗 'not', 進 'to advance', 江 'the Yangzi', or 况 'how much more' given twice. Some carried a commentary line that says nothing about the word: 殺 (Cheng on 生道殺民), 喜 (喜其道之得行), 遵 (蹝草履也遵循也), 穀 (北方地寒…). These keys go back to their published text: 來 致 免 告 器 寡 憂 患 退 諂 旅 弗 予 既 門 牆 及 微 粟 進 否 哭 河 童 衰 給 路 禦 廢 攝 享 殺 况 喜 加 喻 卿 止 畏 賓 魚 市 負 助 府 克 膚 輔 速 俱 答 羿 耕 餓 帛 黍 宮 宜 萬 句 鹿 田 飢 王者 俗 姑 禁 俯 讒 遏 遵 音 迎 隣 庫 吾子 渴 爵 距 踵 江 育 徐 妾 廣 牲 祀 掘 繩 艾 淑 户 勲 篡 籍 悦 梏 紾 摟 活 膠鬲 洪 洚 畎 巡狩 述職 俊傑 不肖 禹 穀 守 封 臣 欲 法 土地 四海 亂 志 誨 仰 利 内 急 辭 仕 土 異 富 安 次 去 請 郭 疆 操. The reviewers' requested items (逢 士 愛 有 歸 彼 介 放 章 言 盡 亟 囂囂 焉 夫 己 趨 好 强 識) were all kept. 292 broadened keys remain.

Fixes for mencius-29 (6B.5–8). glossary_seed.py was fixed by script (/tmp/mgc29/fix.py).

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 天子 | 6B.7 | appended part: "in 6B.7 (天子適諸侯曰巡狩 …)" quoted Zhu Xi's gloss on 討, which has nothing to do with the phrase cited | "who condemns an offending lord and sends the lords against him (天子討而不伐 …, 6B.7; Zhu Xi: 討者出命…)" |
| 杞梁 | 6B.6 | added: "Zhao Qi writes 杞梁", but his text writes 𣏌梁 and only his comment has 杞梁 | "Zhao Qi's text writes 𣏌梁, and his comment names him: 杞梁杞殖也" |
| 成 | 6B.5 | appended part cited Zhu Xi's 孟子釋書意如此, which says nothing about 成 | quotation dropped |
| 長 | 6B.7 | "Zhu Xi: 長上聲; Zhu Xi: 君有過…" (label twice); 'elders' given with no reading | one label; "zhǎng 'elders'" |
| 與 | 6B.5–7A.35 | yú 'final question particle' given as three separate clauses | merged into one clause with the three places |
| 辟 | 6B.7, 6B.9 | pì 'to open up' given twice | merged |
| 就 / 幣 / 祭 / 當 | 6B.5–8 | the same sense repeated in two or three clauses | merged |
| 務 / 曲 | 6B.8 / 6B.7 | rewrite gave the 6B.8 / 6B.7 sense twice | duplicate clause dropped |
| 處 / 任 / 汙 / 謳 / 言 / 圭 | 6B.5–7, 6B.10 | appended part written "chǔ — …", "rén — …" and so on, like a new entry | written as a clause: "chǔ 'to stay behind, to dwell' (…)" and so on; 言 'a particle, and, so'; 圭 only the name 白圭 |
| 霸 | 6B.6, 7A.13 | "also 霸者之民" left without a sense | put under 'a hegemon' |
| 罪 | 6B.7 | 'an offence, a crime' repeated the entry | only 罪人 'an offender' kept |
| 釐 | 6B.8 | "a hundredth part of a 分" (a 釐 is a tenth of a 分) | "a tenth of a 分" |
| 柳下惠 | 6B.6, 7A.28 | the 6B.6 occurrence was not cited | "also 6B.6" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..32 after the fixes.
