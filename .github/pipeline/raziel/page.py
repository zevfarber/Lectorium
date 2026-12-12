#!/usr/bin/env python3
"""Scan tools for Sefer Raziel (run from this folder).

  python3 page.py next                      -> the next part to do (first in parts.json not published; raziel-intro last)
  python3 page.py tiles <scanpage> [outdir]  -> renders the page at 500 dpi and cuts it into overlapping tiles,
                                               right half (R) and left half (L), ~5 lines each, to read one by one
  python3 page.py zoom <scanpage> x0 y0 x1 y1 [out.png]  -> a crop of the 500-dpi render (for doubtful letters)
  python3 page.py fig <scanpage> x0 y0 x1 y1 <part-num> <name.png> [width]
                                            -> crops a drawing/seal/amulet from the 500-dpi render into
                                               ../../../img/raziel-<num>/<name>, 1-bit, scaled to width (default 800);
                                               prints the {f,w,h} for the unit's "fig"
Needs pdftoppm (poppler) and Pillow.
"""
import json, os, subprocess, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(HERE, "source", "hb44550-raziel-amsterdam-1701.pdf")
TMP = "/tmp/raziel-pages"


def render(p):
    os.makedirs(TMP, exist_ok=True)
    out = os.path.join(TMP, "p%02d" % p)
    if not os.path.exists(out + ".png"):
        subprocess.run(["pdftoppm", "-r", "500", "-f", str(p), "-l", str(p), "-png", "-singlefile", PDF, out], check=True)
    return Image.open(out + ".png")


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
    im = im.point(lambda v: 255 if v > 140 else 0).convert("1")
    d = os.path.join(HERE, "..", "..", "..", "img", "raziel-" + num); os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, name), optimize=True)
    print(json.dumps({"f": name, "w": im.size[0], "h": im.size[1]}))
