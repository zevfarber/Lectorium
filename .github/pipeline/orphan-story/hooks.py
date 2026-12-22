"""The Story of an Orphan (Nancy Woodman, Navajo, 1949) — work hooks for .github/pipeline/run3/r3.py.

Prose, text model, adapted from orphan-story/hooks.py. The Navajo is Nancy Woodman's own account, printed in the
Navajo Agency's monthly Ádahooníłígíí, vol. 4 no. 6 (Window Rock, 1 April 1949), pp. 2–3; the paper's English version is
on pp. 3–4. Set up 2026-12-22 at the owner's request.

The archive's OCR drops most of the accents and nasal hooks, so each part is ESTABLISHED from the page images by two
independent readers before anything is drafted (todo → established → published). The established text is
source/established/<id>.txt: the printed subheading, then the paragraphs, separated by blank lines.
PDF page (1-based) = newspaper page − 1 in source/raw/adahooniligii-1949-04-01-p2-4.pdf."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R

EST = os.path.join(HERE, 'source', 'established')
PDF = 'source/raw/adahooniligii-1949-04-01-p2-4.pdf'
GLOSS = os.path.join(R.ROOT, 'orphan-story-glossary.json')
TITLE = 'The Story of an Orphan'

# Letters of the printed Navajo (conventions.md, "The letters"), after NFD; anything else is an error.
BASE = set("abcdefghijklmnopqrstuvwxyzłABCDEFGHIJKLMNOPQRSTUVWXYZŁ" "ʼ" " .,;:?!—–-“”()\n")
MARKS = {"\u0301", "\u0328"}             # high tone, nasal hook


def est_path(p):
    return os.path.join(EST, p['id'] + '.txt')


def paragraphs(p):
    txt = open(est_path(p), encoding='utf-8').read().strip()
    return [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'\n\s*\n', txt) if x.strip()]


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return '\n\n'.join(paragraphs(p))


def establish_packet(p):
    return f"""# Establish — {p['id']}: Ádahooníłígíí, 1 April 1949, {p['cite']}

Read conventions.md first ("The letters" and "Establishing a part"). The page image is the authority for every letter
and every mark. Scan: {PDF} (PDF page 1 = newspaper p. 2, 2 = p. 3, 3 = p. 4).

Where this part is: {p['where']}
It begins with the bold subheading «{p['subhead']}» (typed here only to find the place: read it from the image) and ends
just before the next subheading (the last part ends where the English "THE STORY OF AN ORPHAN" begins on p. 3).
The running title at the top of p. 3 and "(Continued …)" lines are not part of the text.

Procedure:
1. Render the column in strips of about eight lines:
   `python3 ../run3/page.py {PDF} <pdf page> --info` for the size, then
   `python3 ../run3/page.py {PDF} <pdf page> --zoom 5 --clip x0,y0,x1,y1 --out /tmp/<id>-<page>-<n>.png`.
   Use paths under /tmp/<id>-… only (parallel workers must not share files).
2. Two readers, independently (two subagents on the strongest model, each given only conventions.md and the crops,
   neither seeing the other's work): each writes drafts/{p['id']}/reader-A.txt / reader-B.txt, one printed line per
   line, prefixed "page.column.line ", exactly as printed, in the conventions' characters.
3. Compare them by script, word by word. Settle every disagreement on a fresh crop at --zoom 8 and log each in
   drafts/{p['id']}/establish-log.md (place · A · B · settled · why). Where the print is unclear, keep the likelier
   reading and log it as UNSURE.
4. Write source/established/{p['id']}.txt: the subheading as the first paragraph, then the text, a blank line between
   paragraphs, line-end hyphens joined.
5. Set "closing" (the part's last words) in parts.json, then `python3 ../run3/r3.py pin orphan-story {p['id']}`.
"""


def check_established(p):
    errs = []
    if not os.path.exists(est_path(p)):
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    raw = open(est_path(p), encoding='utf-8').read()
    if unicodedata.normalize('NFC', raw) != raw:
        errs.append('the established text is not NFC')
    bad = sorted({c for c in unicodedata.normalize('NFD', raw) if c not in BASE and c not in MARKS})
    if bad:
        errs.append(f'characters outside the conventions\' set: {" ".join(repr(c) for c in bad)} (see conventions.md, "The letters")')
    if re.search(r'\d', raw):
        errs.append('digits in the established text (line numbers left in?)')
    if raw.count('“') != raw.count('”'):
        errs.append('unbalanced quotation marks')
    d = R.drafts('orphan-story', p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name') or not p.get('closing'):
        errs.append('set "name" and "closing" for this part in parts.json before pinning')
    words = sum(len(R.tokens(x)) for x in paragraphs(p)) if os.path.exists(est_path(p)) else 0
    if words < 120:
        errs.append(f'only {words} words — each section has at least a couple of hundred; is the whole part there?')
    return errs


def packet(p):
    paras = paragraphs(p)
    out = [f'# Packet — {p["id"]}: {p.get("name", "")} ({p["cite"]})', '',
           'The established Navajo (pinned) follows, one paragraph per block; ¶1 is the printed subheading and is a unit of '
           'its own. A unit\'s `t` is cut from it by script (a sentence).', '',
           f'Meaning check (public domain, never for wording): the paper\'s own English version, newspaper pp. 3–4 = PDF '
           f'pages 2–3 of {PDF}. It is free, and leaves things out. Render with ../run3/page.py.', '']
    for i, x in enumerate(paras):
        out += [f'¶{i + 1}', x, '']
    log = os.path.join(R.drafts('orphan-story', p['id']), 'establish-log.md')
    if os.path.exists(log):
        out += ['## Establishment log (UNSURE readings must be mentioned in the notes)', '', open(log, encoding='utf-8').read()]
    return '\n'.join(out) + '\n'


def forms(p):
    g = R.jload(GLOSS) if os.path.exists(GLOSS) else {}
    novel, known = {}, {}
    for x in paragraphs(p):
        for w in R.tokens(x):
            (known if w in g else novel)[w] = g.get(w, '')
    return novel, known


def assemble(p, units, gloss):
    cfg = R.work_cfg('orphan-story')
    G = R.jload(GLOSS) if os.path.exists(GLOSS) else {}
    broaden = gloss.pop('__broaden__', {}) if isinstance(gloss, dict) else {}
    for k, v in gloss.items():
        if v and k not in G:
            G[k] = v
    G.update(broaden)
    paras = paragraphs(p)
    starts, acc = set(), 0
    for x in paras:
        starts.add(acc)
        acc += len(re.sub(r'\s', '', x))
    sents, pos = [], 0
    for u in units['sentences']:
        s = {'t': u['t'], 'l': u['l']}
        for f in ('i', 'n'):
            if u.get(f):
                s[f] = u[f]
        if pos in starts:
            s['p'] = True
        sents.append(s)
        pos += len(re.sub(r'\s', '', u['t']))
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'sourceId': p['id'], 'title': cfg['header']['work'],
                  'titleEn': f'{TITLE} — {p["name"]}', 'part': p['name'], 'seq': p['seq'],
                  'glossaryFile': 'orphan-story-glossary.json',
                  'source': cfg['sourceStatement'].replace('{pages}', p['pages']),
                  'sentences': sents})
    if units.get('about'):
        story['about'] = units['about']
    return story, {GLOSS: G}


def validate(p, story):
    errs, warns = [], []
    want = re.sub(r'\s+', ' ', ' '.join(paragraphs(p))).strip()
    got = re.sub(r'\s+', ' ', ' '.join(s['t'] for s in story['sentences'])).strip()
    if want != got:
        i = next((k for k in range(min(len(want), len(got))) if want[k] != got[k]), min(len(want), len(got)))
        errs.append(f'units do not tile the established text at character {i}: units {got[i:i+40]!r} vs text {want[i:i+40]!r}')
    np_ = sum(1 for s in story['sentences'] if s.get('p'))
    if np_ != len(paragraphs(p)):
        errs.append(f'{np_} units start a paragraph, the text has {len(paragraphs(p))} paragraphs (a unit may not straddle two)')
    try:
        g = R.jload(GLOSS)                   # during build, r3.py serves the glossary as it will be written
    except FileNotFoundError:
        g = {}
    miss = R.glossary_coverage(story, g)
    if miss:
        errs.append(f'{len(miss)} forms have no glossary entry: {miss[:20]}')
    blob = ((story.get('about') or '') + ' ' + ' '.join(s.get('n', '') for s in story['sentences'][:2])).lower()
    if p['seq'] == 1 and 'speculative' not in blob and 'uncertain' not in blob:
        warns.append('part 1 should carry the reader-facing honesty note (conventions.md, "Honesty note")')
    for k, s in enumerate(story['sentences']):
        if len(s['t'].split()) > 30:
            warns.append(f'unit {k}: {len(s["t"].split())} words — cut at the strongest pause past about twenty-five')
        if not s.get('i'):
            warns.append(f'unit {k}: no idiomatic English (give i on every unit: the literal layer of Navajo is far from English)')
    return errs, warns
