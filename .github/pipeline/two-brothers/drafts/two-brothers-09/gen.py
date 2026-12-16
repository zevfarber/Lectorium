"""Builds drafts/two-brothers-09/units.json from the established words + the drafter's per-word decisions.
Run from .github/pipeline/two-brothers:  python3 drafts/two-brothers-09/gen.py
Signs, q, rubric, approx and restored flags are copied from source/established/two-brothers-09.json by script.
Per-word decisions live in spec_a.py (lines 154-170, w0-w312) and spec_b.py (lines 171-188, w313-w565)."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EST = json.load(open(os.path.join(HERE, '..', '..', 'source', 'established', 'two-brothers-09.json')))['words']

# Common words (by sign sequence) -> (reading, say, roles, morph)
COMMON = {
    ('D2', 'D21', 'Z1'): ('ḥr', 'her', 'p:ḥr c:r d', 'ḥr:0..2'),
    ('I10', 'D46'): ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0..1'),
    ('N35', 'I9'): ('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1'),
    ('N35', 'O34', 'S29', 'X1'): ('n·st', 'neset', 'p:n s:·z c:s s:t', 'n:0 ·st:1..3'),
    ('N35', 'A1'): ('n·i', 'ni', 'p:n s:·i', 'n:0 ·i:1'),
    ('N35', 'V31'): ('n·k', 'nek', 'p:n s:·k', 'n:0 ·k:1'),
    ('D21',): ('r', 'er', 'p:r', 'r:0'),
    ('G17',): ('m', 'em', 'p:m', 'm:0'),
    ('G40', 'G1'): ('pꜣ', 'pa', 'p:pꜣ c:ꜣ', 'pꜣ:0..1'),
    ('X1', 'G1'): ('tꜣ', 'ta', 'p:t p:ꜣ', 'pꜣ:0..1'),
    ('T22', 'A1'): ('sn', 'sen', 'p:sn d', 'sn:0..1'),
    ('O29', 'Y1'): ('ꜥꜣ', 'aa', 'p:ꜥꜣ d', 'ꜥꜣ:0..1'),
    ('G37',): ('šri', 'sheri', 'l:šri', 'šri:0'),
    ('M17', 'Z7'): ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    ('M17', 'Z7', 'I9'): ('iw·f', 'iuef', 'p:i p:w s:·f', 'iw:0..1 ·f:2'),
    ('M17', 'Z7', 'S29', 'X1'): ('iw·st', 'iuset', 'p:i p:w s:·s s:t', 'iw:0..1 ·st:2..3'),
    ('M17', 'Z7', 'A1'): ('iw·i', 'iui', 'p:i p:w s:·i', 'iw:0..1 ·i:2'),
    ('G40', 'G1', 'M17', 'M17', 'I9'): ('pꜣy·f', 'payef', 'p:pꜣ c:ꜣ p:y p:y s:·f', 'pꜣy:0..3 ·f:4'),
    ('G40', 'G1', 'M17', 'M17', 'V31'): ('pꜣy·k', 'payek', 'p:pꜣ c:ꜣ p:y p:y s:·k', 'pꜣy:0..3 ·k:4'),
    ('G40', 'G1', 'M17', 'M17', 'S29', 'X1'): ('pꜣy·st', 'payset', 'p:pꜣ c:ꜣ p:y p:y s:·s s:t', 'pꜣy:0..3 ·st:4..5'),
    ('G40', 'G1', 'M17', 'M17', 'S29', 'N35', 'Z2'): ('pꜣy·sn', 'paysen', 'p:pꜣ c:ꜣ p:y p:y s:·s s:n d', 'pꜣy:0..3 ·sn:4..6'),
    ('X1', 'G1', 'M17', 'M17', 'I9'): ('tꜣy·f', 'tayef', 'p:t p:ꜣ p:y p:y s:·f', 'pꜣy:0..3 ·f:4'),
    ('N35', 'G1', 'M17', 'M17', 'Z2', 'I9'): ('nꜣy·f', 'nayef', 'p:n p:ꜣ p:y p:y d s:·f', 'pꜣy:0..4 ·f:5'),
    ('E34', 'N35', 'M17', 'N35'): ('wn·in', 'wenin', 'p:wn c:n p:i p:n', 'wn-in:0..3'),
    ('E34', 'N35', 'M17', 'N35', 'I9'): ('wn·in·f', 'weninef', 'p:wn c:n p:i p:n s:·f', 'wn-in:0..3 ·f:4'),
    ('E34', 'N35', 'M17', 'N35', 'O34', 'S29', 'X1'): ('wn·in·st', 'weninset', 'p:wn c:n p:i p:n s:·z c:s s:t', 'wn-in:0..3 ·st:4..6'),
    ('N35', 'X1', 'Z4'): ('nty', 'nety', 'p:n p:t p:y', 'nty:0..2'),
    ('Aa1', 'D21'): ('ḫr', 'kher', 'p:ḫ p:r', 'ḫr:0..1'),
    ('M20', 'X1', 'N23', 'Z1'): ('sḫt', 'sekhet', 'p:sḫt c:t d d', 'sḫt:0..3'),
    ('T21', 'D36', 'Z1'): ('wꜥ', 'wa', 'p:wꜥ c:ꜥ d', 'wꜥ:0..2'),
    ('W25', 'N35'): ('in', 'in', 'p:in c:n', 'ini:0..1'),
    ('O1', 'D21', 'X1', 'Z5', 'U9', 'Z2'): ('prt', 'peret', 'p:pr c:r p:t d d d', 'prt:0..5'),
    ('M34', 'X1', 'Z4', 'U9', 'Z2'): ('bdt', 'bedet', 'p:bd p:t d d d', 'bdt:0..4'),
    ('U9', 'Z2'): ('it', 'it', 'l:it d', 'it:0..1'),
    ('V19',): ('ẖꜣr', 'khar', 'l:ẖꜣr', 'ẖꜣr:0'),
    ('M17', 'A2', 'I10', 'D46'): ('i.ḏd', 'idjed', 'p:i d p:ḏ p:d', 'ḏd:0..3'),
    ('M17', 'A2', 'D4', 'D21'): ('i.ir', 'iir', 'p:i d p:ir c:r', 'ir:0..3'),
    ('S29', 'W19', 'M17', 'M17', 'A2'): ('smi', 'semi', 'p:s p:mi c:i c:i d', 'smi:0..4'),
    ('S29', 'Aa1', 'D21', 'Z7', 'Y1', 'Z2'): ('sḫr', 'sekher', 'p:s p:ḫ p:r d d d', 'sḫr:0..5'),
    ('S29', 'Aa1', 'D21', 'Z7', 'Y1'): ('sḫr', 'sekher', 'p:s p:ḫ p:r d d', 'sḫr:0..4'),
    ('N35',): ('n', 'en', 'p:n', 'ny:0'),
    ('O4', 'G1', 'M17', 'M17', 'D41', 'Y1'): ('hꜣy', 'hay', 'p:h p:ꜣ p:y p:y d d', 'hꜣy:0..5'),
    ('F18', 'D36', 'Z7', 'Y1', 'A24', 'A1', 'Z2'): ('bḥꜥw', 'behau', 'p:bḥ p:ꜥ p:w d d d d', 'bḥꜥ:0..6'),
    ('D21', 'Z7', 'O4', 'G1', 'N2', 'N5', 'Z1'): ('rwhꜣ', 'ruha', 'p:r p:w p:h p:ꜣ d d d', 'rwhꜣ:0..6'),
    ('F42', 'D21', 'D54'): ('spr', 'seper', 'p:spr c:r d', 'spr:0..2'),
    ('O1', 'Z1'): ('pr', 'per', 'l:pr d', 'pr:0..1'),
    ('V30',): ('nb', 'neb', 'p:nb', 'nb:0'),
    ('M17', 'G1', 'Z7', 'X1', 'S39', 'F27'): ('iꜣwt', 'iaut', 'p:i p:ꜣ p:w p:t d d', 'iꜣwt:0..5'),
    ('M17', 'A2', 'O4', 'G1', 'M17', 'M17', 'X1', 'O1'): ('ihꜣy', 'ihay', 'p:i d p:h p:ꜣ p:y p:y d d', 'ihꜣy:0..7'),
    ('G17', 'X1', 'Z7', 'I9'): ('mtw·f', 'metuef', 'p:m p:t p:w s:·f', 'mtw:0..2 ·f:3'),
    ('N41', 'X1', 'B1'): ('ḥmt', 'hemet', 'p:ḥm p:t d', 'ḥmt:0..2'),
    ('D36', 'U28', 'G1', 'Z7', 'Y1', 'A24', 'A1', 'Z2'): ('ꜥḏꜣ', 'adja', 'p:ꜥ p:ḏꜣ c:ꜣ d d d d d', 'ꜥḏꜣ:0..7'),
    ('S43', 'D46', 'X1', 'Z5', 'A2'): ('mdt', 'medet', 'p:md c:d p:t d d', 'mdt:0..4'),
    ('F4', 'X1', 'Z1', 'I9'): ('ḥꜣt·f', 'hatef', 'p:ḥꜣt c:t d s:·f', 'ḥꜣt:0..2 ·f:3'),
    ('M17', 'Z7', 'S29', 'N35', 'Z2'): ('iw·sn', 'iusen', 'p:i p:w s:·s s:n d', 'iw:0..1 ·sn:2..4'),
    ('V22', 'Y1'): ('mḥ', 'meh', 'p:mḥ d', 'mḥ:0..1'),
    ('M17', 'Aa1', 'Y1'): ('iḫ', 'ikh', 'p:i p:ḫ d', 'iḫ:0..2'),
    ('G40', 'G1', 'Z4'): ('pꜣy', 'pay', 'p:pꜣ c:ꜣ p:y', 'pꜣy:0..2'),
    ('D37', 'M17', 'M17', 'X1', 'Y1'): ('dit', 'dit', 'p:di c:i c:i p:t d', 'rdi:0..4'),
    ('N29', 'N35', 'N29', 'N35', 'Z9', 'D36'): ('qnqn', 'qenqen', 'p:q p:n p:q p:n d d', 'qnqn:0..5'),
    ('P6', 'D36', 'D54'): ('ꜥḥꜥ', 'aha', 'p:ꜥḥꜥ c:ꜥ d', 'ꜥḥꜥ:0..2'),
    ('D58', 'Z7', 'Q3', 'Z7'): ('bwpw', 'bupu', 'p:b p:w p:p p:w', 'bwpw:0..3'),
    ('G17', 'D37', 'A1'): ('m-di·i', 'em-dii', 'p:m p:di s:·i', 'm-di:0..1 ·i:2'),
    ('G17', 'D37', 'B1'): ('m-di·i', 'em-dii', 'p:m p:di s:·i', 'm-di:0..1 ·i:2'),
    ('D37', 'X1'): ('dit', 'dit', 'p:di p:t', 'rdi:0..1'),
}

ROLE = {'p': 'phon', 'c': 'comp', 'd': 'det', 'l': 'log', 's': 'suff', 'n': 'num'}
NUMNOTE = ("Numbers are written as figures in the papyrus; the word is said here as the Egyptian number word with the "
           "classroom convention's vowels (e between consonants), which are not the ancient ones.")


def parse_roles(s, n, tag):
    toks = s.split()
    assert len(toks) == n, f'{tag}: {len(toks)} role tokens for {n} glyphs ({s!r})'
    out = []
    for t in toks:
        r, _, tr = t.partition(':')
        assert r in ROLE, f'{tag}: bad role {t!r}'
        if r == 'd':
            assert tr == '', tag
        out.append((ROLE[r], tr))
    return out


def parse_morph(s, n, tag):
    out = []
    for t in s.split():
        lem, _, ix = t.rpartition(':')
        g = []
        for part in ix.split(','):
            if '..' in part:
                a, b = part.split('..')
                g += list(range(int(a), int(b) + 1))
            else:
                g.append(int(part))
        out.append({'lemma': lem, 'g': g})
    cover = sorted(x for m in out for x in m['g'])
    assert cover == list(range(n)), f'{tag}: morph {s!r} covers {cover}, not {n} glyphs'
    return out


def make_word(src, spec, restored):
    """src: list of (est index, lo, hi) sign slices; spec: dict with reading, say, roles, morph, optional q, num."""
    signs, flags = [], []
    rub = False
    for (i, lo, hi) in src:
        w = EST[i]
        rub = rub or bool(w.get('rubric'))
        ap = set(w.get('approx', []))
        rs = restored.get(i, 'all' if w.get('restored') else None)
        for k in range(lo, hi):
            sg = w['signs'][k]
            f = {}
            if sg in ap:
                f['approx'] = True
            if rs == 'all' or (isinstance(rs, (list, tuple, set)) and k in rs):
                f['restored'] = True
            signs.append(sg)
            flags.append(f)
    tag = f"{src} {spec['reading']}"
    roles = parse_roles(spec['roles'], len(signs), tag)
    glyphs = []
    for sg, (role, tr), f in zip(signs, roles, flags):
        g = {'sign': sg, 'role': role, 'tr': tr}
        g.update(f)
        glyphs.append(g)
    word = {'reading': spec['reading'], 'say': spec['say']}
    if 'q' in spec:
        if spec['q']:
            word['q'] = spec['q']
    elif len(src) == 1 and src[0][1] == 0 and src[0][2] == len(EST[src[0][0]]['signs']) and EST[src[0][0]].get('q'):
        word['q'] = EST[src[0][0]]['q']
    if rub:
        word['rubric'] = True
    word['glyphs'] = glyphs
    word['morph'] = parse_morph(spec['morph'], len(signs), tag)
    if 'num' in spec:
        word['num'] = spec['num']
        word['numNote'] = NUMNOTE
    if 'q' in word:
        idx = sorted(int(x) for x in re.findall(r'\d+', word['q']))
        assert idx == list(range(len(signs))), f'{tag}: q {word["q"]} does not cover {len(signs)}'
    return word


def spec_for(i, W):
    if i in W:
        r = W[i]
    else:
        key = tuple(EST[i]['signs'])
        r = COMMON.get(key)
        assert r, f'w{i} {key}: no decision'
    if isinstance(r, dict):
        return r
    d = dict(zip(('reading', 'say', 'roles', 'morph'), r))
    return d


def build():
    import spec_a, spec_b
    COMMON.update(getattr(spec_a, 'COMMON_EXTRA', {}))
    W = {}
    W.update(spec_a.WORDS); W.update(spec_b.WORDS)
    restored = {}
    restored.update(spec_a.RESTORED); restored.update(spec_b.RESTORED)
    groups = {}
    groups.update(spec_a.GROUPS); groups.update(spec_b.GROUPS)  # first est index -> list of (src, spec)
    units = spec_a.UNITS + spec_b.UNITS
    # sequence of drafted words
    seq = []  # (first est idx, word)
    skip = set()
    lost = []
    for i in range(len(EST)):
        if i in skip:
            continue
        if EST[i].get('lost'):          # LOST STRETCH: no signs, no word; the unit carries "gap" and "[…]"
            assert not EST[i]['signs'], i
            lost.append(i)
            continue
        if i in groups:
            for src, sp in groups[i]:
                for (j, _, _) in src:
                    if j != i:
                        skip.add(j)
                seq.append((src[0][0], make_word(src, sp, restored)))
            continue
        sp = spec_for(i, W)
        seq.append((i, make_word([(i, 0, len(EST[i]['signs']))], sp, restored)))
    # cut into units by first est index
    starts = [u['w'] for u in units]
    assert starts[0] == 0 and starts == sorted(starts), starts
    out = []
    for k, u in enumerate(units):
        lo = u['w']; hi = units[k + 1]['w'] if k + 1 < len(units) else 10 ** 9
        words = [w for (i, w) in seq if lo <= i < hi]
        assert EST[lo]['line'] == u['ln'], f'unit {k}: ln {u["ln"]} but w{lo} is line {EST[lo]["line"]}'
        assert any(i == lo for (i, _) in seq), f'unit {k}: w{lo} does not begin a drafted word'
        s = {'ln': u['ln']}
        if u.get('p'):
            s['p'] = True
        s.update({'l': u['l'], 'i': u['i'], 'n': u['n']})
        gl = [i for i in lost if lo <= i < hi]
        if gl:
            assert u.get('gap') and '[…]' in u['l'] and '[…]' in u['i'], f'unit {k}: lost word(s) {gl} but no gap / […]'
        if u.get('gap'):
            assert gl, f'unit {k}: gap without a lost word'
            s['gap'] = u['gap']
        s['words'] = words
        nl = len([t for t in u['l'].split(' · ')])
        out.append(s)
    doc = {'titleEn': spec_a.TITLE_EN, 'part': spec_a.PART, 'about': spec_a.ABOUT, 'sentences': out}
    # final check: signs in order
    got = [g['sign'] for s in out for w in s['words'] for g in w['glyphs']]
    want = [sg for w in EST for sg in w['signs']]
    assert got == want, 'sign sequence differs'
    json.dump(doc, open(os.path.join(HERE, 'units.json'), 'w'), ensure_ascii=False, indent=1)
    print('units', len(out), 'words', sum(len(s['words']) for s in out), 'signs', len(got))


if __name__ == '__main__':
    build()
