#!/usr/bin/env python3
"""Review pass 2 edits to spec124.py (one-shot string replacements). Then build124 + check124."""
import sys
P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-124/scripts/spec124.py'
s = open(P).read()
E = [
# U20 n: 'often a sacred falcon' is not this spelling (no falcon printed)
("the plural of ꜥḫm, the image of a god, often a sacred falcon;",
 "the plural of ꜥḫm, the image of a god, which other copies write with a falcon on a standard (none is printed here);"),
# U13 n: the tree sense of rmn is Budge's, not a known use
("rmn is 'shoulder, arm', and with the branch it is used of the limbs of a tree; 'their' is not written.",
 "rmn is 'shoulder, arm'; with the branch as classifier it is taken here of the boughs of a tree (Budge: 'branches'), a sense not otherwise met in these parts; 'their' is not written."),
# U26 n: the identification is likely, not sure
("Ihy, the young god of music, son of Hathor (Budge: Àḥui).",
 "most likely Ihy, the young god of music, son of Hathor, here in an unusual spelling with w (Budge: Àḥui)."),
# U21 i: the sentence runs on into U22
("true of voice (?)\",\n", "true of voice (?),\",\n"),
]
for o, n in E:
    if s.count(o) != 1: sys.exit('miss: ' + o[:80])
    s = s.replace(o, n)
open(P, 'w').write(s); print('applied', len(E))
