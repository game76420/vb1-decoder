#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VB1–VB4 16-bit 萬用解碼器 v41（第四十一輪）— 繁體中文圖形介面
（tkinter/ttk，純標準函式庫；VB4 16-bit 為 partial：容器/表單/
控制項解析，p-code 敘述解碼未解）

用法：
    python3 vb1_gui.py                # 開啟 GUI
    python3 vb1_gui.py <VB程式.exe>  # 開啟 GUI 並預載該檔案

說明：
    - 本介面只做靜態分析，絕不執行被解碼的 exe/dll。
    - 解碼核心為同目錄的 vb1_decoder.py（import 呼叫，不修改核心）。
    - 依 NE import 判定 VB1/VB2/VB3/VB4 16-bit，自動尋找 exe
      同目錄對應 vbrun100/200/300/vb40016.dll（不分大小寫），配錯版 runtime 不使用。
"""

import binascii
import json
import os
import struct
import zlib
import queue
import sys
import threading

# 確保能 import 同目錄的 vb1_decoder（從任何工作目錄啟動都可以）
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

GUI_VERSION = "v41（第四十一輪）"  # 視窗標題顯示，避免開到舊版不自知

try:
    import vb1_decoder as core
except Exception as exc:  # pragma: no cover - 環境問題時給友善訊息
    print("找不到解碼核心 vb1_decoder.py，請確認它與 vb1_gui.py 在同一目錄。")
    print("詳細錯誤：", exc)
    raise SystemExit(1)


# ---------------------------------------------------------------------------
# 純邏輯函式（不依賴 tkinter，可獨立測試）
# ---------------------------------------------------------------------------

def find_runtime(exe_path, vb_version=None):
    """依版本在 exe 同目錄自動尋找對應 runtime（不分大小寫）。
    vb_version 未給時先輕量讀 NE import 判定 VB1/VB2/VB3；
    非支援版本或找不到回 None。"""
    if not exe_path:
        return None
    if vb_version is None:
        vb_version, _ = core.detect_vb_version_file(exe_path)
    return core.find_runtime_for(exe_path, vb_version)


def report_vb_version(report):
    """報告的 VB 版本（1/2/3/4），非支援回 None。舊報告以 is_vb1 推斷。"""
    if not report:
        return None
    if report.get("vb_version") in (1, 2, 3, 4):
        return report["vb_version"]
    if report.get("is_vb1"):
        return 1
    return None


def is_supported_report(report):
    """是否為支援版本（VB1/VB2/VB3/VB4 16-bit partial）。
    只看版本欄位，不以「有 modules」fallback。"""
    return report_vb_version(report) in (1, 2, 3, 4)


def is_vb1_report(report):
    """判斷解碼報告是否為 VB1 程式（嚴格看版本，不看 modules）。"""
    return report_vb_version(report) == 1


def vb_scan_for_path(exe_path):
    """格式掃描（第三十五輪 C）：回核心 scan dict 或 None。
    referral_kind 分 vb56/vb4/vb456/dotnet，GUI 依 kind
    顯示，不把 .NET/VB4 誤標 VB5/VB6。"""
    try:
        if not exe_path or not os.path.isfile(exe_path):
            return None
        return core.scan_format(exe_path)
    except Exception:
        return None


def vb56_scan_for_path(exe_path):
    """VB5/VB6 辨識（第三十四輪 C）：回 (版本, 轉介文字, 網址)；
    非 VB5/VB6 或讀檔失敗回 (None, None, None)。與核心 --scan
    同一判定（含 UPX/MS 解包後、delay-load import）。
    第三十五輪 C：僅 referral_kind=vb56 時回轉介。"""
    scan = vb_scan_for_path(exe_path)
    if scan and scan.get("referral_kind") == "vb56" \
            and scan.get("referral"):
        return scan.get("vb_version"), scan["referral"], \
            scan.get("referral_url")
    return None, None, None


def vb4_for_path(exe_path):
    """VB4 未支援型辨識：VB4 32-bit（PE/VB40032）回 True；
    VB4 16-bit（NE/VB40016）第三十八輪 F 起支援容器/表單
    解析（partial），不列未支援。"""
    scan = vb_scan_for_path(exe_path)
    if not scan:
        return False
    if "VB40016" in [str(i).upper() for i in scan.get("imports") or []]:
        return False
    return scan.get("vb_version") == 4 \
        or scan.get("referral_kind") == "vb4"


def vb56_referral_for_path(exe_path):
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
    ver56, referral, _url = vb56_scan_for_path(exe_path)
    if referral:
        _vt = f"VB{ver56}" if ver56 else "VB5/VB6"
        return f"「{name}」是 {_vt} 程式。\n\n" + referral
    _scan = vb_scan_for_path(exe_path)
    if _scan and _scan.get("referral_kind") == "dotnet":
        return f"「{name}」是 .NET 程式。\n\n" + _scan["referral"]
    if _scan and _scan.get("referral_kind") == "vb456":
        return (f"「{name}」是 VB4/VB5/VB6 類別模組。\n\n"
                + _scan["referral"])
    if vb4_for_path(exe_path):
        return (f"「{name}」是 VB4 32-bit 程式。\n\n"
                "本解碼器支援 VB1/VB2/VB3 與 VB4 16-bit"
                "（VB40016，容器/表單 partial）；VB4 32-bit 未支援，"
                "張書維的 VB6 反編譯器是否支援 VB4 未驗證，"
                "不假轉介。")
    imported = ""
    if report:
        mods = (report.get("ne") or {}).get("imported_modules") or []
        if mods:
            imported = "\n此檔案匯入的模組：" + "、".join(str(m) for m in mods)
        if report.get("vb_runtime_import"):
            imported += "\n偵測到的 VB runtime：" + str(report["vb_runtime_import"])
    return (
        f"「{name}」看起來不是 Visual Basic 1.0/2.0/3.0/4.0 16-bit 程式。\n\n"
        "本解碼器支援匯入 VBRUN100/200/300/VB40016 的 "
        "VB1/VB2/VB3/VB4 16-bit 程式"
        "（Win3.1 時期）。\n"
        "若這是其他版本或原生碼程式，將無法解碼，這是正常現象，"
        "不代表檔案損壞。" + imported
    )


def module_display_name(mod, index=0):
    name = mod.get("name") or ("全域模組" if not mod.get("is_form") else "表單")
    kind = "表單" if mod.get("is_form") else "全域/BAS"
    if mod.get("segment") is not None:
        return f"{name}（{kind}，seg{mod.get('segment')}）"
    return f"{name}（{kind}，RCDATA id={mod.get('rcdata_id')}）"


def proc_display_name(proc):
    if proc.get("is_init"):
        return "（初始化 init）"
    return proc.get("name") or f"（未命名 desc={proc.get('desc')}）"


def completion_rows(report):
    """回傳 [(元件名, 權重, 值0~1), ...]，依報告順序。"""
    comp = (report or {}).get("completion") or {}
    rows = []
    for name, info in (comp.get("components") or {}).items():
        rows.append((name, info.get("weight", 0), info.get("value", 0)))
    return rows


def overview_text(report):
    """總覽分頁的文字內容。"""
    if not report:
        return "尚未解碼。請先開啟 VB1–VB4 16-bit 程式（.exe；VB4 partial），再按「開始解碼」。"
    lines = []
    ne = report.get("ne") or {}
    lines.append(f"檔案：{ne.get('file', '?')}（{ne.get('size', 0):,} bytes）")
    ver = report_vb_version(report)
    if ver:
        lines.append(f"VB 版本：VB{ver}（匯入 {report.get('vb_runtime_import')}）")
    lines.append(f"常駐名：{ne.get('resident_name') or '（無）'}"
                 f"　匯入模組：{'、'.join(ne.get('imported_modules') or []) or '（無）'}")
    if report.get("runtime_warning"):
        lines.append(f"警告：{report['runtime_warning']}")
    proj = report.get("project") or {}
    if proj.get("files"):
        lines.append("專案檔案：" + "、".join(proj["files"]))
    rt = report.get("runtime")
    if rt:
        lines.append(f"Runtime：{os.path.basename(rt.get('path') or '')}"
                     "（interpreter segment "
                     f"{rt.get('interpreter_segment')}）")
    elif ver in (2, 3):
        lines.append(f"Runtime：未找到 vbrun{ver}00.dll"
                     "（VB2/VB3 token 層須 runtime 模擬，未解碼）")
    elif ver == 4:
        lines.append("Runtime：未找到 vb40016.dll"
                     "（p-code 以 embedded oplen 表解碼）")
    else:
        lines.append("Runtime：未找到 vbrun100.dll（以內建表解碼，覆蓋率可能降低）")
    lines.append("")
    comp = report.get("completion") or {}
    lines.append(f"解碼器完成度：{comp.get('percent', 0):.1f}%")
    for name, weight, value in completion_rows(report):
        lines.append(f"  {name}：{value * 100:.1f}%（權重 {weight * 100:.0f}%）")
    t = report.get("totals") or {}
    if t:
        lines.append("")
        lines.append(f"模組 {len(report.get('modules') or [])} 個　"
                     f"程序 {t.get('procs_ok', 0)}/{t.get('procs', 0)} 切分對齊　"
                     f"token {t.get('tokens', 0):,}（精確語意 {t.get('precise', 0):,}／"
                     f"家族 {t.get('family', 0):,}／generic {t.get('generic', 0):,}）")
        if ver in (2, 3):
            lines.append(
                f"真呼叫對應 {t.get('calls_named', 0)}/{t.get('calls', 0)}"
                f"（直 {t.get('calls_direct', 0)}＝程序 "
                f"{t.get('calls_proc_target', 0)}＋外部 "
                f"{t.get('calls_ext_target', 0)}；間接 "
                f"{t.get('calls_indirect', 0)} 未對應）　"
                f"陣列存取 {t.get('array_access', 0)}（非呼叫）")
            lines.append(
                f"描述子身分對應 {t.get('slot_identity', 0)}"
                f"/{t.get('slot_ops', 0)}　真名對應 "
                f"{t.get('slot_true_named', 0)}/{t.get('slot_ops', 0)}　"
                f"失步 {t.get('desyncs', 0)}")
        else:
            lines.append(f"呼叫命名 {t.get('calls_named', 0)}/{t.get('calls', 0)}　"
                         f"slot 命名 {t.get('slot_named', 0)}/{t.get('slot_ops', 0)}　"
                         f"失步 {t.get('desyncs', 0)}")
        lines.append(f"偽 Basic 敘述還原 {t.get('pseudo_restored', 0)}/"
                     f"{t.get('pseudo_statements', 0)}")
        if ver == 4:
            lines.append(
                f"VB4 p-code：thunk {t.get('thunks', 0)}、resolved 程序 "
                f"{t.get('procs', 0)}、unresolved thunk "
                f"{t.get('unresolved_thunks', 0)}、desync "
                f"{t.get('desyncs', 0)}；proven-oplen "
                f"{t.get('proven_oplen', 0):,}/{t.get('tokens', 0):,}、"
                f"語意證實 {t.get('semantic_proven', 0):,}／推定 "
                f"{t.get('semantic_inferred', 0):,}／未知 "
                f"{t.get('semantic_unknown', 0):,}（resolved 程序內口徑）")
        if ver == 1 and t.get("pseudo_statements"):
            _n = t["pseudo_statements"]
            lines.append(
                f"VB1 三口徑（口徑變嚴非退步）：寬鬆（註解不計）"
                f" {t.get('pseudo_restored', 0)}/{_n}"
                f"（{t.get('pseudo_restored', 0) / _n:.1%}）；"
                f"Strict-A 同分母 {t.get('pseudo_restored_strict', 0)}/{_n}"
                f"（{t.get('pseudo_restored_strict', 0) / _n:.1%}）；"
                f"Strict-A 可執行分母"
                f" {t.get('pseudo_restored_strict_exec', 0)}"
                f"/{t.get('pseudo_statements_exec', 0)}"
                f"（{(t.get('pseudo_restored_strict_exec', 0) / t['pseudo_statements_exec'] if t.get('pseudo_statements_exec') else 0):.1%}）")
            if report.get("completion_strict"):
                lines.append(
                    f"完成度 Strict-A 同分母"
                    f" {report['completion_strict']['percent']:.1f}%；"
                    f"可執行分母"
                    f" {report['completion_strict_exec']['percent']:.1f}%"
                    f"（寬鬆 {comp.get('percent', 0):.1f}%）")
        if ver in (2, 3) and t.get("pseudo_statements"):
            lines.append(
                f"結構化 If {t.get('pseudo_structured_if', 0)}"
                f"/{t.get('pseudo_if_goto_total', 0)} If…GoTo part；"
                f"保留分支 {t.get('pseudo_retained_branch', 0)}、"
                f"Label 定義 {t.get('pseudo_label_defs', 0)}、"
                f"For 配對 {t.get('pseudo_for_paired', 0)}；"
                f"間接呼叫 id2 模板命中"
                f" {t.get('calls_indirect_resolved', 0)}"
                f"/{t.get('calls_indirect', 0)}")
        if ver in (2, 3):
            lines.append(
                f"表單 {t.get('forms', 0)} 個（caption "
                f"{t.get('form_caption', 0)}、幾何 {t.get('form_geometry', 0)}）　"
                f"控制項名 {t.get('controls_named', 0)}"
                f"/{t.get('controls_total', 0)}（非空/含空名）　"
                f"控制項記錄 {t.get('control_records', 0)}"
                f"/{t.get('control_count_total', 0)}")
            lines.append(
                f"事件參照 {t.get('events_total', 0)} 筆，"
                f"控制項真名_事件推定名 {t.get('events_named_control', 0)} 筆　"
                f"程序名直接還原 {t.get('proc_name_direct', 0)}"
                f"/{t.get('proc_name_total', 0)}（0%，名稱本體不在 exe 內）")
            lines.append(
                f"Declare 函式 {t.get('declare_functions', 0)}　"
                f"外部描述子 {t.get('ext_descriptors', 0)}　"
                f"link=w23 對應 池記錄 "
                f"{t.get('declare_link_records_matched', 0)}"
                f"/{t.get('declare_link_records_nonzero', 0)}")
    if ver == 4:
        lines.append(
            f"VB4 表單 {t.get('forms', 0)}（caption "
            f"{t.get('form_caption', 0)}/{t.get('forms', 0)}、未存 "
            f"{t.get('form_caption_not_stored', 0)}）　控制項 "
            f"{t.get('controls_named', 0)}/{t.get('controls_total', 0)}"
            f"　描述子匹配 證實 {t.get('descriptors_matched_proven', 0)}"
            f"＋推定 {t.get('descriptors_matched_inferred', 0)}"
            f"／歧義 {t.get('descriptors_ambiguous', 0)}"
            f"/{t.get('descriptors', 0)}")
        lines.append(
            f"事件綁定 {t.get('events_bound_form', 0)}"
            f"/{t.get('events_total', 0)}（命名證實 "
            f"{t.get('events_named_proven', 0)}、推定 "
            f"{t.get('events_named_inferred', 0)}）　proc stub "
            f"{t.get('proc_stubs', 0)}　Declare 完整 "
            f"{t.get('declares_complete', 0)}＋殘筆推定 "
            f"{t.get('declares_tail_inferred', 0)}　圖片 "
            f"{t.get('pictures', 0)}　屬性串流 "
            f"{t.get('prop_streams_parse_ok', 0)}"
            f"/{t.get('prop_streams_total', 0)}")
        lines.append(
            f"wrapper 程序 {t.get('wrapper_procs', 0)}（另列分母）　"
            f"簽名證實 {t.get('signature_proven', 0)}"
            f"/{t.get('signature_total', 0)}　事件程序命名 "
            f"{t.get('procs_named_event', 0)}　call_far 身分 "
            f"import {t.get('call_far_import', 0)}／wrapper "
            f"{t.get('call_far_wrapper', 0)}／native "
            f"{t.get('call_far_native', 0)}／未解 "
            f"{t.get('call_far_unresolved', 0)}"
            f"/{t.get('call_far', 0)}　method call "
            f"{t.get('method_calls', 0)}　vtable IID "
            f"{t.get('vtable_iid', 0)}")
    lines.append("")
    lines.append("模組清單：")
    for i, mod in enumerate(report.get("modules") or []):
        st = mod.get("stats") or {}
        lines.append(f"  {module_display_name(mod, i)}　"
                     f"大小 {mod.get('size', 0):,}　符號 {mod.get('symbol_count', 0)}　"
                     f"程序 {st.get('proc_count', len(mod.get('procs') or []))}　"
                     f"token {st.get('token_count', 0):,}")
    skipped = report.get("skipped_resources") or []
    if skipped:
        lines.append("")
        lines.append("略過的資源（非 VB 模組）：")
        for s in skipped:
            lines.append(f"  RCDATA id={s.get('rcdata_id')} 大小 {s.get('size')}："
                         f"{s.get('reason', '')}")
    lines.append("")
    lines.append("提示：左側點選程序即可在「偽 Basic」分頁查看還原結果；"
                 "上方搜尋框可在目前分頁找文字。")
    return "\n".join(lines)


def constants_text(report):
    """常數表分頁：陣列常數表 + 純量常數 + Declare。"""
    if not report or not report.get("modules"):
        return "尚未解碼，或此檔案沒有 VB 模組。"
    lines = []
    for mod in report["modules"]:
        tables = mod.get("array_tables") or {}
        scalars = mod.get("scalar_assignments") or []
        declares = mod.get("declares") or []
        if not (tables or scalars or declares):
            continue
        lines.append(f"=== {module_display_name(mod)} ===")
        if tables:
            lines.append("")
            lines.append("【陣列常數表】")
            for name, info in tables.items():
                vals = info.get("values") or []
                lines.append(f"{name} = {vals}")
                lines.append(f"    上界 {info.get('upper_bound')}　"
                             f"已賦值索引 {info.get('assigned_indices')}　"
                             f"名稱來源 {info.get('name_source', '')}")
        if scalars:
            lines.append("")
            lines.append("【純量常數賦值】")
            for s in scalars:
                lines.append(f"{s.get('name')} = {s.get('value')}"
                             f"（{s.get('kind', '')}，slot {s.get('slot')}）")
        if declares:
            lines.append("")
            lines.append("【Declare 外部函式】")
            for d in declares:
                sig = d.get("signature") or d.get("name") or "（未命名）"
                lines.append(sig)
                if d.get("name_confidence"):
                    lines.append(f"    名稱信心：{d['name_confidence']}")
        lines.append("")
    return "\n".join(lines) if lines else "此程式沒有解出的常數表。"


def forms_text(report):
    """表單/Declare 分頁：表單 caption/幾何/控制項記錄/事件參照、
    Declare 清單與呼叫目標摘要（VB2/VB3 第七輪）。"""
    if not report:
        return "尚未解碼。"
    ver = report_vb_version(report)
    if ver not in (2, 3, 4):
        return "VB1 表單/控制項見「表單預覽」分頁（座標/類別推定，缺漏明標）。"
    lines = []
    for form in report.get("forms") or []:
        _where = (f"seg{form.get('segment')}@"
                  f"{form.get('segment_offset', 0):#x}"
                  if ver == 4 else f"RCDATA id{form.get('rcdata_id')}")
        lines.append(f"=== 表單 {form.get('name')}（{_where}） ===")
        lines.append(f"caption：{form.get('caption')!r}　"
                     f"幾何（Left/Top/Width/Height twips，推定）："
                     f"{form.get('geometry')}")
        recs = form.get("control_records") or []
        lines.append(f"控制項記錄 {len(recs)}/{form.get('count_byte')}：")
        for r in recs:
            lines.append(
                f"  [{r.get('index')}] {r.get('name') or '（未命名）'}"
                f"　{r.get('class_guess')}　caption={r.get('caption')!r}"
                f"　幾何={r.get('geometry')}　font={r.get('font')}")
        _tree = _fp_menu_tree_lines(recs)
        if _tree:
            lines.append("選單列（階層/勾選/快捷鍵還原，"
                         "Enabled/Visible 推定明標）：")
            lines.extend(_tree)
        events = form.get("events") or []
        if events:
            lines.append("事件參照（參照證實，事件名推定）：")
            for e in events:
                if ver == 4:
                    lines.append(
                        f"  {e.get('control')}_"
                        f"{e.get('event') or 'Slot' + str(e.get('slot'))}"
                        f"（{e.get('class_guess')}，stub seg"
                        f"{e.get('seg')}@{e.get('stub_off'):#x}，"
                        f"{e.get('event_grade') or '事件名未解'}，"
                        f"匹配{e.get('match_grade')}）")
                else:
                    lines.append(
                        f"  seg{e.get('seg')} Proc{e.get('proc_index')} <- "
                        f"{e.get('control') or '（選單/未對名）'}_{e.get('event')}"
                        f"（{e.get('class_guess')}，caption={e.get('caption')!r}）")
        lines.append("")
    declares = report.get("declares") or []
    lines.append(f"=== Declare 清單（{len(declares)} 函式） ===")
    if declares:
        for d in declares:
            lines.append(f"{d.get('signature')}")
            lines.append(f"    {d.get('name_confidence')}"
                         f"　desc_off={d.get('desc_off')}")
    else:
        lines.append("（無 Declare 池記錄）")
    ext = report.get("ext_descriptors") or []
    if ext:
        lines.append("")
        lines.append(f"外部（Declare）描述子 {len(ext)} 筆：")
        for e in ext:
            lines.append(
                f"  desc {e.get('desc_off')}　w6={e.get('w6'):#x}　"
                f"回傳型別碼={e.get('return_type_code')}　"
                f"名稱={e.get('name') or '（未對應）'}（{e.get('name_source')}）")
    lines.append("")
    lines.append("=== 呼叫目標摘要（各模組） ===")
    for mod in report.get("modules") or []:
        st = mod.get("stats") or {}
        lines.append(
            f"{module_display_name(mod)}：真呼叫 {st.get('calls_named', 0)}"
            f"/{st.get('call_count', 0)}（直 {st.get('calls_direct', 0)}"
            f"＝程序 {st.get('calls_proc_target', 0)}＋外部 "
            f"{st.get('calls_ext_target', 0)}＋其他 "
            f"{st.get('calls_other_target', 0)}；間接 "
            f"{st.get('calls_indirect', 0)}）　陣列存取 "
            f"{st.get('array_access_count', 0)}")
    return "\n".join(lines)


def symbols_rows(report):
    """符號表分頁列：(模組, 名稱, 偏移, hash, flag)。
    VB2/VB3 另列全部表單/控制項名（模組對應未定案者不遺漏）。"""
    rows = []
    seen = set()
    for mod in (report or {}).get("modules") or []:
        mname = mod.get("name") or "（全域）"
        for sym in mod.get("symbols") or []:
            row = (mname, sym.get("name", ""), sym.get("off"),
                   sym.get("hash"), sym.get("flag"))
            rows.append(row)
            seen.add((mname, sym.get("name", "")))
    for form in (report or {}).get("forms") or []:
        fname = form.get("name") or "（表單）"
        for ctl in form.get("controls") or []:
            if isinstance(ctl, dict):  # 第十一輪 E：VB1 報告 controls 為記錄 dict
                ctl = ctl.get("name")
            if ctl and (fname, ctl) not in seen:
                rows.append((fname, ctl, form.get("rcdata_id"),
                             None, None))
    return rows


def pseudo_for_proc(report, module_index, proc_name):
    """取得某程序的偽 Basic 行清單，找不到回 None。"""
    try:
        mod = report["modules"][module_index]
    except (KeyError, IndexError, TypeError):
        return None
    pseudo = mod.get("pseudo_basic") or {}
    if proc_name in pseudo:
        return pseudo[proc_name]
    # init 程序在偽 Basic 中的鍵名慣例
    for key in ("(init)", "（初始化 init）", "init"):
        if proc_name in ("（初始化 init）", "(init)") and key in pseudo:
            return pseudo[key]
    return None


def export_report(report, out_dir):
    """匯出 report.txt / report.json / pseudo_basic.txt，回傳檔案路徑清單。"""
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    files = {
        "report.txt": core.render_text(report),
        "pseudo_basic.txt": core.render_pseudo(report),
        "report.json": json.dumps(report, ensure_ascii=False, indent=1),
    }
    for name, content in files.items():
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        paths.append(path)
    return paths


def decode_file(exe_path, runtime_path=None):
    """呼叫核心解碼（同步版，供背景執行緒與測試使用）。"""
    return core.analyze(exe_path, runtime_path or None)



# ---------------------------------------------------------------------------
# 表單預覽（第十一輪）：表單/控制項幾何靜態解析（純邏輯，可獨立測試）
#
# 證據（31 支樣本串流實測）：表單 head 為 0d [旗標] ff00 <len> <caption>
# [03 顏色] 05 <4×i32 twips Left/Top/Width/Height>；控制項屬性串流為
# [class] ff00 <len> <caption> ... [04|05|ff02|ff04|ff05] <4×i16 twips>，
# 選單 class=0x13 caption 為 ff03 <len> <text>，VBX 為 ff09 <類別名>，
# PictureBox 內嵌圖 ff03 <i32 長度> BM... 且幾何在其後。
# VB1 控制項記錄 ff01/ff02/ff03 <len u16> 00 00 [index][namelen][name]
# [class][串流]（總長 len+1）；VB2/VB3 記錄 [01|03][len u8] 00 00 00
# [index] 00 [串流]（與解碼器既有鏈相同）。幾何/類別皆為推定並明標；
# 解不出的幾何回 None 列入缺漏，不捏造座標。舊報告 control_records
# 幾何若不合理（推定雜值）一律棄用。
# ---------------------------------------------------------------------------

_FP_CLASS_NAMES = {
    0x00: "PictureBox", 0x01: "Label", 0x02: "TextBox", 0x03: "Frame",
    0x04: "CommandButton", 0x05: "CheckBox", 0x06: "OptionButton",
    0x07: "ComboBox", 0x08: "ListBox", 0x09: "HScrollBar",
    0x0A: "VScrollBar", 0x0B: "Timer", 0x0C: "DriveListBox",
    0x0D: "DirListBox", 0x0E: "FileListBox", 0x0F: "Shape",
    0x10: "DriveListBox", 0x11: "DirListBox", 0x12: "FileListBox",
    0x13: "Menu", 0x14: "MDIForm", 0x16: "Shape",
    0x17: "Line", 0x18: "Image",
    # 第三十五輪 D：Data 類別碼 0x25（Infothek Editform
    # Datacontrol 串流 25 ff02 geom8 後 prop7/18/19/22/23/24
    # u8、25 Caption str 'Data'、27 u16，整鏈走完且與 VB3
    # runtime Data propmap 序號吻合；舊表漏列判未知類別）
    0x25: "Data",
}
# 幾何 marker 預期值（依 class，樣本實測）
_FP_GEOM_MARKER = {0x00: 5, 0x01: 5, 0x02: 4, 0x03: 5, 0x04: 4, 0x05: 5,
               0x06: 5, 0x07: 4, 0x08: 4, 0x09: 2, 0x0A: 2,
               0x10: 4, 0x11: 4, 0x12: 4, 0x16: 4, 0x18: 3, 0x25: 2}


def _fp_printable(bs):
    if len(bs) > 20:
        return bool(bs) and all(32 <= c < 127 or c in (9, 10, 13)
                                for c in bs)
    return bool(bs) and all(32 <= c < 127 for c in bs)


def _fp_geom_plausible(vals, form_geom=None, allow_zero_h=False):
    left, top, width, height = vals
    if not (0 < width <= 40000 and height <= 40000
            and (0 <= height if allow_zero_h else 0 < height)):
        return False
    if not (-3000 <= left <= 40000 and -3000 <= top <= 40000):
        return False
    # 第十二輪 C：不再以表單範圍硬拒（停放表單外座標仍是還原值，
    # outside_form 另標）；舊硬拒是 Label/Picture nogeom 主因之一
    return True


def _fp_picture_spans(stream, pos):
    """圖片屬性 span（start,end）清單；第十三輪 C 擴充 00 02 陣列
    Image、2b DragIcon 等，證據見 _fp_picture_spans2。"""
    return [(p["start"], p["end"]) for p in _fp_picture_spans2(stream, pos)
            if not p.get("sentinel")]

# --- 第十三輪 C：圖片 span 解碼（31 支實測證據，work_v13/form/report.md）---
# 屬性形：ff02/ff03/ff06 <i32 len> <BMP|ICO>（Image/PictureBox/
# PictureClip Picture）、00 02/00 03 陣列變體（前有 ff01 <arr>）、
# 11 <i32>（SSRibbon Picture 推定）、表單 head 21=Picture/23=Icon
# （推定）、2b=DragIcon（推定，TTT PictureBox 尾段 ICO）。
# len=-1（ffffffff）為無圖哨兵。payload 全為 BMP/ICO（語料無
# WMF/GIF/JPEG，通用掃描驗證）；解不出者明標 error，不捏造。
_FP_PICTURE_PROP_NAMES = {
    0x02: "Picture（Image，推定）", 0x03: "Picture（PictureBox，推定）",
    0x06: "Picture（PictureClip，推定）",
    0x11: "Picture（SSRibbon，推定）",
    0x21: "Form.Picture（推定）", 0x23: "Form.Icon（推定）",
    0x2B: "DragIcon（推定）",
}


# 第十四輪 A：圖片模式與 WMF/GIF/JPEG 解碼（純標準庫，靜態分析）
# 證據：work_v14/picmode/report.md。VB1-3 原生圖片格式為 BMP/ICO/WMF/RLE
# （Jigsawed 檔案篩選 *.bmp;*.dib;*.wmf;*.ico、THREED.VBX 字串
# "Only Picture Formats '.BMP' & '.ICO'"）；GIF/JPEG 為 VB4+ OLE 格式，
# 語料零例，解碼器仍支援並明標非原生，不宣稱 VB1-3 可載入。

def _fp_picture_format(data):
    """嚴格驗證圖片 payload，回 BMP/ICO/CUR/GIF/JPEG/WMF/None。"""
    if len(data) >= 54 and data[:2] == b"BM":
        dib = struct.unpack_from("<I", data, 14)[0]
        if dib not in (12, 40, 108, 124) or 14 + dib > len(data):
            return None
        if dib == 12:
            w, h = struct.unpack_from("<HH", data, 18)
            bpp = struct.unpack_from("<H", data, 24)[0]
        else:
            w, h = struct.unpack_from("<ii", data, 18)
            bpp = struct.unpack_from("<H", data, 28)[0]
        if 0 < w <= 4096 and 0 < abs(h) <= 4096 and bpp in (1, 4, 8, 16, 24, 32):
            return "BMP"
        return None
    if len(data) >= 22 and data[:4] in (b"\x00\x00\x01\x00",
                                        b"\x00\x00\x02\x00"):
        cnt = struct.unpack_from("<H", data, 4)[0]
        if not (1 <= cnt <= 16 and 6 + 16 * cnt <= len(data)):
            return None
        for k in range(cnt):
            sz, off = struct.unpack_from("<II", data, 6 + 16 * k + 8)
            if sz == 0 or off + sz > len(data):
                return None
        return "ICO" if data[2] == 1 else "CUR"
    if len(data) >= 13 and data[:6] in (b"GIF87a", b"GIF89a"):
        w, h = struct.unpack_from("<HH", data, 6)
        if 0 < w <= 4096 and 0 < h <= 4096:
            return "GIF"
        return None
    if len(data) >= 4 and data[:3] == b"\xff\xd8\xff":
        # 掃 marker 至 SOF0/1/2 確認尺寸，避免假命中
        i = 2
        while i + 4 <= len(data):
            if data[i] != 0xFF:
                return None
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                if i + 9 > len(data):
                    return None
                h, w = struct.unpack_from(">HH", data, i + 5)
                return "JPEG" if 0 < w <= 8192 and 0 < h <= 8192 else None
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            ln = struct.unpack_from(">H", data, i + 2)[0]
            if ln < 2 or i + 2 + ln > len(data):
                return None
            i += 2 + ln
        return None
    if len(data) >= 40 and data[:4] == b"\xd7\xcd\xc6\x9a":
        # placeable WMF：bbox + inch + checksum（前 10 word XOR）
        words = struct.unpack_from("<11H", data, 0)
        chk = 0
        for wd in words[:10]:
            chk ^= wd
        left, top, right, bottom, inch = struct.unpack_from("<hhhhH", data, 6)
        if chk == words[10] and inch and right > left and bottom > top:
            return "WMF"
        return None
    if len(data) >= 18 and data[:4] in (b"\x01\x00\x09\x00",
                                        b"\x02\x00\x09\x00"):
        # 標準 WMF header：type 1/2、headerSize 9 words
        fsize = struct.unpack_from("<I", data, 6)[0] * 2
        if 18 <= fsize <= len(data) + 2:
            return "WMF"
        return None
    return None


def _fp_picture_spans2(stream, pos=0):
    """圖片屬性 span 清單（dict）：start/end/prop/marker/format/
    payload（bytes）/sentinel。循序掃描、跳過已認 payload，避免
    BMP 資料內假命中；驗證不過不認（明標未解由呼叫端計數）。"""
    out = []
    i = pos
    while i < len(stream) - 5:
        prop = hdr = None
        if stream[i] == 0xFF and stream[i + 1] in (2, 3, 6):
            prop, hdr = stream[i + 1], 2
        elif stream[i] == 0 and stream[i + 1] in (2, 3) and i > pos:
            prop, hdr = stream[i + 1], 2      # 陣列變體 00 02/00 03
        elif stream[i] in (0x11, 0x21, 0x23, 0x2B):
            prop, hdr = stream[i], 1
        if prop is None:
            i += 1
            continue
        ln = struct.unpack_from("<i", stream, i + hdr)[0]
        if ln == -1 and prop in (0x21, 0x23, 0x2B):
            out.append(dict(start=i, end=i + hdr + 4, prop=prop,
                            marker=stream[i:i + hdr].hex(), format=None,
                            payload=None, sentinel=True))
            i += hdr + 4
            continue
        if 22 <= ln and i + hdr + 4 + ln <= len(stream):
            data = stream[i + hdr + 4:i + hdr + 4 + ln]
            fmt = _fp_picture_format(data)
            if fmt:
                out.append(dict(start=i, end=i + hdr + 4 + ln, prop=prop,
                                marker=stream[i:i + hdr].hex(), format=fmt,
                                payload=bytes(data), sentinel=False))
                i += hdr + 4 + ln
                continue
        i += 1
    return out


def _fp_picture_meta(pic, with_payload=False):
    """圖片 dict 的可序列化 meta（解碼尺寸/錯誤明標）。"""
    meta = {"prop": pic["prop"],
            "prop_name": _FP_PICTURE_PROP_NAMES.get(
                pic["prop"], f"prop_{pic['prop']:02x}（推定）"),
            "marker": pic["marker"], "format": pic["format"],
            "sentinel": bool(pic.get("sentinel")),
            "bytes": len(pic["payload"]) if pic.get("payload") else 0,
            "width": None, "height": None, "decode_ok": False,
            "error": None}
    if pic.get("payload"):
        w, h, _rgba, _fmt, err = _fp_decode_picture(pic["payload"])
        # 整合修正：WMF 部分記錄未支援時仍有圖（A 路明標），
        # decode_ok 以有無像素為準、decode_partial 另標，不整張丟棄
        meta.update(width=w, height=h, decode_ok=bool(_rgba),
                    decode_partial=bool(_rgba and err), error=err)
        if with_payload:
            meta["payload"] = pic["payload"]
    elif pic.get("sentinel"):
        meta["error"] = "無圖哨兵 len=-1（設計時未設定）"
    if pic["prop"] == 0x21:
        # 第十四輪 A：經典 VB 表單 Picture 左上單張、不平鋪不縮放
        # （平鋪為 Access PictureTiling/.NET BackgroundImage 行為；
        # runtime 屬性表無 PictureTiling，表單 head 無平鋪屬性）
        meta["display_mode"] = "crop-top-left"
        meta["tile"] = False
    if pic["prop"] == 0x2B:
        # 第十五輪 D：DragIcon 第二張圖，預覽右下 inset 徽章
        # 繪出（設計時標示；runtime 拖曳時才顯示，推定）
        meta["display_mode"] = "inset-badge"
    if pic["prop"] == 0x23:
        # 表單 Icon：標題列 16x16 fit（近似，推定；原圖多為
        # 32x32 ICO，縮小顯示）
        meta["display_mode"] = "fit-titlebar-16"
    if meta.get("format") in ("GIF", "JPEG"):
        meta["native_vb13"] = False
    return meta


def _fp_decode_dib(data, off, height_div=1):
    """DIB（BITMAPINFOHEADER/CORE）→ (w,h,rgba,err)。支援
    bpp 1/4/8/16/24/32、comp 0/RLE8(1)/RLE4(2)；其餘明標未支援。"""
    if off + 4 > len(data):
        return None, None, None, "DIB 截斷"
    dib = struct.unpack_from("<I", data, off)[0]
    if dib == 12:
        if off + 12 > len(data):
            return None, None, None, "DIB CORE 截斷"
        w, h = struct.unpack_from("<HH", data, off + 4)
        bpp = struct.unpack_from("<H", data, off + 10)[0]
        comp, clr_used, pal_entry = 0, 0, 3
    elif dib >= 40:
        if off + 40 > len(data):
            return None, None, None, "DIB 截斷"
        w, h = struct.unpack_from("<ii", data, off + 4)
        bpp = struct.unpack_from("<H", data, off + 14)[0]
        comp = struct.unpack_from("<I", data, off + 16)[0]
        clr_used = struct.unpack_from("<I", data, off + 32)[0]
        pal_entry = 4
    else:
        return None, None, None, f"不支援 DIB header size={dib}"
    top_down = h < 0
    h = abs(h) // height_div
    if not (0 < w <= 4096 and 0 < h <= 4096):
        return None, None, None, f"DIB 尺寸異常 {w}x{h}"
    if bpp not in (1, 4, 8, 16, 24, 32):
        return None, None, None, f"不支援 bpp={bpp}"
    if comp not in (0, 1, 2):
        return None, None, None, f"不支援壓縮 comp={comp}（明標未解）"
    pal = []
    if bpp <= 8:
        n = clr_used or (1 << bpp)
        p = off + dib
        for k in range(n):
            if p + pal_entry > len(data):
                return None, None, None, "調色盤截斷"
            b, g, r = data[p], data[p + 1], data[p + 2]
            pal.append((r, g, b))
            p += pal_entry
        bits_off = p
    else:
        bits_off = off + dib
        if comp == 3:
            bits_off += 12
    rgba = bytearray(w * h * 4)
    def put(x, y, rgb):
        if 0 <= x < w and 0 <= y < h:
            yy = y if top_down else h - 1 - y
            o = (yy * w + x) * 4
            rgba[o:o + 4] = bytes((rgb[0], rgb[1], rgb[2], 255))
    if comp in (1, 2):   # RLE8 / RLE4
        p, x, y = bits_off, 0, 0
        while p + 1 < len(data):
            a, b = data[p], data[p + 1]
            p += 2
            if a:
                for k in range(a):
                    idx = b if comp == 1 else (b >> 4 if k % 2 == 0 else b & 15)
                    if idx < len(pal):
                        put(x, y, pal[idx])
                    x += 1
            elif b == 0:
                x, y = 0, y + 1
            elif b == 1:
                break
            elif b == 2:
                if p + 1 >= len(data):
                    break
                x += data[p]; y += data[p + 1]; p += 2
            else:
                nbytes = b if comp == 1 else (b + 1) // 2
                for k in range(b):
                    if p + (k if comp == 1 else k // 2) >= len(data):
                        break
                    byte = data[p + (k if comp == 1 else k // 2)]
                    idx = byte if comp == 1 else (byte >> 4 if k % 2 == 0
                                                  else byte & 15)
                    if idx < len(pal):
                        put(x, y, pal[idx])
                    x += 1
                p += nbytes + (nbytes % 2)
            if y > h:
                break
        return w, h, bytes(rgba), None
    row_bits = w * bpp
    row_bytes = ((row_bits + 31) // 32) * 4
    for y in range(h):
        base = bits_off + y * row_bytes
        if base >= len(data):
            return None, None, None, "像素資料截斷"
        for x in range(w):
            if bpp == 24:
                o = base + x * 3
                if o + 2 >= len(data):
                    return None, None, None, "像素資料截斷"
                put(x, y, (data[o + 2], data[o + 1], data[o]))
            elif bpp == 32:
                o = base + x * 4
                if o + 3 >= len(data):
                    return None, None, None, "像素資料截斷"
                put(x, y, (data[o + 2], data[o + 1], data[o]))
            elif bpp == 16:
                o = base + x * 2
                if o + 1 >= len(data):
                    return None, None, None, "像素資料截斷"
                v = struct.unpack_from("<H", data, o)[0]
                put(x, y, (((v >> 10) & 31) * 255 // 31,
                           ((v >> 5) & 31) * 255 // 31,
                           (v & 31) * 255 // 31))
            elif bpp == 8:
                o = base + x
                if o >= len(data) or data[o] >= len(pal):
                    continue
                put(x, y, pal[data[o]])
            elif bpp == 4:
                o = base + x // 2
                if o >= len(data):
                    continue
                idx = data[o] >> 4 if x % 2 == 0 else data[o] & 15
                if idx < len(pal):
                    put(x, y, pal[idx])
            else:   # bpp == 1
                o = base + x // 8
                if o >= len(data):
                    continue
                idx = (data[o] >> (7 - x % 8)) & 1
                if idx < len(pal):
                    put(x, y, pal[idx])
    return w, h, bytes(rgba), None


def _fp_decode_gif(data):
    """GIF87a/89a 首幀 → (w,h,rgba,err)。LZW/交錯/透明，純標準庫。"""
    if len(data) < 13:
        return None, None, None, "GIF 截斷"
    w, h = struct.unpack_from("<HH", data, 6)
    packed = data[10]
    pos = 13
    gct = None
    if packed & 0x80:
        n = 2 << (packed & 7)
        gct = [tuple(data[pos + 3 * k:pos + 3 * k + 3]) for k in range(n)]
        pos += 3 * n
    trans_idx = None
    while pos < len(data):
        tag = data[pos]
        pos += 1
        if tag == 0x3B:
            break
        if tag == 0x21:                      # extension
            if pos >= len(data):
                break
            label = data[pos]
            pos += 1
            first = True
            while pos < len(data):
                ln = data[pos]
                pos += 1
                if ln == 0:
                    break
                if label == 0xF9 and first and ln >= 4:
                    if data[pos] & 1:
                        trans_idx = data[pos + 3]
                first = False
                pos += ln
            continue
        if tag != 0x2C:
            return None, None, None, f"GIF 未知區塊 0x{tag:02x}（明標未解）"
        if pos + 9 > len(data):
            return None, None, None, "GIF 影像描述截斷"
        ix, iy, iw, ih = struct.unpack_from("<HHHH", data, pos)
        ipacked = data[pos + 8]
        pos += 9
        pal = gct
        if ipacked & 0x80:
            n = 2 << (ipacked & 7)
            pal = [tuple(data[pos + 3 * k:pos + 3 * k + 3])
                   for k in range(n)]
            pos += 3 * n
        if not pal or pos >= len(data):
            return None, None, None, "GIF 無調色盤（明標未解）"
        min_code = data[pos]
        pos += 1
        comp = bytearray()
        while pos < len(data):
            ln = data[pos]
            pos += 1
            if ln == 0:
                break
            comp += data[pos:pos + ln]
            pos += ln
        # LZW 解碼
        clear = 1 << min_code
        eoi = clear + 1
        table = None
        code_size = min_code + 1
        bitpos = 0
        total_bits = len(comp) * 8
        prev = None
        out_idx = []

        def read_code():
            nonlocal bitpos
            if bitpos + code_size > total_bits:
                return None
            byte_i, bit_i = divmod(bitpos, 8)
            v = 0
            for k in range(code_size):
                p = bitpos + k
                v |= ((comp[p // 8] >> (p % 8)) & 1) << k
            bitpos += code_size
            return v

        while len(out_idx) < iw * ih:
            code = read_code()
            if code is None or code == eoi:
                break
            if code == clear:
                table = [[k] for k in range(clear)] + [None, None]
                code_size = min_code + 1
                prev = None
                continue
            if table is None:
                return None, None, None, "GIF LZW 無 clear code（明標未解）"
            if code < len(table) and table[code] is not None:
                entry = table[code]
            elif code == len(table) and prev is not None:
                entry = prev + [prev[0]]
            else:
                return None, None, None, "GIF LZW code 異常（明標未解）"
            out_idx.extend(entry)
            if prev is not None:
                table.append(prev + [entry[0]])
                if len(table) == (1 << code_size) and code_size < 12:
                    code_size += 1
            prev = entry
        if len(out_idx) < iw * ih:
            return None, None, None, "GIF 像素不足（截斷，明標未解）"
        rgba = bytearray(w * h * 4)
        rows = list(range(ih))
        if ipacked & 0x40:                   # interlace
            rows = (list(range(0, ih, 8)) + list(range(4, ih, 8))
                    + list(range(2, ih, 4)) + list(range(1, ih, 2)))
        for src_y, dst_y in enumerate(rows):
            y = iy + dst_y
            if y >= h:
                continue
            for x in range(iw):
                xx = ix + x
                if xx >= w:
                    continue
                idx = out_idx[src_y * iw + x]
                if idx == trans_idx or idx >= len(pal):
                    continue
                r, g, b = pal[idx]
                o = (y * w + xx) * 4
                rgba[o:o + 4] = bytes((r, g, b, 255))
        return w, h, bytes(rgba), None
    return None, None, None, "GIF 無影像幀（明標未解）"


def _fp_decode_jpeg(data):
    """JPEG baseline（SOF0/1）→ (w,h,rgba,err)。Huffman+DCT 純標準庫；
    progressive（SOF2）/算術編碼明標未支援。"""
    import math
    pos = 2
    qtab = {}
    huff = {}
    comps = []
    w = h = None
    restart = 0
    scan = None
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            return None, None, None, "JPEG marker 異常（明標未解）"
        marker = data[pos + 1]
        if marker == 0xDA:                   # SOS
            ln = struct.unpack_from(">H", data, pos + 2)[0]
            scan = data[pos + 2 + ln:]
            break
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        ln = struct.unpack_from(">H", data, pos + 2)[0]
        seg = data[pos + 4:pos + 2 + ln]
        if marker == 0xDB:                   # DQT
            i = 0
            while i < len(seg):
                pq, tq = seg[i] >> 4, seg[i] & 15
                i += 1
                if pq:
                    vals = [struct.unpack_from(">H", seg, i + 2 * k)[0]
                            for k in range(64)]
                    i += 128
                else:
                    vals = list(seg[i:i + 64])
                    i += 64
                qtab[tq] = vals
        elif marker == 0xC4:                 # DHT
            i = 0
            while i < len(seg):
                tc, th = seg[i] >> 4, seg[i] & 15
                counts = list(seg[i + 1:i + 17])
                syms = list(seg[i + 17:i + 17 + sum(counts)])
                table = {}
                code = 0
                k = 0
                for bits in range(1, 17):
                    for _ in range(counts[bits - 1]):
                        table[(bits, code)] = syms[k]
                        k += 1
                        code += 1
                    code <<= 1
                huff[(tc, th)] = table
                i += 17 + sum(counts)
        elif marker in (0xC0, 0xC1):         # SOF0/1
            h, w = struct.unpack_from(">HH", seg, 1)
            ncomp = seg[5]
            comps = []
            for k in range(ncomp):
                cid, hv, tq = seg[6 + 3 * k:9 + 3 * k]
                comps.append(dict(id=cid, hs=hv >> 4, vs=hv & 15, tq=tq,
                                  dc_pred=0))
        elif marker == 0xC2:
            return None, None, None, "JPEG progressive（SOF2，明標未支援）"
        elif marker == 0xDD:                 # DRI
            restart = struct.unpack_from(">H", seg, 0)[0]
        pos += 2 + ln
    if scan is None or not comps or not w:
        return None, None, None, "JPEG 無掃描資料（明標未解）"
    # SOS 成分對映（掃描段前已讀 marker，成分表在 SOS segment 內）
    # 由 scan 前回溯：SOS segment 位於 scan 起點前，重新解析
    sos = data.rfind(b"\xff\xda", 0, len(data) - len(scan) + 2)
    if sos >= 0:
        ncomp = data[sos + 4]
        for k in range(ncomp):
            cid = data[sos + 5 + 2 * k]
            tt = data[sos + 6 + 2 * k]
            for c in comps:
                if c["id"] == cid:
                    c["dc_tab"] = tt >> 4
                    c["ac_tab"] = tt & 15
    for c in comps:
        c.setdefault("dc_tab", 0)
        c.setdefault("ac_tab", 0)
    hmax = max(c["hs"] for c in comps)
    vmax = max(c["vs"] for c in comps)
    mcus_x = (w + 8 * hmax - 1) // (8 * hmax)
    mcus_y = (h + 8 * vmax - 1) // (8 * vmax)
    planes = []
    for c in comps:
        pw, ph = mcus_x * c["hs"] * 8, mcus_y * c["vs"] * 8
        planes.append(bytearray(pw * ph))
        c["pw"], c["ph"] = pw, ph
    zig = [0, 1, 8, 16, 9, 2, 3, 10, 17, 24, 32, 25, 18, 11, 4, 5,
           12, 19, 26, 33, 40, 48, 41, 34, 27, 20, 13, 6, 7, 14, 21, 28,
           35, 42, 49, 56, 57, 50, 43, 36, 29, 22, 15, 23, 30, 37, 44,
           51, 58, 59, 52, 45, 38, 31, 39, 46, 53, 60, 61, 54, 47, 55,
           62, 63]
    cos_t = [[math.cos((2 * x + 1) * u * math.pi / 16) for x in range(8)]
             for u in range(8)]
    bitpos = [0]
    # 去除 byte stuffing 與 restart marker，保留 restart 位置（MCU 計數）
    raw = bytearray()
    i = 0
    while i < len(scan):
        b = scan[i]
        if b == 0xFF and i + 1 < len(scan):
            nxt = scan[i + 1]
            if nxt == 0x00:
                raw.append(0xFF)
                i += 2
                continue
            if 0xD0 <= nxt <= 0xD7:
                raw.append(0xFF)
                raw.append(nxt)              # 保留為 restart 哨兵
                i += 2
                continue
            break                            # EOI 或其他 marker
        raw.append(b)
        i += 1

    def get_bit():
        p = bitpos[0]
        if p // 8 >= len(raw):
            return 1
        bit = (raw[p // 8] >> (7 - p % 8)) & 1
        bitpos[0] += 1
        return bit

    def decode_sym(table):
        code = 0
        for bits in range(1, 17):
            code = (code << 1) | get_bit()
            if (bits, code) in table:
                return table[(bits, code)]
        return None

    def receive(n):
        v = 0
        for _ in range(n):
            v = (v << 1) | get_bit()
        if n and v < (1 << (n - 1)):
            v -= (1 << n) - 1
        return v

    def decode_block(c, plane, bx, by):
        coef = [0] * 64
        s = decode_sym(huff.get((0, c["dc_tab"]), {}))
        if s is None:
            return False
        c["dc_pred"] += receive(s) if s else 0
        coef[0] = c["dc_pred"]
        k = 1
        while k < 64:
            rs = decode_sym(huff.get((1, c["ac_tab"]), {}))
            if rs is None:
                return False
            run, size = rs >> 4, rs & 15
            if size == 0:
                if run != 15:
                    break
                k += 16
                continue
            k += run
            if k >= 64:
                break
            coef[zig[k]] = receive(size)
            k += 1
        q = qtab.get(c["tq"])
        if q is None:
            return False
        vals = [coef[zig[j]] * q[j] for j in range(64)]
        # vals 已在 zigzag 序轉回 raster：coef[zig[j]] 為第 j 個 zigzag 係數
        block = [0] * 64
        for j in range(64):
            block[zig[j]] = vals[j]
        for y in range(8):
            for x in range(8):
                total = 0.0
                for v_ in range(8):
                    cv = 0.353553390593 if v_ == 0 else 0.5
                    row = 0.0
                    for u_ in range(8):
                        cu = 0.353553390593 if u_ == 0 else 0.5
                        row += cu * block[v_ * 8 + u_] * cos_t[u_][x]
                    total += cv * row * cos_t[v_][y]
                px = int(round(total)) + 128
                plane[(by + y) * c["pw"] + bx + x] = max(0, min(255, px))
        return True

    mcu = 0
    for my in range(mcus_y):
        for mx in range(mcus_x):
            if restart and mcu and mcu % restart == 0:
                # 對齊 byte 並跳過 restart 哨兵 FF Dn
                bitpos[0] = (bitpos[0] + 7) // 8 * 8
                p = bitpos[0] // 8
                if p + 1 < len(raw) and raw[p] == 0xFF \
                        and 0xD0 <= raw[p + 1] <= 0xD7:
                    bitpos[0] += 16
                for c in comps:
                    c["dc_pred"] = 0
            for ci, c in enumerate(comps):
                for vy in range(c["vs"]):
                    for hx in range(c["hs"]):
                        if not decode_block(
                                c, planes[ci],
                                (mx * c["hs"] + hx) * 8,
                                (my * c["vs"] + vy) * 8):
                            return None, None, None, \
                                "JPEG 熵解碼失敗（明標未解）"
            mcu += 1
    rgba = bytearray(w * h * 4)
    for y in range(h):
        for x in range(w):
            vals = []
            for ci, c in enumerate(comps):
                if c["hs"] == hmax and c["vs"] == vmax:
                    vals.append(planes[ci][y * c["pw"] + x])
                    continue
                fx = (x + 0.5) * c["hs"] / hmax - 0.5
                fy = (y + 0.5) * c["vs"] / vmax - 0.5
                x0 = max(0, int(fx // 1)); y0 = max(0, int(fy // 1))
                x1 = min(c["pw"] - 1, x0 + 1); y1 = min(c["ph"] - 1, y0 + 1)
                ax = min(1.0, max(0.0, fx - x0)); ay = min(1.0, max(0.0, fy - y0))
                pl = planes[ci]
                vals.append(
                    pl[y0 * c["pw"] + x0] * (1 - ax) * (1 - ay)
                    + pl[y0 * c["pw"] + x1] * ax * (1 - ay)
                    + pl[y1 * c["pw"] + x0] * (1 - ax) * ay
                    + pl[y1 * c["pw"] + x1] * ax * ay)
            if len(vals) == 1:
                r = g = b = vals[0]
            elif len(vals) >= 3:
                yy, cb, cr = vals[0], vals[1] - 128, vals[2] - 128
                r = yy + 1.402 * cr
                g = yy - 0.34414 * cb - 0.71414 * cr
                b = yy + 1.772 * cb
            else:
                r = g = b = vals[0]
            o = (y * w + x) * 4
            rgba[o:o + 4] = bytes((max(0, min(255, int(round(r)))),
                                   max(0, min(255, int(round(g)))),
                                   max(0, min(255, int(round(b)))), 255))
    return w, h, bytes(rgba), None


def _fp_decode_wmf(data):
    """WMF（placeable/標準）→ (w,h,rgba,err)。第十五輪 D 擴充子集：
    pen/brush（含 hatch）、polygon（alternate/winding）/rectangle/
    ellipse/roundrect/arc/pie/chord/line/polyline/setpixel、文字
    （CreateFontIndirect/TextOut/ExtTextOut，3x5 點陣字近似明標）、
    region（Create/Paint/Fill/Frame/Invert/SelectClip、clip rect）、
    ROP2（SetROP2 全 16 模式，pen）、ROP3（PatBlt/DIB blit 真值表）、
    DIB blit 目標矩形（StretchDIBits/DIBBitBlt/SetDIBitsToDevice）、
    flood fill、SaveDC/RestoreDC 狀態堆疊、Escape MFCOMMENT(15)
    私有註解忽略（Microsoft Draw MrEd 實測）。其餘記錄跳過並於
    error 明標（仍回圖）。記錄文法依 MS-WMF 參數序（多為 y,x 反序）。"""
    pos = 0
    bbox = None
    inch = 1440
    if data[:4] == b"\xd7\xcd\xc6\x9a":
        left, top, right, bottom, inch = struct.unpack_from(
            "<hhhhH", data, 6)
        bbox = (left, top, right, bottom)
        pos = 22
    if pos + 18 > len(data):
        return None, None, None, "WMF header 截斷"
    _type, _hsize, _ver, _fsize, _nobj, _maxrec, _params = \
        struct.unpack_from("<HHHIHHH", data, pos)
    pos += 18
    if bbox:
        w = max(1, round((bbox[2] - bbox[0]) / inch * 96))
        h = max(1, round((bbox[3] - bbox[1]) / inch * 96))
    else:
        w = h = 320
    scale = min(1.0, 1024 / max(w, h))
    w, h = max(1, int(w * scale)), max(1, int(h * scale))
    rgba = bytearray(w * h * 4)
    state = dict(
        win_org=(0, 0), win_ext=(w, h), view_org=(0, 0), view_ext=None,
        pen=dict(kind="pen", style=0, width=1, color=(0, 0, 0)),
        brush=dict(kind="brush", style=0, color=(255, 255, 255),
                   hatch=0),
        font=dict(kind="font", height=0, face=""),
        text_color=(0, 0, 0), bk_color=(255, 255, 255), bk_mode=1,
        text_align=0, rop2=13, polyfill=1, cur=(0, 0),
        clip=None)          # clip: None 或 (x0,y0,x1,y1) 裝置座標
    objects = {}
    dc_stack = []
    unsupported = []

    def map_pt(x, y):
        vx, vy = state["view_org"]
        vw, vh = state["view_ext"] if state["view_ext"] else (w, h)
        wo, we = state["win_org"], state["win_ext"]
        px = vx + (x - wo[0]) * vw / we[0] if we[0] else x
        py = vy + (y - wo[1]) * vh / we[1] if we[1] else y
        return px, py

    def rop2_apply(dest, src, mode):
        # R2_*：1 BLACK,2 NOTMERGEPEN,3 MASKNOTPEN,4 NOTCOPYPEN,
        # 5 MASKPENNOT,6 NOT,7 XORPEN,8 NOTMASKPEN,9 MASKPEN,
        # 10 NOTXORPEN,11 NOP,12 MERGENOTPEN,13 COPYPEN,
        # 14 MERGEPENNOT,15 MERGEPEN,16 WHITE
        if mode == 1:
            return 0
        if mode == 2:
            return (~(dest | src)) & 0xFF
        if mode == 3:
            return dest & (~src & 0xFF)
        if mode == 4:
            return ~src & 0xFF
        if mode == 5:
            return (~dest & 0xFF) & src
        if mode == 6:
            return ~dest & 0xFF
        if mode == 7:
            return dest ^ src
        if mode == 8:
            return (~(dest & src)) & 0xFF
        if mode == 9:
            return dest & src
        if mode == 10:
            return (~(dest ^ src)) & 0xFF
        if mode == 11:
            return dest
        if mode == 12:
            return dest | (~src & 0xFF)
        if mode == 14:
            return (~dest & 0xFF) | src
        if mode == 15:
            return dest | src
        if mode == 16:
            return 0xFF
        return src                      # 13 COPYPEN 與未知值

    def put(x, y, color, use_rop2=False):
        x, y = int(round(x)), int(round(y))
        if color is None or not (0 <= x < w and 0 <= y < h):
            return
        clip = state["clip"]
        if clip and not (clip[0] <= x < clip[2]
                         and clip[1] <= y < clip[3]):
            return
        o = (y * w + x) * 4
        if use_rop2 and state["rop2"] != 13:
            dest = tuple(rgba[o:o + 3]) if rgba[o + 3] else (255, 255, 255)
            rgba[o:o + 4] = bytes(
                [rop2_apply(dest[c], color[c], state["rop2"])
                 for c in range(3)] + [255])
        else:
            rgba[o:o + 4] = bytes((color[0], color[1], color[2], 255))

    def brush_color_at(x, y):
        """目前 brush 在裝置座標 (x,y) 的顏色（hatch 圖案/透明）。"""
        br = state["brush"]
        if br["color"] is None:
            return None
        if br.get("style") == 2:       # BS_HATCHED
            hatch = br.get("hatch", 0)
            on = {0: y % 8 == 0, 1: x % 8 == 0,
                  2: (x + y) % 8 == 0, 3: (x - y) % 8 == 0,
                  4: x % 8 == 0 or y % 8 == 0,
                  5: (x + y) % 8 == 0 or (x - y) % 8 == 0}.get(
                      hatch, True)
            if on:
                return br["color"]
            return state["bk_color"] if state["bk_mode"] == 2 else None
        return br["color"]

    def fill_span(y, x0, x1):
        for xx in range(max(0, x0), min(w, x1)):
            put(xx, y, brush_color_at(xx, y))

    def fill_poly(pts):
        if len(pts) < 3 or state["brush"]["color"] is None:
            return
        ys = [p[1] for p in pts]
        winding = state["polyfill"] == 2
        for yy in range(max(0, int(min(ys))), min(h, int(max(ys)) + 1)):
            nodes = []
            for k in range(len(pts)):
                x1, y1 = pts[k]
                x2, y2 = pts[(k + 1) % len(pts)]
                if y1 == y2:
                    continue
                if min(y1, y2) <= yy + 0.5 < max(y1, y2):
                    nodes.append((x1 + (yy + 0.5 - y1) * (x2 - x1)
                                  / (y2 - y1), 1 if y2 > y1 else -1))
            nodes.sort()
            if winding:
                acc = 0
                for k in range(len(nodes) - 1):
                    acc += nodes[k][1]
                    if acc != 0:
                        fill_span(yy, int(round(nodes[k][0])),
                                  int(round(nodes[k + 1][0])))
            else:
                for k in range(0, len(nodes) - 1, 2):
                    fill_span(yy, int(round(nodes[k][0])),
                              int(round(nodes[k + 1][0])))

    def draw_line(p1, p2, color, width=1):
        if color is None:
            return
        steps = max(1, int(max(abs(p2[0] - p1[0]), abs(p2[1] - p1[1]))))
        for k in range(steps + 1):
            x = p1[0] + (p2[0] - p1[0]) * k / steps
            y = p1[1] + (p2[1] - p1[1]) * k / steps
            for dy in range(width):
                for dx in range(width):
                    put(x + dx, y + dy, color, use_rop2=True)

    def outline(pts, color, width=1, close=True):
        rng = range(len(pts)) if close else range(len(pts) - 1)
        for k in rng:
            draw_line(pts[k], pts[(k + 1) % len(pts)], color, width)

    def shape(pts):
        fill_poly(pts)
        pen = state["pen"]
        if pen["color"] is not None:
            outline(pts, pen["color"], pen["width"])

    def ellipse_pts(l_, t_, r_, b_, a0=None, a1=None):
        import math
        cx, cy = map_pt((l_ + r_) / 2, (t_ + b_) / 2)
        rx = abs(map_pt(r_, t_)[0] - map_pt(l_, t_)[0]) / 2
        ry = abs(map_pt(l_, b_)[1] - map_pt(l_, t_)[1]) / 2
        if a0 is None:
            a0, a1 = 0.0, 2 * math.pi
        steps = max(24, int(48 * abs(a1 - a0) / (2 * math.pi)) + 1)
        return [(cx + rx * math.cos(a0 + (a1 - a0) * k / steps),
                 cy + ry * math.sin(a0 + (a1 - a0) * k / steps))
                for k in range(steps + 1)], (cx, cy)

    def colorref(v):
        return (v & 0xFF, (v >> 8) & 0xFF, (v >> 16) & 0xFF)

    def alloc(obj):
        slot = next((k for k in range(4096) if k not in objects), 0)
        objects[slot] = obj
        return slot

    def rop3_apply(rop, pat, src, dest):
        # ROP3 高位元組為 (P,S,D) 真值表
        table = (rop >> 16) & 0xFF
        out = []
        for c in range(3):
            val = 0
            for bit in range(8):
                idx = (((pat[c] >> bit) & 1) << 2
                       | ((src[c] >> bit) & 1) << 1
                       | ((dest[c] >> bit) & 1))
                if (table >> idx) & 1:
                    val |= 1 << bit
            out.append(val)
        return tuple(out)

    def blit(dst_rect, src_rgba, src_w, src_h, src_rect, rop):
        """DIB 貼上裝置矩形（最近鄰縮放＋ROP3）；src_rgba 可為 None
        （僅 pattern/dest 型 ROP，如 PATCOPY/BLACKNESS）。"""
        dx, dy, dw, dh = dst_rect
        sx, sy, sw, sh = src_rect
        pat = state["brush"]["color"] or (0, 0, 0)
        for yy in range(max(0, dy), min(h, dy + dh)):
            for xx in range(max(0, dx), min(w, dx + dw)):
                if src_rgba is not None and sw and sh and dw and dh:
                    ux = sx + int((xx - dx) * sw / dw)
                    uy = sy + int((yy - dy) * sh / dh)
                    if not (0 <= ux < src_w and 0 <= uy < src_h):
                        continue
                    o = (uy * src_w + ux) * 4
                    if not src_rgba[o + 3]:
                        continue
                    src = tuple(src_rgba[o:o + 3])
                else:
                    src = (0, 0, 0)
                oo = (yy * w + xx) * 4
                dest = tuple(rgba[oo:oo + 3]) if rgba[oo + 3] \
                    else (255, 255, 255)
                put(xx, yy, rop3_apply(rop, pat, src, dest))

    _FONT3X5 = {
        " ": ("000", "000", "000", "000", "000"),
        "A": ("010", "101", "111", "101", "101"),
        "B": ("110", "101", "110", "101", "110"),
        "C": ("011", "100", "100", "100", "011"),
        "D": ("110", "101", "101", "101", "110"),
        "E": ("111", "100", "110", "100", "111"),
        "F": ("111", "100", "110", "100", "100"),
        "G": ("011", "100", "101", "101", "011"),
        "H": ("101", "101", "111", "101", "101"),
        "I": ("111", "010", "010", "010", "111"),
        "J": ("001", "001", "001", "101", "010"),
        "K": ("101", "110", "100", "110", "101"),
        "L": ("100", "100", "100", "100", "111"),
        "M": ("101", "111", "111", "101", "101"),
        "N": ("101", "111", "111", "111", "101"),
        "O": ("010", "101", "101", "101", "010"),
        "P": ("110", "101", "110", "100", "100"),
        "Q": ("010", "101", "101", "110", "011"),
        "R": ("110", "101", "110", "101", "101"),
        "S": ("011", "100", "010", "001", "110"),
        "T": ("111", "010", "010", "010", "010"),
        "U": ("101", "101", "101", "101", "111"),
        "V": ("101", "101", "101", "101", "010"),
        "W": ("101", "101", "111", "111", "101"),
        "X": ("101", "101", "010", "101", "101"),
        "Y": ("101", "101", "010", "010", "010"),
        "Z": ("111", "001", "010", "100", "111"),
        "0": ("111", "101", "101", "101", "111"),
        "1": ("010", "110", "010", "010", "111"),
        "2": ("110", "001", "010", "100", "111"),
        "3": ("110", "001", "010", "001", "110"),
        "4": ("101", "101", "111", "001", "001"),
        "5": ("111", "100", "110", "001", "110"),
        "6": ("011", "100", "110", "101", "010"),
        "7": ("111", "001", "010", "010", "010"),
        "8": ("010", "101", "010", "101", "010"),
        "9": ("010", "101", "011", "001", "110"),
        ".": ("000", "000", "000", "000", "010"),
        ",": ("000", "000", "000", "010", "100"),
        ":": ("000", "010", "000", "010", "000"),
        ";": ("000", "010", "000", "010", "100"),
        "!": ("010", "010", "010", "000", "010"),
        "?": ("110", "001", "010", "000", "010"),
        "'": ("010", "010", "000", "000", "000"),
        '"': ("101", "101", "000", "000", "000"),
        "-": ("000", "000", "111", "000", "000"),
        "+": ("000", "010", "111", "010", "000"),
        "/": ("001", "001", "010", "100", "100"),
        "\\": ("100", "100", "010", "001", "001"),
        "(": ("001", "010", "010", "010", "001"),
        ")": ("100", "010", "010", "010", "100"),
        "%": ("101", "001", "010", "100", "101"),
        "$": ("011", "110", "010", "011", "110"),
        "#": ("101", "111", "101", "111", "101"),
        "@": ("010", "101", "101", "100", "011"),
        "&": ("010", "101", "010", "101", "011"),
        "*": ("101", "010", "101", "000", "000"),
        "=": ("000", "111", "000", "111", "000"),
        "<": ("001", "010", "100", "010", "001"),
        ">": ("100", "010", "001", "010", "100"),
        "_": ("000", "000", "000", "000", "111"),
        "|": ("010", "010", "010", "010", "010"),
    }

    def draw_text(x, y, text):
        """文字近似繪製（3x5 點陣字；字型度量為近似，明標 partial）。
        (x,y) 為邏輯座標；依 font height 換算裝置像素高。"""
        if not text:
            return
        dx0, dy0 = map_pt(x, y)
        fh = abs(state["font"].get("height") or 0)
        vw, vh = state["view_ext"] if state["view_ext"] else (w, h)
        sy = vh / state["win_ext"][1] if state["win_ext"][1] else 1
        px_h = max(5, int(round(fh * abs(sy)))) if fh else 10
        cell_h = max(1, px_h // 5)
        cell_w = max(1, int(round(cell_h * 0.8)))
        adv = cell_w * 4
        total = adv * len(text) - cell_w
        align = state["text_align"] & 6
        if align == 6:                  # TA_CENTER
            dx0 -= total / 2
        elif align == 2:                # TA_RIGHT
            dx0 -= total
        if state["bk_mode"] == 2:       # OPAQUE
            for yy in range(int(dy0), int(dy0) + cell_h * 5):
                for xx in range(int(dx0), int(dx0) + total):
                    put(xx, yy, state["bk_color"])
        for ci, ch in enumerate(text.upper()):
            glyph = _FONT3X5.get(ch, _FONT3X5["?"])
            for gy in range(5):
                for gx in range(3):
                    if glyph[gy][gx] == "1":
                        for yy in range(cell_h):
                            for xx in range(cell_w):
                                put(dx0 + ci * adv + gx * cell_w + xx,
                                    dy0 + gy * cell_h + yy,
                                    state["text_color"])
        unsupported.append("text-approx-font")

    while pos + 6 <= len(data):
        size, func = struct.unpack_from("<IH", data, pos)
        if size < 3 or pos + size * 2 > len(data):
            unsupported.append("record-truncated")
            break
        params = data[pos + 6:pos + size * 2]
        words = [struct.unpack_from("<h", params, 2 * k)[0]
                 for k in range(len(params) // 2)]
        pos += size * 2
        if func == 0x0000:
            break
        elif func == 0x001E:            # SaveDC
            dc_stack.append({k: (dict(v) if isinstance(v, dict) else v)
                             for k, v in state.items()})
        elif func == 0x0127:            # RestoreDC nSavedDC（-1=上一層）
            n = words[0] if words else -1
            pops = -n if n < 0 else max(0, len(dc_stack) - n + 1)
            for _ in range(min(pops, len(dc_stack))):
                state = dc_stack.pop()
        elif func == 0x020B and len(words) >= 2:  # SetWindowOrg y,x
            state["win_org"] = (words[1], words[0])
        elif func == 0x020C and len(words) >= 2:  # SetWindowExt y,x
            state["win_ext"] = (words[1], words[0])
        elif func == 0x020D and len(words) >= 2:  # SetViewportOrg
            state["view_org"] = (words[1], words[0])
        elif func == 0x020E and len(words) >= 2:  # SetViewportExt
            state["view_ext"] = (words[1], words[0])
        elif func == 0x020F and len(words) >= 2:  # OffsetWindowOrg
            wo = state["win_org"]
            state["win_org"] = (wo[0] + words[1], wo[1] + words[0])
        elif func == 0x0210 and len(words) >= 2:  # OffsetViewportOrg
            vo = state["view_org"]
            state["view_org"] = (vo[0] + words[1], vo[1] + words[0])
        elif func == 0x0106:            # SetPolyFillMode
            state["polyfill"] = words[0] if words else 1
        elif func == 0x0104:            # SetROP2
            state["rop2"] = words[0] if words else 13
        elif func == 0x0102:            # SetBkMode 1=transparent 2=opaque
            state["bk_mode"] = words[0] if words else 1
        elif func == 0x012E:            # SetTextAlign
            state["text_align"] = words[0] if words else 0
        elif func == 0x0201 and len(params) >= 4:  # SetBkColor
            state["bk_color"] = colorref(
                struct.unpack_from("<I", params, 0)[0])
        elif func == 0x0209 and len(params) >= 4:  # SetTextColor
            state["text_color"] = colorref(
                struct.unpack_from("<I", params, 0)[0])
        elif func == 0x02FA:            # CreatePenIndirect
            style = words[0] if words else 0
            width = words[1] if len(words) > 1 else 1
            col = struct.unpack_from("<I", params, 6)[0] \
                if len(params) >= 10 else 0
            alloc(dict(kind="pen", style=style, width=max(1, width),
                       color=None if style == 5 else colorref(col)))
        elif func == 0x02FC:            # CreateBrushIndirect
            style = words[0] if words else 0
            col = struct.unpack_from("<I", params, 2)[0] \
                if len(params) >= 6 else 0
            hatch = words[3] if len(words) > 3 else 0
            alloc(dict(kind="brush", style=style, hatch=hatch,
                       color=None if style == 1 else colorref(col)))
        elif func == 0x02FB:            # CreateFontIndirect LOGFONT
            height = words[0] if words else 0
            face = params[18:50].split(b"\x00")[0].decode(
                "latin1", "replace") if len(params) > 18 else ""
            alloc(dict(kind="font", height=height,
                       weight=words[4] if len(words) > 4 else 400,
                       italic=bool(params[10]) if len(params) > 10
                       else False, face=face))
        elif func == 0x06FF:            # CreateRegion（Region 物件）
            # 文法：Reserved,ObjectType=6,Count,RegionSize,
            # Bound L,T,R,B，Rectangles[]（L,T,R,B）
            rects = []
            if len(words) >= 8:
                cnt = words[2]
                for k in range(cnt):
                    at = 8 + 4 * k
                    if at + 3 < len(words):
                        rects.append(tuple(words[at:at + 4]))
            if rects:
                alloc(dict(kind="region", rects=rects))
            else:
                unsupported.append("createregion-parse")
                alloc(dict(kind="region", rects=[]))
        elif func == 0x012D:            # SelectObject
            obj = objects.get(words[0]) if words else None
            if obj and obj["kind"] in ("pen", "brush", "font"):
                state[obj["kind"]] = obj
        elif func == 0x01F0:            # DeleteObject
            if words:
                objects.pop(words[0], None)
        elif func in (0x0324, 0x0538) and words:  # Polygon/PolyPolygon
            if func == 0x0324:
                counts = [words[0]]
                pts_words = words[1:]
            else:
                counts = words[1:1 + words[0]]
                pts_words = words[1 + words[0]:]
            idx = 0
            for cnt in counts:
                pts = [map_pt(pts_words[idx + 2 * k],
                              pts_words[idx + 2 * k + 1])
                       for k in range(cnt)
                       if idx + 2 * k + 1 < len(pts_words)]
                idx += 2 * cnt
                shape(pts)
        elif func == 0x041B and len(words) >= 4:  # Rectangle b,r,t,l
            b_, r_, t_, l_ = words[:4]
            shape([map_pt(l_, t_), map_pt(r_, t_), map_pt(r_, b_),
                   map_pt(l_, b_)])
        elif func == 0x061C and len(words) >= 6:  # RoundRect
            _eh, _ew, b_, r_, t_, l_ = words[:6]
            shape([map_pt(l_, t_), map_pt(r_, t_), map_pt(r_, b_),
                   map_pt(l_, b_)])     # 圓角近似直角（明標於報告）
            unsupported.append("roundrect-corner-approx")
        elif func == 0x0418 and len(words) >= 4:  # Ellipse
            b_, r_, t_, l_ = words[:4]
            pts, _c = ellipse_pts(l_, t_, r_, b_)
            shape(pts)
        elif func in (0x0817, 0x081A, 0x0830) and len(words) >= 8:
            # Arc/Pie/Chord：yEnd,xEnd,yStart,xStart,b,r,t,l
            import math
            ye, xe, ys, xs, b_, r_, t_, l_ = words[:8]
            cx, cy = (l_ + r_) / 2, (t_ + b_) / 2
            a_start = math.atan2(ys - cy, xs - cx)
            a_end = math.atan2(ye - cy, xe - cx)
            # GDI 逆時針（邏輯座標 y 向下時視覺順時針）掃掠
            while a_end <= a_start:
                a_end += 2 * math.pi
            pts, center = ellipse_pts(l_, t_, r_, b_, a_start, a_end)
            if func == 0x0817:          # Arc：只描邊
                pen = state["pen"]
                if pen["color"] is not None:
                    outline(pts, pen["color"], pen["width"], close=False)
            elif func == 0x081A:        # Pie：扇形
                shape([center] + pts)
            else:                       # Chord：弦形
                shape(pts)
        elif func == 0x0214 and len(words) >= 2:  # MoveTo y,x
            state["cur"] = (words[1], words[0])
        elif func == 0x0213 and len(words) >= 2:  # LineTo y,x
            nxt = (words[1], words[0])
            pen = state["pen"]
            draw_line(map_pt(*state["cur"]), map_pt(*nxt),
                      pen["color"], pen["width"])
            state["cur"] = nxt
        elif func == 0x0325 and words:  # Polyline
            cnt = words[0]
            pts = [map_pt(words[1 + 2 * k], words[2 + 2 * k])
                   for k in range(cnt) if 2 + 2 * k < len(words)]
            pen = state["pen"]
            outline(pts, pen["color"], pen["width"], close=False)
        elif func == 0x041F and len(words) >= 4:  # SetPixel color,y,x
            col = colorref(struct.unpack_from("<I", params, 0)[0])
            put(*map_pt(words[3], words[2]), col, use_rop2=True)
        elif func in (0x0419, 0x0548) and len(words) >= 4:
            # FloodFill color,y,x / ExtFloodFill type,color,y,x
            if func == 0x0419:
                col = colorref(struct.unpack_from("<I", params, 0)[0])
                sx, sy = map_pt(words[3], words[2])
                fill_type = 0
            else:
                fill_type = words[0]
                col = colorref(struct.unpack_from("<I", params, 2)[0])
                sx, sy = map_pt(words[4], words[3]) \
                    if len(words) >= 5 else (0, 0)
            sx, sy = int(round(sx)), int(round(sy))
            if 0 <= sx < w and 0 <= sy < h:
                o0 = (sy * w + sx) * 4
                target = tuple(rgba[o0:o0 + 3]) if rgba[o0 + 3] \
                    else (255, 255, 255)
                seen = {(sx, sy)}
                stack = [(sx, sy)]
                while stack:
                    x, y = stack.pop()
                    oo = (y * w + x) * 4
                    cur_c = tuple(rgba[oo:oo + 3]) if rgba[oo + 3] \
                        else (255, 255, 255)
                    if fill_type == 1:  # FLOODFILLSURFACE：填同色面
                        if cur_c != target:
                            continue
                    elif cur_c == col:  # FLOODFILLBORDER：至邊界色
                        continue
                    put(x, y, brush_color_at(x, y))
                    for nx, ny in ((x + 1, y), (x - 1, y),
                                   (x, y + 1), (x, y - 1)):
                        if 0 <= nx < w and 0 <= ny < h \
                                and (nx, ny) not in seen:
                            seen.add((nx, ny))
                            stack.append((nx, ny))
        elif func == 0x0521 and words:  # TextOut count,str,y,x
            cnt = words[0]
            text = params[2:2 + cnt].decode("latin1", "replace")
            at = 2 + cnt + (cnt % 2)
            if at + 4 <= len(params):
                ty, tx = struct.unpack_from("<hh", params, at)
                draw_text(tx, ty, text)
        elif func == 0x0A32 and len(words) >= 4:  # ExtTextOut
            ty, tx, cnt, options = words[:4]
            at = 8
            if options & 0x0006:        # ETO_OPAQUE|ETO_CLIPPED rect
                at += 8
            text = params[at:at + cnt].decode("latin1", "replace")
            draw_text(tx, ty, text)
        elif func in (0x012B, 0x012A, 0x0228, 0x0429, 0x012C):
            # PaintRegion/InvertRegion/FillRegion/FrameRegion/
            # SelectClipRegion
            if func in (0x012B, 0x012A, 0x012C):
                region = objects.get(words[0]) if words else None
                brush_obj = state["brush"]
            elif func == 0x0228:        # FillRegion brush,region
                brush_obj = objects.get(words[0]) if words else None
                region = objects.get(words[1]) if len(words) > 1 else None
            else:                       # FrameRegion h,w,brush,region
                brush_obj = objects.get(words[2]) if len(words) > 2 \
                    else None
                region = objects.get(words[3]) if len(words) > 3 else None
            if not region or region.get("kind") != "region":
                unsupported.append(hex(func) + "-no-region")
            elif func == 0x012C:
                if region["rects"]:
                    pts = [map_pt(r[0], r[1]) + map_pt(r[2], r[3])
                           for r in region["rects"]]
                    state["clip"] = (int(min(p[0] for p in pts)),
                                     int(min(p[1] for p in pts)),
                                     int(max(p[2] for p in pts)),
                                     int(max(p[3] for p in pts)))
                    if len(region["rects"]) > 1:
                        unsupported.append("clip-region-bbox-approx")
                else:
                    state["clip"] = None
            else:
                saved = state["brush"]
                if brush_obj and brush_obj.get("kind") == "brush":
                    state["brush"] = brush_obj
                for (l_, t_, r_, b_) in region["rects"]:
                    x0, y0 = map_pt(l_, t_)
                    x1, y1 = map_pt(r_, b_)
                    if func == 0x012A:  # InvertRegion
                        for yy in range(max(0, int(y0)),
                                        min(h, int(y1))):
                            for xx in range(max(0, int(x0)),
                                            min(w, int(x1))):
                                oo = (yy * w + xx) * 4
                                dest = tuple(rgba[oo:oo + 3]) \
                                    if rgba[oo + 3] else (255, 255, 255)
                                put(xx, yy, tuple(255 - c for c in dest))
                    elif func == 0x0429:  # FrameRegion 邊框
                        bw = max(1, int(round(abs(
                            map_pt(words[1], 0)[0]
                            - map_pt(0, 0)[0])))) if len(words) > 1 else 1
                        for yy in range(max(0, int(y0)),
                                        min(h, int(y1))):
                            for xx in range(max(0, int(x0)),
                                            min(w, int(x1))):
                                if xx < x0 + bw or xx >= x1 - bw \
                                        or yy < y0 + bw or yy >= y1 - bw:
                                    put(xx, yy, brush_color_at(xx, yy))
                    else:
                        for yy in range(max(0, int(y0)),
                                        min(h, int(y1))):
                            fill_span(yy, int(x0), int(x1))
                state["brush"] = saved
        elif func in (0x0416, 0x0415) and len(words) >= 4:
            # IntersectClipRect/ExcludeClipRect b,r,t,l（Exclude 近似
            # 為不裁切並明標：矩形差集非單一 clip rect 可表）
            b_, r_, t_, l_ = words[:4]
            x0, y0 = map_pt(l_, t_)
            x1, y1 = map_pt(r_, b_)
            rect = (int(min(x0, x1)), int(min(y0, y1)),
                    int(max(x0, x1)), int(max(y0, y1)))
            if func == 0x0416:
                clip = state["clip"]
                state["clip"] = rect if not clip else (
                    max(clip[0], rect[0]), max(clip[1], rect[1]),
                    min(clip[2], rect[2]), min(clip[3], rect[3]))
            else:
                unsupported.append("excludecliprect-approx")
        elif func == 0x061D and len(words) >= 6:  # PatBlt rop,h,w,y,x
            rop = struct.unpack_from("<I", params, 0)[0]
            dh, dw, dy, dx = words[2], words[3], words[4], words[5]
            x0, y0 = map_pt(dx, dy)
            x1, y1 = map_pt(dx + dw, dy + dh)
            blit((int(x0), int(y0), int(x1 - x0), int(y1 - y0)),
                 None, 0, 0, (0, 0, 0, 0), rop)
        elif func in (0x0B41, 0x0940, 0x0D33):
            # StretchDIBits/DIBBitBlt/SetDIBitsToDevice：真目標矩形
            if func == 0x0B41 and len(words) >= 11:
                rop = struct.unpack_from("<I", params, 0)[0]
                _usage, sh, sw, sy, sx, dh, dw, dy, dx = words[2:11]
                dib_at = 22
            elif func == 0x0940 and len(words) >= 8:
                rop = struct.unpack_from("<I", params, 0)[0]
                sy, sx, dh, dw, dy, dx = words[2:8]
                sw, sh = dw, dh
                dib_at = 16
            elif func == 0x0D33 and len(words) >= 7:
                rop = 0x00CC0020        # SRCCOPY
                _usage, start_scan, num_scans, sy, sx, dy, dx = \
                    words[:7]
                dib_at = 14
                dw = dh = sw = sh = None
            else:
                unsupported.append(hex(func) + "-short")
                continue
            if dib_at + 4 > len(params) or struct.unpack_from(
                    "<I", params, dib_at)[0] not in (40, 12, 108, 124):
                unsupported.append(hex(func) + "-no-dib")
                continue
            src_w, src_h, src_rgba, derr = _fp_decode_dib(params, dib_at)
            if derr or not src_rgba:
                unsupported.append(hex(func) + "-dib-decode")
                continue
            if func == 0x0D33:
                sw, sh = src_w, num_scans
                dw, dh = src_w, num_scans
                sy = start_scan
            x0, y0 = map_pt(dx, dy)
            x1, y1 = map_pt(dx + dw, dy + dh)
            blit((int(round(x0)), int(round(y0)),
                  int(round(x1 - x0)), int(round(y1 - y0))),
                 src_rgba, src_w, src_h, (sx, sy, sw, sh), rop)
        elif func in (0x0922, 0x0B23) and len(words) >= 8:
            # BitBlt/StretchBlt 無來源 DC 資料：僅 pattern/dest 型
            # ROP（BLACKNESS/WHITENESS/DSTINVERT/PATCOPY 等）可繪
            rop = struct.unpack_from("<I", params, 0)[0]
            if func == 0x0922:
                _sy, _sx, dh, dw, dy, dx = words[2:8]
            elif len(words) >= 10:
                _sh, _sw, _sy, _sx, dh, dw, dy, dx = words[2:10]
            else:
                unsupported.append(hex(func))
                continue
            if (rop >> 16) & 0xFF in (0x00, 0xFF, 0x55, 0xF0, 0x0F,
                                      0x5A, 0xA5):
                x0, y0 = map_pt(dx, dy)
                x1, y1 = map_pt(dx + dw, dy + dh)
                blit((int(x0), int(y0), int(x1 - x0), int(y1 - y0)),
                     None, 0, 0, (0, 0, 0, 0), rop)
            else:
                unsupported.append(hex(func) + "-no-source")
        elif func == 0x0626 and words:  # Escape
            if words[0] == 15:          # MFCOMMENT 私有註解，非繪圖
                pass
            else:
                unsupported.append("escape-%d" % words[0])
        elif func in (0x0103, 0x0105, 0x0107, 0x0108, 0x010A, 0x0202,
                      0x0209, 0x0231, 0x0234, 0x0035, 0x00F7, 0x0436,
                      0x0037, 0x0220):
            pass                        # 狀態/調色盤類：不影響子集繪製
        else:
            unsupported.append(hex(func))
    err = None
    if unsupported:
        err = "WMF 部分記錄未支援/近似：" + ",".join(
            sorted(set(unsupported))[:8])
    return w, h, bytes(rgba), err

def _fp_decode_picture(data):
    """BMP/ICO/CUR payload → (w,h,rgba,format,error)。純標準庫，
    不執行樣本；ICO 取最大 entry 並套 AND mask 透明。"""
    fmt = _fp_picture_format(data)
    if fmt == "GIF":
        w, h, rgba, err = _fp_decode_gif(data)
        return w, h, rgba, fmt, err
    if fmt == "JPEG":
        w, h, rgba, err = _fp_decode_jpeg(data)
        return w, h, rgba, fmt, err
    if fmt == "WMF":
        w, h, rgba, err = _fp_decode_wmf(data)
        return w, h, rgba, fmt, err
    if fmt == "BMP":
        bits_off = struct.unpack_from("<I", data, 10)[0]
        # DIB 自 14 起；像素偏移以 bfOffBits 為準時需校正調色盤後位置：
        # _fp_decode_dib 以 header+palette 推 bits，語料 bfOffBits 與
        # 推算一致（量化驗證）；不一致時仍以推算為準並不假裝。
        w, h, rgba, err = _fp_decode_dib(data, 14)
        return w, h, rgba, fmt, err
    if fmt in ("ICO", "CUR"):
        cnt = struct.unpack_from("<H", data, 4)[0]
        best = None
        for k in range(cnt):
            ew, eh = data[6 + 16 * k], data[7 + 16 * k]
            sz, off = struct.unpack_from("<II", data, 6 + 16 * k + 8)
            score = (ew or 256) * (eh or 256)
            if best is None or score > best[0]:
                best = (score, sz, off)
        _score, sz, off = best
        entry = data[off:off + sz]
        if entry[:8] == b"\x89PNG\r\n\x1a\n":
            return None, None, None, fmt, "ICO 內嵌 PNG（明標未支援）"
        w, h, rgba, err = _fp_decode_dib(entry, 0, height_div=2)
        if err:
            return w, h, rgba, fmt, err
        # AND mask：XOR 之後，1bpp、列 4-byte 對齊、由下而上
        dib = struct.unpack_from("<I", entry, 0)[0]
        bpp = struct.unpack_from("<H", entry, 14)[0] if dib >= 40 else \
            struct.unpack_from("<H", entry, 10)[0]
        pal_n = (1 << bpp) if bpp <= 8 else 0
        xor_row = (((w * bpp) + 31) // 32) * 4
        mask_off = dib + pal_n * (4 if dib >= 40 else 3) + xor_row * h
        mask_row = (((w) + 31) // 32) * 4
        rgba = bytearray(rgba)
        for y in range(h):
            base = mask_off + y * mask_row
            if base >= len(entry):
                break
            yy = h - 1 - y
            for x in range(w):
                o = base + x // 8
                if o < len(entry) and (entry[o] >> (7 - x % 8)) & 1:
                    rgba[(yy * w + x) * 4 + 3] = 0
        return w, h, bytes(rgba), fmt, None
    return None, None, None, None, "非 BMP/ICO/GIF/JPEG/WMF payload（明標未解）"


def _fp_tail_after_geometry(stream, geometry):
    """幾何 marker+4×i16 之後的屬性尾段（找不到回 b''）。"""
    if not geometry:
        return b""
    for i in range(len(stream) - 9):
        if stream[i] in (2, 3, 4, 5, 7) and \
                list(struct.unpack_from("<4h", stream, i + 1)) == list(geometry):
            return stream[i + 9:]
    return b""


def _fp_scan_tail_props(tail, sizes):
    """尾段屬性掃描：sizes={prop_id: 值 byte 數或 'str'}，遇 ff 事件/
    終止或未知 id 即停。回 {prop_id: int/str}。"""
    out = {}
    i = 0
    while i < len(tail):
        pid = tail[i]
        if pid == 0xFF or pid not in sizes:
            break
        n = sizes[pid]
        if n == "str":
            if i + 1 >= len(tail):
                break
            ln = tail[i + 1]
            out[pid] = tail[i + 2:i + 2 + ln].decode("latin1", "replace")
            i += 2 + ln
            continue
        if i + 1 + n > len(tail):
            break
        out[pid] = int.from_bytes(tail[i + 1:i + 1 + n], "little")
        i += 1 + n
    return out


_FP_CARDBACK_NAMES = ["Red Checks", "Blue Checks", "Red Hatch",
                      "Blue Hatch", "Robot", "Roses", "Leaves 1",
                      "Leaves 2", "Fish", "Conch", "Castle", "Beach",
                      "Hand"]
_FP_SUIT_NAMES = ["Clubs", "Diamonds", "Hearts", "Spades"]


def _fp_picture_mode(stream, class_name, geometry, pictures):
    """圖片顯示模式（第十四輪 A＋第十五輪 D，證據見
    work_v14/picmode/report.md、work_v15/picresid/report.md）。

    Image：prop 0x0a=0xff 為 Stretch=True（證實）。
    PictureBox：左上原尺寸裁切；prop 0x23 AutoSize 候選推定；
    prop 0x2b DragIcon 為第二張圖（TTT 循序解析 prop43=pic），
    預覽以右下 inset 徽章繪出（設計時標示，非 runtime 顯示）。
    PictureClip：prop 0x07=Rows、0x08=Cols 證實；GraphicCell
    （PICCLIP.VBX PROPINFO：picture 型別、無儲存 offset、預設 0）
    在語料 7/7 串流缺席（循序解析全走完），目前格=預設 0 推定；
    若串流出現 prop 0x09 則採用儲存值。runtime 不可見。
    MhCardDeck：prop 0x0b=CardBack（MHCD200.VBX 列舉 0-12：
    Red Checks..Hand，PROPINFO 預設 0；ICICLE DeckPick 陣列
    index 與值 1-12 逐一對應、index0 缺省=0），缺省有效值 0；
    Value 預設 0=Back（牌背朝上）；真牌面/牌背圖集在同目錄
    MHCARDS.DLL BITMAP 1（962x495，13x5 格、pitch 74x99、
    牌 72x97；列 0-3 花色 A-K、列 4 牌背 0-12）。
    SSRibbon：prop 0x14=AutoSize（THREED.VBX 屬性序 Value/
    GroupNumber/GroupAllowAllUp/PictureUp=0x11/PictureDn/
    PictureDnChange/AutoSize；列舉 0/1=Adjust Picture Size To
    Button/2=Adjust Button Size To Picture，預設 2），語料
    55/55 值 1 且圖與幾何同尺寸（32x32=480twips）。"""
    pics = [p for p in pictures or [] if p.get("width")]
    if class_name == "Image":
        tail = _fp_tail_after_geometry(stream, geometry)
        props = _fp_scan_tail_props(tail, {0x08: 1, 0x0A: 1, 0x0F: 1})
        stretch = props.get(0x0A) == 0xFF
        return dict(kind="image", mode="stretch" if stretch else "natural",
                    stretch=stretch, prop_0a=props.get(0x0A),
                    confidence="證實（屬性+幾何互證）",
                    evidence="prop 0x0a=0xff ⇔ Stretch=True；缺省 False")
    if class_name == "PictureBox":
        tail = _fp_tail_after_geometry(stream, geometry)
        props = _fp_scan_tail_props(
            tail, {0x0A: 1, 0x12: 2, 0x1A: 2, 0x42: 1, 0x62: 1, 0x23: 1,
                   0x24: 1, 0x2D: 1, 0x2E: "str", 0x1E: 1})
        is_wmf = bool(pics and pics[0].get("format") == "WMF")
        drag = [p for p in pictures or []
                if p.get("prop") == 0x2B and p.get("width")]
        return dict(kind="picturebox",
                    mode="stretch-metafile" if is_wmf else "crop-top-left",
                    autosize_candidate=props.get(0x23) == 0xFF,
                    scale_mode=props.get(0x1A),
                    dragicon=bool(drag),
                    dragicon_clean_not_drawn=bool(drag),
                    dragicon_size=([drag[0]["width"], drag[0]["height"]]
                                   if drag else None),
                    confidence="裁切證實；AutoSize 候選推定；"
                               "DragIcon 循序解析 prop43=pic",
                    evidence="prop 0x23=0xff 與幾何≈圖片相關（推定 AutoSize）；"
                             "metafile 依 VB 語意縮放至控制項；"
                             "DragIcon 第二張圖預覽以 inset 徽章繪出")
    if class_name == "VBX:PictureClip":
        rows = cols = 1
        spans = _fp_picture_spans2(stream, 0)
        start = max([p["end"] for p in spans if not p.get("sentinel")],
                    default=None)
        if start is None:
            at = stream.find(b"\xff\x06")
            start = at + 6 if at >= 0 and len(stream) >= at + 6 and \
                struct.unpack_from("<i", stream, at + 2)[0] == 0 else 0
        seg = stream[start:]
        props = _fp_scan_tail_props(seg, {0x07: 2, 0x08: 2, 0x09: 2})
        rows = props.get(0x07, 1) or 1
        cols = props.get(0x08, 1) or 1
        cell_w = cell_h = None
        if pics:
            cell_w = pics[0]["width"] // cols
            cell_h = pics[0]["height"] // rows
        stored = props.get(0x09)
        return dict(kind="pictureclip", mode="graphic-cell",
                    rows=rows, cols=cols, cell_width=cell_w,
                    cell_height=cell_h,
                    graphic_cell=stored if stored is not None else 0,
                    graphic_cell_stored=stored is not None,
                    runtime_visible=False,
                    confidence="Rows/Cols 證實（格尺寸互證）；"
                               "目前格推定（無儲存值，預設 0）",
                    evidence="prop 0x07=Rows、0x08=Cols（u16，缺省 1）；"
                             "GraphicCell 為 PICCLIP.VBX PROPINFO "
                             "picture 型別無儲存 offset、預設 0，"
                             "語料串流 7/7 缺席；runtime 不可見")
    if class_name == "VBX:MhCardDeck":
        tail = _fp_tail_after_geometry(stream, geometry)
        props = _fp_scan_tail_props(
            tail, {0x06: 1, 0x07: 1, 0x09: 2, 0x0A: 1, 0x0B: 1})
        back = props.get(0x0B)
        effective = back if back is not None and 0 <= back <= 12 else 0
        return dict(kind="mhcarddeck", mode="card-back",
                    card_back=back,
                    card_back_effective=effective,
                    card_back_name=_FP_CARDBACK_NAMES[effective],
                    card_back_default=back is None,
                    autosize=props.get(0x0A) == 0xFF,
                    value_suit_props={hex(k): props[k]
                                      for k in (0x06, 0x07) if k in props},
                    face="down（Value 預設 0=Back，MHCD200.VBX 列舉）",
                    atlas=dict(file="MHCARDS.DLL", bitmap_id=1,
                               cols=13, rows=5, pitch=[74, 99],
                               card=[72, 97], back_row=4,
                               back_col=effective),
                    props={hex(k): v for k, v in props.items()},
                    confidence="CardBack 證實（VBX 列舉+串流+DeckPick "
                               "對應）；牌面圖集在 MHCARDS.DLL",
                    evidence="prop 0x0b=CardBack 列舉 0-12（Red Checks.."
                             "Hand，PROPINFO 預設 0，缺省有效值 0）；"
                             "同目錄有 MHCARDS.DLL 時繪真牌背，"
                             "無檔時序號近似明標")
    if class_name == "VBX:SSRibbon":
        tail = _fp_tail_after_geometry(stream, geometry)
        props = {}
        i = 0
        _v31d_tail = False
        # 第三十一輪 D：補 Tag(0x0D str)/Value(0x0E u8)/
        # GroupAllowAllUp(0x10 u8)/PictureDnChange(0x13 u8)
        # （MODEL 序號+型別表證實）；
        # 舊版 tail 遇此三者即 break，其後 AutoSize(0x14)
        # 漏讀（TicTacDrop AutoSize=2、FontMonster=0，各 3 例，
        # appearance 循序文法皆已走完並存值）。
        sizes = {0x0E: 1, 0x0F: 2, 0x10: 1, 0x13: 1, 0x14: 1, 0x15: 1,
                 0x17: 4, 0x18: 2, 0x19: 1}
        while i < len(tail):
            pid = tail[i]
            if pid in (0x11, 0x12):
                # PictureUp/Dn：<i32 len><payload>；0x13
                # PictureDnChange 為 u8（型別表+語料值 0/1，
                # 第三十一輪 D 修正舊版誤當 pic 截斷 AutoSize）
                # （第二十九輪 D：舊版 0x12 當 4-byte 值，
                # 其後 AutoSize 0x14 被截斷，16 例誤判 crop）
                if i + 5 > len(tail):
                    break
                ln = struct.unpack_from("<i", tail, i + 1)[0]
                if ln < 0 or i + 5 + ln > len(tail):
                    break
                props[pid] = ln
                i += 5 + ln
                continue
            if pid == 0x0D:  # Tag str <len><text>
                _v31d_tail = True
                if i + 2 > len(tail) or i + 2 + tail[i + 1] > len(tail):
                    break
                i += 2 + tail[i + 1]
                continue
            if pid not in sizes or i + 1 + sizes[pid] > len(tail):
                break
            props[pid] = int.from_bytes(
                tail[i + 1:i + 1 + sizes[pid]], "little")
            i += 1 + sizes[pid]
        autosize = props.get(0x14)
        _autosize_v31d = bool(autosize is not None and (
            _v31d_tail or any(_k in props for _k in (0x0E, 0x10))))
        if autosize is None:
            # 舊文法 fallback（0x12=4-byte 值/0x13=1-byte）：
            # picture 文法讀不到 AutoSize 時才試，避免合成/
            # 異版串流退步；真樣本 FontMonster 以 picture
            # 文法讀得 AutoSize=0，不走此路（第二十九輪 D）
            _old = {}
            _sizes = {0x0F: 2, 0x12: 4, 0x13: 1, 0x14: 1,
                      0x15: 1, 0x17: 4, 0x18: 2, 0x19: 1}
            _i = 0
            while _i < len(tail):
                _pid = tail[_i]
                if _pid == 0x11:
                    if _i + 5 > len(tail):
                        break
                    _ln = struct.unpack_from(
                        "<i", tail, _i + 1)[0]
                    if _ln < 0 or _i + 5 + _ln > len(tail):
                        break
                    _old[_pid] = _ln
                    _i += 5 + _ln
                    continue
                if _pid not in _sizes or                         _i + 1 + _sizes[_pid] > len(tail):
                    break
                _old[_pid] = int.from_bytes(
                    tail[_i + 1:_i + 1 + _sizes[_pid]], "little")
                _i += 1 + _sizes[_pid]
            if _old.get(0x14) in (0, 1, 2):
                props = {k: v for k, v in _old.items()
                         if k not in (0x11,)}
                props.update({k: v for k, v in
                              ((0x11, props.get(0x11)),)
                              if v is not None})
                autosize = _old.get(0x14)
        mode = {1: "stretch", 2: "natural", 0: "crop-top-left"}.get(
            autosize, "crop-top-left")
        return dict(kind="ssribbon", mode=mode, autosize=autosize,
                    autosize_v31d=_autosize_v31d,
                    autosize_name={0: "0（不調整，推定）",
                                   1: "1 - Adjust Picture Size To Button",
                                   2: "2 - Adjust Button Size To Picture"}
                    .get(autosize),
                    group_number=props.get(0x0F),
                    props={hex(k): v for k, v in props.items()},
                    confidence="AutoSize 證實（THREED.VBX 屬性序+列舉）；"
                               "圖與幾何同尺寸時模式等效",
                    evidence="prop 0x11=PictureUp、0x14=AutoSize"
                             "（預設 2）；語料 55/55 值 1、32x32 圖"
                             "=480twips 幾何")
    return None


def _fp_ne_bitmap_rgba(data, bitmap_id=1):
    """NE 檔案 BITMAP 資源 → (w,h,rgba,err)。靜態解析資源表
    （只讀，不執行）；供 MHCARDS.DLL 牌面圖集等外部 VBX/DLL
    bitmap 提取。找不到回 err 明標。"""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None, None, None, "非 MZ/NE 檔案"
    ne = struct.unpack_from("<H", data, 0x3C)[0]
    if data[ne:ne + 2] != b"NE":
        return None, None, None, "找不到 NE 表頭"
    res_off = struct.unpack_from("<H", data, ne + 0x24)[0]
    p = ne + res_off
    if p + 2 > len(data):
        return None, None, None, "NE 資源表截斷"
    shift = struct.unpack_from("<H", data, p)[0]
    p += 2
    while p + 8 <= len(data):
        rtype, count = struct.unpack_from("<HH", data, p)
        p += 8
        if rtype == 0:
            break
        for _ in range(count):
            if p + 12 > len(data):
                return None, None, None, "NE 資源表截斷"
            off, length, _flags, rid, _h, _u = struct.unpack_from(
                "<HHHHHH", data, p)
            p += 12
            if (rtype & 0x7FFF) == 2 and (rid & 0x7FFF) == bitmap_id:
                blob = data[off << shift:(off << shift) + (length << shift)]
                return _fp_decode_dib(blob, 0)
    return None, None, None, "NE 無 BITMAP id=%d 資源" % bitmap_id


def _fp_mhcards_cell(atlas_rgba, atlas_w, atlas_h, row, col):
    """MHCARDS.DLL 圖集格 → (72,97,rgba)。圖集 962x495、13x5 格、
    pitch 74x99、牌面 72x97（靜態實測）；列 0-3 花色
    （Clubs/Diamonds/Hearts/Spades）A-K、列 4 牌背 0-12。"""
    cw, ch, pitch_x, pitch_y = 72, 97, 74, 99
    if atlas_rgba is None or not (0 <= row < 5 and 0 <= col < 13):
        return None, None, None
    x0, y0 = col * pitch_x, row * pitch_y
    if x0 + cw > atlas_w or y0 + ch > atlas_h:
        return None, None, None
    out = bytearray(cw * ch * 4)
    for y in range(ch):
        src = ((y0 + y) * atlas_w + x0) * 4
        out[y * cw * 4:(y + 1) * cw * 4] = atlas_rgba[src:src + cw * 4]
    return cw, ch, bytes(out)

def _fp_parse_form_head_pictures(stream):
    """表單 head 的 Picture(21)/Icon(23)（推定）：只在 head 前
    512 B 找首個驗證通過或哨兵者，避免 caption/幾何位元組假命中。"""
    out = []
    seen = set()
    for pic in _fp_picture_spans2(stream[:512] + stream[512:], 0):
        if pic["prop"] not in (0x21, 0x23) or pic["start"] >= 512:
            continue
        if pic["prop"] in seen:
            continue
        seen.add(pic["prop"])
        out.append(pic)
        if len(seen) == 2:
            break
    return out


def _fp_runtime_caption_candidates(report):
    """runtime caption 指派對映（第十四輪 B，證據分級，不覆蓋設計值）。

    掃偽 Basic 行首 `.prop_00 = ...` 全部指派（含非字面 RHS；
    is_literal 區分第十三輪字面口徑）。分級：
    D 描述子證實：目標 heap operand 在 id2 模組模板有控制項描述子
      三元組 [0x40xx 類別字][0x8000+index][0] 結尾於 operand
      （descriptor_off = operand-6），index 對到模組表單控制項；
    D2 描述子索引：三元組存在但表單未歸屬，只知 index；
    A 直接索引：ctl_<idx>（operand 0x8000+idx）同表單；
    A2 跨模組 ctl：索引範圍+陣列性+caption 類別唯一歸屬表單（推定），
      不唯一者只保留 index；A 具名控制項：VB2 operand 0x8000+idx
      已由偽 Basic 命名還原真名且在本表單名單（第十五輪 A，
      SL Label1 陣列 24 筆）；
    B 唯一文字（推定）：正規化 & 後與同表單非選單控制項設計
      caption 唯一相同；global_ 目標（他表單物件）不套 B
      （BOGLE 選單同文假陽性實測）；
    C 表單 caption 相同（推定）；G 全域物件身分未解；其餘未對映。
    設計 caption（design_caption / 逐實例 design_captions_by_instance）
    與 runtime 指派值（text/texts/rhs）分開欄位。陣列字面索引解析到
    實例（instance_resolved），變數索引保留 array_index_expr。
    回 {表單或模組名: [候選]}，候選含 segment 供同名模組去重。"""
    import re as _re
    forms_list = (report or {}).get("forms") or []
    forms = {f.get("name"): f for f in forms_list}
    out = {}

    def _norm(s):
        return (s or "").replace("&", "").strip()

    def _design(form, idx, expr):
        """回 (design_caption, by_instance, instance_resolved, array_index)。"""
        recs = [r for r in (form.get("control_records") or [])
                if r.get("index") == idx]
        by_inst = {str(r.get("array_index")): r.get("caption")
                   for r in recs if r.get("array_index") is not None}
        arr = None
        if expr is not None and _re.fullmatch(r"-?\d+", str(expr).strip()):
            arr = int(str(expr).strip())
            for r in recs:
                if r.get("array_index") == arr:
                    return r.get("caption"), by_inst, True, arr
            return None, by_inst, False, arr
        if expr is None and len(recs) == 1:
            return recs[0].get("caption"), by_inst, True, \
                recs[0].get("array_index")
        if expr is None and recs and not by_inst:
            return recs[0].get("caption"), by_inst, True, None
        return None, by_inst, False, None

    for mod in (report or {}).get("modules") or []:
        desc_form_name = mod.get("descriptor_form") or (
            mod.get("name") if mod.get("name") in forms else None)
        form = forms.get(desc_form_name) or {}
        recs = form.get("control_records") or []
        cap_map = {}
        for r in recs:
            if r.get("caption") and "Menu" not in (r.get("class_guess") or ""):
                cap_map.setdefault(_norm(r["caption"]), []).append(r)
        descriptors = mod.get("control_descriptors") or {}
        for proc, lines in (mod.get("pseudo_basic") or {}).items():
            for line in lines:
                m = _re.match(
                    r"\s*([A-Za-z_][\w]*(?:\(([^)]*)\))?)\.prop_00\s*=\s*(.+)$",
                    line)
                if not m:
                    continue
                target, expr, rhs = m.group(1), m.group(2), m.group(3).strip()
                texts = _re.findall(r'"([^"]*)"', rhs)
                cand = {"target": target, "text": texts[0] if texts else "",
                        "texts": texts, "rhs": rhs,
                        "is_literal": bool(texts), "proc": proc,
                        "segment": mod.get("segment"),
                        "module": mod.get("name"),
                        "form": desc_form_name, "tier": None,
                        "confidence": "未解", "control": None,
                        "index": None, "array_index": None,
                        "array_index_expr": expr,
                        "instance_resolved": False,
                        "design_caption": None,
                        "design_captions_by_instance": {},
                        "control_class": None,
                        "prop_semantic": None,
                        "evidence": None}
                base = target.split("(")[0]
                heap_m = _re.fullmatch(
                    r"(?:var_seg\d+|local|global)_([0-9a-fA-F]+)", base)
                ctl_m = _re.fullmatch(r"ctl_(\d+)", base)
                if heap_m and not base.startswith("global_"):
                    desc = descriptors.get(str(int(heap_m.group(1), 16)))
                    if desc:
                        idx = desc.get("index")
                        cand["index"] = idx
                        cand["evidence"] = (
                            f"id2 模板描述子 @{desc.get('descriptor_off')} "
                            f"[{desc.get('class_word'):#06x}]"
                            f"[{0x8000 + idx:#06x}][0000] 結尾於 operand "
                            f"0x{int(heap_m.group(1), 16):x}"
                            + (f"；{mod.get('descriptor_source')}"
                               if mod.get("descriptor_source") else ""))
                        names = form.get("controls") or []
                        if form and idx and 1 <= idx <= len(names):
                            cand.update(
                                tier="D-描述子證實（id2 heap 三元組）",
                                confidence="證實",
                                control=names[idx - 1] or None)
                            (cand["design_caption"],
                             cand["design_captions_by_instance"],
                             cand["instance_resolved"],
                             cand["array_index"]) = _design(form, idx, expr)
                        else:
                            cand.update(
                                tier="D2-描述子索引（表單未歸屬）",
                                confidence="證實（僅 index）")
                if cand["tier"] is None and ctl_m:
                    idx = int(ctl_m.group(1))
                    cand["index"] = idx
                    names = form.get("controls") or []
                    if form and 1 <= idx <= len(names) and names[idx - 1]:
                        cand.update(tier="A-直接索引證實（operand 0x8000+idx）",
                                    confidence="證實",
                                    control=names[idx - 1],
                                    evidence="ctl operand 0x8000+index 同表單")
                        (cand["design_caption"],
                         cand["design_captions_by_instance"],
                         cand["instance_resolved"],
                         cand["array_index"]) = _design(form, idx, expr)
                    else:
                        # 跨模組：索引範圍+陣列性+caption 類別唯一歸屬
                        cands_f = []
                        for f2 in forms_list:
                            names2 = f2.get("controls") or []
                            if not (1 <= idx <= len(names2)
                                    and names2[idx - 1]):
                                continue
                            recs2 = [r for r in
                                     f2.get("control_records") or []
                                     if r.get("index") == idx]
                            if not recs2:
                                continue
                            if expr is not None and not any(
                                    r.get("array_index") is not None
                                    for r in recs2):
                                continue
                            cls = recs2[0].get("class_guess") or ""
                            if not any(k in cls for k in (
                                    "Label", "CommandButton", "OptionButton",
                                    "CheckBox", "Frame", "Menu", "SS")):
                                continue
                            cands_f.append(f2)
                        if len(cands_f) == 1:
                            f2 = cands_f[0]
                            cand.update(
                                tier="A2-跨模組 ctl 唯一歸屬（推定）",
                                confidence="推定", form=f2.get("name"),
                                control=f2["controls"][idx - 1],
                                evidence="唯一表單具此 index+陣列性+"
                                         "caption 類別")
                            (cand["design_caption"],
                             cand["design_captions_by_instance"],
                             cand["instance_resolved"],
                             cand["array_index"]) = _design(f2, idx, expr)
                        else:
                            cand.update(
                                tier="A2-跨模組 ctl 索引（表單未歸屬）",
                                confidence="證實（僅 index）",
                                evidence=f"候選表單 {len(cands_f)} 個")
                if cand["tier"] is None and form and \
                        base in (form.get("controls") or []):
                    # 第十五輪 A：具名控制項（VB2 真名還原）
                    idx = (form.get("controls") or []).index(base) + 1
                    cand["index"] = idx
                    cand.update(
                        tier="A-具名控制項證實（VB2 operand 索引真名）",
                        confidence="證實", control=base,
                        evidence="偽 Basic 目標為本表單控制項真名"
                                 "（operand 0x8000+index 還原）")
                    (cand["design_caption"],
                     cand["design_captions_by_instance"],
                     cand["instance_resolved"],
                     cand["array_index"]) = _design(form, idx, expr)
                if cand["tier"] is None and cand["text"] and \
                        not base.startswith("global_") and \
                        len(cap_map.get(_norm(cand["text"]), [])) == 1:
                    r = cap_map[_norm(cand["text"])][0]
                    cand.update(tier="B-唯一 caption 文字相同（推定）",
                                confidence="推定",
                                control=r.get("name"),
                                index=r.get("index"),
                                array_index=r.get("array_index"),
                                design_caption=r.get("caption"),
                                instance_resolved=True,
                                evidence="runtime 字面值=設計 caption（唯一、"
                                         "非選單）")
                if cand["tier"] is None and cand["text"] and form and \
                        form.get("caption") == cand["text"]:
                    cand.update(tier="C-表單 caption 相同（推定）",
                                confidence="推定", control="(表單本身)",
                                design_caption=form.get("caption"),
                                evidence="runtime 字面值=表單設計 caption")
                if cand["tier"] is None and base.startswith("global_"):
                    # 第十五輪 A 分帶（仍未解不升級）：字面值與某
                    # 表單設計 caption 相等/為其前綴者，候選表單
                    # 明列供判讀（多表單同 caption 時不唯一）
                    _cand_forms = []
                    if cand["text"]:
                        for _f2 in forms_list:
                            _fc = _f2.get("caption") or ""
                            if _fc and (_fc == cand["text"] or
                                        cand["text"].startswith(_fc) or
                                        _fc.startswith(cand["text"])):
                                _cand_forms.append(_f2.get("name"))
                    cand.update(
                        tier="G-全域物件（身分未解）",
                        evidence="global_ 描述子指向他模組物件，"
                                 "符號綁定未解，不猜"
                                 + (f"；字面值近表單 caption，候選表單"
                                    f"{_cand_forms}（推定分帶）"
                                    if _cand_forms else ""))
                    cand["candidate_forms"] = _cand_forms
                # 第十五輪 A：對映類別與 prop_00 語意定案欄。
                # 主+盲 D/A/A2 對映類別僅 Label/CommandButton/
                # OptionButton/Frame（TextBox 0 例，Text 為
                # prop_0b），prop_00=Caption 對此四類證實。
                if cand.get("index") and form:
                    _recs = [r for r in
                             form.get("control_records") or []
                             if r.get("index") == cand["index"]]
                    if _recs:
                        cand["control_class"] = (
                            _recs[0].get("class_guess") or "").replace(
                                "（推定）", "") or None
                if cand.get("control") == "(表單本身)":
                    cand["control_class"] = "Form"
                if cand["control_class"] in (
                        "Label", "CommandButton", "CheckBox",
                        "OptionButton", "Frame", "Menu", "Form"):
                    cand["prop_semantic"] = "Caption（證實）"
                out.setdefault(cand["form"] or mod.get("name"),
                               []).append(cand)
    # B 一致性：同 (segment, 目標) 對到多個不同控制項者降級未對映
    for cands in out.values():
        by_target = {}
        for cand in cands:
            if cand["tier"] and cand["tier"].startswith("B-"):
                key = (cand.get("segment"), cand["target"].split("(")[0])
                by_target.setdefault(key, set()).add(cand["index"])
        for cand in cands:
            if cand["tier"] and cand["tier"].startswith("B-"):
                key = (cand.get("segment"), cand["target"].split("(")[0])
                if len(by_target.get(key, ())) > 1:
                    cand.update(tier="B-矛盾降級（同目標多控制項，未對映）",
                                confidence="未解", control=None,
                                index=None, array_index=None,
                                design_caption=None)
    return out


# --- 第十四輪 C2：外觀屬性循序解析（decoder/GUI 共用同一段）---
# 證據：work_v14/appearance/report.md。屬性串流文法：[類別碼/VBX 名]
# 後接屬性列，每項 [ff] <prop id> <值>，值型別依類別表；結尾
# ff<n> + 2n bytes 事件尾段。循序解析成功（parse_ok）時屬性值為
# 屬性槽錨定（證實）；語意對映（哪個 id 是 BackColor 等）依值域/
# 語境分級，見 _fp_appearance 的 confidence 欄位，不硬猜。
# 型別碼：u8/bool/u16/i16/i32/color/geom8/geom16/str/font/pic
_FP_PROP_TYPES = {}
def _fp_pt(classes, ids, typ):
    for _c in classes:
        for _i in ids:
            _FP_PROP_TYPES[(_c, _i)] = typ
_fp_pt(["Label", "Frame", "CommandButton", "CheckBox", "OptionButton",
        "Form"], [0], "str")
_fp_pt(["Menu"], [3], "str")
_fp_pt(["TextBox", "ComboBox"], [11], "str")
_fp_pt(["VBX:SSCommand", "VBX:SSFrame", "VBX:SSCheck", "VBX:SSOption",
        "VBX:SSPanel"], [11], "str")
_fp_pt(["Form"], [36], "str")
_fp_pt(["FileListBox"], [13], "str")
_fp_pt(["PictureBox"], [46], "str")
_fp_pt(["VBX:SSPanel"], [15], "str")
_fp_pt(["VBX:MhCardDeck"], [17], "str")
_fp_pt(["VBX:MhCardDeck"], [15], "u8")
_fp_pt(["Label", "Frame", "CheckBox", "OptionButton", "Form"], [3, 4],
       "color")
_fp_pt(["TextBox", "ListBox", "ComboBox", "DriveListBox", "DirListBox",
        "FileListBox"], [2, 3], "color")
_fp_pt(["PictureBox"], [1, 4, 31], "color")
_fp_pt(["Shape"], [2, 3, 15], "color")
_fp_pt(["Line", "CommandButton"], [2, 3], "color")
_FP_PROP_TYPES[("CommandButton", 2)] = "u16"
_fp_pt(["VBX:SSPanel", "VBX:SSFrame", "VBX:SSCheck", "VBX:SSOption",
        "VBX:SSCommand", "VBX:SSRibbon"], [3], "color")
_fp_pt(["VBX:SSPanel"], [22], "color")
# 第二十五輪 C：VBX MODEL common 顏色槽型別（probe_vbx_model_v25：
# Label3D Back-4/Fore-5、Grid Back-4、Mh3dLabel Fore-5、
# Spin/CGroupBox/HMeter/MDIChild Back-4；VideoSoftElastic/
# IndexTab 為 custom PROPINFO 顏色槽，預設見 _FP_COLOR_DEFAULT_CUSTOM）
_fp_pt(["VBX:Label3D"], [3, 23], "color")
_fp_pt(["VBX:Grid", "VBX:Spin", "VBX:HMeter", "VBX:MDIChild"],
       [2], "color")
_fp_pt(["VBX:CGroupBox"], [4], "color")
_fp_pt(["VBX:VideoSoftElastic"], [1, 2], "color")
_fp_pt(["VBX:VideoSoftIndexTab"], [25, 26], "color")
_fp_pt(["VBX:Mh3dLabel"], [13], "color")
_fp_pt(["VBX:vsPrinter"], [3], "color")
# 第二十五輪 C：VBX BorderStyle 槽型別（common -29：Grid41/
# GRAPH14/ImageMan18/vsPrinter2；custom PROPINFO：MDIChild14/
# MhInput1；MMControl1 既有 u16、Mh3dLabel28 既有 u8）
_fp_pt(["VBX:Grid"], [41], "u8")
_fp_pt(["VBX:GRAPH", "VBX:MDIChild"], [14], "u8")
_fp_pt(["VBX:ImageMan"], [18], "u8")
_fp_pt(["VBX:vsPrinter"], [2], "u8")
_fp_pt(["VBX:MhInput"], [1], "u8")
_fp_pt(["VBX:MhCardDeck"], [18], "color")
_fp_pt(["Form"], [30], "color")
_fp_pt(["Label", "Frame", "CheckBox", "OptionButton", "PictureBox"],
       [5], "geom8")
_fp_pt(["CommandButton", "TextBox", "ListBox", "ComboBox",
        "DriveListBox", "DirListBox", "FileListBox", "Shape"], [4],
       "geom8")
_fp_pt(["Image"], [3], "geom8")
_fp_pt(["HScrollBar", "VScrollBar"], [2], "geom8")
_fp_pt(["Form"], [5], "geom16")
_fp_pt(["Line"], [3, 4, 5, 6], "i32")
_fp_pt(["Timer"], [3, 7, 8], "i32")
# 第十五輪 E：ClfFld100/TxtWnd 幾何為 ff02 後 prop3（見下），
# MhThreed 幾何 pid 未證（marker2 候選、文法 prop32 先失敗），
# 三者移出 geom4 群組，避免 pid 表假證據。
_fp_pt(["VBX:SSPanel", "VBX:SSFrame", "VBX:SSCheck", "VBX:SSOption",
        "VBX:SSCommand", "VBX:Grid", "VBX:MhInvisible"], [4], "geom8")
# 第十五輪 E：VBX ff02 <4B> 後接幾何（ClfFld100/TxtWnd/HMeter geom3、
# Grid geom4；主+盲 5/5 對齊掃描幾何、HMeter 因此找回幾何）。
# prop2 語意未解，i32 型別為對齊推定；幾何 confidence 因此只計推定
# （文法亦未走完）。MhThreed 幾何 marker2 候選但文法在 prop32
# 先失敗，不加表硬猜。見 work_v15/geom/report.md。
_fp_pt(["VBX:ClfFld100", "VBX:TxtWnd", "VBX:HMeter", "VBX:Grid"],
       [2], "i32")
_fp_pt(["VBX:ClfFld100", "VBX:TxtWnd", "VBX:HMeter"], [3], "geom8")
_fp_pt(["VBX:MMControl"], [7], "geom8")
_fp_pt(["VBX:MhCardDeck", "VBX:GRAPH"], [2], "geom8")
_fp_pt(["VBX:SSRibbon"], [4], "geom8")
_fp_pt(["VBX:CommonDialog"], [37], "geom8")
_fp_pt(["VBX:PictureClip"], [17], "geom16")
_fp_pt(["Label", "TextBox", "Frame", "CheckBox", "OptionButton",
        "PictureBox", "Form", "VBX:SSCommand", "VBX:SSCheck",
        "VBX:SSOption", "VBX:SSFrame"], [12], "font")
# 第二十四輪 C：SSPanel MODEL 序號 11 DragMode/12 DragIcon/
# 13 TabIndex/15 Caption/16 FontName，舊版把 SSPanel 列入
# prop12 font 群組為誤指派（語料 731 例 prop12 未儲存、
# prop16 font 143 例被 appearance 漏讀）。DragIcon 比照
# Image13/Mh3dButn23 計 pic 型別。
_fp_pt(["VBX:SSPanel"], [12], "pic")
# 第二十四輪 C：MODEL FontName 槽補型別（_EXP_VBX_PROP_NAMES
# 序號證實；語料未儲存者亦補，未來樣本儲存時可循序走完）
_fp_pt(["VBX:Mh3dButn", "VBX:MhCommand"], [12], "font")
_fp_pt(["VBX:CGroupBox"], [9], "font")
_fp_pt(["VBX:SSCombo", "VBX:SSDir", "VBX:SSFile"], [14], "font")
_fp_pt(["VBX:SSDrive", "VBX:VideoSoftIndexTab"], [13], "font")
_fp_pt(["VBX:SSList"], [15], "font")
# 第二十四輪 C：Label AutoSize=25（runtime propmap 序號；
# WordWrap=30 型別既有 bool）。語料 Label prop25 未儲存
# （預設 False 稀疏序列化），補型別防未來樣本解析中斷。
_fp_pt(["Label"], [25], "bool")
_fp_pt(["CommandButton", "ListBox"], [11], "font")
for _c, _i in [("Label", 2), ("Image", 1), ("Line", 1), ("Shape", 1),
               ("Menu", 1), ("TextBox", 1), ("Frame", 2),
               ("CheckBox", 2), ("OptionButton", 2), ("ListBox", 1),
               ("ComboBox", 1), ("DriveListBox", 1), ("DirListBox", 1),
               ("FileListBox", 1), ("HScrollBar", 1), ("VScrollBar", 1),
               ("Timer", 1), ("PictureBox", 2), ("VBX:SSCheck", 1),
               ("VBX:SSOption", 1), ("VBX:SSRibbon", 1),
               ("VBX:SSCommand", 1), ("VBX:SSPanel", 1),
               ("VBX:SSFrame", 1), ("VBX:MhCardDeck", 1),
               ("VBX:Grid", 1), ("VBX:GRAPH", 1), ("VBX:MMControl", 1),
               ("VBX:PictureClip", 1), ("VBX:MhInvisible", 1),
               ("VBX:MhThreed", 1), ("VBX:CommonDialog", 1),
               ("VBX:ClfFld100", 1), ("VBX:TxtWnd", 1)]:
    _FP_PROP_TYPES[(_c, _i)] = "u16"
for _c, _i in [("Label", 18), ("Frame", 18), ("CheckBox", 18),
               ("OptionButton", 18), ("TextBox", 18),
               ("CommandButton", 17), ("PictureBox", 18),
               ("ComboBox", 18), ("ListBox", 17), ("DriveListBox", 11),
               ("DirListBox", 11), ("FileListBox", 11),
               ("HScrollBar", 9), ("VScrollBar", 9),
               ("VBX:SSFrame", 20), ("VBX:SSCheck", 20),
               ("VBX:SSOption", 20), ("VBX:SSPanel", 13),
               ("VBX:MhInvisible", 12)]:
    _FP_PROP_TYPES[(_c, _i)] = "u16"
_fp_pt(["Image"], [2], "pic")
_fp_pt(["PictureBox"], [3, 43], "pic")
_fp_pt(["VBX:PictureClip"], [6], "pic")
_fp_pt(["VBX:SSRibbon"], [17], "pic")
_fp_pt(["Form"], [33, 35], "pic")
_fp_pt(["Label"], [10, 19, 20, 31], "u8")
_fp_pt(["Label"], [24, 30], "bool")
_fp_pt(["Form"], [49], "bool")
_FP_PROP_TYPES[("Form", 30)] = "color"
_fp_pt(["CommandButton"], [8, 9, 10, 24], "u8")
_fp_pt(["CommandButton"], [19, 20], "bool")
_fp_pt(["CommandButton"], [25], "str")
_fp_pt(["CommandButton"], [27], "i32")
_fp_pt(["Frame"], [10, 20], "u8")
_fp_pt(["CheckBox"], [10, 19], "u8")
_fp_pt(["OptionButton"], [9, 10, 23], "u8")
_fp_pt(["OptionButton"], [19], "bool")
_fp_pt(["PictureBox"], [9, 10, 11, 28, 30, 36, 42, 45, 48, 64, 66,
                       98], "u8")
_fp_pt(["PictureBox"], [35], "bool")
_fp_pt(["PictureBox"], [26], "u16")
_fp_pt(["Image"], [7, 8, 15], "u8")
_fp_pt(["Image"], [10], "bool")
_fp_pt(["TextBox"], [8, 9, 19, 24, 32, 36, 0], "u8")
_fp_pt(["TextBox"], [23], "bool")
_fp_pt(["TextBox"], [35], "u8")
_fp_pt(["Menu"], [4, 6, 7], "bool")
_fp_pt(["Menu"], [2, 5], "u8")
_fp_pt(["Menu"], [8], "u16")
_fp_pt(["Line"], [7, 10], "u8")
_fp_pt(["Line"], [12], "u16")
_fp_pt(["Shape"], [8, 11, 13, 16, 17], "u8")
_fp_pt(["Shape"], [14], "u16")
_fp_pt(["Form"], [9, 11, 27, 29, 34, 37, 38, 39, 40, 46, 50, 64, 66,
                  98], "u8")
_fp_pt(["Form"], [25, 44, 45], "u16")
_fp_pt(["Form"], [42], "u8")
# 第二十輪 B：Form prop43 u8（推定；WinCraps aboutfrm 零控制項
# 表單 head 尾 2a00 2b00 ff04，2b 後接 00 且其後恰為結束標記，
# 型別比照相鄰 prop42/46 u8，語意未解不指派欄位）
_fp_pt(["Form"], [43], "u8")
_fp_pt(["Form"], [53, 54, 55, 56], "i32")
# 第十七輪 B：Form 28=DrawWidth(u16)/31=DrawMode(u8)/
# 51=HelpContextID(i32)，補齊後 FontMonster 12/12、
# WavSorter 13/13 表單 head 循序走完（probe7 證實）
_fp_pt(["Form"], [28], "u16")
_fp_pt(["Form"], [31], "u8")
_fp_pt(["Form"], [51], "i32")
_fp_pt(["ListBox"], [9, 10, 29], "u8")
_fp_pt(["ListBox"], [28], "u16")
_fp_pt(["ListBox", "ComboBox"], [21, 22], "bool")
_fp_pt(["ComboBox"], [9, 31], "u8")
_fp_pt(["DriveListBox", "DirListBox", "FileListBox"], [9], "u8")
_fp_pt(["HScrollBar", "VScrollBar"], [10, 11, 12, 13, 14], "i16")
_fp_pt(["Timer"], [2], "bool")
_fp_pt(["VBX:SSFrame"], [24, 25, 26], "u8")
_fp_pt(["VBX:SSCommand"], [8, 9, 20, 24, 26, 29], "u8")
# 第十五輪 A：SSCommand prop22=caption str（Subliminal 新版
# THREED 10 例，舊版 prop11）；prop23=圖片（主語料恆 0 與
# 舊 i32=0 相容，Subliminal Picture len>0 payload 走完串流）
_fp_pt(["VBX:SSCommand"], [22], "str")
_fp_pt(["VBX:SSCommand"], [23], "pic")
_FP_PROP_TYPES[("VBX:SSCommand", 20)] = "u16"
_FP_PROP_TYPES[("VBX:SSCommand", 24)] = "u16"
_fp_pt(["VBX:SSOption", "VBX:SSCheck"], [21, 24, 26], "u8")
_fp_pt(["VBX:SSPanel"], [8, 9, 20, 25, 26, 27, 30, 33, 34], "u8")
_fp_pt(["VBX:SSPanel"], [23, 24], "u16")
_fp_pt(["VBX:SSPanel"], [28], "bool")
_fp_pt(["VBX:SSPanel"], [31], "i32")
_fp_pt(["VBX:MhCardDeck"], [6, 7, 11], "u8")
_fp_pt(["VBX:MhCardDeck"], [9], "u16")
_fp_pt(["VBX:MhCardDeck"], [10], "bool")
_fp_pt(["VBX:SSRibbon"], [15, 24], "u16")
_fp_pt(["VBX:SSRibbon"], [18, 23], "pic")
_fp_pt(["VBX:SSRibbon"], [19, 20, 21, 25], "u8")
_fp_pt(["VBX:MMControl"], [6, 10], "u16")
_fp_pt(["VBX:MMControl"], [14], "u8")
_fp_pt(["VBX:PictureClip"], [7, 8], "u16")
_fp_pt(["VBX:CommonDialog"], [26], "bool")
_fp_pt(["VBX:Grid"], [16, 17, 18, 19, 23, 24, 25, 26, 42], "u16")
_fp_pt(["VBX:Grid"], [8, 29, 40, 45], "u8")  # 08=u8 非 u16（v15）
_fp_pt(["VBX:Grid"], [2], "i32")
_fp_pt(["VBX:GRAPH"], [8, 16, 20, 22, 23, 24, 25, 29], "u16")
_fp_pt(["VBX:GRAPH"], [19, 61, 79, 80], "i32")
_fp_pt(["VBX:GRAPH"], [26], "u8")
_fp_pt(["VBX:MhThreed"], [32, 34], "u8")
_fp_pt(["VBX:MhThreed"], [37], "bool")
_fp_pt(["VBX:MhThreed"], [18, 19, 21, 22, 23, 24, 35], "color")
_fp_pt(["VBX:MhThreed"], [25, 26, 27, 28, 30, 39], "u16")
_fp_pt(["Form"], [10, 11], "u8")  # WindowState/MousePointer（v15）
_fp_pt(["Form"], [47], "str")  # VB1 表單尾段名稱字串（v15）
_fp_pt(["TextBox"], [10], "u8")  # Visible 槽（v15）
_fp_pt(["VBX:MhThreed"], [2], "geom8")
_fp_pt(["PictureBox"], [67], "u8")  # ScaleMode=0 後尾槽（v15）
_fp_pt(["PictureBox"], [38], "str")  # Tag 候選（SWATM，v15）
_fp_pt(["Timer"], [6], "i32")  # VB1 設計位置打包（v15）
_fp_pt(["HScrollBar", "VScrollBar"], [6], "u8")
_fp_pt(["Label"], [31], "u8")  # BackStyle 槽（v15 更正，非 10）
_fp_pt(["VBX:MhInvisible"], [5], "geom8")
# 第十六輪：跨語料（主31+盲8+v15新9+v16新44）對齊驗證型別表。
# 方法 work_v16/solve_props2.py：未知 pid 候選寬度試走被阻擋串流，
# 走完數/pid 遞增/值域評分唯一最佳才入表；寬度推定，語意未定名者
# 不指派欄位語意。證據 work_v16/proposed_props2.json。
_fp_pt(["ComboBox"], [12], "font")
_fp_pt(["DirListBox"], [16], "font")
_fp_pt(["DriveListBox"], [16], "font")
_fp_pt(["VBX:CommonDialog"], [5], "font")
_fp_pt(["VBX:Grid"], [10], "font")
_fp_pt(["VBX:SSPanel"], [16], "font")
# 第十九輪 MODEL 更正：SSRibbon prop13=Tag(str)/14=Value(u8)，
# 舊 font 型別為誤判（MODEL pprops 無 FontName）
_fp_pt(["VBX:SSRibbon"], [13], "str")
_fp_pt(["VBX:SSRibbon"], [14], "u8")
_fp_pt(["VBX:vsPrinter"], [4], "font")
_fp_pt(["VBX:MhFileList"], [27], "geom8")
_fp_pt(["VBX:VideoSoftElastic"], [4], "geom8")
_fp_pt(["ComboBox"], [35], "i32")
_fp_pt(["DirListBox"], [28], "i32")
_fp_pt(["DriveListBox"], [28], "i32")
_fp_pt(["FileListBox"], [35], "i32")
_fp_pt(["ListBox"], [35], "i32")
_fp_pt(["Menu"], [12], "i32")
_fp_pt(["PictureBox"], [49], "i32")
_fp_pt(["TextBox"], [37, 38], "i32")
_fp_pt(["VBX:CGroupBox"], [4], "i32")
_fp_pt(["VBX:CommonDialog"], [10, 11], "i32")
_fp_pt(["VBX:Label3D"], [3], "i32")
_fp_pt(["VBX:SSDir"], [4], "i32")
_fp_pt(["VScrollBar"], [21], "i32")
_fp_pt(["CommandButton"], [23], "pic")
_fp_pt(["DirListBox"], [24], "pic")
_fp_pt(["FileListBox"], [31], "pic")
_fp_pt(["Label"], [27], "pic")
_fp_pt(["ListBox"], [25], "pic")
_fp_pt(["CheckBox"], [24], "str")
_fp_pt(["HScrollBar", "VScrollBar"], [19], "str")  # v31D Tag
_fp_pt(["Label"], [29], "str")
_fp_pt(["ListBox"], [27], "str")
_fp_pt(["OptionButton"], [24], "str")
_fp_pt(["Shape"], [10], "str")
_fp_pt(["TextBox"], [33], "str")
_fp_pt(["VBX:CGroupBox"], [0], "str")
_fp_pt(["VBX:MsgBlaster"], [8], "str")
_fp_pt(["VBX:SSCheck"], [22], "str")
_fp_pt(["VBX:SSPanel"], [14], "str")
_fp_pt(["PictureBox"], [29], "u16")
_fp_pt(["VBX:Label3D"], [1], "u16")
_fp_pt(["VBX:VideoSoftElastic"], [3], "u16")
_fp_pt(["ComboBox"], [0, 65], "u8")
_fp_pt(["Label"], [11, 26], "u8")
_fp_pt(["Menu"], [11], "u8")
_fp_pt(["PictureBox"], [32, 50], "u8")
_fp_pt(["VBX:SSCommand"], [10, 25, 27], "u8")
_fp_pt(["VBX:SSFrame"], [22], "u8")
_fp_pt(["VBX:SSPanel"], [35, 36, 37], "u8")
# 第十六輪手動定案（位元組判讀，見 integrate_report）：
# SSOption/SSCheck prop23 u8（值 0，後接 prop24/26）；Option/Check
# prop26 i32、Frame prop25 i32（小整數+ff 重置）；Frame prop24 u8；
# Elastic prop12 help text str、prop36 標籤 str、prop50 底色 i32、
# prop62 VideoSoft 常數尾塊；Label3D/Mh3dButn geom4/caption11/font12；
# Spin/MDIChild geom3；Image prop12 u8、prop13 DragIcon pic。
_fp_pt(["VBX:SSOption", "VBX:SSCheck"], [23], "u8")
_fp_pt(["OptionButton", "CheckBox"], [26], "i32")
_fp_pt(["Frame"], [25], "i32")
_fp_pt(["Frame"], [24], "u8")
_fp_pt(["HScrollBar"], [18], "u8")
_fp_pt(["VBX:SSCommand"], [21], "u8")
_fp_pt(["PictureBox"], [99], "u8")
_fp_pt(["ListBox"], [26], "u8")
_fp_pt(["VBX:SSFrame"], [9], "u8")
_fp_pt(["VBX:VideoSoftElastic"], [12, 36], "str")
_fp_pt(["VBX:VideoSoftElastic"], [50], "i32")
_fp_pt(["VBX:VideoSoftElastic"], [62], "vsblob11")
_fp_pt(["VBX:Label3D", "VBX:Mh3dButn"], [4], "geom8")
_fp_pt(["VBX:Label3D", "VBX:Mh3dButn"], [11], "str")
_fp_pt(["VBX:Label3D"], [12], "font")
_fp_pt(["VBX:Spin", "VBX:MDIChild"], [3], "geom8")
_fp_pt(["VBX:Spin", "VBX:MDIChild"], [2], "i32")
_fp_pt(["VBX:MDIChild"], [7], "str")
_fp_pt(["VBX:vsInForm"], [13], "str")
_fp_pt(["VBX:MhThreed"], [33], "str")
_fp_pt(["Image"], [12], "u8")
_fp_pt(["Image"], [13], "pic")
_FP_FORM_LEVEL_VBX = {"VBX:CSFORM", "VBX:vsInForm", "VBX:MDIChild"}
# 第十六輪第二批（對齊求解第二輪+位元組判讀）：
_fp_pt(["VBX:VideoSoftElastic"], [13, 26, 27, 31, 32], "u16")
_fp_pt(["VBX:VideoSoftElastic"], [24, 29, 30, 37, 40, 41], "u8")
_fp_pt(["Image"], [14], "str")
_fp_pt(["VBX:Spin"], [1, 12, 13, 14, 16], "u16")
_fp_pt(["VBX:Spin"], [15, 17], "u8")
_fp_pt(["HScrollBar"], [21], "i32")
_fp_pt(["VBX:Label3D"], [20, 26], "u16")
_fp_pt(["VBX:Label3D"], [21, 24, 25], "u8")
_fp_pt(["VBX:Label3D"], [27, 28], "pic")
_fp_pt(["VBX:Mh3dButn"], [20], "u16")
_fp_pt(["VBX:Mh3dButn"], [27, 29], "u8")
_fp_pt(["VBX:Mh3dButn"], [23, 24], "pic")
_fp_pt(["VBX:CGroupBox"], [5], "u16")
_fp_pt(["VBX:CGroupBox"], [6], "geom8")
_fp_pt(["VBX:vsInForm"], [2, 3], "i32")
_fp_pt(["VBX:vsInForm"], [7], "font")
_fp_pt(["VBX:vsInForm"], [53], "vsblob11")
# 第十六輪第三批（位元組判讀）：
_fp_pt(["VBX:Label3D"], [23], "i32")
_fp_pt(["VBX:Label3D"], [9, 29], "u8")
_fp_pt(["VBX:vsInForm"], [17, 25, 26, 27], "u8")
_fp_pt(["VBX:vsInForm"], [28, 29, 30, 33], "i32")
_fp_pt(["VBX:vsInForm"], [31], "u16")
_fp_pt(["VBX:CGroupBox"], [15, 16], "u16")
_fp_pt(["VBX:CGroupBox"], [17, 18, 20], "u8")
_fp_pt(["VBX:CGroupBox"], [19], "i32")
# 第十六輪第四批（位元組判讀）：
_fp_pt(["VBX:Mh3dButn"], [25, 26], "u16")
_fp_pt(["VBX:vsInForm"], [35, 36], "u8")
_fp_pt(["VBX:vsInForm"], [37], "u16")
_fp_pt(["VBX:vsInForm"], [38, 39], "i32")
_fp_pt(["VBX:CommonDialog"], [3, 4, 5, 6, 7, 8, 9], "u8")
_fp_pt(["VBX:csPicture"], [4], "geom8")
_fp_pt(["VBX:csPicture"], [9, 10], "str")
_fp_pt(["VBX:csPicture"], [17], "u16")
# 第十五輪 C：runtime 屬性表（VBRUN100/200/300 類別 propmap，
# index=串流 prop id）定案 Enabled/Visible 槽，補齊型別：
# Label/Frame/CheckBox Enabled=9、Visible=10；ComboBox/ListBox
# Enabled=8、Visible=9；Dir/Drive/File Enabled=9、Visible=10；
# H/VScrollBar Enabled=6、Visible=7；Line Visible=7、
# BorderStyle=11；Data(VB3) Enabled=6、Visible=7。
_fp_pt(["Label", "Frame", "CheckBox"], [9], "u8")
_fp_pt(["ComboBox", "ListBox"], [8], "u8")
_fp_pt(["DirListBox", "DriveListBox", "FileListBox"], [10], "u8")
_fp_pt(["HScrollBar", "VScrollBar"], [6, 7], "u8")
_fp_pt(["Line"], [11], "u8")
_fp_pt(["Data"], [6, 7], "u8")
# 第十九輪 A：VBX MODEL pprops 盤點（58 支唯一 VBX 靜態解析，
# work_v19/research_vbx_model.py）：pprops 陣列 index=串流 prop id，
# 負值=共通代碼（-10 Enabled/-11 Visible/-13 Caption/-14 FontName/
# -20 TabIndex）。Enabled/Visible 槽型別 u8（stored 值全語料僅 0，
# 稀疏序列化同內建類別）；font/tab 槽依 MODEL 更正。
_fp_pt(["VBX:SSCheck", "VBX:SSFrame", "VBX:SSOption",
        "VBX:SSCommand", "VBX:SSPanel", "VBX:SSRibbon",
        "VBX:Label3D", "VBX:Mh3dButn", "VBX:Grid"], [8, 9], "u8")
_fp_pt(["VBX:CGroupBox"], [8], "u8")
_fp_pt(["VBX:MhCardDeck", "VBX:MhThreed", "VBX:GRAPH",
        "VBX:Gauge"], [6, 7], "u8")
_fp_pt(["VBX:Spin", "VBX:HMeter"], [7], "u8")
_fp_pt(["VBX:MhInvisible"], [2], "u8")
_fp_pt(["VBX:MMControl"], [4, 14], "u8")
_fp_pt(["VBX:VideoSoftElastic"], [8, 15], "u8")
_fp_pt(["VBX:VideoSoftIndexTab"], [7, 22], "u8")
_fp_pt(["VBX:MDIChild"], [8, 11], "u8")
_fp_pt(["VBX:MhInput"], [5, 32], "u8")
_fp_pt(["VBX:VideoSoftElastic"], [17], "font")
_fp_pt(["VBX:MhThreed"], [11], "font")
_fp_pt(["VBX:MhCardDeck"], [9], "u16")
_fp_pt(["VBX:Grid"], [16], "u16")
_fp_pt(["VBX:MhThreed"], [39], "u16")
_fp_pt(["VBX:VideoSoftElastic"], [13], "u16")
_fp_pt(["VBX:VideoSoftIndexTab"], [20], "u16")
_fp_pt(["VBX:MMControl"], [10], "u16")
_fp_pt(["VBX:Label3D", "VBX:Mh3dButn"], [20], "u16")
_fp_pt(["VBX:Mh3dButn"], [28], "bool")  # MODEL MultiLine（恆255候選定名）
# 第二十輪 B：長尾 VBX MODEL Enabled/Visible 槽型別 u8（證據見
# _FP_EV_MAP 第二十輪註解；stored 值語料盤點見 work_v20/b_form）
_fp_pt(["VBX:vsPrinter"], [9, 12], "u8")
_fp_pt(["VBX:MhTool"], [7, 8], "u8")
_fp_pt(["VBX:MhCommand"], [8, 9], "u8")
_fp_pt(["VBX:MhState"], [6, 7], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [6, 22], "u8")
_fp_pt(["VBX:SSFile", "VBX:SSDir"], [10, 11], "u8")
# 第三十二輪 D：長尾 VBX 文法補齊（隨包 VBX/DLL MODEL pprops
# 靜態解析 + 語料串流整鏈走完，work_v32/d_form/probe_model*.log；
# 樣本/VBX 只靜態不執行）。SSDir/SSFile BorderStyle4 custom
# 預設1（舊 SSDir4=i32 為 solver 寬度誤型，值 0x1e011d01 實為
# 04 01|1d 01|1e ff… 旗標列，幾何 ff06 在後段，舊掃描幾何為
# 垃圾值）；WndStyle35/40/30 i32 塊、FixedHeight u16=18、
# TabIndex u16。SSDrive 無 BorderStyle 槽。SSMenu geom2/
# ForeColor10/Bevel11-12。VBAScroll common-37/38 Left/Top i32
# + 虛擬尺寸 i32 列。Gauge geom2/Back12/Fore13/Inner u16/
# Picture24 pic。ClfFld100（field100.dll MODEL 14 props：
# BackColor2 common-4、TabIndex7、cx/cyField9-12、CharSet13，
# 無 FontName/BorderStyle 槽）。Init geom2+字串列。
# VBMailslots geom1+Action5/MailslotName6/Message9。
# Mh3dButn ForeColor26 color（LabStats 1 例 ff 前綴儲存，
# 舊 u16 型別截斷致 prop0 假失敗、caption 降推定）。
_fp_pt(["VBX:SSDir"], [4], "u8")
_fp_pt(["VBX:SSDir"], [6], "geom8")
_fp_pt(["VBX:SSDir"], [22, 36], "u16")
_fp_pt(["VBX:SSDir"], [28, 29, 32, 33, 38, 44], "u8")
_fp_pt(["VBX:SSDir"], [30, 31, 42], "bool")
_fp_pt(["VBX:SSDir"], [35], "i32")
_fp_pt(["VBX:SSFile"], [4], "u8")
_fp_pt(["VBX:SSFile"], [6], "geom8")
_fp_pt(["VBX:SSFile"], [22, 41], "u16")
_fp_pt(["VBX:SSFile"], [30, 31, 32, 33, 37, 38, 43, 50, 55, 56,
                        59], "u8")
_fp_pt(["VBX:SSFile"], [34, 36, 48, 51, 54], "bool")
_fp_pt(["VBX:SSFile"], [40], "i32")
_fp_pt(["VBX:SSFile"], [53], "str")
_fp_pt(["VBX:SSDrive"], [5], "geom8")
_fp_pt(["VBX:SSDrive"], [21, 31, 35], "u16")
_fp_pt(["VBX:SSDrive"], [26, 27, 29, 33, 41], "u8")
_fp_pt(["VBX:SSDrive"], [28, 36, 37, 38, 39], "bool")
_fp_pt(["VBX:SSDrive"], [30], "i32")
_fp_pt(["VBX:SSMenu"], [2], "geom8")
_fp_pt(["VBX:SSMenu"], [10], "color")
_fp_pt(["VBX:SSMenu"], [11, 12, 13, 15, 16, 17, 18, 19, 20, 23],
       "u8")
_fp_pt(["VBX:VBAScroll"], [1, 2, 5, 6, 7, 11, 12, 13, 17, 18],
       "i32")
_fp_pt(["VBX:VBAScroll"], [10], "u8")
_fp_pt(["VBX:Gauge"], [2], "geom8")
_fp_pt(["VBX:Gauge"], [12, 13], "color")
_fp_pt(["VBX:Gauge"], [14, 15, 16, 17, 18, 19, 20, 25, 27],
       "u16")
_fp_pt(["VBX:Gauge"], [21, 26], "u8")
_fp_pt(["VBX:Gauge"], [22], "bool")
_fp_pt(["VBX:Gauge"], [24], "pic")
_fp_pt(["VBX:ClfFld100"], [7, 9, 10, 11, 12], "u16")
_fp_pt(["VBX:ClfFld100"], [13], "i32")
_fp_pt(["VBX:Init"], [2], "geom8")
_fp_pt(["VBX:Init"], [10, 11, 12, 13], "str")
_fp_pt(["VBX:VBMailslots"], [1], "geom8")
_fp_pt(["VBX:VBMailslots"], [5, 7, 8, 10, 11, 12, 13], "u16")
_fp_pt(["VBX:VBMailslots"], [6, 9], "str")
_fp_pt(["VBX:Mh3dButn"], [26], "color")
_fp_pt(["VBX:csPicture"], [11], "font")
# ComboBox TabStop29 bool（runtime propmap 序號；FontMonster
# 2 例空 Text 後接 TabIndex18/TabStop29/ff00，舊型別表缺
# 29 使空 Text 守衛整鏈驗證失敗、str-overrun 假失敗）
_fp_pt(["ComboBox"], [29], "bool")
_fp_pt(["VBX:SSDrive"], [9, 10], "u8")
_fp_pt(["VBX:ImageMan"], [7, 17], "u8")
_fp_pt(["VBX:CurTimeCtl"], [8], "u8")
_fp_pt(["VBX:StatusBar"], [7], "u8")
_fp_pt(["VBX:MhSpread"], [8, 9], "u8")
_fp_pt(["VBX:MhFileList"], [6, 7], "u8")
_fp_pt(["VBX:MHChart"], [7, 21], "u8")
_fp_pt(["VBX:csPicture"], [22, 25], "u8")
_fp_pt(["VBX:VBMailslots"], [3], "u8")
# 第二十五輪 B：VBX EV 未解串流整鏈走完定案（38 支子集串流
# 逐類驗證，work_v25/b_declare/vbx_streams.json）。
# SSRibbon16=GroupAllowAllUp（MODEL 序號，值 0/255，4/4 走完）；
# SSPanel40/ctCHECK8（Visible 槽）單例整鏈走完、值域合理；
# HMeter12/13=PartsInControl/PartsComplete（MODEL，100/0）；
# MhState geom2+9..13、MDIChild13..16、StatusBar2/3/10/11/18
# （2=BackColor、3=geom、11=font、18 尾槽）皆整鏈走完；
# TxtWnd13 僅定寬度 u16（有號未解，EV 對映仍無 MODEL 不入表）。
_fp_pt(["VBX:SSRibbon"], [16], "u8")
_fp_pt(["VBX:SSPanel"], [40], "u8")
_fp_pt(["VBX:ctCHECK"], [8], "u8")
_fp_pt(["VBX:HMeter"], [12, 13], "u16")
_fp_pt(["VBX:MhState"], [2], "geom8")
_fp_pt(["VBX:MhState"], [9, 11], "u8")
_fp_pt(["VBX:MhState"], [10], "u16")
_fp_pt(["VBX:MhState"], [12], "bool")
_fp_pt(["VBX:MhState"], [13], "i32")
_fp_pt(["VBX:MDIChild"], [13], "i32")
_fp_pt(["VBX:MDIChild"], [14, 15, 16], "u8")
_fp_pt(["VBX:StatusBar"], [2], "color")
_fp_pt(["VBX:StatusBar"], [3], "geom8")
_fp_pt(["VBX:StatusBar"], [10, 18], "u8")
_fp_pt(["VBX:StatusBar"], [18], "u8")
# 第二十六輪 E 新盲測 WinShark（VB1）: 隨包 VBTOOLS.VBX
# （101,392 B，SHA-256 862e4a09…d88b）MODEL pprops 靜態
# 解析（probe_vbtools.log）定早期類別名 MhCard/Threed/
# HScroll/VScroll/Input 序號，與後期 MhCardDeck/MhThreed
# 同序（Threed 40 槽、MhCard 20 槽、H/VScroll 21 槽、
# Input 44 槽字母序即 pid 序）；型別由 WinShark 23 條串流
# 整段走完定案（修前 parse_error 21/21 控制項、修後 0；
# probe_winshark.log）。未儲存槽僅入共通代碼語意型別
# （Index u16/geom/Enabled/Visible/MousePointer/DragMode
# u8、DragIcon pic、TabIndex u16、TabStop bool、Tag str、
# Back/ForeColor color、FontName font），明標；Input
# PassChar23 僅定寬度 1（u8，str 空字串形亦走完，語意
# 歧義明標）、LinkMode17/LinkTimeOut18 u16 整鏈定案、
# TextLen29 i32=32767。VScroll 無盲測串流，MODEL 與
# HScroll 同表對稱入表（未儲存驗證，明標）。
_fp_pt(["VBX:MhCard"], [1, 9], "u16")
_fp_pt(["VBX:MhCard"], [2], "geom8")
_fp_pt(["VBX:MhCard"], [6, 7, 8, 11, 15], "u8")
_fp_pt(["VBX:MhCard"], [10, 16], "bool")
_fp_pt(["VBX:MhCard"], [14], "pic")
_fp_pt(["VBX:MhCard"], [17], "str")
_fp_pt(["VBX:MhCard"], [18], "color")
_fp_pt(["VBX:Threed"], [1, 25, 26, 27, 28, 30, 39], "u16")
_fp_pt(["VBX:Threed"], [2], "geom8")
_fp_pt(["VBX:Threed"], [6, 7, 8, 32, 34], "u8")
_fp_pt(["VBX:Threed"], [9], "pic")
_fp_pt(["VBX:Threed"], [10, 33], "str")
_fp_pt(["VBX:Threed"], [11], "font")
_fp_pt(["VBX:Threed"], [18, 19, 21, 22, 23, 24, 35], "color")
_fp_pt(["VBX:Threed"], [37], "bool")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [1, 11], "u16")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [2], "geom8")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [6, 7, 8, 9], "u8")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [10], "pic")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [12], "bool")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [13], "str")
_fp_pt(["VBX:HScroll", "VBX:VScroll"],
       [14, 15, 16, 17, 18, 19, 20], "i16")
_fp_pt(["VBX:Input"], [0, 12], "color")
_fp_pt(["VBX:Input"], [1, 4, 5, 21, 23, 32, 34, 36], "u8")
_fp_pt(["VBX:Input"], [3], "pic")
_fp_pt(["VBX:Input"], [8], "font")
_fp_pt(["VBX:Input"], [14, 17, 18, 25], "u16")
_fp_pt(["VBX:Input"], [15], "geom8")
_fp_pt(["VBX:Input"], [16, 19, 20, 27], "str")
_fp_pt(["VBX:Input"], [26, 35, 39], "bool")
_fp_pt(["VBX:Input"], [29], "i32")
# 同輪 GIFWEB（VB3）: 隨包 IMVB3.VBX（247,424 B，SHA-256
# 803731f7…ecba）MODEL 90 槽與既有匯出名表吻合；2 條
# ImageMan 串流整段走完定案（2 BackColor color/3 geom8/
# 7 Visible/21 TabIndex u16/23 Picture u8 旗標（pic 形
# 走不完）/28-31 Scale i32/32-34,47,70,72,77-79 u8/
# 80 Quality u16+ff00 尾段），修前串流 parse_error 2/2。
# 未儲存共通槽：1 Index u16/9 DragMode/20 MousePointer
# u8、10 DragIcon pic、11 Tag str、16 TabStop bool。
_fp_pt(["VBX:ImageMan"], [1, 21, 80], "u16")
_fp_pt(["VBX:ImageMan"], [2], "color")
_fp_pt(["VBX:ImageMan"], [3], "geom8")
_fp_pt(["VBX:ImageMan"], [9, 20, 23, 32, 33, 34, 47, 70, 72,
                          77, 78, 79], "u8")
_fp_pt(["VBX:ImageMan"], [10], "pic")
_fp_pt(["VBX:ImageMan"], [11], "str")
_fp_pt(["VBX:ImageMan"], [16], "bool")
_fp_pt(["VBX:ImageMan"], [28, 29, 30, 31], "i32")
_fp_pt(["VBX:StatusBar"], [11], "font")
# 第二十五輪 E：StatusBar MODEL 19 槽整鏈走完（STATUS.DLL）
_fp_pt(["VBX:StatusBar"], [1], "u16")
_fp_pt(["VBX:StatusBar"], [9, 10], "str")
_fp_pt(["VBX:TxtWnd"], [13], "u16")
# 第二十六輪 B：VBX EV 未解串流整鏈走完定案（38 支子集）。
# csPicture 21/30/37/49/56/58/59/63=u8、40-43/48/50=i32
# （50 為 f32 1.0 位元組，僅定寬）、52=u16，MultiLabel 3/3
# 整鏈走完至 ff 尾段，EV(22,25) 缺存判預設。
# GRAPH 35/37/40/41=u8（MODEL DrawMode/RandomData/Labels/
# LegendStyle）、81=u16arr GraphData 陣列、107-117=u16 尾段
# 槽，WINTRIV/InvestorsToolkit 3/3 整鏈走完，EV(6,7) 預設。
_fp_pt(["VBX:csPicture"], [21, 30, 37, 49, 56, 58, 59, 63], "u8")
_fp_pt(["VBX:csPicture"], [40, 41, 42, 43, 48, 50], "i32")
_fp_pt(["VBX:csPicture"], [52], "u16")
_fp_pt(["VBX:GRAPH"], [35, 37, 40, 41], "u8")
# 第三十四輪 E：0x80 型表單（v33 B 路收錄）串流型別補齊。
# TextBox41 DataSource=str（Infothek Editform 20 例皆
# 'Datacontrol'、整鏈走完；prop42 DataField 型別仍未證不補）、
# CheckBox23 TabStop=bool（runtime propmap 序號，BubbleChart
# 2 例值 0 後接 ff 事件尾段）、FileListBox16 ReadOnly=bool
# （runtime propmap 序號，1 例）、GRAPH51 (Help)=u8（Infothek
# Graphform 1 例值 0 後接 prop61 i32 整鏈走完）。
# 第三十五輪 D：Form48 MDIChild=bool（VB2/VB3 Form propmap
# 序號 48；92 支 prop48 表單值 255、整鏈走完至 ff 尾段，
# u16/i32/str 試走失敗或值不合理，probe8；舊漏型使 0x80 型
# 等表單 appearance parse_fail、BackColor prop3 已存值漏讀）
_fp_pt(["Form"], [48], "bool")
# 第三十五輪 D：Data 幾何 prop2 geom8（Left2 起合併序列化，
# 同 HScrollBar）、Connect18/DatabaseName19/Exclusive22/
# ReadOnly23/RecordSource24=u8、Caption25=str、Options27=u16、
# BackColor28/ForeColor29=color（VB3 Data propmap 序號，
# Infothek 1 例整鏈走完）
_fp_pt(["Data"], [2], "geom8")
_fp_pt(["Data"], [18, 19, 22, 23, 24], "u8")
_fp_pt(["Data"], [25], "str")
_fp_pt(["Data"], [27], "u16")
_fp_pt(["Data"], [28, 29], "color")
_fp_pt(["TextBox"], [41], "str")
_fp_pt(["CheckBox"], [23], "bool")
_fp_pt(["FileListBox"], [16], "bool")
_fp_pt(["VBX:GRAPH"], [51], "u8")
_fp_pt(["VBX:GRAPH"], list(range(107, 118)), "u16")
_fp_pt(["VBX:GRAPH"], [81], "u16arr")
# 第三十六輪 D：長尾 VBX 幾何/文法補齊（隨包 VBX MODEL pprops
# 靜態解析，work_v36/d_form/probe10.log；樣本/VBX 只靜態不執行）。
# MhTool geom3=common-6（LABSTAT1/MHAD200 MODEL，Typefacial 2 例
# 舊 unknown prop3 幾何純掃描推定）、Rows15/Cols16、BorderColor22、
# ToolboxStyle23、ToolWidth28/ToolHeight29、BackColor40=common-4、
# FillColor41、MDI42/Min43/Max44/ControlBox45、WindowState46、
# BorderStyle47、Caption48、Icon49。
_fp_pt(["VBX:MhTool"], [3], "geom8")
_fp_pt(["VBX:MhTool"], [12, 15, 16, 28, 29], "u16")
_fp_pt(["VBX:MhTool"], [22, 40, 41], "color")
_fp_pt(["VBX:MhTool"], [19, 23, 46, 47], "u8")
_fp_pt(["VBX:MhTool"], [13, 31, 42, 43, 44, 45], "bool")
_fp_pt(["VBX:MhTool"], [48], "str")
_fp_pt(["VBX:MhTool"], [32, 33, 34, 49], "pic")
# VBMsg geom2=common-6（VBMSG.VBX MODEL，PrintSwitch 1 例）。
_fp_pt(["VBX:VBMsg"], [2], "geom8")
_fp_pt(["VBX:VBMsg"], [9], "u8")  # (About)
_fp_pt(["VBX:VBMsg"], [11], "str")  # MessageTypes
_fp_pt(["VBX:VBMsg"], [12], "u16arr")  # MessageList
_fp_pt(["VBX:VBMsg"], [21, 22, 23], "i32")  # wParam/lParam
# VideoSoftIndexTab geom2=common-6、Caption12（GS.VBX MODEL，
# QDialer 1 例；Back/ForeColor25/26、Font13 既有）。
_fp_pt(["VBX:VideoSoftIndexTab"], [2], "geom8")
_fp_pt(["VBX:VideoSoftIndexTab"], [11, 12], "str")  # Tag/Caption
_fp_pt(["VBX:VideoSoftIndexTab"], [27, 28], "color")  # Front/BackTabColor
_fp_pt(["VBX:VideoSoftIndexTab"], [29, 30, 31], "u16")  # Num/Curr/FirstTab
_fp_pt(["VBX:VideoSoftIndexTab"], [32, 33, 34, 35], "u8")  # Style/Position/AutoSwitch/AutoScroll
_fp_pt(["VBX:VideoSoftIndexTab"], [44], "u16")  # TabsPerPage
_fp_pt(["VBX:VideoSoftIndexTab"], [47, 52], "color")  # TabOutline/TabColor
# vsPrinter geom5=common-6（GSV.VBX MODEL，QDialer 1 例；
# BorderStyle2/BackColor3 既有，FontName14 型別未定案不補）。
_fp_pt(["VBX:vsPrinter"], [5], "geom8")
_fp_pt(["VBX:vsPrinter"], [14, 19], "font")  # FontName/HdrFontName
_fp_pt(["VBX:vsPrinter"], [27, 28, 30, 33], "str")  # AbortCaption/FileName/Text/TableSep
_fp_pt(["VBX:vsPrinter"], [39], "u8")  # Columns
_fp_pt(["VBX:vsPrinter"], [40, 41], "u8")  # Page/TableBorder
_fp_pt(["VBX:vsPrinter"], [89], "u8")  # BrushStyle
_fp_pt(["VBX:vsPrinter"], [67], "u16")  # DPI
# Mh3dCalendar geom15=common-6、BackColor2=common-4、Caption3、
# FontName9、ForeColor13=common-5、BorderColor27/BorderStyle28/
# FillColor29/LightColor30/ShadowColor31/TextColor32
# （MHGCAL.VBX MODEL，VES 1 例舊 unknown prop15 無幾何）。
_fp_pt(["VBX:Mh3dCalendar"], [15], "geom8")
_fp_pt(["VBX:Mh3dCalendar"], [2, 13, 27, 29, 31, 32, 33], "color")
_fp_pt(["VBX:Mh3dCalendar"], [3], "str")
_fp_pt(["VBX:Mh3dCalendar"], [9], "font")
_fp_pt(["VBX:Mh3dCalendar"], [28], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [18], "u16")  # TabIndex
_fp_pt(["VBX:Mh3dCalendar"], [19, 24], "bool")  # TabStop/AutoSize
_fp_pt(["VBX:Mh3dCalendar"], [25], "u16")  # BevelSize
_fp_pt(["VBX:Mh3dCalendar"], [26, 30, 37], "u8")  # BevelStyle/FontStyle/BevelStyleDate
# MhInvisible 幾何 pid 定案：MHIV200.VBX MODEL pprops
# [Name,Index,Enabled,common-26,common-21(Parent),common-6(Left),
# common-7,common-8,common-9,...]，幾何槽唯一 pid5；舊表 pid4
# 誤列 geom8 形成雙 pid 歧義（ICICLE 1 例錨定同意仍計推定）。
_FP_PROP_TYPES[("VBX:MhInvisible", 4)] = "u16"
# vsInForm OnTop16、FrameWidth28=u16、FrameColor29/
# FrameColorInactive30=color（GSV.VBX MODEL；舊 28/29/30 i32
# 誤型使 QDialer 6 例串流在 0xc0 色位元組錯位 unknown prop192，
# 28 值 0x0c00+29 marker+0xc0c0c0 色整鏈吻合）。
_fp_pt(["VBX:vsInForm"], [16], "u8")
_fp_pt(["VBX:vsInForm"], [28], "u16")
_fp_pt(["VBX:vsInForm"], [29, 30], "color")
_fp_pt(["VBX:vsInForm"], [31, 32, 33, 34], "i32")  # Min/Max W/H
_fp_pt(["VBX:vsInForm"], [40], "bool")  # CapMultiLine
_fp_pt(["VBX:vsInForm"], [41, 42], "u8")  # CapStyle/CapAlign
_fp_pt(["VBX:vsInForm"], [43, 44], "color")  # CapColor/Inactive
_fp_pt(["VBX:vsInForm"], [45, 46], "str")  # ButtonsLeft/Right
_fp_pt(["VBX:vsInForm"], [47, 48, 49, 50, 51, 52], "pic")
# CSFORM/CSPict Left/Top 槽 common-37/38 i32（CSFORM.VBX/
# CSPICT.VBX MODEL；CSFORM 另 Width common-39、LockIcon6/
# AcceptFiles7/ScrollBars8、HLargeChange9..FormHeight19 i32、
# DropFile20 str、BitmapHeight21/BitmapWidth22、CustomCursor24/
# ControlCursor25/FormCursor26 pic、MainForm27/SystemModal29
# bool；CSPict AcceptFiles6/ScrollBars7、HLargeChange8..
# VirtualHeight15 i32、DropFile19 str、BitmapHeight20/
# BitmapWidth21、BorderEffect29）。
_fp_pt(["VBX:CSFORM"], [1, 2, 3], "i32")
_fp_pt(["VBX:CSFORM"], [6, 7, 8], "u8")
_fp_pt(["VBX:CSFORM"], list(range(9, 17)), "i32")  # Single 位元組以 i32 走鏈
_fp_pt(["VBX:CSFORM"], [17, 18, 19, 21, 22], "i32")
_fp_pt(["VBX:CSFORM"], [20], "str")
_fp_pt(["VBX:CSFORM"], [24, 25, 26], "pic")
_fp_pt(["VBX:CSFORM"], [27, 29], "bool")
_fp_pt(["VBX:CSPict"], [1, 2], "i32")
_fp_pt(["VBX:CSPict"], [6, 7, 29], "u8")
_fp_pt(["VBX:CSPict"], list(range(8, 17)), "i32")  # Single 位元組以 i32 走鏈
_fp_pt(["VBX:CSPict"], [20, 21], "i32")
_fp_pt(["VBX:CSPict"], [19], "str")
_fp_pt(["VBX:CSPict"], [23, 24, 25], "pic")
# Form32 AutoRedraw=bool（runtime Form propmap 序號，
# LottoWin Form1 舊 unknown prop32 表單外觀未走完）。
_fp_pt(["Form"], [32], "bool")
# GRAPH Background36=color（GRAPH.VBX MODEL 名表；51 Foreground
# 與 v34 定案 (Help)=u8 衝突，實測改 color 使 Graphcontrol
# 整鏈中斷，維持 u8 不改；缺存預設未定案不入預設表）。
_fp_pt(["VBX:GRAPH"], [36], "u8")  # v39E RandomData enum
# 第三十七輪 D：長尾 VBX 文法補齊/誤型修正（隨包 VBX MODEL
# pprops+PROPINFO 型別靜態解析，probe12/13.log；樣本/VBX 只
# 靜態不執行）。型別碼 1=str/2=u16/3=i32/4=bool/5=color/
# 6=enum(u8)/12=pic。MhInput 幾何15=common-6（舊表缺幾何槽，
# LabStats 1 例掃描幾何為亂值）、PassChar23=str 等全表；
# Mh3dCalendar BevelSizeDate37=u16（舊 u8 誤型使尾 byte 0
# 成 unknown prop0）、WallPaper34/Picture35 等後段槽；
# VideoSoftIndexTab BorderWidth47=u16/MultiRow52=bool（舊
# color 誤型錯位 unknown prop84）、TabOutlineColor46/
# FrontTabForeColor51=color、ConvInfo62=vsblob11；
# vsPrinter FontUnderline18=bool（舊缺槽 unknown prop18）、
# Port67=str（舊 u16 DPI 誤指，DPI=71）、ConvInfo89=vsblob11
# （舊 u8 只讀 blob 首 byte 0x12）、Columns38=u16 等全表；
# vsInForm ButtonsLeft45/ButtonsRight46=enum（舊 str 誤型
# 錯位 unknown prop90/102）、FrameButtons54=bool。
_fp_pt(["VBX:MhInput"], [15], "geom8")
_fp_pt(["VBX:MhInput"], [0, 12], "color")
_fp_pt(["VBX:MhInput"], [6, 34, 36], "u8")
_fp_pt(["VBX:MhInput"], [8], "font")
_fp_pt(["VBX:MhInput"], [16, 19, 20, 23], "str")
_fp_pt(["VBX:MhInput"], [17, 18, 45], "u16")
_fp_pt(["VBX:MhInput"], [24, 29], "i32")
_fp_pt(["VBX:MhInput"], [35, 39], "bool")
_fp_pt(["VBX:Mh3dCalendar"], [34, 36, 42, 48, 50, 51, 58, 79, 80], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [35], "pic")
_fp_pt(["VBX:Mh3dCalendar"], [37, 38, 44, 59, 77], "u16")
_fp_pt(["VBX:Mh3dCalendar"], [43, 64, 67], "color")
_fp_pt(["VBX:Mh3dCalendar"], [68, 73, 81], "bool")
_fp_pt(["VBX:VideoSoftIndexTab"], [42, 48, 49, 52, 63], "bool")
_fp_pt(["VBX:VideoSoftIndexTab"], [43], "str")
_fp_pt(["VBX:VideoSoftIndexTab"], [45, 59], "u8")
_fp_pt(["VBX:VideoSoftIndexTab"], [46, 51], "color")
_fp_pt(["VBX:VideoSoftIndexTab"], [47], "u16")
_fp_pt(["VBX:VideoSoftIndexTab"], [57, 60], "i32")
_fp_pt(["VBX:VideoSoftIndexTab"], [62], "vsblob11")
_fp_pt(["VBX:vsPrinter"], [15], "i32")
_fp_pt(["VBX:vsPrinter"], [16, 17, 18, 21, 22, 23, 26, 72, 87], "bool")
_fp_pt(["VBX:vsPrinter"], [20, 38, 48, 50, 51, 71, 83], "u16")
_fp_pt(["VBX:vsPrinter"], [41, 42, 67], "str")
_fp_pt(["VBX:vsPrinter"], [43, 44, 45, 46, 47, 52, 53, 54], "i32")
_fp_pt(["VBX:vsPrinter"], [49, 84, 86, 88], "u8")
_fp_pt(["VBX:vsPrinter"], [74, 75, 82, 85], "color")
_fp_pt(["VBX:vsPrinter"], [89], "vsblob11")
_fp_pt(["VBX:vsInForm"], [45, 46], "u8")
_fp_pt(["VBX:vsInForm"], [54], "bool")
# MhInput common 槽 (TabIndex25=u16 等, LabStats 整鏈後段)
_fp_pt(["VBX:MhInput"], [25, 14, 22], "u16")
_fp_pt(["VBX:MhInput"], [21, 4], "u8")
_fp_pt(["VBX:MhInput"], [26], "bool")
_fp_pt(["VBX:MhInput"], [27], "str")
_fp_pt(["VBX:MhInput"], [3], "pic")
# Mh3dCalendar 後段 (Year56=u16 等)
_fp_pt(["VBX:Mh3dCalendar"], [49, 52, 56, 60, 61, 62, 63], "u16")
_fp_pt(["VBX:Mh3dCalendar"], [40, 46, 54], "str")
# 第三十八輪 D：VBX 文法補齊/誤型修正 (隨包 VBX MODEL 靜態
# 解析 probe13/14.log + 串流整鏈 probe12/15/17.log; 樣本/VBX
# 只靜態不執行)。
# CurTimeCtl (QPRO.DLL MODEL): Back2/Fore3 common color、
# Left4 geom8、Visible8、FontName9 common font、Border14 enum。
_fp_pt(["VBX:CurTimeCtl"], [2, 3], "color")
_fp_pt(["VBX:CurTimeCtl"], [4], "geom8")
_fp_pt(["VBX:CurTimeCtl"], [9], "font")
_fp_pt(["VBX:CurTimeCtl"], [12], "u16")
_fp_pt(["VBX:CurTimeCtl"], [13, 14, 15, 18], "u8")
_fp_pt(["VBX:CurTimeCtl"], [16], "str")
_fp_pt(["VBX:CurTimeCtl"], [17], "bool")
# MhInput common-28=Text (LabStats 串流 1c 05 'Text3' 整鏈
# 走完; 舊 unknown prop28)。common-25 仍未解。
_fp_pt(["VBX:MhInput"], [28], "str")
# vsPrinter MODEL 誤型: Index4=u16 (舊 font 誤讀吞整段,
# vsPrinter[99] 假 parse_ok)、Tag11=str、FontName14/
# HdrFontName19=String (舊 font blob 誤讀使 FontSize/
# HdrFontSize 位元錯位)、FontSize15=Single。
_fp_pt(["VBX:vsPrinter"], [4], "u16")
_fp_pt(["VBX:vsPrinter"], [11, 14, 19], "str")
_fp_pt(["VBX:vsPrinter"], [15], "f32")
# VideoSoftAwk (GS.VBX MODEL): 2/3=std-37/38 i32、FS10=str
# (',' 分隔字元)、MatchQuotes20/FilterQuotes22=bool、
# ConvInfo25=vsblob11。
_fp_pt(["VBX:VideoSoftAwk"], [2, 3], "i32")
_fp_pt(["VBX:VideoSoftAwk"], [7, 8, 9, 10, 26], "str")
_fp_pt(["VBX:VideoSoftAwk"], [11, 12, 21], "u8")
_fp_pt(["VBX:VideoSoftAwk"], [20, 22], "bool")
_fp_pt(["VBX:VideoSoftAwk"], [25], "vsblob11")
# MhSpread (LABSTAT1.VBX MODEL): Back2 common color、Left4
# geom8、TabIndex16、Rows23..FixedCols26=u16、ScrollBars29、
# RowHeight30/ColumnWidth31/CellBackColor43/CellForeColor45/
# CellAlignment74=bytearr、Border39/Shadow40/Light41/
# Grid49/Fill56/Highlight75/CellFocus76=color、Caption85、
# Icon86=pic、BorderStyle79。
_fp_pt(["VBX:MhSpread"], [2, 3], "color")
_fp_pt(["VBX:MhSpread"], [4], "geom8")
_fp_pt(["VBX:MhSpread"], [8, 9], "u8")
_fp_pt(["VBX:MhSpread"], [10], "font")
_fp_pt(["VBX:MhSpread"], [16, 23, 24, 25, 26, 27, 28], "u16")
_fp_pt(["VBX:MhSpread"], [17], "bool")
_fp_pt(["VBX:MhSpread"], [22, 85], "str")
_fp_pt(["VBX:MhSpread"], [29, 42, 47, 48, 67, 79, 84], "u8")
_fp_pt(["VBX:MhSpread"], [30, 31, 43, 45, 74], "bytearr")
_fp_pt(["VBX:MhSpread"], [39, 40, 41, 49, 56, 75, 76], "color")
_fp_pt(["VBX:MhSpread"], [44, 86], "pic")
_fp_pt(["VBX:MhSpread"], [58, 70, 80, 81, 82, 83, 87, 88, 89],
       "bool")
_fp_pt(["VBX:MhSpread"], [59, 73], "u16")
# MHChart (LABSTAT3.VBX MODEL): Back2/Border3/Caption4/
# Fore14/Left16 geom8、XScale27/YScale31/LScale39=Single、
# XLabel30/YLabel38/LLabel42/DataFillColor65=bytearr、
# DataSide66/DataTop67/DataValue68 與 Lbl*71..87 陣列槽
# 串流為 i32 佔位值 (單一樣本整鏈走完, 語意未解明標)、
# Fill89/Text90/Grid91/Border92=color、Legend93。
_fp_pt(["VBX:MHChart"], [2, 14], "color")
_fp_pt(["VBX:MHChart"], [3, 7, 21], "u8")
_fp_pt(["VBX:MHChart"], [4], "str")
_fp_pt(["VBX:MHChart"], [10], "font")
_fp_pt(["VBX:MHChart"], [16], "geom8")
_fp_pt(["VBX:MHChart"], [22, 26], "bool")
_fp_pt(["VBX:MHChart"], [23, 34, 37, 46, 47, 48, 49], "u16")
_fp_pt(["VBX:MHChart"], [25, 28, 29, 35, 36, 40, 41, 43, 44, 45,
                        52, 63, 64, 88, 93], "u8")
_fp_pt(["VBX:MHChart"], [27, 31, 32, 39, 94, 95], "f32")
_fp_pt(["VBX:MHChart"], [30, 38, 42, 65], "bytearr")
_fp_pt(["VBX:MHChart"], [50, 62, 96], "pic")
_fp_pt(["VBX:MHChart"], [53, 54, 55, 57, 58, 59, 60, 61, 97],
       "bool")
_fp_pt(["VBX:MHChart"], list(range(66, 69)) + list(range(71, 88)),
       "i32")
_fp_pt(["VBX:MHChart"], [89, 90, 91, 92], "color")
# MhTool PictureUp/Down/Disabled=picarr、StateTool36/
# ToolEnabled37/Value38/Group39=bytearr (逐工具 u16 陣列)。
_fp_pt(["VBX:MhTool"], [32, 33, 34], "picarr")
_fp_pt(["VBX:MhTool"], [36, 37, 38, 39], "bytearr")
# VBMsg MessageList12=fixed510、MessageCount13=u16、
# PostDefault28=bool (舊 u16arr 只讀 22 值後 unknown prop0)。
_fp_pt(["VBX:VBMsg"], [12], "fixed510")
_fp_pt(["VBX:VBMsg"], [13], "u16")
_fp_pt(["VBX:VBMsg"], [28], "bool")
# CommonDialog (CMDIALOG.VBX MODEL): Filename3..InitDir9/
# 空名12/FontName15/空名27/HelpFile31/HelpKey34=str、
# Action7=enum、Color10、Flags11/FilterIndex13=i32、
# FontSize14/FromPage20..hDC25/MaxFileSize29/HelpCommand32/
# HelpContext33=u16、FontBold16..19/CancelError26/
# PrinterDefault35=bool、空名28=i32pair (設計圖示座標)。
_fp_pt(["VBX:CommonDialog"],
       [3, 4, 5, 6, 8, 9, 12, 15, 27, 30, 31, 34], "str")
_fp_pt(["VBX:CommonDialog"], [7], "u8")
_fp_pt(["VBX:CommonDialog"], [10], "color")
_fp_pt(["VBX:CommonDialog"], [11, 13], "i32")
_fp_pt(["VBX:CommonDialog"],
       [14, 20, 21, 22, 23, 24, 25, 29, 32, 33], "u16")
_fp_pt(["VBX:CommonDialog"], [16, 17, 18, 19, 35], "bool")
_fp_pt(["VBX:CommonDialog"], [28], "i32pair")
# CSFORM/CSPict MODEL 誤型: Single 槽改 f32、BackGround
# Brush=pic、FormWidth18/FormHeight19=u16、DropFile=str、
# BitmapHeight/Width=f32、hInstance/CustomCursor/
# ControlCursor/FormCursor=u16 (舊 pic/i32 誤型)。
_fp_pt(["VBX:CSFORM"], list(range(9, 17)) + [21, 22], "f32")
_fp_pt(["VBX:CSFORM"], [17], "pic")
_fp_pt(["VBX:CSFORM"], [18, 19, 23, 24, 25, 26, 28], "u16")
_fp_pt(["VBX:CSPict"], list(range(8, 16)) + [20, 21], "f32")
_fp_pt(["VBX:CSPict"], [16], "pic")
_fp_pt(["VBX:CSPict"], [19], "str")
_fp_pt(["VBX:CSPict"], [22, 23, 24, 25], "u16")
# Form ScaleMode25=formscale (0 時後接 scale 區塊)。
_fp_pt(["Form"], [25], "formscale")
_fp_pt(["Form"], [96], "u8")  # MapDraw Plotter 串流整鏈

# 第二十輪盲測（work_v20/d_blind，34 支全新樣本）：對齊求解+
# 位元組判讀定案的通用屬性文法。寬度證據：被阻擋串流試走唯一
# 最佳（Combo30/Label22/TextBox21/SSFrame21 str 全走完）或整鏈
# 走到 ff 尾段（ctCHECK/ctTIPS/SpinButton/MListBox/BL3DPush 等
# 新 VBX 類別，幾何 pid 4/4/2/16/2、ctCHECK caption=24、
# BL3DPush caption=12）。語意未定名者只定寬度。衝突未採：
# MMControl prop1（VB1 MissileMaster u8 鏈 vs 表內 u16）、
# CommonDialog prop5/8（SoundStage str 鏈 vs 表內 u8 鏈），
# 疑廠商/版本變體，待版本感知型別表，見 report.md。
_fp_pt(["ComboBox"], [30], "str")
_fp_pt(["Label"], [22], "str")
_fp_pt(["TextBox"], [21], "str")
_fp_pt(["VBX:SSFrame"], [21], "str")
_fp_pt(["VBX:Grid"], [3], "color")
_fp_pt(["VScrollBar"], [18], "u8")
_fp_pt(["OptionButton"], [25], "u8")
_fp_pt(["TextBox"], [34], "u8")
_fp_pt(["VBX:ctCHECK"], [1, 14], "u16")
_fp_pt(["VBX:ctCHECK"], [2, 3, 30], "color")
_fp_pt(["VBX:ctCHECK"], [4], "geom8")
_fp_pt(["VBX:ctCHECK"], [12, 24], "str")
_fp_pt(["VBX:ctCHECK"], [16, 28, 29, 31, 32], "u8")
_fp_pt(["VBX:ctCHECK"], [17], "font")
_fp_pt(["VBX:ctCHECK"], [26, 27], "i32")
_fp_pt(["VBX:ctTIPS"], [4], "geom8")
_fp_pt(["VBX:ctTIPS"], [6], "font")
_fp_pt(["VBX:ctTIPS"], [12], "color")
_fp_pt(["VBX:ctTIPS"], [13], "i32")
_fp_pt(["VBX:ctTIPS"], [15, 18], "u16")
_fp_pt(["VBX:ctTIPS"], [16, 17, 22, 23], "u8")
_fp_pt(["VBX:ctTIPS"], [20, 21], "bool")
_fp_pt(["VBX:SpinButton"], [1, 15, 20, 21], "u16")
_fp_pt(["VBX:SpinButton"], [2], "geom8")
_fp_pt(["VBX:SpinButton"], [12], "str")
_fp_pt(["VBX:MMControl"], [16, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29,
                           35], "u8")
_fp_pt(["VBX:MMControl"], [17], "u16")
_fp_pt(["VBX:MMControl"], [39, 40], "str")
_fp_pt(["VBX:MListBox"], [25, 43, 60, 61, 74, 79], "i32")
_fp_pt(["VBX:MListBox"], [26, 65, 66, 67, 73, 112], "bool")
_fp_pt(["VBX:MListBox"], [27, 44, 51, 68, 69, 75, 76, 87, 97], "u8")
_fp_pt(["VBX:MListBox"], [11, 64, 70, 71], "color")
_fp_pt(["VBX:MListBox"], [16], "geom8")
_fp_pt(["VBX:MListBox"], [19, 28, 45, 50, 52, 77, 78, 80, 81, 85,
                          95, 96, 102, 104, 107, 108], "u16")
_fp_pt(["VBX:MListBox"], [72], "str")
_fp_pt(["VBX:BL3DPush"], [2], "geom8")
_fp_pt(["VBX:BL3DPush"], [12], "str")
_fp_pt(["VBX:BL3DPush"], [20, 22, 25], "u8")
_fp_pt(["VBX:BL3DPush"], [23], "i32")
_fp_pt(["VBX:BLFormEx"], [2], "geom8")
_fp_pt(["VBX:BLCtl3D"], [2], "geom8")
_fp_pt(["VBX:BLCtl3D"], [8, 13, 15, 17], "u8")

# 第二十二輪盲測（work_v22/c_blind，21 支全新樣本）：新 VBX
# 屬性文法。證據：樣本附帶 VBX 之 MODEL pprops 序號
# （MHGLBL/MHTM200/TOOLBUTN.VBX 靜態解析，vbx_models.json）
# + 整鏈走到 ff 尾段的位元組判讀（trial_props.py 全走完）；
# FXLabel/FXImage 無 MODEL（finder 未檢出），僅整鏈判讀，
# 語意未定名者只定寬度。Mh3dLabel geom=15（common-6）、
# caption=3、font=9、TabIndex=18；MhTimer Interval=3(i32)、
# Enabled=2、geom=6；ToolButton geom=3（common-6）、
# Picture=17、HintMessage=24；FXLabel geom=3、font=10、
# caption=20；FXImage geom=3、Picture=15。
_fp_pt(["VBX:Mh3dLabel"], [1, 18, 25, 38], "u16")
_fp_pt(["VBX:Mh3dLabel"], [2, 27, 29, 32, 33, 34], "color")
_fp_pt(["VBX:Mh3dLabel"], [3], "str")
_fp_pt(["VBX:Mh3dLabel"], [9], "font")
_fp_pt(["VBX:Mh3dLabel"], [15], "geom8")
_fp_pt(["VBX:Mh3dLabel"], [6, 21, 23, 26, 28, 30, 42], "u8")
_fp_pt(["VBX:Mh3dLabel"], [24], "bool")
_fp_pt(["VBX:MhTimer"], [2], "u8")
_fp_pt(["VBX:MhTimer"], [3], "i32")
_fp_pt(["VBX:MhTimer"], [6], "geom8")
_fp_pt(["VBX:ToolButton"], [3], "geom8")
_fp_pt(["VBX:ToolButton"], [7, 8, 15, 16, 20, 21, 22, 25], "u8")
_fp_pt(["VBX:ToolButton"], [17], "pic")
_fp_pt(["VBX:ToolButton"], [18, 19], "u16")
_fp_pt(["VBX:ToolButton"], [24], "str")
_fp_pt(["VBX:FXLabel"], [2, 28, 30, 59, 62, 63], "color")
_fp_pt(["VBX:FXLabel"], [3], "geom8")
_fp_pt(["VBX:FXLabel"], [10], "font")
_fp_pt(["VBX:FXLabel"], [20], "str")
_fp_pt(["VBX:FXLabel"], [21, 23, 24, 25, 26, 29, 31, 34, 35, 36, 37,
                          38, 39, 44, 45, 46, 53, 54, 55, 56, 57,
                          60, 64], "u8")
_fp_pt(["VBX:FXLabel"], [22, 40, 43, 48], "i32")
_fp_pt(["VBX:FXLabel"], [27, 32, 33, 41, 42, 49, 50, 51, 58, 61], "u16")
_fp_pt(["VBX:FXImage"], [3], "geom8")
_fp_pt(["VBX:FXImage"], [13, 16, 17, 20, 25, 26, 30, 31, 32, 33, 34,
                          35, 37, 41, 45], "u8")
_fp_pt(["VBX:FXImage"], [15], "pic")
_fp_pt(["VBX:FXImage"], [18, 19, 22, 23, 28, 39, 42], "u16")
_fp_pt(["VBX:FXImage"], [21, 24, 38], "i32")
_fp_pt(["VBX:FXImage"], [27, 36, 40, 43, 44], "color")
# 第二十二輪盲測標準類別：Drive/Dir/File prop8 u8（WinBond
# 三類同型 08 00 後接 TabIndex+ff 尾段）；Dir/Drive prop26
# str、File prop33 str（Spades 三類 Tag="OLD" 同型）、
# File prop23 font（Spades，Dir/Drive font=16 已在表）；
# CheckBox prop25 u8（ViaPrint，鏡像 OptionButton25）。
_fp_pt(["DriveListBox", "DirListBox", "FileListBox"], [8], "u8")
_fp_pt(["DriveListBox", "DirListBox"], [26], "str")
_fp_pt(["FileListBox"], [23], "font")
_fp_pt(["FileListBox"], [33], "str")
_fp_pt(["CheckBox"], [25], "u8")



# Win3.1 預設配色之系統色（0x80000000+COLOR_*）-> hex。
# 值本身（系統色參照）為證實，hex 為標準配色對映（推定，使用者
# 配色不同時實際 RGB 不同）。v15：runtime 描述子預設
# BackColor=0x80000005（COLOR_WINDOW）、Fore/Border=0x80000008
# （COLOR_WINDOWTEXT），見 work_v15/color/report.md。
_FP_SYS_COLORS = {
    0: "#c0c0c0", 1: "#008080", 2: "#000080", 3: "#808080",
    4: "#ffffff", 5: "#ffffff", 6: "#000000", 7: "#000000",
    8: "#000000", 9: "#ffffff", 10: "#c0c0c0", 11: "#c0c0c0",
    12: "#808080", 13: "#000080", 14: "#ffffff", 15: "#c0c0c0",
    16: "#808080", 17: "#808080", 18: "#000000", 19: "#c0c0c0",
    20: "#ffffff"}


def _fp_color_hex(value):
    """VB color i32（0x00BBGGRR）-> #rrggbb；0x800000xx 系統色
    依 Win3.1 預設配色對映；其他負值/超界回 None。"""
    if not isinstance(value, int):
        return None
    if value < 0:
        value &= 0xFFFFFFFF
    if 0x80000000 <= value <= 0x80000014:
        return _FP_SYS_COLORS[value - 0x80000000]
    if value > 0xFFFFFF:
        return None
    return "#%02x%02x%02x" % (value & 0xFF, (value >> 8) & 0xFF,
                              (value >> 16) & 0xFF)


def _fp_parse_props_once(stream, class_name, want_pos=False,
                         _type_override=None):
    """循序解析屬性列。回 (props dict, parse_ok, error)。
    props 值：str/int/list/font tuple/pic ('pic',len)/TAIL (n,hex)。
    VB1 表單 head 串流可能含後續控制項（呼叫端截斷問題），parse_ok
    仍以整段走完為準，失敗時已解析 props 仍回傳供外觀使用，
    但 confidence 降為推定。
    want_pos=True 時多回 positions：{pid: [(pid_off, ff_prefix,
    end_off), ...]}（第十五輪 E 幾何錨定證據；重複 pid 全列，
    props 仍只留首值）。"""
    cls = class_name
    positions = {}
    if not stream or not cls:
        return ({}, False, "empty", positions) if want_pos \
            else ({}, False, "empty")
    if cls.startswith("VBX:"):
        if stream[0] != 0xFF:
            return ({}, False, "vbxhead", positions) if want_pos \
                else ({}, False, "vbxhead")
        if len(stream) > 2 and stream[1] in (4, 9):
            end = stream.find(b"\xff", 2)
            pos = end + 1 if end > 2 else 2 + stream[1]
        else:
            pos = 2 + stream[1]
    else:
        pos = 1
    props = {}

    def _ret(ok, err):
        return (props, ok, err, positions) if want_pos \
            else (props, ok, err)
    while pos < len(stream):
        if stream[pos] == 0xFF and pos + 2 <= len(stream):
            n = stream[pos + 1]
            if pos + 2 + 2 * n == len(stream):
                props["TAIL"] = (n, stream[pos + 2:].hex())
                positions.setdefault("TAIL", []).append(
                    (pos + 1, True, len(stream)))
                return _ret(True, None)

        # 第三十七輪 D：串流尾段全零填充（VBMsg MessageList
        # 陣列後零填充，pid0=Name common 從不儲存）；已有
        # 解析 props 且餘段全零才計走完，保留 TAIL raw；
        # 僅 VBMsg（通用零尾會誤走 MhThreed ff 尾，v37 實測）。
        if cls == "VBX:VBMsg" and props and stream[pos] == 0:
            _rest = stream[pos:].lstrip(b"\x00")
            if not _rest or (_rest[0] == 0xFF and len(_rest) >= 2
                             and 2 + 2 * _rest[1] == len(_rest)):
                props["TAIL"] = (0, stream[pos:].hex())
                positions.setdefault("TAIL", []).append(
                    (pos, False, len(stream)))
                return _ret(True, None)
        _ff_prefix = stream[pos] == 0xFF
        if _ff_prefix:
            if pos + 1 >= len(stream):
                return _ret(False, "ff-eof")
            pid = stream[pos + 1]
            _pid_off = pos + 1
            pos += 2
        else:
            pid = stream[pos]
            _pid_off = pos
            pos += 1
        typ = (_type_override or {}).get(pid) or \
            _FP_PROP_TYPES.get((cls, pid))
        if typ is None:
            return _ret(False, "unknown %s prop %d @%d" % (cls, pid, pos))
        try:
            if typ in ("u8", "bool"):
                val = stream[pos]
                pos += 1
            elif typ in ("u16", "i16"):
                val = struct.unpack_from(
                    "<H" if typ == "u16" else "<h", stream, pos)[0]
                pos += 2
            elif typ in ("i32", "color"):
                val = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
            elif typ == "geom8":
                val = list(struct.unpack_from("<4h", stream, pos))
                pos += 8
            elif typ == "geom16":
                val = list(struct.unpack_from("<4i", stream, pos))
                pos += 16
            elif typ == "scale4":
                # PictureBox ScaleMode=0：ScaleLeft/Top/Width/Height
                # 四個 f32（BALLCLIM/Rockford 恰走完串流，v15）
                val = list(struct.unpack_from("<4f", stream, pos))
                pos += 16
            elif typ == "str":
                if cls == "ComboBox" and pid == 11 \
                        and stream[pos] in (0x0C, 0x12) \
                        and _fp_parse_props(
                            b"\x00" + stream[pos:], cls)[1]:
                    # 空 Text：0b 後無長度字節，直接接下一屬性
                    # （VB1 TabIndex 0x12，Jigsawed/FONTER/WINWIS
                    # v15；第二十二輪盲測 VB2/VB3 另有 font 0x0C
                    # 與 TabIndex 後接 Tag/ff 尾段共 36 串流）。
                    # 以「後段整鏈可循序走完」為守衛，避免誤判
                    # 長度 12/18 的真 Text（主31+盲21 盤點：真
                    # Text 長度 12/18 零例，空 Text 後接 0x0C/
                    # 0x12 共 47 例）。
                    val = ""
                    ln = 0
                elif stream[pos] == 0xFF:
                    ln = struct.unpack_from("<H", stream, pos + 1)[0]
                    pos += 3
                else:
                    ln = stream[pos]
                    pos += 1
                if pos + ln > len(stream):
                    return _ret(False, "str-overrun %d" % pid)
                val = stream[pos:pos + ln].decode("latin1")
                pos += ln
            elif typ == "font":
                ln = stream[pos]
                name = stream[pos + 1:pos + 1 + ln].decode("latin1")
                size = struct.unpack_from("<f", stream, pos + 1 + ln)[0]
                flag = stream[pos + 5 + ln]
                val = (name, round(size, 3), flag)
                pos += 6 + ln
            elif typ == "u16arr":
                # 第二十六輪 B：u16 count + count*u16 資料陣列
                # （GRAPH prop81 GraphData：04 00 後 4 個 u16
                # 值，WINTRIV/InvestorsToolkit 3/3 整鏈走完）
                _n = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                val = list(struct.unpack_from(
                    "<%dH" % _n, stream, pos))
                pos += 2 * _n
            elif typ == "str16":
                # 第二十六輪 B：u16 長度字串（MListBox prop72
                # 欄寬表 "04.56"，HebrewCalendar 5/5 整鏈走完；
                # 主表 str 誤讀首字節長度留 '6' 假 pid54）
                _n = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                if pos + _n > len(stream):
                    return _ret(False, "str16-overrun %d" % pid)
                val = stream[pos:pos + _n].decode("latin1")
                pos += _n
            elif typ == "vsblob11":
                # VideoSoft 常數尾塊（Elastic/vsInForm 等 5 類實測），
                # 僅完全吻合跳過並保留 raw，語意未解
                _blob = bytes.fromhex("1243545412545465781287")
                if stream[pos:pos + 11] != _blob:
                    return _ret(False, "vsblob11-mismatch %d" % pid)
                val = ("vsblob11", _blob.hex())
                pos += 11
            elif typ == "pic":
                ln = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
                val = ("pic", ln)
                if ln > 0:
                    pos += ln
            elif typ == "f32":
                # 第三十八輪 D：Single 槽 (MODEL type7; vsPrinter
                # FontSize15/CSFORM/CSPict VirtualWidth 等, 舊以
                # i32 走鏈值為位元垃圾)
                val = round(struct.unpack_from(
                    "<f", stream, pos)[0], 6)
                pos += 4
            elif typ == "bytearr":
                # 第三十八輪 D：陣列槽序列化 i32 位元組數+資料
                # (MhSpread RowHeight30/ColumnWidth31/CellBack
                # Color43/CellForeColor45/CellAlignment74、
                # MHChart XLabel30/YLabel38/LLabel42/
                # DataFillColor65、MhTool StateTool36..Group39;
                # MODEL 陣列/逐格槽, probe17 整鏈走完)
                ln = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
                if ln < 0 or pos + ln > len(stream):
                    return _ret(False, "bytearr-overrun %d" % pid)
                val = ("bytearr", ln)
                pos += ln
            elif typ == "picarr":
                # 第三十八輪 D：MhTool PictureUp32/Down33/
                # Disabled34 為 Rows*Cols 張圖串接 (每張 i32
                # 長度+DIB; Typefacial 2 例 6/7 張整鏈走完,
                # 舊 pic 只讀首張後 unknown prop128/64)
                _cnt = (props.get(15) or 1) * (props.get(16) or 1)
                _lens = []
                for _ in range(_cnt):
                    _ln = struct.unpack_from(
                        "<i", stream, pos)[0]
                    _lens.append(_ln)
                    pos += 4 + max(_ln, 0)
                val = ("picarr", _cnt, _lens)
            elif typ == "i32pair":
                # 第三十八輪 D：CommonDialog prop28 空名 Long
                # 槽實為設計圖示 Left/Top 兩 i32 (CMDIALOG.VBX
                # MODEL + LottoWin 串流整鏈走完)
                val = list(struct.unpack_from("<2i", stream, pos))
                pos += 8
            elif typ == "fixed510":
                # 第三十八輪 D：VBMsg MessageList12 固定
                # 255*u16 槽位區塊 (PrintSwitch 1 例: 前兩值
                # 22/165 與 MessageCount13=2 吻合, 其餘零;
                # 整鏈走完才採, 語意分級見報告)
                val = ("fixed510",)
                pos += 510
            elif typ == "formscale":
                # 第三十八輪 D：Form ScaleMode25=0 (User) 時
                # 後接 ScaleLeft/Top/Width/Height 四 f32 +
                # 旗標 18B (22 例整鏈走完才採; ScaleMode 非零
                # 無區塊, 92 支普查
                # ScaleMode0 22 例舊全 parse_fail)
                _mode = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                if _mode == 0:
                    _blk = 18
                    _scale = [round(struct.unpack_from(
                        "<f", stream, pos + 4 * _i)[0], 6)
                        for _i in range(4)]
                    val = [0] + _scale + [
                        stream[pos + _blk - 2:pos + _blk].hex()]
                    pos += _blk
                else:
                    val = _mode
            else:
                return _ret(False, "badtype %s" % typ)
        except Exception as exc:
            return _ret(False, "trunc %d %s" % (pid, exc))
        if pos > len(stream):
            return _ret(False, "overrun %d" % pid)
        positions.setdefault(pid, []).append(
            (_pid_off, _ff_prefix, pos))
        props.setdefault(pid, val)
        if cls == "PictureBox" and pid == 26 and val == 0:
            # ScaleMode=0（user）：緊接 ScaleLeft/Top/Width/Height
            # 四個 f32、無 prop id（BALLCLIM 0/0/187.5/187.5、
            # Rockford 恰走完，v15）
            try:
                props[0] = list(struct.unpack_from(
                    "<4f", stream, pos))
            except Exception as exc:
                return _ret(False, "scale-floats %s" % exc)
            pos += 16
    return _ret(True, None)


# 第22輪A：廠商/版本變體型別（主表走不完時才試；變體鏈整段走完
# 才採並明標 props["VARIANT"]，主表成功者不受影響）。
# MMControl prop1：VB1 MissileMaster u8 鏈 vs 主表 u16；
# CommonDialog prop5/8：SoundStage str 鏈 vs 主表 u8。
_FP_PROP_VARIANTS = {
    "VBX:MMControl": [{k: "u8" for k in
                       (1, 26, 28, 30, 31, 32, 33, 34, 36)}],
    "VBX:CommonDialog": [{5: "str", 8: "str", 35: "u8"}],
    # 第二十四輪 B：MODEL 圖片槽 pic variant（主表走不完才試，
    # 整鏈走完才採；Mh3dButn PictureTop/Left/Right/Bottom/
    # Focus/Pressed/Disabled、MhCommand PictureUp/Down、
    # Grid/GRAPH Picture、MhTool PictureUp/Down/Disabled）
    # 第二十五輪 B 更正：Mh3dButn 32-39 為 i16 偏移
    # （PictureTop/Left/Right/Bottom、CaptionTop/Left/Right/
    # Bottom，值如 -135/-15/45/990 twips 偏移），非 pic；
    # 40/41/42/50 pic、43-46/48/49 顏色槽（MODEL 名）。
    # LabStats 9/10 整鏈走完（餘 1 例 prop0 尾段未解）。
    "VBX:Mh3dButn": [{**{k: "i16" for k in range(32, 40)},
                      40: "pic", 41: "pic", 42: "pic", 50: "pic",
                      43: "color", 44: "color", 45: "color",
                      46: "color", 48: "color", 49: "color"}],
    # MhCommand：3=BackColor、4=geom、20=u16、23/24=pic、
    # 25/28=bool，Zipit 2/2 整鏈走完。
    "VBX:MhCommand": [{3: "color", 4: "geom8", 20: "u16",
                       23: "pic", 24: "pic", 25: "bool",
                       28: "bool"}],
    # Grid：5/7=u8（Top/Height 槽以 u8 存非預設值變體）、
    # 48=u16（空白槽），子集 4 例由未解轉整鏈走完。
    # 第二十六輪 B 擴充：17=u8 空白槽、49=u16、54=i32、
    # 0=u8 尾槽（GradeBook/MathWiz/Parsec 等 6/6 走完）
    "VBX:Grid": [{39: "pic", 41: "u8", 5: "u8", 7: "u8",
                  48: "u16", 17: "u8", 49: "u16", 54: "i32",
                  0: "u8"}],
    # 第二十六輪 B：MListBox 50=u8/72=str16（HebrewCalendar
    # 5/5 整鏈走完，EV(4,23) 缺存判預設）
    "VBX:MListBox": [{50: "u8", 72: "str16", 102: "u8",
                      104: "u8", 107: "u8", 108: "u8", 78: "u8", 81: "u8", 85: "u8",
                      95: "u8"}],
    "VBX:GRAPH": [{48: "pic"}, {80: "u16"}],  # 80=u16 變體（InvestorsToolkit）
    "VBX:MhTool": [{32: "pic", 33: "pic", 34: "pic"}],
    # CGroupBox5=ForeColor（MODEL 序號，color 值如 0x00FF0000）；
    # 主表 u16 為另一變體，Register 3/3 以 color 整鏈走完。
    "VBX:CGroupBox": [{5: "color"}],
    # MhFileList：主表 27=geom8 為誤型（實為 u8 旗標列開頭）；
    # 全鏈型別由 Zipit 3/3 整鏈走完定案（39=檔名字串、
    # 46=i32、56/57=副檔名字串、72=欄名表字串、75=bool）。
    "VBX:MhFileList": [{27: "u8", 35: "bool", 42: "u8", 43: "u8",
                        44: "u8", 45: "u8", 47: "u16", 48: "bool",
                        51: "u8", 52: "u8", 53: "u8", 54: "u8",
                        55: "bool", 67: "u8", 68: "u8", 69: "u8",
                        70: "u8", 73: "u16", 74: "u8", 76: "u8",
                        2: "geom8", 11: "u16", 12: "u8", 14: "font",
                        21: "color", 33: "bool", 39: "str",
                        46: "i32", 49: "u8", 50: "u8", 56: "str",
                        57: "str", 65: "u8", 72: "str", 75: "bool"}],
    # 第三十七輪 D：TextBox42 DataField（41 DataSource=str
    # 已定案，42 型別未證）與 Timer5 未知槽，僅 variant
    # 整鏈走完才採（守衛同上），不入主表不灌分。
    "TextBox": [{42: "str"}],
    "Timer": [{5: "u8"}, {5: "u16"}, {5: "i32"}, {5: "str"}],
}


def _fp_parse_props(stream, class_name, want_pos=False):
    res = _fp_parse_props_once(stream, class_name, want_pos)
    if res[1]:
        return res
    for override in _FP_PROP_VARIANTS.get(class_name or "", ()):
        alt = _fp_parse_props_once(stream, class_name, want_pos, override)
        if alt[1]:
            alt[0]["VARIANT"] = {str(k): v for k, v in override.items()}
            return alt
    return res


# 語意對映：(欄位, {類別: prop id}, 分級)
# 證實=值域/語境多錨點吻合；推定=單一證據鏈；未解不列（欄位 None）
# v15 runtime 類別屬性表證實：prop id = runtime 屬性陣列序號
# （CommandButton 有 BackColor 無 ForeColor、Image/捲軸無顏色
# 屬性、Shape 2=Back/3=Border/15=Fill、FillColor Form30/
# PictureBox31/Shape15 皆序號吻合），見 work_v15/color/report.md。
_FP_COLOR_MAP = {
    "back_color": ({"Label": 3, "Frame": 3, "CheckBox": 3,
                    "OptionButton": 3, "Form": 3, "TextBox": 2,
                    "ListBox": 2, "ComboBox": 2, "DriveListBox": 2,
                    "DirListBox": 2, "FileListBox": 2,
                    "PictureBox": 1, "CommandButton": 3, "Shape": 2,
                    "VBX:SSPanel": 3, "VBX:SSRibbon": 3,
                    "VBX:PicBtn": 3,
                    # 第二十五輪 C：VBX MODEL common -4 BackColor
                    # （probe_vbx_model_v25）+ Elastic/IndexTab custom
                    "VBX:Label3D": 3, "VBX:MhCardDeck": 18,
                    "VBX:Grid": 2, "VBX:MhThreed": 18,
                    "VBX:CGroupBox": 4, "VBX:Spin": 2,
                    "VBX:VideoSoftElastic": 1, "VBX:HMeter": 2,
                    "VBX:MDIChild": 2, "VBX:Mh3dLabel": 2,
                    "VBX:vsPrinter": 3,
                    "VBX:VideoSoftIndexTab": 25,
                    # 第三十一輪 D：MODEL 名表 BackColor 槽
                    "VBX:Mh3dButn": 3, "VBX:MhCommand": 3,
                    "VBX:StatusBar": 2, "VBX:MhState": 14,
                    "VBX:Gauge": 12,
                    # 第三十二輪 D：MODEL 名表 BackColor 槽
                    # （MHEN200/CSPICTUR/SS3D2/field100.dll
                    # MODEL 靜態解析，probe_model3/4/5.log）
                    "VBX:MhFileList": 21, "VBX:csPicture": 2,
                    "VBX:SSDir": 37, "VBX:SSFile": 42,
                    "VBX:SSDrive": 32,
                    "VBX:ClfFld100": 2,
                    # 第三十五輪 D：Data BackColor28 (propmap)
                    "Data": 28,
                    # 第三十六輪 D：MODEL BackColor/Background 槽
                    "VBX:MhTool": 40, "VBX:Mh3dCalendar": 2,
                    # v39E: ImageMan Back2/vsInForm Bar38
                    "VBX:ImageMan": 2, "VBX:vsInForm": 38,
                    # 第三十八輪 D：MODEL BackColor 槽
                    "VBX:CurTimeCtl": 2, "VBX:MhInput": 0,
                    "VBX:MhSpread": 2, "VBX:MHChart": 2}, "證實"),
    "fore_color": ({"Label": 4, "Frame": 4, "CheckBox": 4,
                    "OptionButton": 4, "Form": 4, "TextBox": 3,
                    "ListBox": 3, "ComboBox": 3, "DriveListBox": 3,
                    "DirListBox": 3, "FileListBox": 3,
                    "PictureBox": 4, "VBX:SSCommand": 3,
                    "VBX:SSFrame": 3, "VBX:SSCheck": 3,
                    "VBX:SSOption": 3, "VBX:SSPanel": 22,
                    # 第二十五輪 C：VBX MODEL common -5 ForeColor
                    "VBX:Label3D": 23, "VBX:Grid": 3,
                    "VBX:MhThreed": 19, "VBX:Mh3dLabel": 13,
                    "VBX:VideoSoftElastic": 2,
                    "VBX:VideoSoftIndexTab": 26,
                    # 第三十一輪 D：MODEL 名表 ForeColor 槽
                    "VBX:Mh3dButn": 26, "VBX:MhCommand": 26,
                    "VBX:Gauge": 13,
                    # 第三十二輪 D：MODEL 名表 ForeColor 槽
                    "VBX:MhFileList": 22, "VBX:csPicture": 3,
                    "VBX:SSDir": 5, "VBX:SSFile": 5,
                    "VBX:SSDrive": 4,
                    "VBX:SSMenu": 10,
                    # 第三十五輪 D：Data ForeColor29 (propmap)
                    "Data": 29,
                    # 第三十六輪 D：MODEL ForeColor 槽
                    "VBX:Mh3dCalendar": 13,
                    # 第三十八輪 D：MODEL ForeColor 槽
                    "VBX:CurTimeCtl": 3, "VBX:MhInput": 12,
                    "VBX:MhSpread": 3, "VBX:MHChart": 14,
                    "VBX:vsInForm": 43}, "證實"),
    "border_color": ({"Shape": 3, "Line": 2}, "證實"),
    "fill_color": ({"Shape": 15, "PictureBox": 31, "Form": 30,
                   "VBX:MhTool": 41},
                   "證實"),
}
# 顏色屬性適用類別（runtime 類別表，VB1/2/3 一致；VBX 預設未知
# 不套用）。不在表內者（Image/HScrollBar/VScrollBar/Menu/Timer）
# 無顏色屬性，缺色屬「不適用」非未解。
_FP_COLOR_APPLICABLE = {
    "Form": ("back_color", "fore_color", "fill_color"),
    "PictureBox": ("back_color", "fore_color", "fill_color"),
    "Label": ("back_color", "fore_color"),
    "Frame": ("back_color", "fore_color"),
    "CheckBox": ("back_color", "fore_color"),
    "OptionButton": ("back_color", "fore_color"),
    "TextBox": ("back_color", "fore_color"),
    "ListBox": ("back_color", "fore_color"),
    "ComboBox": ("back_color", "fore_color"),
    "DriveListBox": ("back_color", "fore_color"),
    "DirListBox": ("back_color", "fore_color"),
    "FileListBox": ("back_color", "fore_color"),
    "CommandButton": ("back_color",),
    "Data": ("back_color", "fore_color"),
    "Shape": ("back_color", "border_color", "fill_color"),
    "Line": ("border_color",),
    # 第二十五輪 C：VBX common 顏色預設（MODEL common -4/-5 =
    # runtime 描述子預設 Back 0x80000005/Fore 0x80000008）。
    # 面板/按鈕類底色實際塗色可能被按鈕面覆寫（同 CommandButton
    # 保留，v15 color 報告），只列 ForeColor 預設證實；
    # 清單/格線/牌組/預覽面底色預設實際套繪，列 BackColor。
    "VBX:SSPanel": ("fore_color",),
    "VBX:SSCommand": ("fore_color",),
    "VBX:SSFrame": ("fore_color",),
    "VBX:SSCheck": ("fore_color",),
    "VBX:SSOption": ("fore_color",),
    "VBX:Label3D": ("fore_color",),
    "VBX:MhThreed": ("fore_color",),
    "VBX:Mh3dLabel": ("fore_color",),
    "VBX:Grid": ("back_color", "fore_color"),
    "VBX:MhCardDeck": ("back_color",),
    "VBX:vsPrinter": ("back_color",),
    # custom PROPINFO 預設（GS.VBX：Elastic Back 0xc0c0c0/Fore 0、
    # IndexTab Back 0xc0c0c0/Fore 0，probe_vbx_model_v25）
    "VBX:VideoSoftElastic": ("back_color", "fore_color"),
    "VBX:VideoSoftIndexTab": ("back_color", "fore_color"),
    # 第三十一輪 D：按鈕類底色可能被按鈕面覆寫（同 SSCommand
    # 保留），只列 ForeColor 預設證實；狀態列/量表底色預設
    # 實際套繪，列 BackColor（Gauge 另列 ForeColor）。
    "VBX:Mh3dButn": ("fore_color",),
    "VBX:MhCommand": ("fore_color",),
    "VBX:StatusBar": ("back_color",),
    "VBX:MhState": ("back_color",),
    "VBX:Gauge": ("back_color", "fore_color"),
    # 第三十二輪 D：清單/圖片面底色預設實際套繪（同 Grid/
    # MhCardDeck），列 Back+Fore；SSMenu 選單面只列 Fore；
    # ClfFld100 無 ForeColor 槽，只列 Back。
    "VBX:MhFileList": ("back_color", "fore_color"),
    "VBX:csPicture": ("back_color", "fore_color"),
    "VBX:SSDir": ("back_color", "fore_color"),
    "VBX:SSFile": ("back_color", "fore_color"),
    "VBX:SSDrive": ("back_color", "fore_color"),
    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
    # 第三十八輪 D：common Back/Fore 預設實際套繪
    "VBX:CurTimeCtl": ("back_color", "fore_color"),
    "VBX:MhInput": ("back_color", "fore_color"),
    "VBX:MhSpread": ("back_color", "fore_color"),
    "VBX:MHChart": ("back_color", "fore_color"),
    # v39E: ImageMan/vsInForm 已存色槽 (MODEL 名表)
    "VBX:ImageMan": ("back_color",),
    "VBX:vsInForm": ("back_color", "fore_color"),
}
# 第二十五輪 C：custom PROPINFO 顏色預設覆寫（非 common 描述子值）
_FP_COLOR_DEFAULT_CUSTOM = {
    ("VBX:VideoSoftElastic", "back_color"): (0xC0C0C0, "#c0c0c0"),
    ("VBX:VideoSoftElastic", "fore_color"): (0, "#000000"),
    ("VBX:VideoSoftIndexTab", "back_color"): (0xC0C0C0, "#c0c0c0"),
    ("VBX:VideoSoftIndexTab", "fore_color"): (0, "#000000"),
}
# 設計預設（runtime 屬性描述子 default 欄，VB1/2/3 同值）：
# 串流文法走完且槽位缺席 = 預設未儲存（稀疏序列化），非未解。
_FP_COLOR_DEFAULTS = {
    "back_color": (0x80000005, "#ffffff", "COLOR_WINDOW"),
    "fore_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "border_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "fill_color": (0, "#000000", "RGB(0,0,0)"),
}
# v41E: VB4 顏色預設分兩套 (VB40016 seg50 propmap 共通碼:
# -4 BackColor 預設 0x80000005 COLOR_WINDOW / -59 BackColor
# 預設 0x8000000f COLOR_BTNFACE; -5 ForeColor 0x80000008 /
# -60 ForeColor 0x80000012 COLOR_BTNTEXT)。btnface 類:
# Form/MDIForm? (MDI -4) PictureBox/Label/Frame/
# CommandButton/CheckBox/OptionButton 用 -59/-60, 其餘
# (TextBox/ListBox/ComboBox/Dir/Drive/File/Data/Shape)
# 用 -4/-5 同 VB1-3。hex 為 Win3.1 系統色近似對映
# (_FP_SYS_COLORS), raw 值證實。
_VB4_BTNFACE_CLASSES = {"Form", "PictureBox", "Label", "Frame",
                        "CommandButton", "CheckBox",
                        "OptionButton"}
_VB4_COLOR_DEFAULTS = {
    "back_color": (0x8000000F, "#c0c0c0", "COLOR_BTNFACE"),
    "fore_color": (0x80000012, "#000000", "COLOR_BTNTEXT"),
}
# v41E: VB4 Appearance pid (propmap 證實, 共通碼 -57,
# 描述子預設 1=3D, 0=Flat; 11 支 stored 全為 0 稀疏序列化)
_VB4_APPEARANCE_PID = {
    "Form": 65, "MDIForm": 65, "PictureBox": 59, "Label": 39,
    "Frame": 29, "CommandButton": 31, "CheckBox": 34,
    "OptionButton": 31, "ComboBox": 43, "ListBox": 44,
    "TextBox": 48, "DriveListBox": 32, "DirListBox": 33,
    "FileListBox": 43, "Image": 21, "Data": 39}
# 第二十四輪 C：字型槽逐類定案（runtime propmap VB1/2/3 一致
# ＋VBX MODEL 序號；未列者預設 12）。舊表只列 4 類，其餘
# 類別 font 值已循序解析進 props 卻被 appearance 漏讀：
# SSPanel16（92 支 119 例）、ctCHECK17/ctTIPS6（126 支
# 45/46 例）、Grid10、Drive/Dir16、File23、vsInForm7。
# vsPrinter FontName=14 但串流 prop4 為內嵌 blob、prop14
# 型別未定案，不入表（維持未解，不猜）。
_FP_FONT_PROP = {"CommandButton": 11, "ListBox": 11,
                 "DriveListBox": 16, "DirListBox": 16,
                 "FileListBox": 23, "Data": 9,
                 "VBX:VideoSoftElastic": 17,
                 "VBX:MhThreed": 11, "VBX:SSPanel": 16,
                 "VBX:Grid": 10, "VBX:ctCHECK": 17,
                 "VBX:ctTIPS": 6, "VBX:vsInForm": 7,
                 "VBX:FXLabel": 10, "VBX:Mh3dLabel": 9,
                 "VBX:Mh3dButn": 12, "VBX:MhCommand": 12,
                 "VBX:CGroupBox": 9, "VBX:SSCombo": 14,
                 "VBX:SSDir": 14, "VBX:SSFile": 14,
                 "VBX:SSDrive": 13,
                 "VBX:VideoSoftIndexTab": 13,
                 "VBX:SSList": 15,
                 "VBX:PicBtn": 12, "VBX:StatusBar": 11,
                 # 第三十二輪 D：MODEL FontName 槽
                 "VBX:MhFileList": 14, "VBX:csPicture": 11,
                 "VBX:SSMenu": 4, "VBX:Mh3dCalendar": 9, "VBX:vsPrinter": 14, "VBX:MhInput": 8, "VBX:CurTimeCtl": 9, "VBX:MhSpread": 10, "VBX:MHChart": 10}  # PicBtn v24-E/StatusBar v25-E MODEL
# 第十五輪 C 更正：runtime propmap 證實 Frame prop10=Visible
# （Frame 無 BorderStyle 屬性）、PictureBox prop10=Visible、
# BorderStyle=36（共通 -29，預設 1）；Label prop10=Visible、
# BackStyle=31、BorderStyle=19。第十四輪 Frame/PictureBox
# prop10 BorderStyle 與 Label prop10 BackStyle 皆誤指派。
_FP_BORDER_MAP = {  # prop id -> (有值時語意, 分級)
    "Form": (34, "證實"), "Label": (19, "證實"),
    "TextBox": (19, "證實"),
    "PictureBox": (36, "證實"), "Image": (15, "證實"),
    # 第二十四輪 C：Shape13/Line11（runtime propmap 序號，
    # 型別 u8 既有；語料儲存 Shape=0 透明、Line=3 點線，
    # 舊版未指派欄位、GUI 一律實線繪製）
    "Shape": (13, "證實"), "Line": (11, "證實"),
    # 第二十五輪 C：VBX BorderStyle（MODEL common -29：
    # Grid41/GRAPH14/MMControl1/ImageMan18/vsPrinter2；
    # custom PROPINFO：MDIChild14/Mh3dLabel28/MhInput1，
    # probe_vbx_model_v25）
    "VBX:Grid": (41, "證實"), "VBX:GRAPH": (14, "證實"),
    "VBX:MMControl": (1, "證實"), "VBX:ImageMan": (18, "證實"),
    "VBX:vsPrinter": (2, "證實"), "VBX:MDIChild": (14, "證實"),
    "VBX:Mh3dLabel": (28, "證實"), "VBX:MhInput": (1, "證實"),
    # 第三十二輪 D：MODEL BorderStyle 槽（SSDir/SSFile custom
    # 預設1、MhFileList40/csPicture21 common-29 預設1，
    # probe_model3/4.log）
    "VBX:SSDir": (4, "證實"), "VBX:SSFile": (4, "證實"),
    "VBX:MhFileList": (40, "證實"), "VBX:csPicture": (21, "證實"),
    # 第三十六輪 D：MODEL BorderStyle 槽（PROPINFO 預設未定案，
    # 不入 _FP_BORDER_DEFAULT，缺存維持未解不灌分）
    "VBX:MhTool": (47, "證實"), "VBX:Mh3dCalendar": (28, "證實"),
    # 第三十八輪 D：MODEL Border/BorderStyle 槽
    # (CurTimeCtl Border14 enum 預設0、MhSpread BorderStyle79
    # 預設0、MHChart BorderStyle3 common-29 預設1)
    "VBX:CurTimeCtl": (14, "證實"), "VBX:MhSpread": (79, "證實"),
    "VBX:MHChart": (3, "證實"),
}
# 第二十四輪 C：BorderStyle 描述子預設（VBRUN100/200/300
# 資料段描述子 default 欄＋類別屬性陣列引用反查，
# work_v24/c_form/probe_border_classes.py；PictureBox 為
# 共通代碼 -29、預設 1，第十五輪 C 定案）。語料儲存值
# 全為非預設（Label 只存 1、TextBox/PictureBox 只存 0、
# Image 只存 1、Shape 只存 0/6、Line 只存 3），稀疏
# 序列化吻合：文法走完且槽位缺席＝預設未儲存（預設證實，
# 同顏色分級）；文法未走完且缺席維持未解。
_FP_BORDER_DEFAULT = {"Form": 2, "Label": 0, "TextBox": 1,
                      "PictureBox": 1, "Image": 0,
                      "Shape": 1, "Line": 1,
                      # 第二十五輪 C：common -29 預設 1（同
                      # PictureBox 共通代碼，v15 定案）；custom
                      # PROPINFO 預設 MDIChild2/Mh3dLabel0/MhInput0
                      "VBX:Grid": 1, "VBX:GRAPH": 1,
                      "VBX:MMControl": 1, "VBX:ImageMan": 1,
                      "VBX:vsPrinter": 1, "VBX:MDIChild": 2,
                      "VBX:Mh3dLabel": 0, "VBX:MhInput": 0,
                      # 第三十二輪 D：custom/common-29 預設1
                      "VBX:SSDir": 1, "VBX:SSFile": 1,
                      "VBX:MhFileList": 1, "VBX:csPicture": 1,
                      # 第三十八輪 D：PROPINFO/common-29 預設
                      "VBX:CurTimeCtl": 0, "VBX:MhSpread": 0,
                      "VBX:MHChart": 1}
# 第二十五輪 C：VBX 斜邊/邊框狀態槽（MODEL PROPINFO 預設欄 +8，
# probe_propinfo_v25/probe_vbx_model_v25；stored 值語料分布見
# candidate_census_v25.log。SSPanel BevelOuter stored 0/1/2=
# 115/239/25、缺存預設 2，舊 GUI 一律凸起斜邊為視覺缺陷）。
# 欄位 -> (prop id, PROPINFO 預設)
# 第二十六輪 C：VBX 外觀 extra 槽（THREED.VBX MODEL PROPINFO
# +8 預設、+12 enum 字串表實測）：Font3D 0None/1Raised-light/
# 2Raised-heavy/3Inset-light/4Inset-heavy；SSPanel FloodType
# 0None/1L->R/2R->L/3T->B/4B->T/5Circle、FloodPercent 預設0、
# FloodShowPct 預設1、ShadowColor 0DarkGrey/1Black。舊版全忽略，
# Font3D 非零 394 例（92 支）文字陰影缺失。
_FP_VBX_EXTRA_MAP = {
    "VBX:SSPanel": {"flood_type": (30, 0), "flood_percent": (32, 0),
                    "shadow_color": (33, 0), "flood_show_pct": (34, 1),
                    "font3d": (35, 0)},
    "VBX:SSCommand": {"font3d": (29, 0)},
    "VBX:SSFrame": {"shadow_color": (24, 0), "font3d": (25, 0)},
    "VBX:SSCheck": {"font3d": (26, 0)},
    "VBX:SSOption": {"font3d": (26, 0)},
}
# 第二十六輪 C：固定 Windows chrome 類別（runtime propmap 無
# BorderStyle 槽，邊框由標準視窗類別樣式決定：Button 斜邊、
# Frame=BS_GROUPBOX、ListBox/ComboBox/Dir/Drive/FileListBox
# WS_BORDER、ScrollBar 固定框；GUI 已照此繪製）。文法走完才
# 標 fixed_chrome_proven，量測另列子帶（鏡像升版揭露）。
_FP_FIXED_CHROME = {"CommandButton", "Frame", "ListBox", "ComboBox",
                    "DriveListBox", "DirListBox", "FileListBox",
                    "HScrollBar", "VScrollBar"}
# 第三十輪 D：MODEL pprops 無 BorderStyle/bevel 槽的 VBX 類別
# （名表見 _EXP_VBX_PROP_NAMES，MODEL 證實；邊框為類別固定
# 外觀、無設計時可調欄位，同固定 chrome 邏輯）。文法走完才
# 計證實子帶 border_no_border_property_fixed_proven。
# CGroupBox（Raised/Shadow 槽）/Mh3dButn（Style/BorderColor）/
# MhThreed（BorderColor/Inner/Outer）有邊框相關槽，不入表。
_FP_NO_BORDER_MODEL = {"VBX:MhCardDeck", "VBX:PictureClip",
                       "VBX:Spin", "VBX:MhState", "VBX:StatusBar",
                       "VBX:MhCommand", "VBX:HMeter", "VBX:Gauge",
                       # 第三十一輪 D：MhCommand/MhInvisible
                       # MODEL 名表無 BorderStyle/bevel 槽
                       # （MhCommand 原已在表，MhInvisible 新增）
                       "VBX:MhInvisible",
                       # 第三十二輪 D：MODEL 無 BorderStyle/
                       # bevel 槽（SS3D2 SSDrive、VBASCROL、
                       # INICON2 Init、MSLOT1 VBMailslots、
                       # field100.dll ClfFld100 MODEL 全表）
                       "VBX:SSDrive", "VBX:VBAScroll",
                       "VBX:Init", "VBX:VBMailslots",
                       "VBX:ClfFld100",
                       # v39E: MODEL 無 BorderStyle 槽
                       "VBX:VBMsg", "VBX:VideoSoftAwk",
                       "VBX:MsgBlaster", "VBX:CSFORM"}
_FP_BEVEL_MAP = {
    # 第三十二輪 D：SSMenu BevelTopMenu11/BevelDropdown12
    # （SS3D3.VBX MODEL PROPINFO 預設0，串流儲存 1/1）
    "VBX:SSMenu": {"bevel_topmenu": (11, 0),
                   "bevel_dropdown": (12, 0)},
    "VBX:SSPanel": {"bevel_outer": (25, 2), "bevel_inner": (26, 0),
                    "bevel_width": (23, 1),
                    "bevel_border_width": (24, 3),
                    "outline": (28, 0)},
    "VBX:SSCommand": {"bevel_width": (24, 2), "outline": (26, 1)},
    "VBX:SSRibbon": {"bevel_width": (24, 2), "outline": (25, 1)},
    "VBX:SSFrame": {"shadow_style": (26, 0)},
    "VBX:Label3D": {"border_state": (25, 0),
                    "border_thickness": (26, 1)},
    "VBX:VideoSoftElastic": {"bevel_inner": (29, 3),
                             "bevel_outer": (30, 2),
                             "bevel_border_width": (26, 6)},
    # 第三十八輪 D：VideoSoftIndexTab 無 BorderStyle 槽，
    # 邊框由 BorderWidth47 (MODEL PROPINFO 預設0) +
    # TabOutlineColor46 決定；stored 值證實計邊框子帶。
    "VBX:VideoSoftIndexTab": {"border_width": (47, 0)},
}
# 第十五輪 C：Enabled/Visible 槽（runtime 類別 propmap 定案，
# VB1/VB2/VB3 一致；None=該類別無此屬性，如 Line/Shape 無
# Enabled、Timer 無 Visible）。描述子 default=-1（True），
# 串流僅存非預設值（主 31 支 stored 值全為 0），缺存且循序
# 解析走完時判預設 True 計推定；stored 值計證實。
_FP_EV_MAP = {
    "Form": (9, 46), "Label": (9, 10), "Frame": (9, 10),
    "CheckBox": (9, 10), "OptionButton": (9, 10),
    "CommandButton": (8, 9), "TextBox": (8, 9),
    "ComboBox": (8, 9), "ListBox": (8, 9),
    "PictureBox": (9, 10),
    # v41E 更正: Dir/Drive/File Enabled=8/Visible=9
    # (VBRUN200/300 與 VB40016 propmap 序號; 舊 (9,10)
    # 誤讀 Visible 為 Enabled、MousePointer 為 Visible,
    # 92 支 Dir4+File8 例 Visible=False 誤繪)
    "DirListBox": (8, 9), "DriveListBox": (8, 9),
    "FileListBox": (8, 9),
    "HScrollBar": (6, 7), "VScrollBar": (6, 7),
    "Line": (None, 7), "Shape": (None, 8),
    "Image": (7, 8), "Menu": (5, 2), "Timer": (2, None),
    "Data": (6, 7),
    # 第十九輪 A：VBX MODEL pprops 對映（證據同型別表註解；
    # 跨版本變體 Enabled/Visible 位置一致，stored 全為 0）
    "VBX:SSCheck": (8, 9), "VBX:SSFrame": (8, 9),
    "VBX:SSOption": (8, 9), "VBX:SSCommand": (8, 9),
    "VBX:SSPanel": (8, 9), "VBX:SSRibbon": (8, 9),
    "VBX:Label3D": (8, 9), "VBX:Mh3dButn": (8, 9),
    "VBX:Grid": (8, 9), "VBX:CGroupBox": (8, None),
    "VBX:MhCardDeck": (6, 7), "VBX:MhThreed": (6, 7),
    "VBX:GRAPH": (6, 7), "VBX:Gauge": (6, 7),
    # 第二十二輪盲測 MODEL pprops：Mh3dLabel Enabled6/
    # Visible21、MhTimer Enabled2 無 Visible、
    # ToolButton Enabled7/Visible8
    "VBX:Mh3dLabel": (6, 21), "VBX:MhTimer": (2, None),
    "VBX:ToolButton": (7, 8),
    "VBX:Spin": (None, 7), "VBX:HMeter": (None, 7),
    "VBX:MhInvisible": (2, None), "VBX:MMControl": (4, 14),
    "VBX:VideoSoftElastic": (15, 8),
    "VBX:VideoSoftIndexTab": (22, 7), "VBX:MDIChild": (11, 8),
    "VBX:MhInput": (5, 32),
    # 第二十輪 B：長尾類別 MODEL pprops 補齊。vsPrinter/MhTool/
    # MhCommand/MhState/Mh3dCalendar/SSFile/SSDir/SSDrive/ImageMan
    # 為第十九輪 MODEL 盤點已得但未入表者；CurTimeCtl（QPRO.DLL，
    # Visible 8 無 Enabled）/StatusBar（STATUS.DLL，Visible 7 無
    # Enabled）/ClfFld100（field100.dll，無 EV）為 .dll 內 MODEL
    # （第十九輪盤點只走 *.vbx 而漏）；MhSpread(8,9)/MhFileList
    # (6,7)/MHChart(7,21)/csPicture(22,25) 為 finder 因 PROPINFO
    # 名稱驗證過嚴（名稱為空白/子字串）漏檢、手動解析 pprops
    # 定案；VBMailslots Enabled 3 無 Visible。TxtWnd 語料無 VBX
    # 檔，維持未解不入表。
    "VBX:vsPrinter": (12, 9), "VBX:MhTool": (7, 8),
    "VBX:MhCommand": (8, 9), "VBX:MhState": (6, 7),
    "VBX:Mh3dCalendar": (6, 22), "VBX:SSFile": (10, 11),
    "VBX:SSDir": (10, 11), "VBX:SSDrive": (9, 10),
    "VBX:ImageMan": (17, 7), "VBX:CurTimeCtl": (None, 8),
    "VBX:StatusBar": (None, 7), "VBX:MhSpread": (8, 9),
    "VBX:MhFileList": (6, 7), "VBX:MHChart": (7, 21),
    "VBX:csPicture": (22, 25), "VBX:VBMailslots": (3, None),
    # 第二十二輪 B：v20 盲測新類別 MODEL pprops 定案
    # （CTCHECK/CTTIPS/SPIN/MLIST/BLFX10/EMEDIT/VBPICBTN.VBX
    # 靜態解析，work_v22/b_form/research_vbx_ev_v22.log；
    # CTTIPS MODEL 奇數偏移 359，舊 finder 步長 2 漏檢）。
    # ctTIPS 無 Visible（Enabled 19）；AniPushButton
    # （ANIBUTON.VBX 無 MODEL 字串表）/TxtWnd（語料無 VBX）/
    # vsViewPort（Visible pid 12 共通與 26 具名重複，歧義）
    # 維持未解不入表。
    "VBX:ctCHECK": (16, 8), "VBX:ctTIPS": (19, None),
    "VBX:SpinButton": (6, 7), "VBX:MListBox": (4, 23),
    "VBX:BL3DPush": (9, 8), "VBX:Editor": (9, 10),
    "VBX:PicBtn": (8, 9),
}
# MODEL 證實無 Enabled/Visible 屬性者（值 None，非未解）
# 第二十輪 B 補：CommonDialog（CMDIALOG.VBX 三變體 MODEL
# 36-38 props 皆無 -10/-11，finder 因 PROPINFO 名稱指向字串
# 中段漏檢）、ClfFld100（field100.dll MODEL 14 props 無 EV）、
# MsgBlaster/SSMenu/VBAScroll/VBMsg/Init/CSPict/VideoSoftAwk
# （MODEL pprops 無 -10/-11）皆為 MODEL 證實無此屬性，非未解。
_FP_EV_NO_PROP = {"VBX:PictureClip", "VBX:CSFORM", "VBX:vsInForm",
                  "VBX:CommonDialog", "VBX:ClfFld100",
                  "VBX:MsgBlaster", "VBX:SSMenu",
                  "VBX:VBAScroll", "VBX:VBMsg", "VBX:Init",
                  "VBX:CSPict", "VBX:VideoSoftAwk",
                  # 第二十二輪 B：MODEL pprops 無 -10/-11 定案
                  # （BLFX10/VBDLG31/VBCTL3D/DBTTIP/MSGHOOK/
                  # VBIO.VBX，research_vbx_ev_v22.log）
                  "VBX:BLCtl3D", "VBX:BLFormEx", "VBX:CommDlg",
                  "VBX:Ctl3D", "VBX:DBTTip", "VBX:MsgHook",
                  "VBX:VBIO"}
# 第二十二輪 B：Alignment 槽 MODEL 定案，列舉字串證實
# （THREED.VBX：SSCheck/SSOption 0左/1右、SSFrame 0左/1右/2中、
# SSPanel 0-8 九宮格 左上/左中/左下/右上/右中/右下/中上/中中/中下；
# CTCHECK.VBX 0左/1右；BLFX10.VBX BL3DPush 0左/1右/2中）
_FP_RUNTIME_INVISIBLE = {
    "VBX:PictureClip", "VBX:ctTIPS", "VBX:DBTTip",
    "VBX:CommonDialog", "VBX:CommDlg", "VBX:MsgBlaster",
    "VBX:VBMsg", "VBX:MsgHook", "VBX:Init", "VBX:VBIO",
    "VBX:SSMenu", "VBX:VBMailslots", "VBX:VideoSoftAwk",
    "VBX:Ctl3D", "VBX:BLCtl3D", "VBX:BLFormEx",
    "VBX:vsInForm", "VBX:CSFORM"}
_FP_ALIGN_MAP = {"Label": (20, "證實", 0),
                 "TextBox": (36, "證實", 0),
                 "CheckBox": (25, "證實", 0),
                 "OptionButton": (25, "證實", 0),
                 "VBX:SSCheck": (23, "證實", 0),
                 "VBX:SSOption": (23, "證實", 0),
                 "VBX:SSFrame": (22, "證實", 0),
                 "VBX:SSPanel": (36, "證實", 7),
                 "VBX:ctCHECK": (29, "證實", 0),
                 "VBX:BL3DPush": (27, "證實", 0),
                 "VBX:Label3D": (24, "證實", 0),
                 "VBX:MhThreed": (32, "證實", 0)}
# 第二十五輪 C：Alignment 預設（runtime 描述子 default=0，
# Label/TextBox/Check/Option 四變體一致，probe_defaults_v25；
# SSPanel PROPINFO 預設 7=中中，其餘 VBX PROPINFO 預設 0）。
# TextBox Alignment36 由推定升證實（描述子+序號+stored 值 1/2）。


def _fp_appearance(stream, class_name):
    """外觀屬性 dict（JSON 可序列化）：顏色/字型/邊框/對齊/
    Enabled/Visible/Default/Cancel/Value/TabIndex/ScaleMode/Tag，
    每欄附 confidence（證實/推定/未解）；缺值欄位為 None，
    不把預設值冒充解析值。props 原始值保留供判讀。"""
    props, ok, err = _fp_parse_props(stream, class_name)
    return _fp_appearance_from_props(props, class_name, ok, err)


def _fp_appearance_from_props(props, class_name, ok, err,
                              font_override=None, vb4=False):
    """v40E：由已解析 props 衍生 appearance（VB4 屬性串流
    共用）。v41E: VB4 pid 語意已由 VB40016.DLL seg50
    類別 propmap 靜態提取證實 (共通碼表+per-class 表,
    index=串流 pid), 不再整體降級; vb4=True 時顏色預設
    改 btnface/btntext 套、加 Appearance 欄位。"""
    cls = class_name or ""
    conf = {}
    out = {"parse_ok": ok, "parse_error": err,
           "props": {str(k): (list(v) if isinstance(v, tuple) else v)
                     for k, v in props.items()},
           "confidence": conf}
    base = "證實" if ok else "推定"
    applicable = _FP_COLOR_APPLICABLE.get(cls, ())
    for field, (mp, tier) in _FP_COLOR_MAP.items():
        pid = mp.get(cls)
        val = props.get(pid) if pid is not None else None
        out[field] = _fp_color_hex(val) if val is not None else None
        out[field + "_raw"] = val
        out[field + "_default"] = None
        out[field + "_default_raw"] = None
        if val is not None:
            conf[field] = tier if ok else "推定"
            out[field + "_source"] = "stored"
        elif ok and field in applicable:
            # 文法走完 + 槽位缺席 + runtime 描述子預設 = 預設未儲存
            _cust = _FP_COLOR_DEFAULT_CUSTOM.get((cls, field))
            if _cust is not None:
                draw, dhex = _cust
            elif vb4 and cls in _VB4_BTNFACE_CLASSES and \
                    field in _VB4_COLOR_DEFAULTS:
                # v41E VB4 btnface/btntext 預設 (propmap -59/-60)
                draw, dhex, _dname = _VB4_COLOR_DEFAULTS[field]
            else:
                draw, dhex, _dname = _FP_COLOR_DEFAULTS[field]
            out[field + "_default"] = dhex
            out[field + "_default_raw"] = draw
            conf[field] = "預設證實"
            out[field + "_source"] = "default"
        else:
            conf[field] = "未解"
            out[field + "_source"] = "none"
    # 實例級顏色分類（v15）：stored/default/no_color_property/
    # parse_fail/vbx_unknown
    _srcs = [out[f + "_source"] for f in _FP_COLOR_MAP]
    if "stored" in _srcs:
        out["color_classification"] = "stored"
    elif "default" in _srcs:
        out["color_classification"] = "default"
    elif cls in _FP_COLOR_APPLICABLE:
        out["color_classification"] = "parse_fail"
    elif cls.startswith("VBX:"):
        out["color_classification"] = "vbx_unknown"
    else:
        out["color_classification"] = "no_color_property"
    # 第二十五輪 C：MhCardDeck BackColor18 已入 _FP_COLOR_MAP
    # （MODEL common -4），舊推定覆寫移除，stored 計證實。
    fpid = _FP_FONT_PROP.get(cls, 12)
    font = props.get(fpid)
    if cls == "VBX:vsPrinter" and isinstance(font, str):
        # 第三十八輪 D：vsPrinter FontName14 為 String 槽
        # (MODEL type1)，字型由 14/15/16/17/18 組裝；
        # 舊 font blob 誤讀使 size/flag 為位元垃圾。
        _sz = props.get(15)
        font = (font, _sz if isinstance(_sz, (int, float))
                and 0 < _sz < 200 else 0,
                (1 if props.get(16) else 0)
                | (2 if props.get(17) else 0)
                | (4 if props.get(18) else 0))
    # 第二十四輪 C：字型值合理性守衛（名稱可印、大小 0-200pt）；
    # vsPrinter prop4 內嵌 blob 被 font 型別誤讀的垃圾 tuple
    # （名稱含控制字元、size=0）不冒充字型，維持未解。
    if isinstance(font, tuple) and len(font) == 3 and not (
            font[0] and all(32 <= ord(c) < 127 for c in font[0])
            and 0 < font[1] < 200):
        font = None
    if isinstance(font, tuple) and len(font) == 3:
        name, size, flag = font
        out["font"] = {"name": name, "size": size, "flag": flag,
                       "bold": bool(flag & 1), "italic": bool(flag & 2),
                       "underline": bool(flag & 4),
                       "strikethrough": bool(flag & 8),
                       "style_bits": flag & 15,
                       "flag_high": flag >> 4}
        conf["font"] = base
        # 第十五輪 C 定案：flag 低 nibble=樣式位元（bit0 粗體、
        # bit1 斜體、bit2 底線、bit3 刪除線），與 runtime
        # LOGFONT 佈局（lfWeight>550、lfItalic+0xa、
        # lfUnderline+0xb、lfStrikeOut+0xc，VBRUN100/200/300
        # CreateFontIndirect 前組裝 style byte 同序）及串流
        # 分布（低 nibble 僅 0/1/2/3/5/7）吻合，計證實；
        # 高 nibble 16 值全出現、逐 exe 聚集而與字型無關，
        # 為保留/未初始化位元，不作樣式判讀（推定，見報告）。
        conf["font_style"] = base
    else:
        out["font"] = None
        conf["font"] = "未解"
        conf["font_style"] = "未解"
    # 第二十六輪 C：字型缺存預設（推定不計證實）。文法走完且
    # 字型槽缺席=未儲存；預設名/大小證據：VB2/VB3 runtime
    # Helv->MS Sans Serif 別名表、GUI 既有 8.25pt 假設、缺存
    # Label 高度中位 255 twips。但儲存值含 MS Sans Serif
    # 8.25/regular 262 例（92 支），序列化非單純等值省略，
    # 故 font_default 只標推定，font_render 證實僅限解析字型。
    if font_override:
        # v40E VB4 Font 物件（名稱/大小/weight 字面儲存，
        # pid 表＋物件形證實；italic/underline 旗標區未定案
        # 不猜，僅 bold=weight>=700）
        _fo = font_override
        out["font"] = {"name": _fo.get("name"),
                       "size": _fo.get("size"),
                       "flag": 1 if _fo.get("bold") else 0,
                       "bold": bool(_fo.get("bold")),
                       "italic": False, "underline": False,
                       "strikethrough": False,
                       "style_bits": 1 if _fo.get("bold") else 0,
                       "flag_high": 0,
                       "weight": _fo.get("weight")}
        conf["font"] = "證實"
        conf["font_style"] = "推定"
    out["font_default"] = None
    # v40E: 字型槽 pid12 類別（Label/Check/Option/Frame/
    # TextBox/ComboBox runtime propmap、SS*/Label3D MODEL
    # FontName12）缺存同列 font_default 推定（預覽套用；
    # 分級維持預設推定不計證實，同 v26 定案）
    if out["font"] is None and ok and (
            cls in _FP_FONT_PROP or cls in (
                "Label", "CheckBox", "OptionButton", "Frame",
                "TextBox", "ComboBox", "PictureBox",
                "VBX:SSCommand",
                "VBX:SSCheck", "VBX:SSOption", "VBX:SSFrame",
                "VBX:Label3D")
            # v41E VB4 有 Font 物件槽類別 (propmap -48)
            or (vb4 and cls in ("Form", "Data"))):
        out["font_default"] = {
            "name": "MS Sans Serif", "size": 8.25, "flag": 0,
            "bold": False, "italic": False, "underline": False,
            "strikethrough": False, "style_bits": 0, "flag_high": 0}
        conf["font"] = "預設推定"
        conf["font_style"] = "預設推定"
    # 第二十六輪 C：Image 無 BackColor/ForeColor 屬性（runtime
    # 類別表），底透明為證實呈現（v25 已改透明繪製，量測鏡像
    # 仍計 approx）；固定 chrome 見 _FP_FIXED_CHROME。
    out["transparent_proven"] = bool(
        cls == "Image" and ok
        and out.get("color_classification") == "no_color_property")
    out["fixed_chrome_proven"] = bool(cls in _FP_FIXED_CHROME and ok)
    if cls in _FP_BORDER_MAP:
        pid, tier = _FP_BORDER_MAP[cls]
        out["border_style"] = props.get(pid)
        out["border_style_default"] = None
        if pid in props:
            conf["border_style"] = tier if ok else "推定"
            out["border_style_source"] = "stored"
        elif ok and cls in _FP_BORDER_DEFAULT:
            # 文法走完＋槽位缺席＝預設未儲存（描述子預設證實）
            out["border_style_default"] = _FP_BORDER_DEFAULT[cls]
            conf["border_style"] = "預設證實"
            out["border_style_source"] = "default"
        elif ok:
            # 第三十八輪 D：預設未定案類別缺存維持未解
            # (MhTool/Mh3dCalendar; 舊版 KeyError 潛在缺陷)
            conf["border_style"] = "未解"
            out["border_style_source"] = "none"
        else:
            conf["border_style"] = "未解"
            out["border_style_source"] = "none"
    else:
        out["border_style"] = None
        out["border_style_default"] = None
        out["border_style_source"] = "none"
        conf["border_style"] = "未解"
    # 第二十五輪 C：VBX 斜邊/邊框狀態（PROPINFO 預設證實；
        # stored+文法走完=證實、缺存+走完=預設證實、其餘推定/未解）
    for _fld, (_pid, _dflt) in _FP_BEVEL_MAP.get(cls, {}).items():
        if _pid in props:
            out[_fld] = props[_pid]
            out[_fld + "_default"] = None
            out[_fld + "_source"] = "stored"
            conf[_fld] = base
        elif ok:
            out[_fld] = None
            out[_fld + "_default"] = _dflt
            out[_fld + "_source"] = "default"
            conf[_fld] = "預設證實"
        else:
            out[_fld] = None
            out[_fld + "_default"] = None
            out[_fld + "_source"] = "none"
            conf[_fld] = "未解"
    # 第二十六輪 C：VBX extra（Font3D/Flood/ShadowColor；
    # stored+走完=證實、缺存+走完=預設證實、其餘未解）。
    # FloodColor 為顏色槽（pid31，PROPINFO 預設 0x00FF0000
    # =VB BGR 藍），另以 hex 欄位呈現。
    for _fld, (_pid, _dflt) in _FP_VBX_EXTRA_MAP.get(cls, {}).items():
        if _pid in props:
            out[_fld] = props[_pid]
            out[_fld + "_default"] = None
            out[_fld + "_source"] = "stored"
            conf[_fld] = base
        elif ok:
            out[_fld] = None
            out[_fld + "_default"] = _dflt
            out[_fld + "_source"] = "default"
            conf[_fld] = "預設證實"
        else:
            out[_fld] = None
            out[_fld + "_default"] = None
            out[_fld + "_source"] = "none"
            conf[_fld] = "未解"
    if cls == "VBX:SSPanel":
        _fc = props.get(31)
        out["flood_color"] = _fp_color_hex(_fc) if _fc is not None \
            else None
        out["flood_color_default"] = (
            None if _fc is not None else
            _fp_color_hex(0x00FF0000) if ok else None)
        conf["flood_color"] = base if _fc is not None else (
            "預設證實" if ok else "未解")
    # 第二十四輪 C：Label WordWrap=30/AutoSize=25、TextBox
    # MultiLine=23（runtime propmap 序號）。stored 值證實
    # （文法走完）/推定（未走完）；缺存且文法走完判預設
    # False 推定（稀疏序列化，同 Enabled/Visible 分級）；
    # 其餘 None 未解。GUI 僅以 TextBox MultiLine 決定單行
    # 裁切；Label WordWrap 只影響 AutoSize 方向，固定尺寸
    # 標籤恆換行（ZANTI Form7 長段落標籤證據），不作開關。
    for _fld, _pid in (("word_wrap", 30 if cls == "Label" else None),
                       ("auto_size", 25 if cls == "Label" else None),
                       ("multi_line",
                        23 if cls == "TextBox" else None)):
        if _pid is None:
            out[_fld] = None
            conf[_fld] = "不適用"
        elif _pid in props:
            out[_fld] = bool(props[_pid])
            conf[_fld] = base
        elif ok:
            # 第二十五輪 C：描述子 default=0（probe_defaults_v25：
            # WordWrap/AutoSize/MultiLine 三變體皆 0），預設證實
            out[_fld] = False
            conf[_fld] = "預設證實"
        else:
            out[_fld] = None
            conf[_fld] = "未解"
    if cls in _FP_ALIGN_MAP:
        pid, tier, _adflt = _FP_ALIGN_MAP[cls]
        out["alignment"] = props.get(pid)
        if pid in props:
            out["alignment_default"] = None
            out["alignment_source"] = "stored"
            conf["alignment"] = tier if ok else "推定"
        elif ok:
            out["alignment_default"] = _adflt
            out["alignment_source"] = "default"
            conf["alignment"] = "預設證實"
        else:
            out["alignment_default"] = None
            out["alignment_source"] = "none"
            conf["alignment"] = "未解"
    else:
        out["alignment"] = None
        out["alignment_default"] = None
        out["alignment_source"] = "none"
        conf["alignment"] = "未解"
    # Enabled/Visible：第十五輪 C 依 runtime 屬性表指派；
    # 第十九輪 A VBX 依 MODEL pprops 指派（同分級）。
    # stored 值證實（循序解析走完）/推定（未走完）；缺存且
    # 解析走完判預設 True 推定（描述子 default=-1、串流僅存
    # 非預設值）；無此屬性或解析未走完且缺存回 None 未解。
    # 無 MODEL 對映的 VBX 維持未解（MhInvisible MODEL 無
    # Visible 屬性，設計時不可見推定 False）。
    out["enabled"] = None
    out["visible"] = None
    conf["enabled"] = "未解"
    conf["visible"] = "未解"
    out["enabled_source"] = None
    out["visible_source"] = None
    _ev = _FP_EV_MAP.get(cls)
    if _ev:
        for _field, _pid in (("enabled", _ev[0]),
                             ("visible", _ev[1])):
            _label = "Enabled" if _field == "enabled" else "Visible"
            if _pid is None:
                conf[_field] = "不適用"
                out[_field + "_source"] = (
                    f"此類別無 {_label} 屬性"
                    + ("（VBX MODEL pprops 盤點）"
                       if cls.startswith("VBX:")
                       else "（runtime 屬性表）"))
            elif _pid in props:
                out[_field] = bool(props[_pid])
                conf[_field] = base
                out[_field + "_source"] = (
                    f"prop{_pid}={props[_pid]}"
                    + ("（VBX MODEL pprops 定案）"
                       if cls.startswith("VBX:")
                       else "（runtime 屬性表定案）"))
            elif ok:
                # 第二十五輪 C：描述子 default=-1 證實（同邊框/
                # 顏色預設分級，probe_defaults_v25），預設證實
                out[_field] = True
                conf[_field] = "預設證實"
                out[_field + "_source"] = (
                    "未存（預設 True，runtime 描述子 default=-1）")
            else:
                out[_field + "_source"] = (
                    "屬性串流未走完且未存，預設值不可判")
    if cls == "VBX:MhInvisible":
        out["visible"] = False
        conf["visible"] = "推定"
        out["visible_source"] = (
            "MODEL 無 Visible 屬性（設計時不可見，推定）")
    # 第二十二輪 B：runtime 不可見類別（MODEL 無 Visible 屬性
    # + 類別語意為工具/對話/提示/表單增強，設計時圖示；
    # PictureClip 另有 picture_mode runtime_visible=False
    # 證據、ctTIPS 幾何 30x30 twips 圖示形）。乾淨模式隱藏、
    # 除錯模式照繪；分級推定不灌證實。vsPrinter 有 Visible
    # 槽且可作預覽面，不列入。
    if cls in _FP_RUNTIME_INVISIBLE:
        out["visible"] = False
        conf["visible"] = "推定"
        out["visible_source"] = (
            "MODEL 無此屬性（VBX MODEL pprops 盤點）；"
            "runtime 不可見推定（第二十二輪 B）")
    if cls in _FP_EV_NO_PROP:
        for _field in ("enabled", "visible"):
            if _field == "visible" and cls in _FP_RUNTIME_INVISIBLE:
                continue  # 上方 runtime 不可見推定優先（值 False）
            conf[_field] = "不適用"
            out[_field + "_source"] = (
                "MODEL 無此屬性（VBX MODEL pprops 盤點）")
    # 候選已全數定案（第十四輪 141 實例候選 id 皆為上表
    # Enabled/Visible 槽），保留空 dict 相容舊欄位。
    out["enabled_visible_candidates"] = {}
    # Label BackStyle=prop31（第十五輪 C 更正，prop10=Visible）；
    # Shape BackStyle=prop16（runtime 表吻合，維持）。
    # 第二十五輪 C：BackStyle 描述子預設 Label=1（不透明）/
    # Shape=0（透明），probe_defaults_v25；stored 全為非預設
    # （Label 只存 0、Shape 只存 1，稀疏序列化吻合）
    _bspid = 31 if cls == "Label" else (16 if cls == "Shape" else None)
    out["back_style"] = props.get(_bspid) if _bspid else None
    if _bspid is None:
        out["back_style_default"] = None
        out["back_style_source"] = "none"
        conf["back_style"] = "未解"
    elif _bspid in props:
        out["back_style_default"] = None
        out["back_style_source"] = "stored"
        conf["back_style"] = base
    elif ok:
        out["back_style_default"] = 1 if cls == "Label" else 0
        out["back_style_source"] = "default"
        conf["back_style"] = "預設證實"
    else:
        out["back_style_default"] = None
        out["back_style_source"] = "none"
        conf["back_style"] = "未解"
    out["default"] = bool(props[19]) if cls == "CommandButton" \
        and 19 in props else None
    out["cancel"] = bool(props[20]) if cls == "CommandButton" \
        and 20 in props else None
    conf["default"] = "證實" if out["default"] is not None else "未解"
    conf["cancel"] = "證實" if out["cancel"] is not None else "未解"
    if cls in ("CheckBox", "OptionButton") and 19 in props:
        out["value"] = props[19]
        conf["value"] = "推定"
    elif cls == "Menu" and 4 in props:
        out["value"] = props[4]
        conf["value"] = "推定"
    else:
        out["value"] = None
        conf["value"] = "未解"
    tab_pid = {"CommandButton": 17, "ListBox": 17, "DriveListBox": 11,
               "DirListBox": 11, "FileListBox": 11, "HScrollBar": 9,
               "VScrollBar": 9, "VBX:SSFrame": 20, "VBX:SSCheck": 20,
               "VBX:SSOption": 20, "VBX:SSPanel": 13,
               "VBX:SSCommand": 20, "VBX:MhInvisible": 12,
               # 第十九輪 A MODEL TabIndex 槽
               "VBX:MhCardDeck": 9, "VBX:Grid": 16,
               "VBX:MhThreed": 39, "VBX:VideoSoftElastic": 13,
               "VBX:VideoSoftIndexTab": 20, "VBX:MMControl": 10,
               "VBX:Label3D": 20, "VBX:Mh3dButn": 20}.get(cls, 18)
    out["tab_index"] = props.get(tab_pid)
    conf["tab_index"] = base if tab_pid in props else "未解"
    # 第三十四輪 E：Form MaxButton38/MinButton39/ControlBox40
    # （runtime propmap 序號，u8 型別既有）。stored 值全語料
    # 僅 0（稀疏序列化）；stored 0 且文法走完計證實。
    # ControlBox=False 時標題列無系統選單圖示，GUI 不繪
    # Icon（picture 證據子帶）。
    # 第三十五輪 D：三者描述子 default=-1（VBRUN100/200/300
    # 靜態探針一致，Form 陣列鄰居 Icon/LinkTopic/LinkMode
    # 指紋，probe5），缺存且文法走完判 True 預設證實
    # （同 Visible/Enabled v25 標準）；Icon 繪製 fit 縮放
    # 仍推定，不因 ControlBox 證實晉級 picture。
    for _fld, _pid in (("max_button", 38), ("min_button", 39),
                       ("control_box", 40)):
        if cls == "Form" and _pid in props:
            out[_fld] = bool(props[_pid])
            conf[_fld] = base
        elif cls == "Form" and ok:
            out[_fld] = True
            conf[_fld] = "預設證實"
        elif cls == "Form":
            out[_fld] = None
            conf[_fld] = "未解"
        else:
            out[_fld] = None
            conf[_fld] = "不適用"
    _sm = props.get(25) if cls == "Form" else None
    out["scale_mode"] = (_sm[0] if isinstance(_sm, list)
                         else _sm) if cls == "Form" else \
        (props.get(26) if cls == "PictureBox" else None)
    conf["scale_mode"] = "推定" if out["scale_mode"] is not None \
        else "未解"
    # 第十五輪 A：SSPanel prop15 定案為 Caption 槽（見
    # _fp_parse_control_stream），不再列 Tag 候選
    out["tag"] = props.get(46) if cls == "PictureBox" else \
        (props.get(25) if cls == "CommandButton" else
         (props.get(17) if cls == "VBX:MhCardDeck" else None))
    conf["tag"] = "推定" if out["tag"] is not None else "未解"
    # v15：Shape 形狀槽 11、BorderWidth Shape14/Line12（runtime
    # 序號）、FillStyle Shape17/Form29/PictureBox29
    out["shape"] = props.get(11) if cls == "Shape" else None
    if cls == "Shape":
        out["border_width"] = props.get(14)
    elif cls == "Line":
        out["border_width"] = props.get(12)
    # 其餘類別保留 bevel 段已指派值 (IndexTab BorderWidth47)
    out["fill_style"] = props.get(17) if cls == "Shape" else \
        (props.get(29) if cls in ("Form", "PictureBox") else None)
    # MhThreed 顏色候選槽（角色未證，不指派欄位）
    out["color_candidates"] = {
        str(pid): _fp_color_hex(props[pid])
        for pid in (18, 19, 21, 22, 23, 24, 35)
        if cls == "VBX:MhThreed" and pid in props}
    # v40E: Mh3dCalendar 顏色槽（MHGCAL.VBX MODEL 名表證實：
    # BorderColor27/FillColor29/LightColor31/ShadowColor32/
    # TextColor33/HighColor43/HighBackColor67，type Color）。
    # ForeColor13 缺存時文字色=TextColor33 已存值證實；
    # BackColor2 缺存時底色以 FillColor29 近似（語意推定）。
    if cls == "VBX:Mh3dCalendar":
        if out.get("fore_color") is None and 33 in props:
            out["fore_color"] = _fp_color_hex(props[33])
            out["fore_color_raw"] = props[33]
            out["fore_color_default"] = None
            out["fore_color_source"] = "stored-textcolor33"
            conf["fore_color"] = base
        if out.get("back_color") is None and 29 in props:
            out["back_color"] = _fp_color_hex(props[29])
            out["back_color_raw"] = props[29]
            out["back_color_default"] = None
            out["back_color_source"] = "stored-fillcolor29"
            conf["back_color"] = "推定"
        for _fld, _pid in (("border_color", 27),
                           ("light_color", 31),
                           ("shadow_color", 32),
                           ("high_color", 43),
                           ("high_back_color", 67)):
            if _pid in props:
                out[_fld] = _fp_color_hex(props[_pid])
                out[_fld + "_raw"] = props[_pid]
                conf[_fld] = base
    # v40E: GRAPH Background35/Foreground51 palette enum
    # （GRAPH.VBX MODEL 名表＋enum 字串靜態提取：0 Black/
    # 1 Blue/2 Green/3 Cyan/4 Red/5 Magenta/6 Brown/
    # 7 Light Gray/8 Dark Gray/9 Light Blue/10 Light Green/
    # 11 Light Cyan/12 Light Red/13 Light Magenta/14 Yellow/
    # 15 White，Foreground 16=Undefined；MODEL 預設
    # Background15/Foreground16）。名稱證實、實際 RGB 色階
    # 為 VGA palette 近似，分級推定不計證實。
    if cls == "VBX:GRAPH":
        _pal = [(0, "Black", "#000000"), (1, "Blue", "#0000aa"),
                (2, "Green", "#00aa00"), (3, "Cyan", "#00aaaa"),
                (4, "Red", "#aa0000"), (5, "Magenta", "#aa00aa"),
                (6, "Brown", "#aa5500"),
                (7, "Light Gray", "#aaaaaa"),
                (8, "Dark Gray", "#555555"),
                (9, "Light Blue", "#5555ff"),
                (10, "Light Green", "#55ff55"),
                (11, "Light Cyan", "#55ffff"),
                (12, "Light Red", "#ff5555"),
                (13, "Light Magenta", "#ff55ff"),
                (14, "Yellow", "#ffff55"),
                (15, "White", "#ffffff")]
        _palmap = {i: (n, h) for i, n, h in _pal}
        _bg = props.get(35, 15 if ok else None)
        _fg = props.get(51, 16 if ok else None)
        out["graph_background"] = _bg
        out["graph_foreground"] = _fg
        out["graph_background_name"] = (
            _palmap.get(_bg, (None, None))[0])
        out["graph_foreground_name"] = (
            _palmap.get(_fg, ("Undefined", None))[0]
            if _fg == 16 else _palmap.get(_fg, (None, None))[0])
        if _bg in _palmap:
            out["back_color"] = _palmap[_bg][1]
            out["back_color_raw"] = _bg
            out["back_color_default"] = None
            out["back_color_source"] = (
                "stored-palette-enum35" if 35 in props
                else "default-palette-enum35")
            conf["back_color"] = "推定"
        if _fg in _palmap:
            out["fore_color"] = _palmap[_fg][1]
            out["fore_color_raw"] = _fg
            out["fore_color_default"] = None
            out["fore_color_source"] = "stored-palette-enum51"
            conf["fore_color"] = "推定"
    # v40E: CSPict BorderEffect29 enum（CSPICT.VBX MODEL
    # 名表＋enum 字串：0 None/1 Pop/2 Drop，預設 0）
    if cls == "VBX:CSPict":
        _be = props.get(29, 0 if ok else None)
        out["border_effect"] = _be
        out["border_effect_name"] = {0: "None", 1: "Pop",
                                      2: "Drop"}.get(_be)
        out["border_effect_source"] = (
            "stored" if 29 in props
            else "default" if ok else "none")
        conf["border_effect"] = (
            base if 29 in props
            else "預設證實" if ok else "未解")
    # v41E: VB4 Appearance (0 Flat/1 3D, 預設 1 描述子證實;
    # stored 全為 0 稀疏序列化)。VB1-3 無此屬性。
    _apid = _VB4_APPEARANCE_PID.get(cls) if vb4 else None
    if _apid is None:
        out["appearance_style"] = None
        out["appearance_style_default"] = None
        out["appearance_style_source"] = "none"
        conf["appearance_style"] = "不適用" if not vb4 else "未解"
    elif _apid in props:
        out["appearance_style"] = props[_apid]
        out["appearance_style_default"] = None
        out["appearance_style_source"] = "stored"
        conf["appearance_style"] = base
    elif ok:
        out["appearance_style"] = None
        out["appearance_style_default"] = 1
        out["appearance_style_source"] = "default"
        conf["appearance_style"] = "預設證實"
    else:
        out["appearance_style"] = None
        out["appearance_style_default"] = None
        out["appearance_style_source"] = "none"
        conf["appearance_style"] = "未解"
    return out


# --- 第十五輪 E：幾何錨定證據 + z-order 證據（decoder/GUI 共用）---
# 證據：work_v15/geom/report.md。幾何 prop id 即舊掃描 marker
# （geom8=4×i16、Form/PictureClip geom16=4×i32、Line 端點
# prop3-6 i32）；循序文法走完（parse_ok）且錨定值=採用幾何、
# 類別幾何 pid 唯一、該 pid 只出現一次時計「證實」（屬性槽
# 錨定，同第十四輪顏色/字型證實標準）；文法未走完但已走到
# 幾何槽、雙 pid 歧義（MhInvisible 4/5）、ff02 文法擴充類別、
# 純掃描（錨定缺席）皆計「推定」；無幾何計「未解」。
# 掃描候選次佳邊距一併保存（scan 欄位），供低分帶稽核。
# 第三十輪 D：Grid/HMeter 移出擴充類別——MODEL pprops 證實
# prop2=BackColor（Grid Left4/HMeter Left3，顏色槽型別 i32 與
# _FP_COLOR_MAP 證實對映一致），非語意未解的 ff02 擴充；
# 循序文法走完+錨定同意者計證實（Grid 8/HMeter 1）。
# ClfFld100/TxtWnd 無 MODEL 名表、prop2 語意未解，維持推定。
# 第三十二輪 D：ClfFld100 移出擴充類別——field100.dll MODEL
# 證實 prop2=BackColor common-4（同 Grid/HMeter v30 定案），
# 文法補齊後整鏈走完+錨定同意計證實；TxtWnd 仍無 MODEL。
_FP_GEOM_EXTENSION_CLASSES = {"VBX:TxtWnd"}


def _fp_geom_pids(class_name):
    """類別的幾何 prop id 清單（型別表 geom8/geom16）。"""
    return sorted(pid for (c, pid), t in _FP_PROP_TYPES.items()
                  if c == class_name and t in ("geom8", "geom16"))


def _fp_anchored_geometry(stream, class_name):
    """循序文法錨定的幾何（無錨定值回 None）。

    回 dict：pid/pids/vals/offset/ff_prefix/end/occurrences/
    parse_ok/parse_error/fail_after_geometry/unique_pid_table/
    extension_class。Line 回端點導出幾何 + endpoint_offsets。"""
    if not stream or not class_name:
        return None
    props, ok, err, positions = _fp_parse_props(
        stream, class_name, want_pos=True)
    fail_pos = None
    if err and "@" in err and err.rsplit("@", 1)[1].isdigit():
        fail_pos = int(err.rsplit("@", 1)[1])
    if class_name == "Line":
        if not all(p in props for p in (3, 4, 5, 6)):
            return None
        x1, y1, x2, y2 = (props[p] for p in (3, 4, 5, 6))
        ends = [positions[p][0][2] for p in (3, 4, 5, 6)]
        return {"pid": None, "pids": [3, 4, 5, 6],
                "vals": [min(x1, x2), min(y1, y2),
                         abs(x2 - x1), abs(y2 - y1)],
                "line_points": [x1, y1, x2, y2],
                "offset": positions[3][0][0],
                "ff_prefix": positions[3][0][1],
                "end": max(ends),
                "endpoint_offsets": {
                    str(p): positions[p][0][0] for p in (3, 4, 5, 6)},
                "occurrences": sum(len(positions[p])
                                    for p in (3, 4, 5, 6)),
                "parse_ok": ok, "parse_error": err,
                "fail_after_geometry": bool(
                    ok or (fail_pos is not None
                           and fail_pos > max(ends))),
                "unique_pid_table": True, "extension_class": False}
    # 第三十輪 D：以實際採用的型別表（主表或整鏈走完的
    # variant）判定幾何 pid。舊版主表+variant 幾何槽並計，
    # MhFileList 主表 27=geom8（已定案誤型、variant 改 u8）
    # 與 variant 2=geom8 形成假歧義，3 例錨定同意+文法走完
    # 仍計推定；改以 props["VARIANT"] 覆寫後型別判定。
    _variant = props.get("VARIANT") or {}
    _cand = {pid for (c, pid) in _FP_PROP_TYPES if c == class_name}
    _cand |= {int(k) for k in _variant}
    pids = sorted(
        p for p in _cand
        if (_variant.get(str(p))
            or _FP_PROP_TYPES.get((class_name, p)))
        in ("geom8", "geom16"))
    present = [(p, props[p]) for p in pids
               if isinstance(props.get(p), (list, tuple))
               and len(props[p]) == 4]
    if not present:
        return None
    # 多 pid 同時有值（現語料無）：取首個並由 unique 旗標降級
    pid, vals = present[0]
    off, ff_prefix, end = positions[pid][0]
    return {"pid": pid, "pids": pids,
            "present_pids": [p for p, _v in present],
            "vals": list(vals), "offset": off,
            "ff_prefix": ff_prefix, "end": end,
            "occurrences": len(positions[pid]),
            "parse_ok": ok, "parse_error": err,
            "fail_after_geometry": bool(
                ok or (fail_pos is not None and fail_pos > end)),
            "unique_pid_table": len(pids) == 1
            and len(present) == 1,
            "prop2_present": 2 in positions,
            "variant_geom": bool(
                (props.get("VARIANT") or {}).get(str(pid))
                in ("geom8", "geom16")),
            "extension_class": class_name
            in _FP_GEOM_EXTENSION_CLASSES and 2 in positions}


def _fp_geometry_evidence(stream, class_name, geometry,
                          geometry_source, scan=None):
    """幾何證據 dict：kind/confidence（證實/推定/未解）/basis/
    anchored/scan。分級規則見本段檔頭註解；不放寬第十四輪門檻。"""
    src = geometry_source or ""
    if src.startswith("marker"):
        kind = "marker-scan"
    elif src.startswith("anchored-prop"):
        kind = "anchored-prop"
    elif src == "line-endpoints":
        kind = "line-endpoints"
    elif "pictureclip" in src:
        kind = "pictureclip-11"
    elif src.startswith("design-icon"):
        kind = "design-icon"
    elif src.startswith("non-visual"):
        kind = "non-visual"
    else:
        kind = "none"
    anchored = _fp_anchored_geometry(stream, class_name) \
        if kind != "non-visual" else None
    if kind == "design-icon" and geometry:
        confidence = "推定"
        basis = ("std-37/-38 Left/Top 已存 + 設計圖示尺寸 "
                 "336x336 組裝（v39E，尺寸推定）")
    elif not geometry:
        confidence, basis = "未解", "無幾何"
        if anchored:
            basis = "錨定值存在但未採用（尺寸零/不合理，明標）"
    elif anchored and list(anchored["vals"]) == list(geometry):
        if anchored["parse_ok"] and anchored["unique_pid_table"] \
                and anchored["occurrences"] == \
                (4 if class_name == "Line" else 1) \
                and not anchored["extension_class"]:
            confidence = "證實"
            basis = ("循序文法走完，幾何屬性槽錨定"
                     "（prop %s @%d）" % (
                         anchored["pid"] if anchored["pid"] is not None
                         else "3-6", anchored["offset"]))
            if (class_name in ("VBX:Grid", "VBX:HMeter")
                    and anchored.get("prop2_present")) or \
                    anchored.get("variant_geom"):
                # 第三十輪 D 新證實（prop2=BackColor MODEL/
                # variant 型別判定），保守口徑鏡像以此標排除
                basis += "（v30D）"
        elif not anchored["unique_pid_table"]:
            confidence = "推定"
            basis = "錨定同意但類別幾何 pid 歧義（%s）" % (
                anchored["pids"],)
        elif anchored["extension_class"]:
            confidence = "推定"
            basis = "ff02 文法擴充錨定同意（prop2 語意未解）"
        elif not anchored["parse_ok"]:
            confidence = "推定"
            basis = ("循序文法走到幾何槽且與掃描同意，"
                     "但文法未走完（%s）" % anchored["parse_error"])
        else:
            confidence = "推定"
            basis = "錨定同意但幾何 pid 重複出現"
    elif anchored:
        confidence = "推定"
        basis = ("錨定值 %s 與採用幾何不一致，保留掃描值"
                 "（歧義明標）" % (anchored["vals"],))
    else:
        confidence = "推定"
        basis = "純掃描還原（錨定缺席：文法未走到幾何槽）"
    return {"kind": kind, "confidence": confidence, "basis": basis,
            "anchored": anchored, "scan": scan}


def _fp_form_geometry_evidence(scan_stream, anchored_stream,
                               geometry):
    """表單幾何證據：head 05+4×i32 掃描候選 + Form prop5
    geom16 循序錨定（分級同控制項幾何）。"""
    head = (scan_stream or b"")[:300]
    cands = []
    for i in range(max(0, len(head) - 16)):
        if head[i] == 5:
            vals = struct.unpack_from("<4i", head, i + 1)
            if 0 < vals[2] <= 60000 and 0 < vals[3] <= 60000 \
                    and -6000 <= vals[0] <= 60000 \
                    and -6000 <= vals[1] <= 60000:
                cands.append([list(vals), i])
    scan = {"n_candidates": len(cands),
            "candidates": cands[:5],
            "chosen_offset": cands[0][1] if cands else None,
            "unique_candidate": len(cands) == 1}
    ev = _fp_geometry_evidence(anchored_stream, "Form", geometry,
                               "marker5 form-head" if geometry
                               else None, scan=scan)
    ev["kind"] = "form-head"
    return ev


def _fp_menu_evidence(controls):
    """第二十六輪 C：選單證據分級（原地寫 menu_evidence）。
    level0 選單列：caption 已存（menu-ff03/menu-array-03，或
    menu-stream 非分隔非缺席）、Visible/Enabled 證實或預設
    證實（v25 描述子）、Visible 非 False 且繪於選單列者計
    證實；下拉階層 pop 演算法與 Win3.1 chrome 近似維持推定。"""
    for _c in controls:
        _m = _c.get("menu") or {}
        if _c.get("class_name") != "Menu" or not _m:
            continue
        _src = _c.get("caption_source") or ""
        _cap_stored = _src in ("menu-ff03", "menu-array-03") or (
            _src.startswith("menu-stream")
            and not _m.get("caption_absent")
            and (_c.get("caption") or "") not in ("", "-"))
        _bar = bool((_c.get("menu_level") or 0) == 0 and _cap_stored
                    and _m.get("visible") is not False
                    and _m.get("visible_confidence") in (
                        "證實", "預設證實")
                    and _m.get("enabled_confidence") in (
                        "證實", "預設證實"))
        _drop = bool((_c.get("menu_level") or 0) >= 1
                     and _cap_stored
                     and all(_m.get(_k) in ("證實", "預設證實")
                             for _k in ("visible_confidence",
                                        "enabled_confidence",
                                        "checked_confidence",
                                        "shortcut_confidence")))
        # 第二十八輪 D：分隔線（separator 旗標/caption '-' 已存，
        # 狀態證實，GUI 下拉繪分隔線）與隱藏選單列項
        # （Visible=False stored 證實，GUI 選單列不繪；下拉隱藏
        # 項 v27 已計證實，選單列原漏計）。
        _sep = bool((_c.get("menu_level") or 0) >= 1
                    and _m.get("separator")
                    and all(_m.get(_k) in ("證實", "預設證實")
                            for _k in ("visible_confidence",
                                       "enabled_confidence",
                                       "checked_confidence",
                                       "shortcut_confidence")))
        # 第三十一輪 D：下拉項 caption 缺存且串流走完
        # （unknown_tail 空）計證實。92 支普查：選單已存
        # caption 空字串 0 例、缺存走完 4 例（SimpleLauncher
        # L1-L4，皆有 Shortcut+事件）、缺存未走完 4 例
        # （bogusmenu 等，維持推定）——同 v26 caption 缺存
        # 定案邏輯，缺存=空 caption 省略序列化。
        _cap_absent = bool(
            (_c.get("menu_level") or 0) >= 1
            and _m.get("caption_absent")
            and not _m.get("unknown_tail")
            and all(_m.get(_k) in ("證實", "預設證實")
                    for _k in ("visible_confidence",
                               "enabled_confidence",
                               "checked_confidence",
                               "shortcut_confidence")))
        _hidden = bool((_c.get("menu_level") or 0) == 0
                       and _cap_stored
                       and _m.get("visible") is False
                       and _m.get("visible_confidence") in (
                           "證實", "預設證實")
                       and _m.get("enabled_confidence") in (
                           "證實", "預設證實"))
        _c["menu_evidence"] = {
            "confidence": "證實" if (_bar or _drop or _sep
                                     or _hidden or _cap_absent)
            else "推定",
            "basis_band": ("menu_bar_level0_state_proven" if _bar
                           else "menu_dropdown_state_proven"
                           if _drop
                           else "menu_separator_state_proven"
                           if _sep
                           else "menu_hidden_bar_state_proven"
                           if _hidden
                           else "menu_dropdown_caption_absent_"
                                "empty_proven"
                           if _cap_absent
                           else "menu_dropdown_hierarchy_inferred"),
            "basis": ("選單列 caption/Visible/Enabled 證實且繪於"
                      "選單列（第二十六輪 C）" if _bar else
                      "下拉項 caption 已存且 Visible/Enabled/"
                      "Checked/Shortcut 證實或預設證實，GUI "
                      "下拉繪製使用（第二十七輪 D；chrome 度量"
                      "仍近似）" if _drop else
                      "分隔線旗標/caption '-' 已存且狀態證實，"
                      "GUI 下拉繪分隔線（第二十八輪 D）" if _sep
                      else "選單列 Visible=False stored 證實，"
                      "GUI 選單列不繪（第二十八輪 D）" if _hidden
                      else "下拉項 caption 缺存且串流走完，空 "
                      "caption 省略序列化（已存空 0 例普查），"
                      "GUI 繪空白+Shortcut（第三十一輪 D）"
                      if _cap_absent
                      else "階層 pop 演算法/chrome 近似推定")}
    return controls


def _fp_zorder_evidence(controls, form_geom=None):
    """逐控制項 z-order 證據（原地寫 ctl["zorder_evidence"]）。

    第十九輪 A 查證：runtime 類別 propmap 與 58 支 VBX MODEL
    pprops 全盤點皆無 ZOrder 屬性（VB1-3 只有 ZOrder 方法，
    無設計時 z 欄位）；記錄串流為容器樹深度優先序列化
    （VB1 ff mark 序列/VB2/VB3 mark，第十七/十九輪證實），
    同層（同父容器）記錄序即設計 z-order、父先於子繪製。
    故記錄序繪製維持推定（無顯式欄不晉級證實），但同層序
    與父子序有樹序列化結構證據。TabIndex 與記錄序不一致
    （Tab 序≠z 序），不作 z 證據。"""
    drawn = [c for c in controls if c.get("geometry")]
    # 第二十六輪 C：clean 繪製集（可見、非表單外停放）重疊計數。
    # 與任一 clean 控制項皆不重疊者，z-order 對繪製結果無效應，
    # 計證實子帶 no_overlap_z_irrelevant（同 picture_mode
    # mode_irrelevant_equal_size 先例）；有重疊者維持記錄序推定
    # （無顯式 z 欄、runtime 建立序未直接證實，不灌分）。
    def _clean(c):
        _a = c.get("appearance") or {}
        return bool(c.get("geometry")
                    and _a.get("visible") is not False
                    and not c.get("outside_form_full")
                    and c.get("class_name") not in (
                        "Menu", "Timer", "VBX:CommonDialog"))
    _clean_drawn = [c for c in controls if _clean(c)]
    # 第二十七輪 D：祖先鏈（parent_pos 上溯）。與 clean 集重疊
    # 對象全為祖先/後代者，疊放由容器樹（子視窗恆在父面
    # 之上）決定，z 序不影響繪製結果，計證實子帶
    # ancestor_descendant_z_proven；含同層/跨樹重疊者維持推定。
    _anc = []
    for _i, _c in enumerate(controls):
        _s = set()
        _p = _c.get("parent_pos")
        _seen = 0
        while _p is not None and 0 <= _p < len(controls) \
                and _seen < 64:
            _s.add(_p)
            _p = controls[_p].get("parent_pos")
            _seen += 1
        _anc.append(_s)
    _pos_of = {id(_c): _i for _i, _c in enumerate(controls)}
    sibling_counter = {}
    for pos, ctl in enumerate(controls):
        geom = ctl.get("geometry_abs") or ctl.get("geometry")
        parent_name = ctl.get("parent_name")
        if parent_name is None and ctl.get("parent_pos") is not None \
                and 0 <= ctl["parent_pos"] < len(controls):
            parent_name = controls[ctl["parent_pos"]].get("name")
        sib_key = ctl.get("parent_pos")
        sibling_index = sibling_counter.get(sib_key, 0)
        sibling_counter[sib_key] = sibling_index + 1
        overlap = 0
        if geom:
            for other in drawn:
                if other is ctl:
                    continue
                og = other.get("geometry_abs") or other["geometry"]
                if min(geom[0] + geom[2], og[0] + og[2]) > \
                        max(geom[0], og[0]) and \
                        min(geom[1] + geom[3], og[1] + og[3]) > \
                        max(geom[1], og[1]):
                    overlap += 1
        app = ctl.get("appearance") or {}
        _overlap_clean = 0
        _ovl_others = []
        _ovl_inters = []
        if geom and _clean(ctl):
            for other in _clean_drawn:
                if other is ctl:
                    continue
                og = other.get("geometry_abs") or other["geometry"]
                _ix0 = max(geom[0], og[0])
                _iy0 = max(geom[1], og[1])
                _ix1 = min(geom[0] + geom[2], og[0] + og[2])
                _iy1 = min(geom[1] + geom[3], og[1] + og[3])
                if _ix1 > _ix0 and _iy1 > _iy0:
                    _overlap_clean += 1
                    _ovl_others.append(other)
                    _ovl_inters.append(
                        (_ix0, _iy0, _ix1 - _ix0, _iy1 - _iy0))
        _z_no_overlap = bool(geom and _clean(ctl)
                             and _overlap_clean == 0)
        _z_ancestor = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    for _o in _ovl_others))
        # 第二十九輪 D：重疊對象全為祖先/後代或證實不繪任何
        # 像素者（見 _fp_draws_nothing_proven），疊放次序對
        # 繪製結果無效應，計證實子帶
        # overlap_nothing_z_irrelevant；含一般重疊者維持推定。
        _z_nothing = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    for _o in _ovl_others))
        # 第二十八輪 D：clean 預覽不繪者（本體/祖先 Visible=False
        # 證實、表單外停放且幾何證實）z 對繪製結果無效應；
        # clean 集原已排除其為重疊對象，本體原漏計推定。
        _own_inv = bool(app.get("visible") is False
                        and (app.get("confidence") or {}).get(
                            "visible") in ("證實", "預設證實"))
        _anc_inv = any(
            (controls[_a].get("appearance") or {}).get(
                "visible") is False
            and ((controls[_a].get("appearance") or {}).get(
                "confidence") or {}).get("visible") in (
                    "證實", "預設證實")
            for _a in _anc[pos])
        _outside = bool(ctl.get("outside_form_full")
                        and (ctl.get("geometry_evidence") or {}
                             ).get("confidence") == "證實")
        _z_notdrawn = bool(geom and (_own_inv or _anc_inv
                                     or _outside))
        # 第三十輪 D：重疊對象全為祖先/後代、證實不繪像素，
        # 或繪製子集與重疊區不交者（Shape 透明填色僅框線、
        # 重疊區嚴格在框內；Line 線段與對方矩形距離大於
        # 線寬，見 _fp_painted_subset_disjoint），z 無效應。
        _z_subset = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or _fp_painted_subset_disjoint(
                        ctl, _o, _inter, form_geom, controls)
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(
                    ctl, _o, _inter, form_geom, controls) == 2
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        _z_subset_v32 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(
                    ctl, _o, _inter, form_geom, controls) == 3
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        # 第三十六輪 D：裁切/對齊/橢圓角子集（回 4）
        _z_subset_v36 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(
                    ctl, _o, _inter, form_geom, controls) == 4
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        # 第三十二輪 D：本體證實不繪任何像素（透明空 Label/
        # 無圖 Image 等，見 _fp_draws_nothing_proven）者，
        # 其 z 位置對繪製結果無效應（同 not_drawn 邏輯；
        # v29 只計重疊對象不繪，漏本體方向，92 支 103 例）。
        _z_self_nothing = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and _fp_draws_nothing_proven(ctl))
        # 第三十四輪 E：本體與全部重疊對象皆證實單色平塗且
        # 同色（空 Label/無圖 PictureBox，見
        # _fp_flat_paint_color），重疊區繪製結果與疊放次序
        # 無關，計證實子帶 overlap_flat_same_color_z_irrelevant。
        _flat_self = _fp_flat_paint_color(ctl)
        # 第三十五輪 D：重疊區逐對象平塗（內部平塗子帶，
        # 見 _fp_flat_paint_color_at）：本體與全部重疊對象
        # 在各自重疊區皆證實單色且同色者 z 無效應。
        _z_flat_at = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or (_fp_flat_paint_color_at(ctl, _inter)
                        and _fp_flat_paint_color_at(ctl, _inter)
                        == _fp_flat_paint_color_at(_o, _inter))
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        # 第三十六輪 D：有字避字形帶/橢圓實心平塗（ext）
        _z_flat_v36 = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and not _z_flat_at
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or (_fp_flat_paint_color_at(ctl, _inter, True)
                        and _fp_flat_paint_color_at(
                            ctl, _inter, True)
                        == _fp_flat_paint_color_at(_o, _inter, True))
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        _z_flat = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and _flat_self
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or _fp_flat_paint_color(_o) == _flat_self
                    for _o in _ovl_others))
        # 第三十七輪 D：逐對象組合（子集 v37/平塗 v37 與
        # 既有子集/不繪混合皆可），全對象皆無效應才計
        _z_v37 = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and not _z_flat and not _z_flat_at and not _z_flat_v36
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or _fp_painted_subset_disjoint(
                        ctl, _o, _inter, form_geom, controls)
                    or _fp_painted_subset_disjoint_v37(
                        ctl, _o, _inter)
                    or (_fp_flat_paint_color_at_v37(ctl, _inter)
                        and _fp_flat_paint_color_at_v37(ctl, _inter)
                        == _fp_flat_paint_color_at_v37(_o, _inter))
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat or _z_flat_at
                     or _z_flat_v36 or _z_v37)
        ctl["zorder_evidence"] = {
            "record_order": ctl.get("z_index", pos),
            "tab_index": app.get("tab_index"),
            "container_frame": parent_name,
            "container_record_before": (
                ctl["parent_pos"] < pos
                if ctl.get("parent_pos") is not None else None),
            "frame_contained": parent_name is not None,
            "parent_name": parent_name,
            "depth": ctl.get("depth") or 0,
            "sibling_index": sibling_index,
            "overlap_count": overlap,
            "overlap_clean_count": _overlap_clean,
            "confidence": "證實" if _z_proven else "推定",
            "basis_band": ("no_overlap_z_irrelevant"
                           if _z_no_overlap
                           else "ancestor_descendant_z_proven"
                           if _z_ancestor
                           else "not_drawn_z_irrelevant"
                           if _z_notdrawn
                           else "overlap_nothing_z_irrelevant"
                           if _z_nothing
                           else "overlap_nothing_self_"
                                "z_irrelevant"
                           if _z_self_nothing
                           else "overlap_flat_same_color_"
                                "z_irrelevant"
                           if _z_flat
                           else "overlap_flat_interior_"
                                "same_color_z_irrelevant"
                           if _z_flat_at
                           else "overlap_flat_interior_v36_"
                                "same_color_z_irrelevant"
                           if _z_flat_v36
                           else "overlap_v37_z_irrelevant"
                           if _z_v37
                           else "overlap_painted_subset_"
                                "disjoint_v36_z_irrelevant"
                           if _z_subset_v36
                           else "overlap_painted_subset_"
                                "disjoint_v32_z_irrelevant"
                           if _z_subset_v32
                           else "overlap_painted_subset_"
                                "disjoint_v31_z_irrelevant"
                           if _z_subset_v31
                           else "overlap_painted_subset_"
                                "disjoint_z_irrelevant"
                           if _z_subset
                           else "record_order_inferred"),
            "basis": ("與 clean 繪製集無重疊，z-order 對繪製"
                      "結果無效應（第二十六輪 C）" if _z_no_overlap
                      else "重疊對象全為祖先/後代，子視窗恆在"
                      "父面之上，疊放由容器樹深度優先序列化"
                      "決定（第二十七輪 D）"
                      if _z_ancestor
                      else "clean 預覽不繪（Visible=False 證實/"
                      "祖先隱藏/表單外停放幾何證實），z 對繪製"
                      "結果無效應（第二十八輪 D）"
                      if _z_notdrawn
                      else "重疊對象全為祖先/後代或證實不繪任何"
                      "像素者，z 對繪製結果無效應"
                      "（第二十九輪 D）"
                      if _z_nothing
                      else "本體證實不繪任何像素，z 對繪製結果"
                      "無效應（第三十二輪 D）"
                      if _z_self_nothing
                      else "本體與重疊對象皆證實單色平塗且同色，"
                      "重疊區繪製結果與疊放次序無關"
                      "（第三十四輪 E）"
                      if _z_flat
                      else "本體與重疊對象在重疊區皆證實單色"
                      "平塗且同色（邊框/字形/斜邊內縮外），"
                      "z 對繪製結果無效應（第三十五輪 D）"
                      if _z_flat_at
                      else "本體與重疊對象在重疊區皆證實單色"
                      "平塗且同色（有字避字形帶/橢圓實心），"
                      "z 對繪製結果無效應（第三十六輪 D）"
                      if _z_flat_v36
                      else "重疊對象逐對象繪製子集不交或"
                      "同色平塗（字形矩形外/圖外/透明底子集），"
                      "z 對繪製結果無效應（第三十七輪 D）"
                      if _z_v37
                      else "重疊對象繪製子集與重疊區不交"
                      "（裁切/透明 Label 對齊界/Shape 橢圓角），"
                      "z 對繪製結果無效應（第三十六輪 D）"
                      if _z_subset_v36
                      else "重疊對象繪製子集與重疊區不交"
                      "（Shape 透明框內/Line 線段不交），"
                      "z 對繪製結果無效應（第三十輪 D）"
                      if _z_subset
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),
        }
    return controls


def _fp_seg_rect_dist(p, q, rect):
    """線段 p-q 到矩形 rect 的距離（twips，交疊回 0）。"""
    def _pt_seg(pt, a, b):
        vx, vy = b[0] - a[0], b[1] - a[1]
        wx, wy = pt[0] - a[0], pt[1] - a[1]
        _den = vx * vx + vy * vy
        t = 0.0 if not _den else max(
            0.0, min(1.0, (wx * vx + wy * vy) / _den))
        dx, dy = wx - t * vx, wy - t * vy
        return (dx * dx + dy * dy) ** 0.5
    def _seg_seg(a, b, c, d):
        def _orient(o, u, v):
            return (u[0] - o[0]) * (v[1] - o[1]) - \
                (u[1] - o[1]) * (v[0] - o[0])
        if (_orient(a, b, c) * _orient(a, b, d) < 0
                and _orient(c, d, a) * _orient(c, d, b) < 0):
            return 0.0
        return min(_pt_seg(a, c, d), _pt_seg(b, c, d),
                   _pt_seg(c, a, b), _pt_seg(d, a, b))
    x0, y0, w, h = rect
    if x0 <= p[0] <= x0 + w and y0 <= p[1] <= y0 + h:
        return 0.0
    if x0 <= q[0] <= x0 + w and y0 <= q[1] <= y0 + h:
        return 0.0
    _corners = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h),
                (x0, y0 + h)]
    return min(_seg_seg(p, q, _corners[k], _corners[(k + 1) % 4])
               for k in range(4))


def _fp_painted_subset_disjoint(ctl, other, inter,
                                form_geom=None, controls=None):
    """第三十輪 D：other 繪製子集與重疊區 inter 不交（證實）。

    Shape：BackStyle 透明證實且 FillStyle 非實心（同
    _fp_draws_nothing_proven 判準）時僅繪框線，重疊區嚴格
    位於框線內側（內縮大於 BorderWidth）者不交。
    Line：線段（line_points 證實端點）與對方矩形距離大於
    BorderWidth 者不交（任一方向：other 為 Line 或 ctl 為
    Line）。任一欄位推定即回 False，不灌分。"""
    # 第三十二輪 D：Shape 透明框內不交對稱化（本體為 Shape
    # 時同理，回 3 標 v32 新子集；v30 只計對象為 Shape）。
    for _shp, _is_other in ((other, True), (ctl, False)):
        if _shp.get("class_name") != "Shape":
            continue
        _sapp = _shp.get("appearance") or {}
        _sconf = _sapp.get("confidence") or {}
        _sg = _shp.get("geometry_abs") or _shp.get("geometry")
        if not _sg:
            continue
        _back = _sapp.get("back_style")
        if _back is None:
            _back = _sapp.get("back_style_default")
        if (_back == 0 and _sconf.get("back_style")
                in ("證實", "預設證實")
                and _sapp.get("fill_style") != 0):
            _bw = max(_sapp.get("border_width") or 1, 1) * 15
            if (inter[0] > _sg[0] + _bw
                    and inter[1] > _sg[1] + _bw
                    and inter[0] + inter[2] < _sg[0] + _sg[2] - _bw
                    and inter[1] + inter[3] < _sg[1] + _sg[3] - _bw):
                return True if _is_other else 3
    # 第三十一輪 D：Image（無 Stretch 證實）繪製子集為
    # 圖片原尺寸左上矩形（crop 證實同 picture_mode），
    # 重疊區與該矩形不交者 z 無效應；無圖且 BorderStyle
    # 0 證實者不繪（同 draws_nothing）。透明 Label
    # （BackStyle=0 stored 證實、BorderStyle 0 證實）僅繪
    # 字形，caption 單行且已存字型大小 <=9.75pt 時字形帶
    # 高 <=255 twips，重疊區全在字形帶下方者不交。
    for _img in (other, ctl):
        if _img.get("class_name") == "Image":
            _pm = _img.get("picture_mode") or {}
            _ig = _img.get("geometry_abs") or _img.get("geometry")
            _iapp = _img.get("appearance") or {}
            _iconf = _iapp.get("confidence") or {}
            if not _ig or _pm.get("stretch"):
                continue
            _pics = [p for p in _img.get("pictures") or []
                     if p.get("payload") and not p.get("sentinel")]
            if not _pics:
                _bs = _iapp.get("border_style")
                if _bs is None:
                    _bs = _iapp.get("border_style_default")
                if _bs == 0 and _iconf.get("border_style") in (
                        "證實", "預設證實"):
                    return 2  # v31D 新子集（保守口徑排除）
                continue
            _p = _pics[0]
            if _p.get("width") and _p.get("height"):
                _pw, _ph = _p["width"] * 15, _p["height"] * 15
                if (inter[0] >= _ig[0] + _pw
                        or inter[1] >= _ig[1] + _ph
                        or inter[0] + inter[2] <= _ig[0]
                        or inter[1] + inter[3] <= _ig[1]):
                    return 2
    for _lab in (other, ctl):
        if _lab.get("class_name") == "Label":
            _lapp = _lab.get("appearance") or {}
            _lconf = _lapp.get("confidence") or {}
            _lg = _lab.get("geometry_abs") or _lab.get("geometry")
            _cap = _lab.get("caption") or ""
            _font = _lapp.get("font") or {}
            _bs = _lapp.get("border_style")
            if _bs is None:
                _bs = _lapp.get("border_style_default")
            if (_lg and _cap and "\n" not in _cap
                    and _lapp.get("back_style") == 0
                    and _lconf.get("back_style") == "證實"
                    and _bs == 0
                    and _lconf.get("border_style") in (
                        "證實", "預設證實")
                    and _font.get("size")
                    and _font["size"] <= 9.75
                    and _lconf.get("font") == "證實"
                    and inter[1] >= _lg[1] + 255):
                return 2
            # 第三十二輪 D：透明 Label 已存字型 >9.75pt，
            # 字形帶高以 1.5em 保守上界（MS Sans Serif/
            # Times New Roman/Arial 語料，行高約 1.3em），
            # WordWrap=False 證實/預設證實才計（回 3）。
            if (_lg and _cap and "\n" not in _cap
                    and _lapp.get("back_style") == 0
                    and _lconf.get("back_style") == "證實"
                    and _bs == 0
                    and _lconf.get("border_style") in (
                        "證實", "預設證實")
                    and _font.get("size")
                    and _font["size"] > 9.75
                    and _lconf.get("font") == "證實"
                    and _lapp.get("word_wrap") is False
                    and _lconf.get("word_wrap") in (
                        "證實", "預設證實")
                    and inter[1] >= _lg[1]
                    + int(_font["size"] * 20 * 1.5 + 0.999)):
                return 3
    for _line, _rect_ctl in ((other, ctl), (ctl, other)):
        if (_line.get("class_name") == "Line"
                and _line.get("line_points")):
            _lg = _line.get("geometry_abs") \
                or _line.get("geometry")
            _rg = _rect_ctl.get("geometry_abs") \
                or _rect_ctl.get("geometry")
            if not _lg or not _rg:
                continue
            _off = (_lg[0] - _line["geometry"][0],
                    _lg[1] - _line["geometry"][1])
            _lp = _line["line_points"]
            _p = (_lp[0] + _off[0], _lp[1] + _off[1])
            _q = (_lp[2] + _off[0], _lp[3] + _off[1])
            _bw = max((_line.get("appearance") or {}).get(
                "border_width") or 1, 1) * 15
            if _fp_seg_rect_dist(_p, _q, _rg) > _bw:
                return True
    # 第三十六輪 D：裁切不交（回 4 標 v36 新子集，保守口徑
    # 排除）。重疊區全在表單 client 外（form_geom 寬高）或
    # 全在任一控制項父容器矩形外者，該區像素被裁切不繪，
    # z 無效應。父矩形以 geometry_abs 為準；任一資料缺席
    # 不入帶。
    if form_geom and len(form_geom) >= 4 and (
            inter[0] >= form_geom[2] or inter[1] >= form_geom[3]
            or inter[0] + inter[2] <= 0
            or inter[1] + inter[3] <= 0):
        return 4
    if controls:
        for _x in (ctl, other):
            _p = _x.get("parent_pos")
            if _p is not None and 0 <= _p < len(controls):
                _pg = controls[_p].get("geometry_abs") or \
                    controls[_p].get("geometry")
                if _pg and (inter[0] >= _pg[0] + _pg[2]
                            or inter[1] >= _pg[1] + _pg[3]
                            or inter[0] + inter[2] <= _pg[0]
                            or inter[1] + inter[3] <= _pg[1]):
                    return 4
    # 第三十六輪 D：透明 Label 對齊水平界（回 4）。已存字型
    # 證實、單行、WordWrap=False 證實/預設證實、Alignment
    # 證實/預設證實時，字形水平範圍以 1.2em/字元保守上界
    # （& 加速鍵不計）；重疊區全在對齊反側界外者不交。
    for _lab in (ctl, other):
        if _lab.get("class_name") != "Label":
            continue
        _lapp = _lab.get("appearance") or {}
        _lconf = _lapp.get("confidence") or {}
        _lg = _lab.get("geometry_abs") or _lab.get("geometry")
        _cap = _lab.get("caption") or ""
        _font = _lapp.get("font") or {}
        _bs = _lapp.get("border_style")
        if _bs is None:
            _bs = _lapp.get("border_style_default")
        _align = _lapp.get("alignment")
        if _align is None:
            _align = _lapp.get("alignment_default")
        if not (_lg and _cap and "\n" not in _cap
                and _lapp.get("back_style") == 0
                and _lconf.get("back_style") == "證實"
                and _bs == 0
                and _lconf.get("border_style") in ("證實", "預設證實")
                and _font.get("size")
                and _lconf.get("font") == "證實"
                and _lapp.get("word_wrap") is False
                and _lconf.get("word_wrap") in ("證實", "預設證實")
                and _lconf.get("alignment") in ("證實", "預設證實")):
            continue
        _tw = int(len(_cap.replace("&", "", 1))
                  * _font["size"] * 20 * 1.2 + 0.999)
        if _align == 0 and inter[0] >= _lg[0] + _tw:
            return 4
        if _align == 1 and inter[0] + inter[2] <= _lg[0] + _lg[2] - _tw:
            return 4
        if _align == 2:
            _cx = _lg[0] + _lg[2] / 2
            if inter[0] + inter[2] <= _cx - _tw / 2 \
                    or inter[0] >= _cx + _tw / 2:
                return 4
    # 第三十六輪 D：Shape 橢圓/圓透明填色角落不交（回 4）。
    # BackStyle 透明證實、FillStyle 非實心時僅繪橢圓框線；
    # 重疊區離中心最近點橢圓方程 >1.05（邊框寬餘裕）者
    # 全在橢圓外，不交。
    for _shp in (ctl, other):
        if _shp.get("class_name") != "Shape":
            continue
        _sapp = _shp.get("appearance") or {}
        _sconf = _sapp.get("confidence") or {}
        _sg = _shp.get("geometry_abs") or _shp.get("geometry")
        _back = _sapp.get("back_style")
        if _back is None:
            _back = _sapp.get("back_style_default")
        if not (_sg and _sapp.get("shape") in (2, 3) and _back == 0
                and _sconf.get("back_style") in ("證實", "預設證實")
                and _sapp.get("fill_style") != 0):
            continue
        _cx, _cy = _sg[0] + _sg[2] / 2, _sg[1] + _sg[3] / 2
        _rx, _ry = _sg[2] / 2, _sg[3] / 2
        if _rx <= 0 or _ry <= 0:
            continue
        _nx = min(max(_cx, inter[0]), inter[0] + inter[2])
        _ny = min(max(_cy, inter[1]), inter[1] + inter[3])
        if ((_nx - _cx) / _rx) ** 2 + ((_ny - _cy) / _ry) ** 2 > 1.05:
            return 4
    return False


def _fp_flat_paint_color(ctl):
    """第三十四輪 E：控制項證實為單色平塗（回顏色 hex 或 None）。
    Label：caption 空證實、BackStyle 不透明（stored 1 或缺存
    預設 1 預設證實）、BorderStyle 0 證實/預設證實、底色
    stored/預設證實。PictureBox：無圖片 payload、BorderStyle
    0 證實/預設證實、底色 stored/預設證實。任一欄推定回 None。
    兩平塗同色者重疊區繪製結果與 z 序無關。"""
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    if not _app.get("parse_ok"):
        return None
    _col = _app.get("back_color") or _app.get("back_color_default")
    if not _col or _conf.get("back_color") not in ("證實", "預設證實"):
        return None
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    if _bs != 0 or _conf.get("border_style") not in ("證實", "預設證實"):
        return None
    if _cls == "Label":
        _cap_proven = bool(
            ctl.get("caption") == ""
            and (ctl.get("caption_confidence") in ("證實", "預設證實")
                 or ctl.get("caption_source") in (
                     "ff00", "ff00-ff-u16", "ff00-seq",
                     "caption-absent-empty-proven")))
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _cap_proven and _back == 1 and _conf.get(
                "back_style") in ("證實", "預設證實"):
            return _col
        return None
    if _cls == "PictureBox":
        _has_pic = any(p.get("payload") and not p.get("sentinel")
                       for p in ctl.get("pictures") or [])
        if not _has_pic:
            return _col
    return None


def _fp_flat_paint_color_at(ctl, inter, ext=False):
    """第三十五輪 D：控制項在重疊區 inter 證實單色平塗回顏色。

    擴充 _fp_flat_paint_color（全矩形平塗）至內部平塗：
    Label 空 caption 不透明 BorderStyle1（內縮 30 twips 避
    邊框）、PictureBox 無圖 BorderStyle1 同理、Shape 矩形
    （shape 缺存預設 0）FillStyle0 實心 FillColor 證實/預設
    （內縮邊框寬+15）、TextBox Text 空證實底色證實/預設
    BorderStyle0/1（bs1 內縮 45）、Frame/SSPanel 空 caption
    底色證實/預設（內縮 120/90 避框線/斜邊/caption 缺口）、
    CheckBox/OptionButton 空 caption（重疊區全在字形盒右側
    270 twips 外）、CommandButton 空 caption 無圖底色已存
    證實（內縮 60 避按鈕斜邊；底色缺存預設繪製推定不入）。
    任一欄推定回 None，不灌分。"""
    _full = _fp_flat_paint_color(ctl)
    if _full:
        return _full
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    if not _app.get("parse_ok"):
        return None
    _g = ctl.get("geometry_abs") or ctl.get("geometry")
    if not _g:
        return None

    def _inset(m):
        return (inter[0] >= _g[0] + m and inter[1] >= _g[1] + m
                and inter[0] + inter[2] <= _g[0] + _g[2] - m
                and inter[1] + inter[3] <= _g[1] + _g[3] - m)

    def _cap_empty():
        return bool(ctl.get("caption") == "" and (
            ctl.get("caption_confidence") in ("證實", "預設證實")
            or ctl.get("caption_source") in (
                "ff00", "ff00-seq", "caption-absent-empty-proven",
                "vbx-prop11-seq", "vbx-prop15-seq")))

    _col = _app.get("back_color") or _app.get("back_color_default")
    _col_ok = bool(_col and _conf.get("back_color")
                   in ("證實", "預設證實"))
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    _bs_ok = _conf.get("border_style") in ("證實", "預設證實")
    if _cls == "Label" and _cap_empty() and _col_ok:
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _back == 1 and _conf.get("back_style") in (
                "證實", "預設證實") and _bs == 1 and _bs_ok \
                and _inset(30):
            return _col
        return None
    if _cls == "PictureBox" and _col_ok and _bs == 1 and _bs_ok \
            and _inset(30) and not any(
                p.get("payload") and not p.get("sentinel")
                for p in ctl.get("pictures") or []):
        return _col
    if _cls == "Shape":
        _fcol = _app.get("fill_color") or _app.get(
            "fill_color_default")
        if (_app.get("shape") in (None, 0)
                and _app.get("fill_style") == 0 and _fcol
                and _conf.get("fill_color") in ("證實", "預設證實")
                and _inset(max(_app.get("border_width") or 1, 1)
                           * 15 + 15)):
            return _fcol
        return None
    if _cls == "TextBox" and _col_ok and ctl.get("text") == "" \
            and ctl.get("text_confidence") in ("證實", "預設證實") \
            and _bs in (0, 1) and _bs_ok \
            and _inset(45 if _bs == 1 else 0):
        return _col
    if _cls == "Frame" and _cap_empty() and _col_ok and _inset(120):
        return _col
    if _cls == "VBX:SSPanel" and _cap_empty() and _col_ok \
            and _inset(90):
        return _col
    if _cls in ("CheckBox", "OptionButton") and _cap_empty() \
            and _col_ok and inter[0] >= _g[0] + 270:
        return _col
    if _cls == "CommandButton" and _cap_empty() \
            and _app.get("back_color") \
            and _conf.get("back_color") == "證實" and _inset(60) \
            and not any(p.get("payload")
                        for p in ctl.get("pictures") or []):
        return _app["back_color"]
    if not ext:
        return None
    # 第三十六輪 D：有字控制項重疊區避開字形帶的平塗
    # （ext=True 才計，z 子帶分開標 v36，保守口徑排除）。
    # 已存字型證實、單行，字形帶高以 1.5em 保守上界
    # （同 v32 透明 Label 判準）；任一欄推定回 None。
    _cap = ctl.get("caption") or ""
    _font = _app.get("font") or {}
    _band = int(_font["size"] * 20 * 1.5 + 0.999) \
        if _font.get("size") and _conf.get("font") == "證實" else None
    if _cls == "Label" and _cap and "\n" not in _cap and _col_ok \
            and _band and _app.get("word_wrap") is False \
            and _conf.get("word_wrap") in ("證實", "預設證實"):
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _back == 1 and _conf.get("back_style") in (
                "證實", "預設證實") and _bs in (0, 1) and _bs_ok \
                and inter[1] >= _g[1] + _band \
                and _inset(30 if _bs == 1 else 0):
            return _col
        return None
    if _cls in ("Frame", "VBX:SSPanel") and _cap and _col_ok \
            and _band and inter[1] >= _g[1] + _band \
            and _inset(120 if _cls == "Frame" else 90):
        return _col
    if _cls in ("CheckBox", "OptionButton") and _cap \
            and "\n" not in _cap and _col_ok and _band \
            and inter[0] >= _g[0] + 270 \
            and inter[1] >= _g[1] + _band:
        return _col
    if _cls == "TextBox" and ctl.get("text") and _col_ok \
            and _band and _app.get("multi_line") is False \
            and _conf.get("multi_line") in ("證實", "預設證實") \
            and _bs in (0, 1) and _bs_ok \
            and inter[1] >= _g[1] + _band \
            and _inset(45 if _bs == 1 else 0):
        return _col
    if _cls == "CommandButton" and _cap and "\n" not in _cap \
            and _band and _app.get("back_color") \
            and _conf.get("back_color") == "證實" and _inset(60) \
            and not any(p.get("payload")
                        for p in ctl.get("pictures") or []):
        _cy = _g[1] + _g[3] / 2
        if inter[1] + inter[3] <= _cy - _band / 2 \
                or inter[1] >= _cy + _band / 2:
            return _app["back_color"]
        return None
    if _cls == "Shape" and _app.get("shape") in (2, 3) \
            and _app.get("fill_style") == 0:
        _fcol = _app.get("fill_color") or _app.get(
            "fill_color_default")
        if _fcol and _conf.get("fill_color") in ("證實", "預設證實"):
            _m = max(_app.get("border_width") or 1, 1) * 15 + 15
            _cx, _cy = _g[0] + _g[2] / 2, _g[1] + _g[3] / 2
            _rx, _ry = _g[2] / 2 - _m, _g[3] / 2 - _m
            if _rx > 0 and _ry > 0 and all(
                    ((x - _cx) / _rx) ** 2
                    + ((y - _cy) / _ry) ** 2 <= 1
                    for x in (inter[0], inter[0] + inter[2])
                    for y in (inter[1], inter[1] + inter[3])):
                return _fcol
        return None
    return None



def _fp_flat_paint_color_at_v37(ctl, inter):
    """第三十七輪 D：重疊區平塗擴充（字形矩形外/圖外/面色）。

    PictureBox 有圖 crop 證實時圖外區為底色平塗；Label 不透明
    有字字形矩形（對齊水平界 1.2em/字元×字形帶 1.5em，已存
    字型證實、WordWrap=False 證實/預設證實）外為底色平塗；
    Frame caption 字形右側、SSPanel 九宮格對齊字形矩形外
    （FloodType=0 證實/預設證實）、CheckBox/OptionButton
    方框+字形外、TextBox 單行文字字形外同理。SSCommand
    MODEL 無 BackColor 槽、parent=Button（THREED.VBX MODEL
    靜態解析），面色為系統 button face #c0c0c0（同 GUI 繪製），
    空 caption 或字形矩形外內縮 60 平塗。任一欄推定回 None。
    """
    _old = _fp_flat_paint_color_at(ctl, inter, True)
    if _old:
        return _old
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    if not _app.get("parse_ok"):
        return None
    _g = ctl.get("geometry_abs") or ctl.get("geometry")
    if not _g:
        return None

    def _inset(m):
        return (inter[0] >= _g[0] + m and inter[1] >= _g[1] + m
                and inter[0] + inter[2] <= _g[0] + _g[2] - m
                and inter[1] + inter[3] <= _g[1] + _g[3] - m)

    _col = _app.get("back_color") or _app.get("back_color_default")
    _col_ok = bool(_col and _conf.get("back_color")
                   in ("證實", "預設證實"))
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    _bs_ok = _conf.get("border_style") in ("證實", "預設證實")
    _cap = ctl.get("caption") or ""
    _font = _app.get("font") or {}
    _band = int(_font["size"] * 20 * 1.5 + 0.999) \
        if _font.get("size") and _conf.get("font") == "證實" else None
    _tw = int(len(_cap.replace("&", "", 1))
              * _font["size"] * 20 * 1.2 + 0.999) \
        if _band and _cap else None
    _align = _app.get("alignment")
    if _align is None:
        _align = _app.get("alignment_default")
    _align_ok = _conf.get("alignment") in ("證實", "預設證實")
    if _cls == "PictureBox" and _col_ok and _bs in (0, 1) and _bs_ok:
        _pics = [p for p in ctl.get("pictures") or []
                 if p.get("payload") and not p.get("sentinel")]
        _pm = ctl.get("picture_mode") or {}
        if _pics and _pics[0].get("width") \
                and _pm.get("mode") == "crop-top-left":
            _pw = _pics[0]["width"] * 15
            _ph = _pics[0]["height"] * 15
            if (inter[0] >= _g[0] + _pw
                    or inter[1] >= _g[1] + _ph) \
                    and _inset(30 if _bs == 1 else 0):
                return _col
        return None
    if _cls == "Label" and _cap and "\n" not in _cap and _col_ok \
            and _band and _app.get("word_wrap") is False \
            and _conf.get("word_wrap") in ("證實", "預設證實") \
            and _align_ok:
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _back == 1 and _conf.get("back_style") in (
                "證實", "預設證實") and _bs in (0, 1) and _bs_ok \
                and _inset(30 if _bs == 1 else 0):
            if inter[1] >= _g[1] + _band:
                return _col
            if _align == 0 and inter[0] >= _g[0] + _tw:
                return _col
            if _align == 1 and inter[0] + inter[2] \
                    <= _g[0] + _g[2] - _tw:
                return _col
            if _align == 2:
                _cx = _g[0] + _g[2] / 2
                if inter[0] + inter[2] <= _cx - _tw / 2 \
                        or inter[0] >= _cx + _tw / 2:
                    return _col
        return None
    if _cls == "Frame" and _cap and _col_ok and _band and _inset(120):
        if inter[0] >= _g[0] + _tw + 240 \
                or inter[1] >= _g[1] + _band:
            return _col
        return None
    if _cls == "VBX:SSPanel" and _cap and "\n" not in _cap \
            and _col_ok and _band and _inset(90) and _align_ok \
            and _align is not None and 0 <= _align <= 8:
        _flood = _app.get("flood_type")
        if _flood is None:
            _flood = _app.get("flood_type_default")
        if _flood == 0:
            _horiz = (0, 0, 0, 2, 2, 2, 1, 1, 1)[_align]
            _vert = (0, 1, 2, 0, 1, 2, 0, 1, 2)[_align]
            _gx0 = (_g[0] if _horiz == 0
                    else _g[0] + _g[2] - _tw if _horiz == 2
                    else _g[0] + _g[2] / 2 - _tw / 2)
            _gy0 = (_g[1] if _vert == 0
                    else _g[1] + _g[3] - _band if _vert == 2
                    else _g[1] + _g[3] / 2 - _band / 2)
            if inter[0] >= _gx0 + _tw \
                    or inter[0] + inter[2] <= _gx0 \
                    or inter[1] >= _gy0 + _band \
                    or inter[1] + inter[3] <= _gy0:
                return _col
        return None
    if _cls == "VBX:SSCommand" and _inset(60) and not any(
            p.get("payload") for p in ctl.get("pictures") or []):
        if not _cap:
            return "#c0c0c0"
        if "\n" not in _cap and _band:
            _cx, _cy = _g[0] + _g[2] / 2, _g[1] + _g[3] / 2
            if inter[0] >= _cx + _tw / 2 \
                    or inter[0] + inter[2] <= _cx - _tw / 2 \
                    or inter[1] >= _cy + _band / 2 \
                    or inter[1] + inter[3] <= _cy - _band / 2:
                return "#c0c0c0"
        return None
    if _cls in ("CheckBox", "OptionButton") and _cap \
            and "\n" not in _cap and _col_ok and _band and _align_ok:
        _cy = _g[1] + _g[3] / 2
        _hh = max(_band, 210) / 2
        if inter[1] >= _cy + _hh \
                or inter[1] + inter[3] <= _cy - _hh:
            return _col
        if _align == 0 and inter[0] >= _g[0] + 270 + _tw:
            return _col
        if _align == 1 and inter[0] + inter[2] \
                <= _g[0] + _g[2] - 270 - _tw:
            return _col
        return None
    _txt = ctl.get("text") or ""
    if _cls == "TextBox" and _txt and _col_ok and _band \
            and _app.get("multi_line") is False \
            and _conf.get("multi_line") in ("證實", "預設證實") \
            and _bs in (0, 1) and _bs_ok \
            and _inset(45 if _bs == 1 else 0):
        _ttw = int(len(_txt) * _font["size"] * 20 * 1.2 + 0.999)
        if inter[1] >= _g[1] + _band:
            return _col
        if _align == 0 and inter[0] >= _g[0] + _ttw + 120:
            return _col
        if _align == 1 and inter[0] + inter[2] \
                <= _g[0] + _g[2] - _ttw - 120:
            return _col
        if _align == 2:
            _cx = _g[0] + _g[2] / 2
            if inter[0] + inter[2] <= _cx - _ttw / 2 \
                    or inter[0] >= _cx + _ttw / 2:
                return _col
        return None
    return None


def _fp_painted_subset_disjoint_v37(ctl, other, inter):
    """第三十七輪 D：透明底 VBX 繪製子集不交（回 True）。

    SSCheck/SSOption MODEL 無 BackColor 槽（THREED.VBX），
    繪製子集=方框+caption 字形矩形（已存字型證實、對齊
    證實/預設證實），重疊區與兩者皆不交者 z 無效應。
    SSFrame 無 BackColor 槽，繪製子集=邊框線+頂部 caption
    帶，重疊區嚴格內縮且在 caption 帶下方者不交。"""
    for _x in (ctl, other):
        _cls = _x.get("class_name")
        _app = _x.get("appearance") or {}
        _conf = _app.get("confidence") or {}
        _g = _x.get("geometry_abs") or _x.get("geometry")
        if not _g or not _app.get("parse_ok"):
            continue
        _cap = _x.get("caption") or ""
        _font = _app.get("font") or {}
        _band = int(_font["size"] * 20 * 1.5 + 0.999) \
            if _font.get("size") and _conf.get("font") == "證實" \
            else None
        if _cls in ("VBX:SSCheck", "VBX:SSOption") and _band \
                and _cap and "\n" not in _cap:
            _tw = int(len(_cap.replace("&", "", 1))
                      * _font["size"] * 20 * 1.2 + 0.999)
            _align = _app.get("alignment")
            if _align is None:
                _align = _app.get("alignment_default")
            _cy = _g[1] + _g[3] / 2
            _hh = max(_band, 210) / 2
            if inter[1] >= _cy + _hh \
                    or inter[1] + inter[3] <= _cy - _hh:
                return True
            if _align == 0 and inter[0] >= _g[0] + 270 + _tw:
                return True
            if _align == 1 and inter[0] + inter[2] \
                    <= _g[0] + _g[2] - 270 - _tw:
                return True
        if _cls == "VBX:SSFrame":
            if inter[0] > _g[0] + 150 and inter[1] > _g[1] + 300 \
                    and inter[0] + inter[2] < _g[0] + _g[2] - 150 \
                    and inter[1] + inter[3] < _g[1] + _g[3] - 150:
                return True
    return False


def _fp_draws_nothing_proven(ctl):
    """第二十九輪 D：控制項證實不繪任何像素（clean 預覽）。
    Line/Shape BorderStyle=0（stored/預設證實）且 Shape
    BackStyle 透明（stored 0/預設 0 證實）、FillStyle 非實心；
    Label BackStyle=0 stored 證實、caption 空證實、BorderStyle
    0/預設證實；Image 無圖片 payload 且 BorderStyle 0/預設
    證實（底透明已證實）。任一欄位推定即回 False，不灌分。"""
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    _bs_proven = _conf.get("border_style") in ("證實", "預設證實")
    if _cls == "Line":
        return bool(_bs == 0 and _bs_proven)
    if _cls == "Shape":
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        return bool(_bs == 0 and _bs_proven and _back == 0
                    and _conf.get("back_style") in ("證實", "預設證實")
                    and _app.get("fill_style") != 0)
    if _cls == "Label":
        _cap_proven = bool(
            ctl.get("caption") == ""
            and (ctl.get("caption_confidence") in ("證實", "預設證實")
                 or ctl.get("caption_source") in (
                     "ff00", "ff00-ff-u16", "ff00-seq")))
        return bool(_app.get("back_style") == 0
                    and _conf.get("back_style") == "證實"
                    and _cap_proven and _bs == 0 and _bs_proven)
    if _cls == "Image":
        _has_pic = any(p.get("payload") and not p.get("sentinel")
                       for p in ctl.get("pictures") or [])
        return bool(not _has_pic and _bs == 0 and _bs_proven
                    and _app.get("transparent_proven"))
    return False


def _fp_not_drawn_kinds(controls):
    """第二十九輪 D：clean 預覽不繪種類（逐控制項，None=繪製）。
    own=本體 Visible=False 證實、anc=祖先 Visible=False 證實、
    outside=表單外停放且幾何證實（同 z not_drawn 判準，
    Visible/幾何推定者不計）。"""
    _anc = []
    for _c in controls:
        _s = set()
        _p = _c.get("parent_pos")
        _seen = 0
        while _p is not None and 0 <= _p < len(controls) \
                and _seen < 64:
            _s.add(_p)
            _p = controls[_p].get("parent_pos")
            _seen += 1
        _anc.append(_s)
    _kinds = []
    for _i, _c in enumerate(controls):
        _app = _c.get("appearance") or {}
        _conf = _app.get("confidence") or {}
        _kind = None
        if _c.get("geometry"):
            if _app.get("visible") is False and _conf.get(
                    "visible") in ("證實", "預設證實"):
                _kind = "own"
            elif any(
                    (controls[_a].get("appearance") or {}).get(
                        "visible") is False
                    and ((controls[_a].get("appearance") or {}).get(
                        "confidence") or {}).get("visible") in (
                            "證實", "預設證實")
                    for _a in _anc[_i]):
                _kind = "anc"
            elif _c.get("outside_form_full") and (
                    _c.get("geometry_evidence") or {}).get(
                        "confidence") == "證實":
                _kind = "outside"
        _kinds.append(_kind)
    return _kinds


def _fp_render_evidence(controls):
    """第二十九輪 D：顏色/邊框證據（原地寫 color_evidence/
    border_evidence）。clean 預覽不繪者（Visible=False 證實/
    祖先隱藏/表單外停放幾何證實）顏色與邊框對繪製結果
    無效應，計證實子帶 color_not_drawn_irrelevant/
    border_not_drawn_irrelevant（同 z not_drawn、font
    no_glyphs 先例；v28 明列待鏡像裁決，本輪一致化）。
    繪製者維持原分級（stored/default 證實、其餘推定），
    本函數不晉級繪製者。"""
    _kinds = _fp_not_drawn_kinds(controls)
    for _c, _kind in zip(controls, _kinds):
        _nd = _kind is not None
        _cls = _c.get("class_name") or ""
        _app0 = _c.get("appearance") or {}
        # 第三十一輪 D：捲軸無顏色屬性（runtime propmap 無
        # Back/ForeColor 槽、視窗類別 Scrollbar 標準類別，
        # VBRUN300 資料段類別名字串證實），顏色為系統固定
        # chrome（同邊框 fixed chrome 邏輯；exact shade 為
        # 系統色近似，同儲存系統色對映口徑）。PictureClip/
        # MhInvisible MODEL 名表無 Back/ForeColor 槽，底色
        # 無設計時可調欄位（同 Image 透明/固定邏輯）。
        _fixed_color = bool(
            not _nd and _c.get("geometry")
            and _app0.get("parse_ok")
            and _cls in ("HScrollBar", "VScrollBar"))
        _no_color = bool(
            not _nd and _c.get("geometry")
            and _app0.get("parse_ok")
            and _cls in ("VBX:PictureClip", "VBX:MhInvisible",
                         # 第三十二輪 D：MODEL 無 Back/ForeColor
                         # 槽（VBASCROL/INICON2/MSLOT1 MODEL
                         # 全表），文法走完才計
                         "VBX:VBAScroll", "VBX:Init",
                         "VBX:VBMailslots",
                         # v39E: MODEL 無 Back/ForeColor 槽
                         "VBX:VBMsg", "VBX:VideoSoftAwk",
                         "VBX:MsgBlaster", "VBX:CSFORM",
                         "VBX:CSPict"))
        _c["color_evidence"] = {
            "confidence": ("證實" if (_nd or _fixed_color
                                      or _no_color) else "推定"),
            "basis_band": ("color_not_drawn_irrelevant" if _nd
                           else "color_fixed_chrome_system_proven"
                           if _fixed_color
                           else "color_no_color_property_fixed_"
                                "proven" if _no_color
                           else "color_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），顏色對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "無顏色屬性、標準 Scrollbar 視窗類別系統"
                      "固定色，文法走完（第三十一輪 D）"
                      if _fixed_color else
                      "MODEL 無 Back/ForeColor 槽，底色為類別"
                      "固定外觀、文法走完（第三十一輪 D）"
                      if _no_color else
                      "繪製者顏色分級見 appearance 欄位")}
        # 第三十輪 D：MODEL 無 BorderStyle 槽類別（固定邊框）
        # 與 CGroupBox Raised/Shadow 已存值（prop17/18，
        # GUI 照值繪凸起/內凹/平框）計邊框證實子帶。
        _app = _c.get("appearance") or {}
        _props = _app.get("props") or {}
        _no_border = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") in _FP_NO_BORDER_MODEL
            and _app.get("parse_ok"))
        _cgbox = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:CGroupBox"
            and _app.get("parse_ok")
            and "17" in _props and "18" in _props)
        # 第三十一輪 D：Mh3dButn LightColor44/ShadowColor46/
        # OuterFillColor45、MhThreed ShadowColor21/LightColor22/
        # OuterFillColor23 已存值證實（MODEL 名表），GUI 照值
        # 繪斜邊（舊版一律白/灰近似、忽略已存色）。
        # 第三十七輪 D：vsInForm 自訂表單框 FrameWidth28/
        # FrameColor29 已存值證實（GSV.VBX MODEL），邊框由
        # 該框決定、文法走完才計證實子帶。
        _vsinform_frame = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:vsInForm"
            and _app.get("parse_ok")
            and "28" in _props and "29" in _props)
        # v40E: CSPict BorderEffect29 enum 已存/預設證實
        # （0 None/1 Pop/2 Drop，CSPICT.VBX enum 字串）
        _cspict_effect = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:CSPict"
            and _app.get("parse_ok")
            and (_app.get("confidence") or {}).get(
                "border_effect") in ("證實", "預設證實"))
        _bevel_col = bool(
            not _nd and _c.get("geometry")
            and _app.get("parse_ok")
            and ((_c.get("class_name") == "VBX:Mh3dButn"
                  and all(_k in _props
                          for _k in ("44", "45", "46")))
                 or (_c.get("class_name") == "VBX:MhThreed"
                     and all(_k in _props
                             for _k in ("21", "22", "23")))))
        _c["border_evidence"] = {
            "confidence": ("證實" if (_nd or _no_border or _cgbox
                                      or _bevel_col
                                      or _vsinform_frame
                                      or _cspict_effect)
                           else "推定"),
            "basis_band": ("border_not_drawn_irrelevant" if _nd
                           else "border_no_border_property_"
                                "fixed_proven" if _no_border
                           else "border_cgroupbox_raised_shadow_"
                                "stored_proven" if _cgbox
                           else "border_vsinform_frame_stored_"
                                "proven" if _vsinform_frame
                           else "border_cspict_effect_stored_"
                                "proven" if _cspict_effect
                           else "border_bevel_colors_stored_"
                                "proven" if _bevel_col
                           else "border_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），邊框對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "MODEL pprops 無 BorderStyle/bevel 槽，"
                      "邊框為類別固定外觀、文法走完"
                      "（第三十輪 D）" if _no_border else
                      "CGroupBox Raised/Shadow 已存值證實，"
                      "GUI 照值繪製（第三十輪 D）" if _cgbox else
                      "vsInForm FrameWidth/FrameColor 已存值"
                      "證實，邊框由自訂表單框決定"
                      "（第三十七輪 D）" if _vsinform_frame else
                      "Light/Shadow/OuterFill 已存色證實，GUI "
                      "照值繪斜邊（第三十一輪 D）"
                      if _bevel_col else
                      "繪製者邊框分級見 appearance 欄位")}
    return controls


def _fp_font_evidence(controls):
    """第二十八輪 D：字型證據（原地寫 ctl["font_evidence"]）。
    caption 類控制項 caption 空且證實（缺存空省略序列化或
    已存空字串）且無解析字型者，設計時預覽無字形，字型對
    繪製結果無效應，計證實子帶
    font_no_glyphs_empty_caption_proven（同 z no_overlap /
    picture mode_irrelevant 先例）；有字 caption 缺存字型
    維持推定（預設名/大小未定案，不灌分）。"""
    _cap_only = {"Label", "CommandButton", "CheckBox",
                 "OptionButton", "Frame", "VBX:SSCommand",
                 "VBX:SSPanel", "VBX:SSFrame", "VBX:SSCheck",
                 "VBX:SSOption", "VBX:MhThreed", "VBX:Label3D",
                 "VBX:Mh3dButn", "VBX:CGroupBox"}
    _stored_src = ("ff00", "ff00-ff-u16", "ff00-seq",
                   "vbx-prop11-seq", "vbx-prop15-seq",
                   "vbx-prop22-seq", "vbx-prop33-seq",
                   "vbx-prop0-seq")
    _nd_kinds = _fp_not_drawn_kinds(controls)
    for _c, _nd_kind in zip(controls, _nd_kinds):
        _app = _c.get("appearance") or {}
        _cap_proven = bool(
            _c.get("caption") == ""
            and (_c.get("caption_confidence") in (
                     "證實", "預設證實")
                 or _c.get("caption_source") in _stored_src))
        _no_glyphs = bool(
            _c.get("class_name") in _cap_only
            and _c.get("geometry") and _cap_proven
            and not _app.get("font"))
        # 第二十九輪 D：clean 預覽不繪者字型無效應（同 z
        # not_drawn；含 TextBox 等執行期輸入類，因整體不繪）
        # 第三十八輪 D：不繪者字型無效應與有無解析字型無關
        # (vsPrinter1 字型新解析後證據欄曾由證實降推定)
        _not_drawn = bool(_nd_kind is not None)
        # 第三十輪 D：TextBox/ComboBox Text 空且證實（已存空
        # 字串，或 TextBox prop11 缺存=空省略序列化，見
        # _fp_parse_control_stream 普查）且無解析字型者，
        # 設計時預覽無字形，字型無效應。ComboBox Text 缺存
        # 語意未定（空字串照存）不入此帶；ListBox/Drive/
        # Dir/FileListBox 執行期/檔案系統字形不入此帶。
        _no_text = bool(
            _c.get("class_name") in ("TextBox", "ComboBox")
            and _c.get("geometry") and _c.get("text") == ""
            and _c.get("text_confidence") in ("證實", "預設證實")
            and not _app.get("font"))
        # 第三十二輪 D：caption/Text 僅空白字元且已存證實
        # （92 支普查 50 例全為單/雙空格、ff00-seq/prop11-seq
        # 儲存證實），無墨跡字形，字型無效應。Frame 排除：
        # 群組框 caption 空格寬度影響邊框缺口。TextBox/
        # ComboBox Text 空格同理（無墨跡）。
        _cap_ws = _c.get("caption")
        _txt_ws = _c.get("text")
        _no_glyphs_ws = bool(
            _c.get("geometry") and not _app.get("font") and (
                (_c.get("class_name") in _cap_only
                 and _c.get("class_name") != "Frame"
                 and _cap_ws and _cap_ws.strip() == ""
                 and (_c.get("caption_confidence") in (
                          "證實", "預設證實")
                      or _c.get("caption_source") in _stored_src))
                or (_c.get("class_name") in ("TextBox", "ComboBox")
                    and _txt_ws and _txt_ws.strip() == ""
                    and _c.get("text_confidence") in (
                        "證實", "預設證實"))))
        # 第三十二輪 D：ClfFld100 MODEL 無 FontName 槽
        # （field100.dll MODEL 14 props 全表），字型為類別
        # 固定外觀、文法走完（同 color 無顏色槽邏輯）。
        # 第三十七輪 D：Label 不透明（BackStyle=1 證實/
        # 預設證實）且 ForeColor 與 BackColor 同色（皆證實/
        # 預設證實）者字形不可見，字型對繪製結果無效應；
        # 透明 Label 白字在彩色底可見不入此帶（v36 否證）。
        _bc = _app.get("back_color") or _app.get(
            "back_color_default")
        _fc = _app.get("fore_color") or _app.get(
            "fore_color_default")
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        _aconf = _app.get("confidence") or {}
        _same_color = bool(
            _c.get("class_name") == "Label" and _c.get("geometry")
            and not _app.get("font")
            and (_c.get("caption") or "").strip()
            and _bc and _fc and _bc == _fc
            and _back == 1
            and _aconf.get("back_style") in ("證實", "預設證實")
            and _aconf.get("back_color") in ("證實", "預設證實")
            and _aconf.get("fore_color") in ("證實", "預設證實"))
        _no_font_prop = bool(
            _c.get("class_name") == "VBX:ClfFld100"
            and _c.get("geometry") and _app.get("parse_ok")
            and not _app.get("font"))
        _c["font_evidence"] = {
            "confidence": "證實" if (_no_glyphs or _no_text
                                     or _not_drawn
                                     or _no_glyphs_ws
                                     or _no_font_prop
                                     or _same_color)
            else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_not_drawn_irrelevant"
                           if _not_drawn
                           else "font_no_glyphs_text_empty_proven"
                           if _no_text
                           else "font_no_glyphs_whitespace_proven"
                           if _no_glyphs_ws
                           else "font_same_color_invisible_proven"
                           if _same_color
                           else "font_no_font_property_fixed_proven"
                           if _no_font_prop
                           else "font_default_or_parsed_inferred"),
            "not_drawn_kind": _nd_kind,
            "basis": ("caption 空且證實、無解析字型，設計時"
                      "預覽無字形，字型無效應（第二十八輪 D）"
                      if _no_glyphs else
                      "clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），字型對繪製"
                      "結果無效應（第二十九輪 D）"
                      if _not_drawn else
                      "Text 空且證實、無解析字型，設計時預覽"
                      "無字形，字型無效應（第三十輪 D）"
                      if _no_text else
                      "caption/Text 僅空白字元且儲存證實，無墨跡"
                      "字形，字型無效應（Frame 排除，第三十二輪 D）"
                      if _no_glyphs_ws else
                      "Label 不透明且前後景同色證實，字形"
                      "不可見，字型無效應（第三十七輪 D）"
                      if _same_color else
                      "MODEL 無 FontName 槽，字型為類別固定外觀、"
                      "文法走完（第三十二輪 D）"
                      if _no_font_prop else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}
    return controls


# --- 第十四輪 D：選單屬性/階層 + VBX 外觀近似資訊（31 支實測）---
# 選單串流文法（VB1/VB2/VB3 同形，work_v14/vbx_menu/report.md）：
#   13 [ff01 <array u16> [02 00]] [ff02 <array u16>(VB1 分隔陣列)]
#      (ff03 <len> <caption> | 03 <len> <caption>(陣列) |
#       ff06(VB1 分隔線，無 caption) | 06 ff)
#      屬性尾段*：04 ff=Checked（12/12 為預設勾選語意）、
#        05 00=Enabled=False（推定，7 例皆 Undo/Open/Save 等
#        初始停用語意；Visible=False 未排除，明標）、
#        06 ff=分隔線（29/29 caption='-'）、07 ff=有子選單
#        （62/62 為父選單）、08 <u16>=Shortcut（Ctrl+字母與
#        caption 首字母吻合、F1=Help Index、Buffer 序號連續）
#      結尾：ff01 <event operand>(VB2/3) | ff00(無事件) |
#        ff03…(VB1 pop 階層標記，不屬串流)
# 第十五輪 C 定案：runtime Menu propmap Visible=2、Caption=3、
# Checked=4、Enabled=5、Separator=6、hidden(has_children)=7、
# Shortcut=8（VB1/VB2/VB3 一致）。prop02=00 為 Visible=False
# stored 值（主 31 支 8 例：3DXWD 隱藏項 3、VB1 陣列選單
# uSize 4、分隔線 zSep2 1），prop05=00 為 Enabled=False
# stored 值（8 例）；兩者缺存判預設 True 推定（描述子
# default=-1）。Shortcut 75-79 無樣本，維持推定明標。
# 階層：level[i]=level[i-1]+(prev 有子選單?1:0)-pops_before[i]；
# VB2/3 pops=記錄前 03 前綴數、VB1 pops=前一串流後 ff03(+03*)。
# 31 支驗證 level 不為負、父選單後必有子項、尾 pop=level+1。
# Visible 無證據欄位（語料無對應屬性尾段），回 None 不假裝。
def _fp_shortcut_name(code):
    """Shortcut code → 名稱。代碼表依公開 MenuAccelConstants
    （vbMenuAccelCtrlA=1..CtrlZ=26、F1=27..F9=35、F11=36、
    F12=37、Ctrl+F1=38..Ctrl+F12=48、Shift+F1=49..59、
    Shift+Ctrl+F1=60..70、Ctrl+Ins=71、Shift+Ins=72、Del=73、
    Shift+Del=74、Alt+Bksp=75；F10 系列不存在）。
    第二十七輪 C 更正：舊表誤含 F10（F12=38、Shift+F1=51、
    最大 79），36 以上標籤全數偏移。串流碼與此表一致為推定
    （27..35 有 rodent F1/F2/F3 等語料子集支持）。"""
    if not code:
        return None
    if 1 <= code <= 26:
        return "Ctrl+" + chr(ord("A") + code - 1)
    fkeys = (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12)
    for base, prefix in ((27, ""), (38, "Ctrl+"), (49, "Shift+"),
                         (60, "Shift+Ctrl+")):
        if base <= code < base + 11:
            return f"{prefix}F{fkeys[code - base]}"
    return {71: "Ctrl+Ins", 72: "Shift+Ins", 73: "Del",
            74: "Shift+Del", 75: "Alt+Bksp"}.get(
                code, f"code{code}（未解）")


def _fp_parse_menu_stream(stream):
    """Menu 控制項串流 → menu dict（非 Menu/解析失敗回 None）。

    欄位：caption/checked/enabled/prop05_raw/visible/prop02_raw/
    separator/has_children/shortcut_code/shortcut/array_index/
    event/end/unknown_tail。enabled/visible stored 值證實
    （prop05/prop02，runtime Menu 屬性表定案），缺存判預設
    True 推定。"""
    s = stream or b""
    if len(s) < 2 or s[0] != 0x13:
        return None
    i = 1
    arr = None
    prop02 = None
    if s[i:i + 2] == b"\xff\x02" and i + 3 < len(s):
        prop02 = s[i + 2]       # ff02 <u8>：Visible stored 值
        i += 3
    elif s[i:i + 2] == b"\xff\x01" and i + 4 <= len(s):
        arr = struct.unpack_from("<H", s, i + 2)[0]
        i += 4
        if s[i:i + 2] == b"\x02\x00" and s[i + 2:i + 3] in (b"\x03", b"\xff"):
            prop02 = 0          # VB1 陣列選單 Visible=False stored
            i += 2
    caption = None
    separator = False
    if s[i:i + 2] == b"\xff\x03" and i + 3 <= len(s):
        ln = s[i + 2]
        txt = s[i + 3:i + 3 + ln]
        if len(txt) != ln:
            return None
        caption = txt.decode("latin1")
        i += 3 + ln
    elif i < len(s) and s[i] == 3 and i + 2 <= len(s):
        ln = s[i + 1]
        txt = s[i + 2:i + 2 + ln]
        if len(txt) != ln:
            return None
        caption = txt.decode("latin1")
        i += 2 + ln
    elif s[i:i + 2] == b"\xff\x06":
        separator = True        # VB1 分隔線：無 caption 屬性
        caption = "-"
        i += 2
        if s[i:i + 1] == b"\xff":
            i += 1              # 06 的值 ff（VB2 形 06 ff 同）
    checked = False
    window_list = None
    help_context_id = None
    has_children = False
    prop05 = None
    shortcut = None
    event = False
    unknown = b""
    while i < len(s):
        b = s[i]
        if b == 0xFF and i + 2 < len(s) and s[i + 1] in (4, 5, 6, 7, 8):
            # 第十五輪 A：ff 前綴屬性（SL L1-L4 ff08 <Shortcut u16>；
            # 其餘 ff04/05/06/07 同形推定，語料僅 ff08 實測）
            pid = s[i + 1]
            if pid == 4 and s[i + 2] in (0, 0xFF):
                checked = s[i + 2] == 0xFF
                i += 3
            elif pid == 5:
                prop05 = s[i + 2]
                i += 3
            elif pid == 6 and s[i + 2] == 0xFF:
                separator = True
                i += 3
            elif pid == 7 and s[i + 2] == 0xFF:
                has_children = True
                i += 3
            elif pid == 8 and i + 4 <= len(s):
                shortcut = struct.unpack_from("<H", s, i + 2)[0]
                i += 4
            else:
                unknown = s[i:i + 8]
                break
        elif b == 4 and i + 1 < len(s) and s[i + 1] in (0, 0xFF):
            checked = s[i + 1] == 0xFF
            i += 2
        elif b == 2 and i + 1 < len(s) and s[i + 1] in (0, 0xFF):
            prop02 = s[i + 1]   # Visible stored 值（尾段形）
            i += 2
        elif b == 5 and i + 1 < len(s):
            prop05 = s[i + 1]
            i += 2
        elif b == 6 and i + 1 < len(s) and s[i + 1] == 0xFF:
            separator = True
            i += 2
        elif b == 7 and i + 1 < len(s) and s[i + 1] == 0xFF:
            has_children = True
            i += 2
        elif b == 8 and i + 3 <= len(s):
            shortcut = struct.unpack_from("<H", s, i + 1)[0]
            i += 3
        elif b == 11 and i + 1 < len(s) and s[i + 1] in (0, 0xFF):
            # v39E: Menu prop11=WindowList (runtime 屬性表;
            # QDialer mnu0 2 例 0b ff 後接 ff00 整鏈走完)
            window_list = s[i + 1] == 0xFF
            i += 2
        elif b == 12 and i + 5 <= len(s):
            # v39E: Menu prop12=HelpContextID i32 (runtime 屬性表;
            # 92 支 247 例 0c <i32> 後接 ff01/ff00 整鏈走完)
            help_context_id = struct.unpack_from("<i", s, i + 1)[0]
            i += 5
        elif s[i:i + 2] == b"\xff\x01" and i + 4 <= len(s):
            event = True
            i += 4
            break
        elif s[i:i + 2] == b"\xff\x00":
            i += 2
            break
        elif s[i:i + 2] in (b"\xff\x03", b"\xff\x02"):
            break               # VB1 pop/下一記錄標記，不屬本串流
        else:
            unknown = s[i:i + 8]
            break
    if caption == "-":
        separator = True
    caption_absent = caption is None and not separator
    if separator and caption is None:
        caption = "-"           # 分隔線 caption 推定（06 旗標證據）
    elif caption_absent and not unknown:
        # 第十五輪 A：串流走完但無 caption 槽 = 設計 caption 已清除
        # （推定；caption=名稱者仍儲存，SL ETest/DTest 實測）
        caption = ""
    return {"caption": caption, "checked": checked,
            "enabled": (True if prop05 is None else bool(prop05)),
            "enabled_source": ("無 prop05（預設 True，描述子 "
                               "default=-1 預設證實）"
                               if prop05 is None else
                               f"prop05={prop05}"
                               "（Enabled stored 值，證實）"),
            "enabled_confidence": ("預設證實" if prop05 is None
                                   else "證實"),
            "visible_confidence": ("預設證實" if prop02 is None
                                   else "證實"),
            "checked_confidence": "證實" if checked else "預設證實",
            "shortcut_confidence": ("證實" if shortcut is not None
                                    else "預設證實"),
            "prop05_raw": prop05,
            "visible": (True if prop02 is None else bool(prop02)),
            "visible_source": ("無 prop02（預設 True，描述子 "
                               "default=-1 預設證實）"
                               if prop02 is None else
                               f"prop02={prop02}"
                               "（Visible stored 值，證實）"),
            "separator": separator, "has_children": has_children,
            "shortcut_code": shortcut,
            "shortcut": _fp_shortcut_name(shortcut),
            "array_index": arr, "prop02_raw": prop02,
            "caption_absent": caption_absent,
            "window_list": window_list,
            "help_context_id": help_context_id,
            "event": event, "end": i,
            "unknown_tail": unknown.hex() or None}


def _fp_menu_levels(menus):
    """選單序列 → level 清單。menus 每項需 has_children 與
    pops_before（VB2/3）或 pops_after_prev 已換算的 pops_before。
    回 (levels, parents)：parents 為父選單在序列中的位置或 None。
    level 異常（負值）夾回 0 並由呼叫端以原值檢查（此處回 raw）。"""
    levels, parents, stack = [], [], []
    level = 0
    for k, m in enumerate(menus):
        if k:
            prev = menus[k - 1]
            level = level + (1 if prev.get("has_children") else 0) \
                - int(m.get("pops_before") or 0)
        levels.append(level)
        while stack and stack[-1][0] >= level:
            stack.pop()
        parents.append(stack[-1][1] if stack else None)
        stack.append((level, k))
    return levels, parents


# VBX 外觀近似：類別 → 繪製 kind（近似非證實，屬性欄明標）。
# 顏色 03 <BGR i32> 為串流實測（SSPanel 灰/紅/綠/海軍藍、SSRibbon
# 白、SSCommand 黑）；面板類推定 BackColor、按鈕/勾選類推定
# ForeColor。Grid 17/18 <u16> 推定 Rows/Cols（AMAZONS 11x11）。
# SSOption 18 ff 為勾選候選（OpTrStk 1 例，推定）；其餘無值屬性
# 以未勾選近似明標。MhCardDeck 牌面不在串流（runtime/VBX 內部）。
_FP_VBX_KIND = {
    "VBX:SSPanel": "panel", "VBX:SSFrame": "frame",
    "VBX:MhThreed": "panel", "VBX:SSCommand": "command",
    "VBX:SSCheck": "check", "VBX:SSOption": "option",
    "VBX:MhCardDeck": "carddeck", "VBX:MMControl": "mmcontrol",
    "VBX:Grid": "grid", "VBX:GRAPH": "graph",
    "VBX:SSRibbon": "ribbon", "VBX:PictureClip": "pictureclip",
    "VBX:CommonDialog": "commondialog",
    "VBX:MhInvisible": "invisible", "VBX:ClfFld100": "field",
    "VBX:TxtWnd": "termwindow",
}


def _fp_vbx_info(class_name, stream):
    """VBX 控制項 → 外觀近似資訊 dict（非 VBX 回 None）。"""
    if not class_name or not class_name.startswith("VBX:"):
        return None
    s = stream or b""
    kind = _FP_VBX_KIND.get(class_name, "generic")
    info = {"kind": kind, "approx": True,
            "approx_note": "VBX 外觀近似（依類別名/屬性推定，非證實）",
            "color03": None, "color03_role": None,
            "checked_candidate": None, "grid_rows": None,
            "grid_cols": None}
    # 串流頭：ff<len><類別名> [ff01 arr] [03 <BGR i32>]
    i = 0
    if s[:1] == b"\xff" and len(s) > 2:
        i = 2 + s[1]
        if s[i:i + 2] == b"\xff\x01":
            i += 4
        if s[i:i + 2] == b"\x1d\x00":
            i += 2              # SSCommand 變體前綴（BCRYP 實測）
        if s[i:i + 2] == b"\xff\x03":
            i += 1              # ff03 <BGR>（SSPanel/SSCommand 實測）
        if s[i:i + 1] == b"\x03" and i + 5 <= len(s):
            bgr = s[i + 1:i + 5]
            if bgr[3] in (0, 0xFF):
                # v15：串流為 i32 0x00BBGGRR 小端，hex 序 R=bgr[0]
                # （舊版紅藍互換，SSPanel 海軍藍誤作暗紅 4 例）
                info["color03"] = "#%02x%02x%02x" % (
                    bgr[0], bgr[1], bgr[2])
                info["color03_role"] = (
                    "BackColor（推定）" if kind in (
                        "panel", "frame", "ribbon", "grid", "graph")
                    else "ForeColor（推定）")
    if kind == "grid":
        for j in range(len(s) - 5):
            if s[j] == 0x17 and s[j + 3] == 0x18:
                rows = struct.unpack_from("<H", s, j + 1)[0]
                cols = struct.unpack_from("<H", s, j + 4)[0]
                if 0 < rows <= 200 and 0 < cols <= 200:
                    info["grid_rows"], info["grid_cols"] = rows, cols
                break
    if kind == "option" and b"\x18\xff" in s:
        info["checked_candidate"] = True
    return info



def _fp_menu_tree_lines(controls):
    """選單樹文字行（階層縮排/勾選/快捷鍵/分隔線/停用，推定明標）。"""
    lines = []
    for ctl in controls or []:
        m = ctl.get("menu")
        if not m:
            continue
        level = ctl.get("menu_level") or 0
        indent = "  " * (level + 1)
        if m.get("separator"):
            lines.append(f"{indent}────────（分隔線 {ctl.get('name')}）")
            continue
        cap = (m.get("caption") or ctl.get("caption") or "").replace(
            "&", "")
        mark = "✓ " if m.get("checked") else ""
        arrow = " ▶" if m.get("has_children") else ""
        sc = f"　{m['shortcut']}" if m.get("shortcut") else ""
        dis = "（Enabled=False）" if m.get("enabled") is False \
            else ""
        if m.get("visible") is False:
            dis += "（Visible=False）"
        lines.append(f"{indent}{mark}{cap}{arrow}{sc}{dis}"
                     f"　[{ctl.get('name')}]")
    return lines
def _fp_parse_control_stream(stream, form_geom=None):
    out = dict(caption=None, caption_source=None,
               caption_confidence=None,
               text_source=None, text_confidence=None,
               class_code=None,
               class_name=None, geometry=None, geometry_source=None,
               geometry_evidence=None,
               font=None, font_detail=None, appearance=None,
               outside_form=False, line_points=None, text=None,
               pictures=[], picture_mode=None, menu=None, vbx=None)
    if not stream:
        return out
    pos = 0
    if stream[:2] in (b"\xff\x09", b"\xff\x04") and len(stream) > 2:
        # VB1 VBX：ff09/ff04 <類別名以 ff 結束>（與 ff<len> 形相容時同結果）
        end = stream.find(b"\xff", 2)
        if end > 2 and _fp_printable(stream[2:end]):
            out["class_name"] = "VBX:" + stream[2:end].decode("latin1")
            pos = end
    if out["class_name"] is None and stream[0] == 0xFF and len(stream) > 2:
        ln = stream[1]
        name = stream[2:2 + ln]
        if 2 <= ln <= 32 and len(name) == ln and _fp_printable(name):
            out["class_name"] = "VBX:" + name.decode("latin1")
            pos = 2 + ln
    if out["class_name"] is None and stream[0] <= 0x25:
        out["class_code"] = stream[0]
        out["class_name"] = _FP_CLASS_NAMES.get(stream[0],
                                            f"未知類別 0x{stream[0]:02x}")
        pos = 1
    # 第十四輪 C2：外觀屬性循序解析（顏色/字型/邊框/對齊等）
    if out["class_name"]:
        out["appearance"] = _fp_appearance(stream, out["class_name"])
        out["font_detail"] = out["appearance"].get("font")
        if out["font_detail"]:
            out["font"] = out["font_detail"]["name"]
    if out["class_name"] == "Menu":
        out["menu"] = _fp_parse_menu_stream(stream)
    out["vbx"] = _fp_vbx_info(out["class_name"], stream)
    _pics = _fp_picture_spans2(stream, pos)
    out["pictures"] = [_fp_picture_meta(p, with_payload=True)
                       for p in _pics]
    spans = [(p["start"], p["end"]) for p in _pics
             if not p.get("sentinel")]
    def in_span(i):
        return any(a <= i < b for a, b in spans)
    # 第十五輪 A：caption 循序屬性槽錨定優先於掃描。槽位：
    # intrinsic（Label/Command/Check/Option/Frame）prop0、
    # SSCommand/SSFrame/SSCheck/SSOption prop11（新版 SSCommand
    # prop22）、SSPanel prop15（值恆 Panel3D1/2、外部 .frm
    # Caption="Panel3Dn" 對照，見 work_v15/caption/report.md）。
    # 循序走完（parse_ok）時：槽有值=證實（含非 ASCII ©/½，
    # 舊 printable 掃描漏 2+8 例）；槽缺席=設計 caption 未儲存，
    # SS 類以空字串推定（同 exe 已存預設 caption 者對照，
    # 如 DBLMATCH High_Scores 存 Panel3D2、Double_Match 缺席），
    # intrinsic 保留 None 交 GUI default-name 分帶。舊掃描在
    # 顏色位元組 ff00 00 假命中空 caption（主 8/盲 3 例假證實），
    # parse_ok 時不再掃描；parse 失敗才退回舊掃描（推定）。
    _cap_pid = {"Label": 0, "CommandButton": 0, "CheckBox": 0,
                "OptionButton": 0, "Frame": 0,
                "VBX:SSCommand": 11, "VBX:SSFrame": 11,
                "VBX:SSCheck": 11, "VBX:SSOption": 11,
                "VBX:SSPanel": 15, "VBX:Label3D": 11,
                "VBX:Mh3dButn": 11, "VBX:CGroupBox": 0,
                "VBX:MhThreed": 33, "VBX:MDIChild": 7,
                "VBX:vsInForm": 13, "VBX:ctCHECK": 24,
                "VBX:BL3DPush": 12, "VBX:Mh3dLabel": 3,
                "VBX:FXLabel": 20,
                # 第三十五輪 D：Data Caption25 (propmap)
                "Data": 25,
                # 第三十六輪 D：MODEL Caption 槽
                "VBX:MhTool": 48, "VBX:Mh3dCalendar": 3,
                "VBX:VideoSoftIndexTab": 12,
                # 第三十八輪 D：MODEL Caption 槽
                "VBX:MhSpread": 85,
                "VBX:MHChart": 4}.get(out["class_name"])
    _app = out.get("appearance") or {}
    _props = _app.get("props") or {}
    _seq_done = False
    # 第十六輪：caption 槽已循序走到且值為字串時，即使後段未知
    # prop 中斷也採用（seq-partial 推定分帶，不計證實）；槽缺席
    # 且未走完不可判空，不採用。
    if _cap_pid is not None and not _app.get("parse_ok"):
        _pv = _props.get(str(_cap_pid))
        if _pv is None and out["class_name"] == "VBX:SSCommand":
            _pv = _props.get("22")
            if isinstance(_pv, str):
                _cap_pid = 22
        if isinstance(_pv, str):
            out["caption"] = _pv
            out["caption_source"] = (
                f"vbx-prop{_cap_pid}-seq-partial（推定）"
                if _cap_pid else "ff00-seq-partial（推定）")
            _seq_done = True
    if _cap_pid is not None and _app.get("parse_ok"):
        _seq_done = True
        _val = _props.get(str(_cap_pid))
        if _val is None and out["class_name"] == "VBX:SSCommand":
            _val = _props.get("22")   # 新版 THREED caption 槽
            if _val is not None:
                _cap_pid = 22
        if isinstance(_val, str):
            out["caption"] = _val
            out["caption_source"] = (
                "ff00-seq" if _cap_pid == 0 else
                f"vbx-prop{_cap_pid}-seq")
            out["caption_confidence"] = "證實"
        else:
            # 第二十六輪 C 定案：VB2/VB3 caption 缺存=空字串
            # （預設證實）。92 支普查：VB2/VB3 已存 caption
            # 4,330 例空字串 0 例、等於控制項名 186 例照存，
            # 證明序列化僅省略空 caption；舊版 intrinsic
            # 以控制項名冒充 caption（Label1/Twoscorebox 等
            # 875 例）為視覺缺陷，runtime 應為空白待程式設定。
            # VB1 恆儲存 caption（含空 196 例），缺存不入此路。
            out["caption"] = ""
            out["caption_source"] = (
                f"caption-absent-empty-proven"
                f"（prop{_cap_pid} 缺存，空 caption 省略序列化）")
            out["caption_confidence"] = "預設證實"
    # 第三十輪 D：TextBox/ComboBox Text（prop11，runtime
    # propmap VB1/VB2/VB3 一致）。92 支普查（有幾何者）：
    # TextBox 已存空字串 0、缺存 834、Text=控制項名照存 42、
    # 其他已存 239——缺存=空 Text 省略序列化（同 v26 caption
    # 缺存定案邏輯），判預設證實；ComboBox 已存空 98、缺存
    # 41，缺存語意未定維持推定不判空（第三十一輪 D 細分：
    # Style=2 已存空 98/缺存 2，Style 缺存（預設 0）已存空
    # 0/缺存 38/Text=名照存 25、Style=1 已存空 0/缺存 1——
    # 非 Style2 者同 TextBox 空省略序列化，判預設證實；
    # Style2 缺存 2 例維持推定）。舊版 GUI 以 caption
    # （ff00 假命中空/截斷）繪 TextBox，Text 從未繪出。
    if out["class_name"] in ("TextBox", "ComboBox"):
        _tv = _props.get("11")
        if isinstance(_tv, str):
            out["text"] = _tv
            out["text_source"] = (
                "prop11-seq" if _app.get("parse_ok")
                else "prop11-seq-partial（推定）")
            out["text_confidence"] = (
                "證實" if _app.get("parse_ok") else "推定")
        elif _app.get("parse_ok") and (
                out["class_name"] == "TextBox"
                or _props.get("31") in (None, 1)):
            # 第三十一輪 D：ComboBox Style 缺存/1 同上普查
            out["text"] = ""
            out["text_source"] = (
                "text-absent-empty-proven"
                "（prop11 缺存，空 Text 省略序列化）")
            out["text_confidence"] = "預設證實"
        elif _app.get("parse_ok"):
            out["text_source"] = (
                "text-absent-ambiguous"
                "（ComboBox 空 Text 照存，缺存未定）")
            out["text_confidence"] = "推定"
    if out["class_name"] == "VBX:MhInput":
        # 第三十八輪 D：common-28=Text (LabStats 'Text3'
        # 整鏈走完證實; 缺存空省略未普查, 不判空)
        _tv = _props.get("28")
        if isinstance(_tv, str):
            out["text"] = _tv
            out["text_source"] = (
                "prop28-seq" if _app.get("parse_ok")
                else "prop28-seq-partial（推定）")
            out["text_confidence"] = (
                "證實" if _app.get("parse_ok") else "推定")
    if out["class_name"] == "VBX:VideoSoftElastic" \
            and out["caption"] is None:
        _ev = _props.get("36")
        if isinstance(_ev, str) and 0 < len(_ev) <= 40:
            out["caption"] = _ev
            out["caption_source"] = "vbx-prop36-label（推定）"
            _seq_done = True
    # caption 掃描 fallback（parse 未走完時）：ff00 <len> /
    # ff00 ff <len u16>；選單 ff03 <len>、陣列選單 03 <len>
    cap_span = None
    limit = spans[0][0] if spans else min(len(stream), pos + 64)
    i = pos
    # 第三十輪 D：ff00 caption 掃描僅限 intrinsic caption
    # 類別（prop0）。92 支普查 ff00 命中全為非 caption 類別
    # 假命中（TextBox 81/ComboBox 21/PictureBox 14/Line 12/
    # Shape 5/ListBox 3/Timer 1/Gauge 1，多為空字串、
    # BCRYP 一例 Text 截斷冒充 caption），真 caption 類別
    # 皆由循序槽取得，掃描不再製造假 caption。
    while not _seq_done and _cap_pid == 0 and i < limit - 2:
        if stream[i:i + 2] == b"\xff\x00":
            if stream[i + 2] == 0xFF and i + 5 <= len(stream):
                ln = struct.unpack_from("<H", stream, i + 3)[0]
                txt = stream[i + 5:i + 5 + ln]
                if len(txt) == ln and _fp_printable(txt):
                    out["caption"] = txt.decode("latin1")
                    out["caption_source"] = "ff00-ff-u16"
                    cap_span = (i, i + 5 + ln)
                    break
            ln = stream[i + 2]
            txt = stream[i + 3:i + 3 + ln]
            if len(txt) == ln and (ln == 0 or _fp_printable(txt)):
                out["caption"] = txt.decode("latin1") if ln else ""
                out["caption_source"] = "ff00"
                cap_span = (i, i + 3 + ln)
                break
        i += 1
    if out["class_code"] == 0x13 and not out["caption"]:
        # 選單：ff03 <len> <text>；陣列選單 ff01 <arr u16> 03 <len> <text>
        for i in range(pos, min(len(stream) - 3, pos + 16)):
            if stream[i:i + 2] == b"\xff\x03":
                ln = stream[i + 2]; txt = stream[i + 3:i + 3 + ln]
                if ln and len(txt) == ln and _fp_printable(txt):
                    out["caption"] = txt.decode("latin1")
                    out["caption_source"] = "menu-ff03"
                    break
            if stream[i] == 3 and i > pos:
                ln = stream[i + 1]; txt = stream[i + 2:i + 2 + ln]
                if ln and len(txt) == ln and _fp_printable(txt) and \
                        (b"&" in txt or txt == b"-"):
                    out["caption"] = txt.decode("latin1")
                    out["caption_source"] = "menu-array-03"
                    break
    if not _seq_done and out["caption"] is None and \
            out["class_name"] and \
            out["class_name"].startswith("VBX:"):
        # VBX caption 屬性 0b <len> <text>（SSCommand/SSFrame 實測）
        for i in range(pos, min(len(stream) - 2, pos + 80)):
            if in_span(i):
                continue
            if stream[i] == 0x0B:
                ln = stream[i + 1]; txt = stream[i + 2:i + 2 + ln]
                if 1 <= ln <= 60 and len(txt) == ln and _fp_printable(txt) \
                        and txt.decode("latin1") not in (
                            "Helv", "MS Sans Serif", "MS Serif",
                            "System", "Courier", "Times New Roman",
                            "Arial"):
                    out["caption"] = txt.decode("latin1")
                    out["caption_source"] = "vbx-0b（推定）"
                    break
    if out.get("menu") and out["menu"].get("caption") is not None \
            and not out["caption"]:
        out["caption"] = out["menu"]["caption"]
        out["caption_source"] = (
            "menu-caption-absent-empty（推定）"
            if out["menu"].get("caption_absent") else
            "menu-stream（第十四輪 D，分隔線 '-' 推定）")
    for i in range(pos, len(stream) - 3):
        if out["font"]:
            break  # C2 循序解析字型優先，0x0C 掃描僅 fallback
        if in_span(i):
            continue
        if stream[i] == 0x0C:
            ln = stream[i + 1]; txt = stream[i + 2:i + 2 + ln]
            if 3 <= ln <= 40 and len(txt) == ln and _fp_printable(txt) \
                    and i + 2 + ln < len(stream) and stream[i + 2 + ln] == 0:
                out["font"] = txt.decode("latin1")
                break
    # Line 端點：03/04/05/06 + i32
    if out["class_code"] == 0x17:
        pts = {}
        pt_offs = {}
        i = pos
        while i < len(stream) - 4:
            if stream[i] in (3, 4, 5, 6) and stream[i] not in pts:
                v = struct.unpack_from("<i", stream, i + 1)[0]
                if -3000 <= v <= 40000:
                    pts[stream[i]] = v; pt_offs[stream[i]] = i
                    i += 5; continue
            i += 1
        if len(pts) == 4:
            x1, y1, x2, y2 = pts[3], pts[4], pts[5], pts[6]
            # 第三十五輪 D：循序文法錨定端點覆寫掃描首命中
            # （TurboThought LineWWW[5] 掃描 X2 誤取 512、
            # 錨定 props3-6=670/0/670/840 整鏈走完，真缺陷）
            _lanch = _fp_anchored_geometry(stream, "Line")
            if _lanch and _lanch["parse_ok"] and \
                    _lanch.get("line_points"):
                x1, y1, x2, y2 = _lanch["line_points"]
            out["line_points"] = [x1, y1, x2, y2]
            out["geometry"] = [min(x1, x2), min(y1, y2),
                               abs(x2 - x1), abs(y2 - y1)]
            out["geometry_source"] = "line-endpoints"
            out["geometry_evidence"] = _fp_geometry_evidence(
                stream, out["class_name"], out["geometry"],
                out["geometry_source"],
                scan={"endpoint_offsets": {
                    str(k): v for k, v in sorted(pt_offs.items())}})
            return out
    if out["class_name"] in ("Menu", "Timer", "VBX:CommonDialog"):
        out["geometry_source"] = "non-visual（無座標）"
        out["geometry_evidence"] = _fp_geometry_evidence(
            stream, out["class_name"], None, out["geometry_source"])
        return out
    if out["class_name"] == "VBX:PictureClip":
        # 尾段 11 <4xi32 twips>（7/7 實測；pc_BoardLogo 僅 3 值，第 4 值缺省）
        for i in range(max(pos, len(stream) - 24), len(stream) - 12):
            if stream[i] == 0x11:
                vals = struct.unpack_from("<4i", stream, i + 1) \
                    if i + 17 <= len(stream) else \
                    struct.unpack_from("<3i", stream, i + 1) + (None,)
                if all(v is None or -3000 <= v <= 40000 for v in vals) \
                        and vals[2] and vals[2] > 0:
                    out["geometry"] = list(vals)
                    out["geometry_source"] = "pictureclip-11-i32（推定）"
                    out["geometry_evidence"] = _fp_geometry_evidence(
                        stream, out["class_name"], out["geometry"],
                        out["geometry_source"],
                        scan={"marker": 0x11, "marker_offset": i})
                    out["picture_mode"] = _fp_picture_mode(
                        stream, out["class_name"], out["geometry"],
                        out["pictures"])
                    return out
    expected = _FP_GEOM_MARKER.get(out["class_code"])
    is_vbx = bool(out["class_name"] and
                  out["class_name"].startswith("VBX:"))
    _geom_pids = _fp_geom_pids(out["class_name"])
    if len(_geom_pids) == 1:
        # 第十五輪 E：幾何 pid 即預期 marker（錨定表證據；
        # GRAPH=2、ClfFld100/TxtWnd/HMeter=3 先前誤罰 -2）
        expected = _geom_pids[0]
    elif is_vbx:
        expected = {"VBX:MhCardDeck": 2, "VBX:MMControl": 7}.get(
            out["class_name"], 4)
    best = None
    _cands = []
    for i in range(pos, len(stream) - 8):
        m = stream[i]
        if m not in (2, 3, 4, 5, 7) or in_span(i):
            continue
        if cap_span and cap_span[0] <= i < cap_span[1]:
            continue
        vals = struct.unpack_from("<4h", stream, i + 1)
        if not _fp_geom_plausible(vals, form_geom):
            continue
        score = 0
        if i > 0 and stream[i - 1] == 0xFF:
            score += 3
        if expected is not None and m == expected:
            score += 3
        elif is_vbx and m == 3 and i >= 6 and stream[i - 6] == 0xFF                 and stream[i - 5] == 2 and stream[i - 2:i] == b"\x00\x00":
            # 第十三輪 C：VB1 VBX（ClfFld100/TxtWnd）幾何形
            # ff02 ???? 0000 03 <4xi16>，舊 -2 使其低於門檻缺座標；
            # 限定此形避免 SSPanel ff03 假候選（NOISY 迴歸實測）
            score += 3
        elif expected is not None:
            score -= 2
        if cap_span and i >= cap_span[1]:
            score += 2
        if spans and i >= spans[-1][1]:
            score += 2
        nxt = stream[i + 9] if i + 9 < len(stream) else None
        if nxt in (0x08, 0x09, 0x0A, 0x0B, 0x0C, 0x11, 0x12, 0x13, 0x14,
                   0x18, 0x1A, 0xFF, 0x00, None):
            score += 2
        if all(v % 15 == 0 for v in vals):
            score += 2
        if i < 90 or (spans and i < spans[-1][1] + 40):
            score += 1
        _cands.append((score, list(vals), i))
        if best is None or score > best[0]:
            best = (score, list(vals), i)
    _raw_best = best
    _thin_fix = False
    if best is not None and (best[1][2] < 30 or best[1][3] < 30):
        # 第十四輪 A：假候選 marker 落在真幾何 9B span 內且分數接近時
        # 取較早的預期 marker 候選（GOLF MhCardDeck 7 例 w=6、SSRibbon
        # 5 例 h=15 幾何誤選根因；僅救薄幾何，避免誤傷正常候選）
        for _score, _vals, _i in _cands:
            if _i < best[2] <= _i + 8 and _score >= best[0] - 2 \
                    and expected is not None and stream[_i] == expected:
                best = (_score, _vals, _i)
                _thin_fix = True
                break
    _sorted_cands = sorted(_cands, key=lambda c: (-c[0], c[2]))
    _scan = None
    if _sorted_cands:
        _second = _sorted_cands[1][0] \
            if len(_sorted_cands) > 1 else None
        _distinct = [c for c in _sorted_cands
                     if best is None or c[1] != best[1]]
        _second_distinct = _distinct[0][0] if _distinct else None
        _scan = {
            "score": best[0] if best else None,
            "second_score": _second,
            "margin": (best[0] - _second)
            if best and _second is not None else None,
            "second_distinct_score": _second_distinct,
            "margin_distinct": (best[0] - _second_distinct)
            if best and _second_distinct is not None else None,
            "n_candidates": len(_cands),
            "n_candidates_ge4": sum(1 for c in _cands if c[0] >= 4),
            "marker": stream[best[2]] if best else None,
            "marker_offset": best[2] if best else None,
            "expected_marker": expected,
            "marker_matches_expected": bool(
                best and expected is not None
                and stream[best[2]] == expected),
            "ff_prefix": bool(best and best[2] > 0
                              and stream[best[2] - 1] == 0xFF),
            "thin_fix": _thin_fix,
            "raw_best": [list(_raw_best[1]), _raw_best[2],
                         _raw_best[0]] if _raw_best else None,
            "top_candidates": [[c[0], list(c[1]), c[2]]
                               for c in _sorted_cands[:5]],
        }
    if best and best[0] >= 4:
        out["geometry"] = best[1]
        out["geometry_source"] = f"marker{stream[best[2]]}@{best[2]} score{best[0]}"
    # 第十五輪 E：錨定覆寫/補救。文法走完、pid 唯一、錨定值合理
    # 且與掃描不一致時以錨定為準（GOLF MhCardDeck 掃描誤選
    # ff01 陣列值假候選）；掃描無幾何但錨定合理時補救。
    # 雙 pid 歧義（MhInvisible）不覆寫，證據明標。
    _anch = _fp_anchored_geometry(stream, out["class_name"])
    # 第三十五輪 D：錨定救援放寬 left/top 下限（掃描合理性
    # -3000 為假候選過濾，非證據門檻；文法走完+pid 唯一+
    # 尺寸正值的已存幾何即使停放表單外左側 -7320 仍是還原
    # 值，92 支 MDIChild/Frame/PictureBox 各 1 例舊判無幾何）。
    # 錯位掃描簽名（掃描值前三 = 錨定值後三，marker 落在
    # 幾何 span 內錯一欄）時採用錨定值，pid 歧義者分級
    # 維持推定（MhInvisible 1 例）。
    _anch_size_ok = bool(_anch and 0 < _anch["vals"][2] <= 40000
                         and 0 < _anch["vals"][3] <= 40000)
    _shifted = bool(_anch and out["geometry"]
                    and list(out["geometry"][:3])
                    == list(_anch["vals"][1:4])
                    and list(out["geometry"]) != list(_anch["vals"]))
    if _anch and _anch_size_ok and (
            _fp_geom_plausible(_anch["vals"], form_geom)
            or (_anch["parse_ok"] and _anch["unique_pid_table"])) and (
            out["geometry"] is None
            or (_anch["parse_ok"] and _anch["unique_pid_table"]
                and list(_anch["vals"]) != list(out["geometry"]))
            or (_anch["parse_ok"] and _shifted)):
        out["geometry"] = list(_anch["vals"])
        out["geometry_source"] = (
            "anchored-prop%s@%d（循序文法錨定）"
            % (_anch["pid"], _anch["offset"]))
    # v39E: 無 geom8 槽的表單級/非視覺 VBX (MODEL 僅
    # std-37/-38 Left/Top i32, 無 Width/Height 槽), 掃描幾何
    # 為垃圾值 (vsInForm [975,0,1287,29249] 等); 以已存
    # Left/Top + 設計圖示尺寸 336x336 (VBMsg/Init 已存 geom8
    # 實測) 組裝, 分級推定不計證實。
    _icon_geom = {"VBX:vsInForm": (2, 3), "VBX:VideoSoftAwk": (2, 3),
                  "VBX:CSFORM": (1, 2), "VBX:CSPict": (1, 2),
                  "VBX:VBAScroll": (1, 2)}.get(out["class_name"])
    if _icon_geom and (out.get("appearance") or {}).get("parse_ok"):
        _iprops = (out["appearance"] or {}).get("props") or {}
        _il = _iprops.get(str(_icon_geom[0]))
        _it = _iprops.get(str(_icon_geom[1]))
        if isinstance(_il, int) and isinstance(_it, int):
            out["geometry"] = [_il, _it, 336, 336]
            out["geometry_source"] = "design-icon-assembly（推定）"
    if out["geometry"]:
        _g = out["geometry"]
        if form_geom and (_g[0] > form_geom[2] or _g[1] > form_geom[3]
                          or _g[0] + _g[2] > form_geom[2] + 1500
                          or _g[1] + _g[3] > form_geom[3] + 1500):
            out["outside_form"] = True
    out["geometry_evidence"] = _fp_geometry_evidence(
        stream, out["class_name"], out["geometry"],
        out["geometry_source"], scan=_scan)
    out["picture_mode"] = _fp_picture_mode(
        stream, out["class_name"], out["geometry"], out["pictures"])
    return out


def _fp_parse_form_head(stream):
    """表單 head 屬性串流（0d 開頭）：caption + 幾何（05 + 4×i32）。"""
    caption, geometry = None, None
    head = stream[:300]
    geom_at = None
    for i in range(len(head) - 16):
        if head[i] == 5:
            vals = struct.unpack_from("<4i", head, i + 1)
            if 0 < vals[2] <= 60000 and 0 < vals[3] <= 60000 \
                    and -6000 <= vals[0] <= 60000 and -6000 <= vals[1] <= 60000:
                geometry = list(vals)
                geom_at = i
                break
    # caption 只在幾何之前找，避免誤抓後面控制項的 ff00 文字
    cap_limit = geom_at if geom_at is not None else min(len(head), 120)
    for i in range(max(0, cap_limit - 2)):
        if head[i:i + 2] == b"\xff\x00":
            ln = head[i + 2]
            txt = head[i + 3:i + 3 + ln]
            if len(txt) == ln and (ln == 0 or _fp_printable(txt)):
                caption = txt.decode("latin1") if ln else ""
                break
    return caption, geometry


def _fp_vb1_record_at(blob, i, area_end, form_geom):
    """VB1 記錄文法（第十九輪 A 破解）：FF <mark>+ <len u24>
    <flag 00/80> <payload>，total=len+len(marks)。
    mark 序列語意同 VB2/VB3 容器樹序列化：
    (1,) 首子、(3,) 同層、(2,3)/(2,2,3) 彈出一/兩層同層、
    (2,5)/(2,2,5) 選單區首項、(2,) 選單、(3,2)/(3,3,2)
    選單彈出一/兩層。flag 0x80=陣列元素（payload[1]=索引）。
    回 dict（marks/total/flag/ctl）或 None。"""
    if i + 8 > area_end or blob[i] != 0xFF:
        return None
    j = i + 1
    marks = []
    while j < area_end and blob[j] in (1, 2, 3, 5) and len(marks) < 4:
        marks.append(blob[j])
        j += 1
        if j + 5 > area_end:
            break
        ln = blob[j] | blob[j + 1] << 8 | blob[j + 2] << 16
        flag = blob[j + 3]
        total = ln + len(marks)
        if flag not in (0, 0x80) or not (12 <= total) \
                or i + total > area_end + 2:
            continue
        payload = blob[j + 4:i + total]
        # 廉價預檢（head 圖片資料內 ff 假候選先濾掉）
        name_ok = False
        for cand in (1, 3):
            if cand < len(payload):
                nl = payload[cand]
                if 1 <= nl <= 40 and cand + 1 + nl < len(payload):
                    nb = payload[cand + 1:cand + 1 + nl]
                    if _fp_printable(nb) and all(
                            chr(c).isalnum() or chr(c) in "_"
                            for c in nb):
                        name_ok = True
                        break
        if not name_ok:
            continue
        ctl = _fp_vb1_payload(payload, form_geom)
        if ctl is None:
            continue
        if flag & 0x80 and len(payload) > 2 and payload[2] == 0 \
                and ctl.get("array_index") is None:
            ctl["array_index"] = payload[1]
        return {"off": i, "marks": tuple(marks), "total": total,
                "flag": flag, "ctl": ctl}
    return None


def _fp_vb1_seq_records(blob, area_end, form_geom, head_start):
    """循序走完整個記錄串流。回 (records, end_off, complete)；
    complete=走到結尾標記 FF (02|03)+ 04 <u32> 或 area_end。"""
    start = None
    for i in range(head_start, max(head_start, area_end - 8)):
        if blob[i] != 0xFF:
            continue
        rec = _fp_vb1_record_at(blob, i, area_end, form_geom)
        if rec is None:
            continue
        nxt = i + rec["total"]
        if nxt >= area_end - 8 or blob[nxt] == 0xFF:
            start = i
            break
    if start is None:
        # 第二十輪 B：零控制項表單（JREABOUT/aboutfrm/CSChange
        # Form1）head 屬性串流恰填滿 area、尾為 FF 04 <u32>
        # 結束標記（零 mark：無控制項可彈出）。head 循序解析
        # 恰走到結束標記前才認 complete，不硬套掃描失敗表單。
        if area_end - 6 >= head_start and \
                blob[area_end - 6:area_end - 4] == b"\xff\x04":
            _hp, _hok, _herr = _fp_parse_props(
                blob[head_start:area_end - 6], "Form")
            if _hok:
                return [], area_end - 6, True
        return [], head_start, False
    records = []
    i = start
    while i < area_end - 4:
        rec = _fp_vb1_record_at(blob, i, area_end, form_geom)
        if rec is None:
            break
        records.append(rec)
        i += rec["total"]
    tail = blob[i:area_end]
    # 結束標記 FF (02|03)* 04 <u32>（第二十輪 B：零 mark 為
    # 零控制項表單形，225 張有 mark、3 張零 mark 全語料吻合）
    complete = (tail == b"" or (
        len(tail) >= 6 and tail[0] == 0xFF and tail[-5] == 4
        and all(b in (2, 3) for b in tail[1:-5])))
    return records, i, complete


def _fp_parse_vb1_form(blob):
    """VB1 表單 blob（23 cc 開頭）→ form dict。

    第十九輪 A：記錄串流為容器樹序列化（mark 序列見
    _fp_vb1_record_at），子控制項座標相對父容器；重建
    parent_pos/depth/parent_name/geometry_abs，outside_form
    改以 abs 判定。area 大小為 u32@5+9（舊 u16 截斷使
    >64KB 表單漏掉大圖片記錄後段控制項）。循序解析失敗
    時退回舊掃描法（明標 tree_source）。"""
    ln = blob[14] if len(blob) > 14 else 0
    name = blob[15:15 + ln].decode("latin1", "replace") if 0 < ln <= 40 else None
    caption, geometry = _fp_parse_form_head(blob[15 + ln:])
    # 第十七輪 B：空 caption（''）與缺席（None）保留原值，
    # 不再以表單名冒充 caption（設計值三義未證）
    area_end = struct.unpack_from("<I", blob, 5)[0] + 9 \
        if len(blob) > 9 else len(blob)
    if not (0 < area_end <= len(blob)):
        area_end = len(blob)
    records, seq_end, complete = _fp_vb1_seq_records(
        blob, area_end, geometry, 15 + ln)
    controls = []
    tree_source = "record-tree（ff mark 序列，第十九輪）"
    _zero_controls = complete and not records
    if _zero_controls:
        # 第二十輪 B：設計時零控制項（head+Picture/Icon+FF04
        # 結束標記）；模組符號中的 Command1_Click 等為孤兒程序
        # （控制項記錄不存在於 blob，不捏造控制項）
        tree_source = ("record-tree（零控制項，FF04 結束標記，"
                       "第二十輪）")
    if complete:
        stack, prev = [], None
        for pos, rec in enumerate(records):
            ctl = rec["ctl"]
            marks = rec["marks"]
            if marks == (1,):
                parent = prev
                if prev is not None:
                    stack.append(prev)
            elif marks == (3,):
                parent = stack[-1] if stack else None
            elif marks in ((2, 3), (2, 2, 3)):
                for _ in range(len(marks) - 1):
                    if stack:
                        stack.pop()
                parent = stack[-1] if stack else None
            else:  # 選單區/選單：重置容器棧
                stack = []
                parent = None
            ctl["record_off"] = rec["off"]
            ctl["marks"] = list(marks)
            ctl["parent_pos"] = parent
            ctl["depth"] = (controls[parent]["depth"] + 1
                            if parent is not None else 0)
            ctl["parent_name"] = (controls[parent]["name"]
                                  if parent is not None else None)
            ctl["pops_before"] = (len(marks) - 1
                                  if marks in ((3, 2), (3, 3, 2))
                                  else 0)
            g = ctl.get("geometry")
            if g:
                po = (controls[parent]["geometry_abs"][:2]
                      if parent is not None
                      and controls[parent].get("geometry_abs")
                      else (0, 0))
                ctl["geometry_abs"] = [po[0] + g[0], po[1] + g[1],
                                       g[2], g[3]]
                if geometry:
                    a = ctl["geometry_abs"]
                    ctl["outside_form"] = not (
                        0 <= a[0] and 0 <= a[1]
                        and a[0] + a[2] <= geometry[2]
                        and a[1] + a[3] <= geometry[3])
                    ctl["outside_form_full"] = (
                        a[0] >= geometry[2] or a[1] >= geometry[3]
                        or a[0] + a[2] <= 0 or a[1] + a[3] <= 0)
            else:
                ctl["geometry_abs"] = None
            controls.append(ctl)
            prev = pos
    else:
        # 退回舊掃描法（循序文法未走完，明標；座標維持相對值）
        tree_source = "scan-fallback（循序解析未走完，樹未重建）"
        seen_spans = []
        i = 15 + ln
        while i < area_end - 8:
            if blob[i] == 0xFF and blob[i + 1] in (1, 2, 3):
                rec_len = struct.unpack_from("<H", blob, i + 2)[0]
                total = rec_len + 1
                if 12 <= total and i + total <= area_end + 2 \
                        and blob[i + 4] in (0, 0x80) \
                        and blob[i + 5] in (0, 0x80):
                    payload = blob[i + 6:i + total]
                    ctl = _fp_vb1_payload(payload, geometry)
                    if ctl:
                        ctl["record_off"] = i
                        controls.append(ctl)
                        seen_spans.append((i, i + total))
                        i += total
                        continue
            i += 1
        for m in _fp_scan_named_controls(blob, area_end, geometry,
                                         seen_spans):
            if not any(c["name"] == m["name"]
                       and c["record_off"] == m["record_off"]
                       for c in controls):
                controls.append(m)
        controls.sort(key=lambda c: c["record_off"])
        for ctl in controls:
            ctl.setdefault("marks", None)
            ctl.setdefault("parent_pos", None)
            ctl.setdefault("depth", 0)
            ctl.setdefault("parent_name", None)
            ctl.setdefault("pops_before", 0)
            ctl.setdefault("geometry_abs", ctl.get("geometry"))
    # 選單階層：pops_before 來自 mark 序列（(3,2)=彈一層）；
    # 退回掃描法時以串流後 ff03 推定（第十四輪 D 舊法）
    _menus = [c for c in controls if c.get("class_name") == "Menu"]
    if tree_source.startswith("scan-fallback"):
        for _c in _menus:
            _nb = _c["name"].encode("latin1")
            _pos = blob.find(_nb, max(0, _c["record_off"] - 16))
            _info = None
            while _pos >= 0:
                _so = _pos + len(_nb)
                if _so < len(blob) and blob[_so] == 0x13:
                    _info = _fp_parse_menu_stream(blob[_so:_so + 96])
                    if _info:
                        break
                _pos = blob.find(_nb, _pos + 1)
            if _info:
                _c["menu"] = _info
                if _info.get("array_index") is not None:
                    _c["array_index"] = _info["array_index"]
                if not _c.get("caption") and _info.get("caption"):
                    _c["caption"] = _info["caption"]
                    _c["caption_source"] = (
                        "menu-stream（第十四輪 D，分隔線 '-' 推定）")
                _tail = blob[_so + _info["end"]:_so + _info["end"] + 8]
                _pops = 0
                if _tail[:2] == b"\xff\x03":
                    _pops = 1 + (len(_tail[2:]) - len(
                        _tail[2:].lstrip(b"\x03")))
                _c["menu_pops_after"] = _pops
        for _k in range(1, len(_menus)):
            _menus[_k]["pops_before"] = _menus[_k - 1].get(
                "menu_pops_after") or 0
    _levels, _parents = _fp_menu_levels([
        {"has_children": bool(
            (c.get("menu") or {}).get("has_children")),
         "pops_before": c.get("pops_before") or 0} for c in _menus])
    for _c, _lv, _par in zip(_menus, _levels, _parents):
        _c["menu_level"] = _lv
        _c["menu_parent"] = (_menus[_par]["name"]
                             if _par is not None else None)
    for _zi, _ctl in enumerate(controls):
        _ctl["z_index"] = _zi  # 記錄序=z-order（推定，見 zorder 證據）
    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls, geometry)  # 第三十六輪 D 裁切
    _fp_font_evidence(controls)  # 第二十八輪 D
    _fp_render_evidence(controls)  # 第二十九輪 D
    head_pics = [_fp_picture_meta(p, with_payload=True)
                 for p in _fp_parse_form_head_pictures(blob[15 + ln:])]
    _head_end = min([c["record_off"] for c in controls
                     if c["record_off"] > 15 + ln]
                    or [seq_end if _zero_controls else area_end])
    return {"name": name, "caption": caption, "geometry": geometry,
            "geometry_evidence": _fp_form_geometry_evidence(
                blob[15 + ln:], blob[15 + ln:_head_end], geometry),
            "controls": controls, "area_end": area_end,
            "tree_source": tree_source,
            "appearance": _fp_appearance(blob[15 + ln:_head_end], "Form"),
            "pictures": head_pics}


def _fp_vb1_payload(payload, form_geom):
    if len(payload) < 4:
        return None
    idx = payload[0]
    # payload 變體：[index][namelen][name] 或 [index][arrayidx/00][00][namelen][name]
    p = namelen = name_b = None
    for cand in (1, 3):
        if cand >= len(payload):
            continue
        nl = payload[cand]
        if 1 <= nl <= 40 and cand + 1 + nl <= len(payload):
            nb = payload[cand + 1:cand + 1 + nl]
            if _fp_printable(nb) and all(
                    chr(c).isalnum() or chr(c) in "_" for c in nb):
                p, namelen, name_b = cand, nl, nb
                break
    if p is None:
        return None
    stream = payload[p + 1 + namelen:]
    if not stream:
        return None
    info = _fp_parse_control_stream(stream, form_geom)
    if info["class_name"] is None:
        return None
    return {"index": idx, "name": name_b.decode("latin1"),
            "caption": info["caption"],
            "caption_source": info.get("caption_source"),
            "caption_confidence": info.get("caption_confidence"),
            "text": info.get("text"),
            "text_source": info.get("text_source"),
            "text_confidence": info.get("text_confidence"),
            "class_code": info["class_code"],
            "class_name": info["class_name"], "geometry": info["geometry"],
            "geometry_source": info.get("geometry_source"),
            "geometry_evidence": info.get("geometry_evidence"),
            "outside_form": info.get("outside_form", False),
            "pictures": info.get("pictures") or [],
            "picture_mode": info.get("picture_mode"),
            "menu": info.get("menu"), "vbx": info.get("vbx"),
            "array_index": (info["menu"] or {}).get("array_index")
            if info.get("menu") else None,
            "font": info["font"], "font_detail": info.get("font_detail"),
            "appearance": info.get("appearance")}


def _fp_scan_named_controls(blob, area_end, form_geom, seen_spans):
    out = []
    i = 0
    while i < area_end - 6:
        namelen = blob[i + 1] if i + 1 < area_end else 0
        if 1 <= namelen <= 30 and i + 2 + namelen < area_end:
            name_b = blob[i + 2:i + 2 + namelen]
            cls_off = i + 2 + namelen
            if _fp_printable(name_b) and all(
                    chr(c).isalnum() or chr(c) in "_" for c in name_b) \
                    and blob[cls_off] in (0x13, 0x0B) \
                    and blob[cls_off + 1] == 0xFF:
                if not any(a <= i < b for a, b in seen_spans):
                    stream = blob[cls_off:cls_off + 56]
                    info = _fp_parse_control_stream(stream, form_geom)
                    out.append({"index": blob[i],
                                "name": name_b.decode("latin1"),
                                "caption": info["caption"],
                                "caption_source": info.get("caption_source"),
                                "caption_confidence": info.get(
                                    "caption_confidence"),
                                "text": info.get("text"),
                                "text_source": info.get("text_source"),
                                "text_confidence": info.get(
                                    "text_confidence"),
                                "class_code": info["class_code"],
                                "class_name": info["class_name"],
                                "geometry": info["geometry"],
                                "geometry_source": info.get("geometry_source"),
                                "geometry_evidence": info.get(
                                    "geometry_evidence"),
                                "outside_form": info.get("outside_form", False),
                                "pictures": info.get("pictures") or [],
                                "picture_mode": info.get("picture_mode"),
                                "menu": info.get("menu"),
                                "vbx": info.get("vbx"),
                                "array_index": (info["menu"] or {}).get(
                                    "array_index") if info.get("menu")
                                else None,
                                "font": info["font"],
                                "font_detail": info.get("font_detail"),
                                "appearance": info.get("appearance"),
                                "record_off": i})
                    i = cls_off + 4
                    continue
        i += 1
    return out


def _fp_parse_vb23_record_list(blob):
    """VB2/VB3 表單 blob -> (records, anomalies, start, actual, end)。
    record: off/mark/sub/total/index/flag/array_index/stream。"""
    if len(blob) < 15:
        return [], [], 0, len(blob), 0
    count = blob[4]
    actual = min(struct.unpack_from("<I", blob, 5)[0] + 5, len(blob))
    start = struct.unpack_from("<I", blob, 9)[0] + 9
    recs, anoms, i = [], [], start
    _pops = 0          # 第十四輪 D：03 階層 pop 前綴累計
    # 第十七輪 B：記錄串流是容器樹序列化。mark1=前一記錄首子、
    # mark3=同層、02 03=彈出一層後同層、獨立 02=彈出一層、
    # 02 05=選單區重置。子座標相對父容器左上角，parent_pos
    # 為 recs 內父記錄位置（None=表單層），depth=祖先數。
    _stack, _prev = [], None
    while i < actual - 7:
        mark = blob[i]
        if mark == 2 and blob[i + 1] == 4:      # 結尾
            recs.append(dict(off=i, mark=2, sub=4, total=actual - i,
                             index=None, flag=0, array_index=None,
                             pops_before=_pops, stream=b""))
            i = actual
            break
        if mark == 2 and blob[i + 1] == 2:      # 獨立 02：彈出一層
            if _stack:
                _stack.pop()
            i += 1
            continue
        if mark == 3 and blob[i + 1] in (2, 3) and \
                (blob[i + 5] == 0 or blob[i + 1] == 3):
            # 選單階層前綴 03 後接 mark02 選單記錄；03 03 04 為結尾變體
            if blob[i + 1] == 3 and blob[i + 2] == 4:
                recs.append(dict(off=i, mark=3, sub=4, total=actual - i,
                                 index=None, flag=0, array_index=None,
                                 pops_before=_pops + 1, stream=b""))
                i = actual
                break
            _pops += 1
            i += 1
            continue
        if mark == 2 and blob[i + 1] in (3, 5):  # 前綴型
            sub = blob[i + 1]
            ln = blob[i + 2] | blob[i + 3] << 8 | blob[i + 4] << 16
            flag, idx = blob[i + 5], blob[i + 6]
            hdr = 10 if flag & 0x80 else 8
            total = ln + 2
            arr = blob[i + 7] if flag & 0x80 else None
        elif mark in (1, 2, 3):
            sub = None
            ln = blob[i + 1] | blob[i + 2] << 8 | blob[i + 3] << 16
            flag, idx = blob[i + 4], blob[i + 5]
            hdr = 9 if flag & 0x80 else 7
            total = ln + 1
            arr = blob[i + 6] if flag & 0x80 else None
        else:
            anoms.append((i, "mark", blob[i:i + 16].hex()))
            break
        if ln < 7 or i + total > actual or not (0 < idx <= count):
            anoms.append((i, "range", mark, sub, ln, flag, idx))
            break
        if mark == 1:                       # 前一記錄的首子
            _parent = _prev
            if _prev is not None:
                _stack.append(_prev)
        elif mark == 2 and sub == 3:        # 彈出一層後同層
            if _stack:
                _stack.pop()
            _parent = _stack[-1] if _stack else None
        elif mark == 2:                     # 選單區（sub=5 重置）
            if sub == 5:
                _stack = []
            _parent = None
        else:                               # mark3 同層
            _parent = _stack[-1] if _stack else None
        _depth = (recs[_parent]["depth"] + 1
                  if _parent is not None else 0)
        recs.append(dict(off=i, mark=mark, sub=sub, total=total, index=idx,
                         flag=flag, array_index=arr, pops_before=_pops,
                         parent_pos=_parent, depth=_depth,
                         stream=blob[i + hdr:i + total]))
        _prev = len(recs) - 1
        _pops = 0
        i += total
    return recs, anoms, start, actual, i


def _fp_parse_vb23_records(blob, form_geom=None):
    """相容舊介面：{index: 首個實例 info}（新程式請用 record list）。"""
    out = {}
    for rec in _fp_parse_vb23_record_list(blob)[0]:
        if rec["index"] is None or rec["index"] in out:
            continue
        info = _fp_parse_control_stream(rec["stream"], form_geom)
        info.update(record_off=rec["off"], array_index=rec["array_index"],
                    mark=rec["mark"], sub=rec["sub"])
        out[rec["index"]] = info
    return out


def _fp_valid_geometry(vals, form_geom=None):
    """幾何合理性檢查（twips）：尺寸為正、位置不超出表單太多。"""
    if not vals or len(vals) != 4:
        return False
    try:
        vals = [int(v) for v in vals]
    except (TypeError, ValueError):
        return False
    return _fp_geom_plausible(vals, form_geom)


def _fp_clean_class(class_guess):
    if not class_guess:
        return None
    return str(class_guess).replace("（推定）", "").strip() or None


def form_preview_data(report, exe_path=None):
    """統一表單預覽資料：[{name, caption, geometry, controls:[...]}]。

    幾何單位 twips（15 twips = 1 px @96dpi）。控制項欄位：name/caption/
    class_name/geometry/font/index/missing（缺漏原因，None 表示可畫）。
    VB2/VB3 以報告 forms 為骨架、exe 資源串流重解析補幾何/類別；
    VB1 報告無 forms，直接解析 exe 表單資源。exe 不可用時退回報告
    資料並明標缺漏。"""
    if not report or not is_supported_report(report):
        return []
    ver = report_vb_version(report)
    blobs = {}
    if exe_path and os.path.isfile(exe_path):
        try:
            with open(exe_path, "rb") as fh:
                ne = core.NEFile(fh.read())
            for res in ne.resources:
                if res["type"] == "RCDATA":
                    blobs[res["id"]] = ne.resource_bytes(res)
        except Exception:
            blobs = {}
    forms = []
    if ver == 1:
        for rid in sorted(blobs):
            blob = blobs[rid]
            if blob[:2] != b"\x23\xcc":
                continue
            parsed = _fp_parse_vb1_form(blob)
            controls = [_fp_finish_control(ctl)
                        for ctl in parsed["controls"]]
            _fg = parsed["geometry"]
            for _ctl in controls:
                # 第十九輪 A：VB1 容器樹已重建，geometry_abs/
                # outside_form 由解析器以 abs 座標判定
                _g = _ctl.get("geometry_abs") or _ctl.get("geometry")
                _ctl.setdefault("geometry_abs", _g)
                if _g and _fg and "outside_form_full" not in _ctl:
                    _ctl["outside_form"] = not (
                        0 <= _g[0] and 0 <= _g[1]
                        and _g[0] + _g[2] <= _fg[2]
                        and _g[1] + _g[3] <= _fg[3])
                    _ctl["outside_form_full"] = (
                        _g[0] >= _fg[2] or _g[1] >= _fg[3]
                        or _g[0] + _g[2] <= 0 or _g[1] + _g[3] <= 0)
            forms.append({"name": parsed["name"] or f"表單 id{rid}",
                          "caption": parsed["caption"],
                          "caption_source": (
                              "ff00-head（幾何前 caption 槽）"
                              if parsed["caption"] is not None
                              else "prop00-absent（未儲存，設計值未證）"),
                          "geometry": parsed["geometry"],
                          "geometry_evidence": parsed.get(
                              "geometry_evidence"),
                          "pictures": parsed.get("pictures") or [],
                          "appearance": parsed.get("appearance"),
                          "rcdata_id": rid, "controls": controls,
                          "source": "exe 表單資源串流解析（推定）"})
        if not forms and report.get("forms"):
            # 第十一輪 E：報告 forms 已含串流解析幾何，exe 不可用時退回
            for parsed in report["forms"]:
                controls = [_fp_finish_control(dict(ctl))
                            for ctl in parsed.get("controls") or []]
                forms.append({
                    "name": parsed.get("name") or "表單",
                    "caption": parsed.get("caption"),
                    "geometry": parsed.get("geometry"),
                    "geometry_evidence": parsed.get(
                        "geometry_evidence"),
                    "appearance": parsed.get("appearance"),
                    "rcdata_id": parsed.get("rcdata_id"),
                    "controls": controls,
                    "source": "報告 forms（exe 不可用，串流解析推定）"})
        if not forms:
            for mod in report.get("modules") or []:
                if mod.get("is_form"):
                    forms.append({
                        "name": mod.get("name") or "表單", "caption": None,
                        "geometry": None, "rcdata_id": mod.get("rcdata_id"),
                        "controls": [],
                        "source": "報告（exe 不可用，幾何缺漏）"})
        return forms
    if ver == 4:
        # 第三十八輪 F：VB4 表單在 segment 內，報告 forms 已含
        # 控制項名稱/類別/幾何/caption（證實值），直接組預覽。
        # v40E: 補容器絕對座標/outside_form/parent_name、
        # caption 缺存預設名（推定，同 VB2/3）、選單/z/字型/
        # 顏色邊框證據（舊版全缺，預覽疊放與隱藏判定失真；
        # appearance 顏色/邊框/Visible 欄位由 decoder 衍生，
        # pid 語意推定分級不灌證實）。
        for form in report.get("forms") or []:
            controls = []
            for c in form.get("control_records") or []:
                ctl = dict(c)
                ctl["class_name"] = c.get("class_guess")
                if ctl.get("caption") is None and ctl.get("name") \
                        and ctl["class_name"] in (
                            "Label", "CommandButton", "CheckBox",
                            "OptionButton", "Frame"):
                    ctl["caption"] = ctl["name"]
                    ctl["caption_source"] = (
                        "default-name-vb4-absent（推定，"
                        "設計值未證）")
                controls.append(_fp_finish_control(ctl))
            _fgeom = form.get("geometry")
            for _pos, _ctl in enumerate(controls):
                _g = _ctl.get("geometry")
                _pp = _ctl.get("parent_pos")
                _parent = (controls[_pp] if _pp is not None
                           and 0 <= _pp < _pos else None)
                _ctl["parent_name"] = (_parent.get("name")
                                       if _parent else None)
                if _g:
                    _po = ((_parent.get("geometry_abs")
                            or [0, 0])[:2] if _parent else (0, 0))
                    _ctl["geometry_abs"] = [
                        _po[0] + _g[0], _po[1] + _g[1],
                        _g[2], _g[3]]
                    if _fgeom:
                        _a = _ctl["geometry_abs"]
                        _ctl["outside_form"] = not (
                            0 <= _a[0] and 0 <= _a[1]
                            and _a[0] + _a[2] <= _fgeom[2]
                            and _a[1] + _a[3] <= _fgeom[3])
                        _ctl["outside_form_full"] = (
                            _a[0] >= _fgeom[2]
                            or _a[1] >= _fgeom[3]
                            or _a[0] + _a[2] <= 0
                            or _a[1] + _a[3] <= 0)
                else:
                    _ctl["geometry_abs"] = None
            _fp_menu_evidence(controls)
            _fp_zorder_evidence(controls, _fgeom)
            _fp_font_evidence(controls)
            _fp_render_evidence(controls)
            forms.append({
                "name": form.get("name") or "表單",
                "caption": form.get("caption"),
                "caption_source": form.get("caption_source"),
                "geometry": form.get("geometry"),
                "geometry_evidence": form.get("geometry_evidence"),
                "pictures": form.get("pictures") or [],
                "runtime_captions": [],
                "appearance": form.get("appearance"),
                "font": form.get("font"),
                "partial": form.get("partial"),
                "rcdata_id": None,
                "controls": controls,
                "source": "VB4 segment 表單串流解析（證實值）"})
        return forms
    # 第三十四輪 E：表單 magic 第 4 byte 0x00/0x80 兩型皆收
    # （v33 B 路 decoder 三處已收、GUI form_preview_data 漏改；
    # 0x80 型表單原退回報告 fallback，圖片 payload 缺失且
    # 幾何/外觀非串流解析，92 支 20 張表單受影響）。
    magic3 = b"\xff\xcc\x2b" if ver == 2 else b"\xff\xcc\x2c"
    for form in report.get("forms") or []:
        geometry = form.get("geometry")
        caption = form.get("caption")
        caption_source = form.get("caption_source") or (
            "報告 forms（exe 不可用，未驗證）")
        blob = blobs.get(form.get("rcdata_id"))
        record_list = []
        form_pictures = []
        form_appearance = form.get("appearance")
        form_geometry_evidence = form.get("geometry_evidence")
        if blob and blob[:3] == magic3 and len(blob) > 3 \
                and blob[3] in (0x00, 0x80):
            form_pictures = [_fp_picture_meta(p, with_payload=True)
                             for p in _fp_parse_form_head_pictures(blob[15:])]
            head_caption, head_geometry = _fp_parse_form_head(blob[15:])
            if not _fp_valid_geometry(geometry):
                geometry = head_geometry
            # 第十七輪 B：head ff00 槽為唯一證實來源；缺席=None
            # 未儲存，不用報告舊 fallback 假值（控制項 caption）
            caption = head_caption
            caption_source = (
                "ff00-head（幾何前 caption 槽）"
                if head_caption is not None
                else "prop00-absent（未儲存，設計值未證）")
            _recs, _anoms, _rstart, _ract, _rend = \
                _fp_parse_vb23_record_list(blob)
            form_appearance = _fp_appearance(blob[15:_rstart], "Form")
            form_geometry_evidence = _fp_form_geometry_evidence(
                blob[15:], blob[15:_rstart], geometry)
            for rec in _recs:
                if rec["index"] is None:
                    continue
                info = _fp_parse_control_stream(rec["stream"], geometry)
                info.update(index=rec["index"],
                            array_index=rec["array_index"],
                            mark=rec["mark"], sub=rec["sub"],
                            pops_before=rec.get("pops_before") or 0,
                            parent_pos=rec.get("parent_pos"),
                            depth=rec.get("depth") or 0,
                            record_off=rec["off"])
                record_list.append(info)
        if not _fp_valid_geometry(geometry):
            geometry = None
        report_records = form.get("control_records") or []
        if not record_list and report_records:
            record_list = [dict(r, class_name=_fp_clean_class(
                r.get("class_guess"))) for r in report_records]
        event_info = {}
        for ev in form.get("events") or []:
            if ev.get("control"):
                event_info.setdefault(ev["control"], ev)
        names = form.get("controls") or []
        controls, seen_idx = [], set()
        for rec in record_list:
            idx = rec.get("index")
            seen_idx.add(idx)
            base = (names[idx - 1] if idx and 1 <= idx <= len(names)
                    else rec.get("name"))
            arr = rec.get("array_index")
            ctl = {"index": idx, "array_index": arr,
                   "name": (f"{base}[{arr}]" if base and arr is not None
                            else base or f"（空名 #{idx}）"),
                   "caption": rec.get("caption"),
                   "caption_source": rec.get("caption_source"),
                   "caption_confidence": rec.get(
                       "caption_confidence"),
                   "text": rec.get("text"),
                   "text_source": rec.get("text_source"),
                   "text_confidence": rec.get(
                       "text_confidence"),
                   "class_name": rec.get("class_name"),
                   "geometry": rec.get("geometry"),
                   "geometry_source": rec.get("geometry_source"),
                   "geometry_evidence": rec.get("geometry_evidence"),
                   "outside_form": rec.get("outside_form", False),
                   "menu": rec.get("menu"), "vbx": rec.get("vbx"),
                   "parent_pos": rec.get("parent_pos"),
                   "depth": rec.get("depth") or 0,
                   "pops_before": rec.get("pops_before") or 0,
                   "menu_level": rec.get("menu_level"),
                   "menu_parent": rec.get("menu_parent"),
                   "line_points": rec.get("line_points"),
                   "pictures": rec.get("pictures") or [],
                   "picture_mode": rec.get("picture_mode"),
                   "font": rec.get("font"),
                   "font_detail": rec.get("font_detail"),
                   "appearance": rec.get("appearance"),
                   "z_index": len(controls)}
            ev = event_info.get(base)
            if ev:
                if ctl["caption"] is None:
                    ctl["caption"] = ev.get("caption")
                if not ctl["class_name"]:
                    ctl["class_name"] = _fp_clean_class(ev.get("class_guess"))
            if ctl["caption"] is None and base and ctl["class_name"] in (
                    "Label", "CommandButton", "CheckBox", "OptionButton",
                    "Frame"):
                # 第十五輪 A 分帶（皆推定不計證實）：循序解析證實
                # caption 槽缺席（未儲存）+ 名稱為預設型態者，
                # 值=名稱較可信；自訂名/陣列者設計 caption 可能
                # 為空或建立時預設名，名稱僅作預覽標籤近似。
                import re as _re_dn
                ctl["caption"] = base
                if ctl.get("caption_source") and \
                        "absent-seq" in ctl["caption_source"] and \
                        arr is None and _re_dn.fullmatch(
                            r"(Label|Frame|Command|Check|Option)\d*",
                            base):
                    ctl["caption_source"] = (
                        "default-name-seq-absent（推定）")
                elif ctl.get("caption_source") and \
                        "absent-seq" in ctl["caption_source"]:
                    ctl["caption_source"] = (
                        "default-name-custom-seq-absent（推定，"
                        "設計值未證）")
                else:
                    ctl["caption_source"] = "default-name（推定）"
            controls.append(_fp_finish_control(ctl))
        # 第十七輪 B：容器相對座標累加為表單絕對座標。
        # geometry 保留相對原值（證據對象），geometry_abs 供繪製；
        # outside_form 改以 abs 判定（停放區整組在表單外）。
        for _pos, _ctl in enumerate(controls):
            _g = _ctl.get("geometry")
            _pp = _ctl.get("parent_pos")
            _parent = (controls[_pp] if _pp is not None
                       and 0 <= _pp < _pos else None)
            _ctl["parent_name"] = (_parent.get("name")
                                   if _parent else None)
            if _g:
                _po = ((_parent.get("geometry_abs") or [0, 0])[:2]
                       if _parent else (0, 0))
                _ctl["geometry_abs"] = [_po[0] + _g[0], _po[1] + _g[1],
                                        _g[2], _g[3]]
                if geometry:
                    _a = _ctl["geometry_abs"]
                    _ctl["outside_form"] = not (
                        0 <= _a[0] and 0 <= _a[1]
                        and _a[0] + _a[2] <= geometry[2]
                        and _a[1] + _a[3] <= geometry[3])
                    _ctl["outside_form_full"] = (
                        _a[0] >= geometry[2] or _a[1] >= geometry[3]
                        or _a[0] + _a[2] <= 0 or _a[1] + _a[3] <= 0)
            else:
                _ctl["geometry_abs"] = None
        _menus = [c for c in controls if c.get("menu")]
        if _menus and any(c.get("menu_level") is None for c in _menus):
            _levels, _parents = _fp_menu_levels([
                {"has_children": c["menu"].get("has_children"),
                 "pops_before": c.get("pops_before") or 0}
                for c in _menus])
            for _c, _lv, _par in zip(_menus, _levels, _parents):
                _c["menu_level"] = _lv
                _c["menu_parent"] = (_menus[_par]["name"]
                                     if _par is not None else None)
        for pos, name in enumerate(names):
            if pos + 1 not in seen_idx:
                controls.append(_fp_finish_control({
                    "index": pos + 1, "array_index": None,
                    "name": name or f"（空名槽 #{pos + 1}）",
                    "caption": None, "class_name": None,
                    "geometry": None, "font": None,
                    "no_record": True, "empty_slot": not name}))
        _fp_menu_evidence(controls)  # 第二十六輪 C
        _fp_zorder_evidence(controls, geometry)  # 第三十六輪 D 裁切
        _fp_font_evidence(controls)  # 第二十八輪 D
        _fp_render_evidence(controls)  # 第二十九輪 D
        forms.append({"name": form.get("name") or "表單",
                      "caption": caption,
                      "caption_source": caption_source,
                      "geometry": geometry,
                      "geometry_evidence": form_geometry_evidence,
                      "pictures": form_pictures or form.get("pictures") or [],
                      "runtime_captions": form.get("runtime_captions") or [],
                      "appearance": form_appearance,
                      "rcdata_id": form.get("rcdata_id"),
                      "controls": controls,
                      "source": "報告 forms + exe 資源串流解析（推定）"
                      if record_list else "報告 forms（幾何經合理性檢查）"})
    # 第十三輪 C：runtime caption 候選（報告未帶時即時算；證據分級）
    _rt = _fp_runtime_caption_candidates(report)
    for _f in forms:
        cands = _f.get("runtime_captions") or _rt.get(_f["name"], [])
        _f["runtime_captions"] = cands
        for cand in cands:
            if cand.get("index") is None:
                continue
            for ctl in _f["controls"]:
                if ctl.get("index") == cand["index"] and (
                        cand.get("array_index") is None
                        or str(ctl.get("array_index")) ==
                        str(cand["array_index"])):
                    ctl.setdefault("runtime_captions", []).append(cand)
    return forms


def _fp_finish_control(ctl):
    """補 missing 缺漏原因：None=可畫；選單/Timer 無幾何屬正常。"""
    cls = ctl.get("class_name") or ""
    _geom = ctl.get("geometry")
    # 第十四輪 C2：水平/垂直 Line 寬或高為 0 是合法端點幾何，
    # 舊 _fp_valid_geometry（寬高須為正）丟棄 33 支 Line（E 基線）
    _line_ok = (cls == "Line" and ctl.get("line_points")
                and _geom and len(_geom) == 4
                and _geom[2] >= 0 and _geom[3] >= 0
                and (_geom[2] > 0 or _geom[3] > 0))
    # 第三十五輪 D：錨定證實幾何（文法走完+pid 唯一）即使
    # left/top < -3000 停放表單外仍保留（合理性下限為掃描
    # 假候選過濾；舊版救援採用後在此被丟棄，3 例）
    _anchored_ok = bool(
        _geom and len(_geom) == 4 and _geom[2] > 0 and _geom[3] > 0
        and (ctl.get("geometry_evidence") or {}).get(
            "confidence") == "證實")
    if _geom is not None and (_fp_valid_geometry(_geom) or _line_ok
                              or _anchored_ok):
        ctl["missing"] = None
    else:
        ctl["geometry"] = None
        if cls == "Menu":
            ctl["missing"] = "選單（無視覺座標）"
        elif cls == "Timer":
            ctl["missing"] = "Timer（非視覺控制項，無座標）"
        elif cls == "VBX:CommonDialog":
            ctl["missing"] = "CommonDialog（非視覺控制項，無座標）"
        elif ctl.get("empty_slot"):
            ctl["missing"] = "空名槽（推定陣列預留/已刪除，無記錄）"
        elif ctl.get("no_record"):
            ctl["missing"] = "無控制項記錄（選單/圖片/VBX 或屬性未存）幾何缺漏"
        elif ctl.get("geometry_rejected"):
            ctl["missing"] = "報告幾何不合理（推定雜值）已棄用，幾何缺漏"
        else:
            ctl["missing"] = "記錄存在但幾何未解出"
    ctl.pop("no_record", None)
    return ctl


def form_preview_summary(forms):
    """(表單數, 有幾何表單數, 控制項總數, 有幾何控制項數)。"""
    total = sum(len(f["controls"]) for f in forms)
    drawable = sum(1 for f in forms for c in f["controls"]
                   if c.get("geometry"))
    return (len(forms),
            sum(1 for f in forms if f.get("geometry")),
            total, drawable)


def control_property_text(form, ctl):
    """點選控制項的屬性文字（推定值明標）。"""
    lines = [f"名稱：{ctl.get('name')}",
             f"類別：{ctl.get('class_name') or '未知（未解出）'}（推定）",
             f"Caption：{ctl.get('caption')!r}"]
    geom = ctl.get("geometry")
    if geom:
        left, top, width, height = geom
        lines.append(f"幾何（twips，相對父容器）：Left={left} Top={top} "
                     f"Width={width} Height={height}")
        if ctl.get("parent_name"):
            lines.append(f"父容器：{ctl['parent_name']}"
                         f"（深度 {ctl.get('depth') or 0}，記錄樹）")
        _abs = ctl.get("geometry_abs")
        if _abs and _abs[:2] != [left, top]:
            lines.append(f"表單絕對座標：Left={_abs[0]} Top={_abs[1]}")
        if ctl.get("outside_form_full"):
            lines.append("位置：表單外停放（runtime 裁切不可見）")
        elif ctl.get("outside_form"):
            lines.append("位置：部分超出表單（runtime 裁切）")
        lines.append(f"換算 px（÷15）：({left / 15:.0f}, {top / 15:.0f}) "
                     f"{width / 15:.0f}×{height / 15:.0f}")
    else:
        lines.append(f"幾何：缺漏（{ctl.get('missing') or '未解出'}）")
    if ctl.get("caption_source"):
        lines.append(f"Caption 來源：{ctl['caption_source']}")
    if ctl.get("class_name") in ("TextBox", "ComboBox"):
        lines.append(f"Text：{ctl.get('text')!r}"
                     f"（{ctl.get('text_source')}／"
                     f"{ctl.get('text_confidence')}）")
    if ctl.get("geometry_source"):
        lines.append(f"幾何來源：{ctl['geometry_source']}")
    if ctl.get("outside_form"):
        lines.append("座標在表單外：以原座標繪於表單外展開區（紅虛框）；"
                     "語料多為規則格狀停放（設計時 staging，推定），"
                     "不搬移、不猜容器相對座標")
    if ctl.get("line_points"):
        lines.append(f"Line 端點（twips）：{ctl['line_points']}")
    for pic in ctl.get("pictures") or []:
        if pic.get("sentinel"):
            lines.append(f"圖片：{pic['prop_name']} 無圖哨兵 len=-1")
        elif pic.get("decode_ok"):
            lines.append(f"圖片：{pic['prop_name']} {pic['format']} "
                         f"{pic['width']}x{pic['height']} "
                         f"({pic['bytes']} B，已解碼繪入預覽"
                         + (f"；部分未支援：{pic.get('error')}）"
                            if pic.get("decode_partial") else "）"))
        else:
            lines.append(f"圖片：{pic['prop_name']} {pic.get('format')} "
                         f"解碼失敗（{pic.get('error')}，明標未繪）")
    pm = ctl.get("picture_mode") or {}
    if pm:
        lines.append(f"圖片模式：{pm.get('mode')}（{pm.get('confidence')}）")
        if pm.get("kind") == "image":
            lines.append(f"Stretch：{pm.get('stretch')}"
                         f"（prop 0x0a={pm.get('prop_0a')}）")
        elif pm.get("kind") == "pictureclip":
            lines.append(f"Rows={pm.get('rows')} Cols={pm.get('cols')} "
                         f"格 {pm.get('cell_width')}x{pm.get('cell_height')}px "
                         f"GraphicCell 目前格={pm.get('graphic_cell')}"
                         "（無儲存值預設，推定；runtime 不可見）")
        elif pm.get("kind") == "mhcarddeck":
            lines.append(
                f"CardBack：{pm.get('card_back_effective')} "
                f"{pm.get('card_back_name')}"
                + ("（缺省=預設 0）" if pm.get("card_back_default")
                   else "")
                + f"；牌面：{pm.get('face')}；真牌背圖集 "
                  "MHCARDS.DLL BITMAP 1 列4（同目錄有檔時繪出）")
        elif pm.get("kind") == "ssribbon":
            lines.append(f"AutoSize：{pm.get('autosize_name')}"
                         f"；GroupNumber={pm.get('group_number')}")
        elif pm.get("kind") == "picturebox":
            lines.append(f"AutoSize 候選（prop 0x23，推定）："
                         f"{pm.get('autosize_candidate')}；"
                         f"ScaleMode={pm.get('scale_mode')}")
            if pm.get("dragicon"):
                lines.append(f"DragIcon：{pm.get('dragicon_size')} "
                             "（預覽右下 inset 徽章繪出）")
        if pm.get("evidence"):
            lines.append(f"模式證據：{pm['evidence']}")
    for cand in ctl.get("runtime_captions") or []:
        _rt_val = cand.get("text") if cand.get("is_literal") \
            else cand.get("rhs")
        lines.append(
            f"runtime caption 指派：{_rt_val!r}"
            f"（{cand.get('tier')}／{cand.get('confidence')}，"
            f"目標 {cand.get('target')}，程序 {cand.get('proc')}；"
            f"設計 caption {cand.get('design_caption')!r} 分開標、"
            f"不覆蓋）")
    _m = ctl.get("menu")
    if _m:
        lines.append(f"選單階層：level={ctl.get('menu_level')} "
                     f"父選單={ctl.get('menu_parent')}")
        lines.append(f"選單狀態：Checked={_m.get('checked')} "
                     f"Enabled={_m.get('enabled')}"
                     f"（{_m.get('enabled_source')}） "
                     f"Visible={_m.get('visible')}"
                     f"（{_m.get('visible_source')}）")
        lines.append(f"分隔線={_m.get('separator')} "
                     f"子選單={_m.get('has_children')} "
                     f"Shortcut={_m.get('shortcut')}"
                     f"（code={_m.get('shortcut_code')}，推定表）")
        if _m.get("unknown_tail"):
            lines.append(f"選單未知尾段：{_m['unknown_tail']}（未解）")
    _v = ctl.get("vbx")
    if _v:
        lines.append(f"VBX 外觀：kind={_v.get('kind')}（{_v.get('approx_note')}）")
        if _v.get("color03"):
            lines.append(f"VBX 顏色 03：{_v['color03']}"
                         f"（{_v.get('color03_role')}）")
        if _v.get("grid_rows"):
            lines.append(f"Grid 列/欄（推定）：{_v['grid_rows']}x"
                         f"{_v['grid_cols']}")
        if _v.get("checked_candidate"):
            lines.append("SSOption 勾選候選：18 ff（推定）")
    if ctl.get("array_index") is not None:
        lines.append(f"控制項陣列實例：{ctl.get('name')}"
                     f"（array_index={ctl['array_index']}，逐實例幾何）")
    if ctl.get("font"):
        lines.append(f"字型：{ctl['font']}")
    # 第十四輪 C2：外觀屬性（證實/推定/未解分開標）
    _app = ctl.get("appearance") or {}
    if _app:
        _conf = _app.get("confidence") or {}
        for _field, _label in (("back_color", "BackColor"),
                               ("fore_color", "ForeColor"),
                               ("border_color", "BorderColor"),
                               ("fill_color", "FillColor"),
                               ("border_style", "BorderStyle"),
                               ("alignment", "Alignment"),
                               ("back_style", "BackStyle"),
                               ("enabled", "Enabled"),
                               ("visible", "Visible"),
                               ("default", "Default"),
                               ("cancel", "Cancel"),
                               ("value", "Value"),
                               ("tab_index", "TabIndex"),
                               ("scale_mode", "ScaleMode"),
                               ("tag", "Tag")):
            if _app.get(_field) is not None:
                lines.append(f"{_label}：{_app[_field]}"
                             f"（{_conf.get(_field, '推定')}）")
            elif _app.get(_field + "_default") is not None:
                lines.append(
                    f"{_label}：{_app[_field + '_default']}"
                    "（預設證實，設計預設未儲存）")
        _fd = _app.get("font")
        if _fd:
            _styles = [n for n in ("bold", "italic", "underline",
                                   "strikethrough") if _fd.get(n)]
            lines.append(
                f"字型詳細：{_fd['name']} {_fd['size']}pt "
                f"flag=0x{_fd['flag']:02x}"
                f"（樣式 {'/'.join(_styles) or 'regular'} "
                f"{_conf.get('font_style', '推定')}；"
                f"flag 高位元 {_fd['flag_high']} 為保留位元，"
                "不作樣式判讀）")
        for _f, _lab in (("enabled_source", "Enabled 來源"),
                         ("visible_source", "Visible 來源")):
            if _app.get(_f):
                lines.append(f"{_lab}：{_app[_f]}")
        if not _app.get("parse_ok"):
            lines.append(f"屬性串流循序解析未走完："
                         f"{_app.get('parse_error')}（已解析值降推定）")
    _gev = ctl.get("geometry_evidence") or {}
    if _gev:
        lines.append(f"幾何證據：{_gev.get('confidence')}"
                     f"（{_gev.get('basis')}）")
        _scan = _gev.get("scan") or {}
        if _scan.get("score") is not None:
            lines.append(
                f"幾何掃描：score {_scan['score']}"
                f" 次佳 {_scan.get('second_score')}"
                f" 邊距 {_scan.get('margin')}"
                f"（異值次佳 {_scan.get('second_distinct_score')}"
                f" 邊距 {_scan.get('margin_distinct')}）"
                f" 候選 {_scan.get('n_candidates')}")
    if ctl.get("z_index") is not None:
        lines.append(f"z-order：記錄序 #{ctl['z_index']}"
                     "（繪製序=記錄序，推定；無顯式 z 欄位）")
        _zev = ctl.get("zorder_evidence") or {}
        if _zev.get("container_frame"):
            lines.append(
                f"容器 Frame：{_zev['container_frame']}"
                f"（完全包含，記錄序在前="
                f"{_zev.get('container_record_before')}，推定）")
        if _zev.get("tab_index") is not None:
            lines.append(f"TabIndex：{_zev['tab_index']}"
                         "（循序解析；非 z-order 證據）")
    if ctl.get("index") is not None:
        lines.append(f"索引：{ctl['index']}")
    lines.append(f"所屬表單：{form.get('name')}"
                 f"（caption={form.get('caption')!r}）")
    return "\n".join(lines)


def _fp_picture_png(rgba, w, h, tw, th, mode="fit", src_rect=None):
    """RGBA → PNG bytes（純標準庫）。mode=fit 等比縮放至 tw×th 內；
    crop 左上裁切/補透明；stretch 直接縮放填滿；tile 原尺寸平鋪
    （第十四輪 A：平鋪繪製器，經典 VB 表單/PictureBox 無平鋪屬性，
    預覽不套用，僅供模式完整性與測試）。src_rect=(x,y,w,h) 先裁
    來源（PictureClip GraphicCell）。最近鄰。"""
    if src_rect:
        sx0, sy0, sw, sh = src_rect
        sw, sh = max(1, min(sw, w - sx0)), max(1, min(sh, h - sy0))
        cropped = bytearray(sw * sh * 4)
        for yy in range(sh):
            cropped[yy * sw * 4:(yy + 1) * sw * 4] = \
                rgba[((sy0 + yy) * w + sx0) * 4:
                     ((sy0 + yy) * w + sx0 + sw) * 4]
        rgba, w, h = bytes(cropped), sw, sh
    tw, th = max(1, int(tw)), max(1, int(th))
    if mode == "tile":
        out = bytearray(tw * th * 4)
        for ty in range(th):
            sy = ty % h
            for tx in range(tw):
                sx = tx % w
                out[(ty * tw + tx) * 4:(ty * tw + tx) * 4 + 4] = \
                    rgba[(sy * w + sx) * 4:(sy * w + sx) * 4 + 4]
    else:
        if mode == "fit":
            s = min(tw / w, th / h)
            dw, dh = max(1, round(w * s)), max(1, round(h * s))
        elif mode in ("crop", "center"):
            dw, dh = w, h
        else:                                # stretch
            dw, dh = tw, th
        out = bytearray(tw * th * 4)
        ox = (tw - dw) // 2 if mode in ("fit", "center") else 0
        oy = (th - dh) // 2 if mode in ("fit", "center") else 0
        for y in range(dh):
            ty = oy + y
            if not (0 <= ty < th):
                continue
            sy = min(h - 1, y * h // dh)
            for x in range(dw):
                tx = ox + x
                if not (0 <= tx < tw):
                    continue
                sx = min(w - 1, x * w // dw)
                out[(ty * tw + tx) * 4:(ty * tw + tx) * 4 + 4] = \
                    rgba[(sy * w + sx) * 4:(sy * w + sx) * 4 + 4]
    raw = b"".join(b"\x00" + bytes(out[y * tw * 4:(y + 1) * tw * 4])
                   for y in range(th))
    def chunk(tag, data):
        c = tag + data
        return struct.pack(">I", len(data)) + c + struct.pack(
            ">I", binascii.crc32(c) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", tw, th, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b""))


# ---------------------------------------------------------------------------
# GUI（tkinter/ttk）
# ---------------------------------------------------------------------------

def _import_tk():
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox, ttk
        return tk, ttk, filedialog, messagebox
    except Exception:
        return None, None, None, None


class Vb1GuiApp:
    def __init__(self, root, initial_exe=None):
        tk, ttk, filedialog, messagebox = _import_tk()
        self.tk, self.ttk = tk, ttk
        self.filedialog, self.messagebox = filedialog, messagebox
        self.root = root
        self.report = None
        self.exe_path = ""
        self._queue = queue.Queue()
        self._search_pos = {}   # text widget -> 下一次搜尋起點
        self._json_loaded = False

        root.title(f"VB1–VB4 16-bit 萬用解碼器 {GUI_VERSION}")
        root.geometry("1180x760")
        root.minsize(900, 560)

        self._setup_style()
        self._build_toolbar()
        self._build_searchbar()
        # 狀態列先 pack（side=bottom），避免主區域 expand 把它擠出視窗
        self._build_statusbar()
        self._build_main()

        self.set_status(f"就緒（{GUI_VERSION}）：請開啟 VB1–VB4 16-bit 程式（.exe；VB4 partial）。本工具只做靜態分析，不執行目標程式。")
        if initial_exe:
            self.set_exe(initial_exe)
        root.after(120, self._poll_queue)

    # -- 外觀 ------------------------------------------------------------
    def _setup_style(self):
        ttk = self.ttk
        style = ttk.Style(self.root)
        for theme in ("vista", "clam", "alt", "default"):
            try:
                style.theme_use(theme)
                break
            except Exception:
                continue
        # 繁中字型優先，找不到時系統自動替代
        self.font_ui = ("Microsoft JhengHei UI", 10)
        self.font_ui_bold = ("Microsoft JhengHei UI", 10, "bold")
        self.font_title = ("Microsoft JhengHei UI", 20, "bold")
        self.font_mono = ("Consolas", 10)
        style.configure(".", font=self.font_ui)
        style.configure("Treeview", font=self.font_ui, rowheight=22)
        style.configure("TNotebook.Tab", font=self.font_ui, padding=(14, 6))
        style.configure("Accent.TButton", font=self.font_ui_bold, padding=(16, 6))
        style.configure("Title.TLabel", font=self.font_title)
        style.configure("Hint.TLabel", foreground="#666666")

    def _build_toolbar(self):
        tk, ttk = self.tk, self.ttk
        bar = ttk.Frame(self.root, padding=(10, 8, 10, 2))
        bar.pack(side="top", fill="x")

        ttk.Label(bar, text="VB 程式：").grid(row=0, column=0, sticky="e")
        self.exe_var = tk.StringVar()
        ttk.Entry(bar, textvariable=self.exe_var).grid(
            row=0, column=1, sticky="ew", padx=(2, 6))
        ttk.Button(bar, text="開啟檔案…", command=self.on_open_exe).grid(
            row=0, column=2, padx=(0, 6))
        self.decode_btn = ttk.Button(
            bar, text="開始解碼", style="Accent.TButton",
            command=self.on_decode, state="disabled")
        self.decode_btn.grid(row=0, column=3, padx=(0, 6))
        self.export_btn = ttk.Button(
            bar, text="匯出報告…", command=self.on_export, state="disabled")
        self.export_btn.grid(row=0, column=4, padx=(0, 6))
        self.export_proj_btn = ttk.Button(
            bar, text="匯出專案…", command=self.on_export_project,
            state="disabled")
        self.export_proj_btn.grid(row=0, column=5)

        ttk.Label(bar, text="Runtime：").grid(row=1, column=0, sticky="e", pady=(6, 0))
        self.runtime_var = tk.StringVar()
        ttk.Entry(bar, textvariable=self.runtime_var).grid(
            row=1, column=1, sticky="ew", padx=(2, 6), pady=(6, 0))
        ttk.Button(bar, text="指定 runtime dll…",
                   command=self.on_open_runtime).grid(
            row=1, column=2, padx=(0, 6), pady=(6, 0))
        ttk.Label(bar, text="留空自動尋找 exe 同目錄對應 vbrun100/200/300/vb40016.dll",
                  style="Hint.TLabel").grid(
            row=1, column=3, columnspan=2, sticky="w", pady=(6, 0))
        bar.columnconfigure(1, weight=1)

    def _build_searchbar(self):
        tk, ttk = self.tk, self.ttk
        bar = ttk.Frame(self.root, padding=(10, 4, 10, 6))
        bar.pack(side="top", fill="x")
        ttk.Label(bar, text="搜尋目前分頁：").pack(side="left")
        self.search_var = tk.StringVar()
        entry = ttk.Entry(bar, textvariable=self.search_var, width=36)
        entry.pack(side="left", padx=(2, 6))
        entry.bind("<Return>", lambda _e: self.on_search())
        ttk.Button(bar, text="搜尋", command=self.on_search).pack(side="left")
        ttk.Button(bar, text="清除標記", command=self.on_clear_search).pack(
            side="left", padx=(6, 0))
        self.search_info = ttk.Label(bar, text="", style="Hint.TLabel")
        self.search_info.pack(side="left", padx=(10, 0))

    def _build_main(self):
        tk, ttk = self.tk, self.ttk
        paned = ttk.PanedWindow(self.root, orient="horizontal")
        paned.pack(side="top", fill="both", expand=True, padx=10, pady=(0, 6))

        # 左：模組/程序樹
        left = ttk.Frame(paned)
        ttk.Label(left, text="模組／程序", font=self.font_ui_bold).pack(
            anchor="w", pady=(0, 4))
        tree_frame = ttk.Frame(left)
        tree_frame.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(tree_frame, show="tree", selectmode="browse")
        tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical",
                                    command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        tree_scroll.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        self.tree.insert("", "end", text="（尚未解碼）")
        paned.add(left, weight=1)

        # 右：分頁籤
        right = ttk.Frame(paned)
        self.notebook = ttk.Notebook(right)
        self.notebook.pack(fill="both", expand=True)
        paned.add(right, weight=3)

        # 總覽分頁：完成度大字 + 元件進度條 + 文字報告
        overview_tab = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(overview_tab, text="總覽報告")
        head = ttk.Frame(overview_tab)
        head.pack(fill="x")
        ttk.Label(head, text="解碼器完成度", font=self.font_ui_bold).pack(side="left")
        self.percent_label = ttk.Label(head, text="—", style="Title.TLabel")
        self.percent_label.pack(side="left", padx=(12, 0))
        self.component_frame = ttk.Frame(overview_tab)
        self.component_frame.pack(fill="x", pady=(6, 8))
        self.overview_text = self._make_text(overview_tab)
        self._set_text(self.overview_text, overview_text(None))

        self.pseudo_text = self._add_text_tab("偽 Basic",
                                              "解碼後點選左側程序，這裡顯示還原的偽 Basic。")
        self.constants_text_w = self._add_text_tab("常數表", "尚未解碼。")
        self.forms_text_w = self._add_text_tab("表單/Declare", "尚未解碼。")
        self._build_preview_tab()

        # 符號表分頁：表格
        symbols_tab = ttk.Frame(self.notebook, padding=6)
        self.notebook.add(symbols_tab, text="符號表")
        cols = ("module", "name", "off", "hash", "flag")
        self.symbols_tree = ttk.Treeview(symbols_tab, columns=cols,
                                         show="headings")
        for col, title, width in (("module", "模組", 140), ("name", "符號名稱", 320),
                                  ("off", "偏移", 90), ("hash", "Hash", 90),
                                  ("flag", "Flag", 70)):
            self.symbols_tree.heading(col, text=title)
            self.symbols_tree.column(col, width=width, anchor="w")
        sym_scroll = ttk.Scrollbar(symbols_tab, orient="vertical",
                                   command=self.symbols_tree.yview)
        self.symbols_tree.configure(yscrollcommand=sym_scroll.set)
        self.symbols_tree.pack(side="left", fill="both", expand=True)
        sym_scroll.pack(side="right", fill="y")

        self.json_text = self._add_text_tab(
            "原始 JSON", "解碼後切換到此分頁載入完整 JSON 報告。")
        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_changed)

    def _add_text_tab(self, title, placeholder):
        frame = self.ttk.Frame(self.notebook, padding=6)
        self.notebook.add(frame, text=title)
        text = self._make_text(frame)
        self._set_text(text, placeholder)
        return text

    def _make_text(self, parent):
        tk, ttk = self.tk, self.ttk
        frame = ttk.Frame(parent)
        frame.pack(fill="both", expand=True)
        text = tk.Text(frame, wrap="none", font=self.font_mono, height=8,
                       undo=False, padx=8, pady=6)
        yscroll = ttk.Scrollbar(frame, orient="vertical", command=text.yview)
        xscroll = ttk.Scrollbar(frame, orient="horizontal", command=text.xview)
        text.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        text.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        xscroll.grid(row=1, column=0, sticky="ew")
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        text.tag_configure("search_hit", background="#ffe082")
        text.configure(state="disabled")
        return text

    def _build_statusbar(self):
        ttk = self.ttk
        bar = ttk.Frame(self.root, padding=(10, 2, 10, 8))
        bar.pack(side="bottom", fill="x")
        self.progress = ttk.Progressbar(bar, mode="indeterminate", length=180)
        self.progress.pack(side="right")
        self.status_label = ttk.Label(bar, text="")
        self.status_label.pack(side="left", fill="x", expand=True)
        # 第三十四輪 C：VB5/VB6 轉介網址複製（狀態列長網址
        # 不可選取，改按鈕複製到剪貼簿；無轉介時停用）
        self.referral_url = None
        self.referral_btn = ttk.Button(
            bar, text="複製 VB6 反編譯器網址",
            command=self._copy_referral_url, state="disabled")
        self.referral_btn.pack(side="right", padx=(8, 0))
        # 第三十五輪 C：直接開啟轉介網址（複製鈕保留）
        self.referral_open_btn = ttk.Button(
            bar, text="開啟 VB6 反編譯器網頁",
            command=self._open_referral_url, state="disabled")
        self.referral_open_btn.pack(side="right", padx=(8, 0))

    # -- 小工具 ----------------------------------------------------------
    def set_status(self, text):
        self.status_label.configure(text=text)

    def _copy_referral_url(self):
        if not self.referral_url:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.referral_url)
        self.set_status(f"已複製轉介網址：{self.referral_url}")

    def _open_referral_url(self):
        if not self.referral_url:
            return
        import webbrowser
        webbrowser.open(self.referral_url)
        self.set_status(f"已開啟轉介網頁：{self.referral_url}")

    def _set_text(self, widget, content):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", content)
        widget.configure(state="disabled")
        self._search_pos[widget] = "1.0"

    def set_exe(self, path):
        self.exe_path = path
        self.exe_var.set(path)
        ver, vb_runtime = core.detect_vb_version_file(path)
        runtime = find_runtime(path, ver)
        ver56, referral, referral_url = (None, None, None) \
            if ver else vb56_scan_for_path(path)
        self.referral_url = referral_url
        if hasattr(self, "referral_btn"):
            self.referral_btn.configure(
                state="normal" if referral_url else "disabled")
        if hasattr(self, "referral_open_btn"):
            self.referral_open_btn.configure(
                state="normal" if referral_url else "disabled")
        ver_text = f"VB{ver}（{vb_runtime}）" if ver else             ((f"VB{ver56}" if ver56 else "VB5/VB6")
             if referral else "非 VB1–VB4 16-bit")
        if runtime:
            self.runtime_var.set(runtime)
            self.set_status(f"已選擇 {os.path.basename(path)}（{ver_text}），"
                            f"自動找到 runtime：{os.path.basename(runtime)}")
        else:
            self.runtime_var.set("")
            need = core.VB_RUNTIME_FILES.get(ver, "vbrun100/200/300/vb40016.dll")
            self.set_status(f"已選擇 {os.path.basename(path)}（{ver_text}）；"
                            + (referral if referral else
                               f"同目錄找不到 {need}，可手動指定"
                               + ("（VB2/VB3 無 runtime token 層未解碼）。"
                                  if ver in (2, 3)
                                  else "或直接解碼（覆蓋率可能降低）。")))
        self.decode_btn.configure(state="normal")

    # -- 事件 ------------------------------------------------------------
    def on_open_exe(self):
        path = self.filedialog.askopenfilename(
            title="開啟 VB1–VB4 16-bit 程式（VB4 partial）",
            filetypes=[("VB 程式 (*.exe)", "*.exe"), ("所有檔案", "*.*")])
        if path:
            self.set_exe(path)

    def on_open_runtime(self):
        path = self.filedialog.askopenfilename(
            title="指定 vbrun100/200/300/vb40016.dll",
            filetypes=[("runtime dll", "*.dll"), ("所有檔案", "*.*")])
        if path:
            self.runtime_var.set(path)
            self.set_status(f"Runtime 已指定：{path}")

    def on_decode(self):
        exe = self.exe_var.get().strip()
        if not exe or not os.path.isfile(exe):
            self.messagebox.showwarning(
                "尚未選擇檔案", "請先按「開啟檔案…」選擇 VB1–VB4 16-bit 程式（.exe）。")
            return
        runtime = self.runtime_var.get().strip() or None
        if runtime and not os.path.isfile(runtime):
            self.messagebox.showwarning(
                "Runtime 不存在",
                f"指定的 runtime dll 不存在：\n{runtime}\n\n"
                "請重新指定，或清空欄位自動尋找。")
            return
        self.decode_btn.configure(state="disabled")
        self.export_btn.configure(state="disabled")
        self.export_proj_btn.configure(state="disabled")
        self.progress.start(12)
        self.set_status(f"解碼中：{os.path.basename(exe)} …（背景執行，介面不會卡住）")

        def worker():
            try:
                report = decode_file(exe, runtime)
                self._queue.put(("ok", exe, report))
            except Exception as exc:  # 核心例外轉友善訊息
                self._queue.put(("error", exe, exc))

        threading.Thread(target=worker, daemon=True).start()

    def _poll_queue(self):
        try:
            while True:
                kind, exe, payload = self._queue.get_nowait()
                self.progress.stop()
                self.decode_btn.configure(state="normal")
                if kind == "ok":
                    self._on_decode_done(exe, payload)
                else:
                    self.set_status("解碼失敗。")
                    self.messagebox.showerror(
                        "解碼失敗",
                        f"無法解碼「{os.path.basename(exe)}」。\n\n"
                        "可能原因：檔案不是 VB1–VB4 16-bit 程式、檔案損壞，"
                        "或不是 16-bit NE 格式。\n\n"
                        f"詳細錯誤：{payload}")
        except queue.Empty:
            pass
        self.root.after(120, self._poll_queue)

    def _on_decode_done(self, exe, report):
        self.report = report
        self._json_loaded = False
        if not is_supported_report(report):
            self.percent_label.configure(text="0%")
            self._render_components(report)
            self._set_text(self.overview_text, non_vb1_message(exe, report))
            self._set_text(self.pseudo_text,
                           "此檔案不是 VB1–VB4 16-bit 程式，沒有偽 Basic 可顯示。")
            self._set_text(self.constants_text_w,
                           "此檔案不是 VB1–VB4 16-bit 程式，沒有常數表。")
            self._set_text(self.forms_text_w,
                           "此檔案不是 VB1–VB4 16-bit 程式，沒有表單資訊。")
            self._set_text(self.json_text, json.dumps(report, ensure_ascii=False,
                                                      indent=1))
            self._json_loaded = True
            self._fill_tree(report)
            self._fill_symbols(report)
            self._fill_preview(report, exe)
            self.export_btn.configure(state="disabled")
            self.export_proj_btn.configure(state="disabled")
            self.set_status("完成：此檔案不是 VB1–VB4 16-bit 程式（完成度 0%）。")
            self.messagebox.showinfo("不是 VB1–VB4 16-bit 程式",
                                     non_vb1_message(exe, report))
            return

        percent = (report.get("completion") or {}).get("percent", 0)
        self.percent_label.configure(text=f"{percent:.1f}%")
        self._render_components(report)
        self._set_text(self.overview_text, overview_text(report))
        self._set_text(self.constants_text_w, constants_text(report))
        self._set_text(self.forms_text_w, forms_text(report))
        self._set_text(self.pseudo_text,
                       "請點選左側模組下的程序，這裡顯示還原的偽 Basic。")
        self._set_text(self.json_text, "切換到此分頁時載入完整 JSON 報告…")
        self._fill_tree(report)
        self._fill_symbols(report)
        self._fill_preview(report, exe)
        self.export_btn.configure(state="normal")
        self.export_proj_btn.configure(state="normal")
        totals = report.get("totals") or {}
        ver = report_vb_version(report)
        self.set_status(
            f"解碼完成：{os.path.basename(exe)}（VB{ver}）　"
            f"完成度 {percent:.1f}%　"
            f"程序 {totals.get('procs', 0)}　token {totals.get('tokens', 0):,}　"
            f"失步 {totals.get('desyncs', 0)}")

    def _render_components(self, report):
        ttk = self.ttk
        for child in self.component_frame.winfo_children():
            child.destroy()
        rows = completion_rows(report)
        if not rows:
            ttk.Label(self.component_frame, text="（無元件覆蓋率資料）",
                      style="Hint.TLabel").pack(anchor="w")
            return
        for i, (name, weight, value) in enumerate(rows):
            ttk.Label(self.component_frame,
                      text=f"{name}（權重 {weight * 100:.0f}%）",
                      width=24).grid(row=i, column=0, sticky="e", pady=1)
            bar = ttk.Progressbar(self.component_frame, maximum=100,
                                  value=value * 100, length=320)
            bar.grid(row=i, column=1, sticky="ew", padx=(6, 8), pady=1)
            ttk.Label(self.component_frame,
                      text=f"{value * 100:.1f}%", width=8).grid(
                row=i, column=2, sticky="w", pady=1)
        self.component_frame.columnconfigure(1, weight=1)

    def _fill_tree(self, report):
        self.tree.delete(*self.tree.get_children())
        modules = (report or {}).get("modules") or []
        if not modules:
            self.tree.insert("", "end", text="（無 VB 模組）")
            return
        for mi, mod in enumerate(modules):
            parent = self.tree.insert(
                "", "end", text=module_display_name(mod, mi), open=True,
                values=(mi, ""))
            procs = mod.get("procs") or []
            for proc in procs:
                name = proc_display_name(proc)
                self.tree.insert(parent, "end", text=name,
                                 values=(mi, name))
            if not procs:
                # 無程序切分的模組（如 VB4 表單模組）：以
                # pseudo_basic 鍵建節點供點選
                for name in (mod.get("pseudo_basic") or {}):
                    self.tree.insert(parent, "end", text=name,
                                     values=(mi, name))

    # -- 表單預覽分頁 ------------------------------------------------------
    def _build_preview_tab(self):
        tk, ttk = self.tk, self.ttk
        self.preview_forms = []
        self.preview_current = None
        self.preview_fit = True
        self.preview_clean = True   # 第十七輪：乾淨 runtime 外觀
        tab = ttk.Frame(self.notebook, padding=6)
        self.notebook.add(tab, text="表單預覽")
        paned = ttk.PanedWindow(tab, orient="horizontal")
        paned.pack(fill="both", expand=True)
        self._preview_paned = paned
        tab.bind("<Configure>", self._preview_sash_once)

        left = ttk.Frame(paned)
        ttk.Label(left, text="表單清單", font=self.font_ui_bold).pack(
            anchor="w", pady=(0, 4))
        self.preview_list = tk.Listbox(left, font=self.font_ui,
                                       exportselection=False, width=26)
        self.preview_list.pack(fill="both", expand=True)
        self.preview_list.bind("<<ListboxSelect>>",
                               lambda _e: self._on_preview_select())
        self.preview_info = ttk.Label(left, text="尚未解碼。",
                                      style="Hint.TLabel", wraplength=190,
                                      justify="left")
        self.preview_info.pack(anchor="w", pady=(6, 0))
        paned.add(left, weight=1)

        center = ttk.Frame(paned)
        bar = ttk.Frame(center)
        bar.pack(fill="x", pady=(0, 4))
        ttk.Label(bar, text=f"預覽 {GUI_VERSION}",
                  font=self.font_ui_bold).pack(side="left")
        self.preview_clean_btn = ttk.Button(
            bar, text="除錯標記", command=self._toggle_preview_clean)
        self.preview_clean_btn.pack(side="right", padx=(6, 0))
        ttk.Button(bar, text="縮放適應",
                   command=lambda: self._set_preview_fit(True)).pack(
            side="right")
        ttk.Button(bar, text="實際大小",
                   command=lambda: self._set_preview_fit(False)).pack(
            side="right", padx=(0, 6))
        canvas_frame = ttk.Frame(center)
        canvas_frame.pack(fill="both", expand=True)
        self.preview_canvas = tk.Canvas(canvas_frame, background="#808080",
                                        highlightthickness=0)
        yscroll = ttk.Scrollbar(canvas_frame, orient="vertical",
                                command=self.preview_canvas.yview)
        xscroll = ttk.Scrollbar(canvas_frame, orient="horizontal",
                                command=self.preview_canvas.xview)
        self.preview_canvas.configure(yscrollcommand=yscroll.set,
                                      xscrollcommand=xscroll.set)
        self.preview_canvas.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        xscroll.grid(row=1, column=0, sticky="ew")
        canvas_frame.rowconfigure(0, weight=1)
        canvas_frame.columnconfigure(0, weight=1)
        self.preview_canvas.bind("<Configure>",
                                 lambda _e: self._draw_preview())
        paned.add(center, weight=7)

        right = ttk.Frame(paned)
        ttk.Label(right, text="缺漏/非視覺控制項",
                  font=self.font_ui_bold).pack(anchor="w", pady=(0, 4))
        missing_frame = ttk.Frame(right)
        missing_frame.pack(fill="both", expand=True)
        self.preview_missing = tk.Listbox(missing_frame, font=self.font_ui,
                                          exportselection=False, width=30)
        missing_x = ttk.Scrollbar(missing_frame, orient="horizontal",
                                  command=self.preview_missing.xview)
        self.preview_missing.configure(xscrollcommand=missing_x.set)
        self.preview_missing.grid(row=0, column=0, sticky="nsew")
        missing_x.grid(row=1, column=0, sticky="ew")
        missing_frame.rowconfigure(0, weight=1)
        missing_frame.columnconfigure(0, weight=1)
        self.preview_missing.bind("<<ListboxSelect>>",
                                  lambda _e: self._on_missing_select())
        ttk.Label(right, text="控制項屬性", font=self.font_ui_bold).pack(
            anchor="w", pady=(8, 4))
        self.preview_prop = tk.Text(right, font=self.font_ui, height=9,
                                    width=30, wrap="word")
        self.preview_prop.pack(fill="x")
        self._set_text(self.preview_prop,
                       "點選畫布上的控制項或左側缺漏清單，"
                       "這裡顯示名稱/類別/座標/caption（推定明標）。")
        paned.add(right, weight=2)

    def _set_preview_fit(self, fit):
        self.preview_fit = fit
        self._draw_preview()

    def _preview_sash_once(self, _event=None):
        # 預覽窗格佔最大比例（表單清單/屬性欄收窄）
        if getattr(self, "_preview_sash_done", False):
            return
        paned = getattr(self, "_preview_paned", None)
        if paned is None or paned.winfo_width() < 600:
            return
        self._preview_sash_done = True
        w = paned.winfo_width()
        try:
            paned.sashpos(0, int(w * 0.17))
            paned.sashpos(1, int(w * 0.82))
        except Exception:
            pass

    def _toggle_preview_clean(self):
        self.preview_clean = not getattr(self, "preview_clean", True)
        self.preview_clean_btn.configure(
            text="乾淨外觀" if not self.preview_clean else "除錯標記")
        self._draw_preview()

    def _fill_preview(self, report, exe):
        try:
            self.preview_forms = form_preview_data(report, exe)
        except Exception as exc:
            self.preview_forms = []
            self.preview_info.configure(text=f"表單預覽解析失敗：{exc}")
        self.preview_list.delete(0, "end")
        for form in self.preview_forms:
            drawn = sum(1 for c in form["controls"] if c.get("geometry"))
            self.preview_list.insert(
                "end", f"{form['name']}（{drawn}/{len(form['controls'])}）")
        if self.preview_forms:
            forms_n, geom_n, total, drawable = form_preview_summary(
                self.preview_forms)
            self.preview_info.configure(
                text=f"表單 {forms_n} 張（有幾何 {geom_n}）\n"
                     f"控制項 {total} 個，有座標 {drawable} 個\n"
                     "座標單位 twips（15=1px），類別/幾何為推定。")
            _sel = 0
            for _want in ("MainForm", "Form1", "frmMain", "Main"):
                _hit = [i for i, f in enumerate(self.preview_forms)
                        if f["name"] == _want and f.get("geometry")]
                if _hit:
                    _sel = _hit[0]
                    break
            self.preview_list.selection_set(_sel)
            self.preview_list.see(_sel)
            self._on_preview_select()
        else:
            self.preview_current = None
            self.preview_info.configure(text="此檔案沒有可預覽的表單。")
            self.preview_missing.delete(0, "end")
            self._draw_preview()

    def _on_preview_select(self):
        selection = self.preview_list.curselection()
        if not selection or not self.preview_forms:
            return
        self.preview_current = self.preview_forms[selection[0]]
        self._preview_menu_open = None
        form = self.preview_current
        self.preview_missing.delete(0, "end")
        self._preview_missing_ctls = []
        for ctl in form["controls"]:
            if not ctl.get("geometry"):
                self._preview_missing_ctls.append(ctl)
                label = ctl["name"]
                if ctl.get("caption"):
                    label += f"「{ctl['caption']}」"
                self.preview_missing.insert(
                    "end", f"{label}：{ctl.get('missing') or '幾何缺漏'}")
        self._set_text(
            self.preview_prop,
            f"表單 {form['name']}（caption={form.get('caption')!r}）\n"
            f"幾何（twips，推定）：{form.get('geometry')}\n"
            f"來源：{form.get('source')}\n"
            "點選控制項看屬性。")
        self._draw_preview()

    def _on_missing_select(self):
        selection = self.preview_missing.curselection()
        if not selection or not self.preview_current:
            return
        ctl = self._preview_missing_ctls[selection[0]]
        self._set_text(self.preview_prop,
                       control_property_text(self.preview_current, ctl))

    def _pick_family(self, candidates):
        """依 tkinter 可用字族選第一個存在的（快取）；全無回首選。"""
        fams = getattr(self, "_font_families", None)
        if fams is None:
            try:
                from tkinter import font as _tkfont
                fams = set(_tkfont.families())
            except Exception:
                fams = set()
            self._font_families = fams
        for cand in candidates:
            if cand in fams:
                return cand
        return candidates[0]

    def _preview_font(self, app, scale, label=""):
        """第十七輪 C：字型 px 換算。VB size(pt)*20=twips，
        *scale=canvas px；tkinter 負數=像素（正數=point 會再
        放大 dpi/72 倍，是舊版文字換行裁切根因）。無解析字型
        用 VB 預設 MS Sans Serif 8.25pt 同公式隨 scale。"""
        _fd = (app or {}).get("font") or \
            (app or {}).get("font_default")
        # 第十九輪 A 字型度量校準：AutoSize Label 儲存寬度中位
        # 為 Arial(Liberation) 文字寬 1.16 倍、DejaVu Sans
        # 1.04 倍（534 例），MS Sans Serif 度量較 Arial 寬；
        # 依可用字族選度量接近者（MS Sans Serif/Tahoma 優先，
        # Linux 退 Arial 度量 Liberation Sans；DejaVu 雖度量
        # 最接近但 OptionButton 等含方框寬度會裁字，列最後）。
        _sans = self._pick_family(
            ("MS Sans Serif", "Tahoma", "Arial",
             "Liberation Sans", "DejaVu Sans"))
        _fam, _size, _style = _sans, 8.25, ""
        if _fd:
            _low = (_fd.get("name") or "").lower()
            # 第二十一輪字族度量：依解析字型名（證實）選度量接近的
            # 字族（替代為推定）。126 支普查：Helv 608、Chicago 44、
            # System 61、Wingdings/Dingbats 20、Impact 3、MS Serif/
            # Tms Rmn 23、Monotype Corsiva 11 等舊對映全落 sans，
            # 窄字族（Impact/narrow）與襯線/符號字寬度差異造成溢出
            # 或誤裁；逐類對映如下，無對應字族時退回既有 sans。
            if "narrow" in _low or "condensed" in _low or \
                    "impact" in _low:
                _fam = self._pick_family(
                    ("Arial Narrow", "Liberation Sans Narrow",
                     "Impact", "Arial", "Liberation Sans"))
            elif "wingding" in _low or "dingbat" in _low or \
                    "symbol" in _low:
                _fam = self._pick_family(
                    ("Wingdings", "DejaVu Sans"))
            elif "minstrel" in _low or "americo" in _low or \
                    "wet paint" in _low or "wedgie" in _low or \
                    "kaplan" in _low or "outline" in _low:
                # 第二十二輪 B：裝飾展示字族（126 支普查各 2-3 例，
                # 舊對映落 sans 窄估），以襯線粗體度量近似（推定）
                _fam = self._pick_family(
                    ("DejaVu Serif", "Liberation Serif",
                     "Times New Roman"))
            elif "corsiva" in _low or "script" in _low or \
                    "chancery" in _low:
                _fam = self._pick_family(
                    ("Monotype Corsiva", "URW Chancery L",
                     "DejaVu Serif"))
            elif "serif" in _low and "sans" not in _low \
                    or "times" in _low or "roman" in _low \
                    or "tms rmn" in _low or "cg times" in _low:
                _fam = self._pick_family(
                    ("Times New Roman", "Liberation Serif",
                     "DejaVu Serif"))
            elif "courier" in _low or "fixedsys" in _low or \
                    "terminal" in _low or "modern" in _low:
                _fam = self._pick_family(
                    ("Courier New", "Liberation Mono",
                     "DejaVu Sans Mono"))
            elif "helv" in _low or "arial" in _low or \
                    "chicago" in _low or "gillsans" in _low or \
                    "gill sans" in _low:
                # Helv=Helvetica 別名，度量同 Arial 系（推定）
                _fam = self._pick_family(
                    ("Arial", "Liberation Sans", "DejaVu Sans"))
            elif "system" in _low or "small fonts" in _low:
                _fam = self._pick_family(
                    ("MS Sans Serif", "Tahoma", "Arial",
                     "Liberation Sans"))
            _size = _fd.get("size") or 8.25
            _style = " ".join(
                n for n in ("bold", "italic", "underline",
                            "overstrike")
                if _fd.get(n if n != "overstrike"
                           else "strikethrough"))
        if any(ord(ch) > 127 for ch in (label or "")):
            _fam = self._pick_family(
                ("Microsoft JhengHei UI", "Noto Sans CJK TC",
                 "DejaVu Sans"))
        _px = max(7, min(64, int(round(_size * 20 * scale))))
        return ((_fam, -_px, _style) if _style else (_fam, -_px))

    def _text_measure(self, font, text):
        try:
            from tkinter import font as _tkfont
            cache = getattr(self, "_font_cache", None)
            if cache is None:
                cache = self._font_cache = {}
            f = cache.get(font)
            if f is None:
                f = cache[font] = _tkfont.Font(font=font)
            return f.measure(text), f.metrics("linespace")
        except Exception:
            return len(text) * 6, 13

    def _clip_single(self, text, font, width):
        """單行置中裁切（按鈕語意）：超寬截字不換行、不加省略號。
        第二十二輪 B：width<=4 舊版回全字串，窄 CheckBox
        （255 twips 僅容方框，BioBase 82 例）caption 全溢出
        框外；runtime 為裁切，改回空字串。"""
        if not text:
            return ""
        if width <= 4:
            return ""
        if self._text_measure(font, text)[0] <= width:
            return text
        lo, hi = 0, len(text)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self._text_measure(font, text[:mid])[0] <= width:
                lo = mid
            else:
                hi = mid - 1
        return text[:lo]

    def _wrap_clip(self, text, font, width, max_h):
        """Label 換行+垂直裁切：字詞換行（VB Label 語意，
        第十九輪 A 由逐字改字詞，長字才逐字斷），超高截斷。"""
        if not text:
            return ""
        _w, line_h = self._text_measure(font, "Ag")
        max_lines = max(1, int(max_h // max(line_h, 1)))
        lines = []
        for para in str(text).split("\n"):
            cur = ""
            for word in para.split(" "):
                trial = (cur + " " + word) if cur else word
                if cur and self._text_measure(
                        font, trial)[0] > width:
                    lines.append(cur)
                    cur = word
                    while cur and self._text_measure(
                            font, cur)[0] > width:
                        # 單字超寬：逐字斷到合寬
                        cut = len(cur)
                        while cut > 1 and self._text_measure(
                                font, cur[:cut])[0] > width:
                            cut -= 1
                        lines.append(cur[:cut])
                        cur = cur[cut:]
                    if len(lines) >= max_lines:
                        return "\n".join(lines[:max_lines])
                else:
                    cur = trial
            lines.append(cur)
            if len(lines) >= max_lines:
                break
        return "\n".join(lines[:max_lines])

    def _draw_preview(self):
        canvas = getattr(self, "preview_canvas", None)
        if canvas is None:
            return
        canvas.delete("all")
        self._preview_images = []   # PhotoImage 參照保留
        form = getattr(self, "preview_current", None)
        if not form:
            canvas.create_text(20, 20, anchor="nw", fill="white",
                               font=self.font_ui,
                               text="尚未解碼，或此檔案沒有表單。")
            return
        geom = form.get("geometry")
        if not geom:
            canvas.create_text(
                20, 20, anchor="nw", fill="white", font=self.font_ui,
                text=f"表單 {form['name']} 幾何缺漏，無法照座標繪製；"
                     "控制項見右側缺漏清單。")
            return
        _fl, _ft, form_w, form_h = geom
        cw = max(canvas.winfo_width(), 200)
        ch = max(canvas.winfo_height(), 200)
        clean = getattr(self, "preview_clean", True)
        title_h = 18
        menus = [c for c in form["controls"] if c.get("menu")]
        menu_h = 18 if any((c.get("menu_level") or 0) == 0
                           and (c.get("menu") or {}).get("visible")
                           is not False for c in menus) else 0
        if self.preview_fit:
            scale = min((cw - 32) / max(form_w, 1),
                        (ch - 56 - title_h - menu_h) / max(form_h, 1))
        else:
            scale = 1.0 / 15.0  # 實際大小：15 twips = 1 px
        ox, oy = 16, 16 + title_h
        win_w, win_h = form_w * scale, form_h * scale
        _fapp = form.get("appearance") or {}
        client_y = oy + menu_h
        _cap = form.get("caption")
        if _cap is None:
            title_text = f"{form['name']}（caption 未儲存）"
        elif _cap == "":
            title_text = f"（空 caption）（{form['name']}）"
        elif _cap == form["name"]:
            title_text = _cap
        else:
            title_text = f"{_cap}（{form['name']}）"

        def draw_chrome():
            # Win3.1 原生層：灰框、深藍標題置中、白底選單列
            # 外框只畫邊條，不填滿（填滿會蓋掉已繪控制項）
            for _r in ((ox - 3, oy - title_h - 3, ox, client_y + win_h + 3),
                       (ox + win_w, oy - title_h - 3, ox + win_w + 3,
                        client_y + win_h + 3),
                       (ox - 3, oy - title_h - 3, ox + win_w + 3,
                        oy - title_h),
                       (ox - 3, client_y + win_h, ox + win_w + 3,
                        client_y + win_h + 3)):
                canvas.create_rectangle(*_r, fill="#c0c0c0",
                                        outline="")
            canvas.create_rectangle(ox - 3, oy - title_h - 3,
                                    ox + win_w + 3,
                                    client_y + win_h + 3,
                                    fill="", outline="black")
            canvas.create_rectangle(ox, oy - title_h, ox + win_w, oy,
                                    fill="#000080", outline="")
            # 控制選單框 + 最小/最大三角鈕（Win3.1，無 X 關閉鈕）
            canvas.create_rectangle(ox, oy - title_h, ox + 18, oy,
                                    fill="#c0c0c0", outline="black")
            canvas.create_line(ox + 4, oy - title_h / 2,
                               ox + 14, oy - title_h / 2,
                               fill="black", width=2)
            for _k, _up in ((1, False), (0, True)):
                _bx = ox + win_w - 18 * (_k + 1)
                canvas.create_rectangle(_bx, oy - title_h,
                                        _bx + 18, oy,
                                        fill="#c0c0c0", outline="black")
                _cx, _cy = _bx + 9, oy - title_h / 2
                if _up:
                    canvas.create_polygon(_cx - 4, _cy + 3, _cx + 4,
                                          _cy + 3, _cx, _cy - 4,
                                          fill="black")
                else:
                    canvas.create_polygon(_cx - 4, _cy - 3, _cx + 4,
                                          _cy - 3, _cx, _cy + 4,
                                          fill="black")
            _tf = ("Microsoft JhengHei UI", -11, "bold") \
                if any(ord(c) > 127 for c in title_text) \
                else ("Arial", -11, "bold")
            canvas.create_text(ox + win_w / 2, oy - title_h / 2,
                               anchor="center", fill="white",
                               font=_tf, text=title_text)
            if menu_h:
                canvas.create_rectangle(ox, oy, ox + win_w,
                                        oy + menu_h, fill="white",
                                        outline="")
                canvas.create_line(ox, oy + menu_h, ox + win_w,
                                   oy + menu_h, fill="black")
                mx = ox + 6
                for ctl in menus:
                    if (ctl.get("menu_level") or 0) != 0:
                        continue
                    if (ctl.get("menu") or {}).get(
                            "visible") is False:
                        continue
                    m = ctl["menu"]
                    # 第三十輪 D：空/缺 caption 選單列不以控制項
                    # 名稱冒充（bogusmenu 等假文字）；clean 繪
                    # 空白，除錯模式才以名稱標示。
                    text, _under = self._mnemonic(
                        m.get("caption") or
                        ("" if clean else ctl["name"]))
                    tag = f"menu_{id(ctl)}"
                    fill = "#808080" if m.get("enabled") is False \
                        else "black"
                    _mf = ("Microsoft JhengHei UI", -11) \
                        if any(ord(c) > 127 for c in text) \
                        else ("Arial", -11)
                    item = canvas.create_text(
                        mx, oy + menu_h / 2, anchor="w", text=text,
                        font=_mf, fill=fill, tags=tag,
                        underline=_under if _under is not None
                        else -1)
                    bbox = canvas.bbox(item) or (mx, oy, mx + 8, oy)
                    if not text:
                        bbox = (mx, oy, mx + 8, oy)
                    canvas.tag_bind(
                        tag, "<Button-1>",
                        lambda _e, c=ctl: self._on_menu_click(c))
                    if getattr(self, "_preview_menu_open",
                               None) is ctl:
                        canvas.create_rectangle(
                            bbox[0] - 4, oy + 1, bbox[2] + 4,
                            oy + menu_h - 1, fill="#000080",
                            outline="", tags=tag)
                        canvas.tag_raise(item)
                        canvas.itemconfigure(item, fill="white")
                        self._menu_dropdown_x = bbox[0] - 4
                    mx = bbox[2] + 14

        canvas.create_rectangle(
            ox, client_y, ox + win_w, client_y + win_h,
            fill=_fapp.get("back_color")
            or _fapp.get("back_color_default") or "#c0c0c0",
            outline="")
        # 表單 Picture 背景（左上裁切，無平鋪）與 Icon
        for pic in form.get("pictures") or []:
            if pic.get("prop") == 0x21 and pic.get("payload"):
                self._draw_picture(canvas, pic, ox, client_y,
                                   ox + win_w, client_y + win_h,
                                   "crop", "form_picture")
        max_x, max_y = ox + win_w, client_y + win_h
        _staging = _hidden = 0
        # 第二十輪 B：Visible=False 容器子孫跟隨隱藏（runtime
        # 行為；舊版只隱藏本體，FontMonster 隱藏頁/FS picHidden
        # 子項全疊繪，285 個子孫涉及 1,128 對假重疊）。祖先鏈
        # 以 parent_pos 為準（form_preview_data 已重建）。
        _ctls = form["controls"]
        _hidden_anc = set()
        _disabled_anc = set()
        for _i, _c in enumerate(_ctls):
            _p = _c.get("parent_pos")
            _seen = set()
            while _p is not None and 0 <= _p < len(_ctls) \
                    and _p not in _seen:
                _seen.add(_p)
                _pa = _ctls[_p].get("appearance") or {}
                if _pa.get("visible") is False:
                    _hidden_anc.add(_i)
                if _pa.get("enabled") is False:
                    _disabled_anc.add(_i)
                _p = _ctls[_p].get("parent_pos")
        self._preview_disabled_anc = {
            id(_ctls[_i]) for _i in _disabled_anc}
        for _ci, ctl in enumerate(form["controls"]):
            if not ctl.get("geometry"):
                continue
            _app = ctl.get("appearance") or {}
            if clean and (_app.get("visible") is False
                          or _ci in _hidden_anc):
                _hidden += 1
                continue
            if clean and ctl.get("outside_form_full"):
                _staging += 1
                continue
            self._draw_control(canvas, ctl, ox, client_y, scale)
            if not clean:
                _ag = ctl.get("geometry_abs") or ctl["geometry"]
                max_x = max(max_x, ox + (_ag[0] + _ag[2]) * scale)
                max_y = max(max_y,
                            client_y + (_ag[1] + _ag[3]) * scale)
        if clean:
            # 表單 client 裁切：遮罩窗外溢出（runtime 行為）
            _bg = "#808080"
            # 第三十五輪 D：遮罩範圍加大（錨定救援之巨大
            # Frame 高 19995 twips 溢出舊 max_y+60 遮罩外）
            _mx = max(max_x, ox + win_w) + 4000
            _my = max(max_y, client_y + win_h) + 4000
            canvas.create_rectangle(0, 0, ox - 3, _my,
                                    fill=_bg, outline="")
            canvas.create_rectangle(ox + win_w + 3, 0, _mx, _my,
                                    fill=_bg, outline="")
            canvas.create_rectangle(0, client_y + win_h + 3,
                                    _mx, _my,
                                    fill=_bg, outline="")
            canvas.create_rectangle(0, 0, _mx,
                                    oy - title_h - 3,
                                    fill=_bg, outline="")
        draw_chrome()
        # 第三十四輪 E：ControlBox=False 已存證實（prop40=0）
        # 或 BorderStyle=0 已存證實時，標題列無系統選單圖示，
        # 不繪 Icon（舊版一律繪製，63/213 例誤繪）。
        _icon_off = bool(
            (_fapp.get("control_box") is False
             and (_fapp.get("confidence") or {}).get(
                 "control_box") == "證實")
            or (_fapp.get("border_style") == 0
                and (_fapp.get("confidence") or {}).get(
                    "border_style") == "證實"))
        for pic in form.get("pictures") or []:
            if pic.get("prop") == 0x23 and pic.get("payload") \
                    and not _icon_off:
                self._draw_picture(canvas, pic, ox + 2,
                                   oy - title_h + 2, ox + 16,
                                   oy - 2, "fit", "form_icon")
        if menu_h and getattr(self, "_preview_menu_open", None):
            self._draw_menu_dropdown(canvas, form, menus, ox,
                                     oy + menu_h)
        _notes = []
        if clean and _staging:
            _notes.append(f"表單外停放 {_staging} 個"
                          "（runtime 裁切，除錯模式可看）")
        if clean and _hidden:
            _notes.append(f"Visible=False {_hidden} 個已隱藏")
        if _notes:
            canvas.create_text(ox, client_y + win_h + 14,
                               anchor="nw", fill="white",
                               font=("Microsoft JhengHei UI", -11),
                               text="；".join(_notes))
            max_y += 22
        canvas.configure(scrollregion=(0, 0, max_x + 24, max_y + 24))


    def _on_menu_click(self, ctl):
        self._preview_menu_open = None if \
            getattr(self, "_preview_menu_open", None) is ctl else ctl
        if self.preview_current:
            self._set_text(self.preview_prop, control_property_text(
                self.preview_current, ctl))
        self._draw_preview()

    @staticmethod
    def _mnemonic(text):
        """第二十六輪 C：VB 選單 &X 快捷鍵字元。回 (顯示文字,
        底線索引或 None)；&& 為字面 &。舊版直接刪 & 不畫底線，
        92 支選單 1,786 例含 mnemonic。"""
        out, under, i = [], None, 0
        text = text or ""
        while i < len(text):
            if text[i] == "&" and i + 1 < len(text):
                if text[i + 1] == "&":
                    out.append("&")
                    i += 2
                    continue
                if under is None:
                    under = len(out)
                out.append(text[i + 1])
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out), under

    def _draw_menu_dropdown(self, canvas, form, menus, ox, top_y):
        """展開的下拉選單（子階層縮排；勾選/快捷鍵/分隔線/
        子選單箭頭/停用灰字。近似外觀，狀態來源見屬性欄）。"""
        open_ctl = self._preview_menu_open
        try:
            start = menus.index(open_ctl)
        except ValueError:
            return
        rows = []
        for ctl in menus[start + 1:]:
            if (ctl.get("menu_level") or 0) == 0:
                break
            if (ctl.get("menu") or {}).get("visible") is False:
                continue  # Visible=False 下拉項不繪（屬性欄明標）
            rows.append(ctl)
        if not rows:
            return
        row_h = 18
        # 第二十六輪 C：下拉寬度依最長 caption+shortcut 度量
        # （舊版固定 250px，長 caption 與 shortcut 重疊/裁切）
        _dfont = ("Arial", -11)
        width = 160
        for _c in rows:
            _m = _c["menu"]
            _t, _u = self._mnemonic(
                _m.get("caption") or
                ("" if getattr(self, "preview_clean", True)
                 else _c["name"]))
            _w = self._text_measure(_dfont, _t)[0] + 44
            if _m.get("shortcut"):
                _w += self._text_measure(
                    _dfont, _m["shortcut"])[0] + 24
            width = max(width, min(_w, 520))
        x0 = getattr(self, "_menu_dropdown_x", ox + 2)
        x1, y1 = x0 + width, top_y + row_h * len(rows) + 4
        canvas.create_rectangle(x0 + 3, top_y + 3, x1 + 3, y1 + 3,
                                fill="#808080", outline="")
        canvas.create_rectangle(x0, top_y, x1, y1, fill="white",
                                outline="black")
        font = ("Arial", -11)
        for k, ctl in enumerate(rows):
            m = ctl["menu"]
            ry = top_y + 2 + k * row_h
            tag = f"menuitem_{id(ctl)}"
            if m.get("separator"):
                canvas.create_line(x0 + 4, ry + row_h / 2,
                                   x1 - 4, ry + row_h / 2,
                                   fill="#808080", tags=tag)
                canvas.create_line(x0 + 4, ry + row_h / 2 + 1,
                                   x1 - 4, ry + row_h / 2 + 1,
                                   fill="white", tags=tag)
            else:
                indent = ((ctl.get("menu_level") or 1) - 1) * 14
                fill = "#808080" if m.get("enabled") is False \
                    else "black"
                if m.get("checked"):
                    canvas.create_text(x0 + 8 + indent,
                                       ry + row_h / 2, text="✓",
                                       font=font, fill=fill, tags=tag)
                text, _under = self._mnemonic(
                    m.get("caption") or
                    ("" if getattr(self, "preview_clean", True)
                     else ctl["name"]))
                canvas.create_text(
                    x0 + 22 + indent, ry + row_h / 2, anchor="w",
                    text=text, font=font, fill=fill, tags=tag,
                    underline=_under if _under is not None else -1)
                if m.get("shortcut"):
                    canvas.create_text(x1 - 22, ry + row_h / 2,
                                       anchor="e",
                                       text=m["shortcut"], font=font,
                                       fill=fill, tags=tag)
                if m.get("has_children"):
                    canvas.create_text(x1 - 8, ry + row_h / 2,
                                       text="▶", font=font,
                                       fill=fill, tags=tag)
            canvas.tag_bind(
                tag, "<Button-1>",
                lambda _e, c=ctl: self._on_control_click(c))

    def _draw_picture(self, canvas, pic, x0, y0, x1, y1, mode, tag,
                      src_rect=None):
        """解碼圖片 span 並繪入矩形；失敗回 False（呼叫端明標）。"""
        if not pic.get("payload"):
            return False
        w, h, rgba, _fmt, err = _fp_decode_picture(pic["payload"])
        if not rgba:  # WMF 部分未支援仍繪已解部分（屬性欄明標）
            return False
        tw, th = max(1, round(x1 - x0)), max(1, round(y1 - y0))
        if mode == "natural":
            # PictureBox 等：原尺寸（以預覽 scale 換算由呼叫端給矩形
            # 尺寸上限，超出裁切）——此處 tw/th 即控制項矩形，crop
            mode = "crop"
        try:
            img = self.tk.PhotoImage(
                data=_fp_picture_png(rgba, w, h, tw, th, mode,
                                     src_rect=src_rect))
        except Exception:
            return False
        self._preview_images.append(img)
        canvas.create_image(x0, y0, anchor="nw", image=img, tags=tag)
        return True

    def _mhcards_atlas(self):
        """同目錄 MHCARDS.DLL 牌面圖集（靜態提取 BITMAP 1，不執行）；
        快取於實例；無檔/解析失敗回 None（呼叫端近似明標）。"""
        cached = getattr(self, "_mhcards_cache", "unset")
        if cached != "unset":
            return cached
        result = None
        exe = getattr(self, "exe_path", "") or ""
        folder = os.path.dirname(os.path.abspath(exe)) if exe else ""
        if folder and os.path.isdir(folder):
            for name in os.listdir(folder):
                if name.lower() == "mhcards.dll":
                    try:
                        with open(os.path.join(folder, name), "rb") as fh:
                            data = fh.read()
                        w, h, rgba, err = _fp_ne_bitmap_rgba(data, 1)
                        if rgba and (w, h) == (962, 495):
                            result = (w, h, rgba)
                    except OSError:
                        result = None
                    break
        self._mhcards_cache = result
        return result

    def _draw_text3d(self, canvas, x, y, text, font, fill,
                     font3d, anchor="center", justify=None,
                     tag=None):
        """第二十六輪 C：THREED Font3D 文字效果（enum 證據
        probe_threed_v26：1 Raised-light/2 Raised-heavy/
        3 Inset-light/4 Inset-heavy；舊版忽略，394 例缺陰影）。
        Raised 陰影在右下（灰/黑）、Inset 高光在右下（白），
        heavy 偏移 2px 且陰影較深（近似明標）。"""
        if font3d:
            _off = 2 if font3d in (2, 4) else 1
            _shadow = ("#808080" if font3d == 1 else
                       "#404040" if font3d == 2 else "white")
            canvas.create_text(
                x + _off, y + _off, anchor=anchor, text=text,
                font=font, fill=_shadow, justify=justify, tags=tag)
        canvas.create_text(x, y, anchor=anchor, text=text, font=font,
                           fill=fill, justify=justify, tags=tag)

    def _draw_control(self, canvas, ctl, ox, oy, scale):
        # 第十七輪 B：以容器累加絕對座標繪製（geometry 為相對值）
        left, top, width, height = ctl.get("geometry_abs") \
            or ctl["geometry"]
        clean = getattr(self, "preview_clean", True)
        x0, y0 = ox + left * scale, oy + top * scale
        x1, y1 = x0 + max(width * scale, 4), y0 + max(height * scale, 4)
        cls = ctl.get("class_name") or ""
        _cap_raw = ctl.get("caption") or ""
        # 第二十七輪 D：控制項 mnemonic（&X 底線、&& 字面 &），
        # 舊版一律刪 & 不畫底線（選單第二十六輪 C 已修正）。
        caption, _mn_under = self._mnemonic(_cap_raw)
        # 乾淨模式 caption 缺失畫空白（runtime 真值），不拿名稱冒充
        label = caption if clean else (caption or ctl["name"])
        if cls == "VBX:MhInput" and ctl.get("text"):
            # 第三十八輪 D GUI 段：MhInput Text28 繪出
            label = ctl["text"]
        if label != caption:
            _mn_under = None
        tag = f"ctl_{id(ctl)}"
        # 第十四輪 C2：依解析外觀屬性繪製（缺值才用舊近似色盤）。
        # 注意 D patch 合併點：VBX:SSPanel/SSFrame/SSCommand/SSCheck/
        # SSOption 分支顏色改讀 appearance（SSPanel back=prop3、
        # fore=prop22），與 D 的 color03 填色同義，勿重複疊加。
        app = ctl.get("appearance") or {}
        back = app.get("back_color")
        if back is None and cls == "VBX:MhTool":
            # v39E GUI 段: MhTool FillColor41 已存值填色
            back = app.get("fill_color")
        if back is None and cls not in (
                "CommandButton", "Label", "Frame", "CheckBox",
                "OptionButton", "Image"):
            back = app.get("back_color_default")
        fore = app.get("fore_color") or app.get("fore_color_default") \
            or "black"
        if app.get("enabled") is False or id(ctl) in getattr(
                self, "_preview_disabled_anc", ()):
            # 第二十輪 B：Enabled=False 容器子孫同灰（94 個）
            fore = "#808080"
        font = self._preview_font(app, scale, label)
        if cls == "VBX:MhInvisible":
            # C2：類別名證據為設計時不可見控制項（推定），虛框明標
            canvas.create_rectangle(x0, y0, x1, y1, fill="",
                                    outline="#808080", dash=(4, 2),
                                    tags=tag)
            canvas.create_text((x0 + x1) / 2, (y0 + y1) / 2,
                               text=f"{ctl['name']}\n（設計時不可見，推定）",
                               font=font, fill="#808080",
                               justify="center",
                               width=max(x1 - x0 - 4, 10), tags=tag)
        elif False:
            pass
        elif cls == "CommandButton":
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="black",
                width=2 if app.get("default") else 1, tags=tag)
            # v41E VB4 Appearance=0 Flat: 無斜邊 (propmap 證實,
            # 預設 1=3D 才繪斜邊; VB1-3 無此欄恆 3D)
            if app.get("appearance_style") != 0:
                canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                                   fill="#808080", tags=tag)
                canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                                   fill="#808080", tags=tag)
            _btxt = self._clip_single(label, font, x1 - x0 - 6)
            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=_btxt,
                font=font, fill=fore, tags=tag,
                underline=_mn_under if (_mn_under is not None
                                        and _mn_under < len(_btxt))
                else -1)
        elif cls == "Line" and ctl.get("line_points"):
            lx1, ly1, lx2, ly2 = ctl["line_points"]
            _off = (left - ctl["geometry"][0],
                    top - ctl["geometry"][1])
            lx1, ly1 = lx1 + _off[0], ly1 + _off[1]
            lx2, ly2 = lx2 + _off[0], ly2 + _off[1]
            # 第二十四輪 C：Line BorderStyle（prop11）0 透明
            # 不繪、1 實線、2 虛線、3 點線、4 點虛、5 雙點虛、
            # 6 內實線（語料儲存 3 點線 7 例，舊版一律實線）
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            if _bs != 0:
                _dash = {2: (6, 3), 3: (2, 2), 4: (6, 2, 2, 2),
                         5: (6, 2, 2, 2, 2, 2)}.get(_bs, ())
                canvas.create_line(
                    ox + lx1 * scale, oy + ly1 * scale,
                    ox + lx2 * scale, oy + ly2 * scale,
                    fill=app.get("border_color")
                    or app.get("border_color_default") or "black",
                    width=max(1, min(5, app.get("border_width") or 1)),
                    dash=_dash, tags=tag)
        elif cls == "Label":
            _transparent = app.get("back_style") == 0
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            _bordered = _bs == 1
            canvas.create_rectangle(
                x0, y0, x1, y1,
                fill="" if _transparent else (back or "#c0c0c0"),
                outline="black" if _bordered else
                ("" if clean else "#a0a0a0"),
                dash=() if (_bordered or clean) else (2, 2),
                tags=tag)
            _align = app.get("alignment") or 0
            _tx, _anchor, _just = ((x0 + 2, "nw", "left") if _align == 0
                                   else (x1 - 2, "ne", "right")
                                   if _align == 1 else
                                   ((x0 + x1) / 2, "n", "center"))
            # 第二十四輪 C 查證：Label WordWrap（prop30）只決定
            # AutoSize 擴展方向，固定尺寸標籤文字恆換行
            # （ZANTI Form7 高標籤長段落、WordWrap 未儲存）；
            # 維持換行裁切，不可單行裁切。word_wrap 欄位僅
            # 解析揭露，不作繪製開關。
            _ltxt = self._wrap_clip(label, font,
                                    max(x1 - x0 - 4, 10),
                                    max(y1 - y0 - 2, 8))
            canvas.create_text(
                _tx, y0 + 1, anchor=_anchor, text=_ltxt,
                font=font, justify=_just,
                fill=fore if caption else "#606060", tags=tag)
        elif cls in ("TextBox", "ListBox", "ComboBox", "DriveListBox",
                     "DirListBox", "FileListBox"):
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "white",
                outline="" if _bs == 0 else "black",
                tags=tag)
            # v41E VB4 Appearance=1 (預設) + BorderStyle=1:
            # 內凹 3D 框; Appearance=0 Flat 維持單線框
            _appr = app.get("appearance_style")
            if _appr is None:
                _appr = app.get("appearance_style_default")
            if _appr == 1 and _bs == 1:
                canvas.create_line(x0+1, y0+1, x1-1, y0+1,
                                   fill="#808080", tags=tag)
                canvas.create_line(x0+1, y0+1, x0+1, y1-1,
                                   fill="#808080", tags=tag)
                canvas.create_line(x0+1, y1-1, x1-1, y1-1,
                                   fill="white", tags=tag)
                canvas.create_line(x1-1, y0+1, x1-1, y1-1,
                                   fill="white", tags=tag)
            _align = app.get("alignment") or 0
            _tx, _anchor, _just = ((x0 + 3, "nw", "left") if _align == 0
                                   else (x1 - 3, "ne", "right")
                                   if _align == 1 else
                                   ((x0 + x1) / 2, "n", "center"))
            # 第三十輪 D：TextBox/ComboBox 繪 Text（prop11
            # 證實/預設證實），舊版繪 caption（ff00 假命中
            # 空/截斷）致 Text 從未顯示；ComboBox Text 缺存
            # 語意未定 clean 繪空白、除錯模式以名稱標示。
            if cls in ("TextBox", "ComboBox"):
                _txt = ctl.get("text") or ""
                if not clean and not _txt:
                    _txt = label
            else:
                _txt = caption if clean else label
            # 第二十四輪 C：TextBox MultiLine=False 單行裁切
            _ttxt = self._wrap_clip(_txt, font,
                                    max(x1 - x0 - 6, 10),
                                    max(y1 - y0 - 4, 8)) \
                if cls != "TextBox" or app.get("multi_line") else \
                self._clip_single(_txt, font, x1 - x0 - 6)
            canvas.create_text(
                _tx, y0 + 2, anchor=_anchor, text=_ttxt,
                font=font,
                fill=fore if app.get("fore_color") else "#404040",
                justify=_just, tags=tag)
            if cls == "ComboBox":
                _bw = max(12, min(18, y1 - y0))
                canvas.create_rectangle(x1 - _bw, y0, x1, y1,
                                        fill="#c0c0c0", outline="black",
                                        tags=tag)
                canvas.create_line(x1 - _bw + 1, y0 + 1, x1 - 1,
                                   y0 + 1, fill="white", tags=tag)
                canvas.create_polygon(
                    x1 - _bw / 2 - 4, (y0 + y1) / 2 - 2,
                    x1 - _bw / 2 + 4, (y0 + y1) / 2 - 2,
                    x1 - _bw / 2, (y0 + y1) / 2 + 3,
                    fill="black", tags=tag)
        elif cls == "VBX:MhTool":
            # v40E GUI 段: MhTool 工具列按鈕格（picarr32/33
            # 圖片陣列張數、prop15/16 列/欄、28/29 按鈕尺寸
            # 已存值；圖片 payload 未抽入 pictures，格內不
            # 冒充圖示，僅繪格線+張數標籤推定）
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="black", tags=tag)
            _props = app.get("props") or {}
            _arr = _props.get("32") or []
            _n = _arr[1] if len(_arr) > 1 else 0
            _cols = _props.get("16") or (
                _n if width >= height else 1)
            _rows = _props.get("15") or (
                max(1, (_n + _cols - 1) // _cols) if _cols else 1)
            if _n and _cols and _rows:
                for _i in range(min(_n, _cols * _rows)):
                    _cx = x0 + (x1 - x0) * (_i % _cols) / _cols
                    _cy = y0 + (y1 - y0) * (_i // _cols) / _rows
                    canvas.create_rectangle(
                        _cx + 1, _cy + 1,
                        _cx + (x1 - x0) / _cols - 1,
                        _cy + (y1 - y0) / _rows - 1,
                        fill="#c0c0c0", outline="#808080",
                        tags=tag)
            canvas.create_text(
                (x0 + x1) / 2, y1 - 8, text=label or ctl["name"],
                font=font, fill=fore, tags=tag)
        elif cls == "VBX:CSPict":
            # v40E GUI 段: BorderEffect29 enum（0 None 無框/
            # 1 Pop 凸起/2 Drop 內凹，CSPICT.VBX 字串證實）
            _be = app.get("border_effect")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="" if _be == 0 else "black",
                width=2 if _be in (1, 2) else 1, tags=tag)
            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=label or ctl["name"], font=font,
                fill=fore, tags=tag)
        elif cls in ("PictureBox", "Image", "VBX:PictureClip",
                     "VBX:SSRibbon") or \
                (cls.startswith("VBX:") and ctl.get("pictures")):
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1,
                # 第二十五輪 C：Image 無 BackColor 屬性（runtime
                # 類別表），底透明透出父背景，舊版誤填 #e8e8e8
                fill=back or ("" if cls == "Image" else "#e8e8e8"),
                # 第二十四輪 C：Image BorderStyle 預設 0（無框），
                # 舊版缺存時誤畫黑框；PictureBox 預設 1 有框。
                outline="" if _bs == 0 else "black",
                tags=tag)
            pic = next((p for p in ctl.get("pictures") or []
                        if p.get("payload")), None)
            drawn = False
            if pic:
                # 第十四輪 A 模式繪製：Image Stretch=True 填滿縮放、
                # False 原尺寸左上；PictureBox 左上裁切（WMF 縮放）；
                # PictureClip 整表+格線+目前格（GraphicCell 0）框選，
                # runtime 不可見以虛線框明標
                pm = ctl.get("picture_mode") or {}
                if cls == "Image":
                    mode = "stretch" if pm.get("stretch") else "crop"
                elif cls == "VBX:SSRibbon" and \
                        pm.get("autosize") != 1:
                    # 第二十九輪 D：AutoSize 0/2/缺存預設 2
                    # 圖原尺寸置中（舊版 crop 左上）
                    mode = "center"
                elif pm.get("mode") in ("stretch-metafile",
                                        "stretch"):
                    mode = "stretch"
                else:
                    mode = "crop"
                drawn = self._draw_picture(
                    canvas, pic, x0, y0, x1, y1, mode, tag)
                _ribbon_outline = app.get("outline")
                if _ribbon_outline is None:
                    _ribbon_outline = app.get("outline_default")
                if cls == "VBX:SSRibbon" and _ribbon_outline != 0:
                    # 第二十二輪 B：Ribbon 為切換按鈕（THREED MODEL
                    # Value prop14/PictureUp prop17），圖片外補斜邊；
                    # Value 非 0 為按下態（內凹，推定）。
                    # 第二十五輪 C：Outline=0（語料 stored 55 例）
                    # 不畫斜邊，舊版一律畫。
                    _pressed = bool((app.get("props") or {}).get("14"))
                    _hi, _lo = (("#404040", "white") if _pressed
                                else ("white", "#404040"))
                    canvas.create_line(x0, y0, x1, y0, fill=_hi, tags=tag)
                    canvas.create_line(x0, y0, x0, y1, fill=_hi, tags=tag)
                    canvas.create_line(x0, y1, x1, y1, fill=_lo, tags=tag)
                    canvas.create_line(x1, y0, x1, y1, fill=_lo, tags=tag)
                if drawn and not clean and cls == "VBX:PictureClip":
                    rows = pm.get("rows") or 1
                    cols = pm.get("cols") or 1
                    for c_ in range(1, cols):
                        gx = x0 + (x1 - x0) * c_ / cols
                        canvas.create_line(gx, y0, gx, y1,
                                           fill="#c00000", dash=(3, 3),
                                           tags=tag)
                    for r_ in range(1, rows):
                        gy = y0 + (y1 - y0) * r_ / rows
                        canvas.create_line(x0, gy, x1, gy,
                                           fill="#c00000", dash=(3, 3),
                                           tags=tag)
                    cell = pm.get("graphic_cell") or 0
                    ccx, ccy = cell % cols, cell // cols
                    canvas.create_rectangle(
                        x0 + (x1 - x0) * ccx / cols,
                        y0 + (y1 - y0) * ccy / rows,
                        x0 + (x1 - x0) * (ccx + 1) / cols,
                        y0 + (y1 - y0) * (ccy + 1) / rows,
                        outline="#c00000", width=2, tags=tag)
                    canvas.create_rectangle(x0, y0, x1, y1, fill="",
                                            outline="#808080",
                                            dash=(4, 2), tags=tag)
                    canvas.create_text(
                        x0 + 3, y1 - 3, anchor="sw", font=font,
                        fill="#c00000", tags=tag,
                        text=f"PictureClip {rows}x{cols} 格"
                             f"（目前格 {cell} 推定，runtime 不可見）")
            # 第十五輪 D：多圖 payload 選擇修正——主圖（第一張）
            # 之外的圖（DragIcon prop 0x2b 等）以右下 inset 徽章
            # 繪出並標 prop 名，不再未繪（TTT 2 張 DragIcon）
            _extras = [] if clean else [
                p for p in ctl.get("pictures") or []
                if p.get("payload") and p is not pic]
            for _k, _extra in enumerate(_extras):
                _sz = max(16, min(36, int(min(x1 - x0, y1 - y0) * 0.55)))
                _ex1 = x1 - 2 - _k * (_sz + 14)
                _ey1 = y1 - 2
                canvas.create_rectangle(
                    _ex1 - _sz - 1, _ey1 - _sz - 13, _ex1 + 1, _ey1 + 1,
                    fill="white", outline="#c00000", tags=tag)
                if self._draw_picture(canvas, _extra, _ex1 - _sz,
                                      _ey1 - _sz, _ex1, _ey1,
                                      "fit", tag):
                    drawn = True
                canvas.create_text(
                    _ex1 - _sz / 2, _ey1 - _sz - 7,
                    font=("Microsoft JhengHei UI", 7),
                    fill="#c00000", tags=tag,
                    text="DragIcon" if _extra.get("prop") == 0x2B
                    else "附圖")
            if not drawn and not clean:
                canvas.create_line(x0, y0, x1, y1, fill="#a0a0a0", tags=tag)
                canvas.create_line(x0, y1, x1, y0, fill="#a0a0a0", tags=tag)
                note = ctl["name"]
                if pic and not pic.get("payload"):
                    note += "\n（圖片 payload 不可用，見屬性）"
                elif ctl.get("pictures"):
                    note += "\n（圖片解碼失敗，見屬性）"
                if not clean:
                    canvas.create_text(
                        x0 + 3, y0 + 3, anchor="nw", text=note[:40],
                        justify="left",
                        font=("Microsoft JhengHei UI", -10),
                        fill="#606060",
                        width=max(x1 - x0 - 6, 10), tags=tag)
        elif cls == "Frame":
            _no_border = app.get("border_style") == 0
            if back:
                canvas.create_rectangle(x0, y0, x1, y1, fill=back,
                                        outline="", tags=tag)
            _fh = self._text_measure(font, "Ag")[1] / 2
            canvas.create_rectangle(
                x0, y0 + _fh, x1, y1, fill="",
                outline="" if _no_border else "black", tags=tag)
            if caption:
                _tw = self._text_measure(font, caption)[0] + 6
                canvas.create_rectangle(
                    x0 + 6, y0, x0 + 6 + _tw,
                    y0 + _fh * 2, fill=back or "#c0c0c0",
                    outline="", tags=tag)
            _ftxt = self._clip_single(label, font, x1 - x0 - 16)
            canvas.create_text(x0 + 9, y0 + _fh, anchor="w",
                               text=_ftxt,
                               font=font, fill=fore, tags=tag,
                               underline=_mn_under
                               if (_mn_under is not None
                                   and _mn_under < len(_ftxt))
                               else -1)
        elif cls in ("CheckBox", "OptionButton"):
            if back:
                canvas.create_rectangle(x0, y0, x1, y1, fill=back,
                                        outline="", tags=tag)
            box = max(8, min(13, round(13 * scale * 15),
                              max(y1 - y0 - 2, 8)))
            _by = y0 + max(0, (y1 - y0 - box) / 2)
            # 第二十五輪 C：Alignment=1 方框右置（runtime 描述子
            # 序號 Check25/Option25，舊版一律左置）
            _al = app.get("alignment")
            if _al is None:
                _al = app.get("alignment_default") or 0
            _bx = x1 - box if _al == 1 else x0
            if cls == "CheckBox":
                canvas.create_rectangle(_bx, _by, _bx + box, _by + box,
                                        fill="white", outline="black",
                                        tags=tag)
            else:
                canvas.create_oval(_bx, _by, _bx + box, _by + box,
                                   fill="white", outline="black", tags=tag)
            if app.get("value"):
                if cls == "CheckBox":
                    # Win3.1 勾選是對角 X，不是 ✓
                    canvas.create_line(_bx + 2, _by + 2, _bx + box - 2,
                                       _by + box - 2, fill=fore,
                                       width=2, tags=tag)
                    canvas.create_line(_bx + box - 2, _by + 2, _bx + 2,
                                       _by + box - 2, fill=fore,
                                       width=2, tags=tag)
                else:
                    canvas.create_oval(_bx + box * 0.3, _by + box * 0.3,
                                       _bx + box * 0.7, _by + box * 0.7,
                                       fill=fore, outline="", tags=tag)
            _ctxt = self._clip_single(label, font,
                                      x1 - x0 - box - 6)
            canvas.create_text(
                (x0 if _al == 1 else x0 + box + 4), (y0 + y1) / 2,
                anchor="w",
                text=_ctxt,
                font=font, fill=fore, tags=tag,
                underline=_mn_under if (_mn_under is not None
                                        and _mn_under < len(_ctxt))
                else -1)
        elif cls == "Shape":
            # v15：FillStyle=0 實心用 FillColor、BackStyle=1 不透明
            # 用 BackColor；缺值用 runtime 預設（Fill 黑/Back 白/
            # Border 黑）；形狀槽 11（2/3 橢圓、4/5 圓角近似矩形）
            if app.get("fill_style") == 0:
                _fill = app.get("fill_color") \
                    or app.get("fill_color_default") or ""
            elif app.get("back_style") == 1:
                _fill = back or ""
            else:
                _fill = ""
            _outline = app.get("border_color") \
                or app.get("border_color_default") or "black"
            _bw = max(1, min(5, app.get("border_width") or 1))
            # 第二十四輪 C：Shape BorderStyle（prop13）0 透明
            # 無框、2-5 虛線族（語料儲存 0 兩例、6 一例，
            # 舊版一律實線框）
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            if _bs == 0:
                _outline = ""
            _dash = {2: (6, 3), 3: (2, 2), 4: (6, 2, 2, 2),
                     5: (6, 2, 2, 2, 2, 2)}.get(_bs, ())
            if app.get("shape") in (2, 3):
                canvas.create_oval(x0, y0, x1, y1, fill=_fill,
                                   outline=_outline, width=_bw,
                                   dash=_dash, tags=tag)
            else:
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=_fill,
                                        outline=_outline, width=_bw,
                                        dash=_dash, tags=tag)
        elif cls in ("VBX:SSPanel", "VBX:MhThreed"):
            # 3D 面板近似：底色讀 appearance back（C2 prop3，
            # 與 D color03 同義，缺值才 fallback color03，不疊加）
            fill = back or (ctl.get("vbx") or {}).get("color03") \
                or "#c0c0c0"
            canvas.create_rectangle(x0, y0, x1, y1, fill=fill,
                                    outline="#808080", tags=tag)
            # 第二十五輪 C：BevelOuter 0=無/1=內凹/2=凸起、
            # BevelInner 同（PROPINFO 預設 Outer2/Inner0）；
            # 語料 stored Outer 0/1 共 354 例舊版誤畫凸起。
            def _bev(_fld, _dflt):
                _v = app.get(_fld)
                return _dflt if _v is None else _v
            _bo = _bev("bevel_outer", app.get("bevel_outer_default"))
            _bi = _bev("bevel_inner", app.get("bevel_inner_default"))
            if cls == "VBX:MhThreed":
                _bo, _bi = 2, 0
            def _bevel_rect(_rx0, _ry0, _rx1, _ry1, _style):
                if _style == 2:      # 凸起：左上亮、右下暗
                    _hi, _lo = "white", "#404040"
                elif _style == 1:    # 內凹：左上暗、右下亮
                    _hi, _lo = "#404040", "white"
                else:
                    return
                canvas.create_line(_rx0, _ry0, _rx1, _ry0,
                                   fill=_hi, tags=tag)
                canvas.create_line(_rx0, _ry0, _rx0, _ry1,
                                   fill=_hi, tags=tag)
                canvas.create_line(_rx0, _ry1, _rx1, _ry1,
                                   fill=_lo, tags=tag)
                canvas.create_line(_rx1, _ry0, _rx1, _ry1,
                                   fill=_lo, tags=tag)
            # 第二十六輪 C：SSPanel Flood（FloodType enum 證據
            # probe_threed_v26；FloodPercent 缺存預設 0 時不填，
            # 語料 FloodType 非零僅 4 例且 Percent 未存，runtime
            # 多由程式設定；有 Percent 值時依方向填 FloodColor）
            _ft = app.get("flood_type")
            if _ft is None:
                _ft = app.get("flood_type_default") or 0
            _fpct = app.get("flood_percent")
            if _fpct is None:
                _fpct = app.get("flood_percent_default") or 0
            if _ft and _fpct:
                _frac = max(0.0, min(1.0, _fpct / 100.0))
                _fc = app.get("flood_color") or                     app.get("flood_color_default") or "#0000ff"
                if _ft == 1:
                    _fr = (x0, y0, x0 + (x1 - x0) * _frac, y1)
                elif _ft == 2:
                    _fr = (x1 - (x1 - x0) * _frac, y0, x1, y1)
                elif _ft == 3:
                    _fr = (x0, y0, x1, y0 + (y1 - y0) * _frac)
                elif _ft == 4:
                    _fr = (x0, y1 - (y1 - y0) * _frac, x1, y1)
                else:
                    _fr = None
                if _fr:
                    canvas.create_rectangle(*_fr, fill=_fc,
                                            outline="", tags=tag)
            _bevel_rect(x0, y0, x1, y1, _bo)
            if _bi:
                _bw2 = max(2, min(6, (_bev(
                    "bevel_border_width",
                    app.get("bevel_border_width_default")) or 3)))
                _bevel_rect(x0 + _bw2, y0 + _bw2, x1 - _bw2,
                            y1 - _bw2, _bi)
            if caption:
                # 第二十二輪 B：SSPanel Alignment 九宮格（prop36，
                # THREED.VBX 列舉：0-2 左上/中/下、3-5 右、6-8 中；
                # 舊版一律置中，儲存值非 7 者 271 例位置錯誤）。
                # 無儲存值預設推定中中（7）。
                _al = app.get("alignment")
                _al = 7 if _al is None else _al
                _col, _row = _al // 3, _al % 3  # 0左1右2中 / 0上1中2下
                _tx = (x0 + 4 if _col == 0 else x1 - 4 if _col == 1
                       else (x0 + x1) / 2)
                _ty = (y0 + 3 if _row == 0 else y1 - 3 if _row == 2
                       else (y0 + y1) / 2)
                _anc = (("nw", "w", "sw") if _col == 0 else
                        ("ne", "e", "se") if _col == 1 else
                        ("n", "", "s"))[_row] or "center"
                _just = ("left" if _col == 0 else
                         "right" if _col == 1 else "center")
                _f3d = app.get("font3d")
                if _f3d is None:
                    _f3d = app.get("font3d_default") or 0
                self._draw_text3d(
                    canvas, _tx, _ty,
                    self._wrap_clip(caption, font,
                                    max(x1 - x0 - 8, 1),
                                    max(y1 - y0 - 6, 1)),
                    font, fore, _f3d, anchor=_anc, justify=_just,
                    tag=tag)
        elif cls == "VBX:SSFrame":
            # SSFrame 近似：斜邊框 + 左上 caption（非置中面板）。
            # 第二十五輪 C：ShadowStyle stored 1=陰影雙框（50 例）、
            # 缺存預設 0=單框（PROPINFO），舊版一律雙框。
            _ss = app.get("shadow_style")
            if _ss is None:
                _ss = app.get("shadow_style_default") or 0
            # 第二十六輪 C：ShadowColor enum 0=DarkGrey/1=Black
            _shc = app.get("shadow_color")
            if _shc is None:
                _shc = app.get("shadow_color_default") or 0
            canvas.create_rectangle(
                x0, y0 + 6, x1, y1, fill="",
                outline="black" if _shc == 1 else "#808080",
                tags=tag)
            if _ss:
                canvas.create_rectangle(x0 + 1, y0 + 7, x1 - 1, y1 - 1,
                                        fill="", outline="white",
                                        tags=tag)
            if caption:
                # 第二十二輪 B：SSFrame Alignment（prop22，THREED
                # 列舉 0左/1右/2中；儲存 2 者 50 例）
                _al = app.get("alignment") or 0
                _txt = self._clip_single(caption, font, x1 - x0 - 16)
                tw = min(self._text_measure(font, _txt)[0] + 8,
                         max(x1 - x0 - 8, 1))
                _bx = (x0 + 6 if _al == 0 else x1 - 6 - tw
                       if _al == 1 else (x0 + x1 - tw) / 2)
                canvas.create_rectangle(_bx, y0, _bx + tw, y0 + 13,
                                        fill=back or "#c0c0c0",
                                        outline="", tags=tag)
                _f3d = app.get("font3d")
                if _f3d is None:
                    _f3d = app.get("font3d_default") or 0
                self._draw_text3d(canvas, _bx + 4, y0 + 6, _txt,
                                  font, fore, _f3d, anchor="w",
                                  tag=tag)
        elif cls == "VBX:SSCommand":
            # 第二十五輪 C：Outline 缺存預設 1（PROPINFO），
            # stored 0 時不畫外框
            _ol = app.get("outline")
            if _ol is None:
                _ol = app.get("outline_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="" if _ol == 0 else "black", tags=tag)
            canvas.create_line(x0, y0, x1, y0, fill="white", tags=tag)
            canvas.create_line(x0, y0, x0, y1, fill="white", tags=tag)
            canvas.create_line(x0, y1, x1, y1, fill="#404040", tags=tag)
            canvas.create_line(x1, y0, x1, y1, fill="#404040", tags=tag)
            if not caption and (ctl.get("font") or "") == "Wingdings":
                # 方向按鈕（NEDWORLD）：原字元未解，依名稱方向近似
                arrow = {"NW": "↖", "NE": "↗", "SW": "↙", "SE": "↘",
                         "N": "↑", "S": "↓", "W": "←", "E": "→"}.get(
                             ctl["name"].replace("Button", ""), "◆")
                label = arrow
            _f3d = app.get("font3d")
            if _f3d is None:
                _f3d = app.get("font3d_default") or 0
            self._draw_text3d(
                canvas, (x0 + x1) / 2, (y0 + y1) / 2,
                self._clip_single(label, font, x1 - x0 - 6),
                font, fore, _f3d, tag=tag)
        elif cls in ("VBX:SSCheck", "VBX:SSOption"):
            box = min(13, max(y1 - y0 - 2, 8))
            # 第二十二輪 B：Alignment prop23=1 右置方框（THREED 列舉）
            _right = (app.get("alignment") or 0) == 1
            _bx = x1 - box if _right else x0
            if cls == "VBX:SSCheck":
                canvas.create_rectangle(_bx, y0 + 1, _bx + box,
                                        y0 + 1 + box, fill="white",
                                        outline="black", tags=tag)
            else:
                canvas.create_oval(_bx, y0 + 1, _bx + box, y0 + 1 + box,
                                   fill="white", outline="black", tags=tag)
            if (ctl.get("vbx") or {}).get("checked_candidate"):
                canvas.create_oval(_bx + 3, y0 + 4, _bx + box - 3,
                                   y0 + box - 2, fill="black",
                                   outline="", tags=tag)
            _f3d = app.get("font3d")
            if _f3d is None:
                _f3d = app.get("font3d_default") or 0
            self._draw_text3d(
                canvas, (x0 if _right else x0 + box + 4),
                (y0 + y1) / 2,
                # 第二十輪 B：比照 CheckBox 單行裁切（舊版不裁，
                # DBLMATCH/NEDWORLD 5 例文字溢出框外）
                self._clip_single(label, font, x1 - x0 - box - 6),
                font, fore, _f3d, anchor="w", tag=tag)
        elif cls == "VBX:MhCardDeck":
            # 第十五輪 D：牌背朝上（Value 預設 0=Back）；同目錄有
            # MHCARDS.DLL 時靜態提取圖集真牌背繪出（不執行 DLL），
            # 無檔才以序號近似色盤+斜紋明標
            pm = ctl.get("picture_mode") or {}
            back = pm.get("card_back_effective")
            if back is None:
                back = pm.get("card_back") or 0
            back_name = pm.get("card_back_name") or ""
            atlas = self._mhcards_atlas()
            drawn_card = False
            if atlas:
                _aw, _ah, _argba = atlas
                _cw, _ch, _crgba = _fp_mhcards_cell(
                    _argba, _aw, _ah, 4, back)
                if _crgba:
                    try:
                        _img = self.tk.PhotoImage(data=_fp_picture_png(
                            _crgba, _cw, _ch,
                            max(1, round(x1 - x0)),
                            max(1, round(y1 - y0)), "stretch"))
                        self._preview_images.append(_img)
                        canvas.create_image(x0, y0, anchor="nw",
                                            image=_img, tags=tag)
                        drawn_card = True
                    except Exception:
                        drawn_card = False
            if drawn_card:
                canvas.create_text(
                    x0 + 2, y1 - 2, anchor="sw", font=font,
                    fill="#c00000", tags=tag,
                    text=f"CardBack={back}")
            else:
                # 第二十五輪 C：外框填 BackColor 有效值（stored
                # 綠 14 例/缺存預設白），舊版一律白
                _deck_back = app.get("back_color") or \
                    app.get("back_color_default") or "white"
                palette = ["#3050a0", "#a03030", "#308050", "#7050a0",
                           "#a07030", "#307080", "#803060", "#506030",
                           "#304070", "#906020", "#206050", "#602040",
                           "#405060"]
                fill = palette[back % len(palette)]
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=_deck_back,
                                        outline="black", tags=tag)
                canvas.create_rectangle(x0 + 3, y0 + 3, x1 - 3, y1 - 3,
                                        fill=fill, outline="white",
                                        tags=tag)
                step = 10
                k = -int(y1 - y0)
                while k < int(x1 - x0):
                    canvas.create_line(max(x0 + 3, x0 + k), y1 - 3,
                                       min(x1 - 3, x0 + k + (y1 - y0)),
                                       y0 + 3, fill="#ffffff", tags=tag)
                    k += step
                canvas.create_text(
                    (x0 + x1) / 2, (y0 + y1) / 2, font=font,
                    fill="white", width=max(x1 - x0 - 4, 10), tags=tag,
                    text=f"{ctl['name']}\nCardBack={back} {back_name}"
                         f"（無 MHCARDS.DLL，近似）")
        elif cls == "VBX:MMControl":
            # 多媒體按鈕列近似：9 顆分段斜邊按鈕 + 符號
            _mbs = app.get("border_style")
            if _mbs is None:
                _mbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill="#c0c0c0",
                outline="" if _mbs == 0 else "black", tags=tag)
            glyphs = ["|◀", "◀◀", "▶", "❚❚", "■", "●", "▶▶", "▶|", "⏏"]
            bw = (x1 - x0) / len(glyphs)
            for k, glyph in enumerate(glyphs):
                bx0, bx1 = x0 + k * bw, x0 + (k + 1) * bw
                canvas.create_rectangle(bx0 + 1, y0 + 2, bx1 - 1,
                                        y1 - 2, fill="#c0c0c0",
                                        outline="#808080", tags=tag)
                canvas.create_line(bx0 + 1, y0 + 2, bx1 - 1, y0 + 2,
                                   fill="white", tags=tag)
                canvas.create_text((bx0 + bx1) / 2, (y0 + y1) / 2,
                                   text=glyph, font=font, tags=tag)
        elif cls in ("VBX:Grid", "VBX:ClfFld100"):
            vbx = ctl.get("vbx") or {}
            rows = vbx.get("grid_rows") or 6
            cols = vbx.get("grid_cols") or 6
            # 第二十五輪 C：Grid BackColor 有效值填底（缺存預設
            # 白）、BorderStyle=0 無框（common -29 預設 1）
            _gbs = app.get("border_style")
            if _gbs is None:
                _gbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "white",
                outline="" if _gbs == 0 else "black", tags=tag)
            for k in range(1, cols):
                gx = x0 + (x1 - x0) * k / cols
                canvas.create_line(gx, y0, gx, y1, fill="#c0c0c0",
                                   tags=tag)
            for k in range(1, rows):
                gy = y0 + (y1 - y0) * k / rows
                canvas.create_line(x0, gy, x1, gy, fill="#c0c0c0",
                                   tags=tag)
            canvas.create_rectangle(x0, y0, x1,
                                    y0 + min(16, (y1 - y0) / rows),
                                    fill="#c0c0c0", outline="",
                                    tags=tag)
            canvas.create_text(
                x0 + 3, y0 + 3, anchor="nw",
                text=self._clip_single(f"{ctl['name']} {cls}", font,
                                       x1 - x0 - 6),
                font=font, fill=fore, tags=tag)
        elif cls == "VBX:GRAPH":
            _gbs = app.get("border_style")
            if _gbs is None:
                _gbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill="white",
                outline="" if _gbs == 0 else "black", tags=tag)
            ax, ay = x0 + 24, y1 - 18
            canvas.create_line(ax, y0 + 8, ax, ay, fill="black",
                               tags=tag)
            canvas.create_line(ax, ay, x1 - 8, ay, fill="black",
                               tags=tag)
            for k, frac in enumerate((0.45, 0.7, 0.3, 0.85, 0.55)):
                bx0 = ax + 8 + k * max((x1 - ax - 16) / 5, 6)
                bw = max((x1 - ax - 16) / 5 - 6, 4)
                canvas.create_rectangle(
                    bx0, ay - (ay - y0 - 16) * frac, bx0 + bw, ay,
                    fill="#3050a0", outline="black", tags=tag)
            canvas.create_text(
                x0 + 3, y0 + 3, anchor="nw",
                text=self._clip_single(f"{ctl['name']} GRAPH（近似）",
                                       font, x1 - x0 - 6),
                font=font, fill="#404040", tags=tag)
        elif cls == "VBX:TxtWnd":
            canvas.create_rectangle(x0, y0, x1, y1, fill="#000000",
                                    outline="black", tags=tag)
            for k in range(4):
                ly = y0 + 12 + k * 14
                if ly < y1 - 6:
                    canvas.create_line(x0 + 8, ly,
                                       x0 + 8 + (x1 - x0) * 0.55,
                                       ly, fill="#00c000", tags=tag)
            canvas.create_text(
                x0 + 3, y1 - 12, anchor="sw",
                text=self._clip_single(f"{ctl['name']} TxtWnd（近似）",
                                       font, x1 - x0 - 6),
                font=font, fill="#00c000", tags=tag)
        elif cls in ("HScrollBar", "VScrollBar"):
            canvas.create_rectangle(x0, y0, x1, y1, fill="#e8e8e8",
                                    outline="black", tags=tag)
            _horiz = cls == "HScrollBar"
            _btn = min(16, (x1 - x0) / 2 if _horiz else (y1 - y0) / 2)
            for _end in (0, 1):
                if _horiz:
                    _bx0 = x0 if _end == 0 else x1 - _btn
                    canvas.create_rectangle(
                        _bx0, y0, _bx0 + _btn, y1, fill="#c0c0c0",
                        outline="black", tags=tag)
                    _cx, _cy = _bx0 + _btn / 2, (y0 + y1) / 2
                    _d = -1 if _end == 0 else 1
                    canvas.create_polygon(
                        _cx + 4 * _d, _cy, _cx - 3 * _d, _cy - 4,
                        _cx - 3 * _d, _cy + 4, fill="black", tags=tag)
                else:
                    _by0 = y0 if _end == 0 else y1 - _btn
                    canvas.create_rectangle(
                        x0, _by0, x1, _by0 + _btn, fill="#c0c0c0",
                        outline="black", tags=tag)
                    _cx, _cy = (x0 + x1) / 2, _by0 + _btn / 2
                    _d = -1 if _end == 0 else 1
                    canvas.create_polygon(
                        _cx, _cy + 4 * _d, _cx - 4, _cy - 3 * _d,
                        _cx + 4, _cy - 3 * _d, fill="black", tags=tag)
            # 滑塊（位置未知，置於起端，推定）
            if _horiz and x1 - x0 > _btn * 2 + 8:
                canvas.create_rectangle(
                    x0 + _btn, y0, x0 + _btn + 16, y1,
                    fill="#c0c0c0", outline="black", tags=tag)
            elif not _horiz and y1 - y0 > _btn * 2 + 8:
                canvas.create_rectangle(
                    x0, y0 + _btn, x1, y0 + _btn + 16,
                    fill="#c0c0c0", outline="black", tags=tag)
        elif cls == "VBX:Label3D":
            if back:
                canvas.create_rectangle(x0, y0, x1, y1, fill=back,
                                        outline="", tags=tag)
            # 第二十五輪 C：BorderState=1 畫邊框（stored 42 例，
            # 舊版不畫）、Alignment 0左/1右/2中（stored 全數）
            _bst = app.get("border_state")
            if _bst is None:
                _bst = app.get("border_state_default") or 0
            if _bst:
                _bth = app.get("border_thickness")
                if _bth is None:
                    _bth = app.get("border_thickness_default") or 1
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill="", outline="#808080",
                    width=max(1, min(4, _bth)), tags=tag)
            _al = app.get("alignment")
            if _al is None:
                _al = app.get("alignment_default") or 0
            _tx, _anc, _just = ((x0 + 2, "nw", "left") if _al == 0
                                else (x1 - 2, "ne", "right")
                                if _al == 1 else
                                ((x0 + x1) / 2, "n", "center"))
            canvas.create_text(
                _tx, y0 + 1, anchor=_anc,
                text=self._wrap_clip(label, font,
                                     max(x1 - x0 - 4, 10),
                                     max(y1 - y0 - 2, 8)),
                font=font, fill=fore, justify=_just, tags=tag)
        elif cls == "VBX:Mh3dButn":
            # 第三十一輪 D：照已存 OuterFillColor45/LightColor44/
            # ShadowColor46 繪底與斜邊（MODEL 名表證實；舊版
            # 一律灰底白/灰斜邊、忽略已存色）
            _props = app.get("props") or {}
            def _mhc(_pid, _dflt):
                _v = _props.get(_pid)
                return (_fp_color_hex(_v) if isinstance(_v, int)
                        else _dflt)
            canvas.create_rectangle(
                x0, y0, x1, y1,
                fill=_mhc("45", back or "#c0c0c0"),
                outline="black", tags=tag)
            canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                               fill=_mhc("44", "white"), tags=tag)
            canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                               fill=_mhc("44", "white"), tags=tag)
            canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                               fill=_mhc("46", "#808080"), tags=tag)
            canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                               fill=_mhc("46", "#808080"), tags=tag)
            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=self._clip_single(label, font, x1 - x0 - 6),
                font=font, fill=fore, tags=tag)
        elif cls == "VBX:VideoSoftElastic":
            # 第十六輪：Elastic 為可縮放容器，容器框+左上小標
            # （parent 階層無證據，僅呈現推定）
            canvas.create_rectangle(x0, y0, x1, y1,
                                    fill=back or "#c0c0c0",
                                    outline="#808080", tags=tag)
            # 第二十五輪 C：BevelOuter/Inner 有效值斜邊
            # （PROPINFO 預設 Outer2/Inner3；stored 0=無斜邊）
            def _ebev(_fld):
                _v = app.get(_fld)
                return app.get(_fld + "_default") if _v is None else _v
            for _style, _inset in ((_ebev("bevel_outer"), 0),
                                   (_ebev("bevel_inner"), 3)):
                if not _style:
                    continue
                _hi, _lo = (("white", "#404040") if _style == 2
                            else ("#404040", "white"))
                canvas.create_line(x0 + _inset, y0 + _inset,
                                   x1 - _inset, y0 + _inset,
                                   fill=_hi, tags=tag)
                canvas.create_line(x0 + _inset, y0 + _inset,
                                   x0 + _inset, y1 - _inset,
                                   fill=_hi, tags=tag)
                canvas.create_line(x0 + _inset, y1 - _inset,
                                   x1 - _inset, y1 - _inset,
                                   fill=_lo, tags=tag)
                canvas.create_line(x1 - _inset, y0 + _inset,
                                   x1 - _inset, y1 - _inset,
                                   fill=_lo, tags=tag)
            if not clean:
                canvas.create_rectangle(x0 + 2, y0 + 2, x1 - 2,
                                        y1 - 2, fill="",
                                        outline="#a0a0a0",
                                        dash=(3, 3), tags=tag)
            # 第二十二輪 B：乾淨模式無 caption 不畫控制項名
            # （名稱非 runtime 文字，QDialer VSElastic 名稱溢出按鈕）
            canvas.create_text(
                x0 + 4, y0 + 3, anchor="nw",
                text=self._wrap_clip(
                    caption or ("" if clean else ctl["name"]), font,
                                     max(x1 - x0 - 8, 1),
                                     max(y1 - y0 - 6, 1)),
                font=font, fill=fore if caption else "#606060",
                tags=tag)
        elif cls in ("VBX:ctCHECK", "VBX:SpinButton", "VBX:Spin",
                     "VBX:MListBox", "VBX:BL3DPush",
                     "VBX:AniPushButton", "VBX:PicBtn",
                     "VBX:ctTIPS", "VBX:CGroupBox", "VBX:BLCtl3D",
                     "VBX:BLFormEx", "VBX:vsInForm"):
            # 第二十一輪 VBX 外觀逼近（類別語意推定，caption/幾何/
            # 顏色為解析證實值）：ctCHECK 核取方塊、SpinButton/Spin
            # 上下箭頭、MListBox 清單、BL3DPush/AniPushButton/
            # PicBtn 按鈕、ctTIPS 提示標籤、CGroupBox 群組框、
            # BLCtl3D/BLFormEx/vsInForm 容器面板。126 支普查實例：
            # ctCHECK 68、ctTIPS 46、SpinButton 38、Spin 6、
            # CGroupBox 9、vsInForm 7、MListBox 5、BL3DPush 4 等，
            # 舊版全落通用灰框。
            if cls == "VBX:ctCHECK":
                _bw = min(13, max(8, y1 - y0 - 4))
                # 第二十二輪 B：Alignment prop29=1 右置（6 例，
                # CTCHECK.VBX 列舉 0左/1右）；Value prop31=255 勾選
                _right = (app.get("alignment") or 0) == 1
                _bx = x1 - 1 - _bw if _right else x0 + 1
                _by = (y0 + y1) / 2 - _bw / 2
                canvas.create_rectangle(
                    _bx, _by, _bx + _bw, _by + _bw, fill="white",
                    outline="black", tags=tag)
                if (app.get("props") or {}).get("31"):
                    canvas.create_line(_bx + 2, _by + 2,
                                       _bx + _bw - 2, _by + _bw - 2,
                                       fill=fore, width=2, tags=tag)
                    canvas.create_line(_bx + _bw - 2, _by + 2,
                                       _bx + 2, _by + _bw - 2,
                                       fill=fore, width=2, tags=tag)
                canvas.create_text(
                    (x0 if _right else x0 + _bw + 5), (y0 + y1) / 2,
                    anchor="w",
                    text=self._clip_single(label, font,
                                           x1 - x0 - _bw - 8),
                    font=font, fill=fore, tags=tag)
            elif cls in ("VBX:SpinButton", "VBX:Spin"):
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#c0c0c0",
                    outline="black", tags=tag)
                _mid = (y0 + y1) / 2
                canvas.create_line(x0, _mid, x1, _mid,
                                   fill="#808080", tags=tag)
                _cx = (x0 + x1) / 2
                canvas.create_polygon(
                    _cx - 4, _mid - 3, _cx + 4, _mid - 3,
                    _cx, y0 + 3, fill="black", tags=tag)
                canvas.create_polygon(
                    _cx - 4, _mid + 3, _cx + 4, _mid + 3,
                    _cx, y1 - 3, fill="black", tags=tag)
            elif cls == "VBX:MListBox":
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="black", tags=tag)
                _lh = max(12, self._text_measure(font, "Ag")[1])
                _row = y0 + 2
                while _row + _lh < y1 - 2:
                    canvas.create_line(x0 + 3, _row + _lh - 3,
                                       x1 - 3, _row + _lh - 3,
                                       fill="#d0d0d0", tags=tag)
                    _row += _lh
                if caption:
                    canvas.create_text(
                        x0 + 3, y0 + 2, anchor="nw",
                        text=self._clip_single(caption, font,
                                               x1 - x0 - 6),
                        font=font, fill=fore, tags=tag)
            elif cls in ("VBX:BL3DPush", "VBX:AniPushButton",
                         "VBX:PicBtn"):
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#c0c0c0",
                    outline="black", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                                   fill="#808080", tags=tag)
                canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                                   fill="#808080", tags=tag)
                # 第二十二輪 B：BL3DPush Alignment prop27
                # （BLFX10 列舉 0左/1右/2中，預設推定中）
                _al = app.get("alignment")
                _tx, _anc = (((x0 + 4, "w") if _al == 0 else
                              (x1 - 4, "e") if _al == 1 else
                              ((x0 + x1) / 2, "center"))
                             if cls == "VBX:BL3DPush"
                             else ((x0 + x1) / 2, "center"))
                canvas.create_text(
                    _tx, (y0 + y1) / 2, anchor=_anc,
                    text=self._clip_single(label, font, x1 - x0 - 6),
                    font=font, fill=fore, tags=tag)
            elif cls == "VBX:ctTIPS":
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#ffffe1",
                    outline="#808080", tags=tag)
                canvas.create_text(
                    x0 + 3, y0 + 2, anchor="nw",
                    text=self._wrap_clip(label, font,
                                         max(x1 - x0 - 6, 10),
                                         max(y1 - y0 - 4, 8)),
                    font=font, fill=fore, tags=tag)
            elif cls == "VBX:CGroupBox":
                # 第三十輪 D：Raised（prop17）/Shadow（prop18）
                # 已存值照繪：Raised 凸起（灰框+內白線）、
                # Shadow 內凹（白框+內灰線）、皆否平框；
                # 舊版一律凸起。缺存維持舊近似。
                _cgp = app.get("props") or {}
                _raised = _cgp.get("17")
                _shadow = _cgp.get("18")
                if _shadow and not _raised:
                    _cg_out, _cg_in = "white", "#808080"
                elif _raised is not None and not _raised \
                        and not _shadow:
                    _cg_out, _cg_in = "#808080", None
                else:
                    _cg_out, _cg_in = "#808080", "white"
                canvas.create_rectangle(
                    x0, y0 + 6, x1, y1, fill="",
                    outline=_cg_out, tags=tag)
                if _cg_in:
                    canvas.create_line(
                        x0 + 1, y0 + 7, x1 - 1, y0 + 7,
                        fill=_cg_in, tags=tag)
                if label:
                    _tw = self._text_measure(font, label)[0] + 6
                    canvas.create_rectangle(
                        x0 + 6, y0, x0 + 6 + _tw, y0 + 12,
                        fill=back or "#c0c0c0", outline="", tags=tag)
                    canvas.create_text(
                        x0 + 9, y0 + 1, anchor="nw",
                        text=self._clip_single(label, font,
                                               x1 - x0 - 12),
                        font=font, fill=fore, tags=tag)
            else:  # BLCtl3D / BLFormEx / vsInForm 容器面板
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#c0c0c0",
                    outline="#808080", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                                   fill="white", tags=tag)
                if label:
                    canvas.create_text(
                        x0 + 4, y0 + 3, anchor="nw",
                        text=self._clip_single(label, font,
                                               x1 - x0 - 8),
                        font=font, fill=fore, tags=tag)
        elif cls in ("VBX:MhFileList", "VBX:SSFile", "VBX:SSDir",
                     "VBX:SSDrive", "VBX:Editor", "VBX:MhInput",
                     "VBX:MhSpread", "VBX:MHChart", "VBX:Mh3dCalendar",
                     "VBX:csPicture", "VBX:ImageMan", "VBX:MhState",
                     "VBX:MhTool", "VBX:MhCommand", "VBX:HMeter",
                     "VBX:Gauge", "VBX:VideoSoftIndexTab",
                     "VBX:CurTimeCtl", "VBX:VBAScroll", "VBX:vsPrinter",
                     "VBX:StatusBar"):
            # 第二十二輪 B：未覆蓋視覺 VBX 分支（126 支 drawn：
            # MhFileList/csPicture 各 3、vsPrinter/MhState/MhTool/
            # MhCommand 各 2、其餘各 1；舊版全落通用灰框）。
            # 類別語意推定，幾何/顏色/caption 為解析值。
            if cls in ("VBX:MhFileList", "VBX:SSFile", "VBX:SSDir",
                       "VBX:Editor", "VBX:MhInput"):
                _ibs = app.get("border_style")
                if _ibs is None:
                    _ibs = app.get("border_style_default")
                # 第三十二輪 D：清單面照 BackColor 有效值填底
                # （缺存預設白，MODEL 槽證實）
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="" if _ibs == 0 else "black", tags=tag)
                _lh = max(12, self._text_measure(font, "Ag")[1])
                _row = y0 + 2
                while _row + _lh < y1 - 2:
                    canvas.create_line(x0 + 3, _row + _lh - 3,
                                       x1 - 3, _row + _lh - 3,
                                       fill="#e0e0e0", tags=tag)
                    _row += _lh
            elif cls == "VBX:SSDrive":
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "white",
                                        outline="black", tags=tag)
                _bw = max(12, min(18, y1 - y0))
                canvas.create_rectangle(x1 - _bw, y0, x1, y1,
                                        fill="#c0c0c0", outline="black",
                                        tags=tag)
                canvas.create_polygon(
                    x1 - _bw / 2 - 4, (y0 + y1) / 2 - 2,
                    x1 - _bw / 2 + 4, (y0 + y1) / 2 - 2,
                    x1 - _bw / 2, (y0 + y1) / 2 + 3,
                    fill="black", tags=tag)
            elif cls in ("VBX:MhSpread", "VBX:MHChart",
                         "VBX:Mh3dCalendar"):
                # 第三十八輪 D GUI 段：底色/邊框照解析有效值
                _sbs = app.get("border_style")
                if _sbs is None:
                    _sbs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="" if _sbs == 0 else "black", tags=tag)
                for _k in range(1, 6):
                    gx = x0 + (x1 - x0) * _k / 6
                    gy = y0 + (y1 - y0) * _k / 6
                    canvas.create_line(gx, y0, gx, y1,
                                       fill="#c0c0c0", tags=tag)
                    canvas.create_line(x0, gy, x1, gy,
                                       fill="#c0c0c0", tags=tag)
                canvas.create_rectangle(
                    x0, y0, x1, y0 + min(16, (y1 - y0) / 6),
                    fill="#c0c0c0", outline="", tags=tag)
            elif cls in ("VBX:csPicture", "VBX:ImageMan"):
                _ibs = app.get("border_style")
                if _ibs is None:
                    _ibs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#e8e8e8",
                    outline="" if _ibs == 0 else "black", tags=tag)
                canvas.create_line(x0, y0, x1, y1, fill="#a0a0a0",
                                   tags=tag)
                canvas.create_line(x0, y1, x1, y0, fill="#a0a0a0",
                                   tags=tag)
            elif cls in ("VBX:MhState", "VBX:MhTool", "VBX:MhCommand"):
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "#c0c0c0",
                                        outline="black", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                                   fill="#404040", tags=tag)
                canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                                   fill="#404040", tags=tag)
            elif cls in ("VBX:HMeter", "VBX:Gauge"):
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="black", tags=tag)
                if (x1 - x0) >= (y1 - y0):
                    canvas.create_rectangle(
                        x0 + 2, y0 + 2, x0 + (x1 - x0) / 2, y1 - 2,
                        fill="#3050a0", outline="", tags=tag)
                else:
                    canvas.create_rectangle(
                        x0 + 2, (y0 + y1) / 2, x1 - 2, y1 - 2,
                        fill="#3050a0", outline="", tags=tag)
            elif cls == "VBX:VideoSoftIndexTab":
                # 第三十八輪 D GUI 段：BorderWidth47 線寬
                _ibw = app.get("border_width")
                if _ibw is None:
                    _ibw = app.get("border_width_default") or 0
                canvas.create_rectangle(
                    x0, y0 + 14, x1, y1, fill=back or "#c0c0c0",
                    outline="#808080" if _ibw else "",
                    width=max(1, min(5, _ibw)), tags=tag)
                canvas.create_rectangle(
                    x0, y0, x0 + min(90, x1 - x0), y0 + 14,
                    fill=back or "#c0c0c0",
                    outline="#808080" if _ibw else "",
                    width=max(1, min(5, _ibw)), tags=tag)
            elif cls == "VBX:VBAScroll":
                canvas.create_rectangle(x0, y0, x1, y1, fill="#e8e8e8",
                                        outline="black", tags=tag)
                canvas.create_rectangle(
                    x0, y0, x1, y0 + min(16, (y1 - y0) / 2),
                    fill="#c0c0c0", outline="black", tags=tag)
                canvas.create_rectangle(
                    x0, y1 - min(16, (y1 - y0) / 2), x1, y1,
                    fill="#c0c0c0", outline="black", tags=tag)
            elif cls == "VBX:vsPrinter":
                _vbs = app.get("border_style")
                if _vbs is None:
                    _vbs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="" if _vbs == 0 else "black", tags=tag)
                canvas.create_rectangle(x0 + 6, y0 + 6, x1 - 6, y1 - 6,
                                        fill="", outline="#c0c0c0",
                                        tags=tag)
            elif cls == "VBX:StatusBar":
                canvas.create_rectangle(x0, y0, x1, y1, fill="#c0c0c0",
                                        outline="#808080", tags=tag)
                canvas.create_line(x0, y0 + 1, x1, y0 + 1,
                                   fill="white", tags=tag)
            else:  # CurTimeCtl 時鐘標籤
                # 第三十八輪 D GUI 段：Border14 邊框
                _cbs = app.get("border_style")
                if _cbs is None:
                    _cbs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#c0c0c0",
                    outline="" if _cbs == 0 else "#808080", tags=tag)
            if label:
                canvas.create_text(
                    x0 + 3, y0 + 2, anchor="nw",
                    text=self._clip_single(label, font, x1 - x0 - 6),
                    font=font, fill=fore, tags=tag)
            elif not clean:
                canvas.create_text(
                    x0 + 3, y1 - 3, anchor="sw",
                    text=self._clip_single(
                        f"{ctl['name']} {cls}", font, x1 - x0 - 6),
                    font=("Microsoft JhengHei UI", -10),
                    fill="#606060", tags=tag)
        else:
            _gbs = app.get("border_style")
            if _gbs is None:
                _gbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="" if _gbs == 0 else "#808080",
                dash=() if clean else (4, 2), tags=tag)
            # 第十六輪：有 caption 顯示 caption（左上小標截斷，
            # 避免窄控制項名稱逐字直排）；無 caption 才顯示名稱
            if caption:
                canvas.create_text(
                    x0 + 3, y0 + 3, anchor="nw",
                    text=self._wrap_clip(caption, font,
                                         max(x1 - x0 - 6, 1),
                                         max(y1 - y0 - 6, 1)),
                    font=font, fill=fore, tags=tag)
                if not clean:
                    canvas.create_text(
                        x0 + 3, y1 - 3, anchor="sw",
                        text=f"{ctl['name']} {cls}"[:40],
                        font=("Microsoft JhengHei UI", -10),
                        fill="#606060",
                        width=max(x1 - x0 - 6, 10), tags=tag)
            else:
                if not clean:
                    canvas.create_text(
                        x0 + 3, y0 + 3, anchor="nw",
                        text=f"{ctl['name']}\n{cls or '未知類別'}"[:60],
                        font=("Microsoft JhengHei UI", -10),
                        fill="#606060",
                        width=max(x1 - x0 - 6, 10), tags=tag)
        # 第十五輪 C：Visible=False 通用虛框明標（與 MhInvisible
        # 處理一致，設計時仍可見其位置）；Enabled=False 灰虛框
        # （文字已灰化，見 fore 處理）。
        if not clean and app.get("visible") is False \
                and cls != "VBX:MhInvisible":
            canvas.create_rectangle(x0, y0, x1, y1, fill="",
                                    outline="#808080", dash=(4, 2),
                                    tags=tag)
            canvas.create_text(x0 + 3, y0 + 3, anchor="nw",
                               text="（Visible=False）",
                               font=font, fill="#808080", tags=tag)
        elif not clean and app.get("enabled") is False:
            canvas.create_rectangle(x0, y0, x1, y1, fill="",
                                    outline="#a0a0a0", dash=(2, 2),
                                    tags=tag)
        if not clean and ctl.get("outside_form"):
            canvas.create_rectangle(x0 - 2, y0 - 2, x1 + 2, y1 + 2,
                                    fill="", outline="#c00000",
                                    dash=(4, 2), tags=tag)
        canvas.tag_bind(tag, "<Button-1>",
                        lambda _e, c=ctl: self._on_control_click(c))

    def _on_control_click(self, ctl):
        if self.preview_current:
            self._set_text(self.preview_prop,
                           control_property_text(self.preview_current, ctl))
            self.set_status(f"控制項：{ctl['name']}"
                            f"（{ctl.get('class_name') or '未知類別'}，推定）")


    def _fill_symbols(self, report):
        self.symbols_tree.delete(*self.symbols_tree.get_children())
        for module, name, off, hash_, flag in symbols_rows(report):
            self.symbols_tree.insert(
                "", "end",
                values=(module, name,
                        f"0x{off:x}" if isinstance(off, int) else off,
                        f"0x{hash_:x}" if isinstance(hash_, int) else hash_,
                        flag))

    def on_tree_select(self, _event=None):
        if not self.report:
            return
        selection = self.tree.selection()
        if not selection:
            return
        values = self.tree.item(selection[0], "values")
        if not values or len(values) < 2 or values[1] == "":
            return  # 點到模組節點
        module_index, proc_name = int(values[0]), values[1]
        lines = pseudo_for_proc(self.report, module_index, proc_name)
        if lines is None:
            self._set_text(self.pseudo_text,
                           f"程序「{proc_name}」沒有偽 Basic 還原結果。")
        else:
            self._set_text(self.pseudo_text, "\n".join(lines))
        # 切到偽 Basic 分頁
        for tab_id in self.notebook.tabs():
            if self.notebook.tab(tab_id, "text") == "偽 Basic":
                self.notebook.select(tab_id)
                break
        self.set_status(f"顯示程序：{proc_name}")

    def _on_tab_changed(self, _event=None):
        # 原始 JSON 延遲載入，避免解碼完成時卡 UI
        if self.report and not self._json_loaded:
            current = self.notebook.tab(self.notebook.select(), "text")
            if current == "原始 JSON":
                self._set_text(self.json_text,
                               json.dumps(self.report, ensure_ascii=False,
                                          indent=1))
                self._json_loaded = True

    def _current_text_widget(self):
        current = self.notebook.tab(self.notebook.select(), "text")
        return {
            "總覽報告": self.overview_text,
            "偽 Basic": self.pseudo_text,
            "常數表": self.constants_text_w,
            "表單/Declare": self.forms_text_w,
            "原始 JSON": self.json_text,
        }.get(current)

    def on_search(self):
        needle = self.search_var.get()
        if not needle:
            self.search_info.configure(text="請輸入搜尋文字。")
            return
        widget = self._current_text_widget()
        if widget is None:
            self.search_info.configure(
                text="符號表/表單預覽分頁不支援文字搜尋；搜尋適用於文字分頁。")
            return
        start = self._search_pos.get(widget, "1.0")
        pos = widget.search(needle, start, stopindex="end", nocase=True)
        if not pos:  # 繞回開頭
            pos = widget.search(needle, "1.0", stopindex="end", nocase=True)
            if not pos:
                self.search_info.configure(text=f"找不到「{needle}」。")
                return
            self.search_info.configure(text="已繞回開頭繼續搜尋。")
        else:
            self.search_info.configure(text="")
        end = f"{pos}+{len(needle)}c"
        widget.tag_remove("search_hit", "1.0", "end")
        widget.tag_add("search_hit", pos, end)
        widget.see(pos)
        widget.mark_set("insert", end)
        self._search_pos[widget] = end

    def on_clear_search(self):
        for widget in (self.overview_text, self.pseudo_text,
                       self.constants_text_w, self.forms_text_w,
                       self.json_text):
            widget.tag_remove("search_hit", "1.0", "end")
            self._search_pos[widget] = "1.0"
        self.search_info.configure(text="")

    def on_export_project(self):
        if not self.report or not self.exe_path:
            self.messagebox.showwarning("尚未解碼", "請先完成解碼再匯出專案。")
            return
        out_dir = self.filedialog.askdirectory(title="選擇專案匯出資料夾")
        if not out_dir:
            return
        try:
            stats = core.export_project(self.exe_path, self.report, out_dir)
        except Exception as exc:
            self.messagebox.showerror("專案匯出失敗", f"無法匯出專案：\n{exc}")
            return
        self.set_status("專案已匯出至：" + out_dir)
        # v23-C：顯示專案檔/FRX/VBX 引用統計，並明標 IDE 未實測
        frx_n = len(stats.get("frx_entries") or [])
        vbx = stats.get("vbx_files") or []
        ocx = stats.get("ocx_objects") or []
        self.messagebox.showinfo(
            "專案匯出完成",
            "已匯出至：\n" + out_dir +
            "\n專案檔：" + str(stats.get("project_file") or "") +
            "\n表單 %s、控制項 %s、圖片 %s、FRX 記錄 %s" % (
                stats.get("forms"), stats.get("controls"),
                stats.get("pictures"), frx_n) +
            ("\nVBX 引用：" + "、".join(vbx) if vbx else "") +
            ("\nOCX Object：" + "、".join(o[3] for o in ocx)
             if ocx else "") +
            "\n（附 復原報告.md，生成名/推定/遺失逐項明標；"
            "VB3/VB6 IDE 實開未測，不保證可直接開啟）")

    def on_export(self):
        if not self.report:
            self.messagebox.showwarning("尚未解碼", "請先完成解碼再匯出報告。")
            return
        out_dir = self.filedialog.askdirectory(title="選擇匯出資料夾")
        if not out_dir:
            return
        try:
            paths = export_report(self.report, out_dir)
        except Exception as exc:
            self.messagebox.showerror("匯出失敗", f"無法寫入報告：\n{exc}")
            return
        self.set_status("報告已匯出：" + "、".join(os.path.basename(p)
                                                  for p in paths))
        self.messagebox.showinfo(
            "匯出完成",
            "已寫入以下檔案：\n" + "\n".join(paths))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    initial_exe = argv[0] if argv else None
    tk, _ttk, _fd, _mb = _import_tk()
    if tk is None:
        print("此 Python 環境沒有 tkinter，無法開啟圖形介面。")
        print("請改用命令列版：python3 vb1_decoder.py <VB程式.exe> --out 報告目錄")
        return 1
    root = tk.Tk()
    Vb1GuiApp(root, initial_exe=initial_exe)
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
