## Pass 1 (b): units 35–64

Reviewer pass 1b covers units 35–64 of units.json: packet words w250–w507, Maspero p. 18 l. 2 – p. 20 l. 3 (Sinuhe's letter and the return of the narrative). Units 0–34 are the other reviewer's, and nothing in them was touched.

Every word was checked against the packet: its signs, Maspero's transliteration and French, the readers' UNSURE notes and third-pp1820.json. Renderings were checked against conventions.md, the Ani conventions and the published sinuhe-01–04. No modern translation was opened.

All edits are made by script, in place: `scripts/pass1_review_b.py`.
- Each replacement asserts its old text.
- The script asserts that the whole sign sequence (codes and order) is unchanged.
- It asserts that units 0–34 and the part's head fields (titleEn, part, about) are byte-for-byte as loaded, so it can run before or after the other reviewer's script.
- The path comes from the env var `UNITS_JSON` and defaults to the real units.json.

The script was run once on a scratch copy (then deleted), then once on the real units.json. `selfcheck.py` on the real file reports:
- 1710 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

NB: after this script, `words-2.spec` and `units_text_2.py` are behind units.json. Do not rebuild units.json from them.

### Major

- **unit 36 · l, i, n, morph gloss (grammar).**
  - Wrong: wnn was labelled "the sḏm·f opening a clause of circumstance, 'while … was'", and `i` gave siꜣ·f an object that is not written: "perceives (it)". wnn is the form of wn that makes a noun clause (or a future); a clause of circumstance wants iw or wn.
  - Done: the wnn clause is the object of siꜣ·f. `l` "… perceives-he · as · the-Majesty · of · the-palace / that-is · the-servant · here · afraid · to-say · it"; `i` "… perceives, as the Majesty of the palace, / that the servant here is afraid to say it." The note and the gloss of wnn now say so.
- **unit 38 · i (remembered wording, and `i` against `l`).** "himself gives understanding to the one who works for him" left `l`'s progressive "is · making-wise" for remembered wording. Now "… is himself making wise the one who works for him."
- **unit 44 · l, i, n, morph gloss (remembered wording).** "it was not planned" echoed remembered wording. ḫmt is "think, intend" (known lemma; Maspero 'penser', 'sans y penser'). Now `l` "was-thought-of-it", `i` "Now this flight that the servant here made: it was not thought of; it was not in my heart." The gloss and note follow.
- **unit 45 · l, i, n (remembered wording; `i` against the grammar).**
  - Wrong: "I did not devise (?) it; I do not know what parted me (?) from my place" is remembered wording. Also, "what parted me" makes ·i an object, but the note itself reads rwd·i as a sḏm·f with ·i as subject ("that I parted from").
  - Done: `l` "not · contrived-I (?) · it · not · knew-I · went-away-I (?) · from · my-place"; `i` "I did not contrive (?) it; I did not know that I was going away (?) from my place." The note now:
    - calls n rḫ·i the n sḏm·f of the past (sinuhe-02 rendered the same n rḫ·i as a present; here the passage tells of the flight as past);
    - says ·i is the subject of rwd: he did not know he was leaving, as in a dream (the next unit);
    - says why it is not rwḏ "be firm" (sinuhe-04; known lemma "sometimes spelled rwd"): the walking legs and r "from" point to motion.
- **unit 46 · i (remembered wording).** "It was like a dream." also dropped sšm. Now "It was after the fashion of a dream."
- **unit 50 · i (remembered wording; `i` against `l`).** "Only my limbs were trembling (?)" is remembered wording; `l` has "except-that". Now "Except that my limbs quivered (?), my feet were running, / my heart was leading me,".
- **unit 51 · l, i, n, morph gloss (remembered wording).** "the god who had ordained this flight was drawing me on" is remembered wording. stꜣ is Maspero's "tirer à la cordelle", hauling on a rope (house gloss in sinuhe-04: "drag, draw, haul"). Now `l` "dragging-me", `i` "the god who ordained this flight was dragging me along." (Also a minor fix to the note's quotation of sinuhe-04; see Minor.)
- **unit 52 · i (wrong word).** "Nor was I proud of heart (?)": the word is sꜣ "back" (`l` "high · of-back"), not "heart". Now "Nor was I high of back (?)." (gr is carried by "Nor"; the note keeps Maspero's 'orgueilleux').
- **units 55, 56 · l, i, n, morph glosses (remembered wording).**
  - "Whether I am in the Residence or in this place, it is you who cover this horizon" is remembered wording.
  - Rebuilt from mk + dependent pronoun + adverbial: `i` U55 "Look, I may be in the Residence; look, I may be in this place (?):". The two mk glosses and the note now say "two cases set side by side".
  - U56: ḥbs is "clothe" first (the cloth classifier; Maspero 'étoffe, vêtement, voile'). `l` "who-clothe", `i` "it is you, indeed, who clothe this horizon." (is is now in `i`.) The gloss and note follow.
- **units 57, 58 · l, i, n, morph glosses (remembered wording).** "is drunk when you wish it" and "is breathed when you say so" are remembered wording. The sḏm·f in a clause of circumstance is now rendered as a condition: `l` "if-you-desire" and "if-you-say"; `i` "the water in the river is drunk if you desire it." and "The air in the sky is breathed if you say so." U57 also says "The sun-disk" (itn, as `l`).
- **unit 61 · i (remembered wording).** "One lives on the breath that you give" is remembered wording, and `l` has "of · what-you-give" (genitive n + relative form). Now "One lives on the breath of your giving."
- **unit 63 · i (remembered wording).** "I was allowed to spend a day in Iaa handing over my property to my children" is remembered wording. Rebuilt from rdi·tw "it was given": "Leave was given me to spend a day in Iaa, handing over my things to my children." ("things" as the lemma ḫt and `l`.)

Count: 13 (counting U55–56 and U57–58 as one each).

### Minor

- **unit 38 · n, morph gloss (w288, ḏd·f → ḏs·f).** The reading ḏs·f is kept: no speech follows, Maspero reads zasou-f 'lui-même', and the sentence allows no other. But in this type the bolt (a bar with a double knot, as in sšsꜣ in the same unit) and the hand D46 (a dark knobbed bar) are close, and the readers coded the sign D46 approx without an UNSURE note. So the sign may be the bolt itself, misread, rather than a misprint. The note now:
  - opens with the print's reading, as README 5b asks ("The print has ḏd·f at the end, a misprint for ḏs·f, corrected here.");
  - gives both possibilities: a misprint for the bolt, or the bolt itself misread.

  The code D46 is kept with tr d, because the signs are not changed. The gloss says "its s here printed like the hand d, a misprint or a misread bolt". See the coordinator points.
- **units 59, 60 (w460–461) · glyphs, q, morph, n: the walking legs moved from tn to iwt.**
  - Done as the drafter asked. D54 is now the first glyph of iwt (det), and the sign sequence is unchanged across the unit boundary:
    - tn is X1 N35, q "0:1", lemma tn with no gloss (as every other tn);
    - iwt is D54 G43 X1, q "0-1-2", with gloss "written with the walking legs, w and t, its reed not written; the legs printed first (?)".
  - Both notes now say this, and cite the packet's UNSURE and Maspero's Glossaire s.v. éiouît.
- **unit 41 · glyph role, morph gloss, n (wḏ).** The G43 after V25 is the complement of wḏ's w. It is not "written, not read" (the drafter's house point). Its role was phon, now comp, and the gloss and note no longer say the w is unread. (Published sinuhe-04 u74 codes the same w phon. That is harmless, but by the Signs rule it is comp.)
- **unit 41 · i, n.**
  - "command that there be brought (?)" dropped the ·f the note discusses. Now "Now may Your Majesty command that he be brought (?): Meki from Qedem, Khenti-aiaush from Khent-kashu, Menus from the two lands of the Fenkhu."
  - The note now says that the y of ḫnty "he of Khent-" is not written, and that the reading supplies it from the land's name (?).
- **unit 42 · i, morph gloss of pw, n, say.**
  - `i` "every one (?) of whom came to be what he is" paraphrased ḫpr. Now "They are rulers, witnesses (?), each one (?) of whom came into being through the love of your ka."
  - The pw gloss ('A pw B', 'B is A') contradicted `i`, which reads ḥqꜣw pw as a sentence on its own. The gloss is now "pw as the subject …: 'A pw', 'they are A'". The note gives the A pw B reading as the same thought.
  - say mtrw `metru` → `meteru`, by the classroom rule (sinuhe-04 mtrw·i `meterui`).
- **unit 35 · i, glyph role.**
  - "This is the prayer of" added an article that the Egyptian and `l` ("a-prayer") do not have. Now "This is a prayer of …".
  - imnt: R14 carries only imn (tr imn), so the X1 after it is phon t, not comp. This is as in sinuhe-01 imntt / imnty.
- **unit 56 · glyph tr.** ꜣḫt: N27 tr ꜣḫ → ꜣḫt, as in sinuhe-01 and -02, with the X1 as its complement.
- **unit 62 · glyph role, n.**
  - wꜣst: wꜣs has no t, so the X1 is phon t, not comp.
  - The note now adds that mr may also be a wish ("may Ra, Horus and Hathor love …"), since the letter closes with a blessing. The statement in `l` / `i` is kept.
- **unit 39 · i, n.**
  - `i` "under his guidance" did not match `l` "his-counsel" (sḫr). It is now "… and it is given to me under his counsel there (?)" (di·tw "one gives").
  - The note said the unread arm in nḏ is "as the arm in Qedem". But Qedem's arm keeps tr ꜥ (house rule), while here it is a det with no value. The note now says only that it is printed and not read (?).
- **unit 47 · i.**
  - "as when" is not in the Egyptian: mi + sḏm·f is "as … sees".
  - "the marshes" should be singular, because ḫꜣt is singular (`l` "the-marsh").

  Now "as a man of the Delta sees himself in Elephantine, / a man of the marsh in the Southern Land (?)."
- **unit 53 · i, morph gloss.** "his land": no suffix is written, and `l` and the note have "the land". Now "A man who knows the land is afraid (?)". The tꜣ gloss "here one's own land (?)" was removed.
- **unit 59 · i, n.**
  - `i` "the dependants" dropped ·i (`l` "my-dependants (?)"). Now "The servant here will hand over my dependants (?), whom the servant here has gained (?) in this place." ("gained" for ir "made" is now marked (?).)
  - The note on ḏꜣtyw adds that the bird's own values (pꜣ, as in the Ani parts, or ḫn) give no word for people that suits the line.
- **unit 51 · n.** The note quoted sinuhe-04 as drafted ("the god, whichever you are, who ordained my flight"). The published text is "O god, whatever god ordained my flight", and the quotation now follows it.

Count: 12.

### Style

- **unit 40 · i.** "Horus who takes possession" → "Horus who seizes" (`l` "who-takes"; Maspero 'prendre, saisir').
- **unit 64 · i.** "all my property" → "all my things", as in U63 and `l`.

Count: 2.

**Total: major 13, minor 12, style 2.**

### Points from the drafter, checked and kept

- **w288 ḏd·f → ḏs·f.** The reading is kept. The note now allows for the bolt itself misread (see Minor).
- **w355 rwd vs Maspero's aoudou.** Kept, with (?). The lion E23 gives rw and no ꜣ, so the drafter's argument is sound. rwd stays a key of its own, beside known rwi "go away" and rwḏ "be firm". The note now says why it is not rwḏ, and `i` was rebuilt (see Major).
- **w257 šd.** Kept, with (?). The third reader saw the lizard I1, and one reader had seen a waterskin-like sign (the third reader's label "F30/A17 … A55/I1 K1 D36"). The note is honest that I1 K1 D36 are taken as Maspero's forms of the waterskin, the dark tapering hand d and the arm. Ani's glossary already has šd "take, take away, rescue", which fits.
  - The I1 glyph carries no approx flag even though its value is not the lizard's. I left the approx flags as copied from the packet; the note says it.
- **w454 ḏꜣtyw.** Kept as Maspero's zaâtiou (?), with (?) in `l` / `i` / note. The bird's own values give nothing better (note extended).
- **w460 walking legs.** Moved to iwt (see Minor).
- **Forearms coded D36 read di / d** (w313 rdit, w414 di·n, w476 dd·k, w490 rdi·tw). Kept as coded: role phon, tr di / d, with the note "printed like ꜥ, read di by sense". This has precedent in sinuhe-01–02 (D36 phon di in rdit, rdi·n·f). The sign codes cannot change in units.json. See the coordinator points.
- **Other least-certain readings** (U39 whole clause; tnw / mtrw; n ꜥꜣ; in·tw·f; names; rswt / idḥy; tꜣ-ḫnty / ḫꜣt; mk … mk; m-sꜣ; gr; snḏ s rḫ tꜣ; htht / sḫs / nftft). All are kept, with (?) as drafted. Only the wording changes listed above were made.
- **Joins and splits** (n + s; qmd·i + s; wpw-ḥr; mk + wi twice; ꜥnḫ·tw). All accepted: each follows the grammar, and mk + wi follows sinuhe-04.

### Findings refused

- **U54 "Ra has put the fear of you throughout the land, and the dread of you in every foreign land."** Left as it is. The wording is close to familiar renderings, but the line is a formula, and "put … the fear of you … the dread of you" is the literal of di·n rꜥ snḏ·k … ḥryt·k. Any English for it will look the same.
- **U48 "I was not afraid; no one ran after me" and U49 (repeated from sinuhe-02 u28).** Kept. U48 is built from sḫs·tw "one ran" and differs from remembered wording. U49 must match the published sinuhe-02.
- **U62 "this august nose of yours".** Kept. It is the literal of fnd·k pw špss.
- **W24 coded comp nw in tnw, ṯnw, ẖnw and mnws.** Strictly the pot is the biliteral, with N35 and G43 its complements. But all the published parts (sinuhe-01–04, ṯnw and ẖnw) code it this way, so it is kept for consistency.
- **iṯ: X1 comp t after V15 (iṯ).** Kept: it is as published in sinuhe-02 and -03.

### For the coordinator

1. **w288.** If anyone can look at Maspero p. 18 l. 5, the sign could be recoded O34 in the established file. Then ḏs·f would need no misprint note. Units.json cannot change a code.
2. **w313, w414, w476, w490.** The established file codes the forearm D36 where sinuhe-02–04 (and this part's own w296) recoded it D37 by sense. This is an upstream (established file / packet) decision. Half 1 may have the same.
3. **Lemmas for the glosser.** These keys now carry a sense beyond their known entry:
   - tnw: Ani "where?", here "number; each";
   - bꜣk: the verb "work";
   - špss: the adjective;
   - ḫmt: "think", with the numeral "three" in the same key;
   - st: written ist.

   The new keys rwd, qmd and ḏꜣtyw are each (?).
