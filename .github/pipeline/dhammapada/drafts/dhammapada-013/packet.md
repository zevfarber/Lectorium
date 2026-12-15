# Draft packet — dhammapada-013: The World (Lokavagga, vv. 167–178; Fausbøll 1855 pp. 31–32)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
69 novel forms (novel-forms.json), 40 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 167]
Hīnaṃ dhammaṃ na seveyya, pamādena na saṃvase,
micchādiṭṭhiṃ na seveyya, na siyā lokavaddhano.

[v. 168]
Uttiṭṭhe, na-ppamajjeyya, dhammaṃ sucaritaṃ care;
dhammacārī sukhaṃ seti asmiṃ loke paramhi ca.

[v. 169]
Dhammaṃ care sucaritaṃ, na naṃ duccaritaṃ care;
dhammacārī sukhaṃ seti asmiṃ loke paramhi ca.

[v. 170]
Yathā bubbuḷakaṃ passe, yathā passe marīcikaṃ,
evaṃ lokaṃ avekkhantaṃ maccurājā na passati.

[v. 171]
Etha, passath’ imaṃ lokaṃ cittaṃ, rājarathūpamaṃ,
yattha bālā visīdanti, n’ atthi saṅgo vijānataṃ.

[v. 172]
Yo ca pubbe pamajjitvā pacchā so na-ppamajjati,
so imaṃ lokaṃ pabhāseti abbhā mutto va candimā.

[v. 173]
Yassa pāpaṃ kataṃ kammaṃ kusalena pithīyati,
so imaṃ lokaṃ pabhāseti abbhā mutto va candimā.

[v. 174]
Andhabhūto ayaṃ loko, tanuk’ ettha vipassati;
sakunto jālamutto va appo saggāya gacchati.

[v. 175]
Haṃsā ādiccapathe yanti; ākāse yanti iddhiyā,
nīyanti dhīrā lokamhā jetvā māraṃ savāhanaṃ.

[v. 176]
Ekaṃ dhammaṃ atītassa, musāvādissa jantuno,
vitiṇṇaparalokassa, n’ atthi pāpaṃ akāriyaṃ.

[v. 177]
Na ve kadariyā devalokaṃ vajanti,
bālā have na-ppasaṃsanti dānaṃ,
dhīro ca dānaṃ anumodamāno,
ten’ eva so hoti sukhī parattha.

[v. 178]
Pathavyā ekarajjena saggassa gamanena vā,
sabbalokādhipaccena sotāpattiphalaṃ varaṃ.

[colophon]
Lokavaggo terasamo.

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
