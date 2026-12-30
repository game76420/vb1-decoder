#!/usr/bin/env python3
"""v30-C 量化彙總 -> quant_v30_c.json（只靜態分析樣本）。"""
import hashlib, importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
dec = importlib.util.module_from_spec(spec); spec.loader.exec_module(dec)

def agg(d, key):
    a = d[key]
    return {"ok": sum(v["ok"] for v in a.values()),
            "total": sum(v["total"] for v in a.values()),
            "kinds": len(a),
            "fails": {k: v for k, v in a.items() if v["ok"] < v["total"]}}

out = {}
for tag, fn in (("base151", "export_validate_v30_base.json"),
                ("fixed151", "export_validate_v30.json")):
    p = os.path.join(HERE, fn)
    if os.path.isfile(p):
        d = json.load(open(p))
        out[tag] = {
            "samples": d["summary"]["all"]["samples"],
            "summary_all": d["summary"]["all"],
            "by_vb": {k: d["summary"][k] for k in ("VB1", "VB2", "VB3")},
            "roundtrip": agg(d, "roundtrip_checks_agg"),
            "strict": agg(d, "strict_checks_agg"),
            "strict_errors": [
                {"group": s["group"], "name": s["name"], "error": e}
                for s in d["samples"] for e in s.get("strict_errors", [])],
            "vbx_prefix_stripped_total": sum(
                (s.get("export_stats") or {}).get(
                    "vbx_prefix_stripped") or 0 for s in d["samples"]),
        }

shrinker = []
for rel in ("work_v28/c_ide/samples/SHRINK16.DLL",
            "work_v29/e_blind/samples/win3_ChinSoli/extracted/CHINASOL.EXE",
            "work_v29/e_blind/samples/win3_ChinSoli/extracted/chsol.dll"):
    data = open(os.path.join(ROOT, rel), "rb").read()
    unpacked, info = dec.unpack_ne_packed(data)
    shrinker.append({
        "sample": rel, "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "unpacked_bytes": len(unpacked),
        "unpacked_sha256": hashlib.sha256(unpacked).hexdigest(),
        "resources_moved": info["resources_moved"],
        "deflate_segments": sum(
            1 for x in info["segments"]
            if x["method"] == "shrinker-deflate"),
        "stream_exact_all": all(
            x.get("stream_exact", True) for x in info["segments"]),
        "relocs": sum(x.get("relocs") or 0 for x in info["segments"]),
        "redetect": dec.detect_ne_packer(unpacked),
    })
out["shrinker_true_samples"] = shrinker

wl = open(os.path.join(
    ROOT, "work_v28/c_ide/samples/WINLITE.EXE"), "rb").read()
out["winlite"] = {
    "detect": dec.detect_ne_packer(wl)["name"],
    "unpackable": dec.detect_ne_packer(wl)["unpackable"],
    "layout": dec.winlite_layout(wl),
}
wf = open(os.path.join(
    ROOT, "work_v28/e_blind/samples/win3_winfit/extracted/winfit.dll"),
    "rb").read()
out["mslangload"] = {"detect": dec.detect_ne_packer(wf)["name"],
                     "packer": dec.detect_ne_packer(wf).get("packer")}
scan = json.load(open(os.path.join(HERE, "corpus_packer_scan.json")))
from collections import Counter
out["corpus_scan"] = {
    "unique_exe_dll": 2657, "ne": 2398, "hits": len(scan),
    "by_name_at_scan_time": dict(Counter(x[0] for x in scan)),
    "note": "winfit.dll 掃描時為推定 packer，v30 改判 MSLANGLOAD 非 packer",
}
out["ide_real_open_tested"] = False
json.dump(out, open(os.path.join(HERE, "quant_v30_c.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: (v if not isinstance(v, dict) else
                      {kk: vv for kk, vv in v.items()
                       if kk in ("samples", "roundtrip", "strict",
                                 "vbx_prefix_stripped_total")})
                  for k, v in out.items() if k in ("base151", "fixed151")},
                 ensure_ascii=False, indent=1))
print("shrinker", [(x["sample"].split("/")[-1], x["deflate_segments"],
                    x["resources_moved"], x["relocs"]) for x in shrinker])
