# mencius-12 (3A.4–5) — review

Reviewer pass, two passes over all 23 units, about.txt and the mencius-12 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_012.txt, lines 148–284) and Zhao Qi (source/witness/KR1h0002_005.txt,
lines 151–313). Collation redone with difflib (Han characters only, commentary stripped): the non-graphic
differences are exactly the drafter's list — 而後衣 / Zhao 然後衣 (unit 3), 小人之事 / Zhao 小民之事 (5),
未能或之先 / Zhao 未聞 (11), 什伯 / Zhao 什百 (17), 徐子以告孟子孟子曰 / Zhao without the second 孟子 (20) —
plus the two emended places (塵/廛, 己/已), Zhao's 已 for 己 in 舜…為已憂 (his print's confusion) and his
放勲日 slip. All noted. No modern translation opened; 3A.4 (the division of labour, Yao/Shun/Yu, the
shrike-tongued southerner, one price) and 3A.5 checked against memory of the familiar English versions.

Line check (script): in every unit the lines of `l` equal the `^` breaks + 1, and each `l` line was read
against its stretch of `w`. Every polyphone checked against Zhu Xi's sound notes (衣去聲, 捆音閫, 饔音雍
飱音孫, 惡平聲, 與平聲/去聲, 舍去聲, 食音嗣, 瀹音藥, 濟子禮反, 漯佗合反, 契音薛, 别彼列反, 長放並上聲,
勞來並去聲, 夫音扶, 易去聲, 為易並去聲, 任平聲, 彊上聲, 暴蒲木反, 皜音杲, 鴃古役反, 賈音價, 蓰音師又山綺反,
比必二反, 辟音璧又音闢, 不見之見音現, 匍音蒲匐蒲北反, 蚋音汭, 嘬楚怪反, 泚此禮反, 睨音詣, 為去聲, 虆力追反,
梩力知反, 憮音武, 間如字): every unit states the reading Zhu Xi gives, or prints the modern reading and
says in the note what Zhu Xi's mark is (see owner decisions).

`python3 build_mencius.py mencius-12 --check`: every non-glossary gate passes. The only failures are the
missing glossary keys, which belong to the glosser working at the same time. (During the review the
glosser put 蓋 into POLY, which made unit 21 fail the polyphone gate; I added `=gài` to its two 蓋 tokens.
That adds pinyin only. The Chinese text is unchanged.)

## Emendations — both verified, kept
- unit 0 一塵 → 一廛: Zhao Qi reads 願受一廛, glossed 廛居也. Zhu Xi's own comment has 廛民所居也, which
  shows his text read 廛. 塵 'dust' gives no sense. Verified. The note's opening is exact. The note and the
  `why` said the two characters "differ only below / only in their lower part". That is false: both have
  土 below, and they differ in the middle (鹿 against 里/八). Both now say they look much alike, "with the same
  top and the same 土 below".
- unit 12 不可尚己 → 已: Zhao Qi reads 不可尚已. With Zhu Xi's 尚加也, only the final particle fits the line.
  The cross-references in the `why` (1A.7, 1B.5–6, 2A.4, 2A.7) match the 己/已 entries already in
  emend.json for mencius-02, -04, -07 and -08. Verified, and the note's opening is exact.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n + emend why | minor | "the two characters differ only below / only in their lower part": false, since both end in 土 and differ in the middle | "look much alike, with the same top and the same 土 below" (note); same in `why` |
| 0 | n | minor | "Cheng Yi, whom Zhu Xi quotes": Zhu Xi says only 程子, and the house rendering is "Master Cheng" (mencius-01, -07, -08 …) | "Master Cheng (程子), whom Zhu Xi quotes" |
| 0 | l | minor | "Xu Xing" stood at the end of l line 1, but 許行 opens w line 2 | "There was one who practised the teachings of Shennong:\nXu Xing went from Chu to Teng," |
| 1 | l | minor | "carrying ploughs on their backs", but w glosses 耒 'plough-handles', 耜 '(and) ploughshares' | "carrying plough-handles and ploughshares on their backs" |
| 4 | n | minor | "之 between subject and verb makes the clause the object of the question": the 之-clause is what is asked about, not an object | "turns the clause into a noun phrase, the thing asked about: 'Master Xu's not minding the trouble — how so?'" |
| 6 | n | minor | "which Zhu Xi names from the Tribute of Yu": Zhu Xi lists the nine names without a source (the Tribute of Yu has only 九河; the names are the Erya's) | "which Zhu Xi lists by name" |
| 7 | n | trivial | 有 = 又 is the drafter's reading, and neither commentary gives it | "(neither commentary glosses it)" added |
| 9 | i | minor | "Finding the right man for the world's sake" sits on a famous "to find the right man for the Empire" | "Finding for the world the man it needs is called humaneness. So it is easy to hand the world over to someone, …" |
| 10 | n | trivial | the comparison with Analects 8.19 left out the Analects' 也 after 堯之為君. i's "made himself its match" follows analects-08 (Zhu Xi 猶準也) while the note gives Zhu Xi's 則法也 here | 也 added; "(Zhu Xi here: 則法也; on the Analects he has 猶準也 'to match', which i keeps)" |
| 12 | i | minor | "He was like something washed …": in i the nearest "he" is You Ruo, but Master Zeng is speaking of Confucius | "The Master was like something washed …; so shining white that nothing could be added to it." |
| 13 | i | style | "whose speech twitters like a shrike": a shrike's cry is harsh (Zhu Xi: 惡聲之鳥) | "whose speech grates like a shrike's cry" |
| 16 | n | trivial | Zhao Qi's 尺丈 given as "feet and yards" (a 丈 is ten feet) | "length in chi and zhang … size in chi and cun" |
| 17 | i | minor | "That is no way to govern a state." drops 家 and leans on a familiar "How can one govern a state …" | "…: how could a state or a household be kept in order like that?" |
| 20 | n | minor | "匐蒲北反, a reading now given as fú": 蒲北反 gives bó, not fú | "匐蒲北反, that is bó; 匐 is now read fú" |
| 21 | w (pinyin only) | minor | 蓋 joined POLY during the review (gě, the town in 2B.6), so the gate failed | `=gài` on both 蓋; header readings list updated |
| about | — | minor | the summary of 3A.5 stopped before the end: Yi Zhi admits he has been taught | "…; told of this, Yi Zhi owns that he has been taught." |
| about | — | trivial | "(塵 for 廛, 己 for 已)" could be read either way round | "(塵 printed for 廛, 己 for 已)" |

Counts: major 0, minor 12, style 1, trivial 4 (17 changes).

Found but not done (the `w` text is frozen for this review; owner or drafter to decide):
| unit | field | sev | what |
|---|---|---|---|
| 4 | w | trivial | first token `以/(one who) with` repeats the `者，/one who` at the end of the phrase; `以/with` would do |
| 7 | w | trivial | 父子有親，君臣有義，夫婦有别；長幼有序；朋友有信。 mixes commas and semicolons across five parallel clauses; all ； (or all ，) would be consistent |

## Checked and kept (refused or confirmed findings)
- Polyphones read against Zhu Xi throughout. 處 chù 'a dwelling' (unit 0; Zhao Qi 居處), 冠 guàn as a verb
  (unit 3, not marked by either commentary), 伯 bǎi = 百 (17), 場 cháng (12), 差 chā (20) and 間 jiān (22, 如字)
  are right. 蓰 xǐ is the second of Zhu Xi's two readings, and the note gives both. Kept.
- Grammar claims: 奚冠 (question word before the verb), 未能或之先 and 莫之或欺 (pronoun object before the
  verb in a negated sentence), 治於人 / 變於夷 (於 marking the agent of a passive), 子是之學 and 戎狄是膺
  (object fronted and taken up by 之/是), 君哉舜也 (predicate first), 豈…哉, 亦…耳. All true of these lines.
- Every Zhu Xi and Zhao Qi attribution in the notes checked against the sources, including Cheng on the
  Shennong school, 史遷 農家者流, Zhao's 三皇/火正/辛壬癸甲, Zhu Xi on the Han/Ru/Si "recorder's mistake", 天叙有典,
  放勳 as the historians' praise, 心喪三年, Tangong on You Ruo, 秋陽 = Xia 5th–6th months, 斷章取義 on 閟宮,
  陳相又言 / 神農始為市井, 和氏之璧, 巨粗屨也小細屨也, 莊子 on Mohist burial, 遁辭, 書之取譬, 一本, 姑 = 螻蛄,
  籠臿, 本心之明. True.
- Cross-references: Analects 8.18/8.19 against analects-08 (l and i match the published lines); Ode 伐木 =
  Mao 165; 閟宮 = Mao 300; 若保赤子 from the 康誥. True.
- Unit 3's eight exchanges: three of Mencius' questions have no 曰, which is true (織布, 冠乎, 自為之與).
- Unit 18 夷子不來 read as narrative, following Zhao Qi, with the alternative mentioned. Kept.
- Unit 7 i "affection between father and son, what is right between lord and minister …": the shape matches
  the familiar versions, but the Chinese forces it, and the words are the house renderings (義 "what is right",
  信 "good faith"). Kept.
- Unit 5 l/i "toil with the heart / with strength": this keeps 心 as "the heart" and avoids the famous "labour
  with their minds … muscles". Kept.
- House renderings: 仁政 humane government, 道 the Way, 義 what is right, 忠 wholehearted, 信 good faith, 仁人
  the humane man, 心 the heart, 聖人 the sage. Correct throughout.

## Owner decisions
1. Modern readings printed against Zhu Xi's marks, as with 袒 in mencius-08. Each unit's note states the mark:
   皜 hào (音杲 gǎo, unit 12), 睨 nì (音詣 yì, 21), 匐 fú (蒲北反 bó, 20), 瀹 yuè (音藥, 6), 放 fàng (上聲 fǎng,
   7), 比 bǐ (必二反 bì, 17). Kept as drafted.
2. Unit 7 reads 有 in 聖人有憂之 as 又 yòu. That is the drafter's reading, not either commentary's; the note now
   says so. Kept.
3. The two trivial `w` fixes above (units 4 and 7) were left alone because the `w` text was frozen for this review.
4. Unit 21: `=gài` added to 蓋 in `w` (pinyin only) so that the polyphone gate passes after the glosser's POLY
   change.

## Glossary notes
(For the glosser. I did not edit glossary_seed.py. These broaden entries only; published entries are kept whole.)
- 廛: add "a dwelling, a plot to live on (願受一廛而為氓, 3A.4; Zhu Xi: 廛民所居也; Zhao Qi: 廛居也)".
- 賈: add the citation for jià 'price' (市賈不貳, 3A.4; Zhu Xi: 賈音價), and add 賈 to POLY (gǔ/jiǎ/jià).
- 伯: add "read bǎi = 百 'a hundred(fold)' (或相什伯, 3A.4; Zhao Qi's text 什百)", and add 伯 to POLY.
- 比: add "to set in a row, to range side by side (子比而同之, 3A.4; Zhu Xi: 比次也, 必二反)".
- 勞, 來: add lào 'to comfort, to reward the toiling' and lài 'to encourage, to draw on' (勞之來之, 3A.4;
  Zhu Xi: 勞來並去聲), and add both to POLY.
- 任: add "rén, a load, a burden carried (門人治任, 3A.4; Zhu Xi: 任平聲, 任擔也)". At present rén is only the state
  and the surname.
- 暴: add the citation for pù 'to bleach in the sun' (秋陽以暴之, 3A.4; Zhu Xi: 蒲木反), and add 暴 to POLY.
- 處: add "chù, a dwelling, a place to live (文公與之處, 3A.4; Zhao Qi: 與之居處)".
- 率: add "to lead (率天下而路; 相率而為偽, 3A.4)", and add 率 to POLY (lǜ).
- 分: add "fēn, to share out (分人以財, 3A.4)".
- 疏: add "to clear a channel, to divide the waters (禹疏九河, 3A.4; Zhu Xi: 疏通也分也)".
- 藝: add "to grow, to cultivate (crops) (樹藝五榖, 3A.4; Zhu Xi: 藝殖也)". At present it has only 'skill'.
- 濟: add "jǐ, the river Ji (瀹濟漯, 3A.4; Zhu Xi: 濟子禮反)", and add 濟 to POLY.
- 别: add the citation 夫婦有别 'husband and wife have distinction' (3A.4; Zhu Xi: 彼列反).
- 間: add 為間 'for a while' (3A.5; Zhu Xi: 有頃之間也, 間如字).
- 辟: add "read bì in the name 徐辟 Xu Bi (3A.5; Zhu Xi: 音璧, 又音闢)".
- 倍: add 倍蓰 'double or fivefold' (3A.4; Zhu Xi: 倍一倍也).
- 荆: rewrite (its first Mencius use): drop 公子荆 (Analects 13.8) and give "Jing, the old name of Chu (荆舒是懲, 3A.4;
  Zhu Xi: 荆楚本號也); a thorny shrub".
- 臯陶: rewrite (first Mencius use): drop the Analects 12.22 citation and Kong Anguo; give "Gao Yao: in tradition
  Shun's minister of justice; Shun's worry was not finding Yu and Gao Yao (3A.4); 陶 read yáo".
- 曽子: drop the Analects 14.28 citation; cite 3A.4 (曽子曰不可).
- 憮: drop 18.6; give "wǔ — dismayed, at a loss (憮然, 3A.5; Zhu Xi: 茫然自失之貌, 憮音武; Zhao Qi: 猶悵然也)".
- New keys to check when written (the senses the notes give): 捆 kǔn 'to beat firm' (Zhu Xi 扣㧻之, 音閫); 蓰 xǐ
  'fivefold' (音師 又山綺反); 皜/皜皜 hào with "Zhu Xi: 音杲"; 睨 nì 'to look sidelong' with "Zhu Xi: 音詣, 邪視也";
  匍匐 pú fú 'to crawl' with "匐蒲北反"; 汜 fàn here = 氾; 瀹 yuè (音藥, 疏通); 漯 tà (佗合反), a river; 契 xiè
  (音薛), Shun's minister Xie; 放勳 fàng xūn (Zhu Xi 放上聲; the historians' praise of Yao, taken as his name); 嚮
  xiàng 'to face'; 横 héng; 差 chā 'degree' (差等); 鴃 jué 'the shrike' (博勞, 古役反); 什 shí 'tenfold'; 赤子 'a
  newborn'; 后稷 'Lord Millet', the office Qi 棄 held; 司徒 'Minister over the Masses'; 人倫 'the human relations';
  神農 Shennong (Zhu Xi 炎帝神農氏; Zhao Qi 三皇之君); 許行, 陳良 (楚之儒者), 陳相, 夷之 (夷姓之名), 徐辟
  (孟子弟子); 南蠻; 魯頌; 戎狄; 豪傑 (才德出衆之稱).
