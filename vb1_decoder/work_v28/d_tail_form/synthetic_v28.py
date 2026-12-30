#!/usr/bin/env python3
"""v28D 合成驗證：menu分隔/隱藏、z不繪、font空caption、TierB定案表。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pkg_after"))
import vb1_decoder as d
ok = fail = 0
def chk(name, cond):
    global ok, fail
    print(("PASS" if cond else "FAIL"), name)
    ok += bool(cond); fail += (not cond)

def menu(lvl, src, cap, confs, visible=True, sep=False):
    return {"class_name": "Menu", "menu_level": lvl,
            "caption_source": src, "caption": cap,
            "menu": dict(zip(("visible_confidence","enabled_confidence",
                              "checked_confidence","shortcut_confidence"), confs),
                         visible=visible, separator=sep)}
ctls = [menu(0, "menu-ff03", "&File", ("預設證實",)*4),
        menu(1, "menu-stream", "-", ("預設證實",)*4, sep=True),
        menu(0, "menu-array-03", "&View", ("證實",)*4, visible=False),
        menu(1, "menu-stream", "", ("預設證實",)*4),
        menu(1, "menu-stream", "-", ("推定",)+("預設證實",)*3, sep=True)]
d._fp_menu_evidence(ctls)
chk("menu bar proven", ctls[0]["menu_evidence"]["basis_band"] == "menu_bar_level0_state_proven")
chk("menu separator proven", ctls[1]["menu_evidence"]["basis_band"] == "menu_separator_state_proven")
chk("menu hidden bar proven", ctls[2]["menu_evidence"]["basis_band"] == "menu_hidden_bar_state_proven")
chk("menu absent inferred", ctls[3]["menu_evidence"]["confidence"] == "推定")
chk("menu sep conf inferred", ctls[4]["menu_evidence"]["confidence"] == "推定")

def ctl(name, geom, parent=None, visible=True, visconf="預設證實",
        outside=False, geomconf="證實"):
    return {"name": name, "class_name": "Label", "geometry": geom,
            "geometry_abs": geom, "parent_pos": parent,
            "outside_form_full": outside,
            "geometry_evidence": {"confidence": geomconf},
            "appearance": {"visible": visible,
                           "confidence": {"visible": visconf}}}
ctls = [ctl("Vis", [0,0,500,500]),
        ctl("Inv", [100,100,500,500], visible=False, visconf="證實"),
        ctl("Parent", [2000,0,1000,1000], visible=False, visconf="證實"),
        ctl("Child", [2100,100,200,200], parent=2),
        ctl("Sibling", [2200,100,500,500], parent=2),
        ctl("Out", [9000,9000,100,100], outside=True),
        ctl("OutInf", [9500,9000,100,100], outside=True, geomconf="推定"),
        ctl("InvInf", [300,300,500,500], visible=False, visconf="推定")]
d._fp_zorder_evidence(ctls)
chk("z invisible notdrawn", ctls[1]["zorder_evidence"]["basis_band"] == "not_drawn_z_irrelevant")
chk("z ancestor-invisible child notdrawn/ancestor",
    ctls[3]["zorder_evidence"]["confidence"] == "證實")
chk("z outside geomproven notdrawn", ctls[5]["zorder_evidence"]["basis_band"] == "not_drawn_z_irrelevant")
chk("z outside geominferred not notdrawn",
    ctls[6]["zorder_evidence"]["basis_band"] != "not_drawn_z_irrelevant")
chk("z invisible inferred-conf not notdrawn",
    ctls[7]["zorder_evidence"]["basis_band"] != "not_drawn_z_irrelevant")

def fctl(cls, cap, capconf=None, capsrc=None, font=None):
    return {"class_name": cls, "geometry": [0,0,500,200],
            "caption": cap, "caption_confidence": capconf,
            "caption_source": capsrc,
            "appearance": {"font": font}}
ctls = [fctl("Label", "", capconf="預設證實"),
        fctl("Label", "", capsrc="ff00-seq"),
        fctl("Label", "Hello"),
        fctl("TextBox", "", capconf="預設證實"),
        fctl("SSPanel", "", capconf="預設證實",
             font={"name": "MS Sans Serif", "size": 8.25})]
d._fp_font_evidence(ctls)
chk("font empty absent proven", ctls[0]["font_evidence"]["basis_band"] == "font_no_glyphs_empty_caption_proven")
chk("font empty stored proven", ctls[1]["font_evidence"]["basis_band"] == "font_no_glyphs_empty_caption_proven")
chk("font nonempty inferred", ctls[2]["font_evidence"]["confidence"] == "推定")
chk("font textbox excluded", ctls[3]["font_evidence"]["confidence"] == "推定")
chk("font parsed not band", ctls[4]["font_evidence"]["confidence"] == "推定")

chk("VB3 53D7 filecopy", "FILECOPY_STMT" in d.VB3_SEMANTICS[0x53D7][1])
chk("VB2 50D7 filecopy", d.VB2_LABELS.get(0x50D7) == "FILECOPY_STMT")
chk("VB3 3749 reset", "RESET_STMT" in d.VB3_SEMANTICS[0x3749][1])
chk("VB3 374F seek", "SEEK_STMT" in d.VB3_SEMANTICS[0x374F][1])
chk("VB3 36A4 input var d", "FILE_INPUT_VAR_D" in d.VB3_SEMANTICS[0x36A4][1])
chk("VB3 6138 spc", "PRINT_SPC" in d.VB3_SEMANTICS[0x6138][1])
chk("VB3 34E5 if false long", "IF_FALSE_LONG_B" in d.VB3_SEMANTICS[0x34E5][1])
chk("VB2 335F if false long", d.VB2_LABELS.get(0x335F) == "IF_FALSE_LONG_B")
chk("VB3 1039 coerce single", "COERCE_VARIANT_SINGLE" in d.VB3_SEMANTICS[0x1039][1])
chk("VB3 7A26 temp release", "OBJECT_TEMP_RELEASE" in d.VB3_SEMANTICS[0x7A26][1])
print(f"{ok} PASS / {fail} FAIL")
sys.exit(1 if fail else 0)
