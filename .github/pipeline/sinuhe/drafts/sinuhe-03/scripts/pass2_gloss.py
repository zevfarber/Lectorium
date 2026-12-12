"""Reviewer pass 2: gloss.json (the Sonnet glosser's) checked entry by entry against units.json and corrected in place.
Each corrected entry asserts the glosser's text it replaces, so run once. Result: exactly one entry per morph lemma of
units.json that is not in known-lemmas.json, plus "__broaden__" (old known entry whole + " · " + the new sense) for every
known lemma whose entry does not cover this part's use."""
import json
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-03/'
u = json.load(open(D + 'units.json'))
known = json.load(open(D + 'known-lemmas.json'))
g = json.load(open(D + 'gloss.json'))
used = list(dict.fromkeys(m['lemma'] for s in u['sentences'] for w in s['words'] for m in w['morph']))


def fix(L, old_part, new_entry):
    assert old_part in g[L], (L, g[L])
    assert new_entry.startswith(L + ' — '), L
    g[L] = new_entry


# --- major
# tm: the example misnamed the construction: tm·f ir is 'he does not do'; 'not fail to do' is n tm·f ir
fix('tm', "tm·f ir 'he does not fail to do'",
    "tm — not to do, fail to (negative verb; the verb it negates follows in the negatival complement: tm·f ir 'he does "
    "not do'; with the negation n, n tm·f ir 'he does not fail to do') · a second word of the same spelling: to be "
    "complete, whole (verb)")
# ꜥwt: 'the game of the desert' is the remembered wording pass 1 removed from unit 29
fix('ꜥwt', "ꜥwt ḫꜣst 'the game of the desert'",
    "ꜥwt — small cattle, flocks, goats and sheep; wild goats (noun f., collective; ꜥwt ḫꜣst 'the flocks of the "
    "hill-country', the beasts of the desert hills; Maspero 'chèvres sauvages')")
# --- minor
# inw: 'the catch (of hunting)' is the remembered wording pass 1 removed from unit 31, not a sense of the word
fix('inw', "the catch (of hunting)",
    "inw — what is brought: produce, gifts, tribute (noun m., plural in form; from ini 'bring'; Maspero 'rapports, "
    "présents, tributs')")
# ḏꜣsi: 'keep in check' changes the force of Maspero's 'diriger' (pass 1 removed it from unit 43)
fix('ḏꜣsi', "keep in check (?)",
    "ḏꜣsi — to direct, govern (?) (verb; Maspero's zââsouî 'régler, diriger, commander'; reading and sense uncertain)")
# msi: msyt 'births' is not an established noun; it rests on Maspero; the usual msyt is 'supper'
fix('msi', "· msyt, births, those born (?) (noun f.)",
    "msi — to give birth, bear; (passive) to be born (verb; infinitive mst 'birth', 'giving birth') · msyt (?), births, "
    "those born (noun f.; Maspero 'naissances'; not the msyt 'supper' of the same spelling) (?)")
# mḥty: 'feminine and plural mḥtt' conflates the forms; the derivation from a noun mḥt is not supported
fix('mḥty', "feminine and plural mḥtt",
    "mḥty — northern (nisba adjective; plural mḥtyw, feminine mḥtt, the feminine plural also written mḥtt) · also the "
    "north (noun)")
# --- style
fix('bꜣq', "the moringa tree; its oil",
    "bꜣq — the moringa tree (?); its oil, ben-oil (noun m.; Maspero 'huile de ban')")
fix('ꜥwꜣ', "participle ꜥwꜣ 'one who is robbed' or 'robber'",
    "ꜥwꜣ — to rob, plunder (verb; as a participle, 'robber', or, passive, 'one who has been robbed')")

B = g['__broaden__']
for L, e in B.items():
    assert e.startswith(known[L] + ' · '), L   # the glosser's broadenings keep the old entry whole
# ḥqꜣ: the verb is not 'from ḥqꜣ ruler' (an unsupported derivation)
assert B['ḥqꜣ'].endswith(" · to rule, govern (verb; from ḥqꜣ 'ruler')")
B['ḥqꜣ'] = known['ḥqꜣ'] + " · to rule, govern (verb)"
# missing broadenings: known entries that do not cover this part's use
B['rwi'] = known['rwi'] + " · with r, to go off against, set out against (a land) (?)"
B['wꜥ'] = known['wꜥ'] + " · alone, unique (wꜥ pw 'he is the only one')"

assert set(k for k in g if k != '__broaden__') == set(L for L in used if L not in known)
assert all(L in known and L in used for L in B)
assert all(v.startswith(k + ' — ') for k, v in g.items() if k != '__broaden__')
json.dump(g, open(D + 'gloss.json', 'w'), ensure_ascii=False, indent=1)
print('entries', len(g) - 1, 'broaden', len(B))
