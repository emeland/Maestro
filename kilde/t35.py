from playwright.sync_api import sync_playwright as P
from PIL import Image
S="()=>{const s=T.P.steps[T.P.i];if(s&&!T.P.rwd&&T.P.pos>=s.t-.04)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
  for n,w,h in(('p',360,740),('l',844,390)):
    g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:200]))
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.wait_for_timeout(300)
    g.screenshot(path=f'q{n}0.png');g.click('#nav [data-t=brett]');g.wait_for_timeout(500);g.screenshot(path=f'q{n}1.png')
    print('noder',g.evaluate("[document.querySelectorAll('.nd').length,document.querySelectorAll('.nd.le').length,document.querySelector('#hero').innerText]"))
    g.click('#cont');g.wait_for_timeout(300);print('leksjon',g.inner_text('#ttl'),g.is_visible('text=Tilbake til reisen'))
    g.evaluate("()=>{T.D.g.th={sitte:1};}");g.click('text=Tilbake til reisen');g.wait_for_timeout(300);print('neste',g.inner_text('#hero').replace('\n',' '))
    g.evaluate("scrollTo(0,0)");g.evaluate("T.openTh('tonenavn')");g.wait_for_timeout(400);g.click('[data-tn="6"]');g.wait_for_timeout(150);g.screenshot(path=f'q{n}2.png');g.wait_for_timeout(900)
    # husk
    g.evaluate("T.D.cfg.how={x:'remember',h:'r',l:'0'}");g.click('#nav [data-t=spill]');g.fill('#fq','lightly');g.click('#songs .t');g.wait_for_timeout(200);g.click('#hx [data-v=remember]');g.click('#hh [data-v=r]');g.click('#hgo');g.wait_for_timeout(2500)
    a=g.evaluate("()=>{const s=T.P.steps[T.P.i];T.key(61,80,1,'piano');T.key(61,0,0,'piano');return[!!s.help,T.P.say?.[0]]}");g.wait_for_timeout(1900);print('husk',a,'->',g.evaluate("[!!T.P.steps[T.P.i].help,T.P.say?.[0]]"));g.screenshot(path=f'q{n}3.png')
    g.evaluate(S);g.wait_for_timeout(300);print('neste steg',g.evaluate("[T.P.i,!!T.P.steps[T.P.i].help]"));g.wait_for_timeout(7000);print('uten trykk',g.evaluate("[!!T.P.steps[T.P.i].help,T.P.say?.[0]]"))
    # loop
    for i in range(400):
      g.evaluate(S)
      if g.evaluate('T.P.i')>=20:break
      g.wait_for_timeout(15)
    g.click('#plp');g.wait_for_timeout(150);g.click('#lpi');g.wait_for_timeout(150);print('forslag',g.inner_text('#lpb').replace('\n',' '));g.screenshot(path=f'q{n}4.png')
    g.click('#lpcm');g.click('#lpcm');g.click('#lpgo');r0=g.evaluate('[T.P.A,T.P.B,T.LP.n]')
    for i in range(900):
      g.evaluate(S)
      if g.evaluate('T.LP.n')>=3:break
      g.wait_for_timeout(15)
    g.wait_for_timeout(200);print('loop',r0,g.evaluate('[T.LP.n,T.P.run,T.P.A,T.P.B]'),g.inner_text('#lpi'),'resultat skjult',g.evaluate("document.querySelector('#pres').hidden"));g.screenshot(path=f'q{n}5.png')
    g.click('#prst');g.wait_for_timeout(100);print('omstart',g.evaluate('[T.P.i,T.P.run,T.P.loop,T.LP.n]'));g.click('#plp');g.click('#lpoff');print('av',g.evaluate('[T.P.loop,T.P.A,T.P.B,T.P.s.len]'));g.click('#prst');g.wait_for_timeout(80);print('hel',g.evaluate('[T.P.loop,T.P.A,T.P.B,T.P.run]'))
    g.click('#pgo');g.wait_for_timeout(1500);g.click('#prst');g.wait_for_timeout(60);print('omstart i gang',g.evaluate('[T.P.pos<T.P.A,T.P.run]'));g.click('#pback');g.close()
  print(er);b.close()
for n in 'pl':
  I=[Image.open(f'q{n}{i}.png') for i in range(6)];w,h=I[0].size;c=3 if n=='p' else 2;c=6 if n=='p' else 2;W=Image.new('RGB',(c*(w+8),-(-6//c)*(h+8)),'white')
  for i,x in enumerate(I):W.paste(x,((i%c)*(w+8),(i//c)*(h+8)))
  W.save(f'q_{n}.png')
