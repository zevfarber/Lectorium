# Drafter notes — cid-tiradas-149-149b

43 units, 99 verses (3409–3507), all in tirada 149. This part continues tirada 149 from cid-tiradas-144-149a, which
stopped at v. 3408, and ends at v. 3507, where a manuscript folio is lost.

## How `t` was cut
The cutting script is `build.py` and the unit data is `units_src.py`, both in
/tmp/claude-0/-home-user-Lectorium/6d55a6f3-cf21-54c4-8f39-d68451b2c2da/scratchpad/d149b/. Run the script from
.github/pipeline/cid. It reads the verse lines (`label<TAB>text`) of packet.md. Each unit is given as a first and a
last verse label, and `t` is those packet lines joined by "\n", never retyped. The script asserts that:
- there are 99 verses, from 3409 to 3507;
- every verse is used once, in order;
- every unit has 1–4 verses;
- the number of `l` lines equals the number of `t` lines;
- `i` and `n` are non-empty and contain no newline;
- the JSON round-trips.

The output, drafts/cid-tiradas-149-149b/units.json, has the keys {titleEn, part, sentences[t,l,i,n]}, the same as
the previous draft.

## Title and part
Both follow the earlier split parts (104-104b, 137-137b, 137-137c):
- titleEn: "… (tirada 149, second part, lines 3409–3507)".
- part: "Tirada 149 (second part) · … (lines 3409–3507)".

The brief's "(tiradas 149–149 …)" was not used, because the published single-tirada splits never write a range.

## Rubric (PDF 342, printed p. 338, small caps), read on the scan
The full rubric is: "Muño Gustioz reta a Asur González.—Mensajeros de Navarra y de Aragón piden al Cid sus hijas para
los hijos de los reyes. Don Alfonso otorga el nuevo casamiento.—Minaya reta a los de Carrión. Gómez Peláez acepta el
reto, pero el rey no fija plazo sino a los que antes retaron.—El rey amparará a los tres lidiadores del Cid.—El Cid
ofrece dones de despedida a todos.—(Laguna. Prosa de la Crónica de Veinte Reyes.) El rey sale de Toledo con el Cid.
Manda a éste correr su caballo."

- The portion from "Don Alfonso otorga" to "a todos" is quoted with an English version in the first note.
- The "(Laguna …) … caballo" portion is quoted in the last note.

## Assonance
The assonance is ó, continued from the previous part.

These line-ends have ó-e, with the unstressed e disregarded:
- Ximen[ones] (3417, 3422);
- traidores (3442);
- Vani-Gómez (3443);
- señor[es] (3450);
- pu[o]de (3468);
- guarnizones (3476).

[oy] (3445) is Pidal's restoration, and it supplies the ó. mio (3433) stands at a line-end, so it must count as ó,
stressed mió. That is our account, and the note says so.

## Pidal's indents seen
Pidal indents vv. 3429, 3457, 3463, 3467 and 3492, and the notes say so. v. 3409 is not indented.

## Footnotes read (PDF 344–349) and how they were used
All of them are quoted in the notes with an English gloss.
- **3410**: "caboso, v. 226" (zoomed; read as 226, which matches the word's first use).
- **3413**: tierra e onor 'feudos', v. 887. This is why `i` has "lands and lordship".
- **3420**: the long historical note. The first sentence is quoted, the rest is summarized in English, and its last
  clause is quoted. On the scan the final word "Aragón" is damaged at the line-break ("Ara-/ǵn"), but it can be read.
- **3425**: metieron las fedes / omenaje.
- **3443**: Vani-Gómez = descendants of Gómez Díaz, count of Carrión and Saldaña, p. 25.
- **3449**: 'antes las teníais como mujeres legitimas'; comp. 2761. "legitimas" looks unaccented at zoom, while
  "teníais" is accented. The note says so.
- **3460**: the bracket "[afirmar?]" is Pidal's own.
- **3469**: the payment of vv. 3242–48.
- **3477**: curiador 'guardador, protector'.
- **3478**: sobrelevar … "El señor tenia …". "tenia" looks unaccented at zoom 5, and is quoted that way and flagged.
- **3483–84**: the bracket "[declarado]" is Pidal's.
- **3485**: the italic headword looks like "judisio" on the scan. The italic z of this font resembles s (compare
  fuerzas and infanzones in note 3478), so it is quoted as judizio and the note says so.
- **3493**: rançal 'tela de hilo' v. 183; the poet contradicts himself about the coif's cloth (p. 82). The note points
  to v. 3094, where the coif is of escarín.
- **3494**: quoted in full.
- **3500**: quoted in full.
- **3502**: los soltó 'los perdonó', with the 200 marks of v. 3232.
- **3505**: the label is damaged (only "'05" prints) and "negocios" looks like "negocies". It is quoted as negocios,
  and the note says so.
- **Zocodover** (the * footnote, PDF 349, in the prose of the lost folio): it is used only in the last note's summary
  of the omitted prose.

There is no footnote to 3481 (begas de Carrión) on these pages. The brief said "Pidal's note", but none is printed
here, so the note says Pidal gives none at this line.

## Points in the text
- **3414 "Çd"**: a misprint for Çid. The print is kept in `t`, the note says so, and `l`/`i` read Çid.
- **3436 "—“Yo"**: kept as printed. The note explains the dash as marking the change of speaker.
- **Brackets in `l`**: only for restored words with an English counterpart:
  - [today] (3445);
  - [two] (3449);
  - [we-gave] (3469);
  - [to]-the (3469);
  - [to] (3478).

  Restored letters with no English counterpart stay plain in `l`, for example se[e]r, pu[o]de, se[d]manas, mi[o]s,
  s[o]s, fe[de]s, qu[o]mo, pi[d]o, co[m]de and ju[d]izio. Names keep their manuscript form in `l`: Álba[r],
  Ximen[ones], Y[é]ñego.
- **señor[es] (3450)**: rendered "ladies" in `l` with no bracket. The restored -es is a plural ending, and the
  plurality is already carried by las. The note says so. This is a judgement call for the reviewer.
- **House renderings applied**:
  - Minaya Álvar Fáñez;
  - Infantes in `l` and "the prince(s) of Navarre / of Aragon" in `i`;
  - a ondra e a bendiçión;
  - Doña Elvira;
  - Count Enrique and Count Remond;
  - riebto/rebtar "challenge";
  - Merçed "Mercy";
  - sabor "pleasure";
  - onor "estate" in `l` and "lordship" in `i`, against ondra "honour";
  - co[m]de "count";
  - cort "court";
  - Vani-Gómez;
  - Gómez Peláyet in `l` and "Gómez Peláez" in `i` (the rubric's form);
  - Ojarra;
  - Íñigo Jiménez;
  - traidor/traydor "traitor";
  - ifançón "lesser noble";
  - Nos = non + se (3495);
  - Dandos = dadnos (metathesis, as cortandos v. 2728);
  - o "where" (3472);
  - âquel (circumflex).

## Readings left uncertain (flagged in the notes)
1. **3432** bien vos di vagar: read as "I have given you all room, held my peace". Pidal gives no note.
2. **3433** mio at the line-end counted as stressed mió. This is our account of the assonance.
3. **3456** pora tod el mejor: read as "a match for the best of them". Pidal gives no note.
4. **3462** qué dixiestes o qué no: read as a threat ("you will see whether your words stand"). Pidal gives no note.
5. **3464** entençión: "dispute, quarrel". Pidal gives no note.
6. **3473–74**: the Çid declines to name the place and prefers to go home to Valencia. This is our reading.
7. **3475** Aosadas: here the king's assent, "very well". The shade is uncertain, and Pidal gives no note.
8. **3481** begas de Carrión: "the meadowlands of Carrión". The place is not identified, and Pidal gives no note here.
9. **3489** todo lo so: "all their duty", with "each his own" possible.
10. **3492** capiello: "cap" or "hood". Pidal gives no note.
11. **3499** de buena parte: "on his side", with "of good family" possible.
12. **3503**: the subject of priso is taken to be the king. The line does not name him.

## Lost folio and the next part
After v. 3507, PDF 348–349 print the italic prose of the Crónica de Veinte Reyes. In it, the Çid sends off the envoys
with mounts, the king rides out of Toledo with him, and at Zocodover the king bids him run Babieca. The prose runs on
under Pidal's heading for tirada 150, where the Çid runs the horse. The verse resumes at v. 3508 ("El rey alçó la
mano, la cara se santigó"), in tirada 150, not 151. The labels 3510 and 3509 (the footnote "sant Esidre el de León,
v. 1342") confirm the numbering. The last note says all this. The prose is not included.
