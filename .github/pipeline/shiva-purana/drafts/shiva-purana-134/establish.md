# Establish — shiva-purana-134: Rudra Saṃhitā, Pārvatī Khaṇḍa, chapter 41 ()

The part is the whole of chapter 41 of the Pārvatī Khaṇḍa: from the first words after the colophon that closes chapter
40 (…40…ऽध्यायः ॥) to this chapter's own colophon (इति श्रीशिवमहापुराणे … ऽध्यायः ॥ 41 ॥).
It lies on pothi leaves 388–395 (source/pages/n0388.jpg … n0395.jpg; the range is approximate and has a
leaf to spare at each end — find the colophons). If a leaf you need is missing, stop and block the part
(run3/RUNBOOK.md): leaves are fetched by the runner, not in a firing.

## Inputs
- The leaf images. Each is a pothi page printed in two halves (columns of long lines); read it at full size, cropping
  into halves with a few lines of Python (PIL or PyMuPDF) if needed. The image is the authority for every akṣara.
- Working draft: source/raw/venkatesvara_djvu.txt (OCR of the whole scan, run together; search for the previous
  chapter's colophon). It confuses many conjuncts and drops lines; never adopt a reading from it without the image.
- The model of form: source/established/shiva-purana-001.json.

## What to write
source/established/shiva-purana-134.json:
{"name": "<a short English name for the chapter, e.g. 'The birth of Gaṇeśa'>",
  "colophonTitle": "<the chapter title as the colophon gives it, e.g. 'गणेशोत्पत्तिवर्णनं'>",
  "leaves": "<the leaves the chapter is on, e.g. '461–463'>",
  "blocks": [{"kind": "speaker", "t": "सूत उवाच"},
             {"sec": "1", "t": "<first half-verse>\n<second half-verse>"}, …,
             {"kind": "colophon", "t": "इति श्रीशिवमहापुराणे … ऽध्यायः"}]}

## How to read
- Copy the Devanagari exactly as printed: its spelling (anusvāra for a nasal before a consonant, संपन्न; doubled
  consonants after r as printed), its word division and its sandhi. Do not normalise to another edition's spelling.
- One block per śloka, numbered as the edition numbers it ("sec"); the two half-verses (pādas a–b, c–d) on two lines,
  a six-pāda verse on three. No daṇḍas, no verse numbers in t (the build adds the daṇḍas).
- A speaker line (ब्रह्मोवाच, सूत उवाच, नारद उवाच, शिव उवाच, देवा ऊचुः …) is its own block (kind "speaker"),
  wherever it stands in the print, even between the halves of a numbered verse (then it comes before that verse's block).
- The closing colophon is the last block (kind "colophon"), without its chapter number.
- An akṣara you cannot make out after enlarging: write your best reading and list it in drafts/shiva-purana-134/establish-log.md
  as unsure. A misprint that makes no sense is kept as printed and named in the log (the drafter's note will say what it
  must mean). Never fill a gap from memory or another edition.

## Then
`python3 ../run3/r3.py pin shiva-purana shiva-purana-134` — it checks the characters, the blocks and the numbering. Log each
decision in drafts/shiva-purana-134/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
