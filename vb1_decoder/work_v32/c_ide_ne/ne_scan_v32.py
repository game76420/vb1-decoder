import collections,json,os,sys
sys.path.insert(0,'.'); import vb1_decoder as D
ROOT=os.path.abspath('../..')
# reuse plan from export_validate without running main
import importlib.util
spec=importlib.util.spec_from_file_location('ev','export_validate_v32.py')
# plan() needs collect126 import path setup inside; exec module (main guarded)
ev=importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
p=ev.plan(); print('plan',len(p))
cnt=collections.Counter(); examples={}
for name,rel,ver,grp in p:
 path=os.path.join(ROOT,rel)
 try: data=open(path,'rb').read()
 except Exception as e: cnt['read_error']+=1; continue
 det=D.detect_ne_packer(data)
 key=det['name'] if det else 'None（未偵測）'
 cnt[key]+=1; examples.setdefault(key,[]).append(name)
print(cnt)
for k,v in examples.items(): print(k,v[:10])
json.dump({'counts':dict(cnt),'examples':examples},open('ne_scan_v32.json','w'),ensure_ascii=False,indent=1)
