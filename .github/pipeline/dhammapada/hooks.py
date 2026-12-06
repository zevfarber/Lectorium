"""The Dhammapada (Fausbøll 1855) — work hooks for .github/pipeline/run3/r3.py (set up 2026-12-06 with the pilot
dhammapada-001, at Zev's request: the first Pali text in Lectorium; Run 4, after Arda Viraf).

Scan-based, two firings a part: ACTION establish (Fausbøll's Roman text read from the page images of the 1855
edition and written in modern IAST, one block per verse), then ACTION draft (word-by-word layout like the Kalpasūtra
and the Gita: Devanagari `t` converted letter for letter from the romanization, `tr` the romanization, `words` with
glyphs and morph, glossary embedded in the part). One part = one vagga (chapter); the long last vagga is cut in two.

Files
  source/fausboll1855.pdf                the edition of record (Google scan of the Oxford copy; text p. 1 = PDF p. 21)
  source/fausboll1900.pdf                Fausbøll's second edition: a cross-check for letters only (its text is
                                         "corrected" to fit the metre, so its readings are never adopted; see conventions)
  source/raw/*_djvu.txt                  OCR of both — a working draft only, never adopted without the image
  source/established/<id>.json           the established text of a part (written in the establish firing)
  source/forms.json                      every word form glossed so far: {core: [{"lemma", "gloss"}, …]}
  drafts/<id>/units.json                 the drafter's units: {"about"?, "sentences": [{"t", "l", "i"?, "n"?}]}
  drafts/<id>/gloss.json                 the glosser's entries for novel forms (+ "__broaden__")
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
sys.path.insert(0, HERE)
import r3lib as R
import pali_lib as P

EST = os.path.join(HERE, 'source', 'established')
FORMS = os.path.join(HERE, 'source', 'forms.json')
PDF = 'source/fausboll1855.pdf'
OFFSET = 20                                   # PDF page (1-based) = printed page + 20
WORK_DEV, WORK_READ, WORK_EN = 'धम्मपद', 'Dhammapada', 'The Dhammapada'
IAST_OK = re.compile(r"^[a-zA-ZāīūṃṇṭḍṅñḷĀĪŪṆṬḌṄÑḶ’‘\-().,;:?!0-9 \n“”]+$")
JOIN_END = re.compile(r'[kgṅcjñṭḍṇtdnpbmyrlḷvsh][”’]?$')


# ---------------------------------------------------------------- established text
def est_path(p):
    return os.path.join(EST, p['id'] + '.json')


def established(p):
    return R.jload(est_path(p)) if os.path.exists(est_path(p)) else None


def slice_source(p):
    e = established(p)
    if e is None:
        return None
    return json.dumps(e['blocks'], ensure_ascii=False, sort_keys=True)


def verses(p):
    a, b = p['verses'].split('–')
    return int(a), int(b)


def previous(p):
    parts = R.parts_doc('dhammapada')['parts']
    k = [q['id'] for q in parts].index(p['id'])
    return parts[k - 1] if k > 0 else None


def check_established(p):
    errs = []
    e = established(p)
    if e is None:
        return [f'{est_path(p)} is missing']
    for k in ('pages', 'pdf_pages', 'heading', 'blocks'):
        if not e.get(k):
            errs.append(f'missing {k}')
    a, b = verses(p)
    nums = []
    for n, blk in enumerate(e.get('blocks') or []):
        t = blk.get('t', '')
        if not t.strip():
            errs.append(f'block {n}: empty')
            continue
        if not IAST_OK.match(t):
            bad = sorted(set(ch for ch in t if not IAST_OK.match(ch)))
            errs.append(f'block {n}: letters outside IAST: {bad}')
        if re.search(r'[a-zāīūṃṇṭḍ][0-9]|[0-9][a-zāīūṃṇṭḍ]', t):
            errs.append(f'block {n}: a figure touches a letter (a footnote number left in?) in {t[:60]!r}')
        if re.search(r'[áíúâîûḥ]|h̲', t):
            errs.append(f'block {n}: Fausbøll letters not put into IAST (á í ú â î û → ā ī ū; underlined h → h)')
        if t.count('“') != t.count('”') or t.count('(') != t.count(')'):
            errs.append(f'block {n}: unbalanced quotes or brackets')
        for tok in words_of(t):
            try:
                P.to_dev(tok['core'])
            except ValueError as ex:
                errs.append(f'block {n}: {ex}')
        kind = blk.get('kind')
        if kind in ('namo', 'colophon'):
            if blk.get('sec'):
                errs.append(f'block {n}: a {kind} block has no verse number')
            continue
        if kind:
            errs.append(f'block {n}: kind must be namo, colophon or absent (a verse)')
        if not str(blk.get('sec', '')).isdigit() or not blk.get('v'):
            errs.append(f'block {n}: a verse block needs its number in sec and v: true')
            continue
        nums.append(int(blk['sec']))
    if nums != list(range(a, b + 1)):
        errs.append(f'verse numbers must run {a}–{b} without a gap; got {nums[:5]}…{nums[-3:]}')
    ends_vagga = p.get('endsVagga', True)
    if ends_vagga and not any(x.get('kind') == 'colophon' for x in e.get('blocks') or []):
        errs.append('this part closes its vagga: the colophon line ("…vaggo … .") must be the last block')
    return errs


# ---------------------------------------------------------------- words
def words_of(t):
    """IAST Pali text -> words: whitespace tokens; a token ending in ’ (elision) or in a consonant (sārañ ca, katan” ti,
    dukkham anveti) is joined with the next, as Pali is written in Devanagari; a punctuation-only token is attached
    to the word before it. Keeps the line index."""
    out = []
    for li, line in enumerate(t.split('\n')):
        toks = line.split()
        k = 0
        while k < len(toks):
            raw = toks[k]
            while k + 1 < len(toks) and (raw.endswith('’') or JOIN_END.search(raw)) and not re.search(r'[,;:.?!]$', raw.rstrip('”’')):
                if raw.endswith('’') and raw.count('‘') > raw.count('’') - 1 and '‘' in raw:
                    break
                k += 1
                raw += ' ' + toks[k]
            k += 1
            if re.fullmatch(r'[.,;:?!”“]+', raw) and out:
                out[-1]['raw'] += ' ' + raw
                out[-1]['trail'] += ' ' + raw
                continue
            lead, core, trail = P.split_punct(raw)
            out.append({'raw': raw, 'line': li, 'lead': lead, 'trail': trail,
                        'hy': core.endswith('-'), 'core': core.rstrip('-')})
    return out


def forms_db():
    return R.jload(FORMS) if os.path.exists(FORMS) else {}


def forms(p):
    db = forms_db()
    seen, novel, known = set(), [], {}
    for b in established(p)['blocks']:
        for w in words_of(b['t']):
            c = w['core'].lower()
            if not c or c in seen:
                continue
            seen.add(c)
            if c in db:
                known[c] = db[c]
            else:
                novel.append(c)
    return novel, known


# ---------------------------------------------------------------- packets
def establish_packet(p):
    a, b = verses(p)
    pe, q = None, previous(p)
    while q is not None and pe is None:          # the nearest earlier part that is established (a blocked one is skipped)
        pe = established(q)
        q = previous(q)
    start = (int(pe['pdf_pages'].split('–')[-1]) if pe else 21)
    vg = p['vagga']
    return f"""# Establish — {p['id']}: vagga {vg} ({p['vaggaPali']}), verses {a}–{b} (Fausbøll 1855)

The part is verses {a}–{b}{' and the vagga\'s closing line ("' + p['vaggaPali'].replace('vagga', 'vaggo') + ' …")' if p.get('endsVagga', True) else ' (the vagga runs on into the next part: no closing line here)'}.
{'It starts with the vagga heading on' if p.get('opensVagga', True) else 'It starts mid-vagga, on'} PDF page {start} or just after it
(the page where the previous part ended{'' if pe else '; for the first part, the page with NAMO TASSA …'}). Each printed page has
the Pali verses at the top and Fausbøll's Latin translation below a rule: read only the Pali.

## Inputs
- Page images: `python3 ../run3/page.py {PDF} <pdf page> --zoom 4 --clip 20,30,334,300` (the top of the page, where
  the Pali stands; widen the clip downward if the verses run lower — the page is 344 × 573 points, see --info).
  The image is the authority for every letter.
- Working drafts, never adopted without the image: source/raw/fausboll1855_djvu.txt (OCR of this scan; it garbles
  the accents, ṃ and the dotted letters) and source/fausboll1900.pdf (Fausbøll's 1900 edition, PDF page = printed page + 19;
  a clean print, useful to confirm a letter the 1855 scan blurs — but its text was altered to fit the metre, so where the
  two editions differ in a word, the 1855 reading stands; list such places in the establish log).
- The model of form: source/established/dhammapada-001.json.

## What to write
source/established/{p['id']}.json:
{{"heading": "<Fausbøll's vagga heading as printed, in IAST, e.g. '2. Appamādavaggo.'>",
  "pages": "<printed pages, e.g. '4–6'>", "pdf_pages": "<PDF pages, e.g. '24–26'>",
  "blocks": [{{"sec": "<verse number>", "v": true, "t": "<the verse, one printed line per line, \\n between>"}}, …,
             {{"kind": "colophon", "p": true, "t": "<the closing line, e.g. 'Appamādavaggo dutiyo.'>"}}]}}

## How to read (Fausbøll's letters into IAST — conventions.md "Text")
- á í ú → ā ī ū; â î û (long vowel from contraction: nâdhigacchanti, tesûpasammati) → ā ī ū; ṁ → ṃ.
- His n with a tilde stands for both nasals: before k, kh, g, gh write ṅ (manopubbaṅgamā), elsewhere ñ (puñño, sārañ ca).
- His underlined h (h̲, the letter h standing alone, not part of kh, gh, th…) is plain h.
- Dots under t, d, n, l as printed (ṭ ḍ ṇ ḷ); double letters as printed (vuṭṭhi).
- Keep his punctuation (, ; : .), his hyphens (na-ppasahati), his apostrophe for an elided vowel (sammant’ idha), his
  spacing between words (even where later editions join or split words), capitals as printed. His „ “ quotation
  marks are written “ ”.
- Drop: verse numbers (they go into "sec"), page numbers, footnote marks, the Latin, line-end hyphens that only split
  a word across lines.
- A letter you cannot make out after enlarging: write your best reading and list it in drafts/{p['id']}/establish-log.md
  as unsure. Never fill a gap from memory, from another edition's wording, or from a translation.

## Then
`python3 ../run3/r3.py pin dhammapada {p['id']}` — it checks letters, quotes, verse order and that every word converts
to Devanagari. Log each decision in drafts/{p['id']}/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
"""


def packet(p):
    e = established(p)
    novel, known = forms(p)
    lines = [f"# Draft packet — {p['id']}: {p['name']} ({p['vaggaPali']}, vv. {p['verses']}; Fausbøll 1855 pp. {e['pages']})", '',
             'Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.',
             f'{len(novel)} novel forms (novel-forms.json), {len(known)} known (known-forms.json — reuse their glosses).', '',
             '## The established text (cut your units from it by script; never retype)', '']
    for b in e['blocks']:
        tag = b.get('kind') or f"v. {b['sec']}"
        lines += [f'[{tag}]', b['t'], '']
    lines += ['## units.json', '',
              '{"about": "<only in the first part of a vagga: two or three sentences on the vagga>",',
              ' "sentences": [{"t": "<one whole block, exactly as above; verse keeps its \\n>",',
              '                "l": "<literal; one line of l per line of t>", "i": "<idiomatic, when it differs>",',
              '                "n": "<note>"}]}',
              'One unit per block, in order: every verse is its own unit, and so is the closing line.', '',
              '## gloss.json (glosser, Sonnet)', '',
              '{"<form, lowercased, as in novel-forms.json>": [{"lemma": "<Pali dictionary form (Skt …)>", "gloss": "<meaning (grammar)>"}, …],',
              ' "__broaden__": {"<known form>": "<added sense, appended to its last entry after \' · \'>"}}',
              'A compound or a joined group (dukkham anveti, sārañ ca) gets one entry per member, in order.']
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- build
def _title(p, e):
    a, b = verses(p)
    rng = f'vv. {a}–{b}'
    vg_dev = P.to_dev(p['vaggaPali'].lower())
    title = f'{WORK_DEV} — {vg_dev}'
    read = f"{WORK_READ} — {p['vaggaPali']}"
    title_en = f"{WORK_EN} — {p['vagga']}: {p['name']} ({rng})"
    part = f"{p['seq']} · {p['name']} ({p['vaggaPali']}, {rng})"
    return title, read, title_en, part, rng


def assemble(p, units, gloss):
    e = established(p)
    db = dict(forms_db())
    gl = dict(gloss)
    broaden = gl.pop('__broaden__', {}) or {}
    for c, ms in gl.items():
        db[c.lower()] = [{'lemma': m['lemma'].strip(), 'gloss': m['gloss'].strip()} for m in ms]
    for c, extra in broaden.items():
        c = c.lower()
        if c in db and db[c]:
            last = dict(db[c][-1])
            if extra not in last['gloss']:
                last['gloss'] = last['gloss'] + ' · ' + extra
            db[c] = db[c][:-1] + [last]
    blocks = e['blocks']
    us = units.get('sentences', [])
    if len(us) != len(blocks):
        R.die(f'{len(us)} units for {len(blocks)} blocks: one unit per verse (and one for each namo/colophon line)')
    sentences, glossary = [], {}
    for ui, (u, b) in enumerate(zip(us, blocks)):
        want, got = words_of(u['t']), words_of(b['t'])
        if [w['core'] for w in want] != [w['core'] for w in got] or u['t'].count('\n') != b['t'].count('\n'):
            R.die(f'unit {ui}: its t is not block {ui} ({b.get("kind") or "v. " + str(b.get("sec"))}) word for word, line for line')
        words, t_parts = [], []
        for k, w in enumerate(got):
            c = w['core']
            br = k > 0 and w['line'] != got[k - 1]['line']
            dev = P.to_dev(c)
            ms = db.get(c.lower())
            if not ms:
                R.die(f'unit {ui}: no gloss for {c!r} (novel form missing from gloss.json)')
            morph = [{'lemma': m['lemma'], 'gloss': m['gloss'], 'g': [0]} for m in ms]
            glossary.setdefault(dev, c + ' — ' + '; '.join(m['lemma'] + ' — ' + m['gloss'] for m in ms))
            dtrail = P.dev_punct(w['trail']).replace(' ', '') + ('-' if w['hy'] else '')
            glyphs = ([{'s': w['lead'], 'tr': ' ', 'role': 'punct'}] if w['lead'] else []) + [{'s': dev, 'tr': c}] + \
                     ([{'s': dtrail, 'tr': ' ', 'role': 'punct'}] if dtrail else [])
            ent = {'reading': c, 'glyphs': glyphs, 'morph': morph}
            if br:
                ent['br'] = True
            words.append(ent)
            t_parts.append(('\n' if br else ' ') + w['lead'] + dev + (' ' + dtrail if dtrail[:1] in ('॥', '।') else dtrail))
        s = {'t': ''.join(t_parts).strip(' '), 'tr': b['t'], 'l': (u.get('l') or '').strip(), 'words': words}
        for f in ('i', 'n'):
            if (u.get(f) or '').strip():
                s[f] = u[f].strip()
        if b.get('kind'):
            s['p'] = True
        else:
            s['ln'] = int(b['sec'])
            s['v'] = True
            if ui == 0 or blocks[ui - 1].get('kind'):
                s['p'] = True
        sentences.append(s)
    title, read, title_en, part, rng = _title(p, e)
    story = {'id': p['id'], 'title': title, 'titleRead': read, 'titleEn': title_en,
             'work': WORK_DEV, 'workEn': WORK_EN, 'part': part,
             'language': 'Pali', 'langCode': None, 'script': 'devanagari', 'numbering': 'stanza',
             'source': R.work_cfg('dhammapada')['sourceStatement'].format(pages=e['pages'], rng=rng,
                                                                          vagga=e['heading'].strip()),
             'sentences': sentences, 'glossary': glossary}
    if (units.get('about') or '').strip():
        story['about'] = units['about'].strip()
    return story, {FORMS: db}


def validate(p, story):
    errs, warns = [], []
    for k, s in enumerate(story['sentences']):
        if s['l'].count('\n') != s['t'].count('\n'):
            errs.append(f'unit {k}: l has {s["l"].count(chr(10)) + 1} lines, t has {s["t"].count(chr(10)) + 1}')
        for w in s['words']:
            if not w.get('morph'):
                errs.append(f'unit {k}: {w["reading"]} has no gloss')
            core = next(g for g in w['glyphs'] if g.get('role') != 'punct')
            if P.to_dev(w['reading']) != core['s']:
                errs.append(f'unit {k}: Devanagari of {w["reading"]} does not re-derive')
        if not s.get('n'):
            warns.append(f'unit {k}: no note')
    have = set(story['glossary'])
    missing = sorted({w for s in story['sentences'] for w in P.WORD_DEV.findall(s['t'])} - have)
    if missing:
        errs.append(f'Devanagari words without a glossary entry: {missing[:20]}')
    return errs, warns
