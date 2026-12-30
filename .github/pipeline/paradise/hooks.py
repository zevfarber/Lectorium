"""The Paradise of the Fathers (Syriac, Budge 1904) — work hooks for .github/pipeline/run3/r3.py. Set up 2026-12-30.

The page is fully vowelled, so nothing is added: `t` is the printed text itself, cut from the established text by
script, and `tr` is made from its vowels by syr.py. Each part is ESTABLISHED by two independent readers of the page
images (source/pages/nNNNN.jpg, rolling fetch) and drafted in a later step.

source/established/<id>.txt: one printed line per line, "page.line text"; a blank line starts a new paragraph (a heading,
a saying, a new step of a story). A line may be split over two paragraphs: both pieces carry the same number.

    python3 hooks.py compare <id>    readers' files -> every difference, by line and word
    python3 hooks.py units <id>      drafts/<id>/units.json: does `t` tile the text? + glossary forms still missing
    python3 hooks.py tr <id>         every word of the part with its transliteration, to be read against the page
"""
import difflib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
sys.path.insert(0, HERE)
import r3lib as R
import syr

EST = os.path.join(HERE, 'source', 'established')
GLOSS = os.path.join(R.ROOT, 'paradise-glossary.json')
EMEND = os.path.join(HERE, 'emend.json')
LINE = re.compile(r'^(\d+)\.(\d+) (.+)$')
ALLOWED = re.compile(f'^[{syr.LETTERS}{syr.MARKS} .:\u0700-\u070d*]+$')


def leaf(page):
    """Page image of a printed page: the Syriac runs from the back, and four pages were photographed twice."""
    return 960 - page if page <= 611 else 958 - page if page <= 695 else 956 - page


def pages(p):
    a, b = (int(x) for x in p['pages'].split('–'))
    return list(range(a, b + 1))


def _img(n):
    return os.path.join(HERE, 'source', 'pages', f'n{n:04d}.jpg')


def ready(p):
    """r3lib.next_part asks this: a part is handed out only once the runner has fetched all its pages."""
    return p.get('status') == 'established' or all(os.path.exists(_img(leaf(n))) for n in pages(p))


def est_path(p):
    return os.path.join(EST, p['id'] + '.txt')


def emends(p):
    return [e for e in (R.jload(EMEND) if os.path.exists(EMEND) else []) if e['id'] == p['id']]


def blocks(p):
    """The part's paragraphs, each on one line, corrections applied."""
    out, cur, left = [], [], emends(p)
    for x in open(est_path(p), encoding='utf-8').read().split('\n') + ['']:
        m = LINE.match(x)
        if m:
            t = m[3].strip()
            for e in [e for e in left if e['ref'] == f'{m[1]}.{m[2]}' and e['print'] in t.split()]:
                ws = t.split()
                k = [i for i, w in enumerate(ws) if w == e['print']][e.get('nth', 1) - 1]
                ws[k:k + 1] = e['read'].split()
                t = ' '.join(ws)
                left.remove(e)
            cur.append(t)
        elif cur:
            out.append(' '.join(cur))
            cur = []
    if left:
        R.die(f'emend.json: not found in the established text: {[(e["ref"], e["print"]) for e in left]}')
    return out


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return open(est_path(p), encoding='utf-8').read().strip()


def establish_packet(p):
    imgs = '\n'.join(f'  p. {n}: source/pages/n{leaf(n):04d}.jpg' for n in pages(p))
    prev = p.get('after')
    d = f'drafts/{p["id"]}'
    return f"""# Establish — {p['id']}: Syriac text pp. {p['pages']} ({p['group']})

Read letters.md first, all of it. The page image is the authority for every letter and every point.

Starts: {p['starts']}.{f' The previous part ends: «{prev}».' if prev else ''}
Ends: {p['ends']}. Never cut a saying, or a story within two pages of its end.
{'Also begins inside: ' + '; '.join(p['alsoBegins']) + '.' if p.get('alsoBegins') else ''}
Page images:
{imgs}
If the running head of an image does not show the page number given here, stop and write it to QUESTIONS.md.

1. `python3 lines.py <image> /tmp/{p['id']}-<page> 4` cuts a page into numbered strips. Check the line count against the
   whole page once (headings between rules included).
2. Reader A and reader B (strongest model both: the points are small and carry the vowels), two subagents; neither sees the
   other. Each writes {d}/reader-A.txt / reader-B.txt by letters.md, only from "Starts" to "Ends", doubts at the foot as `?? `.
3. `python3 hooks.py compare {p['id']}` lists every difference. Settle each on a fresh crop enlarged at least three times;
   where the two agree but a word is grammatically odd, look again too. Log in {d}/establish-log.md:
   page.line · A · B · settled · why; UNSURE where the print is unclear.
4. Write source/established/{p['id']}.txt from the settled readings with Python, through `syr.order()` (one fixed order of
   marks); a blank line before every heading, saying number, and new step of a story.
5. `python3 hooks.py tr {p['id']}`: read the transliteration through once. A word without a vowel, or a form that cannot be, is a
   misread point or belongs in syr.py's WORDS (conventions.md, "Transliteration"). Clear misprints go in emend.json.
6. Set "name" (a short English name for what happens in this part) and "closing" (its last words) in parts.json, and the
   next part's "after" (and its "starts" page, if this part ended on another page than planned); then
   `python3 ../run3/r3.py pin paradise {p['id']}`.
"""


def check_established(p):
    if not os.path.exists(est_path(p)):
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs, last, seen = [], (0, 0), {}
    raw = open(est_path(p), encoding='utf-8').read()
    if syr.order(raw) != raw:
        errs.append('marks are not in the fixed order: write the file through syr.order()')
    for x in raw.split('\n'):
        if not x.strip():
            continue
        m = LINE.match(x)
        if not m:
            errs.append(f'not a "page.line text" line: {x[:40]!r}')
            continue
        ref = (int(m[1]), int(m[2]))
        if ref < last or (last != (0, 0) and ref[0] == last[0] and ref[1] > last[1] + 1):
            errs.append(f'line {m[1]}.{m[2]} is out of order, or a line is missing before it')
        last = ref
        seen.setdefault(ref[0], 0)
        if not ALLOWED.match(m[3]):
            bad = sorted({hex(ord(c)) for c in m[3] if not ALLOWED.match(c)})
            errs.append(f'{m[1]}.{m[2]}: characters outside letters.md: {bad}')
    a, b = pages(p)[0], pages(p)[-1]
    if not errs and [n for n in range(min(seen), max(seen) + 1) if n not in seen and n != 2]:
        errs.append('a page is missing')
    if not errs and (min(seen) != a or max(seen) not in (b - 1, b, b + 1, b + 2)):
        errs.append(f'the text covers pp. {min(seen)}–{max(seen)}, the part is pp. {p["pages"]}: put "pages" right')
    d = R.drafts('paradise', p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name') or not p.get('closing'):
        errs.append('set "name" and "closing" for this part in parts.json before pinning')
    if errs:
        return errs
    ws = [w for t in blocks(p) for w in syr.WORD.findall(t)]
    if len(ws) < 150:
        errs.append(f'only {len(ws)} words: is the whole part there?')
    # The print is fully vowelled. A longer word with no vowel at all is a misreading, or needs its reading in syr.WORDS.
    bare = sorted({w for w in ws if not syr.is_number(w) and len([c for c in w if c in syr.CONS]) > 3
                   and not re.search('[aāeēiīuūoō]', syr.word(w))})
    if bare:
        errs.append(f'words that come out without a vowel (misread, or missing in syr.py WORDS): {bare}')
    if p.get('closing') and not blocks(p)[-1].endswith(p['closing']):
        errs.append('"closing" is not the end of the text')
    return errs


def packet(p):
    out = [f'# Packet — {p["id"]}: {p.get("name", "")} ({p["group"]}; Syriac text pp. {p["pages"]})', '',
           'The established Syriac (pinned), one paragraph per ¶, each with its transliteration made by script. A unit\'s `t` is '
           'cut from the Syriac by script and never runs over a paragraph. `tr` is added by the build: do not write one.', '']
    for i, t in enumerate(blocks(p)):
        out += [f'¶{i + 1}', t, syr.tr(t), '']
    log = os.path.join(R.drafts('paradise', p['id']), 'establish-log.md')
    if os.path.exists(log):
        out += ['## Establishment log (UNSURE readings and corrected misprints must be mentioned in the notes)', '',
                open(log, encoding='utf-8').read()]
    return '\n'.join(out) + '\n'


def _gloss():
    try:
        return R.jload(GLOSS)            # during build, r3.py serves the glossary as it will be written
    except FileNotFoundError:
        return {}


def forms(p):
    g = _gloss()
    novel, known = {}, {}
    for t in blocks(p):
        for w in R.tokens(t):
            (known if w in g else novel)[w] = g.get(w, '') or syr.word(w)
    return novel, known


def _sq(s):
    return re.sub(r'\s', '', s)


def assemble(p, units, gloss):
    cfg = R.work_cfg('paradise')
    G = _gloss()
    gloss = dict(gloss)
    broaden = gloss.pop('__broaden__', {})
    for k, v in gloss.items():
        if v and k not in G:
            G[k] = v
    G.update(broaden)
    starts, acc = set(), 0
    for t in blocks(p):
        starts.add(acc)
        acc += len(_sq(t))
    sents, pos = [], 0
    for u in units['sentences']:
        s = {'t': u['t'], 'tr': syr.tr(u['t']), 'l': u['l']}
        for f in ('i', 'n'):
            if u.get(f):
                s[f] = u[f]
        if pos in starts:
            s['p'] = True
        sents.append(s)
        pos += len(_sq(u['t']))
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'sourceId': p['id'], 'title': cfg['header']['work'],
                  'titleEn': f'The Paradise of the Fathers — {p["name"]}', 'part': p['name'], 'group': p['group'],
                  'seq': p['seq'], 'glossaryFile': 'paradise-glossary.json',
                  'source': cfg['sourceStatement'].replace('{pages}', p['pages']), 'sentences': sents})
    for f in ('about', 'provisional', 'draftNote'):
        if units.get(f):
            story[f] = units[f]
    return story, {GLOSS: G}


def tile(p, sents):
    """Do the units' `t`, joined, give the established text, and does no unit run over a paragraph?"""
    errs, k = [], 0
    for n, t in enumerate(blocks(p)):
        part_, size = [], 0
        while k < len(sents) and size < len(_sq(t)):
            part_.append(sents[k]['t'])
            size += len(_sq(sents[k]['t']))
            k += 1
        got = re.sub(r'\s+', ' ', ' '.join(part_)).strip()
        if got != t:
            i = next((j for j in range(min(len(got), len(t))) if got[j] != t[j]), min(len(got), len(t)))
            errs.append(f'¶{n + 1}: the units differ from the established text at {got[max(0, i - 12):i + 25]!r} / {t[max(0, i - 12):i + 25]!r}')
            break
    if not errs and k != len(sents):
        errs.append('there are units after the end of the text')
    return errs


def validate(p, story):
    ss = story['sentences']
    errs, warns = tile(p, ss), []
    for k, s in enumerate(ss):
        if s.get('tr') != syr.tr(s['t']):
            errs.append(f'unit {k}: tr is not what syr.py makes of t')
        n = len(s['t'].split())
        if n > 40:
            warns.append(f'unit {k}: {n} words: cut a long chain at its strongest pause')
        if not s.get('i'):
            warns.append(f'unit {k}: no idiomatic English (give i wherever it differs from l)')
    g = _gloss()
    miss = R.glossary_coverage(story, g)
    if miss:
        errs.append(f'{len(miss)} forms have no glossary entry: {miss[:20]}')
    for w in {w for s in ss for w in R.tokens(s['t'])} & set(g):
        if g[w].split(' — ')[0].split(',')[0].strip() == '' or ' — ' not in g[w]:
            errs.append(f'glossary entry of {w} is not "reading · dictionary form — meaning (form)"')
        elif not g[w].startswith(syr.word(w) + ' '):
            errs.append(f'glossary entry of {w} must open with its transliteration {syr.word(w)!r}')
    if p['id'] == R.parts_doc('paradise')['parts'][0]['id'] and 'uncertain' not in (story.get('about') or ''):
        errs.append('the first part must carry the honesty note in `about` (conventions.md)')
    return errs, warns


def _reader(p, f):
    out = {}
    for x in open(os.path.join(R.drafts('paradise', p['id']), f), encoding='utf-8'):
        m = LINE.match(x.strip())
        if m and not x.startswith('??'):
            out[f'{m[1]}.{m[2]}'] = syr.order(m[3]).split()
    return out


def cmd_compare(p):
    A, B = _reader(p, 'reader-A.txt'), _reader(p, 'reader-B.txt')
    n = letters = 0
    for ref in sorted(set(A) | set(B), key=lambda r: tuple(map(int, r.split('.')))):
        a, b = A.get(ref, []), B.get(ref, [])
        for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op != 'equal':
                x, y = ' '.join(a[i:j]), ' '.join(b[k:l])
                strip = lambda s: re.sub(f'[{syr.MARKS}]', '', s)
                kind = 'points' if strip(x) == strip(y) else 'LETTERS'
                letters += kind == 'LETTERS'
                n += 1
                show = lambda s: s + '  ' + ' '.join('+'.join(f'{ord(c):04X}' if c in syr.MARKS else c for c in w) for w in s.split())
                print(f'{ref} {kind}\n   A {show(x)}\n   B {show(y)}')
    print(f'{n} differences, {letters} of them in letters, over {sum(map(len, A.values()))} words')


def cmd_units(p):
    u = R.jload(os.path.join(R.drafts('paradise', p['id']), 'units.json'))
    errs = tile(p, u['sentences'])
    gp = os.path.join(R.drafts('paradise', p['id']), 'gloss.json')
    g = {**_gloss(), **(R.jload(gp) if os.path.exists(gp) else {})}
    need = sorted({w for s in u['sentences'] for w in R.tokens(s['t'])} - set(g))
    print('\n'.join(errs) or 'the units tile the text')
    print(f'{len(need)} forms without a glossary entry' + (': ' + ' '.join(need) if need else ''))


def cmd_tr(p):
    for t in blocks(p):
        print(t, '\n   ', syr.tr(t))


if __name__ == '__main__':
    if len(sys.argv) != 3 or 'cmd_' + sys.argv[1] not in globals():
        sys.exit(__doc__)
    globals()['cmd_' + sys.argv[1]](R.part('paradise', sys.argv[2]))
