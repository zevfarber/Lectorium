# mencius-09 (2B.1–6) — review

Reviewer pass, two passes over all 31 units, about.txt and the mencius-09 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_011.txt, lines 310–407) and Zhao Qi (source/witness/KR1h0002_004.txt,
lines 10–140). Collation redone with difflib (Han characters only, commentary stripped): the only
non-graphic differences are 朱見 / Zhao 未見 (emended, unit 8) and 丒 / Zhao 丑 (景丒氏, 丒見; kept, see below).
Everything else is graphic (高/髙, 已/巳, 内/內, 為/爲, 鄉/郷, 世/丗, 教/敎, 㦸/戟, 饑/飢, 既/旣, 告/吿, 嘗/甞),
exactly as the drafter's header lists. No modern translation opened; the familiar lines (2B.1 天時不如地利,
得道者多助, 2B.2 達尊三, 將大有為之君, 2B.4 the herdsman, 2B.6) checked against memory of the familiar English
versions, and sentence shapes that sat close to them rephrased.

`python3 build_mencius.py mencius-09 --check`: PASS (all gates, glossary included — the glosser's 69 new keys
were already in).

## Emendation — verified, kept
- unit 8 朱見所以敬王 → 未見: Zhao Qi reads 未見所以敬王也 — verified (KR1h0002_004, 3a). 朱 gives no sense; 未
  answers 丒見王之敬子也. The note opens exactly "The print has 朱, a misprint for 未, corrected here." and then
  names the slip as the transcription's and Zhao Qi as the witness. `why` accurate. No change to emend.json.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n | minor | "named … from Gongsun Chou, the disciple who speaks in its opening chapter" — he does not speak in 2B.1; the name comes from 2A.1 | "the disciple whose question opens the first half (2A.1)" |
| about | — | major | "named, as every book is, from its opening words": 2B opens 孟子曰天時…, not with Gongsun Chou; the half is named after 2A's opening. Also "chapters 1 to 6" without the total | "named, like the first half, from the disciple Gongsun Chou, whose question opens Book 2 (2A.1) — chapters 1 to 6 of its fourteen" |
| about | — | minor | "held the place of a guest and teacher" — 2B.6 calls him 卿 of Qi | "(in 2B.6 he is a minister of Qi)" added |
| about | — | minor | "admit the blame for a famine" — the blame is for the people dying and scattering in bad years, not the famine itself | "for the people left to die or scatter in famine years" |
| 3 | n | trivial | "to keep the people from leaving" sat inside a Zhu Xi attribution that says only 界限也 | "域 'to set bounds to' (Zhu Xi: 界限也), that is, to keep the people in" |
| 4 | l | minor | "the gentleman may not fight" reads in English as a prohibition; 有不戰 is 'has (the option of) not fighting' (the note says so) | "may (choose) not (to) fight" |
| 5 | i | minor | "I shall be holding court in the morning" and "Unfortunately I am ill, and cannot come to court" sit on a familiar version's sentences | "When I sit at court in the morning, might you let me see you there?" / "I am sorry to say I am ill myself, and cannot come to court." |
| 6 | i | trivial | "Why should I not go?" is a familiar version's wording | "So why not go and condole?" |
| 7 | i | minor | "is somewhat better and has hurried off to court. I do not know whether he will have got there yet" follows a familiar version's shape | "Now that he is a little better he has hurried off to court, though whether he can have reached it yet I cannot say." |
| 8 | i | minor | "Between father and son kindness …; between lord and minister, respect", "What a thing to say!", "There could be no greater disrespect" follow a familiar version | "Father and son are bound above all by kindness, lord and minister by respect"; "Oh! How can you say so?"; "Nothing could show the King less respect than that." |
| 10 | i | minor | "How can someone who has one of the three look down on a man who has the other two?" close to a familiar version | "Holding only one of the three, how can anyone slight a man who holds the other two?" |
| 11 | i | minor | "ministers he does not send for; when he wants to consult them, he goes to them. If he does not honour virtue and delight in the Way to that degree …" is near-verbatim a famous version | "will always have ministers he will not call to him: when he wants their counsel, he goes to them himself. A lord who does not prize virtue and take joy in the Way as much as that is not one to undertake anything with." |
| 13 | i | minor | "men they can teach, and not men from whom they would have to learn" echoes a famous "those they can teach rather than those from whom they can learn"; "their rulers" repeated "rulers" | "they like to take as ministers men who take their instruction, not men who could instruct them" |
| 14 | i | trivial | "If even Guan Zhong could not be summoned, how much less …" follows a familiar sentence | "Guan Zhong himself was not to be summoned — still less a man who …" |
| 19 | n | minor | "(Zhu Xi: 焉於䖍反)" — the print here has 焉於處反 (處 a slip for 䖍; 2A.9 has 焉於䖍反). A quotation must quote | "(Zhu Xi's mark is printed 焉於處反 here, a slip for 於䖍反, his mark for the same word at 2A.9)" |
| 22 | i | trivial | "stand by and watch them die" a familiar phrasing | "just stand there watching them die" |
| 24 | l | minor | "because of its being able to speak" makes the post the speaker; 可以言 is 'one can speak (in it)' | "because (in) it (one) can speak" |
| 24 | i | minor | "Have you still found nothing you could say?" sits on a familiar "Is there still nothing you can say?" | "Is it still too soon for you to speak?" |
| 29 | i | minor | whole sentence followed a familiar version's order and wording ("When Mencius was a minister in Qi … deputy … morning and evening … the journey to Teng and back … the business of the mission") | "Mencius, while serving as a minister in Qi, went to Teng to offer condolences, and the King sent Wang Huan, grandee of Ge, along as his second. Wang Huan called on him every morning and evening, yet on the whole road there and back Mencius never once said a word to him about what they had come to do." |
| 30 | i | minor | "Someone had already seen to it … What was there for me to say?" close to a familiar version | "It was already being managed by others … Why should I have said anything?" (Zhu Xi: 有司已治之) |

Counts: major 1, minor 15, trivial 4 (20 changes). The `w` text is unchanged.

## Checked and kept (refused or confirmed findings)
- 丒 for 丑 (unit 8, ×2): Zhao Qi and Zhu Xi's own comment write 丑, but the Kanripo Siku file prints 丒 also in
  2A (公孫丒之問), 5A and 7A; 丒 is a recognised variant shape of 丑. Kept as the edition's form, as the drafter
  did; owner question below (the header says "see QUESTIONS" but QUESTIONS.md has no entry yet).
- Every Zhu Xi and Zhao Qi attribution in the notes checked against the sources (Zhu Xi's 篇 head 凡十四章…出處行實;
  孤虚王相; 值天時之善者; 民不為守; Yin Tun twice; Ru Bei 17.20; 從昆弟; 權辭以對; 惡歎辭; 父命呼唯而不諾 /
  不俟屨…不俟車; 慊恨也少也 and the 嗛 note; 别有一種道理; Cheng 致敬盡禮; 先從受學; 醜類也 尚過也; Fan Zuyu 賓師;
  the 2B.2 summary; 兼金, 百鎰; Zhao Qi 鎰二十兩, 一金; 贐 徐刃反; 戒心 story; 取猶致也; 去之殺之也 in both; 失政;
  1B.12 老弱轉乎溝壑; 牧地, 養之; 致其事而去; 都 with ancestral temple; 風曉王; Chen 說而不繹 (Analects 9.24);
  蚔音遲 烏花反; Zhao Qi 治獄官, 以感責之; 致猶還也; 三諫不用; 譏孟子; 官守/言責; 未嘗受禄; 蓋古盍反; 王嬖臣;
  Zhao Qi 諂人…後為右師; 副使; 往而還; 使事; 葢攝卿以行; 有司已治之; Zhao Qi 既已也或有也; 不惡而嚴): true.
- Readings: every polyphone occurrence listed in the header checked token by token against Zhu Xi's marks
  (章内朝並音潮 / 朝將 如字; 造七到反; 要平聲; 惡平聲; 夫音扶; 與平聲 ×3; 慊口簟反; 長上聲; 樂音洛; 好去聲;
  為去聲 at 17, 18, 22, 23, 24, 26; 見音現 at 23, 29; 幾上聲; 去上聲; 蓋古盍反). All stated and right. 慊 qiàn
  against 口簟反 (= qiǎn) and 去 qù against 上聲 are stated in the notes as modern readings. Kept.
- l line counts equal ^ breaks + 1 in all 31 units (checked by script).
- House renderings: 王 l "the King" / i "Your Majesty" in address (unit 23); 仁義 humaneness and what is right;
  義 what is right; 君子 the gentleman; 道 the Way; 德 virtue; 寡人 "I, the lesser man". Correct throughout.
- Unit 9 l "there is no slow yes" against w 諾 'very well': the l carries the note's sense (諾 the slower
  assent beside 唯); kept.
- Unit 21 i quotes Mencius' words, while the header says the unit is left unquoted "Chinese and English alike":
  the t and l are unquoted, as the header says; the i is an idiomatic paraphrase of a two-voice exchange and
  quoting helps the reader. Kept (style).
- Unit 1 i, unit 3 i, unit 12 i, unit 17–18 i, unit 28 i: checked for echo; wording either forced by the
  Chinese or already distinct. Kept.

## Owner questions
1. 丒 (unit 8, 景丒氏, 丒見) printed as the edition's form of 丑, not emended; the drafter's header points to
   QUESTIONS.md but no entry exists there. Suggested entry: "2026-12-09 · 丒 for 丑 (2B.2 景丒, 丒見; also
   公孫丒 in the Kanripo file at 2A, 5A, 7A): kept as the edition's variant form, glossed as such. Emend to 丑
   if a printed 集注 has 丑." (I did not edit QUESTIONS.md.)
2. 焉於處反 at 2B.3 in Zhu Xi's comment is evidently a transcription slip for 於䖍反. It is in the commentary,
   not the text, so it is only noted in unit 19, not emended.

## Glossary notes
(For the glosser; I did not edit glossary_seed.py. Broaden only.)
- 都: the citation is wrong — "為都 'to govern a city', 2B.5" should be **2B.4**. Suggested: "dū — a city: a town
  with the temple of a former lord (為都 'to govern a city', 2B.4; Zhu Xi: 邑有先君之廟曰都, 為都治邑也); in the
  name 公都子 (2B.5)".
- 去: "去之殺之 'remove them or kill them'" misreads Zhu Xi: 去之殺之也 is a gloss, '去之 means to kill him'.
  Suggested replacement for the 2B.4 clause: "to put away, to do away with, to put to death (去之 'do away with
  him', 2B.4; Zhu Xi and Zhao Qi: 去之殺之也; Zhu Xi: 去上聲)".
- 慊: add the sense used here: "read qiàn 'to lack, to find wanting; to resent' (吾何慊乎哉 'what do I lack?',
  2B.2; Zhu Xi: 慊恨也少也, 口簟反; Zhao Qi: 慊少也)" — the present gloss 'what have I to be dissatisfied with?'
  does not match the units' "lack".
- 焉: may add "how? (焉有君子而可以貨取乎, 2B.3; Zhu Xi: 於䖍反)".
- 諾: may add "a slower, easier assent than 唯 (父召無諾 'when a father summons, no slow "yes"', 2B.2; Zhu Xi
  quoting the Rites: 父命呼唯而不諾)".
- 宿: the citation "宿於景丒氏" is not the text's wording; the text has 之景丒氏宿焉. Suggested: "(之景丒氏宿焉 'went to Jing Chou's house and spent the night there', 2B.2)".
- 鎰, 兼金/兼, 贐, 餽: checked present; 鎰 may add Zhao Qi "鎰二十兩; 古者以一鎰為一金".
