from playwright.sync_api import sync_playwright as P
import sys
S="()=>{const s=T.P.steps[T.P.i];if(s)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
def op(g,q):
    g.click('#nav [data-t=spill]');g.fill('#fq',q);g.click('#songs .t');g.wait_for_timeout(150);g.click('#hh [data-v=b]') if g.is_enabled('#hh [data-v=b]') else 0;g.click('#hl [data-v="0"]');(g.click('#hx [data-v=perform]'),g.click('#hv [data-v=ark]'))
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
  for n,w,h,q in(('p',360,740,'für elise'),('l',844,390,'den glade bonden'),('t',820,1180,'für elise'),('s',1280,800,'invensjon nr. 1 i')):
    g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');op(g,q)
    if n=='p':g.screenshot(path='a_ark.png')
    g.click('#hgo');g.wait_for_timeout(600);g.screenshot(path=f'a_{n}0.png')
    for i in range(60):
      g.evaluate(S)
      if i==20:g.evaluate("T.key(61,80,1,'piano');T.key(61,0,0,'piano')")
      if i==30:g.evaluate("T.P.i+=0")
      g.wait_for_timeout(12)
    g.wait_for_timeout(1200);print(n,g.evaluate("[T.P.i,T.P.good,T.P.bad,T.P.miss,Math.round(T.AK.y),T.AK.pg,T.AK.L.S.length,T.AK.L.pgs?.length]"));g.screenshot(path=f'a_{n}1.png')
    if n in'ts':
      g.click('#pgo');g.evaluate("T.AK.man=1e12;T.arkBla(1)");
      for k in(180,170,170):
        g.wait_for_timeout(k);g.screenshot(path=f'a_{n}f{k if k!=170 else 170+len(er)}.png')
      g.wait_for_timeout(900)
      g.evaluate("T.arkBla(-1)");g.wait_for_timeout(1000);g.click('#pgo')
    # hopp over fem steg, og fullfør
    print('hopp',g.evaluate("""()=>{const i=T.P.i;const f=k=>{for(const m of T.P.steps[k].need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}};f(i+5);f(i+6);f(i+7);return[i,T.P.i,T.P.miss,T.P.bad]}"""))
    g.evaluate("()=>{T.AK.man=0;let k=0;const S="+S+";while(T.P.steps[T.P.i]&&k++<9000)S()}");g.wait_for_timeout(1600);print('slutt',g.inner_text('#pres').replace('\n',' ')[:200]);g.click('#arks');g.wait_for_timeout(700);g.screenshot(path=f'a_{n}2.png');g.click('#pback')
    # uten piano: følger tempoet
    op(g,q);g.click('#hgo');g.wait_for_timeout(3000);print('fritt',g.evaluate("[T.P.pfree,T.P.pos,T.P.run]"));g.click('#pback');g.close()
  print(er[:4]);b.close()
