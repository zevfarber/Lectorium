# Pass 1

Reviewer pass 1 on units.json (39 units, 281 words). All edits were made by script to units.json in place. Sign codes and their order are unchanged. Afterwards scripts/selfcheck.py passes (1011 signs = packet = established), and hooks.assemble + hooks.validate (stub glossary) and r3lib.words_checks report 0 errors and 0 warnings.
NB: scripts/units_text.py and words.spec (the drafter's build sources) now lag units.json. Do not rebuild units.json with build.py without carrying these changes over.

## Changes

- unit 4 (w26) · reading/glyphs/morph/say/l/i/n · major · The draft read ipt 'harem' against Maspero's printed reading nâsît, and gave the first sign (printed like the jar-stand g, coded W11) the value "ip", which this sign never has. This looked like a reading recalled from outside rather than one built from the signs. · Now read with Maspero: nst 'seat', W11 log tr "nst" (taken as a form of the seat sign), X1 comp t, Z4 and O1 det, say `neset`, lemma nst (the same lemma as Ani's nst 'seat, throne'), with a gloss saying that Maspero takes it as the women's quarters. l is "the-king's · seat (?)" and i is "a servant of the royal quarters (?)". The note explains why ipt is not followed.
- unit 38 (w278) · reading/tr/morph/say/n · major · The draft read ṯꜣw against Maspero's nifou. The only reason given was the packet's end note, which is a summary line and not a reading of the signs. P5 + w + strokes fits nfw just as well, and Ani's house lemma nfw 'breath, wind' already describes this very writing. · Now nfw: P5 tr "nfw", say `nefu`, lemma nfw. The ṯꜣw gloss is removed. The note now gives Maspero's reading and says why ṯꜣw is not preferred. l/i ("by a west wind") are unchanged.
- unit 25 (w206) · l/i/n · major · nftft was rendered "leaping" / "at a run". The grammar gives only a reduplicated verb of movement, classified by legs, and Maspero has 'ramper'. "Leaping" was not supported by the signs or the check, and may echo a modern rendering. · l is now "in · creeping (?)" and i is "I took myself off, creeping along (?), to look for a place to hide,". The note says the sense is uncertain and that Maspero's sense is followed.
- unit 24 · n · minor · The note said "Three short clauses, each with its verb first", but in sdꜣ ḫr the subject comes first. · Note corrected: the first two clauses are sḏm·f + noun subject; the third is subject + ḫr, best taken as a stative with no ending written.
- unit 10 (w74) · reading/morph/say/n · minor · This decides the drafter's "written-but-unread w" question for sgr. The w here is the ending of the noun sgrw 'silence'. Ani's own glossary has sgr (verb) and the noun sgrw, so this w is read, not unread. · reading sgrw, say `segeru`, lemma sgrw. The note now explains the ending.
- unit 31 (w236) · glyph role · minor · In nmi·n·i, N35 was phon n before U33 = nm, which counts the n twice. House practice elsewhere (sṯtyw, ḥswt, sp, sꜣḥ) treats a consonant written before a multiliteral as a complement. · N35 is now comp. The note says so.
- unit 1 (w7) · glyph role/n · minor · Aa8 writes the whole stem ḏꜣḏꜣ as a word-sign, so phon was the wrong role. The note also said the code gives nothing. In fact Aa8, the canal sign, is the word-sign for a word for 'estate', which agrees with Maspero's sense. · Role changed to log. The note now says the code agrees with Maspero's sense, keeps the (?), and says the printed form is uncertain.
- unit 4 · n · minor · The note said "Maspero takes it as Senwosret's pyramid-town", but Maspero's French is "la pyramide de Sanouosrît Ier". · Now "the name of the pyramid of Senwosret I".
- unit 22 · n · minor · "A messenger calls one of the king's sons aside" adds a messenger and "aside", and narrows "children" to sons. None of this is in the text. · Now "Someone calls to one of the king's children."
- unit 3 · n · minor · The note gave W24 the value "in" without comment. Maspero's noukou shows the pot's usual value nw. · The note now says W24 usually reads nw (as Maspero reads it) and here writes the in of ink.
- unit 2 · n · minor · The list of king-first groups named ipt-nswt. · Changed to nst nswt.
- units 1, 11, 12, 13, 14, 16, 17, 19, 21, 24, 26, 28, 31, 33, 34, 37 · morph gloss · minor · The drafter's list of lemma clashes with Ani missed many lemmas whose first Ani sense is a different word: tꜣ (Ani: 'be hot'), rwty (Ani: 'outside'), pꜥt (Ani: 'flame'), sbi (Ani: 'go'), sꜣ (Ani: 'protection'), hꜣb (Ani: 'be harmed', explicitly "not send"), ḏrw (Ani: 'side'), sin (Ani: 'rub'), psḫ (Ani: 'loosen'), šmw (Ani: 'waters'), kꜣi (Ani: 'cry out'), mꜣꜥty (Ani: 'righteous one'), ꜥḏ (Ani: 'cut'), sḫt (Ani: 'blaspheme'), ḥḏ (Ani: 'damage'), hrw (Ani: 'terror'), sꜣḥ (Ani: 'toe / Orion'), gꜣw (Ani: 'lack'). · Each now has a morph gloss in the drafter's style: land / double door, gate / the elite / send / son / send / limit, end / hasten / be split, torn / traveller / think, intend / Maati (?) / edge, border (?) / field / be bright, set out at dawn / day / approach, reach / Gau. The glossary writer still needs combined entries for all of these, in addition to the drafter's list.
- unit 21 (w173) · say · minor · `wenenyu` broke the house pattern for -yw (sṯtyw `Setjetiu`, wpwtyw `wepwetiu`, imyw `imiu`). · Now `weneniu`.
- unit 32 (w244) · say · minor · say was `Senefru`, but the note says "Said Snefru", and the house gives kings their settled modern form (Senwosret, Amenemhat). · Now `Snefru`.
- unit 32 · l · style · "came-to-land" in l replaced the literal verb smꜣ 'join'. · Now "joined (came-to-land) · I". i is unchanged.
- unit 30 · i · style · "said to myself" added words the Egyptian does not have. · Now "and I did not say, 'There is life after him.'"
- unit 33 · i · style · "the fields" was plural for singular sḫt. · Now "the field".

## Drafter's doubtful points: decisions

- ṯꜣw vs nfw: nfw. See the change at unit 38.
- Written-but-unread w (sgr, ḫtm·ti, bik, ist, šmt): house rule. Where the w is an ending the grammar recognises in that word (the noun ending of sgrw), it is read and enters the reading. Where it is only orthographic (ḫtm·ti before the stative ending; the old spelling b-i-w-k of bik; ist written with w at a line end; šmt with w after the legs), it keeps role phon, tr "w" and stays out of the reading, and the note says it is written and not read. That is the drafter's present treatment, and it matches the Ani misprint rule (glyphs show the print, reading gives the word). The w is not moved into the readings (no biwk, istw, šmtw, ḫtmw·ti).
- U33 as nm in nmi·n·i: kept. Maspero reads nomaî, and N35 … G17 frames a sign with the value nm. The code is a shape approximation, and the note says so. Only the role of N35 is fixed (see changes).
- ipt: replaced by Maspero's nst. See the change at unit 4.
- ḏꜣḏꜣwt: kept with (?). The code Aa8 agrees with Maspero's sense. See the change at unit 1.
- Lemma clashes with Ani: decided by morph glosses. See the change above, which extends the drafter's list.
- D36 for the giving arm in rdit (w137, w165, w212), tr "di": kept. It is a well-known type and hieratic substitution, and the note says the arm is printed for the giving arm. D21 tr "r" in iry-pꜥt / iryt-pꜥt is kept; the note explains it.
- The nfꜥ + n·i join as nfꜥ·n·i: kept. Maspero's footnote (PR "seule donne une forme correcte", PB lacks n·i) supports a sḏm·n·f, even though his Glossaire glosses nai as 'à moi'. With wi as the object, the dative reading would leave no subject. The note states the disagreement.
- rꜣ-wꜣt·i (A1 as ·i): kept. The note gives footnote 4 correctly, and the alternative "on the road".

## Findings considered and refused

- unit 0 G5 in smr as det (unread): refused to change. The sign is unidentified and not read, and the note says so. det with empty tr is the safe role.
- unit 7 ꜥr as sḏm·f: refused. The note already gives the infinitive as the alternative.
- unit 8 i "taken up" vs l "taken-far": refused. "up" comes from r pt; the note explains sḥr 'make far'.
- unit 9 the X1 after D4 in ir: refused. The note uses the misprint formula ("The print writes ir-t; read ir") and marks it unexplained.
- unit 12 pꜥt "the nobles" vs Maspero "les hommes": refused. It is consistent with unit 0 and the note gives Maspero's sense. ꜣmw stays "wailing (?)": no word can be identified, and nothing is invented.
- unit 13 iw grt + ist rf stacked particles at the start of the new section: refused. It is unusual but grammatical as written, and the unit cut is sensible.
- unit 16 ti sw ḥm ii·f, with ii·f called "a sḏm·f … for an action going on": the label is loose, since a stative or the construction with ·f repeating the subject is unusual after ti sw. But Maspero reads the same ("il alla"), and no better analysis can be made from the signs. Left as is. The ḥm particle under rule 5b (N41 G1 D36) is kept with (?).
- unit 19 placement of "(?)" in i ("He made great haste (?)" when the doubt is in "in sp"): refused as style only. The note makes the doubt clear.
- unit 23 iw·i m ꜥr wꜣw: kept with (?). No grammar-based alternative is better.
- unit 26 r irt wꜣt šmw·s: kept with (?). The footnote statement matches the packet (no version adopted).
- unit 31 mꜣꜥty as the name "Maati (?)" vs Maspero "les deux côtés": refused to change. The dual form and the man classifier do not decide it, and the note gives both readings and marks the doubt.
- unit 35 tr·n·f "greeted (?)": refused. It is between Maspero's 'interpeller' and the lexical 'respect', and it is marked (?).
- unit 37 n gꜣw vs ngꜣw: kept. It follows Maspero, and the note gives the alternative.
- unit 38 imntt with an unread G1: kept. The note marks it (?).
- unit 20 "The Falcon flew off": checked for echo. It follows the grammar (bik + sḏm·f ꜥḫ·f) and the classifier, so it is kept.
- Manuscript and footnote statements (units 0, 12, 19, 21, 22, 25, 26, 27, 31, 33, 34, 35, 38) were checked against the packet: PR to pn on p. 3 l. 2, PB from nis; fn 5 p. 2 l. 9 (PA fragment P); fn 1 at mšꜥ; fn 5 p. 3 (PR l. 28); fn 8 (no version adopted); fn 10 (no mark of the past); fn 2 p. 4 (im omitted by PB); fn 4 (rꜣ-wꜣt without A1); fn 5 p. 4 (second wi omitted by PB and OC); fn 7 (nfw restored from traces); the Errata on nn ḥmw·s. All agree with the packet.
- "p": true on 4 units, and the ln values: checked. They agree with the packet.

Counts: major 3, minor 11 (counting the gloss batch as one), style 3.
