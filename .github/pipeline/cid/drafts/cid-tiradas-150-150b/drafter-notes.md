# Drafter notes — cid-tiradas-150-150b

28 units, 75 verses (3571–3645), all in tirada 150 (second part, to its end). No new tirada: the first note says
tirada 150 continues (assonance ó, ó-e counting) and quotes the remainder of the rubric with an English version.

## How `t` was cut
Script `build.py` and unit data `units_src.py` in
/tmp/claude-0/-home-user-Lectorium/43c3c147-c33e-5312-8578-6508c3d8c9f2/scratchpad/d150b/ . The script reads the
`label<TAB>text` lines of packet.md; each unit names first and last label; `t` = those lines joined by "\n", never
retyped. Asserts: labels exactly 3571–3645; every verse once, in order; 1–4 verses per unit; #l lines == #t lines;
i and n non-empty, no newline; notes ≤ 1500 chars (longest 1018); NFC; JSON round-trips.
Cuts follow Pidal's punctuation and his paragraph indents (3571, 3582, 3604, 3610, 3623, each said in the note).
3581 (the king's reply) is joined to 3579–80; 3603 (narrative after the king's speech) to 3600–02; 3642–45 one unit
(3642 runs into 3643 with a comma). The charge formula 3615–19 split 3615–16 / 3617–19 to stay within 4 lines.

## Rubric (remainder, PDF 349, printed 345) quoted in note 1
"Los del Cid piden al rey amparo y salen al campo de la lid.—El rey designa fieles del campo y amonesta a los de
Carrión.—Los fieles preparan la lid.—Primera acometida. Pedro Vermúdez vence a Fernando."

## Footnotes read on the scan (PDF 353–356) and quoted
- 3575 "besámosvos las manos que, 'os pedimos que', v. 179."
- 3576 "'amparadnos en justicia, no pretendemos ninguna injusticia'."
- 3578 "'no sabemos qué maquinarán ellos o qué no maquinarán'."
- 3580 "'mantenednos en justicia'."
- 3583 "a vigor, 'con presteza', v. 1671."
- 3589 "'los tres están puestos de acuerdo'."
- 3590 "'fuese a herir al suyo', esto es, a su contrario; so-ve, so, 'suyo', con la e paragógica de que ponemos aquí
  otra muestra." (fuese unaccented, checked at zoom 3)
- 3593-94 "'El rey les designó fieles para declarar lo justo y no otra cosa, que no disputen con ellos sobre sí o
  sobre no'."
- 3599 "los adux a salvo, 'los traje bajo mi salvaguardia'; recuérdese 3476-79, 3488."
- 3605 "'quitábanse del campo'."
- 3606 "'a todos los seis que son', 'a todos ellos'; compárese 2988."
- 3607 "'que quien saliese de los mojones sería vencido por ello': comp. 3667."
- 3608 "esconbrar, 'despejar, dejar libre un lugar'. No significa que 'las gentes se reúnen alrededor de seis astas
  de lanza' (como cree Corominas, Rev. de Legislación, 1900, p. 400), sino que se apartan alrededor del campo, con la
  orden de no acercarse a los mojones en una distancia de seis astas de lanza." (Corominas in small caps; headword
  esconbrar with n, checked at zoom 3)
- 3610 "Se echaba a suertes cada una de las mitades del campo en que cada bando de los combatientes debía colocarse,
  y se procuraba que ambas mitades estuviesen en iguales condiciones de luz; esto se conseguiría dividiendo el campo
  por un diámetro que siguiese la dirección de Oriente a Poniente." (debía, conseguiría accented, zoom 2.4)
- 3619 "dond eran movedores, 'cuando se pusieron en marcha'."
- 3622 "'los espectadores pensaban que a cada instante caerían muertos los combatientes'."
- 3625 "'sin ningún pavor'."
- 3629 "'firme estuvo… no se ladeó por eso'."
- 3635 "'los dos dobleces se le desmallan y el tercero quedó sin romper'."
- 3636 "Tal fué la violencia del golpe, que, aunque la loriga no se rompió del todo, entró por la carne con las ropas
  que tenía debajo. Para belmez, v. p. 105."
- 3640 "copla debe ser 'cola'; 'por las ancas del cavallo' dicen las Crónicas prosificando este pasaje."
- 3643 "conuvo, 'conoció'."
- 3644 "Al darse por vencido, reconoce por su boca la verdad de las inculpaciones que le hizo Pedro Vermúdez; comp.
  3350."
Also read and quoted, as Pidal's 3636 note sends there: p. 105 of his introduction (PDF 109, "Valor arqueológico"):
the shield hung "al cuello (1509, 2450, 3584)", is "embraza[do] … apretándolo contra el corazón (715, 3615)", the
bloca "adorno metálico en el centro", the loriga "a veces tenía tres dobleces, para más defensa (3634)", the belmez
"túnica acolchada (3073, 3636)".

## Readings left uncertain (said so in the notes)
1. 3590 fos — form fo + s(e) (preterite), Pidal glosses as subjunctive 'fuese'; sense follows Pidal.
2. 3593–94 que non varagen con ellos — who may not dispute with whom; we take it: the parties with the judges.
3. 3597 fiziérades — -ra form read as 'you could have fought (it)' (king's offer of Toledo, v. 3465).
4. 3604 y — read 'and'; 'there' possible.
5. 3620 tiéne[t] — Pidal's restored -t; no note; "old third-person ending" offered as our guess.
6. 3628 el astil le quebró — whose shaft: taken as Fernando's own lance breaking on Per Vermudoz.
7. 3636 guarnizón — read as lining/trimmings of the under-garments (house glossary 'equipment, fittings').
Points without a Pidal note but not flagged as uncertain: 3595 sedien 'were' (perhaps 'were seated'), 3602 non avrá
buena sabor 'will fare ill'.

## House renderings used
"my Çid" in i; Per Vermu[doz] "Per Vermudoz"; Ferrá[nt]/Ferrán Go[n]çal[v]ez "Fernando González" in i (manuscript
form in l); [don] Pero "Don Pero"; Tizón; mojones "boundary-markers"; valer "help"; riebto/rebtar "challenge";
seños "one each"; çinchas "girths"; desmanchar (Pidal 'desmallar'); Fevos "behold"; nos = non + se; tenendos
metathesis; paragogic -e plain in l (Campeador[e], so[ve], Carrion[e], son[e], non[e], Alfonss[e], vos[e], yo[ve],
sabor[e], el[le]); names keep their bracketed form in l.

## Proposed for conventions.md
- fi[d]el/fi[d]eles of the combat "judge(s)" in `l`, "judges of the field" in `i` at first (Pidal's rubric "fieles
  del campo"), then "judges"; mojones "boundary-markers" (then "markers" in `i`); el so / al so of the opponent "his
  own (man)" (Pidal 'al suyo … a su contrario', v. 3590); a vigor "briskly/swiftly" (Pidal 'con presteza'); copla of a
  horse "crupper" in `l`, "tail" in `i` (Pidal 'cola'); belmez "padded tunic" (Pidal 'túnica acolchada'); bloca
  "boss"; dobles de loriga "thicknesses of the hauberk"; conuvo "knew, recognized" (Pidal 'conoció'), from
  cid-tiradas-150-150b.
