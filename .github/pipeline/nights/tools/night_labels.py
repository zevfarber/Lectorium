#!/usr/bin/env python3
"""
night_labels.py — look ahead of the transcription for every night label (added 2026-12-01).

WHY
    The edition's night numbering has slips (Night 70 printed as a second "69th"; no Night 261).
    To learn whether the book as printed really holds 1001 nights, this reads the Google Vision
    drafts in vision/ for the pages NOT yet transcribed, finds each night formula
    (… كانت الليلة <ordinal> …) and lists the numbers in page order, flagging every skip, repeat
    or unreadable ordinal. It is a survey from machine drafts, not verified text: every flagged
    place must be checked on the page image before anything is concluded from it.

USE
    python3 tools/night_labels.py            # table of labels found, anomalies marked
    python3 tools/night_labels.py --brief    # anomalies and totals only
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NIGHTS = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import nights_index as NI
from pagemap import excluded, LAST_PDF

LAST_PDF_PAGE = LAST_PDF   # the end of volume 4 (source/pagemap.json, 2026-12-24)
NIGHT_WORD = re.compile(r"^(الليلة|الليله|اللية|الميلة|اليلة|الليلت|الليلہ)$")


def last_archived():
    y = 0
    for f in glob.glob(os.path.join(NIGHTS, 'archive', 'pp*.json')):
        m = re.search(r'PDF pages?\s*(\d+)\s*[-–]\s*(\d+)', json.load(open(f, encoding='utf-8')).get('pages', ''))
        if m: y = max(y, int(m.group(2)))
    return y


def page_words(page):
    """The Vision words of a page in reading order: lines top to bottom, each right to left."""
    f = os.path.join(NIGHTS, 'vision', 'p%03d.json' % page)
    if not os.path.exists(f):
        return None
    d = json.load(open(f, encoding='utf-8'))
    ws = [w for w in d.get('words', []) if re.search(r'[؀-ۿ]', w[0])]
    ws.sort(key=lambda w: (w[2] + w[4]) / 2)
    rows, cur = [], []
    for w in ws:
        mid = (w[2] + w[4]) / 2
        if cur and mid - cur_mid > 0.6 * max(20, w[4] - w[2]):
            rows.append(cur); cur = []
        cur.append(w)
        cur_mid = sum((x[2] + x[4]) / 2 for x in cur) / len(cur)
    if cur: rows.append(cur)
    out = []
    for r in rows:
        r.sort(key=lambda w: -w[3])
        out += [w[0].replace('ک', 'ك').replace('ی', 'ي') for w in r]
    return out


def labels_on(words):
    """[(ordinal words, number or None)] for every night formula among the page's words."""
    found = []
    for i, w in enumerate(words):
        if 'كانت' not in w or i + 1 >= len(words):
            continue
        j = i + 1
        has_word = bool(NIGHT_WORD.match(words[j]))
        if has_word:
            j += 1
        best = None
        for k in range(6, 0, -1):
            o = ' '.join(words[j:j + k])
            try:
                n = NI.ordinal_number(o)
            except Exception:
                n = None
            if n:
                best = (o, n); break
        if best:                       # also catches a label printed without الليلة
            found.append(best)
        elif has_word and i > 0 and 'لما' in words[i - 1]:
            found.append((' '.join(words[j:j + 5]), None))
    return found


def main():
    brief = '--brief' in sys.argv
    start = last_archived() + 1
    nights = NI.build()
    expect = (nights[-1]['night'] + 1) if nights else 1
    first_expect = expect
    no_draft, anomalies, count = [], [], 0
    for p in range(start, LAST_PDF_PAGE + 1):
        if excluded(p):
            anomalies.append('PDF %d: page missing from the scan — a label here cannot be seen' % p)
            continue
        words = page_words(p)
        if words is None:
            no_draft.append(p); continue
        for o, n in labels_on(words):
            count += 1
            flag = ''
            if n is None:
                flag = 'ordinal not read'
            elif n != expect:
                flag = 'expected %d' % expect
            if flag:
                anomalies.append('PDF %d (archive p. %d): "%s" reads %s — %s' % (p, p - 22, o, n, flag))
            if not brief:
                print('%5d  p.%-5d %-5s %s%s' % (p, p - 22, n if n else '?', o, '   <-- ' + flag if flag else ''))
            if n is not None:
                expect = n + 1
            else:
                expect += 1
    print('\nlabels found on untranscribed pages %d-%d: %d (next expected at start: %d; last number reached: %d)'
          % (start, LAST_PDF_PAGE, count, first_expect, expect - 1))
    if no_draft:
        print('pages with no Vision draft yet: %d (PDF %d-%d) — rerun when the workflow has fetched them'
              % (len(no_draft), no_draft[0], no_draft[-1]))
    print('anomalies: %d' % len(anomalies))
    for a in anomalies:
        print('  ' + a)


if __name__ == '__main__':
    main()
