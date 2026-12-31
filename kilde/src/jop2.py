import json,ch
import music21 as M
W=[('peacherine','Peacherine Rag',84),('cascades','The Cascades',84),('sunflower','Sunflower Slow Drag',76),('swipesy','Swipesy',80),('gladiolus','Gladiolus Rag',76),('figleaf','Fig Leaf Rag',80),('heliotrope','Heliotrope Bouquet',72),('original','Original Rags',84),('paragon','Paragon Rag',80),('sugarcane','Sugar Cane',84),('countryclub','Country Club',80),('pleasant','Pleasant Moments',120),('binks','Binks Waltz',150)]
ch.D='cs_joplin/kern/'
r=[]
for a in W:
    t,x=ch.conv(a)
    if isinstance(x,str):print('FEIL',t,x);continue
    x.update(by='Joplin',g='Ragtime',src='Sapp');r.append(x);print(t,x['ts'],len(x['bars']),x['len'],len(x['n']),x['np'])
json.dump(r,open('joplin2.json','w'))
