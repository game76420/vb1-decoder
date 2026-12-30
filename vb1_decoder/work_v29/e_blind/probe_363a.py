import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v28_decoder as D
D.VB3_OVERRIDE[0x363A]=4
D.VB3_SEMANTICS[0x363A]=('RUNTIME','DESC_REF_REGISTER（lods desc+word 存 e38 全域）')
D.VB3_OVERRIDE[0x689F]=4
D.VB3_SEMANTICS[0x689F]=('CALL','ARG_FRAME_CALL_D（pop[272] cx8 jmp684b）')
ROOT=os.path.abspath('../..')
sel={s['name']:s for s in json.load(open('sources.json'))['selected']}
s=sel['CDPROW']; r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"))
print(r['totals']['pseudo_restored'],r['totals']['pseudo_statements'],'desync',r['totals']['desyncs'])
for mod in r.get('modules',[]):
    for p in mod.get('procs',[]) or []:
        if p.get('name') in ('seg5_Proc3','seg6_Proc10'):
            print(mod.get('name'),p['name'],'endproc_ok',p.get('endproc_ok'),'tokens',p.get('token_count'))
            ins=p.get('instructions') or []
            for i,x in enumerate(ins):
                if x['token'] in (0x363A,0x689F):
                    for y in ins[max(0,i-4):i+8]: print('  ',hex(y['token']),y.get('mnemonic'),y.get('operands'))
            pl=p.get('pseudo') or mod.get('pseudo') or []
            print(' pseudo type',type(pl),len(pl) if hasattr(pl,'__len__') else '')
