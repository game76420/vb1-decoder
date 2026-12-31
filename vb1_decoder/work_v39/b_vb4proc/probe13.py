import sys, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
data=open('../../work_v38/personal_src/runtime/VB40016.DLL','rb').read()
ne=D.NEFile(data,'VB40016.DLL')
print('imports',ne.imported_modules,'resident',ne.resident_name)
for seg in ne.segments:
    b=ne.segment_bytes(seg)
    hits=[(hex(m.start()),m.group().decode()) for m in re.finditer(rb'[ -~]{4,}',b) if any(k in m.group() for k in [b'CommandButton',b'PictureBox',b'TextBox',b'Caption',b'Click',b'VB.Form',b'Menu'])]
    print(f"seg{seg['index']} len={seg['length']} flags={seg['flags']:#x} hits={hits[:40]}")
