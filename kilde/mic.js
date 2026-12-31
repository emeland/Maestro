const FTH=.09;
// ========== mikrofon: hører hvilke toner som spilles på et vanlig piano, uten kabel eller Bluetooth
// Spekteret deles i tredeler av en halvtone. Hver tone har et mønster av overtoner, tilpasset pianoet i kalibreringen,
// og hvert øyeblikk forklares som en blanding av mønstrene (ikke-negativ faktorisering).
const MKL=36,MKH=96,MKN=MKH-MKL+1,MKB=270,MKG=.7,MKX=10,MKC=[36,48,55,60,67,72,84],MKLAT=.1;
const mkF=m=>440*2**((m-69)/12);
function mkBins(sr,N){const df=sr/N,o=[];for(let b=0;b<MKB;b++){const c=35.667+b/3,lo=mkF(c-1/6)/df,hi=mkF(c+1/6)/df;o.push([Math.ceil(lo),Math.floor(hi),mkF(c)/df])}return{df,o}}
function mkSpec(db,B,x){for(let b=0;b<MKB;b++){const[l,h,c]=B.o[b];let v=-200;if(h>=l)for(let i=l;i<=h;i++)v=Math.max(v,db[i]);else{const i=Math.floor(c),f=c-i;v=db[i]*(1-f)+db[i+1]*f}x[b]=v<-140||!Number.isFinite(v)?0:10**(v*MKG/20)}return x}
const mkInh=m=>.00025*2**((m-60)/13);
// mønster for hver tone. prof: overtonenes styrke for de kalibrerte tonene, tolkes imellom
function mkTemp(cal,df){const W=[],P2=cal?.prof?Object.entries(cal.prof).map(([m,a])=>[+m,a]).sort((a,b)=>a[0]-b[0]):null;for(let m=MKL;m<=MKH;m++){const w=new Float32Array(MKB);let A;if(P2?.length){const i=P2.findIndex(q=>q[0]>=m),b=i<0?P2.at(-1):P2[i],a=i<=0?b:P2[i-1],f=b[0]===a[0]?0:(m-a[0])/(b[0]-a[0]);A=a[1].map((v,h)=>v**(1-f)*b[1][h]**f)}else A=Array.from({length:MKX},(_,h)=>.72**h);
  const f0=mkF(m+(cal?.tune||0)/100),I=mkInh(m);A.forEach((v,k)=>{const h=k+1,f=h*f0*Math.sqrt(1+I*h*h);for(let b=0;b<MKB;b++){const c=mkF(35.667+b/3),lo=c*2**(-1/72),hi=c*2**(1/72),q=(f<lo?lo-f:f>hi?f-hi:0)/df/2.4;if(q<1)w[b]=Math.max(w[b],(v*Math.cos(q*Math.PI/2)**2)**MKG)}});
  let s=0;for(const v of w)s+=v;for(let b=0;b<MKB;b++)w[b]/=s;W.push(w)}return W}
// lam: hvor mye det skal koste å bruke en tone som ikke ventes
function mkSolve(x,W,a,it=14,lam){const y=new Float32Array(MKB);let sx=0;for(const v of x)sx+=v;for(let m=0;m<MKN;m++)a[m]=a[m]*.5+sx/MKN*.5+1e-9;for(let k=0;k<it;k++){y.fill(1e-7);for(let m=0;m<MKN;m++){const w=W[m],v=a[m];if(v>1e-7)for(let b=0;b<MKB;b++)y[b]+=w[b]*v}for(let b=0;b<MKB;b++)y[b]=x[b]/y[b];for(let m=0;m<MKN;m++){if(a[m]<=1e-7)continue;const w=W[m];let g=0;for(let b=0;b<MKB;b++)g+=w[b]*y[b];a[m]*=lam?g/(1+lam[m]):g}}return a}
class Mik{constructor(an,sr,cal,a2){this.an=an;this.a2=a2;if(a2){this.d2=new Float32Array(a2.frequencyBinCount);this.Y=[]}this.at=-9;this.lam=new Float32Array(MKN);this.db=new Float32Array(an.frequencyBinCount);this.B=mkBins(sr,an.fftSize);this.x=new Float32Array(MKB);this.a=new Float32Array(MKN);this.set(cal);this.H=[];this.on=new Map();this.last=new Float64Array(MKN).fill(-9);this.cand=new Map();this.sens=1;this.lv=0}
 set(cal){this.cal=cal;this.W=mkTemp(cal,this.B.df);this.ref=new Float32Array(MKN);const R=cal?.ref?Object.entries(cal.ref).map(([m,v])=>[+m,v]).sort((a,b)=>a[0]-b[0]):null;for(let i=0;i<MKN;i++){const m=i+MKL;if(!R){this.ref[i]=.05;continue}const k=R.findIndex(q=>q[0]>=m),b=k<0?R.at(-1):R[k],a=k<=0?b:R[k-1],f=b[0]===a[0]?0:(m-a[0])/(b[0]-a[0]);this.ref[i]=a[1]**(1-f)*b[1]**f}}
 read(){this.an.getFloatFrequencyData(this.db);mkSpec(this.db,this.B,this.x);const n=this.cal?.noise;if(n)for(let b=0;b<MKB;b++)this.x[b]=Math.max(0,this.x[b]-1.6*n[b]);let s=0;for(const v of this.x)s+=v;this.lv=s;return this.x}
 // anslag: energien stiger i mange frekvenser på en gang, målt med et kort vindu
 flux(t){if(!this.a2)return;this.a2.getFloatFrequencyData(this.d2);const y=new Float32Array(48),d=this.d2;for(let k=0;k<48;k++){const a=Math.floor(4*1.09**k),b=Math.max(a+1,Math.floor(4*1.09**(k+1)));let s=0;for(let i=a;i<b&&i<d.length;i++)s+=10**(d[i]/20);y[k]=Math.sqrt(s/(b-a))}const Y=this.Y;let F=0,S=0;if(Y.length>=5)for(let k=0;k<48;k++){let p=0;for(let j=Y.length-5;j<Y.length-1;j++)p=Math.max(p,Y[j][k]);F+=Math.max(0,y[k]-p);S+=y[k]}Y.push(y);if(Y.length>6)Y.shift();this.fl=S?F/S:0;if(this.fl>FTH)this.at=t}
 // t i sekunder. exp: toner som ventes nå. mute: toner appen spiller selv. Gir [[tone,på,styrke],...]
 step(t,exp,mute){this.read();this.flux(t);for(let i=0;i<MKN;i++)this.lam[i]=exp?.has(i+MKL)?0:this.on.has(i+MKL)?.04:.22;if(exp)for(const q of exp)for(const d of[-2,-1,1,2])if(q+d>=MKL&&q+d<=MKH)this.lam[q+d-MKL]=0;if(exp)for(const q of exp)for(const d of[12,19,24])if(q-d>=MKL&&!exp.has(q-d)&&!this.on.has(q-d))this.lam[q-d-MKL]=.5;mkSolve(this.x,this.W,this.a,14,this.lam);const r=new Float32Array(MKN);let mx=0;for(let i=0;i<MKN;i++){r[i]=this.a[i]/this.ref[i]*this.sens;mx=Math.max(mx,r[i])}
  this.r=r;const H=this.H;H.push(r);if(H.length>11)H.shift();const out=[],R=[12,19,24,28,31,34,36],own=m=>mute&&(mute.has(m)||[...mute].some(k=>R.includes(m-k)||Math.abs(m-k)===1));if(H.length<5)return out;const L=new Float32Array(MKN);let mr=0;for(let i=0;i<MKN;i++){let l=r[i];for(let k=0;k<H.length-2;k++)l=Math.min(l,H[k][i]);L[i]=l;mr=Math.max(mr,r[i]-l)}
  for(let i=0;i<MKN;i++){const m=i+MKL,v=r[i],e=exp?.has(m),lo=L[i];
   const q=this.on.get(m);if(q){q.pk=Math.max(q.pk,v);if(v<Math.max(.03,q.pk*.1)){if(++q.n>=4){this.on.delete(m);out.push([m,0,0])}}else q.n=0}
   if(t-this.last[i]<(e?.13:.22)||own(m)&&!e)continue;const th=e?.09:.3;const nb=Math.max(i?r[i-1]:0,i<MKN-1?r[i+1]:0);
   let ok=v>th&&v-lo>th*.6&&v>lo*(e?1.5:1.6)&&v-lo>mr*(e?.16:.3)&&v>nb*(e?.8:1)&&v>mx*(e?.07:.3);
   if(ok&&this.a2&&t-this.at>(e?.2:.24))ok=false;if(ok&&e)for(const d of[-2,-1,1,2])if(i+d>=0&&i+d<MKN&&!exp.has(m+d)&&r[i+d]-L[i+d]>(v-lo)*(Math.abs(d)===1?.75:1)){ok=false;break}if(ok&&e&&i>=12&&r[i-12]>v*5)ok=false;
   if(ok&&!e)for(const d of R)if(i>=d&&(r[i-d]>v*.45||t-this.last[i-d]<.25)||i+d<MKN&&d===12&&r[i+d]>v){ok=false;break}
   const c=this.cand.get(m)||0;if(!ok){if(c){if(c>=1&&v>th&&!e&&c<9){this.cand.set(m,c+1)}else{this.cand.delete(m);continue}}else continue}else this.cand.set(m,c+1);
   if((this.cand.get(m)||0)<(e?3:5))continue;this.cand.delete(m);if(!ok&&!(v>th))continue;this.last[i]=t;if(this.on.has(m))out.push([m,0,0]);this.on.set(m,{pk:v,n:0});out.push([m,1,Math.max(25,Math.min(115,Math.round(70+28*Math.log2(Math.max(.05,v)))))])}
  return out}}
// overtonenes styrke, stemming og nivå for én kjent tone, fra et gjennomsnitt av dB-spekteret
function mkLearn(db,df,m){const pk=f=>{const c=f/df,w=Math.max(2,Math.ceil(c*.018));let bi=0,bv=-999;for(let i=Math.floor(c-w);i<=Math.ceil(c+w);i++)if(db[i]>bv){bv=db[i];bi=i}const a=db[bi-1],b=db[bi],q=db[bi+1],d=(a-q)/(2*(a-2*b+q)||1);return[(bi+Math.max(-.5,Math.min(.5,d)))*df,bv]};const f0=mkF(m),I=mkInh(m),A=[],ce=[];for(let h=1;h<=MKX;h++){const f=h*f0*Math.sqrt(1+I*h*h),[g,v]=pk(f);A.push(10**(v/20));if(h<=4)ce.push([1200*Math.log2(g/f),v])}const mx=Math.max(...A);ce.sort((a,b)=>b[1]-a[1]);return{amp:A.map(v=>Math.max(.004,v/mx)),cent:(ce[0][0]+ce[1][0])/2}}
