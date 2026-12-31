#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D 產出 patch_decoder.diff / patch_gui.diff 並驗證套用逐位元組。"""
import difflib, hashlib, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for name, out in (("vb1_decoder.py", "patch_decoder.diff"),
                  ("vb1_gui.py", "patch_gui.diff")):
    before = open(os.path.join(HERE, "pkg_before", name),
                  encoding="utf-8").read().splitlines(True)
    after = open(os.path.join(HERE, "pkg_after", name),
                 encoding="utf-8").read().splitlines(True)
    diff = difflib.unified_diff(before, after, f"a/{name}",
                                f"b/{name}")
    text = "".join(diff)
    open(os.path.join(HERE, out), "w", encoding="utf-8").write(text)
    print(out, len(text), hashlib.sha256(text.encode()).hexdigest())
# verify apply in temp dir
tmp = os.path.join(HERE, "verify_apply")
shutil.rmtree(tmp, ignore_errors=True)
os.makedirs(tmp)
for name, patch in (("vb1_decoder.py", "patch_decoder.diff"),
                    ("vb1_gui.py", "patch_gui.diff")):
    shutil.copy(os.path.join(HERE, "pkg_before", name),
                os.path.join(tmp, name))
    r = subprocess.run(["patch", "-p1", "--batch", "-i",
                        os.path.join(HERE, patch)],
                       cwd=tmp, capture_output=True, text=True)
    print(name, "patch rc", r.returncode, r.stdout.strip(),
          r.stderr.strip())
    a = open(os.path.join(tmp, name), "rb").read()
    b = open(os.path.join(HERE, "pkg_after", name), "rb").read()
    print(name, "identical", a == b, len(a), len(b),
          hashlib.sha256(b).hexdigest())
    if a != b or r.returncode:
        sys.exit(1)
print("verify ok")
