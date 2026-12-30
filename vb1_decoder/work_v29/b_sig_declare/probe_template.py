#!/usr/bin/env python3
import importlib.util, os, sys, struct, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
sys.path.insert(0,os.path.join(ROOT,'work_v19','b'));sys.path.insert(0,os.path.join(ROOT,'work_v22'));sys.path.insert(0,os.path.join(ROOT,'work_v24'));sys.path.insert(0,os.path.join(ROOT,'work_v25','e_blind'))
import collect as C
from collect147 import plan147
from quant_v25 import plan206
spec=importlib.util.spec_from_file_location('dec',os.path.join(ROOT,'vb1_decoder.py'));DEC=importlib.util.module_from_spec(spec);spec.loader.exec_module(DEC)
plan={p[0]:p for p in plan206()+plan147()}
name=sys.argv[1]; p=plan[name]; exe=os.path.join(ROOT,p[1]); ver=p[2]
ne=DEC.NEFile(open(exe,'rb').read())
forms,project,blob,skipped=DEC._vb23_parse_forms(ne,ver)
tpls=DEC._vb28_heap_templates(blob)
r=DEC.analyze(exe,os.path.join(ROOT,C.RT[ver]))
print(name,ver,'blob',len(blob),'tpl keys', {k:[len(x) for x in v] for k,v in tpls.items()})
for mod in r['modules']:
    print('MOD',mod['name'],'seg',mod['segment'],'procs',len(mod['procs']))
    for pr in mod['procs']:
        sg=pr.get('signature') or {}; words=(pr.get('descriptor') or {}).get('words') or []
        if sg.get('types_proven') and sg.get('nparam_proven'): continue
        print(' ',pr['name'],'desc',pr.get('desc'),'w6',words[6] if len(words)>6 else None,'w7hi',(words[7]>>8) if len(words)>7 else None,'w10',words[10] if len(words)>10 else None,
              'sig',sg.get('kind'),sg.get('nparam'),[(x.get('type'),x.get('byref'),x.get('proven')) for x in sg.get('params',[])],'tile',sg.get('param_desc_tile'),'insns',len(pr['instructions']))
        print('   insns',[(i['mnemonic'],i['operands']) for i in pr['instructions'][:20]])
