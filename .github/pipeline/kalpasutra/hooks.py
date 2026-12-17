"""The Kalpasūtra (Jacobi 1879) — work hooks for .github/pipeline/run3/r3.py (set up 2026-12-06, after the
pilot kalpasutra-001 of 2026-11-21; Zev chose it for Run 3 that day).

Scan-based, two firings a part: ACTION establish (Jacobi's Roman text read from the page images of the
Wellcome scan, written as IAST blocks), then ACTION draft (word-by-word layout like the pilot and the Gita:
Devanagari `t` converted letter for letter from Jacobi's romanization, `tr` his romanization, `words` with
glyphs and morph, glossary embedded in the part).

Files
  source/jacobi1879-wellcome.pdf         the scan (printed page n = PDF page n + 16)
  source/raw/*_djvu.txt                  OCR of two other scans (archive.org) — a working draft only; it garbles
                                         Jacobi's accents and is never adopted without the image
  source/established/<id>.json           the established text of a part (written in the establish firing)
  source/forms.json                      every word form glossed so far: {core: [{"lemma", "gloss"}, …]}
  drafts/<id>/units.json                 the drafter's units: {"sentences": [{"t", "l", "i"?, "n"?}]}
  drafts/<id>/gloss.json                 the glosser's entries for novel forms (+ "__broaden__")
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
sys.path.insert(0, HERE)
import r3lib as R
import kalpa_lib as K

EST = os.path.join(HERE, 'source', 'established')
FORMS = os.path.join(HERE, 'source', 'forms.json')
PDF = 'source/jacobi1879-wellcome.pdf'
OFFSET = 16                                   # PDF page = printed page + 16
DIV = {'jinacaritra': ('जिणचरिय', 'Jiṇacariya', 'Life of the Jinas'),
       'sthaviravali': ('थेरावली', 'Therāvalī', 'The List of the Elders'),
       'samacari': ('सामायारी', 'Sāmāyārī', 'Rules for the Rainy Season')}
# Jacobi's own abbreviations, kept as printed (his note to §§163–165: he follows the manuscripts in not writing out
# the recurring words). Each printed group is one word: Devanagari initials with the abbreviation sign ॰, glossed
# and spoken as the words it stands for (2026-12-10, first in kalpasutra-019 §§163–167).
ABBR = {'ṇ. a. p.': 'ṇaṃ arahao purisādāṇīyassa', 'u.': 'ukkosiyā', 's. h.': 'saṃpayā hotthā',
        'a. p.': 'arahā purisādāṇīe', 'ṇ. A.': 'ṇaṃ Ariṭṭhanemissa', 'h.': 'hotthā',   # 020: a. p., ṇ. A., h.
        'd. y. v. s. a. a. s. k. g.': 'dasamassa ya vāsa-sayassa ayaṃ asīime saṃvacchare kāle gacchai',   # 021
        'ṇ. a. K.': 'ṇaṃ arahao Kosaliyassa',   # 022
        # 028 (Sāmācārī §§21–31): p. after vāsā-vāsaṃ; the going-out formula in three lengths ("v;" once, §31: words_of)
        'p.': 'pajjosaviyassa',
        'k. bh. v. p. v. n. v. p. v.': 'kulaṃ bhattāe vā pāṇāe vā nikkhamittae vā pavisittae vā',
        'bh. v. p. v. n. v. p. v.': 'bhattāe vā pāṇāe vā nikkhamittae vā pavisittae vā',
        'v. p. v. n. v. p. v.': 'vā pāṇāe vā nikkhamittae vā pavisittae vā'}
ABBR_MEANING = {'ṇ. a. p.': 'of the Arhat, chosen of men (the emphatic particle ṇaṃ, then genitive singular)',
                'u.': 'at its greatest (nominative singular feminine, with saṃpayā)',
                's. h.': 'the community was (saṃpayā nominative singular feminine; hotthā 3rd singular past of hu-, "be")',
                'a. p.': 'the Arhat, chosen of men (nominative singular masculine, in apposition to the name before)',
                'ṇ. A.': 'of Ariṣṭanemi (the emphatic particle ṇaṃ, then the genitive singular of the name)',
                'h.': 'was, there were (3rd singular past of hu-, "be")',
                'd. y. v. s. a. a. s. k. g.': 'and of the tenth century this is the eightieth year: time is passing '
                                              '(the closing formula of §§183–185, written there in full)',
                'ṇ. a. K.': 'of the Arhat of Kosala (the emphatic particle ṇaṃ, then genitive singular; written out in §§213–214)',
                'p.': 'of (a monk) who has entered upon (the rains-residence) (genitive singular masculine of the past '
                      'participle of pajjosav-; written out in Sāmācārī §20)',
                'k. bh. v. p. v. n. v. p. v.': '(into a householder’s) house, for food or for drink, to go out or to go in '
                                               '(kulaṃ accusative; bhattāe, pāṇāe dative; nikkhamittae, pavisittae '
                                               'infinitives; written out in Sāmācārī §§20–21)',
                'bh. v. p. v. n. v. p. v.': 'for food or for drink, to go out or to go in (bhattāe, pāṇāe dative; '
                                            'nikkhamittae, pavisittae infinitives; written out in Sāmācārī §§20–21)',
                'v. p. v. n. v. p. v.': 'or for drink, to go out or to go in (vā "or"; pāṇāe dative; nikkhamittae, '
                                        'pavisittae infinitives; written out in Sāmācārī §§20–21)'}


# 030 (Sām. §§48–51): 'vāsā-vāsaṃ p. bhikkhū ya icchijjā' — before the nominative bhikkhū, p. stands for the nominative
# pajjosavie, as §46 writes it out ('vāsā-vāsaṃ pajjosavie bhikkhū ya icchijjā'), not the genitive of 028/029.
ABBR_BEFORE = {('p.', 'bhikkhū'): ('pajjosavie', 'who has entered upon (the rains-residence) (nominative singular masculine of '
                                                'the past participle of pajjosav-, with bhikkhū; written out in Sāmācārī §46)')}


# 031 (Sām. §§53, 55, 56): 'vāsā-vāsaṃ p. (no) kappai niggaṃthāṇa vā niggaṃthīṇa vā' — where the rule is for the
# Nirgranthas in the plural, p. stands for the genitive plural pajjosaviyāṇaṃ, as Sāmācārī §§9, 10, 17 write it out
# ('vāsā-vāsaṃ pajjosaviyāṇaṃ (no) kappai niggaṃthāṇa vā niggaṃthīṇa vā'). Keyed on niggaṃthāṇa within the next
# three words. (028 §27 and 029 §§40, 42, 44 were published with pajjosaviyassa there: QUESTIONS.md, 2026-12-16.)
P_PLURAL = ('pajjosaviyāṇaṃ', 'of (the monks and nuns) who have entered upon (the rains-residence) (genitive plural of '
                              'the past participle of pajjosav-, with niggaṃthāṇa vā niggaṃthīṇa vā; written out in '
                              'Sāmācārī §§9, 10 and 17)')


def abbr_exp(c, nxt, after=()):
    """The words an abbreviation stands for here, and their meaning: (expansion, meaning).
    nxt is the next word's core; after, the cores of the next few words (nxt first)."""
    if c == 'p.' and 'niggaṃthāṇa' in list(after)[:3]:
        return P_PLURAL
    return ABBR_BEFORE.get((c, nxt)) or (ABBR[c], ABBR_MEANING[c])


def _abbr_at(toks, ab):
    """The printed tokens are the group ab: '' if exactly, the punctuation if the last dot is printed as ';' (§31 "p. v;"),
    None if not."""
    if len(toks) != len(ab.split()):
        return None
    got = ' '.join(toks).lstrip('\u2060')
    if got == ab:
        return ''
    if ab.endswith('.') and got.endswith(';') and got[:-1] + '.' == ab:
        return ';'
    # 030 (Sām. §46): punctuation after the last dot ("v.,", "v.;", "v.’;"): returned with the dot kept in front
    m_ = re.fullmatch(re.escape(ab) + r'([,;:’]+)', got)
    if ab.endswith('.') and m_:
        return '.' + m_.group(1)
    return None


def is_abbr(core):
    return core in ABBR


def dev_of(core):
    """Devanagari of a word core: an abbreviation is its initials, each with the abbreviation sign ॰."""
    if core in ABBR:
        out = ''
        for x in core.split():
            x = x.rstrip('.;').lower()     # the printed initial: one letter, or two for an aspirate (bh. 028)
            out += ('अ' if x == 'a' else 'उ' if x == 'u' else K.to_dev(x + 'a')) + '॰'
        return out
    return K.to_dev(core)


IAST_OK = re.compile(r"^[a-zA-ZāīūṛṝḷṃṇṭḍṅñśṣĀĪŪṚṆṬḌŚṢ’‘\-\[\]().,;:|?!0-9 \n“”\"'—]+$")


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


def previous(p):
    parts = R.parts_doc('kalpasutra')['parts']
    k = [q['id'] for q in parts].index(p['id'])
    return parts[k - 1] if k > 0 else None


def last_section(p):
    """(division, last section number) of a part: from its established file, or the pilot's source."""
    if p is None:
        return ('jinacaritra', 4)
    e = established(p)
    if e is None:
        return None
    b = [x for x in e['blocks'] if str(x.get('sec', '')).isdigit()][-1]
    return (b['div'], int(b['sec']))


def check_established(p):
    errs = []
    e = established(p)
    if e is None:
        return [f'{est_path(p)} is missing']
    for k in ('name', 'pages', 'blocks'):
        if not e.get(k):
            errs.append(f'missing {k}')
    blocks = e.get('blocks') or []
    prev = last_section(previous(p))
    if prev is None:
        errs.append('the previous part is not established yet')
    expect = prev
    for n, b in enumerate(blocks):
        t = b.get('t', '')
        if b.get('div') not in DIV:
            errs.append(f'block {n}: div must be one of {sorted(DIV)}')
        if not t.strip():
            errs.append(f'block {n}: empty')
            continue
        if not IAST_OK.match(t):
            bad = sorted(set(ch for ch in t if not IAST_OK.match(ch)))
            errs.append(f'block {n}: letters outside IAST: {bad}')
        if re.search(r'[a-zāīūṃṇṭḍ][0-9]|[0-9](?!tt[āa]\b)[a-zāīūṃṇṭḍ]', t):   # 2ttā is the manuscripts' abbreviation
            errs.append(f'block {n}: a figure touches a letter (a footnote number left in?) in {t[:60]!r}')
        if t.count('[') != t.count(']') or t.count('(') != t.count(')'):
            errs.append(f'block {n}: unbalanced brackets')
        for tok in words_of(t):
            if re.fullmatch(r'[0-9]+', tok['core']):
                continue
            try:
                dev_of(tok['core'])
            except ValueError as ex:
                errs.append(f'block {n}: {ex}')
        sec = str(b.get('sec', ''))
        if sec and not sec.isdigit():
            errs.append(f'block {n}: sec must be a number or empty (a verse block inside the open section)')
        elif sec and expect and (b['div'], int(sec)) != expect:
            d, s = expect
            ok = (b['div'] == d and int(sec) == s + 1) or (b['div'] != d and int(sec) == 1)
            if not ok:
                errs.append(f'block {n}: section {b["div"]} §{sec} does not follow {d} §{s}')
            expect = (b['div'], int(sec))
        elif not sec and n == 0:
            errs.append('block 0: the first block opens a section and needs its number in sec')
    if blocks and not blocks[0].get('p'):
        errs.append('the first block must open a section (p: true)')
    return errs


# ---------------------------------------------------------------- words
def words_of(t):
    """Jacobi's IAST text -> words: whitespace tokens, a token ending in ’ or in a consonant joined with the next (ih’ eva, jogam uvāgaeṇaṃ),
    a punctuation-only token (| || , ; :) attached to the word before it. Keeps the line index."""
    out, depth = [], 0
    for li, line in enumerate(t.split('\n')):
        toks = line.split()
        # 'ajjiyā-s. h.' (022 §§215–218): an abbreviation hyphen-joined to the noun before it -> 'ajjiyā-' + 's. h.'
        # (028 §§22–24, 31: 'gāhāvai-k. bh. v. …' likewise, for any group of two or more initials)
        j = 0
        while j < len(toks):
            m_ = re.fullmatch(r'(.+-)([^-\s]+\.)', toks[j])
            if m_ and any(len(ab.split()) > 1 and _abbr_at([m_.group(2)] + toks[j + 1:j + len(ab.split())], ab) is not None
                          for ab in ABBR):
                toks[j:j + 1] = [m_.group(1), '\u2060' + m_.group(2)]
            j += 1
        for ab in sorted(ABBR, key=len, reverse=True):        # an abbreviation group is one token
            n_ = len(ab.split())
            j = 0
            while j + n_ <= len(toks):
                glue = toks[j].startswith('\u2060')
                trail = _abbr_at(toks[j:j + n_], ab)
                if trail is not None:
                    toks[j:j + n_] = [('\u2060' if glue else '') + ab.replace(' ', '\u00a0') + ('\u2063' + trail if trail else '')]
                j += 1
        k = 0
        while k < len(toks):
            raw = toks[k]
            depth += raw.count('‘')
            while k + 1 < len(toks):
                # an elision mark (ih’ eva) or a consonant ending before the next word (jogam uvāgaeṇaṃ) joins them;
                # a ’ that closes an open ‘quotation’ does not
                if raw.endswith('’') and depth > 0 and not (re.match(r'[aāiīuūeo]', toks[k + 1]) and not re.search(r'[.,;:?!]’$', raw)):
                    depth -= 1    # a ’ inside a quotation closes it unless it stands bare before a vowel (jah’ eyaṃ: elision)
                    break
                if not (raw.endswith('’') or re.search(r'[kgcjṭḍtdpbmnyrlvsh]$', raw)):
                    break
                if re.match(r'[\[(‘0-9]', toks[k + 1]):   # never join into a bracket, a quotation or a figure
                    break
                if re.search(r'[.,;:?!]’$', raw):    # 031 (Sām. §52): a ’ after punctuation closes a quotation, even one
                    break                            # Jacobi never opened ('ṭhāittae.’ atthi'); it is never an elision
                if raw.endswith('’') and not re.match(r'[aāiīuūeo]', toks[k + 1]):   # an elision ’ stands before a vowel;
                    break                                                         # before a consonant it closes a quotation
                k += 1
                raw += ' ' + toks[k]
                depth += toks[k].count('‘')
            else:
                if raw.endswith('’') and depth > 0:
                    depth -= 1
            k += 1
            if '\u00a0' in raw or raw.lstrip('\u2060').split('\u2063')[0] in ABBR:
                core, _, tr_ = raw.replace('\u00a0', ' ').lstrip('\u2060').partition('\u2063')
                out.append({'raw': core[:-1] + tr_ if tr_ else core, 'line': li, 'lead': '',
                            'trail': tr_[1:] if tr_.startswith('.') else tr_, 'hy': False,
                            'core': core, 'abbr': True,
                            'glue': raw.startswith('\u2060')})
                continue
            if re.fullmatch(r'[|.,;:?!\]—]+', raw) and out:   # — : Jacobi's dash (Sām. §18), stands with the word before
                out[-1]['raw'] += ' ' + raw
                out[-1]['trail'] += ' ' + raw
                continue
            lead, core, trail = K.split_punct(raw)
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
            if not c or c in seen or re.fullmatch(r'[0-9]+', c) or w.get('abbr'):
                continue
            seen.add(c)
            if c in db:
                known[c] = db[c]
            else:
                novel.append(c)
    return novel, known


# ---------------------------------------------------------------- packets
def establish_packet(p):
    e_prev = last_section(previous(p))
    a, _, b = p['pages'].partition('–')
    b = b or a   # a one-page part (030, 031)
    pdfs = f'{int(a) + OFFSET}–{int(b) + OFFSET}' if a != b else f'{int(a) + OFFSET}'
    return f"""# Establish — {p['id']} (Jacobi 1879, printed pp. {p['pages']} = PDF pp. {pdfs})

The part opens with the section after {e_prev[0]} §{e_prev[1]} (the previous part's last) and runs to the end of the
last section whose closing number "(n.)" stands on printed p. {b}. If a section that starts on p. {b} runs on, take it
to its end on the next page. If no section ends on p. {b}, stop at the end of the first section that ends after it.

## Inputs
- Page images: render each page you need, e.g.
  `python3 ../run3/page.py {PDF} <pdf page> --zoom 3 --clip 0,0,595,300 --out <png>` (top third; --clip is in PDF points, the page is 595 × 842), `--clip 0,280,595,580` and `--clip 0,560,595,842` (middle and bottom
  thirds); read at full size, and enlarge doubtful spots (--zoom 6–10 on a small clip). The image is the authority for every letter.
- Working draft: source/raw/*_djvu.txt (OCR of two other scans of the same edition; search for the previous part's
  closing words). It drops and garbles Jacobi's accents (â, ṃ, ṇ, ṭ, ḍ, dotted ọ); never adopt a reading from it
  without the image.
- The pilot's established text, source/jinacaritra-jacobi1879.json, is the model of form.

## What to write
source/established/{p['id']}.json:
{{"name": "<a short English name for the part, e.g. 'The interpretation of the dreams'>",
  "pages": "{p['pages']}",
  "blocks": [{{"div": "jinacaritra|sthaviravali|samacari", "sec": "<section number>", "p": true, "t": "<text>"}},
             {{"div": "…", "sec": "<same number>", "v": true, "t": "<verse, one printed line per line, \\n between>"}}, …]}}
One block per section (p: true), plus a separate block (v: true, p absent) for each verse passage inside a section.
A new division (Jacobi's headings: Sthavirāvalī, Sāmācārī) starts again at § 1.

## How to read (Jacobi's Roman letters into IAST — as in the pilot, conventions.md "Text")
- â ê î ô û → ā e ī o ū; his dotted ọ (o from contraction) → o; ṃ ṇ ṭ ḍ as printed; ’ for his elision mark.
- Keep his hyphens between compound members, his brackets ( ) and [ ], his punctuation (, ; : . | ||), capitals as printed.
- Drop: footnote numbers (small raised figures), the section numbers "(n.)" (they go into "sec"), page headers, the
  footnotes at the foot of the page, line-end hyphens that only split a word across lines (join the word; keep a
  hyphen that stands between compound members).
- Keep: italic *jāva* / *jāv’* as the plain word (Jacobi's italics mark the abbreviation "… and so on, up to …" — the
  drafter's note says so); the figure 2 after a word (the manuscripts' sign that the word is said twice) as a
  separate token "2".
- A letter you cannot make out after enlarging: write your best reading and list it in drafts/{p['id']}/establish-log.md
  as unsure. Never fill a gap from memory or from a translation.

## Then
`python3 ../run3/r3.py pin kalpasutra {p['id']}` — it checks letters, brackets, section order and that every word
converts to Devanagari. Log each decision in drafts/{p['id']}/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
"""


def packet(p):
    e = established(p)
    novel, known = forms(p)
    lines = [f"# Draft packet — {p['id']}: {e['name']} (Jacobi pp. {e['pages']})", '',
             'Model of shape and register: kalpasutra-001.json (the pilot). Conventions: conventions.md.',
             f'{len(novel)} novel forms (novel-forms.json), {len(known)} known (known-forms.json — reuse their glosses).', '',
             '## The established text (cut your units from it by script; never retype)', '']
    for b in e['blocks']:
        tag = f"{b['div']} §{b.get('sec', '')}" + (' verse' if b.get('v') else '')
        lines += [f'[{tag}]', b['t'], '']
    lines += ['## units.json', '',
              '{"sentences": [{"t": "<an exact stretch of one block, its words in order; verse keeps its \\n>",',
              '                "l": "<literal; verse: one line of l per line of t>", "i": "<idiomatic, when it differs>",',
              '                "n": "<note>"}]}',
              'Units tile the blocks in order with nothing left over; a unit never crosses from one block into the next.', '',
              '## gloss.json (glosser, Sonnet)', '',
              '{"<form, lowercased, as in novel-forms.json>": [{"lemma": "<Prakrit stem (Skt …)>", "gloss": "<meaning (grammar)>"}, …],',
              ' "__broaden__": {"<known form>": "<added sense, appended to its last entry after \' · \'>"}}',
              'A compound gets one entry per member, in order (as in the pilot: savva-sāhūṇaṃ → savva, sāhu). Every novel form needs',
              'an entry; the figure 2 needs none.']
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- build
def _title(p, e):
    divs = []
    for b in e['blocks']:
        if b['div'] not in divs:
            divs.append(b['div'])
    secs = [int(b['sec']) for b in e['blocks'] if str(b.get('sec', '')).isdigit()]
    rng = f'§§{min(secs)}–{max(secs)}' if len(set(secs)) > 1 else f'§{secs[0]}'
    d = DIV[divs[0]]
    title = 'कप्पसुत्त — ' + ' · '.join(DIV[x][0] for x in divs)
    read = 'Kappasutta — ' + ' · '.join(DIV[x][1] for x in divs)
    title_en = f"The Kalpasūtra — {' · '.join(DIV[x][2] for x in divs)}: {e['name']} ({rng})"
    return title, read, title_en, f"{p['seq']} · {e['name']} ({rng})", rng, d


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
    blocks = [(b, words_of(b['t'])) for b in e['blocks']]
    bi, wi, sentences, glossary = 0, 0, [], {}
    for ui, u in enumerate(units.get('sentences', [])):
        want = words_of(u['t'])
        if bi >= len(blocks):
            R.die(f'unit {ui}: the established text is used up')
        b, ws = blocks[bi]
        got = ws[wi:wi + len(want)]
        if [w['core'] for w in got] != [w['core'] for w in want]:
            R.die(f'unit {ui}: its t is not the next stretch of block {bi} ({b["div"]} §{b.get("sec")}); '
                  f'expected to start {ws[wi]["raw"]!r}' if wi < len(ws) else f'unit {ui}: block {bi} is used up')
        if any(w['line'] != g['line'] for w, g in zip(want, [{'line': x['line'] - got[0]['line']} for x in got])):
            R.die(f'unit {ui}: line breaks differ from the source')
        words, t_parts, tr_parts = [], [], []
        for k, w in enumerate(got):
            c = w['core']
            br = k > 0 and w['line'] != got[k - 1]['line']
            if w.get('abbr'):
                dev = dev_of(c)
                exp, meaning = abbr_exp(c, got[k + 1]['core'] if k + 1 < len(got) else None,
                                         [x['core'] for x in got[k + 1:k + 4]])
                note = (f'not a word: Jacobi’s abbreviation (as in the manuscripts) of “{exp}”, '
                        f'{meaning}; said in full')
                morph = [{'lemma': exp, 'gloss': note, 'g': [0]}]
                for part in K.WORD_DEV.findall(dev):     # the reader's word pattern stops at ॰: key each initial
                    if part in glossary and exp not in glossary[part]:
                        glossary[part] += ' · (with ॰) ' + c + ' = ' + exp
                    glossary.setdefault(part, c + ' — abbreviation of ' + exp + ' (' + meaning + ')')
            elif re.fullmatch(r'[0-9]+', c):
                dev = c.translate(str.maketrans('0123456789', '०१२३४५६७८९'))
                morph = [{'lemma': c, 'gloss': 'repeat the word before (the manuscripts’ sign that it is said twice)', 'g': [0]}]
            else:
                dev = K.to_dev(c)
                ms = db.get(c.lower())
                if not ms:
                    R.die(f'unit {ui}: no gloss for {c!r} (novel form missing from gloss.json)')
                morph = [{'lemma': m['lemma'], 'gloss': m['gloss'], 'g': [0]} for m in ms]
                glossary.setdefault(dev, c + ' — ' + '; '.join(m['lemma'] + ' — ' + m['gloss'] for m in ms))
                for part in K.WORD_DEV.findall(dev):   # २त्ता: the reader's word pattern skips the figure, so key
                    if part != dev:                     # the letters too (2026-12-06, first 2ttā in kalpasutra-002)
                        glossary.setdefault(part, glossary[dev])
            dtrail = K.dev_punct(w['trail']).replace('। ॥', '॥').replace('। ।', '।').replace(' ', '') + ('-' if w['hy'] else '')
            glyphs = ([{'s': w['lead'], 'tr': ' ', 'role': 'punct'}] if w['lead'] else []) + [{'s': dev, 'tr': c}] + \
                     ([{'s': dtrail, 'tr': ' ', 'role': 'punct'}] if dtrail else [])
            ent = {'reading': c, 'glyphs': glyphs, 'morph': morph}
            if w.get('abbr'):
                ent['say'] = exp
            if br:
                ent['br'] = True
            words.append(ent)
            sep = '\n' if br else '' if w.get('glue') else ' '
            t_parts.append(sep + w['lead'] + dev + (' ' + dtrail if dtrail and dtrail[0] in '।॥' else dtrail))
            tr_parts.append(sep + ('⟨' + exp + '⟩' + w['trail'] if w.get('abbr') else w['raw']))
        s = {'t': ''.join(t_parts).strip(' '), 'tr': ''.join(tr_parts).strip(' '), 'l': (u.get('l') or '').strip(), 'words': words}
        for f in ('i', 'n'):
            if (u.get(f) or '').strip():
                s[f] = u[f].strip()
        if wi == 0:
            if b.get('p'):
                s['p'] = True
            if str(b.get('sec', '')).isdigit():
                s['ln'] = int(b['sec'])
        if b.get('v'):
            s['v'] = True
        sentences.append(s)
        wi += len(want)
        if wi == len(ws):
            bi, wi = bi + 1, 0
    if bi != len(blocks):
        R.die(f'the units stop before the end of the text (block {bi} of {len(blocks)})')
    title, read, title_en, part, rng, d = _title(p, e)
    story = {'id': p['id'], 'title': title, 'titleRead': read, 'titleEn': title_en,
             'work': 'कप्पसुत्त', 'workEn': 'The Kalpasūtra', 'part': part,
             'language': 'Prakrit', 'langCode': None, 'script': 'devanagari', 'numbering': 'stanza',
             'source': R.work_cfg('kalpasutra')['sourceStatement'].format(pages=e['pages'], rng=rng),
             'sentences': sentences, 'glossary': glossary}
    if (units.get('about') or '').strip():
        story['about'] = units['about'].strip()
    speak_figures(p, story)
    return story, {FORMS: db}


def speak_figures(p, story):
    """Every figure gets its spoken form (2026-12-09, numwords.prakrit_figures): 2 = the word said again, 2 ttā =
    the absolutive the note names (or one the text writes out elsewhere), vā 3 = the other two tenses, a section
    or dream number = the Prakrit number word. validate() refuses a figure left without one."""
    import glob as _g
    sys.path.insert(0, os.path.join(R.ROOT, '.github', 'scripts'))
    import numwords as NW
    pub = []
    for f in sorted(_g.glob(os.path.join(R.ROOT, 'kalpasutra-*.json'))):
        if os.path.basename(f) != p['id'] + '.json':
            pub += R.jload(f).get('sentences', [])
    learned = NW.learn_absolutives(pub + story['sentences'])
    learned.update(NW.learn_tenses(pub + story['sentences']))
    prev = None
    order = [q['id'] for q in R.parts_doc('kalpasutra')['parts']]
    i = order.index(p['id']) if p['id'] in order else 0
    if i > 0 and os.path.exists(os.path.join(R.ROOT, order[i - 1] + '.json')):
        prev = (R.jload(os.path.join(R.ROOT, order[i - 1] + '.json')).get('sentences') or [None])[-1]
    for s in story['sentences']:
        NW.prakrit_figures(s, prev, learned)
        _phrase_twice(s)
        _four_foods(s)
        prev = s


FOUR_FOODS = {'asaṇaṃ': 'pāṇaṃ vā khāimaṃ vā sāimaṃ vā'}
FOUR_FOODS_BARE = {'asaṇaṃ': 'pāṇaṃ khāimaṃ sāimaṃ'}


def _four_foods(s):
    """'asaṇaṃ vā 4' (029, Sām. §§42-43): the 4 stands for the rest of the four kinds of food, written out in §40
    (asaṇaṃ vā pāṇaṃ vā khāimaṃ vā sāimaṃ vā); numwords would otherwise read it as a count (cattāri)."""
    ws = s.get('words') or []
    pos = 0
    for j, w in enumerate(ws):
        if w.get('reading') == '4' and j > 1 and ws[j - 1].get('reading') == 'vā' and ws[j - 2].get('reading') in FOUR_FOODS:
            first = ws[j - 2]['reading']
            say = FOUR_FOODS[first]
            w['say'], w['num'] = say, '4'
            w['numNote'] = ('not a number: the scribes\' sign for the rest of the list of the four kinds of food ('
                            + first + ' vā ' + say + ': “food, drink, dainties or relishes”)')
            w['morph'] = [{'lemma': '4', 'gloss': w['numNote'], 'g': [0]}]
            tr = s.get('tr', '')
            k = tr.find('vā cattāri', pos)
            if k < 0:
                k = tr.find('vā 4', pos)
                old = 'vā 4'
            else:
                old = 'vā cattāri'
            if k >= 0:
                rep = 'vā ⟨' + say + '⟩'
                s['tr'] = tr[:k] + rep + tr[k + len(old):]
                pos = k + len(rep)
        elif w.get('reading') == '4' and j > 0 and ws[j - 1].get('reading') in FOUR_FOODS_BARE:
            # 030 (Sām. §51): 'asaṇaṃ 4' with no vā = the bare list asaṇaṃ pāṇaṃ khāimaṃ sāimaṃ.
            first = ws[j - 1]['reading']
            say = FOUR_FOODS_BARE[first]
            w['say'], w['num'] = say, '4'
            w['numNote'] = ('not a number: the scribes\' sign for the rest of the list of the four kinds of food ('
                            + first + ' ' + say + ': “food, drink, dainties and relishes”)')
            w['morph'] = [{'lemma': '4', 'gloss': w['numNote'], 'g': [0]}]
            tr = s.get('tr', '')
            for old in (first + ' cattāri', first + ' 4'):
                k = tr.find(old, pos)
                if k >= 0:
                    rep = first + ' ⟨' + say + '⟩'
                    s['tr'] = tr[:k] + rep + tr[k + len(old):]
                    pos = k + len(rep)
                    break


# 029 (Sām. §§44-45): 'niggaṃtheṇa vā 2' = niggaṃtheṇa vā niggaṃthīe vā, the pair in the other gender.
# 032 (Sām. §58): the nominative 'je ṇaṃ niggaṃtho vā 2' = niggaṃtho vā niggaṃthī vā.
OTHER_GENDER = {'niggaṃtho': 'niggaṃthī', 'niggaṃtheṇa': 'niggaṃthīe', 'niggaṃthāṇa': 'niggaṃthīṇa', 'niggaṃthāṇaṃ': 'niggaṃthīṇaṃ'}


def _phrase_twice(s):
    """'X vā 2' (028, Sām. §19 imaṃ vā 2): the 2 repeats the pair 'X vā' ("X or X"), not the bare vā."""
    ws = s.get('words') or []
    for j, w in enumerate(ws):
        if w.get('reading') == '2' and j > 1 and ws[j - 1].get('reading') == 'vā' and w.get('say') == 'vā':
            x = ws[j - 2]['reading']
            if x in OTHER_GENDER:
                say = OTHER_GENDER[x] + ' vā'
                w['say'] = say
                w['numNote'] = ('not a number: the scribes\' sign for the same pair in the other gender ('
                                + x + ' vā ' + say + ': “monk or nun”)')
            else:
                say = x + ' vā'
                w['say'] = say
                w['numNote'] = ('not a number: the scribes\' sign that the words before are said again ('
                                + say + ' ' + say + ': “this or that”)')
            w['morph'] = [{'lemma': '2', 'gloss': w['numNote'], 'g': [0]}]
            s['tr'] = s.get('tr', '').replace('vā ⟨vā⟩', 'vā ⟨' + say + '⟩', 1)


def validate(p, story):
    errs, warns = [], []
    for k, s in enumerate(story['sentences']):
        if s.get('v') and s['l'].count('\n') != s['t'].count('\n'):
            errs.append(f'unit {k}: verse l has {s["l"].count(chr(10)) + 1} lines, t has {s["t"].count(chr(10)) + 1}')
        for w in s['words']:
            if not w.get('morph'):
                errs.append(f'unit {k}: {w["reading"]} has no gloss')
            core = next(g for g in w['glyphs'] if g.get('role') != 'punct')
            if not re.fullmatch(r'[0-9]+', w['reading']) and dev_of(w['reading']) != core['s']:
                errs.append(f'unit {k}: Devanagari of {w["reading"]} does not re-derive')
            if re.fullmatch(r'[0-9]+(?:ttā)?', w['reading']) and not w.get('say'):
                errs.append(f'unit {k}: the figure {w["reading"]} has no spoken form; say in the note what it stands '
                            f'for ("2 ttā stands for karittā", "read āyāiṃsu vā āyāiṃti vā āyāissaṃti vā")')
        if not s.get('n'):
            warns.append(f'unit {k}: no note')
    have = set(story['glossary'])
    missing = sorted({w for s in story['sentences'] for w in K.WORD_DEV.findall(s['t'])} - have)
    if missing:
        errs.append(f'Devanagari words without a glossary entry: {missing[:20]}')
    return errs, warns
