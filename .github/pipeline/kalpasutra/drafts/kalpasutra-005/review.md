# Review — kalpasutra-005 (Jinacaritra §§25–30)

## Pass 1

Checked every unit against the established text (source/established/kalpasutra-005.json), the pilot (001), the
published 003 and 004, conventions.md, and Jacobi 1879 (text footnotes pp. 39–41, notes pp. 103–104, glossary,
read from the Wellcome scan; glossary/notes pages are at PDF page = printed + 16 by 1-based count). Edits made by
script (str.replace with single-occurrence asserts); `t` untouched. Tiling re-verified after editing: 44 units
tile the 6 blocks exactly, no unit crosses a block; JSON valid, only fields t/l/i/n.

### Changes (unit · field · severity · what was wrong · what was done)

1. 5 · n · major · "As in §23": the ablative kucchīo and these genitives appear in §21 (004), not §23 (§23 is the
   wonder passage). → "As in §21".
2. 6 · n · major · "As in §23 … where §23 and §30 have -gottassa": Kāsava-gottassa occurs in §21, not §23. → §21.
3. 8 · n · major · "The words of §24 again": je vi ya ṇaṃ … taṃ pi ya ṇaṃ … is in §21 (§24 is ayaṃ ca ṇaṃ … vakkaṃte).
   → §21.
4. 41 · n · major · "Kāsava-gottassa, with o, as in §23" → §21 (same misreference).
5. 9 · n · major · Called khippām eva "probably a misprint". Jacobi's glossary (p. 141, s.v. khippa) enters
   "khippām eva 26, 29, 57, 64": the long ā is his deliberate form of the set phrase. Rewritten to say so.
6. 35 · n · major · Same claim ("probably a misprint for khippam") → refers back to §26 and the glossary.
7. 16 · n · major · Recollected claim that "other Jain texts" have a sixteen-gem list with silver (rayaya, rajata)
   here and that [rayaṇāṇaṃ] may be a slip for it. Nothing in the allowed aids supports it: Jacobi's notes on §27
   quote only the commentary on the samudghāta and the gems as iva; his footnote on [rayaṇāṇaṃ] (§27 n. 6) says
   only "not in M"; his glossary lists rayaya only for §§33–38. Cut to what text and edition show: the word is
   missing in A and C (and M, by the footnote), repeats the first item, and the count 16 excludes it; "Why it
   stands here is not clear."
8. 19, 32 · l, i, n · major · jayaṇa glossed "probably javana, 'speedy'". Jacobi's glossary (p. 145): "jayaṇa
   (jaiṇa) jayana 28" — Skt jayana, not javana. l/i "speedy" → "victorious" (both §28 and §29 lists); note now gives
   Jacobi's jayana, 'conquering, victorious', and says javana cannot be settled from his edition.
9. 21 · n · major · Jambūdvīpa called "the central, ring-shaped continent": in Jain cosmology it is the round
   (disk-shaped) continent; the others are the rings. Corrected.
10. 7 · n · minor · "Gabbhattāe, the feminine -āe form" of Skt garbhatva — garbhatva is neuter, so the label
    contradicted its own etymon. Now: Jacobi's glossary gabbhatta = garbhatva, so -āe is the Ardhamāgadhī dative
    (Skt -āya); the pilot's derivation from feminine -ttā (Skt -tā) noted as giving the same form.
11. 15 · n · minor · Commentary (Jacobi note on §27) misreported: it says gem matter is audārika, and the gems are
    named to show the choiceness (sāratā) of the matter, "as of gems" — not that "the gems name the kind of
    matter". Rephrased to the commentary's reason.
12. 36 · n · minor · "the commentators discuss it, and it is not settled" (why he did not know the moment of
    transfer): not supported by Jacobi's notes or any allowed aid. Cut to "the text does not say".
13. 36 · n · minor · Jacobi's §30 n. 13 says B repeats the three-knowledge passage at the end of §30. Added
    "(and B … has it in both places)".
14. 25 · n · minor · "the sense is that the place is cleansed …" stated as fact though the text says nothing.
    Hedged: "The text does not say where or why; presumably …".
15. 42 · n · minor · "Hastottarā, under which all but the last of the five great events of §1 fall": the text of §1
    says paṃca-hatth'uttare, five under Hastottarā, and the liberation under Svāti. Reworded neutrally: "the events
    of §1 (all but his final liberation, which falls under Svāti)".
16. 43 · n · minor · "The second of the five events of §1" → "The second of the events dated in §1" (same reason;
    avoids contradicting the pilot's own uneven count).
17. 18 · n · minor · "2ttā stands for pariyādiittā" — an invented form; Jacobi's §28 n. 1 shows M writes pariāittā.
    Now: "the absolutive of pariyādiyati … (manuscript M writes it out, pariāittā)".
18. 19 · n · minor · Added Jacobi's §28 n. 5: cheāe lacking in A, B, M, and H has it after caṃḍāe (the order of §29),
    which explains the order difference the draft notes in unit 32.
19. 0 · n · minor · "the speech that opened at the end of the last part": it opened in §22, mid-part (004 runs
    §§17–24). → "opened in §22 of the last part".
20. 1 · n · minor · "the bhikkhāga of §§17–24": bhikkhāga occurs in §§17, 21, 22, 23 only. → "§§17 and 21–23".
21. 42 · l, i, n · style · "lunar mansion" for nakkhatta in the §2 formula; the pilot renders this same passage
    "the-asterism" / "the asterism Hastottarā". Aligned l, i and the gloss in the note to "asterism" (the note's
    general explanation "the nakṣatras … lunar mansions" kept, as the pilot also uses that phrase).
22. 41 · i, n · style · i said "into the womb of … Triśalā" and unit 43 again "into her womb": the womb named twice
    in one sentence. Unit 41 i now "to the kṣatriya woman Triśalā …"; the note sentence "The translation names the
    womb here" removed accordingly.
23. 3 · l · style · "into-some-other such-kind pure-birth-family-lineages": two locatives lacked "into-" where 004
    §21 l marks each. → "into-some-other into-such-kind into-pure-birth-family-lineages".

### Considered and refused

- §30 calendar arithmetic (unit 38): checked. With pūrṇimānta months (as §2's "fourth month, eighth fortnight =
  bright Āṣāḍha" and here "third month, fifth fortnight = dark Āśvina" both require), descent on bright 6 Āṣāḍha
  inclusive: 10 + 4×15 + 12 = 82, the 13th = 83rd. Correct; the assumptions (15 tithis, inclusive count) are stated.
- Unit 37 "rainy season … beginning after the full moon of Āṣāḍha": follows from the fortnight count; kept.
- Unit 5 Jacobi's §26 n. 1 (BCH jāva from Usabhadattassa to je vi): verified on the scan. Kept.
- Unit 32 C adds vīivayamāṇe (§29 n. 5); unit 19 vīi- in E, H (§28 n. 8); unit 36 E, M at end of §30 (§29 n. 12);
  unit 41 Jacobi's note 30 on Kāsava-gotta; unit 14 commentary on the daṇḍa; unit 18 ducca < *dvitya, unit 37 tacca
  (note 28); unit 24 osovaṇī = avasvāpinī (glossary): all verified. Kept.
- Unit 1 vaṇīmaga "usually set beside Sanskrit vanīpaka": not in Jacobi's glossary, but a standard lexical equation
  and phrased as such, not as Jacobi's. Kept.
- Unit 1 hedge on jāva-māhaṇa ("what it skips … is not clear"): appropriate; kept.
- Unit 11 "and said" in i where the text has only ’ tti: tti closes spoken words; 002 renders tti kaṭṭu after speech
  "with these words". Acceptable; kept. Restored joy chain and añjali match 002 §§8, 12 and 003 §15 verbatim.
- Unit 13 seven samudghātas, vaikriya body of gods and hell-beings; unit 18 uttara-vaikriya beside the birth body;
  unit 36 three knowledges from conception: standard Śvetāmbara doctrine, correctly stated. Kept.
- Unit 31 "the ā printed long" in jām/tām eva: ā is etymological (yām, tām); the phrase is neutral. Kept.
- Unit 38 "the numeral bāsīi … stands without the instrumental ending": bāsīiṃ has no -hiṃ; acceptable. Kept.
- Unit 39 i "had compassion on him" while note says whose welfare is unstated ("most likely the Jina's"): the note
  carries the hedge; kept.
- Unit 16 i "the sixteen" for the figure 16: the note explains it is the manuscripts' count; rendering the count in i
  is reasonable. Kept.
- Unit 42 "Hastottarā … the mansion next to Hasta": correct (Uttaraphalgunī precedes Hasta); Jacobi's glossary and
  commentary give uttaraphalgunī. Kept.
- Names: Hariṇaigameṣin, Śakra, Indra of the gods, king of the gods; teṇaṃ kāleṇaṃ formula (units 36, 37); ṇaṃ in l;
  2 ttā "having …" / "and having done so": all consistent with 001–004 and conventions.md.
- Not this pass's file but noted for the caller: establish-log.md "Unsure" still calls khippām a possible misprint;
  Jacobi's glossary settles it (deliberate form).
