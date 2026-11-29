import json
P='/home/user/Lectorium/.github/pipeline/ani/drafts/ani-134/units.json'
D=json.load(open(P)); S=D['sentences']
o="the construction is loose; l shows the order, and i gives it as a plain statement, 'the Osiris Ani … is vindicated'."
assert S[23]['n'].count(o)==1
S[23]['n']=S[23]['n'].replace(o,"the construction is loose, and the English gives it as a plain statement, 'the Osiris Ani … is vindicated'.")
open(P,'w').write(json.dumps(D,ensure_ascii=False,indent=1))
