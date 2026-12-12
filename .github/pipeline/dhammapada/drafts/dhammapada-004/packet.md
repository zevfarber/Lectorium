# Draft packet — dhammapada-004: Flowers (Pupphavagga, vv. 44–59; Fausbøll 1855 pp. 9–11)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
118 novel forms (novel-forms.json), 17 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 44]
Ko imaṃ paṭhaviṃ vijessati
yamalokañ ca imaṃ sadevakaṃ?
ko dhammapadaṃ sudesitaṃ
kusalo puppham iva pacessati?

[v. 45]
Sekho paṭhaviṃ vijessati
yamalokañ ca imaṃ sadevakaṃ;
sekho dhammapadaṃ sudesitaṃ
kusalo puppham iva pacessati.

[v. 46]
Pheṇūpamaṃ kāyam imaṃ viditvā,
marīcidhammaṃ abhisambudhāno,
chetvāna mārassa papupphakāni,
adassanaṃ maccurājassa gacche.

[v. 47]
Pupphāni heva pacinantaṃ byāsattamanasaṃ naraṃ,
suttaṃ gāmaṃ mahogho va, maccu ādāya gacchati.

[v. 48]
Pupphāni heva pacinantaṃ, byāsattamanasaṃ naraṃ,
atittaṃ yeva kāmesu antako kurute vasaṃ.

[v. 49]
Yathāpi bhamaro, pupphaṃ vaṇṇagandhaṃ aheṭhayaṃ,
paḷeti rasam ādāya, evaṃ gāme munī care.

[v. 50]
Na paresaṃ vilomāni, na paresaṃ katākataṃ,
attano va avekkheyya katāni akatāni ca.

[v. 51]
Yathāpi ruciraṃ pupphaṃ, vaṇṇavantaṃ, agandhakaṃ,
evaṃ subhāsitā vācā aphalā hoti akubbato.

[v. 52]
Yathāpi ruciraṃ pupphaṃ, vaṇṇavantam, sagandhakaṃ
evaṃ subhāsitā vācā saphalā hoti sakubbato.

[v. 53]
Yathāpi puppharāsimhā kayirā mālaguṇe bahū,
evaṃ jātena maccena kattabbaṃ kusalaṃ bahuṃ.

[v. 54]
Na pupphagandho paṭivātam eti,
na candanaṃ tagaramallikā vā,
satañ ca gandho paṭivātam eti,
sabbā disā sappuriso pavāti.

[v. 55]
Candanaṃ tagaraṃ vāpi, uppalaṃ, atha vassikī,
etesaṃ gandhajātānaṃ sīlagandho anuttaro.

[v. 56]
Appamatto ayaṃ gandho, y’ āyaṃ tagaracandanī,
yo ca sīlavataṃ gandho, vāti devesu uttamo.

[v. 57]
Tesaṃ sampannasīlānaṃ, appamādavihārinaṃ,
sammadaññāvimuttānaṃ māro maggaṃ na vindati.

[v. 58]
Yathā saṃkāradhānasmiṃ, ujjhitasmiṃ mahāpathe,
padumaṃ tattha jāyetha sucigandhaṃ, manoramaṃ;

[v. 59]
evaṃ saṃkārabhūtesu andhabhūte puthujjane
atirocati paññāya sammāsambuddhasāvako.

[colophon]
Pupphavaggo catuttho.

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
