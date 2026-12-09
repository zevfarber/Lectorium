# mencius-33 (7B.1–27) — review

Reviewer pass. Two passes were made over all 60 units, about.txt and the mencius-33 entries of emend.json. They were checked against Zhu Xi (KR1h0015_016.txt, from the head of 盡心章句下 to 7B.27) and Zhao Qi (KR1h0002_014.txt, from the head of 卷第十四 to 7B.27, aligned by text). The difflib collation was redone with graphic variants normalized. The non-graphic differences are the drafter's: 北狄/北夷 (9), 智/知 (47), 聖而不可知之之謂神 with one 之 fewer in Zhao (55), and the two emended 已/己 places (12, 51). 隕/殞 (36) is noted. 於/于 at 7B.10 is graphic and not noted. Zhao Qi's two gaps are real: the page mark 5b is repeated (26–29) and so is 7b (41–43). No modern translation was opened. 7B.3, 7B.14, 7B.15, 7B.24 and 7B.25 were checked against memory of the familiar English versions. The Han characters of `w` and `pas` are unchanged: a script compared them with the drafts copied to /tmp/mr33 before any edit. emend.json was not touched.

`python3 build_mencius.py mencius-33 --check`: every non-glossary gate passes (60 units, 27 passages, 1046 tap-units). Only glossary keys are missing.

## Emendations: verified
- **unit 12 各欲正已也 → 正己**: kept. 已 'already' gives no sense. Zhu Xi's comment (正已之國, printed with the same confusion) and Zhao Qi's comment 各欲令武王來征己之國 both read 'their own'. Zhao Qi's text prints 已 as well.
- **unit 51 有諸已之謂信 → 有諸己**: kept. Zhao Qi's text reads 有諸己, and so does his comment (有之於己). Zhu Xi's comment (其有諸己者) and Master Cheng's (在有諸己) read the same.
- Both notes open with the required sentence. The 'why' texts are accurate.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 57 (and header) | n | minor | "儒 … the only place in the Mencius where the word occurs" is false. 3A.5 has Yi Zhi's 儒者之道. | "elsewhere in the Mencius the word occurs only in Yi Zhi's 儒者之道, 3A.5" |
| 14 | n | minor | The note read Zhao Qi's 章指 貴而思降 as "did not think of lowering himself when honoured". 思降 is the virtue: when honoured, he thought of humbling himself. | "not to grieve in hardship and, when honoured, to think of humbling oneself (阨窮不憫, 貴而思降) is what ordinary men find hard" |
| 45 | n | minor | Zhao Qi's 善士 reading was misreported ("called a fine fellow"). He says Feng Fu was raised to be a man of service for his tiger-taking and his name for courage (善士者以善搏虎有勇名也故進以為士). | Restated with the quotation. |
| 12 | w, l | minor | 正己 was glossed "set themselves right", which reads as self-correction. Zhu Xi has the humane man coming to set *their* state right (來正己之國). | 己/them; l "each wanted (him) to set them right". |
| 6 | n | style | 何其…也 was described as "'how (could) its … !'", though the line is punctuated and translated as a question. | "'how (could) its …?', a rhetorical question" |
| 7 | n | style | Zhu Xi's 制行伍曰陳 was quoted as 行伍曰陳. | Quoted in full: "setting out the ranks and files is called 陳". |
| 15 | n | style | The transcription prints 問一人耳, and the note silently read it as 間. | Added "(the transcription prints 問一人耳 for 間一人耳)". Zhao Qi has 閒一人耳. |
| 22 | w, l | style | 禮義 was rendered "rites and right". The house rendering, used at mencius-02 and -27, is "the rites and what is right". | Gloss and l changed to the house rendering. |
| 38 (and header) | w, l | style | The speech was cut at Zhu Xi's (句) and closed with "閒：」". A colon announces an explanation, and none follows: the clause is a topic, completed in 39. Mid-sentence cuts close with a comma, as 以長， in 6B.2 (mencius-28). | "閒，」"; l "…of mountain paths,”". The header was updated. |
| 47 | i | style | 禮 was rendered "courtesy between guest and host". The house rendering is "the rites". | "the rites between guest and host" |
| 48 (and header, n) | w | style | 善人 was bound and 信人 beside it left unbound, though they are parallel grades in one sentence. Neither means more than its parts, and the grades 美 大 聖 神 that follow stand alone. | 善人 is unbound (善/a good · 人/man). The note and the header say both are unbound. The 善人 seed key is now unused by the Mencius, which is allowed: the build copies only the keys that are used. |

Counts: major 0, minor 4, style 7.

## Drafter's doubts: decided
- **7B.19 憎 read as 增 (35)**: kept, with no emendation. This is consistent with earlier parts. 傳冩之誤 is Zhu Xi's own judgement on all received copies, not a slip of the Kanripo transcription, and emend.json is only for transcription slips (rule 5b). The precedent is 1A.6, where Zhu Xi's 由當作猶 is read as 猶 in the note and the printed 由 is kept (mencius-01). The pinyin is the same either way (zēng).
- **果 wǒ (14)**: kept. Zhu Xi gives 果説文作婐烏果反 and 果女侍也, and Zhao Qi gives 果侍也. The reading changes the word, so it is stated, under the house rule for reading notes that change the word.
- **介 jiá (39)**: kept. 介音戞 goes with Zhu Xi's sense 倏然之頃 'an instant', which is a different word from the 介 jiè 'firmness' of 7A.28. The note gives both the mark and the sense.
- **38 cut at (句)**: decided as above (comma). The archive really does cut at both (句) marks of 7B.21 and the (句) of 7B.15, and Zhu Xi's comment comes only at the end.
- **善人 / 信人**: decided as above.
- **7B.24 or-emendation (47)**: left open, as Zhu Xi leaves it (或曰者當作否人衍字更詳之). The text is Zhu Xi's own, and the note reports the suggestion.

## Checked and kept
- **Readings**: every mark of Zhu Xi in 7B.1–27 is cited in the notes (script check against the commentary).
  - 陳去聲, 好去聲, 兩去聲 / 賁音奔, 焉於䖍反.
  - 飯上聲, 糗去久反, 茹音汝, 袗之忍反, 果…烏果反 and 間去聲.
  - 好乘食皆去聲 / 見音現, 盛音成, 貉音陌, 介音戞, 追音堆 / 蠡音禮, 與平聲 and 復扶又反.
  - The modern fàn and rú are printed and noted (house rule).
- **Grammar claims**, each true of its line:
  - 不仁哉…也 (predicate first); 以…及…; 是之謂; 彼善於此 (於 of comparison); …者…也; 不如.
  - 何其…也 (fixed); 無 = 毋; 為言 (paronomastic gloss); 未之有也 (pronoun before the verb in a negative).
  - 得乎 (乎 = 於); 非…而能…乎 / 而况…乎; X也者…也; 莫之敢攖.
  - X之於Y也; 可欲之謂善 (之 resuming); 諸 = 之於; 化之之謂 (first 之 the object); 與…辯; 從而.
- **Attributions**:
  - Master Cheng (4, 5, 31, 46, 47, 51, 55, 56), Master Zhang (47, 51, 54, 56), Yin (13, 23, 36, 37, 56, 59), Fan (15, 17), Zou (24) and Feng (41–43), each as Zhu Xi quotes them.
  - "Zhao Qi, quoted by Zhu Xi" (34, 35, 48) matches 趙氏曰.
  - Every Zhao Qi item was checked against KR1h0002_014, including:
    - 冒聞于上帝 / 萬年; 逸書; 簞食壷漿; 虎賁武士爲小臣; 征己之國; 果侍也.
    - 父仇不同天; 論語 其身不正雖令不從; 周達; 子臧季札 / 鄭子公; 象封有庳 / 丹朱商均.
    - 伯夷之清柳下惠之厚; 頑貪; 君子之道三我無能焉; 仕者也 / 理賴也; 武叔之口 / 畎夷; 法度昭昭 / 昏昏.
    - 微蹊 / 為閒有閒也; 棠齊邑也; 馮姓婦名; 命禄; 浩生姓 / 爲政於魯而喜; the six grades; 墨翟兼愛 / 逃者去也; 招罥也; 軍旅三賦.
- **Cross-references**:
  - Analects in house numbering: 13.6 (house card 13.6–7), 14.30, 15.1, 19.24.
  - Mencius: 1A.1, 1A.5, 1B.2, 1B.11, 1B.16, 2B.3, 3A.5 (added), 3B.4, 3B.5, 3B.9, 4A.1, 4A.14, 4A.24–25, 4B.14, 5A.1, 5B.1, 6A.10, 6B.9, 6B.13, 7A.13, 7A.19, 7A.21, 7A.26, 7A.34, 7A.44–46.
  - Odes: Bo Zhou, Mao 26 (the transcription prints 弼風 for 邶風) and Mian, Mao 237.
- **Quotation**: marks balance in every unit, Chinese and English (script check). No marks are in gloss slots.
  - Runs-on are unquoted.
  - The 曰-less answer in 1 is bracketed, and so is the 曰-less question in 49.
  - Words quoted inside a quoted speech or a continuation take 『』 (7, 9, 11, 32, 36).
- **Lines**: the l lines equal the w line breaks in every unit (script check).
- **House renderings**:
  - 仁 humaneness, 義 what is right, 禮 the rites (fixed at 47), 君子 the gentleman, 德 virtue, 道 the Way, 心 the heart, 性 nature.
  - 7B.14 l "the people are most precious", i "the people matter most".
- **Echo checks with no change**:
  - 7B.3 i ("If one took every word of the Documents on trust, one would be better off without them").
  - 7B.14 i ("the ruler weighs least of all").
  - 7B.15 i.
  - 7B.25: l "Having it in oneself — this is called true" is forced by 有諸己之謂信; the i ("To hold that good as one's own in fact") differs. The other grades' i lines are distinct.
- **about.txt**: every summary claim matches the units (7B.1, 2, 3, 4, 5, 6, 7, 8, 14, 15, 16, 21, 23, 24, 25, 26, 27); the 38-chapter count and the half-book note are right. No change.

## Refused / not acted on
- 11 n: Zhao Qi's 若崩厥角犀至地 is paraphrased as "the beasts' horns going to the ground". 犀 is obscure. The paraphrase is a fair hedge, so it is left.
- 38 i "Think of the footways across the hills" adds "Think of". It is an i liberty that marks the cut topic, and it is kept.

## For the glosser (beyond the drafter's lists)
- 儒 (7B.26): do not call it the only occurrence. It also occurs at 3A.5, 儒者之道.
- 禮義 at 7B.12: 'the rites and what is right' (house rendering).
- 善人 is unbound at 7B.25 and needs no Mencius entry from this part. 善 'good (as a grade)' and 人 cover it. 信 'true (as a grade)': Zhu Xi 凡所謂善皆實有之; Zhao Qi 有之於己乃謂人有之.
- 閒 jiān 'among, the space of' in 山徑之蹊閒 (7B.21), where Zhu Xi marks a stop after 閒. Keep it apart from 為閒 'a while' (為間少頃也).
- 介 jiá (7B.21): Zhu Xi 介音戞, 介然倏然之頃也. This is a separate sense from 介 jiè 'firmness' (7A.28). Zhao Qi does not gloss 介.
- 憎 zēng (7B.19): the entry should give Zhu Xi's 'read as 增 to increase' (憎當從土…傳冩之誤), beside 'to hate'.
- 理 'to rely on' (7B.19): Zhao Qi via Zhu Xi 理賴也, and Zhu Xi compares 無俚 of the Han History.

## Pass 2 — glossary

Glosser wave 10 (67 added, 22 rewritten, 49 published keys broadened; POLY + 兩 乾) was reviewed for mencius-33 and mencius-34 together. This section gives the method, the overall findings and the fixes; mencius-34's section gives only its own. The entries were diffed against the pre-wave seed (/tmp/mg33/glossary_seed.py). Each added, rewritten and broadened entry was read against its tokens in 7B.1–38 for sense, pinyin and classical senses only. All fanqie and 音 readings were worked out and are right: 糗 去久反 qiǔ, 袗 之忍反 zhěn, 果 烏果反 wǒ, 賁 音奔 bēn, 貉 音陌 mò, 追 音堆 duī, 蠡 音禮 lǐ, 兩 去聲 liàng, 間 去聲 jiàn, 介 音戞 jiá, 嘐 火交反 xiāo, 散 素亶反 sǎn, 榱 楚危反 cuī, 獧 音絹 juàn, 莠 音有 yǒu, 藐 音眇 miǎo, 踽 其禹反 jǔ, 閹 音奄 yǎn, 餂 音忝 tiǎn.

Quotations: 188 Chinese runs after "Zhu Xi:", "Zhao Qi:", "Zhao Qi's text writes X:" and "X, quoted by Zhu Xi:" (after the fixes) were matched against the commentary only of source/kanripo KR1h0015 (7B.38 cut at 其旨深哉) and source/witness KR1h0002. Each one was also checked against the commentary of the chapter that the entry cites. All are verbatim and in the right chapter. Every Zhu Xi run with a 曰 before it in the same comment was read in place.

The glosser's doubts:
- 廀: Zhu Xi's comment, as transcribed, prints 慶匿也 (7B.30). The entry quotes Zhao Qi's 廀匿也 and says what Zhu Xi's print has. That is right. Unit 34/3's note gave 廀匿也 as Zhu Xi's; fixed (see mencius-34).
- 蠡 軌 追 兩 (7B.22): the runs are Feng's. The comment opens 追音堆蠡音禮○豐氏曰, and the second comment opens again with 豐氏曰. The plain "Zhu Xi:" labels on 追音堆, 蠡音禮 and 兩去聲 are right, because they come before the ○.
- 間 (7B.7): the print's 問一人耳 for 間一人耳 is a transcription slip; the entry and unit 33/15 both say so. Kept.
- 仞: 'seven in others'' had no Mencius source, so it was dropped. The entry now gives eight chi on Zhao Qi's word.
- 茹: 音汝 gives rǔ. The entry prints the modern rú and says so, like 飯 and 施 elsewhere and unit 33/14. Kept.
- Unsourced senses: 乾 肢 逐 軀 騁 旋 攘 平 然 蔡 虛 are plain senses of plain words, and each is right for its use. Kept without a source. 力 'labour' is now sourced (Zhao Qi: 力役民負荷斯養之役也). 草 'wild greens' only restated 'grass', so it was trimmed.
- 戰 'to make fight' (戰之, 7B.1; Zhu Xi 使之戰鬬) and 然 as a suffix ('-ly', 巍巍然, 嘐嘐然) add something real. The published entries have only 'to fight' and 'so, thus'. Both kept. 寧 'to give peace to' (Zhu Xi 本為安寧汝) was kept for the same reason.

**Restating broadens trimmed.** 10 published keys had additions that only repeated a sense the entry already gives. They go back to their published text:
- 善 'to be better' (that is just 'good' with 於)
- 施 'to spread, bestow' (the entry already has 'to extend, to spread (it) to; to confer')
- 復 'to do again'
- 放 'strayed' (the entry already has 'to let stray', 放心)
- 反 'to go back to' (the entry already has 'to turn back, to return')
- 楊 'Yang Zhu and his teaching' (the entry already has 'Yang, in 楊朱 and 楊氏')
- 革 'armoured' in 革車 (the entry already has 'armour')
- 顧 'to look to' (the entry already has 'to attend to, to care for')
- 交 'ties, dealings' (the entry already has 'to associate with, to deal with')
- 草 'wild greens'

39 broadened keys remain. Every published key's text is an unchanged prefix of its seed entry.

Other fixes (glossary_seed.py, by script /tmp/mgc33/fix.py):

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 俗 | 7B.37 | 流俗者風俗頽靡… labelled "Zhu Xi". It is inside the comment that opens 吕侍講曰 and runs to its end, and unit 34/29 gives it to Lü | "Lü, quoted by Zhu Xi" |
| 亷 | 7B.37 | 非亷潔而似亷潔 labelled "Zhu Xi". It is in the same Lü comment | "Lü, quoted by Zhu Xi" |
| 仞 | 7B.34 | "seven in others'", with no Mencius source | dropped |
| 乎爾 | 7B.38 | "'and yet … then …'" glossed 然而…則…, not 乎爾 | clause dropped |
| 太公望 | 7B.38 | "King Wen's general". He was King Wen's counsellor and King Wu's commander (Zhao Qi's 爲將) | "King Wen's counsellor and King Wu's general" |
| 馮婦 | 7B.23 | "later became a man of service" did not render 善士 or Zhu Xi's 改行為善 | "in the end became a good man of service" |
| 力 | 7B.27 | the new sense had no source | Zhao Qi: 力役民負荷斯養之役也 added |

No unit note in mencius-33 contradicts the glossary. `python3 build_mencius.py mencius-NN --check` passes for NN 01..34 after the fixes.
