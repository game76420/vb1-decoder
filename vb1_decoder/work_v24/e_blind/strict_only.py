import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import strict_checker
base=sys.argv[1]; rows=[]
for d in sorted(os.listdir(base)):
    r=strict_checker.check_project(os.path.join(base,d))
    rows.append((d,r["consistency"],r["checks"],r["errors"]))
    if r["consistency"]<1: print(d,r["consistency"],r["errors"][:4])
tot=collections.Counter(); ok=collections.Counter()
for _,_,checks,_ in rows:
    for k,c in checks.items(): tot[k]+=c["total"]; ok[k]+=c["ok"]
print("samples",len(rows),"strict1.0",sum(1 for r in rows if r[1]==1.0))
print("agg",sum(ok.values()),"/",sum(tot.values()),round(sum(ok.values())/sum(tot.values()),4))
print("fails",{k:(ok[k],tot[k]) for k in tot if ok[k]<tot[k]})
json.dump([{"dir":d,"consistency":c,"checks":ch,"errors":e} for d,c,ch,e in rows],
          open(sys.argv[2],"w"),ensure_ascii=False,indent=1)
