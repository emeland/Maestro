import json,glob
T=json.load(open('tale/tekst.json'));by={v[1]:k for k,v in T.items()};out={};L=[]
import os
for f in sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime):
    try:d=json.load(open(f))
    except Exception:continue
    if 'media' not in d:continue
    link={g['generation_id']:g['download_url'] for g in d['generation_links']}
    for m in d['media']:
        k=by.get(m['prompt'])
        if not k:continue
        w=[x for x in m['words'] if x['type']=='word'];n=len(T[k][1].split(' '))
        out[k]=[T[k][0],T[k][1],round(m['duration_secs'],1),[round(x['start'],2) for x in w]]
        if len(w)!=n:print('ORD',k,len(w),n,[x['text'] for x in w][:60])
        L=[l for l in L if not l.startswith(k+' ')]+[k+' '+m['url']]
json.dump({k:out[k] for k in T if k in out},open('tale.json','w'),ensure_ascii=False,separators=(',',':'))
open('tale/kilder.txt','w').write('\n'.join(L)+'\n');print(len(out),'mangler',[k for k in T if k not in out],'sum',sum(v[2] for v in out.values()))
