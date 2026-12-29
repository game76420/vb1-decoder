import os,pickle,sys,collections,json
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"work_v21")); sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import vb1_gui as gui
from collect126 import plan126
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
def one(item):
 name,rel,ver,grp=item; exe=os.path.join(ROOT,rel)
 try:
  rep=gui.decode_file(exe,os.path.join(ROOT,RT[ver])); forms=gui.form_preview_data(rep,exe)
 except Exception as e: return dict(sample=name,error=str(e),forms=[])
 out=[]
 for f in forms:
  for c in f['controls']:
   app=c.get('appearance') or {}; conf=app.get('confidence') or {}
   cls=c.get('class_name') or ''
   out.append(dict(sample=name,form=f.get('name'),name=c.get('name'),cls=cls,
     enabled=app.get('enabled'),visible=app.get('visible'),
     conf_e=conf.get('enabled'),conf_v=conf.get('visible'),
     parse_ok=app.get('parse_ok'),parse_error=app.get('parse_error'),
     props=app.get('props')))
 return dict(sample=name,ver=ver,controls=out)
if __name__=='__main__':
 with Pool(4) as p: import json as _j; bad=set(_j.load(open(os.path.join(ROOT,'work_v24/b_declare/ev_bad_samples.json')))); rows=p.map(one,[x for x in plan126() if x[0] in bad])
 json.dump(rows,open(sys.argv[1],'w'),ensure_ascii=False)
 vbx=[c for r in rows for c in r.get('controls',[]) if str(c['cls']).startswith('VBX:')]
 un=[c for c in vbx if c['conf_e']=='未解' or c['conf_v']=='未解']
 print('samples',len(rows),'errors',sum(1 for r in rows if r.get('error')),'vbx',len(vbx),'ev_unresolved',len(un))
 print(collections.Counter(c['cls'] for c in un).most_common())
 print(collections.Counter(c['parse_error'] for c in un).most_common(20))
