import sys, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
data=open('../../work_v38/personal_src/runtime/VB40016.DLL','rb').read(); ne=D.NEFile(data,'VB40016')
b=ne.segment_bytes(ne.segments[49])
# event names at 0x21c..0x378
names=[]
pos=0x21c
while pos<0x380:
    if b[pos]==0: pos+=1; continue
    e=b.find(b'\x00',pos); names.append((pos,b[pos:e].decode())); pos=e+1
print(names)
# following u16 param types?
print('after names',b[0x378:0x3c0].hex(' '))
# descriptors: scan for u16 name offsets in seg50
for off,name in names:
    hits=[m.start() for m in re.finditer(struct.pack('<H',off),b)]
    print(name,hex(off),'refs',[hex(h) for h in hits[:20]])
