#!/usr/bin/env python3
"""Review pass 1 edits to spec078b.py (string replacements; each old string must occur exactly once).
Run from drafts/ani-078-b:
  python3 scripts/edit1.py && python3 scripts/build078b.py scripts/spec078b.py && python3 scripts/check078b.py
Sign codes and their order are never touched: only readings, says, roles' tr labels, lemmas, l, i and n.
Units are numbered from 0 as in units.json."""

P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-b/scripts/spec078b.py'
s = open(P).read()

E = [
# --- the Double-Lion: the published parts (Spells 17 and 125) translate rwti 'the Double-Lion' and keep Ruti for say only
("part 2 of 3: Ruti and the nemes", "part 2 of 3: the Double-Lion and the nemes"),
("The double lion god Ruti, keeper of the nemes head-cloth,", "The Double-Lion (Ruti), keeper of the nemes head-cloth,"),
("and Ruti ties the nemes on him", "and the Double-Lion ties the nemes on him"),
("houses of Ruti and Isis", "houses of the Double-Lion and of Isis"),
# U0
("namely(?) · Ruti · to-me", "namely(?) · the-Double-Lion · to-me"),
("'i': \"Then Ruti says to me, the chief, keeper of the house of the nemes, who is in his cavern:\"",
 "'i': \"Then the Double-Lion, the chief, keeper of the house of the nemes, who is in his cavern, says to me:\""),
("'he says, namely Ruti'. Budge seems", "'he says, namely the Double-Lion'. Budge seems"),
("but then iw·f is left without a use; the construction is doubtful. rwti 'Ruti', the double lion god, is the recumbent lion",
 "but then iw·f is left without a use. Read with n as the preposition, it would be 'he says to the Double-Lion about me', as the last note of part 1 put it; but the words that follow are the keeper's own, and in line 29 the same in rwti r·i has the Double-Lion speaking to the speaker, so the particle is preferred; the construction is doubtful. rwti 'the Double-Lion' (said Ruti) is the recumbent lion"),
("as in Spells 17 and 125; Budge prints 'Rereti (?)'", "as in Spells 17 and 125, which translate the name the same way; Budge prints 'Rereti (?)'"),
("with ·f. Ruti, the lion pair of Shu and Tefnut,", "with ·f. The Double-Lion, the lion pair of Shu and Tefnut,"),
# U1
("before the clause that follows; doubtful. Budge's às-tu-θà",
 "before the clause that follows; doubtful. The owl lying with the arm is the ligature that the published parts read as the later writing of mi 'come!' (Spells 17 and 125, and part 1, line 2); here, with no walking legs and with an owl before it, it is not read so. Budge's às-tu-θà"),
("Ruti's words are a challenge:", "The Double-Lion's words are a challenge:"),
# U2: ḏdw ir·k is the imperative with ir·k 'then', spelled and built as in part 1 (line 8)
("'l': \"not · the-nemes · (is)-for-you · speech · (is)-for-you · to · the-limits · of · the-sky\"",
 "'l': \"not · the-nemes · (is)-for-you · speak · then · to · the-limits · of · the-sky\""),
("'i': \"The nemes is not for you; speech is yours as far as the limits of the sky.\"",
 "'i': \"The nemes is not for you. Speak, then, to the limits of the sky!\""),
("nms is spelled as in line 25. r·k 'for you, yours'", "nms is spelled as in line 26. r·k 'for you, yours'"),
("taken as the noun 'speech', from ḏd 'say' (Budge: t'eṭu, 'speech'); it could also be the imperative 'speak!', as in part 1. ir·k is the reed, r and ·k: taken as r·k with the reed in front, as ir for r in line 26, so that it repeats the r·k of the first clause and sets what is granted beside what is denied; it could also be ir·k 'you, then' after an imperative, 'speak, then'; doubtful.",
 "the imperative 'speak!', spelled exactly as ḏdw 'speak' in part 1 (line 8). ir·k is the reed, r and ·k: r with a suffix after an imperative, 'you, then', as in part 1 ('speak for me, then', 'come, then'). Budge reads the noun 'speech' and r·k 'for thee' ('speech is to thee'), which would repeat the r·k of the first clause; but that r·k has no reed, and ḏdw with ir·k after it is the pattern of part 1; doubtful."),
("The speaker may reach the edge of the sky with his voice, but may not wear the crown.",
 "The speaker may make himself heard to the edge of the sky, but may not wear the crown; in the next line he speaks."),
# U3
("iry is spelled as in line 25 (A47, two strokes y and the roll)", "iry is spelled as in line 26 (A47, two strokes y and the roll)"),
# U4: nm 'repeat' is doubtful (house: 'repeat(?)' in Spells 124 and 133); ḏd·n relative form has itf·f as subject; rnpt's t is the ending, not a complement
("'l': \"(iw)-have-repeated · I · to · Horus", "'l': \"(iw)-have-repeated(?) · I · to · Horus"),
("'i': \"I have repeated to Horus what his father", "'i': \"I have repeated (?) to Horus what his father"),
("the sense of nm is doubtful, but it gives", "the sense of nm is doubtful, as in Spells 124 and 133, but it gives"),
("the relative form of the sḏm·n·f, 'what (he) said'.",
 "the relative form of the sḏm·n·f, 'what … said', whose subject is itf·f after the dative n·i (a pronoun dative stands before a noun subject)."),
("(53, 'rnpwt', 'renput', 'l:rnp c:t d', 'rnpt:0-2')", "(53, 'rnpwt', 'renput', 'l:rnp p:t d', 'rnpt:0-2')"),
# U5
("nms is spelled as in line 25. As written, the speaker asks Ruti for the nemes.",
 "nms is spelled as in line 26. As written, the speaker asks the Double-Lion for the nemes."),
("round; since Ruti binds the nemes", "round; since the Double-Lion binds the nemes"),
# U6
("'l': \"says · Ruti · to-me · go", "'l': \"says · the-Double-Lion · to-me · go"),
("'i': \"Ruti says to me: You shall go", "'i': \"The Double-Lion says to me: You shall go"),
("and could close the request of line 29 ('Give me the nemes,' says Ruti to me); but what follows here is plainly Ruti's answer,",
 "and could close the words of line 29; but then they would be the Double-Lion's, which suits Budge's 'I give to thee' rather than the suffixes as written, and what follows here is plainly the Double-Lion's answer,"),
# U7, U10
("now granted by Ruti.", "now granted by the Double-Lion."),
("it is Ruti who commands and binds.", "it is the Double-Lion who commands and binds."),
# U11: the label of iri (a noun before a sḏm·f is not its regular subject position)
("'l': \"commands · he · Ruti · Iahed(?)", "'l': \"commands · he · the-Double-Lion · Iahed(?)"),
("'i': \"Ruti commands (?) that Iahed (?) make a way for me.\"", "'i': \"The Double-Lion commands (?) that Iahed (?) make a way for me.\""),
("'he commands, namely Ruti'", "'he commands, namely the Double-Lion'"),
("'Ruti delays (?)'", "'the Double-Lion delays (?)'"),
("iri is the eye, 'make', a sḏm·f after its noun subject, 'that Iahed make', the clause depending on wḏ;",
 "iri is the eye, 'make': taken as a sḏm·f depending on wḏ, 'that Iahed make', with its noun subject put before it and no suffix ·f written to take it up, as later texts allow; it could also be the participle, 'Iahed is the one who makes';"),
# U13
("'l': \"has-tied-on · Ruti · the-nemes · on-me\"", "'l': \"has-tied-on · the-Double-Lion · the-nemes · on-me\""),
("'i': \"Ruti has tied the nemes on me,\"", "'i': \"The Double-Lion has tied the nemes on me,\""),
("Ruti is the one who binds the nemes", "The Double-Lion is the one who binds the nemes"),
# U15
("'he' is taken to be Ruti.", "'he' is taken to be the Double-Lion."),
# U1 say: house kheperuek
("(21, 'ḫprw·k', 'kheperuk'", "(21, 'ḫprw·k', 'kheperuek'"),
# U20
("'l': \"have-come · I · today · into · the-house · of-Ruti\"", "'l': \"have-come · I · today · into · the-house · of-the-Double-Lion\""),
("'i': \"I have come today into the house of Ruti,\"", "'i': \"I have come today into the house of the Double-Lion,\""),
("'into the house of Ruti'", "'into the house of the Double-Lion'"),
# U25: label the iw + sḏm·f
("with ·i: 'I speak' (Budge: 'shall my words').", "with ·i: iw with the sḏm·f, a statement, 'I speak' (Budge reads a noun, 'shall my words')."),
# U27
("sšpw·f is the sign šsp (O42, approximate), p, w,", "sšpw·f is the sign šsp (O42, approximate), used for sšp, with p, w,"),
# U35: the … in i stood before the name, where nothing is missing; the label of the subject-infinitive construction; the name's place
("'i': \"The Eye of Horus scorches (?) me … Khenty-en-irty … .\"", "'i': \"The Eye of Horus scorches (?) me; Khenty-en-irty, to … .\""),
("It is taken with irt ḥr as its subject and ·i as object (an infinitive with its object suffix), 'the Eye of Horus is scorching me';",
 "It is taken with irt ḥr as its subject and ·i as object: subject and infinitive, with the ḥr of that construction not written (as later texts often leave it out) and the object as a suffix, 'the Eye of Horus is scorching me';"),
("a form of Horus (Budge: Khenti-[àn]-maa). The negative sign",
 "a form of Horus (Budge: Khenti-[àn]-maa). How the name belongs to the sentence is not clear: it may be the speaker naming himself after 'me', a vocative, or the subject of a clause whose end is lost. The negative sign"),
# U40: sṯꜣw·i — an infinitive with an object suffix cannot also take a bare noun subject; the w is the passive sḏm·f
("who-approach(?) · the-mighty-one(?) · tow · me(?) · those-who-know-not · weariness\"",
 "who-approach(?) · the-mighty-one(?) · am-towed(?) · I · (by)-those-who-know-not · weariness\""),
("'i': \"O gods of the Duat, who turn back my face, who draw near (?) the mighty one (?): the Unwearying Ones tow me (?).\"",
 "'i': \"O gods of the Duat, who turn back my face, who draw near (?) the mighty one (?): I am towed (?) by the Unwearying Ones.\""),
("sṯꜣ 'drag, tow', its w perhaps the ending of the infinitive. It is taken, as Budge takes it ('have led me'), with what follows as its subject and ·i as object, 'the Unwearying Ones tow me'; as a sḏm·f it would be 'I tow the Unwearying Ones'; doubtful.",
 "sṯꜣ 'drag, tow'. The w is taken as the ending of the passive sḏm·f, sṯꜣw·i 'I am towed', with the Unwearying Ones after it as those who tow, though in 'by' is not written before them (Budge: 'have led me', with them as the subject). As the active sḏm·f it would be 'I tow the Unwearying Ones'; doubtful."),
# U41: bꜣ ꜥꜣ šfšft is 'the Ram great of dread' in Spell 91 (same signs R7 E10, O29 ꜥ, N37 I9 ×2 F7)
("· for · your-lord · the-Ba · great · of-awe\"", "· for · your-lord · the-Ram · great · of-dread\""),
("for your lord, the Ba great of awe.\"", "for your lord, the Ram great of dread.\""),
("bꜣ 'the Ba' is the incense bowl (R7, not read), the ram bꜣ (E10) and a stroke, in apposition. ꜥꜣ šfšft 'great of awe':",
 "bꜣ 'the Ram' is the incense bowl (R7, not read), the ram bꜣ (E10) and a stroke, in apposition, as in Spell 91. ꜥꜣ šfšft 'great of dread', as there:"),
("The Ba great of awe is the ram, the soul of a great god;", "The Ram great of dread is the ba of a great god, as the ram was the ba of the sun god;"),
# BROADEN rwti: the known entry has only the assessor of Spell 125
(" 'tw': \"also written ṯi, with the tethering rope and the reed\",\n",
 " 'tw': \"also written ṯi, with the tethering rope and the reed\",\n 'rwti': \"also the Double-Lion as a god in his own right, keeper of the nemes in Spell 78 (Budge: Rereti)\",\n"),
]

for old, new in E:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'{n} occurrences of: {old[:90]!r}')
    s = s.replace(old, new)

import re
left = [m.start() for m in re.finditer('Ruti', s) if s[m.start() - 1:m.end() + 1] != "'Ruti'"]
for p in left:
    print('Ruti left in English:', repr(s[p - 50:p + 30]))
open(P, 'w').write(s)
print('applied', len(E))
