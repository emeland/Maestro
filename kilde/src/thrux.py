import re,os,json,sys,music21 as M,ch
from concurrent.futures import ProcessPoolExecutor as X
def ut(txt):
    # skriv ut gjentakelsene etter *>[...] i kern-filen
    L=txt.splitlines();ex=None;S=[('',[])]
    for l in L:
        c=l.split('\t')[0]
        m=re.match(r'\*>\s*\[(.*?)\]',c)
        if m and not re.search(r'\t\*>[A-Z]\d',l) and (',' in m[1] or ex is None) and not c.startswith('*> [B]'):
            ex=ex or m[1].split(',');continue
        if c.startswith('*>norep'):continue
        m=re.match(r'\*>([A-Z]\d?[a-z]?)$',c)
        if m:S.append((m[1],[]));continue
        S[-1][1].append(l)
    if not ex:return None
    names=[n for n,_ in S];D=dict(S)
    ex=[('E1' if (k==len(ex)-3 and v=='E2') else v) for k,v in enumerate(ex)]
    if any(v not in D for v in ex) or len(set(names))!=len(names):raise ValueError('merker '+str(names)+str(ex))
    # avslutningen (*- og kommentarer) skal bare med til slutt
    last=S[-1][1];i=next(k for k,l in enumerate(last) if l.startswith('*-'));tail=last[i:];del last[i:]
    o=S[0][1]+[l for v in ex for l in D[v]]+tail
    return '\n'.join(re.sub(r'(=[^\t]*?)(:\|[!|]*:?|!?\|?:)[^\t]*',lambda m:re.sub(r'[:|!]','',m[0]) or '=',l) if l.startswith('=') else l for l in o)+'\n'
def job(a):
    d,k,t,b=a;f=d+k+'.krn';os.makedirs('/tmp/kern',exist_ok=True)
    try:
        u=ut(open(f,errors='replace').read())
        if not u:return t,'ingen merker'
        ch.D='/tmp/kern/';open('/tmp/kern/'+k+'.krn','w').write(u);return ch.conv((k,t,b))
    except Exception as e:return t,repr(e)[:200]
if __name__=='__main__':
    J=re.search(r'^W=(.*)$',open('jop.py').read(),re.M)[1],re.search(r'^W=(.*)$',open('jop2.py').read(),re.M)[1]
    W=[('cs_joplin/kern/',*x) for s in J for x in eval(s) if x[0] not in('swipesy','pleasant')]
    H='humdrum-chopin-first-editions/kern/'
    W+=[(H,*x) for x in ch.W if x[0][:3] in('007','067','068','069','064')]
    with X() as p:r=list(p.map(job,W))
    old={s['title']:s for f in('joplin.json','joplin2.json','chopin.json') for s in json.load(open(f))};O=[]
    for (d,*_),(t,x) in zip(W,r):
        if isinstance(x,str):print(t,x);continue
        ln=x['ts'][0]*4/x['ts'][1];b=x['bars'];x['bars']=[q for i,q in enumerate(b) if not i or q>b[i-1]+.01]
        x.update(by=old[t]['by'],g=old[t]['g'],src=old[t]['src']);O.append(x);q=old[t]
        print(t,'før',len(q['bars']),q['len'],len(q['n']),'nå',len(x['bars']),x['len'],len(x['n']),'takter',len({*x['bars']}),'ulike',sorted({round(v-u,2) for u,v in zip(x['bars'],x['bars'][1:])}-{ln}))
    json.dump(O,open('thrux.json','w'))
