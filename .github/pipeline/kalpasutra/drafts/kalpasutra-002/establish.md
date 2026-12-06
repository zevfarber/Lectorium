# Establish — kalpasutra-002 (Jacobi 1879, printed pp. 34–35 = PDF pp. 50–51)

The part opens with the section after jinacaritra §4 (the previous part's last) and runs to the end of the
last section whose closing number "(n.)" stands on printed p. 35. If a section that starts on p. 35 runs on, take it
to its end on the next page. If no section ends on p. 35, stop at the end of the first section that ends after it.

## Inputs
- Page images: render each page you need, e.g.
  `python3 ../run3/page.py source/jacobi1879-wellcome.pdf <pdf page> --zoom 3 --clip 0,0,1,0.55` (top half) and `--clip 0,0.45,1,1` (bottom
  half); read at full size. The image is the authority for every letter.
- Working draft: source/raw/*_djvu.txt (OCR of two other scans of the same edition; search for the previous part's
  closing words). It drops and garbles Jacobi's accents (â, ṃ, ṇ, ṭ, ḍ, dotted ọ); never adopt a reading from it
  without the image.
- The pilot's established text, source/jinacaritra-jacobi1879.json, is the model of form.

## What to write
source/established/kalpasutra-002.json:
{"name": "<a short English name for the part, e.g. 'The interpretation of the dreams'>",
  "pages": "34–35",
  "blocks": [{"div": "jinacaritra|sthaviravali|samacari", "sec": "<section number>", "p": true, "t": "<text>"},
             {"div": "…", "sec": "<same number>", "v": true, "t": "<verse, one printed line per line, \n between>"}, …]}
One block per section (p: true), plus a separate block (v: true, p absent) for each verse passage inside a section.
A new division (Jacobi's headings: Sthavirāvalī, Sāmācārī) starts again at § 1.

## How to read (Jacobi's Roman letters into IAST — as in the pilot, conventions.md "Text")
- â ê î ô û → ā e ī o ū; his dotted ọ (o from contraction) → o; ṃ ṇ ṭ ḍ as printed; ’ for his elision mark.
- Keep his hyphens between compound members, his brackets ( ) and [ ], his punctuation (, ; : . | ||), capitals as printed.
- Drop: footnote numbers (small raised figures), the section numbers "(n.)" (they go into "sec"), page headers, the
  footnotes at the foot of the page, line-end hyphens that only split a word across lines (join the word; keep a
  hyphen that stands between compound members).
- Keep: italic *jāva* / *jāv’* as the plain word (Jacobi's italics mark the abbreviation "… and so on, up to …" — the
  drafter's note says so); the figure 2 after a word (the manuscripts' sign that the word is said twice) as a
  separate token "2".
- A letter you cannot make out after enlarging: write your best reading and list it in drafts/kalpasutra-002/establish-log.md
  as unsure. Never fill a gap from memory or from a translation.

## Then
`python3 ../run3/r3.py pin kalpasutra kalpasutra-002` — it checks letters, brackets, section order and that every word
converts to Devanagari. Log each decision in drafts/kalpasutra-002/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
