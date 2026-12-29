import os,sys,collections
sys.path.insert(0,'.'); import backup_v25_decoder as D
ROOT=os.path.abspath('../..')
cap=[]; orig=D._fp_appearance
def wrap(stream,cls):
 r=orig(stream,cls); cap.append((cls,r.get("parse_ok"),r.get("parse_error"),r.get("props"),stream.hex() if isinstance(stream,(bytes,bytearray)) else str(stream))); return r
D._fp_appearance=wrap
r=D.analyze(os.path.join(ROOT,"work_v26/e_blind/samples/G630_WINSHARK/extracted/WINSHARK.EXE"),os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
print("streams",len(cap),"ok",sum(c[1] for c in cap))
print(collections.Counter((c[0],c[1]) for c in cap))
for cls,ok,err,props,stream in cap:
 if not ok: print("BAD",cls,err,stream)
# existing type tables for alias candidates
for cls in ["VBX:MhCardDeck","VBX:MhThreed","VBX:MhInput","HScrollBar","VBX:MhCard","VBX:Threed","VBX:Input","VBX:HScroll"]:
 print(cls,sorted((pid,t) for (c,pid),t in D._FP_PROP_TYPES.items() if c==cls))
