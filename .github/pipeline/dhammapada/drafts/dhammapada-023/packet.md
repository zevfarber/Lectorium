# Draft packet — dhammapada-023: The Elephant (Nāgavagga, vv. 320–333; Fausbøll 1855 pp. 57–59)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
95 novel forms (novel-forms.json), 46 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 320]
Ahaṃ, nāgo va saṃgāme cāpāto patitaṃ saraṃ,
ativākyan titikkhissaṃ, dussīlo hi bahujjano.

[v. 321]
Dantaṃ nayanti samitiṃ, dantaṃ rājābhirūhati,
danto seṭṭho manussesu, yo ’tivākyan titikkhati.

[v. 322]
Varam assatarā dantā, ājānīyā va sindhavā,
kuñjarā va mahānāgā, attadanto tato varaṃ.

[v. 323]
Na hi etehi yānehi gaccheyya agataṃ disaṃ
yath’ attānaṃ sudantena, dantena gacchati.

[v. 324]
Dhanapālako nāma kuñjaro,
kaṭukappabhedano, dunnivārayo,
baddho kabalaṃ na bhuñjati:
sumarati nāgavanassa kuñjaro.

[v. 325]
Middhī yadā hoti mahagghaso ca,
niddāyitā, samparivattasāyī,
mahāvarāho va nivāpapuṭṭho,
punappunaṃ gabbham upeti mando.

[v. 326]
Idaṃ pure cittam acāri cārikaṃ
yenicchakaṃ, yatthakāmaṃ, yathāsukhaṃ,
tad ajj’ ahaṃ niggahessāmi yoniso,
hatthippabhinnaṃ viya aṃkusaggaho.

[v. 327]
Appamādaratā hotha, sacittam anurakkhatha,
duggā uddharath’ attānaṃ, paṃke sanno va kuñjaro.

[v. 328]
Sace labhetha nipakaṃ sahāyaṃ,
saddhiṃcaraṃ sādhuvihāridhīraṃ,
abhibhuyya sabbāni parissayāni
careyya ten’ attamano, satīmā.

[v. 329]
No ce labhetha nipakaṃ sahāyaṃ,
saddhiṃcaraṃ sādhuvihāridhīraṃ,
rājā va raṭṭhaṃ vijitaṃ pahāya
eko care mātaṅgarañño va nāgo.

[v. 330]
Ekassa caritaṃ seyyo, n’ atthi bāle sahāyatā;
eko care na ca pāpāni kayirā
appossukko mātaṅgarañño va nāgo.

[v. 331]
Atthamhi jātamhi sukhā sahāyā,
tuṭṭhī sukhā yā itarītarena,
puññaṃ sukhaṃ jīvitasaṃkhayamhi,
sabbassa dukkhassa sukhaṃ pahānaṃ.

[v. 332]
Sukhā matteyyatā loke, atho petteyyatā sukhā,
sukhā sāmaññatā loke, atho brahmaññatā sukhā.

[v. 333]
Sukhaṃ yāvajarā sīlaṃ, sukhā saddhā patiṭṭhitā,
sukho paññāya paṭilābho, pāpānaṃ akaraṇaṃ sukhaṃ.

[colophon]
Nāgavaggo tevīsatimo.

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
