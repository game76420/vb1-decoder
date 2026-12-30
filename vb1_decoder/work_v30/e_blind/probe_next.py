import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v29_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
name,target=sys.argv[1],sys.argv[2]; s=sel[name]
r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
nxt=collections.Counter(); prv=collections.Counter(); ctx={}
for mod in r.get('modules',[]):
 for p in mod.get('procs',[]) or []:
  ins=p.get('instructions') or []
  for i,x in enumerate(ins):
   if x.get('mnemonic')==target:
    n=ins[i+1].get('mnemonic') if i+1<len(ins) else 'END'; nxt[n]+=1
    prv[ins[i-1].get('mnemonic') if i else 'START']+=1
    ctx.setdefault(n,[ins[j].get('mnemonic') for j in range(max(0,i-4),min(len(ins),i+6))])
print('next',nxt.most_common(15)); print('prev',prv.most_common(10))
for k,v in nxt.most_common(8): print(k,ctx[k])
