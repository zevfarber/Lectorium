## Pass 1 (b): units 26–67

Reviewer pass 1b covers units 26–67 of units.json: packet words w184–w403, Maspero p. 21 l. 11 – p. 24 l. 1. Units 0–25 and the top-level fields (titleEn, part, about) belong to the other reviewer. The script asserts that they are exactly as loaded, and nothing in them was touched.

Every word was checked against the packet: its signs, Maspero's transliteration and his French, and third-pp21/22/2324.json. For the two doubtful places, the type itself was checked on the scan (source/raw/maspero1908.pdf, PDF p. 91 = p. 23): footnote 6 and the crowns on p. 23 ll. 1–2. Renderings were checked against conventions.md, ../ani/conventions.md and the published sinuhe-01 to -05.

All edits are made by script, in place: `scripts/pass1_review_b.py`.
- Each replacement asserts its old text. The one flag change asserts the sign and the old flag.
- The script asserts that the sign codes and their order are unchanged, and that units 0–25 and the top-level fields are exactly as loaded. It can therefore run before or after pass1_review_a.py.
- The path comes from `UNITS_JSON`, and defaults to the real units.json.

The script was first run on a scratch copy, and selfcheck.py on that copy gave the same result as below. It was then run once on the real file, and the output is byte-identical to the scratch result. `selfcheck.py` on the real file reports:
- 1440 signs in the units, the packet and the established file alike;
- 68 units and 403 words;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

The list of lemmas not in known-lemmas.json is unchanged. This pass adds no lemma.

NB: `words-2.spec` and `units_text_2.py` are now behind units.json. Do not rebuild units.json from them.

### Major

- **unit 61 (w355) sꜣ-mḥy · restored flag on A21, n.**
  - Wrong: both A21 and A1 were flagged as restored. On the scan, Maspero's p. 23 fn 6 reads "ne donne pas le déterminatif [one sign] après le nom propre", and the one sign printed is the seated man with a raised arm. That is the A1 form of this line; it is not the man with the staff.
  - Done: the `restored` flag is removed from A21 and kept on A1. The note now says the footnote prints one sign, so only the seated man is restored, and the man with the staff is in the papyrus.
- **unit 46 · l, i, n, gloss of ·s (sense).**
  - Wrong: m-ꜥ·s "with it (?)" took the feminine singular ·s as "the whole set the children carry". No such noun is written.
  - Done: the last feminine singular person named is the queen (U42 wd·s), so ·s is read as "her (?)":
    - `l` "with-her (?)";
    - `i` "… and their rattles (?) with her (?),";
    - the gloss of ·s is "her (…; here taken as the queen) (?)";
    - the note keeps "it" as the alternative and says why it is weaker.
- **Remembered wording, rebuilt from `l` and the grammar (12 units).** The audience and the children's song are famous passages, and these `i` lines echoed a remembered modern English version. Each was rebuilt to follow `l`:
  - **U35:** "It was not my doing (?); it was the hand of a god." is now "It is not what I did (?); the hand of a god it is, indeed." (is … pw is now rendered).
  - **U36:** "… like the dread that brought about the flight that was ordained (?)" is now "A dread it is, being in my body, like what brought about the flight that was ordained (?)." This follows wnn·s and mi sḫpr.
  - **U38:** "Life is yours (?); what your Majesty does is as he wishes (?)" is now "Yours is life (?); what Your Majesty does is according to his wish (?)." This follows `l` "yours · life" and m mrt·f "according to his wish", and uses the capital of sinuhe-05's "Your Majesty".
  - **U41:**
    - "a creature (?) of the Asiatics" is now "a thing formed (?) of the Asiatics", which follows the gloss of qmꜣ, "a creation, a thing formed". `l` is now "a-thing-formed (?)".
    - "come back" is now "come", because "back" is not in iw.
  - **U44:** "It is not really he, O Sovereign, my lord!" is now "It is not he, in truth, O Sovereign, my lord!". This follows `l` "… in · truth".
  - **U45:** "It is really he." is now "It is he, in truth."
  - **U52:**
    - "The crown of the South (?) goes north, the crown of the North (?) goes south" is now "The White Crown (?) sails north, the Red Crown (?) sails south;".
    - `i` now matches `l`, which already had White/Red Crown.
    - "sails" follows ḫdi / ḫnti with their boat classifiers, and `l` is now "sails-north / sails-south".
  - **U53:** "they are united and joined (?) at the word of your Majesty" is now "they are united (?) and assembled (?) in the mouth of Your Majesty.". This follows `l` "united · assembled · in · the-mouth · of"; "joined" and "at the word of" were not in `l`.
  - **U59:** "Give breath to one who is stifling (?)" is now "Give breath to one who is in lack of breath (?);", which follows `l` and the gloss of itmw.
  - **U62:** "He fled for fear of you;" is now "He made the flight for fear of you;", which follows `l` "made-he · the-flight" and U25's "making your flight".
  - **U63:**
    - "The face of one who sees your face does not grow pale (?)" is now "There is no paleness (?) in the face of one who sees your face;".
    - The note and the gloss read n before a noun, "there is no …", but the draft's `i` had invented a verb.
    - The second line is now "… is not afraid."

Count: 14 (the flag, the referent, 12 units of wording).

### Minor

- **Quotation marks · i (U30, 33, 38, 44, 45, 48, 63, 64, 67).** Half 1 opens the king's speech with a single quote at U24 ("'Look, you have come,"), and the house quotes with single marks (sinuhe-05). The draft never closed the king's speech, left Sinuhe's answer and the children's song unquoted, and used double quotes in U44, U45 and U64–67. Now:
  - the king's speech closes at U30;
  - Sinuhe's answer is quoted from U33 to U38;
  - the children's words are in single quotes in U44, and the king's in U45;
  - the song is quoted from U48 to U63;
  - the king's order is quoted from U64 to U67.
- **U48 · i (`i` against `l`).** "Your arms be turned to good, O king!" added a verb that is not in the Egyptian. It is now "'Your two arms to what is good, O king!", which follows `l` "your-two-arms · to · good" and the dual.
- **U49 · i, n.**
  - Wrong: "set down (?)" contradicted the note, which has the king taking up what the children hold out. A lower-case `i` also followed U48's "!".
  - Done: `i` is now "Put on (?) the ornaments of the Lady of Heaven;", after Maspero's "pose (sur toi), revêts". The note says "set (on yourself), put on".
- **U43 · i (`i` against `l` and the note).** "and the king's children cried out (?) with one voice" invented a verb, while the note reads the adverbial phrase as the predicate. It is now "and the king's children were in a single outcry (?)."
- **U32 · l, i.** "a frightened man" did not match the gloss of snḏw, "a fearful man", and echoed remembered wording. It is now "a fearful man" in both.
- **U27 · i.** "… is no small thing" sat near remembered wording and turned the adjectival sentence round. It is now "Not small is the cleansing (?) of your body.", with the predicate first as in `l`.
- **U67 · i (`i` against `l`).** "to provide his riches (?)" is now "to make ready his wealth (?)", which follows `l` "to · make · his-wealth" and the note.
- **S29 called "the bolt" · n (U36, 39, 41, 53 twice, 55, 58, 65).** The bolt is O34, and these words have S29, the folded cloth. Each one is now "the folded cloth s". U53's restored sign, the one Maspero's fn 2 names ("sans [S29] initiale"), is now "the folded cloth". The real bolts, in sšš, sššt and mꜥs, are untouched. (sinuhe-05 has the same slip in a few notes. It is outside my scope.)
- **U65 · n, glosses of iw and r (grammatical label).** "r + a noun gives the future" mislabels the form, because the future is iw·f r + infinitive. The note and glosses now say that r before a noun after iw·f marks what he is to become, in the same frame as the future.
- **say:**
  - tꜣwy `tawy` is now `tawi`, as in sinuhe-05.
  - ṯꜣyt `tjayt` is now `tjait`, with y → i as in ḥryt `herit`, šnyt `shenit` and mḏyt `medjit`.

Count: 10.

### Checked and left as drafted (the coordinator's points)

- **The menit/sistrum stretch, w282–w290, and the 287+288 join.** Kept.
  - The join sššt·sn with D36 as a classifier that is not read follows Maspero's own quotation (sashashouitou-sounou), and the packet confirms that no owl stands before the arm. The alternative, ꜥ·sn with m unwritten, needs a sign the type does not show.
  - The arm as a classifier of an activity suits Maspero's "jouer du sistre".
  - The (?) flags are in place.
  - The spelling-only treatment (D36 `det`, no tr) differs from mm's arms, which keep tr ꜥ. This is defensible: here the arm is read as a classifier, while in mm it is a phonetic sign that the scribe wrote and does not read. I do not take this as a house conflict.
  - mꜥs·in·sn rests on Maspero and is flagged.
- **m irt·k sp sn, w194–196.** Kept. Both readings are in the note, and neither fits every sign. The sp sn glyphs (O50 log sp, Z4 num sn, `sep sen`) match the Ani shape exactly.
- **The crowns, w312–321.**
  - On the scan, the second sign of w316 is a dark block with a slanting stalk rising from it, which fits F36 (lungs and windpipe) better than any s-sign. The ꜣ complement suits smꜣ as well as sꜣw.
  - smꜣ against Maspero's sꜣw is kept, and the note gives his reading.
  - twt "assembled (?)" is kept.
  - Only the English was changed (U52, U53 above).
- **mḏyt, w264.** Kept. The code V20 gives mḏ, Maspero lists the word as unread, and the reading and sense are flagged (?).
- **The m + pwt split, w328.** Kept. sḥr X m Y needs the preposition. Footnote 3 is only a collation note, and the third reader places its call after the group Q3 G43 X1 G37, without the owl.
- **The name sꜣ-mḥy "Simehi".** Kept. No t is printed, the form is coined on the pattern Sinuhe/Si-, and the gloss carries Maspero's Samahaî/Simahî. The coordinator may still want to log it as a house rendering.
- **fn 6, p. 23.** Changed (see Major): only A1 is restored.

### Findings refused

- **U29, "Do not act so (?)! (Twice.)".** It is close to remembered wording, but it is forced by m + ir + sp sn under the negative-imperative reading. Any rebuild would only reword the same grammar. Left as drafted.
- **U61, "a bowman born in Egypt".** This is literal: pḏty ms m tꜣ-mri, with the house renderings pḏty "bowman" and tꜣ-mri "Egypt". Left.
- **U50 "the Golden One", U54 "Wadjet is placed on your brow", U56 "May Ra … be gracious to you".** These are literal, transparent renderings of the signs. Left.
- **U64 "He shall not be afraid".** This follows n snḏ·f with the house's future n sḏm·f. The n/nn reading of D35 N35 throughout (w186, 190, 217, 374, 382) awaits the owner's ruling and was not touched.
- **ity with two crocodiles (U44), qmꜣ (U41), dꜥbt/ḫꜣt (U27), gr (U30), n ꜥ·f (U64), wꜣḏyt (U54), ḫnt (U60), itmw (U59).** These readings are flagged (?) in their notes and rest on Maspero or on the code, as the notes say. I found nothing in the signs that argues for a different reading.

### For the coordinator

1. **The split at U25/U26.** The couplet hd im·k tni / pḥ·n·k iꜣwt is cut across the two halves. U26 is mine and U25 is the other reviewer's, so neither of us can merge them alone. Merging them is a coordinator decision after both scripts have run.
2. **Quotation marks.** My units now close the king's speech at U30, which assumes that half 1's opening quote at U24 stays. If reviewer 1a changes the quoting in U23–U25, U30's closing mark must agree with it.
3. **Signs file.** S18 (w285) and U24 (half 1) still need `signs.py add` before the final build.
4. **Earlier slip.** The "bolt" for S29 slip also stands in a few sinuhe-05 notes (units 8, 11 and 22 have S29 without O34). They are already published and outside this scope.
