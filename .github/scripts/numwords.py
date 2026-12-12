"""Spoken number words for the languages whose texts write numbers as figures or number signs (Zev, 2026-12-09:
"when there is a number, we show clearly how to pronounce the number word in that language").

The rule for every text: a number in the original is a word. Its `say` (the pronunciation line, the popup's
"said" row and what the voice reads) is the number word in that language, never the figure; `num` keeps the
value the figures write; `numNote` says honestly how sure the spoken form is. Where the word is not known at
all (most Hittite numerals), `say` is the conventional reading scholars use and `numNote` says so.

Used by the work hooks (king-list, hittite-laws, kebra-nagast has its own fidel generator) and by
r3lib.words_checks, which refuses a numeral whose spoken form is still a figure."""
import re

DIGIT = re.compile(r'[0-9٠-٩۰-۹०-९፩-፼]')

# --- Sumerian (conventional readings of the number words, after Edzard, Sumerian Grammar 2003 §§ on numerals,
# and Powell's study of the lexical lists). Above 60 the system counts in ĝeš (60), ĝešu (600), šar (3600),
# šaru (36,000), šargal (216,000); a count of a unit is said unit + multiplier (ĝeš min = 120, šar ussu = 28,800).
SUM_UNITS = ['', 'diš', 'min', 'eš', 'limmu', 'ia', 'aš', 'imin', 'ussu', 'ilimmu']
SUM_TENS = ['', 'u', 'niš', 'ušu', 'nimin', 'ninnu']
SUM_BIG = [(216000, 'šargal'), (36000, 'šaru'), (3600, 'šar'), (600, 'ĝešu'), (60, 'ĝeš')]
SUM_NOTE = ('Sumerian number words are known from the scribes\' word lists; how a long number was said aloud '
            'is reconstructed (units first by size, each "unit × count": šar ussu = 3,600 × 8).')


def sumerian(n):
    """Spoken Sumerian for a whole number (e.g. 28800 -> 'šar ussu', 960 -> 'ĝešu ĝeš aš')."""
    if n <= 0:
        return ''
    out = []
    for size, word in SUM_BIG:
        k, n = divmod(n, size)
        if k:
            out.append(word if k == 1 else word + ' ' + sumerian(k))
    t, u = divmod(n, 10)
    if t:
        out.append(SUM_TENS[t])
    if u:
        out.append(SUM_UNITS[u])
    return ' '.join(out)


def speak_sumerian(w):
    """Fill a Sumerian numeral word: say = the number words, num = the value as transliterated, numNote."""
    v = value_of(w.get('reading'))
    if v is None:
        return False
    say = sumerian(v)
    if '…' in (w.get('reading') or ''):
        say += ' …'
    w['say'], w['num'], w['numNote'] = say, w['reading'], SUM_NOTE
    return True


def value_of(text):
    """The number a reading writes ('28,800', '32[5]', '[90]', '201+[…]' -> 201, '½' -> None)."""
    s = re.sub(r'[\[\],\s]', '', text or '')
    m = re.match(r'(\d+)', s)
    return int(m.group(1)) if m else None


# --- Hittite. The scribes wrote numbers as figures; the Hittite words are mostly unknown. Stems that are
# attested (or securely inferred from derivatives) are given, with the honest caveat that the ending needed
# here is not known. Kloekhorst, Etymological Dictionary of the Hittite Inherited Lexicon (2008), s.vv.
HIT_STEMS = {1: ('šia-', 'probable'), 2: ("dā-", "from dān \"secondly\" and dayuga- \"two-year-old\""), 3: ('teri-', 'attested'),
             4: ('meyu-', 'attested'), 7: ('šipta-', 'from šiptamiya "seven-drink"')}


def hittite_note(n):
    st = HIT_STEMS.get(n)
    base = ('The Hittite scribes wrote numbers only as figures, so the Hittite word for most numbers is unknown; '
            'it is read here by its Sumerian name, as Hittitologists read it aloud.')
    if st:
        return base + ' The Hittite stem for %d is known: %s (%s); the ending used here is not.' % (n, st[0], st[1])
    return base


NUM_TOKEN = re.compile(r'(?:^|[\s.\-\[(])[0-9½⅓⅔¼]')   # a figure that starts a token (not the pluta mark of ā3)


def is_number_word(w):
    return (any(isinstance(g, dict) and g.get('role') == 'num' for g in w.get('glyphs', []))
            or bool(NUM_TOKEN.search(w.get('reading') or '')))


def check_story(story):
    """Errors for numeral words whose spoken form is still a figure (r3lib.words_checks calls this)."""
    errs = []
    for k, s in enumerate(story.get('sentences', [])):
        for j, w in enumerate(s.get('words') or []):
            if not isinstance(w, dict) or not is_number_word(w):
                continue
            say = w.get('say')
            if not isinstance(say, str) or not say.strip() or DIGIT.search(say):
                errs.append(f'unit {k} word {j} ({w.get("reading")}): a number must have its spoken number word in '
                            f'`say`, not a figure (.github/scripts/numwords.py)')
        if isinstance(s.get('tr'), str) and DIGIT.search(s['tr']) and any(is_number_word(w) for w in s.get('words') or []):
            errs.append(f'unit {k}: `tr` shows a figure; give the spoken number word')
    return errs


if __name__ == '__main__':
    for n in (1, 6, 12, 30, 360, 960, 1200, 28800, 36000, 43200, 64800, 108000, 241200, 24510, 3195):
        print(n, sumerian(n))


# --- Prakrit (Ardhamāgadhī, the Kalpasūtra). The figures in Jacobi's text are mostly NOT numbers: 2 after a word is
# the scribes' sign "say it again" (or, before ttā, "the absolutive of that verb"), 3 after vā "the three tenses".
# Real numbers (the nine sections of the hymn, the fourteen dreams, the count 16) are the manuscripts' numbering,
# not recited. Cardinals after Pischel, Grammatik der Prakrit-Sprachen (1900) §§ 434–451.
PKT = {1: 'ekka', 2: 'do', 3: 'tiṇṇi', 4: 'cattāri', 5: 'paṃca', 6: 'cha', 7: 'satta', 8: 'aṭṭha', 9: 'nava',
       10: 'dasa', 11: 'ekkārasa', 12: 'bārasa', 13: 'terasa', 14: 'coddasa', 15: 'pannarasa', 16: 'solasa'}
_ABS = re.compile(r"[A-Za-zāīūṛṝḷṃṁṅñṭḍṇśṣḥ’'-]+?ttā\b")
_VERB = re.compile(r"^[A-Za-zāīūṛṃṅñṭḍṇśṣḥ’'-]+(?:ai|ei|ti)$")


def _bare(x):
    return re.sub(r"[^\w’'-]", '', x or '')


def _absolutive(verb, learned):
    """The absolutive a '2 ttā' after `verb` stands for: one the text itself writes out (learned), else the regular
    form (-ai -> -ittā, -ei -> -ettā), flagged as regular."""
    if verb in (learned or {}):
        return learned[verb], False
    if verb.endswith('ai'):
        return verb[:-2] + 'ittā', True
    if verb.endswith('ei'):
        return verb[:-2] + 'ettā', True
    return None, False


def learn_absolutives(units):
    """verb -> absolutive pairs the text writes out (samohaṇai, samohaṇittā; karei, karettā)."""
    out = {}
    words = [_bare(w.get('reading')) for s in units for w in (s.get('words') or [])]
    for k, a in enumerate(words):
        if not a.endswith('ttā') or a[0].isdigit():
            continue
        stem = a[:-4] if a.endswith('ittā') or a.endswith('ettā') else a[:-3]
        for v in reversed(words[max(0, k - 30):k]):
            if _VERB.match(v) and len(stem) >= 3 and v.startswith(stem) and len(v) - len(stem) <= 2:
                out.setdefault(v, a)
                break
    return out


def prakrit_figures(s, prev=None, learned=None):
    """Give every figure in a Kalpasūtra unit its spoken form. Sets word `say`, `num`, `numNote` and the gloss, and
    rewrites the figure in `tr` (⟨…⟩ marks the words the sign stands for). `prev` is the unit before (for a
    '2 ttā' that opens a unit), `learned` verb -> absolutive pairs (learn_absolutives). Returns the figures that
    are still without a spoken form (the build refuses those)."""
    ws = s.get('words') or []
    note = s.get('n') or ''
    figs = [j for j, w in enumerate(ws) if re.fullmatch(r'\d+(?:ttā)?', w.get('reading', ''))]
    if not figs:
        return []
    about = ' '.join(x for x in re.split(r'(?<=[.;])\s+', note) if re.search(r'\dttā|\d ttā|absolutive|writes? it out|stands? for|read ', x))
    absol = [m.group(0) for m in _ABS.finditer(about) if len(m.group(0)) > 5 and not m.group(0)[0].isdigit()]
    abbr = [j for j in figs if ws[j]['reading'].endswith('ttā')
            or (j + 1 < len(ws) and _bare(ws[j + 1]['reading']) in ('ttā', 'tta'))]
    tr = s.get('tr', '')
    pos, missing = 0, []
    for j in figs:
        w = ws[j]
        n = int(re.match(r'\d+', w['reading']).group(0))
        before = _bare(ws[j - 1]['reading']) if j else ''
        if not before and prev and prev.get('words'):
            before = _bare(prev['words'][-1]['reading'])
        say = gloss = None
        bracketed = re.search(r'\[%d\]' % n, tr) is not None
        numbering = (j == 0 and re.match(r'\s*%d\.' % n, tr)) or bracketed or not before
        if j in abbr:
            regular = False
            if len(abbr) == len(absol):
                say = absol[abbr.index(j)]
            elif len(abbr) == 1 and absol:
                say = ' '.join(absol) if 'absolutives' in note else absol[0]
            else:
                say, regular = _absolutive(before, learned)
            gloss = ('not a number: the scribes\' sign for the absolutive (“having …”) of the verb just named, '
                     + before + (': said ' + say if say else '') + (' (the regular form; the text does not write it out here)' if regular else ''))
            if say and before and not regular and learned is not None and len(say.split()) == 1:
                learned.setdefault(before, say)
            pat = r'%d ?tt[aā]' % n
        elif n == 3 and before == 'vā':
            m = re.search(r'read ((?:\S+ vā ?){3})', note)
            if m:
                say = ' '.join(m.group(1).split()[2:])
            elif learned and ('vā3:' + _bare(ws[j - 2]['reading'] if j > 1 else '')) in learned:
                say = learned['vā3:' + _bare(ws[j - 2]['reading'])]
            gloss = 'not a number: the scribes\' sign for “and the other two tenses”' + (': said ' + say if say else '')
            pat = r'\b3\b'
        elif n == 3 and before == 'samaṇe':      # Kalpasūtra §129 (2026-12-09): 'samaṇe 3' = samaṇe bhagavaṃ Mahāvīre
            say = 'bhagavaṃ Mahāvīre'
            gloss = 'not a number: the scribes\' sign for the rest of the title, “samaṇe bhagavaṃ Mahāvīre” (said: bhagavaṃ Mahāvīre)'
            pat = r'\b3\b'
        elif n == 2 and not numbering:
            say = before
            gloss = 'not a number: the scribes\' sign that the word before is said twice (' + before + ' ' + before + ')'
            pat = r'\b2\b'
        else:
            say = PKT.get(n)
            gloss = (f'{n}: the manuscripts\' numbering (a section, a dream or a count), not part of the recited text; '
                     f'the number in Prakrit is {say}') if say else f'{n}: the manuscripts\' numbering, not recited'
            pat = r'\b%d\b' % n
        if not say:
            missing.append(w['reading'])
            continue
        w['say'], w['num'] = say, w['reading']
        w['numNote'] = gloss
        w['morph'] = [{'lemma': w['reading'], 'gloss': gloss, 'g': [0]}]
        m = re.compile(pat).search(tr, pos)
        if m:
            rep = say if gloss[0].isdigit() else '⟨%s⟩' % say
            tr = tr[:m.start()] + rep + tr[m.end():]
            pos = m.start() + len(rep)
    s['tr'] = tr
    return missing


def learn_tenses(units):
    """'vā3:<verb>' -> the other two tenses, from the notes that write them out."""
    out = {}
    for s in units:
        for m in re.finditer(r'read ((?:\S+ vā ?){3})', s.get('n') or ''):
            x = m.group(1).split()
            out['vā3:' + x[0]] = ' '.join(x[2:])
    return out
