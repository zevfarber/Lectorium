# Review — ani-133

## Pass 1

Units are numbered from 0 in the order of `sentences`. I checked all 34 units and all 324 packet words against the packet, the established file, conventions.md, the LOG's "readings to watch", the model and the published parts. Every word was also compared by script with every published word (all `ani-*.json`) that has the same sign sequence (reading, roles, tr, lemma) and with every published word of the same reading (say). The only sign-for-sign difference is ṯs (U5): the house reads the same group ṯsw (026-030b). Here it is the imperative, with the coil not read, so it is kept (see Refused). I did not change any sign code or the order of the signs. After editing, all of these checks pass by script:
- the JSON loads;
- the concatenated sign sequence equals the established file's (1071 glyphs);
- every `q` indexes its word's glyphs exactly. Unsplit words carry the established q. Words without q are single signs or words the established file prints without a layout;
- morph `g` covers every glyph of every word exactly once;
- every det has an empty tr, and no other role has an empty one;
- there are no `s`/`t` fields;
- the `ln` of every unit matches the line of its first word;
- every restored glyph matches the established file: the N35 of n in U11, and all five signs of sḏmt·n·f in U22. Both notes say they are restored.

Rubric flags match the established file word by word, with one deliberate exception: nt in U28 (see Changes). Every rubric unit says in its note that it is red, and says which words are black. Every join and split is stated in its note:
- joins: tp-ꜥ, mꜣꜣ·n·sn, ḏd·n, wpw-ḥr;
- splits: ṯs | tw, di | n·f, nfr | wy, ir | n·k (twice), mꜣꜣ | sw, ḥr | nb, and mḥtt | nt mꜣwt.

There are no major findings. The changes are 9 minor and 12 style.

### Changes
- U30 · glyph tr · minor · In sqdd·f the folded cloth S29 had tr "z". z is the bolt O34 only (conventions), and every other S29 in this part has s. · tr is now s.
- U14 · reading, say, glyph role/tr, morph, n · minor · di·w coded the plural strokes Z2 as phon w. No published part codes Z2 as a sound sign, and the address of Spell 125 (U36) codes this same group D37 Z2 as di with the strokes as det. · Now reading di, say di, Z2 det with empty tr, and morph rdi [0, 1]. The note now says the strokes are coded as a classifier as in 125-address, and are perhaps the w that the passive sometimes shows (Budge: ṭāu). The passive reading "is given" is unchanged.
- U13, U23 · l, i, n · minor · hꜣy had two problems:
  - In U13 it was "jubilation", which is also U23's word for hnw.
  - In U23 it was "Hey!", which is out of the register (conventions: lightly formal), and the lemma was one word in two senses.

  Both are now "cries of joy" (U13 l "cries-of-joy · at · tow-ropes · your", i "… and cries of joy at your tow-ropes!"; U23 l "cries-of-joy · jubilation · for …", i "Cries of joy and jubilation for the Osiris Ani, true of voice!"). U23's note now calls it the word of line 9, here with its right classifier, an exclamation without a verb. Glossary: the key hꜣy stays. Its sense is now the noun 'cries of joy, jubilation' in both places, not the interjection 'hey!'.
- U24 · n · minor · The note read "m wiꜣ n nw", but no n is written between wiꜣ and nw (packet w224–w225). · Now "m wiꜣ nw … no n is written, the direct genitive."
- U28 · rubric (nt), n, l · minor · Two problems:
  - When the drafter split N35 + X1 off nematu as nt, it kept rubric true. The established file's own note says "Rubric true for the sickle onward only", and the overline breaks over these two signs. The unit's note also said "perhaps not in red", which contradicted the flag.
  - i ("a new bowl (?)") passed over nt without saying so.

  What was done:
  - The rubric flag on nt is removed. The note now says nt stands in a break of the overline and is not marked red, and its opening sentence names nt with rꜥ as the black words.
  - l is now "of(?)".
  - The note now says that i takes mḥtt nt mꜣwt as "a new mḥtt".
- U16 · i, n · minor · Three problems:
  - i left out sp, though l had "(at)-the-time(?)".
  - wḏꜣ had no form label.
  - The feminine nt after the masculine tpy was not explained.

  What was done:
  - i is now "is sound, at the time (?), in that body, …".
  - The note labels wḏꜣ as the stative after its noun subject, ending not written.
  - The note now says nt is either loose writing or agrees in sense with ẖt.
- U19 · n · minor · n with a sḏm·f was labelled "'he does not …'" with no qualification. In the classical grammar n sḏm·f denies the past. · The note now says so. It says the general 'does not' is a choice in these promises, and that a future 'will not' is possible since D35 also writes nn. i is unchanged.
- U22 · n, l, i · minor · n ḏd·n N was labelled "'has not …'". In the classical grammar n sḏm·n·f is the negation of the present and general, 'does not, cannot'. That reading also suits the keeping of secrets. 'Has not' is Budge's tense ('hath not said'). · The note is corrected and names Budge's past. l is now "not · tells", and i is now "does not tell what he has seen, nor repeat (?) what he has heard". The note also says that the second clause has n + nm with no n of the sḏm·n·f.
- U27 · n · minor · swꜥb·ṯi / twr·ṯi were taken only as the 3rd feminine, agreeing with pt. But ·ṯi with the tethering rope is first of all the 2nd-person ending, and "you being purified …" of the officiant fits the rite. · The 3rd feminine is kept. The note now gives the 2nd person as possible. Also style: the reed in twr is now said to be not read.
- U13, U23, U8, U20, U29, U33 · say · style · These say forms did not follow the published parts:
  - hꜣy (×2) was "hai"; the house has "hay" (017-a, 018-b);
  - ḥꜥy was "hai"; it is now "hay", on the pattern of ḥꜣyw "hayu";
  - nꜥyw was "naiu"; it is now "nayu", like imyw "imyu" and wpyw "wepyu";
  - irty was "irti"; it is now "irty", like tpy "tepy" and itrty "iterty";
  - mry·k was "merik"; the house has "meryek" (017-f);
  - mꜣꜣ·n·tw·f was "maaentuf"; the house has "maaentuef" (017-f).
- U26 · l · style · l had "?(Budge: colour)", which put Budge's English into l. · Now "(word-not-known)". The note still gives Budge's śe 'colour'.
- U33 · l · style · l had "is-seen", but the note names the passive sḏm·n·f, "he has been seen". · l is now "has-been-seen · he". i is unchanged.
- U12 · n · style · "with the chick w and two strokes y …, not read" made the read w sound unread. · Now "the strokes are not read".
- U31 · n · style · irt was "the form of iri that follows it". · Now named as the negatival complement, the term the known imi entry uses.
- U4 · n · style · The note gave only one way to divide tp-ꜥ wr rr·f. · Added the other division: tp-ꜥ wr 'before the Great One', with rr·f as its own clause.
- U3 · n · style · ḫr had no form label. · Added "a sḏm·f with its subject after it".
- U6 · n · style · The note gave Budge's maāu for nfw without saying why it departs from him. · Added that the sail with its complement w writes nfw, and that the signs do not show Budge's maāu.
- U8 · n · style · The note called wiꜣ the object, but l has "(in)-the-bark". · The note now gives both: object ('sail the bark') or place ('in the bark').
- U17 · l · style · "and-in" showed "and" as if it were written. · Now "(and)-in".
- about · style · "he will go in the necropolis as Ra's messenger": the text says he is seen there (mꜣꜣ·n·tw·f). · Now "he will be seen in the necropolis …".

### Refused
- ḏdt with U28 (U1, U26) read ḏ, not S43 mdt. The established decision codes the first sign U28 ("house: t' sign"). The house reads U28 D46 X1 as ḏdt in 15 published places (001-a, 017-a, 023-024, 029…, 125-introduction, 147-a…). Kept.
- W24 coded det in psḏt (U2) and ḏꜣḏꜣt (U26). By the 015-d rule, an unread phonogram should be phon. But the house codes the same unexplained pot as det in ḏꜣḏꜣt (001-a U8) and in sqdt (015-c), and the notes say it is not explained. Kept.
- U2 m-ḫt·f: the seated god and stroke before ·f are coded det. They add no sound, and the note says they are out of place. Kept.
- U4 ḫꜥt·sn with the flail S45 read ꜥ. The established code is S45 approx, and the reading takes the rod as a cursive arm. This is the same "code what is printed, read what is meant" practice as U15 for the arm (015-d). The note calls the word doubtful and gives Budge's χut-sen. Kept.
- U5 ṯs (house ṯsw for the same signs): ṯs tw is the imperative 'raise yourself', and the note says the coil is not read. Kept.
- U11 sdꜣw with X4 phon d: house coding (015-b dgꜣ, X4 phon d). The note says the sign may be the hand. Kept.
- U13 "The papyrus writes hꜣy with walking legs …; read hꜣy". I tested hꜣi 'go down' as written ("descent on your tow-ropes"). It gives no sense in a dawn hymn. Budge prints (sic) over the legs, and the same word stands in line 17 with the right classifier. Only one reading fits, so the formula is right. Kept.
- U14 mꜣꜣ·n·sn joined from Budge's maa en sen, with D4 det / U1 phon mꜣ: identical to the house mꜣꜣ coding. Kept.
- U17 wḏꜣ 'proceed' after U16's wḏꜣ 'be sound': both senses are in the known entry, and the note says the other verb is taken. Kept.
- U20 nfr | wy (Budge's one neferiu): the admirative with the inverted y-w spelling is explained. Kept.
- U20, U7 mꜣꜥt coded U1 comp + U15 phon mꜣꜥ: the house codes the sickle + plinth this way (017-c, 018-introduction, weighing). Kept.
- U21 ḥꜣ 'turn back (?)' and sr 'set in order (?)', and U15 ḏꜥr, wrrt, r, ip and psḥ: all are called doubtful in the notes, with (?) in l and i. I found no reading the signs support better. Kept.
- U26 ir·w as passive sḏm·f with w: the house codes ir·w so (001-b U30, 026-030b U11). Kept. ḥr ḏꜣḏꜣt 'for the Council' is kept as written.
- U28 rdi·ṯi with U15 tr di: the house's U15 is its code for the flat arm in Budge's type, and the note says the giving arm is meant. Kept.
- U31 m 'or (?)': l carries (?), and the note says the sense is not sure. Kept.
- U32 sꜣw·sn ḥr ḥrw·sn "keep watch over their faces": the English is close to Budge only because it is the literal words. The note says the idiom is uncertain. Kept.
- U7 bqsw 'spine (?)' and ibw 'booth (?)': called doubtful, with Budge's readings given. Kept.
- Budge-isms: none in l, i, about, part or titleEn. I checked by script for triumph/saith/homage/thee/thou/thy/behold/netherworld/divine boat/hail/double/cycle/splendour/distinguished/motionless/tarry/cometh/arranging/apportion/jaw-bone/devour/prince/urertu. House renderings agree with the published parts: "the Osiris (the scribe) Ani", "true of voice", "the necropolis", "(Twice.)", the say forms Osiris/Ra/Horus/Nu/Nut/Iunu.
- Glossary, for the glosser: this pass adds, renames and removes no lemma key. The 13 new keys are ꜣbd, sḏfꜣ, tp-ꜥ, bqsw, ibw, nꜥi, nmnm, sdꜣ, hꜣy, psḥ, swꜥb, siqr and wpw-ḥr; tp-ꜥ 'before' is distinct from the known tpy-ꜥ 'forebear'. sḏm·w is no longer used in U14 but is still used in U26. Known senses this part needs, already covered by the known entries:
  - ·ti, 3rd feminine;
  - imi, negative 'do not';
  - ḫnty, pigment;
  - nm, 'repeat (?)'.

  Known senses this part lacks: sn 'smell', smꜣw, nwḥ 'tow-rope', ꜥnḫ 'ear', ḥꜣ (verb), sr 'set in order', ḥpt 'oar', mḥ 'cubit', š (unidentified word), mḥtt (vessel).
