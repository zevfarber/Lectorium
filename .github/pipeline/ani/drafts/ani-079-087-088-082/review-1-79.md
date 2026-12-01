# Review 1 — Spell 79 (spec_A.py w0–w115, spec_B.py w116–w196)

Reviewer pass 1. After the edits, `build.py spec_A.py spec_B.py` gives OK (A 15 units / 114 words, B 12 units / 81 words) and `check.py spec_A.py spec_B.py` reports 0 problems. The new lemmas (bd, styt, swri, swꜣḏ, ṯḥḥ, ꜣtꜣ) all have HINTS, and the BROADEN keys are all known lemmas.

## Changes

Format: unit (spec, index) · field · severity · what was wrong · what was done

1. B 0 (w116–w118) · words/l/i/n · **major** · The slip rule was applied to w117: "The papyrus writes rḫ; read ḫr". The note said that rḫ·ṯn "could only mean 'you know'". That is wrong. As written, rḫ is the stative "knowing" with its ·kwi ending unwritten, and ṯn is the plural dependent pronoun "you". The same spell has this construction at line 7 (rḫ·k(wi) ṯn) and at line 10 (rḫ·kwi ṯn). So two readings are possible, and the slip rule does not apply. · Read as written: w117 `rḫ` (p:r p:ḫ d, lemma rḫ) and w118 `ṯn` (lemma ṯn, the same as spec_A's TJN). l is "have-come-I · knowing · you" and i is "I have come, knowing you." The note now explains the reading, gives Budge's χer and the line-14 parallel ii·n·i ḫr·ṯn as the possible intended reading, and says why the text is translated as it stands. The full sḏm·n·f note was cut to a short pointer, because spec_A has the full note.
2. A 14 (w113) · l/i/n · **major** · The note called sḫprw a passive participle of the causative sḫpr, but l/i translated it intransitively as "which come into being". · l is now "brought-into-being" and i is "which are brought into being among you". The note now says that Budge's "coming into being" would need the simple verb ḫpr, not the causative.
3. A 5 (w40–w41) · l/n · **major** · l and i disagreed in voice: l had "who-hide · seats" (active, with "their" understood) and i had "whose seats are hidden". · ḥꜣpw st is now treated as the "hidden of seats" construction, built the same way as imnw irw in the next line. l is "hidden · of-seats". The note now explains the construction and drops the "their is understood" claim.
4. A 12 (w93–w94) · reading/say/n · minor · The reading was `r·ṯn` although the reed is written and given its own tr. The spec's own BROADEN and published ani-023-024 (ir·f) write it ir. · The reading is now `ir·ṯn`, said `irtjen`, and the note was adjusted to match.
5. A 10 (w80) · roles · minor · In snṯr, N35 was tagged p:n, but n is already carried by the nṯr logogram, as are the U28 ṯ and the r tagged c. · N35 is now c:n, and the note says the three signs are complements of the god-sign.
6. A 6 (w46) · roles/n · minor · In imnw, W24 was tagged p:nw, which adds a second n that the reading does not have. · W24 is now c:nw. The note now says that the signs spell out the ending -nw, and it names the form: a passive participle before the noun it qualifies.
7. A 6 · n · minor · The note called ntt the feminine form of nty but did not say that it fails to agree with the masculine bw. · A clause now says this.
8. A 6 · i · style · "the place where they are being unknown (?)" was clumsy English. · Now: "whose forms are hidden and the place where they dwell unknown (?)!"
9. A 11 (w82) · i/n · minor · The note analysed dr·ṯn as a sḏm·f with a wish ("may you drive out"), but i translated it as a bare imperative. · i is now "May you drive out …". The note adds the other analysis (the imperative followed by the dependent pronoun ṯn, Budge's "Destroy ye") and says the sense is the same.
10. A 9 (w72) · say · minor · The say was `userkwi`. Published parts say wsr as `weser` (weseri, weseref). · Changed to `weserkwi`.
11. B 2 (w129) · say · minor · The say was `useri`. Published parts have `weseri`. · Changed to `weseri`.
12. B 8 (w168) · say · minor · The say was `sah`. Published ani-147-a has `seah` for sꜥḥ. · Changed to `seah`.
13. B 2 (w130) · n · minor · After change 1, this note still said "here in the right order", referring to a slip that no longer exists. · The note now introduces ḫr as the preposition of persons and says that ·ṯn is said -tjen. This is the first note on ḫr·ṯn now.
14. B 1, 5 · n · style · The notes repeated the full stative and sḏm·n·f explanations that spec_A gives at lines 7–8. · Both were cut to short pointers ("the stative ending ·kwi … as in lines 7 and 8"; "the sḏm·n·f").
15. B 1 (w126) · n · minor · The note gave only one way to take ꜥnḫ "living", but it could also qualify rmṯ ("living people"). · The note now gives that alternative.
16. B 1, 2, 5–9 · l · style · The two halves wrote "verb I" in different ways. spec_A has "have-come-I" and "know-I", while spec_B had "have-come · I", "am-strong I" (with a dot missing) and "sit I". · spec_B now uses spec_A's hyphenated style: appeared-I, am-strong-I, have-come-I, sit-I, receive-I, drink-I, exalted-I.
17. B 8 · i/n · style · The note asserted "Lord of mankind" (capitalised) "is the creator" as fact. · It is now lower case, matching "lord of heaven" and "lord of the Great Mansion", and the note says "probably the creator".

## Considered and refused

- **A 1 `in` before ḏd·f.** The note already says that this is either the particle or the verb "say" and that the reading is doubtful. That is adequate.
- **A 2 qmꜣ with two m complements (Aa15, G17).** The signs are coded as approximate in the packet, and the tagging follows what is printed.
- **A 3 nty "what is" against Budge's "things which shall be".** The signs show nty with a roll, and the note already says so.
- **A 6, A 14 ꜣtꜣ "not (?)".** The note and the HINT both mark it as doubtful. I have no grammar-based alternative that is better.
- **A 6 r … n nḥḥ.** The r is left untranslated, and the note says why ("for eternity" is possible). That is acceptable.
- **A 8 G17+D36 read as m·ṯn "see".** This matches published ani-017-c and ani-147-b (m·tn, mk). Budge's "grant ye" is not supported once the stative ii·kwi follows mk wi.
- **A 8 wi tagged G43 p:w with Z1 as d.** This is the same as published ani-017-c and ani-044.
- **A 12 X1 in ib·ṯn tagged p:t but not in the reading.** The note explains it (perhaps the t of imyt). Changing it would only move the problem.
- **A 14 iw·i rḫ·kwi (particle with a suffix, then a stative with ·kwi).** This is good Middle Egyptian and appears the same way in ani-078-c and ani-125-address.
- **A 6 note opening with Budge's numeral.** This is a style point and does not mislead, so I left it.
- **B 3 iw·n n·f nṯrw.** A pronoun dative before a noun subject is correct word order. The note gives Budge's temporal reading and says the reading is doubtful. Kept.
- **B 4 ṯḥḥ n·f split, and B 11 ms sw nwt (dependent pronoun object before a noun subject).** The grammar is right.
- **B 8 sṯs left untranslated.** It is marked doubtful in the note and the BROADEN, and the jar's word assignment is flagged. Kept.
- **B 8 swr·i with the reed tagged p:i.** This is the weak final radical of swri. Spellings like this are common, and the reading convention leaves it out.
- **B 10 ḥꜥꜥwy as a verb.** The note gives the alternatives (the exclamatory -wy form, or the noun as in Spell 15). Kept.
- **B 2 F12 described as "jackal" here and "dog's head" in A.** Both are acceptable descriptions of the same canine head, and I made no edit.
- **HINTS / BROADEN.** These are exactly matched to the lemmas used. Changes 1 and 4 added no new lemmas: ṯn and r are known, and the BROADEN of r already describes the ir·ṯn spelling. No changes were needed.
