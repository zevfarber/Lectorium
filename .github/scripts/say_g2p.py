#!/usr/bin/env python3
"""Sound tables for reading layers with no g2p of their own (2026-12-08): a romanized or respelled `say`
reading -> per-word IPA for the German carrier voice (de-DE, as Greek, Latin, Akkadian). First made for the
sample readings (voices_pilot.py); the Bardo Thodol is voiced with it (Zev's pick, 2026-12-08).
Languages: egy (Egyptological respelling), uga, luw, sux, pal, xng, bod (Lhasa-style respelling).
"""
import re, unicodedata as U

# The carrier's accepted set (probed for Akkadian/Norse): a aː ɛ e ɪ iː ʊ u ɔ o ø y ʏ, b d g k p t l m n r
# s z ʃ ʒ x h f v w j ŋ ts tʃ dʒ. Sounds outside it are given their nearest member; the page says which.
BASE_C = {"b": "b", "d": "d", "g": "g", "k": "k", "p": "p", "t": "t", "l": "l", "m": "m", "n": "n", "r": "r",
          "s": "s", "z": "z", "f": "f", "v": "v", "w": "w", "y": "j", "h": "h", "x": "x", "š": "ʃ", "ž": "ʒ",
          "č": "tʃ", "ǰ": "dʒ", "ḫ": "x", "ḥ": "h", "q": "k", "ṣ": "ts", "ṭ": "t", "ġ": "g", "γ": "g",
          "ṅ": "ŋ", "ĝ": "ŋ", "ʾ": "", "ʿ": "", "'": "", "’": "", "ṯ": "ʃ", "ḏ": "d", "ẓ": "ts", "c": "k", "j": "j"}
SHORT_V = {"a": "a", "e": "ɛ", "i": "ɪ", "o": "ɔ", "u": "ʊ", "ö": "ø", "ü": "ʏ", "é": "e", "ė": "e", "ú": "ʊ", "ù": "ʊ"}
LONG_V = {"ā": "aː", "ē": "e", "ī": "iː", "ō": "o", "ū": "u", "â": "aː", "ê": "e", "î": "iː", "ô": "o", "û": "u"}

LANG = {
    # Egyptian: the say layer is already the Egyptological respelling (kh, sh, tj, dj); vowels are the
    # conventional helping e's. Stress: first syllable, as Egyptologists read aloud.
    "egy": dict(dig={"kh": "x", "sh": "ʃ", "tj": "tʃ", "dj": "dʒ", "j": "dʒ"}, stress="first"),
    # Ugaritic: conventional vocalized reading; ṯ as [ʃ] (its later merger), ḏ [d], ġ [g], emphatics plain.
    "uga": dict(dig={}, stress="heavy"),
    # Luwian (Melchert-style): z = [ts], h = velar fricative [x]; clitic chains read as one word.
    "luw": dict(dig={"z": "ts", "h": "x"}, stress="heavy"),
    # Sumerian: conventional readings, ĝ = [ŋ], ḫ = [x]; sign indices dropped.
    "sux": dict(dig={}, stress="last"),
    # Middle Persian (MacKenzie's transcription): č ǰ x γ š ž; stress on the last syllable.
    "pal": dict(dig={"c": "tʃ"}, stress="last"),
    # Middle Mongol (Shiratori's reading): q and γ back fricatives, č ǰ affricates, front ö ü; initial stress.
    "xng": dict(dig={"q": "x", "γ": "g", "j": "dʒ", "ž": "dʒ"}, stress="first"),
    # Classical Tibetan, the say layer's Lhasa-style respelling (zapchö, rangdröl): ch [tʃ], zh [ʒ], ny, ng.
    "bod": dict(dig={"ch": "tʃ", "zh": "ʒ", "ny": "nj", "ng": "ŋ", "ts": "ts", "dz": "dz", "ph": "p", "th": "t",
                     "kh": "k", "j": "dʒ", "sh": "ʃ", "ky": "kj", "gy": "gj"}, stress="first"),
}


def _segs(word, lang):
    w = U.normalize("NFC", word.lower())
    w = re.sub(r"[₀-₉0-9{}\[\]().…,;:!?=\-–—“”‘]", "", w)
    w = w.replace("γ̇", "γ")
    w = "".join(ch for ch in U.normalize("NFD", w) if U.category(ch) != "Mn" or ch in "\u0304\u0302\u030c\u0307\u0308\u0301")
    w = U.normalize("NFC", w)
    dig = LANG[lang]["dig"]
    out, i = [], 0
    while i < len(w):
        two = w[i:i + 2]
        if two in dig and len(two) == 2:
            out.append(("C", dig[two])); i += 2; continue
        ch = w[i]
        if ch in LONG_V:
            out.append(("V", LONG_V[ch], True))
        elif ch in SHORT_V:
            out.append(("V", SHORT_V[ch], False))
        elif ch in dig:
            out.append(("C", dig[ch]))
        elif ch in BASE_C:
            if BASE_C[ch]:
                out.append(("C", BASE_C[ch]))
        i += 1
    return out


def ipa(word, lang):
    segs = _segs(word, lang)
    vidx = [k for k, s in enumerate(segs) if s[0] == "V"]
    if not vidx:
        return ""
    # syllable starts: each vowel takes the one consonant before it (if any) as onset
    starts = []
    for n, v in enumerate(vidx):
        if n == 0:
            starts.append(0)
        else:
            prev = vidx[n - 1]
            starts.append(v - 1 if v - 1 > prev else v)
    syls = [segs[starts[n]:(starts[n + 1] if n + 1 < len(starts) else len(segs))] for n in range(len(starts))]
    rule = LANG[lang]["stress"]
    if rule == "first" or len(syls) == 1:
        st = 0
    elif rule == "last":
        st = len(syls) - 1
    else:  # heavy: last non-final heavy syllable (long vowel or closed), else first (the Akkadian rule)
        st = 0
        for k in range(len(syls) - 2, -1, -1):
            s = syls[k]
            if any(x[0] == "V" and x[2] for x in s) or s[-1][0] == "C":
                st = k; break
    res = ""
    for k, s in enumerate(syls):
        piece = "".join(x[1] for x in s)
        res += ("ˈ" if k == st and len(syls) > 1 else "") + piece
    for c in ("b", "d", "g", "k", "p", "t", "l", "m", "n", "r", "s", "z", "ʃ", "x", "f", "w", "h"):
        res = res.replace(c + "ˈ" + c, "ˈ" + c).replace(c + c, c)
    return res


