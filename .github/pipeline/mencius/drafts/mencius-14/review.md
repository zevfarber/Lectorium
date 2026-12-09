# mencius-14 (3B.5–8) — review

Reviewer pass, two passes over all 16 units, about.txt and the mencius-14 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_012.txt, lines 371–436) and Zhao Qi (source/witness/KR1h0002_006.txt,
lines 115–198). I redid the collation with difflib (Han characters only, markup and commentary stripped,
752 characters each side). The non-graphic differences are exactly the drafter's list: 北狄 / Zhao 北夷 (unit 3),
有攸不為臣 / Zhao 不惟臣 (4), 使齊人傅之 / Zhao 傳之 (7) and 何如 / Zhao 如何 (13). They are all noted. Beyond those
come the four emended places and the graphic forms in the header (為/爲, 内/內, 面/靣, 𤣥黄/玄黃, 壺/壷, 太誓/大誓,
掦/揚, 告/吿, 栁/柳, 徃/往, and 已/巳 at 4, 12, 13, 14, 15). I opened no modern translation. I checked 3B.6 (the Chu
boy learning the speech of Qi) and 3B.8 (the chicken thief), together with 3B.5's lines shared with 1B.11, against
memory of the familiar English versions.

Line check (script): in every unit the lines of `l` equal the `^` breaks + 1, and I read each `l` line against
its stretch of `w`. The Chinese of `w` is unchanged (a token-by-token script comparison with the drafted file).
I checked every polyphone against Zhu Xi's sound notes (惡去聲 ×2, 遺唯季反, 盛音成, 往為之之為去聲, 饋食酒食之食音嗣,
要平聲, 餉式亮反, 為去聲, 食音嗣, 與平聲, 咻音休, 長上聲, 辟去聲, 内與納同, 欲見之見音現, 矙音勘, 脅虚業反,
赧奴簡反, 去上聲, 攘如羊反). I computed the fanqie: 唯季反 gives wèi, 虚業反 gives xié and 奴簡反 gives nǎn, all as
printed. 式亮反 gives shàng and 如羊反 gives ráng. In both cases the note states the mark and the modern reading is
printed (xiǎng, rǎng). 去上聲 gives qǔ and qù is printed, as in earlier parts. 矙音勘 matches kàn: 勘 was 去聲 in
Middle Chinese, though it is now kān. 亡 wú 'being out' matches analects-17's printing of 時其亡也.

`python3 build_mencius.py mencius-14 --check`: all the non-glossary gates pass. The only failures are the
missing glossary keys (亳 仇 傅 匪 咻 垣 太誓 嶽 戴不勝 戴盈之 掦 段 段干木 牲 犧 犧牲 畦 矙 祀 粢 粢盛 紹 脅 莊嶽 萬章 葛伯
蒸 薛居州 讎 赧 赧赧 載 迫 閉 餉 黄). Those belong to the glosser, who is working at the same time.

## Emendations — all four verified, kept
- unit 4 取其殘而己矣 → 已: Zhao Qi reads 而巳矣. 而已矣 is the closing particle, and 己 'oneself' gives no sense.
  The cross-references (1A.7, 1B.5–6, 3A.4 in the note; 2A.4, 2A.7 also in `why`) match the 己/已 entries for
  mencius-02, -04, -07, -08 and -12. The note's opening is exact.
- unit 7 使齊人搏諸 → 傅: Zhao Qi reads 使齊人傅諸. The same lemma prints 傅 three more times, and Zhu Xi's gloss
  (printed 𫝊教也) is 'to teach'. 搏/傅 differ only in 扌/亻, as both the note and `why` say. The note's opening is exact.
- unit 12 可知己矣 → 已: Zhao Qi reads 可知巳矣. The note's opening is exact.
- unit 15 斯速己矣 → 已: Zhao Qi reads 斯速巳矣. The note's opening is exact. `count: 1` is right in all four.
  I left emend.json unchanged.
- **Unit 13 然後巳: not emended, which I agree with.** 巳 is a printed form of the same word 已, not a different
  word the way 己 'oneself' is. Zhao Qi prints 巳 in this very place and throughout. Zhu Xi's own comment in this
  part shows the same interchange (巳甚過甚也 for the text's 已甚, unit 10; 以巳為無禮 for 以己, unit 11). The
  Analects printed 巳 = yǐ as it stands (analects-05 巳矣乎, analects-06 方也巳). Emending it would also make the
  build's "misprint" opening untrue. Unit 14's 已 next to it is inconsistent, but that inconsistency is the
  edition's own, and the note says so.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 7 | i | minor | "Take the boy away and settle him for a few years in the streets of Zhuang and Yue" follows the shape of a familiar version's "take him away to live for a few years in …" | "But move him into the Zhuang and Yue quarters of Qi and leave him there some years, and his father may thrash him daily …" |
| 7 | w gloss, l, n | minor | 咻 "clamour at" is the word of a familiar version ("clamouring around him"); Zhu Xi has 讙 'to make a din' | "make a din at" in w and l; note "咻 xiū 'to make a din (at)' (Zhu Xi: 咻音休, 咻讙也; Zhao Qi: 嚾也)" |
| 14 | i | minor | "Here is a man who … his neighbour's chickens every day. Someone tells him, 'That is no way for a gentleman to behave'" follows the familiar version's sentence shape almost clause for clause | "Suppose a man helps himself to a chicken of his neighbour's every day. Someone points out that a gentleman does not behave so, and he answers, 'Then I shall cut down: one chicken a month from now till next year, and after that I shall stop.'" |
| 13 | i | minor | "What if we lighten them for now, and wait until next year to do away with them?" is close to a familiar version | "this year we cannot manage it. How would it be if we lightened them for now and did away with them next year?" |
| 8 | i | minor | "what difference can he make to the King of Song?" is a familiar version's wording | "how is he to change the King of Song?" (Zhao Qi: 何而能化之) |
| 9 | i | minor | "What is the principle behind your not going to see the feudal lords?" is close to a familiar version | "You will not go and see the feudal lords: what makes that right?" |
| 3 | n | minor | the list of differences from 1B.11 left out two: 民之望之 / 1B.11 民望之, and 誅其君弔其民 / 1B.11 誅其君而弔其民. "如 for 若" did not say where (here 若大旱 stands as in 1B.11; it is 如時雨 / 若時雨) | the two differences added; "如時雨 for 若時雨"; and that 1B.11 has the whole passage inside a quotation from the Documents |
| about | — | minor | the authorship sentence departs from conventions ("tradition says Mencius compiled it with his disciples Wan Zhang and Gongsun Chou"); both disciples appear in this part | the conventions' wording, as mencius-13 |
| about | — | minor | "the man who steals a chicken a month until next year" misstates the parable: he steals daily and offers to cut down to one a month | "the man who, told to stop taking his neighbour's chickens, offers to take only one a month until next year" |
| 12 | l | trivial | the 已 of 可知已矣 is glossed '(surely)' in w and the note, but it was missing from l | "can surely be known" |
| 0 | n | trivial | "Zhu Xi: a disciple of Mencius (孟子弟子); Book 5 … is named from him" put the remark about Book 5 under Zhu Xi | "Wan Zhang, a disciple of Mencius (Zhu Xi: 孟子弟子); Book 5 …" |

Counts: major 0, minor 9, trivial 2 (11 changes).

Found but not done (left for the drafter or owner to decide):
| unit | field | sev | what |
|---|---|---|---|
| 6, 11, 12 | l | trivial | the "(Mencius:)" prefix is used on units 2, 8, 10 and 15 when Mencius' unquoted speech resumes after a Zhu Xi break, but not on 6 (which follows the Great Oath quotation), 11 or 12. It could be added to 6 at least |
| 4 | w gloss | trivial | 惟 in 惟臣附 is glossed "(and so)" while the note calls it an opening particle; "(particle)" as in unit 5 would match |

## Checked and kept (refused or confirmed findings)
- I checked every Zhu Xi and Zhao Qi attribution against the sources and found them true. They include: 宋王偃 and
  疑即此時; Zhao's 嬴姓 Ge and 尚書逸篇; 放縱無道不祀先祖 (in both commentaries); 仲虺之誥; 湯不貪天下富, 為一夫報仇;
  載始也 and the 再十一 view; 民曰待我君來我則無罰矣; Zhu Xi on 武成 and 今姑依此文解之; Zhao's 從有攸以下 … 尚書逸篇,
  攸所也, 無不惟念執臣子之節, 玄三纁二之帛; 紹繼也猶言事也, 我后, 休美也, 臣附歸服也, 孟子又釋其意; Zhao on the
  old Great Oath and on 鷹揚; 比於湯之伐桀又有光焉; 王偃走死 and Mr Yin; 脩德無小; 宋臣; 齊街里名; 寡不勝衆;
  Zhao's 僭號 for 宋王 and his 白沙在涅 proverb; 丑怪孟子不肯毎輒應諸侯之聘; 魏文侯/魯繆公 and 距之大甚, 迫窄; 陽貨魯大夫,
  孔子士; 對使人拜受於家; Zhao on 蒸豚; Zhao's 是時陽貨先加禮豈得不往拜見之哉 (rightly given as the narrative
  reading, against our supposition); 竦體, 强笑, 側媚, 病勞也 / 病極也, 夏月治畦之人; 甚惡之之辭; the chapter summary
  on 迫切 and 汙賤; 什一井田之法, 商賈之稅, 已止也; 攘物自來而取之, 損減也; and Zhao's 罪重於故 … 同盜.
- I checked the grammar claims and found each true of its line: 此之謂也 (object fronted, taken up by 之); 子之王之善
  and 其子之齊語 (之 between subject and predicate); 諸 = 之乎; 誰與 (question word before the preposition); 民之望之,
  孔子之亡 (之 between subject and verb); 富天下 (富 as a verb); 面 and 後 as verbs; 日/月 as adverbs; 于 'than' in 病于夏畦;
  the unmarked conditions with 皆 … 也 in unit 8; and the two words written 由 in unit 12.
- Cross-references: 1B.3 湯事葛, 1B.11 湯一征自葛始, 1B.5 王政, 1B.10–11 簞食壺漿, 2B.2 云爾, 2B.11 泄柳, 3A.3 什一,
  3B.1 Chen Dai, Analects 13.18 其父攘羊, Analects 17.1, and Zhu Xi's 1B.11 glosses 變動也 / 徯待也后君也. All true.
- Unit 11, 豈得不見 is read as a supposition following Zhu Xi's 先謂先來加禮也, and Zhao's narrative reading is
  given. Kept.
- Unit 4, no quotation marks in the Chinese, with "(The Documents:)" / "(Mencius:)" in l following Zhu Xi. Kept:
  Zhao runs the lost-chapter text to the end of the unit, and the note says so.
- House renderings: 王政 kingly government, 君子 the gentleman, 義 what is right, 禮 the rites, 道 the way. Correct.
  諸侯 the feudal lords, as in earlier parts.
- Famous lines: unit 7's l is literal ("Have a man of Qi tutor him") and kept. Its i opening ("Will he give him a
  man of Qi for a tutor, or a man of Chu?") does not echo a familiar version. Unit 15's "Why wait for next year?"
  is 何待來年 word for word; it cannot be avoided, and it is kept. Unit 12's i (Master Zeng, Zilu) is distinct from
  the familiar versions. Kept.

## Owner decisions
1. Unit 13 然後巳 is printed as it stands with 巳 = yǐ, not emended (see above), even though unit 14 prints 已 in
   the same words. This is consistent with the Analects.
2. Modern readings are printed against Zhu Xi's marks, as in earlier parts, and each note states the mark: 餉 xiǎng
   (式亮反 shàng, unit 1), 攘 rǎng (如羊反 ráng, 14), 去 qù (去上聲, 13). Kept as drafted.
3. The two trivial items under "Found but not done".

## Glossary notes
(For the glosser. I did not edit glossary_seed.py. Published keys are broadened by addition only.)
- 遺 (published, yí only): add "read wèi, to send as a gift (湯使遺之牛羊, 3B.5; Zhu Xi: 遺唯季反)", and add 遺 to
  POLY. The unit states =wèi.
- 盛 (published): add the citation for chéng: 粢盛 'grain in the sacrificial vessels' (3B.5; Zhu Xi: 盛音成).
- 巳 (seed, Analects-cited): rewrite on its first Mencius use, keeping yǐ = 已: "to stop (然後巳, 3B.8, the edition's
  form; Zhu Xi: 已止也; Zhao Qi's text prints 巳 for 已 throughout); otherwise sì, the sixth earthly branch".
- 攘 (seed, cites Analects 13.18 and Zhou Shengle): rewrite on its first Mencius use: "rǎng — to take what comes one's
  way, to help oneself to (日攘其鄰之雞, 3B.8; Zhu Xi: 攘物自來而取之也, 如羊反; Zhao Qi: 攘取也)".
- 咻 (new): "xiū — to make a din (at), to chatter at (衆楚人咻之, 3B.6; Zhu Xi: 音休, 讙也; Zhao Qi: 嚾也)". Please do
  not use "clamour" (see unit 7).
- 傅 (new): "fù — to tutor, to teach (使齊人傅諸, 3B.6; Zhu Xi: 教也)".
- 由 (published): add "You, Zilu's personal name, used by him of himself (非由之所知也, 3B.7; Zhu Xi: 由子路名)".
- 已: add 已甚 'too far' (是皆已甚, 3B.7; Zhu Xi: 過甚也) if it is not already there, and 'to stop' at 3B.8 (斯速已矣).
- 于 (published): add "than (病于夏畦, 3B.7)" and "an old particle without weight in the Documents' language (侵于之疆,
  取于殘, 3B.5)".
- 惟 (published): add the 3B.5 citations (我武惟掦; 惟臣附于大邑周).
- 亡 (published): add the 3B.7 citation for wú 'to be away' (矙孔子之亡也).
- 見 (published): add xiàn 'to have (someone) appear before one' (陽貨欲見孔子, 3B.7; Zhu Xi: 音現, 欲召孔子來見己也)
  and jiàn 'to meet with' (見休, 3B.5), if they are not there.
- 匪 (new): "fěi — = 篚 'a basket'; as a verb, to put in baskets (匪厥𤣥黄, 3B.5; Zhu Xi: 匪與篚同); otherwise 'not'".
- 餉 (new): "xiǎng — to bring food to the workers in the fields (3B.5; Zhu Xi: 餉亦饋也, 式亮反)".
- 矙 (new): "kàn — to watch for, to spy on (3B.7; Zhu Xi: 音勘, 窺也; Zhao Qi: 視也)".
- 載 (new): "zài — = 始 'to begin' (自葛載, 3B.5; Zhu Xi: 載亦始也; Zhao Qi: 載始也)".
- The other new keys are in the NEW KEYS list at the end of units.py. Their senses should follow the notes:
  萬章, 葛伯 (Zhu Xi 伯爵; Zhao 夏諸侯嬴姓), 犧牲, 粢盛, 太誓 (Zhao's text 大誓), 戴不勝, 莊嶽 (齊街里名), 薛居州, 段干木 (魏文侯時人),
  赧赧 (慙而面赤之貌, 奴簡反), 戴盈之, 亳, 祀, 仇, 讎, 紹, 掦 (= 揚), 黄 (= 黃), 嶽, 垣, 閉, 迫 (求見之切), 蒸, 脅 (虚業反), 畦.
