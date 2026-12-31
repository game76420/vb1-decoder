import collections, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0, os.path.join(HERE, sys.argv[1] if len(sys.argv)>1 else "pkg_before"))
import vb1_decoder as D, vb1_gui as G
exec(open(os.path.join(HERE,"measure_vb4_v40.py")).read().split("CAP=")[0].split("SAMPLES=")[1].join(["SAMPLES=",""]) if False else "")
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
keys=collections.Counter(); appkeys=collections.Counter(); cls=collections.Counter()
formkeys=collections.Counter(); prev=collections.Counter(); examples={}
for name,rel in SAMPLES:
    exe=os.path.join(ROOT,rel); rep=D.analyze(exe)
    try:
        forms=G.form_preview_data(rep, exe)
    except Exception as e:
        forms=[]; prev["preview_error:"+repr(e)[:80]]+=1
    prev["preview_forms"]+=len(forms)
    for pf in forms:
        prev["preview_controls"]+=len(pf.get("controls") or [])
        for c in pf.get("controls") or []:
            for k in ("geometry","caption","back_color","fore_color","font","border_style","pictures","visible"):
                if c.get(k) not in (None,"",[]): prev["prev_"+k]+=1
    for f in rep["forms"]:
        formkeys.update(f.keys())
        for c in f["control_records"]:
            keys.update(c.keys()); cls[c.get("class_guess")]+=1
            app=c.get("appearance") or {}
            if isinstance(app,dict): appkeys.update(app.keys())
            for k in ("appearance","font","pictures","back_color","fore_color","border_style"):
                if c.get(k) not in (None,"",[],{}) and k not in examples:
                    examples[k]=(name,c.get("class_guess"),repr(c.get(k))[:300])
print("classes",cls.most_common())
print("ctl keys",keys.most_common())
print("form keys",formkeys.most_common())
print("appearance keys",appkeys.most_common(30))
print("preview",prev.most_common())
for k,v in examples.items(): print("EX",k,v)
