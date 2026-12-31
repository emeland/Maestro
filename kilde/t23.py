from playwright.sync_api import sync_playwright as P
from PIL import Image
import os
U='file://'+os.getcwd()+'/pianomester.html#test'
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 for w,h in((390,800),(844,390),(360,640)):
  g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));g.goto(U);g.wait_for_selector('#home .hc');g.click('[data-go=opptak]') if w>9 else 0;g.wait_for_timeout(200);g.click('#smt') if False else g.select_option('#smt','3/4');g.click('#smg');g.wait_for_timeout(700);g.screenshot(path=f'v{w}.png');print(w,g.evaluate('document.documentElement.scrollWidth'),g.is_visible('#mpill'))
  if w==390:
   g.click('#smet [data-m="5"]');g.click('#smet [data-m="5"]');print(g.inner_text('#smb'));g.click('#rec')
   # spiller på slagene fra slag 2 i takten
   g.evaluate("""async()=>{const M=T.MT,per=60000/100;let q=M.q.at(-1);const z=q[0]-q[1]*per,n=performance.now();let k=Math.ceil((n-z)/per)+3;while(k%3!==1)k++;for(let i=0;i<8;i++){const at=z+(k+i)*per;await new Promise(r=>{const f=()=>performance.now()>=at?r():setTimeout(f,2);f()});T.key(60+i,80,1,'piano');setTimeout(()=>T.key(60+i,0,0,'piano'),250)}await new Promise(r=>setTimeout(r,500))}""")
   print('metronomen går under opptak',g.evaluate("!!T.MT"));g.click('#rec');g.click('#rsave');g.wait_for_timeout(200);print('opptak:',g.evaluate("(()=>{const s=T.all()[0];return [s.bpm,s.ts+'',s.n.map(n=>n[0].toFixed(2))+'']})()"))
 print('feil',er[:3])
o=Image.new('RGB',(1640,800));x=0
for W in(390,360,844):o.paste(Image.open(f'v{W}.png').convert('RGB'),(x,0));x+=W+10
o.save('r12.png')
