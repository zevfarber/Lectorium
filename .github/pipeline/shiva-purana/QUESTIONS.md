# Open questions for Zev

- Edition: the scan is the 1955 reprint of the Venkateśvara Press 1906 setting. Same text, no new editorial matter, so it
  is treated as the 1906 edition. Flagged to Zev 2026-12-06.
- Later waves: planned 2026-12-09 (Zev asked that the run go on to the rest of the Purāṇa after wave 1). Order chosen
  meanwhile, by story interest: rest of the Rudra Saṃhitā, Śatarudra, Koṭirudra, Umā, Vidyeśvara, Kailāsa, Vāyavīya,
  then the Māhātmya. Zev can reorder at any time (it is only the order of parts.json).
- Repository size: the full Purāṇa's leaves come to about 1 GB of page images (0.86 MB a leaf). They are fetched a few
  parts ahead rather than all at once, so the repository grows with the work.
- 2026-12-09: the pilot (001) reads सर्वेंप्यस्मदीया (v. with the gaṇas) with an anusvāra; 002–009 read the same glyph as
  सर्वे (the blob is joined to the e-hook, unlike the free anusvāra dot). Decided meanwhile: सर्वे. 001 to be corrected
  at its next touch.
- 2026-12-09: in 002 the print numbers the two halves of one anuṣṭubh separately (vv. 40, 41); 009 v. 24 is a lone
  half-verse. Kept the edition's numbers; each such block holds its two pādas on two lines (the pin needs two lines).
- 2026-12-09 · shiva-purana-013 · BLOCKED: the archive.org scan skips pothi page 108 verso: Satī Khaṇḍa 32 vv. 16b–38 are in no image and not in the OCR · Decided meanwhile: the part is skipped by later firings; the owner (or a session with him) resolves it and sets its status back to todo.
- 2026-12-09: shiva-purana-013 (Satī 32, Vīrabhadra's birth and Śiva's instructions) is BLOCKED. The archive.org scan
  skips pothi page 108 verso: n0261 (p. 108 recto) ends in v. 16, n0262 (p. 109) begins in v. 39. The OCR has the same
  gap, so fetching more leaves will not fill it. Zev's rule is no gappy texts, so the part is not published with a
  hole. Options: another scan of the same Veṅkaṭeśvara setting (any printing), or Zev's word to publish with the gap
  marked. Read so far (vv. 1–16a, 39–58, colophon) is not yet written to a file; leaves 261–263.
  RESOLVED 2026-12-10 (Zev: "Let's find that missing page"): the Nag Publishers, Delhi, 1986 photo-reprint of the same
  setting (archive.org rvPj_shri-shiva-maha-puranam-…-nag-sh, leaves n103–n104, fetched to source/alt-nag/) has the page.
  The exact gap is v. 19 (from वाक्यं) to v. 39a; n0261 in fact reaches v. 19's first word. Cross-check of the overlap:
  same setting, identical line breaks. 013 unblocked and established; gapSource in parts.json records it.
