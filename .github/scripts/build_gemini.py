#!/usr/bin/env python3
"""Sentence clips read by Google's Gemini voice (2026-12-08), for languages where the machine phoneme check
(phone_score.py) and Zev chose it: the Secret History (Middle Mongol), the Sumerian King List and the Bardo
Thodol (Classical Tibetan). See audio-pilot/voices.html.

Gemini is told the pronunciation convention in words and given the reading layer (`say`, or for Middle
Mongol the romanized half of `reading`); it is not pinned sound by sound, so the phoneme check, not the
ear, is what keeps it honest. Paid Gemini API (Zev turned billing on, 2026-12-08), key GEMINI_API_KEY.

Cost: Gemini Flash TTS bills audio output, about US$0.015 a minute. Seconds of audio made are counted in
audio/_tts-usage.json under "Gemini" and priced into build_pinned.month_cost, so the monthly cap covers it.

Resumable and never fatal: clips are cached by texts.json; when Google refuses for quota (429 that does not
clear), the story is left without align.json, the run goes on, and the next sweep continues where it stopped.

Usage: called by build_audio.py for a story whose language is in LANGUAGES.
"""
import base64, json, os, re, subprocess, sys, tempfile, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pinned as BP

MODEL = "gemini-2.5-flash-preview-tts"
VOICE = "Charon"
PROMPT_VERSION = "2026-12-08b"
# Off until Zev's billing is confirmed working: with the free tier's ~15 requests a day the sweep would only
# spend the quota the sample page needs. Flip to True once a paid request succeeds.
ENABLED = False

STYLE = ("Read the following aloud at a natural, fluent pace, like someone who reads this language every day "
         "and is reading it to a friend: not slow, not over-articulated, with natural rhythm and phrasing. "
         "Pronounce it exactly as written, following this convention: ")
LANGUAGES = {
    "Classical Tibetan": {"layer": "say", "espeak": "de", "convention":
        "the Lhasa-style reading used by Tibetan lamas reciting religious texts, from this phonetic respelling: "
        "ö and ü as in German, é as in café, ch as in church, zh as in 'measure', ny as in canyon."},
    "Middle Mongol": {"layer": "reading", "espeak": "de", "convention":
        "reconstructed thirteenth-century Middle Mongol: ö and ü as in German, q and γ as back fricatives, "
        "č and ǰ as ch and j, stress on the first syllable, vowels pure."},
    "Sumerian": {"layer": "say", "espeak": "de", "convention":
        "the conventional Assyriological reading of Sumerian: ĝ as ng in 'sing', š as sh, ḫ as German ch, "
        "vowels pure."},
    # Hittite: Gemini scored 96 vs the German carrier's 78 on the phoneme check (2026-12-08, hittite-laws-1-9).
    "Hittite": {"layer": "say", "espeak": "de", "convention":
        "the classroom reading Hittitologists use: š as sh, z as ts, ḫ as German ch, doubled vowels long, "
        "double consonants held; Sumerian and Akkadian word-signs said as written."},
}
USD_PER_SECOND = 0.00025          # 25 audio tokens a second at US$10 per million output tokens
CHARS_PER_SECOND = 12.0           # for the budget estimate before a story is made


# Sumerian numbers (the King List's years are printed in decimal in `say`): read in the sexagesimal number
# words of the convention (Thureau-Dangin/Powell values), largest unit first: šar'u 36000, šar 3600,
# geš'u 600, geš 60, then tens and ones. A count of 1 is the unit word alone ("šar"), else "šar min".
_ONES = ["", "diš", "min", "eš", "limmu", "ia", "aš", "imin", "ussu", "ilimmu"]
_TENS = ["", "u", "niš", "ušu", "nimin", "ninnu"]


def _below60(n):
    return " ".join(x for x in (_TENS[n // 10], _ONES[n % 10]) if x)


def sumerian_number(n):
    out = []
    for val, name in ((36000, "šar'u"), (3600, "šar"), (600, "geš'u"), (60, "geš")):
        c, n = divmod(n, val)
        if c:
            out.append(name if c == 1 else name + " " + _below60(c))
    if n:
        out.append(_below60(n))
    return " ".join(out) or "nul"


def _numbers(v, lang):
    if lang != "Sumerian":
        return v
    return re.sub(r"\d[\d,]*", lambda m: sumerian_number(int(m.group(0).replace(",", ""))), v).replace("…", "")


LANG_OF_STORY = {"lang": None}


def word_reading(w, layer):
    v = (w.get(layer) or w.get("say") or "").strip()
    if layer == "reading" and " " in v:
        v = v.split(" ", 1)[1]
    return _numbers(v.replace("=", "").replace("(n)", "n"), LANG_OF_STORY["lang"])


def spoken(s, layer):
    if s.get("words"):
        parts = []
        for w in s["words"]:
            v = word_reading(w, layer)
            if v:
                parts.append(v + ("," if w.get("br") else ""))
        return " ".join(parts).strip(" ,")
    return s.get("say") if isinstance(s.get("say"), str) else s["t"]


class Quota(Exception):
    pass


def gemini(text, key):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s" % (MODEL, key)
    last = None
    for a in range(6):
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                res = json.load(r)
            part = res["candidates"][0]["content"]["parts"][0]["inlineData"]
        except urllib.error.HTTPError as e:
            last = "%d %s" % (e.code, e.read().decode(errors="replace")[:300])
            if e.code == 429:
                if "PerDay" in last or "per day" in last.lower() or a >= 3:
                    raise Quota(last)
                time.sleep(30 * (a + 1)); continue
            if 500 <= e.code < 600:
                time.sleep(10 * (a + 1)); continue
            raise RuntimeError(last)
        except (KeyError, IndexError):
            last = "no audio in the answer"; time.sleep(10); continue
        except Exception as e:  # noqa: BLE001
            last = str(e); time.sleep(5 * (a + 1)); continue
        rate = int((re.search(r"rate=(\d+)", part.get("mimeType", "")) or [0, 24000])[1])
        pcm = base64.b64decode(part["data"])
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "-",
                            "-b:a", "64k", f.name], input=pcm, check=True)
            return open(f.name, "rb").read(), len(pcm) / 2.0 / rate
    raise Quota(last) if last and last.startswith("429") else RuntimeError(last)


def charge(seconds):
    u = BP._usage(); m = BP._month()
    fam = u.setdefault("Gemini", {}); fam[m] = round(fam.get(m, 0) + seconds, 1)
    json.dump(u, open(BP.USAGE_FILE, "w", encoding="utf-8"), indent=1, sort_keys=True)


def main(sid=None):
    sid = sid or sys.argv[1]
    story = json.load(open(sid + ".json", encoding="utf-8"))
    cfg = LANGUAGES[story["language"]]
    LANG_OF_STORY["lang"] = story["language"]
    if not ENABLED:
        print("GEMINI: %s waits; Gemini voicing is not switched on yet (build_gemini.ENABLED)" % sid)
        return
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("GEMINI: %s skipped; no GEMINI_API_KEY in this run" % sid)
        return
    adir = "audio/" + sid
    os.makedirs(adir, exist_ok=True)
    tf = adir + "/texts.json"
    prev = json.load(open(tf, encoding="utf-8")) if os.path.exists(tf) else {}
    prompt = STYLE + cfg["convention"] + " Do not translate it, do not add anything, and read every word.\n\n"
    texts = {str(i): PROMPT_VERSION + "|" + spoken(s, cfg["layer"]) for i, s in enumerate(story["sentences"])}
    todo = [i for i in range(len(story["sentences"]))
            if not (os.path.exists("%s/%d.mp3" % (adir, i)) and prev.get(str(i)) == texts[str(i)])]
    est = sum(len(spoken(story["sentences"][i], cfg["layer"])) for i in todo) / CHARS_PER_SECOND * USD_PER_SECOND
    if todo and BP.month_cost() + est > BP.budget():
        BP.block(sid, "Gemini-" + VOICE, int(est / USD_PER_SECOND))
        return
    open(adir + "/voice.txt", "w").write("gemini:%s:%s\n" % (MODEL, VOICE))
    made, done = 0, dict(prev)
    try:
        for i in todo:
            sp = spoken(story["sentences"][i], cfg["layer"])
            if not sp:
                continue
            audio, secs = gemini(prompt + sp, key)
            open("%s/%d.mp3" % (adir, i), "wb").write(audio)
            charge(secs); done[str(i)] = texts[str(i)]; made += 1
            json.dump(done, open(tf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            time.sleep(2)
    except Quota as e:
        print("GEMINI: %s stopped after %d clip(s), quota: %s; the next sweep continues" % (sid, made, str(e)[:200]))
        return
    except Exception as e:  # noqa: BLE001
        print("GEMINI: %s stopped after %d clip(s): %s; the next sweep continues" % (sid, made, str(e)[:300]))
        return
    print("gemini: %d clip(s) made of %d for %s" % (made, len(story["sentences"]), sid))
    env = dict(os.environ); env["ESPEAK_VOICE"] = cfg["espeak"]; env["SAY_LAYER"] = cfg["layer"]
    r = subprocess.run(["python3", os.path.join(HERE, "align_wordref.py"), sid], env=env)
    if r.returncode != 0:
        print("GEMINI: alignment failed for %s; its clips are kept and the next sweep retries" % sid)
        try:
            os.remove(adir + "/align.json")
        except OSError:
            pass
        return
    BP.switch_audio_on(sid)


if __name__ == "__main__":
    main()
