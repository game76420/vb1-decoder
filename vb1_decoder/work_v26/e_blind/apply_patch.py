#!/usr/bin/env python3
"""v26-E 修法套用: apply_patch.py <decoder.py>(基線=work_v26/e_blind/backup_v25_decoder.py)。
以同目錄 vb_decoder_v26_e.patch 套用並驗證逐位等於副本 vb1_decoder.py。"""
import hashlib, os, shutil, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
target=os.path.abspath(sys.argv[1])
with tempfile.TemporaryDirectory() as td:
    work=os.path.join(td,"vb1_decoder.py"); shutil.copyfile(target,work)
    r=subprocess.run(["patch","-p1","--batch","-i",os.path.join(HERE,"vb_decoder_v26_e.patch")],
                     cwd=td,capture_output=True,text=True)
    print(r.stdout,r.stderr)
    assert r.returncode==0
    got=hashlib.sha256(open(work,'rb').read()).hexdigest()
    want=hashlib.sha256(open(os.path.join(HERE,"vb1_decoder.py"),'rb').read()).hexdigest()
    assert got==want,(got,want)
    shutil.copyfile(work,target)
print("PATCH_REPRO_OK",target)
