# Establish — ramayana-090: Ayodhyākāṇḍa, sarga 13 ()

The part is the whole of sarga 13 of the Ayodhyākāṇḍa: from the first words after the colophon that closes sarga
12 (इत्यार्षे श्रीमद्रामायणे वाल्मीकीये आदिकाव्ये अयोध्याकाण्डे … सर्गः ॥) to this sarga's own colophon. It lies on
pages 115–118 of the scan ksu.q2913.srimadvalmikiram0000trkr (source/pages/ksu.q2913.srimadvalmikiram0000trkr/n0115.jpg … n0118.jpg; the range is approximate
and has a page to spare at each end — find the colophons). Pages arrive by themselves a few parts ahead (rolling-fetch.json);
if the sarga runs past the range, read on into the next page if it is here, otherwise release the claim and stop
(the next firing will have it). Never block a part only for that.

## Inputs
- The page images. The edition prints the ślokas in large type, each half-verse on its own line, with the verse number
  at the end; under them, in small type, the editor's notes (ṭippaṇa) and variant readings (पा०), keyed by superscript
  numbers. Only the large-type text is the text. Read at full size; crop with a few lines of Python if needed.
- Working draft: source/raw/ksu.q2913.srimadvalmikiram0000trkr_searchtext.txt.gz with its page index (OCR, a finding aid only; never adopt a
  reading from it without the image).
- The model of form: source/established/ramayana-002.json.

## What to write
source/established/ramayana-090.json:
{"name": "<a short English name for the sarga, e.g. 'The first śloka'>",
  "colophonTitle": "<the sarga's number word as the colophon gives it, e.g. 'द्वितीयः'>",
  "pages": "<the pages the sarga is on, e.g. '62–65'>",
  "blocks": [{"kind": "speaker", "t": "…उवाच"} (rare in this text),
             {"sec": "1", "t": "<first half-verse>\n<second half-verse>"}, …,
             {"kind": "colophon", "t": "इत्यार्षे श्रीमद्रामायणे वाल्मीकीये आदिकाव्ये … सर्गः"}]}

## How to read
- Copy the Devanagari exactly as printed: spelling, word division, sandhi. No normalising to another edition.
- One block per śloka, numbered as the edition numbers it ("sec"); its half-verses on separate lines (a longer metre,
  e.g. the closing triṣṭubhs, has four pāda-lines). No daṇḍas, no verse numbers in t (the build adds the daṇḍas).
- Verses the edition prints as interpolated (प्रक्षिप्त, in brackets or set apart) are not part of the numbered text:
  leave them out and name them in the establish log; the drafter mentions them in a note.
- The footnotes are not text. Where a footnote gives a variant (पा०), keep the printed main-text reading; a variant
  that matters for the sense can go into the drafter's note (the establish log lists it).
- The closing colophon is the last block (kind "colophon"), without its number.
- An akṣara you cannot make out: best reading, listed as unsure in drafts/ramayana-090/establish-log.md. Never fill a gap
  from memory or another edition.

## Then
`python3 ../run3/r3.py pin ramayana ramayana-090` — it checks the characters, the blocks and the numbering. Log each
decision in drafts/ramayana-090/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
