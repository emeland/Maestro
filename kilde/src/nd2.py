import json,re,glob,gzip,base64,music21 as M,warnings
warnings.filterwarnings('ignore')
K,B,F,J,R,S='Klassisk','Barnesanger','Folkemusikk','Jul','Ragtime','Salmer og gospel'
out=[]
ND={'Blue Bells of Scotland':F,'Scotland the Brave':F,"Sailor's Hornpipe":F,'Rattling Bog':F,'Little Brown Jug':F,'John Peel':F,'Garry Owen':F,'Drowsy Maggie':F,'Nick Nack Paddy Whack':B,'Grand Old Duke of York':B,'Golden Slippers':F,'The Minstrel Boy':F,"Fisher's Hornpipe":F,'Korybushka':F,'Arkansas Traveller':F,'When You And I Were Young Maggie':F,'All The Way To Galway':F,"Prince Charlie's Welcome to Skye":F,'The Kesh Jig':F,'Kesh Jig':F}
NM={'Korybushka':'Korobusjka','Grand Old Duke of York':'The Grand Old Duke of York','When You And I Were Young Maggie':'When You and I Were Young, Maggie'}
want=dict(ND)
for f in sorted(glob.glob('nd/ABC_cleaned/*.abc')):
    for blk in re.split(r'\n(?=X:)',open(f,encoding='utf8',errors='replace').read()):
        t=re.search(r'^T:(.*)$',blk,re.M)
        if not t or t[1].strip() not in want:continue
        nm=t[1].strip()
        try:
            s=M.converter.parse(blk,format='abc')
            if isinstance(s,M.stream.Opus):s=s.scores[0]
            try:s=s.expandRepeats()
            except Exception:pass
            p=s.parts[0].stripTies();fl=p.flatten();n=[];ch=[]
            for o in fl.notes:
                if isinstance(o,M.harmony.ChordSymbol):ch.append((float(o.offset),[q.pitchClass for q in o.pitches],(o.bass() or o.root()).pitchClass))
                elif o.quarterLength>0 and not o.duration.isGrace:
                    for q in o.pitches:n.append([round(float(o.offset),4),round(float(o.quarterLength),4),q.midi,0])
            ts=fl.getElementsByClass(M.meter.TimeSignature)[0];ts=[ts.numerator,ts.denominator]
            bars=sorted({round(float(m.offset),4) for m in p.getElementsByClass('Measure')});ln=max(a+b for a,b,_,_ in n)
            step=1.5 if ts[1]==8 else 1;ch.sort()
            for i,(t0,pc,ba) in enumerate(ch):
                e=ch[i+1][0] if i+1<len(ch) else ln;k=0;t=t0
                b0=36+ba if ba>=4 else 48+ba
                up=sorted({(48+(c)) if 48+c>b0+2 else 60+c for c in pc if c!=ba})[:2]
                while t<e-.01:
                    d=round(min(step,e-t),4)
                    for q in([b0] if k%2==0 or not up else up):n.append([round(t,4),d,q,1])
                    t+=step;k+=1
            low=min(q[2] for q in n if not q[3])
            out.append(dict(title=NM.get(nm,nm),by='Tradisjonell',g=ND[nm],bpm=110 if ts[1]==8 else 100,ts=ts,bars=bars,len=round(max(ln,bars[-1]+.01),4),n=sorted(n),src='Nottingham'));want.pop(nm)
        except Exception as x:print('FEIL',nm,repr(x)[:100])
print('mangler',list(want))
json.dump(out,open('nd2.json','w'));print(len(out))
for x in out:
    if x['src']=='Nottingham':print(x['title'],x['ts'],len(x['bars']),x['len'],len(x['n']),[q[2] for q in x['n'] if not q[3]][:8])
