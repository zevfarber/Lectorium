# Kebra Nagast (The Glory of Kings) — conventions (Run 3)

Distilled from the project's `geez-kebra-nagast-conventions.md` (2026-07-23) and the published pilot
`kebra-nagast-ch1.json` (Chapter 1), which is the model of shape and register.

## Source and the sole-source rule
- Text: Carl Bezold, *Kebra Nagast: Die Herrlichkeit der Könige* (Munich 1905) — public domain. The Geʿez was
  transcribed for Lectorium in December 2026 from the page images of the University of Bonn copy
  (public domain mark, digital object 7639171), all 173 pages: one reading of each page, then every place where
  an older typed copy differed was looked at again on the page, and the page decided. The readings, line by
  line as printed, are in `established/chNNN.txt`; `source/kebra-nagast-bezold1905.json` holds the same text by
  chapter (ch. 118 = the colophon), with plain misprints corrected (ch. 106, p. 154: አሕሳብ for አሕዛብ) and named in the note. The opening prayer on p. 1
  stands before the heading of chapter 1. Never retype the Geʿez; cut it from the source by script.
- Lexical aid: Dillmann, *Lexicon Linguae Aethiopicae* (1865). Budge's 1922 English may be consulted
  silently as a meaning check on a hard passage only — never for wording. Modern translations are never opened.

- **Licence (2026-12-22):** the digitization is offered for noncommercial use only, its notice must travel with every
  copy, and it "cannot be sold". So the Kebra Nagast is open in full to every reader (`FREE_WORKS` in the reader), and
  each part's `source` carries the notice. This ends only when the Geʿez is our own transcription of the 1905 pages.
  Only ch. 82 and the opening of ch. 1 have been compared with print.

- **Own transcription (from 2026-12-22):** `established/chNNN.txt` holds our reading of the 1905 pages, line by line (Univ.
  Bonn scan 7639171, public domain). Readers work blind from page images only; the typed file is compared by script
  afterwards and only sends us back to the page. Done: ch. 30 (8 slips found in the typed file, 4 of them ቤ typed as በ).
  Watch ኣ/አ (ኣ has the shorter left leg), ፮/፯, and faint ፀ.

## Data model
Words model with a MECHANICAL interlinear (`hooks.py`): the drafter writes sense-units `{t, l, i, n, p?}`;
the build makes each word's per-sign transliteration from Unicode names, the word `reading` (schwa rule:
6th-order ə kept word-initially and after a consonant, dropped word-finally and after a vowel), the
readable `say`, the unit's `tr`, and every word's morph from the glossary. Numerals are words: Ethiopic
digits get role `num`; ወ between numerals is "and".
- Unit = a sense-unit ending at ። ፤ or ፨ (the last unit of a part may end where the part ends). The chapter
  heading (e.g. ፪ ፡ በእንተ ፡ ዕበየ ፡ ነገሥት ።) is its own unit with `p: true`; the first unit of each paragraph has
  `p: true`. A unit longer than ~45 words is cut at a ፤.
- Glossary: inline per part, keyed by the word form exactly as written (proclitics included: ወዜና, ለደቂቀ),
  value `"<lemma in Geʿez> — <meaning> (<grammar>)"`; the morph shown in the popup is built from it, so the
  lemma before " — " must be the dictionary form. A form already glossed in a published part reuses that
  entry (broaden it if this use is new). Numbers: the entry gives the spoken Geʿez number words with our
  transliteration (decided 2026-07-23): ፫፻፲ወ፰ → "spoken ሠለስቱ ምእት ወዐሠርቱ ወሰመንቱ (śälästu məʾət wä-ʿäśärtu
  wä-sämäntu) 'three hundred and eighteen'".

## Orthography and transliteration
Bezold's fidäl exactly; the wordspace ፡ tokenizes. Transliteration: ś = ሠ-series, ʿ = ዐ-series, ə = 6th
order, 1st order ä, 4th order a; labiovelars kʷ, gʷ, qʷ, ḫʷ. The word-level romanization is approximate and
the source statement says so.

## Translation and notes
- `l` structurally transparent (construct chains as "glory-of kings", proclitics hyphenated: "and-account");
  `i` real English, dignified and plain — a royal-ecclesiastical chronicle, never faux-archaic.
- Notes: the construct state, the proclitics ወ- ለ- በ- ዘ- እም-, verb stems and their prefixes, scriptural
  allusions named plainly (Genesis 1:26, Psalm 74:2), the Zion/Ark (ታቦት) theology, Ethiopian names and
  places. Flag a recurring pattern on first occurrence, then nudge.
- Proper names in Geʿez form in `l`, conventional English in `i` (ሰሎሞን Solomon, ንግሥተ ሳባ the Queen of Sheba,
  ማክዳ Makeda, ምኒልክ Menelik, ጽዮን Zion).
- Uncertain words are said to be uncertain; cruxes resolved against Dillmann say so.

## Honesty
A 1905 critical edition; the Geʿez is read from its pages; word-level romanization is
mechanical; translations are fresh. The owner reads some Geʿez (2026-10-11) but no text waits for a human
check (his ruling, 2026-10-11).

## Pronunciation and audio
`langCode: null`. Pronunciation (Zev, 2026-11-01, by ear from audio-pilot/geez.html, Option A2): the traditional Ethiopian church reading — the Amharic voice am-ET-Wavenet-B reads the Ethiopic letters as printed, rate 0.7 (build_audio.py LANGUAGE_VOICES). The throat letters (ሀ ሐ ኀ, አ ዐ) and the pairs ሰ/ሠ, ጸ/ፀ sound alike. Audio is built by the shared audio job like every other text; runs do not build it themselves. Every part's source line states the convention.

## Decisions taken while setting up Run 3 (2026-10-12)
- Parts: chapters 2–117 and the colophon; short chapters grouped to ~300–600 words, a chapter over 650 words
  cut at the ። nearest an equal division (86 parts; see plan.md). Part titles are ours, from the action.
- The mechanical transliteration of ዘ before a numeral is now per sign (zä), where the pilot hard-coded "za";
  the reading of such a word is still "za-318".

## Numbers, spoken (2026-12-09)
The build now carries the glossary's spoken form into the text itself (hooks.speak_number): a numeral word's
`reading` / `say` / the unit's `tr` are the transliterated Geʿez number words, `spoken` the fidel words, `num` the
value; the unit gets a `say` (its text with every numeral spelled out in fidel), which is what the Amharic voice
reads (it read ፫፻ as Amharic numbers before). The glossary entry's "spoken …" wins (gender, case); without one,
hooks.geez_number gives the masculine citation forms. Published parts were back-filled by backfill_numbers.py.
