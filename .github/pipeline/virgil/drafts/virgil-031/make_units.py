# Turn draft.py into units.json, cutting t from the edition (adapted from aeneid-001's).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
import virgil_lib as A, draft
P = A.part('virgil-031'); L = A.lines_of(P)
paras = {l['n'] for l in L if l['p']}; speaker = {l['n']: l['speaker'] for l in L if l.get('speaker')}
cuts = A.cut(P, [u[0] for u in draft.U])
sents = []; prev_end_line = None
for (t, ln), (_, l, i, n) in zip(cuts, draft.U):
    u = {'t': t, 'l': l, 'i': i, 'n': n}
    starts_line = prev_end_line != ln
    if starts_line and ln in paras:
        u['p'] = True
        if ln in speaker and not i.startswith(speaker[ln] + ': '): print('SPEAKER', ln, speaker[ln], repr(i[:30]))
    end = ln + t.count('\n')
    if any(s in speaker for s in range(ln + 1, end + 1)): print('CROSSES SPEAKER', ln)
    u['v'] = True; u['ln'] = ln; sents.append(u)
    prev_end_line = end
    if t.count('\n') != l.count('\n'): print('LINE COUNT', ln, repr(t[:30]))
    if t.count('\n') > 4: print('TOO LONG', ln)
A.jdump({'title': draft.TITLE, 'titleEn': draft.TITLE_EN, 'part': draft.PART, 'about': draft.ABOUT, 'sentences': sents}, os.path.join(HERE, 'units.json'))
print(len(sents), 'units; lines', sents[0]['ln'], '-', prev_end_line, '; paragraphs', sum(1 for s in sents if s.get('p')))
