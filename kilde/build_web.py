# lager nettutgaven i en mappe: python3 build_web.py MAPPE
import re,sys,os,json,base64,hashlib,shutil,glob
D=sys.argv[1];s=open('pianomester.html').read();os.makedirs(D+'/data',exist_ok=True)
for f in glob.glob(D+'/data/*'):os.remove(f)
a,b=s.index('<!--data-->'),s.index('<!--/data-->');blk=s[a:b];F={}
def put(k,ext,b_):
    n=f"data/{k}-{hashlib.sha256(b_).hexdigest()[:10]}.{ext}";open(D+'/'+n,'wb').write(b_);F[k]=n
for k,t in re.findall(r'<script type="text/plain" id="(ly-\w+)">([^<]*)</script>',blk):put(k,'bin',base64.b64decode(t))
put('bp','js',open('bp.js','rb').read())
for p in sorted(glob.glob('bilder/*.webp')):put('le-'+os.path.basename(p)[:-5],'webp',open(p,'rb').read())
T=json.load(open('tale.json'));N=0
for k in T:
    p=f'{D}/tale/{k}.mp3'
    if os.path.exists(p):F['ta-'+k]=f"tale/{k}.mp3?"+hashlib.sha256(open(p,'rb').read()).hexdigest()[:8];N+=1
    else:F['ta-'+k]=f"tale/{k}.mp3"
head='<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="ikon-192.png"><link rel="apple-touch-icon" href="ikon-180.png">'
import datetime
sw=open('web/sw.js').read()
h=s[:a]+s[b+len('<!--/data-->'):]
h=h.replace('<style>',head+'<style>',1)
ver=datetime.datetime.now().strftime('%Y.%m.%d')+'-'+hashlib.sha256((h+json.dumps(F)+sw).encode()).hexdigest()[:6]
h=h.replace('<script type="text/plain" id="libdata">','<script type="application/json" id="web">'+json.dumps({'v':ver,'f':F})+'</script>\n<script type="text/plain" id="libdata">',1)
open(D+'/index.html','w').write(h)
open(D+'/sw.js','w').write(sw.replace('__V__',ver).replace('__FILES__',json.dumps(list(F.values()))).replace('__COREF__',json.dumps([F['ly-flygel']])))
json.dump({'id':'./','name':'Maestro','short_name':'Maestro','description':'Lær piano med fallende noter, øvelser og pianoskole','lang':'nb','start_url':'./','scope':'./','display':'standalone','orientation':'any','background_color':'#0c1225','theme_color':'#0c1225','categories':['education','music'],'share_target':{'action':'./del','method':'POST','enctype':'multipart/form-data','params':{'files':[{'name':'filer','accept':['audio/midi','audio/mid','audio/x-midi','.mid','.midi','.kar','application/vnd.recordare.musicxml','application/vnd.recordare.musicxml+xml','application/xml','text/xml','.musicxml','.mxl','application/zip','.zip','application/octet-stream']}]}},'file_handlers':[{'action':'./','accept':{'audio/midi':['.mid','.midi','.kar'],'application/vnd.recordare.musicxml+xml':['.musicxml'],'application/vnd.recordare.musicxml':['.mxl']}}],'icons':[{'src':'ikon-192.png','sizes':'192x192','type':'image/png'},{'src':'ikon-512.png','sizes':'512x512','type':'image/png'},{'src':'ikon-maske.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},open(D+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(D+'/.nojekyll','w').close()
for f in('ikon-192.png','ikon-512.png','ikon-maske.png','ikon-180.png'):shutil.copy('web/'+f,D)
print(ver,len(h)//1000,'kB',N,'stemmer',sum(os.path.getsize(f) for f in glob.glob(D+'/data/*'))//1000000,'MB')
