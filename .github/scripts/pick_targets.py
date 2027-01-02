#!/usr/bin/env python3
"""Decide which story ids this run should build audio for.

Sources, in priority order:
  1. workflow_dispatch input `id` (a story id or <id>.json filename).
  2. Root-level *.json files changed in the push that are audio-bearing stories.

A file counts as an audio-bearing story when it is a root-level JSON with a
non-empty `sentences` array, an `id`, and a `langCode` we have a voice for.
Glossaries, stories.json, and non-Latin-TTS texts are skipped.

Writes `ids=<space separated>` to $GITHUB_OUTPUT.
"""
import json, os, subprocess, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wordre import sent_tokens

VOICE_LANGS = {"de-DE", "fr-FR", "zh-CN", "ar-XA", "he-IL", "ko-KR", "ru-RU"}   # keep in sync with build_audio.py VOICES
VOICE_LANGUAGES = {"Sanskrit", "Ge'ez (Classical Ethiopic)", "Old Spanish", "Ugaritic"}   # keep in sync with build_audio.py LANGUAGE_VOICES (by "language", langCode null)
# Languages read by a carrier voice under IPA pins (build_pinned.py PINNED). A language goes in
# PINNED_AUTO once its pilot reading is approved; before that only an explicit dispatch builds it.
PINNED_AUTO = {"Ancient Greek",     # approved by ear 2026-10-04 (WaveNet voice)
               "Latin",             # approved by ear 2026-10-04 (audio-pilot/latin.html, Voice A)
               "Old East Slavic",   # the proem's hand method (July 2026), automatic from 2026-10-04
               "Akkadian (Old Babylonian)",   # German carrier chosen by ear 2026-10-11 (Hammurabi)
               "Old English",       # American English carrier chosen by ear 2026-10-12 (Beowulf, Voice B)
               "Old Norse",         # German carrier chosen by ear July 2026 (Hávamál), automatic from 2026-12-23
               "Luwian",            # German carrier by phoneme check 2026-12-09 (Azatiwada, 91%)
               "Syriac",            # German carrier by phoneme check 2027-01-02 (Paradise of the Fathers, 76%)
               "Old Persian"}       # German carrier by phoneme check 2026-12-15 (Behistun, 82%; Gemini gave no audio)
# Classical Tibetan (Bardo) is NOT automatic: Zev switched it to the Gemini voice on 2026-12-08, an hour after
# choosing the German carrier (tibetan_g2p.py stays in build_pinned.PINNED for a dispatch by id only).
_DISPATCH_OK = set()
# Read by the Gemini voice (build_gemini.py LANGUAGES; keep in sync), chosen by phoneme check and Zev 2026-12-08.
GEMINI_LANGUAGES = {"Arcado-Cypriot Greek", "Classical K'iche'", 'Classical Tibetan', 'Hittite', 'Middle Egyptian', 'Middle Mongol', 'Middle Persian (Pahlavi)', 'Middle Welsh', 'Pali', 'Sumerian'}   # Hittite by phoneme check 2026-12-08

# Order of the daily "missing" sweep (2026-10-04). Audio must stay inside Google's free monthly
# allowance, which holds only part of the backlog each month, so the sweep takes stories in the order
# Zev asked for them ("Odyssey first"); anything not listed comes after, alphabetically.
MISSING_PRIORITY = ["odyssey-", "slovo-", "aesop-"]
# Taken after everything else: the rest of the Ovid re-voicing (Zev's US$20 limit, 2026-12-23: new texts first).
MISSING_LAST = ("ovid-met-", "pyramus-thisbe")
# Works whose new parts are built the moment they are pushed, ahead of the sweep (Zev, 2026-10-04).
BUILD_ON_PUSH = ("odyssey-", "hammurabi-", "beowulf-")   # Hammurabi added 2026-10-11, Beowulf 2026-10-12


def _priority(sid):
    if sid.startswith(MISSING_LAST):
        return len(MISSING_PRIORITY) + 1
    return next((n for n, p in enumerate(MISSING_PRIORITY) if sid.startswith(p)), len(MISSING_PRIORITY))


# Re-voicing after a change to a language's pins (2026-12-06: Greek short e, Zev's yes). The daily sweep also
# takes up to REVOICE_PER_RUN stories of these works whose recorded clip texts differ from what the pins give
# now; build_pinned.py re-makes only the changed clips, within the monthly budget and the daily pace. Empty the
# list once the sweep reports none stale.
REVOICE = ()   # paused 2026-12-23 for the US$20 limit; was ("odyssey-", "aesop-")
REVOICE_PER_RUN = 30


def pinned_stale(limit):
    """Stories of REVOICE works with audio whose texts.json no longer matches the current pins."""
    if not REVOICE:
        return []
    try:
        import build_pinned as BP
    except Exception as e:  # noqa: BLE001
        print("re-voice check skipped:", e)
        return []
    out, mods = [], {}
    for f in sorted(os.listdir("."), key=lambda x: _order(x[:-5])):
        if not (f.endswith(".json") and f.startswith(REVOICE)):
            continue
        sid = f[:-5]
        tf = os.path.join("audio", sid, "texts.json")
        if not os.path.exists(tf):
            continue
        try:
            story = json.load(open(f, encoding="utf-8"))
            cfg = BP.PINNED[story["language"]]
            G = mods.setdefault(cfg["module"], __import__(cfg["module"]))
            prev = json.load(open(tf, encoding="utf-8"))
            if any(prev.get(str(i)) != BP._key(BP.sentence_input(s, G, cfg)) for i, s in enumerate(story["sentences"])):
                out.append(sid)
        except Exception as e:  # noqa: BLE001
            print("re-voice check failed for %s: %s" % (sid, e))
        if len(out) >= limit:
            break
    print("re-voice: %d stale story/ies taken this run%s" % (len(out), " (more wait)" if len(out) >= limit else ""))
    return out


def _order(sid):
    """Sort key: priority group, then id — except that Beowulf goes in poem order (the prologue first;
    by id alone it would sort after fitt 43)."""
    return (_priority(sid), "beowulf-fitt-00" if sid == "beowulf-prologue" else sid)


def _pinned_new(path, sid):
    """A pinned-voice story with no audio yet: left to the daily sweep, so the monthly allowance is
    spent in priority order rather than on whatever was pushed first. Corrections to a story that
    already has audio are still rebuilt on push."""
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception:
        return False
    return (not d.get("langCode") and d.get("language") in PINNED_AUTO
            and not sid.startswith(BUILD_ON_PUSH)
            and not os.path.exists(os.path.join("audio", sid, "align.json")))


def story_id(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception:
        return None
    if not isinstance(d, dict):
        return None
    if not d.get("sentences"):
        return None
    if d.get("langCode") not in VOICE_LANGS:
        # Pinned-voice languages (build_pinned.py): picked on push, "missing" and the stale
        # check only once the language is in PINNED_AUTO; a dispatch by id always builds.
        if d.get("langCode") or d.get("language") not in (PINNED_AUTO | _DISPATCH_OK | VOICE_LANGUAGES | GEMINI_LANGUAGES):
            return None
    return d.get("id") or None


def changed_root_jsons():
    before = os.environ.get("BEFORE_SHA", "").strip()
    if before and set(before) != {"0"}:
        range_args = [before, "HEAD"]
    else:
        # new branch / no usable before-sha: fall back to the last commit
        range_args = ["HEAD~1", "HEAD"]
    try:
        out = subprocess.run(
            ["git", "diff", "--name-only", *range_args],
            capture_output=True, text=True, check=True,
        ).stdout
    except Exception:
        return []
    return [f for f in out.split() if "/" not in f and f.endswith(".json")]


# Backfilling a missing baseline re-runs alignment for the whole story, which is expensive.
# Every story in the library lacks one right now, so an uncapped sweep would try to re-align the
# entire corpus in a single job. Backfill a few per run instead: it converges over a handful of
# pushes and no run is ever large.
BASELINE_BACKFILL_PER_RUN = 4
# 2026-12-08 (Zev: voice the whole library in about two weeks, inside the December cap): the sweep runs
# four times a day instead of once. The daily pace in build_pinned.py, not these counts, is what limits
# spending; these only bound one run's length (about 2 minutes a long story) well under the 6-hour limit.
MISSING_PER_RUN = 40   # pinned stories with no audio, per sweep
PLAIN_PER_RUN = 60     # build_audio.py stories with no audio (Nights etc.), per sweep
CHIRP_PER_RUN = 20     # of those, in a Chirp voice: free but only 1M characters a month, so they must not fill the run
GREEK_ALONGSIDE = 10   # of those, kept for Greek stories further down the order (see main)
BEOWULF_ALONGSIDE = 3  # Beowulf parts without audio ride along every sweep, in poem order (2026-10-12)


def stale_alignment():
    """Story ids whose shipped align.json no longer has one timing per words-model unit.

    Word counts change without any character changing — binding two characters into one
    tap-unit is invisible to every text-level check — so alignment has to be verified against
    the story itself, not inferred from a diff.
    """
    out, baseline = [], []
    for f in sorted(os.listdir(".")):
        if "/" in f or not f.endswith(".json"):
            continue
        sid = story_id(f)
        if not sid:
            continue
        adir = os.path.join("audio", sid)
        ap = os.path.join(adir, "align.json")
        if not os.path.exists(ap):
            continue
        # No texts.json means this story predates the text-cache and has no baseline. Establish
        # one NOW, while its clips and text are known to agree. If we wait until someone corrects
        # a line, the grandfathering in build_audio would record the NEW text against the OLD clip
        # and the correction would silently never be spoken.
        if not os.path.exists(os.path.join(adir, "texts.json")):
            baseline.append(sid)
            continue
        try:
            story = json.load(open(f, encoding="utf-8"))
            al = json.load(open(ap, encoding="utf-8"))
        except Exception:
            continue
        # Every story is checked, not only words-model ones: on 2026-09-20 the Arabic Nights
        # shipped with an empty timing list for every sentence, and a words-only check could
        # not see it. sent_tokens() is the reader's own splitter (wordre.py).
        for i, s in enumerate(story["sentences"]):
            want = len(sent_tokens(s))
            if len(al.get(str(i), [])) != want:
                print("stale alignment: %s sentence %d has %d timings for %d units"
                      % (sid, i, len(al.get(str(i), [])), want))
                out.append(sid)
                break

    # stale alignment is a live defect and always runs; baselines are housekeeping and are rationed
    take = baseline[:BASELINE_BACKFILL_PER_RUN]
    if baseline:
        print("audio text baseline missing for %d story/ies; backfilling %d this run: %s"
              % (len(baseline), len(take), " ".join(take)))
    return out + take


STALE_TEXT_PER_RUN = 40
STALE_TEXT_SKIP = set()   # languages left out while a text is being transcribed again


def _words_only(text):
    """The clip text without punctuation and spacing; letters, vowel signs and digits are kept."""
    return "".join(ch for ch in (text or "") if unicodedata.category(ch)[0] in "LMN")


def stale_text():
    """Story ids whose recorded clips say other words than the story does now.

    GitHub keeps one waiting run per queue, and a newer push cancels it. The newer run only looks at
    its own push, so the stories the cancelled run would have built were forgotten and kept the old
    reading (2026-12-22: corrected Nights 1-20 and several Upanishads). This compares every story
    build_audio.py voices with its audio/<id>/texts.json. Differences in punctuation alone are left.
    """
    import build_audio
    out = []
    for f in sorted(os.listdir(".")):
        if not f.endswith(".json"):
            continue
        sid = f[:-5]
        tp = os.path.join("audio", sid, "texts.json")
        if not os.path.exists(tp):
            continue
        try:
            story = json.load(open(f, encoding="utf-8"))
            lang, lc = story.get("language"), story.get("langCode")
            if lang in STALE_TEXT_SKIP or not (lc in VOICE_LANGS or (not lc and lang in VOICE_LANGUAGES)):
                continue
            prev = json.load(open(tp, encoding="utf-8"))
            build_audio.FROM_WORDS[0] = not lc and bool(build_audio.LANGUAGE_VOICES[lang].get("fromWords"))
            changed = sum(_words_only(prev.get(str(i))) != _words_only(build_audio.spoken_text(s))
                          for i, s in enumerate(story["sentences"]))
            if changed:
                out.append((changed, sid))
        except Exception as e:  # noqa: BLE001
            print("changed-text check failed for %s: %s" % (sid, e))
    # Works take turns, fewest changed sentences first within each, so a few corrections do not wait
    # behind a whole re-read work.
    turn, order = {}, []
    for changed, sid in sorted(out):
        work = sid.split("-")[0]
        turn[work] = turn.get(work, 0) + 1
        order.append((turn[work], changed, sid))
    out = [sid for _, _, sid in sorted(order)]
    take = out[:STALE_TEXT_PER_RUN]
    if out:
        print("clips older than the text: %d story/ies; re-voicing %d this run: %s"
              % (len(out), len(take), " ".join(take)))
    return take


DIVIDER_PER_RUN = 80   # stories per run re-voiced for the divider fix below (first batch of 25 took 14 minutes)


def spoken_divider():
    """Story ids whose recorded clips were made from text that still held a printed divider (*).

    2026-11-18: the Chirp 3 HD Arabic voice read the asterisk the Nights set between the halves of
    a verse line aloud, as invented syllables (found by the listening check, confirmed on 17 of 17
    clips). build_audio.spoken_text no longer passes it on, but a story is only re-voiced when it is
    built, and nothing else would pick these up. This finds every story whose audio/<id>/texts.json
    records a clip text containing an asterisk, a few per run; build_audio then re-makes only the
    sentences whose spoken text changed. Once all are done this returns nothing.
    """
    out = []
    for f in sorted(os.listdir(".")):
        if "/" in f or not f.endswith(".json"):
            continue
        sid = story_id(f)
        if not sid:
            continue
        tp = os.path.join("audio", sid, "texts.json")
        if not os.path.exists(tp):
            continue
        try:
            rec = open(tp, encoding="utf-8").read()
            # a clip text recorded as "" is a request to make that clip again (set by hand in
            # audio/<id>/texts.json; first used 2026-11-18 for long poems spoken in pieces)
            if "*" not in rec and not any(v == "" for v in json.loads(rec).values()):
                continue
            # only stories voiced by build_audio.py, whose spoken_text carries the fix
            if json.load(open(f, encoding="utf-8")).get("langCode") not in VOICE_LANGS:
                continue
        except Exception:
            continue
        out.append(sid)
    take = out[:DIVIDER_PER_RUN]
    if out:
        print("clips recorded with a spoken divider: %d story/ies; re-voicing %d this run: %s"
              % (len(out), len(take), " ".join(take)))
    return take


WORDCLIP_LANGUAGES = {"Ge'ez (Classical Ethiopic)"}   # keep in sync with "wordClips" in build_audio.py LANGUAGE_VOICES
WORDCLIPS_PER_RUN = 25


def word_clips_missing():
    """Story ids voiced before their language's voice was set to make word clips (Geʿez, 2026-11-20).

    Their sentence clips are good and stay; build_audio adds audio/<id>/w/ + words.json and re-aligns
    on those clips. A story already has them once words.json exists. Rationed per run; the rest
    follow on later runs (push or dispatch "wordclips"). Once all are done this returns nothing.
    """
    out = []
    for f in sorted(os.listdir(".")):
        if "/" in f or not f.endswith(".json"):
            continue
        sid = story_id(f)
        if not sid:
            continue
        adir = os.path.join("audio", sid)
        if not os.path.exists(os.path.join(adir, "align.json")) or os.path.exists(os.path.join(adir, "words.json")):
            continue
        try:
            if json.load(open(f, encoding="utf-8")).get("language") not in WORDCLIP_LANGUAGES:
                continue
        except Exception:
            continue
        out.append(sid)
    take = out[:WORDCLIPS_PER_RUN]
    if out:
        print("stories without word clips: %d; voicing words for %d this run: %s"
              % (len(out), len(take), " ".join(take)))
    return take


def missing_audio():
    """Every audio-bearing root story that has no clips at all.

    WHY THIS MODE EXISTS. The push trigger only ever sees the stories changed in
    one push, and `stale_alignment` only looks at stories that ALREADY have an
    align.json. A batch whose clips were built and then lost is therefore
    unreachable by both: the story files sit on main, unchanged, and nothing will
    pick them up again. That is exactly what happened on 17 Aug 2026 — run #89
    synthesized all 47 tales of the P5-P10 landing, 2h 3m of paid TTS, and lost
    the lot when its push was rejected non-fast-forward. Before this mode the only
    remedy was one workflow_dispatch per tale, forty-seven times.

    Dispatch with id = "missing" to rebuild everything that has no audio.
    """
    out = []
    # texts whose audio is switched off (audio/_off.json) need voicing again, in the same order as the rest
    try:
        off = set(json.load(open(os.path.join("audio", "_off.json"), encoding="utf-8")).get("ids", []))
    except Exception:
        off = set()
    for f in sorted(os.listdir(".")):
        if "/" in f or not f.endswith(".json"):
            continue
        sid = story_id(f)
        if not sid:
            continue
        if not os.path.exists(os.path.join("audio", sid, "align.json")) or sid in off:
            out.append(sid)
            try:
                d = json.load(open(f, encoding="utf-8"))
                if d.get("langCode") in VOICE_LANGS or (not d.get("langCode") and d.get("language") in VOICE_LANGUAGES):
                    _PLAIN.add(sid)
                    if d.get("langCode") not in (None, "", "he-IL") or d.get("language") in ("Old Spanish", "Ugaritic"):
                        _CHIRP.add(sid)
                elif d.get("language") in GEMINI_LANGUAGES and not _gemini_on():
                    out.pop()        # build_gemini.py is switched off: it would only hold a place in the run
            except Exception:
                pass
    # Stories voiced by build_audio.py (Chirp and the other per-language voices) go first (2026-12-08):
    # they are small, quick and are not paced. Nights 210-254 sat unvoiced for a week behind the whole
    # pinned backlog (they were skipped at November's cap, and the sweep only ever reached "aeneid-").
    return sorted(out, key=lambda x: (x not in _PLAIN, _order(x)))


def _gemini_on():
    import build_gemini
    return build_gemini.ENABLED


_CHIRP = set()   # of _PLAIN, the ones read by a Chirp voice
_PLAIN = set()   # filled by missing_audio's story_id calls: ids voiced by build_audio.py, not pinned


def main():
    ids = []
    dispatch = os.environ.get("DISPATCH_ID", "").strip()
    if dispatch.lower().startswith("missing:"):
        # "missing:<prefix>" (2026-10-12): every story of one work with no audio yet, in order —
        # e.g. "missing:beowulf-" voices the published fitts in poem order until the budget stops it.
        _DISPATCH_OK.update(PINNED_AUTO)
        pre = dispatch.split(":", 1)[1].strip()
        ids.extend(x for x in missing_audio() if x.startswith(pre))
        print("dispatch %r: %d story/ies" % (dispatch, len(ids)))
    elif dispatch.lower().startswith("all:"):
        # "all:<prefix>" (2026-12-02): every story of one work that already has audio, e.g.
        # "all:slovo-part" after a change to that language's voice text. The build re-makes only
        # the clips whose recorded text differs, so an unchanged story costs nothing.
        _DISPATCH_OK.update(PINNED_AUTO)
        pre = dispatch.split(":", 1)[1].strip()
        for f in sorted(os.listdir(".")):
            if pre and f.startswith(pre) and f.endswith(".json") and "/" not in f:
                sid = story_id(f)
                if sid and os.path.exists(os.path.join("audio", sid, "texts.json")):
                    ids.append(sid)
        print("dispatch %r: %d story/ies" % (dispatch, len(ids)))
    elif dispatch.lower() == "wordclips":
        ids.extend(word_clips_missing())
    elif dispatch.lower() == "missing":
        ids.extend(missing_audio())
        print("dispatch 'missing': %d story/ies have no clips yet" % len(ids))
        # One job may run at most 6 hours. Each sweep takes a slice; the rest wait for the next one.
        # Stories voiced by build_audio.py come first and all of them are taken (PLAIN_PER_RUN); then the
        # pinned backlog. Greek has a second free pool (Neural2) that Latin and Russian cannot use, so a
        # few Greek stories ride along even while the Latin backlog is ahead of them in the order.
        chirp = [x for x in ids if x in _CHIRP][:CHIRP_PER_RUN]
        plain = chirp + [x for x in ids if x in _PLAIN and x not in _CHIRP][:PLAIN_PER_RUN - len(chirp)]
        pinned = [x for x in ids if x not in _PLAIN]
        head = pinned[:MISSING_PER_RUN - GREEK_ALONGSIDE]
        greek = [x for x in pinned[len(head):] if x.startswith(("aesop-", "odyssey-", "iliad-"))][:GREEK_ALONGSIDE]
        oe = [x for x in pinned[len(head):] if x.startswith("beowulf-")][:BEOWULF_ALONGSIDE]
        # New audio before re-voicing: the order below is kept (not re-sorted), so when the day's pace
        # runs out it is the re-voice of already-voiced Greek that waits, not a silent text.
        ids = plain + sorted(head + greek + oe, key=_order)
        ids += [x for x in pinned_stale(REVOICE_PER_RUN) if x not in ids]
        _write_ids(ids)
        return
    elif dispatch:
        _DISPATCH_OK.update(PINNED_AUTO)
        for name in dispatch.split():   # one id, or several separated by spaces
            fn = name if name.endswith(".json") else name + ".json"
            if os.path.exists(fn):
                sid = story_id(fn)
                if sid:
                    ids.append(sid)
    else:
        for f in changed_root_jsons():
            if os.path.exists(f):
                sid = story_id(f)
                if sid and _pinned_new(f, sid):
                    print("%s: new, left to the daily sweep (priority order)" % sid)
                elif sid:
                    ids.append(sid)
        ids.extend(stale_alignment())
        ids.extend(stale_text())
        ids.extend(spoken_divider())
        ids.extend(word_clips_missing())

    _write_ids(sorted(set(ids), key=_order))


def _allowed(ids):
    """Leave out parts the source check keeps off the site (owner, 2026-12-22): no paid audio for them."""
    try:
        import check_sources
        off = {s["id"] for s, _, live in check_sources.refused() if not live}
    except Exception as e:  # noqa: BLE001
        print("source check skipped:", e)
        return ids
    for x in ids:
        if x in off:
            print("%s: withheld by the source check, not voiced" % x)
    return [x for x in ids if x not in off]


def _write_ids(ids):
    ids = _allowed(ids)
    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a") as g:
            g.write("ids=" + " ".join(ids) + "\n")
    print("audio targets:", " ".join(ids) if ids else "(none)")


if __name__ == "__main__":
    main()
