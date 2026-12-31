import json,re,glob,gzip,base64,music21 as M,warnings
warnings.filterwarnings('ignore')
K,B,F,J,R,S='Klassisk','Barnesanger','Folkemusikk','Jul','Ragtime','Salmer og gospel'
MT={'Arabesque_L':('Arabesque nr. 1','Debussy',K),'Ave_Maria':('Ave Maria','Schubert',K),'Bach_Minuet_in_G':('Menuett i G-dur','Petzold/Bach',K),'Bach_Toccata':('Toccata og fuge i d-moll','Bach',K),'Beethoven_Symphony':('Skjebnesymfonien, 1. sats','Beethoven',K),'Bella_Ciao.mxl':('Bella ciao','Italiensk folkesang',F),'Canon_in_D.mxl':('Canon i D','Pachelbel',K),'Canon_in_D_easy':('Canon i D (lett)','Pachelbel',K),'Carol_of_the_Bells.mxl':('Carol of the Bells','Leontovytsj',J),'Carol_of_the_Bells_easy':('Carol of the Bells (lett)','Leontovytsj',J),
'Chopin_-_Nocturne_Op._9_No._1':('Nocturne op. 9 nr. 1','Chopin',K),'Chopin_-_Nocturne_Op_9_No_2':('Nocturne op. 9 nr. 2','Chopin',K),'Clair_de_Lune__':('Clair de lune','Debussy',K),'DANSE_VILL':('Landsbydans','Beethoven',K),'Dance_of_the_sugar':('Sukkerfeens dans','Tsjajkovskij',J),'Erik_Satie':('Gymnopédie nr. 1','Satie',K),'Flight_of':('Humlens flukt','Rimskij-Korsakov',K),'Fur_Elise.mxl':('Für Elise','Beethoven',K),'Fur_Elise_-_Beethoven':('Für Elise (nybegynner)','Beethoven',K),'Fur_Elise_Easy':('Für Elise (lett)','Beethoven',K),'Gnossienne':('Gnossienne nr. 1','Satie',K),'Greensleeves':('Greensleeves','Engelsk folkesang',F),
'Happy_Birthday_To_You_C':('Bursdagssangen (C-dur)','Tradisjonell',B),'Happy_Birthday_To_You_P':('Bursdagssangen','Tradisjonell',B),'Hungarian_Dance':('Ungarsk dans nr. 5','Brahms',K),'J._S._Bach_-_Air':('Air','Bach',K),'La_Campanella':('La Campanella','Liszt',K),'Lacrimosa':('Lacrimosa','Mozart',K),'Liebestraum':('Liebestraum nr. 3','Liszt',K),'Maple_Leaf':('Maple Leaf Rag','Joplin',R),'Nocturne_No._20':('Nocturne i ciss-moll','Chopin',K),'Nocturne_in_E-flat':('Nocturne op. 9 nr. 2 (lett)','Chopin',K),'Ode_to_Joy':('Til gleden (variasjon)','Beethoven',K),'Passacaglia.mxl':('Passacaglia','Händel/Halvorsen',K),'Piano_Sonata_No._11':('Tyrkisk marsj','Mozart',K),'Prelude_I_in':('Preludium i C-dur','Bach',K),'Prelude_No._2':('Preludium i c-moll','Bach',K),'Prlude_Opus_28':('Preludium i e-moll','Chopin',K),'Schubert_Ser':('Serenade','Schubert/Liszt',K),'Sonata_No._16':('Sonate i C-dur, K. 545','Mozart',K),'Sonate_No._14_Moonlight_1st':('Måneskinnssonaten, 1. sats','Beethoven',K),'Sonate_No._8':('Pathétique, 2. sats','Beethoven',K),'Swan_Lake':('Svanesjøen','Tsjajkovskij',K),'The_Entertainer_-_Scott_Joplin.mxl':('The Entertainer','Joplin',R),'Waltz_Opus_64':('Vals op. 64 nr. 2','Chopin',K),'Waltz_in_A':('Vals i a-moll','Chopin',K),'Waltz_of':('Blomstervalsen','Tsjajkovskij',J)}
out=[]
def reg(L,n):
    b=[];t=0
    while t<n-.01:b.append(round(t,4));t+=L
    return b
for x in json.load(open('mt.json')):
    if x.get('err'):continue
    m=[v for k,v in MT.items() if x['f'].startswith(k)]
    if not m:continue
    L=x['ts'][0]*4/x['ts'][1];bars=x['bars']
    if any(b-a>L*2.5 or b<=a for a,b in zip(bars,bars[1:])):bars=reg(4,x['len'])
    out.append(dict(title=m[0][0],by=m[0][1],g=m[0][2],bpm=round(x['bpm'] or 90),ts=x['ts'],bars=bars,len=x['len'],n=x['n'],src='MuseTrainer'))
# ---- Nottingham: melodi + akkordsymboler -> enkel venstrehånd
ND={'Drunken Sailor':F,'Oh Susanna':F,"She'll be Coming Round the Mountain":B,'Buffalo Gals':F,"John Brown's Body":F,'Irish Washerwoman':F,'Daisy Daisy':B,'Polly Put the Kettle on':B,'Pop Goes the Wheezle':B,'Turkey in the Straw':F,'Old Joe Clark 1':F,'Cripple Creek':F,'Keel Row':F,'Blaydon Races':F,'Haste To The Wedding':F,"Soldiers' Joy":F,'Swallowtail':F,'Cock of the North':F,'Harvest Home':F,'Marching Through Georgia':F,'Blow the Wind Southerly':F,'Bonnie Dundee':F,'The Lark In The Morning':F,'Planxty Irwin':F,"O'Carolan's Concerto":F,'Blue Bell Polka':F,'Constant Billy':F,'Londonderry Hornpipe':F,'Rakes of Kildare':F,'Speed The Plough':F,'Merry Blacksmith':F,'Swedish Masquerade':F,'Winster Galop':F,
"The Boar's Head":J,'Ding Dong':J,'GKW':J,'God rest you, merry gentlemen':J,'Good Christian Men Rejoice':J,'The Holly and the Ivy':J,'Nos Galan':J,'On Christmas Night':J,'Wassail 1':J}
NM={'GKW':'Good King Wenceslas','Nos Galan':'Deck the Halls (Nos Galan)','Ding Dong':'Ding Dong Merrily on High','Pop Goes the Wheezle':'Pop Goes the Weasel','Old Joe Clark 1':'Old Joe Clark','Wassail 1':'Wassail','Swallowtail':'Swallowtail Jig','Daisy Daisy':'Daisy Bell'}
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
json.dump(out,open('lib1.json','w'));print(len(out))
for x in out:
    if x['src']=='Nottingham':print(x['title'],x['ts'],len(x['bars']),x['len'],len(x['n']),[q[2] for q in x['n'] if not q[3]][:8])
