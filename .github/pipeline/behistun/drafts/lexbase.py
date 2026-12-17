"""Shared word list for the Behistun drafts: every part's LEX (K&T word -> [(lemma, gloss)]) merged in order."""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))


def lex(*parts):
    L = {}
    for p in parts:
        spec = importlib.util.spec_from_file_location('u_' + p.replace('-', '_'), os.path.join(HERE, p, 'units.py'))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        L.update(getattr(m, 'LEX', {}))
    return L
