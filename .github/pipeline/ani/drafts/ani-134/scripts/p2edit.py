import json
P='/home/user/Lectorium/.github/pipeline/ani/drafts/ani-134/'
U=json.load(open(P+'units.json'))
S=U['sentences']

def rep(k, field, old, new):
    v=S[k][field]
    assert v.count(old)==1, (k, field, old, v.count(old))
    S[k][field]=v.replace(old,new)

def word(k, reading):
    ws=[w for w in S[k]['words'] if w['reading']==reading]
    assert len(ws)==1,(k,reading,len(ws))
    return ws[0]

# U6: the 'not know' alternative was dismissed without weighing it
rep(6,'n',"The well-known verb ḫm means 'not know', which makes poor sense against a bark; Budge's sense 'destroy' is followed here, with a query.",
    "The well-known verb ḫm means 'not know'; read so, the line would say 'the ignorant, who do not know the bark of Ra', which the grammar allows (ḫm with a direct object), though the enemy classifier and the slaughter all round point to a hostile act. Budge's sense 'destroy' is followed here, with a query, and 'not know' remains possible.")

# U8: house word for the ḫpd(t) noun is 'hindquarters' (017-c); the known ḫpdt not cited; ꜥwt as subject not weighed
rep(8,'l',"your-hinder-parts(?)","your-hindquarters(?)")
rep(8,'i',"your hinder parts (?) (go) to the earth","your hindquarters (?) (go) to the earth")
rep(8,'n',"The word is not otherwise known in these parts (an unexplained ḫpd occurs in an earlier part). It is taken here as a noun with ·tn 'your', ḫpdw 'hinder parts, buttocks (?)', in parallel with tpw·tn 'your heads' just before: heads to the sky, hinder parts to the earth;",
    "It is taken here as a noun with ·tn 'your', ḫpdw 'hindquarters (?)', in parallel with tpw·tn 'your heads' just before: heads to the sky, hindquarters to the earth. Spell 17 has the feminine ḫpdt 'hindquarters (?)' with the same first three signs (017-c), and an unexplained ḫpd occurs in another earlier part;")
rep(8,'n',"its subject is not written.","its subject is not written, unless ꜥwt is the subject ('small cattle are put upon the earth'), which the order also allows.")

# U14: gr is not an adjective-verb
rep(14,'n',"the adjective-verb placed first as the predicate, 'silent is …'.",
    "a sḏm·f (or the stative) with its subject idn after it, 'silent is …'; the imperative 'be silent!' addressed to the deputy is also possible.")

# U15: i 'mighty in dread' against l and note ('mighty of'), house 'great of dread' (043-…)
rep(15,'i',"mighty in dread:","mighty of dread:")
rep(15,'n',"'mighty in dread':","'mighty of dread':")

# U24: i 'standing with the White Crown upon his head' is Budge's sentence; 'with' is not written
rep(24,'i',"Words to be said over a great falcon, standing, with the White Crown on its head,",
    "Words to be said over a great falcon standing, the White Crown on its head,")

# U26: ḥknw N35 is a complement of the pot nw (one n in the reading); house 015-d codes it comp
w=word(26,'ḥknw'); g=w['glyphs'][2]; assert g['sign']=='N35' and g['role']=='phon'; g['role']='comp'
rep(26,'n',"(the wick ḥ, the basket k, water n, the pot nw and w)","(the wick ḥ, the basket k, water n as complement of the pot nw, and w)")

# U18: G14 in mwt·f with complement t: house codes phon mwt (14 places)
w=word(18,'mwt·f'); g=w['glyphs'][0]; assert g['sign']=='G14' and g['role']=='log'; g['role']='phon'

open(P+'units.json','w').write(json.dumps(U,indent=1,ensure_ascii=False))
print('ok')
