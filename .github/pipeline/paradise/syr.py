"""Syriac helpers for the Paradise of the Fathers: order of marks, transliteration, saying numbers.

    python3 syr.py tr "ܫܠܵܡܵܐ"      print the transliteration
    python3 syr.py self             run the built-in checks

`tr` is made from the printed vowels by script, never by hand. A word whose spelling hides its vowels (ܟܠ, ܡ̣ܢ) has
its reading in WORDS below; the reviewer adds to that list, with the grammar or dictionary that gives the reading.
"""
import re, sys, unicodedata

CONS = dict(zip('ܐܒܓܕܗܘܙܚܛܝܟܠܡܢܣܥܦܨܩܪܫܬ', 'ʾ b g d h w z ḥ ṭ y k l m n s ʿ p ṣ q r š t'.split()))
SOFT = {'ܒ': 'ḇ', 'ܓ': 'ḡ', 'ܕ': 'ḏ', 'ܟ': 'ḵ', 'ܦ': 'p̄', 'ܬ': 'ṯ'}
A, AA, E, EE, BELOW, OO = '\u0732', '\u0735', '\u0738', '\u0739', '\u073c', '\u073f'
VOWEL = {A: 'a', AA: 'ā', E: 'e', EE: 'ē'}
SILENT, SOFTM, PBOW, HARD, OVER, PAIR = '\u0304', '\u0742', '\u032e', '\u0741', '\u0305', '\u0324'
SUPER = '\u0711'                                    # the small raised alaph: stands for a short a (ܩܲܕܡܵܝܑܬ݂ qadmāyaṯ)
MARKS = A + AA + E + EE + BELOW + OO + SOFTM + PBOW + HARD + SILENT + OVER + PAIR + '\u0308\u0307\u0323\u0331' + SUPER
# one fixed order for the marks on a letter (then NFC, which sorts below before above)
ORDER = {c: i for i, c in enumerate(SOFTM + PBOW + HARD + '\u0323\u0307' + PAIR + '\u0331' + A + AA + E + EE + BELOW + OO
                                    + '\u0308' + SILENT + OVER + SUPER)}
LETTERS = ''.join(CONS)
WORD = re.compile(f'[{LETTERS}{MARKS}]+')
VALUE = dict(zip(LETTERS, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400]))

# Words whose vowels the page does not write. Key: the word without the marks that do not change its sound.
WORDS = {
    'ܡܢ': 'men',                                    # with the point below (ܡ̣ܢ); ܡܲܢ "who" has its vowel printed
    'ܟܠ': 'kul', 'ܟܠܗ': 'kulēh', 'ܟܠܗܘܿܢ': 'kulhōn', 'ܟܠܗܹܝܢ': 'kulhēn', 'ܟܠܚܲܕ': 'kulḥaḏ', 'ܟܠܢܵܫ': 'kulnāš',
    'ܟܠܡܸܕܹܡ': 'kulmedēm', 'ܟ݂ܠ': 'ḵul', 'ܟ݂ܠܗ': 'ḵulēh', 'ܟ݂ܠܗܘܿܢ': 'ḵulhōn', 'ܟ݂ܠܢܵܫ': 'ḵulnāš', 'ܟ݂ܠܚܲܕ': 'ḵulḥaḏ', 'ܟ݂ܠܡܸܕܹܡ': 'ḵulmedēm',
    'ܡܛܠ': 'meṭul', 'ܡܸܛܠ': 'meṭul', 'ܒܢܲܝܢܫܵܐ': 'bnaynāšā', 'ܘܘ': 'wāw',      # ܗ̄ܘ̣ܘ, with the silent ܗ taken off
    'ܚܲܕ': 'ḥaḏ', 'ܟܲܕ': 'kaḏ',                       # the page never marks their soft ܕ
    'ܐܸܬܕܲܒܪ': 'eddabar',                            # Nöldeke § 26 B: the ܬ of the reflexive is said as part of a following ܕ
    'ܠܡܸܥܒܕ': 'lmeʿbad', 'ܐܸܫܟܚ': 'eškaḥ', 'ܡܸܫܟܚ': 'meškaḥ',
}
# plurals whose last vowel the page leaves out: the two dots show it (key: the word, then U+0308)
PLURAL = {'ܚܘܼܫܵܒ݂ܐ\u0308': 'ḥūšāḇē'}
ONES = ['', 'ḥaḏ', 'trēn', 'tlāṯā', 'arbʿā', 'ḥamšā', 'eštā', 'šaḇʿā', 'tmānyā', 'tešʿā']
# 11–19, 200: the commoner forms in Nöldeke § 148
TEENS = ['ʿesrā', 'ḥḏaʿsar', 'treʿsar', 'tlāṯaʿsar', 'arbtaʿsar', 'ḥameštaʿsar', 'šetaʿsar', 'šḇātaʿsar', 'tmāntaʿsar', 'tšātaʿsar']
TENS = ['', '', 'ʿesrīn', 'tlāṯīn', 'arbʿīn', 'ḥamšīn', 'eštīn', 'šaḇʿīn', 'tmānīn', 'tešʿīn']
HUNDREDS = ['', 'mā', 'maṯēn', 'tlāṯmā', 'arbaʿmā', 'ḥamešmā', 'šeṯmā', 'šḇaʿmā', 'tmānēmā', 'tšaʿmā']


def order(s):
    """The same word always as the same characters."""
    out, i = [], 0
    while i < len(s):
        j = i + 1
        while j < len(s) and s[j] in MARKS:
            j += 1
        out.append(s[i] + ''.join(sorted(dict.fromkeys(s[i + 1:j]), key=ORDER.get)) if s[i] in LETTERS else s[i:j])
        i = j
    return unicodedata.normalize('NFC', ''.join(out))


def number_value(w):
    return sum(VALUE[c] for c in w if c in VALUE)


def is_number(w):
    return OVER in w


def number_word(n):
    """The counting words that go with a masculine noun (petgāmā, a saying)."""
    if not 0 < n < 1000:
        raise ValueError(n)
    h, r = divmod(n, 100)
    out = [HUNDREDS[h]] if h else []
    if 10 <= r < 20:
        out.append(TEENS[r - 10])
    else:
        t, u = divmod(r, 10)
        out += [x for x in (TENS[t], ONES[u]) if x]
    return ' w'.join(out)


def word(w):
    if is_number(w):
        return number_word(number_value(w))
    L = []                                          # [letter, marks]
    for c in w:
        if c in CONS:
            L.append([c, ''])
        elif c in MARKS and L:
            L[-1][1] += c
        else:
            raise ValueError(f'{c!r} in {w!r}')
    L = [x for x in L if SILENT not in x[1]]         # the stroke above: not sounded
    key = ''.join(c + ''.join(m for m in ms if m in VOWEL or m in (BELOW, OO, SOFTM)) for c, ms in L)
    if '\u0308' in w and key + '\u0308' in PLURAL:
        return PLURAL[key + '\u0308']
    head, k = '', key
    while True:                                      # the little words w- d- b- l- may stand before any of them
        if k in WORDS:
            return head + WORDS[k]
        if len(k) > 2 and k[0] in 'ܘܕܒܠ' and k[1] in CONS:
            head, k = head + CONS[k[0]], k[1:]
        else:
            break
    if len(L) > 2 and [c for c, _ in L[-2:]] == ['ܗ', 'ܝ'] and not any(m in VOWEL or m in (BELOW, PAIR) for _, ms in L[-2:] for m in ms):
        L = L[:-2]                                  # the ending ܗܝ after a vowel: only written
    out, last = '', len(L) - 1
    for i, (c, ms) in enumerate(L):
        prev = out[-1:] or ''
        after_vowel = prev in 'aāeēīūō' and prev != ''
        v = next((VOWEL[m] for m in ms if m in VOWEL), '')
        if c == 'ܘ' and OO in ms:
            out += 'ō'
        elif c == 'ܘ' and BELOW in ms:
            out += 'ū'
        elif c == 'ܝ' and BELOW in ms:
            out += ('ʾī' if after_vowel else 'ī') + ('y' + v if v else '')
        elif c in 'ܘܝ' and i and PAIR in L[i - 1][1] and L[i - 1][0] == 'ܗ' and not v:
            out += 'ū' if c == 'ܘ' else 'ī'          # ܗ̤ܘ he, ܗ̤ܝ she
        elif c == 'ܐ':
            nxt = L[i + 1] if i < last else None
            carries = v or (nxt and nxt[0] in 'ܘܝ' and (BELOW in nxt[1] or OO in nxt[1]))
            if carries:
                out += ('ʾ' if out and not (nxt and not v and after_vowel and nxt[0] == 'ܝ') else '') + v
            elif i == last and not after_vowel:
                out += 'ā'                          # the page often leaves the vowel of a final ܐ unwritten
        elif c == 'ܝ' and prev == 'ē' and not v:
            pass                                    # only a sign of the long vowel (ܕܹܝܢ dēn)
        elif c in 'ܘܝ' and i == last and i and not after_vowel and not v:
            pass                                    # the plural ending ܘ and the ending ܝ after a consonant: only written
        else:
            out += (SOFT[c] if (SOFTM in ms or PBOW in ms) and c in SOFT else CONS[c]) + (v or ('a' if SUPER in ms else ''))
    return out


def tr(t):
    """A whole unit: words by `word`, the stops as plain English points."""
    return WORD.sub(lambda m: word(m[0]), t)


TESTS = {
    'ܐܲܠܵܗܵܐ': 'alāhā', 'ܘܐܸܡ̣ܲܪ': 'wʾemar', 'ܐܝܼܬ݂ܵܘܗܝ': 'īṯāw', 'ܗ̄ܘ̣ܐ': 'wā', 'ܓܹܝܪ': 'gēr', 'ܐ̄ܢܵܫ': 'nāš', 'ܗ̤ܘ': 'hū',
    'ܩܲܫܝܵܐܝܼܬ݂': 'qašyāʾīṯ', 'ܐܸܙܲܠܘ': 'ezal', 'ܒܫܸܠܝܐ': 'bšelyā', 'ܡ̣ܢ': 'men', 'ܚܹܐܪܘܼܬ݂ܵܐ': 'ḥērūṯā', 'ܐܲܢ̄ܬ݁ܘܿܢ': 'atōn',
    'ܢܸܐܙܲܠ': 'nezal', 'ܚܛܵܗܵܘ̈ܗܝ': 'ḥṭāhāw', 'ܥܪܘܿܩ': 'ʿrōq', 'ܐ̅': 'ḥaḏ', 'ܩ̅ܟ̅ܐ̅': 'mā wʿesrīn wḥaḏ', 'ܕܠܐ': 'dlā',
    'ܐܘܼ̈ܠܨܵܢܹܐ': 'ūlṣānē', 'ܡܲܝ̈ܵܐ': 'mayā', 'ܕܲܒܲܪܲܝܢܝ': 'dabarayn', 'ܗܵܘ̇': 'hāw', 'ܢܸܗܘܸܐ': 'nehwe', 'ܩܲܕܡܵܝܑܬ݂': 'qadmāyaṯ', 'ܐܲܪܣܵܢܝܼܵܐ': 'arsānīyā', 'ܗ̄ܘ̣ܘ': 'wāw', 'ܡܸܫܟ݁ܚ': 'meškaḥ', 'ܕܡ̣ܢ': 'dmen', 'ܟܠܗܘܿܢ': 'kulhōn',
    'ܘܒܟܠ': 'wbkul', 'ܚܘܼܫܵܒ݂̈ܐ': 'ḥūšāḇē', 'ܠܟ݂ܠܢܵܫ': 'lḵulnāš', 'ܘܟܲܕ': 'wkaḏ', 'ܝ̅ܕ̅': 'arbtaʿsar',
}
if __name__ == '__main__':
    if sys.argv[1:2] == ['tr']:
        print(tr(' '.join(sys.argv[2:])))
    else:
        bad = {w: (word(order(w)), x) for w, x in TESTS.items() if word(order(w)) != x}
        print('FAIL' if bad else 'OK', bad or f'{len(TESTS)} words')
        sys.exit(bool(bad))
