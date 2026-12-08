#!/usr/bin/env python3
"""Git merge driver for audio/_tts-usage.json (2026-12-08).

The scheduled sweep and the push-triggered builds now run side by side (separate concurrency groups, so a
push can no longer cancel a waiting sweep). Both add to the character counts in audio/_tts-usage.json, so
when one rebases onto the other the file always conflicts. This merges it three ways:
numbers -> upstream + (ours - base); objects -> merged key by key; a key this run removed is removed.

Usage (set up by audio.yml only): merge_usage.py %O %A %B   (base, current/upstream, this run's version);
writes the result to %A.
"""
import json, sys


def merge(o, a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        base = o if isinstance(o, (int, float)) else 0
        return a + (b - base)
    if isinstance(a, dict) and isinstance(b, dict):
        o = o if isinstance(o, dict) else {}
        out = dict(a)
        for k in set(a) | set(b):
            if k not in b:
                if k in o:            # removed by this run
                    out.pop(k, None)
                continue
            if k not in a:
                if k in o and o[k] == b[k]:   # removed upstream, untouched here
                    continue
                out[k] = b[k]
                continue
            out[k] = merge(o.get(k), a[k], b[k])
        return out
    return a if b == o else b


def main():
    po, pa, pb = sys.argv[1:4]
    load = lambda p: json.load(open(p, encoding="utf-8")) if open(p, encoding="utf-8").read().strip() else {}
    res = merge(load(po), load(pa), load(pb))
    json.dump(res, open(pa, "w", encoding="utf-8"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
