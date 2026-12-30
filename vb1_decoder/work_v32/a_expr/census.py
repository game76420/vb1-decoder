import importlib.util, json, os, sys, collections
ROOT=os.path.abspath("../..")
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import collect as C
spec=importlib.util.spec_from_file_location("cd","census_decoder.py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
d=json.load(open(os.path.join(ROOT,"work_v31/quant_v31.json")))
want=sys.argv[1].split(",")
out=[]
for s in d['samples']:
    if s['name'] not in want: continue
    m._CENSUS.clear()
    r=m.analyze(os.path.join(ROOT,s['rel']), os.path.join(ROOT,C.RT[s['ver']]))
    print(s['name'], r['totals'].get('pseudo_restored'), r['totals'].get('pseudo_statements'), "census",len(m._CENSUS))
    for c in m._CENSUS: c['sample']=s['name']; out.append(c)
json.dump(out,open("census_out.json","w"),ensure_ascii=False,indent=1)
cnt=collections.Counter()
for c in out:
    for r in c['reasons']: cnt[r]+=1
print(cnt)
