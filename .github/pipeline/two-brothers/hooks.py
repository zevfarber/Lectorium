"""Tale of the Two Brothers (Papyrus d'Orbiney, BM EA 10183) — work hooks for .github/pipeline/run3/r3.py.

Egyptian words model, as in the Book of the Dead of Ani (ani/hooks.py, from which this is adapted): every word is an
object with its glyphs (Gardiner code, role here, transcription chunk), its reading, its morphs and a vocalised "say"
form. The text is established part by part from C. E. Moldenke's hieroglyphic transcription of the papyrus
(source/raw/moldenke1909.pdf, "Egyptian Classics I", Watchung N.J. [1909]; printed page = PDF page - 12), which
prints the hieroglyphs only, with the papyrus's page (I-XIX) and Moldenke's running line numbers (1-188). The check on
every word is Moldenke's own earlier edition (source/raw/moldenke1898.pdf, The Tale of the Two Brothers, New York
1898): its Glossary gives his transliteration of each word with the lines it occurs in, and its Part I reproduces the
hieratic papyrus for doubtful signs. Status todo -> established -> published.

Established file: source/established/<id>.json
  {"id": ..., "pages": [first, last],            Moldenke 1909 printed pages actually used
   "start": {"page":, "plate":, "line":, "note":}, "end": {"page":, "plate":, "line":, "lastWord":, "note":},
   "skipped": [],
   "words": [{"page": 18, "plate": "VII", "line": 59,      plate = the papyrus page (Roman), line = Moldenke's numeral
              "signs": ["D21", "Z1"],                         Gardiner codes in reading order
              "q": "0:1",                                     layout as Moldenke prints it (optional; see conventions)
              "budge": "...", "gloss": "...",                Moldenke's transliteration and English from his 1898 Glossary
                                                              for this word ("" where the Glossary has no entry)
              "rubric": true, "restored": true, "approx": ["Z1"], "unsure": "..."}]}   optional flags
(The field names "budge" / "gloss" are kept from the Ani hooks so that r3.py's shared code works unchanged; here they
hold Moldenke's 1898 transliteration and English.)
"""
import json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R

EST = os.path.join(HERE, 'source', 'established')
SIGNS = os.path.join(R.ROOT, 'signs-egyptian.json')
PDF = 'source/raw/moldenke1909.pdf'
PDF_OFFSET = 12           # PDF page = Moldenke 1909 printed page + 12 (text pp. 1-52)
CHECK = 'source/raw/moldenke1898.pdf'
WORK = 'two-brothers'
ROLES = ('phon', 'comp', 'det', 'log', 'suff', 'num')
SUPPLEMENT_RULE = ''


def code_name(code):
    """Gardiner code -> Unicode character name: G43 -> EGYPTIAN HIEROGLYPH G043, Aa1 -> ... AA001, N35A -> ... N035A."""
    m = re.fullmatch(r'(Aa|NL|NU|[A-IK-Z])(\d{1,3})([A-Za-z]?)', code)
    if not m:
        return None
    return 'EGYPTIAN HIEROGLYPH %s%03d%s' % (m.group(1).upper(), int(m.group(2)), m.group(3).upper())


def glyph(code):
    n = code_name(code)
    if not n:
        return None
    try:
        return unicodedata.lookup(n)
    except KeyError:
        return None


def signs():
    return R.jload(SIGNS)['signs']


def est_path(p):
    return os.path.join(EST, p['id'] + '.json')


def est(p):
    return R.jload(est_path(p)) if os.path.exists(est_path(p)) else None


def slice_source(p):
    e = est(p)
    if e is None:
        return None
    return json.dumps(e['words'], ensure_ascii=False, sort_keys=True)


def prev_end(p):
    q = p.get('after')
    if not q:
        return None
    f = os.path.join(EST, q + '.json')
    return R.jload(f).get('end') if os.path.exists(f) else None


def establish_packet(p):
    a, b = p['pages']
    pe = prev_end(p)
    if p.get('startAt'):
        start = p['startAt']
    elif pe:
        start = (f"right after the last word established by {p['after']}: its end is p. {pe.get('page')}, papyrus page {pe.get('plate')}, "
                 f"line {pe.get('line')}, last word “{pe.get('lastWord')}” ({pe.get('note', '')}).")
    else:
        start = (f"right after the end of {p.get('after')} — but that part has no established file yet. Stop: release the claim and "
                 f"write this to QUESTIONS.md (parts must be established in order).")
    return f"""# Establish — {p['id']}: {p['name']}

Moldenke 1909 (hieroglyphic transcription), printed pp. {a}–{b} (PDF pages {a + PDF_OFFSET}–{b + PDF_OFFSET} of {PDF}; PDF page = printed page + {PDF_OFFSET}).
Papyrus pages expected (first pass from the running heads; confirm on the page): {p.get('plates', '')}

Start: {start}
End: {p.get('endAt') or "at the last sentence-end on your last page (Moldenke's text has no punctuation: the sentence ends where the grammar does — a new iw, ꜥḥꜥ·n, wn·in, or a verse-point/red dot if he prints one). Never stop inside a sentence. Read on to the next page as far as that needs."}
The page ranges in parts.json are a first pass: the page itself decides. Record the pages you really used.

What is the text: everything Moldenke prints in hieroglyphic type under the running head PAPYRUS D'ORBINEY, with the papyrus
page numerals (I.–XIX., set at the left) and his line numbers (set inside the rows). His bracketed signs are his restorations
of damage: keep them, with "restored": true on the word. Hatching or dots for a lost stretch: record a word
{{"signs": [], "lost": true, "unsure": "what the print shows and how long"}} — the drafter renders it as a gap. Footnotes and
page headings are not text.

Procedure — the printed page is the authority for every sign:
1. Render each page with PyMuPDF at zoom 2 (`python3 ../run3/page.py` or fitz directly), cropped to the text block; then read
   one printed row at a time at zoom 3–4.
2. TWO independent readers (two subagents on the strongest model, neither sees the other's output) each write every word: the
   signs as Gardiner codes in reading order, the page, the papyrus page and the line number in force (a word before the first
   numeral on a page carries the line in force from the page before). Moldenke prints no word division: divide words as the
   grammar does (a suffix pronoun stays in its word; determinatives close a word).
3. Diff the two readings word by word (`python3 hooks.py diff A.json B.json`). For every difference a third reader looks at a
   tight crop of that word only and decides. Then fill "budge" and "gloss" for each word from Moldenke's 1898 Glossary
   ({CHECK}, the GLOSSARY from PDF page ~125: entries give his transliteration, English and the line numbers where the word
   occurs — find the entry that lists this word's line). The phonetic signs must spell his transliteration; a word whose signs
   cannot give it is re-read. Where the 1909 print is unclear, the 1898 hieratic plates (Part I) decide.
4. A sign with no Unicode character: take the nearest standard sign, list its code under "approx" for that word, and say what
   the type shows in "unsure". A sign you cannot identify at all: put "unsure" on the word with what you see; if more than
   3 words in the part are like that, block the smallest piece (rule 7 of ../README.md), not the part.
5. Layout: "q" records how the type groups the signs of the word, by glyph index: "-" between groups set side by side,
   ":" between signs stacked top to bottom inside a group, "*" between signs side by side inside a stacked group.
   Omit "q" for a single sign or a plain left-to-right string.
6. Rubrics: if Moldenke marks red ink (underlining, per his explanatory note), set "rubric": true on those words.
7. Write source/established/{p['id']}.json in the layout given at the top of hooks.py, with "start", "end" (page, plate = papyrus
   page, line, lastWord = Moldenke's transliteration of the last word, note = a few words of what it says) and "skipped".
8. `python3 ../run3/r3.py pin {WORK} {p['id']}` checks it and pins it. LOG.md: pages used, words, differences between the two
   readers and how many the third reader decided each way, signs marked approx/unsure, lost stretches.
"""


def check_established(p):
    e = est(p)
    if e is None:
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs = []
    a, b = p['pages']
    for k in ('pages', 'start', 'end', 'words'):
        if k not in e:
            errs.append(f'missing "{k}"')
    if errs:
        return errs
    if not isinstance(e.get('skipped', []), list):
        errs.append('"skipped" must be a list')
    for k in ('page', 'plate', 'line', 'lastWord'):
        if not e['end'].get(k):
            errs.append(f'end.{k} missing — the next part starts from it')
    if p.get('supplement') and not (e.get('witness') or '').strip():
        errs.append('a supplement needs "witness": what Budge says the Appendix is taken from')
    ws = e['words']
    if not ws:
        return errs + ['no words']
    lastpage = 0
    for i, w in enumerate(ws):
        tag = f'word {i} (p. {w.get("page")}, “{w.get("budge")}”)'
        if not isinstance(w.get('page'), int) or not (a - 1 <= w['page'] <= b + 1):
            errs.append(f'{tag}: page outside {a - 1}–{b + 1}')
        elif w['page'] < lastpage:
            errs.append(f'{tag}: pages go backwards')
        else:
            lastpage = w['page']
        if not w.get('plate') or not isinstance(w.get('line'), int):
            errs.append(f'{tag}: plate / line missing')
        if not w.get('signs') and not w.get('lost'):
            errs.append(f'{tag}: no signs')
        for c in w.get('signs', []):
            if glyph(c) is None:
                errs.append(f'{tag}: {c!r} is not a Gardiner code with a Unicode character')
        for c in w.get('approx', []):
            if c not in w.get('signs', []):
                errs.append(f'{tag}: approx lists {c!r}, which is not among its signs')
        if 'budge' not in w or 'gloss' not in w:
            errs.append(f'{tag}: Moldenke 1898 transliteration / English missing (use "" where his Glossary has none)')
        if w.get('q'):
            idx = [int(x) for x in re.findall(r'\d+', w['q'])]
            if sorted(idx) != list(range(len(w['signs']))) or not re.fullmatch(r'[\d:\-*]+', w['q']):
                errs.append(f'{tag}: q {w["q"]!r} does not cover its {len(w["signs"])} signs once each')
    pages = sorted({w['page'] for w in ws if isinstance(w.get('page'), int)})
    if pages and len(ws) < 10 * len(pages):
        errs.append(f'only {len(ws)} words for {len(pages)} pages — a page of Moldenke holds 25–40; rows were missed')
    return errs


def flat(e):
    return [c for w in e['words'] for c in w.get('signs', [])]


def packet(p):
    e = est(p)
    S = signs()
    G = R.merged_inline_glossary(WORK)
    out = [f'# Packet — {p["id"]}: {p["name"]}', '',
           f'Established from Moldenke 1909, pp. {e["pages"][0]}–{e["pages"][1]}. Start: {json.dumps(e["start"], ensure_ascii=False)}. '
           f'End: {json.dumps(e["end"], ensure_ascii=False)}.',
           'Left out: ' + ('; '.join(e.get('skipped', [])) or 'nothing') + '.', '',
           'One line per word of the established text, in order: index · page/plate/line · signs (code=character, * = not yet in '
           'the sign glossary: add it with signs.py before building) · layout · Moldenke\'s 1898 transliteration · his English '
           '(his 1898 understanding: a check on sense, never wording) · flags.',
           'Your units must use these signs in exactly this order (the build compares the whole sequence); you may join or split '
           'the established word groups where the grammar requires (say so in the note when you do).', '']
    line = None
    for i, w in enumerate(e['words']):
        if (w['plate'], w['line']) != line:
            line = (w['plate'], w['line'])
            out.append(f'\n## Papyrus page {w["plate"]}, line {w["line"]} (p. {w["page"]})')
        sg = ' '.join(f'{c}={glyph(c)}' + ('' if c in S else '*') for c in w['signs'])
        fl = [k for k in ('rubric', 'restored') if w.get(k)]
        if w.get('approx'):
            fl.append('approx ' + ','.join(w['approx']))
        if w.get('lost'):
            fl.append('LOST STRETCH (render as a gap, unit field "gap")')
        if w.get('unsure'):
            fl.append('UNSURE: ' + w['unsure'])
        out.append(f'- w{i} · {sg} · q {w.get("q", "—")} · {w["budge"]} · “{w.get("gloss", "")}”' + (' · ' + '; '.join(fl) if fl else ''))
    new = sorted({c for c in flat(e) if c not in S})
    out += ['', f'Signs not yet in signs-egyptian.json ({len(new)}): ' + (', '.join(new) or 'none'),
            f'Lemmas already glossed in the published parts: {len(G)} (this work\'s published parts; for the shared vocabulary reuse the '
            f'lemma spellings of the Book of the Dead of Ani where the word is the same — list in known-lemmas.json).']
    R.jdump(G, os.path.join(R.drafts(WORK, p['id']), 'known-lemmas.json'))
    return '\n'.join(out) + '\n'


def assemble(p, units, gloss):
    cfg = R.work_cfg(WORK)
    e = est(p)
    G = R.merged_inline_glossary(WORK)
    G.update({k: v for k, v in gloss.items() if v and k != '__broaden__'})
    G.update(gloss.get('__broaden__', {}))
    sents, problems = [], []
    for k, u in enumerate(units['sentences']):
        words = []
        for j, w in enumerate(u.get('words', [])):
            gl = []
            for g in w.get('glyphs', []):
                ch = glyph(g.get('sign', ''))
                if ch is None:
                    problems.append(f'unit {k} word {j}: {g.get("sign")!r} is not a Gardiner code with a Unicode character')
                    continue
                ng = {'s': ch, 'sign': g['sign'], 'role': g.get('role'), 'tr': g.get('tr', '')}
                for f in ('approx', 'restored'):
                    if g.get(f):
                        ng[f] = True
                gl.append(ng)
            nw = {'reading': w.get('reading', ''), 'glyphs': gl,
                  'morph': [{'lemma': m.get('lemma', ''), 'gloss': m.get('gloss') or first_gloss(G.get(m.get('lemma', ''), '')),
                             'g': m.get('g')} for m in w.get('morph', [])],
                  'say': w.get('say', '')}
            if w.get('q'):
                nw['q'] = w['q']
            if w.get('rubric'):
                nw['rubric'] = True
            for f in ('num', 'numNote'):
                if w.get(f) not in (None, ''):
                    nw[f] = w[f]
            words.append(nw)
        s = {'ln': u.get('ln'), 't': ' '.join(''.join(g['s'] for g in w['glyphs']) for w in words), 'words': words, 'l': u.get('l', '')}
        if u.get('p'):
            s = dict([('ln', s['ln']), ('p', True)] + [(a, b) for a, b in s.items() if a != 'ln'])
        for f in ('i', 'n', 'pl', 'gap'):
            if u.get(f):
                s[f] = u[f]
        sents.append(s)
    cite = f'pp. {e["pages"][0]}–{e["pages"][1]}' if e['pages'][0] != e['pages'][1] else f'p. {e["pages"][0]}'
    lines = [w['line'] for w in e['words'] if isinstance(w.get('line'), int)]
    plates = sorted({w['plate'] for w in e['words']}, key=roman)
    story = {'id': p['id'], 'title': cfg['title'], 'titleRead': cfg['titleRead'], 'titleEn': units.get('titleEn', ''),
             'part': units.get('part', '')}
    story.update(cfg['header'])
    if p.get('supplement'):
        src = cfg['supplementSourceStatement'].replace('{cite}', cite + ' (Appendix)').replace('{witness}', 'the text is ' + e.get('witness', '').rstrip('.'))
        if sents:
            sents[0] = dict([('mark', p['supplementMark'])] + list(sents[0].items()))
    else:
        src = cfg['sourceStatement'].replace('{cite}', cite).replace('{plates}', 'page' + ('s ' if len(plates) > 1 else ' ') + '–'.join([plates[0], plates[-1]] if len(plates) > 1 else plates) + (f', lines {min(lines)}–{max(lines)}' if lines else ''))
    story.update({'numbering': 'stanza', 'dir': 'ltr', 'provisional': True, 'draftNote': cfg['draftNote'],
                  'source': src,
                  'about': units.get('about', ''), 'sentences': sents})
    if p.get('supplement'):
        story['supplement'] = True
    used = [m['lemma'] for s in sents for w in s['words'] for m in w['morph']]
    story['glossary'] = {k: G[k] for k in dict.fromkeys(used) if k in G}
    story['_problems'] = problems
    return story, {}


def first_gloss(entry):
    return entry.split(' — ', 1)[1] if ' — ' in entry else entry


def roman(s):
    v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}
    t = 0
    for a, b in zip(s, s[1:] + ' '):
        t += -v.get(a, 0) if v.get(a, 0) < v.get(b, 0) else v.get(a, 0)
    return t


def validate(p, story):
    errs, warns = list(story.pop('_problems', [])), []
    S = signs()
    e = est(p)
    if e is None:
        return ['no established text'], []
    got = [g['sign'] for s in story['sentences'] for w in s.get('words', []) for g in w['glyphs']]
    want = flat(e)
    if got != want:
        i = next((k for k in range(min(len(got), len(want))) if got[k] != want[k]), min(len(got), len(want)))
        errs.append(f'the units\' signs differ from the established text at sign {i}: units {got[i:i + 6]} vs established {want[i:i + 6]} '
                    f'({len(got)} signs drafted, {len(want)} established) — every established sign must appear once, in order')
    for k, s in enumerate(story['sentences']):
        if not isinstance(s.get('ln'), int):
            errs.append(f'unit {k}: ln (the papyrus line the unit starts in) missing')
        for j, w in enumerate(s.get('words', [])):
            tag = f'unit {k} word {j} ({w.get("reading")})'
            if not w.get('reading') or not w.get('say'):
                errs.append(f'{tag}: reading / say missing')
            n = len(w['glyphs'])
            cover = sorted(x for m in w['morph'] for x in (m.get('g') or []))
            if cover != list(range(n)):
                errs.append(f'{tag}: morph g-lists must cover its {n} glyphs once each (got {cover})')
            for m in w['morph']:
                if not m.get('gloss'):
                    errs.append(f'{tag}: lemma {m.get("lemma")!r} has no gloss')
                if m.get('lemma') not in story['glossary']:
                    errs.append(f'{tag}: lemma {m.get("lemma")!r} has no glossary entry')
            for g in w['glyphs']:
                if g['role'] not in ROLES:
                    errs.append(f'{tag}: bad role {g["role"]!r}')
                if g['role'] == 'det' and g['tr']:
                    errs.append(f'{tag}: a determinative carries no transcription')
                if g['role'] in ('phon', 'log') and not g['tr']:
                    warns.append(f'{tag}: {g["sign"]} is {g["role"]} with an empty transcription')
                if g['s'] != glyph(g['sign']):
                    errs.append(f'{tag}: character does not match its code {g["sign"]}')
            if w.get('q'):
                idx = [int(x) for x in re.findall(r'\d+', w['q'])]
                if sorted(idx) != list(range(n)):
                    errs.append(f'{tag}: q {w["q"]!r} does not cover its {n} glyphs once each')
    if p.get('supplement') and not (story['sentences'] and story['sentences'][0].get('mark')):
        errs.append('a supplement must open with its mark')
    e2, w2 = R.words_checks(story, S)
    return errs + e2, warns + w2


def diff(a, b):
    """python3 hooks.py diff A.json B.json — word-by-word differences between two readers' files."""
    A, B = R.jload(a)['words'], R.jload(b)['words']
    import difflib
    ka = [' '.join(w.get('signs', [])) for w in A]
    kb = [' '.join(w.get('signs', [])) for w in B]
    n = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        n += 1
        pg = (A[i1] if i1 < len(A) else B[min(j1, len(B) - 1)]).get('page')
        print(f'[{op}] p. {pg} · A[{i1}:{i2}] {ka[i1:i2]} · B[{j1}:{j2}] {kb[j1:j2]}')
    print(f'{len(A)} / {len(B)} words; {n} place(s) differ')


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'diff':
        diff(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
