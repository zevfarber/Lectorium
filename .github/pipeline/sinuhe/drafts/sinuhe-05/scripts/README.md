Drafter's first-draft generator for ../units.json (adapted from sinuhe-04/scripts). Two drafters write one half each:
half 1 = packet words w0–w249 (p. 16 l. 2 – p. 18 l. 2: the end of the decree, ending at w94, the narrative, and the opening of Sinuhe's reply from p. 17 l. 5): words-1.spec + units_text_1.py (holds TITLE, PART, ABOUT);
half 2 = w250–w507 (p. 18 l. 2 – p. 20 l. 3: the rest of the reply and what follows): words-2.spec + units_text_2.py.
Signs, q, approx and ln are copied from ../packet.md by build.py, never retyped.
Check one half:  HALF=1 PYTHONDONTWRITEBYTECODE=1 python3 build.py   then   HALF=1 UNITS=units-half1.json PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
Full build:      PYTHONDONTWRITEBYTECODE=1 python3 build.py && PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
words-*.spec format: key | reading | say | roles | morph   (see the head of ../../sinuhe-04/scripts/words-1.spec)
units_text_*.py: UNITS = [(first_word, last_word, p, l, i, n[, extra]), ...]
Once a reviewer edits units.json directly, these sources are STALE.
