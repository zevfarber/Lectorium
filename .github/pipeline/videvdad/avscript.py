"""Avestan transliteration (Hoffmann's letters, as in conventions.md) -> Avestan script (U+10B00 block)."""
import unicodedata
N = lambda s: unicodedata.normalize('NFD', s)
MAP = {'a': 0, 'ā': 1, 'å': 2, 'ā̊': 3, 'ą': 4, 'ą̇': 5, 'ə': 6, 'ə̄': 7, 'e': 8, 'ē': 9, 'o': 10, 'ō': 11, 'i': 12, 'ī': 13,
       'u': 14, 'ū': 15, 'k': 16, 'x': 17, 'x́': 18, 'xᵛ': 19, 'g': 20, 'ġ': 21, 'γ': 22, 'c': 23, 'j': 24, 't': 25, 'θ': 26, 'd': 27,
       'δ': 28, 't̰': 29, 'p': 30, 'f': 31, 'b': 32, 'β': 33, 'ŋ': 34, 'ŋ́': 35, 'ŋᵛ': 36, 'n': 37, 'ń': 38, 'ṇ': 39, 'm': 40, 'm̨': 41, 'ẏ': 42, 'y': 43, 'v': 44,
       'r': 45, 's': 47, 'z': 48, 'š': 49, 'ž': 50, 'š́': 51, 'ṣ̌': 52, 'h': 53}
KEYS = sorted(((N(k), chr(0x10B00 + v)) for k, v in MAP.items()), key=lambda x: -len(x[0]))


def script(s):
    s, out, i = N(s), '', 0
    while i < len(s):
        for k, v in KEYS:
            if s.startswith(k, i) and not (i + len(k) < len(s) and unicodedata.combining(s[i + len(k)])):
                out += v; i += len(k); break
        else:
            if s[i].isalpha() or unicodedata.combining(s[i]):
                raise ValueError(f'no Avestan letter for {s[i]!r} in {s!r}')
            out += s[i]; i += 1
    return out
