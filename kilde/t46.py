from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
  b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:er.append(str(e)))
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
  g.set_input_files('#file','/tmp/im/band_sang.mid');g.wait_for_timeout(500);g.screenshot(path='n0.png');g.click('#shin [data-close]')
  g.click('#nav [data-t=spill]');g.click('[data-gr="g:Moderne"]');g.wait_for_timeout(500);g.screenshot(path='n1.png');print(g.evaluate("[...document.querySelectorAll('.gs2')].map(x=>x.innerText.replace('\\n',' '))"))
  g.fill('#fq','ballade');g.wait_for_timeout(200);g.screenshot(path='n2.png');g.fill('#fq','');g.click('#addfab');g.wait_for_timeout(300);g.screenshot(path='n3.png');g.click('#addsheet',position={'x':10,'y':10})
  g.evaluate("()=>{T.D.cfg.lgr='komp';T.showS();document.querySelector('[data-gr=\"g:Moderne\"]').click();scrollTo(0,350)}");g.wait_for_timeout(500);g.screenshot(path='n4.png')
  g.evaluate("scrollTo(0,99999)");g.wait_for_timeout(300);g.screenshot(path='n5.png')
  print('reiser',g.evaluate("T.TRK"),g.evaluate("T.CHAP.filter(c=>c[5]===T.TRK.length-1).map(c=>[c[0],...c[4]].join(' · '))"))
  for i in range(1,5):
    pass
  F=['n0','n1','n2','n3','n4','n5','m1','m2','m3','m4'];W=Image.new('RGB',(5*394,1604),'white')
  for i,f in enumerate(F):W.paste(Image.open(f+'.png'),(i%5*394,i//5*804))
  W.save('n.png');print(er);b.close()
