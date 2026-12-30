"""The Sayings of the Desert Fathers (Sahidic Coptic) — work hooks for .github/pipeline/run3/r3.py.

Prose, text model with a transliteration line. The Coptic is Zoega's edition (Rome 1810), codex CLXIX, pp. 288–356, read from the
page images (source/pages/pNNN.png). Each part is ESTABLISHED by two independent readers, then drafted. Set up 2026-12-30.

source/established/<id>.txt: one paragraph per block, blocks separated by a blank line."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R

WORK = 'desert-fathers'
EST = os.path.join(HERE, 'source', 'established')
GLOSS = os.path.join(R.ROOT, 'desert-fathers-glossary.json')
TITLE = 'The Sayings of the Desert Fathers'
LETTERS = 'ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱϣϥϩϫϭϯ'
ALLOWED = set(LETTERS + '\u0304 .,;:\n')

MAP = {'ⲟⲩ': 'u', 'ⲅⲅ': 'ng', 'ⲁ': 'a', 'ⲃ': 'b', 'ⲅ': 'g', 'ⲇ': 'd', 'ⲉ': 'e', 'ⲍ': 'z', 'ⲏ': 'ē', 'ⲑ': 'th', 'ⲓ': 'i', 'ⲕ': 'k',
       'ⲗ': 'l', 'ⲙ': 'm', 'ⲛ': 'n', 'ⲝ': 'ks', 'ⲟ': 'o', 'ⲡ': 'p', 'ⲣ': 'r', 'ⲥ': 's', 'ⲧ': 't', 'ⲩ': 'u', 'ⲫ': 'ph', 'ⲭ': 'kh',
       'ⲯ': 'ps', 'ⲱ': 'ō', 'ϣ': 'š', 'ϥ': 'f', 'ϩ': 'h', 'ϫ': 'č', 'ϭ': 'kʸ', 'ϯ': 'ti'}


def reading_error(form, entry):
    """The reading of an entry must be the form's letters, with nothing added but ə. Numerals (ⲋ, or a stroke) are read by hand."""
    if ' · ' not in entry or ' — ' not in entry:
        return 'entry is not "reading · parts — meaning"'
    read = entry.split(' · ')[0]
    if '\u0304' in form and re.search(r'number', entry):
        return None
    want = re.sub('ⲟⲩ|ⲅⲅ|.', lambda m: MAP.get(m.group(), '?'), form.replace('\u0304', '')).replace('ei', 'i')
    got = read.replace('ə', '').replace('y', 'i').replace('w', 'u').replace('ü', 'u').replace('ei', 'i')
    return None if want == got else f'reading {read!r} does not match the letters ({want})'


def _pages(p):
    a, b = (int(x) for x in p['pages'].split('–'))
    return list(range(a, b + 1))


def est_path(p):
    return os.path.join(EST, p['id'] + '.txt')


def blocks(p):
    out = []
    for b in re.split(r'\n\s*\n', open(est_path(p), encoding='utf-8').read().strip()):
        if b.strip():
            out.append((re.sub(r'\s+', ' ', b).strip(), False))
    return out


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return '\n\n'.join(t for t, _ in blocks(p))


def establish_packet(p):
    pp = _pages(p)
    imgs = '\n'.join(f'  p. {n}: source/pages/p{n}.png' for n in pp + ([pp[-1] + 1] if pp[-1] < 356 else []))
    prev = p.get('after')
    return f"""# Establish — {p['id']}: Zoega pp. {p['pages']}

Read conventions.md first ("The text" and "Parts"). The page image is the authority for every letter.

Every complete saying that BEGINS on these pages{f', after the end of the previous part: «{prev}»' if prev else ''}.
{p.get('limits', '')}
Page images (the last one is there for a saying that runs over):
{imgs}

Each page: a running head, the Coptic in large type, then numbered Latin notes in small type. Read ONLY the large type.

Procedure:
1. Crop the Coptic of each page in strips of four or five lines, enlarged two or three times (Pillow; under /tmp/{p['id']}-… only).
2. Reader A (strongest model) and reader B (Sonnet), two subagents, neither sees the other. Each writes
   drafts/{p['id']}/reader-A.txt / reader-B.txt: one printed line per line, prefixed "page.line-on-page " (e.g. "292.3 "), in
   Unicode Coptic (U+2C80 block, with ϣ ϥ ϩ ϫ ϭ ϯ from U+03E2), raised numbers left out, everything else as printed (brackets, //).
3. Compare A and B by script, letter by letter. Settle every difference on a fresh enlarged crop. Then read the settled text through for
   sense, and look again at the image wherever a form is not good Sahidic. Log in drafts/{p['id']}/establish-log.md:
   page.line · A · B · settled · why; UNSURE where the print is unclear; every bracketed letter; every saying left out at a gap.
4. Apply the text rules and write source/established/{p['id']}.txt: one paragraph per block, a blank line between.
5. Set "name" (a short English name) and "closing" (its last words) in parts.json, and the next part's "after"; then
   `python3 ../run3/r3.py pin desert-fathers {p['id']}`.
"""


def check_established(p):
    if not os.path.exists(est_path(p)):
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs = []
    raw = open(est_path(p), encoding='utf-8').read()
    if not R.nfc_ok(raw):
        errs.append('the established text is not NFC')
    bad = sorted({c for c in raw if c not in ALLOWED})
    if bad:
        errs.append(f'characters outside the conventions\' set: {" ".join(map(repr, bad))}')
    if re.search(r' [.,;:]', raw):
        errs.append('a space before a stop or comma')
    d = R.drafts(WORK, p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name') or not p.get('closing'):
        errs.append('set "name" and "closing" for this part in parts.json before pinning')
    if len(R.tokens(raw)) < 80:
        errs.append('fewer than 80 words — is the whole part there?')
    return errs


def packet(p):
    out = [f'# Packet — {p["id"]}: {p.get("name", "")} ({p["group"]}; Zoega pp. {p["pages"]})', '',
           'The established Coptic (pinned) follows, one block per paragraph. A unit\'s `t` is cut from it by script and never '
           'runs over a block.', '']
    for i, (t, _) in enumerate(blocks(p)):
        out += [f'¶{i + 1}', t, '']
    log = os.path.join(R.drafts(WORK, p['id']), 'establish-log.md')
    if os.path.exists(log):
        out += ['## Establishment log (UNSURE readings, supplied letters and corrected misprints that bear on the sense must be '
                'mentioned in the notes)', '', open(log, encoding='utf-8').read()]
    return '\n'.join(out) + '\n'


def _gloss():
    try:
        return R.jload(GLOSS)            # during build, r3.py serves the glossary as it will be written
    except FileNotFoundError:
        return {}


def forms(p):
    g = _gloss()
    novel, known = {}, {}
    for t, _ in blocks(p):
        for w in R.tokens(t):
            (known if w in g else novel)[w] = g.get(w, '')
    return novel, known


def _squash(s):
    return re.sub(r'\s', '', s)


def assemble(p, units, gloss):
    cfg = R.work_cfg(WORK)
    G = _gloss()
    gloss = dict(gloss)
    broaden = gloss.pop('__broaden__', {})
    for k, v in gloss.items():
        if v and k not in G:
            G[k] = v
    G.update(broaden)
    starts, spans, acc = set(), [], 0
    for t, v in blocks(p):
        starts.add(acc)
        n = len(_squash(t))
        spans.append((acc, acc + n, v))
        acc += n
    sents, pos = [], 0
    for u in units['sentences']:
        s = {'t': u['t'], 'l': u['l']}
        for f in ('i', 'n'):
            if u.get(f):
                s[f] = u[f]
        if pos in starts:
            s['p'] = True
        if any(a <= pos < b and v for a, b, v in spans):
            s['v'] = True
        s['tr'] = ' '.join(G.get(w, '?').split(' · ')[0] for w in R.tokens(u['t']))
        sents.append(s)
        pos += len(_squash(u['t']))
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'sourceId': p['id'], 'title': cfg['header']['work'],
                  'titleEn': f'{TITLE} — {p["name"]}', 'part': p['name'], 'group': p['group'], 'seq': p['seq'],
                  'glossaryFile': 'desert-fathers-glossary.json',
                  'source': cfg['sourceStatement'].replace('{pages}', p['pages']),
                  'sentences': sents})
    if units.get('about'):
        story['about'] = units['about']
    return story, {GLOSS: G}


def validate(p, story):
    errs, warns = [], []
    bl = blocks(p)
    want = _squash(''.join(t for t, _ in bl))
    got = _squash(''.join(s['t'] for s in story['sentences']))
    if want != got:
        i = next((k for k in range(min(len(want), len(got))) if want[k] != got[k]), min(len(want), len(got)))
        errs.append(f'units do not tile the established text at letter {i}: units {got[i:i+40]!r} vs text {want[i:i+40]!r}')
    else:
        # word division and verse lines, block by block
        k = 0
        for n, (t, v) in enumerate(bl):
            part_, size = [], 0
            while k < len(story['sentences']) and size < len(_squash(t)):
                part_.append(story['sentences'][k])
                size += len(_squash(story['sentences'][k]['t']))
                k += 1
            joined = re.sub(r'\s+', ' ', ' '.join(s['t'] for s in part_)).strip()
            if size != len(_squash(t)):
                errs.append(f'¶{n + 1}: a unit runs over the end of this block')
                break
            if joined != re.sub(r'\s+', ' ', t):
                errs.append(f'¶{n + 1}: word division differs from the established text')
            if not part_[0].get('p') or any(s.get('p') for s in part_[1:]):
                errs.append(f'¶{n + 1}: paragraph marks are wrong')
            if any(bool(s.get('v')) != v for s in part_):
                errs.append(f'¶{n + 1}: verse marks are wrong')
            if v and '\n'.join(s['t'] for s in part_) != t:
                errs.append(f'¶{n + 1}: verse line breaks differ from the established text')
            if not v and any('\n' in s['t'] for s in part_):
                errs.append(f'¶{n + 1}: line break in a prose unit')
    g = _gloss()
    miss = R.glossary_coverage(story, g)
    if miss:
        errs.append(f'{len(miss)} forms have no glossary entry: {miss[:20]}')
    for w in sorted({w for s in story['sentences'] for w in R.tokens(s['t'])} - set(miss)):
        e = reading_error(w, g[w])
        if e:
            errs.append(f'{w}: {e}')
    for k, s in enumerate(story['sentences']):
        tr = ' '.join(g[w].split(' · ')[0] for w in R.tokens(s['t']) if w in g)
        if s.get('tr') != tr:
            errs.append(f'unit {k}: the transliteration differs from the glossary readings (build again)')
        if len(s['t'].split()) > 40:
            warns.append(f'unit {k}: very long — cut at its strongest pause')
        if not s.get('i'):
            warns.append(f'unit {k}: no idiomatic English (give i on every unit)')
    if p['seq'] == 1 and not re.search(r'uncertain|best guess', story.get('about') or ''):
        errs.append('part 1 must carry the honesty note in `about`')
    return errs, warns
