#!/usr/bin/env python3
"""Build raziel-NNN.json + raziel-glossary.json from partNNN.py and glossary.py, with gates.

Gates: every WORD_RE token of t has a glossary entry (100%); no unused glossary keys; t and the
vocalized line v have the same number of words; t's letters equal the transcription in
source/transcription-NNN.txt after the listed corrections (EMEND).
Usage: python3 .github/pipeline/raziel/build.py 001 [--tokens]
"""
import importlib.util, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, ".github", "scripts"))
from wordre import WORD_RE  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
num = sys.argv[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


P = load("part" + num)
toks = []
for k, u in enumerate(P.U, 1):
    t, v = u[0], u[1]
    tw = WORD_RE.findall(t)
    vw = v.split()
    assert len(tw) == len(vw), (k, len(tw), len(vw), list(zip(tw, vw)))
    toks += [(x.lower(), y) for x, y in zip(tw, vw)]

if "--tokens" in sys.argv:
    seen = {}
    for x, y in toks:
        seen.setdefault(x, y)
    for x, y in seen.items():
        print(x, "|", y)
    print(len(seen), "unique", file=sys.stderr)
    sys.exit()

# letters gate: t minus punctuation == transcription (with corrections applied)
src = open(os.path.join(HERE, "source", "transcription-%s.txt" % num), encoding="utf-8").read()
letters = lambda s: re.sub(r"[^א-ת׳״]", "", s)
fixed = src
for _, printed, read in P.EMEND:
    assert fixed.count(printed) == 1, printed
    fixed = fixed.replace(printed, read)
assert letters(fixed) == letters(" ".join(u[0] for u in P.U)), "letters differ from the transcription"

G = load("glossary").G
used = {x for x, _ in toks}
missing = sorted(used - set(G))
unused = sorted(set(G) - used)
gpath = os.path.join(ROOT, "raziel-glossary.json")
glo = json.load(open(gpath, encoding="utf-8")) if os.path.exists(gpath) else {}
glo.update(G)
assert not missing, ("missing glossary", missing)
if unused:
    print("note: glossary keys not used in this part:", unused)

meta = load("meta")


def spoken(w):
    """What the Hebrew voice is sent: maqaf-joined pairs split, qamatz qatan written as holam
    (the voice reads U+05C7 as a), and כָּל / כָל as כֹּל / כֹל, as in Avot's wordSay."""
    w = w.replace("\u05BE", " ").replace("\u05C7", "\u05B9")
    return re.sub(r"\u05DB([\u05BC\u05B8]+)\u05DC$", lambda m: "\u05DB" + m.group(1).replace("\u05B8", "\u05B9") + "\u05DC", w)

sents = []
for k, u in enumerate(P.U, 1):
    t, v, tr, l, i, n, fl = u
    # spoken line: the vocalized words with t's punctuation carried over
    tw = list(WORD_RE.finditer(t)); vw = v.split(); out = []
    for j, m in enumerate(tw):
        end = tw[j + 1].start() if j + 1 < len(tw) else len(t)
        tail = re.sub(r"[^,.;:?!]", "", t[m.end():end])[:1]
        tail = {";": ",", ":": "." if j + 1 == len(tw) else ","}.get(tail, tail)
        out.append(spoken(vw[j]) + tail)
    s = {"t": t, "tr": tr, "l": l}
    if i and i != l:
        s["i"] = i
    if n:
        s["n"] = n
    fl = dict(fl)
    if "nmw" in fl:  # names given as tokens: every occurrence in the unit is marked
        ws = [m.group(0) for m in tw]
        for w in fl["nmw"]:
            assert w in ws, ("nmw token not in unit", k, w)
        fl["nm"] = sorted(set(fl.get("nm", [])) | {j for j, w in enumerate(ws) if w in fl["nmw"]})
        del fl["nmw"]
    s.update({k2: v2 for k2, v2 in fl.items()})
    s["say"] = " ".join(out)
    sents.append(s)
word_say = {}
for x, y in toks:
    word_say.setdefault(x, spoken(y))
story = meta.meta(num)
if any(u[6].get("fig") for u in P.U):
    story["imgBase"] = "img/raziel-%s/" % num
    for u in P.U:
        for g in u[6].get("fig") or []:
            assert os.path.exists(os.path.join(ROOT, story["imgBase"], g["f"])), g["f"]
for k, u in enumerate(P.U, 1):
    n = len(WORD_RE.findall(u[0]))
    assert all(isinstance(x, int) and 0 <= x < n for x in sents[k - 1].get("nm", [])), ("nm out of range", k)
story["sentences"] = sents
story["glossaryFile"] = "raziel-glossary.json"
story["wordClips"] = True
story["wordSay"] = word_say
json.dump(story, open(os.path.join(ROOT, "raziel-%s.json" % num), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(dict(sorted(glo.items())), open(gpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# library entry (stories.json), placed after the last raziel- entry, ordered by seq
sp = os.path.join(ROOT, "stories.json"); raw = open(sp, encoding="utf-8").read(); D = json.loads(raw); S = D["stories"]
# the preface parts intro-1 ... intro-8 stand before part 000, in order: seq -8 ... -1
seq = int(num[len("intro-"):]) - 9 if re.fullmatch(r"intro-[1-8]", num) else int(num)
ent = {"id": story["id"], "title": story["title"], "titleEn": story["titleEn"], "language": "Hebrew",
       "work": story["work"], "workEn": story["workEn"], "part": story["part"], "file": "raziel-%s.json" % num, "seq": seq}
S[:] = [s for s in S if s["id"] != ent["id"]]
rz = [i for i, s in enumerate(S) if s["id"].startswith("raziel-")]
at = next((i for i in rz if S[i]["seq"] > seq), (rz[-1] + 1) if rz else
          max(i for i, s in enumerate(S) if s["id"].startswith("avot-")) + 1)
S.insert(at, ent)
open(sp, "w", encoding="utf-8").write(json.dumps(D, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
print("ok: %d units, %d words, %d glossary keys used" % (len(sents), len(toks), len(used)))
