#!/usr/bin/env python3
"""上傳 v31 staging（work_v32/repo）到 GitHub game76420/vb1-decoder
via Git Data API：以現行 main HEAD 為 base，只上傳與遠端 tree
不同的檔；舊 zip/game/docs/NOTICE 不在 staging、原樣保留。
log 存 upload_v32.log（base/清單/commit）。不含樣本/runtime/VBX。"""
import base64, hashlib, json, os, subprocess, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(HERE, "repo")
REPO = "game76420/vb1-decoder"
token = subprocess.run(["gh", "auth", "token"], capture_output=True,
                       text=True, check=True).stdout.strip()
LOG = open(os.path.join(HERE, "upload_v32.log"), "w", encoding="utf-8")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()

def api(method, path, body=None):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.load(r)
        except Exception:
            if attempt == 4: raise
            time.sleep(3 * (attempt + 1))

def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()

files = {}
for dirpath, dirnames, filenames in os.walk(STAGE):
    for fn in filenames:
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, STAGE)
        assert not rel.lower().endswith(
            (".exe", ".dll", ".vbx", ".bin", ".pkl", ".pyc", ".frx")), rel
        files[rel] = full
ref = api("GET", "git/ref/heads/main")
base_commit = ref["object"]["sha"]
base_tree = api("GET", f"git/commits/{base_commit}")["tree"]["sha"]
remote = {e["path"]: e["sha"] for e in
          api("GET", f"git/trees/{base_tree}?recursive=1")["tree"]
          if e["type"] == "blob"}
log("base", base_commit)
tree = []
todo = []
for rel in sorted(files):
    data = open(files[rel], "rb").read()
    if remote.get(rel) == blob_sha(data):
        log("same", rel, len(data)); continue
    todo.append((rel, data))
def up(item):
    rel, data = item
    blob = api("POST", "git/blobs",
               {"content": base64.b64encode(data).decode(), "encoding": "base64"})
    return {"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]}, rel, len(data)
with ThreadPoolExecutor(max_workers=4) as ex:
    for entry, rel, n in ex.map(up, todo):
        tree.append(entry); log(rel, n)
for rel in ():
    if rel in remote:
        tree.append({"path": rel, "mode": "100644", "type": "blob", "sha": None})
        log("delete", rel)
log("changed", len(tree), "of", len(files))
assert tree, "no changes"
new_tree = api("POST", "git/trees", {"base_tree": base_tree, "tree": tree})
commit = api("POST", "git/commits", {
    "message": "第三十二輪 v32：353 支語料 94.35%、expr_operand_lost 693→253、call_indirect 102→7、完整簽名證實 90.96%（含推定 93.80%）、Declare 含推定 99.13%、匯出 strict 1170144、表單九維度 88.23%（desync 0）",
    "tree": new_tree["sha"], "parents": [base_commit]})
api("PATCH", "git/refs/heads/main", {"sha": commit["sha"]})
log("commit", commit["sha"])
LOG.close()
