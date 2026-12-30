import collections,importlib.util,json,os,sys
from multiprocessing import Pool
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v22")); sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v21"))
from collect147 import plan147
import collect as C
DEC=None
def load(p):
 s=importlib.util.spec_from_file_location("dec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
 global DEC; DEC=load(p)
def one(item):
 name,rel,ver,grp=item; exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,C.RT[ver])
 try: r=DEC.analyze(exe,rt)
 except Exception as e: return dict(name=name,ver=ver,group=grp,error=repr(e))
 row=dict(name=name,rel=rel,ver=ver,group=grp)
 if ver==1:
  decls=[]
  for m in r.get("modules",[]): decls+=m.get("declares") or []
  row["declares"]=decls
 else:
  row["declares"]=r.get("declares") or []
  row["ext_descriptors"]=r.get("ext_descriptors") or []
  row["declare_pool"]=r.get("declare_pool")
 row["totals"]={k:v for k,v in (r.get("totals") or {}).items() if isinstance(v,(int,float,str))}
 return row
if __name__=='__main__':
 dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]
 items=[x for x in plan147() if x[2] in (2,3)]; print('items',len(items),flush=True)
 rows=[]
 with Pool(4,initializer=init,initargs=(dec,)) as p:
  for i,r in enumerate(p.imap_unordered(one,items)):
   rows.append(r); print(i+1,r['name'],flush=True)
 json.dump(rows,open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1,default=str)
 for ver in (1,2,3):
  ss=[x for x in rows if x['ver']==ver and 'error' not in x]
  print(ver,len(ss),'decl',sum(len(x['declares']) for x in ss),'ext',sum(len(x.get('ext_descriptors') or []) for x in ss),'errors',sum(1 for x in rows if x['ver']==ver and 'error' in x))
