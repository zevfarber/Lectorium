# Review 2 — slice A (spec_A.py, units 0–22, w0–w162)

Pass 1's fixes kept: the wḏ group (viper f across V25), the n sḏm·n·f / n sḏm·f labels, sḏm·tw·f coding and the speaker markings.
build.py spec_A.py: OK, 23 units, 163 words; check.py spec_A.py: problems 0. No lemma added or dropped.

## Units
- unit 0 · l, i, n · minor · m nm "a second time" was given without a query, and the note said "the phrase is known from other titles". The house marks it doubtful (known-lemmas "m nm 'again, a second time' (?)"; ani-018-a "again(?)"; ani-015-b "a second time(?)") · now l "again(?)", i "a second time (?)", and the note says the sense is Budge's, taken with a query as in Spell 18, and that this nm is not the interrogative.
- unit 0 · n · style · "a talk between the dead man and the creator Atum", but the first speech is to Thoth · now "the gods, first Thoth and then the creator Atum".
- unit 3 · words (w23), n · minor · the coil w (Z7) in sšd·n·sn was coded `d` and called a classifier, but it is a phonogram (Budge seśeṭu) · now `p:w`, not read, as the house treats the w of ir·w·n·sn; the note says it may be an ending.
- unit 6 · n · style · di was called "the imperative of rdi" with no word on the form · added: the classical imperative is imi, and di is the later form (pass 1 kept the reading; this only labels it).
- unit 6 · words (w47) · say · style · sy said `si`, but the house (ani-134) has `sy` · changed to `sy`.
- unit 10 · words (w73), n · minor · m-m read `m-mꜥ` / `em-ema`, but the house reads the ꜥ spelling as m-m / `em-em` (ani-015-d, ani-125-address) · changed; the note says it is read as in the published parts.
- unit 10 · n · minor · "the claim is that Ani is free of the secret wrongs of the children of Nut": the line does not name them · now "Ani claims no part in the hidden harm he has just laid at the door of the children of Nut" (the link to unit 2 is the reviewer's, as the wording shows).
- unit 11 · n · style · the misprints rule wants the note to open "The papyrus writes X; read Y", but it opened with the red ink · reordered.
- unit 14 · n · minor · ·ṯi (V13 + reed) was called "the 3rd person feminine" with no comment, while unit 15 reads the same ending as 2nd person. ·ṯi is properly the 2nd person ending, and the 3rd feminine is ·ti · the note now says so and takes it as 3f by the scribes' merged spelling, in the house wording (ani-043 wn·ṯi, ani-133 swꜥb·ṯi), with a pointer to the next line.
- unit 15 · n · style · now says the 2nd person is the classical use of ·ṯi, to match unit 14.
- unit 17 · words (w132) · say · style · t "bread" said `te`, but the house (ani-001-b) has `et` · changed.
- unit 22 · i · style · "sends forth (?)" against slice B's "send out" for the same phrase (unit 28) · now "sends out (?)".
- unit 22 · n · minor · "To send the great ones is to command them" was a claim the text does not make · now conditional: "If hꜣb is 'send', sending out the great ones would be an act of rule".

## Gloss
(spec_A.py HINTS/BROADEN edited in step, so new-lemmas.txt agrees. gloss.json was re-read just before writing, and only these keys were changed.)
- ḫrwyw · minor · "from ḫrw 'voice, noise'" is an etymology the text does not give, and "an arm sign" names the low sign coded U15 more surely than the spec does · now "the oar ḫrw (the sign of ḫrw 'voice, noise') … a low flat sign".
- __broaden__ sšd · style · the added sense was pinned to this line ("with ḫnnw 'strife' as object") · now general: "also perhaps to stir up, raise (strife) (?)", with the line as an example.
- __broaden__ mḏ · style · "written here" pinned the entry to this spell · "written".
- __broaden__ kkw · minor · "written k-k-t-w", but the t is not part of the word (unit 14 says so) · "written k-k-w with a t that is not read, and the sky with a star as classifier".
- __broaden__ nw · minor · "apparently a form of 'to be'" states as near-fact a sense that no known nw has · now "'to be' (?), a sense taken only from the context and from Budge".
- Every __broaden__ value still begins with its known-lemmas entry whole (checked by script for all 13 keys).

## Considered and refused
- nḏmmyt reeds coded `p:y c:y` against ḫrwyw / Ani `p:i p:i`: the house uses both (diy, ḫpyw, sḏmyw have p:y c:y). Kept.
- ḥḥ·ṯi: Z4 between the two ḥ coded as a classifier. It could be y (ḥḥi "seek"), and the note already raises ḥḥi as doubtful. Not recoded.
- __broaden__ ḥḥ "to be endless (verb)" and sꜣwt "restraint": guesses, but both carry (?) and "sense doubtful". Kept. sꜣwt's "an arm sign" is how the house reads U15 (ꜥ). Kept.
- __broaden__ ḥḏ and gr belong to slice B's lines. Read: neither is pinned or invented. Not touched.
- Unit 10 i "those whose harm is hidden" against the relative form "which they hide": the l line shows "hidden-by-them", and the English is fair. Kept.
- Unit 13 i leaves out grt ("moreover"). The l line shows it, and i reads better without it. Kept.
- Unit 5 "great things against the weak": doubtful, and already marked so in the note. Kept.
- Unit 9 "Ani, himself a scribe": the papyrus names Ani as a scribe elsewhere (known-lemmas ꜣny). Kept.
- Unit 20 m ḫnty ḥḥ "at the head of millions (of years)": the note gives the reading of the signs, and Budge's "during" is no better supported. Kept.
- No Budge-isms or remembered modern wording in l / i. The Aa2 placeholders (w68, w72, w118, w127) are all flagged in the notes with what each reading rests on, and the pustule Aa2 in wḫd is said to be a real sign.
