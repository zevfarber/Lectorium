# Review — two-brothers-09

## Pass 1

Changes are made in the specs: a "Reviewer, pass 1" block at the end of `spec_a.py` and of `spec_b.py` (exact
replacements on the unit texts, each asserted to match once), plus three word entries in `spec_b.py` and one
COMMON_09 entry in `spec_a.py`. `gen.py` was re-run (53 units, 559 words, 1858 signs, the sign sequence is unchanged).
After that `drycheck.py` reports OK. Its only errors are 6 missing-glossary lines for the two lemmas renamed below
(ṯꜣi, ḥwt-nṯr), which the glosser's `gloss.json` does not have yet. S37 and V11 are now in the sign glossary, so the
drafter's three "not in the sign glossary" errors are gone.

### Changes
- U52 (w564) · morph · major · ḥwt-nṯr "temple" was split into the lemmas nṯr + ḥwt. The known lemma ḥwt is "filth; the filthy one (?)" (part 04), so the build would have glossed the temple as filth · morph is now one lemma `ḥwt-nṯr:0..3` (new lemma: the glosser must add "ḥwt-nṯr — temple, literally 'god's mansion'").
- U45 (w493) · l, i, n · major · `in kꜣ n` was rendered "by (the) ka of" (Moldenke's "by"), although the note itself said "i.e. for the person of". The next line names the copyist ("made by the scribe Ennana"), so "by" made Qagabu, Hori and Meremipet makers of the copy too. The colophon formula dedicates the copy *to* the persons named · l "for(?) · ka · of", i "for (?) the ka of …". The note gives in as the preposition n "to, for" written with the reed, with Moldenke's "by" as the alternative. The lemma stays `in`, whose known entry is only "by". Pass 2 must broaden it (or the owner may prefer lemma n).
- U3 (w39–w48) · l, n · minor · The doubt over wdnw was settled. wdnw is the infinitive of wdn "offer" (the verb behind the noun of l. 149), with ḥr left out exactly as with nhm in the same unit. The l "(made) · offerings" was a noun in a verb slot, and "rejoiced" was a finite past for an infinitive · l "and-one · rejoicing · over-them … and-one · offering · to-them"; the note was rewritten. The lemma stays wdnw, and pass 2 should broaden it to "also the infinitive, offering".
- U8 (w114–w118) · i, n · minor · The subject of ḥr ḏdt is not written, yet i stated flatly that "it" (the tree) spoke · i "and it (?) spoke to his wife". The note adds the grammatical alternative: ḥr ḏdt can continue ḥm·f, "his majesty … was talking with his wife".
- U13 (w159–w173) · i, n · minor · i added "(in attendance)", which is not in the Egyptian, and gave "the king was pleased with her" without the (?) its note has. Part 08 l. 146 renders the same iw·tw nfr m-di·st "his majesty was very kind (?) to her" · i "… was standing at the table … and his majesty was kind (?) to her"; the note cites l. 146.
- U14 (w182–w186) · l, i · style · l "give · oath" for imi ꜥrq, where part 08 l. 146 has "cause · swear" for the same words, and i "by god" where part 08 has "by God" · Both were harmonised with part 08.
- U15 (w189–w202) · i · minor · The closing quotation mark ” of the oath had no opening mark · i now begins "“As for whatever …".
- U29 (w340–w344) · n · minor · The note said that Moldenke's sense "gave the child a name" needs a verb "give" that the signs lack. In fact Moldenke files the scarab here as "to make" (packet w342) · The note now says that Moldenke reads ḫpr as "make", that ḫpr means "come into being, become", and that the reading is doubtful.
- U31 (w362–w365) · i · minor · i dropped šps "noble", which l has ("king's-son · noble · of · Kush") · i "appointed him noble king's son of Kush (?)", as U48's "noble king's son".
- U33 (w374–w385) · l, n · minor · No r is written before rpꜥt (the signs run dit·f rpꜥt), but l had an unbracketed "as" and the note quoted "dit·f r rpꜥt … r 'as'" · l "(as)"; the note now says that no r is written here or at l. 179.
- U34 (w386–w402) · n · minor · The note quoted "m pꜣ tꜣ ḏr·f", but no pꜣ is written (m tꜣ ḏr·f, which is correct in l) · The note now reads "m tꜣ ḏr·f … here without pꜣ".
- U40 (w450–w464) · n · minor · The note quoted "dit·f r rpꜥt", but no r is written · The quotation was corrected. The note adds that t, w, ·f may be the dependent pronoun tw·f after the infinitive di, as with in tw·f at l. 171 (Moldenke "du + tuf"), marked (?).
- U41 (w471) · n · style · nw was labelled "the old plural form of the genitive" after the singular nswt with no comment · The note adds "which Late Egyptian also writes after a singular noun".
- U43 (w485–w487) · i · style · "on the day of his death" lost the image of mooring (hrw n mniwt) and added "his" · i "on the day of mooring (his death)".
- U48, U49 (w531, w544) · morph · minor · The drafter gave one lemma ṯꜣy to two different words, ṯꜣy "male" (sꜣ ṯꜣy, ll. 169–170) and ṯꜣi "take, carry" (ṯꜣy ḫwy "fan-bearer") · The fan-bearer's ṯꜣy now has lemma ṯꜣi (the COMMON_09 entry in spec_a.py). The glosser must add "ṯꜣi — to take, carry (verb); ṯꜣy ḫw 'fan-bearer'", and ṯꜣy should be "male" only.
- U48 (w543) · glyph tr · minor · In Sty "Seti", the two reeds after the Seth animal had role comp with tr i, but they complement the y of sty · tr y, y.
- U52 (w565) · glyph tr · minor · In 48 the tr chunks ḥmw and ḫmnw were written twice (on the first sign of each row), against the house practice for numerals (the number word on the first sign only, as in 30 and 50 in this part) · The second row's tr is now empty.

### Drafter's doubts: settled or left doubtful
Settled (no change unless named above): w20 biꜣyw (pass 2 broadens biꜣt to the plural) · w22 n ḥm·f dative "for", with Moldenke's genitive in the note · w47 wdnw (U3 above) · w65 sšd "window" (a known word; Moldenke's "niche" is a guess at the same thing) · w66 ḫsbdt · w72 ḫḫ (the w and the strokes are unsounded) · w75 wrrt · w77 ḏꜥm "electrum" (S40 is ḏꜥm; Moldenke's "gold-metal" is the same sense) · w114–w115 (U8 above) · w172 (U13 above) · w220 "heeded" · w255 V11, unsounded · w278 iwr "conception" · w280 (as part 08's decision) · w289/w295 wn·in twice · w297/w312 msi · w320 in tw·f · w326 ḫnmmt · w356 m tꜣ wnwt with the following clause · w363 · w365 kš "Kush" (a settled modern name in `say`) · w395 skm · w413 · w420–w423 (literal, kept) · w428 · w487 mniwt "mooring" = death (the known entry mni covers it) · w488 iw "come" · w529–w530 iry ḫrꜣwt (the house reading of parts 05–07) · w535/w548 wnmy · w538/w550 mr for imy-r · w560 ḥtp loaf · the number words (30 mꜥbꜣ, 17 mḏw sfḫ, 50 dyw, 48 ḥmw ḫmnw are the Egyptian number words, with NUMNOTE).
Left doubtful, with (?) in l / i or the doubt in the note: w4 tpyt · w67–w68 mḥ wḏw · w73 mtw·f in narrative · w121 tꜣ grg · w126 ḫbꜣ·tw r·t · w128–w141 (as part 08 ll. 142–143) · w189–w202 i.irt relative and kꜣ·k · w218 ipdw · w239 ꜣbw · w251–w257 word order · w261 ꜣḏꜣ (only from Moldenke) · w340–w344 rnn·f · w352 n·f as object · w445–w449 ir ḫrw · w476 n ꜥnḫ · w484 st·f · w498, w507, w509, w512 names · w517/w526 sḫꜣw · w540/w552 sr · w543 n in Merenptah.

### Checked, no change
- Gaps U23 (l. 168) and U49 (l. 185): `gap` text, "[…]" in l and i, and the note say what Moldenke prints (hieratic he could not read, underlined as red; a hatched block about five sign-widths wide, "totally effaced"). These match packet w279 and w555. LOG.md says "about four signs wide" for l. 185; the packet's "five" is kept.
- All rubric notes match the packet's rubric flags. The scribal slips (w17, w155, w223, w230, w271, w292, w361, w475) are corrected in the reading only, and each is cited to Moldenke.
- Unsounded phonograms coded `det` (the Z7 of ḫpr, the G1 of nhm, the X1 of nb) follow parts 05–08.

### Refused / not changed
- U47 "Thoth will be an adversary to him" for ir n·f Ḏḥwty iry ḫrꜣwt: the note's "will make for him a companion of quarrelling, i.e. will be his adversary" is literal and then idiomatic, which is acceptable.
- U5 i "about his neck" adds "his", which the note says is not written. This is kept as natural English; the l is exact.
- U12 hrw with Aa1 as the sun's classifier: kept as established (a scribal or print oddity, cited to Moldenke).

### For pass 2 / the owner
- gloss.json needs `ṯꜣi` and `ḥwt-nṯr`. The ṯꜣy entry must be "male" only. Broadenings: `in` ("for", in the colophon in kꜣ n, if the owner accepts it), `wdnw` (infinitive "offering"), plus the drafter's list (biꜣt, wḏꜣ "depart", iwi, grg, ḥtp loaf, kꜣ·k, mni).
- Owner: U45 in kꜣ n "for (?) the ka of" against Moldenke's "by" (major change, flagged doubtful).

## Pass 2

Unit changes are a "Reviewer, pass 2" block at the end of `spec_a.py` and `spec_b.py` (same `_fix` method). `gen.py`
was re-run (53 units, 559 words, 1858 signs). `gloss.json` was checked entry by entry against the text and rewritten
where wrong (the Sonnet file is kept in the scratchpad only). By script: 154 lemmas used, 43 not in known-lemmas.json,
all 43 now have an entry, and no entry or broadening is unused. `drycheck.py`: 0 errors of any kind, no warnings, OK.

### Changes: gloss.json
- ḥmw, ḫmnw, mḏw, dyw · gloss · major · The four number words of the verso memoranda (17 = mḏw sfḫ, 50 = dyw, 48 = ḥmw ḫmnw) were glossed as made-up nouns: ḥmw "temple (?)", ḫmnw "a kind of loaf (?)", mḏw "loaves, large loaves (?)", dyw "offering-loaves (?)". They are numerals (morph on the `num` signs, NUMNOTE) · Now "forty", "eight", "ten", "fifty" (number), in the style of the known sfḫ "seven (number)".
- ṯꜣi, ḥwt-nṯr · gloss · major · These two lemmas (from pass 1's renaming) were missing · Added: ṯꜣi "to take, carry, bear (verb); ṯꜣy ḫw 'fan-bearer', a court title"; ḥwt-nṯr "temple, literally 'god's mansion' (noun f.; nṯr written first, out of respect)".
- ṯꜣy · gloss · minor · The entry also carried the verb "to carry" (ṯꜣy-ḫw), which is now the lemma ṯꜣi · Now "male" only ("male (noun and adjective; sꜣ ṯꜣy 'male child, boy')").
- ḫw · gloss · minor · "fan … ḫw ḥr wnmy nswt 'fan-bearer on the king's right'" gave the title without its verb ṯꜣy and named ṯꜣy as "bearer" · Now "fan, sunshade (noun; in the title ṯꜣy ḫw ḥr wnmy nswt …)".
- msi · gloss · minor · "infinitive msi/mst" is an unsupported form note · Now "to give birth, bear (a child) (verb)".
- ḫbꜣ · gloss · minor · "to wrong, harm, destroy (?)" did not give the sense the note uses ("damage, diminish") · Now "to diminish, damage, harm, wrong (?) (verb; the sense is doubtful)".
- imy-r · gloss · minor · "one who is in the mouth/charge of" is an etymology the brief forbids, and the Late Egyptian writing mr (used here) was not mentioned · Now "overseer (title: imy-r X …; imy-r mšꜥ 'overseer of the army, general'; Late Egyptian often writes it mr)".
- ḫsbḏ · gloss · minor · "fem. ḫsbḏt in Late Egyptian" invented a gender; the note says only that the word is spelled with d and an extra t · Now "(noun m.; Late Egyptian also writes it ḫsbd, with d and an added t)".
- tpy · gloss · style · a bare trailing "(?)" and no sense for "first-rate" · Now "first, foremost, chief; of things, the best, first-rate (?) (adjective, the nisba of tp 'head'; fem. tpyt)".
- sšd, ḫḫ, ḏꜥm, skm · gloss · style · "(?)" on words whose sense is settled (pass 1 settled sšd and ḏꜥm; ḫḫ "neck" and skm "complete, spend (time)" are known words) · "(?)" removed.
- __broaden__ · gloss · minor · Checked each broadening: the old entry is copied whole (now built by script from known-lemmas.json) · biꜣt (plural biꜣyw), wḏꜣ (verb "go, depart") and mni (mniwt "mooring, death") kept with light rewording; grg's addition reworded ("a liar, the false one (?)"); ḥtp now also "peace (noun; m ḥtp 'in peace')", which the colophon uses and the known entry lacked, beside the ḥtp-loaf.
- in, wdnw, iwi, n · __broaden__ · minor · Known entries did not cover this part's use · Added: in "also 'to, for' (?), the preposition n written with the reed (in kꜣ n 'for the ka of', dedicating a copy)"; wdnw "also the infinitive of wdn, to offer, make offerings (verb)"; iwi "also iw pw, 'it has come (to its end)', closing a copied book (colophon formula)"; n "also 'by', naming the agent after a passive participle or an infinitive (ir n N 'made by N')" (l. 182, and n pr-ꜥꜣ at l. 160) and "also 'from' (?), after a verb of departing" (l. 180, flagged doubtful in the unit).
- Not broadened (the known entry covers the use): kꜣ (ka, bull and the particle kꜣ are all in it), ꜥm (swallow and know), mtw (narrative of the past, with its (?)), sḫr (fell, and sḫrw "matters"), ny (nw after a singular), tw (tw·f "him" after an infinitive), sr, rḫ, nb (owner), ḫpr (ḫpr m + infinitive).

### Changes: units
- U6 (w66) · i, n · minor · mḥ "filled" (?) was in l but lost in i, which ran "with a wreath (?)" · i "decked (?) with a wreath (?) of every flower about his neck"; the note says that "decked" renders mḥ "filled (with)" (?).
- U8 (w96) · i · style · "with a team of horses" added "of horses", which ḥtr does not say · i "with a team (of horses)".
- U52 (w553) · i · style · i used the transliteration "ḥtp-loaves", the only diacritic word in an `i` of parts 01–09 · i "hetep-loaves" (Moldenke's "hetep-bread"; the l keeps "offering-loaves").

### Re-read of units.json against packet.md: checked, no change
- All 53 units read in full with every word's signs, roles, tr and morph. The sign order matches the packet (gen.py copies it, the build compares it). Readings agree with Moldenke, or the note says why not (the scribal slips w17, w155, w223, w230, w271, w292, w361, w475, as pass 1 listed). Rubric notes match the flags.
- Grammar labels checked: wn·in (+ ·tw / ·st / noun) + ḥr + infinitive; iw·f ḥr sḏm narrative; the Third Future iw·i r sḏm·f (U16); the conjunctive mtw (U7, flagged; U18 after imi); iw + sḏm·f of circumstance (U35); auxiliary i.irt as relative (U16, doubtful); the stative (U3 rd, U10 ꜥnḫ·kwi); the impersonal ·tw with the seated king (U4, U14, U29, U30, U32); wꜥ n as indefinite article.
- Gaps U24 (l. 168) and U50 (l. 185): as pass 1 found; nothing to add.

### Refused / not changed
- U10 i "though wronged (?) by you" against l "wronged(?) · against(?)-you": the clause is doubtful in l, i and note; any English that keeps r "against" literally makes no sense. Left for the owner below.
- U23 i "flew off": "off" adds no sense the Egyptian lacks (the splinter flies from the tree being cut); kept.
- U43 i "Then he departed (?)": "then" for the narrative iw·f is the usage of parts 01–08; kept.
- U30 l "sat · on · making" (ḥr rendered "on" where other units write "(was) …ing"): ḥms has no ḥr of its own here, so the ḥr belongs to the infinitive irt; the l is literal and readable; kept.

### For the owner
- U46 in kꜣ n "for (?) the ka of" against Moldenke's "by" (pass 1's major change; the gloss now broadens `in` to match; the owner may prefer the lemma n).
- U10 ḫbꜣ·tw r·t: i "wronged (?) by you" versus the literal "against you"; the clause is unclear.
