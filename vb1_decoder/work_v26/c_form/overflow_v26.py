#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 文字溢出模型（自有口徑，修前/修後同模型）：
shown = clean 可見、有幾何、caption 非空的文字控制項；
單行類（Check/Option/Command/SSCommand/SSCheck/SSOption/Frame）
文字寬 > 可用寬（扣方框/邊距）計溢出；Label/Label3D/SSPanel
換行後行高總和 > 高度計溢出。字寬以 Liberation Sans（Arial
度量）PIL 量測，字級=解析字型或預設推定 8.25pt，粗體用 Bold。
1pt=20 twips。只讀 rows pkl，不執行樣本。"""
import collections, pickle, sys
from PIL import ImageFont

REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
_cache = {}
def font_px(size_pt, bold):
    # 以 4x 放大取整數 px 量測再除回，降低小字級量化誤差
    px = max(8, int(round(size_pt * 20 / 15 * 4)))
    key = (px, bold)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(BOLD if bold else REG, px)
    return _cache[key]

def text_w_twips(text, size_pt, bold):
    f = font_px(size_pt, bold)
    return f.getlength(text) / 4 * 15

SINGLE = {"CheckBox", "OptionButton", "CommandButton",
          "VBX:SSCommand", "VBX:SSCheck", "VBX:SSOption", "Frame",
          "VBX:SSFrame"}
WRAP = {"Label", "VBX:Label3D", "VBX:SSPanel"}
BOX = {"CheckBox", "OptionButton", "VBX:SSCheck", "VBX:SSOption"}

def is_ph(c):
    m = c.get("missing") or ""
    return "空名槽" in m or "無控制項記錄" in m

def analyze(rows, label):
    shown = overflow = 0
    by_cls = collections.Counter()
    by_sample = collections.Counter()
    examples = []
    for r in rows:
        if r.get("error"):
            continue
        for form in r["forms"]:
            for c in form["controls"]:
                if is_ph(c):
                    continue
                cls = c.get("class_name") or ""
                if cls not in SINGLE | WRAP:
                    continue
                cap = (c.get("caption") or "").replace("&", "")
                if not cap.strip():
                    continue
                geom = c.get("geometry_abs") or c.get("geometry")
                if not geom:
                    continue
                app = c.get("appearance") or {}
                if app.get("visible") is False:
                    continue
                if c.get("outside_form_full"):
                    continue
                fd = app.get("font") or app.get("font_default") or {}
                size = fd.get("size") or 8.25
                bold = bool(fd.get("bold"))
                shown += 1
                w, h = geom[2], geom[3]
                avail = w - (255 if cls in BOX else 90)
                ov = False
                if cls in SINGLE:
                    ov = text_w_twips(cap, size, bold) > avail
                else:
                    # 換行：逐詞貪婪，行高 = size*20*1.25
                    lines = 1
                    cur = ""
                    for word in cap.replace("\n", " \n ").split(" "):
                        if word == "\n":
                            lines += 1
                            cur = ""
                            continue
                        trial = (cur + " " + word).strip()
                        if cur and text_w_twips(trial, size, bold) \
                                > w - 60:
                            lines += 1
                            cur = word
                        else:
                            cur = trial
                    ov = lines * size * 20 * 1.25 > h + 30
                if ov:
                    overflow += 1
                    by_cls[cls] += 1
                    by_sample[r["sample"]] += 1
                    if len(examples) < 15:
                        examples.append(
                            (r["sample"], form.get("name"), cls,
                             c.get("name"), cap[:40], geom,
                             fd.get("name"), size))
    print(f"{label}: shown={shown} overflow={overflow} "
          f"rate={100.0*overflow/shown:.2f}%")
    print(" by_cls", dict(by_cls.most_common()))
    print(" by_sample top", by_sample.most_common(8))
    for e in examples:
        print("  ex", e)
    return shown, overflow

if __name__ == "__main__":
    for path in sys.argv[1:]:
        analyze(pickle.load(open(path, "rb")), path)
