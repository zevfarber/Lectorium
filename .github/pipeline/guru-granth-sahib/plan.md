# Guru Granth Sahib — queue entry and plan (QUEUED, not started)

Added 2026-12-09 at Zev's request (thread "Queue the Guru Granth Sahib"). **Planning only.** Nothing is drafted,
fetched or voiced yet, and this folder is on no queue file. A work goes on a queue file only after its pilot is
approved (see `../README.md`, "What comes next").

## Place in line

After the Mahābhārata, which takes the Nights run's slot when the Nights finishes. Zev noted that the Granth is far
shorter than the Mahābhārata, so this is a finite run about the size of the Rāmāyaṇa, not an "endless" one. If a run
frees up sooner, it can move up: that is Zev's call.

## Size and parts

- 1,430 angs (pages) in the standard pagination, about 5,900 shabads (hymns), in 31 rāgas plus the opening and
  closing sections (Japji, Sodar, Sohila; the sloks and Mundāvaṇī at the end).
- A part = every shabad that **begins** on a span of angs (the Kalpasūtra rule), normally three angs, so a shabad is
  never split. That gives roughly 480 parts. Long compositions with their own internal numbering (Japji's 38 pauṛīs,
  the vārs, Sukhmanī's 24 aṣṭapadīs) may be split at their own divisions instead.
- Reference system: ang number + the edition's own shabad numbering. Ang numbers are shown in the reader the way
  Klaeber's line numbers are for Beowulf.

## Pilot: Japji Sahib (angs 1–8)

Mūl Mantar, the opening slok, 38 pauṛīs and the closing slok, in about three parts (Mūl Mantar + pauṛīs 1–12,
13–27, 28–38 + slok). Part 1 is the pilot that Zev approves before anything goes on a queue.

## Edition (to settle in the pilot)

- Rule: a printed edition from before 1930, recorded exactly in the source line. Many 19th-century Gurmukhi
  printings exist (Lahore from 1864, Gujranwala 1882, Amritsar 1892); the 1,430-ang layout is said to be standard
  "since the early 20th century" (Wikipedia, uncited).
- Step 1 of the pilot: find a scan of a pre-1930 printing whose pages match the 1,430-ang layout. If none can be
  found, take the text from the best pre-1930 printing and give the standard ang number alongside, as a citation
  system (as Bekker numbers are for Aristotle); flag this to Zev before drafting.
- The text must be letter-exact, vowel signs included: the spelling carries the grammar. Every line is checked
  against a second witness (another printing, or a standard digital text used only as a collation check, never as
  the source). Sikh authorities act against "distortion" of gurbani online, so accuracy here is the main care.
- Archive.org is blocked from the planning container; the runner can reach it (as for the Rāmāyaṇa).

## Language and glossary

- Script: Gurmukhi. Language: the "sant bhāṣā" of the Granth — Old Punjabi and Lahndi, Braj, Old Hindi, with
  Sanskrit-derived and Persian/Arabic words (Bhagat Kabīr, Nāmdev, Farīd and others each bring their own). The
  glossary names the source language of a word where it matters. Library shelf: "Punjabi" (or "Old Punjabi"; to
  settle with the pilot).
- Romanization column (`tr`): ISO 15919 for Gurmukhi, written exactly as spelled, final vowel signs included
  (ਨਾਮੁ = nāmu), because those endings are what show case and number. A note explains them on first sight.

## Pronunciation convention (one, stated in every source line)

The standard modern recitation (santhiā) of the Granth: the short final -u (auṅkaṛ) and -i (sihārī) that mark
grammar are **written but not pronounced** (ਨਾਮੁ is said nām, ਹਰਿ is said har), except where the tradition sounds
them (for example after a vowel or in certain verb and pronoun forms); nasalization as written. Digits in headings
are read as the tradition reads them (ਮਹਲਾ ੧ = "mahalā pahilā", the First Master), which fits the spoken-numbers
rule. The pilot writes the exceptions list into `conventions.md`. This is one chosen convention among several
schools (as with every language); no relitigating.

## Rāgas and headings

Each shabad's heading (rāga, author by mahalā, ghar, and any rahāu line) is kept in the text. Each part records its
rāga in a `raga` field so the library can browse by rāga, and the rahāu ("pause") line is marked in a note, since it
states the shabad's theme.

## Voice

Chosen by the phoneme check (`phone_score.py`), higher score wins outright; Zev is not asked about sound. Candidates:
Google pa-IN voices (Chirp3-HD if offered, else Wavenet), Gemini TTS, and a pinned say-layer voice if neither handles
the silent endings. The ideal IPA follows the convention above (silent endings dropped).

## Protocol second look (same kind of check as for a Torah scroll)

Sikh practice treats a printed copy (saroop) of the Granth with special protocol, and the Akal Takht has objected to
PDFs and facsimiles of a saroop put online (2020, 2022). Plain text of gurbani is widely published in apps and on
sites (SikhiToTheMax, searchable gurbani sites), so the reader's text is fine. Defaults for this work:

- **No page images in the reader, and no downloadable PDF or facsimile.** The `fig` image feature is not used.
- **Scans stay out of the public repository**: the runner fetches pages to read them and keeps them in a cache or a
  private store, committing only the established text. (Other works commit their scans in `source/`; this one does
  not.) Confirm the storage route when the pilot is set up.
- Source line wording: "Sri Guru Granth Sahib" in full, the edition named as a printing of the text, with ang
  numbers; no "copy" or "volume" language for the book itself.
- Notes explain, they don't rank or debate theology; the tone is the same as every other text.

## Translation

Fresh from the Gurmukhi under the two-layer method. Existing English translations (Sant Singh Khalsa, Manmohan
Singh, Talib, Trumpp 1877) are not loaded for wording. Trumpp (1877, public domain) may be used silently as a
meaning check on hard lines, never for wording. Famous lines (Mūl Mantar, Japji's opening) get predetermined house
renderings and an overlap check before delivery.
