#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""缺陷探針：逐支收集 parse_error / 幾何信心 / caption 來源 /
顏色信心 / desync 程序 / pseudo partial 標記（只靜態分析）。"""
import collections, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CODE = os.environ.get("CODE_DIR_OVERRIDE", ROOT)
sys.path.insert(0, CODE)
import vb1_decoder as D  # noqa: E402
import vb1_gui as G  # noqa: E402
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}


def probe(s):
    exe = os.path.join(ROOT, s["exe_path"])
    rep = D.analyze(exe, os.path.join(ROOT, RT[s["vb_version"]]))
    forms = G.form_preview_data(rep, exe)
    c = collections.Counter()
    examples = {}
    for f in forms:
        for ctl in f.get("controls") or []:
            cls = ctl.get("class_name") or "(none)"
            if "空名槽" in (ctl.get("missing") or ""):
                c["empty_slot"] += 1
                continue
            c["class:" + cls] += 1
            app = ctl.get("appearance") or {}
            if app.get("parse_error"):
                key = "parse_error:%s:%s" % (cls, app["parse_error"])
                c[key] += 1
                examples.setdefault(key, "%s/%s" % (f["name"],
                                                   ctl.get("name")))
            ev = (ctl.get("geometry_evidence") or {}).get("confidence")
            c["geom_conf:%s:%s" % (cls, ev)] += 1
            if not ctl.get("geometry") and cls != "Menu":
                key = "geometry_none:" + cls
                examples.setdefault(key, "%s/%s" % (f["name"],
                                                    ctl.get("name")))
            if ctl.get("caption_source"):
                c["caption_src:" + ctl["caption_source"]] += 1
            conf = app.get("confidence") or {}
            for field in ("back_color", "fore_color", "visible",
                          "enabled"):
                if conf.get(field):
                    c["conf:%s:%s:%s" % (cls, field, conf[field])] += 1
    desync = []
    partial_marks = collections.Counter()
    for m in rep.get("modules") or []:
        for p in m.get("procs") or []:
            if p.get("desync_off") is not None:
                desync.append({"module": m.get("name"),
                               "proc": p.get("name"),
                               "desync_off": p.get("desync_off"),
                               "code_len": p.get("code_len"),
                               "token_count": p.get("token_count")})
        for _pn, lines in (m.get("pseudo_basic") or {}).items():
            for ln in lines:
                for mk in re.findall(r"' partial @0x[0-9a-f]+；([^，']+)",
                                     ln):
                    partial_marks[mk] += 1
                if "unknown" in ln.lower() or "未解" in ln:
                    partial_marks["line_unknown_or_未解"] += 1
    return {"name": s["name"], "version": s["vb_version"],
            "category": s["category"], "totals": rep.get("totals"),
            "counters": dict(c), "examples": examples,
            "desync_procs": desync,
            "partial_marks": dict(partial_marks)}


if __name__ == "__main__":
    src = json.load(open(os.path.join(HERE, "sources.json")))["selected"]
    import multiprocessing as mp
    with mp.Pool(4) as pool:
        rows = pool.map(probe, src)
    agg = collections.Counter()
    for r in rows:
        agg.update(r["counters"])
    out = {"per_sample": rows,
           "aggregate_counters": dict(sorted(agg.items()))}
    fn = sys.argv[1] if len(sys.argv) > 1 else "probe_defects.json"
    json.dump(out, open(os.path.join(HERE, fn), "w"),
              ensure_ascii=False, indent=1)
    print("wrote", fn)
    for k, v in agg.most_common(400):
        if k.startswith(("parse_error", "geometry_none")):
            print(v, k)
