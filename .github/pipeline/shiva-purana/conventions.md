# The Śiva Purāṇa — conventions (Run 4, set up 2026-12-06)

Distilled from the pilot (`shiva-purana-001.json`, Rudra Saṃhitā, Kumāra Khaṇḍa 13, the birth of Gaṇeśa). The pilot
is the model of shape, note density and register. Sanskrit, word-by-word layout like the Gītā.

## Edition of record
*Śivamahāpurāṇa*, Śrī Veṅkaṭeśvara Press (Khemrāj Śrīkṛṣṇadās), Bombay, pothi format; text as set in 1906. The scan is
the press's 1955 reprint of that setting (Satya Vrat Shastri collection, archive.org
`XaaT_shri-shiva-maha-puran-visweswar-samhita-1955-shri-venkateswar-press-mumbai`): same text, no new editorial matter.
Leaves are archive.org page numbers (`source/pages/nNNNN.jpg`, 0-based `n`). The OCR in `source/raw/` is a finding aid only.
Lexical aids (public domain only): Monier-Williams (1899), Apte (1890), Whitney's Grammar. No translation is opened.

## Order: stories first
The Purāṇa is not read front to back. Parts go by story (`group` in parts.json), one chapter (adhyāya) per part. Wave 1
is seven famous Rudra Saṃhitā stories: Gaṇeśa (Kumāra 13–18), Satī and Dakṣa's sacrifice (Satī 26–43), the pillar of
light (Sṛṣṭi 7–9), Kāma burned (Pārvatī 17–20), Pārvatī's penance (Pārvatī 21–28), Kārttikeya and Tāraka (Kumāra 1–12),
Tripura (Yuddha 1–12). Later waves expand outward (the rest of the Rudra Saṃhitā, then other saṃhitās) — not yet planned.

## Text (the establish step)
- Devanagari exactly as printed, letter for letter, including the print's own spellings and anusvāra-for-nasal
  (संचितं, विचिंत्य, मुर्खोसि, इत्युक्ता for ityuktvā). A misprint that hides the sense gets a note (n), not a silent fix.
- Dropped: daṇḍas and śloka numbers (the build sets daṇḍas; numbers go in `sec`), page furniture, footnotes.
- Blocks: speaker lines (`kind: speaker`, e.g. नारद उवाच), ślokas (`sec`, two or more half-lines), and the closing
  colophon (`kind: colophon`, last). The chapter's name (`name`) is a short English title; `colophonTitle` is the
  colophon's own title word.

## Draft
- l / i / n as in every Lectorium text; speaker units get l only ("Nārada said."). The first chapter of each story
  group carries an `about` of two or three sentences.
- Glosses: one entry per printed token; a sandhi group is split into its words in `reading` (IAST), each with lemma and
  terse gloss. Names are glossed, not translated.
- Notes flag the frame (Sūta → Nārada → Brahmā tellings), myth variants the text itself names, and print oddities.
- Never bowdlerize (the beheading, Dakṣa's goat head, Kāma's burning stay as they are).

## Audio
Not yet: the Sanskrit voice (Kannada voice reading Kannada letters, chosen for the Gītā) will be applied when audio
reaches the work.
