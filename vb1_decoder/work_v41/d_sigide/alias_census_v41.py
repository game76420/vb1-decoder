#!/usr/bin/env python3
"""v41-D Declare Alias 新證據普查 (declare99 同分母, 靜態)。
A 池名非合法 VB 識別字 -> 原始碼必有 Alias (VB 名 != 池名) 證實層。
B 池名為 VB 保留字 -> 同上 (需 Alias 或括號? VB3 Declare 名不可為保留字)。
C alias_inferred 43 分布 + 與 A/B 重疊。
D NE import 名對照: 池名是否出現在同 exe NE imported names (匯出名佐證)。"""
import collections, importlib.util, json, os, re, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
sys.path.insert(0,os.path.join(ROOT,"work_v22"))
import collect as C
from collect147 import plan147
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p)
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(dec):
    global DEC; DEC=load(dec)
def one(item):
    name,rel,ver,grp=item
    try:
        r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    except Exception as e:
        return dict(name=name,error=repr(e))
    ne=r.get("ne") or {}
    return dict(name=name,rel=rel,ver=ver,
                declares=[{k:d.get(k) for k in
                           ("name","dll","alias_inferred_vb_name","alias_stored")}
                          for d in r.get("declares") or []],
                ne_keys=sorted(ne.keys()) if isinstance(ne,dict) else str(type(ne)),
                ne_imports=ne.get("imports") if isinstance(ne,dict) else None)
def main():
    dec=os.path.join(HERE,"vb1_decoder.py"); load(dec)
    items=[(p[0],p[1],p[2],p[3]) for p in plan147() if p[2] in (2,3)]
    # dedupe by rel like quant
    seen={}; 
    for it in items: seen[it[1]]=it
    items=[seen[k] for k in sorted(seen)]
    print("samples",len(items))
    with Pool(4,initializer=init,initargs=(dec,)) as pool:
        rows=pool.map(one,items)
    ok=[r for r in rows if "error" not in r]
    print("errors",[r["name"] for r in rows if "error" in r])
    decls=[(r["name"],d) for r in ok for d in r["declares"]]
    print("pool declares",len(decls))
    valid=re.compile(r'^[A-Za-z][A-Za-z0-9_]*$')
    bad=[(s,d) for s,d in decls if not valid.match(d["name"] or "")]
    print("A invalid VB ident:",len(bad),collections.Counter(d["name"] for s,d in bad))
    RES={'next','end','sub','function','type','dim','as','byval','byref','declare','lib','alias','string','integer','long','single','double','variant','object','currency','date','boolean','any','new','set','let','get','property','event','option','explicit','private','public','static','const','redim','preserve','select','case','for','do','loop','while','wend','if','then','else','elseif','goto','gosub','return','exit','call','print','open','close','input','output','append','random','binary','access','lock','seek','name','kill','mkdir','rmdir','chdir','timer','error','resume','step','to','in','is','like','mod','and','or','xor','not','eqv','imp','true','false','nothing','empty','null','me'}
    rn=[(s,d) for s,d in decls if (d["name"] or "").lower() in RES]
    print("B reserved-word pool names:",len(rn),collections.Counter(d["name"] for s,d in rn))
    alias=[(s,d) for s,d in decls if d.get("alias_inferred_vb_name")]
    print("C alias_inferred:",len(alias),
          collections.Counter((d["dll"],d["name"],d["alias_inferred_vb_name"]) for s,d in alias))
    print("C overlap A:",sum(1 for s,d in alias if not valid.match(d["name"])),
          "overlap B:",sum(1 for s,d in alias if d["name"].lower() in RES))
    print("ne_keys sample:",ok[0]["ne_keys"] if ok else None)
    print("ne_imports sample:",str(ok[0].get("ne_imports"))[:500] if ok else None)
    json.dump(dict(samples=len(ok),pool=len(decls),
                   invalid=[dict(sample=s,**d) for s,d in bad],
                   reserved=[dict(sample=s,**d) for s,d in rn],
                   alias_inferred=[dict(sample=s,**d) for s,d in alias],
                   ne_keys=ok[0]["ne_keys"] if ok else None),
              open(os.path.join(HERE,"alias_census_v41.json"),"w"),
              ensure_ascii=False,indent=1)
if __name__=="__main__":
    main()
