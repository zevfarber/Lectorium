# mencius-18 (4B.1–24) — review

Reviewer pass, two passes over all 45 units, about.txt and the mencius-18 entries of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_013.txt, lines 288–440) and Zhao Qi (source/witness/KR1h0002_008.txt, lines 12–175).
Collation redone with difflib (Han characters only, commentary stripped): the non-graphic differences are exactly the
drafter's list — the lacuna in Zhao Qi's file from 服何如斯 (unit 10) to 搏執之又 (unit 12) (page 008-2b printed twice),
扣輪 / Zhao 叩輪 (44), 逢䝉 / Zhao 逢蒙 (43), and the emended places (19, 43, 44). No modern translation was opened. 4B.3,
4B.10, 4B.11, 4B.12, 4B.18, 4B.19, 4B.20, 4B.21, 4B.22 and 4B.24 were checked against memory of the familiar English
versions. A script confirmed that the Chinese of `w` is unchanged by this review (two pinyin markers added).

`python3 build_mencius.py mencius-18 --check`: every non-glossary gate passes (45 units, 24 passages, 1049
tap-units). The only failures are missing glossary keys, which belong to the glosser.

## Emendations
- **unit 19 不為己甚 → 已**: verified. Zhao Qi 不爲已甚 (with 㸔 for 者), comment 不欲其已甚泰過也; Zhu Xi's gloss printed
  己猶太也. Kept.
- **unit 43 為愈已 → 己 (by sense against the witness)**: kept, and the case made tighter. Zhao Qi's 已 is no evidence:
  besides 4A.28 (歸已 in his text, 歸己 in his comment), his comments **in this very half-book** print 養已 (4B.7, 以養己),
  及已 (4B.9, 患難及己), 巳得 and 若巳所自有 (4B.14), all for 己. Zhu Xi's 愈猶勝也 wants an object. The note and `why` now
  give these places. The opening sentence is unchanged.
- **unit 44 允…笑 → 死…矣 (long span)**: both slips verified (Zhao Qi 吾死矣夫, 其取友必端矣). **The build does not allow a
  tighter form.** Each emend entry must find its print `count` times in the lemma, and the unit's note must *start with*
  "The print has X, a misprint for Y, corrected here." for every entry. Two entries for one unit would need the note to
  start with two different sentences. The span 允…笑 is already the shortest that holds both slips, since it starts at
  允 and ends at 笑. A tighter form needs a build change, for example allowing the openings to follow each other at the
  start of the note. That is for the owner, and I did not make it. One fix to the argument: the note and `why` said that
  Zhu Xi's 矣夫…並音扶 "shows his text had 死矣夫". The mark shows only 矣夫, which the print already has. Both now say that
  the mark makes 矣夫 a final particle, which suits 死矣夫 'I am dead!' and not 允 'truly'. The witness and the sense carry
  the correction.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 2 | w (pinyin) + n + header | major | 有 in 千有餘里/歲 printed yǒu; house precedent (analects-02 有=yòu "joining numbers"; the glossary entry "yòu 'and' between a number and its fraction") and the dictionaries read yòu | `有=yòu` ×2; note "read yòu"; header |
| 43 | n + emend why | minor | correction "by sense only"; the witness's own confusion of the pair in this half-book was not cited | places added (above) |
| 44 | n + emend why | minor | 矣夫 mark claimed to show 死 | corrected (above) |
| 27 | i | minor | "What was it he saw in water?" is a familiar version's exact sentence | "What was there in water for him to prize?" |
| 28 | i | minor | "That is what he saw in it, nothing more." echoes the same version's close | "This is what he took from it, and only this." |
| 36 | i | minor | "if he was lucky enough to find the answer, he would sit up waiting for the dawn" close to a familiar version | "when by good fortune it came to him, he sat up and waited for daybreak" |
| 40 | i | minor | "…after five generations; and so does the influence of a small man" compresses the repeated line on the shape of a familiar version | both lines kept in full: "What a gentleman leaves behind him is cut off after five generations; what a small man leaves behind him is cut off after five generations too." |
| 19 | i | minor | "Confucius never went to extremes." is a familiar rendering | "Confucius never carried anything too far." |
| 29 | n | minor | 澮古外反 given with kuài without saying the spelling regularly gives guài (house practice, mencius-16 沓/獺) | "(…which would regularly give guài; the word is now read kuài)" |
| 40 | n | minor | Yang's 五世袒免 rendered "loosens the hair"; 免 is a mourning band binding the hair | "binds the hair with a mourning band (袒免)" |
| 29 | i | style | "you could stand and wait for them to dry up" close to a familiar version | "yet you need only stand and wait, and they are dry again" |
| 38 | i | style | "were all the same kind of thing" on a familiar "are the same kind of work" | "were books of one kind" |
| 44 | i | style | the closing sentence follows a familiar version's order and words | "He pulled out his arrows, struck the heads off against the wheel, let fly four of them, and only then turned back." |
| 25 | n | style | "as King Wen did in Qi": Zhao's 岐 (Mount Qi), easily confused with the state 齊 | "at Qi 岐 (文王治岐)" |
| 20 | n | style | "(Zhao Qi: 果能也)" set as if it glossed 'resolute' | "Zhao Qi glosses 果能也 'able (to carry out what one meant)'" |

Counts: major 1, minor 9, style 5 (15 changes). about.txt unchanged.

## Checked and kept (findings refused or confirmed)
- **Polyphones and Zhu Xi's marks:** 乘去聲 shèng (4, 38, 44), 溱音臻 zhēn, 洧榮美反 wěi, 杠音江 gāng, 辟與闢同 pì, 焉於䖍反
  yān, 為去聲下為之同 wèi, 樂音洛 lè, 行去聲 (xíng printed, noted), 養去聲 (yǎng, noted), 造七到反 (cào by rule; zào printed,
  noted), 王去聲 wàng (4B.16, correct: 'to be king'), 亟去吏反 qì, 舍放皆上聲 shě/fǎng, 涸下各反 hé, 聞去聲 wèn, 惡好皆去聲
  wù/hào, 檮音逃 杌音兀, 逢薄江反 páng, 惡平聲 wū, 他徒河反 tuó, 矣夫/夫尹之夫並音扶 fú, 去上聲 (qù printed, noted). The
  fanqie outcomes stated are right.
- **混混 gǔn gǔn**: Zhu Xi 湧出之貌, unmarked. gǔn gǔn (= 滾滾) is the dictionary reading of this word in this line.
  Kept.
- **泄 xiè** (4B.20, Zhu Xi 泄狎也, no mark): kept. It differs from 泄泄 yì in 4A.1, where Zhu Xi marks 弋制反.
- **Every Zhu Xi / Zhao Qi attribution** checked, including 夷服之地, Zhao 負負海, 畎夷, 豐鎬/文王墓, Zhao 千二百歲, 符節,
  Fan on 其揆一, 公孫僑 / Zhao 鄭卿, 冬涉, 私恩小利, Xia ordinance 十月成梁, 閽人辟之, 諸葛武侯, Zhao 天不家撫 (章指), Kong
  on 手足腹心 and 1B.7, 國人猶言路人, 儀禮 齊衰三月, 防剽掠, 田禄里居, Zhao 搏執其族親, 晉錮欒盈, Pan Xingsi and Analects 3.19,
  Yang on 報施, 見幾而作, Zhao 鳴犢 (章指), Zhang on 4A.20, Zhao 陳質娶婦/藉交報仇, 中/才/養/賢, Cheng on 有不為, Zhao 讓千乘,
  此亦有為而言, Zhao 不忮不求 (章指), 己猶太也, Yang, Zhao 踰牆距門 (3B.7), 必猶期也, Yin, Zhao 子為父隱/親在不許友, Zhu Xi
  and Zhao on 赤子 (Zhao's two readings), 事生/送死, 造詣也/資藉也/左右身之兩旁/逢值/原本, Cheng on 自得, 博學詳說, 服人/養人,
  Zhao 威力 and 文王治岐, 言無實 two readings and 疑有闕文, Zhao 祥善當直, 徐辟, 歎美之辭, 有原之水, 盈滿科坎放至, Zhao 苟誠也
  and 周七八月夏五六月, 聲聞名譽/情實, Lin and Zou (聞/達, Analects 12.20), 幾希少也 / Zhao 無幾, the 形氣之正 passage, Yin
  存之者君子存者聖人, 戰國策 儀狄, 禹拜昌言, 方猶類也 / Zhao 伊尹, 而讀為如 and Zhao's other reading, 泄狎也, 三王/四事, Cheng
  on one deed each, 平王東遷, 黍離, 隱公元年 = 平王四十九年, 乘義未詳, 檮杌, 春秋 named from two seasons, 五霸 / 桓文為盛,
  公羊傳 其辭則丘有罪焉爾, 游夏不能贊一辭, Zhao 不受君命私作, 流風餘韻, 三十年為一世, Zhao 高祖至玄孫, 私猶竊/淑善/李氏方言,
  子思之徒, 百四十餘年, Lin on 公西華/冉子/子路, Zhao 事可出入, 有窮后羿, 家衆, Zhao's 春秋傳, 薄言其罪差薄, Zhao 瘧疾,
  之語助, 僕御, 端正, 金鏃, 乘矢四矢 / Zhao 四矢反兮, Zhu Xi's closing judgement on Yi, Pang Meng and Yugong. True after the fixes.
- **Grammar claims**, each true of its line: 地之相去也 (之 nominalising, 也 topic); 若合符節; 為政; 焉得 'how could';
  每人而恱之; 君之視臣 … 則; 何如斯 (斯 = 則); 此之謂 / 何服之有 / 是之取 (object fronted, taken up by 之); 則 marking a
  topic; 而 linking circumstance; 弗為; 也 after 中/才; 不能以寸; 而後; 如…何; 已 = 太; 者 closing; 惟義所在; X者…者也;
  可以 / 可以無; 未之有也 / 未之見; 諸 = 之於; 茍為; 可立而待; 所以 'that by which'; 由仁義行 vs 行仁義; 而 read as 如;
  夜以繼日; 坐以待旦; 則 after each topic (其事則…); 云爾.
- **Echo checks with no change:** 4B.3 hands and feet / belly and heart (forced), "a man they pass on the road" (Zhu
  Xi's 路人), "robber and foe"; 4B.8 "Only a man who has things he will not do is able to do things" (forced by 而後);
  4B.11 "does not make a point of holding to his words … goes only where what is right lies" (differs); 4B.12 "has never
  let go of the heart he had when he was newly born" (differs); 4B.19 "a very small thing … let it go … holds on to it"
  (differs); 4B.21 opening; 4B.22 "I never had the chance to be Confucius' disciple … through others"; 4B.24 "I am a
  dead man!" (ordinary idiom).
- **about.txt**: "a great man keeps his word only where what is right lies (4B.11)" weighed. It is a little looser than
  the line, but it is Zhao Qi's sense (義或重於信), and Zhu Xi's (卒亦未嘗不信果) does not contradict it. Kept. Everything
  else in the about is true, including "four slips" and "chapters 1 to 24 of its thirty-three".

## Owner decisions
1. 有 in 千有餘 printed yòu (house precedent analects-02; glossary). Changed from the drafter's yǒu.
2. Modern readings printed against Zhu Xi's marks, each noted: 行 xíng (去聲), 養 yǎng (去聲), 造 zào (七到反 cào), 去 qù
   (上聲), 澮 kuài (古外反, guài by rule).
3. Unit 44: the build allows one emend opening per unit. A tighter form for two slips in one unit needs a build change
   (for example, the note may open with several "The print has …" sentences, one per entry, in order). The question is
   left for the owner, and the build was not touched.

## Glossary notes
(For the glosser; glossary_seed.py not edited.) The drafter's lists are accurate. Additions: 有 — make sure the 4B.1
citation (千有餘里, 千有餘歲) goes under the yòu 'and' sense; 澮 — "古外反 (guài by rule); read kuài"; 免 is not in this
part (only in Yang's comment), so no entry is needed.

## Pass 2 — glossary

Every entry glosser wave 5 added (69), rewrote (29) or broadened (79), and the POLY addition 逢, read against its uses in mencius-17 and mencius-18: sense, pinyin (against Zhu Xi's fanqie and 音 marks where he gives them), classical sense only. Every Chinese quotation after "Zhu Xi:" / "Zhao Qi:" re-matched against source/kanripo (KR1h0015) and source/witness (KR1h0002) with parentheses and line breaks stripped: all verbatim; but nine were words of another commentator inside Zhu Xi's note (孔氏曰, 林氏曰, 吕氏曰) and are now attributed in the seed's house form "X, quoted by Zhu Xi:". Every broadened published key (mencius-glossary.json) keeps its published text as an unchanged prefix. Pinyin given in the unit notes of both parts agrees with the entries. glossary_seed.py fixed by script (/tmp/mgc17/fix.py, fix2.py); units.py not changed.

Glosser's doubts settled: unquoted 爭 淑 廉 疾 膏 搏 抽 濱 東海 奪 are correct as senses (淑, 廉, 疾 now carry a quotation because one exists; the others have no commentary gloss and stand). 閒: 適過也閒非也 is Zhao Qi's gloss, but the contiguous string is only in Zhu Xi's text (趙氏曰適過也閒非也; Zhao's own print has 適過也 … 閒非, apart), so the entry's form "Zhu Xi … citing Zhao Qi" is right; 適's "Zhao Qi: 適過也" is verbatim in the witness too. 底: dǐ kept (the edition prints 底, Zhu Xi glosses 底致也 and marks no reading); the entry now says Zhao Qi's 厎 is read zhǐ, as unit 40's note does. 先生: the rewrite's 'Master' (4A.24) is right, but its kept old sense cited 'Zhu Xi: 父兄, 3B.9' — there is no 先生 in 3B.9 and no such gloss in Zhu Xi's Mencius (it is his Analects 2.8 note); removed. 逢 féng / páng (薄江反) right. Unit notes: no contradiction left (18/18's 當 'should' now matches the entry); 17/27's note writes 'Zhao Qi: 閒非也' where the witness prints 閒非 without 也 — Zhu Xi's quotation of Zhao, not wrong in substance, left.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 當 | 4B.9 | CONTRADICTED UNIT: 4B.9 sense given as 'to see to, to deal with'; the token (18/18) and its note read 當 'ought, should', as Zhao Qi does (言之當如後有患難及已乎); appended sense corrected (published prefix untouched) | fixed in glossary_seed.py |
| 已 | 4B.10 | 'Zhao Qi: 仲尼不爲已甚' quoted Zhao Qi's text of Mencius, not his comment; now says his text reads 已 and quotes his comment 不欲其已甚泰過也 | fixed in glossary_seed.py |
| 淑 | 4B.22 | the 4B.22 sense had no quote and pointed to Zhu Xi at 4A.9; Zhu Xi glosses the word again at 4B.22 (私猶竊也淑善也), now quoted | fixed in glossary_seed.py |
| 廉 | 4B.23 (3B.10 base) | appended citation had no sense word before it; now 傷廉 'to harm one's scrupulousness', with Zhu Xi's 過取固害於廉 | fixed in glossary_seed.py |
| 疾 | 4B.24 | unquoted; Zhao Qi's gloss (疾作瘧疾, a fit of ague) added | fixed in glossary_seed.py |
| 國人 | 4B.3 | MISATTRIBUTED: Kong's words (孔氏曰), quoted by Zhu Xi (as unit 9's note already says) | fixed in glossary_seed.py |
| 芥 | 4A.28 / 4B.3 | MISATTRIBUTED (4B.3 part): Kong's words (孔氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |
| 腹 | 4B.3 | MISATTRIBUTED: Kong's words (孔氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |
| 寇 | 4B.3 | MISATTRIBUTED: Kong's words (孔氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..18 after the fixes.
