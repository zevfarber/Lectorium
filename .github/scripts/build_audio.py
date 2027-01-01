#!/usr/bin/env python3
"""Synthesize per-sentence audio clips for a story and build karaoke timings.

Runs on a GitHub-hosted runner (open internet, unlike the Cowork sandbox):
  * synthesizes any MISSING audio/<id>/<i>.mp3 via Google Cloud TTS (pinned
    Chirp voice), so re-runs are idempotent;
  * then runs the proven model-free aligner (align_dtw.py) to write
    audio/<id>/align.json.

Voice + espeak mapping is keyed by the story's langCode and must match the
Spoken-audio policy (German de-DE-Chirp-HD-F, French fr-FR-Chirp-HD-F).

Rate limiting: Chirp-HD voices have a modest requests-per-minute quota, so long
tales (e.g. 56 sentences) burst past it and get HTTP 429. We throttle between
clips and back off (honouring Retry-After) on 429/5xx.

Spoken layer and word clips (added 2026-09-10 for Perrault's 1697 text):
  * a sentence whose `say` is a STRING is synthesized from `say` instead of `t`
    (the page shows the printed spelling, the voice reads the modern one). An
    ARRAY-valued `say` (the Egyptian readable-reading layer) is not a spoken
    string and is ignored here exactly as before;
  * a story carrying `wordClips: true` also gets audio/<id>/w/<n>.mp3 for every
    glossary key its text uses, plus words.json ({key: n}) for the reader's popup;
  * stories with a string `say` or `wordClips: true` align with align_wordref.py
    and get the listening check (audio_qc.py). Every other story takes exactly the
    old path: same spoken strings, same texts.json, same align_dtw.py call.

Usage: python3 build_audio.py <story-id>
Env:   GOOGLE_TTS_KEY  (Google Cloud TTS API key, from Actions secret)
"""
import base64, json, os, re, shutil, subprocess, sys, time, urllib.request, urllib.error

VOICES = {
    "de-DE": {"name": "de-DE-Chirp-HD-F", "lang": "de-DE", "espeak": "de"},
    "fr-FR": {"name": "fr-FR-Chirp-HD-F", "lang": "fr-FR", "espeak": "fr"},
    # Classical Chinese is READ in modern Mandarin (the stated convention), so a real
    # voice exists. Resolved once on 2026-07-27 and now PINNED, like German and French.
    "zh-CN": {"name": "cmn-CN-Chirp3-HD-Achernar", "lang": "cmn-CN", "espeak": "cmn"},
    # Arabic: the stated convention is a Modern Standard Arabic reading of the classical
    # text, so a real voice exists. Name left empty on first run so resolve_voice() picks
    # deterministically and writes it to audio/<id>/voice.txt; pin it here afterwards.
    "ar-XA": {"name": "ar-XA-Chirp3-HD-Achernar", "lang": "ar-XA", "espeak": "ar"},   # resolved 2026-09-20, pinned 2026-09-21
    # Hebrew (Pirkei Avot, 2026-10-08): Modern Israeli reading of the pointed text. Name left empty so
    # the first run resolves it deterministically and writes audio/<id>/voice.txt; pin it afterwards.
    # 2026-11-17: Chirp3-HD-Achernar (pinned 2026-10-08) invented sounds on Hebrew; Zev, by ear, chose
    # Wavenet-A reading the pointed, punctuated text. Do not move Hebrew back to a Chirp voice.
    "he-IL": {"name": "he-IL-Wavenet-A", "lang": "he-IL", "espeak": "he",
              "candidates": ["he-IL-Wavenet-A", "he-IL-Standard-A"]},
    # Korean (Chunhyang, 2026-11-22): the voice reads each unit's `say`, the modern spelling of the
    # woodblock's text (the page keeps the old letter ㆍ, which no voice reads). Standard Seoul reading.
    # Name left empty: the first run resolves it (best female voice, Chirp 3 HD first) and writes
    # audio/<id>/voice.txt; pin it here afterwards, once Zev has heard it.
    "ko-KR": {"name": "", "lang": "ko-KR", "espeak": "ko",
              "candidates": ["ko-KR-Chirp3-HD-Achernar", "ko-KR-Wavenet-A"]},
    # Russian (Afanasyev's tales, 2026-12-08): one established voice for every tale, reading each unit's
    # `say`, the post-1918 spelling (no voice reads ѣ, і or final ъ reliably). Achernar was refused by the
    # API ("does not exist"); the first run resolved ru-RU-Chirp3-HD-Aoede (best female voice of 18), pinned.
    "ru-RU": {"name": "ru-RU-Chirp3-HD-Aoede", "lang": "ru-RU", "espeak": "ru"},
}

# Languages with no Google voice and no browser voice (langCode null) that are read by another
# language's voice from plain text, keyed by the story's "language". The text is changed letter for
# letter into the voice's own script just before it is sent; the page and texts.json keep the original.
# Sanskrit (Zev, 2026-10-18, by ear from audio-pilot/sanskrit.html, Option C): the Kannada voice reading
# the Devanagari converted to Kannada letters, which keeps every vowel as written. Alignment uses
# espeak's Hindi voice, which reads the Devanagari of the page.
LANGUAGE_VOICES = {
    # Ugaritic (Aqhat; 2026-12-08, by the phoneme check, 86% vs 73% for the German carrier; Zev's idea and
    # his standing rule "whatever the test thinks is better"): the Arabic voice reading each word's vocalized
    # `say` written out in fully vowelled Arabic letters (say_g2p.uga_arabic), so ġ ʿ ḥ ṯ ḫ ṣ ṭ q are said
    # natively. "fromWords": the sentence is spoken from words[].say, not from `t` (cuneiform).
    "Ugaritic": {"name": "ar-XA-Chirp3-HD-Achernar", "lang": "ar-XA", "espeak": "ar", "script": "uga-ar",
                 "fromWords": True, "wordClips": True},
    # Old Spanish (Cantar de mio Cid; Zev, 2026-12-08, by ear from audio-pilot/voices.html, option A): a
    # modern Castilian voice reading the twelfth-century spelling as printed. It reads the medieval sibilants
    # (ç, z, x, j) the modern way; Zev chose it knowing that. Alignment uses espeak's Spanish voice.
    "Old Spanish": {"name": "es-ES-Chirp3-HD-Charon", "lang": "es-ES", "espeak": "es", "rate": 0.85},
    "Sanskrit": {"name": "kn-IN-Wavenet-B", "lang": "kn-IN", "espeak": "hi", "script": "knda", "rate": 0.8},
    # Geʿez (Kebra Nagast; Zev, 2026-11-01, by ear from audio-pilot/geez.html, Option A2): the Amharic
    # voice reading the Ethiopic letters as printed, i.e. the traditional Ethiopian church pronunciation,
    # at the slower rate he chose (0.7). Only the punctuation is changed ("ethi"): the word divider ፡
    # becomes a space and the stops become commas and full stops. Alignment uses espeak's Amharic voice.
    # wordClips (2026-11-20): every word is also voiced on its own, for the popup's Say it and as the
    # alignment reference. Before this, Say it cut the word out of the sentence clip using timings from
    # espeak's Amharic, and Zev heard pieces of the neighbouring words (፳፩ "twenty-one" got 0.075 s).
    "Ge'ez (Classical Ethiopic)": {"name": "am-ET-Wavenet-B", "lang": "am-ET", "espeak": "am",
                                   "script": "ethi", "rate": 0.7, "wordClips": True},
}


def to_script(text, script):
    """Devanagari -> Kannada, letter for letter (the two Unicode blocks are laid out in parallel).
    "ethi": Geʿez punctuation only — the word divider becomes a space, the stops commas and full stops.
    "uga-ar": vocalized Ugaritic (romanized) -> vowelled Arabic letters, word by word."""
    if script == "uga-ar":
        from say_g2p import uga_arabic
        return " ".join("،" if w == "," else uga_arabic(w) for w in re.findall(r"[^\s,]+|,", text)).replace(" ،", "،")
    if script == "ethi":
        for a, b in (("፡", " "), ("፣", ","), ("፤", ","), ("፥", ","), ("፦", ":"), ("።", "."), ("፨", ".")):
            text = text.replace(a, b)
        text = re.sub(r"\s+([,.:])", r"\1", re.sub(r"\s+", " ", text))
        return text.strip()
    if script != "knda":
        return text
    return "".join(chr(ord(c) + 0x380) if 0x0901 <= ord(c) <= 0x094D or 0x0966 <= ord(c) <= 0x096F else c
                   for c in text)


VOICES_URL = "https://texttospeech.googleapis.com/v1/voices"


def resolve_voice(cfg, key):
    """Return the pinned voice name, or deterministically choose the best available one.

    Only runs for a language with no pinned name yet. Preference is by quality tier then
    alphabetical, so the same catalogue always yields the same answer. The chosen name is
    written to audio/<id>/voice.txt so it can be read back and pinned here.
    """
    if cfg.get("name"):
        return cfg["name"]
    url = "%s?languageCode=%s&key=%s" % (VOICES_URL, cfg["lang"], key)
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            voices = json.load(r).get("voices", [])
    except urllib.error.HTTPError as e:
        # The key may be allowed to synthesize but not to list voices (403 seen 2026-10-08).
        # Then try the configured candidates in order and keep the first one that speaks.
        print("voice list refused (%s); trying candidates" % e.code)
        for cand in cfg.get("candidates", []):
            try:
                synth("\u05e9\u05c1\u05b8\u05dc\u05d5\u05b9\u05dd" if cfg["lang"].startswith("he") else "test", dict(cfg, name=cand), key)
                print("resolved voice for %s: %s (by test synthesis)" % (cfg["lang"], cand))
                return cand
            except Exception as e2:
                print("  %s: not usable (%s)" % (cand, e2))
        raise
    if not voices:
        raise SystemExit("No TTS voices offered for %s" % cfg["lang"])

    def tier(n):
        for i, mark in enumerate(("Chirp3-HD", "Chirp-HD", "Neural2", "Wavenet", "Standard")):
            if mark in n:
                return i
        return 9

    pool = [v["name"] for v in voices if v.get("ssmlGender") == "FEMALE"] or [v["name"] for v in voices]
    chosen = sorted(pool, key=lambda n: (tier(n), n))[0]
    print("resolved voice for %s: %s (%d offered)" % (cfg["lang"], chosen, len(voices)))
    return chosen

TTS_URL = "https://texttospeech.googleapis.com/v1/text:synthesize"

THROTTLE_S = 0.7   # pause between successful clips to stay under the per-minute quota
MAX_ATTEMPTS = 6


def synth(text, cfg, key):
    text = to_script(text, cfg.get("script"))
    audio_cfg = {"audioEncoding": "MP3"}
    if cfg.get("rate"):
        audio_cfg["speakingRate"] = cfg["rate"]
    body = json.dumps({
        "input": {"text": text},
        "voice": {"languageCode": cfg["lang"], "name": cfg["name"]},
        "audioConfig": audio_cfg,
    }).encode("utf-8")
    req = urllib.request.Request(
        TTS_URL + "?key=" + key, data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=90) as r:
        audio = base64.b64decode(json.load(r)["audioContent"])
    # Count every character sent, for the monthly budget (build_pinned.py, 2026-10-11).
    import build_pinned
    build_pinned._charge(cfg["name"], len(text))
    return audio


def synth_with_retry(text, cfg, key):
    last_err = None
    for attempt in range(MAX_ATTEMPTS):
        try:
            return synth(text, cfg, key)
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code == 429:
                ra = e.headers.get("Retry-After")
                wait = float(ra) if (ra and str(ra).isdigit()) else min(5 * (2 ** attempt), 60)
            elif 500 <= e.code < 600:
                wait = min(3 * (2 ** attempt), 30)
            else:
                raise  # other 4xx = a real request problem, not transient
            print("  TTS %d, retry %d/%d after %.0fs" % (e.code, attempt + 1, MAX_ATTEMPTS, wait))
            time.sleep(wait)
        except Exception as e:  # noqa: BLE001 - network hiccup, retry
            last_err = e
            time.sleep(2 * (attempt + 1))
    raise last_err


def http_error_body(e):
    try:
        return e.read().decode("utf-8", "replace")[:600]
    except Exception:  # noqa: BLE001
        return ""


_AR_MARKS = "[\u064b-\u0652\u0670]*"
_AR_DOUBLE_HAMZA = re.compile("((?:[\u0622-\u0626]|[\u0627\u0648\u064a][\u0653-\u0655])" + _AR_MARKS + ")[\u0653-\u0655]+")
_AR_MAKSURA_HAMZA = re.compile("\u0649(" + _AR_MARKS + ")\u0654")


def voice_fixes(src):
    """Spellings the voice cannot read, repaired in the text it is given (the page keeps the print's).

    2026-12-02, found by the library listening sweep in the Nights: (1) a letter that already carries
    a hamza and then a second hamza mark after its vowel (Night 57: alef, hamza, fatha, hamza) and
    (2) alef maqsura with a hamza mark (Nights 53, 76). At both the Chirp 3 HD Arabic voice stops
    reading and recites the names of the letters and marks ("fatha, alif maqsura ..."). The second
    hamza is dropped; maqsura + hamza becomes the one letter yeh-with-hamza.
    Only strings holding one of these spellings change, so nothing else is re-voiced.
    """
    src = _AR_DOUBLE_HAMZA.sub(r"\1", src)
    return _AR_MAKSURA_HAMZA.sub("\u0626\\1", src)


def fallback_pieces(s, text):
    """How to cut one unit into several requests when the voice refuses it whole.

    A verse unit is cut at its own line breaks; anything else into runs of at most 25 words.
    """
    say = s.get("say")
    src = say if isinstance(say, str) and say.strip() else s["t"]
    # each piece gets the same treatment as spoken_text: the printed divider (*) is never spoken.
    # (2026-11-18: the pieces were cut from the raw text, so long poems kept the fault after the fix.)
    lines = [re.sub(r"\s*\*+\s*", ", ", ln).strip().strip(",").strip() for ln in voice_fixes(src).split("\n")]
    lines = [ln for ln in lines if ln]
    if len(lines) > 1:
        return lines
    words = text.split()
    return [" ".join(words[k:k + 25]) for k in range(0, len(words), 25)]


def concat_mp3(chunks):
    """Join several MP3 clips into one with ffmpeg (re-encoded, so the duration is honest)."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        names = []
        for k, b in enumerate(chunks):
            fn = os.path.join(td, "%d.mp3" % k)
            open(fn, "wb").write(b)
            names.append(fn)
        lst = os.path.join(td, "list.txt")
        open(lst, "w").write("".join("file '%s'\n" % n for n in names))
        out = os.path.join(td, "out.mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                        "-c:a", "libmp3lame", "-q:a", "4", out], check=True)
        return open(out, "rb").read()


def synth_sentence(i, s, text, cfg, key):
    """One clip for one unit. If the voice rejects the whole text (HTTP 400), speak it in pieces.

    WHY. Chirp HD voices refuse a request containing a "sentence" that is too long, and they
    find sentences by punctuation. An eight-line Arabic poem printed without any (Night 1,
    unit 9, 2026-09-20) is one 100-word sentence to them; the request came back 400, the job
    died on it, and the whole night got no audio. The recorded text (texts.json) is unchanged
    by this: it is still the unit's full text, so the cache behaves exactly as before.
    """
    try:
        return synth_with_retry(text, cfg, key)
    except urllib.error.HTTPError as e:
        if e.code != 400:
            raise
        print("  TTS 400 for sentence %d (%d bytes): %s" % (i, len(text.encode("utf-8")), http_error_body(e)))
        pieces = fallback_pieces(s, text)
        if len(pieces) < 2:
            raise
        print("  speaking sentence %d in %d pieces instead" % (i, len(pieces)))
        chunks = []
        for piece in pieces:
            chunks.append(synth_with_retry(piece, cfg, key))
            time.sleep(THROTTLE_S)
        return concat_mp3(chunks)


FROM_WORDS = [False]   # set by main() for a voice with "fromWords"


def _line_groups(words):
    """Words split at verse-line ends (nl / br), so the voice pauses where the line ends."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if w.get("nl") or w.get("br"):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def spoken_text(s):
    """The string the voice reads for one sentence.

    `say` counts only when it is a non-empty STRING. For every story without one this is
    byte-for-byte the expression build_audio has always used: s["t"].replace("\n", " ").strip().
    """
    say = s.get("say")
    src = say if isinstance(say, str) and say.strip() else s["t"]
    if FROM_WORDS[0] and s.get("words"):     # Ugaritic: spoken from the words' readings (2026-12-08)
        said = lambda w: (w.get("say") or "").strip() if re.search(r"\w", w.get("say") or "") else ""
        src = ", ".join(x for x in (" ".join(said(w) for w in grp if said(w)) for grp in _line_groups(s["words"])) if x)
    # An asterisk is a printed divider (the Nights set one between the two halves of a verse line),
    # never a word. The Chirp 3 HD Arabic voice read it aloud as extra syllables (found 2026-11-18 by
    # the listening check: Nights 111 and 121). The voice gets a comma there instead.
    src = re.sub(r"\s*\*+\s*", ", ", voice_fixes(src))
    return src.replace("\n", " ").strip().strip(",").strip()


def wants_word_clips(story, cfg=None):
    """A story asks for word clips itself (Perrault), or its language's voice does (Geʿez)."""
    return story.get("wordClips") is True or bool((cfg or {}).get("wordClips"))


def new_regime(story, cfg=None):
    """True for stories that use the spoken layer or word clips (Perrault onward)."""
    return bool(wants_word_clips(story, cfg)
                or any(isinstance(s.get("say"), str) for s in story["sentences"]))


def words_model_clip_texts(story):
    """{word_key(say): text to voice} for a words-model story read by a plain-text voice (Geʿez).

    The reader keys the popup's clip by wordKey(words[i].say) and align_wordref.py looks clips up the
    same way, so the key is the romanized `say`; the voice is sent the word in its own script (the
    glyphs, punctuation dropped), which is what it reads in the sentence clips.
    """
    import align_wordref as AW
    out = {}
    for s in story["sentences"]:
        for w in s.get("words") or []:
            say = (w.get("say") or "").strip()
            text = "".join(g.get("s", "") for g in w.get("glyphs", []) if g.get("role") != "punct").strip()
            # A numeral is voiced from its spelled-out number words (`spoken`, 2026-12-09): the Amharic voice
            # would read the Ethiopic figures as Amharic numbers.
            if (w.get("spoken") or "").strip():
                text = w["spoken"].strip()
            if FROM_WORDS[0]:
                # voiced from the reading (converted to the voice's script in synth); a lacuna (…) has no clip
                text = say if re.search(r"\w", say) else ""
            if say and text and AW.word_key(say) not in out:
                out[AW.word_key(say)] = text
    return out


def shared_word_clips(voice):
    """{voiced text: path} of word clips other stories already made with this voice, so a word
    shared by many chapters is paid for once."""
    found = {}
    for d in sorted(os.listdir("audio")) if os.path.isdir("audio") else []:
        vf, tf = "audio/%s/voice.txt" % d, "audio/%s/w/texts.json" % d
        if not (os.path.exists(vf) and os.path.exists(tf)):
            continue
        if open(vf, encoding="utf-8").read().strip() != voice:
            continue
        try:
            for n, text in json.load(open(tf, encoding="utf-8")).items():
                p = "audio/%s/w/%s.mp3" % (d, n)
                if text not in found and os.path.exists(p) and os.path.getsize(p) > 0:
                    found[text] = p
        except Exception:
            continue
    return found


def build_word_clips(sid, story, adir, cfg, key, remake=False):
    """audio/<id>/w/<n>.mp3 + words.json for a story with wordClips: true.

    Keys are the reader's own glossary keys (wordKey of each WORD_RE token of `t`). A key is
    spoken as the story's own `wordSay` gives it, or as the key itself. `wordSay` is written by
    assemble_perrault.py and holds only the keys whose spoken form differs: 1697 spellings
    (estoit -> etait) and elided fragments (l -> le, qu -> que). Nothing outside the story file
    is read, so a new batch never needs a change here. Numbers already assigned in words.json
    are kept, so a re-issue never renumbers (and never re-synthesizes) a clip whose text did
    not change.
    """
    import align_wordref as AW   # same directory; shares the reader-mirroring tokenizer
    say_for = story.get("wordSay") or {}
    spoken_for = {}
    if not story.get("langCode") and any(s.get("words") for s in story["sentences"]):
        spoken_for = words_model_clip_texts(story)   # Geʿez: keyed by say, voiced in fidel
    for s in story["sentences"]:
        if s.get("words") and not story.get("langCode"):
            continue
        for tok in AW.WORD_RE.findall(s["t"]):
            k = AW.word_key(tok)
            if k not in spoken_for:
                spoken_for[k] = say_for.get(k) or k
    wdir = adir + "/w"
    os.makedirs(wdir, exist_ok=True)
    wf, wtf = adir + "/words.json", wdir + "/texts.json"
    words = json.load(open(wf, encoding="utf-8")) if os.path.exists(wf) else {}
    wtexts = json.load(open(wtf, encoding="utf-8")) if os.path.exists(wtf) else {}
    if remake:   # the voice changed: keep the numbering, make every clip again
        wtexts = {}
    nxt = max([int(n) for n in words.values()] + [-1]) + 1
    made = copied = 0
    shared = {} if remake else shared_word_clips(cfg["name"])
    for k in sorted(spoken_for):
        if k not in words:
            words[k] = nxt
            nxt += 1
        n = str(words[k])
        path = "%s/%s.mp3" % (wdir, n)
        text = spoken_for[k]
        if os.path.exists(path) and os.path.getsize(path) > 0 and wtexts.get(n) == text:
            continue
        if text in shared and os.path.abspath(shared[text]) != os.path.abspath(path):
            shutil.copyfile(shared[text], path)
            wtexts[n] = text
            copied += 1
            continue
        open(path, "wb").write(synth_with_retry(text, cfg, key))
        wtexts[n] = text
        shared[text] = path
        made += 1
        time.sleep(THROTTLE_S)
    json.dump(words, open(wf, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    json.dump(wtexts, open(wtf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("word clips: %d written, %d copied from other stories, of %d keys for %s"
          % (made, copied, len(spoken_for), sid))


def main():
    sid = sys.argv[1]
    story = json.load(open(sid + ".json", encoding="utf-8"))
    lc = story.get("langCode")
    # Languages with no voice of their own are read by a carrier voice under per-word IPA pins
    # (build_pinned.py, 2026-09-28). Their langCode stays null, so they never reach VOICES.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_pinned
    import build_gemini
    if not lc and story.get("language") in build_gemini.LANGUAGES:   # Gemini voice (2026-12-08)
        build_gemini.main(sid)
        return
    if not lc and story.get("language") in build_pinned.PINNED:
        build_pinned.main()
        return
    if not lc and story.get("language") in LANGUAGE_VOICES:
        cfg = dict(LANGUAGE_VOICES[story["language"]])
        FROM_WORDS[0] = bool(cfg.get("fromWords"))
    elif lc not in VOICES:
        raise SystemExit("No voice configured for langCode %r (story %s)" % (lc, sid))
    else:
        cfg = dict(VOICES[lc])
    key = os.environ["GOOGLE_TTS_KEY"]

    adir = "audio/" + sid
    os.makedirs(adir, exist_ok=True)

    # an already-resolved voice sticks (idempotent re-runs must never drift)
    vf = adir + "/voice.txt"
    old_voice = open(vf, encoding="utf-8").read().strip() if os.path.exists(vf) else ""
    if not cfg.get("name") and old_voice:
        cfg["name"] = old_voice
    cfg["name"] = resolve_voice(cfg, key)
    # A changed voice makes every existing clip stale, whatever its text (2026-11-17, Hebrew): the
    # text caches below are ignored for this run, so all sentence and word clips are made again.
    voice_changed = bool(old_voice) and old_voice != cfg["name"]
    if voice_changed:
        print("voice changed for %s: %s -> %s; every clip will be made again" % (sid, old_voice, cfg["name"]))
    open(vf, "w", encoding="utf-8").write(cfg["name"] + "\n")

    # Clips are cached by TEXT, not merely by existence. Skipping on existence alone means a
    # corrected sentence keeps its old recording forever — and when the correction does not change
    # the word count (e.g. swapping 愛國治民 -> 愛民治國) the aligner still reports a clean match, so
    # nothing anywhere reveals that the voice is reading the superseded text.
    tf = adir + "/texts.json"
    prev_texts = {}
    if os.path.exists(tf):
        try:
            prev_texts = json.load(open(tf, encoding="utf-8"))
        except Exception:
            prev_texts = {}
    elif not new_regime(story, cfg):
        # Clips that predate this cache are grandfathered in: record what they say now rather
        # than resynthesizing a whole corpus to establish a baseline we already trust.
        prev_texts = {str(i): s["t"].replace("\n", " ").strip()
                      for i, s in enumerate(story["sentences"])
                      if os.path.exists("%s/%d.mp3" % (adir, i))}
    # A new-regime story is never grandfathered: its text (or its spoken layer) has just been
    # re-issued, so an old clip with no recorded text is exactly the clip that must not be trusted.
    if voice_changed:
        prev_texts = {}

    # Monthly budget (2026-10-11): skip, don't half-build, a story that would pass it.
    need = sum(len(spoken_text(s)) for i, s in enumerate(story["sentences"])
               if prev_texts.get(str(i)) != spoken_text(s)
               or not os.path.exists("%s/%d.mp3" % (adir, i)))
    if need and build_pinned.month_cost(cfg["name"], need) > build_pinned.budget():
        build_pinned.block(sid, cfg["name"], need)
        return
    # New texts keep to the day's share; a correction to a text that already has audio does not wait.
    if need and not os.path.exists(adir + "/align.json") and build_pinned.over_pace(cfg["name"], need):
        build_pinned.block(sid, cfg["name"], need, "paced")
        return

    made = restaled = 0
    texts = {}
    for i, s in enumerate(story["sentences"]):
        path = "%s/%d.mp3" % (adir, i)
        text = spoken_text(s)
        texts[str(i)] = text
        fresh = os.path.exists(path) and os.path.getsize(path) > 0
        if fresh and prev_texts.get(str(i)) == text:
            continue
        if fresh:
            restaled += 1
            print("  text changed for sentence %d — resynthesizing" % i)
        open(path, "wb").write(synth_sentence(i, s, text, cfg, key))
        made += 1
        time.sleep(THROTTLE_S)
    json.dump(texts, open(tf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("synth: %d clip(s) written (%d of them stale text) of %d total for %s"
          % (made, restaled, len(story["sentences"]), sid))

    env = dict(os.environ)
    env["ESPEAK_VOICE"] = cfg["espeak"]
    if not new_regime(story, cfg):
        subprocess.run(
            ["python3", ".github/scripts/align_dtw.py", sid],
            check=True, env=env,
        )
        return

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if wants_word_clips(story, cfg):
        build_word_clips(sid, story, adir, cfg, key, remake=voice_changed)
    # The listening check re-rolls bad clips BEFORE alignment, so timings are taken from the
    # clip that ships. It never fails the job: its findings go to audio/<id>/qc.json.
    subprocess.run(["python3", ".github/scripts/audio_qc.py", sid], check=False, env=env)
    subprocess.run(
        ["python3", ".github/scripts/align_wordref.py", sid],
        check=True, env=env,
    )


if __name__ == "__main__":
    main()
