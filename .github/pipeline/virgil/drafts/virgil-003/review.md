# virgil-003 (Ecl. III) — adversarial review, 2026-12-05

Two full passes over all 56 units (grammar and claims in `n`; `t`→`l` word by word; `l`↔`i`; remembered English;
speech marks and speaker prefixes; the drafter's rule-5b cases; advisory; scansion of all 111 lines by hand against
the scanner). Edits made by script (`virgil_lib.jdump`), applied to `units.json` and, with the same substitutions, to
`draft.py`, which now regenerates the same `l`/`i`/`n` (checked). No `t`, `ln` or `p` touched (verified field by field
against a copy taken before editing); every `l` has as many line breaks as its `t`; no `sc` key. With the new
scan fixes, `build_virgil.py` builds (scanner report: none) and `validate_virgil.py` prints PASS (four note-length
WARNs, at 40, 49, 78, 104); the build outputs written during that test were reverted.

## Changes to units.json — pass 1

| ln | field | before → after | severity |
|---|---|---|---|
| 3 (l. 6) | n | "'pecori et' is read 'pecor' et' (elision)" → not elided: a hiatus at the mid-line pause, the long final i of *pecori* keeping its length; with the i elided the line will not scan (*pĕcŏris*, both first syllables short). Matches new scan fix E3.6 | major |
| 49 | n | "'vocaris', 'you call (me)', the 2nd person singular present of 'voco'" — the present active is *vocas*; *vocāris* here is the syncopated future perfect (= *vocaveris*), "wherever you call (me)" | major |
| 80 | l, n | Drafter's rule-5b "misprint" (full stop after *imbres* read as a comma) **refused**: Greenough begins a sentence without a capital after a full stop 37 times in the Eclogues (E1.42, E2.7, E2.11, E2.20 …), so the small *arboribus* is no evidence, and a stop here gives sound Latin (line 81 takes *triste* [est] over). Print kept: `l` "rainstorms." restored; note now says Greenough's stop is kept and the list runs on in sense. `i` (one English sentence) left | major |
| 102 | l, n | Same: "haerent. nescio … a misprint for 'haerent; nescio', corrected here" **refused** — two complete sentences, and the small *nescio* is Greenough's habit. `l` "cling;" → "cling."; the misprint sentence cut, and the note ends "Greenough begins the new sentence at 'nescio' without a capital, as he often does." | major |
| 2 | l | "lately to me handed it over Aegon" → "handed over" ("it" added in `l`) | minor |
| 2 | n | "The line begins and ends with the owner's name" (it begins *Non, verum*) → "comes twice, in mid-line and at the end" | minor |
| 7 | n | "Line 8 has no verb" (it has *novimus*) → "The clause 'qui te' in line 8 has no verb" | minor |
| 7 | n | "the taunt is that Menalcas was used by another man" → "had taken the passive part with another man, a disgrace in ancient eyes" ("used" implied coercion the Latin does not; see advisory) | minor |
| 12 | l | "you broke and his arrows;" → "you broke, and the arrows;" ("his" added) | minor |
| 12 | n | "'quae' is a connecting relative, the object of 'dolebas'" → an ordinary relative, neuter plural summing up bow and arrows as things, object of *vidisti* and *dolebas* (no new sentence begins) | minor |
| 19 | n | *se proripit* "literally 'dragging himself forward'" → "'snatching himself forward' ('pro' + 'rapio')" | minor |
| 21–22 | l | "was he not to give back that one, / which my … pipe, goat?" made *ille* the goat, against the note (*victus* agrees with *ille*, Damon) → "was he not to give back, that man, / which my … pipe, the goat?" | minor |
| 21 | n | "'ille… quem… caprum' — … 'that goat which…'" (same confusion) → "'quem… caprum' — antecedent drawn into the relative clause ('the goat which…'), the whole clause the object of 'redderet'" | minor |
| 23–24 | l | "himself admitted it, but to give it back" → "himself was admitting, but to give back" ("it" ×2 added; imperfect) | minor |
| 33 | n | added: *iniusta* is three syllables, in-jus-ta, consonantal i after the prefix (matches new fix E3.33) | minor |
| 49–51 | l | "no one with your voice you challenge" → "with voice" ("your" added) | minor |
| 53–54 | l | "in your senses these things deepest" → "in the senses" ("your" added) | minor |
| 64 | n | "in Theocritus (Idylls 5 and 6) apples are thrown at herdsmen" → "(Idyll 5, at a goatherd; Idyll 6, by Galatea at the Cyclops's flock)" (Id. 5.88; 6.6–7); "not the sea-nymph of Theocritus's Idyll 11" → "not Theocritus's sea-nymph" (the apple-throwing Galatea of Id. 6 is the nymph) | minor |
| 66 | n | "Delia is Diana … Some ancient readers took Delia instead for a girl's name" → Delia may be Diana or simply a girl of that name; commentators have taken it both ways (the attribution to "ancient readers" could not be checked) | minor |
| 66 | i | "so often that by now even Delia is no better known to my dogs" ("even" presupposes the goddess) → "my dogs know Delia no better than they know him" | minor |
| 74 | n | Misprint accepted, but the argument "whose first word 'si' is lower-case" is no evidence in this edition → "the question runs on into line 75 — 'si…', the condition on which 'quid prodest' turns, belongs to it" | minor |
| 84 | n | added: *Pierides* has four syllables, Pī-ĕ-rĭ-dēs (matches new fix E3.85) | minor |
| 86–87 | l | "that already with its horn may butt and with its feet that may scatter" (one *qui*, two "that") → "already with its horn may butt and with its feet which may scatter" | minor |
| 86 | n | "'nova carmina' — 'new songs', poetry in the new manner" → "poetry of his own, perhaps in the new manner" (softened) | minor |
| 90 | n | "bad poets hostile to Virgil and his friends" → "bad poets and, by the ancient commentators, as enemies of Virgil" (attributed) | minor |
| 94 | n | the ram "has fallen into the water" → "has been in the water" (the fall is a guess) | minor |
| 96 | n | *reice* "two syllables, the first long, as if spelt 'reiice'" (*reiice* would be three syllables) → "the metre makes it two syllables, rei-ce, the first long and the i a consonant" (matches new fix E3.96) | minor |
| 1 | i | "Tell me, Damoetas, whose flock is this? Is it Meliboeus's?" → "Tell me, Damoetas — whose is this flock? Does it belong to Meliboeus?" (close to a familiar version); `new-renderings.md` row updated | style |
| 10–11 | i | "with a spiteful pruning-hook" → "with a pruning-hook, out of pure malice" (echo) | style |
| 10 | n | *mala* "in the ablative, with a short a" → "its first a short (mălā)" (the final a is long) | style |
| 16 | i | "when thieves make so bold?" → "when thieves have the nerve for things like this?" (echo) | style |
| 17 | i | "while Lycisca barked her head off?" → "set up a great barking?" (modern-casual) | style |
| 19 | i | "…together!”, you were hiding" → "…together!” — you were lying hidden" (punctuation; contraction) | style |
| 26–27 | l, i, n | "to murder song" / "murder a pitiful tune on a squeaking straw" / "to murder a tune" → "to ruin utterly song" / "make a wretched mess of a song on a squealing straw" / "to make a wreck of a song" (distinctive echo of a familiar version) | style |
| 29–30 | i | "she comes to the milking-pail twice a day and feeds two calves from her udder" → "she gives milk at the pail twice a day and still has udder enough to suckle twins" (near-verbatim echo) | style |
| 33–34 | i | "and a hard stepmother, and the two of them count the flock twice a day, and one of them the kids as well" → "and a stepmother who is hard on me, and twice every day the two of them count the sheep, and one counts the kids besides" (echo) | style |
| 68 | i | "gifts ready for my love … where the wood-pigeons have built their nest high in the air" → "a present ready for my Venus: I have marked the place myself, high in the air, where the wood-pigeons have heaped up their nest" (echo; keeps *meae Veneri*, *congessere*) | style |
| 70 | i | "I have done what I could … and tomorrow I will send ten more" → "It was all I could do … gathered from a wild tree in the woods, and tomorrow another ten will follow" (echo) | style |
| 76 | i | "Send Phyllis to me, Iollas; it is my birthday. When I sacrifice a heifer for the harvest, come yourself." → "It is my birthday, Iollas: send me Phyllis. When I offer up a heifer for the crops, then come in person." (near-verbatim echo) | style |
| 78–79 | i | "“Goodbye, goodbye, my handsome Iollas.”" → "“Beautiful one, goodbye — goodbye, Iollas.”" (echo; follows the Latin order and *formose* as at 2.17) | style |
| 92 | n | "is where the proverbial English 'snake in the grass' comes from" → "is the source usually given for the English proverb" | style |
| 100 | i | "The same love is the death of the herd and of the herdsman." → "One and the same love is killing the herd and the herd's master." (echo) | style |
| 102 | i | "Somebody's eye, I don't know whose, is putting the evil eye on my young lambs." → "Some eye or other — whose, I cannot say — is casting a spell on my young lambs." ("eye… evil eye") | style |
| 106 | n | "generally agreed to be the hyacinth" → "usually taken to be" | style |
| 108 | i | "is not my business" → "is no task of mine" (register); `new-renderings.md` row updated | style |

## Changes to units.json — pass 2

| ln | field | before → after | severity |
|---|---|---|---|
| 84 | n | "'nostram… Musam' … frames 'amat… rustica'" (*amat* stands before *nostram*) → "frames 'quamvis est rustica'" | minor |
| 78 | n | "'Iollas' says Phyllis loves him best" (the line says *he* loves *her*: *Phyllida amo*) → "'Iollas' says he loves Phyllis above all others, and she him (she wept to see him go)" | minor |
| 49 | n | the pass-1 *vocaris* sentence trimmed back to the drafter's length ("best taken as the shortened future perfect … (= 'vocaveris')") | — |

Pass 2 otherwise re-read every unit after the edits: framing claims (lines 7, 10–11, 17, 38–41, 68–69, 82, 100, 108),
elision claims, every `l` against its `t`, every speaker prefix and the two printed speeches; nothing else found.

**Totals (findings): major 4, minor 25, style 18** (the 26–27 row is one finding over three fields). `new-renderings.md`: rows 3.1 and 3.108 updated; the others (3.60, 3.64–65,
3.93, 3.111) checked for echo and kept.

## scan-fixes.json (15 lines added: E3.4 … E3.96)

All 111 lines scanned by hand against the scanner. Only 72, 76 and 79 were flagged COSTLY; **eleven of the fifteen
wrong scansions were not flagged** (cost below the threshold), mostly long monosyllables or long vowels read short.
- **Scanner wrong, fixed (14):** E3.4 (*nē*, *mē* long, *sĭbĭ*: scanner had ne, me short, si long); E3.6 (hiatus *pecorī | et*: scanner elided it and made pe and co long); E3.17 (*tē*, *vīdi*, *Dāmōnis*: scanner had ego long, te and vi short); E3.33 (*in-iūs-ta*, consonantal i after prefix, as Aen. 1.27); E3.44 (*nōbīs*, *Alcĭmĕdōn*: scanner had no, bis short and ci, me long); E3.59 (*dīcētis*: scanner had di, ce short and ti and the a of *amant* long); E3.63 (hiatus *laurī | et*, *suāve* two syllables: scanner elided, made su-a-ve three and ve, ru long); E3.64 (*Mālō mē Galatēa*: scanner had lo, me short, Ga long, te short); E3.76 (*Ĭōlla* three syllables, as E2.57); E3.79 (hiatus *vale | inquit*, e shortened, *Ĭōlla* three syllables); E3.81 (*nōbīs*, *Ămăryllidis*, as E1.31); E3.85 (*Pīĕrĭdēs*, four syllables: scanner ran Pie- together and made ri long); E3.90 (*nōn ōdit*, *ămet*: scanner had non, o short and dit, a long); E3.96 (*rēice* two syllables and the preposition *ā* long: scanner read re-i-ce and so made *ā* short and the *mi* of *flumine* long).
- **Scanner right, entered as "confirmed by hand" to clear the COSTLY flag:** E3.72 (*quotiens* three syllables, *Galatēa*, prodelided *est*).
- Drafter's metre claims checked and confirmed: *Damoetā* (1, 58: the third foot needs it long); *sequēre* future (58: *sĕquĕrĕ* will not scan); *deinde* two syllables (58); hiatus *lauri et* (63); hiatus *vale inquit* with the e shortened (79); *reice* two syllables (it is line **96**, not 97); *nescio* with short final o (103); *Aegonis* (2): initial *Ae-* read as a diphthong, the scanner is right.
- Checked and left to the scanner (correct): every other line, among them 2 (*Ae-* twice), 7 (*obicienda*: ō-bĭ-cĭ- gives the same quantities as ob-ji-ci-), 25–26 (*t(u) illum*, *ill(um) aut*, *t(u) in*), 29 (*eg(o) hanc*), 34, 43/47, 45 (*circ(um) est*), 46 (*Orphĕă*, no Greek *eu* in the accusative), 49 (unchanged by *vocari*/*vocaris*), 52 (cost 1.2, correct), 58 (unchanged by *Darmoeta*: Dar- long by position as Dā- by nature), 60 (*Ab Iove*, consonantal I), 69 (*āĕriae*), 78, 84/86/88 (*Polli(o)* elided), 95 (*ăriēs* three syllables), 101, 102, 109 (*hīc*). No word in the poem has Greek *eu*; the only consonantal i after a prefix that the scanner missed is 33.

## Refused / not changed

- Rule-5b cases accepted: **49 *vocari* → *vocaris*** (a dropped letter; *vocari* has nothing to depend on); **58 *Darmoeta* → *Damoeta*** (a stray letter); **74 full stop after *Amynta* → comma** (the stop splits a question from its own *si*-clause and the sense allows no other reading). Refused: 80 and 102 (above).
- Attributions verified from memory and kept: Id. 4.1–2 (whose cattle? Aegon's); Id. 5.41–42 for the sexual taunt; Id. 1.27ff. (the deep ivy-wood cup); Id. 3.10–11 (ten apples, more tomorrow); Id. 17.1 and Aratus, *Phaen.* 1–3 (*ek Dios archōmestha*; streets full of Zeus); Idylls 5 and 8 as amoebean contests; Conon of Samos and the Lock of Berenice; Eudoxus and Aratus as guesses for the second figure; the *cuium* parody in the Donatus Life (*Dic mihi, Damoeta, cuium pecus anne Latinum? …*), which also supports "country speech"; *lycisca* as wolf–dog cross (Isidore 12.2.28, citing Pliny); the Twelve Tables' penalty for cutting another's trees (Table VIII; Pliny *NH* 17.7); Servius on Caelius of Mantua at 105 (with Asconius's story that Virgil set a puzzle for the grammarians — not added); Pollio's command north of the Po (stated as "ancient commentators say"); Horace on Pollio's tragedies (*Odes* 2.1.9–12, *Sat.* 1.10.42–43); Mevius in *Epode* 10; AI AI / AIAS on the hyacinth (Ovid, *Met.* 10.215, 13.394–398); Hyacinthus a king's son.
- 6 `l` "and strength from the flock and milk": the first *et* may join to *mulget*; kept, the note gives "both… and".
- 19 *tempora quae… haberet* as an indirect question on *descripsit*: defensible; kept.
- 22 *meruisset* "subjunctive by attraction": one standard account (virtual indirect speech is another); kept.
- 43/47 `l` "my lips" and `i` "put my lips to them": the possessive is English idiom for a body part, and the `i` is dictated by *labra admovi*; kept. 95 `l` "his fleece" (*vellera*, the note says plural for singular) and 99 `l` "our palms": kept on the same ground.
- 64–65, 60, 93, 111 house renderings: checked for echo and kept.
- `i` checked for echo and kept: 2, 3–6, 7–9, 12–15, 21–22, 23–24, 25–26, 28–29, 32, 35–37, 38–39, 40–42, 44–46, 47–48, 49–51, 52–54, 55–57, 58–59, 62–63, 72–73, 74–75, 80–81, 82–83, 84–85, 86–87, 88–89, 90–91, 94–95, 96–97, 98–99, 104–105, 106–107, 109–110.
- Speech marks: correct as drafted. The turns are not quoted (speaker prefixes instead, as in 001); the two printed speeches (19–20, the shout; 79, Phyllis's farewell) keep Greenough's “ ” in `t`/`l` and carry “ ” in `i` (as Ecl. 1.46). Speaker prefixes are on the first `i` of each of the 50 turns and on no continuation unit (the build checks this and passes).
- **Advisory: none, agreed.** Lines 7–9 hint at a sexual act between men; nothing is shown, nothing is graphic, and nothing in the Latin makes it forced, so neither trigger in the Aeneid rule (sexual violence always; graphic detail rarely) fires. The note says plainly what the taunt is (not bowdlerized); its wording "used by" was changed because it implied coercion the text does not state. (`claude/content-advisory.md` is still absent; the Aeneid summary was applied, as in 002.)
- Note lengths: the validator WARNs on four notes (40, 49, 78, 104; 141–159 words). Left; this review lengthened only the 78 note, by a few words.

## Unresolved — for the orchestrator / owner

- **Rule 5b record:** this work has no emend list, so the three accepted corrections (3.49 *vocari*→*vocaris*, 3.58 *Darmoeta*→*Damoeta*, 3.74 stop→comma) need a `QUESTIONS.md` entry as 2.24 had; and the refusals at 3.80 and 3.102 (Greenough's own stops, kept) are worth a line, since later drafters may read his small letters after full stops as misprints again.
- **gloss.json `vocari`** (the glosser's file, not edited here) parses the corrected form as present passive "'you are called'"; the note now takes *vocaris* as the shortened future perfect (= *vocaveris*, "wherever you call me"). The glossary entry should say so.
- **Scanner heads-up for later Eclogues:** the COSTLY flag missed 11 of 15 wrong lines here. It reads long monosyllables and long vowels short (*mē*, *nē*, *tē*, *nōn*, *nōbīs*, *mālō*), elides at a mid-line hiatus (*pecori et*, *lauri et*), and makes *Iollas* two syllables and *Pierides* three. Every line needs a hand scan, not only the flagged ones.
