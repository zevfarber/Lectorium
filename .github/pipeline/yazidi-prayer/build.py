"""Build and check the Yazidi prayer: python3 .github/pipeline/yazidi-prayer/build.py

The text comes from source/prayer.txt, so it cannot drift from the reading; units.py adds everything else."""
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / '.github/scripts')]
import units as u  # noqa: E402
from wordre import WORD_RE  # noqa: E402

nfc = lambda s: unicodedata.normalize('NFC', s)
key = lambda w: re.sub(r'[\[\]()]', '', nfc(w)).lower()       # as wordKey in reader.html

lines = [nfc(l.rstrip('\n')) for l in open(HERE / 'source/prayer.txt', encoding='utf-8') if l.strip() and l[0] != '#']
if sum(x[0] for x in u.UNITS) != len(lines):
    sys.exit(f'units cover {sum(x[0] for x in u.UNITS)} lines, the source has {len(lines)}')

sents, at = [], 0
for n, para, tr, lit, idiom, note in u.UNITS:
    for name, layer in (('tr', tr), ('l', lit), ('i', idiom)):
        if layer and layer.count('\n') != n - 1:
            sys.exit(f'line {at + 1}: {name} has {layer.count(chr(10)) + 1} lines, the text {n}')
    s = {'ln': at + 1, 't': '\n'.join(lines[at:at + n]), 'v': True, 'tr': tr, 'l': lit}
    if idiom:
        s['i'] = idiom
    if note:
        s['n'] = note
    if para:
        s['p'] = True
    sents.append(s)
    at += n

gloss = {key(k): v for k, v in u.GLOSS.items()}
words = {key(w) for s in sents for w in WORD_RE.findall(s['t'])}
if words != set(gloss):
    sys.exit(f'word list: missing {sorted(words - set(gloss))}, not in the text {sorted(set(gloss) - words)}')

m = u.META
story = {**{k: m[k] for k in ('id', 'title', 'titleEn', 'work', 'workEn', 'part')}, 'language': 'Kurdish (Kurmanji)', 'langCode': None,
         'trStyle': 'line', 'provisional': True,
         'draftNote': 'Pilot. The text was read by the editor from a scan of the 1900 print and compared with the page a second '
                      'time. The meaning of several words is disputed, as the notes say.',
         'about': m['about'], 'source': m['source'], 'sentences': sents, 'glossary': gloss}
out = ROOT / f"{m['id']}.json"
out.write_text(json.dumps(story, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'OK {out.name}: {len(sents)} units, {len(lines)} lines, {len(gloss)} forms')
