# Draft packet — dhammapada-015: Happiness (Sukhavagga, vv. 197–208; Fausbøll 1855 pp. 36–38)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
67 novel forms (novel-forms.json), 36 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 197]
Susukhaṃ vata jīvāma verinesu averino,
verinesu manussesu viharāma averino.

[v. 198]
Susukhaṃ vata jīvāma āturesu anāturā,
āturesu manussesu viharāma anāturā.

[v. 199]
Susukhaṃ vata jīvāma ussukesu anussukā,
ussukesu manussesu viharāma anussukā.

[v. 200]
Susukhaṃ vata jīvāma, yesan no n’ atthi kiñcanaṃ;
pītibhakkhā bhavissāma devā ābhassarā yathā.

[v. 201]
Jayaṃ veraṃ pasavati, dukkhaṃ seti parājito,
upasanto sukhaṃ seti hitvā jayaparājayaṃ.

[v. 202]
N’ atthi rāgasamo aggi, n’ atthi dosasamo kali,
n’ atthi khandhādisā dukkhā, n’ atthi santiparaṃ sukhaṃ.

[v. 203]
Jighacchā paramā rogā, saṃkhārā paramā dukhā,
etaṃ ñatvā yathābhūtaṃ nibbānaṃ paramaṃ sukhaṃ.

[v. 204]
Ārogyaparamā lābhā, santuṭṭhīparamaṃ dhanaṃ,
vissāsaparamā ñāti, nibbānaṃ paramaṃ sukhaṃ.

[v. 205]
Pavivekarasaṃ pītvā rasaṃ upasame ’ssa ca
niddaro hoti, nippāpo, dhammapītirasaṃ pivaṃ.

[v. 206]
Sādhu dassanam ariyānaṃ, sannivāso sadā sukho;
adassanena bālānaṃ niccam eva sukhī siyā.

[v. 207]
Bālasaṅgatacārī hi dīgham addhāna socati,
dukkho bālehi saṃvāso amitteneva sabbadā,
dhīro ca sukhasaṃvāso, ñātīnaṃ va samāgamo.

[v. 208]
Tasmā hi:
Dhīrañ ca paññañ ca bahussutañ ca,
dhorayhasīlaṃ, vatavantam, āriyaṃ,
taṃ tādisaṃ sappurisaṃ, sumedhaṃ,
bhajetha, nakkhattapathaṃ va candimā.

[colophon]
Sukhavaggo pannarasamo.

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
