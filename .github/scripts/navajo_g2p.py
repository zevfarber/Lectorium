"""Navajo (standard spelling) -> IPA, for the voice check of "The Story of an Orphan" (2026-12-22).

`ideal` is the language's own sounds (after the usual description: b d g plain unaspirated, written here with the
letters' own symbols; ejectives; ł as the breathed l; gh as a voiced back fricative; ʼ as a glottal stop). `ipa` gives the
German carrier voice's nearest sounds: it has no ejectives, no ł, no glottal stop, no nasal vowels and no tone, so those
are lost there. Tone and nasality are not scored by phone_score.py either.
"""
import re, unicodedata as U

IDEAL = [("chʼ", "tʃʼ"), ("tłʼ", "tɬʼ"), ("tsʼ", "tsʼ"), ("tʼ", "tʼ"), ("kʼ", "kʼ"), ("ch", "tʃ"), ("tł", "tɬ"), ("ts", "ts"),
         ("dz", "dz"), ("dl", "dl"), ("sh", "ʃ"), ("zh", "ʒ"), ("gh", "ɣ"), ("kw", "kw"), ("hw", "xw"), ("ł", "ɬ"), ("ʼ", "ʔ"),
         ("j", "dʒ"), ("y", "j")] + [(c, c) for c in "bdghklmnstwxz"]
CARRIER = {"ɬ": "l", "ɣ": "g", "ʔ": "", "ʼ": ""}
V = {"a": "a", "e": "ɛ", "i": "ɪ", "o": "o"}


def _clean(word):
    w = U.normalize("NFD", word.lower().replace("’", "ʼ").replace("'", "ʼ"))
    w = "".join(c for c in w if U.category(c) != "Mn")          # tone and nasal hooks
    return re.sub(r"[^a-złʼ]", "", U.normalize("NFC", w))


def _segs(word):
    w, out, i = _clean(word), [], 0
    while i < len(w):
        if w[i] in V:
            long_ = i + 1 < len(w) and w[i + 1] == w[i]
            out.append(("V", {"a": "aː", "e": "e", "i": "iː", "o": "o"}[w[i]] if long_ else V[w[i]]))
            i += 2 if long_ else 1
            continue
        for a, b in IDEAL:
            if w.startswith(a, i):
                out.append(("C", b)); i += len(a); break
        else:
            i += 1
    return out


def ideal_ipa(word):
    return "".join(s for _, s in _segs(word))


def ipa(word):
    s = ideal_ipa(word)
    for a, b in CARRIER.items():
        s = s.replace(a, b)
    return s
