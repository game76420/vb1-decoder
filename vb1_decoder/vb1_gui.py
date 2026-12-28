#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VB1/VB2/VB3 萬用解碼器 — 繁體中文圖形介面（tkinter/ttk，純標準函式庫）

用法：
    python3 vb1_gui.py                # 開啟 GUI
    python3 vb1_gui.py <VB程式.exe>  # 開啟 GUI 並預載該檔案

說明：
    - 本介面只做靜態分析，絕不執行被解碼的 exe/dll。
    - 解碼核心為同目錄的 vb1_decoder.py（import 呼叫，不修改核心）。
    - 依 NE import 判定 VB1/VB2/VB3，自動尋找 exe 同目錄對應
      vbrun100/200/300.dll（不分大小寫），配錯版 runtime 不使用。
"""

import json
import os
import queue
import sys
import threading

# 確保能 import 同目錄的 vb1_decoder（從任何工作目錄啟動都可以）
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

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
    """報告的 VB 版本（1/2/3），非支援回 None。舊報告以 is_vb1 推斷。"""
    if not report:
        return None
    if report.get("vb_version") in (1, 2, 3):
        return report["vb_version"]
    if report.get("is_vb1"):
        return 1
    return None


def is_supported_report(report):
    """是否為支援版本（VB1/VB2/VB3）。只看版本欄位，
    不以「有 modules」fallback（VB2/VB3 也有 modules）。"""
    return report_vb_version(report) in (1, 2, 3)


def is_vb1_report(report):
    """判斷解碼報告是否為 VB1 程式（嚴格看版本，不看 modules）。"""
    return report_vb_version(report) == 1


def non_vb1_message(exe_path, report=None):
    """非支援版本檔案的友善錯誤訊息（函式名保留相容）。"""
    name = os.path.basename(exe_path or "（未命名檔案）")
    imported = ""
    if report:
        mods = (report.get("ne") or {}).get("imported_modules") or []
        if mods:
            imported = "\n此檔案匯入的模組：" + "、".join(str(m) for m in mods)
        if report.get("vb_runtime_import"):
            imported += "\n偵測到的 VB runtime：" + str(report["vb_runtime_import"])
    return (
        f"「{name}」看起來不是 Visual Basic 1.0/2.0/3.0 程式。\n\n"
        "本解碼器支援匯入 VBRUN100/200/300 的 VB1/VB2/VB3 程式"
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
        return "尚未解碼。請先開啟 VB1/VB2/VB3 程式（.exe），再按「開始解碼」。"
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
        if ver == 1 and t.get("pseudo_statements"):
            _n = t["pseudo_statements"]
            lines.append(
                f"VB1 三口徑（口徑變嚴非退步）：寬鬆（舊）"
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
    if ver not in (2, 3):
        return "VB1 表單/控制項資訊見總覽與符號表分頁。"
    lines = []
    for form in report.get("forms") or []:
        lines.append(f"=== 表單 {form.get('name')}（RCDATA id"
                     f"{form.get('rcdata_id')}） ===")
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
        events = form.get("events") or []
        if events:
            lines.append("事件參照（參照證實，事件名推定）：")
            for e in events:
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

        root.title("VB1/VB2/VB3 萬用解碼器")
        root.geometry("1180x760")
        root.minsize(900, 560)

        self._setup_style()
        self._build_toolbar()
        self._build_searchbar()
        # 狀態列先 pack（side=bottom），避免主區域 expand 把它擠出視窗
        self._build_statusbar()
        self._build_main()

        self.set_status("就緒：請開啟 VB1/VB2/VB3 程式（.exe）。本工具只做靜態分析，不執行目標程式。")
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
        self.export_btn.grid(row=0, column=4)

        ttk.Label(bar, text="Runtime：").grid(row=1, column=0, sticky="e", pady=(6, 0))
        self.runtime_var = tk.StringVar()
        ttk.Entry(bar, textvariable=self.runtime_var).grid(
            row=1, column=1, sticky="ew", padx=(2, 6), pady=(6, 0))
        ttk.Button(bar, text="指定 runtime dll…",
                   command=self.on_open_runtime).grid(
            row=1, column=2, padx=(0, 6), pady=(6, 0))
        ttk.Label(bar, text="留空自動尋找 exe 同目錄對應 vbrun100/200/300.dll",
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

    # -- 小工具 ----------------------------------------------------------
    def set_status(self, text):
        self.status_label.configure(text=text)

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
        ver_text = f"VB{ver}（{vb_runtime}）" if ver else "非 VB1/VB2/VB3"
        if runtime:
            self.runtime_var.set(runtime)
            self.set_status(f"已選擇 {os.path.basename(path)}（{ver_text}），"
                            f"自動找到 runtime：{os.path.basename(runtime)}")
        else:
            self.runtime_var.set("")
            need = core.VB_RUNTIME_FILES.get(ver, "vbrun100/200/300.dll")
            self.set_status(f"已選擇 {os.path.basename(path)}（{ver_text}）；"
                            f"同目錄找不到 {need}，可手動指定"
                            + ("（VB2/VB3 無 runtime token 層未解碼）。"
                               if ver in (2, 3) else "或直接解碼（覆蓋率可能降低）。"))
        self.decode_btn.configure(state="normal")

    # -- 事件 ------------------------------------------------------------
    def on_open_exe(self):
        path = self.filedialog.askopenfilename(
            title="開啟 VB1/VB2/VB3 程式",
            filetypes=[("VB 程式 (*.exe)", "*.exe"), ("所有檔案", "*.*")])
        if path:
            self.set_exe(path)

    def on_open_runtime(self):
        path = self.filedialog.askopenfilename(
            title="指定 vbrun100/200/300.dll",
            filetypes=[("runtime dll", "*.dll"), ("所有檔案", "*.*")])
        if path:
            self.runtime_var.set(path)
            self.set_status(f"Runtime 已指定：{path}")

    def on_decode(self):
        exe = self.exe_var.get().strip()
        if not exe or not os.path.isfile(exe):
            self.messagebox.showwarning(
                "尚未選擇檔案", "請先按「開啟檔案…」選擇 VB1/VB2/VB3 程式（.exe）。")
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
                        "可能原因：檔案不是 VB1/VB2/VB3 程式、檔案損壞，"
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
                           "此檔案不是 VB1/VB2/VB3 程式，沒有偽 Basic 可顯示。")
            self._set_text(self.constants_text_w,
                           "此檔案不是 VB1/VB2/VB3 程式，沒有常數表。")
            self._set_text(self.forms_text_w,
                           "此檔案不是 VB1/VB2/VB3 程式，沒有表單資訊。")
            self._set_text(self.json_text, json.dumps(report, ensure_ascii=False,
                                                      indent=1))
            self._json_loaded = True
            self._fill_tree(report)
            self._fill_symbols(report)
            self.export_btn.configure(state="disabled")
            self.set_status("完成：此檔案不是 VB1/VB2/VB3 程式（完成度 0%）。")
            self.messagebox.showinfo("不是 VB1/VB2/VB3 程式",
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
        self.export_btn.configure(state="normal")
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
            for proc in mod.get("procs") or []:
                name = proc_display_name(proc)
                self.tree.insert(parent, "end", text=name,
                                 values=(mi, name))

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
                text="符號表分頁請用表格捲動查看；搜尋適用於文字分頁。")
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
