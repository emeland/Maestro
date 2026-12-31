from playwright.sync_api import sync_playwright as P
S="()=>{const s=T.P.steps[T.P.i];if(s&&!T.P.rwd&&T.P.pos>=s.t-.04)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
  print(g.evaluate("""()=>{const o={};for(const t of['Für Elise','Clementine','Lightly Row (Hänschen klein)','Menuett i G-dur','O Tannenbaum','Den glade bonden, op. 68 nr. 10','Greensleeves']){const s=T.all().find(x=>x.title===t);T.open(s);const r=[];for(let i=0;i<Math.min(s.bars.length,24);i+=3){T.P.pos=s.bars[i]+.1;const q=T.lpPick();r.push((i+1)+':'+(q[0]+1)+'-'+(q[1]+1))}o[t]=r.join(' ');pback.click()}return o}"""))
  for mode in('watch','perform','sheet'):
    g.click('#nav [data-t=spill]');g.fill('#fq','lightly');g.click('#songs .t');g.wait_for_timeout(150);g.click('#hx [data-v='+('perform' if mode=='sheet' else mode)+']');g.click('#hv [data-v='+('ark' if mode=='sheet' else 'staff')+']');g.click('#hh [data-v=r]');g.click('#hgo')
    for i in range(1500):
      g.evaluate(S)
      if g.evaluate('T.P.i')>=18:break
      g.wait_for_timeout(15)
    a=g.evaluate('[T.P.i,T.P.good,T.P.pos]');g.click('#plp');l=g.evaluate('[T.P.loop,T.LP.a+1,T.LP.b+1,T.P.run,T.P.A,T.P.B]')
    for i in range(3000):
      g.evaluate(S)
      if g.evaluate('T.LP.n')>=2 and g.evaluate('T.P.i')>=2:break
      g.wait_for_timeout(15)
    n=g.evaluate('T.LP.n');g.click('#plp');c=g.evaluate('[T.P.loop,T.P.i,T.P.good,+T.P.pos.toFixed(1),T.P.run,T.P.B]')
    for i in range(4000):
      g.evaluate(S)
      if not g.evaluate("document.querySelector('#pres').hidden"):break
      g.wait_for_timeout(15)
    print(mode,a,'loop',l,'runde',n,'videre',c,'slutt',g.inner_text('#pres').replace('\n',' ')[:90]);g.click('#pback')
  print(er);b.close()
