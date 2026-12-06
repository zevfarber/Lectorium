#!/usr/bin/env python3
"""Pilot only (2026-12-06; re-run after the Agent Platform API was enabled): Google's Gemini voices, which list Latin (la-VA) as a language, against the
current Latin voice (a German WaveNet voice reading IPA pins). For Zev to compare by ear.

Ovid, Metamorphoses I.1-4 and Virgil, Aeneid I.1-4: each passage whole, and line by line. Two texts:
plain (as the editions print it) and with the long vowels marked by macrons. The style prompt asks for
restored Classical pronunciation, normal word stress, long vowels held.

Writes audio-pilot/latin-gemini/<model>__<voice>__<text>/<work>[-<n>].mp3 and log.json (every request,
with Google's error text when one is refused). Env: GOOGLE_TTS_KEY.
"""
import base64, json, os, subprocess, sys, tempfile, time, urllib.request, urllib.error

KEY = os.environ["GOOGLE_TTS_KEY"]
GKEY = os.environ.get("GEMINI_API_KEY") or KEY      # an AI Studio key, for the Gemini API route
OUT = "audio-pilot/latin-gemini"
MACRON = {
    "ovid": ["In nova fert animus mūtātās dīcere fōrmās",
             "corpora; dī, coeptīs (nam vōs mūtāstis et illās)",
             "adspīrāte meīs prīmāque ab orīgine mundī",
             "ad mea perpetuum dēdūcite tempora carmen."],
    "virgil": ["Arma virumque canō, Trōiae quī prīmus ab ōrīs",
               "Ītaliam, fātō profugus, Lāvīniaque vēnit",
               "lītora, multum ille et terrīs iactātus et altō",
               "vī superum saevae memorem Iūnōnis ob īram;"],
}
PLAIN = {w: [l.translate(str.maketrans("āēīōūĀĒĪŌŪ", "aeiouAEIOU")) for l in ls] for w, ls in MACRON.items()}
PROMPT = ("Read this Latin poetry aloud in the restored Classical pronunciation of Cicero's time: c and g always hard, "
          "v like English w, ae like the English word 'eye', every letter sounded, long vowels held clearly longer than "
          "short ones. Use normal Latin word stress; do not chant the meter. A calm, clear, unhurried voice, like a "
          "scholar reading to students.")
MODELS = ["gemini-2.5-pro-tts", "gemini-2.5-flash-tts"]
VOICES = ["Charon", "Kore"]
LANGS = ["la-VA"]


def synth(model, voice, text):
    errs = []
    for ver in ("v1", "v1beta1"):
        for lang in LANGS:
            body = {"input": {"prompt": PROMPT, "text": text},
                    "voice": {"languageCode": lang, "name": voice, "modelName": model},
                    "audioConfig": {"audioEncoding": "MP3"}}
            req = urllib.request.Request(f"https://texttospeech.googleapis.com/{ver}/text:synthesize?key={KEY}",
                                         data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=180) as r:
                    return base64.b64decode(json.load(r)["audioContent"]), f"{ver} {lang}", errs
            except urllib.error.HTTPError as e:
                errs.append(f"{ver} {lang}: {e.code} {e.read().decode(errors='replace')[:300]}")
            except Exception as e:
                errs.append(f"{ver} {lang}: {e}")
    # Route 2: the Gemini API itself (generativelanguage), which takes the same kind of key
    gm = {"gemini-2.5-pro-tts": "gemini-2.5-pro-preview-tts", "gemini-2.5-flash-tts": "gemini-2.5-flash-preview-tts"}.get(model, model)
    body = {"contents": [{"parts": [{"text": PROMPT + "\n\n" + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{gm}:generateContent?key={GKEY}",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            part = json.load(r)["candidates"][0]["content"]["parts"][0]["inlineData"]
        pcm = base64.b64decode(part["data"])
        rate = 24000
        m = __import__("re").search(r"rate=(\d+)", part.get("mimeType", ""))
        if m:
            rate = int(m.group(1))
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "-",
                            "-b:a", "64k", f.name], input=pcm, check=True)
            return open(f.name, "rb").read(), "gemini-api " + gm, errs
    except urllib.error.HTTPError as e:
        errs.append(f"gemini-api {gm}: {e.code} {e.read().decode(errors='replace')[:400]}")
    except Exception as e:
        errs.append(f"gemini-api {gm}: {e}")
    return None, None, errs


def main():
    log = []
    for model in MODELS:
        for voice in VOICES:
            for tname, texts in (("macrons", MACRON), ("plain", PLAIN)):
                d = os.path.join(OUT, f"{model}__{voice}__{tname}")
                for w, lines in texts.items():
                    jobs = [(f"{w}.mp3", "\n".join(lines))] + [(f"{w}-{n}.mp3", l) for n, l in enumerate(lines)]
                    for fn, text in jobs:
                        audio, how, errs = synth(model, voice, text)
                        ent = {"model": model, "voice": voice, "text": tname, "file": fn, "ok": bool(audio), "via": how, "errors": errs}
                        print(json.dumps(ent, ensure_ascii=False)[:500])
                        log.append(ent)
                        if audio:
                            os.makedirs(d, exist_ok=True)
                            open(os.path.join(d, fn), "wb").write(audio)
                        elif not any(e["ok"] for e in log if e["model"] == model):
                            break            # the model refuses outright: do not spend more requests on it
                        time.sleep(1)
    os.makedirs(OUT, exist_ok=True)
    json.dump({"prompt": PROMPT, "macrons": MACRON, "plain": PLAIN, "requests": log},
              open(os.path.join(OUT, "log.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", sum(e["ok"] for e in log), "of", len(log))


if __name__ == "__main__":
    main()
