# Review — ani-110

## Pass 1 — units

The file was edited in place by script (json load/dump, indent 1, ensure_ascii=False). Glyph codes and their order are
unchanged (checked against the draft as received). Every word's morph indices still cover its glyphs exactly. No words
were joined or split. Units are numbered from 0 in `sentences` order. Word numbers (wN) are the packet's.

### Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| S6 (w51) | reading / say / glyphs / morph / l / i / n | major | `ṯt` was read as a new lemma ṯꜣi "seize" written without its ꜣ, and the note said the word "is not met elsewhere in this papyrus". In fact V13 + X1 + U15 is the house spelling of iṯi "take, seize, carry off": ani-044-045-046-050-093 has iṯ·tw·i as V13 X1 U15, and other parts add the walking legs. Budge's θet "carry away" is the same word. | Reading `iṯ`, say `itj`. V13 phon iṯ, X1 comp ṯ, U15 det (as in the published parts). Lemma iṯi, which is known. l "is-taken(?)", i "Horus is taken (?) by Seth". The note gives the passive sḏm·f with in-agent, marks it doubtful, and names the other way to read it (ntk + participle, "it is you who took") and why that is not preferred. The new lemma ṯꜣi was dropped. |
| S15 (w100–101) | reading / say / morph / l / i / n | major | `inw` was read as a new noun, "gifts". With it, `drp` was left with no grammatical label ("gifts being offered"). The note's own argument (the infinitive of ini ends in t) points instead to the passive sḏm·f in·w, with the w that the house writes as sḏm·w (rdi·w, ḏdw, wḥꜥ·w). | Reading `in·w`. Morph ini [0,1] + sḏm·w [2]. drp is now the noun subject, "an offering" (morph gloss). l "is-brought · an-offering · …", i "An offering is brought (?); he makes the Two Fighters (?) content …". The note gives the noun inw + verb drp as the alternative. The new lemma inw was dropped. |
| S9 | l / i / n | minor | i "I it was who crowned him" is a past cleft sentence. That needs ink + a participle, but the signs have the sḏm·f with its own ·i. The past tense is Budge's "have crowned", which would need the sḏm·n·f. l "on-him" misrendered the dependent pronoun sw, which is the object. | l "I · crown(?) · I · him · in · the-room · of-Shu"; i "As for me, I crown him (?) in the room of Shu." The note now names the construction (ink as topic + sḏm·f) and says why it is neither the cleft sentence nor a past tense. |
| S11 | n / i / morph gloss | minor | The note said the town sign stands where "Budge (sic) expects the sun (N5), the classifier of words of time". Budge says nothing about N5, which was the establishers' remark, and the house writes sp with the threshing floor O50 (s-p-O50, 60+ times). i had Budge's "seasons", but l has "times". | The note says the O49 stands where sp has O50, a circle of much the same shape, and that Budge marks it sic. i "in his times (?)"; gloss "times, occasions (?)". The spꜣwt alternative stays in the note. |
| S17 (w111) | reading / glyph tr / n | minor | The note said "read as ḫnnw", but the reading was ẖnnw and the lemma ḫnnw, which do not agree. The house reads ḫnnw even where the scribe uses the ẖ-sign (ani-175 writes it with the belly F32). | Reading `ḫnnw`. D33's tr is `ḫn`, as ani-175's F32 has tr ḫ. The note cites Spells 17 and 175. |
| S5 (w48) | reading / l / n | minor | The second, doubled Ani was read `{ꜣny}`. The house has no `{ }` notation. Its published dittography (ani-001-a, "nn n nn nṯrw; read it once") reads the doubled word as written, shows it in l and leaves it out of i. A duplicated word has no "word meant" for the misprint rule to restore. | Reading `ꜣny`. l "Ani · Ani"; i unchanged (one Ani). The note keeps "The papyrus writes ꜣny twice; read it once" and cites the Spell 1 precedent. |
| S13, S15 | l / i / n | minor | "the Two Fighters" carried no doubt. The glossary's ꜥbꜣ "fight" is marked "the sense is Budge's and doubtful". | "(?)" added in l and i in both units. The note in S13 says that the sense rests on Budge. |
| S18 | l / i | minor | i "So he removes (?)" was a plain statement. iḫ + sḏm·f brings in a wish or a consequence (the glossary). The house renders it "So may he …" (ani-078-a/c, ani-151-a). | l "so · may-remove(?) · he …"; i "So may he remove (?) the harm (?) of the bas." |
| S20 (w122) | morph gloss / l / n | minor | n·s was glossed "of, concerning" under lemma n. The house rule is that "of" is the genitive ny, and n is the preposition "to, for". The genitive cannot take a suffix. | Gloss "to, for (?)"; l "to-it(?)". The note says this and keeps Budge's "it" for i as the sense, marked doubtful. |
| S7 | n | minor | psšt was called "a noun … or the infinitive". The infinitive of the strong verb psš has no t, so that label is not supported. G29 was called "the bird with a crest", but G29 is the jabiru (packet). | The note now says "a noun from psš … (the infinitive of psš has no t)" and "the jabiru (G29)". |
| S25 | n | minor | The note said Budge's wish ("mayest thou do") was as possible as the reading taken, but a wish would be ir·k and leaves the t unread. mrrt·k was not labelled. | mrrt·k is labelled "the relative form". The note says the wish leaves the t unread, so the sentence of two relative forms is preferred (doubtful). |
| S24 (w145) | l / i | minor | The vocative "Hetep" rests on the god classifier against Budge's "Field of Hetep". The note says doubtful, but l and i carried no mark. | l "O-Hetep(?)"; i "in your field, O Hetep (?)." |
| S1 | n | minor | Claim not supported by the text: "The great town is a place in the Field of Offerings". | "The heading does not name the great town; it ends with the wish to be at rest there." |
| S21 | n | minor | Claim not supported: "watered land, with canals and towns". The text has its waters and its towns, and no canals. | "The Field has waters to row on and towns to reach." |
| S23 | n | minor | "Ani asks that none of them may overpower him": nn + sḏm·f is a statement, "shall not", not a request. | "Ani declares that none of them shall overpower him." |
| S19 | n | minor | "·s … most likely the Field": the Field was last named in line 4. The feminine nkt comes just before. | Both antecedents are named, and the note says the text does not say which. |
| S3 | n | style | i takes r skꜣw·i as "so that I may plough" (r + sḏm·f), but the note gave only r + infinitive. | The note adds the r + sḏm·f reading that i follows. |
| S22 | l | style | The unwritten "with" was shown in l as if written ("with-spells(?)"). | "(with)-spells(?)", as the house shows unwritten words ("(iw)-he"). |
| S6 | n | style | The note ran too long (drycheck threshold) after the iṯ rewrite. The background sentence "their quarrel stands behind the lines that follow" asserted more than the text shows. | The note was trimmed, and the sentence now ends at "…after the murder of Osiris." |
| top | titleEn | style | "Book of the Dead of Ani — Spell 110 — the Field of Offerings" uses a second dash. The published single-spell parts (ani-042-a, ani-124, ani-133, ani-134, ani-175) are titled "— Spell N", and the name goes in `part`. | "Book of the Dead of Ani — Spell 110". `part` is unchanged: "Spell 110 — the Field of Offerings (Plate 34)". |

Counts: 2 major, 14 minor, 4 style.

### Considered and refused

- **iḫ for iḥ (S18, w114)**: The signs are M17 V28 (ḥ) and Budge reads àḥ. The particle iḫ before a sḏm·f is the only reading that gives the clause a shape. The note opens "The papyrus writes iḥ; read iḫ (doubtful)", as the misprint rule requires. Kept.
- **ꜣḫ·i for ꜣḫt·i (S2, w27)**: The verb between sḫm·i im and skꜣ·i im must be a sḏm·f of ꜣḫ, and the t is kept in the signs and in the ꜣḫ morph. ani-001-b's ḏd·f with an unread t is the precedent. The note marks the reading doubtful and offers the noun ꜣḫt as the source of the t. Kept.
- **m irt irrt nb tp tꜣ (S4, w38–41)**: The infinitive "in doing" + irrt "what is done" accounts for every sign. Budge's "as they are done" leaves one eye-group unread. nb without its t after a feminine form is noted. Kept.
- **sp vs spꜣwt (S11)**: sp is kept. The circle is much more likely a confusion of O50 (sp's own classifier) than spꜣt written without both its ꜣ and its t. The spꜣwt alternative stays in the note as doubtful.
- **nn (S23, w134/w138)**: The house reads D35 N35 as nn 20 times, before a future sḏm·f "shall not", besides the past n. "shall not" fits the declaration. Kept.
- **Placeholder signs (U33 in db·i, U32 in sm·f, T13 in nkt, W10 in mḥt, A51 in ꜣḫw)**: U33 is given phon d after Budge's ṭeb. This matches the house's handling of the same unidentified sign in ani-078-b, where the placeholder Aa2 carries db after Budge. The others are classifiers (det, empty tr). Every one is called "uncertain"/"placeholder" in the note. Kept.
- **w145 Hetep as a vocative (S24)**: The suffix ·k after sḫt cannot stand inside a direct genitive "your Field of Offerings", and the god classifier names Hetep, a god the glossary already has. Kept, with (?) now in l / i (see changes).
- **w146–147 mrrt·k irt·k (S25)**: Kept as two relative forms (see changes for the note). nt with nothing after it is translated as "of …" with the break marked.
- **sḫt-iꜣnrw reading and say (S1)**: The printed n (Budge àanru) is in the signs, so the reading shows it, with the known lemma sḫt-iꜣrw. Its say, `Sekhet-Ianeru`, follows the reading, not the published `Sekhet-Iaru`. Kept.
- **ꜥbꜣwy as its own lemma beside ꜥbꜣ (S13/S15/S16)**: A paired name, like ṯꜣfy "the Two Tjafi". The plural ꜥbꜣw·sn stays under ꜥbꜣ with its own gloss. Kept.
- **"Fighters"**: This is the sense of the known lemma ꜥbꜣ "fight (?)". It is not Budge's "divine Fighters", which is not used. Kept, with (?).
- **ẖnw with N35 comp n (S8)**: This is the house analysis (ani-017-d, ani-124 and others). Kept.
- **niwt wr(t) (S1)**: The parentheses for the unwritten feminine t follow the house's use of ( ) for letters supplied. Kept.
- **rḫ n·s (S20)**: An emendation (for example ns "tongue", or rḫ·n·s) has no support in the signs. The doubtful reading stays, with a corrected gloss.
- **iꜣknbw "locks (?)" (S16)**: This is Budge's guess, but it is marked (?) and called a guess in the note. That matches the house practice of keeping Budge's sense with a mark when nothing better is available. Kept.
- **No Budge phrasing** ("triumphant", "saith", "hath", "divine Fighters", "homage") appears in any l / i. "mistress of breezes" (Budge "lady of winds") is built from nbt + nfw. Nothing changed.
- **`about`**: Everything in it is supported by the text and the packet (Plate 34 follows Spell 151; the text ends on the last row of p. 238, and Plate 35 begins Spell 148). No vignette content. Kept.
- **ln / p / rubric notes**: Checked against the packet line by line. Every ln is the line in which the unit begins, and the red/black statements in S0, S1, S2 and S5 match the rubric flags. No change.
