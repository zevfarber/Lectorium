Drafter's first-draft generator for ../units.json (adapted from sinuhe-03/scripts). Two drafters wrote one half each:
half 1 = packet words w0–w259 (pp. 12–13): words-1.spec + units_text_1.py (holds TITLE, PART, ABOUT);
half 2 = w260–w566 (pp. 14–16): words-2.spec + units_text_2.py.
Signs, q, approx and ln are copied from ../packet.md by build.py, never retyped.
Check one half:  HALF=1 PYTHONDONTWRITEBYTECODE=1 python3 build.py   (writes ../units-half1.json only)
Full build:      PYTHONDONTWRITEBYTECODE=1 python3 build.py && PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
words-*.spec format: key | reading | say | roles | morph   (see the comment at the head of ../../sinuhe-03/scripts/words.spec)
units_text_*.py: UNITS = [(first_word, last_word, p, l, i, n[, extra]), ...]
Once a reviewer edits units.json directly, these sources are STALE.
Review pass 1 edits: pass1_review_a.py (units 0–46) and pass1_review_b.py (units 47–89), each run once on units.json (2026-12-12). review.md = review-1a.md + review-1b.md.
Pass 2: pass2_a.py, pass2_b.py, then pass2_reconcile.py (each run once). review.md = review-1a + review-1b + review-2a + review-2b + reconciliation.
