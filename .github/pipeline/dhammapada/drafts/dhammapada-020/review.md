# Review — dhammapada-020

## Pass 1

Checks run by script, after the edits: units.json loads; 18 units (17 verses + colophon); every `t` equals the matching
block of packet.md byte for byte (18/18; no `t` touched); `l` and `i` line counts equal `t`'s (18/18); line-end
punctuation of `l` compared with `t` (all mismatches fixed, see below; v. 286 `”,` against `,'` is the quote mark, fine;
mid-line and `i` punctuation not mirrored, as in 018–019). Edits by script (json load/modify/dump, ensure_ascii=False,
indent=1, file ending kept as found). Every 1855/1900 reading cited in the notes checked against establish-log.md
(sallasanthanaṃ, nibbindatī, yuvā; balī, ālasiyā / ālasiyaṃ, akūsalaṃ and the 1900 metre note, jāyatī / bhūrī,
nibbānā and the C / Br footnote, Yāvaṃ / Yāvaṃ [hi], anumatto, hemantagimhisu”, Tam, antakenâdhipannassa, ñātīsu):
all match. Aids: Childers, PTS, Pali grammar only; no modern translation opened. Every `i` read for remembered English
(273, 274, 277–280, 282, 283, 285, 287–289 especially). Every grammar label in every note checked against the form.
gloss.json not opened.

### Changes

- v. 276 · i · major · "the Tathāgatas only proclaim the way" added "only" (not in the Pali: akkhātāro tathāgatā is a
  bare nominal sentence, "the Tathāgatas [are] proclaimers") and follows the shape of the best-known English rendering
  of this verse. Rebuilt from the grammar: "Ardour is your task; the Tathāgatas are those who declare the path;" (the
  object, the path, carried from v. 275 akkhāto … maggo, said in the note). Line 2 "those who enter upon it" → "those who
  have entered upon it" (paṭipannā is a past participle).
- v. 276 · n · minor · the sentence defending "only" replaced by one saying the line keeps the bare contrast and where
  "the path" comes from. pamokkhanti "a future … of pamuccati": the dictionaries set the future pamokkhati under
  pamuñcati "release", used here in the passive sense; now says so, with the parallel mokkhanti mārabandhanā (v. 37,
  the house's "the bond of Māra"). "instrumental pl. of tumhe" (tumhe is itself a nom. pl.) → "instrumental pl. of the
  2nd-person pronoun, nom. pl. tumhe".
- v. 287 · i · major · "death seizes and carries off, as a great flood a sleeping village": "seizes and carries off" is a
  familiar published phrase for this verse, and "seizes" is not ādāya. Rebuilt from ādāya gacchati (absolutive + "goes"):
  "death takes him and goes, as a great flood a sleeping village." l "having-seized" → "having-taken" (the note's own
  gloss, and ā + dā "take"); note's "'takes and carries off'" → "'takes him and goes', i.e. takes him away".
- v. 282 · i · major · "From practice, truly, wisdom is born; without practice, wisdom wanes;" follows a familiar English
  shape of this verse ("… without … wisdom wanes"), and "practice" rested on the commentary. Rebuilt from yogā /
  ayogā (ablatives) and bhūri-saṃkhaya (a noun, "wasting"): "Truly, from application wisdom is born; from its lack, the
  wasting of wisdom;". Note: "the commentary takes it as application to meditation, so the idiomatic line says
  'practice'" → the dictionaries' "application, devotion" kept by the line, the commentary's meditation reported.
- v. 274 · n · minor · "etam hi … the ṃ written m before the vowel": hi begins with h, not a vowel. Now "the print has m
  before the h of hi (so again in v. 275; the same line ends etaṃ)".
- v. 274 · i · minor · "it is the bewildering of Māra" reads in English as Māra doing the bewildering, the opposite of the
  note ("the thing that confounds Māra"). Now "it is what confounds Māra."; note adds that the genitive is objective.
- v. 279 · i · minor · "All things are without a self" broke the house dhammā "states", which the same part keeps in
  v. 273 (i "of states"). Now "All states are without a self"; note no longer says "therefore 'all things'", says both
  lines keep the house word, and puts the conditioned/unconditioned doctrine "on that understanding" (the tradition's).
- v. 281 · n · minor · "Four optatives … (kayirā, visodhaye, ārādhaye)": there are three. Fixed. "the seers": the first
  member of a compound (isi-) shows no number; now says "the seer" (the Buddha) is as possible as "the seers" (l/i keep
  the plural, the commentary's reading as the drafter reports it).
- v. 280 · i · minor · "though young and strong" is a stock phrase of familiar renderings of this verse; rebuilt "young
  as he is, and strong," (the contrast the note gives for yuvā balī). Note's reference to "'though'" updated.
- v. 284 · i · minor · "of a man's longing toward women" added "longing" (the verse says only vanatho … narassa nārisu,
  "the thicket of a man toward women"). Now "even the least of it, that a man has toward women,".
- v. 284 · n · minor · Yāvaṃ "for the metre" stated a guess as fact; now "perhaps for the metre". nārisu: the short i
  (for nārīsu) noted.
- v. 286 · i · minor · "does not see what will cut him short" put the commentary's death into the line; antarāya is
  "obstacle, danger" (Childers). Now "and does not know the danger in his way." (bujjhati "know, understand"). Note:
  antar-āya "a coming between", Childers' "danger", the commentary's death reported (named by v. 287). "The Indian year
  has the three seasons" → "The year in these texts has three seasons (rains, cold, hot)".
- about · minor · "the Tathāgatas only proclaim it" carried the same added "only" and the famous shape → "the Tathāgatas
  declare it". "change only the first words" → "change only the quoted words" (v. 279 changes subject and predicate).
- v. 280 · l · style · line 1 ended "," where t has none. Fixed.
- v. 282 · l · style · line 2 ended "," where t has none. Fixed.
- v. 284 · l · style · line 1 ended "," where t has none. Fixed.
- v. 285 · l · style · line 2 ended ";" where t has ",". Fixed.
- v. 289 · l · style · line 1 ended "," where t has none. Fixed.

### Considered and refused

- v. 273 i "the four statements" for padā (not "steps", not "noble truths"): the commentary's sense, and the note says so
  and gives "steps". Kept. The eightfold path's eight factors listed in the note (not in the verse): helpful once, kept.
  i avoids "noble" (no ariya in the text), as the note says. Kept.
- v. 273, 277–279, 283, 285, 288, 289 i: read for remembered English. "this is the path to purity" (esa maggo
  visuddhiyā), "cut down the forest, not a tree" (vanaṃ chindatha, mā rukkhaṃ), "the path that leads to nibbāna"
  (nibbānagamanaṃ maggaṃ), "as a great flood a sleeping village" are dictated word for word by the Pali and have no
  plainer English. Kept.
- v. 274 i "so enter upon it, all of you": "so" for hi (strictly "for, indeed") and "all of you" for plural tumhe. A little
  free but carries the address; kept.
- v. 275 sallasanthanaṃ: sense hedged as uncertain and as resting on the commentary, as the log asks. Kept.
- v. 277–279 l dukkhe "in-suffering" vs i "of suffering": nibbindati takes the locative of what one wearies of; l keeps
  the case, i the English. Kept.
- v. 280 ālasiyā as ablative / irregular instrumental with upeta: hedged ("best taken"), 1900 ālasiyaṃ given. Kept.
- v. 281 akūsalaṃ: t keeps the 1855 letter, l/i read akusala, note gives both possibilities. Kept.
- v. 282 bhūrī "wisdom" (commentary + dictionaries, hedged) and bhava / vibhava "growth / loss": both said to follow the
  commentary and the dictionaries. Kept.
- v. 283 vana "desire": PTS has vana² "lust, desire" (root van); the pun is the usual reading (log). nibbānā as pun on
  nibbāna, with the 1855 long ā and the 1900 footnote: matches log. Kept. Commentary's gross/subtle defilements said to
  be the commentary's. Kept.
- v. 285 i "as one plucks an autumn lily": "plucks" supplies the verb of the comparison from ucchinda; kept. "only" for
  eva (santimaggam eva): eva is restrictive here; kept. sugata "the Well-Gone" (new; kept apart from sugati). Kept.
- v. 288 i drops the "even" of na pi: "nor relatives" carries the series; kept.
- v. 289 atthavasa "force of the matter" (l) / "the force of this" (i): PTS "reason, motive"; kept, close to the letter.
- Colophon l/i follow 018–019 ("Here ends the twentieth chapter, The Path."). Kept.
- For the glosser (gloss.json not opened): known "jhāyino" covers nom. pl.; known "dukkhā" covers nom. pl. masc. (v. 278);
  "pamokkhanti" should be glossed under pamuñcati with the passive sense, as the note now has; "anumatto" as aṇu-matta
  (printed with n); "nārisu" short i; "ālasiyā" as the note hedges; "etam" before h.
- Grammar labels checked and found right: seṭṭho, cakkhumā (cakkhumant), yuvā (yuvan), balī (balin), vācānurakkhī
  (-in), alaso, paṇḍito nom. sg.; maggānaṃ, saccānaṃ, dhammānaṃ, dipadānaṃ gen. pl.; caturo masc. nom.; dassanassa,
  dukkhassa, narassa, attano gen.; visuddhiyā (-iyā, dat. of purpose), tāṇāya, bhavāya, vibhavāya dat.; mayā, tumhehi,
  paññāya, manasā, kāyena, pāṇinā, sugatena, antakena instr.; yogā, ayogā, vanato, mārabandhanā abl.; uṭṭhānakālamhi,
  dukkhe, mātari, nārisu, hemantagimhisu, ñātīsu loc.; bhikkhavo voc. pl.; paṭipajjatha, chindatha, hotha 2 pl.
  (imperative); ucchinda, brūhaya 2 sg. imperative; karissatha 2 pl. fut., vasissāmi 1 sg. fut., pamokkhanti 3 pl. fut.;
  kayirā, visodhaye, ārādhaye, niveseyya opt.; chijjati passive; santi 3 pl. of atthi; aññāya, ñatvā, chetvā, ādāya
  absol.; anuṭṭhahāno pres. part. -āna; paṭipannā, akkhāto, saṃsanna, paṭibaddha, desita, adhipanna, sutta, sammatta
  pp.; kiccaṃ gerundive; akkhātāro agent noun nom. pl.; tāṇatā abstract -tā; vīsatimo ordinal -ma. Sandhi: Maggān’,
  Es’ eva, n’ atth’ añño, dukkhass’ antaṃ, mārass’ etaṃ, tath’ attānaṃ (elision); dipadānañ / vanañ / vanathañ ca (ṃ → ñ);
  sineham, santimaggam eva, khippam eva, Etam atthavasaṃ (ṃ → m before a vowel); isippaveditaṃ (doubling);
  antakenādhipannassa (a + a → ā).

Pass 1: 3 major, 10 minor, 5 style.

New renderings this part (for conventions.md): magga "path"; aṭṭhaṅgika "eight-limbed" (l) / "eightfold" (i, no
"noble" where ariya is absent); padā (v. 273) "statements" (steps noted); virāga "dispassion"; cakkhumant "the one with
eyes"; dipada "two-footed"; pamohana "bewildering" (l) / "what confounds" (i); paṭipajjati "enter upon"; sallasanthana
"drawing-out of darts" (uncertain, commentary); ātappa "ardour"; akkhātar "proclaimer" / "those who declare"; anicca
"impermanent"; anattā "not-self" / "without a self"; nibbindati "grow weary"; ālasiya "sloth", alasa "lazy" / "slothful";
saṃkappa "intention"; kammapatha "path of action"; isi "seer"; yoga / ayoga (v. 282) "yoking" (l) / "application, its
lack" (i); bhūri "wisdom" (commentary, noted); bhava / vibhava (v. 282) "growth / loss"; vana / vanatha "forest /
thicket" (pun on desire noted); nibbāna (v. 283) "forest-less" (l), pun noted; sineha "affection"; kumuda "lily"; santi-
magga "the path of peace"; sugata "the Well-Gone"; antarāya "obstacle" (l) / "danger" (i); maccu "death"; tāṇa / tāṇatā
"shelter"; atthavasa "force of the matter".

## Pass 2 (gloss + text)

Checks run by script, after the edits: gloss.json and units.json load; gloss.json keys equal novel-forms.json's, in
order, plus `__broaden__` (101/101, no extra keys); every `__broaden__` key is in known-forms.json; 18 units, every `t`
equals the matching block of packet.md (18/18; no `t` touched); `l` / `i` line counts equal `t`'s (18/18). Edits by
script (json load/modify/dump, ensure_ascii=False, indent=1, file endings kept as found). Every gloss entry read for
lemma, Skt cognate, grammar label, member order and agreement with the pass-1 notes; every known-forms.json gloss read
against this part's uses. units.json re-read whole. Aids: Childers, PTS, own grammar.

### Changes

- gloss · pamokkhanti · major · "pamuccati (Skt pramucyate) … 3rd pl. future": a future the passive does not form
  (its future would be pamuccissati) and against the revised v. 276 note. Now lemma "pamuñcati (pa + muc; Skt
  pramuñcati)", gloss "releases, sets free; in the future often in the passive sense, will be freed … (3rd pl. future;
  cf. Skt pramokṣyante)".
- gloss · padā · major · "usually neut. pādāni": invented plural (the neut. pl. is padāni). Now "nom. pl. in -ā, as of a
  masculine (with caturo); the word is usually neut., pl. padāni" (as the v. 273 note).
- gloss · nibbānā · major · led with "abl. sg. neut., from nibbāna", a sense the line cannot bear, and put the reading
  the units follow second. Now lemma "nibbāna (Skt nirvāṇa) / nibbana (nir- + vana)", gloss: adj. nibbana "forest-less,
  free of desire (nom. pl. masc.; printed with long ā, so also the word nibbāna: a pun)" · also abl. sg. neut. of nibbāna.
- gloss · ālasiyā · minor · "instr. or abl. sg. in -ā, as if of a feminine stem": the abl. in -ā is regular for the
  neuter; only the instr. reading is irregular. Now split as the v. 280 note: "abl. sg. in -ā, from sloth; or an instr.
  formed as if from a feminine stem"; Skt ālasya added.
- gloss · bhūrī · minor · "nom. sg. fem. in -ī": the nom. of fem. bhūri is bhūri; the length is the print's. Now "nom. sg.
  fem., printed with long ī".
- gloss · dukkhe · minor · "also acc./nom. pl.": dukkhe is not a nom. pl. Now "as adj. also acc. pl. masc.".
- gloss · etam hi · minor · "-m … before a vowel or particle": hi begins with h. Now "printed with -m for -ṃ before the h
  of hi"; nom. sg. neut. added (general).
- gloss · maggān’ aṭṭhaṅgiko · minor · "the final -ṃ … lost": the -aṃ is lost (maggānaṃ → maggān’). Fixed.
- gloss · yāvaṃ · minor · "ṃ added for the metre" stated as fact; now "perhaps for the metre" (as the note).
- gloss · nārisu · minor · short i not noted; now "short i for nārīsu" (as the note).
- gloss · hemantagimhisu · minor · -isu given as the plain ending; now "beside the usual -esu". Same in the v. 286 note
  (units · n · minor).
- gloss · __broaden__ visodhaye · minor · known gloss gives the optative as "could purify"; vv. 281 and 289 are rules
  ("should") and v. 289 clears a road. Added "should purify (the optative of a rule); of a road or path, clears".
- gloss · vanaṃ · style · "also desire": now "(a second word, from van, 'to desire') desire", as the v. 283 note.
- gloss · isippaveditaṃ · style · doubling of p at the join added (as the note).
- gloss · nibbindatī · style · "nis + vid" → "nir + vid; cf. Skt nirvindati" (as the note); "printed with long ī".
- gloss · khīrapako · style · lemma "-paka (from pibati)" → "-pa + -ka (from pā, 'to drink'; cf. pibati)" (as the note).
- gloss · nibbānagamanaṃ · gamana · style · "acc. sg. masc. when qualifying a masc. noun" (pinned) → general: "going; at
  the end of a compound, leading to (as adj. acc. sg. masc.; also nom./acc. sg. neut.)".
- gloss · vīsatimo · style · brought into 019's ordinal shape: "vīsatima (vīsati, Skt viṃśati, + ordinal -ma)".

### Considered and refused

- gloss · tumhe / tumhehi lemma "tumha (Skt yuṣmad)": the grammarians' stem; fine as a lemma. Kept.
- gloss · aññāya: absolutive first, dat. of aññā second; matches the v. 275 note. Kept.
- gloss · anumatto as aṇumatta "printed with plain n": matches log and note. Kept.
- gloss · sallasanthanaṃ, bhūrī, bhūrisaṃkhayo: senses marked as resting on the commentary, as the notes. Kept.
- gloss · anattā, aniccā, akūsalaṃ, anuṭṭhahāno, saṃsannasaṃkappamano, antakenādhipannassa, tam puttapasusammattaṃ,
  etam atthavasaṃ: labels, members and order checked, right. Kept.
- gloss · Skt cognates checked (śreṣṭha, satya, cakṣuṣmant, ākhyāta, ākhyātṛ, kṛtya, pratipadyate, pramohana,
  saṃkṣaya, niveśayati, pravardhate, bṛṃhayati, ucchinatti, śāradika, trāṇa, bāndhava, jñāti): real; kept. Entries
  without Skt (santhana, ātappa, vanatha, adhipanna, sammatta) left without, as not sure.
- known forms jhāyino, mārabandhanā, sabbe, saṃkhārā, dukkhā (nom. pl. masc.), dhammā, upeto, mā (verb understood,
  v. 283), va (eva and iva, v. 284), ādāya, nibbānaṃ, n’ atthi and the rest read against every use: they cover them. Only
  visodhaye broadened.
- units re-read whole: no further changes; l/i/n agree with the glosses after the fixes above.

Pass 2: 3 major, 10 minor, 6 style (gloss 3 major + 9 minor + 6 style; units 1 minor).
