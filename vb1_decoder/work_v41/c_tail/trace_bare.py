import importlib.util,os,sys,collections,json
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v19','b')); sys.path.insert(0,os.path.join(ROOT,'work_v40'))
import collect as C
from quant_v40 import plan353
src=open('vb1_decoder.py',encoding='utf-8').read()
src=src.replace("def _vb23_pseudo_proc(","_BARE=[]\ndef _vb23_pseudo_proc(",1)
anchor='''        if not records[pidx].get("_bare_reason"):
            reasons[reason_key] += 1'''
assert src.count(anchor)==1
src=src.replace(anchor,anchor+'''
        _BARE.append((proc_name,reason_key,records[pidx].get("_bare_reason"),list(records[pidx]["parts"])))''')
open('_trace_tmp.py','w',encoding='utf-8').write(src)
s=importlib.util.spec_from_file_location('dec','_trace_tmp.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
for name,rel,ver,grp in plan353():
 if name=='WINGEN':
  r=dec.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
  print(r['totals'].get('pseudo_restored'),r['totals'].get('pseudo_partial'))
  print(collections.Counter((x[1],x[2]) for x in dec._BARE))
  print(collections.Counter(x[0] for x in dec._BARE).most_common(15))
  for x in dec._BARE[:20]: print(x)
  json.dump(dec._BARE,open('bare_wingen.json','w'),ensure_ascii=False)
