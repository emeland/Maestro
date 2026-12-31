from playwright.sync_api import sync_playwright as P
import os,sys,numpy as np,base64,wave,time
U='file://'+os.getcwd()+'/pianomester.html#test'
R="""async([id,ev,len])=>{const a=new OfflineAudioContext(2,48000*len,48000);T.setAc(a);for(const[t,d,m,v,k]of ev){if(k==='tr'){continue}const z=T.pnPlay(m,v,t,k||id);if(!z)continue;z.g.gain.setTargetAtTime(0,t+d,z.r);z.o.stop(t+d+1.5)}const b=await a.startRendering();T.setAc(undefined);const o=[];for(const c of[0,1]){const u=new Uint8Array(b.getChannelData(c).buffer.slice(0));let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));o.push(btoa(s))}return o}"""
def ren(g,id,ev,L):return np.stack([np.frombuffer(base64.b64decode(q),np.float32) for q in g.evaluate(R,[id,ev,L])])
db=lambda x:round(20*np.log10(max(1e-9,float(np.sqrt((x**2).mean())))),1)
def cents(x,m):
    S=np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<19));f=np.fft.rfftfreq(1<<19,1/48000);f0=440*2**((m-69)/12);c=np.arange(-90,91,1);sc=[sum(np.interp(f0*2**(k/1200)*h,f,S)/h**.5 for h in range(1,4)) for k in c];return int(c[int(np.argmax(sc))])
def save(n,y):
    with wave.open(n,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y.T,-1,1)*32767).astype('<i2').tobytes())
if __name__=='__main__':
 with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page();g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));t=time.time();g.goto(U);g.wait_for_selector('#home .hc');print('side klar',round(time.time()-t,2));g.wait_for_function("T.SND.flygel?.ok",timeout=60000);print('flygel klart',round(time.time()-t,2))
  s=g.evaluate("(()=>{const s=T.songBy('Für Elise');return s.n.filter(n=>n[0]<14).map(n=>[n[0]*60/s.bpm+.1,Math.max(.12,n[1]*60/s.bpm),n[2],n[3]?62:80])})()")
  for id in g.evaluate("T.PIN.map(p=>p[0])")+['bass','kontra','bstryk']:
   d=g.evaluate("id=>(T.PIN.find(p=>p[0]===id)?.[3].d)||{bstryk:'stryk'}[id]||id",id);t=time.time();g.evaluate("d=>T.loadLyd(d)",d);tl=time.time()-t;mb=g.evaluate("d=>T.SND[d].L.flat(1).reduce((a,z)=>a+z[0].length*z[0].numberOfChannels*4,0)/1e6",d)
   lo,hi=(28,52) if id in('bass','kontra') else (48,84) if id=='bstryk' else (72,96) if id=='klokke' else (36,96);off=[];lv=[]
   for m in range(lo,hi+1,2):
    x=ren(g,id,[[0.05,1.3,m,80]],2).mean(0);off.append((m,cents(x[7000:7000+44000],m)));lv.append(db(x[2400:30000]))
   v=[db(ren(g,id,[[0,1,60 if lo<50 else 84,q]],1)) for q in(35,60,80,100,120)] if hi>60 else []
   y=ren(g,id,s,13);save(f'lyd-{id}.wav',y) if hi>60 else 0
   print(f'{id:8} {tl:.2f}s {mb:.0f}MB  nivå {min(lv)}..{max(lv)} hopp {np.abs(np.diff(lv)).max():.1f}  ustemt>12c {[o for o in off if abs(o[1])>12][:6]}  styrke {v}  Elise topp {np.abs(y).max():.2f} rms {db(y)}')
  # løkker: lang tone uten klikk eller styrkehopp
  for id in('orgel','stryk'):
   g.evaluate("d=>T.loadLyd(d)",id);x=ren(g,id,[[0,11,m,80] for m in(60,)],11).mean(0);e=np.array([db(x[i:i+4800]) for i in range(24000,len(x)-4800,4800)]);h=np.abs(np.diff(x,2))[24000:];print(id,[float(v) for v in e[::5]],'løkke: nivå',e.min(),'til',e.max(),'klikk',round(float(h.max()/np.percentile(h,99.9)),1))
  print('utpakket nå',g.evaluate("Object.keys(T.SND)"),er)
