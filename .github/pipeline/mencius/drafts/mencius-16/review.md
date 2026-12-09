# mencius-16 (4A.1–9) — review

Reviewer pass, two passes over all 44 units, about.txt and the mencius-16 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_013.txt, lines 13–145) and Zhao Qi (source/witness/KR1h0002_007.txt,
lines 11–152). An earlier review was cut off: units.py was first diffed against HEAD and found unchanged,
so this review starts from the drafter's text. Collation redone with difflib (Han characters only,
commentary stripped): apart from the four emended places, the only non-graphic differences are 是猶惡醉 /
Zhao 是由 (unit 21) and 而後 ×2 / Zhao 然後 (36). Both are noted. Everything else is in the header's
graphic list. No modern translation was opened. 4A.1 (compass and square), 4A.8 (the Canglang song,
自侮/人侮) and 4A.9 (otter and hawk, the three-year mugwort) were checked against memory of the familiar
English versions.

Line check (script): in every unit the lines of `l` equal the `^` breaks + 1, and quotation marks
balance in w, l and i. Each `l` line was read against its stretch of `w`. A script confirmed that the
Chinese of `w` is unchanged by this review (one pinyin marker changed). The reused 2A.4 lines (unit 24
永言配命, unit 37 太甲) match mencius-07's w/l/i word for word. 不忍人之政 matches mencius-08.

`python3 build_mencius.py mencius-16 --check`: every non-glossary gate passes. The only failures are the
missing glossary keys, which belong to the glosser working at the same time.

## Emendations: all four verified and kept
- units 14, 15 而己矣 → 已: Zhao Qi reads 而巳矣 both times (his print's 巳 for 已). Only the final
  particle fits. The note openings are exact. The cross-reference list now includes the 3B
  entries (3B.1, 3B.5, 3B.7–8, 3B.10) in both the note and `why`.
- unit 22 友其仁 → 反: Zhao Qi reads 反其仁, and the parallel 反其智/反其敬 requires it. Zhu Xi's
  comment here reads 反求諸己, and **his comment on the next line** (unit 23) sums up 反其仁反其智反其敬.
  The note and `why` had put both phrases in one comment; both now say which line each comes from.
- unit 36 可失人 → 夫人: Zhu Xi marks 夫音扶 and Zhao Qi reads 夫人必自侮. Verified. One addition: the
  transcription's preceding comment reads 聖人聲入心通無非至理此類見. The commentary as usually printed has
  此類可見, so the stray 可 most likely slipped out of the parenthesis, and 失 is a misreading of 夫. The note
  and `why` now say this, hedged ("as usually printed"), because no second copy of Zhu Xi is in the repo.
  This explains why a two-character print stands for one character.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 31 | w (pinyin) + n + header | major | 靡 in 天命靡常 printed mí. In the sense 'not, none', 靡 is now read mǐ; mí is 'to waste' | `靡=mǐ`; note "靡 mǐ = 無 'not' (now read mǐ in this sense; mí is 'to waste')"; header and NEW KEYS lines |
| 40 | n + header | minor | "獺 tǎ … (Zhu Xi: 獺音闥)" implied that 闥 gives tǎ. 闥 is tà, and the house rule is to say so when we print the modern reading against Zhu Xi's mark | "獺音闥, that is tà; it is now read tǎ" |
| 10 | n + header | minor | "沓 is read tà (Zhu Xi: 徒合反)": 徒合反 (voiced dental, entering tone) gives dá by the regular outcome, not tà | "Zhu Xi marks 沓徒合反, which would regularly give dá; in this word it is now read tà" |
| 36 | n + emend why | minor | the account of the 可失 slip did not explain the extra character | the 可 placed in Zhu Xi's comment (此類可見), see above |
| 22 | n + emend why | minor | 反其仁反其智反其敬 was attributed to the comment on this line. It is in the comment on the next line | corrected |
| 4 | i | minor | "level and plumb-line": w and l have 繩 as a marking line (Zhu Xi 繩所以為直), and "plumb-line" is the familiar version's word | "the level and the marking-line" |
| 25 | i | minor | "the world has its root in the state, the state in the family, and the family in your own self" sits on the familiar version's shape and closing words | "the root of the world lies in the state, the root of the state in the family, and the root of the family in each man's own person" |
| 9 | n | minor | "之 … makes 天之方蹶 a dependent clause" gave no sense of how it depends | "a subordinate clause, the circumstance for the command that follows: 'with Heaven just now overturning (things)'" |
| 11 | n | minor | Zhao Qi made to say the ministers "do not set their lord right": his 不相匡正 is "do not set one another right"; sentence also garbled ("reads the lines of") | "Zhao Qi takes the lines to be about ministers who … do not set one another right (不相匡正)" |
| about | — | minor | "a minister shows his reverence by asking hard things of his lord": the text calls that 恭 'respect' (l/i), and 敬 'reverence' is 陳善閉邪 | "a minister shows respect for his lord by asking hard things of him" |
| about | — | minor | "unlike the conversations of the first three": books 1–3 also have unaddressed sayings (2A.3–9) | "more than of the first three" |
| 7 | n | trivial | "之 between subject and verb" for 國之所存者, where 之 stands before a 所 phrase | "之 joins the subject to the 所 phrase … with 者 closing it" |
| 23 | l | trivial | "Wherever" against w's "(whenever one's) actions" | "Whenever" |
| 14 | n + emend why | trivial | 己/已 cross-reference list stopped at 3A.4 | 3B.1, 3B.5, 3B.7–8, 3B.10 added |

Counts: major 1, minor 10, trivial 3 (14 changes).

Found but not done (no change to `w` beyond pinyin):
| unit | field | sev | what |
|---|---|---|---|
| 31 | w | trivial | 侯/(then) twice: Zhu Xi's gloss is 侯維也, a particle. "(particle)" would match the note, though "then" is a defensible reading of 維 |

## Checked and kept
- **Polyphones against Zhu Xi's marks**: 聞去聲 wèn, 勝平聲 (shēng; modern shèng noted, as 1A.3), 朝音潮,
  辟與闢同 pì, 喪去聲 sàng, 蹶居衛反 guì (k- + 祭 合口 去 = guì, correct), 泄弋制反 yì (correct),
  治人之治平聲 chí / 不治之治去聲 zhì (noted, both printed zhì), 惡去聲 wù, 樂音洛 lè, 强上聲 qiǎng,
  恒胡登反 héng (correct), 女去聲 nǜ, 祼音灌 guàn, 夫音扶 fú, 好去聲 hào, 菑與災同 zāi, 浪音郎 láng,
  走音奏 zòu (modern zǒu noted), 為去聲 wèi (40, 41), 敺與驅同 qū, 爵與雀同 què, 鸇諸延反 zhān (correct),
  王去聲 wàng. 率 shuài, 度 dù, 被 bèi, 削 xuē, 鑒 jiàn, 載 zài, 畜 xù, 將 jiāng (助), 逝 shì, 與 yǔ
  throughout. All correct.
- **Mao numbers** 假樂 249, 板 254, 蕩 255, 文王 235, 桑柔 257: all correct (Zhu Xi and Zhao Qi name
  the poems; the numbers are the standard Mao order, as in earlier parts). Zhao Qi's 嘉樂 title noted.
- **Chuci 漁父** (unit 34): the fisherman does sing the Canglang song there. The claim is true and plainly
  worded. Kept.
- **Every Zhu Xi / Zhao Qi attribution** checked against the sources: Li Lou = Li Zhu and the black pearl,
  秋毫 at a hundred paces; 公輸子 = Ban, son of Duke Zhao "some say"; the twelve pipes named; Fan on
  King Xuan's ox and Emperor Wu of Liang; Cheng on 關雎麟趾; Zou's three section-marks; 君子小人以位而言;
  僥倖而已; Zhao 亡在朝夕; Fan on 責難/陳善/賊; 人倫說見前篇; 幽暗厲虐皆惡諡; Zhao 流于彘/滅於戲;
  麥邱 man and Duke Huan; Lin on the Warring States; 布在方策; Zhao on a hundred li and a hundred years;
  Cheng 學者皆當思其作為; 十萬曰億, 侯維也, Weizi; 難為兄難為弟; 荒淫暴虐; 聲入心通; 簞食壷漿;
  爾近也; Chao Cuo; 獺獱也, 土鸇; 乾久益善; 載辭也. All true.
- **Grammar claims** (未之有也, 此之謂也, 何…之有 object fronting; 諸 = 之於; 焉 = 於之; 之 between
  subject and verb in 4A.3, 4A.9 and unit 39; 謂之; 以 as a verb 'to use'; 已 final like 矣; 為 wéi
  'to make' / wèi 'for'): true of these lines.
- **Echo check**: 4A.1 opening (ours: "sharpest eyes … cleverest hands … true circle"), the Canglang song
  ("runs clear … strings of my cap"), 自侮 (i "has to insult himself before others will"), otter and hawk
  (cleft sentences), 4A.9 "Nothing more." These are not distinctive echoes. Unit 39 i ("as water runs downhill and wild
  animals make for the open country") has the familiar shape, but the Chinese forces the shape and the
  wording differs. Kept.
- House renderings: 仁 humaneness, 義 what is right, 禮 the rites, 道 the Way, 君子 the gentleman (by
  position, per Zhu Xi), 心 the heart, 德 virtue, 不忍人之… "cannot bear (to see) others suffer",
  忠言 "wholehearted words". Correct throughout. 恭/敬 distinguished as respect/reverence within 4A.1.

## Owner decisions
1. 靡 printed mǐ (modern reading for 'not'); the glossary entry must give mǐ (see below).
2. Modern readings printed against Zhu Xi's marks, each noted: 勝 shèng (平聲), 治 zhì (平聲 chí), 走
   zǒu (音奏), 獺 tǎ (音闥 tà), 沓 tà (徒合反 dá). As in earlier parts.
3. The 可失 → 夫 account (a 可 displaced from Zhu Xi's 此類可見) rests on the commentary as usually
   printed, which is not in the repo. It is hedged in the note.

## Glossary notes
(For the glosser. glossary_seed.py not edited.)
- 靡: **mǐ** 'not, there is none' (天命靡常, 4A.7; = 無). Not mí. If mí 'to waste' is also given, put 靡
  in POLY.
- 獺: tǎ 'otter' (4A.9; Zhu Xi 音闥 tà; Zhao Qi 獺獱也).
- 沓 / 沓沓: tà tà 'sluggish, dragging' (4A.1; Zhu Xi 徒合反, 沓沓即泄泄之意). Say that 徒合反 regularly gives dá.
- 蹶: add guì 'to overturn' (天之方蹶, 4A.1; Zhu Xi 居衛反, 顛覆之意; Zhao Qi 動也). The entry's reading is jué, so put
  蹶 in POLY; the token states guì in the meantime.
- 走: add Zhu Xi's 音奏 for 'to run towards' (獸之走壙, 4A.9), printed zǒu.
- 侯: add "a particle, = 維 (侯于周服, 4A.7; Zhu Xi 侯維也)".
- 億: add "a hundred thousand (其麗不億, 4A.7; Zhu Xi 十萬曰億)".
- 幽, 厲: add 'as posthumous names, of the worst kind: King You, King Li of Zhou (名之曰幽厲, 4A.2; Zhu Xi 幽暗厲虐皆惡諡也)'. Neither entry has this sense now.
- The drafter's NEW KEYS list at the end of units.py is otherwise accurate (靡 now mǐ there).
