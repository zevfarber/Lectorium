"""Chunhyang (열여츈향슈졀가, Jeonju 84-leaf woodblock) — work hooks for .github/pipeline/run3/r3.py
(set up 2026-12-06, after the pilot chunhyang-001 of 2026-11-22; Zev chose it for Run 3 that day, after the
Kalpasūtra).

Scan-based, two firings a part: ACTION establish (the printed Hangul read from the page images, words divided
editorially, written as paragraphs), then ACTION draft (units in the pilot's layout: t, mt, say, l, i, n; the
romanization line and the word clips' modern forms are made by the build).

Files
  source/pages/NNNN-R.jpg / NNNN-L.jpg  the text block of the right / left page of scan image NNNN (University
                                        of Tokyo IIIF, L174842), 1600 px wide
  source/established/<id>.json          the established text of a part (written in the establish firing)
  source/forms.json                     every printed form glossed so far: {form: "modern (漢字) — meaning"}
  drafts/<id>/units.json                the drafter's units
  drafts/<id>/gloss.json                the glosser's entries for novel forms (+ "__broaden__")

Old letters may be written directly (conjoining jamo) or in the shorthand {X}: X is a modern syllable whose ㅏ
stands for ㆍ and whose ㅐ stands for ㆎ — {하} = ᄒᆞ, {해} = ᄒᆡ, {생} = ᄉᆡᆼ, {때} = ᄯᆡ. The build expands it.
"""
import json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'run3'))
sys.path.insert(0, HERE)
import r3lib as R
from romanize import romanize

WORK = 'chunhyang'
EST = os.path.join(HERE, 'source', 'established')
FORMS = os.path.join(HERE, 'source', 'forms.json')
PAGES = os.path.join(HERE, 'source', 'pages')
PILOT = os.path.join(R.ROOT, 'chunhyang-001.json')
HANGUL = "ᄀ-ᇿㄱ-ㆎ〻ꥠ-꥿가-힣ힰ-퟿"
WORD_RE = re.compile("[A-Za-z" + HANGUL + "]+")       # reader.html's WORD_RE, Hangul part
TEXT_OK = re.compile("^[" + HANGUL + r" \n]+$")

# ---------------------------------------------------------------- old letters
_L = ['ᄀ', 'ᄁ', 'ᄂ', 'ᄃ', 'ᄄ', 'ᄅ', 'ᄆ', 'ᄇ', 'ᄈ', 'ᄉ', 'ᄊ', 'ᄋ', 'ᄌ', 'ᄍ', 'ᄎ', 'ᄏ', 'ᄐ', 'ᄑ', 'ᄒ']
_T = [''] + [chr(c) for c in range(0x11A8, 0x11C3)]
# the print's doubled consonants are ㅅ-clusters: ㅺ ㅼ ㅽ ㅆ ㅾ — modern ㄲ ㄸ ㅃ ㅉ in the shorthand mean those
_SCLUSTER = {'ᄁ': 'ᄭ', 'ᄄ': 'ᄯ', 'ᄈ': 'ᄲ', 'ᄍ': 'ᄶ'}


def _old(m):
    s = m.group(1)
    if len(s) != 1 or not ('가' <= s <= '힣'):
        raise ValueError(f'shorthand {{{s}}} must hold one modern syllable')
    k = ord(s) - 0xAC00
    l, v, t = k // 588, (k % 588) // 28, k % 28
    vow = {0: 'ᆞ', 1: 'ᆡ'}.get(v)            # ㅏ → ㆍ, ㅐ → ㆎ
    if vow is None:
        raise ValueError(f'shorthand {{{s}}}: its vowel must be ㅏ (for ㆍ) or ㅐ (for ㆎ)')
    return _SCLUSTER.get(_L[l], _L[l]) + vow + _T[t]


def ex(s):
    """Expand the {X} shorthand; NFC (old-letter syllables stay as conjoining jamo)."""
    s = re.sub(r'\{([^{}]*)\}', _old, s or '')
    return unicodedata.normalize('NFC', s)


def words(t):
    return WORD_RE.findall(ex(t))


# ---------------------------------------------------------------- established text
def est_path(p):
    return os.path.join(EST, p['id'] + '.json')


def established(p):
    if not os.path.exists(est_path(p)):
        return None
    e = R.jload(est_path(p))
    e = dict(e)
    e['paras'] = [ex(x) for x in e.get('paras', [])]
    return e


def slice_source(p):
    e = established(p)
    return None if e is None else json.dumps(e['paras'], ensure_ascii=False)


def previous(p):
    parts = R.parts_doc(WORK)['parts']
    k = [q['id'] for q in parts].index(p['id'])
    return parts[k - 1] if k > 0 else None


def last_words(p, n=4):
    """The last n printed words of the part before p (the pilot for the first part)."""
    q = previous(p)
    if q is None:
        ws = [w for s in R.jload(PILOT)['sentences'] for w in WORD_RE.findall(s['t'])]
    else:
        e = established(q)
        if e is None:
            return None
        ws = [w for x in e['paras'] for w in WORD_RE.findall(x)]
    return ws[-n:]


def check_established(p):
    errs = []
    if not os.path.exists(est_path(p)):
        return [f'{est_path(p)} is missing']
    try:
        e = established(p)
    except ValueError as x:
        return [str(x)]
    for k in ('name', 'leaves', 'paras', 'after'):
        if not e.get(k):
            errs.append(f'missing {k}')
    lw = last_words(p)
    if lw is None:
        errs.append('the previous part is not established yet')
    elif [ex(w) for w in e.get('after', [])] != lw:
        errs.append(f'"after" must be the last four words of the previous part, {lw}')
    for n, t in enumerate(e.get('paras', [])):
        if not t.strip():
            errs.append(f'paragraph {n}: empty')
        elif not TEXT_OK.match(t):
            bad = sorted(set(ch for ch in t if not TEXT_OK.match(ch)))
            errs.append(f'paragraph {n}: characters that are not Hangul ({bad}) — no punctuation, no figures, '
                        f'no Chinese characters (the print has none in the text)')
        else:
            # a run of three or more marks passes only if the reader confirmed that word on the image ("marksChecked")
            for w in re.findall(r'\S*[가-힣]〻〻〻+\S*', t):
                if w not in e.get('marksChecked', []):
                    errs.append(f'paragraph {n}: three repeat marks in a row ({w}) — check the reading; if the '
                                f'print has them, list the word in "marksChecked"')
    nw = sum(len(words(x)) for x in e.get('paras', []))
    if nw and nw < 60 and p['id'] != R.parts_doc(WORK)['parts'][-1]['id']:
        errs.append(f'only {nw} words for four pages — a page is missing?')
    return errs


# ---------------------------------------------------------------- forms
def forms_db():
    return R.jload(FORMS) if os.path.exists(FORMS) else {}


def forms(p):
    db = forms_db()
    seen, novel, known = set(), [], {}
    for x in established(p)['paras']:
        for w in WORD_RE.findall(x):
            if w in seen:
                continue
            seen.add(w)
            if w in db:
                known[w] = db[w]
            else:
                novel.append(w)
    return novel, known


# ---------------------------------------------------------------- packets
def _pages(p):
    return ', '.join(f'source/pages/{x}.jpg' for x in p['images'])


def establish_packet(p):
    lw = last_words(p)
    last = p['id'] == R.parts_doc(WORK)['parts'][-1]['id']
    return f"""# Establish — {p['id']} (scan images {', '.join(p['images'])})

The part opens with the word after **{' '.join(lw or ['(previous part not established)'])}** (the last words of the
previous part; they stand near the start of {p['images'][0]}). It runs to the end of the sentence that is open at the
foot of the last column of {p['images'][-1]}{' (the end of the book)' if last else ''}: if that sentence runs on,
follow it onto the next page ({'none' if last else 'the page after ' + p['images'][-1] + ': after an R page comes the L of the same image, after an L page the R of the next image'}) and stop where it ends
(a sentence ends at a final verb ending: -다, -라, -지, -냐, -고나, -로다, -더라…; when in doubt, at the end of a
speech or of the narrator's sentence that closes a scene).

## Inputs
- Page images: {_pages(p)}. Each is the text block of one printed page (right page R, left page L of a scan image),
  about 10 columns, read top to bottom, columns right to left. The next page after NNNN-R is NNNN-L, then the R of
  the next image. Look at each page whole first, then in strips:
  `python3 strip.py <page> <k>` writes /tmp/strip-<page>-<k>.png, the k-th of four vertical strips counted from
  the right (k = 1…4), enlarged; read every strip. The image is the authority for every letter.
- The pilot, chunhyang-001.json, and the parts already established (source/established/) are the model of
  spelling and word division; notes.md "Text" has the rules.

## What to write
source/established/{p['id']}.json:
{{"name": "<a short English name for what happens in the part, e.g. 'Mongnyong sees Chunhyang on the swing'>",
  "leaves": "<the leaves it covers, from the leaf numbers in the page margins, e.g. 2a–4a; in volume 2 'II 3b–5a'>",
  "after": {json.dumps(lw, ensure_ascii=False)},
  "paras": ["<printed text, words divided by single spaces>", "<next paragraph>", …]}}
- Spelling exactly as printed. ㆍ and ㆎ syllables: write the shorthand {{X}} — X is a modern syllable whose ㅏ stands
  for ㆍ, whose ㅐ for ㆎ ({{하}} = ᄒᆞ, {{해}} = ᄒᆡ, {{생}} = ᄉᆡᆼ, {{때}} = ᄯᆡ, {{깨}} = ᄭᆡ), or conjoining
  jamo directly. Where the woodcut hides the dot, read the edition's regular spelling (notes.md lists them).
- 〻 (U+303B) for the print's repeat mark, inside the word it doubles (계〻승〻{{하}}사).
- No punctuation, figures or Chinese characters: the print has none. Drop the margin matter (춘향上 / 춘향下, leaf
  numbers, the fish-tail marks), and the title line at the start of volume 2 (log that you dropped it).
- Word division by modern spacing, as in the pilot; a paragraph break where a new scene, speech or song begins
  (the print has none — they are editorial, keep them sparing, every 5–15 sentences).
- A syllable you cannot make out after enlarging: write your best reading and list it in
  drafts/{p['id']}/establish-log.md as unsure. Never fill a gap from memory or from a modern edition of the tale.

## Then
`python3 ../run3/r3.py pin chunhyang {p['id']}` — it checks the letters, the join with the previous part, and the
length. Copy the name into the part's "name" in parts.json. Log decisions and unsure readings in
drafts/{p['id']}/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
"""


def packet(p):
    e = established(p)
    novel, known = forms(p)
    lines = [f"# Draft packet — {p['id']}: {e['name']} (leaves {e['leaves']})", '',
             'Model of shape and register: chunhyang-001.json (the pilot). Conventions: notes.md.',
             f'{len(novel)} novel printed forms (novel-forms.json), {len(known)} known (known-forms.json — reuse them).', '',
             '## The established text (cut each unit\'s t from it by script; never retype)', '']
    for x in e['paras']:
        lines += [x, '']
    lines += ['## units.json', '',
              '{"names": ["<modern-Hangul stems of the proper names in this part, e.g. 춘향, 이도령, 남원>"],',
              ' "sentences": [{"p": true (first unit of each paragraph above),',
              '                "t": "<an exact stretch of the paragraph, its words in order>",',
              '                "mt": ["<modern spelling of each printed word, one per word of t>"],',
              '                "say": "<the mt words with modern punctuation: what the voice reads>",',
              '                "l": "<literal>", "i": "<idiomatic, when it differs>", "n": "<note>"}]}',
              'Units tile the paragraphs in order with nothing left over and never cross from one paragraph into the next.',
              'A unit is a sentence or a clause chain of reading size (the pilot: 5–20 words). The build checks that say has',
              'exactly the mt words, in order, with only punctuation added.', '',
              '## gloss.json (glosser, Sonnet)', '',
              '{"<printed form, exactly as in novel-forms.json>": "<modern form (漢字 for Sino-Korean) — meaning (how it is built)>",',
              ' "__broaden__": {"<known form>": "<added sense, appended after \' · \'>"}}',
              'One entry per novel form, in the pilot\'s style (chunhyang-001.json "glossary"): give the modern word, the',
              'characters of Sino-Korean words, the endings with what they do, and say "printed X" where the print\'s',
              'spelling differs from the modern one beyond ㆍ.']
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- build
def assemble(p, units, gloss):
    e = established(p)
    db = dict(forms_db())
    gl = {ex(k): v for k, v in gloss.items() if k != '__broaden__'}
    for k, v in (gloss.get('__broaden__') or {}).items():
        k = ex(k)
        if k in db and v not in db[k]:
            db[k] = db[k] + ' · ' + v.strip()
    for k, v in gl.items():
        db[k] = ex(v).strip()
    names = [ex(x) for x in units.get('names', [])]
    paras = [WORD_RE.findall(x) for x in e['paras']]
    pi, wi, sentences, glossary, word_say, say_names = 0, 0, [], {}, {}, []
    for ui, u in enumerate(units.get('sentences', [])):
        t = ex(u['t']).strip()
        want = t.split()
        if WORD_RE.findall(t) != want:
            R.die(f'unit {ui}: t has characters that are not words: {t!r}')
        if pi >= len(paras):
            R.die(f'unit {ui}: the established text is used up')
        ws = paras[pi]
        if ws[wi:wi + len(want)] != want:
            R.die(f'unit {ui}: its t is not the next stretch of paragraph {pi}; expected to start '
                  f'{" ".join(ws[wi:wi + 4])!r}')
        mt = [ex(x) for x in u.get('mt', [])]
        say = ex(u.get('say', '')).strip()
        if len(mt) != len(want):
            R.die(f'unit {ui}: mt has {len(mt)} words, t has {len(want)}')
        if WORD_RE.findall(say) != mt or any(len(WORD_RE.findall(x)) != 1 for x in mt):
            R.die(f'unit {ui}: say must be exactly the mt words (one word each), with punctuation only added')
        for a, b in zip(want, mt):
            if a not in db:
                R.die(f'unit {ui}: no gloss for {a!r} (novel form missing from gloss.json)')
            glossary[a] = db[a]
            if a != b:
                word_say.setdefault(a, b)
            if any(b.startswith(n) for n in names) and b not in say_names:
                say_names.append(b)
        s = {'t': t, 'tr': romanize(say, names), 'mt': mt, 'say': say, 'l': (u.get('l') or '').strip()}
        for f in ('i', 'n'):
            if (u.get(f) or '').strip():
                s[f] = ex(u[f]).strip()
        if wi == 0:
            s = {'p': True, **s}
        sentences.append(s)
        wi += len(want)
        if wi == len(ws):
            pi, wi = pi + 1, 0
    if pi != len(paras):
        R.die(f'the units stop before the end of the text (paragraph {pi} of {len(paras)})')
    pilot = R.jload(PILOT)
    story = {'id': p['id'], 'title': pilot['title'], 'titleRead': pilot['titleRead'],
             'titleEn': f"Chunhyang — {p['seq']}: {e['name']}",
             'work': pilot['work'], 'workEn': pilot['workEn'],
             'part': f"{p['seq']} · {e['name']} (leaves {e['leaves']})",
             'language': 'Korean', 'langCode': 'ko-KR', 'script': 'hangul', 'trStyle': 'line', 'trShown': True,
             'source': R.work_cfg(WORK)['sourceStatement'].format(leaves=e['leaves']),
             'wordClips': True, 'wordSay': dict(sorted(word_say.items())), 'sayNames': say_names,
             'sentences': sentences, 'glossary': dict(sorted(glossary.items()))}
    return story, {FORMS: dict(sorted(db.items()))}


def validate(p, story):
    errs, warns = [], []
    seen = {}
    for k, s in enumerate(story['sentences']):
        tw = s['t'].split()
        if len(tw) != len(s.get('mt', [])):
            errs.append(f'unit {k}: mt does not match t word for word')
        if WORD_RE.findall(s.get('say', '')) != s.get('mt'):
            errs.append(f'unit {k}: say words differ from mt')
        for a, b in zip(tw, s.get('mt', [])):
            if a not in story['glossary']:
                errs.append(f'unit {k}: {a} has no glossary entry')
            if seen.setdefault(a, b) != b:
                warns.append(f'unit {k}: {a} has two modern forms in this part ({seen[a]} / {b}) — fine if the sense '
                             f'differs; its word clip uses the first')
        if len(tw) > 30:
            warns.append(f'unit {k}: {len(tw)} words — long for one unit')
    used = {w for s in story['sentences'] for w in s['t'].split()}
    extra = sorted(set(story['glossary']) - used)
    if extra:
        errs.append(f'glossary entries for words not in the text: {extra[:10]}')
    return errs, warns
