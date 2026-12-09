# mencius-28 (6B.1–4) — review

Reviewer pass. Two passes were made over all 27 units, about.txt and the mencius-28 entry of emend.json, checked against Zhu Xi
(KR1h0015_015.txt, lines 287–354) and Zhao Qi (KR1h0002_012.txt, lines 12–90). The difflib collation was redone. The only
non-graphic difference is 然則 / 則 (11), and it is noted. Zhao Qi's 於音烏 (3) is noted. No modern translation was opened. 6B.1, 6B.2
(人皆可以為堯舜, the great road), 6B.3 (小弁) and 6B.4 (何必曰利) were checked against memory of the familiar English versions.
The Han characters of `w` and `pas` are unchanged.

`python3 build_mencius.py mencius-28 --check`: every non-glossary gate passes (27 units, 4 passages, 823 tap-units). Only
glossary keys are missing.

## Emendation: verified
- **unit 17 已 → 己 (twice)**: kept. 已 'already' gives no sense in 則已談笑 and 則已垂涕泣. 己 'he himself' is the received
  reading. Zhao Qi's print has 已 and 巳, the confusion that runs through that print. The note opens with the required sentence.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 17 | n | minor | 射食亦反 "gives yì 'to shoot at'": the fanqie has a sh- initial and gives an entering-tone shí. | "an entering-tone reading that would give shí; the modern reading is printed, as 6A.9" |
| 26 | i | minor | 何必曰利: i "Why must you talk of profit?" departed from the house i ("Why does Your Majesty have to talk of profit?"), which the note says is "kept here with 'you'". | "Why do you have to talk of profit?" The note now quotes it. |
| 15 | i | minor | "The Way is like a great road … Go home and look for it" is a close echo of the familiar English. | "The Way is like a broad highway: how could it be hard to know? The failing of men is only that they do not seek it. Go back home and seek it there, and you will find more teachers than you can use." |
| 12 | i | style | "The Way of Yao and Shun is nothing but being a good son and a good younger brother" is near the familiar sentence. The house i words are kept. | "All there is to the Way of Yao and Shun is to be a good son and a dutiful younger brother." |
| 11 | i | style | "It is only that he will not do it" follows the familiar shape. | "Why should a man fret that he is not equal to it? What is wrong is that he does not do it." |
| 20 | i | style | "the most filial of sons: at fifty he still longed for his parents" follows the familiar wording. | "How complete was Shun's filial devotion! At fifty he still pined for his parents." |
| 15 | n | style | Zhu Xi's 孔子餘力學文之意 was given without its source. | "(Analects 1.6)" added (house numbering: 行有餘力則以學文). |
| 16 (and NEW KEYS) | n | style | "Lesser Elegantiae" against the house's "Lesser Odes" with Mao number. | "an ode of the Lesser Odes (小雅; Mao 197)" |
| 18 | n | style | "Zhu Xi writes 弼風 for 邶風, the transcription's slip" both blamed Zhu Xi and called it a slip. | "(邶風; Mao 32; Zhu Xi's comment as transcribed reads 弼風, a slip)" |

Counts: major 0, minor 3, style 6.

## Checked and kept
- **Readings (drafter's doubts)**: 迎 yíng (迎去聲 → yìng; modern printed, noted). 揣 chuǎi (初委反 → chuǐ; noted). 翅 chì (= 啻,
  施智反 → shì; the modern reading of 啻 printed, noted). 摟 lōu (音婁 → lóu; noted). 先 xiān (先去聲; noted). 行 xíng for the noun
  (二行並去聲; noted). 關 wān (闗與彎同; stated against the glossary's guān). 王 wàng (王去聲). 任 rén / rèn. 勝 shēng (勝平聲). 見
  xiàn (見音現, 14). 於 yú (於如字, with Zhao Qi's wū noted). 弁 pán (音盤). 磯 jī. 牼 kēng. 説 shuì. These follow the house rule:
  the modern reading, with the note giving the old one where Zhu Xi marks it.
- **Grammar claims**, each true of its line: 孰重; 必…乎; 豈謂…之謂哉; 奚翅 (= 何但); 將…乎; 有諸 (諸 = 之乎); 奚有於是; 以…為患;
  所不能 / 所不為; 何之 (question word before the verb); 未之有也 (pronoun object before the verb in a negative); 然而.
- **Unquoted utterances**: the man of Ren's second question (1) and Cao Jiao's words (9–10) have no 曰 and are named in brackets.
  Continuations of Mencius are unquoted. 『』 is used for the answer Wuluzi is to give (7) and for Confucius (20). Marks balance. i's
  ‘profit’ in 26 (l only) is a quoted word.
- **Attributions**: Zhao Qi quoted by Zhu Xi (8, 20, 22), Chen and Yang (12), Xu (24). Every Zhao Qi item was checked: 任人難屋廬子,
  於音烏歎辭也, 岑樓山之銳嶺者, 翅辭也, 曹君之弟, 人皆有仁義之心, 交亦長, 一小雛, 百鈞三千斤, 弟順也, 堯服衣服不踰禮, 備門徒,
  伯奇之詩, 固陋也, 髙子年長, 戚親也, 凱風亦孝子之詩, 愈益也, 磯激也, 學士年長者, 孟子敬宋牼自稱其名, 興兵之不利.
- **Odes' titles**: Xiao Pan 'The Little Rook' (弁 = 鸒) and Kai Feng 'The Gentle Wind', each with its section. Zhu Xi's
  (宜臼's tutor) and Zhao Qi's (伯奇) accounts of Xiao Pan are both given.
- **House renderings**: 仁義 humaneness and what is right; 孝 / 弟 i "a good son / a dutiful younger brother"; l "filial
  devotion and deference".
- **Never bowdlerized**: "drag off the daughter of the house" and "sex" are kept.
- **about.txt**: accurate.

## Glossary notes (for the glosser)
The drafter's lists stand. Additions:
- 射: do not cite 食亦反 as giving yì.
- 號 hào 'a watchword, the name one proclaims' (6B.4 先生之號則不可).
- 叟 'old man, sir' (6B.3 髙叟; Zhao Qi: 髙子年長).
- 髙子: broaden for 6B.3. Zhu Xi says only 齊人, and Zhao Qi says he was older than Mencius. Do not call him a disciple there.
- 小弁 / 凱風: Lesser Odes, Mao 197 / Airs of Bei, Mao 32.

## Pass 2 — glossary

Glosser wave 8 was reviewed for mencius-25 to mencius-28 together. The method and overall findings are in mencius-25/review.md, "Pass 2 — glossary". The published prefixes are intact, and the fixes touch only appended or unpublished text. The notes asked for here (射 not yì, 號 hào, 叟, 髙子 not a disciple in 6B.3, 小弁 / 凱風 with their Mao numbers) are all in the entries. 先 / 迎 (old departing tone, modern reading printed) agree with units 12 and 2. 説 shuì agrees with units 23–26. units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 樂 | 6B.4 | appended part: "樂罷三軍之師 (6B.4)" was a garbled string not in the text, with no sense | "lè 'to delight in' (是三軍之士樂罷而悦於利也 …, 6B.4; Zhu Xi: 樂音洛下同)" |
| 行 | 6B.2 | appended part gave xìng 'conduct', but unit 13 prints xíng and says the modern reading is printed | "'conduct, deeds', the second 行 in 行堯之行 (…; Zhu Xi: 二行並去聲, the old xìng; the modern xíng is printed)" |
| 交 | 6B.2 | Cao Jiao naming himself 交 (units 9, 14) had no sense in the entry | adds "Jiao, the personal name of Cao Jiao 曹交, used by him of himself (交聞文王十尺 …, 6B.2)" |
| 摟 | 6B.1 | Zhu Xi's 摟音婁 (lóu) was given without the remark that unit 7's note makes | adds "which gives lóu, the modern lōu being printed" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..28 after the fixes.
