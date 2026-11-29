import json
P='/home/user/Lectorium/.github/pipeline/ani/drafts/ani-134/units.json'
D=json.load(open(P)); S=D['sentences']
def W(u,reading,nth=0):
    ws=[w for w in S[u]['words'] if w['reading']==reading]; return ws[nth]
def G(u,reading,gi,role,tr,nth=0):
    g=W(u,reading,nth)['glyphs'][gi]; g['role']=role; g['tr']=tr
def say(u,reading,new,nth=0):
    W(u,reading,nth)['say']=new
def rep(u,f,old,new):
    assert S[u][f].count(old)==1,(u,f,old); S[u][f]=S[u][f].replace(old,new)
def setf(u,f,old,new):
    assert S[u][f]==old,(u,f,S[u][f]); S[u][f]=new
# --- coding alignments
G(0,'dwꜣ',0,'phon','dwꜣ'); G(28,'dwꜣ',0,'phon','dwꜣ')
G(2,'ḥḥ',0,'num','ḥḥ')
w=W(3,'ḥnmmt'); w['glyphs'][0].update(role='phon',tr='ḥnmm'); w['glyphs'][3].update(role='phon',tr='t'); w['say']='henememet'
rep(3,'n',"which writes the word, with m, m and t as complements,","which writes ḥnmm, with m and m as complements and then t,")
G(8,'ꜥwt',0,'phon','ꜥwt')
G(18,'ꜣst',0,'log','ꜣs'); G(25,'ꜣst',0,'log','ꜣs')
G(27,'sḏt',0,'log','sḏ')
G(23,'nṯrt',1,'comp','t')
for u in (29,32):
    w=[x for x in S[u]['words'] if x['reading'].startswith('sqdd')][0]
    assert w['glyphs'][4]['sign']=='W24'; w['glyphs'][4].update(role='det',tr='')
rep(29,'n',"here with the pot nw before the boat, not read;","here with the pot (W24) before the boat, not read and coded as a classifier, as Spell 15 codes it in the same word (015-d);")
rep(32,'n',"the pot nw (not read) and the boat;","the pot W24 (not read, coded as a classifier as in line 21) and the boat;")
# mn·ti as 015-b
w=W(20,'mn·ṯi'); g=w['glyphs']
g[2].update(role='det',tr=''); g[4].update(role='suff',tr='·ṯ'); g[5].update(role='suff',tr='i')
w['morph']=[{'lemma':'mn','g':[0,1,2,3]},{'lemma':'·ti','g':[4,5]}]; w['say']='menetji'
rep(20,'n',"then the tethering rope ṯ (V13, approximate), Y1a, a second loop (coded V13, approximate; doubtful) and the reed: the stative of mn with the ending ·ṯi, here the 3rd person feminine, agreeing with wrrt, its ṯ written twice.",
 "then a tall loop (V13, approximate), Y1a, a second loop (coded V13, approximate; doubtful) and the reed. It is coded as Spell 15 codes the same group (015-b): the first loop and Y1a stand after mn as classifiers, and the second loop, the tethering rope ṯ, with the reed writes the ending ·ṯi. This is the stative of mn, here the 3rd person feminine, agreeing with wrrt.")
# --- say forms
say(1,'ind','inedj')
for u in (1,4,28): say(u,'wiꜣ·f','wiaef')
say(2,'s','es'); say(13,'pr','peri'); say(14,'n·k','nek')
w=W(15,'tn'); w['reading']='ṯn'; w['say']='tjen'
say(15,'šfšft','shefshefet')
say(18,'nbt-ḥwt','Nephthys'); say(25,'nbt-ḥwt','Nephthys'); say(19,'swty','Seth')
say(22,'iw·f','iuef'); say(23,'ḫftyw·f','kheftyuef')
# --- l / i / n
setf(1,'i',"Hail to you, who are within his bark, rising (Twice.)!","Hail to you who are in his bark, rising (Twice.)!")
setf(4,'i',"Khepri within his bark: he has felled Apep.","Khepri, who is in his bark: he has felled Apep.")
setf(6,'i',"the destroyers (?), who would destroy (?) the bark of Ra.","the destroyers (?) who destroy (?) the bark of Ra.")
setf(8,'l',"fall(?) · you · to · the-earth · placed(?) · (as)-small-cattle · on · earth · as · fish","your-hinder-parts(?) · to · the-earth · placed(?) · (as)-small-cattle · on · earth · as · fish")
setf(8,'i',"you fall (?) to the earth, and are put (?) upon the earth as cattle, as fish.","your hinder parts (?) (go) to the earth, and (you) are put (?) upon the earth as small cattle, as fish.")
rep(8,'n',"then ·tn. Budge reads χepṭu-ten, 'ye shall fall down', and a sense like 'fall, be cast down' suits the line, but the word is not otherwise known (an unexplained ḫpd occurs in an earlier part), so the rendering is a guess.",
 "then ·tn. The word is not otherwise known in these parts (an unexplained ḫpd occurs in an earlier part). It is taken here as a noun with ·tn 'your', ḫpdw 'hinder parts, buttocks (?)', in parallel with tpw·tn 'your heads' just before: heads to the sky, hinder parts to the earth; no verb is written, and '(go)' is supplied. Budge reads χepṭu-ten as a verb, 'ye shall fall down', which also fits the line; either way the sense is a guess.")
rep(9,'n',"if it is in 'by', its agent is missing too.","if it is in 'by', its agent is missing too; the same two signs write ini 'bring' in earlier parts, which is possible here as well.")
setf(17,'l',"destroy(?) · you · them · as · Osiris · scribe · Ani · in · the-bark · (of)-his-lord · Ra · Horus","destroy(?) · you · them · from · Osiris · scribe · Ani · from · the-bark · (of)-his-lord · Ra · Horus")
setf(17,'i',"You destroy (?) them, as the Osiris, the scribe Ani, in the bark of his lord, Ra-Horus.","You destroy (?) them, (keeping them) from the Osiris, the scribe Ani, (and) from the bark of his lord, Ra-Horus.")
rep(17,'n',"m Wsir … is taken as the m of predication, 'as the Osiris', and m wiꜣ nb·f as 'in the bark of his lord', the direct genitive with no n.",
 "m Wsir … and m wiꜣ nb·f are both taken as m 'from' (Budge also has 'from' at the second): the enemies are kept from the dead man and from the bark of his lord (the direct genitive, with no n). 'As the Osiris', the m of predication, would make the Osiris Ani the 'you' who destroys, which the plural ·tn does not allow.")
setf(19,'i',"as they did for Horus, who drives back the gang of Seth.","as they did for Horus, who repels the gang of Seth.")
setf(22,'i',"they have seen the Osiris Ani, true of voice, as Horus, he being in favour (?) through the Great Crown: fall upon your faces!","they have seen the Osiris Ani, true of voice, as Horus, he being in the favour (?) of the Great Crown: fall upon your faces!")
rep(22,'n',"how it is joined to ḥs (Budge supplies '[through]') is not shown in the signs.","how it is joined to ḥs (Budge supplies '[through]') is not shown in the signs; it is taken as a direct genitive, 'the favour of the Great Crown'.")
setf(23,'l',S[23]['l'],S[23]['l'].replace("vindicated · (is) · Osiris","vindicated · is(?) · Osiris",1))
assert 'is(?)' in S[23]['l']
setf(23,'i',"Vindicated is the Osiris Ani, true of voice, against his enemies, in the sky above and in the sky below, in the council of every god and of every goddess.","The Osiris Ani, true of voice, is vindicated against his enemies, in the sky above and in the sky below, in the council of every god and of every goddess.")
rep(23,'n',"the construction is loose and is rendered 'vindicated is …'.","the construction is loose; l shows the order, and i gives it as a plain statement, 'the Osiris Ani … is vindicated'.")
setf(25,'l',S[25]['l'],S[25]['l'].replace("· of · newness","· of · new"))
assert S[25]['l'].endswith('of · new')
open(P,'w').write(json.dumps(D,ensure_ascii=False,indent=1))
print('ok')
