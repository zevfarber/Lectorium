"""Shared hooks for the Old Norse works of the text pipeline (set up 2026-12-23): Njáls saga, the Poetic Edda, the
Prose Edda, Egils saga, Grettis saga, Laxdæla saga, Völsunga saga; since 2026-12-30 also the two Vínland sagas (Greenlanders, Erik the Red),
Gunnlaugs saga, Hrafnkels saga, Gísla saga and Heimskringla. Each work's hooks.py is two lines:

    import norse
    norse.setup(globals(), '<work folder>')

Text model. Every part is ESTABLISHED from the page images by two independent readers before it is drafted
(todo → established → published). Rules: run3/norse-conventions.md and the work's own conventions.md.

source/established/<id>.txt:
    # 12              a chapter (sagas, Prose Edda) or stanza (poems, Háttatal) begins; the number the reader shows
    prose paragraph   as running text; a blank line ends it
    | verse line      a line of verse; consecutive "| " lines are one block
"""
import difflib, glob, os, re, sys, unicodedata
import r3lib as R

ALLOWED = set("abcdefghijklmnopqrstuvwxyzþðæœøǫöáéíóúýǽǿęëïäü"
              "ABCDEFGHIJKLMNOPQRSTUVWXYZÞÐÆŒØǪÖÁÉÍÓÚÝǼǾĘ"
              " .,;:?!—–-“”‘’()…\n")
COMBINING = {'\u0301'}                       # ǫ́ has no precomposed letter
ROMAN = re.compile(r'\b(?=[IVXLC]{2,}\b|[VX]\b)[IVXLC]+\b')
# Works whose print sets numerals in small letters ("smallNumerals" in work.json: Heimskringla, Eiríks saga rauða) get them in capitals,
# single letters included; small ones left in the established text are refused.
ROMAN_ANY = re.compile(r'\b(?=[IVXLCDM]+\b)M*(?:CM|CD|D?C{0,4})(?:XC|XL|L?X{0,4})(?:IX|IV|V?I{0,4})\b')
SMALL = re.compile(r'(?<![\w-])(?:(?=[ivxlc]*x|ii|iv|vi)c{0,4}(?:xc|xl|l?x{0,4})(?:ix|iv|v?i{0,4}))(?![\w-])|(?<![\w-])[ivlcdm]\.(?= [a-zþæœøǫ])')


def blocks_of(raw):
    """[{'n': number or None, 'v': bool, 't': text}] in order; n sits on the first block after a '# n' line."""
    out, n = [], None
    for chunk in re.split(r'\n\s*\n', raw.strip()):
        prose, verse = [], []

        def flush():
            nonlocal n
            if prose:
                out.append({'n': n, 'v': False, 't': re.sub(r'\s+', ' ', ' '.join(prose)).strip()})
            elif verse:
                out.append({'n': n, 'v': True, 't': '\n'.join(verse)})
            else:
                return
            n = None
            prose.clear()
            verse.clear()

        for line in chunk.split('\n'):
            line = line.strip()
            if not line:
                continue
            m = re.fullmatch(r'#\s*(\d+)', line)
            if m:
                flush()
                n = int(m.group(1))
            elif line.startswith('|'):
                if prose:
                    flush()
                verse.append(re.sub(r'\s+', ' ', line[1:]).strip())
            else:
                if verse:
                    flush()
                prose.append(line)
        flush()
    return out


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


def dense(s):
    return re.sub(r'\s', '', s)


def letters(s):
    s = s.lower().replace('ǫ', 'o').replace('ö', 'o').replace('ø', 'o').replace('œ', 'æ').replace('ð', 'þ')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return re.sub(r'[^a-zþæ]', '', s)


def setup(ns, work):
    here = os.path.join(R.PIPE, work)
    cfg = R.work_cfg(work)
    est_dir = os.path.join(here, 'source', 'established')
    gloss_name = f'{work}-glossary.json'
    GLOSS = os.path.join(R.ROOT, gloss_name)
    pdf = cfg['pdf']
    roman = ROMAN_ANY if cfg.get('smallNumerals') else ROMAN
    offset = cfg['pdfOffset']                       # PDF page = printed page + offset

    def est_path(p):
        return os.path.join(est_dir, p['id'] + '.txt')

    def read(p):
        return open(est_path(p), encoding='utf-8').read()

    def blocks(p):
        return blocks_of(read(p))

    def slice_source(p):
        if not os.path.exists(est_path(p)):
            return None
        return '\n\n'.join((f'# {b["n"]}\n' if b['n'] is not None else '') + b['t'] for b in blocks(p))

    def pages(p):
        a, b = (int(x) for x in p['pages'].split('–'))
        return a + offset, b + offset

    def ocr(p):
        """The machine-read text of the part's pages, notes included."""
        a, b = pages(p)
        raw = open(os.path.join(here, 'source', 'raw', 'ocr.txt'), encoding='utf-8').read()
        got = dict(re.findall(r'^=== PDF (\d+)\n(.*?)(?=^=== PDF |\Z)', raw, re.S | re.M))
        return ''.join(f'=== PDF {n} (p. {n - offset})\n{got.get(str(n), "")}' for n in range(a, b + 1))

    def establish_packet(p):
        a, b = pages(p)
        open(os.path.join(R.drafts(work, p['id']), 'ocr.txt'), 'w', encoding='utf-8').write(ocr(p))
        return f"""# Establish — {cfg['workEn']}, {p['id']}: {p['cite']}

Pages: printed {p['pages']} = PDF pages {a}–{b} of {pdf} (PDF page = printed page + {offset}; the last page may be
only a safety margin). About {p['words']} words are expected (an estimate from the machine-read text).
**Starts** {p['starts']}.
**Ends** {p['ends']}.
{('The previous part ended: «' + p['after'] + '». Begin with the very next words.') if p.get('after') else ''}

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py {pdf} <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py {pdf} <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/{p['id']}-<page>-<n>.png`
   (always /tmp/{p['id']}-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/{p['id']}/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "{p['pages'].split('–')[0]}.3 ").
3. Compare A, B and drafts/{p['id']}/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/{p['id']}/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/{p['id']}.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin {work} {p['id']}`.
"""

    def check_established(p):
        errs = []
        if not os.path.exists(est_path(p)):
            return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
        raw = read(p)
        if unicodedata.normalize('NFC', raw) != raw:
            errs.append('the established text is not NFC')
        body = re.sub(r'^#\s*\d+\s*$', '', raw, flags=re.M)
        body = re.sub(r'^\|', '', body, flags=re.M)
        bad = sorted({c for c in body if c not in ALLOWED and c not in COMBINING})
        if bad:
            errs.append(f'characters the conventions do not allow: {" ".join(repr(c) for c in bad)}')
        if body.count('“') != body.count('”'):
            errs.append('unbalanced quotation marks')
        for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
            if not os.path.exists(os.path.join(R.drafts(work, p['id']), f)):
                errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
        if not p.get('name') or not p.get('closing'):
            errs.append('set "name" and "closing" for this part in parts.json before pinning')
        bl = blocks(p)
        nums = [b['n'] for b in bl if b['n'] is not None]
        if nums != sorted(set(nums)) and cfg.get('ascending', True):
            errs.append(f'the "# n" numbers do not rise: {nums}')
        for c in p.get('chapters', []):
            if c not in nums:
                errs.append(f'chapter {c} should begin in this part, but there is no "# {c}" line')
        if cfg.get('smallNumerals'):
            low = sorted({m.group(0) for m in SMALL.finditer(body)})
            if low:
                errs.append(f'numerals in small letters: write them in capitals without points (conventions.md, "Numbers"): {low[:12]}')
        if work == 'poetic-edda':
            old = re.findall(r'\w*[Uu][aeiouyáéíóúýæœøǫ]\w*|\w*[aeiouyáéíóúýæœøǫrlng]þ[rs]?\b|\w*ǽ\w*', body)
            if old:
                errs.append(f'the print\'s u for v, final þ for ð or ǽ left in (conventions.md): {sorted(set(old))[:12]}')
        got = letters(' '.join(b['t'] for b in bl))
        want = letters(re.sub(r'^===.*$', '', ocr(p), flags=re.M))
        # how much of the established text is found, in order, in the machine-read pages (their notes are extra)
        m = sum(x.size for x in difflib.SequenceMatcher(None, got, want, autojunk=False).get_matching_blocks() if x.size > 2)
        share = m / max(1, len(got))
        if share < cfg.get('ocrShare', 0.75):
            errs.append(f'only {share:.0%} of the text is found in the OCR of pages {p["pages"]}: is it the right part, read from the page?')
        n = sum(len(R.tokens(b['t'])) for b in bl)
        if not 0.55 * p['words'] <= n <= 1.8 * p['words']:
            errs.append(f'{n} words, about {p["words"]} expected: is the whole part, and only the part, there? '
                        f'(If the page shows it is right, correct "words" in parts.json and say so in the log.)')
        return errs

    def packet(p):
        out = [f'# Packet — {cfg["workEn"]}, {p["id"]}: {p.get("name", "")} ({p["cite"]})', '',
               'The established text (pinned). A unit\'s `t` is cut from it by script: in prose a sentence; in verse the block, or a',
               'part of it cut at the end of a line. A unit never runs over a blank line. "§" numbers are set by the build.', '',
               f'Meaning aid (public domain, never for wording): the editor\'s notes under the text, PDF pages {pages(p)[0]}–{pages(p)[1]} of {pdf}.', '']
        for k, b in enumerate(blocks(p)):
            out += [f'¶{k + 1}' + (f' §{b["n"]}' if b['n'] is not None else '') + (' verse' if b['v'] else ''), b['t'], '']
        rom = sorted({w for b in blocks(p) for w in roman.findall(b['t'])})
        if rom:
            out += ['## Roman numerals in this part', ', '.join(rom) + ' — each unit that has one needs `say` (norse-conventions.md, "Numbers").', '']
        log = os.path.join(R.drafts(work, p['id']), 'establish-log.md')
        if os.path.exists(log):
            out += ['## Establishment log (UNSURE readings and supplied words must be mentioned in the notes)', '', open(log, encoding='utf-8').read()]
        return '\n'.join(out) + '\n'

    def glossary():
        return R.jload(GLOSS) if os.path.exists(GLOSS) else {}

    def forms(p):
        """novel forms carry, as a starting point to check, the entry another Old Norse work has for the same form."""
        g, seed = glossary(), {}
        others = [w for w in ('havamal', 'njals-saga', 'poetic-edda', 'prose-edda', 'egils-saga', 'grettis-saga', 'laxdaela-saga',
                              'volsunga-saga', 'graenlendinga-saga', 'eiriks-saga-rauda', 'gunnlaugs-saga', 'hrafnkels-saga', 'gisla-saga',
                              'heimskringla') if w != work]
        for w in others:
            f = os.path.join(R.ROOT, w + '-glossary.json')
            if os.path.exists(f):
                d = R.jload(f)
                d = d['glossary'] if isinstance(d.get('glossary'), dict) else d
                for k, v in d.items():
                    seed.setdefault(k, f'{v} [from {w}: check]')
        novel, known = {}, {}
        for b in blocks(p):
            for w in R.tokens(b['t']):
                if w in g:
                    known[w] = g[w]
                else:
                    novel[w] = seed.get(w, '')
        return novel, known

    def assemble(p, units, gloss):
        G = glossary()
        broaden = gloss.pop('__broaden__', {}) if isinstance(gloss, dict) else {}
        for k, v in gloss.items():
            if v and k not in G:
                G[k] = v
        G.update(broaden)
        starts, acc = {}, 0
        for b in blocks(p):
            starts[acc] = b
            acc += len(dense(b['t']))
        sents, pos, cur = [], 0, None
        for u in units['sentences']:
            s = {'t': u['t']}
            if pos in starts:
                cur = starts[pos]
                s['p'] = True
                if cur['n'] is not None:
                    s['ln'] = cur['n']
            if cur and cur['v']:
                s['v'] = True
            for f in ('say', 'l', 'i', 'n'):
                if u.get(f):
                    s[f] = u[f]
            sents.append(s)
            pos += len(dense(u['t']))
        group = p.get('group')
        title = p.get('title') or cfg['header']['work']
        story = dict(cfg['header'])
        story.update({'id': p['id'], 'sourceId': p['id'], 'title': title,
                      'titleEn': f'{p.get("titleEn") or cfg["shortEn"]} — {p.get("name", "")}', 'part': p.get('name', ''), 'seq': p['seq'],
                      'numbering': p.get('numbering') or cfg['numbering'], 'glossaryFile': gloss_name,
                      'source': cfg['sourceStatement'].replace('{cite}', p['cite']), 'sentences': sents})
        if group:
            story['group'] = group
        if units.get('about'):
            story['about'] = units['about']
        writes = {GLOSS: G}
        W = R.jload(os.path.join(R.ROOT, 'works.json'))          # the plain background intro (README, "Background intro")
        if cfg['workEn'] not in W['works']:
            W['works'][cfg['workEn']] = {'intro': cfg['intro']}
            writes[os.path.join(R.ROOT, 'works.json')] = W
        return story, writes

    def validate(p, story):
        errs, warns = [], []
        bl = blocks(p)
        want, got = flat(' '.join(b['t'] for b in bl)), flat(' '.join(s['t'] for s in story['sentences']))
        if want != got:
            i = next((k for k in range(min(len(want), len(got))) if want[k] != got[k]), min(len(want), len(got)))
            errs.append(f'units do not tile the established text at character {i}: units {got[i:i+40]!r} vs text {want[i:i+40]!r}')
        n = sum(1 for s in story['sentences'] if s.get('p'))
        if n != len(bl):
            errs.append(f'{n} units start a block, the text has {len(bl)} (a unit may not straddle two)')
        verse = [x for b in bl if b['v'] for x in b['t'].split('\n')]
        seen = [x.strip() for s in story['sentences'] if s.get('v') for x in s['t'].split('\n')]
        if verse != seen:
            errs.append('the lines of verse units do not match the lines of the established verse (keep every line break; cut only at a line end)')
        g = glossary_for_validation()
        miss = R.glossary_coverage(story, g)
        if miss:
            errs.append(f'{len(miss)} forms have no glossary entry: {miss[:20]}')
        left = [k for k in R.tokens(got) if '[from ' in g.get(k, '')]
        if left:
            errs.append(f'glossary entries still carry the "[from …: check]" mark: {sorted(set(left))[:12]}')
        for k, s in enumerate(story['sentences']):
            if not s.get('i'):
                warns.append(f'unit {k}: no idiomatic English (give i on every unit)')
            if s.get('v') and s['l'].count('\n') != s['t'].count('\n'):
                errs.append(f'unit {k}: the literal layer of verse keeps the original\'s line count')
            if not s.get('v') and len(s['t'].split()) > 45:
                warns.append(f'unit {k}: {len(s["t"].split())} words — cut at the strongest pause if it runs past about forty')
            if roman.search(s['t']):
                say = s.get('say') or ''
                if not say or roman.search(say) or len(R.tokens(say)) != len(R.tokens(s['t'])):
                    errs.append(f'unit {k}: a Roman numeral needs `say`: the same words, word for word, with the Norse number word in its place')
            elif s.get('say'):
                errs.append(f'unit {k}: `say` is only for units with a Roman numeral')
        if p['seq'] == 1 and not re.search(r'uncertain|speculative', story.get('about') or ''):
            errs.append('part 1 needs the honesty note in `about` (conventions.md); the gate looks for "uncertain" or "speculative"')
        return errs, warns

    def glossary_for_validation():
        try:
            return R.jload(GLOSS)            # during build, r3.py serves the glossary as it will be written
        except FileNotFoundError:
            return {}

    for f in (slice_source, establish_packet, check_established, packet, forms, assemble, validate, blocks, pages):
        ns[f.__name__] = f
