#!/usr/bin/env python3
"""Arcado-Cypriot Greek (the Idalion tablet, 2026-12-15) -> IPA pins for the German carrier voice.

The tablet is written in the Cypriot syllabary; each word's `say` is its Greek reading in Greek letters
(after Buck 1910). The convention is the reconstructed classical Greek Lectorium uses for Homer (greek_g2p.py,
after Allen, Vox Graeca), with the sounds the Cypriot spelling shows: ϝ = [w], j = [j]. Letters the tablet does
not write but the editors supply in brackets — unwritten nasals τὰ(ν), abbreviations τά(λαντον) — are spoken.
Words-model, as Akkadian and Luwian: build_pinned.py builds the SSML from words[].say.
"""
import re
from xml.sax.saxutils import escape as _esc
import greek_g2p as G


def spoken_words(say):
    s = re.sub(r"[()΄'’]", "", say or "")
    return [p for p in s.split() if re.search(r"[^\W\d_]", p)]


def ipa(word):
    return G.ipa(re.sub(r"[()΄'’]", "", word))


def ideal_ipa(word):
    """The convention's own sounds for the phoneme check: aspirates written ʰ (the carrier gets stop + h)."""
    return ipa(word).replace("ph", "pʰ").replace("th", "tʰ").replace("kh", "kʰ")


def say_ipa(say):
    return " ".join(p for p in (ipa(w) for w in spoken_words(say)) if p)


def _ph(p, say):
    return '<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (_esc(p, {'"': "&quot;"}), _esc(say))


def sentence_ssml(s):
    parts = []
    for w in s.get("words", []):
        for sw in spoken_words(w.get("say") or ""):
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


if __name__ == "__main__":
    import sys
    for w in sys.argv[1:]:
        print(w, ipa(w), ideal_ipa(w))
