from playwright.sync_api import sync_playwright as P
S="()=>{const s=T.P.steps[T.P.i];if(s&&!T.P.rwd&&T.P.pos>=s.t-.04)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.evaluate("()=>{T.D.g.lx={sitte:1,hand:1};T.startPart(0,2)}");g.wait_for_timeout(200);g.click('#pgo') if not g.evaluate('T.P.run') else 0
  def play(f,n=3000):
    for i in range(n):
      g.evaluate(S)
      if g.evaluate(f):return
      g.wait_for_timeout(12)
  play('T.P.i>=8');print('før',g.evaluate('[T.P.i,T.P.good,T.P.A,T.P.B]'));g.click('#plp');print(g.evaluate('[T.P.loop,T.P.A,T.P.B]'));play('T.LP.n>=3');g.click('#plp');print('etter',g.evaluate('[T.P.loop,T.P.i,T.P.good,T.P.A,T.P.B,T.P.run]'));play("!document.querySelector('#pres').hidden");print(g.inner_text('#pres').replace('\n',' ')[-150:],er);b.close()
