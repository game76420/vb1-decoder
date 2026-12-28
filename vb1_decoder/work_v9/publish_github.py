#!/usr/bin/env python3
"""同步 GitHub repo game76420/vb1-decoder（第九輪） via Git Trees API。
不含樣本 exe/runtime；不執行 repo 程式。"""
import base64, json, os, subprocess, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "game76420/vb1-decoder"
token = subprocess.run(["gh", "auth", "token"], capture_output=True,
                       text=True, check=True).stdout.strip()

def api(method, path, body=None):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)

FILES = {
    "index.html": "/tmp/vb9gh/index.html",
    "README.md": "/tmp/vb9gh/README.md",
    "vb1-decoder-v9.zip": f"{ROOT}/vb1-decoder-v9.zip",
    "screenshots/gui-vb2-v9.png": f"{ROOT}/gui_screenshots/13_gui_vb2_v9.png",
    "screenshots/gui-vb3-v9.png": f"{ROOT}/gui_screenshots/12_gui_vb3_v9.png",
    "vb1_decoder/vb1_decoder.py": f"{ROOT}/vb1_decoder.py",
    "vb1_decoder/vb1_gui.py": f"{ROOT}/vb1_gui.py",
    "vb1_decoder/test_decoder.py": f"{ROOT}/test_decoder.py",
    "vb1_decoder/test_samples.py": f"{ROOT}/test_samples.py",
    "vb1_decoder/test_gui.py": f"{ROOT}/test_gui.py",
    "vb1_decoder/DECODER_README.md": f"{ROOT}/README.md",
    "vb1_decoder/GUI_README.md": f"{ROOT}/GUI_README.md",
    "vb1_decoder/gui_screenshots/12_gui_vb3_v9.png":
        f"{ROOT}/gui_screenshots/12_gui_vb3_v9.png",
    "vb1_decoder/gui_screenshots/13_gui_vb2_v9.png":
        f"{ROOT}/gui_screenshots/13_gui_vb2_v9.png",
}
for rel in ["methods/report.md", "methods/dispatch_map.json",
            "methods/id2_templates.json", "methods/indirect.json",
            "structure/report.md", "structure/structure_stats.json",
            "structure/verdict_stats_v9.json",
            "structure/structured_examples.txt",
            "vb1tighten/report.md", "vb1tighten/stats.json",
            "integrate_report.md", "run_stats_v9.py", "stats_v9.json",
            "screenshot_gui.py", "package_v9.py",
            "update_showcase.py", "publish_github.py"]:
    FILES[f"vb1_decoder/work_v9/{rel}"] = f"{ROOT}/work_v9/{rel}"

ref = api("GET", "git/ref/heads/main")
base_commit = ref["object"]["sha"]
base_tree = api("GET", f"git/commits/{base_commit}")["tree"]["sha"]
print("base", base_commit)
tree = []
for path, local in sorted(FILES.items()):
    data = open(local, "rb").read()
    assert not path.lower().endswith((".exe", ".dll")), path
    blob = api("POST", "git/blobs",
               {"content": base64.b64encode(data).decode(),
                "encoding": "base64"})
    tree.append({"path": path, "mode": "100644", "type": "blob",
                 "sha": blob["sha"]})
    print(path, len(data))
new_tree = api("POST", "git/trees", {"base_tree": base_tree, "tree": tree})
commit = api("POST", "git/commits", {
    "message": "第九輪：method/間接呼叫/結構化 If/VB1 Strict-A"
               "（VB2 restored 76.95%、VB3 85.54%、結構化 82.16%）",
    "tree": new_tree["sha"], "parents": [base_commit]})
api("PATCH", "git/refs/heads/main", {"sha": commit["sha"]})
print("commit", commit["sha"])
