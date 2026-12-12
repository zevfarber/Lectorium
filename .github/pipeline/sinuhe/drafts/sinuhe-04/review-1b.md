## Pass 1 (b): units 47–89

Reviewer pass 1 (b) covers units 47–89 of units.json: packet words w260–w566, Maspero p. 14 l. 1 – p. 16 l. 2. That is 43 units, about 300 words and 1028 signs. A second reviewer covers units 0–46.

What was checked, for every word:
- the signs, roles and tr against the reading, the packet, Maspero's transliteration and his French;
- every grammatical label in the notes against the form;
- `l` against the Egyptian, and `i` against `l`;
- names and house renderings against conventions.md and the published sinuhe-01, -02 and -03.

The edits are made by script, in place: `scripts/pass1_review_b.py`.
- Every replacement asserts its old text, and every edit asserts that its unit is in 47–89.
- The script asserts that the sign codes and their order are unchanged.
- It reads the path from env `UNITS` and defaults to the real units.json.
- It touches only units 47–89, so it can run before or after the other reviewer's script.

The script was tested once, on a scratch copy. Units 49–52, 54, 59, 66, 68, 69, 71, 73–77 and 79–89 changed, and no unit outside 47–89. A copy of selfcheck.py pointed at that copy reports:
- 1971 signs, the same in the units, the packet and the established file;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

The script has not been run on the real units.json.

NB: `build.py`, `words-2.spec` and `units_text_2.py` no longer match units.json. Do not rebuild from them.

### Major

**U49, U51, U71, U80–82, U88–89 · i (remembered or drifting wording).** Each of these `i` lines read like a remembered modern rendering, or added sense the Egyptian does not have. Each has been rebuilt from the grammar and `l`.
- **U49 (w275–286).**
  - Was: "O god, whichever you are, who ordained my flight: show me your grace, and set me in the Residence."
  - Now: "O god, whatever god ordained my flight: work your grace for me, and may you put me in the Residence."
  - Why: ir n·i is "make for me", and di·k is a sḏm·f of wish.
- **U51 (w293–301), one of the drafter's flagged passages.**
  - Was: "What a great thing it would be, …"
  - Now: "How great a thing is the cleansing (?) of my body in the land in which I was born!"
  - Why: the note reads ptr wrt as an exclamation, and nothing in the Egyptian grounds "would be".
- **U71.**
  - Was: "with gifts from the king's own hand". The drafter's own note called this free.
  - Now: "with gifts from the king". ḫr nswt means "from (beside) the king", Maspero 'de par le roi'.
  - The note's sentence on the free rendering was removed.
- **U80–82 (w502–518), flagged by the drafter.** The pattern "…, that one should …" / "that your words should be …" was the remembered shape. The new lines follow the sḏm·tw·f clauses of result:
  - U80: "What is it that you have done, for action to be taken against you?"
  - U81: "You did not curse, for your speech to be repelled;" (`l` has mdt·k as "your-speech")
  - U82: "…, for an utterance of yours to be opposed (?)." (ṯꜣst is 'utterance' in `l`)
- **U88–89 (w551–566), flagged by the drafter.**
  - Was: "Make your way to Egypt, so that you may see the Residence in which you grew up, | kiss the ground … and join the companions."
  - What was wrong: "make your way" is not ir n·k iwt. "Grew up" is not ḫpr. The imperatives "kiss … join" turned the sḏm·f forms of purpose (sn·k, ẖnm·k) into commands.
  - Now:
    - U88: "Make your coming to Egypt, that you may see the Residence in which you came into being,"
    - U89: "may kiss the ground at the Great Double Gate, and may join with the companions."
  - The U88 note now says that ḫpr "come into being" is said of the place where he was born and grew up.

Count: 5 (U49; U51; U71; U80–82; U88–89).

### Minor

- **U50 (w285 smwn·k) · n.** I accepted the misprint correction: the chick stands for the owl. s-w-wn gives no word, and Maspero also reads samounou with m. The note did not say that the particle reading is grammatically irregular. smwn is an enclitic: it follows the first word of its clause and takes no suffix, yet here it stands at the head of the clause with ·k. The note now says this, and adds that Maspero's verb would make the line one more wish ("may you favour me by letting me see …"). The drafter's reading and its (?) are kept.
- **U52 (w302 mi) · n, l, i.**
  - The forearm is part of the usual writing of the imperative mi (m, ꜥ, i, legs). It is not an unexplained sign, so the note says so and its "(?)" is dropped. The house rule for spelling-only signs still applies: phon, tr ꜥ, not in the reading.
  - m-sꜣ pw "after this" is marked (?) in the note and in the gloss. `l` and `i` now carry the (?) too.
- **U66 (w390 n) · morph gloss, n.**
  - The gloss of sb·sn said "they will conduct", but `l` and `i` give a wish. The gloss is now "a sḏm·f of wish, 'may they conduct' (?)".
  - The misprint correction (the lone n is not read) is accepted. The note now gives the other reading and why it fails: as the n of a sḏm·n·f set out of place, it would say that he has already been conducted to the burial-ground, which does not suit a man still praying to come home. So the sense allows only one reading, and rule 5b holds.
- **U68, U69 · l, i.** The note marks two readings as doubtful: msw·s as a direct genitive after nfrt, and the sense of sb·s nḥḥ ḥr·i. `l` and `i` now carry (?) on "of her children" and "over me".
- **U71, U87 · morph gloss, n (one lemma per meaning).** The key ꜣwt meant "gifts" in U71 and "abundance" in U87. "Gifts" is the compound ꜣwt-ꜥ, not ꜣwt.
  - U71's gloss is now "fullness, abundance (noun f.; ꜣwt-ꜥ 'fullness of the arm', gifts; …)". This follows Maspero's 'plénitude de main' and his âouît 'plénitude, abondance'.
  - The note now gives "literally 'the fullness of the arm'" and points to the U87 use.
- **U79 · i (house rendering).** ḫꜣst "Land … to land" is now "Foreign land has given you over to foreign land (?)", as sinuhe-03 pass 1 ruled for ḫꜣst.
- **U83 · i.** sḫr pn is put in front and taken up by ·f in int·f, so `i` is now "As for this plan, it carried off your heart". In "no heart had started up", the pluperfect is not in n sḏm·f, so it is now "no heart started up against you (?)".
- **U85 (w536–537 tp·s m) · words, l, n.** The drafter kept tp·s m as one word with three lemmas only because build.py cannot join and split in one step. The print does not stack s or m with the head, so the q "0:1-2-3" cuts cleanly into two words:
  - tp·s (D1 Z1 S29, q 0:1-2, say `tepes`)
  - m (G17, say `em`, with the drafter's gloss "the m of predication")

  `l` is now "of-her-head · is-as", and the note says how the packet's groups are divided.
- **U86 · l, i (house rendering).** ꜥ-ẖnwty was "the inner apartments". The note cites the first part, where sinuhe-01 u17 has "the inner chamber", and `l` and `i` now use that.
- **U54, U59, U87, U74, U76, U77, U84 · morph glosses.** The known entries of three lemmas have more than one sense:
  - ꜥnḫ: "to live (verb); life (noun)"
  - wḏ: "to command (verb); decree (noun)"
  - rwḏ: "firm, strong; prosper, flourish"

  The occurrences that had no morph gloss now have one: ꜥnḫ "to live" (×3), wḏ "decree" (×3), and rwḏ "to be strong, firm" (as rwḏ is rendered in sinuhe-03).

Count: 10.

### Style

- **U73 · l, i.**
  - `l` now shows the unwritten m: "who-are · (in) · his-palace". The note already says it is not written.
  - `i` "who are in his palace were letting" mixed tenses. It is now "who were in his palace were letting".
- **U75 · n.** The note now says why rule 5b is not applied to the Amenemhat cartouche (see below).

Count: 2.

**Total: major 5, minor 10, style 2.**

### Drafter's points considered and left as they are

- **w463 imn-m-ḥꜣt in the decree heading.** Kept as Amenemhat (?).
  - The signs read imn-m-ḥꜣt without doubt: reed, mn, n, m, the lion's forepart, t. They are coded as in sinuhe-01 u5, and Maspero reads Amânamhaît too.
  - The other names (Ankhmesut, Kheperkare) are Senwosret I's. But a son-of-Ra name in the wrong king's name is not a dropped or doubled sign that the sense allows only one way to read. Correcting it would mean replacing the whole name, so rule 5b does not apply.
  - `l`, `i` and the note mark it (?), and the note now says why rule 5b is not used.
- **w299+w300 ms·kwi.** Accepted. F31 S29 A17 + V31 G43 A1 is the stative 1st sg. of msi, "I was born", with im·f taking up tꜣ. Read as "ms·k wi", the group gives no sense after m tꜣ … im·f.
- **w303+w304 m-sꜣ, w418+w419 wn·in.** Accepted. Both are standard compounds and are coded correctly (E34 wn + N35 comp, then M17 N35 for in).
- **Stacked two-word groups kept whole** (ir n·i, di n·i, n wḏꜣ, ḏd n, mitt n, ib r·k, ir n·k). Kept. Their q stacks the signs, so they cannot be cut, and the Ani precedent allows a reading with a space.
- **w285 smwn·k as the particle.** Kept, with the note expanded (see Minor).
- **w260 stꜣ "drags himself along (?)".** Kept with its (?). F18 carries the word, with S29 and X1 as complements; this is consistent, given that the sign is approximate.
- **w295 dꜥbt "cleansing (?)", ptr wrt as an exclamation.** Kept: no r "than" is written, so there is no comparison. Only `i` was changed (Major).
- **w296 ḫꜣt·i with lemma ẖꜣt.** Kept. The reading follows the print (M12 ḫꜣ), as the half-1 rule does for mꜣẖ and sẖkr.
- **w312–323 irt·f mi ḫt … sfn·n·f … dqr·n·f.** Kept. The relative sḏm·n·f forms with the god as subject are a coherent reading, and every doubt is marked. Maspero's n. 1 (the doubtful groups) is cited.
- **w331–332 ntf ḥtp.** Kept. Both analyses are given and marked.
- **w341 ḥw·n·f tꜣ "set foot (?)".** Kept. It is the relative form, the doubt is marked, and the referents are discussed.
- **w357 nḏ·i with W24 unread, w380 nnw with V1 as an unread classifier.** Kept. Both follow the house rule for spelling-only or unidentifiable signs, and both are marked (?).
- **w376–378 n sḫꜣ, w386–388 tkn wi n wḏꜣ.** Kept with their (?). tkn is not a quality verb, so the adjectival-sentence label is a stretch. But Maspero's transitive reading leaves wi with no subject, and the note gives both.
- **w370 ntt·f anticipating iꜣw.** Kept. A suffix after ntt is unusual, and the note marks it (?).
- **w397–404 msw·s and sb·s nḥḥ ḥr·i.** Kept. The (?) was carried into `l` and `i` (Minor).
- **w407 ḏd n as a passive with n "to".** Agreed. ḏd·n ḥm would make the king the speaker, when he is the one told.
- **w418–421 wn·in ḥm·f hꜣb·f (sḏm·f, not ḥr + infinitive).** Kept, marked (?) in the note.
- **w491–501 ḫꜣst di·n tw ḫꜣst n ḫꜣst.** Kept, with the first ḫꜣst put in front, marked (?). Only `i` got the house rendering.
- **w517–525 ṯꜣst n·k, int·f, n tf ib r·k.** Kept, with their (?). `i` of U82 and U83 changed (Major / Minor).
- **w535–537 dpw.** The key dpw differs from the reading dp. It was chosen to keep the word apart from Ani's dp (the place Dep), and it follows Maspero's dapou. Kept. The house could instead file it as "a second word" under dp. That is the glosser's choice, and every occurrence carries a gloss.
- **w544 wꜣḥ·k "set aside (?)".** Kept, with both senses in the gloss.
- **gꜣw "lack" (U47).** Kept under the key gꜣw, as instructed; the other reviewer rekeys half 1's bull. The note's mention of "'bull' on p. 12" is about spelling only and stays true.
- **Homographs under one key with morph glosses** (ḥr "Horus", ḫr "from beside", sꜣw "widen", ḥnwt "mistress", nḏ "ask after", sn "kiss"). Kept. This is the Ani practice ("a second word of the same spelling"), and every occurrence carries a gloss for the glosser.
- **Honorific transposition** (ḫpr-kꜣ-rꜥ, msw nswt, wḏ nswt, nswt ḫr). Checked; `l` gives the spoken order.
- **King's titles.** Checked against sinuhe-01: nswt-bity (M23 X1 L2 X1), mꜣꜥ-ḫrw, ḥm·f, sꜣ-nht, smrw, rwty wrty "the Great Double Gate" and ẖnw "the Residence" all match. U70's mꜣꜥ-ḫrw has U1 as a complement of Aa11. The print differs from sinuhe-01, which has D36 and no Aa11, so the roles differ rightly.
- **`say`.** Checked against the classroom rule for every word in the range. No figures appear, and no changes were needed (Horus, Ra and Sinuhe take their settled names; niwwt is `niwut`, after the house's `niut`).

## Lemmas and glosses changed (for the glosser and pass 2)

No lemma key was changed. New or changed morph glosses:
- ꜣwt (U71): "fullness, abundance; ꜣwt-ꜥ 'fullness of the arm', gifts". The glossary entry for ꜣwt should be one meaning, "fullness, abundance", with ꜣwt-ꜥ "gifts" as a phrase.
- sbi (U66): "a sḏm·f of wish".
- ꜥnḫ (U54, U59, U87): "to live".
- wḏ (U74, U76, U77): "decree (noun m.)".
- rwḏ (U84): "to be strong, firm".
- m (U85): now its own word, with the drafter's gloss unchanged.
