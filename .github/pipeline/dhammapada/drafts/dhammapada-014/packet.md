# Draft packet — dhammapada-014: The Buddha (Buddhavagga, vv. 179–196; Fausbøll 1855 pp. 33–35)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
111 novel forms (novel-forms.json), 45 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 179]
Yassa jitaṃ nāvajīyati,
jitam assa no yāti koci loke;
tam buddham, anantagocaraṃ,
apadaṃ, kena padena nessatha?

[v. 180]
Yassa jālinī, visattikā
taṇhā n’ atthi kuhiñci netave,
tam buddham, anantagocaraṃ,
apadaṃ, kena padena nessatha?

[v. 181]
Ye jhānapasutā, dhīrā, nekkhammūpasame ratā,
devāpi tesaṃ pihayanti, sambuddhānaṃ, satīmataṃ.

[v. 182]
Kiccho manussapaṭilābho, kicchaṃ maccāna jīvitaṃ,
kicchaṃ saddhammasavanaṃ, kiccho buddhānaṃ uppādo.

[v. 183]
Sabbapāpassa akaraṇaṃ, kusalassa upasampadā,
sacittapariyodapanaṃ; etaṃ buddhāna sāsanaṃ.

[v. 184]
Khantī paramaṃ tapo titikkhā,
nibbānaṃ paramaṃ vadanti buddhā,
na hi pabbajito parūpaghātī,
samaṇo hoti paraṃ viheṭhayanto.

[v. 185]
Anupavādo, anupaghāto pātimokkhe ca saṃvaro
mattaññutā ca bhattasmiṃ patthañ ca sayanāsanaṃ
adhicitte ca āyogo; etaṃ buddhāna sāsanaṃ.

[v. 186]
Na kahāpaṇavassena titti kāmesu vijjati;
“appassādā dukhā kāmā”, iti viññāya paṇḍito.

[v. 187]
Api dibbesu kāmesu ratiṃ so nādhigacchati,
taṇhakkhayarato hoti sammāsambuddhasāvako.

[v. 188]
Bahuṃ ve saraṇaṃ yanti pabbatāni vanāni ca,
ārāmarukkhacetyāni, manussā bhayatajjitā.

[v. 189]
N’ etaṃ kho saraṇaṃ khemaṃ, n’ etaṃ saraṇam uttamaṃ,
n’ etaṃ saraṇam āgamma sabbadukkhā pamuccati.

[v. 190]
Yo ca buddhañ ca dhammañ ca saṃghañ ca saraṇaṃ gato,
cattāri ariyasaccāni sammappaññāya passati:

[v. 191]
dukkhaṃ, dukkhasamuppādaṃ dukkhassa ca atikkamaṃ
ariyañ c’ aṭṭhaṃgikaṃ maggaṃ, dukkhūpasamagāminaṃ.

[v. 192]
Etaṃ kho saraṇaṃ khemaṃ, etaṃ saraṇam uttamaṃ,
etaṃ saraṇam āgamma sabbadukkhā pamuccati.

[v. 193]
Dullabho purisājañño, na so sabbattha jāyati;
yattha so jāyatī dhīro, taṃ kulaṃ sukham edhati.

[v. 194]
Sukho buddhānaṃ uppādo, sukhā saddhammadesanā,
sukhā saṃghassa sāmaggī, samaggānaṃ tapo sukho.

[v. 195]
Pūjārahe pūjayato, buddhe yadiva sāvake,
papañcasamatikkante, tiṇṇasokapariddave,

[v. 196]
te tādise pūjayato, nibbute, akutobhaye,
na sakkā puññaṃ saṃkhātuṃ im’ ettam api kenaci.

[colophon]
Buddhavaggo cuddasamo.

[colophon]
Paṭhamakabhāṇavāraṃ.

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
