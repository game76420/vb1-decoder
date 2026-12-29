#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""表單預覽正確率量化口徑 v2 — 第十四輪修後量測（整合者同步鏡像）。

v1（研究員 E）量第十三輪基線，數據 baseline_preview.json，
腳本備份 measure_preview_v1_backup.py。v2 分母/headline 不變，
分級鏡像同步 A/B/C2/D 繪製分支（見 integrate_patch_measure.py）。

只讀量測，不改 decoder/GUI 繪製邏輯。量測對象是使用者實際看到的
預覽資料路徑：vb1_decoder.analyze() -> vb1_gui.form_preview_data()，
再依 vb1_gui._draw_preview/_draw_control 的繪製分支（鏡像判定，
GUI 改繪製分支時本檔 picture drawn/mode 鏡像須同步）分級。

口徑（詳見 preview_metric.md）：
- 每個維度先定義分母（適用實例），再把分母切成三桶：
  proven（證實）/ inferred（推定，含近似）/ unresolved（未解），
  三桶合計恆等於分母（腳本 assert）。
- 近似（硬編 palette/字型/邊框/圖片模式等）一律進 inferred，
  永不計 proven。
- 掃描式還原（幾何 marker 評分搜尋、表單 head 搜尋、字型名
  0x0C 掃描）進 inferred 並依分數/來源分帶；只有屬性槽錨定、
  長度前綴且格式驗證者（ff00 caption、圖片 payload 解碼、
  無圖哨兵）才計 proven。既有「座標 889/889」是覆蓋率
  （proven+inferred），與本口徑 proven 率不可直接比。
- 樣本/runtime 只靜態分析、絕不執行；不打包、不上傳。

樣本：主語料 31 支（VB1 11 + VB2 9 + VB3 11，清單同
work_v10/run_stats_v10.py 與 work_v13/run_stats_v13.py）+
盲測 8 支（第十一輪 4 + 第十三輪新盲測 4）。
輸出：preview_v14.json（同目錄；--out 可改）。
用法：python3 work_v14/measure_preview.py [--out PATH]
      [--code-dir DIR]  # 量指定目錄的 vb1_decoder.py/vb1_gui.py
                        # （如自 vb1-decoder-v13.zip 解出的第十三輪
                        # 本體，避免主檔已被下一輪改動時基線失真；
                        # 樣本仍自工作目錄讀，meta 記錄 code_dir
                        # 與兩檔 SHA-256）
      [--label TEXT]    # meta 標籤（預設第十四輪修後）
"""
import collections
import hashlib
import json
import os
import random
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))  # v24 C: c_form 下三層回解碼器根
CODE_DIR = ROOT  # 第十五輪整合主檔
if "--code-dir" in sys.argv:
    CODE_DIR = os.path.abspath(sys.argv[sys.argv.index("--code-dir") + 1])
sys.path.insert(0, CODE_DIR)
import vb1_decoder as D  # noqa: E402
import vb1_gui as G  # noqa: E402

RT = {1: "work_v3/orig/vbrun100.dll",
      2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
VB1 = [("rodent", "work_v3/orig/rodent.exe"),
       ("Jigsawed", "work_v3/samples/jigsawed/JIGSAWED.EXE"),
       ("Rattler", "work_v3/samples/rattler/RATTLER.EXE"),
       ("Filer", "work_v3/samples/filer/FILER.EXE"),
       ("Rockford", "work_v3/samples/rockford/ROCKFORD.EXE"),
       ("BBRRW", "work_v5/newsamples/samples/BBRRW.EXE"),
       ("FONTER", "work_v5/newsamples/samples/FONTER.EXE"),
       ("GAPS", "work_v5/newsamples/samples/GAPS.EXE"),
       ("SOTCALC", "work_v5/newsamples/samples/SOTCALC.EXE"),
       ("VBDIAL", "work_v5/newsamples/samples/VBDIAL.EXE"),
       ("WINWIS", "work_v5/newsamples/samples/WINWIS.EXE")]
VB23 = [("work_v6/samples/vb2/hangem/HANGEM.EXE", 2),
        ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE", 2),
        ("work_v6/samples/vb2/four-seasons/FS.EXE", 2),
        ("work_v6/samples/vb2/double-match/DBLMATCH.EXE", 2),
        ("work_v6/samples/vb2/neural-ned/NEDWORLD.EXE", 2),
        ("work_v6/samples/vb2/zanti/ZANTI05.EXE", 2),
        ("work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 2),
        ("work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE", 2),
        ("work_v7/blind/slgolf10/extracted/GOLF.EXE", 2),
        ("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 3),
        ("work_v6/samples/vb3/bogle/BOGLE.EXE", 3),
        ("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE", 3),
        ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3),
        ("work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE", 3),
        ("work_v6/samples/vb3/swatm/SWATM.EXE", 3),
        ("work_v6/samples/vb3/wintriv/WINTRIV.EXE", 3),
        ("work_v6/samples/vb3/bcryp/BCRYP.EXE", 3),
        ("work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE", 3),
        ("work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE", 3),
        ("work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE", 3)]
BLIND_OLD = [("PIM", "work_v11/blind/samples/win3_3dcal/extracted/PIM.EXE", 2),
             ("Subliminal",
              "work_v11/blind/samples/win3_sublim20/extracted/SUBLIMIN.EXE", 2),
             ("BubbleChart",
              "work_v11/blind/samples/BUBBLE20_ZIP/extracted/BUBBLES.EXE", 3),
             ("CalendarMaster",
              "work_v11/blind/samples/CALMAST_ZIP/extracted/CALMAST.EXE", 3)]
BLIND_NEW = [("PrintEnvelope",
              "work_v13/blind/samples/BENV232_ZIP/extracted/ENVELOPE.EXE", 2),
             ("Infothek",
              "work_v13/blind/samples/INFOTK15_ZIP/extracted/INFOTHEK.EXE", 3),
             ("HelpColr",
              "work_v13/blind/samples/HLPCOL_ZIP/extracted/HELPCOLR.EXE", 3),
             ("SimpleLauncher",
              "work_v13/blind/samples/SL20_ZIP/extracted/SL.EXE", 2)]

# ---- 適用性集合（分母定義；改集合 = 改口徑，須升版並重跑基線） ----
NONVISUAL = {"Menu", "Timer", "VBX:CommonDialog"}
CAPTION_BEARING = {"Label", "CommandButton", "CheckBox", "OptionButton",
                   "Frame", "VBX:SSCommand", "VBX:SSPanel", "VBX:SSFrame",
                   "VBX:SSCheck", "VBX:SSOption", "VBX:MhThreed"}
# 口徑 v4（第十六輪）：caption-bearing 擴充 Label3D/Mh3dButn/
# CGroupBox（caption 槽證據見 work_v16/gaps/report.md 與盲測報告）；
# 以環境變數 METRIC=v3 可重跑舊口徑並列對照。
import os as _os
METRIC_VER = _os.environ.get("METRIC", "v4")
if METRIC_VER == "v4":
    CAPTION_BEARING |= {"VBX:Label3D", "VBX:Mh3dButn", "VBX:CGroupBox"}
TEXT_BEARING = CAPTION_BEARING | {
    "TextBox", "ListBox", "ComboBox", "DriveListBox", "DirListBox",
    "FileListBox", "VBX:Grid", "VBX:GRAPH", "VBX:ClfFld100", "VBX:TxtWnd"}
# 邊框：視覺實例扣勾選/單選（方框/圓圈是字形非 BorderStyle 屬性）
BORDER_EXCLUDE = {"CheckBox", "OptionButton", "VBX:SSCheck", "VBX:SSOption"}
PICTURE_DRAW_CLASSES = {"PictureBox", "Image", "VBX:PictureClip",
                        "VBX:SSRibbon"}

HEADLINE = ["coord_control", "size_control", "caption_control",
            "color_render", "font_render", "border_render",
            "zorder_instance", "picture_mode", "menu_render"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class Metric:
    """單一維度：分母三桶 proven/inferred/unresolved + inferred 分帶。"""

    def __init__(self):
        self.proven = 0
        self.inferred = 0
        self.unresolved = 0
        self.breakdown = collections.Counter()

    def add(self, tier, band=None, n=1):
        assert tier in ("proven", "inferred", "unresolved"), tier
        setattr(self, tier, getattr(self, tier) + n)
        if band:
            self.breakdown[f"{tier}:{band}"] += n

    @property
    def denominator(self):
        return self.proven + self.inferred + self.unresolved

    def merge(self, other):
        self.proven += other.proven
        self.inferred += other.inferred
        self.unresolved += other.unresolved
        self.breakdown.update(other.breakdown)

    def to_dict(self):
        d = self.denominator

        def pct(x):
            return round(100.0 * x / d, 2) if d else None
        return {"denominator": d, "proven": self.proven,
                "inferred": self.inferred, "unresolved": self.unresolved,
                "proven_pct": pct(self.proven),
                "inferred_pct": pct(self.inferred),
                "unresolved_pct": pct(self.unresolved),
                "coverage_pct": pct(self.proven + self.inferred),
                "breakdown": dict(sorted(self.breakdown.items()))}


def geom_band(ctl):
    """幾何來源分帶。掃描式還原一律 inferred（見模組 docstring）。"""
    src = ctl.get("geometry_source") or ""
    m = re.search(r"score(\d+)", src)
    if src.startswith("marker") and m:
        s = int(m.group(1))
        return ("marker_score>=11" if s >= 11 else
                "marker_score8-10" if s >= 8 else "marker_score4-7")
    if src.startswith("anchored-prop"):
        return "anchored_prop_override"
    if src == "line-endpoints":
        return "line_endpoints_scan"
    if "pictureclip" in src:
        return "pictureclip_11_i32"
    return "source_unrecorded"


def geom_tier(ctl):
    """(tier, band)：第十五輪 E 幾何證據分級。證實=循序文法走完
    +錨定同意+pid 唯一；推定=文法未走完/歧義/純掃描；舊碼無
    證據欄時退回掃描推定（基線重跑相容）。"""
    ev = ctl.get("geometry_evidence") or {}
    conf = ev.get("confidence")
    band = geom_band(ctl)
    if conf == "證實":
        return "proven", "anchored_grammar_proven_" + band
    if conf == "推定":
        return "inferred", "anchored_or_scan_inferred_" + band
    if conf == "未解":
        return "unresolved", "geometry_evidence_unresolved"
    return "inferred", band


def caption_tier(ctl):
    """(tier, band)。ff00/menu-ff03 為長度前綴屬性槽 -> proven；
    標（推定）/陣列選單啟發式/來源未記錄（VB1 payload 丟棄
    caption_source）-> inferred；None -> unresolved（可能設計時
    本就空，現解析無法與未解區分）。"""
    cap = ctl.get("caption")
    if cap is None:
        return "unresolved", "caption_none"
    src = ctl.get("caption_source")
    if src in ("ff00", "ff00-ff-u16", "menu-ff03", "ff00-seq",
               "vbx-prop11-seq", "vbx-prop15-seq", "vbx-prop22-seq",
               "vbx-prop33-seq", "vbx-prop0-seq"):
        return "proven", src + ("_empty" if cap == "" else "")
    if src:
        return "inferred", src
    return "inferred", "source_unrecorded"


COLOR_FIELDS = ("back_color", "fore_color", "border_color",
                "fill_color")
# _draw_control 實際使用顏色欄位（鏡像；未列者繪製忽略該欄）
COLOR_USED = {
    "Label": ("back_color", "fore_color"),
    "CommandButton": ("back_color", "fore_color"),
    "Frame": ("back_color", "fore_color"),
    "CheckBox": ("back_color", "fore_color"),
    "OptionButton": ("back_color", "fore_color"),
    "TextBox": ("back_color", "fore_color"),
    "ListBox": ("back_color", "fore_color"),
    "ComboBox": ("back_color", "fore_color"),
    "DriveListBox": ("back_color", "fore_color"),
    "DirListBox": ("back_color", "fore_color"),
    "FileListBox": ("back_color", "fore_color"),
    "PictureBox": ("back_color",),
    "Image": ("back_color",),
    "Shape": ("border_color", "fill_color"),
    "Line": ("border_color",),
    "VBX:SSPanel": ("back_color", "fore_color"),
    "VBX:SSFrame": ("back_color", "fore_color"),
    "VBX:MhThreed": ("back_color", "fore_color"),
    "VBX:SSCommand": ("back_color", "fore_color"),
    "VBX:SSCheck": ("fore_color",),
    "VBX:SSOption": ("fore_color",),
    # 第二十五輪 C 鏡像同步（修前/修後同表；修前無欄位者自然
    # 落 approx，SSRibbon back 修前已 stored 證實且 GUI 已用，
    # 屬 v24 鏡像漏列，修前基線同步更正並於報告分開揭露）
    "VBX:SSRibbon": ("back_color",),
    "VBX:Label3D": ("back_color", "fore_color"),
    "VBX:MhCardDeck": ("back_color",),
    "VBX:Grid": ("back_color", "fore_color"),
    "VBX:VideoSoftElastic": ("back_color", "fore_color"),
    "VBX:VideoSoftIndexTab": ("back_color", "fore_color"),
    "VBX:CGroupBox": ("back_color",),
    "VBX:Spin": ("back_color",),
    "VBX:HMeter": ("back_color",),
    "VBX:MDIChild": ("back_color",),
    "VBX:Mh3dLabel": ("back_color", "fore_color"),
    "VBX:vsPrinter": ("back_color",),
}
# 第二十五輪 C：斜邊/邊框狀態類別的證實欄位（GUI 實際使用有效值）
BEVEL_FIELDS = {
    "VBX:SSPanel": ("bevel_outer", "bevel_inner"),
    "VBX:SSCommand": ("bevel_width", "outline"),
    "VBX:SSRibbon": ("bevel_width", "outline"),
    "VBX:SSFrame": ("shadow_style",),
    "VBX:Label3D": ("border_state", "border_thickness"),
    "VBX:VideoSoftElastic": ("bevel_outer", "bevel_inner"),
}
BORDER_STYLE_CLASSES = ("Label", "TextBox", "PictureBox", "Image",
                        "Shape", "Line", "VBX:Grid", "VBX:GRAPH",
                        "VBX:MMControl", "VBX:ImageMan",
                        "VBX:vsPrinter", "VBX:MDIChild",
                        "VBX:Mh3dLabel", "VBX:MhInput")


def color_tiers(app, cls):
    """(parse_tier, parse_band, used_tier, used_band)。第十五輪 B：
    儲存證實與預設證實分帶；預設色實際套繪計 render 證實，
    CommandButton/Label/Frame/CheckBox/OptionButton/Image 底色
    預設未套繪（塗色語意未證）不計。Shape used 含 back_color
    （B 槽位更正 2=Back/3=Border/15=Fill）。"""
    app = app or {}
    conf = app.get("confidence") or {}
    present = [f for f in COLOR_FIELDS if app.get(f) is not None]
    defaults = [f for f in COLOR_FIELDS
                if app.get(f + "_default") is not None]
    if any(conf.get(f) == "證實" for f in present):
        parse = ("proven", "stored_proven_field")
    elif defaults:
        parse = ("proven", "default_proven_not_stored")
    elif present:
        parse = ("inferred", "stored_inferred_field_only")
    else:
        parse = ("unresolved", app.get("color_classification")
                 or "no_color_field")
    used = COLOR_USED.get(cls, ())
    if cls == "Shape":
        used = ("back_color", "border_color", "fill_color")
    if any(app.get(f) is not None and conf.get(f) == "證實"
           for f in used):
        render = ("proven", "stored_color_used")
    elif any(f in defaults and not (
            f == "back_color" and cls in (
                "CommandButton", "Label", "Frame", "CheckBox",
                "OptionButton", "Image", "VBX:SSPanel",
                "VBX:SSFrame", "VBX:SSCommand", "VBX:Label3D",
                "VBX:MhThreed", "VBX:Mh3dLabel", "VBX:CGroupBox",
                "VBX:Spin", "VBX:HMeter", "VBX:MDIChild"))
            for f in used):
        render = ("proven", "default_color_used")
    elif any(app.get(f) is not None for f in used):
        render = ("inferred", "stored_inferred_used")
    elif defaults:
        render = ("inferred", "default_property_paint_inferred")
    else:
        render = ("inferred", "approx_hardcoded_palette")
    return parse + render


def is_placeholder(ctl):
    """GUI 補的空名槽/無記錄具名槽：非實例，不入任何分母，另計數。"""
    miss = ctl.get("missing") or ""
    return "空名槽" in miss or "無控制項記錄" in miss


def _slim_report(report):
    return {"vb_version": report.get("vb_version"),
            "is_vb1": report.get("is_vb1"),
            "totals": report.get("totals"),
            "completion": report.get("completion"),
            "forms": report.get("forms"),
            "modules": [{"name": m.get("name"),
                         "is_form": m.get("is_form"),
                         "rcdata_id": m.get("rcdata_id"),
                         "runtime_captions": m.get("runtime_captions")}
                        for m in report.get("modules") or []]}


def measure_sample(name, rel, version, group):
    exe = os.path.join(ROOT, rel)
    # 第十六輪：報告快取（forms 骨架/totals 不受預覽型別表影響；
    # 基線以第十五輪 GUI + 同一快取骨架量測，報告明標）
    _cache_dir = os.path.join(HERE, "report_cache")
    os.makedirs(_cache_dir, exist_ok=True)
    _key = hashlib.sha256(rel.encode()).hexdigest()[:16]
    _cache = os.path.join(_cache_dir, _key + ".json")
    if os.environ.get("USE_CACHE") == "1" and os.path.isfile(_cache):
        report = json.load(open(_cache, encoding="utf-8"))
    else:
        report = _slim_report(
            D.analyze(exe, os.path.join(ROOT, RT[version])))
        with open(_cache, "w", encoding="utf-8") as fh:
            json.dump(report, fh, ensure_ascii=False)
    forms = G.form_preview_data(report, exe)
    M = collections.defaultdict(Metric)
    C = collections.Counter()
    per_class = collections.defaultdict(collections.Counter)
    form_refs = []

    for form in forms:
        C["forms"] += 1
        fgeom = form.get("geometry")
        # 表單座標/尺寸：第十五輪 E head 錨定證據分級
        _fev = form.get("geometry_evidence") or {}
        _ftier = {"證實": "proven", "推定": "inferred"}.get(
            _fev.get("confidence"), "inferred" if fgeom else "unresolved")
        _fband = ("form_head_anchored_proven" if _ftier == "proven"
                  else "form_head_scan")
        if fgeom and fgeom[0] is not None and fgeom[1] is not None:
            M["coord_form"].add(_ftier, _fband)
        else:
            M["coord_form"].add("unresolved", "form_geometry_none")
        if fgeom and fgeom[2] and fgeom[3] and fgeom[2] > 0 and fgeom[3] > 0:
            M["size_form"].add(_ftier, _fband)
        else:
            M["size_form"].add("unresolved", "form_size_none_or_zero")
        # 表單 caption：來源未記錄；等於表單名含 fallback 歧義
        fcap = form.get("caption")
        if fcap is None:
            M["caption_form_parse"].add("unresolved", "caption_none")
            # 標題列仍以表單名 fallback 繪出（近似呈現）
            M["caption_form"].add(
                "inferred" if fgeom else "unresolved",
                "name_fallback_approx" if fgeom else "form_not_drawn")
        elif fcap == form.get("name"):
            M["caption_form_parse"].add(
                "inferred", "equals_name_fallback_ambiguous")
            M["caption_form"].add(
                "inferred", "equals_name_fallback_ambiguous")
        else:
            M["caption_form_parse"].add("inferred", "source_unrecorded")
            M["caption_form"].add("inferred", "source_unrecorded")
        # 表單顏色：C2 解析 Form BackColor 且客戶區實際使用；
        # 缺值才硬編 #c0c0c0 近似（標題列仍近似，不另計）
        _fapp = form.get("appearance") or {}
        _pt, _pb, _rt, _rb = color_tiers(
            _fapp, "Label")  # back/fore 兩欄口徑同表單客戶區
        M["color_parse"].add(_pt, _pb)
        if fgeom and _fapp.get("back_color") is not None:
            M["color_render"].add(
                "proven" if (_fapp.get("confidence") or {}).get(
                    "back_color") == "證實" else "inferred",
                "parsed_form_back_color_used")
        elif fgeom and _fapp.get("back_color_default") is not None:
            M["color_render"].add("proven", "default_form_back_used")
        elif fgeom:
            M["color_render"].add("inferred", "approx_hardcoded_form")
        else:
            M["color_render"].add("unresolved", "form_not_drawn")
        # 表單邊框樣式解析（推定；標題列/框近似不入 headline 分母）
        if _fapp.get("border_style") is not None:
            C["form_border_style_parsed"] += 1

        ctls = form.get("controls") or []
        drawn = []
        for ctl in ctls:
            if is_placeholder(ctl):
                miss = ctl.get("missing") or ""
                C["empty_slots" if "空名槽" in miss
                  else "no_record_named"] += 1
                continue
            cls = ctl.get("class_name") or ""
            geom = ctl.get("geometry")
            pc = per_class[cls or "(none)"]
            pc["instances"] += 1
            C["instances"] += 1
            if (ctl.get("name") or "").startswith("（空名"):
                C["empty_name_record"] += 1
            # 類別已知率（適用性分母的前提；映射表推定 -> inferred）
            if cls and not cls.startswith("未知"):
                M["class_known"].add(
                    "inferred",
                    "vbx_literal_name" if cls.startswith("VBX:")
                    else "class_code_mapped")
            else:
                M["class_known"].add("unresolved", "unknown_class")
                C["unknown_class"] += 1
            if cls.startswith("VBX:"):
                C["vbx_instances"] += 1

            if cls == "Menu":
                C["menus"] += 1
                pc["menu"] += 1
                tier, band = caption_tier(ctl)
                M["caption_menu"].add(tier, band)
                if (ctl.get("caption") or "").strip() == "-":
                    C["menu_separators"] += 1
                # D：選單列（level0）+點按下拉實際繪製；階層為
                # pop 演算法（全語料驗證，計推定不計證實）、
                # Checked/Shortcut 解析、Enabled 推定、Visible 未解
                _menu = ctl.get("menu")
                if _menu and ctl.get("menu_level") is not None:
                    M["menu_render"].add(
                        "inferred", "menu_bar_dropdown_drawn_state_inferred")
                    M["menu_hierarchy"].add(
                        "inferred", "level_pop_algorithm_validated")
                    M["menu_state"].add(
                        "inferred",
                        "checked_shortcut_visible_enabled_parsed")
                    if ctl.get("menu_level") == 0:
                        C["menu_level0_drawn"] += 1
                    if _menu.get("checked"):
                        C["menu_checked"] += 1
                    if _menu.get("shortcut"):
                        C["menu_shortcut"] += 1
                    if _menu.get("enabled") is False:
                        C["menu_enabled_false_inferred"] += 1
                else:
                    M["menu_render"].add("unresolved", "menu_not_parsed")
                    M["menu_hierarchy"].add("unresolved", "level_not_parsed")
                    M["menu_state"].add("unresolved", "state_not_parsed")
                M["menu_order"].add("inferred", "record_order_assumed")
                # Visible/Enabled 子指標（選單入分母）
                _mv = (_menu or {}).get("prop02_raw")
                _me = (_menu or {}).get("prop05_raw")
                # 第二十五輪 C：描述子 default=-1 預設證實
                # （menu dict confidence 欄；修前無欄落推定）
                _mvc = (_menu or {}).get("visible_confidence")
                _mec = (_menu or {}).get("enabled_confidence")
                M["visible_parse"].add(
                    "proven" if _mvc in ("證實", "預設證實") else
                    "inferred" if _menu else "unresolved",
                    "menu_visible_stored_proven" if _mv is not None
                    else "menu_visible_default_proven"
                    if _mvc == "預設證實"
                    else "menu_visible_default_inferred" if _menu
                    else "menu_not_parsed")
                M["enabled_parse"].add(
                    "proven" if _mec in ("證實", "預設證實") else
                    "inferred" if _menu else "unresolved",
                    "menu_enabled_stored_proven" if _me is not None
                    else "menu_enabled_default_proven"
                    if _mec == "預設證實"
                    else "menu_enabled_default_inferred" if _menu
                    else "menu_not_parsed")
                M["menu_visible"].add(
                    "proven" if _mvc in ("證實", "預設證實") else
                    "inferred" if _menu else "unresolved",
                    "stored_proven" if _mv is not None else
                    "default_proven" if _mvc == "預設證實" else
                    "default_inferred" if _menu else "not_parsed")
                M["menu_enabled"].add(
                    "proven" if _mec in ("證實", "預設證實") else
                    "inferred" if _menu else "unresolved",
                    "stored_proven" if _me is not None else
                    "default_proven" if _mec == "預設證實" else
                    "default_inferred" if _menu else "not_parsed")
                continue
            if cls in NONVISUAL:
                C["nonvisual"] += 1
                pc["nonvisual"] += 1
                continue

            # ---- 視覺實例 ----
            C["visual"] += 1
            pc["visual"] += 1
            if ctl.get("outside_form"):
                C["outside_form"] += 1
            if cls == "Line":
                C["line_instances"] += 1
                if not geom:
                    C["line_preview_geometry_none"] += 1
                    if ctl.get("line_points"):
                        # 記錄層有端點、GUI 因零寬/高被
                        # _fp_valid_geometry 丟棄（第十三輪基線實測）
                        C["line_points_present_but_not_drawn"] += 1
            if cls == "VBX:MhInvisible":
                # C2/D 合併保留一份：虛框+設計時不可見明標
                C["mhinvisible_dashed_design_time"] += 1
            if geom:
                pc["geometry"] += 1
                drawn.append(ctl)
            # 座標 / 尺寸（分開：零尺寸/缺高只傷尺寸）
            if geom and geom[0] is not None and geom[1] is not None:
                M["coord_control"].add(*geom_tier(ctl))
            else:
                M["coord_control"].add("unresolved",
                                       "geometry_none_" + (cls or "unknown"))
            if geom and geom[2] is not None and geom[3] is not None and (
                    (geom[2] > 0 and geom[3] > 0) or ctl.get("line_points")):
                M["size_control"].add(*geom_tier(ctl))
            elif geom:
                M["size_control"].add("unresolved", "size_zero_or_missing")
                C["size_zero_or_missing"] += 1
            else:
                M["size_control"].add(
                    "unresolved", "geometry_none_" + (cls or "unknown"))
            # caption（僅 caption-bearing 類別入分母）
            if cls in CAPTION_BEARING:
                tier, band = caption_tier(ctl)
                M["caption_parse"].add(tier, band)
                if tier == "unresolved" and geom:
                    # caption 未解但預覽以控制項名當標籤繪出（近似）
                    M["caption_control"].add(
                        "inferred", "name_label_fallback_approx")
                elif tier == "unresolved":
                    M["caption_control"].add("unresolved", "not_drawn")
                else:
                    M["caption_control"].add(tier, band)
                if ctl.get("caption") is not None:
                    pc["caption_present"] += 1
            elif geom and not ctl.get("caption"):
                # 非 caption 類別預覽以控制項名當標籤繪出（近似顯示）
                if cls not in ("Line", "Shape", "HScrollBar",
                               "VScrollBar"):
                    # Line/Shape/捲軸分支不繪名稱標籤（鏡像修正）
                    C["name_label_drawn"] += 1
            # 顏色：C2 循序解析欄位 + 繪製實際使用分級
            _app = ctl.get("appearance") or {}
            _pt, _pb, _rt, _rb = color_tiers(_app, cls)
            M["color_parse"].add(_pt, _pb)
            if geom:
                if _rb == "approx_hardcoded_palette" and cls in (
                        "VBX:SSPanel", "VBX:MhThreed") and \
                        (ctl.get("vbx") or {}).get("color03"):
                    # appearance 缺值時 D color03 fallback（同義不疊加）
                    M["color_render"].add(
                        "inferred", "vbx_color03_fallback_used")
                else:
                    M["color_render"].add(_rt, _rb)
            else:
                M["color_render"].add("unresolved", "not_drawn")
            # 字型：C2 名稱+大小循序解析（證實）且繪製使用，
            # 但字族替代（MS Sans->正黑體等）+樣式 flag 推定，
            # render 計推定不計證實；0x0C 掃描僅 fallback
            if cls in TEXT_BEARING:
                _fd = _app.get("font") or ctl.get("font_detail")
                if _fd:
                    M["font_name_parse"].add(
                        "proven", "parsed_font_name_size")
                    pc["font_present"] += 1
                    C["font_name_present"] += 1
                elif ctl.get("font"):
                    M["font_name_parse"].add(
                        "inferred", "font_name_0x0c_scan_only")
                    pc["font_present"] += 1
                    C["font_name_present"] += 1
                else:
                    M["font_name_parse"].add("unresolved", "font_name_none")
                _fconf = (_app.get("confidence") or {}).get(
                    "font_style")
                M["font_style_parse"].add(
                    "proven" if _fconf == "證實" else
                    "inferred" if _fconf == "推定" else "unresolved",
                    "font_flag_low_nibble_proven"
                    if _fconf == "證實" else
                    "font_flag_style_inferred"
                    if _fconf == "推定" else "font_none")
                if geom and _fd:
                    M["font_render"].add(
                        "inferred",
                        "parsed_font_used_family_substituted_"
                        "style_proven")
                elif geom:
                    M["font_render"].add(
                        "inferred", "approx_hardcoded_no_parsed_font")
                else:
                    M["font_render"].add("unresolved", "not_drawn")
            # 邊框樣式（v24 C 鏡像更新，修前修後同規則）：
            # runtime propmap 槽位證實（v15）＋描述子預設證實
            # （v24 probe）＋GUI 實際使用有效值（stored 或
            # default）者計 render 證實；其餘類別硬編近似推定。
            # Frame 無 BorderStyle 屬性，不計證實。
            if cls not in BORDER_EXCLUDE:
                _bs = _app.get("border_style")
                _bsd = _app.get("border_style_default")
                _aconf = _app.get("confidence") or {}
                _bconf = _aconf.get("border_style")
                _bev = BEVEL_FIELDS.get(cls, ())
                _bev_proven = bool(_bev) and all(
                    _aconf.get(_f) in ("證實", "預設證實")
                    for _f in _bev)
                _bev_any = any(_app.get(_f) is not None
                               or _app.get(_f + "_default") is not None
                               for _f in _bev)
                M["border_parse"].add(
                    "proven" if _bconf in ("證實", "預設證實")
                    or _bev_proven
                    else "inferred" if _bs is not None or _bev_any
                    else "unresolved",
                    "stored_proven" if _bconf == "證實"
                    else "default_proven" if _bconf == "預設證實"
                    else "bevel_stored_or_default_proven"
                    if _bev_proven
                    else "parsed_border_style_inferred"
                    if _bs is not None or _bev_any
                    else "border_style_not_stored_or_unparsed")
                if geom and cls in BORDER_STYLE_CLASSES and _bconf in (
                        "證實", "預設證實"):
                    M["border_render"].add(
                        "proven",
                        "stored_border_used" if _bs is not None
                        else "default_border_used")
                elif geom and _bev_proven:
                    M["border_render"].add(
                        "proven", "bevel_effective_value_used")
                elif geom:
                    M["border_render"].add(
                        "inferred", "approx_hardcoded_per_class")
                else:
                    M["border_render"].add("unresolved", "not_drawn")
            # z-order（實例層）：z_index=記錄序指派（推定，無顯式欄）
            if geom:
                M["zorder_instance"].add(
                    "inferred", "record_order_z_index_assigned")
            else:
                M["zorder_instance"].add("unresolved", "not_drawn")
            # 新增子指標（v2，不入 headline）：對齊/Visible/Enabled
            if cls in ("Label", "TextBox"):
                _al = _app.get("alignment")
                _alc = (_app.get("confidence") or {}).get("alignment")
                if _alc == "證實":
                    M["alignment_parse"].add(
                        "proven", cls.lower() + "_alignment_stored")
                elif _alc == "預設證實":
                    M["alignment_parse"].add(
                        "proven", cls.lower() + "_alignment_default")
                elif _al is not None:
                    M["alignment_parse"].add(
                        "inferred", cls.lower()
                        + "_alignment_parsed_inferred")
                else:
                    M["alignment_parse"].add(
                        "unresolved", "alignment_default_not_stored")
            for _fld in ("visible", "enabled"):
                _cf = (_app.get("confidence") or {}).get(_fld)
                M[_fld + "_parse"].add(
                    "proven" if _cf in ("證實", "預設證實") else
                    "inferred" if _cf == "推定" else "unresolved",
                    _fld + "_stored_proven" if _cf == "證實" else
                    _fld + "_default_proven" if _cf == "預設證實" else
                    _fld + "_default_or_class_inferred"
                    if _cf == "推定" else _fld + "_not_assigned")
            if cls.startswith("VBX:"):
                # VBX 外觀近似（D kind 分支；近似永不計證實）
                M["vbx_appearance"].add(
                    "inferred" if geom else "unresolved",
                    "vbx_kind_approx_drawn" if geom else "not_drawn")
                if (ctl.get("vbx") or {}).get("color03"):
                    C["vbx_color03"] += 1

        # z-order 重疊對 + Frame 包含（容器相對座標風險子集）
        frames = [c for c in drawn if c.get("class_name") == "Frame"]
        for i, a in enumerate(drawn):
            ax, ay, aw, ah = a["geometry"]
            for b in drawn[i + 1:]:
                bx, by, bw, bh = b["geometry"]
                if (min(ax + aw, bx + bw) > max(ax, bx)
                        and min(ay + ah, by + bh) > max(ay, by)):
                    C["overlap_pairs"] += 1
                    frame_pair = "Frame" in (a.get("class_name"),
                                             b.get("class_name"))
                    M["zorder_overlap_pairs"].add(
                        "inferred",
                        "record_order_assumed_frame_pair" if frame_pair
                        else "record_order_assumed")
                    if frame_pair:
                        C["overlap_pairs_frame_involved"] += 1
            if a.get("class_name") != "Frame":
                for fr in frames:
                    fx, fy, fw, fh = fr["geometry"]
                    if fx <= ax and fy <= ay and ax + aw <= fx + fw \
                            and ay + ah <= fy + fh:
                        C["frame_contained"] += 1
                        break

        # ---- 圖片：解碼 / 是否繪出 / 顯示模式 ----
        def picture_item(pic, drawn_mode, target_twips, owner,
                         pmode=None):
            """drawn_mode: GUI 鏡像判定 'fit'/'crop'/None（未繪）。
            target_twips: (w,h) 目標矩形，判模式等效用。"""
            if pic.get("sentinel"):
                C["picture_sentinel"] += 1
                return
            C["pictures"] += 1
            if pic.get("prop") == 0x2B:
                C["dragicon_pictures"] += 1
            if pic.get("decode_ok") and pic.get("decode_partial"):
                M["picture_decode"].add(
                    "inferred", "partial_decode_" + str(pic.get("format")))
                C["picture_partial_decode"] += 1
            elif pic.get("decode_ok"):
                M["picture_decode"].add("proven", pic.get("format") or "?")
            else:
                M["picture_decode"].add(
                    "unresolved", "decode_error:" + str(pic.get("error"))[:40])
            if drawn_mode and pic.get("payload") and pic.get("decode_ok"):
                M["picture_drawn"].add("inferred", "drawn_" + drawn_mode)
                nat = (pic["width"] * 15, pic["height"] * 15) \
                    if pic.get("width") else None
                # A 模式證據分級（繪製分支鏡像）：
                # Image Stretch 旗標/PictureBox 裁切/表單 Picture
                # 不平鋪裁切 = 證實；PictureClip 目前格、SSRibbon、
                # 表單 Icon fit = 推定
                if pic.get("prop") == 0x2B:
                    M["picture_mode"].add(
                        "inferred", "dragicon_inset_badge_inferred")
                elif pic.get("decode_partial"):
                    M["picture_mode"].add(
                        "inferred", "partial_decode_drawn_" + owner)
                elif owner == "Image":
                    M["picture_mode"].add(
                        "proven", "image_stretch_flag_proven_"
                        + drawn_mode)
                elif owner == "PictureBox":
                    M["picture_mode"].add(
                        "proven", "picturebox_crop_or_metafile_proven")
                elif owner == "form_picture":
                    M["picture_mode"].add(
                        "proven", "form_picture_crop_no_tile_proven")
                elif nat and target_twips and \
                        nat == tuple(target_twips):
                    # 原尺寸恰等目標矩形：模式等效 -> proven
                    M["picture_mode"].add(
                        "proven", "mode_irrelevant_equal_size")
                elif owner == "VBX:PictureClip":
                    M["picture_mode"].add(
                        "inferred",
                        "pictureclip_rows_cols_proven_cell_inferred")
                elif owner == "VBX:SSRibbon":
                    M["picture_mode"].add(
                        "inferred", "ssribbon_crop_inferred")
                else:
                    M["picture_mode"].add(
                        "inferred",
                        f"approx_mode_assumed_{drawn_mode}_{owner}")
            else:
                M["picture_drawn"].add("unresolved", "not_drawn")
                M["picture_mode"].add(
                    "unresolved",
                    "not_drawn" if not drawn_mode else "decode_or_payload_fail")

        for pic in form.get("pictures") or []:
            if pic.get("prop") == 0x21:
                picture_item(pic, "crop" if fgeom else None,
                             (fgeom[2], fgeom[3]) if fgeom else None,
                             "form_picture")
            elif pic.get("prop") == 0x23:
                picture_item(pic, "fit", (240, 240), "form_icon")
            else:
                picture_item(pic, None, None, "form_other_prop")
        for ctl in ctls:
            if is_placeholder(ctl):
                continue
            pics = ctl.get("pictures") or []
            if len([p for p in pics if not p.get("sentinel")]) > 1:
                C["controls_multi_picture"] += 1
            cls = ctl.get("class_name") or ""
            geom = ctl.get("geometry")
            first_payload = next((p for p in pics if p.get("payload")), None)
            for pic in pics:
                mode = None
                if geom and pic is first_payload and (
                        cls in PICTURE_DRAW_CLASSES
                        or cls.startswith("VBX:")):
                    _pm = ctl.get("picture_mode") or {}
                    if cls == "Image":
                        mode = "stretch" if _pm.get("stretch") \
                            else "crop"
                    elif _pm.get("mode") == "stretch-metafile":
                        mode = "stretch"
                    else:
                        mode = "crop"
                    if pic.get("prop") == 0x2B:
                        C["dragicon_drawn_as_picture_risk"] += 1
                elif geom and pic.get("payload") and \
                        cls in PICTURE_DRAW_CLASSES:
                    mode = "inset"  # 第十五輪 D 多圖 inset 徽章
                picture_item(pic, mode,
                             (geom[2], geom[3]) if geom else None,
                             cls or "unknown",
                             ctl.get("picture_mode"))

        form_refs.append({
            "sample": name, "version": version, "group": group,
            "form": form.get("name"), "caption": form.get("caption"),
            "controls": len([c for c in ctls if not is_placeholder(c)]),
            "visual_drawn": len(drawn),
            "menus": sum(1 for c in ctls
                         if c.get("class_name") == "Menu"),
            "pictures": sum(1 for c in ctls
                            for p in c.get("pictures") or []
                            if not p.get("sentinel")),
            "outside_form": sum(1 for c in ctls if c.get("outside_form")),
            "vbx": sum(1 for c in ctls
                       if (c.get("class_name") or "").startswith("VBX:")),
            "frames": len(frames),
            "unknown_class": sum(
                1 for c in ctls
                if (c.get("class_name") or "").startswith("未知")),
        })

    # runtime caption 對映（VB2/VB3；預覽不套用，僅對映分級）
    for mod in report.get("modules") or []:
        for cand in mod.get("runtime_captions") or []:
            tier = cand.get("tier") or ""
            # B：D 描述子三元組/A 直接索引 = 證實；D2 僅 index、
            # A2/B/C = 推定；G 全域/B 矛盾降級 = 未解。分母為
            # 全部 prop_00 指派（v1 僅字面且重複計，見報告修正）
            if tier.startswith(("D-", "A-")):
                M["caption_runtime_mapping"].add(
                    "proven", tier.split("（")[0])
            elif tier.startswith(("D2-", "A2-", "B-", "C-")) \
                    and "矛盾" not in tier:
                M["caption_runtime_mapping"].add(
                    "inferred", tier.split("（")[0])
            else:
                M["caption_runtime_mapping"].add(
                    "unresolved", tier.split("（")[0] or "unmapped")
            if cand.get("is_literal"):
                _lt = ("proven" if tier.startswith(("D-", "A-"))
                       else "inferred" if tier.startswith(
                           ("D2-", "A2-", "B-", "C-"))
                       and "矛盾" not in tier else "unresolved")
                M["caption_runtime_literal"].add(
                    _lt, tier.split("（")[0] or "unmapped")

    _tot = report.get("totals") or {}
    _code = {k: _tot.get(k) for k in (
        "procs", "tokens", "desyncs", "pseudo_statements",
        "pseudo_restored", "pseudo_restored_strict",
        "pseudo_statements_exec", "pseudo_restored_strict_exec")}
    _code["completion_pct"] = (report.get("completion") or {}).get("percent")
    if _code.get("pseudo_statements"):
        _code["restored_pct"] = round(
            100.0 * (_code["pseudo_restored"] or 0)
            / _code["pseudo_statements"], 2)
    return {"name": name, "exe": rel, "version": version, "group": group,
            "exe_sha256": sha256(exe), "code": _code,
            "metrics": {k: M[k].to_dict() for k in sorted(M)},
            "counters": dict(sorted(C.items())),
            "per_class": {k: dict(sorted(v.items()))
                          for k, v in sorted(per_class.items())},
            "_metric_objs": M, "_form_refs": form_refs}


def aggregate(samples):
    M = collections.defaultdict(Metric)
    C = collections.Counter()
    per_class = collections.defaultdict(collections.Counter)
    for s in samples:
        for k, m in s["_metric_objs"].items():
            M[k].merge(m)
        C.update(s["counters"])
        for cls, vals in s["per_class"].items():
            per_class[cls].update(vals)
    metrics = {k: M[k].to_dict() for k in sorted(M)}
    # 複合：等權平均（headline 維度 proven%）與項目加權 pooled；
    # 兩者皆附警語，不作單一「預覽正確率」宣稱（見 preview_metric.md）
    hs = [metrics[k] for k in HEADLINE if metrics[k]["denominator"]]
    pooled = Metric()
    for k in HEADLINE:
        pooled.merge(M[k])
    composite = {
        "headline_dimensions": HEADLINE,
        "equal_weight_proven_pct": round(
            sum(h["proven_pct"] for h in hs) / len(hs), 2) if hs else None,
        "equal_weight_coverage_pct": round(
            sum(h["coverage_pct"] for h in hs) / len(hs), 2) if hs else None,
        "pooled_items": pooled.to_dict(),
        "warning": "pooled 跨維度重複計同一實例且被大分母維度主導；"
                   "equal_weight 對選單呈現等小維度等權。兩者僅供"
                   "輪次間同口徑對照，逐維度數字為準。"}
    _code_tot = collections.Counter()
    for s in samples:
        for k, v in (s.get("code") or {}).items():
            if isinstance(v, (int, float)) and k not in (
                    "completion_pct", "restored_pct"):
                _code_tot[k] += v
    _code_tot = dict(_code_tot)
    if _code_tot.get("pseudo_statements"):
        _code_tot["restored_pct"] = round(
            100.0 * _code_tot.get("pseudo_restored", 0)
            / _code_tot["pseudo_statements"], 2)
    return {"samples": len(samples), "code_totals": _code_tot,
            "metrics": metrics,
            "counters": dict(sorted(C.items())),
            "per_class": {k: dict(sorted(v.items()))
                          for k, v in sorted(per_class.items())},
            "composite": composite}


def audit_selection(form_refs, seed=20270103):
    """人工抽查表單抽樣框：分層（版別×群組）隨機 + 高風險層全取上限。
    確定性 seed；方法見 preview_metric.md §人工抽查。"""
    rng = random.Random(seed)
    by_stratum = collections.defaultdict(list)
    for r in form_refs:
        by_stratum[(r["group"], r["version"])].append(r)
    selected, seen = [], set()

    def take(ref, why):
        key = (ref["sample"], ref["form"])
        if key not in seen:
            seen.add(key)
            selected.append(dict(ref, audit_reason=why))
    # 高風險層：表單外停放 / 未知類別 / 選單多 / 圖片多（各上限 4）
    for flag, why in (("outside_form", "outside_form"),
                      ("unknown_class", "unknown_class"),
                      ("menus", "menu_heavy"), ("pictures", "picture_heavy"),
                      ("vbx", "vbx_heavy"), ("frames", "frame_container")):
        cands = sorted((r for r in form_refs if r[flag] > 0),
                       key=lambda r: -r[flag])[:4]
        for r in cands:
            take(r, why)
    # 分層隨機補至每層至少 4 表單（或該層全取）
    for stratum in sorted(by_stratum):
        pool = list(by_stratum[stratum])
        rng.shuffle(pool)
        got = sum(1 for s in selected
                  if (s["group"], s["version"]) == stratum)
        for r in pool:
            if got >= 4:
                break
            if (r["sample"], r["form"]) not in seen:
                take(r, "stratified_random")
                got += 1
    return {"seed": seed, "frame_forms": len(form_refs),
            "strata": {f"{g}/VB{v}": len(rs)
                       for (g, v), rs in sorted(by_stratum.items())},
            "selected": selected}


def main():
    out_path = os.path.join(HERE, "preview_v16.json")
    if "--out" in sys.argv:
        out_path = sys.argv[sys.argv.index("--out") + 1]
    t0 = time.time()
    plan = ([(n, r, 1, "main31") for n, r in VB1]
            + [(os.path.basename(r), r, v, "main31") for r, v in VB23]
            + [(n, r, v, "blind_old") for n, r, v in BLIND_OLD]
            + [(n, r, v, "blind_new") for n, r, v in BLIND_NEW])
    _v15 = json.load(open(os.path.join(
        ROOT, "work_v15/blind/sources.json")))["selected"]
    plan += [(s["name"], s["exe_path"], s["vb_version"], "v15new9")
             for s in _v15]
    for _ver in (1, 2, 3):
        _d = json.load(open(os.path.join(
            ROOT, f"work_v16/blind_vb{_ver}/sources.json")))
        for _k, _v in _d.items():
            if isinstance(_v, list) and _v and isinstance(_v[0], dict) \
                    and "exe_path" in _v[0]:
                plan += [(s["name"], s["exe_path"], s["vb_version"],
                          "v16fresh" if s.get("fresh_blind")
                          else "v16nonfresh") for s in _v]
    if "--only" in sys.argv:
        _only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
        plan = [x for x in plan if x[3] in _only]
    samples = []
    _workers = int(os.environ.get("WORKERS", "1"))
    if _workers > 1:
        import multiprocessing as _mp
        with _mp.Pool(_workers) as _pool:
            _results = _pool.starmap(measure_sample, plan)
    else:
        _results = [measure_sample(*x) for x in plan]
    for (name, rel, ver, group), s in zip(plan, _results):
        samples.append(s)
        c = s["counters"]
        print(f"{group} VB{ver} {name}: forms={c.get('forms', 0)} "
              f"visual={c.get('visual', 0)} menus={c.get('menus', 0)} "
              f"pics={c.get('pictures', 0)}", flush=True)

    groups = {
        "main31": [s for s in samples if s["group"] == "main31"],
        "main31_VB1": [s for s in samples
                       if s["group"] == "main31" and s["version"] == 1],
        "main31_VB2": [s for s in samples
                       if s["group"] == "main31" and s["version"] == 2],
        "main31_VB3": [s for s in samples
                       if s["group"] == "main31" and s["version"] == 3],
        "blind_old4": [s for s in samples if s["group"] == "blind_old"],
        "blind_new4": [s for s in samples if s["group"] == "blind_new"],
        "blind_all8": [s for s in samples
                       if s["group"] in ("blind_old", "blind_new")],
        "v15new9": [s for s in samples if s["group"] == "v15new9"],
        "v16fresh": [s for s in samples if s["group"] == "v16fresh"],
        "v16fresh_VB1": [s for s in samples
                         if s["group"] == "v16fresh" and s["version"] == 1],
        "v16fresh_VB2": [s for s in samples
                         if s["group"] == "v16fresh" and s["version"] == 2],
        "v16fresh_VB3": [s for s in samples
                         if s["group"] == "v16fresh" and s["version"] == 3],
        "v16nonfresh": [s for s in samples
                        if s["group"] == "v16nonfresh"],
        "v16all44": [s for s in samples
                     if s["group"] in ("v16fresh", "v16nonfresh")],
        "all": samples,
    }
    groups = {k: v for k, v in groups.items() if v}
    agg = {k: aggregate(v) for k, v in groups.items()}

    # 與第十三輪 stats_v13 交叉核對（主 31 支覆蓋口徑）
    cross = {}
    stats13_path = os.path.join(ROOT, "work_v13/stats_v13.json")
    if os.path.isfile(stats13_path):
        st = json.load(open(stats13_path, encoding="utf-8"))
        for ver in (1, 2, 3):
            exp = st["form_preview_coverage"][f"VB{ver}"]
            got = agg[f"main31_VB{ver}"]
            cross[f"VB{ver}"] = {
                "forms": [exp["forms"], got["counters"].get("forms", 0)],
                "visual": [exp["visual"], got["counters"].get("visual", 0)],
                "visual_geometry": [
                    exp["visual_geometry"],
                    got["metrics"]["coord_control"]["proven"]
                    + got["metrics"]["coord_control"]["inferred"]],
                "nonvisual_plus_menus": [
                    exp["nonvisual"],
                    got["counters"].get("nonvisual", 0)
                    + got["counters"].get("menus", 0)],
            }
        cross["pictures_main31_expected_387"] = \
            agg["main31"]["counters"].get("pictures", 0)
        cross["decoder_sha256_stats_v13"] = st["meta"]["decoder_sha256"]

    form_refs = [r for s in samples for r in s["_form_refs"]]
    out = {
        "meta": {
            "metric": "form-preview evidence-tier metric v4/v25C "
                      "(分母/headline 同 v24；顏色 used 鏡像補列、"
                      "VBX BorderStyle/Bevel 有效值、Alignment/"
                      "Enabled/Visible/Menu 描述子預設證實；"
                      "caption/font/zorder/menu_render/picture "
                      "分級不變) / legacy: "
                      "(分母/headline 同 v1/v2；座標/尺寸/表單幾何"
                      "分級改讀 geometry_evidence 錨定證據，"
                      "caption seq 錨定/顏色預設證實/字型樣式/"
                      "Enabled/Visible/選單狀態/DragIcon inset "
                      "鏡像同步 A–E；z-order 維持記錄序推定；見 "
                      "work_v15/integrate_report.md 口徑升版說明)",
            "baseline": (sys.argv[sys.argv.index("--label") + 1]
                         if "--label" in sys.argv else
                         "第十五輪整合主檔（本地量測，未上傳 GitHub）"),
            "static_only": True,
            "code_dir": CODE_DIR,
            "decoder_sha256": sha256(os.path.join(CODE_DIR,
                                                  "vb1_decoder.py")),
            "gui_sha256": sha256(os.path.join(CODE_DIR, "vb1_gui.py")),
            "measure_script_sha256": sha256(os.path.abspath(__file__)),
            "samples": {"total": len(samples),
                        "by_group": dict(collections.Counter(
                            s["group"] for s in samples))},
            "metric_version": METRIC_VER,
            "headline_dimensions": HEADLINE,
            "elapsed_sec": round(time.time() - t0, 1),
        },
        "crosscheck_vs_stats_v13": cross,
        "groups": agg,
        "per_sample": [{k: v for k, v in s.items()
                        if not k.startswith("_")} for s in samples],
        "audit_frame": audit_selection(form_refs),
    }
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"\nwrote {out_path} in {out['meta']['elapsed_sec']}s")
    for gname in [g for g in ("main31", "blind_all8", "v15new9",
                              "v16fresh", "v16nonfresh", "all")
                  if g in agg]:
        g = agg[gname]
        print(f"\n[{gname}] counters={g['counters']}")
        for k in HEADLINE:
            m = g["metrics"][k]
            print(f"  {k:18s} denom={m['denominator']:5d} "
                  f"proven={m['proven_pct']}% inferred={m['inferred_pct']}% "
                  f"unresolved={m['unresolved_pct']}% "
                  f"coverage={m['coverage_pct']}%")
        print("  composite:", g["composite"]["equal_weight_proven_pct"],
              g["composite"]["equal_weight_coverage_pct"],
              g["composite"]["pooled_items"]["proven_pct"])
    print("\ncrosscheck:", json.dumps(cross, ensure_ascii=False))


if __name__ == "__main__":
    main()
