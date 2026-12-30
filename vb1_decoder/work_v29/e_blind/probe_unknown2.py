import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v28_decoder as D
D.VB3_OVERRIDE[0x363A]=4; D.VB3_OVERRIDE[0x689F]=4
D.VB3_SEMANTICS[0x363A]=('RUNTIME','DESC_REF_REGISTER（x）')
D.VB3_SEMANTICS[0x689F]=('CALL','ARG_FRAME_CALL_D（x）')
ROOT=os.path.abspath('../..')
sel={s['name']:s for s in json.load(open('sources.json'))['selected']}
s=sel['CDPROW']; r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"))
unk=collections.Counter(); ctx={}
for mod in r.get('modules',[]):
 for p in mod.get('procs',[]) or []:
  ins=p.get('instructions') or []
  for i,x in enumerate(ins):
   if x.get('mnemonic') is None:
    unk[x['token']]+=1
    ctx.setdefault(x['token'],[(hex(ins[j]['token']),ins[j].get('mnemonic'),ins[j].get('operands')) for j in range(max(0,i-3),min(len(ins),i+4))])
for k,v in unk.most_common(): print(hex(k),v,ctx[k])
