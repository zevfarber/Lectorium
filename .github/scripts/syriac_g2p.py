#!/usr/bin/env python3
"""Syriac (Paradise of the Fathers) for the voices: from each unit's `tr`, which syr.py makes from the printed vowels.

In use: the German voice reading `ipa` (build_pinned.py), first of ten in the phoneme check of 2027-01-02 (syriac_trial.py;
scores in .github/pipeline/paradise/voice.md). It takes θ and ð, though German has neither.

Three readings of one word:
  ideal_ipa   the convention's own sounds, classical East Syriac: ḇ as w, ḥ and ḵ as ch in loch, ṯ ḏ as in thin, this;
  ipa         the nearest sounds a carrier voice has (de, en, es), for per-word IPA pins;
  arabic      fully vowelled Arabic letters, for an Arabic voice (after say_g2p.uga_arabic).
`tr` writes doubled consonants once. They are restored here: a short a or e before one consonant and a vowel
means that the consonant is doubled (ṣalī = ṣallī), except for the throat sounds, r, and a soft letter.
Stress is on the last syllable but one.
"""
import os, re, sys, unicodedata as U
from xml.sax.saxutils import escape as _esc

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline", "paradise"))
import syr                                             # noqa: E402  the transliteration, one copy

V = "aāeēiīoōuū"
LETTER = re.compile(r"p̄|[^\W\d_]|[ʾʿ]")
NO_DOUBLE = set("ʾʿhḥrḇḡḏḵṯ") | {"p̄"}
ONE = re.compile(r"(?:emar|ezal)(?:w|t|ṯ|n|$)")        # the e of ʾemar "he said", ʾezal "he went" only carries the ʾ
IDEAL = {"ʾ": "ʔ", "b": "b", "ḇ": "w", "g": "g", "ḡ": "ɣ", "d": "d", "ḏ": "ð", "h": "h", "w": "w", "z": "z", "ḥ": "x", "ṭ": "tˤ",
         "y": "j", "k": "k", "ḵ": "x", "l": "l", "m": "m", "n": "n", "s": "s", "ʿ": "ʕ", "p": "p", "p̄": "f", "ṣ": "sˤ", "q": "q",
         "r": "r", "š": "ʃ", "t": "t", "ṯ": "θ"}
VOW = {"a": "a", "ā": "aː", "e": "ɛ", "ē": "eː", "i": "i", "ī": "iː", "o": "ɔ", "ō": "oː", "u": "u", "ū": "uː"}
CARRIER = {
    "de": dict({k: IDEAL[k] for k in "bghdzlmnsprtk"}, **{"ʾ": "", "ʿ": "", "ḇ": "w", "ḡ": "g", "ḏ": "ð", "w": "w", "ḥ": "x", "ṭ": "t", "y": "j",
               "ḵ": "x", "p̄": "f", "ṣ": "s", "q": "k", "š": "ʃ", "ṯ": "θ"}),
    "en": dict({k: IDEAL[k] for k in "bghdzlmnspwtk"}, **{"ʾ": "", "ʿ": "", "ḇ": "w", "ḡ": "g", "ḏ": "ð", "ḥ": "h", "ṭ": "t", "y": "j",
               "ḵ": "k", "p̄": "f", "ṣ": "s", "q": "k", "r": "ɹ", "š": "ʃ", "ṯ": "θ"}),
    "es": dict({k: IDEAL[k] for k in "bgdlmnsprtk"}, **{"ʾ": "", "ʿ": "", "ḇ": "w", "w": "w", "ḡ": "g", "ḏ": "d", "h": "x", "z": "s", "ḥ": "x",
               "ṭ": "t", "y": "j", "ḵ": "x", "p̄": "f", "ṣ": "s", "q": "k", "š": "tʃ", "ṯ": "θ"}),
}
CV = {"de": {"a": "a", "ā": "aː", "e": "ɛ", "ē": "e", "i": "ɪ", "ī": "iː", "o": "ɔ", "ō": "o", "u": "ʊ", "ū": "u"},
      "en": {"a": "ɑ", "ā": "ɑ", "e": "ɛ", "ē": "eɪ", "i": "ɪ", "ī": "i", "o": "ɔ", "ō": "oʊ", "u": "ʊ", "ū": "u"},
      "es": {k: U.normalize("NFD", k)[0] for k in V}}
AR = {"ʾ": "ء", "b": "ب", "ḇ": "و", "g": "ج", "ḡ": "غ", "d": "د", "ḏ": "ذ", "h": "ه", "w": "و", "z": "ز", "ḥ": "خ", "ṭ": "ط", "y": "ي",
      "k": "ك", "ḵ": "خ", "l": "ل", "m": "م", "n": "ن", "s": "س", "ʿ": "ع", "p": "ب", "p̄": "ف", "ṣ": "ص", "q": "ق", "r": "ر", "š": "ش",
      "t": "ت", "ṯ": "ث"}
AR_PERSIAN = {"g": "گ", "p": "پ"}                       # two letters the Arabic voice may or may not know
SHORT = {"a": "َ", "e": "ِ", "i": "ِ", "o": "ُ", "u": "ُ"}
LONG = {"ā": "َا", "ē": "ِي", "ī": "ِي", "ō": "ُو", "ū": "ُو"}


def letters(w):
    """The word as letters, doubled consonants written twice."""
    L = LETTER.findall(U.normalize("NFC", w.lower()))
    out = []
    for i, c in enumerate(L):
        out.append(c)
        if c not in V and c not in NO_DOUBLE and 0 < i < len(L) - 1 and L[i - 1] in "aeu" and L[i + 1] in V and not (ONE.match("".join(L[i - 1:])) and (i < 2 or L[i - 2] not in "ntm")):
            out.append(c)
    return out


def ideal_ipa(w):
    return "".join(VOW.get(c) or IDEAL[c] for c in letters(w))


def ipa(w, lang="de"):
    L = letters(w)
    at = [i for i, c in enumerate(L) if c in V]
    start = -1
    if len(at) > 1:
        start = at[-2]
        if start and L[start - 1] not in V:
            start -= 1                                 # the stressed syllable opens with its consonant
            if at[-2] == 1 or len(at) == 2:
                start = 0
    out = ""
    for i, c in enumerate(L):
        out += ("ˈ" if i == start else "") + (CV[lang].get(c) if c in V else CARRIER[lang][c])
    return out


def arabic(w, persian=False):
    table = dict(AR, **(AR_PERSIAN if persian else {}))
    L, out, i = letters(w), "", 0
    while i < len(L):
        c, nxt = L[i], L[i + 1] if i + 1 < len(L) else ""
        if c in V:
            if not out:
                out += "آ" if c == "ā" else ("إ" if c in "eēiī" else "أ")
                out += "" if c == "ā" else (SHORT.get(c) or LONG[c])
            else:
                out += SHORT.get(c) or LONG[c]
        else:
            if c == "ʾ" and not out:
                out += "إ" if nxt in "eēiī" and nxt else "أ"
            else:
                out += table[c]
            if nxt == c:
                out += "ّ"; i += 1
            elif nxt and nxt not in V:
                out += "ْ"
        i += 1
    return out


WORD = re.compile(r"[^\s.,:;?!]+")


def sentence_ssml(s, lang="de"):
    out, pos, t = "", 0, s["tr"]
    for m in WORD.finditer(t):
        out += t[pos:m.start()].replace(":", ",") + '<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (
            _esc(ipa(m[0], lang), {'"': "&quot;"}), _esc(U.normalize("NFD", m[0]).encode("ascii", "ignore").decode() or "a"))
        pos = m.end()
    return "<speak>" + out + t[pos:].replace(":", ",") + "</speak>"


def word_ipa_map(story, word_key):
    """{glossary key: pins} for the word clips; a number is its number word or words."""
    return {word_key(w): " ".join(ipa(x) for x in syr.word(w).split())
            for s in story["sentences"] for w in syr.WORD.findall(s["t"])}


def sentence_arabic(t, persian=False):
    return WORD.sub(lambda m: arabic(m[0], persian), t).replace(":", "،")


if __name__ == "__main__":
    for w in sys.argv[1:]:
        print(w, "".join(letters(w)), ideal_ipa(w), *(ipa(w, x) for x in CARRIER), arabic(w))
