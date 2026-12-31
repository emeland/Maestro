from playwright.sync_api import sync_playwright as P
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page(viewport={'width':390,'height':780});g.on('pageerror',lambda e:er.append(str(e)))
  g.add_init_script("Element.prototype.requestFullscreen=()=>Promise.resolve();window.laast=0;try{screen.orientation.lock=()=>{window.laast++;return Promise.resolve()}}catch{}")
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
  for v in('ark','staff','fall'):
    g.set_viewport_size({'width':390,'height':780});g.click('#nav [data-t=spill]');g.fill('#fq','für elise');g.click('#songs .song .t');g.wait_for_timeout(200);g.click('#hx [data-v=listen]');g.click(f'#hv [data-v={v}]');g.click('#hgo');g.wait_for_timeout(1500)
    a=g.evaluate("[T.P.run,cv.clientWidth,cv.clientHeight]");g.set_viewport_size({'width':780,'height':390});g.wait_for_timeout(700);c=g.evaluate("[T.P.run,cv.clientWidth,cv.clientHeight,document.documentElement.scrollWidth]");g.screenshot(path=f'r_{v}.png');g.set_viewport_size({'width':390,'height':780});g.wait_for_timeout(500);print(v,a,c,g.evaluate("[T.P.run,cv.clientWidth]"),'låst',g.evaluate('laast'));g.click('#pback')
  print(er);b.close()
