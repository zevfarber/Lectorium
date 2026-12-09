# The Rāmāyaṇa of Vālmīki — conventions (Run 3, set up 2026-12-09)

Distilled from the pilot (`ramayana-002.json`, Bālakāṇḍa 2, the first śloka). The pilot is the model of shape, note
density and register. Sanskrit, word-by-word layout like the Gītā and the Śiva Purāṇa (the hooks are the Śiva
Purāṇa's, adapted).

## Edition of record
*Srimad Valmiki Ramayana according to the Southern Readings, with Foot Notes*, ed. T. R. Krishnacharya (Madhva Vilasa
Book Depot, Kumbakonam), printed at the Nirṇaya-Sāgara Press, Bombay, 1905 — "the Kumbakonam edition", the southern
recension (vulgate), public domain. Not the Baroda critical edition. Two volumes:
- vol. I (Bāla, Ayodhyā, Araṇya, Kiṣkindhā): archive.org `ksu.q2913.srimadvalmikiram0000trkr` (clean copy).
  The other copy, `ksu.q2923…`, has torn margins on its first pages (Bāla 1–2) and is not used; its OCR stays in
  source/raw as a cross-check.
- vol. II (Sundara, Yuddha, Uttara): archive.org `ksu.q2920.srimadvalmikiram0000trkr` (catalogued as "Volume-01",
  but it is vol. II). Second copies of vol. II: `ksu.q2918…`, `ksu.q2921…` (OCR in source/raw). If a q2920 page is
  torn or blurred, fetch the same page of q2918 (add it to run3/fetch-requests.json in an attended session, or name it
  in QUESTIONS.md) — never fill letters from memory or from another edition.
Sarga counts: Bāla 77, Ayodhyā 119, Araṇya 75, Kiṣkindhā 67, Sundara 68, Yuddha 131, Uttara 111 = 648 parts.
Lexical aids (public domain only): Monier-Williams (1899), Apte (1890), Whitney's Grammar; the edition's own footnotes.
No translation is opened.

## Order
Book order, one sarga per part (`ramayana-NNN` = seq). The pilot is part 002; the run starts at 001 (Bāla 1, Nārada's
summary of the whole story). The first sarga of each kāṇḍa carries an `about` (part 002 has the poem's; 001, published
later, gets one for the Bālakāṇḍa as a book).

## Pages
Page = archive.org page n (`source/pages/<item>/nNNNN.jpg`). The OCR page index is one higher than n (index leaf 18 =
page n0017). Page ranges in parts.json were estimated from the OCR's colophons (anchored where a colophon is legible,
interpolated elsewhere) and are approximate. Pages arrive by themselves: rolling-fetch.json makes the runner fetch the
pages of the next 15 unpublished parts four times a day; vol. II parts carry their own `item`.

## Text (establish)
- Devanagari exactly as printed: its spellings (वाल्मीकेन, सहसौमित्रे), word division, sandhi. Superscript footnote
  numbers in the verse lines are dropped. A misprint that hides the sense: kept, with a note (n).
- One block per śloka (`sec`, the edition's number); half-verses on separate lines; a six-pāda śloka on three lines; a
  closing verse in a longer metre (vaṃśastha, puṣpitāgrā, triṣṭubh) as printed, usually two long lines.
- Verses the edition marks as interpolated (प्रक्षिप्त) are left out and named in the establish log and a note.
- The closing colophon (इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये …काण्डे … सर्गः) is the last block, without its number.
- The editor's footnotes (glosses, पा० variants) are not text; a variant that matters goes into the note, as in the
  pilot (śloka 40: śokaḥ for ślokaḥ; śloka 15: the blessing-reading of mā niṣāda).

## Draft
- l / i / n as in every Lectorium text; one line of l and i per line of t.
- Register: epic, plain and dignified; idiomatic English may be lightly old-fashioned, never archaic pastiche.
- Names: Rāma, Sītā (Vaidehī, Jānakī, Maithilī glossed), Lakṣmaṇa (Saumitri), Rāvaṇa (Daśaśiras, Daśagrīva), Hanumān;
  epithets kept in l, resolved in i where the reader needs it.
- House renderings: muni-puṃgava 'bull of sages' (l) / 'best of sages' (i); dharma-ātman 'dharma-souled' (l) /
  'righteous' (i); śloka stays 'śloka'; krauñca stays 'krauñca'; tīrtha 'bathing place / ford'.
- Notes name recurring patterns (locative and genitive absolutes, iti, periphrastic perfect, mā + aorist, yāvat … tāvat)
  in full the first few times, then just a nudge.
- Never bowdlerize.

## Audio
Not yet: the Sanskrit voice (as for the Gītā) will be applied when audio reaches the work.
