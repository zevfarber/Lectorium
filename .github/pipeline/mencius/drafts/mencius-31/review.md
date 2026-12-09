# mencius-31 (7A.1–23) — review

Reviewer pass. Two passes were made over all 59 units, about.txt and the mencius-31 entries of emend.json. They were checked
against Zhu Xi (KR1h0015_016.txt, 盡心章句上, from the head 凡四十六章 to 7A.23) and Zhao Qi (KR1h0002_013.txt, from the head
of 卷第十三 to 7A.23). The difflib collation was redone over 7A.1–46 with graphic variants normalized. The non-graphic
differences in this part are the drafter's: 矣/也 (0), 猶/由 (17), 也/者 (34) and 可以/足以 (54), plus the three 己/已 places
that are emended (22, 43, 53). All of them are noted. No modern translation was opened. 7A.1, 7A.2 (正命, the toppling wall),
7A.4, 7A.9 (窮則獨善其身), 7A.13, 7A.15 (良知良能), 7A.16 and 7A.20 (三樂) were checked against memory of the familiar English
versions. The Han characters of `w` and `pas` are unchanged: a script compared them with the drafts copied to /tmp/mr31
before any edit.

`python3 build_mencius.py mencius-31 --check`: every non-glossary gate passes (59 units, 23 passages, 1123 tap-units). Only
glossary keys are missing.

## Emendations: verified
- **unit 22 得已焉 → 得己焉; unit 43 正已 → 正己; unit 53 以為已歸 → 以為己歸**: all three kept. 已 'already' gives no sense in
  any of them. Zhao Qi's text reads 己 in 43 (正己) and 53 (以爲己歸). In 22 his print has 巳, but his comment 得巳之本性 reads
  'himself'. Zhu Xi's comments on 22 (得已言不失已也) and 53 (已歸謂已之所歸) gloss 'oneself', printed with the same confusion.
  Each note opens with the required sentence. The emend.json 'why' texts are accurate, and emend.json was not touched.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n | minor | "so knowing comes first, and the first sentence gives the reason for the second" is not in Zhu Xi and is unclear (7A.1 opens with one sentence, not two). His point is that one can exhaust the heart only because one has searched out the pattern, that is, knows one's nature. | "— so knowing comes first: one can go to the end of one's heart because one knows one's nature." |
| 5 | w, l, n | minor | 盡其道 glossed "its way" / "the end of its way", with "its" referring to nothing. Zhu Xi and Zhao Qi (盡脩身之道) both mean the dying man's own way. | 其/his; l "having gone to the end of his way"; note "'going to the end of his way', the way he ought to go". |
| about | — | minor | "some modern editions and translations count one fewer" was asserted without a check. The only modern numbering in the sources (Kanripo's TLS finding aid, KR1h0001_013) numbers all forty-six chapters exactly as Zhu Xi does. | Softened to a conditional: "the numbers here are his; a numbering that divides the half-book differently may count one chapter fewer, and from 7A.13 on its numbers would then run one behind these, so … match a chapter by its opening words." The conventions' required note is kept. |
| 18 | i | style | "I hear you like going about persuading the lords" turned 子好遊乎 into a statement and added "I hear". | "Do you like going about persuading the lords? …" |
| 52 | w, l | style | 四體不言而喻 l "without speaking" leaves the speaker open. Zhu Xi: 四體不待吾言而自能曉吾意 (the limbs understand without *my* telling them). The note already says so, and Zhao Qi's 'men understand him' is noted. | 言/(one's) speaking; l "the four limbs, without (one's) speaking, understand." |
| 58 | n | style | The note did not say that the printed 焉於虞反 cannot be right: 於虞反 would give yú. | "(… printed 焉於虞反, which would give yú, a slip of the transcription; elsewhere in the edition it is 於虔反 or 於䖍反, which gives yān)". |

Counts: major 0, minor 3, style 3.

## Checked and kept
- **Drafter's doubts.**
  - 社禝 (41) is kept as printed. Zhu Xi's comment writes 禝 too, Zhao Qi has 社稷, and 禝 is a recorded form of 稷: graphic, named in the note.
  - 囂囂 áo áo as at 5A.7.
  - 畜 xù in 教之樹畜 (55) is kept. It is a verb paired with 樹, and Zhu Xi's 畜謂雞彘 names what is reared. He marks 畜許六反 (xù) for the verb at 7A.37.
  - 行 'a deed' (36): the modern xíng is printed against 行去聲, as 6B.2 does.
  - 斂 liǎn against 斂去聲, and 睟 suì against 睟音粹: the modern readings are printed and the notes say so (house rule).
  - 離 lí against 離力智反: noted.
- **Readings** checked against every mark of Zhu Xi in 7A.1–23:
  - 舍上聲, 樂音洛, 彊上聲, 好去聲, 亟去吏反, 句音鉤 and 好語皆去聲.
  - 見音現 (23, 52), 夫音扶 (24, 29), 欿音坎, 皥胡老反, 王與皆去聲 (44, 48), 長上聲下同, 知去聲 (38), 疢丑刃反, 分去聲 and 盎烏浪反.
  - 辟去聲, 衣去聲, 易斂皆去聲 and 勝音升.
  - 大他盖反 (53): kept. The note's account, that the mark fits the form 大公 while the print writes 太, is the only one the text allows.
- **Grammar claims**, each true of its line:
  - …者…也; 莫非…也; 是故; 乎 = 於; 所以; 無恥之恥 (fronted object with 之); X之於Y; 無所用; 何若人有 (fronted question phrase).
  - 臣之 (臣 as a verb); 且猶 / 而况…乎; 語 yù with two objects; 待…而後; 欿然; 如 as a descriptive suffix.
  - X不如Y之…也; 所…者; 親親 (verb + noun); 莫之能禦 (pronoun before the verb in a negative); 無 = 毋.
  - 以…為…; 不與存焉; …故也; 此之謂也; 非…不….
- **Attributions**:
  - Master Cheng (2, 16, 26, 27, 30, 33, 46, 52), Master Zhang (2, 42), Yang (27), Feng (28), Yin (25, 58), Li (37) and Lin (48), each as Zhu Xi quotes them.
  - "Zhao Qi, quoted by Zhu Xi" (8, 13, 19, 55) matches 趙氏曰 in the comment.
  - Every Zhao Qi item was checked against KR1h0002_013, including:
    - 三名 of destiny; 畏壓溺; Gaozong / Fu Yue and Xu You; 由 for 猶; 六卿之富者; 大辟; 皡皡; 仁聲樂聲雅頌.
    - 良甚也; 在襁褓; 希逺也; 無使人爲己所不欲; 至於達; 大丈夫; 重言是美之; 一井也; 食取其征賦.
- **Cross-references**:
  - Analects in house numbering: 2.3, 7.11, 12.9, 13.20, 15.23 (house 15.22–23 card) and 19.25.
  - Mencius: 1A.1, 1A.3, 1A.7, 2A.2, 2A.6, 2A.9, 3A.3, 3B.2, 4A.1, 4A.13, 4B.19, 5A.7, 6A.6, 6A.16, 6B.2, 6B.15 and 7B.31.
- **Quotation**: marks balance in every unit, Chinese and English (script check). No marks are in gloss slots. The 『』 / ‘ ’ cries in 53 are inside Mencius' speech.
- **Lines**: the lines of l match the w line breaks in every unit (script check).
- **House renderings**: 心 the heart, 性 nature, 仁 humaneness, 義 what is right, 禮 the rites (and 'courtesy' in 致敬盡禮, as earlier parts do), 君子 the gentleman, 良知 / 良能 'knowing / ability one has without learning it', 王者 a true king, 霸 a hegemon.
- **Echo checks with no change**:
  - 7A.1 i ("gone to the bottom of his heart") and 7A.2 i ("ordained").
  - 7A.4 i ("has its full measure within me").
  - 7A.9 i ("Kept low … raised high").
  - 7A.15 i (the "carried in arms" child).
  - 7A.20 i ("come to no harm", "nothing to blush for").
  - The l lines that the Chinese forces ("One who exhausts his heart is one who knows his nature").
- **about.txt**: accurate except the chapter-number sentence (changed above).

## Refused / not acted on
- 社禝 and 公孫丒-type glyphs: not emended and not noted as variants. They are graphic, and the drafter's choice stands.
- 7A.1 l "One who exhausts his heart is one who knows his nature" sounds like the familiar English, but …者…也 forces it, and the i differs. Kept.
- 7A.9 囂囂 áo áo against a possible xiāo xiāo: kept. It is the reading of 5A.7 in this edition's parts, and Zhu Xi marks none.

## For the glosser (beyond the drafter's lists)
- 盡其道: 其 'his', the way he ought to go (Zhao Qi 盡脩身之道).
- 言 in 四體不言而喻: Zhu Xi 不待吾言 'without my telling them'; Zhao Qi 'though his mouth does not speak, men understand'.
- 焉 yān (7A.23): the printed 焉於虞反 is a slip for 於虔反. Do not cite it as a reading.
- 亟 qì: also Zhao Qi 亟數也. 囂囂 áo áo: Zhao Qi's 囂囂自得無欲之貌 is quoted by Zhu Xi.
- 禝 needs its own character entry ('the edition's form of 稷', 7A.19) as well as the bound 社禝.

## Pass 2 — glossary

Glosser wave 9 was reviewed for mencius-29 to mencius-32 together. The method, the glosser's doubts and the list of restating broadens that were trimmed are in mencius-29/review.md, "Pass 2 — glossary". Zhao Qi divides Zhu Xi's 7A.36 into two, so his chapter numbers run one ahead from 7A.37. Every "Zhao Qi at 7A.N" was checked against Zhu Xi's numbering. The notes on 良能 / 良知 (Zhao Qi's 良甚也), 税 shuì, 豕, 行 xíng and 恥 agree with the entries. units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 心 / 天 | 7A.1 | appended part: "in 7A.1 (Zhu Xi: 而天又理…)" gave no sense, and the 天 run began with 而 | "the heart as what holds all the patterns and answers the myriad affairs (盡其心者, 7A.1; Zhu Xi: 心者人之神明…)"; "Heaven as where the pattern comes from (知其性則知天矣, 7A.1; Zhu Xi: 天又理之所從以出者也)" |
| 事 | 6B.9, 7A.1 | 'to serve' given twice, repeating the entry | only "to serve Heaven (所以事天也, 7A.1; Zhu Xi: 事則奉承而不違也)" kept |
| 恥 | 6B.14, 7A.6–7 | "to be ashamed …; shame;" repeated the entry | the two 7A.6–7 clauses kept, the second as "shame as part of one's nature" |
| 備 | 7A.4, 7A.33 | the second clause had no sense | merged under 'complete, fully present' |
| 囂囂 | 7A.9 | appended part began with a label, not a sense | "'content' (7A.9; Zhao Qi, quoted by Zhu Xi: …)" |
| 習 | 7A.5 | rewrite ended with a clause that repeated the first: "(習矣 'practised already', 7A.5)" | dropped |
| 逹 | 7A.24 | "also: 不逹" | "不逹" |
| 孩 | 7A.15 | "Zhu Xi: 孩笑 in 孩提二三嵗…", with a stray run before the quotation | "Zhu Xi: 孩提二三嵗之間知孩笑可提抱者也" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..32 after the fixes.
