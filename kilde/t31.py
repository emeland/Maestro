# oppstartsmusikken følger med mellom sidene, dekker ingen knapper og stopper når en oppgave starter
from playwright.sync_api import sync_playwright as P
U='file:///home/claude/piano/pianomester.html#test'
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 for w,h in((844,390),(390,800),(1180,820),(360,640)):
  g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("T.openTune()");g.mouse.click(w//2,h-3) if False else None;g.wait_for_timeout(300)
  if not g.evaluate("!!T.PV"):g.click('#ttl');g.wait_for_timeout(300)
  o=[g.evaluate("!!T.PV?.auto")]
  t0=g.evaluate("T.PV.s.title")
  for t,s in(('brett',''),('spill',''),('ov',''),('ov','teori'),('ov','leksjon'),('ov','kort'),('opptak',''),('piano',''),('piano','lyd'),('hjem','')):
   g.evaluate("([t,s])=>T.tab(t,s)",[t,s]);g.wait_for_timeout(120)
   r=g.evaluate("""()=>{const q=pvc.getBoundingClientRect(),o=[...document.querySelectorAll('button,a,input,select')].filter(e=>e!==pvc&&!e.closest('#pvb')&&e.offsetParent&&!pvc.contains(e)).filter(e=>{const z=e.getBoundingClientRect();return z.width&&z.left<q.right-1&&z.right>q.left+1&&z.top<q.bottom-1&&z.bottom>q.top+1&&(e.closest('header'))}).map(e=>e.id);return[!!T.PV?.auto,!pvc.hidden,pvb.hidden,o,document.documentElement.scrollWidth>innerWidth,Math.round(ttl.clientWidth),ttl.scrollWidth>ttl.clientWidth+1]}""")
   if r[:3]!=[True,True,True] or r[3] or r[4] or r[6]:print(w,t,s,r)
   if (t,s) in(('spill',''),('ov','leksjon')):g.screenshot(path=f'n{w}{t}.png')
  same=g.evaluate("T.PV.s.title")==t0;g.click('#pvc');g.wait_for_timeout(100);g.screenshot(path=f'n{w}hjem.png');g.click('#pvn');n=g.evaluate("T.PV.s.title")!=t0
  g.evaluate("T.PV.t0-=1e6");g.wait_for_timeout(200);auto=g.evaluate("[!!T.PV?.auto,pvb.hidden]")
  g.mouse.click(w//2,h//2+60) if False else g.evaluate("document.body.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");hid=g.evaluate("pvb.hidden")
  res=[]
  for js in("T.startCards(0)","T.earStart(0)","T.startPart(0,0)","cgo.click()","document.querySelector('#games button').click()","rec.click()","T.metStart()","T.fight(0)"):
   g.evaluate("()=>{try{T.stopMet()}catch{}T.tab('hjem');for(const i of['play','fc'])document.getElementById(i).hidden=true;if(!T.PV)T.preview(T.all()[5],1)}");a=g.evaluate("!!T.PV");g.evaluate(js);res.append((a,g.evaluate("!T.PV")))
  print(w,'startet',o,'samme sang',same,'neste',n,'videre av seg selv',auto,'lukkes',hid,'stopper',res);g.close()
 print(er[:3])
