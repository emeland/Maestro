from playwright.sync_api import sync_playwright as P
import subprocess,time,os,shutil,json
shutil.rmtree('/tmp/ws',ignore_errors=True);os.makedirs('/tmp/ws');shutil.copytree('site','/tmp/ws/Maestro')
sv=subprocess.Popen(['python3','-m','http.server','8123','-d','/tmp/ws'],stderr=subprocess.DEVNULL);time.sleep(1)
U='http://localhost:8123/Maestro/#test'
try:
 with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':844,'height':390});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto(U);g.wait_for_selector('#home .hc');print('versjon',g.evaluate("T.WEB.v"))
  for i in range(40):
   if g.evaluate("T.offN")>=len(g.evaluate("Object.keys(T.WEB.f)")):break
   g.wait_for_timeout(500)
  print('lagret',g.evaluate("T.offN"))
  g.evaluate("T.tab('piano','om')");g.wait_for_timeout(200);g.screenshot(path='c1.png')
  g.evaluate("T.openTh('kvint')");g.wait_for_timeout(300);g.click('#talb');g.wait_for_timeout(2600);g.screenshot(path='c2.png');print('spiller',g.evaluate("[!!T.FTL,document.querySelector('.tale .nu')?.textContent,document.querySelectorAll('.tale .sagt').length]"))
  g.evaluate("T.openTh('akkord')");print('stoppet ved bytte',g.evaluate("!T.FTL"));g.click('#talb');g.wait_for_timeout(700);g.click('[data-x]');print('stoppet av eksempel',g.evaluate("!T.FTL"));g.click('#talb');g.wait_for_timeout(6900);print('ferdig',g.evaluate("[!T.FTL,talb.textContent]"))
  g.evaluate("T.D.g.coins=77;T.tab('hjem')")
  # uten nett
  sv.terminate();sv.wait();g.reload();g.wait_for_selector('#home .hc');print('uten nett',g.evaluate("[T.WEB.v,T.D.g.coins]"));print('lyd uten nett',g.evaluate("T.loadLyd('orgel').then(()=>T.SND.orgel?.n)"))
  # ny versjon
  i=open('/tmp/ws/Maestro/index.html').read();v=json.loads(i.split('id="web">')[1].split('</script>')[0])['v']
  for f in('index.html','sw.js'):
   q='/tmp/ws/Maestro/'+f;s=open(q).read().replace(v,'NY-2');open(q,'w').write(s)
  sv=subprocess.Popen(['python3','-m','http.server','8123','-d','/tmp/ws'],stderr=subprocess.DEVNULL);time.sleep(1)
  g.reload();g.wait_for_selector('#home .hc');g.wait_for_timeout(2500);print('før',g.evaluate("[T.WEB.v,!!T.upWait,upd.hidden]"));g.screenshot(path='c3.png')
  with g.expect_navigation():g.click('#updb')
  g.wait_for_selector('#home .hc');print('etter',g.evaluate("[T.WEB.v,!!T.upWait,T.D.g.coins]"),g.evaluate("caches.keys()"),g.evaluate("caches.open('maestro-data').then(c=>c.keys()).then(k=>k.length)"))
  print(er)
finally:sv.terminate()
