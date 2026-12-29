import importlib.util, os, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
rt=os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL')
r=D.analyze(exe,rt)
print(r.keys())
for m in r.get('modules',[]):
    print(m.keys())
    break
# find pseudo lines with BitBlt / GetPrivateProfileString / sndPlaySound
cnt=0
for m in r.get('modules',[]):
    for p in m.get('procs',[]) or []:
        lines=p.get('pseudo') or p.get('lines') or []
        for i,l in enumerate(lines):
            s=str(l)
            if any(k in s for k in ('BitBlt','GetPrivateProfileString','sndPlaySound','MoveTo')):
                print(m.get('name'),p.get('name'),i,s[:300]); cnt+=1
                if cnt>25: raise SystemExit
print('cnt',cnt)
