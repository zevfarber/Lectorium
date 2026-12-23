"""Kalīla wa-Dimna (Ibn al-Muqaffaʿ's Arabic, de Sacy 1816) — work hooks for .github/pipeline/run3/r3.py.

Set up 2026-12-23. The text is read from the page images by two independent readers (todo → established), then
vocalised, romanised and translated (established → published). The vocalised text must strip back to the
established letters exactly, as in the Nights: see conventions.md, "Hamza".

    python3 hooks.py fix  <id>    after drafting: repairs hamza encoding and word joins in units.json (and
                                  gloss.json's keys), and reports every word that differs from the page
    python3 hooks.py need <id>    word forms of units.json with no glossary entry yet -> drafts/<id>/need.json,
                                  each with the Nights glossary's entry as a suggestion where it has one
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PIPE, 'run3'))
sys.path.insert(0, os.path.join(PIPE, 'nights', 'tools'))
import r3lib as R
import check_slice as C            # the Nights' Arabic comparison (bare / words / align), used read-only

WORK = 'kalila'
PDF = 'source/raw/desacy1816-arabic.pdf'
GLOSS = os.path.join(R.ROOT, 'kalila-glossary.json')
NIGHTS = os.path.join(R.ROOT, 'nights-glossary.json')
EMEND = os.path.join(HERE, 'emend.json')
MARKS = '\u064b-\u0655\u0670'
LINE = re.compile(r'^(\d+)\.(\d+) (.+)$')
ALLOWED = re.compile(r'^[\u0621-\u063a\u0641-\u064a' + MARKS + r' *]+$')      # no tatweel, no digits, no Latin


def est_path(p):
    return os.path.join(HERE, 'source', 'established', p['id'] + '.txt')


def pages(p):
    x = [int(v) for v in p['pages'].split('–')]
    return x[0], x[-1]


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return open(est_path(p), encoding='utf-8').read().strip()


def lines(p):
    """[(ref, printed line)]"""
    return [(f'{m[1]}.{m[2]}', m[3]) for m in map(LINE.match, slice_source(p).splitlines()) if m]


def emends(p):
    return [e for e in (R.jload(EMEND) if os.path.exists(EMEND) else []) if e['id'] == p['id']]


def printed_words(p):
    """The page's words with their printed marks, emend.json applied. A correction may hold several words or none."""
    out, left = [], emends(p)
    for ref, t in lines(p):
        ws = C.words(t)
        for e in [e for e in left if e['ref'] == ref]:
            hits = [i for i, w in enumerate(ws) if w == e['print']]
            n = e.get('nth', 1)
            if len(hits) < n:
                R.die(f'emend.json: {e["print"]!r} (nth {n}) is not on line {ref} of the established text')
            ws[hits[n - 1]:hits[n - 1] + 1] = e['read'].split()
            left = [x for x in left if x is not e]
        out += ws
    if left:
        R.die(f'emend.json: no such line in the established text: {[e["ref"] for e in left]}')
    return out


def establish_packet(p):
    a, b = pages(p)
    if p['chapterPart'] == 1:
        start = f'the chapter heading on p. {a} («{p["chapterAr"]}»; the heading is the first line)'
        if p['id'] == 'kalila-001':
            start = 'the book title, the basmala and the word مقدمة on p. 2 (they are the first lines)'
    else:
        start = f'just after the previous part\'s last words: «{p.get("after") or "NOT SET — the previous part must be established first; if it is not, stop"}»'
    end = (f'the end of the chapter on p. {b}, with its closing formula (انقضى باب …) where it has one'
           if p['chapterPart'] == p['chapterParts'] else
           f'the last strong sense break (the end of a tale, of a speech or of a sentence) on p. {b}; if a sentence runs over the '
           f'page end, follow it to its end. Never stop inside a tale\'s last lines to keep to the page')
    return f"""# Establish — {p['id']}: de Sacy pp. {p['pages']} (PDF pages {a - 1}–{b - 1} of {PDF})

Chapter: {p['group']} ({p['chapterAr']}), part {p['chapterPart']} of {p['chapterParts']}.
Read conventions.md first ("The letters" and "Establishing a part"). The page image is the authority for every letter and mark.

Starts: {start}.
Ends: {end}.

1. Render each page in two halves (upper and lower, overlapping by a line):
   `python3 ../run3/page.py {PDF} <pdf page> --info` for the size, then
   `python3 ../run3/page.py {PDF} <pdf page> --zoom 6 --clip x0,y0,x1,y1 --out /tmp/{p['id']}-<page>-<half>.png`
   (paths under /tmp/{p['id']}-… only). The number printed at the head of the page must be the page you want.
2. Two readers, independently (two subagents on the strongest model, given conventions.md and the crops, neither seeing
   the other's work) write drafts/{p['id']}/reader-A.txt and reader-B.txt: one printed line per line, as `page.line text`
   (`78.3 قال دبشليم …`; line 1 is the first line of text or heading under the page number), letters and marks exactly as
   printed, words not repaired, no kashida, no catchword (the lone word under the last line), ` * ` for the printed ornament.
3. Compare by script, word by word. Settle every disagreement on a fresh crop at --zoom 9 and log it in
   drafts/{p['id']}/establish-log.md (page.line · A · B · settled · why). Check each page join against the catchword.
   What the image cannot decide goes down as UNSURE with the likelier reading; the drafter's note must say so.
4. Write source/established/{p['id']}.txt: the settled lines in the same `page.line text` form, only this part's words (a
   first or last line that is shared with a neighbouring part holds only this part's half).
5. Clear misprints, and the entries of the edition's own list of corrections (PDF page 286; table in conventions.md) that fall
   on these pages, go into emend.json; the established text keeps the print.
6. In parts.json set `name` (short English: what happens; not the chapter's name again) and `closing` (the last five or six
   words), and copy `closing` into the next part's `after` when it is the same chapter. Then `R3 pin {WORK} {p['id']}`.
"""


def check_established(p):
    if not os.path.exists(est_path(p)):
        return [f'source/established/{p["id"]}.txt does not exist']
    errs, a, b = [], *pages(p)
    prev = (0, 0)
    for n, raw in enumerate(slice_source(p).splitlines(), 1):
        m = LINE.match(raw)
        if not m:
            errs.append(f'line {n}: not in the form "page.line text": {raw[:40]!r}')
            continue
        ref = (int(m[1]), int(m[2]))
        if ref <= prev:
            errs.append(f'line {n}: {m[1]}.{m[2]} is out of order')
        if prev[0] and ref[0] == prev[0] and ref[1] != prev[1] + 1:
            errs.append(f'line {n}: line(s) missing before {m[1]}.{m[2]}')
        if prev[0] and ref[0] != prev[0] and (ref[0] != prev[0] + 1 or ref[1] != 1):
            errs.append(f'line {n}: page join {prev[0]}.{prev[1]} → {m[1]}.{m[2]} skips something')
        prev = ref
        if not a <= ref[0] <= b + 1:
            errs.append(f'line {n}: page {ref[0]} is outside {p["pages"]}')
        if ref[1] > 18:
            errs.append(f'line {n}: a page of this print has about 15 lines, not {ref[1]}')
        if not ALLOWED.match(m[3]):
            errs.append(f'line {n}: characters that are not in the conventions: {sorted({c for c in m[3] if not ALLOWED.match(c)})}')
    covered = {r.split('.')[0] for r, _ in lines(p)}
    for q in range(a, b + 1):
        if str(q) not in covered:
            errs.append(f'page {q} has no lines')
    d = R.drafts(WORK, p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name') or not p.get('closing'):
        errs.append('set "name" and "closing" for this part in parts.json before pinning')
    elif not errs:
        tail = ' '.join(C.words(slice_source(p)))
        if not tail.endswith(' '.join(C.words(p['closing']))):
            errs.append('`closing` in parts.json is not the end of the established text')
    if not errs:
        printed_words(p)                                  # dies if emend.json does not fit the text
    return errs


def packet(p):
    out = [f'# Packet — {p["id"]}: {p.get("name", "")}', '',
           f'Chapter: {p["group"]} ({p["chapterAr"]}), part {p["chapterPart"]} of {p["chapterParts"]}; de Sacy pp. {p["pages"]}.', '',
           'The established text (pinned), printed line by printed line. ` * ` is the printed ornament: a paragraph ends there; it '
           'does not go into `t`.', '']
    out += [f'{r} {t}' for r, t in lines(p)]
    if emends(p):
        out += ['', '## Corrections: `t` has the corrected word, the unit\'s note opens with the print\'s reading', '']
        out += [f'- {e["ref"]}: print {e["print"]} → read {e["read"] or "(dropped)"} — {e.get("why", "")}' for e in emends(p)]
    log = os.path.join(R.drafts(WORK, p['id']), 'establish-log.md')
    if os.path.exists(log):
        out += ['', '## Establishment log (UNSURE readings must be mentioned in the notes)', '', open(log, encoding='utf-8').read()]
    return '\n'.join(out) + '\n'


def printed_marks_lost(printed, mine):
    """Marks the page prints on a word that our vocalised word does not carry."""
    lost = []
    for a, w in zip(printed, mine):
        miss = [c for c in a if C.STRIP.match(c) and c != '\u0653' and c not in w]   # \u0653: conventions.md, "Hamza"
        if miss:
            lost.append((a, w))
    return lost


def align(p, sents):
    mine = [w for s in sents for w in C.words(s['t'])]
    return mine, *C.align(mine, [C.bare(w) for w in printed_words(p)])


def repair(p, units, gloss):
    """Apply the mechanical repairs in place; returns the words that cannot be repaired."""
    mine, fixed, problems, fixes = align(p, units['sentences'])
    if fixed != mine and not problems:
        C.apply_to_sentences(units['sentences'], fixed)
    if not problems:
        remap = {o: n for o, n in zip(mine, fixed) if o != n and n and ' ' not in n}
        for g in (gloss, gloss.get('__broaden__', {})):
            for k in [k for k in g if k in remap]:
                g[remap[k]] = g.pop(k)
    return problems, fixes


def bare_index(g):
    return {C.bare(k) for k in g}


def assemble(p, units, gloss):
    cfg = R.work_cfg(WORK)
    problems, _ = repair(p, units, gloss)
    if problems:
        R.die('the units do not match the page:', '; '.join(problems[:6]))
    G = R.jload(GLOSS) if os.path.exists(GLOSS) else {}
    broaden = gloss.pop('__broaden__', {})
    for k, v in gloss.items():
        if v and k not in G:
            G[k] = v
    G.update(broaden)
    sents = []
    for k, u in enumerate(units['sentences']):
        s = {f: u[f] for f in ('t', 'tr', 'l', 'i', 'n', 'v') if u.get(f)}
        if u.get('p') or k == 0:
            s['p'] = True
        sents.append(s)
    n = f' ({p["chapterPart"]} of {p["chapterParts"]})' if p['chapterParts'] > 1 else ''
    label = p['group'] if p['name'] == p['group'] else f'{p["group"]}{n}: {p["name"]}'
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'title': units['title'], 'titleEn': label, 'part': label, 'seq': p['seq'],
                  'group': p['group'], 'audio': 'audio/' + p['id'], 'glossaryFile': 'kalila-glossary.json',
                  'source': cfg['sourceStatement'].replace('{pages}', p['pages']), 'about': units.get('about', ''),
                  'sentences': sents})
    return story, {GLOSS: G}


def validate(p, story):
    errs, warns = [], []
    mine, fixed, problems, _ = align(p, story['sentences'])
    printed = printed_words(p)
    if problems:
        errs += [f'does not match the page: {x}' for x in problems[:10]]
    elif fixed != mine:
        errs.append('hamza or word joins do not strip back to the print: run `python3 hooks.py fix` and build again')
    else:
        errs += [f'the page prints {a}, the text has {w}: a printed mark was dropped' for a, w in printed_marks_lost(printed, mine)[:20]]
    if not story.get('about'):
        errs.append('no `about`')
    try:
        g = R.jload(GLOSS)
    except FileNotFoundError:
        g = {}
    idx = bare_index(g)
    miss = sorted({w for w in mine if w not in g and C.bare(w) not in idx})
    if miss:
        errs.append(f'{len(miss)} forms have no glossary entry: {miss[:20]}')
    loose = sorted({w for w in mine if w not in g and C.bare(w) in idx})
    if loose:
        errs.append(f'{len(loose)} forms are covered only by a differently vowelled entry; give each its own: {loose[:20]}')
    for k, s in enumerate(story['sentences']):
        if not s.get('tr'):
            errs.append(f'unit {k}: no romanisation')
        if re.search('[*\u0640]', s['t']):
            errs.append(f'unit {k}: an ornament or kashida in t')
        for w in C.words(s['t']):
            if len(C.bare(w)) > 2 and not re.search('[' + MARKS + ']', w):
                errs.append(f'unit {k}: {w} has no vowels')
        if re.search(r'\b(wa|bi|li|fa|ka)-l-|\bal-?[a-z]*\'l-', s.get('tr', '')):
            warns.append(f'unit {k}: the article is always written al- and never elided')
        if len(s['t'].split()) > 40:
            warns.append(f'unit {k}: {len(s["t"].split())} words; cut at the strongest pause')
    return errs, warns


def main(cmd, pid):
    p = R.part(WORK, pid)
    d = R.drafts(WORK, pid)
    up, gp = os.path.join(d, 'units.json'), os.path.join(d, 'gloss.json')
    units, gloss = R.jload(up), (R.jload(gp) if os.path.exists(gp) else {})
    if cmd == 'fix':
        problems, fixes = repair(p, units, gloss)
        for x in problems:
            print('  FAIL', x)
        if not problems:
            R.jdump(units, up)
            if gloss:
                R.jdump(gloss, gp)
            for a, w in printed_marks_lost(printed_words(p), [w for s in units['sentences'] for w in C.words(s['t'])]):
                print(f'  MARK the page prints {a}, the draft has {w}')
        print('RESULT', 'FAIL' if problems else 'PASS', fixes)
        sys.exit(1 if problems else 0)
    if cmd == 'need':
        have = R.jload(GLOSS) if os.path.exists(GLOSS) else {}
        old = R.jload(NIGHTS) if os.path.exists(NIGHTS) else {}
        out = {}
        for s in units['sentences']:
            for w in C.words(s['t']):
                if w not in have and w not in gloss and w not in out:
                    out[w] = {'suggestion': old.get(w, ''), 'where': s['t']}
        R.jdump(out, os.path.join(d, 'need.json'))
        print(f'{len(out)} forms need an entry, {sum(1 for v in out.values() if v["suggestion"])} with a suggestion → drafts/{pid}/need.json')
        return
    R.die('unknown command', cmd)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
