import importlib.util, os, struct, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
# find NE class / analyze internals
print([x for x in dir(D) if 'NE' in x or 'global' in x.lower() or 'blob' in x.lower()][:50])
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
data=open(exe,'rb').read()
print('size',len(data))
# try locate analyze signature
import inspect
print(inspect.signature(D.analyze))
print([x for x in dir(D) if not x.startswith('__')][:100])
