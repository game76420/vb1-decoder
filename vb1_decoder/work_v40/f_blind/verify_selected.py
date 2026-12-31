#!/usr/bin/env python3
"""複驗 selected: zip/exe hash+bytes、NE import 版本、fresh hash、archive ID 未用。"""
import hashlib,json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v40")); import backup_v39_decoder as D
inv=json.load(open(os.path.join(HERE,"existing_inventory.json")))
sel=json.load(open(os.path.join(HERE,"sources.json")))["selected"]
ok=True
for s in sel:
    exe=os.path.join(ROOT,s["exe_path"]); b=open(exe,"rb").read()
    h=hashlib.sha256(b).hexdigest(); v,rt=D.detect_vb_version_file(exe)
    zp=os.path.join(ROOT,s["zip_path"]) if s.get("zip_path") else None
    zb=open(zp,"rb").read() if zp and os.path.exists(zp) else b""
    checks=dict(exe_bytes=len(b)==s["exe_bytes"],exe_sha=h==s["exe_sha256"],
        fresh=h not in inv["hashes"],aid_unused=s["archive_id"] not in inv["archive_ids"],
        version=v==s["vb_version"],zip_bytes=len(zb)==s["zip_bytes"],
        zip_sha=hashlib.sha256(zb).hexdigest()==s["zip_sha256"])
    print(s["vb_version"],s["name"],s["archive_id"],rt,checks)
    if not all(checks.values()): ok=False
print("ALL OK" if ok else "FAIL",len(sel))
