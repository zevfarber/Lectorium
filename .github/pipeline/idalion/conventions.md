# The Idalion bronze tablet (Cypriot syllabary, Arcado-Cypriot Greek) — conventions

Pilot built 2026-12-15 (thread "Pilot the Idalion bronze tablet"). One story, `idalion-tablet.json`: the whole
tablet, sides A and B, 31 lines, 24 sense units. Build: `python3 .github/pipeline/idalion/build.py`.

## Edition (pre-1930, public domain)
- **Signs:** W. Deecke's syllabic transcription in H. Collitz (ed.), *Sammlung der griechischen
  Dialekt-Inschriften* I (Göttingen 1884), no. 60, pp. 27–29 (archive.org `sammlungdergrie00wendgoog`, leaves
  41–43; scans in `source/`). Transcribed line by line into `source/deecke-1884.txt`, with Deecke's word
  dividers (`|`) and the visible gaps where he prints none (`_`). Deecke: every sign is clearly legible; the
  tablet is complete. No gaps (Zev's rule) — none needed.
- **Greek reading:** C. D. Buck, *Introduction to the Study of the Greek Dialects* (Boston 1910), no. 19
  (archive.org `cu31924031214822`, leaves 200–201). Buck writes long ε/ο with macrons; Lectorium writes η/ω.
- Deecke's "ji" is the sign now read **wi** (Buck: ϝι) — encoded WI, noted in the three places it occurs. His
  v-series is w. Line 30 "ka-se": Buck prints καί, the signs spell κάς; κάς shown, noted.
- Numerals: Deecke prints l. 15 "III I" and l. 26 "IIII I"; both he and Buck read 4 (δ΄). Encoded as AEGEAN
  NUMBER FOUR, with a numNote.

## Script model
- Words model, as Aqhat/Luwian: one word = one Greek word; where Cypriot spelling runs a final consonant into
  the next word (to-no-na-si-ku-po-ro-ne = τὸν Ὀνασικύπρων), the two Greek words stay one written word and the
  shared sign appears in both morphs' `g`.
- Glyph: `{s, sign: "PA", role: "phon", tr: "pa"}`; numerals role `num` (sign N1/N2/N4); the divider is a
  `punct` glyph (U+10100 AEGEAN WORD SEPARATOR LINE) on the word it follows.
- Word fields: `reading` = syllables (pa-si-le-u-se), `say` = `gr` = Greek (βασιλεὺς; unwritten letters in
  brackets), `rom` = plain-letter pronunciation for the popup. Numbers: `say` = the Greek number word, `num`,
  `numNote`.
- Reader: `script: "cypriot"`; switch pa-si-le-u-se | βασιλεύς; popup Greek / signs / said; Signs = the full
  syllabary grid (used signs dark). Font Noto Sans Cypriot (fonts/, OFL, Google Fonts subset incl. Aegean numbers).
- Shelf: language "Arcado-Cypriot Greek", shown on the Ancient Greek shelf (shelfOf in index.html/reader.html).
- Presented left to right (the bronze runs right to left), line breaks ‖ from Deecke's line numbers.

## Translation
- `l` follows the Greek word order; `i` real English. Names untranslated (Onasilos, Stasikypros, Athana in `l`,
  Athena in `i`). Hapax words (ὐχήρων, ἰρών, ἰναλαλισμένα, ἄλϝον, πανώνιος, ὐϝαῖς ζᾶν) glossed with "(?)" and a
  note saying the meaning is inferred.

## Voice
- Candidates (voices_pilot.py "idalion"): A German carrier with greek_g2p pins via cypriot_g2p.py (the Homer
  convention + ϝ = w, j = y), B Gemini, C modern Greek voice. Zev's rule: the higher phoneme-check score wins.
- Result 2026-12-15 (audio-pilot/voices.html): Gemini 84%, German carrier 82%, modern Greek 82% -> Gemini.
  Wired: build_gemini.py LANGUAGES "Arcado-Cypriot Greek" (layer say, "plain": brackets spoken, no pause at
  tablet line ends; production prompt forbids modern-Greek sounds) + pick_targets GEMINI_LANGUAGES. Audio
  waits on build_gemini ENABLED, like the other Gemini works. Caveat: the recognizer heard the Gemini sample
  use modern-Greek fricatives (v, ð, θ, x) and still scored it highest; the broad-class check does not
  separate stops from fricatives well enough to police the Homer convention.
