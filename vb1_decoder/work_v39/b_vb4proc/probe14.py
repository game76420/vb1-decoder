import sys, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
data=open('../../work_v38/personal_src/runtime/VB40016.DLL','rb').read()
ne=D.NEFile(data,'VB40016.DLL')
b=ne.segment_bytes(ne.segments[49])
for i in range(0,0x800,16):
    chunk=b[i:i+16]
    print(f"{i:05x} {chunk.hex(' '):47s} {''.join(chr(c) if 32<=c<127 else '.' for c in chunk)}")
