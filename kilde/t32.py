from playwright.sync_api import sync_playwright as P
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
 g=b.new_page(viewport={'width':844,'height':390});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
 g.evaluate("""()=>{window.L=[];const t0=performance.now();T.setBle({properties:{writeWithoutResponse:true},writeValueWithoutResponse:async b=>L.push(...T.blePacket(new Uint8Array(b.buffer||b)))});T.litAsk()}""");g.wait_for_timeout(500);g.screenshot(path='v1.png');g.click('#litnei');g.wait_for_timeout(400);g.screenshot(path='v2.png');g.click('#litagain');g.wait_for_timeout(300);g.click('#lityes');g.wait_for_timeout(900)
 print('start',g.evaluate("L.slice(0,4)"),'lysok',g.evaluate("T.RT.lysok"),'sang starter',g.evaluate("!!T.PV"))
 g.evaluate("()=>{L.length=0;if(T.PV)pvx.click();T.preview(T.all().find(s=>s.title==='Menuett i G-dur'),1)}");g.wait_for_timeout(2500)
 print('lys i sang',g.evaluate("[L.filter(x=>(x[0]&240)==144&&[2,3].includes(x[0]&15)).length,L.filter(x=>x[0]===144).length,[...T.lit.keys()]]"));g.evaluate("pvx.click()");g.wait_for_timeout(100);print('slukket',g.evaluate("T.lit.size"))
 for v,w,h in(('fall',844,390),('road',844,390),('fall',390,800)):
  g=b.new_page(viewport={'width':w,'height':h});g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.evaluate("v=>{T.D.cfg.view=v;T.setBle(null);T.open(T.all().find(s=>s.title==='Glade jul'),{mode:'listen'});T.go()}",v);g.wait_for_timeout(2600);g.screenshot(path=f'v{v}{w}.png');g.evaluate("pback.click()")
 print(er)
