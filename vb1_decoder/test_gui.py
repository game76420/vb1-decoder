#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VB1/VB2/VB3 解碼器 GUI 測試：純邏輯 + (有顯示環境時) UI 建構與流程。

用法：
    python3 test_gui.py            # 邏輯測試（不需顯示）
    xvfb-run -a python3 test_gui.py  # 含 UI 建構/流程測試
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import vb1_gui as gui

PASS = FAIL = 0


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name} {detail}")
    else:
        FAIL += 1
        print(f"FAIL {name} {detail}")


def find_rodent():
    for cand in (
        os.path.join(HERE, "work_v3", "orig", "rodent.exe"),
        os.path.join(HERE, "..", "..", "work", "coord", "rodent.exe"),
    ):
        if os.path.isfile(cand):
            return os.path.abspath(cand)
    return None


def logic_tests():
    rodent = find_rodent()
    check("找到 rodent.exe 樣本", rodent is not None, rodent or "")
    if not rodent:
        return None
    runtime = gui.find_runtime(rodent)
    check("自動找到同目錄 vbrun100.dll", runtime is not None
          and os.path.basename(runtime).lower() == "vbrun100.dll", runtime or "")
    check("不存在目錄 runtime 回 None",
          gui.find_runtime("/nonexistent-dir-xyz/foo.exe") is None)

    report = gui.decode_file(rodent, runtime)
    check("rodent 是 VB1", gui.is_vb1_report(report))
    percent = report["completion"]["percent"]
    check("完成度 > 95%", percent > 95, f"{percent:.1f}%")
    rows = gui.completion_rows(report)
    check("完成度元件 7 項", len(rows) == 7, str([r[0] for r in rows]))
    check("元件權重合計 1.0", abs(sum(r[1] for r in rows) - 1.0) < 1e-9)

    overview = gui.overview_text(report)
    check("總覽含完成度", "解碼器完成度" in overview)
    check("總覽含模組清單", "模組清單" in overview)
    check("第九輪總覽含 VB1 Strict-A 三口徑",
          "Strict-A 同分母" in overview
          and "Strict-A 可執行分母" in overview
          and "口徑變嚴非退步" in overview
          and "completion_strict" in report
          and "completion_strict_exec" in report)

    constants = gui.constants_text(report)
    check("常數表含 mpitime", "mpitime" in constants)
    check("常數表含速度表值", "[2000, 1000, 500, 275, 180]" in constants)
    check("常數表含 Declare", "Declare" in constants)

    symbols = gui.symbols_rows(report)
    check("符號表非空", len(symbols) > 100, f"{len(symbols)} 列")

    pseudo = gui.pseudo_for_proc(report, 0, "LevelDraw")
    check("LevelDraw 偽 Basic 存在", bool(pseudo))
    check("偽 Basic 含 mplvlpery",
          any("mplvlpery" in line for line in (pseudo or [])))
    check("不存在程序回 None", gui.pseudo_for_proc(report, 0, "NoSuchProc") is None)

    with tempfile.TemporaryDirectory() as tmp:
        paths = gui.export_report(report, os.path.join(tmp, "out"))
        check("匯出 3 檔", len(paths) == 3
              and all(os.path.isfile(p) for p in paths),
              ", ".join(os.path.basename(p) for p in paths))

    # 非支援版本友善訊息 + modules fallback 回歸（有 modules 不是 VB1）
    fake = {"is_vb1": False, "modules": [],
            "ne": {"imported_modules": ["KERNEL32"]}}
    check("非支援判定", not gui.is_vb1_report(fake)
          and not gui.is_supported_report(fake))
    fake_mods = {"is_vb1": False, "vb_version": None,
                 "modules": [{"name": "X"}],
                 "ne": {"imported_modules": ["KERNEL"]}}
    check("有 modules 不 fallback 成 VB1",
          not gui.is_vb1_report(fake_mods)
          and not gui.is_supported_report(fake_mods))
    msg = gui.non_vb1_message("foo.exe", fake)
    check("非支援訊息友善且繁中", "不是 Visual Basic 1.0/2.0/3.0" in msg
          and "KERNEL32" in msg)

    # 第六輪：VB2/VB3 GUI 邏輯（樣本不在 repo 時 SKIP 明示）
    for ver, rel, rt_rel, form_name in (
            (2, "work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",
             "work_v6/runtime/VBRUN200.DLL", "Form1"),
            (3, "work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE",
             "work_v6/runtime/VBRUN300.DLL", "Form1")):
        exe = os.path.join(HERE, rel)
        rt = os.path.join(HERE, rt_rel)
        if not (os.path.isfile(exe) and os.path.isfile(rt)):
            print(f"SKIP VB{ver} GUI 樣本/runtime 不存在（{rel}）")
            continue
        check(f"VB{ver} find_runtime 版本參數",
              gui.find_runtime(exe, ver) is None)  # exe 同目錄無 dll
        rep = gui.decode_file(exe, rt)
        check(f"VB{ver} 支援判定（非 VB1）",
              gui.is_supported_report(rep) and not gui.is_vb1_report(rep)
              and gui.report_vb_version(rep) == ver)
        ov = gui.overview_text(rep)
        check(f"VB{ver} 總覽含版本與程序名 0%",
              f"VB 版本：VB{ver}" in ov and "程序名直接還原 0/" in ov)
        check(f"VB{ver} 完成度元件 7 項",
              len(gui.completion_rows(rep)) == 7)
        check(f"VB{ver} 符號表含控制項", len(gui.symbols_rows(rep)) > 0,
              f"{len(gui.symbols_rows(rep))} 列")
        first_mod = rep["modules"][0]
        first_proc = first_mod["procs"][0]["name"]
        pseudo = gui.pseudo_for_proc(rep, 0, first_proc)
        check(f"VB{ver} 程序樹偽 Basic 可用",
              bool(pseudo) and "推定" in pseudo[0], first_proc)
        ft = gui.forms_text(rep)
        check(f"VB{ver} 表單/Declare 分頁（caption/事件/Declare）",
              "caption" in ft and "事件參照" in ft and "Declare" in ft)
        check(f"VB{ver} 總覽含身分/真名與真呼叫",
              "描述子身分對應" in ov and "真呼叫對應" in ov)
        check(f"VB{ver} 第九輪總覽含結構化與間接命中",
              "結構化 If" in ov and "保留分支" in ov
              and "間接呼叫 id2 模板命中" in ov)
    return rodent


def ui_tests(rodent):
    tk, _ttk, _fd, _mb = gui._import_tk()
    if tk is None:
        print("SKIP UI 測試：無 tkinter")
        return
    try:
        root = tk.Tk()
    except Exception as exc:
        print(f"SKIP UI 測試：無顯示環境（{exc}）")
        return
    root.withdraw()
    app = gui.Vb1GuiApp(root)
    check("UI 建構完成", app.notebook is not None)
    tabs = [app.notebook.tab(t, "text") for t in app.notebook.tabs()]
    check("分頁籤齊全", tabs == ["總覽報告", "偽 Basic", "常數表",
                                 "表單/Declare", "符號表", "原始 JSON"],
          str(tabs))
    if rodent:
        app.set_exe(rodent)
        check("預載 exe 後解碼鈕啟用",
              str(app.decode_btn["state"]) == "normal")
        check("runtime 自動填入", "vbrun100" in app.runtime_var.get().lower())
        # 直接走完成回呼（背景執行緒路徑由邏輯測試覆蓋核心呼叫）
        report = gui.decode_file(rodent, gui.find_runtime(rodent))
        app._on_decode_done(rodent, report)
        check("完成度大字顯示", "%" in app.percent_label["text"],
              app.percent_label["text"])
        check("程序樹有模組節點", len(app.tree.get_children()) >= 4)
        check("符號表有列", len(app.symbols_tree.get_children()) > 100)
        # 點選 LevelDraw 程序
        target = None
        for mod_node in app.tree.get_children():
            for child in app.tree.get_children(mod_node):
                if app.tree.item(child, "text") == "LevelDraw":
                    target = child
        check("程序樹找到 LevelDraw", target is not None)
        if target:
            app.tree.selection_set(target)
            app.on_tree_select()
            content = app.pseudo_text.get("1.0", "end")
            check("點程序顯示偽 Basic", "LevelDraw" in content
                  and "mplvlpery" in content)
        # 搜尋
        app.search_var.set("mplvlpery")
        app.on_search()
        check("搜尋有標記",
              len(app.pseudo_text.tag_ranges("search_hit")) == 2)
        app.on_clear_search()
        check("清除搜尋標記",
              len(app.pseudo_text.tag_ranges("search_hit")) == 0)
    root.destroy()


def main():
    rodent = logic_tests()
    ui_tests(rodent)
    print(f"\n{PASS} PASS / {FAIL} FAIL")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
