# Draft packet — dhammapada-007: The Worthy One (Arahantavagga, vv. 90–99; Fausbøll 1855 pp. 17–18)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
79 novel forms (novel-forms.json), 24 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 90]
Gataddhino, visokassa, vippamuttassa sabbadhī,
sabbaganthappahīnassa pariḷāho na vijjati.

[v. 91]
Uyyuñjanti satīmanto, na nikete ramanti te,
haṃsā va pallalaṃ hitvā okam okaṃ jahanti te.

[v. 92]
Yesaṃ sannicayo n’ atthi, ye pariññātabhojanā,
suññato animitto ca vimokho yassa gocaro,
ākāse va sakuntānaṃ gati tesaṃ durannayā.

[v. 93]
Yassāsavā parikkhīṇā, āhāre ca anissito,
suññato animitto ca vimokho yassa gocaro,
ākāse va sakuntānaṃ padan tassa durannayaṃ.

[v. 94]
Yass’ indriyāni samathaṃ gatāni
assā yathā sārathinā sudantā,
pahīnamānassa, anāsavassa,
devāpi tassa pihayanti tādino.

[v. 95]
Paṭhavīsamo no virujjhati,
indakhīlūpamo, tādi subbato,
rahado va apetakaddamo;
saṃsārā na bhavanti tādino.

[v. 96]
Santaṃ tassa manaṃ hoti, santā vācā ca kamma ca,
sammadaññāvimuttassa, upasantassa tādino.

[v. 97]
Assaddho akataññū ca sandhicchedo ca yo naro,
hatāvakāso, vantāso, sa ve uttamaporiso.

[v. 98]
Gāme vā yadivāraññe, ninne vā yadivā thale,
yattha arahanto viharanti, taṃ bhūmiṃ rāmaṇeyyakaṃ.

[v. 99]
Ramaṇīyāni araññāni; yattha na ramatī jano,
vītarāgā ramessanti, na te kāmagavesino.

[colophon]
Arahantavaggo sattamo.

## units.json

{"about": "<only in the first part of a vagga: two or three sentences on the vagga>",
 "sentences": [{"t": "<one whole block, exactly as above; verse keeps its \n>",
                "l": "<literal; one line of l per line of t>", "i": "<idiomatic, when it differs>",
                "n": "<note>"}]}
One unit per block, in order: every verse is its own unit, and so is the closing line.

## gloss.json (glosser, Sonnet)

{"<form, lowercased, as in novel-forms.json>": [{"lemma": "<Pali dictionary form (Skt …)>", "gloss": "<meaning (grammar)>"}, …],
 "__broaden__": {"<known form>": "<added sense, appended to its last entry after ' · '>"}}
A compound or a joined group (dukkham anveti, sārañ ca) gets one entry per member, in order.
