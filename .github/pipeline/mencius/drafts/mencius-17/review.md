# mencius-17 (4A.10–28) — review

Reviewer pass, two passes over all 41 units, about.txt and the mencius-17 entries of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_013.txt, lines 145–290) and Zhao Qi (source/witness/KR1h0002_007.txt, lines 154–310).
Collation redone with difflib (Han characters only, commentary stripped): the non-graphic differences are exactly
the drafter's list: 道在爾 / Zhao 邇 and 求諸難 / Zhao 求之難 (unit 3), 掩 / Zhao 奄 (13), 惡可已則 / Zhao 惡可已也則
(38), and the emended places (38, 39). Everything else is in the header's graphic list. No modern translation was
opened. 4A.17 (the drowning sister-in-law), 4A.26 (no heir), 4A.11, 4A.14, 4A.19 and 4A.27 were checked against
memory of the familiar English versions. A script confirmed that the Chinese of `w` is unchanged by this review.

`python3 build_mencius.py mencius-17 --check`: every non-glossary gate passes (41 units, 19 passages, 1110
tap-units). The only failures are missing glossary keys, which belong to the glosser.

## Emendations: both verified and kept
- unit 38 惡可己 ×2 → 已: Zhao Qi reads 惡可已 both times (and 也 after the second), his comment 安可巳也; Zhu Xi's
  comment 所謂惡可己也 has the same slip. Note opening exact; count 2 right.
- unit 39 而歸已 → 己: the same sentence prints 歸己 just before; Zhu Xi's comment prints 歸已 by the same confusion;
  Zhao Qi prints 已 both times but his comment has 天下將歸己. Note opening exact.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 25 | n | major | Zhu Xi's 雖有言無其意將以復進於親 misparsed as "his words said none was left, though he did not mean it"; it is "though there was (some), he said none; his intention was to serve it to his father again" | rewritten, with the Chinese quoted |
| 0 | l | minor | "(this one) calls doing violence to oneself" is not English and does not match w 謂/(one) calls 之/it | "(one) calls it doing violence to oneself" (and so line 4) |
| 7 | n | minor | "he became King Wu's commander" sat inside the Zhu Xi attribution; Zhu Xi does not say it | attribution separated: "(Zhao Qi calls him Lü Wang 吕望); he later commanded King Wu's armies" |
| 11 | n | minor | 雖至於死猶不足以容之 attributed to Zhu Xi; it is the end of Lin's comment | "(Lin, in the same comment: …)" |
| 11 | i | minor | "leading the land to devour human flesh, and death is too light a punishment for such a crime" follows a familiar version's closing sentence | "leading the land to eat men's flesh, and even death cannot answer for a crime like that" |
| 12 | n | minor | Zhao Qi made to say "open up and tax the land"; his 辟草任地 is "open up the waste and put the land to use" | corrected, Chinese quoted |
| 16 | i | minor | "Is it laid down by the rites …?" and "do you reach out your hand to her?" sit on the familiar version's shape and words | "Is it the rule of the rites that men and women do not pass things to each other hand to hand?"; "do you pull her out with your hand?" |
| 18 | i | minor | "Would you have me save the world with my hand?" is close to the famous last sentence | "Do you want me to pull the world out with my own hand?" |
| 36 | i | minor | "married without telling his parents because … no heir … as good as telling them" follows a familiar version | "Shun took a wife without informing his parents, for had he informed them he would have been left without an heir; and gentlemen count it the same as if he had informed them." |
| 40 | n | minor | 底: Zhao Qi's 厎 called "the proper form" without its reading (zhǐ); polyphone not addressed | note adds that 厎 is read zhǐ, that Zhu Xi marks none, and that dǐ is given for the printed 底 |
| 40 | n | minor | Li made to "add" the sentence on regicides and parricides: it is Liaoweng's (了翁, printed 丫翁) approval, quoted by Li | attribution corrected |
| 3 | i | style | "The Way lies close at hand, yet people look for it far away; the work lies in what is easy …" on a familiar version's shape | "The Way is near, and people go looking for it far off; the task is easy, and they go looking for it in hard places." |
| 35 | i + about | style | "Of the three ways a son fails his parents, the gravest …" on the familiar "three ways of being a bad son" | i "There are three unfilial things, and the worst of them is to leave no heir."; about "Of three unfilial things the worst …" |
| 10 | w | style | 其/their (master's) against l "(his master's)" | "his (master's)" |
| 27 | w | style | 與=yǔ glossed "(one's)", which is no sense of 與 and contradicts the note | 與 "with (them)", 適 "(joining) in blaming" |

Counts: major 1, minor 10, style 4 (15 changes).

## Checked and kept (findings refused or confirmed)
- **Every Zhu Xi / Zhao Qi attribution** checked against the sources, including 暴猶害也/非猶毁也, Cheng on 下愚, 仁宅已見前篇
  (2A.7), 義者宜也, Zhao 舍縱/哀傷, 爾邇古字通用, You on the Great Learning, 中庸 and the Zisi line, Yang 動便是驗處,
  Zhao 動金石, 作興皆起也, 西伯, 太公姜姓吕氏名尚, 鰥寡孤獨, Xiao He, Zhao 子當隨父, 七年以小國而言, Zhao 天以七紀,
  冉求/季康子, 鳴鼓 = 聲其罪, Lin on 肝腦塗地, 孫臏呉起/蘇秦張儀/李悝/商鞅, 眸音牟/瞭音了/眊音耄/廋音搜, 神精而明,
  惟恐不順, Zhao 儼然無欲, 淳于髠 = 齊之辯士 (and 6B.6), 權稱錘也/權而得中是乃禮也, Zhao 反經而善, 不親教也, Zhao's
  second reading 若夷狄, 易子而教, 責善朋友之道也 (4B.30), Wang on 爭子, 三牲之養, 曾元曾子子也, Zhao 子孫所愛, Cheng on 可也,
  適音謫/閒去聲/格正 and the 聞(閒)字上亦當有與字 conjecture, Cheng 我先攻其邪心, 4B.5 repeat, Lü on 毁譽, Zhao's 尾生 and
  陳不瞻, Zhao's second reading of 4A.22, Wang Mian, 子敖王驩字 and Zhao 右師, Zhao 見其來見遲, 昔者前日也 / Zhao 數日之閒,
  館客舍也, Chen on 勇於受責, 徒但也, 餔博孤反/啜昌恱反, Zhao's three unfilial acts, 為無之為去聲, Fan on 正/權, Zhu Xi on
  事親從兄 and 有子 (Analects 1.2), 品節文章, 手舞足蹈, 為人泛言/為子愈宻, 瞽瞍舜父名, 不格姦亦允若. True after the fixes.
- **Polyphones and Zhu Xi's marks:** 舍上聲 shě, 易去聲 yì, 長上聲 zhǎng, 辟去聲 bì / 辟與闢同 pì, 焉於虔反 yān, 為去聲
  wèi (11, 36), 惡 è/wū (惡平聲), 與平聲 yú, 援音爰 yuán, 養去聲 (yǎng printed, noted), 復扶又反 fù, 亡 wú, 適音謫 zhé,
  閒去聲 jiàn, 好去聲 hào, 舍館 shè, 長者 zhǎng, 樂 yuè/lè (樂斯樂則之樂音洛), 興 xīng, 間 jiān, 幾 jǐ, 見 jiàn. The fanqie
  outcomes (博孤 bū, 昌恱 chuò, 於虔 yān) are right. Every unstated character's default reading was listed by script and
  checked; none is wrong for its line.
- **Grammar claims**, each true of its line: 與 with its object unsaid; X，Y也 and X者Y也; 謂之; 是故; 未之有也 / 吾未之聞也
  (pronoun object before the verb under negation); 焉往 (question word before the verb); 有…者; 於 marking the agent
  (棄於孔子); 況於; 殺人 'men killed'; 之 nominalising (夫子之不援, 君子之不教子, 人之易其言, 子之從於子敖來); 以手 after
  verb and object, 手援 before the verb; 也 marking a topic (求也, 聽其言也); 此之謂 (object fronted); 足之蹈之 (之 between
  subject and verb, then empty object); 不亦宜乎 expecting yes; 莫大焉 (焉 = 於是).
- **Echo checks with no change:** 4A.10 l "does violence to himself … throws himself away" (lexical meanings of 暴, 棄;
  the i differs), 4A.12 chain, 4A.15, 4A.17 "Now the world is drowning", "save it with the Way … save her with your hand"
  (shape forced by the Chinese, verbs differ), 4A.19 question-and-answer (forced), 4A.27 "real stuff".
- **Unit 7 來:** the note's "may be a particle … neither commentator glosses it" is true (Zhao Qi 盍歸乎來歸周也).
- **about.txt**: book, chapters ("the last nineteen of its twenty-eight"), speakers, argument, three slips, no
  punctuation — all true; one phrase changed (above).

## Owner decisions
1. 底 printed dǐ (the edition's form; Zhao Qi's 厎 is zhǐ; Zhu Xi marks no reading). Open doubt: 厎豫 is often read
   zhǐ yù; if the owner prefers, change the three tokens in unit 40 to 底=zhǐ and the note.
2. 養 printed yǎng against Zhu Xi's 養去聲 (as earlier parts).

## Glossary notes
(For the glosser; glossary_seed.py not edited.) The drafter's NEW KEYS and "Glosser, please also note" lists are accurate.
Additions: 底 — give "dǐ = 致 'to come to' (瞽瞍底豫, 4A.28; Zhu Xi 底致也; Zhao Qi's text 厎, read zhǐ)"; 適 — zhé =
過 'to blame' (Zhu Xi 音謫; Zhao Qi 適過也); 他 in 他日 stays tā.

## Pass 2 — glossary

Every entry glosser wave 5 added (69), rewrote (29) or broadened (79), and the POLY addition 逢, read against its uses in mencius-17 and mencius-18: sense, pinyin (against Zhu Xi's fanqie and 音 marks where he gives them), classical sense only. Every Chinese quotation after "Zhu Xi:" / "Zhao Qi:" re-matched against source/kanripo (KR1h0015) and source/witness (KR1h0002) with parentheses and line breaks stripped: all verbatim; but nine were words of another commentator inside Zhu Xi's note (孔氏曰, 林氏曰, 吕氏曰) and are now attributed in the seed's house form "X, quoted by Zhu Xi:". Every broadened published key (mencius-glossary.json) keeps its published text as an unchanged prefix. Pinyin given in the unit notes of both parts agrees with the entries. glossary_seed.py fixed by script (/tmp/mgc17/fix.py, fix2.py); units.py not changed.

Glosser's doubts settled: unquoted 爭 淑 廉 疾 膏 搏 抽 濱 東海 奪 are correct as senses (淑, 廉, 疾 now carry a quotation because one exists; the others have no commentary gloss and stand). 閒: 適過也閒非也 is Zhao Qi's gloss, but the contiguous string is only in Zhu Xi's text (趙氏曰適過也閒非也; Zhao's own print has 適過也 … 閒非, apart), so the entry's form "Zhu Xi … citing Zhao Qi" is right; 適's "Zhao Qi: 適過也" is verbatim in the witness too. 底: dǐ kept (the edition prints 底, Zhu Xi glosses 底致也 and marks no reading); the entry now says Zhao Qi's 厎 is read zhǐ, as unit 40's note does. 先生: the rewrite's 'Master' (4A.24) is right, but its kept old sense cited 'Zhu Xi: 父兄, 3B.9' — there is no 先生 in 3B.9 and no such gloss in Zhu Xi's Mencius (it is his Analects 2.8 note); removed. 逢 féng / páng (薄江反) right. Unit notes: no contradiction left (18/18's 當 'should' now matches the entry); 17/27's note writes 'Zhao Qi: 閒非也' where the witness prints 閒非 without 也 — Zhu Xi's quotation of Zhao, not wrong in substance, left.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 先生 | 4A.24 | WRONG CITATION: 'the elders (Zhu Xi: 父兄, 3B.9)' — no 先生 in 3B.9 and no such gloss in Zhu Xi's Mencius (it is his note on Analects 2.8); the Analects sense dropped (unpublished key, rewrite allowed); 'a senior' in the first clause covers 6B.4 | fixed in glossary_seed.py |
| 底 | 4A.28 | doubt settled: dǐ kept (the edition prints 底, Zhu Xi marks no reading); the entry now says, as unit 40's note does, that Zhao Qi's 厎 is read zhǐ | fixed in glossary_seed.py |
| 太公 | 4A.13 | 'later Lü Wang' implied a change of name; 'also called' | fixed in glossary_seed.py |
| 容 | 4A.14 | MISATTRIBUTED: Lin's words (林氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |
| 率 | 4A.14 | MISATTRIBUTED: Lin's words (林氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |
| 毁 | 4A.21 | MISATTRIBUTED: the words are Lü's (吕氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |
| 全 | 4A.21 | MISATTRIBUTED: Lü's words (吕氏曰), quoted by Zhu Xi | fixed in glossary_seed.py |
| 譽 | 4A.21 | MISATTRIBUTED: Lü's words (吕氏曰), not Zhu Xi's; appended clause repeated 'praise, repute' and now names the phrase 不虞之譽 | fixed in glossary_seed.py |
| 盍 | 4A.13 | appended text was a bare parenthesis after '; '; the phrase now stands as its own clause | fixed in glossary_seed.py |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..18 after the fixes.
