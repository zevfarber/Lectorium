"""The Iroquois creation story (Mohawk version) — work hooks for .github/pipeline/run3/r3.py.

Prose, text model (like the Mabinogi). The Mohawk text is J. N. B. Hewitt's interlinear text of the version
Seth Newhouse dictated at Grand River in 1896–97, printed in Iroquoian Cosmology, First Part (BAE 21st Annual
Report, 1903), pp. 255–339. Set up 2026-12-22 at the owner's request.

There is no usable digital text: the archive.org OCR cannot read Hewitt's raised marks (ⁿ ʻ ʼ ˊ) and mixes the
Mohawk line with the English gloss under it. So each part is ESTABLISHED from the page images by two independent
readers, their disagreements settled on the image, before anything is drafted (todo → established → published).
The established text is source/established/<id>.txt: paragraphs (Hewitt's indents) separated by a blank line.
PDF page (1-based) = printed page − 120 in source/raw/hewitt1903-ia_bw.pdf."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R

EST = os.path.join(HERE, 'source', 'established')
PDF = 'source/raw/hewitt1903-ia_bw.pdf'
GLOSS = os.path.join(R.ROOT, 'iroquois-creation-glossary.json')
TITLE = 'The Iroquois Creation Story'

# Letters Hewitt's Mohawk may contain (conventions.md, "The letters"). Anything else in an established text is an error.
ALLOWED = set("abcdefghijklmnopqrstuvwxyzâäăáàçĕéíĭīîñŏŭūāēōêôöüûAĀÄĂÂÇĔÉÍĬĪÑŎŬŪBCDEFGHIJKLMNOPQRSTUVWXYZ"
              "ⁿʻʼˊ"                     # nasal, breath, glottal stop, stress (conventions.md)
              " .,;:?!—–-“”‘’()[]\n")


def est_path(p):
    return os.path.join(EST, p['id'] + '.txt')


def pdf_pages(p):
    a, b = (int(x) for x in p['pages'].split('–'))
    return a - 120, b - 120


def paragraphs(p):
    txt = open(est_path(p), encoding='utf-8').read().strip()
    return [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'\n\s*\n', txt) if x.strip()]


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return '\n\n'.join(paragraphs(p))


def establish_packet(p):
    a, b = pdf_pages(p)
    prev = p.get('after') or '(this is the first part: begin with the first Mohawk line on p. 255, line 1)'
    return f"""# Establish — {p['id']}: Hewitt pp. {p['pages']} (PDF pages {a}–{b} of {PDF})

Read conventions.md first ("The letters" and "Establishing a part"). The page image is the authority for every
letter. The archive.org OCR (source/raw/hewitt1903-ia_djvu.txt) may be used to find your place, never for a letter.

Where this part starts: the first sentence that BEGINS after the previous part's last sentence, which ends:
«{prev}». Where it ends: the end of the last sentence that BEGINS on p. {p['pages'].split('–')[1]} (follow it onto the
next page if it runs over). Record this part's last words in parts.json as "closing", and copy them into the NEXT
part's "after", when you pin.

Each page has Hewitt's free English translation at the top and the Mohawk below it, in numbered lines, each Mohawk
word with Hewitt's English gloss in small type under it. Read ONLY the Mohawk lines (the large type). Hewitt's
glosses and free translation are a public-domain meaning check for the drafter later; they are not part of the text.

Procedure:
1. Render each page's Mohawk half at high resolution, in strips of about four numbered lines:
   `python3 ../run3/page.py {PDF} <pdf page> --info` for the size, then
   `python3 ../run3/page.py {PDF} <pdf page> --zoom 6 --clip x0,y0,x1,y1 --out /tmp/<id>-<page>-<n>.png`.
   Use paths under /tmp/<id>-… only (parallel workers must not share files).
2. Two readers, independently (two subagents on the strongest model, each given only conventions.md and the crops,
   neither seeing the other's work): each writes drafts/{p['id']}/reader-A.txt / reader-B.txt — one Mohawk line per
   printed line, prefixed with "page.line " (e.g. "256.3 "), words exactly as printed, in the conventions' characters.
3. Compare them by script (a word-by-word diff). Settle every disagreement on a fresh crop at --zoom 8 and log each
   decision in drafts/{p['id']}/establish-log.md (page.line · A · B · settled · why). Where the print itself is
   unclear (a mark broken, a letter filled in), keep the likelier reading and log it as UNSURE: the drafter's note
   must say so.
4. Write source/established/{p['id']}.txt: the settled Mohawk as running text, line-end hyphens joined (a word Hewitt
   breaks across two printed lines is one word), Hewitt's punctuation and capitals kept, a blank line wherever Hewitt
   starts a new indented paragraph. No line numbers, no glosses.
5. Set "name" (a short English name for what happens in this part) and "closing" in parts.json, and the next part's
   "after"; then pin: `python3 ../run3/r3.py pin iroquois-creation {p['id']}` (it checks the characters).
"""


def check_established(p):
    errs = []
    if not os.path.exists(est_path(p)):
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    raw = open(est_path(p), encoding='utf-8').read()
    if unicodedata.normalize('NFC', raw) != raw:
        errs.append('the established text is not NFC')
    bad = sorted({c for c in unicodedata.normalize('NFC', raw) if c not in ALLOWED and not unicodedata.combining(c)})
    if bad:
        errs.append(f'characters outside the conventions\' set: {" ".join(repr(c) for c in bad)} (see conventions.md, "The letters")')
    if re.search(r'\d', raw):
        errs.append('digits in the established text (line numbers left in?)')
    if raw.count('“') != raw.count('”'):
        errs.append('unbalanced quotation marks')
    d = R.drafts('iroquois-creation', p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name') or not p.get('closing'):
        errs.append('set "name" and "closing" for this part in parts.json before pinning')
    words = sum(len(R.tokens(x)) for x in paragraphs(p)) if os.path.exists(est_path(p)) else 0
    if words < 150:
        errs.append(f'only {words} words — a part of six printed pages should have several hundred; is the whole part there?')
    return errs


def packet(p):
    paras = paragraphs(p)
    a, b = pdf_pages(p)
    out = [f'# Packet — {p["id"]}: {p.get("name", "")} (Hewitt pp. {p["pages"]})', '',
           'The established Mohawk (pinned) follows, one paragraph per block; a unit\'s `t` is cut from it by script '
           '(a sentence, or a long sentence cut at its strongest pause).', '',
           f'Meaning check (public domain, never for wording): Hewitt\'s interlinear glosses and free translation on PDF '
           f'pages {a}–{b} of {PDF}. Render with ../run3/page.py.', '']
    for i, x in enumerate(paras):
        out += [f'¶{i + 1}', x, '']
    log = os.path.join(R.drafts('iroquois-creation', p['id']), 'establish-log.md')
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
    cfg = R.work_cfg('iroquois-creation')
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
                  'glossaryFile': 'iroquois-creation-glossary.json',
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
            warns.append(f'unit {k}: {len(s["t"].split())} words — Mohawk words are long; cut at the strongest pause past about twenty-five')
        if not s.get('i'):
            warns.append(f'unit {k}: no idiomatic English (give i on every unit: the literal layer of Mohawk is far from English)')
    return errs, warns
