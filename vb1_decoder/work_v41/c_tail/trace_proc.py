import importlib.util,os,sys
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v19','b')); sys.path.insert(0,os.path.join(ROOT,'work_v40'))
import collect as C
from quant_v40 import plan353
src=open('vb1_decoder.py',encoding='utf-8').read()
anchor="""        records.append({"parts": parts, "partial": partial,"""
assert src.count(anchor)==1
src=src.replace(anchor,"""        if proc_name=='GEDImpt_Proc21':
            print('STMT',parts,'partial',partial,'depth',len(stack),[i['mnemonic'] for i in stmt])
        records.append({"parts": parts, "partial": partial,""")
open('_trace_tmp.py','w',encoding='utf-8').write(src)
s=importlib.util.spec_from_file_location('dec','_trace_tmp.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
for name,rel,ver,grp in plan353():
 if name=='WINGEN':
  dec.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
