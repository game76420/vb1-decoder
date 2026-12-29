#!/usr/bin/env python3
"""v22-E 驗證：專案匯出（主31抽3 + 盲測抽樣）回讀對照、散裝二進位
FRM 轉文字、格式掃描準確率。樣本只靜態分析不執行。
用法：python3 validate_export.py [--scan-only]
輸出：validation.json + stdout 摘要。"""
import hashlib
import json
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import vb1_decoder as D
import collect as C

RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}

EXPORT_CASES = [
    # (標籤, exe, 版本) 主31 各1 + 盲測抽樣（v20blind34 / blind_old）
    ("main31_VB1_rodent", "work_v3/orig/rodent.exe", 1),
    ("main31_VB2_Hangem", "work_v6/samples/vb2/hangem/HANGEM.EXE", 2),
    ("main31_VB3_Bogle", "work_v6/samples/vb3/bogle/BOGLE.EXE", 3),
    ("blind_VB1_CodeBreaker",
     "work_v20/d_blind/samples/CodeBreaker/extracted/CODEBRK.EXE", 1),
    ("blind_VB2_Nails",
     "work_v20/d_blind/samples/Nails/extracted/NAILS.EXE", 2),
    ("blind_VB3_WordsearchMania",
     "work_v20/d_blind/samples/WordsearchMania/extracted/WS.EXE", 3),
    ("blindold_VB2_PIM", "work_v11/blind/samples/win3_3dcal/extracted/PIM.EXE", 2),
    ("blindold_VB3_CalendarMaster",
     "work_v11/blind/samples/CALMAST_ZIP/extracted/CALMAST.EXE", 3),
]


def check_export(label, rel, ver):
    exe = os.path.join(ROOT, rel)
    report = D.analyze(exe, os.path.join(ROOT, RT[ver]))
    out = os.path.join(HERE, "exports", label)
    st = D.export_project(exe, report, out)
    # 回讀每個 FRM：Begin 數 = 表單+控制項；屬性行計數對照 stats
    frm_controls = frm_props = frm_comment_props = 0
    unclosed = 0
    for f in st["form_files"]:
        text = open(os.path.join(out, f["file"]), "rb").read() \
            .decode("latin1")
        parsed = D.parse_text_frm(text)
        frm_controls += parsed["controls"] - 1  # 扣表單本身
        frm_props += parsed["props_named"]
        frm_comment_props += parsed["props_comment"]
        unclosed += parsed["unclosed"]
    # FRX 參照 offset/長度在檔案範圍內
    frx_ok = True
    for e in st["frx_entries"]:
        path = os.path.join(out, e["frx"])
        if not os.path.isfile(path) or \
                e["offset"] + e["bytes"] > os.path.getsize(path):
            frx_ok = False
    # 專案檔列出的檔案都存在
    proj_text = open(os.path.join(out, st["project_file"]), "rb").read() \
        .decode("latin1")
    listed = [f["file"] for f in st["form_files"]] + \
        [b["file"] for b in st["bas_files"]]
    proj_ok = all(name in proj_text and
                  os.path.isfile(os.path.join(out, name))
                  for name in listed)
    result = {
        "label": label, "vb_version": ver,
        "forms": st["forms"], "bas": st["modules_bas"],
        "controls_stats": st["controls"],
        "controls_frm_reread": frm_controls,
        "controls_match": frm_controls == st["controls"],
        "parsed_props": st["parsed_props"],
        "exported_named": st["exported_named"],
        "exported_comment": st["exported_comment"],
        "lost_props": st["lost_props"],
        "prop_export_ratio": st["prop_export_ratio"],
        "prop_named_ratio": st["prop_named_ratio"],
        "inferred_lines": st["inferred_lines"],
        "inferred_prop_names": st["inferred_prop_names"],
        "frm_named_prop_lines_reread": frm_props,
        "frm_comment_prop_lines_reread": frm_comment_props,
        "unclosed_blocks": unclosed,
        "pictures": st["pictures"], "picture_bytes": st["picture_bytes"],
        "frx_refs_ok": frx_ok, "project_file_ok": proj_ok,
        "procs": f"{st['procs_exported']}/{st['procs']}",
        "declares": st["declares"],
        "declares_comment": st["declares_comment"],
        "generated_names": st["controls_generated_name"],
        "vbx_controls": st["controls_vbx"],
        "unknown_class": st["controls_unknown_class"],
    }
    print(label, json.dumps(result, ensure_ascii=False))
    return result


def cut_form_blob(exe_rel, ver):
    """由 exe 切出第一個表單 blob 當散裝二進位 FRM 測試檔（靜態）。"""
    data = open(os.path.join(ROOT, exe_rel), "rb").read()
    ne = D.NEFile(data)
    magic = {1: b"\x23\xcc", 2: b"\xff\xcc\x2b\x00",
             3: b"\xff\xcc\x2c\x00"}[ver]
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        if blob.startswith(magic) and len(blob) > 100:
            return blob
    return None


def check_loose_frm():
    out = []
    for label, rel, ver in EXPORT_CASES[:3]:
        blob = cut_form_blob(rel, ver)
        loose_dir = os.path.join(HERE, "loose_frm")
        os.makedirs(loose_dir, exist_ok=True)
        src = os.path.join(loose_dir, f"{label}.bin.frm")
        with open(src, "wb") as fh:
            fh.write(blob)
        dst = os.path.join(loose_dir, label + "_text")
        st = D.convert_binary_frm(blob, dst, label)
        text = open(os.path.join(dst, st["file"]), "rb").read() \
            .decode("latin1")
        parsed = D.parse_text_frm(text)
        result = {"label": label, "vb_version": ver,
                  "blob_bytes": len(blob), "file": st["file"],
                  "controls": st["controls"],
                  "controls_reread": parsed["controls"] - 1,
                  "parsed_props": st["parsed_props"],
                  "exported_named": st["exported_named"],
                  "exported_comment": st["exported_comment"],
                  "lost_props": st["lost_props"],
                  "generated_names": st["controls_generated_name"],
                  "unclosed": parsed["unclosed"]}
        print("loose", json.dumps(result, ensure_ascii=False))
        out.append(result)
    return out


def synthetic_upx_pe():
    """合成 UPX PE 表頭（僅掃描器特徵測試，非真 UPX 封裝檔，明標）。"""
    data = bytearray(1024)
    data[0:2] = b"MZ"
    struct.pack_into("<I", data, 0x3C, 0x80)
    data[0x80:0x84] = b"PE\x00\x00"
    struct.pack_into("<HH", data, 0x84, 0x14C, 2)      # machine, nsec
    struct.pack_into("<H", data, 0x94, 224)            # opt size
    struct.pack_into("<H", data, 0x98, 0x10B)          # PE32 magic
    sec = 0x98 + 224
    data[sec:sec + 4] = b"UPX0"
    data[sec + 40:sec + 44] = b"UPX1"
    data[512:516] = b"UPX!"
    return bytes(data)


def check_scan():
    cases = []  # (path, expected_version_or_None, expected_kind)
    plan = list(C.plan())
    d = json.load(open(os.path.join(
        ROOT, "work_v20/d_blind/sources.json"), encoding="utf-8"))
    plan += [(s["name"], s["exe_path"], s["vb_version"], "v20blind34")
             for s in d["selected"]]
    for name, rel, ver, grp in plan:
        cases.append((os.path.join(ROOT, rel), ver, grp))
    nonvb = ["work_v3/samples/_nonvb_checked/pipe/PIPE.EXE",
             "work_v3/samples/_nonvb_checked/stones/STONES.EXE",
             "work_v3/samples/_nonvb_checked/tutstomb/TUTSTOMB.EXE",
             "work_v3/samples/_nonvb_checked/wordzap/WORDZAP.EXE",
             "work_v16/blind_vb1/samples/go-figure/extracted/otvdm.exe",
             "work_v16/blind_vb1/samples/go-figure/extracted/libwine.dll"]
    for rel in nonvb:
        cases.append((os.path.join(ROOT, rel), None, "nonvb"))
    vbx = ["work_v6/samples/vb2/four-seasons/THREED.VBX",
           "work_v6/samples/vb2/double-match/MCI.VBX",
           "work_v6/samples/vb2/neural-ned/GRID.VBX"]
    for rel in vbx:
        cases.append((os.path.join(ROOT, rel), "VBX", "vbx"))
    runtimes = [("work_v3/orig/vbrun100.dll", 1),
                ("work_v6/runtime/VBRUN200.DLL", 2),
                ("work_v6/runtime/VBRUN300.DLL", 3)]
    for rel, ver in runtimes:
        cases.append((os.path.join(ROOT, rel), ("runtime", ver),
                      "runtime"))
    correct = wrong = 0
    errors = []
    by_group = {}
    for path, expected, grp in cases:
        if not os.path.isfile(path):
            errors.append({"path": path, "error": "missing"})
            continue
        scan = D.scan_format(path)
        if expected == "VBX":
            ok = scan["is_vbx"] and scan["is_dll"] \
                and scan["format"] == "NE"
        elif isinstance(expected, tuple):
            ok = scan["code_kind"] == "runtime-dll" \
                and scan["vb_version"] == expected[1]
        elif expected is None:
            ok = scan["vb_version"] is None
        else:
            ok = scan["vb_version"] == expected \
                and scan["code_kind"] == "p-code"
        by_group.setdefault(grp, [0, 0])
        by_group[grp][1] += 1
        if ok:
            correct += 1
            by_group[grp][0] += 1
        else:
            wrong += 1
            errors.append({"path": os.path.relpath(path, ROOT),
                           "expected": str(expected), "scan": scan})
    # 合成 UPX PE + 文字 FRM + 二進位 FRM 偵測
    upx_scan = D.scan_format_bytes(synthetic_upx_pe(), "synthetic.exe")
    text_frm = D.scan_format_bytes(
        b'VERSION 2.00\nBegin Form Form1\nEnd\n', "x.FRM")
    result = {"total": correct + wrong, "correct": correct,
              "wrong": wrong,
              "accuracy": round(correct / (correct + wrong), 4)
              if correct + wrong else None,
              "by_group": {k: f"{v[0]}/{v[1]}"
                           for k, v in sorted(by_group.items())},
              "errors": errors[:10],
              "synthetic_upx_pe": upx_scan,
              "text_frm": text_frm}
    print("scan", json.dumps(
        {k: result[k] for k in ("total", "correct", "wrong",
                                "accuracy", "by_group")},
        ensure_ascii=False))
    print("scan synthetic UPX:", upx_scan["format"], upx_scan["upx"],
          upx_scan["evidence"])
    return result


def main():
    scan_only = "--scan-only" in sys.argv
    out = {}
    if not scan_only:
        out["exports"] = [check_export(*c) for c in EXPORT_CASES]
        agg = {}
        for key in ("parsed_props", "exported_named",
                    "exported_comment", "lost_props", "controls_stats",
                    "pictures", "picture_bytes"):
            agg[key] = sum(e[key] for e in out["exports"])
        agg["prop_export_ratio"] = round(
            (agg["exported_named"] + agg["exported_comment"])
            / agg["parsed_props"], 4)
        agg["prop_named_ratio"] = round(
            agg["exported_named"] / agg["parsed_props"], 4)
        out["exports_agg"] = agg
        print("exports_agg", json.dumps(agg, ensure_ascii=False))
        out["loose_frm"] = check_loose_frm()
    out["scan"] = check_scan()
    with open(os.path.join(HERE, "validation.json"), "w",
              encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("validation.json written")


if __name__ == "__main__":
    main()
