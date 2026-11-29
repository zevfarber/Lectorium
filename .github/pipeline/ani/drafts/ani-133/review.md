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

## Pass 2

I re-read all 34 units (numbered as in Pass 1) against the packet, the established file, conventions.md, the model and the published parts, and checked every gloss.json entry against the text, the grammar and the packet's Budge spellings. Sign codes and order are untouched. After editing, these checks pass by script:
- both files load;
- the sign sequence equals the established file's (1071 glyphs);
- every `q` indexes its word exactly, and every unsplit word carries the established q;
- morph `g` covers every glyph once;
- no det has a tr, and no other role has an empty one;
- there are no `s`/`t` fields;
- every `ln` matches its first word's line;
- the 6 restored glyphs (the N35 of n in U11, the five signs of sḏmt·n·f in U22) match the established file;
- rubric flags match the established file word by word, except nt in U28 (kept, see Refused).

Every morph lemma is in known-lemmas.json or gloss.json. gloss.json has no key the units do not use, no new key that is already known, and every `__broaden__` key is a known lemma whose value begins with the known entry, copied whole, + " · " (checked by script). Each broadening adds a sense the known entry lacks, so none is dropped. sḏm·w (U26 ir·w) is a known key, so it needs no entry. U24 now uses the known key nṯri (see below), which adds no gloss key.

### Changes — units.json
- U33 · glyph role/tr, n · minor · In mꜣꜣ·n·tw·f, X1 and Z7 (the tw of the passive) were coded suff "·t" / "w". tw is not a suffix pronoun. The house codes the tw of sḏm·tw·f as phon t + phon w in all 54 published places. · Now X1 phon t, Z7 phon w. The note names "the tw of the passive" and says that i gives the sḏm·n·f as the resulting state ('he is seen').
- U24 · morph, n · minor · nṯr 'divine', the predicate of an adjectival sentence, had the lemma nṯr. Its glossary entry is only 'god', so the morph gloss would contradict l and i. · The lemma is now the known nṯri ('to be divine … nṯry, divine'). The note says that this is the adjective-verb, with its y not written.
- U31 · n, morph · minor · Three problems:
  - im·k irt was called "the negative imperative". With a suffix, imi is the negative verb 'you are not to …', as the known imi entry has it.
  - irt was called the negatival complement without comment. For iri that form is usually ir, and the t is the infinitive's spelling.
  - Budge's maat ('show') for the eye + t was not mentioned.

  What was done:
  - The note is corrected and says all three things.
  - m 'or (?)' now has an occurrence gloss ("or (?) (here taken as linking two nouns; sense uncertain)"), so that the glossary's 'in, from' does not contradict l.
- U15 · l, i, n · minor · ip was rendered 'allot', which is Budge's 'apportioned' and not in the lemma ('count, reckon, assess'). l had a passive ("be-allotted"), but the note makes ip an infinitive after r. · l is now "so-that · assessing(?) · food(?) · his" and i is "so that his food (?) may be assessed". The note says "ip 'count, assess', the infinitive after r … its subject is not written, so i gives it as a passive".
- U20 · n · minor · irty departs from Budge's maa (packet w175), and the note did not say so. · Added "(Budge reads maa here; the two eyes with no sickle or vulture write irty)".
- U30 · n · minor · The note glossed mꜣꜣ as 'sees' / 'Ra sees him', but l and i have 'will see'. · Now "'will see', the sḏm·f looking to the outcome of the rite like sqdd·f", and "'Ra will see him'".
- U7 · n · minor · "(Budge takes it as a causative, 'make to devour')" implied that sꜥm is not a causative. It is the causative of ꜥm in form. · Now "the causative of ꜥm in form, though not in sense (Budge renders it as a causative …)".
- U7 · l · style · "(of)-your-booth(?)" did not follow the word order (ibw·k). · Now "(of)-booth(?) · your".
- U22 · l · style · "not · repeated(?)" did not match the n + sḏm·f the note names, or i's "nor repeat". · Now "not · repeats(?)".
- U22 · n · style · In štꜣ, the chick w was listed without saying it is not read. · Added "(not read)".
- U27 · l · style · Two problems: "washed" for twr is Budge's word for swꜥb, and i has "cleansed"; "and-with" showed an unwritten "and" (cf. pass 1, U17). · Now "purified · cleansed · with · natron · (and)-with · incense".
- U24 · n, i · style · Three problems:
  - m-m: the arm was listed without saying it is not read.
  - "ḥtp is the offering-table with t and p, the raised arms kꜣ with a stroke" ran two words together.
  - i "what he desires" did not match l "what-he-loves".

  What was done: added "(not read)"; the note now reads "…; kꜣ is the raised arms with a stroke"; i is now "with what he loves".
- U18 · i · style · A vocative without "O" ("Osiris, scribe Ani, true of voice: may you wake"). The house vocative is "O Osiris Ani" (015-b, 015-c, 074), as in U20 here. · Now "O Osiris, scribe Ani, true of voice, may you wake, …".
- U8 · n · style · wiꜣ was described as "the boat with the boat classifier". · Now "the chick w, the reed i, the vulture ꜣ and the boat classifier".
- U29 · n · style · Same fault: "the boat with a stroke". · Now "with the boat classifier and a stroke".
- U10 · n · style · iwt·k "the chick w (not read)", but the chick is coded comp w, the complement of iw, and it is read. · Now "the chick w as complement of iw".
- U3 · n · style · sḏfꜣw "a noun from sḏfꜣ" had no form label. · Now "the passive participle of sḏfꜣ …, plural and used as a noun".
- U26 · n · style · ir·w had no form label. · Now "the passive sḏm·f, with the w the passive sometimes shows" (as in U14).
- U11, U21 (ḥꜣ, sr), U26 (š), U28 (mḥtt) · morph gloss · style · The occurrence glosses carried Budge's English ('splendours', 'colour', 'a stone plaque') or phrasing pinned to the passage ("naming something the image bears of the sun-disk"). · Rewritten in the same terms as the broadened entries below. Budge's wording stays in the notes, where it is attributed. Where the sense rests on Budge alone (ḥꜣ, sr), the gloss says "taken from Budge".
- about · style · "it asks that the Osiris Ani share his voyage …" took the statements as wishes, which is Budge's 'May he …'. The units render them as statements. · Now "it says that the Osiris Ani shares his voyage, sees and hears what is right, and keeps the secrets he has seen".

### Changes — gloss.json
- hꜣy · minor · The entry still gave the interjection 'hey!' that pass 1 removed, and "Budge: ḥai, hai", but the packet has hai both times (w103, w213). · Now "hꜣy — cries of joy, jubilation (noun; Budge: hai)".
- sḏfꜣ · minor · Two problems: "causative 4-lit." misnames the class (s + the 3-lit. root ḏfꜣ, i.e. causative 3-lit.); "(?)" and "sense doubtful" described this passage, not the verb. · Now "to provide, supply, endow (verb, causative 3-lit.; from the root of ḏfꜣw 'provisions'; Budge: set'efau)". The doubt stays in U3.
- bqsw · style · "not otherwise known, taken from its pillar classifier" described this writing. · Now "spine, backbone (?) (noun m.; sense doubtful; Budge: beqsu)".
- ibw · minor · "as of purification (?) … sense doubtful" doubted a known word (the booth, or tent of purification). The doubt belongs to this line. · Now "booth, tent, shelter; the tent of purification of the embalmers (noun m.; Budge: àbu)". U7 keeps its (?).
- swꜥb, siqr · style · "stative swꜥb·ṯi" and "infinitive siqr" were pinned to the line. siqr had no verb class. · Removed. siqr is now "causative 3-lit. of iqr 'be excellent'". Budge's spellings seāb / seàqer are added from the packet.
- wpw-ḥr · style · "wpw 'apart'" is an invented gloss. · Now "from wpi 'part, separate' + ḥr 'face'".
- __broaden__ nwḥ · style · "the rope of the sun's bark" was pinned. · Now "· also rope, cord, tow-rope (noun m.; plural nwḥw)".
- __broaden__ ḥꜣ · minor · Two problems: "sense guessed from the context" was pinned; 'turn back, come back' is in fact Budge's 'cometh back'. · Now "· also a verb written with the head as classifier, perhaps 'turn back, come back' (?) (verb; sense uncertain, taken from Budge: ḥa)".
- __broaden__ sr · minor · Two problems: 'arrange' is Budge's 'arranging'; "the first sign uncertain" described this writing. · Now "· a third word, of uncertain reading, perhaps 'set in order' (?) (verb; sense taken from Budge: seru)".
- __broaden__ š · minor · The entry carried Budge's 'colour'. · Now "· also an unidentified word written with the pool sign (?) (reading and sense unknown; Budge: śe)".
- __broaden__ smꜣw · minor · "something borne by an image of the sun-disk" was pinned. · Now "· also a second word, sense unknown (?) (noun; written with the sign smꜣ; Budge: samau)".
- __broaden__ mḥtt · minor · "a vessel or plaque on which an image is drawn" was pinned, and 'plaque' is Budge's. · Now "· a second word of the same spelling: a vessel (?) (noun f.; written with a jar as classifier; sense unknown; Budge: meḥtet)".

### Refused
- U28 nt without the rubric flag: kept as pass 1 left it.
  - The established file's own note on w275 says "Rubric true for the sickle onward only", and the section note says the overline breaks "over the N35 + X1 marked '(sic)'". The established flag is word-level, and it cannot express a break inside Budge's word.
  - The build does not compare rubric flags. hooks.py `assemble` copies `rubric` from the units, and `validate` / `words_checks` check signs, q, morph, roles and tr only.
  - U28's note already says that nt stands in a break of the overline and is not marked red.
- U26 ir·w with the known key sḏm·w: kept. The key is known (the house verb-form entry), so it needs no gloss entry.
- tp-ꜥ 'formerly' in the gloss: kept. The temporal use is part of the compound, and it does not contradict U4.
- ·sn O34 suff "·z", and O34 tr z in general: house coding (52 of 61 ·sn). Kept.
- U2 psḏt W24 det, U3 ḫr U15 det, U32 sꜣw·sn U15 det: unexplained signs coded det, as in pass 1's refusals and the house. Kept.
- U4 rr·f V10 tr r: the established code is approximate. The note says so, and the known rr entry covers the verb. Kept.
- U30 sqdd·f 'he will sail' as a geminated sḏm·f: as in 015-d (house). Kept.
- U13 "The papyrus writes hꜣy with walking legs …; read hꜣy": a wrong classifier, which the convention corrects in the reading. Pass 1's test of hꜣi stands. Kept.
- All other pass-1 decisions and refusals were re-examined and stand. Budge-isms: none in l, i, about or part. I re-checked by script triumph/saith/homage/thee/thou/thy/behold/netherworld/divine boat/hail/cometh/tarry/motionless/apportion/allot/jaw-bone/splendour/urertu/prince/distinguished.
