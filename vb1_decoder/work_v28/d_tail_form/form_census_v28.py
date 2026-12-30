#!/usr/bin/env python3
"""v28D 表單候選子帶普查（讀 v27 rows_after.pkl 92支）。只靜態讀快取。"""
import pickle, collections, json, os
rows=pickle.load(open("../../work_v27/d_tail_form/rows_after.pkl","rb"))
TEXT={"Label","CommandButton","CheckBox","OptionButton","Frame","TextBox","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox","VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"}
CAPONLY={"Label","CommandButton","CheckBox","OptionButton","Frame","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"}
def ph(c):
    m=c.get("missing") or ""; return "空名槽" in m or "無控制項記錄" in m
C=collections.Counter(); ex={}
def bump(k,detail=""):
    C[k]+=1; ex.setdefault(k,detail)
for r in rows:
    for f in r.get("forms") or []:
        for pic in f.get("pictures") or []:
            if pic.get("prop")==0x23 and pic.get("payload_present",True) and not pic.get("sentinel"):
                bump(f"form_icon_size={pic.get('width')}x{pic.get('height')} decode_ok={pic.get('decode_ok')} partial={pic.get('decode_partial')}",str(pic)[:200])
        for c in f.get("controls") or []:
            if ph(c): continue
            cls=c.get("class_name") or ""; app=c.get("appearance") or {}; conf=app.get("confidence") or {}
            geom=c.get("geometry")
            if cls in ("Menu","Timer","VBX:CommonDialog"): continue
            # z inferred subset
            ze=c.get("zorder_evidence") or {}
            if geom and ze.get("confidence")!="證實":
                bump(f"z_inferred visible={app.get('visible')} visconf={conf.get('visible')} outside={bool(c.get('outside_form_full'))} cls={cls}")
                if app.get("visible") is False: bump("z_inferred_invisible_total")
                if c.get("outside_form_full"): bump("z_inferred_outside_total")
                if app.get("visible") is False or c.get("outside_form_full"): bump("z_inferred_invis_or_outside")
            # font inferred
            if cls in TEXT and geom and not app.get("font"):
                cap=c.get("caption")
                bump(f"font_missing cls={cls} cap_empty={cap==''} cap_none={cap is None} vis={app.get('visible')} outside={bool(c.get('outside_form_full'))}")
                if cls in CAPONLY and cap=="": bump("font_missing_caponly_empty")
                if cls in CAPONLY and cap=="" and conf.get("font")=="預設推定": bump("font_missing_caponly_empty_default_inferred")
                if app.get("visible") is False: bump("font_missing_invisible")
            # border inferred approx: replicate roughly classes
            # color default paint
            if cls=="CommandButton" and geom:
                bump(f"cmdbutton back_src={app.get('back_color_source')} back_default={app.get('back_color_default')} vis={app.get('visible')} cap_empty={c.get('caption')==''} picture={bool(c.get('pictures'))}")
            # menu inferred
            for pic in c.get("pictures") or []:
                if pic.get("prop")==0x2B and pic.get("payload_present",True):
                    bump(f"dragicon cls={cls} size={pic.get('width')}x{pic.get('height')} ok={pic.get('decode_ok')}")
                if cls=="VBX:SSRibbon" and pic.get("payload_present",True) and not pic.get("sentinel"):
                    bump(f"ssribbon_pic size={pic.get('width')}x{pic.get('height')} geom={geom} ok={pic.get('decode_ok')} mode={c.get('picture_mode')}",str(c.get('picture_mode'))[:160])
        # menus
        for c in f.get("controls") or []:
            if c.get("class_name")!="Menu": continue
            me=c.get("menu_evidence") or {}; m=c.get("menu") or {}
            if me.get("confidence")!="證實":
                bump(f"menu_inferred level={c.get('menu_level')} cap={c.get('caption')!r} src={c.get('caption_source')} absent={m.get('caption_absent')} vis={m.get('visible')}/{m.get('visible_confidence')} en={m.get('enabled_confidence')} chk={m.get('checked_confidence')} sc={m.get('shortcut_confidence')}")
for k,v in C.most_common(120): print(v,k,ex.get(k,"")[:120])
json.dump(dict(C),open("form_census_v28.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
