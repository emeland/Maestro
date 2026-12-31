from playwright.sync_api import sync_playwright as P
from PIL import Image
S="()=>{const s=T.P.steps[T.P.i];if(s&&!T.P.rwd&&T.P.pos>=s.t-.04)for(const m of s.need.keys()){T.key(m,80,1,'piano');T.key(m,0,0,'piano')}}"
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
  for W,H in((390,800),(844,390)):
    g=b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
    g.add_init_script("window.OS=[];const o=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){OS.push([Math.round(this.frequency.value),Math.round(performance.now())]);return o.call(this,t)};HTMLElement.prototype.requestFullscreen=async()=>{}")
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc');g.wait_for_timeout(500)
    def play(f,n=4000):
      for i in range(n):
        g.evaluate(S)
        if g.evaluate(f):return True
        g.wait_for_timeout(12)
      print('TIDSAVBRUDD',f)
    K=lambda m:g.evaluate(f"()=>{{T.key({m},80,1,'piano');T.key({m},0,0,'piano')}}")
    clk="OS.splice(0).filter(x=>x[0]===880||x[0]===1760).map((x,i,a)=>[x[0],i?x[1]-a[i-1][1]:0])"
    end="!document.querySelector('#pres').hidden"
    g.evaluate("()=>{T.D.g.lx={sitte:1,hand:1};T.startPart(0,1)}");g.wait_for_timeout(150)
    if not g.evaluate('T.P.run'):g.click('#pgo')
    g.wait_for_timeout(900);g.screenshot(path=f'r0{W}.png');feil=g.evaluate("T.P.bad");K(61);print(W,'feil under nedtelling',feil,g.evaluate("T.P.bad"));g.wait_for_function('T.P.pos>=T.P.cd',timeout=9000);print('klikk',g.evaluate(clk),g.evaluate('[T.P.mode,60/T.P.s.bpm*100/document.querySelector("#ptempo").value]'))
    play(end);K(60);print('for tidlig, står:',g.evaluate(end));g.wait_for_timeout(1000);g.screenshot(path=f'r1{W}.png');print(g.inner_text('#pres').replace('\n',' | '))
    a=g.evaluate('T.P.part.k');K(67);g.wait_for_timeout(200);print('G:',a,'->',g.evaluate('[T.P.part.i,T.P.part.k,T.P.run,T.P.mode,T.P.slow,T.P.bad]'));
    # stopp midt i og prøv fri sang i flow
    g.evaluate("()=>{T.D.cfg.ark=false;T.D.cfg.how={x:'perform',h:'b',l:'0'}}");g.click('#pback');g.wait_for_timeout(300)
    g.click('#nav [data-t=spill]');g.fill('#fq','lisa gikk');g.wait_for_timeout(300);g.click('#songs .song .t >> nth=0');g.wait_for_timeout(300);g.click('#hgo');play(end);g.wait_for_timeout(1000);g.screenshot(path=f'r2{W}.png');t=g.evaluate('T.P.s.title')
    K(72);g.wait_for_timeout(300);print('C:',t,g.evaluate('[T.P.s.title,T.P.run,T.P.i]'));g.evaluate('OS.splice(0)')
    # feil med vilje: tre forsøk, så klare det og se at farten øker gradvis
    for i in range(700):
      if g.evaluate('T.P.att>=4'):break
      g.wait_for_timeout(100)
    print('fart nå',g.evaluate('[T.P.att,T.P.slow]'));play('T.P.att===1');v=[]
    for i in range(12):
      v.append(round(g.evaluate('T.P.slow'),3));play(f'performance.now()>{g.evaluate("performance.now()")+500}')
    print('gradvis',v);play(end);g.wait_for_timeout(1000);K(67);g.wait_for_timeout(400);print('G neste sang',g.evaluate('[T.P.s.title,T.P.run,T.P.mode,history.length]'))
    g.close()
  I=[Image.open(f'r{i}390.png') for i in range(3)]+[Image.open(f'r{i}844.png') for i in range(3)];w=Image.new('RGB',(2050,1200),'white')
  for i in range(3):w.paste(I[i],(i*394,0));w.paste(I[3+i],(1190,i*396))
  w.save('r.png');print(er);b.close()
