# Review — ani-078-a

## Pass 1

Units are numbered from 0, in the order of `sentences` in units.json (U0 is the title, U43 is the last unit, "Horus ennobled me"). All edits are exact-string replacements made by `scripts/edit1.py` in `scripts/spec078a.py`. Each old string occurs once, and no sign code or sign order was changed. The file was then rebuilt with `build078a.py` and checked with `check078a.py`. The check reports 0 problems: sequence equal (1038 signs), rubric per sign equal, the 6 restored glyphs at exactly the right positions, 44 units and 279 words. I did not touch `gloss.json`.

### Changes
- U21 · reading lemma/l/i/n · major · The verb was filed as a new lemma `sḏmi` and translated "make strong (?)", following Budge's set'ami. No such verb is known. With that reading, n·i has no use and had to be rendered "me". The signs spell s-ḏ-m in full: S29, U28 read ḏ (as the note itself has it in ḏdw), and G17. sḏm n "listen to" gives the dative n·i its normal use, and the passage around it is about gods who hear (line 6) and a god who hears the truth (line 7). · Lemma is now `sḏm`. l is now "listen-they · to-me · against(?) · …" and i is "May they listen to me against (?) him who would do me harm." The note now gives this reading, says that the two reeds y and the classifiers are not explained, and keeps Budge's "make me strong" as the rejected alternative. The reading is marked doubtful. The sḏmi hint was removed.
- TOP · about · major · The about said Ani asks the great god "to let him go to Busiris". U2 translates an imperative to the god, "come, then, to Busiris", so the about contradicted the translation. It also called the falcon "a messenger of the gods", which nothing in this part supports. · The about now says the falcon is "the form of Horus and of the sun", that Ani "calls on a great god to come to Busiris and show him the ways", and that he asks that the gods of the Duat fear him and that harm be kept from him.
- U14 · n · minor · The note said irw·k is written "with no r". The signs include D21 (M17 D4 D21 G43 …), and the glyph list already tags it c:r. · The note now reads "the eye ir with r as complement".
- U28 · n · minor · The note said irw·i and irw·f "are spelled as irw·k". They have no D21. · Changed to "spelled as irw·k in line 8 but without r".
- U9 · morph lemma/n · minor · `kfi` was a new lemma key for "uncover, strip off". That duplicates the published `kfꜣ` ("to uncover, strip", kfꜣ·n·i in Spell 125) under a variant spelling. · Lemma changed to `kfꜣ`. The reading kf·i follows the signs. The note says the word is filed as kfꜣ and that no ꜣ is written here. The kfi hint was removed.
- U39 · reading/say/lemma/n · minor · The worm word was filed as a new lemma `fnt`. The word is fnṯ, and the house writes the lemma's ṯ in the reading when the sign is X1 (compare ṯni written with t). · The reading is now fnṯw, said fenetju, under lemma `fnṯ`. The note says it is written with t for ṯ, and the hint was renamed.
- U6, U17, U25, U32 · ꜥbꜣ·sn glyph role · minor · U15 was tagged as a classifier. The draft itself takes U15 as the arm ꜥ throughout this type (ꜥrwt, ḥnꜥ, mꜣꜥt, wꜥ), so in ꜥbꜣ it is a complement. · Changed to `c:ꜥ` in the shared ABA string and in U17's spelling without the vulture. The U6 and U17 notes now say "U15 for ꜥ".
- U3 · sr glyph tr/n · minor · The unidentified first sign was tagged `p:sr`. Spell 44 (published) reads the same printed group, U15 r Y1a, as sr with U15 = s and D21 = r. · Changed to `p:s p:r d`, and the note now cites Spell 44.
- U23 · n · minor · The note said that iwt·i, with t, is "the form of the sḏm·f this verb takes in wishes". Nothing supports that claim. · The note now says the word is written with t, as the infinitive is, that it is taken as a sḏm·f parallel to šm·i, and that the t is not explained.
- U40 · n · minor · The note said "the n of the first clause serves for both" but did not say that no second negative is written. Budge's "[not]" is his own supply. · The note now says this and marks the clause doubtful.
- U41 · n · minor · srwd is a causative ("make firm"), but it was rendered intransitively with no comment. The note also did not explain iw·i + verb + ·i. · The note now says the verb has no object and gives "made (myself) firm" as an alternative. It also says that iw·i followed by a suffixed verb is not the classical pattern (a stative would be expected) and that both clauses are taken as past states.
- U25 · n · minor · ḥr "so that" before snḏ was the only option given. ḥr with the infinitive is the regular construction. · The note now gives "while the gods of the Duat fear me" as a possible alternative.
- U43 · n · minor · The note announced that the next part begins "He has spoken to Rwty". "He has spoken" is Budge's "He hath spoken" put into modern English, and the reading of the name belongs to the next part's drafter. · Changed to "the next part goes on with what he says to the double lion god (Budge: Rereti (?))".
- U5, U31 · i · style · "set the fear of me abroad": "abroad" is not in the Egyptian, and iḫ + sḏm·f is a wish. · Changed to "So may you give out the fear of me, may you create the dread of me." U31 has the same wording with "he".
- U26 · i · style · "the feast (?) you give me": "give" is not written. It is Budge's "thou hast given". l has "your-feast(?) · for-me". · Changed to "when they see your feast (?) for me."
- U35 · i · style · "whose faces he has set apart": l has "distinguishes · he", a sḏm·f. · Changed to "he sets apart (?)".
- U16 · l · style · ḥry is the nisba, as the note says, but l had the bare preposition "upon". · Changed to "who-is-upon".
- U34, U39 · l · style · The relative forms qmꜣ·n did not show their relative force ("has-created"). U11 already writes "(that)-have-said". · Changed to "(whom)-has-created" and "(which)-has-created".
- U11 · n · style · The relative form ḏd·n·i after feminine mꜣꜥt: the note did not say that the agreeing t is not written. · Added.
- TOP · part · style · The earlier multi-part spell (Spell 15) gives the content after a colon. · Changed to "Spell 78 — taking the form of a divine falcon, part 1 of 3: the plea to the great god, and the spirit made before Isis and Horus (Plates 25–26)".
- say · style · Changed to match the house forms in the published parts:
  - qmꜣ·k qemak→qemaek; qmꜣ·f qemaf→qemaef; qmꜣ·n qeman→qemaen (×2) (house qemaek, qemaen)
  - rꜣ·k rak→raek; mꜣꜣ·f maaf→maaef; bꜣ·f baf→baef; irw·f iruf→iruef (house raek, maaef ×5, baef ×3, iruef)
  - s se→es (house es ×16)
  - ntyw netiu→netyu (house nety); ḥry heri→hery (house hery ×5); nṯry netjeri→netjery (×2, house netjery)

### Considered and refused
- U7 · the slip. The note opens "The papyrus writes tkm; read tkn." It is the only one-way slip in the part. Budge marks it (sic), and the published tkn (Spells 29, 125) is t-k-n with the legs, as the note says. The G17 tr stays `m` because the glyph shows what the papyrus has. No other slip qualifies: the other doubtful words (sr, rrt, ꜣfw, kf, ḥb, spd, nwd, snḫḫ) could each be read more than one way, so each is translated as it stands and marked doubtful. No change.
- U7 · im tkn twi iri nkn·i taken as a third-person "let not the one who does … approach me". A negative imperative addressed to iri nkn·i is the more regular reading, but the note already gives it. Kept.
- U6 etc. · ꜥbꜣ "fight (?)", following Budge. The signs (stela O26) are not the published sceptre spelling ꜥbꜣ "traverse (?)". The note says plainly that the sense is Budge's and doubtful, and explains why ꜥḥꜣ is not read. Kept. The glossary entry needs broadening (see below).
- U3 · rrt·k with V10 as `p:r`. The published rr (Spells 17, 133, 147) tags V10 as phon r. Consistent; kept.
- U12 · "Speak for me, then, Osiris!" matches Budge's English word for word. It is the plain translation of ḏdw n·i ir·k wsir, so it was kept.
- U13 · reading wḏb under lemma wdb. The note explains the ḏ-for-d spelling and marks it doubtful. Kept.
- U14 · mꜣꜣ with D4 as det. This is the house coding (Spells 1, 43, 74). Kept.
- U19 · nb-ꜥnḫ hyphenated with say Neb-ankh while l/i translate "the Lord of Life". The note gives Budge's Neb-ānkh as a name and says it is a title. Kept.
- U27/U34 · nw "those" under lemma `nn`. The known entry covers "also written nw … nw n X 'those of X'". Kept.
- U33 · ink pw "It is I" against Budge's "I am, in very truth". The grammar supports it. Kept.
- U37 · s as the dependent pronoun "him" under `sw`, with O34 as `p:z`. This is the house coding. Kept.
- U43 · ḫt·f n wsir taken as "his things to Osiris" (n the preposition) against Budge's genitive "the things of Osiris". Both are possible. The note names the preposition, and the about agrees. Kept.
- U0/U1 · rubric and restoration. Both units are marked rubric, and the notes say red. The restorations (rꜣ n; tkm's t and twi's A1; the flat m of qmꜣ·n in U39) are all flagged and stated in the notes. No change.
- Names and house renderings checked: Osiris, Isis, Horus, Atum, Geb, Hu, Nu, Busiris (Djedu), the Duat, the Lord to the Limit, ·tn said -ten. No mꜣꜥ-ḫrw is written in this part, and the note says so. No sp sn. No Budge-isms in l or i ("saith", "hail", "homage", "triumphant", "make the transformation", "gather together" do not occur outside attributed Budge quotations in notes).
- Unidentified and approximate signs (U15 in sr, the dmḏ sign, the nkn classifier, the ḥnty classifiers, the fear sign G54, T14/M15 in qmꜣ, F7 in šfšft) are all named as approximate or unidentified in the notes. No change.

### For the glosser (__broaden__): known lemmas used here in a sense the entry lacks
- `ꜥbꜣ` (U6, U17, U25, U32): here with the stela O26, rendered "fight (?)" after Budge. The entry has only "pass through, traverse (?)".
- `ḥnty` (U23): end, limit (of space), "the far ends of the sky" (?). The entry has only "span of time".
- `nḏ` (U24): ask, inquire (verb). The entry has only "protect".
- `dbḥ` (U24): ask for, beg (verb). The entry has only the noun "required offerings".
- `kfꜣ` (U9): now also used for kf·i without ꜣ. The sense is already covered.
- `sw` (U37): written s alone as the object "him". A note in the entry would help.

Lemma strings in units.json that are not keys in known-lemmas.json: fnṯ, nkn, snḫḫ, wnb, ḫpyw, ꜣfw (all with hints in spec078a.py).

## Pass 2


Units are numbered as in pass 1 (U0 is the title). I made the unit edits with `scripts/edit2.py`, which does exact-string replacements in `spec078a.py`. Each old string occurs once, and no sign code or sign order changed. I then rebuilt with `build078a.py`, and `check078a.py` reports 0 problems: the sequence is equal (1038 signs), the rubric is equal, the 6 restored glyphs are at the right positions, and there are 44 units and 279 words. I rewrote `gloss.json` by script (ensure_ascii=False, indent 1).

### Units: changes
- U7 · l/i/n · major · The sentence was translated as a third-person wish ("Let him who would do me harm not come near me"), with iri nkn·i as the subject of im. But im with no suffix is the negative imperative, addressed to the person spoken to. When this part wants the third person, it writes im·f (U22, "let him not come"). So the regular reading cannot be left as the footnoted alternative. · l is now "not · approach · me · O-one-who-does · harm-to-me" and i is "Do not come near me, you who would do me harm!". The note now says that iri is a vocative and that im without a suffix is the negative imperative, and it points to im·f in line 12 for contrast.
- U7 · n · minor · The note said tkn is written t-k-n with the legs "in Spells 29 and 125". The published occurrence is in Spell 58 (ani-029-027-058-059, unit 29). · Changed to "Spells 58 and 125".
- U18 · n · minor · The note said nwd is used "as in Spell 46". The published nwd is in Spell 93 (ani-044-045-046-050-093, unit 35, the phallus of Ra). · Changed to "Spell 93".
- U36 · n · minor · The note said istw is used "as in Spell 23". The published istw is in Spell 24 (ani-023-024, unit 17). · Changed to "Spell 24".
- U28 · n · minor · The note called pr·f "the infinitive of pri" without saying anything more. pri is 3ae-inf., so its infinitive is prt, and no t is written here. (iwt·f beside it does have its t.) · The note now reads "the infinitive of pri (prt) with its t not written".
- U31, U35, U38, U41 · say · style · These did not follow the house forms in the published parts: di·f dif→dief (house ×6); wnn·sn wenensen→wenenesen (house ×2); ḥnꜥ·f henaf→henaef (house; ×3, in U35, U38 and U41).

### Units: considered and refused
- U40 · "n ḫpr·n … the negative n with the sḏm·n·f, here of the past". In classical grammar n sḏm·n·f is mostly general or present and n sḏm·f is the past. But the house model renders n ir·n·i as "I have not done" throughout the declarations of Spell 125, so the label agrees with the published parts. Kept.
- U12 · "Speak for me, then, Osiris!" is the same as Budge's wording. ḏd n is more often "speak to", but here the context (the god hears the speaker's truth, and Osiris is asked to intercede) supports "for". This is the plain rendering of the grammar. Kept, as pass 1 did.
- U14 · spd·i: l has "be-keen(?)" and i has "grasp (?)". A verb of quality with a direct object is unusual. The note gives both the reading and the sense as doubtful, and the gap between l and i is the one the note explains. Kept.
- U21 · pass 1's sḏm "listen" for Budge's set'ami. I re-read the signs: S29, U28 (ḏ in this type, as in ḏdw and ḏdt), G17, then two reeds and unread classifiers. The reading is the best one available, and it is marked doubtful. Kept.
- U13 · i turns the noun "the turning (of)" into a clause ("be turned"). That is acceptable English for a passage marked doubtful. Kept.
- U4/U19 · Q1 in st is tagged log here but phon in some published parts. Both codings are in use, and the role is defensible. Kept.
- Cross-references I checked and found correct: sr (Spell 44), ṯni with t, šm·i, nb-r-ḏr (Spell 86), ḫꜥ·kwi and dmḏ with S23 (Spell 77), šfšft with the ram (Spell 17, E10), bgꜣ (Spells 15 and 17), kkw and Kher-aba (Spell 17), rr (Spells 17 and 132), nw n ꜣḫw (Spell 124), sr "announce" (Spell 15), ḥnty (Hymn to Osiris), and every "as in line N" against Budge's line numerals. I also checked the rubric and restoration statements in U0, U1, U7 and U39, the (sic) slip in U7, and the approximate or unidentified signs. No change.

### Gloss: changes
- kfi, sḏmi, fnt · keys · major · These were stale keys from before pass 1 renamed the lemmas, and fnṯ was missing. If published as they were, the glossary would carry two lemmas that units.json no longer uses and would lack a gloss for fnṯ. · I removed kfi, sḏmi and fnt and added fnṯ. The key set now equals the morph lemmas not in known-lemmas.json, computed by script: fnṯ, nkn, snḫḫ, wnb, ḫpyw, ꜣfw.
- fnṯ · entry · minor · (new) · "fnṯ — worm, snake (noun m.; plural fnṯw 'worms'; in later copies written with t; Budge: fent, fentu)". This uses Budge's fent, as in the published ꜥnḫ-f-m-fnṯw.
- ḫpyw · grammar · minor · The entry called the word a "noun pl.", but the unit takes it as a plural participle of ḫpi. · It is now "those who travel, go about (?) (plural participle used as a noun, perhaps of ḫpi …)".
- ꜣfw · format · style · The entry was not in the "lemma — meaning (grammar)" shape. · It is now "ꜣfw — to go about, walk (?) (verb, not otherwise known; reading and sense doubtful; Budge: afu, 'walk (?)')".
- nkn, wnb, snḫḫ · wording · style · Their examples were pinned to this passage (nkn·i "harm to me", irt·f). · I made the examples general (iri nkn "one who does harm"; wnbw irt) and kept Budge's forms.
- __broaden__ ꜥbꜣ · style · The added sense carried a passage-pinned example ("the gods of the Duat 'fight for' someone"). · The sense is now "also to fight (?) (verb; written with the stela as the first sign; the sense is Budge's and doubtful, perhaps for ꜥḥꜣ 'fight'; Budge: āba, 'fight')". The known entry is still copied whole.
- __broaden__ nḏ · minor · The entry gave "ask" as a sense of the same word as "protect". The unit's note treats it as a separate word of the same spelling. The example "nḏ ḏdt" was also pinned to this passage. · It is now "a second word of the same spelling: to ask, inquire (verb; nḏ ḫrt 'ask after (someone's) welfare'; with m-ꜥ 'ask from'; Budge: net', 'entreat')".
- __broaden__ dbḥ · style · The example "dbḥ Ḥw" was pinned to this passage. · It is now "also to ask for, beg, require (verb; with m-ꜥ 'from'; Budge: ṭebḥ, 'supplicate')", which agrees with the published sdbḥ "causative of dbḥ 'ask for, require'".
- __broaden__ spd · minor · The added sense, "spd·i 'I am keen'", contradicts the unit, which renders spd with an object as "grasp (?)". · It is now "also to be sharp, keen (verb of quality); of the mind, perhaps to perceive, grasp (?) (sense uncertain; Budge: seqeṭ, 'understand')".
- __broaden__ ḥnty · style · Budge's spelling was missing from the new sense. · Added "Budge: ḥenti, 'remotest parts'". Otherwise the entry is kept.
- __broaden__ sꜥḥ · minor · (new) · The known entry has only "noble; noble body, mummy; to be ennobled (stative)". This part uses sꜥḥ as the abstract noun "dignity" (U29, sꜥḥw·i m sꜥḥ·f) and as a transitive verb (U43, sꜥḥ·n wi ḥr "Horus has ennobled me"). · I added "· also dignity, noble rank (noun) · also, with an object, to ennoble, give dignity to (verb; …)".

### Gloss: considered and refused
- kfꜣ: no broadening. The known entry ("to uncover, strip … (sense uncertain)") already covers kf·i "strip off (?)".
- sḏm: no broadening. "to hear, listen (to)" covers sḏm n "listen to".
- sw written s: no broadening. The sense is unchanged, and the spelling is a matter for the note, which already gives it.
- ḥr "so that (?)" before snḏ (U25), and wꜥ "the One" (U36, U39): the known entries ("concerning; for, on behalf of"; "one; (as a noun) one (of)") cover what the units rely on. The U25 note marks the construction as doubtful. Not broadened.
