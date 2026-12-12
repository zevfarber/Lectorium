# Draft packet — dhammapada-009: Evil (Pāpavagga, vv. 116–128; Fausbøll 1855 pp. 21–23)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
83 novel forms (novel-forms.json), 28 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 116]
Abhittharetha kalyāne, pāpā cittaṃ nivāraye,
dandhaṃ hi karoto puññaṃ pāpasmiṃ ramatī mano.

[v. 117]
Pāpañ ce puriso kayirā, na naṃ kayirā punappunaṃ,
na tamhi chandaṃ kayirātha; dukkho pāpassa uccayo.

[v. 118]
Puññañ ce puriso kayirā, kayirāth’ enaṃ punappunaṃ,
tamhi chandaṃ kayirātha; sukho puññassa uccayo.

[v. 119]
Pāpo pi passatī bhadraṃ, yāva pāpaṃ na paccati,
yadā ca paccatī pāpaṃ, atha pāpo pāpāni passati.

[v. 120]
Bhadro pi passatī pāpaṃ, yāva bhadraṃ na paccati,
yadā ca paccatī bhadraṃ, atha bhadro bhadrāni passati.

[v. 121]
Māppamaññetha pāpassa: “na man taṃ āgamissati”;
udabindunipātena udakumbho pi pūrati,
pūrati bālo pāpassa thokathokam pi ācinaṃ.

[v. 122]
Māppamaññetha puññassa: “na man taṃ āgamissati”;
udabindunipātena udakumbho pi pūrati,
pūrati dhīro puññassa thokathokam pi ācinaṃ.

[v. 123]
Vāṇijo va bhayaṃ maggaṃ appasattho, mahaddhano,
visaṃ jīvitukāmo va, pāpāni parivajjaye.

[v. 124]
Pāṇimhi ce vaṇo nāssa, hareyya pāṇinā visaṃ,
nābbaṇaṃ visam anveti; n’ atthi pāpaṃ akubbato.

[v. 125]
Yo appaduṭṭhassa narassa dussati,
suddhassa posassa, anaṅgaṇassa,
tam eva bālaṃ pacceti pāpaṃ
sukhumo rajo paṭivātaṃ va khitto.

[v. 126]
Gabbham eke upapajjanti, nirayaṃ pāpakammino,
saggaṃ sugatino yanti, parinibbanti anāsavā.

[v. 127]
Na antalikhe, na samuddamajjhe,
na pabbatānaṃ vivaraṃ pavissa,
na vijjatī so jagatippadeso,
yatthaṭṭhito muñceyya pāpakammā.

[v. 128]
Na antalikhe, na samuddamajjhe,
na pabbatānaṃ vivaraṃ pavissa,
na vijjatī so jagatippadeso,
yatthaṭṭhitāṃ na-ppasahetha maccu.

[colophon]
Pāpavaggo navamo.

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
