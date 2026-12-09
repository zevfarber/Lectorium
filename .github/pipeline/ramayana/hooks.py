"""The Vālmīki Rāmāyaṇa (Kumbakonam edition, Nirṇayasāgar Press 1905) — work hooks for .github/pipeline/run3/r3.py
(set up 2026-12-09 with the pilot ramayana-002, Bālakāṇḍa sarga 2, at Zev's request; Run 3, after Afanasyev).
Built on the Śiva Purāṇa's hooks (Sanskrit, word-by-word like the Gita).

Scan-based, two firings a part: ACTION establish (the Devanagari of one sarga read from the page images, one block per
śloka, speaker lines and the closing colophon as their own blocks; the edition's footnotes and ṭippaṇa are not text),
then ACTION draft. One part = one sarga, in book order.

Files
  source/pages/<item>/n<NNNN>.jpg        page images fetched by the runner (archive.org item, page n), a few parts ahead
                                         (rolling-fetch.json)
  source/raw/<item>_*                    OCR of the scans and their page indexes — a finding aid only
  source/established/<id>.json           the established text of a part
  source/forms.json                      every printed token glossed so far
  drafts/<id>/units.json, gloss.json     as in the Śiva Purāṇa
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
sys.path.insert(0, HERE)
import r3lib as R
import sa_lib as S

EST = os.path.join(HERE, 'source', 'established')
FORMS = os.path.join(HERE, 'source', 'forms.json')
PAGES = os.path.join(HERE, 'source', 'pages')
WORK_DEV, WORK_READ, WORK_EN = 'श्रीमद्वाल्मीकिरामायण', 'Śrīmadvālmīkirāmāyaṇa', 'The Rāmāyaṇa of Vālmīki'
KANDA = {'bala': ('बालकाण्ड', 'Bālakāṇḍa'), 'ayodhya': ('अयोध्याकाण्ड', 'Ayodhyākāṇḍa'),
         'aranya': ('अरण्यकाण्ड', 'Araṇyakāṇḍa'), 'kishkindha': ('किष्किन्धाकाण्ड', 'Kiṣkindhākāṇḍa'),
         'sundara': ('सुन्दरकाण्ड', 'Sundarakāṇḍa'), 'yuddha': ('युद्धकाण्ड', 'Yuddhakāṇḍa'),
         'uttara': ('उत्तरकाण्ड', 'Uttarakāṇḍa')}


def _page(p, n):
    return os.path.join(PAGES, p['item'], f'n{n:04d}.jpg')


def ready(p):
    """r3lib.next_part asks this: a part is handed out only once the runner has fetched all its pages."""
    a, b = (int(x) for x in p['pages'].split('–'))
    return all(os.path.exists(_page(p, n)) for n in range(a, b + 1))


DEV_OK = re.compile(r'^[ऀ-ॿ \n]+$')
SPEAKER = re.compile(r'(वाच|ऊचुः|ऊचतुः|उचुः)$')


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


def check_established(p):
    errs = []
    e = established(p)
    if e is None:
        return [f'{est_path(p)} is missing']
    for k in ('pages', 'colophonTitle', 'name', 'blocks'):
        if not e.get(k):
            errs.append(f'missing {k}')
    nums = []
    blocks = e.get('blocks') or []
    for n, b in enumerate(blocks):
        t = b.get('t', '')
        if not t.strip():
            errs.append(f'block {n}: empty'); continue
        if not DEV_OK.match(t):
            bad = sorted(set(ch for ch in t if not DEV_OK.match(ch)))
            errs.append(f'block {n}: characters outside Devanagari: {bad}')
        if re.search(r'[।॥०-९]', t):
            errs.append(f'block {n}: daṇḍas and verse numbers are not written in t (the build adds the daṇḍas; the number goes in sec)')
        kind = b.get('kind')
        if kind == 'speaker':
            if '\n' in t or not SPEAKER.search(t.strip()):
                errs.append(f'block {n}: a speaker block is one line ending in उवाच / ऊचुः')
            continue
        if kind == 'colophon':
            if not t.startswith('इत्य'):     # 2026-12-09: 025's colophon prints the misprint इत्यर्षे
                errs.append(f'block {n}: the colophon starts with इत्यार्षे')
            continue
        if kind:
            errs.append(f'block {n}: kind must be speaker, colophon or absent (a śloka)'); continue
        if not str(b.get('sec', '')).isdigit():
            errs.append(f'block {n}: a śloka needs its number in sec'); continue
        if t.count('\n') < 1 and not b.get('half'):     # 2026-12-09: the print numbers some lone half-ślokas; mark them "half": true
            errs.append(f'block {n} (śloka {b["sec"]}): a śloka has at least two lines (its half-verses)')
        nums.append(int(b['sec']))
    if nums and nums != list(range(1, len(nums) + 1)):
        errs.append(f'śloka numbers must run 1–{len(nums)} without a gap or repeat (the edition\'s own numbering; '
                    f'if the print skips or repeats a number, keep its number and say so in the establish log, and ask)')
    if blocks and blocks[-1].get('kind') != 'colophon':
        errs.append('the sarga\'s closing colophon (इत्यार्षे श्रीमद्रामायणे … सर्गः) must be the last block')
    return errs


# ---------------------------------------------------------------- words
def words_of(t):
    """Devanagari text -> printed tokens with their line index."""
    out = []
    for li, line in enumerate(t.split('\n')):
        for tok in line.split():
            out.append({'core': tok, 'line': li})
    return out


def forms_db():
    return R.jload(FORMS) if os.path.exists(FORMS) else {}


def forms(p):
    db = forms_db()
    seen, novel, known = set(), [], {}
    for b in established(p)['blocks']:
        for w in words_of(b['t']):
            c = w['core']
            if c in seen:
                continue
            seen.add(c)
            if c in db:
                known[c] = db[c]
            else:
                novel.append(c)
    return novel, known


# ---------------------------------------------------------------- packets
def establish_packet(p):
    a, b = (int(x) for x in p['pages'].split('–'))
    kd, ke = KANDA[p['kanda']]
    return f"""# Establish — {p['id']}: {ke}, sarga {p['sarga']} ({p['name']})

The part is the whole of sarga {p['sarga']} of the {ke}: from the first words after the colophon that closes sarga
{p['sarga'] - 1} (इत्यार्षे श्रीमद्रामायणे वाल्मीकीये आदिकाव्ये {kd}े … सर्गः ॥) to this sarga's own colophon. It lies on
pages {a}–{b} of the scan {p['item']} (source/pages/{p['item']}/n{a:04d}.jpg … n{b:04d}.jpg; the range is approximate
and has a page to spare at each end — find the colophons). Pages arrive by themselves a few parts ahead (rolling-fetch.json);
if the sarga runs past the range, read on into the next page if it is here, otherwise release the claim and stop
(the next firing will have it). Never block a part only for that.

## Inputs
- The page images. The edition prints the ślokas in large type, each half-verse on its own line, with the verse number
  at the end; under them, in small type, the editor's notes (ṭippaṇa) and variant readings (पा०), keyed by superscript
  numbers. Only the large-type text is the text. Read at full size; crop with a few lines of Python if needed.
- Working draft: source/raw/{p['item']}_searchtext.txt.gz with its page index (OCR, a finding aid only; never adopt a
  reading from it without the image).
- The model of form: source/established/ramayana-002.json.

## What to write
source/established/{p['id']}.json:
{{"name": "<a short English name for the sarga, e.g. 'The first śloka'>",
  "colophonTitle": "<the sarga's number word as the colophon gives it, e.g. 'द्वितीयः'>",
  "pages": "<the pages the sarga is on, e.g. '62–65'>",
  "blocks": [{{"kind": "speaker", "t": "…उवाच"}} (rare in this text),
             {{"sec": "1", "t": "<first half-verse>\\n<second half-verse>"}}, …,
             {{"kind": "colophon", "t": "इत्यार्षे श्रीमद्रामायणे वाल्मीकीये आदिकाव्ये … सर्गः"}}]}}

## How to read
- Copy the Devanagari exactly as printed: spelling, word division, sandhi. No normalising to another edition.
- One block per śloka, numbered as the edition numbers it ("sec"); its half-verses on separate lines (a longer metre,
  e.g. the closing triṣṭubhs, has four pāda-lines). No daṇḍas, no verse numbers in t (the build adds the daṇḍas).
- Verses the edition prints as interpolated (प्रक्षिप्त, in brackets or set apart) are not part of the numbered text:
  leave them out and name them in the establish log; the drafter mentions them in a note.
- The footnotes are not text. Where a footnote gives a variant (पा०), keep the printed main-text reading; a variant
  that matters for the sense can go into the drafter's note (the establish log lists it).
- The closing colophon is the last block (kind "colophon"), without its number.
- An akṣara you cannot make out: best reading, listed as unsure in drafts/{p['id']}/establish-log.md. Never fill a gap
  from memory or another edition.

## Then
`python3 ../run3/r3.py pin ramayana {p['id']}` — it checks the characters, the blocks and the numbering. Log each
decision in drafts/{p['id']}/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
"""


def packet(p):
    e = established(p)
    novel, known = forms(p)
    lines = [f"# Draft packet — {p['id']}: {e['name']} ({KANDA[p['kanda']][1]} {p['sarga']}; {p['group']})", '',
             'Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.',
             f'{len(novel)} novel tokens (novel-forms.json), {len(known)} known (known-forms.json — reuse their readings and glosses).', '',
             '## The established text (cut your units from it by script; never retype)', '']
    for b in e['blocks']:
        tag = b.get('kind') or f"śloka {b['sec']}"
        lines += [f'[{tag}]', b['t'], '']
    lines += ['## units.json', '',
              '{"about": "<only in the first sarga of a kāṇḍa or story group: two or three sentences that set the story>",',
              ' "sentences": [{"t": "<one whole block, exactly as above>",',
              '                "l": "<literal; one line of l per line of t>", "i": "<idiomatic>", "n": "<note>"}]}',
              'One unit per block, in order (speaker lines and the colophon are units too; a speaker unit has l only).', '',
              '## gloss.json (glosser, Sonnet)', '',
              '{"<printed token, exactly as in novel-forms.json>": {"reading": "<IAST, sandhi undone, compound members hyphenated>",',
              '     "morph": [{"lemma": "<dictionary stem; verbs by root with prefixes>", "gloss": "<meaning (form; sandhi on first occurrences)>"}, …]},',
              ' "__broaden__": {"<known token>": "<added sense, appended to its last morph entry after \' · \'>"}}',
              'One morph entry per word or compound member inside the token, in order (गणास्ते → gaṇāḥ te: gaṇa, tad).']
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- build
def _title(p, e):
    kd, ke = KANDA[p['kanda']]
    title = f'{WORK_DEV} — {kd} · सर्ग {S.to_dev_num(p["sarga"])}'
    read = f'{WORK_READ} — {S.to_iast(kd)} · sarga {p["sarga"]}'
    title_en = f"{WORK_EN} — {ke} {p['sarga']}: {e['name']}"
    part = f"{p['seq']} · {e['name']} ({ke} {p['sarga']})"
    return title, read, title_en, part


def assemble(p, units, gloss):
    e = established(p)
    db = dict(forms_db())
    gl = dict(gloss)
    broaden = gl.pop('__broaden__', {}) or {}
    for c, ent in gl.items():
        db[c] = {'reading': ent['reading'].strip(),
                 'morph': [{'lemma': m['lemma'].strip(), 'gloss': m['gloss'].strip()} for m in ent['morph']]}
    for c, extra in broaden.items():
        if c in db and db[c]['morph']:
            last = dict(db[c]['morph'][-1])
            if extra not in last['gloss']:
                last['gloss'] = last['gloss'] + ' · ' + extra
            db[c] = {'reading': db[c]['reading'], 'morph': db[c]['morph'][:-1] + [last]}
    blocks, us = e['blocks'], units.get('sentences', [])
    if len(us) != len(blocks):
        R.die(f'{len(us)} units for {len(blocks)} blocks: one unit per block (speaker lines and the colophon included)')
    sentences, glossary = [], {}
    for ui, (u, b) in enumerate(zip(us, blocks)):
        if u['t'].strip() != b['t'].strip():
            R.die(f'unit {ui}: its t is not block {ui} ({b.get("kind") or "śloka " + str(b.get("sec"))}) exactly')
        lines = b['t'].split('\n')
        words, t_lines, tr_lines = [], [], []
        for li, line in enumerate(lines):
            toks = line.split()
            last_line = li == len(lines) - 1
            danda = '' if b.get('kind') == 'speaker' else ('॥' if last_line else '।')
            for k, tok in enumerate(toks):
                ent = db.get(tok)
                if not ent:
                    R.die(f'unit {ui}: no gloss for {tok!r} (novel token missing from gloss.json)')
                glyphs = [{'s': tok, 'tr': S.to_iast(tok)}]
                if danda and k == len(toks) - 1:
                    glyphs.append({'s': danda, 'tr': ' ', 'role': 'punct'})
                w = {'reading': ent['reading'], 'glyphs': glyphs,
                     'morph': [{'lemma': m['lemma'], 'gloss': m['gloss'], 'g': [0]} for m in ent['morph']]}
                if li > 0 and k == 0:
                    w['br'] = True
                words.append(w)
                glossary.setdefault(tok, ent['reading'] + ' — ' + '; '.join(m['lemma'] + ' — ' + m['gloss'] for m in ent['morph']))
            t_lines.append(line + (' ' + danda if danda else ''))
            tr_lines.append(S.to_iast(line) + (' ' + S.to_iast(danda) if danda else ''))
        s = {'t': '\n'.join(t_lines), 'tr': '\n'.join(tr_lines), 'l': (u.get('l') or '').strip(), 'words': words}
        for f in ('i', 'n'):
            if (u.get(f) or '').strip():
                s[f] = u[f].strip()
        kind = b.get('kind')
        if kind:
            s['p'] = True
        else:
            s['ln'] = int(b['sec'])
            s['v'] = True
            if ui == 0 or blocks[ui - 1].get('kind'):
                s['p'] = True
        sentences.append(s)
    title, read, title_en, part = _title(p, e)
    story = {'id': p['id'], 'title': title, 'titleRead': read, 'titleEn': title_en,
             'work': WORK_DEV, 'workEn': WORK_EN, 'part': part,
             'language': 'Sanskrit', 'langCode': None, 'script': 'devanagari', 'numbering': 'stanza',
             'source': R.work_cfg('ramayana')['sourceStatement'].format(
                 kanda=KANDA[p['kanda']][1], sarga=p['sarga'], pages=e['pages'], item=p['item']),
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
            if not w.get('morph') or not w.get('reading'):
                errs.append(f'unit {k}: {w["glyphs"][0]["s"]} has no reading or gloss')
        if not s.get('n') and s.get('v'):
            warns.append(f'unit {k}: no note')
    have = set(story['glossary'])
    missing = sorted({w for s in story['sentences'] for w in s['t'].replace('।', ' ').replace('॥', ' ').split()} - have)
    if missing:
        errs.append(f'tokens without a glossary entry: {missing[:20]}')
    return errs, warns
