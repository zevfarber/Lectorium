#!/usr/bin/env python3
"""Shared helpers for Afanasyev's Народныя русскія сказки (standard library only).

- read_source(id): the established transcription (source/<id>.txt) -> title, footnotes, blocks
- emended(id): the same blocks with emend.json's corrections applied (what the reader sees)
- modern(token): the post-1918 spelling of one printed word (rules + mt-overrides.json)
- translit(text): scholarly romanisation of modern-spelled Russian (the `tr` line)
- tokens(text): the reader's own word splitter (.github/scripts/wordre.py)
"""
import hashlib, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, ".github", "scripts"))
import wordre  # noqa: E402

WORD_RE = wordre.WORD_RE


def nfc(s):
    return unicodedata.normalize("NFC", s)


def tokens(text):
    return WORD_RE.findall(text)


def word_key(w):
    return re.sub(r"[\[\]()]", "", w).lower()


def sha(text):
    return hashlib.sha256(nfc(text).encode("utf-8")).hexdigest()


def load(name, default=None):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return default
    return json.load(open(p, encoding="utf-8"))


# ---------- source ----------

def read_source(tid):
    """Blocks in print order: {"para": n, "kind": "prose"|"verse", "text": str} (verse text = lines joined by \\n)."""
    raw = nfc(open(os.path.join(HERE, "source", tid + ".txt"), encoding="utf-8").read())
    title, notes, blocks, para, verse = None, [], [], 0, None
    started = False
    for line in raw.split("\n"):
        if line.startswith("#"):
            continue
        if line.startswith("@title "):
            title = line[7:].strip()
            continue
        if line.startswith("@footnote "):
            n, rest = line[10:].split(" ", 1)
            word, text = [x.strip() for x in rest.split("|", 1)]
            notes.append({"n": int(n), "word": word, "text": text})
            continue
        if not line.strip():
            if started:
                para += 1
            verse = None
            continue
        started = True
        if line.startswith("| "):
            if verse is None:
                verse = {"para": para, "kind": "verse", "lines": []}
                blocks.append(verse)
            verse["lines"].append(line[2:])
        else:
            verse = None
            blocks.append({"para": para, "kind": "prose", "text": line.strip()})
    for b in blocks:
        if b["kind"] == "verse":
            b["text"] = "\n".join(b.pop("lines"))
    # paragraph numbers start at 0 for the first text paragraph
    first = blocks[0]["para"] if blocks else 0
    for b in blocks:
        b["para"] -= first
    return {"title": title, "footnotes": notes, "blocks": blocks}


def source_sha(tid):
    src = read_source(tid)
    return sha("\n\n".join(b["text"] for b in src["blocks"]))


def emended(tid):
    """Blocks with this tale's corrections (emend.json, README rule 5b) applied. Each correction must
    match exactly once in the tale."""
    src = read_source(tid)
    fixes = [e for e in (load("emend.json", []) or []) if e["id"] == tid]
    for e in fixes:
        hits = [b for b in src["blocks"] if e["print"] in b["text"]]
        count = sum(b["text"].count(e["print"]) for b in src["blocks"])
        if count != 1:
            raise SystemExit("emend.json: %r occurs %d times in %s (must be once)" % (e["print"], count, tid))
        hits[0]["text"] = hits[0]["text"].replace(e["print"], e["read"])
    return src, fixes


# ---------- modern spelling ----------

def _rules(w):
    w = w.replace("ѣ", "е").replace("Ѣ", "Е").replace("і", "и").replace("І", "И")
    w = w.replace("ѳ", "ф").replace("Ѳ", "Ф").replace("ѵ", "и").replace("Ѵ", "И")
    # hard sign at the end of a word, or of a part of a hyphenated word, is dropped
    w = re.sub(r"[ъЪ](?=$|-)", "", w)
    # printed stress marks: keep as a modern acute (the grave was a period habit)
    w = nfc(unicodedata.normalize("NFD", w).replace("̀", "́"))
    return w


def modern(tok, overrides=None):
    """Post-1918 spelling of one printed token. overrides (mt-overrides.json) is keyed by the printed
    token lowercased; its value is the modern form in lower case; the token's capital is carried over."""
    if overrides is None:
        overrides = load("mt-overrides.json", {}) or {}
    k = tok.lower()
    if k in overrides:
        m = overrides[k]
        return m[:1].upper() + m[1:] if tok[:1].isupper() else m
    return _rules(tok)


def say_token(m):
    """The voice's form of a modern token: stress marks removed (the voice places stress itself),
    a space (ту же) joined with a hyphen so the token count stays that of the page."""
    m = unicodedata.normalize("NFD", m).replace("́", "")
    return nfc(m).replace(" ", "-")


def spoken(text, overrides=None):
    """The unit's `say`: the printed text with every word replaced by its modern form."""
    return WORD_RE.sub(lambda mo: say_token(modern(mo.group(0), overrides)), text)


# ---------- transliteration (scholarly, of the modern spelling) ----------

TR = {"а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "ë", "ж": "ž", "з": "z", "и": "i",
      "й": "j", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
      "у": "u", "ф": "f", "х": "x", "ц": "c", "ч": "č", "ш": "š", "щ": "šč", "ъ": "ʺ", "ы": "y", "ь": "ʹ",
      "э": "è", "ю": "ju", "я": "ja"}


def translit(text):
    out = []
    for ch in unicodedata.normalize("NFD", nfc(text).replace("ё", "").replace("Ё", "").replace("й", "").replace("Й", "")):
        ch = {"": "ё", "": "Ё", "": "й", "": "Й"}.get(ch, ch)
        lo = ch.lower()
        if lo in TR:
            r = TR[lo]
            out.append(r[:1].upper() + r[1:] if ch != lo else r)
        else:
            out.append(ch)
    return nfc("".join(out))


def modern_text(text, overrides=None):
    return WORD_RE.sub(lambda mo: modern(mo.group(0), overrides), text)
