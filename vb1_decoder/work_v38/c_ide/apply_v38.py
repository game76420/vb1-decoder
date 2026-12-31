#!/usr/bin/env python3
"""v38-C patch 套用驗證: patch_decoder.diff 套 backup_v37_decoder
-> 與 vb1_decoder.py byte-identical; patch_strict.diff 套
backup_strict_v37 -> 與 strict_checker_v38.py byte-identical。
用法: python3 apply_v38.py (在 c_ide 目錄)"""
import os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
verify = os.path.join(HERE, "verify")
os.makedirs(verify, exist_ok=True)
jobs = [("backup_v37_decoder.py", "patch_decoder.diff",
         "vb1_decoder.py"),
        ("backup_strict_v37.py", "patch_strict.diff",
         "strict_checker_v38.py")]
ok = True
for backup, patch, target in jobs:
    dst = os.path.join(verify, target)
    shutil.copy(os.path.join(HERE, backup), dst)
    r = subprocess.run(["patch", "-s", dst,
                        os.path.join(HERE, patch)],
                       capture_output=True, text=True)
    same = open(dst, "rb").read() == \
        open(os.path.join(HERE, target), "rb").read()
    print(target, "patch rc", r.returncode, "identical", same,
          r.stderr[:200])
    ok = ok and r.returncode == 0 and same
print("ALL OK" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
