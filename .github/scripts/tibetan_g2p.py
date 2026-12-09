#!/usr/bin/env python3
"""Classical Tibetan (Bardo Thodol) -> IPA pins for the German carrier voice (build_pinned.py PINNED).

Zev's pick, 2026-12-08, from audio-pilot/voices.html (option A): the German voice reading exact sounds made
from each word's `say`, the Lhasa-style respelling that Tibetan lamas use reciting religious texts
(zapchö, rangdröl): ch [tʃ], zh [ʒ], ny [nj], ng [ŋ], ö ü front rounded, é [e]; aspiration and tone are not
rendered (the carrier has neither). Stress on the first syllable. Tables in say_g2p.py (lang "bod").
Words-model, as Akkadian: the unit is spoken word by word from words[].say, one timing per words[] entry.
"""
from xml.sax.saxutils import escape as _esc
from say_g2p import ipa as _ipa


def spoken_words(say):
    return [p for p in say.replace("-", " ").split() if p]


def ipa(word):
    return _ipa(word, "bod")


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
