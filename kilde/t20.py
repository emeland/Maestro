from playwright.sync_api import sync_playwright as P
import os
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:er.append(str(e)));g.goto('file://'+os.getcwd()+'/pianomester.html#test');g.wait_for_selector('#home .hc')
 g.evaluate("()=>{window.K=[];T.setBle({properties:{writeWithoutResponse:true},writeValueWithoutResponse:async x=>T.blePacket(new Uint8Array(x.buffer||x)).forEach(m=>{if(m[0]===153)K.push(m[1])})})}")
 g.evaluate("T.tab('spill')");g.fill('#fq','menuett i g');g.click('#songs .t');g.wait_for_timeout(300);print(g.inner_text('#hclick'));g.click('#hclick');g.wait_for_timeout(600);print(g.inner_text('#hclick'),g.evaluate("K+''"));g.screenshot(path='q1.png')
 g.evaluate("K.length=0");g.click('#hx [data-v=listen]');g.click('#hgo');g.wait_for_timeout(5000);print('3/4 med klikk:',g.evaluate("K+''"));g.click('#pback');g.reload();g.wait_for_selector('#home .hc');print('husket',g.evaluate("T.RT.profs[0].data.cfg.click"),er)
 g=b.new_page(viewport={'width':844,'height':390});g.goto('file://'+os.getcwd()+'/pianomester.html#test');g.wait_for_selector('#home .hc');g.evaluate("T.tab('spill')");g.fill('#fq','menuett i g');g.click('#songs .t');g.wait_for_timeout(300);g.screenshot(path='q2.png')
from PIL import Image
o=Image.new('RGB',(1260,800));o.paste(Image.open('q1.png'),(0,0));o.paste(Image.open('q2.png'),(400,0));o.save('r9.png')
