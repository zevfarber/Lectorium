#!/usr/bin/env python3
"""Behistun inscription (Old Persian) builder, 2026-12-15.

    python3 build.py <part-id>     drafts/<id>/units.py -> /<id>.json (story) + stories.json entry

drafts/<id>/units.py defines UNITS = [{ln, l, i?, n?, p?, words: [(kt_word, [(lemma, gloss), ...]), ...]}].
kt_word is the word as King & Thompson print it, WITHOUT brackets or line-break hyphens (adam, V(i)štâspahyâ,
agar…, VIII). The builder walks the pinned source (source/kt1907-col*.txt) token by token: every word of every
unit must be the next source token, so the text matches the edition word for word, and the restorations,
line breaks and section marks come from the source, never from the draft.
"""
import json, os, re, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, '.github', 'scripts'))
import oplib as O
import numwords as NW

WORK = json.load(open(os.path.join(HERE, 'work.json'), encoding='utf-8'))
# Clear misprints in K&T's transliteration (pipeline rule 5b): source token -> corrected token, and the note line.
EMEND = {
    'pa·âva': ('pa[s]âva', 'King and Thompson print pa·âva, with a point where the s should be; the word is pasāva '
                           '“afterwards”, as everywhere else on the rock, and the s is shown faded here.'),
    'athiy': ('abiy', 'The print has athiy, a misprint for abiy “to, toward”, corrected here.'),
    'pašâva': ('pasâva', 'The print has pašâva, a misprint for pasâva “afterwards”, corrected here.'),
    # column II
    'vašna': ('vašnâ', 'The print has vašna, a misprint for vašnâ “by the will”, corrected here (their cuneiform has the final a).'),
    'gaubatiy': ('gaubataiy', 'The print has gaubatiy, a misprint for gaubataiy “calls himself”, corrected here.'),
    'Dâdarsim': ('[Dâda]ršim', 'The print has [Dâda]rsim, a misprint for Dâdaršim, corrected here.'),
    'Auramazdamaiy': ('A[uramazd]âmaiy', 'The print has A[uramazd]amaiy, without the long mark, a misprint for Auramazdâmaiy, corrected here.'),
    # column III
    'upastam': ('upastâm', 'The print has upastam, a misprint for upastâm “help”, corrected here.'),
    'Pârsiya': ('Pârsaiy', 'The print has Pârsiya, a misprint for Pârsaiy “in Persia” (the signs are the same), corrected here.'),
    'Darayavauš': ('Dârayavauš', 'The print has Darayavauš, a misprint for Dârayavauš, corrected here.'),
    'pasava': ('pasâva', 'The print has pasava, a misprint for pasâva “afterwards”, corrected here.'),
    'Babirum': ('Bâbirum', 'The print has Babirum, a misprint for Bâbirum “to Babylon”, corrected here (their cuneiform has the long a).'),
    'fraišayam': ('frâišayam', 'The print has fraišayam, a misprint for frâišayam “I sent”, corrected here (their cuneiform has the long a).'),
    'aha(n)tâ': ('âha(n)tâ', 'The print has aha(n)tâ, a misprint for âha(n)tâ “they were”, corrected here.'),
    # column IV
    'Atrina': ('[Âtri]na', 'The print has Atrina, a misprint for Âtrina (as in column I, line 74), corrected here.'),
    'biya': ('bi[y]â', 'The print has biya, a misprint for biyâ “may (it) be”, corrected here (their cuneiform has the final a).'),
    'avamšam': ('avam|šâm', 'The print has avamšam, a misprint for avamšâm “of them”, corrected here (their cuneiform has the long a).'),
}
NUMWORDS = {
    1: ('aiva', 'The rock writes the figure 1; the Old Persian word for “one”, aiva, is attested elsewhere in the inscription.'),
    10: ('*daθa', 'Old Persian writes numbers only as figures; *daθa is the reconstructed Old Persian word (Avestan dasa), '
                  'given for reading aloud.'),
    2: ('*duvā', 'Old Persian writes numbers only as figures; *duvā is the reconstructed Old Persian word (compare '
                 'duvitīya- “second”), given for reading aloud.'),
    26: ('*vīsatiy-xšvaš', 'Old Persian writes numbers only as figures; the word is not attested. Read here as twenty + six '
                           'in reconstructed Old Persian (Avestan vīsaiti, xšvaš), given for reading aloud.'),
    14: ('*caθrudaθa', 'Old Persian writes numbers only as figures; the word is not attested. *caθrudaθa is a '
                       'reconstruction (Avestan čaθrudasa), given for reading aloud.'),  # Old Persian writes numbers only as figures; the words are reconstructed (numNote says so)
    8: ('*aštā', 'Old Persian writes numbers only as figures, so the word itself is not attested; *aštā is the '
                 'Old Iranian word (Avestan ašta), given here for reading aloud.'),
    19: ('*navadaθa', 'Old Persian writes numbers only as figures; the word is not attested. *navadaθa is a '
                      'reconstruction (Avestan navadasa), given for reading aloud.'),
    9: ('*nava', 'Old Persian writes numbers only as figures; *nava is the Old Iranian word (Avestan nava; '
                 'compare navama "ninth"), given for reading aloud.'),
    23: ('*vīsatiy-çayah', 'Old Persian writes numbers only as figures; the word is not attested. Read here as '
                           'twenty + three in reconstructed Old Persian (Avestan vīsaiti, θrayō).'),
    5: ('*panca', 'Old Persian writes numbers only as figures; *panca is the Old Iranian word (Avestan panča), '
                  'given for reading aloud.'),
    7: ('*hafta', 'Old Persian writes numbers only as figures; *hafta is the Old Iranian word (Avestan hapta), '
                  'given for reading aloud.'),
    12: ('*dvādaθa', 'Old Persian writes numbers only as figures; the word is not attested. *dvādaθa is a '
                     'reconstruction (Avestan dvadasa), given for reading aloud.'),
    13: ('*θridaθa', 'Old Persian writes numbers only as figures; the word is not attested. *θridaθa is a '
                     'reconstruction (compare Sanskrit trayodaśa), given for reading aloud.'),
    27: ('*vīsatiy-hafta', 'Old Persian writes numbers only as figures; the word is not attested. Read here as twenty + '
                           'seven in reconstructed Old Persian (Avestan vīsaiti, hapta), given for reading aloud.'),
    18: ('*aštādaθa', 'Old Persian writes numbers only as figures; the word is not attested. *aštādaθa is a '
                      'reconstruction (Avestan aštadasa), given for reading aloud.'),
    15: ('*pancadaθa', 'Old Persian writes numbers only as figures; the word is not attested. *pancadaθa is a '
                       'reconstruction (Avestan pančadasa), given for reading aloud.'),
    25: ('*vīsatiy-panca', 'Old Persian writes numbers only as figures; the word is not attested. Read here as twenty + '
                           'five in reconstructed Old Persian (Avestan vīsaiti, panča), given for reading aloud.'),
    22: ('*vīsatiy-duvā', 'Old Persian writes numbers only as figures; the word is not attested. Read here as twenty + '
                          'two in reconstructed Old Persian (Avestan vīsaiti, duua), given for reading aloud.'),
}


END = {}   # source token index -> the rock line the token ends on


def source_tokens(col):
    """[(line, token, section_or_None)] for one column; hyphenated words joined with | at the break."""
    out, carry, sec = [], None, None
    for raw in open(os.path.join(HERE, 'source', f'kt1907-col{col}.txt'), encoding='utf-8'):
        if raw.startswith('#') or not raw.strip():
            continue
        n, text = raw.rstrip('\n').split('\t')
        text = text.replace('[. . . .]', '…')
        parts = re.split(r'(§ [IVXL]+\.)', text)
        toks = []
        for p in parts:
            if p.startswith('§'):
                toks.append(('§', O.roman(p[2:-1])))
            else:
                toks += [('w', t) for t in p.split()]
        for kind, t in toks:
            if kind == '§':
                sec = t; continue
            if carry is not None:
                t = carry[1] + '|' + t
                line = carry[0]; carry = None
            else:
                line = int(n)
            if t.endswith('-'):
                carry = (line, t[:-1]); continue
            END[len(out)] = int(n)
            out.append((line, t, sec)); sec = None
    # balance brackets inside every token (a restoration can run across several words)
    bal, open_ = [], False
    for line, t, sec in out:
        if open_: t = '[' + t
        depth = False
        for ch in t:
            if ch == '[': depth = True
            elif ch == ']': depth = False
        open_ = depth
        if depth: t = t + ']'
        bal.append((line, t.replace('[]', ''), sec))
    return bal


def plain(t):
    return t.replace('|', '').replace('[', '').replace(']', '')


def build(pid):
    part = next(p for p in json.load(open(os.path.join(HERE, 'parts.json'), encoding='utf-8'))['parts'] if p['id'] == pid)
    spec = importlib.util.spec_from_file_location('units', os.path.join(HERE, 'drafts', pid, 'units.py'))
    D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
    src = source_tokens(part['col'])
    # start at the first token of the part's first section
    k = next(i for i, x in enumerate(src) if x[2] == part['from'])
    sents, gloss, problems = [], {}, []
    for ui, u in enumerate(D.UNITS):
        words, line0 = [], None
        for wi, (kw, morph) in enumerate(u['words']):
            line, tok, sec = src[k]
            em = EMEND.get(plain(tok))
            if em:
                tok = em[0]
                if em[1] not in u.get('n', ''):
                    problems.append(f'unit {ui}: the note must open with the correction: {em[1]}')
            if plain(tok) != kw:
                sys.exit(f'{pid} unit {ui} word {wi}: draft has {kw!r}, source has {plain(tok)!r} (line {line})')
            if sec is not None and sec != u['ln']:
                problems.append(f'unit {ui}: § {sec} starts at {kw}, but the unit is § {u["ln"]}')
            if wi == 0 and u.get('p') and sec != u['ln']:
                problems.append(f'unit {ui}: marked p but § {u["ln"]} does not start here')
            if line0 is None: line0 = line
            nl = wi > 0 and line != words[-1]['_line']
            ww_end = END[k]
            k += 1
            if re.fullmatch(r'[IVXL]+', kw):
                n = O.roman(kw)
                glyphs = [{'s': O.SIGNS[x][0], 'sign': x, 'role': 'num', 'tr': O.SIGNS[x][1]} for x in O.number_signs(n)]
                say, note = NUMWORDS[n]
                ww = {'reading': str(n), 'say': say, 'num': n, 'numNote': note}
            else:
                G = O.spell(tok)
                glyphs = []
                for g in G:
                    gg = {'s': g['s'], 'sign': g['key'], 'role': 'phon' if g['key'] != 'LACUNA' else 'det', 'tr': g['tr']}
                    if g['key'] == 'LACUNA': gg['tr'] = ''
                    if g['rest']: gg['rest'] = True
                    if g['nl']: gg['nl'] = True
                    glyphs.append(gg)
                say = O.normal(tok)
                if '…' in say and (len(say.replace('…', '')) < 3 or say.count('…') > 1):
                    say = ''   # a lost word, a lone surviving sign, or scattered signs between gaps: shown, not spoken
                ww = {'reading': O.reading(G), 'say': say}
            ww['glyphs'] = glyphs + [{'s': O.SIGNS['DIV'][0], 'sign': 'DIV', 'role': 'det', 'tr': ''}]
            ww['morph'] = [{'lemma': lem, 'gloss': gl, 'g': list(range(len(glyphs)))} for lem, gl in morph]
            for lem, gl in morph:
                if lem in gloss and gloss[lem] != gl and not gl.startswith(gloss[lem]):
                    pass
                gloss.setdefault(lem, gl)
            if nl: ww['nl'] = True
            ww['_line'] = ww_end
            words.append(ww)
        # the next unit must not start mid-section unless it says so
        for ww in words: ww.pop('_line')
        s = {'t': ''.join(g['s'] for ww in words for g in ww['glyphs']), 'l': u['l']}
        for f in ('i', 'n'):
            if u.get(f): s[f] = u[f]
        s['ln'] = u['ln']; s['col'] = part['colLabel']; s['line'] = line0
        if u.get('p'): s['p'] = True
        s['words'] = words
        sents.append(s)
    if k < len(src) and src[k][2] is None and part.get('to_end_of_section', True):
        problems.append(f'part ends mid-section at source token {src[k][1]!r}')
    H = WORK['header']
    story = {'id': pid, 'title': D.TITLE, 'titleRead': D.TITLE_READ, 'titleEn': part['titleEn'],
             'language': H['language'], 'langCode': None, 'script': 'oldpersian',
             'work': H['work'], 'workEn': H['workEn'], 'part': part['part'], 'numbering': 'clause',
             'source': WORK['sourceStatement'].replace('{range}', part['range']), 'about': D.ABOUT,
             'images': WORK.get('images', []),
             'sentences': sents, 'glossary': dict(sorted(gloss.items()))}
    errs = NW.check_story(story) + problems
    for s in sents:
        for f in ('l', 'i', 'n'):
            if re.search(r'\bTODO\b', s.get(f, '')): errs.append('TODO left in ' + f)
    if errs:
        sys.exit('\n'.join(errs))
    out = os.path.join(ROOT, pid + '.json')
    json.dump(story, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    mp = os.path.join(ROOT, 'stories.json')
    M = json.load(open(mp, encoding='utf-8'))
    ent = {'id': pid, 'title': D.TITLE, 'titleEn': part['titleEn'], 'language': H['language'],
           'work': H['work'], 'workEn': H['workEn'], 'part': part['part'], 'file': pid + '.json', 'seq': part['seq']}
    M['stories'] = [e for e in M['stories'] if e['id'] != pid] + [ent]
    json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('built', out, len(sents), 'units,', sum(len(s['words']) for s in sents), 'words,', len(gloss), 'lemmas')


if __name__ == '__main__':
    build(sys.argv[1])
