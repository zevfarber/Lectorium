# virgil-022 (G. III.95–178): adversarial review, 2026-12-08

I made two full passes over all 31 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line", "between" and "framing" claim (against the line numbers), attribution and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all in the lines most often quoted (103–112 the chariot race, 113–117, 146–153 the gadfly and Io, 163–178 breaking the steers);
- speech marks, paragraphs and the print.

All 84 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Remembered-English checks were made from memory only. Cross-references were checked against the archives and the published parts (see below).

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/69f6c148-00df-53d8-a8b6-8c85addd605e/scratchpad/edit022.py`, then `edit022b.py` for the second pass, which reverted one of the first pass's changes). The scripts change `l`/`i`/`n` by exact replacement (each old string asserted to occur once) and write with `virgil_lib.jdump`. Re-dumping the untouched file gave the same bytes, so the format is unchanged. The scripts asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`/`about`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is still 113–117 at 136);
- no `sc` exists.

There are 19 replacements in 14 units (18 fields). `about` is unchanged (checked; every claim is borne out by the text). There are no speeches and no speech marks: the whole part is the poet's own voice. `p` is right at 95, 123, 138 and 157, and on nothing else. Advisory: none, agreed.

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`: it would overwrite these edits. `units.json` is the source of record for this part.

## Print decisions

Rulings follow the Georgics precedents (G. 1.144, 1.172, 1.409, 1.463, 2.149, 2.299, 2.433, 2.436, 3.14, 3.59, 3.83): where Greenough's page cannot be confirmed, no mark is added or changed under rule 5. `t` stays as archived, `l`/`i` read the sense, and the note says so. Rule 5b ("misprint…, corrected here") is kept for errors whose correction is certain and touches one letter or one mark (Ecl. 3.74, G. 2.383, 2.438, 2.494).

- **114 *victor* / 115 *Frena*, no mark where a sentence ends. Agreed with the drafter: not added under rule 5.**
  - 113–114 (Erichthonius) is complete; capital *Frena* begins a new sentence with its own verb *dedere*.
  - Nothing is missing on the page as archived but a mark, and the page cannot be confirmed (as G. 1.409, 2.149, 3.83). Whether a full stop or a semicolon was meant is not certain either, so it is not a rule-5b case.
  - `l` supplies a full stop, `i` makes two sentences, and the 113 note opens by saying so. The unit runs 113–117 (five lines) for want of a cut at 114.
- **146 *ilicibusque; virentem*, a semicolon where the sense runs on. Agreed: kept as printed, not ruled a rule-5b misprint.**
  - *ilicibusque virentem… Alburnum*, "Alburnus green with holm-oaks", is one phrase, and *Est… plurimus… volitans* runs on to 150. The semicolon is certainly wrong.
  - It is a single mark, so it is the best rule-5b candidate in the part. It is still kept, like the single wrong marks at G. 1.463 and 3.59: the archive is the TEI, the page cannot be confirmed, and nothing is lost (no cut could be made there in any case, since the unit must run to 150).
  - `l`/`i` run on, and the 146 note says so. For the owner: if he wants the Ecl. 3.74 treatment, only the note's sentence changes ("The print has a semicolon after 'ilicibusque', a misprint, removed here").
- **162 *herbas:* / 163 *Tu*, a colon before a capital. Agreed: kept, and not a print issue in substance.**
  - A colon is defensible where Virgil turns from the herd to the farmer (*Cetera… : Tu…*), and the capital is no error worth ruling on: the unit boundary is the same whatever the mark.
  - `l` keeps the colon, `i` ends with a full stop, and the 162 note says so.
- **Greenough's spellings, kept** (the drafter's list is right):
  - *umescunt* (111), *obtunsior* (135), *adsuerint* (168), *mulctraria* (177), *glaebis* (161), *circlos* (166), *adsurgere* (109);
  - the -is accusatives *artis*, *hostis*, *fortis*, *omnis* (123), *florentis*, *inertis*, *rapacis*, *horribilis*, *viridis*, *dulcis*;
  - the *-ere* perfects *corripuere*, *dedere*, *docuere*, *legere*, *dixere*, *vertere*.
- No small letter after a stop, no bracketed line, and no other missing or doubtful mark.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 118 | i | "however often the other has driven a beaten enemy before him" → "however often the old horse has driven…". The note (rightly) takes *ille* as the older horse; "the other" in `i` did not say which horse, and read most naturally as the young one just named. Added to the review table | minor |
| 152 | l | "for the Inachian Juno, plague devising, heifer." → "for the Inachian, Juno, plague devising, heifer." The draft's wording made *Inachiae* seem to go with *Iuno*; the note (rightly) has it with *iuvencae*. Row updated | minor |
| 162 | n | "'Cetera… armenta'… framing the line." The line ends with *herbas*, so it is not framed → "with 'pascuntur viridis' between" | minor |
| 162 | n | "'viridis… herbas'… with 'per' between": *armenta* is between too → "with 'armenta per' between" | minor |
| 166 | n | "'laxos… circlos' — 'loose rings', framing the line": *Ac primum* stands before *laxos* → "around 'tenui de vimine'" | minor |
| 170 | n | "'rotae… inanes'… framing the line": *atque illis iam saepe* stands before *rotae* → "around 'ducantur'" | minor |
| 172 | l | "afterwards, under a strong straining load, the beechen axle" put "straining" with the load; the note (rightly) has *nitens* with *axis* → "afterwards, straining under a strong load, the beechen axle". Added to the review table | minor |
| 103 | i | "throbbing fear drains their leaping hearts?" (the drafter's own avoided phrasing, "throbbing fear drains… bounding hearts", with one word changed) → "their leaping hearts are drained by the pounding of fear?". Row updated | style |
| 106 | l | "give the reins; flies with force" → "give the reins, flies with force" (the Latin has a comma, *lora, volat*) | style |
| 110 | l | "is raised; they grow wet" → "is raised, they grow wet" (the Latin has a comma, *tollitur, umescunt*) | style |
| 110 | n | "'umescunt'… Greenough's spelling of 'umesco' without an h ('humesco')": *umesco* is the ordinary spelling (Lewis & Short), not a Greenough peculiarity → "from 'umesco' (later also spelled 'humesco')" | style |
| 132 | i | "at the time when the threshing-floor groans under the heavy pounding of the grain, and the empty chaff is tossed into the rising west wind." (the frame of a familiar "the empty chaff is tossed to the rising Zephyr") → "at the season when the threshing-floor groans under the heavy beating of the grain and the empty husks fly up on the freshening west wind." Added to the review table | style |
| 135 | i | "and stores it deep within." (a familiar "store it deep within") → "and lays it away deep inside." Added to the review table | style |
| 143 | i | "They graze them in empty glades and beside brimming rivers, … where caves give them shelter and the rocks cast a long shadow." (a familiar "beside brimming rivers… caves give shelter, and the rocky shade stretches far") → "They graze them in empty glades and along rivers running full, … where caves cover them over and the rocks stretch their shadow out." Added to the review table | style |
| 154 | i | "or when the stars are bringing on the night." (a familiar "when the stars bring on / usher in the night") → "or as the stars lead in the dark." Added to the review table | style |
| 167 | l | "yoke them matched" ("them" is not in the Latin; the object *iuvencos* comes at the end) → "yoke as a pair". Added to the review table | style |
| 167 | i | "then, when their free necks have grown used to service, couple the young bullocks in matched pairs, fastened by those same collars, and make them keep step together;" (the sequence of a familiar "when their free necks are used to servitude… linked by the collars themselves… make them keep step") → "then, once their necks, free till now, are used to bondage, pair the young bullocks off, tied by those very collars, and drive them to match their pace;". Added to the review table | style |
| 170 | i | "and let them often draw empty wheels across the ground, just marking their tracks on the top of the dust;" (very close to a familiar "let them often draw empty wheels over the ground, marking their tracks on the surface of the dust") → "and have them haul a cart with nothing on it, time and again, over the ground, its wheels leaving only a light print on the top of the dust;". Added to the review table | style |
| 172 | i | "and let a bronze-fitted pole draw the coupled wheels." (a familiar "a brazen pole draw the coupled wheels") → "and a bronze-shod pole pull the paired wheels behind it." Added to the review table | style |

Counts: **0 major, 7 minor, 12 style** (19 replacements in 14 units: 162, 167, 170, 172 and 110 two each).

Second-pass correction of my own first pass: I had changed the 172 note's "'valido… sub pondere'… framing 'nitens'" to "framing 'nitens sub'". That was wrong (*sub* is part of the quoted phrase, so the draft was right), and `edit022b.py` reverted it.

In `new-renderings.md`, the rows for 3.103–106 and 3.152–153 were updated, each saying what changed in review. A "Reworded in review" table was added for 118–122, 132–134, 135–137, 143–145, 154–156, 167–169, 170–171 and 172–173.

## Attributions and realia checked

- **Aen. 5.144–145 = G. 3.103–104 (with *Non tam praecipites biiugo* for *Nonne vides, cum praecipiti*), and Aen. 5.137–138 *exsultantiaque haurit / corda pavor pulsans***: right; "almost word for word" is fair.
- ***nec mora nec requies*, Aen. 5.458 and 12.553**: right.
- **G. 1.56 *Nonne vides*; G. 1.59 Epirus and its mares; G. 2.259 *His animadversis***: right.
- **Erichthonius (113)**: earth-born king of Athens, credited with the four-horse chariot. Right, and told as legend.
- **The Lapiths of Pelethronium (115)**: on Pelion in Thessaly; "said to be the first to ride" is hedged. Kept (Virgil himself credits them with the bit and riding).
- **Gellius on *equitem* = the horse (116)**: hedged ("is said"). Kept.
- **Neptune as giver of the horse (122)**: right (as G. 1.12–14).
- **Silarus, Alburnus, Tanager (146–151)**: rivers and mountain of Lucania, right. *oistros* also "frenzy": right. *asilo* drawn into the case of *cui*: right (Allen & Greenough's rule).
- **Io (152–153)**: daughter of Inachus, turned into a heifer, the gadfly sent by Juno "in the usual story". Right. Aen. 7.789–792 (*iam saetis obsita, iam bos*) is Io in mid-change on Turnus's shield. Right.
- ***vescus* (175)**: its sense disputed in antiquity (Gellius discusses it). Right, and hedged.

## Refused or kept findings (checked, no change)

- **146 and 114 as rule-5b misprints**: not adopted (see Print decisions). Both are listed for the owner.
- **95 note "as the cow was judged by age in 60–65"**: 63–65 is about breeding while young, not strictly about judging by age, but the passage 60–65 is about age throughout. Kept.
- **113 note "they were said to be the first to ride"**: other ancient accounts give riding to Bellerophon; the note is hedged and follows Virgil's own claim. Kept.
- **135 note, subject of *oblimet* "loosely the same over-feeding"**: hedged; the subject is disputed. Kept.
- **139 note *gravibus… plaustris* dative**: possible (an ablative is also argued). Kept.
- **157 note *et quos… malint* an indirect question with *inurunt***: the usual explanation. Kept.
- **Remembered English, kept** (each checked; where it matches a familiar version, it is the plain sense of the Latin, not a distinctive phrasing):
  - 95–96, 97–100, 100–102 (all already rephrased by the drafter);
  - 106–107 "the axle flies round, hot with the speed";
  - 108–109 "now they sink low, now they are lifted high" (literal *iamque humiles, iamque elati*);
  - 110–111, 112, 113–117 (the drafter's rewording keeps clear of "stand victorious above the whirling wheels" and "spurn the ground");
  - 118–122 "trace his line back to Neptune himself" (literal *Neptuni ipsa deducat origine gentem*);
  - 123–125, 126–128, 129–131, 138–139 "care for the mothers takes its place" (literal *succedere*);
  - 139–142, 146–150, 150–151, 152–153, 157–161 "which to keep holy for the altars" (literal *aris servare sacros*);
  - 162, 163–165, 166–167, 174–176, 176–178.
- **Construction labels, all right**:
  - *abde domo*, ablative of place; *nec* + imperative for *neve*; *turpi… senectae* dative with *ignosce*;
  - *senior* comparative with *est* understood; *ventum est* impersonal passive; *quondam* "at times" in a simile;
  - *notabis* future as command; *quis* for *qui*; *victo* with *cuique*;
  - *corripuere*, *currus* subject of both verbs; *exsultantia… corda* object of *haurit*;
  - *sublime* adverbial neuter; *aera* Greek accusative;
  - *curae* predicative dative (*tantae est victoria curae*);
  - *impositi dorso* dative; *animis*, *cursibus* ablatives of respect; *quamvis* + subjunctive; *ipsā* ablative with *origine* (the metre confirms it: *nī-qu(e) ip | sā dē*);
  - *His animadversis* ablative absolute; *impendunt… distendere* infinitive of purpose; *pingue* neuter noun; *legere*, *dixere* perfects (*lēgēre*, by the metre); predicate accusatives *ducem*, *maritum*;
  - *ne… nequeat*; *superesse* + dative; *referant* still under *ne*;
  - *concubitus primos* accusative with *sollicitat*; *fontibus* ablative of separation;
  - *tunsis… frugibus* ablative absolute; *genitali arvo* dative; *interius* comparative adverb;
  - *cura… patrum… matrum* objective genitives; *non… sit passus* perfect subjunctive in a prohibition; *fugā* ablative (the metre confirms it);
  - *tegant… procubet* subjunctives of characteristic;
  - *acerba* adverbial neuter plural; verb singular with added subjects (150–151);
  - *horribilīs* accusative plural with *iras* (the metre forces it: *lis* must be long before *ex-*); *Inachiae… iuvencae* dative with *pestem meditata*;
  - *arcebis* + dative; *acrior* adverbial; *recens* adverbial; two ablatives absolute (156);
  - *omnis* nominative with *cura*; *pecori habendo* dative gerundive of purpose; *fractis glaebis* ablative absolute;
  - *pascuntur* middle; *agrestem* with *usum*; *hortare* deponent imperative; *domandi* gerund;
  - *cervici* dative with *subnecte*; *adsuerint* future perfect; *aptos* participle;
  - *illis* dative of the agent; jussive *ducantur… signent*, *instrepat… trahat*;
  - *pubi indomitae* dative; *carpes*, *implebunt* futures as advice; *dulcis* accusative plural.
- **Split, span and framing claims**, all checked against the line numbers and right, except those corrected above (162, 166, 170):
  - 110 *fulvae… harenae* framing *nimbus*; 127–128 *invalidi… nati* framing the line (128);
  - 134 *paleae… inanes*; 141/142 *acri… fuga*; 140 *gravibus… plaustris*;
  - 143/144 *plena secundum / flumina*; 151 *sicci… Tanagri* framing *ripa*;
  - 163 *agrestem* ending the line; 167–169 *iuvencos* held to the end;
  - 172 *valido… sub pondere* framing *nitens*; 176 *frumenta… sata* framing *manu carpes*; 176–177 *fetae… vaccae*.
- **Elision lists**: every unit's list was checked against the hand scansion, and all are right. The units that say "No elision" (110, 126, 162, 166, 172) have none. 105 *arrectae iuvenum*, 128 *referant ieiunia*, 134 *paleae iactantur*, 153 *Inachiae Iuno* and 167 *dehinc ubi* rightly have none; 155 *pecori, armentaque* is hiatus, as the note says.
- **148, flagged COSTLY**: the scanner's fit is right (Rō-mā | n(um) est oes | trum Grā | ī ver | tē-rĕ vŏ | can-tes: *Grāī* two syllables, *vertēre* with long e, 13 syllables, S S S S D S). No entry was made, as for G3.11, 19, 38 in virgil-021.

## Scansion (all 84 lines hand-scanned)

I added 4 entries to `scan-fixes.json`, in the existing format:
- one string per word;
- an elided syllable is unmarked;
- inserted after G3.91, in line order.

The scanner was wrong on 4 lines, **all unflagged**: 109, 110, 155 and 168. No line is UNRESOLVED, so no carrier entries are needed (every unit still receives its `sc`).

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/69f6c148-00df-53d8-a8b6-8c85addd605e/scratchpad/scancheck022.py`. It runs `scan_latin.scan_story` on the units, applies the fixes with the build's own word check, and applies the validator's hexameter test. Results:
- all 4 entries pass the word check and apply;
- no UNRESOLVED or MISMATCH line; the only report left is 148 COSTLY (fit right, see above);
- all 84 lines pass.

`build_virgil.py` itself was not run: it has no dry-run mode (it writes the part, the glossary and the manifest), and there is no `gloss.json` yet.

| key | flagged? | reading |
|---|---|---|
| G3.109 | no | *aera* is ā-ĕ-ră, three syllables (as G2.123): ā-ĕ-ră \| per vă-cŭ \| um fer \| r(i) at-qu(e) ad \| sur-gĕ-r(e) ĭn \| au-ras (15, D D S S D S). The scanner read *ae* as a diphthong and lengthened *-ra* before *per* (14). Drafter confirmed |
| G3.110 | no | *requies* is rĕ-quĭ-ēs, three syllables (as G2.516): nec mŏ-ră \| nec rĕ-quĭ \| ēs at \| ful-vae \| nim-bŭs hă \| rē-nae (15, D D S S D S). The scanner made it two (14). Drafter confirmed |
| G3.155 | no | Hiatus *pecorī armentaque* at the pause (as G2.144, G3.60): ar-cē \| bīs gră-vĭ \| dō pĕ-cŏ \| rī ar \| men-tă-quĕ \| pas-ces (15, S D D S D S). The scanner elided *-ri* and made *pē-cō-* long (14). Drafter confirmed |
| G3.168 | no | *adsuērint* has three syllables, the u consonantal (as G2.168 *adsuetum*, Aen. 7.693 *desueta*): ser-vĭ-tĭ \| (o) ad-suē \| rint ip \| sīs ē \| tor-quĭ-bŭs \| ap-tos (14, D S S S D S). The scanner made it ad-sŭ-ĕ-rint with a short e (15). Drafter confirmed |

The drafter's other flagged lines, each checked by hand; the scanner is right in all:
- 148 (COSTLY, fit right, above);
- 152 *horribilīs* long, accusative plural (Hōc quon | dam mon | str(o) hor-rĭ-bĭ | līs ex | er-cŭ-ĭ | t(ī)-ras, S S D S D S);
- 118 *labor* lengthened at the caesura before *aequē* (D D S D D S); *aequē* the adverb, long e, and no elision before *iuvenem*;
- 122 *ipsā* ablative, *ŏrīgine* (S S S D D S);
- 125 *lēgēre* (S D D S D S);
- 167 *dehinc* two syllables, dĕ-hinc (S S D D D S): as one syllable the third foot cannot be formed;
- 115 *Pelēthronii*, the e long before *thr* (D D D S D S);
- 151 *Tanāgri*, long before *gr* (S S S S D S);
- 111 *flātū* ablative (D S S S D S);
- 128 *ieiunia* four syllables, consonantal i, no elision after *referant* (D D D S D S).

Confirmed correct by hand (no entry): every other line, 95–108, 111–154 and 156–178 (among them 102 *cuique* two syllables; 105 *arrectae iuvenum*, 134 *paleae iactantur*, 153 *Inachiae Iuno* with no elision before consonantal i; 119 *animīs*; 120 *ēgerit*; 121 *Ēpīrum*; 129 *maciē*, *tenuant* three; 132 *quatiunt* three; 133 *ārea* three, monosyllabic close *et cum*; 134 *ad* long before Z; 137 five dactyls; 142 *fugā*; 144 five dactyls; 145 *saxea* three; 147 *cui* one syllable; 150 *aether* two; 159 *pecorī*, *mālint*; 166 *tenuī* three; 172 *nītens*, *fāginus*; 173 *aereus* three; 174 *intereā*).

Apart from 155 there is no hiatus in the part, and no line is hypermetric.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **G. 3.114 *victor* / 115 *Frena***: no mark where a sentence ends (capital *Frena*, new verb *dedere*). Not added under rule 5 (Greenough's page cannot be confirmed); `l`/`i` supply a full stop, and the 113 note says so.
- **G. 3.146 *ilicibusque; virentem***: a semicolon inside the phrase *ilicibusque virentem… Alburnum*. Certainly wrong and a single mark, so a rule-5b candidate like Ecl. 3.74; kept as printed like G. 1.463 and 3.59. If the owner wants it corrected, only the note's sentence changes.
- **G. 3.162 *herbas:* / 163 *Tu***: colon before a capital; kept, noted, no ruling needed.
- **Reading calls, for the owner to overrule**: 152 *horribilīs* accusative plural with *iras* (by the metre, not nominative with *Iuno*); 155 hiatus *pecorī armentaque*; 167 *dehinc* two syllables.
- **Scanner watch list, added**: *aera* read as a diphthong again (G3.109, as G2.123); *requies* contracted again (G3.110, as G2.516); hiatus at a pause elided with false quantities (G3.155); *adsuerint* split (G3.168, as G2.168). All 4 errors were unflagged.
- **Drafter watch list, added**: "framing the line" should be used only when the two words stand first and last in the line (162, 166, 170 were not); `l` should keep an adjective next to the word it goes with when the reading might mislead (152 *Inachiae*, 172 *nitens*).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
