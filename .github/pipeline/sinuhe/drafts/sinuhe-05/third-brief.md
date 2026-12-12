# Third reader brief — sinuhe-05 (decide every difference between readers A and B)

Work folder: /home/user/Lectorium/.github/pipeline/sinuhe (run commands from there). Read drafts/sinuhe-05/establish.md and
drafts/sinuhe-05/reader-brief.md (the conventions for signs, "q", "approx", "unsure", "verse", "restored", "plate") and the docstring
at the top of hooks.py. Calibration: source/established/sinuhe-03.json and sinuhe-04.json show how recurring Maspero type forms
were coded (e.g. the vertical knotted stroke = Z1, not Y2; the forearm of rdi/di = D37; the Z-shaped place classifier = N25;
the "spiked stick" and similar forms — look up how sinuhe-04 coded them before inventing a new code). The model of a decision
record is drafts/sinuhe-04/third-pp1213.json. Do NOT open any modern edition or translation.

Inputs: drafts/sinuhe-05/reader-A-<h>.json, reader-B-<h>.json, and drafts/sinuhe-05/diff-<h>.txt (python3 hooks.py diff A B).
Scan: source/raw/maspero1908.pdf, PDF page = printed page + 68. Render tight crops with
python3 ../run3/page.py source/raw/maspero1908.pdf <pdfpage> --zoom 6 --clip x0,y0,x1,y1 --out <file.png> (images in your scratch dir).

Job:
1. For EVERY place in the diff, look at a tight crop of exactly those words and decide: A, B, or your own reading (signs, word
   division, q). Where A and B AGREE but you see an error while you are looking, fix it too and count it as "agreed_fixed".
   Where both readers left a stretch weak, re-read the whole stretch row by row.
2. Footnotes: decide "restored" and "plate" from Maspero's footnotes on each page (a sign Maspero supplies = restored; a word
   taken from PR or another manuscript = that plate). List every footnote in "skipped" as {"page","line","footnote","note"}.
3. Word division as the grammar does (suffix pronoun stays in its word; determinatives close a word). You may use Maspero's
   Glossaire (PDF pages 111–252, alphabetical by his transliteration; entries cite "p. N l. M") ONLY to settle word division
   and which of two seen signs it is — never to add a sign you do not see in the type.
4. Write TWO files:
   - drafts/sinuhe-05/merged-<h>.json: {"words": [...]} the full established word list for your stretch in reading order, every
     word in the hooks.py layout (page, plate, line, signs, q, approx, unsure, verse, restored) WITHOUT budge/gloss.
   - drafts/sinuhe-05/third-<name>.json: {"decisions": [{"place","chosen":"A|B|own","why"}], "tally": {"A":n,"B":n,"own":n,
     "agreed_fixed":n}, "skipped": [...], "end": {...} (half 2 only), "notes": "..."}
   Write JSON with a python script (ensure_ascii=False, indent=1) and check it loads; check every code with hooks.glyph(code)
   (a code with no Unicode glyph is not allowed: use the nearest one and list it in approx).
Report back only: word count, tally, number of words with unsure/approx, any place still unreadable.
