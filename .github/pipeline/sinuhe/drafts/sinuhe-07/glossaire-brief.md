# Glossaire brief — sinuhe-07 (fill "budge" and "gloss" from Maspero's Glossaire)

Work folder: /home/user/Lectorium/.github/pipeline/sinuhe. Read drafts/sinuhe-07/establish.md (step 3) and the hooks.py docstring.
Model of the result: source/established/sinuhe-06.json (its "budge" = Maspero's transliteration as he prints it, variants
separated by ", "; "gloss" = his French meaning, short, for this word's use). Do NOT open any modern edition or translation.

Input: drafts/sinuhe-07/merged-<page>.json (established words, no budge/gloss yet).
The Glossaire: source/raw/maspero1908.pdf, PDF pages 111–252 (printed pp. 43–184), alphabetical in Maspero's transliteration
order (â/a, i, ou, b, p, f, m, n, r, h, kh, s, sh, q, k, g, t, d, z ...). Entries cite "p. N l. M [= PB l. X]". The PDF text layer
is bad OCR: use it only to locate candidate pages (search for "p. 24" and "p. 25" and for the transliteration), then READ THE
PAGE IMAGE (python3 ../run3/page.py source/raw/maspero1908.pdf <pdfpage> --zoom 3 --out <file.png>, crop with --clip) to copy
the transliteration and French exactly.

For every word: find the entry that cites this word's page and line; fill "budge" and "gloss". Check that the phonetic signs
of the word can spell his transliteration; where they cannot, do NOT change signs — add to the word's "unsure" a short note
("Glossaire X does not fit the signs: …") and list it in your report. Use "" where no entry cites the place (names are under
their own letters). Grammatical particles and suffix forms: he lists them too (e.g. "ne", "nou", "me") — fill them.

Write the result back by python script into drafts/sinuhe-07/merged-<page>.json (same words, same order, only budge/gloss added,
plus any "unsure" note), ensure_ascii=False, indent=1. Also write drafts/sinuhe-07/glossaire-<page>.json:
{"misses": ["p.N l.M signs — what you looked for"], "misfits": [...], "pages_used": [...]}.
Report back only: words filled, misses, misfits.
