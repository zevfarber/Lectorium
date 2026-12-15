#!/usr/bin/env python3
"""Old Persian (Behistun) -> IPA pins for the German carrier voice (build_pinned.py PINNED).

2026-12-15, by the phoneme check (82%; Zev's rule: the higher score wins; the Gemini sample returned no audio): the German
voice reading exact sounds from each word's `say` (King & Thompson's readings in today's letters): x [x], c [tʃ],
θ (nearest: s), ç (tr). Reconstructed number words (*aštā) are read without the star. Tables in say_g2p.py ("peo").
Words-model, as Akkadian.
"""
from xml.sax.saxutils import escape as _esc
from say_g2p import ipa as _ipa


def spoken_words(say):
    return [p for p in say.replace("=", "").replace("-", " ").split() if p]


def ipa(word):
    return _ipa(word, "peo")


def say_ipa(say):
    return " ".join(p for p in (ipa(w) for w in spoken_words(say)) if p)


def _ph(p, say):
    return '<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (_esc(p, {'"': "&quot;"}), _esc(say))


def sentence_ssml(s):
    parts = []
    for w in s.get("words", []):
        say = (w.get("say") or "").strip()
        if w.get("br") and parts:   # this word starts a new verse line
            parts.append(",")
        for sw in spoken_words(say):
            p = ipa(sw)
            if p:
                parts.append(_ph(p, sw))
    return "<speak>" + " ".join(parts) + "</speak>"


def word_ipa_map(story, word_key):
    out = {}
    for s in story["sentences"]:
        for w in s.get("words", []):
            say = (w.get("say") or "").strip()
            if say:
                out.setdefault(word_key(say), say_ipa(say))
    return out
