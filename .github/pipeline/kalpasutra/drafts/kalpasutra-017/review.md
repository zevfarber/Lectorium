# Review — kalpasutra-017 (Jinacaritra §§121–132; Jacobi pp. 64–66 = PDF 80–82)

Checked against the page images (PDF 80, 81, 82: text and every footnote) and Jacobi's printed glossary
(page images PDF 146–147, 152, 166–167, 186; the rest from the two OCR files). Pilot 001 and conventions.md
house renderings compared. All edits made by script (json, ensure_ascii=False, indent=1).

## Pass 1 (units.json)

Labels, original → l, l ↔ i, footnotes: the draft is sound. The 42 rains add up (1+3+12+14+6+2+1+1+1+1 = 42),
the footnote reports match the printed apparatus section by section (§§121–132), the jāva restorations
match the full text of §124 and §120, and §129's "3" note names the expansion (read samaṇe bhagavaṃ Mahāvīre).
§127's "kevala, the supreme knowledge and perception: infinite, unsurpassed, …" follows the published pilot 001 §2
word for word, so it was kept, although conventions.md lists "supreme, absolute knowledge and perception".

Changes:
- u4 · n · minor · Jacobi's glossary gives aṃtarāvāsa = varṣārātrī (p. 131), not "varṣārātra" · corrected.
- u6 · n · minor · "printed with a short first e-s-a" was garbled · now "printed with a short a in its second syllable".
- u8 · l · minor · l asserted "Praṇītabhūmi", which the note itself calls uncertain and i does not use · l now "at-Paṇiyabhūmi".
- u16 · l, n · minor · acce: l "Arcā(?)" and note "perhaps arcā, 'worship'" — Jacobi's glossary prints "acca arcya; name of a lava 124" · l "Acca", note gives arcya and says the sense of the name is uncertain.
- u16 · n · style · savvatthasiddhe: added that Jacobi's glossary (p. 170) spells it savvaṭṭhasiddha.
- u28 · i · minor · "have not been paid in full measure" was an invented nuance for no udie 2 · now "the worship and honour paid to … has not been on the rise" (keeps the image of a rising star; note on the doubled udie unchanged).

Refused / left:
- u2 · i leaves takkaṃ untranslated (Jacobi: tatka, idam — a pronoun with maṇo); the l has "that(?)" and the note explains. Acceptable.
- u23 · i commits to "a fast that looks to the far shore" for pārābhoyaṃ; the l marks (?) and the note gives both commentary explanations. Left; orchestrator may prefer a neutral i.
- u25 · note says M writes "bhagavaṃ Mahāvīre"; the footnote may read Mahāvīro (scan too faint to be sure). Left.
- Minor footnotes not reported (cha not in B E; °e C E H for apacchimaṃ; H adds ṇaṃ after savvannū; pa° E for ppahīṇe): not needed by a reader.

Established text: checked against PDF 80–81; no misreading found. savvatthasiddhe is printed with a dental tth in the
text (zoomed); the glossary has ṭṭh — a print inconsistency, text kept as printed.

## Pass 2 (units.json after edits + every gloss.json entry, 142 keys incl. __broaden__)

Checked every lemma's Sanskrit against Jacobi's glossary entries (images for uppayamāṇa, aṃtarāvāsa, Nāyaya,
savvaṭṭhasiddha; OCR for the rest: takka tatka (idam), rajjū rajjuka (lekhaka, cf. lajūka Aśoka), khudda in khuddāya
kṣudrātmā 129–130, havvam bhavyam? (śīghram), anuddharī an-uddharin, niriti "name of a night", Paṇiyabhūmi n. pr.,
nāyaya Jñāta-ja 127, Lecchai n. pr. (Licchavi), pijja preman, ṭhiya sthita, aṭṭhiya a-sthita, udiya udita, pūyā pūjā,
saṃkaṃta saṃkrānta, bhāsarāsi bhasmarāśi, uvayamāṇa avapatat, uppayamāṇa utpatat, amtagaḍa/amtakaḍa antakṛt,
tao trayas 122). No invented senses found beyond those below.

Changes:
- uppayamāṇehi · lemma · major · "Jacobi: autpatat" is an OCR artefact (the â of -māṇa run into utpatat) · now "Jacobi: utpatat".
- uvayamāṇehi · lemma, gloss · minor · "avapatat or upapatat; uncertain" — Jacobi gives avapatat without doubt · now "Skt avapatat; Jacobi", doubt removed.
- aṃtarāvāsaṃ / aṃtarāvāse / aṃtarāvāsassa · lemma (and gloss) · minor · varṣārātra → varṣārātrī (as printed).
- acce · gloss · minor · "Jacobi gives arcya, which is itself uncertain" — Jacobi does not query it · now says only the sense of the name is uncertain.
- suvvay’aggī · lemma · minor · "Jacobi: Suvvaya" cited his entry for a gotra name (Th.), not this word · now "Jacobi gives the whole word only as suvvayaggi, name of a day".
- vesaliṃ · lemma, gloss · minor · OCR-derived "Jacobi: Vesali" dropped; garbled "short e-s-a" fixed.
- havvam āgacchai · lemma, gloss · minor · glosser's working remark ("I could not find it in the OCR") would have shipped to readers; entry is in Jacobi (havvam bhavyam? (śīghram) 132) · rewritten.
- pārābhoyaṃ · lemma · minor · "'varābhoga' as a variant" misdescribes Jacobi's bracketed Sanskrit (OCR uncertain between var-/vār-) · now "Jacobi glosses it with a bracketed Sanskrit and refers to his notes"; gloss (doubtful, both explanations) kept.
- jā · lemma · style · "ja (Skt yā)" → "ja (Skt yad)" (stem, not the inflected form).
- savvatthasiddhe · gloss · style · now cites Jacobi's spelling savvaṭṭhasiddha.

Doubtful senses already marked in the file and kept: takkaṃ, a-rahā, khattiya, paṇiya-, piṭṭhi-, rajjū, uvasami, niriti,
suvvay’aggī, khuddāe, pārābhoyaṃ, kuṃthū's derivation.
Not verified on the image (OCR did not find the entry): samujjāa "Jacobi: samudyata", pariyāya "with pariyāga beside it"
(the OCR shows "pariyāya ("ga) paryāya 121", which supports it).

Assemble test: `34 units ok`.

House renderings worth adding (for the orchestrator; conventions.md not touched): kāla-gae … savva-dukkha-ppahīṇe
(the nirvāṇa formula) "died, passed beyond, rose up, the bonds of birth, old age and death cut, … perfected, awakened,
freed, one who has made an end, wholly at peace, rid of all suffering"; vāsā-vāsa "rains-residence", aṃtarāvāsa
"rainy season"; niggaṃtha/niggaṃthī "Nirgrantha monks/nuns"; chaumattha "not yet omniscient"; jaṃ rayaṇiṃ ca ṇaṃ
… sā rayaṇī "On the night when … that night" (nominative variant of 013's).
