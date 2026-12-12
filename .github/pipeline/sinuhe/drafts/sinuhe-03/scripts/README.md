build.py / words.spec / units_text.py are the drafter's FIRST-DRAFT generator for ../units.json (signs, q, approx and ln
are copied from ../packet.md by build.py; words.spec gives readings, say, roles and morphs; units_text.py gives the
unit cuts and l / i / n). selfcheck.py checks units.json against packet and established file and runs hooks.assemble +
r3lib.common_checks + hooks.validate in memory with a stub glossary (writes nothing).
Run: PYTHONDONTWRITEBYTECODE=1 python3 build.py && PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
Once a reviewer edits units.json directly, these sources are STALE: never rebuild units.json from them without carrying
the review changes over.
Review edits since: pass1_review.py (units.json), pass2_units.py (units.json) and pass2_gloss.py (gloss.json, rebuilt from the
Sonnet gloss.json with the pass-2 corrections). Each review script asserts the text it replaces, so run each once, in order.
Pass 2 order: pass2_gloss.py first (gloss.json), then pass2_units.py (units.json; it checks morph glosses against the final
gloss.json). Both assert the text they replace: run each once.
