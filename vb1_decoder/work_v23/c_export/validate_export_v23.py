#!/usr/bin/env python3
"""v23-C 驗證：專案匯出往返（FRM 區塊/FRX 記錄/MAK-VBP 引用）量化。
樣本只靜態分析不執行。用法：
  python3 validate_export_v23.py [exports子目錄名] [--census]
輸出 validation_<名>.json + stdout 摘要。"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import vb1_decoder as D  # noqa: E402

RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
EXPORT_CASES = [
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

FRX_REF_RE = re.compile(
    r'^\s*([A-Za-z_][\w]*)\s*=\s*(?:"([^"]+\.frx)":([0-9A-Fa-f]+)'
    r'|([^\s"]+\.FRX):([0-9A-Fa-f]+))', re.M | re.I)


def census_frm(text):
    """註解保留屬性 (class,pid) 普查 + 字串異常。"""
    stack = []
    comments = collections.Counter()
    named = collections.Counter()
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"Begin\s+(\S+)\s+(\S+)$", line)
        if m:
            stack.append(m.group(1))
            continue
        if line == "End" and stack:
            stack.pop()
            continue
        cls = stack[-1] if stack else "?"
        m = re.search(r"\[(unresolved(?: prop id)?|runtime-only|lost"
                      r"|no-picture)\]"
                      r"\s+(?:prop_(\d+)(?:\s+\(([^)]+)\))?|(\w+))", line)
        if m and line.startswith("'"):
            comments[(cls, m.group(1), m.group(2) or m.group(4),
                      m.group(3) or "")] += 1
            continue
        m = re.match(r"([A-Za-z_][\w]*)\s*=", line)
        if m and not line.startswith("'"):
            named[(cls, m.group(1))] += 1
    return comments, named


def check_export(label, rel, ver, out_root):
    exe = os.path.join(ROOT, rel)
    report = D.analyze(exe, os.path.join(ROOT, RT[ver]))
    out = os.path.join(HERE, out_root, label)
    st = D.export_project(exe, report, out)
    # 往返解析（v23 新函式；基線無此函式時退回舊回讀）
    rt = None
    if hasattr(D, "parse_exported_project"):
        rt = D.parse_exported_project(out)
    frm_controls = unclosed = 0
    comments = collections.Counter()
    named = collections.Counter()
    frx_refs = []
    for f in st["form_files"]:
        text = open(os.path.join(out, f["file"]), "rb").read() \
            .decode("latin1")
        parsed = D.parse_text_frm(text)
        frm_controls += parsed["controls"] - 1
        unclosed += parsed["unclosed"]
        c, n = census_frm(text)
        comments.update(c)
        named.update(n)
        for m in FRX_REF_RE.finditer(text):
            frx_refs.append({"form": f["file"], "prop": m.group(1),
                             "frx": m.group(2) or m.group(4),
                             "offset": int(m.group(3) or m.group(5), 16),
                             "quoted": m.group(2) is not None})
    result = {
        "label": label, "vb_version": ver, "forms": st["forms"],
        "bas": st["modules_bas"], "controls": st["controls"],
        "controls_reread": frm_controls,
        "controls_match": frm_controls == st["controls"],
        "unclosed": unclosed,
        "parsed_props": st["parsed_props"],
        "exported_named": st["exported_named"],
        "exported_comment": st["exported_comment"],
        "lost_props": st["lost_props"],
        "prop_named_ratio": st["prop_named_ratio"],
        "inferred_prop_names": st["inferred_prop_names"],
        "pictures": st["pictures"], "picture_bytes": st["picture_bytes"],
        "frx_refs_in_frm": len(frx_refs),
        "frx_refs_quoted": sum(1 for r in frx_refs if r["quoted"]),
        "project_file": st["project_file"],
        "original_project_files": st.get("original_project_files"),
        "vbx_files": st.get("vbx_files"),
        "roundtrip": rt,
        "comment_census": [[list(k), v] for k, v in
                           comments.most_common()],
    }
    print(label, "named", st["exported_named"], "/", st["parsed_props"],
          "comment", st["exported_comment"], "lost", st["lost_props"],
          "pics", st["pictures"], "frx_refs", len(frx_refs),
          "rt", (rt or {}).get("consistency") if rt else None)
    return result


def main():
    out_root = sys.argv[1] if len(sys.argv) > 1 else "exports_v23"
    results = [check_export(*c, out_root) for c in EXPORT_CASES]
    agg = {}
    for k in ("parsed_props", "exported_named", "exported_comment",
              "lost_props", "controls", "pictures", "picture_bytes",
              "frx_refs_in_frm", "inferred_prop_names"):
        agg[k] = sum(r[k] for r in results)
    agg["prop_named_ratio"] = round(
        agg["exported_named"] / agg["parsed_props"], 4)
    agg["prop_export_ratio"] = round(
        (agg["exported_named"] + agg["exported_comment"])
        / agg["parsed_props"], 4)
    census = collections.Counter()
    for r in results:
        for k, v in r["comment_census"]:
            census[tuple(k)] += v
    out = {"exports": results, "agg": agg,
           "comment_census_total": [[list(k), v] for k, v in
                                    census.most_common()]}
    # 往返一致率彙總
    rt_tot = collections.Counter()
    for r in results:
        if r["roundtrip"]:
            for k, v in r["roundtrip"]["checks"].items():
                rt_tot[k + "_ok"] += v["ok"]
                rt_tot[k + "_total"] += v["total"]
    out["roundtrip_totals"] = dict(rt_tot)
    path = os.path.join(HERE, "validation_%s.json" % out_root)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("AGG", json.dumps(agg, ensure_ascii=False))
    print("RT", dict(rt_tot))
    print("comment census top40:")
    for k, v in census.most_common(40):
        print(" ", v, k)
    print("written", path)


if __name__ == "__main__":
    main()
