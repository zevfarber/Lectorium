#!/usr/bin/env python3
"""Writes units.json (and novel-forms.json) for griby. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: how the unit begins, looked for from the previous cut on.
Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "griby"
ENTS = [
 ("Вздумалъ",
  "Took-a-notion the mushroom, puzzled-out the cep; under a little-oak sitting, at all the mushrooms looking, he-began to-give-orders: “come you, white-milkcaps, to me to the war.”",
  "The mushroom took a notion, the cep thought it out; sitting under a little oak, looking round at all the mushrooms, he began to give his orders: “Come to me, you white milkcaps, come to the war!”",
  "The tale is a string of small rhymes, set as prose. The грибъ ‘mushroom’ and the боровикъ are one and the same: the cep (Boletus edulis), the finest catch of the Russian forest, named from боръ ‘pine wood’. Afanasyev’s own footnote gives two other openings: «Грибъ-грибъ-боровикъ, всѣмъ грибамъ полковни́къ...» ‘Mushroom, mushroom, cep, colonel over all the mushrooms…’, or «Царь грибной сталъ звать грибовъ на войну...» ‘The mushroom tsar began to call the mushrooms to war…’. He marks полковни́къ with a stress moved to the end for the rhyme, and sets the -овъ of «грибовъ» in italics: the mushrooms are put in the form for living beings (accusative = genitive), as if they were people. «сидючи», «глядючи» ‘sitting’, ‘looking’ are folk forms in -ючи, where standard Russian has сидя, глядя; they rhyme. «сталъ» + infinitive = ‘began to’. A бѣлянка, from бѣлый ‘white’, is a pale woodland milkcap. The old letters: ъ after a final consonant is silent; ѣ is read е; і is read и."),
 ("Отказалися бѣлянки",
  "Refused the white-milkcaps: “we [are] mushroom noblewomen! not we-go to the war.”",
  "The white milkcaps refused: “We are ladies of the mushroom nobility! We’re not going to the war.”",
  "Each kind answers with a rhyme on its own name, and the first three plead their place in Russian society: here бѣлянки, дворянки. A дворянка is a woman of the дворянство, the landowning nobility. «грибовыя» ‘of the mushrooms’ is a folk adjective; the standard one is грибной. «отказалися» is ‘refused’, with the full ending -ся where standard Russian shortens it to -сь after a vowel (отказались). «не йдемъ» is не идемъ ‘we are not going’: after a vowel the и of идти shrinks to й. Russian leaves out ‘are’: «мы … дворянки» ‘we [are] noblewomen’."),
 ("— Приходите, рыжики",
  "— Come, saffron-milkcaps, to me to the war.",
  "“Come to me, saffron milkcaps, come to the war!”",
  "The cep calls again; from here on the print marks his calls only with a dash. A рыжикъ is the saffron milkcap, orange all over: the name comes from рыжій ‘ginger, red-haired’. «приходите» is the imperative of the imperfective приходить, the usual choice for an invitation. «на войну», with the accusative, is ‘to war’: movement towards."),
 ("Отказались рыжик",
  "Refused the saffron-milkcaps: “we [are] rich peasants, not obliged to the war to-go!”",
  "The saffron milkcaps refused: “We are well-to-do peasants, we’re not bound to go to war!”",
  "The usual stress is ры́жики. Here the print seems to carry an accent on the last syllable, рыжики́ (the mark is small and may be damaged), and that makes the rhyme with мужики́ ‘peasants’, just as полковни́къ rhymes with боровикъ in the footnote to the first line. «повинны» is the short plural of повинный, today mostly ‘guilty’, here in its older sense ‘bound, under a duty’; compare повинность ‘compulsory service’. This time the verb has the standard ending, отказались."),
 ("— Приходите вы, волнушки",
  "— Come you, pink-milkcaps, to me to the war.",
  "“Come to me, you pink milkcaps, come to the war!”",
  "A волнушка is the woolly milkcap, pink, with rings on its cap and a shaggy edge. «вы» beside an imperative is not needed for the grammar; it singles out the people addressed: ‘you there’."),
 ("Отказалися волнушки",
  "Refused the pink-milkcaps: “we [are] the-gentry’s cooks! not we-go to the war.”",
  "The pink milkcaps refused: “We are cooks to the gentry! We’re not going to the war.”",
  "The rhyme is волнушки, стряпушки. A стряпушка is a fond form of стряпуха ‘woman cook’, from стряпать ‘to cook’; господскій is ‘belonging to the господа, the masters’. Afanasyev’s own footnote gives another answer: «Мы старушки» ‘We are little old women’, which rhymes just as well. The spelling rules of the time asked for -ія with a feminine plural (господскія), as in «грибовыя дворянки» above; the print has -іе."),
 ("— Приходите вы, опенки",
  "— Come you, honey-mushrooms, to me to the war.",
  "“Come to me, you honey mushrooms, come to the war!”",
  "The опёнокъ, honey mushroom, grows in crowds on and around tree stumps, and its name says so: о ‘around’ + пень ‘stump’. The е is said ё, as the modern line shows; books of this time seldom print the two dots."),
 ("Отказалися опенки",
  "Refused the honey-mushrooms: “at us the legs [are] very thin! we not go to the war.”",
  "The honey mushrooms refused: “Our legs are very thin! We’re not going to the war.”",
  "They plead no rank, only their build: a honey mushroom does stand on a long, slender stalk, and Russian calls a mushroom’s stalk its ‘leg’ (ножка, here ноги). «у насъ ноги … тонки», literally ‘at us the legs are thin’, is the everyday way to say ‘our legs are thin’: у + genitive names the owner. «тонки» is the short plural of тонкій ‘thin’, and it rhymes with опёнки."),
 ("— Приходите, грузди",
  "— Come, milk-mushrooms, to me to the war.",
  "“Come to me, milk mushrooms, come to the war!”",
  "A груздь is the milk mushroom, big, white and firm, prized in Russia for salting. A proverb has it that once you have called yourself a груздь, you must climb into the basket: назвался груздемъ, полѣзай въ кузовъ."),
 ("«Мы грузди",
  "“We milk-mushrooms — [are] lads close-knit, we-will-go to the war!”",
  "“We milk mushrooms are lads who stick together. We’ll go to the war!”",
  "This time there is no «отказалися»: the pattern breaks, and somebody says yes. «ребятушки» is a warm form of ребята ‘lads’, the way an officer spoke to his soldiers. «дружны» is the short plural of дружный ‘close, acting as one’, from другъ ‘friend’; it half rhymes with грузди. A short form set beside its noun like this belongs to songs and rhymes; plain prose would say дружные ребятушки. The dash stands for ‘are’. «пойдемъ» (пойдём) is the perfective future, ‘we will go, we will set off’, against the «не йдемъ» ‘we are not going’ of the others; the same form also means ‘let us go!’."),
 ("Это было",
  "This was, when tsar-pea was-at-war with the mushrooms.",
  "This was in the days when Tsar Pea was at war with the mushrooms.",
  "«царь-горохъ», Tsar Pea, is the comic king of ‘once upon a time’: при царѣ Горохѣ ‘under Tsar Pea’ is still the Russian for ‘ages and ages ago’. So the last line dates the story to never, and also tells us, for the first time, who the enemy was. «какъ» here means ‘when’. In «воевалъ съ грибами» the съ + instrumental names the enemy: ‘with’ as in ‘at war with’, not ‘together with’."),
 ("(Записана",
  "(Recorded in Orenburg province.)",
  "(Recorded in Orenburg province.)",
  "The collector’s line. «Записана» ‘recorded, written down’ is a short passive participle, feminine because it agrees with an understood сказка ‘tale’. Orenburg province lay at the southern end of the Urals. No collector is named."),
]
ABOUT = ("Tale 35 of the fourth part of Afanasyev’s collection, under its printed title Грибы. The cep, sitting under his oak, "
 "calls the mushrooms to war; one kind after another finds a reason to stay at home, each in a rhyme on its own name, until the last is asked. "
 "The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.")

src, fixes = A.emended(TID)
units, e = [], 0
for b in src["blocks"]:
    t, starts = b["text"], []
    pos = 0
    while e < len(ENTS) and t.find(ENTS[e][0], pos) >= 0:
        at = t.find(ENTS[e][0], pos)
        starts.append((at, ENTS[e])); pos = at + 1; e += 1
    assert starts and starts[0][0] == 0, t[:60]
    ends = [s[0] for s in starts[1:]] + [len(t)]
    for (a, x), z in zip(starts, ends):
        units.append({"t": t[a:z].strip(), "l": x[1], "i": x[2], "n": x[3]})
assert e == len(ENTS)
json.dump({"title": "Грибы", "titleEn": "The Mushrooms", "about": ABOUT, "sayNames": [], "sentences": units},
          open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
g = json.load(open(os.path.join(A.ROOT, "afanasyev-glossary.json"), encoding="utf-8"))["glossary"]
new = {}
for n, u in enumerate(units, 1):
    for x in A.tokens(u["t"]):
        k = A.word_key(x)
        if k not in g and n not in new.setdefault(k, []):
            new[k].append(n)
json.dump(new, open(os.path.join(HERE, "novel-forms.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(units), "units,", len(new), "new forms")
