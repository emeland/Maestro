# slår sammen lydene fra src/smp2 (pack2.py) og src/lib (bank.py)
import json,base64,re
s=open('lyder.v1.html').read();j=json.load(open('lyder.v1.json'));T=dict(re.findall(r'<script type="text/plain" id="ly-(\w+)">(.*?)</script>',s,re.S));B=json.load(open('bank.json'))
T.pop('pianet',0);j.pop('pianet',0)
for new,k,cuts in(('steinway','st',(52,86)),('rhodes','ep',(76,)),('vibra','vb',()),('cembalo','hc',())):
    t=open(f'src/lib/{k}.b64').read();b=b'';ix=[]
    for L,m,o,n,g,ct,*_ in B[k]:
        d=base64.b64decode(t[o:o+n]);ix.append([L,round(m-ct/100,3),len(b),len(d),g]);b+=d
    j[new]={'ix':ix,'cuts':list(cuts)};T[new]=base64.b64encode(b).decode()
json.dump(j,open('lyder.json','w'),separators=(',',':'));open('lyder.html','w').write('\n'.join(f'<script type="text/plain" id="ly-{k}">{v}</script>' for k,v in T.items()));print({k:round(len(v)/1e6,1) for k,v in T.items()})
