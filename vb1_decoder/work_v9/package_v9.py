#!/usr/bin/env python3
"""打包 vb1-decoder-v9.zip：核心+GUI+測試+README+截圖+work_v6~v9 報告。
不含樣本 exe/runtime。"""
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
    "gui_screenshots/10_gui_vb3_v8.png",
    "gui_screenshots/11_gui_vb2_v8.png",
    "gui_screenshots/12_gui_vb3_v9.png",
    "gui_screenshots/13_gui_vb2_v9.png",
    "work_v6/architecture.md", "work_v6/vb2_format.md",
    "work_v6/vb3_format.md", "work_v6/blind/report.md",
    "work_v6/blind/summary.md",
    "work_v7/descriptor/report.md", "work_v7/calls/report.md",
    "work_v7/pseudo/report.md", "work_v7/blind/report.md",
    "work_v7/blind/results.json", "work_v7/stats_v7.json",
    "work_v8/partial/report.md", "work_v8/partial/stats.json",
    "work_v8/partial/partial_stats.py",
    "work_v8/handlers/report.md", "work_v8/handlers/tokens.json",
    "work_v8/structure/report.md", "work_v8/structure/stats.json",
    "work_v8/structure/audit.py",
    "work_v8/integrate.py", "work_v8/stats_v8.py",
    "work_v8/stats_v8.json", "work_v8/screenshot_gui.py",
    "work_v8/readme_v8_section.md", "work_v8/package_v8.py",
    "work_v8/update_showcase.py", "work_v8/publish_github.py",
    "work_v9/methods/report.md", "work_v9/methods/dispatch_map.json",
    "work_v9/methods/id2_templates.json", "work_v9/methods/indirect.json",
    "work_v9/structure/report.md",
    "work_v9/structure/structure_stats.json",
    "work_v9/structure/verdict_stats_v9.json",
    "work_v9/structure/structured_examples.txt",
    "work_v9/vb1tighten/report.md", "work_v9/vb1tighten/stats.json",
    "work_v9/integrate_report.md", "work_v9/run_stats_v9.py",
    "work_v9/stats_v9.json", "work_v9/screenshot_gui.py",
    "work_v9/package_v9.py", "work_v9/update_showcase.py",
    "work_v9/publish_github.py",
]
out = os.path.join(ROOT, "vb1-decoder-v9.zip")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for rel in FILES:
        path = os.path.join(ROOT, rel)
        assert os.path.isfile(path), rel
        assert not rel.lower().endswith((".exe", ".dll")), rel
        z.write(path, rel)
data = open(out, "rb").read()
print(out, len(data), hashlib.sha256(data).hexdigest())
print(f"{len(FILES)} files")
