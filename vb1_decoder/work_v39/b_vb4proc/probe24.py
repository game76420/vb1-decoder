import sys, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
data=open('../../work_v38/personal_src/runtime/VB40016.DLL','rb').read(); ne=D.NEFile(data,'VB40016')
b=ne.segment_bytes(ne.segments[49])
def name_at(o):
    if o>=len(b): return '?'
    e=b.find(b'\x00',o); return b[o:e].decode('latin1')
# event descriptor name
def evname(desc):
    return name_at(struct.unpack_from('<H',b,desc)[0]) if 0x3a2<=desc<0x5a8 else hex(desc)
pos=0x5a8; idx=0
while pos<0x900:
    vals=[]
    while pos+2<=len(b):
        v=struct.unpack_from('<H',b,pos)[0]; pos+=2
        if v==0: break
        vals.append(v)
    print(idx,[evname(v) for v in vals])
    idx+=1
    if idx>30: break
