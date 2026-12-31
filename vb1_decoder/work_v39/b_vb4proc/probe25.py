import sys, struct
sys.path.insert(0,'../..')
import vb1_decoder as D
data=open('../../work_v38/personal_src/runtime/VB40016.DLL','rb').read(); ne=D.NEFile(data,'VB40016')
for seg in ne.segments:
    b=ne.segment_bytes(seg)
    # runs of u16 in [0x3a2,0x5a8) step 14, length>=3, zero terminated
    runs=[]; i=0
    while i+2<=len(b):
        v=struct.unpack_from('<H',b,i)[0]
        if 0x3a2<=v<0x5a8 and (v-0x3a2)%14==0:
            j=i; vals=[]
            while j+2<=len(b):
                vv=struct.unpack_from('<H',b,j)[0]
                if 0x3a2<=vv<0x5a8 and (vv-0x3a2)%14==0: vals.append(vv); j+=2
                else: break
            if len(vals)>=3: runs.append((i,vals))
            i=j
        else: i+=2
    if runs:
        print('seg',seg['index'],'runs',[(hex(o),len(v)) for o,v in runs])
