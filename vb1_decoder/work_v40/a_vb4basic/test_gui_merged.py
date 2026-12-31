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
sys.path.insert(0, os.path.join(HERE, "merged"))  # 指向合併版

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
        os.path.join(HERE, "..", "..", "work_v3", "orig", "rodent.exe"),
        os.path.join(HERE, "..", "..", "..", "..", "work", "coord", "rodent.exe"),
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

    # 第十一輪：表單預覽邏輯（VB1 老鼠）
    forms = gui.form_preview_data(report, rodent)
    check("VB1 表單預覽 3 張表單", len(forms) == 3,
          str([f["name"] for f in forms]))
    check("VB1 表單幾何全有", all(f["geometry"] for f in forms),
          str([f["geometry"] for f in forms]))
    form1 = forms[0]
    by_name = {c["name"]: c for c in form1["controls"]}
    check("VB1 pixTime 幾何", by_name["pixTime"]["geometry"] == [3000, 0, 480, 480],
          str(by_name.get("pixTime")))
    check("VB1 fld VBX 幾何（第十三輪 C 已解）",
          by_name["fld"]["geometry"] is not None
          and "VBX" in (by_name["fld"]["class_name"] or ""))
    check("VB1 選單 caption 與缺漏原因",
          by_name["zGame"]["caption"] == "&Game"
          and "選單" in (by_name["zGame"]["missing"] or ""))
    check("VB1 Form2 Ok 按鈕幾何",
          {c["name"]: c for c in forms[1]["controls"]}["Ok"]["geometry"]
          == [240, 960, 975, 375])
    check("幾何合理性拒絕雜值（表單外座標第十二輪起接受另標）",
          not gui._fp_valid_geometry([0, 0, 0, 375])
          and not gui._fp_valid_geometry([0, 0, 99999, 375])
          and gui._fp_valid_geometry([255, 17412, 28271, 1125],
                                     [0, 0, 7440, 5835])
          and gui._fp_valid_geometry([240, 960, 975, 375]))
    # 第十四輪 D：VB1 選單階層/分隔線/快捷鍵/陣列實例
    _menus = [c for c in form1["controls"] if c.get("menu")]
    _by = {}
    for _c in _menus:
        _by.setdefault(_c["name"], []).append(_c)
    check("第十四輪 D VB1 選單階層",
          _by["zGame"][0]["menu_level"] == 0
          and _by["uNew"][0]["menu_level"] == 1
          and _by["zSpeed"][0]["menu_level"] == 0
          and _by["uSize"][0]["menu_level"] == 1,
          str([(c["name"], c.get("menu_level")) for c in _menus]))
    check("第十四輪 D VB1 分隔線 caption '-' 與 Shortcut F2",
          _by["zSep0"][0]["caption"] == "-"
          and _by["zSep0"][0]["menu"]["separator"] is True
          and _by["uNew"][0]["menu"]["shortcut"] == "F2")
    check("第十四輪 D VB1 陣列選單逐實例 array_index",
          [c["array_index"] for c in _by["uSize"]] == [0, 1]
          and [c["array_index"] for c in _by["uSpeed"]]
          == [0, 1, 2, 3, 4])
    check("第十五輪 C 選單屬性文字（階層/Visible 定案）",
          "選單階層" in gui.control_property_text(form1, _by["uNew"][0])
          and "Visible=True" in gui.control_property_text(
              form1, _by["uNew"][0])
          and _by["uSize"][0]["menu"]["visible"] is False
          and "Visible=False" in gui.control_property_text(
              form1, _by["uSize"][0]))
    check("第十四輪 D VBX 屬性文字近似明標",
          "VBX 外觀" in gui.control_property_text(form1, by_name["fld"])
          and "近似" in gui.control_property_text(form1, by_name["fld"]))
    check("控制項屬性文字含推定與 twips",
          "twips" in gui.control_property_text(form1, by_name["pixTime"])
          and "推定" in gui.control_property_text(form1, by_name["pixTime"]))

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
        exe = os.path.join(HERE, "..", "..", rel)
        rt = os.path.join(HERE, "..", "..", rt_rel)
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
        pforms = gui.form_preview_data(rep, exe)
        _fn, _gn, _total, _drawn = gui.form_preview_summary(pforms)
        check(f"VB{ver} 表單預覽有表單與有座標控制項",
              _fn > 0 and _gn > 0 and _drawn > 0,
              f"forms={_fn} geom_forms={_gn} controls={_total} drawn={_drawn}")
        check(f"VB{ver} 預覽幾何皆合理（雜值已棄）",
              all(gui._fp_valid_geometry(c["geometry"], f["geometry"])
                  for f in pforms for c in f["controls"] if c["geometry"]))
        check(f"VB{ver} 第十二輪預覽逐實例（陣列/選單/空名槽欄位）",
              all("array_index" in c and "missing" in c
                  for f in pforms for c in f["controls"])
              and _total >= _drawn,
              f"controls={_total} drawn={_drawn}")
        check(f"VB{ver} 第九輪總覽含結構化與間接命中",
              "結構化 If" in ov and "保留分支" in ov
              and "間接呼叫 id2 模板命中" in ov)

    # 第十四輪 A：tile/src_rect 繪製與模式屬性文字
    _rgba = bytes([255, 0, 0, 255, 0, 255, 0, 255,
                   0, 0, 255, 255, 255, 255, 255, 255])
    _png = gui._fp_picture_png(_rgba, 2, 2, 4, 4, "tile")
    check("第十四輪 A tile 平鋪 PNG", _png[:8] == b"\x89PNG\r\n\x1a\n")
    _png2 = gui._fp_picture_png(_rgba, 2, 2, 1, 1, "stretch",
                                src_rect=(1, 0, 1, 1))
    check("第十四輪 A GraphicCell src_rect 裁切 PNG",
          _png2[:8] == b"\x89PNG\r\n\x1a\n")
    _txt = gui.control_property_text({}, 
        {"name": "pc", "class_name": "VBX:PictureClip", "geometry": None,
         "caption": None, "pictures": [],
         "picture_mode": {"kind": "pictureclip", "mode": "graphic-cell",
                          "rows": 5, "cols": 11, "cell_width": 32,
                          "cell_height": 32, "graphic_cell": 0,
                          "confidence": "推定", "evidence": "test"}})
    check("第十四輪 A PictureClip 屬性文字含 Rows/GraphicCell",
          "Rows=5" in _txt and "GraphicCell" in _txt, _txt)
    _txt = gui.control_property_text({}, 
        {"name": "im", "class_name": "Image", "geometry": None,
         "caption": None, "pictures": [],
         "picture_mode": {"kind": "image", "mode": "stretch",
                          "stretch": True, "prop_0a": 255,
                          "confidence": "證實", "evidence": "test"}})
    check("第十四輪 A Image 屬性文字含 Stretch", "Stretch：True" in _txt, _txt)
    _txt = gui.control_property_text({},
        {"name": "deck", "class_name": "VBX:MhCardDeck", "geometry": None,
         "caption": None, "pictures": [],
         "picture_mode": {"kind": "mhcarddeck", "mode": "card-back",
                          "card_back_effective": 0,
                          "card_back_name": "Red Checks",
                          "card_back_default": True, "face": "down",
                          "confidence": "證實", "evidence": "test"}})
    check("第十五輪 D MhCardDeck 屬性文字含真牌背名",
          "Red Checks" in _txt and "MHCARDS.DLL" in _txt, _txt)
    _txt = gui.control_property_text({},
        {"name": "rib", "class_name": "VBX:SSRibbon", "geometry": None,
         "caption": None, "pictures": [],
         "picture_mode": {"kind": "ssribbon", "mode": "stretch",
                          "autosize_name": "1 - Adjust Picture Size To Button",
                          "group_number": 0,
                          "confidence": "證實", "evidence": "test"}})
    check("第十五輪 D SSRibbon 屬性文字含 AutoSize",
          "Adjust Picture" in _txt, _txt)
    # 第十四輪 C2：Line 零寬高不丟棄、外觀屬性文字、z-order
    _line = gui._fp_finish_control(
        {"name": "ln", "class_name": "Line", "caption": None,
         "geometry": [100, 200, 0, 700],
         "line_points": [100, 200, 100, 900]})
    check("第十四輪 C2 垂直 Line 零寬保留",
          _line["geometry"] == [100, 200, 0, 700]
          and _line["missing"] is None, str(_line))
    _line2 = gui._fp_finish_control(
        {"name": "ln2", "class_name": "Line", "caption": None,
         "geometry": [100, 200, 800, 0],
         "line_points": [100, 200, 900, 200]})
    check("第十四輪 C2 水平 Line 零高保留",
          _line2["geometry"] is not None and _line2["missing"] is None,
          str(_line2))
    _app = gui._fp_appearance(
        bytes([1, 0, 2]) + b"Hi" + bytes([3])
        + (0xC0C0C0).to_bytes(4, "little") + bytes([5])
        + b"\x64\x00\x64\x00\xe8\x03\x77\x01"
        + bytes([20, 2, 0xFF, 0]), "Label")
    _txt = gui.control_property_text(
        {"name": "F"}, {"name": "lbl", "class_name": "Label",
                        "geometry": [100, 100, 1000, 375],
                        "caption": "Hi", "appearance": _app, "z_index": 7})
    check("第十四輪 C2 屬性文字含 BackColor/Alignment/z-order",
          "BackColor：#c0c0c0" in _txt and "Alignment：2" in _txt
          and "z-order：記錄序 #7" in _txt, _txt)
    check("第十四輪 C2 GUI/decoder 外觀解析一致",
          _app["back_color"] == "#c0c0c0" and _app["alignment"] == 2
          and _app["parse_ok"], str(_app))
    _mh = gui._fp_appearance(
        bytes([0xFF, 11]) + b"MhInvisible" + bytes([0xFF, 5])
        + b"\x00\x00\x00\x00\xf4\x01\xf4\x01"
        + bytes([12, 4, 0, 0xFF, 0]), "VBX:MhInvisible")
    check("第十四輪 C2 MhInvisible Visible=False（GUI）",
          _mh["visible"] is False and _mh["parse_ok"], str(_mh))
    # 第十五輪 E：幾何/z-order 證據進屬性文字與預覽資料
    _info = gui._fp_parse_control_stream(
        bytes([4, 0xFF, 0, 2]) + b"OK" + bytes([0xFF, 4])
        + b"\x96\x00\x2c\x01\xb0\x04\xc2\x01\x11\x00\x00")
    _ctl = {"name": "cmd", "class_name": "CommandButton",
            "geometry": _info["geometry"], "caption": "OK",
            "geometry_evidence": _info["geometry_evidence"],
            "z_index": 3}
    gui._fp_zorder_evidence([_ctl])
    _txt = gui.control_property_text({"name": "F"}, _ctl)
    check("第十五輪 E 屬性文字含幾何證據/邊距",
          "幾何證據：證實" in _txt and "幾何掃描：score" in _txt, _txt)
    _forms = gui.form_preview_data(report, rodent)
    _ctls = [c for f in _forms for c in f["controls"]
             if c.get("geometry")]
    check("第十五輪 E 預覽控制項帶 geometry/zorder 證據",
          bool(_ctls) and all(c.get("geometry_evidence")
                              and c.get("zorder_evidence")
                              for c in _ctls),
          f"{len(_ctls)} controls")
    check("第十五輪 E 表單帶 geometry_evidence",
          all(f.get("geometry_evidence") for f in _forms),
          str([f.get("name") for f in _forms]))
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
                                 "表單/Declare", "表單預覽", "符號表", "原始 JSON"],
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
        check("表單預覽清單有表單", app.preview_list.size() == 3,
              str(app.preview_list.size()))
        app.root.update_idletasks(); app.root.update()
        check("表單預覽畫布有繪圖物件",
              len(app.preview_canvas.find_all()) > 5,
              str(len(app.preview_canvas.find_all())))
        check("表單預覽缺漏清單有選單/VBX",
              app.preview_missing.size() > 0,
              str(app.preview_missing.size()))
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
