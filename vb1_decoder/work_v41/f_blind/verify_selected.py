import hashlib,json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v41")); import backup_v40_decoder as D
inv=json.load(open(os.path.join(HERE,"existing_inventory.json")))
sel=json.load(open(os.path.join(HERE,"sources.json")))["selected"]
ok=True
for s in sel:
 p=os.path.join(ROOT,s["exe_path"]); b=open(p,"rb").read(); h=hashlib.sha256(b).hexdigest()
 v,rt=D.detect_vb_version_file(p)
 zp=os.path.join(ROOT,s["zip_path"]); zb=open(zp,"rb").read(); zh=hashlib.sha256(zb).hexdigest()
 good=(h==s["exe_sha256"] and zh==s["zip_sha256"] and v==s["vb_version"] and h not in inv["hashes"])
 ok&=good; print(s["name"],s["vb_version"],rt,len(b),h[:12],"OK" if good else "MISMATCH")
print("ALL OK" if ok else "FAIL",len(sel))
