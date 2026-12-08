# virgil-029 (G. IV.228–332): adversarial review, 2026-12-08

## Pass 1

I checked all 38 units and the top-level fields (`title`, `titleEn`, `part`, `about`). For each unit I checked:
- every grammatical label, quantity, elision list, "framing" / "enclosing" claim, cross-reference and realia claim in `n`;
- `t`→`l` word by word (nothing dropped, nothing added without brackets, the same line breaks);
- `l`↔`i`↔`n` agreement;
- remembered English in `i`, and, for 285–286, distance from our own published aeneid-004 English for Aen. 1.372, which I read.

No modern translation was opened and nothing was looked up on the web; the remembered-English checks were made from memory only.

Cross-references checked in `source/virgil-greenough.json`: G. 1.133 *extunderet artis*; G. 2.93 *passo Psithia*; G. 2.459 *agricolas*; G. 2.488 *Taygeta*; G. 4.177 *Cecropias… apes*; G. 4.354–355 (Cyrene; *Penei genitoris*). In `../aeneid/source/aeneid-greenough.json`: Aen. 1.372 *prima repetens ab origine*; Aen. 2.9 *suadentque*; Aen. 3.85 *Thymbraee*; Aen. 4.689 *stridit*. All right.

`title`, `titleEn` and `part` carry the cite from `parts.json` (`G. IV.228–332`). `p` is set at 228, 251, 281 and 315 and nowhere else. Bracketed lines 276 and 291–293: the notes use virgil-012's wording for G. 1.135.

**Emendation (run decision).** G. 4.268 *Arentesque* → *arentesque* is in `emend.json`; `t` of the 267 unit carries the corrected reading (cut applies the list), and the note opens "The print has 'Arentesque', with a capital in the middle of the sentence, a misprint for 'arentesque', corrected here." as the build requires. Confirmed; unchanged.

**Speech marks.** Aristaeus's speech 321–332 lies wholly in this part. `l` and `i` open with “ on the 321 unit and close with ” on the 329 unit; the 324, 325 and 326 units carry none; `t` has the archive's “ ” at 321 and 332. Right (checked by assertion in the edit script).

**Advisory: none, confirmed.** The Aeneid's practice is the standard: its advisories (aeneid-063, 092, 099) are all for sexual violence; Priam's death, Laocoön and the other killings carry none, and virgil-026's cattle plague carried none. The bugonia (299–302) is an animal killed for a farming rite in two and a half lines: stifled, beaten to death, its innards broken down inside the unbroken hide. It is brief and matter-of-fact, and no person is hurt. It is below the "graphic detail" bar. `l`, `i` and `n` say plainly what the Latin says; the reworded 300 `i` (below) softens nothing. 308–314 (the bees forming in the carcass) is told as wonder.

`units.json` was edited by script, `/tmp/claude-0/-home-user-Lectorium/8d2e380a-6ef2-513c-a033-ed75fe1674f9/scratchpad/edit029.py`: exact replacements, each old string asserted to occur once in its field (five fields replaced whole: the 231 `i` and `n`, the 239 `i`, the 267 `n`, the 321 `i`); written with `json.dumps(ensure_ascii=False, indent=1)` (re-dumping the untouched file gave the same bytes). It asserts `t`, `ln`, `p`, `v`, `title`, `titleEn`, `part`, `about` unchanged; `l` line breaks equal to `t`'s; no line break in `i`; the speech marks as above; notes 15–140 words (now 29–140); the 267 note opening; no `sc`.

**`draft.py` and `make_units.py` predate this review. Do not re-run `make_units.py`.**

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 231 | l | "as soon as Taygete her face to the lands has shown, comely," → "as soon as Taygete her face to the lands shows, comely,". *ostendit* is present (beside the perfect *reppulit*); "has shown" gave it the wrong tense. | minor |
| 231 | i | "Twice a year men gather the rich yield, and there are two seasons for the harvest: one as soon as Taygete the Pleiad lifts her lovely face above the earth and spurns the streams of Ocean with her foot, the other when the same star, running from the constellation of the watery Fish, sinks more sombrely out of the sky into the waves of winter." → "Twice a year men gather the rich yield, and there are two seasons for the harvest: one as soon as Taygete the Pleiad shows her lovely face to the earth and thrusts back the despised waters of Ocean with her foot, the other when the same star, in flight from the sign of the watery Fish, drops out of the sky, gloomier now, into the winter seas.". "spurns the streams of Ocean with her foot" and "sinks… out of the sky into the waves of winter" were close to a familiar version; *spretos* is now "despised", *reppulit* "thrusts back" as in `l`. | style |
| 231 | n | Rewritten to trim. 163 → 139 words: the *reppulit* quantity remark and "'ubi' stands late in its clause" dropped, the two syllable counts merged into the Taygete/Pleas sentence. | style |
| 236 | i | "Their anger knows no bounds:" → "There is no measure to their anger:". "knows no bounds" was one word from the familiar "their wrath knows no bounds" the drafter had meant to avoid; *modum supra* is "beyond measure" (`l`, `n`). | style |
| 239 | i | "But if you dread a hard winter and mean to spare them for the time to come, and pity their bruised spirits and shattered fortunes, still, who would think twice about smoking the hive with thyme and cutting away the empty wax?" → "But should you fear a hard winter and choose to go sparingly with the future in mind, feeling for their battered spirits and their wrecked fortunes, still, who would hesitate to smoke the hive with thyme and cut out the wax that holds no honey?". "mean to spare them for the time to come" added *them* and disagreed with `l`/`n` (*parces futuro*, "have a care for the future", *futuro* neuter dative). The rest of the sentence followed a familiar version in sequence ("bruised spirits and broken fortunes… who would hesitate… cut away the empty wax") and was reworded. | minor |
| 242 | n | "its i is read as a consonant and its o elided before 'et', so that 'stellio et' gives two syllables, 'stel-lyet'." → "its i is a consonant and its o is elided, so that 'stellio et' gives two syllables, 'stel-lyet'.". 142 → 139 words. | style |
| 246 | i | "or the dread tribe of moths, or the spider, hated by Minerva, hangs her slack nets across the doorways." → "or the grim brood of moths, or the spider that Minerva loathes hangs her loose snares in the entrances.". Close in order and wording to a familiar version ("the spider, hateful to Minerva, hangs… her loose nets"); *in foribus* is plural. | style |
| 248 | i | "they will fill the rows of cells and weave their storehouses out of flowers." → "they will pack the tiers of cells and weave their granaries out of flowers.". Near a familiar version ("fill the rows of cells"); *horrea* is "granaries", as in `l` and `n`. | style |
| 254 | n | "'est aegris alius color' — 'the sick have a different colour', dative of possession." → "'est aegris alius color' — 'the sick have a different colour', dative of possession; the short final syllable of 'alius' is lengthened here, under the beat at the start of the fourth foot.". The line scans only with *aliūs* long (*grīs ălĭ | ūs cŏlŏr*); the reader hears it, so the note says why. | style |
| 257 | i | "all of them listless with hunger and slowed by the cold that shrivels them." → "all of them slack with hunger and made sluggish by the cold that draws them in.". "listless with hunger" is a familiar version's phrase; "draws them in" follows the note on *contracto frigore*. | style |
| 264 | i | "coaxing the weary bees and calling them to the food they know." → "cheering the tired bees on and summoning them to the fare they know.". "coaxing… calling the weary to their familiar food" was close to a familiar version. | style |
| 267 | n | Rewritten to trim. 158 → 140 words (the glosses of *pinguia* and *arentes rosas*, already in `l`, dropped; the *Proderit*, *passos*, *Cecropium* and *grave olentia* glosses shortened). The opening sentence on the corrected print (emend.json, G4.268) is unchanged. | style |
| 271 | i | "There is also a flower in the meadows which country people have named amellus, a plant easily found by anyone who looks for it;" → "In the meadows, too, grows a flower that countrymen call amellus, a plant not hard to find for anyone who looks;". Followed a familiar version in sequence ("There is also a flower in the meadows… a plant easy for the seeker to find"). | style |
| 273 | i | "glows the purple of the dark violet;" → "a purple like the dark violet's shows through;". *sublucet* is "glows faintly, shows through" (the note); "glows the purple of the dark violet" was also a familiar version's phrase. | style |
| 279 | n | "the god's name standing for his gift, framing the line with the roots between." → "the god's name standing for his gift, the two words enclosing 'radices incoque'.". *odorato… Baccho* does not frame the line (*Huius* stands first); it encloses *radices incoque*. | minor |
| 281 | n | "'proles… omnis' — 'all his young', framing the line." → "'proles… omnis' — 'all his young', the adjective held to the end of the line.". *proles* is the line's third word; the pair does not frame the line. | minor |
| 281 | i | "it is time to unfold the memorable discovery of the Arcadian master," → "it is time to make known the memorable findings of the Arcadian master,". "unfold the… discovery of the Arcadian master" kept a familiar version's frame; *inventa* is plural. | style |
| 285 | i | "I will unfold the whole tale more fully, tracing it back to where it first began." → "I will unfold the whole story from further back, starting at its very origin.". "tracing it back to where it first began" shared "trace… back… first" with our aeneid-004 `i` for the same words at Aen. 1.372 ("go back and trace it from the first beginning"); *Altius* is "from further back" (the note). | style |
| 291 | l | "the whole on this sure region rests art its safety." → "the whole on this, sure, region rests, art, its safety.". Without commas, "this sure region" read as one phrase; *certam* goes with *salutem*. | style |
| 291 | n | "'certam… iacit… salutem' — 'founds its sure safety', the saving of its bees." → "'certam… iacit… salutem' — 'rests its sure safety', literally 'lays' it, as a foundation is laid: the saving of its bees.". The note said "founds", `l` and `i` "rests"; the note now gives both. | style |
| 295 | i | "and add four windows facing the four winds, to let in a slanting light." → "and set in it four windows, one to each of the four winds, to admit the light aslant.". "add four windows facing the four winds" is a familiar version's wording. | style |
| 299 | i | "Next a young bullock is found," → "Next they look for a young bullock,". *quaeritur* is "is sought" (`l`, `n`), not "is found". | minor |
| 300 | i | "and when it has been beaten to death its insides are pounded to pulp through the unbroken hide." → "and once the blows have killed it, its insides are battered until they break down, while the hide is left whole.". "beaten to death… pounded to (a) pulp through the unbroken hide" is a familiar version's phrase. The new wording says the same plainly; nothing softened (see Advisory). | style |
| 303 | i | "Laid out like this, it is left in the shut room, with broken branches, thyme and fresh cassia strewn beneath its sides." → "So they lay it out and leave it in the closed room, pushing broken twigs, thyme and fresh cassia under its ribs.". Followed a familiar version in shape ("Thus placed, it is left in the closed room… strewn beneath its sides"); *linquunt* and *subiciunt* are active, *costis* "ribs". | style |
| 308 | n | "'tepefactus… umor' — 'the moisture, warmed', framing the line." → "'tepefactus… umor' — 'the moisture, warmed', its two words interlaced with 'teneris… in ossibus'.". *Interea* opens the line and *tepefactus* is its third word: the pair does not frame the line. | minor |
| 308 | i | "mass together and take more and more to the thin air," → "mass together and seize more and more upon the thin air,". "more and more take to the thin air" is a familiar version's phrase; *carpunt* is "seize on" (the note). | style |
| 312 | n | "'prima… proelia' — 'the first engagements', the opening of a fight, framing the line." → "'prima… proelia' — 'the first engagements', the opening of a fight, the adjective put first in the line.". The line ends on *Parthi*, not *proelia*; the pair does not frame it. | minor |
| 312 | l | "when the first the light-armed enter, if ever, battles, Parthians." → "the first the light-armed enter, whenever, battles, Parthians.". "when… if ever" gave *si quando* twice. | style |
| 315 | n | "'hanc… artem' — 'this art', framing the line." → "'hanc… artem' — 'this art', the two words far apart.". *hanc* is the third word of the line; the pair does not frame it. | minor |
| 316 | n | "'experientia' trial, experiment, framing the line." → "'experientia' trial, experiment, the two words enclosing 'ingressus hominum'.". *Unde* opens the line and *cepit* ends it; *nova… experientia* encloses *ingressus hominum*, it does not frame the line. | minor |
| 321 | i | "“Mother, Cyrene, my mother, who dwell in the depths of this pool, why did you bring me into the world, of the gods' illustrious line (if Apollo of Thymbra is truly my father, as you say), only to be hated by the fates?" → "“Mother, Cyrene, my mother, you who keep to the depths of this pool, why did you give me birth from the glorious stock of gods — if Apollo of Thymbra really is my father, as you claim — only for the fates to hate me?". Followed a familiar version in sequence and shape ("who dwell in the depths of this flood, why did you bear me of the gods' glorious line (if…, as you say), to be hated of fate?"). The opening “ is kept. | style |
| 324 | l | "driven has the love gone?" → "driven has the love been?". *pulsus (est)*: "gone" was not in the Latin. | style |

Counts for pass 1: **0 major, 9 minor, 23 style** (32 replacements).

`new-renderings.md`: the 236–238, 281–285, 285–286, 308–311 and 321–324 `i` and the 312–314 `l` cells were updated in place, and a "Reworded in review" line was added. Every row now matches `units.json` (checked by script, `nr029.py` in the scratchpad).

### Findings refused or kept (checked, no change)

- **231 *cogunt* "the beekeepers".** The bees are a possible subject; with *messis* and the whole section on taking the honey, men are likelier. Kept; a reading call.
- **228 *thesauris* "dative or ablative"; 229 *sparsus* middle; 239 *parces futuro*.** Kept (the 239 `i` now follows the note).
- **243 *lucifugis congesta cubilia blattis* with *sunt* understood; 244 *adedit* understood for the drone.** The note says the construction is loose. Kept; the 244 `i` "sits idle at food that is not his" renders *sedens* and is acceptable.
- **241 *recīdere* (from *caedo*), 236 *supra est* prodelision, 243 *stellio et* in two syllables, 297 *parietibus* with consonantal i, 300 *huic* one syllable, 311 *aera* three syllables.** All right.
- **252 the dash and 264 *hic iam* picking up the condition.** Right.
- **254 *carentum*, 262 *stridit*, 240 *contunsos*, 279 *adpone*, 281 *siquem*.** Real forms or Greenough's spellings, as the notes say. *adpone* "Greenough's spelling" kept: it is the unassimilated spelling his text prints.
- **273 `l` "for from one a huge it raises, from its root-clump, forest" (the doubled "from").** The house shows *uno… de caespite* framing; kept.
- **286 `l`** "from the first going back origin" against aeneid-004's `l` "from the first beginning going back": both literal; kept. Only the `i` was moved away (above).
- **289 *circum* with *rura* or with the verb; 291–293 subject *amnis*; 300 *obstruitur* agreeing with the nearer subject; 310 *trunca pedum*; 316 *ingressus* accusative plural; 324–325 two units; 328 *te matre*.** All right.
- **317 `i` "leaving the vale of Tempe"** for *fugiens*: kept ("fleeing" was the familiar wording to avoid).
- **Framing claims.** Checked all ten: 228 *fumos… sequaces*, 247 *laxos… casses*, 253 *dubiis… signis*, 299 *bima… fronte*, 305 *garrula… hirundo* are true; 279, 281, 308, 312, 315 and 316 were wrong and are corrected above.
- **Elision lists.** All 38 were checked word-join by word-join, including the cross-unit *genuist(i) aut* (321/324). All right.
- **Notes.** No ancient author is named. Realia kept general and checked: the Pleiades' dawn rising (May) and dawn setting (November); bees disliking strong smells; the barbed sting; Arachne; galbanum; *defrutum*; the Psithian grape; Aster amellus named from this word (hedged "usually identified"); the Mella by Brescia; Canopus at the western mouth, Pella, the Macedonian kings of Egypt; the delta's seven mouths; Parthian mounted archers; Thymbra near Troy.

### Scansion (all 105 lines hand-scanned)

I ran the scanner on every line (`scan029.py`, report only) and checked every syllable's quantity, not just the costs. **The scanner was wrong in 9 lines; only one of them (270, which it reads right) was flagged, and the drafter had caught three (232, 233, 264).** I added 9 entries to `scan-fixes.json`, appended after G4.204 in line order, in the existing format and with their reasons. They were made by `fixes029.py` (renderer `hs.py`), which asserts:
- each entry's words equal `WORD_RE` on the reading line;
- six feet, 12–17 syllables, one ×, one ‖, a valid foot pattern, and the syllable count and pattern stated in the reason;
- the entry differs from the scanner's output.

Re-dumping the untouched file gave the same bytes.

`scancheck029.py` reproduces the build's scansion step on the reviewed units without writing anything: all 9 fixes apply, no UNRESOLVED report is left, and all 105 lines pass the validator's hexameter test. The one report left is the COSTLY 4.0 at 270, where the scanner is right (below); it does not stop the build. **`build_virgil.py` was not run.**

| key | flagged? | reading |
|---|---|---|
| G4.230 | no (cost 0) | *ōră fŏvē fūmosque*: ō-ră fŏ \| vē fū \| mōs-quĕ mă \| nū prae \| tēn-dĕ sĕ \| quā-cēs (15, D S D S D S). The scanner had *ōrā*, *fōvĕ*, *fŭmos*. Found in review. |
| G4.232 | no (cost 1.8) | *Tā-y̆-gĕ-tē* four syllables, *sĭmŭl*: Tā-y̆-gĕ \| tē sĭ-mŭl \| ōs tēr \| rīs ōs \| tēn-dĭt hŏ \| nēs-tūm (15, D D S S D S). Drafter's reading confirmed. |
| G4.233 | no (cost 1.8) | *Plē-ăs* two syllables, *ĕt* short before a vowel: Plē-ăs ĕt \| Ō-cĕ-ă \| nī sprē \| tōs pĕ-dĕ \| rēp-pŭ-lĭt \| ām-nēs (16, D D S D D S). Drafter's reading confirmed. |
| G4.236 | no (cost 0) | *Īllīs īră mŏdum*, *supra'st*: Īl-līs \| ī-ră mŏ \| dūm sū \| prāst lae \| sae-quĕ vĕ \| nē-nūm (14, S D S S D S). The scanner had *illĭs*, *ĭrā*, *mōdum*. Found in review. |
| G4.238 | no (cost 0) | *vēnīs*, *ănĭmas*: ād-fī \| xae vē \| nīs ă-nĭ \| mās-qu(e) īn \| vūl-nĕ-rĕ \| pō-nūnt (14, S S D S D S). The scanner had *vĕnĭs*, *ānīmas*. Found in review. |
| G4.251 | no (cost 0) | *cāsūs*, *ăpĭbus*: Sī vē \| rō quŏ-nĭ \| ām cā \| sūs ă-pĭ \| būs quŏ-quĕ \| nōs-trōs (15, S D S D D S). The scanner had *căsŭs*, *āpībus*. Found in review. |
| G4.264 | no (cost 0) | *suādebo* with consonantal u: hīc iām \| gāl-bă-nĕ \| ōs suā \| dē-b(o) īn \| cēn-dĕ-r(e) ŏ \| dō-rēs (14, S D S S D S). The scanner had *sŭ-ă-* (15). Drafter's reading confirmed. |
| G4.272 | no (cost 0) | *fēcēre*, *āgrĭcŏlae* (a long by position before gr, as G. 2.459): fē-cē \| r(e) ā-grĭ-cŏ \| lae fă-cĭ \| līs quae \| rēn-tĭ-bŭs \| hēr-bă (15, S D D S D S). The scanner had *fēcĕr(e) ă \| grī cō*. Found in review. |
| G4.286 | no (cost 0) | *prīmā* (ablative), *rĕpĕtens*: ēx-pĕ-dĭ \| ām prī \| mā rĕ-pĕ \| tēns ăb ŏ \| rī-gĭ-nĕ \| fā-mām (16, D S D D D S). The scanner had *prĭmă \| rē pē*. Found in review. |

**The lines the brief named:**
- **270 (COSTLY 4.0): the scanner is right**, no entry: Cē-crŏ-pĭ \| ūm-quĕ thy̆ \| m(um) ēt gră-v(e) ŏ \| lēn-tĭ-ă \| cēn-tau \| rē-ă: D D D D S, a spondaic fifth foot on the four-syllable Greek *centaurēa*. The 267 note says so.
- **232, 233, 264**: the drafter's claims are right; entries above.
- Greek *eu*: none in the part. Initial *Ae-*: 291 *viridem Aegyptum* elided, *Ae-* one long syllable, right. Consonantal i after a prefix: 304 *sūbĭcĭunt* (sub-j-), right; 297 *pār-yĕ-tĭ-bus*, right. Hiatus: none in the part.

**Also confirmed by hand (no entry):**
- 254 *ălĭūs*: the only fit lengthens the short -us at the start of the fourth foot (*grīs ălĭ \| ūs cŏlŏr*); the scanner has it so; the note now says so.
- 234 *sīdūs fugiens* long by position (s + f); 237 *ēt sp-*; 241 *rĕcīdĕr(e)*, *thy̆mo*, *suffīre*; 242 *adēdit*; 243 *stēl \| lyĕt*; 245 *crābro*, *imparibūs s(e)*; 246 *tĭnĭae*; 247 *ărānĕă*; 248 *fuĕrīnt*;
- 257 *cōnexae* (conn-); 265 *hărundĭnĕīs* five syllables; 267 *Prōderit*; 269 *psĭthĭā* ablative with *vite*; 271 *cui* one syllable; 273 *namqu(e) ūn(o) īngentem*; 275 *sūb-lūcet* (the scanner's display divides *su-blu-*, quantity right); 279 *Hūius*, *rādīces*, *incŏque*; 285 *tulerīt cr-*; 287 *Pēllaeī*; 298 *ōb-līquā*; 302 *intē-grām*; 311 *magīs magis*; 312 *effūsūs n-*; 317 *Aristaeūs f-* by position, *Pēnēĭa*; 319 *sācrum*; 321 *Cȳrēnē*; 323 *pĕrhĭbēs*; 329 *Quīn ăg(e) ĕt*; 330 four elisions; 332 *cēpērunt*.

## Pass 2

I re-read all 38 units from scratch against the same list, as if someone else had written them, giving the 32 pass-1 changes the same scrutiny: labels, elision lists, cross-references, `t`→`l`, `l`↔`i`↔`n`, echoes (the new wordings against memory and against aeneid-004), and note lengths (29–140 words). The script was `/tmp/claude-0/-home-user-Lectorium/8d2e380a-6ef2-513c-a033-ed75fe1674f9/scratchpad/edit029p2.py`, with the same assertions (`t`, `ln`, `p`, `v`, top-level fields unchanged; line breaks; no `sc`; note lengths).

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 281 | i | "and how often before now the corrupted blood of slaughtered bullocks has given birth to bees." → "and how, as has often happened before now, the corrupted blood of slaughtered bullocks has given birth to bees.". *quoque modo* is "and in what way" (`l`, `n`); "how often" read as a question about frequency. Missed in pass 1. | minor |

Counts for pass 2 (units): **0 major, 1 minor, 0 style**. `new-renderings.md`: the 281–285 `i` cell was updated to match, and the "Reworded in review" line now says so (all 12 rows re-checked against `units.json`).

**Totals (units, both passes): 0 major, 10 minor, 23 style.**

### Re-checked and kept

- The pass-1 `i` rewordings at 231, 236, 239, 246, 248, 257, 264, 271, 273, 285, 295, 299, 300, 303, 308 and 321. Each still matches `l`/`n`, and none echoes a familiar version or aeneid-004 as far as I can recall. The 300 `i` still says plainly what the Latin says.
- 273 `i` "a purple like the dark violet's": an interpretation of *violae… purpura* that keeps *sublucet*. Kept.
- 291 `l` with commas, and its note "rests… literally 'lays'". Kept.
- 324 `n` *tibi* "dative of possession": a dative of reference would be more exact, but "your love" is the sense either way. Kept.
- 254 note on *aliūs* lengthened; 231 and 267 trimmed notes (nothing true was lost; the 267 note still opens "The print has 'Arentesque'…"). Kept.
- The 9 scan fixes: syllable counts, foot patterns and caesurae re-checked against the reasons; `scancheck029.py` re-run on the final units: all 9 apply, 105/105 lines pass, only the 270 COSTLY report (correct reading) remains.
- Speech marks (“ 321, ” 329; none between) and the advisory verdict (none): unchanged.

### gloss.json (glosser's draft: 141 novel forms, 25 under `__broaden__`)

I checked every entry against the Latin, the reviewed `l`/`n` and the existing entries in `known-forms.json`: lemma, principal parts, quantities, parse, agreement and construction. Every novel form is keyed (141/141, no extras); every entry is under 230 characters; every `__broaden__` value begins with the existing entry verbatim. Edited by `/tmp/claude-0/-home-user-Lectorium/8d2e380a-6ef2-513c-a033-ed75fe1674f9/scratchpad/gloss029.py` (exact replacements, each asserted once; written with `json.dumps(ensure_ascii=False, indent=1)`, same bytes on re-dump before editing).

**15 corrections to novel entries, and 8 new broadenings of known forms (23 gloss changes):**

| form | change and why |
|---|---|
| amello | "(dat. sg., in apposition to nōmen: cuī nōmen amellō)" → "(dat. sg., attracted into the case of cuī: cuī nōmen amellō fēcēre)": not in apposition to *nomen*: a dative drawn into the case of *cui* (the 271 note). |
| defecerit | "— to fail, run out (3rd sg. fut. perf. (or perf. subj.), with prōlēs, in a conditional clause)" → "— to fail, run out; with acc., to fail, desert someone (3rd sg. fut. perf., with prōlēs: sīquem prōlēs dēfēcerit)": the sense here takes the accusative *siquem* (the 281 note), which the entry lacked; in this *si* clause with *habebit* it is future perfect, not perfect subjunctive. |
| defruta | "dēfrūtum, -ī (n.)" → "dēfrutum, -ī (n.)": *dēfrŭtum* has a short u (269 scans *dē-frŭ-tă*). |
| exhaustae | "(perf. pass. part., f. nom. pl., with the bees understood; exhaustae fuerint)" → "(perf. pass. part., f. nom. pl., with the bees understood; with fuerint, fut. perf. pass.: exhaustae fuerint, they have been drained)": the construction (future perfect passive) named, as in the 248 note. |
| fragmenta | "frāgmentum, -ī (n.)" → "fragmentum, -ī (n.)": *frăgmentum* (from *frango*, *frăg-*) has a short a. |
| hortantem | "(pres. part., m. acc. sg., agreeing with the understood object of the bee-keeper's action; parallel to vocantem)" → "(pres. part., m. acc. sg., with vocantem; agreeing with an understood tē, subject of the infinitives incendere and inferre)": there is no understood object: *hortantem… vocantem* agree with the understood *te*, subject of *incendere*/*inferre* after *suadebo* (the 264 note). |
| miserabere | "miserōr, -ārī, -ātus sum — to pity (dep.) (2nd sg. fut. = miserābere)" → "miseror, -ārī, -ātus sum — to pity (dep.) (2nd sg. fut., = miserāberis)": the lemma has a short o; the gloss equated the form with itself instead of giving *miseraberis*. |
| obstruitur | "(3rd sg. pres. pass.; with spīritus as subject, agreeing with the nearer, and nārēs)" → "(3rd sg. pres. pass.; subjects nārēs and spīritus, the verb singular, agreeing with the nearer)": the parse was garbled; both nouns are subjects (the 300 note). |
| phaselis | "(f. abl. pl., with pictīs)" → "(abl. pl., with pictīs)": *pictis* does not show the gender, and *phaselus* is usually masculine. |
| pleas | "Plēias, -adis (f.) — one of the Pleiades (nom. sg., Greek; in apposition to Taygetē)" → "Plēias, -adis (f.) — one of the Pleiades (nom. sg., Greek, in the short form Plēas, two syllables; in apposition to Taygetē)": the printed form *Pleas* (two syllables, the 231 note and G4.233 scansion) was not accounted for. |
| sparsus | "(perf. pass. part., m. nom. sg., with the bee-keeper, 'you', as subject; sparsus … ōra)" → "(perf. pass. part., m. nom. sg., agreeing with 'you', the subject of fovē; middle sense, 'having sprinkled yourself': haustū sparsus aquārum)": *ora* is the object of *fove*, not of *sparsus*; the middle sense (the 228 note) added. |
| thesauris | "(abl. pl., place where, with mella)" → "(dat. or abl. pl.: servāta mella thēsaurīs, the honey stored in the treasuries)": the 228 note leaves it dative or ablative (with *relines* or *servata*); the gloss pinned it to place where. |
| tignis | "(abl. pl., with suspendat, 'from the beams')" → "(dat. or abl. pl., with suspendat, 'from the beams')": the 305 note calls it dative; either case is possible. |
| tiniae | "tinea, -ae (f.)" → "tinea (tinia), -ae (f.)": Greenough prints *tinia*; the lemma now shows his spelling. |
| contunsosque | "contundō, -ere, contudī, contūsum" → "contundō, -ere, contudī, contūsum (contunsum)": the printed form is from the older participle *contunsus* (the 239 note). |
| ingressus (`__broaden__`, new) | " · also ingressus, -ūs (m.) — a going in, beginning (acc. pl.: ingressūs cēpit, took its first steps)" appended to the existing entry: the existing entry is the deponent participle only; here it is the noun's accusative plural (316). |
| foros (`__broaden__`, new) | " · also of a beehive, the rows of cells (forōs complēbunt)" appended to the existing entry: the existing entry gave only the ship's sense; 248 is the bees' cells. |
| cogunt (`__broaden__`, new) | " · also to gather, collect (fētūs cōgunt, they gather the produce)" appended to the existing entry: the existing entry ('drive together, compel') does not cover 'gather' (231). |
| trunca (`__broaden__`, new) | " · also maimed, lacking, + gen. (trunca pedum, footless)" appended to the existing entry: 'lopped, stripped of branches' does not cover *trunca pedum* (310). |
| viscera (`__broaden__`, new) | " · also nom. pl. (tunsa … viscera, the innards)" appended to the existing entry: the existing entry gave acc. pl. only; 302 is nominative. |
| venenum (`__broaden__`, new) | " · also acc. sg. (venēnum … inspīrant)" appended to the existing entry: the existing entry gave nom. sg. only; 236 is accusative. |
| multa (`__broaden__`, new) | " · also adverbial n. acc. pl., much, hard (multa querēns, multa reluctantī)" appended to the existing entry: the adverbial use at 301 and 320 was not covered. |
| artis (`__broaden__`, new) | " · also m. abl. pl. (parietibus artīs, with close walls)" appended to the existing entry: the existing adjective reading is f. only; *paries* is masculine (297). |

**The coordinator's doubts:**
- *hortantem*: corrected (above). It agrees with an understood *te*, not with an object.
- *thesauris*: corrected to dat. or abl., as the 228 note has it.
- *perempto*: the broadening reads m. dat. sg. agreeing with *huic*, as the 300 note does. Right; unchanged. The old ablative-absolute reading stays in front, as `__broaden__` requires.
- *centaurea*: the entry has no line reference. Its parse (n. acc. pl. with *olentia*, an object of *admiscere* in the 267–270 list) is right, so unchanged. The word is in line 270; 267 is where its unit begins, and the glossary entry, which is general to the form, names no line.
- *obstruitur*, *defecerit*: corrected (above).
- *passos*: right (*pando*, *passus*, spread out to dry, m. acc. pl. with *racemos*); unchanged.

**Checked and kept:** the other 126 novel entries, among them *relines* (relinō, relēvī), *recidere* (recīdō), *carentum*, *visenda*, *proderit* (impersonal with the infinitive), *adfixae*, *amello*'s lemma, *cyrene* (voc.), *peneia*, *tempe*, *pellaei*, *blattis*, *casses*, *taedia*, *suadebo*. The other 25 broadenings are also kept, all correct: *arentesque*, *futuro*, *inanes*, *lapsi*, *messis* gen. sg., *mortalis*, *nares*, *nigrae*, *odorato*, *positum*, *praeclara*, *psithia*, *quo* (abl. of degree), *recentes*, *sequaces*, *servataque*, *stridentia*, *tenuemque*, *thymbraeus*, *tonsis*, *vites* and the rest. *quo* (483 characters) and *tonsis* (260) are over 230 only because the old entries are kept whole; the build allows this for `__broaden__`. Among the known forms that were not broadened, *fuerint* already covers "with a perf. part." (248), and *iacit* 'throw' was left as it is (291 "lays": a stretch, not a gap).

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **Print issue:** G. 4.268 *Arentesque* corrected through `emend.json` (run decision); note opening confirmed.
- **Reading calls, for the owner to overrule:**
  - 231 *cogunt* = the beekeepers;
  - 234 *sidus fugiens… Piscis* (which stars is disputed);
  - 243 *congesta cubilia* with *sunt* understood;
  - 249 *foros* = rows of cells (now also in the glossary);
  - 254 *aliūs* lengthened at the start of the fourth foot (the only fit);
  - 271 amellus = Italian aster (hedged);
  - 285 *Arcadii magistri* = Aristaeus;
  - 289 *circum* with *rura* or the verb;
  - 291 *iacit… salutem* "rests / lays its safety";
  - 300 *perempto* dative with *huic*;
  - 228 *thesauris* and 305 *tignis* dative or ablative.
- **Scansion:** 9 hand scansions added (G4.230, 232, 233, 236, 238, 251, 264, 272, 286). 270 is left to the scanner: COSTLY 4.0, a correct spondaic line, which does not stop the build.
- **Scanner watch list, added:**
  - wrong natural quantities with no flag in 6 lines (G4.230, 236, 238, 251, 272, 286);
  - *suadeo* given three syllables (G4.264, again after G4.200 *suavibus*);
  - all 9 errors here were missed by the flags; every line needs a syllable-by-syllable check.
- **Drafter watch list, added:**
  - "framing the line" claimed for six pairs that do not stand at the line's ends (279, 281, 308, 312, 315, 316);
  - a present verb given a perfect in `l` (231 *ostendit*);
  - `i` "is found" for *quaeritur* (299);
  - `i` adding an object the note does not have (239 "spare them");
  - `i` "how often" for *quoque modo* (281, found in pass 2);
  - the drafter's hand scansion found a six-foot fit for every line but did not compare quantities with the scanner's (six wrong lines missed).
- **Glosser watch list, added:**
  - an understood subject read as an understood object (*hortantem*);
  - an object given to the wrong verb (*sparsus… ora*);
  - "in apposition" for an attracted dative (*amello*);
  - a case pinned where the note leaves two (*thesauris*, *tignis*);
  - false macrons (*dēfrūtum*, *frāgmentum*, *miserōr*);
  - known forms whose new sense or case here went unbroadened (*ingressus* noun, *foros*, *cogunt*, *trunca*, *viscera*, *venenum*, *multa* adverbial, *artis* m.).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
- **Unresolved:** nothing blocking. The build has not been run.
