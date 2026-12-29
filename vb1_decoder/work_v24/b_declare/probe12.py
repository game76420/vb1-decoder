import importlib.util, struct, os, collections
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
ne=D.NEFile(open(os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE"),'rb').read())
seg3=ne.segment_bytes(ne.segments[2])
proc,ext=D._vb23_scan_seg3_records(seg3,3)
# proc w10 groups
g=collections.defaultdict(list)
for off,w in proc.items(): g[w[10]].append((off,w[12],w[18],w[2]))
for k in sorted(g)[:8]: print('proc group w10',k,sorted(g[k],key=lambda x:x[1])[:20])
print('ext by w10')
g2=collections.defaultdict(list)
for off,w in ext.items(): g2[w[10]].append((off,w[12],w[23],w[2],w[0]))
for k in sorted(g2): print(k,sorted(g2[k],key=lambda x:x[1]))
