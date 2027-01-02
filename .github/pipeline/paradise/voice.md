# Voice for Syriac

**In use since 2027-01-02: `de-DE-Wavenet-B`, rate 0.85, every word given as exact sounds** (`.github/scripts/syriac_g2p.py`, `build_pinned.py`).
Google has no Syriac voice. The rule for languages nobody here speaks: the higher score in the phoneme check wins.

Check of 2027-01-02: 25 units of paradise-153, two listeners averaged, share of the sounds heard as meant (`.github/listen/syriac_trial.py`; run the
"Voice trial" button with `syriac`). About 64,000 WaveNet and 2,500 Chirp characters, inside the free allowance, not in the monthly count.

| voice | score |
|---|---|
| German, exact sounds, with θ and ð | **76.1** |
| German, s and d for ṯ and ḏ | 74.7 |
| American English (en-US-Wavenet-D), exact sounds | 73 |
| Spanish (es-ES-Wavenet-E), exact sounds | 69.2 |
| Arabic Chirp (Achernar), Arabic letters with گ پ | 67.4 |
| Arabic WaveNet B / A, Arabic letters | 67.0 / 62.9 |
| Arabic Chirp, plain Arabic letters | 66.0 |

The Arabic voices have ḥ, q, ʾ, ṯ and ḏ, but say ē and ō as ī and ū throughout, and that costs more.
Known weak spots of the chosen voice: r softened or dropped at the end of a syllable (as in Old Norse); ṯ often heard as f; no ʿ, ʾ, ṭ, ṣ, q.

Ideal sounds (classical East Syriac): ḇ w, ḡ ɣ, ḏ ð, ḥ and ḵ x, ṭ tˤ, y j, ʿ ʕ, ʾ ʔ, ṣ sˤ, š ʃ, ṯ θ; doubled consonants restored by rule (ṣalī = ṣallī); stress on the last
syllable but one.
