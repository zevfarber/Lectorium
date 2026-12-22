#!/usr/bin/env python3
"""Pilot only (2026-12-08): first sample readings for the works that have no voice yet, for Zev to judge by
ear on audio-pilot/voices.html. Zev said yes to preparing these (2026-12-08); nothing here touches the library.

For each work, the opening lines of its first part, read two ways:
  A  a Google voice, the way the library's other ancient languages are read: either the nearest modern
     language reading the text as printed, or the German carrier voice (as Greek, Latin, Akkadian) reading
     per-word IPA pins made from the reading layer by the small sound tables below.
  B  Google's Gemini voice, told the pronunciation convention in words and given the reading.
The Kalpasutra (Prakrit) already has its own sample page (audio-pilot/prakrit.html) and is not repeated.

Writes audio-pilot/voices/<work>/<A|B>.mp3 and audio-pilot/voices/voices.json (texts, labels, what was sent,
errors). Env: GOOGLE_TTS_KEY, GEMINI_API_KEY.
"""
import base64, json, os, re, subprocess, sys, tempfile, time, unicodedata as U, urllib.request, urllib.error
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sanskrit_pilot import kannada

KEY = os.environ["GOOGLE_TTS_KEY"]
GKEY = os.environ.get("GEMINI_API_KEY") or KEY
OUT = "audio-pilot/voices"
CARRIER = "de-DE-Wavenet-B"

from voices_pilot_text import kiche_modern  # noqa: F401
from say_g2p import BASE_C, SHORT_V, LONG_V, LANG, ipa, uga_arabic  # noqa: F401  (sound tables, shared with production)


def carrier_ssml(words, lang):
    parts = []
    for w in words:
        if w in (",", ".", ";"):
            parts.append(w); continue
        p = ipa(w, lang)
        if p:
            parts.append('<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (escape(p, {'"': "&quot;"}), escape(w)))
    return "<speak>" + " ".join(parts) + "</speak>", " ".join(ipa(w, lang) for w in words if w not in ",.;")


# ---------------------------------------------------------------- the works
def story(sid):
    return json.load(open(sid + ".json", encoding="utf-8"))


def words_layer(sid, n, key="say"):
    """The spoken words of the first n units of a words-model story, with a comma at each unit end."""
    out, en = [], []
    for s in story(sid)["sentences"][:n]:
        for w in s.get("words", []):
            v = (w.get(key) or "").strip()
            if key == "reading" and " " in v:
                v = v.split(" ", 1)[1]
            v = v.replace("=", "").replace("(n)", "n")
            for x in re.split(r"[\s\-]+", v):
                if re.search(r"[A-Za-zÀ-ɏͰ-ϿḀ-ỿʾʿγ]", x):
                    out.append(x)
        out.append(",")
        en.append(s.get("i") or s.get("l"))
    return out, " ".join(en)


def text_layer(sid, n, key="t"):
    ss = story(sid)["sentences"][:n]
    return [s[key].replace("\n", " ") for s in ss], " ".join(s.get("i") or s.get("l") for s in ss)


def prompt(convention):
    # 2026-12-08: was "slowly and clearly, like a scholar reading to students"; Zev found the result very slow
    # and unnatural (Bardo). Now: a fluent, natural pace, as by someone who reads the language every day.
    return ("Read the following aloud at a natural, fluent pace, like someone who reads this language every day "
            "and is reading it to a friend: not slow, not over-articulated, with natural rhythm and phrasing. "
            "Pronounce it exactly as written, following this convention: " + convention +
            " Do not translate it, do not add anything, and read every word.\n\n")


WORKS = []


def work(wid, title, lang_name, sid, a, b, convention, shown, en):
    WORKS.append(dict(id=wid, title=title, language=lang_name, story=sid, A=a, B=b, convention=convention,
                      shown=shown, en=en))


def build_works():
    # Old Spanish: a modern Castilian voice reading the 12th-century spelling as printed.
    t, en = text_layer("cid-tiradas-01-04", 3)
    work("cid", "Cantar de mio Cid", "Old Spanish", "cid-tiradas-01-04",
         dict(how="voice", lang="es-ES", prefer=["es-ES-Chirp3-HD-Charon", "es-ES-Wavenet-B", "es-ES-Neural2-F"],
              text=" ".join(t), label="Modern Spanish voice reading the old spelling as printed"),
         dict(text=" ".join(t)),
         "reconstructed twelfth-century Castilian: ç as ts, z as dz, single s between vowels as z, x as sh, "
         "j and g before e or i as the s in 'measure', initial f pronounced, v distinct from b.", "\n".join(t), en)
    # Middle Welsh: a modern Welsh voice reading the medieval spelling (u for f/v, d for dd) as printed.
    t, en = text_layer("mabinogi-001", 3)
    work("mabinogi", "Pedeir Keinc y Mabinogi", "Middle Welsh", "mabinogi-001",
         dict(how="voice", lang="cy-GB", prefer=["cy-GB-Wavenet-B", "cy-GB-Wavenet-A", "cy-GB-Standard-B", "cy-GB-Standard-A"],
              text=" ".join(t), label="Modern Welsh voice reading the medieval spelling as printed"),
         dict(text=" ".join(t)),
         "Middle Welsh read in modern Welsh sounds, but with the medieval spelling resolved: u between vowels or "
         "at the start of a mutated word is v or f, single d after a vowel is dd (as th in 'this'), k is c, "
         "y as in modern Welsh.", "\n".join(t), en)
    # Pali: the Sanskrit (Gita) solution, the Kannada voice reading the Devanagari in Kannada letters.
    t, en = text_layer("dhammapada-001", 3)
    tr, _ = text_layer("dhammapada-001", 3, "tr")
    work("dhammapada", "Dhammapada", "Pali", "dhammapada-001",
         dict(how="voice", lang="kn-IN", prefer=["kn-IN-Wavenet-B", "kn-IN-Wavenet-D"], text=kannada(" ".join(t)).replace("॥", ".").replace("।", ","),
              label="Kannada voice, as the Bhagavad Gita is read"),
         dict(text=" ".join(tr)),
         "traditional Indian Pali recitation: every vowel and consonant as written in the romanization, "
         "long vowels held, aspirated consonants aspirated, double consonants held.", "\n".join(tr), en)
    # K'iche': a Latin-American Spanish voice reading the text respelled in the modern K'iche' alphabet.
    t, en = text_layer("popol-vuh-001", 2)
    mod = [kiche_modern(x) for x in t]
    work("popol-vuh", "Popol Vuh", "Classical K'iche'", "popol-vuh-001",
         dict(how="voice", lang="es-US", prefer=["es-US-Chirp3-HD-Charon", "es-US-Wavenet-B", "es-US-Neural2-B"],
              text=" ".join(mod).replace("'", ""), label="Latin-American Spanish voice reading the modern K'iche' spelling"),
         dict(text=" ".join(mod)),
         "modern K'iche' as spoken in highland Guatemala: stress on the last syllable of each word, the "
         "apostrophe marks an ejective or glottal stop, j is a throaty h, x is sh, q is a k far back in the throat.",
         "\n".join(t), en)
    # Middle Persian: German carrier, IPA pins from MacKenzie's transcription.
    t, en = text_layer("arda-wiraz-001", 3)
    ws = [w for x in t for w in re.findall(r"[^\s,.;:!?]+|[,.;]", x)]
    work("arda-wiraz", "Ardā Wirāz Nāmag", "Middle Persian (Pahlavi)", "arda-wiraz-001",
         dict(how="carrier", lang3="pal", words=ws, label="German voice with exact sounds (as Greek, Latin, Akkadian)"),
         dict(text=" ".join(t)),
         "reconstructed Middle Persian of the late Sasanian period, as Iranists read MacKenzie's transcription: "
         "macron vowels long, x as German ch, č as ch, ǰ as j, γ a soft throaty g, stress on the last syllable.",
         "\n".join(t), en)
    # Middle Mongol: German carrier on Shiratori's romanized reading.
    w, en = words_layer("secret-history-007-023", 2, "reading")
    work("secret-history", "Secret History of the Mongols", "Middle Mongol", "secret-history-007-023",
         dict(how="carrier", lang3="xng", words=w, label="German voice with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "reconstructed thirteenth-century Middle Mongol: ö and ü as in German, q and γ as back fricatives, "
         "č and ǰ as ch and j, stress on the first syllable, vowels pure.", " ".join(x for x in w if x != ","), en)
    # Classical Tibetan: German carrier on the say layer's Lhasa-style respelling.
    w, en = words_layer("bardo-thodol-001", 2)
    work("bardo", "Bardo Thödol", "Classical Tibetan", "bardo-thodol-001",
         dict(how="carrier", lang3="bod", words=w, label="German voice with exact sounds (Lhasa-style reading)"),
         dict(text=" ".join(x for x in w if x != ",")),
         "the Lhasa-style reading used by Tibetan lamas reciting religious texts, from this phonetic respelling: "
         "ö and ü as in German, é as in café, ch as in church, zh as in 'measure', ny as in canyon.",
         " ".join(x for x in w if x != ","), en)
    # Middle Egyptian: Zev's July 2026 Egyptian voice (Chirp 3 HD Aoede, per-word IPA) on the say layer.
    w, en = words_layer("ani-001-a", 3)
    work("ani", "Book of the Dead of Ani", "Middle Egyptian", "ani-001-a",
         dict(how="custom", lang3="egy", words=w, voice="de-DE-Chirp3-HD-Aoede", rate=0.8,
              label="The Egyptian voice you chose in July (Spell 125), with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "the conventional Egyptological pronunciation, with helping e's between consonants: w as English w, "
         "tj as ch, dj as j, kh as German ch, sh as sh, s always soft.", " ".join(x for x in w if x != ","), en)
    # Ugaritic: German carrier on the vocalized say layer.
    w, en = words_layer("aqhat-danel-vigil", 4)
    work("aqhat", "Aqhat (Danel's vigil)", "Ugaritic", "aqhat-danel-vigil",
         dict(how="carrier", lang3="uga", words=w, label="German voice with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "the conventional vocalized reading of Ugaritic used by Semitists: ʾ a glottal catch, ʿ a throaty "
         "catch, ḥ a breathy h, ḫ as German ch, š as sh, ṯ as th in 'thin', circumflex and macron vowels long.",
         " ".join(x for x in w if x != ","), en)
    # Ugaritic, option C (Zev, 2026-12-08): the Arabic voice reading the words in fully vowelled Arabic letters,
    # so ġ ʿ ḥ ṯ ḫ ṣ ṭ q are said natively.
    WORKS[-1]["C"] = dict(how="voice", lang="ar-XA", prefer=["ar-XA-Chirp3-HD-Achernar", "ar-XA-Wavenet-B"],
                          text=" ".join("،" if x == "," else uga_arabic(x) for x in w).replace(" ،", "،"),
                          label="Arabic voice reading the words in vowelled Arabic letters")
    # Luwian: German carrier.
    w, en = words_layer("azatiwada-22-37", 3)
    work("azatiwada", "Azatiwada inscription", "Hieroglyphic Luwian", "azatiwada-22-37",
         dict(how="carrier", lang3="luw", words=w, label="German voice with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "conventional Iron Age Luwian as Hittitologists read it: z as ts, h as German ch, double consonants held.",
         " ".join(x for x in w if x != ","), en)
    # Hittite: German carrier (classroom reading; word-signs said as written).
    w, en = words_layer("hittite-laws-1-9", 3)
    work("hittite-laws", "Hittite Laws", "Hittite", "hittite-laws-1-9",
         dict(how="carrier", lang3="hit", words=w, label="German voice with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "the classroom reading Hittitologists use: š as sh, z as ts, ḫ as German ch, doubled vowels long, "
         "double consonants held; Sumerian and Akkadian word-signs said as written.",
         " ".join(x for x in w if x != ","), en)
    # Old Persian (Behistun, 2026-12-15): German carrier on King & Thompson's readings.
    w, en = words_layer("behistun-01", 3)
    work("behistun", "Behistun inscription", "Old Persian", "behistun-01",
         dict(how="carrier", lang3="peo", words=w, label="German voice with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "the conventional scholarly reading of Old Persian: x as German ch, θ as th in 'thin', c as ch in "
         "'church', j as in 'judge', š as sh, ç a th-r sound, macron vowels long, vowels pure.",
         " ".join(x for x in w if x != ","), en)
    # Arcado-Cypriot Greek (Idalion tablet, 2026-12-15): the German carrier reading the Homer convention's
    # pins (cypriot_g2p.py, via say_g2p "gcy"), Gemini, and a modern Greek voice reading the Greek letters.
    from cypriot_g2p import spoken_words as _gcy_words
    w, en = [], []
    for s_ in story("idalion-tablet")["sentences"][:2]:
        for x in s_["words"]:
            w += _gcy_words(x.get("say"))
        w.append(",")
        en.append(s_.get("i") or s_.get("l"))
    en = " ".join(en)
    work("idalion", "The Idalion Bronze Tablet", "Arcado-Cypriot Greek", "idalion-tablet",
         dict(how="carrier", lang3="gcy", words=w, label="German voice with exact sounds (the Homer convention)"),
         dict(text=" ".join(x for x in w if x != ",")),
         "reconstructed classical Greek pronunciation as scholars read Homer (restored Attic, after Allen's Vox "
         "Graeca), not modern Greek: φ θ χ as aspirated p t k, ζ as zd, υ as French u, η and ε as open e, ω as open o, "
         "the circumflex and acute accents as stress; ϝ is w and j is the y in 'yes'.",
         " ".join(x for x in w if x != ","), en)
    WORKS[-1]["C"] = dict(how="voice", lang="el-GR", prefer=["el-GR-Chirp3-HD-Charon", "el-GR-Wavenet-A"],
                          text=" ".join(x.replace("ϝ", "β").replace("j", "") for x in w).replace(" ,", ","),
                          label="Modern Greek voice reading the Greek letters (modern pronunciation; ϝ read as v)")
    # Navajo (The Story of an Orphan, 2026-12-22): the opening paragraph, typed from the page image for this check only
    # (the text itself is established by the run). German carrier (navajo_g2p.py) against Gemini.
    t = ("Tʼah ʼánístsʼíísígo shimá ńtʼééʼ ʼádin jiní. Tʼáadoo yiiłtsą́ą́ dóó tʼáadoo baa ʼáhoniizį́į́ʼ da. "
         "Tʼah shį́į́ ʼawééʼ nishłį́įgo shimá ʼádin. Shizhéʼé tʼéiyá hólǫ́. Shimá sání dóʼ hólǫ́. "
         "Ńléí shimá ʼádin silį́į́ʼ dóó shį́į́ haʼátʼéego shį́į́ shiyaa hazlį́į́ʼ, hóla.")
    w = re.findall(r"[^\s,.]+|[,.]", t)
    work("orphan-story", "The Story of an Orphan (Nancy Woodman)", "Navajo", "orphan-story-01",
         dict(how="carrier", lang3="nav", words=w, label="German voice with the nearest sounds (no ejectives, ł, glottal stop, nasal vowels or tone)"),
         dict(text=t),
         "Navajo (Diné bizaad) as native speakers of Arizona say it: an acute accent marks high tone, a hook under a "
         "vowel marks it nasal, double vowels are long, ʼ is a glottal stop, tʼ kʼ tsʼ chʼ tłʼ are ejectives, ł is a "
         "breathed l as Welsh ll, gh is a soft voiced sound at the back of the mouth, zh is the s in 'measure'.",
         t, "While I was still small my mother died, they say. I never saw her, and I never knew of her. I must still have "
            "been a baby when she was gone. There was only my father. There was my grandmother too. How I grew up after my "
            "mother was gone, I do not know.")
    # Sumerian: German carrier.
    w, en = words_layer("king-list-akkad", 2)
    work("king-list", "Sumerian King List", "Sumerian", "king-list-akkad",
         dict(how="carrier", lang3="sux", words=w, label="German voice with exact sounds"),
         dict(text=" ".join(x for x in w if x != ",")),
         "the conventional Assyriological reading of Sumerian: ĝ as ng in 'sing', š as sh, ḫ as German ch, "
         "vowels pure.", " ".join(x for x in w if x != ","), en)


# ---------------------------------------------------------------- synthesis
def _post(url, body, timeout=180):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


_VOICES = {}


def pick_voice(lang, prefer):
    if lang not in _VOICES:
        try:
            with urllib.request.urlopen(f"https://texttospeech.googleapis.com/v1/voices?languageCode={lang}&key={KEY}", timeout=60) as r:
                _VOICES[lang] = [v["name"] for v in json.load(r).get("voices", [])]
        except Exception as e:  # noqa: BLE001
            print("voice list failed", lang, e); _VOICES[lang] = []
    have = _VOICES[lang]
    return next((v for v in prefer if v in have), have[0] if have else prefer[0])


def google(inp, voice, lang, rate=0.85):
    url = "https://texttospeech.googleapis.com/%s/text:synthesize?key=%s" % (
        "v1beta1" if "customPronunciations" in inp else "v1", KEY)
    body = {"input": inp, "voice": {"languageCode": lang, "name": voice},
            "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate}}
    return base64.b64decode(_post(url, body)["audioContent"])


def gemini(text):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}}}}
    last = None
    for a in range(6):
        try:
            r = _post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key=" + GKEY,
                      body, timeout=300)
            try:
                part = r["candidates"][0]["content"]["parts"][0]["inlineData"]
                break
            except (KeyError, IndexError):   # Gemini sometimes answers with no audio; ask again
                last = "no audio in the answer: " + json.dumps(r.get("candidates", r))[:200]
                time.sleep(15); continue
        except urllib.error.HTTPError as e:
            last = "%d %s" % (e.code, e.read().decode(errors="replace")[:300])
            if e.code == 429:
                time.sleep(40 * (a + 1)); continue
            raise RuntimeError(last)
    else:
        raise RuntimeError(last)
    rate = int((re.search(r"rate=(\d+)", part.get("mimeType", "")) or [0, 24000])[1])
    with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "-",
                        "-b:a", "64k", f.name], input=base64.b64decode(part["data"]), check=True)
        return open(f.name, "rb").read()


def main():
    build_works()
    only = set(filter(None, os.environ.get("ONLY", "").split(",")))
    log = []
    for w in WORKS:
        if only and w["id"] not in only:
            continue
        d = os.path.join(OUT, w["id"]); os.makedirs(d, exist_ok=True)
        a = w["A"]; ent = {k: w[k] for k in ("id", "title", "language", "story", "convention", "shown", "en")}
        try:
            if a["how"] == "voice":
                v = pick_voice(a["lang"], a["prefer"])
                tried = []
                for v in [v] + [x for x in a["prefer"] + _VOICES.get(a["lang"], []) if x != v]:
                    try:
                        audio = google({"text": a["text"]}, v, a["lang"]); break
                    except urllib.error.HTTPError as e:
                        tried.append("%s %d %s" % (v, e.code, e.read().decode(errors="replace")[:150]))
                else:
                    raise RuntimeError("; ".join(tried) + " | voices listed: %s" % _VOICES.get(a["lang"]))
                ent["A"] = {"label": a["label"], "voice": v, "sent": a["text"]}
            elif a["how"] == "carrier":
                ssml, ip = carrier_ssml(a["words"], a["lang3"])
                audio = google({"ssml": ssml}, CARRIER, "de-DE")
                ent["A"] = {"label": a["label"], "voice": CARRIER, "sent": ip}
            else:  # custom pronunciations (the July Egyptian recipe)
                words = [x for x in a["words"] if x != ","]
                pr = {}
                for x in words:
                    p = ipa(x, a["lang3"])
                    if p:
                        pr[x] = p
                inp = {"text": " ".join(a["words"]).replace(" ,", ","),
                       "customPronunciations": {"pronunciations": [
                           {"phrase": k, "pronunciation": v, "phoneticEncoding": "PHONETIC_ENCODING_IPA"} for k, v in pr.items()]}}
                try:
                    audio = google(inp, a["voice"], "de-DE", a.get("rate", 0.8))
                    ent["A"] = {"label": a["label"], "voice": a["voice"], "sent": " ".join(pr.get(x, x) for x in words)}
                except Exception as e:  # noqa: BLE001  fall back to the carrier route
                    ssml, ip = carrier_ssml(a["words"], a["lang3"])
                    audio = google({"ssml": ssml}, CARRIER, "de-DE")
                    ent["A"] = {"label": "German voice with exact sounds (the July voice refused: %s)" % str(e)[:120],
                                "voice": CARRIER, "sent": ip}
            open(os.path.join(d, "A.mp3"), "wb").write(audio); ent["A"]["ok"] = True
        except Exception as e:  # noqa: BLE001
            ent["A"] = {"label": a.get("label"), "ok": False, "error": str(e)[:400]}
        if w.get("C"):
            c = w["C"]
            try:
                v = pick_voice(c["lang"], c["prefer"])
                open(os.path.join(d, "C.mp3"), "wb").write(google({"text": c["text"]}, v, c["lang"]))
                ent["C"] = {"label": c["label"], "voice": v, "sent": c["text"], "ok": True}
            except Exception as e:  # noqa: BLE001
                ent["C"] = {"label": c["label"], "ok": False, "error": str(e)[:400]}
        if os.environ.get("SKIP_GEMINI", "").lower() not in ("", "0", "false", "no"):
            prev = {}
            jf = os.path.join(OUT, "voices.json")
            if os.path.exists(jf):
                prev = {e["id"]: e for e in json.load(open(jf, encoding="utf-8"))["works"]}
            ent["B"] = prev.get(w["id"], {}).get("B", {"label": "Gemini voice", "ok": False, "error": "not made"})
            print(json.dumps({k: ent.get(k) for k in ("id", "A", "C")}, ensure_ascii=False)[:700])
            log.append(ent)
            continue
        try:
            open(os.path.join(d, "B.mp3"), "wb").write(gemini(prompt(w["convention"]) + w["B"]["text"]))
            ent["B"] = {"label": "Gemini voice, told the pronunciation in words", "ok": True, "sent": w["B"]["text"]}
        except Exception as e:  # noqa: BLE001
            ent["B"] = {"label": "Gemini voice", "ok": False, "error": str(e)[:400]}
        print(json.dumps({k: ent[k] for k in ("id", "A", "B")}, ensure_ascii=False)[:700])
        log.append(ent)
        time.sleep(8)   # Gemini free tier: a few requests a minute
    jf = os.path.join(OUT, "voices.json")
    if only and os.path.exists(jf):   # a partial remake keeps the other works' entries, in the page's order
        old = {e["id"]: e for e in json.load(open(jf, encoding="utf-8"))["works"]}
        old.update({e["id"]: e for e in log})
        log = [old[w["id"]] for w in WORKS if w["id"] in old]
    json.dump({"works": log}, open(jf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
