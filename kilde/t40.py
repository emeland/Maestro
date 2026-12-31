from playwright.sync_api import sync_playwright as P
from PIL import Image
S="()=>{const s=T.P.steps[T.P.i];if(s&&!T.P.rwd&&T.P.pos>=s.t-.04)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
  for n,w,h in(('p',360,740),('l',844,390),('t',1280,800)):
    g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');I=[]
    for x in('listen','watch','remember','perform'):
      g.click('#nav [data-t=spill]');g.fill('#fq','den glade bonden');g.click('#songs .song .t');g.wait_for_timeout(150);g.click(f'#hx [data-v={x}]');g.click('#hv [data-v=ark]');g.click('#hl [data-v="0"]')
      if x=='listen':g.screenshot(path=f'c_{n}m.png');I.append(f'c_{n}m.png')
      if n=='l' and x=='listen':print('høyde',g.evaluate('psheet.scrollHeight-psheet.clientHeight'))
      print('lyser',g.evaluate("[...ha.children].map(b=>b.ariaPressed).join()"),end=' ')
      if x=='perform':g.click('#ha [data-v="1"]')
      g.click('#hgo')
      if x=='listen':g.wait_for_timeout(6000)
      else:
        for i in range(500):
          g.evaluate(S)
          if g.evaluate('T.P.i')>=14:break
          g.wait_for_timeout(20)
      if x=='remember':g.evaluate("()=>{T.key(40,80,1,'piano');T.key(40,0,0,'piano')}");g.wait_for_timeout(2200)
      g.wait_for_timeout(300);f=f'c_{n}_{x}.png';g.screenshot(path=f);I.append(f)
      print(n,x,g.evaluate("[T.P.paper,!!T.P.fri,T.P.mode,T.P.i,T.P.run,Math.round(T.AK.y),T.AK.pg,T.P.say?.[0]]"),end=' ')
      if x in('watch','perform'):
        g.evaluate("()=>{ptempo.value=ptempo.options?.[ptempo.options.length-1]?.value||150}")
        g.click('#plp');g.wait_for_timeout(200);l=g.evaluate('[T.P.loop,T.P.paper,!!T.P.fri]');g.click('#plp');g.wait_for_timeout(100);print('loop',l,g.evaluate('[T.P.loop,T.P.i,T.P.run]'),end=' ')
      print();g.click('#pback')
    g.evaluate("T.D.cfg.arkl.perform=undefined")
    # på et brett i reisen, og i en bosskamp
    g.evaluate("T.startPart(0,2)");g.wait_for_timeout(500);print('brett',g.evaluate('[T.P.paper,!!T.P.fri,T.P.mode]'))
    g.click('#pback') if g.is_visible('#pback') else 0
    print('bytt visning',g.evaluate("[T.vGet(),T.vSet('fall'),T.vGet(),T.D.cfg.view,T.D.cfg.ark]"))
    J=[Image.open(f).convert('RGB') for f in I];sc=1 if n=='p' else .6;J=[i.resize((int(i.width*sc),int(i.height*sc))) for i in J];c=5 if n=='p' else 2;W=Image.new('RGB',(c*(J[0].width+8),-(-len(J)//c)*(J[0].height+8)),'white')
    for k,i in enumerate(J):W.paste(i,((k%c)*(i.width+8),(k//c)*(i.height+8)))
    W.save(f'c_{n}.png');g.close()
  print(er[:5]);b.close()
