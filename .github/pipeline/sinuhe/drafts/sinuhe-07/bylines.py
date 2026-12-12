"""python3 bylines.py A.json B.json — the two readers' words side by side, one printed line at a time."""
import json, sys
A, B = (json.load(open(f))['words'] for f in sys.argv[1:3])
keys = []
for w in A + B:
    k = (w['page'], w['line'])
    if k not in keys: keys.append(k)
keys.sort()
for k in keys:
    a = [' '.join(w['signs']) for w in A if (w['page'], w['line']) == k]
    b = [' '.join(w['signs']) for w in B if (w['page'], w['line']) == k]
    print(f"p. {k[0]} l. {k[1]}  {'SAME' if a == b else 'DIFFERS'}")
    print('  A: ' + ' | '.join(a)); print('  B: ' + ' | '.join(b))
