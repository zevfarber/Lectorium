#!/usr/bin/env python3
"""Text respellings shared by the voice pilot and build_gemini.py (2026-12-09)."""
import re


def kiche_modern(s):
    """Colonial (Parra) letters -> modern K'iche' alphabet, after the conventions' modern-letters toggle."""
    s = s.replace("ꜭh", "ch'").replace("Ꜭh", "Ch'")
    for a, b in (("ꜩ", "tz"), ("Ꜩ", "Tz"), ("ꜯ", "tz'"), ("Ꜯ", "Tz'"), ("ꜭ", "k'"), ("Ꜭ", "K'"), ("ꜫ", "q'"), ("Ꜫ", "Q'")):
        s = s.replace(a, b)
    s = s.replace("ch", "\x01").replace("Ch", "\x02")
    s = re.sub(r"qu([ei])", r"k\1", s); s = re.sub(r"Qu([ei])", r"K\1", s)
    s = s.replace("c", "k").replace("C", "K")
    s = re.sub(r"\bv(?=[aeiou])", "w", s); s = re.sub(r"\bV(?=[aeiou])", "W", s)
    s = re.sub(r"(?<=[aeiou])v(?=[aeiou])", "w", s)
    s = s.replace("v", "u").replace("V", "U").replace("h", "j").replace("z", "s")
    return s.replace("\x01", "ch").replace("\x02", "Ch")
