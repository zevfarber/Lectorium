# Establish — dhammapada-026: vagga 26 (Brāhmaṇavagga), verses 383–403 (Fausbøll 1855)

The part is verses 383–403 (the vagga runs on into the next part: no closing line here).
It starts with the vagga heading on PDF page 88 or just after it
(the page where the previous part ended). Each printed page has
the Pali verses at the top and Fausbøll's Latin translation below a rule: read only the Pali.

## Inputs
- Page images: `python3 ../run3/page.py source/fausboll1855.pdf <pdf page> --zoom 4 --clip 20,30,334,300` (the top of the page, where
  the Pali stands; widen the clip downward if the verses run lower — the page is 344 × 573 points, see --info).
  The image is the authority for every letter.
- Working drafts, never adopted without the image: source/raw/fausboll1855_djvu.txt (OCR of this scan; it garbles
  the accents, ṃ and the dotted letters) and source/fausboll1900.pdf (Fausbøll's 1900 edition, PDF page = printed page + 19;
  a clean print, useful to confirm a letter the 1855 scan blurs — but its text was altered to fit the metre, so where the
  two editions differ in a word, the 1855 reading stands; list such places in the establish log).
- The model of form: source/established/dhammapada-001.json.

## What to write
source/established/dhammapada-026.json:
{"heading": "<Fausbøll's vagga heading as printed, in IAST, e.g. '2. Appamādavaggo.'>",
  "pages": "<printed pages, e.g. '4–6'>", "pdf_pages": "<PDF pages, e.g. '24–26'>",
  "blocks": [{"sec": "<verse number>", "v": true, "t": "<the verse, one printed line per line, \n between>"}, …,
             {"kind": "colophon", "p": true, "t": "<the closing line, e.g. 'Appamādavaggo dutiyo.'>"}]}

## How to read (Fausbøll's letters into IAST — conventions.md "Text")
- á í ú → ā ī ū; â î û (long vowel from contraction: nâdhigacchanti, tesûpasammati) → ā ī ū; ṁ → ṃ.
- His n with a tilde stands for both nasals: before k, kh, g, gh write ṅ (manopubbaṅgamā), elsewhere ñ (puñño, sārañ ca).
- His underlined h (h̲, the letter h standing alone, not part of kh, gh, th…) is plain h.
- Dots under t, d, n, l as printed (ṭ ḍ ṇ ḷ); double letters as printed (vuṭṭhi).
- Keep his punctuation (, ; : .), his hyphens (na-ppasahati), his apostrophe for an elided vowel (sammant’ idha), his
  spacing between words (even where later editions join or split words), capitals as printed. His „ “ quotation
  marks are written “ ”.
- Drop: verse numbers (they go into "sec"), page numbers, footnote marks, the Latin, line-end hyphens that only split
  a word across lines.
- A letter you cannot make out after enlarging: write your best reading and list it in drafts/dhammapada-026/establish-log.md
  as unsure. Never fill a gap from memory, from another edition's wording, or from a translation.

## Then
`python3 ../run3/r3.py pin dhammapada dhammapada-026` — it checks letters, quotes, verse order and that every word converts
to Devanagari. Log each decision in drafts/dhammapada-026/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
