#!/usr/bin/env python3
"""v27D 合成驗證：menu下拉/z祖先/mnemonic/TierB step。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pkg_after"))
import vb1_decoder as d
ok = fail = 0
def chk(name, cond):
    global ok, fail
    print(("PASS" if cond else "FAIL"), name)
    ok += bool(cond); fail += (not cond)

# menu dropdown proven / inferred
def menu(lvl, src, cap, confs):
    return {"class_name": "Menu", "menu_level": lvl,
            "caption_source": src, "caption": cap,
            "menu": dict(zip(("visible_confidence","enabled_confidence",
                              "checked_confidence","shortcut_confidence"), confs),
                         visible=True, separator=(cap == "-"))}
ctls = [menu(0, "menu-ff03", "&File", ("預設證實",)*4),
        menu(1, "menu-ff03", "&Open", ("預設證實",)*3 + ("證實",)),
        menu(1, "menu-stream", "-", ("預設證實",)*4),
        menu(2, "menu-stream", "Sub", ("推定",) + ("預設證實",)*3),
        menu(1, "menu-stream", "", ("預設證實",)*4)]
d._fp_menu_evidence(ctls)
chk("menu bar proven", ctls[0]["menu_evidence"]["basis_band"] == "menu_bar_level0_state_proven")
chk("menu dropdown proven", ctls[1]["menu_evidence"]["basis_band"] == "menu_dropdown_state_proven")
chk("menu stream sep inferred", ctls[2]["menu_evidence"]["confidence"] == "推定")
chk("menu conf inferred", ctls[3]["menu_evidence"]["confidence"] == "推定")
chk("menu absent inferred", ctls[4]["menu_evidence"]["confidence"] == "推定")

# z ancestor only vs sibling overlap vs no overlap
def ctl(name, geom, parent=None):
    return {"name": name, "class_name": "Label", "geometry": geom,
            "geometry_abs": geom, "parent_pos": parent,
            "appearance": {"visible": True}}
ctls = [ctl("P", [0,0,1000,1000]), ctl("C", [100,100,200,200], 0),
        ctl("S1", [2000,0,500,500]), ctl("S2", [2100,0,500,500]),
        ctl("Far", [5000,5000,100,100])]
d._fp_zorder_evidence(ctls)
chk("z parent ancestor", ctls[0]["zorder_evidence"]["basis_band"] == "ancestor_descendant_z_proven")
chk("z child ancestor", ctls[1]["zorder_evidence"]["basis_band"] == "ancestor_descendant_z_proven")
chk("z sibling inferred", ctls[2]["zorder_evidence"]["confidence"] == "推定")
chk("z no overlap", ctls[4]["zorder_evidence"]["basis_band"] == "no_overlap_z_irrelevant")

# semantics 定案表
chk("VB3 4DEA object elem", "LOAD_ARRAY_ELEM_OBJECT" in d.VB3_SEMANTICS[0x4DEA][1])
chk("VB3 1FE2 err pop", "ERR_HANDLER_POP" in d.VB3_SEMANTICS[0x1FE2][1])
chk("VB3 3B4E case eq", "CASE_TEST_VARIANT_EQ" in d.VB3_SEMANTICS[0x3B4E][1])
chk("VB3 5170 arg frame", "ARG_FRAME_STORE_B" in d.VB3_SEMANTICS[0x5170][1])
chk("VB3 4FA6 local release", "LOCAL_RELEASE" in d.VB3_SEMANTICS[0x4FA6][1])
chk("VB2 22F8 coord", d.VB2_LABELS.get(0x22F8) == "GRAPHICS_COORD_32_H")
chk("VB2 6807 instr4", d.VB2_LABELS.get(0x6807) == "INSTR_FN_4ARG")
print(f"{ok} PASS / {fail} FAIL")
sys.exit(1 if fail else 0)
