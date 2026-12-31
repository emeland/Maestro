import music21 as M,glob,json,os,sys
from concurrent.futures import ProcessPoolExecutor as X
SKIP=['Mariage_dAmour','Spring_Waltz','G_Minor_Bach.mxl','G_Minor_Bach_Original','Hungarian_Sonata','Casa_de_Papel']
def conv(f):
    try:
        s=M.converter.parse(f)
        try:e=s.expandRepeats()
        except Exception:e=s
        ps=list(e.parts); 
        if len(ps)<1:return
        md=e.metadata;out=[]
        for h,p in enumerate(ps[:2]):
            for n in p.stripTies().flatten().notes:
                if n.duration.isGrace or n.quarterLength<=0:continue
                if 'ChordSymbol' in n.classes:continue
                for q in n.pitches:out.append([round(float(n.offset),4),round(float(n.quarterLength),4),q.midi,h])
        bars=[round(float(m.offset),4) for m in ps[0].getElementsByClass('Measure')]
        ts=ps[0].flatten().getElementsByClass(M.meter.TimeSignature);ts=[ts[0].numerator,ts[0].denominator] if ts else [4,4]
        bpm=None
        for t in e.flatten().getElementsByClass(M.tempo.MetronomeMark):
            b=t.getQuarterBPM()
            if b:bpm=b;break
        return dict(f=os.path.basename(f),title=(md.title or '') if md else '',by=(md.composer or '') if md else '',np=len(ps),bpm=bpm,ts=ts,bars=bars,len=round(float(e.duration.quarterLength),4),n=sorted(out))
    except Exception as x:return dict(f=os.path.basename(f),err=repr(x)[:120])
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob('mt/scores/*.mxl')) if not any(k in f for k in SKIP)]
    with X() as p:r=[x for x in p.map(conv,fs)]
    json.dump(r,open('mt.json','w'))
    for x in r:print(x['f'][:50],x.get('err') or (x['np'],x['bpm'],x['ts'],len(x['bars']),x['len'],len(x['n']),'monotone' if x['bars']==sorted(set(x['bars'])) else 'BARS!',x['by'][:30]))
