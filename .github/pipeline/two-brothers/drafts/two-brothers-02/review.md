## Pass 1

Reviewer pass 1 (adversarial). Units are numbered U0–U37 in file order; `wN` = established word index. All edits were made by script (json load / modify / dump, ensure_ascii=False, indent 1). gen.py was not rerun. I checked the structure after the edits: the concatenated glyph codes equal the established flat list (1412 = 1412, identical). Every unit's `ln` is the Moldenke line of its first word. Word-level `rubric` and `restored` match the established words. Per-glyph `restored` follows the bracket notes (checked on all restored words). `drycheck.py` → OK (38 units, 405 words; 0 glossary errors now that gloss.json exists).

Signs in doubt were checked on the page images (Moldenke 1909 pp. 8, 9, 11, 12 = PDF pp. 20, 21, 23, 24), cropped at zoom 4–8.

### Changes

- U9 (w103) · n · minor · The drafter flagged that the first sign of mdt is probably not the cobra I10 but did not say what the print shows. The note said only that the established description was "like" S43. On the page, l. 25 has a tall narrow tapering staff, plainly unlike the cobra of m-ḏd in the next row, and the same as the S43 of l. 40. · The note now says the print shows the staff S43 md and that the established code is kept. tr "md" on I10 (D46 comp d) was already right and is kept: the reading gives the word, and the code is not changed (the same treatment as Z11 read wn in part 01). Open question below.
- U15 (w172) · n · minor · The note said the "hatched circle" coded Aa1 is the sp sign, without giving the evidence. On the page, the l. 29 sign is a ring with two strokes inside it, distinct from the fully hatched ḫ circle of ḫr in the rows around it. · The note now says so. The established code stays. Aa1 log tr "sp" + Z4 num "sn" is kept, as part 01 has O50 log + Z4 num. Open question below.
- U17 (w189) · n · minor · hꜣy: the note named the D53 classifier without saying what it is. · Added that D53 is the phallus, the classifier of 'male, husband', and that the print uses the same type at ll. 37 and 40 (coded D41 there).
- U30 (w330) · n · minor · The note said "at line 30 the sign is different". It is not: crops of l. 30 (w189) and l. 37 (w330) show the identical type, a bar with a hooked left end and a lobed, down-turned right end. The established file codes one sign two ways (D53 at l. 30, D41 at ll. 37 ×2 and 40). · The note was rewritten: the same type as at l. 30, the phallus classifier meant. The determinative roles (det, tr "") are right in all four places, and the codes are unchanged. Open question below.
- U20 · n · minor · m-ir: the note called ir "the imperative of iri 'do'". The negative imperative is m, the imperative of the negative verb imi, followed by iri in the form that verb takes after it, and then the infinitive. · Relabelled.
- U11 · n, i · minor · iw ib·st rḫ·f was labelled only "iw + noun + the verb rḫ". It is iw + noun subject + infinitive without ḥr, with a pronoun object (the pattern of iw·f in at l. 23), and the label now says so. The `i` "Her heart had come to know him, as she came to know his strength" added "had come to" and "came to", which are not in the form. · `i` → "And her heart knew him, as she knew his strength (?)."
- U12 · n · minor · iw·st mḥ im·f was not labelled. The note also claimed that mi 'come' (with G20) is "the spelling the Book of the Dead also has", but no published Ani part writes mi with G20. · Label added (iw + subject + infinitive without ḥr); the Book of the Dead claim removed.
- U27 · l, i, n · minor · The note said the conjunctive mtw·f in "keeps the habitual sense of line 7", and `l`/`i` had "would bring". This is one evening (ḫr ir m-ḫt ḥr tr n rwhꜣ, U25), and the conjunctive carries on the iw·f ḥr ꜣtp·f just before it, which `i` itself renders in the past ("he loaded himself"). · `l` "and-he · bring", `i` "and he brought his cattle in front of him, …"; the note now says the conjunctive takes the past sense of the clause before it.
- U29 (w316) · glyph tr + n · minor · ꜥd: V26 had tr "ꜥḏ" while the reading is ꜥd, so the tr chunks did not spell the reading. · V26 tr → "ꜥd" (the spool's ꜥḏ used for Late Egyptian ꜥd, like the d for ḏ in snd), and the note says so. The reading and lemma are unchanged.
- U4 · n · style · The note said ꜥq's bird was "approximated by G35", but the established file does not mark w48 approx. · "the cormorant G35 ꜥq".
- U37 · n · minor · ḥrw 'except' was called uncertain, but the note did not say why. The page shows D2 D21, Z7 and the road with shrubs N31, not the horns. · Added: the grammar's usual word is wpw-ḥr, with wp written by the horns F13; here ḥr stands first and the sign is the road, so the group is read as it stands (Moldenke's one word).
- U5 · i · style · "brought out a big jar": "out" is not in the Egyptian (iw·f in wꜥ n ḥnw ꜥꜣ). Part 01 removed the same addition. · "brought a big jar".
- U12 · i · style · "let us spend an hour lying down together": "spend" and "together" are not in the Egyptian, and the wording matches a familiar rendering. · Rebuilt from iri·n n·n wnwt sḏr: "let us make ourselves an hour of lying down."
- U16, U17 · i · style · "you are like a mother to me", "your husband is like a father to me". Part 01 renders the same construction (m-di·f mi sḫr n šri) as "was with him in the manner of a son", and the wording here matched a familiar rendering. · "you are with me in the manner of a mother", "your husband is with me in the manner of a father".
- U15 · l · style · "to · excellence · twice". Part 01 has "to · excellent · twice" for the same r iqr sp-sn. · Harmonised.
- U26 · i · style · "with all the things of the field": a familiar rendering. Part 01 pass 2 changed the same phrase. · "with every thing of the field" (the note already had this).
- U33 · i · style · "pour water over his hands": "hands" is plural where the Egyptian has ḏrt·f (singular), and "pour" plus the plural match a familiar rendering. · "She did not put water on his hand, as was his custom,".
- U34 · i · style · "lit a light": the note says no object is written. · "kindled (a light)".

Total: 0 major, 10 minor, 8 style.

### Considered and refused

- Drafter's flag w103 (I10 = S43): handled correctly (see change above, note sharpened). The code is not changed: the build compares the sequence, and the establish rule is to correct the reading, never the signs.
- Drafter's flag w172 (Aa1 for sp): handled correctly. The word split of established w172 into iqr + sp-sn is allowed (the packet permits splitting) and follows part 01. Only the note was strengthened.
- Drafter's flag on the hꜣy classifier (D53 vs D41): the role and tr are right as det, "". Only the claim that the two signs differ was wrong (corrected).
- U35 sḏr·ti (w387): the two reeds carry tr "·i", "i", which do not spell ·ti. Kept: the note says the stative ending is written here without its t. A tr "t" on a reed would be false, and reading sḏr·y would hide the form. It is the same kind of case as rmn·k read rmn·i (U8). Pass 2 may prefer a different reading.
- U14 / U28 i.ḏd n·st, n under lemma `n`: the note reads this n as the n of the old sḏm·n·f relative form, but the lemma `n` is glossed as the negation or the preposition 'to'. I did not change the lemma, because gloss.json is being written in parallel and a new lemma would leave it out of step. Pass 2 should decide whether the glossary's `n` entry needs a "· the n of the sḏm·n·f / relative form" broadening.
- U4 ꜥḏd with N35 phon "n" + A1 det (Moldenke's "inexplicable" signs, left unread): this is part 01's practice (signs the word cannot explain keep their value, with a note). Kept.
- U8 rmn·i with V31 tr "·k": a scribal slip corrected in the reading only. The note opens "The papyrus writes …; read …" (Ani convention for the scribe's slips; Moldenke also calls it the scribe's mistake, not a misprint). Kept. The same applies to U16 mdt written dt.
- U34 bwpwy·st (Moldenke's "iset by mistake for paiset" joined to bwpw): kept. The signs support bw-pwy·s with the reeds as part of the negative, and the note gives Moldenke's view and the reason.
- U0 di·t "a sḏm·f … used as a polite command" (after the imperative ꜥḥꜥ it could also be called a subjunctive of purpose); U1 i.ir as the emphatic form after pꜣ wn; U5 iw ib·f r iṯꜣ as the Third Future shape; U13 kꜣ + sḏm·f; U21 nn for bn; U22 bn iw·i ḥr (irregular, flagged); U18 cleft mntf + participle; U30 and U36 m for the cleft particle in; U33 tm + infinitive; U34 and U37 bwpw; U37 ꜥḥꜥ for ꜥḥꜥ·n + sḏm·f: all checked against the forms and accepted.
- U3 "leave my hair half done (?)" for ḥr wꜣt: interpretive, but marked (?) and argued in the note. Kept.
- U30 `i` "who beat me": "me" is not written (the note says so); English needs an object here. Kept.
- U25 and U31 bḥꜥw rendered "returning(?)" / "went back (?)": the word of part 01 l. 6, whose reading is unknown. Here the context fixes the sense, flagged (?), and the note says the reading is not known. Kept.
- Names: Bata appears only in `about`; the text calls him pꜣ ꜥḏd "the youth", and `l`/`i` keep that. Anubis is not named in this part, and Pharaoh does not occur. Nothing is bowdlerised: the proposal (U12), the false accusation (U30, U36–37) and Moldenke's "criminal intercourse" for mdt (U36, answered from the words) are translated as they stand.
- `say`: every word checked against the classroom rule and part 01. Numbers are said as number words with `num` and the house numNote (U8, U13). No change.

### Open questions for the owner
- **w103 (l. 25)**: the established file codes the first sign I10 (cobra, marked approx), but the print shows the staff S43, the same as w397 and w404 at l. 40. Recode w103 to S43 in source/established/two-brothers-02.json and re-pin? The unit's tr "md" already gives the reading.
- **w172 (l. 29)**: coded Aa1 (ḫ), but the print shows a ring with two inner strokes, the sp sign (O50, as in part 01). Recode to O50? The unit's tr "sp" already gives the reading.
- **hꜣy classifier (w189 l. 30, w330 and w339 l. 37, w391 l. 40)**: one type in the print, coded D53 once and D41 three times. It is the phallus (D53, or D52 without the issue). Recode all four the same way? The units have det, tr "" in all four places, so only the code would change.

## Pass 2

Reviewer pass 2 (adversarial). I checked every gloss.json entry against the text and against Late Egyptian grammar. I checked every known lemma (known-lemmas.json = part 01's glossary) against each of its uses in units.json. I then made a second full pass over units.json: signs, roles, tr, labels, l, i, say, num. Pass 1's changes were verified and are kept. Edits were made by script (json load / modify / dump, ensure_ascii=False, indent 1). gen.py and mkgloss.py were not rerun. Every `__broaden__` value was checked by script to begin with the known entry verbatim and whole, followed by " · ". `drycheck.py` → OK (38 units, 405 words, 0 glossary errors, no WARN).

### Changes

Glossary (gloss.json):
- tw · grammar · major · Called a "dependent pronoun", with tw·i 'I' as the example. The 1st singular dependent pronoun is wi. tw·i is the Late Egyptian subject pronoun of the First Present. Only tw·k / tw·t also serve as the dependent pronoun, after mk (U16). · The entry now describes the pronoun stem with a suffix: the First Present subject (tw·i, tw·k, tw·t, tw·n) and also the dependent 'you' after mk.
- bn · grammar · major · The entry gave "bn iw·f ḥr sḏm 'he does not hear'" as the negative of the First Present. That pattern is not the negative First Present: that is bn sw ḥr sḏm, and the Third Future, bn iw·f r sḏm, was not mentioned. · Corrected, with both patterns and sentences without a verb.
- sin · meaning · minor · "causative of an older word 'turn'" is an invented etymology. · Removed. The entry is now "to hasten, hurry, run (verb; written with the walking legs)".
- nši · meaning · minor · "Budge: nesḥau" is an invented citation: Budge is not a source for this text, and the form matches nothing. The reading is also uncertain. · "hair, a lock or tress (?) … reading not certain".
- snḏ · meaning · minor · "Budge: sennut" is an invented citation. · Removed. Added the noun 'fear' and the Late Egyptian spelling snd.
- bṯꜣ · grammar · minor · "Late Egyptian; sense taken from the context": bṯꜣ 'wrong, crime' is an old, well-known word. · Now "wrong, wrongdoing, crime (noun m.); to do wrong (verb)", with the btꜣ spelling noted.
- mḫr · grammar · minor · "Late Egyptian; sense taken from the context": the word for storehouse/granary is known. · Corrected.
- ꜥn · grammar · minor · "Late Egyptian" and an invented particle sense, 'further, moreover'. · "again, once more (adverb)".
- ꜣḫ · grammar · minor · Labelled an adjective and "Late Egyptian", while the unit's note (U13) reads the verb of quality 'be useful'. · Now "to be useful, good, profitable (verb of quality; ꜣḫ n 'be good for' someone); useful, effective (adjective)".
- ꜥḥꜥ · grammar · minor · "at the head of a narrative clause, 'then' (Late Egyptian; ꜥḥꜥ ḏd·st …)": ꜥḥꜥ·n is the older narrative auxiliary, the label wrongly made it Late Egyptian, and the example was pinned to l. 40. · Now "also ꜥḥꜥ·n, 'then', the auxiliary that opens a narrative sentence … the n is sometimes not written".
- nim · grammar · minor · "written m in the older language" confuses things: m is the spelling of the particle in before nim, not of nim. · Now "interrogative pronoun of Late Egyptian, from older in m; in nim, also written m nim".
- bwpw · grammar · minor · Glossed only as "has not". The example was pinned to bwpwy·st. · Now "did not, has not (Late Egyptian negative of the past …; also written bw-pwy)".
- bꜣ · meaning · minor · "written with the human-headed bird": here it is written with the jabiru G29. The Late Egyptian 'anyone' was stated as certain. · Both spellings given; 'a person, anyone (?)' is marked doubtful.
- ·i · meaning · minor · "the reed or the man sign": the 1st singular suffix is written with the seated man, or the seated woman when a woman speaks (U3, U10 …). · Corrected.
- ·t · meaning · minor · "written with the seated woman": this pinned the entry to this part. · The entry now says the bread-loaf t, and in Late Egyptian also the seated woman.
- stꜣ · meaning · minor · "also to drag, draw": that is sṯꜣ, another lemma. · Removed. The entry is now "to kindle, light (a fire or a lamp) (?) (verb; written with the brazier as classifier; sense uncertain)".
- ꜥḏꜣ · meaning · minor · "sense uncertain; from the verb ꜥḏꜣ 'do wrong, be violent'": 'be violent' is invented, and the noun is not doubtful. · Now "wrongdoer, guilty man (noun m.; from ꜥḏꜣ 'be wrong, guilty') · also wrong, falsehood (noun)".
- wḏfꜣ · grammar · minor · The entry said "noun m." only, but the word is the verb 'delay' (wḏf written with ꜣ), used here as an infinitive after dit. · Now "to delay, be slow (verb …); delay (the infinitive used as a noun)".
- ṯnr · grammar · minor · "(noun f.)": the gender is not shown here, and ṯnr is also the adjective 'strong' (the U10 note). · Now "strong, mighty (adjective); strength (noun; plural ṯnrw, deeds of strength)".
- mdt · grammar · minor · "verb and noun f.; infinitive mdt 'speaking'". · Now "to speak (the Late Egyptian infinitive of mdw 'speak'; mdt m-di 'speak with'); word, speech, matter (noun f.)", as the notes read it.
- sḫm · meaning · minor · "stative sḫm·ṯi 'she is overpowered (?)'; sense uncertain here": the entry was pinned to l. 38. · Made general: "to have power, prevail (over: m); power, might (noun) · the stative also 'overpowered' (?)".
- ḥrw · meaning · minor · Glossed as certain, "(preposition; Late Egyptian)". The U37 note calls the reading uncertain. · "except, apart from (?) … reading uncertain; perhaps from ḥri 'be far', which takes the road as classifier". The same sentence was added to the U37 note.
- ꜣby · meaning · minor · "written with the animal sign": here the classifier is the hide F27. · "with the hide as classifier"; Moldenke's form dropped.
- bši · meaning · style · "(?) … written with a classifier of the mouth": bši 'vomit, spew' is a known word. The doubt is about this group, and the unit says so. · "to vomit, spew out (verb; with the spitting mouth as classifier)".
- qdr · meaning · style · "(noun m.; … Moldenke: 'dirt, filth')": the gender is unknown, and the sense is only Moldenke's guess. · "dirt, grime (?) (noun; a word not otherwise known; the sense is a guess)".
- šmꜥ · meaning · style · The entry said adjective only, and its example was pinned (ꜣby šmꜥ). · "Upper Egypt, the South (noun); southern, of Upper Egypt (adjective, after a noun)".
- tm · format · style · The entry had nested parentheses inside the grammar label. · Reformatted: the negative verb, then the homograph "to be complete".
- qnd, smi, ẖꜣr, ꜥd, šꜣw, ꜥq, wn, pḥty, hꜣy, rmn, qnqn · format / meaning · style · Moldenke's English was quoted in the entry ("Moldenke: 'speech, news'" etc.), or the entry had a pinned example (rmn·k, qnqn·ṯi, i.wn) or a nested or invented label: pḥty "noun f."; hꜣy "Late Egyptian; also 'male'"; wn "the wn hare sign · … (see wnn)"; ẖꜣr "Late Egyptian". · Made general and in part 01's shape, with no Moldenke wording.

Broadenings (`__broaden__`, old entry verbatim + " · " + new sense; the glosser had made none):
- n · minor · The n of i.ḏd n·st (U14, U28), which the notes read as the n of the old sḏm·n·f, was covered neither by 'not' nor by 'to, for'. Decided: broaden. · "also the n of the old sḏm·n·f, still written in some Late Egyptian copies between a relative form and its subject (i.ḏd n·s 'which she said') (?)".
- pꜣy · minor · pꜣy 'this', the demonstrative (U13, U19; the U19 note says expressly "not the possessive article"), was not covered. · "a second word of the same spelling: this (Late Egyptian demonstrative; fem. tꜣy, plural nꜣy)".
- ꜣtp · minor · tꜣy·f ꜣtp 'his load' (U23), a noun, was not covered by "to load, be laden". · "also ꜣtpt, load, burden (noun f.; the t often not written)".
- m-ḫt · minor · m-ḫt standing alone as 'afterwards' (U25) was not covered. · "also, standing alone, afterwards (adverb)".
- ir · minor · The auxiliary i.ir, with its emphatic use (U1) and the cleft participle (U30), was not covered. · Added.
- in · minor · in written m (U30, U36, the cleft particle before a noun and before nim) was not covered; the entry had only the spelling n. · "the particle in also written m in Late Egyptian (m nim 'who is it?')".
- wꜥ · minor · wꜥ n + noun, the indefinite article (U5), was not covered. · Added.
- mtw · minor · The entry says the conjunctive carries on "a command, habit or future", but pass 1 reads U27's mtw·f as carrying on a past narrative. · "also, rarely, carrying on a narrative of the past ('and he brought') (?)". This is doubtful, and it is marked so.

Units (units.json):
- U30 · n · minor · Pass 1's rewrite left a broken sentence ("… the classifier of 'male, husband', and that is the sign meant and the roll."). · Rewritten: the signs of hꜣy in order, then the D41/D53 statement.
- U37 · n · style · The reading ḥrw was left without any explanation. · Added the possible source ḥri 'be far', whose classifier is the road, marked "perhaps".
- U22 · i · style · "to anyone at all": "at all" is not in n rmṯ nb. · "to anyone."

Total: 2 major; 30 minor (21 glossary entries, 8 broadenings, U30); 7 style (bši, qdr, šmꜥ, tm, the batch of 11 small entries counted once, U37, U22).

### Considered and refused
- Pass 1's changes: all re-checked (U11, U12 labels; U20 m-ir; U27 past conjunctive; U29 V26 tr ꜥd; i rebuilt in U5, U12, U16–17, U26, U33, U34). Kept.
- Copying the Book of the Dead entries verbatim for lemmas shared with Ani (ꜥḥꜥ, ꜣḫ, ḏrt, smi, stꜣ, tw, sḫm, bṯꜣ, ḫmt, iḫ, ḥnw, ḥrw …), as part 01 pass 2 did for its lemmas: not done. Part 01 copied them because the build had no entry otherwise. Here every lemma has its own entry, so the build does not need the copies. Several Ani entries describe different homographs (ḏrt 'kite', ḫmt 'think', iḫ 'so, then', ḥrw 'top', stꜣ 'drag') and would mislead in this text. Ani's wording was used only as a lexical check. Owner question below.
- U35 sḏr·ti with reeds tr "·i", "i": as pass 1 (a tr "t" would be false).
- U13 `i` "It will be good for you (?)" for ꜣḫ n·k: the tense is inferred from the promise that follows (kꜣ + sḏm·f), and it is marked (?). Kept.
- U0 `i` "so that I can hurry off": the note gives this purpose reading and Moldenke's alternative. Kept.
- U14 / U28 i.ḏd n·st: the agent reading (n = in, 'said by her', as n ꜥḏꜣ in U29 / U32) is also possible. The draft's sḏm·n·f reading is kept, and the glossary is broadened to match (see above).
- mtw·f `say` metuef beside mtw·k metuk: inconsistent with the rule (w → u), but it is exactly part 01's published say. Kept for consistency.
- W24 tr "n" in sin and ḥn, "nw" in ḥnw and wnwt (comp): the sign gives w only where the reading has a w. Kept.
- ḫr 'for, and' at the head of clauses (U10, U16–18, U21–22): covered by the known entry ("the particle ḫr, which brings in a further case or a consequence"). Not broadened.
- nn for bn (U21): the known nn entry covers the negative of the future. The note explains the spelling. Not broadened.
- Numbers (U8, U13): say = number word, with num and numNote. Correct.
- Nothing is bowdlerised. The proposal, the accusation and the beaten-woman scene are translated as they stand.

### Open questions for the owner (pass 2)
- Lemmas shared with the Book of the Dead have their own, Late-Egyptian-shaped entries in this work's glossary. They are not Ani's entries copied verbatim (part 01 copied Ani's). Keep the separate entries, or merge Ani's glossary for this work in the hook (see QUESTIONS.md, 2026-12-13)?
- (Pass 1's three recoding questions, w103 S43, w172 O50 and the hꜣy classifier, stand unchanged.)
