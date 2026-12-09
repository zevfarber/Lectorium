#!/usr/bin/env python3
"""Hittite Laws builder (pilot, 2026-12-08).

    python3 build.py <part-id>      drafts/<id>/units.json -> /<id>.json (story), checks, manifest entry

A unit in units.json: {ln, line, p?, l, i?, n?, words: [{r, say, m: [[lemma, gloss], ...], xr?}]}
`r` is the transliteration in this work's notation (conventions.md):
  hittite syllables lowercase, hyphen-joined          ták-ku, ku-iš-ki
  Sumerogram CAPS, dots inside one word-sign          SAG.DU, KÙ.BABBAR, LÚ-an  (-an = Hittite ending, comp)
  Akkadogram CAPS between < >                         <I-NA>, <EL-LUM>, ŠU-<ŠU>
  determinative CAPS in braces                        {URU}Ḫa-at-ti, {LÚ}DAM.GÀR
  numbers                                             1, 20
  restored signs in [ ]                               [ták]-ku
The cuneiform is never typed: each value is looked up in VALUES below (value -> key in signs-cuneiform.json),
and the glyph comes from that file. The words' `xr` (word-sign cross-references) is completed here: the
Akkadian reading given in xr.akk is looked up in the published Laws of Hammurabi, and the first unit where
that lemma occurs becomes xr.hmb = {id, ln}.
"""
import glob, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
import numwords as NW

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
WORK = json.load(open(os.path.join(HERE, 'work.json'), encoding='utf-8'))

# value -> sign key (signs-cuneiform.json). Hittite values with modern indices.
VALUES = {
 # syllables
 'a': 'A', 'ap': 'AB', 'aḫ': 'AH', 'al': 'AL', 'an': 'AN', 'ar': 'AR', 'aš': 'ASH', 'at': 'AD', 'az': 'AZ',
 'da': 'DA', 'du': 'DU', 'e': 'E', 'eš': 'ESH', 'ḫa': 'HA', 'ḫi': 'HI', 'ḫu': 'HU', 'i': 'I', 'ia': 'IA',
 'ik': 'IG', 'in': 'IN', 'ir': 'IR', 'iš': 'ISH', 'it': 'A2', 'iz': 'GISH', 'ka': 'KA', 'kán': 'GAN2', 'en': 'EN', 'gi': 'GI', 'šar': 'SAR', 'pát': 'BAD', 'ak': 'AK', 'ir': 'IR',
 'kar': 'KAR', 'ki': 'KI', 'kir': 'GIR2', 'ku': 'KU', 'la': 'LA', 'lu': 'LU', 'le': 'LI', 'li': 'LI', 'ma': 'MA',
 'me': 'ME', 'mi': 'MI', 'na': 'NA', 'ni': 'NI', 'nu': 'NU', 'pa': 'PA', 'pár': 'BAR', 'pé': 'BI', 'pí': 'BI',
 'pu': 'BU', 'ra': 'RA', 'ri': 'RI', 'tal': 'RI', 'ru': 'RU', 'ša': 'SHA', 'še': 'SHE', 'ši': 'IGI',
 'šu': 'SHU', 'ta': 'TA', 'ták': 'DAG', 'tar': 'TAR', 'ti': 'TI', 'tu': 'TU', 'u': 'U', 'ú': 'U2', 'ug': 'UG',
 'uḫ': 'UH', 'uk': 'UG', 'ul': 'UL', 'um': 'UM', 'un': 'UN', 'ur': 'UR', 'uz': 'UZ3', 'uš': 'USH', 'ut': 'UD',
 'wa': 'PI', 'wi': 'PI', 'za': 'ZA', 'zi': 'ZI', 'ku₄': 'KU4', 'ták': 'DAG',
 # word-signs (Sumerian and Akkadian values)
 'A': 'A', 'ŠÀ': 'SHA3', 'É': 'E2', 'GAL': 'GAL', 'LIM': 'IGI', 'LÚ': 'LU2', 'MUNUS': 'SAL', 'ÌR': 'ARAD',
  'SAG': 'SAG', 'DU': 'DU', 'KÙ': 'KU3', 'BABBAR': 'UD', 'MA': 'MA', 'NA': 'NA',
 'GÍN': 'GIN2', 'DAM': 'DAM', 'GÀR': 'GAR3', 'URU': 'URU', 'KUR': 'KUR', 'LUGAL': 'LUGAL', 'ŠU': 'SHU',
 'ZU': 'ZU', 'I': 'I', 'EL': 'EL', 'LUM': 'LUM', 'LAM': 'LAM', 'Ù': 'U3', 'ŠA': 'SHA', 'KA': 'KA',
 'ZU₉': 'KAxUD', 'GÌR': 'GIR3', 'GIŠ': 'GISH', 'UN': 'UN', 'U₁₉': 'URU', 'ME': 'ME', 'U': 'U',
 'ŠÚ': 'SHU2', 'ŠE': 'SHE', 'D': 'AN', 'ME': 'ME', 'LU': 'LU',
 # added 2026-12-09 (§10 onwards)
 'SIG₅': 'IGIDIB', 'KIR₄': 'KAxKAK', 'QA': 'SILA3', 'AS': 'AZ', 'SÚ': 'ZU', 'GEŠTU': 'PI', 'ITU': 'ITI',
 'KAM': 'KAM', 'kal': 'KAL', 'LI': 'LI',
}
VALUES.update({'ba': 'BA', 'bi': 'BI', 'be': 'BI', 'pe': 'BI', 'bu': 'BU', 'da': 'DA', 'de': 'DI', 'di': 'DI', 'du': 'DU', 'ga': 'GA', 'ge': 'KI', 'gi': 'GI', 'gu': 'GU', 'ḫe': 'HI', 'ke': 'KI', 'le': 'LI', 'lu': 'LU', 'mu': 'MU', 'ne': 'NE', 're': 'RI', 'ru': 'RU', 'še': 'SHE', 'te': 'TE', 'ti': 'TI', 'tu': 'TU', 'ze': 'ZI', 'zu': 'ZU', 'su': 'SU', 'sa': 'SA', 'si': 'SI', 'we': 'PI', 'wu': 'PI', 'ia': 'IA', 'eḫ': 'AH', 'iḫ': 'AH', 'ak': 'AK', 'ek': 'IG', 'ik': 'IG', 'uk': 'UG', 'el': 'EL', 'il': 'IL', 'am': 'AM', 'em': 'IM', 'im': 'IM', 'ab': 'AB', 'ep': 'IB', 'ip': 'IB', 'ib': 'IB', 'up': 'UB', 'ub': 'UB', 'er': 'IR', 'ad': 'AD', 'et': 'A2', 'id': 'A2', 'ud': 'UD', 'ez': 'GISH', 'is': 'GISH', 'es': 'GISH', 'az': 'AZ', 'as': 'AZ', 'kal': 'KAL', 'gal': 'GAL', 'ḫar': 'HAR', 'ḫal': 'HAL', 'mar': 'MAR', 'nam': 'NAM', 'tim': 'TIM', 'kur': 'KUR', 'pal': 'BAL', 'šal': 'SAL', 'lam': 'LAM', 'lum': 'LUM', 'maš': 'MASH', 'tág': 'TAG', 'zum': 'ZUM', 'gul': 'GUL', 'kul': 'KUL', 'dim': 'DIM', 'kiš': 'KISH', 'pur': 'BUR', 'tal': 'RI', 'šir': 'SHIR', 'ḫur': 'HAR', 'mur': 'HAR', 'tar': 'TAR', 'ták': 'DAG', 'pír': 'UD', 'tan': 'KAL', 'dan': 'KAL', 'šum': 'TAG', 'par': 'BAR', 'pár': 'BAR', 'kap': 'KAB', 'gab': 'GABA', 'uš': 'USH', 'eš': 'ESH', 'iš': 'ISH', 'aš': 'ASH'})


COMPOUND = {'AGRIG': [('IGI', 'AGRIG'), ('DUB', '')], 'PA₅': [('PAP', 'PA₅'), ('E', '')], 'GÉME': [('SAL', 'GÉME'), ('KUR', '')], 'ÍD': [('A', 'ÍD'), ('ENGUR', '')], 'MEŠ': [('ME', 'MEŠ'), ('ESH', '')], 'SIPA': [('PA', 'SIPA'), ('LU', '')]}
for _k, _v in list(VALUES.items()):          # Akkadograms are written in capitals: IŠ-TU, A-NA
    VALUES.setdefault(_k.upper(), _v)
VALUES.update({'ANŠE': 'ANSHE', 'MAḪ': 'MAH', 'ḪI': 'HI', 'SÍG': 'SIK2', 'GÀR': 'GAR3', 'APIN': 'APIN', 'LAL': 'LAL', 'UDU': 'LU', 'dàr': 'DAR', 'GU₄': 'GUD', 'KUN': 'KUN', 'KUD': 'TAR', 'NÍ': 'IM', 'NÍG': 'GAR', 'NINDA': 'GAR', 'BE': 'BAD', 'EL': 'EL', 'BI': 'BI', 'TE': 'TE', 'BAR': 'BAR', 'bar': 'BAR', 'ig': 'IG', 'IG': 'IG', 'eg': 'IG', 'ag': 'AK', 'TUKUL': 'KU', 'NITA': 'USH', 'IGI': 'IGI', 'DUB': 'DUB', 'RU': 'RU', 'NAM': 'NAM', 'UTÚL': 'KAM', 'DUG': 'DUG', 'DUMU': 'TUR', 'TAM': 'UD', 'TIM': 'TIM', 'DAM': 'DAM', 'túḫ': 'TUG2', 'AM': 'AM', 'GÁL': 'IG', 'SIR': 'BU', 'KUŠ': 'SU', 'EGIR': 'EGIR', 'MU': 'MU', 'NU': 'NU'})
VALUES.update({'ÁB': 'AB2', 'AL': 'AL', 'MÁŠ': 'MASH', 'GAL': 'GAL', 'GÌR': 'GIR3', 'NUN': 'NUN', 'NA': 'NA', 'SI': 'SI', 'GI': 'GI', 'ÚŠ': 'BAD', 'DINGIR': 'AN', 'BA': 'BA', 'UR': 'UR', 'WA': 'PI', 'ZU': 'ZU', 'LIM': 'IGI'})
VALUES.update({'ŠAḪ': 'SHUBUR', 'LÀL': 'LAL3', 'NIM': 'NIM', 'UR': 'UR', 'GI₇': 'KU', 'KIRI₆': 'SAR', 'UZU': 'UZU', 'Ì': 'NI', 'MA': 'MA', 'PA': 'PA', 'ŠE': 'SHE', 'TUR': 'TUR', 'KAR': 'KAR', 'UD': 'UD', 'MUL': 'MUL', 'ÌR': 'ARAD', 'LUM': 'LUM', 'LAM': 'LAM', 'ŠA': 'SHA', 'I': 'I', 'LÌB': 'SHA3', 'BU': 'BU', 'ÚT': 'UD', 'TA': 'TA', 'UM': 'UM', 'É': 'E2', 'KAM': 'KAM', 'kam': 'KAM'})
VALUES.update({'ARAḪ': 'ARAH', 'IN': 'IN', 'DA': 'DA'})
VALUES.update({'LÁ': 'LAL', 'URUDU': 'URUDA', 'KA': 'KA', 'KI': 'KI', 'kat': 'GAD', 'gad': 'GAD', 'ṢI': 'ZI', 'IM': 'IM', 'TUM': 'TUM', 'BI': 'BI'})
VALUES.update({'NUMUN': 'KUL', 'GÚ': 'GU2', 'GAG': 'KAK', 'GEŠTIN': 'GESHTIN', 'ḫar': 'HAR', 'SAG': 'SAG', 'APIN': 'APIN'})
VALUES.update({'d': 'AN', 'UTU': 'UD', 'MUŠ': 'MUSH', 'DUGUD': 'DUGUD', 'ZAG': 'ZAG', 'ŠUM': 'TAG', 'PU': 'BU', 'UḪ': 'UH', 'DI': 'DI', 'IN': 'IN', 'AK': 'AK', 'SÚ': 'ZU', 'UTÚL': 'KAM', 'DU': 'DU'})
VALUES.update({'dam': 'DAM', 'AMAR': 'AMAR', 'ÚZ': 'UZ3', 'SILA₄': 'SILA4', 'MUŠEN': 'HU', 'DÙ': 'KAK', 'ŠI': 'IGI', 'LI': 'LI', 'NU': 'NU', 'GAL': 'GAL'})
VALUES.update({'IKU': 'GAN2', 'GA': 'GA', 'KIN': 'KIN', 'AG': 'AK', 'DÙG': 'HI', 'ŠEŠ': 'SHESH', 'NIN': 'NIN', 'KID': 'KID', 'ḪUR': 'HAR', 'KÁ': 'KA2', 'SANGA': 'SHID', 'pu': 'BU', 'ḪA': 'HA', 'LA': 'LA', 'AT': 'AD', 'ḪU': 'HU', 'ḪI': 'HI', 'NU': 'NU', 'TI': 'TI', 'IA': 'IA', 'ZA': 'ZA', 'ŠU': 'SHU'})
VALUES.update({'túl': 'DU6', 'SIMUG': 'SIMUG', 'AŠGAB': 'ASHGAB', 'BAḪAR': 'BAHAR2', 'NAGAR': 'NAGAR', 'TÚG': 'TUG2', 'UŠ': 'USH', 'BAR': 'BAR', 'MI': 'MI', 'AN': 'AN', 'BU': 'BU', 'Ú': 'U2', 'TIM': 'TIM', 'ḪAR': 'HAR', 'KID': 'KID', 'GÉME': 'GEME', 'ZA': 'ZA', 'TUM': 'TUM'})



def speak_hittite_number(ww):
    """A word with number signs (2026-12-09): `say` never shows a figure (UD.1.KAM is said UD diš KAM), `num` keeps
    the value, `numNote` says honestly that the Hittite word is unknown (or gives the known stem)."""
    if not any(g.get('role') == 'num' for g in ww['glyphs']):
        return
    if NW.DIGIT.search(ww['say']):
        ww['say'] = re.sub(r'\s+', ' ', re.sub(r'\.?(\d+)\.?', lambda m: ' ' + NW.sumerian(int(m.group(1))) + ' ', ww['say'])).strip()
    r = re.sub(r'[\[\]]', '', ww['reading'])
    m = re.search(r'(\d+)(?:\s*ME)?', r)
    if m:
        v = int(m.group(1)) * (100 if re.search(r'\d\s*ME', r) else 1)
        ww['num'] = str(v)
        ww['numNote'] = NW.hittite_note(v)
    elif '½' in r:
        ww['num'] = '½'
        ww['numNote'] = ('One half, written with the sign for “half”; read by its Akkadian name mišlu, as '
                         'Hittitologists do (the Hittite word for “half” is not known for certain).')

def die(*a):
    print('REFUSED:', *a); sys.exit(1)

def signs():
    return json.load(open(os.path.join(ROOT, 'signs-cuneiform.json'), encoding='utf-8'))['signs']

TOK = re.compile(r'(\{[^}]+\})|(<[^>]+>)|([^\-\.\s{}<>]+)|([\-\.])')

BR = {'open': False}

def _rest(tok):
    """True if any part of tok lies inside [ ] (the state carries across tokens and words of a unit)."""
    inside = BR['open']
    for ch in tok:
        if ch == '[': BR['open'] = True; inside = True
        elif ch == ']': BR['open'] = False
    return inside or BR['open']

def parse(r, S, where):
    """transliteration -> glyph list"""
    glyphs = []
    pos = 0
    for m in TOK.finditer(r):
        det, akk, tok, sep = m.groups()
        if sep:
            continue
        if det:
            _rest(det)
            name = det[1:-1].replace('[', '').replace(']', '')
            for v in re.split(r'\.', name):
                if v in COMPOUND:
                    for k2, t2 in COMPOUND[v]:
                        glyphs.append({'sign': k2, 'role': 'det', 'tr': t2})
                    continue
                key = VALUES.get(v)
                if not key: die(where, 'no sign for determinative', v)
                glyphs.append({'sign': key, 'role': 'det', 'tr': v})
            continue
        if akk:
            for v in re.split(r'[\-\.]', akk[1:-1]):
                rest = _rest(v)
                v2 = v.replace('[', '').replace(']', '')
                key = VALUES.get(v2)
                if not key: die(where, 'no sign for Akkadogram value', v2)
                g = {'sign': key, 'role': 'log', 'lg': 'akk', 'tr': v2}
                if rest: g['rest'] = True
                glyphs.append(g)
            continue
        rest = _rest(tok)
        v = tok.replace('[', '').replace(']', '')
        if not v:
            continue
        if v == '½':                       # one half: the sign MAŠ
            g = {'sign': 'MASH', 'role': 'num', 'tr': '½'}
            if rest: g['rest'] = True
            glyphs.append(g); continue
        if re.fullmatch(r'\d+', v):
            n = int(v)
            if not 1 <= n <= 59: die(where, 'number', n, 'outside 1-59')
            TENS = {1: ('U', None), 2: ('U', 'CUNEIFORM SIGN U U'), 3: ('ESH', None),
                    4: ('U', 'CUNEIFORM NUMERIC SIGN FOUR U'), 5: ('U', 'CUNEIFORM NUMERIC SIGN FIVE U')}
            ONES = {1: ('DISH', None), 2: ('MIN', None)}
            for k_, nm in ((3, 'THREE'), (4, 'FOUR'), (5, 'FIVE'), (6, 'SIX'), (7, 'SEVEN'), (8, 'EIGHT'), (9, 'NINE')):
                ONES[k_] = ('DISH', 'CUNEIFORM NUMERIC SIGN %s DISH' % nm)
            parts_ = ([TENS[n // 10]] if n >= 10 else []) + ([ONES[n % 10]] if n % 10 else [])
            for pi_, (k, u) in enumerate(parts_):
                g = {'sign': k, 'role': 'num', 'tr': v if pi_ == 0 else ''}
                if u: g['u'] = u
                if rest: g['rest'] = True
                glyphs.append(g)
            continue
        if v == 'ME' and glyphs and glyphs[-1]['role'] == 'num':   # 1 ME = one hundred
            glyphs.append({'sign': 'ME', 'role': 'num', 'tr': 'ME', **({'rest': True} if rest else {})}); continue
        if v in COMPOUND:    # one word-sign written with two signs (GÉME = MUNUS.KUR, ÍD = A.ENGUR)
            for k_, (key_, tr_) in enumerate(COMPOUND[v]):
                g = {'sign': key_, 'role': 'log', 'lg': 'sum', 'tr': tr_}
                if rest: g['rest'] = True
                glyphs.append(g)
            continue
        key = VALUES.get(v)
        if not key and not v.isupper():       # a proper name's capital: Ḫa-at-ti
            key = VALUES.get(v[0].lower() + v[1:])
        if not key: die(where, 'no sign for value', repr(v))
        if v.isupper() or v in ('Ù',):
            g = {'sign': key, 'role': 'log', 'lg': 'sum', 'tr': v}
        else:
            g = {'sign': key, 'role': 'phon', 'tr': v}
        if rest: g['rest'] = True
        glyphs.append(g)
    # Hittite endings written after a word-sign: phonetic complements
    seen_log = False
    for g in glyphs:
        if g['role'] == 'log': seen_log = True
        elif g['role'] == 'phon' and seen_log: g['role'] = 'comp'
    return glyphs

def fill(g, S, where):
    key = g['sign']
    if key not in S: die(where, 'sign', key, 'not in signs-cuneiform.json — add it with run3/signs.py')
    ch = unicodedata.lookup(g['u']) if g.get('u') else S[key]['glyph']
    out = {'s': ch, 'sign': key, 'role': g['role'], 'tr': g['tr']}
    for f in ('lg', 'rest', 'u', 'val', 'nl'):
        if f in g: out[f] = g[f]
    return out

# "Hittite words" setting (Zev, 2026-12-08): a word written with a word-sign, spelled as the Hittite word
# it stands for, where both the word and its form here are known. A unit word may override with "hw".
# Words not listed stay as written (LÚ-an, MUNUS-an: which Hittite word LÚ/MUNUS hide here is unsure).
HIT_WORDS = {
    "LUGAL-uš": "ḫaššuš",           # king, nom.
    "LÚ.U₁₉.LU-aš": "antuḫšaš",     # person, nom.
    "LÚ.U₁₉.LU-an": "antuḫšan",     # person, acc.
    "URU-ri": "ḫappiri",            # town, dat.-loc.
    "KUR": "utne",                  # land, nom.-acc.
    "SAG.DU": "ḫaršar",             # head (= person), nom.-acc.
    "ellam": "arawan",              # free (person), acc.
    "A.ŠÀ": "kuera",                # field, nom.-acc.
    "EGIR-pa": "āppa", "EGIR-pama": "āppama",   # back
    "KUR-e": "utnē",                # land, dat.-loc.
    "NU.GÁL": "natta ēšzi",         # there is not
    "ul": "natta",                  # Ú-UL, not
    "SIG₅-attari": "lazziyattari", "SIG₅-attarima": "lazziyattarima",   # gets well
}


def hammurabi_index():
    """Akkadian lemma -> first {id, ln} in the published Laws of Hammurabi (in reading order)."""
    man = json.load(open(os.path.join(ROOT, 'stories.json'), encoding='utf-8'))['stories']
    order = [m for m in man if m['id'].startswith('hammurabi-')]
    order.sort(key=lambda m: m.get('seq', 0))
    idx = {}
    for m in order:
        d = json.load(open(os.path.join(ROOT, m['file']), encoding='utf-8'))
        for k, s in enumerate(d['sentences']):
            for w in s.get('words', []):
                for mo in w.get('morph', []):
                    idx.setdefault(mo['lemma'], {'id': d['id'], 'ln': s.get('ln'), 'gloss': mo.get('gloss', '')})
    return idx

def build(pid):
    S = signs()
    src = os.path.join(HERE, 'drafts', pid, 'units.json')
    U = json.load(open(src, encoding='utf-8'))
    part = next(p for p in json.load(open(os.path.join(HERE, 'parts.json'), encoding='utf-8'))['parts'] if p['id'] == pid)
    HM = hammurabi_index()
    sents, gloss, problems = [], {}, []
    for ui, u in enumerate(U['units']):
        BR['open'] = False
        words = []
        for wi, w in enumerate(u['words']):
            where = f'{pid} unit {ui} word {wi} ({w["r"]})'
            gl = parse(w['r'], S, where)
            if w.get('nl'): gl[0]['nl'] = True
            # Hittite reading of the word-sign, where known: on its first glyph; later word-sign glyphs quiet
            if w.get('hit'):
                first = True
                for g in gl:
                    if g['role'] == 'log':
                        g['val'] = w['hit'] if first else ''
                        first = False
            glyphs = [fill(g, S, where) for g in gl]
            ww = {'reading': re.sub(r'[<>]', '', w['r']),
                  'say': w['say'], 'glyphs': glyphs, 'morph': []}
            for lem, gls in w['m']:
                ww['morph'].append({'lemma': lem, 'gloss': gls, 'g': list(range(len(glyphs)))})
                gloss.setdefault(lem, gls)
            if w.get('xr'):
                xr = []
                for x in w['xr']:
                    x = dict(x)
                    a = x.get('akk')
                    if a and a in HM:
                        x['hmb'] = {'id': HM[a]['id'], 'ln': HM[a]['ln']}
                    xr.append(x)
                ww['xr'] = xr
            hw = w.get('hw') or HIT_WORDS.get(w['say'])
            speak_hittite_number(ww)
            if not hw and glyphs and all(g['role'] == 'num' for g in glyphs):
                hw = ww['say']   # the Hittite word is unknown: the number is read by its Sumerian name (2026-12-09)
            if hw: ww['hitRead'] = hw
            if w.get('nl'): ww['nl'] = True
            words.append(ww)
        # every word-sign must be explained
        for ww in words:
            if any(g['role'] == 'log' for g in ww['glyphs']) and not ww.get('xr'):
                problems.append(f'{pid} unit {ui}: word {ww["reading"]} has a word-sign but no xr')
        t = ' '.join(''.join(g['s'] for g in ww['glyphs']) for ww in words)
        s = {'t': t, 'l': u['l']}
        if u.get('i'): s['i'] = u['i']
        if u.get('n'): s['n'] = u['n']
        s['ln'] = u['ln']; s['col'] = u.get('col', 'I'); s['line'] = u['line']
        if u.get('p'): s['p'] = True
        s['words'] = words
        sents.append(s)
    H = WORK['header']
    story = {'id': pid, 'title': U['title'], 'titleRead': U['titleRead'], 'titleEn': part['titleEn'],
             'language': H['language'], 'langCode': None, 'script': 'cuneiform', 'font': H['font'],
             'work': H['work'], 'workEn': H['workEn'], 'part': part['part'], 'numbering': 'clause',
             'signLegend': True, 'detLabels': True,
             'source': WORK['sourceStatement'].replace('{range}', part['range']), 'about': U['about'],
             'sentences': sents, 'glossary': dict(sorted(gloss.items()))}
    if problems:
        die(*problems)
    out = os.path.join(ROOT, pid + '.json')
    json.dump(story, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # manifest
    mp = os.path.join(ROOT, 'stories.json')
    M = json.load(open(mp, encoding='utf-8'))
    ent = {'id': pid, 'title': U['title'], 'titleEn': part['titleEn'], 'language': H['language'],
           'work': H['work'], 'workEn': H['workEn'], 'part': part['part'], 'file': pid + '.json', 'seq': part['seq']}
    M['stories'] = [e for e in M['stories'] if e['id'] != pid] + [ent]
    json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('built', out, len(sents), 'units,', len(gloss), 'lemmas')

if __name__ == '__main__':
    build(sys.argv[1])
