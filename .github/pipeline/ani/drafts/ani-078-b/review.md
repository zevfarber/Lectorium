# Review — ani-078-b

## Pass 1

Units are numbered from 0 in the order of `sentences` in units.json. U0 is "the Double-Lion says to me", which begins at line 25. U41 is the last unit, "I have made the holy ways … for your lord". All edits are exact-string replacements in `scripts/spec078b.py`, made by `scripts/edit1.py`. Each old string occurs exactly once, and no sign code or sign order was changed. The script was run on the drafter's spec (a copy is kept in the session scratchpad), then the file was rebuilt with `build078b.py` and checked with `check078b.py`.

Check result: 0 problems. The sequence is equal (924 signs), the rubric is equal (there are no rubric words), and the one restored glyph (the negative in ḫnty-n-irty, w214 sign 4) is at exactly the right place. There are 42 units and 254 words. new-lemmas.txt was regenerated: there are 11 new lemmas, all with hints, and one BROADEN was added (rwti).

Counts: 3 major, 12 minor, 3 style.

### Changes
- **Names (TOP part/about, U0, U1, U5, U6, U7, U10, U11, U13, U15, U20) · l/i/n · major** · rwti was translated "Ruti" in l, in i, in the part title and in the about. The published parts translate the name "the Double-Lion" and use Ruti only for the say: Spell 17 (ani-017-e U11, "the Double-Lion") and the Spell 125 declarations ("Hail, Double-Lion"). Part 1's last note also calls him "the double lion god". The draft had coined an English form where the house already has one, which conventions.md tells drafters to check. · All English mentions now read "the Double-Lion" (l: `the-Double-Lion`, `of-the-Double-Lion`). The say stays `Ruti`. The about now introduces him as "The Double-Lion (Ruti)", and the U0 note gives "rwti 'the Double-Lion' (said Ruti)" and says that Spells 17 and 125 translate the name the same way. The part title is now "… part 2 of 3: the Double-Lion and the nemes, and the crowned falcon in the sky (Plate 26)".
- **U2 · l/i/n · major** · ḏdw ir·k was read as the noun "speech" plus r·k "for you" ("speech is yours"), with the reed in ir·k explained as ir for r. Three things count against that reading:
  - ḏdw here is spelled exactly like ḏdw "speak!" in part 1, line 8 (U28 D46 G43 A2 Z1).
  - ḏdw followed by ir·k is part 1's construction ("Speak for me, then, Osiris!").
  - The known lemma `r` already files ir·k after an imperative as "you, then". The draft itself had given this only as the alternative.

  The first clause's r·k has no reed, so the claimed parallel does not hold. · l is now "not · the-nemes · (is)-for-you · speak · then · to · the-limits · of · the-sky" and i is "The nemes is not for you. Speak, then, to the limits of the sky!". The note gives the imperative reading with the cross-reference to part 1, gives Budge's "speech is to thee" as the alternative and says why it is not preferred, and keeps the reading marked doubtful. The last sentence now ties this line to the next one, in which the speaker answers. The morph lemma (`r:0-1`) was already right.
- **U40 · l/i/n · major** · sṯꜣw·i was analysed as an infinitive with ·i as its object and iḫmw wrd after it as its subject ("the Unwearying Ones tow me"). An infinitive that already carries a suffix object cannot also take a bare noun as its subject. The sentence was therefore labelled with a construction that does not exist. · The w is now taken as the ending of the passive sḏm·f: sṯꜣw·i "I am towed", with the Unwearying Ones as those who tow (no in is written, and the note says so). This keeps the sense the draft wanted, and the mythology supports it. l is now "… · am-towed(?) · I · (by)-those-who-know-not · weariness" and i is "… : I am towed (?) by the Unwearying Ones." The note keeps the active sḏm·f "I tow the Unwearying Ones" as the alternative and marks the reading doubtful.
- **U0 · n · minor** · The note did not consider reading n as the preposition, "he says to the Double-Lion about me". Part 1's last note announced the next part in those terms ("what he says to the double lion god"). · Added: that reading is given and set aside. The words that follow are the keeper's own, and in line 29 the same in rwti r·i has the Double-Lion speaking to the speaker. The construction is still marked doubtful.
- **U4 · l/i/n · minor** · nm "repeat" is doubtful, and the note says so, but l and i stated it flatly. The house writes "repeat(?)" in l and "repeat (?)" in i (Spells 124 and 133). · l is now "(iw)-have-repeated(?)" and i "I have repeated (?)". The note now cites Spells 124 and 133.
- **U4 · n · minor** · ḏd·n was glossed "what (he) said", as though the subject were an unwritten pronoun. The subject is itf·f, which stands after the dative n·i. · The note now reads "'what … said', whose subject is itf·f after the dative n·i (a pronoun dative stands before a noun subject)".
- **U4 · rnpwt glyph role · minor** · X1 was tagged `c:t`. The t of rnpt is the feminine ending and does not repeat a consonant of the logogram rnp. The published coding of the same group is `p:t`. · Changed to `l:rnp p:t d`.
- **U2, U3, U5 · n · minor** · "nms is spelled as in line 25" and "iry is spelled as in line 25" were wrong: the first nms (w9) and the first iry (w6) are in line 26, after Budge's numeral 26. · Changed to "line 26".
- **U6 · n · minor** · The parenthetical "('Give me the nemes,' says Ruti to me)" made the Double-Lion ask for the nemes, which is incoherent. · It now says that if in closed the words of line 29, those words would be the Double-Lion's, which suits Budge's "I give to thee" rather than the suffixes as they are written.
- **U11 · n · minor** · iri was called "a sḏm·f after its noun subject". A sḏm·f has its subject after it. A noun placed before it is fronted, and classically the verb would take it up with ·f, which is not written here. · The note now says this and adds the participle reading "Iahed is the one who makes" as an alternative.
- **U35 · i/n · minor** · i had "me … Khenty-en-irty … ." The first "…" stood where nothing is missing (Budge's dots are under r, after the name). The note called nsns·i "an infinitive with its object suffix" after a noun subject but did not say that the ḥr of the subject + ḥr + infinitive construction is not written. It also did not say how the name fits into the sentence. · i is now "The Eye of Horus scorches (?) me; Khenty-en-irty, to … .". The note now names the construction, with its ḥr not written as later texts often leave it out, and says that the name may be the speaker naming himself, a vocative, or the subject of a clause whose end is lost.
- **U41 · l/i/n · minor** · "the Ba great of awe". Spell 91 (ani-043-089-091-092 U27) has the same group (R7 E10, O29 with ꜥ, šfšft with F7) and renders it "Ram great of dread". Part 1 also renders šfšft "dread". · l is now "the-Ram · great · of-dread" and i "… for your lord, the Ram great of dread." The note cites Spell 91, and its closing sentence now says that the Ram is the ba of a great god.
- **U1 · n · minor** · The note said that "No word mmꜥ is known" but did not mention that the house reads the owl-and-arm ligature (G17 D36) as the later writing of mi "come!". That reading appears in Spells 17 and 125 and in part 1 (line 2). A reader would ask why it is not read so here. · Added a sentence saying so, and explaining that with no walking legs and with an owl before the ligature it is not read as "come" here.
- **U25 · n · minor** · iw ḏd·i was translated without a label. · The note now says that this is iw with the sḏm·f, a statement, and that Budge read a noun ("shall my words").
- **BROADEN rwti · minor** · The known entry has only "the 6th assessor god". This part, like Spell 17, uses the Double-Lion as a god in his own right. · Added "also the Double-Lion as a god in his own right, keeper of the nemes in Spell 78 (Budge: Rereti)".
- **U0 · i · style** · "Then Ruti says to me, the chief, keeper of the house of the nemes, who is in his cavern:" makes "me" look like the chief. · Changed to "Then the Double-Lion, the chief, keeper of the house of the nemes, who is in his cavern, says to me:".
- **U1 · say · style** · ḫprw·k was said "kheperuk". The house form is "kheperuek" (twice in the published parts). · Changed.
- **U27 · n · style** · sšpw·f was described as "the sign šsp" with no word about the reading sšp. · The note now says that the šsp sign is used for sšp.

### Considered and refused
- **U1 · ir for r.** The note says "The papyrus writes ir; read r", the glyph keeps tr `ir`, and Budge's (sic) is cited. This is the slip treatment that conventions.md prescribes, and the same method as part 1's tkm/tkn. The BROADEN for `r` ("also written with the eye ir in later copies") supports the correction. Kept.
- **U5 · di·k n·i "May you give me the nemes".** The suffixes as written make the speaker the one asking. Budge's "I give to thee" needs the suffixes reversed. The note translates what stands, gives Budge's reading, and marks the speaker doubtful, which follows the "more than one reading" rule. Kept.
- **U6 · in with W25 as "say".** The verb ini "fetch" (W25) was considered. The note's reading follows Budge's àn and the house's in, the paragraph sense needs a verb of saying, and the note marks the reading doubtful. Kept.
- **U8 · iry "keeper" against Budge's "belongeth to them".** The reading is marked doubtful, and the note gives Budge's sense. Kept.
- **U11 · i "Iahed (?)" against "Iuhed (?)" in U8.** The two say forms follow the two spellings (chick w and vulture ꜣ), and the note ties them together as one being under one lemma `iwhd`. This translates what stands. Kept.
- **U16 · n ḫr·i "I do not fall".** In classical grammar n sḏm·f is often past. A general statement suits the list of present powers here. Kept.
- **U26 · ink pw ḥr "It is I: Horus".** "I am Horus" (A pw B) is possible. The draft follows part 1's "ink pw 'it is I'" with apposition, and both readings carry the same sense. Kept.
- **U30 · i "My face is that of a divine falcon".** Budge has "like that of a hawk divine". "is that of" is ordinary English for the m of predication and is not Budge's "like". It is not a Budge-ism. Kept.
- **U33 · ꜥwy·fy "the dual suffix ·fy".** This matches the published Hymn to Osiris note ("the dual form of the suffix, ·fy"), which uses the same coding. Kept. The "…" in l and i marks Budge's row of dots, and the note explains it. Kept, as for r in U35.
- **U33 · wn·i "I have been" (?).** It is marked doubtful, and "open" is given as an alternative. Kept.
- **U34 · mꜣꜣ·s wi "She sees me"** against Budge's "They see me". The signs give ·s, and the note explains the choice. Kept.
- **U10/U13 · sšd(·n) with the coil Z7 tagged det.** The w is not read, and a sign that is not read cannot carry a tr (check rule). The house treats unread signs the same way (iꜣt·f in U15). Kept.
- **U14 · diy with the two reeds tagged `p:y c:y`.** The tr chunks give the reading, with a doubled letter as for a complement. Kept.
- **mꜣꜣ·n·i (U22, U24, U32, U34) · G1 as `c:ꜣ`.** The one published instance has `p:ꜣ`. The draft's tag is the more exact one, because ꜣ repeats the ꜣ of mꜣ. Kept.
- **U17 · say "Hetep" with a capital.** The published "hetep" is the noun. A god's name is capitalised in say, as with Ruti, Osiris and Duat. Kept.
- **RWTI · Z4 tagged `p:i` with reading rwti.** This follows the known lemma's spelling, as Spell 17 does with M17. Kept.
- **U35 · ḫnty-n-irty with the second D4 as det,** and the ꜥwy second arm as det. This is house practice (ꜥwy in Spells 15, 17 and 18). Kept.
- **U9 · ḏdw as the noun "words" after ḥr.** After a preposition a noun is needed, and Budge reads the noun. This does not conflict with the U2 change, because U2 rests on the ir·k construction. Kept.
- **U25 · the whole sentence ("to the limit (?) of the greatness of Shu", "repel the moment (?)").** It is obscure, the note says so and gives Budge's readings, and nothing better is supported by the signs. Kept.
- **Cross-references checked and correct:** iryw-ꜥꜣ with A47 in Spell 86 (ani-086-077 U21), ḥm in Spell 17, tw in Spell 15, ḏꜣt·f in Spell 124, sṯꜣ with W10 in Spell 147, ḥr-tp in the Hymn to Osiris, sḫm m sšd·f in Spell 44, ḥnty with four classifiers in part 1, and every "as in line N" against Budge's numerals apart from the three corrected above.
- **Restoration and splits.** The one restored sign (U35) is stated in the note. Every split (U1 às-tu-θà, U5 tā-k-nà, U7 maa-tu and senṭ-nek, U11 àri-nà, U14 ṭāi-nà, U15 semen-nef-nà, U19 χesef-uà, U34 maa-su-à) and every join (U4 ḏd·n, U13 sšd·n, U27 m m, U33 ḥr-tp) is stated in its unit's note. The one dittography (U27, Budge's em (sic)) opens with "The papyrus writes m twice; read m". The ir/r case is stated in U1. There are no rubrics.
- **Budge-isms.** No "saith", "hail", "homage", "triumphant", "thee/thou" or "hath" appears in l or i, and the check confirms this. Budge's English appears only as attributed quotations in notes.

## Pass 2

Units are numbered from 0 as in pass 1. All unit edits are exact-string replacements in `scripts/spec078b.py`, made by `scripts/edit2.py`. Each old string occurs exactly once, and no sign code or sign order was changed (only tr labels, l, i and n). The file was rebuilt with `build078b.py` and checked with `check078b.py`. The gloss was edited by `scripts/gloss2.py`, a script that also asserts the key set and the broaden prefixes. A copy of the spec as it stood after pass 1, and of the glosser's gloss.json, is in the session scratchpad.

Check result: 0 problems. The sequence is equal (924 signs) and the rubric is equal (there are no rubric words). The one restored glyph (w214 sign 4) is in the exact position. There are 42 units, 254 words and 11 new lemmas, all with hints.

Counts: units 0 major, 8 minor, 2 style; gloss 0 major, 2 minor, 5 style.

### Units: changes
- **U0, U2, U4, U5, U10, U13 (nms, qrs), U23 (sšm·kwi), U27 (sšd·f), U35 (nsns·i) · glyph tr · minor** · The bolt O34 had tr `s` in these words, but `z` in all other words of this part (sꜥḥ·ṯi and every ·sn). The house is the same: the published parts have 318 phon `z` against 7 phon `s`, and conventions.md says "z where the sign is the bolt". · The tr is now `z` (phon in nms and qrs, comp in sšm, sšd and nsns ×2). The readings are unchanged.
- **U1 · n · minor** · The slip sentence ("The papyrus writes ir; read r") stood in the middle of the note. The misprints rule has the note open with it, as part 1 does for tkm/tkn. · It was moved, unchanged, to the head of the note.
- **U27 · n · minor** · There was the same problem with the dittography ("The papyrus writes m twice; read m"). Pass 1 said that the note opens with it, but it did not. · It was moved to the head of the note, with "(after the second sḫm·i)" added so that it reads on its own.
- **U4 · n · minor** · The note gave Budge's "crieth out to me" but did not say what his division implies. He reads water n + seated man as n·i "to me" and makes Horus the subject, so the following n would have to be the particle in written n, as in line 25. A reader comparing the two would not see why the draft's reading is preferred. · A sentence now gives Budge's division and its consequence, and says that the messenger's errand favours "I have repeated to Horus". It stays doubtful.
- **U9 · n · minor** · The note said only "The subject comes after the phrase". A noun subject after an adverbial phrase (iw ḫbḫb ḥr ḏdw nṯrw …) is not the normal order, and nṯrw can equally be a direct genitive, "at the words of the gods, the lords of the limit …", with the subject of ḫbḫb unnamed. The draft's reading was stated as certain. · A sentence now gives this and marks the construction doubtful. l and i keep the draft's reading, which is also Budge's.
- **U11 · l · minor** · i has "commands (?)" and the note gives "delay" as an alternative, but l had "commands" with no query. · l is now "commands(?) · he · the-Double-Lion · …".
- **U12 · i/n · minor** · i "I am exalted." was Budge's English for this group, word for word (qa-kuà, "I am exalted"). · i is now "I am raised high." (from the stative of qꜣ "be high"). The note quotes Budge's wording as his.
- **U33 · l/i/n · minor** · wn·i was called a sḏm·f of wnn but translated with the English perfect "I have been". That is wn·n·i, which the known lemma itself gives for "I have been". · l is now "was(?) · I · …" and i is "I was (?) upon his two arms … Nut." The note says the sḏm·f is taken as past in the run of the narrative, and that "I have been" would be wn·n·i. The "open" alternative and Budge's reading are kept.
- **U3 · l · style** · "(who-is-to)-take" implied an obligation that the infinitive after iry does not carry, and it did not match i ("who takes"). · l is now "(am)-the-keeper · (of)-taking · the-things".
- **U16 · i · style** · "I do not fall because of Shu" can be read as "Shu is not what makes me fall". The note means the opposite: Shu holds him up. · i is now "I do not fall, thanks to Shu." l keeps "because-of".

### Units: considered and refused
- **Line 29 (U4–U6), re-read in full.** I re-checked the following: the dative-before-noun-subject rule in ḏd·n n·i itf·f; di·k n·i as a wish, with the speaker asking; and in rwti r·i taken as bringing in the Double-Lion's answer, with the reading after the quotation weighed and set aside. Each point is stated and marked doubtful. Kept.
- **Line 38 (U23–U25).** The following were checked and kept: sšm·kwi as a stative with passive sense, with Budge's sm reading given; nty im; and the obscure U25, where every word is labelled, ḏr is taken without a written preposition, and the whole sentence is marked doubtful. ḏr as the conjunction "since" was considered and does not fit before the noun ꜥꜣw. Kept.
- **Lines 41–42 (U30–U35).** I checked the following:
  - U30: m of predication.
  - U31: ꜥpr as a passive participle with its agent in a direct genitive. "the one whom his lord has equipped" is correct.
  - U32: ḏdw coded as in the published parts.
  - U33: ḥr-tp is a join, and it is stated.
  - U34: ·s "she" as written, with Budge's "they" given.
  - U35: the restored negative is stated, the reading is marked doubtful, and the place of the name is left open.

  Nothing changed beyond U33.
- **U29 · nst·f with Q1 tagged `l:nst`.** The trapezoid sign looks more like a stand than the seat. The code cannot be changed, and the note already says that this is not the usual seat and that Budge reads nest. Kept.
- **U40 · sṯꜣw·i as a passive sḏm·f with the agent and no in.** This is unusual, and the note says so. The active alternative ("I tow the Unwearying Ones") is given and the reading is marked doubtful. The mythology favours the passive. Kept, as pass 1 left it.
- **U23 imnw, U40 tknw · W24 tagged `c:n`** ("the pot nw used for n"). `p:nw` with the chick as `c:w` would also be possible. The draft's tagging is consistent in both words, and the note states it. Kept.
- **U15 wrt · r after t, the strokes not read.** This follows the printed order and Budge's urti, and the note says that the strokes are not read. Kept.
- **U17 wꜣšti · the single stroke Z5 as `p:i`.** It gives Budge's ti. The reading of the ending is marked doubtful, and the stative is given as an alternative. Kept.
- **U18 ẖt written with the branch M3 (ḫt).** The note treats this as a later spelling that confuses ḫ and ẖ, not as a one-off slip, so the "The papyrus writes X; read Y" formula is not used. The glyph keeps tr ḫt. Kept.
- **Logogram/phonogram tags that differ from one published instance** (nṯrw R8 `l`, ḥr D2 `p` as a preposition, snḏ G54 `p`, ꜣḫt N27 `l:ꜣḫt`, nṯry R8 `p`). The published parts are themselves mixed (for example, R8 is `log` 155 times and `phon` 50 times, and D2 is `log` 167 times and `phon` 85 times). Kept.
- **Budge-isms.** Every l and i was compared with Budge's English in the packet. The only verbatim borrowing was U12 (changed). "I have seen Osiris" and "they hear my words" coincide with Budge only because they are the plain sense. Kept.
- **Line numerals and cross-references.** Every "Budge's numeral N" and every "as in line N" was re-checked against the packet. All are correct.

### Gloss: changes
- **sšd · __broaden__ (new) · minor** · The known entry has only "to bind up, bandage (?) (… a guess …)". U10 and U13 use the verb for tying the nemes on, and the glosser did not broaden it. · Added: the old entry copied exactly, then " · also to tie on, bind on (a head-cloth or crown: sšd·n·f nms 'he has tied on the nemes')".
- **wrd · __broaden__ (new) · minor** · The known entry has only the verb "to be weary". U40 uses it as a noun, iḫmw wrd "those who know no weariness". · Added: the old entry copied exactly, then " · also weariness (noun, the infinitive; iḫmw wrd 'those who know no weariness', the Unwearying Ones)".
- **ḫbḫb · entry · style** · "with the cross and U15 as classifiers" put a Gardiner code into the reader's glossary. · Changed to "with a small cross and a low flat sign as classifiers".
- **db · __broaden__ · style** · The same problem: "b and Y1a". · Changed to "b and the roll".
- **rwti · __broaden__ · style** · The new sense repeated "(Budge: Rereti)", which is already in the old entry, and was pinned to this spell. · Changed to "also the Double-Lion as a god acting in his own right (in Spell 78 the keeper of the nemes)".
- **ꜣḫw · __broaden__ · style** · The new sense did not begin with "also" as the other senses do, and it gave no Budge form for a name-like use. · Changed to "also, with the seated god as classifier, 'the Radiant One' (?) (Budge: χu, 'Khu')".
- **r · __broaden__ · style** · "(Budge prints àr (sic))" pinned the entry to one line. · Changed to "(ir for r)".

### Gloss: checked and refused
- **Every broaden value was verified by script.** Each starts with its known-lemmas.json entry copied exactly, followed by " · ". All 15 are correct.
- **Every key was verified by script.**
  - The 11 new keys are exactly the morph lemmas that are not in known-lemmas.json, so there are no stale or missing keys.
  - Each key starts with "key — ".
  - Every broadened lemma is used in the units.
- **Names keep Budge's spelling:** iwhd (Àuheṭ, Àaheṭ), ḫnty-n-irty (Khenti-[àn]-maa), ḥtp (Ḥetep), rwti (Rereti). Kept.
- **The new entries were checked against each use:**
  - nms covers the spelling with n first in U10 and U13.
  - iwhd covers both spellings.
  - mꜣird fits "adversary (?)".
  - ḥrw fits "top".
  - wꜣš gives both readings.
  - dmꜣmyt, nsns, ḥmꜣtt and mmꜥ mark their doubt.

  Kept.
- **Possible broadens not needed.** No broaden was added for ḫsf, ḥm, nm, ꜥbꜣ, ḥnty, ist, n, in, iry or tw, because the known entries (some broadened in part 1) already cover the uses here. The examples drawn from this part's lines (iry, ḏꜣi) are illustrations and do not pin the entry. Kept.
- **The spec's BROADEN dict (the source of new-lemmas.txt) was not extended for sšd and wrd.** gloss.json is the glossary deliverable, so new-lemmas.txt lists only the pass-1 broadens.
