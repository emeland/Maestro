from playwright.sync_api import sync_playwright as P
import glob,json,os,io,zipfile
J=json.load(open('src/mt.json'));ref={s['f']:s for s in J if 'n' in s}
with P() as p:
  b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
  import base64
  rd="async([n,d])=>{const u=Uint8Array.from(atob(d),c=>c.charCodeAt(0));try{const r=await T.lesFil(n,u.buffer,false);return r.map(s=>{const c=T.check(s);return{t:c.title,by:c.by,b:c.bars.length,n:c.n.length,len:c.len,bpm:c.bpm,ts:c.ts,h:[c.n.filter(x=>!x[3]).length,c.n.filter(x=>x[3]).length],bad:c.n.filter(x=>!isFinite(x[0])||x[0]<0||x[1]<=0||x[0]>=c.len+.01).length}})}catch(e){return String(e)}}"
  r=lambda f:g.evaluate(rd,[os.path.basename(f),base64.b64encode(open(f,'rb').read()).decode()])
  out=[]
  for f in sorted(glob.glob('src/mt/scores/*.mxl')):
    x=r(f)
    if isinstance(x,str): print('FEIL',f,x);continue
    out.append((os.path.basename(f),x[0]))
  print(len(out),'mxl lest'); 
  for n,s in out:
    q=ref.get(n);print(n[:34].ljust(35),s['b'],s['n'],s['h'],s['bpm'],s['ts'],'BAD' if s['bad'] else '','' if not q else ('=' if len(q['bars'])==s['b'] else '≠')+' ref %d %d'%(len(q['bars']),len(q['n'])))
  ok=0
  for f in sorted(glob.glob('/tmp/mut/**/*.mid*',recursive=True)):
    x=r(f)
    if isinstance(x,str): print('FEIL',f,x)
    else:
      ok+=1;s=x[0]
      if s['bad'] or not s['h'][0] or not s['h'][1]: print('?',f[-40:],s)
  print(ok,'midi lest');print(er);b.close()
