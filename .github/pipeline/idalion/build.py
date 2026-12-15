#!/usr/bin/env python3
"""Build idalion-tablet.json (the Idalion bronze tablet, Cypriot syllabary) from
source/deecke-1884.txt (the sign sequence) and units.py (word division, Greek, glosses, translations).

Checks, all fatal:
  - the units' syllables, in order, are exactly Deecke's syllables (token for token, numerals included);
  - a printed word divider never falls inside a word;
  - every syllable has a Unicode Cypriot sign;
  - every morph lemma has a glossary entry (100% coverage) and every word has Greek and morph;
  - a number word's `say` is a word, not a figure.
Run: python3 .github/pipeline/idalion/build.py   (from the repository root or anywhere)
"""
import json, os, re, sys, unicodedata as U

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
from units import UNITS  # noqa: E402

OUT = os.path.join(ROOT, 'idalion-tablet.json')

# Unicode Cypriot Syllabary (U+10800–1083F). Deecke's "ji" is the sign now read wi (Buck 1910: ϝι).
SYL = {}
for c in range(0x10800, 0x10840):
    n = U.name(chr(c), '')
    if n.startswith('CYPRIOT SYLLABLE '):
        SYL[n.split()[-1].lower()] = chr(c)
DEECKE_TO_MODERN = {'ji': 'wi', 've': 'we', 'vo': 'wo', 'va': 'wa', 'vi': 'wi'}
NUMERAL = {1: '\U00010107', 2: '\U00010108', 4: '\U0001010A'}
DIVIDER = '\U00010100'          # AEGEAN WORD SEPARATOR LINE, for the tablet's short upright stroke


def modern(syl):
    return DEECKE_TO_MODERN.get(syl, syl)


def read_source():
    """[(token, line, divider_after)], token = a syllable or a run of '#' (one numeral)."""
    toks = []
    for row in open(os.path.join(HERE, 'source', 'deecke-1884.txt'), encoding='utf-8'):
        row = row.strip()
        if not row or row.startswith('#'):
            continue
        tag, rest = row.split(' ', 1)
        line = int(tag[1:])
        for p in rest.split():
            if p == '|':
                toks[-1][2] = True
            elif p == '_':
                toks[-1][3] = True       # visible gap, no divider
            else:
                toks.append([p, line, False, False])
    return toks


def rom(gr):
    """Plain Latin letters for the popup's 'said' row (a reading aid, not a transliteration standard)."""
    M = {'α': 'a', 'β': 'b', 'γ': 'g', 'δ': 'd', 'ε': 'e', 'ζ': 'z', 'η': 'ē', 'θ': 'th', 'ι': 'i', 'κ': 'k',
         'λ': 'l', 'μ': 'm', 'ν': 'n', 'ξ': 'x', 'ο': 'o', 'π': 'p', 'ρ': 'r', 'σ': 's', 'ς': 's', 'τ': 't',
         'υ': 'u', 'φ': 'ph', 'χ': 'kh', 'ψ': 'ps', 'ω': 'ō', 'ϝ': 'w', 'j': 'y'}
    out = []
    for word in gr.split():
        d = U.normalize('NFD', word)
        rough = '\u0314' in d
        letters = ''
        cap = False
        for ch in d:
            if U.combining(ch):
                continue
            lo = ch.lower()
            if lo in M:
                r = M[lo]
                if ch != lo and not letters.strip('(’'):
                    cap = True
                letters += r
            elif ch in "'’":
                letters += '’'
            elif ch in '()':
                letters += ch
        if rough:
            i = len(letters) - len(letters.lstrip('('))
            letters = letters[:i] + ('r' + 'h' + letters[i + 1:] if letters[i:i + 1] == 'r' else 'h' + letters[i:])
        if cap:
            i = len(letters) - len(letters.lstrip('('))
            letters = letters[:i] + letters[i:i + 1].upper() + letters[i + 1:]
        out.append(letters)
    return ' '.join(out)


def main():
    src = read_source()
    pos = 0
    sentences, glossary, problems = [], {}, []
    for ui, u in enumerate(UNITS):
        words, t_parts = [], []
        for w in u['words']:
            syls = w['syl'].split('-')
            glyphs = []
            for k, sy in enumerate(syls):
                if pos >= len(src):
                    problems.append(f'unit {ui}: ran past the end of the source at {w["syl"]}')
                    break
                tok, line, div, gap = src[pos]
                if tok != sy:
                    problems.append(f'unit {ui} line {line}: word {w["syl"]} has {sy!r} where Deecke has {tok!r}')
                if div and k < len(syls) - 1:
                    problems.append(f'unit {ui} line {line}: a divider falls inside the word {w["syl"]}')
                first_of_line = pos == 0 or src[pos - 1][1] != line
                if tok.startswith('#'):
                    ch = NUMERAL[len(tok)]
                    g = dict(s=ch, sign='N%d' % len(tok), role='num', tr=str(len(tok)))
                else:
                    m = modern(sy)
                    if m not in SYL:
                        problems.append(f'no Unicode sign for {sy!r}')
                        ch = '?'
                    else:
                        ch = SYL[m]
                    g = dict(s=ch, sign=m.upper(), role='phon', tr=m)
                if first_of_line and pos > 0 and (k > 0):
                    g['nl'] = True
                glyphs.append(g)
                pos += 1
            # word-level line break: the word begins a new tablet line
            first_tok = src[pos - len(syls)]
            starts_line = (pos - len(syls)) > 0 and src[pos - len(syls) - 1][1] != first_tok[1]
            # check the author's nl markers against the source
            want_nl = bool(w.get('nl'))
            want_at = w.get('nl_at')
            got_at = [k for k, g in enumerate(glyphs) if g.get('nl')]
            if starts_line != want_nl or (got_at != ([want_at] if want_at is not None else [])):
                problems.append(f'unit {ui}: line-break marks of {w["syl"]} disagree with the source '
                                f'(starts line {starts_line}, inner {got_at}; units.py nl={want_nl} nl_at={want_at})')
            div_after = src[pos - 1][2]
            gap_after = src[pos - 1][3]
            wd = dict(reading='-'.join(modern(x) for x in syls),
                      say=w.get('say') or w['gr'], glyphs=glyphs)
            if w['syl'].startswith('#'):
                wd['reading'] = w['gr']
                wd['num'] = w['num']
                wd['numNote'] = w['numNote']
                wd['gr'] = w['gr']
            else:
                wd['gr'] = w['gr']
            wd['rom'] = rom(wd['say'])
            if starts_line:
                wd['nl'] = True
            morph = []
            for m in w['morph']:
                lemma, gloss = m[0], m[1]
                gi = m[2] if len(m) > 2 else list(range(len(glyphs)))
                morph.append(dict(lemma=lemma, gloss=gloss, g=gi))
                glossary.setdefault(lemma, gloss)
            if not morph or not w['gr']:
                problems.append(f'unit {ui}: word {w["syl"]} lacks Greek or morph')
            wd['morph'] = morph
            if div_after:
                glyphs.append(dict(s=DIVIDER, sign='DIV', role='punct', tr=''))
            words.append(wd)
            t_parts.append(''.join(g['s'] for g in glyphs if g['role'] != 'punct') + (' ' + DIVIDER + ' ' if div_after else (' ' if gap_after else '')))
        t = ''.join(t_parts).strip()
        sent = dict(ln=u['ln'], t=t, l=u['l'])
        if u.get('i') and u['i'] != u['l']:
            sent['i'] = u['i']
        if u.get('n'):
            sent['n'] = u['n']
        sent['gr'] = ' '.join(w['gr'] for w in words)
        sent['words'] = words
        if ui == 0 or u['ln'] == 18:
            sent['p'] = True
        sentences.append(sent)
    if pos != len(src):
        problems.append(f'the units stop at source token {pos} of {len(src)}: {src[pos][:2]}')
    for s in sentences:
        for w in s['words']:
            if w.get('num') is not None and re.search(r'\d', w['say']):
                problems.append(f'number word is a figure: {w["say"]}')
            for m in w['morph']:
                if m['lemma'] not in glossary:
                    problems.append('glossary gap: ' + m['lemma'])
    if problems:
        print('\n'.join(problems))
        sys.exit(1)

    story = json.load(open(os.path.join(HERE, 'header.json'), encoding='utf-8'))
    story['sentences'] = sentences
    story['glossary'] = {k: glossary[k] for k in sorted(glossary)}
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(story, f, ensure_ascii=False, indent=1)
        f.write('\n')
    nw = sum(len(s['words']) for s in sentences)
    print(f'wrote {OUT}: {len(sentences)} units, {nw} words, {pos} signs, {len(glossary)} lemmas; all checks passed')


if __name__ == '__main__':
    main()
