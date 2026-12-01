# Review — ani-079-087-088-082

Two reviewers per pass, on disjoint slices (Spell 79: spec_A/spec_B; Spells 87, 88, 82: spec_C/spec_D/top.py); edits were made in the spec files and units.json rebuilt by scripts/build.py. Pass-2 glossary corrections were written to gloss-fixes-79.json / gloss-fixes-82.json and applied to gloss.json by the run lead (qbḥ and r combine both slices' broadenings).

---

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

---

# Review 1 — Spells 87, 88, 82 (spec_C w197–w258, spec_D w259–w401, top.py)

Build: `python3 build.py spec_C.py spec_D.py` OK (C 12 units / 62 words, D 26 units / 145 words); `python3 check.py spec_C.py spec_D.py` problems 0.
Counts: 2 major, 15 minor, 6 style.

## Changes

- top.py · about · **major** · The about said Sata "is born, grows old and is renewed" ("grows old" is not in the text: it is ꜣw rnpwt "long of years", renewed, young again). It said Ptah's form is "eating and drinking in the god's own way and counted among the great gods", and the spell says neither (the speaker is reckoned heir of Geb and bull of those in Heliopolis). It said Sobek "seizes": that rests on the doubtful m ꜥwꜣy. · Rewrote the sentence on 87/88/82 from what the units say: Sata long of years, lying down, born, renewed, young; Sobek dwelling in terror and lord of bowing in Sekhem; Ptah fed and clothed, refusing what is unclean, tongue of Ptah and throat of Hathor, heir of Geb, bull of those in Heliopolis. Spell 79 text untouched.
- 9 (D, w307–w310) · l / i / n · **major** · sḫm·i m t·sn was rendered "I have power through their bread". sḫm m is the idiom "have power over", and the published lemma gloss gives it (sḫm m "have power over"). · l "have-power · I · over · their-bread"; i "I live, and I have power over their bread;" the note now names the idiom and cites Budge's "obtain power from" as a check. The closing sentence now matches it.
- 0 (C, w197–w200) · i · minor · The i was "[Spell for] taking the form of Sata." No rꜣ n is written. The published precedent for a title with no rꜣ n (Spell 86, ani-086-077 #1) is "Taking the form of a swallow.", and spec_D already follows it ("Taking the form of Ptah."). "[Spell for]" appears only where Budge restores rꜣ n (Spell 78). · i "Taking the form of Sata." The note still says that Budge supplies "[Chapter of]".
- 5 (C, w225–w228) · i · minor · same · "Taking the form of Sobek."
- 2, 7 (C) · p · style · `p: True` was set on the first speech unit after ḏd in. Published parts (086-077 #3, #30) and spec_D do not set p there. · Removed.
- 2 (C) · l · style · "lying-down · being-born" did not match the participles the note and i give. · "who-lies-down · who-is-born".
- BROADEN ꜥwꜣ (C) · minor · It called the final sign "the arm-like classifier of force". The packet describes it as the low flat sign with a tab, coded U15. The glossary entry should not describe a sign that is not on the page. · Reworded: "written with the lasso wꜣ, the chick w and two reeds y; m ꜥwꜣy 'by robbery'".
- 11 (C, w253–w258) · n · minor · It said ksnw is written "with a stroke in place of the legs and plural strokes". w256 has one stroke (Z1) and no Z2. · "with a single stroke in place of the legs and the plural strokes".
- 11 (C) · n · minor · "now names himself in the third person as its lord" (the lord of the crocodile?) misread the sentence, which repeats "lord of bowing in Sekhem". · "says the same of himself in the third person, under his own name".
- 14, 17 (D) · reading · minor · spec_D read Atum as `tm`. spec_A (w14) and the published parts (ani-015-a, 017-b, 023-024) read `itm` from the same t + U15 spelling. · TM reading → `itm`; notes now say "m itm … the reed i of the name is not written".
- 2 (D, w268) · say · minor · The say for ꜥm·(i) was `am`. Published bracketed-suffix readings say the supplied suffix (dmḏ·n·(i) → demedjeni). · `ami`.
- 2 (D) · n · minor · The note gave the Z11 spelling of ꜥm "as in Spell 30B". It is Spell 26 (ani-026-030b #3, nn ꜥmw·i). · "as in Spell 26".
- 5 (D, w286–w289) · n · minor · The note labelled n qq·i as "n sḏm·f, 'I do not eat'" without saying that n sḏm·f is also, and primarily, past negation. · The note now says it denies an act, is taken here in the general sense, and can be read as past "I have not eaten" (Budge). The i is unchanged.
- 10 (D) · n · style · It said Hathor's face ḥr is "written inside the name". Budge sets it beside the enclosure (q 0-1). · "with the face ḥr beside it".
- 14 (D, w341) · n · minor · The note called dmḏ·i "a sḏm·f without an object" yet rendered it passively, "I am joined together". · The note now says it is either the passive sḏm·f ("I am joined together") or the active with the object understood ("I gather (myself) together").
- 17 (D, w357) · n · minor · U28 was called "the tether ḏ". U28 is the fire-drill (ḏꜣ). · "the fire-drill (U28, approximate), here for ḏ".
- 19 (D, w367) · n · minor · sd tpw was labelled "the passive or the stative". A stative cannot stand before its noun subject like this. · "the passive sḏm·f … (a stative would follow its subject)".
- 19 (D) · n · minor · The last sentence was garbled ("the terror of a god is the terror of the earth-god's enemies"), and r·f was not marked as ambiguous. · Added that r·f may be the particle "then" (as in line 5). Replaced the closing sentence with: who is broken and who "he" is are not said, and the sentence is doubtful.
- 20 (D, w373), 21 (D, w377) · roles · minor · ·tw was coded `s:·t s:w`. Published sḏm·tw·f is `p:t p:w` (54 of 54 occurrences). · Changed to `p:t p:w`.
- 20 (D, w374) · roles · style · In ꜥnnw the chick after the pot nw was `p:w`. spec_C's ksnw codes the w after nw as `c:w`. · `c:w`.
- 23 (D, w388) · n · style · The note gave no verb form for wꜣḥ. · "a sḏm·f with the noun subject imyw iwnw and its object at the end".
- 25 (D) · l · minor · l had "for · millions", but the reading and note give "a million" (ḥḥ). · "for · a-million".
- HINTS nhp (D) · style · The hint was specific to this passage ("here a participle"). · "(verb; the participle nhp 'protector' (?); doubtful; Budge: nehep)".

## Considered and refused

- **Sobek or "a crocodile" in the title (w228).** Kept Sobek. The word is s-b-(i)-k with the crocodile on a shrine (I4), which is the god's name (published sbk, ani-017-c #22, ani-125-address #69). The common noun "crocodile" is msḥ, which the speech uses (w235, w239). The note already gives Budge's "a crocodile". top.py "of Sobek" is consistent with this.
- **"[Spell for] taking the form of …" for all titles.** The brief cites it as the published form. The published form where rꜣ n is not written is "Taking the form of a swallow." (Spell 86), so that form is followed and spec_C and spec_D now agree. See the change above.
- **ngg·n·i (w276) has tr g on signs coded N29 (q).** Kept. The packet describes trapezoids with an inner mark, unlike the plain q of qq (w289, w293, w312), which matches the jar-stand g. The published Negeg-wer (Spells 54, 59) is ngg. The note says why the signs are read g.
- **sbk (w228): the reed is `p:i` but not in the reading.** Kept. It is a written sign, not a classifier, and the note says it is not read.
- **mꜣ·kwi (w221): the two oblique strokes Z4 are coded det.** They might write the y of mꜣwi, but the 078-a spelling has no such strokes and nothing settles it. Left alone.
- **ḫm (w258) under lemma sḫm.** Kept. The known lemma ḫm is "not to know", a different word. The BROADEN on sḫm and the note give both readings (ḫm as the short name, or a dropped s).
- **ksnw with the pot nw (w250, w256).** Kept as read. Published ksw (Spell 86) has no nw. The note says the nw is unexpected.
- **m ꜥwꜣy "by robbery" (w241–w242), and i "carried off (my prey)".** "As a robber" (m of predication) is also possible, but the note already marks the sense as doubtful. "Carried off" is within the sense of ini "fetch". No change.
- **ꜥnḫ·kwi r·f m-m rḫ·sn nṯrw ꜣḫw (D 8).** Other constructions are possible (for example rḫw "acquaintances"), but none is clearly better. The unit is already marked doubtful and gives Budge's reading.
- **imꜣ (w316) against imy.** The note already gives both readings and calls it doubtful. Kept.
- **ḥb wr (w284–w285) as "the great festival".** The seated-god classifier on wr supports "the Great One", as the note says. Kept.
- **pw ḥsw (w290–w291), with pw first.** The note flags it as doubtful. Kept.
- **ḥnqt (w271): the note does not say that n is unwritten.** The reading supplies it, as the published ḥnqt (ani-124, ani-125-address) does. Not worth a change.
- **ḏd in N: "the infinitive" (D) against "the verb 'say'" (C).** Both are true. Published notes vary. No change.
- **Budge-isms, rubric, restored signs.** No Budge-isms in l or i. Rubric: Spell 87 and 88 titles are fully red and ḏd in is red with the name in black (C 0, 1, 5, 6). In Spell 82 only irt ḫprw m is red (D 0), and the notes say so. Restored signs (247,5), (376,0), (377,5), (383,2), (393,4–5) are each stated in the notes.
- **·ṯn said -tjen.** There is no V13 ·ṯn in this range, so nothing to check.
- **swri hint.** spec_B says "written with the bolt s" and spec_D "written s". These are compatible: same sense, both name the swallow wr and the classifiers. Left as they are.

---

# Review 2 — Spell 79 (spec_A.py w0–w115, spec_B.py w116–w196)

Second reviewer pass. I read review-1-79.md and re-checked its 17 changes. All of them stand: the B 0 reading as written, sḫprw as passive, ḥꜣpw st, ir·ṯn, the N35 and W24 complements, the dr·ṯn wish and the say forms. After my edits, `build.py spec_A.py spec_B.py` gives OK (A 15 units / 118 words, because of the ind / ḥr·X splits; B 12 units / 81 words), and `check.py spec_A.py spec_B.py` reports 0 problems. The new lemmas are unchanged: bd, styt, swri, swꜣḏ, ṯḥḥ, ꜣtꜣ.

## Unit changes

Format: unit (spec, index) · field · severity · what was wrong · what was done

1. A 0 (w1, w9), A 6 (w44 n), B 8 (w170), B 10 (w190) · morph · **major** · The genitive n 'of' was given the lemma `n`. That lemma's glossary entry is "not; negates the verb … · the preposition 'to, for'", so the reader's gloss for 'of' would have said "not". The published parts use `ny` for the genitive about 290 times. · The shared constant N in both specs now has morph `ny:0`. The prepositional n in n·ṯn and n·f stays `n`. The A 0 note now calls this n "the genitive".
2. A 1 (w13), A 5 (w36), A 6 (w42), A 7 (w53–54) · words/reading/say/n · minor · The greeting was built as one hyphenated word, `ind-ḥr·k` / `ind-ḥr·tn` / `ind-ḥr·ṯn`. The hyphen is reserved for compound names. Every published part (ani-001-a, ani-015-a/b, ani-017-c) has two words: `ind` and `ḥr·k`. At line 6 Budge himself prints two groups, and the spec had joined them "as in the lines before". · Each greeting is now split into ind (`p:i p:nḏ c:ḏ c:d`, said inedj) and ḥr·k / ḥr·tn / ḥr·ṯn (said herek / herten / hertjen). For line 6 the two established words are used as they are. The notes for A 1, A 5, A 6 and A 7 were reworded to match: A 1 says that Budge's single group is split, and A 7 says that his two groups are kept.
3. A 0 · l/i/n · minor · ḏꜣḏꜣt was rendered "council". The published parts (ani-017-c, ani-018-a/b) render it "tribunal". · l and i now say "tribunal". The note glosses the word as 'tribunal' and describes it as the council of gods that sits in judgement.
4. A 2 (w17) · l/n · minor · The tense did not match: l had "creator", the note had "the participle 'who creates'", and i had "who created". · l is now "who-created". The note now says "the active participle, 'who created'".
5. A 4 · n · minor · The note said "Atum made himself out of nothing". That is not the Egyptian picture: Atum came into being from the primeval waters. · The note now reads "Atum brought himself into being out of the primeval waters".
6. A 7 (w56) · n · minor · Z11 was called "the owl-like sign im". Z11 is two crossed planks, and B 1 describes it correctly. · The note now says "the crossed planks im (Z11)".
7. A 12 (w85), B 0 (w116) · n · minor · M18 was called "the reed-pair ii" / "the double reed ii". M18 is a single reed combined with walking legs. · Both notes now say "the sign ii (M18, a reed with walking legs)".
8. A 10 (w79) · n · minor · The phrase "the reader saw an ear of grain" leaked pipeline language into a note meant for the public reader. · The note now reads "a tall ear-shaped sign coded Aa2 (approximate; it may be an ear of grain)".
9. A 11 · l · minor · The supplied preposition was written "(in)". In this part, parentheses in l mark Egyptian words left untranslated (A 1 "(in)" is the written particle in). Supplied words take square brackets, as in published ani-hymn-to-ra "[see]". · Changed to "[in]".
10. B 4 (w143) · n · minor · The note ruled out reading the seated man as the suffix ·i ("since the subjects follow") without giving the alternative. As ·i, the clause would read "I exult over him", with "goddesses and women see him" as a second clause. · The note now gives that reading, says why the seated man is taken as a classifier, and marks the reading as doubtful.
11. B 8 (w163) · say · minor · The say was `sewri`, which writes w before a consonant. spec_D has `sureni` for the same verb, and published swḏꜣ is `sudja`. · Changed to `suri`.
12. B 4 · n · style · The note contained "(q re-indexed)", which is build jargon. · Removed.
13. A 9 · l · style · l had "powerful-am-I" while i and the note had "mighty". · l is now "mighty-am-I".
14. A 14 · i · style · "…which are not known (?), which are brought into being…" stacked two "which" clauses. · Now reads "…not known (?) and which are brought into being among you."
15. B 5 · l · style · l had "in · the-seat" while i had "on the throne". · l is now "on · the-throne · of-Ra".

## Glossary changes (gloss-fixes-79.json)

1. qbḥ (__broaden__) · **major** · check.py merges BROADEN with dict.update, so spec_D's qbḥ sense ("give cool water") overwrote spec_A's. As a result, gloss.json has no Qebehu / "Cool Waters" place-name sense, which the A 7 word needs. · The full value is now the known entry · D's sense · A's sense.
2. r (__broaden__) · minor · The same collision happened here: spec_D's r·f sense overwrote spec_A's ir·ṯn spelling (reed + mouth). · The full value is now the known entry · D's sense · A's sense.
3. m (__broaden__) · minor · The A 11 note reads im·i as 'against me', but the glossary had no hostile sense for m. · Added "also 'against' (of hostility: im·i 'against me')" to the B 'm' BROADEN, after the existing im sense. The full value is in gloss-fixes.
4. tp (__broaden__) · minor · The new sense was tied to this one line ("tp mšrw … at nightfall") and did not start as a sense. · It is now "also the beginning, the first part of a span of time (with a word of time: tp mšrw 'the head of the evening', nightfall)". The spec_B BROADEN was changed to match.
5. bd (top-level) · minor · The words "offered beside incense and natron" tied the entry to this line. · The entry now reads "a cleansing substance, a kind of natron or salt (?)…", and the spec_A HINT matches.

The other entries were checked and kept as they are: styt, swri, swꜣḏ, ṯḥḥ and ꜣtꜣ (top-level), and sfḫ, bꜣ, nty, šnyt and sṯs (broadens). In all of them the grammar is right, the uncertainty is kept and the meanings are general to the lemma.

## Considered and refused

- **B 0 rḫ ṯn read as written.** I re-examined review 1's change 1. The line-14 parallel makes ḫr·ṯn likely, but rḫ(·kwi) ṯn is good Egyptian and the slip rule needs a reading the sense allows only one way. The note gives both readings. Kept.
- **bd and setjes, both left untranslated in i, in different forms.** A uses the transliteration and B uses the say form. The say form "bed" would read as an English word, so making them the same would confuse the reader. Kept.
- **B 10 ḥꜥꜥwy, read -wy although the signs run Z4 then G43.** Published ani-015-d writes it the same way, so it was kept for consistency.
- **A 12 i "the wrong done against you".** The added "done" is a fair rendering of isft r·ṯn. Kept.
- **The say for sꜥḥ (`seah`).** Published parts vary (sahu, sahef, seah, seahef). Review 1's choice follows ani-147. Kept.
- **The say for ḫꜥ·kwi (`khakwi` against published `khakui`).** Published parts are themselves split: they have both ꜣḫ·kwi `akhkwi` and `khakui`. This spec follows the -kwi of A. Kept.
- **A 6 ꜣtꜣ, the r before n nḥḥ, and the A 1 particle in.** All of these were already marked doubtful, and I have no better reading from the grammar.
- **Pipeline note (not mine to fix).** check.py's `BR.update` makes a later spec's BROADEN of the same lemma silently replace an earlier one. Separately, spec_D's swr·n·i tags O34 as `p:s`, not `z`. That belongs to the C/D reviewer.

---

# Review 2: Spells 87, 88 and 82 (spec_C w197–w258, spec_D w259–w401, top.py)

Build: `python3 build.py spec_C.py spec_D.py` OK (C 12 units / 62 words, D 26 units / 145 words). `python3 check.py spec_C.py spec_D.py` reports 0 problems.
Units/about: 0 major, 11 minor, 4 style. Glossary: 0 major, 4 minor, 5 style. Glossary corrections are in `gloss-fixes-82.json`, and the matching HINTS/BROADEN in spec_C/spec_D were updated. The set of lemmas used is unchanged.

## Changes: units and about

- top.py · about · minor · The about said Spell 79 has Ani "sitting on the throne of Ra and rising like the god whom Nut bears". The units say he *appears* on the throne of Ra (B 5), sits on his seat in the horizon (B 6), and is *exalted as* that god (B 9). · Changed to "appearing on the throne of Ra and exalted as the god whom Nut bears every day".
- top.py · about · minor · The about said "with the tongue of Ptah and the throat of Hathor". That is Budge's "is of Ptah". The unit (D 16) reads m "as": "my tongue is as Ptah". · Changed to "his tongue as Ptah and his throat as Hathor".
- D 5 (w286–w289) · i · minor · The i spelled out "An abomination, an abomination". The house renders sp sn as "(Twice.)" in `i` as well: all 16 published occurrences do, including the parallel in Spell 124 #6. · Changed to "An abomination (Twice.): I do not eat it." The note now says "as in the published parts".
- D 6 (w290–w294) · n / i · minor · The note did not cite the published parallel, Spell 124 #7, bwt·i pw ḥs n qq·i sw "my abomination is filth: I do not eat it". That parallel supports the reading the draft takes, that pw resumes bwt. · Added the parallel to the note. Removed the "(?)" after "filth" in i, to match 124 (the glossary keeps the doubt on ḥs).
- D 2 (w271) · n · minor · ḥnqt is read with an n that has no sign, and the note did not say so (Review 1 refused this). A reader comparing the reading with the signs needs it. · Added "(its n not written)".
- D 10 (w316) · n · minor · The note stated "the imꜣ-tree is a tree of Hathor". Nothing in the grammar supports that, and the only link is this sentence. · Changed to "imꜣ is the name of a tree". The doubt is kept.
- D 11 (w325) · i · minor · The i said "grain-offerings (?)", the l said "grain(?)", and the gloss says "grain, corn". The i added a sense that the word does not carry. · i now reads "grain (?)".
- D 12 · n · minor · The closing sentence, "Fine linen is what the gods wear", was not in the text: dꜣiw is only "a garment (?)". · Changed to "The dead man is dressed as the gods are dressed."
- D 15 (w347) · n · minor · nt was labelled the feminine genitive with no comment, but its noun ꜣw is masculine. · The note now says the agreement is off: either nt is carelessly written or a feminine word is meant, and the agreement is not certain.
- D 17 · n · minor · The closing sentence "The father of the dead man, as Osiris, is the creator's heir" was unsupported speculation. · Changed to "Who 'my father' is is not said."
- D 22 (w384) · i · minor · "Geb refreshes me" supplied an object that is not written, without brackets. The note says no object is written, and the l has none. · i now reads "Geb refreshes (me) with cool water; he gives me his crowns."
- C 11 (w258) · n · minor · The note did not say that the same R22-first writing of the town is in Spell 77 (ani-086-077 #12), where it is read ḫm "Letopolis". · Added "as the same writing is read in Spell 77".
- D 19 (w370) · roles · style · snḏ was coded `l:snḏ`. Published practice for G54 is `p:snḏ` (11 against 3), including Spell 78 (078-a #5). · Changed to `p:snḏ d`.
- C 4 (w223), C 8 (w242) · n · style · The notes called U15 "the arm-like sign for ꜥ". The packet describes a low flat sign. Review 1 fixed this wording in the BROADEN only. · Changed to "the low flat sign U15 for ꜥ".
- C 9 (w244) · n · style · "the spelling of the word for 'fish' as a kind" was unclear. · Changed to "write the plural or collective rmw 'fish'; after ink, and with ꜥꜣ 'great' after it, taken as one fish".

## Changes: glossary (gloss-fixes-82.json)

- swri · top-level · minor · The entry said "written s", which is true only of Spell 82 (S29). Spell 79 (spec_B w163) writes the bolt. An entry shared by both must be general. · "written with s (the folded cloth or the bolt) and the swallow wr …". The spec_D hint matches. spec_B's own hint differs; it was not edited.
- imꜣ · top-level · minor · "a tree of Hathor (?)" was taken from this one line, "here written" pinned the entry to a line, and the entry did not say why the reading is doubtful. · "a kind of tree, the imꜣ-tree (?) (noun; written im with two strokes and no tree classifier; the reading is doubtful, as the same signs spell imy 'which is in'; Budge …)".
- ꜥwꜣ · broaden · minor · The sense "robbery" is a doubtful inference (the unit notes say so), but the entry stated it as certain. · "robbery, plunder (?) (noun; the sense is doubtful; …)".
- ksi · broaden · minor · There was no grammar label. The entry described the legs, which appear in only one of the two writings. · "also ksnw (?), bowing, homage (noun; written with the pot nw and the coil w, with the bowing man as classifier; … the pot nw is unexpected; …)".
- sḥk · top-level · style · The parenthesis gave no grammar label, and it gave a code (U15). · "(verb; written s-ḥ-k with a low flat classifier; …)".
- sḫm · broaden · style · There was no grammar label and no sense. · "also ḫm, Letopolis (?) (place name; written with the emblem ḫm first and no s: perhaps the short name of the town, or sḫm with its s dropped; Budge reads it Seχem)".
- smꜣmw · broaden · style · The sense came after the spelling, there was no grammar label, and the entry gave a sign code. · "also smꜣm, leafage, foliage (?) (noun; written with the plant sm and the hair as classifier; …)".
- ḥty · broaden · style · There was no sense, no grammar label, and a bare "classifier coded F36 (approximate)". · "also ḥtyt, throat (?) (noun f.; written with a second t and an animal head on a shaft as classifier; …)". The known entry's doubt is kept.
- wꜣḥ · broaden · style · There was no grammar label. · "(idiom; …)".

## Checked and refused

- **Review 1's claim that "published sḏm·tw·f is `p:t p:w` (54 of 54)".** This is wrong: the published parts have 58 `p:t` against 30 `s:·t` (for example 043 #3, nḥm·tw `s:·t s:w`). The `p:t p:w` that Review 1 chose is still the majority form, so it was left.
- **"Sekhem" in l/i for the reading ḫm (C 11).** Spell 77 renders ḫm as "Letopolis". Here the two parallel lines (C 10, C 11) name the same town, and the note explains the reading, so "Sekhem" is kept in both lines for the repetition. The note now cites Spell 77.
- **C 8, "brought" in l against "carried off (my prey)" in i.** Considered again. ini "fetch" covers this, and the note marks the clause as doubtful. Left.
- **Double reed y coded `p:y p:y` (w242) against `p:y c:y` (w325, w330, w353).** Both forms are published (101 and 10 occurrences). Left.
- **D 20, "(my)" in l/i taken from Budge's "[my]".** It is a single bracketed supplement and the note says where it comes from. Left.
- **r·f split as r + ·f.** All 12 published occurrences do the same. Left.
- **ifdw "from ifd 'four'".** Consistent with ifdw "four". Left.
- **ḏd in "the infinitive" (D 1) against "the verb" (C 1).** Both are correct. Left.
- **Rubric and restored signs.** Rechecked. Every one is stated: (247,5), (376,0), (377,5), (383,2), (393,4–5). Rubric: C 0, 1, 5, 6 and D 0. In D 0 the name ptḥ is black.
- **Cross-references cited in the notes.** All verified against the published files: Spell 26 ꜥm with Z11; Negeg-wer with W11 in Spells 59 and 54; ḫnn in Spell 77; m-mꜥ in Spell 15; R22 in the place of Aa13 in Spell 1's sḫm.
- **say "sureni" (D) against spec_B "sewri" for the same verb.** These are inconsistent. By the rule (w → u) "sur-" is right. spec_B is not mine to edit, so this is flagged to the other reviewer.
- **Coordinator check, genitive n.** Every genitive in spec_C/spec_D already uses lemma `ny`: w347 nt, w381 n. Lemma `n` is used only for the negative (w288, w292, w297) and the preposition "to" (w359, and n·i at w386 and w388). That matches the published n·i and the known `n` entry ("a second word of the same spelling: the preposition 'to, for'"). spec_C has no free genitive n. No change.
- **Coordinator check, swr·n·i (w270).** The first sign is S29, the folded cloth, not O34 (the packet notes "no bolt O34 here"), so `p:s` is right. No change.
- **qbḥ and r broadens.** Not changed in this review.
