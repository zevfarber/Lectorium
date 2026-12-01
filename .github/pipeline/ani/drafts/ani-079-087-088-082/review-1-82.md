# Review 1 — Spells 87, 88, 82 (spec_C w197–w258, spec_D w259–w401, top.py)

Build: `python3 build.py spec_C.py spec_D.py` OK (C 12 units / 62 words, D 26 units / 145 words); `python3 check.py spec_C.py spec_D.py` problems 0.
Counts: 2 major, 15 minor, 6 style.

## Changes

- top.py · about · **major** · The about said Sata "is born, grows old and is renewed" ("grows old" is not in the text: it is ꜣw rnpwt "long of years", renewed, young again). It said Ptah's form is "eating and drinking in the god's own way and counted among the great gods", and the spell says neither (the speaker is reckoned heir of Geb and bull of those in Heliopolis). It said Sobek "seizes": that rests on the doubtful m ꜥwꜣy. · Rewrote the sentence on 87/88/82 from what the units say: Sata long of years, lying down, born, renewed, young; Sobek dwelling in terror and lord of bowing in Sekhem; Ptah fed and clothed, refusing what is unclean, tongue of Ptah and throat of Hathor, heir of Geb, bull of those in Heliopolis. Spell 79 text untouched.
- 9 (D, w307–w310) · l / i / n · **major** · sḫm·i m t·sn was rendered "I have power through their bread". sḫm m is the idiom "have power over", and the published lemma gloss gives it (sḫm m "have power over"). · l "have-power · I · over · their-bread"; i "I live, and I have power over their bread;" the note now names the idiom and cites Budge's "obtain power from" as a check. The closing sentence now matches it.
- 0 (C, w197–w200) · i · minor · The i was "[Spell for] taking the form of Sata." No rꜣ n is written. The published precedent for a title with no rꜣ n (Spell 86, ani-086-077 #1) is "Taking the form of a swallow.", and spec_D already follows it ("Taking the form of Ptah."). "[Spell for]" appears only where Budge restores rꜣ n (Spell 78). · i "Taking the form of Sata." The note still says that Budge supplies "[Chapter of]".
- 5 (C, w225–w228) · i · minor · same · "Taking the form of Sobek."
- 2, 7 (C) · p · style · `p: True` was set on the first speech unit after ḏd in. Published parts (086-077 #3, #30) and spec_D do not set p there. · Removed.
- 2 (C) · l · style · "lying-down · being-born" did not match the participles the note and i give. · "who-lies-down · who-is-born".
- BROADEN ꜥwꜣ (C) · minor · It called the final sign "the arm-like classifier of force". The packet describes it as the low flat sign with a tab, coded U15. The glossary entry should not describe a sign that is not on the page. · Reworded: "written with the lasso wꜣ, the chick w and two reeds y; m ꜥwꜣy 'by robbery'".
- 11 (C, w253–w258) · n · minor · It said ksnw is written "with a stroke in place of the legs and plural strokes". w256 has one stroke (Z1) and no Z2. · "with a single stroke in place of the legs and the plural strokes".
- 11 (C) · n · minor · "now names himself in the third person as its lord" (the lord of the crocodile?) misread the sentence, which repeats "lord of bowing in Sekhem". · "says the same of himself in the third person, under his own name".
- 14, 17 (D) · reading · minor · spec_D read Atum as `tm`. spec_A (w14) and the published parts (ani-015-a, 017-b, 023-024) read `itm` from the same t + U15 spelling. · TM reading → `itm`; notes now say "m itm … the reed i of the name is not written".
- 2 (D, w268) · say · minor · The say for ꜥm·(i) was `am`. Published bracketed-suffix readings say the supplied suffix (dmḏ·n·(i) → demedjeni). · `ami`.
- 2 (D) · n · minor · The note gave the Z11 spelling of ꜥm "as in Spell 30B". It is Spell 26 (ani-026-030b #3, nn ꜥmw·i). · "as in Spell 26".
- 5 (D, w286–w289) · n · minor · The note labelled n qq·i as "n sḏm·f, 'I do not eat'" without saying that n sḏm·f is also, and primarily, past negation. · The note now says it denies an act, is taken here in the general sense, and can be read as past "I have not eaten" (Budge). The i is unchanged.
- 10 (D) · n · style · It said Hathor's face ḥr is "written inside the name". Budge sets it beside the enclosure (q 0-1). · "with the face ḥr beside it".
- 14 (D, w341) · n · minor · The note called dmḏ·i "a sḏm·f without an object" yet rendered it passively, "I am joined together". · The note now says it is either the passive sḏm·f ("I am joined together") or the active with the object understood ("I gather (myself) together").
- 17 (D, w357) · n · minor · U28 was called "the tether ḏ". U28 is the fire-drill (ḏꜣ). · "the fire-drill (U28, approximate), here for ḏ".
- 19 (D, w367) · n · minor · sd tpw was labelled "the passive or the stative". A stative cannot stand before its noun subject like this. · "the passive sḏm·f … (a stative would follow its subject)".
- 19 (D) · n · minor · The last sentence was garbled ("the terror of a god is the terror of the earth-god's enemies"), and r·f was not marked as ambiguous. · Added that r·f may be the particle "then" (as in line 5). Replaced the closing sentence with: who is broken and who "he" is are not said, and the sentence is doubtful.
- 20 (D, w373), 21 (D, w377) · roles · minor · ·tw was coded `s:·t s:w`. Published sḏm·tw·f is `p:t p:w` (54 of 54 occurrences). · Changed to `p:t p:w`.
- 20 (D, w374) · roles · style · In ꜥnnw the chick after the pot nw was `p:w`. spec_C's ksnw codes the w after nw as `c:w`. · `c:w`.
- 23 (D, w388) · n · style · The note gave no verb form for wꜣḥ. · "a sḏm·f with the noun subject imyw iwnw and its object at the end".
- 25 (D) · l · minor · l had "for · millions", but the reading and note give "a million" (ḥḥ). · "for · a-million".
- HINTS nhp (D) · style · The hint was specific to this passage ("here a participle"). · "(verb; the participle nhp 'protector' (?); doubtful; Budge: nehep)".

## Considered and refused

- **Sobek or "a crocodile" in the title (w228).** Kept Sobek. The word is s-b-(i)-k with the crocodile on a shrine (I4), which is the god's name (published sbk, ani-017-c #22, ani-125-address #69). The common noun "crocodile" is msḥ, which the speech uses (w235, w239). The note already gives Budge's "a crocodile". top.py "of Sobek" is consistent with this.
- **"[Spell for] taking the form of …" for all titles.** The brief cites it as the published form. The published form where rꜣ n is not written is "Taking the form of a swallow." (Spell 86), so that form is followed and spec_C and spec_D now agree. See the change above.
- **ngg·n·i (w276) has tr g on signs coded N29 (q).** Kept. The packet describes trapezoids with an inner mark, unlike the plain q of qq (w289, w293, w312), which matches the jar-stand g. The published Negeg-wer (Spells 54, 59) is ngg. The note says why the signs are read g.
- **sbk (w228): the reed is `p:i` but not in the reading.** Kept. It is a written sign, not a classifier, and the note says it is not read.
- **mꜣ·kwi (w221): the two oblique strokes Z4 are coded det.** They might write the y of mꜣwi, but the 078-a spelling has no such strokes and nothing settles it. Left alone.
- **ḫm (w258) under lemma sḫm.** Kept. The known lemma ḫm is "not to know", a different word. The BROADEN on sḫm and the note give both readings (ḫm as the short name, or a dropped s).
- **ksnw with the pot nw (w250, w256).** Kept as read. Published ksw (Spell 86) has no nw. The note says the nw is unexpected.
- **m ꜥwꜣy "by robbery" (w241–w242), and i "carried off (my prey)".** "As a robber" (m of predication) is also possible, but the note already marks the sense as doubtful. "Carried off" is within the sense of ini "fetch". No change.
- **ꜥnḫ·kwi r·f m-m rḫ·sn nṯrw ꜣḫw (D 8).** Other constructions are possible (for example rḫw "acquaintances"), but none is clearly better. The unit is already marked doubtful and gives Budge's reading.
- **imꜣ (w316) against imy.** The note already gives both readings and calls it doubtful. Kept.
- **ḥb wr (w284–w285) as "the great festival".** The seated-god classifier on wr supports "the Great One", as the note says. Kept.
- **pw ḥsw (w290–w291), with pw first.** The note flags it as doubtful. Kept.
- **ḥnqt (w271): the note does not say that n is unwritten.** The reading supplies it, as the published ḥnqt (ani-124, ani-125-address) does. Not worth a change.
- **ḏd in N: "the infinitive" (D) against "the verb 'say'" (C).** Both are true. Published notes vary. No change.
- **Budge-isms, rubric, restored signs.** No Budge-isms in l or i. Rubric: Spell 87 and 88 titles are fully red and ḏd in is red with the name in black (C 0, 1, 5, 6). In Spell 82 only irt ḫprw m is red (D 0), and the notes say so. Restored signs (247,5), (376,0), (377,5), (383,2), (393,4–5) are each stated in the notes.
- **·ṯn said -tjen.** There is no V13 ·ṯn in this range, so nothing to check.
- **swri hint.** spec_B says "written with the bolt s" and spec_D "written s". These are compatible: same sense, both name the swallow wr and the classifiers. Left as they are.
