#!/usr/bin/env python3
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
C = collections.Counter(); EX = {}
def bump(k, ex=""):
    C[k] += 1; EX.setdefault(k, ex)
def ph(c):
    m = c.get("missing") or ""; return "空名槽" in m or "無控制項記錄" in m
BORDER_EXCLUDE = {"CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption"}
FIXED = {"CommandButton","Frame","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox","HScrollBar","VScrollBar"}
BEVEL = {"VBX:SSPanel":("bevel_outer","bevel_inner"),"VBX:SSCommand":("bevel_width","outline"),
 "VBX:SSRibbon":("bevel_width","outline"),"VBX:SSFrame":("shadow_style",),
 "VBX:Label3D":("border_state","border_thickness"),"VBX:VideoSoftElastic":("bevel_outer","bevel_inner")}
BSC = ("Label","TextBox","PictureBox","Image","Shape","Line","VBX:Grid","VBX:GRAPH","VBX:MMControl","VBX:ImageMan","VBX:vsPrinter","VBX:MDIChild","VBX:Mh3dLabel","VBX:MhInput")
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls = f["controls"]
        for c in ctls:
            if ph(c): continue
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}
            conf = app.get("confidence") or {}; geom = c.get("geometry")
            if cls == "Menu":
                me = c.get("menu_evidence") or {}
                bump(f"menu_all conf={me.get('confidence')} band={me.get('basis_band')} lvl={c.get('menu_level')}",
                     f"{r['sample']} {f.get('name')} {c.get('name')} cap={c.get('caption')!r} src={c.get('caption_source')} menu={c.get('menu')}")
                continue
            if cls in ("Timer","VBX:CommonDialog"): continue
            # border inferred replicate
            if cls not in BORDER_EXCLUDE and geom:
                bev = BEVEL.get(cls, ())
                bev_proven = bool(bev) and all(conf.get(x) in ("證實","預設證實") for x in bev)
                if cls in BSC and conf.get("border_style") in ("證實","預設證實"): pass
                elif bev_proven: pass
                elif cls in FIXED and app.get("fixed_chrome_proven"): pass
                else:
                    bump(f"border_inf cls={cls} bs={app.get('border_style')} bs_src={app.get('border_style_source')} bs_conf={conf.get('border_style')} parse_ok={app.get('parse_ok')} vis={app.get('visible')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')} props={sorted((app.get('props') or {}).keys())}")
            # geom inferred
            ge = c.get("geometry_evidence") or {}
            if ge.get("confidence") != "證實":
                bump(f"geom cls={cls} conf={ge.get('confidence')} basis={ge.get('basis')}",
                     f"{r['sample']} {f.get('name')} {c.get('name')} geom={geom} ev={ge}")
            # caption inferred
            if c.get("caption_confidence") not in ("證實","預設證實",None) or (c.get("caption") is not None and c.get("caption_source") and "partial" in str(c.get("caption_source"))):
                bump(f"caption cls={cls} src={c.get('caption_source')} conf={c.get('caption_confidence')}",
                     f"{r['sample']} {f.get('name')} {c.get('name')} cap={c.get('caption')!r}")
            # color palette approx: no stored/default used
            # pictures
            pics = c.get("pictures") or []
            first = next((p for p in pics if p.get("payload_present", True) and not p.get("sentinel")), None)
            for pic in pics:
                if not pic.get("payload_present", True) or pic.get("sentinel"): continue
                if pic.get("prop") == 0x2B:
                    bump(f"dragicon cls={cls} first={pic is first} size={pic.get('width')}x{pic.get('height')} geom={geom} vis={app.get('visible')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')}")
                elif cls == "VBX:SSRibbon":
                    bump(f"ssribbon size={pic.get('width')}x{pic.get('height')} geom={geom} mode={c.get('picture_mode')} vis={app.get('visible')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')}")
                elif pic is not first:
                    bump(f"pic_extra cls={cls} prop={pic.get('prop')} size={pic.get('width')}x{pic.get('height')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')}")
        for pic in f.get("pictures") or []:
            if pic.get("payload_present", True) and not pic.get("sentinel") and pic.get("prop") == 0x23:
                bump(f"form_icon size={pic.get('width')}x{pic.get('height')} partial={pic.get('decode_partial')} ok={pic.get('decode_ok')}",
                     f"{r['sample']} {f.get('name')}")
for k, v in C.most_common(140):
    print(v, k, "|", EX.get(k, "")[:220])
