# Pass 1

Reviewer pass 1 covers units.json (59 units, 401 words, 1434 signs). Every word was checked against the packet: the signs, Maspero's transliteration and his French. All edits were made by script, in place: `scripts/pass1_review.py`. The script asserts that the sign codes and their order are unchanged. Afterwards, `scripts/selfcheck.py` reports 1434 signs in units, packet and established file alike, no self-check errors, and 0 validator errors and 0 warnings.

gloss.json was not touched.

NB: `build.py`, `words.spec` and `units_text.py` (the drafter's sources) now lag behind units.json. Do not rebuild units.json from them.

## Changes

### Major

**unit 5 (w44) ḥḏ·n · glyph roles**
- Wrong: the cobra I10 was given det and the sun N5 was given comp ḏ, which swaps the two signs' values. The note itself says "with the sun and ḏ", and sinuhe-01's ḥḏ·n·i has I10 as comp ḏ and N5 as det.
- Done: I10 is now comp, tr "ḏ". N5 is now det, tr "".

**unit 9 (w70) nmi · l, i, n, morph gloss**
- Wrong: the draft gave "the sound of lowing (?)" ('low, bellow'). That sense is neither Maspero's ('fort, puissant, en parlant de la voix') nor forced by the signs; the A2 classifier fits either sense. It reads like a remembered rendering.
- Done: rebuilt with Maspero.
  - l: "the-sound · loud (?) · of · cattle"
  - i: "I heard the loud (?) sound of cattle."
  - The note explains the grammar (adjective after its noun, then the genitive n) and keeps the verb reading as a possibility.
  - morph gloss: "loud, strong (of the voice) (?)".

**unit 27 (w193) wfꜣ·i · l, i, n, morph gloss**
- Wrong: the draft read a passive "I was not spoken against (?)". That needs a sense of wfꜣ that Maspero does not give (his is 'consentir, approuver'). The form n sḏm·f with the suffix ·i is most simply active.
- Done:
  - l: "not · consented (?) · I"
  - i: "I had not consented (?);"
  - The note names the form (n sḏm·f, negative of the past) and keeps the passive as an alternative.
  - morph gloss: "consent, agree (?)".

**unit 56 (w382–389) · l, i, n**
- Wrong: the draft had "he does not know (?) the end of his name". This is ungrammatical: in ḫmt rn·f pḥwy, the suffixed noun rn·f cannot be followed by a genitive that it governs. It also departs from Maspero without a reason.
- Done: rebuilt with Maspero's 'celui qui ignore son nom' as the object of 'fights'.
  - l: "fights · he · the-one-not-knowing (?) · his-name · the-end (?) · not · spares · he · not · remnant"
  - i: "He fights the one who does not know (?) his name; at the end (?) he does not spare, and there is no remnant."
  - The note gives the alternative for pḥwy (the object put first, "the rear he does not spare") and says why "the end of his name" is excluded.

### Minor

- **unit 6 · l.** l had "parched (?)" for nḏꜣ·kwi, but i and the note have "gasping (?)" (Maspero 'râler'). "parched" belongs to ḫm·w in unit 7. Changed l to "gasping (?) · I".
- **units 13 (two words), 29, 31, 37 · ḫꜣst / ḫꜣswt glyph roles.** The draft had N25 log "ḫꜣs" with X1 phon t. sinuhe-01 (published) has N25 log "ḫꜣst" with X1 comp t. Brought into line with sinuhe-01.
- **units 21, 37 (ẖnw), 16 (ṯnw), 48 (ꜥnw) · glyph roles.** The draft made N35 a complement and the pot W24 the phonogram. But the n belongs to no earlier sign (F32 is ẖ, V13 is ṯ, D36 is ꜥ), so N35 is the phonogram, and W24 (nw) repeats n together with w. This is the reading of sinuhe-01's ẖnw. Now N35 is phon n and W24 is comp nw. snnw (unit 34) is correctly analysed and was left alone (T22 sn, N35 comp, W24 nw).
- **unit 39 (w288) nḫt · glyph role.** N35 was comp, but M3 writes ḫt and not n, so N35 is the word's own n. Changed to phon.
- **unit 22 · n.** The drafter's speaker reading is upheld (see Decisions). The note now gives the reason: the clause takes up the question's own word ḫprt, as a reply does, and unit 23 continues with Sinuhe speaking. The alternative (Amunenshi still speaking) is kept.
- **unit 27 · n.** The note on psg 'spit' did not mention Maspero's sense. Added: Maspero gives 'mordre, piquer', but the spitting classifier points to 'spit'.
- **unit 28 · i.** "no word of abuse" turned ṯs ḥwrw 'a wretch's saying' into abuse. Changed to "I heard no word of a wretch, …".
- **units 30 (w228), 56 (w383) · morph gloss.** The lemma ḫm carries two words in this part: 'be parched (?)' in unit 7 and 'not know' here. These two had no morph gloss, so the combined glossary entry would have shown. Both now carry the 'not know' sense.
- **unit 36 · l, i.** hꜣt 'going down' (Maspero 'descendre') was "coming-down" in l and "coming in" in i, which is a different sense. Changed:
  - l: "going-out · going-down"
  - i: "going out and going down are as he commands."
- **unit 38 · i.** i had n·f twice ("reported to him that what had been ordained for him"), but the Egyptian has one n·f. The note reads it as 'ordained for him'. Changed i to "he would report that what had been ordained for him had come about." ("would" gives the repeated action the note describes.)
- **unit 41 · l, i.** l rendered the collective rꜣ-pḏtyw as "upon · the-Bowmen", which renders a word not taken as a preposition, while rꜣ-ḏꜣw got no such word.
  - l is now "the-Bowmen" for the one word.
  - i keeps "going down against the Bowmen", with the doubt marked on "raiders (?)".
- **unit 44 · n.** The note said iꜥ-ḥr means 'punish' "as one might say a man washes his anger away on an enemy". That explanation has no source. Replaced with: Maspero's sense; how the phrase comes to mean it is not clear.
- **units 52, 53 · n.** Unit 52 said Maspero's n. 3 gives "another word from the Ramesseum papyrus" without saying for what. The footnote concerns ṯꜣ·f (packet: p. 8 l. 7 fn 3). The call is now noted in unit 52, and the content in unit 53.

### Style

- **unit 50 · i.** "lets no idleness sit about his heart" rendered ḥmsw twice. Now "he allows no sitting idle (?) about his heart."
- **unit 19 · n.** rmṯ: added "the m not written".
- **unit 1 · i.** "I gave the road to my feet" was l-English in i; the note already explains the idiom. Now "I set off on foot, going north." l is unchanged.

Counts: major 4, minor 13 (each batch counted once), style 3.

## Lemmas changed

No lemma spelling was changed. Sense changes the glossary must follow:
- **nmi** (unit 9): 'loud, strong (of the voice) (?)', an adjective (Maspero). It replaces the draft's 'to low, bellow'. The glossary still needs it as a second word beside nmi 'travel'.
- **wfꜣ** (unit 27): 'consent, agree (?)' (Maspero 'consentir, approuver'). This is not 'speak against'.
- **ḫm**: two words. 'be parched (?)' (unit 7). 'not know, be ignorant of' (units 30, 56; m ḫmt·f 'without him').

## Decisions on the drafter's open points

- **ṯnw vs Retenu (w118).** Kept as ṯnw "Tjenu (?)". The print has no r, and Maspero reads Tonou. Rule 5b corrects a reading only where the signs or the sense force it, and here neither does: "Upper Tjenu" reads as a land name without help. The note already says that this may be the land called Retenu (Rṯnw) elsewhere. If a later part prints Rṯnw for the same land, that part's note should point back here. The house name Rṯnw "Retenu" stays reserved for a writing with r.
- **ꜥmw-nnši (w114).** Reading ꜥmw-nnši, said and rendered "Amunenshi". The signs begin with the arm ꜥ (D36), so conventions.md's Imw-nnši does not match the print. The house English name is unchanged. Suggest that conventions.md list the name as ꜥmw-nnši (said Amunenshi).
- **Speaker at w156–169.** Upheld as Sinuhe's answer. The reasons are now in the unit 22 note. The clause repeats the question's word ḫprt, as an answer does. The unmarked change of speaker is followed by ḏd·n·i swt m iwms, "but I spoke in pretence (?)": Sinuhe states the fact, then gives a guarded account. Amunenshi continuing is kept as the alternative.
- **Hard passages.**
  - Upheld with their (?): pꜣ as the past auxiliary (w80; the note gives Maspero's demonstrative); ṯs·n as n sḏm·n·f (w308–309); rꜣ-pḏtyw / rꜣ-ḏꜣw as Maspero's collectives; iwms "pretence (?)"; tf as Maspero's slip; nḥmn "surely (?)"; iꜣm (M1) "graciousness (?)"; ṯꜣi for G47; ꜣbt "to the attack (?)"; mꜥṯn; swnw; ḥs "went (?)"; ꜣd "fled (?)"; wꜥrt·i with A1 as ·i.
  - Changed: nmi (unit 9), wfꜣ (unit 27) and w382–389 (unit 56). See Major.
  - ḫr in unit 6: kept as the verb 'fall' (the falling-man classifier). The note gives Maspero's particle reading.
- **Joins and splits.** The w33 split (mꜣꜣ + wi), the w308+309 join (ṯs·n), and dd·n·f left unsplit are all upheld. Their q values were checked: each covers its glyphs once.
- **Episode marks.** "p" on units 0, 6, 13, 20 and 32 is upheld. ln values were checked against the packet for all 59 units, and all agree.

## Findings considered and refused

- **unit 14 qdm vs unit 18 qd: W24.** In qdm the pot is phon nw (not read); in qd it is det. The two treatments differ, but both are notes on an unexplained sign, and each note says what it does. Not changed.
- **say sꜣ·f "saf" (unit 33) vs sinuhe-01 "saef".** sinuhe-01 is itself inconsistent ("saef" beside "er-saf", "ahakwi"), and "saf" follows the rule (ꜣ → a; no e is needed next to a vowel). Not changed.
- **unit 24 i "that army" for mšꜥ pn.** pn points back to the army already named in the last part, and English uses "that" for this. Not changed.
- **unit 46 i "no escape (?)" for nn pḥwy.** The note explains it ('hind part, end': the fleeing man has no way out), and the doubt is marked. Not changed.
- **unit 32 r·i.** Left in l as "(r·i ?)" and out of i. No grammatical reading fits better, and the note says so.
- **unit 11 mw: the three N35 as log + det det.** This is the usual way to code the water sign written as three ripples. Not changed.
- **unit 16 G17 as comp before the ripples in ꜥmw-nnši.** It is the m of mw written before it. Kept.
- **The M17 M17 = y convention, D36 for the giving arm, and spelling-only w (swt, wḏ·f, ṯs·n, spyt, nḥmn).** These are house practice from sinuhe-01. Kept.
- **unit 17 "You will be well with me" for the adjectival nfr tw.** A future rendering of a present adjectival sentence is acceptable in a promise, and the note names the construction. Kept.
- **Episode mark at unit 16 rather than unit 20.** The drafter's choice puts the mark at the dialogue, which is reasonable. Kept.
- **Echo check of the other l/i.** No other wording was found that rests on anything but the grammar and Maspero's sense.

# Pass 2

Reviewer pass 2 makes a second full pass over units.json (59 units, 401 words, 1434 signs) and checks every entry of gloss.json (147 entries and 9 "__broaden__" entries from the Sonnet glosser). The checks were against the packet (Maspero's transliteration and French) and the grammar. All edits were made by script:
- `scripts/pass2_units.py` edits units.json.
- `scripts/pass2_gloss.py` writes gloss.json.

Sign codes and their order are unchanged, as the script asserts. selfcheck.py reports 1434 signs in units, packet and established file alike, and no errors. The real validator was run in memory with the real gloss.json, with nothing built (hooks.assemble + r3lib.common_checks + hooks.validate, with the 5 new signs stubbed as in selfcheck.py). It reports 0 errors and 0 warnings, and 221 glossary entries for 221 lemmas. No unit has a word without a morph gloss whose glossary entry has more than one sense.

## Pass 1's changes: verified
- unit 5 ḥḏ·n roles, unit 9 nmi, unit 27 wfꜣ, unit 56: all upheld. In unit 27 a second error was found (see below).
- ḫꜣst roles, ẖnw / ṯnw / ꜥnw / nḫt N35 roles: upheld. They agree with sinuhe-01 (sṯtyw, imntt, ḫr, ḥḏ·n·i were also compared).

## Changes: units
- **unit 27 · l, i, n · minor.**
  - Wrong: n psg·n·f wi was rendered as a past, "no one had spat at me". But n sḏm·n·f is the general present (house rule from Ani Spell 175). Everywhere else in this part it is rendered that way: units 22, 43, 45, 47, 48, 50, 53, 56.
  - Done:
    - l: "not · spits · he · at-me"
    - i: "no one spits at me."
    - The note now names the form and says "no one spits at me".
- **unit 47 · n, morph gloss of rdi · minor.**
  - Wrong: dd·n·f was explained as "the form of rdi for a lasting or repeated action". That describes the doubled (imperfective) stem, which is not used in the sḏm·n·f.
  - Done: the note now says that dd is taken with Maspero as rdi, that a doubled writing in the sḏm·n·f is unusual, and that the reading is not certain (?). The morph gloss is "to give (verb); here written dd with the two arms (?)".
- **unit 5 · l, i · minor.**
  - Wrong: l and i had "Kem-wer", while say, the note and the house (the Ani glossary) have "Kem-ur".
  - Done: changed to "Kem-ur".
- **units 2, 9, 14, 22, 28, 29, 32, 33, 34, 39, 40, 46, 54 and others · morph gloss · minor (counted once).**
  - Wrong: these words had no morph gloss, and their lemma's glossary entry now has several senses (the glosser's broadenings and those added in pass 2). The build shows the whole entry under a word that has no morph gloss, so these words would have shown every sense.
  - Done: each word now carries its own sense (75 morph glosses):
    - sḏm·n·f ×42: the 33 positive uses get 'marking a completed action'. The 9 uses after the negation n get 'the general present (he does not …, he cannot …)'. The script asserts which ones follow the negation.
    - m ×14: the preposition.
    - r ×8: 'to …'. In unit 14 the first r is 'from (after a verb of leaving) (?)', as l has it. In unit 32 r·i is 'here unclear (?)'.
    - nn ×6: 'there is not'.
    - grt ×2: 'indeed'.
    - ḫrw: 'voice, sound'.
    - rꜣ: 'mouth'.
- **unit 35 · l · style.**
  - Wrong: "effective · of-command" rendered two words (wḏt mdw, a direct genitive) as one.
  - Done: l is now "effective · of-ordering · of-words".

Counts (units): major 0, minor 4, style 1.

## Changes: glossary
gloss.json now has exactly one entry for each of the 147 lemmas in units.json that are not in known-lemmas.json, and no extra keys (the script asserts this). 43 entries were rewritten and 104 were kept as the glosser wrote them. "__broaden__" now has 17 entries. Each one is the old known-lemmas entry whole + " · " + the new sense (the script builds them that way). Of these, 9 are the glosser's, some rewritten, and 8 are new.

Outright errors in the Sonnet glossary: 15 (5 major, 10 minor). There were also 8 missing broadenings.

### Major
- **wfꜣ.** The glosser had "to speak against, slander (?)", the sense that pass 1 rejected. Now "to consent, agree (?) (Maspero 'consentir, approuver')", as unit 27 and pass 1's list have it.
- **ṯs.** Two errors:
  - "ṯs·n 'they marshal'" misreads the form. The n is the n of the sḏm·n·f after the negation, and the subject is ḫrwyw·f.
  - "ṯs ḥwrw 'a word of abuse'" contradicts unit 28, which pass 1 changed to 'a wretch's saying'.
  - Now: "to tie, raise, lift up; of troops, to marshal (?) · a second word: saying, utterance (noun m.)".
- **ẖr.** The first sense was given as "before". ẖr is 'under; with', and 'before' belongs only to the compound ẖr-ḥꜣt (Ani: "under; also carrying, holding"). Corrected.
- **qdm.** The entry added "qdm also 'east'", a sense this text and Maspero do not give. Removed. The entry is now a place name with Maspero's Qâdoumâ.
- **ḫrw (broaden).** "ḫrw nmi 'the sound of lowing'" contradicts pass 1's nmi. Now "· sound (of animals)".

### Minor
- **pf.** "f. pft" is an invented form. The feminine is tf (Ani: "fem. tf").
- **fḫ.** "(3-lit.)" is wrong: fḫ has two radicals. Also "fḫ r 'leave (from)'" is now marked (?).
- **ḏꜣw.** "compare ḏꜣi 'plunder'" is invented: ḏꜣi in this work is 'cross'. Removed.
- **mꜣꜣ.** "reduplicated form of mꜣ 'see'" is an unsupported derivation. Now "to see, look at (verb)", as Ani.
- **wḥm.** The example "wḥm·n·f ꜥ 'he does not strike twice'" left out the negation, and both senses were pinned to lines. Now "to repeat; to report (verb; wḥm ꜥ 'repeat the arm', strike a second blow)".
- **ṯnw.** "ṯnw ḥry" is the wrong form: the text has ṯnw ḥryt. The doubt about the reading (Tjenu (?), perhaps Retenu) was added, as in unit 16.
- **ḥwrw.** "a word of abuse" contradicts unit 28. Now "wretch, a poor or base man".
- **ꜣb.** Maspero's transliteration was misquoted ("iabouit"; the packet has abouît). Corrected.
- **r (broaden).** "than (after a verb of preference)" restricts the comparative r wrongly. Now "than, more than (in comparisons)". 'from' is marked (?).
- **km-wr.** The glosser had "Kem-wer". The house form is Kem-ur (Ani; the say here). Unit 5 l and i were changed with it.

### Unsupported or pinned (minor or style)
- **mꜥṯn.** "a word known only from this text" has no source. Removed.
- **bꜣw.** "plural of bꜣ 'ba'" is now "plural in form; related to bꜣ", as in Ani.
- **m (broaden).** "m m 'in what?'" is not in the text. Now "a second word of the same spelling: what? (mi m, ḥr-m)".
- **ꜥḥꜥ (broaden).** The new sense was pinned to unit 45's line. Rewritten in general form: ꜥḥꜥ·n 'then' · 'stand firm' (ꜥḥꜥ ib).
- **sš (broaden).** The example was pinned to a line. Now "with the walking legs, to pass, go by (Maspero 'passer')".
- **hꜣi.** The sense "to attack" was pinned to unit 51 and is not used in the units. Now "to go down, descend (also against an enemy)".
- **ḫrwy.** The gloss "fallen one" was taken from Maspero's 'tombants' as if it were a meaning. Now "enemy (… Maspero 'les tombants, les ennemis')".
- **mwt.** "(noun f.)": the gender is dropped. Now "death (the infinitive of mwt 'die', used as a noun)".
- **pꜣ.** Two parts were pinned to the line: "here as a participle" and "Maspero's reading here". Both made general, with (?) kept on the verb.
- **Style only:**
  - The doubled or misplaced labels were tidied in ḫdi, ḥryt, iꜣkw, ptn (Maspero's Belbeis (?)), inb, tf, sḫmt, kmt, rꜣ, wḏꜣ, ḫsf, ḥs, ꜥḥꜣw, sꜣꜣt (the (?) dropped), ntf, iꜥi, rwi, swnw, išst, nḫt, ꜥmw-nnši, ḥꜣ, pḥwy and ḫm.
  - ḫm keeps pass 1's two words: 'be parched (?)' · 'not know'.

### Broadenings added (known entries that did not cover this part's use)
- **nmi:** · a second word: loud, strong (of the voice) (?). This is pass 1's change, which the glosser had not carried over.
- **dmi:** · a second word: to touch, reach (verb). Unit 2.
- **snḏ:** · fear (noun m.). Units 3 and 31.
- **nn:** · a second word: this (demonstrative pronoun, standing alone). Units 7, 18 and 20.
- **sꜣ:** · a second word: back (noun m.). Units 47 and 48.
- **ḥry:** · upper (of a land or region). Unit 16.
- **iw:** · opens a clause of circumstance ('while …'). Unit 37.
- **sḏm·n·f:** · after the negation n, the general present. 9 units.

Counts (glossary): major 5; minor 10 outright errors + 8 missing broadenings + 9 unsupported or pinned entries; style 24 entries.

## Findings considered and refused
- **unit 19 l "for-me" vs note "about me" (mtr wi).** Both are possible senses of mtr with a direct object, and i "had spoken for me" is the plain sense. Not changed.
- **unit 26 i "It carried me off" for in·n·f wi.** This is a fair English rendering of 'brought me' going with the flight, and l keeps "brought". Not changed.
- **unit 35 sꜣꜣt: G1 as comp while the reading has ꜣꜣ.** sꜣꜣ is commonly written with one vulture after Aa18, so comp is defensible. It is the same practice as mꜣꜣ (comp + phon). Not changed.
- **unit 19 mtr: Z4 with tr y where the reading has r.** The drafter's note says that the strokes stand where the r should be. tr is per glyph, so it keeps the stroke's value. Pass 1 left it. Not changed.
- **unit 56 ḫmt as a participle 'the one who does not know'.** A masculine participle would not normally show t. Pass 1 rebuilt this unit with Maspero and marked it (?), and the note gives the alternatives. Left for the owner (below) rather than changed again.
- **unit 30 i "said to me" for ḏd·n·f ḫft·i 'said in front of me'.** The note gives the literal sense, and English "said to me" is the natural rendering. Not changed.
- **unit 29 n rḫ·i "I do not know" (n sḏm·f, otherwise a past).** With rḫ 'learn, know', the past negation 'I did not learn' means 'I do not know'. The l and i are right, and the note does not mislabel the form. Not changed.
- **The glosser's 104 other entries.** Each was checked against the units and the packet. They agree with the units' use and with Maspero, so they were kept as written.

## For the owner
- **unit 56 (ḫmt rn·f pḥwy …).** This is still the least certain passage of the part. Pass 1 followed Maspero ('he fights the one who does not know his name'). A participle with t is unexplained.
- **ṯnw 'Tjenu (?)' vs Retenu.** This remains open, as pass 1 left it. The glossary entry now says "perhaps the land elsewhere called Retenu (?)".
- **conventions.md.** The name list should give the Amunenshi name as ꜥmw-nnši, as pass 1 suggested. It should also add Kem-ur, Peten, Qedem and Iaku once the part publishes.
