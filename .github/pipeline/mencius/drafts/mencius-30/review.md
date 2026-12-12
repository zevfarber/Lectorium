# mencius-30 (6B.9–16) — review

Reviewer pass. Two passes were made over all 34 units and about.txt, checked against Zhu Xi (KR1h0015_015.txt, lines
440–520) and Zhao Qi (KR1h0002_012.txt, lines 218–314). The difflib collation was redone with commentary stripped. The
non-graphic differences are exactly the drafter's: 萬室之邑 (5), 智慮 (16), 孟子卷第十二 (33). All are noted. There are no
emendations. No modern translation was opened. 6B.15 (天將降大任 … 生於憂患而死於安樂), 6B.9, 6B.13 and 6B.16 were checked against
memory of the familiar English versions. The Han characters of `w` and `pas` are unchanged (verified by script), and no token
boundary moved.

`python3 build_mencius.py mencius-30 --check`: every non-glossary gate passes. Only glossary keys are missing.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 28 | i, l, w | minor | 天將降大任: i "wear his frame out with toil … throw into confusion whatever he sets out to do; by these it rouses his heart, tempers his nature" was close to the familiar English, and l/w "confound" was Legge's verb. | i: "So when Heaven means to lay a great charge on a man, it first embitters his heart and his purpose, wears his sinews and bones down with toil, lets hunger waste his body, leaves him empty-handed and in want, and makes everything he sets about go wrong. By all this it stirs his heart, steels his nature and builds up in him the powers he lacked." w/l: 亂 "(and) throw into disorder". |
| 16 | w, l, n | minor | 多聞識 was read zhì "heard much and retained". Zhu Xi marks no reading. He never marks 識音志 anywhere in his Mencius, and his 知去聲 in the same line shows he marks what he means. The plain reading is shí. | 識=shí "(and) knowledge"; l "Has (he) much learning and knowledge?"; the note gives shí and says zhì is also read. |
| 1 | w, l, n | minor | 强戰 "to force war" was English that does not work, and it was not aligned with the published 4A.14 (為之强戰, qiǎng "to make war by force"). | 强=qiǎng/by force \| 戰/to make war; l "seek to make war by force for him". The note cites 4A.14. qiǎng is kept, as in 4A.14. |
| 9 | n | minor | Zhao Qi's small Jie was given as "one who would tax beyond one in ten". He says 子為小桀, Bai Gui himself. | "you (子), Bai Gui, if you would tax beyond one in ten, a small Jie". |
| 22 | n | minor | Zhao Qi's reading of 人將曰訑訑 (人 = the smug man himself: 其人將曰訑訑賤佗人之言) was missing. It was also not noted that Zhu Xi's gloss is Zhao Qi's words. | Both added. The text's reading (other men mimicking him) is stated. |
| about | — | minor | "the fish market" mixed Jiao Ge's fish and salt with Baili Xi's market. | "the fish and salt trade, the prison and the market". |
| 27 | i | style | "Guan Yiwu from the hands of the jailer" echoes the familiar "from the hands of the prison officer". | "Guan Yiwu out of prison". |
| 2 | i | style | "he could not hold it for a single morning" is the familiar wording. | "he could not keep his seat in it from one morning to the next" (Zhao Qi: 不能自安一朝之閒居其位). |
| 4 | n | style | The glossary's hé reading was called "the badger". The entry says raccoon-dog. | "the raccoon-dog". |

Counts: major 0, minor 6, style 3.

## Refused / kept against the drafter's doubts
- **强 qiǎng vs qiáng (1)**: qiǎng is kept. Zhu Xi marks nothing either here or in 4A.14. The published 4A.14 prints qiǎng
  "by force", and changing one occurrence would split the two.
- **6B.9 unquoted second boast (1)**: kept. A quotation mark cannot open a unit, and l and i name the speakers in brackets.
  This is the same practice as mencius-28 units 1 and 9–10.
- **6B.13 訑訑 quotation (22)**: kept as 人將曰：『訑訑，予既已知之矣。』 (Zhu Xi: 訑訑 the man's smug look; men mimic it). The
  alternative (Zhao Qi: the man himself speaks) is now in the note. Nesting a second quotation inside the unquoted
  continuation would only add marks.
- **好 hào (18–22)**: right. Zhu Xi 好去聲下同, 'to love'.
- **6B.15 l / 生於憂患而死於安樂 (31)**: l "lives from care and trouble and dies from ease and delight" and i "it is worry and
  hardship that keep us alive, and comfort and pleasure that are the death of us" are not the familiar wording. Kept.
- **6B.15 (29) "as a rule"**: kept. It is forced by 恒 (Zhu Xi 大率).

## Checked and kept
- **Readings**: 辟 pì (辟與闢同), 鄉 xiàng (鄉與向同), 貉 mò (貉音貊), 夫 fú (夫音扶), 治 zhì, 惡 wù (13) / wū (14, 惡平聲), 亮
  liàng = 諒, 知 zhì (知去聲), 訑 yí (訑音移), 説 yuè (説音悦), 拂 fú (拂戾也) / bì (拂與弼同), 曾 zēng (曾與增同), 衡 héng (衡與横同), 樂 lè
  (樂音洛), 洚 jiàng, 朝 zhāo, 屑 xiè. All are as marked.
- **Grammar claims**, each true of its line: 惡乎 (question word before 乎); 奚為 (question word before the preposition);
  其為人也; 如之何其可也; 以…為…; 者 gathering the condition (30); 也者 as topic (32); 之 in 不屑之教誨 (Zhu Xi's 所謂不屑之教誨); 然後
  / 而後; 行 taken with what follows (Zhao Qi 所行不從).
- **Speakers**: 5 Bai Gui answers (Zhao Qi 白圭曰). 16, 17 and 19 are Gongsun Chou (Zhu Xi 丑問也). 26 is the lord's words.
- **Quotation**: marks balance in every unit, Chinese and English. There are no marks in gloss slots. Lines of t = lines of l.
- **Attributions**: Lin (3), Zhao Qi quoted by Zhu Xi (10), Master Cheng (28), Yin (31, 32). Zhu Xi's 5B.4 categories (24–26)
  are right. Analects 12.7 (民無信不立, from Zhao Qi's 章指) is in house numbering. Every Zhao Qi item was checked: 侵鄰國 /
  重賦斂, 連諸侯以戰, 不能自安一朝, 丹名圭字, 大貉小貉, 四海為溝壑, 亮信也 and 履信思順, 樂正子克, 陳臻, 士獄官也, 亡虞適秦隱於都市, 屈原 / 寗戚,
  驕慢荒忽, 死亡也, 不絜其人之行, 卷第十二.
- **House renderings**: humaneness, the gentleman, the Way, good faith (亮 = 信), the heart, (human) nature.
- **about.txt**: otherwise accurate.

## Glossary notes (for the glosser)
The drafter's lists stand, with these corrections:
- 識: **shí** 'knowledge' in 多聞識 (6B.13). Do not enter it under zhì 'to remember' for this line. Note that Zhu Xi marks no
  reading.
- 强: qiǎng 'by force' in 强戰 (6B.9, as 4A.14).
- 貉: mò (貉音貊) 'the Mo, a northern people' (6B.10). Keep the entry's hé 'raccoon-dog' first.
- 訑: yí, 訑訑 'smug' (Zhu Xi and Zhao Qi: 自足其智不嗜善言之貌). Give Zhao Qi's reading of 人 as the smug man himself.
- 士: 'the prison officer' (6B.15; Zhao Qi 士獄官也).
- 拂: fú 'to thwart' (拂戾也) and bì = 弼 (拂與弼同). The drafter suggests adding 拂 to POLY. That is the glosser's call, not
  made here.
- 好: hào 'to love' (6B.13, 好去聲下同).

## Pass 2 — glossary

Glosser wave 9 was reviewed for mencius-29 to mencius-32 together. The method, the glosser's doubts and the list of 136 restating broadens that were trimmed back to their published text are in mencius-29/review.md, "Pass 2 — glossary". The notes on 貉 mò, 拂 fú / bì, 訑 and 識 shí agree with the entries. units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 君子 | 6B.6–14 | appended part: "in 6B.6 (… 6B.6); in 6B.8 … (6B.8)", 'a gentleman', 'the gentlemen of old' only repeated the entry, with the citation given twice | only 'gentlemen in office' (無君子, 6B.10; Zhu Xi: 無百官有司是無君子) kept |
| 知 | 6B.13 | zhī 'to know' (予既已知之矣) repeated the entry | dropped |
| 性 | 6B.15, 7A.1 | "(human) nature (忍性 …)" repeated the entry. Zhu Xi's point that 性 here means the endowment and the appetites was given only in Chinese. "in 7A.1 (Zhu Xi: …)" gave no sense | "one's endowment and appetites (忍性 …)"; "the pattern the heart holds (知其性, 7A.1; …)" |
| 良 | 6B.9, 7A.15 | "(良能 良知, 7A.15; Zhu Xi: …)" gave no sense | "'had without learning' in 良能 and 良知 (7A.15; Zhu Xi: 良者本然之善也)" |
| 愈 / 慮 / 體 | 6B.11–15, 7A.15–39 | the same sense repeated in two clauses | merged |
| 饔 / 飱 | 6B.10 | "yōng — a meal", "sūn — a supper" repeated the entries | "in 饔飱, the meals given to guests (Zhu Xi: 饔飱以飲食饋客之禮也)" |
| 面 / 善 / 畝 / 陳子 | 6B.13–15 | each repeated a sense already given before adding the new one | only the new part kept ('to the face'; 'good counsel'; 畎畝; Chen Zi's question in 6B.14) |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..32 after the fixes.
