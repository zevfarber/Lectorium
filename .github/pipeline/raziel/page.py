#!/usr/bin/env python3
"""Scan tools for Sefer Raziel (run from this folder).

  python3 page.py next                      -> the next part to do (first in parts.json not published; the preface is raziel-intro-1 ... -8, seq -8 ... -1)
  python3 page.py tiles <scanpage> [outdir]  -> fetches the page image and cuts it into overlapping tiles,
                                               right half (R) and left half (L), ~5 lines each, to read one by one
  python3 page.py zoom <scanpage> x0 y0 x1 y1 [out.png]  -> a crop of the page image (for doubtful letters)
  python3 page.py fig <scanpage> x0 y0 x1 y1 <part-num> <name.png> [width]
                                            -> crops a drawing/seal/amulet from the page image into
                                               ../../../img/raziel-<num>/<name>, 16 greys, scaled to width (default 800);
                                               prints the {f,w,h} for the unit's "fig"
The images are Penn Libraries' scan of the 1701 printing (source/penn-pages.json). Needs Pillow.
"""
import json, os, sys, urllib.request
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = json.load(open(os.path.join(HERE, "source", "penn-pages.json"), encoding="utf-8"))
TMP = "/tmp/raziel-pages"


def render(p):
    """Scan page p (p. 1 = title page), full size."""
    os.makedirs(TMP, exist_ok=True)
    out = os.path.join(TMP, "p%02d.jpg" % p)
    if not os.path.exists(out):
        url = "https://iiif-images.library.upenn.edu/iiif/3/%s/full/max/0/default.jpg" % PAGES["images"][p + PAGES["firstScanPage"]]
        with urllib.request.urlopen(url, timeout=120) as r, open(out + ".part", "wb") as f:
            f.write(r.read())
        os.replace(out + ".part", out)
    return Image.open(out)


cmd = sys.argv[1]
if cmd == "next":
    parts = json.load(open(os.path.join(HERE, "parts.json"), encoding="utf-8"))["parts"]
    todo = [q for q in parts if q["status"] != "published"]
    todo.sort(key=lambda q: bool(q.get("last")))
    if not todo:
        print("ALL PUBLISHED: write DONE"); sys.exit()
    prev = [q for q in parts if q["status"] == "published" and q["seq"] == todo[0]["seq"] - 1]
    print(json.dumps(todo[0], ensure_ascii=False))
    if prev:
        print("previous part ends:", prev[0].get("end"), "| its pages:", prev[0].get("scanPages"))
elif cmd == "tiles":
    p = int(sys.argv[2]); od = sys.argv[3] if len(sys.argv) > 3 else os.path.join(TMP, "t%02d" % p)
    im = render(p); W, H = im.size; os.makedirs(od, exist_ok=True)
    n = 0
    for y in range(0, H, 380):
        for side, (a, b) in (("R", (W // 2 - 100, W)), ("L", (0, W // 2 + 100))):
            im.crop((a, y, b, min(y + 420, H))).save(os.path.join(od, "%02d%s.png" % (n, side)))
        n += 1
    print(od, "%d rows of tiles; page %dx%d px" % (n, W, H))
elif cmd == "zoom":
    p = int(sys.argv[2]); box = tuple(int(x) for x in sys.argv[3:7])
    out = sys.argv[7] if len(sys.argv) > 7 else os.path.join(TMP, "zoom.png")
    render(p).crop(box).save(out); print(out)
elif cmd == "fig":
    p = int(sys.argv[2]); box = tuple(int(x) for x in sys.argv[3:7]); num, name = sys.argv[7], sys.argv[8]
    width = int(sys.argv[9]) if len(sys.argv) > 9 else 800
    im = render(p).convert("L").crop(box)
    if im.size[0] > width:
        im = im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)
    # paper to white, ink to black, 16 greys
    im = im.point(lambda v: max(0, min(255, round((v - 65) * 255 / 125)))).convert("P", palette=Image.ADAPTIVE, colors=16)
    d = os.path.join(HERE, "..", "..", "..", "img", "raziel-" + num); os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, name), optimize=True)
    print(json.dumps({"f": name, "w": im.size[0], "h": im.size[1]}))
