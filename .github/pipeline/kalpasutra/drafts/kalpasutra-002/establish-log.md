# kalpasutra-002 — establish log (2026-12-06)

Jacobi 1879 pp. 34–36 (PDF 50–52), Jinacaritra §§5–12. §12 begins on p. 35 and closes on p. 36 ("… evaṃ vayāsī: (12.)"),
so the part takes its last line from p. 36; §13 (p. 36) opens the next part. Read from the page images at zoom 3–10;
the archive.org OCR (kalpastrabhadra00jacogoog) was used only to check that no word was skipped (it agrees word for word).

## Decisions
- Jacobi sets a dot under some long ā as well as under o (dhārậ-haya, bhaddậsaṇa, suhậsaṇa, dīhậu, somậkāraṃ):
  the same contraction mark as his dotted ọ, so by the same rule it is dropped → ā.
- ô in "lābhô" (§9) → o (conventions: ô → o).
- italic -m- in haṭṭha-tuṭṭha-citta-m-āṇaṃdiyā (§5) kept as printed: the inserted (sandhi) m.
- m (not ṃ) before a vowel as printed: aturiyam acavalam, eyam aṭṭhaṃ, jovvaṇagam aṇuppatte, joisām ayaṇe.
- 2ttā (§8) kept as printed: the manuscripts' abbreviation of the absolutive of the verb just named (karettā).
- Line-end hyphens that only split a word joined: viikkaṃt-|āṇaṃ, Devāṇ-|uppiyā, paṃ-|camāṇaṃ, paḍi-|puṇṇa, mai-|puvvaeṇaṃ
  (a compound hyphen at line end kept: dhārā-|haya, itihāsa-…, saṭṭhi-taṃta-|visārae).
- The quotation opened at §6 closes at §7; the one opened at §9 closes at §11 (diṭṭha’ tti).
- Variant spellings inside the part kept as Jacobi prints them: kayaṃbuyaṃ (§5) / kalaṃbuyaṃ (§8);
  samussasiya (§5) / samūsasiya (§8); karittā (§5) / karettā (§8); diṭṭhā (§9) / diṭṭha (§11).

## Unsure
- §6 "Devāṇuppiyā!" — after the footnote figure there is "!" and possibly a faint colon; read "!" only.
- §10 "visārae" — a speck under the s looks like ṣ; Prakrit has no ṣ and the OCR reads s; taken as a print flaw.

## Tool fixes (kalpa_lib.py, hooks.py; first part with these features — the pilot had none)
- "!" and "?" accepted as trailing punctuation; a figure-only token ("2") skipped by the conversion check (the build already glossed it).
- "2ttā" converted as २त्ता and exempt from the footnote-figure check.
- An m-final word no longer joins a following "[", "(", "‘" or figure; an elision ’ joins only a word that begins with a vowel
  (before a consonant ’ closes a quotation: diṭṭha’ tti). Pilot re-split unchanged (223 words, joins ih’ eva, jogam uvāgaeṇaṃ).
