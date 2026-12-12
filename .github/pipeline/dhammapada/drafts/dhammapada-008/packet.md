# Draft packet — dhammapada-008: The Thousands (Sahassavagga, vv. 100–115; Fausbøll 1855 pp. 19–21)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
78 novel forms (novel-forms.json), 28 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 100]
Sahassam api ce vācā anatthapadasaṃhitā,
ekaṃ atthapadaṃ seyyo, yaṃ sutvā upasammati.

[v. 101]
Sahassam api ce gāthā anatthapadasaṃhitā,
ekaṃ gāthāpadaṃ seyyo, yaṃ sutvā upasammati.

[v. 102]
Yo ca gāthā sataṃ bhāse anatthapadasaṃhitā,
ekaṃ dhammapadaṃ seyyo, yaṃ sutvā upasammati.

[v. 103]
Yo sahassaṃ sahassena saṅgāme mānuse jine,
ekañ ca jeyyam attānaṃ, sa ve saṅgāmajuttamo.

[v. 104]
Attā have jitaṃ seyyo, yā cāyaṃ itarā pajā;
attadantassa posassa, niccaṃ saññatacārino,

[v. 105]
n’ eva devo, na gandhabbo, na māro saha brahmunā
jitaṃ apajitaṃ kayirā tathārūpassa jantuno.

[v. 106]
Māse māse sahassena yo yajetha sataṃsamaṃ
ekañ ca bhāvitattānaṃ muhuttam api pūjaye,
sā yeva pūjanā seyyo yañce vassasataṃ hutaṃ.

[v. 107]
Yo ca vassasataṃ jantuṃ aggiṃ paricare vane
ekañ ca bhāvitattānaṃ muhuttam api pūjaye,
sā yeva pūjanā seyyo yañce vassasataṃ hutaṃ.

[v. 108]
Yaṃ kiñci yiṭṭhaṃ va hutaṃ va loke
saṃvaccharaṃ yajetha puññapekho,
sabbam pi taṃ na catubbhāgam eti;
abhivādanā ujjugatesu seyyo.

[v. 109]
Abhivādanasīlissa, niccaṃ vaddhāpacāyino
cattāro dhammā vaḍḍhanti: āyu, vaṇṇo, sukhaṃ, balaṃ.

[v. 110]
Yo ca vassasataṃ jīve dussīlo, asamāhito,
ekāhaṃ jīvitaṃ seyyo sīlavantassa jhāyino.

[v. 111]
Yo ca vassasataṃ jīve duppañño, asamāhito,
ekāhaṃ jīvitaṃ seyyo paññāvantassa jhāyino.

[v. 112]
Yo ca vassasataṃ jīve kusīto, hīnavīriyo,
ekāhaṃ jīvitaṃ seyyo vīriyam ārabhato daḷhaṃ.

[v. 113]
Yo ca vassasataṃ jīve apassaṃ udayavyayaṃ,
ekāhaṃ jīvitaṃ seyyo passato udayavyayaṃ.

[v. 114]
Yo ca vassasataṃ jīve apassaṃ amataṃ padaṃ,
ekāhaṃ jīvitaṃ seyyo passato amataṃ padaṃ.

[v. 115]
Yo ca vassasataṃ jīve apassaṃ dhammam uttamaṃ,
ekāhaṃ jīvitaṃ seyyo passato dhammam uttamaṃ.

[colophon]
Sahassavaggo aṭṭhamo.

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
