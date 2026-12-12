# sinuhe-03 — drafter's notes for the reviewer

Output: `units.json`, 69 units and 363 words (367 established groups, with 4 joins), 1330 signs. The signs, q, approx and
ln were copied from packet.md by `scripts/build.py`, so no sign was retyped. The readings, say, roles and morphs are in
`scripts/words.spec`, and the cuts and l / i / n in `scripts/units_text.py`. `scripts/selfcheck.py` gives 0 errors and
0 warnings: the signs match the packet and the established file, and hooks.assemble + r3lib.common_checks +
hooks.validate pass with a stub glossary and B7 treated as known. After any review edit to units.json, these scripts are
out of date (see scripts/README.md).

Episode: "Praise of the king, a life in Iaa, and a challenge (Maspero pp. 8–12)". The units are cut by sense, because
there are no verse-points in this stretch. `p: true` is set on the first unit and where a speaker or the narrative turns:
Amunenshi's answer (p. 9 l. 7), the narrative (p. 9 l. 9), the army command (p. 11 l. 1), the champion (p. 11 l. 8) and
the ruler's consultation (p. 11 l. 12).

## Joins and splits
- w71+w72 → wnnty·sy (p. 9 l. 7). Maspero prints the participle ending si as its own group.
- w180+w181 and w190+w191 → ḥrw-r "besides" (p. 10 ll. 4, 5).
- w222+w223 → ḥr·i "with me" (p. 10 l. 8).
- No splits. w166 ir·n·i is kept as one group: the q stacks ir over n. Maspero's "irou-néi" is his transliteration of
  ir·n·i, as his same spelling at w204 (ir·n·i rnpwt ꜥšꜣwt) shows.
- w359 rqt-ib is one packet group with two lemmas (rqt + ib). Its q is "—" in the packet, so no q is carried.

## House points applied
- Forearm of rdi / di: coded D37 (tr di, or d in dd) at w28, 92, 102, 157, 229, 233, 255 and 300, as decided. The notes
  say that the type prints it like the ꜥ arm.
- ḫꜥw·f (w17): the notes say that Maspero restored it by conjecture (PB l. 69 lacks it). It is not marked as restored,
  because it is unbracketed, as QUESTIONS says.
- Restored glyphs: w198 ḫt (all four signs: Maspero's restitution of the scribe's blank) and O22 of w334 sḥ (printed
  hatched). The signs Maspero supplies without brackets (S29 X1 Q3 of stp w163; N35 A1 of nḥm·n·i w279; A1 of ꜣḫ·n·i
  w293; S29 V28 of sḥ) are not marked as restored, as in sinuhe-02 (only psg's N35, a restored blank, was marked there).
  Each note says whose signs they are.
- A spelling-only w keeps phon, tr w and is left out of the reading: imi (w56). In the same way, a spelling i is left out
  of dnm (w234). That is an extension of the w rule, so please check it.
- ṯnw "Tjenu (?)" (no r written) at w254 and w311. The plural tꜣw (w40) is shown by repetition: log tꜣ + det.
- Numerals: only wꜥ (w25), said "wa", used as a noun ("the one alone"). There are no num glyphs.

## Least certain readings (all marked (?) in l / i / n)
1. w280 ꜥmt·sn: the first sign (coded Z11) has no value ꜥm. The reading rests on Maspero's âmouîtiou. The sense "food,
   provisions" is taken from the classifiers; Maspero's sense is "servants, dependents".
2. w221 ꜥb·f / w225 sꜥb·i: P6 (normally ꜥḥꜥ) is given tr ꜥ, after Maspero's âbou / sââbou. The other reading is ꜥḥꜥ "stop,
   stand", with the post (D58, approx) not read.
3. w83 rwḏ·f: T12 is chosen for the sound (QUESTIONS lists it). w306 is spelled rwd (D46).
4. w271 sdꜣdꜣt "trembling": both ꜣ are unwritten (Maspero sâdoudouît). The sense of the whole clause, ḥr smw ḫnmwt·s, is
   also unclear.
5. w54 hꜣ n·f: read as the imperative "go down to him" (?). Maspero has "descendre, aller contre". The signs give good
   Egyptian, so the misprint rule was not applied.
6. w42–45 n kꜣ·f ḫꜣswt mḥtt: the sense is unclear.
7. w23 msyt "births" (lemma msi, not msyt "supper"). w21 sꜥšꜣ msyt is also unclear in sense.
8. w248 ḏꜣsi·n·i: both reading and sense rest on Maspero's zââsouî.
9. w242 štm: Maspero also marks it with a query.
10. w238 ꜥwꜣ: read as the passive participle, "the one robbed". With Maspero's sense it would be "the robber".
11. w356 ꜥꜣ·f: the door-leaf O31 is read ꜥꜣ, against Maspero's sbꜣ.
12. w346 ink (W24 V31 A1, Maspero noukou). w308 iwt (D54 as the log iw; the packet calls the reading unclear).
13. w289 nmtwt·i (the hooked-peak sign coded D54, no Glossaire entry). w334 sḥ "counsel" (Maspero "conseil (?)").
14. w0: the low X1 after ḥꜥꜥ·s is given phon t and is not read. It is inside the ḥꜥi morph.
15. w214 dꜣir: an X1 before the classifier is not read. w78 ḥm: a D36 after it is not read.
16. w185 grg·tw: the sense "prepare" (?) is Maspero's. The t is read as the tw of sḏm·tw·f at w185, w188 and w196.

Interpretive choices to check: w46 ir·n·tw·f (t = tw); w157 and w300 rdit·f, read as narrative infinitives; w208 ḫpr,
read as a stative with its ending unwritten; w114 n "towards" (not the genitive, because ny cannot follow a noun with a
suffix, as the sinuhe-02 review said); w194 A1, read as ·i "my hounds"; w321 s = sy (3rd fem. sg. dependent pronoun);
"his errands" (w366) taken as Amunenshi's.

## Lemmas not in known-lemmas.json (76)
ḥꜥi pẖr ṯꜣy rnnwt swḥt ḫꜥw ḏr msi sꜥšꜣ swsḫ tꜣš rsy mḥty imi šni wꜣi tm bw sḏm·in·f rwḏ mk ẖrd mni stp iꜣꜣ dꜣb iꜣrrt
irp bit bꜣq dqrw it bdt ꜥqw mint ẖrt iwf ꜣpd ꜣšr ḥrw-r ꜥwt grg wꜣḥ inw ṯsm sꜥb ibi dnm nḥm ꜥwꜣ štm sḫsf ḏꜣsi ṯsw hd
sdꜣdꜣ smw ḫnmt ẖry ꜥmt ꜣḫ qn iwi mṯꜣ imꜣw pry dr sy sḥ nḏnḏ wsṯn ꜥfꜣy wn inbt rqt wpwt

Of these, 38 already have an entry in the Ani glossary, and those spellings were reused: pẖr swḥt ḏr msi rsy imi wꜣi tm
bw mk ẖrd mni irp bꜣq it bdt ꜥqw ẖrt iwf ꜣpd ꜣšr ꜥwt grg wꜣḥ ṯsm nḥm ꜥwꜣ smw ẖry ꜣḫ qn iwi dr sḥ nḏnḏ wsṯn wn wpwt.
The other 38 are new to the project.

For the glosser's `__broaden__`, these known sinuhe lemmas are used here in a new sense. Each occurrence carries a morph
gloss:
- ḫr: the particle "now, so" (ḫr ḥm).
- ꜥꜣ: "here" (adverb, w86) and "door" (w356).
- ḫt: "tree" (w139) and "thing(s)" (w198).
- smꜣ: "kill" (w281) and "ally" (w348).
- tr: the enclitic particle (w347).
- sbi: "pass through" (w357).
- nty: ntt "that, since" (w81) and nt (w353).
- n: "towards" and "for (love of)".
- r: "against".
- ḥqꜣ: the verb "rule" (w33).
- wr: "eldest".
- grg: the Ani entry is "lie", and the sense here is "equip, prepare".
- ẖry: the Ani entry is "lower", and the sense here is "dependent".
- sḥ: the Ani entry is "booth", and the sense here is "council".
- ꜣḫ: the verb.

## New signs (not in the sign glossary; signs.py has not been run)
- B7 (w101 wrt: a seated figure on a chair with something in its lap, the nearest code; approx). It is the only sign the
  packet marks with *.

## Small source points
- Maspero's Glossaire cites ramouîtou at p. 10 l. 10. It is at p. 10 l. 8 (QUESTIONS).
- The footnotes are cited in the notes where they bear on a reading: p. 9 nn. 1–3, p. 10 nn. 1–4 and p. 11 nn. 1–3.
