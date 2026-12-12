# mencius-04 (1B.5–10) — review

Reviewer pass, two passes over all 23 units, about.txt and the mencius-04 entries of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_010.txt — the 1B.5–10 text and commentary are in juan 010, lines 371–470,
not 011) and Zhao Qi (source/witness/KR1h0002_002.txt, lines 145–235). No modern translation opened.

`python3 build_mencius.py mencius-04 --check`: every non-glossary gate passes. The only failures are
missing glossary keys and entries, which belong to the glosser who is working at the same time.

## Emendations — both verified, kept
- unit 0 毁諸己乎 → 已: Zhu Xi paraphrases 王問當毁之乎且止乎; Zhao Qi's text reads 毀諸已乎, glossed 巳(=已)止也.
  The sense allows only 已.
- unit 6 王曰己之 → 已: Zhao Qi reads 王曰已之 (巳之者去之也); Zhu Xi's own gloss is printed 己罷去也 by the same
  confusion. Correct.
- The notes open with the required sentence. The unit 0 note now says that the slip is the transcription's
  (conventions), and "often", not "throughout": the same juan prints 已 correctly in many places.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n | minor | 宣 'the Proclaimer' is an invented meaning for the posthumous name | cut: "宣 Xuan is his posthumous name" |
| 0 | n | minor | "Zhao Qi, quoted by Zhu Xi, says it stood at the foot of Mount Tai": Zhu Xi's quotation has only 太山明堂; 泰山下 is in Zhao Qi's own text | attribution made exact |
| 0 | n | minor | blamed the 己/已 slip on "the Siku copy … throughout" | now "Kanripo's transcription … often" |
| 2 | n | major | "five short lines, each a topic and a comment with no verb": false, since 譏, 征, 無, 孥 are verbs; and "twenty characters" is wrong (there are 22) | "a terse comment … twenty-two characters" |
| 3 | n | minor | "(tied at both ends)" was presented inside Zhu Xi's glosses but is not his | replaced with his words 無底曰橐，有底曰囊 |
| 7 | n | minor | Zhu Xi's 恥於下問 / 不足與有為 rendered loosely ("ashamed to ask … not worth working with") | "ashamed to ask those beneath him … not one to do great things with" |
| 8 | n | major | Zhao Qi on 亡 said to include "driven out"; his comment is 今日為惡當誅亡 | restated with the Chinese quoted |
| 9 | w, l, n | minor | 舍 "let (them) go" did not match Zhu Xi (舍之 = not employ them) or the i "pass them over" | "set (them) aside" |
| 11 | n | major | Zhu Xi's 至於國人則其論公矣 rendered "judge in public"; 公 means "impartial" | "their judgement is impartial (其論公矣)" |
| 11 | n | minor | the Analects saying cited as 15.28; our Analects (Zhu Xi's count) numbers it 15.27 | 15.27, and Zhao's other half 衆惡之必察焉 noted |
| 11 | n | trivial | "as for that sense in the Analects" was unclear | cut |
| 12 | w, l, i | minor | the saying inside Mencius' unquoted continuation used 「」 / “ ”, while unit 18 uses 『』 / ‘ ’ | 『』 / ‘ ’; header comment updated to "(12, 18)" |
| 13 | i | minor | "you may be called the people's father and mother" drifts from 可以為 "can be" | "only then are you fit to be father and mother to your people" |
| 16 | w, l, i | major | 一夫 "a lone fellow" (l) sits close to the familiar "mere fellow"; "a man on his own" (i) is unclear English ("a man on his own named Zhou") | l "a lone man"; i "a lone man — a man everyone has deserted … the punishment of Zhou, a lone man". 賊 'despoiler' / 殘 'wrecker' kept: clear, and not the familiar robber/ruffian or mutilator/crippler pairs |
| 16 | n | major | the Ming claim came from the drafter's memory ("had it … struck from the text set for the examinations") | softened and dated: "usually listed among the many passages cut from the abridged Mencius (孟子節文, 1394) that the first Ming emperor had made for the examinations, and restored to them some twenty years later." Owner: cut it if an unsourced historical note is unwanted |
| 17 | n | minor | "the Way of the former kings, as Zhao Qi says": Zhao has 先王之正法 | quoted exactly |
| 17 | n | minor | "— exactly what angers him in his carpenters" was given as Zhu Xi's | his words quoted; the inference now reads as ours |
| 17 | i | trivial | "cut them down and make them smaller" could mean felling the trees | "hew them down to a smaller size" |
| 19 | w | minor | 勝 'defeat' had no reading stated, although 勝 shēng appears two units earlier (polyphone rule) | =shèng |
| 20 | i | minor | 取 was "keep" in i but "take" in l and later in i | "Some tell me not to take Yan; others tell me to take it" |
| 21 | n | minor | 獨夫 called "the word of 1B.8"; the text there has 一夫, and 獨夫 is Zhu Xi's word | "Zhu Xi's word for the 一夫 of 1B.8" |
| about | — | minor | "later emperors found dangerous" (plural, unsourced); "in each (chapter) Mencius turns the king's words back" (not true of 1B.9–10); "open markets" for 關市譏而不征 | "rulers long found uneasy reading"; "again and again"; "untaxed passes and markets"; "choose and dismiss ministers" |

Counts: major 5, minor 14, trivial 3 (22 changes).

Checked and found true (no change): all Odes identifications (正月 Mao 192, 公劉 Mao 250, 緜 Mao 237); 公劉
后稷之曾孫, 大王公劉九世孫, 古公大王之本號; the well-field, 世祿, 關市 and 澤梁 glosses; 士師 and its 鄉士/遂士; 世臣/親臣;
昨日; 如不得已 and Zhao's other reading; the 民之父母 quotation from the Great Learning commentary; 放置也 and
成湯放桀于南巢; 賊害也/殘傷也 and Wang Mian; 巨室大宫, 工師/匠人, 姑且也; 璞, 鎰二十兩, Fan Zuyu; Zhu Xi on 史記 and
序說; Zhang Zai; 簞/食 sì/運轉也; Zhao Qi on 萬乘, 五旬, 天殃, 三仁. Variants checked against Zhao Qi: 裹囊, 亶甫,
當是詩, 謂 for 見 (1B.9). Polyphones checked on every token: one omission, 勝 in unit 19, fixed.

## Refused findings / owner decisions
1. **勝 'to be equal to' (unit 17): kept shēng.** The drafter's shēng follows the Analects (10.5, published
   as shēng) and the Daodejing glossary. But mencius-01 (1A.3 不可勝食) gives modern shèng, with Zhu Xi's
   shēng noted. So the Mencius parts disagree. Owner: pick one. shēng matches the Analects; shèng matches
   the 1985 standard and mencius-01. If shèng, change unit 17's two tokens and the note.
2. **Ming note (unit 16)**: kept, in the softened form. Cut it if any doubt remains.
3. **簞食壺漿 "baskets of rice, pots of drink"**: "baskets of rice" is the obvious rendering (Legge 1861 has it
   too). Kept.
4. **Binding of 四者 and 九一**: both arguably mean what their parts mean. Kept as the drafter bound them,
   since the glosser is already writing the keys. Owner may unbind.
5. **Unit 20 repeats unit 19's note on the 史記 dating.** Kept, as harmless.
6. **Header comment "已 yǐ (0, 6, 22)"** lists readings that the tokens do not state. 已 has only one
   reading here, so there is no gate issue. Left as is.

## Glossary fixes
(For the glosser. These are seed entries that this part uses for the first time and that lack the
Mencius sense, or have it wrong. Each is the full corrected entry; the glosser should also drop the
Analects citations when rewriting, as conventions require.)
- 彫: "diāo — to carve, to engrave (彫琢 'carve and polish' jade, 1B.9); to wither, to fade and fall (of leaves), later written 凋"
- 征: "zhēng — to levy, to tax (關市譏而不征 'inspection but no levy', 1B.5; Zhu Xi: 征稅也); to march against, to make a punitive campaign (征伐)"
- 見: "jiàn — to see; jiàn 'to have an audience with, to call on' (孟子見齊宣王, 1B.7, 1B.9 — modern practice reads jiàn); read xiàn 'to appear, to show oneself'; xiàn 'to present (someone) to'; jiàn before a verb, passive: 見惡 'to be disliked'"
- 傳: "chuán — to hand on; what is handed down; read zhuàn 'a record, the written tradition' (於傳有之 'in the records there is', 1B.8; Zhu Xi: 傳直戀反); zhuàn also 'a commentary'"
- 誅: "zhū — to punish, to put to death as a criminal (誅一夫紂 'the punishing of the lone man Zhou', 1B.8: just punishment, against 弑 murder of a lord); to blame, to rebuke (Zhu Xi: 責也)"
- 賊: "zéi — to harm, to do violence to (賊仁 'despoil humaneness', 1B.8; Zhu Xi: 賊害也); one who does so, a despoiler (謂之賊, 1B.8); a robber, an outlaw"
- 殘: "cán — to injure, to maim (賊義者謂之殘, 1B.8; Zhu Xi: 殘傷也); one who wrecks what is right, a wrecker; cruel, violent"
- 一夫: "yī fū — a lone man: a ruler all have deserted and who is no longer a lord (1B.8; Zhu Xi: 衆叛親離，不復以為君; the Documents call him 獨夫紂)"
- 已: "yǐ — to stop, to leave off (毁諸已乎 'destroy it, or stop?', 1B.5; Zhao Qi: 止也); with an object, to dismiss (王曰已之, 1B.6; Zhu Xi: 罷去); final particle, 'and that is all' (而已矣); too, excessively"
- 勝: "shèng — to defeat, to overcome (齊人伐燕勝之, 1B.10); shēng 'to bear, to be equal to' (能勝其任 'equal to his charge', 1B.9; Zhu Xi: 勝平聲)" — see owner decision 1 on shēng/shèng
- 大: "dà — great, large; read tài in 大王 'the Great King', Danfu, grandfather of King Wen (1B.5; Zhu Xi: 大音泰)"
- 父: "fù — father; read fǔ in a man's name or title (古公亶父, 1B.5)"
- 率: "shuài — to follow, to go along (率西水滸 'following the rivers' banks westward', 1B.5; Zhu Xi: 率循也); to lead; read lǜ 'a rule, a ratio'"
- 方: "fāng — a region, a quarter, a direction; then, just then (爰方啟行 'thereupon at last set out', 1B.5; Zhao Qi takes it as 四方 'in all directions'); a method, a means"
- 家: "jiā — a family, a house; a great house, the domain of a minister (國家 'the state and its great houses', 1B.9)"
- 識: "shí — to know, to recognize (何以識其不才, 1B.7); read zhì 'to remember' (Zhu Xi: 識音志)" (shí first, because that is the Mencius' sense here; to broaden only, the glosser may keep zhì first and add the 1B.7 sense)
- 寡: "guǎ — few, scant; a modest word for oneself, 'of little virtue' (寡人 'I', a ruler's word for himself); 寡 'a widow' (老而無夫曰寡, 1B.5)"
- 獨: "dú — alone, only; the old without children (老而無子曰獨, 1B.5); 獨夫 'the lone man' (Zhu Xi on 1B.8)"
- 孤: "gū — an orphan, the young without a father (㓜而無父曰孤, 1B.5); alone, solitary"
- 治: "zhì — to govern, to put in order; to be in good order (四境之内不治, 1B.6; Zhu Xi reads this 去聲, modern practice zhì for both)"
- 國人: "guó rén — the people of the state, above all of its capital (1B.7)"
