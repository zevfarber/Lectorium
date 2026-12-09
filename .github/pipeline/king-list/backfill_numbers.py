"""One-off back-fill (2026-12-09): every numeral word of the published King List gets its spoken Sumerian number
words in `say` (numwords.sumerian), the value in `num` and the honest caveat in `numNote`.
Usage: python3 backfill_numbers.py [--dry]"""
import glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import jsonfmt, numwords as N

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))


speak = N.speak_sumerian


if __name__ == '__main__':
    for f in sorted(glob.glob(os.path.join(ROOT, 'king-list-*.json'))):
        fmt = jsonfmt.layout(f)
        d = jsonfmt.load(f)
        n = 0
        for s in d.get('sentences', []):
            for w in s.get('words') or []:
                if N.is_number_word(w) and speak(w):
                    n += 1
                    print(os.path.basename(f), w['num'], '->', w['say'])
        if n and '--dry' not in sys.argv:
            jsonfmt.save(f, d, fmt)
