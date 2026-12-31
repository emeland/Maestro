from playwright.sync_api import sync_playwright as P
with P() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append((e.stack or '')[:500]))
  U='http://localhost:8123/Maestro/';g.goto(U);g.wait_for_timeout(4000);g.reload();g.wait_for_timeout(2000);print('sw',g.evaluate("!!navigator.serviceWorker.controller"))
  g.evaluate("document.body.insertAdjacentHTML('beforeend','<form id=zz action=del method=post enctype=multipart/form-data><input type=file name=filer multiple id=zf></form>')")
  g.set_input_files('#zf',['/tmp/im/pakke.zip','/tmp/mass/Sang 1.mid','/tmp/mass/Sang 4.mid']);g.evaluate("document.querySelector('#zz').submit()");g.wait_for_timeout(5000)
  print(g.url,g.inner_text('#lseg').replace('\n',' '),g.inner_text('#mlist')[:300].replace('\n',' | '),er);g.screenshot(path='n6.png');b.close()
