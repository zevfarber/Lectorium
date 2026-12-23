"""The Śiva Purāṇa (Venkaṭeśvara Press pothi) — work hooks for .github/pipeline/run3/r3.py (set up 2026-12-06 with the
pilot shiva-purana-001, at Zev's request: the famous stories of the Rudra Saṃhitā first, then outward; Run 4, after
the Dhammapada).

Scan-based, two firings a part: ACTION establish (the Devanagari of one chapter read from the pothi leaves, one block
per śloka, speaker lines and the closing colophon as their own blocks), then ACTION draft (word-by-word layout like
the Gita: every printed token one word, with its sandhi undone in `reading`, glossed per member; `tr` derived from the
Devanagari letter for letter). One part = one adhyāya (chapter). Parts are ordered by story (`group`), not by book.

Files
  source/pages/n<leaf>.jpg               pothi leaves fetched by the runner (archive.org page images; leaf = archive.org n)
  source/raw/venkatesvara_*              OCR of the scan and its page index — a working draft only, never adopted
                                         without the image
  source/established/<id>.json           the established text of a part (written in the establish firing)
  source/forms.json                      every printed token glossed so far: {token: {"reading", "morph": [{"lemma", "gloss"}]}}
  drafts/<id>/units.json                 the drafter's units: {"about"?, "sentences": [{"t", "l", "i"?, "n"?}]}
  drafts/<id>/gloss.json                 the glosser's entries for novel tokens (+ "__broaden__", "__correct__")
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
WORK_DEV, WORK_READ, WORK_EN = 'शिवमहापुराण', 'Śivamahāpurāṇa', 'The Śiva Purāṇa'
SAMHITA = {'rudra': ('रुद्रसंहिता', 'Rudra Saṃhitā'), 'vidyeshvara': ('विद्येश्वरसंहिता', 'Vidyeśvara Saṃhitā'),
           'shatarudra': ('शतरुद्रसंहिता', 'Śatarudra Saṃhitā'), 'kotirudra': ('कोटिरुद्रसंहिता', 'Koṭirudra Saṃhitā'),
           'uma': ('उमासंहिता', 'Umā Saṃhitā'), 'kailasa': ('कैलाससंहिता', 'Kailāsa Saṃhitā'),
           'vayaviya': ('वायवीयसंहिता', 'Vāyavīya Saṃhitā'),
           'mahatmya': ('शिवपुराणमाहात्म्य', 'Śiva Purāṇa Māhātmya')}       # wave 2+ (planned 2026-12-09)
KHANDA = {'purva': ('पूर्वखण्ड', 'Pūrva Khaṇḍa'), 'uttara': ('उत्तरखण्ड', 'Uttara Khaṇḍa'), 'srishti': ('सृष्टिखण्ड', 'Sṛṣṭi Khaṇḍa'), 'sati': ('सतीखण्ड', 'Satī Khaṇḍa'), 'parvati': ('पार्वतीखण्ड', 'Pārvatī Khaṇḍa'),
          'kumara': ('कुमारखण्ड', 'Kumāra Khaṇḍa'), 'yuddha': ('युद्धखण्ड', 'Yuddha Khaṇḍa')}


def _kh(p):
    """(Devanagari, English) of the part's khaṇḍa, or ('', '') for a saṃhitā printed without khaṇḍas."""
    return KHANDA[p['khanda']] if p.get('khanda') else ('', '')


def _where(p):
    """'Rudra Saṃhitā, Kumāra Khaṇḍa' or 'Śatarudra Saṃhitā' — where the chapter stands."""
    se = SAMHITA[p['samhita']][1]
    return se + (', ' + _kh(p)[1] if p.get('khanda') else '')


def _unit(p):
    """The chapter's container in short: the khaṇḍa if there is one, else the saṃhitā."""
    return _kh(p)[1] if p.get('khanda') else SAMHITA[p['samhita']][1]


def ready(p):
    """r3lib.next_part asks this: a part is handed out only once the runner has fetched every leaf of its range
    (leaves arrive a few parts ahead, by the rolling fetch in rolling-fetch.json), so a firing never meets a part
    whose leaves are still on their way."""
    a, b = (int(x) for x in p['leaves'].split('–'))
    return all(os.path.exists(os.path.join(PAGES, f'n{n:04d}.jpg')) for n in range(a, b + 1))


DEV_OK = re.compile(r'^[ऀ-ॿ \n]+$')
SPEAKER = re.compile(r'(वाच|ऊचुः|ऊचतुः|ूचतुः|उचुः)$')   # ूचतुः: the dual joined by sandhi, सख्यावूचतुः (033, 2026-12-23; QUESTIONS.md)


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
    for k in ('leaves', 'colophonTitle', 'name', 'blocks'):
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
            if not t.startswith('इति'):
                errs.append(f'block {n}: the colophon starts with इति')
            continue
        if kind:
            errs.append(f'block {n}: kind must be speaker, colophon or absent (a śloka)'); continue
        if not str(b.get('sec', '')).isdigit():
            errs.append(f'block {n}: a śloka needs its number in sec'); continue
        if t.count('\n') < 1:
            errs.append(f'block {n} (śloka {b["sec"]}): a śloka has at least two lines (its half-verses)')
        nums.append(int(b['sec']))
    if nums and nums != list(range(1, len(nums) + 1)):
        errs.append(f'śloka numbers must run 1–{len(nums)} without a gap or repeat (the edition\'s own numbering; '
                    f'if the print skips or repeats a number, keep its number and say so in the establish log, and ask)')
    if blocks and blocks[-1].get('kind') != 'colophon':
        errs.append('the chapter\'s closing colophon (इति श्रीशिवमहापुराणे …ऽध्यायः) must be the last block')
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
    a, b = p['leaves'].split('–')
    ke = _unit(p)
    return f"""# Establish — {p['id']}: {_where(p)}, chapter {p['chapter']} ({p['name']})

The part is the whole of chapter {p['chapter']} of the {ke}: from the first words after the colophon that closes chapter
{p['chapter'] - 1} (…{p['chapter'] - 1}…ऽध्यायः ॥) to this chapter's own colophon (इति श्रीशिवमहापुराणे … ऽध्यायः ॥ {p['chapter']} ॥).
It lies on pothi leaves {a}–{b} (source/pages/n{int(a):04d}.jpg … n{int(b):04d}.jpg; the range is approximate and has a
leaf to spare at each end — find the colophons). If a leaf you need is missing, stop and block the part
(run3/RUNBOOK.md): leaves are fetched by the runner, not in a firing.

## Inputs
- The leaf images. Each is a pothi page printed in two halves (columns of long lines); read it at full size, cropping
  into halves with a few lines of Python (PIL or PyMuPDF) if needed. The image is the authority for every akṣara.
- Working draft: source/raw/venkatesvara_djvu.txt (OCR of the whole scan, run together; search for the previous
  chapter's colophon). It confuses many conjuncts and drops lines; never adopt a reading from it without the image.
- The model of form: source/established/shiva-purana-001.json.

## What to write
source/established/{p['id']}.json:
{{"name": "<a short English name for the chapter, e.g. 'The birth of Gaṇeśa'>",
  "colophonTitle": "<the chapter title as the colophon gives it, e.g. 'गणेशोत्पत्तिवर्णनं'>",
  "leaves": "<the leaves the chapter is on, e.g. '461–463'>",
  "blocks": [{{"kind": "speaker", "t": "सूत उवाच"}},
             {{"sec": "1", "t": "<first half-verse>\\n<second half-verse>"}}, …,
             {{"kind": "colophon", "t": "इति श्रीशिवमहापुराणे … ऽध्यायः"}}]}}

## How to read
- Copy the Devanagari exactly as printed: its spelling (anusvāra for a nasal before a consonant, संपन्न; doubled
  consonants after r as printed), its word division and its sandhi. Do not normalise to another edition's spelling.
- One block per śloka, numbered as the edition numbers it ("sec"); the two half-verses (pādas a–b, c–d) on two lines,
  a six-pāda verse on three. No daṇḍas, no verse numbers in t (the build adds the daṇḍas).
- A speaker line (ब्रह्मोवाच, सूत उवाच, नारद उवाच, शिव उवाच, देवा ऊचुः …) is its own block (kind "speaker"),
  wherever it stands in the print, even between the halves of a numbered verse (then it comes before that verse's block).
- The closing colophon is the last block (kind "colophon"), without its chapter number.
- An akṣara you cannot make out after enlarging: write your best reading and list it in drafts/{p['id']}/establish-log.md
  as unsure. A misprint that makes no sense is kept as printed and named in the log (the drafter's note will say what it
  must mean). Never fill a gap from memory or another edition.

## Then
`python3 ../run3/r3.py pin shiva-purana {p['id']}` — it checks the characters, the blocks and the numbering. Log each
decision in drafts/{p['id']}/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
"""


def packet(p):
    e = established(p)
    novel, known = forms(p)
    lines = [f"# Draft packet — {p['id']}: {e['name']} ({_unit(p)} {p['chapter']}; story: {p['group']})", '',
             'Model of shape and register: shiva-purana-001.json (the pilot). Conventions: conventions.md.',
             f'{len(novel)} novel tokens (novel-forms.json), {len(known)} known (known-forms.json — reuse their readings and glosses).', '',
             '## The established text (cut your units from it by script; never retype)', '']
    for b in e['blocks']:
        tag = b.get('kind') or f"śloka {b['sec']}"
        lines += [f'[{tag}]', b['t'], '']
    lines += ['## units.json', '',
              '{"about": "<only in the first chapter of a story group: two or three sentences that set the story>",',
              ' "sentences": [{"t": "<one whole block, exactly as above>",',
              '                "l": "<literal; one line of l per line of t>", "i": "<idiomatic>", "n": "<note>"}]}',
              'One unit per block, in order (speaker lines and the colophon are units too; a speaker unit has l only).', '',
              '## gloss.json (glosser, Sonnet)', '',
              '{"<printed token, exactly as in novel-forms.json>": {"reading": "<IAST, sandhi undone, compound members hyphenated>",',
              '     "morph": [{"lemma": "<dictionary stem; verbs by root with prefixes>", "gloss": "<meaning (form; sandhi on first occurrences)>"}, …]},',
              ' "__broaden__": {"<known token>": "<added sense, appended to its last morph entry after \' · \'>"}}',
              'A known form is not repeated: its shared entry stands and an entry for it here is not used. To put a wrong shared entry right, give',
              'the whole new entry and name every sense it drops: "__correct__": {"<known token>": ["<old sense, word for word>", …]}.',
              'One morph entry per word or compound member inside the token, in order (गणास्ते → gaṇāḥ te: gaṇa, tad).']
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- shared glosses
# Until 2026-12-23 the build wrote every entry of the part's gloss.json over the shared entry, so rebuilding an old part
# dropped the senses that later parts had added (31 entries had to be restored). Now the shared entry stands; see runbook.md.
def _senses(m):
    return [x.strip() for x in m['gloss'].split(' · ') if x.strip()]


def _all_senses(ent):
    return [x for m in ent['morph'] for x in _senses(m)]


def _show(ent):
    return ent['reading'] + ' — ' + '; '.join(m['lemma'] + ' — ' + m['gloss'] for m in ent['morph'])


def _clean(ent):
    return {'reading': ent['reading'].strip(),
            'morph': [{'lemma': m['lemma'].strip(), 'gloss': m['gloss'].strip()} for m in ent['morph']]}


def _broaden(ent, extra):
    """ent with the senses of `extra` that it does not have yet appended to its last morph entry."""
    have = _all_senses(ent)
    add = [x for x in _senses({'gloss': extra}) if x not in have]
    if not add:
        return ent
    last = dict(ent['morph'][-1])
    last['gloss'] = ' · '.join([last['gloss']] + add)
    return {'reading': ent['reading'], 'morph': ent['morph'][:-1] + [last]}


def part_glosses(pid=None, gloss=None):
    """[(part id, its gloss.json)] in part order; `gloss` stands in for the file of part `pid`."""
    out, root = [], os.path.join(HERE, 'drafts')
    for d in sorted(set(os.listdir(root)) | ({pid} if pid else set())):
        path = os.path.join(root, d, 'gloss.json')
        if d == pid:
            out.append((d, gloss))
        elif os.path.exists(path):
            out.append((d, R.jload(path)))
    return out


def dropped_senses(parts):
    """{token: senses that some part's __correct__ drops on purpose}"""
    out = {}
    for _, g in parts:
        for c, senses in (g.get('__correct__') or {}).items():
            out.setdefault(c, set()).update(x.strip() for x in senses)
    return out


def missing_broadenings(db, parts):
    """Every sense any part has added must be in the shared entry, unless a __correct__ drops it by name."""
    errs, dropped = [], dropped_senses(parts)
    for pid, g in parts:
        for c, extra in (g.get('__broaden__') or {}).items():
            if c not in db:
                errs.append(f'{pid} broadens {c!r}, which is not in forms.json')
                continue
            have = _all_senses(db[c])
            for x in _senses({'gloss': extra}):
                if x not in have and x not in dropped.get(c, ()):
                    errs.append(f'forms.json has lost a sense of {c!r} that {pid} added: {x!r}')
    return errs


def merge_glosses(p, gloss):
    """The shared glossary with this part's gloss.json merged in. A form already there keeps its shared entry, unless the
    part's `__correct__` names it: {token: [each sense, word for word, that the correction drops]}. A corrected entry gets
    the broadenings of all parts back, in part order, except those it drops. Stops, writing nothing, if any other sense,
    lemma or reading of an existing entry would be lost."""
    old = forms_db()
    db = dict(old)
    own = {c: ent for c, ent in gloss.items() if not c.startswith('__')}
    broaden, correct = gloss.get('__broaden__') or {}, gloss.get('__correct__') or {}
    if not isinstance(correct, dict) or not all(isinstance(v, list) for v in correct.values()):
        R.die('gloss.json: __correct__ must be {token: [each sense it drops, word for word]}')
    for c in correct:
        if c not in own:
            R.die(f'gloss.json: __correct__ names {c!r}, but there is no entry for it')
    parts = part_glosses(p['id'], gloss)
    dropped = dropped_senses(parts)
    for c, ent in own.items():
        ent = _clean(ent)
        if c in old:
            drops = {x.strip() for x in correct.get(c, ())}
            have = _all_senses(old[c])
            done = drops and not drops & set(have)           # the correction was made by an earlier build
            if c not in correct or done:
                new = [x for x in _all_senses(ent) if x not in have and x not in dropped.get(c, ())]
                if new or ent['reading'] != old[c]['reading']:
                    print(f'  KEPT the shared entry of {c}: {_show(old[c])}\n       not used, from gloss.json: {_show(ent)}')
                continue
        for _, g in parts:
            extra = (g.get('__broaden__') or {}).get(c)
            if extra:
                keep = [x for x in _senses({'gloss': extra}) if x not in dropped.get(c, ())]
                ent = _broaden(ent, ' · '.join(keep))
        db[c] = ent
    for c, extra in broaden.items():
        if c not in db:
            R.die(f'gloss.json: __broaden__ names {c!r}, which is not in the glossary')
        keep = [x for x in _senses({'gloss': extra}) if x not in dropped.get(c, ())]
        if keep != _senses({'gloss': extra}):
            print(f'  NOT ADDED to {c}: a __correct__ drops this sense on purpose: {extra}')
        db[c] = _broaden(db[c], ' · '.join(keep))
    errs = []
    for c, was in old.items():
        now = db.get(c)
        if now == was:
            continue
        if now is None:
            errs.append(f'{c}: the entry would disappear')
            continue
        gone = [x for x in _all_senses(was) if x not in _all_senses(now) and x not in {y.strip() for y in correct.get(c, ())}]
        if c not in correct and (now['reading'] != was['reading'] or [m['lemma'] for m in now['morph']] != [m['lemma'] for m in was['morph']]):
            gone.append('(reading or lemmas)')
        if gone:
            errs.append(f'{c}: would lose {gone}\n    before: {_show(was)}\n    after:  {_show(now)}')
    errs += missing_broadenings(db, parts)
    if errs:
        R.die('the shared glossary would lose glosses; nothing written:\n  ' + '\n  '.join(errs))
    return db


# ---------------------------------------------------------------- build
def _title(p, e):
    kd, ke = _kh(p)
    sd, se = SAMHITA[p['samhita']]
    if kd:
        title = f'{WORK_DEV} — {sd} · {kd} {S.to_dev_num(p["chapter"])}'
        read = f'{WORK_READ} — {S.to_iast(sd)} · {S.to_iast(kd)} {p["chapter"]}'
        title_en = f"{WORK_EN} — {se}, {ke} {p['chapter']}: {e['name']}"
    else:
        title = f'{WORK_DEV} — {sd} {S.to_dev_num(p["chapter"])}'
        read = f'{WORK_READ} — {S.to_iast(sd)} {p["chapter"]}'
        title_en = f"{WORK_EN} — {se} {p['chapter']}: {e['name']}"
    part = f"{p['seq']} · {e['name']} ({_unit(p)} {p['chapter']})"
    return title, read, title_en, part


def assemble(p, units, gloss):
    e = established(p)
    db = merge_glosses(p, gloss)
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
             'source': R.work_cfg('shiva-purana')['sourceStatement'].format(
                 where=_where(p), ch=p['chapter'], leaves=e['leaves'])
                 + ((' ' + p['sourceNote']) if p.get('sourceNote') else ''),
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
    errs += missing_broadenings(forms_db(), part_glosses())
    return errs, warns
