"""pagemap.py — the scan-to-printed page map for both volumes (added 2026-11-20, volume 2).

Printed page = absolute PDF page - 22 throughout. Volume 2's printed page n is archived as
page 910 + n (so vol. 2 p. 5 is P915), at absolute PDF page 932 + n. source/pagemap.json lists the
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
    return 1 if pdf_page <= VOL1_LAST_PDF else 2


def header_number(archive_page):
    """The page number the print itself shows at the top of this archived page."""
    return archive_page - VOL2_OFFSET if archive_page > VOL2_OFFSET else archive_page


def archive_key(name):
    """Sort key for archive/pp<A>-<B>.json in printed order (numeric: pp1001 after pp999)."""
    m = re.match(r'pp(\d+)', name)
    return (int(m.group(1)) if m else -1, name)
