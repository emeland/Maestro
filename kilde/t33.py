from playwright.sync_api import sync_playwright as P
U='file:///home/claude/piano/pianomester.html#test'
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 for w,h in((844,390),(390,800),(360,640),(1180,820)):
  g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:400]));g.goto(U);g.wait_for_selector('#home .hc')
  g.evaluate("()=>{T.open(T.all().find(s=>s.title==='Greensleeves'));phow.click()}");g.wait_for_timeout(600);g.screenshot(path=f'w{w}a.png')
  print(w,'ark',g.evaluate("[psheet.offsetHeight,psheet.scrollHeight>psheet.clientHeight+1,[...psheet.querySelectorAll('button')].filter(b=>b.offsetParent&&b.scrollWidth>b.clientWidth+1).map(b=>b.textContent)]"))
  if w==844:
   g.click('#hear');g.wait_for_timeout(1500);print('hør',g.evaluate("[!!T.PV.sel,T.PV.n.length,T.PV.bpm,T.PV.on.length,hear.textContent]"));g.click('#hh [data-v="r"]');g.evaluate("htm.click()");g.click('#hn [data-v="full"]');g.wait_for_timeout(700)
   print('endret',g.evaluate("[T.PV.n.every(n=>!n[3]),T.PV.bpm,T.P.be.length,T.P.bst,T.pvPos()]"));g.screenshot(path='w844b.png');g.click('#hl [data-v="2"]');g.wait_for_timeout(300);print('lett',g.evaluate("[T.PV.n.length,T.pvPos()]"));g.click('#hgo');g.wait_for_timeout(400);print('start',g.evaluate("[!!T.PV,T.P.run,ptempo.value,phand.value,plev.value]"))
  g.evaluate("pback.click()");g.evaluate("T.tab('spill')");g.wait_for_timeout(200)
  if w!=1180:g.evaluate("()=>{T.LF.gen.add('Jul');T.showS()}");g.click('[data-gr="g:Jul"]') if g.locator('#songs .song').count()==0 else 0
  g.click('#pall');g.wait_for_timeout(500)
  a=g.evaluate("[T.PV.s.title,T.MKQ.o.length,T.PV.auto,!T.KPA.paused]");g.evaluate("T.pvSeek(T.PV.s.len-.6)");g.wait_for_timeout(1500);c=g.evaluate("[T.PV.s.title,T.MKQ.i]");g.click('#pvc');g.wait_for_timeout(200);g.screenshot(path=f'w{w}c.png')
  g.click('#pvx');g.wait_for_timeout(100);d=g.evaluate("[T.PV.paused,T.KPA.paused,T.pvPos()]");g.wait_for_timeout(300);d2=g.evaluate("T.pvPos()");g.click('#pvx');g.wait_for_timeout(100)
  g.click('#pvp1');g.click('#pvp1');x=g.evaluate("[T.MKQ.i,navigator.mediaSession.metadata?.title,navigator.mediaSession.playbackState]");g.evaluate("T.tab('hjem')");y=g.evaluate("!!T.PV");g.evaluate("T.key(60,80,1,'piano')");z=g.evaluate("!!T.PV");g.click('#pvst');print(' kø',a,'->',c,'pause',d,d2,'forrige',x,'følger med',y,'tåler tangenttrykk',z,'stopp',g.evaluate("[!!T.PV,T.KPA.paused,pvc.hidden]"));g.close()
 # skjult side: klokka skal gå videre
 c=b.new_context();g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("()=>{T.playAll(T.all().filter(s=>s.g==='Ragtime'),0,'x');Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}");g2=c.new_page();g2.goto('about:blank');g2.bring_to_front();n=g.evaluate("T.PV.i");g.wait_for_timeout(4000);print('skjult',n,g.evaluate("[T.PV?.i,T.PV?.n.filter(z=>z[0]<=T.pvPos()).length]"))
 print(er[:4])
