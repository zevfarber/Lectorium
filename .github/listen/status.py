#!/usr/bin/env python3
"""Summarize the listening sweep: where every text in the library stands.

Reads stories.json and the clip trees from the main checkout (cwd) and the sweep results
(<results>/clips/*.json), and writes <results>/status.json and <results>/STATUS.md.

Each text falls in one group:
  listened      — a Whisper language; reports clips checked / total and clips over the flag line
  phoneme       — voiced through IPA-pinned SSML; waits for the phoneme listener (not built yet)
  no-listener   — voiced, but no machine listener exists for the language
  no-audio      — not voiced yet

FLAG is provisional: the real line per language is set after the first results are read.
Usage: python3 .github/listen/status.py ../results
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sweep import LANG, clip_blobs  # noqa: E402

FLAG = 0.15
MIN_UNITS = 10          # clips shorter than this are not judged: the listener mishears very short phrases
# Languages in the sweep whose listener cannot judge the voice (Sanskrit read by the Kannada voice: 45% of
# clips flagged, 2026-12-01). Their texts are treated like the ancient languages: offered with a note.
EAR_LANGS = {"Sanskrit"}
PHONEME = {"Ancient Greek", "Latin", "Old English", "Akkadian (Old Babylonian)"}


_ap = os.path.join(os.path.dirname(os.path.abspath(__file__)), "accepted.json")
ACCEPTED = {k: v for k, v in (json.load(open(_ap, encoding="utf-8")) if os.path.exists(_ap) else {}).items() if isinstance(v, dict)}


def main():
    rdir = sys.argv[1]
    lib = json.load(open("stories.json", encoding="utf-8"))["stories"]
    off = set(json.load(open("audio/_off.json", encoding="utf-8")).get("ids", []))
    blobs = clip_blobs()
    texts, langs = [], {}
    for e in lib:
        sid, ln = e["id"], e.get("language") or "?"
        cur = blobs.get(sid, {})
        row = {"id": sid, "language": ln, "clips": len(cur)}
        if not cur:
            row["group"] = "no-audio"
        elif sid in off:
            row["group"] = "audio-switched-off"
        elif ln in LANG:
            row["group"] = "listened"
            p = os.path.join(rdir, "clips", sid + ".json")
            got = json.load(open(p, encoding="utf-8"))["clips"] if os.path.exists(p) else {}
            fresh = [r for i, r in got.items() if cur.get(int(i)) == r.get("blob")]
            ok_by_ear = {i for i, a in ACCEPTED.get(sid, {}).items() if cur.get(int(i)) == a.get("blob")}
            errs = [r["err"] for i, r in got.items() if cur.get(int(i)) == r.get("blob") and "err" in r
                    and r.get("n", 0) >= MIN_UNITS and i not in ok_by_ear]
            row.update({"checked": len(fresh), "flagged": sum(x > FLAG for x in errs),
                        "broken": sum(1 for r in fresh if "error" in r),
                        "worst": max(errs) if errs else None,
                        "mean": round(sum(errs) / len(errs), 3) if errs else None})
            row["done"] = row["checked"] == row["clips"]
        elif ln in PHONEME:
            row["group"] = "phoneme"
        else:
            row["group"] = "no-listener"
        texts.append(row)
        L = langs.setdefault(ln, {"texts": 0, "clips": 0, "checked": 0, "flagged": 0, "texts_done": 0, "texts_clean": 0,
                                  "groups": []})
        if row["group"] not in L["groups"]:
            L["groups"].append(row["group"])
        L["texts"] += 1; L["clips"] += row["clips"]
        if row["group"] == "listened":
            L["checked"] += row["checked"]; L["flagged"] += row["flagged"]
            L["texts_done"] += row["done"]; L["texts_clean"] += row["done"] and row["flagged"] == 0 and row["broken"] == 0
    # offer.json — what the reader's preview mode shows for each text:
    #   ok   audio checked by machine, nothing flagged        -> open
    #   ear  voiced, but no machine can check the language    -> open, with a note asking for reports
    #   soon not voiced, audio switched off, not yet checked, or a clip flagged -> listed as forthcoming
    offer = {}
    for r in texts:
        g = r["group"]
        if g in ("phoneme", "no-listener") or (g == "listened" and r["language"] in EAR_LANGS):
            offer[r["id"]] = "ear"
        elif g == "listened" and r.get("done") and not r["flagged"] and not r["broken"]:
            offer[r["id"]] = "ok"
        else:
            offer[r["id"]] = "soon"
    json.dump({"texts": offer}, open(os.path.join(rdir, "offer.json"), "w", encoding="utf-8"), ensure_ascii=False,
              separators=(",", ":"))
    json.dump({"flag_line": FLAG, "languages": langs, "texts": texts}, open(os.path.join(rdir, "status.json"), "w",
              encoding="utf-8"), ensure_ascii=False, indent=0)
    md = ["# Listening sweep — status", "", "Provisional flag line: a clip is flagged when more than %d%% of its letters (Chinese: syllables) are heard differently." % (FLAG * 100), "",
          "| Language | Group | Texts | Clips | Checked | Flagged | Texts finished | …with no flag |", "|---|---|---|---|---|---|---|---|"]
    for ln, L in sorted(langs.items(), key=lambda kv: -kv[1]["clips"]):
        md.append("| %s | %s | %d | %d | %d | %d | %d | %d |" % (ln, ", ".join(sorted(L["groups"])), L["texts"], L["clips"], L["checked"], L["flagged"],
                                                              L["texts_done"], L["texts_clean"]))
    open(os.path.join(rdir, "STATUS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
