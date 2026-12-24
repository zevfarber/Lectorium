"""pagemap.py — the scan-to-printed page map for all four volumes (added 2026-11-20, volume 2;
volumes 3 and 4 added 2026-12-24).

Printed page = absolute PDF page - 22 throughout. Volume 2's printed page n is archived as
page 910 + n (so vol. 2 p. 5 is P915), at absolute PDF page 932 + n. Volume 3's
page n is archived as 1609 + n (PDF 1631 + n), volume 4's as 2272 + n (PDF 2294 + n). source/pagemap.json lists the
PDF pages that are never transcribed: the volume-2 title leaves, and placeholder pages standing
in for pages missing from the only scan."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
NIGHTS = os.path.dirname(HERE)
_PM = json.load(open(os.path.join(NIGHTS, 'source', 'pagemap.json'), encoding='utf-8'))
EXCLUDE = {int(k): v for k, v in _PM['exclude_pdf'].items()}
LAST_PDF = _PM['last_pdf']
PDF_TO_PRINTED = -22
VOL2_OFFSET = 910
VOL1_LAST_PDF = 932
# (volume, first PDF page, last PDF page, archive page = printed page + this) for each volume
VOLUMES = [(v['vol'], v['first_pdf'], v['last_pdf'], v['printed_offset']) for v in _PM['volumes']]


def excluded(pdf_page):
    return pdf_page in EXCLUDE


# Reading-order correction for vol. 2 pp. 359-366 (2026-12-16, transcribing run; see QUESTIONS.md).
# pagemap.json's `uncertain` note asked the first run that read these pages to archive them in the
# order the text runs. The page joins settle it: PDF 1294 (header blotted, "36?") carries on the
# 2nd-cage poem of p. 359 and introduces the nightingale whose poem opens PDF 1293 (p. 361), so it
# is p. 360; PDF 1296 (header read 364) ends "هذا ما كان" and PDF 1295 (p. 363) begins "من امر انس
# الوجود", so it is p. 362. Pages 360-363 are all present; the two pages the scan lacks are 364 and
# 365 (between p. 363, ending mid-poem to the fisherman, and p. 366). source/ is not edited by runs,
# so the correction lives here: PRINTED_OVERRIDE maps those PDF pages to their archive page, and
# MISSING_FIX corrects missing_printed_vol2 (360 -> 364).
PRINTED_OVERRIDE = {1294: 1270, 1293: 1271, 1296: 1272, 1295: 1273}
MISSING_FIX = {'drop': {360}, 'add': {364}}


def printed(pdf_page):
    """Archive page number of an absolute PDF page (PDF - 22, except the overrides above)."""
    return PRINTED_OVERRIDE.get(pdf_page, pdf_page + PDF_TO_PRINTED)


def missing_printed():
    """Archive page numbers (910+n) of the volume-2 pages absent from the scan."""
    ns = (set(_PM['missing_printed_vol2']) - MISSING_FIX['drop']) | MISSING_FIX['add']
    return {VOL2_OFFSET + n for n in ns}


def volume(pdf_page):
    return next((v for v, _a, b, _o in VOLUMES if pdf_page <= b), VOLUMES[-1][0])


def volume_offset(archive_page):
    """What was added to the printed page number of this archived page's volume (0, 910, 1609, 2272)."""
    return max(o for _v, _a, _b, o in VOLUMES if archive_page > o)


def header_number(archive_page):
    """The page number the print itself shows at the top of this archived page."""
    return archive_page - volume_offset(archive_page)


def archive_key(name):
    """Sort key for archive/pp<A>-<B>.json in printed order (numeric: pp1001 after pp999)."""
    m = re.match(r'pp(\d+)', name)
    return (int(m.group(1)) if m else -1, name)
