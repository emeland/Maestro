from playwright.sync_api import sync_playwright as P
import os
exec(open('t18.py').read().split("with P()")[0])
with P() as p:
 b=p.chromium.launch();er=[]
 for w,h in((844,390),(390,800)):
  g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("T.fight(3)")
  for i in range(1500):
   if g.evaluate(PL,7) or g.evaluate('T.P.i')>14:break
   g.wait_for_timeout(16)
  g.wait_for_timeout(100);g.screenshot(path=f'z{w}.png');g.click('#pback')
  g.evaluate("()=>{T.open(T.songBy('Mary hadde et lite lam'),{mode:'wait',light:'on',tempo:120});T.go()}")
  for i in range(3000):
   if g.evaluate(PL,0):break
   g.wait_for_timeout(8)
  print(g.inner_text('#pres').replace('\n',' ')[:200])
 print('feil',er)
o=Image.new('RGB',(1240,800));o.paste(Image.open('z844.png'),(0,0));o.paste(Image.open('z390.png'),(850,0));o.save('r10.png')
