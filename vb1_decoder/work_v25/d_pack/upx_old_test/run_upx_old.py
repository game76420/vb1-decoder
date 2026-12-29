# -*- coding: utf-8 -*-
"""UPX 2.03（自源碼建置，UCL 1.03）封裝自製 PE32 後，
解碼器靜態解包驗證。封裝檔不執行；對照 upx -d 參考輸出。"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
UPX = os.environ.get("UPX_BIN", os.path.join(D, "tools_upx_old", "upx-2.03-src", "src", "upx.out"))
spec = importlib.util.spec_from_file_location(
    "vb1_decoder", os.path.join(D, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(DEC)

rows = []
for base in ("nostd32.exe", "imp32.exe", "libnostd32.dll"):
    orig = open(os.path.join(HERE, base), "rb").read()
    for opt_name, opt in [("default", []), ("nrv2b", ["--nrv2b"]),
                          ("nrv2d", ["--nrv2d"]),
                          ("nrv2e", ["--nrv2e"]),
                          ("fast", ["-1"]), ("best", ["--best"])]:
        stem, ext = os.path.splitext(base)
        packed_name = f"{stem}_{os.environ.get('TAG','203')}_{opt_name}{ext}"
        packed_path = os.path.join(HERE, packed_name)
        shutil.copy(os.path.join(HERE, base), packed_path)
        r = subprocess.run([UPX, "-q", "-f"] + opt + [packed_path],
                           capture_output=True, text=True)
        row = {"base": base, "opt": opt_name,
               "pack_exit": r.returncode}
        if r.returncode != 0:
            row["error"] = (r.stdout + r.stderr)[-300:]
            rows.append(row)
            print(row)
            continue
        packed = open(packed_path, "rb").read()
        row["packed_bytes"] = len(packed)
        ph = DEC.find_upx_pack_header(packed)
        row["pack_header"] = {k: ph[k] for k in
                              ("version", "format", "method",
                               "filter") if k in ph} if ph else None
        try:
            out, info = DEC.unpack_upx_pe(packed)
            row["unpack_ok"] = True
            row["unpacked_bytes"] = len(out)
            row["same_size_as_orig"] = len(out) == len(orig)
            # upx -d 參考
            ref_path = packed_path.replace(ext, "_ref" + ext)
            shutil.copy(packed_path, ref_path)
            rr = subprocess.run([UPX, "-q", "-d", "-f", ref_path],
                                capture_output=True, text=True)
            if rr.returncode == 0:
                ref = open(ref_path, "rb").read()
                row["ref_bytes"] = len(ref)
                row["identical_to_upx_d"] = out == ref
                if out != ref:
                    diff = sum(1 for a, b in zip(out, ref) if a != b)
                    row["diff_bytes_vs_ref"] = diff + abs(
                        len(out) - len(ref))
            else:
                row["ref_error"] = (rr.stdout + rr.stderr)[-200:]
        except Exception as e:
            row["unpack_ok"] = False
            row["error"] = repr(e)
        rows.append(row)
        print(row)
json.dump(rows, open(os.path.join(HERE, "results_"+os.environ.get("TAG","203")+".json"), "w"),
          indent=1)
ok = sum(1 for r in rows if r.get("unpack_ok"))
print(f"UPX unpack {ok}/{len(rows)}")
