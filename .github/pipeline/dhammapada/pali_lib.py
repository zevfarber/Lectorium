#!/usr/bin/env python3
"""Dhammapada (Fausbøll 1855) helpers: IAST Pali -> Devanagari, and punctuation. Set up 2026-12-06 from the
Kalpasūtra's kalpa_lib (same method: the Roman edition is the authority, the Devanagari is converted letter for letter).

Pali has no diphthongs: a vowel after a vowel keeps its own letter. Hyphens are closed up; an elision mark ’ and a
word ending in a consonant before the next word (sārañ ca, katan ti, bahum pi) close the gap, as Pali is printed in
Devanagari (सारञ्च, कतन्ति, बहुम्पि). ḷ is ळ, ḷh ळ्ह."""
import re
V = {'a': ('अ', ''), 'ā': ('आ', 'ा'), 'i': ('इ', 'ि'), 'ī': ('ई', 'ी'), 'u': ('उ', 'ु'), 'ū': ('ऊ', 'ू'), 'e': ('ए', 'े'), 'o': ('ओ', 'ो')}
C = {'kh': 'ख', 'gh': 'घ', 'ch': 'छ', 'jh': 'झ', 'ṭh': 'ठ', 'ḍh': 'ढ', 'th': 'थ', 'dh': 'ध', 'ph': 'फ', 'bh': 'भ',
     'k': 'क', 'g': 'ग', 'ṅ': 'ङ', 'c': 'च', 'j': 'ज', 'ñ': 'ञ', 'ṭ': 'ट', 'ḍ': 'ड', 'ṇ': 'ण', 't': 'त', 'd': 'द', 'n': 'न',
     'p': 'प', 'b': 'ब', 'm': 'म', 'y': 'य', 'r': 'र', 'l': 'ल', 'ḷ': 'ळ', 'v': 'व', 's': 'स', 'h': 'ह'}
VIRAMA = '्'
WORD_DEV = re.compile(r'[ऀ-ॣॱ-ॿ]+')          # the reader's Devanagari word characters


def to_dev(word):
    """One word or joined group of IAST Pali (no outer punctuation) -> Devanagari."""
    s = word.lower()
    for ch in '“”‘':                     # a quotation mark inside a joined group (katan” ti) is not written in the Devanagari
        s = s.replace(ch, '')
    s = s.replace('-', '').replace('’ ', '').replace('’', '').replace(' ', '')
    out, i, pend = [], 0, None
    while i < len(s):
        ch = s[i]
        if ch == 'ṃ':
            if pend: out.append(pend + VIRAMA); pend = None
            out.append('ं'); i += 1; continue
        two = s[i:i + 2]
        cons = C.get(two) if two in C else C.get(ch)
        if cons:
            if pend: out.append(pend + VIRAMA)
            pend = cons; i += len(two) if two in C else 1; continue
        if ch in V:
            if pend: out.append(pend + V[ch][1]); pend = None
            else: out.append(V[ch][0])
            i += 1; continue
        raise ValueError(f'cannot convert {ch!r} in {word!r}')
    if pend: out.append(pend + VIRAMA)
    return ''.join(out)


def dev_punct(p):
    """Fausbøll's punctuation as it stands in the Devanagari line: his commas, semicolons and colons are kept (as modern
    Devanagari Pali prints do); a full stop, which in this text closes a verse, becomes ॥."""
    return p.replace('.', '॥')


def split_punct(tok):
    m = re.match(r'^([“‘(\[]*)(.*?)([”’)\],.;:?!]*)$', tok)
    lead, core, trail = m.groups()
    # a trailing ’ directly after letters is an elision mark (sammant’ idha), not a closing quote — unless a quote is open
    return lead, core, trail
