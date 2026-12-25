"""Build and check one Videvdad chapter: python3 .github/pipeline/videvdad/build.py 017

Reads source/<nnn>-avestan.txt (the line-by-line reading of the print) and units_<nnn>.py, checks that the
units match the source token for token and that every word is glossed, and writes videvdad-<n>.json."""
import importlib
import json
import pathlib
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / '.github/scripts')]
from avscript import script  # noqa: E402
from wordre import WORD_RE  # noqa: E402

nfc = lambda s: unicodedata.normalize('NFC', s)
STOP = '⁘'                      # source file's sign for the printed stop
STOP_AV = '\U00010B3F'          # AVESTAN one ring over two rings, the printed stop itself

num = sys.argv[1]
u = importlib.import_module('units_' + num)
rows = [l.rstrip('\n').split('\t')[1] for l in open(HERE / f'source/{num}-avestan.txt', encoding='utf-8')
        if l.strip() and l[0] != '#']
source = nfc(' '.join(rows).replace('= ', '')).split()
units = nfc(' '.join(x[2] for x in u.UNITS)).split()
if source != units:
    at = next((i for i, (a, b) in enumerate(zip(source, units)) if a != b), min(len(source), len(units)))
    sys.exit(f'units differ from the source at token {at}: {source[at-2:at+3]} / {units[at-2:at+3]}')

gloss = {nfc(k): v for k, v in u.GLOSS.items()}
words = {w for w in units if w != STOP}
if words != set(gloss):
    sys.exit(f'word list: missing {sorted(words - set(gloss))}, not in the text {sorted(set(gloss) - words)}')

sents = []
for sec, para, t, lit, idiom, note in u.UNITS:
    toks = nfc(t).split()
    s = {'ln': sec, 't': ' '.join(STOP_AV if w == STOP else script(w) + '.' for w in toks)
         .replace(' ' + STOP_AV, '\u00a0' + STOP_AV),   # the stop stays on the line of its word
         'tr': ' '.join(w for w in toks if w != STOP), 'l': lit}
    if idiom:
        s['i'] = idiom
    if note:
        s['n'] = note
    if para:
        s['p'] = True
    else:
        del s['ln']             # the section number stands once, on the section's first unit
    sents.append(s)

story = {**{k: u.META[k] for k in ('id', 'title', 'titleEn')}, 'work': 'Vīdaēuuadāta', 'workEn': 'The Videvdad (Vendidad)',
         'part': u.META['part'], 'language': 'Avestan', 'langCode': None, 'script': 'avestan', 'rtl': True, 'trStyle': 'line',
         'numbering': 'clause', 'provisional': True,
         'draftNote': 'Pilot. The Avestan was read by the editor from a scan of the 1853 print and compared with the page a '
                      'second time. The meaning of several words is uncertain, as the notes say.',
         'about': u.META['about'], 'source': u.META['source'], 'sentences': sents,
         'glossary': {script(k): v if v.startswith(k + ' — ') else f'{k} · {v}' for k, v in gloss.items()}}
if len(story['glossary']) != len(gloss):
    sys.exit('two words of the list fall together in the script')
missing = {w for s in sents for w in WORD_RE.findall(s['t'])} ^ set(story['glossary'])
if missing:
    sys.exit(f'reader words and glossary keys differ: {sorted(missing)[:5]}')
out = ROOT / f"{story['id']}.json"
out.write_text(json.dumps(story, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'OK {out.name}: {len(sents)} units, {len(units) - units.count(STOP)} words, {len(gloss)} forms, matches the source')
