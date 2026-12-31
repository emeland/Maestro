// Felles notekode: "C4:1 E4+G4:0.5 r:1", varighet i fjerdedeler, ~ = bindebue, / = ny stemme
const NAMES=['C','C♯','D','E♭','E','F','F♯','G','A♭','A','B','H'];
const nm=m=>NAMES[m%12];
function pitch(s){const x=/^([A-Ga-g])(##|bb|#|b|♯|♭)?(-?\d)$/.exec(s);if(!x)throw Error('Ukjent note «'+s+'»');
  const a={'#':1,'♯':1,'##':2,b:-1,'♭':-1,bb:-2}[x[2]]||0;return 12*(+x[3]+1)+{C:0,D:2,E:4,F:5,G:7,A:9,B:11}[x[1].toUpperCase()]+a}
function parseHand(txt){const out=[];let len=0;for(const v of String(txt||'').split('/')){let t=0;
  for(const tok of v.trim().split(/\s+/).filter(Boolean)){const i=tok.lastIndexOf(':'),d=i<0?NaN:+tok.slice(i+1).replace(',','.').replace('~','');
    if(!(d>0&&d<=64))throw Error('Mangler lengde i «'+tok+'»');const all=tok.endsWith('~'),p=tok.slice(0,i);
    if(!/^r$/i.test(p))for(const q of p.split('+')){const tie=all||q.endsWith('~');out.push({t,d,m:pitch(q.replace('~','')),tie})}
    t+=d}len=Math.max(len,t)}return{notes:out,len}}
function buildSong(s){const L=s.ts[0]*4/s.ts[1],n=[],bars=[],open={};let at=0;
  const order=s.order?.length?s.order:s.measures.map((_,i)=>i+1);
  order.forEach((k,i)=>{const M=s.measures[k-1];if(!M)return;bars.push(at);let len=0;
    [M.r,M.l].forEach((x,h)=>{const p=parseHand(x);len=Math.max(len,p.len);
      for(const o of p.notes){const key=h+'_'+o.m,q=open[key],t=at+o.t;delete open[key];
        let r;if(q&&Math.abs(q[0]+q[1]-t)<.02){q[1]+=o.d;r=q}else n.push(r=[t,o.d,o.m,h]);
        if(o.tie)open[key]=r}});
    at+=i===0&&len>0&&len<L?len:Math.max(L,len)});
  n.sort((a,b)=>a[0]-b[0]||a[2]-b[2]);return{title:s.title||'Uten navn',bpm:+s.bpm||90,ts:s.ts,bars,len:at,n}}
