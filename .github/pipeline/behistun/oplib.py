"""Old Persian script helpers for the Behistun inscription (2026-12-15).

The cuneiform is never typed: it is generated from King & Thompson's (1907) transliteration by the
spelling rules of the Old Persian script, then checked by eye against their printed cuneiform.

K&T notation (source/kt1907-*.txt):
  â  long a (written with the a-sign after the syllable)     kh = x     th = θ     š c j as usual
  tr = the sign ç in the words listed in CWORDS (puça "son", xšaça "kingdom"); elsewhere t + r
  (i)/(u) after a consonant: the Ci/Cu sign without a following i/u-sign;   (m) (n): a nasal the script does not write
  [ ] restored by K&T;  […] lost and not restored;  a hyphen at a line end: the word runs on to the next line
Spelling rules (the script itself):
  a consonant + a -> its Ca sign;  + â -> Ca + a;  + i -> Ci sign (d m v j have one) else Ca, then i;
  + u -> Cu sign (k g t d n m r have one) else Ca, then u;  a consonant with no vowel -> its Ca sign;
  a vowel at the start of a word or after a vowel -> a / i / u.
"""
import re

SIGNS = {  # key: (glyph, transliteration)
 'a': ('𐎠', 'a'), 'i': ('𐎡', 'i'), 'u': ('𐎢', 'u'),
 'ka': ('𐎣', 'ka'), 'ku': ('𐎤', 'ku'), 'ga': ('𐎥', 'ga'), 'gu': ('𐎦', 'gu'), 'xa': ('𐎧', 'xa'),
 'ca': ('𐎨', 'ca'), 'ja': ('𐎩', 'ja'), 'ji': ('𐎪', 'ji'), 'ta': ('𐎫', 'ta'), 'tu': ('𐎬', 'tu'),
 'da': ('𐎭', 'da'), 'di': ('𐎮', 'di'), 'du': ('𐎯', 'du'), 'θa': ('𐎰', 'θa'), 'pa': ('𐎱', 'pa'),
 'ba': ('𐎲', 'ba'), 'fa': ('𐎳', 'fa'), 'na': ('𐎴', 'na'), 'nu': ('𐎵', 'nu'), 'ma': ('𐎶', 'ma'),
 'mi': ('𐎷', 'mi'), 'mu': ('𐎸', 'mu'), 'ya': ('𐎹', 'ya'), 'va': ('𐎺', 'va'), 'vi': ('𐎻', 'vi'),
 'ra': ('𐎼', 'ra'), 'ru': ('𐎽', 'ru'), 'la': ('𐎾', 'la'), 'sa': ('𐎿', 'sa'), 'za': ('𐏀', 'za'),
 'ša': ('𐏁', 'ša'), 'ça': ('𐏂', 'ça'), 'ha': ('𐏃', 'ha'),
 'N1': ('𐏑', '1'), 'N2': ('𐏒', '2'), 'N10': ('𐏓', '10'), 'N20': ('𐏔', '20'), 'N100': ('𐏕', '100'),
 'DIV': ('𐏐', ''), 'LACUNA': ('[ ]', '[…]'),
}
CI = set('dmvj')
CU = set('kgtdnmr')
# words in which K&T's "tr" is the sign ç (stems)
CWORDS = ('putr', 'khšatr', 'hamitr', 'niyatr', 'âtr', 'atr', 'tritiy', 'citr')
ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50}


def roman(s):
    v = 0
    for k, ch in enumerate(s):
        x = ROMAN[ch]
        v += -x if k + 1 < len(s) and ROMAN[s[k + 1]] > x else x
    return v


def number_signs(n):
    """Old Persian figures are additive: 100s, 20s, 10, then 2s and a 1."""
    out = []
    for val, key in ((100, 'N100'), (20, 'N20'), (10, 'N10'), (2, 'N2'), (1, 'N1')):
        while n >= val:
            out.append(key); n -= val
    return out


def tokens(word):
    """K&T word -> list of (phone, flags) with flags: rest (restored), brk (a line break falls before it),
    silent (a sound the script does not write), inh (an i that the Ci sign carries alone)."""
    out, rest, brk, i = [], False, False, 0
    w = word
    ç = any(w.replace('[', '').replace(']', '').replace('|', '').lower().startswith(c.lower()) for c in CWORDS)
    while i < len(w):
        ch = w[i]
        if ch == '[': rest = True; i += 1; continue
        if ch == ']': rest = False; i += 1; continue
        if ch == '|': brk = True; i += 1; continue
        if ch == '…':
            out.append(('…', dict(rest=False, brk=brk))); brk = False; i += 1; continue
        if ch == '(':
            j = w.index(')', i); inner = w[i + 1:j]
            for c in inner:
                out.append((c.lower(), dict(rest=rest, brk=brk, silent=(c in 'mn'), inh=(c in 'iu'))))
                brk = False
            i = j + 1; continue
        low = w[i:].lower()
        if low.startswith('kh'): ph, n = 'x', 2
        elif low.startswith('th'): ph, n = 'θ', 2
        elif ç and low.startswith('tr'): ph, n = 'ç', 2
        else: ph, n = ch.lower(), 1
        # a bracket or break between the two letters of a digraph never happens in the source
        out.append((ph, dict(rest=rest, brk=brk))); brk = False
        i += n
    return out


VOW = {'a': 'a', 'â': 'a', 'i': 'i', 'î': 'i', 'u': 'u', 'û': 'u'}


def spell(word):
    """K&T word -> list of glyph dicts {key, s, tr, rest?, nl?}."""
    T = tokens(word)
    G = []
    def emit(key, fl, src):
        g = {'key': key, 'rest': fl.get('rest', False), 'nl': fl.get('brk', False)}
        G.append(g)
    k = 0
    while k < len(T):
        ph, fl = T[k]
        if ph == '…':
            emit('LACUNA', fl, ph); k += 1; continue
        if ph in VOW:
            emit(VOW[ph], fl, ph); k += 1; continue
        if fl.get('silent'):
            k += 1; continue
        nxt = T[k + 1] if k + 1 < len(T) else None
        c = ph
        if nxt and nxt[1].get('inh'):
            emit(c + nxt[0], fl, ph); k += 2; continue
        if nxt and nxt[0] in VOW and not nxt[1].get('silent'):
            v = VOW[nxt[0]]
            if v == 'a':
                emit(c + 'a', fl, ph)
                if nxt[0] == 'â': emit('a', nxt[1], 'â')
            elif v == 'i':
                emit((c + 'i') if c in CI else (c + 'a'), fl, ph); emit('i', nxt[1], 'i')
            else:
                emit((c + 'u') if c in CU else (c + 'a'), fl, ph); emit('u', nxt[1], 'u')
            k += 2; continue
        emit(c + 'a', fl, ph); k += 1
    for g in G:
        if g['key'] not in SIGNS:
            raise ValueError(f'{word}: no sign {g["key"]}')
        g['s'], g['tr'] = SIGNS[g['key']]
    return G


def reading(G):
    """sign-by-sign transliteration: a-da-ma, restored signs in brackets."""
    parts = []
    for g in G:
        t = g['tr'] if g['key'] != 'LACUNA' else '…'
        parts.append(('[' + t + ']') if g.get('rest') else t)
    s = '-'.join(parts)
    return s.replace(']-[', '-')


def normal(word):
    """K&T word -> the reading in today's letters (ā x θ ç), brackets and silent-marks dropped."""
    w = word.replace('|', '').replace('[', '').replace(']', '')
    w = w.replace('(', '').replace(')', '')
    lw = w.lower()
    for c in CWORDS:
        if lw.startswith(c.lower()):
            i = c.lower().index('tr')
            w = w[:i] + 'ç' + w[i + 2:]   # putra -> puça, khšatram -> khšaçam, tritiyam -> çitiyam
            break
    w = re.sub('Kh', 'X', w); w = w.replace('kh', 'x')
    w = re.sub('Th', 'Θ', w); w = w.replace('th', 'θ')
    return w.replace('Â', 'Ā').replace('â', 'ā').replace('î', 'ī').replace('û', 'ū')
