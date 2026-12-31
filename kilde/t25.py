from playwright.sync_api import sync_playwright as P
from t24 import *
D="""async(n)=>{const a=new OfflineAudioContext(2,48000*2,48000);T.setAc(a);const ok=T.drumSmp(n[0],n[1]);const b=await a.startRendering();T.setAc(undefined);let m=0,s=0;const d=b.getChannelData(0);for(const v of d){m=Math.max(m,Math.abs(v))}for(let i=0;i<9600;i++)s+=d[i]*d[i];return [ok,+m.toFixed(2),+(10*Math.log10(s/9600)).toFixed(1)]}"""
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 for w,h in((390,800),(844,390)):
  g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("T.tab('piano','lyd')");g.wait_for_timeout(300);g.screenshot(path=f'w{w}.png',full_page=w==390);print(w,g.evaluate('document.documentElement.scrollWidth'))
  if w==390:
   g.click('[data-pn=wurl]');g.wait_for_function("T.SND.wurl?.ok");g.wait_for_timeout(600);print('valgt',g.evaluate("T.curI"),g.get_attribute('[data-pn=wurl]','aria-checked'))
   g.evaluate("T.loadLyd('trommer')");print('trommer',[(n,v,g.evaluate(D,[n,v])) for n in(36,38,37,42,46,51,54) for v in(70,105)])
   g.click('#spfit');g.evaluate("T.open(T.songBy('Menuett i G-dur'))");print('sangens lyd',g.evaluate("T.curI"));g.click('#pback');print('tilbake',g.evaluate("T.curI"));g.evaluate("T.tab('piano','lyd')");g.click('#spfit');g.evaluate("T.open(T.songBy('Menuett i G-dur'))");print('uten',g.evaluate("T.curI"));g.click('#pback')
   # bandet: miks av piano, bass og strykere
   g.evaluate("async()=>{for(const d of ['bass','stryk','flygel'])await T.loadLyd(d)}")
   ev=g.evaluate("""()=>{const s=T.songBy('Jingle Bells (refrenget)');T.open(s);document.querySelector('#pband').value='full';pband.onchange({target:pband});const q=60/s.bpm,e=s.n.filter(n=>n[0]<16).map(n=>[n[0]*q+.05,n[1]*q*.95,n[2],n[3]?62:80]);for(const z of T.P.be)if(z[0]<16)e.push([z[0]*q+.05,z[1]*q*.95,z[2],z[3]?48:78,z[3]?'bstryk':'bass']);pback.click();return e}""");y=ren(g,'flygel',ev,10);print('miks topp',round(float(np.abs(y).max()),2),db(y));save('lyd-band.wav',y)
   g.evaluate("()=>{T.open(T.songBy('Jingle Bells (refrenget)'),{mode:'listen',tempo:100});T.go()}");print('sanntid',[(g.wait_for_timeout(700),g.evaluate("[+T.P.pos.toFixed(1),T.P.run,T.P.bo.length,T.P.on.length,T.P.be.length]"))[1] for _ in range(6)]);g.click('#pback');g.evaluate("()=>{pband.onchange({target:{value:''}})}")
   g.reload();g.wait_for_selector('#home .hc');g.wait_for_timeout(400);print('husket',g.evaluate("T.curI"),'JS-minne MB',g.evaluate("(performance.memory.usedJSHeapSize/1e6).toFixed(0)"))
 print('feil',er[:3])
