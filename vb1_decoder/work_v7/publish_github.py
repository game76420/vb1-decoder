#!/usr/bin/env python3
"""同步 GitHub repo game76420/vb1-decoder（第七輪） via Git Trees API。
展示頁 https://game76420.github.io/vb1-decoder/ 即此 repo Pages。
不含樣本 exe/runtime。"""
import base64, json, os, subprocess, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "game76420/vb1-decoder"
token = subprocess.run(["gh", "auth", "token"], capture_output=True,
                       text=True, check=True).stdout.strip()

def api(method, path, body=None):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{path}",
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)

FILES = {
    "index.html": "/tmp/vb7gh/index.html",
    "README.md": "/tmp/vb7gh/README.md",
    "vb1-decoder-v7.zip": f"{ROOT}/vb1-decoder-v7.zip",
    "screenshots/gui-vb2-v7.png": f"{ROOT}/gui_screenshots/08_gui_vb2_v7.png",
    "screenshots/gui-vb3-v7.png": f"{ROOT}/gui_screenshots/09_gui_vb3_v7.png",
    "vb1_decoder/vb1_decoder.py": f"{ROOT}/vb1_decoder.py",
    "vb1_decoder/vb1_gui.py": f"{ROOT}/vb1_gui.py",
    "vb1_decoder/test_decoder.py": f"{ROOT}/test_decoder.py",
    "vb1_decoder/test_samples.py": f"{ROOT}/test_samples.py",
    "vb1_decoder/test_gui.py": f"{ROOT}/test_gui.py",
    "vb1_decoder/DECODER_README.md": f"{ROOT}/README.md",
    "vb1_decoder/GUI_README.md": f"{ROOT}/GUI_README.md",
    "vb1_decoder/gui_screenshots/08_gui_vb2_v7.png":
        f"{ROOT}/gui_screenshots/08_gui_vb2_v7.png",
    "vb1_decoder/gui_screenshots/09_gui_vb3_v7.png":
        f"{ROOT}/gui_screenshots/09_gui_vb3_v7.png",
}
for rel in [
        "descriptor/report.md", "descriptor/proto.py",
        "descriptor/proto_output.json", "calls/report.md", "calls/proto.py",
        "calls/output.txt", "calls/output.json", "pseudo/report.md",
        "pseudo/proto_render.py", "pseudo/proto_render.txt",
        "pseudo/proto_render.json", "pseudo/stats_partial.py",
        "pseudo/stats_partial.txt", "pseudo/classify_tokens.py",
        "pseudo/classify_tokens.txt", "blind/report.md",
        "blind/results.json", "stats_v7.py", "stats_v7.json",
        "integrate.py", "snippet_seg3.py", "snippet_pseudo.py",
        "snippet_analyze.py", "package_v7.py", "screenshot_gui.py",
        "readme_v7_section.md", "update_showcase.py",
        "publish_github.py"]:
    FILES[f"vb1_decoder/work_v7/{rel}"] = f"{ROOT}/work_v7/{rel}"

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
    "message": "第七輪：描述子身分/真呼叫口徑修正、事件命名、"
               "Declare 池、偽 Basic 角色修正、盲測與展示頁更新",
    "tree": new_tree["sha"], "parents": [base_commit]})
api("PATCH", "git/refs/heads/main", {"sha": commit["sha"]})
print("commit", commit["sha"])
