# Draft packet — dhammapada-012: The Self (Attavagga, vv. 157–166; Fausbøll 1855 pp. 29–30)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
72 novel forms (novel-forms.json), 26 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 157]
Attānañ ce piyaṃ jaññā, rakkheyyā naṃ surakkhitaṃ;
tiṇṇam aññataraṃ yāmaṃ paṭijaggeyya paṇḍito.

[v. 158]
Attānam eva paṭhamaṃ patirūpe nivesaye,
ath’ aññam anusāseyya, na kilisseyya paṇḍito.

[v. 159]
Attānañ ce tathā kayirā yath’ aññam anusāsati,
sudanto vata dametha, attā hi kira duddamo.

[v. 160]
Attā hi attano nātho, ko hi nātho paro siyā?
attanā hi sudantena nāthaṃ labhati dullabhaṃ.

[v. 161]
Attanā va kataṃ pāpaṃ, attajaṃ, attasambhavaṃ,
abhimatthati dummedhaṃ, vajiraṃ v’ amhamayaṃ maṇiṃ.

[v. 162]
Yassa accantadussīlyaṃ, māluvā sālam iv’ otātaṃ,
karoti so tath’ attānaṃ yathā naṃ icchatī diso.

[v. 163]
Sukarāni asādhūni attano ahitāni ca;
yaṃ ve hitañ ca sādhuñ ca, taṃ ve paramadukkaraṃ.

[v. 164]
Yo sāsanaṃ arahataṃ, ariyānaṃ, dhammajīvinaṃ,
paṭikkosati dummedho diṭṭhiṃ nissāya pāpikaṃ,
phalāni kaṭṭhakasseva attaghaññāya phallati.

[v. 165]
Attanā va kataṃ pāpaṃ attanā saṃkilissati,
attanā akataṃ pāpaṃ attanā va visujjhati,
suddhī, asuddhī paccattaṃ, nāñño aññaṃ visodhaye.

[v. 166]
Attadatthaṃ paratthena bahunāpi na hāpaye;
attadattham abhiññāya sadatthapasuto siyā.

[colophon]
Attavaggo dvādasamo.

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
