import sys, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
data=open('../../work_v38/personal_src/runtime/VB40016.DLL','rb').read()
ne=D.NEFile(data,'VB40016.DLL')
for seg in ne.segments:
    b=ne.segment_bytes(seg)
    hits=[m.start() for m in re.finditer(rb'..\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S)]
    if hits: print('seg',seg['index'],'len',len(b),'guid hits',[hex(h) for h in hits[:60]],'count',len(hits))
    # relocs
    if seg['flags']&0x0100:
        p=seg['file_off']+seg['length']
        if p+2<=len(data):
            n=struct.unpack_from('<H',data,p)[0]
            if n<5000: print('  relocs',n)
