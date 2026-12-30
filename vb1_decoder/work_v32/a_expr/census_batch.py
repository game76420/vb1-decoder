import importlib.util, json, os, sys, collections
ROOT=os.path.abspath("../..")
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import collect as C
spec=importlib.util.spec_from_file_location("cd","census_decoder.py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
d=json.load(open(os.path.join(ROOT,"work_v31/quant_v31.json")))
want=set(sys.argv[1].split(","))
out=[]
for s in d['samples']:
    if s['name'] not in want: continue
    m._CENSUS.clear()
    try:
        r=m.analyze(os.path.join(ROOT,s['rel']), os.path.join(ROOT,C.RT[s['ver']]))
    except Exception as e:
        print(s['name'],"ERR",e,flush=True); continue
    print(s['name'],s['ver'],r['totals'].get('pseudo_restored'),r['totals'].get('pseudo_statements'),"census",len(m._CENSUS),flush=True)
    for c in m._CENSUS: c['sample']=s['name']; out.append(c)
    json.dump(out,open("census_batch.json","w"),ensure_ascii=False)
print("done",len(out))
