# Sefer Raziel HaMalakh — conventions (from the pilot raziel-001, approved by Zev 2026-12-09)

The model for everything is the pilot: `part001.py` (data), `raziel-001.json` (output). Read both first.

## Edition and source
- First printing, Amsterdam 1701 (Moshe ben Avraham Mendes Coutinho), scan of the copy at the
  University of Pennsylvania Libraries (https://colenda.library.upenn.edu/catalog/81431-p30863b74, rights: No Copyright, United States).
  `page.py` fetches the page images. Scan p. 1 title page, pp. 2–3 printer's preface, pp. 4–92 the book,
  pp. 93–94 modern catalogue cards (not the book). Folio = the Hebrew leaf letter at the top right of a recto.
- Sole-source: the print plus public-domain lexical aids only (Jastrow 1903, BDB, Levy). **Never** consult or
  paraphrase Savedow's English (2000), Rebiger's German edition/translation, or any modern translation.
  Old public-domain Bible translations may be used silently as meaning checks only.

## Reading text (`t`)
- The print, letter for letter, **unpointed**. Keep its spellings (defective and plene, Aramaic forms, ﭏ written אל).
- Keep the printer's signs: ה׳ (four-letter name), abbreviation strokes (׳ ״, written with Hebrew geresh U+05F3 /
  gershayim U+05F4), נ״א variants (in editor's parentheses), the colon (:) that closes a paragraph.
- **Misprints rule** (README 5b): a clear misprint is corrected in `t` and listed in `EMEND` (unit, printed, read);
  the unit's note says "The print has X, a misprint for Y, corrected here." Doubtful readings stay as printed and the
  note says so. Worn or broken type that is plainly the right letter is read as that letter without a note.
- Editor's punctuation (commas, full stops, question marks, semicolons, parentheses) for the reader; the source
  statement says so. Units = the editor's sense-units; `p: true` on the first unit of each printed paragraph
  (a paragraph starts with the large initial word in the margin). Running heads, leaf letters, signature marks and
  catchwords are not text.
- `source/transcription-NNN.txt`: the editor's reading of the print, before corrections, one unit per line, no added
  punctuation. build.py checks `t` against it.

## Drawings, seals, amulets, magical alphabets
- **Shown, not transcribed.** Crop each from the scan with `page.py fig` into `img/raziel-NNN/` and attach it to the
  unit that introduces it as `"fig": [{"f","w","h","cap"}]` (in the unit's flags). The caption says what it is
  and where ("The seal of …, as printed, fol. Xb"). Letters and words written *inside* a drawing are not
  transcribed; if the surrounding text explains them, the note may quote the legible ones. Rows of
  "angelic script" or cipher letters (non-Hebrew glyphs) are figures too.
- A unit must have Hebrew text; a figure with no text of its own goes on the unit before or after it.

## Names (divine, angelic, magical)
- Every divine name, angel name and magical name (including letter-strings, permutations and abbreviations of the
  divine names) gets its word index (0-based WORD_RE index in `t`) listed in the unit's flags as `"nm": [..]`; the
  reader colours them.
- Glossary: angel names give the evident etymology when there is one ("Raziel — רָז 'secret' + אֵל 'God'"),
  otherwise "name of an angel; meaning unknown". Magical names: "magical name; no known meaning". Never invent a
  meaning; never give a gematria or a kabbalistic interpretation as fact.
- Translation: names stay untranslated (Raziel, Michael); magical names are transliterated in `l`/`i` as in `tr`.
- Voice (`v`): the four-letter name and the printer's ה׳ are read אֲדֹנָי; אלהים forms as written (Elohim);
  other combinations of the letters of the four-letter name, and divine-name abbreviations, are read הַשֵּׁם
  (one word for one token; maqaf-join if a token needs two). Angel and magical names: the editor's plausible
  vocalization (the print rarely points them); note when a reading is a guess.

## Language
- Hebrew of several periods plus Aramaic sections. `language` stays "Hebrew" for the whole work (library grouping).
  An Aramaic unit's note begins "Aramaic." the first time in a part; glossary entries for Aramaic words end
  "(Aramaic)". Romanize Aramaic in the same simplified Israeli style.
- Pronunciation convention: Modern Israeli Hebrew (as Avot), for Aramaic too.

## Vocalization, romanization, translation, notes
- `v`: full editor's vocalization, exactly one whitespace token per WORD_RE token of `t` (use maqaf ־ to join two
  spoken words for one printed token). build.py derives `say` and `wordSay` from it.
- `tr`: simplified Israeli romanization, prefixes hyphenated (ve-, ha-, be-, mi-, she-), ch for ח/כ, kh for כ
  where soft, ' for ע/א where needed; capitalize names.
- `l`: structurally transparent but coherent English; [brackets] for words English needs; `i`: real English,
  lightly elevated register; omit `i` only when it would equal `l`. Never bowdlerize.
- `n`: what a tutor would point at: biblical and rabbinic sources quoted or echoed (with the Hebrew), rare words,
  Aramaic, the printer's errors and variants, angelology and astronomy needed to follow the text, and — always —
  **honesty about obscurity**: say plainly when a passage, name or word is not understood. Not every unit needs one.
- Rites and recipes (slaughter, blood, amulets, adjurations) are translated as written, with no endorsement and no
  softening; notes explain, they do not instruct.

## Glossary
- Work-level `glossary.py` → `raziel-glossary.json`; keys = printed unpointed tokens (lower-cased; Hebrew is
  unaffected). Format: "pointed lemma(s) — meaning (grammar); 'contextual sense'". A key already present keeps its
  entry; if it is too narrow for a new context, broaden it (add the new sense), never replace it.
- 100% coverage is a build gate.

## Numbers (2026-12-09)
A Hebrew letter-number (ע״ב, כ״ב, a folio or chapter number) stays as printed in `t`; the vocalized line `v` (which
drives `say`, `tr` and the voice) spells out the number word in Hebrew, joined by maqaf so the word count still
matches (ע״ב → שִׁבְעִים־וּשְׁתַּיִם), and the note gives the value. Never let the voice read the letters by name.
