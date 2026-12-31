# Mutopia (LilyPond) -> sanger. Kjører LilyPond til MIDI og leser hender, takter og tempo
import glob,os,re,subprocess,shutil,json,sys
import mido
from concurrent.futures import ThreadPoolExecutor as X
R='ny/MutopiaProject/ftp/';B='Bach';K='Klassisk'
Bu,Cl,Ku,Di,Sc,Ch,Sa,Be,Mo,Sb,Ra,Ts,Gr,Li,De,Br,Ha,Hy,Jo='Burgmüller','Clementi','Kuhlau','Diabelli','Schumann','Chopin','Satie','Beethoven','Mozart','Schubert','Rachmaninoff','Tsjajkovskij','Grieg','Liszt','Debussy','Brahms','Händel','Haydn','Joplin'
W=[]
def a(by,p,*L,g=K):
    for f,t,b in L:W.append((by,p,f,t,b,g))
a(Bu,'BurgmullerJFF/',*[('25EF-%02d'%i,t+', op. 100 nr. %d'%i,b) for i,t,b in[(1,'Oppriktighet',152),(2,'Arabesk',152),(3,'Pastorale',99),(4,'Den lille festen',152),(5,'Uskyld',100),(6,'Fremgang',132),(7,'Den klare bekken',126),(8,'Ynde',100),(9,'Jakten',162),(10,'Den skjøre blomsten',132),(11,'Linerla',138),(12,'Farvel',184),(13,'Trøst',152),(14,'Steirisk dans',176),(15,'Ballade',156),(16,'Myk klage',126),(17,'Skravlebøtta',90),(18,'Uro',138)]])
a(Cl,'ClementiM/',('sonatina-1','Sonatine i C-dur, op. 36 nr. 1, 3. sats',110))
a(Ku,'KuhlauF/',('sonatine-1-allegro','Sonatine, op. 20 nr. 1, 1. sats',138),('sonatine-1-andante','Sonatine, op. 20 nr. 1, 2. sats',60),('sonatine-1-rondo','Sonatine, op. 20 nr. 1, 3. sats',138))
a(Sc,'SchumannR/',*[('schumann-op68-%02d'%i,t+', op. 68 nr. %d'%i,b) for i,t,b in[(1,'Melodi',84),(2,'Soldatmarsj',120),(3,'Trallevise',76),(4,'En koral',76),(5,'Lite stykke',100),(6,'Stakkars foreldreløst barn',66),(7,'Jegersang',156),(8,'Den ville rytteren',160),(9,'Folkevise (Schumann)',72),(10,'Den glade bonden',116),(11,'Siciliansk',150),(12,'Knekt Ruprekt',126),(13,'Mai, kjære mai',76),(14,'Liten etyde',150),(16,'Første tap',88),(18,'Skurfolkets sang',120),(25,'Minner fra teateret',100),(26,'Uten navn',72),(36,'Sjømannssang',76)]])
a(Ch,'ChopinFF/',*[('Chop-28-%d'%i,f'Preludium i {t}, op. 28 nr. {i}',b) for i,t,b in[(1,'C-dur',56),(2,'a-moll',54),(3,'G-dur',138),(5,'D-dur',100),(9,'E-dur',46),(10,'ciss-moll',150),(11,'H-dur',150),(13,'Fiss-dur',90),(14,'ess-moll',160),(17,'Ass-dur',108),(21,'B-dur',88),(22,'g-moll',165),(23,'F-dur',84),(24,'d-moll',116),(12,'giss-moll',230),(16,'b-moll',150)]],('chp-10-01-a4','Etyde i C-dur, op. 10 nr. 1',160),('op-10-12-wfi','Revolusjonsetyden, op. 10 nr. 12',150),('chp-10-05-a4','Svarte tangenter, op. 10 nr. 5',112),('chopin-op-25-01','Harpe-etyden, op. 25 nr. 1',100),('a4-chopin-25-02-wfp','Etyde i f-moll, op. 25 nr. 2',110),('chopin-waltz-op18','Grande valse brillante, op. 18',210),('chopin-nocturne-8','Nocturne i Dess-dur, op. 27 nr. 2',72),('chopin_nocturne_op9_n3','Nocturne i H-dur, op. 9 nr. 3',99),('chopin-op23-ballade-1','Ballade nr. 1 i g-moll, op. 23',150))
a(Sa,'SatieE/',('no_2','Gnossienne nr. 2',70),('no_3','Gnossienne nr. 3',96),('gymnopedie_2','Gymnopédie nr. 2',72),('gymnopedie_3','Gymnopédie nr. 3',72))
a(Be,'BeethovenLv/',('menuett_WoO82','Menuett i Ess-dur, WoO 82',112),('LVB_Sonate_49no1_2','Rondo, op. 49 nr. 1',126),('LVB_Sonate_02no1_1','Sonate i f-moll, op. 2 nr. 1',200),('LVB_Sonate_02no1_3','Menuett, op. 2 nr. 1',160),('LVB_Sonate_79_1','Presto alla tedesca, op. 79',200),('LVB_Sonate_79_2','Andante, op. 79',66),('LVB_Sonate_79_3','Vivace, op. 79',126),('LVB_Sonate_57_3','Appassionata, 3. sats',132),('beethoven_rondo_op129','Raseri over en tapt slant, op. 129',150),('lvb_sonate_10no2_1','Sonate i F-dur, op. 10 nr. 2',104),('LVB_Sonate_90_2','Rondo, op. 90',88))
a(Mo,'MozartWA/',('menuet_k2','Menuett i F-dur, K. 2',112),('Fantasia','Fantasi i d-moll, K. 397',60),('k574','Gigue i G-dur, K. 574',150),('KV331_2_1_menuetto','Menuett, sonate K. 331',126))
a(Sb,'SchubertF/',('MomentsNo3','Moment musical nr. 3',92),('Ungarische','Ungarsk melodi',88),('SchubertF-D899-2-Impro','Impromptu i Ess-dur, op. 90 nr. 2',210),('SchubertF-D899-3-Impro','Impromptu i Gess-dur, op. 90 nr. 3',140),('SchubertF-D899-4-Impro','Impromptu i Ass-dur, op. 90 nr. 4',160),('SchubertF-D935-3-Impro','Impromptu i B-dur, op. 142 nr. 3',84))
a(Ra,'RachmaninoffS/',('rach-prelude-op3-no2','Preludium i ciss-moll, op. 3 nr. 2',60),('rach-prelude23-04','Preludium i D-dur, op. 23 nr. 4',56),('rach-prelude23-05','Preludium i g-moll, op. 23 nr. 5',104),('rach-prelude23-02','Preludium i B-dur, op. 23 nr. 2',80),('rach-prelude23-06','Preludium i Ess-dur, op. 23 nr. 6',66))
a(Ts,'TchaikovskyPI/',('01MorningPrayer','Morgenbønn, op. 39 nr. 1',76),('05MarchOfTheWoodenSold','Tinnsoldatenes marsj, op. 39 nr. 5',120),('11RussianSong','Russisk sang, op. 39 nr. 11',120),('16OldFrenchSong','Gammel fransk sang, op. 39 nr. 16',76))
a(Gr,'GriegE/',('02-lamortdase','Åses død',50),('7-MountaineersSong','Lualåt, op. 73 nr. 7',66))
a(Li,'LisztF/',('liszt-consolation-no1','Consolation nr. 1',72),('liszt-consolation-no3','Consolation nr. 3',66),('liszt-consolation-no4','Consolation nr. 4',54))
a(De,'DebussyC/',('debussy_Arabesque_2','Arabesque nr. 2',112))
a(Br,'BrahmsJ/',('waltz-op39-15','Vals i Ass-dur, op. 39 nr. 15',126),('waltz-op39-10','Vals i G-dur, op. 39 nr. 10',160),('intermezzo','Intermezzo i A-dur, op. 118 nr. 2',72))
a('Bizet','BizetG/',('prelude','Carmen, forspill',126))
a('Rameau','RameauJP/',('plaintes','De ømme klagene',84),('sauvages','De ville',138),('tambourin','Tambourin',126))
a('Strauss','StraussJJ/',('blue_danube','An der schönen blauen Donau',170))
a('Field','FieldJ/',('Field_Nocturne_5','Nocturne nr. 5',120))
a(Ha,'HandelGF/',('sonatina-in-b-flat-maj','Sonatine i B-dur',108),('03-gavotte','Gavotte (Händel)',120),('06-impertinence','Impertinence',112),('16-airmitvar','Air med variasjoner',84))
a(Hy,'HaydnFJ/',('hob-xvi-27-i-allegro-c','Sonate i G-dur, Hob. XVI:27, 1. sats',112),('hob-xvi-27-iii-presto','Sonate i G-dur, Hob. XVI:27, 3. sats',150))
a(B,'BachJS/',*[('bach-invention-%02d'%i,f'Invensjon nr. {i} i {t}',b) for i,t,b in[(1,'C-dur',72),(2,'c-moll',72),(3,'D-dur',84),(4,'d-moll',138),(5,'Ess-dur',72),(6,'E-dur',84),(7,'e-moll',66),(8,'F-dur',112),(9,'f-moll',72),(10,'G-dur',144),(11,'g-moll',66),(12,'A-dur',99),(13,'a-moll',76),(14,'B-dur',66),(15,'h-moll',72)]],('anna-magdalena-03','Menuett i F-dur, BWV Anh. 113',120),('anna-magdalena-05','Menuett i g-moll, BWV Anh. 115',120),('anna-magdalena-07','Menuett i G-dur, BWV Anh. 116',126),('BWV-119','Polonese i g-moll, BWV Anh. 119',88),('BWV-120','Menuett i a-moll, BWV Anh. 120',116),('BWV-121','Menuett i c-moll, BWV Anh. 121',116),('anna-magdalena-22','Musette i D-dur, BWV Anh. 126',100),('BWV-127','Marsj i Ess-dur, BWV Anh. 127',120),('BWV-128','Polonese i d-moll, BWV Anh. 128',88),('BWV-118','Menuett i B-dur, BWV Anh. 118',120),('BWV-117b','Polonese i F-dur, BWV Anh. 117',88),('BWV-512','Gib dich zufrieden, BWV 512',72),('BWV-691','Koralforspill, BWV 691',54))
a('Traditional' and 'Tradisjonell','Traditional/',*[],g='Folkemusikk')
OUT='/tmp/mut';os.makedirs(OUT,exist_ok=True)
import lilypond
BIN=[os.path.join(d,'lilypond') for d,_,f in os.walk('/usr/local/lib/python3.13/site-packages') if 'lilypond' in f and d.endswith('bin')][0]
def run(w):
    by,p,f,t,bpm,g=w;fs=[x for x in glob.glob(R+p+'**/*.ly',recursive=True) if os.path.basename(x)[:-3].startswith(f)]
    if not fs:return t,'fil mangler '+f
    s=sorted(fs,key=len)[0];d=OUT+'/'+re.sub(r'\W','_',p+f);shutil.rmtree(d,ignore_errors=True);shutil.copytree(os.path.dirname(s),d);n=os.path.basename(s)
    try:
        if 1:
            for z in glob.glob(d+'/*.mid*'):os.remove(z)
            subprocess.run([BIN[:-8]+'convert-ly','-e',n],cwd=d,capture_output=True,timeout=60)
            q=subprocess.run([BIN,'-dno-print-pages','-dinclude-settings=/home/claude/piano/src/takt.ily','-dno-point-and-click','--loglevel=ERROR',n],cwd=d,capture_output=True,timeout=240,text=True)
        open(d+'/takt.txt','w').write(q.stdout) if 'q' in dir() else 0
        m=sorted(glob.glob(d+'/*.mid*'),key=os.path.getsize)
        if not m:return t,'ingen midi: '+q.stderr[-160:].replace('\n',' ')
        x=conv(m,open(s,errors='replace').read(),open(d+'/takt.txt').read())
        if isinstance(x,str):return t,x
        x.update(title=t,by=by,g=g,bpm=bpm,src='Mutopia');return t,x
    except Exception as e:return t,repr(e)[:150]
def conv(ms,ly,tk):
    # flere midi-filer: satser etter hverandre bare når de er nummerert; ellers den største
    M=mido.MidiFile(ms[-1]);T=M.ticks_per_beat;ts=[];tr=[];nm=[]
    for q in M.tracks:
        at=0;op={};n=[]
        for e in q:
            at+=e.time
            if e.type=='time_signature':ts.append((at/T,e.numerator,e.denominator))
            if e.type=='note_on' and e.velocity:op.setdefault(e.note,[]).append(at)
            elif e.type in('note_off','note_on') and op.get(e.note):
                a0=op[e.note].pop(0);n.append([round(a0/T,4),round(max((at-a0)/T,.05),4),e.note])
        if n:tr.append(n);nm.append(q.name.lower())
    if not tr:return'tomt'
    av=[sum(x[2] for x in n)/len(n) for n in tr];o=sorted(range(len(tr)),key=lambda i:-av[i])
    if len(tr)==1:cut=None;N=[y+[0 if y[2]>=60 else 1] for y in tr[0]]
    else:
        # to notelinjer er vanligst. Flere spor deles der gjennomsnittet hopper mest
        k=1
        if len(tr)>2:g=[av[o[i]]-av[o[i+1]] for i in range(len(o)-1)];k=g.index(max(g))+1
        V=[bool(re.search(r'down|left|lower|bass|lh|links|gauche|staffb|two',x)) for x in nm]
        if any(V) and not all(V):N=[y+[int(v)] for v,n in zip(V,tr) for y in n]
        else:N=[y+[0 if r<k else 1] for r,i in enumerate(o) for y in tr[i]]
    h=[[n[2] for n in N if n[3]==k] for k in(0,1)]
    if h[0] and h[1] and sum(h[0])/len(h[0])<sum(h[1])/len(h[1]):N=[n[:3]+[1-n[3]] for n in N]
    N.sort();ts=sorted(set(ts)) or [(0,4,4)];end=max(a+d for a,d,_,_ in N)
    from fractions import Fraction as Q
    # lilypond kan lage flere partiturer: bruk det siste settet som dekker hele lengden
    G=[[]];MK={}
    for l in re.findall(r'TAKT (-?[\d/]+) (-?[\d/]+) (\S+) \((\d+) \. (\d+)\) M(\d*)',tk):
        m0=float(Q(l[0]))*4;p0=float(Q(l[1]))*4
        if G[-1] and m0<G[-1][-1][0]-.001:G.append([])
        G[-1].append((m0,p0,int(l[3]),int(l[4])));MK[(len(G),m0)]=l[5]
    g=min(G,key=lambda g:abs((g[-1][0] if g else 0)-end));Z=lambda x:round(x,4)
    b=sorted({Z(m0) for m0,p0,_,_ in g if abs(p0)<.001 and m0<end-.02}|{Z(m0-p0) for m0,p0,_,_ in g if p0>0 and m0-p0>-.001 and m0<end-.02})
    if not b or b[0]>.01:b=[0.0]+b
    c=[b[0]]
    for x in b[1:]:
        if x-c[-1]>.05:c.append(x)
    b=c;pk=b[1] if len(b)>1 else 0
    if g:ts=[(m0,x,y) for i,(m0,p0,x,y) in enumerate(g) if not i or g[i-1][2:]!=(x,y)]
    # hopp over første slutt, så stykket går rett til den siste
    gi=G.index(g)+1;C=[];st=None
    for m0,*_ in g:
        v=MK[(gi,m0)]
        if v=='901' and st is None:st=m0
        elif v=='900' and st is not None:C.append((st,m0));st=None
    def fl(t):return Z(t-sum(min(t,y)-x for x,y in C if t>x))
    if C:
        inne=lambda t:any(x-.01<=t<y-.01 for x,y in C)
        N=sorted([[fl(n[0]),Z(min(n[1],min([x-n[0] for x,y in C if x>n[0]+.01]+[99]))),n[2],n[3]] for n in N if not inne(n[0])])
        b=sorted({fl(x) for x in b if not inne(x)});end=max(n[0]+n[1] for n in N)
        q=[b[0]]
        for x in b[1:]:
            if x-q[-1]>.05:q.append(x)
        b=q
    return dict(ts=[ts[0][1],ts[0][2]],bars=b,len=round(max(end,b[-1]+.1),4),n=N,sp=len(tr),nts=len(ts),nm=len(ms),kutt=[[Z(x),Z(y)] for x,y in C],pk=round(pk,3),ue=round(max(max(z[0]+z[1] for z in n) for n in tr)-min(max(z[0]+z[1] for z in n) for n in tr),2),mx=round(max(y-x for x,y in zip(b,b[1:]+[end])),2))
if __name__=='__main__':
    with X(8) as p:r=list(p.map(run,W))
    ok=[]
    for t,x in r:
        if isinstance(x,str):print('FEIL',t,x);continue
        ok.append(x);h=[sum(1 for n in x['n'] if n[3]==k) for k in(0,1)]
        print(t,'|',x['ts'],len(x['bars']),'t',round(x['len']*60/x['bpm']),'s',h,'spor',x['sp'],'ts',x['nts'],'mid',x['nm'],'kutt',x['kutt'],'ulike ender',x['ue'],'1.takt',x['pk'],'maks',x['mx'],'tidl',round(min(n[2] for n in x['n'])),max(n[2] for n in x['n']))
    json.dump(ok,open('mut.json','w'));print(len(ok),'av',len(W))
