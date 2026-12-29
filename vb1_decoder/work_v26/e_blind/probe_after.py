import json,os,sys,collections
sys.path.insert(0,'.'); import vb1_decoder as D
ROOT=os.path.abspath('../..')
sel={s['name']:s for s in json.load(open('sources.json'))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",3:"work_v6/runtime/VBRUN300.DLL"}
for name in ['DISKERS','GIFWEB','WINSHARK']:
 s=sel[name]; cap=[]; orig=D._fp_appearance
 def wrap(stream,cls):
  r=orig(stream,cls); cap.append((cls,r.get("parse_ok"),r.get("parse_error"))); return r
 D._fp_appearance=wrap
 r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
 D._fp_appearance=orig; t=r['totals']
 print(name,t.get('pseudo_restored'),'/',t.get('pseudo_statements'),'desync',t.get('desyncs'),'known',t.get('known'),'/',t.get('tokens'),'streams',len(cap),'ok',sum(c[1] for c in cap),[c for c in cap if not c[1]][:5])
