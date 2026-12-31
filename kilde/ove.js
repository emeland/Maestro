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
function lpOpen(){const sh=$('lpb').hidden;if(sh){if(P.run)go();if(!P.loop){const c=lpBar(Math.max(P.pos,P.A)),N=P.s.bars.length;LP.a=Math.max(0,Math.min(c-1,N-4));LP.b=Math.min(N-1,LP.a+3)}}$('lpb').hidden=!sh;lpUI()}
function lpStart(){if(!P.loop)LP.o=[$('pa').value,$('pb').value,$('ptempo').value];P.loop=true;$('ploop').ariaPressed='true';LP.n=1;LP.ok=0;LP.ac=null;$('pa').value=LP.a;$('pb').value=LP.b;$('lpb').hidden=true;P.end=false;reset();lpUI();go()}
// av: i en sang fortsetter du fra partiet og ut. På et brett går du tilbake til hele delen
function lpOff(){if(!P.loop)return;P.loop=false;$('ploop').ariaPressed='false';$('lpb').hidden=true;if(LP.o){$('pa').value=P.part?LP.o[0]:LP.a;$('pb').value=LP.o[1];$('ptempo').value=LP.o[2];LP.o[0]=P.part?LP.o[0]:LP.o[0]}P.end=false;reset();lpUI()}
function lpRound(acc){LP.n++;LP.ac=acc;let m='Runde '+LP.n;if(acc!=null&&LP.up&&P.mode==='flow'){LP.ok=acc>=95?LP.ok+1:0;const v=+$('ptempo').value;if(LP.ok>=2&&v<100){LP.ok=0;$('ptempo').value=v+5;m='Bra! Opp til '+(v+5)+' %'}}reset();go();P.mile=[m,performance.now()];lpUI()}
function lpClear(){P.loop=false;LP.o=null;LP.ac=null;$('lpb').hidden=true;lpUI()}
$('plp').onclick=lpOpen;$('lpi').onclick=lpOpen;$('lpgo').onclick=lpStart;$('lpoff').onclick=lpOff;$('lpu').onclick=()=>{LP.up=!LP.up;lpUI()};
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
