# mencius-07 (2A.2–4) — review

Reviewer pass, two readings of all 36 units against Zhu Xi (KR1h0015_011, comments read in full), Zhao Qi
(KR1h0002_003, text and comment read in full), the conventions and the published mencius-04. The draft is
careful: every Zhu Xi and Zhao Qi attribution in the notes was checked against the two files, and nearly all
are exact. Polyphones are stated throughout (the gate passes). The only failures left in
`python3 build_mencius.py mencius-07 --check` are glossary coverage (the glosser's new keys).

Counts: **major 0 · minor 10 · style 9**.

## Drafter's flags: decisions

- **Unit 6 男→勇.** Verified. Zhao Qi's text reads 子好勇乎, and the speech is about 大勇. Kept.
- **Unit 35 水→永.** Verified. Zhu Xi glosses 永長也, Zhao Qi reads 永言配命, and the same Kanripo
  transcription prints 永言配命 where Mencius quotes the line again in 4A.4 (KR1h0015_013). That evidence
  is now in the note and in `emend.json`.
- **Unit 34 已→己 in 自已求之者.** **Emended.** Only 己 makes sense ('sought by oneself'). This is the
  graphic 己/已 confusion of the house's other emends, which run both ways (mencius-08 has 正已→正己 for 2A.7).
  Zhao Qi's transcription is no counter-witness: in this same chapter it writes 巳/已 for 己 (以惡聲加巳巳必…,
  非已所好之君, 自已作孼者, 禍福由已). The note now says that the commentaries' prints share the slip, and
  names both of Zhu Xi's prints (福之自已求者, 禍之自已求者). The `emend.json` "why" is rewritten to match.
- **"Beigong You" for 北宫黝.** Correct; kept.
- **Lin 林氏 "(probably Lin Zhiqi 林之奇)".** This is the usual identification of the 集注's 林氏, and the
  hedge is honest. Kept.
- **鄒氏 = Zou Hao 鄒浩.** This is the standard identification for the 集注. Kept.
- **吾不惴焉.** The causative reading 'I would not put him in fear' stays in l and i. Zhu Xi glosses 惴，恐懼之也,
  and Zhao Qi paraphrases 不當輕驚懼之. The note was muddled ("the words also allow 'to be afraid of him'"
  and then "the first sense"). It now gives Zhu Xi and Zhao Qi together, then the rhetorical-不 alternative.
- **Speaker of 宰我子貢善為說辭 (unit 17) and 昔者竊聞之 (unit 19).** Gongsun Chou, as the draft has it.
  Zhu Xi says of both 林氏以為皆公孫丑之問，是也. Zhao Qi's alternative, that Mencius speaks the first half
  of 17, is given correctly (言人各有能，我於辭言命敎則不能如二子). Kept.

## Changes (unit · field · severity · what · done)

| unit | field | sev. | what | done |
|---|---|---|---|---|
| 0 | n | minor | Zhao Qi on 不異: his subject is the ruler, helped by Chou's minister (輔君行之亦不異於古霸王之君), not "you". | rewritten, with the Chinese |
| 3 | n | style | "he says no more of him" was filler that cannot be verified. | cut |
| 3 | i | style | Echoes of a famous modern version ("…when his skin was pierced"; "harsh word(s) came his way … return"). | rephrased |
| 6 | n | minor | 惴 note was self-contradictory about which sense Zhao Qi takes. | untangled; Zhao's words quoted |
| 6 | i | style | "I go forward" closely echoes a famous version; now follows Zhu Xi's 往而敵之. | "I will go out and face them" |
| 7 | w, l, n | minor | 又 glossed and rendered "again", which suggests a repetition. Zhu Xi's 又不如 means 'moreover, further'. | "moreover" |
| 8 | i | style | "Gaozi says" in i, "Gaozi said" in l. | made past |
| 9 | i | minor | "when the qi is wholly bent on something": qi is not "bent on" anything. Zhu Xi: 氣之所在專一. | "wholly gathered in one place … in turn" |
| 12 | w | minor | 于 glossed "(all)". | "(throughout)" |
| 14 | n | minor | "made nothing of what is right" misreports Zhu Xi's 不復以義為事. | "no longer made what is right his work", with the Chinese |
| 15 | i | style | "with no idea what he had done" echoes a famous version; "tugged at every shoot" adds 'every'. | "quite unaware of the harm"; "the shoots" |
| 18 | i | minor | Final sentence garbled the logic ("If Confucius would not claim … what a thing that is to say!"); "what a thing to say" also echoes a famous version, twice. | "How can you say such a thing?" … "Confucius himself would not lay claim to being a sage — how can you say such a thing of me?" |
| 26 | n | style | Note said 其 is "any ruler's" while quoting Zhu Xi's 'a man's'. | says Zhu Xi's 人, and that 政 makes him a ruler |
| 29 | n | minor | The explanation of 力不贍 credited to Zhu Xi is Zhao Qi's (以己力不足而往服就於人); Zhu Xi only glosses 贍足也. | re-attributed |
| 32 | i | style | "bind my window and door up tight" echoes a famous version of the Ode. | "lash my window and door fast" |
| 34 | n | minor | "自己求之 'seek it from oneself'" contradicts l ("sought by oneself"). Note must say the commentaries' prints share the slip. | "'oneself seeks them': one brings them on oneself"; both Zhu Xi prints named; Zhao's general 已/巳-for-己 noted |
| 35 | n | minor | Zhao Qi's 帝乙慢神震死 was given as fact ("like Di Yi"); the Shiji tells it of Wu Yi 武乙. | "the Shang king who …" (Zhao names him Di Yi; Shiji: Wu Yi) |
| 35 | n | style | Add the 4A.4 print 永言配命 as evidence for the emend. | added |
| — | emend.json (34, 35) | style | "why" texts brought into line with the notes (34: no witness decides, Zhao's transcription confuses 己 throughout; 35: 4A.4). | done; other parts' entries untouched |

## Checked and refused (no change)

- 撓 náo (Zhu Xi 奴效反 = nào), 慊 qiè (口簞/口刼二反), 舍 shè (name, unit 4 self-reference) / shě (15, 20),
  長 cháng (10) / zhǎng (15 ×5), 土 dù (32): all correct and stated, and each departure from Zhu Xi is noted.
- 王 in unit 26 carries no stated reading. 王 is not in POLY, and the noun is the glossary default, so this is not an error.
- 教 jiào (18) agrees with the glossary entry, so it is kept.
- Zhao Qi variants 敢問 (8), missing 曰不同道 (21) and missing 曰 before 然則 (23) were verified in KR1h0002_003.
  Graphic variants are correctly left unnoted.
- Zhu Xi's comment prints 因屈 for 困屈 (unit 16). The note quotes 困屈 silently. This is in a comment, not the text, so it is left as is.
- About: "the duellist's" for Beigong You is loose next to Zhu Xi's 刺客之流, but not wrong. Kept.
- 2A.2 i was checked against memory of the famous versions. What remains in common is the literal sense
  ("fill the space between Heaven and Earth", "helping the sprouts grow", "not only no use") and needs no change.
- The "Mao 155/235/244" Ode numbers and the Analects references (11.3, 7.34, 16.1) in the notes are correct.

## Glossary fixes

For the glosser, who is also editing `glossary_seed.py`. These cover only entries whose senses this part needs
or whose current wording is wrong for the Mencius. Where an entry is already in `mencius-glossary.json`
(土, 長, 舍, 志), the fix only broadens it; 塞 is a first use here.

- `POLY`: add 土 (dù in 桑土), 慊 (qiè here, qiàn 2B.2 吾何慊乎哉, Zhu Xi 口簟反) and 汙 (wā here, wū 'dirty' elsewhere).
- 土: tǔ — earth, land; one's native soil, home ground; read dù in 桑土 'the bark of the mulberry root' (Odes 鴟鴞, quoted 2A.4; Zhu Xi: 土音杜，桑土桑根之皮也)
- 長: cháng — long, length (長短 'long and short'); to be strong in, to excel at (惡乎長 'in what do you excel?', 2A.2); read zhǎng 'elder, senior; the eldest; to grow; to be older than' (長者 'an elder'; 長 'elders'; 助長 'to help (it) grow', 2A.2; Zhu Xi: 長上聲)
- 舍: shě — to let go, to release, to leave off, to set aside (姑舍是 'set this aside for now', 2A.2; Zhu Xi: 舍上聲); read shè 'a lodging; to lodge'; shè, the personal name of Meng Shishe 孟施舍, used alone when he speaks of himself (舍豈能為必勝哉, 2A.2; Zhu Xi: 舍去聲)
- 塞: sè — to fill, to fill up without a gap (塞于天地之間, 2A.2; Zhu Xi: 充塞無間); to block, to screen off; read sāi 'to stop up', sài 'a frontier pass'
- 霸: bà — a hegemon: the leader of the lords by force, like Duke Huan of Qi and Duke Wen of Jin (霸必有大國, 2A.3; Zhu Xi: 霸若齊桓晉文是也); to become hegemon (以力假仁者霸, 2A.3)
- 孔子: kǒng zǐ — Kongzi, 'Master Kong': Confucius (551–479 BC), whom Mencius held the greatest of all sages (自生民以來未有孔子也, 2A.2)
- 有若: yǒu ruò — You Ruo: the disciple of Confucius elsewhere called Master You 有子; one of the three whose praise of Confucius Mencius quotes (2A.2)
- 泰山: tài shān — Mount Tai, the great mountain of the east, in Lu (泰山之於丘垤 'Mount Tai to mounds and anthills', 2A.2)
- 伊尹: yī yǐn — Yi Yin: a man of learning in You Shen 有莘 whom Tang sought out, who served Tang as chief minister and overthrew Jie (Zhu Xi on 2A.2); one of Mencius' three sages, who would serve any lord (何事非君)
- 氣: qì — qi: breath, and the vital energy it carries that fills the body (氣體之充也, 2A.2); 浩然之氣 'the vast-flowing qi' (2A.2); the voice, tone of voice
- 志: zhì — intent, what the heart is set on; the will, where the heart goes (Zhu Xi: 心之所之), the commander of qi (志氣之帥也, 2A.2)
- 次: cì — next, second, the one after (志至焉氣次焉 'the will is the utmost, qi comes next', 2A.2; Zhu Xi: 氣即次之); a halt, a stopping
- 約: yuē — the essential, the vital point (守約 'to hold to the essential', 2A.2; Zhu Xi: 約要也); straitened means, poverty; restraint, to hold in check
- 帥: shuài — a commander, a general (志氣之帥也 'the will is the commander of qi', 2A.2); to lead
- 正: zhèng — to correct, to set straight; upright; to count on beforehand (必有事焉而勿正, 2A.2; Zhu Xi: 正預期也)
- 等: děng — to rank, to grade (等百世之王, 2A.2; Zhu Xi: 差等); a grade, a rank, a step of a stair
- 徹: chè — to take (徹彼桑土, Odes, quoted 2A.4; Zhu Xi: 徹取也，直列反); to clear away
- 永: yǒng — long, ever (永言配命 'long be mindful to match the mandate', Odes 文王, quoted 2A.4; Zhu Xi: 永長也)
- 己: jǐ — oneself, one's own (自己求之 'oneself seeks them', 2A.4; 反求諸己, Zhu Xi on 2A.2); read yǐ as the edition's writing of the final particle 已
- 持: chí — to hold, to keep hold of (持其志 'hold to one's will', 2A.2); to hold up, to support
- 慮: lǜ — to reckon, to calculate beforehand (慮勝而後會 'to reckon on victory, then join battle', 2A.2); to take thought
- 兼: jiān — to combine, to have both (孔子兼之, 2A.2)
- 具: jù — complete, entire; 具體 'to have the whole body' (具體而微, 2A.2; Zhu Xi: 有其全體)
- 趨: qū — to hurry, to run (今夫蹶者趨者; 其子趨而往, 2A.2; Zhu Xi: 趨走也); to quicken one's step
- 受: shòu — to receive, to accept; to take (an affront) (不受於褐寛博, 2A.2; Zhu Xi: 不受其挫也)
- 待: dài — to wait for, to wait on, to depend on (王不待大 'being king does not wait on size', 2A.3); to receive, to treat
- 宋: sòng — the state of Song, where the heirs of the Shang kings were enfeoffed (宋人 'a man of Song', 2A.2)
- 閔子: mǐn zǐ — Master Min: Min Ziqian 閔子騫, disciple of Confucius, praised for virtuous conduct (2A.2)
- New keys, notes for whoever writes them: 汙 wā 'low' (Zhu Xi: 汙音蛙，汙下也), and say it is the character also read wū 'dirty'; 撓 náo 'to bend, to flinch' (Zhu Xi: 奴效反), and note the old nào; 慊 qiè 'satisfied, content' (Zhu Xi: 快也足也), with the 2B.2 qiàn to follow; 間 jiān 'the space between' (天地之間); 會 huì 'to join battle' (Zhu Xi: 合戰也); 縮 suō 'straight, in the right' (Zhu Xi: 縮直也; Zhao Qi: 縮義也); 般 pán 'to make merry' (般音盤); 敖 ào 'haughty' (敖音傲).
