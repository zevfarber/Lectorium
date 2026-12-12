# sinuhe-04, half 2: drafter's notes for the reviewer (packet w260–w566, Maspero p. 14 l. 1 – p. 16 l. 2)

Sources: `scripts/words-2.spec` and `scripts/units_text_2.py`. `HALF=2 python3 build.py` runs clean and gives
**43 units and 303 words** (307 packet groups, 4 joins, no splits), 1028 signs, in the packet's order. I also ran
selfcheck.py against units-half2.json (on a scratch copy). The only errors were the expected ones for a half: the
sign sequence covers only w260–566, and titleEn and part are missing (half 1 writes them). It found no morph-cover,
det/tr or say errors, and no multi-sense lemma is left without a morph gloss. build.py was not edited.

Episode content: the end of Sinuhe's boast (pp. 14.1–2), his prayer to the god and to the king (p. 14.2–14), the
narrative of the king's reply and gifts (p. 15.1–4), and the decree up to "join the companions" (p. 15.4 – p. 16.2).
`p: true` is set on three units: the prayer (w275), the narrative (w405 ist rf) and the decree heading (w446 mitt n wḏ).

## Joins and splits
- **w299+w300 → ms·kwi** "I was born" (p. 14 l. 5). The packet divides it as ms·k + wi. "msi·k wi" ("you bore me")
  gives no sense in "the land in which ___ in it", so I read the stative with ·kwi (k, w, A1).
- **w303+w304 → m-sꜣ** "after", the compound preposition (Ani lemma m-sꜣ).
- **w418+w419 → wn·in**, the sḏm·in·f of wnn (Maspero prints in apart).
- **w536+w537 → tp·s m** "her head (is) as". The packet group S29 G17 gives no word, so I split it as ·s (with tp)
  and m. build.py cannot both join and split, so the whole pair is one word with three lemmas (tp, ·s, m).
- Groups kept whole although they hold two words, because the print stacks their signs and cut_q cannot split a stack:
  `ir n·i` (w279), `di n·i` (w309), `n wḏꜣ` (w388), `ḏd n` (w407), `mitt n` (w446), `ib r·k` (w525) and `ir n·k` (w551).
  Their readings contain a space, as Ani's "sp sn" and "rḫ sn" do.

## House points applied
- The forearm of rdi/di is read as D37 by sense: w281, 287, 309, 443, 481, 492. The notes say that the type prints it
  without the loaf.
- ḫꜣst / ḫꜣswt "foreign land(s)". ṯnw "Tjenu (?)" at w490, where no r is written.
- King's names: nswt-bity, sꜣ-nht, imn-m-ḥꜣt, ꜥ-ẖnwty, rwty, smr, šmsw and ẖnw are coded and read as in sinuhe-01. The
  new names are ḫpr-kꜣ-rꜥ "Kheperkare", ꜥnḫ-mswt "Ankhmesut", nbty "the Two Ladies" and sꜣ-rꜥ "son of Ra".
- Honorific transposition is noted where it occurs: rꜥ in ḫpr-kꜣ-rꜥ, msw nswt (w438–439), wḏ nswt (w468–469) and
  ḫr nswt "from the king" (w426–427).
- Spelling-only signs keep phon + tr but stay out of `reading`:
  - w in wrš, ntf, wḏ and mr
  - the two reeds in sḫꜣw·i
  - the second t of kmt (w353)
  - the flat arc (X1) over pr·i
  - the forearm in mi (w302) and in qdm
  - W24 in nḏ·i
  - V1 in nnw is coded D, because it has no value
- Restored signs: bw (w340, both signs), ·i of ib·i (w384), im (w432, both), S29 V28 of both sḥ (w498, w513), and dpw
  (w535, all three).
- n sḏm·f is read as the past negation (w506 n wꜥꜣ·k, w510 n mdw·k). Two places need more: w377 n sḫꜣ is read as a
  lasting state (?), and w523 n tf is marked (?).

## Misprint rule (signs kept, reading corrected)
- **w285 smwn·k.** The print has s-w-wn (quail chick, not owl), which gives no word. I read smwn, the particle
  "surely", after Maspero's samounou. Maspero himself takes it as a verb, "favoriser (?)".
- **w390 n.** A lone n stands between sb·sn and wi. It is not read, so the print's sb·sn n wi becomes sb·sn wi (?).
  The alternative is a misplaced sḏm·n·f n.
- **w463 imn-m-ḥꜣt.** The signs give good Egyptian and are kept. In this place, however, the decree should name the
  reigning king, Senwosret I, whose other names (Ankhmesut, Kheperkare) the titulary gives. The titulary unit (w456–467) marks this (?).

## Least certain readings (all marked (?) in l / i / n)
1. **w260 stꜣ "drag (oneself) along".** The F18-coded sign carries the word, and the reading follows Maspero's satâou.
   The sense in the couplet is a guess.
2. **w295 dꜥbt "cleansing".** The reading and sense rest on Maspero. ptr wrt is read as an exclamation: no r "than"
   is written, so I did not read a comparison.
3. **w302 mi "come!".** The forearm is not read. In the same unit, m-sꜣ pw "after this" uses pw as a noun.
4. **w312–319 irt·f mi ḫt … sfn·n·f.** The infinitive, "in the same way" and the verb sfn are all uncertain.
5. **w319 sfn, w323 dqr.** I took both as relative sḏm·n·f forms with the god as subject ("afflicted", "drove
   away"). Maspero takes dqr as intransitive "flee". Maspero's n. 1 ("doubtful groups") falls just here.
6. **w331–332 ntf ḥtp.** This is either a cleft sentence or a pronoun with the stative.
7. **w341 ḥw·n·f tꜣ "struck the ground".** I took it as "set foot (?)". Who "he" and "him" are in this unit is not
   settled.
8. **w376–378 irty·i n sḫꜣ "my eyes do not remember (?)".** The sense is unclear.
9. **w380 nnw "are weary".** The second sign (coded V1) has no match. The reading rests on the A7 classifier.
10. **w386–388 tkn wi n wḏꜣ "I am near to setting out (?)".** The tall cone (coded Aa28) is read as the fire-drill
    ḏꜣ. Maspero instead takes tkn as transitive.
11. **w370 ntt·f.** The ·f is read as anticipating iꜣw.
12. **w397–404.** I read msw·s as a direct genitive after nfrt, but it may instead open a new clause. sb·s nḥḥ ḥr·i
    "may she pass eternity over me" has the queen as subject (·s, a single S29).
13. **w407 ḏd n.** I read a passive sḏm(w) + n "to", not ḏd·n ḥm "His Majesty said". The genitive n of ḥm (n)
    nswt-bity is unwritten.
14. **w418–421 wn·in ḥm·f hꜣb·f.** This is sḏm·f after wn·in, not the usual ḥr + infinitive.
15. **w491–501 ḫꜣst di·n tw ḫꜣst n ḫꜣst.** One ḫꜣst too many for a simple reading. I take the first as the subject
    put in front.
16. **w517–518 ṯꜣst n·k.** I read "your words". In w521–525 (int·f as a narrative infinitive; n tf ib r·k "no heart
    started up against you"), the sense is uncertain.
17. **w535–537 dpw tp·s m nswyt nt tꜣ.** dpw is Maspero's conjecture, and none of these words has a Glossaire entry
    citing the line (nswyt included).
18. **w544 wꜣḥ·k.** "Set aside" (Maspero: abandon) or "lay up". In ntt·sn / ꜣwt·sn, the referent of ·sn is open.
19. **w357 nḏ·i.** The pot W24 is unread.
20. **w296 ḫꜣt·i.** I read it as ẖꜣt "corpse" (the Ani lemma), but it is spelled with M12 ḫꜣ, so the reading keeps ḫ.

## Lemmas
I used 160 lemmas, 50 of them not in known-lemmas.json. Of these 50, 31 have an entry in the Ani glossary, and I
reused those spellings: stꜣ mrt pr wsḫ sḫꜣ ḥtp ẖꜣt m-sꜣ smnḫ mr min wdb ḥtpt nḏ ḫrt ḥnwt iḫ rnpi iꜣw irt nni wrd tkn
nḥḥ sꜣw mitt rꜥ ḏt sr mn sn.

19 are new to the project: wꜥr (also used by half 1), smwn, ptr (also half 1), dꜥbt, sfn, dqr, nḥ, wgg, ḫpr-kꜣ-rꜥ,
ꜣwt, ꜥnḫ-mswt, nbty, wꜥꜣ, iṯn, ṯꜣst, tfi, dpw, nswyt, špss.

Some Ani keys are a different word with the same spelling. For these, every occurrence carries a morph gloss for the
sense used here, and the glosser should write the sinuhe entry for that sense:

| Lemma | Ani sense | Sense here |
|---|---|---|
| sꜣw | Sais / guard | "make wide" |
| ḥnwt | deceit | "mistress" |
| nḏ | protect | "ask after, greet" |
| sn | two / brother | "kiss" |
| dpw (key chosen to avoid Ani's dp) | Dep, a place name | "band, diadem (?)" |

Known lemmas used in a new sense (each with a morph gloss, for `__broaden__`):

| Lemma | Known entry | Sense here |
|---|---|---|
| gꜣw | Gau; half 1 has "bull" | "lack" (n gꜣw "for lack of") |
| ḫr | — | the preposition "from beside" (ḫr nswt) |
| ḥr | — | "Horus" (the Horus name) |
| wꜣi | — | the participle "one far off" |
| ḥtp | — | the noun "grace, favour" (w280, w311) |
| ẖr | — | "under, in (a state)" and "with (bearing)" |
| pw | — | "this" as a noun after m-sꜣ |
| iwi | — | the imperative mi |

## Small source points
- The cartouches are not coded, as in earlier parts.
- Maspero's footnotes on pp. 14–16 are all reflected in the notes:
  - p. 14 nn. 1–3
  - p. 15 nn. 1–4, with n. 2 (the incomplete cobra of ḏt) in the titulary unit
  - p. 16 n. 1, the iw·s correction at sn·k
- No footnote in this half says the text leaves PB.
- The part ends at smrw (w566). The notes say that sinuhe-05 begins with M17 G43 (iw min …) on p. 16 l. 2, as a new
  sentence.
