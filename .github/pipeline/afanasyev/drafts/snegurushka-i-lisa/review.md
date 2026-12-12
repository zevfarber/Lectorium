# Review: snegurushka-i-lisa (Снѣгурушка и лиса), adversarial, two passes, 2026-12-09

Checked: every `t` is a cut of `afa_lib.emended('snegurushka-i-lisa')` (no emendations, no footnotes for this tale); `l` word by word (case, aspect, tense, particles); `l` against `i`; every grammatical claim in `n`; the `mt` of every token with `mt-add.json` merged (итти→идти and немазанная→немазаная both right: немазаный is не- + an unprefixed participle-adjective, one н; ея/нея/ее→её/неё/её, онѣ→они, ужь→уж, идетъ→идёт, ушелъ→ушёл, чемъ→чём (о чемъ) global and right, while чѣмъ угостить correctly stays чем). No published translation was opened or recalled; the refrain and the ending were checked for echoes and are built from the Russian.

Scan checked (PDF p. 40, 200 and 800 dpi, /tmp/rev-vs/): both «подрушки» set the ш from an italic fount, unmistakably and the same way both times.

## Changes (all by script, `t` untouched)

| unit | field | severity | what | done |
|---|---|---|---|---|
| 29 | i | high | «такъ и ушла» given as "and that was the end of her", which says the fox died; she got away (`l` "so and went-away", and the note "and so she got away") | "off she shot into the forest, and away she went" |
| 6 | n | medium | «заманули» called a folk form of заманили "from заманить": заманули, заманувши are from the folk verb замануть, not from заманить | "come from замануть, a folk by-form of заманить 'to lure'", with заманувши as its -вши gerund |
| 26 | n | medium | «пустили бы ее въ поле» left open (hen, or the fox asking to be let go): the fox is free and the ending (the hen carried to the place she named and let out) settles it | ее = the hen; the alternative reading removed |
| 1 | n | low | «подрушки» "stands where one expects подружки": does not say why it is kept; the italic ш (this edition's way of marking a spoken form) and the sound (ж is said ш before к) are the reason | rewritten: подружки spelled as it sounds, italic ш both times, kept as printed |
| 1 | n | low | «ея»/«её» explained as "the print rarely writes ё": the real reason for two spellings is the pre-1918 rule, genitive ея / accusative её, ее (and the tale follows it throughout: отъ нея, за ея услугу, but аукали ее, ее дѣвки заманули) | rewritten accordingly |
| 24 | n | low | addressee stated without the reason; «сухой, немазаный» offered as the jesting phrase without support | the reason added (the guest is asked in, seated and treated, and the fox is fed next); "the old half-scolding formula такой-сякой, немазаный" |
| 0 | n | low | "here she is simply a peasant child, not a girl made of snow": the tale does not say; what it shows is a village girl berrying with her friends | "nothing in this tale makes her a girl of snow: she is a village child who goes berrying with her friends" |
| 8 | n | low | медвѣдюшка "made up for the occasion": unverifiable | phrase cut |

## Drafter's doubts, settled

- «тоже» = то же: right; the note explains it and `l`/`i` render 'the same'. A global override тоже→то же would break тоже 'also' elsewhere; the mt is spelling-only per token. Leave; this is one more case for the per-tale override already asked in QUESTIONS.md.
- «подчивать»: left, not overridden to потчевать. The form differs from the modern word in two letters (д/т, и/е) that are not pre-1918 letters, and both are said the same; the convention changes only what the 1918 reform changed. The note gives the modern word.
- «подрушки»: kept as printed (see the scan check): the italic ш marks the spoken form, so it is no misprint and stays out of emend.json.
- Who «такая-сякая, немазанная» addresses: the fox. The feminine singular fits both the fox and the girl, but the speech invites the addressee into the izba and asks where to seat her and what to treat her with, and the next sentence feeds the fox «за ея услугу»; one's own granddaughter is not received as a guest.
- What «пустили бы ее въ поле» refers to: the hen. The fox is not captive and needs no releasing; the old couple carry the hen in a sack to the place the fox named and let it out there for her.
- titleEn: keep "Snegurushka and the Fox". "The Snow Maiden" is the English name of Снегурочка, the snow-child whom the old couple make and who melts; nothing of that is in this text. Here Снѣгурушка is simply the granddaughter's name, she has village girlfriends, goes berrying, climbs a tree, rides home on the fox, and is not of snow; the printed title is not Снегурочка either, so the brief's bracketed-famous-name rule does not apply. "The Snow Maiden and the Fox" would promise a different tale. parts.json still has "The Snow Maiden and the Fox" and must be set to match at publish.

## Checked and left as they are (findings refused, with reasons)

- `i` "bear, dear sir" for «батюшка медвѣдюшка» is a little stiff but keeps both words' weight (respect + pet form). Kept.
- "you dear unbuttered thing" for «немазанная»: literal 'unsmeared, ungreased', and the note explains the formula; kept.
- лисица 'a she-fox' in `l`, 'a fox' / she in `i`: house rule for лиса followed. Kept.
- The note's moral at unit 29 ("the tale ends on the old people's ingratitude without a word of comment"): a fair reading of what the text does (they take leave of the fox politely and then set the dog on her). Kept.
- Unit 14 l "the-same, that also to-the-bear": и = 'also' is right. Kept.
- The doubtful «одна» (speck or acute, QUESTIONS.md) does not change the reading 'only'; kept.
- sayNames (Снегурушка, Снегурушку): the only inflected forms in the tale. Kept.

## Pass 2 — glossary

Checked every new entry against every occurrence in the four tales, and every published entry this tale uses. Merge simulated by script (/tmp/gc4/work/sim.py, build_afanasyev.py's own rules) in build order volk-i-koza → snegurushka-i-lisa → kot-i-lisa → lisa-i-petukh onto the published afanasyev-glossary.json: no key redefined, every `__broaden__` key exists and begins with the then-current entry + " · " (то chains kot-i-lisa → lisa-i-petukh), every token (`afa_lib.tokens`/`word_key`) of each tale covered at its own part, every entry has " — " and is ≤260 characters, no straight apostrophes. Backups of the glosser's files: /tmp/gc4/<id>/gloss.json.

Corrected: аукали, ау (stress ау́кать, ау́); взлѣзла (взле́зть); заманули, заманувши (lemma заману́ть with stress, folk by-form of замани́ть, per the review); дали (stress да́ли, not дали́); такая-сякая (now "such-and-such, so-and-so", half-scolding, half-fond folk address, nom. sg. fem. of такой-сякой); немазанная (lemma нема́заный, one н as in the mt; the jesting formula такой-сякой, немазаный).
Broadened: своихъ (gen. pl., отъ своихъ подругъ), одна ('alone, the only one'), пустили ('let go, set loose'), посадили ('put into').
Doubts settled: подрушки = подру́жка spelled as said, kept (entry right); заманули/заманувши fixed as above; такая-сякая/немазанная fixed as above. Known gap: мѣшокъ and лисицѣ are defined here and cover kot-i-lisa (въ мѣшокъ acc.; къ лисицѣ dat.) — verified.
