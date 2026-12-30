"""Cut a page of Budge's Syriac into strips of a few printed lines, enlarged, each line numbered at the side.

    python3 lines.py <page image.jpg> <out prefix> [lines per strip = 4]

Line 1 is the first line of Syriac under the running head (or the first line of a heading on a page without one).
The script finds the lines by the ink on them; look at the whole page once to be sure that the count is right.
Needs Pillow and numpy.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def bands(im):
    a = np.array(im.convert('L')) < 110
    h, w = a.shape
    body = a[:, int(w * .08):int(w * .9)].copy()
    for y in range(h):                                   # blank the rules (running head, headings): one long unbroken stroke
        gaps = np.flatnonzero(~body[y])
        if len(gaps) < 2 or np.diff(gaps).max() > w * .1:
            body[y] = False
    q = np.convolve(body.sum(1), np.ones(25) / 25, 'same')
    out, s = [], None
    for y in range(h):
        if q[y] > 25 and s is None:
            s = y
        elif q[y] <= 25 and s is not None:
            if y - s > 45 and s > h * .165:              # not a leftover of a rule, not the running head
                out.append((s, y))
            s = None
    return out


def main(src, prefix, per=4):
    im = Image.open(src).convert('RGB')
    b = bands(im)
    print(f'{src}: {im.size[0]}x{im.size[1]}, {len(b)} lines')
    f = ImageFont.load_default(size=34)
    k = 0
    for i in range(0, len(b), per):
        g = b[i:i + per]
        y0, y1 = max(0, g[0][0] - 42), min(im.size[1], g[-1][1] + 34)
        c = im.crop((int(im.size[0] * .1), y0, im.size[0], y1)).copy()
        d = ImageDraw.Draw(c)
        for j, (s, e) in enumerate(g):
            d.text((c.size[0] - 70, (s + e) // 2 - y0 - 20), str(i + j + 1), fill=(200, 0, 0), font=f)
        k += 1
        c.save(f'{prefix}-{k}.png')
    print(f'{k} strips: {prefix}-1.png …')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4)
