# mencius-06 (2A.1) — review

Reviewer pass, two passes over all 13 units, about.txt and emend.json, against Zhu Xi
(source/kanripo/KR1h0015_011.txt, lines 13–55) and Zhao Qi (source/witness/KR1h0002_003.txt, lines 11–63).
No modern translation opened.

`python3 build_mencius.py mencius-06 --check`: every non-glossary gate passes. The only failures are
missing glossary keys and entries (35 keys), which belong to the glosser working at the same time.

## Collation and emendations
- Re-collated all 510 characters against Zhao Qi with difflib (scratch script in /tmp/rev-mencius-06/).
  13 differences, all graphic: 已/巳, 曽/曾, 為/爲 ×7, 㣲/微 ×2, 乘/乗 ×2, 疏/䟽. This matches the drafter's
  list. No sense-changing variant, no transcription slip. emend.json has no mencius-06 entry, and none is
  needed. 而已矣 (unit 1) is printed correctly.

## Drafter's flags: verified
- **何曾 zēng**: correct. Zhu Xi: 曽並音増 ('both 曽 read 增') and 曾之言則也. Zhao Qi: 何曾猶何乃也. céng
  'once' would be wrong. Both occurrences state =zēng.
- **許 = 期**: Zhu Xi 許猶期也; Zhao Qi 許猶興也 (如使夫子得當仕路於齊…管夷吾晏嬰之功寧可復興乎). The note
  gives both exactly. l "be looked for" and i "could we hope to see again" agree with Zhu Xi.
- **Binding**: 吾子 is a fixed polite pronoun. 鎡基 is one word (Zhu Xi 田器也). 夏后 is a dynastic name (夏后氏;
  the seed's 后 entry already cites it). Bind all three. 王子 'the king's son' before 比干 means what its parts
  mean. 置郵 has separate glosses from Zhu Xi (置驛也郵馹也), and the l/i translate it as two things. Leave
  both unbound. The X然 adverbs (蹵然, 艴然) are bound, as 油然, 沛然 and 填然 are in mencius-01.
- **Wei Zhong as the Viscount of Wei's younger brother**: neither commentator says this. Zhao Qi says only
  that Wei Zhong and Jiao Ge were good ministers (微仲膠鬲皆良臣也). The relation comes from the Shiji (宋微子世家:
  微子開卒，立其弟衍，是為微仲). The note now attributes it to the Shiji and says the commentators are silent.
- **事半功倍 from this line**: no commentary says so, but it is the standard dictionary source of the set
  phrase. The note was softened from "the source of" to "Later usage compressed the line into the set
  phrase …".
- Other historical claims checked: Jiao Ge again in 6B.15 (correct in our count; 6B.9–16 part). Yanzi
  with Duke Jing in 1B.4 (correct). Duke Huan 685–643 BC. Viscount of Wei, Zhou's elder half-brother (庶兄),
  and Bi Gan and the Viscount of Ji, Zhou's uncles (Zhu Xi on Analects 18.1: 諸父), as the seed's 微子,
  比干 and 箕子 entries say. King Wen died at 97 (Zhu Xi). Seven generations from Wu Ding to Zhou (Zhu Xi).
  The Yang Shi paraphrase in unit 2 was checked clause by clause against 楊氏曰…故不道管仲之事 and is accurate.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n | minor | Zhao Qi's comment on Gongsun Chou was turned into a causal claim ("— which is why he asks this"). Zhao says that his question about Guan and Yan is like Zilu's asking about government in the Analects (問管晏之功猶論語子路問政) | stated as Zhao says it |
| 7 | n | minor | Zhao Qi on 當 misreported: "so it 'cannot be matched' with the present". Zhao says only 文王之時難為功故言何可當也 | quoted, with "how could (it) be matched" |
| 7 | n | minor | Wei Zhong "traditionally his younger brother" had no source (drafter's flag) | "his younger brother by the Shiji's account (neither commentator says who he was)" |
| 7 | w, l | minor | 又 glossed "again", and l "again there were …" reads as a repetition in English. 又 adds a further point, and i already has "besides" | token "besides"; l "besides, there were …" |
| 7 | w | trivial | 王 in 王子比干 had no stated reading in a chapter where 王 is otherwise wàng (units 5, 6, 9) | =wáng |
| 9 | w | minor | 矣 in 地不改辟矣 / 民不改聚矣 glossed "(needed)". 矣 is the final particle, and "need" is not in it | "(final)" ×2 |
| 12 | n | minor | 事半功倍 "the source of": an unsourced claim (drafter's flag) | softened (see above) |
| header | comment | trivial | NEW KEYS line for 㣲仲 repeated the unsourced claim | Zhao Qi's 良臣 + "by the Shiji's account" |

No major findings. about.txt was checked and left unchanged: every claim in it is true of the chapter.

## Checked and found correct (no change)
- Polyphones: every occurrence of 齊, 當, 與, 曾/曽, 比, 予, 行, 為, 王 (wàng), 易, 難, 朝, 去, 相 (xiāng/xiàng in
  相與輔相, following Zhu Xi's 輔相之相去聲), 乘 (chéng / shèng), 盛, 辟, 食, 飲 and 傳 states its reading, and
  each reading agrees with Zhu Xi's marks. 復 fù and 王 are not in POLY.
- House renderings: 霸 "hegemon"; 王道 "the kingly way"; 仁政 "humane government"; 天下 "all under Heaven"; 夫子
  "Master"; 弟子 "your disciple"; 萬乘 "ten thousand chariots". All match mencius-01–04.
- Quotation marks: the speech runs on unquoted after unit 2 and after unit 7, with 『』 / ‘ ’ inside. This is
  consistent with the header and with mencius-04's practice.
- Echoes: the famous lines were checked from memory (turning over the hand; half the work, double the
  achievement; virtue faster than the relay posts; released from hanging upside down; cocks and dogs to
  the four borders; every foot of land). None reproduces a distinctive phrasing of a well-known
  translation. The cocks-and-dogs line is close to everyone's because the Chinese is literal.

## Refused findings / owner decisions
- 由湯至於武丁: l "up to", i "down to". Both are good English for a span of time, so this was left.
- 天下 tokens carry no =pinyin, though the header says every bound compound states it. The build takes the
  key's pinyin, and earlier parts do the same. Left.
- The unit 2 note is long because of the Yang Shi paraphrase. It is accurate and explains why Guan Zhong is
  "low", so it was kept. The owner may trim it.
- Owner: the Wei Zhong note now cites the Shiji, which is outside the two commentaries. Cut the clause if
  only Zhu Xi and Zhao Qi may be cited. The same applies to the 事半功倍 sentence.

## Glossary fixes
The glosser had not yet written this part's keys when the review was done. These are full entries for the
keys whose facts were checked here; anything else is the glosser's.
- 曾: zēng — Zeng, a surname (曾子, 曾西); zēng 'then, after all' in a question (何曾 'why then', 2A.1; Zhu Xi: 曾之言則也, 曽並音増; Zhao Qi: 何曾猶何乃也); zēng 'can it be that…?' (rhetorical 曾…乎); read céng 'once, ever', and céng 'actually, after all' (Zhu Xi: = 嘗)
- 曽: zēng — the edition's form of 曾: in 爾何曽比予於是, 'then' (2A.1; Zhu Xi: 曽並音増); in the name 曽子; see 曾
- 許: xǔ — to grant, to allow, to approve; to promise; to look forward to, to count on (可復許乎, 2A.1; Zhu Xi: 許猶期也; Zhao Qi reads 許猶興也 'to rise again')
- 曾西: zēng xī — Zeng Xi, grandson of Master Zeng 曾子 (Zhu Xi and Zhao Qi: 曾子之孫); he would not be compared with Guan Zhong (2A.1)
- 先子: xiān zǐ — one's late forebear; usually one's late father, but in 2A.1 Master Zeng, Zeng Xi's grandfather (Zhu Xi: 先子曾子也)
- 吾子: wú zǐ — you, sir (polite address between equals; literally 'my master')
- 㣲仲: wēi zhòng — Wei Zhong, one of the worthy men who served Zhou 紂, the last Shang king (2A.1; Zhao Qi: 良臣, not counted among the three humane men); by the Shiji's account the Viscount of Wei's younger brother. 㣲 is the edition's form of 微
- 武丁: wǔ dīng — Wu Ding, a Shang king, seven generations before Zhou 紂 (Zhu Xi: 自武丁至紂凡七世); Zhao Qi: 武丁高宗也, Gaozong being his temple name
- 膠鬲: jiāo gé — Jiao Ge, a worthy man of Zhou's (紂) time (2A.1; Zhao Qi: 良臣); raised up from among the fish and salt sellers (6B.15). Zhu Xi: 鬲音隔, 又音歴 (gé, also lì)
- 鎡基: zī jī — a hoe, a field tool (Zhu Xi: 鎡音兹, 鎡基田器也; Zhao Qi: 耒耜之屬 'of the plough kind')
- 夏后: xià hòu — the Xia sovereigns, the Xia dynasty (夏后氏); with 殷 and 周 the Three Dynasties
- 置: zhì — to set up, to place; a relay station (置郵, 2A.1; Zhu Xi: 置驛也)
- 郵: yóu — a relay horse, the post (置郵, 2A.1; Zhu Xi: 郵音尤, 郵馹也, 所以傳命也)
- 弟子: dì zǐ — a disciple, a pupil; 'your disciple', a pupil speaking of himself (2A.1); the young (literally 'younger brothers and sons')
- 烈: liè — glory, lustre, a splendid achievement (功烈, 2A.1; Zhu Xi: 烈猶光也); fierce, violent
