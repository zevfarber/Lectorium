"""Reviewer pass 2: morph glosses for words whose lemma entry combines more than one sense."""
import json, os
P = os.path.join(os.path.dirname(__file__), '..', 'units.json')
u = json.load(open(P))
S = u['sentences']
SET = {  # (unit, reading, lemma): gloss
 (10, 'iw', 'iw'): 'opens a statement (particle; not translated)',
 (13, 'iw', 'iw'): 'opens a statement (particle; not translated)',
 (23, 'iw·f', 'iw'): 'opens a statement (particle; not translated)',
 (23, 'iw·i', 'iw'): 'opens a statement (particle; not translated)',
 (4, 'wrt', 'wr'): 'great',
 (11, 'wrty', 'wr'): 'great',
 (5, 'nfrw', 'nfrw'): "Neferu (a princess's name; 'beauty')",
 (7, 'ꜥr', 'ꜥr'): 'go up, ascend',
 (23, 'ꜥr', 'ꜥr'): 'approach, draw near (?)',
 (17, 'rḫ', 'rḫ'): 'know',
 (20, 'rḫ', 'rḫ'): 'know',
 (18, 'ḥr', 'ḥr'): 'on, upon',
 (23, 'ḥr', 'ḥr'): 'on (with an infinitive: the progressive)',
 (31, 'nht', 'nht'): 'the Sycamore (a place)',
 (34, 'ḫp·n·i', 'ḫpi'): 'meet, come upon',
 (11, 'ḫtm·ti', '·ti'): 'it (stative ending, feminine or dual subject)',
}
done = set()
for (k, rd, lem), gl in SET.items():
    for w in S[k]['words']:
        if w['reading'] == rd:
            for m in w['morph']:
                if m['lemma'] == lem:
                    assert not m.get('gloss'), (k, rd)
                    m['gloss'] = gl
                    done.add((k, rd, lem))
assert done == set(SET), set(SET) - done
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print(len(done), 'morph glosses set')
