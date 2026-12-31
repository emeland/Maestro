from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
  for n,w,h in(('p',360,740),('l',844,390),('t',1180,820)):
    g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.evaluate("()=>{T.D.best['Glade jul']={p:900,s:3};T.D.best['Für Elise']={p:400,s:2};T.D.fav={'Clair de lune':1};T.D.log=[{t:'Glade jul',a:90},{t:'Für Elise',a:80},{t:'Air',a:70},{t:'Neonlys',a:70}]}")
    g.click('#nav [data-t=spill]');g.wait_for_timeout(300);S=[];sh=lambda k:(g.screenshot(path=f'b_{n}{k}.png'),S.append(f'b_{n}{k}.png'))
    print('grupper',g.evaluate("[...document.querySelectorAll('.gr b')].map(x=>x.textContent+' '+x.nextSibling.textContent).join(' | ')")[:900]);sh(0)
    g.click('[data-gr="g:Bach"]');g.wait_for_timeout(500);sh(1);print('Bach',g.evaluate("[...document.querySelectorAll('.gs2 b')].map(x=>x.textContent+' '+x.nextSibling.textContent).join(' | ')"))
    g.click('[data-gr="g:Bach|Invensjoner"]');g.wait_for_timeout(400);sh(2);g.evaluate("scrollBy(0,900)");g.wait_for_timeout(200);g.click('[data-gr="g:Bach"]');g.wait_for_timeout(200);print('lukket, synlig',g.evaluate("document.querySelector('[data-gr=\"g:Bach\"]').getBoundingClientRect().top"))
    for k in('Grieg','Beethoven','Chopin','Schumann','Folkemusikk'):
      g.evaluate("k=>document.querySelector(`[data-gr=\"g:${k}\"]`).click()",k);print(k,g.evaluate("k=>[...document.querySelectorAll('[data-gr]')].filter(e=>e.dataset.gr.startsWith('g:'+k+'|')).map(x=>x.querySelector('b').textContent+' '+x.querySelector('small').textContent).join(' | ')",k));g.evaluate("k=>document.querySelector(`[data-gr=\"g:${k}\"]`).click()",k)
    g.evaluate('scrollTo(0,0)')
    for q in('elise','moonlight','dvorak','chopin','chopin vals','måneskin','bethoven','op 28 7','lett jul','griegg','tetris','beethoven sonate','nocturne','xyzzy','invensjon 4','menuett bach','sommerfugl','a'):
      g.fill('#fq',q);print(' ',q,'→',g.evaluate("[document.querySelector('#pcnt').textContent,...[...document.querySelectorAll('#songs .song b, #songs .gr b')].slice(0,5).map(x=>x.textContent)].join(' | ')"))
    g.fill('#fq','chopin vals');g.wait_for_timeout(100);sh(3);g.fill('#fq','')
    g.click('#lfb');g.wait_for_timeout(300);g.click('[data-lf="niv|Middels"]');g.click('[data-lf="gen|Klassisk"]');g.click('[data-lf="len|Under 45 sek"]');g.wait_for_timeout(200);sh(4);g.click('.lff .go');g.wait_for_timeout(300);print('filter',g.inner_text('#pcnt'),g.inner_text('#lfc').replace('\n',' '));sh(5)
    g.click('#lfc [data-off="len|Under 45 sek"]');print('uten lengde',g.inner_text('#pcnt'));g.click('#lgb');g.wait_for_timeout(200);g.click('[data-lg=niv]');g.wait_for_timeout(200);print('nivå',g.inner_text('#lgb'),g.locator('.gr').count())
    g.evaluate("()=>{for(const k in T.LF)T.LF[k].clear();T.D.cfg.lgr='niv';T.showS()}");g.evaluate("document.querySelector('[data-gr=\"g:Vanskelig\"]').click()");g.wait_for_timeout(400);print('Vanskelig',g.locator('.gs2').count());sh(6)
    t=g.evaluate("()=>{T.LO.o.clear();const r=[];for(const k of['komp','niv','gen','az','nei']){T.D.cfg.lgr=k;const a=performance.now();T.showS();document.body.offsetHeight;r.push(k+' '+Math.round(performance.now()-a))}return r}");print('ms',t,'bredde',g.evaluate('document.documentElement.scrollWidth'))
    g.evaluate("()=>{T.D.cfg.lgr='komp';T.showS()}");g.click('#lfc [data-on="st|Favoritter"]');print('fav',g.inner_text('#pcnt'));g.click('#songs .t[data-i] >> nth=0');g.wait_for_timeout(200);sh(7);g.click('#hfav');print('fav av',g.evaluate('JSON.stringify(T.D.fav)'));g.click('#pback');g.close()
    I=[Image.open(f).convert('RGB') for f in S];c=8 if n=='p' else 2;s=.7 if n!='p' else .8;I=[i.resize((int(i.width*s),int(i.height*s))) for i in I];W=Image.new('RGB',(c*(I[0].width+8),-(-len(I)//c)*(I[0].height+8)),'white')
    for k,i in enumerate(I):W.paste(i,((k%c)*(i.width+8),(k//c)*(i.height+8)))
    W.save(f'b_{n}.png')
  print(er);b.close()
