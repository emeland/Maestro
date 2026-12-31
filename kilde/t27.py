from playwright.sync_api import sync_playwright as P
import os
U='file://'+os.getcwd()+'/pianomester.html#test'
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 c=b.new_context(viewport={'width':844,'height':390});g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
 g.goto(U);g.wait_for_selector('#home .hc')
 # gammel profil med 70 %
 g.evaluate("()=>{const k='pianoapp.v2',o=T.RT;o.profs[0].data.cfg.tempo='70';delete o.profs[0].data.cfg.tv;window.__s=JSON.stringify({...o,ts:Date.now()+1e6})}")
 g.evaluate("addEventListener('pagehide',()=>localStorage.setItem('pianoapp.v2',__s))")
 g.reload();g.wait_for_selector('#home .hc');print('migrert',g.evaluate("[T.D.cfg.tempo,T.D.cfg.tv]"))
 g.evaluate("()=>{T.open(T.songBy?T.all().find(s=>s.title==='Drunken Sailor'):0);phow.click()}");g.wait_for_timeout(700);g.screenshot(path='b1.png')
 g.evaluate("()=>{htr.value=70;htr.oninput({target:htr})}");print(g.inner_text('#hbpm'));g.click('#htp');print(g.inner_text('#hbpm'));g.evaluate('hgo.click()');print('husker per sang',g.evaluate("[ptempo.value,(T.open(T.all().find(s=>s.title==='Fader Jakob')),ptempo.value),(T.open(T.all().find(s=>s.title==='Drunken Sailor')),ptempo.value)]"));g.evaluate("()=>{delete T.D.cfg.st}")
 # måling av synk: når lyd starter mot når bildet er der
 M="""async([ms,mode])=>{T.RT.bt={on:ms>0,ms};const S=T.all().find(s=>s.title==='Drunken Sailor');T.open(S,{mode});T.D.cfg.click=T.P.click=false;const L=[],V=new Map();const st=AudioBufferSourceNode.prototype.start,os=OscillatorNode.prototype.start;let a0;
  AudioBufferSourceNode.prototype.start=function(...a){L.push(performance.now());return st.apply(this,a)};OscillatorNode.prototype.start=function(...a){L.push(performance.now());return os.apply(this,a)};
  T.go();const ts=[...new Set(S.n.map(n=>n[0]))].slice(0,14);let i=0;await new Promise(r=>{const f=()=>{while(i<ts.length&&T.P.pos>=ts[i])V.set(ts[i++],performance.now());i<ts.length?requestAnimationFrame(f):r()};f()});AudioBufferSourceNode.prototype.start=st;OscillatorNode.prototype.start=os;T.go();
  const d=ts.slice(3).map(t=>{const v=V.get(t);return v-L.reduce((a,x)=>Math.abs(x-(v-ms))<Math.abs(a-(v-ms))?x:a,1e9)});d.sort((a,b)=>a-b);return{ms,mode,n:L.length,median:Math.round(d[d.length>>1]),min:Math.round(d[0]),maks:Math.round(d.at(-1))}}"""
 for ms in(0,200,400):print(g.evaluate(M,[ms,'listen']))
 # vent på meg: ingenting etter neste tone spilles før den er trykket
 print('vent',g.evaluate("""async()=>{T.RT.bt={on:true,ms:400};const S=T.all().find(s=>s.title==='Drunken Sailor');T.open(S,{mode:'wait',hand:'r'});T.go();await new Promise(r=>setTimeout(r,3000));const st=T.P.steps[T.P.i],a=T.P.auto[T.P.ai];const o=[T.P.i,st.t,T.P.pos,T.P.pa,a[0]];T.go();return o}"""))
 g.evaluate("pback.click()")
 g.evaluate("T.tab('piano','lyd')");g.wait_for_timeout(300)
 g.evaluate("()=>{T.RT.bt={on:false,ms:200};sbt.click();sbt.scrollIntoView()}");g.click('#btp');g.wait_for_timeout(700);g.screenshot(path='b2.png')
 g.click('#btm');g.wait_for_timeout(300);g.screenshot(path='b3.png')
 print('mål',g.evaluate("""()=>{for(let k=0;k<8;k++)T.btTap(T.BT.t+k*1000+230+[0,9,-8,4,-3,12,-15,6][k]);return[T.RT.bt.ms,btt.textContent]}"""))
 print('ujevn',g.evaluate("""()=>{T.btStart(1);for(let k=0;k<8;k++)T.btTap(T.BT.t+k*1000+[0,300,100,500,50,400,200,600][k]);return[T.RT.bt.ms,btt.textContent]}"""))
 g.click('#sbt');print('av',g.evaluate("[T.LA(),btc.hidden]"));g.click('#sbt')
 g.reload();g.wait_for_selector('#home .hc');print('husket',g.evaluate("[T.RT.bt,T.LA()]"))
 g.evaluate("T.startPart(0,0)");g.evaluate("ptn.click()");g.wait_for_timeout(400);g.screenshot(path='b4.png')
 print('brett',g.evaluate("T.boards[0].p.map((x,i)=>{T.startPart(0,i);return x.name+' '+ptempo.value+' av:'+[...ptempo.options].filter(o=>o.disabled).length})"))
 g2=b.new_page(viewport={'width':390,'height':800});g2.goto(U);g2.wait_for_selector('#home .hc');g2.evaluate("()=>{T.RT.bt={on:true,ms:200};T.tab('piano','spilling');stempo.scrollIntoView()}");g2.wait_for_timeout(300);g2.screenshot(path='b5.png')
 g2.evaluate("()=>{T.open(T.all()[0]);phow.click()}");g2.wait_for_timeout(600);g2.screenshot(path='b6.png')
 print(er)
 g3=b.new_page(viewport={"width":844,"height":390});g3.goto(U.replace("#test",""));g3.wait_for_timeout(150);g3.screenshot(path="b7.png")
