#!/usr/bin/env python3
"""Review pass 2 edits to spec078b.py (string replacements; each old string must occur exactly once).
Run from drafts/ani-078-b:
  python3 scripts/edit2.py && python3 scripts/build078b.py scripts/spec078b.py && python3 scripts/check078b.py
Sign codes and their order are never touched: only tr labels, l, i and n.
Units are numbered from 0 as in units.json."""

P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-b/scripts/spec078b.py'
s = open(P).read()

SLIP1 = ("The papyrus writes ir; read r 'to'. Budge prints àr (sic): the eye ir stands where the preposition belongs, "
         "as later copies sometimes write it, and nothing else fits before ḥrw pt. ")
SLIP27 = ("The papyrus writes m twice; read m. Budge marks the second em '(sic)', and his numeral 40 stands between "
          "the two; his two groups are joined here as one word. ")

E = [
# --- the bolt O34 is tr z throughout the house (318 phon z against 7 phon s in the published parts; conventions.md)
("NMS = 'p:nm c:m p:s d'", "NMS = 'p:nm c:m p:z d'"),
("NNMS = 'c:n p:nm c:m p:s d'", "NNMS = 'c:n p:nm c:m p:z d'"),
("'qrs', 'qeres', 'p:q p:r p:s d'", "'qrs', 'qeres', 'p:q p:r p:z d'"),
("'sšm·kwi', 'seshemkwi', 'c:s p:sšm", "'sšm·kwi', 'seshemkwi', 'c:z p:sšm"),
("'sšd·f', 'seshedef', 'c:s p:d p:sš", "'sšd·f', 'seshedef', 'c:z p:d p:sš"),
("'c:n p:ns c:s c:n p:ns c:s d s:·i'", "'c:n p:ns c:z c:n p:ns c:z d s:·i'"),
# U1: the slip sentence opens the note (conventions.md, misprints rule; as part 1's tkm/tkn)
(SLIP1, ""),
("'n': \"ḥm·k is a bowl with a crenellated rim", "'n': \"" + SLIP1 + "ḥm·k is a bowl with a crenellated rim"),
# U3: l said '(who-is-to)-take', an obligation the infinitive after iry does not carry
("I · (am)-the-keeper · (who-is-to)-take · the-things", "I · (am)-the-keeper · (of)-taking · the-things"),
# U4: Budge's division (n·i 'to me', Horus as subject) not discussed
("(Budge: nem-nà, 'crieth out to me'); the sense of nm is doubtful",
 "(Budge: nem-nà, 'crieth out to me', taking water n and the seated man as n·i 'to me' and Horus as the one who cries; that would need the n before ḥr to be the particle in, written n as in line 25; the messenger's errand favours 'I have repeated to Horus'); the sense of nm is doubtful"),
# U9: noun subject after the adverbial phrase is not the normal order; the genitive reading is not mentioned
("The One is the creator alone, as in part 1.",
 "A noun subject would normally stand before ḥr ḏdw; as the words stand, nṯrw could instead be a direct genitive, 'at the words of the gods, the lords of the limit …', with the subject of ḫbḫb not named; the construction is doubtful. The One is the creator alone, as in part 1."),
# U11: i marks 'commands' doubtful, l did not
("'l': \"commands · he · the-Double-Lion", "'l': \"commands(?) · he · the-Double-Lion"),
# U12: 'I am exalted' is Budge's English for this group word for word
("'i': \"I am exalted.\"", "'i': \"I am raised high.\""),
("qꜣ 'be high, exalted', 'I am exalted', here with no vulture written.",
 "qꜣ 'be high, exalted', 'I am raised high' (Budge: 'I am exalted'), here with no vulture written."),
# U16: 'I do not fall because of Shu' can be read as Shu not being the cause; the note means Shu holds him up
("'i': \"I do not fall because of Shu.\"", "'i': \"I do not fall, thanks to Shu.\""),
# U27: the slip sentence opens the note
(SLIP27, ""),
("'n': \"sḫm·i is the sceptre sḫm (S42)", "'n': \"" + SLIP27.replace("read m.", "read m (after the second sḫm·i).") + "sḫm·i is the sceptre sḫm (S42)"),
# U33: a sḏm·f of wnn rendered with an English perfect ('I have been'), which is wn·n·i
("'l': \"have-been · I · upon · his-two-arms", "'l': \"was(?) · I · upon · his-two-arms"),
("'i': \"I have been upon his two arms … Nut.\"", "'i': \"I was (?) upon his two arms … Nut.\""),
("a sḏm·f of wnn 'be', 'I have been' (?) (Budge: 'I have risen up')",
 "a sḏm·f of wnn 'be', taken as past in the run of the narrative, 'I was' (?), since 'I have been' would be wn·n·i (Budge: 'I have risen up')"),
]

for old, new in E:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'{n} occurrences of: {old[:80]}')
    s = s.replace(old, new)
open(P, 'w').write(s)
print('applied', len(E))
