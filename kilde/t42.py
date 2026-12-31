from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);I=[]
  for w,h in((390,800),(844,390)):
    g=b.new_page(viewport={'width':w,'height':h});g.add_init_script("Element.prototype.requestFullscreen=()=>Promise.resolve()")
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.click('#nav [data-t=spill]');g.click('[data-gr="g:Schumann"]');g.wait_for_timeout(300);g.evaluate("document.querySelectorAll('.gs2 .gb')[0].click()");g.wait_for_timeout(300);g.evaluate("scrollBy(0,500)");g.wait_for_timeout(200)
    def s(n):
      f=f'h_{w}_{n}.png';g.screenshot(path=f);I.append(f);print(n,g.evaluate("[scrollY,getComputedStyle(document.querySelector('.gr.on')).position,document.querySelector('.gr.on').getBoundingClientRect().top,document.elementFromPoint(120,90)?.closest('[id],.gr')?.className+'/'+document.elementFromPoint(120,90)?.closest('[id]')?.id]"))
    s(0);g.locator('.gc .gc .song .t').nth(8).click();g.wait_for_timeout(400);s(1);g.click('#hx0');g.wait_for_timeout(400);s(2);g.click('#nav [data-t=hjem]') if g.locator('#nav [data-t=hjem]').count() else g.click('#nav button >> nth=0');g.wait_for_timeout(400);s(3);g.click('#nav [data-t=spill]');g.wait_for_timeout(300);g.locator('.glk').click();g.wait_for_timeout(300);print('lukket',g.evaluate("[document.querySelectorAll('.gr.on').length,document.querySelector('[data-gr=\"g:Schumann\"]').getBoundingClientRect().top]"));break
