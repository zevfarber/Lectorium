"""Adapa — work hooks for .github/pipeline/run3/r3.py.

Cuneiform words model, as in the Laws of Hammurabi and the Sumerian King List (glyph sign keys from
signs-cuneiform.json; see ../hammurabi/conventions.md for the glyph contract). The text is the Amarna tablet of the
myth of Adapa (Berlin VAT 348 = EA 356), from two public-domain editions of 1915:
  - J. A. Knudtzon, Die El-Amarna-Tafeln I (Leipzig, 1915), no. 356, pp. 964-969: transliteration, line by line,
    with German translation (source/raw/knudtzon1915-vol1.pdf; PDF page = printed page + 12);
  - O. Schroeder, Die Tontafeln von El-Amarna II (Vorderasiatische Schriftdenkmäler XII, Leipzig, 1915), no. 194:
    the hand copy of the tablet (source/raw/schroeder1915-vs12.pdf).
Each part is established first (the transliteration of its lines from Knudtzon, pinned) and drafted later; the
signs are read from Schroeder's copy, the readings checked against Knudtzon.

Established file: source/established/<id>.json
  {"id": ..., "witnesses": {"B": "VAT 348 (EA 356): Knudtzon 1915 pp. 964-969; copy Schroeder, VS XII no. 194"},
   "copyPages": [<PDF pages of the copy in schroeder1915-vs12.pdf>],
   "lines": [{"ln": 1, "side": "obv", "t": "<Knudtzon's transliteration of the line, as printed>",
              "w": "B", "lost": false, "note": "<his footnote or remark, optional>"}],
   "gaps": ["<what is lost, where>"]}
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R
import cun as C

WORK = 'adapa'
EST = os.path.join(HERE, 'source', 'established')
TRANSLIT = 'source/raw/knudtzon1915-vol1.pdf'
T_OFFSET = 12            # PDF page = Knudtzon's printed page + 12
COPY = 'source/raw/schroeder1915-vs12.pdf'


def est_path(p):
    return os.path.join(EST, p['id'] + '.json')


def est(p):
    return R.jload(est_path(p)) if os.path.exists(est_path(p)) else None


def slice_source(p):
    e = est(p)
    return None if e is None else json.dumps(e, ensure_ascii=False, sort_keys=True)


def establish_packet(p):
    a, b = p['lines']
    pa, pb = p['pages']
    return f"""# Establish — {p['id']}: {p['name']}

Lines {a}–{b} of the Adapa tablet (EA 356), from Knudtzon, Die El-Amarna-Tafeln I (1915), printed pp. {pa}–{pb}
(PDF pages {pa + T_OFFSET}–{pb + T_OFFSET} of {TRANSLIT}; PDF page = printed page + {T_OFFSET}). Knudtzon prints the
transliteration on the left-hand (even) pages with line numbers in the margin, his German translation opposite. The
obverse ("Vorderseite") and reverse ("Rückseite") are numbered continuously.

The copy: Schroeder, VS XII ({COPY}), no. 194 (= VAT 348; his list of museum numbers, PDF page 3, gives the
number). Find the PDF page(s) of no. 194 and record them in "copyPages": the drafter reads every sign there.

Procedure:
1. Render the pages with PyMuPDF at zoom 3 and read Knudtzon's transliteration line by line. Copy each line exactly
   as printed: his hyphens, accents and indices, determinatives (raised ilu, amêlu…) written in braces {{ilu}},
   his brackets [ ] for restorations, ⌈ ⌉ or half-brackets for damaged signs, his small raised numerals that point
   to footnotes left out of "t" (the footnote's content, if it is about the reading, goes in "note").
2. TWO independent readers (two subagents on the strongest model) do this separately; compare them line by line and
   settle every difference on a tight crop of the page.
3. A line wholly lost or of which Knudtzon prints only dots: {{"ln": n, "lost": true, "t": ""}}; partly lost: keep
   what he prints, with his dots.
4. Write source/established/{p['id']}.json in the layout given at the top of hooks.py ("w": "B" on every line), then
   `python3 ../run3/r3.py pin {WORK} {p['id']}`. LOG.md: lines established, readers' differences and how decided,
   lines lost.
Knudtzon's German translation is not copied: it is a check on sense for the drafter, never wording.
"""


def check_established(p):
    e = est(p)
    if e is None:
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs = []
    if not e.get('witnesses') or not e.get('lines'):
        return ['needs witnesses and lines']
    if not e.get('copyPages'):
        errs.append('copyPages missing: the PDF page(s) of the copy where the signs are read')
    want = list(range(p['lines'][0], p['lines'][1] + 1))
    got = [l.get('ln') for l in e['lines']]
    if got != want:
        errs.append(f'lines must be {want[0]}–{want[-1]} in order, once each (got {got[:5]}…{got[-3:]})')
    for l in e['lines']:
        if l.get('w') not in e['witnesses']:
            errs.append(f'line {l.get("ln")}: unknown witness {l.get("w")!r}')
        if not l.get('lost') and not (l.get('t') or '').strip():
            errs.append(f'line {l.get("ln")}: empty — mark it lost')
    return errs


def packet(p):
    e = est(p)
    out = [f'# Packet — {p["id"]}: {p["name"]}', '',
           f'Established from Knudtzon 1915 (pinned). Copy: {COPY}, PDF page(s) {", ".join(map(str, e["copyPages"]))} '
           f'(render with `python3 ../run3/page.py {COPY} <page> --zoom 3` and crop; read every sign — the copy decides which '
           f'sign stands for each of Knudtzon\'s values). Knudtzon\'s German (PDF pages {p["pages"][0] + T_OFFSET + 1} etc., the '
           f'odd pages) is a check on sense only.', '', 'Witnesses: ' + json.dumps(e['witnesses'], ensure_ascii=False), '',
           '## Lines (line · side · Knudtzon · note)', '']
    for l in e['lines']:
        out.append(f'{l["ln"]}\t{l.get("side", "")}\t' + ('(lost)' if l.get('lost') else l['t']) + (f'\t— {l["note"]}' if l.get('note') else ''))
    if e.get('gaps'):
        out += ['', 'Gaps: ' + '; '.join(e['gaps'])]
    S = C.signs()
    out += ['', '## Signs already in the shared sign glossary (signs-cuneiform.json) — key: values', '']
    out += [f'- {k}: {", ".join(v.get("values", []) or [v.get("sound") or ""])[:120]}' for k, v in S.items()]
    return '\n'.join(out) + '\n'


def assemble(p, units, gloss):
    cfg = R.work_cfg(WORK)
    S = C.signs()
    G = R.merged_inline_glossary(WORK)
    G.update({k: v for k, v in gloss.items() if v and k != '__broaden__'})
    G.update(gloss.get('__broaden__', {}))
    sents, problems = [], []
    for k, u in enumerate(units['sentences']):
        words = C.fill_words(u, S, G, k, problems)
        s = {'ln': u['ln'], 't': C.build_t(words), 'l': u['l'], 'words': words}
        for f in ('i', 'n', 'p', 'lost'):
            if u.get(f):
                s[f] = u[f]
        sents.append(s)
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'title': units.get('title') or cfg['title'], 'titleRead': units.get('titleRead') or cfg['titleRead'],
                  'titleEn': units['titleEn'], 'part': units['part'], 'provisional': True,
                  'draftNote': cfg['draftNote'], 'source': cfg['sourceStatement'].replace('{cite}', p['cite']),
                  'about': units.get('about', ''), 'numbering': 'line', 'sentences': sents})
    used = {m['lemma'] for s in sents for w in s['words'] for m in w['morph']}
    story['glossary'] = {k: G[k] for k in sorted(used) if k in G}
    story['_problems'] = problems
    return story, {}


def validate(p, story):
    errs, warns = list(story.pop('_problems', [])), []
    e = est(p)
    if e is None:
        return ['no established text'], []
    want = [l['ln'] for l in e['lines']]
    got, flat = [], []
    for k, s in enumerate(story['sentences']):
        if not isinstance(s.get('ln'), int):
            errs.append(f'unit {k}: ln (its first tablet line) missing')
            continue
        if s.get('lost'):
            got.append(s['ln'])
            flat.append(None)
            continue
        tr = C.lines_tr(s)
        got += [s['ln'] + i for i in range(len(tr))]
        flat += tr
    if got != want:
        i = next((k for k in range(min(len(got), len(want))) if got[k] != want[k]), min(len(got), len(want)))
        errs.append(f'units cover lines {got[:3]}…, the part has {want[0]}–{want[-1]}; first mismatch at position {i}: '
                    f'units {got[i] if i < len(got) else None} vs established {want[i] if i < len(want) else None} '
                    f'(a unit covers as many lines as it has written lines — mark each line break with "nl")')
    else:
        report = []
        for l, ours in zip(e['lines'], flat):
            if ours is None or l.get('lost'):
                continue
            r = C.ratio(ours, l['t'])
            if r < 0.7:
                report.append(f'{l["ln"]}: ours {ours!r} · Knudtzon {l["t"]!r} · {r:.2f}')
        open(os.path.join(R.drafts(WORK, p['id']), 'linecheck.md'), 'w', encoding='utf-8').write(
            f'# Line check — {p["id"]}\n\nLines whose sign values differ from the established transliteration; confirm each on '
            f'the copy.\n\n' + '\n'.join(f'- {x}' for x in report) + '\n')
        if report:
            warns.append(f'{len(report)} line(s) differ from the established text — see drafts/{p["id"]}/linecheck.md')
    S = C.signs()
    e2, w2 = R.words_checks(story, S)
    e3, w3 = C.glyph_checks(story, S)
    return errs + e2 + e3, warns + w2 + w3
