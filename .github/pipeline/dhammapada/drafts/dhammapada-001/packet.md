# Draft packet — dhammapada-001: The Pairs (Yamakavagga, vv. 1–20; Fausbøll 1855 pp. 1–4)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
163 novel forms (novel-forms.json), 0 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[namo]
Namo tassa bhagavato arahato sammāsambuddhassa.

[v. 1]
Manopubbaṅgamā dhammā, manoseṭṭhā, manomayā;
manasā ce paduṭṭhena bhāsati vā karoti vā,
tato naṃ dukkham anveti, cakkaṃ va vahato padaṃ.

[v. 2]
Manopubbaṅgamā dhammā, manoseṭṭhā, manomayā;
manasā ce pasannena bhāsati vā karoti vā,
tato naṃ sukham anveti chāyā va anapāyinī.

[v. 3]
“Akkocchi maṃ, avadhi maṃ, ajini maṃ, ahāsi me;”
ye taṃ upanayihanti, veraṃ tesaṃ na sammati.

[v. 4]
“Akkocchi maṃ, avadhi maṃ, ajini maṃ, ahāsi me;”
ye taṃ na upanayhanti, veraṃ tesūpasammati.

[v. 5]
Na hi verena verāni sammant’ idha kudācanaṃ,
averena ca sammanti; esa dhammo sanantano.

[v. 6]
Pare ca na vijānanti: “mayam ettha yamāmase;”
ye ca tattha vijānanti, tato sammanti medhagā.

[v. 7]
Subhānupassīviharantaṃ, indriyesu asaṃvutaṃ,
bhojanamhi ca amattaññuṃ, kusītaṃ, hīnavīriyaṃ,
taṃ ve pasahati māro, vāto rukkhaṃ va dubbalaṃ.

[v. 8]
Asubhānupassīviharantaṃ, indriyesu susaṃvutaṃ,
bhojanamhi ca mattaññuṃ, saddhaṃ, āraddhavīriyaṃ,
taṃ ve na-ppasahati māro, vāto selaṃ va pabbataṃ.

[v. 9]
Anikkasāvo kāsāvaṃ yo vatthaṃ paridahessati,
apeto damasaccena, na so kāsāvam arahati.

[v. 10]
Yo ca vantakasāv’ assa, sīlesu susamāhito,
upeto damasaccena, sa ve kāsāvam arahati.

[v. 11]
Asāre sāramatino sāre ca asāradassino,
te sāraṃ nādhigacchanti micchāsaṃkappagocarā.

[v. 12]
Sārañ ca sārato ñatvā asārañ ca asārato,
te sāraṃ adhigacchanti sammāsaṃkappagocarā.

[v. 13]
Yathāgāraṃ ducchannaṃ vuṭṭhi samativijjhati,
evaṃ abhāvitaṃ cittaṃ rāgo samativijjhati.

[v. 14]
Yathāgāraṃ succhannaṃ vuṭṭhi na samativijjhati,
evaṃ subhāvitaṃ cittaṃ rāgo na samativijjhati.

[v. 15]
Idha socati, pecca socati
pāpakārī, ubhayattha socati;
so socati, so vihaññati
disvā kammakiliṭṭham attano.

[v. 16]
Idha modati, pecca modati
katapuñño, ubhayattha modati;
so modati, so pamodati
disvā kammavisuddhim attano.

[v. 17]
Idha tappati, pecca tappati
pāpakārī, ubhayattha tappati;
“pāpam me katan” ti tappati,
bhiyyo tappati duggatiṃ gato.

[v. 18]
Idha nandati, pecca nandati
katapuñño, ubhayattha nandati;
“puññam me katan” ti nandati;
bhiyyo nandati suggatiṃ gato.

[v. 19]
Bahum pi ce sahitam bhāsamāno
na takkaro hoti naro pamatto,
gopo va gāvo gaṇayam paresaṃ
na bhāgavā sāmaññassa hoti.

[v. 20]
Appam pi ce sahitam bhāsamāno
dhammassa hoti anudhammacārī,
rāgañ ca dosañ ca pahāya, mohaṃ,
sammappajāno, suvimuttacitto,
anupādiyāno idha vā huraṃ vā,
sa bhāgavā sāmaññassa hoti.

[colophon]
Yamakavaggo paṭhamo.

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
