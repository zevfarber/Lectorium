# Review pass 1 — ani-085-083 (Spells 85 and 83, Plate 27)

Checked every unit (23 units, w0–w141): sign roles and tr, readings against signs and Budge's transliteration,
grammatical labels, `l` word by word, `i` against `l`, say lines, rubric notes, placeholder notes, names and house
renderings against the published ani-*.json parts. Edits made in scripts/spec.py; `python3 scripts/build.py` and
`python3 scripts/check.py` rerun: 0 problems. No change to top.py.

Counts: major 0 · minor 10 · style 4 (14 changes).

## Changes

| # | unit · word | field | sev. | what was wrong | what was done |
|---|---|---|---|---|---|
| 1 | 3 · w28 qmꜣ | n | minor | Said "the throw-stick that usually writes qmꜣ is not printed, and the signs spell q-ꜣ-m-m". Every other spelling of qmꜣ in the papyrus (Spells 78, 147, 17, 24) is N29 G1 **T14** Aa15 M15 Y1a; the sign the readers coded G17 (approx.; "only head and S-neck visible, behind the vulture's back") stands exactly where T14 stands, and a curved throw-stick could look like that. | Note now describes the sign as coded G17 (approximate, what the readers saw), says it stands where the throw-stick stands in the papyrus's other spellings and may be that sign in Budge's type, and that as printed it is read m. Roles unchanged (the code is the established one). |
| 2 | 3 | n | style | The bꜣ pw / nṯr qmꜣ ḥꜥw·f division gave only Budge's reading and the drafter's. | Added the third possibility, a sentence with pw, "the ba is the god who created his limbs"; division still marked doubtful. |
| 3 | 4 · w32–33 | n | minor | n mꜣꜣ·i sw is rendered present/general ("I do not see it") while unit 2 explains n sḏm·f as past; the form was not labelled here, so the two units read as contradictory. | Note now says: the n sḏm·f again, here taken in the general sense, as in Spell 82's "I do not eat" (published practice). |
| 4 | 5 · w36 kꜣy·i; HINTS kꜣi | n, hint | minor | Only "cry out" offered. The same signs with the hand-to-mouth classifier are the ordinary writing of kꜣi "think, plan" — a real alternative the reader should know (Budge's "cry" is the only support for the drafter's sense). | Note and glossary hint add "the same signs also write kꜣi 'think, plan' … ('I do not plot against what is right')"; reading still marked doubtful. l / i left as drafted (still (?)). **gloss.json (glosser's file) still has the old kꜣi wording; the glossary entry should be brought into line with the hint.** |
| 5 | 6 · w42 ḥw | n | style | Y1 described as "a tied bar". | "the roll (Y1)", as Y1 is named elsewhere in the notes. |
| 6 | 7 | n | minor | "pw … as pwy in line 5": pwy (w47) is in line 6. | "line 6". |
| 7 | 8 | n | minor | "im·s 'in it', as in line 4": im·s (w40) is in line 5 (Budge's numeral 5 falls inside ꜥnḫ·i). | "line 5". |
| 8 | 12 | n | minor | "pꜣi 'fly', as in Spells 82 and 86": the published pꜣ·n·i of ani-086-077 is in Spell 77 (unit 31, after the Spell 77 title at unit 28). | "Spells 82 and 77". |
| 9 | 13 · w87 štꜣ·n·i | n | minor | "a cup (W10) that is not read, as in Spell 17's štꜣw": Spell 17's štꜣw has the pot W24, not W10; the W10 spelling is štꜣ·k in Spell 44 (ani-044-045-046-050-093 unit 12). | "as in štꜣ·k 'your secrets' in Spell 44". |
| 10 | 13 · w89 štꜣ | n | style | The tortoise "name is spelled like štꜣ" without saying that this is not its usual name. | Added "the tortoise, whose usual name is štw, is spelled here like štꜣ 'hidden'". |
| 11 | 15 · w100 iꜥrwt | glyph role, n | minor | The second U15 (after r) was role `det`: U15 is a phonogram ꜥ, not a classifier. | Role `comp`, tr ꜥ; note: "a second U15 that repeats ꜥ (a complement, not read twice)". |
| 12 | 18 · w124 sḫm | glyph role, n | minor | The bump-bar (Aa13, approx.) was role `det` "not read", although the note itself identifies it with R22 ḫm, which every published spelling of Sekhem in Ani (ani-001-b, ani-018-a) gives as `comp ḫm`. | Role `comp`, tr ḫm; note: "standing where the papyrus's other spellings have the emblem ḫm (R22), read as that complement". |
| 13 | 21 · w135 | reading, say, glyph role, n | minor | Read nṯr·kwi with Z4 as a classifier. Two oblique strokes are not a classifier; they write the final i of nṯri (Budge neteri-kuà), and the published Spell 86 (ani-086-077 unit 20) has exactly this: nṯri·kwi, Z4 phon i, say netjerikwi. | Reading nṯri·kwi, say `netjerikwi`, Z4 `phon` i; note rewritten ("two oblique strokes for the final i of nṯri … spelled as in Spell 86"). |
| 14 | 19 | l | style | l "the-flood(?) · (is)-between · them" divided r imytw·sn differently from unit 18's "Thoth · (is) · between-them" (and gave imytw·sn as just "them"). | "the-flood(?) · (is) · between-them", matching unit 18. |

## Drafter's questions — answers

- **Khonsu vs Khensu.** No published Ani part (nor any other json in the repo) has ḫnsw. Conventions: gods with a settled modern name take it (Khepri is already used for ḫpri rather than the rule's *Kheperi*). Khonsu is the settled modern name; Budge's Khensu is given in the hint. **Kept `Khonsu`.**
- **sk for V28 (Budge sek).** Published parts already read V28 as `phon sk` in the same group S29 V28 V31 U15 (ani-015-a unit 20, ani-015-d unit 20), and the known lemma sk carries "to perish". Budge's sek supports it. **Kept.**
- **m stẖ "against Seth" vs Budge "as Seth".** Grammatically m before a noun in a pw-sentence is more naturally "as" / "in (the form of)", and "against" normally wants a verb of hostility. But the next sentence puts Thoth "between them", which favours two opponents, both readings are given in the note, and l / i carry (?). **Kept**, as a doubtful reading honestly flagged.
- **nwy vs Budge "sailing".** The signs are exactly the published nwy of Spell 17 (ani-017-c), with no ꜥ, so nꜥi "sail" is not written. The note says so. **Kept.**
- **bꜣ pw / nṯr qmꜣ ḥꜥw·f.** Kept, with the third reading added (change 2).
- **im·sn (sic).** Translated as written, Budge's (sic) and "in it" reported, the possible slip for im·s noted, (?) in l and i. This is the conventions' "where more than one reading is possible, translate what stands". **Kept.**
- **qmꜣ spelling.** See change 1.
- **about / part.** `part` follows the house pattern ("Spells 85 and 83 — taking the form of … (Plate 27)"); `titleEn` correct; `about` is 4 sentences, says what is left out and why. **Kept.**

## Considered and refused

- **"I have not known it" (unit 2 i), "lord of light" (unit 9), "among the gods" (unit 21)** coincide with Budge's English. They are the plain, unarchaic translations of n rḫ·i sw, nb sšp, m-m nṯrw; nothing Budge-specific ("saith", "triumphant", "homage") is in them. Not changed.
- **Unit 7 rn·(i): note should open "The papyrus writes X; read Y."** The published parts give supplied suffixes as ·(i) with an explanatory note and no such opening (ani-023-024 dmḏ·n·(i), ani-061-054 rr·n·(i), ani-079 ꜥm·(i)). Kept for consistency.
- **Unit 13 štꜣ: N37 as `phon š` (with t, ꜣ) vs ani-044's N37 `phon štꜣ` with complements.** Both analyses occur in published parts (Spell 17's štꜣw uses N37 š). Not changed.
- **Unit 2: n sḏm·f as past.** Correct for the classical rule; the apparent clash with unit 4 is handled by labelling unit 4 (change 3).
- **Unit 0 reading itm (no reed written) vs published tm.** Published parts have both (ani-015-a itm, ani-017 tm); Budge's Tem is noted. Not changed.
- **Unit 12 "in the first time (?)" (i) vs "the-primeval-time(?)" (l).** Same sense; both carry (?). Not changed.
- **About string states doubtful readings (first time, plant, tortoise) without (?).** It is a summary and the notes mark each doubt; adding (?) to the about would clutter it. Not changed.
- **Unit 17 stẖ with O39 read ẖ.** The "plain rectangle" is very probably the pool N37 itself (a plain rectangle in Budge's type); the note already says it is read as N37 ẖ. Not changed.
- **Unit 20 ꜣḫ·kwi with Z1 `suff i`.** Matches the published ·kwi spellings (Z1/suff/i). Not changed.
- **Placeholder notes (Aa2 in w84, w86, w140).** Each says plainly that the sign is unidentified and coded Aa2 as a placeholder. No change needed.
- **Rubric notes.** Units 0, 1, 10, 11 match the packet's rubric flags (w0–w2, w5–w6, w66–w69 red; w70 ff. black). No change.
- **Say lines.** All checked against the rule and the published says (Benu, Seth, Hu, Iunu, Sekhem, Khepri, Thoth, Osiris). No other change.
