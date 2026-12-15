# Independent reader — two-brothers-06 (Moldenke 1909, printed pp. 29–34, papyrus pages X–XII)

You are one of TWO independent readers establishing the hieroglyphic text of the Tale of the Two Brothers (Papyrus d'Orbiney)
from C. E. Moldenke's 1909 hieroglyphic transcription. Another reader does the same job separately; do not look for or open
any other reader's file (reader-*.json in drafts/two-brothers-06/ other than your own). Work from
`/home/user/Lectorium/.github/pipeline/two-brothers/`. Read `drafts/two-brothers-06/establish.md` (the procedure) and
`conventions.md` first. The page image is the authority for every sign.

## Where to start and stop
- Start: printed p. 29 (PDF page 41), papyrus page X, Moldenke line 93, ROW 3. Part 05 ended with "… at the place of
  Pharaoh's washermen, l.p.h." in p. 29 row 2: its last words are rḫtyw (G23 X1 Z4 G14 A24 A1 Z2), n (N35), pr-ꜥꜣ
  (O29 O1 O1 A40), ꜥnḫ (S34), wḏꜣ (U28), snb (S29) — the three tall signs at the end of row 2 (see the end of
  `source/established/two-brothers-06.json`). The first word you record is the NEXT one: the red-underlined wn·in that
  opens p. 29 row 3 (line 93).
- Read through printed p. 33 (PDF page 45) and on into p. 34 (PDF page 46): stop at the last sentence end on p. 34 if the
  part's papyrus page XII ends there; in any case never stop inside a sentence. Concretely: read to the end of printed p. 34;
  if the last sentence on p. 34 runs on to p. 35, stop instead at the last sentence end on p. 34 (do NOT read p. 35).
  Say in your summary where you stopped and why (the grammar: a new iw / ꜥḥꜥ·n / wn·in / ḫr ir …). Record papyrus page
  numerals as printed (X at the start; XI is printed at the right margin of p. 29 row 9; XII and any later where printed;
  check every page).

## Tools
`python3 ../run3/page.py source/raw/moldenke1909.pdf <pdfpage> --zoom 2 --out X.png` renders a page (page size 324 × 501 pt);
`--clip x0,y0,x1,y1 --zoom 5` crops a region in unzoomed points. Look at the PNGs with the Read tool. Find the rows at
zoom 2, then read ONE printed row at a time at zoom 4–5 (crop each row; for a doubtful group crop tighter, zoom 6–8).
Put every PNG in your own scratchpad folder: SCRATCH (given in your task message), never in the repo.
The check: Moldenke 1898 (`source/raw/moldenke1898.pdf`): its Glossary (from about PDF page 125) gives his transliteration
with the line numbers where each word occurs; its Part I reproduces the hieratic. You may use it to understand a group, but
NEVER "complete" a word from a transliteration without seeing each sign in the 1909 print. Never open or recall a modern
edition or translation (Gardiner's Late-Egyptian Stories is NOT used).

## What to record
Every word as an object, in reading order:
{"page": <PRINTED page>, "plate": "<papyrus page, Roman>", "line": <Moldenke's running line number in force>,
 "signs": [Gardiner codes in reading order], "q": "<layout>", "_tr": "<your Leiden transliteration, e.g. ḏd·s>",
 optional "rubric": true, "restored": true, "approx": [...], "unsure": "...", "versePoint": true}
- Line numbers: Moldenke's bold running numerals (93, 94 … ) set at the start of a row are "line". The small digits and Roman
  numerals at the right margin (e.g. "IX." "8") are the papyrus page and its own line count: use the Roman numeral for
  "plate" (it changes where printed; a word before the numeral carries the old one). Words before
  the first bold numeral on a page carry the line in force from the page before.
- Word division follows the grammar: a suffix pronoun stays in its word; determinatives close a word; the definite/possessive
  article (pꜣ, tꜣ, nꜣ, pꜣy·f …) is its own word; prepositions are their own words.
- "q" = how the type groups the signs, by glyph index: "-" between groups side by side, ":" between signs stacked top to
  bottom inside a group, "*" between signs side by side inside a stacked group. Omit for a single sign or a plain string.
- "rubric": Moldenke underlines red-ink words (a rule under the signs, as at the opening ḫr ir m-ḫt): set it on those words.
- "restored": his square brackets [ ] mark restorations: keep the signs, set restored on the word, and say which signs in "unsure".
- Lost stretch (hatching / dots): {"page":…, "plate":…, "line":…, "signs": [], "lost": true, "unsure": "what the print shows, how long"}.
- Moldenke's short broken (dashed) upright stroke after some words: house rule from parts 01–02 is NO sign; set
  "versePoint": true on the word before it and say so in "unsure".
- Only Gardiner codes that have a Unicode character (Egyptian Hieroglyphs block, incl. extended letters like N35A, Y1A, Z15D)
  may be used. If the type matches no such sign, take the nearest, list it in "approx", and describe the type in "unsure".
  Any word you are not sure of gets "unsure" with what you see.

House coding fixed by parts 01–03 (use the same code for the same type; say so if the type really differs):
plural strokes = Z2 (three strokes, any orientation); single stroke Z1; the det. of pr.t "seed/grain" = U9 (approx);
ini (ring on stand) = W25; šm = N40; bḥ of bḥꜣw = F18 (approx); thin curved renp-sign in ḥtr/trꜣ = M4; the roll with its tie
at the left = Y1A; sp (ring with two strokes) = O50; the tall tapering staff md = S43; the kneeling man with hand raised as
determinative of sn / persons = A1 (as in sn "brother"); the phallus det. of hꜣy "husband" = D53; the man with hand to mouth
= A2; the striking man = A24; the seated woman = B1; the seated god = A40; the walking legs = D54; the cobra = I10 (ḏ); the
horned viper = I9 (f). Study `source/established/two-brothers-02.json` and `two-brothers-03.json` for many more examples of how this type has been coded
(sign lists and q strings) — consistency matters.

More house codes from part 03: ḫr / gr "now, also; with" (trapezoid with a solid dark foot) = T28 (not W11); ḫdb "kill"
(spiked ball first) = Aa1 approx; nwy "knife" = N35 U19 … ; the cord classifier of wnḫ = V12; tree classifier = M1 (approx);
Aa2 for the small oval with loops in ꜥš.

More house codes from part 04: ꜥm sign = U1 (Moldenke 1898 sign list "ma"); the ϱ-hook determinative = F51 approx; the
hatched stick of šꜥd = F37 approx; the g-sign (open pointed arch) = W11, distinct from ḫr's T28; ḏd's tall teardrop =
I10 approx; sꜣ = Aa18 (the box sign in gꜣs was Aa17 approx); the red sentence-opening ḫr printed as a hatched disk over r =
Aa1 D21. Study `source/established/two-brothers-04.json` too.

## Output
Write `drafts/two-brothers-06/reader-<X>.json` (X given in your task) as:
{"id": "two-brothers-06", "reader": "<X>", "pages": [29, <last printed page used>],
 "start": {"page": 29, "plate": "X", "line": 93, "note": "<first words>"},
 "end": {"page":…, "plate":…, "line":…, "lastWord": "<transliteration>", "note": "<what the last sentence says; why it ends here>"},
 "skipped": [], "words": [ … ]}
Check it parses (`python3 -m json.tool`). Work row by row and save your file as you go (e.g. after each page) so nothing is
lost. Then reply with a SHORT summary: words recorded, pages/lines covered, where you stopped and why, and a list of the
words you are least sure of. Do not commit or push anything.

More house codes from part 05: hrw = O4 D21 Z7 N5 Z1 (O4 first); st-ḥmt "woman" = O34 X1 B1 N41 X1 B1 as one word;
kꜣ's classifier = D53 approx; ḫry "under" = T28; r-gs = D21 Aa13 Z1 (Aa13 approx); ḥwt's classifier = D40; i.mḥ's sign = V22;
rḫtyw "washermen" = G23 X1 Z4 G14 A24 A1 Z2 (G23, G14 approx); pr-ꜥꜣ = O29 O1 O1 A40; ꜥnḫ wḏꜣ snb = S34 / U28 approx / S29,
three words. Study `source/established/two-brothers-05.json` too.
