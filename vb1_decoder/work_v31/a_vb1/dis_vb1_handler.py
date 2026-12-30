#!/usr/bin/env python3
"""靜態反組譯 VBRUN100 handler。用法 dis_vb1_handler.py tok..."""
import importlib.util, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "pkg_after_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
rt = os.path.join(ROOT, C.RT[1])
h = D.HandlerTable(open(rt, "rb").read())
code = h.code
print("runtime", rt, "code len", len(code))
for a in sys.argv[1:]:
    tok = int(a, 0)
    print(f"\n=== handler {tok:#06x} bytes {code[tok:tok+48].hex(' ')}")
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(code[tok:tok + 80]); p = f.name
    out = subprocess.run(["objdump", "-D", "-b", "binary", "-m", "i8086",
                          "--adjust-vma=%d" % tok, p],
                         capture_output=True, text=True).stdout
    os.unlink(p)
    print("\n".join(l for l in out.splitlines() if ":\t" in l))
