# chunhyang-014 — review

Unit numbers are indexes in units.json (0-based, as the build's messages count them), **after** the restored unit was inserted
(46 units now; the draft had 45: draft units 16–44 are now 17–45).

## Image comparison
Compared word for word, every column of 0027-L (c4 from 슐잔, after …연분이계, to c13), 0028-R (1–13), 0028-L (1–13), 0029-R (1–13)
and 0029-L c1 (to 밋친 사랑 ◐), in crops of three or four columns by half a page at 1.2–1.5×, and every listed unsure reading and
every other doubtful glyph again at 3–5×. No column is unchecked. In this cut ㆍ is a short slanted dash set low, under-left of the
consonant (ᄋᆡ, ᄀᆡ, ᄆᆡᆨ, ᄇᆡᆨ), and 셕 is drawn with its final ㄱ fused into the stem as a third bar (구셕, 0028-L c9).

**One whole column had been skipped**: 0028-R c9 “가은 허리을 담슉 안고 나상을 버셔라 츈향” (eye-skip from 츈향 at the foot of c8
to 츈향 at the foot of c9). Twelve further readings differ clearly from the print. All thirteen corrected in
source/established/chunhyang-014.json, logged in establish-log.md (“Review corrections”); `r3.py pin` → **PINNED dc66949492af**;
`r3.py packet` rerun → **234 novel / 95 known forms** (was 227 / 97). Units’ t re-cut by script (the same replacements applied to the
unit strings, the restored clause made a unit of its own), then checked: joined t of each of the 7 paragraphs equals the paragraph
after hooks.ex().
- 0027-L c7 · 믹기는 → **ᄆᆡᆨ기는** (dot under-left of ㅁ, as ᄇᆡᆨ in the same column). Unit 3.
- 0027-L c8 · 의비 → **ᄋᆡ비** (a short slanted dot under ㅇ, not the long ㅡ of 의 in 여식의). Unit 4.
- 0028-R c1 · 원앙금침 → **원낭금침** (ㄴ plain; as 원낭금침으 in 009). Unit 10.
- 0028-R c9 · (column missing) → **가은 허리을 담슉 안고 나상을 버셔라** restored before 츈향이가. New unit 16.
- 0028-R c13 · 소〻옷 → **속옷** (a ㄱ under 소 — bar right, stroke down-left — not the “<”-shaped repeat mark of 차〻, 봉〻학). Unit 19.
- 0028-L c4 · 지〻기 → **지〻ᄀᆡ** (ㄱ, separate dot, ㅣ: the build of ᄀᆡ와 on 0028-R c2). Unit 23.
- 0028-L c5 · 더할소나 → **더할소냐** (two ticks). Unit 24.
- 0028-L c11 · 츄고 → **추고** (one leg). Unit 30.
- 0029-R c5 · 거시엿다 → **거시엿ᄯᅡ** (ᄯ). Unit 36.
- 0029-R c8 · 완월 → **원월** (ㅇ ㅜ ㅓ ㄴ, no ㅏ tick). Unit 39.
- 0029-R c9 · 츄소하던 → **취소하던** (one-legged ㅜ + ㅣ; cf. two-legged 츄산 in c8) — confirms 借問吹簫. Unit 40.
- 0029-R c9 · 월렴 → **월염** (triangular ㅇ). Unit 41.
- 0029-R c13 · 얼기고 → **얼키고** (ㅋ). Unit 45.

Looked at and kept as established: 마루ᄅᆡ계 (dot visible); 사슐인이 (clear); 먹조 (ㅗ); ᄇᆡᆨ엽지 (엽 plain, final ㅂ); 절너 ×2; 잇ᄃᆡ을;
영갑 (final ㅂ with its middle bar); 교절 (clear); 쥬면셔; 방지 ×2 (the mark at the ㅈ is its own right leg, not separable from a dot);
나 닷치고 (나 clear); 보젼 / 보견 (c1 unclear, c2 견); 시길계; 경이; 요광; ᄃᆡ양; 자양 (clear); 예구부시; 바드〻시; 퐁포하게 (포 / 표 not
decidable); 셕 놋틴이 (looks like 셔 at first, but has the three bars of 셕 as in 구셕; 틴); 쳠음아릴; 꼼슐 져리; 쵸미; 계쳐; 옷슨 ᄭᅳᆯ녀;
ᄭᅧ여 (ᄶ not excluded); 눌으며; 덩니; 보라 (one tick: not 보랴); 쳐고리 (ㅊ); 녑; 골 십닐 졔; 쳥그릉 졍〻 (졍 / 징 not decidable);
사랑가〻 되야구나; 노픈; 오산젼; 진경 한무; 유〻 낙일 (ㄱ of 낙 fused with the stem); 영평바ᄃᆡ; 밋친.

**For the glosser / pass 2 (gloss.json):** after the re-packet these printed forms are **new novel forms** (need entries):
ᄆᆡᆨ기는, ᄋᆡ비, 원낭금침, 가은, 허리을, 담슉, 나상을, 버셔라, 속옷, 지〻ᄀᆡ, 더할소냐, 추고, 거시엿ᄯᅡ, 원월, 취소하던, 월염, 얼키고.
These **disappeared** (any entry for them in gloss.json must be dropped): 믹기는, 의비, 원앙금침, 소〻옷, 지〻기, 더할소나, 완월,
츄소하던, 월렴, 얼기고. Also gone from known-forms (no longer in the part; any __broaden__ for them must go): 거시엿다, 츄고.
Forms whose reading the review changed without changing the printed form: 닷치고 (now 닫치고 ‘shutting’, not 닫히고), 원월 (圓月, mt
원월, not 완월), 지〻ᄀᆡ (기지개 ‘a stretch’).

## Pass 1
- 3 · t/n · minor · text correction ᄆᆡᆨ기는; note called the reading uncertain · note: 맥기는, dialect form of 맡기는 (mt 맡기는 kept).
- 4 · t/n · nit · text correction ᄋᆡ비 · note now “ᄋᆡ비 is 애비, a homely form of 아비”; mt 아비 kept (as 어모 → 어미).
- 9 · mt/say/l/i/n · minor · 닷치고 given as 닫히고 ‘being shut’ (passive), but the boys shut the gates: 닷치- is 닫치- (닫다 + emphatic
  -치-), active · mt 닫치고; l ‘shutting the great gate and the middle gate all’; i ‘they shut the outer gate and the inner gate’; note.
- 10 · t/n · nit · text correction 원낭금침 · note: spelled as said, as 원낭금침으 in 009; mt 원앙금침 kept.
- 16 · t/mt/say/l/i/n · major · the clause 츈향 가은 허리을 담슉 안고 나상을 버셔라 (one whole printed column) was missing from text and
  draft · new unit: mt 춘향 가는 허리를 담쑥 안고 나상을 벗어라; say with his words quoted; l ‘clasping Chunhyang’s slender waist full: “Take
  off (your) silk skirt!”’; i; note (가은 = 가는, -을 for -를, 담쑥, 나상 羅裳, 벗어라; says the clause was restored).
- 17 · i · nit · began lower-case (“it was Chunhyang’s first time”) after a now different preceding unit · capitalised.
- 19 · t/mt/say/l/i/n · minor · text correction 속옷: mt 소소옷 (unexplained) → 속옷; l ‘the drawers and the underclothes’; i; note rewritten
  (the 속속곳 guess removed).
- 23 · t/mt/say/l/i/n · minor · text correction 지〻ᄀᆡ: mt 지지기 (unexplained) → 기지개 (지지개 = 기지개 with ㅈ for ㄱ, as 절너 = 길러 in
  unit 4); l ‘using a stretch’; i ‘and stretches out his legs — and the clothes drop away at his feet’; note rewritten.
- 24 · t/n · nit · text correction 더할소냐 · note “(printed 소냐)”.
- 29 · l · nit · l split one question into two (“would the hands sleep as they are? Is there any reason?”), which is not the Korean’s
  structure (잘 리가 있나 is one question) · now ‘is there reason (that) the hands would sleep as they are?’.
- 30 · t/n · nit · text correction 추고 · note.
- 36 · t/n · nit · text correction 거시엿ᄯᅡ · note (ᄯᅡ, the tensed 다 after ㅅ, written as said).
- 39 · t/mt/say/l/i/n · minor · text correction 원월: mt 완월 → 원월 (圓月 ‘the full moon’, a real word as printed; 완월 named in the note as
  a possible intended word but not put in mt, after 013’s 틔졀 ruling) · l ‘a full-moon love of the thousand peaks…’; i; note.
- 40 · t/mt/say/l/n · minor · text correction 취소하던: mt 추소하던 → 취소하던; l ‘a love that asked (who) played the flute (차문 취소)’; note:
  차문취소 (借問吹簫) is now the reading, not a guess; 진경 한무 still marked unclear (i unchanged: already hedged).
- 41 · t/n · nit · text correction 월염 · note: 염 printed for 렴 (mt 월렴 kept).
- 44 · n · nit · 목단화 given as 牧丹花 · now 牡丹花.
- 45 · t/n · nit · text correction 얼키고 · note.
- Checked, no change: every mt against its printed word (one per word, 46 units); say = mt + punctuation, no digits; grammatical labels
  (-께 honorific dative; -리까마는; -ㄹ 제; -오- polite; -하여이다; -소 (hao-style); -면서; -고나/-구나; -것- for -겠-; -느냐; -ㄹ쏘냐;
  -는데; -오니; -ㄹ 리가 있나; -랴; -던; -었구나 reading of 되야구나 marked as a guess); Sino-Korean characters (一喜一悲 女息 百年之 令監
  悲愴 已往之事 數三杯 通引 房子 大門 中門 鴛鴦衾枕 三角山 第一峰 鳳鶴 纖纖玉手 衣服 綠水 紅蓮花 微風 無限 東海 靑龍 荊山 白玉 寢衾 三升
  長短 燈盞 津津 新 間間 譏弄 自然 洞庭七百 巫山 目斷無邊水 滄海 吳山 秋山千峰 圓月 借問吹簫 悠悠 落日 月簾 桃李花開 纖纖初月 粉白
  含笑含態 月下 三生緣分 夫婦 牡丹花 羅裳); the 長安古意 attribution (盧照鄰) of 借問吹簫 / 曾經學舞 is right; l ↔ i in sense and force
  across all units; no remembered English found in i.
- names · checked: 춘향, 향단, 방자, 삼각산, 동해, 형산, 동정, 무산, 오산, 연평 — every proper name in the part. 향단 for printed 상단 and
  방자 for printed 방지 as in 011/013.
- Refused: (a) unit 3 mt 백년지 for printed ᄇᆡᆨ엽지 (013’s 틔졀 ruling would keep the printed shape): here the intended word is certain
  (백년 고락 is the set phrase, and the note says the print has 엽), unlike 티끌 for 틔졀; kept. (b) unit 25 mt 보랴 for the plain 보라:
  the note gives both readings and 보랴 하고 is the only one that makes 하고 grammatical; kept. (c) unit 4 mt 애비 for ᄋᆡ비: 어모 → 어미 in
  the published parts normalises the same way; mt 아비 kept, the note names 애비. (d) unit 1 l “let (her) drink” for 먹조: the note
  gives 먹지요 / 먹자; with 사슐인 unexplained the subject cannot be fixed; kept. (e) unit 15 mt 석: looked like 셔 at first; the glyph
  has the three bars of 셕 (see Image comparison), so the text and mt stand. (f) the dry-run build warns that 이리 has two modern forms
  (일이 in unit 12, 이리 ‘this way’ in 18 and 20): the senses differ; correct.

Self-check (script): 46 units; the t’s tile the 7 paragraphs exactly (after hooks.ex); len(mt) = number of t words in every unit; say
words = mt words in order, no digits; units.json parses. Dry-run of assemble + common_checks + hooks.validate with a placeholder gloss
for every novel form (nothing written): 0 errors, 1 warning (이리, above). Not built: gloss.json is still being written.

## Pass 2
gloss.json: 234 entries plus 11 __broaden__, all read against the printed forms, units.json (mt, l, n) and known-forms.json. Keys
match novel-forms.json exactly (no missing, no extra); every __broaden__ key is in known-forms.json and every value is the old entry
whole + " · " + the new reading. The pass-1 forms (ᄆᆡᆨ기는, ᄋᆡ비, 원낭금침, 가은, 허리을, 담슉, 나상을, 버셔라, 속옷, 지〻ᄀᆡ, 더할소냐,
추고, 거시엿ᄯᅡ, 원월, 취소하던, 월염, 얼키고, and the re-read 닷치고) are all present and agree with the units.
- 츈향이가 · minor · “-이 + -가 (subject)” misnamed -이, the suffix added to a name ending in a consonant, as a subject ending · fixed.
- 검쳐 · minor · built 검쳐 as “검쳐 + -어” (a stem invented from the printed form) · now “the first half of 검쳐잡다 ‘to gather into one’s
  grip’, printed as a word of its own” · fixed.
- ᄋᆡ비 · minor · gave 애비 as the modern form against the unit’s mt 아비 · now 아비, with ᄋᆡ비 = 애비 named · fixed.
- 목단화 · minor · 牧丹花 · now 牡丹花 (as unit 44) · fixed.
- __broaden__ 쓰니 · minor · the added reading cited the superseded text (“in 지〻기 쓰니 … unclear”) · now 쓰다 ‘to use, exert’ + -니,
  as in 기지개 쓰다 ‘to stretch’ · fixed.
- 한틔다 · nit · “-다 ‘to, into’” · now -다 (= -에다) · fixed.
- 취소하던 · nit · “the reading is now firm” (review history, not a gloss); “past modifier” for -던 · rewritten, -던 retrospective
  modifier · fixed.
- 하올 · nit · “-오- (polite)” · now the old modifier -오- (deferential in tone) · fixed.
- __broaden__ 물여 · nit · added sense ‘to pass on, hand down (what is left of a meal)’ pinned to the line · made general (‘to pass on,
  clear away (a table, what is left of a meal)’) · fixed.
- Checked, no change: every other modern form against its unit’s mt; Hanja in all entries (no other error); the doubtful readings
  are marked doubtful (마루ᄅᆡ계, 사슐인이, ᄇᆡᆨ엽지, 절너, 교절하야, 보젼, 보견을, 경이, 자양을, 예구부시, 바드〻시, 퐁포하게, 셕, 놋틴이, 쳠음아릴,
  실난, 실난된다, 십닐, 쳥그릉, 더리라, 월하초의, 여쳔, 오산젼, 진경, 한무, 월염, 간의, 화우동산, 영평바ᄃᆡ); 보라 is glossed 보랴 with the
  imperative reading named, as the unit.
- Refused: 쥬면셔 “the 면 is not clear in the print” — at 4× it looks like 면, but the doubt is harmless and matches unit 8’s note;
  kept. 잘 (__broaden__) cites 잘 이가 잇나 — a line example, but it is the clearest way to show the -ㄹ modifier use; kept. 가은 “the ㄴ
  dropped” — loosely put (the ㄴ of 늘 is what drops), but the modern form and sense are right; kept.
- units.json second pass: re-read all 46 units end to end (l word by word, l ↔ i, grammar labels in the notes, mt per word). No
  further change: the -ㄹ 리가 있나 reference to 할 이 잇나 is to 012/013 (checked); the new unit 16 reads cleanly against units 15 and 17.

Build: `r3.py build chunhyang chunhyang-014` → BUILT, 46 units. `r3.py validate chunhyang chunhyang-014` → **PASS**. WARNs left (2):
units 18 and 20, “이리 has two modern forms (일이 / 이리)”. Real and correct: 이리 is 일이 ‘the matter’ in unit 12 and 이리 ‘this way’ in
18 and 20 (이리 꼼슐 / 이리 굼실). The glossary entry already carries both senses; the word clip uses the first modern form (일이), a
build-wide limitation of one clip per printed form — not fixable in this part without changing the text.
