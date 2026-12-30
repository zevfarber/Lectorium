# The letters: how the readers write down Budge's page

The print is Drugulin's East Syriac type, fully vowelled. The page image is the authority for every letter **and every
point**: nothing is supplied from grammar, nothing is tidied. One printed line per line, as `page.line text`
(`432.7 …`; line 1 is the first Syriac line under the running head, headings included). Write the file with Python. Marks go straight after the letter
they stand on, in any order (the tools sort them).

**Two kinds of points.** Look at the shape first. **Oval, slanting** points are vowels and the hard/soft points. **Square** points are
the letters' own (ܕ below, ܪ above), syāmē, the stops, and the single points that tell like-spelled words apart. Enlarge at least
three times: at page size the two look alike, and most misreadings come from that.

| on the page | write | name |
|---|---|---|
| one point above + one below the letter | U+0732 ܲ | ptāḥā, a |
| two slanting points above | U+0735 ܵ | zqāpā, ā |
| two oval points below, level or nearly so | U+0738 ܸ | zlāmā pšīqā, e |
| two oval points below, one clearly under the other (steep) | U+0739 ܹ | zlāmā qašyā, ē |
| one point below ܝ or ܘ, sounding ī / ū | U+073C ܼ | ḥḇāṣā / rḇāṣā |
| one point above ܘ, sounding ō | U+073F ܿ | rwāḥā |
| two level points above a word | U+0308 ̈ | syāmē (plural); on the letter it stands over |
| one oval point below ܒ ܓ ܕ ܟ ܬ | U+0742 ݂ | rukkāḵā (soft) |
| the small bow below ܦ | U+032E ̮ | rukkāḵā of p |
| one oval point above ܒ ܓ ܕ ܟ ܦ ܬ | U+0741 ݁ | quššāyā (hard) |
| short stroke above a letter | U+0304 ̄ | the letter is silent (ܗ̄ܘܵܐ) |
| short stroke below a letter | U+0331 ̱ | mhaggyānā / marhṭānā |
| single **square** point above (often a little to the side) | U+0307 ̇ | participle and pronoun point: ܐܵܡ̇ܲܪ, ܚܵܙܹ̇ܐ, ܗܵܘ̇, ܗܵܝ̇, ܠܵܗ̇ |
| single **square** point below | U+0323 ̣ | perfect and other words: ܐܸܡ̣ܲܪ, ܚ̣ܙܵܘ, ܓ̣ܒ݂ܵܐ, ܡ̣ܢ, ܗ̄ܘ̣ܐ |
| **two square points below, level** | U+0324 ̤ | not a vowel: ܗ̤ܘ he, ܗ̤ܝ she, the full verb ܗܘ̤ܵܐ, the ending ܬ̤ of "she …" |
| small raised alaph over a letter | U+0711 ܑ | a short a: ܩܲܕܡܵܝܑܬ݂ |
| line over the letter(s) of a saying's number | U+0305 ̅ on **each letter** of the number | the number |

The long lines over headings are ornament: do not write them.

- ܪ has its own point and ܕ its own: they are part of the letter, never written as marks. **Syāmē over ܪ** swallows
  the letter's point: two points above ܪ are ܪ + U+0308.
- Many letters carry two or three marks at once. ܕ has its own square point below: a second, oval one beside it is rukkāḵā (ܒܕ݂ܘܼܒܵܪܐ), or the
  lower half of ptāḥā if there is an oval point above too (ܕܲ). With both, ܕ has two points beside each other and one above. Count.
- Stops as printed: `.` for the single point on the line, `:` (U+003A) for the upright pair, both after a saying's number and inside a
  sentence; `܆` or `܇` for a slanting pair, by its slope. The small four-point ornament (❖) at the end of a saying is not text: leave it out.
- The folio number in the margin and the `|` in the line are not text: leave them out. Signature marks (Roman numerals at the foot) too.
- Long joining strokes that only fill the line are not written.
- A letter or mark that the image leaves in doubt: write the likelier one and list it under the text as `?? page.line word: …`.

What the first part taught (paradise-153, two readers, 328 words: every letter the same, 60 differences in points):
the page often leaves out the vowel before a final ܐ (ܩܵܠܐ beside ܩܵܠܵܐ) and the soft point of ܕ: write only what is there. ܬ and ܒ with one
oval point above have quššāyā, not half a ptāḥā. Zlāmā on ܝ of ܡܫܲܝܸܢ is level. A name may be spelled two ways in one story: keep both.
