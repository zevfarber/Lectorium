#!/usr/bin/env python3
"""Run 3 source fetcher (runs on the GitHub runner, which has open internet; Claude sessions do not).

Reads .github/pipeline/run3/fetch-requests.json: a list of
  {"url": ..., "dest": "<repo-relative path>", "note": "..."}
and downloads every entry whose dest does not exist yet. Writes a log of what happened to
.github/pipeline/run3/fetch-log.json (url, dest, status, bytes, sha256, error). Never overwrites a
file that exists (delete it in a commit to re-fetch). Files over 95 MB are refused (GitHub limit).

Rolling fetch (2026-12-09): a work too long to hold all its scan pages at once (the Śiva Purāṇa, the Rāmāyaṇa) has
.github/pipeline/<work>/rolling-fetch.json:
  {"ahead": 12, "url": "https://archive.org/download/{item}/page/n{leaf}.jpg",
   "dest": ".github/pipeline/<work>/source/pages/{item_dir}n{leaf:04d}.jpg", "item": "<default archive.org item>"}
and the pages of the next `ahead` unpublished parts in parts.json (each part's "leaves": "a–b" — or the field named by "field" — and optional "item") are
fetched; so pages arrive a few parts before the run needs them and the repository grows with the work, not all at
once. The workflow also runs on a schedule for this. A run stops starting new downloads after BUDGET seconds.
"""
import glob, hashlib, json, os, sys, time, urllib.request, urllib.error

REQ = ".github/pipeline/run3/fetch-requests.json"
LOG = ".github/pipeline/run3/fetch-log.json"
UA = "LectoriumArchiver/1.0 (https://zevfarber.github.io/Lectorium/; public-domain source archiving)"
MAX = 95 * 1024 * 1024
BUDGET = int(os.environ.get("FETCH_BUDGET", "2700"))      # seconds; the job has 60 minutes
T0 = time.time()


def get(url, tries=3):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as r:
                data = r.read(MAX + 1)
                return r.status, data
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (403, 404, 410):
                return e.code, b""
        except Exception as e:
            last = e
        time.sleep(5 * (k + 1))
    raise RuntimeError(str(last))


def rolling():
    """The requests implied by every work's rolling-fetch.json (see the docstring)."""
    out = []
    for spec_path in sorted(glob.glob(".github/pipeline/*/rolling-fetch.json")):
        spec = json.load(open(spec_path, encoding="utf-8"))
        parts = json.load(open(os.path.join(os.path.dirname(spec_path), "parts.json"), encoding="utf-8"))["parts"]
        field = spec.get("field", "leaves")                      # the part's page range: "a–b"
        todo = [p for p in parts if p.get("status") not in ("published",) and p.get(field)][: int(spec.get("ahead", 12))]
        for p in todo:
            a, b = (int(x) for x in p[field].replace("-", "–").split("–"))
            item = p.get("item") or spec["item"]
            item_dir = (item + "/") if spec.get("per_item_dirs") else ""
            for leaf in range(a, b + 1, int(spec.get("step", 1))):   # step 2: only every second page (facing translation)
                out.append({"url": spec["url"].format(item=item, leaf=leaf),
                            "dest": spec["dest"].format(item=item, item_dir=item_dir, leaf=leaf),
                            "note": f"rolling fetch for {p['id']}"})
    return out


def main():
    reqs = json.load(open(REQ, encoding="utf-8")) + rolling()
    log = json.load(open(LOG, encoding="utf-8")) if os.path.exists(LOG) else []
    done = 0
    for r in reqs:
        dest = r["dest"]
        if os.path.exists(dest):
            continue
        if time.time() - T0 > BUDGET:
            print("time budget spent; the rest waits for the next run")
            break
        ent = {"url": r["url"], "dest": dest, "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        try:
            st, data = get(r["url"])
            ent["status"] = st
            if st == 200 and data and len(data) <= MAX:
                os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
                open(dest, "wb").write(data)
                ent["bytes"] = len(data)
                ent["sha256"] = hashlib.sha256(data).hexdigest()
                done += 1
            elif len(data) > MAX:
                ent["error"] = "too large"
        except Exception as e:
            ent["error"] = str(e)[:300]
        print(json.dumps(ent, ensure_ascii=False))
        log.append(ent)
        time.sleep(1)
    json.dump(log, open(LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"fetched {done} file(s)")


if __name__ == "__main__":
    main()
