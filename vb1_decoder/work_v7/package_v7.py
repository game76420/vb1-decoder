#!/usr/bin/env python3
"""打包 vb1-decoder-v7.zip：核心+GUI+測試+README+截圖+work_v7 報告。
不含樣本 exe/runtime（blind 僅報告與結果 json）。"""
import hashlib, os, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILES = [
    "vb1_decoder.py", "vb1_gui.py", "test_decoder.py", "test_samples.py",
    "test_gui.py", "README.md", "GUI_README.md",
    "sample_output/report.txt", "sample_output/report.json",
    "sample_output/pseudo_basic.txt",
    "gui_screenshots/01_gui_overview.png",
    "gui_screenshots/02_gui_pseudo_basic.png",
    "gui_screenshots/03_gui_constants.png",
    "gui_screenshots/04_gui_vb2.png",
    "gui_screenshots/05_gui_vb3.png",
    "gui_screenshots/08_gui_vb2_v7.png",
    "gui_screenshots/09_gui_vb3_v7.png",
    "work_v6/architecture.md", "work_v6/vb2_format.md",
    "work_v6/vb3_format.md", "work_v6/blind/report.md",
    "work_v6/blind/summary.md",
    "work_v7/descriptor/report.md", "work_v7/descriptor/proto.py",
    "work_v7/descriptor/proto_output.json",
    "work_v7/calls/report.md", "work_v7/calls/proto.py",
    "work_v7/calls/output.txt", "work_v7/calls/output.json",
    "work_v7/pseudo/report.md", "work_v7/pseudo/proto_render.py",
    "work_v7/pseudo/proto_render.txt", "work_v7/pseudo/proto_render.json",
    "work_v7/pseudo/stats_partial.py", "work_v7/pseudo/stats_partial.txt",
    "work_v7/pseudo/classify_tokens.py",
    "work_v7/pseudo/classify_tokens.txt",
    "work_v7/blind/report.md", "work_v7/blind/results.json",
    "work_v7/stats_v7.py", "work_v7/stats_v7.json",
    "work_v7/integrate.py", "work_v7/snippet_seg3.py",
    "work_v7/snippet_pseudo.py", "work_v7/snippet_analyze.py",
    "work_v7/package_v7.py", "work_v7/screenshot_gui.py",
    "work_v7/readme_v7_section.md",
]
out = os.path.join(ROOT, "vb1-decoder-v7.zip")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for rel in FILES:
        path = os.path.join(ROOT, rel)
        assert os.path.isfile(path), rel
        assert not rel.lower().endswith((".exe", ".dll")), rel
        z.write(path, rel)
data = open(out, "rb").read()
print(out, len(data), hashlib.sha256(data).hexdigest())
print(f"{len(FILES)} files")
