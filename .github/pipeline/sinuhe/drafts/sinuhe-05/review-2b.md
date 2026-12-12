## Pass 2 (b): units 35–64

Reviewer pass 2 (b) makes a second full pass over units 35–64 of units.json: 30 units, packet words w250–w507, Maspero p. 18 l. 2 – p. 20 l. 3 (the rest of Sinuhe's letter and the return of the narrative). It also checks the 41 glossary keys listed under "B_units_35_64" in pass2-split.json: 29 top-level entries and 12 "__broaden__" entries. The other reviewer covers units 0–34 and the A keys, and nothing of theirs was touched.

Unit numbers are 0-based, as in units.json and review-1b.md.

What was checked:
- every word against the packet: signs, roles and tr, the reading, Maspero's transliteration and French (as a check on sense only), the readers' UNSURE notes;
- every grammatical label in the notes and morph glosses;
- `l` word by word, and `i` against `l`;
- house renderings, against conventions.md and the published sinuhe-01–04 (Tjenu, Qedem, mk with the unread arm, nfw, the sḏm·tw·f, rdi read di by sense, `say` of names);
- the (?) marks and `say` by the classroom rule;
- pass 1 (b)'s own changes (review-1b.md);
- every B-key entry against each of its uses in the whole of units.json (all uses fall in 35–64) and against the signs;
- the glosser's "__doubts__" that concern B keys;
- remembered modern-translation wording, in units and glossary alike. No modern translation was opened.

All edits are made by `scripts/pass2_b.py`:
- It loads units.json and gloss.json fresh and edits both in place; paths come from the env vars `UNITS_JSON` and `GLOSS_JSON` (default: the real files).
- Every replacement asserts its old text (morph glosses assert their old gloss, or its absence).
- It asserts that sign codes and their order are unchanged, that units 0–34 and the head fields (titleEn, part, about) are as loaded, that only B keys change (top level and "__broaden__", each broadening still the known entry whole + " · "), that no key is added or removed, and that "__doubts__" is untouched (left for the coordinator to delete).
- It writes nothing until all assertions have passed. It runs the same before or after the other reviewer's script.
- A word in 35–64 whose entry has several senses but no morph gloss prints a warning (none printed).

The script was run once on scratch copies, then once on the real files. It changed units 35, 36, 39, 41, 42, 44, 45, 47, 55, 57, 59, 60, 63 and 64, and the top-level entries idḥy, qmd and tnw. `PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py` on the real files reports:
- 1710 signs in the units, the packet and the established file alike;
- SELF-CHECK ERRORS: none;
- VALIDATOR errors: 0, warnings: 0;
- multi-sense lemmas without a morph gloss: none.

### Pass 1 (b)'s changes: checked and upheld
- The rebuilt `l` / `i` of U36 (wnn noun clause as the object of siꜣ·f), U38, U44 (ḫmt 'think'), U45 (qmd, rwd·i as subject sḏm·f), U46, U50, U51 (stꜣ 'drag'), U52 (sꜣ 'back'), U55–56 (mk … mk; ḥbs 'clothe'), U57–58 (sḏm·f of circumstance as a condition), U61 and U63: each checked again against the grammar and for remembered wording.
- The ḏs·f misprint note (U38), the walking legs moved to iwt (U59–60), wḏ's w as comp (U41), imnt's and wꜣst's t as phon (U35, U62), ꜣḫt tr (U56), the `i` fixes of U35, U39, U41, U42, U47, U53, U59, U40 and U64, and mtrw `meteru`.
- Pass 1's refusals (U54 formula, U48/U49, U62 "this august nose of yours", W24 comp nw, iṯ's X1 comp) are upheld; see "Findings refused".

### Changes: units

**Major:** none.

**Minor**
- **Morph glosses, U35–U64 (counted once).**
  - Wrong: 13 words carried no gloss although their final entry (known, broadened or this part's) has several senses, so the popup would show, for example, "servant · to work, serve" under every bꜣk im, "me, I · mummy-case, coffin" under U55 wi, and "eldest · the Eldest, Semsu (god's name)" under U64 smsw. selfcheck.py looks only at known / Ani entries and did not list them.
  - Done: the sense used, each:
    - bꜣk (U35, U36, U39, U44, U59 ×2, U60): "servant (noun m.; bꜣk im 'the servant here', a writer speaking of himself)";
    - U41 mki: "Meki (personal name; an Asiatic of Qedem)";
    - U42 mrwt: "love (… m mrwt kꜣ·k 'through love of your ka'; Maspero 'me-marouît, par amour pour')";
    - U57 mrwt·k: "love (… n mrwt·k 'for love of you'; Maspero here 'ne-marouîte-k, à ton gré')";
    - U45 rwd·i: "to go away, depart (?) (verb; here the sḏm·f with ·i as its subject, the object of rḫ·i; not rwḏ 'be firm')";
    - U55 wi ×2: "me, I (1st sg. dependent pronoun; mk wi 'look, I …')";
    - U64 smsw: "eldest (adjective, after its noun; sꜣ·i smsw 'my eldest son'; Maspero 'le fils aîné')".
- **U36 snḏ · morph gloss.**
  - Wrong: the gloss gave the stative as "'was afraid'"; `l` and `i` (rebuilt by pass 1) have the present, "is afraid".
  - Done: "'is afraid'".
- **U47 idḥy · `l`, n (remembered wording, possible).**
  - Wrong: "a Delta-man" in `l` and the note is the shape of a remembered modern rendering of this couplet. `i` already had "a man of the Delta".
  - Done: `l` "a-man-of-the-Delta"; the note quotes "'as a man of the Delta sees himself in Elephantine'". The glossary entry follows (below).

**Style**
- **U45 · n.** The note listed the signs as "E23 (rw), w, w, d" without saying why the reading has one w. Now "w as its complement, a second w (written, not read: the reading has one w)", as the house rule for a spelling-only w.
- **U63, U64 · n.** The notes said "my property" where `l` and `i` (after pass 1) say "my things" for ḫt. Now "my things" in both notes.

**Counts (units): 30 units checked; outright wrong in 2 (U36 gloss tense, the 13 missing glosses); major 0, minor 3, style 2.**

### Changes: glossary (B keys)

All 41 entries were checked against every use in units.json (all their uses are in 35–64) and against the signs. Each of the 12 broadenings keeps the known entry whole + " · " + the new sense (asserted), and each fits its uses: imntt (U35 imnt), siꜣ (U36 noun, participle, sḏm·f), ꜥꜣ (U37, U38 adjective; U43 the verb with the speech classifier), nḏ (U39 nḏ rꜣ), mrwt (U42, U57 'love'; U60 'wish'), ist (U44 is), sšmw (U46 sšm), m-sꜣ (U48 'after'; U64 'over' (?)), ꜣḫt (U56), nftft (U50), st (U36, U37 pronoun; U45, U55, U59 ist 'place'), špss (U62 adjective).

**Minor**
- **qmd (doubt).** "reading and sense uncertain" was wrong for the reading: q, m, d are clear in the print and Maspero reads the same consonants. Now "qmd — to think out, devise, contrive (?) (verb; with the man with hand to mouth as classifier; Maspero qâmadou 's'affliger, prendre le deuil'; the reading is his too, the sense uncertain)".

**Style**
- **idḥy.** "Delta-man" (see U47). Now "one of the Delta marshes, a man of the Delta (noun m.; nisba of idḥw …)".
- **tnw (doubt).** "number, count; each, every (?) (noun; …)" called "each, every" a noun sense. Now "number, count (noun) · with a noun, each, every (?) (…) · a second word of the same spelling: where? (interrogative adverb)".

**Counts (glossary): 41 entries checked; outright wrong 1 (qmd); minor 1, style 2.**

**Total pass 2 (b): major 0, minor 4, style 4.**

### "__doubts__" in the B keys: decided (the block is left for the coordinator to delete)
- **tnw.** Kept as a new top-level entry with two words: 'number; with a noun, each (?)' first (Maspero 'comptes, nombres: tout ce qui', and the only sense that fits U42), and Ani's published 'where?' as a second word of the same spelling. Grammar reworded (above).
- **ḫmt.** Agreed: the known entry already has "three · a second word of the same spelling: to think, expect, intend"; U44's morph gloss picks "think". No broadening needed.
- **rwd.** Kept. The lion E23 gives rw, not the ꜣ of Maspero's aoudou; the walking legs and r 'from' point to a verb of motion, not rwḏ 'be firm'. Ani's rwd 'be firm' (a spelling of rwḏ) stays as a second word of the same spelling; U45 now has a morph gloss that picks the first and says it is not rwḏ.
- **qmd.** Kept 'think out, devise, contrive (?)', with Maspero's 's'affliger' in the entry: the speech/thought classifier and the object s (the flight) want a verb of thinking out. Only the "reading uncertain" clause was wrong (above).
- **ḏꜣtyw.** Kept as Maspero's zaâtiou (?), with (?) in `l`, `i`, note and entry. The bird's own values (pꜣ, ḫn) give no word for people that suits the line, and the entry already says the value ḏꜣ is his.
- **ḫꜣt.** Kept 'marsh, marshland (?)', resting on Maspero's khâît. The signs (M12 ḫꜣ, w, t, place classifier, strokes) give ḫꜣt, and the place classifier and the parallel with idḥy support a kind of land. The (?) stays in the entry; the U47 note records that the word is printed from PR l. 66.
- **šd** is an A key (A_units_0_34), and its doubt concerns unit 15's 'read out'. From this half only U35 uses it ('who rescues (?)'), and the entry's first sense, 'take, take away; to rescue', covers that. Not touched.

### Findings refused
- **U54 "Ra has put the fear of you throughout the land, and the dread of you in every foreign land."** Upheld as pass 1 left it. It is the literal of di·n rꜥ snḏ·k ḫt tꜣ ḥryt·k m ḫꜣst nbt, a formula; any English for it will look the same.
- **U48 "I was not afraid; no one ran after me."** Upheld. "No one ran" is the plain English of the impersonal n sḫs·tw "one did not run"; a stiffer wording would only avoid a likeness by giving up real English.
- **U60 `i` "a homecoming (?)" for iwt "a coming".** Kept: the (?) and the note give the reasoning, and the context is the return. `l` keeps "a-coming".
- **U43 n ꜥꜣ ṯnw n·k rendered as a present.** Kept. The note takes ꜥꜣ as the verb 'be great' denied, not as an n sḏm·f of the past. With an adjective-verb, the present reading ('Tjenu is no great thing to you (?)') suits the comparison that follows (iw·s mitt ṯsmw·k), and the (?) is there.
- **`say` of s 'man' (`se`) beside the pronoun s(y) (`es`).** Left as drafted: the published parts have both forms (sinuhe-01 `se`, sinuhe-03/04 `es` and `se`). The coordinator may settle one.
- **rdwy·i `redwii`.** Kept: it follows sinuhe-02 and the rule (w before a vowel). sinuhe-04 has `reduii`, so the published parts differ.

### For the coordinator
1. **"__doubts__"** is untouched; delete it after both pass-2 scripts have run. All B-key doubts are decided above.
2. **šd's doubt** belongs to the A reviewer. U35's use fits the entry's first sense whatever they decide.
3. Pass 1 (b)'s points 1 and 2 still stand: w288 (D46 for the bolt in ḏs·f) and the forearms coded D36 where the sense wants D37 (w313, w414, w476, w490) are upstream sign-code decisions that units.json cannot make.
4. selfcheck.py looks for multi-sense entries only in known-lemmas / Ani, not in gloss.json. pass2_b.py checks against gloss.json too, so its warning list should be the one to trust for 35–64 (it printed none).
