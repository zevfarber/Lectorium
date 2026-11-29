# Drafter notes — cid-tiradas-151-152

35 units, 83 verses (3646–3730), tiradas 151 (10 units, 24 verses) and 152 (25 units, 59 verses). The last part
of the poem.

## How `t` was cut
Script `build.py` and unit data `units_src.py` in
/tmp/claude-0/-home-user-Lectorium/5cbce469-0443-54a2-8cfd-8bbbe40520e5/scratchpad/d151/ . The script reads the
`label<TAB>text` lines of packet.md (83); each unit names first and last label; `t` = those lines joined by "\n",
never retyped. Asserts: every verse once, in print order (3662 between 3659 and 3660); concatenation of all `t` ==
all packet verses; 1–4 verses per unit; #l lines == #t lines; i and n non-empty, no newline; NFC; JSON round-trips.
Longest note 1236 chars. Cuts follow Pidal's punctuation and his paragraph indents (3657, 3668, 3693, 3698, 3708,
3717, 3726, each said in the note). 3657–59 + 3662 make one unit (the transposed line closes the sentence); 3678 +
3680 one unit (3679 printed nowhere); 3729 and 3730 are separate units so that the 3730 note can carry both explicits.

## Rubrics (read on the scan)
- Tirada 151 (PDF 357, printed 353): "Martín Antolínez vence a Diego."
- Tirada 152 (PDF 358, printed 354): "Muño Gustioz vence a Asur González. El padre de los infantes declara vencida la
  lid.—Los del Cid vuelven cautelosamente a Valencia.—Alegría del Cid.—Segundos matrimonios de sus hijas.—El juglar
  acaba su poema."

## Footnotes read on the scan (PDF 357–362, strips at zoom 2.4, single words at 4) and quoted
- 3651 "Este *casco de somo* parece una parte del yelmo, o el yelmo mismo."
- 3652 "*moncluras*, voz desconocida que parece significar las correas con que el yelmo se ataba al almófar."
  (almófar has a print blemish on the m)
- 3655 "'le rayó los pelos'; *ráxo* de *raer*, no de *rajar*."
- 3659 "*tornasse*, 'tornarse'."
- 3662 "*ensayava*, 'empleaba', v. 2376."
- 3666 "'refrena el caballo, y apartándolo de la espada, lo sacó de los mojones'. El que salía de los mojones quedaba
  por ese solo hecho vencido (v. 3607), sin necesidad de que él se confesase tal, como hacen los que caen dentro del
  campo, 3644, 3697. Por eso, en cuanto el infante se sale de los mojones, el rey y los fieles declaran terminada la
  lid." (salía accented, checked at zoom 4)
- 3672 "'como se arregló con Asur'."
- 3685 "'dió con él un tirón, lo removió de la silla'."
- 3689 "'Recobró la lanza (volvió a usarla) y se puso sobre él'."
- 3691 "Asur perdió el habla a causa de su herida, y no pudiendo darse por vencido, va a ser muerto por Muño. El padre
  de Asur (p. 24) le salva la vida declarándole vencido; comp. nota a 3350." (p. 24 = introduction, not used)
- 3693-94 "'El rey mandó despejar el campo; él tomó para sí las armas que allí quedaron'. Según las Partidas, las
  armas y los caballos de los vencidos por alevosos eran incautados por el mayordomo del rey."
- 3707 "*siquier*, 'aun'."
- 3709 "'muy gran pesar tienen de lo que han recibido'. 'del castigo que han recibido'."
- 3715 "*heredad quita* es heredad libre de gravámenes. El Cid habla con ironía. Recuérdese que los infantes, al sacar
  a sus mujeres de Valencia con intención de ultrajarlas, decían al padre que las llevaban a posesionarlas de las
  heredades de Carrión, v. 2563-68. Estas heredades tenían, pues, para las hijas del Cid el gravamen de la afrenta, y
  ese gravamen queda redimido ahora con la venganza."
- 3721 "'con mayor honra'. En el matrimonio se consideraba muy principalmente la *ondra* que de él resultaba, v. 1888,
  1929, 3453, 2188, 2077. La frase *mugier a ondra* equivale a 'mujer legítima', 3400, 3421, 3439, 2233."
- 3724 "En el año 1140, estando para darse una batalla entre el rey navarro García Ramírez (nieto del Cid, v. 3420) y
  Alfonso VII el Emperador de Castilla, cesó la guerra por mediación de parientes y obispos, conviniéndose el
  casamiento de dos niños: de la princesa Blanca de Navarra, biznieta del Cid, con el heredero de Castilla, Sancho. De
  este matrimonio, consumado en 1151, nació Alfonso VIII, primer rey de Castilla descendiente del Campeador. Las hijas
  de Alfonso VIII llevaron la sangre del Cid a la casa real de Portugal, en 1208, y a la de Aragón, en 1221. El verso
  que comentamos tiene su más solemne confirmación cuando Carlos V expedía una real cédula en 1541, "mirando a que el
  Cid es nuestro progenitor" (BERGANZA, *Antigüedades*, I, 547 *b*)." (Berganza in small caps)
- 3727 "*cinquaesma*, 'la pascua de Pentecostés' llamada así porque, según las Partidas, "es a cincuenta días del día
  de pascua mayor, la de cuaraesma". El Cid murió el año 1099, pero el día no se sabe: en el mes de julio, según la
  Historia latina del héroe; en 10 de julio, según la Crónica Particular del Cid; en 15 de mayo, según la Primera
  Crónica General, o en 29 de mayo, domingo de Pentecostés, según nuestro poeta."
- 3730 "El copista Pedro Abad puso este explicit al códice conservado: / Quien escribió este libro / del dios paraiso.
  / Per Abbat le escrivió en el mes de mayo, / en era de 1345 años. / Es decir, año de Cristo 1307. Una mano posterior
  añadió otro explicit, en el mismo siglo XIV, que parece propio para que un juglar recitador de poemas lo dijese a
  sus oyentes: / El romanz es leído, / dadnos del vino; / si non tenedes dineros, / echad allá unos peños, / que bien
  vos lo darán sobr'ellos. / *Romanz* es neologismo desconocido al autor de Mio Cid, quien usa sólo las voces *cantar*
  y *gesta*. Tanto los poetas como los recitadores y los copistas, pedían *vino* en pago de su obra. También es
  conocida la costumbre de dar al juglar, en vez de dinero, *peños* o prendas, que consistían en galas y alhajas; el
  juglar vendía luego esas prendas para convertirlas en dinero y en vino: 'que bien os lo darán (el vino y los
  dineros) a cuenta de ellos (esto es, de los *peños*)'." (paraiso unaccented; XIV in small caps; leído read with an
  accent at zoom 4, faint; pedian/vendia/consistian accents not certain in the last paragraph, which is only
  summarised in English in the note, not quoted)

**For the owner/reviewer:** Pidal's footnote here prints the date of the colophon as "era de 1345" = AD 1307.
conventions.md ("The manuscript and honesty") gives it as "era de mill e CC XLV" (AD 1207). The note quotes Pidal as
printed and says "the date as Pidal prints it here"; it does not reconcile the two. Someone should decide whether
conventions.md or the note needs a line on this.

## Structure
- 3662 printed between 3659 and 3660 (label and footnote both 3662): print order followed, number kept, said in the
  note to 3657–3662 (no footnote gives Pidal's reason). 3663 printed nowhere; nothing missing.
- 3679 printed nowhere; 3680 follows 3678 across the page turn; nothing missing (note to 3678/3680).
- 3674 ends with a full stop although the sense runs into 3675; 3702 opens lower case after a full stop; both said.
- 3726 second hemistich wholly italic → [mio Çid de Valençia señor], said as Pidal's restoration.

## Readings left uncertain (said so in the notes)
1. 3652 moncluras — Pidal's "voz desconocida"; 'straps' is his guess.
2. 3659 tornasse de cara — turning to face Martín or turning away; i "to turn about".
3. 3665 deste espada — este before feminine espada; explained as analogy with el espada, Pidal silent (no
   "uncertain" flag, but stated as "apparently").
4. 3680 [cr]ebanto — printed without accent; read as preterite crebantó; misprint or not uncertain.
5. 3715 Agora las ayan quitas heredades de Carrión — whose estates/who "they" are; Pidal followed, said uncertain.
6. 3730 explicit "Quien escribió este libro / del dios paraiso" — English is our reading of an elliptical line.
Not flagged but judgement calls: 3668 venid vos addressed to Martín Antolínez; 3681 subject of nol pudo guarir taken
as the shield, of priso as the lance; 3687 la lança = the head as against the astil; 3699 subject of diessen salto
left unsaid (the men of Carrión).

## House renderings used
"my Çid" in i; Dí[a]g Gonçal[v]ez "Diego González"; [Don] Martin[o] "Don Martín"; A[n]ssu[o]r Gonçal[v]ez "Asur
González"; Gonçal[v]o A[n]ssu[ó]rez "Gonzalo Ansúrez" in i (as at 3009), the note saying he is the Infantes' father,
"Count Don Gonzalo" elsewhere; fi[d]eles "judges"; mojón "boundary-marker" (l), "markers" (i); guarnizón "fitting" in
l, "harness" in i (as 3636); bloca "boss"; valer "help"; ensayar (Pidal 'empleaba', his 2376 sense); rastar "remain";
debdo "duty"; félos "behold"; R[o]y Díaz "Ruy Díaz"; don Elvira "Doña Elvira"; Navarra/Aragón "Navarre/Aragon";
Valençia la mayor "Valencia the great"; en buen ora / buen[a] naçió formula; grado al Criador "thanks (be) to the
Creator"; paragogic e plain in l (el[le] "he"); whole restored words bracketed in l ([Don], [don], [mio Çid de Valençia
señor]); letter restorations plain in l, names keep their brackets.

## Proposed for conventions.md
- guarnizón of armour pierced by a lance (vv. 3676, 3681) "fitting" in `l`, "harness" in `i`, as at 3636; mesurar
  "draw away" (Pidal 'apartándolo', v. 3666), kept apart from mesurar "scout" (v. 1513); encamar with an object
  "dislodge" (Pidal 'lo removió de la silla', v. 3685); biltança "disgrace"; heredad quita "estate free of charges"
  (Pidal's note to 3715); cinquaesma "Pentecost"; nuevas of the hero (v. 3729) "deeds" in `i`; razón (v. 3730) "tale";
  Gonçal[v]o A[n]ssu[ó]rez "Gonzalo Ansúrez" in `i`, the father of the Infantes ("Count Don Gonzalo" kept where he is
  co[m]de don Gonçal[v]o), from cid-tiradas-151-152.
