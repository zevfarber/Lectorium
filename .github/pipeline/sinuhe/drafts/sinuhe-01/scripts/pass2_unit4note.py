"""Reviewer pass 2: unit 4 note trimmed under the 1600-char warning; mꜣꜥ-ḫrw reference made honest."""
import json, os
P = os.path.join(os.path.dirname(__file__), '..', 'units.json')
u = json.load(open(P))
s = u['sentences'][4]
R = [
 ("bꜣk 'servant' is the jabiru G29 (bꜣ) with k and the seated man; n 'of' (the water sign n) is the genitive written out as a word.",
  "bꜣk 'servant' is the jabiru G29 (bꜣ), k and the seated man; n 'of' (water n) is the genitive."),
 ("is said of the dead: here of Senwosret, long dead when this copy was made.",
  "is said of the dead: here of Senwosret (or of the queen), long dead when this copy was made."),
 ("(no exact code; Z1 as approximation)", "(approx Z1)"),
 ("a Z-shaped classifier that may be the hill-country N25 or the pyramid O24; approx", "a Z-shaped classifier, N25 or the pyramid O24, approx"),
 ("ḥmt nswt 'king's wife' is again written king-first; ḥmt is the well N41 (ḥm), t and the woman.",
  "ḥmt nswt 'king's wife', king-first again: the well N41 (ḥm), t and the woman."),
 ("The next group is uncertain: Maspero's type prints a flared cup on a bar with a triangle inside (coded W11, an approximation), t, two strokes and the house;",
  "The next group is uncertain: a flared cup on a bar with a triangle inside (approx W11), t, two strokes and the house;"),
 ("wrt ḥswt 'great of favour' is adjective + noun: wrt (the swallow wr, r, t) agrees with her; ḥswt 'favour' is ḥ,",
  "wrt ḥswt 'great of favour', adjective + noun: wrt (swallow wr, r, t) agrees with her; ḥswt is ḥ,"),
 ("It is read here with Maspero as nst 'seat' (?), the first sign taken as a form of the seat-sign, with t, two strokes and the house as classifiers, and nswt written first by honour:",
  "It is read with Maspero as nst 'seat' (?), the first sign taken as a form of the seat-sign, t and the rest as classifiers, nswt written first by honour:"),
 ("the head F12 (wsr) with s, r, t, then the bolt s and n; said Senwosret.", "the head F12 (wsr), s, r, t, then the bolt s and n."),
 ("Maspero explains the 'seat' as the part of the palace where the queen lived; it is rendered 'the royal quarters' (?).",
  "Maspero explains it as the queen's part of the palace: 'the royal quarters' (?)."),
 ("The name is made from ẖnm 'join, unite' and swt 'places'; Maspero takes it as the name of the pyramid of Senwosret I.",
  "The name is made from ẖnm 'unite' and swt 'places'; Maspero takes it as the pyramid of Senwosret I."),
]
for a, b in R:
    assert s['n'].count(a) == 1, a
    s['n'] = s['n'].replace(a, b)
assert len(s['n']) <= 1600, len(s['n'])
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print(len(s['n']))
