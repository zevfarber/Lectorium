# virgil-028 (G. IV.116–227): adversarial review, 2026-12-08

## Pass 1

I checked all 39 units and the top-level fields (`title`, `titleEn`, `part`, `about`). For each unit I checked:
- every grammatical label, quantity, elision list, "framing" / "enclosing" claim, cross-reference and realia claim in `n`;
- `t`→`l` word by word (nothing dropped, nothing added without brackets, the same line breaks);
- `l`↔`i`↔`n` agreement;
- remembered English in `i`, and, for 162–169 and 170–175, distance from our own published aeneid-005 (Aen. 1.430–436) and aeneid-061 (Aen. 8.449–453) English, which I read.

No modern translation was opened and nothing was looked up on the web; the remembered-English checks were made from memory only.

Cross-references checked in `source/virgil-greenough.json`: G. 2.41 *da vela*; G. 2.536 *Dictaei regis*; G. 2.541 *spatiis*; G. 1.127 *in medium quaerebant*; Ecl. 1.24 *sic parvis componere magna solebam*; Ecl. 4.51 = G. 4.222 (Ecl. ends in "!"). In `../aeneid/source/aeneid-greenough.json`: Aen. 1.430–436, 8.449–453, 6.724–727. All right, except that the two Aeneid-parallel notes were incomplete (see 162, 165, 173 below).

`title`, `titleEn` and `part` carry the cite from `parts.json` (`G. IV.116–227`) in the published pattern. `p` is set at 116, 149, 191 and 219 and nowhere else. Advisory: none, as the drafter found (197–199 are three abstract phrases; the deaths at 203–204 and 217–218 are a phrase each).

Speech: 219–227 is reported speech (accusative and infinitive after *dixere*), so no quotation marks are needed; `i` carries it with "they say" and the infinitive sense. No direct speech in the part.

`units.json` was edited by script, `/tmp/claude-0/-home-user-Lectorium/25f0a768-7382-58df-8d95-f4294641dba3/scratchpad/edit028.py`: exact replacements, each old string asserted to occur once in its field; written with `json.dumps(ensure_ascii=False, indent=1)` (re-dumping the untouched file gave the same bytes). It asserts `t`, `ln`, `p`, `v`, `title`, `titleEn`, `part`, `about` unchanged; `l` line breaks equal to `t`'s; no line break in `i`; notes 15–140 words; no `sc`.

**`draft.py` and `make_units.py` predate this review. Do not re-run `make_units.py`.**

### The two misprint calls (README rule 5b)

- **215 *admiruntur*: upheld.** It is not a Latin form; *admirantur* is the only reading the sense and the morphology allow. `t` stays as printed; `l`/`i` follow *admirantur*; the note opens "The print has 'admiruntur', a misprint for 'admirantur', corrected here." The elision list names the printed form, which is what `t` shows. Unchanged.
- **202 *refigunt*: overruled (major).** *refigunt* is a real word ("unfasten, take down"; compare *fixit leges… atque refixit*, Aen. 6.622), and it makes some sense here: the bees clear away the old halls for the new brood. So it is a doubtful reading, not a clear misprint, and rule 5b says keep the print and say so in the note. *refingunt* is the reading of many editions, and it suits *sufficiunt* better, so the note now says that. Changes:
  - `l` "waxen realms remake." → "waxen realms take down.";
  - `i` "and rebuild their courts and their kingdoms of wax." → "and take down the old courts and kingdoms of wax.";
  - `n` first sentence "The print has 'refigunt'…, a misprint for 'refingunt'…, corrected here: both scan, but only 'refingunt' fits…" → "'refigunt' — 'they unfasten, take down', kept as printed: perhaps they clear away the old halls for the new brood. Many editions read 'refingunt', 'they fashion anew', which suits 'sufficiunt' better; both scan."

  The owner may prefer *refingunt*; that is a one-line change back (see For QUESTIONS.md).

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 200 | l, i, n | *refigunt* kept as printed (above). | major |
| 118 | l | "perhaps also, what care of cultivating rich gardens / might adorn them, I would sing," → "perhaps also, rich gardens what care of tending / might adorn, I would sing,". The draft made *hortos* the object of *colendi* and added "them" unbracketed; the note (and the Latin order) has *pingues hortos* as the object of *ornaret*, "care of tending". | minor |
| 125 | l | "For under of Oebalia, I remember, the towers' citadel," → "For under of the Oebalian, I remember, the towers of the citadel,". *Oebaliae* is an adjective with *arcis* (as the note says), and *turribus* is not a possessive. | minor |
| 125 | n | "No elision." → "Elision: 'pecori opportuna'." (129 *pecor(i) opportuna*.) | minor |
| 162 | i | "and fill the cells to bursting with clear nectar." → "and swell the cells with clear nectar till they are stretched full." The draft repeated our aeneid-005 rendering of Aen. 1.433 ("fill the cells to bursting with sweet nectar"). | minor |
| 162 | n | "162–169 return almost word for word in … Aen. 1.430–436 …; there 'dulci' stands for 'liquido'." → "162–164 and 167–169 return almost word for word in … ('liquentia' there for 'purissima', 'dulci' for 'liquido'); 165–166 have no counterpart there." Aen. 1 has no equivalent of 165–166, and *liquentia* replaces *purissima*. | minor |
| 165 | i | "or take the loads of the bees coming in, or form up in a column and drive the drones, a lazy herd, away from the stalls." → "or relieve the incoming bees of their burdens, or close ranks and keep the drones, that lazy herd, out of the stalls." The draft was nearly our aeneid-005 Aen. 1.434–435 ("or take the loads of those coming in, or form a column and drive the idle herd of drones…"). | minor |
| 170 | i | "some take in air and drive it out again with bellows of bull's hide, while others…" → "some work bellows of bull's hide, drawing the wind in and breathing it out again, while others…". The draft echoed aeneid-061 Aen. 8.449–450 ("Some take in the air and send it out again with bellows…"). | minor |
| 173 | i | "Etna groans under the anvils set upon it; they swing up their arms in turn with mighty force, and keep…" → "Etna moans beneath its burden of anvils; with great strength they swing their arms up by turns, to a steady beat, and keep…". It echoed aeneid-061 ("The cave groans under the weight of the anvils set upon it", "with mighty force"). The `i` had also dropped *in numerum*. | minor |
| 181 | n | "'hyacinthos' — Greek accusative plural." → "accusative plural, like 'myrtos' at 124." The -os here is the ordinary Latin second-declension ending. | minor |
| 210 | i | "or the Hydaspes in the land of the Medes" → "or the Median Hydaspes". The draft's `i` said the river is in Media, against the note (an Indian river, "Median" used loosely). | minor |
| 159 | i | "inside the walls of their houses, lay down the tear of the narcissus and sticky gum from tree bark as the first foundations of the combs, then hang the clinging wax from it:" → "within the enclosure of their homes, set down the narcissus's tear and tacky gum from bark to be the first groundwork of the combs, and next hang up the tenacious wax:". The draft was close to a familiar version in wording and order ("…as the first foundation of the comb, then hang from it clinging wax"). | minor |
| 122 | i | "nor would I have passed over the narcissus, late in putting out its leaves, or the stem of the curling acanthus, the pale ivy and the myrtle that loves the shore." → "nor would I have left unsung the narcissus, slow to put out its leaves, or the curling acanthus's stem, or pale ivy, or the myrtle that loves the shore." The draft was close to a familiar version in sequence. | style |
| 118 | i | "and banks in green parsley," → "and the banks in their green parsley,". | style |
| 139 | l | "and with swarm abundant / was first to abound" → "and with a swarm large / was first to abound". *multo* is "large", and "abundant… abound" doubled the verb. | style |
| 141 | n | "'arbos' — Greenough's form of 'arbor'." → "the older form of 'arbor', common in Virgil." The form is Virgil's own, not an editor's spelling. | style |
| 147 | i | "But I am hemmed in by narrow bounds, and must pass this by myself, leaving it for others after me to tell." → "But I myself, hemmed in by too narrow a course, must pass these things over and leave them for those who come after me to recount." "pass this by myself" read as "alone"; *haec* is plural; the course carries the note's racecourse sense. | style |
| 153 | i | "they alone know a fatherland and a fixed home;" → "they alone know a native land and a settled hearth;". Near a familiar version. | style |
| 158 | i | "and by fixed agreement do their work in the fields;" → "and under a pact agreed among them toil in the fields;". Near a familiar version ("by fixed compact"). | style |
| 165 | n | "Aen. 1.434–435 repeat these two lines." → "Aen. 1.434–435 repeat 167–168 ('ignavom' there)." The unit has four lines, so "these two" was unclear. | style |
| 173 | n | Added *ventosis*/*taurinis* to the list of Aeneid VIII differences (Aen. 8.449). | style |
| 178 | i | "cunningly made houses" → "intricately crafted houses". Near the stock "cunningly wrought". | style |
| 180 | i | "their legs loaded with thyme;" → "with thyme packed on their legs;". Near a familiar version ("thighs laden with thyme"). | style |
| 181 | n | "'arbuta' — fruit of the strawberry tree." → "the strawberry tree, properly its fruit." `l` "arbutus" and `i` "strawberry trees" mean the tree. | style |
| 181 | i | "dusky hyacinths" → "the rust-dark hyacinth". This avoids the stock adjective and follows the note's "rust-coloured". | style |
| 185 | l | "again them," → "again the same,". *easdem*, as the note says. | style |
| 191 | l | "far, or trust" → "too far, or trust". *longius* is a comparative, as the note says. | style |
| 203 | i | "Often, too, as they roam among the hard rocks they wear their wings to rags and give up their lives freely under their burden," → "Many a time, too, straying over hard rocks, they wear their wings to rags and lay down their lives of their own accord beneath their loads,". Close to a familiar version in shape. | style |
| 206 | l | "So, themselves, although … / awaits them," → "So, them themselves, although … / awaits,". *ipsas* is the object, and the draft gave it twice. | style |
| 206 | i | "(for it never lasts beyond a seventh summer)" → "(no bee sees more than seven summers)"; "for years without number" → "for many a year". The first was near a familiar version; the second overstated *multos*. | style |
| 210 | n | "the verb held to the start of the next line" → "held back to the start of 212" (*regem* is at 210). | style |
| 212 | i | "tear apart with their own hands the honey" → "themselves tear apart the honey". Bees have no hands; *ipsae* is "themselves". | style |
| 215 | i | "throw their bodies into battle for him and go to a glorious death through their wounds." → "set their bodies in the path of war for him, and through wounds pursue a noble death." Near a familiar version. | style |
| 219 | n | "'His… signis atque haec exempla secuti' — 'following these signs and these examples'." → "'His… signis' — 'by these signs', ablative; 'haec exempla secuti' — 'following these examples'." *signis* is ablative, not an object of *secuti*, matching `l` "By these signs". | style |
| 219 | i | "and the depth of the sky." → "and the fathomless sky." Near a familiar version ("heaven's depth"). | style |
| 223 | i | "from him the flocks, the herds, men and every kind of wild beast each draw at birth the thin breath of life;" → "from him flocks and herds, men, every breed of wild beast — each, as it is born, summons to itself the slender breath of life;". Close in shape to a familiar version; *arcessere* is "summon". | style |
| 225 | i | "given back to it, unmade and carried home again;" → "given back to him, dissolved and carried home again;". "unmade" is a familiar version's word; "it" did not match "from him" at 223. | style |

Counts for pass 1: **1 major, 11 minor, 25 style** (40 replacements).

`new-renderings.md`: the 125 `l`, 200–202 `l`/`i`, 203–205 `i`, 206–209 `l`/`i`, 212–214 `i`, 219–222 `i` and 225–227 `i` cells were updated in place. The closing line about 202/215 was rewritten, and a "Reworded in review" line was added. Every row now matches `units.json` (checked by script, `nr028.py` in the scratchpad).

### Findings refused or kept (checked, no change)

- **134, 139–140 *primus… carpere / abundare / cogere* as historical infinitives.** There is no finite verb in 139–141, so this is defensible; the infinitive after *primus* ("first to…", a poetic use) is the alternative. Kept, and listed as a reading call.
- **130 *Hic* = "he".** The adverb "here" is possible. Kept; listed as a reading call.
- **116 "present subjunctives where prose would have the imperfect".** A fair description of *ni traham… festinem* beside *canerem/tacuissem*. Kept.
- **149 `l` "for which reward"** (*pro qua mercede*). The relative or indirect-question reading is ambiguous in the Latin as well, and the note explains it. Kept.
- **173 *impositis incudibus* "ablative absolute or of cause".** Kept.
- **158 *victu* dative in -u; 197 *concubitu* dative; 165 *sorti* ablative in -i; 167 *venientum*.** All right.
- **212 *una est* listed among the elisions.** It is prodelision; listing it is harmless and consistent with earlier parts.
- **215 "him" in `l` ("crowd him", "lift him"), 147 "I myself" etc.** These are understood objects, which house `l` supplies (as in 027).
- **203 `l` "on hard, wandering, among rocks"** (one *in* given as "among", with "on" for the frame). Kept, as 027 kept the doubled "in" at 4.90.
- **Elision lists.** All 39 were checked word-join by word-join; the only error was 125 (above).
- **Notes.** All are 44–119 words. No ancient author is named; Croesus (210) is a named king, not a source. Realia are kept general: Paestum's roses, Tarentum/Oebalus, Corycus, the Curetes, Cecrops/Hymettus, ballast pebbles, bees gathering young from flowers, the "king" as a queen, ether as the soul's stuff.
- **"Framing" / "enclosing" claims.** I checked these four: 123 *flexi… acanthi* enclosing *tacuissem vimen*; 190 *fessos… artus*; 197 *Illum… morem* framing the line; 203 *duris… cotibus* enclosing *errando in*. All are true.

### Scansion (all 112 lines hand-scanned)

I ran the scanner on every line (`scan028.py`, report only) and checked every syllable's quantity, not just the costs. **The scanner was wrong in 4 lines, none flagged; the drafter had caught one (200).** I added 4 entries to `scan-fixes.json`, appended after G4.86 in line order, in the existing format and with their reasons. They were made by `fixes028.py`, which asserts:
- each entry's words equal `WORD_RE` on the archived line;
- six feet, 12–17 syllables, one ×, one ‖, and a valid foot pattern.

Re-dumping the untouched file gave the same bytes.

`scancheck028.py` reproduces the build's scansion step on the reviewed units without writing anything: all 4 fixes apply, no UNRESOLVED or COSTLY report is left, and all 112 lines pass the validator's hexameter test. **`build_virgil.py` was not run.** It has no dry-run or `--help` mode: its first argument is taken as the part id, and a real run writes the root files.

| key | flagged? | reading |
|---|---|---|
| G4.184 | no (cost 0) | *quies* two syllables, *ūnă* short final: Ōm-nĭ-bŭs \| ū-nă quĭ \| ēs ŏ-pĕ \| rūm lă-bŏr \| ōm-nĭ-bŭs \| ū-nūs (17, D D D D D S). The scanner ran *quies* into one syllable and lengthened *una* (16), against the unit's own note. Found in review. |
| G4.196 | no (cost 0.3) | *sēsē* long, *pĕr* short before a vowel, *ĭnānia*: tōl-lūnt \| hīs sē \| sē pĕr ĭ \| nā-nĭ-ă \| nū-bĭ-lă \| lī-brānt (15, S S D D D S). The scanner had *sĕsĕ*, *pēr*, *ī-*. Found in review. |
| G4.200 | no (cost 0.6) | *suāvibus* with consonantal u, preposition *ē* long: vē-r(um) īp \| s(ae) ē fŏ-lĭ \| īs nā \| tōs ē \| suā-vĭ-bŭs \| hēr-bīs (14, S D S S D S). The scanner had *su-ā-vi-bus* and a short *ĕ*. Drafter's reading confirmed. |
| G4.204 | no (cost 0) | *attrīvēre*, *ănĭmam*: āt-trī \| vē-r(e) ūl \| trō-qu(e) ă-nĭ \| mām sŭb \| fās-cĕ dĕ \| dē-rĕ (14, S S D S D S). The scanner had *āt-trĭ-vĕ* and *ā-nī-mam*. Found in review. |

**The lines the brief named, all scanned right by the scanner:**
- 192 *Euris*: *eu* is one syllable (the cost of 1.5 is the variant's price; the fit is right).
- 173 *Aetna* and 210 *Aegyptus*: initial *Ae-* is one long syllable. 125 *Oebaliae* and 220 *aetherios* are also right.
- 218 *obiectant*: *ob-* is long by the hidden j; the display "o–biec–" is the same as 027's accepted *cōnice*/*superinice*.
- No hiatus in the part.

**Also confirmed by hand (no entry):**
- 120 *pōtīs*; 127 *Cōry̆cium* (four syllables), *cui* one; 129 *pecor(i) opportuna*;
- 135 *hiems* in two syllables, 156 *hiemis* in three; 137 *hy̆ăcinthi*; 139 *īdem*;
- 148 *praetere(o) atqu(e) aliis*; 151 *crepitantiaqu(e) aera*; 152 *pāvēre*; 155 *nōvēre*;
- 161 and 225 *deinde* in two syllables; 170 *Cȳclōpes*; 177 *Cēcropias*; 183 *ferrūgineos* (five syllables);
- 195 *instăbiles*; 205 *ămŏr* long by position before *fl*; 207 *neque enim*, *-nim* long before *pl*; 209 *domūs* (genitive);
- 210 *Praetereā*; 212 *una est*; 213 *rūpēre*; 214 *dīripuēre*, *solvēre*; 222 *terrasquē* before *tr*; 224 *tĕnŭēs* (three syllables).

## Pass 2

I re-checked all 39 units from scratch against the same list: labels, elision lists, cross-references, `t`→`l`, `l`↔`i`↔`n`, echoes (including the new pass-1 wordings, against memory and against aeneid-005/061), and note lengths (44–119 words). The script was `edit028p2.py` in the scratchpad, with the same assertions.

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 141 | i | "had put on as blossom in early spring" → "had put on in their first blossom". "early spring" is not in the Latin (*in flore novo*). | style |
| 215 | n | "'umeris' Greenough's spelling of 'humeris'" → "'umeris' the spelling without h, as Greenough prints it". *umerus* is the classical spelling, not an editor's quirk. | style |

Counts for pass 2: **0 major, 0 minor, 2 style**. `new-renderings.md` needed no change for these.

**Totals: 1 major, 11 minor, 27 style.**

Re-checked and kept:
- the 4 scan fixes (syllable counts and foot patterns as stated, caesurae placed in the third or fourth foot);
- 162 `l` "the hope of the race" in apposition;
- 206 `l` doubled "of" ("grandfathers are counted of grandfathers").

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **Print issues:**
  - 215 *admiruntur* is corrected to *admirantur* (rule 5b, clear misprint; the note opens with the print). No `emend.json` exists for Virgil, so record it in QUESTIONS.md as rule 5b asks.
  - 202 *refigunt* is **kept as printed**, not corrected: it is a real word with some sense, so it is a doubtful reading under rule 5b. The note gives *refingunt* as the reading of many editions. If the owner wants *refingunt*, change the 200 note's first sentence, and change `l` "take down" → "remake" and `i` "take down the old courts and kingdoms of wax" → "rebuild their courts and their kingdoms of wax".
- **Reading calls, for the owner to overrule:**
  - 120 *pōtis* "drunk" and 152 *pāvēre* "fed" (both by the metre);
  - 130 *Hic* = "he" (adverb "here" possible);
  - 134 and 139–140 historical infinitives with *primus* (alternative: the infinitive after *primus*, "first to…");
  - 144 *seras ulmos* = elms already grown; 145 blackthorn grafted with plum;
  - 162 *Narcissi lacrimam* = sap;
  - 178–179 double dative with the infinitives as subjects;
  - 205 *generandi… mellis* gerundive;
  - 211 *Medus Hydaspes* "Median" loosely for "Eastern";
  - 219–227 one stretch of reported speech, with *deum* accusative singular.
- **Scanner watch list, added:**
  - *quies* run into one syllable (G4.184, unflagged);
  - *suavibus* given four syllables, again (G4.200);
  - wrong natural quantities with no flag: *sĕsĕ*/*pēr*/*īnania* (G4.196), *attrĭvĕre*/*ānīmam* (G4.204);
  - 4 of 4 errors were unflagged. Every line needs a syllable-by-syllable check, not just the costed ones.
- **Drafter watch list, added:**
  - "No elision" missed an elision across a line's middle (129 *pecori opportuna*);
  - a genitive adjective was made a noun and a possessive ("of Oebalia… the towers' citadel", 125);
  - "Greek accusative" was used for an ordinary Latin -os (183);
  - `i` repeated our own published Aeneid English in the shared lines (162–164, 165–168, 170–175). Check against aeneid-005/061 word by word, not just for the famous line;
  - a parallel-passage note claimed more than the parallel holds (162–169 vs Aen. 1.430–436);
  - under rule 5b, a real Latin word is a doubtful reading, not a misprint (202).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
- The glosser needs entries for both printed forms: *admiruntur* (a misprint for *admirantur*) and *refigunt* (*refīgō*, "unfasten, take down"; many editions *refingunt*).
