# Reviewer brief — two-brothers-09 (adversarial review, PASS N given in your task)

Work from `/home/user/Lectorium/.github/pipeline/two-brothers`. Do not commit or push. Never open, search for or
recall a modern translation or modern edition of the tale (Gardiner's Late-Egyptian Stories included); the only
130-year-old check is Moldenke's 1898 transliteration/English in the packet. A disagreement with Moldenke is fine
when the signs and grammar support it and the note says why.

Files: `conventions.md`; `../ani/conventions.md` sections "Signs", "Transliteration and the 'say' line", "Units and
translation"; `../ani/runbook.md` "ACTION draft" (the reviewer's checklist); `drafts/two-brothers-09/packet.md`;
`drafts/two-brothers-09/known-lemmas.json`; `../../../ani-spell125-opening.json`; `../../../two-brothers-08.json`
(and 01–07 for renderings); `drafts/two-brothers-09/units.json` (the draft), `drafter-notes.md` (the drafter's
doubts, which you must settle or mark doubtful), `spec_a.py`/`spec_b.py`/`gen.py`; and the QUESTIONS.md entries for
two-brothers-07, -08 and -09, and LOG.md's two-brothers-09 establishment line. The page images can be rendered if a sign question needs it:
`python3 ../run3/page.py source/raw/moldenke1909.pdf <printed page + 12> --zoom 2 --out <scratch>.png` (scratch:
/tmp/claude-0/-home-user-Lectorium/60ca26fa-9450-5c98-aac4-f17be4a31ada/scratchpad).

Check: every sign's role and tr against the word's reading; every reading against the signs and Moldenke; every
grammatical label in every note against the form (Late Egyptian: articles, First Present, Third Future, ꜥḥꜥ·n /
wn·in / iw·f ḥr sḏm chains, bn / m-ir, auxiliary iri); `l` word by word against the Egyptian; `i` against `l` in
sense and force (nothing added, nothing lost, no stock English idiom); doubtful readings said to be doubtful;
renderings consistent with parts 01–08 and conventions.md; nothing bowdlerised and nothing sensationalised beyond
the Egyptian.
PASS 2 additionally: `drafts/two-brothers-09/gloss.json` (written by a Sonnet glosser — budget a real check: it
invents forms, citations and misnames grammar): every entry against the text and grammar; every morph lemma in
units.json not in known-lemmas.json must have an entry (check by script and add any missing); broadenings under
"__broaden__" (old entry whole + " · " + new sense) where a known entry does not cover this part's use.

Make changes by editing the spec files and re-running `python3 drafts/two-brothers-09/gen.py` (preferred), or by a
script on units.json — but then gen.py must not be re-run afterwards, so prefer specs. After your changes run
`python3 drafts/two-brothers-09/drycheck.py` (pass 1: only missing-glossary errors allowed; pass 2: none).
Write / append to `drafts/two-brothers-09/review.md` under a heading "## Pass N": every change as
`- U<k> (w…) · field · major|minor|style · what was wrong · what was done`, and every refused finding with reason.
Report back: counts by severity, and anything left for the owner (one line each).
- Lost stretches (l. 168, l. 185) are gap units: check `gap` text, "[…]" in l/i, and that the note says what Moldenke prints.
