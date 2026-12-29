import importlib.util, os, collections, json
ROOT=os.path.abspath("../..")
s=importlib.util.spec_from_file_location("d","../backup_v23_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
# candidate types (in-memory only)
add={("VBX:PicBtn",1):"u16",("VBX:PicBtn",3):"color",("VBX:PicBtn",4):"geom8",
 ("VBX:PicBtn",8):"u8",("VBX:PicBtn",9):"u8",("VBX:PicBtn",10):"u8",
 ("VBX:PicBtn",11):"str",("VBX:PicBtn",12):"font",("VBX:PicBtn",18):"u8",
 ("VBX:PicBtn",19):"pic",("VBX:PicBtn",20):"u16",("VBX:PicBtn",21):"u8",
 ("VBX:PicBtn",22):"str",("VBX:PicBtn",23):"pic",("VBX:PicBtn",24):"pic",
 ("VBX:PicBtn",25):"bool",
 ("HScrollBar",8):"u8",("VScrollBar",8):"u8",("HScrollBar",16):"u8",("VScrollBar",16):"u8",
 ("HScrollBar",17):"pic",("VScrollBar",17):"pic",("VScrollBar",19):"str",
 ("DirListBox",23):"u8",("DriveListBox",23):"u8",("DirListBox",25):"bool",
 ("DriveListBox",25):"bool",("FileListBox",30):"u8",("FileListBox",32):"bool"}
D._FP_PROP_TYPES.update(add)
cap=[]
orig=D._fp_appearance
def wrap(stream,cls):
    r=orig(stream,cls)
    cap.append((cls,r.get("parse_ok"),r.get("parse_error"),r.get("props")))
    return r
D._fp_appearance=wrap
r=D.analyze(os.path.join(ROOT,"work_v24/e_blind/samples/G630_INVMAZ10/extracted/INVMAZE.EXE"),os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
bad=[c for c in cap if not c[1]]
print("streams",len(cap),"parse_ok",len(cap)-len(bad),"bad",len(bad))
for cls,ok,err,props in bad: print("BAD",cls,err,props)
pic=[c for c in cap if c[0]=="VBX:PicBtn"]
print("PicBtn",len(pic),"ok",sum(c[1] for c in pic))
for cls,ok,err,props in pic[:5]: print(ok,err,{k:v for k,v in props.items()})
print("totals",r["totals"])
