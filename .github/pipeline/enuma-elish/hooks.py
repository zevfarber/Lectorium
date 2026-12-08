"""Enuma Elish — work hooks for .github/pipeline/run3/r3.py.

Cuneiform words model, as in the Laws of Hammurabi, the Sumerian King List and Adapa (glyph sign keys from
signs-cuneiform.json; see ../hammurabi/conventions.md for the glyph contract). The text is the composite poem as
S. Langdon gives it in The Babylonian Epic of Creation (Oxford, 1923; source/raw/langdon1923.pdf, PDF page = printed
page + 10; transliteration on the left-hand pages): seven tablets, line-numbered, made from the Nineveh, Babylonian
and Assur tablets known by 1923. His "References to the Sources" (printed pp. 61-64, PDF 71-74) say which tablet gives
which lines and where its copy is published. The copies used for the signs:
  - CT XIII (L. W. King, Cuneiform Texts ... in the British Museum, part 13, 1901): source/raw/ct13-1901-a.pdf (or -b);
  - King, The Seven Tablets of Creation II (1902), plates: source/raw/king1902-vol2.pdf (Langdon's "King, Creat. ii");
  - KAR (E. Ebeling, Keilschrifttexte aus Assur religiösen Inhalts I, 1915-19): source/raw/kar1-ebeling1919.pdf.
King's 1902 transliteration (source/raw/king1902-vol1.pdf, text pp. 1-115, PDF page = printed page + 115) is the
second check on every line. Each part is established first (Langdon's transliteration of its lines, with the copy
where each line's signs can be read) and drafted later.

Established file: source/established/<id>.json
  {"id": ..., "tablet": "I",
   "copies": {"CT 13, 1": "ct13-1901-a.pdf PDF page 9", ...},     where each copy named below is in the PDFs
   "lines": [{"ln": 1, "t": "<Langdon's transliteration of the line, as printed>",
              "mss": "<the tablets that give this line, from his References: e.g. K. 5419c; BM 93015; VAT 10152>",
              "copy": "CT 13, 1" | "King ii 1" | "KAR 118" | null,   the copy the drafter reads the signs from (null: none
                                                                     accessible — Langdon's reading of an unpublished tablet)
              "king": "<King 1902's transliteration of the line, or '' if he lacks it>",
              "lost": false, "note": "<Langdon's footnote about the reading, optional>"}],
   "gaps": ["<what is lost, where>"]}
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
import r3lib as R
import cun as C

WORK = 'enuma-elish'
EST = os.path.join(HERE, 'source', 'established')
TRANSLIT = 'source/raw/langdon1923.pdf'
T_OFFSET = 10            # PDF page = Langdon's printed page + 10
KING = 'source/raw/king1902-vol1.pdf'
K_OFFSET = 115           # PDF page = King's printed page + 115
COPIES = ['source/raw/ct13-1901-a.pdf', 'source/raw/ct13-1901-b.pdf', 'source/raw/king1902-vol2.pdf', 'source/raw/kar1-ebeling1919.pdf']


def est_path(p):
    return os.path.join(EST, p['id'] + '.json')


def est(p):
    return R.jload(est_path(p)) if os.path.exists(est_path(p)) else None


def slice_source(p):
    e = est(p)
    return None if e is None else json.dumps(e, ensure_ascii=False, sort_keys=True)


def wanted(p):
    a, z = p['lines']
    return a, z


def establish_packet(p):
    a, z = wanted(p)
    pa, pb = p['pages']
    ka, kb = p.get('kingPages', [None, None])
    endtxt = f'{z}' if z else 'the last line of the tablet that Langdon prints'
    return f"""# Establish — {p['id']}: {p['name']}

Tablet {p['tablet']}, lines {a}–{endtxt}, from Langdon 1923, printed pp. {pa}–{pb} (PDF pages {pa + T_OFFSET}–{pb + T_OFFSET} of
{TRANSLIT}; PDF page = printed page + {T_OFFSET}). Langdon prints the transliteration on the left-hand pages, his English
opposite. King 1902's transliteration of the same lines: {KING}, printed pp. {ka}–{kb} (PDF = printed + {K_OFFSET}).

Procedure:
1. Render Langdon's pages with PyMuPDF at zoom 3 and read his transliteration line by line. Copy each line exactly as
   printed: hyphens, accents and indices, determinatives (raised ilu, mul…) in braces {{ilu}}, his brackets [ ] for
   restorations and half-brackets for damaged signs; footnote markers left out of "t" (a footnote about the reading goes in
   "note"). TWO independent readers (two subagents on the strongest model) do this separately; compare line by line and settle
   every difference on a tight crop.
2. "mss": from Langdon's References to the Sources (printed pp. 62–64, PDF 72–74), the tablets whose line ranges include this
   line. "copy": choose ONE of those tablets whose copy is in the PDFs here, by its place of publication in his List of Texts
   (printed p. 61, PDF 71): "CT. 13, n" → CT XIII plate n ({COPIES[0]}; if a plate is unreadable there, {COPIES[1]});
   "King, Creat. ii n" → King 1902 vol. II plate n ({COPIES[2]}); "KAR. i n" / "KAR. iii n" → KAR no. n ({COPIES[3]}).
   Prefer the tablet that preserves the line best (fewest brackets). Record in "copies" the PDF page where each named copy
   is (find the plate numbers on the pages). "Unpublished" tablets and CT 34 have no copy here: if no other tablet for the
   line has one, "copy": null.
3. "king": King 1902's transliteration of the same line, as printed, or "" if his text lacks it. Lines in the two editions
   do not always number alike (Langdon renumbers where the Assur tablets fill gaps): match by content and say so in "note".
4. A line Langdon marks as lost (dots only): {{"ln": n, "lost": true, "t": ""}}. Never fill a gap from King's or anyone's
   restoration that Langdon does not print.
5. Write source/established/{p['id']}.json in the layout given at the top of hooks.py, then
   `python3 ../run3/r3.py pin {WORK} {p['id']}` (it checks the lines run {a}–… in order, once each). LOG.md: lines established,
   readers' differences and how decided, lines with no copy (copy null), lost lines, where Langdon and King differ.
Langdon's and King's English are not copied: a check on sense for the drafter, never wording.
"""


def check_established(p):
    e = est(p)
    if e is None:
        return [f'{os.path.relpath(est_path(p), R.ROOT)} does not exist']
    errs = []
    if not e.get('lines'):
        return ['needs lines']
    a, z = wanted(p)
    got = [l.get('ln') for l in e['lines']]
    if not all(isinstance(x, int) for x in got) or got != sorted(set(got)):
        errs.append('line numbers must be integers, rising, once each')
    elif got[0] != a or (z and got[-1] != z):
        errs.append(f'lines must run from {a} to {z or "the end of the tablet"} (got {got[0]}–{got[-1]})')
    elif got != list(range(got[0], got[-1] + 1)) and not e.get('gaps'):
        errs.append('line numbers skip: list every line (lost ones with "lost": true), or say in "gaps" why Langdon\'s numbering jumps')
    if e.get('tablet') != p['tablet']:
        errs.append(f'tablet must be {p["tablet"]!r}')
    for l in e['lines']:
        if not l.get('lost') and not (l.get('t') or '').strip():
            errs.append(f'line {l.get("ln")}: empty — mark it lost')
        if l.get('copy') and l['copy'] not in e.get('copies', {}):
            errs.append(f'line {l.get("ln")}: copy {l["copy"]!r} is not listed in "copies" with its PDF page')
        if 'king' not in l and not l.get('lost'):
            errs.append(f'line {l.get("ln")}: "king" missing (use "" where King 1902 lacks the line)')
    return errs


def packet(p):
    e = est(p)
    out = [f'# Packet — {p["id"]}: {p["name"]}', '',
           f'Tablet {p["tablet"]}, established from Langdon 1923 (pinned). Copies (render with `python3 ../run3/page.py <pdf> <page> '
           f'--zoom 3` and crop; read every sign — the copy decides which sign stands for each of Langdon\'s values):', '']
    out += [f'- {k}: {v}' for k, v in e.get('copies', {}).items()]
    out += ['', 'Lines with copy "—" have no copy here (an unpublished tablet that Langdon read): write the signs from his '
            'reading in standard Neo-Assyrian values, set "fromReading": true on that unit, and say so in its note.', '',
            '## Lines (line · copy · Langdon · King 1902 · mss · note)', '']
    for l in e['lines']:
        if l.get('lost'):
            out.append(f'{l["ln"]}\t(lost)')
            continue
        out.append(f'{l["ln"]}\t{l.get("copy") or "—"}\t{l["t"]}\t[King: {l.get("king") or "—"}]\t{l.get("mss", "")}'
                   + (f'\t— {l["note"]}' if l.get('note') else ''))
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
        for f in ('i', 'n', 'p', 'lost', 'fromReading'):
            if u.get(f):
                s[f] = u[f]
        sents.append(s)
    story = dict(cfg['header'])
    story.update({'id': p['id'], 'title': units.get('title') or cfg['title'], 'titleRead': units.get('titleRead') or cfg['titleRead'],
                  'titleEn': units['titleEn'], 'part': units['part'], 'provisional': True,
                  'draftNote': cfg['draftNote'], 'source': cfg['sourceStatement'].replace('{cite}', p['cite']).replace('{copies}', ', '.join(sorted({l['copy'] for l in est(p)['lines'] if l.get('copy')})) or 'none'),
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
                report.append(f'{l["ln"]}: ours {ours!r} · Langdon {l["t"]!r} · {r:.2f}')
        open(os.path.join(R.drafts(WORK, p['id']), 'linecheck.md'), 'w', encoding='utf-8').write(
            f'# Line check — {p["id"]}\n\nLines whose sign values differ from the established transliteration; confirm each on '
            f'the copy.\n\n' + '\n'.join(f'- {x}' for x in report) + '\n')
        if report:
            warns.append(f'{len(report)} line(s) differ from the established text — see drafts/{p["id"]}/linecheck.md')
    S = C.signs()
    e2, w2 = R.words_checks(story, S)
    e3, w3 = C.glyph_checks(story, S)
    return errs + e2 + e3, warns + w2 + w3
