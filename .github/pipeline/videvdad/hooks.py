"""The Videvdad — work hooks for .github/pipeline/run3/r3.py (set up 2026-12-30; chapter 17 is the earlier pilot, build.py).

Text model, right to left. Geldner's Avestan (1896) is read from the page images by two readers into a one-to-one
transliteration; avscript.py turns that into the script. The run never writes Avestan letters itself.

source/established/<id>.txt, one printed line per line:
    § 5                     a section number as printed in the margin (also "§ 5–8")
    40.1.7<TAB>text         page.column.line; words separated by one space; '=' at the end of a line = the word goes on in the
                            next line; '⁘' = any printed stop bigger than the dot after each word; a dot printed INSIDE a
                            compound is kept without spaces (aipi.kərətəm); {…} = words the print leaves out behind its
                            omission sign, written out in full (conventions.md, "Shortened passages")
"""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'run3')]
import r3lib as R
from avscript import script

GLOSS = os.path.join(R.ROOT, 'videvdad-glossary.json')
STOP, STOP_AV = '⁘', '\U00010B3F'
SEC = re.compile(r'^§ (\d+)(?:–(\d+))?$')
LINE = re.compile(r'^(\d+)\.([12])\.(\d+)\t(.+)$')
nfc = lambda s: unicodedata.normalize('NFC', s)


def _pages(p):
    a, b = (int(x) for x in p['pages'].split('–'))
    return list(range(a, b + 1))


def _img(n):
    for ext in ('png', 'jpg'):
        if os.path.exists(os.path.join(HERE, 'source', 'pages', f'g{n:03d}.{ext}')):
            return f'source/pages/g{n:03d}.{ext}'
    return None


def ready(p):
    return all(_img(n) for n in _pages(p))


def est_path(p):
    return os.path.join(HERE, 'source', 'established', p['id'] + '.txt')


def sections(p):
    """[(label, [tokens])], braces removed, broken words joined."""
    out = []
    for raw in open(est_path(p), encoding='utf-8'):
        l = nfc(raw.rstrip('\n'))
        if not l.strip() or l.startswith('#'):
            continue
        m = SEC.match(l)
        if m:
            out.append([m[1] + (f'–{m[2]}' if m[2] else ''), ''])
            continue
        m = LINE.match(l)
        if m and out:
            out[-1][1] += m[4].strip()[:-1] if m[4].strip().endswith('=') else m[4].strip() + ' '
    return [(n, t.replace('{', ' ').replace('}', ' ').split()) for n, t in out]


def slice_source(p):
    if not os.path.exists(est_path(p)):
        return None
    return '\n'.join(f'§ {n} ' + ' '.join(t) for n, t in sections(p))


def words(toks):
    """The words the reader can tap: a compound with a printed dot inside gives two."""
    return [w for t in toks if t != STOP for w in t.split('.') if w]


def to_script(toks):
    """Each word with its stop after it, as printed; the big stop stays on the line of its word."""
    return ' '.join(STOP_AV if t == STOP else script(t) + '.' for t in toks).replace(' ' + STOP_AV, '\u00a0' + STOP_AV)


def establish_packet(p):
    imgs = '\n'.join(f'  p. {n}: {_img(n)}' for n in _pages(p))
    d = f'drafts/{p["id"]}'
    return f"""# Establish — {p['id']}: {p['cite']}, Geldner pp. {p['pages']}

Read conventions.md first. The page image is the authority for every letter.

Starts: {p['starts']}. Ends: {p['ends']}.
Page images:
{imgs}

Each page: running head, two columns of Avestan (the LEFT column comes first; the script runs right to left inside a column),
section numbers in the outer margins, then the variant readings in small type with Latin letters. Read ONLY the large text.

1. Crop each column at full resolution in strips of five or six lines (Pillow; paths under /tmp/{p['id']}-… only). Write each
   printed line down as conventions.md, "Letters", says.
2. Reader A (strongest model) and reader B (strongest model, a separate subagent), neither seeing the other: {d}/reader-A.txt and
   reader-B.txt, in the format of the established file (hooks.py, top). B reads the lines from the last to the first,
   so that the sense cannot carry the eye. Readers write what is printed and expand nothing: the omission sign is written ….
3. `python3 hooks.py compare {p['id']}` lists every difference. Settle each on a fresh enlarged crop and log it in
   {d}/establish-log.md: place · A · B · settled · why; UNSURE where the print does not decide it.
4. Fill the shortened passages (conventions.md, "Shortened passages") in {{…}} and log each with the place the words were taken from.
5. Write source/established/{p['id']}.txt. Then `python3 hooks.py render {p['id']}` draws the established text in Avestan type,
   line by line; compare every line with the page once more and log what that changed.
6. Set "name" (a short English name for what this part is about) in parts.json; `python3 ../run3/r3.py pin videvdad {p['id']}`.
"""


def check_established(p):
    if not os.path.exists(est_path(p)):
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs, seen = [], []
    for k, raw in enumerate(open(est_path(p), encoding='utf-8'), 1):
        l = nfc(raw.rstrip('\n'))
        if not l.strip() or l.startswith('#') or SEC.match(l):
            continue
        m = LINE.match(l)
        if not m:
            errs.append(f'line {k} is neither "§ n" nor "page.column.line<TAB>text": {l[:50]!r}')
            continue
        seen.append(tuple(int(x) for x in m.groups()[:3]))
        if m[4].count('{') != m[4].count('}'):
            errs.append(f'line {k}: {{ }} not closed on the same line')
    if seen != sorted(set(seen)):
        errs.append('page.column.line references are not in order')
    if {s[0] for s in seen} - set(_pages(p)):
        errs.append('a page outside the part')
    if errs:
        return errs
    secs = sections(p)
    nums = []
    for n, toks in secs:
        a, _, b = n.partition('–')
        nums += range(int(a), int(b or a) + 1)
        if not words(toks):
            errs.append(f'§ {n} has no text')
        for t in toks:
            if t == STOP:
                continue
            try:
                if not t.strip('.') or t != t.strip('.'):
                    raise ValueError('a dot at the edge of a word (only dots inside a compound are written)')
                bad = [c for c in script(t) if not ('\U00010B00' <= c <= '\U00010B35' or c == '.')]
                if bad:
                    raise ValueError(f'not Avestan letters: {bad}')
            except ValueError as e:
                errs.append(f'§ {n}: {t!r}: {e}')
    a, b = p['sections'].split('–')
    if not nums or nums[0] != int(a) or nums != list(range(nums[0], nums[-1] + 1)) or (b != 'end' and nums[-1] != int(b)):
        errs.append(f'sections {nums[:1]}…{nums[-1:]} do not run without a gap over {p["sections"]}')
    d = R.drafts('videvdad', p['id'])
    for f in ('reader-A.txt', 'reader-B.txt', 'establish-log.md'):
        if not os.path.exists(os.path.join(d, f)):
            errs.append(f'drafts/{p["id"]}/{f} is missing (two independent readings and the log are required)')
    if not p.get('name'):
        errs.append('set "name" for this part in parts.json before pinning')
    return errs


def _gloss():
    try:
        return R.jload(GLOSS)
    except FileNotFoundError:
        return {}


def forms(p):
    g, novel, known = _gloss(), {}, {}
    for _, toks in sections(p):
        for w in words(toks):
            (known if script(w) in g else novel)[w] = g.get(script(w), '')
    return novel, known


def packet(p):
    out = [f'# Packet — {p["id"]}: {p.get("name", "")} ({p["cite"]}; Geldner pp. {p["pages"]})', '',
           'The established Avestan (pinned) in transliteration, one block per section. A unit\'s `tr` is cut from it by script, '
           f'keeps the stops ({STOP}) and never runs over a section.', '']
    for n, toks in sections(p):
        out += [f'§ {n}', ' '.join(toks), '']
    log = os.path.join(R.drafts('videvdad', p['id']), 'establish-log.md')
    if os.path.exists(log):
        out += ['## Establishment log (UNSURE readings and filled passages must be mentioned in the notes)', '',
                open(log, encoding='utf-8').read()]
    return '\n'.join(out) + '\n'


def assemble(p, units, gloss):
    cfg = R.work_cfg('videvdad')
    G = _gloss()
    gloss = dict(gloss)
    broaden = gloss.pop('__broaden__', {})
    for new, over in ((gloss, False), (broaden, True)):
        for k, v in new.items():
            k = nfc(k)
            if v and (over or script(k) not in G):
                G[script(k)] = v if v.startswith(k + ' — ') else f'{k} · {v}'
    starts, pos = {}, 0
    for n, toks in sections(p):
        starts[pos] = n
        pos += len(toks)
    sents, pos = [], 0
    for u in units['sentences']:
        toks = nfc(u['tr']).split()
        s = {}
        if pos in starts:
            s['ln'] = int(starts[pos]) if starts[pos].isdigit() else starts[pos]
        s.update(t=to_script(toks), tr=' '.join(t for t in toks if t != STOP), l=u['l'])
        for f in ('i', 'n'):
            if u.get(f):
                s[f] = u[f]
        if pos in starts:
            s['p'] = True
        sents.append(s)
        pos += len(toks)
    story = dict(cfg['header'])
    name = f'Chapter {p["chapter"]} · {p["name"]}'
    story.update({'id': p['id'], 'title': cfg['header']['work'], 'titleEn': f'The Videvdad — {name}', 'part': name,
                  'glossaryFile': 'videvdad-glossary.json', 'about': units.get('about', ''),
                  'source': cfg['sourceStatement'].replace('{cite}', f'chapter {p["chapter"]}, sections {p["sections"]}').replace('{pages}', p['pages']),
                  'sentences': sents})
    return story, {GLOSS: G}


def validate(p, story):
    errs, warns = [], []
    ss, k = story['sentences'], 0
    for n, toks in sections(p):
        want, got, first = to_script(toks), '', True
        while k < len(ss) and len(got) < len(want):
            s = ss[k]
            if bool(s.get('p')) != first or (first and str(s.get('ln')) != n):
                errs.append(f'§ {n}: paragraph or section mark is wrong at unit {k}')
            got += ('' if first else ('' if s['t'].startswith('\u00a0') else ' ')) + s['t']
            first = False
            k += 1
        if got != want:
            errs.append(f'§ {n}: the units do not give the established text (a unit may not start with {STOP} or cross a section)')
            break
    if not errs and k != len(ss):
        errs.append('units left over after the last section')
    miss = R.glossary_coverage(story, _gloss())
    if miss:
        errs.append(f'{len(miss)} forms have no glossary entry: {miss[:20]}')
    if not story.get('about'):
        errs.append('no `about`')
    for k, s in enumerate(ss):
        if len(s['tr'].split()) > 30:
            warns.append(f'unit {k}: {len(s["tr"].split())} words — cut it at a stop')
        if re.search('[\U00010B00-\U00010B3F]', ' '.join(s.get(f, '') for f in ('l', 'i', 'n'))):
            errs.append(f'unit {k}: Avestan letters in the English; use the transliteration')
    return errs, warns


def _reading(pid, who):
    out, sec = {}, ''
    for l in open(os.path.join(R.drafts('videvdad', pid), f'reader-{who}.txt'), encoding='utf-8'):
        l = nfc(l.rstrip('\n'))
        m = LINE.match(l)
        if SEC.match(l):
            sec = l
        elif m:
            out[tuple(int(x) for x in m.groups()[:3])] = (sec + ' ' if sec else '') + ' '.join(m[4].split())
            sec = ''
    return out


def _render(p):
    from PIL import Image, ImageDraw, ImageFont            # pip install pillow fonttools brotli
    from fontTools.ttLib import TTFont
    f = f'/tmp/{p["id"]}-avestan.ttf'
    t = TTFont(os.path.join(R.ROOT, 'fonts', 'NotoSansAvestan-Regular.woff2'))
    t.flavor = None
    t.save(f)
    font, small, rows = ImageFont.truetype(f, 40, layout_engine=ImageFont.Layout.BASIC), ImageFont.load_default(), []
    for l in open(est_path(p), encoding='utf-8'):
        m = LINE.match(nfc(l.rstrip('\n')))
        if m:
            toks = m[4].replace('{', ' ').replace('}', ' ').replace('=', '').split()
            rows.append((f'{m[1]}.{m[2]}.{m[3]}', to_script(toks)[::-1]))      # drawn left to right, so reversed
    for n in range(0, len(rows), 20):
        im = Image.new('L', (1500, 20 * 66), 255)
        d = ImageDraw.Draw(im)
        for k, (ref, s) in enumerate(rows[n:n + 20]):
            d.text((8, k * 66 + 20), ref, font=small, fill=0)
            d.text((1480 - d.textlength(s, font=font), k * 66 + 6), s, font=font, fill=0)
        out = f'/tmp/{p["id"]}-render-{n // 20 + 1}.png'
        im.save(out)
        print(out)


if __name__ == '__main__':
    cmd, pid = sys.argv[1:3]
    if cmd == 'compare':
        a, b = _reading(pid, 'A'), _reading(pid, 'B')
        diff = [(r, a.get(r, '(no line)'), b.get(r, '(no line)')) for r in sorted(set(a) | set(b)) if a.get(r) != b.get(r)]
        for r, x, y in diff:
            print('.'.join(map(str, r)), '\n  A', x, '\n  B', y)
        print(f'{len(diff)} of {len(set(a) | set(b))} lines differ')
    elif cmd == 'render':
        _render(R.part('videvdad', pid))
