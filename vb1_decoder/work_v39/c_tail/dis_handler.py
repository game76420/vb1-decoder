#!/usr/bin/env python3
"""靜態反組譯 runtime handler（token=segment offset）。不執行樣本。"""
import importlib.util, os, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
s = importlib.util.spec_from_file_location("dec", os.path.join(os.path.dirname(__file__), "backup_v38_decoder.py"))
DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
RT = {1:"work_v3/orig/vbrun100.dll",2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
_cache = {}
def code(ver):
    if ver not in _cache:
        if ver==1:
            h = DEC.HandlerTable(open(os.path.join(ROOT, RT[ver]), "rb").read())
        else:
            h = DEC.Vb23Handler(open(os.path.join(ROOT, RT[ver]), "rb").read(), ver)
        _cache[ver] = h.code
    return _cache[ver]
def dis(ver, tok, n=96):
    c = code(ver)[tok:tok + n]
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(c); p = f.name
    out = subprocess.run(["objdump", "-D", "-b", "binary", "-m", "i8086",
                          "--adjust-vma=%d" % tok, p], capture_output=True, text=True).stdout
    os.unlink(p)
    return "\n".join(l for l in out.splitlines() if ":\t" in l)
if __name__ == "__main__":
    ver = int(sys.argv[1])
    for a in sys.argv[2:]:
        tok = int(a, 0)
        print(f"\n=== VB{ver} handler {tok:#06x} bytes {code(ver)[tok:tok+64].hex(' ')}")
        print(dis(ver, tok))
