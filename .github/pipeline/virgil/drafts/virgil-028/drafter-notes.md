# virgil-028 (G. IV.116–227) — drafter's notes

39 units; paragraphs at 116, 149, 191, 219 (p:true on each, made by make_units.py; no unit crosses one). Cuts are listed at the
head of draft.py. `t` cut by virgil_lib.cut; no `sc` written. `titleEn` and `part` carry "G. IV.116–227". make_units.py printed
no SPEAKER / CROSSES / LINE COUNT / TOO LONG warning. Notes 44–119 words. No dash in the part; 118–122 and 153–157 are five lines.

## Print issues (for the reviewer / QUESTIONS.md)
- **202 *refigunt*** — a Latin word ("unfasten, take down"), but against the sense: the bees *sufficiunt* (replace) king and people
  and rebuild their halls. Read as a dropped *n* for *refingunt* ("fashion anew"). Rule 5b: `t` as printed, `l`/`i` read
  *refingunt*, the 200 note opens "The print has 'refigunt'…, a misprint for 'refingunt'…, corrected here". Both forms scan
  (*rĕfīgunt* / *rĕfīngunt*), so only the sense decides: **a reading call for the owner** — if he prefers to treat *refigunt* as a
  genuine variant rather than a misprint, the note's first sentence and `l`/`i` ("remake", "rebuild") change.
- **215 *admiruntur*** — not a Latin form; a misprint for *admirantur* (one letter). Rule 5b: `t` as printed, `l`/`i` corrected, the
  215 note opens with the print's reading. The elision list names the printed form (*illum admiruntur*). Glosser: the form
  *admiruntur* will need an entry saying the same.
- **170 *ac*** and **203 *saepe*** — small letters after a full stop: Greenough's habit (virgil-003 ruling); `t` as printed, noted
  in passing in the 170 and 203 notes.
- No missing marks found. 207 *neque enim… aestas* is a parenthesis marked only by commas: `l` keeps the commas, `i` brackets it.
  215 *custos,* (comma where some texts have a semicolon) is sound and kept.
- Not misprints (the edition's spellings): *intiba* (120), *cumbae* (195), *umeris* (217), *eduramque* (145), *ignavum* (168; Aen.
  1.435 has *ignavom*), *mirabere* (197).

## Reading calls, for the owner to overrule
- 120 *potis* = *pōtīs*, abl. pl. of *pōtus* "drunk" (the metre requires long *ō*; *pŏtis* "able" does not scan).
- 152 *pavere* = *pāvērunt* from *pasco* "fed" (the metre requires long *ā*; *păvēre* "to fear" does not scan).
- 116–117 *ni traham… festinem* with *canerem / tacuissem*: present subjunctive in the *ni*-clause, read as vivid (he is actually
  furling sail now).
- 134, 139–140 *carpere*, *abundare*, *cogere* taken as historical infinitives with *primus*.
- 144 *seras… ulmos* = elms already grown when transplanted; 145 *spinos… pruna ferentes* = blackthorn grafted with plum.
- 162 *Narcissi lacrimam* = the narcissus's sap; 160 *gluten* = bee-glue (resin), as in virgil-027.
- 170 *lentis massis* ablative of material.
- 178 *quamque* in apposition to *apes*; 179 *Grandaevis… curae* double dative, infinitives also subjects.
- 197 *adeo* stressing *illum*; 198 *concubitu* dative with *indulgent*.
- 205 *generandi… mellis* gerundive, not gerund + object.
- 211 *Medus Hydaspes*: the Hydaspes is an Indian river; "Median" read as loose for "Eastern".
- 219–227 read as one stretch of reported speech after *dixere* (221), *deum* acc. sg. (not gen. pl.); 223 the list summed up in
  *quemque*.
- 129 the three uses the land would not serve (*iuvencis*, *pecori*, *Baccho*) are tied in the note to the subjects of Books I–III.

## Outside claims kept general (no ancient author named)
Tarentum founded by Spartans, Oebalus a Spartan king (125); Corycus in Cilicia, how the old man came to Italy "not said" (127);
Paestum's twice-blooming roses (119); the myrtle loving the shore (124); the infant Jupiter, the Curetes and the bees (149–152);
Cecrops and Hymettus honey (177); bees' pollen on their legs (181); bees carrying pebbles as ballast, "ancient writers believed"
(194–196); bees gathering their young from flowers, "ancient writers believed" (200); the "king" really a queen (218); the
Cyclopes forging Jupiter's thunderbolts under Etna (170); the doctrine of a divine mind in all things, given to unnamed
"philosophers", ether as the stuff of soul (219–222).

## References checked
In source/virgil-greenough.json: G. 2.41 (*da vela*), G. 2.541 (*spatiis*), G. 2.536 (*Dictaei regis*), G. 1.127 (*in medium
quaerebant*), Ecl. 1.24 (*sic parvis componere magna solebam*), Ecl. 4.51 (identical to G. 4.222). In
../aeneid/source/aeneid-greenough.json: Aen. 1.430–436 (431–432 *gentis adultos / educunt fetus*, 433 *dulci distendunt nectare
cellas*, 434–435 = G. 4.167–168 with *ignavom*, 436 = G. 4.169), Aen. 8.449–453 (*ventosis* for *taurinis*, *antrum* for *Aetna*,
*multa vi* for *magna vi*, *massam* for *ferrum*), Aen. 6.724–727. Our published English for those Aeneid lines (aeneid-005,
aeneid-061) was read and `i` here kept distinct from it.

## Advisory
None. Checked against the Advisories section of ../aeneid/conventions.md: no sexual violence and no graphic detail. 197–199 says in
three abstract phrases that bees do not mate or give birth (no detail); 203–204 and 217–218 the bees' deaths are told in a phrase.

## Scansion (for the reviewer; nothing written to scan-fixes.json)
Packet flags none. I ran scan_latin.scan_line (report only) on all 112 lines: none UNRESOLVED; nonzero costs at 120, 125, 136,
137, 142, 148, 160, 163, 174, 176, 180, 186, 189, 192 (1.5, *Euris*), 196, 200, 209, 210, 218 (1.5, *obiectant*), 222, 224 — all
read right by me **except 200**: the scanner makes *sŭāvibus* four syllables and shortens the preposition *ē* (vē-r(um) īp | s(ae) ē
fŏ-lĭ | īs nā | tōs ĕ sŭ | ā-vĭ-bŭs …). Proposed: vē-r(um) īp | s(ae) ē fŏ-lĭ | īs nā | tōs ē | swā-vĭ-bŭs | hēr-bīs (S D S S D S,
14 syllables), *suavibus* with consonantal u. Lines to hand-check first:
- Greek *eu*: 192 *Euris* (one syllable). Initial *Ae-/Oe-*: 125 *Oebaliae*, 173 *Aetna*, 210 *Aegyptus*, 220 *aetherios*.
- *deinde* two syllables: 161 (unelided), 225 (elided into *ac*). 222 *terrasquē* long before *tr* (as Ecl. 4.51).
- 200 *suavibus* three syllables (*sw-*), with *verum ipsae e* double elision. 195 *instăbilēs* short *ă*, *cumbae* elided.
- 135 *hiems* and 156 *hiemis* (two and three syllables). 212 *una est* prodelision. 207 *neque enim* elided, *-nim* long before *pl*.
- 120 *pōtīs*, 152 *pāvēre* (above). 127 *Cōry̆cium* four syllables, *cui* one. 183 *ferrugineos* five syllables. 148
  *praetereo* elided into *atque*. 224 *tĕnŭēs* three syllables. 186 *ubi e* elided.
- My own hand scansion of every line found a six-foot fit with these readings; no hiatus found in the part.
