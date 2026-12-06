#!/usr/bin/env python3
"""Cut one page image into four vertical strips (counted from the right, as the columns are read) and enlarge one.

    python3 strip.py 0004-R 2        -> /tmp/strip-0004-R-2.png  (the second strip from the right)
    python3 strip.py 0004-R 2 --rows 2 -> also split it into a top and a bottom half (…-2a.png, …-2b.png)

Needs PyMuPDF (pip install pymupdf)."""
import os, sys
try:
    import pymupdf
except ImportError:
    import fitz as pymupdf
page, k = sys.argv[1], int(sys.argv[2])
rows = int(sys.argv[sys.argv.index('--rows') + 1]) if '--rows' in sys.argv else 1
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'source', 'pages', page + '.jpg')
d = pymupdf.open(src)
r = d[0].rect
w = r.width / 4
x1 = r.width - (k - 1) * w + (12 if k > 1 else 0)
x0 = max(0, r.width - k * w - 12)
for j in range(rows):
    y0, y1 = r.height * j / rows, r.height * (j + 1) / rows
    pix = d[0].get_pixmap(clip=pymupdf.Rect(x0, max(0, y0 - 20), x1, min(r.height, y1 + 20)), matrix=pymupdf.Matrix(1.6, 1.6))
    out = f'/tmp/strip-{page}-{k}' + ('abcd'[j] if rows > 1 else '') + '.png'
    pix.save(out)
    print('WROTE', out)
