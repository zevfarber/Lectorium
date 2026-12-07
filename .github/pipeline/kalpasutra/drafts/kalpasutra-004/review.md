## Pass 1

What was checked:
- Tiling, by script. There are 8 blocks, §§17–24, cut into 39 units: 4 + 3 + 6 + 2 + 14 + 4 + 4 + 2. Each block equals its units joined with single spaces. No unit crosses a block. After the edits, every `t` was asserted unchanged.
- Every note's grammar and Sanskrit equivalents.
- `l` against `t`, word by word, and `l` against `i`.
- Consistency with conventions.md and the published parts (kalpasutra-001.json, kalpasutra-003.json, and 002 for §§5–12 references).
- Jacobi's page images pp. 37–39 (PDF 53–55), text and footnotes, read at 200 dpi with pdftoppm. PyMuPDF was not importable.
- Jacobi's notes (p. 103) and his glossary, used as lexical aids and read through the archive OCR in source/raw. No modern translation was consulted.
- units.json was edited by script (json load/replace/dump, ensure_ascii=False, indent 1).

### Changes (unit · field · severity · what was wrong · what was done)

- 24 · n · **major** · The note said "The text says no more of it" about Triśalā's embryo. In fact the later text (§28, on Jacobi p. 40) narrates that move too: "je vi ya ṇaṃ se Tisalāe khattiyāṇīe gabbhe, taṃ pi ya ṇaṃ Devāṇaṃdāe … sāharai". · Now: the exchange is to be complete, and the text tells both moves again when the god carries them out.
- 2 · n · minor · The note gave an unsupported reason for listing brahmins: they "live by gifts" and so are put with beggars. This was speculation stated as fact. · Now: the text does not say why; it is plain only that a Jina must be born a kṣatriya. Added Jacobi's own note (17), which compares the Jātaka, where a Buddha is born only into a kṣatriya or a brahmin family.
- 27 · n · minor · The note implied that the name comes from hariṇa, "antelope", and asserted an antelope head in Jain art. The commentary quoted in Jacobi's note (21) divides the name as Hari-naigameṣin, "Hari's (Indra's) Naigameṣin", the receiver of his commands. Jacobi's glossary also has Hari-naigameṣin. · Now gives the commentary's division. The goat-headed Naigameṣa of wider lore and the animal-headed Jain images are stated with hedging, and the antelope claim is cut.
- 5 · n · minor · The Ugra/Bhoga/Rājanya explanations were stated as "Jain tradition". Jacobi's note 18 quotes the commentary for the Ugras (appointed guardians by Ādideva) and the Bhogas (treated as gurus) only. The Rājanya-as-companions claim is not in his quotation. · The note now attributes Ugra and Bhoga to the commentary as quoted by Jacobi, and Rājanya to "the tradition".
- 5 · n · minor · "the royal line of twenty-one of the Tīrthaṅkaras, and … the other two" made 23 Jinas in all. The pilot counts 21 + 2 of the 23 before Mahāvīra. · Now "twenty-one of the twenty-three Tīrthaṅkaras before Mahāvīra".
- 9 · n · minor · On the vā: the note did not say that Jacobi's footnote (19.6) gives it as missing in A and E. · Added that, with "a mere filler or an emphatic 'indeed'", and that `i` leaves it out.
- 9 · n · minor · Nāma-gotta was taken flatly as the two karmas together. · Added the alternative: nāma as the particle "namely", giving "the karma, namely gotra". Added that the tradition's story concerns gotra. Marīci is now attributed to "the later tradition". The story is sound and well attested in the tradition, so it was kept.
- 9 · l · minor · kammassa was rendered as bare "karma" among genitives. · "of-karma". The same fix was made in unit 34.
- 35 · n · minor · "In speaking to Hariṇaigameṣin Śakra leaves out the clause about entering the womb" credited Śakra with a deliberate choice. Jacobi's footnote 19.13 shows that manuscript A lacks the clause even in §19. · Now neutral: the clause is not here, as it is not in §19 in manuscript A. Also noted the changed order, kiviṇa before bhikkhāga.
- 11 · n · minor · Supports unit 35. · Added that Jacobi notes manuscript A lacks this clause.
- 17 · i, n · minor · The drafter's flagged point on Nāya-khattiya-Harivaṃsa. `i` took the compound as "Jñātṛ kṣatriyas", but the six-item lists of §18 and §22 have khattiya as a family of its own, with Nāya here in the place of Ikkhāga. Jacobi's footnote 18.3 also shows that A and E add nāya-kulesu vā in §18. · `i` is now "or Jñātṛ, kṣatriya or Harivaṃśa families". The note gives this reasoning and keeps "families of the Jñātṛ kṣatriyas" as the alternative. `l` is unchanged, being neutral.
- 0 · n · minor · bhavissaṃ: "the final consonant is lost" left the -ṃ unexplained. · Now: the word takes the neuter -aṃ of an a-stem, since no word may end in a consonant.
- 0 · n · minor · bhavvaṃ was asserted as present. This was the drafter's flagged point. · Now argued: "set between a past and a future, it must stand here for the present". `l` keeps "is-to-be".
- 1 · n · minor · Tīrthaṅkara and Jina were used but not explained in this part, which conventions.md asks for at first use per part. · Added "the Jinas or 'conquerors', the 'ford-makers' who open a crossing over the ocean of rebirth" (the pilot's wording).
- 1 · n · minor · "Nominative plurals in -ā" did not cover cakkavaṭṭī. · Added "in -ī for the i-stem".
- 6 · n · minor · "Jacobi prints each as his manuscripts give it" (annayara/aṇṇayara) is inexact. His footnote 18.5 gives ṇṇ for A, yet he prints nn. · Now "both spellings are found in Jacobi's manuscripts". Unit 32 was changed the same way.
- 6 · n · minor · jāi/kula, mother's side and father's side: this is the commentary's explanation, as quoted in Jacobi note 18. · Now "explained by the commentary".
- 7 · n · minor · The ten wonders, including Malli as a woman Tīrthaṅkara, are a Śvetāmbara count, since Digambaras hold Malli to be male. · Now "the Śvetāmbara tradition counts ten in the present descending half-cycle". A second Digambara sentence was deliberately not added.
- 12 · n · minor · The Digambara sentence "conceived by Triśalā alone" was ambiguous: it could be read as "without a father". · Now "in their tradition Mahāvīra is conceived in Triśalā's womb, and there is no transfer". It is neutral, and it is the only Digambara sentence in the part. 003's sentence was in a different part.
- 26 · n · minor · The note gave Skt saṃprekṣate and then called -e- the "-aya- of a causative stem", which is self-contradictory. · Now: -ei, properly the ending of a causative stem, serves for many verbs in this Prakrit.
- 28 · n · minor · "vayāsī … as in §16": in 003 the vayāsī before the hymn ends §15. · "as in §15".
- 24 · n · minor · Je … se was presented as relative and correlative. Here se is part of the je se idiom, and taṃ is the correlative. · Now points to je se gimhāṇaṃ (§2), "answered by taṃ".
- 4 · n · style · "Evaṃ khalu (evaṃ khalu)" was redundant. · "(the same words in Sanskrit)".
- 6, 32 · i · style · "…pure in birth, family and lineage, have they come" was a resumptive "they" with inversion after the subject had already been given. · Now "…: into such have they come, and do come, and will come."
- 8 · i · style · "When" was capitalized after unit 7's colon. Unit 34, the same sentence, has "when". · Now lowercase.
- 12, 36 · l · style · "by-yoni-birth-going-out": yoni is not English, and `i` and the note say "womb". · "by-womb-birth-going-out".
- 13, 37 · i · style · "And now the ascetic Mahāvīra" lost ayaṃ, "this one here", which the note stresses. · "And this ascetic Mahāvīra".
- 19 · i · style · "it is right for me" disagreed with the note ("it is best for me to …") and with `l` ("better"). · "So it is best for me too".
- 25 · i · style · "that too to have transferred" was clumsy. · "to have that too transferred".
- 31 · l · style · cakka bala was rendered as full titles, which hid the abbreviation the note explains. · "Cakra(vartins), Bala(devas)".
- 31 · n · style · Added "with kṣatriya now before Ikṣvāku" (order against §18).

Totals: 1 major, 21 minor, 9 style (31 changes).

### Considered and refused

- 3 · āyāiṃsu, "come" vs "be born" (flagged): "come" is right. §19 sets āyā- and vakkam- (entering the womb) against nikkham- (birth), so the verb cannot mean birth. Jacobi's glossary gives ā-yā. Left.
- 2 · aṃta vs paṃta (flagged): Jacobi's glossary gives anta-kula and prānta. The note's "how they differ is not clear" is honest. Renderings "low" and "mean" were kept.
- 0 · `l` "is-to-be" for bhavvaṃ: this is the literal sense of the gerundive. The note now explains the present force, and `i` has "it is". Left.
- 11 · vakkam- < avakram: Jacobi's glossary gives apa-kram (vakkaṃta = apakrānta). Avakram is the usual derivation and fits the sense "descend" that 001 uses. Left. The point could be added at pass 2 if wanted.
- 2 · bhikkhāga = bhikṣāka: Jacobi gives bhikṣuka. Both are valid Sanskrit and the sense is unaffected. Left.
- 15 · jīya = jīta, "established custom": confirmed by Jacobi's glossary (jīta, ācāra) and his note 21 (jītam ācaritaṃ kalpa). The jīta-vyavahāra remark and "many Śakras" are sound. Left.
- 7 · Ten wonders with Malli: sound for the Śvetāmbara tradition. Kept, now labelled as Śvetāmbara.
- 8 · The १०० note: hedged ("it seems") and matching establish-log. Left.
- 17 · rāinna: footnote 21.11 reads "ṇṇ A, rāyanna M". The note's "probably reflecting a manuscript spelling" is hedged enough. Left.
- 18 · Square-bracket note: footnote 21.17, "not in ABCE", confirms "A and C (B and E lack them too)". Left.
- 10 · Round-bracket note: footnote 19.11, "not in AB", confirms it. Left.
- 36 · nikkhamaṇeṇāṃ: footnote 23.6 concerns ṇi- in A, not the final ā. The note's "probably a misprint, though that is not certain" stands. Left.
- 25 · ti kaṭṭu as "With this thought" rather than the house "With these words": these words are thought, not spoken (saṃpehei), and the note says so. Left. **For conventions.md:** ti kaṭṭu → "with this thought" when the words are thought.
- 18 · "transferred" at the end of the long `i` sentence (units 16–18) is awkward but grammatical ("to have the Arhats … transferred"). It mirrors the text's verb-final build, which the pilot also keeps. Left.
- 27 · The list of sound changes for pāyattāṇiyāhivai is incomplete (d lost, tt, k lost). Jacobi derives pāyatta from padāta, not pādāta. This is not misleading; the glosser can carry it. Left.

### For the glosser (gloss.json not touched)

- `hariṇegamesiṃ`: the commentary divides the name as Hari-naigameṣin, "Hari's (Indra's) Naigameṣin" (Jacobi note 21, glossary "Hari-naigameṣin"). It should not be glossed from hariṇa "antelope".
- `nāya-khattiya-harivaṃsa-kulesu`: the gloss should allow the three-item reading ("Jñātṛ, kṣatriya and Harivaṃśa families").
- `vakkaṃte` and other vakkam- forms: Jacobi has apa-kram, against the units' avakram. Either can stand; flag the gloss if it is pinned to one.

## Pass 2

What was checked:
- All 39 units, read again fresh.
- Every gloss.json entry: 106 forms, `__broaden__` empty. Each was checked against the text, the units' notes, known-forms.json, 003's gloss.json and published 002/003 (for house lemma style), and Jacobi's 1879 glossary, read through the archive OCR in source/raw.
- Coverage, by script: the gloss.json keys equal the novel-forms.json keys exactly (106 = 106).
- Tiling: every `t` was asserted unchanged.
- Both files were edited by script (ensure_ascii=False, indent 1).

### Changes — gloss.json (form [member] · field · severity · what was wrong · what was done)

- āyāiṃsu, āyāiṃti, āyāissaṃti · lemma, gloss · **major** · Glossed "to be born" (Skt ā-jan, ā-jāyate). This contradicts the units, whose note says §19 shows the verb does not mean birth, and Jacobi's glossary (ā-yā; -iṃti 3 pl. pres., -iṃsu 3 pl., -issaṃti 3 pl. fut., §17). · Now āyā (Skt ā-yā), "to come (to), come into (a family, as a new life)", with "came / come / will come".
- hariṇegamesiṃ · lemma, gloss · minor · The gloss was pinned to this passage ("who carries out the transfer"), and the commentary's division of the name was missing. · Lemma now adds "Jacobi hari-naigameṣin". The gloss is general: commander of Śakra's foot-soldiers, with the commentary's "Hari's (Indra's) Naigameṣin".
- nāya-khattiya-harivaṃsa-kulesu [kula] · gloss · minor · Gave only one reading. · Both readings are now given: "Jñātṛ, kṣatriya and Harivaṃśa families", or "families of the Jñātṛ kṣatriyas and the Harivaṃśa".
- vakkamiṃsu, vakkamaṃti, vakkamissaṃti · lemma, gloss · minor · Jacobi's derivation was missing. "Entered" did not match the units' "descended" (and 001's). · Lemma "vakkam (Skt ava-kram; Jacobi apa-kram)". Gloss "to descend (into a womb), enter", with "descended / descend / will descend".
- tīya-paccuppaṇṇa-m-aṇāgayāṇaṃ [m] · gloss · minor · The wording differed from the house entry used in 002 and 003 for citta-m-āṇaṃdie. · Now exactly "a linking m between vowels; no meaning of its own", with lemma "m".
- kāremāṇesu, pālemāṇesu · lemma, gloss · minor · The participle stem was the lemma, against 003's kār (Skt kāray) and pāl (Skt pālay). Both were also called "masc.", but they agree with kula, which is neuter. · 003's entries were matched, and the case is now "loc. pl.".
- sāharāvittae · lemma, gloss · minor · "Skt saṃhṛ, caus. saṃhārayitum" gave a single causative. The form is the -āve- causative of sāhar (Jacobi: "-āvittae inf. caus."). · Lemma "sāharāv (causative of sāhar, Skt saṃ-hṛ)". The gloss names the infinitive in -ittae (Skt -itum).
- nāma-gottassa [gotta] · gloss · minor · · Added the alternative given in the unit 9 note: nāma as the particle "namely", making it gotra-karma alone.
- deva-rāīṇaṃ [rāya] · lemma, gloss · minor · "rāi, rāya" as a double lemma, against 003's rāya (Skt rājan). · "rāya (Skt rājan)", "king (rāīṇaṃ: gen. pl. masc., Skt rājñām)".
- cakka, bala · gloss · minor · Glossed as "nom. pl." and pinned to this passage. The forms are bare stems written as abbreviations. · General entries: "wheel, discus; also written alone as an abbreviation of cakkavaṭṭī", and "strength, might; also … of baladeva".
- bhavvaṃ · gloss · minor · "possible, future" did not cover the present sense that the unit note argues for in the bhūya/bhavva/bhavissa triad. · Added that sense, with "gerundive".
- bhavissaṃ · lemma · minor · "Skt bhaviṣya" is not the source. · "Skt bhaviṣyat"; added "future participle".
- kāsava-gottassa [gotta] · gloss · minor · "gen. sg. neut.": the compound is an adjective agreeing with Siddhatthassa. · "as the end of an adjective compound … gen. sg. masc.".
- pāyattāṇiyāhivaiṃ [pāyatta] · lemma · minor · "Skt prob. pādāta": Jacobi gives padāta (§21). · "Skt padāta, pādāta". The unit 27 note was changed to match.
- ayaṃ · lemma · minor · "aya (Skt idam, ayam)": 003's lemma for this pronoun is ima (Skt idam). · "ima (Skt idam)", "this, this one here (ayaṃ: nom. sg. masc.)".
- ese, esa · lemma · style · "esa (Skt eṣa, etad)" against 003's eya (Skt etad) for esam. · Lemma eya (Skt etad), with the form explained in the gloss.
- log’-accheraya-bhūe [bhūa] · lemma · style · Lemma "bhūa", against bhūya in bhūyaṃ and in Jacobi (bhūya = bhūta). · "bhūya (Skt bhūta)". The accheraya gloss gained "an event against the regular course of things", from the unit 7 note.
- samuppajjai · lemma · style · "samuppajja (Skt samutpadyate)" against 003's samuppajj (Skt sam-ut-pad). · Matched 003.
- udaeṇaṃ · lemma · style · "udaa" against Jacobi's udaya. · "udaya (Skt udaya)".
- aṇṇayaresu · lemma · style · The lemma was spelled annayara for a ṇṇ form. · "aṇṇayara".
- all paṃta members (5 forms) · gloss · style · "inferior, vile (Skt prānta, …)" repeated the Sanskrit. "Vile" is stronger than the units' "mean". · "outlying, low, mean (literally 'lying at the edge')".
- all tuccha members (6 forms) · gloss · style · Began with "mean", which the units use for paṃta. · "empty, of no account, insignificant".
- all bhikkhāga members (6 forms) · lemma · style · Jacobi's equation was missing. · "Skt bhikṣāka, bhikṣuka".
- carama-titthayaraṃ, puvva-titthayara-niddiṭṭhaṃ [titthayara] · lemma · style · "Skt tīrthaṅkara" against 003's "Skt tīrthakara". · Matched 003.
- baladevā · gloss · style · "one of the nine white heroes" was obscure. · "elder half-brother and companion of a Vāsudeva".
- tisalāe, gabbhe, saṃpehei, saṃpehittā · gloss · style · · Added "fem." for tisalāe, "also loc. sg." for gabbhe, and "resolve" for the saṃpeh- forms (the unit 26 note).

### Changes — units.json

- 11 · n · minor · Jacobi's derivation of vakkam- was missing, so the note was out of step with the gloss. · Added "Jacobi's glossary derives it from apa-kram".
- 27 · n · minor · Jacobi's padāta was missing for pāyatta. · "padāta- (or pādāta-)".
- 2 · n · style · Jacobi's equation was missing for bhikkhāga. · Added "Jacobi bhikṣuka".
- Read again fresh: nothing else found. Pass 1's changes read correctly in context.

Totals: 1 major, 17 minor, 12 style (30 changes: 27 to gloss.json, 3 to units.json).

### Considered and refused

- `__broaden__`: all 35 known forms were checked against their uses here. None needs broadening. taṃ already has "so, therefore" alongside the pronoun. bhagavaṃ already has acc. sg. devāṇuppiyā is voc. sg. (one god is addressed). je and se are nom. sg. masc. (gabbhe). vakkaṃte (Skt avakrānta) has the right sense; its etymology, Jacobi's apakrānta, is not a broadening of sense.
- -eṇaṃ instrumentals (udaeṇaṃ, joṇi-…-nikkhamaṇeṇaṃ): "instr. sg., ending -eṇaṃ for -eṇa" is correct and fits 003's practice ("instr. sg."). Left.
- jīyaṃ = jīta, "established usage, custom": this is Jacobi's own equation (jīta, ācāra). Left.
- harivaṃsa, "the lineage of Hari": general and correct. Left.
- nāya = jñāta: this is Jacobi's equation. "(Jñātṛ)" is kept in the gloss, as in the units. Left.
- gabbhattāe, kucchiṃsi and the other known forms were reused without change, as the packet asks.
- ceva gloss "(no ceva ṇaṃ 'never, however')": the idiom is a general use of the form, not a line pin. Left.
- arahaṃta "one worthy": this is the literal sense of arhat. Left.
