#!/usr/bin/env python3
"""Keep a work off the site unless we know where its text came from and may sell it.

Every work in the library needs a record in .github/pipeline/text-sources.json: the printed edition or
manuscript, and the exact digital file or scan its original-language text was taken from, with that
file's terms (owner's rule, 2026-12-22, after the Kebra Nagast turned out to be copied from a typed
file licensed for non-commercial use only). A record passes when nothing in `problems()` applies.

    python3 .github/scripts/check_sources.py                report; exit 1 if any part would be withheld
    python3 .github/scripts/check_sources.py --work NAME    exit 1 if new parts of this work are refused
                                                            (NAME = production folder or workEn)
    python3 .github/scripts/check_sources.py --withhold     publish step: take refused parts out of
                                                            stories.json and delete their files, in this
                                                            checkout only, so the rest still publishes

Parts already live when a problem was found are listed in the record's `live` and stay up until the
owner decides. Everything else of a refused work is withheld.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RECORDS = os.path.join('.github', 'pipeline', 'text-sources.json')

# Terms that allow a paid product. Anything else (NC, PERSONAL, NONE, ASK, UNKNOWN…) is refused.
ALLOWED = {'PD', 'PDM', 'CC0', 'CC-BY', 'CC-BY-SA', 'PG', 'PERMISSION'}

# Digital texts a part's `source` line may name; one that is named must be in the record too.
KNOWN = {'wikisource': r'wikisource', 'perseus': r'perseus', 'kanseki|kanripo': r'kanripo|kanseki',
         'gutenberg': r'gutenberg', 'gretil': r'gretil', 'hacohen': r'hacohen', 'aclt|luwian': r'\baclt\b',
         'deaps': r'\bdeaps\b', 'hebrewbooks': r'hebrewbooks', 'sanskritdocuments': r'sanskritdocuments',
         'titus': r'titus\.uni', 'torat emet': r'torat emet', 'sacred-texts': r'sacred-texts', 'oracc': r'\boracc\b', 'cdli': r'\bcdli\b',
         'sefaria': r'sefaria', 'ctext': r'\bctext\b', 'thesaurus linguae|stephanus.tlg': r'thesaurus linguae graecae'}


def jload(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def problems(rec):
    """Why this record does not allow publishing; an empty list means it passes."""
    if not rec:
        return ['no source record']
    out = []
    if rec.get('hold'):
        out.append(rec['hold'])
    if not rec.get('edition'):
        out.append('the edition or manuscript is not recorded')
    year = rec.get('editionYear')
    if not (isinstance(year, int) and year < 1930) and not rec.get('editionException'):
        out.append('the edition is not dated before 1930 and no exception is recorded')
    for f in [rec.get('file') or {}] + rec.get('moreFiles', []):   # moreFiles: other volumes or copies, same rules
        if f.get('kind') not in ('scan', 'typed', 'photo'):
            out.append('the digital file is not described (scan, typed or photo)')
        if not str(f.get('url') or '').startswith(('http://', 'https://')):
            out.append('the link to the digital file is not recorded')
        if not f.get('terms'):
            out.append("the digital file's terms are not recorded")
        if f.get('licence') not in ALLOWED:
            out.append(f"the digital file's terms do not allow commercial use ({f.get('licence') or 'none recorded'})")
        if f.get('licence') == 'PERMISSION' and not f.get('permission'):
            out.append('permission is claimed but not recorded (who gave it, when)')
    if not re.fullmatch(r'\d{4}-\d\d-\d\d', str(rec.get('checked') or '')):
        out.append('no date on which the terms were checked')
    return out


def unrecorded_sources(rec, source):
    """Digital texts the part's own source line names that its record does not."""
    known = json.dumps([rec.get('file'), rec.get('moreFiles'), rec.get('witnesses')], ensure_ascii=False).lower()
    return [name.split('|')[0] for name, pat in KNOWN.items()
            if re.search(pat, source or '', re.I) and not re.search(name, known)]


def refused(root=ROOT):
    """[(story entry, reasons, stays_live)] for every published part that does not pass."""
    works = jload(os.path.join(root, RECORDS))['works']
    out = []
    for s in jload(os.path.join(root, 'stories.json'))['stories']:
        rec = works.get(s.get('workEn')) or {}
        why = problems(rec)
        live = s['id'] in rec.get('live', [])
        part_hold = rec.get('partHolds', {}).get(s['id'])
        if part_hold:                       # a problem with one part that was live when it was found
            why.append(part_hold)
            live = True
        if not why:
            path = os.path.join(root, s['file'])
            src = jload(path).get('source') if os.path.exists(path) else ''
            why = [f'its source line names {n}, which the record does not' for n in unrecorded_sources(rec, src)]
        if why:
            out.append((s, why, live))
    return out


def find_record(works, name):
    if name in works:
        return [works[name]]
    return [r for r in works.values() if r.get('folder') == name]


def work_problems(name, root=ROOT):
    """Problems for a production folder or work name; used by the runs before they start a part."""
    recs = find_record(jload(os.path.join(root, RECORDS))['works'], name)
    if not recs:
        return ['no source record']
    return [p for r in recs for p in problems(r)]


def withhold(root=ROOT):
    gone = [(s, why) for s, why, live in refused(root) if not live]
    if gone:
        ids = {s['id'] for s, _ in gone}
        path = os.path.join(root, 'stories.json')
        doc = jload(path)
        doc['stories'] = [s for s in doc['stories'] if s['id'] not in ids]
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
        for s, _ in gone:
            p = os.path.join(root, s['file'])
            if os.path.exists(p):
                os.remove(p)
    return gone


def main(argv):
    if argv[:1] == ['--work'] and len(argv) == 2:
        why = work_problems(argv[1])
        for w in why:
            print(f'REFUSED {argv[1]}: {w}')
        if not why:
            print(f'OK {argv[1]}')
        return 1 if why else 0
    if argv == ['--withhold']:
        gone = withhold()
        for s, why in gone:
            print(f"::warning::withheld {s['id']}: {why[0]}")
        print(f'{len(gone)} part(s) withheld')
        return 0
    if argv:
        print(__doc__)
        return 2
    by = {}
    new = 0
    for s, why, live in refused():
        row = by.setdefault((s.get('workEn'), why[0]), [0, 0])
        row[0 if live else 1] += 1
        new += not live
    for (work, why), (live, held) in by.items():
        print(f'{work}: {live} live, {held} withheld: {why}')
    print('PASS' if not new else f'FAIL: {new} part(s) withheld')
    return 1 if new else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
