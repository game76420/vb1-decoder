import collections, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
SAMPLES = [
 ("QUOTEDAY", "work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY", "work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423", "work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516", "work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16", "work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40", "work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416", "work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416", "work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot", "work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16", "work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1", "work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
c = collections.Counter(); pidc = collections.Counter(); ex = {}
for name, rel in SAMPLES:
    rep = D.analyze(os.path.join(ROOT, rel))
    for f in rep["forms"]:
        c[("form_parse_ok", (f.get("appearance") or {}).get("parse_ok"))] += 1
        c[("form_font", f.get("font") is not None)] += 1
        c[("form_caption", f.get("caption") is not None)] += 1
        for ctl in f["control_records"]:
            cls = ctl.get("class_guess"); g = ctl.get("geometry")
            app = ctl.get("appearance") or {}
            c[("parse_ok", cls, app.get("parse_ok"))] += 1
            if not app.get("parse_ok"):
                ex.setdefault("parse_fail", (name, f.get("name"), cls, ctl.get("name"), app.get("error")))
            c[("parent", cls, ctl.get("parent_pos") is not None, ctl.get("depth"))] += 1
            c[("caption_none", cls, ctl.get("caption") is None)] += 1
            c[("font", cls, ctl.get("font") is not None)] += 1
            if g:
                c[("geom_sign", cls, g[2] > 0, g[3] > 0)] += 1
            else:
                c[("geom_none", cls)] += 1
            for pid in (app.get("props") or {}):
                pidc[(cls, pid)] += 1
for k, v in sorted(c.items(), key=lambda x: str(x[0])):
    print(v, k)
print("parse_fail ex", ex.get("parse_fail"))
print("pids by class")
bycls = collections.defaultdict(list)
for (cls, pid), v in pidc.items():
    bycls[cls].append((pid, v))
for cls in sorted(bycls, key=str):
    print(cls, sorted(bycls[cls], key=lambda x: int(x[0]) if str(x[0]).isdigit() else 999))
