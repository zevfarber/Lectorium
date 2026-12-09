# mencius-34 (7B.28–38) — review

Reviewer pass. Two passes were made over all 36 units and about.txt. They were checked against Zhu Xi (KR1h0015_016.txt, 7B.28 to the end of the Mencius and the closing title) and Zhao Qi (KR1h0002_014.txt, 7B.28 to 孟子卷第十四 and his 孟子篇敘, aligned by text). The difflib collation was redone with graphic variants normalized. The non-graphic differences are the drafter's: 夫子/夫予 (3), 穿窬/穿踰 (5, 7) and 萬章/萬子 (28), all noted. There are no emendations, and none are needed. No modern translation was opened. 7B.30, 7B.31, 7B.33, 7B.35 (寡欲) and 7B.37 (鄉原) were checked against memory of the familiar English versions. The Han characters of `w` and `pas` are unchanged: a script compared them with the drafts copied to /tmp/mr33 before any edit.

`python3 build_mencius.py mencius-34 --check`: every non-glossary gate passes (36 units, 11 passages, 1030 tap-units). Only glossary keys are missing.

## The closing title: verified
In Kanripo's file, Zhu Xi's last comment on 7B.38 (with his note on Cheng Hao) is followed by blank lines, a page mark and the title 孟子卷七; the Zhongyong comes next. `archive_mencius.py` sets `END = ('盡心章句下', '則亦無有乎爾')`, and the last lemma of 7B-2 is the 由孔子而來… stretch. So the title is not in the lemma list and can have no unit. Unit 35's note says so. about.txt now says it plainly: "it is not given here, because the archived text this reading is built from ends at Mencius' last words".

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 26, 28, 29 (and header, notes, about) | w, l, i, n | minor | The drafter flagged that 德之賊 "thief of virtue" is the familiar English of this saying (Analects 17.13). The house Analects already renders it l "the despoiler of virtue", i "the ruin of virtue". | Every 賊 is glossed "despoiler". l: "the despoiler of virtue" (26, 28, 29). i: "the ruin of virtue" (26, 28, 29). Notes and the header follow. The note on 賊 cites the house rendering of Analects 17.13. about: "called the ruin of virtue". |
| 27 (and header) | n | minor | "his mark for 踽 is damaged in the transcription" is false. The commentary plainly reads 行去聲踽其禹反閹音奄. | Note: "(Zhu Xi: 踽其禹反; 踽踽獨行不進之貌)". Header: "踽 jǔ (27, in 踽踽 [踽其禹反])". |
| 16 | n | minor | "a Luan of Jin (the name is damaged in the transcription)" is false. Zhao Qi's comment reads 若晉欒黶之類. | "as did Luan Yan of Jin (晉欒黶)" |
| about | — | minor | (a) 7B.30: "a questioner is reminded that the Master … asks nothing about the past". In Zhu Xi's reading, which the units follow, the questioner himself gives the answer (或人自悟其失因言…). "Asks nothing about the past" is not in the text. (b) 7B.31: "carrying what one cannot bear … into everything else, down to speaking or keeping silent only to angle for advantage" read as if angling were part of humaneness. (c) The closing title was said only to be "not part of the reading text", without the reason. | (a) "the man who asks whether Mencius' followers are thieves ends by answering himself: the Master does not chase those who leave or turn away those who come, and takes in whoever comes with a mind to learn". (b) "even into the small dishonesty of speaking, or keeping silent, to fish for advantage". (c) As above. |
| 27 | l | style | The inner 『』 words are the village paragon's (Zhu Xi: 鄉原譏狂者曰…). The i names the speaker ("He is the man who says"), but the l did not. | l "(Mencius) said: “(He says:) ‘Why is (he) so big-talking? …" |
| 3 | i | style | "does not chase after those who leave and does not turn away those who come" is close to the familiar English of 往者不追，來者不拒. | "he lets those who leave go without running after them, and no one who comes is sent away" |

Counts: major 0, minor 4, style 2.

## Drafter's doubts: decided
- **Quotation structure of 7B.37** (20, 26, 27):
  - 20: Zhu Xi's 孔子字下當有曰字 is followed. Confucius' words take 『』 and l and i supply 'said'. The colon on 孔子 with no 曰 marks the lost 曰, and the note says so. Kept.
  - 26: Zhu Xi's 萬章又引孔子之言而問也 is followed. Confucius' words open the unit in 「」, then Wan Zhang's own 曰「…」. Kept.
  - 27: three levels, 「『「」』」 / “‘“”’”. They balance (script check), and the third level repeats 「」 as in mencius-02 unit 3, mencius-20 unit 8 and mencius-21 unit 0. Kept, with the speaker named in l (above).
- **散 sǎn (34)**: kept. 散素亶反 gives the rising tone, and the note gives it.
- **踽 jǔ (27)**: kept as the modern reading. Zhu Xi's 其禹反 is cited (not damaged).
- **從 cóng (3), 施 shī (8), 行 xíng (12, 24)**: kept. These are modern readings against Zhu Xi's 去聲 marks, under the house rule that a tone mark modern practice ignores is not followed. 從者 follows mencius 3B.4. Each note says so.

## Checked and kept
- **Readings**: every mark of Zhu Xi in 7B.28–38 is cited (script check against the commentary).
  - 從為去聲, 與平聲, 夫子如字 and 勝平聲.
  - 餂音忝, 施去聲, 舍音捨, 中為行並去聲, 説音税 and 藐音眇.
  - 榱楚危反, 般音盤, 樂音洛, 乘去聲 and 獧音絹.
  - 嘐火交反, 行去聲, 踽其禹反, 閹音奄, 惡去聲, 莠音有 and 散素亶反.
- **Grammar claims**, each true of its line:
  - 死矣 (predicate first); 見殺 (passive 見); 其為人也; 足以…而已矣; 若是乎; 以是為…來與.
  - 所不忍 / 所不為; 不可勝用; 無所往而不; 以言餂之; 性者 / 反之; 中 zhòng; 非以…也; 莫善於.
  - 必也…乎; 豈…哉; 何以是…也; 同乎 / 合乎 (乎 = 於); 由…至於; 有 yòu = 又; 若此其未遠也 (predicate first); 乎爾.
- **Attributions**:
  - Yin (0, 31, 32), Xu (1), Master Cheng (11, 13, 16, 24), Lü (11, 13), Yang (15), Lü the Lecturer (29) and Lin (35), each as Zhu Xi quotes them.
  - "Zhao Qi, quoted by Zhu Xi" (14, 32, 33) matches 趙氏曰.
  - Every Zhao Qi item was checked against KR1h0002_014, including:
    - 和氏之璧 / 隋侯之珠; 甞欲學於孟子; 上宫摟也; his reading of 7B.30 (館人 / 夫予 / 不能保知謙以荅之).
    - 愛 / 不喜爲 (貧賤); 穿牆踰屋; 失言 / 失人; 枚 (= 故) 曰不下帶; 芸治也; 經行也; 仞八尺也; 般大也.
    - 單豹 / 欒黶; 簡大也; 師也僻 / 踸踔; 憾恨也; 有威儀如無所施之貌; 萬子 … 美之者欲以責之也.
    - 伊尹摰也 / 仲虺居薛爲湯左相; 師尚父 / 四臣; 天不欲使我行道也 / 歎而不怨之辭.
- **Cross-references**:
  - Analects in house numbering: 4.8, 5.21, 11.25, 13.21, 15.7, 17.12, 17.13, 17.18, 19.22.
  - Mencius: 1B.13–15, 2A.2, 2A.6, 3A.1–4, 3B.4, 4A.13, 4A.19, 5A.6–7, 7A.1, 7A.19, 7A.22, 7A.30.
- **Quotation**: marks balance in every unit, Chinese and English (script check). No marks are in gloss slots. Wan Zhang's 曰-less questions (21, 23) are bracketed. The continuations 5–7, 9–10, 12–13, 15, 25, 30–31 and 33–35 are unquoted.
- **Lines**: the l lines equal the w line breaks in every unit (script check).
- **House renderings**:
  - 仁 humaneness, 義 what is right, 禮 the rites, 君子 the gentleman, 德 virtue, 道 the Way, 心 the heart, 忠信 wholehearted and true.
  - From the house Analects: 鄉原 the village paragon, 狂 / 獧 the wild / the guarded (13.21).
- **Echo checks with no change**:
  - 7B.31 i ("Carry that over to the things he can bear").
  - 7B.32 i.
  - 7B.33 i ("made their way back to it").
  - 7B.35 i ("no better way to tend the heart than to want little").
  - 7B.37 30 i ("may be taken for").
  - 7B.38 i.

## Refused / not acted on
- 19 l "wild and careless" for 狂簡 differs from the house Analects 5.21 "wild and slight". Both stand. Zhu Xi glosses the Mencius line 志大而畧於事, which "careless (of practical things)" renders, and 狂簡 is not in the house table.
- 22 n: Zhao Qi's 師也僻 is cited with no Analects number. It is Analects 11.17 in house numbering, and adding the number is left to taste.

## For the glosser (beyond the drafter's lists)
- 賊 'a despoiler, one who ruins' (7B.37 ×3; house Analects 17.13). Do not use 'thief' as the gloss's lead sense.
- 踽 jǔ: Zhu Xi 踽其禹反 (legible; not "damaged").
- 欒黶 Luan Yan of Jin, in Zhao Qi's comment on 7B.35, if the glosser cites it under 存.
- 原 yuàn = 愿 (7B.37): Zhu Xi 原與愿同, 荀子原慤字皆讀作愿. 原人 'an honest man'.
- 夫子 fū zǐ at 7B.30: Zhu Xi 夫子如字, against the old 夫予 (Zhao Qi's text).
- 廀 sōu = 廋 'to hide': Zhu Xi 廀匿也; Zhao Qi 廀匿也.
- 餂 tiǎn: Zhu Xi 餂探取之也; Zhao Qi 餂取也.

## Pass 2 — glossary

Reviewed with mencius-33. The method and overall findings are in mencius-33's "Pass 2 — glossary". This section gives only this part's fixes.

| Key / unit | Where | What was wrong | Done |
|---|---|---|---|
| unit 3, n | 7B.30 | the note gave 廀匿也 as Zhu Xi's. It is Zhao Qi's. Zhu Xi's comment, as transcribed, prints 慶匿也. The note in "For the glosser" above has the same slip | note fixed by script: "(Zhao Qi: 廀匿也; Zhu Xi's comment says the same, the transcription printing 慶 for 廀): Zhu Xi: your followers…"; the w line was not touched |
| 俗, 亷 | 7B.37 | runs from Lü's comment (吕侍講曰…非亷潔而似亷潔) labelled "Zhu Xi" | "Lü, quoted by Zhu Xi", which agrees with unit 29 |
| 仞 | 7B.34 | unsourced "seven in others'" | dropped; eight chi (Zhao Qi 仞八尺也), as unit 15 has it |
| 乎爾 | 7B.38 | a spurious "'and yet … then …'" clause | dropped |
| 太公望 | 7B.38 | "King Wen's general" | "King Wen's counsellor and King Wu's general" |
| 施 顧 交 楊 放 反 | 7B.26–37 | broadens that only restated the published entry | trimmed to the published text |

Checked and kept: 夫子 (7B.30, Zhu Xi 夫子如字; Zhao Qi's text 夫予), 拒 (Zhao Qi's text 距), 曾皙 / 皙 (the edition's form in 7B.37), 琴張 (Zhao Qi takes him for Zizhang), 舉 and 刺 (Lü), 原 / 鄉原 yuàn, 獧 juàn, 閹 yǎn, 餂 tiǎn, 嘐 xiāo, 榱 cuī, 散 sǎn. Their sources are verbatim and in the right chapter. `--check` passes for 01..34.
