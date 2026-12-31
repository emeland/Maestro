from playwright.sync_api import sync_playwright as P
from PIL import Image
import os
U='file://'+os.getcwd()+'/pianomester.html#test'
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 for w,h in((390,800),(844,390),(360,640)):
  g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("T.tab('ov','metronom')");g.wait_for_timeout(200);g.click('#mgo');g.wait_for_timeout(1500);g.screenshot(path=f'v{w}.png');print(w,g.evaluate('document.documentElement.scrollWidth'))
  if w==390:
   g.evaluate("()=>{window.K=[];T.setBle({properties:{writeWithoutResponse:true},writeValueWithoutResponse:async x=>T.blePacket(new Uint8Array(x.buffer||x)).forEach(m=>{if(m[0]===153)K.push([performance.now(),m[1]])})});T.metSet(120)}");g.click('#mts [data-v="3/4"]');g.wait_for_timeout(300);g.evaluate("K.length=0");g.wait_for_timeout(6000)
   print('3/4 i 120:',g.evaluate("(()=>{const d=K.slice(1).map((k,i)=>k[0]-K[i][0]);return [K.slice(0,7).map(k=>k[1])+'',Math.min(...d).toFixed(0),Math.max(...d).toFixed(0),((K.at(-1)[0]-K[0][0])/(K.length-1)).toFixed(1)]})()"))
   g.evaluate("T.setBle(null)")
   g.evaluate("async()=>{for(let i=0;i<5;i++){mtp.click();await new Promise(r=>setTimeout(r,600))}}");print('trykk takten ~100:',g.inner_text('#mbpm'),g.inner_text('#mnm'))
   g.evaluate("T.metSet(200)");g.click('#mts [data-v="2/4"]');g.click('#mup [data-v="5"]');g.wait_for_timeout(6500);print('økning fra 200:',g.inner_text('#mbpm'));g.click('#mup [data-v="0"]')
   g.evaluate("T.tab('hjem')");g.wait_for_timeout(300);print('pille',g.is_visible('#mpill'),g.inner_text('#mpt'));g.screenshot(path='vp.png')
   g.evaluate("()=>{T.open(T.all()[0])}");print('stoppet av sang',g.evaluate("!T.MT"));g.click('#pback');g.evaluate("T.metStart()");g.click('#mpx');print('stoppet med kryss',g.evaluate("!T.MT"),g.is_visible('#mpill'));g.reload();g.wait_for_selector('#home .hc');print('husket',g.evaluate("JSON.stringify(T.RT.profs[0].data.cfg.met)"))
 print('feil',er[:3])
o=Image.new('RGB',(2060,800));x=0
for f,W in(('v390',390),('vp',390),('v360',360),('v844',844)):o.paste(Image.open(f+'.png').convert('RGB'),(x,0));x+=W+10
o.save('r11.png')
