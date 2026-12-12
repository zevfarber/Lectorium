# Third reader brief — sinuhe-06 (decide every difference between readers A and B)

Work folder: /home/user/Lectorium/.github/pipeline/sinuhe (run commands from there). Read drafts/sinuhe-06/establish.md and
drafts/sinuhe-06/reader-brief.md (the conventions for signs, "q", "approx", "unsure", "verse", "restored", "plate") and the docstring
at the top of hooks.py. Calibration: source/established/sinuhe-04.json and sinuhe-05.json show how recurring Maspero type forms
were coded (e.g. the vertical knotted stroke = Z1, not Y2; the forearm of rdi/di = D37; the Z-shaped place classifier = N25;
the "spiked stick" and similar forms — look up how sinuhe-04 coded them before inventing a new code). The model of a decision
record is drafts/sinuhe-05/third-pp1617.json. Do NOT open any modern edition or translation.

Inputs: drafts/sinuhe-06/reader-A-<h>.json, reader-B-<h>.json, and drafts/sinuhe-06/diff-<h>.txt (python3 hooks.py diff A B).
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
   - drafts/sinuhe-06/merged-<h>.json: {"words": [...]} the full established word list for your stretch in reading order, every
     word in the hooks.py layout (page, plate, line, signs, q, approx, unsure, verse, restored) WITHOUT budge/gloss.
   - drafts/sinuhe-06/third-<name>.json: {"decisions": [{"place","chosen":"A|B|own","why"}], "tally": {"A":n,"B":n,"own":n,
     "agreed_fixed":n}, "skipped": [...], "end": {...} (half 2 only), "notes": "..."}
   Write JSON with a python script (ensure_ascii=False, indent=1) and check it loads; check every code with hooks.glyph(code)
   (a code with no Unicode glyph is not allowed: use the nearest one and list it in approx).
Report back only: word count, tally, number of words with unsure/approx, any place still unreadable.

## sinuhe-06: what is different this time
- The two readers' word lists drift apart, so `hooks.py diff` loses alignment. Use drafts/sinuhe-06/bylines-<h>.txt instead
  (made by `python3 drafts/sinuhe-06/bylines.py A B`): both readings side by side, one printed line at a time, marked SAME or DIFFERS.
  Nearly every line differs: treat every DIFFERS line as a place and RE-READ IT WHOLE, sign by sign, from a tight crop at zoom 6
  (in two or three pieces); then decide, word by word, A, B or own. Record one decision per differing word (place = "p. N l. M wK").
- Recurring type forms to settle once and apply everywhere (look at several instances side by side): the dark bird G43 vs G17
  (compare with the owl m in sinuhe-04/05: the owl has a frontal head); the long dark bar with a knob (Y1 vs D46); V12/V13 doubled
  cord; D35 vs N29/D58 in the negation; A12/A24 men with weapons; D36 vs D37 forearm (D37 for rdi/di, as calibrated).
- You are one of two third readers working in parallel on one page each; your page and output names are in your task.
