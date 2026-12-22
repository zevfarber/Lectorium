"""Write STATUS.md: what is finished, what is being produced, and what is waiting.

Generated from the repository itself (stories.json, the queue files, each work's parts.json,
DONE and BLOCKED files, and the Nights log), so it cannot drift from what is live. Anyone
asked "what's done / what's left" reads STATUS.md instead of notes or old plans
(Zev, 2026-12-09: finished texts kept being reported as pending from stale notes).

Run from the repository root:  python3 .github/scripts/build_status.py
"""
import datetime, json, os, re

import check_sources

PIPE = ".github/pipeline"
QUEUES = [("Text pipeline", "queue.txt"), ("Run 3", "queue-run3.txt"), ("Run 4", "queue-run4.txt")]
NOT_A_WORK = {"run3", "nights", "audio-pilot"}
# Works published only in part, with no production folder or run to finish them (workEn -> why).
PARTIAL = {"The Tale of Aqhat": "one excerpt published; the rest waits for a usable edition of the tablets"}


def read_queue(fn):
    path = os.path.join(PIPE, fn)
    if not os.path.exists(path):
        return []
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if line:
            out.append(line)
    return out


def load_parts(name):
    pj = os.path.join(PIPE, name, "parts.json")
    if not os.path.exists(pj):
        return []
    j = json.load(open(pj, encoding="utf-8"))
    parts = j.get("parts", []) if isinstance(j, dict) else j
    return [p for p in parts if isinstance(p, dict) and p.get("id")]


def blocked_lines(name):
    path = os.path.join(PIPE, name, "BLOCKED")
    if not os.path.exists(path):
        return []
    return [l.strip() for l in open(path, encoding="utf-8") if l.strip()]


def work_info(name, stories):
    """published, planned, title, done, blocked for one production folder."""
    parts = load_parts(name)
    planned = {p["id"] for p in parts}
    mine = [s for s in stories if s["id"] in planned or s["id"].startswith(name + "-") or s["id"] == name]
    title = None
    titles = []
    for s in mine:
        if s.get("workEn") and s["workEn"] not in titles:
            titles.append(s["workEn"])
    if titles:
        title = titles[0]
    else:
        wj = os.path.join(PIPE, name, "work.json")
        if os.path.exists(wj):
            try:
                title = json.load(open(wj, encoding="utf-8")).get("workEn")
            except Exception:
                title = None
        plan = os.path.join(PIPE, name, "plan.md")
        if not title and os.path.exists(plan):
            first = open(plan, encoding="utf-8").readline().strip()
            if first.startswith("# "):
                title = re.split(r" [—–-] ", first[2:].strip())[0]
    published_ids = {s["id"] for s in stories if s.get("workEn") in titles} | {s["id"] for s in mine}
    total = len(planned | published_ids) if planned else None
    return {
        "name": name,
        "title": " + ".join(titles) if len(titles) > 1 else (title or name),
        "published": len(published_ids),
        "planned": total,
        "done": os.path.exists(os.path.join(PIPE, name, "DONE")),
        "blocked": blocked_lines(name),
    }


def count(w):
    if w["planned"]:
        return f'{w["published"]} of {w["planned"]} parts published'
    return f'{w["published"]} parts published'


def nights_line(stories):
    n = sum(1 for s in stories if re.fullmatch(r"nights-\d+", s["id"]))
    done = os.path.exists(os.path.join(PIPE, "nights", "DONE"))
    last = ""
    log = os.path.join(PIPE, "nights", "LOG.md")
    if os.path.exists(log):
        lines = [l.strip() for l in open(log, encoding="utf-8") if l.strip()]
        if lines:
            last = lines[-1][:160]
    state = "FINISHED" if done else "in progress"
    return f"- **The Thousand and One Nights** — {state}: {n} nights published. Last log line: {last}"


def main():
    stories = json.load(open("stories.json", encoding="utf-8"))["stories"]
    md = []
    md.append("# Lectorium — what is finished and what is left")
    md.append("")
    md.append("Generated from the repository by `.github/scripts/build_status.py` on every change to the "
              "library or a production folder. **This file is the status. Do not report status from notes, "
              "old plans, memory or scheduled-task prompts; read this file (or re-run the script).**")
    md.append("")
    md.append("Counting rule: a work is finished when its production folder has a `DONE` file, or when it "
              "has no production folder at all. Parts listed under \"set aside\" are in the work's `BLOCKED` "
              "file and wait for a decision; the queue moves past them.")
    md.append("")

    seen = set()
    for label, fn in QUEUES:
        names = read_queue(fn)
        md.append(f"## {label} (`{fn}`)")
        md.append("")
        current_marked = False
        for name in names:
            if not os.path.isdir(os.path.join(PIPE, name)):
                md.append(f"- `{name}` — no production folder (queue entry has nothing to run)")
                continue
            seen.add(name)
            w = work_info(name, stories)
            if w["done"]:
                state = "FINISHED"
            elif check_sources.work_problems(name):
                state = "ON HOLD, source record (see below)"
            elif not current_marked:
                state = "WORKING NOW"
                current_marked = True
            else:
                state = "waiting in line"
            md.append(f'- **{w["title"]}** (`{name}`) — {state}: {count(w)}')
            for b in w["blocked"]:
                md.append(f"  - set aside: {b}")
        if not current_marked:
            md.append("- *Nothing left on this queue: the run is idle.*")
        md.append("")

    md.append("## The Nights run")
    md.append("")
    md.append(nights_line(stories))
    md.append("")

    others = []
    for name in sorted(os.listdir(PIPE)):
        if name in seen or name in NOT_A_WORK or not os.path.isdir(os.path.join(PIPE, name)):
            continue
        w = work_info(name, stories)
        if w["done"]:
            continue
        others.append(w)
    has_partial = any(s.get("workEn") in PARTIAL for s in stories)
    md.append("## Not on any queue, not finished")
    md.append("")
    md.append("Production folders with no `DONE` file that no scheduled run is working through "
              "(being set up, worked on in an attended session, or paused).")
    md.append("")
    if others or has_partial:
        for w in others:
            md.append(f'- **{w["title"]}** (`{w["name"]}`) — {count(w)}')
            for b in w["blocked"]:
                md.append(f"  - set aside: {b}")
    else:
        md.append("- *None.*")
    for t, why in PARTIAL.items():
        n = sum(1 for s in stories if s.get("workEn") == t)
        if n:
            md.append(f"- **{t}** — {n} part(s) published; {why}")
    md.append("")

    unfinished_titles = set(PARTIAL)
    for label, fn in QUEUES:
        for name in read_queue(fn):
            if os.path.isdir(os.path.join(PIPE, name)):
                w = work_info(name, stories)
                if not w["done"]:
                    unfinished_titles.update(w["title"].split(" + "))
    for w in others:
        unfinished_titles.update(w["title"].split(" + "))
    if not os.path.exists(os.path.join(PIPE, "nights", "DONE")):
        unfinished_titles.add("The Thousand and One Nights")

    by_work = {}
    for s in stories:
        t = s.get("workEn") or s.get("titleEn") or s["id"]
        if t in unfinished_titles:
            continue
        key = (s.get("language") or "?", t)
        by_work[key] = by_work.get(key, 0) + 1
    # Every work needs a plain background intro in works.json (owner, 2026-12-17): what the work is,
    # its tradition or religion, roughly when it was written, what it is about. A new work's first
    # publication should add one; until it does, it is listed here.
    try:
        intros = json.load(open("works.json", encoding="utf-8")).get("works", {})
    except (OSError, ValueError):
        intros = {}
    no_intro = sorted({s.get("workEn") for s in stories if s.get("workEn") and not (intros.get(s.get("workEn")) or {}).get("intro")})
    md.append("## Works missing a background intro")
    md.append("")
    md.append("Each work needs an entry in `works.json` (see `.github/pipeline/README.md`, \"Background intro\").")
    md.append("")
    md.extend([f"- **{t}**" for t in no_intro] or ["- *None.*"])
    md.append("")

    md.append("## Source record problems")
    md.append("")
    md.append("Texts whose edition or digital file is not recorded or may not be used commercially "
              "(`.github/pipeline/text-sources.json`; see the pipeline README, \"Source records\"). Parts that were "
              "live when the problem was found stay up until the owner decides; new parts are withheld.")
    md.append("")
    rows = {}
    for s, why, live in check_sources.refused():
        rows.setdefault((s.get("workEn") or s["id"], why[0]), [0, 0])[0 if live else 1] += 1
    md.extend([f"- **{t}** — {live} part(s) live, {held} withheld: {why}" for (t, why), (live, held) in sorted(rows.items())]
              or ["- *None.*"])
    md.append("")

    md.append("## Finished and live")
    md.append("")
    md.append("Every other work in the library (`stories.json`), with its number of published parts.")
    md.append("")
    md.append("| Language | Work | Parts |")
    md.append("|---|---|---|")
    for (lang, t), n in sorted(by_work.items()):
        md.append(f"| {lang} | {t} | {n} |")
    md.append("")

    body = "\n".join(md) + "\n"
    old = open("STATUS.md", encoding="utf-8").read() if os.path.exists("STATUS.md") else ""
    old_body = re.sub(r"\n\n_Last changed: .*?_\n", "\n", old)
    if old_body == body:
        print("STATUS.md unchanged")
        return
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out = body.replace("\n\nCounting rule", f"\n\n_Last changed: {stamp}_\n\nCounting rule", 1)
    open("STATUS.md", "w", encoding="utf-8").write(out)
    print("STATUS.md written")


if __name__ == "__main__":
    main()
