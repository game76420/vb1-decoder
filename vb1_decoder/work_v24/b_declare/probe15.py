import importlib.util, struct, os, re
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
import json
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
r=[x for x in rows if x['name']=='ViaPrint'][0]
ne=D.NEFile(open(os.path.join(ROOT,r['rel']),'rb').read())
blob=None
for res in ne.resources:
 if res['type']=='RCDATA' and res['id']==2: blob=ne.resource_bytes(res)
print('blob',len(blob),'pool_start',r['declare_pool']['pool_start'])
end=r['declare_pool']['records'][-1]['off']
print(blob[end-20:end+400])
for m in re.finditer(rb'[ -~]{4,}',blob): print(m.start(),m.group()[:50])
