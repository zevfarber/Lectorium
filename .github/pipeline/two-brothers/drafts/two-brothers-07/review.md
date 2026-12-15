# two-brothers-07: review

## Pass 1

Checked: every word's signs/roles/tr against its reading and Moldenke's 1898 transliteration (side-by-side table of all
327 words), every grammatical label in the 36 notes, `l` word by word, `i` against `l`, renderings against parts 01–06
(dawn formula, bḥꜥw, m-rꜥ, ꜥn … wšbt, pꜣ nty … im, iw·tw with the seated king, wꜥ n, m-di with t-w before the suffix),
line references in the notes against the established files (spot-checked about forty), QUESTIONS 05–07. Changes made
in spec_a.py / spec_b.py and gen.py re-run; drycheck.py: OK, only the 22 missing-glossary errors.

### Changes
- U28 (w261) · reading/say/morph/n · major · psd "back" is written with the hand D46 (d), and Moldenke reads pesed; the draft read psḏ (cobra ḏ, as in psḏt "Ennead"), against the signs · reading psd, say `pesed`, lemma psd; note says the word has the hand d, not the ḏ of psḏt. (The new lemma for the glosser is psd, not psḏ.)
- U9 (w108) · l/i/n · minor · bḥꜥw given as a certain "return"; parts 01–02 (ll. 5, 33, 37) treat it as a verb of unidentified first sign, rendered "returning(?)" / "came back (?)", and the known lemma bḥꜥ is "unknown reading and sense (?)" · l "returning(?)", i "came back (?)", note says the reading is not known and Moldenke's 'return' is the context sense.
- U11 (w123) · l/i/n · minor · same verb · l "returning(?)", i "came back (?)", note "the unread verb of line 122".
- U2 (w29–30) · i/n · minor · m-rꜥ "truly" without the doubt that part 04 l. 62 puts on it ("truly (?)", "The reading is not sure") · i "lying truly (?) dead", note adds "The reading is not sure, as there."
- U2 (w25) · n · minor · m-ḏr ptr with no subject: only the sḏm·f-with-suffix-omitted analysis was offered · added the alternative m-ḏr + infinitive, 'on seeing'.
- U5 (w63–64) · n · minor · note said that with n·f as a dative "šsp would have no subject", overlooking that a dative pronoun stands before a noun subject, so tꜣ nty 4 rnpt could be the subject · note now states that alternative and why it is weaker; doubt kept.
- U5 · i · minor · "his heart longed to go back to Egypt": "longed" stronger than ꜣb "wish" (part 05 l. 78 "wished"), "go back" for iit "come" · "his heart wished to come (back) to Egypt".
- U18 · i · minor · "while his heart was still faint": "still" not in the Egyptian (iw ḥꜣty·f m pꜣ gnn) · "while his heart was faint."
- U8 · i · style · "he took to walking" is a stock idiom; the note and U18 give ḫpr ḥr + infinitive as "begin to" · "he began to walk about under the cedar,".
- about · style · "a small kernel": "small" not in the text, and iꜣr is doubtful · "a kernel (?)".

### Refused / checked and left
- w120 iꜣr: the eye D4 keeps tr ir while the reading has no second i; house practice keeps a sign's value where the reading drops it (part 04 l. 72 wbšbt, part 07 m-di + m). Left; reading doubtful as noted.
- w250 inw: reed before K1 in is coded p:i, not comp; same as the house int "valley" (M17 K1 N35 X1 N25). Left for consistency.
- w226–227 m-di + slip m coded p:m: matches house handling of slip letters (part 04 wbšbt). Left.
- U21 "as m-di·f at line 96": the word stands in Moldenke's l. 97, but part 06 has it in its unit ln 96, which the drafter's references use. Left.
- w168 ḥꜥw·f with X1 unsounded, w169/w251/w291 nb with det t, w330 dmi with det X1: as published parts. Left.

### Drafter's doubts (drafter-notes.md), settled or kept doubtful
- w19 ḥꜥṯi "bed": settled; reading from the signs, sense from context and the wood classifier (note says so). New lemma.
- w21, w31 mwt with p:r: settled; house practice (parts 01–04).
- w25 ptr with no subject: kept doubtful; alternative (infinitive) added.
- w24 m-ḏr with X1 Z4 unsounded: settled (part 04 l. 68 writes it without them).
- w59–60 nn gm·f after a past: kept doubtful (bn + sḏm·f is the future negative); rendering "without finding it" is fair.
- w63–64 šsp·n·f: kept doubtful; note now gives the dative-plus-noun-subject alternative.
- w83 i.n·f, lemma in: settled (part 01 l. 13).
- w108, w123 bḥꜥw: settled as doubtful, in line with parts 01–02 (see changes). The glosser should NOT broaden bḥꜥ to a certain "return": at most "came back (?)" as a context sense.
- w112 nw "pass the time (?)": kept doubtful; broadening for pass 2.
- w120 iꜣr: kept doubtful (l, i and note mark it).
- w125 ḫr·st with ·st "it": settled; Late Egyptian ·st is the neutral/inanimate "it".
- w141, w195 qbḥ without ḥ: settled; W15 is the classifier as in part 04 l. 72.
- w150 m pꜣy·f nty rꜥ nb: settled; = part 02 l. 37 / 03 l. 47 "as he did every day" without sḫr.
- w160 ꜥm: settled; same spelling and roles as part 04 l. 67.
- w166 nš "tremble (?)": kept doubtful.
- w183 gnn as a noun with the article: settled; known lemma is the verb, needs a broadening (pass 2).
- w204 iw·f swri·f sw: kept doubtful.
- w240–242, w295, w311–313 iw·i / iw·tw ḥr + infinitive as future: kept doubtful (ḥr for the Third Future's r), consistent with part 03 l. 58.
- w250 inw "colour": kept doubtful.
- w257 sḫrw "nature (?)": settled as rendering of the known "manner, way, affair"; l "ways", i "nature (?)".
- w259 ḥms·kwi after mtw·k: kept doubtful; marked in l, i, n.
- w262 i.irt as ir "when": kept doubtful.
- w274–276 ꜥn n·i wšbt: kept doubtful; consistent with parts 04 l. 72 and 05 l. 81.
- w299–300 ḥḏ nbw "silver (and) gold": settled; Moldenke lists neb "gold" separately.
- w315 biꜣt with N29 approx: settled (approx flagged in the established file).
- w55 ḫmt: the known entry is only the numeral "three", so no homograph entry is needed; w67 fdw new.
- New lemmas now: biꜣt, fdw, grḥ, inw, iꜣr, nbw, nš, psd (not psḏ), qni, šsp, ḥꜥṯi.

## Pass 2

Checked afresh: every word of all 36 units against the established signs and Moldenke's 1898 transliteration/English
(full side-by-side dump), roles/tr against parts 01–06 by script (every group whose sign sequence occurs in a published
part has the house roles; the 53 groups without a precedent checked by hand), `say` against the published parts by
script, every line reference in the notes by script against parts 01–06 and the packets (70 references), the grammar
labels, `l` and `i` in every unit, and renderings against parts 01–06 (dawn formula, wꜥ … wꜥ im·sn, bḫn, ḫꜣꜥ, ꜥ.w.s.).
gloss.json: every entry and broadening against the text and the grammar; by script every morph lemma not in
known-lemmas.json has an entry (11), every broadening starts with the known entry whole. Changes in spec_a.py /
spec_b.py / gloss.json, gen.py re-run; drycheck.py: OK, 0 errors.

### Changes
- U0 (w5) · l/i/n · minor · bḫn rendered "house"; the house rendering (part 05 ll. 77–78, l and i) is "mansion" · l, i "mansion"; note "'mansion, large house' … the mansion Bata built in the valley".
- U13 (w144) · i · minor · "dropped it in": ḫꜣꜥ is rendered "threw" in parts 04 ll. 67, 74 and the l here has "throwing" · i "threw it in".
- U5 (w63–64) · i · minor · "had entered on" stated as certain, while the note and gloss give šsp "enter on" of a year as doubtful · i "had entered on (?)".
- U26 (w250) · l/i · minor · inw "colour" doubtful in the note but certain in l and i · l "colour(?)", i "every fine colour (?)".
- U26 (w250) · roles · minor · W24 coded comp:nw, but no earlier sign carries the w (K1 is in): W24 brings the w in · W24 p:nw (N35 stays c:n, Z7 c:w); note "n repeated, the pot nw for the w".
- U28 (w259) · say · minor · `hemeskui` against the rule and part 03 l. 41 `hemesekui` · `hemesekui`.
- U30 (w277–279) · n · minor · "the conjunctive with ḥr after it, as at line 71": mtw·k ḥr dit·f stands in line 72 (part 04 packet w312) · "line 72".
- U30 (w284) · n · style · "no ·f is written" unclear · "im stands alone, with no suffix, 'there'".
- U28 (w259) · n · style · the alternative "perhaps ·k 'you' was written with w and a seated man that belong as ·i 'my' to psd" garbled (and the sign is the kneeling man) · "perhaps the k is ·k 'you', and the w and the kneeling man are a misplaced ·i 'my' that belongs to psd".
- U21 (w209) · l · style · l "in" for r, while the note gives 'at its place' · l "at".
- gloss ḥꜥṯi · minor · "noun m.": the gender is not known for a word read only from the signs · "(noun; …)".
- gloss inw · minor · "noun m." for a doubtful reading · "(noun; the reading is doubtful)".
- gloss __broaden__ ꜥn · minor · known entry has the active "give back" only; here the passive sḏm·f reading ꜥn n·i wšbt · added "the verb also with a passive sense, to be given back (… (?))".
- gloss __broaden__ wꜥ · minor · known entry lacks wꜥ … wꜥ "the one … the other" (U23) · added.
- gloss __broaden__ wšb · minor · known entry is the verb only; wšbt here a noun, "answer" · added "wšbt also as a noun, an answer".
- gloss __broaden__ fꜣi · minor · known entry "lift, carry, bear" does not cover fꜣi tw·k m ḥḏ "load you with" (U32) · added "also to load (someone) with".

### Gloss entries checked and left
- ḥꜥṯi, šsp, fdw, iꜣr, grḥ, nš, qni, psd, nbw, biꜣt: right to the text, doubts marked; no invented forms or citations.
- Broadenings bḥꜥ (context sense only, reading unknown, as pass 1 asked), nw (third group with the sun, (?)), ḥḏ (silver), ptr (imperative), gnn (noun): right, each starts with the known entry whole.
- Not broadened, already covered: n 'in' for m (known), ir 'when' for i.irt (known particle), ir 'spend' (known), in 'said' (known), ḫr 'and' / ḫr 'carrying' (known), tw·k object / tw·tw (known), sḫr 'way, manner' (covers "ways"), ḫmt 'three' (known, no homograph needed), wꜥ n + noun with A1 (known indefinite article; "someone").

### Refused / checked and left
- U16 i "drank up" for ꜥm "swallow": fair English for water; l keeps "swallowing". Left.
- U3 i "had lain" for the stative sḏr in the nty clause: past narrative; fair. Left.
- U27 rḫ·tw `rekhtu`: house is mixed (ḫr·tw `khertu`, dm·tw `demetu`); left as the nearer precedent.
- U28 i.irt as ir "when", U29 ꜥn n·i wšbt, U20 iw·f swri·f, U10 nw "pass the time": all kept doubtful as pass 1 left them; nothing better is supported by the signs.
- U14, U8, U18, U22–U25, U31–U35: grammar labels, l and i checked; no change.
