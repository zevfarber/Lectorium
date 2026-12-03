# Review — ani-151-b

## Pass 1 — units

Glyph codes, their order and the `restored` flags are unchanged (714 signs, compared with the draft as received);
every word's morph indices still cover its glyphs exactly. Units are numbered from 0 in `sentences` order (S0 = the
section V heading).

### Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| S16 (IX, Imsety, line 4) | words / q / morph / l / i / n | major | `wḏ·n·i ptḥ` was read as a sḏm·n·f with Ptah as its object, "I have commanded Ptah". That makes a son of Horus give orders to Ptah, which the drafter's own note called senseless. The signs (V24 G43 Y1a · N35 A1) read just as regularly as `wḏ n·i ptḥ`: a sḏm·f, then the pronoun dative, then the noun subject. That is ordinary Egyptian word order, and it parallels `mi wḏ·n rꜥ ḏs·f`. | Split Budge's group into `wḏ` (q 0-1-2) and `n·i` (q 0:1; N35 phon n, lemma n, A1 ·i). l "has-commanded · for-me · Ptah · …"; i "Ptah has commanded (it) for me, as Ra himself commanded." The note gives the split, the grammar, the old reading as the alternative, and "doubtful". |
| S28 (XI, end) | words / morph / l / i / n | major | The note took `mꜣꜥ-ḫrwt` as a noun "vindication" with a feminine t. No feminine noun mꜣꜥ-ḫrwt exists, so that grammatical label was unsupported. The X1 + Z4 after the oar are the stative ending ·ti, written exactly as in `mn·ti` (S15). Hapy's speech ends the same address as `mꜣꜥ-ḫrw m ḥtp` (S23), which shows the m is out of place. | Reading `mꜣꜥ-ḫrw·ti` (say maa-kheruti). X1 is now suff ·t and Z4 suff i; morph is mꜣꜥ-ḫrw [0,1] plus ·ti [2,3], as with mn·ti and wsr·tw in ani-151-a. l "Osiris · Ani · in · true-of-voice · you · peace"; i "O Osiris Ani, you are true of voice, in peace!" The note gives the parallel with S23, keeps the old reading as the alternative and says "doubtful". |
| S11 (VIII, restored line) | glyphs (mk-wi) / n | minor | The arm D36 in `mk` had role phon and tr ꜥ, but the reading mk has no ꜥ, and the note did not account for the sign. Published parts (ani-147-a, weighing-of-the-heart) treat this arm as a later spelling and do not read it: D36 det. `wi` had G43 comp / A1 log wi, but the house writes wi as G43 phon w + A1 det (ani-124, ani-086-077, ani-125-address). | D36 is now det with empty tr; G43 is phon w; A1 is det with empty tr. The note now says the arm is not read, and that Budge reads it (mākuà). |
| S10 (VIII) | n | minor | The note said "the t is not expected in the infinitive" of smḥt. The glossary (known-lemmas) has smḥ as the causative of mḥ "be drowned", whose root ends in a weak consonant, and the infinitive of such a causative does take t. | The note now takes the t as the infinitive ending and cites the glossary. |
| S10 | i | minor | (a) i had "the fields", but l has "the-field" and the note says no plural is written. (b) i had "sand from the East", but l and morph take n as the genitive "of". | i now reads "(what belongs to) the field (?)" and "to ferry the sand of the East to the West". |
| S10, S11 | n | minor | Both notes called the bracketed words Budge's restoration "from other papyri". The source of his restoration is not in the packet (the footnote was not transcribed). | Changed to "his restoration of a damaged place", the wording of ani-151-a. |
| S21 (X) | n | minor | The note said `ḥwy` had "no subject before n·k" and was therefore passive. In Egyptian a pronoun dative comes before a noun subject anyway, so the subject is ḫfty·k after n·k. The note also missed the evidence of the two reeds. | The note now names ḫfty·k as the subject of the passive sḏm·f and says the reeds may be the y that the passive of such verbs often shows. |
| S8 (VIII) | l / i | minor | `kꜣt nbt irrt` was rendered "works … which-are-done" / "any works that are done". kꜣt is a singular collective, nbt agrees with it, and irrt is a feminine singular participle. The plural strokes are classifiers. | l "work · any · which-is-done"; i "any work that is done". |
| S9 (VIII) | i | minor | i had "as for a man at his task", which drifts from l "as · a-man" and from the note: the shabti acts *as* a man at his task. | i "as a man at his task". |
| S33 (XII, end) | n | minor | The note read the last group as ẖr·n against Budge's ḳen without saying why the disagreement is allowed. Budge's ḳ means he took the sign for the jar-stand g. | The note now states that, and marks both the established sign and the reading ẖr as doubtful. |
| S34 (XIII) | n | minor | Over-claim: "A flame drives the dead man's enemy out of the dark". Section XIII names no speaker (the flame is the speaker of section III), and the text says nothing of "the dark". | Changed to: "The speaker, who is not named, drives back the dead man's enemy and lights up where it hides." |
| S35 (XIII) | n | minor | Over-claim: "The djed of Osiris is set up on the day his enemies are driven off". Neither the text nor the packet supports this. | Changed to: "The djed is the emblem of Osiris; the speaker stands behind it as its guard." |
| S4 (VII) | n | minor | Over-claim: the abdju-fish's egg was "ready to be born with the sun". | Changed to: "here the dead man, as a ba, says that he is in its egg." |
| S6 (VIII, head) | n | style | The note said the sun classifier "favours the verb". It only favours the sense "bright" over Budge's "overseer"; it cannot decide between the verb and an epithet. | Reworded. The "(?)" in l / i stays. |
| S4 | say (ꜣbḏw) | style | `abdju`, but the published parts say the word `abedju` (ani-015-d and others). | `abedju`. |
| top | titleEn | style | "Spell 151, second half, with Spell 6" did not match ani-151-a ("Spell 151, the funeral chamber, first half") or this part's own `part` field. | "Book of the Dead of Ani — Spell 151, the funeral chamber, second half, with Spell 6". |

Counts: 2 major, 11 minor, 3 style.

### Considered and refused

- **sḏbt (S9)**: S40 as a logogram for sḏb is a guess. It rests on Budge's set'ebet, and the note already says "not a usual writing" and "doubtful". Kept.
- **ẖrt·f (S9)**: ẖrt "what belongs to one, affairs" is in the glossary, and the signs (T28 D21 X1 Y1 Z2 I9) fit it. Budge's "beneath him" would need ẖr·f, which has no t. Kept.
- **wḏbw (S10)**: The glossary entry is wḏb "riverbank, shore". The classifiers (canal, land, plural) fit it, and the disagreement with Budge ("canals") is stated. Kept.
- **srwd (S10, S15)**: The hand d (D46) is written, and the glossary entry is srwd (causative of rwd). This agrees with Budge's seruṭ. Kept.
- **nḏty (S26)**: Aa27 + n + t + y supports a -ty noun "protector", and Budge's "to avenge" is noted. An infinitive would not explain the y. Kept as drafted, with the label "nisba noun" (loose but harmless).
- **ḥwy / ḥw as passive (S9, S21)**: The passive is the only reading that gives the noun after n·k a role. Kept; S21's note was strengthened (see above).
- **kꜣp, R5, "lurker (?)" (S34)**: R5 is the kꜣp sign. Budge's "Kep" as a proper name has no support beyond his reading. Both kꜣp words are already marked doubtful. Kept. "alive" for ꜥnḫ is obscure but marked by the (?) of the sentence; not changed.
- **ẖr·n at the end of XII (S33)**: Kept with (?), and the note was strengthened (see above). `in` read as "says (?)" was also kept: the note gives the alternatives.
- **sḥḏ at the head of VIII (S6)**: The verb and epithet readings are both offered, and Budge's "overseer" is answered by the sun classifier. Only the wording changed.
- **Scribal corrections inf→ink (S25), iw→sw (S27), nḥḏ→sḥḏ (S34), ḫfty·f·k→ḫfty·k (S21)**: In each, the signs are kept as printed, the reading gives the word meant, Budge's (sic) supports the correction, and the note says "The papyrus writes X; read Y". The unread I9 in ḫfty·f·k sits inside the ·k morph, as ani-151-a's psš·k does with its stray signs. Kept. The corrections come mid-note rather than opening it, but ani-151-a does the same (fnḏ·k). Not changed.
- **kꜣ·(k) "you shall say" (S11)**: V31 G1 A2 is the spelling that a published part reads as the particle kꜣ, and the note gives that alternative. The verb fits the shabti's answer better. Kept.
- **ipn "this" (S7)**: The note says plainly that ipn is grammatically the plural and why "this" is kept. Kept.
- **miy reading (S5)**: The house reads miw for W19 M17 G43. Here two reeds stand where the w would be, and the reading shows what stands, with lemma miw. Kept.
- **ḥsb with Aa2 as log (S8)**: This is the house analysis (7 published occurrences). Kept.
- **qbḥ-snw-f "(Budge: Qebḥsennuf)" (S29)**: This matches the glossary's house form, though the packet prints Qebḥ-sennuf. Kept.
- **"set in the tomb" (S7) and "moves freely between the tomb and the world of the living" (S2)**: These are general background on the shabti and the ba, and they match the wording of published notes ("free of the body in the tomb"). They make no claim about Ani's vignette or burial. Kept.
- **mn (S27) as a stative "used like an adverb"**: Doubtful, but harmless, and Budge has "everlastingly". Not changed.
- **ln values, `p` flags, rubric flags and "in red" notes**: All checked against the packet: the eight line-1 restarts plus the VI heading inside line 1 give sections V–XIII. No change.
- **ẖrt-nṯr "literally 'what is under the god'" (S1)**: This is the house gloss in known-lemmas. Kept.

## Pass 2 — units

Edited in place by script (json load/dump, indent 1, ensure_ascii=False). Verified after the edit: the 714 glyph codes,
their order and the `restored` flags match the file as received from pass 1, and every word's morph indices cover its
glyphs exactly once. Units are numbered from 0 as in pass 1.

### Pass-1 changes re-checked

- **S16 `wḏ n·i ptḥ`: confirmed.** A pronoun dative before a noun subject is regular, and the split keeps every sign
  read. The label "sḏm·f with a past sense" was stated as a plain fact. A past sense in a transitive sḏm·f is not the
  normal Middle Egyptian use, so the note now says it is taken that way to match `wḏ·n rꜥ`. Doubt is now marked in `l`
  and `i`, and a third reading is named (see changes).
- **S28 `mꜣꜥ-ḫrw·ti`: confirmed.** The X1 + Z4 ending matches `mn·ti` (S15), and the parallel with S23 holds. One
  supporting claim was replaced (see changes).

### Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| S9 | l / i / n | minor | `ḥw` was rendered "implanted" ("an obstacle is implanted for you"). That word is the phrasing of a remembered modern translation and cannot be built from the glossary's ḥwi "strike". | Replaced with "driven in" (ḥwi "strike", and of a stake or peg "drive in"), marked (?) in `l` / `i`. The note was reworded to match, and a glossary broadening was added (see gloss). |
| S11 | morph (kꜣ·(k)) / n | minor | The verb "say, think" was filed under lemma `kꜣ` (ka / bull / particle), and the glosser broadened `kꜣ` to hold it. The house glossary already has `kꜣi` "cry out, call aloud; think, plan", written k-ꜣ with the man with hand to mouth, which are exactly these signs. | Lemma changed to `kꜣi`. The note now names kꜣi and says the glossary has it with this classifier. The particle alternative stays in the note. |
| S5 | n | minor | Claim not supported by the text, the packet or any published part: "the great cat is a form of the sun-god in the Book of the Dead". "God of air and light, who lifts the sky" went beyond the house gloss of Shu. | The cat sentence was cut. Shu is now "the god of the air, who holds up the sky", the glossary wording. |
| S16 | l / i / n | minor | The reading is called doubtful in the note, but `l` / `i` carried no mark. "In the sḏm·f with a past sense" was stated without qualification. The alternative that parallels `wḏ·n rꜥ` exactly was not mentioned. | `l` "for-me(?)", `i` "Ptah has commanded (it) for me (?), …". The note says the past sense is taken from the parallel. It also adds the reading wḏ·n ptḥ with the seated man as a slip, and why it is not preferred (it leaves a sign unread). |
| S28 | n | minor | The note said "no feminine noun mꜣꜥ-ḫrwt is known". That is a lexical claim the packet cannot support. | Replaced with the evidence in the text itself: section VII writes the noun after m, `m mꜣꜥ-ḫrw`, without the t and strokes. |
| S21 | l | minor | `l` had "are-struck", but the subject ḫfty·k is singular (no plural strokes; the note says so), `i` has "is struck" and the note has "'is struck'". | `l` "is-struck". |
| S8 | n | minor | Pass 1 made `l` / `i` singular ("which-is-done" / "that is done") but left the note glossing irrt as "'which are done'". | Note "'which is done'". |
| S15 | l / n | minor | (a) `l` gave mn·ti as "established" alone. The word has two morphs (mn + ·ti), and `i` has "you being established". (b) The alternative "describe the house" did not say that pr is masculine and would not take ·ti. | (a) `l` "established · you", as S28's "true-of-voice · you". (b) The note adds "though pr is masculine and the ending would then be a slip". |
| S26 | n | minor | Wrong grammatical label: "the nisba noun from nḏ". A -ty noun formed from a verb is not a nisba, which is formed from a noun or preposition. | "a noun in -ty formed from nḏ 'protect'". Pass 1 had kept this as "loose but harmless". |
| S33 | morph (pwy) | minor | Lemma `pw`. Every published occurrence of the written form pwy (ani-001-a, 017-a/b/c/d, 018-a/b, 079…, hymn-to-osiris and others) takes the house lemma `pwy` "this, that". | Lemma `pwy`. |
| S8 | l | style | "reckoned(?)" did not match the parallel "is-counted" in the same unit. | "is-reckoned(?)". |

Counts: 0 major, 10 minor, 1 style.

### Considered and refused

- **S12/S13 reading `msti` (U33 ti)**: The published parts read `msṯi` with V13. Here the established sign is U33, the note says so, and the lemma is the house `imsty`. Kept.
- **S5 `miy` (second reed tr i, reading y)**: This is the house practice for two reeds (e.g. ꜣny: each reed tr i, reading y). Kept.
- **S21 stray I9 coded suff ·f inside the ·k morph; G1 phon ꜣ in ḫfty**: The G1 coding matches the house (22× in published parts). The stray sign was refused in pass 1 with the 151-a precedent. Kept.
- **S11 mk with D36 det, wi as G43 phon + A1 det**: The published parts are split on D36 (phon ꜥ ×2, det ×2). Pass 1's choice is defensible and the note explains it. Kept.
- **S25 mryw·k as "passive participle"**: It could also be analysed as the relative form, but the label is defensible and the rendering "your beloved" is the same either way. Kept.
- **S9 "as a man at his task"**: ẖrt is "what belongs to one, affairs". "Task" is a fair English rendering, built from the gloss and not taken from a remembered translation. Kept.
- **S10 "to flood the riverbanks", S11 "here I am … you shall say"**: These follow directly from the glossed senses (smḥ, wḏb, mk wi, kꜣi), not from remembered wording. Kept.
- **S34 "alive" for ꜥnḫ, the kꜣp readings**: These are already marked doubtful. Pass 1 also refused them. Kept.
- **S7 "perhaps for the figure that speaks and answers" (A2 in šꜣbty)**: It is hedged and concerns the classifier only. Kept.
- **S20, S26, S32 background sentences (the body of Osiris, Horus as protector of his father)**: These agree with the published 151-a notes. Kept.
- **`ln`, `p`, rubric flags, "in red" notes, restored-word notes (w96–102 in S10/S11), Budge's numerals**: All rechecked against the packet. No change.
- **Budge-isms**: None in `l` / `i` ("triumphant", "saith" occur only in quotations of Budge in notes). The only modern-translation phrasing found was S9's "implanted", which was changed.

## Pass 2 — gloss

Edited in place by script. Checked by script after the edit: every morph lemma in units.json is a key of
known-lemmas.json or of gloss.json; no gloss entry is unused; every `__broaden__` value is the known-lemmas entry
copied whole + " · " + the new sense.

### Changes

| Lemma | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| kꜣ (`__broaden__`) | removed | minor | The broadening put a separate verb ("say, think") under the lemma of ka / bull / the particle. The house glossary already has that verb as `kꜣi`. The added sense was also pinned to this passage ("kꜣ·k … the reading is doubtful, and it may be the particle"). | Removed, since the lemma `kꜣ` is no longer used in units.json. |
| kꜣi (`__broaden__`) | added | minor | The units now use `kꜣi` for "you shall say", and the known entry has only "cry out, call aloud (?)" and "think, plan". | Old entry whole + " · also to say (?) (verb; kꜣ·k 'you shall say', bringing in the words to be spoken)". |
| smḥ (`__broaden__`) | value | minor | The added sense was pinned to the passage ("smḥ of the riverbanks"). It also derived smḥ from mḥ "fill", which contradicts the units note: that note explains the t of smḥt from the causative of mḥ "be drowned". | " · also to flood, fill with water (verb; of land)". |
| ḥwi (`__broaden__`) | added | minor | S9 now renders ḥwi "drive in", which the known entry "strike, hit, beat" does not cover. | Old entry whole + " · also to drive in (verb; of a stake or peg, by striking it)". |
| imntt (`__broaden__`) | added | minor | S1 uses imntt as the adjective "western" after ꜣḫt, but the known entry has only the noun "the West". (iꜣbtt already has "also eastern (nisba adjective …)".) | Old entry whole + " · also western (nisba adjective, feminine, after a feminine noun: ꜣḫt imntt 'the western horizon')". |
| kꜣp | value | minor | The entry ran several senses together with semicolons instead of the house " · also …" pattern. It invented noun senses ("lurker", "hiding place") in one bracket labelled "doubtful", with the doubt not attached to the right sense. | "kꜣp — to cense, fumigate (verb; the censer sign) · also to cover, hide (verb) · also hiding place, hide (noun) · also one who hides, lurker (?) (noun; a doubtful reading; Budge: Kep, as a name)". |
| sḏb | value | minor | The entry was pinned to this passage ("written sḏbt with a forked staff, the reading doubtful") and put "(?)" on the meaning, which is not in doubt. What is doubtful is the reading of the sign here, and the units note already says so. | "sḏb — obstacle, hindrance, impediment (noun; Budge: set'ebet)". |

Counts: 0 major, 7 minor, 0 style.

### Considered and refused

- **šꜣbty, kꜣt, ẖni**: The descriptions of how each is written (pool sign, man with a load, ẖn sign with the boat) are in the house style of ani-151-a's gloss ("with the brazier as classifier"). They are general to the lemma. Kept.
- **nḏty "(noun; formed from nḏ 'protect')"**: Correct, and it does not use the wrong "nisba" label that the units note had. Kept.
- **No missing lemmas**: Pass 1's split in S16 introduced `n` (preposition) and `·i`, both in known-lemmas. Pass 1's `mꜣꜥ-ḫrw·ti` uses `mꜣꜥ-ḫrw` and `·ti`, both known. Pass 2's `kꜣi` and `pwy` are known.
