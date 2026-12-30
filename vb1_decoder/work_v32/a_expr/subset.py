import importlib.util, json, os, sys, collections
ROOT=os.path.abspath("../..")
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import collect as C
dec=sys.argv[1]; want=set(sys.argv[2].split(","))
spec=importlib.util.spec_from_file_location("dec",dec); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
d=json.load(open("quant_before.json"))
for s in d['samples']:
    if s['name'] not in want: continue
    r=m.analyze(os.path.join(ROOT,s['rel']), os.path.join(ROOT,C.RT[s['ver']]))
    t=r['totals']; reasons=collections.Counter()
    for mod in r.get("modules",[]):
        ps=(mod.get("stats") or {}).get("pseudo") or {}
        for k,v in ps.items():
            if k.startswith("reason_"): reasons[k[7:]]+=v
    print(s['name'],s['ver'],f"{s['restored']}->{t.get('pseudo_restored')}/{t.get('pseudo_statements')}",
          "desync",t.get('desyncs'),flush=True)
    old=s.get('reasons',{})
    for k in sorted(set(old)|set(reasons)):
        if old.get(k,0)!=reasons.get(k,0): print("  ",k,old.get(k,0),"->",reasons.get(k,0),flush=True)
