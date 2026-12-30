import collections,struct,sys
sys.path.insert(0,'.'); import vb1_decoder as D
data=open('../../work_v31/c_ide_ne/samples/WINLITE.EXE','rb').read()
ne=D._ne_parse(data); lay=D.winlite_layout(data)
streams={}
for seg,info in zip(ne['segments'],lay['segments']):
 streams[seg['index']]=data[seg['offset']:seg['offset']+info['stream_end_inferred']]
for idx in (2,3):
 s=streams[idx]; print(f"\nseg{idx} head {s[:64].hex(' ')}")
 for par in (0,1):
  c=collections.Counter(s[par::2]); print(f" parity{par} top",c.most_common(6),"zero",c[0])
 # u16 LE value distribution
 w=collections.Counter(struct.unpack('<%dH'%(len(s)//2),s[:len(s)//2*2]))
 print(" u16 top",[(hex(k),v) for k,v in w.most_common(8)],"distinct words",len(w))
s=streams[3]
print("\nseg3 around 5500:",s[5480:5620].hex(' '))
print("seg3 tail:",s[-120:].hex(' '))
# region entropy by 512B blocks seg2/seg3
import math
for idx in (2,3):
 s=streams[idx]; print(f"seg{idx} block entropy",[round(-sum(v/len(b)*math.log2(v/len(b)) for v in collections.Counter(b).values()),2) for b in (s[i:i+1024] for i in range(0,len(s),1024))])
