"""Táin Bó Cúailnge (Book of Leinster version) — work hooks for .github/pipeline/run3/r3.py.

Prose and verse, text model. The Irish is Ernst Windisch's edition (Leipzig 1905), odd pages 3–911, read from the
page images (source/pages/nNNNN.jpg, n = printed page + 101; rolling fetch, Irish pages only). Each part is
ESTABLISHED by two independent readers whose readings are compared with each other and with the archive's
machine-read text (source/raw/windisch1905-ocr.txt), then drafted in a later firing. Set up 2026-12-23.

source/established/<id>.txt: blocks separated by a blank line. A prose block is one paragraph on one or more lines;
in a verse block (one stanza) every line starts with "| "."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R

EST = os.path.join(HERE, 'source', 'established')
OCR = os.path.join(HERE, 'source', 'raw', 'windisch1905-ocr.txt')
GLOSS = os.path.join(R.ROOT, 'tain-glossary.json')
TITLE = 'The Táin'

# What an established text may contain (conventions.md, "The text"). Anything else is an error.
ALLOWED = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZáéíóúýÁÉÍÓÚæǽÆǼœŒäëïöü"
              "ḃċḋḟġṁṅṗṡṫḂĊḊḞĠṀṄṖṠṪńǹ .,;:?!'’—–-“”‘…\n")


def _leaves(p):
    a, b = (int(x) for x in p['leaves'].split('–'))
    return list(range(a, b + 1, 2))


def _img(n):
    return os.path.join(HERE, 'source', 'pages', f'n{n:04d}.jpg')


def ready(p):
    """r3lib.next_part asks this: a part is handed out only once the runner has fetched all its pages."""
    return all(os.path.exists(_img(n)) for n in _leaves(p))


def est_path(p):
    return os.path.join(EST, p['id'] + '.txt')


def blocks(p):
    """[(text, is_verse)]: a prose paragraph on one line, or a stanza with its line breaks."""
    out = []
    for b in re.split(r'\n\s*\n', open(est_path(p), encoding='utf-8').read().strip()):
        ls = [x.strip() for x in b.strip().split('\n') if x.strip()]
        if not ls:
            continue
        if all(x.startswith('|') for x in ls):
            out.append(('\n'.join(re.sub(r'\s+', ' ', x[1:]).strip() for x in ls), True))
        else:
            out.append((re.sub(r'\s+', ' ', ' '.join(ls)), False))
    return out


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return '\n\n'.join(('| ' + t.replace('\n', '\n| ')) if v else t for t, v in blocks(p))


def _ocr_page(n):
    txt = open(OCR, encoding='utf-8').read()
    m = re.search(rf'^=== p\. {n}\n(.*?)(?=^=== p\. |\Z)', txt, re.S | re.M)
    return m.group(1).strip() if m else ''


def _pages(p):
    return [n - 101 for n in _leaves(p)]


def establish_packet(p):
    imgs = '\n'.join(f'  p. {n - 101}: source/pages/n{n:04d}.jpg' for n in _leaves(p))
    prev = p.get('after')
    return f"""# Establish — {p['id']}: Windisch pp. {p['pages']} (lines {p['lines']})

Read conventions.md first ("The text" and "Establishing a part"). The page image is the authority for every letter.

Starts: {p['starts']}.{f' The previous part ends: «{prev}».' if prev else ''}
Ends: {p['ends']}.
{'Sections that also begin inside: ' + '; '.join(p['alsoBegins']) + '.' if p.get('alsoBegins') else ''}
Page images (the Irish pages only; the last one is there for a sentence or section that runs over):
{imgs}

Each page: a running head (manuscript references), the Irish in large type with line numbers in the outer margin, a
short rule, then footnotes in small type. Read ONLY the large type above the rule.

Procedure:
1. Crop each page above the rule at full resolution in strips of six to eight lines (Pillow; paths under /tmp/{p['id']}-… only).
2. Reader A (strongest model) and reader B (Sonnet), two subagents, neither sees the other or the OCR. Each writes
   drafts/{p['id']}/reader-A.txt / reader-B.txt: one printed line per line, prefixed "page.line-on-page " (e.g. "183.3 "),
   small raised numbers left out, everything else as printed (7, .i., brackets, line-end hyphens).
3. Compare A, B and the OCR of these pages (source/raw/windisch1905-ocr.txt) by script, word by word. Settle every A/B
   difference, and every word where the OCR agrees with neither in a letter (not only an accent), on a fresh enlarged
   crop. Log in drafts/{p['id']}/establish-log.md: page.line · A · B · settled · why; UNSURE where the print is unclear.
4. Apply Windisch's corrections for these lines (conventions.md, "Windisch's corrections") and the text rules
   (conventions.md, "The text"). Log every one: corrections, words he supplied or struck out, passages from other manuscripts.
5. Write source/established/{p['id']}.txt: paragraphs separated by a blank line; every line of a stanza starts with "| ",
   a blank line between stanzas.
6. Set "name" (a short English name for what happens in this part) and "closing" (its last words) in parts.json, and
   the next part's "after"; then `python3 ../run3/r3.py pin tain {p['id']}`.
"""


def _plain(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z]', '', s.replace('æ', 'ae').replace('œ', 'oe'))


def check_established(p):
    if not os.path.exists(est_path(p)):
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs = []
    raw = open(est_path(p), encoding='utf-8').read()
    if not R.nfc_ok(raw):
        errs.append('the established text is not NFC')
    body = '\n'.join(t for t, _ in blocks(p))
    bad = sorted({c for c in body if c not in ALLOWED})
    if bad:
        errs.append(f'characters outside the conventions\' set: {" ".join(map(repr, bad))} (write 7 as ocus, .i. as idón; '
                    'no brackets, digits or note numbers)')
    if re.search(r'\.\s?i\s?\.', body):
        errs.append('".i." left in: write idón')
    if body.count('“') != body.count('”'):
        errs.append('unbalanced quotation marks')
    for b in re.split(r'\n\s*\n', raw.strip()):
        ls = [x for x in b.split('\n') if x.strip()]
        if any(x.lstrip().startswith('|') for x in ls) and not all(x.lstrip().startswith('|') for x in ls):
            errs.append(f'a block mixes verse and prose lines: {ls[0][:40]!r}')
    d = R.drafts('tain', p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name') or not p.get('closing'):
        errs.append('set "name" and "closing" for this part in parts.json before pinning')
    words = [w for w in R.tokens(body)]
    if len(words) < 200:
        errs.append(f'only {len(words)} words — is the whole part there?')
    # Independent of both readers: most words must also be in the machine-read text of the same pages.
    ocr = _plain(' '.join(_ocr_page(n) for n in _pages(p)))
    long_ = [w for w in words if len(_plain(w)) >= 4]
    miss = [w for w in long_ if _plain(w) not in ocr]
    if long_ and len(miss) / len(long_) > 0.35:
        errs.append(f'{len(miss)} of {len(long_)} longer words are not in the machine-read text of these pages (limit 35%): '
                    f'wrong pages, or a careless reading? e.g. {miss[:12]}')
    return errs


def packet(p):
    out = [f'# Packet — {p["id"]}: {p.get("name", "")} ({p["group"]}; Windisch pp. {p["pages"]})', '',
           'The established Irish (pinned) follows, one block per paragraph or stanza (a stanza keeps its lines). A unit\'s '
           '`t` is cut from it by script and never runs over a block.', '',
           'Meaning check, never for wording: Windisch\'s facing German (even pages) and his word-list (pp. 913–1104) in '
           'source/raw/windisch1905-ocr.txt.', '']
    for i, (t, v) in enumerate(blocks(p)):
        out += [f'¶{i + 1}' + (' (verse)' if v else ''), t, '']
    log = os.path.join(R.drafts('tain', p['id']), 'establish-log.md')
    if os.path.exists(log):
        out += ['## Establishment log (UNSURE readings, supplied or struck words, passages from other manuscripts and '
                'corrected misprints must be mentioned in the notes)', '', open(log, encoding='utf-8').read()]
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
    cfg = R.work_cfg('tain')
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
        sents.append(s)
        pos += len(_squash(u['t']))
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'sourceId': p['id'], 'title': cfg['header']['work'],
                  'titleEn': f'{TITLE} — {p["name"]}', 'part': p['name'], 'group': p['group'], 'seq': p['seq'],
                  'glossaryFile': 'tain-glossary.json',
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
    if p['seq'] == 1 and not re.search(r'uncertain|best guess|speculative', story.get('about') or ''):
        errs.append('part 1 must carry the honesty note in `about` (conventions.md, "Honesty note")')
    for k, s in enumerate(story['sentences']):
        n = len(s['t'].split())
        if not s.get('v') and n > 40:
            warns.append(f'unit {k}: {n} words — cut a long chain at its strongest pause, at about thirty')
        if not s.get('i'):
            warns.append(f'unit {k}: no idiomatic English (give i on every unit)')
    return errs, warns
