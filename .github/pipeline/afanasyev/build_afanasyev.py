#!/usr/bin/env python3
"""Build one Afanasyev tale: drafts/<id>/units.json + gloss.json -> <id>.json in the repository root,
afanasyev-glossary.json merged, stories.json entry added or refreshed.

Refuses, changing nothing, if: the source does not match parts.json's sha256; the units do not tile the
emended source exactly; a unit crosses a block; a glossary key is missing or an entry malformed.

Sets, never taken from the draft: p, v, mt, say, tr, wordSay, wordClips, audio fields.
Usage: python3 build_afanasyev.py <id>
"""
import json, os, sys
import afa_lib as A

GLOSS_FILE = "afanasyev-glossary.json"
WORK = "Народныя русскія сказки"
WORK_EN = "Afanasyev’s Russian Fairy Tales"
WORK_GLOSS = "Russian Folk Tales"


def fail(msg):
    raise SystemExit("REFUSED: " + msg)


def main(tid):
    parts = A.load("parts.json")["parts"]
    part = next((p for p in parts if p["id"] == tid), None)
    if not part:
        fail("%s not in parts.json" % tid)
    if part.get("sha256") != A.source_sha(tid):
        fail("source/%s.txt does not match parts.json sha256 (%s)" % (tid, A.source_sha(tid)))
    src, fixes = A.emended(tid)
    d = os.path.join(A.HERE, "drafts", tid)
    units = json.load(open(os.path.join(d, "units.json"), encoding="utf-8"))
    gloss = json.load(open(os.path.join(d, "gloss.json"), encoding="utf-8"))
    over = A.load("mt-overrides.json", {}) or {}
    # Modern spellings that hold in this tale only (units.json "mtHere", same shape as mt-overrides.json): a form
    # that is another word elsewhere (жены = жёны here, жены́ in another tale). A key that ends with a closing
    # bracket («идитя(е)») also takes in that bracket, which the reader's word splitter leaves outside the word, so
    # that no stray ")" reaches `say` and `tr`. The shared overrides must still hold the token itself («идитя(е»).
    here = {A.nfc(k): v for k, v in units.pop("mtHere", {}).items()}
    closed = [k for k in here if k.endswith(")")]
    over.update({k: v for k, v in here.items() if k not in closed})
    for k in closed:
        if A.modern(k[:-1], over) != here[k]:  # the shared overrides are keyed in lower case; a capital is carried over
            fail("mtHere %r: mt-overrides.json must give %r for %r" % (k, here[k], k[:-1]))

    # tile: walk blocks in order, consuming units
    sents, ui = [], 0
    us = units["sentences"]
    for bi, b in enumerate(src["blocks"]):
        acc = []
        first_in_para = bi == 0 or src["blocks"][bi - 1]["para"] != b["para"]
        while True:
            if ui >= len(us):
                fail("units run out inside block %d" % bi)
            u = us[ui]
            t = A.nfc(u["t"])
            acc.append(t)
            out = {"t": t}
            if b["kind"] == "verse":
                out["v"] = True
            if first_in_para and len(acc) == 1:
                out["p"] = True
            for k in ("l", "i", "n"):
                if u.get(k):
                    out[k] = A.nfc(u[k])
            if "l" not in out:
                fail("unit %d has no literal translation" % ui)
            toks = A.tokens(t)
            mt = [A.modern(x, over) for x in toks]
            if mt != toks:
                out["mt"] = mt
            tv = t  # what the voice and the romanisation are made from
            for k in closed:
                tv = tv.replace(k, k[:-1])
            out["say"] = A.spoken(tv, over).replace("\n", " ")
            out["tr"] = A.translit(A.modern_text(tv, over))
            # a number is a word (README, "Numbers are words"): the unit's numSay gives each figure's number
            # word. In `say` it is hyphened onto the word after it, so the token count stays that of the page.
            for fig, word in u.get("numSay", {}).items():
                if out["say"].count(fig + " ") != 1:
                    fail("unit %d: numSay figure %r must occur once, before a word" % (ui, fig))
                out["say"] = out["say"].replace(fig + " ", word.replace(" ", "-") + "-")
                out["tr"] = out["tr"].replace(fig + " ", A.translit(word) + " ")
            if any(c.isdigit() for c in out["say"] + out["tr"]):
                fail("unit %d: a figure in say/tr; give its number word in numSay" % ui)
            sents.append(out)
            ui += 1
            joined = ("\n" if b["kind"] == "verse" else " ").join(acc)
            if joined == b["text"]:
                break
            if not b["text"].startswith(joined):
                fail("unit %d does not continue block %d.\n  unit: %r\n  block from here: %r"
                     % (ui - 1, bi, t, b["text"][len(" ".join(acc[:-1])):][:120]))
    if ui != len(us):
        fail("%d units left over after the last block" % (len(us) - ui))

    # glossary
    gpath = os.path.join(A.ROOT, GLOSS_FILE)
    gdoc = json.load(open(gpath, encoding="utf-8")) if os.path.exists(gpath) else {
        "work": WORK, "workEn": WORK_EN, "language": "Russian",
        "note": "Keys are the printed (pre-1918) forms, lowercased. Each entry gives the dictionary form in modern spelling with its stress, then the meaning and the parse.",
        "glossary": {}}
    g = gdoc["glossary"]
    broaden = gloss.pop("__broaden__", {})
    for k, v in gloss.items():
        k = A.nfc(k)
        if k in g and g[k] != v:
            fail("gloss.json redefines existing key %r; put a broadened entry under __broaden__" % k)
        g[k] = A.nfc(v)
    for k, v in broaden.items():
        if A.nfc(k) not in g:
            fail("__broaden__ key %r is not in the glossary" % k)
        g[A.nfc(k)] = A.nfc(v)
    missing = sorted({A.word_key(x) for s in sents for x in A.tokens(s["t"])} - set(g))
    if missing:
        fail("glossary has no entry for: " + ", ".join(missing))
    for k, v in g.items():
        if " — " not in v or len(v) > 260:
            fail("glossary entry malformed or over 260 characters: %r" % k)

    # word clips: the voice's form of each key that differs from the key itself
    word_say = {}
    for s in sents:
        for x in A.tokens(s["t"]):
            k = A.word_key(x)
            sp = A.say_token(A.modern(k, over)).lower()
            if sp != k:
                word_say[k] = sp

    story = {
        "id": tid,
        "title": units.get("title") or src["title"].capitalize(),
        "titleEn": units["titleEn"],
        "language": "Russian",
        "langCode": "ru-RU",
        "work": WORK,
        "workEn": WORK_EN,
        "workGloss": WORK_GLOSS,
        "part": units["titleEn"],
        "vyp": part["vyp"],
        "no": part["no"],
        "source": part["source"],
        "about": units["about"],
        "wordClips": True,
        "wordSay": dict(sorted(word_say.items())),
        "sayNames": units.get("sayNames", []),
        "glossaryFile": GLOSS_FILE,
        "trStyle": "line",
        "sentences": sents,
    }
    json.dump(story, open(os.path.join(A.ROOT, tid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gdoc["glossary"] = dict(sorted(g.items()))
    json.dump(gdoc, open(gpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    spath = os.path.join(A.ROOT, "stories.json")
    sj = json.load(open(spath, encoding="utf-8"))
    entry = {"id": tid, "title": story["title"], "titleEn": story["titleEn"], "language": "Russian",
             "work": WORK, "workEn": WORK_EN, "part": story["part"], "group": part["group"], "file": tid + ".json"}
    for i, e in enumerate(sj["stories"]):
        if e.get("id") == tid:
            sj["stories"][i] = entry
            break
    else:
        sj["stories"].append(entry)
    # Keep this work's entries in parts.json order (so multi-part tales read 1, 2, 3, 4 in the library),
    # reusing the slots they already occupy in stories.json.
    pj = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts.json"), encoding="utf-8"))
    plist = pj["parts"] if isinstance(pj, dict) else pj
    rank = {q["id"]: n for n, q in enumerate(plist)}
    slots = [i for i, e in enumerate(sj["stories"]) if e.get("work") == WORK]
    ours = sorted((sj["stories"][i] for i in slots), key=lambda e: rank.get(e["id"], len(rank)))
    for i, e in zip(slots, ours):
        if e["id"] in rank:
            e["seq"] = rank[e["id"]] + 1  # the library sorts a work's texts by seq
        sj["stories"][i] = e
    json.dump(sj, open(spath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("built %s: %d units, %d glossary keys in the work glossary, %d corrections applied"
          % (tid, len(sents), len(g), len(fixes)))


if __name__ == "__main__":
    main(sys.argv[1])
