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
Tripura (Yuddha 1–12).

After wave 1 the run carries on through the whole Purāṇa by itself (planned 2026-12-09 at Zev's request; `wave` in
parts.json, 464 parts in all — every chapter of the edition):
- wave 2: the rest of the Rudra Saṃhitā, in book order (Sṛṣṭi, Satī, Pārvatī, Kumāra, Yuddha; 134 chapters)
- wave 3: Śatarudra Saṃhitā (42; Śiva's avatāras: Nandin, Bhairava, Śarabha, Hanumān, the Kirāta …)
- wave 4: Koṭirudra Saṃhitā (43; the twelve jyotirliṅgas, Śivarātri)
- wave 5: Umā Saṃhitā (51) · wave 6: Vidyeśvara Saṃhitā (25) · wave 7: Kailāsa Saṃhitā (23)
- wave 8: Vāyavīya Saṃhitā (Pūrva Khaṇḍa 35, Uttara Khaṇḍa 41)
- wave 9: the Māhātmya printed before the Purāṇa (7 chapters; its colophons say इति श्रीस्कान्दे महापुराणे …).
The story names of later groups are the saṃhitā or khaṇḍa (`group`); the first chapter of each group carries the `about`.
Saṃhitās printed without khaṇḍas (Vidyeśvara, Śatarudra, Koṭirudra, Umā, Kailāsa, the Māhātmya) have no `khanda`;
titles then read "Śatarudra Saṃhitā 20". Vidyeśvara 18–25 name a Sādhyasādhana Khaṇḍa in their colophons; it is not
used for numbering (the edition numbers the saṃhitā's chapters straight through).
Leaf ranges for waves 2–9 were estimated from the OCR's colophons (2026-12-09; anchored where the OCR shows a colophon,
interpolated elsewhere, with one or two leaves to spare). They are approximate: find the colophons. If a chapter runs
past its range, read on into the next leaves (they are fetched with the next parts); never block for that alone.

Scan pages arrive by themselves: `rolling-fetch.json` makes the runner fetch the leaves of the next 15 unpublished
parts, four times a day; `r3.py next` hands out a part only when all its leaves are here, and passes the work over
(`SKIP … wait for their scan pages`) if none is ready.

## Text (the establish step)
- Devanagari exactly as printed, letter for letter, including the print's own spellings and anusvāra-for-nasal
  (संचितं, विचिंत्य, मुर्खोसि). The press has two look-alike ligatures: क्त्वा has a small closed ring (the व) at its left, क्ता
  has none. So write इत्युक्त्वा where the ring is there and इत्युक्ता only where it is not (settled in part 020; until then इत्युक्ता was
  wrongly given here as the print's spelling of ityuktvā). Likewise क्त्र has three strokes to the left of the stem and क्र only two: so वक्त्र, not वक्र (settled in part 025). A misprint that hides the sense gets a note (n), not a silent fix.
- Dropped: daṇḍas and śloka numbers (the build sets daṇḍas; numbers go in `sec`), page furniture, footnotes.
- Blocks: speaker lines (`kind: speaker`, e.g. नारद उवाच), ślokas (`sec`, two or more half-lines), and the closing
  colophon (`kind: colophon`, last). The chapter's name (`name`) is a short English title; `colophonTitle` is the
  colophon's own title word.
- The end of a khaṇḍa (first met in part 024): the lines the print adds after the last chapter's colophon (श्रीः, समाप्तोयं …खण्डो …, the dedication) are not in the
  established text; the note to the colophon quotes and translates them.
- Rubrics between two chapters (decided 2026-12-26 at part 202, open to Zev): a line the printer sets between one chapter's
  colophon and the next chapter's first speaker or verse is not in the established text, like the openings of 052 and 064 and
  the closing lines of a khaṇḍa. A count after the colophon (इति द्विचत्वारिंशावताराः ॥ ४२ ॥, 202; 204) is quoted and translated in the
  note to that colophon; a heading before the first speaker (अथ नन्दीश्वरावतारमाह, 203; 205; 210) in the note to v. 1 of the chapter
  it heads. This covers such rubrics only. Text of the chapter itself that has no form in the pin check (the prose mantra of
  187, the opening verse of 198) is never left out this way: those parts are blocked until Zev decides.
- Counting figures inside a verse (Zev, 2026-12-27): where the printer numbers the items of a list within a śloka, the figures are
  left out of the text like the verse numbers, the pieces they part are joined as sandhi asks, and the note to the verse mentions
  them. So 215, v. 26, printed कपाली १ पिंगलो २ भीमो ३ विरूपाक्षो ४ विलोहितः ॥ ५ ॥ शास्ताऽ ६ जपाद ७ हिर्बुध्न्य ८ श्शंभु ९ श्चण्डो १० भवस्तथा ११.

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
