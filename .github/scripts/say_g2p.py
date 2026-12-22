#!/usr/bin/env python3
"""Sound tables for reading layers with no g2p of their own (2026-12-08): a romanized or respelled `say`
reading -> per-word IPA for the German carrier voice (de-DE, as Greek, Latin, Akkadian). First made for the
sample readings (voices_pilot.py); the Bardo Thodol is voiced with it (Zev's pick, 2026-12-08).
Languages: egy (Egyptological respelling), uga, luw, hit, sux, pal, xng, bod (Lhasa-style respelling).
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
    # Hittite (2026-12-08): the classroom reading Hittitologists use aloud: š as sh, z = [ts], ḫ = velar
    # fricative [x], plene-written vowels long (macron in `say`), doubled consonants held; word-signs are said
    # as written (LUGAL-uš "lugaluš", I-NA "ina").
    "hit": dict(dig={"z": "ts", "h": "x"}, stress="heavy"),
    # Sumerian: conventional readings, ĝ = [ŋ], ḫ = [x]; sign indices dropped.
    "sux": dict(dig={}, stress="last"),
    # Middle Persian (MacKenzie's transcription): č ǰ x γ š ž; stress on the last syllable.
    "pal": dict(dig={"c": "tʃ"}, stress="last"),
    # Middle Mongol (Shiratori's reading): q and γ back fricatives, č ǰ affricates, front ö ü; initial stress.
    "xng": dict(dig={"q": "x", "γ": "g", "j": "dʒ", "ž": "dʒ"}, stress="first"),
    # Classical Tibetan, the say layer's Lhasa-style respelling (zapchö, rangdröl): ch [tʃ], zh [ʒ], ny, ng.
    # Old Persian (Behistun, 2026-12-15): King & Thompson's readings in today's letters. c [tʃ], j [dʒ], x [x],
    # θ as th in thin (the carrier has no θ: nearest s), ç a θr-like sound (K&T read it tr; carrier tr); stress
    # unknown, the heavy-syllable rule as for Akkadian.
    "peo": dict(dig={"c": "tʃ", "j": "dʒ", "θ": "s", "ç": "tr"}, stress="heavy"),
    "bod": dict(dig={"ch": "tʃ", "zh": "ʒ", "ny": "nj", "ng": "ŋ", "ts": "ts", "dz": "dz", "ph": "p", "th": "t",
                     "kh": "k", "j": "dʒ", "sh": "ʃ", "ky": "kj", "gy": "gj"}, stress="first"),
}


def _segs(word, lang):
    w = U.normalize("NFC", word.lower())
    w = re.sub(r"[₀-₉0-9{}\[\]().…,;:!?=\-–—“”‘]", "", w)
    w = w.replace("γ̇", "γ")
    w = "".join(ch for ch in U.normalize("NFD", w) if U.category(ch) != "Mn" or ch in "\u0304\u0302\u030c\u0307\u0308\u0301\u0327")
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
    if lang == "gcy":                     # Arcado-Cypriot Greek (Idalion tablet, 2026-12-15): Greek letters
        from cypriot_g2p import ipa as _gcy
        return _gcy(word)
    if lang == "nav":                     # Navajo (The Story of an Orphan, 2026-12-22)
        from navajo_g2p import ipa as _nav
        return _nav(word)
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
    return res.replace("tsˈts", "ˈts").replace("tsts", "ts")




# ---------------------------------------------------------------- the conventions' own sounds (2026-12-08)
# What each convention says the sounds ARE, before any voice's limits: the reference the phoneme check
# (phone_score.py) scores every sample against. The carrier tables above give their nearest German sound
# (ġ -> g, ʿ -> nothing); here ġ is [ɣ], ʿ [ʕ], ḥ [ħ], ṯ [θ], and so on.
IDEAL_C = {"ʾ": "ʔ", "ʿ": "ʕ", "ḥ": "ħ", "ḫ": "x", "ġ": "ɣ", "γ": "ɣ", "ṯ": "θ", "ḏ": "ð", "ẓ": "θˤ", "ṣ": "sˤ",
           "ṭ": "tˤ", "q": "q"}
IDEAL_LANG = {"peo": {"θ": "θ", "ç": "θr"}, "xng": {"q": "q", "γ": "ɣ"}, "pal": {}, "uga": {}, "luw": {}, "sux": {}, "egy": {}, "bod": {}, "hit": {}}


def ideal_ipa(word, lang):
    """IPA of one word in the convention itself: no carrier substitutions, length kept, geminates kept."""
    if lang == "gcy":                     # the Greek reconstruction's own sounds: aspirates as such
        from cypriot_g2p import ideal_ipa as _gcy
        return _gcy(word)
    if lang == "nav":
        from navajo_g2p import ideal_ipa as _nav
        return _nav(word)
    w = U.normalize("NFC", word.lower()).replace("γ̇", "γ")
    w = re.sub(r"[₀-₉0-9{}\[\]().…,;:!?=\-–—“”‘]", "", w)
    dig = dict(LANG[lang]["dig"]); dig.update(IDEAL_LANG.get(lang, {}))
    out, i = "", 0
    while i < len(w):
        two = w[i:i + 2]
        if len(two) == 2 and two in dig:
            out += dig[two]; i += 2; continue
        ch = w[i]
        if ch in LONG_V:
            out += LONG_V[ch].rstrip("ː") + "ː"
        elif ch in SHORT_V:
            out += SHORT_V[ch]
        elif ch in dig:
            out += dig[ch]
        elif ch in IDEAL_C:
            out += IDEAL_C[ch]
        elif ch in BASE_C:
            out += BASE_C[ch]
        i += 1
    return out


# Ugaritic in fully vowelled Arabic letters (2026-12-08, Zev: "might an Arabic voice be better?"): every
# Ugaritic consonant has an Arabic letter except p (-> ب) and g (-> ج, which the voice reads [dʒ]).
UGA_AR = {"ʾ": "ء", "ʿ": "ع", "b": "ب", "g": "ج", "d": "د", "h": "ه", "w": "و", "z": "ز", "ḥ": "ح", "ṭ": "ط",
          "y": "ي", "k": "ك", "l": "ل", "m": "م", "ḏ": "ذ", "n": "ن", "ẓ": "ظ", "s": "س", "p": "ب", "ṣ": "ص",
          "q": "ق", "r": "ر", "š": "ش", "ġ": "غ", "t": "ت", "ṯ": "ث", "ḫ": "خ"}
_AR_SHORT = {"a": "َ", "i": "ِ", "u": "ُ", "e": "ِ", "o": "ُ"}
_AR_LONG = {"ā": "َا", "â": "َا", "ī": "ِي", "î": "ِي", "ê": "ِي", "ē": "ِي",
            "ū": "ُو", "û": "ُو", "ô": "ُو", "ō": "ُو"}


def uga_arabic(word):
    w = re.sub(r"[()\[\]…\-]", "", U.normalize("NFC", word.lower()))
    out, prev, i = "", None, 0
    while i < len(w):
        ch = w[i]
        if ch in UGA_AR:
            nxt = w[i + 1] if i + 1 < len(w) else ""
            if ch == prev and out.endswith("ْ"):          # geminate: shadda on the first
                out = out[:-1] + "ّ"
            else:
                base = UGA_AR[ch]
                if ch == "ʾ" and not out:                          # word-initial glottal stop: hamza on alif
                    base = "إ" if nxt in ("i", "ī", "î", "e", "ê") else "أ"
                out += base
                if not (nxt in _AR_SHORT or nxt in _AR_LONG):
                    out += "ْ"                                # sukun: no vowel follows
            prev = ch
        elif ch in _AR_LONG:
            out += _AR_LONG[ch]; prev = None
        elif ch in _AR_SHORT:
            if not out:
                out += "ا"                                         # a vowel opening the word: on alif
            out += _AR_SHORT[ch]; prev = None
        i += 1
    if out.endswith("ْ"):
        out = out[:-1]
    return out
