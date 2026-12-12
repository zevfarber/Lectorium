# mencius-25 (6A.1–6) — review

Reviewer pass. Two passes were made over all 26 units, about.txt and the mencius-25 entries of emend.json, checked against Zhu Xi
(source/kanripo/KR1h0015_015.txt, lines 15–80) and Zhao Qi (source/witness/KR1h0002_011.txt, lines 12–117). The collation was
redone with difflib after graphic normalisation. Once the three emendations are applied, there is no difference from Zhao Qi at
all. No modern translation was opened. 杞柳, 湍水, 生之謂性, 仁內義外, the roast of Qin, 6A.5 and the four hearts of 6A.6 were
checked against memory of the familiar English versions. The Han characters of `w` and `pas` are unchanged. One token was split
(see unit 10).

`python3 build_mencius.py mencius-25 --check`: every non-glossary gate passes (26 units, 6 passages, 849 tap-units). Only
glossary keys are missing.

## Emendations: verified
- **units 0–1 把柳 → 杞柳 (pre-existing, count 2 + 2)**: verified. Siku/Kanripo prints 把柳 at mentions 1, 2, 3 and 5. The fourth
  (戕賊杞柳, unit 1) reads 杞, and Zhu Xi's own comment has the same slip (把柳柜柳). Zhao Qi reads 杞/𣏌 throughout. The emend
  'why' said "the third occurrence already reads 杞", which is wrong, and was corrected (see table).
- **unit 4 摶 → 搏**: kept. Zhu Xi's comment marks 搏補各反 and 為搏激所使, and Zhao Qi's text reads 搏. 摶 'to roll' gives no sense.
- **unit 16 左 → 在**: kept. Zhao Qi reads 在郷人, Zhu Xi's comment reads 鄉人在賓客之位, and the parallel 庸敬在兄 requires 在.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n | minor | "the third occurrence in the next unit already reads 杞" is wrong: it is the second mention in unit 1 (the fourth in all). | Corrected, and Zhu Xi's own 把柳柜柳 slip added. |
| emend.json 25/0 | why | minor | Same miscount ("the third occurrence"). | "the fourth mention, 戕賊杞柳 in the next unit, already reads 杞", plus Zhu Xi's comment slip. |
| 10 | w, l, n | minor | 異於 was bound as one key with the gloss "(they) differ". It is verb + preposition with the object missing (Zhang: intruded; Li: text lost), not a word, and l left 於 untranslated. | Split as 異/(it) differs \| 於，/from (whiteness) —. l: "(It) differs from (whiteness) —". The note says Zhao Qi's 長異於白 supplies the object. The NEW KEYS entry 異於 was withdrawn. |
| 22 | i | minor | "Look at it as it is when it stirs" dropped 情, which l renders as "feelings" (l ↔ i). | "Look at its feelings, which are nature in motion, and it can do good." |
| 3 | i | style | "There is no man who is not good, and no water that does not run down" is the familiar English sentence. | "Among men none fails to be good; among waters none fails to run down." |
| 25 | n | style | "Greater Elegantiae" against the house's "Greater Odes (大雅)" with Mao number. | "the ode 'The Many People' in the Greater Odes (大雅蒸民之篇; Mao 260)". |

Counts: major 0, minor 4, style 2.

## Checked and kept
- **Readings**: 戕 qiāng (音牆 → qiáng; modern printed, noted). 耆 shì (耆與嗜同; stated on every occurrence, since the glossary's
  first reading is qí). 蓰 xǐ (音師; as 3A.4). 識 shí. 長 zhǎng throughout 6A.4–5. 惡 wū (16). 夫 fú. 好 hào. 舍 shě.
- **Grammar claims**, each true of its line: 之 nominalising 人性之無分 / 人性之善也; 生之謂性 (之 before 謂 marking the fronted
  term); 將…也 as the second half of a choice; 以…為…; 何以; 不識 as a polite question; 無有不…; 其…乎.
- **Attributions**: Zhang and Li (10), Lin (12), Fan (17), Master Cheng and Zhang Zai (25) are given as "quoted by Zhu Xi". Every
  Zhao Qi item cited was checked verbatim: 名不害…以題篇, 𣏌柳柜柳也一曰𣏌木名也, 戕猶殘也, 夫歎辭也, 湍者圜也, the hand splashing
  water, 凡物生同類者皆同性, 羽性輕雪性消玉性堅, 長異於白, 楚秦喻逺, 果猶竟也, 庸常也, 隨敬所在而敬之, 湯水雖異名, 若順也,
  夷常也.
- **Unquoted continuations** (4, 7, 19–21, 23–25) and the opening of 15 with no 曰 follow the header rule. Marks balance in every
  unit. The English-only marks in i (6, 24) and i's indirect speech in 18–21 are natural English and agree with l.
- **House renderings**: 性 nature, 仁 humaneness, 義 what is right, 禮 the rites, 心 the heart. The four hearts (惻隠 hurt and pain,
  羞惡 shame and loathing, 是非 approving and rejecting, i "a heart that aches for others / tells right from wrong") are the same
  as 2A.6 in mencius-08. 才 "the stuff" and 情 "feelings" are used consistently in this part and the next.
- **Echo checks with no change:** 6A.1 ("hack and gash the willow"), 6A.2 ("open a way for it on the east"), 6A.3, 6A.4 (the
  roast), 6A.6 ("not smelted into me from outside", "Look for it and you have it") all differ from the familiar wording.
- **Never bowdlerized**: 食色 is "The taste for food and the desire for women".
- **about.txt**: accurate.

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's lists stand, except that **異於 is no longer a key** (unit 10 is now 異 | 於). Additions:
- 異 'to differ', 於 'from', with no object stated (6A.4 異於白馬之白也; Zhao Qi 長異於白; Zhang, quoted by Zhu Xi, 疑衍).
- 杞柳: Zhu Xi 杞柳柜柳 (printed 把柳柜柳); Zhao Qi 𣏌柳柜柳也一曰𣏌木名也.
- 若: Zhao Qi reads 乃若其情 with 若 = 順 'to follow' (若順也), beside Zhu Xi's 乃若發語辭.

## Pass 2 — glossary

Glosser wave 8 (82 added, 26 rewritten, 268 broadened; no POLY change) was reviewed for mencius-25 to mencius-28 together. This section gives the method and the overall findings. The other three parts' sections give only their own fixes. The entries were diffed against the pre-wave seed (/tmp/mg25/glossary_seed.py): 82 new keys and 294 changed, none removed. Each was read against its tokens in parts 25–28 for sense, pinyin and classical senses only. Every pinyin that a unit states (=…) for these keys appears in the entry, and no POLY key is left without a stated reading.

Quotations: 330 Chinese runs after "Zhu Xi:", "Zhao Qi:", "X, quoted by Zhu Xi:" and "Zhu Xi at N.N:" were matched against the commentary only, not the text, of source/kanripo (KR1h0015) and source/witness (KR1h0002). Page breaks, slashes and parentheses were stripped. All of them are verbatim. Each run was also checked against the commentary of the chapter the entry cites; both editions were split into chapters 6A.1–6B.4 by script. Four were cited to the wrong chapter (若, 牙, 萌, 公都子; fixed). Every Zhu Xi run with a 曰 before it in the comment was read in place:
- 6A.7: 在物為理處物為義 is rightly given to Master Cheng. 孟子言人心無不悦理義者 falls between 程子曰 and 程子又曰 and is Zhu Xi's own. 榖食曰豢 comes before Cheng and is Zhu Xi's.
- 6B.2: 曹交曹君之弟也 and 6B.4: 學士年長者故謂之先生 are rightly "Zhao Qi, quoted by Zhu Xi". 説音税, which follows the 6B.4 quotation, is Zhu Xi's own reading mark. 二行並去聲 (6B.2) comes after the Yang (楊氏) quotation and is Zhu Xi's.
- 荑音蹄, 稗蒲賣反, 彀古候反, 牼口莖反 and 蘖五割反 follow a quotation that closes the previous chapter's comment and are Zhu Xi's own.
- Zhao Qi's 孟子曰… runs (分, 炙 耆炙同等情, 公孫丑 公孫丑曰凱風…, 兵, 軻) are inside his own paraphrase, so they are his words. No entry gives Zhao Qi's text of Mencius as his comment.

Statements about what a print has were checked: 筭 and 辯 (Zhao Qi's text), 把柳 / 梁 / 摶 (emend.json), 奕, 弼風, 㣲. One was false: the 徳 entry cited a 慈孝之徳 in Zhu Xi, but his 6A.6 comment reads 慈孝之心 (fixed, see mencius-27). Every broadened published key keeps its mencius-glossary.json text as an unchanged prefix, before and after the fixes. The long entries (惡, 食, 亡, 為, 與, 射) still read as one sense per clause, each with its reading and citation. glossary_seed.py was fixed by script (/tmp/mgc25/fix.py, 16 entries). One unit note was fixed (mencius-27).

Glosser's doubts settled:
- 適 (6A.14): Zhu Xi has no gloss on the word, but his paraphrase reads 不但為尺寸之膚而已. The unit note's "Zhu Xi reads it as 但" overstated this and was reworded (see mencius-27). The entry now cites the paraphrase beside Zhao Qi's 豈但.
- 微子: the rewrite is right to drop "elder half-brother". 6A.6 makes him Zhou's uncle, and Zhu Xi doubts the text because the Documents call him 商王元子. The Chinese quotation alone did not say this, so the entry now says it in English (fixed here).
- 先 / 迎: 先去聲 (the old xiàn) and 迎去聲 (the old yìng) are cited as old readings, with the modern xiān / yíng printed. This agrees with units 28/12 and 28/2. Kept.
- 説: shuì first is right. 説 is not published, and every token in 6B.4 is shuì. Kept.
- 豢: the 4B.3 phrase is from Kong's (孔氏) words in Zhu Xi's comment, not from Mencius' text. The citation "(豢養 'to rear', 4B.3)" made it look like the text, so it is now labelled "Kong (孔氏), quoted by Zhu Xi at 4B.3" (see mencius-26).
- 射 食亦反 giving shí: right (食亦切, entering tone). It agrees with units 26/14 and 28/17.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 長 | 6A.4 | appended part: "Zhu Xi: 長上聲, 6A.5", but Zhu Xi marks it at 6A.4 itself | "Zhu Xi: 長上聲下同" |
| 公都子 | 6A.5–6 | appended part: 此皆季子問公都子答 (6A.5) was placed after the 6A.6 clause | moved after the 6A.5 clause |
| 微子 | 6A.6 | rewrite: gave Zhu Xi's doubt only in Chinese and called him only "a kinsman" | says in English that the text makes him Zhou's uncle and that Zhu Xi suspects a wrong character; quotation kept |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..28 after the fixes.
