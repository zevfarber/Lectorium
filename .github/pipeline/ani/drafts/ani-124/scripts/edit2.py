#!/usr/bin/env python3
"""Review pass 1, second small edit to spec124.py (U3 note wording). One-shot: each old string must occur once."""
import sys
P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-124/scripts/spec124.py'
s = open(P).read()
E = [("a sḏm·f after iw, which states what is so (not a past: 'builds', Budge's 'hath builded' would need the sḏm·n·f), with",
      "a sḏm·f after iw, which states what is so, a present ('builds') rather than a past, with")]
for o, n in E:
    if s.count(o) != 1: sys.exit('miss: ' + o[:80])
    s = s.replace(o, n)
open(P, 'w').write(s); print('applied', len(E))
