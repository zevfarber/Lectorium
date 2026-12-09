# mencius-19 (4B.25–33) — review

Reviewer pass, two passes over all 34 units, about.txt and the mencius-19 entries of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_013.txt, lines 440–560) and Zhao Qi (source/witness/KR1h0002_008.txt, lines 161–293).
Collation redone with difflib (Han characters only, commentary stripped). The non-graphic differences are exactly the
drafter's list: 事/祀上帝 (1), 猶/由是 (12), 由己溺之也 / Zhao 由已溺之 (18), Zhao has no 也 after 良人之所之 (31), 卷四 / 卷第八
(33), and the four emended places (2, 13, 14, 26). No modern translation was opened. 4B.25, 4B.26, 4B.27, 4B.28, 4B.29,
4B.30, 4B.32 and 4B.33 were checked against memory of the familiar English versions. A script confirmed that `w` and
`pas` are unchanged by this review and that the line counts of `l` are unchanged.

`python3 build_mencius.py mencius-19 --check`: every non-glossary gate passes (34 units, 9 passages, 1092 tap-units).
The only failures are missing glossary keys, which belong to the glosser.

## Emendations: all four verified and kept
Units 2 (則故而己矣), 13 (妄人也己矣), 14 (如舜而己矣), 26 (章子己矣): 己 → 已. Zhao Qi reads 巳 (his form of 已) each time
(而巳矣, 也巳矣, 而巳矣, 章子巳矣), and his comment on 26 has 是章子之行巳矣. Each note opens with the exact sentence; count 1 is right.

emend.json: the drafter's indent=1 re-dump was checked against the last saved copy (/tmp/mr17/emend.orig.json, taken
before the mencius-17/18 review). The only differences outside mencius-19/20 are the two mencius-18 `why` texts that the
mencius-18 review rewrote, as its review.md records. `build_mencius.py --check` passes for mencius-01 to mencius-18.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 16 | n | minor | "Analects (6.11)": the house Analects (analects-06.json) numbers 賢哉回也 as 6.9, following Zhu Xi | "(6.9)" |
| 26 | n | minor | "Analects 15.28": the house Analects numbers 衆惡之必察焉 as 15.27 | "15.27" |
| 5 | n | minor | "the King's favourite whom Mencius would not talk with on their mission (2B.6)" was set inside the Zhu Xi attribution. Zhu Xi here says only 右師王驩也 | set off with a dash as the note's own words |
| 24 | n | minor | Zhanguoce story stated from memory. It is accurate: Qi ce 1 (秦假道韓魏以攻齊) has 章子之母啟得罪其父，其父殺之而埋馬棧之下, and Zhang will not rebury her because 臣之父未教而死. But the note set it beside "what the quarrel was" as if it explained the quarrel | kept, made exact, and the note now says the Zhanguoce does not tie the story to this quarrel |
| 30 | i | minor | i made the question the King's purpose ("to see whether…"), but l makes it Chuzi's question to Mencius. Both of Mencius' sentences were also on the shape of a familiar version ("How should I be different…? Even Yao and Shun were the same as other men") | "The King has had men watching you, Master. Is there really something that sets you apart from other men?" / "What would set me apart from other men? Yao and Shun were men like any others." |
| 31 | i | minor | four sentences on a familiar version: "they were always men of wealth and rank", "no one of any note has ever come to this house", "In the whole city no one stopped to talk with him", "She and the concubine railed at their husband and wept together in the courtyard" | "every one of them was rich and great"; "not one great man has ever come to call"; "Nowhere in the city did anyone stand and chat with him"; "Together she and the concubine cursed him, and stood weeping in the middle of the courtyard"; close also reworded ("strutted in from the street, well satisfied with himself") |
| 7 | i | minor | "I wished to keep the rites, and Zi'ao takes it for a slight. Is that not strange?" is close to a familiar version | "I meant only to keep the rites, and Zi'ao counts my keeping them a slight — strange, surely?" |
| about | — | minor | "looks into himself three times": the gentleman turns back on himself twice (必自反 ×2, each followed by its finding). "would have changed places": 易地則皆然 means "in each other's place each would do the same". "he tells the King's spies": Mencius answers Chuzi | "searches himself, and searches again"; "each in the other's place would have done as the other did"; "When the King sends men to spy on him, Mencius tells Chuzi…" |
| 0 | i | style | "hold their nose", a familiar wording; 掩 is "cover", as in l | "cover their nose" |
| 2 | n | style | Zhu Xi quoted as 其已然之跡; the print has 其巳然 | quotation kept, with "printed 其巳然, the same confusion" |
| 3 | i | style | "force their way through" is close to familiar versions of 鑿 | "chisel a way through where none should be cut" |
| 12 | n | style | "so his own text had 由 here too" is stated as fact, but it is an inference from 由與猶同 | "seems to have had"; "the same word either way" |
| 15 | i | style | "passed their own gates three times without going in", a familiar wording | "three times they went by their own gates and never stepped inside" |
| 23 | i | style | "Has Master Zhang done a single one of these?" is on a familiar version | "Is there one of these that Master Zhang has done?" |
| 28 | i | style | "to hold the city": Zisi is in Wei, the state (Zhao Qi 助衞君赴難) | "to defend it" |
| header | comment | style | "turning back on oneself three times" | "again and again" |

Counts: major 0, minor 8, style 8 (16 changes).

## Checked and kept (findings refused or confirmed)
- **Drafter's doubts settled.** 公行子 **háng**: kept. 公行 is the double surname (from the Jin office 公行). The dictionary
  reading is Gōngháng, and Zhu Xi marks none. 矙 **jiàn**: kept. 古莧反 gives jiàn, and 3B.7's 音勘 kàn is a different
  reading of the same character, as the note says (the glossary needs both). 施 **yí** (音迤又音異, modern yí; the
  dictionaries read this line yí 'slantwise') and 施施 **shī shī** (Zhu Xi 如字): both kept. Quotation: 4B.29 (two narrative
  statements unquoted before 孟子曰, the continuation 18–21 unquoted) and 4B.33 (no 孟子曰, Zhu Xi 闕文; story unquoted,
  wife's speeches quoted) are consistent with the house rule and are kept. **東郭 split** 東 | 郭 'the eastern outer wall' is
  right. Zhao Qi 墦閒郭外冢閒 makes it a place, not the surname.
- **Every Zhu Xi / Zhao Qi attribution** re-checked against the sources. Each is true after the fixes, and every
  commentator Zhu Xi quotes is so attributed: Yin ×3, Master Cheng, Kong, Yang, and Zhao Qi in unit 32 (趙氏曰).
- **Polyphones and Zhu Xi's marks** verified against the commentary: 齊側皆反 zhāi, 惡為並去聲, 朝音潮, 恒胡登反, 横去聲 hèng,
  難去聲 nàn, 夫音扶 (14, 24, 26), 食音嗣, 樂音洛, 好養從皆去聲 (養 printed yǎng and noted; 從 zòng), 狠胡懇反 hěn, 為去聲 (26),
  屏必井反, 與去聲 yù, 矙古莧反, 施/墦/施施. Fanqie outcomes are right.
- **Grammar claims**, each true of its line: 之 nominalising + 也 topic (2, 4); 則 marking the condition with no 'if' (0); 所…者;
  為 'because'; 以X為本 / 以X為Y; 有…者; 是…也; 不亦…乎; 所以…者; 以 + object before the verb; X者，人恒Y之; 其…矣 conditional;
  如是其急也 / 如此其忠且敬也 (predicate first); 溺之/飢之 causative; 賢之 (adjective as verb); 盍 = 何不, 諸 = 之乎; 誰與 (question
  word before 與); 有一於是乎 (expects no); 所之 (之 'to go'); 未之知 (pronoun before the verb under negation); 何以…哉.
- **Echo checks with no change:** 4B.28 (i differs throughout; "Shun was a man, and I am a man too" is forced), 4B.29 Yan
  Hui (differs), 4B.26 solstices (differs), 4B.30 the five things (differs), 4B.33 closing judgement (differs).
- **Unit 1** 'not a wicked man': kept. Both commentators gloss 惡人 as 'ugly'.

## Owner decisions
1. Modern readings printed against Zhu Xi's marks, each noted (as earlier parts): 養 yǎng (去聲).
2. Analects citations in Mencius notes follow the house Analects' numbering (Zhu Xi's chapters), not the modern one.

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's NEW KEYS, new-character and "please also note" lists are accurate. Additions and cautions:
- 矙: add **jiàn** 'to peep at, to spy on' (4B.32, 4B.33; Zhu Xi 矙古莧反, 矙竊視也), keeping kàn (3B.7). Make it POLY.
- 施: add **yí** 'aslant, stealthily' (4B.33; Zhu Xi 施音迤又音異, 施邪施而行). Make it POLY. 施施 shī shī is a new key.
- 公行子: háng is confirmed. The entry should say "公行, a double surname, read Gōngháng".
- 惡: add è 'ugly' (惡人, 4B.25; Zhu Xi 醜貌者也).
- 難: add nàn 'to contend with, to take to task' (4B.28; 難去聲; Zhu Xi 不足與之校).
- 屏: add bǐng 'to put away, to send off' (4B.30; 必井反).
- 郭: 'outer wall of a city' (東郭墦閒, 4B.33). The key 東郭 (surname) is not used here, so no entry is needed.
- 果: Zhao Qi glosses 果 as 能 in 4B.32 (果能也), which may be cited beside 'really'.
- 曾子, 武城, 子思, 匡章, 公都子, 王驩/子敖, 顏回, 上帝, 世俗, 幾希: broaden with the 4B citations only where the sense is new.

## Pass 2 — glossary

Glosser wave 6 (69 added, 16 rewritten, 100 broadened; POLY 矙 號 橫) was reviewed for both parts. The entries were diffed against the pre-wave seed (/tmp/mg19/glossary_seed.orig.py): 69 new keys and 116 changed, none removed. Each one was read against its tokens in mencius-19 and mencius-20 for sense, pinyin (Zhu Xi's fanqie and 音 marks where he gives them) and classical sense only. No entry still cites the Analects, and the syllable count of each head matches its key. Every Chinese run after "Zhu Xi:" / "Zhao Qi:" was re-matched against source/kanripo (KR1h0015) and source/witness (KR1h0002), with parentheses, slashes and line breaks stripped. All are verbatim and inside the commentary, not the text. The script also flagged any 曰 between the start of a comment (or its last ○) and the quotation. The 26 hits were all read in place and every one is the commentator's own words: 孟子曰字 in the 闕文 note, 即其事也 closing the 史記 quotation in 5A.2, and Zhao Qi's paraphrases of a speaker. No quotation belongs to another commentator. Every broadened published key keeps its mencius-glossary.json text as an unchanged prefix, and no other published key changed. The unit notes agree with the entries after the fixes below. No note was clearly wrong, so units.py is unchanged. glossary_seed.py was fixed by script (/tmp/mgc19/fix.py).

Glosser's doubts settled (4B part):
- 良人: 'husband, as a wife calls him' was right in substance. Both commentators say only 良人夫也. It now reads "as a wife speaks of him; literally 'the good man'", to match unit 31's note.
- Unquoted dictionary senses: 博 (now "bo (liubo), a board game played with throwing-sticks; gaming", as unit 23's note has it), 蚤 'a flea' and 支 'a branch' are sound classical senses and stand. 施: the first reading is shī. yí is appended and stated on its one use (unit 31 施=yí), and 施施 shī shī is a separate key. Leaving 施 out of POLY is right. 矙 jiàn (古莧反) / kàn (音勘), 橫 hèng (横去聲) and 公行 Gōngháng are right.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 博 | 4B.30 | 'dice-gaming': 博 is liubo, played with throwing-sticks, as unit 23's note says (appended part only) | "bo (liubo), a board game played with throwing-sticks; gaming" |
| 奕 | 4B.30 | quoted 博奕 as 'dice-gaming and weiqi' | 'gaming and weiqi' |
| 良人 | 4B.33 | wording (glosser's doubt) | "as a wife speaks of him; literally 'the good man'" |
| 子敖 | 4B.27 | appended "Mencius' 子敖 in 4B.27" gave no sense | "Zi'ao, the Minister of the Right, as Mencius names him in 4B.27" |
| 屏 | 4B.30 | "(not in the Mencius so far)", a pipeline remark in a reader's entry | removed |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..20 after the fixes.
