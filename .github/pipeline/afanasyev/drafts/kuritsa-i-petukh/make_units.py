#!/usr/bin/env python3
"""Writes units.json for kuritsa-i-petukh. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: the first words of the unit, looked for in the block
from the previous cut on. A changed source that breaks a marker stops the script. n = None: no note.
The chain is cut at the same places in every round (hay / milk / leaf / refrain), so parallel links have the
same English; only the note differs. Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "kuritsa-i-petukh"
src, fixes = A.emended(TID)


def hay(n=None):
    return ("косу нести",
            "the scythe to-carry to the haymakers, the haymakers will-give of-hay, the hay to-carry to the cow, the cow will-give of-milk,",
            "the scythe must be carried to the mowers, the mowers will give hay, the hay must be carried to the cow, the cow will give milk,", n)


def milk(n=None):
    return ("молоко нести",
            "the milk to-carry to the girl, the girl will-give threads, the threads to-carry to the little-lime, the little-lime will-give of-leaf,",
            "the milk must be carried to the girl, the girl will give thread, the thread must be carried to the lime tree, the lime tree will give a leaf,", n)


def leaf(n=None):
    return ("листъ нести",
            "the leaf to-carry to the little-river, the little-river will-give of-water, the water to-carry to the little-cock, —",
            "the leaf must be carried to the river, the river will give water, the water must be carried to the cockerel —", n)


def refrain(n=None, l_end="”", i_end="”"):
    return ("подавился пѣтушокъ",
            "has-choked the little-cock on-a-bean little-grain: neither puffs nor breathes, just-as-if dead lies!" + l_end,
            "the cockerel has choked on a bean: there’s not a puff in him, there’s not a breath in him, he lies there just as if he were dead!" + i_end, n)


BLOCKS = [
 # 0
 [
  ("Ходятъ курица",
   "Walk the hen with the cock on the priest’s threshing-floor.",
   "A hen and a cock are walking about on the priest’s threshing floor.",
   "«курица съ пѣтухомъ» ‘the hen with the cock’ is the everyday Russian way of saying ‘the hen and the cock’: съ + instrumental. The two count as one plural subject, so the verb is plural, ходятъ. ходить is walking about, with no single goal, and the present tense sets the scene as if before our eyes. «на поповомъ гумнѣ» ‘on the priest’s threshing floor’: гумно is the place where the sheaves were beaten out, so a bird would look for loose seed there; поповъ is a possessive adjective made from попъ ‘priest’. Old letters, in every line: ъ after a final consonant is silent; ѣ is read е; і is read и."),
  ("Подавился пѣтушокъ",
   "Choked the little-cock on-a-bean little-grain.",
   "The cockerel choked on a bean.",
   "«подавиться» ‘to choke’ takes the instrumental of the thing choked on: бобовымъ зе́рняткомъ, literally ‘a little bean seed’. бобовый is the adjective from бобъ ‘bean’; зе́рнятко is a diminutive of зерно ‘grain, seed’. From here on the cock is always пѣтушокъ and the hen курочка, both diminutives. The verb stands first, as it often does in a told tale."),
  ("Курочка сжалѣ̀лась",
   "The little-hen took-pity, went to the little-river to-ask of-water.",
   "The little hen took pity on him and went to the river to ask for water.",
   "«сжалѣ̀лась» ‘took pity’: standard Russian says сжалилась; the teller’s form follows жалѣть ‘to pity’. «просить воды»: after просить the thing asked for stands in the genitive (вода → воды), here also ‘some water’. пошла + infinitive tells the purpose: ‘went to ask’."),
  ("Рѣчка говоритъ",
   "The little-river says: “go to the little-lime, ask of-leaf, then indeed I-will-give of-water!”",
   "The river says, “Go to the lime tree and ask for a leaf, and then I’ll give you water!”",
   "«поди» ‘go’ is the everyday spoken imperative beside standard пойди. липка is a diminutive of липа ‘lime tree, linden’. «проси лѝста»: genitive after просить again; the printed accent puts the stress on the stem, where today’s standard has листа́. «дамъ» ‘I will give’ is the future of the perfective дать. This is the first of the bargains the whole tale is made of: one helper after another wants something first."),
  ("— Липка, липка!",
   "— Little-lime, little-lime! give of-leaf:",
   "“Lime tree, lime tree! Give me a leaf:",
   "The hen is speaking now, at the lime tree already; the print marks her speech only with a dash, and the tale does not stop to say that she went. «листу» is a second genitive of листъ, in -у, used by some masculine nouns after ‘give’, ‘ask’ and the like for ‘some’, so ‘some leaf’. The river said лѝста and the hen says листу: the same case, two endings."),
  leaf("«листъ нести къ рѣчкѣ» has no subject and no finite verb: a bare infinitive for what has to be done, ‘the leaf must be carried to the river’. You will meet it in every link of the chain. Note how the case changes as each thing passes on: рѣчка дастъ воды ‘will give some water’ (genitive, a quantity), then воду нести ‘the water must be carried’ (accusative, that same water, the whole of it). «дастъ» is the perfective future, ‘will give’."),
  refrain("The refrain that closes each of the hen’s pleas. «спышѝтъ» and «сдышѝтъ» are a rhyming pair, both about breathing. Afanasyev’s own footnote: «Пыша̀ть — дышать», that is, пышать means дышать ‘to breathe’, citing the 1852 dictionary of regional Russian (Опытъ областнаго великорусскаго словаря, p. 185). Standard Russian has пы́шет and ды́шит, without the prefix с- and with the stress on the stem. «ни … ни» is ‘neither … nor’. «ровно» here is not ‘evenly’ but the folk ‘just like, as if’.", ""),
  ("Липка сказала",
   "The little-lime said: “go to the girl, ask threads; at that-time I-will-give of-leaf!”",
   "The lime tree said, “Go to the girl and ask for thread, and then I’ll give you a leaf!”",
   "«въ тѣ-поръ» is dialect for ‘at that time, then’, from пора ‘time’; it does the work of the river’s тогда. «дѣвка» is the plain village word for an unmarried girl; it need not be rude here. «нитки» can be the genitive singular of нитка ‘thread’ or the accusative plural ‘threads’; the next line treats them as plural."),
  ("— Дѣвка, дѣвка!",
   "— Girl, girl! give threads, the threads to-carry to the little-lime, the little-lime will-give of-leaf,",
   "“Girl, girl! Give me thread, the thread must be carried to the lime tree, the lime tree will give a leaf,",
   "The hen again, with only a dash to show it. Each plea begins with the newest link and runs back down the chain to the cock. In «нитки нести» the word is accusative plural: the singular would be нитку. «лѝсту» is the genitive in -у, ‘some leaf’, as before."),
  leaf(),
  refrain(None, " —"),
  ("Дѣвка говоритъ",
   "The girl says: “go to the cow, ask of-milk; at that-time I-will-give threads.”",
   "The girl says, “Go to the cow and ask for milk, and then I’ll give you thread.”",
   "The print has «далъ», a misprint for «дамъ», corrected here. далъ would be ‘(he) gave’; дамъ ‘I will give’ is what the lime tree says before her and the cow after her. «молока» is the genitive of молоко after проси."),
  ("Пришла курочка къ коровѣ",
   "Came the little-hen to the cow: “cow, cow! give of-milk,",
   "The little hen came to the cow: “Cow, cow! Give me milk,",
   "From here on the tale does tell us that she arrives, and puts her pleas in quotation marks. «дай молока»: the genitive for ‘some milk’; compare «молоко нести» in the next line, accusative, ‘the milk must be carried’."),
  milk(),
  leaf(),
  refrain(),
  ("Корова говоритъ",
   "The cow says: “go, little-hen, to the haymakers, ask at them of-hay; at that-time I-will-give of-milk.”",
   "The cow says, “Go to the mowers, little hen, and ask them for hay, and then I’ll give you milk.”",
   "«къ сѣнокосамъ»: Afanasyev’s own footnote: «Т. е. косцамъ» ‘that is, to the mowers’. Today сенокос is haymaking itself or a hayfield; here it means the people who cut the hay (сѣно ‘hay’ + кос-, as in косить ‘to mow’). «попроси у нихъ сѣна»: you ask у + genitive of the person, and the thing asked for is in the genitive too."),
  ("Пришла курочка къ сѣнокосамъ",
   "Came the little-hen to the haymakers: “haymakers, haymakers! give of-hay, the hay to-carry to the cow, the cow will-give of-milk,",
   "The little hen came to the mowers: “Mowers, mowers! Give me hay, the hay must be carried to the cow, the cow will give milk,",
   "«дайте» is plural, because she is speaking to several people; to the cow, the girl and the lime tree she said дай. «сѣна» is genitive, ‘some hay’, then «сѣно» accusative, ‘the hay’."),
  milk(),
  leaf(),
  refrain(),
  ("Сѣнокосы говорятъ",
   "The haymakers say: “go, little-hen to the smiths, that they-should-forge a scythe.”",
   "The mowers say, “Go to the smiths, little hen, and have them forge a scythe.”",
   "«чтобы сковали косу»: чтобы + a past-tense form says what someone wants another person to do, ‘so that they should forge’. сковать is ‘to forge’; коса is a scythe here (the same word also means a plait of hair). This time the mowers leave out ‘and then we’ll give you hay’. The print has no comma after «курочка»."),
  ("Пришла курочка къ кузнецамъ",
   "Came the little-hen to the smiths: “smiths, smiths! forge for-me a scythe,",
   "The little hen came to the smiths: “Smiths, smiths! Forge me a scythe,",
   "«скуйте» is the plural imperative of сковать ‘to forge’; the ов of the infinitive turns to у, as in the smiths’ скуёмъ ‘we will forge’ later. «мнѣ» is the dative, ‘for me’."),
  hay("«косу» is a whole object, not a quantity, so it is accusative both times, in «скуйте мнѣ косу» and here. «дадутъ» ‘they will give’ is the plural beside дастъ ‘will give’."),
  milk(),
  leaf(),
  refrain(),
  ("Кузнецы сказали",
   "The smiths said: “go, little-hen, to the Laya-people, ask at them of-charcoal; at that-time we-will-forge for-you a scythe.”",
   "The smiths said, “Go to the Laya folk, little hen, and ask them for charcoal, and then we’ll forge you a scythe.”",
   "Afanasyev’s own footnote: «Ла́яна» are the people of the village of Laya, which stands on a small river of the same name that flows into the Northern Dvina; they make charcoal for the port smithies. So the last helpers are real people of the far north, near Arkhangelsk, where the tale was written down. They alone ask for nothing in return. Ла́янамъ is the dative plural. «уголья» is the genitive of уголье ‘charcoal’, a collective noun; smiths needed charcoal for the forge."),
  ("Пришла курочка къ Ла́янамъ",
   "Came the little-hen to the Laya-people: “Laya-people, Laya-people! give of-charcoal, the charcoal to-carry to the smiths, the smiths will-forge a scythe,",
   "The little hen came to the Laya folk: “Laya folk, Laya folk! Give me charcoal, the charcoal must be carried to the smiths, the smiths will forge a scythe,",
   "The last plea and the longest: the whole chain is now in it. «Ла́яна» ends in -а but is plural, as «дайте» shows; standard Russian names for people of a place end in -яне. «уголья» is genitive, ‘some charcoal’; «у̀голье» is accusative, and its printed accent marks the stress on the first syllable."),
  hay(),
  milk(),
  leaf(),
  refrain(),
 ],
 # 1
 [
  ("Дали Ла̀яна",
   "Gave the Laya-people of-charcoal;",
   "The Laya folk gave charcoal;",
   "Now the chain runs the other way, and in the past tense: дастъ ‘will give’ becomes дала ‘gave’, and дадутъ ‘they will give’ becomes дали. «Дали» is plural, agreeing with Ла̀яна."),
  ("снесла курочка",
   "carried the little-hen the charcoal to the smiths, the smiths forged a scythe;",
   "the little hen carried the charcoal to the smiths, and the smiths forged a scythe;",
   "«снесла» is the past of the perfective снести, here ‘to carry (to someone), to deliver’. It answers the infinitive нести of the pleas: what was to be carried has now been carried."),
  ("снесла косу",
   "carried the scythe to the haymakers, the haymakers mowed of-hay;",
   "she carried the scythe to the mowers, and the mowers cut some hay;",
   "«накосили сѣна»: на- on the verb with a genitive after it means doing something until there is a good amount, ‘mowed a quantity of hay’."),
  ("снесла сѣно",
   "carried the hay to the cow, the cow gave of-milk;",
   "she carried the hay to the cow, and the cow gave milk;", None),
  ("снесла молоко",
   "carried the milk to the girl, the girl gave threads;",
   "she carried the milk to the girl, and the girl gave thread;", None),
  ("снесла нитки",
   "carried the threads to the little-lime, the little-lime gave of-leaf;",
   "she carried the thread to the lime tree, and the lime tree gave a leaf;", None),
  ("снесла листъ",
   "carried the leaf to the little-river, the little-river gave of-water;",
   "she carried the leaf to the river, and the river gave water;", None),
  ("снесла воду",
   "carried the water to the little-cock: he lies, neither puffs nor breathes, has-choked on the priest’s threshing-floor on-a-bean little-grain!",
   "she carried the water to the cockerel: he lies there, there’s not a puff in him, there’s not a breath in him, on the priest’s threshing floor he has choked on a bean!",
   "The tale stops here. It does not say that the hen gave him the water, or that he died; but he lies as he lay before, without breath, so it seems the water has come too late. The refrain returns without «ровно мертвый» ‘just as if dead’. After a run of past tenses the present «лежитъ» shows what the hen sees when she gets there. The end goes back to the words of the beginning, the priest’s threshing floor and the bean."),
 ],
 # 2
 [
  ("(Записана въ",
   "(Recorded in Arkhangelsk district by Mr A. Kharitonov.)",
   "(Recorded in Arkhangelsk district by Mr A. Kharitonov.)",
   "The collector’s line. «Записана» ‘recorded, written down’ is a short passive participle, feminine because it agrees with an understood сказка ‘tale’. «г.» is short for господинъ ‘Mr’, and the instrumental Харитоновымъ names the person who did it. An уѣздъ was a district, a division of a province; this one lay around the northern port of Arkhangelsk, which fits the Laya charcoal-burners of the tale."),
 ],
]

sents = []
assert len(BLOCKS) == len(src["blocks"]), "blocks: %d in script, %d in source" % (len(BLOCKS), len(src["blocks"]))
for bi, (b, ents) in enumerate(zip(src["blocks"], BLOCKS)):
    text, pos = b["text"], [0]
    assert text.startswith(ents[0][0]), (bi, ents[0][0])
    for e in ents[1:]:
        k = text.find(" " + e[0], pos[-1] + 1)
        assert k > 0, "marker not found in block %d: %r" % (bi, e[0])
        pos.append(k + 1)
    cut = [text[p:q].rstrip(" ") if q else text[p:] for p, q in zip(pos, pos[1:] + [None])]
    assert " ".join(cut) == text, "block %d does not tile" % bi
    for t, (_, l, i, n) in zip(cut, ents):
        assert l and i and len(A.tokens(t)) < 60, t
        u = {"t": t, "l": l, "i": i}
        if n:
            u["n"] = n
        sents.append(u)

# the same Russian always has the same English (closing marks aside)
seen = {}
for s in sents:
    k = "".join(A.tokens(s["t"]))
    v = (s["l"].rstrip("” —"), s["i"].rstrip("” —"))
    assert seen.setdefault(k, v) == v, s["t"]
# each correction opens its unit's note
for e in fixes:
    u = [s for s in sents if e["read"] in s["t"]]
    assert any(s.get("n", "").startswith("The print has «" + e["print"].split()[0] + "»") for s in u), e
# Afanasyev's footnotes: in the note of the first unit with the word
for f in src["footnotes"]:
    u = [s for s in sents if f["word"] in s["t"]][0]
    assert "Afanasyev’s own footnote:" in u["n"], f

units = {
 "title": "Курица и пѣтухъ",
 "titleEn": "The Hen and the Cock",
 "about": "Tale 27 of the fourth part of Afanasyev’s collection, under its printed title Курица и пѣтухъ. A cock chokes on a bean, and the hen runs for water; but the river wants a leaf first, the lime tree wants thread, and so the errand grows link by link while he lies there. The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.",
 "sayNames": [],
 "sentences": sents,
}
json.dump(units, open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sents), "units")
