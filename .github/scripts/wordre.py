#!/usr/bin/env python3
"""The reader's word splitter, in Python — ONE copy, imported by everything that counts words.

reader.html decides what a tappable word is (WORD_CLASS / HAN_CLASS / WORD_RE, near the top of
its script). Karaoke timings are one [start, end] per such word, so any script that produces or
checks align.json must split a sentence exactly as the reader does.

WHY THIS FILE EXISTS. align_dtw.py used to carry its own, Latin-only copy of the class. When the
reader learned Greek, Cyrillic, Mongolian, Arabic and Devanagari, that copy was never updated, and
on 2026-09-20 the first Arabic texts (the Nights) came back with a clip for every sentence and an
EMPTY timing list for every sentence: no Arabic letter matched, so every sentence had "no words".
Nothing failed, because zero timings for zero tokens is self-consistent. The clips could play but
could not highlight or seek.

When reader.html's WORD_CLASS changes, change it here too — and only here.
"""
import re

WORD_CLASS = (
    'A-Za-zÀ-ÖØ-öø-ÿĀ-ɏ̀-ͯḀ-ỿ'
    # Latin Extended-D: the Popol Vuh manuscript's colonial letters ꜩ ꜫ ꜭ ꜯ are letters inside a word
    # (reader.html since 2026-10-26; copied here 2026-11-20, when the Popol Vuh went on the queue).
    '\uA720-\uA7FF'
    # Spacing modifier letters and superscript n (2026-12-22): Hewitt's Mohawk marks nasal vowels (ⁿ), breath,
    # glottal stop and stress (ʻ ʽ ˊ) inside the word. Mirrors reader.html.
    '\u02B0-\u02FF\u207F'
    # Greek, Cyrillic, Greek Extended, Mongolian + its invisible shaping controls
    'Ά-ϿЀ-ӿἀ-῿ᠠ-ᡷ᠋-᠎'
    # Coptic (2026-12-30): U+2C80-2CE4, 2CEB-2CF3; ϣ ϥ ϩ ϫ ϭ ϯ are already in the Greek range above. Mirrors reader.html.
    '\u2C80-\u2CE4\u2CEB-\u2CF3'
    # Arabic: letters, tatweel and tashkil (part of the word); not U+0600-061F, not digits/punct.
    'ؠ-ٰٟ-ۓە-ۭ'
    # Devanagari: letters, vowel signs, virama, anusvara/visarga, avagraha; not danda or digits.
    'ऀ-ॣॱ-ॿ'
    # Hebrew: letters, vowel points and accents (part of the word), geresh/gershayim (abbreviations);
    # not maqaf U+05BE, paseq U+05C0, sof pasuq U+05C3. Mirrors reader.html (2026-10-08).
    '\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7\u05D0-\u05EA\u05F0-\u05F4'
    # Syriac: letters and points; not the stops U+0700-070D. Mirrors reader.html (2026-12-30).
    '\u0710-\u074F'
    # Phoenician letters U+10900-1091B (reader.html matches them as surrogate pairs); not the divider U+1091F.
    '\U00010900-\U0001091B'
    # Avestan letters U+10B00-10B35, as in reader.html; not the stops U+10B39-10B3F.
    '\U00010B00-\U00010B35'
    # Hangul (Korean, 2026-11-22), as in reader.html: syllables, conjoining jamo (old syllables such as ᄒᆞ
    # are spelled with them), Extended-A/B, compatibility letters, and the repeat mark 〻 (U+303B).
    '\u1100-\u11FF\u3131-\u318E\u303B\uA960-\uA97F\uAC00-\uD7A3\uD7B0-\uD7FF'
)
HAN_CLASS = '㐀-䶿一-鿿豈-﫿'
WORD_RE = re.compile('[' + HAN_CLASS + ']|[' + WORD_CLASS + ']+(?:[-\\[\\]()][' + WORD_CLASS + ']+)*')


def sent_tokens(s):
    """One token per unit the reader can highlight and seek to.

    Words-model stories (Han, hieroglyphs, cuneiform, Sanskrit) carry an explicit `words` array,
    and their .word[data-wi] indices are positions in THAT array, not WORD_RE matches — so the
    timings must be built from it or karaoke lands on the wrong unit. Punctuation glyphs are
    dropped: written, but not spoken.
    """
    if s.get("words"):
        return ["".join(g.get("s", "") for g in w.get("glyphs", []) if g.get("role") != "punct")
                for w in s["words"]]
    return WORD_RE.findall(s["t"])
