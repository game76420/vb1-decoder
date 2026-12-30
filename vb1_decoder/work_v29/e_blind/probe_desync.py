import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v28_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open('sources.json'))['selected']}
s=sel['CDPROW']; r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"))
print(r['totals'])
for mod in r.get('modules',[]):
    for p in mod.get('procs',[]) or []:
        if p.get('desync') or p.get('endproc_ok') is False:
            ins=p.get('instructions') or []
            print(mod.get('name'),p.get('name'),{k:v for k,v in p.items() if k not in ('instructions','pseudo')})
            for x in ins[-6:]: print('  ',hex(x['token']),x.get('mnemonic'),x.get('operands'))
