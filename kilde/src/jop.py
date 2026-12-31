import json,ch
import music21 as M
W=[('solace','Solace',72),('bethena','Bethena',126),('easywinners','The Easy Winners',76),('pineapple','Pine Apple Rag',84),('elite','Elite Syncopations',76),('weepingwillow','Weeping Willow',76),('chrysanthemum','The Chrysanthemum',80)]
ch.D='cs_joplin/kern/'
r=[]
for a in W:
    t,x=ch.conv(a)
    if isinstance(x,str):print('FEIL',t,x);continue
    x.update(by='Joplin',g='Ragtime',src='Sapp');r.append(x);print(t,x['ts'],len(x['bars']),x['len'],len(x['n']),x['np'])
json.dump(r,open('joplin.json','w'))
