# Establish log — kalpasutra-031 (Jacobi p. 93, §56 to p. 94 head = PDF 109–110)

Extent: Sāmācārī §§52–56, 5 blocks (all p: true, no verse). §52 ("vāsā-vāsaṃ p. bhikkhū ya icchijjā vatthaṃ vā …")
opens after 030's §51 (p. 93 line 7). The last closing number on p. 93 is (55.); §56 (the three vessels) opens on
p. 93's last line and closes on p. 94 line 2, so it is taken whole (as 028–030). §57 ("… go-loma-ppamāṇa-mittā vi kesā …")
opens 032. Page heads "51—56" (p. 93) and "56—62" (p. 94) agree. "pages" = "93–94" (parts.json keeps 93).
Every line read from the page images at zoom 3 and 5, doubtful spots at 10. The OCR (source/raw) was not used.

## Tool
hooks.words_of read the bare ’ in §52 'ṭhāittae.’ atthi' (a quotation Jacobi closes but never opens) as an elision
mark before a vowel and glued the two words, so pin refused. Now a ’ after punctuation (.,;:?!) always closes a
quotation and never joins. words_of output for every block of 001–030 checked identical before/after.

## Decisions
- Footnote figures dropped (including the raised 5 / 8 that open variant ranges: "⁵egaṃ", "⁸viyāra-"); Roman group
  numerals XVIII–XXI dropped, as before.
- Dotted ạ (ā from contraction) → ā: sejjāsaṇieṇaṃ, sejjāsaṇiyassa (§§53, 54), amiyāsaṇiyassa, miyāsaṇiyassa (as ọ → o).
- p. = pajjosavie before bhikkhū (§52, as 030) and before no/kappai/niggaṃthāṇa (§§53, 55, 56) — for the draft: hooks.ABBR_BEFORE
  is keyed on the next word; the draft firing must check what p. expands to there (pajjosavie or pajjosaviyassa) and teach it.
- §52 the going-out group "gāhāvai-kulaṃ bh. v. p. v. n. v. p. v.," as in 030 §46.
- Italic jāva (§52, twice: after muhuttagaṃ jāṇāhi the first jāva is roman = yāvat, kept as the word; the italic ones after
  gāhāvai-kulaṃ) and italic taṃ c’eva (§52) kept as plain words.
- Kept as printed: §52 the first speech ends "ṭhāittae.’" with no opening ‘ (where it begins — after icchijjā? — is the
  drafter's to say); kā’-ussaggaṃ twice but kā’-ussagaṃ (single g) once, in the quoted request; ittha; ahā-sannihie
  (line-end hyphen repeated at the next line's head: one compound hyphen); āyāṇam eyaṃ / aṇāyāṇam eyaṃ with plain m
  before the vowel (as kim āhu); §53 aṇātāviyassa (t) beside §54 āyāviyassa (y); spaced hyphens in uccā - kuiyassa,
  aṭṭhā - baṃdhissa, vihāra - bhūmiṃ closed up.
- Figures "2": §53 abhikkhaṇaṃ 2, §54 abhikkhaṇaṃ 2 and tahā 2 (§53 writes tahā tahā out).
- Line-end hyphens joined: pajjo-|savaṇāo is in 032; in this part abhi-|kkhaṇaṃ (§54).

## Unsure
- §52 vihāra-bhūmiṃ: the m is broken in the print (looks like "bhûnim"); read bhūmiṃ, as viyāra-bhūmiṃ beside it.
- §53 sejjāsaṇieṇaṃ: the dot under the final m is faint; read ṃ (instrumental -eṇaṃ, before a consonant).
