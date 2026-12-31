from playwright.sync_api import sync_playwright as P
import zipfile,struct,os
def vl(n):
  o=[n&127];n>>=7
  while n:o.insert(0,n&127|128);n>>=7
  return bytes(o)
def trk(ev):
  d=b''.join(ev)+b'\x00\xff\x2f\x00';return b'MTrk'+struct.pack('>I',len(d))+d
def part(nm,ch,pg,notes,dur=480):
  e=[b'\0\xff\x03'+vl(len(nm))+nm.encode(),b'\0'+bytes([0xc0|ch,pg])]
  for c in notes:
    c=c if isinstance(c,list) else [c]
    for x in c:e.append(b'\0'+bytes([0x90|ch,x,90]))
    for i,x in enumerate(c):e.append((vl(dur) if i==0 else b'\0')+bytes([0x80|ch,x,0]))
  return trk(e)
band=b'MThd'+struct.pack('>IHHH',6,1,6,480)+trk([b'\0\xff\x51\x03\x07\xa1\x20',b'\0\xff\x58\x04\x04\x02\x18\x08'])+part('Lead vocal',0,53,[72,74,76,77]*8)+part('Bass',1,33,[36,36,41,43]*8)+part('Gitar',2,25,[[52,55,60],[53,57,60]]*16)+part('Strings',3,48,[[60,64,67]]*8,1920)+part('Drums',9,0,[36,38]*16)
os.makedirs('/tmp/im',exist_ok=True);open('/tmp/im/band_sang.mid','wb').write(band);open('/tmp/im/odelagt.mid','wb').write(band[:30]);open('/tmp/im/bok.pdf','wb').write(b'%PDF-1.4');open('/tmp/im/tull.txt','w').write('hei')
z=zipfile.ZipFile('/tmp/im/pakke.zip','w',zipfile.ZIP_DEFLATED);z.write('/tmp/im/band_sang.mid','mappe/Band i zip.mid');z.write('src/mt/scores/Canon_in_D_easy.mxl','Kanon.mxl');z.write('/tmp/im/tull.txt','les.txt');z.writestr('__MACOSX/._x.mid','x');z.close()
with P() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto('file:///home/claude/piano/pianomester.html#test');g.wait_for_selector('#home .hc')
  g.evaluate("()=>{window.TO=[];new MutationObserver(()=>{const t=document.querySelector('#toast');if(t&&t.textContent!==TO.at(-1))TO.push(t.textContent)}).observe(document.body,{subtree:true,childList:true,characterData:true})}")
  def st(k): g.wait_for_timeout(700);print(k,'| egne',g.evaluate("T.D.songs.map(s=>s.title+' ['+(s.by||'')+'] '+s.n.length)"),'| toast',g.evaluate("TO.splice(0)"))
  F=lambda *a:g.set_input_files('#file',['/tmp/im/'+x if '/' not in x else x for x in a])
  F('band_sang.mid');g.wait_for_timeout(500);g.screenshot(path='im1.png');print(g.evaluate("[...document.querySelectorAll('.vsp')].map(v=>v.querySelector('b').textContent+':'+v.querySelector('[aria-pressed=true]').textContent)"))
  g.click('#vhor');g.wait_for_timeout(600);print('hør',g.inner_text('#vhor'));g.click('.vsp:nth-of-type(3) [data-v="3"]');print(g.inner_text('#vhor'));g.click('#vok');st('band')
  g.screenshot(path='im2.png')
  F('band_sang.mid','pakke.zip','src/mt/scores/Canon_in_D.mxl','odelagt.mid','bok.pdf','tull.txt');st('mange')
  F('pakke.zip');st('igjen')
  F('bok.pdf');st('pdf');F('odelagt.mid');st('ødelagt')
  print(er);b.close()
