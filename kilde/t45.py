from playwright.sync_api import sync_playwright as P
import glob,os,shutil,random
from t44gen import *
os.makedirs('/tmp/mass/Pop/Sommer',exist_ok=True);os.makedirs('/tmp/mass/Rock',exist_ok=True)
M=glob.glob('/tmp/mut/**/*.mid*',recursive=True)
for i in range(1000):
  d=['/tmp/mass','/tmp/mass/Pop/Sommer','/tmp/mass/Rock'][i%3]
  t=f'{d}/Sang {i+1}.mid'
  if not os.path.exists(t):shutil.copy(M[i%len(M)],t)
open('/tmp/mass/bilde.jpg','wb').write(b'x');[open(f'/tmp/mass/feil{k}.mid','wb').write(b'MThd') for k in range(5)]
with P() as p:
  c=p.chromium.launch_persistent_context('/tmp/prof',viewport={'width':390,'height':800});er=[];g=c.new_page();on=lambda g:g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));on(g)
  U='file:///home/claude/piano/pianomester.html#test';g.goto(U);g.wait_for_selector('#home .hc');g.wait_for_timeout(500)
  g.evaluate("()=>{window.PR=[];new MutationObserver(()=>PR.push(document.querySelector('#ast').textContent)).observe(document.querySelector('#ast'),{childList:true});window.LT=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>LT=Math.max(LT,e.duration))).observe({entryTypes:['longtask']})}")
  g.set_input_files('#mfile','/tmp/mass');g.wait_for_function("T.D.songs.length>900",timeout=180000);g.wait_for_timeout(1500)
  print('framdrift',g.evaluate("[PR.length,PR.slice(1,3),PR.at(-2)]"),'lengste stopp',g.evaluate('Math.round(LT)'));print(g.inner_text('#shin')[:300]);g.screenshot(path='m1.png');g.click('#shin [data-close]')
  print(g.evaluate("[T.D.songs.length,document.querySelector('#lseg').innerText,[...document.querySelectorAll('#mlist .gr')].map(x=>x.innerText.replace(/\\n/g,' '))]"));g.screenshot(path='m2.png')
  sv="()=>{const a=performance.now();T.D.fav={x:1};document.querySelector('#hfav');const t=performance.now();T.save?.();return[Math.round(performance.now()-t),localStorage['pianoapp.v2'].length]}";print('lagring ms',g.evaluate(sv))
  n0=g.evaluate("T.D.songs[500].title+T.D.songs[500].n.length");g.reload();g.wait_for_selector('#home .hc');g.wait_for_function("T.D.songs.length>900",timeout=20000);print('etter omstart',g.evaluate("T.D.songs.length"),n0==g.evaluate("T.D.songs[500].title+T.D.songs[500].n.length"),er)
  g.click('#nav [data-t=spill]');g.click('#lseg button >> nth=1');g.wait_for_timeout(200);g.click('[data-gr="m:Rock"]');g.wait_for_timeout(300);g.screenshot(path='m3.png');g.fill('#mq','sang 77');g.wait_for_timeout(200);print('søk',g.locator('#mlist .song').count());g.screenshot(path='m4.png')
  g.click('#mlist .song .t >> nth=0');g.wait_for_timeout(500);print('åpnet',g.evaluate("T.P.base?.title||T.P.s?.title"));g.click('#pback');g.wait_for_timeout(300)
  if not g.is_visible('#mq'):g.click('#lseg button >> nth=1')
  g.fill('#mq','');g.wait_for_timeout(200)
  if not g.locator('[data-msl="Rock"]').count():g.click('[data-gr="m:Rock"]')
  g.click('[data-msl="Rock"]');g.click('[data-msl="Rock"]');g.wait_for_timeout(600);print('etter sletting',g.evaluate("T.D.songs.length"))
  g.reload();g.wait_for_selector('#home .hc');g.wait_for_timeout(1500);print('omstart 2',g.evaluate("T.D.songs.length"))
  # ny sang i stor samling + ned til liten samling
  g.set_input_files('#file','/tmp/im/band_sang.mid');g.wait_for_timeout(400);g.click('#vok');g.wait_for_timeout(800);g.reload();g.wait_for_timeout(1500);print('ny',g.evaluate("[T.D.songs.length,T.D.songs[0].title]"))
  g.evaluate("()=>{T.D.songs.splice(3);T.save()}");g.wait_for_timeout(300);g.reload();g.wait_for_timeout(1200);print('liten',g.evaluate("[T.D.songs.length,T.D.songs[2].n.length,localStorage['pianoapp.v2'].length,JSON.parse(localStorage['pianoapp.v2']).ext]"))
  print(er);c.close()
