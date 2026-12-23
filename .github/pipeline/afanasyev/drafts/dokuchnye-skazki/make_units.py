#!/usr/bin/env python3
"""Writes units.json (and novel-forms.json) for dokuchnye-skazki. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: how the unit begins, looked for from the previous cut on.
Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "dokuchnye-skazki"
ENTS = [
 ("a. Жили-были",
  "a. There-lived-there-were two little-brothers, two little-brothers — a sandpiper and a crane.",
  "a. Once there lived two little brothers, two little brothers, a sandpiper and a crane.",
  "A докучная сказка is a tale that pesters (докучать ‘to pester, to weary’): a joke played on someone who keeps begging for a story, for it is over at once, or it never ends. The print labels these tales with Latin letters, kept here; the voice reads the Russian а and б. «Жили-были» ‘there lived, there were’ is the standard opening of a Russian tale, here in the plural. «братца» is the genitive singular of братецъ, a fond form of братъ ‘brother’: два ‘two’ takes that case. «да» here is the folk ‘and’. куликъ is a general name for the small wading birds, sandpipers and snipe. Old letters: ъ after a final consonant is silent; ѣ, in the next lines, is read е; і is read и."),
 ("Накосили",
  "Mowed they a little-stack of-little-hay, set [it] in-the-middle of-the-little-field.",
  "They mowed a little stack of hay and stood it in the middle of the little field.",
  "Almost every noun is a diminutive: стожокъ from стогъ ‘haystack’, сѣнцо from сѣно ‘hay’, польцо, a folk form, from поле ‘field’. «сѣнца́» is the genitive after ‘a stack (of)’, «польца́» the genitive after «середи», the folk form of посреди ‘in the middle of’. The stress marks are the printer’s: they bring out the rhyme, which the last word of the tale takes up. на- in «накосили» means mowing until there is a certain amount. ‘It’ is not said, as often in Russian when the object has just been named."),
 ("Не сказать ли",
  "Not to-tell [question] the tale again from the end?",
  "Shouldn’t we tell the tale again, from the end?",
  "The trap closes: nothing has happened, and the teller already offers to begin again. A bare infinitive with «ли» asks ‘shall I, shall we?’, and «не» in front makes it a suggestion, ‘shouldn’t we?’. «съ конца» is ‘from the end’, where one expects съ начала ‘from the beginning’; it completes the rhyme «сѣнца́ … польца́ … конца», and in a tale as short as this the end leads straight back to the start."),
 ("b. Жилъ-былъ",
  "b. There-lived-there-was an old-man, at the old-man was a well, and in the well [there was] a dace; right here to-the-tale [is] the end.",
  "b. Once there lived an old man, the old man had a well, and in the well there was a dace, and that’s the end of the tale.",
  "The print has «d.», a misprint for «b.», corrected here: this is the second of the three tales, and the book’s table of contents lists them as a, b, c. «у старика былъ» ‘at the old man was’ is the Russian for ‘the old man had’. «въ колодцѣ-то»: колодецъ ‘well’ loses its е when endings are added, and -то lightly points at the word, ‘and in that well’. «я(е)лѐцъ» is елецъ, the dace, a small river fish; Afanasyev puts the usual е in brackets after the я that he prints for the local form, and the voice reads елецъ. Afanasyev’s own footnote: “A fish.” «тутъ и» is ‘and right here, and with that’; «сказкѣ конецъ» is ‘an end to the tale’, with the tale in the dative. The fish seems to be there for the rhyme: елецъ, конецъ."),
 ("(Записаны",
  "(Recorded in Vologda province, Nikolsk district.)",
  "(Recorded in Vologda province, Nikolsk district.)",
  "The collector’s line. «Записаны» ‘recorded, written down’ is a short passive participle in the plural, because it covers the two tales above; the third, below, has no place given. Vologda province lay in the north of European Russia, and Nikolsk district in its east. No collector is named. The print gives the adjectives of place small letters; today the names would be written Вологодская губерния, Никольский уезд."),
 ("«Сказать ли",
  "“To-tell [question] to-you a tale about a white bull-calf?”",
  "“Shall I tell you the tale of the white bull-calf?”",
  "The most famous of these teasing tales: сказка про бѣлаго бычка, ‘a tale about a white bull-calf’, is still the Russian for the same thing said over and over. The third tale has no letter of its own in the print. «Сказать ли тебѣ» is again the infinitive with ли, ‘shall I tell you?’, with ‘you’ in the dative. бычокъ is the diminutive of быкъ ‘bull’; про takes the accusative, which for a living creature of this kind looks like the genitive: «бѣлаго бычка» (now spelled белого). Afanasyev’s own footnote, set at the end of the tale: “And so on, until the one is tired of asking and the other of answering. In Voronezh province they usually ask: ‘Shall I tell you a tiresome little tale?’ — Tell it. ‘You say: tell it, I say: tell it; shall I tell you a tiresome little tale?’ — No need. ‘You say: no need, I say: no need; shall I tell you a tiresome little tale?’ and so forth.”"),
 ("— Скажи.",
  "— Tell.",
  "“Tell me.”",
  "«Скажи» is the imperative of сказать, the same verb as in the question. The print puts the teller’s words in quotation marks and gives the listener only a dash."),
 ("«Ты-скажи, да я-скажи, да сказать",
  "“You-‘tell’, and I-‘tell’, and to-tell [question] to-you a tale about a white bull-calf?”",
  "“You say ‘tell me’, and I say ‘tell me’, and shall I tell you the tale of the white bull-calf?”",
  "The listener’s own word is thrown back. «Ты-скажи, да я-скажи» leaves out the verb of saying: ‘you (say) “tell”, and I (say) “tell”’, as the Voronezh version in Afanasyev’s footnote spells out: «Ты говоришь: разскажи, я говорю: разскажи». The hyphens tie each pronoun to the quoted word. Then the question comes round again, unchanged."),
 ("— Скажи.",
  "— Tell.",
  "“Tell me.”",
  "Whatever the listener says will be caught and repeated in the same way; in the Voronezh version ‘no need’ is no escape either."),
 ("«Ты-скажи, да я-скажи, да чего",
  "“You-‘tell’, and I-‘tell’, and what at us will-be, and until-when this will-be!",
  "“You say ‘tell me’, and I say ‘tell me’, and what will come of it all, and how long will this go on!",
  "«чего» is the genitive of что, used in folk speech for plain что ‘what’. «у насъ будетъ» ‘at us will be’: what will we have, what will come of it all. «докуль» is a folk word for ‘until when, how long’; standard Russian has докуда and the bookish доколе. The teller pretends to be the one who is losing patience."),
 ("Сказать ли тебѣ",
  "To-tell [question] to-you a tale about a white bull-calf?”",
  "Shall I tell you the tale of the white bull-calf?”",
  "And we are back at the first line. The print stops here, but the game does not: Afanasyev’s footnote says that it goes on until one of the two is tired of it."),
]
ABOUT = ("Tale 37 of the fourth part of Afanasyev’s collection, under its printed title Докучныя сказки: three tiny teasing tales for people who will not stop asking for a story. "
 "Two are over almost before they begin; the third, about a white bull-calf, never ends. "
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
json.dump({"title": "Докучныя сказки", "titleEn": "Tiresome Tales", "about": ABOUT, "sayNames": ["елец", "сенца", "польца", "докуль"], "sentences": units},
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
