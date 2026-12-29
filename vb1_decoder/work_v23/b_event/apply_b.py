#!/usr/bin/env python3
import os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"vb1_decoder.py"),encoding="utf-8").read()
tables=open(os.path.join(HERE,"tables_literal.py"),encoding="utf-8").read()

header = '''
# --- 第二十三輪 B：事件表 + 事件尾段 + 程序簽名 ---
# 證據（work_v23/b_event/report.md）：VBRUN200/300 資料段類別 header
# [16xx][類別名][winclass][propmap][eventmap]，eventmap 為 u16 陣列
# 0 結尾，正值=事件描述子 [name][nparam][param_bytes][param_types]，
# 負值=共通事件代碼（runtime 共通表指標陣列定案 -1 Click … -17
# Change）；VBX MODEL pevents 同形（58+ 支 VBX 靜態抽取）。
# 控制項/表單串流尾段 = ff<count> + count*u16 處理器描述子+1 陣列
# （0=無處理器，序號=eventmap index；ff00=無事件），舊版把 count
# 誤作事件索引且只掃到第一筆、圖片資料 ff 造成假事件，本輪更正。
# 程序描述子 w6 低 byte 1=Sub/2=Function（高 byte=回傳型別碼，
# ARG_TYPES；0x801 為 Sub 變體，高 byte 語意未解不作回傳型別）、
# w7 高 byte=參數總位元組（每參數 2 bytes，事件描述子 param_bytes
# 與呼叫 operand0 nargs 雙重驗證）。
_VB23_EVENT_PARAM_TYPES = {
    "Click": [], "DblClick": [], "DragDrop": [8, 3, 3],
    "DragOver": [8, 3, 3, 1], "GotFocus": [], "KeyDown": [1, 1],
    "KeyPress": [1], "KeyUp": [1, 1], "LostFocus": [],
    "MouseDown": [1, 1, 3, 3], "MouseMove": [1, 1, 3, 3],
    "MouseUp": [1, 1, 3, 3], "LinkError": [1], "LinkOpen": [1],
    "LinkClose": [], "LinkNotify": [], "Change": [], "Load": [],
    "Resize": [], "Unload": [1], "QueryUnload": [1, 1],
    "Activate": [], "Deactivate": [], "Paint": [],
    "LinkExecute": [6, 1], "DropDown": [], "Scroll": [],
    "PathChange": [], "PatternChange": [], "Timer": [],
    "Error": [1, 1], "Reposition": [], "Validate": [1, 1],
}
# 標準事件參數名/ByRef 為 VB 慣例（推定明標）；型別碼為描述子證實。
_VB23_EVENT_PARAM_NAMES = {
    "DragDrop": [("Source", True), ("X", False), ("Y", False)],
    "DragOver": [("Source", True), ("X", False), ("Y", False),
                 ("State", False)],
    "KeyDown": [("KeyCode", True), ("Shift", False)],
    "KeyPress": [("KeyAscii", True)],
    "KeyUp": [("KeyCode", True), ("Shift", False)],
    "MouseDown": [("Button", False), ("Shift", False), ("X", False),
                  ("Y", False)],
    "MouseMove": [("Button", False), ("Shift", False), ("X", False),
                  ("Y", False)],
    "MouseUp": [("Button", False), ("Shift", False), ("X", False),
                ("Y", False)],
    "LinkError": [("LinkErr", False)], "LinkOpen": [("Cancel", True)],
    "LinkExecute": [("CmdStr", False), ("Cancel", True)],
    "Unload": [("Cancel", True)],
    "QueryUnload": [("Cancel", True), ("UnloadMode", False)],
    "Error": [("DataError", False), ("Response", True)],
    "Validate": [("Action", True), ("Save", True)],
}
_VB23_TYPE_NAMES = {0: "Any", 1: "Integer", 2: "Long", 3: "Single",
                    4: "Double", 5: "Currency", 6: "String",
                    7: "Variant", 8: "Object"}

'''

helpers = '''

def _vb23_event_list(version, cls, count):
    """(version, 類別, 尾段 count) -> [(事件名, 型別碼 list 或 None)]
    或 None（無對照表）。標準類別依 runtime eventmap；VBX 依 MODEL
    pevents 變體，以 count 選版（VB2/VB3 版事件數不同）。"""
    if not cls:
        return None
    clean = cls.replace("（推定）", "").strip()
    if clean.startswith("VBX:"):
        variants = _VB23_VBX_EVENTS.get(clean[4:])
        if not variants:
            return None
        chosen = None
        for var in variants:
            if len(var) == count:
                chosen = var
                break
        if chosen is None:
            return None
        out = []
        for item in chosen:
            if isinstance(item, (list, tuple)):
                out.append((item[0], list(item[1])))
            else:
                out.append((item, _VB23_EVENT_PARAM_TYPES.get(item)))
        return out
    ev = (_VB23_STD_EVENTS.get(version) or {}).get(clean)
    if ev is None or len(ev) != count:
        return None
    return [(name, _VB23_EVENT_PARAM_TYPES.get(name)) for name in ev]


def _vb23_tail_entries(stream):
    """串流尾段 ff<count>+count*u16 -> (count, [vals]) 或 None。
    ff00 結尾 = 無事件 (0, [])。候選須恰好收在串流尾。"""
    if len(stream) >= 2 and stream[-2:] == b"\\xff\\x00":
        return (0, [])
    best = None
    for i in range(max(0, len(stream) - 2 - 2 * 64), len(stream) - 1):
        if stream[i] == 0xFF:
            n = stream[i + 1]
            if n and i + 2 + 2 * n == len(stream):
                vals = [struct.unpack_from("<H", stream, i + 2 + 2 * k)[0]
                        for k in range(n)]
                best = (n, vals)  # 取最靠近尾端者
    return best


def _vb23_signature(words, event=None, call_nargs=None):
    """程序描述子 words + 事件綁定 -> 簽名 dict。
    kind/return/nparam 證實分級；事件參數型別描述子證實，非事件
    參數型別未解（Variant 推定明標，不計證實）。"""
    sig = {"kind": None, "return_type": None, "nparam": None,
           "params": [], "kind_proven": False, "nparam_proven": False,
           "types_proven": False, "source": ""}
    if not words or len(words) < 8:
        sig["source"] = "無程序描述子，簽名未解"
        return sig
    w6, w7hi = words[6], words[7] >> 8
    if (w6 & 0xFF) == 2:
        sig["kind"] = "Function"
        sig["kind_proven"] = True
        sig["return_type"] = _VB23_TYPE_NAMES.get(w6 >> 8)
    elif (w6 & 0xFF) == 1:
        sig["kind"] = "Sub"
        sig["kind_proven"] = True
    if w7hi % 2 == 0 and w7hi // 2 <= 32:
        sig["nparam"] = w7hi // 2
        sig["nparam_proven"] = True
    elif call_nargs is not None:
        sig["nparam"] = call_nargs
    # 事件參數（型別證實；陣列 Index 前置）
    if event is not None and event.get("param_types") is not None:
        types = list(event["param_types"])
        names = _VB23_EVENT_PARAM_NAMES.get(event.get("event"), [])
        params = []
        if event.get("is_array"):
            params.append({"name": "Index", "type": "Integer",
                           "byref": False, "proven": True})
        for j, tc in enumerate(types):
            nm, byref = (names[j] if j < len(names)
                         else (f"arg{j + 1}", False))
            params.append({"name": nm,
                           "type": _VB23_TYPE_NAMES.get(tc),
                           "byref": byref, "proven": True})
        # 與 w7 參數位元組交叉驗證
        if sig["nparam"] is not None and len(params) != sig["nparam"]:
            sig["source"] = (f"事件參數 {len(params)} 與描述子參數數 "
                             f"{sig['nparam']} 不符，型別降推定")
            for p in params:
                p["proven"] = False
            sig["params"] = params
            return sig
        sig["params"] = params
        sig["nparam"] = len(params)
        sig["nparam_proven"] = True
        sig["types_proven"] = all(p["type"] for p in params)
        sig["source"] = "事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7"
        return sig
    n = sig["nparam"] or 0
    sig["params"] = [{"name": f"arg{j + 1}", "type": "Variant",
                      "byref": None, "proven": False}
                     for j in range(n)]
    sig["types_proven"] = (n == 0)
    sig["source"] = ("程序描述子 w6/w7（kind/回傳/參數數證實；"
                     "參數型別/ByVal-ByRef 未解，Variant 推定）"
                     if n else "程序描述子 w6/w7")
    return sig


def _vb23_signature_text(name, sig):
    """簽名 dict -> 'Sub Name(Index As Integer, ...)' 文字。"""
    if not sig or not sig.get("kind"):
        return None
    parts = []
    for p in sig["params"]:
        prefix = "ByVal " if p.get("byref") is False else ""
        parts.append(f"{prefix}{p['name']} As {p['type'] or 'Variant'}")
    text = f"{sig['kind']} {name}({', '.join(parts)})"
    if sig["kind"] == "Function" and sig.get("return_type"):
        text += f" As {sig['return_type']}"
    return text

'''

old_event_name = '''def _vb23_event_name(cls, ff_byte, is_menu=False):
    """事件名推定（caption/類別/行為證據）；參照到哪個程序是已證實，
    事件名本身推定，明標。"""
    if is_menu:
        return "Click"
    if cls.startswith("Timer"):
        return "Timer"
    if cls.startswith(("CommandButton", "OptionButton")):
        return "Click"
    return f"event_ff{ff_byte:02x}"
'''
assert old_event_name in src
src = src.replace(old_event_name, header + tables + helpers + '''
def _vb23_event_name(cls, ff_byte, is_menu=False):
    """相容舊介面（第二十三輪 B 起事件名由尾段 index + 事件表定案，
    見 _vb23_event_list；此函式僅供舊呼叫端 fallback）。"""
    if is_menu:
        return "Click"
    if cls.startswith("Timer"):
        return "Timer"
    if cls.startswith(("CommandButton", "OptionButton")):
        return "Click"
    return f"event_ff{ff_byte:02x}"
''')

open(os.path.join(HERE,"vb1_decoder.py"),"w",encoding="utf-8").write(src)
print("step1 ok", len(src))
