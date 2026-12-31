// ========== øv et parti i loop, start på nytt, og hjelp når du står fast i «Husk»
const NOTESND=__NOTER__;let nsBuf=null;
// er pianoet koblet til, viser lyset tonen, og stemmen trengs ikke
async function sayNotes(ms,all){if(!NOTESND.b||(!all&&(D.cfg.sayn===false||mkOn()||linked())))return;try{ac??=new AudioContext();if(!nsBuf)nsBuf=await ac.decodeAudioData(Uint8Array.from(atob(NOTESND.b),c=>c.charCodeAt(0)).buffer);let t=ac.currentTime+.02;for(const p of[...new Set(ms.map(m=>m%12))].slice(0,3)){const[s,d]=NOTESND.o[p],n=ac.createBufferSource(),g=ac.createGain();n.buffer=nsBuf;g.gain.value=1.5;n.connect(g).connect(ac.destination);n.start(t,s,d);t+=d+.05}}catch{}}
const huskOn=()=>P.mode==='wait'&&$('plight').value==='off';
function huskHelp(st,now){st.help=1;const l=[...st.need.keys()].filter(m=>!st.hit.has(m)).sort((a,b)=>a-b);P.say=[l.length>1?'Det er '+l.map(nm).join(' og '):'Det er '+nm(l[0]),now,5000,'#00639b'];lightStep();sayNotes(l)}
// lyset kommer halvannet sekund etter en feil, eller etter seks sekunder uten riktig tangent
function huskTick(st,now){if(!st?.arr||st.help||!huskOn())return;if(st.badT?now-st.badT>1500:now-st.arr>6000)huskHelp(st,now)}
$('psay').ariaPressed=String(D.cfg.sayn!==false);$('psay').onclick=()=>{D.cfg.sayn=D.cfg.sayn===false;$('psay').ariaPressed=String(D.cfg.sayn);save();if(D.cfg.sayn)sayNotes([60],1)};
// ---- loop
const LP={a:0,b:3,up:true,n:0,ok:0,o:null},SVG2=d=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="${d}"/></svg>`;
$('prst').innerHTML=SVG2('M12 5V1L7 6l5 5V7a6 6 0 1 1-6 6H4a8 8 0 1 0 8-8z');$('plp').innerHTML=SVG2('M7 7h10v3l4-4-4-4v3H5v6h2V7zm10 10H7v-3l-4 4 4 4v-3h12v-6h-2v4z');
const lpBar=t=>{let i=0;while(i+1<P.s.bars.length&&P.s.bars[i+1]<=t+.01)i++;return i};
function lpUI(){const N=P.s?.bars.length||1;$('plp').ariaPressed=String(!!P.loop);$('lpa').textContent='Fra takt '+(LP.a+1);$('lpc').textContent='Til takt '+(LP.b+1);$('lpt').textContent=$('ptempo').value+' %';$('lpam').disabled=LP.a<=0;$('lpap').disabled=LP.a>=LP.b;$('lpcm').disabled=LP.b<=LP.a;$('lpcp').disabled=LP.b>=N-1;$('lpu').ariaPressed=String(LP.up);$('lpoff').hidden=!P.loop;$('lpi').hidden=!P.loop||!$('lpb').hidden;$('lpi').textContent=`Takt ${LP.a+1}${LP.b>LP.a?'–'+(LP.b+1):''}, runde ${LP.n}${LP.ac!=null?', '+LP.ac+' %':''}`}
function lpOpen(){const sh=$('lpb').hidden;if(sh&&P.run)go();$('lpb').hidden=!sh;lpUI()}
// finn en naturlig frase: grenser der melodien hviler, der åpningen kommer igjen, og på hver fjerde takt
function lpEdges(s){if(s.lpE)return s.lpE;const B=s.bars,Z=s.ts[0]*4/s.ts[1],N=B.length,o=N>1&&B[1]-B[0]<Z-.05?1:0,mel=s.n.filter(n=>!n[3]).length>4?s.n.filter(n=>!n[3]):s.n,on=[...new Set(mel.map(n=>+n[0].toFixed(2)))].sort((a,b)=>a-b),gp=on.slice(1).map((t,i)=>t-on[i]).sort((a,b)=>a-b),md=gp[gp.length>>1]||1,sig=B.map((b,i)=>{const e=B[i+1]??s.len;return mel.filter(n=>n[0]>=b-.01&&n[0]<e-.01).map(n=>(n[0]-b).toFixed(1)+'_'+n[2]).join()}),E=[2];
 for(let i=1;i<N;i++){const k=i-o;let v=k%4===0?1:k%2===0?.45:0;const j=on.findIndex(t=>t>=B[i]-.01),p=j>0?on[j-1]:null,q=j<0?s.len:on[j];if(p!=null&&q-p>=md*1.9)v+=Math.min(1.1,.5+.2*(q-p)/md);if(sig[i]&&(sig[i]===sig[o]||sig.indexOf(sig[i])<i&&sig[i-1]!==sig[sig.indexOf(sig[i])-1]))v+=.7;E.push(v)}E.push(2);return s.lpE=E}
function lpPick(){const s=P.s,E=lpEdges(s),N=s.bars.length,bs=BPS()||1;let c=lpBar(Math.max(P.pos,P.A)),w=0;
 // var det feil like før, er det den takten du vil øve på
 for(let i=Math.max(0,P.i-14);i<Math.min(P.steps.length,P.i+1);i++){const z=P.steps[i];if(z.t<P.pos-10)continue;const f=(z.bad||0)+[...z.need.keys()].filter(m=>P.missed.has(z.t.toFixed(3)+'_'+m)).length;if(f>=w&&f){w=f;c=lpBar(z.t)}}
 let b0=null;for(let a=Math.max(0,c-7);a<=c;a++)for(let b=c;b<Math.min(N,a+8);b++){const n=b-a+1,sec=((s.bars[b+1]??s.len)-s.bars[a])/bs,v=E[a]+E[b+1]-Math.abs(n-4)*.22-(n<2&&N>1?1.5:0)-(sec<4?(4-sec)*.4:0)-(sec>16?(sec-16)*.12:0);if(!b0||v>b0[0])b0=[v,a,b]}return b0.slice(1)}
// ett trykk: sett partiet i loop. Ett til: fortsett der du slapp
let LSN=null;
function lpTap(){if(P.loop)return lpNext();const[a,b]=lpPick();LP.a=a;LP.b=b;lpStart()}
function lpNext(){const S=LSN;LSN=null;if(!S||S.s!==P.s||S.mode!==$('pmode').value||S.hd!==$('phand').value||S.paper!==P.paper||P.part!==S.part){lpOff();go();return}silence();P.loop=false;$('ploop').ariaPressed='false';$('lpb').hidden=true;$('pa').value=LP.o[0];$('pb').value=LP.o[1];$('ptempo').value=LP.o[2];const{hd,...K}=S;Object.assign(P,K,{run:false,loop:false,end:false,rwd:null,say:null,pop:null,pa:null,t0:0,ry0:0,shake:0});const z=P.steps[P.i],t=z?z.t:P.pos;P.pos=Math.max(P.A-2,Math.min(P.pos,t-(P.paper?0:2)));P.ai=P.auto.findIndex(n=>n[0]>=P.pos+(P.paper?0:1.9)-.01);if(P.ai<0)P.ai=P.auto.length;bandSeek(Math.max(P.A,P.pos));$('pres').hidden=true;flash.clear();LP.o=null;lpUI();go();P.mile=['Videre!',performance.now()]}
function lpStart(){if(!P.loop){LP.o=[$('pa').value,$('pb').value,$('ptempo').value];LSN=P.end||!P.i?null:{...P,hd:$('phand').value}}P.loop=true;$('ploop').ariaPressed='true';LP.n=1;LP.ok=0;LP.ac=null;$('pa').value=LP.a;$('pb').value=LP.b;$('lpb').hidden=true;P.end=false;reset();lpUI();go()}
// av: i en sang fortsetter du fra partiet og ut. På et brett går du tilbake til hele delen
function lpOff(){if(!P.loop)return;P.loop=false;$('ploop').ariaPressed='false';$('lpb').hidden=true;if(LP.o){$('pa').value=P.part?LP.o[0]:LP.a;$('pb').value=LP.o[1];$('ptempo').value=LP.o[2];LP.o[0]=P.part?LP.o[0]:LP.o[0]}P.end=false;reset();lpUI()}
function lpRound(acc){LP.n++;LP.ac=acc;let m='Runde '+LP.n;if(acc!=null&&LP.up&&P.mode==='flow'){LP.ok=acc>=95?LP.ok+1:0;const v=+$('ptempo').value;if(LP.ok>=2&&v<100){LP.ok=0;$('ptempo').value=v+5;m='Bra! Opp til '+(v+5)+' %'}}reset();go();P.mile=[m,performance.now()];lpUI()}
function lpClear(){P.loop=false;LP.o=null;LSN=null;LP.ac=null;$('lpb').hidden=true;lpUI()}
$('plp').onclick=lpTap;$('lpi').onclick=lpOpen;$('lpgo').onclick=lpStart;$('lpoff').onclick=lpOff;$('lpu').onclick=()=>{LP.up=!LP.up;lpUI()};
const lpStep=(k,d)=>()=>{LP[k]+=d;lpUI()};$('lpam').onclick=lpStep('a',-1);$('lpap').onclick=lpStep('a',1);$('lpcm').onclick=lpStep('b',-1);$('lpcp').onclick=lpStep('b',1);
for(const[i,d]of[['lptm',-5],['lptp',5]])$(i).onclick=()=>{$('ptempo').value=Math.max(30,Math.min(150,+$('ptempo').value+d));lpUI()};
$('prst').onclick=()=>{const r=P.run;$('lpb').hidden=true;if(!P.loop&&!P.part&&LP.o){$('pa').value=LP.o[0];$('pb').value=LP.o[1];LP.o=null}if(!P.end&&!P.loop)commitRep();P.end=false;reset();if(P.loop){LP.n=1;LP.ac=null}lpUI();if(r)go();else drawPlay(performance.now())};
// ---- leksjonene fra Pianoskolen ligger som stopp på Hovedreisen, fordelt utover verdenene
let LMAP=null,lesJ=false;
function lesMap(){if(LMAP)return LMAP;LMAP=new Map();const C=CHAP.map((c,k)=>k).filter(k=>CHAP[k][5]===0);C.forEach((c,z)=>{const B=boards.map((b,i)=>i).filter(i=>boards[i].c===c),L=THL.slice(Math.round(z*THL.length/C.length),Math.round((z+1)*THL.length/C.length));L.forEach((l,j)=>{const i=B[Math.floor(j*B.length/L.length)];(LMAP.get(i)||LMAP.set(i,[]).get(i)).push(l)})});return LMAP}
const lesAt=i=>lesMap().get(i)||[],lesSkip=id=>!!D.g.lx?.[id];
// første leksjon som venter rett foran brettet du skal til
const lesNext=nx=>nx&&trk()===0?lesAt(nx[0]).find(l=>!thDone(l.id)&&!lesSkip(l.id)):null;
function lesOpen(id){lesJ=true;openTh(id);lesJ=true;showLe()}
function lesPass(id){(D.g.lx??={})[id]=1;save();show()}
