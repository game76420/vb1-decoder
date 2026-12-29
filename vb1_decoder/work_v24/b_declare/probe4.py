import importlib.util, os, re
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
# runtime path from collect
import sys; sys.path.insert(0,os.path.join(ROOT,"work_v19/b")); import collect as C
exe=os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE")
r=D.analyze(exe, os.path.join(ROOT,C.RT[3]))
for m in r['modules']:
    for name,lines in (m.get('pseudo_basic') or {}).items():
        for ln in lines:
            if 'ext_desc_' in ln or any(k in ln for k in ('BitBlt','MoveTo','GetPrivateProfile','sndPlaySound','waveOut','mciSend','ChooseColor','GlobalFree','CreatePen','Lstrcpy','GetOpenFileName')):
                print(m.get('name'),name,ln)
