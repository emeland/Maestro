from playwright.sync_api import sync_playwright as P
import time
with P() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':390,'height':800});er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else 0)
    g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
    print(g.evaluate("""()=>{const A=T.all(),o=[];for(const s of A){const Z=s.ts[0]*4/s.ts[1];const e=[];
      if(!s.n.length)e.push('tom');if(s.bars[0]!==0)e.push('start '+s.bars[0]);const bad=s.bars.filter((x,i)=>i&&(x-s.bars[i-1]>Z*1.3+.01||x<=s.bars[i-1])).length;if(bad)e.push('rare takter '+bad);
      if(s.n.some(n=>n[2]<21||n[2]>108||n[1]<=0||n[0]<0))e.push('note');const l=s.n.filter(n=>n[3]).length/s.n.length;if(l<.05||l>.9)e.push('hender '+l.toFixed(2));if(e.length)o.push(s.title+': '+e.join(', '))}
      return {n:A.length,o,trk:T.TRK.map((t,i)=>t+':'+T.CHAP.filter(c=>c[5]===i).length+'/'+T.boards.filter(b=>T.CHAP[b.c][5]===i).length)}}"""))
    # enkel utgave for alle nye
    print('lett',g.evaluate("""()=>{let bad=[];const t=performance.now();for(const s of T.all())if(s.ny)for(const l of[1,2,3])try{const e=T.easy(s,l,false);if(!e.n.length)bad.push(s.title+l)}catch(x){bad.push(s.title+l+x)}return[bad.slice(0,9),Math.round(performance.now()-t)]}"""))
    g.click('[data-t=spill]');g.wait_for_timeout(700);g.screenshot(path='z1.png')
    print('tegn liste ms',g.evaluate("()=>{const t=performance.now();fq.value='a';fq.oninput();document.body.offsetHeight;return performance.now()-t}"))
    g.fill('#fq','Mutopia');g.fill('#fq','burg');g.wait_for_timeout(300);g.screenshot(path='z2.png')
    g.evaluate("trk.click()");g.wait_for_timeout(500);g.screenshot(path='z3.png')
    print(er[:6]);b.close()
