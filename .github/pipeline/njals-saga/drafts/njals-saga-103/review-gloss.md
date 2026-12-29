# njals-saga-103 — review of the glossary, 2026-12-29

One reviewer, an AI helper (not a human scholar), not the glosser. Checked: all 165 new entries, the 29 broadened ones and every known form of the text, line by line, against its uses;
the editor's notes as reported by reader A, not on the page images. Not done: no dictionary, other edition or translation was opened,
so grammar and senses rest on the reviewer's knowledge and the editor's notes.

| form | severity | what was wrong | what was done |
|---|---|---|---|
| rauþom | major | “dat. sg. neut., for rauðu”: -om is masculine in the singular (neuter would be rauþo) | dat. sg. masc., for rauðum |
| vepte | major | “vepti (n.) or veptr (m.)”: rauþom shows the masculine; the editor also names veptr | veptr (m.) |
| dreyrog | major | “sg. or pl.”: the neuter singular is dreyrugt | acc. pl. neut. |
| dregr | medium | “to drift … perhaps impersonal”: with plural ský the singular verb must be impersonal, ský its object | rewritten |
| ský | medium | number and case left open | acc. pl. here |
| darraþar | medium | “an obscure word”; the editor's Dǫrroþr = Odin, “armed with a spear”, not said, nor the tie to the name Dǫrruðr | rewritten, with “perhaps” |
| kosti | medium | vals of kosti (choice of the slain) not covered | broadened |
| viku | medium | only acc.; viku síðar is a dative of measure | broadened |
| fyr | medium | fyr valfalle (“before, as a sign of”) missing; oddom not placed | broadening rewritten |
| sá | medium | sjá í “look in at”, and sá þar without a subject, missing | broadened |
| fyrir | medium | “in place of, serving as” (four times in ¶1) and bera fyrir e-n missing | broadened |
| garn | small | “perhaps the warp”: beside viptu it is the warp (editor) | corrected |
| dǫrruðr | small | spoke of “the song's darraðr”, a form not in the song | vefr Darraþar |
| mannahǫfuð | small | plural form given twice, not explained | reworded |
| yller | small | may also be a tool, not a part (editor's report of the ull theory) | added |
| sanngríþr | small | parts of the name not given | added |
| angr | small | gender open; þats shows the neuter | “(n., also m.)” |
| litat, þats | small | case open; nominative here (two entries) | fixed |
| sjávardjúp | small | the editor's “abyss deep as the sea” missing | added |
| téþe | small | helping-verb sense stated as certain | “perhaps” added |
| dyngju | small | broadening repeated the whole old entry | shortened, with til dyngju |
| gengr | small | + infinitive, and singular before several subjects | broadened |
| inna | small | inna af hǫndum missing | broadened |
| ben | small | wounds in general, in verse | broadened |
| í | small | í glugg; í suðr, í norðr | broadened |
| suðr, norðr | small | í suðr, í norðr (two entries) | broadened |
| undir | small | undir leiti “behind a hill” | broadened |
| sigurð | small | the jarl of Orkney | broadened |
| aðrar | small | aðrar sex “another six” | broadened |

By entry: 3 major, 8 medium, 20 small = 31 entries (15 new ones corrected, 16 broadenings added or rewritten, 13 of these on forms the glosser had not broadened).
No known entry was changed inside its old text.

## The glosser's doubts, and other findings refused
- **reiþeský**: neuter singular, subject; orpet agrees with it. “perhaps” kept.
- **læspjǫll**: nom. pl. neut., subject of mono … fara. Kept. **gota**: gen. pl. Kept.
- **dreyrreken**: neut. pl. with dǫrr; the exact sense of rekinn is open. “perhaps” kept.
- **sóknvarþer**: nom. pl. of sóknvǫrð. Kept. **hjǫrþrimol, svipol**: feminines in -ul. Kept.
- **vítt**: adverb kept; a neuter adjective with reiþeský is possible.
- **séa**: 3rd pl. present, subjects Gunnr ok Gǫndol. Kept. **neme**: 3rd sg. present subjunctive with hinn. Kept.
- **téþe**: 3rd sg. past. “perhaps” added to the helping-verb sense.
- **ben** (¶14) as nom./acc. pl.: refused. The word is feminine (pl. benjar) and téþe is singular, so nom. sg.; the editor's “wounds” is by sense.
- **ørmul, orpet**: neut. pl. (engi … funduz) and neut. sg. participle. Kept.
- **dauþa**: noun, acc. sg. masc. with ráþenn. Kept. **farask, fara, helt, sáz, funduz, eigu, hǫndum, spyrja, sókn**: broadenings right.
- “also dat. sg.” and the like, for cases that do not occur here: true of the forms, left.

## Not certain
yller; Randvés bana; darraþar; lines 3–4 of the fourth stanza (átte, fyrre); of in vals of kosti (filler or “over”); dreyrreken; téþe.

## Pronunciation
Every word of the text was run through `norse_g2p.py`. Missing in its LEXICON (þ stays [θ] in verse spelling, as in borgfirþinga there):

    "valfalle": "ˈvalfalɛ", "geirfljóþa": "ˈgaɪrfljoθa", "herfinnr": "ˈhɛrfɪnr",
    "sanngríþr": "ˈsangriːθr", "earnvarþr": "ˈjarnvarθr",

- valfalle and herfinnr come out with [v]. geirfljóþa is already right ([f] before l); its entry is only a safeguard.
- sanngríþr comes out with [ŋg] across the seam of the compound. earnvarþr comes out as three syllables; ea- is an old spelling of ja-.
- Already there: svínafelli. The f of Kerþjálfaði is left as in part 102.
- vǫ́pnom, lǫ́tom, kvǫ́þom: the script splits a word at the combining accent and pins it as two (known, QUESTIONS.md, part 101). A LEXICON entry cannot mend that.

## Against units.json
Read after the corrections: no contradiction with the notes. Both take vepte as veptr, dregr as impersonal, ben as singular, Darraþar as genitive of Dǫrruðr.

## Script check
Valid JSON; all 165 novel forms present and non-empty, no extra ones; 42 broadened entries, each beginning with the exact old entry; no “[from” mark.
