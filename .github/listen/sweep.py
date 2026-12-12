#!/usr/bin/env python3
"""Library-wide listening sweep (started 2026-11-29).

Zev's rule: a text is offered to readers only once its audio has passed the listening check; until
then it is shown as forthcoming. This script works through every prepared sentence clip in the
library, one shard of the stories at a time, and records what Whisper large-v3 heard against what
the voice was asked to say. It never changes the site: results go to the `listen-results` branch.

Identity of a clip = its git blob id. A clip that is re-made gets a new blob id and is checked again
on the next sweep, so the same workflow keeps checking new and re-made clips for good.

Covered here: languages Whisper can transcribe (LISTENED below). Texts voiced through IPA-pinned
SSML (Greek, Latin, Old English, Akkadian) need a phoneme listener and are left for that; texts in
languages with no listener at all are reported as such by status.py.

Usage (from the repo root of a blobless, sparse checkout of main):
  python3 .github/listen/sweep.py --shard 0 --shards 10 --results ../results --minutes 320
Optional .github/listen/sweep-request.json: {"only": [ids], "max_per_story": n, "minutes": m}
"""
import argparse, hashlib, json, os, subprocess, sys, time, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from listen_check import units as lc_units, error_rate, spoken_text  # noqa: E402

# Priority order: the texts most likely to be offered first (modern languages, Hebrew, Chinese),
# then the large Arabic Nights, then the languages read by a borrowed voice.
LISTENED = [
    ("Hebrew", "he"), ("French", "fr"), ("German", "de"), ("Korean", "ko"),
    ("Classical Chinese", "zh"), ("Old East Slavic", "ru"), ("Russian", "ru"), ("Arabic", "ar"),
    ("Sanskrit", "sa"),
]
# Tried and dropped 2026-11-29: Ge'ez read by the Amharic voice — Whisper's Amharic writes long runs of
# invented syllables for every clip (trial errors 89%–660%), so it cannot judge the clips at all.
LANG = dict(LISTENED)
ORDER = {name: k for k, (name, _) in enumerate(LISTENED)}

RU_OLD = str.maketrans({"ѣ": "е", "і": "и", "ї": "и", "ѳ": "ф", "ѵ": "и", "ъ": None, "ё": "е", "ѧ": "я",
                        "ѫ": "у", "ѩ": "я", "ѭ": "ю", "ѡ": "о", "ѯ": "кс", "ѱ": "пс", "ꙋ": "у", "ѹ": "у"})


def units(text, lang):
    """What is compared. Hebrew, Arabic, Chinese as in listen_check; other scripts letter by letter."""
    if lang in ("he", "ar", "zh"):
        return lc_units(text, lang)
    t = text.lower()
    if lang == "de":
        t = t.replace("ß", "ss")
    if lang == "ru":
        t = t.translate(RU_OLD)
    t = unicodedata.normalize("NFD", t)
    out = []
    for ch in t:
        cat = unicodedata.category(ch)
        if cat == "Mn" and lang in ("de", "fr", "ru"):
            continue            # accents: recognizers and old spellings differ on them
        if cat[0] in "LM":
            out.append(ch)
    return out


def shard_of(sid, n):
    return int(hashlib.sha1(sid.encode()).hexdigest(), 16) % n


def clip_blobs():
    """{story_id: {index: blob}} for sentence clips at HEAD, from trees only (no clip is downloaded)."""
    r = subprocess.run(["git", "ls-tree", "-r", "HEAD", "--", "audio/"], capture_output=True, text=True, check=True)
    out = {}
    for line in r.stdout.splitlines():
        meta, path = line.split("\t", 1)
        parts = path.split("/")
        if len(parts) == 3 and parts[2].endswith(".mp3") and parts[2][:-4].isdigit():
            out.setdefault(parts[1], {})[int(parts[2][:-4])] = meta.split()[2]
    return out


def push_results(results_dir, msg):
    g = ["git", "-C", results_dir]
    subprocess.run(g + ["add", "-A"], check=True)
    if subprocess.run(g + ["diff", "--cached", "--quiet"]).returncode == 0:
        return
    subprocess.run(g + ["commit", "-q", "-m", msg], check=True)
    for attempt in range(6):
        if subprocess.run(g + ["push", "-q", "origin", "HEAD:listen-results"]).returncode == 0:
            return
        time.sleep(3 + 4 * attempt)
        subprocess.run(g + ["pull", "-q", "--rebase", "origin", "listen-results"])
    print("WARNING: could not push results", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, required=True)
    ap.add_argument("--shards", type=int, required=True)
    ap.add_argument("--results", required=True)
    ap.add_argument("--minutes", type=float, default=320)
    a = ap.parse_args()
    req = {}
    if os.path.exists(".github/listen/sweep-request.json"):
        req = json.load(open(".github/listen/sweep-request.json", encoding="utf-8"))
    minutes = float(req.get("minutes", a.minutes))
    only = set(req.get("only") or [])
    max_per = req.get("max_per_story")
    deadline = time.time() + minutes * 60
    rdir = os.path.join(a.results, "clips")
    os.makedirs(rdir, exist_ok=True)

    lib = json.load(open("stories.json", encoding="utf-8"))["stories"]
    off = set(json.load(open("audio/_off.json", encoding="utf-8")).get("ids", [])) if os.path.exists("audio/_off.json") else set()
    blobs = clip_blobs()
    todo = []
    for pos, e in enumerate(lib):
        sid, lang_name = e["id"], e.get("language")
        if lang_name not in LANG or sid in off or sid not in blobs:
            continue
        if only and sid not in only:
            continue
        if shard_of(sid, a.shards) != a.shard:
            continue
        todo.append((ORDER[lang_name], pos, sid, LANG[lang_name]))
    todo.sort()
    print("shard %d/%d: %d stories assigned" % (a.shard, a.shards, len(todo)), flush=True)
    if not todo:
        return

    from faster_whisper import WhisperModel
    t0 = time.time()
    model = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    print("whisper large-v3 loaded in %.0fs" % (time.time() - t0), flush=True)

    done_clips, last_push = 0, time.time()
    for _, _, sid, lang in todo:
        if time.time() > deadline:
            break
        rpath = os.path.join(rdir, sid + ".json")
        res = json.load(open(rpath, encoding="utf-8")) if os.path.exists(rpath) else {"story": sid, "lang": lang, "clips": {}}
        want = sorted(i for i, b in blobs[sid].items() if res["clips"].get(str(i), {}).get("blob") != b)
        if max_per:
            want = want[:max_per]
        if not want:
            continue
        subprocess.run(["git", "sparse-checkout", "add", "/audio/%s/*.mp3" % sid, "/audio/%s/texts.json" % sid,
                        "/audio/%s/voice.txt" % sid], check=True, capture_output=True)
        story = json.load(open(sid + ".json", encoding="utf-8"))
        tpath = "audio/%s/texts.json" % sid
        given = json.load(open(tpath, encoding="utf-8")) if os.path.exists(tpath) else {}
        vpath = "audio/%s/voice.txt" % sid
        voice = open(vpath).read().strip() if os.path.exists(vpath) else ""
        for i in want:
            if time.time() > deadline:
                break
            said = given.get(str(i))
            if said and said.lstrip().startswith("{"):   # a request with custom pronunciations: its "text" is what is read
                try:
                    said = json.loads(said).get("text") or said
                except ValueError:
                    pass
            if not said and i < len(story["sentences"]):
                said = spoken_text(story["sentences"][i])
            row = {"blob": blobs[sid][i], "voice": voice, "said": said or "", "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            if not said or "<speak" in said:
                row["skipped"] = "pinned-ssml" if said else "no-text"
            else:
                path = "audio/%s/%d.mp3" % (sid, i)
                try:
                    segs, _ = model.transcribe(path, language=lang, beam_size=5, vad_filter=False,
                                               condition_on_previous_text=False)
                    heard = " ".join(s.text for s in segs).strip()
                    ref = units(said, lang)
                    row.update({"heard": heard, "n": len(ref), "err": round(error_rate(ref, units(heard, lang)), 3)})
                except Exception as ex:   # a damaged clip is itself a finding
                    row["error"] = str(ex)[:300]
            res["clips"][str(i)] = row
            done_clips += 1
            print("%s %d %s" % (sid, i, row.get("err", row.get("skipped", row.get("error")))), flush=True)
        json.dump(res, open(rpath, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
        if time.time() - last_push > 40 * 60:
            push_results(a.results, "sweep shard %d: checkpoint" % a.shard)
            last_push = time.time()
    push_results(a.results, "sweep shard %d: %d clips" % (a.shard, done_clips))
    print("shard %d done: %d clips this run" % (a.shard, done_clips), flush=True)


if __name__ == "__main__":
    main()
