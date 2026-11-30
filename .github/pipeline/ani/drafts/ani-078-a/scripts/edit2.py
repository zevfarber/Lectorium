#!/usr/bin/env python3
"""Review pass 2 edits to spec078a.py (string replacements; each old string must occur exactly once).
Run from drafts/ani-078-a:
  python3 scripts/edit2.py && python3 scripts/build078a.py scripts/spec078a.py && python3 scripts/check078a.py
Sign codes and their order are never touched."""
P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-a/scripts/spec078a.py'
s = open(P).read()
E = [
# U7 · im with no suffix is the negative imperative (2nd person); im·f (U22) is the 3rd-person form
("'l': \"not · approach · me · the-one-who-does · harm-to-me\"",
 "'l': \"not · approach · me · O-one-who-does · harm-to-me\""),
("'i': \"Let him who would do me harm not come near me.\"",
 "'i': \"Do not come near me, you who would do me harm!\""),
("iri 'the one who does' is the eye alone, the participle of iri, taken as the subject: 'let not the one who does … approach me' (a command to that one, 'do not approach me, you who would do me harm', is also possible).",
 "iri 'the one who does' is the eye alone, the participle of iri, here a vocative: im with no suffix is the negative imperative, said to the one addressed (contrast im·f 'let him not' in line 12), so the words are a command to the harm-doer himself, 'do not approach me, you who would do me harm'."),
# U7 · published tkn is in Spell 58 (ani-029-027-058-059 unit 29), not Spell 29
("(it is written t-k-n with the legs in Spells 29 and 125)", "(it is written t-k-n with the legs in Spells 58 and 125)"),
# U18 · published nwd is in Spell 93 (ani-044-...-093 unit 35), not Spell 46
("nwd 'turn, move', as in Spell 46", "nwd 'turn, move', as in Spell 93"),
# U36 · published istw is in Spell 24 (ani-023-024 unit 17)
("the particle that opens a new statement, as in Spell 23.", "the particle that opens a new statement, as in Spell 24."),
# U28 · pri is 3ae-inf.: its infinitive is prt; no t written here
("the legs and ·f, the infinitive of pri, joined without 'and'.", "the legs and ·f, the infinitive of pri (prt) with its t not written, joined without 'and'."),
# says (house dief ×6, wenenesen ×2, henaef)
("(170, 'di·f', 'dif'", "(170, 'di·f', 'dief'"),
("(211, 'wnn·sn', 'wenensen'", "(211, 'wnn·sn', 'wenenesen'"),
("(212, 'ḥnꜥ·f', 'henaf')", "(212, 'ḥnꜥ·f', 'henaef')"),
("(229, 'ḥnꜥ·f', 'henaf')", "(229, 'ḥnꜥ·f', 'henaef')"),
("(255, 'ḥnꜥ·f', 'henaf')", "(255, 'ḥnꜥ·f', 'henaef')"),
]
for a, b in E:
    n = s.count(a)
    if n != 1:
        raise SystemExit(f'{n} matches for: {a[:80]}')
    s = s.replace(a, b)
open(P, 'w').write(s)
print('applied', len(E))
