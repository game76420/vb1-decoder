#!/usr/bin/env python3
"""v33-C 套用腳本：對副本 vb1_decoder.py / vb1_gui.py 做
(1) VB5/VB6 轉介 (2) FRM 設計段獨立註解搬移至程式碼段
(3) WinLite blocker 證據更新。每項取代須恰好命中一次。"""
import sys

def sub(path, old, new, cnt=1):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    assert n == cnt, f"{path}: count={n} != {cnt} for {old[:80]!r}"
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print("OK", path, old[:60].replace("\n", "\\n"))

DEC = "vb1_decoder.py"
GUI = "vb1_gui.py"

# --- 1. VB5/VB6 轉介常數與 helper（放在 _scan_pe 前）---
sub(DEC, '''# --- 格式掃描器 -------------------------------------------------------------
def _scan_pe(data):''', '''# --- 格式掃描器 -------------------------------------------------------------
# 第三十三輪 C：VB5/VB6 辨識轉介。本解碼器僅支援 VB1/VB2/VB3；
# 辨識到 VB5/VB6（MSVBVM50/60 import）時明示可用張書維的
# VB6 反編譯器並給 repo 網址（僅轉介，不整合其核心、不複製
# 其程式碼）。
VB6_DECOMPILER_REPO = "https://github.com/game76420/vb6-decompiler"


def vb56_referral_text(vb_version):
    """VB5/VB6 轉介文字；非 VB5/VB6 回 None。"""
    if vb_version not in (5, 6):
        return None
    return (f"此檔案為 VB{vb_version} 程式，本解碼器僅支援 "
            "VB1/VB2/VB3；可用張書維的 VB6 反編譯器處理："
            + VB6_DECOMPILER_REPO)


def _scan_pe(data):''')

# scan_format_bytes: referral 欄位
sub(DEC, '''           "unpacked_scan": None,
           "imports": [], "evidence": []}''', '''           "unpacked_scan": None, "referral": None,
           "imports": [], "evidence": []}''')
# MS 解壓傳播
sub(DEC, '''            if _sub["vb_version"] is not None:
                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")''', '''            if _sub["vb_version"] is not None:
                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
                out["referral"] = _sub.get("referral")
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")''')
# PE import 判定
sub(DEC, '''                out["evidence"].append(f"import {dll}")
                break''', '''                out["evidence"].append(f"import {dll}")
                out["referral"] = vb56_referral_text(ver)
                break''')
# UPX 解包傳播
sub(DEC, '''                if _sub["vb_version"] is not None:
                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["imports"] = _sub["imports"]''', '''                if _sub["vb_version"] is not None:
                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["referral"] = _sub.get("referral")
                    out["imports"] = _sub["imports"]''')
# render_scan
sub(DEC, '''    lines.append("證據：" + "；".join(scan["evidence"]))
    return "\\n".join(lines)''', '''    lines.append("證據：" + "；".join(scan["evidence"]))
    if scan.get("referral"):
        lines.append("轉介：" + scan["referral"])
    return "\\n".join(lines)''')

# analyze_pe_dll_bytes / render_pe_dll
sub(DEC, '''            "typelib": typelib, "typelib_source": typelib_source,
            "unresolved": [
                "VB5/6 OCX/DLL 本體（p-code/native）解碼不在本解碼器"
                "範圍（VB1-3 NE 為主），僅靜態辨識與 type library 名稱層",''', '''            "typelib": typelib, "typelib_source": typelib_source,
            "referral": vb56_referral_text(vb_version),
            "unresolved": [
                "VB5/6 OCX/DLL 本體（p-code/native）解碼不在本解碼器"
                "範圍（VB1-3 NE 為主），僅靜態辨識與 type library 名稱層"
                + ("；" + vb56_referral_text(vb_version)
                   if vb56_referral_text(vb_version) else ""),''')
sub(DEC, '''    if result["vb_version"]:
        lines.append(f"VB 版本：VB{result['vb_version']}"
                     "（runtime import 證實；本體解碼不在範圍）")''', '''    if result["vb_version"]:
        lines.append(f"VB 版本：VB{result['vb_version']}"
                     "（runtime import 證實；本體解碼不在範圍）")
    if result.get("referral"):
        lines.append("轉介：" + result["referral"])''')

# --- 2. FRM 設計段獨立註解搬移 ---
# _exp_render_form：收集 design_notes，設計段只留 Begin/End/
# BeginProperty/屬性行（公開 designer 格式：設計段為巢狀
# Name=value 區塊，獨立註解行非 designer 寫出形式，IDE 載入
# 容忍度未測；搬移至程式碼段保留資訊並標控制項歸屬）。
sub(DEC, '''    lines = ["VERSION 5.00" if target_vb6 else "VERSION 2.00"]''', '''    lines = ["VERSION 5.00" if target_vb6 else "VERSION 2.00"]
    design_notes = []  # (owner, text) 第三十三輪 C 搬移註解''')
sub(DEC, '''    lines.append("' [exported by vb1_decoder v24: pseudo-recovery,"
                 " not original source; see recovery report]")
    if generated_form:
        lines.append("' [generated-name] form name not recovered")''', '''    design_notes.append((form_name,
                         "[exported by vb1_decoder v24: "
                         "pseudo-recovery, not original source; "
                         "see recovery report]"))
    if generated_form:
        design_notes.append((form_name,
                             "[generated-name] form name "
                             "not recovered"))''')
# 表單屬性行分流
sub(DEC, '''    for ln in _exp_prop_lines(version, "Form", form_ctl, frx, stats,
                              target_vb6):
        lines.append("   " + ln)''', '''    for ln in _exp_prop_lines(version, "Form", form_ctl, frx, stats,
                              target_vb6):
        if ln.lstrip().startswith("'"):
            design_notes.append((form_name, ln.strip()[1:].strip()))
        else:
            lines.append("   " + ln)''')
# 控制項 notes 與屬性行分流
sub(DEC, '''        for note in notes:
            lines.append(f"{ind}' {note}")
        if target_vb6 and cls_raw in _EXP_OCX_MAP:
            begin_cls = _EXP_OCX_MAP[cls_raw][0]
            notes.append("[mapped to VB6 OCX class %s]"
                         % begin_cls)
            for note in notes[-1:]:
                lines.append(f"{ind}' {note}")''', '''        for note in notes:
            design_notes.append((name, note))
        if target_vb6 and cls_raw in _EXP_OCX_MAP:
            begin_cls = _EXP_OCX_MAP[cls_raw][0]
            design_notes.append(
                (name, "[mapped to VB6 OCX class %s]" % begin_cls))''')
sub(DEC, '''        for ln in _exp_prop_lines(version, cls_raw or cls, ctl, frx,
                                  stats, target_vb6):
            lines.append(ind + "   " + ln)''', '''        for ln in _exp_prop_lines(version, cls_raw or cls, ctl, frx,
                                  stats, target_vb6):
            if ln.lstrip().startswith("'"):
                design_notes.append((name, ln.strip()[1:].strip()))
            else:
                lines.append(ind + "   " + ln)''')
# 搬移註解輸出：root End + Attribute 之後、程式碼之前
sub(DEC, '''    if module is not None:
        lines.append("")
        lines.extend(_exp_code_lines(module, stats))''', '''    if design_notes:
        lines.append("' [design notes: relocated from the form "
                     "design section; designer files contain only "
                     "Begin/End/BeginProperty/property lines there]")
        for _owner, _note in design_notes:
            lines.append(f"' [{_owner}] {_note}")
    if module is not None:
        lines.append("")
        lines.extend(_exp_code_lines(module, stats))''')
# 往返解析：註解標籤計數不限設計段（搬移後在程式碼段）
sub(DEC, '''        if not stack:
            continue
        if line.startswith("'"):
            if any(tag in line for tag in
                   ("[unresolved]", "[runtime-only]", "[lost]",
                    "[no-picture]")):
                props_comment += 1
            continue''', '''        if line.startswith("'"):
            # 第三十三輪 C：設計註解搬移至程式碼段，標籤計數
            # 不限設計段內（stack 非空）才計。
            if any(tag in line for tag in
                   ("[unresolved]", "[runtime-only]", "[lost]",
                    "[no-picture]")):
                props_comment += 1
            continue
        if not stack:
            continue''')

# --- 3. WinLite blocker 證據更新（v32 否證 + v33 probe）---
sub(DEC, '''                "reloc 表已定位（seg1/seg2 明文），但串流"
                "本體疑經 Virus Armor 加密（專利 compress+"
                "encrypt+seed），token 無法由密文反推",''', '''                "reloc 表已定位（seg1/seg2 明文）；串流"
                "統計（小 byte 偏斜/token 圖樣重複）與純 LZ "
                "token 串流一致、週期 XOR/add 與 checksum "
                "假設已否證（v32-C），「疑加密」推定減弱，"
                "token 格式仍未解（v33-C bit-LZSS/LZW/RLE/"
                "DEFLATE 網格皆不符，見 report）",''')

# --- GUI ---
sub(GUI, '''def non_vb1_message(exe_path, report=None):
    """非支援版本檔案的友善錯誤訊息（函式名保留相容）。"""
    name = os.path.basename(exe_path or "（未命名檔案）")''', '''def vb56_referral_for_path(exe_path):
    """VB5/VB6 辨識轉介文字（第三十三輪 C）：以核心 --scan
    同一判定（MSVBVM50/60 import，含 UPX/MS 解包後）辨識；
    非 VB5/VB6 或讀檔失敗回 None。僅轉介張書維的 VB6
    反編譯器 repo，不整合其核心。"""
    try:
        if not exe_path or not os.path.isfile(exe_path):
            return None
        scan = core.scan_format(exe_path)
    except Exception:
        return None
    return scan.get("referral")


def non_vb1_message(exe_path, report=None):
    """非支援版本檔案的友善錯誤訊息（函式名保留相容）。"""
    name = os.path.basename(exe_path or "（未命名檔案）")
    referral = vb56_referral_for_path(exe_path)
    if referral:
        return f"「{name}」是 VB5/VB6 程式。\\n\\n" + referral''')
# set_exe：選檔即辨識 VB5/VB6 並在狀態列轉介
sub(GUI, '''        ver, vb_runtime = core.detect_vb_version_file(path)
        runtime = find_runtime(path, ver)
        ver_text = f"VB{ver}（{vb_runtime}）" if ver else "非 VB1/VB2/VB3"''', '''        ver, vb_runtime = core.detect_vb_version_file(path)
        runtime = find_runtime(path, ver)
        referral = None if ver else vb56_referral_for_path(path)
        ver_text = f"VB{ver}（{vb_runtime}）" if ver else \\
            ("VB5/VB6" if referral else "非 VB1/VB2/VB3")''')
sub(GUI, '''            self.set_status(f"已選擇 {os.path.basename(path)}（{ver_text}）；"
                            f"同目錄找不到 {need}，可手動指定"
                            + ("（VB2/VB3 無 runtime token 層未解碼）。"
                               if ver in (2, 3) else "或直接解碼（覆蓋率可能降低）。"))''', '''            self.set_status(f"已選擇 {os.path.basename(path)}（{ver_text}）；"
                            + (referral if referral else
                               f"同目錄找不到 {need}，可手動指定"
                               + ("（VB2/VB3 無 runtime token 層未解碼）。"
                                  if ver in (2, 3)
                                  else "或直接解碼（覆蓋率可能降低）。")))''')
print("done")

# --- 4. 無表單專案 VBP Startup（v32 盲測 PLAYNOW 證據：
# VB1 僅模組+Sub main，無表單可作 IconForm/Startup；
# VB6 模組型專案 Startup="Sub Main"、無 IconForm 行）---
sub(DEC, '''        if first_form:
            vbp += [f'IconForm="{first_form}"',
                    f'Startup="{first_form}"']''', '''        if first_form:
            vbp += [f'IconForm="{first_form}"',
                    f'Startup="{first_form}"']
        else:
            # 第三十三輪 C：無表單（PLAYNOW 證據）以 Sub Main
            # 為啟動點、無 IconForm（公開 VBP 格式）
            vbp += ['Startup="Sub Main"']''')
# 往返檢查：IconForm 設計器欄位僅有表單時要求
sub(DEC, '''        for _k in ("Type", "IconForm", "Startup", "HelpFile",''',
    '''        for _k in ("Type", "Startup", "HelpFile",''')
sub(DEC, '''            chk("vbp_designer_field_" + _k, _k in meta)
    _quoted_keys''', '''            chk("vbp_designer_field_" + _k, _k in meta)
        if form_files:
            chk("vbp_designer_field_IconForm", "IconForm" in meta)
    _quoted_keys''')
