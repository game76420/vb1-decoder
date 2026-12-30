#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D 合成測試 (pkg_after)。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_gui as gui
import vb1_decoder as dec
PASS = FAIL = 0

def chk(name, cond, extra=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS", name)
    else:
        FAIL += 1
        print("FAIL", name, extra)

for mod, tag in ((gui, "gui"), (dec, "decoder")):
    # Data 類別碼 0x25 真串流 (Infothek Datacontrol)
    s = bytes.fromhex(
        "25ff020c124a0104080e010700120013001600170018001904"
        "446174611b0000ff0800000000192800000000000000000000")
    info = mod._fp_parse_control_stream(s, [0, 0, 9000, 6000])
    chk(f"{tag} Data class", info["class_name"] == "Data", info["class_name"])
    chk(f"{tag} Data geom proven",
        info["geometry"] == [4620, 330, 2052, 270]
        and info["geometry_evidence"]["confidence"] == "證實",
        (info["geometry"], info["geometry_evidence"]))
    chk(f"{tag} Data caption/visible",
        info["caption"] == "Data"
        and info["appearance"]["visible"] is False
        and info["appearance"]["confidence"]["visible"] == "證實",
        (info["caption"], info["appearance"]["visible"]))
    # Form48 MDIChild bool 整鏈
    head = (b"\x0d\x22\x03\x30\xff\x32\x00\xff\x00\x04Test"
            b"\x03\xc0\xc0\xc0\x00\x05"
            + struct.pack("<4i", 0, 0, 6000, 4000) + b"\xff\x00")
    app = mod._fp_appearance(head, "Form")
    chk(f"{tag} Form48 parse_ok+backcolor",
        app["parse_ok"] and app["back_color"] == "#c0c0c0"
        and app["confidence"]["back_color"] == "證實",
        (app["parse_ok"], app.get("parse_error"), app["back_color"]))
    chk(f"{tag} ControlBox default proven",
        app["control_box"] is True
        and app["confidence"]["control_box"] == "預設證實"
        and app["max_button"] is True
        and app["confidence"]["max_button"] == "預設證實",
        (app["control_box"], app["confidence"].get("control_box")))
    head2 = (b"\x0d\x22\x03\x26\x00\x27\x00\x28\x00\xff\x00\x04Test"
             b"\x03\xc0\xc0\xc0\x00\x05"
             + struct.pack("<4i", 0, 0, 6000, 4000) + b"\xff\x00")
    app2 = mod._fp_appearance(head2, "Form")
    chk(f"{tag} ControlBox stored false proven",
        app2["control_box"] is False
        and app2["confidence"]["control_box"] == "證實",
        (app2["control_box"], app2["confidence"].get("control_box"),
         app2.get("parse_error")))
    # Line 端點錨定
    ls = b"\x17" + b"".join(
        bytes([p]) + struct.pack("<i", v)
        for p, v in ((3, 670), (4, 0), (5, 670), (6, 840))) + b"\xff\x00"
    li = mod._fp_parse_control_stream(ls, [0, 0, 6000, 4000])
    chk(f"{tag} Line endpoints",
        li["line_points"] == [670, 0, 670, 840]
        and li["geometry_evidence"]["confidence"] == "證實",
        (li["line_points"], li["geometry_evidence"]["confidence"]))
    # 錨定救援負座標 Frame
    fs = (b"\x03\x05" + struct.pack("<4h", -6360, -120, 24705, 19995)
          + b"\xff\x00")
    fi = mod._fp_parse_control_stream(fs, [0, 0, 10035, 5670])
    chk(f"{tag} Frame anchored rescue",
        fi["geometry"] == [-6360, -120, 24705, 19995]
        and fi["geometry_evidence"]["confidence"] == "證實",
        (fi["geometry"], fi["geometry_evidence"]))
    # MhInvisible 錯位掃描採用錨定
    ms = (b"\xff\x0bMhInvisible\xff\x05"
          + struct.pack("<4h", 1032, 564, 480, 684)
          + b"\x0c\x04\x00\xff\x0c" + b"\x00" * 24)
    mi = mod._fp_parse_control_stream(ms, [0, 0, 6000, 4000])
    chk(f"{tag} MhInvisible shifted scan",
        mi["geometry"] == [1032, 564, 480, 684],
        (mi["geometry"], mi["geometry_source"]))

# z flat-at 內部平塗
def ctl(cls, geom, **kw):
    c = {"class_name": cls, "geometry": geom, "geometry_abs": geom,
         "caption": "", "caption_confidence": "證實",
         "appearance": {"parse_ok": True, "visible": True,
                        "back_color": "#ffffff",
                        "border_style": 1,
                        "confidence": {"back_color": "證實",
                                       "border_style": "證實",
                                       "visible": "預設證實"}},
         "parent_pos": None, "pictures": []}
    c.update(kw)
    return c

a = ctl("TextBox", [0, 0, 3000, 800], text="",
        text_confidence="證實")
b = ctl("TextBox", [1000, 200, 1000, 400], text="",
        text_confidence="證實")
b["appearance"] = dict(b["appearance"], border_style=0)
gui._fp_zorder_evidence([a, b])
chk("z flat interior proven",
    a["zorder_evidence"]["basis_band"]
    == "overlap_flat_interior_same_color_z_irrelevant"
    and b["zorder_evidence"]["confidence"] == "證實",
    (a["zorder_evidence"], b["zorder_evidence"]))
c = ctl("TextBox", [1000, 200, 1000, 400], text="x",
        text_confidence="證實")
gui._fp_zorder_evidence([a, c])
chk("z flat interior text excluded",
    a["zorder_evidence"]["confidence"] == "推定",
    a["zorder_evidence"])
d = ctl("TextBox", [1000, 200, 1000, 400], text="",
        text_confidence="證實")
d["appearance"] = dict(d["appearance"], back_color="#000000")
gui._fp_zorder_evidence([a, d])
chk("z flat interior diff color excluded",
    a["zorder_evidence"]["confidence"] == "推定",
    a["zorder_evidence"])
print(f"synthetic {PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
