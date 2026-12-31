from playwright.sync_api import sync_playwright as P
from PIL import Image
S="()=>{const s=T.P.steps[T.P.i];if(s&&!T.P.rwd&&T.P.pos>=s.t-.04)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.wait_for_timeout(500);print(g.evaluate("Object.keys(T).filter(k=>/oss|art|ard/i.test(k)).join(' ')"))
  K=lambda m:g.evaluate(f"()=>{{T.key({m},80,1,'piano');T.key({m},0,0,'piano')}}")
  def play(f,s=90,k=S):
    for i in range(s*70):
      if k:g.evaluate(k)
      if g.evaluate(f):return
      g.wait_for_timeout(12)
    print('TID',f)
  end="!document.querySelector('#pres').hidden"
  g.evaluate("()=>{T.D.g.lx={sitte:1,hand:1};T.startPart(0,2)}");g.wait_for_timeout(100)
  # Ark med feil
  g.evaluate("()=>{T.D.cfg.ark=true}");g.click('#pgo');g.wait_for_timeout(700);g.screenshot(path='s0.png');play('T.P.i>2')
  for _ in range(9):K(61)
  play(end);g.wait_for_timeout(1000);g.screenshot(path='s1.png');print(g.inner_text('#pres').replace('\n',' | '))
  g.evaluate("()=>{T.D.cfg.ark=false}")
  # for mange feil: ingen «Videre»
  g.evaluate("()=>{T.startPart(0,0)}");g.click('#pgo')
  g.evaluate("()=>{T.P.bad=60}");play(end);g.wait_for_timeout(1000);g.screenshot(path='s2.png');print(g.inner_text('#pres').replace('\n',' | '));K(67);print('G uten neste, står:',g.evaluate(end));K(48);g.wait_for_timeout(200);print('C:',g.evaluate('T.P.run'))
  W=Image.new('RGB',(1182,800));[W.paste(Image.open(f's{i}.png'),(i*394,0)) for i in range(3)];W.save('s.png');print(er);b.close()
