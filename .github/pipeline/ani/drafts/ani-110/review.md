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

## Pass 2 — units

Both files were edited in place by script (json load/dump, indent 1, ensure_ascii=False). A check after the edit
found that the 510 glyph codes, their order and the `restored` flags match the file as received from pass 1. Every
word's morph indices still cover its glyphs exactly once. No words were joined or split. Units are numbered from 0,
as in pass 1.

### Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| S1 | l / i / n | minor | nfw was rendered "breezes" ("the mistress of breezes"). In the same part, S7 has "breath". The published parts render nfw as "breath" or "air" ("lord of breath", ani-125-address), and the glossary has "breath, wind". | Changed to "the-mistress-of · breath" in `l` and "the mistress of breath" in `i`, with the note to match. |
| S3 | n | minor | The note said the w of skꜣw·i "may belong to the infinitive". The infinitive of a strong verb like skꜣ has no w. | The note now says the w is not part of the verb or of its infinitive. It may make a noun skꜣw (Budge sekau), which is marked doubtful. |
| S4 | n | minor | irrt was labelled only "the form of iri with its r doubled". | The label is now "the imperfective passive participle of iri, its r doubled, feminine used as a noun". |
| S6 | n | minor | The note said iṯ is "spelled as in earlier parts but without the walking legs". An earlier part writes iṯ·tw·i exactly so, V13 X1 U15 with no legs (pass 1's own evidence), so the claim contradicts the record. | The note now says the word is spelled as iṯ·tw·i is in an earlier part, without the walking legs that other parts add. |
| S6 | n | minor | mꜣꜣ "seeing" had no grammatical label. | The note names it as the infinitive or a participle, its subject not said (doubtful). |
| S6 | n | minor | qd was called "the verb qd, here taken as a noun". "Building" after m is simply the infinitive of qd. This mislabel also led the glosser to an unneeded broadening (see gloss). | The note now reads "the infinitive of qd 'build', 'the building'". |
| S10 | n | minor | The note said Budge's χabesu (?) is "a word for the starry sky". That claim has no support: Budge's English is "his stars". | The note now gives Budge's own "'his stars', with a query". The three stars are read as the plural of sbꜣ, the house reading of the star sign. |
| S11 | n | minor | ḥtp was labelled only "the predicate after ink". ink takes a noun or participle as predicate, not a bare verb. | The note names ḥtp as a participle, "one at rest", the predicate of a sentence without a verb ("I am (one) at rest"). |
| S13 | n | minor | "The two are most likely Horus and Seth". Nothing in the text identifies them, so "most likely" overstates the case. | Now "They may be Horus and Seth, named in line 4 (doubtful)." |
| S15 | l / i / n | minor | iry·sn was rendered as a plural ("their keepers"), but the morph gloss had "keeper". The signs have no w and no plural strokes, only Z4 y. | `l` "keeper-their", `i` "their keeper". The note says no plural is written, unlike iryw in line 7, and gives Budge's adjectival reading. |
| S16 | n | minor | (a) "Budge's 'locks' (of hair)": Budge's English is "the locks", and "(of hair)" was added by the drafter. (b) "not known elsewhere in this edition" is a claim about all of Budge's edition that nobody had checked. | (a) Now "Budge's 'locks' is a guess". (b) Now "not met in the parts published so far". |
| S17 (w111) | glyph roles | minor | In ḫnnw the second N35 was `comp` and W24 was `phon nw`. That gives three n's for two. The published spelling with the ḫn sign (ani-044-045-046-050-093: P8 ḫn, N35 comp, N35 phon, W24 comp nw, G43 comp) counts them correctly. | N35 (the second) is now `phon` n, and W24 is now `comp` nw, as in the house spelling. Codes and tr are unchanged. |
| S18 | n | minor | (a) bꜣw "the ram (E10), which writes bꜣ as in Spell 42" is wrong: in Spell 42 (ani-042-a) the ram is the classifier after W10A. The same group R7 + E10 + two strokes is bꜣw in ani-015-d. (b) Like S16, "not otherwise known in this edition" was unchecked. | (a) Now "the same group as bꜣw in Spell 15". (b) Now "not met in the parts published so far". |
| S21 (w125) | reading / say / n | minor | The reading was šm·s but the lemma is šmw, glossed "waters". The house shows an unwritten plural w in the reading (sbꜣw·f in S10, niwwt·s in this unit). | Reading `šmw·s`, say `shemues`. The note says the plural w is not written. |
| S22 | n | minor | spd had no grammatical label for its use after rꜣ·i. | The note now says it is the stative after its noun, its ending not written: "my mouth is equipped". |
| S25 | n | minor | irt·k was "a form of the same kind" as mrrt·k, that is, a relative form "what you do". A relative form without the doubled r normally looks back ("what you did"), and the note did not say so. | The note now gives the relative form with that caveat, and also the infinitive with subject ·k, "your doing". The sense is the same either way. |
| S11 | l | style | `i` had "his times (?)" but `l` had no mark. | Now "times(?)-his". |
| S16 | l | style | `i` had "their fighters (?)" but `l` had no mark. | Now "fighters(?)-their". |
| S21 | l | style | `i` had "its waters (?)" but `l` had no mark. | Now "waters(?)-its". |
| S25 | l | style | `i` had "what you do (?)" but `l` had no mark. | Now "what-do-you(?)". |
| S15 | n | style | The note did not mention the evidence in the packet's established footnote. Budge's other papyrus has in·n·f ḥtp sḥtp·f ꜥbꜣwy, with the verb ini, which supports pass 1's in·w against the noun inw. | One sentence added naming the footnote variant. |

Counts: 0 major, 16 minor, 5 style.

### Considered and refused

- **Passive sḏm·f rendered in the present (S6 "is-taken", S15 "is-brought")**: The passive sḏm·f is usually past or perfective. But the published parts render it in the present (ani-022-072 "is-given", ani-023-024 "are-loosened", ani-151-b "are-knit"). Kept, for consistency with the house.
- **w103 second G1 as `comp`**: Neither G1 follows a sign that carries ꜣ, so `comp` is loose. But there is no better role for a doubled ꜣ (Budge ābaaiu), and the note describes it. Kept.
- **w69 F27 `phon` ẖ with N35 `comp`**: This matches the house spelling of ẖnw with F32 (ani-015-d, 017-d, 044…). The note says F27 stands for the belly. Kept.
- **"(iw)" in S10 `l`**: This is the house way of showing an iw it leaves untranslated (ani-015-b, 017-a). Kept.
- **S0 "the old name of the whole book"**: Supported. rꜣ nw prt m hrw is the work's own title (work.json). Kept.
- **S16 "cuts off" for bḥn**: This is built from bḥn "cut, hack" with r "from". It is plain English, not a Budge-ism. Kept.
- **S9 sšd "crown (?)"**: The known entry already has "to tie on, bind on (a head-cloth or crown)". No broadening is needed. Kept.
- **S25 i "What you desire is what you do (?)"**: Both readings in the revised note give this sense. Kept.
- **Pass-1 decisions on iḫ, ꜣḫ·i, sp, ꜥbꜣwy as a lemma, Hetep as a vocative, and the Sekhet-Ianeru say**: No new evidence was found against any of them. Not re-litigated.
- **Budge-isms**: None in any `l` / `i`. "Saith", "hath", "triumphant" and "divine Fighters" occur only in quotations of Budge in notes. No phrasing from a remembered modern translation was found.
- **drycheck WARNs (21× "n names a modern translator")**: All of them are triggered by the name "Budge". The notes cite him as the 1895 check on readings, as every published part does. None of them borrows his wording for `l` / `i`. Not changed.

## Pass 2 — gloss

Edited in place by script. A check after the edit found that every morph lemma in units.json is a key of
known-lemmas.json or gloss.json, that no gloss entry or broadening is unused, and that every `__broaden__` value is
the known entry copied whole + " · " + the new sense. new-lemmas.txt, the glosser's working copy, was not updated.

### Changes

| Lemma | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| qd (`__broaden__`) | removed | minor | "also building (?) (the word used as a noun)" is not needed: "the building" is the infinitive of qd "build", which the known entry already covers. The broadening came from the units note's mislabel. | Removed. The morph gloss "building (?)" stays on the occurrence. |
| ꜥbꜣwy | value | minor | The glosser added "(Horus and Seth?)". That pins the entry to this passage, and the units do not establish it (the note now says "may be … doubtful"). | Removed. The entry is now "the Two Fighters (?), a pair of gods (noun, dual; …)". |
| mḥt | value | minor | Pinned to the passage ("'the Mehet of the Ennead'") and to this occurrence's signs ("an unidentified jar on a stand"). | Now "mḥt — Mehet (?), a place or thing not identified (noun f.; Budge: Meḥt, 'the Meḥt district')". |
| iꜣknbw | value | minor | The entry gave no sense ("a word not identified"), but the units render it "the locks (?)". It also added "(of hair)" to Budge, who has only "the locks". | Now "locks (?), a word not otherwise known (noun, plural?; written with a clump of plants as classifier; the sense is Budge's guess; Budge: àakenbu, 'the locks')". |
| šmw | value | minor | It described this occurrence's spelling ("written š-m") and invented an etymology ("š 'lake' with the m of mw"). | Now "waters (?) (noun; a word not otherwise known, the sense taken from the water classifier and from Budge; Budge: śem, 'waters')". |
| ꜥt (`__broaden__`) | value | minor | "also room, chamber" filed a different word (with the house classifier) as a sense of "limb". | " · a second word of the same spelling: room, chamber (noun; written with the house as classifier; Budge: āt)". |
| db (`__broaden__`) | value | minor | "· also to be equipped" came straight after the second word, the noun "a thing … not identified", so it read as a sense of that noun. | " · a third word of the same spelling: to be equipped, provided (?) (verb; sense doubtful; Budge: ṭeb, 'be equipped')". |
| ꜥbꜣ (`__broaden__`) | value | minor | "Budge: āba, 'fighter'" was invented. Budge's English for the plural noun here is "their adversaries" (ābaaiu). | "Budge: ābaaiu, 'adversaries'". The rest is kept. |
| spd (`__broaden__`) | value | minor | The grammar was "(participle or adjective)", but the units use spd as the stative after its noun. | " · also to be equipped, provided (?) (verb of quality; stative 'equipped'; sense doubtful; Budge: sepṭ, 'provided')". |

Counts: 0 major, 9 minor, 0 style.

### Considered and refused

- **drp "to offer, present (verb)"**: This is the lemma's main sense, and it is general to the lemma even though the units use only the noun here. Kept.
- **nkt "the common nkt is 'something, a little'"**: True, and it tells the reader why this entry carries a (?). nkn "harm" is in known-lemmas. Kept.
- **nb (nbt "mistress"), šri (child, plural šriw), ꜣḫ (ꜣḫw "spells")**: Each is needed. The known entries lack these senses, and each matches its use in the units. Kept.
- **ꜣsḫ, smsw, nkk**: They are general, the grammar is correct, and they match the units. Kept.
- **No sšd broadening**: Not needed (see units). None added.
