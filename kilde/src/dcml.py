import csv,json
from fractions import Fraction as F
B,Mo,Be,Sc,Gr,Ts,De='Bach','Mozart','Beethoven','Schumann','Grieg','Tsjajkovskij','Debussy'
S='bach_en_fr_suites/notes/';G='grieg_lyric_pieces/notes/';T='tchaikovsky_seasons/notes/';K='schumann_kinderszenen/notes/';Z='mozart_piano_sonatas/notes/';V='beethoven_piano_sonatas/notes/';D='debussy_suite_bergamasque/notes/'
W=[(S+'BWV814_05_Menuett','Menuett i h-moll, fransk suite nr. 3',B,120),(S+'BWV815_06_Menuett','Menuett i Ess-dur, fransk suite nr. 4',B,120),(S+'BWV812_04_Menuett_I','Menuett i d-moll, fransk suite nr. 1',B,120),(S+'BWV813_05_Menuett','Menuett i c-moll, fransk suite nr. 2',B,120),(S+'BWV816_04_Gavotte','Gavotte i G-dur, fransk suite nr. 5',B,132),(S+'BWV808_05_Gavotte_I','Gavotte i g-moll, engelsk suite nr. 3',B,132),(S+'BWV807_05_Bourree_I','Bourrée i a-moll, engelsk suite nr. 2',B,150),(S+'BWV816_07_Gigue','Gigue i G-dur, fransk suite nr. 5',B,110),
(Z+'K545-2','Andante, sonate K. 545',Mo,60),(Z+'K331-1','Tema og variasjoner, K. 331',Mo,60),(Z+'K330-2','Andante, sonate K. 330',Mo,56),(Z+'K332-2','Adagio, sonate K. 332',Mo,44),(Z+'K545-3','Rondo, sonate K. 545',Mo,104),(Z+'K283-1','Sonate i G-dur, K. 283',Mo,130),(Z+'K310-1','Sonate i a-moll, K. 310',Mo,132),
(V+'20-2','Menuett, op. 49 nr. 2',Be,112),(V+'20-1','Sonatine i G-dur, op. 49 nr. 2',Be,170),(V+'19-1','Andante, op. 49 nr. 1',Be,60),(V+'14-2','Måneskinnssonaten, 2. sats',Be,160),(V+'14-3','Måneskinnssonaten, 3. sats',Be,150),(V+'08-3','Pathétique, 3. sats',Be,170),
(K+'n01','Fra fremmede land og folk',Sc,66),(K+'n02','En merkelig historie',Sc,100),(K+'n04','Det bedende barnet',Sc,56),(K+'n05','Lykkelig nok',Sc,60),(K+'n07','Träumerei',Sc,66),(K+'n08','Ved peisen (Schumann)',Sc,100),(K+'n12','Barnet sovner',Sc,60),(K+'n13','Dikteren taler',Sc,60),(K+'n06','En viktig hendelse',Sc,120),(K+'n03','Fang meg',Sc,120),(K+'n09','Kjepphestridderen',Sc,150),
(G+'op12n01','Arietta, op. 12 nr. 1',Gr,46),(G+'op12n02','Vals, op. 12 nr. 2',Gr,150),(G+'op12n03','Vektersang, op. 12 nr. 3',Gr,80),(G+'op12n04','Alfedans, op. 12 nr. 4',Gr,170),(G+'op12n05','Folkevise, op. 12 nr. 5',Gr,120),(G+'op12n06','Norsk, op. 12 nr. 6',Gr,160),(G+'op12n07','Albumblad, op. 12 nr. 7',Gr,120),(G+'op12n08','Fedrelandssang, op. 12 nr. 8',Gr,96),(G+'op43n01','Sommerfugl, op. 43 nr. 1',Gr,80),(G+'op43n02','Ensom vandrer, op. 43 nr. 2',Gr,63),(G+'op43n04','Liten fugl, op. 43 nr. 4',Gr,100),(G+'op43n06','Til våren, op. 43 nr. 6',Gr,130),(G+'op54n01','Gjetergutt, op. 54 nr. 1',Gr,60),(G+'op54n03','Trolltog, op. 54 nr. 3',Gr,170),(G+'op54n04','Notturno, op. 54 nr. 4',Gr,80),(G+'op57n06','Hjemve, op. 57 nr. 6',Gr,60),(G+'op65n06','Bryllupsdag på Troldhaugen, op. 65 nr. 6',Gr,130),(G+'op68n05','Bådnlåt, op. 68 nr. 5',Gr,60),(G+'op71n03','Småtroll, op. 71 nr. 3',Gr,150),(G+'op71n07','Efterklang, op. 71 nr. 7',Gr,130),
(T+'op37a01','Januar: Ved peisen',Ts,60),(T+'op37a03','Mars: Lerkens sang',Ts,60),(T+'op37a04','April: Snøklokke',Ts,130),(T+'op37a05','Mai: Lyse netter',Ts,80),(T+'op37a06','Juni: Barcarolle',Ts,80),(T+'op37a10','Oktober: Høstsang',Ts,52),(T+'op37a11','November: Trojka',Ts,104),(T+'op37a12','Desember: Jul',Ts,150),
(D+'l075-02_suite_menuet','Menuett, Suite bergamasque',De,84),(D+'l075-04_suite_passepied','Passepied, Suite bergamasque',De,130),(D+'l075-01_suite_prelude','Preludium, Suite bergamasque',De,80)]
out=[]
for p,t,by,bpm in W:
    R=list(csv.DictReader(open('dc/'+p+'.notes.tsv'),delimiter='\t'));Ms=list(csv.DictReader(open('dc/'+p.replace('/notes/','/measures/')+'.measures.tsv'),delimiter='\t'))
    n=[];op={}
    for x in R:
        if x.get('gracenote') or not x['quarterbeats']:continue
        d=float(F(x['duration_qb'])) if '/' in x['duration_qb'] else float(x['duration_qb'])
        if d<=0:continue
        a=float(F(x['quarterbeats']));h=0 if x['staff']=='1' else 1;m=int(x['midi']);k=(h,m);tie=x['tied']
        if tie in('0','-1','0.0','-1.0') and k in op and abs(op[k][0]+op[k][1]-a)<.02:
            op[k][1]+=d
            if tie.startswith('-1'):op.pop(k)
            continue
        y=[a,d,m,h];n.append(y)
        if tie in('1','1.0'):op[k]=y
    ts=[int(v) for v in R[0]['timesig'].split('/')];b=sorted({float(F(x['quarterbeats'])) for x in Ms if x['quarterbeats']})
    ln=max(a+d for a,d,_,_ in n);b=[x for x in b if x<ln-.01]
    # slå sammen delte takter rundt repetisjonstegn
    L=ts[0]*4/ts[1];q=[b[0]]
    for i in range(1,len(b)):
        if b[i]-q[-1]<L*.99 and i+1<len(b) and abs(b[i+1]-q[-1]-L)<.02 and len(q)>1:continue
        q.append(b[i])
    n=[[round(v,4) for v in y] for y in sorted(n)];mr=max(max(1e-9,y-x) for x,y in zip(q,q[1:]))
    out.append(dict(title=t,by=by,g='Klassisk',bpm=bpm,ts=ts,bars=[round(v,4) for v in q],len=round(ln,4),n=n,src='DCML'));print(t,ts,len(q),round(ln),len(n),'maks takt',round(mr,2),'av',L)
json.dump(out,open('dcml.json','w'))
