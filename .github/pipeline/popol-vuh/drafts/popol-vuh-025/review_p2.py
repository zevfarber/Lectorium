import json,sys,copy
sys.path.insert(0,'/home/user/Lectorium/.github/scripts')
from wordre import WORD_RE
D='/home/user/Lectorium/.github/pipeline/popol-vuh/drafts/popol-vuh-025/'
G=json.load(open('/home/user/Lectorium/popol-vuh-glossary.json'))
g=json.load(open(D+'gloss.json')); u=json.load(open(D+'units.json'))
u0=copy.deepcopy(u)
def rep(d,k,old,new):
    v=d[k]; assert v.count(old)==1,(k,old,v.count(old)); d[k]=v.replace(old,new)
B=g['__broaden__']
# novel entries
rep(g,'hucha',"(hucha chik chi qa b'an chike 'how shall we now do to them')","(Hucha chic chi ca ban chique? 'how shall we now do to them?')")
rep(g,'vxi',"uxi — (?) they become; form of ux","uxi — (?) become; a form of ux")
rep(g,'quiritahic',"+ -taj + -ik","+ -itaj + -ik")
rep(g,'chauax',g['chauax'],"chawax — be sown, sowing; ch- 'let, shall' + aw 'sow' + -ax, passive, written apart from oc (ta chauax oc, ta zaquiroc 'when there is sowing, when there is dawn'), the gods' old pair, as 001's chauaxoc")
rep(g,'quiritaric',"perhaps from kir 'untie, spread out' + -ik (vue maui que quiritaric 'if not, they spread'); guess","perhaps kir 'untie, spread out' + -itar + -ik (vue maui chi quiritaric 'unless they spread'); guess")
rep(g,'yoho',"ca yoho 'let us undo it', c- 'ongoing' + yoh + -o ending of a transitive verb,","yoj + -o, the ending of a transitive verb (Xa ca yoho 'let us just undo (them)', ca- 'we'),")
rep(g,'hunamatah',"hun 'one' + -am + -atah, 'become as one' (chi hunamatah","jun 'one' + -am + -ataj, 'become as one' (xchi hunamatah")
rep(g,'lemo',"; the likeness of breath clouding a polished mirror","; vvach lemo 'the face of a mirror'")
rep(g,'xocohauab',"xocohau + -ab' plural","xokojaw + -ab', plural")
rep(g,'pocol',"from pok 'multiply' (cf. pocotahic),","pok 'multiply' (cf. pocotahic) + -ol, agent noun,")
rep(g,'quirol',"the ones who spread; paired with pocol,","the ones who spread; kir 'spread out' (cf. quiritahic) + -ol, agent noun, paired with pocol,")
rep(g,'ahquix',"plural of a people title,","a title,")
rep(g,'chax',g['chax'],"ch'ax — be called, be said; ch'a 'say' + -x, passive, as in vꜭhaxic, written with plain ch (chu chax 'as it is called', with ch- + u- in chu)")
rep(g,'zachel',"mana zachel","mavi zachel")
rep(g,'nimaquil',g['nimaquil'],"nimaqil — the great ones; nimaq 'great' (plural) + -il, written qu before i (v nimaquil amac 'the great ones of the nations')")
rep(g,'ꜩucun',g['ꜩucun'],"tzuqun — (?) provide, feed; tzuq 'provide' + -un, a verb of the root of ꜩucul 'provider' (ꜩucun, qui coon 'provide, sustain', of feeding the gods); doubtful")
rep(g,'pacaba',"in chi pacaba (chi cah pacaba 'they turn their face to the sky')","(chi cah chi qui pacaba qui vach 'to the sky they raise their faces')")
rep(g,'auila',"a- 'you' + il 'see' + -a (cohauila 'us you see it')","a- 'you' + w (before the vowel) + il 'see' + -a (coh auila 'see us', written cohauila)")
rep(g,'ata',"(cohata 'us you hear it')","(coh ata 'hear us', written cohata)")
rep(g,'zelavachin',g['zelavachin'],"selawachin — (guess) waiting and watching; 012's zelevachin with a for e, wach 'face' + -in on an unknown zela-, after Brasseur 'dans l'attente'; respelled by the letters")
rep(g,'avachin',g['avachin'],"awachin — (?) watching for; in quil avachin, divided as Brasseur (written quilava-chin), perhaps with wachin 'show the face'; doubtful")
rep(g,'moh',"(written moh a pizcalih, 'not us you forsake (?)')","(moh a pizcalih 'do not forsake us (?)')")
# broadenings
rep(B,'acaroc'," · Akarok — Ah; opens a prayer (Akarok! At Ꜯacol, at Bitol 'Ah, you Builder, you Shaper'); Brasseur 'Salut!'"," · akarok — (inferred) ah, hail; a cry opening a prayer (Acaroc! At Ꜯacol, at Bitol! 'Ah, you Builder, you Shaper!'), after Brasseur 'Salut!'")
rep(B,'pizcalih',"'do not you forsake us'","'do not forsake us'")
rep(B,'qui',"in qui vinac, qui ta raxal be 'many peoples, many green roads'","in qui chiri 'many there', qui vachibal vinac 'many the looks of the people', qui chic elenac 'many more gone out', qui ta raxal be 'many green roads'")
del B['huyubal']
B['chuh']=G['chuh']+" · chuj — (guess) mad, madmen; in quehe ri e chuh 'like the mad', perhaps the modern ch'uj 'mad', after Brasseur 'comme des insensés'; the letters respelled"
B['tepeu']=G['tepeu']+" · Tepew — Tepew; the name of one of the peoples of the east (Tepeu, Oloman, Cohah, Quenech, Ahau), not the creator; name kept"
B['ahau']=G['ahau']+" · Ajaw — Ajaw; the name of one of the peoples of the east, and in Ahau Quiche the name of a great house; name kept"
B['cumaꜩ']=G['cumaꜩ']+" · Kumatz — Kumatz; the name of one of the peoples who came from the east; name kept"
B['maha']=G['maha']+" · maja — (?) do not; in Maha ꜩaco 'do not let (us) fall', where Brasseur reads m'oh 'not us'; doubtful"
B['pa']=G['pa']+" · pa — (unclear) a particle in Ta xꜭohe pa qui chiri, not in Brasseur, left unrendered"
# units
S=u['sentences']
rep(S[25],'l',"He-of Tziquinaha","He-of Tz'iquinaha")
rep(S[25],'i',"those of Tziquinaha","those of Tz'iquinaha")
rep(S[25],'i',"Uchabaha","Vchabaha")
rep(S[33],'l',"many(?) its-look people","many(?) look people")
rep(S[50],'i',"and of what the people built, the people shaped walk by","and of what they walk by, the people built, the people shaped")
# asserts
mts={}
for a,b in zip(u0['sentences'],S):
    assert a['t']==b['t'] and a['mt']==b['mt']
    assert len(WORD_RE.findall(b['t']))==len(b['mt'])
    for t,m in zip(WORD_RE.findall(b['t']),b['mt']): mts.setdefault(t.lower(),set()).add(m.lower())
for k,v in g.items():
    if k=='__broaden__': continue
    assert v.split(' — ')[0].lower() in mts[k],k
for k,v in B.items():
    assert k in G and v.startswith(G[k]+' · '),k
    new=v[len(G[k])+3:]
    for part in new.split(' · '):
        assert part.split(' — ')[0].lower() in mts[k],(k,part)
json.dump(g,open(D+'gloss.json','w'),ensure_ascii=False,indent=1)
json.dump(u,open(D+'units.json','w'),ensure_ascii=False,indent=1)
print('ok',len(g)-1,len(B))
