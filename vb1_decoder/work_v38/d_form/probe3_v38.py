#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe3: CMDIALOG/MSGBLAST/CSFORM/QPRO/VBGP MODEL dump（靜態）。"""
from probe1_v38 import dump
FILES = [
    "work_v15/blind/samples/JREHOME_ZIP/extracted/CMDIALOG.VBX",
    "work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/CMDIALOG.VBX",
    "work_v16/blind_vb1/samples/win3_lotowin/extracted/CMDIALOG.VBX",
    "work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/MSGBLAST.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/CSFORM.VBX",
    "work_v16/blind_vb1/samples/win3_lotowin/extracted/QPRO.DLL",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL",
]
if __name__ == "__main__":
    dump(FILES, None)
