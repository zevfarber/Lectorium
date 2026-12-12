#!/usr/bin/env python3
"""Compact authoring for the Hittite Laws (2026-12-09).

    python3 compile.py <part-id>     drafts/<id>/src.py -> drafts/<id>/units.json (then: build.py <id>)

src.py defines TITLE, TITLE_READ, ABOUT and UNITS = [U(ln, line, text, l, i=None, n=None, p=True), ...].
`text` is the transliteration in build.py's notation, words separated by spaces; " / " starts a new tablet
line (the next word gets nl). A word may carry its spoken form after "|" (ták-ku|takku) when the automatic
one (say()) is wrong.

Glosses come from lexicon.py: LEX[say] = [(lemma, gloss), ...]; word-signs from XR[form] =
dict(kind, what, hit, akk). A word with word-signs needs no LEX entry: its gloss is made from XR and its
Hittite ending. Every missing form is listed and nothing is written until all are there.
"""
import importlib.util, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def U(ln, line, text, l, i=None, n=None, p=True, col=None):
    return dict(ln=ln, line=line, text=text, l=l, i=i, n=n, p=p, col=col)


NUMSAY = {1: 'diš', 2: 'min', 3: 'eš', 4: 'limmu', 5: 'ía', 6: 'aš', 7: 'imin', 8: 'ussu', 9: 'ilimmu'}
TENSAY = {1: 'u', 2: 'niš', 3: 'ušu', 4: 'nimin', 5: 'ninnu'}
NUMEN = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine',
         10: 'ten', 11: 'eleven', 12: 'twelve', 15: 'fifteen', 20: 'twenty', 30: 'thirty', 40: 'forty', 50: 'fifty'}


def numsay(n):
    out = []
    if n >= 10: out.append(TENSAY[n // 10])
    if n % 10: out.append(NUMSAY[n % 10])
    return ' '.join(out)


def plain(v):
    v = unicodedata.normalize('NFD', v)
    v = ''.join(c for c in v if unicodedata.category(c) != 'Mn' or c in '̮̌')   # keep š (caron) ḫ (breve below)
    v = unicodedata.normalize('NFC', v)
    return re.sub(r'[₀-₉\d]', '', v)


def join_syll(sylls):
    out, prev = '', ''
    for s in sylls:
        s = plain(s)
        cv_i, prev = len(prev) >= 2 and prev.endswith('i'), s
        if not out:
            out = s; continue
        last = out[-1]
        base = {'ā': 'a', 'ē': 'e', 'ī': 'i', 'ū': 'u'}.get(last, last)
        if s == 'e' and base == 'i' and cv_i:             # pí-e-di = pēdi
            out = out[:-1] + 'ē'
        elif s[0] == 'e' and base == 'i' and cv_i and out[-2:-1] not in ('a', 'e', 'i', 'u', 'ā', 'ē', 'ī', 'ū'):   # pí-eš, ki-eš = peš, keš
            out = out[:-1] + s
        elif s in 'aeiu' and len(s) == 1 and s == base:
            out = out[:-1] + {'a': 'ā', 'e': 'ē', 'i': 'ī', 'u': 'ū'}[base]
        elif s == 'ia' and base == 'i':
            out += 'ya'
        elif s[0] in 'aeiu' and s[0] == base:
            out += s[1:]
        else:
            out += s
    return out


TOK = re.compile(r'(\{[^}]+\})|(<[^>]+>)|([^\-\s{}<>]+)|(-)')


def say(r):
    """spoken form of a transliterated word"""
    r = r.replace('[', '').replace(']', '').replace('?', '').replace('!', '')
    parts = []      # (kind, text)
    for m in TOK.finditer(r):
        det, akk, tok, sep = m.groups()
        if det or sep: continue
        if akk:
            parts.append(('akk', join_syll(akk[1:-1].lower().split('-')))); continue
        if re.fullmatch(r'\d+', tok):
            parts.append(('num', numsay(int(tok)))); continue
        if tok == '½': parts.append(('num', 'mišlu')); continue
        if tok == 'ME' and parts and parts[-1][0] == 'num':
            parts[-1] = ('num', parts[-1][1] + ' me'); continue
        if tok.split('.')[0].isupper() or tok == 'Ù':
            parts.append(('sum', tok)); continue
        parts.append(('syl', tok))
    # merge runs
    out, cur, kind = [], [], None
    for k, t in parts + [('end', '')]:
        if k == 'syl' and kind == 'syl':
            cur.append(t); continue
        if cur:
            out.append((kind, join_syll(cur) if kind == 'syl' else cur[0]))
        cur, kind = [t], k
    res = ''
    for k, t in out:
        if k == 'num': res += (' ' if res else '') + t; continue
        if res and k == 'sum' and out[0][0] != 'num': res += '-' if not res.endswith('.') else ''
        elif res and k in ('syl', 'akk') and any(x[0] == 'sum' for x in out): res += '-'
        res += t
    cap = re.match(r'^(?:\{[^}]+\})?\[?([A-ZḪŠ])[a-zḫš]', r)
    return res[:1].upper() + res[1:] if cap and res else res


ENDINGS = {'an': 'accusative', 'aš': 'nominative or genitive', 'iš': 'nominative', 'i': 'dative-locative',
           'ri': 'dative-locative', 'za': 'ablative', 'az': 'ablative', 'uš': 'nominative or accusative plural',
           'eš': 'nominative plural', 'it': 'instrumental', 'ni': 'dative-locative', 'ia': 'dative-locative',
           'ya': 'dative-locative', 'e': 'dative-locative', 'ŠU': 'his', 'tar': 'abstract'}


def groups(r):
    """word-sign groups in a word: [(form, kind)] (Sumerogram runs joined by dots; Akkadograms whole)"""
    r = r.replace('[', '').replace(']', '').replace('?', '').replace('!', '')
    r = re.sub(r'\{[^}]+\}', '', r)
    out = []
    for i, m in enumerate(re.finditer(r'(<[^>]+>)|([^\-\s<>]+)', r)):
        akk, tok = m.groups()
        if akk:
            f = akk[1:-1]
            prev = r[:m.start()].rstrip('-')
            if f == 'ŠU' and re.search(r'\d$', prev):
                out.append(('×-ŠU', 'akk')); continue       # 2-ŠU “twice”
            out.append(('-' + f if i else f, 'akk'))
        elif tok and (tok.split('.')[0].isupper() and not re.fullmatch(r'[\d½]+|ME', tok)) or tok == 'Ù':
            out.append((tok, 'sum'))
    return out


def compile_(pid):
    lexm = load(os.path.join(HERE, 'lexicon.py'), 'lexicon')
    src = load(os.path.join(HERE, pid, 'src.py'), 'src')
    LEX, XR = lexm.LEX, lexm.XR
    missing, units = [], []
    for u in src.UNITS:
        words, nl = [], False
        for tok in u['text'].split():
            if tok == '/':
                nl = True; continue
            r, sy, hw = (tok.split('|') + ['', ''])[:3]
            s = sy.replace('_', ' ') if sy else say(r)
            gs = groups(r)
            w = {'r': r, 'say': s}
            if hw: w['hw'] = hw
            if s in LEX:
                w['m'] = [list(x) for x in LEX[s]]
            elif re.fullmatch(r'[\d½\[\]]+(\s*ME)?', r) or re.fullmatch(r'\[?\d+\]?', r):
                v = r.strip('[]')
                w['m'] = [[v, (NUMEN.get(int(v), v) if v.isdigit() else 'one half') + ' (numbers are said by their Sumerian sign-names)']]
            elif gs and all(f in XR for f, _ in gs):
                m = []
                for f, k in gs:
                    x = XR[f]
                    gl = x['what'] + (' (Sumerogram' if k == 'sum' else ' (Akkadogram') + \
                        ('; Hittite ' + x['hit'] if x.get('hit') else '') + ')'
                    m.append([f.lstrip('-'), gl])
                end = re.search(r'-([a-zšḫ]+)\]?$', r.replace('[', '').replace(']', ''))
                if end and m:
                    e = plain(end.group(1)) if False else end.group(1)
                    m[0][1] += ' · -' + e + (' ' + ENDINGS[e] + ' ending' if e in ENDINGS else ' (Hittite ending)')
                w['m'] = m
            else:
                missing.append(s if not gs else s + '   [word-signs: ' + ', '.join(f for f, _ in gs if f not in XR) + ']')
                continue
            if gs:
                xr = []
                for f, k in gs:
                    if f in XR:
                        x = dict(XR[f]); x['kind'] = k; x['form'] = f
                        xr.append({kk: x[kk] for kk in ('kind', 'form', 'what', 'hit', 'akk') if kk in x})
                    else:
                        missing.append('XR ' + f)
                w['xr'] = xr
                hits = [XR[f].get('hit') for f, _ in gs if f in XR and XR[f].get('hit')]
                if hits: w['hit'] = hits[0]
            if nl: w['nl'] = True; nl = False
            words.append(w)
        unit = {'ln': u['ln'], 'line': u['line'], 'words': words, 'l': u['l']}
        if u['p']: unit['p'] = True
        for k in ('i', 'n', 'col'):
            if u.get(k): unit[k] = u[k]
        units.append(unit)
    if missing:
        print('MISSING (%d):' % len(set(missing)))
        for x in sorted(set(missing)): print('  ', x)
        sys.exit(1)
    out = {'title': src.TITLE, 'titleRead': src.TITLE_READ, 'about': src.ABOUT, 'units': units}
    json.dump(out, open(os.path.join(HERE, pid, 'units.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('compiled', pid, len(units), 'units')


if __name__ == '__main__':
    if sys.argv[1] == '--say':
        for a in sys.argv[2:]: print(a, '->', say(a))
    else:
        compile_(sys.argv[1])
