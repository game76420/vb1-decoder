#!/usr/bin/env python3
import collections, pickle, sys
sys.path.insert(0, ".")
from overflow_v29 import text_w_twips, SINGLE, WRAP, BOX
rows = pickle.load(open(sys.argv[1], "rb"))
C = collections.Counter(); ex = []
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        for c in form["controls"]:
            m = c.get("missing") or ""
            if "空名槽" in m or "無控制項記錄" in m: continue
            cls = c.get("class_name") or ""
            if cls not in SINGLE | WRAP: continue
            cap = (c.get("caption") or "").replace("&", "")
            if not cap.strip(): continue
            geom = c.get("geometry_abs") or c.get("geometry")
            if not geom: continue
            app = c.get("appearance") or {}
            if app.get("visible") is False or c.get("outside_form_full"): continue
            fd = app.get("font") or app.get("font_default") or {}
            size = fd.get("size") or 8.25; bold = bool(fd.get("bold"))
            w, h = geom[2], geom[3]
            avail = w - (255 if cls in BOX else 90)
            tw = text_w_twips(cap, size, bold)
            ov = False; ratio = tw / max(avail, 1)
            if cls in SINGLE:
                ov = tw > avail
            else:
                lines = 1; cur = ""
                for word in cap.replace("\n", " \n ").split(" "):
                    if word == "\n": lines += 1; cur = ""; continue
                    trial = (cur + " " + word).strip()
                    if cur and text_w_twips(trial, size, bold) > w - 60:
                        lines += 1; cur = word
                    else: cur = trial
                ov = lines * size * 20 * 1.25 > h + 30
                ratio = lines * size * 20 * 1.25 / max(h, 1)
            if ov:
                C[(r["sample"], cls, fd.get("name"), size, bold, bool(app.get("font")))] += 1
                C[("ratio", cls, ">2" if ratio > 2 else "1.5-2" if ratio > 1.5 else "1.1-1.5" if ratio > 1.1 else "<=1.1")] += 1
                C[("align", cls, app.get("alignment"), app.get("alignment_default"))] += 1
                C[("autosize_wrap", cls, app.get("auto_size"), app.get("word_wrap"))] += 1
                if r["sample"] == "BioBase" and len(ex) < 20:
                    ex.append((form.get("name"), cls, c.get("name"), cap, geom, fd, round(ratio,2), app.get("alignment")))
for k, v in C.most_common(60): print(v, k)
print("BioBase examples:")
for e in ex: print(e)
