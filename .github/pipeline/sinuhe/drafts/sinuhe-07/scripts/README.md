Drafter's first-draft generator for ../units.json (adapted from sinuhe-06/scripts; one drafter for the whole part,
packet words w0–w213, Maspero p. 24 l. 1 – p. 25 l. 9).
Signs, q, approx and ln are copied from ../packet.md by build.py, never retyped.
Build and check:  PYTHONDONTWRITEBYTECODE=1 python3 build.py && PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
words.spec format: key | reading | say | roles | morph   (see the head of ../../sinuhe-05/scripts/words-1.spec)
units_text.py: TITLE, PART, ABOUT, UNITS = [(first_word, last_word, p, l, i, n[, extra]), ...]
Once a reviewer edits units.json directly, these sources are STALE.
NOTE: words.spec and units_text.py are STALE after review pass 1 (2026-12-13); units.json is the source.
