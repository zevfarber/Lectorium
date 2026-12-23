#!/usr/bin/env python3
"""Śiva Purāṇa helpers: Devanagari -> IAST (the reader's transcription line), tokenising, numbers. Standard library only.
Set up 2026-12-06. The Devanagari of the edition is the authority; the IAST is derived from it letter for letter."""
import re
VOW = {'अ': 'a', 'आ': 'ā', 'इ': 'i', 'ई': 'ī', 'उ': 'u', 'ऊ': 'ū', 'ऋ': 'ṛ', 'ॠ': 'ṝ', 'ऌ': 'ḷ', 'ॡ': 'ḹ', 'ॐ': 'oṃ', 'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au'}
MAT = {'ा': 'ā', 'ि': 'i', 'ी': 'ī', 'ु': 'u', 'ू': 'ū', 'ृ': 'ṛ', 'ॄ': 'ṝ', 'ॢ': 'ḷ', 'ॣ': 'ḹ', 'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au'}
CON = {'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'ṅ', 'च': 'c', 'छ': 'ch', 'ज': 'j', 'झ': 'jh', 'ञ': 'ñ',
       'ट': 'ṭ', 'ठ': 'ṭh', 'ड': 'ḍ', 'ढ': 'ḍh', 'ण': 'ṇ', 'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n',
       'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm', 'य': 'y', 'र': 'r', 'ल': 'l', 'ळ': 'ḷ', 'व': 'v',
       'श': 'ś', 'ष': 'ṣ', 'स': 's', 'ह': 'h'}
SIGN = {'ं': 'ṃ', 'ः': 'ḥ', 'ँ': 'm̐', 'ऽ': '’'}
DIG = str.maketrans('०१२३४५६७८९', '0123456789')
VIRAMA, NUKTA = '्', '़'
DEV_WORD = re.compile(r'[ऀ-ॣॱ-ॿ]+')                # the reader's Devanagari word characters (incl. avagraha)


def to_iast(s):
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch in CON:
            c = CON[ch]; i += 1
            if i < len(s) and s[i] == NUKTA:
                i += 1
            if i < len(s) and s[i] == VIRAMA:
                out.append(c); i += 1
            elif i < len(s) and s[i] in MAT:
                out.append(c + MAT[s[i]]); i += 1
            else:
                out.append(c + 'a')
            continue
        if ch in VOW:
            out.append(VOW[ch])
        elif ch in MAT:                    # a second vowel sign on one letter (a misprint kept as printed)
            out.append(MAT[ch])
        elif ch in SIGN:
            out.append(SIGN[ch])
        elif ch in '०१२३४५६७८९':
            out.append(ch.translate(DIG))
        elif ch == '।':
            out.append('|')
        elif ch == '॥':
            out.append('||')
        else:
            out.append(ch)
        i += 1
    return ''.join(out)


def tokens(line):
    """A half-verse line -> its space-separated tokens, each split into (core, trailing daṇḍa or punctuation)."""
    out = []
    for raw in line.split():
        m = re.match(r'^(.*?)([।॥]*)$', raw)
        core, tail = m.groups()
        if not core and out:
            out[-1] = (out[-1][0], out[-1][1] + tail)
            continue
        out.append((core, tail))
    return out


def to_dev_num(n):
    return str(n).translate(str.maketrans('0123456789', '०१२३४५६७८९'))
