# v28 B: ext w12 引數區塊內容探查（靜態，不執行樣本）
import importlib.util, os, struct, sys, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v22"));sys.path.insert(0,os.path.join(ROOT,"work_v19","b"));sys.path.insert(0,os.path.join(ROOT,"work_v21"))
from collect147 import plan147
import collect as C
s=importlib.util.spec_from_file_location("dec",os.path.join(ROOT,"work_v28/b_declare/base_v27_decoder.py"))
D=importlib.util.module_from_spec(s);s.loader.exec_module(D)

def templates(blob):
    out=[]
    if not blob: return out
    for o in range(len(blob)-8):
        md,size,c,d=struct.unpack_from("<4H",blob,o)
        if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob):
            out.append((o,md,size,blob[o+8:o+8+size]))
    return out

for name,rel,ver,grp in plan147():
    if name not in ("NEDWORLD","Spades27","NOISY","FS"): continue
    exe=os.path.join(ROOT,rel); data=open(exe,'rb').read(); ne=D.NEFile(data)
    forms,proj,blob,skip=D._vb23_parse_forms(ne,ver)
    pool=D._vb23_parse_declare_pool(blob)
    seg3=ne.segment_bytes(ne.segments[2])
    proc,ext=D._vb23_scan_seg3_records(seg3,ver)
    sym={};dll={}
    if pool:
        for r in pool["records"]:
            sy=90+r["off"]-pool["pool_start"];sym[sy]=r["name"]
            if r["is_dll"]: dll[sy]=r["name"]
    print("==",name,ver,"blob",len(blob or b""),"pool",pool and pool["pool_start"],"ext",len(ext))
    tpls=templates(blob)
    print("templates",[(o,md,sz) for o,md,sz,_ in tpls][:20])
    # seg3 dump around ext? w12 offsets small; try interpretations:
    # A) blob[w12:] B) template image[w12:] matching md=w10? C) seg3[w12:]
    bymod=collections.defaultdict(list)
    for off,w in ext.items(): bymod[w[10]].append((w[12],off,w))
    for md,items in sorted(bymod.items()):
        items.sort()
        print(f"-- module w10={md} ext={len(items)}")
        tpl=[t for t in tpls if t[1]==md]
        print("   tpl match md:",[(o,sz) for o,_,sz,_ in tpl])
        for i,(w12,off,w) in enumerate(items[:8]):
            nxt=items[i+1][0] if i+1<len(items) else w12+64
            print(f"  {sym.get(w[23])} dll={dll.get(w[20])} desc={off} w12={w12} w13={w[13]} w6={w[6]:#x} size={nxt-w12}")
            print("    words ext:",[hex(x) for x in w])
            if blob: print("    blob[w12:]:",blob[w12:nxt].hex(' '),repr(blob[w12:nxt]))
            for o,_,sz,img in tpl[:1]:
                print("    tplimg[w12:]:",img[w12:nxt].hex(' '),repr(img[w12:nxt]))
            print("    seg3[w12:]:",seg3[w12:nxt].hex(' '))
