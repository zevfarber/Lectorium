# Drafter notes — cid-tiradas-150-150a

25 units, 64 verses (3508–3570, with 3525b), all in tirada 150 (first part). The part begins after the lost folio that
follows v. 3507 and ends at v. 3570; tirada 150 runs on in the next part from v. 3571.

## How `t` was cut
The cutting script `build.py` and the unit data `units_src.py` are in
/tmp/claude-0/-home-user-Lectorium/d8bd631e-4af0-51dd-b30d-00f6ba4a2f38/scratchpad/d150a/ (run from
.github/pipeline/cid). The script reads the `label<TAB>text` lines of packet.md; each unit names a first and last
label, and `t` is those lines joined by "\n", never retyped. It asserts: 64 verses, labels exactly 3508–3570 with
3525b after 3525; every verse used once, in order; 1–4 verses per unit; #l lines == #t lines; i and n non-empty, no
newline; notes ≤ 1500 chars (longest 1365, the first); NFC; JSON round-trips.

Title/part follow 149-149b and 104-104b: "… (tirada 150, first part, lines 3508–3570)" and
"Tirada 150 (first part) · … (lines 3508–3570)".

Cuts follow Pidal's punctuation. Single-verse units where the line stands alone: 3522 (indented, the court breaks up),
3523 (introduces the speech; 3523–3526 would be 5 lines), 3533 (indented, the time-leap), 3544 (indented, the vigil).

## Rubric (PDF 349, printed p. 345, small caps), read on the scan
"El rey admira a Bavieca, pero no lo acepta en don.—Ultimos encargos del Cid a sus tres lidiadores. Tórnase el Cid a
Valencia.—El rey en Carrión. Llega el plazo de la lid. Los de Carrión pretenden excluir de la lid a Colada y
Tizón.—Los del Cid piden al rey amparo y salen al campo de la lid.—El rey designa fieles del campo y amonesta a los de
Carrión.—Los fieles preparan la lid.—Primera acometida. Pedro Vermúdez vence a Fernando."
"Ultimos" has no accent in the small caps. The first note quotes the portion up to "Colada y Tizón" (what this part
covers) with an English version, and says the rest belongs to the next part. Note: the king's admonition at
vv. 3559–67 here is to the Infantes about the swords; the rubric's "amonesta a los de Carrión" seems to fall after
3570 (next part), so it was not quoted for this part.

## Lost folio
PDF 348–349 (printed 344–345): after v. 3507 italic prose of the Crónica de Veinte Reyes — the Çid gives the envoys
mounts and sends them off; the king rides out with his nobles; at Zocodover (footnote *) bids the Çid run Babieca;
the Çid demurs, the king insists "por mi amor"; under the tirada 150 heading two more prose lines: "El Çid remetió
entonces el cavallo, e tan de rezio lo corrió, que todos se maravillaron del correr que fizo." Then v. 3508. The first
note says the folio is lost, Pidal fills it from the Crónica de Veinte Reyes, gives this outline, and that it is left out.

## Assonance
ó; ó-e counts: varones (3525b, 3563), guarnizones (3538), albores (3545), omnes (3546), Ordóñez (3553).

## Indents seen
3522, 3533, 3544 (noted in their units). 3508 follows the prose directly.

## Footnotes read (PDF 349–352) and quoted in the notes
- 3509: "sant Esidre el de León, v. 1342."
- 3513: "Sobre este mover el caballo, o arremeterlo, como dice la Crónica de Veinte Reyes, v. 1592."
- 3514: "en moros ni en cristianos, 'en ninguna parte'. Comp. 145."
- 3519: "'para vencer en campo y ser perseguidor'." (label's 9 is oddly cut but legible)
- 3528: "'Hemos tomado la obligación y queda a nuestro cargo'."
- 3542: "'El propósito (comp. 2073) fue malo, que lo otro (es decir, la ejecución del mal designio) no se empezó'."
- 3544: "Para la vela de las armas, v. 3049."
- 3545: "'La noche ha pasado, ya rompe el día'."
- 3549: "'para procurar el derecho y jamás la injusticia'."
- 3550: "meterse en armas, vestirlas, v. 986."
- 3551: "'los tres están preparados'; comp. 3058-59."
- 3558: "'mas no se lo aprobó'."
- 3559: "'No exceptuasteis ninguna [espada] cuando tuvimos la corte'. Me parece más natural esta interpretación de
  ninguna (atendiendo al otro femenino buenas las, que sigue), que no la que como dudosa doy en el Cantar 319₁₄;
  ninguna [cosa], 'nada', tenida en cuenta por Adam … y por Bertoni … La Crónica General: …" — first sentence quoted,
  the rest summarized (Adam/Bertoni's German/Italian and the Crónica General quotation left out for length).
- 3563: "huebos vos es que lidiedes, 'es preciso que lidiéis', v. 123."
- 3566: "'no nos culpéis'."
No footnote to 3513's "al corredor", 3517 tollies, 3518 cum ést, 3554 pleyto, 3562 Levad.

## Points in the text
- 3527 "¿Por qué lo dezides, señor!" kept as printed, explained.
- 3529 vencidos (c) / 3566 vençidos (ç) — both noted.
- 3544 belaron with b — noted, with Pidal's vela note.
- 3521 somo' nos = somos nos.
- 3525b b-line noted.
- Whole-word restorations noted: [yo] 3515, [mio vassallo de pro] 3525, [sos] and [acordados] 3539, [ningun] 3549.
  In `l`: [I], [my vassal of worth], [their], [agreed], [no]. Letter restorations plain in `l`; names keep their form
  (Per Vermu[doz], co[m]de rendered "count").
- House: Babieca (i), Per Vermudoz, Count García Ordóñez, Saint Isidore, castigar "instruct", ricos omnes "noblemen",
  valer "help", the en buen ora formula, Infantes of Carrión, riebto/rebtar "challenge/blame".

## Readings left uncertain (flagged in the notes)
1. 3513 al corredor — "at the run/full gallop"; exact shade not glossed by Pidal.
2. 3517 tollies — taken as apocopated imperfect subjunctive (tolliesse), 1st person "if I took"; form/person ours.
3. 3518 cum ést — "as this (one) is" (ést = este, verb understood; or ést = es); compressed, our reading.
4. 3529 ca de vencidos no — ca with adversative force "but not"; rendered "but not defeated".
5. 3551 se acuerdan — Pidal 'are ready'; "of one mind" also possible; i holds both.
6. 3554 Andidieron en pleyto — "set about pleading their case"; no note.
7. 3562 Levad — read as imperative "up, rise"; no note.
8. 3564 nada non mancará por los del Campeador — "nothing will be wanting on their side"; our reading.
