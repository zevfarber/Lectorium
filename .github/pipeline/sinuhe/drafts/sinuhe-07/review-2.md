## Pass 2: the whole part (units 0–32, packet w0–w213, Maspero p. 24 l. 1 – p. 25 l. 9), the top-level fields and gloss.json

Pass 2 checked the part afresh. It did not simply re-confirm pass 1.
- **Every word** was checked against the packet: its signs, roles and tr, Maspero's transliteration, his French, the footnotes and the UNSURE notes.
- **Every grammatical label** in the notes and morph glosses was checked against its form.
- **`l`** was checked word by word, and **`i`** against `l`.
- **`say`** was checked by the classroom rule and against the published forms.
- **House renderings** were checked against conventions.md and the published sinuhe-01 to -06.
- **Remembered modern wording** was looked for in every `i`, `l`, note and gloss. Pass 1 rebuilt the ending's stock lines in `i`, but some of the same wording was still in `l`, the notes, the glosses or `about`.
- **gloss.json** was checked entry by entry:
  - every new entry, every Ani widening (AW) and every broadening, against all its uses in units.json, the grammar and Maspero's French;
  - each of the glosser's 20 doubts, which are ruled on below.

### Edits

**units.json** is edited by `scripts/pass2_units.py`, in place:
- each replacement asserts its old text;
- no glyph is touched: sign, role, tr, restored and approx are asserted unchanged for all 738 signs;
- the top-level keys are asserted unchanged;
- every note is asserted to be ≤ 1600 characters;
- the path comes from `UNITS_JSON`.

The script ran first on a scratch copy, then once on the real file. The two results are byte-identical: md5 280a59dc… (before: 318fe9c9…).

**gloss.json** is edited through `scripts/gloss.py` itself. The script was then rerun from D, so gloss.json is still a generated file. gloss.json md5 is now 3b96bf3f…. The run reports:
- 30 new entries, of which 9 are Ani widenings;
- 24 broadenings (27 before; 3 dropped, see below);
- 20 doubts, left in place for the coordinator.

**selfcheck.py** on the real files:
- signs: 738 in the units, the packet and the established file alike;
- 33 units and 212 words;
- self-check errors: none;
- validator: 0 errors and 0 warnings;
- multi-sense lemmas without a morph gloss: none;
- lemmas not in known-lemmas.json: 30, unchanged.

### Major (remembered wording)

- **U3 · l, i, n, morph gloss; gloss entry sqbbwy.**
  - Wrong: the note said "perhaps a bathroom" and the gloss said "cool room, bathroom". "Bathroom" is the stock modern rendering of this word, and "a cool room in it" leans on the same line.
  - Done, rebuilt from the causative (s + qbb "be cool") and Maspero's "pavillon où prendre le frais":
    - `l` is now "a-cooling-room";
    - `i` is now "a room for taking the cool in it, and images (?) of heaven,";
    - the note is now "a place for cooling oneself, a room or pavilion for taking the cool";
    - the gloss is now "a room for taking the cool, a cooling-room";
    - the entry now begins "a room or pavilion for taking the cool, a cooling-room".
- **U6 · l, i.**
  - Wrong: "every servant (?) at his task" is the stock line. `l` "his-duty" also hid the infinitive irt·f.
  - Done: `l` is now "at · his-doing"; `i` is now "…, every servant (?) at what he had to do." This follows the gloss of irt, "what one has to do".
- **U5, U10 · l, n, morph glosses of tpt; broadening tpy.**
  - Wrong: pass 1 took the stock "anointed with finest oil" out of `i`, but "finest oil" stayed in both `l` lines, in both notes, in both glosses and in the broadening.
  - Done: it is now "best-oil" in `l` and "the best oil" in the notes and glosses. The broadening now reads "tpt, the best oil, oil of the first quality".
- **U30 · n, morph gloss; gloss entry šwꜣ.**
  - Wrong: pass 1 rebuilt `i`, but the stock "There is no humble man for whom the like was done" was still in the note ("'a humble man for whom … was done'"), in the gloss ("a poor man, a humble man") and in the entry.
  - Done: they now say "a poor man for whom … was done", "a poor man, a wretch" (Maspero "pauvre, misérable") and "poor man, wretch".
- **about.**
  - Wrong: "dressed in fine linen and anointed" is the stock line that pass 1 rebuilt in U10.
  - Done: it now reads "clothed (?) in fine linen and anointed".

Count: 5.

### Minor

- **U2, U3, U4, U12, U26 · lemma and gloss of im·f / im·s (5 words); broadening im.**
  - Wrong: every published part (sinuhe-03, -04, -06) keys im·f to **m**, whose entry already says "written im before a suffix". This part keyed them to **im**, the adverb "there", and so needed a broadening of im that repeats m's entry.
  - Done:
    - the five words are rekeyed to m, with the published gloss form "in (preposition; written im before a suffix, im·f 'in it')" and "with (…, im·s 'with it')";
    - the im broadening is dropped;
    - U24's adverb im "there" keeps the im key.
- **U24 · l, i, n, morph gloss of rwd; broadening rwḏ.**
  - Wrong: rwḏ is intransitive, "be firm". The transitive "make firm" is srwḏ, which this part itself has at U15. So r rwd cannot be "to make (it) firm". The broadening "r rwḏ 'to make firm' (?), after a verb of giving" was also tied to this one line.
  - Done:
    - `l` is now "to · be-firm (?)";
    - `i` is now "which I gave (?) for firmness (?); as for the house (?), …";
    - the note says "r rwd 'for being firm', for firmness (?): r with the infinitive of rwḏ, which is intransitive (the transitive 'make firm' is srwḏ, p. 24 l. 11)";
    - the gloss is now "to be firm (verb; here the infinitive after r, …)";
    - the broadening is dropped: the known entry, "to be firm", covers this use.
- **U16 · glosses of sp (×2).** "sp 3 'three times'" and "sp 4 'four times'" gave the numbers as figures. They are now "sp ḫmt" and "sp fdw", because numbers are said as words.
- **U4 · gloss of sḏꜣwt.** The gloss still began with "treasures", which pass 1 took out of `l` and `i` as stock, and which the entry does not have. It is now "sealed goods, valuables …".
- **Broadening m: dropped.** It added "of, with (of the material: m inr 'of stone', m nbw 'with gold')". The known entry already has "with" and "of (of the material: m nbw 'of gold')".

Count: 5.

### Style

- **U7 · i.** "I made the years pass from my limbs:" is now "I caused the years to pass from my limbs:". This matches `l` "caused-I" and the rdi gloss "to cause", and it moves the line further from a remembered "were made to pass".
- **U15 · l.** The passive of srwḏ carries (?) in the note, the gloss and `i`, but not in `l`. `l` is now "was-made-firm (?)", as pass 1 did for U10 and U28.
- **Entry ꜥntyw (AW).** The widening began "masculine; written …", which reads as a sense. It is now "noun m.; written with the buzzard (tyw), with the jar as classifier (…)".
- **Broadening twt.** "(the noun 'likeness' of a figure; …" is now "(noun m.; a likeness made of a person; …".

Count: 4.

**Total: major 5, minor 5, style 4.**

### U24 dd·i: the coordinator's question

The coordinator asked whether "which are given (?)" should lead. **It should not; the relative form "which I gave (?)" stays first.**
- **The signs favour the relative form.** Everywhere else in this part, a seated man after a verb is the suffix ·i: prt·i, rdi·kwi, rdi·i, di·n·i, ḏꜣꜥ·kwi, sd·kwi. A seated man as the classifier of a participle of rdi has no parallel in these parts. The rule "read as printed" therefore favours the suffix.
- **The sense favours the passive.** The passive participle fits better, because Sinuhe gives nothing elsewhere in the passage. That is a reason to name it, and it stays named with (?). It is not enough to override the signs.
- **The note now gives this reason in one sentence.** Both readings keep (?), and the whole unit is (?).

### The glosser's 20 doubts: rulings

- **ꜥḫm: accepted.** It stays under Ani's key, read as printed with ẖ, and "images of heaven" keeps its (?).
- **sḏꜣwt: accepted.** ḫtmt is named as the alternative.
- **pr-ḥḏ: accepted.** The dual question is left open, with (?).
- **sšr vs Maspero's shasou: sšr kept, with (?).**
  - V33, the tied linen bag, is the sign of sšr "linen", and the stroke, roll and plural strokes suit a noun.
  - Maspero's shasou "qualités" has no sign of its own in the group. His "étoffes des qualités employées pour le roi" amounts to "royal cloth" in any case.
  - `l` and `i` keep "linen (?)", and the entry names his reading.
- **ibꜣ: the key ibꜣ is kept.**
  - The signs give the heart-jar ib and then the vulture ꜣ, in that order.
  - Maspero's iâbou (= iꜣbw) would need the ꜣ before the b, which the type does not show. Keying the word iꜣb would mean coining a transliteration the signs do not give.
  - The entry already says that the reading and sense rest on him.
- **ḏꜣꜥ: accepted.** The (?) stays, with the sinuhe-05 precedent.
- **šnw "hair" as a second word beside Ani's "circuit": accepted.**
- **sd "be clothed" as a second word beside Ani's "break": accepted**, with (?).
- **šꜥ / šꜥy: one key, šꜥy.**
  - Ani's key for "sand" is šꜥy. The rule is to reuse Ani's spelling where the word is the same.
  - U12's šꜥ is the same word, with the y not written. The widening says so: "also written šꜥ, the y not written, and with the pool of water for š".
  - nmiw-šꜥ is a separate published compound key, not a key for the simple word, so it keeps its own spelling.
  - No second key šꜥ is wanted.
- **šꜣbw "food" as a second word beside Ani's demon name: accepted.**
- **ḥrt "necropolis" as a second word (?) beside Ani's "sky": accepted.** "May be the same word" is rightly left open.
- **brwt, ṯtḥw, nꜥꜥ, sḫꜥw: accepted.** Each keeps its (?). For sḫꜥw, the derivation from ḫꜥ is marked (?) in both the entry and the gloss.
- **ḫnt-š: accepted.**
  - It accounts for every sign, N37 included.
  - It gives Maspero's "terrain boisé", and it is kept apart from sinuhe-06's ḫnt.
  - The reading and the sense keep (?).
- **sḏꜣwty, plural "sealers": accepted.** The broadening keeps its (?).
- **sḫkr written without k: accepted.**
  - The packet's high-zoom re-read finds no k: F32 stands directly on D21, and the arm is the forked ꜥ-forearm.
  - The T8 spindle and the arm are the classifiers of sinuhe-04's sẖkr, and Maspero reads sâkhakarou.
  - So the word is sḫkr with its k left out. The reading sẖr follows the print, and the broadening "also written sẖr, without k (?)" is right.
- **ꜣb "stop" as a second word beside "rush at": accepted.** Whether they are one verb is left open.
- **r "for, to fetch" (?): accepted.**

### Other glossary checks (no change)

- **New entries accepted:** sqbbwy (apart from the edit above), ꜥꜥb, sbwt, ḥnkyt, mrḥt, srwḏ, mꜣwt, ẖrty-nṯr ("stonemason, quarryman" from Maspero's "carriers, maçons"), kꜣwty, šnḏyt (key with ḏ, the units' reading šndyt with d, as the entry says), and the AW widenings of wrḥ and ꜣḥt.
- **Broadenings accepted:** ḥr, n, m-ḫt, r, pr, tpy (apart from the edit above), ꜥt, nb, gs, ḫt, š, qd, ꜣb, mr, šsp, sḏꜣwty, ḏꜣi, ẖrt, twt, in, iwi, ḥꜣt, sš, sḫkr.
  - ḥr's "from, off (swꜣ ḥr)" stands beside the known "past, by". It is kept because U7 needs "from, off".

### Checked and left as they are

- **Pass 1's changes.** All upheld, among them:
  - U15 V25 phon wḏ;
  - U23 ḥr "at";
  - U24 "as for the house";
  - U26 ḫnt-š;
  - the eleven rebuilt `i` lines.
- **Wording close to remembered lines but forced by the grammar:**
  - U0 "Then I went out from within the inner chamber" (the narrative infinitive with rf);
  - U2 "I was lodged … with costly things in it" (špssw is the house rendering of sinuhe-04);
  - U6 "officials whom he loves (?) in every room" (the relative form; the only literal rendering);
  - U8, U11, U18, U19, U27, U29;
  - U31 "until the coming of the day to moor";
  - U32.
- **say.** All 212 were checked by the rule and against the published forms (dieni, iuf, iretef, satju-type spellings). None was changed.
- **Glyph roles and tr.** Checked on every word. sp ḫmt and sp fdw have the strokes as role num with the number word as tr, and no num/numNote, exactly as sinuhe-06's fdw. The 18 restored marks match the footnotes.

### For the coordinator

1. **U24.** The relative form "which I gave (?)" stays first, for the reasons given above. Overrule this only if sense is to outweigh the reading of the seated man.
2. **The "__doubts__" block** in gloss.json is still generated by gloss.py (20 doubts, all ruled above). Delete it when convenient, as was done for sinuhe-06.
3. **words.spec / units_text.py** are still stale. units.json is the source.
