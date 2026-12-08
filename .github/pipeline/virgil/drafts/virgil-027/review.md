# virgil-027 (G. IV.1–115): adversarial review, 2026-12-08

## Pass 1

I checked all 47 units and the top-level fields (`title`, `titleEn`, `part`, `about`). For each unit I checked:
- every grammatical label, quantity, elision list, "framing" and "between" claim, cross-reference and realia claim in `n`;
- `t`→`l` word by word (nothing dropped, nothing added without brackets, the same line breaks);
- `l`↔`i`↔`n` agreement;
- remembered English in `i`.

I also hand-scanned all 115 lines against the scanner's output. No modern translation was opened and nothing was looked up on the web. The remembered-English checks were made from memory only.

The cross-references were checked in `source/virgil-greenough.json` and are all right: G. 1.4 *apibus quanta experientia parcis*; Maecenas at G. 1.2, 2.41, 3.41; G. 2.9 *Principio*; G. 2.213 *casias* for bees; G. 1.397 and 2.121 *tenuia*; G. 3.450 *Idaeasque pices*; Ecl. 9.30 *taxos*. `titleEn`/`part` carry the cite from `parts.json` (`G. IV.1–115`) in the published pattern.

The part has no speeches, so no speech marks are needed. It is all the poet's voice, with Maecenas addressed at 2. `p` is set at 1, 8, 51, 67, 88 and 103, and nowhere else. Advisory: none, as the drafter found. Procne (15) is a one-clause allusion with no detail; the killing of the worse king (90) and the tearing-off of the kings' wings (106–107) are husbandry, told in a word.

I edited `units.json` by script, `/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/edit027.py`. It makes exact replacements, each old string asserted to occur once in its field, and writes with `json.dumps(ensure_ascii=False, indent=1)`. Re-dumping the untouched file gave the same bytes. The script asserted:
- `t`, `ln`, `p`, `v`, `title`, `titleEn` and `part` are unchanged;
- each `l` has as many line breaks as its `t`, and no `i` has one;
- every note is 15–140 words;
- no `sc` exists.

**`draft.py` predates this review. Do not re-run `make_units.py`.**

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 13 | n | "jussive subjunctive with three subjects" → "with several subjects: the lizard, the birds, Procne". There are four subject nouns (*terga*, *meropes*, *volucres*, *Procne*). | minor |
| 13 | n | "'picti… lacerti' framing the line" → "enclosing 'squalentia terga'". *picti* is the line's third word, so the pair does not frame the line (drafter watch list: check "framing" claims). | minor |
| 3 | l | "Things to be wondered at, for you, of light the spectacles of things" → "Worth wondering at, …". "Things" made *admiranda* a noun, against the note ("the gerundive used as an adjective" with *spectacula*). `new-renderings.md` row updated. | minor |
| 58 | l | "you wonder at the cloud" → "you will wonder at the cloud". *mirabere* is future, as the note says. | minor |
| 67 | l | "straightaway both the feelings…" → "and straightaway the feelings…". The `l` dropped the *-que* of *continuoque* and added a "both" that has no Latin. | minor |
| 86 | i | "…brought to a standstill by a toss of a little dust." → "…when you throw a little dust over them." The draft was a near-verbatim echo of "by the tossing of a little dust", which `new-renderings.md` lists as avoided. Row updated. | minor |
| 109 | i | "Let gardens fragrant with saffron flowers tempt them" → "Let gardens breathing the scent of saffron blossom draw them". "gardens fragrant with saffron flowers" is close to a familiar version. | minor |
| 1 | l | "this too, Maecenas, look upon, this part." → "…look upon, (this) part." The Latin has one *hanc*; the repetition is now bracketed. Row updated. | style |
| 1 | n | "the patron named near the start of every book (G. 1.2, 2.41, 3.41)" → "named early in every book". Lines 2.41 and 3.41 are not the start of their books. | style |
| 6 | n | "here the sense is plainly 'unfriendly'" → "most likely 'unfriendly'". The note itself says *laevus* can be either favourable or unfavourable, so "plainly" overstated (see reading calls). | style |
| 45 | l | "with smooth their cracked chambers" → "the cracked chambers". "their" is not in the Latin. | style |
| 58 | l | "From here, when," → "Next, when,". This follows the note ("'Hinc' — 'next'") and `i` ("Then"). | style |
| 58 | n | "'mirabere' is the old form of 'miraberis'" → "the other form of 'miraberis', common in verse". The -re ending is a regular alternative rather than an archaism. | style |
| 33 | i | "or woven from pliant osier" → "or plaited from supple willow shoots". "pliant osier" is the stock wording. | style |
| 103 | i | "keep their fickle spirits from this idle game" → "keep their restless hearts from this empty game". The draft was near a familiar version. | style |
| 107 | i | "take the high road" → "take the road up into the sky". In English "the high road" means the main road, so it misleads. | style |
| about | — | "by clipping the kings' wings" → "by pulling off the kings' wings". *eripe* means tear away; the note, `i` and the drafter's advisory all say "pull off". | style |

Counts: **0 major, 7 minor, 10 style** (17 replacements across 14 unit fields and `about`).

`new-renderings.md`: the 4.1–2 and 4.3–5 `l` cells and the 4.86–87 `i` cell were updated in place. "by a toss of a little dust" was added to the avoided phrasings, and a "Reworded in review (pass 1)" line was added at the end. The rows now match `units.json` exactly (checked by script).

### Findings refused or kept (checked, no change)

- **90 `l` "in the empty let him reign in the hall"** (*in* given twice). Kept: the order shows the hyperbaton, and the doubled preposition reads like the house's doubled "of" for a framed genitive (3 "of light the spectacles of things").
- **21 `l` "may invite them", 109 "Let invite them", 45 "warming them".** Kept: in each the object is understood from the context, and house `l` supplies such pronouns.
- **4 *poetic plural* for *caelestia dona*.** Kept: true enough of a single gift, honey.
- **36 the gerundive *metuenda* with dative *apibus* "by the bees".** Right: this is the dative of agent.
- **40 *nec tantum dulcia, quantum et liquida…***, read as "not so much sweet as clear". Kept: this is the plain reading of *tantum… quantum*, and the `i` follows it.
- **43 *fōvēre* as the perfect.** Confirmed by the metre: the present *fŏvēre* gives no fit (*sūb tēr | rā fŏ vē…* fails).
- **55 *lĕves*.** Confirmed by the metre (foot 1 *sūm-mă lĕ*). *lēves* "smooth" cannot open a dactyl here.
- **99 *lita corpora*.** The drafter's construction is right: the neuter *lita* cannot go with *aliae*, so *corpora* is nominative with it, not an accusative of respect.
- **91 *Alter* = the better king.** Kept: the gold-spotted king is the one Virgil goes on to call *melior*.
- **82 `i` "move through the middle of the lines"** (no verb of motion in the Latin). Kept: `i` may make *per medias acies* idiomatic.
- **Elision lists.** All 47 were checked line by line, and none is wrong or incomplete.
- **Notes.** All are 47–120 words. No ancient author is named for an outside claim. Honey as dew, Procne as the swallow, the "king" as really a queen, propolis, Ida's pitch, the yew, Cybele's cymbals and Priapus at Lampsacus are all kept general and true.

### Scansion (all 115 lines hand-scanned)

I added 9 entries to `scan-fixes.json`, appended after G3.422 in line order, in the existing format: one string per reader word, an elided syllable unmarked, ‖ at the caesura. They were made by `/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/fixes027.py`. That script asserts that each entry's words equal `WORD_RE` on the archived line, that it has six feet, 12–17 syllables and one ×, and that its foot pattern is valid. Re-dumping the untouched file gave the same bytes.

`/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/scancheck027.py` reproduces the build's scansion step on the reviewed units without writing anything:
- it runs `scan_story`, applies the fixes with the build's word check, and applies the validator's hexameter test;
- result: all 9 entries apply, no UNRESOLVED or COSTLY report is left, and all 115 lines pass.

`build_virgil.py` was not run.

| key | flagged? | reading |
|---|---|---|
| G4.4 | COSTLY 2.0 | Scanner right; entered so the reading is on record (as G3.422). māg-nă-nĭ \| mōs-quĕ dŭ \| cēs tō \| tī-ŭs \| (que) ōr-dĭ-nĕ \| gēn-tĭs (15, D D S S D S); *tōtīus* has the long ī, which the metre requires. Drafter confirmed. |
| G4.38 | UNRESOLVED | *tenuia* with consonantal u (as G1.397, G2.121): nē-quī \| qu(am) īn tēc \| tīs cēr \| tā-tīm \| tēn-vĭ-ă \| cē-rā (13, S S S S D S). Drafter confirmed. |
| G4.37, 39, 40, 41 | carriers | These share the 37–41 unit with 38, so the build leaves that unit with no `sc` (37 is split across two units; its whole line is entered). The scanner's fits are right: 37 (17, D D D D D S), 39 (14, S D S S D S), 40 (13, S S S S D S), 41 (15, S D S D D S). |
| G4.45 | no (cost 0) | *rīmōsa*, *cŭbīlia*: Tū tă-mĕn \| ēt lē \| vī rī \| mō-să cŭ \| bī-lĭ-ă \| lī-mō (15, D S S D D S). The scanner had *rĭmŏsā* and *cūbĭlia*. Drafter confirmed. |
| G4.73 | no (cost 0.6) | *coeunt* three syllables: tūm trĕ-pĭ \| d(ae) īn-tēr \| sē cŏ-ĕ \| ūnt pēn \| nīs-quĕ cŏ \| rūs-cānt (15, D S D S D S). The scanner used synizesis (14). Drafter confirmed. |
| G4.86 | no (cost 0) | *mōtus*, *ănĭmōrum*: Hī mō \| tūs ă-nĭ \| mō-r(um) āt \| qu(e) haec cēr \| tā-mĭ-nă \| tān-tă (14, S D S S D S). The scanner had *mŏtŭs ānī-*. Drafter confirmed. |

**The lines the brief named.**
- 29 *Eurus*: Greek *eu* as one syllable, *Neptun(o) immerserit*. The scanner is right.
- There is no initial *Ae-* in the part, and no hiatus.
- Consonantal i after a prefix occurs in 26 *cōnice* and 46 *superinice* (*-rīn-* long by the hidden j). The scanner is right in both.

**Confirmed correct by hand (no entry): every other line.** Among them:
- 1 *āĕrĭī*; 6 and 19 *tenuis* in three syllables;
- 14 *mĕrŏpēs*, *volŭcres* with the 6th foot lengthened before *cr*;
- 36 *hiems* in two syllables; 51 *hiemem* in three;
- 42 *Saep(e) ĕtĭ(am) ēffossis*, *vēr(a) ēst*, *lătēbris*; 43 *fōvēre*; 44 *pūmicibus*, *exēsae*;
- 49 *ŭb(i) ŏdor*; 55 *lĕvēs*, *nēscĭŏ*; 58 *căvĕīs*; 63 *mĕlīsphylla* (*-lis-* long before *ph*) elided, *cērinthae* elided;
- 64 *tinnītus*, *ci(e) et*; 65 *consīdent*; 67 *ăd pūgn-* long by position; 80 *āĕrĕ*; 81 *plŭĭt*, *īlice*;
- 84 *usqu(e) ăde(o) obnīxi*; 88 *ăcĭē*; 89 *prōdigus*; 90 *vacuā*; 92 *gener(a) hīc*; 94 *dēsĭdĭā*;
- 98 *ălĭ(ae) ēt*; 99 *lĭta*; 100 *sŭbŏles*; 102 *lĭquĭd(a) et*; 108 *īr(e) ĭter*;
- 111 *Hellespontiaci* (six syllables), *Prĭāpī*; 112 *thy̆mum*; 113 *cui* as one syllable.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **Reading calls, for the owner to overrule** (the drafter's, confirmed in review):
  - 7 *numina laeva* read as "unfriendly powers", with the note saying left could be lucky or unlucky; the note now says "most likely" rather than "plainly".
  - 43 *fovere* = perfect *fōvērunt* (by the metre).
  - 45 *lēvi* "smooth"; 55 *lĕves* "light", nominative with *illae* (by the metre).
  - 91 *Alter* = the better king.
  - 96–99 *lita corpora*: *corpora* nominative in apposition to *aliae*, not an accusative of respect (the neuter *lita* requires it).
  - 100–102 *nec tantum dulcia, quantum et liquida…* = "not so much sweet as clear".
  - 113 *tecta… circum* taken as a postponed preposition (*circum* as an adverb with *tecta* the object of *serat* is possible).
  - 64 the cymbals "thought to make a swarm settle"; 86–87 the dust left unexplained.
- **Scanner watch list, added:**
  - *coeunt* run into two syllables by synizesis (G4.73, unflagged);
  - wrong natural quantities with no flag: *rĭmŏsa*/*cūbĭlia* (G4.45), *mŏtus*/*ānīmorum* (G4.86);
  - *tenuia* again UNRESOLVED (G4.38, as G1.397, G2.121).
  - 3 of 3 errors were unflagged; the COSTLY flag (G4.4 *tōtīus*) was a right fit.
- **Drafter watch list, added:**
  - count the subjects before writing "with three subjects" (13);
  - in `l`, give a gerundive that agrees with a noun as an adjective, not as a noun ("Things to be wondered at", 3);
  - don't drop a *-que* in `l` or put "both" where the Latin has none (69);
  - check `i` against the drafter's own "avoided" list in `new-renderings.md` (86–87 used one of the listed phrasings);
  - avoid "the high road" for a literal road on high.
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.

## Pass 2

I re-checked all 47 units and the top-level fields from scratch, against the same list as pass 1: every grammatical label, quantity, elision list and cross-reference in `n`; `t`→`l` word by word; `l`↔`i`; remembered English in `i`; note lengths. Cross-references were re-checked in `source/virgil-greenough.json` (G. 1.2, 1.4, 2.9, 2.41, 2.213, 1.397, 3.41, 3.450, Ecl. 9.30): all right. Paragraph marks (1, 8, 51, 67, 88, 103) match the archive; the small-letter notes at 65 and 82 are right (64 *circum.*, 81 *glandis.*). No modern translation was opened; nothing was looked up.

`units.json` was edited by script (`edit027p2.py` in the session scratchpad): exact replacements, each asserted once; `t`, `ln`, `p`, `v`, `title`, `titleEn`, `part`, `about` asserted unchanged; `l` line breaks equal to `t`'s; notes 15–140 words; no `sc`. `new-renderings.md` needed no change (no row touches these fields).

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 58 | l | "Next, when, sent out…" → "Next, when, now sent out…". *iam* was dropped from `l`. | minor |
| 67 | i | "you can tell at once, long beforehand, what…" → "you can tell at once from far off, before it begins, what…". `l` and `i` disagreed on *longe* ("from far off" / "long beforehand"); `l` has the plain sense, *prae-* gives "before". | minor |
| 67 | n | "'licet… praesciscere' — 'it is possible to know beforehand'" → "'licet longe praesciscere' — 'one may know beforehand from far off'". The note now accounts for *longe*, in step with `l`/`i`. | minor |
| 91 | n | Added: "The last syllable of 'melior', short in prose, counts long here, at the line's main pause." The scansion at 92 (*hic mĕlĭōr ‖ īnsignis*) lengthens *-or* at the hephthemimeral caesura; the reader sees the long mark, so it is worth one sentence (now 120 words). | style |
| 62 | l | "Here you the ordered sprinkle flavours" → "Hither you…". *Huc* is "to here", as the note says ("to this place"). | style |
| 1 | n | "'next, straight on', from Book III." → "'next, straight on', i.e. going straight on from Book III." The old wording could be read as saying the word was taken from Book III. | style |
| 107 | n | "'altum… iter' — 'the high road'" → "'the road on high'". This is the same reason pass 1 gave for changing `i` ("the high road" in English means the main road). | style |

Counts for pass 2: **0 major, 3 minor, 4 style** (7 replacements in 6 unit fields).

### Findings refused or kept (checked, no change)

- **37 *Utraque* "long by position before tr"** (scan-fixes G4.37 reason). Strictly the syllable is common (mute plus liquid). It is long here, the reason's scansion is right, and the wording does not affect `sc`. Kept.
- **77 *erumpunt portis* "ablative of separation"**. An ablative of the way by which ("through the gates") is also possible. The `l` "out of the gates" fits both readings. Kept.
- **32 *insignibus alis* "ablative of description"**. Kept: this is defensible, and the `i` "marked out by their wings" fits it.
- **90 doubled "in" in `l`, 4 *poetic plural*, 99 *lita corpora* nominative, 43 *fōvēre* perfect, 55 *lĕves*.** I re-checked these independently and agree with pass 1.
- **`i` echoes.** I re-checked every `i` against memory of the familiar versions. Beyond pass 1's rewordings, I found no distinctive echo; 6, 80–81, 86–87, 90 and 106 are all clear of the stock wordings.

### Scansion

I hand-scanned all 9 G4.* entries in `scan-fixes.json` again. In each, the words match the line, the number of `sc` strings matches the reader's words, the syllable counts and foot patterns are as stated, and the caesura marks are placed rightly: G4.4 (D D S S D S), G4.37 (D D D D D S), G4.38 (S S S S D S, consonantal u in *tenuia*), G4.39 (S D S S D S), G4.40 (S S S S D S), G4.41 (S D S D D S), G4.45 (D S S D D S), G4.73 (D S D S D S), G4.86 (S D S S D S; *mōtūs* is nom. pl., so its *-ūs* is long by nature as well). All are confirmed.

I also re-ran `scan_latin.py` (report only, on a scratch copy) and read every line's fit. Beyond the entered lines I found no error. I checked these by hand: 29 (*Eurus*), 51, 67, 70, 72, 81, 87, 89 (*eum* not elided; correct), 90, 92 (*melior* lengthened at the caesura, cost 0.3, right), 99, 107, 112, 113 (*cui*), 115.

### Gloss corrections (gloss.json)

Parse errors, corrected in place:
- **admiranda**: "n. nom. pl." → "n. acc. pl." (*spectacula* is the object of *dicam*).
- **atterat, decutiat**: "jussive" → "in a relative clause after quō" (9–12 *quo neque sit… decutiat… atterat*).
- **immitibus**: "abl. pl." → "m. dat. pl., with nīdīs" (the note's dative, "for the nests").
- **lita**: "n. acc. pl." → "n. nom. pl., with corpora". This matches the reading the review confirmed (*corpora* nominative in apposition).
- **squalentia**: "n. acc. pl." → "n. nom. pl., with terga" (*terga* is the subject of *Absint*).
- **virentia**: "n. acc. pl." → "n. nom. pl., with stagna" (subject of *adsint*).
- **__broaden__ effossis**: the addition said "abl. abs. with latebrīs". Here the phrase is an ablative of place ("in dug-out hiding-places", as the note says), so it now reads "also f. abl. pl., with latebrīs, abl. of place ('in hiding-places dug out')".

Over 230 characters, so the additions were shortened (each old entry kept whole, then " · "):
- **fovere**: "· also 3rd pl. perf. (= fōvērunt)".
- **fuerint**: "· also with a perf. part. (seu … fuerint … texta)".
- **possint**: "· also in a purpose clause after ut".
- **suta**: "· also adj., n. nom. pl. ('stitched')".

Checked by script: all 153 novel forms are present with no extras; every `__broaden__` value begins with the current `virgil-glossary.json` entry plus " · "; every value is ≤230 characters.

### For QUESTIONS.md, additions from pass 2

- **Reading call, for the owner to overrule**: 70 *longe praesciscere* is read as "know beforehand from far off" (`l`, `i` and the note now agree). "Long beforehand" is the alternative.
- **Glosser watch list, added**:
  - give a participle the case of its noun in this line, not a default accusative (*squalentia*, *virentia*, *lita*, *admiranda*: 4 nominative/accusative slips);
  - a subjunctive in a relative clause after *quō* is not jussive (*atterat*, *decutiat*);
  - say an ablative is absolute only when it is (*effossis*);
  - keep `__broaden__` values ≤230 characters (4 were over).
- **Drafter watch list, added**:
  - `l` dropped *iam* (58);
  - `l` and `i` disagreed on an adverb (*longe*, 70).
