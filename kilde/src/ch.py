import music21 as M,json,sys,warnings,glob,os
from concurrent.futures import ProcessPoolExecutor as X
warnings.filterwarnings('ignore')
D='humdrum-chopin-first-editions/kern/'
W=[('028-1-BH-007','Preludium i A-dur, op. 28 nr. 7',66),('028-1-BH-020','Preludium i c-moll, op. 28 nr. 20',42),('028-1-BH-006','Preludium i h-moll, op. 28 nr. 6',60),('028-1-BH-015','Regndråpepreludiet, op. 28 nr. 15',76),('007-1-KI-001','Mazurka i B-dur, op. 7 nr. 1',150),('007-1-KI-002','Mazurka i a-moll, op. 7 nr. 2',120),('067-1b-GE-002','Mazurka i g-moll, op. 67 nr. 2',110),('067-1b-GE-004','Mazurka i a-moll, op. 67 nr. 4',126),('068-1-MEIf-002','Mazurka i a-moll, op. 68 nr. 2',116),('068-1-MEIf-003','Mazurka i F-dur, op. 68 nr. 3',132),('069-1-MEIf-001','Avskjedsvalsen, op. 69 nr. 1',138),('069-1-MEIf-002','Vals i h-moll, op. 69 nr. 2',140),('064-1a-BH-001','Minuttvalsen, op. 64 nr. 1',210),('072-1-MEIf-001-nocturne','Nocturne i e-moll, op. 72 nr. 1',60),('066','Fantaisie-Impromptu',150),('010-3','Tristesse, op. 10 nr. 3',50)]
def conv(a):
    k,t,b=a
    fs=sorted(glob.glob(D+k+'*.krn'))
    if k=='010-3':fs=sorted(glob.glob(D+'010*003.krn'))
    if not fs:return t,'finnes ikke'
    f=fs[0]
    try:
        s=M.converter.parse(f,format='humdrum')
        try:e=s.expandRepeats()
        except Exception as x:e=s
        ps=list(e.parts);hs=[]
        for p in ps:
            c=p.flatten().getElementsByClass('Clef');av=[q.midi for n in p.flatten().notes for q in n.pitches];hs.append(sum(av)/max(1,len(av)))
        hi=max(range(len(ps)),key=lambda i:hs[i]);out=[]
        for i,p in enumerate(ps):
            for n in p.stripTies().flatten().notes:
                if n.duration.isGrace or n.quarterLength<=0 or 'ChordSymbol' in n.classes:continue
                for q in n.pitches:out.append([round(float(n.offset),4),round(float(n.quarterLength),4),q.midi,0 if i==hi else 1])
        ts=ps[0].flatten().getElementsByClass(M.meter.TimeSignature)[0];bars=[round(float(m.offset),4) for m in ps[hi].getElementsByClass('Measure')]
        return t,dict(title=t,by='Chopin',g='Klassisk',bpm=b,ts=[ts.numerator,ts.denominator],bars=bars,len=round(float(e.duration.quarterLength),4),n=sorted(out),src='NIFC',f=os.path.basename(f),np=len(ps))
    except Exception as x:return t,repr(x)[:160]
if __name__=='__main__':
    with X() as p:r=list(p.map(conv,W))
    ok=[]
    for t,x in r:
        if isinstance(x,str):print('FEIL',t,x);continue
        L=x['ts'][0]*4/x['ts'][1];d=[round(b-a,2) for a,b in zip(x['bars'],x['bars'][1:])];odd=[(i,v) for i,v in enumerate(d) if abs(v-L)>.02]
        print(t,x['f'],x['np'],x['ts'],len(x['bars']),x['len'],len(x['n']),'ulike takter',odd[:8],[n[2] for n in x['n'] if n[3]==0][:9]);ok.append(x)
    json.dump(ok,open('chopin.json','w'))
