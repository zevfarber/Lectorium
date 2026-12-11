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

# Pass 2

Reviewer pass 2: a full new pass over units.json (39 units, 281 words) and a check of gloss.json. All edits were made by script: scripts/pass2_units.py, pass2_morphgloss.py, pass2_unit4note.py (units.json) and pass2_gloss.py (gloss.json). Sign codes and their order are unchanged (asserted in the script, and selfcheck.py: 1011 = packet = established, no errors). Validation (hooks.assemble + r3lib.common_checks + hooks.validate with the real gloss.json, run in python without building) reports 0 errors and 0 warnings.

## Pass 1's major changes: verified
- unit 4 nst (w26): upheld. Maspero's first reading is nâsît. W11 is the g-sign in its common use, and the form is approx. Reading it as a form of the seat-sign, marked (?), is defensible; ipt has no support in the signs. Only the morph gloss was made general (below).
- unit 38 nfw (w278): upheld. Maspero's nifou agrees with Ani's house lemma nfw for the sail + w writing, and the note gives ṯꜣw as the alternative.
- unit 25 nftft "creeping (?)": upheld for l/i (Maspero 'ramper', marked as doubtful). But the note had not been changed (see below).

## Changes: units
- unit 25 · n · minor · The note still read "m nftft 'in leaping'", which contradicts pass 1's l/i "creeping (?)". · Now "'in creeping (?)'".
- unit 10 · n · minor · The note quoted "iw ẖnw m sgr" after the reading had become sgrw. · Now "m sgrw".
- unit 26 (w220) · morph lemma · minor · šmw·s 'its goer' was given the lemma šmw, which in Ani is 'waters' (a different word). House practice gives a participle its verb's lemma (šms in unit 3, ir in unit 9). · lemma šm, morph gloss "one who goes, traveller (participle)". The šmw gloss entry is removed.
- unit 17 · n · minor · "the private hall of the palace where the king died": the text does not say where the king died. · Now "the private apartments of the palace" (Maspero's sense).
- unit 16 · n · minor · ii·f after ti sw was called a sḏm·f "for an action going on" with no comment. Since sw already gives the subject, the repeated ·f is unusual (pass 1 had noted this but left it). · The note now says "is taken as a sḏm·f … the repeated ·f is unusual, and the construction is not certain (?)". l/i are unchanged, because the sense 'he was coming back' is not in doubt.
- unit 34 · n · minor · ḥḏ·n·i was explained as "'I made daybreak'", but ḥḏ 'be bright, dawn' is intransitive. · Now "literally 'I dawned'".
- unit 22 · l/i · minor · l had "was-called · to · one · there", an English passive with "to" left hanging, while the note explains tw as the impersonal 'one called'. i "one of them was called" dropped the n 'to'. · l "one-called · to · one · there"; i "and someone called to one of them." (matches the note's last sentence).
- unit 4 · n · minor · mꜣꜥ-ḫrw after "ḥmt nswt S-n-wsrt" was given to Senwosret alone, but in the title string it may belong to the queen. The note was also over the 1600-character warning limit (1828). · Now "here of Senwosret (or of the queen)". The note is trimmed to 1584 characters with no loss of content: the sign descriptions are shortened and the repeated "said Senwosret" is dropped.
- unit 4 (w26) · morph gloss · style · "seat (here the women's quarters of the palace, Maspero; doubtful)" → "seat; here perhaps the queen's quarters (?)".
- units 4, 5, 7, 10, 11, 13, 17, 18, 20, 23, 31, 34 · morph gloss · minor · 16 words had no morph gloss, so their lemma's combined glossary entry (several senses, "· a second word …") would be shown under the word: iw ×4, wr ×2, nfrw, ꜥr ×2, rḫ ×2, ḥr ×2, nht, ḫpi, ·ti. · Each is now given its sense in this word: iw 'opens a statement (particle; not translated)', wrt/wrty 'great', nfrw "Neferu (a princess's name; 'beauty')", ꜥr 'go up, ascend' (unit 7) / 'approach, draw near (?)' (unit 23), rḫ 'know', ḥr 'on, upon' / 'on (with an infinitive: the progressive)', nht 'the Sycamore (a place)', ḫpi 'meet, come upon', ·ti 'it (stative ending, feminine or dual subject)'.
- unit 24 · i · style · "my arms flew apart" is not in sš 'spread' (the note says "fall open"). · "my arms spread open".
- unit 13 · i · style · "an army, a great one" → "a large army" (ꜥšꜣ 'numerous' is a plain adjective after its noun).

## Changes: glossary
gloss.json now has exactly one entry for each of the 184 distinct morph lemmas in units.json (asserted by the script). Removed (unused): ipt, sgr, ṯꜣw, šmw. Added: nst, sgrw, nfw. Every entry was checked. 156 were rewritten (most for style or precision, for example "old perfective" → "stative", the house term, and Ani's wording for sḏm·n·f, sḏm·tw·f, ·kwi). 28 were kept as written. The substantive errors in the Sonnet glossary:
- sfḫ · major · given as "loosen, release (verb)"; it is the numeral 'seven' (unit 6). · "seven (numeral)".
- ti · major · given as "ending of the old perfective"; in ti sw (units 15, 16) it is the particle. · "particle that opens a statement, with a dependent pronoun as subject".
- ·w · major · given as "ending of the old perfective/passive 3rd pl., or plural ending"; in ẖnm·w it is the 3rd m. sg. stative ending (as the note and Ani say). · corrected.
- sḥr · major · given as "counsel, plan, manner (noun)"; the word is the verb 'remove, make far' (unit 8). · corrected.
- ir · major · given as "if, as for (particle)" first; all three uses here are iri 'do, make' (participle, infinitive). · "to do, make (verb; lemma iri …)", as Ani.
- r-sy · major · given as "a moment, a short while"; it is the adverb 'exceedingly' (unit 19). · corrected.
- msyt · major · given as "evening (?)"; it is 'supper, evening meal' (unit 36; Maspero 'le repas du soir'). · corrected.
- ꜥ-ẖnwty · major · given as "palace attendants, companions of the inner chamber (title)"; in unit 17 it is a place, 'the inner chamber'. · corrected.
- sšmw · major · given as "cause to be known, guide, tidings"; it is 'conduct, course of affairs'. · corrected.
- qꜣ-nfrw · major · given as "Ka-nefru (personal name … a princess)"; it is a place (Maspero: the town of Amenemhat I's pyramid), and the house form is Qa-neferu. · corrected; nfrw now also carries the name Neferu.
- ẖnmt-swt · major · given as the pyramid town of Amenemhat I; Maspero (and the unit note) has the pyramid of Senwosret I. · corrected, with the transparent meaning marked (?).
- snfrw · major · given as "place name … 'the beauty'"; it is King Snefru (iw snfrw 'the Island of Snefru'). · corrected.
- sḥtp-ib-rꜥ · minor · the name was translated "'Satisfied is the heart of Re'", but s- is the causative. · "'he who satisfies the heart of Ra'" (as the note).
- nftft · minor · "leap, bound, flee": senses that pass 1 rejected. · "a doubled verb of movement, perhaps to creep, crawl (?)".
- nfꜥ · minor · "hasten" was invented. · removed.
- hꜣb · minor · "hꜣb 'messenger' (noun)" was invented. · removed.
- tꜣ · minor · a stray remark about tꜣw 'wind'. · removed.
- ist · minor · "behold" (Budge-ism). · "now (particle opening a clause …)".
- ḫmt · minor · "(numeral; f. ḫmt)" and a "(?)" on the verb. · two words of the same spelling, three / think, no (?).
- mꜣꜥ-ḫrw · minor · "deceased". · "true of voice, vindicated (epithet; said of the dead)".
- ḫpi, dg, smꜣ, iw, n, ꜥr, wꜣw, gꜣw, mꜣꜥty, nht · minor · senses brought in line with the units (ḫpi 'meet'; dg 'hide (?)', not 'look, see'; ꜥr also 'approach (?)'; n without the genitive, which is lemma ny; mꜣꜥty spelled Maati as in say; gꜣw marked as a town (?), and the 'narrowness' sense, which belongs to another word, is dropped).
- sꜣb, sḏꜣwty, smsw, stp-sꜣ, sṯtyw · minor · unsupported etymologies ("protection-by-guard", "from sms 'be old'", "treasurer") were removed, or marked (?) (sṯtyw 'those of Setjet').
- The "(?)" was removed where the word and its sense are not in doubt (sin, ḫꜣwy, imytw, bꜣt, ḥꜣꜥyt) and kept where they are (ḏꜣḏꜣwt, ꜣmw, nst in context, tr 'greet', nftft, dg, wꜣw, mꜣꜥty, ꜥḏ, gꜣw, ꜥr 'approach').

## Findings considered and refused
- unit 33 ꜥḏ with Aa8 phon "ꜥḏ" vs unit 1 Aa8 log "ḏꜣḏꜣ": the same code with two values. Refused to change: both are approx codings of one unidentified printed form, each reading rests on Maspero and is marked (?), and the unit 33 note says it is the same form.
- unit 19 "Was it a moment? He made great haste (?)": the placement of (?) was left as pass 1 decided.
- unit 30 i "There is life after him": adds "There is" to a bare phrase. Kept, because it is real English and the note says the words are given bare.
- unit 12 l "wailing (?)" vs i "lamentation (?)": both mark the same doubt. Left.
- Double reed M17 M17 with tr "i","i" for reading y (mry·f, ity, šnyt, wnnyw, ḫntyt, ḥꜣꜥyt, msyt): kept. This is per-glyph tr, consistent through the part.
- The say lines were checked against the classroom rule and the house names (Sinuhe, Senwosret, Amenemhat, Sehetepibre, Snefru, Tjemehu, Tjehenu, Qa-neferu, Neferu, Khenemet-sut, Gau, Maati, Nehet). No changes.
- Echo check: no l/i wording was found that rests on anything but the grammar and Maspero's sense. The two i changes above were made for accuracy, not because of an echo.

Counts (pass 2): major 12 (all in the glossary), minor 20 (units 9, counting the morph-gloss batch as one; glossary 11, counting each listed bullet as one), style 3 (units).
Validation: hooks.assemble + common_checks + hooks.validate → 0 errors, 0 warnings; selfcheck.py → no errors.
