# mencius-27 (6A.10–20) — review

Reviewer pass. Two passes were made over all 34 units, about.txt and the mencius-27 entries of emend.json, checked against Zhu
Xi (KR1h0015_015.txt, lines 176–290) and Zhao Qi (KR1h0002_011.txt, lines 186–309). The difflib collation was redone. The
non-graphic differences are the drafter's three: 辯 (6), 大小 (16) and 弗能奪 (22). All three are noted. Zhao Qi's 於已 (15, 26) is
his print's 己/已 confusion. No modern translation was opened. Fish and bear's paw (6A.10), 求其放心 (6A.11), 大體小體 (6A.15) and
天爵 (6A.16) were checked against memory of the familiar English versions. The Han characters of `w` and `pas` are unchanged.
Only one token boundary moved (unit 13).

`python3 build_mencius.py mencius-27 --check`: every non-glossary gate passes (34 units, 11 passages, 1005 tap-units). Only
glossary keys are missing.

## Emendations: verified
- **unit 16 犬 → 大**: kept. Zhao Qi reads 養其大者, Zhu Xi's comment 貴而大者心志也 answers it, and the parallel requires it.
- **unit 28 梁 → 粱 (the drafter asked whether this is graphic)**: kept as an emendation. 梁 is sometimes written for 粱 in old
  texts (膏梁 occurs elsewhere). But 梁/粱 are two characters, not two forms of one (unlike 宫/宮 or 髙/高), so the "graphic, not
  noted" rule does not cover them. Zhu Xi's own gloss on this very line in the same transcription reads 粱美榖, and Zhao Qi reads
  膏粱. The 梁 is therefore taken as the transcription's slip. The loan-writing point was added to the note and to the emend
  'why'.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 13 | w, l, n | **major** | The punctuation was misplaced: 則知惡；之心不若人, with 之 glossed "(when one's)" and a note calling it "unusual … the bare subject marker or 'one's'". The sentence is 指不若人則知惡之；心不若人則不知惡: 之 is the object of 惡 (Zhao Qi: 而反惡指). | w: 惡=wù/dislike \| 之；/it; \| 心/(when one's) heart. l: "knows (to) dislike it". The note was replaced: "惡之 'to dislike it', 之 being the finger; the second 不知惡 has no object." |
| 32 (and header) | w, n | minor | 教 was jiāo, against the house's jiào in every earlier part (mencius-02 … -24, including 'to teach' with a person as object). The note also carried a drafting remark addressed to the reviewer. | 教=jiào. Note: "教 jiào 'to teach', the house reading of the verb in every part (modern speech also says jiāo for teaching a skill)." |
| 29 | l, n | minor | l "This moreover is the one that most helps the inhumane" misread 甚 (Zhu Xi: 深助於不仁). The note glossed 與 yù 'to help', yet called it "read as 'to take part in'", and said "Zhao Qi: Zhao reads". | l "This moreover is helping the inhumane in the extreme." Note: "與 yù 'to side with, to take part in', the reading of 與 before 於 (Zhu Xi glosses it 'to help', 與猶助也, and marks no reading)". Also "Zhao Qi reads 與 as 'to join in'". |
| 27 | n | minor | "Zhu Xi: a minister of Jin (晉卿也) — the title of the head of the Zhao house" put the drafter's information inside Zhu Xi's words. | The identification was moved out ahead of "Zhu Xi:". |
| 28 | n | minor | Zhao Qi's reading of 膏粱, which differs from Zhu Xi's ('fat meat and fine grain'), was missing. | Added: Zhao Qi takes 膏粱 as one thing, fine millet rich as fat (膏粱細粱如膏者也). |
| 4 | i | minor | "It is not only the worthy who have this heart; all men have it. The worthy simply manage not to lose it" is a near-verbatim echo of the familiar English. | "This heart is not the worthy's alone; every man has it. What marks the worthy is only that they have kept from losing it." |
| 5 | i | minor | "Here is a basket of rice and a bowl of broth" is the familiar opening. | "Take a single basket of rice and a single bowl of broth, with a man's life hanging on them: …" |
| 11 | i | minor | "going after the heart that has strayed" is the familiar wording of 6A.11. | "it is only to seek out the heart one has let stray." |
| 31 | w, l | style | 荑 "darnel" (Lolium) is the wrong plant. Zhu Xi: a grass like grain (草之似榖者), i.e. 稊 wild millet. | "wild millet" |
| 33 | i | style | The familiar shape ("in teaching … uses compasses and square, and the learner, too, must use…"). | "never teaches without the compass and the square, and those who learn from him must never work without them either." |
| 28 | n | style | "Greater Elegantiae" against the house's "Greater Odes" with Mao number. | "the ode 'Already Drunk' in the Greater Odes (大雅既醉之篇; Mao 247)" |
| emend.json 27/28 | why | style | The loan-writing point was not addressed. | Sentence added (see above). |

Counts: major 1, minor 7, style 4.

## Checked and kept
- **Readings**: 鄉 xiàng = 嚮 (鄉為並去聲; stated), 信 shēn = 伸 (信與伸同; stated), 聞 wèn (聞去聲; stated), 種 zhǒng, 食 sì
  (音嗣), 嘑 hū (呼故反 → hù; modern printed, noted), 蹴 cù, 辟 bì, 喪 sàng, 樂 lè, 要 yāo, 場 cháng, 檟 jiǎ, 樲 èr, 荑 tí, 稗
  bài, 彀 gòu, 適 shì, 為 wèi/wéi as Zhu Xi marks (為之之為並如字), 與 yǔ/yú/yù.
- **Grammar claims**, each true of its line: 所 + verb; 舍…而取…者也; 甚於; 不為苟得 (Zhu Xi 得得生也); 由是; 非獨…也; 嘑爾 / 蹴爾
  (爾 as manner suffix); 此之謂; 無以小害大 (無 = 毋); 以…為; 先立乎其大者.
- **Zhu Xi on 此/比 (22)**: rendered correctly, including the transcription's 於兼為短 for 於義為短 ("as printed"). Zhao Qi's SBCK
  text reads 此, as the note says.
- **Attributions**: Master Cheng (8, 10, 11), Fan Jun's 心箴 (22), Yin (28, 31), Zhao Qi quoted by Zhu Xi (30). Every Zhao Qi item
  was checked: 熊掌以喻義, 有甚於生者謂義也, 苟利而求生, 不絜之亦由其小, 辯, 無名指者非手之用指也, 類事也, 灌漑而養之, 頭頸貴者也指拇賤者也,
  所謂酸棗也, the physician reading of 狼疾, 豈但, 大體心思禮義, 天爵以德人爵以禄, 晉卿之貴者也, 與作不仁之甚者, 亡猶無也, 熟成也,
  彀張也, 規所以爲圜也.
- **Quotation**: every continuation is unquoted per the header. 6A.15's exchanges are quoted speech by speech. Marks balance.
- **House renderings**: 仁義, 忠 wholeheartedness, 信 good faith, 心 the heart, 大人/小人 great man / small man.
- **Echo checks with no change:** 6A.10 l "Fish is what I want" (forced by 魚我所欲也; i differs), 6A.11 "Humaneness is man's heart",
  6A.15 "This is what Heaven has given us" (forced), 6A.16 "ranks that Heaven gives", 6A.17 "Whomever Zhao Meng has honoured…".
- **about.txt**: accurate. The two emendations it names stand.

## Glossary notes (for the glosser)
The drafter's lists stand, with these corrections and additions:
- 教: **jiào** (not jiāo). The existing 敎/教 entries already say so.
- 荑 tí: 'wild millet, a grass like grain' (Zhu Xi 草之似榖者), not 'darnel'.
- 與 yù 'to side with, to take part in' (6A.18 此又與於不仁之甚者也; Zhu Xi 與猶助也; Zhao Qi 與作).
- 膏: add Zhao Qi's 膏粱細粱如膏者也 beside Zhu Xi's 膏肥肉. 粱 liáng 'fine grain' (emended).
- 惡 wù 'to dislike' with object 之 (6A.12 指不若人則知惡之).
- 狼: add Zhao Qi's 狼籍 reading of 狼疾 (a muddled healer) beside Zhu Xi's sick wolf.

## Pass 2 — glossary

Glosser wave 8 was reviewed for mencius-25 to mencius-28 together. The method and overall findings are in mencius-25/review.md, "Pass 2 — glossary". The published prefixes are intact, and the fixes touch only appended or unpublished text. The notes asked for here (教 jiào, 荑 'wild millet', 與 yù, 膏 with Zhao Qi, 惡之, 狼 with Zhao Qi) are all in the entries.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 為 | 6A.19 → 6A.14 | appended part: "為其 'for the sake of it' (6A.19)". 6A.19 has no 為其, and 為其 in 6A.14 means 'because' (unit 19: wèi 'because') | "wèi 'because' (為其養小以失大也 …, 6A.14; Zhu Xi: 為去聲)" |
| 適 | 6A.14 | cited Zhao Qi only, while unit 20's note said Zhu Xi reads 但 | adds "Zhu Xi's paraphrase has 但: 則口腹之養軀命所闗不但為尺寸之膚而已" |
| 亡 | 6A.18 | Zhao Qi's 亡猶無也 sat under wáng 'to lose' unexplained, but Zhao Qi reads 'will have none' (unit 30 says so) | "Zhao Qi reads it as 無, 'in the end will have no humaneness': 亡猶無也亦終必無仁矣" |
| 與 | 6A.18 | "Zhao Qi: 與作不仁之甚者也" was a cut fragment with no sense given | "Zhao Qi reads it 'to join in': 則與作不仁之甚者也", as unit 29 |
| 徳 | 6A.17 | rewrite: "the same word in Zhu Xi's 慈孝之徳" is false (his 6A.6 comment has 慈孝之心) | clause dropped |

Unit note fixed (units.py, by script; no Chinese text changed): unit 20, 適: "(Zhu Xi reads it as 但 'only'; Zhao Qi: 豈但)" → "(Zhu Xi glosses no word here, but his paraphrase has 但 'only': 不但為尺寸之膚而已; Zhao Qi: 豈但)".

`python3 build_mencius.py mencius-NN --check` passes for NN 01..28 after the fixes.
