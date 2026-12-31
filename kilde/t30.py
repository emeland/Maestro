# hele veien: Chrome får en lydfil som mikrofon
from playwright.sync_api import sync_playwright as P
import base64,sys,json,struct
U='file:///home/claude/piano/pianomester.html#test';INS=sys.argv[1] if len(sys.argv)>1 else 'stue'
R="""async([notes,len,noise,ins])=>{T.D.cfg.pno=ins;T.phoneTone(0);await T.loadLyd(ins);const a=new OfflineAudioContext(1,Math.ceil(len*48000),48000);T.setAc(a);for(const[t,d,m,v]of notes){const z=T.pnPlay(m,v,t);if(z)z.g.gain.setTargetAtTime(0,t+d,.06)}const x=(await a.startRendering()).getChannelData(0);T.setAc(undefined);const o=new Int16Array(x.length);for(let i=0;i<x.length;i++)o[i]=Math.max(-1,Math.min(1,x[i]*.35+(Math.random()-.5)*noise))*32767;let s='';const b=new Uint8Array(o.buffer);for(let i=0;i<b.length;i+=8192)s+=String.fromCharCode(...b.subarray(i,i+8192));return btoa(s)}"""
def wav(f,b):
 d=base64.b64decode(b);open(f,'wb').write(b'RIFF'+struct.pack('<I',36+len(d))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,1,48000,96000,2,16)+b'data'+struct.pack('<I',len(d))+d)
def run(p,f):
 return p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream',f'--use-file-for-fake-audio-capture={f}%noloop','--autoplay-policy=no-user-gesture-required'])
with P() as p:
 b=p.chromium.launch();g=b.new_page();g.goto(U);g.wait_for_selector('#home .hc')
 K=[36,48,55,60,67,72,84];n=[[4+i*2.2,1.4,m,80] for i,m in enumerate(K)];n[2:2]=[]
 # først en gal tone, så riktige
 seq=[36,48,57,55,60,67,72,84];n=[[4+i*2.2,1.4,m,80] for i,m in enumerate(seq)]+[[4+8*2.2+j*.01,1.5,m,75] for j,m in enumerate((60,64,67))]
 wav('/tmp/kal.wav',g.evaluate(R,[n,26,.002,INS]))
 S=g.evaluate("""()=>{const s=T.all().find(s=>s.title==='Til gleden'),e=T.easy(s,2,false);return e.n.filter(n=>n[0]<32).map(n=>[n[0]*60/s.bpm*1.15,n[1]*60/s.bpm*1.05,n[2],75])}""")
 wav('/tmp/sang.wav',g.evaluate(R,[[[a+5,*q] for a,*q in S],24,.002,INS]))
 F=g.evaluate("""()=>{const s=T.all().find(s=>s.title==='Mary hadde et lite lam');return s.n.filter(n=>n[0]<30).map(n=>[n[0]*60/s.bpm,n[1]*60/s.bpm*.9,n[2],75])}""")
 wav('/tmp/flyt.wav',g.evaluate(R,[[[a+6,*q] for a,*q in F],24,.002,INS]))
 G=[[3+i*.5,.45,m+(2 if i%2 else -1),75] for i,m in enumerate([60]*16)];wav('/tmp/feil.wav',g.evaluate(R,[G,14,.002,INS]))
 b.close();er=[]
 b=run(p,'/tmp/kal.wav');c=b.new_context(viewport={'width':844,'height':390});g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:400]));g.goto(U);g.wait_for_selector('#home .hc')
 g.click('#conn');g.wait_for_timeout(300);g.screenshot(path='m1.png');g.click('#conmic');last='';
 for i in range(290):
  t=g.evaluate("[calt.textContent,calb.textContent].join(' | ')")
  if t!=last:print(f'{i*.1:.1f}',t);last=t
  if i==60:g.screenshot(path='m2.png')
  if t.startswith(('Alt virker','Ferdig','For få')):break
  g.wait_for_timeout(100)
 g.screenshot(path='m3.png');g.click('#calx');g.wait_for_timeout(200);g.screenshot(path='m4.png')
 cal=g.evaluate("JSON.stringify(T.RT.mik)");j=json.loads(cal)['cal'];print('kal',len(cal),j['tune'],j['ref']);b.close()
 def play(f,js,wait,poll):
  b=run(p,f);g=b.new_page(viewport={'width':844,'height':390});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:400]));g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("c=>{T.RT.mik=JSON.parse(c);T.D.cfg.retry=false}",cal);g.evaluate(js);g.wait_for_timeout(wait*1000);r=g.evaluate(poll);g.screenshot(path='m5.png');b.close();return r
 print('vent på meg',play('/tmp/sang.wav',"async()=>{T.open(T.easy(T.all().find(s=>s.title==='Til gleden'),2,false),{mode:'wait',hand:'b'});await T.micStart();T.go()}",24,"[T.P.i,T.P.steps.filter(z=>z.t<32).length,T.P.good,T.P.bad]"))
 print('følg tempo',play('/tmp/flyt.wav',"async()=>{const s=T.all().find(s=>s.title==='Mary hadde et lite lam');T.open(s,{mode:'flow',hand:'b'});await T.micStart();setTimeout(()=>{T.go()},(6-2*60/s.bpm)*1000)}",22,"[T.P.i,T.P.steps.length,'treff',T.P.good,'bom',T.P.miss,'feil',T.P.bad,T.P.cnt]"))
 print('bare gale toner',play('/tmp/feil.wav',"async()=>{T.open(T.buildSong?T.all().find(s=>s.title==='Fader Jakob'):0,{mode:'wait',hand:'r'});await T.micStart();T.go()}",13,"['kom til',T.P.i,'feil',T.P.bad]"))
 print(er[:3])
