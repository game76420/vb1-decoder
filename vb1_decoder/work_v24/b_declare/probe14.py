import importlib.util, struct, os
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
rt=open(os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"),'rb').read()
h=D.Vb23Handler(rt,3)
ne=D.NEFile(open(os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE"),'rb').read())
for segidx in (4,):
 code=ne.segment_bytes(ne.segments[segidx-1])
 insns,desync=D._vb23_decode_segment(code,h,3)
 print('seg',segidx,'len',len(code),'insns',len(insns),'desync',desync)
 for ins in insns[:60]:
  print(ins['off'],hex(ins['token']),ins['mnemonic'],ins['operands'])
