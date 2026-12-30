import os,sys,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import strict_checker_v29 as sc
base=sys.argv[1]; outj=sys.argv[2]
tot=collections.Counter(); okc=collections.Counter(); rows=[]
for proj in sorted(os.listdir(base)):
 d=os.path.join(base,proj)
 if not os.path.isdir(d): continue
 r=sc.check_project(d); rows.append({"project":proj,"consistency":r["consistency"],"errors":r["errors"]})
 for k,c in r["checks"].items(): tot[k]+=c["total"]; okc[k]+=c["ok"]
agg={k:{"ok":okc[k],"total":tot[k]} for k in sorted(tot)}
json.dump({"agg":agg,"kinds":len(agg),"ok":sum(okc.values()),"total":sum(tot.values()),"rows":rows},open(outj,"w"),ensure_ascii=False,indent=1)
print("strict",sum(okc.values()),"/",sum(tot.values()),len(agg),"kinds")
print("fails",{k:v for k,v in agg.items() if v["ok"]<v["total"]})
