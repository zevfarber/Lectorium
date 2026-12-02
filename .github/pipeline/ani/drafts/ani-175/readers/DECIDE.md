# Third reader — deciding the differences (ani-175)

Read BRIEF.md in this folder first (the sign rulings, layout notation, output fields): it is the standard you apply.
Two independent readers have read your stretch: <X>A.json and <X>B.json. `diff<X>.txt` (from hooks.py diff) lists every
word where their signs or Budge's transliteration differ. For EACH difference: crop that single word tightly at zoom 5–8
from the PDF (page.py --clip) and look at it; decide A, B or your own coding of what is printed. Check the phonetic signs
against Budge's transliteration (BRIEF / conventions: à = reed, ā = arm D36, a = vulture, χ = ḫ, θ = ṯ, t' = ḏ, ṭ = hand
D46, ś = š). Budge's dots and letters: copy exactly what the page prints (look at the transliteration line under the word).
Distinguish closely: the arm D36 (ā) vs the low runner U15; the flat roll with tie Y1 vs the bump-bar Aa13; the order of
signs inside a stacked group is top-to-bottom then left-to-right as you read.
House rulings for this part: "sep sen" (O50 + Z4A or Z4 as printed) is ONE word, as in every published Ani part.
A word Budge prints with "....." for its transliteration is a word when signs stand above it; keep "budge" as printed.
Write <X>-merged.json: the full word list of the stretch = A's words in order, with each differing word replaced by your
decision (keep every field: page, plate, chapter, line, signs, q (re-check it covers the signs), budge, gloss, rubric,
restored, approx, unsure — merge the readers' useful unsure notes, and add "decided: A/B/own — why" in unsure). Also keep A's
"gaps", "notes", "footnotes" at top level, plus "decisions": [{"diff": n, "word": budge, "choice": "A|B|own", "why": "..."}]
and counts {"A": n, "B": n, "own": n}. Write with a python script (ensure_ascii=False, indent=1). Also report any OTHER
error you notice in A's words while cropping (e.g. a sign both readers missed) and fix it, listing it under "extra".
Do not consult any translation. Do not commit or push.
