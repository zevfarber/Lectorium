# Review: koza (two passes, 2026-12-09)

Edited in `units.json` by script (`/tmp/rv-smk/edit2.py`). `t` is unchanged; the units still tile the source (382 tokens).

## Pass 1: changes
**Severe (gate failure)**
- u4 `n`: the emend note opened "The print has «ка», …". The validator requires "The print has «ка тя людъ»" (the `print` of emend.json), so as written it would fail the gate. It now opens "The print has «ка тя людъ», a misprint for «на тя людъ», corrected here: …". The other emend note, u8 «Нѣть», already opens correctly, and it sits in the right unit (the refrain after the axe round).

**Moderate**
- u3 `n` «медвѣдь(я)»: the note said as fact that "the teller said медвѣдь". It is now hedged: медвѣдь would be the old accusative and the bracketed я gives the regular медвѣдя; the print does not say whether the я is Afanasyev's or the teller's alternative.
- u11: `i` "Written down in the province of Vologda" is made identical to no. 14's "(Taken down in Vologda province, Nikolsk district.)". The `n` is rewritten on no. 14's model: the "south-east, on the river Yug" facts are kept as plainly safe, and it adds that «Записана» agrees with сказка.

**Minor (punctuation follows the print)**
- u3, line 1: the print has «…орѣхами!». `l`/`i` had a comma; changed to "!".
- u10, line 2: the print has «…калёными,». `l`/`i` had "!"; changed to ",".
- u7 and u8, last line: the print has «;». `l` had ":"; changed to ";". `i` keeps ":" for idiom.

## Checked: repetitions
Every refrain and refusal line has the same `l` and the same `i` in every round, which I checked line by line. Examples: "There-is-no of-the-goat with nuts" / "No goat with the nuts"; "The bear not goes the wolves to-tear" / "The bear won't go to maul the wolves". In the final round only the verb changes (won't go → went), which is right.

## Refused
- `l` "The cudgels not goes": the plural noun with a singular verb is deliberate (it shows дубьё as a neuter collective singular), it is the same in every round, and the u5 note explains it. Kept.
- In u10, гнать is "drive" for the storm and the water but "chase" for the wolves and the goat. These are different objects, and each pairing is consistent across rounds. Kept.
- No mt-add is needed: козелъ→козёл and йдетъ→йдёт are already in mt-overrides.

## Pass 2
I re-read all 12 units. The grammar notes are true here: the genitive after нѣтъ; the genitive after the negated verb (козы гнать); and the accusative once the negation is gone (козу гнать). The old accusatives волки and медвѣдь are right, тя = тебя is right, and дубьё is neuter singular. The title footnote is in u0 and names Afanasyev. The verse line counts in `l`/`i` equal those in `t` in every unit.

For the main session: `afa_lib.tokens` turns «медвѣдь(я).» into the token `медвѣдья` (key), and `modern` gives "медведь(я". I did not check whether `say` and `tr` handle the bracket cleanly at build time.

The glosser's parses (read only) are correct. The `медвѣдья` entry is reasonable.

## Pass 2 — glossary
Second-pass glossary check (gloss.json edited by script; backup /tmp/gc8/koza/). The merge was simulated in build order onto the published glossary: no redefinitions, broadens chain, full coverage, all entries ≤260.
- **New broaden `медвѣдь`**: the published entry gave only nom./voc. Here the form is also accusative (Люди не йдутъ медвѣдь стрѣлять, in u4–u10). Added "· acc. sg. = nom., the old form (медвѣдь стрѣлять …)". No other tale in this batch touches this key.
- `медвѣдья`: `afa_lib.tokens` gives the token `медвѣдь(я` and `word_key` strips the bracket to `медвѣдья`, which is the key the build looks up. The entry is reworded to match the hedged u3 note: the old accusative медвѣдь, with the bracketed я giving the regular медве́дя. It no longer says whose the я is.
- `дубьё`: added the vocative use (добро же, дубьё!).
- **Modern line**: without an override, `modern` gives "медведь(я". I added drafts/koza/mt-add.json `{"медвѣдь(я": "медведя"}` on the precedent of `скота(ину`→скотину and `встрѣть(чать`→встречать in mt-overrides.json. With it, `mt` reads "медведя". `say`/`tr` keep a stray ")" ("медведя).") exactly as the published morozko-a/b do. That is a known limit of `spoken`, and I did not fix it here. Merge the mt-add into mt-overrides.json at build.
- The published entries волки (koza's own broaden), топоръ and камень are used in address (Добро же, …!). They are left without an explicit voc. because the nom. parse is true. This is cosmetic only.
