# Review — chunhyang-002 (reviewer, two passes)

Checked every mt against the printed word; page strips and enlarged crops read for 0003-L c3–4 (오적교 쎡),
0004-R c4–6 (시만), 0004-L c1–12 (향기, 나언니, 풀이닌, 효ᄒᆡᆼ ×2, 친미, 츙효록, 츙효자, ᄐᆡᆨ츌), 0005-R c1–12
(효도, 호련비조, 나지나니, 나무〻〻). Edits made by script (/tmp/rev/p1.py, /tmp/rev/p2.py). Quick test: "35 units ok".

## TEXT ERRORS in source/established/chunhyang-002.json (not edited — for the orchestrator)
1. 0004-L col. 4 (top): printed **풀이난구나** (ㄴ + ㅏ with a clear right tick + ㄴ), established 풀이닌구나. Regular -난 for -는.
2. 0004-L col. 6 (top, "ᄂᆡ니 _ᄒᆡᆼ이 무쌍이요"): printed **회ᄒᆡᆼ이** (ㅎ over ㅗ, with a full-length ㅣ at the right), established 효ᄒᆡᆼ이.
3. 0004-L col. 8 (top, "으니 _ᄒᆡᆼ을 일읍이"): printed **회ᄒᆡᆼ을**, established 효ᄒᆡᆼ을.
4. 0004-L col. 11 (top, "옵셔 츙_록을 올여"): printed **츙회록을**, established 츙효록을.
   (Same page, col. 11 foot, 츙효자을 has a plain 효 with no ㅣ, and 0005-R 효도 is plain 효: so 2–4 are the print's
   회 for 효, not a letter-form of 효. mt keeps 효행/충효록; notes and gloss now say the woodcut prints 회.)
Doubtful, not asserted as errors:
- 0004-L col. 2: 나언니 — the middle glyph's vowel stroke seems to point right (나안니?); left as read.
- 0004-L col. 12: ᄐᆡᆨ츌 — the first glyph looks like 퇴 (ㅌ over ㅗ + ㅣ) with no separate final ㄱ; 택 kept for sense.
- 0003-L col. 4: 오적교's 교 is not worn — it is this woodcut's normal 교 (flattened ㄱ, as 교룡산 in col. 5). 쎡 is clear.
Checked and confirmed as established: 쎡, 시만ᄒᆞ미, 친미ᄒᆞ야, 나지나니, 호련비 (련 over ㅂ sharing the stroke), 향기.

## Pass 1
(unit index from 0 · field · severity · what was wrong · done)
- u18 · n · HIGH · said 풀이닌구나 was uncertain in the woodcut; the print plainly has 풀이난구나 · rewritten (text error 1 reported).
- u20, u21 · n · MEDIUM · 효ᄒᆡᆼ printed 회ᄒᆡᆼ not mentioned · note added (text errors 2–3).
- u23 · n · MEDIUM · 츙효록 printed 츙회록 not mentioned; "자을 is 자를" pointed at a non-word (→ 츙효자을); 택 note
  said "first letter worn" (it is clear, and looks like 퇴) · all three fixed.
- u23 · i · MEDIUM · "appointed them as governors of the provinces": 자목지관 are district magistrates · → "made them magistrates over the people".
- u29 · mt/say/n/l/i · MEDIUM · 호련 taken as 浩然 (호연), an unsupported guess; 호련 is the common old spelling of 홀연 (忽然)
  ‘suddenly’ · mt/say → 홀연비조; note says the reading is ours; l "Suddenly the flying birds…", i "All at once birds…".
- u32 · n · MEDIUM · fruit thrown into the carriage stated as Du Mu's story; it is first told of Pan Yue · now "in Korean tradition…
  (a story first told in China of the poet Pan Yue)".
- u0 · n · LOW · said the 교 is worn · now: 오적 for 오작, 교 is the woodcut's normal form; 쎡 → 썩 still uncertain.
- u1 · i · LOW · "that quarter of the sky" (方 is a compass quarter on the ground) · → "stood like a wall across that quarter".
- u17 · n · LOW · added the possible 나안니 reading.
- u24 · l · LOW · subjectless, garbled literal · → "[The king], moving Yi Hallim from magistrate of Gwacheon to governor of Geumsan, appointed [him] governor of Namwon district, and".
- u34 · say · LOW · "어디며?" — -며 is a connective here · → "어디며,".
Refused / left: u11 i "when I found I was late" (expands 시만 but the note flags the reading); u31 i "cuckoos were calling" (나지나니
unknown; note flags it); u10 l "I was" / i "I am" (both defensible); 시만 = 時晩 and 친미 = 沈迷 are the drafter's guesses, flagged as such.
Consistency with pilot: -의 for -에, -난, ㆍ notes, 심/힘 cross-reference (pilot 심숫것만), 엿자오ᄃᆡ, 요슌 all match.

## Pass 2
units.json after edits: re-read all 35 units; mt/say agree (build check passes); no further changes.
gloss.json (281 entries, Sonnet) — every entry read against the text; changes:
- 졍이ᄒᆞ고 · HIGH · "淨 read jeong-i" invented · → 정히 하고, printed 졍이 with the ㅎ of -히 dropped.
- 둘너스니 · HIGH · invented verb "둘리다/둘렀다" · → 두르다 + -었으니.
- 고ᄃᆡ · MEDIUM · "ᄃᆡ = 대/데 with the later ㅔ" wrong analysis · → old 곧 ‘place’ + -ᄋᆡ (= -에).
- ᄯᆞᆯ일너니 · MEDIUM · garbled "ᄯᆞ = 딸의 ㆍ spelling" · → ᄯ for ㄸ, ㆍ for ㅏ.
- ᄒᆞ올 · MEDIUM · "-올, humble -ㅂ-/-올 + -ㄹ" muddled · → humble -오- + -ㄹ modifier.
- 임용하실 · MEDIUM · "‘(he) will appoint’" · → modifier -ㄹ, with 시 ‘when’.
- 풀이닌구나, 효ᄒᆡᆼ이, 효ᄒᆡᆼ을, 츙효록을, ᄐᆡᆨ츌ᄒᆞ사 · MEDIUM · updated to what the woodcut shows (see text errors).
- 호련비조 · MEDIUM · 浩然 guess → 홀연 (忽然), marked doubtful.
- 나스되 · LOW · "the reading is unclear" — the glyphs are clear · removed.
- 오적교 · LOW · dropped "reading doubtful" (the 교 is clear; 적 for 작 stated).
- 갓다, 놀ᄂᆡ, 기린이라, 현감의, ᄶᅡᆨ을, 지어, 이할임이라 · LOW · wording/analysis tidied (현감의 had "-에 ‘from’" with "as magistrate").
- __broaden__ 하리 (known form glossed ‘shall (we)?’) · added ‘one who would (do)’, for 아니 하리 업더라.
Doubtful entries left marked doubtful: 쎡, ᄃᆡᆨ으로, 시만ᄒᆞ미, 친미ᄒᆞ야, 나언니, 나지나니, 더듸오믈, 창ᄒᆡ, 갓고, 호담ᄒᆞ고, 월ᄑᆡ.
All other entries checked: 漢字, endings and modern forms correct.
