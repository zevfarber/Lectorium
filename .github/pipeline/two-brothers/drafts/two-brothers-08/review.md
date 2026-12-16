# two-brothers-08: review

## Pass 1

I checked all 42 units and 414 words against the packet (signs, Moldenke 1898 readings and English, UNSURE flags), against known-lemmas.json, and against parts 01 to 07 for renderings and line references. Every cross-reference ("as at line N") was checked against the published parts. Changes were made in spec_a.py / spec_b.py, then gen.py was re-run (42 units, 414 words, 1281 signs, sign sequence assert passes). drycheck.py: OK. It reports 0 missing-glossary errors because gloss.json is already present (written by the glosser and not touched here).

### Changes
- U3 (w29–39) · n · style · the note ended with a sentence fragment ("English gives 'his majesty'.") · now "The English gives …".
- U5 (w53–56) · i · minor · "was filled with joy (?)" adds "filled", which is not in ḫpr ("come about, become") · now "became joyful (?) over him".
- U6 (w65) · n · minor · W3 was called "approximated by W3", but the bowl-with-lozenge is coded W3 without the approx flag (harmonised by the establishment run) · now "the wide basin with a lozenge W3".
- U8 (w80–90) · i · minor · the i stated "his elder brother was loaded" as certain, but the note marks the n before pꜣy·f sn ꜥꜣ as doubtful ("(that is) his elder brother (?)", or "for his elder brother") · now "Then he, his elder brother (?), was loaded …".
- U13 (w135–136) · n · minor · iw·f ꜥḥꜥ was given only as iw + infinitive without ḥr. The stative is equally possible, and `l` already reads "standing" · the note now adds "(or the stative, 'he standing')".
- U16 (w164) · n · minor · wrong cross-reference: tr at line 12 is tr "time, season" (ḥr tr n skꜣ), not the question particle, which has not occurred before in the tale · now "the particle that presses a question, spelled like tr 'time' at line 12". The known lemma tr already has both senses.
- U18 (w176) · l · minor · iry·tw after dit is the sḏm·f (subjunctive), "that one do", not a past · "one-did" changed to "one-do".
- U19 (w186) · glyphs · minor · Q1 had role log, but the reading taken is the pronoun st "it", for which the seat writes the sounds st · role changed to phon (tr st). The reading stays doubtful.
- U24 (w235) · glyphs + n · minor · wdḥw "offering-table" has d in the word itself. The note's "Late Egyptian writes d for ḏ" mislabelled this as a Late Egyptian sound change, and V24 had tr wḏ · V24 tr is now wd, and the note says the staff (value wḏ) writes wd in this word.
- U25 (w241–243) · i · minor · "very kind to her" carried no doubt, though the note gives the sense with (?) · now "very kind (?) to her".
- U27 (w262–271) · i · style · "Whatever I (?) shall say" lost the topicalising ir … pꜣ nty ("as for that which") · now "As for what I (?) shall say, …".
- U30 (w285–295) · i · minor · "will never do" is stronger than the plain negative Third Future (nn = bn iw·f r irt nkt) · now "will not do anything (useful)".
- U31 (w296) · n · minor · the note said "corrected here" and then that the sign "stays as printed". The reading is iw·tw either way and the sign is unchanged · "corrected here" removed. The slip is still described as a misprint (?) or a scribal slip.
- U34 (w326) · l · minor · ḥr was glossed "at", following Moldenke's "Prep.: at", but the note reads is as the verb after ḥr (ḥr + infinitive), with nꜣ out of place · "at" changed to "(was)".
- U38 (w373–377) · n · minor · the note gave n·f both as "from itself" and as "for itself" (?), and did not say why i leaves it out · now "it let fall", with n·f explained as the Late Egyptian dative after a verb (as šmt n·k, line 133), left out of the English.
- U39 (w390–396) · i · minor · "on the one side" added "one" and a preposition that the Egyptian does not have (tꜣ rwiꜣt with no preposition, flagged in the note) · now "at the side (?) of the great staircase (?)".

### Checked and kept (findings refused, with reason)
- U0, U33: the dawn formula, `l` and `i` are identical to parts 01 l. 8, 04 l. 60 and 07 l. 121. snnw is kept whole (house), and Moldenke's sn n hrw is mentioned in the note.
- U1: i has no "Then" for wn·in. Kept, because the unit follows the "Now when …," clause, and part 07 l. 121 does the same.
- U4 (w48), stray owl given role phon m inside the joined im·f: this follows the house precedent of part 07 l. 128 (m-di + m, where the stray m also stays phon m). Kept.
- U4/U18, ꜥm with U1 mꜣ + G1 complement: roles are identical to part 04 l. 73 and part 07 l. 125. Kept. LOG's "ꜥmꜣm without N35" corresponds to Moldenke's â namu. The signs give ꜥm, as the note says.
- U9, iw·f ḥms·f "settled": ḥms is "sit, dwell", and settling back in his village is the sense of Bata's instruction at line 133. Kept.
- U18, n pr-ꜥꜣ "by Pharaoh": i follows Moldenke, and the note gives "for Pharaoh" as possible. Kept.
- U18 (w177), sksk with V28 tr ḥ: identical to part 06 l. 109 (house decision, QUESTIONS 06 published (4)). Kept.
- U21, i.ḏd·st n pꜣy·st hꜣy: the signs run ḏd s t n, so "which she told her husband" is the reading the signs give. The alternative is in the note. Kept.
- U23, "made holiday" for irt hrw nfr: accurate English for "make a good day" (keep a feast), and not a modern translation's phrase. Kept.
- U32, sḫm "sore (?)": identical to part 05 l. 81 ("sore (?)"). The known lemma sḫm already has this sense. Kept.
- U35, i "a chief butcher (?) of his majesty's": a little heavy, but it renders wꜥ n swtnw tp n ḥm·f without loss. Kept (style).
- swtnw (w342): the drafter's reading follows Moldenke's sutennu. Moldenke's "suten" is also his old reading of nsw "king". M23 does have the value sw (w363 sw), so s(w)-t-n is phonetically possible in group-writing, but the word may be an artefact of his reading. The note already says that the first three signs are those of nsw. Left doubtful (see owner line below).
- Roles and tr were checked word by word. ḫprw, ršwt, biꜣt, ḫpr·ṯi, nhm, rmṯ, mrwt·f, r-ḏr·f, wꜥbt, šps, ḏdt, mntk, nw, nim, tr, ink, tw·t, dit·t, iry·tw, sḫr, r·i, tm, snd, smi, hꜣy, ḥnꜥ·st, imi, ꜥrq, n·i, sḏm·f, nb (t det), im·i, ms, nn, i.n·st, šnt, ḥꜣty, sḫm, m-ḫt (M3), nꜣ (N35 G1 N35), is, wdnw, swtnw, tp, mꜣꜥ, di, mꜣꜥt·f, sw, rmn (V1), ktkt, nḥb·f, ḫꜣꜥ, ḏf, snwy + n (splits), snf, r-gs, sr, nšw, rwiꜣt, ṯryꜣ, kti (V13 c:ṯ as part 03), rd, šwꜣb and ꜥꜣyw all agree with their readings and with house precedent. `say` forms are consistent with parts 05–07 (watji / hayetji pattern for ḫpr·ṯi).
- Rubric: all 7 units with red words say so in the note.
- Every "as at line N" reference was checked against parts 01–07 (8, 12 (imi), 14, 18, 29, 40, 42, 49, 53, 56, 58, 60, 65, 68, 70, 74, 75/76/89/102, 80, 81, 90, 93, 96, 102, 103, 107, 108, 109, 118, 121, 127–133). All are correct except line 12 for tr (fixed above).

### Drafter's doubts (drafter-notes.md): settled / left doubtful
- Settled: w5/w322 snnw (house, whole); w14 ḫprw (new noun lemma, not a broadening); w69 biꜣt (group-writing); w72 ḫpr·ṯi (3fs stative, covered by ·ti); w91–92 iw·f ḥms·f (as part 07 l. 127); w141/w201 šps (house); w162 nw (house, part 03); w175 dit·t (B1 = ·t, as tw·t); w176 iry·tw; w232 r + ḥnꜥ·st (two words); w235 wdḥw (see change); w279 n partitive (glossary broadening of n); w281 ms "liver" (a second word of the same spelling under ms, the house way for homographs); w292 i.n·st ḥr ḏd n·f; w298 šnt; w312 sḫm (= part 05); w351 mꜣꜥ "offer, sacrifice" with knife classifier (new lemma); w359 di without t; w372 nḥb; w373–377 n·f (Late Egyptian dative, see change); w378 ḏf; w414 rd "grow" (second word under rd); w416 šwꜣb. Broadening for sḫr is not needed: known sḫr already has "overthrow, fell (causative of ḫr)". st already has the dependent pronoun "it", so pass 2 should only add its spelling with the seat.
- Left doubtful (the notes and i/l carry the doubt): w55–56 ḫpr ršwt; w87 n pꜣy·f sn ꜥꜣ; w134/w219 wꜥbt; w171–184 (ꜥm "know", n pr-ꜥꜣ by/for); w185–186 sḫr st r·i; w189–190 tm dit ꜥnḫ·kwi; w210 i.ḏd·st n; w241 nfr m-di·st; w255–256 imi ꜥrq with no subject; w258 bracketed n; w262–271 first iw·i; w277 imi + t w; w278 im·i "eat"; w287–291 nkt "(useful)"; w325–335 the whole clause, is (hapax); w342 swtnw; w343 tp (tpy?); w360 di + mꜣꜥt·f; w363–367 ḥr rmn; w370 ktkt; w382–384 pꜣ sr nšw (singular pꜣ, sr "great"); w384 nšw; w390–396 tꜣ | wꜥ and the missing preposition; w399 ṯryꜣ.

### Counts
Major 0 · minor 14 · style 2.

### For the owner
- swtnw "butcher (?)" (l. 150) may be built on Moldenke's old reading "suten" of the signs of nsw. It is kept doubtful because no reading the signs support is better.
- im·i "let me eat" (l. 147, Z11 + m) rests on Moldenke alone. No verb im "eat" is otherwise known to the edition.
- i.ḏd·st n pꜣy·st hꜣy (l. 144): the account she gave Pharaoh (sign order) or the words her former husband Bata told her (sense). Kept as the signs run.

## Pass 2

I re-checked all 42 units on my own, without relying on pass 1: signs, roles and tr; readings against the packet (Moldenke 1898 readings and English, UNSURE flags); grammar labels; `l` word by word; `i` against `l`; quotation flow across units 15–20 and 26–30; and gloss.json entry by entry. Unit changes were made in spec_b.py, then gen.py was re-run (42 units, 414 words, 1281 signs). The gloss was edited directly. drycheck.py: 0 errors, OK.

### Changes
- U34 (w318–328) · i · minor · "great offerings were made (?)" smoothed the verb is (Moldenke "to offer sacrifice"; `l` "offering(?)") into a colourless "made" · now "were presented (?)".
- U29 (w270) · n · minor · "Moldenke reads as a form ȧmmâtu (with an auxiliary tu)": the parenthesis is not in Moldenke, whose Glossary has only "ȧmmâtu: form" · parenthesis removed.
- gloss · im · major · the glosser made the new lemma im "let me (?) (a form of the verb 'let, cause')", but in units.json im is the verb of im·i, "eat (?)" (Moldenke ȧmu 'to eat'); imi "let" is a separate known lemma · now "to eat (?) (verb; the reading and the sense are doubtful)".
- gloss · ḫprw · minor · "plural of ḫpr 'become'" misnames the grammar (ḫprw is a noun formed from the verb, not its plural) · now "form, shape, transformation (noun; from ḫpr 'come into being, become')".
- gloss · __broaden__ ms · minor · liver was given as "(noun m.)", but the note on U29 reads tꜣ ms, a feminine noun with its t not written · "(noun f.)".
- gloss · mꜣꜥ · minor · "also the infinitive, 'sacrificing'" is not a sense of the word · now "to offer, sacrifice, slaughter (as an offering) (?) (verb; written with the knife as classifier)".
- gloss · is · minor · "occurs once" pins the entry to this text · now "a rare word, its reading and sense doubtful".
- gloss · wdḥw · style · "the reading rests on the signs" says nothing · removed; now "offering-table, table (noun)".
- gloss · ꜥbt, tp, ktkt, ḏf, nḥb · style · loose wording, and genders that Moldenke does not give (nḥb "m.") · tightened. The senses are the ones the notes use.
- gloss · šwꜣb, wdḥw, swtnw, wdnw, ḫprw · style · the glosser gave "noun m." where Moldenke says only "Noun" · gender dropped.
- gloss · __broaden__ st (new) · minor · the dependent pronoun "it" was not covered in its spelling with the seat Q1, as the reading at U19 (w181) takes it · old entry whole + "the dependent pronoun 'it' also written (?) with the seat, like st 'place'".
- gloss · __broaden__ tw (new) · minor · known tw·f covers only reflexive "himself", but at U8 (w81) fꜣi tw·f m ḥḏ is "load him" · old entry whole + "tw·f also 'him' (dependent pronoun, object of an infinitive …)".
- gloss · __broaden__ rwiꜣt (new) · minor · the known entry says "side (of a river)", but U39/U40 use it of the side of the staircase / door-posts · old entry whole + "also side (of a building or a gateway) (?)".
- gloss · __broaden__ n · minor · the doubtful n of U8 (w85), "(that is) his elder brother (?)", was covered by no sense · added "also, after a pronoun, bringing in the noun it stands for, '(that is)' (?)". The partitive sense from the glosser is kept.

### Gloss: checked by script and by eye
- Every morph lemma not in known-lemmas.json (19: ḫprw, ršwt, ꜥbt, wꜥbt, wdḥw, im, is, wdnw, swtnw, tp, mꜣꜥ, ktkt, nḥb, ḏf, snf, sr, nšw, ṯryꜣ, šwꜣb) has an entry. No entry is extra. Every broadening begins with the known entry copied whole (checked by assert).
- Known entries checked against this part's uses and found to cover them, so no broadening was added: sḫr (fell, causative of ḫr), ḥḏ (bright; tꜣ ḥḏ dawn; silver. A spelling without the sun is not a new sense), imi (cause, let, before a sḏm·f: imi im·i, imi ꜥrq. The unsounded t w is spelling only), ꜥm, ḫpr (ḫpr m; with ḥr + infinitive "come to (doing)"), kꜣ "bull", ·ti (3fs), ·t / ·i written with the seated woman, ḫꜣꜥ (dit ḫꜣꜥ "cause to be thrown"), nfr (verb "be good"), ky, wꜥ, šps (noble lady), pꜣ (pꜣ wn "because"), pꜣy (demonstrative), ny, sḫm (sore (?)), rd (broadening by the glosser, sound).

### Refused findings / kept
- U19 i "it was to bring it down (?) against me": "it was to" renders the bare infinitive sḫr after the m-ḏr clause. The doubt is marked, and `l` keeps the bare "felling". Kept.
- U37 i "Now while it was …": ḫr ir sw ḥr rmn … puts the bull first as topic, and "while" is the natural English for that topicalised setting. `l` keeps "now · as-for". Kept.
- U4 (w48) role phon m for the stray owl, the A1 described as "the kneeling man" in notes, and the group-writing roles of ṯryꜣ, šwꜣb and biꜣt (reed / ꜣ signs as phon, not in the reading): house practice of parts 05–07. Kept.
- Pass 1's settled and left-doubtful lists were re-checked and I agree with them.

### Counts (pass 2)
Major 1 · minor 10 · style 3.

### For the owner
- The glosser's im "let me (?)" contradicted the units. It is fixed, but it shows the gloss of a doubtful hapax needs a human glance.
- The st (Q1) broadening stands only while the doubtful reading sḫr st r·i (l. 143) stands. If that reading is revised, drop it.
