## Pass 2 (b): units 26–67 and their glossary keys

Reviewer pass 2 (b) makes a second full pass over units 26–67 of units.json (packet words w184–w403, Maspero p. 21 l. 11 – p. 24 l. 1). It also covers every gloss.json entry, broadening and doubt whose lemma first occurs in units 26–67:
- 27 top-level entries: iꜣwt, šrr (now šri), sḫpr, m-bꜣḥ, qmꜣ, mḏyt, mꜣꜥt, mnit, sššt, mꜥs, ḫkr, nbwt, sbꜣ, šmꜥs, mḥs, wꜣḏyt, pwt, hꜣy, šsr, itmw, ·n, ḫnt, sꜣ-mḥy, ṯꜣyt, dgi, mm, ·tn;
- 7 broadenings: snḏ, wšb, mri, sbḥ, twt, sfḫ, rwi;
- 7 doubts: mm, šrr, ḫnt, itmw, wꜣḏyt, ḫkr, pwt.

Units 0–25, the head fields and the other keys belong to the other reviewer. The one exception is the U25/U26 move, which the coordinator allowed (see below). No modern translation was opened.

What was checked:
- every word against the packet: its signs, roles and tr, the reading, Maspero's transliteration and French, the UNSURE notes;
- every grammatical label in the notes and morph glosses;
- `l` word by word, and `i` against `l`;
- (?) marks, `say`, and house renderings against conventions.md and sinuhe-01 to -05;
- pass 1 (b)'s changes;
- each entry I own against its uses, the Ani glossaries (ani-*.json) and Maspero.

All edits are made by `scripts/pass2_b.py`.
- Each replacement asserts its old text, and each morph gloss asserts its old gloss.
- It asserts that sign codes and their order are unchanged, that units 0–24 and the head fields are unchanged, and that the file still has 68 units.
- It loads gloss.json again just before writing and changes only my keys in that fresh copy. It asserts that every other top-level key and broadening is untouched, that no key is added or lost except šrr → šri, and that `__doubts__` is untouched (left for the coordinator to delete).
- Paths come from `UNITS_JSON` and `GLOSS_JSON`.

The script ran once on scratch copies, and selfcheck.py on that copy was clean. It then ran once on the real files (md5s checked first: neither file had changed since I loaded them). The output is byte-identical to the scratch result. `PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py` on the real files reports:
- signs 1440 = packet = established;
- 68 units and 403 words;
- SELF-CHECK ERRORS: none;
- VALIDATOR errors 0, warnings 0;
- multi-sense lemmas without a morph gloss: none.

### The U25/U26 couplet: one unit now (major, structural)
- Wrong: hd im·k ṯni / pḥ·n·k iꜣwt is a parallel couplet that makes one thought ("old age has fallen upon you; you have reached old age"). The draft cut it at the line between the two drafters' halves.
  - U25 held the end of the king's sentence that began in U24 (ḥw·n·k ḫꜣswt ir·n·k wꜥrt) and also the first line of the couplet.
  - U26's note talked about "the two halves of the draft" and quoted the word as "tni", but it is written ṯni.
  - conventions.md says a unit is "one verse line or a couplet of verse lines that make one thought". U62 and U63 keep their couplets in one unit, with "\n".
- Done: this is a move of three words, not a merge of the two units. A merge would have mixed two sentences and pushed the note past 1600 characters.
  - The last three words of U25 (hd, im·k, ṯni) move to the head of U26. Their part of U25's `l`, `i` and note moves with them, word for word.
  - U25 now ends at "… and taken flight." Its note ends "The king's words go on with a couplet on Sinuhe's age." The rest of the U25 note is unchanged.
  - U26:
    - ln is now 10;
    - `l` is "has-fallen · on-you · old-age\nhave-reached-you · old-age";
    - `i` is "Old age has fallen upon you;\nyou have reached old age." "set upon" is now "fallen upon", which follows `l` and the note;
    - the note opens "Maspero p. 21 ll. 10–11: a couplet on Sinuhe's age …", and the draft-process sentence is gone.
  - The unit count stays at 68, so U27–U67 keep their numbers.
- **For the other reviewer / coordinator:** pass2_b.py asserts the old U25 `l`/`i`/`n` tails. If pass2_a.py changes U25's hd/ṯni text or its last sentence, whichever script runs second will fail its assertion and must be adjusted. Mine has already run, so it is pass2_a.py that must take the new U25 (4 words) and U26 (5 words) into account. tni's broadening is still theirs.

### Changes: units

**Major**
- **U60 · l, i, ḫnt gloss; U61 · n (remembered wording).**
  - Wrong: "give us this good gift (?)" has the shape of a remembered modern rendering. "Gift" does not come from Maspero, who has "khounouîtou, grâce".
  - Done:
    - `l` is now "favour (?)";
    - `i` is now "give us this good favour (?)";
    - the morph gloss is now "favour, grace (?) …";
    - in U61's note, "what the gift is" is now "what the favour is".

**Minor**
- **U39 · i, stꜣ gloss (remembered wording, possible).**
  - Wrong: "Then the king's children were ushered in." "Ushered in" is not in `l` ("to-be-led-in") or in Maspero's "conduire".
  - Done: "… were led in." The gloss is now "to draw, lead; to lead in (… Maspero satâou 'conduire')".
- **U27 šrr · lemma key.** Keyed to Ani's šri; see the doubts below. The reading and `say` stay as šrr / `sherer`, so the "n šrr" in the other reviewer's n broadening still matches. The gloss now says "here read šrr, a writing of šri 'small', the second r not written".
- **U50 nbwt · role of X1.** The t was `comp`, but it is the feminine ending, not a complement of nbw. It is now `phon` t. Sign and tr are unchanged.
- **U53 twt · gloss.** "to be gathered, assembled; to be alike" mixed two words: "be alike" belongs with twt "likeness". It is now "to be gathered, assembled".

**Style**
- **U65 iw·f, r · gloss.** Both glosses opened with a bracket and gave no meaning. Now:
  - iw: "opens a statement (particle; …)", as in sinuhe-03 and -05;
  - r: "to, as (preposition; …)".

Units: 42 checked (U25 touched only for the move); major 2 (the couplet, U60), minor 4, style 1.

### Changes: glossary (my keys)
- **šrr → šri (doubt; minor).** Ani's šri "little, small" is the same word: the adjective-verb "be small", here with the small-bird classifier. Coordinator's rule: follow the Ani key where the word is the same. The šrr key is deleted, and šri takes its place in the key order, with Ani's entry (ani-110) kept whole: "šri — little, small, brief (adjective; feminine šrit; Budge: śerà) · also child, little one (noun; šriw plural) · also written šrr, to be small (adjective-verb; with the small bird as classifier; Maspero sharaou 'petit')".
- **ḫnt (major, with U60).** The second word was "gift, favour (?)". It is now "favour, grace (?)", after Maspero's 'grâce'. Ani's first word is kept whole.
- **sššt (minor).** The entry made sšš feminine and cited Maspero's verb "jouer du sistre" as if it were the noun. Maspero has sashashou as a masculine noun, 'sistre', and sashashouît as a verb. Now: "sššt — sistrum, the sacred rattle of Hathor (noun f.; with the sistrum as classifier) · also sšš, without t (noun m.; Maspero sashashou 'sistre'; he takes the writing with t, sashashouît, as the verb 'jouer du sistre')".
- **twt broadening (minor).** "to be gathered, assembled; to be alike (?)" is now "to be gathered, assembled (?)". The known entry is kept whole, as the script asserts.
- **mḏyt (style).** The entry now names the plural strokes and quotes Maspero in full: "subst. fém. plur.: cri, clameur (lecture incertaine)".

Checked and left as drafted:
- iꜣwt: Ani's whole, with the (?) on "old age" dropped because the A19 classifier and Maspero make it sure;
- sḫpr, m-bꜣḥ, qmꜣ, mꜣꜥt, sbꜣ, wꜣḏyt, hꜣy, dgi, ·n, ·tn: Ani's entry whole, with Maspero added;
- mnit, mꜥs, ḫkr (ḫkryt (?) beside Ani's ḫkrw), nbwt, šmꜥs, mḥs, pwt, šsr, itmw, sꜣ-mḥy, ṯꜣyt, mm;
- the broadenings snḏ (snḏw), wšb (noun), mri (mrt), sbḥ (noun), sfḫ ("loosen"), rwi ("leave");
- each was checked against all its uses, and none is pinned to a line, invents a form or misnames the grammar.

Glossary: 34 entries checked; major 1 (ḫnt), minor 3 (šri, sššt, twt), style 1 (mḏyt).

**Total pass 2 (b): major 3, minor 7, style 2.**

### Doubts in my scope: decided (the `__doubts__` block is left for the coordinator to delete)
- **šrr:** rekeyed to Ani's šri (above). It is the same word, so a separate key would split one lemma across the two works.
- **mm:** kept as a separate key, not Ani's mmꜥ.
  - Ani's mmꜥ is "a word or particle not identified … taken as 'since' (?)", read in one Ani passage after mi. It is not the preposition "among".
  - Here the word is the known preposition mm "among, between", as Maspero says (maâ-maâ "entre, parmi"), and the sense fits (smr mm srw).
  - They are not the same word, so they keep separate keys.
- **ḫnt:** kept as a second word under Ani's key. Both senses are doubtful; the sense is now "favour, grace (?)".
- **itmw:** kept. "Lack of breath (?)" fits the parallel with nfw "breath", and Maspero's "en perdition" is in the entry.
- **wꜣḏyt:** kept under Ani's goddess. The uraeus is the goddess on the brow, and the unwritten ending is marked (?).
- **ḫkr:** kept: ḫkryt (?) as a feminine plural writing beside Ani's ḫkrw.
- **pwt:** kept. The m + pwt split stands, as pass 1 (b) found: sḥr X m Y needs the preposition.
- **dwꜣ (not mine):** dwꜣ first occurs in U11 (the "morning" the other reviewer is rekeying to dwꜣw), so the entry is theirs and I did not touch it. U67's dwꜣt "adoration (?)" stays under dwꜣ and is covered by the entry's "dwꜣt, adoration (?)" sense. Once U11 is rekeyed, the "morning" sense must leave the dwꜣ entry. If pass2_a.py does not drop it, the coordinator should.

### Findings refused
- **U42 "She let out a very great cry", U47 "presented (?) them", U55 "kept the humble far from harm (?)", U65 "a companion among the officials", U66 "placed in the midst of the court".** These are literal renderings of the grammar, and the verbs follow Maspero's sense ("émettre", "faire passer devant", "écarter"). Any rebuild would only reword them.
- **U28 and U64 n sḏm·f as a future.** In standard grammar, n sḏm·f is past or general and the future is nn sḏm·f. The house reads D35 N35 as n until the owner rules (QUESTIONS 2026-12-12), and pass 1 left it. I leave it too and only flag it.
- **U46 sšš / sššt as "sistra … rattles (?)".** The join and the classifier reading are as pass 1 (b) upheld. Only the glossary entry's gender and Maspero citation were fixed.
- **U37 D53 as `phon` bꜣḥ.** The house uses it 20 times (Ani and Sinuhe), so it is left.
- **iꜣwt "pḥ iꜣwt 'reach old age'" in the entry.** This is a common phrase, not tied to one line, so it is left.

### For the coordinator
1. **The U25/U26 move** changes unit 25 (now 4 words) and unit 26 (now 5 words, ln 10). If pass2_a.py was written against the old U25, it must be adjusted.
2. **`__doubts__`** is untouched. All the doubts in my scope are decided above; delete the block after both scripts have run.
3. **dwꜣ:** drop the "morning" sense once U11 is rekeyed to dwꜣw (it is the other reviewer's key).
4. **Stale sources:** words-2.spec, units_text_2.py and gloss.py are now behind units.json and gloss.json (šrr → šri, the U25/U26 move). Do not rebuild from them.
