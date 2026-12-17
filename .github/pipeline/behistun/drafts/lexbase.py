"""Shared word list for the Behistun drafts: every part's LEX (K&T word -> [(lemma, gloss)]) merged in order."""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
_CACHE = {}   # each part's own LEX, loaded once (every part's units.py calls lex() on all earlier parts)


def _part_lex(p):
    if p not in _CACHE:
        spec = importlib.util.spec_from_file_location('u_' + p.replace('-', '_'), os.path.join(HERE, p, 'units.py'))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        _CACHE[p] = getattr(m, 'LEX', {})
    return _CACHE[p]


def lex(*parts):
    L = {}
    for p in parts:
        L.update(_part_lex(p))
    return L
