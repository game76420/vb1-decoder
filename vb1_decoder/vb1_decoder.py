#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VB1/VB2/VB3 萬用解碼器第七輪（Visual Basic 1.0/2.0/3.0 p-code
disassembler / decompiler；VB2/VB3 支援見 README 第六、七輪）

純 Python 標準函式庫。只做靜態分析，絕不執行原版 exe/dll。

第二輪新增（證據見 README.md 與 work_round2/research_a.md、research_b.md）：
- 程序表頭鏈走訪精確切分（init 表頭 + 13-byte 程序表頭 + fd 結束標記），
  不靠 byte 重同步；每程序獨立對齊解碼，失步即定位報錯。
- handler operand 長度以純標準函式庫 x86-16 前綴模擬器推導
  （模擬 vbrun100 interpreter handler 的 SI 推進），取代第一輪
  HANDLERS 小表 + 首 byte 猜測；分支/CALL 等少數 token 以證據表修正。
- 型別標記 token（0x35xx-0x37xx 描述字表）分類：BOS frame、冒號、
  DECL 型別（Integer/String/Long/Single/Double）、Const、Dim、Declare。
- 描述子 -> 符號名對應：symbase 評分搜尋自動發現、全域描述子鏈
  自動發現、描述子區鏡像 slot 公式；slot/陣列/呼叫目標直接顯示名稱。
- 呼叫目標還原：CALL operand [nargs, desc]，desc 網格（步距 46）
  對應程序名（GLB 公開符號順序 + a1 描述子交叉驗證）與 Declare。
- GLB Declare 結構化解析（推進量 total+4，參數名/型別還原）。
- 偽 Basic 還原：BOS 切敘述 + 堆疊模擬運算式，核心程序可讀輸出，
  還原不了的逐行標 token，不猜。

用法：
  python3 vb1_decoder.py <exe> [--runtime vbrun100/200/300.dll]
                                [--vb-version auto/1/2/3]
                                [--module N] [--proc 名稱]
                                [--out 目錄]
輸出：<out>/report.txt、<out>/report.json、<out>/pseudo_basic.txt
（未給 --out 時印 report.txt 到 stdout）
版本先由 NE import（VBRUN100/200/300）判定，再自動找 exe 同目錄
對應 runtime 並驗證其常駐名配對；配錯版 runtime 不使用（報告明示）。
VB1 找不到 runtime 時以內建 token 表解碼（覆蓋率較低）；
VB2/VB3 operand 長度須 runtime handler 模擬，無 runtime 時只切分
程序/表單、token 層標 partial，不冒充解碼。
"""
import argparse
import collections
import json
import os
import re
import struct
import sys

# ---------------------------------------------------------------------------
# NE 解析
# ---------------------------------------------------------------------------
RES_TYPES = {1: "CURSOR", 2: "BITMAP", 3: "ICON", 4: "MENU", 5: "DIALOG",
             6: "STRING", 7: "FONTDIR", 8: "FONT", 9: "ACCELERATOR",
             10: "RCDATA", 11: "MESSAGETABLE", 12: "GROUP_CURSOR",
             14: "GROUP_ICON", 16: "VERSION"}


class NEFile:
    def __init__(self, data, name=""):
        self.data = data
        self.name = name
        if data[:2] != b"MZ":
            raise ValueError("不是 MZ/NE 檔案")
        self.ne_off = struct.unpack_from("<H", data, 0x3C)[0]
        if data[self.ne_off:self.ne_off + 2] != b"NE":
            raise ValueError("找不到 NE 表頭（可能不是 Win16 程式）")
        ne = self.ne_off
        self.linker_ver = (data[ne + 2], data[ne + 3])
        self.entry_off, self.entry_len = struct.unpack_from("<HH", data, ne + 4)
        self.flags, self.autodata = struct.unpack_from("<HH", data, ne + 0x0C)
        self.heap, self.stack = struct.unpack_from("<HH", data, ne + 0x10)
        self.ip, self.cs, self.sp, self.ss = struct.unpack_from(
            "<HHHH", data, ne + 0x14)
        self.cseg, self.cmod = struct.unpack_from("<HH", data, ne + 0x1C)
        self.seg_off, self.res_off = struct.unpack_from("<HH", data, ne + 0x22)
        self.resname_off, self.modref_off, self.impname_off = \
            struct.unpack_from("<HHH", data, ne + 0x26)
        self.align_shift = data[ne + 0x32]
        self.segments = []
        for i in range(self.cseg):
            sector, length, sflags, minalloc = struct.unpack_from(
                "<HHHH", data, ne + self.seg_off + i * 8)
            self.segments.append({
                "index": i + 1, "sector": sector,
                "file_off": sector << self.align_shift,
                "length": length, "flags": sflags, "minalloc": minalloc,
                "is_code": not (sflags & 0x0001),
            })
        self.resources = self._parse_resources()
        self.imported_modules = self._parse_imports()
        self.resident_name = self._pascal_at(ne + self.resname_off)

    def _pascal_at(self, off):
        if off >= len(self.data):
            return ""
        ln = self.data[off]
        return self.data[off + 1:off + 1 + ln].decode("latin1", "replace").rstrip("\x00")

    def _parse_resources(self):
        data, ne = self.data, self.ne_off
        p = ne + self.res_off
        if p + 2 > len(data):
            return []
        shift = struct.unpack_from("<H", data, p)[0]
        p += 2
        out = []
        while p + 4 <= len(data):
            rtype, count = struct.unpack_from("<HH", data, p)
            p += 8
            if rtype == 0:
                break
            for _ in range(count):
                if p + 12 > len(data):
                    break
                off, length, rflags, rid, _h, _u = struct.unpack_from(
                    "<HHHHHH", data, p)
                p += 12
                out.append({
                    "type_id": rtype & 0x7FFF,
                    "type": RES_TYPES.get(rtype & 0x7FFF, str(rtype & 0x7FFF)),
                    "id": rid & 0x7FFF,
                    "file_off": off << shift,
                    "length": length << shift,
                    "flags": rflags,
                })
        return out

    def _parse_imports(self):
        data, ne = self.data, self.ne_off
        out = []
        for i in range(self.cmod):
            p = ne + self.modref_off + i * 2
            if p + 2 > len(data):
                break
            name_off = struct.unpack_from("<H", data, p)[0]
            out.append(self._pascal_at(ne + self.impname_off + name_off))
        return out

    def resource_bytes(self, res):
        start = res["file_off"]
        end = min(len(self.data), start + res["length"])
        return self.data[start:end]

    def segment_bytes(self, seg):
        start = seg["file_off"]
        end = min(len(self.data), start + seg["length"])
        return self.data[start:end]

    def summary(self):
        return {
            "file": self.name, "size": len(self.data),
            "ne_off": self.ne_off, "align_shift": self.align_shift,
            "entry": {"cs": self.cs, "ip": self.ip},
            "resident_name": self.resident_name,
            "imported_modules": self.imported_modules,
            "segments": self.segments,
            "resources": self.resources,
        }


def parse_project_info(blob):
    """RCDATA id1：專案資訊（字串掃描，檔案清單）。"""
    strings = []
    for m in re.finditer(rb"[ -~]{3,}", blob):
        strings.append({"off": m.start(), "text": m.group().decode("latin1")})
    files = [s["text"] for s in strings
             if re.search(r"\.(FRM|GLB|BAS|DLL|VBX)$", s["text"], re.I)]
    return {"strings": strings, "files": files}


# ---------------------------------------------------------------------------
# 版本偵測（第六輪）：NE import VBRUN100/200/300 -> VB1/VB2/VB3。
# 偵測在 runtime 搜尋與模組解析之前；token 空間/容器格式分版，
# VB1 既有表與管線不動，VB2/VB3 走檔尾 analyze_vb23 新容器解析。
# ---------------------------------------------------------------------------
VB_RUNTIME_IMPORTS = {1: "VBRUN100", 2: "VBRUN200", 3: "VBRUN300"}
VB_RUNTIME_FILES = {1: "vbrun100.dll", 2: "vbrun200.dll", 3: "vbrun300.dll"}


def detect_vb_version(imported_modules):
    """由 NE import 清單判定 (vb_version, vb_runtime_import)。
    無 VBRUN import 回 (None, None)；VBRUN 其他版回 (None, 該 import)。"""
    imports_upper = [str(s).upper() for s in (imported_modules or [])]
    vb_runtime = next((s for s in imports_upper
                       if s.startswith("VBRUN")), None)
    for ver, name in VB_RUNTIME_IMPORTS.items():
        if vb_runtime == name:
            return ver, vb_runtime
    return None, vb_runtime


def detect_vb_version_file(exe_path):
    """輕量讀 NE import 判定版本（GUI 選檔時用）；失敗回 (None, None)。"""
    try:
        with open(exe_path, "rb") as f:
            ne = NEFile(f.read(), os.path.basename(exe_path))
    except Exception:
        return None, None
    return detect_vb_version(ne.imported_modules)


def find_runtime_for(exe_path, vb_version):
    """在 exe 同目錄找對應版 runtime（不分大小寫），找不到回 None。"""
    fname = VB_RUNTIME_FILES.get(vb_version)
    if not fname or not exe_path:
        return None
    exe_dir = os.path.dirname(os.path.abspath(exe_path))
    try:
        for cand in os.listdir(exe_dir):
            if cand.lower() == fname:
                return os.path.join(exe_dir, cand)
    except OSError:
        return None
    return None


def _load_runtime(runtime_path, vb_version):
    """載入 runtime 並驗證配對：常駐名須等於預期 VBRUNxxx。
    回傳 (handlers_or_None, runtime_info_or_None, warning_or_None)。
    配錯版不使用（避免靜默用錯 token 空間模擬 operand 長度）；
    常駐名讀不到時接受但明示未驗證。VB1 回 HandlerTable，
    VB2/VB3 回 Vb23Handler（檔尾定義，呼叫時已載入）。"""
    if vb_version not in (1, 2, 3):
        return None, None, None
    if not runtime_path or not os.path.exists(runtime_path):
        return None, None, None
    with open(runtime_path, "rb") as f:
        dll_data = f.read()
    expected = VB_RUNTIME_IMPORTS.get(vb_version)
    try:
        resident = NEFile(dll_data, os.path.basename(runtime_path)) \
            .resident_name.upper()
    except Exception as exc:
        return None, None, f"runtime 無法解析（{exc}），未使用"
    warning = None
    matched = None
    if resident:
        matched = (resident == expected)
        if not matched:
            return None, {
                "path": runtime_path, "resident_name": resident,
                "expected_import": expected, "matched": False,
                "interpreter_segment": None, "next_pattern_count": 0,
                "segment_length": 0,
            }, (f"runtime 配對不符：exe 需要 {expected}，"
                f"指定檔案常駐名為 {resident}，未使用該 runtime")
    else:
        warning = "runtime 常駐名讀不到，配對未驗證"
    if vb_version == 1:
        handlers = HandlerTable(dll_data)
    else:
        handlers = Vb23Handler(dll_data, vb_version)
    info = {
        "path": runtime_path,
        "resident_name": resident or None,
        "expected_import": expected,
        "matched": matched,
        "interpreter_segment": handlers.seg["index"] if handlers.seg else None,
        "next_pattern_count": handlers.next_count,
        "segment_length": len(handlers.code),
    }
    return handlers, info, warning


# ---------------------------------------------------------------------------
# x86-16 指令長度解碼（handler 前綴模擬所需子集，純標準函式庫）
# 回傳 (長度, 類別, 細節)；無法解碼回傳 None。
# ---------------------------------------------------------------------------
def _modrm_len(code, i):
    if i >= len(code):
        return None
    m = code[i]
    mod, rm = m >> 6, m & 7
    n = 1
    if mod == 3:
        return n
    if rm == 6 and mod == 0:
        n += 2
    elif mod == 1:
        n += 1
    elif mod == 2:
        n += 2
    return n


def insn_len(code, pc):
    i = pc
    seg_override = None
    while i < len(code) and code[i] in (0x26, 0x2E, 0x36, 0x3E, 0xF0, 0xF2, 0xF3):
        if code[i] in (0x26, 0x2E, 0x36, 0x3E):
            seg_override = code[i]
        i += 1
    if i >= len(code):
        return None
    op = code[i]
    i += 1
    if op == 0xAD:
        return (i - pc, "lodsw", seg_override)
    if op == 0xAC:
        return (i - pc, "lodsb", seg_override)
    if 0x40 <= op <= 0x47:
        return (i - pc, "inc_r", op - 0x40)
    if 0x48 <= op <= 0x4F:
        return (i - pc, "dec_r", op - 0x48)
    if 0x50 <= op <= 0x57:
        return (i - pc, "push_r", op - 0x50)
    if 0x58 <= op <= 0x5F:
        return (i - pc, "pop_r", op - 0x58)
    if 0x91 <= op <= 0x97:
        return (i - pc, "xchg_ax", op - 0x90)
    if op == 0x90:
        return (i - pc, "nop", None)
    if 0xB0 <= op <= 0xB7:
        return (i + 1 - pc, "mov_r8_imm", code[i])
    if 0xB8 <= op <= 0xBF:
        return (i + 2 - pc, "mov_r16_imm",
                struct.unpack_from("<H", code, i)[0])
    if op in (0xE8, 0xE9):
        return (i + 2 - pc, "call" if op == 0xE8 else "jmp",
                struct.unpack_from("<h", code, i)[0])
    if op == 0xEB:
        return (i + 1 - pc, "jmp8", struct.unpack_from("<b", code, i)[0])
    if 0x70 <= op <= 0x7F:
        return (i + 1 - pc, "jcc8", code[i])
    if op in (0xC2, 0xCA):
        return (i + 2 - pc, "ret_imm", None)
    if op in (0xC3, 0xCB):
        return (i - pc, "ret", None)
    if op in (0x04, 0x0C, 0x14, 0x1C, 0x24, 0x2C, 0x34, 0x3C):
        return (i + 1 - pc, "alu_al_imm", code[i])
    if op in (0x05, 0x0D, 0x15, 0x1D, 0x25, 0x2D, 0x35, 0x3D):
        return (i + 2 - pc, "alu_ax_imm",
                struct.unpack_from("<H", code, i)[0])
    if op in (0x80, 0x83):
        n = _modrm_len(code, i)
        if n is None:
            return None
        m = code[i]
        reg, mod, rm = (m >> 3) & 7, m >> 6, m & 7
        imm = struct.unpack_from("<b", code, i + n)[0]
        cls = "grp1_imm8"
        if mod == 3 and rm == 6:
            cls = {0: "add_si", 5: "sub_si", 7: "cmp_si"}.get(reg, cls)
        return (i + n + 1 - pc, cls, imm)
    if op == 0x81:
        n = _modrm_len(code, i)
        if n is None:
            return None
        m = code[i]
        reg, mod, rm = (m >> 3) & 7, m >> 6, m & 7
        imm = struct.unpack_from("<H", code, i + n)[0]
        cls = "grp1_imm16"
        if mod == 3 and rm == 6:
            cls = {0: "add_si", 5: "sub_si", 7: "cmp_si"}.get(reg, cls)
        return (i + n + 2 - pc, cls, imm)
    if op in (0xC6, 0xC7):
        n = _modrm_len(code, i)
        if n is None:
            return None
        return (i + n + (1 if op == 0xC6 else 2) - pc, "mov_rm_imm", None)
    if op in (0xD8, 0xD9, 0xDA, 0xDB, 0xDC, 0xDD, 0xDE, 0xDF):
        n = _modrm_len(code, i)
        if n is None:
            return None
        return (i + n - pc, "x87", (op, code[i], seg_override))
    if op == 0xFF:
        n = _modrm_len(code, i)
        if n is None:
            return None
        reg = (code[i] >> 3) & 7
        cls = {0: "inc_rm", 1: "dec_rm", 2: "call_rm", 4: "jmp_rm",
               6: "push_rm"}.get(reg, "ff_grp")
        return (i + n - pc, cls, code[i])
    if op == 0xFE:
        n = _modrm_len(code, i)
        if n is None:
            return None
        return (i + n - pc, "fe_grp", code[i])
    if op in (0xF6, 0xF7):
        n = _modrm_len(code, i)
        if n is None:
            return None
        reg = (code[i] >> 3) & 7
        extra = (1 if op == 0xF6 else 2) if reg in (0, 1) else 0
        return (i + n + extra - pc, "f6f7_grp", code[i])
    if op == 0x0F:
        if i < len(code) and code[i] in (0x00, 0x01, 0x18, 0x19, 0x1A, 0x1B,
                                         0x1C, 0x1D, 0x1E, 0x1F):
            n = _modrm_len(code, i + 1)
            if n is None:
                return None
            return (i + 1 + n - pc, "two_byte", code[i])
        if i < len(code) and code[i] in (0x08, 0x09, 0x0B, 0x30, 0x31, 0x32,
                                         0x37, 0xA2, 0xAA):
            return (i + 1 - pc, "two_byte", code[i])
        return None
    modrm_ops = set(range(0x00, 0x40)) - {
        0x04, 0x05, 0x06, 0x07, 0x0C, 0x0D, 0x0E, 0x0F, 0x16, 0x17, 0x1E,
        0x1F, 0x27, 0x2F, 0x37, 0x3F}
    modrm_ops |= {0x62, 0x63, 0x69, 0x6B, 0x84, 0x85, 0x86, 0x87, 0x88,
                  0x89, 0x8A, 0x8B, 0x8C, 0x8D, 0x8E, 0x8F,
                  0xC0, 0xC1, 0xD0, 0xD1, 0xD2, 0xD3}
    if op in modrm_ops:
        n = _modrm_len(code, i)
        if n is None:
            return None
        extra = 2 if op == 0x69 else (1 if op in (0x6B, 0xC0, 0xC1) else 0)
        return (i + n + extra - pc, "modrm_op", (op, code[i]))
    if op in (0x06, 0x0E, 0x16, 0x1E):
        return (i - pc, "push_r", op)
    if op in (0x07, 0x17, 0x1F):
        return (i - pc, "pop_r", op)
    if op in (0x27, 0x2F, 0x37, 0x3F, 0x60, 0x61, 0x9B, 0x9C, 0x9D, 0x9E,
              0x9F, 0xA4, 0xA5, 0xA6, 0xA7, 0xAA, 0xAB, 0xAE, 0xAF, 0xC9,
              0xCC, 0xCF, 0xF4, 0xF5, 0xF8, 0xF9, 0xFA, 0xFB, 0xFC, 0xFD):
        return (i - pc, "one_byte", op)
    if op in (0xA0, 0xA1, 0xA2, 0xA3):
        return (i + 2 - pc, "mov_moffs", None)
    if op == 0xA8:
        return (i + 1 - pc, "test_al", None)
    if op == 0xA9:
        return (i + 2 - pc, "test_ax", None)
    if op == 0x68:
        return (i + 2 - pc, "push_imm16",
                struct.unpack_from("<H", code, i)[0])
    if op == 0x6A:
        return (i + 1 - pc, "push_imm8", code[i])
    if op == 0xC8:
        return (i + 3 - pc, "enter", None)
    if op in (0xE0, 0xE1, 0xE2, 0xE3):
        return (i + 1 - pc, "loop", None)
    if op in (0xE4, 0xE5, 0xE6, 0xE7):
        return (i + 1 - pc, "io", None)
    if op in (0xEC, 0xED, 0xEE, 0xEF, 0xF1):
        return (i - pc, "io", None)
    return None


# ---------------------------------------------------------------------------
# handler operand 長度模擬
# token = vbrun100 interpreter segment 內 handler 位址（direct-threaded）。
# operand 消費集中在 handler 前綴：lodsw es:[si] / inc si / add si,imm /
# fld qword es:[si] / mov ax,imm 描述字鏈。模擬 SI 推進直到真工作指令。
# 少數 inline 記錄與分支 token 以證據表修正（research_b.md §2/§4）。
# ---------------------------------------------------------------------------
INLINE_TOKENS = {
    0x3721: "declare",   # Declare inline 記錄，推進 total+4
    0x2C92: "string",    # 字串字面值 inline 記錄
    0x3F82: "skip",      # PROCENTRY Sub：lodsw n; add si,n
    0x3F7F: "skip",      # PROCENTRY Function
    0x18EA: "branch",    # mov si,es:[si] 無條件分支，operand=標籤描述子
    0x18E7: "branch",
    0x135E: "end",       # 程序結束
    0x135B: "end",
}
# 模擬器看不到 operand 的 token（handler 以 mov si,es:[si] 跳轉等），
# operand bytes 依 handler 反組譯證據修正：
OPLEN_OVERRIDE = {
    0x298D: 2, 0x298A: 2,    # IF_FALSE_BRANCH 標籤
    0x18ED: 2, 0x18F0: 2, 0x2A71: 2,   # BRANCH 標籤
    0x0B33: 4,               # CASE_BRANCH2 雙標籤（handler 研究修正）
    0x3D76: 4,               # CALL_PROC [nargs, desc]
    0x02B2: 0,               # 描述子入口 token（流對齊證實）
    0x0504: 0,               # Else/標籤 token（流對齊證實）
    0x2C85: 4,               # PUSH_LONG_LIT operand 4 bytes（Rattler 實測）
    0x021E: 0,               # 描述子入口（Rattler 實測，fake 描述字誤計）
    # handler 研究（work_v3/handler_research.md §1.2）修正
    0x0AFD: 2, 0x16C9: 4, 0x16DD: 4, 0x179D: 4, 0x17CF: 4,
    0x18E4: 2, 0x18F9: 2, 0x1F2A: 2, 0x2188: 2, 0x21EC: 2,
    0x2949: 2, 0x296C: 2, 0x297E: 2, 0x2987: 2, 0x2A68: 2,
    0x3D49: 4, 0x4325: 4, 0x4327: 2, 0x4329: 2, 0x38DE: 2, 0x379E: 0,
    0x171c: 4, 0x179a: 4, 0x1831: 4, 0x1834: 4, 0x187d: 2, 0x1f30: 2, 0x294c: 2, 0x296f: 2, 0x3977: 2,  # 第四輪 B 線 handler 證據
}


class HandlerTable:
    """vbrun100 interpreter segment + operand 長度模擬（快取）。"""

    def __init__(self, dll_data):
        ne = NEFile(dll_data, "vbrun100.dll")
        best, best_seg = -1, None
        for seg in ne.segments:
            if seg["is_code"]:
                cnt = ne.segment_bytes(seg).count(b"\x26\xad\xff\xe0")
                if cnt > best:
                    best, best_seg = cnt, seg
        self.seg = best_seg
        self.code = ne.segment_bytes(best_seg) if best_seg else b""
        self.next_count = best
        self._cache = {}

    def operand_len(self, token):
        """回傳 operand bytes 數，或 INLINE_TOKENS 的字串種類。"""
        if token in INLINE_TOKENS:
            return INLINE_TOKENS[token]
        if token in OPLEN_OVERRIDE:
            return OPLEN_OVERRIDE[token]
        if token in self._cache:
            return self._cache[token]
        result = self._simulate(token)
        self._cache[token] = result
        return result

    def _simulate(self, token, max_steps=60):
        code = self.code
        pc, si, followed, fake = token, 0, 0, 0
        for _ in range(max_steps):
            if pc < 0 or pc >= len(code):
                return si
            if code[pc:pc + 4] == b"\x26\xad\xff\xe0":   # NEXT
                return si
            r = insn_len(code, pc)
            if r is None:
                return si
            ln, cls, det = r
            nxt = pc + ln
            if cls == "lodsw" and det == 0x26:
                si += 2
                pc = nxt
                continue
            if cls == "inc_r" and det == 6:
                si += 1
                pc = nxt
                continue
            if cls == "dec_r" and det == 6:
                si -= 1
                pc = nxt
                continue
            if cls == "add_si":
                si += det
                pc = nxt
                continue
            if cls == "sub_si":
                si -= det
                pc = nxt
                continue
            if cls in ("mov_r16_imm", "mov_r8_imm"):
                pc = nxt
                continue
            if cls == "xchg_ax" and si > 0:
                pc = nxt
                continue
            if cls == "push_r" and si > 0 and det == 0:
                pc = nxt
                continue
            if cls == "x87" and det[2] == 0x26:
                pc = nxt
                continue
            if cls in ("call", "jmp") and followed < 2 and si == 0:
                tgt = nxt + det
                if 0 <= tgt < len(code):
                    followed += 1
                    pc = tgt
                    continue
                break
            if cls in ("jmp_rm", "call_rm"):
                break
            if fake < 2 and si == 0 and cls not in (
                    "push_r", "pop_r", "ret", "ret_imm"):
                fake += 1       # 描述字 word（非指令資料）
                pc = nxt
                continue
            break
        return si

    def descriptor_word(self, token):
        """0x35xx-0x37xx 描述字表：入口或其前 mov ax,imm 的 imm。
        回傳 imm 或 None。"""
        code = self.code
        # 入口本身是 mov ax,imm
        if token + 3 <= len(code) and code[token] == 0xB8:
            return struct.unpack_from("<H", code, token + 1)[0]
        # 入口是 dec timeslice（36 ff 0e 86 00），描述字為前一條 mov
        if code[token:token + 5] == b"\x36\xff\x0e\x86\x00" and \
                token >= 3 and code[token - 3] == 0xB8:
            return struct.unpack_from("<H", code, token - 2)[0]
        return None


# ---------------------------------------------------------------------------
# token 語意表（證據：handler 反組譯 + 流上下文，見 research_b.md §1/§4）
# token -> (助記符, 說明)；operand 長度由模擬器/修正表決定，不在此重複。
# ---------------------------------------------------------------------------
TOKEN_SEMANTICS = {
    # 敘述/型別描述字（0x35xx-0x37xx）
    0x3526: ("VARIANT_NEG", "Variant 一元取負 -x（表34f4 neg/fchs，保留型別標記）"),
    0x35C7: ("BOS_SKIP6", "迴圈/標籤結束標記（推測），operand=[ffff,slot,bound]"),
    0x3609: ("BOS52", "敘述開始 frame=52"),
    0x360F: ("BOS48", "敘述開始 frame=48"),
    0x361F: ("BOS36", "敘述開始 frame=36"),
    0x3625: ("BOS32", "敘述開始 frame=32"),
    0x3635: ("BOS20", "敘述開始 frame=20"),
    0x363B: ("BOS16", "敘述開始 frame=16"),
    0x364B: ("BOS4", "敘述開始 frame=4"),
    0x3651: ("BOS0", "敘述開始 frame=0"),
    0x365E: ("BOS_COLON", "同行冒號敘述分隔"),
    0x366B: ("MARK_SKIP4", "Else/EndIf 類標記（推測），operand=[ffff,slot]"),
    0x3705: ("PROCINIT", "模組初始化標記，operand 3 words"),
    0x3721: ("DECLARE", "Declare inline 記錄"),
    0x3728: ("DIM_UDT", "Dim 使用者型別/陣列，operand 2 words"),
    0x372B: ("DIM_TYPED", "Dim 型別標記，operand=[型別碼,上界/旗標]"),
    0x372D: ("DECL_VARIANT", "Dim Variant（推定，5 樣本零實例未證實）"),
    0x3730: ("DECL_LONG", "Dim Long，operand=slot"),
    0x3733: ("DECL_SINGLE", "Dim Single，operand=slot"),
    0x3736: ("DECL_CURRENCY", "Dim Currency（推定，5 樣本零實例未證實）"),
    0x3739: ("DECL_DOUBLE", "Dim Double，operand=slot"),
    0x373C: ("DECL_STRING", "Dim String，operand=slot"),
    0x373F: ("DECL_INTEGER", "Dim Integer，operand=slot"),
    0x3742: ("DECL_STATIC", "Static/Currency/函式回傳 slot 宣告，operand=slot"),
    0x3747: ("CONST_NUM", "Const 數值賦值標記"),
    0x374A: ("CONST_STR", "Const 字串賦值標記"),
    0x3753: ("EXPR_MARK", "運算式內 no-op 標記（desc 0x00ee，語意未完全解）"),
    0x3795: ("PUSH_FAR", "push ds; push 0x26（far 指標段）"),
    0x379E: ("METHOD_CALL", "控制項方法呼叫（runtime 0x24）"),
    0x37DD: ("PUSH_PROP_DESC", "push 屬性/控制項描述子，operand=描述子"),
    # 字面值
    0x2BFB: ("PUSH_0", "push 0"),
    0x2C03: ("PUSH_1", "push 1"),
    0x142B: ("TAG_INT", "推 Integer 型別標記 1（Variant 值+標記模型，非值1）"),
    0x2C4A: ("PUSH_IMM16", "push 立即值，operand=數值"),
    0x2C47: ("PUSH_IMM16B", "push 立即值（變體入口）"),
    0x2C72: ("PUSH_DOUBLE_LIT", "fld double 字面值，operand=8 bytes"),
    0x2C53: ("PUSH_CURRENCY_LIT", "Currency 字面值（後接 15af 續段，值/10000）"),
    0x15AF: ("CURRENCY_LIT_CONT", "Currency 字面值續段"),
    0x2C85: ("PUSH_LONG_LIT", "Long 字面值低字（後接續段 token）"),
    0x2C82: ("PUSH_LONG_LIT2", "Long 字面值入口（描述字前綴）"),
    0x2C92: ("PUSH_STRING_LIT", "字串字面值 inline 記錄"),
    0x2BAA: ("FLD1", "fld1（double 1.0）"),
    # 全域/區域變數存取（operand=slot）
    0x23AB: ("LOAD_GLOBAL_INT", "push 全域 Integer"),
    0x25DE: ("STORE_GLOBAL_INT", "存入全域 Integer"),
    0x25E9: ("STORE_GLOBAL_INT2", "存入全域 Integer（Const 段入口）"),
    0x234B: ("LOAD_GLOBAL_STRING", "push 全域 String far ptr（第四輪 handler 證據改名）"),
    0x232F: ("LOAD_GLOBAL_VAR", "push 全域變數（型別變體）"),
    0x23FE: ("LOAD_GLOBAL_DOUBLE", "fld 全域 Double"),
    0x262D: ("STORE_GLOBAL_DOUBLE", "fstp 存入全域 Double"),
    0x25C3: ("STORE_GLOBAL_STRING", "存入全域 String"),
    0x2498: ("LOAD_LOCAL_INT", "push 區域 Integer"),
    0x264D: ("STORE_LOCAL_INT", "存入區域 Integer"),
    0x24E3: ("LOAD_LOCAL_SINGLE", "fld 區域 Single"),
    0x2689: ("STORE_LOCAL_SINGLE", "存入區域 Single"),
    0x24F4: ("LOAD_LOCAL_DOUBLE", "fld 區域 Double"),
    0x269C: ("STORE_LOCAL_DOUBLE", "存入區域 Double"),
    0x240D: ("LOAD_LOCAL_LONG", "push 區域 Long"),
    0x24B7: ("LOAD_LOCAL_VAR", "push 區域變數（型別變體）"),
    0x2824: ("LOAD_LOCAL_ADDR", "push 區域變數位址（ByRef）"),
    # 陣列 / UDT / 屬性
    0x077A: ("LOAD_ARRAY_ADDR", "陣列元素位址，operand=[維度,描述子]"),
    0x0118: ("LOAD_ARRAY_ELEM", "讀陣列元素，operand=[維度,描述子]"),
    0x015F: ("STORE_ARRAY_ELEM", "存入陣列元素，operand=[維度,描述子]"),
    0x07DF: ("DECL_ARRAY_BEGIN", "陣列宣告開始"),
    0x0805: ("DECL_ARRAY", "陣列宣告，operand=[0002,描述子]"),
    0x432E: ("LOAD_UDT_FIELD", "讀 UDT 欄位，operand=欄位偏移"),
    0x43F1: ("STORE_UDT_FIELD", "存入 UDT 欄位，operand=欄位偏移"),
    0x38DE: ("GET_PROP", "讀控制項屬性，operand=屬性描述子"),
    0x385F: ("GET_PROP2", "讀控制項屬性（變體），operand=屬性描述子"),
    0x388A: ("SET_PROP", "寫控制項屬性（推測），operand=屬性描述子"),
    0x3834: ("LOAD_CTL", "載入控制項（推測），operand=描述子"),
    0x3960: ("PUSH_CTL_FRAME", "控制項參數框"),
    # 運算
    0x2CB5: ("ADD_INT", "Integer 加法"),
    0x2CC3: ("SUB_INT", "Integer 減法"),
    0x2CD1: ("MUL_INT", "Integer 乘法"),
    0x2CE1: ("IDIV_INT", "Integer 整除 \\"),
    0x2CED: ("NEG_INT", "Integer 取負/取餘家族（上下文判讀）"),
    0x2DBC: ("OR_INT", "Integer Or"),
    0x2DB1: ("AND_INT", "Integer And"),
    # Integer 比較（稽核修正）：vbrun100 seg2 handler 逐式定案。
    # 堆疊先 push a 再 push b；handler cmp 計算 a-b，條件成立 push -1：
    # 2d37 jne 跳過 dec -> a=b；2d4a je 跳過 -> a<>b；2d5d jg 跳過 -> a<=b；
    # 2d70 jl 跳過 -> a>=b；2d83 jle 跳過 -> a>b；2d96 jge 跳過 -> a<b。
    # 舊名 CMP_GE/GT/LT/LE 與實際運算子全數不符（推磚稽核發現），已更名。
    0x2D37: ("CMP_EQ", "Integer 比較 =（handler 2d37 jne）"),
    0x2D34: ("CMP_EQ_B", "Integer 比較 =（型別前綴變體，落入 2d37）"),
    0x2D4A: ("CMP_NE", "Integer 比較 <>（handler 2d4a je）"),
    0x2D5D: ("CMP_LE", "Integer 比較 <=（handler 2d5d jg）"),
    0x2D70: ("CMP_GE", "Integer 比較 >=（handler 2d70 jl）"),
    0x2D83: ("CMP_GT", "Integer 比較 >（handler 2d83 jle）"),
    0x2D96: ("CMP_LT", "Integer 比較 <（handler 2d96 jge）"),
    0x2F28: ("FADD", "Double 加法"),
    0x2F31: ("FSUB", "Double 減法"),
    0x2F3A: ("FMUL", "Double 乘法"),
    0x2F43: ("FDIV", "Double 除法"),
    0x2F81: ("FNEG", "Double 取負（推測）"),
    0x3008: ("FCMP_GT", "Double 比較 >（fxch+fcompp，ja 回 -1）"),
    0x13FE: ("INT_TO_LONG", "Integer 轉 Long"),
    0x140E: ("INT_TO_DOUBLE", "Integer 轉 Double"),
    0x1436: ("LONG_CMP", "Long 比較輔助（推測）"),
    0x144A: ("LONG_OP", "Long 運算輔助（推測）"),
    0x14A4: ("DOUBLE_FRAME", "Double 暫存框（推測）"),
    0x1658: ("DOUBLE_STORE_TMP", "Double 暫存存入（推測）"),
    0x2A5F: ("MARK_35", "描述字 0x35 標記（運算式）"),
    0x2B7D: ("MARK_CHAIN", "描述字鏈標記"),
    0x2B83: ("MARK_CHAIN2", "描述字鏈標記（變體）"),
    # 控制流程
    0x298D: ("IF_FALSE_BRANCH", "If 條件假跳躍，operand=標籤描述子"),
    0x298A: ("IF_FALSE_BRANCH2", "If/Select Case 條件假跳躍，operand=標籤描述子"),
    0x2987: ("IF_MARK", "If 描述字標記（0x49）"),
    0x18ED: ("BRANCH", "無條件跳躍，operand=標籤描述子"),
    0x18F0: ("BRANCH2", "無條件跳躍（變體），operand=標籤描述子"),
    0x2A71: ("BRANCH3", "無條件跳躍（變體），operand=標籤描述子"),
    0x18EA: ("BRANCH4", "無條件跳躍（Dim/Branch 家族），operand=標籤描述子"),
    0x18E7: ("BRANCH5", "無條件跳躍（變體），operand=標籤描述子"),
    0x18F9: ("LOOP_CHECK", "迴圈條件檢查（推測）"),
    0x0B33: ("CASE_BRANCH2", "Select Case 雙標籤分支，operand=[真標籤,假標籤]"),
    0x0B76: ("LOOP_MARK", "迴圈描述字標記（0x25）"),
    0x16C9: ("FOR_INIT_INT", "For 初始化，operand=[變數偏移,間接標籤]"),
    0x179D: ("FOR_NEXT_INT", "Next 比較，operand=[變數偏移,標籤]"),
    0x0504: ("ELSE_MARK", "Else/標籤 token"),
    # 呼叫
    0x3D76: ("CALL_PROC", "呼叫程序，operand=[nargs,desc]"),
    0x3D49: ("CALL_VIA_SLOT", "經 slot 呼叫程序/Declare，operand=[nargs,slot]"),
    0x4155: ("ARG_FRAME", "參數框，operand=frame bytes"),
    0x411D: ("CALL_RUNTIME", "runtime 呼叫輔助（函式呼叫序列）"),
    0x41A0: ("DECL_ARG", "Declare 字串參數轉換，operand=1 word"),
    0x15D4: ("DECL_CALL_BEGIN", "Declare 呼叫開始（存 p-code 指標）"),
    0x15FA: ("DECL_ARG_CONV", "Declare 參數轉換，operand=1 word"),
    0x41D6: ("DECL_CALL_CLEANUP", "Declare 呼叫清理，operand=字串參數數"),
    0x3F82: ("PROC_ENTRY_SUB", "Sub 程序入口 inline 參數描述子"),
    0x3F7F: ("PROC_ENTRY_FUNC", "Function 程序入口 inline 參數描述子"),
    0x3FD6: ("RETURN", "程序返回"),
    0x135E: ("END_PROC", "程序結束"),
    0x135B: ("END_PROC2", "程序結束（第二 token）"),
    # 其他已辨認
    0x1A7A: ("RUNTIME_FLAG", "runtime 旗標設定（推測）"),
    0x3408: ("VARIANT_SUB", "Variant 減法 -（分派表32af sub/fsubp）"),
    0x1513: ("VARIANT_TO_INT", "Variant 轉 Integer（表1537，消耗標記）"),
    0x1523: ("VARIANT_TO_DOUBLE", "Variant 轉 Double（表154f，消耗標記）"),
    0x3041: ("RND_OR_ABS", "Rnd/Abs 類 runtime 函式（推測）"),
    0x2E2D: ("FAR_CALL", "far call runtime（推測）"),
    0x0AFD: ("BRANCH_HELPER", "跳躍輔助（推測）"),
    0x15CC: ("PUSH_6", "push 6（runtime 入口）"),
    0x00E6: ("LOAD_ARRAY_ELEM_INT", "載入陣列 Integer 元素（operand=[1,desc]，call a51 算元素位址後 push [bx]；第五輪 handler 證實）"),
    0x0034: ("DESC_ENTRY2", "描述子入口 token（低位址家族）"),
    0x0000: ("DESC_WORD0", "描述字 0（低位址家族）"),
}

TOKEN_SEMANTICS.update({
    0x2D14: ("IDIV_LONG", "Long 整除 \\（thunk inline02h；上下文置中整除，信心高）"),
    0x151B: ("VARIANT_TO_LONG", "Variant 轉 Long（表1543，消耗標記）"),
    0x3118: ("RUNTIME_CALL2", "runtime 呼叫輔助"),
    0x3802: ("PUSH_PROP_DESC2", "push 屬性描述子（變體），operand 2 words"),
    0x2E17: ("SUB_LONG", "Long 減法"),
    0x2E04: ("ADD_LONG", "Long 加法"),
    0x1F2A: ("RUNTIME_CALL3", "runtime 呼叫入口（推測）"),
    0x08E4: ("DESC_ACCESS", "描述子存取家族（低位址入口）"),
    0x01CF: ("LOAD_ARRAY_ADDR2", "陣列元素位址（變體），operand=[維度,描述子]"),
    0x2FA1: ("FNEG", "Double 取負 fchs"),
    0x417E: ("STORE_SINGLE_TMP", "Single 暫存存入（推測）"),
    0x1571: ("TAG_SINGLE", "推 Single 型別標記 3"),
    0x1485: ("TAG_LONG", "推 Long 型別標記 2"),
    0x38E5: ("CTL_ARRAY", "控制項陣列元素，operand=[1,控制項描述子]，索引在堆疊"),
    0x2F4C: ("FPOW", "Double 次方 ^（handler 2f4c 起）"),
    0x02F8: ("DESC_ACCESS2", "描述子存取家族"),
    0x343F: ("VARIANT_ADD", "Variant 加法 +（表32b9 add/faddp，含字串串接）"),
    0x1B7B: ("COORD1_ABS_FPU", "圖形第一座標絕對（FPU 輸入，call1b0f）"),
    0x33FE: ("VARIANT_MUL", "Variant 乘法 *（表32a5 imul/fmulp）"),
    0x2836: ("LOAD_LOCAL_FIELD", "讀區域欄位，operand=描述子"),
    0x4327: ("ARRAY_DESC_REF", "陣列描述子引用，operand=描述子"),
    0x4325: ("ARRAY_DESC_REF2", "陣列描述子引用（變體）"),
    0x4329: ("ARRAY_DESC_REF3", "陣列描述子引用（變體）"),
    0x152B: ("TYPE_CHECK", "型別檢查（cmp al,5）"),
    0x0BA3: ("LOAD_LONG_DESC", "讀 Long 描述子，operand=描述子"),
    0x0CD5: ("PUSH_DESC_MASK", "push 描述子（遮罩），operand 2 words"),
})

TOKEN_SEMANTICS.update({
    0x2CFA: ("MOD_INT", "Integer Mod 餘數"),
    0x296C: ("IF_FALSE_LONG", "If Long 條件假跳躍，operand=標籤"),
    0x2949: ("IF_FALSE_VARIANT", "If Variant 條件假跳躍，operand=標籤"),
    0x297E: ("IF_FALSE_KIND4B", "If 條件假跳躍（kind4b），operand=標籤"),
    0x2987: ("IF_FALSE_KIND49", "If 條件假跳躍（kind49），operand=標籤"),
    0x2A68: ("BRANCH_KIND4A", "無條件跳躍（kind4a），operand=標籤"),
    0x0808: ("DIM_ARRAY_DESC", "Dim 陣列描述子，operand=[dims,slot]"),
    0x0B79: ("DISCARD_4B", "丟棄堆疊 4 bytes"),
    0x0AFD: ("CASE_DUP_BRANCH", "Select Case 複製比較值跳躍，operand=標籤"),
    0x18E4: ("BRANCH_KIND43", "無條件跳躍（kind43），operand=標籤"),
    0x18F9: ("LOOP_EXIT_BRANCH", "迴圈出口分支，operand=標籤"),
    0x16DD: ("FOR_INIT_LONG", "For Long 初始化，operand=[變數偏移,間接標籤]"),
    0x17CF: ("FOR_NEXT_LONG", "Next Long 比較，operand=[變數偏移,標籤]"),
    0x23C7: ("LOAD_GLOBAL_LONG_DIRECT", "push 全域 Long，operand=slot"),
    0x23D8: ("LOAD_GLOBAL_CURRENCY", "push 全域 Currency，operand=slot"),
    0x24CA: ("LOAD_LOCAL_CURRENCY", "push 區域 Currency，operand=slot"),
    0x25F7: ("STORE_GLOBAL_LONG", "存入全域 Long，operand=slot"),
    0x2608: ("STORE_GLOBAL_CURRENCY", "存入全域 Currency，operand=slot"),
    0x265D: ("STORE_LOCAL_LONG", "存入區域 Long，operand=slot"),
})


# 第四輪 B 線：家族 token 逐一 handler 反組譯精確語意（證據 work_v4/semantics/report.md）
TOKEN_SEMANTICS.update({
    0x00d2: ('LOAD_ARRAY_ELEM_INT_DEREF', '讀陣列 Integer 元素（解參照，seg2:00f4 push [bx]）'),
    0x01bb: ('STORE_ARRAY_ELEM_INT_DEREF', '存入陣列 Integer 元素（解參照，seg2:01dd pop [bx]）'),
    0x0294: ('LOAD_ARRAY_ELEM_SINGLE', '讀陣列 Single 元素（seg2:02a2 flds [bx]）'),
    0x035a: ('STORE_ARRAY_ELEM_SINGLE', '存入陣列 Single 元素（seg2:0368 fstps [bx]）'),
    0x0544: ('LOAD_ARRAY_ADDR_FAR', 'push 陣列元素 far ptr（seg2:0550 push dx/bx，call 0a51）'),
    0x059e: ('STORE_ARRAY_ELEM_STRING', '存入陣列 String 元素（seg2:05ac call 4921）'),
    0x075a: ('LOAD_ARRAY_ADDR_DEREF', 'push 陣列元素 far ptr（解參照，jmp 0780 lea [bx+4]/call 0a51）'),
    0x1490: ('DOUBLE_TO_INT', 'fistp word 轉 Integer（seg2:1495 fistps ss:[bx]，CInt）'),
    0x1579: ('PUSH_4B', 'push 4（seg2:1579 push 4）'),
    0x162b: ('PUSH_ERR', 'push Err 錯誤碼（push ss:2518，seg2:162b）'),
    0x171c: ('FOR_INIT_SINGLE', 'For Single 初始化（fld1/fstps [bp+di] 與上限，標籤跳躍 seg2:172d）'),
    0x179a: ('FOR_NEXT_INT_B', 'Next Integer（鏈入口 kind0x4e，code 179d）'),
    0x1831: ('FOR_NEXT_SINGLE', 'Next Single（fadds 步進/fcompp 比較，標籤跳躍 seg2:1861）'),
    0x1834: ('FOR_NEXT_SINGLE_B', 'Next Single（code 入口 seg2:1834）'),
    0x187d: ('BRANCH_B', '無條件跳躍（jmp 1861 mov si,es:[si]，operand=標籤）'),
    0x1a6e: ('GRAPHICS_STMT_80', '圖形敘述框（sub sp,0x42，al=0x80，seg2:1a6e，推測）'),
    0x1a83: ('GRAPHICS_STMT_6A', '圖形敘述框（kind0x6a，call 3818 ax=0x14，推測）'),
    0x1b6b: ('COORD1_ABS_INT', '圖形第一座標絕對（Integer，call1ac2）'),
    0x1b96: ('COORD1_STEP_FPU', '圖形第一座標 Step（FPU，call1b0b，pair1+=位移）'),
    0x1bb2: ('COORD2_ABS_FPU', '圖形第二座標絕對（FPU，call1b0f）'),
    0x1bd3: ('COORD2_STEP_FPU', '圖形第二座標 Step（FPU，pair2=pair1+位移）'),
    0x1c78: ('GRAPHICS_CIRCLE', 'Circle 圖形敘述（ftst/fmuls [bp+28]，seg2:1c78，推測）'),
    0x1f30: ('GRAPHICS_LINE_END', 'Line 圖形敘述尾（operand=0/1，lodsw 檢查，seg2:1f41，推測）'),
    0x228b: ('QBCOLOR', 'QBColor（pop 0-15，push cs 表格 Long，seg2:2296）'),
    0x22d5: ('GRAPHICS_REFRESH', '圖形更新（push [bp+38]/[bp+40]，call 3818 ax=0x26，推測）'),
    0x2345: ('LOAD_GLOBAL_STRING_DEREF', 'push 全域 String far ptr（鏈入口，code 234b push [bx+2]/[bx]）'),
    0x237a: ('LOAD_GLOBAL_SINGLE', 'fld 全域 Single（bx=[slot] 解參照，seg2:237a flds [bx]）'),
    0x23b6: ('LOAD_GLOBAL_INT_DEREF', 'push 全域 Integer（解參照，seg2:23b6 起 push [bx]）'),
    0x23c4: ('LOAD_GLOBAL_STRING', 'push 全域 String far ptr（鏈入口，code 23c7 push [bx+2]/[bx]）'),
    0x2464: ('LOAD_LOCAL_SINGLE_DEREF', 'fld 區域 Single（far ptr 解參照，seg2:2470 flds [bx]）'),
    0x2495: ('LOAD_LOCAL_INT_B', 'push 區域 Integer（鏈入口 kind0b，code 2498 push [bp+di]）'),
    0x24ab: ('LOAD_LOCAL_LONG_B', 'push 區域 Long（鏈入口，code 24b7 push [bp+di+2]/[bp+di]）'),
    0x24b4: ('LOAD_LOCAL_LONG_C', 'push 區域 Long（鏈入口 mov ax,0x000b，code 24b7）'),
    0x2502: ('STORE_GLOBAL_INT_DEREF_B', '存入全域 Integer（解參照，code 2505）'),
    0x2505: ('STORE_GLOBAL_INT_DEREF', '存入全域 Integer（bx=[slot] 解參照，seg2:2511 pop [bx]）'),
    0x255c: ('STORE_GLOBAL_SINGLE', 'fstp 存入全域 Single（解參照，seg2:2568 fstps [bx]）'),
    0x2591: ('STORE_GLOBAL_STRING_DEREF_B', '存入全域 String（鏈入口，code 2594 call 4921 字串賦值）'),
    0x2594: ('STORE_GLOBAL_STRING_DEREF', '存入全域 String（解參照，seg2:25a6 call 4921）'),
    0x25c6: ('STORE_GLOBAL_STRING_B', '存入全域 String（code 入口 seg2:25c6 call 4921）'),
    0x264a: ('STORE_LOCAL_INT_B', '存入區域 Integer（鏈入口 kind0c，code 264d pop [bp+di]）'),
    0x265a: ('STORE_LOCAL_LONG_B', '存入區域 Long（鏈入口，code 265d pop [bp+di]/[bp+di+2]）'),
    0x26ac: ('STORE_STRING_VAR', '存入 String 變數（seg2:26bd call 4921 字串賦值，敘述尾）'),
    0x26af: ('STORE_GLOBAL_LONG_DEREF', '存入全域 Long（解參照，seg2:26af 起 pop [bx]/[bx+2]）'),
    0x26d7: ('STORE_LOCAL_INT_DEREF', '存入區域 Integer（far ptr 解參照，seg2:26e3 pop [bx]）'),
    0x2788: ('LOAD_UDT_ADDR', 'push UDT 變數 far ptr（鏈入口，code 279a push ss:2e2a/[bx]，後接 LOAD_UDT_FIELD）'),
    0x279a: ('LOAD_UDT_ADDR_B', 'push UDT 變數 far ptr（code 入口 seg2:279a）'),
    0x27ad: ('LOAD_GLOBAL_STRING_DEREF_B', 'push 全域 String far ptr（解參照 seg2:27b7，空字串檢查）'),
    0x2821: ('LOAD_LOCAL_ADDR_B', 'push 區域變數位址（鏈入口，code 2824 push ss:[bp+ax]）'),
    0x2833: ('LOAD_STRING_ADDR', 'push String 變數 far ptr（bx=[slot]+[bp-18]，seg2:283e push ss:2558/bx；字串賦值左值）'),
    0x288a: ('LOAD_GLOBAL_VARIANT_DEREF', 'push 全域 Variant（seg2:2897 call 4908，tag 在 [bx-8]）'),
    0x294c: ('IF_FALSE_VARIANT_B', 'If Variant 條件假跳躍（mov bx,2952 分派，operand=標籤）'),
    0x296f: ('IF_FALSE_LONG_B', 'If Long 條件假跳躍（pop ax/dx，or，jne，operand=標籤 seg2:2975）'),
    0x2aa4: ('DOEVENTS', 'DoEvents（operand=0，call 4921 id0x4a，敘述尾，推測）'),
    0x2ae5: ('PRINT_FILE_END', 'Print# 敘述尾（call 4921，推測）'),
    0x2aeb: ('PRINT_FILE_ITEM', 'Print# 項目（call 4921 id0x82，推測）'),
    0x2af1: ('PRINT_FILE_ITEM_B', 'Print# 項目變體（推測）'),
    0x2afd: ('PRINT_FILE_ITEM_C', 'Print# 項目變體（call 4921 id0x82，推測）'),
    0x2b74: ('STRING_OP_65', '字串 runtime 入口（call 4921，desc kind0x65，檔案敘述上下文，推測）'),
    0x2b86: ('MARK_86', '描述字 kind0x86 標記（mov ax,0x86; NEXT，Print# 類敘述內，推測）'),
    0x2ba1: ('PUSH_DOUBLE_0', 'fldz（Double 0.0，seg2:2ba1）'),
    0x2bb3: ('PUSH_DOUBLE_2', 'fild word cs:[2b8d]=2（Double 2.0）'),
    0x2bc0: ('PUSH_DOUBLE_3', 'fild word cs:[2b8f]=3（Double 3.0）'),
    0x2bc5: ('PUSH_DOUBLE_4', 'fild word cs:[2b91]=4（Double 4.0）'),
    0x2bc7: ('PUSH_DOUBLE_4B', 'fild Double 4.0（變體入口 seg2:2bc7）'),
    0x2bcc: ('PUSH_DOUBLE_5', 'fild word cs:[2b93]=5（Double 5.0）'),
    0x2bce: ('PUSH_DOUBLE_5B', 'fild Double 5.0（變體入口 seg2:2bce）'),
    0x2bd5: ('PUSH_DOUBLE_6', 'fild word cs:[2b95]=6（Double 6.0）'),
    0x2bf8: ('PUSH_0B', 'push 0（鏈入口 mov ax,0xe4，code 2bfb push 0）'),
    0x2da6: ('NOT_INT', 'Integer Not（seg2:2da8 not word ss:[bx]）'),
    0x2df7: ('TO_BOOL_INT', '非零轉 -1/0（seg2:2df7 pop ax/cwd/neg/adc/push dx）'),
    0x2e6a: ('NOT_LONG', 'Long Not（seg2:2e6c not 兩 word）'),
    0x2efc: ('CMP_LONG_GT', 'Long > 比較（call 2eca，ja push -1，推測）'),
    0x2f93: ('SQR_DOUBLE', 'Sqr（kind0x87 分派 jmp 2f5c，上下文 FMUL/FLD1/FADD 後，推測）'),
    0x2faa: ('ABS_DOUBLE', 'fabs（seg2:2faa）'),
    0x2fe2: ('FCMP_NE', 'Double <> 比較（call 2fcd fcompp，jne push -1）'),
    0x3190: ('CMP_STRING_EQ', 'String = 比較（call 3126 字串比較，je push -1）'),
    0x3199: ('CMP_STRING_NE', 'String <> 比較（call 3126，jne push -1）'),
    0x349d: ('VARIANT_CMP_NE', 'Variant <> 分派（tag6 字串走 3190，數值走 2fe2）'),
    0x34c4: ('VARIANT_CMP_EQ', 'Variant = 分派（dx=3199/cx=302e，推測）'),
    0x34e9: ('VARIANT_CMP_GT', 'Variant >（cx=3008 Double GT/dx=3175 String GT）'),
    0x352e: ('VARIANT_OP_35', 'Variant 運算分派（mov bx,3500; jmp 3b9d）'),
    0x35e0: ('BOS80', '敘述開始 frame=80（dec 入口，前 mov ax,0x5000）'),
    0x35ed: ('BOS72', '敘述開始 frame=72（mov ax,0x4800）'),
    0x35f0: ('BOS68', '敘述開始 frame=68（mov ax,0x4400）'),
    0x35f9: ('BOS64', '敘述開始 frame=64（dec 入口，前 mov ax,0x4000）'),
    0x3606: ('BOS56', '敘述開始 frame=56（mov ax,0x3800）'),
    0x361c: ('BOS40', '敘述開始 frame=40（mov ax,0x2800）'),
    0x3632: ('BOS24', '敘述開始 frame=24（mov ax,0x1800）'),
    0x3638: ('BOS16B', '敘述開始 frame=16（mov ax,0x1000 入口）'),
    0x3648: ('BOS8', '敘述開始 frame=8（mov ax,0x0800）'),
    0x364e: ('BOS0B', '敘述開始 frame=0（mov ax,0 入口）'),
    0x3723: ('DIM_DECL_MARK', 'Dim/Declare 描述字標記（inc si×2，mov ax,0x15/0x16，推測）'),
    0x37d2: ('PUSH_PROP_TARGET', 'push 控制項物件 ptr（call 3767 解析描述子，push cx/bx，operand=描述子）'),
    0x37ec: ('LOAD_CTL_STRING', 'push 控制項 String far ptr（seg2:37f7 push cx/bx，call 49ae，推測）'),
    0x3935: ('GET_PROP_IDX', '讀控制項屬性（call 3765，operand=[1,描述子]，jmp 38ef）'),
    0x393c: ('SET_PROP_IDX', '寫控制項屬性（call 3765，operand=[1,描述子]，jmp 3917，推測）'),
    0x3977: ('CTL_METHOD_CALL', '控制項方法呼叫（mov ax,0x30 分派，operand=-8 固定，seg2:3987 call 3818）'),
    0x398d: ('PUSH_VARIANT_TEMP', '複製 Variant 暫存（call 4299，movsw×4，operand=負偏移）'),
    0x3bd2: ('RUNTIME_STMT_6C', 'runtime 敘述分派 id0x6c（jmp 3c44）'),
    0x3c27: ('RUNTIME_STMT_3C27', 'runtime 敘述入口（seg2:3c27，檔案 Print# 上下文，推測）'),
    0x3c6e: ('RUNTIME_STMT_67', 'runtime 敘述分派 id0x67（jmp 3c72）'),
    0x3ca4: ('RUNTIME_STMT_6F', 'runtime 敘述分派 id0x6f（jmp 3c46，bx=2）'),
    0x3cad: ('RUNTIME_STMT_69', 'runtime 敘述分派 id0x69（jmp 3c72，bx=-2）'),
    0x3cc7: ('RUNTIME_STMT_6B', 'runtime 敘述分派 id0x6b（jmp 3c72，bx=2）'),
    0x423b: ('PUSH_TEMP_ADDR', 'push 暫存 far ptr（call 4299 算位址，operand=負偏移如 -2）'),
    0x46cb: ('CHR_STR', 'Chr$（call 4908 id06，上下文 Chr$(13)/Chr$(10) 串接）'),
    0x46df: ('STRING_FN_46DF', '字串函式（call 4908 id0xbb，推測）'),
    0x46f1: ('STRING_FN_46F1', '字串函式（call 4908，上下文 PUSH_2 INT_TO_LONG，推測）'),
    0x4734: ('LEN_STR', 'Len（inc si×2 跳 operand，call 4908 id09，上下文 If Len()=，推測）'),
    0x473c: ('STR_STR', 'Str$（call 4908，上下文數值轉字串後 DECL_ARG/串接，推測）'),
    0x4742: ('LEFT_STR', 'Left$ 類（call 4908，上下文 PUSH_1/2 INT_TO_LONG 後，推測）'),
    0x474a: ('RIGHT_STR', 'Right$ 類（call 4908，上下文 PUSH_1/5 INT_TO_LONG 後，推測）'),
    0x475e: ('STRING_FN_475E', '字串函式（call 4908，上下文 PUSH_1 INT_TO_LONG 後接字串比較，推測 Mid$/Left$）'),
    0x4764: ('VARIANT_FN_4764', 'Variant runtime 函式（call 4908 id0xd3，推測）'),
    0x4770: ('VARIANT_FN_4770', 'Variant runtime 函式（call 4908，推測）'),
    0x477c: ('DOUBLE_TO_SINGLE_TMP', 'fstp Single 至堆疊暫存（seg2:4781 fstps ss:[bx]）'),
    0x47d0: ('VARIANT_FN_47D0', 'Variant runtime 函式（call 4908 id0xdd，推測）'),
    0x47d6: ('VARIANT_TO_DOUBLE', 'Variant 轉 Double（call 48fe id0x0b，上下文 GET_PROP 後）'),
    0x4ae8: ('ON_ERROR_SET', 'On Error 設定（operand=標籤/-1，mov [bp-6]，清 ss:2518，推測）'),
})

BOS_TOKENS = {0x3609, 0x360F, 0x361F, 0x3625, 0x3635, 0x363B, 0x364B, 0x3651,
              0x35E0, 0x35ED, 0x35F0, 0x35F9, 0x3606, 0x361C, 0x3632,
              0x3638, 0x3648, 0x364E}  # 第四輪 frame 8-80 補齊
DECL_TYPES = {0x373F: "Integer", 0x373C: "String", 0x3730: "Long",
              0x3733: "Single", 0x3739: "Double",
              0x372D: "Variant（推定，未證實）", 0x3736: "Currency（推定，未證實）"}
ARG_TYPES = {0: "Any", 1: "Integer", 2: "Long", 3: "Single", 4: "Double",
             5: "Currency", 6: "String", 7: "Variant（推定）", 8: "ctl"}
DESCRIPTOR_TYPES = {0x99: "常數", 0x89: "變數", 0x81: "變數變體",
                    # 0xc8 全域陣列（Rattler 稽核：mpdirdx/mpdirdy/mpdirCW/
                    # mpdirCCW/mpdirB 描述子 type=c8，舊表漏列致 slot_ 未定名）
                    0xC8: "陣列", 0xC9: "陣列",
                    0xA1: "函式/Declare", 0xAE: "函式回傳變數",
                    0x8E: "區域變數", 0x8D: "參數", 0x8A: "靜態區域",
                    0x86: "區域字串", 0x88: "全域字串變數",
                    0x98: "字串常數", 0xCA: "區域陣列",
                    0x0E: "區域變數", 0x80: "全域變數",
                    0x9A: "常數變體（推定）", 0x82: "常數變體（推定）",
                    0xA9: "函式/Declare（a9，words=2 值=desc）"}


def push_small_value(tok):
    """push 小整數 handler：0x2BFB=0、0x2C03=1、0x2C0E=2 起每 +6 一值。"""
    if tok == 0x2BFB:
        return 0
    if tok == 0x2C03:
        return 1
    if tok >= 0x2C0E and (tok - 0x2C0E) % 6 == 0:
        v = 2 + (tok - 0x2C0E) // 6
        if v <= 11:
            return v
    return None


def token_semantics(tok):
    if tok in TOKEN_SEMANTICS:
        return TOKEN_SEMANTICS[tok]
    small = push_small_value(tok)
    if small is not None:
        return (f"PUSH_{small}", f"push 小整數 {small}")
    if 0x3500 <= tok <= 0x37FF:
        return ("TYPE_MARKER", "描述字表標記（未分類入口）")
    if tok < 0x1000:
        return ("DESC_ACCESS", "描述子入口家族（陣列/UDT 存取變體，"
                               "operand 由模擬器決定）")
    # 家族層級分類（依 vbrun100 handler 位址區間與已知鄰居歸納；
    # 僅家族語意，精確助記符待 handler 逐一反組譯，報告明示）
    for lo, hi, mn, desc in (
            (0x2300, 0x24FF, "LOAD_FAMILY", "載入變數家族變體"),
            (0x2500, 0x26FF, "STORE_FAMILY", "存入變數家族變體"),
            (0x2700, 0x28FF, "LOAD_ADDR_FAMILY", "載入位址/區域家族變體"),
            (0x2900, 0x2AFF, "CTRL_FAMILY", "控制流程家族變體"),
            (0x2B00, 0x2BFF, "PUSH_FAMILY", "push 家族變體"),
            (0x2C00, 0x2CFF, "PUSH_FAMILY", "push 家族變體"),
            (0x2D00, 0x2DFF, "CMP_OP_FAMILY", "比較/運算家族變體"),
            (0x2E00, 0x2FFF, "ARITH_FAMILY", "算術家族變體"),
            (0x3000, 0x34FF, "RUNTIME_FAMILY", "runtime 函式/表格家族"),
            (0x3800, 0x39FF, "CTL_PROP_FAMILY", "控制項/屬性家族變體"),
            (0x3A00, 0x3FFF, "CALL_FAMILY", "呼叫/程序家族變體"),
            (0x4000, 0x43FF, "DESC_FAMILY", "描述子/UDT 家族變體"),
            (0x4400, 0x4FFF, "RUNTIME_FN_FAMILY", "runtime 內建函式家族"),
            (0x1000, 0x22FF, "RUNTIME_HELPER_FAMILY", "runtime 輔助家族")):
        if lo <= tok <= hi:
            return (mn, desc + "（家族分類，精確語意未逐一證實）")
    return (None, None)


# ---------------------------------------------------------------------------
# 符號池：記錄 [len u8][name][hash u16][flag u8]
# ---------------------------------------------------------------------------
def symbol_run(blob, start):
    recs, p = [], start
    while p < len(blob):
        ln = blob[p]
        if ln == 0 or ln > 40 or p + 1 + ln + 3 > len(blob):
            break
        name = blob[p + 1:p + 1 + ln]
        if not re.fullmatch(rb"[A-Za-z_][A-Za-z0-9_]*", name):
            break
        h, flag = struct.unpack_from("<HB", blob, p + 1 + ln)
        recs.append({"off": p, "name": name.decode(), "hash": h, "flag": flag})
        p += ln + 4
    return recs, p


def find_symbol_pools(blob, min_recs=4):
    pools, i = [], 0
    while i < len(blob) - 8:
        recs, end = symbol_run(blob, i)
        if len(recs) >= min_recs:
            pools.append({"start": i, "end": end, "records": recs})
            i = end
        else:
            i += 1
    return pools


def discover_symbase(blob, pool):
    """symbase 評分搜尋：描述子樣式記錄 [symoff][f2][words][type 已知]
    的 symoff 命中符號記錄者越多，base 越可信（Form1 實測 250 vs 次名 70）。
    回傳 (symbase, hits, 次名 hits)。"""
    cnt = collections.Counter()
    for off in range(0, len(blob) - 8):
        symoff = struct.unpack_from("<H", blob, off)[0]
        words, typ = blob[off + 4], blob[off + 5]
        if typ in DESCRIPTOR_TYPES and words <= 16:
            cnt[symoff] += 1
    rec_offs = [r["off"] for r in pool["records"]]
    scored = []
    for d in range(0, 4096):
        base = pool["start"] - d
        if base < 0:
            break
        hits = sum(cnt.get(r - base, 0) for r in rec_offs)
        scored.append((hits, base))
    scored.sort(reverse=True)
    if not scored:
        return pool["start"], 0, 0
    best_hits, best_base = scored[0]
    second = scored[1][0] if len(scored) > 1 else 0
    return best_base, best_hits, second


# ---------------------------------------------------------------------------
# 程序表頭鏈走訪（research_a.md §1）
# init 表頭 [ffff][a][0000][1800]；程序表頭 13B
# [00][desc][f3][ff][a][b][1800]；code_len=a-4，尾 ENDPROC 對；fd 結束。
# ---------------------------------------------------------------------------
def _walk_from(blob, hdr_off):
    if hdr_off + 8 > len(blob):
        return None
    a = struct.unpack_from("<H", blob, hdr_off + 2)[0]
    procs = []
    code_start = hdr_off + 8
    desc = f3 = ff = None
    while True:
        code_len = a - 4
        code_end = code_start + code_len
        if code_len < 4 or code_end > len(blob):
            return None
        endproc_ok = blob[code_end - 4:code_end] == b"\x5e\x13\x5b\x13"
        procs.append({"desc": desc, "f3": f3, "ff": ff, "a": a,
                      "code_start": code_start, "code_end": code_end,
                      "code_len": code_len, "endproc_ok": endproc_ok,
                      "is_init": desc is None})
        if blob[code_end:code_end + 1] == b"\xfd":
            return {"init_hdr": hdr_off, "procs": procs,
                    "end_off": code_end, "terminated": True}
        hdr = blob[code_end:code_end + 13]
        if len(hdr) < 13 or hdr[0] != 0 or hdr[11:13] != b"\x18\x00":
            return {"init_hdr": hdr_off, "procs": procs,
                    "end_off": code_end, "terminated": False}
        _, desc, f3, ff, a, bb, _ = struct.unpack("<BHHHHHH", hdr)
        if bb not in (a - 6, a - 8):  # 大程序實測 b=a-8（Rockford）
            return {"init_hdr": hdr_off, "procs": procs,
                    "end_off": code_end, "terminated": False}
        code_start = code_end + 13


def walk_procs(blob):
    """找 init 表頭候選逐一試走，取 ENDPROC 全對齊且程序數最多者
    （fd 終止為加分；大模組鏈可能未以 fd 終止，Rockford 實測）。"""
    best = None
    for m in re.finditer(rb"\xff\xff....\x18\x00", blob, re.S):
        w = _walk_from(blob, m.start())
        if not w or not all(p["endproc_ok"] for p in w["procs"]):
            continue
        score = (len(w["procs"]), w["terminated"])
        if best is None or score > best[0]:
            best = (score, w)
    return best[1] if best else None


def proc_entry(blob, proc):
    """程序開頭 BOS 群 + PROCENTRY inline 參數記錄 / PROCINIT。"""
    p = proc["code_start"]
    bos = 0
    while blob[p:p + 2] == b"\x51\x36":
        bos += 1
        p += 2
    tok = struct.unpack_from("<H", blob, p)[0] if p + 2 <= len(blob) else None
    out = {"bos": bos, "entry_tok": tok, "entry_off": p}
    if tok in (0x3F82, 0x3F7F) and p + 10 <= len(blob):
        n, desc, kind, nparam = struct.unpack_from("<HHHH", blob, p + 2)
        params = []
        for i in range(nparam):
            if p + 18 + 8 * i > len(blob):
                break
            slot, typ, x, z = struct.unpack_from("<HHHH", blob, p + 10 + 8 * i)
            params.append({"slot": slot, "type": typ, "x": x, "z": z})
        out.update(n=n, desc=desc, kind=kind, nparam=nparam, params=params,
                   is_function=(tok == 0x3F7F),
                   n_ok=(n == 6 + 8 * nparam))
    elif tok == 0x3705 and p + 8 <= len(blob):
        out["operands"] = [struct.unpack_from("<h", blob, p + 2 + 2 * i)[0]
                           for i in range(3)]
    return out


# ---------------------------------------------------------------------------
# 描述子表 / slot 命名（research_a.md §2）
# 全域區變長記錄鏈自動發現；描述子區鏡像 slot = globals_end_slot +
# (off - desc_area_start)，desc_area_start = globals_end + 8。
# ---------------------------------------------------------------------------
def discover_global_chain(blob, symmap, symbase, limit=None):
    """找最長全域描述子記錄鏈（symoff 可解析、type 已知）。"""
    if limit is None:
        limit = symbase
    limit = min(limit, len(blob))
    best = None
    for start in range(0, limit):
        off, n, slot = start, 0, 0x74
        recs = []
        while off + 6 <= limit:
            if blob[off:off + 2] == b"\x18\x01":
                recs.append({"off": off, "slot": slot, "name": "(prefix 18 01)",
                             "type": None, "size": 2})
                slot += 2
                off += 2
                n += 1
                continue
            symoff, f2 = struct.unpack_from("<HH", blob, off)
            words, typ = blob[off + 4], blob[off + 5]
            if typ not in DESCRIPTOR_TYPES or words > 16 or symoff not in symmap:
                break
            size = 24 if typ == 0xC9 else 6 + 2 * words
            rec = {"off": off, "symoff": symoff, "name": symmap[symoff],
                   "field2": f2, "words": words, "type": typ, "size": size,
                   "value_hex": blob[off + 6:off + size].hex(" ")}
            if typ == 0xA1:
                rec["slot"] = None
                rec["desc"] = struct.unpack_from("<H", blob, off + 6)[0]
            else:
                rec["slot"] = slot
                slot += size
            recs.append(rec)
            off += size
            n += 1
            if n > 2000:
                break
        if n >= 3 and (best is None or n > best[0]):
            best = (n, start, off, slot, recs)
    if best is None:
        return None
    n, start, end, end_slot, recs = best
    return {"start": start, "end": end, "end_slot": end_slot, "records": recs}


def descriptor_area_names(blob, symmap, symbase, desc_start, slot_base, limit=None):
    """描述子區 8-byte 格位 + 2-byte 步距補掃描命名 slot。"""
    if limit is None:
        limit = symbase
    limit = min(limit, len(blob))
    names = {}
    records = []
    for off in range(desc_start, limit, 8):
        if off + 8 > len(blob):
            break
        symoff, f2 = struct.unpack_from("<HH", blob, off)
        typ = blob[off + 5]
        slot = slot_base + off - desc_start
        name = symmap.get(symoff)
        records.append({"off": off, "slot": slot, "symoff": symoff,
                        "name": name, "field2": f2, "words": blob[off + 4],
                        "type": typ,
                        "value": struct.unpack_from("<h", blob, off + 6)[0]})
        if name and typ in DESCRIPTOR_TYPES and slot not in names:
            names[slot] = name
    # 2-byte 步距補掃描（區域變數記錄不全在 8-byte 格線上）
    for off in range(desc_start, limit - 8, 2):
        symoff = struct.unpack_from("<H", blob, off)[0]
        typ = blob[off + 5]
        if typ in DESCRIPTOR_TYPES and symoff in symmap:
            slot = slot_base + off - desc_start
            if slot not in names:
                names[slot] = symmap[symoff]
    return names, records


class Module:
    def __init__(self, rcdata_id, blob, file_off=0):
        self.id = rcdata_id
        self.blob = blob
        self.file_off = file_off
        self.is_form = blob[:2] == b"\x23\xcc"
        self.name = None
        if self.is_form and len(blob) > 16:
            ln = blob[14]
            if 0 < ln <= 40:
                self.name = blob[15:15 + ln].decode("latin1", "replace")
        self.pools = find_symbol_pools(blob)
        # 主符號池 = 記錄最多者；symbase 評分搜尋
        self.main_pool = max(self.pools, key=lambda p: len(p["records"])) \
            if self.pools else None
        self.symbase = None
        self.symbase_hits = 0
        self.symbase_second = 0
        self.symmap = {}
        if self.pools:
            # 以 symbase 評分最高者為準（GLB 參數池優於公開池）
            cands = [(discover_symbase(blob, p), p) for p in self.pools]
            (base, hits, second), _pool = max(
                cands, key=lambda c: (c[0][1], len(c[1]["records"])))
            self.symbase, self.symbase_hits, self.symbase_second = \
                base, hits, second
            # 同 base 的其他池（GLB 參數池）一併併入 symmap
            for pool in self.pools:
                for r in pool["records"]:
                    self.symmap.setdefault(r["off"] - base, r["name"])
        self.symbols = self.main_pool["records"] if self.main_pool else []
        self.walk = walk_procs(blob)
        self.procs = self.walk["procs"] if self.walk else []
        for proc in self.procs:
            proc["entry"] = proc_entry(blob, proc)
        self.code_start = self.procs[0]["code_start"] if self.procs else None
        # 全域描述子鏈 + slot 命名
        self.global_chain = None
        self.slot_names = {}
        self.desc_area_records = []
        if self.symbase is not None and self.symmap:
            limit = max(self.symbase, self.code_start or 0)
            chain = discover_global_chain(blob, self.symmap, self.symbase,
                                          limit=limit)
            if chain:
                self.global_chain = chain
                for rec in chain["records"]:
                    if rec.get("slot") is not None and rec.get("name") \
                            and not rec["name"].startswith("("):
                        self.slot_names[rec["slot"]] = rec["name"]
                desc_start = chain["end"] + 8
                if desc_start < limit:
                    names, records = descriptor_area_names(
                        blob, self.symmap, self.symbase,
                        desc_start, chain["end_slot"], limit=limit)
                    for slot, name in names.items():
                        self.slot_names.setdefault(slot, name)
                    self.desc_area_records = records
                    self.desc_area_start = desc_start
        self.form_strings = self._form_strings()

    def _form_strings(self):
        limit = self.symbols[0]["off"] if self.symbols else len(self.blob)
        out, i = [], 0
        blob = self.blob
        while i < min(limit, len(blob) - 2):
            ln = blob[i]
            if 2 <= ln <= 40 and i + 1 + ln <= len(blob):
                s = blob[i + 1:i + 1 + ln]
                if all(32 <= c < 127 for c in s) and \
                        re.fullmatch(rb"[&A-Za-z0-9_ .'\-\(\)]+", s):
                    out.append({"off": i, "text": s.decode("latin1")})
                    i += 1 + ln
                    continue
            i += 1
        return out

    def slot_name(self, slot):
        return self.slot_names.get(slot)

    def prop_name(self, operand):
        """限定屬性 operand = 符號記錄 symoff（相對 symbase），
        名稱在 symmap。時鐘座標稽核定案：rodent 1083=left、1066=top、
        1016=width、1035=height、981=cxField、1025=cxChar 等全數吻合；
        舊版未解析而輸出 prop_xxxx，誤導座標判讀。"""
        return self.symmap.get(operand)


# ---------------------------------------------------------------------------
# token 對齊解碼（逐程序，失步定位不重同步）
# ---------------------------------------------------------------------------
def decode_proc(blob, proc, handlers):
    """回傳 (instructions, desync_off or None)。
    handlers=None 時只用內建表（operand 長度未知者標 UNKNOWN_OPLEN）。"""
    p, end = proc["code_start"], proc["code_end"]
    insns = []
    while p < end - 1:
        tok = struct.unpack_from("<H", blob, p)[0]
        if handlers is not None:
            oplen = handlers.operand_len(tok)
        elif tok in INLINE_TOKENS:
            oplen = INLINE_TOKENS[tok]
        elif tok in OPLEN_OVERRIDE:
            oplen = OPLEN_OVERRIDE[tok]
        else:
            oplen = None
        mnemonic, desc = token_semantics(tok)
        insn = {"off": p, "token": tok, "mnemonic": mnemonic,
                "semantic": desc, "operands": []}
        if oplen is None:
            insn["mnemonic"] = mnemonic or "UNKNOWN_OPLEN"
            insn["desync"] = True
            insns.append(insn)
            return insns, p
        if isinstance(oplen, str):
            if oplen == "string":
                if p + 8 > end:
                    return insns, p
                total_w, pool_desc, ln = struct.unpack_from("<HHH", blob, p + 2)
                total = 6 + ln + (ln & 1)
                insn["operands"] = [pool_desc, ln]
                insn["string"] = blob[p + 8:p + 8 + ln].decode(
                    "latin1", "replace")
                insns.append(insn)
                p += 2 + total
                continue
            if oplen == "declare":
                if p + 4 > end:
                    return insns, p
                total = struct.unpack_from("<H", blob, p + 2)[0]
                insn["declare_raw"] = blob[p + 2:p + 4 + total].hex(" ")
                insn["operands"] = [total]
                insns.append(insn)
                p += 4 + total
                continue
            if oplen == "skip":
                if p + 4 > end:
                    return insns, p
                n = struct.unpack_from("<H", blob, p + 2)[0]
                insn["operands"] = [n] + [
                    struct.unpack_from("<H", blob, p + 4 + 2 * i)[0]
                    for i in range(min(n // 2, 12))]
                insns.append(insn)
                p += 4 + n
                continue
            # branch / end：1 word operand
            insn["operands"] = [struct.unpack_from("<H", blob, p + 2)[0]] \
                if p + 4 <= end else []
            insns.append(insn)
            p += 4
            continue
        operands = []
        for k in range(oplen // 2):
            q = p + 2 + 2 * k
            if q + 2 <= len(blob):
                operands.append(struct.unpack_from("<H", blob, q)[0])
        if oplen % 2:
            insn["operand_odd_byte"] = blob[p + 2 + oplen - 1] \
                if p + 2 + oplen <= len(blob) else None
        insn["operands"] = operands
        insn["oplen"] = oplen
        if tok == 0x2C72 and p + 10 <= len(blob):
            insn["double"] = struct.unpack_from("<d", blob, p + 2)[0]
        insns.append(insn)
        p += 2 + oplen
    if p != end:
        return insns, p
    return insns, None


# ---------------------------------------------------------------------------
# Declare 結構化解析（research_b.md §3）
# 記錄: 3721 | total | desc | flags | nargs | arg×8B | dll len-prefixed | pad
# arg: [symoff][00][flag][型別碼][extra]
# ---------------------------------------------------------------------------
def parse_declare(insn, glb_symmap):
    raw = bytes.fromhex(insn["declare_raw"])
    if len(raw) < 8:
        return None
    total, desc, flags, nargs = struct.unpack_from("<HHHH", raw, 0)
    args = []
    p = 8
    for _ in range(nargs):
        if p + 8 > len(raw):
            break
        symoff, zero, flag, typecode, extra = struct.unpack_from(
            "<HHBHH", raw, p) if False else (0, 0, 0, 0, 0)
        symoff = struct.unpack_from("<H", raw, p)[0]
        zero = raw[p + 2]
        flag = raw[p + 3]
        typecode, extra = struct.unpack_from("<HH", raw, p + 4)
        args.append({"symoff": symoff, "name": glb_symmap.get(symoff),
                     "flag": flag, "type_code": typecode,
                     "type": ARG_TYPES.get(typecode, f"type{typecode}"),
                     "extra": extra})
        p += 8
    dll = None
    if p < len(raw):
        ln = raw[p]
        if 0 < ln <= 40 and p + 1 + ln <= len(raw):
            dll = raw[p + 1:p + 1 + ln].decode("latin1", "replace")
    return {"off": insn["off"], "desc": desc, "flags": flags,
            "is_function": flags == 0x02A1, "nargs": nargs,
            "args": args, "dll": dll, "total": total}


def declare_signature(decl, name):
    kind = "Function" if decl["is_function"] else "Sub"
    arg_str = ", ".join(
        f"{a['name'] or '?'} As {a['type']}" if a["type"] != "ctl"
        else (a["name"] or "ctl") for a in decl["args"])
    return f'Declare {kind} {name} Lib "{decl["dll"]}" ({arg_str})'


# ---------------------------------------------------------------------------
# desc -> 程序名（通用推導，第三輪去 rodent 化）
# 1) a1 描述子記錄直接給名（函式/Declare，證據最強）。
# 2) 非表單模組（GLB/BAS）公開符號池順序：以 a1 錨點投票校準
#    「desc idx = 池內序號 + offset」，offset 由錨點自動發現，
#    不假設模組數、程序數或固定輪轉。desc 網格 idx=(desc-20)/46。
# 3) 通用 VB 慣例校正：表單第一個非 init 程序若池序推導名不是
#    Form_Load、而 Form_Load 在池前段且其推導位置落在該表單程序
#    範圍內，兩者互換（啟動程序 desc 配置順序與池序不同）。
# ---------------------------------------------------------------------------
def _desc_idx(desc):
    if desc is not None and desc >= 20 and (desc - 20) % 46 == 0:
        return (desc - 20) // 46
    return None


def build_proc_names(modules):
    """回傳 {desc: (name, source)}。"""
    names = {}
    # 1) a1 錨點
    for m in modules:
        recs = []
        if m.global_chain:
            recs += m.global_chain["records"]
        recs += m.desc_area_records
        for rec in recs:
            if rec.get("type") == 0xA1 and rec.get("name"):
                desc = rec.get("desc", rec.get("value"))
                if desc is not None:
                    names.setdefault(desc, (rec["name"], "a1 描述子記錄"))
    # 2) 公開池順序 + 錨點投票 offset（每個非表單模組的每個池都試，
    #    取錨點命中最多者；無錨點時不猜）
    best = None  # (votes, pool_names, offset)
    for m in modules:
        if m.is_form:
            continue
        for pool in m.pools:
            pool_names = [r["name"] for r in pool["records"]]
            votes = collections.Counter()
            for desc, (name, _s) in names.items():
                idx = _desc_idx(desc)
                if idx is not None and name in pool_names:
                    votes[idx - pool_names.index(name)] += 1
            votes = {o: v for o, v in votes.items() if 0 <= o <= 8}
            if votes:
                offset, v = max(votes.items(), key=lambda kv: kv[1])
                if v >= 3 and (best is None or v > best[0]):
                    best = (v, pool_names, offset)
    if best is not None:
        _votes, pool_names, offset = best
        for i, name in enumerate(pool_names):
            desc = 20 + 46 * (i + offset)
            names.setdefault(desc, (name, "公開符號池順序（a1 錨點校準）"))
    # 2b) 逐模組程序名池：GLB 內每模組一池、依程序順序排列
    # （jigsaw/rattler 實測）；池大小與程序數接近、名稱多在該模組
    # 符號集內才配對，貪婪取最佳且一池只用一次，a1 錨點衝突則棄用。
    cand_pools = []
    for m in modules:
        if m.is_form:
            continue
        for pool in m.pools:
            cand_names = [r["name"] for r in pool["records"]]
            if cand_names[:2] == ["A", "Z"] or cand_names[:2] == ["A", "z"]:
                continue  # 全域變數池，非程序名池
            cand_pools.append(cand_names)
    pairs = []
    for mi, m in enumerate(modules):
        procs = [p for p in m.procs if p["desc"] is not None]
        if not procs:
            continue
        syms = {r["name"] for p in m.pools for r in p["records"]}
        for pi, cand_names in enumerate(cand_pools):
            if abs(len(cand_names) - len(procs)) > 3:
                continue
            hit = sum(1 for x in cand_names if x in syms)
            if hit < max(2, len(cand_names) * 0.5):
                continue
            pairs.append((hit - abs(len(cand_names) - len(procs)) * 2,
                          mi, pi))
    used_m, used_p = set(), set()
    for _score, mi, pi in sorted(pairs, reverse=True):
        if mi in used_m or pi in used_p:
            continue
        m = modules[mi]
        procs = [p for p in m.procs if p["desc"] is not None]
        cand_names = cand_pools[pi]
        # a1 錨點對齊：池名在錨點中的位置校準 offset（池可能不含
        # 私有/表單事件程序）；無錨點時左對齊。
        proc_index = {p["desc"]: i for i, p in enumerate(procs)}
        offsets = collections.Counter()
        for desc, (nm, source) in names.items():
            if source == "a1 描述子記錄" and desc in proc_index \
                    and nm in cand_names:
                offsets[proc_index[desc] - cand_names.index(nm)] += 1
        align_offset = offsets.most_common(1)[0][0] if offsets else 0
        used_m.add(mi); used_p.add(pi)
        for i, nm in enumerate(cand_names):
            j = i + align_offset
            if 0 <= j < len(procs):
                names.setdefault(procs[j]["desc"],
                                 (nm, "逐模組程序名池順序（錨點對齊）"))
    # 3) Form_Load 通用校正（僅公開池推導時）
    if best is not None:
            if "Form_Load" in pool_names:
                fl_desc = 20 + 46 * (pool_names.index("Form_Load") + offset)
                for m in modules:
                    if not m.is_form:
                        continue
                    procs = [p for p in m.procs if p["desc"] is not None]
                    if not procs:
                        continue
                    first = procs[0]["desc"]
                    if first != fl_desc and names.get(first, (None,))[0] != "Form_Load" \
                            and any(p["desc"] == fl_desc for p in procs):
                        other = names.get(first, (None, None))[0]
                        names[first] = ("Form_Load", "表單首程序慣例校正")
                        if other:
                            names[fl_desc] = (other, "表單首程序慣例校正（互換）")
                    break
    return names


# ---------------------------------------------------------------------------
# 常數表提取（敘述樣式掃描 + slot 命名）
# ---------------------------------------------------------------------------
def _statement_numeric_stack(stmt, scalar_values):
    """敘述內數值堆疊模擬：回傳 stack（int / ("slot",slot) / None）。"""
    stack = []
    for insn in stmt:
        tok = insn["token"]
        small = push_small_value(tok)
        if small is not None:
            stack.append(small)
        elif tok == 0x142B:
            stack.append(1)
        elif tok == 0x2C4A and insn["operands"]:
            v = insn["operands"][0]
            stack.append(v - 0x10000 if v >= 0x8000 else v)
        elif tok == 0x2CED and stack and isinstance(stack[-1], int):
            stack[-1] = -stack[-1]
        elif tok == 0x2C72 and "double" in insn:
            stack.append(insn["double"])
        elif tok in (0x23AB, 0x23FE, 0x2498, 0x24F4) and insn["operands"]:
            slot = insn["operands"][0]
            stack.append(scalar_values.get(slot, ("slot", slot)))
        elif tok in BINOPS and len(stack) >= 2:
            b, a = stack.pop(), stack.pop()
            if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                op = BINOPS[tok]
                try:
                    stack.append({"+": a + b, "-": a - b, "*": a * b,
                                  "/": a / b if b else None,
                                  "\\": int(a / b) if b else None}.get(op))
                except Exception:
                    stack.append(None)
            else:
                stack.append(None)
        elif tok == 0x015F:
            pass  # store 在敘述層處理
        elif tok in STORE_TOKENS:
            pass
    return stack


def _split_statements(all_insns):
    stmts, cur = [], []
    for insn in all_insns:
        if insn["token"] in BOS_TOKENS or insn["token"] == 0x365E:
            if cur:
                stmts.append(cur)
            cur = []
            continue
        cur.append(insn)
    if cur:
        stmts.append(cur)
    return stmts


def extract_array_assignments(mod, all_insns, scalar_values=None):
    """敘述級提取：STORE_ARRAY_ELEM 敘述堆疊 [值, 索引]。"""
    scalar_values = scalar_values or {}
    out = collections.defaultdict(dict)
    details = []
    for stmt in _split_statements(all_insns):
        for insn in stmt:
            if insn["token"] != 0x015F or len(insn["operands"]) < 2:
                continue
            stack = _statement_numeric_stack(stmt, scalar_values)
            if len(stack) < 2:
                continue
            value, index_val = stack[-2], stack[-1]
            if not isinstance(index_val, int):
                continue
            desc = insn["operands"][1]
            # 常數表取首次賦值（初始化）：後續執行期賦值不可覆寫，
            # 否則 Rattler mpmodetimer(PLAY) 被 uSkill 的 20、(PLAYWITHEXIT)
            # 被 SetMode 的索引值污染，與 InitWorm 賦值不一致（稽核修正）。
            if index_val in out[desc]:
                continue
            out[desc][index_val] = value
            details.append({"off": insn["off"], "descriptor": desc,
                            "index": index_val, "value": value})
    tables = {}
    for desc, m in out.items():
        if len(m) >= 1:
            tables[desc] = [m[k] for k in sorted(m)]
    return tables, details


def extract_scalar_assignments(mod, all_insns, scalar_values):
    """Const/初始化純量賦值（敘述級）：push 值; STORE_GLOBAL_*; slot。
    只取模組 init/AppInit 等前段連續常數與字串賦值，避免一般賦值污染。"""
    out = []
    for stmt in _split_statements(all_insns):
        toks = [i["token"] for i in stmt]
        is_const = toks and toks[0] in (0x3747, 0x374A)
        for insn in stmt:
            if insn["token"] not in (0x25E9, 0x25DE, 0x262D, 0x25C3) \
                    or not insn["operands"]:
                continue
            slot = insn["operands"][0]
            # 字串賦值
            str_insn = next((i for i in stmt if i["token"] == 0x2C92
                             and "string" in i), None)
            if str_insn is not None:
                value, kind = str_insn["string"], "string"
            else:
                stack = _statement_numeric_stack(stmt, scalar_values)
                if stack and isinstance(stack[-1], (int, float)):
                    value = stack[-1]
                    kind = "double" if isinstance(value, float) else "int"
                else:
                    continue
            if is_const or kind == "string":
                out.append({"off": insn["off"], "slot": slot,
                            "name": mod.slot_name(slot),
                            "value": value, "kind": kind})
            if is_const or kind == "string":
                scalar_values[slot] = value
    return out


# ---------------------------------------------------------------------------
# 偽 Basic 還原（BOS 切敘述 + 堆疊模擬；還原不了逐行標 token）
# ---------------------------------------------------------------------------
BINOPS = {0x2CB5: "+", 0x2CC3: "-", 0x2CD1: "*", 0x2CE1: "\\",
           0x2DBC: "Or", 0x2DB1: "And",
           # Integer 比較運算子依 vbrun100 handler 定案（見 TOKEN_SEMANTICS
           # 2d37..2d96 註解）；舊表方向全錯，稽核修正。
           0x2D37: "=", 0x2D34: "=", 0x2D4A: "<>", 0x2D5D: "<=",
           0x2D70: ">=", 0x2D83: ">", 0x2D96: "<",
           0x2F28: "+", 0x2F31: "-", 0x2F3A: "*", 0x2F43: "/"}
LOAD_TOKENS = {0x23AB, 0x234B, 0x232F, 0x23FE, 0x2498, 0x24E3, 0x24F4,
               0x240D, 0x24B7, 0x2824,
               # 第四輪 A/B 線補齊（分母擴大，5 樣本全命名驗證）
               0x23C7, 0x23D8, 0x24CA, 0x237A, 0x2345, 0x23C4, 0x2495,
               0x24AB, 0x2464, 0x23B6, 0x24B4, 0x27AD}
STORE_TOKENS = {0x25DE, 0x25E9, 0x262D, 0x25C3, 0x264D, 0x2689, 0x269C,
                0x25F7, 0x2608, 0x265D, 0x2505, 0x255C, 0x2591, 0x2594,
                0x264A, 0x265A, 0x26AF, 0x26D7, 0x26AC, 0x25C6, 0x2502}
DECL_TOKENS = {0x373F, 0x373C, 0x3730, 0x3733, 0x3739, 0x372D, 0x3736,
               0x3742}


def pseudo_basic_proc(mod, proc, insns, proc_names, scalar_values):
    """回傳 (lines, stats)；lines 為偽 Basic 行（附 offset 註解）。"""
    name, _src = proc_names.get(proc["desc"], (None, None)) \
        if proc["desc"] is not None else (None, None)
    entry = proc.get("entry", {})
    if proc["is_init"]:
        header = f"' === 模組初始化（{mod.name or 'GLB'}） ==="
    else:
        kind = "Function" if entry.get("is_function") else "Sub"
        params = []
        for prm in entry.get("params", []):
            pname = mod.slot_name(prm["slot"]) or f"slot_{prm['slot']:04x}"
            params.append(pname)
        header = (f"{kind} {name or 'proc_' + str(proc['desc'])}"
                  f"({', '.join(params)})  ' desc={proc['desc']}")
    lines = [header]
    stats = {"statements": 0, "restored": 0, "partial": 0,
             "unknown_tokens": 0, "structured": 0}
    stack = []
    stmt = []
    stmt_off = None
    colon = False

    def slot_expr(slot):
        return mod.slot_name(slot) or f"slot_{slot:04x}"

    indent_stack = []  # [(target_off, kind)] 第四輪控制結構縮排
    def flush(end_tok=None):
        nonlocal stmt, stack, colon
        if not stmt and end_tok is None:
            return
        stats["statements"] += 1
        text, restored = render_statement(
            mod, stmt, stack, proc_names, scalar_values, slot_expr, proc)
        # 到達區塊目標 offset 先退縮排（Next/Else 由文字判讀）
        while indent_stack and stmt_off is not None \
                and indent_stack[-1][0] is not None \
                and stmt_off >= indent_stack[-1][0] \
                and not text.startswith("Next"):
            indent_stack.pop()
        is_next = text.startswith("Next")
        level = max(0, len(indent_stack) - (1 if is_next else 0))
        if level > 0 or text.startswith(("If ", "For ", "Select")):
            stats["structured"] = stats.get("structured", 0) + 1
        prefix = "    " * (1 + level) + (": " if colon else "")
        # 開區塊：If 假跳目標 / For 本體尾（Next 標籤未知，以 None 佔位
        # 由 Next 退）/ Select
        for _insn in stmt:
            _tok = _insn["token"]
            if _tok in (0x298D, 0x298A, 0x296C, 0x2949, 0x297E, 0x2987,
                        0x294C, 0x296F) and _insn["operands"]:
                indent_stack.append(
                    (proc["code_start"] + _insn["operands"][0] - 4, "If"))
            elif _tok in (0x16C9, 0x16DD, 0x171C):
                indent_stack.append((None, "For"))
            elif _tok == 0x0B33:
                indent_stack.append((None, "Select"))
        if is_next and indent_stack and indent_stack[-1][1] == "For":
            indent_stack.pop()
        lines.append(f"{prefix}{text}  ' @{stmt_off:04x}" if stmt_off is not None
                     else prefix + text)
        if restored:
            stats["restored"] += 1
        else:
            stats["partial"] += 1
        stmt = []
        stack = []
        colon = False

    for insn in insns:
        tok = insn["token"]
        if tok in BOS_TOKENS:
            flush()
            stmt_off = insn["off"]
            colon = False
            continue
        if tok == 0x365E:
            flush()
            stmt_off = insn["off"]
            colon = True
            continue
        if stmt_off is None:
            stmt_off = insn["off"]
        stmt.append(insn)
        # 堆疊模擬（運算式）
        small = push_small_value(tok)
        if small is not None:
            stack.append(str(small))
        elif tok == 0x142B:
            stack.append("1")
        elif tok == 0x2C4A and insn["operands"]:
            v = insn["operands"][0]
            stack.append(str(v - 0x10000 if v >= 0x8000 else v))
        elif tok == 0x2C72 and "double" in insn:
            stack.append(repr(insn["double"]))
        elif tok == 0x2C92 and "string" in insn:
            stack.append('"' + insn["string"].replace('"', '""') + '"')
        elif tok in LOAD_TOKENS and insn["operands"]:
            stack.append(slot_expr(insn["operands"][0]))
        elif tok == 0x0118 and len(insn["operands"]) >= 2:
            arr = slot_expr(insn["operands"][1])
            idx = stack.pop() if stack else "?"
            stack.append(f"{arr}({idx})")
        elif tok == 0x077A and len(insn["operands"]) >= 2:
            arr = slot_expr(insn["operands"][1])
            idx = stack.pop() if stack else "?"
            stack.append(f"{arr}({idx})")
        elif tok == 0x432E and insn["operands"]:
            base = stack.pop() if stack else "?"
            stack.append(f"{base}.field_{insn['operands'][0]:x}")
        elif tok in (0x38DE, 0x385F) and insn["operands"]:
            stack.append(f"prop_{insn['operands'][0]:04x}")
        elif tok == 0x37DD and insn["operands"]:
            stack.append(f"desc_{insn['operands'][0]:04x}")
        elif tok in BINOPS:
            b = stack.pop() if stack else "?"
            a = stack.pop() if stack else "?"
            stack.append(f"({a} {BINOPS[tok]} {b})")
        elif tok == 0x2CED:
            a = stack.pop() if stack else "?"
            stack.append(f"(-{a})")
        elif tok in (0x13FE, 0x140E):
            pass  # 型別轉換，運算式不變
        elif tok == 0x2BAA:
            stack.append("1#")
        elif token_semantics(tok)[0] is None:
            stats["unknown_tokens"] += 1
    flush()
    if not proc["is_init"]:
        kind = "Function" if entry.get("is_function") else "Sub"
        lines.append(f"End {kind}")
    return lines, stats


def render_statement(mod, stmt, stack, proc_names, scalar_values, slot_expr, proc=None):
    """單一敘述渲染；回傳 (text, restored_bool)。"""
    if not stmt:
        return "", True
    toks = [i["token"] for i in stmt]
    # Const 賦值
    if toks[0] in (0x3747, 0x374A):
        for insn in stmt:
            if insn["token"] in STORE_TOKENS and insn["operands"]:
                slot = insn["operands"][0]
                val = scalar_values.get(slot, stack[-1] if stack else "?")
                if isinstance(val, str) and val and \
                        not val.startswith('"') and not re.fullmatch(
                            r'-?\d+(\.\d+)?#?|&H[0-9a-fA-F]+', val):
                    val = '"' + val.replace('"', '""') + '"'
                return f"Const {slot_expr(slot)} = {val}", True
    # 宣告
    if toks[0] in DECL_TOKENS and stmt[0]["operands"]:
        slot = stmt[0]["operands"][0]
        typ = DECL_TYPES.get(toks[0], "Static/Currency")
        return f"Dim {slot_expr(slot)} As {typ}", True
    if toks[0] in (0x3728, 0x372B):
        return f"Dim (型別碼={stmt[0]['operands']})", False
    # GLB Dim: ARRAY_DESC_REF desc; DIM_TYPED [型別碼, 上界]
    for insn in stmt:
        if insn["token"] == 0x372B and len(insn["operands"]) >= 2:
            ref = next((i for i in stmt if i["token"] in (0x4327, 0x4325)
                        and i["operands"]), None)
            if ref is not None:
                arr = slot_expr(ref["operands"][0])
                return f"Dim {arr}({insn['operands'][1]})", True
    # 屬性賦值 / 方法呼叫
    for insn in stmt:
        if insn["token"] == 0x388A and insn["operands"]:
            rhs = stack[-2] if len(stack) >= 2 else (stack[-1] if stack else "?")
            return f"prop_{insn['operands'][0]:04x} = {rhs}", bool(stack)
        if insn["token"] == 0x379E:
            target = stack[-1] if stack else "?"
            return f"{target}.Method()", bool(stack)
    # Declare 呼叫序列
    if any(t in (0x41D6, 0x15D4) for t in toks):
        args = ", ".join(stack) if stack else ""
        return f"' Declare 呼叫({args})", bool(stack)
    if toks[0] == 0x3721:
        return "' Declare 記錄（見 Declare 清單）", True
    if toks[0] in (0x3F82, 0x3F7F):
        return "' PROCENTRY 參數描述子", True
    if toks[0] == 0x3705:
        return "' PROCINIT 模組初始化標記", True
    # 陣列元素賦值
    for insn in stmt:
        if insn["token"] == 0x015F and len(insn["operands"]) >= 2:
            arr = slot_expr(insn["operands"][1])
            # stack 此時應為 [值, 索引]（store 未彈出，模擬未處理 store 彈出）
            if len(stack) >= 2:
                return f"{arr}({stack[-1]}) = {stack[-2]}", True
            return f"{arr}(?) = ?", False
    # 一般賦值
    for insn in stmt:
        if insn["token"] in STORE_TOKENS and insn["operands"]:
            slot = insn["operands"][0]
            rhs = stack[-1] if stack else "?"
            return f"{slot_expr(slot)} = {rhs}", bool(stack)
        if insn["token"] == 0x43F1 and insn["operands"]:
            rhs = stack[-1] if stack else "?"
            return f"?.field_{insn['operands'][0]:x} = {rhs}", False
    # 呼叫
    for insn in stmt:
        if insn["token"] == 0x3D76 and len(insn["operands"]) >= 2:
            nargs, desc = insn["operands"][0], insn["operands"][1]
            cname, _ = proc_names.get(desc, (f"proc_desc{desc}", None))
            args = stack[-nargs:] if nargs and len(stack) >= nargs else []
            return f"{cname}({', '.join(args)})", True
    # If / Branch / Loop / For / Return（標籤目標 = code_start+operand-4，
    # handler 研究全量驗證 463/463 落 token 邊界）
    def target(label):
        if proc is not None and isinstance(label, int):
            return f"@{proc['code_start'] + label - 4:04x}"
        return f"標籤 {label}"
    for insn in stmt:
        tok = insn["token"]
        if tok in (0x298D, 0x298A, 0x296C, 0x2949, 0x297E, 0x2987,
                   0x294C, 0x296F):
            cond = stack[-1] if stack else "?"
            label = insn["operands"][0] if insn["operands"] else "?"
            return f"If {cond} Then ... ' 假跳至 {target(label)}", bool(stack)
        if tok in (0x18ED, 0x18F0, 0x2A71, 0x18EA, 0x18E7, 0x2A68, 0x18E4, 0x0AFD, 0x187D):
            label = insn["operands"][0] if insn["operands"] else "?"
            return f"GoTo {target(label)}", True
        if tok == 0x0B33 and len(insn["operands"]) >= 2:
            return (f"Select Case 分支 ' 真 {target(insn['operands'][0])} "
                    f"假 {target(insn['operands'][1])}"), True
        if tok in (0x16C9, 0x16DD, 0x171C):
            _v = insn["operands"][0] if insn["operands"] else None
            var = slot_expr(_v) if _v is not None and mod.slot_name(_v) \
                else (f"var@-{0x10000 - _v}" if _v is not None
                      and _v >= 0x8000 else "?")
            return f"For {var} = ... ' 迴圈初始化", True
        if tok in (0x179D, 0x17CF, 0x1831, 0x1834, 0x179A, 0x17CC):
            label = insn["operands"][1] if len(insn["operands"]) >= 2 else "?"
            return f"Next ' 本體跳回 {target(label)}", True
        if tok == 0x3FD6:
            return "Return/Exit", True
        if tok in (0x135E, 0x135B):
            return "' ENDPROC", True
    # 標記/簡單敘述（第四輪：語意已分類，標記類明示不冒充結構）
    if toks == [0x2A5F]:
        return "' MARK_35 描述字標記（no-op）", True
    if toks == [0x366B]:
        return "' MARK_SKIP4 Else/EndIf 類標記（推測）", True
    if toks == [0x35C7]:
        return "' BOS_SKIP6 迴圈/標籤結束標記（推測）", True
    for insn in stmt:
        if insn["token"] == 0x18F9 and insn["operands"]:
            return f"Exit Do/Loop ' 跳至 {target(insn['operands'][0])}", True
        if insn["token"] == 0x4AE8:
            return "On Error ... ' 設定錯誤處理（推測）", True
        if insn["token"] == 0x2AA4:
            return "DoEvents", True
    # 純運算式敘述（堆疊有值且無未知 token）
    if stack and all(token_semantics(t)[0] for t in toks):
        return stack[-1], True
    # 未還原：逐 token 列出
    parts = []
    for insn in stmt:
        mn = insn["mnemonic"] or f"tok_{insn['token']:04x}"
        ops = ",".join(str(o) for o in insn["operands"])
        parts.append(f"{mn}({ops})" if ops else mn)
    return "' 未還原: " + " ".join(parts), False


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------
def calibrate_slot_names(mod, all_insns):
    """slot 命名校準（通用）：候選名來自描述子鏈/區與描述子記錄掃描，
    以平移 delta 最大化 slot operand 命中；平手偏好 delta=0，
    無改善不動（避免 rodent 回歸）。"""
    operands = [i["operands"][0] for i in all_insns
                if i["token"] in LOAD_TOKENS | STORE_TOKENS | DECL_TOKENS
                and i["operands"]]
    if not operands:
        return
    scan = {}
    limit = mod.code_start or len(mod.blob)
    for off in range(0, max(0, limit - 6), 2):
        symoff = struct.unpack_from("<H", mod.blob, off)[0]
        if mod.blob[off + 5] in DESCRIPTOR_TYPES \
                and mod.blob[off + 4] <= 16 and symoff in mod.symmap:
            scan.setdefault(off, mod.symmap[symoff])
    best = None  # (hits, -abs(delta), names)
    for cand in (dict(mod.slot_names), scan):
        if not cand:
            continue
        for delta in range(-2048, 2049, 2):
            hits = sum(1 for op in operands if op - delta in cand)
            key = (hits, -abs(delta))
            if best is None or key > best[0]:
                best = (key, {k + delta: v for k, v in cand.items()})
    cur_hits = sum(1 for op in operands if op in mod.slot_names)
    if best is not None and best[0][0] > cur_hits:
        # 只補未命名 slot，既有命名（常數表等）不被校準覆寫
        for slot, name in best[1].items():
            mod.slot_names.setdefault(slot, name)



# ---------------------------------------------------------------------------
# 第四輪 A 線：命名層通式（證據 work_v4/naming/report.md）
# 1) 程序名：全域模組 46B 程序描述子表 record=glob[desc+15:+46]，
#    +40=程序名 symoff（相對全域 symbase）、+12=desc 自我參照；
#    全域模組/k/symbase 以自我參照篩選 + field40 解析投票自動發現。
# 2) slot 名：slot = 描述子記錄 offset - area_start；表單
#    area=u16@blob+5+9、BAS area=0、全域投票；symbase 候選聯合評分。
# ---------------------------------------------------------------------------
_IDENT_RE = re.compile(rb"[A-Za-z_][A-Za-z0-9_]*\Z")
_SYMBOL_FLAG_SET = {0, 4, 64, 128}
_EXP_DESC_TYPES = None  # 延遲初始化（DESCRIPTOR_TYPES 定義在前）


def symbol_records(mod):
    """off -> name：符號池 + 被路徑記錄隔斷的單例記錄掃描
    （flag 集合為 5 樣本實測分布，啟發式信心中）。"""
    recs = {}
    for p in mod.pools:
        for r in p["records"]:
            recs[r["off"]] = r["name"]
    if not mod.pools:
        return recs
    lo = max(0, min(p["start"] for p in mod.pools) - 512)
    hi = mod.code_start or len(mod.blob)
    blob = mod.blob
    for off in range(lo, hi - 5):
        if off in recs:
            continue
        ln = blob[off]
        if ln == 0 or ln > 40 or off + 1 + ln + 3 > len(blob):
            continue
        name = blob[off + 1:off + 1 + ln]
        if not _IDENT_RE.match(name):
            continue
        if blob[off + 1 + ln + 2] not in _SYMBOL_FLAG_SET:
            continue
        nxt = off + 1 + ln + 3
        ok = False
        if nxt < len(blob):
            ln2 = blob[nxt]
            if 0 < ln2 <= 64 and nxt + 1 + ln2 <= len(blob):
                s2 = blob[nxt + 1:nxt + 1 + ln2]
                if _IDENT_RE.match(s2) or b"\\" in s2 or \
                        s2.endswith((b".FRM", b".BAS", b".GLB")):
                    ok = True
        if ok:
            recs[off] = name.decode()
    return recs


def discover_global_proc_table(modules, all_descs):
    """回傳 (glob_mod, k, symbase, {desc: name}, self_ref, second_score)
    或 None。k 以 +12 自我參照篩選（k±46 別名靠此區分）。"""
    best = None
    scores = []
    for m in modules:
        sym_recs = symbol_records(m)
        sym_offs = sorted(sym_recs)
        if not sym_offs:
            continue
        k_self = []
        for k in range(-16, 65):
            self_ref = sum(
                1 for d in all_descs
                if 0 <= d + k and d + k + 46 <= len(m.blob)
                and struct.unpack_from("<H", m.blob, d + k + 12)[0] == d)
            k_self.append((self_ref, k))
        k_self.sort(reverse=True)
        # k=15 為 11 樣本實測通式（record=desc+15），必列候選：
        # VBDIAL 該 k 的 self_ref 僅 1、未進前三名而誤選 k=64
        # （216 解析但 177 個同名 HCTRL）；k=15 解析 234/234。
        _cand = k_self[:3]
        if all(k != 15 for _s, k in _cand):
            _cand.append((dict((k, s) for s, k in k_self)[15], 15))
        for self_ref, k in _cand:
            f40 = {}
            for d in all_descs:
                off = d + k
                if 0 <= off and off + 46 <= len(m.blob):
                    f40[d] = struct.unpack_from("<H", m.blob, off + 40)[0]
            if not f40:
                continue
            votes = collections.Counter()
            for f in f40.values():
                for o in sym_offs:
                    votes[o - f] += 1
            if not votes:
                continue
            base, resolved_n = votes.most_common(1)[0]
            score = (resolved_n, self_ref)
            scores.append(score)
            if best is None or score > best[0]:
                resolved = {d: sym_recs[f + base] for d, f in f40.items()
                            if f + base in sym_recs}
                best = (score, m, k, base, resolved, self_ref)
    if best is None:
        return None
    scores.sort(reverse=True)
    second = scores[1] if len(scores) > 1 else (0, 0)
    _score, m, k, base, resolved, self_ref = best
    return m, k, base, resolved, self_ref, second


def slot_names_v2(mod, op_cnt, glob_base=None):
    """聯合搜尋 (symbase, area_start)；回傳 names 與信心資訊。
    取代 calibrate_slot_names（偶數 offset/±2048 delta 的失效根因）。"""
    global _EXP_DESC_TYPES
    if _EXP_DESC_TYPES is None:
        _EXP_DESC_TYPES = set(DESCRIPTOR_TYPES)
    sym_recs = symbol_records(mod)
    bases = []
    if mod.pools:
        bases.append(mod.pools[0]["start"] - 90)
    if mod.symbase is not None:
        bases.append(mod.symbase)
    if glob_base is not None:
        bases.append(glob_base)
    limit = mod.code_start or len(mod.blob)
    pat = []
    for off in range(0, max(0, limit - 6)):
        if mod.blob[off + 4] <= 16 and mod.blob[off + 5] in _EXP_DESC_TYPES:
            pat.append(struct.unpack_from("<H", mod.blob, off)[0])
    votes = collections.Counter()
    sym_offs = sorted(sym_recs)
    for symoff in pat:
        for o in sym_offs:
            votes[o - symoff] += 1
    bases += [b for b, _ in votes.most_common(5)]
    bases = list(dict.fromkeys(bases))
    prior_area = None
    if mod.is_form and len(mod.blob) > 7:
        prior_area = struct.unpack_from("<H", mod.blob, 5)[0] + 9
    elif not mod.is_form and mod.blob[:2] == b"\xfc\x01" \
            and len(mod.procs) > 1:
        prior_area = 0
    best = None
    for base in bases:
        symmap = {o - base: n for o, n in sym_recs.items()}
        cand = {}
        for off in range(0, max(0, limit - 6)):
            symoff = struct.unpack_from("<H", mod.blob, off)[0]
            if mod.blob[off + 4] <= 16 \
                    and mod.blob[off + 5] in _EXP_DESC_TYPES \
                    and symoff in symmap:
                cand.setdefault(off, symmap[symoff])
        area_votes = collections.Counter()
        for op, c in op_cnt.items():
            for off in cand:
                area_votes[off - op] += c
        areas = [a for a, _ in area_votes.most_common(3)]
        if prior_area is not None and prior_area not in areas:
            areas.append(prior_area)
        for area in areas:
            hits = sum(c for op, c in op_cnt.items() if op + area in cand)
            distinct = sum(1 for op in op_cnt if op + area in cand)
            score = (hits, distinct, area == prior_area, len(cand))
            if best is None or score > best[0]:
                second_hits = max(
                    (v for a, v in area_votes.items()
                     if abs(a - area) > 8), default=0)
                best = (score, base, area, cand, second_hits)
    if best is None:
        return {"names": {}, "symbase": None, "area_start": None,
                "prior_area": prior_area, "hits": 0,
                "total": sum(op_cnt.values()), "second_area_hits": 0}
    _score, base, area, cand, second_hits = best
    names = {op: cand[op + area] for op in op_cnt if op + area in cand}
    return {"names": names, "symbase": base, "area_start": area,
            "prior_area": prior_area,
            "hits": sum(c for op, c in op_cnt.items() if op in names),
            "total": sum(op_cnt.values()),
            "second_area_hits": second_hits,
            "cand_records": len(cand)}



def analyze(exe_path, runtime_path=None, module_filter=None, proc_filter=None,
            vb_version=None):
    with open(exe_path, "rb") as f:
        data = f.read()
    ne = NEFile(data, os.path.basename(exe_path))
    # 版本偵測前移（第六輪）：先判版本，再找/驗對應 runtime、選管線。
    detected_version, vb_runtime = detect_vb_version(ne.imported_modules)
    if vb_version is None:
        vb_version = detected_version
    if runtime_path is None and vb_version is not None:
        runtime_path = find_runtime_for(exe_path, vb_version)
    handlers, runtime_info, runtime_warning = _load_runtime(
        runtime_path, vb_version)
    if vb_version in (2, 3):
        return analyze_vb23(exe_path, data, ne, vb_version, vb_runtime,
                            handlers, runtime_info, runtime_warning,
                            module_filter, proc_filter)
    if vb_version != 1:
        return _unsupported_report(ne, vb_runtime, runtime_info,
                                   runtime_warning)
    project = None
    modules = []
    skipped_resources = []
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        # 通用判定（不假設 RCDATA id 配置）：專案資訊 = 含 .FRM/.GLB/.BAS
        # 檔案清單且無程序表頭鏈；VB 模組 = 表單魔數或程序鏈可走訪。
        info = parse_project_info(blob)
        mod = Module(res["id"], blob, res["file_off"])
        is_module = mod.is_form or bool(mod.procs)
        if info["files"] and not is_module:
            if project is None:
                project = info
            continue
        if not is_module:
            skipped_resources.append({"rcdata_id": res["id"],
                                      "size": len(blob),
                                      "reason": "非 VB 模組（無表單魔數/程序鏈）"})
            continue
        if module_filter is not None and res["id"] != module_filter:
            continue
        modules.append(mod)
    # 第四輪：預解碼收集 desc，field40 程序描述子表為命名主來源，
    # 池順序推導僅 fallback（field40 覆寫其系統性錯位）
    _pre_insns = {}
    _all_descs = set()
    for _m in modules:
        for _p in _m.procs:
            _ins, _ = decode_proc(_m.blob, _p, handlers)
            _pre_insns[id(_p)] = (_ins, _)
            if _p["desc"] is not None:
                _all_descs.add(_p["desc"])
            for _i in _ins:
                if _i["token"] == 0x3D76 and len(_i["operands"]) >= 2:
                    _all_descs.add(_i["operands"][1])
                if _i["token"] == 0x3721 and "declare_raw" in _i:
                    _d = parse_declare(_i, {})
                    if _d:
                        _all_descs.add(_d["desc"])
    _glob = discover_global_proc_table(modules, _all_descs) \
        if _all_descs else None
    proc_names = build_proc_names(modules)
    naming_info = None
    if _glob is not None:
        _gm, _k, _gbase, _resolved, _self_ref, _second = _glob
        for _desc, _nm in _resolved.items():
            proc_names[_desc] = (_nm, "程序描述子表 field40")
        naming_info = {"global_module_id": _gm.id, "k": _k,
                       "global_symbase": _gbase,
                       "resolved_descs": len(_resolved),
                       "all_descs": len(_all_descs),
                       "self_ref": _self_ref, "second_score": list(_second)}
    # Declare 參數名：合併全部非表單模組符號表（不假設只有一個 GLB）
    glb_symmap = {}
    for m in modules:
        if not m.is_form:
            for k, v in m.symmap.items():
                glb_symmap.setdefault(k, v)

    module_reports = []
    total_stats = collections.Counter()
    for mod in modules:
        scalar_values = {}
        proc_reports = []
        all_insns = []
        for proc in mod.procs:
            insns, desync = _pre_insns[id(proc)]
            all_insns.extend(insns)
            pname, psrc = proc_names.get(proc["desc"], (None, None)) \
                if proc["desc"] is not None else (None, None)
            proc_reports.append({
                "desc": proc["desc"], "name": pname, "name_source": psrc,
                "is_init": proc["is_init"], "f3": proc["f3"], "ff": proc["ff"],
                "code_start": proc["code_start"], "code_end": proc["code_end"],
                "code_len": proc["code_len"], "endproc_ok": proc["endproc_ok"],
                "entry": proc["entry"], "token_count": len(insns),
                "desync_off": desync, "instructions": insns,
            })
        _op_cnt = collections.Counter(
            i["operands"][0] for i in all_insns
            if i["token"] in LOAD_TOKENS | STORE_TOKENS | DECL_TOKENS
            and i["operands"])
        _slot_v2 = slot_names_v2(
            mod, _op_cnt,
            glob_base=naming_info["global_symbase"]
            if naming_info and mod.id == naming_info["global_module_id"]
            else None)
        for _slot, _nm in _slot_v2["names"].items():
            mod.slot_names[_slot] = _nm
        mod.naming_v2 = {kk: _slot_v2[kk] for kk in
                         ("symbase", "area_start", "prior_area", "hits",
                          "total", "second_area_hits")}
        scalars = extract_scalar_assignments(mod, all_insns, scalar_values)
        # GLB 字串常數 slot 命名：type 0x98 描述子順序對應字串賦值順序
        if not mod.is_form:
            str_descs = []
            for off in range(0, mod.symbase or 0):
                symoff = struct.unpack_from("<H", mod.blob, off)[0]
                if mod.blob[off + 5] == 0x98 and symoff in mod.symmap:
                    str_descs.append(mod.symmap[symoff])
            str_assigns = [sc for sc in scalars if sc["kind"] == "string"]
            for sc, nm in zip(str_assigns, str_descs):
                mod.slot_names.setdefault(sc["slot"], nm)
                sc["name"] = nm
        tables_raw, table_details = extract_array_assignments(
            mod, all_insns, scalar_values)
        # 陣列宣告上界：DECL_ARRAY 前一 push；GLB DIM_TYPED operand
        array_upper = {}
        for idx2, insn in enumerate(all_insns):
            if insn["token"] == 0x0805 and len(insn["operands"]) >= 2 \
                    and idx2 > 0:
                prev = all_insns[idx2 - 1]
                v = push_small_value(prev["token"])
                if v is None and prev["token"] == 0x2C4A and prev["operands"]:
                    v = prev["operands"][0]
                if v is None and prev["token"] in (0x23AB, 0x2498) \
                        and prev["operands"]:
                    v = scalar_values.get(prev["operands"][0])
                if isinstance(v, int):
                    array_upper[insn["operands"][1]] = v
            if insn["token"] == 0x372B and len(insn["operands"]) >= 2:
                ref = next((i for i in all_insns[max(0, idx2 - 3):idx2]
                            if i["token"] in (0x4327, 0x4325)
                            and i["operands"]), None)
                if ref is not None:
                    array_upper[ref["operands"][0]] = insn["operands"][1]
        named_tables = {}
        for desc, vals in tables_raw.items():
            resolved = []
            for v in vals:
                if isinstance(v, tuple) and v[0] == "slot":
                    resolved.append(scalar_values.get(
                        v[1], mod.slot_name(v[1]) or f"slot_{v[1]:04x}"))
                else:
                    resolved.append(v)
            name = mod.slot_name(desc) or f"desc_{desc:#06x}"
            # 以宣告上界補齊完整索引（未賦值為 VB 預設 0）
            assigned = sorted(tables_raw[desc].keys()) \
                if isinstance(tables_raw[desc], dict) else []
            upper = array_upper.get(desc)
            by_index = {}
            raw_map = {}
            for d in table_details:
                if d["descriptor"] == desc:
                    v = d["value"]
                    if isinstance(v, tuple):
                        v = scalar_values.get(v[1], mod.slot_name(v[1]))
                    raw_map[d["index"]] = v
            top = upper if upper is not None else (
                max(raw_map) if raw_map else -1)
            full = [raw_map.get(i, 0) for i in range(top + 1)]
            named_tables[name] = {
                "descriptor": desc, "values": full,
                "upper_bound": upper,
                "assigned_indices": sorted(raw_map),
                "name_source": "描述子對應" if mod.slot_name(desc) else "未命名"}
        # Declare
        declares = []
        for insn in all_insns:
            if insn["token"] == 0x3721 and "declare_raw" in insn:
                decl = parse_declare(insn, glb_symmap)
                if decl:
                    idx = _desc_idx(decl["desc"])
                    dname, conf = proc_names.get(
                        decl["desc"],
                        (f"Declare_desc{decl['desc']}", "未辨認（無 a1/公開池證據）"))
                    decl["idx"] = idx
                    decl["name"] = dname
                    decl["name_confidence"] = conf
                    decl["signature"] = declare_signature(decl, dname)
                    declares.append(decl)
        # 偽 Basic（全部程序；核心程序另標）
        pseudo = {}
        pseudo_stats = collections.Counter()
        for proc, prep in zip(mod.procs, proc_reports):
            lines, stats = pseudo_basic_proc(
                mod, proc, prep["instructions"], proc_names, scalar_values)
            key = prep["name"] or ("(init)" if proc["is_init"]
                                   else f"desc{proc['desc']}")
            pseudo[key] = lines
            pseudo_stats.update(stats)
        # 覆蓋率統計
        known = sum(1 for i in all_insns if i["mnemonic"])
        family = sum(1 for i in all_insns
                     if i["mnemonic"] and i["mnemonic"].endswith("_FAMILY"))
        generic = sum(1 for i in all_insns if i["mnemonic"] in
                      ("DESC_ACCESS", "DESC_ACCESS2", "TYPE_MARKER",
                       "DESC_ENTRY", "DESC_ENTRY2", "DESC_WORD0"))
        type_toks = [i for i in all_insns if 0x3500 <= i["token"] <= 0x37FF]
        type_classified = sum(1 for i in type_toks if i["mnemonic"]
                              and i["mnemonic"] != "TYPE_MARKER")
        calls = [i for i in all_insns if i["token"] == 0x3D76
                 and len(i["operands"]) >= 2]
        calls_named = sum(1 for i in calls
                          if i["operands"][1] in proc_names)
        slot_operands = []
        for i in all_insns:
            if i["token"] in LOAD_TOKENS | STORE_TOKENS | DECL_TOKENS \
                    and i["operands"]:
                slot_operands.append(i["operands"][0])
        slot_named = sum(1 for s in slot_operands if mod.slot_name(s))
        desyncs = [p["desync_off"] for p in proc_reports
                   if p["desync_off"] is not None]
        symbols = mod.symbols
        if proc_filter:
            symbols = [s for s in symbols
                       if proc_filter.lower() in s["name"].lower()]
        stats = {
            "proc_count": len(mod.procs),
            "proc_endproc_ok": sum(1 for p in mod.procs if p["endproc_ok"]),
            "token_count": len(all_insns),
            "distinct_tokens": len({i["token"] for i in all_insns}),
            "semantic_known": known,
            "semantic_family": family,
            "semantic_precise": known - family - generic,
            "semantic_generic": generic,
            "semantic_coverage": round(known / len(all_insns), 4)
            if all_insns else 0,
            "type_token_count": len(type_toks),
            "type_classified": type_classified,
            "type_coverage": round(type_classified / len(type_toks), 4)
            if type_toks else 1.0,
            "call_count": len(calls),
            "call_named": calls_named,
            "slot_operand_count": len(slot_operands),
            "slot_named": slot_named,
            "slot_coverage": round(slot_named / len(slot_operands), 4)
            if slot_operands else 1.0,
            "desync_count": len(desyncs),
            "pseudo": dict(pseudo_stats),
        }
        total_stats.update({
            "procs": stats["proc_count"],
            "procs_ok": stats["proc_endproc_ok"],
            "tokens": stats["token_count"],
            "known": known, "family": family, "generic": generic,
            "precise": known - family - generic,
            "type_toks": len(type_toks),
            "type_classified": type_classified,
            "calls": len(calls), "calls_named": calls_named,
            "slot_ops": len(slot_operands), "slot_named": slot_named,
            "desyncs": len(desyncs),
            "pseudo_statements": pseudo_stats["statements"],
            "pseudo_restored": pseudo_stats["restored"],
            "pseudo_restored_strict": pseudo_stats["restored_strict"],
            "pseudo_statements_exec": pseudo_stats["statements_exec"],
            "pseudo_restored_strict_exec":
                pseudo_stats["restored_strict_exec"],
            "pseudo_identity_name_stmts":
                pseudo_stats["identity_name_stmts"],
        })
        module_reports.append({
            "rcdata_id": mod.id, "name": mod.name, "is_form": mod.is_form,
            "size": len(mod.blob), "file_off": mod.file_off,
            "symbol_count": len(mod.symbols), "symbols": symbols,
            "symbol_pools": [{"start": p["start"], "count": len(p["records"])}
                             for p in mod.pools],
            "symbase": mod.symbase, "symbase_hits": mod.symbase_hits,
            "symbase_second_hits": mod.symbase_second,
            "code_start": mod.code_start,
            "global_chain": ({"start": mod.global_chain["start"],
                              "end": mod.global_chain["end"],
                              "end_slot": mod.global_chain["end_slot"],
                              "record_count": len(mod.global_chain["records"])}
                             if mod.global_chain else None),
            "slot_names": {hex(k): v for k, v in sorted(mod.slot_names.items())},
            "naming_v2": getattr(mod, "naming_v2", None),
            "form_strings": mod.form_strings,
            "procs": proc_reports,
            "array_tables": named_tables,
            "array_assignment_details": table_details,
            "scalar_assignments": scalars,
            "declares": declares,
            "pseudo_basic": pseudo,
            "stats": stats,
        })
    # 完成度（加權，算法見 README）
    def ratio(a, b):
        return a / b if b else 1.0
    components = {
        "程序切分": (0.15, ratio(total_stats["procs_ok"], total_stats["procs"])),
        "token 對齊解碼": (0.20, 1.0 if total_stats["desyncs"] == 0 else
                           ratio(total_stats["procs"] - total_stats["desyncs"],
                                 total_stats["procs"])),
        "token 語意命名": (0.15, ratio(total_stats["known"],
                                       total_stats["tokens"])),
        "型別/BOS 分類": (0.10, ratio(total_stats["type_classified"],
                                       total_stats["type_toks"])),
        "描述子/符號對應": (0.15, ratio(total_stats["slot_named"],
                                         total_stats["slot_ops"])),
        "呼叫/Declare": (0.10, ratio(total_stats["calls_named"],
                                      total_stats["calls"])),
        "偽 Basic 還原": (0.15, ratio(total_stats["pseudo_restored"],
                                       total_stats["pseudo_statements"])),
    }
    completion = sum(w * v for w, v in components.values())
    if not modules or total_stats["procs"] == 0:
        completion = 0.0

    def _completion_with_pseudo(pseudo_ratio):
        comps = dict(components)
        comps["偽 Basic 還原"] = (0.15, pseudo_ratio)
        return {"percent": round(
                    sum(w * v for w, v in comps.values()) * 100, 1)
                if modules and total_stats["procs"] else 0.0,
                "components": {k: {"weight": w, "value": round(v, 4)}
                               for k, (w, v) in comps.items()}}
    completion_strict = _completion_with_pseudo(ratio(
        total_stats["pseudo_restored_strict"],
        total_stats["pseudo_statements"]))
    completion_strict_exec = _completion_with_pseudo(ratio(
        total_stats["pseudo_restored_strict_exec"],
        total_stats["pseudo_statements_exec"]))
    return {
        "vb_version": 1,
        "vb_runtime_import": vb_runtime,
        "is_vb1": True,
        "supported": True,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(), "project": project, "runtime": runtime_info,
        "skipped_resources": skipped_resources,
        "modules": module_reports,
        "naming": naming_info,
        "proc_names": {str(k): {"name": v[0], "source": v[1]}
                       for k, v in sorted(proc_names.items())},
        "totals": dict(total_stats),
        "completion": {"percent": round(completion * 100, 1),
                       "components": {k: {"weight": w, "value": round(v, 4)}
                                      for k, (w, v) in components.items()}},
        "completion_strict": completion_strict,
        "completion_strict_exec": completion_strict_exec,
    }


def render_text(report):
    lines = []
    ne = report["ne"]
    lines.append(f"檔案: {ne['file']} ({ne['size']} bytes)  NE@{ne['ne_off']:#x}  "
                 f"align_shift={ne['align_shift']}  "
                 f"入口 CS:IP={ne['entry']['cs']}:{ne['entry']['ip']:#x}")
    lines.append(f"常駐名: {ne['resident_name']}  "
                 f"匯入模組: {', '.join(ne['imported_modules'])}")
    ver = report.get("vb_version")
    if ver in (1, 2, 3):
        lines.append(f"VB 版本: VB{ver}（匯入 {report.get('vb_runtime_import')}）")
    else:
        lines.append(f"警告: 匯入 runtime 為 {report.get('vb_runtime_import')}，"
                     "非 VBRUN100/200/300，本解碼器不支援此檔案，完成度 0")
    if report.get("runtime_warning"):
        lines.append(f"警告: {report['runtime_warning']}")
    if ver in (2, 3):
        t = report.get("totals") or {}
        lines.append(
            f"表單 {t.get('forms', 0)} 個、控制項名 {t.get('controls_named', 0)}"
            f"/{t.get('controls_total', 0)}（非空/含空名）；"
            f"程序名直接還原 {t.get('proc_name_direct', 0)}"
            f"/{t.get('proc_name_total', 0)}（0%：名稱本體不在 exe 內；"
            f"事件處理器真名_事件推定名 {t.get('events_named_control', 0)}"
            f"/{t.get('events_total', 0)}，其餘模組+序號推定）")
        lines.append(
            f"描述子身分對應 {t.get('slot_identity', 0)}/{t.get('slot_ops', 0)}"
            f"，真名對應 {t.get('slot_true_named', 0)}/{t.get('slot_ops', 0)}"
            f"；真呼叫直 {t.get('calls_direct', 0)}"
            f"（程序 {t.get('calls_proc_target', 0)}+外部 "
            f"{t.get('calls_ext_target', 0)}）/間接 {t.get('calls_indirect', 0)}"
            f"；陣列存取 {t.get('array_access', 0)}（非呼叫）")
        lines.append(
            f"表單 caption {t.get('form_caption', 0)}/{t.get('forms', 0)}"
            f"、幾何 {t.get('form_geometry', 0)}/{t.get('forms', 0)}"
            f"；控制項記錄 {t.get('control_records', 0)}"
            f"/{t.get('control_count_total', 0)}"
            f"；Declare 函式 {t.get('declare_functions', 0)}"
            f"、外部描述子 {t.get('ext_descriptors', 0)}"
            f"、link=w23 對應 池記錄 {t.get('declare_link_records_matched', 0)}"
            f"/{t.get('declare_link_records_nonzero', 0)}"
            f"（函式 {t.get('declare_link_matched', 0)}）")
        for form in report.get("forms") or []:
            ctls = [c for c in form.get("controls") or [] if c]
            lines.append(f"  表單 {form.get('name')}（RCDATA id"
                         f"{form.get('rcdata_id')}，控制項 {len(ctls)}"
                         f"，caption={form.get('caption')!r}"
                         f"，幾何={form.get('geometry')}）: "
                         + ", ".join(ctls[:20]))
            for e in (form.get("events") or [])[:30]:
                lines.append(
                    f"    事件 seg{e['seg']} Proc{e['proc_index']} <- "
                    f"{e.get('control') or '（選單/未對名）'}"
                    f"_{e['event']}（推定，caption={e.get('caption')!r}）")
    if report.get("skipped_resources"):
        lines.append(f"略過非模組 RCDATA: {report['skipped_resources']}")
    if report.get("project"):
        lines.append(f"專案檔案: {', '.join(report['project']['files'])}")
    if report.get("runtime"):
        rt = report["runtime"]
        lines.append(f"Runtime interpreter segment: {rt['interpreter_segment']} "
                     f"(NEXT 樣式 {rt['next_pattern_count']} 處, "
                     f"長 {rt['segment_length']})")
    elif ver in (2, 3):
        lines.append(f"警告: 無 {VB_RUNTIME_FILES[ver]}，VB{ver} operand 長度"
                     "須 runtime handler 模擬，token 層未解碼（partial）")
    else:
        lines.append("警告: 無 vbrun100.dll，operand 長度僅靠內建表，覆蓋率降低")
    comp = report["completion"]
    lines.append(f"\n解碼器完成度: {comp['percent']}%（加權算法見 README）")
    for k, v in comp["components"].items():
        lines.append(f"  {k}: {v['value']:.1%}（權重 {v['weight']:.0%}）")
    _t = report.get("totals") or {}
    if ver == 1 and _t.get("pseudo_statements"):
        _n = _t["pseudo_statements"]
        lines.append(
            f"VB1 偽 Basic 三口徑（口徑變嚴非退步，見 README 第九輪）: "
            f"寬鬆（舊） {_t.get('pseudo_restored', 0)}/{_n} "
            f"({_t.get('pseudo_restored', 0) / _n:.1%})；"
            f"Strict-A 同分母 {_t.get('pseudo_restored_strict', 0)}/{_n} "
            f"({_t.get('pseudo_restored_strict', 0) / _n:.1%})；"
            f"Strict-A 可執行分母 "
            f"{_t.get('pseudo_restored_strict_exec', 0)}/"
            f"{_t.get('pseudo_statements_exec', 0)} "
            f"({(_t.get('pseudo_restored_strict_exec', 0) / _t['pseudo_statements_exec'] if _t.get('pseudo_statements_exec') else 0):.1%})")
        if report.get("completion_strict"):
            lines.append(
                f"完成度 Strict-A 同分母 "
                f"{report['completion_strict']['percent']}%；"
                f"可執行分母 "
                f"{report['completion_strict_exec']['percent']}%"
                f"（寬鬆 {comp['percent']}%）")
    if ver in (2, 3) and _t.get("pseudo_statements"):
        lines.append(
            f"偽 Basic restored {_t.get('pseudo_restored', 0)}/"
            f"{_t['pseudo_statements']}；結構化 If "
            f"{_t.get('pseudo_structured_if', 0)}/"
            f"{_t.get('pseudo_if_goto_total', 0)} If…GoTo part；"
            f"保留分支 {_t.get('pseudo_retained_branch', 0)}、"
            f"Label 定義 {_t.get('pseudo_label_defs', 0)}、"
            f"For 配對 {_t.get('pseudo_for_paired', 0)}；"
            f"間接呼叫 id2 模板命中 "
            f"{_t.get('calls_indirect_resolved', 0)}/"
            f"{_t.get('calls_indirect', 0)}")
    for m in report["modules"]:
        lines.append("")
        if m.get("segment") is not None:
            lines.append(f"=== 模組 seg{m['segment']} "
                         f"{m['name'] or '(未對應表單)'} size={m['size']} "
                         f"符號={m['symbol_count']}"
                         + (f"（{m['name_source']}）"
                            if m.get("name_source") else ""))
        else:
            lines.append(f"=== 模組 RCDATA id{m['rcdata_id']} "
                         f"{m['name'] or '(全域模組 GLB)'} size={m['size']} "
                         f"符號={m['symbol_count']} symbase="
                         f"{hex(m['symbase']) if m['symbase'] is not None else '?'}"
                         f"（評分 {m['symbase_hits']} vs 次名 "
                         f"{m['symbase_second_hits']}）")
        s = m["stats"]
        lines.append(f"程序切分: {s['proc_endproc_ok']}/{s['proc_count']} "
                     f"ENDPROC 對齊；token {s['token_count']}"
                     f"（相異 {s['distinct_tokens']}），"
                     f"語意命名 {s['semantic_coverage']:.1%}，"
                     f"型別 token 分類 {s['type_classified']}/"
                     f"{s['type_token_count']}，失步 {s['desync_count']}")
        lines.append(f"呼叫目標對應 {s['calls_named'] if 'calls_named' in s else s['call_named']}"
                     f"/{s['call_count']}（直 {s.get('calls_direct', '?')}"
                     f"/間接 {s.get('calls_indirect', '?')}）；"
                     f"描述子身分對應 {s['slot_named']}/"
                     f"{s['slot_operand_count']}（{s['slot_coverage']:.1%}），"
                     f"真名 {s.get('slot_true_named', 0)}")
        ps = s["pseudo"]
        lines.append(f"偽 Basic: 敘述 {ps.get('statements', 0)}，"
                     f"還原 {ps.get('restored', 0)}，"
                     f"部分/未還原 {ps.get('partial', 0)}")
        lines.append("程序清單:")
        for p in m["procs"]:
            label = p["name"] or ("(init)" if p["is_init"]
                                  else f"desc{p['desc']}")
            lines.append(f"  desc={p['desc']} {label} code "
                         f"{p['code_start']:#x}-{p['code_end']:#x} "
                         f"token={p['token_count']}"
                         + (f" 失步@{p['desync_off']:#x}"
                            if p["desync_off"] is not None else ""))
        if m["array_tables"]:
            lines.append("陣列常數表（描述子對應命名）:")
            for name, t in m["array_tables"].items():
                lines.append(f"  {name} (desc {t['descriptor']:#06x}) = "
                             f"{t['values']}")
        if m["declares"]:
            lines.append("Declare 清單:")
            for d in m["declares"]:
                lines.append(f"  {d['signature']}  ' {d['name_confidence']}")
        if m["scalar_assignments"]:
            lines.append("純量常數賦值（前 45）:")
            for sc in m["scalar_assignments"][:45]:
                lines.append(f"  {sc['name'] or hex(sc['slot'])} = "
                             f"{sc['value']} ({sc['kind']})")
        lines.append("符號表（前 40）: " +
                     ", ".join(sym["name"] for sym in m["symbols"][:40]))
    return "\n".join(lines) + "\n"


def render_pseudo(report):
    ver = report.get("vb_version")
    lines = [f"' 偽 Basic 還原（VB{ver} 萬用解碼器）" if ver in (1, 2, 3)
             else "' 偽 Basic 還原（未支援版本，無還原結果）",
             "' 還原不了的敘述逐行標 partial/token，不猜。"
             "offset 為模組/segment 內偏移。"]
    if ver in (2, 3):
        lines.append("' 程序名：事件處理器為控制項真名_事件推定名，其餘"
                     "模組+序號推定（原名不在 exe 內，直接還原 0%）；"
                     "var_segN_xxxx/prop_nn 為描述子身分名，非原名。")
    lines.append("")
    for m in report["modules"]:
        where = (f"seg{m['segment']}" if m.get("segment") is not None
                 else f"RCDATA id{m['rcdata_id']}")
        lines.append(f"' ===== 模組 {m['name'] or 'GLB'} ({where}) =====")
        for key, proc_lines in m["pseudo_basic"].items():
            lines.extend(proc_lines)
            lines.append("")
    return "\n".join(lines) + "\n"



# ===========================================================================
# 第五輪整合（2026-12-27）：A 語意歸零 + B 偽 Basic/命名通式
# 證據：work_v5/semantics/report.md、work_v5/pseudo/report.md
# ===========================================================================
TOKEN_SEMANTICS_V5_A = {
    # --- 未知 21 次歸零（IF/BRANCH 描述字鏈 + 檔案函式 thunk） ---
    0x2943: ('IF_FALSE_VARIANT_KIND36', 'Variant 假則跳標籤（鏈 kind36，294c Variant 分派表2952，operand=標籤）'),
    0x2946: ('IF_FALSE_VARIANT_KIND45', 'Variant 假則跳標籤（鏈 kind45，operand=標籤）'),
    0x2960: ('IF_FALSE_LONG_KIND4B', 'Long 假則跳標籤（鏈 kind4b，296f pop/or/jne，2975 標籤跳，operand=標籤）'),
    0x2966: ('IF_FALSE_LONG_KIND36', 'Long 假則跳標籤（鏈 kind36，operand=標籤）'),
    0x2969: ('IF_FALSE_LONG_KIND45', 'Long 假則跳標籤（鏈 kind45，operand=標籤）'),
    0x2984: ('IF_FALSE_INT_KIND36', 'Integer 假則跳標籤（鏈 kind36，298d pop/jcxz 2975，operand=標籤）'),
    0x2A6B: ('BRANCH_KIND33', '無條件跳標籤（鏈 kind33，2a71 mov si,es:[si]，operand=標籤）'),
    0x2A5C: ('LOOP_MARK_KIND38', '迴圈標記（鏈 kind38->35 NEXT，無 operand；VB 敘述名推測）'),
    0x2A7A: ('EOF_FN', 'EOF(channel)（thunk id51 RET_1W，上下文 If Not EOF(1/2)）'),
    0x2A8C: ('INPUT_STR_FN', 'Input$(n,#ch)（thunk id52，上下文 Input$(1,#1) 後 Asc；推測）'),
    0x2A98: ('LOF_FN', 'LOF(channel)（thunk id54，上下文 Open 後 LOF(1) 顯示；推測）'),
    # --- operand 修正連帶真 token ---
    0x187A: ('BRANCH_KIND3C', '無條件跳標籤（鏈 kind3c，jmp1861 mov si,es:[si]，operand=標籤）'),
    0x17CC: ('FOR_NEXT_LONG_CHAIN', 'For/Next Long（鏈 kind4e，operand=[var,label]）'),
    0x0AF3: ('CASE_DUP_LONG', 'Select Case Long 複製比較值後標籤跳（jmp0b00，operand=標籤）'),
    0x0B3D: ('CASE_BRANCH2', 'Select Case 雙標籤分支（pop cx/jcxz，operand=[label1,label2]）'),
    0x0B82: ('DISCARD_4B_B', '丟棄 4 byte 堆疊值（kind25，add sp,4）'),
    0x3D43: ('CALL_VIA_SLOT_B', '經 slot 呼叫（operand=[nargs,desc]）'),
    0x3D79: ('CALL_PROC_B', '呼叫程序（inc si x2/lodsw desc，operand=[nargs,desc]）'),
    0x2B1B: ('PRINT_FILE_ITEM_STR', 'Print# 字串項目（thunk id5d seg10:08d4，operand 1 word；推測）'),
    0x22A9: ('POINT_FN', 'Point(x,y)（operand 0x2000 描述字；推測）'),
    # --- BOS / TYPE_MARKER 精確化 ---
    0x35F3: ('BOS96', '敘述起始 frame96（mov ax,6000，dec 入口35f9）'),
    0x35F6: ('BOS64B', '敘述起始 frame64 mov 入口（mov ax,4000，dec 入口35f9）'),
    0x360C: ('BOS48B', '敘述起始 frame48 mov 入口（mov ax,3000，dec 入口360f）'),
    0x35B8: ('BOS_SKIP2', '敘述標記跳 1 word operand（inc si x2/dec timeslice；確切語意推測）'),
    0x2B80: ('MARK_KIND78', '標記（鏈 kind78->69->86 NEXT；VB 敘述名未定）'),
    0x4117: ('DECL_CALL_MARK', 'Declare 呼叫標記（handler 僅 NEXT，介於 DECL_CALL_BEGIN 與 ARG_FRAME）'),
    # --- DESC_ACCESS 真 handler ---
    0x014B: ('STORE_ARRAY_ELEM_INT_LOCAL', '存區域陣列 Integer 元素（operand=[1,desc]，bounds check；推測）'),
    0x0739: ('LOAD_ARRAY_ADDR_LOCAL', '載入區域陣列元素位址（operand=[1,desc]，jmp0783 push dx/bx；推測）'),
    0x07C6: ('REDIM_ARRAY_DESC', 'ReDim 陣列（operand=[2,desc]，call09e9；推測）'),
    0x087A: ('REDIM_ARRAY_END', 'ReDim 配置結束（descriptor type/size，thunk id15；推測）'),
    # --- 字串/檔案/runtime 函式（thunk id） ---
    0x46C5: ('ASC_STR', 'Asc(s)（thunk id05 RET_1W，相鄰46cb Chr$ id06）'),
    0x46E5: ('INSTR_STR', 'InStr（thunk id0d，上下文 InStr(Chr$/字串,子字串)）'),
    0x46EB: ('UCASE_LCASE_STR', 'UCase$/LCase$ 之一（thunk id10，未定哪一個）'),
    0x46DF: ('STR_FN_ID0C', '字串函式（thunk id0c，VB 名未定）'),
    0x46F1: ('STR_FN_ID12', '字串函式（thunk id12，VB 名未定）'),
    0x46F7: ('LEN_VARIANT', 'Len(Variant)（跳 operand，Variant 分派後 thunk id09 Len）'),
    0x46AE: ('RANDOMIZE_STMT', 'Randomize 無參數（thunk id1a；推測）'),
    0x46B4: ('RANDOMIZE_SEED', 'Randomize seed（Double 存堆疊後 thunk id1b；推測）'),
    0x3B28: ('TIMER_SINGLE', 'Timer（call48f9 RET_SINGLE id25；推測）'),
    0x1652: ('RND_DOUBLE', 'Rnd（上下文 Int(Rnd*x)+1；推測）'),
    0x16C3: ('NOW_DOUBLE', 'Now/Date（thunk id40 RET_DOUBLE，存 Double 後 Format$；推測）'),
    0x2B54: ('OPEN_FILE', 'Open（push-1/lodsw operand，thunk id61，operand 編碼未定；推測）'),
    0x3B2E: ('CHDIR_STMT', 'ChDir（thunk id47，Dir1_Change 上下文；推測）'),
    0x3B34: ('CHDRIVE_STMT', 'ChDrive（thunk id48，Drive1_Change 上下文；推測）'),
    0x3B3A: ('CURDIR_STR', 'CurDir$（thunk id4d；推測）'),
    0x3B52: ('DIR_STR_B', 'Dir$ 變體（thunk id4f；推測）'),
    0x3B58: ('DIR_STR', 'Dir$（thunk id50，結果與空字串比較/Len；推測）'),
    0x3B5E: ('KILL_STMT', 'Kill（thunk id5c；推測）'),
    0x3AF4: ('COMMAND_STR', 'Command$（mov ax,0a/bx4/cx1，結果與空字串比較；推測）'),
    0x4882: ('FORMAT_VARIANT', 'Format$/CStr Variant（Variant 分派 thunk id30/31，未定案）'),
    0x489C: ('FORMAT_STR_DEFAULT', 'Format$ 預設參數變體（push0,0/mov ax0106/thunk id30；推測）'),
    0x48A3: ('FORMAT_STR', 'Format$(value,fmt)（thunk id30）'),
    0x48B0: ('FORMAT_STR_LONG', 'Format$ Long 變體（thunk id31；推測）'),
    0x48D9: ('FORMAT_DOUBLE', 'Format$ Double 變體（Double 存堆疊後 thunk id33）'),
    0x4776: ('CSNG_VARIANT', 'CSng 類轉換（thunk id2c，結果後 Str$；推測）'),
    0x47B0: ('VARIANT_TO_STRING', 'Variant 轉字串（分派表47a2，後接串接/Str$；推測）'),
    0x4728: ('VARIANT_TO_LONG', 'Variant 轉 Long（add sp4/lodsw operand2/xor dx/push dx,ax）'),
    0x3C2E: ('PRINT_VARIANT_STMT', 'Print Variant（分派表3b8c，圖形 frame；推測）'),
    # --- Err / Resume / End ---
    0x4B03: ('ERROR_STR', 'Error$(n)（thunk id11）'),
    0x4AF7: ('ERROR_STR_CURRENT', 'Error$ 目前 Err（取 ss:2518 後走 Error$ 路徑）'),
    0x1634: ('STORE_ERR', '存 Err（pop ax 存 ss:2518）'),
    0x4A76: ('RESUME_LABEL', 'Resume label（operand=標籤/-1，操作 error handler；推測）'),
    0x4A8F: ('RESUME_NEXT', 'Resume Next（無 operand；推測）'),
    0x1337: ('END_STMT', 'End（檢查 ss:2dff/72/7a，call1377 清理；推測）'),
    # --- 運算/比較/轉換 ---
    0x2D22: ('ABS_INT', 'Abs Integer（cwd/xor/sub）'),
    0x2E7F: ('AND_LONG', 'Long And'),
    0x2E90: ('OR_LONG', 'Long Or'),
    0x2D06: ('MOD_LONG', 'Long Mod（thunk id17，x Mod 10/60）'),
    0x2ED8: ('CMP_LONG_LT', 'Long <（call2eca jb push-1）'),
    0x2EF0: ('CMP_LONG_GE', 'Long >=（jae push-1）'),
    0x2F0B: ('CMP_LONG_EQ', 'Long =（je push-1）'),
    0x2F1B: ('CMP_LONG_NE', 'Long <>（je push0 否則-1）'),
    0x2FF5: ('FCMP_NE', 'Double <>（je push0 否則-1）'),
    0x301B: ('FCMP_GE', 'Double >=（jae push-1）'),
    0x34C1: ('VARIANT_CMP_NE_B', 'Variant <>（cx=2ff5 NE/dx=3199 String NE）'),
    0x34CB: ('VARIANT_CMP_LE', 'Variant <=（cx=302e LE/dx=3187 String LE）'),
    0x31AB: ('CASE_RANGE_INT', 'Case a To b Integer（範圍內 push-1，Case 0 To 1）'),
    0x315A: ('CMP_STRING_EQ_B', 'String =（call311f je push-1；推測）'),
    0x2F59: ('SIN_DOUBLE', 'Sin（ax8b id8a seg9:0490 fsin）'),
    0x2F65: ('COS_DOUBLE', 'Cos（ax83 id82 seg9:043d fcos）'),
    0x2F9A: ('INT_DOUBLE', 'Int（ax85 id84 seg9:03e6 win87em；推測）'),
    0x2BDC: ('PUSH_DOUBLE_7', 'push Double 7（fild word cs:2b97=7）'),
    0x2BF1: ('PUSH_DOUBLE_10', 'push Double 10（fild word cs:2b9d=10）'),
    0x3051: ('ADD_CURRENCY', 'Currency +（ax8e id8d seg9:0211 8-byte add）'),
    0x305D: ('SUB_CURRENCY', 'Currency -（ax90 id8f seg9:022f 8-byte sub）'),
    0x306B: ('ABS_CURRENCY', 'Abs Currency（ax8d id8c seg9:0170 符號檢查後 neg；推測）'),
    0x3072: ('CURRENCY_TO_LONG_RND', 'Currency 轉 Long 四捨五入（ax91 id90 seg9:01d1 ax=10000；推測）'),
    0x145E: ('LONG_TO_CURRENCY', 'Long 轉 Currency（fild dword/乘 scale/fistp qword）'),
    0x146E: ('DOUBLE_TO_CURRENCY', 'Double 轉 Currency（fmul scale/fistp qword）'),
    0x159B: ('CURRENCY_TO_LONG', 'Currency 轉 Long（fild qword/除 scale/fistp dword）'),
    0x14B5: ('LONG_TO_SINGLE', 'Long 轉 Single（fild dword 後 fstp/fld dword；推測）'),
    0x148D: ('DOUBLE_TO_INT_B', 'Double 轉 Integer 鏈 kind6a 入口（code1490 fistp word）'),
    0x1420: ('INT_TO_CURRENCY', 'Integer 轉 Currency（lcall seg9:02d5 imul 10000 存8-byte）'),
    # --- load/store/位址/UDT ---
    0x232C: ('LOAD_GLOBAL_INT_DEREF_C', '載入全域 Integer 解參照鏈 kind0b 入口（code232f push[bx]）'),
    0x240A: ('LOAD_LOCAL_INT_DEREF_CHAIN', '載入區域 Integer 解參照鏈 kind0b 入口（注意既有240d命名待裁決）'),
    0x251B: ('STORE_GLOBAL_LONG_DEREF_CHAIN', '存全域 Long 解參照鏈 kind0c 入口'),
    0x251E: ('STORE_GLOBAL_LONG_DEREF_B', '存全域 Long 解參照（pop[bx]/[bx+2]）'),
    0x2630: ('STORE_GLOBAL_DOUBLE_B', '存全域 Double（fstp qword[slot]）'),
    0x2699: ('STORE_LOCAL_DOUBLE_DEREF', '存區域 Double 解參照鏈 kind0c（fstp qword[bp+di]）'),
    0x24F1: ('LOAD_LOCAL_DOUBLE_DEREF', '載入區域 Double 解參照鏈 kind0b（fld qword[bp+di]）'),
    0x26D4: ('STORE_LOCAL_INT_DEREF_CHAIN', '存區域 Integer 解參照鏈 kind0c 入口'),
    0x27AA: ('LOAD_GLOBAL_STRING_DEREF_C', '載入全域 String 解參照鏈 kind0b 入口'),
    0x27E8: ('LOAD_GLOBAL_ADDR', '載入全域位址（lodsw slot/push ds/push ax）'),
    0x2763: ('STORE_LOCAL_STRING_DEREF', '存區域 String 解參照（push far ptr 後 thunk id1e；推測）'),
    0x25AC: ('STORE_VARIANT_DEREF', '存 Variant/UDT 解參照（jmp449b Variant assign；推測）'),
    0x28C7: ('STORE_GLOBAL_VARIANT', '存全域 Variant（call thunk id13；推測）'),
    0x4211: ('PUSH_SINGLE_TEMP', 'push Single 暫存（fstp dword[bp+di]/push ss,ax；推測）'),
    0x43D7: ('LOAD_UDT_FIELD_DESC', '載入 UDT 欄位描述子（add ax,[desc+6]；推測）'),
    0x2812: ('LOAD_LOCAL_ADDR_CHAIN', '載入區域位址鏈入口（code2824）'),
    0x2791: ('LOAD_UDT_ADDR_CHAIN', '載入 UDT 位址鏈入口（code279a）'),
    # --- 圖形 ---
    0x2188: ('TEXT_HEIGHT', 'TextHeight(s)（掃行數/mul 字高，operand 旗標未定；推測）'),
    0x21EC: ('TEXT_WIDTH', 'TextWidth(s)（掃最長行/mul 字寬，operand 旗標未定；推測）'),
    0x1BA2: ('COORD2_ABS_INT', '圖形第二座標絕對（Integer，call1ac2）'),
    0x1B82: ('COORD1_STEP_INT', '圖形第一座標 Step（Integer，call1abe）'),
    0x210F: ('GRAPHICS_SCALE', 'Scale/Palette 類（pop4/call2148,22e7；推測未定案）'),
}

OPLEN_OVERRIDE_V5_A = {
    0x2943: 2, 0x2946: 2, 0x2960: 2, 0x2966: 2, 0x2969: 2, 0x2984: 2,
    0x2A6B: 2, 0x187A: 2, 0x0AF3: 2, 0x2B1B: 2, 0x22A9: 2,
    0x17CC: 4, 0x0B3D: 4, 0x3D43: 4,
}

BOS_TOKENS_V5_A = {0x35F3, 0x35F6, 0x360C, 0x35B8}

# 既有誤名修正建議（不計入新增條數，主代理裁決）
TOKEN_SEMANTICS_FIX = {
    0x2FE2: ('FCMP_EQ', 'Double =（jne push0/je push-1；原名 FCMP_NE 疑誤）'),
    0x3041: ('FCMP_LT', 'Double <（jb push-1；原名 RND_OR_ABS 疑誤）'),
}
# 0x34C4 原 VARIANT_CMP_EQ 非獨立入口（34c1 mov cx 後 mov dx,3199），建議移除或註記。
# 0x240D 原 LOAD_LOCAL_LONG 與 code push[bx] Integer 解參照可能不一致，待裁決。

# 分類邏輯建議：家族區間補 0x2900-0x2AFF 與 0x2C00-0x2CFF 僅作 fallback，
# 不可冒充精確語意；本 patch 明列後 5 樣本未知應歸零（驗證腳本證明）。
FAMILY_RANGES_V5_ADD = [(0x2900, 0x2AFF, 'CTRL_FAMILY', '控制流程家族變體'),
                        (0x2C00, 0x2CFF, 'PUSH_FAMILY', 'push 家族變體')]

OPLEN_OVERRIDE_V5_B = {
    0x2943: 2, 0x2946: 2, 0x2949: 2,   # Variant 條件鏈 kind36/45/49
    0x2960: 2, 0x2963: 2, 0x2966: 2, 0x2969: 2,  # Long 條件鏈 kind4b/31/36/45
    0x2981: 2, 0x2984: 2,               # Integer 條件鏈 kind31/36
    0x2999: 2, 0x299C: 2, 0x299F: 2,   # 條件鏈 kind4c/48/46（同落 29a2）
    0x2A6B: 2, 0x2A6E: 2,               # Loop 尾分支鏈 kind33/32
    0x187A: 2,                          # Exit Do 分支 kind3c
}

TOKEN_SEMANTICS_V5_B = {
    # 控制結構 kind（鏈入口 imm 低 byte = 敘述 kind，上下文+目標公式證實）
    0x2943: ("DO_WHILE_VARIANT", "Do While 條件假跳躍（kind36，Variant，operand=出口標籤）"),
    0x2960: ("WHILE_LONG", "While 條件假跳躍（kind4b，Long，operand=出口標籤）"),
    0x2966: ("DO_WHILE_LONG", "Do While 條件假跳躍（kind36，Long，operand=出口標籤）"),
    0x2984: ("DO_WHILE_INT", "Do While 條件假跳躍（kind36，Integer，operand=出口標籤）"),
    0x297E: ("WHILE_INT", "While 條件假跳躍（kind4b，Integer，operand=出口標籤）"),
    0x2987: ("ELSEIF_INT", "ElseIf 條件假跳躍（kind49，Integer，operand=標籤）"),
    0x298A: ("IF_INT", "If 條件假跳躍（kind45，Integer，operand=標籤）"),
    0x2A68: ("WEND_BRANCH", "Wend 尾分支（kind4a，operand=While 頭標籤）"),
    0x2A6B: ("LOOP_BRANCH", "Loop 尾分支（kind33，operand=Do 頭標籤）"),
    0x2A5C: ("DO_MARK", "Do 敘述標記（kind38，no-op）"),
    0x2A5F: ("END_MARK", "End If/Else 類標記（kind35，no-op）"),
    0x187A: ("EXIT_DO_BRANCH", "Exit Do 分支（kind3c，operand=迴圈出口標籤）"),
    0x0B76: ("END_SELECT_MARK", "End Select 標記（kind25，Select 表達式清理）"),
    0x0B79: ("CASE_ELSE_MARK", "Case Else 標記（add sp,4 丟棄 Select 複製值）"),
    0x366B: ("BOS_LABEL", "敘述邊界（add si,4 跳 operand + dec 事件計數，同 BOS handler）"),
    0x35C7: ("BOS_LABEL6", "敘述邊界（add si,6 跳 operand + dec 事件計數，同 BOS handler）"),
    0x360C: ("BOS48B", "敘述開始 frame=48（mov ax,0x3000 鏈入口）"),
    0x31AB: ("CASE_RANGE", "Select Case 範圍比較（pop bx/cx/dx，Case a To b）"),
    0x2A7A: ("EOF_FN", "EOF(檔案號)（call 490d，上下文 Not EOF 迴圈，推測）"),
    # 圖形/檔案（id 分派 al=id，關鍵字對應為上下文推測，見 report）
    0x3CA4: ("PRINT_ITEM_STR", "Print 字串項目（id6f，bx=2，推測）"),
    0x3BD2: ("PRINT_ITEM_INT", "Print 整數項目（id6c，bx=0，推測）"),
    0x3CAD: ("PRINT_END", "Print 敘述尾（id69，bx=-2，推測）"),
    0x3CC7: ("PRINT_ITEM_STR_SEMI", "Print 字串項目（id6b，bx=2，分號結尾推測）"),
    0x3C6E: ("INPUT_ITEM_INT", "Input# 整數項目（id67，bx=0，推測）"),
    0x3C27: ("INPUT_ITEM_SINGLE", "Input# Single 項目（ax17b fstps，推測）"),
    0x2B54: ("OPEN_FILE", "Open 敘述（push -1/ax8f，operand=模式，推測）"),
    0x3802: ("CTL_METHOD", "控制項方法呼叫（operand=[參數數-1,方法碼]，cs 表分派）"),
    0x3834: ("GET_PROP_DESC", "讀屬性值（operand=屬性描述子，ax=4 分派）"),
    0x388A: ("SET_PROP_DESC", "寫屬性值（operand=屬性描述子，ax=0x10 分派）"),
    0x38DE: ("SET_PROP_QUAL", "寫控制項屬性（operand=屬性名 symoff，symmap 解析）"),
    0x385F: ("GET_PROP_QUAL", "讀控制項屬性（operand=屬性名 symoff，symmap 解析）"),
}

BOS_TOKENS_V5_B = {0x366B, 0x35C7, 0x360C}

DESCRIPTOR_TYPES_V5_B = {
    0x9A: "常數（值在 +6，words=大小：1=Integer/2=Long）",
    0x82: "Integer 變數（2 實例 DECL_INTEGER，作用域推定）",
}

# ---------------------------------------------------------------------------
# 2. area/symbase 通式（取代投票先驗；投票保留 fallback）
#    模組描述子頭簽名 blob[area+6:area+10]=01 00 1b 00，5 樣本 28 模組
#    唯一命中且與投票 area 全同；symbase=area+u16@area+4+11（27/28，
#    rodent Form3 無程序模組差 90，見 report）。
# ---------------------------------------------------------------------------
def area_symbase_formula(blob):
    sig = [i for i in range(len(blob) - 10)
           if blob[i + 6:i + 10] == b"\x01\x00\x1b\x00"]
    if len(sig) != 1:
        return None, None
    area = sig[0]
    return area, area + struct.unpack_from("<H", blob, area + 4)[0] + 11


def descriptor_names(mod):
    """控制項/屬性/變數描述子命名：slot -> name。
    記錄在 blob[area+slot]，symoff 相對 symbase（通式）。
    涵蓋 37dd/3834/388a/37ec 等描述子 operand（slot_names_v2 只命名
    LOAD/STORE operand，故 fld/pixTime/scalemode 等先前未命名）。"""
    area, base = area_symbase_formula(mod.blob)
    if area is None:
        return {}
    symrec = symbol_records(mod)
    names = {}
    limit = mod.code_start or len(mod.blob)
    for off in range(area, max(area, limit - 6)):
        if mod.blob[off + 4] <= 16 and mod.blob[off + 5] in DESCRIPTOR_TYPES:
            symoff = struct.unpack_from("<H", mod.blob, off)[0]
            nm = symrec.get(base + symoff)
            if nm:
                names.setdefault(off - area, nm)
    return names


# ---------------------------------------------------------------------------
# 3. 堆疊模擬 v5
# ---------------------------------------------------------------------------
IF_TOKENS = {0x298D, 0x298A, 0x296C, 0x2949, 0x297E, 0x2987, 0x294C,
             0x296F, 0x2943, 0x2946, 0x2960, 0x2963, 0x2966, 0x2969,
             0x2981, 0x2984, 0x2999, 0x299C, 0x299F}
WHILE_TOKENS = {0x297E, 0x2960}                 # kind4b
DO_WHILE_TOKENS = {0x2984, 0x2966, 0x2943}      # kind36
ELSEIF_TOKENS = {0x2987, 0x296C, 0x2949}        # kind49
BRANCH_TOKENS = {0x18ED, 0x18F0, 0x2A71, 0x18EA, 0x18E7, 0x2A68,
                 0x18E4, 0x187D, 0x2A6B, 0x2A6E}
BINOPS_V5 = dict(BINOPS)
BINOPS_V5.update({
    # 2d22 為 Abs 一元（handler pop/neg 條件），舊列二元 "-" 會吞掉
    # 前一運算元（Rattler Form_Unload Movement 寫入引數因此遺失）；
    # 2e2d 為 Long 乘法 runtime（(value\10)*33 序列，BitBlt 引數）。
    0x2E04: "+", 0x2E17: "-", 0x2D06: "Mod", 0x2E2D: "*",
    0x2CFA: "Mod",  # MOD_INT（SetMode 個位數 (levelG+1) Mod 10）
    # 349d Variant =（數值走 2fe2 Double EQ，相等回 -1）；3008 Double >
    # （fxch+fcompp，ja 回 -1）；2f4c 為 ^ 次方。舊表皆誤填 "=" 或 "<>"，
    # 推磚稽核同類掃描修正。1436/144a 為 Long 轉換輔助，語意未定案保留。
    0x3190: "=", 0x3199: "<>", 0x349D: "=", 0x34C4: "=",
    0x2FE2: "=", 0x3118: "&", 0x3008: ">",
    0x2F4C: "^",  # 1436 Long->Int 檢查、144a Long->Double 皆轉換非運算（稽核修正）
    # 比較家族（第五輪 E；handler 證據見 TOKEN_SEMANTICS 描述）
    0x2ED8: "<", 0x2EE4: "<", 0x2EF0: ">=", 0x2EFC: ">",
    # 時鐘座標稽核（handler 分派表定案）：Variant -/*/+/> 與 Long 整除/And
    0x3408: "-", 0x33FE: "*", 0x343F: "+", 0x34E9: ">",
    0x2D14: "\\", 0x2E7F: "And",
    0x2F0B: "=", 0x2F1B: "<>", 0x2FF5: "<>", 0x301B: ">=",
    0x3041: "<", 0x315A: "=", 0x34C1: "<>", 0x34CB: "<=",
})
# 型別轉換/標記：運算式不變（handler 證據見 report；推測者不改值）
# Rattler 稽核：1652=Rnd 無參 push（call 48f9 thunk）、1658=Rnd(arg)
# （fstp Single arg 後 call 48f9）、2df7=Sgn（pop/cdq/neg/adc dx,dx），
# 舊列 IDENTITY 致 Rnd 呈 1#/?、Sgn 消失，改在 simulate_stack_v5 處理。
IDENTITY_TOKENS = {0x13FE, 0x140E, 0x1513, 0x1523, 0x151B, 0x152B,
                   0x3753, 0x47D6, 0x1436, 0x144A, 0x142B,
                   0x1490, 0x14A4, 0x417E, 0x2B7D,
                   0x2B83, 0x2B86, 0x3960, 0x4155, 0x411D, 0x3B9D,
                   0x146E, 0x1420, 0x1485, 0x1571, 0x1579}
DOUBLE_SMALL = {0x2BA1: "0#", 0x2BAA: "1#", 0x2BB3: "2#", 0x2BC0: "3#",
                0x2BC5: "4#", 0x2BC7: "4#", 0x2BCC: "5#", 0x2BCE: "5#",
                0x2BD5: "6#"}
FN1_TOKENS = {0x46CB: "Chr$", 0x4734: "Len", 0x473C: "Str$",
              0x228B: "QBColor", 0x2A7A: "EOF", 0x2FAA: "Abs",
              0x2F93: "Sqr", 0x3B58: "Dir$",
              # 46f7 Len(Variant)、2d22 Abs(Integer)（Rattler 稽核）
              0x46F7: "Len", 0x2D22: "Abs", 0x2DF7: "Sgn",
              0x46C5: "Asc", 0x2A98: "LOF",
              # 時鐘座標稽核：Sin/Cos 舊列 IDENTITY，偽 Basic 遺失函式，
              # Line 座標誤呈 ((-10)*(pi2-s))。handler fsin/fcos 定案。
              0x2F59: "Sin", 0x2F65: "Cos"}
# 無參數函式（第五輪 C：handler thunk + 上下文，名稱推測見 pseudo2/report.md）
# 3b28 Timer（Randomize Timer / start=Timer）、3af4 Command$（filename=/與""比較）、
# 3b3a CurDir$（cDir/OrigDir/firstdir/Dir1.Path=）、3b52 Dir$() 無參數續找
# （3b58 Dir$(arg) 為 FN1，thunk id4f/50 相鄰變體）
FN0_TOKENS = {0x3B28: "Timer", 0x3AF4: "Command$",
              0x3B3A: "CurDir$", 0x3B52: "Dir$"}
# 字串函式 2 參數（序列 s, n, 13fe, fn；46df 為 InStr(s, sub)）
FN2_TOKENS = {0x46F1: "Left$", 0x475E: "Right$", 0x4742: "Left$?",
              0x474A: "Right$?", 0x46DF: "InStr"}
LOAD_EXTRA = {0x2833, 0x288A, 0x2836, 0x232C, 0x240A, 0x37EC, 0x27E8,
              0x2763, 0x27AA, 0x28C7, 0x2812, 0x2791, 0x24F1, 0x2699,
              0x2788, 0x279A,  # LOAD_UDT_ADDR(_B)：push UDT 變數本身，
              # 後接 432e 欄位讀 / 43f1 欄位存（堆疊 [值, 目標]）
              # 第五輪 E：chain/解參照 load 入口（operand=slot）
              0x23C1, 0x27F2, 0x27F5, 0x2394, 0x23EF, 0x2423, 0x2461,
              0x24B1, 0x24E0, 0x2797, 0x2821, 0x2874, 0x2887, 0x28B1}
# 渲染端 store 集合（不併 STORE_TOKENS，slot 口徑不變）
STORE_EXTRA = {0x251E, 0x25F4, 0x251B, 0x2630, 0x261F, 0x2578, 0x25AC,
               0x272E, 0x2766, 0x28C4, 0x28EE, 0x2686, 0x26D4, 0x264A,
               0x265A}
END_SELECT_TOKENS = {0x0B76, 0x0B82, 0x0B58, 0x0B5B, 0x0B4C, 0x0B4F,
                     0x0B85}
CASE_BRANCH_TOKENS = {0x0B33, 0x0B3D, 0x0B13, 0x0B1F}
CASE_DUP_TOKENS = {0x0AFD, 0x0AF3, 0x0ADC, 0x0AEC}


def _long_lit(insn):
    ops = insn["operands"]
    if len(ops) >= 2:
        v = ops[0] | (ops[1] << 16)
        return str(v - 0x100000000 if v >= 0x80000000 else v)
    return "?"


def simulate_stack_v5(stmt, slot_expr, proc_names=None, prop_expr=None):
    """回傳運算式堆疊（字串清單）。未知 token 不彈不推（保守）。"""
    if prop_expr is None:
        prop_expr = lambda op: f"prop_{op:04x}"
    stack = []
    for insn in stmt:
        tok = insn["token"]
        ops = insn["operands"]
        small = push_small_value(tok)
        if small is not None:
            stack.append(str(small))
        elif tok == 0x3795:
            stack.append("Me")  # 表單自身控制項（圖形敘述首）
        elif tok in DOUBLE_SMALL:
            stack.append(DOUBLE_SMALL[tok])
        elif tok == 0x2C4A and ops:
            v = ops[0]
            stack.append(str(v - 0x10000 if v >= 0x8000 else v))
        elif tok == 0x2C47 and ops:
            stack.append(str(ops[0]))
        elif tok in (0x2C82, 0x2C85):
            stack.append(_long_lit(insn))
        elif tok == 0x2C72 and "double" in insn:
            stack.append(repr(insn["double"]))
        elif tok == 0x2C92 and "string" in insn:
            stack.append('"' + insn["string"].replace('"', '""') + '"')
        elif tok == 0x2C53 and ops:
            stack.append(f"{ops[0] / 10000}@")
        elif tok == 0x162B:
            stack.append("Err")
        elif tok == 0x4AF7:
            stack.append("Error$")  # ERROR_STR_CURRENT（目前 Err 字串）
        elif tok in LOAD_TOKENS and ops:
            stack.append(slot_expr(ops[0]))
        elif tok in LOAD_EXTRA and ops:
            stack.append(slot_expr(ops[0]))
        elif tok in (0x37DD, 0x3834) and ops:
            stack.append(slot_expr(ops[0]))
        elif tok in (0x0118, 0x077A, 0x00E6, 0x0294, 0x075A,
                     0x0544, 0x00D2, 0x0518, 0x0530, 0x0613, 0x0616,
                     0x062A, 0x0739) and len(ops) >= 2:
            # operand[0]=維度數：2D 陣列須彈兩個索引（舊版只彈一個，
            # xTrail(iw, iTrailT(iw)) 誤呈 xTrail(iTrailT(iw)) 並污染
            # 後續呼叫引數順序，Rattler 稽核）
            arr = slot_expr(ops[1])
            ndim = ops[0] if 1 <= ops[0] <= 4 else 1
            idxs = [stack.pop() if stack else "?" for _ in range(ndim)]
            idxs.reverse()
            stack.append(f"{arr}({', '.join(idxs)})")
        elif tok == 0x1652:
            stack.append("Rnd")  # Rnd 無參（handler call 48f9 thunk）
        elif tok == 0x1658:
            arg = stack.pop() if stack else "1#"
            stack.append("Rnd" if arg in ("1#", "1") else f"Rnd({arg})")
        elif tok in (0x432E, 0x43D7, 0x434D, 0x43AE, 0x4679) and ops:
            base = stack.pop() if stack else "?"
            stack.append(f"{base}.field_{ops[0]:x}")
        elif tok in (0x38DE, 0x385F) and ops:
            ctl = stack.pop() if stack else "?"
            # 38de 寫入序列堆疊 [值,1,ctl]；385f 讀取 [ctl]
            stack.append(f"{ctl}.{prop_expr(ops[0])}")
        elif tok == 0x38E5 and len(ops) >= 2:
            # 控制項陣列：堆疊 [index]，operand[1]=控制項描述子
            # （rodent uSize(i).checked；舊版誤呈 i.prop_0536.checked）
            idx = stack.pop() if stack else "?"
            stack.append(f"{slot_expr(ops[1])}({idx})")
        elif tok == 0x3935 and len(ops) >= 2:
            # 跨表單控制項陣列：堆疊 [index, form]，operand[1]=子控制項描述子
            ctl = stack.pop() if stack else "?"
            idx = stack.pop() if stack else "?"
            stack.append(f"{ctl}.{slot_expr(ops[1])}({idx})")
        elif tok == 0x393C and len(ops) >= 2:
            ctl = stack.pop() if stack else "?"
            idx = stack.pop() if stack else "?"
            stack.append(f"{ctl}.{prop_expr(ops[1])}({idx})")
        elif tok == 0x37D2 and ops:
            # 限定控制項：37dd[Form1 desc] 37d2[field symoff] = Form1.field；
            # 舊版把 field 另推一格，呼叫引數靠 nargs 截斷才偶然對齊，
            # BitBlt/Line 則多一格錯位（Rattler 稽核）
            base = stack.pop() if stack else "?"
            stack.append(f"{base}.{prop_expr(ops[0])}")
        elif tok == 0x0BA3 and ops:
            # runtime 函數回傳槽配置（operand=回傳 bytes，0=敘述/2=函數）；
            # 哨兵供 0cd5 消費，不可呈現為運算元（舊版呈比較式）
            stack.append("\x00RTRET")
        elif tok == 0x0CD5 and ops:
            # runtime 函數呼叫：operand=[nargs, 遮罩]，handler 以
            # mask & 0xfff 為函數 id（高 nibble 為回傳型別）、lcall
            # runtime；引數在堆疊、回傳槽指標在其下。id 對照由
            # 11 樣本上下文定案（Rattler 稽核）：1 Beep、2 DoEvents、
            # 3 InputBox、4 LoadPicture、5 MsgBox 函數、6 MsgBox
            # 敘述、8 SendKeys；未知 id 誠實呈 RuntimeFn_<id>。
            nargs = ops[0]
            fid = ops[1] & 0xFFF if len(ops) >= 2 else 0
            fname = {1: "Beep", 2: "DoEvents", 3: "InputBox",
                     4: "LoadPicture", 5: "MsgBox", 6: "MsgBox",
                     8: "SendKeys"}.get(fid, f"RuntimeFn_{fid}")
            args = stack[-nargs:] if nargs and len(stack) >= nargs else []
            if nargs and len(stack) >= nargs:
                del stack[-nargs:]
            if stack and stack[-1] == "\x00RTRET":
                stack.pop()
            stack.append(f"{fname}({', '.join(args)})")
        elif tok in BINOPS_V5:
            b = stack.pop() if stack else "?"
            a = stack.pop() if stack else "?"
            stack.append(f"({a} {BINOPS_V5[tok]} {b})")
        elif tok in (0x2CED, 0x2F81, 0x2FA1, 0x3526):
            a = stack.pop() if stack else "?"
            stack.append(f"(-{a})")
        elif tok in (0x2DA6, 0x2E6A):
            a = stack.pop() if stack else "?"
            stack.append(f"(Not {a})")
        elif tok in FN2_TOKENS:
            b = stack.pop() if stack else "?"
            a = stack.pop() if stack else "?"
            stack.append(f"{FN2_TOKENS[tok]}({a}, {b})")
        elif tok in FN0_TOKENS:
            stack.append(FN0_TOKENS[tok])
        elif tok in (0x2188, 0x21EC):
            # Me.TextHeight(s)/TextWidth(s)：堆疊 [ctl, s]，ctl 為圖形框 Me
            a = stack.pop() if stack else "?"
            ctl = stack.pop() if stack else "Me"
            fn = "TextHeight" if tok == 0x2188 else "TextWidth"
            stack.append(f"{ctl}.{fn}({a})")
        elif tok in FN1_TOKENS:
            a = stack.pop() if stack else "?"
            stack.append(f"{FN1_TOKENS[tok]}({a})")
        elif tok in (0x3D76, 0x3D79) and len(ops) >= 2 \
                and proc_names is not None:
            nargs, desc = ops
            cname, _ = proc_names.get(desc, (f"proc_desc{desc}", None))
            args = stack[-nargs:] if nargs and len(stack) >= nargs else []
            if nargs and len(stack) >= nargs:
                del stack[-nargs:]
            stack.append(f"{cname}({', '.join(args)})")
        elif tok in (0x3D49, 0x3D43, 0x3D3A, 0x3D3D) and len(ops) >= 2:
            nargs, slot = ops
            args = stack[-nargs:] if nargs and len(stack) >= nargs else []
            if nargs and len(stack) >= nargs:
                del stack[-nargs:]
            stack.append(f"{slot_expr(slot)}({', '.join(args)})")
        elif tok == 0x3D55 and ops:
            stack.append(f"{slot_expr(ops[0])}()")
        elif tok in IDENTITY_TOKENS:
            pass
    return [s for s in stack if s != "\x00RTRET"]


def _array_desc_name(mod, slot):
    """陣列描述子（type 0xc8 全域 / 0xc9）名稱：記錄在 area+slot，
    symoff 相對 symbase 通式。slot 已命名者直接回傳；解析不到回 None。"""
    name = mod.slot_name(slot)
    if name:
        return name
    area, base = area_symbase_formula(mod.blob)
    if area is None:
        return None
    off = area + slot
    if off + 6 > len(mod.blob) or mod.blob[off + 5] not in (0xC8, 0xC9):
        return None
    symoff = struct.unpack_from("<H", mod.blob, off)[0]
    cache = getattr(mod, "_symrec_cache", None)
    if cache is None:
        cache = symbol_records(mod)
        mod._symrec_cache = cache
    return cache.get(base + symoff)


def _array_desc_typecode(mod, slot):
    """陣列描述子記錄 byte4 = 元素型別碼（與 372b operand[0] 全數一致：
    1=Integer/2=Long/3=Single/5=Currency/6=String，0=UDT）。"""
    area, _base = area_symbase_formula(mod.blob)
    if area is None:
        return None
    off = area + slot
    if off + 6 > len(mod.blob) or mod.blob[off + 5] not in (0xC8, 0xC9):
        return None
    return mod.blob[off + 4]


# ---------------------------------------------------------------------------
# 4. 單敘述渲染 v5（結構標頭由 pseudo_basic_proc_v5 處理）
# ---------------------------------------------------------------------------
def render_statement_v5(mod, stmt, stack, proc_names, scalar_values,
                        slot_expr, proc=None):
    if not stmt:
        return "", True
    toks = [i["token"] for i in stmt]

    def target(label):
        if proc is not None and isinstance(label, int):
            return f"@{proc['code_start'] + label - 4:04x}"
        return f"標籤 {label}"

    # Const / Dim
    if toks[0] in (0x3747, 0x374A):
        for insn in stmt:
            if insn["token"] in STORE_TOKENS and insn["operands"]:
                slot = insn["operands"][0]
                val = scalar_values.get(slot, stack[-1] if stack else "?")
                return f"Const {slot_expr(slot)} = {val}", True
    # Dim：敘述以跳過宣告的 Branch 開頭（18ea/18e4/18e7），其後可有多個
    # 純量/陣列宣告，須全部渲染（舊版只呈第一個且被 proc 層誤標 Else）。
    # 0808 DIM_ARRAY_DESC[dims,slot]（dims=2 有上界、0 動態）；
    # 0805 DECL_ARRAY[2*維度,slot]（全域陣列，上界在堆疊）。
    # 型別碼取 372b operand[0]，無 372b 時取描述子記錄 byte4。
    # 372b+3742 型 Dim（Filer）宣告 token 不在首位，須掃全敘述
    if any(t in DECL_TOKENS or t in (0x07DF, 0x0805, 0x0808)
           for t in toks):
        decls = []
        for pos, insn in enumerate(stmt):
            if insn["token"] in DECL_TOKENS and insn["operands"]:
                slot = insn["operands"][0]
                typ = DECL_TYPES.get(insn["token"], "Static/Currency")
                _typed = next((i for i in stmt if i["token"] == 0x372B
                               and i["operands"]), None)
                if _typed is not None and insn["token"] == 0x3742:
                    typ = ARG_TYPES.get(_typed["operands"][0], typ)
                decls.append(f"Dim {slot_expr(slot)} As {typ}")
            elif insn["token"] in (0x0805, 0x0808) \
                    and len(insn["operands"]) >= 2:
                dims, slot = insn["operands"][0], insn["operands"][1]
                name = _array_desc_name(mod, slot) or slot_expr(slot)
                ndim = dims // 2 if insn["token"] == 0x0805 else \
                    (1 if dims == 2 else 0)
                _pre = simulate_stack_v5(stmt[:pos], slot_expr, proc_names)
                bounds = _pre[-ndim:] if ndim and len(_pre) >= ndim else []
                typed = next((i for i in stmt if i["token"] == 0x372B
                              and i["operands"]), None)
                udt = next((i for i in stmt if i["token"] == 0x3728
                            and i["operands"]), None)
                if typed is not None:
                    typ = ARG_TYPES.get(typed["operands"][0],
                                        f"型別碼{typed['operands'][0]}")
                elif udt is not None:
                    typ = f"UDT碼{udt['operands'][0]}（型別名未定）"
                else:
                    code = _array_desc_typecode(mod, slot)
                    typ = ARG_TYPES.get(code, "UDT（型別名未定）") \
                        if code else "UDT（型別名未定）"
                decls.append(f"Dim {name}({', '.join(bounds)}) As {typ}")
        if decls:
            return ": ".join(decls), True
    for insn in stmt:
        if insn["token"] == 0x372B and len(insn["operands"]) >= 2:
            ref = next((i for i in stmt if i["token"] in (0x4327, 0x4325)
                        and i["operands"]), None)
            if ref is not None:
                return f"Dim {slot_expr(ref['operands'][0])}({insn['operands'][1]})", True
    if toks[0] in (0x3728, 0x372B):
        return f"Dim (型別碼={stmt[0]['operands']})", False
    if toks[0] == 0x3721:
        return "' Declare 記錄（見 Declare 清單）", True
    if toks[0] in (0x3F82, 0x3F7F):
        return "' PROCENTRY 參數描述子", True
    if toks[0] == 0x3705:
        return "' PROCINIT 模組初始化標記", True
    # End / Randomize / Resume（handler 證據見 pseudo2/report.md，名稱推測）
    if 0x1337 in toks:
        return "End ' 1337 清理跳轉（推測）", True
    if 0x46B4 in toks:  # Randomize seed：seed 在堆疊（Timer/運算式）
        return (f"Randomize {stack[-1]} ' thunk id1b（推測）",
                bool(stack))
    if 0x46AE in toks:  # Randomize 無參數
        return "Randomize ' thunk id1a（推測）", True
    if 0x4A8F in toks:  # Resume Next（di=sp 堆疊回復路徑）
        return "Resume Next ' 4a8f（推測）", True
    if 0x4A76 in toks:  # Resume [label]；operand=-1 為 plain Resume，
        # 無 active error 時 handler 以錯誤碼 0x14=20 報錯（Resume without error）
        insn = next(i for i in stmt if i["token"] == 0x4A76)
        op = insn["operands"][0] if insn["operands"] else 0xFFFF
        if op == 0xFFFF:
            return "Resume ' 4a76 operand=-1（推測）", True
        return f"Resume {target(op)} ' 4a76（推測）", True
    if any(t in END_SELECT_TOKENS for t in toks):
        # End Select 清理（0b76/0b82 kind25；0b58/0b5b Double fcompp；
        # 0b4c/0b4f Variant；0b85 Long/String add sp,4；皆推測命名）。
        # 含 Branch 者為 Select dispatch/Case 入口段（真 End Select
        # 由 proc 層 end_select 覆寫），舊版誤呈 End Select 在 Case 前。
        _br = next((i for i in stmt if i["token"] in BRANCH_TOKENS
                    and i["operands"]), None)
        if _br is not None:
            return (f"' Select dispatch 清理/Case 入口"
                    f"（Branch {target(_br['operands'][0])}，"
                    f"非 End Select 本體）"), True
        return "End Select", True
    if 0x196B in toks:  # GOSUB：push si、mov si,operand 標籤
        insn = next(i for i in stmt if i["token"] == 0x196B)
        op = insn["operands"][0] if insn["operands"] else "?"
        return f"GoSub {target(op)}", True
    if 0x1987 in toks:  # RETURN_GOSUB：pop 錯誤框/si
        return "Return", True
    if 0x4A95 in toks:  # ERROR_CLEAR：錯誤框清理（VB1 Err=0，推測）
        return "Err = 0 ' 4a95 錯誤清理（推測）", True
    if set(toks) <= {0x4325, 0x4327, 0x4329, 0x3723}:
        ops = [i["operands"] for i in stmt if i["operands"]]
        return f"' 陣列描述子引用 {ops}（Dim 陣列宣告段）", True

    # 圖形敘述：Line / Circle（座標框 handler + 序列證據）
    if 0x1C78 in toks:
        ctl = stack[0] if stack else "?"
        args = stack[1:] if len(stack) > 1 else []
        return f"{ctl}.Circle ({', '.join(args)})", bool(args)
    if 0x1F30 in toks or 0x1F2A in toks:
        end = next(i for i in stmt if i["token"] in (0x1F30, 0x1F2A))
        flag = end["operands"][0] if end["operands"] else 0
        ctl = stack[0] if stack else "?"
        coords = stack[1:5] if len(stack) >= 5 else stack[1:]
        rest = stack[5:] if len(stack) > 5 else []
        suffix = {0: "", 1: ", , B", 2: ", , BF"}.get(flag, f", , flag{flag}")
        if len(coords) == 4:
            # 座標 token 矩陣：1b82/1b96 第一座標 Step、1bd3/1bb9 第二座標 Step
            p1 = (f"Step({coords[0]}, {coords[1]})"
                  if any(t in toks for t in (0x1B82, 0x1B96))
                  else f"({coords[0]}, {coords[1]})")
            p2 = (f"Step({coords[2]}, {coords[3]})"
                  if any(t in toks for t in (0x1BD3, 0x1BB9))
                  else f"({coords[2]}, {coords[3]})")
            return (f"{ctl}.Line {p1}-{p2}"
                    f"{', ' + rest[0] if rest else ''}{suffix}"), True
        return f"{ctl}.Line ({', '.join(stack[1:])}){suffix} ' 座標未全還原", bool(stack)
    if 0x22D5 in toks:
        ctl = stack[0] if stack else "?"
        return f"{ctl}.Refresh ' 圖形更新（推測）", bool(stack)
    # Print（物件）：3ca4/3bd2 項目 + 3cad 尾；3cc7 分號尾
    if 0x3CAD in toks or 0x3CC7 in toks:
        semi = ";" if 0x3CC7 in toks and 0x3CAD not in toks else ""
        if 0x2B74 in toks:  # 檔案敘述段
            return f"Close/Input# 段 {stack} ' 檔案敘述（推測）", bool(stack)
        ctl = stack[0] if len(stack) > 1 else None
        items = stack[1:] if ctl else stack
        if ctl and items:
            return f"{ctl}.Print {', '.join(items)}{semi} ' Print（推測）", True
        if items:
            return f"Print {', '.join(items)}{semi} ' Print（推測）", True
        return "' Print 敘述尾（推測）", True
    # 檔案：Open / Print# / Input#
    if 0x2B54 in toks:
        insn = next(i for i in stmt if i["token"] == 0x2B54)
        mode = insn["operands"][0] if insn["operands"] else "?"
        return f"Open {stack[0] if stack else '?'} For mode{mode} As #{stack[1] if len(stack)>1 else '?'} ' Open（推測）", bool(stack)
    if 0x2AEB in toks:
        return f"Print #1, {stack[-1] if stack else '?'} ' Print#（推測）", bool(stack)
    if 0x2B74 in toks and (0x3C27 in toks or 0x3C6E in toks):
        return f"Input #1, {stack[-1] if stack else '?'} ' Input#（推測）", bool(stack)

    # 控制項方法：3802 [n-1, 方法碼]；379e kind24；3977
    for insn in stmt:
        if insn["token"] == 0x3802 and len(insn["operands"]) >= 2:
            n, method = insn["operands"]
            ctl = stack[0] if stack else "?"
            args = stack[1:1 + n] if n else []
            name = {8: "Refresh", 30: "Show", 42: "Move"}.get(
                method, f"Method_{method}")
            note = "" if method in (8, 30, 42) else " ' 方法碼推測"
            return f"{ctl}.{name}({', '.join(args)}){note}", True
        if insn["token"] == 0x379E:
            ctl = stack[-1] if stack else "?"
            return f"{ctl}.Show/SetFocus ' 方法 kind24（推測）", bool(stack)
        # 3977 是 Declare 控制項引數框標記（37dd/37d2 後、3960 前），
        # 不是方法呼叫；舊版在此提前回傳，吞掉 FldDraw/FldGet 賦值
        # 與引數（Rattler 稽核），故不處理、交給呼叫/賦值渲染。
    # 屬性寫入（限定）：value, 1, ctl, 38de[prop]
    for insn in stmt:
        if insn["token"] == 0x38DE and insn["operands"]:
            # stack 模擬已把 ctl 彈出並推入 ctl.prop；值在 stack[0]
            lhs = stack[-1] if stack else (mod.prop_name(insn['operands'][0]) or f"prop_{insn['operands'][0]:04x}")
            rhs = stack[0] if len(stack) >= 2 else "?"
            return f"{lhs} = {rhs}", len(stack) >= 2
        if insn["token"] == 0x388A and insn["operands"]:
            rhs = stack[-1] if stack else "?"
            return f"{slot_expr(insn['operands'][0])} = {rhs}", bool(stack)
    # Declare 呼叫序列不可在此提前回傳：呼叫後常接 STORE（函數回傳
    # 賦值，如 sizeDef=GetPrivateProfileInt(...)），舊版只呈呼叫、
    # 賦值遺失（Rattler 稽核）。交給下方賦值/呼叫渲染。
    # UDT 欄位賦值：堆疊 [值, 目標]（目標在上）
    for insn in stmt:
        if insn["token"] in (0x43F1, 0x440D, 0x4470, 0x4692, 0x4585) \
                and insn["operands"]:
            if len(stack) >= 2:
                return f"{stack[-1]}.field_{insn['operands'][0]:x} = {stack[-2]}", True
            return f"?.field_{insn['operands'][0]:x} = ?", False
    # 陣列元素賦值：堆疊 [值, 索引...]，operand[0]=維度數；
    # 01cf 為 2D 陣列位址存入（xTrail(iw, 2) = x，舊版左值遺失）
    for insn in stmt:
        if insn["token"] in (0x015F, 0x01BB, 0x035A, 0x059E, 0x0572,
                             0x058A, 0x0674, 0x0677, 0x068B, 0x014B,
                             0x01CF) \
                and len(insn["operands"]) >= 2:
            arr = slot_expr(insn["operands"][1])
            ndim = insn["operands"][0] \
                if 1 <= insn["operands"][0] <= 4 else 1
            if len(stack) >= ndim + 1:
                idxs = stack[-ndim:]
                return (f"{arr}({', '.join(idxs)}) = "
                        f"{stack[-ndim - 1]}"), True
            return f"{arr}(?) = ?", False
    # 一般賦值（STORE_EXTRA 為 chain/解參照 store，不併入全域
    # STORE_TOKENS 以免改變 slot 覆蓋率口徑）
    for insn in stmt:
        if insn["token"] == 0x1634:  # STORE_ERR：pop 存 ss:2518
            return f"Err = {stack[-1] if stack else '?'}", bool(stack)
        if insn["token"] in STORE_TOKENS | STORE_EXTRA \
                and insn["operands"]:
            slot = insn["operands"][0]
            rhs = stack[-1] if stack else "?"
            return f"{slot_expr(slot)} = {rhs}", bool(stack)
    # 呼叫
    for insn in stmt:
        if insn["token"] in (0x3D76, 0x3D79) and len(insn["operands"]) >= 2:
            if stack:
                return stack[-1], True
            nargs, desc = insn["operands"]
            cname, _ = proc_names.get(desc, (f"proc_desc{desc}", None))
            return f"{cname}()", True
        if insn["token"] in (0x3D49, 0x3D43, 0x3D3A, 0x3D3D) \
                and len(insn["operands"]) >= 2:
            return stack[-1] if stack else "?", bool(stack)
        if insn["token"] == 0x3D55 and insn["operands"]:
            return stack[-1] if stack else "?", bool(stack)
    # 控制流程（結構標頭在 proc 層覆寫，此處為 fallback）
    for insn in stmt:
        tok = insn["token"]
        if tok in IF_TOKENS:
            cond = stack[-1] if stack else "?"
            label = insn["operands"][0] if insn["operands"] else "?"
            kind = ("While" if tok in WHILE_TOKENS else
                    "Do While" if tok in DO_WHILE_TOKENS else
                    "ElseIf" if tok in ELSEIF_TOKENS else "If")
            return f"{kind} {cond} Then ... ' 假跳至 {target(label)}", bool(stack)
        if tok in CASE_DUP_TOKENS:
            expr = stack[-1] if stack else "?"
            return f"Select Case {expr}", bool(stack)
        if tok in CASE_BRANCH_TOKENS and len(insn["operands"]) >= 2:
            return (f"Case ... ' 下一 Case {target(insn['operands'][0])} "
                    f"本體 {target(insn['operands'][1])}"), True
        if tok in BRANCH_TOKENS:
            label = insn["operands"][0] if insn["operands"] else "?"
            return f"GoTo {target(label)}", True
        if tok in (0x16C9, 0x16DD, 0x171C):
            # 堆疊 [變數位址, 起值, 終值(, 步進)]；舊版把變數也當起值
            # 呈「For var@-22 = i To 0 To 3」（Rattler 稽核）
            _v = insn["operands"][0] if insn["operands"] else None
            var = slot_expr(_v) if _v is not None and mod.slot_name(_v) \
                else (f"var@-{0x10000 - _v}" if _v is not None
                      and _v >= 0x8000 else "?")
            args = list(stack)
            if args and mod.slot_name(_v) is None:
                var = args.pop(0)
            elif args:
                args.pop(0)
            if len(args) >= 3:
                return (f"For {var} = {args[0]} To {args[1]} "
                        f"Step {args[2]}"), True
            if len(args) == 2:
                return f"For {var} = {args[0]} To {args[1]}", True
            return f"For {var} = ... ' 迴圈初始化", bool(args)
        if tok in (0x179D, 0x17CF, 0x1831, 0x1834, 0x179A, 0x17CC):
            label = insn["operands"][1] if len(insn["operands"]) >= 2 else "?"
            return f"Next ' 本體跳回 {target(label)}", True
        if tok == 0x3FD6:
            return "Return/Exit", True
        if tok in (0x135E, 0x135B):
            return "' ENDPROC", True
        if tok in (0x18F9, 0x187A) and insn["operands"]:
            # Exit 種類由 proc 層依跳躍目標判定（Sub/Function/For/Do），
            # 此處 fallback 不可一律宣稱 Exit Do（Rattler 稽核）
            return f"Exit ' 跳至 {target(insn['operands'][0])}", True
        if tok == 0x4AE8:
            op = insn["operands"][0] if insn["operands"] else None
            if op == 0xFFFE:
                return "On Error Resume Next ' 推測", True
            if op == 0xFFFF:
                return "On Error GoTo 0 ' 推測", True
            return f"On Error GoTo {target(op)} ' 推測", True
        if tok == 0x2AA4:
            return "DoEvents", True
        if tok == 0x2A5C:
            return "Do", True
        if tok == 0x0B76:
            return "End Select", True
        if tok == 0x0B79:
            return "Case Else", True
    if toks == [0x2A5F]:
        return "' End If/Else 標記（kind35）", True
    if toks == [0x2A5C]:
        return "Do", True
    if stack and all(token_semantics(t)[0] for t in toks):
        return stack[-1], True
    parts = []
    for insn in stmt:
        mn = insn["mnemonic"] or f"tok_{insn['token']:04x}"
        ops = ",".join(str(o) for o in insn["operands"])
        parts.append(f"{mn}({ops})" if ops else mn)
    return "' 未還原: " + " ".join(parts), False


# ---------------------------------------------------------------------------
# 5. 程序層結構還原：Select/Case Else、If/ElseIf/Else、Do/While/Loop/Wend、
#    For/Next、Exit For/Do、GoTo 標籤行、縮排。
# ---------------------------------------------------------------------------
def _split_v5(insns):
    bos = BOS_TOKENS | BOS_TOKENS_V5_B
    stmts, cur, off, colon = [], [], None, False
    for insn in insns:
        tok = insn["token"]
        if tok in bos or tok == 0x365E:
            if cur:
                stmts.append({"off": off, "insns": cur, "colon": colon})
            cur, off, colon = [], insn["off"], tok == 0x365E
            continue
        if off is None:
            off = insn["off"]
        cur.append(insn)
    if cur:
        stmts.append({"off": off, "insns": cur, "colon": colon})
    return stmts


# --- 第九輪 VB1 Strict-A 口徑（work_v9/vb1tighten/report.md §4.1）---
# 寬鬆口徑（舊）保留：註解/推測/placeholder/Return-Exit 歧義皆計
# restored。Strict-A 比照 VB2/VB3 Tier A：上述降級不計；身分名
# （field_/prop_/slot_）操作證實、真名不在 exe，計 restored 僅追蹤。
# 可執行分母排除註解標記+Return/Exit epilogue，與 VB2/VB3
# meaningful 分母對齊。口徑變嚴非退步，三口徑並列。
VB1_STRICT_FLAGS = ("comment_only", "explicit_guess", "placeholder_qmark",
                    "placeholder_ellipsis", "placeholder_type_unknown",
                    "placeholder_mode", "placeholder_method",
                    "placeholder_runtime_fn", "placeholder_ambiguous",
                    "unquoted_const_string", "bare_literal",
                    "return_exit_ambiguity", "bare_exit_fallback")


def _vb1_strip_strings(text):
    out, i = [], 0
    while i < len(text):
        if text[i] == '"':
            i += 1
            while i < len(text):
                if text[i] == '"':
                    if i + 1 < len(text) and text[i + 1] == '"':
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            out.append('""')
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def classify_vb1_strict(text):
    """回傳旗標集合。text = 偽 Basic 敘述文字（不含尾端 ' @hex）。
    先剝字串字面再切 code/comment，字串內 ?/.../推測不誤判。"""
    stripped = _vb1_strip_strings(text)
    if "'" in stripped:
        code, comment = stripped.split("'", 1)
        code, comment = code.rstrip(), comment.strip()
    else:
        code, comment = stripped.rstrip(), ""
    flags = set()
    body = code.strip()
    if body.startswith(":"):
        flags.add("colon_prefix")
        body_nocolon = body[1:].strip()
    else:
        body_nocolon = body
    if not body_nocolon:
        flags.add("comment_only")
    if "推測" in comment or "推測" in body:
        flags.add("explicit_guess")
    m = re.match(r"Const\s+\S+\s*=\s*(.+)$", body_nocolon)
    unquoted_const = bool(m and not re.fullmatch(
        r'-?\d+(\.\d+)?#?|""|&H[0-9a-fA-F]+|-?\d+(\.\d+)?[Ee][+-]?\d+',
        m.group(1).strip()))
    if unquoted_const:
        flags.add("unquoted_const_string")
    if not unquoted_const and (
            re.search(r"(?<![\w$])\?(?![\w])", body)
            or re.search(r"[A-Za-z_$][\w$]*\?\(", body)
            or re.search(r"\?\.", body)):
        flags.add("placeholder_qmark")
    if "..." in body:
        flags.add("placeholder_ellipsis")
    if re.search(r"As Static/Currency|UDT（型別名未定）|UDT碼\d+|型別碼\d*",
                 body):
        flags.add("placeholder_type_unknown")
    for seg in re.split(r": (?=Dim )", body_nocolon):
        if seg.startswith("Dim ") and " As " not in seg:
            flags.add("placeholder_type_unknown")
    if re.search(r"\bFor mode\d+\b", body):
        flags.add("placeholder_mode")
    if re.search(r"\bMethod_\d+\b", body):
        flags.add("placeholder_method")
    if re.search(r"\bRuntimeFn_\d+\b", body):
        flags.add("placeholder_runtime_fn")
    if re.search(r"Show/SetFocus|Close/Input#|flag\d+|座標未全還原", body):
        flags.add("placeholder_ambiguous")
    if re.fullmatch(r'-?\d+(\.\d+)?#?|""', body_nocolon):
        flags.add("bare_literal")
    if body_nocolon == "Return/Exit":
        flags.add("return_exit_ambiguity")
    if re.search(r"(^|\bThen )Exit\s*$", body_nocolon) and \
            "跳至" in comment:
        flags.add("bare_exit_fallback")
    if re.search(r"\b(?:prop|field|slot)_[0-9a-fA-F]+\b|\bvar@-\d+"
                 r"|\bproc_desc\d+\b|\bdesc_[0-9a-fA-F]+\b", body):
        flags.add("identity_name")
    if re.search(r"\bGoTo @[0-9a-fA-F]+", body):
        flags.add("goto_at")
    if re.search(r"\bExit (?:Sub|Function|For|Do|While)\b", body):
        flags.add("exit_inferred_unmarked")
    if "未還原" in text:
        flags.add("partial_marker")
    return flags


def pseudo_basic_proc_v5(mod, proc, insns, proc_names, scalar_values):
    name, _src = proc_names.get(proc["desc"], (None, None)) \
        if proc["desc"] is not None else (None, None)
    entry = proc.get("entry", {})
    if proc["is_init"]:
        header = f"' === 模組初始化（{mod.name or 'GLB'}） ==="
    else:
        kind = "Function" if entry.get("is_function") else "Sub"
        params = [mod.slot_name(p["slot"]) or f"slot_{p['slot']:04x}"
                  for p in entry.get("params", [])]
        header = (f"{kind} {name or 'proc_' + str(proc['desc'])}"
                  f"({', '.join(params)})  ' desc={proc['desc']}")
    lines = [header]
    stats = {"statements": 0, "restored": 0, "partial": 0,
             "restored_strict": 0, "statements_exec": 0,
             "restored_strict_exec": 0, "identity_name_stmts": 0,
             "unknown_tokens": 0, "structured": 0,
             "select_groups": 0, "case_clauses": 0, "case_else": 0,
             "do_loops": 0, "while_loops": 0, "exit_for": 0,
             "exit_do": 0, "goto_labels": 0, "else_clauses": 0}

    def slot_expr(slot):
        return mod.slot_name(slot) or f"slot_{slot:04x}"

    def prop_expr(operand):
        return mod.prop_name(operand) or f"prop_{operand:04x}"

    stmts = _split_v5(insns)
    cs = proc["code_start"]

    def tgt_off(label):
        return cs + label - 4

    def stmt_at(off):
        """目標 offset -> 敘述索引。標籤目標常等於目標敘述的 BOS
        offset 或落在敘述內（Else 本體首 token）；舊版以 insn offset
        判定包含，BOS 目標會誤落到下一敘述，Else 本體因此漏標。"""
        idx = 0
        for i, s in enumerate(stmts):
            if s["off"] is not None and s["off"] <= off:
                idx = i
            elif s["off"] is not None and s["off"] > off:
                break
        # 目標為 BOS 本身時與敘述首 token 差 2 bytes（BOS32 不切分）
        if idx + 1 < len(stmts) and stmts[idx + 1]["off"] is not None \
                and 0 < stmts[idx + 1]["off"] - off <= 4:
            idx += 1
        return idx if stmts and stmts[0]["off"] is not None \
            and off >= stmts[0]["off"] - 4 else 0

    # 預先分類
    for s in stmts:
        s["toks"] = [i["token"] for i in s["insns"]]
        s["stack"] = simulate_stack_v5(s["insns"], slot_expr, proc_names, prop_expr)
        s["unknown"] = sum(1 for t in s["toks"]
                           if token_semantics(t)[0] is None)
    # Select 歸組：0afd 頭 -> Case 標頭（18ed[end]+...0b33）-> End（18ed+0b76）
    select_end = {}      # head idx -> end idx
    case_headers = {}    # header idx -> (values_text, end_idx, is_else)
    end_select = set()
    i = 0
    while i < len(stmts):
        s = stmts[i]
        if any(t in CASE_DUP_TOKENS for t in s["toks"]):
            # 找第一個 Case 標頭與共同 end operand
            j = i + 1
            end_op = None
            headers = []
            while j < len(stmts):
                t = stmts[j]["toks"]
                if t and t[0] in BRANCH_TOKENS and \
                        any(x in CASE_BRANCH_TOKENS for x in t):
                    op = stmts[j]["insns"][0]["operands"][0]
                    if end_op is None:
                        end_op = op
                    if op == end_op:
                        headers.append(j)
                        j += 1
                        continue
                if t and t[0] in BRANCH_TOKENS and \
                        (0x0B79 in t or
                         any(x in END_SELECT_TOKENS for x in t)):
                    op = stmts[j]["insns"][0]["operands"][0]
                    if end_op is None or op == end_op:
                        headers.append(j)
                        if any(x in END_SELECT_TOKENS for x in t):
                            break
                        j += 1
                        continue
                j += 1
                if end_op is not None and j > i + 200:
                    break
            if headers and end_op is not None:
                end_idx = stmt_at(tgt_off(end_op))
                # end 敘述應為含 0b76 者（目標為其 BOS 或 token）
                for k in range(max(0, end_idx - 1), min(len(stmts), end_idx + 2)):
                    if any(x in END_SELECT_TOKENS
                           for x in stmts[k]["toks"]):
                        end_idx = k
                        break
                select_end[i] = end_idx
                end_select.add(end_idx)
                stats["select_groups"] += 1
                for h in headers:
                    if 0x0B79 in stmts[h]["toks"]:
                        case_headers[h] = ("Case Else", end_idx, True)
                        stats["case_else"] += 1
                    elif any(x in END_SELECT_TOKENS
                             for x in stmts[h]["toks"]):
                        continue
                    else:
                        # Case 值：0b33 前的比較運算式段
                        vals = []
                        seg = []
                        for insn in stmts[h]["insns"][1:]:
                            if insn["token"] in CASE_BRANCH_TOKENS:
                                _seg = seg[:-1] if seg and \
                                    seg[-1]["token"] in BINOPS_V5 else seg
                                st = simulate_stack_v5(_seg, slot_expr,
                                                       proc_names, prop_expr)
                                vals.append(st[-1] if st else "?")
                                seg = []
                            elif insn["token"] in (0x2D34, 0x31AB):
                                if insn["token"] == 0x31AB:
                                    st = simulate_stack_v5(seg, slot_expr,
                                                           proc_names)
                                    vals.append(
                                        f"{st[-2] if len(st)>=2 else '?'} To "
                                        f"{st[-1] if st else '?'}")
                                    seg = []
                                # CMP_NE 不入段
                            else:
                                seg.append(insn)
                        case_headers[h] = (f"Case {', '.join(vals)}",
                                           end_idx, False)
                        stats["case_clauses"] += 1
        i += 1

    # 迴圈配對：While/DoWhile 頭 + 尾分支；Do 標記 + Loop 尾
    loop_head = {}   # head idx -> (kind, tail idx)
    loop_tail = {}   # tail idx -> kind
    for idx, s in enumerate(stmts):
        for insn in s["insns"]:
            if insn["token"] in (0x2A68, 0x2A6B, 0x2A6E) and insn["operands"]:
                head = stmt_at(tgt_off(insn["operands"][0]))
                kind = "Wend" if insn["token"] == 0x2A68 else "Loop"
                loop_tail[idx] = kind
                if head < idx:
                    loop_head[head] = (kind, idx)
                    if kind == "Wend":
                        stats["while_loops"] += 1
                    else:
                        stats["do_loops"] += 1
    # For/Next 配對（Next 標籤指回本體，For 在其前）
    for_next = {}
    next_for = {}
    for idx, s in enumerate(stmts):
        if any(t in (0x179D, 0x17CF, 0x1831, 0x1834, 0x179A, 0x17CC)
               for t in s["toks"]):
            for j in range(idx - 1, -1, -1):
                if any(t in (0x16C9, 0x16DD, 0x171C)
                       for t in stmts[j]["toks"]) and j not in for_next:
                    for_next[j] = idx
                    next_for[idx] = j
                    break
    # GoTo 標籤：未被結構消費的向後/向前分支目標
    label_stmts = set()
    for idx, s in enumerate(stmts):
        for insn in s["insns"]:
            if insn["token"] in (0x18F0, 0x196B) and insn["operands"]:
                t = stmt_at(tgt_off(insn["operands"][0]))
                if t < len(stmts):
                    label_stmts.add(t)

    # Else 本體起點（稽核修正）：If/ElseIf 條件假跳目標若不是下一個
    # ElseIf/End 標記，且前一敘述含無條件 Branch 跳過該目標（跳至
    # End If 之後），則該目標是 Else 本體，必須輸出 Else 行。舊版漏輸出，
    # 使 Else 本體看似前一分支的延續（rodent FPushBlock 其他 ch 的
    # Exit Do 被誤讀為落到 Wend，導致推磚到底 bug）。
    else_stmts = set()
    for idx, s in enumerate(stmts):
        for insn in s["insns"]:
            tok = insn["token"]
            if tok not in IF_TOKENS or tok in WHILE_TOKENS \
                    or tok in DO_WHILE_TOKENS or not insn["operands"]:
                continue
            t = stmt_at(tgt_off(insn["operands"][0]))
            if t <= idx + 1 or t >= len(stmts):
                continue
            ttoks = stmts[t]["toks"]
            if any(x in ELSEIF_TOKENS for x in ttoks) \
                    or ttoks == [0x2A5F] or t in end_select \
                    or t in case_headers \
                    or (ttoks and ttoks[0] in BRANCH_TOKENS):
                continue
            # 前一敘述須含無條件 Branch 且跳過 Else 本體（目標在 t 之後）
            for pinsn in stmts[t - 1]["insns"]:
                if pinsn["token"] in BRANCH_TOKENS and pinsn["operands"] \
                        and stmt_at(tgt_off(pinsn["operands"][0])) > t:
                    else_stmts.add(t)
                    break

    # Exit 種類依跳躍目標判定（Rattler 稽核：舊版一律 Exit Do，
    # 且守衛 If 本體為 Exit 時整行被覆寫、條件遺失）
    def exit_kind(label, idx):
        toff = tgt_off(label)
        t = stmt_at(toff)
        cands = []  # (range, kind, tail_idx)
        for head, nxt in for_next.items():
            if head <= idx < nxt and stmts[nxt]["insns"] and \
                    toff > stmts[nxt]["insns"][-1]["off"]:
                cands.append((nxt - head, "Exit For", nxt))
        for head, (kind, tail) in loop_head.items():
            if tail is not None and head <= idx <= tail \
                    and stmts[tail]["insns"] and \
                    toff >= stmts[tail]["insns"][-1]["off"]:
                cands.append((tail - head,
                              "Exit While" if kind == "Wend"
                              else "Exit Do", tail))
        if t >= len(stmts) - 1 or 0x3FD6 in stmts[t]["toks"]:
            # 目標為 Return：若迴圈尾後無實質敘述（rodent FPushBlock
            # Wend 後直接 Return），Exit Do/While 與 Exit Function
            # 編譯目標相同、不可區分，優先呈迴圈出口（殘餘歧義）；
            # 迴圈後尚有程式碼被跳過者才是 Exit Sub/Function。
            if cands:
                _r, kind, tail = min(cands)
                meaningful = [s for s in stmts[tail + 1:t]
                              if not set(s["toks"]) <=
                              {0x2A5F, 0x366B, 0x3FD6, 0x135E}]
                if not meaningful:
                    return kind
            return "Exit Function" if entry.get("is_function") \
                else "Exit Sub"
        return min(cands)[1] if cands else None

    def render_body(seg, idx):
        """單行 If 本體/Else 本體渲染（可為 Exit/GoTo/巢狀 If/一般敘述）。"""
        if not seg:
            return "", True
        if len(seg) == 1 and seg[0]["token"] in (0x18F9, 0x187A) \
                and seg[0]["operands"]:
            ek = exit_kind(seg[0]["operands"][0], idx)
            return ek or f"Exit ' 跳至 @{tgt_off(seg[0]['operands'][0]):04x}", True
        if len(seg) == 1 and seg[0]["token"] in BRANCH_TOKENS \
                and seg[0]["operands"]:
            ek = exit_kind(seg[0]["operands"][0], idx)
            return ek or f"GoTo @{tgt_off(seg[0]['operands'][0]):04x}", True
        if any(x["token"] in IF_TOKENS for x in seg):
            text, restored, _blk, _end = render_if_chain(seg, idx)
            return text, restored
        return render_statement_v5(
            mod, seg, simulate_stack_v5(seg, slot_expr, proc_names,
                                        prop_expr),
            proc_names, scalar_values, slot_expr, proc)

    def render_if_chain(insns, idx, word="If"):
        """單一 BOS 敘述內的 If/ElseIf/Else 鏈：
        [Branch] cond IF_FALSE 本體 [Branch (cond IF_FALSE 本體 | Else本體)]。
        舊版把整段本體丟給一般渲染，堆疊殘留使 Else 值覆蓋 Then 值
        （WormSetLen/MoveSnakeAtWorm/NewApples/擦尾 ch 反轉根因）。
        回傳 (text, restored, is_block, end_idx)。"""
        pos = 0
        if insns and insns[0]["token"] in BRANCH_TOKENS:
            pos, word = 1, "ElseIf"
        if_pos = next((k for k in range(pos, len(insns))
                       if insns[k]["token"] in IF_TOKENS), None)
        if if_pos is None:
            text, restored = render_body(insns[pos:], idx)
            return text, restored, False, None
        cond_st = simulate_stack_v5(insns[pos:if_pos], slot_expr,
                                    proc_names, prop_expr)
        cond = cond_st[-1] if cond_st else "?"
        if_insn = insns[if_pos]
        end_idx = stmt_at(tgt_off(if_insn["operands"][0])) \
            if if_insn["operands"] else None
        rest = insns[if_pos + 1:]
        if not rest:
            return f"{word} {cond} Then", bool(cond_st), True, end_idx
        seps = [k for k, x in enumerate(rest)
                if x["token"] in BRANCH_TOKENS and 0 < k < len(rest) - 1]
        if not seps:
            body, ok = render_body(rest, idx)
            return (f"{word} {cond} Then {body}",
                    bool(cond_st) and ok, False, end_idx)
        sep = seps[0]
        # 巢狀 If 的 Else 在前、外層 Else 在後：本體含 IF 且首個
        # Branch 之後無 IF 時，外層分隔取最後一個 Branch
        if any(x["token"] in IF_TOKENS for x in rest[:sep]) and \
                not any(x["token"] in IF_TOKENS for x in rest[sep + 1:]):
            sep = seps[-1]
        body, ok = render_body(rest[:sep], idx)
        tail = rest[sep + 1:]
        if any(x["token"] in IF_TOKENS for x in tail):
            tail_text, ok2, _b, _e = render_if_chain(tail, idx, "ElseIf")
            return (f"{word} {cond} Then {body} {tail_text}",
                    bool(cond_st) and ok and ok2, False, end_idx)
        else_body, ok2 = render_body(tail, idx)
        return (f"{word} {cond} Then {body} Else {else_body}",
                bool(cond_st) and ok and ok2, False, end_idx)

    blocks = []  # [(kind, end_idx)]
    for idx, s in enumerate(stmts):
        stats["statements"] += 1
        stats["unknown_tokens"] += s["unknown"]
        toks = s["toks"]
        # 退區塊
        while blocks and blocks[-1][1] is not None and idx >= blocks[-1][1] \
                and idx not in case_headers and idx not in end_select:
            blocks.pop()
        text, restored = render_statement_v5(
            mod, s["insns"], s["stack"], proc_names, scalar_values,
            slot_expr, proc)
        level = len(blocks)
        # 結構標頭覆寫
        if idx in select_end:
            _pos = next((k for k, x in enumerate(s["insns"])
                         if x["token"] in CASE_DUP_TOKENS), len(s["insns"]))
            _st = simulate_stack_v5(s["insns"][:_pos], slot_expr, proc_names, prop_expr)
            expr = _st[-1] if _st else "?"
            text, restored = f"Select Case {expr}", bool(_st)
            blocks.append(("Select", select_end[idx]))
        elif idx in case_headers:
            text, restored = case_headers[idx][0], True
            level = max(0, len(blocks) - 1) if blocks and \
                blocks[-1][0] == "Case" else len(blocks)
            if blocks and blocks[-1][0] == "Case":
                blocks.pop()
            # Case 本體至下一個標頭或 End Select
            nxt = min([h for h in case_headers if h > idx] +
                      [case_headers[idx][1]])
            blocks.append(("Case", nxt))
        elif idx in end_select:
            text, restored = "End Select", True
            while blocks and blocks[-1][0] in ("Case", "Select"):
                blocks.pop()
            level = len(blocks)
        elif idx in loop_tail and set(toks) <= BRANCH_TOKENS | {0x366B}:
            text, restored = loop_tail[idx], True
            while blocks and blocks[-1][0] in ("While", "Do"):
                blocks.pop()
                break
            level = len(blocks)
        elif 0x2A5C in toks and len(toks) == 1:
            text, restored = "Do", True
            tail = loop_head.get(idx, (None, None))[1]
            blocks.append(("Do", tail))
        else:
            # If / ElseIf / While / Do While 頭
            if_insn = next((x for x in s["insns"]
                            if x["token"] in IF_TOKENS), None)
            branch_first = toks and toks[0] in BRANCH_TOKENS
            if if_insn is not None and if_insn["operands"] and \
                    if_insn["token"] in WHILE_TOKENS | DO_WHILE_TOKENS:
                _pos = s["insns"].index(if_insn)
                _st = simulate_stack_v5(s["insns"][:_pos], slot_expr,
                                        proc_names, prop_expr)
                cond = _st[-1] if _st else "?"
                end_idx = stmt_at(tgt_off(if_insn["operands"][0]))
                kind = "While" if if_insn["token"] in WHILE_TOKENS \
                    else "Do"
                text = f"{'While' if kind == 'While' else 'Do While'} {cond}"
                restored = bool(_st)
                tail = loop_head.get(idx, (None, end_idx))[1]
                blocks.append((kind, tail))
            elif if_insn is not None and if_insn["operands"]:
                # If/ElseIf：ElseIf 由開頭 Branch 判定（kind49 token
                # 亦用於一般 If，如 SizeField visible/Form_Load Len(s)，
                # 舊版依 token 誤標 ElseIf 且本體遺失）
                text, restored, is_block, end_idx = \
                    render_if_chain(s["insns"], idx)
                if branch_first:
                    level = max(0, len(blocks) - 1)
                if is_block and end_idx is not None and end_idx > idx:
                    if branch_first and blocks and blocks[-1][0] == "If":
                        blocks[-1] = ("If", end_idx)
                    else:
                        blocks.append(("If", end_idx))
            elif branch_first and len(toks) > 1 and \
                    not text.startswith("Dim ") and \
                    not any(t in CASE_BRANCH_TOKENS | END_SELECT_TOKENS
                            or t == 0x0B79 for t in toks):
                # Else 段：Branch 跳過 Else 本體，後接本體敘述
                # （Dim 宣告段同為 Branch 開頭，不可誤標 Else）
                text2, restored2 = render_body(s["insns"][1:], idx)
                text, restored = f"Else: {text2}", restored2
                level = max(0, len(blocks) - 1)
            # For 頭
            if any(t in (0x16C9, 0x16DD, 0x171C) for t in toks):
                blocks.append(("For", for_next.get(idx)))
            if idx in next_for:
                level = max(0, len(blocks) - 1)
                if blocks and blocks[-1][0] == "For":
                    blocks.pop()
            # Exit 判定：僅獨立 Exit 敘述覆寫文字；守衛 If 本體的
            # Exit 已由 render_if_chain 渲染，不可覆寫整行（條件遺失）
            if len(toks) == 1 and toks[0] in (0x18F9, 0x187A) \
                    and s["insns"][0]["operands"]:
                ek = exit_kind(s["insns"][0]["operands"][0], idx)
                if ek:
                    text = ek
                    if ek == "Exit For":
                        stats["exit_for"] += 1
                    elif ek == "Exit Do":
                        stats["exit_do"] += 1
                    restored = True
            elif len(toks) == 1 and toks[0] in BRANCH_TOKENS \
                    and s["insns"][0]["operands"]:
                # 跳出迴圈的 Branch（Exit For/While/Do 的編譯形式；
                # 使用者 GoTo 迴圈外標籤亦同形，來源區別列殘餘）
                ek = exit_kind(s["insns"][0]["operands"][0], idx)
                if ek in ("Exit For", "Exit While", "Exit Do"):
                    text, restored = ek, True
        if level > 0 or text.startswith(("If ", "For ", "Select", "Do",
                                         "While", "Case")):
            stats["structured"] += 1
        prefix = "    " * (1 + level) + (": " if s["colon"] else "")
        if idx in else_stmts:
            lines.append(f"{'    ' * (1 + max(0, level - 1))}Else")
            stats["else_clauses"] += 1
        if idx in label_stmts:
            lines.append(f"{'    ' * (1 + level)}Label_{s['off']:04x}:")
            stats["goto_labels"] += 1
        lines.append(f"{prefix}{text}  ' @{s['off']:04x}"
                     if s["off"] is not None else prefix + text)
        if restored:
            stats["restored"] += 1
        else:
            stats["partial"] += 1
        _flags = classify_vb1_strict(text)
        for _f in _flags:
            stats[f"strict_reason_{_f}"] = \
                stats.get(f"strict_reason_{_f}", 0) + 1
        _strict_bad = bool(_flags & set(VB1_STRICT_FLAGS))
        if not _strict_bad:
            stats["restored_strict"] += 1
        if not _flags & {"comment_only", "return_exit_ambiguity"}:
            stats["statements_exec"] += 1
            if not _strict_bad:
                stats["restored_strict_exec"] += 1
        if "identity_name" in _flags:
            stats["identity_name_stmts"] += 1
    if not proc["is_init"]:
        kind = "Function" if entry.get("is_function") else "Sub"
        lines.append(f"End {kind}")
    return lines, stats


# --- 第五輪套用（B 線 kind 專名覆寫 A 線同 token 通名） ---
TOKEN_SEMANTICS.update(TOKEN_SEMANTICS_V5_A)
TOKEN_SEMANTICS.update(TOKEN_SEMANTICS_V5_B)
TOKEN_SEMANTICS.update(TOKEN_SEMANTICS_FIX)
OPLEN_OVERRIDE.update(OPLEN_OVERRIDE_V5_A)
OPLEN_OVERRIDE.update(OPLEN_OVERRIDE_V5_B)
BOS_TOKENS |= BOS_TOKENS_V5_A | BOS_TOKENS_V5_B
DESCRIPTOR_TYPES.update(DESCRIPTOR_TYPES_V5_B)

_slot_names_v2_v4 = slot_names_v2


def slot_names_v2(mod, op_cnt, glob_base=None):
    """第五輪：合併控制項/屬性描述子命名（descriptor_names）。"""
    res = _slot_names_v2_v4(mod, op_cnt, glob_base=glob_base)
    for slot, nm in descriptor_names(mod).items():
        res["names"].setdefault(slot, nm)
    return res


pseudo_basic_proc = pseudo_basic_proc_v5



# --- 第五輪 D 新樣本盲測修正（證據 work_v5/newsamples/report.md） ---
TOKEN_SEMANTICS_NEW = {
    # --- Select Case 分支/清理表（seg2 0a80-0b9x，kind word 在入口前） ---
    # 0b13: pop cx;jcxz 0adc;pop ax;cmp al,5;ja 0b40;jmp 0b22(fstp)
    # 流證據: 3464 後 0b13 + 2 words + BOS/LOAD，operand=[標籤,標籤]
    0x0B13: ('CASE_BRANCH_VARIANT', 'Select Case Variant 雙標籤分支（pop cx 型別分派，operand=[label1,label2]；推測）'),
    # 0b1f: pop cx;jcxz 0aec;fstp st(0);jmp 0b37；流: 2fdf 後 +2 words + BOS
    0x0B1F: ('CASE_BRANCH_DOUBLE', 'Select Case Double 雙標籤分支（pop cx/fstp，operand=[label1,label2]；推測）'),
    # 0aec: fld st(0);jmp 0b00(mov si,es:[si] 標籤跳)；流: +1 word + BOS
    0x0AEC: ('CASE_DUP_DOUBLE_BRANCH', 'Select Case Double 複製比較值後標籤跳（fld st0，operand=label；推測）'),
    # 0adc: pop ax;cmp al,5;ja 0ad0;push ax;call 39b1;push4;push4;mov ax,56;fld;jmp0b00
    0x0ADC: ('CASE_DUP_VARIANT_BRANCH', 'Select Case Variant 複製比較值後標籤跳（型別分派，operand=label；推測）'),
    # End Select 清理變體（prev=BRANCH, next=BOS, oplen0）
    0x0B58: ('END_SELECT_DOUBLE', 'End Select 清理 Double（mov ax,25;fcompp；推測）'),
    0x0B5B: ('END_SELECT_DOUBLE_B', 'End Select 清理 Double 入口變體（fcompp；推測）'),
    0x0B4C: ('END_SELECT_VARIANT', 'End Select 清理 Variant（mov ax,25;pop ax/dx;cmp al,5；推測）'),
    0x0B4F: ('END_SELECT_VARIANT_B', 'End Select 清理 Variant 入口變體（pop ax/dx;cmp al,5；推測）'),
    0x0B85: ('END_SELECT_LONG', 'End Select 清理 Long/String（add sp,4；推測）'),
    # --- Variant 比較表（3461 kind2800/mov ax,26，3464 mov dx,315a;jmp34a0 mov cx,2fe2） ---
    # dx=315a CMP_STRING_EQ_B、cx=2fe2 FCMP_EQ，上下文 Select Case 字串相等
    0x3464: ('VARIANT_CMP_EQ_B', 'Variant = 分派（dx=315a String EQ/cx=2fe2 Double EQ）'),
    # --- BOS mov 入口（mov ax,frame<<8 後 dec 入口） ---
    0x3622: ('BOS32B', '敘述起始 frame32 mov 入口（mov ax,2000，dec 入口3625）'),
    0x35DD: ('BOS80B', '敘述起始 frame80 mov 入口（mov ax,5000，dec 入口35e0）'),
    0x35DA: ('BOS84', '敘述起始 frame84 mov 入口（mov ax,5400，dec 入口35e0）'),
    0x35D7: ('BOS88', '敘述起始 frame88 mov 入口（mov ax,5800，dec 入口35e0）'),
    # 37a5: mov ax,22;call 3818；prev=PUSH_PROP_DESC, next=BOS
    0x37A5: ('METHOD_CALL_22', '控制項方法呼叫（runtime 0x22，call 3818；VB 名推測）'),
    # 36b5: lodsw/jmp ax 本身即 NEXT 序列，敘述內 no-op 標記（推測）
    0x36B5: ('STMT_MARK_36B5', '敘述標記（handler 僅 NEXT；語意推測）'),
}

OPLEN_OVERRIDE_NEW = {
    0x0B13: 4,   # CASE_BRANCH_VARIANT 雙標籤（盲測 GAPS 連鎖失步根因）
    0x0B1F: 4,   # CASE_BRANCH_DOUBLE 雙標籤
    0x0AEC: 2,   # CASE_DUP_DOUBLE_BRANCH 標籤
    0x0ADC: 2,   # CASE_DUP_VARIANT_BRANCH 標籤
}

BOS_TOKENS_NEW = {0x3622, 0x35DD, 0x35DA, 0x35D7}

# pseudo Basic 建議併入集合（主代理整合時參考，apply 會嘗試併入）
BINOPS_NEW = {0x3464: "="}          # VARIANT_CMP_EQ_B
IDENTITY_NEW = {0x36B5}             # STMT_MARK no-op


# ---------------------------------------------------------------------------
# 第二批：家族/generic 批量定名（handler 反組譯 + 上下文，dump_nonprecise.txt）
# ---------------------------------------------------------------------------
TOKEN_SEMANTICS_NEW.update({
    # 陣列元素 String/Variant（kind0e load / kind0f store，operand=[維度,desc]）
    0x0518: ('LOAD_ARRAY_ELEM_STRING_LOCAL', '讀區域陣列 String 元素（kind0e，add bx,bp，operand=[維度,desc]；推測）'),
    0x0530: ('LOAD_ARRAY_ELEM_STRING_DEREF', '讀陣列 String 元素解參照（kind0e，jmp054a lea 尾；推測）'),
    0x0572: ('STORE_ARRAY_ELEM_STRING_LOCAL', '存區域陣列 String 元素（kind0f，add bx,bp，operand=[維度,desc]；推測）'),
    0x058A: ('STORE_ARRAY_ELEM_STRING_DEREF', '存陣列 String 元素解參照（kind0f，jmp05a4 與059e同尾 id13；推測）'),
    0x0613: ('LOAD_ARRAY_ELEM_VARIANT_CHAIN', '讀陣列 Variant 元素鏈入口（mov ax,0e，code0616；推測）'),
    0x0616: ('LOAD_ARRAY_ELEM_VARIANT_DEREF', '讀陣列 Variant 元素解參照（push [bx-8] 型別，thunk id11；推測）'),
    0x062A: ('LOAD_ARRAY_ELEM_VARIANT', '讀陣列 Variant 元素（lea 尾，thunk id11，operand=[維度,desc]；推測）'),
    0x0674: ('STORE_ARRAY_ELEM_VARIANT_CHAIN', '存陣列 Variant 元素鏈入口（mov ax,0f，code0677；推測）'),
    0x0677: ('STORE_ARRAY_ELEM_VARIANT_DEREF', '存陣列 Variant 元素解參照（push [bx-8] 型別，thunk id13；推測）'),
    0x068B: ('STORE_ARRAY_ELEM_VARIANT', '存陣列 Variant 元素（lea 尾，thunk id13，operand=[維度,desc]；推測）'),
    0x07B4: ('REDIM_ARRAY_DESC_B', 'ReDim 陣列鏈入口（mov ax,140e，code07c6，operand=[2,desc]；推測）'),
    # 控制流程
    0x196B: ('GOSUB', 'GoSub（push si，mov si,operand 標籤，錯誤框 ss:2e92；推測）'),
    0x1987: ('RETURN_GOSUB', 'Return（pop ss:2e92/si，test si,1；推測）'),
    0x2981: ('IF_FALSE_INT_KIND31', 'Integer 假則跳標籤（鏈 kind31，code298d pop cx/jcxz，operand=標籤）'),
    0x2999: ('IF_FALSE_INT_KIND4C', 'Integer 假則跳標籤（鏈 kind4c，code29a2 pop cx/jcxz，operand=標籤）'),
    0x299C: ('IF_FALSE_INT_KIND48', 'Integer 假則跳標籤（鏈 kind48，operand=標籤）'),
    0x29F6: ('IF_FALSE_LONG_KIND4C', 'Long 假則跳標籤（鏈 kind4c，code29ff pop dx/ax/or，operand=標籤）'),
    0x2922: ('IF_FALSE_DOUBLE_KIND36', 'Double 假則跳標籤（鏈 kind36，code292b fldz/fcompp/je2975，operand=標籤）'),
    0x292B: ('IF_FALSE_DOUBLE_B', 'Double 假則跳標籤 code 入口（fldz/fcompp，operand=標籤）'),
    0x4A95: ('ERROR_CLEAR', '錯誤狀態清理/Resume 類（mov ax,[bp-8] 錯誤框；推測）'),
    # load/store 鏈入口與解參照
    0x23C1: ('LOAD_GLOBAL_LONG_CHAIN', '載入全域 Long 鏈入口（mov ax,180b，code23c7 push[bx+2]/[bx]，operand=slot）'),
    0x25F4: ('STORE_GLOBAL_LONG_CHAIN', '存全域 Long 鏈入口（mov ax,0c，code25f7 pop[bx]/[bx+2]，operand=slot）'),
    0x2394: ('LOAD_GLOBAL_DOUBLE_DEREF', 'fld 全域 Double 解參照（fld qword [bx]，operand=slot）'),
    0x2578: ('STORE_GLOBAL_DOUBLE_DEREF', 'fstp 全域 Double 解參照（fstp qword [bx]，operand=slot）'),
    0x23EF: ('LOAD_GLOBAL_SINGLE_B', 'fld 全域 Single（fld dword [bx]，operand=slot）'),
    0x261F: ('STORE_GLOBAL_SINGLE_B', 'fstp 全域 Single（fstp dword [bx]，operand=slot）'),
    0x24E0: ('LOAD_LOCAL_SINGLE_CHAIN', '載入區域 Single 鏈入口（mov ax,0b，code24e3 fld[bp+di]，operand=slot）'),
    0x2461: ('LOAD_LOCAL_SINGLE_DEREF_CHAIN', '載入區域 Single 解參照鏈入口（mov ax,0b，code2464，operand=slot）'),
    0x2686: ('STORE_LOCAL_SINGLE_CHAIN', '存區域 Single 鏈入口（mov ax,0c，fstp[bp+di]，operand=slot）'),
    0x272E: ('STORE_LOCAL_SINGLE_DEREF', '存區域 Single 解參照（fstp dword [bx] via[bp+di]，operand=slot）'),
    0x2423: ('LOAD_LOCAL_LONG_DEREF', '載入區域 Long 解參照（mov ax,0b，push[bx+2]/[bx]，operand=slot；推測）'),
    0x24B1: ('LOAD_LOCAL_STRING_CHAIN', '載入區域 String 鏈入口（mov ax,80b，code24b7 push[bp+di+2]/[bp+di]，operand=slot）'),
    0x27F2: ('LOAD_GLOBAL_STRING_ADDR', 'push 全域 String far ptr（mov ax,0b，cx=[bx] 非零 push[bx+2]/cx，operand=slot；推測）'),
    0x27F5: ('LOAD_GLOBAL_STRING_ADDR_B', 'push 全域 String far ptr code 入口（operand=slot；推測）'),
    0x2797: ('LOAD_GLOBAL_ADDR_CHAIN', 'push 全域變數 far ptr 鏈入口（mov ax,0b，push ss:2e2a/[bx]，operand=slot；推測）'),
    0x2766: ('STORE_LOCAL_STRING_B', '存區域 String（push[bp+di+2]/[bp+di]，thunk id1e，operand=slot；推測）'),
    0x28EE: ('STORE_LOCAL_VARIANT_STR', '存區域 Variant 字串（push ss/bx/[bx-8]型別，thunk id13，operand=desc；推測）'),
    0x28C4: ('STORE_GLOBAL_VARIANT_STR', '存全域 Variant 字串（mov ax,0c，push seg/[bx]/[bx-8]，thunk id13，operand=slot；推測）'),
    0x2887: ('LOAD_GLOBAL_VARIANT_STR', '載入全域 Variant 字串（mov ax,0b，thunk id11，operand=slot；推測）'),
    0x28B1: ('LOAD_LOCAL_VARIANT_STR', '載入區域 Variant 字串（push ss/bx/[bx-8]，thunk id11，operand=desc；推測）'),
    0x2874: ('LOAD_LOCAL_VARIANT_ADDR', 'push 區域 Variant far ptr（push ss/bx/[bx-8]型別，operand=desc；推測）'),
    # UDT 欄位（operand=欄位描述子，prev LOAD_UDT_ADDR/LOAD_LOCAL_ADDR）
    0x434D: ('LOAD_UDT_FIELD_LONG', '讀 UDT Long 欄位（push[bx+2]/[bx]，bx=[di+6]，operand=欄位desc）'),
    0x440D: ('STORE_UDT_FIELD_LONG', '存 UDT Long 欄位（pop[bx]/[bx+2]，operand=欄位desc）'),
    0x43AE: ('LOAD_UDT_FIELD_DOUBLE', '讀 UDT Double 欄位（fld qword [bx]，operand=欄位desc）'),
    0x4470: ('STORE_UDT_FIELD_DOUBLE', '存 UDT Double 欄位（fstp qword [bx]，operand=欄位desc）'),
    0x4679: ('LOAD_UDT_FIELD_STRING', '讀 UDT String 欄位（add ax,[bx+6]，thunk id11 RET_2W，operand=欄位desc）'),
    0x4692: ('STORE_UDT_FIELD_STRING', '存 UDT String 欄位（add ax,[bx+6]，thunk id13，operand=欄位desc）'),
    0x4585: ('STORE_UDT_FIELD_STRING_B', '存 UDT String 欄位變體（push[bx+2]/cx，thunk id1e，operand=欄位desc；推測）'),
    0x45A9: ('PUSH_UDT_DESC', 'push UDT 描述子/ByRef 引數（lodsw operand desc，inc si×2 讀描述子；推測）'),
    # 呼叫變體（kind0e inc si×2 跳 nargs 後 lodsw desc；kind0b 直接 lodsw desc）
    0x3D3A: ('CALL_VIA_SLOT_C', '經 slot 呼叫（mov ax,80e 鏈，operand=[nargs,desc]）'),
    0x3D3D: ('CALL_VIA_SLOT_D', '經 slot 呼叫（mov ax,100e 鏈，operand=[nargs,desc]）'),
    0x3D55: ('CALL_VIA_DESC', '經 desc 呼叫（mov ax,100b 鏈，operand=desc）'),
    # 檔案 I/O
    0x2AAD: ('GET_FILE_UDT', 'Get #ch UDT 記錄（thunk id5a/5b，operand=記錄長度-1；推測）'),
    0x2AC9: ('PUT_FILE_UDT', 'Put #ch UDT 記錄（thunk id6f，operand=記錄長度-1；推測）'),
    0x2B59: ('OPEN_FILE_B', 'Open 檔案（thunk id61，operand=模式碼；推測）'),
    0x2A86: ('FREEFILE_FN', 'FreeFile（thunk id55 RET_1W，上下文存入 channel 變數；推測）'),
    0x2B0F: ('PRINT_FILE_ITEM_VARIANT', 'Print# Variant 項目（xor ax push，thunk id75，後接 PRINT_FILE_END；推測）'),
    0x3B64: ('FILE_STMT_ID5F', '檔案敘述（thunk id5f，上下文檔名字串後；Kill/ChDir 類推測）'),
    0x3B6A: ('FILE_STMT_ID60', '檔案敘述（thunk id60；推測）'),
    # 比較/運算
    0x2FDF: ('FCMP_EQ_B', 'Double = 入口變體（mov ax,a6，call2fcd，jne push0/dec push-1）'),
    0x302E: ('FCMP_LE', 'Double <=（call2fcd，ja push0 否則-1）'),
    0x2EE4: ('CMP_LONG_LT_B', 'Long < 入口變體（call2eca，ja/jmp 分派；推測）'),
    0x3175: ('CMP_STRING_GT_B', 'String >（call3126，ja push-1 尾；推測）'),
    0x324E: ('CASE_RANGE_STRING', 'Select Case 字串範圍（call311f 兩次 ja/jb，後接 CASE_BRANCH2；推測）'),
    0x34D5: ('VARIANT_CMP_LT_B', 'Variant <（cx=3041 FCMP_LT/dx=317e String LT）'),
    0x2E8C: ('OR_LONG_B', 'Long Or 合併（or[bx],ax/or[bx+2],dx；推測）'),
    0x2BE3: ('PUSH_DOUBLE_8', 'push Double 8（fild word cs:2b99=8）'),
    # 型別轉換/Variant（thunk id 已證實，VB 名推測）
    0x476A: ('LONG_TO_VARIANT', 'Long 轉 Variant（thunk id22，上下文 Long 後存字串欄位；推測）'),
    0x47C4: ('INT_TO_VARIANT', 'Integer 轉 Variant（thunk id23，上下文 Declare 引數/串接；推測）'),
    0x478D: ('DOUBLE_TO_VARIANT', 'Double 轉 Variant（fstp qword 暫存，thunk id2d；推測）'),
    0x48B6: ('SINGLE_TO_VARIANT', 'Single 轉 Variant（fstp dword 暫存，thunk id32；推測）'),
    0x48BD: ('SINGLE_TO_VARIANT_B', 'Single 轉 Variant code 入口（thunk id32；推測）'),
    0x48D2: ('DOUBLE_TO_VARIANT_B', 'Double 轉 Variant 入口變體（fstp qword，thunk id33；推測）'),
    0x488A: ('VARIANT_DISPATCH_488A', 'Variant 型別分派（pop cx/dx/ax，jmp cs:[bx-2] 表，thunk id30；推測）'),
    0x4845: ('MID_ASSIGN', 'Mid$ 賦值（pop bx/cx/dx/di 清理，上下文 Mid$(s,1,1)=；推測）'),
    0x14D1: ('DOUBLE_TO_SINGLE_TMP_B', 'Double 轉 Single 暫存（fstp/fld dword ss:[bx]）'),
    0x13FB: ('INT_TO_LONG_B', 'Integer 轉 Long 鏈入口（mov ax,6a，code13fe pop ax/cdq）'),
    # runtime 函式/敘述
    0x2163: ('RGB_FN', 'RGB(r,g,b)（pop ax×3 call2179 遮罩打包 push bx/ah=dl；推測）'),
    0x3B04: ('DATE_STR_FN', 'Date$（thunk id41，上下文 Print Date$；推測）'),
    0x3B0A: ('TIME_STR_FN', 'Time$（thunk id43，上下文 Print Time$；推測）'),
    0x46A8: ('ERROR_STR_FN', 'Error$(Err)（thunk id20，上下文 PUSH_ERR 後；推測）'),
    0x3CE5: ('PRINT_ITEM_STR_B', 'Print 字串項目變體（mov al,66/bx=2，後接 PRINT_END；推測）'),
    0x3C17: ('PRINT_ITEM_VARIANT', 'Print Variant 項目（mov bx,3b80 Variant 分派；推測）'),
    0x422B: ('STORE_TEMP_LONG', '存 Long 至暫存引數（pop[bp+di]/[bp+di+2]，operand=暫存偏移；推測）'),
    0x4248: ('PUSH_TEMP_VARIANT', 'push Variant 暫存引數（call4299/42b1，operand=[偏移,0]；推測）'),
    0x427F: ('CLEANUP_TEMP_VARIANT', '清理 Variant 暫存引數（thunk id00，operand=暫存偏移；推測）'),
    0x2DEE: ('MARK_KIND_B6', '標記 kind b6（mov ax,b6 NEXT，上下文 Mod Long 後 CSng；推測）'),
    0x2B7A: ('MARK_KIND65', '標記 kind65 鏈入口（mov ax,65，code2b7d MARK_CHAIN）'),
    0x374D: ('DECL_MARK_6A', '宣告標記 kind6a（mov ax,6a，init 段 Dim 間隔；推測）'),
})

OPLEN_OVERRIDE_NEW.update({
    0x3D3A: 4,   # CALL_VIA_SLOT_C [nargs,desc]（desc 誤讀為低 token）
    0x3D3D: 4,   # CALL_VIA_SLOT_D [nargs,desc]
    0x45A9: 2,   # PUSH_UDT_DESC operand=desc（lodsw 非 handler 首指令）
    0x2922: 2,   # IF_FALSE_DOUBLE_KIND36 標籤
    0x292B: 2,   # IF_FALSE_DOUBLE_B 標籤
    0x29F6: 2,   # IF_FALSE_LONG_KIND4C 標籤
    0x4248: 4,   # PUSH_TEMP_VARIANT [偏移,0]
})

BINOPS_NEW.update({0x302E: "<=", 0x2FDF: "=", 0x3175: ">", 0x34D5: "<"})
# pseudo: GoSub/Return/If 分支與轉換 identity 建議
IF_TOKENS_NEW = {0x2981, 0x2999, 0x299C, 0x29F6, 0x2922, 0x292B}
IDENTITY_NEW |= {0x476A, 0x47C4, 0x478D, 0x48B6, 0x48BD, 0x48D2, 0x14D1, 0x2DEE, 0x2B7A}
DOUBLE_SMALL_NEW = {0x2BE3: "8#"}
FN0_NEW = {0x3B04: "Date$", 0x3B0A: "Time$", 0x2A86: "FreeFile"}


# 描述子 type 0x0a：BAS 模組 Integer 類變數描述子（record [symoff][next][words=1][type=0a]，
# area=0，symoff+symbase 解析出 Ok/Char/Errors/Scratch 等合理名；VBDIAL mod13/17 實證）
DESCRIPTOR_TYPES_NEW = {0x0A: "變數(0a)"}

# 偽 Basic：End Select 清理/錯誤清理為 identity（不產生敘述）
IDENTITY_NEW |= {0x0B58, 0x0B5B, 0x0B4C, 0x0B4F, 0x0B85, 0x4A95}
# 渲染建議（主代理整合 render_statement_v5）：
#   GOSUB(0x196b) -> f"GoSub L{operand}"；RETURN_GOSUB(0x1987) -> "Return"
#   CALL_VIA_SLOT_C/D(0x3d3a/0x3d3d)、CALL_VIA_DESC(0x3d55) 比照 CALL_VIA_SLOT 渲染
#   STORE_GLOBAL_LONG_CHAIN(0x25f4) 等 *_CHAIN 比照對應 STORE/LOAD 渲染（operand=slot）

TOKEN_SEMANTICS.update(TOKEN_SEMANTICS_NEW)
OPLEN_OVERRIDE.update(OPLEN_OVERRIDE_NEW)
BOS_TOKENS |= BOS_TOKENS_NEW
BINOPS_V5.update(BINOPS_NEW)
IDENTITY_TOKENS |= IDENTITY_NEW
IF_TOKENS |= IF_TOKENS_NEW
DOUBLE_SMALL.update(DOUBLE_SMALL_NEW)
FN0_TOKENS.update(FN0_NEW)
DESCRIPTOR_TYPES.update(DESCRIPTOR_TYPES_NEW)


# --- VB2/VB3 語意/override 表（原型抽取，證據見格式報告）---
VB2_LABELS = {106: 'LOAD_ARRAY_ELEM_B',
 126: 'LOAD_ARRAY_ELEM_C',
 204: 'STORE_ARRAY_ELEM',
 224: 'STORE_ARRAY_ELEM',
 1801: 'LOAD_ARRAY_ELEM_D',
 3375: 'IF_BRANCH2',
 3405: 'IF_BRANCH2_B',
 3675: 'END_PROC2',
 3678: 'END_PROC',
 3707: 'INT_TO_LONG',
 3723: 'INT_TO_SINGLE',
 3760: 'TAG_INT',
 3961: 'SINGLE_TO_INT',
 4194: 'VARIANT_DISPATCH',
 4565: 'TAG_STRING',
 6488: 'RUNTIME_FARCALL',
 6531: 'ARRAY_BOUNDS',
 6756: 'FOR_NEXT_STORE',
 6941: 'FOR_VARIANT',
 7277: 'FOR_NEXT_INT_B',
 7280: 'FOR_NEXT_INT',
 7972: 'BRANCH',
 7975: 'BRANCH_B',
 7984: 'BRANCH_CLEANUP',
 8475: 'ARG_FRAME',
 10858: 'LOAD_GLOBAL_INT_DEREF',
 11001: 'LOAD_GLOBAL_VARIANT',
 11060: 'LOAD_GLOBAL_INT',
 11071: 'LOAD_GLOBAL_INT_B',
 11173: 'LOAD_GLOBAL_VARIANT_B',
 11223: 'LOAD_LOCAL_STRING_DEREF',
 11398: 'LOAD_LOCAL_INT_B',
 11401: 'LOAD_LOCAL_INT',
 11432: 'LOAD_LOCAL_LONG',
 11525: 'LOAD_LOCAL_VARIANT',
 11577: 'STORE_GLOBAL_INT',
 11740: 'STORE_GLOBAL_STRING',
 11743: 'STORE_GLOBAL_STRING_B',
 11785: 'STORE_GLOBAL_VARIANT_B',
 11952: 'STORE_INT_SLOT',
 12060: 'STORE_LOCAL_INT_B',
 12063: 'STORE_LOCAL_INT',
 12158: 'STORE_GLOBAL_VARIANT',
 12216: 'STORE_LOCAL_VARIANT',
 12607: 'LOAD_GLOBAL_ADDR_B',
 12707: 'LOAD_ADDR',
 12769: 'LOAD_LOCAL_ADDR',
 12772: 'LOAD_LOCAL_ADDR_B',
 12787: 'INIT_LOCAL_DESC',
 12824: 'LOAD_GLOBAL_ADDR',
 13102: 'CASE_BRANCH_B',
 13105: 'CASE_BRANCH',
 13178: 'IF_FALSE',
 13181: 'IF_FALSE_B',
 13414: 'END_MARK',
 13432: 'BRANCH_C',
 13793: 'TYPE_DESC_78',
 13796: 'TYPE_DESC_69',
 13799: 'TYPE_DESC_86',
 13916: 'PUSH_0C',
 13919: 'PUSH_0B',
 13927: 'PUSH_1',
 13938: 'PUSH_2',
 13944: 'PUSH_3',
 13950: 'PUSH_4',
 13956: 'PUSH_5',
 13962: 'PUSH_6',
 13968: 'PUSH_7',
 13974: 'PUSH_8',
 13980: 'PUSH_9',
 13986: 'PUSH_10',
 13998: 'PUSH_IMM16',
 14007: 'PUSH_-1',
 14014: 'PUSH_-1B',
 14100: 'PUSH_STRING_LIT',
 14157: 'ADD_INT',
 14171: 'SUB_INT',
 14185: 'MUL_INT',
 14213: 'NEG_INT',
 14308: 'CMP_EQ_INT_B',
 14311: 'CMP_EQ_INT',
 14330: 'CMP_NE_INT',
 14387: 'CMP_GT_INT',
 14406: 'CMP_LT_INT_B',
 14433: 'AND_INT',
 14444: 'OR_INT',
 14842: 'FMUL',
 15297: 'RUNTIME_CALL',
 15472: 'VARIANT_CMP',
 16214: 'VARIANT_TYPE_CHECK',
 16336: 'VARIANT_TYPE_CHECK_B',
 16551: 'FDIV',
 17011: 'CMP_VARIANT_TEST',
 17094: 'VARIANT_EQ',
 18221: 'BOS80',
 18246: 'BOS64',
 18268: 'BOS48',
 18284: 'BOS40',
 18287: 'BOS36',
 18293: 'BOS32',
 18306: 'BOS24',
 18309: 'BOS20',
 18312: 'BOS16B',
 18315: 'BOS16',
 18328: 'BOS8',
 18331: 'BOS4',
 18337: 'BOS0',
 18350: 'BOS0B',
 18363: 'BOS_LABEL4',
 18468: 'EXPR_MARK',
 18535: 'PUSH_FRAME_WORDS',
 18601: 'RESOLVE_PROP_DESC_B',
 18613: 'RESOLVE_PROP_DESC',
 18624: 'LOAD_LOCAL_STRING',
 18642: 'LOAD_LOCAL_STRING_B',
 18683: 'LOAD_GLOBAL_STRING',
 18869: 'CALL_RECORD10',
 19037: 'GET_PROP_DISPATCH',
 19142: 'SET_PROP_DISPATCH',
 19153: 'GET_PROP_IDX',
 19673: 'SET_PROP_IDX',
 19878: 'DIM_LOCAL',
 19935: 'LOCAL_CLEANUP',
 20510: 'RUNTIME_CALL_C',
 21579: 'RUNTIME_STMT',
 21952: 'CALL_PROC_C',
 22006: 'CALL_PROC',
 22009: 'CALL_PROC_B',
 22770: 'PROC_EPILOGUE',
 23217: 'PUSH_0',
 23274: 'CALL_DESC',
 23321: 'ADJ_SP',
 23907: 'LOAD_LOCAL_VARIANT_ADDR',
 23922: 'STORE_LOCAL_VARIANT',
 24021: 'STORE_LOCAL_ADDR',
 24274: 'LOAD_FIELD',
 24541: 'STORE_FIELD',
 26354: 'END_STMT',
 26509: 'RUNTIME_CALL_B'}
VB2_OVERRIDE = {3375: 4, 3405: 4, 6941: 4, 7280: 4, 7662: 4, 7665: 4, 13102: 2, 13105: 2}
VB3_SEMANTICS = {224: ('STORE', 'STORE_ARRAY_ELEM_B（陣列元素 store）'),
 106: ('LOAD', 'LOAD_ARRAY_ELEM_B（全域陣列元素 load）'),
 126: ('LOAD', 'LOAD_ARRAY_ELEM_C（陣列元素 load）'),
 204: ('STORE', 'STORE_ARRAY_ELEM（全域陣列元素 store）'),
 586: ('STORE', 'STORE_ARRAY_SINGLE_ELEM（fstps [bx]）'),
 1061: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR（元素位址 far ptr）'),
 1153: ('LOAD', 'LOAD_ARRAY_ELEM_RT_B（字串/Variant 元素 load，型別未定案）'),
 1295: ('LOAD', 'LOAD_ARRAY_ELEM_RT（型別分派元素 load，型別未定案）'),
 1545: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（Variant 元素 load）'),
 3405: ('BRANCH', 'BRANCH2（雙標籤）'),
 3707: ('COERCE', 'INT_TO_LONG（cwd）'),
 3723: ('COERCE', 'INT_TO_SINGLE（fild）'),
 3760: ('TYPE', 'PUSH_TYPE_8002'),
 3868: ('TYPE', 'PUSH_TYPE_8003'),
 4176: ('COERCE', 'COERCE_DISPATCH'),
 4259: ('COERCE', 'COERCE_DISPATCH_B'),
 4539: ('PUSH', 'PUSH_8（型別相關）'),
 4547: ('TYPE', 'PUSH_TYPE_8008'),
 6514: ('CALL', 'RUNTIME_CALL_FRAME（推定）'),
 6557: ('CALL', 'ARRAY/FRAME_OP（推定）'),
 6967: ('LOOP', 'FOR [slot][label]'),
 7688: ('BRANCH', 'SELECT_CASE 分派（推定）'),
 7998: ('BRANCH', 'BRANCH_DESC43'),
 8010: ('BRANCH', 'BRANCH_CLEAR_ERR（Exit/End 類，推定）'),
 8503: ('CALL', 'VARIANT_FRAME_OP（推定）'),
 8937: ('CALL', 'RUNTIME_OP_10（推定）'),
 8980: ('CALL', 'RUNTIME_OP_32（推定）'),
 9921: ('CALL', 'RUNTIME_OP_DESC84（推定）'),
 10765: ('LOAD', 'LOAD 變體（推定）'),
 10886: ('LOAD', 'LOAD_GLOBAL_WORD'),
 10915: ('LOAD', 'LOAD 變體（推定）'),
 10958: ('LOAD', 'LOAD 變體（推定）'),
 11088: ('LOAD', 'LOAD_DESC_WORD'),
 11116: ('LOAD', 'LOAD_DESC_DWORD'),
 11201: ('LOAD', 'LOAD_TYPED_DESC（型別分派）'),
 11251: ('LOAD', 'LOAD_LOCAL_FAR'),
 11426: ('LOAD', 'LOAD_LOCAL_INT（desc->bp slot）'),
 11429: ('LOAD', 'LOAD_LOCAL_INT 變體'),
 11501: ('LOAD', 'LOAD_LOCAL_SINGLE（flds [bp+di]）'),
 11553: ('LOAD', 'LOAD_LOCAL_TYPED（型別分派）'),
 11605: ('STORE', 'STORE_GLOBAL_WORD'),
 11695: ('LOAD', 'LOAD 變體（推定）'),
 11918: ('LOAD', 'LOAD 變體（推定）'),
 11980: ('STORE', 'STORE_DESC_WORD'),
 12088: ('STORE', 'STORE_LOCAL_INT'),
 12186: ('STORE', 'STORE_DESC_VAR（描述子字串/Variant 存入）'),
 12244: ('LOAD', 'LOAD 變體（推定）'),
 12797: ('LOAD', 'PUSH_LOCAL_ADDR（push ss:bp+slot）'),
 12815: ('LOAD', 'LOAD_DESC_INIT（推定）'),
 12852: ('LOAD', 'LOAD_DESC_REF（描述子參照載入）'),
 12939: ('LOAD', 'PUSH_DESC_FARREF'),
 12961: ('LOAD', 'PUSH_DESC_FARREF_B'),
 13022: ('LOAD', 'PUSH_DESC_FARREF_C'),
 13495: ('BRANCH', 'BRANCH_TYPED'),
 13568: ('BRANCH', 'IF_FALSE_BRANCH'),
 13804: ('MARK', 'MARK_35（空敘述/標籤標記，推定）'),
 13822: ('BRANCH', 'BRANCH'),
 14183: ('TYPE', 'TYPE_DESC_78（型別描述字 identity）'),
 14186: ('TYPE', 'TYPE_DESC_69（型別描述字 identity）'),
 14189: ('TYPE', 'TYPE_DESC_86（型別描述字 identity）'),
 14225: ('PUSH', 'PUSH_SINGLE_1（fld1）'),
 14296: ('PUSH', 'PUSH_浮點常數（表 3784，推定）'),
 14306: ('PUSH', 'PUSH_0（描述字 E4h 入口）'),
 14309: ('PUSH', 'PUSH_0'),
 14317: ('PUSH', 'PUSH_1'),
 14328: ('PUSH', 'PUSH_2'),
 14334: ('PUSH', 'PUSH_3'),
 14340: ('PUSH', 'PUSH_4'),
 14346: ('PUSH', 'PUSH_5'),
 14352: ('PUSH', 'PUSH_6'),
 14358: ('PUSH', 'PUSH_7'),
 14364: ('PUSH', 'PUSH_8'),
 14370: ('PUSH', 'PUSH_9'),
 14376: ('PUSH', 'PUSH_10'),
 14388: ('PUSH', 'PUSH_IMM16（operand 即常數）'),
 14397: ('PUSH', 'PUSH_-1'),
 14490: ('STRING', 'PUSH_STRING_INLINE'),
 14547: ('ARITH', 'ADD_INT'),
 14561: ('ARITH', 'SUB_INT'),
 14603: ('ARITH', 'NEG_INT'),
 14680: ('ARITH', 'ABS_INT'),
 14698: ('ARITH', 'CMP_EQ 變體'),
 14701: ('ARITH', 'CMP_EQ_INT'),
 14796: ('ARITH', 'CMP_LT_INT'),
 14823: ('ARITH', 'AND_INT'),
 14834: ('ARITH', 'OR_INT'),
 15214: ('ARITH', 'FADD_SINGLE（faddp）'),
 15223: ('ARITH', 'FSUBR_SINGLE（fsubrp）'),
 15687: ('CALL', 'RUNTIME_CALL_793F（推定）'),
 16607: ('COERCE', 'VARIANT_OP_TABLE（推定）'),
 16746: ('COERCE', 'VARIANT_OP_TABLE_B（推定）'),
 17149: ('COERCE', 'VARIANT_AND（Variant And）'),
 17512: ('COERCE', 'BOOL_COERCE'),
 17548: ('COERCE', 'BOOL_CMP 變體 B（推定）'),
 17584: ('COERCE', 'BOOL_CMP 變體（推定）'),
 18607: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18647: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18663: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18669: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18672: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18694: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18713: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18719: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18732: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18735: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18741: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18754: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18757: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18763: ('BOS', 'BOS（敘述邊界，描述字入口）'),
 18894: ('MARK', 'NOP（handler 即 NEXT）'),
 19043: ('LOAD', 'RESOLVE_PROP_DESC（屬性參照解析，kind 0x11）'),
 19054: ('LOAD', 'LOAD_DESC（push [desc+2],[desc]）'),
 19111: ('LOAD', 'LOAD_GLOBAL_DESC（經 ss:1CFA 資料段）'),
 19297: ('CALL', 'CALL_METHOD_DESC（operand 5 words）'),
 19465: ('LOAD', 'GET_PROP_DESC_B（屬性取值，kind 0x11 dispatch 8）'),
 19570: ('STORE', 'SET_PROP_DESC（屬性設定，kind 0x12 dispatch 0x0C）'),
 20476: ('CALL', 'CALL_FRAME（operand 計數，推定）'),
 25255: ('CALL', 'CALL_PROC_C（間接呼叫，operand=[nargs,slot]）'),
 25309: ('CALL', 'CALL_PROC（直呼叫 A，operand=[nargs,desc]）'),
 25312: ('CALL', 'CALL_PROC_B（直呼叫 B，operand=[nargs,desc]）'),
 26073: ('PROC', 'PROC_CLEANUP（ENDPROC 前恆出現）'),
 26545: ('PUSH', 'PUSH_0 變體'),
 26602: ('CALL', 'CALL_FRAME_PUSH（operand 計數）'),
 27235: ('CALL', 'STRING_OP（operand 計數，推定）'),
 27250: ('CALL', 'STRING_OP_B（operand [count][desc]，推定）'),
 29897: ('CALL', 'RUNTIME_THUNK（推定）'),
 30140: ('CALL', 'RUNTIME_THUNK_B（推定）'),
 30218: ('CALL', 'RUNTIME_THUNK_C（推定）')}
VB3_OVERRIDE = {3320: 2,
 3337: 2,
 3385: 4,
 3405: 4,
 6782: 4,
 6967: 4,
 6974: 4,
 7306: 4,
 7688: 4,
 7691: 4,
 7998: 2,
 8010: 2,
 9921: 2,
 13492: 2,
 13495: 2,
 13559: 2,
 13565: 2,
 13568: 2,
 13571: 2,
 13592: 2,
 13813: 2,
 13822: 2,
 19297: 10,
 20144: 4,
 20167: 4,
 20189: 4,
 25255: 4,
 26693: 4,
 27037: 4,
 27250: 4,
 29200: 4}
VB3_BOS_STATIC = [18694,
 18701,
 18707,
 18710,
 18713,
 18719,
 18720,
 18726,
 18732,
 18733,
 18735,
 18738,
 18741,
 18744,
 18754,
 18757,
 18760,
 18763,
 18774,
 18789,
 18805,
 18817,
 18829,
 18894]

# ===========================================================================
# 第六輪整合（2026-12-28）：VB2（VBRUN200）/ VB3（VBRUN300）支援
# 證據：work_v6/architecture.md、vb2_format.md、vb3_format.md、
# blind/report.md、proto_vb2.py、proto_vb3.py。只靜態分析，不執行樣本。
#
# 容器（兩版同構）：seg1 stub / seg2 data / seg3 描述子 / seg4 起每模組
# 一 code segment（p-code token 串流）；表單定義與名稱清單在 RCDATA
# （VB2 魔數 FF CC 2B 00、id3 起成對；VB3 魔數 FF CC 2C 00、id4 起
# 成對、id 跳過 3 且資源表有 id0 幻影項）。token = 對應 runtime
# interpreter segment 內 handler offset（direct-threaded），語意表、
# operand override、BOS 集合分版，不套用 VB1 位址表。
#
# 第七輪整合（2026-12-28）：描述子身分/真名分開報、真呼叫分母修正
# （第六輪 VB3 CALL_DESC4 實為陣列存取）、事件參照命名、Declare 池
# 解析、偽 Basic handler 角色修正。證據 work_v7/{descriptor,calls,
# pseudo}/report.md。
# 誠實邊界：程序名/變數名本體不在 exe 內（seg3 無字串、id2 無程序名），
# 直接還原率 0%；事件處理器以「控制項真名_事件推定名」命名（參照
# 證實、事件名推定），其餘程序為模組+序號推定；模組↔表單由事件
# 參照投票證實，無票模組標全域/BAS 推定。完成度七元件權重同 VB1，
# 分母定義見 README 第七輪；描述子元件計身分對應並另報真名率，
# 不以身分名冒充原名。
# ===========================================================================

VB2_STRING_TOKEN = 0x3714
VB3_STRING_TOKEN = 0x389A
VB23_ENDPROC = (0x0E5E, 0x0E5B)
# VB3 BOS：描述字表掃描定案入口（imm 為 0x400 倍數，vb3_format.md §4）
# 中未入原型 SEMANTICS 者，及帶 operand 的 BOS_LABEL（推定）。
VB3_SEMANTICS_EXTRA = {
    0x0E5E: ("PROC", "END_PROC（mov si,FFFF）"),
    0x0E5B: ("PROC", "END_PROC2（mov ax,9）"),
    0x48FD: ("BOS", "BOS（敘述邊界，描述字入口 imm 3800）"),
    0x4900: ("BOS", "BOS（敘述邊界，描述字入口 imm 3400）"),
    0x4903: ("BOS", "BOS（敘述邊界，描述字入口 imm 3000）"),
    0x4916: ("BOS", "BOS（敘述邊界，描述字入口 imm 2800）"),
    0x491C: ("BOS", "BOS（敘述邊界，描述字入口 imm 2000）"),
    0x4932: ("BOS", "BOS（敘述邊界，描述字入口 imm 1000）"),
    0x4948: ("BOS", "BOS（敘述邊界，描述字入口 imm 0000）"),
    0x4965: ("BOS", "BOS_LABEL（add si,4，帶行號/錯誤資訊，推定）"),
}
VB3_SEMANTICS.update(VB3_SEMANTICS_EXTRA)
# 第八輪 Tier A（handler 證實，work_v8/handlers/report.md）：
# runtime dispatch id 系統定案 &/Chr$/Mid$；Variant 運算子表定案；
# 參照載入族/For Integer/Single 常數與運算/比較方向修正。
VB2_LABELS.update({
    0x3BC1: 'STR_CONCAT', 0x678D: 'CHR_FN', 0x2A87: 'LOAD_GLOBAL_VARIANT_C',
    0x2A81: 'LOAD_GLOBAL_VARIANT_D', 0x360B: 'PUSH_SINGLE_1',
    0x39E8: 'FADD_SINGLE', 0x0729: 'LOAD_ARRAY_ELEM_E',
    0x007B: 'LOAD_ARRAY_ELEM_F', 0x0055: 'LOAD_ARRAY_ELEM_G',
    0x0D09: 'IF_BRANCH_DUP', 0x0DA1: 'STACK_CLEANUP2',
    0x3659: 'PUSH_0', 0x3856: 'NOT_INT', 0x321B: 'LOAD_GLOBAL_ADDR_C',
    0x3164: 'LOAD_GLOBAL_VALUE', 0x3820: 'CMP_GE2_INT',
    0x0F1C: 'PUSH_TYPE_8003', 0x6872: 'MID_FN', 0x3F56: 'VARIANT_ADD',
    0x3FD0: 'VARIANT_SUB',
})
VB3_SEMANTICS.update({
    0x3D47: ('STRING', 'STR_CONCAT（字串串接 &，dispatch id32 證實）'),
    0x74C9: ('STRING', 'CHR_FN（Chr$，dispatch id6 證實）'),
    0x75BC: ('STRING', 'MID_FN（Mid$，dispatch id10 證實）'),
    0x4CA8: ('LOAD', 'LOAD_PROP_REF（物件/屬性參照載入 operand[1,desc]）'),
    0x4EB0: ('LOAD', 'GET_PROP_IDX（索引屬性參照 kind 0x13）'),
    0x4FC3: ('DIM', 'DIM_LOCAL_C（DIM_LOCAL 等效 identity）'),
    0x2F3B: ('STORE', 'STORE_LOCAL_INT_C（pop [bp+di]）'),
    0x2F74: ('STORE', 'STORE_LOCAL_SINGLE（fstps [bp+di]）'),
    0x1A7E: ('LOOP', 'FOR_SETUP_INT（For Integer 設定 pop3）'),
    0x1C8A: ('LOOP', 'NEXT_INT（For Next Integer）'),
    0x31C2: ('LOAD', 'LOAD_GLOBAL_ADDR_C（全域位址載入）'),
    0x4A7F: ('LOAD', 'LOAD_LOCAL_DESC_FAR（本機描述子 far 參照）'),
    0x3200: ('LOAD', 'LOAD_LOCAL_ADDR_C（本機位址載入）'),
    0x2CC4: ('LOAD', 'LOAD_DESC_C（描述子參照載入）'),
    0x2CF0: ('LOAD', 'LOAD_DESC_SINGLE（flds [bp+di]）'),
    0x37D8: ('PUSH', 'PUSH_SINGLE_10（Single 常數 10）'),
    0x379A: ('PUSH', 'PUSH_SINGLE_2（Single 常數 2）'),
    0x3C3D: ('ARITH', 'FCMP_GT（Single 比較 >，ja 證實）'),
    0x3C76: ('ARITH', 'FCMP_LT（Single 比較 <，jb 證實）'),
    0x3B89: ('ARITH', 'FDIV_SINGLE（fdivrp）'),
    0x3B80: ('ARITH', 'FMUL_SINGLE（fmulp）'),
    0x6823: ('COERCE', 'SINGLE_TO_STACK（Single 存堆疊槽 identity）'),
    0x4160: ('COERCE', 'VARIANT_MUL（Variant *，dx 表證實）'),
    0x40DF: ('COERCE', 'VARIANT_ADD（Variant +，dx 表證實）'),
    0x416A: ('COERCE', 'VARIANT_SUB（Variant -，dx 表證實）'),
})
# 第九輪 Tier A（work_v9/methods/report.md）：dispatch 字串族身分定案
# （id19=Left$/24=Right$/38=String$(n,string)，與第八輪推定相反）、
# Variant Or/比較族、4468/42C6 實為 Variant =（舊 BOOL_COERCE 誤名）、
# Declare frame 整族 identity、method vtable30、ADJ_SP 6819。
# Tier B：Str$ id45 身分推定、圖形 frame 語意推定，渲染明標不計 restored。
VB2_LABELS.update({
    0x6820: 'LEFT_FN', 0x68A5: 'RIGHT_FN', 0x68BA: 'SPACE_FN',
    0x6946: 'STRING_FN_CODE', 0x694C: 'STRING_FN_STR',
    0x6864: 'LTRIM_FN', 0x68AB: 'LTRIM_FN', 0x68B4: 'RTRIM_FN',
    0x684A: 'LEN_FN', 0x68C0: 'STR_FN_GUESS',
    0x4171: 'VARIANT_OR', 0x40F5: 'VARIANT_XOR',
    0x4107: 'VARIANT_EQV', 0x4138: 'VARIANT_IMP',
    0x42C6: 'VARIANT_EQ_CMP', 0x42D8: 'VARIANT_NE_CMP',
    0x42EA: 'VARIANT_LE_CMP', 0x42FC: 'VARIANT_LT_CMP',
    0x430E: 'VARIANT_GE_CMP', 0x4320: 'VARIANT_GT_CMP',
    0x49B5: 'CALL_METHOD', 0x4875: 'CALL_METHOD_VT30',
})
VB3_SEMANTICS.update({
    0x756A: ('STRING', 'LEFT_FN（Left$，dispatch id19 thunk 證實）'),
    0x75EF: ('STRING', 'RIGHT_FN（Right$，dispatch id24 thunk 證實）'),
    0x7604: ('STRING', 'SPACE_FN（Space$，dispatch id36 證實）'),
    0x7690: ('STRING', 'STRING_FN_CODE（String$(n,code)，id37 證實）'),
    0x7696: ('STRING', 'STRING_FN_STR（String$(n,string)，id38 證實）'),
    0x75F5: ('STRING', 'LTRIM_FN（LTrim$，dispatch id21 證實）'),
    0x75FE: ('STRING', 'RTRIM_FN（RTrim$，dispatch id30 證實）'),
    0x7594: ('STRING', 'LEN_FN（Len，dispatch id9 證實）'),
    0x760A: ('STRING', 'STR_FN_GUESS（Str$/CStr 推定，Tier B）'),
    0x4312: ('COERCE', 'VARIANT_OR（Variant Or，handler or 入堆疊）'),
    0x4293: ('COERCE', 'VARIANT_XOR（Variant Xor，樣本 occ 0）'),
    0x42A6: ('COERCE', 'VARIANT_EQV（Variant Eqv，樣本 occ 0）'),
    0x42E7: ('COERCE', 'VARIANT_IMP（Variant Imp，樣本 occ 0）'),
    0x42D3: ('COERCE', 'VARIANT_NOT（Variant Not，樣本 occ 0）'),
    0x4468: ('COERCE', 'VARIANT_EQ_CMP（Variant =，舊 BOOL_COERCE 誤名）'),
    0x447A: ('COERCE', 'VARIANT_NE_CMP（Variant <>）'),
    0x449E: ('COERCE', 'VARIANT_LT_CMP（Variant <）'),
    0x44C2: ('COERCE', 'VARIANT_GT_CMP（Variant >）'),
    0x6819: ('CALL', 'ADJ_SP（lods; add sp,ax，Declare 省略引數槽）'),
    0x4A23: ('CALL', 'CALL_METHOD_VT30（vtable offset 0x30 method）'),
    0x4B61: ('CALL', 'CALL_METHOD（operand 5 words，method 引數模型）'),
    0x2328: ('CALL', 'GRAPHICS_COORD_B（座標對槽 0x32 型別變體，Tier B）'),
    0x22F6: ('CALL', 'GRAPHICS_COORD_10_B（座標對槽 0x10 變體，Tier B）'),
    0x2300: ('CALL', 'GRAPHICS_COORD_10_C（座標對槽 0x10 變體，Tier B）'),
    0x230A: ('CALL', 'GRAPHICS_COORD_10_D（座標對槽 0x10 變體，Tier B）'),
    0x231E: ('CALL', 'GRAPHICS_COORD_32_B（座標對槽 0x32 變體，Tier B）'),
    0x2332: ('CALL', 'GRAPHICS_COORD_32_C（座標對槽 0x32 變體，Tier B）'),
})
# VB2 BOS 家族區（handler 區段分類，推定）與型別標記 token
VB2_BOS_RANGE = (0x4700, 0x4827)
VB3_BOS_RANGE = (0x4800, 0x49D0)
VB2_TYPE_TOKENS = {0x0EB0, 0x11D5, 0x35E1, 0x35E4, 0x35E7}
VB3_TYPE_TOKENS = {0x0EB0, 0x11C3, 0x0F1C}
# 描述子 operand 分母集合（LOAD/STORE/PROP 類，依語意標籤前綴判定，
# 見 _vb23_is_descriptor_op）；呼叫分母集合：
VB2_CALL_TOKENS = {0x55F6, 0x55F9, 0x55C0}   # 真呼叫（直A/直B/間接）
VB3_CALL_TOKENS = {0x62DD, 0x62E0, 0x62A7}   # 真呼叫（第六輪誤把陣列
# 家族 {00CC,006A,0609,050F,0481,024A,0425,007E} 當呼叫，本輪修正）


def _unsupported_report(ne, vb_runtime, runtime_info, runtime_warning):
    """非 VBRUN100/200/300：短路回傳，完成度 0，不跑 VB1 管線冒充。"""
    components = {name: {"weight": w, "value": 0.0} for name, w in (
        ("程序切分", 0.15), ("token 對齊解碼", 0.20),
        ("token 語意命名", 0.15), ("型別/BOS 分類", 0.10),
        ("描述子/符號對應", 0.15), ("呼叫/Declare", 0.10),
        ("偽 Basic 還原", 0.15))}
    project = None
    for res in ne.resources:
        if res["type"] == "RCDATA":
            info = parse_project_info(ne.resource_bytes(res))
            if info["files"]:
                project = info
                break
    return {
        "vb_version": None, "vb_runtime_import": vb_runtime,
        "is_vb1": False, "supported": False,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(), "project": project, "runtime": runtime_info,
        "skipped_resources": [], "modules": [], "naming": None,
        "proc_names": {}, "totals": {},
        "completion": {"percent": 0.0, "components": components},
    }


def _vb2_family(tok):
    """VB2 家族分類（推定，依 handler 區段；proto_vb2.family）。"""
    if 0x4700 <= tok <= 0x4827:
        return "BOS_FAMILY"
    if 0x3500 <= tok <= 0x36FF:
        return "CONST/TYPE_DESC_FAMILY"
    if 0x3700 <= tok <= 0x3AFF:
        return "ARITH/CMP_FAMILY"
    if 0x3B00 <= tok <= 0x42FF:
        return "VARIANT/STRING_RUNTIME_FAMILY"
    if 0x4800 <= tok <= 0x4DFF:
        return "PROP/CTL_FAMILY"
    if tok <= 0x0FFF:
        return "ARRAY_FAMILY"
    if 0x0D00 <= tok <= 0x1FFF:
        return "BRANCH/FOR_FAMILY"
    if 0x2A00 <= tok <= 0x32FF:
        return "LOAD/STORE_FAMILY"
    if 0x3300 <= tok <= 0x34FF:
        return "BRANCH/END_FAMILY"
    if 0x5000 <= tok <= 0x5FFF:
        return "CALL/LOCAL_FAMILY"
    if 0x6600 <= tok <= 0x68FF:
        return "RUNTIME_DISPATCH_FAMILY"
    return None


def vb23_token_semantics(version, tok):
    """回傳 (mnemonic, 說明, is_family)；未知回 (None, None, False)。"""
    if version == 2:
        if tok in VB2_LABELS:
            return VB2_LABELS[tok], "VB2 handler 反組譯定案（vb2_format.md）", False
        fam = _vb2_family(tok)
        if fam:
            return fam, "VB2 家族分類（推定，依 handler 區段）", True
        return None, None, False
    entry = VB3_SEMANTICS.get(tok)
    if entry:
        # 助記符取說明首段（原型表為 (類別, 助記符/說明)）
        mnemonic = re.split(r"[（\s]", entry[1], 1)[0]
        return mnemonic, entry[1], False
    return None, None, False


def _insn_len_vb2(code, pc):
    """x86-16 指令長度：共用 insn_len，補 VB2 handler 用到的形態
    （proto_vb2.insn）。"""
    i = pc
    seg = None
    while i < len(code) and code[i] in (0x26, 0x2E, 0x36, 0x3E,
                                        0xF0, 0xF2, 0xF3):
        if code[i] in (0x26, 0x2E, 0x36, 0x3E):
            seg = code[i]
        i += 1
    if i >= len(code):
        return None
    op = code[i]
    if op == 0x9A:
        return (i + 5 - pc, "farcall", seg)
    if op == 0xEA:
        return (i + 5 - pc, "farjmp", seg)
    if op in (0xC4, 0xC5):
        n = _modrm_len(code, i + 1)
        return None if n is None else (i + 1 + n - pc, "leslds", seg)
    if op in (0xE0, 0xE1, 0xE2, 0xE3):
        return (i + 2 - pc, "loop", code[i + 1])
    if op in (0x98, 0x99):
        return (i + 1 - pc, "one_byte", op)
    if op == 0x8F:
        n = _modrm_len(code, i + 1)
        return None if n is None else (i + 1 + n - pc, "pop_rm", code[i + 1])
    if op == 0x82:
        n = _modrm_len(code, i + 1)
        return None if n is None else (i + n + 2 - pc, "grp1_imm8", 0)
    if op in (0xD4, 0xD5):
        return (i + 2 - pc, "aad_aam", code[i + 1])
    return insn_len(code, pc)


class Vb23Handler:
    """VB2/VB3 runtime interpreter segment + operand 長度模擬。

    VB2 模擬依 proto_vb2.simulate（跟隨 near jmp、call 只掃 callee
    SI 推進前綴、dispatch helper 停止）；VB3 依 proto_vb3，沿用
    VB1 HandlerTable._simulate + VB3_OVERRIDE。override 表分版，
    每條證據見格式報告。"""

    # VB2：呼叫後不再回到 NEXT 的 runtime dispatch helper
    VB2_DISPATCH = {0x6C07, 0x6C1B, 0x6BEE, 0x6BF3}

    def __init__(self, dll_data, version):
        self.version = version
        ne = NEFile(dll_data, VB_RUNTIME_FILES[version])
        best, best_seg = -1, None
        for seg in ne.segments:
            if seg["is_code"]:
                cnt = ne.segment_bytes(seg).count(b"\x26\xad\xff\xe0")
                if cnt > best:
                    best, best_seg = cnt, seg
        self.seg = best_seg
        self.code = ne.segment_bytes(best_seg) if best_seg else b""
        self.next_count = best
        self._cache = {}
        self._vb1_sim = HandlerTable(dll_data) if version == 3 else None

    @property
    def string_token(self):
        return VB2_STRING_TOKEN if self.version == 2 else VB3_STRING_TOKEN

    def operand_len(self, token):
        """回傳 operand bytes 數，或 "string"（inline 字串記錄）。"""
        if token == self.string_token:
            return "string"
        override = VB2_OVERRIDE if self.version == 2 else VB3_OVERRIDE
        if token in override:
            return override[token]
        if token in self._cache:
            return self._cache[token]
        if self.version == 2:
            result = self._simulate_vb2(token)
        else:
            result = self._vb1_sim._simulate(token)
        self._cache[token] = result
        return result

    def _simulate_vb2(self, tok, max_steps=160):
        code = self.code
        pc, si, seen = tok, 0, set()
        for _ in range(max_steps):
            if pc < 0 or pc >= len(code) or pc in seen:
                break
            seen.add(pc)
            if code[pc:pc + 4] == b"\x26\xad\xff\xe0":      # NEXT
                break
            if code[pc:pc + 3] == b"\x26\x8b\x34":          # mov si,es:[si]
                si += 2
                pc += 3
                continue
            r = _insn_len_vb2(code, pc)
            if r is None:
                break
            ln, cls, det = r
            nxt = pc + ln
            if cls == "lodsw" and det == 0x26:
                si += 2
            elif cls == "lodsb" and det == 0x26:
                si += 1
            elif cls == "inc_r" and det == 6:
                si += 1
            elif cls == "dec_r" and det == 6:
                si -= 1
            elif cls == "add_si":
                si += det
            elif cls == "sub_si":
                si -= det
            elif cls == "call":
                tgt = nxt + det
                if tgt in self.VB2_DISPATCH:
                    break
                cp, cseen = tgt, 0
                while 0 <= cp < len(code) and cseen < 8:
                    if code[cp:cp + 4] == b"\x26\xad\xff\xe0":
                        break
                    cr = _insn_len_vb2(code, cp)
                    if cr is None:
                        break
                    cln, ccls, cdet = cr
                    if ccls == "lodsw" and cdet == 0x26:
                        si += 2
                    elif ccls == "lodsb" and cdet == 0x26:
                        si += 1
                    elif ccls == "inc_r" and cdet == 6:
                        si += 1
                    elif ccls == "dec_r" and cdet == 6:
                        si -= 1
                    elif ccls == "add_si":
                        si += cdet
                    elif ccls == "sub_si":
                        si -= cdet
                    else:
                        break
                    cp += cln
                    cseen += 1
                pc = nxt
                continue
            elif cls in ("jmp", "jmp8"):
                pc = nxt + det
                continue
            elif cls in ("ret", "ret_imm", "farcall", "farjmp",
                         "jmp_rm", "call_rm"):
                break
            elif cls == "mov_r16_imm" and code[pc] == 0xBE:  # mov si,imm
                break
            pc = nxt
        return si


def _vb23_parse_name_list(data):
    """表單名稱清單 RCDATA：Pascal 字串串列，首名為表單名、其餘控制項名；
    空名（單一 00）為控制項陣列元素/未命名物件，保留為 ''。
    清單總數 = 表單定義 count+1（VB2 44/44、VB3 44/44 驗證）。"""
    names, pos = [], 0
    while pos < len(data) and any(data[pos:]):
        ln = data[pos]
        if ln == 0:
            names.append("")
            pos += 1
            continue
        if pos + 1 + ln > len(data):
            break
        try:
            s = data[pos + 1:pos + 1 + ln].decode("ascii")
        except UnicodeDecodeError:
            break
        if not all(32 <= ord(c) < 127 for c in s):
            break
        names.append(s)
        pos += 1 + ln
    return names


def _vb23_parse_forms(ne, version):
    """回傳 (forms, project, global_rcdata, skipped)。
    forms: [{rcdata_id, name, controls(含空名), count_byte}]"""
    magic = b"\xff\xcc\x2b\x00" if version == 2 else b"\xff\xcc\x2c\x00"
    project = None
    global_blob = None
    form_defs = {}
    name_lists = {}
    skipped = []
    for res in ne.resources:
        if res["type"] != "RCDATA" or res["length"] == 0:
            continue                      # VB3 id0 幻影項略過
        blob = ne.resource_bytes(res)
        if res["id"] == 1:
            project = parse_project_info(blob)
        elif res["id"] == 2:
            global_blob = blob
        elif blob[:4] == magic:
            form_defs[res["id"]] = blob
        elif res["id"] > 2:
            names = _vb23_parse_name_list(blob)
            if names:
                name_lists[res["id"]] = names
            else:
                skipped.append({"rcdata_id": res["id"], "size": len(blob),
                                "reason": "非表單定義/名稱清單 RCDATA"})
    forms = []
    for rid in sorted(form_defs):
        names = name_lists.get(rid + 1) or []
        blob = form_defs[rid]
        forms.append({
            "rcdata_id": rid,
            "name": names[0] if names else None,
            "controls": names[1:],
            "count_byte": blob[4] if len(blob) > 4 else None,
            "name_count": len(names),
        })
    return forms, project, global_blob, skipped


def _vb23_declare_strings(global_blob):
    """id2 Declare 池內的 DLL/函式名（第七輪池格式定案，見
    _vb23_parse_declare_pool）；無池回傳 []。保留相容介面。"""
    pool = _vb23_parse_declare_pool(global_blob)
    if not pool:
        return []
    out = []
    for r in pool["records"]:
        if r["name"] not in out:
            out.append(r["name"])
    return out


# --- 第七輪：seg3 描述子（重定位定錨，VB2/VB3 統一 56B 記錄）---
# 證據：work_v7/descriptor/report.md、work_v7/calls/report.md。
# seg3 = 8B header + 64B 全域/模組描述子 + 每模組 56B 程序描述子表；
# NE 重定位 offset = 程序表首筆 + 38（w19 code segment selector 欄）。
# 程序記錄判準 w11=self+1、w7 低 byte=0x34、w20=0x0FFD/0x0FFE；
# 外部（Declare）記錄判準 w7 低 byte=0x0C、w27=0x0100、w11=w10、
# w6 屬已知集合。第六輪 VB3 表起點比真記錄起點晚 36 bytes，本輪修正。

_VB23_EXT_W6 = {1, 0x102, 0x202, 0x402, 0x602, 0x702, 0x801}
# 陣列元素存取家族（handler 證實，非呼叫；VB2/VB3 共用低位址）
VB23_ARRAY_TOKENS = {0x006A, 0x007E, 0x00CC, 0x00E0, 0x024A, 0x0425,
                     0x0481, 0x050F, 0x0609}
VB23_DIRECT_CALL_TOKENS = {2: {0x55F6, 0x55F9}, 3: {0x62DD, 0x62E0}}
VB23_INDIRECT_CALL_TOKEN = {2: 0x55C0, 3: 0x62A7}


def _vb23_scan_seg3_records(seg3, version):
    """全掃描 seg3 程序/外部描述子記錄。回傳 (proc_recs, ext_recs)，
    皆 {desc_off: words list}。"""
    want20 = 0x0FFD if version == 2 else 0x0FFE
    proc_recs, ext_recs = {}, {}
    for off in range(0, len(seg3) - 55, 2):
        w = struct.unpack_from("<28H", seg3, off)
        if w[11] == off + 1 and (w[7] & 0xFF) == 0x34 and w[20] == want20:
            proc_recs[off] = list(w)
        elif (w[7] & 0xFF) == 0x0C and w[27] == 0x0100 \
                and w[6] in _VB23_EXT_W6 and w[11] == w[10]:
            ext_recs[off] = list(w)
    return proc_recs, ext_recs


def _vb23_parse_seg3(ne, version, proc_counts):
    """回傳 dict：modules {seg: {table, module_desc_off, module_ok,
    module_words, procs[{desc_off, code_off, next_code_off, words}]}},
    desc_owner {desc_off: (seg, proc_index)}, proc_records, ext_records。
    proc_counts: {segment: 程序數}。"""
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    proc_recs, ext_recs = _vb23_scan_seg3_records(seg3, version)
    rel = {}
    if len(ne.segments) >= 3:
        for r in _vb23_relocations(ne, ne.segments[2]):
            rel[r["target_seg"]] = r["off"] - 38
    modules, desc_owner = {}, {}
    for seg_idx, table in sorted(rel.items()):
        cnt = proc_counts.get(seg_idx, 0)
        procs = []
        for i in range(cnt):
            off = table + i * 56
            if off + 56 > len(seg3):
                break
            w = struct.unpack_from("<28H", seg3, off)
            procs.append({"desc_off": off, "words": list(w),
                          "code_off": w[12], "next_code_off": w[18]})
            desc_owner[off] = (seg_idx, i)
        mod_off = table - 64
        mod_words = (list(struct.unpack_from("<32H", seg3, mod_off))
                     if 0 <= mod_off and mod_off + 64 <= len(seg3) else None)
        # 模組描述子有效性：w0=0x16 且（w13=程序數或 w11 flags 型式）；
        # 少數模組前有額外描述子插入（VBX/UDT/Declare 推定），明標異常。
        mod_ok = bool(mod_words) and mod_words[0] == 0x16 and (
            mod_words[13] == cnt or (mod_words[11] & 0x80) != 0)
        modules[seg_idx] = {"table": table, "module_desc_off": mod_off,
                            "module_words": mod_words, "module_ok": mod_ok,
                            "procs": procs}
    return {"seg3_len": len(seg3), "modules": modules,
            "desc_owner": desc_owner, "proc_records": proc_recs,
            "ext_records": ext_recs}


def _vb23_seg3_vb2(seg3, proc_counts):
    """相容介面（第六輪）：以程序記錄掃描分組。proc_counts 為各模組
    程序數清單。第七輪主流程改用 _vb23_parse_seg3（重定位定錨）。"""
    proc_recs, _ = _vb23_scan_seg3_records(seg3, 2)
    offs = sorted(proc_recs)
    groups, pos = [], 0
    for cnt in proc_counts:
        cur = []
        for off in offs[pos:pos + cnt]:
            w = proc_recs[off]
            cur.append({"desc_off": off, "code_off": w[12],
                        "next_code_off": w[18], "words": w})
        pos += cnt
        groups.append(cur)
    return groups


def _vb23_seg3_vb3(ne):
    """相容介面（第六輪簽名）：回傳 {code_segment: [程序描述子]}，
    第七輪已修正記錄起點（第六輪晚 36 bytes）。"""
    info = _vb23_parse_seg3(ne, 3, {})
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    out = {}
    for seg_idx, mod in info["modules"].items():
        descs = []
        # 筆數未知時掃到判準不符為止（上限防呆）
        for i in range(4096):
            off = mod["table"] + i * 56
            if off not in info["proc_records"]:
                break
            w = info["proc_records"][off]
            descs.append({"desc_off": off, "code_off": w[12],
                          "next_code_off": w[18], "words": w})
        out[seg_idx] = descs
    return out


def _vb23_relocations(ne, seg):
    """NE 重定位表：緊跟 segment 資料之後（flags & 0x100）。"""
    if not (seg["flags"] & 0x0100):
        return []
    p = seg["file_off"] + seg["length"]
    if p + 2 > len(ne.data):
        return []
    cnt = struct.unpack_from("<H", ne.data, p)[0]
    out = []
    for i in range(cnt):
        if p + 2 + i * 8 + 8 > len(ne.data):
            break
        typ, flg, off, tgt, ordv = struct.unpack_from(
            "<BBHHH", ne.data, p + 2 + i * 8)
        out.append({"type": typ, "flags": flg, "off": off,
                    "target_seg": tgt, "ord": ordv})
    return out


# --- 第七輪：Declare 字串池（id2）---
def _vb23_parse_declare_pool(blob):
    """解析 id2 Declare 字串池：[len u8][name][link u16][00] 串列；
    DLL 名以 '.' 結尾或含 .DLL，其後函式名歸屬該 DLL 直到下一個 DLL；
    池尾哨兵 link=0x48。回傳 {pool_start, records, dlls, functions}
    或 None。逐參數型別/Alias 欄位未解（不冒充）。"""
    if not blob:
        return None
    best = None
    for start in range(0, len(blob) - 8):
        recs, pos = [], start
        while pos + 1 <= len(blob):
            ln = blob[pos]
            if ln < 2 or ln > 40 or pos + 1 + ln + 3 > len(blob):
                break
            name_b = blob[pos + 1:pos + 1 + ln]
            if not all(32 <= b < 127 for b in name_b):
                break
            name = name_b.decode("latin1")
            if not all(c.isalnum() or c in "._" for c in name):
                break
            link = struct.unpack_from("<H", blob, pos + 1 + ln)[0]
            is_dll = name.endswith(".") or ".dll" in name.lower()
            recs.append({"off": pos, "name": name, "link": link,
                         "is_dll": is_dll})
            pos += 1 + ln + 3
            if link == 0x48:
                break
        if len(recs) >= 2 and recs[0]["is_dll"] and \
                any(not r["is_dll"] for r in recs):
            if best is None or len(recs) > len(best["records"]):
                best = {"pool_start": start, "records": recs}
    if best is None:
        return None
    dlls, funcs, cur = [], [], None
    for r in best["records"]:
        if r["is_dll"]:
            cur = r["name"]
            dlls.append(r["name"])
        else:
            funcs.append({"dll": cur, "name": r["name"],
                          "off": r["off"], "link": r["link"]})
    best["dlls"] = dlls
    best["functions"] = funcs
    return best


# --- 第七輪：表單屬性/控制項記錄/事件參照 ---
def _vb23_form_strings(stream):
    out, i = [], 0
    while i < len(stream) - 2:
        if stream[i] == 0xFF and stream[i + 1] in (0, 3, 4, 9):
            ln = stream[i + 2]
            txt = stream[i + 3:i + 3 + ln]
            if ln and len(txt) == ln and all(32 <= c < 127 for c in txt):
                out.append((i, stream[i + 1], txt.decode("ascii")))
                i += 3 + ln
                continue
        i += 1
    return out


def _vb23_control_geometry(stream):
    """幾何型式 [04|05] 後接 4×u16 twips（推定 Left/Top/Width/Height）。"""
    for i in range(len(stream) - 9):
        if stream[i] in (4, 5) and i + 9 <= len(stream):
            vals = struct.unpack_from("<4H", stream, i + 1)
            if all(0 <= v <= 30000 for v in vals) and vals[2] > 0 \
                    and vals[3] > 0 and sum(1 for v in vals if v) >= 3:
                if i == 0 or stream[i - 1] < 0x20 or stream[i - 1] == 0:
                    return list(vals)
    return None


def _vb23_classify_control(stream):
    """依串流型式推定控制項類別（推定，明標）。"""
    strs = _vb23_form_strings(stream)
    if strs and strs[0][1] == 9:
        return "VBX:" + strs[0][2]
    if strs and strs[0][1] == 4 and strs[0][0] <= 2:
        return "VBX:" + strs[0][2]
    if stream[:2] == b"\x04\xff" and 0x11 in stream:
        return "CommandButton（推定）"
    if stream[:2] == b"\x06\xff":
        return "OptionButton（推定）"
    if stream[:2] == b"\x01\xff":
        return "Label（推定）"
    if stream[:2] == b"\x0b\xff":
        return "Timer（推定）"
    if stream[:2] == b"\x00\xff":
        return "PictureBox（推定）"
    if stream[:2] == b"\x08\xff":
        return "ListBox（推定）"
    return "未知類別"


def _vb23_event_name(cls, ff_byte, is_menu=False):
    """事件名推定（caption/類別/行為證據）；參照到哪個程序是已證實，
    事件名本身推定，明標。"""
    if is_menu:
        return "Click"
    if cls.startswith("Timer"):
        return "Timer"
    if cls.startswith(("CommandButton", "OptionButton")):
        return "Click"
    return f"event_ff{ff_byte:02x}"


def _vb23_parse_form_details(ne, version, forms, desc_owner):
    """為 forms 補 caption/幾何/控制項記錄/事件參照（原地更新並回傳）。
    控制項記錄鏈 [01|03][len][00 00 00][index][00][串流]，總長 len+1；
    事件參照 = 串流中 ff<event_index> <proc_desc_off+1 u16>；
    選單事件 ff01 同格式（caption 鄰近抽出，控制項名未對到）。"""
    magic = b"\xff\xcc\x2b\x00" if version == 2 else b"\xff\xcc\x2c\x00"
    by_id = {f["rcdata_id"]: f for f in forms}
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        if blob[:4] != magic or res["id"] not in by_id:
            continue
        form = by_id[res["id"]]
        count = blob[4] if len(blob) > 4 else 0
        actual = struct.unpack_from("<I", blob, 5)[0] + 5 \
            if len(blob) >= 9 else len(blob)
        actual = min(actual, len(blob))
        form["field9"] = struct.unpack_from("<H", blob, 9)[0] \
            if len(blob) >= 11 else None
        head = blob[15:actual]
        form["caption"] = next(
            (t for _i, k, t in _vb23_form_strings(head[:400]) if k == 0),
            None)
        form_geom = None
        m = re.search(rb"\x05(.{16})", head[:300], re.S)
        if m:
            vals = struct.unpack("<4I", m.group(1))
            if all(v <= 60000 for v in vals) and vals[2] > 0:
                form_geom = list(vals)
        form["geometry"] = form_geom

        def header_at(i):
            return (i + 7 <= actual and blob[i] in (1, 3)
                    and blob[i + 2:i + 5] == b"\0\0\0" and blob[i + 6] == 0
                    and 0 < blob[i + 5] <= count and blob[i + 1] >= 8)

        best = []
        starts = [i for i in range(15, max(15, actual - 7)) if header_at(i)]
        for s in starts[:300]:
            recs, i = [], s
            while i < actual - 7:
                if header_at(i):
                    ln = blob[i + 1]
                    recs.append({"off": i, "mark": blob[i], "len": ln,
                                 "index": blob[i + 5],
                                 "stream": blob[i + 7:i + ln + 1]})
                    i += ln + 1
                else:
                    j = i + 1
                    while j < actual - 7 and not header_at(j):
                        j += 1
                    if j >= actual - 7:
                        break
                    i = j
            if len(recs) > len(best):
                best = recs
        controls, events = [], []
        for r in best:
            idx = r["index"]
            name = (form["controls"][idx - 1]
                    if 1 <= idx <= len(form["controls"]) else None)
            strs = _vb23_form_strings(r["stream"])
            caption = next((t for _i, k, t in strs if k == 0), None)
            font = None
            for fm in re.finditer(rb"\x0c(.)([ -~]{3,40})\x00",
                                  r["stream"], re.S):
                if fm.group(1)[0] == len(fm.group(2)):
                    font = fm.group(2).decode("ascii")
                    break
            cls = _vb23_classify_control(r["stream"])
            controls.append({"index": idx, "name": name, "caption": caption,
                             "class_guess": cls,
                             "geometry": _vb23_control_geometry(r["stream"]),
                             "font": font, "record_off": r["off"]})
            for i in range(len(r["stream"]) - 3):
                if r["stream"][i] == 0xFF:
                    v = struct.unpack_from("<H", r["stream"], i + 2)[0]
                    if v - 1 in desc_owner:
                        seg_idx, proc_idx = desc_owner[v - 1]
                        events.append({
                            "form": form["name"], "control_index": idx,
                            "control": name, "caption": caption,
                            "class_guess": cls, "ff": r["stream"][i + 1],
                            "event": _vb23_event_name(
                                cls, r["stream"][i + 1]),
                            "event_name_source": "推定（類別/caption/行為）",
                            "desc_off": v - 1, "seg": seg_idx,
                            "proc_index": proc_idx, "menu": False})
        for i in range(15, actual - 3):
            if blob[i] == 0xFF and blob[i + 1] == 1:
                v = struct.unpack_from("<H", blob, i + 2)[0]
                if v - 1 in desc_owner and not any(
                        e["desc_off"] == v - 1 and not e["menu"]
                        for e in events):
                    seg_idx, proc_idx = desc_owner[v - 1]
                    capm = None
                    for j in range(max(15, i - 40), i):
                        if blob[j] == 0x13 and blob[j + 1] == 0xFF \
                                and blob[j + 2] == 3:
                            ln = blob[j + 3]
                            txt = blob[j + 4:j + 4 + ln]
                            if len(txt) == ln and all(
                                    32 <= c < 127 for c in txt):
                                capm = txt.decode("ascii")
                    if capm is None:
                        continue
                    events.append({
                        "form": form["name"], "control_index": None,
                        "control": None, "caption": capm,
                        "class_guess": "Menu（推定）", "ff": 1,
                        "event": "Click",
                        "event_name_source": "推定（選單主事件）",
                        "desc_off": v - 1, "seg": seg_idx,
                        "proc_index": proc_idx, "menu": True})
        form["control_records"] = controls
        form["events"] = events
    for form in forms:
        form.setdefault("caption", None)
        form.setdefault("geometry", None)
        form.setdefault("control_records", [])
        form.setdefault("events", [])
        form.setdefault("field9", None)
    return forms


# --- 第七輪：描述子 operand 分類（身分對應 vs 真名對應分開報）---
def _vb23_descriptor_operand(insn):
    """描述子 operand 值（陣列/索引屬性取 operand[1]，其餘 operand[0]）。"""
    m = insn["mnemonic"] or ""
    ops = insn["operands"]
    if not ops:
        return None
    if m.startswith(("LOAD_ARRAY", "STORE_ARRAY", "GET_PROP_IDX",
                     "SET_PROP_IDX", "LOAD_PROP_REF")) and len(ops) >= 2:
        return ops[1]
    return ops[0]


def _vb23_classify_operand(mnemonic, value):
    """operand 分類（handler 定址證據）：
    heap_offset <0x8000 模組 descriptor heap byte offset（身分
    (segment, offset, token 型別)，原變數名不在 exe）；
    prop_id 0xC000+n 屬性/方法 ID（ID→名未定案）；
    control_index 0x8000+index 控制項索引（VB2，可對真名）；
    method_id_small 小整數方法 ID（推定）；special_ff 0xFFxx 未對應。"""
    if value is None:
        return "none"
    if value >= 0xF000:
        return "special_ff"
    if 0xC000 <= value < 0xD000:
        return "prop_id"
    if 0x8000 <= value < 0x9000:
        return "control_index"
    if value < 0x8000:
        if mnemonic in ("SET_PROP_DISPATCH", "GET_PROP_DISPATCH",
                        "SET_PROP_DESC", "GET_PROP_DESC_B",
                        "PROP_DISPATCH_C", "PROP_DISPATCH_8",
                        "STORE_DESC", "STORE_DESC_B") and value < 0x100:
            return "method_id_small"
        return "heap_offset"
    return "other_tag"




def _vb23_decode_segment(code, handler, version):
    """解碼一個 code segment token 串流。
    回傳 (instructions, desync_off_or_None)。
    handler=None（無/配錯 runtime）時回傳 ([], 0)：token 層未解碼。"""
    if handler is None:
        return [], 0
    insns = []
    pos = 0
    while pos + 2 <= len(code):
        tok = struct.unpack_from("<H", code, pos)[0]
        if tok >= len(handler.code):
            return insns, pos
        mnemonic, desc, is_family = vb23_token_semantics(version, tok)
        insn = {"off": pos, "token": tok, "mnemonic": mnemonic,
                "semantic": desc, "operands": [], "family": is_family}
        oplen = handler.operand_len(tok)
        if oplen == "string":
            if pos + 8 > len(code):
                return insns, pos
            a, b, ln = struct.unpack_from("<HHH", code, pos + 2)
            # VB2: a=4+round_up(len+1,2)，推進 4+a；VB3: a=total，推進 4+total
            advance = 4 + a
            if advance <= 0 or pos + advance > len(code) or \
                    pos + 8 + ln > len(code):
                return insns, pos
            insn["operands"] = [b, ln]
            insn["oplen"] = advance - 2
            insn["string"] = code[pos + 8:pos + 8 + ln].decode(
                "latin1", "replace")
            insns.append(insn)
            pos += advance
            continue
        if oplen < 0 or pos + 2 + oplen > len(code):
            return insns, pos
        insn["operands"] = [
            struct.unpack_from("<H", code, pos + 2 + 2 * k)[0]
            for k in range(oplen // 2)]
        if oplen % 2:
            insn["operand_odd_byte"] = code[pos + 2 + oplen - 1]
        insn["oplen"] = oplen
        insns.append(insn)
        pos += 2 + oplen
    if pos != len(code):
        return insns, pos
    return insns, None


def _vb23_split_procs(insns, code_len):
    """以 ENDPROC 對切分 token 串流。回傳 [{start,end,insns,endproc_ok}]，
    end 為 ENDPROC 對之後（或段尾）。"""
    procs, cur = [], []
    for insn in insns:
        cur.append(insn)
        if insn["token"] == VB23_ENDPROC[1] and len(cur) >= 2 and \
                cur[-2]["token"] == VB23_ENDPROC[0]:
            procs.append({"start": cur[0]["off"],
                          "end": insn["off"] + 2,
                          "insns": cur, "endproc_ok": True})
            cur = []
    if cur:
        procs.append({"start": cur[0]["off"], "end": code_len,
                      "insns": cur, "endproc_ok": False})
    return procs


# --- 偽 Basic 渲染（第七輪：handler 角色修正 + 持久堆疊/引數框 +
# Variant/For/Select/method 保守版，階段 3r；階段 4 家族/未知推定
# 分類不計 restored，避免灌水。證據 work_v7/pseudo/report.md）---
_VB23_BINOPS = {
    "ADD_INT": "+", "SUB_INT": "-", "MUL_INT": "*", "FMUL": "*",
    "FDIV": "/", "FADD_SINGLE": "+", "CMP_EQ_INT": "=", "CMP_EQ": "=",
    "CMP_EQ_INT_B": "=", "VARIANT_EQ": "=", "CMP_NE_INT": "<>",
    "CMP_LT_INT": "<", "AND_INT": "And", "OR_INT": "Or",
    # VB2 比較方向修正（handler 定案）：舊標籤 CMP_LE/CMP_GE 已更名
    # CMP_GT_INT/CMP_LT_INT_B（見 VB2_LABELS），此處防舊名殘留
    "CMP_LE_INT": ">", "CMP_GE_INT": "<", "CMP_GT_INT": ">",
    "CMP_LT_INT_B": "<", "CMP_GE2_INT": ">=", "STR_CONCAT": "&",
    "FMUL_SINGLE": "*", "FDIV_SINGLE": "/", "FCMP_GT": ">",
    "FCMP_LT": "<", "VARIANT_ADD": "+", "VARIANT_SUB": "-",
    "VARIANT_MUL": "*",
    # 第九輪：Variant 比較/邏輯族（handler jcc/or/xor 定案）
    "VARIANT_EQ_CMP": "=", "VARIANT_NE_CMP": "<>",
    "VARIANT_LE_CMP": "<=", "VARIANT_LT_CMP": "<",
    "VARIANT_GE_CMP": ">=", "VARIANT_GT_CMP": ">",
    "VARIANT_OR": "Or", "VARIANT_XOR": "Xor",
    "VARIANT_EQV": "Eqv", "VARIANT_IMP": "Imp",
}
_VB23_IDENTITY_PREFIX = ("TAG_", "TYPE_DESC", "PUSH_TYPE", "EXPR_MARK",
                         "END_MARK", "MARK_", "NOP", "COERCE_DISPATCH",
                         "INT_TO_", "SINGLE_TO_",
                         "VARIANT_DISPATCH", "STMT_MARK", "PROC_EPILOGUE",
                         "PROC_CLEANUP", "END_PROC", "LOCAL_CLEANUP",
                         "END_STMT", "BOS")
# 屬性 get/set/resolve（descriptor kind 定案）：
# 設定 kind 0x12、取值 kind 0x11 dispatch 8、參照解析 kind 0x11
_VB23_PROP_GET = {"GET_PROP_DISPATCH", "GET_PROP_DESC_B"}
_VB23_PROP_SET = {"SET_PROP_DISPATCH", "SET_PROP_DESC"}
_VB23_PROP_RESOLVE = {"RESOLVE_PROP_DESC", "RESOLVE_PROP_DESC_B"}
_VB23_ARRAY_LOAD_TOKENS = {0x006A, 0x007E, 0x0609, 0x0425, 0x050F, 0x0481}
_VB23_ARRAY_STORE_TOKENS = {0x00CC, 0x00E0, 0x024A}


def _vb23_desc_expr(mnemonic, operand, seg_idx=None, controls=None,
                    form_name=None, version=None):
    """描述子 operand 身分名：真名（控制項索引且表單已證實）>
    身分名（var_segN_xxxx / prop_nn / ctl_idx / local_/global_）>
    特殊標記。原變數名不在 exe，身分名不冒充原名。"""
    if operand is None:
        return "desc_????"
    if 0xC000 <= operand < 0xD000:
        return f"prop_{operand - 0xC000:02x}"
    if 0x8000 <= operand < 0x9000 and version == 3:
        return f"ctl_{operand - 0x8000}"   # 身分名，真名對應未證實
    if 0x8000 <= operand < 0x9000 and version == 2:
        idx = operand - 0x8000
        if idx == 0 and form_name:
            return form_name
        if controls and 1 <= idx <= len(controls) and controls[idx - 1]:
            return controls[idx - 1]
        return f"ctl_{idx}"
    if operand >= 0xF000:
        return f"special_{operand:04x}"
    if "LOCAL" in mnemonic:
        return f"local_{operand:04x}"
    if "GLOBAL" in mnemonic:
        return f"global_{operand:04x}"
    if seg_idx is not None:
        return f"var_seg{seg_idx}_{operand:04x}"
    return f"desc_{operand:04x}"


# --- 第九輪結構化第一期（work_v9/structure/report.md §3）---
# hammock If/Else/ElseIf + Label 保留 + For Integer 配對縮排。
# 在 _vb23_pseudo_proc 內部以 kept 敘述/parts/分支 mnemonic 做，
# 不做輸出文字後處理；restored 計數不因結構化改變（呈現層）。
_VB23_IF_RE = re.compile(r"^If \((.*)\) = False Then GoTo @(0x[0-9a-fA-F]+)$")
_VB23_GOTO_RE = re.compile(r"^GoTo @(0x[0-9a-fA-F]+)$")
_VB23_FOR_RE = re.compile(r"^For (\S+) = (.+) To (.+)$")
_VB23_NEXT_RE = re.compile(r"^Next(?: (\S+))?$")


def _vb23_structure(records, statements, kept, stmt_index_by_off):
    """records: [{parts,partial,off,notes,branch_mns}]（kept 順序）。
    回傳 (lines, stats Counter)。證據不足保留 GoTo+Label 並標原因；
    不推定 Exit/Select/Do（第一期範圍）。"""
    import bisect as _bisect
    stats = collections.Counter()
    kept_id = {id(stmt): i for i, (_b, stmt) in enumerate(kept)}
    ranges = []
    for n, (bos, stmt) in enumerate(statements):
        nxt = statements[n + 1][0] if n + 1 < len(statements) else None
        start = bos if bos is not None else (stmt[0]["off"] if stmt else 0)
        ranges.append((start, nxt, kept_id.get(id(stmt))))
    max_off = max((r["off"] for r in records), default=0)

    nodes = []
    stmt_first = {}
    for sidx, rec in enumerate(records):
        stmt_first[sidx] = len(nodes)
        bpos = 0
        for pidx, part in enumerate(rec["parts"]):
            node = {"stmt": sidx, "part": pidx, "text": part,
                    "partial": rec["partial"], "off": rec["off"],
                    "notes": rec["notes"] if pidx == 0 else [],
                    "kind": "plain", "cond": None, "target_off": None,
                    "mnemonic": None, "var": None}
            m = _VB23_IF_RE.match(part)
            if m:
                node.update(kind="if_goto", cond=m.group(1),
                            target_off=int(m.group(2), 16))
            elif _VB23_GOTO_RE.match(part):
                node.update(kind="goto",
                            target_off=int(_VB23_GOTO_RE.match(part).group(1), 16))
            elif _VB23_FOR_RE.match(part):
                node.update(kind="for_line",
                            var=_VB23_FOR_RE.match(part).group(1))
            elif _VB23_NEXT_RE.match(part):
                node.update(kind="next_line",
                            var=_VB23_NEXT_RE.match(part).group(1))
            elif part.startswith("Select Case "):
                node["kind"] = "select_case"
            elif part.startswith("' FOR") or part.startswith("' NEXT"):
                node["kind"] = "for_comment"
            if node["kind"] in ("if_goto", "goto", "select_case",
                                "for_comment", "for_line", "next_line"):
                if bpos < len(rec["branch_mns"]):
                    node["mnemonic"] = rec["branch_mns"][bpos]
                    bpos += 1
            nodes.append(node)
    n = len(nodes)

    def resolve(tgt):
        if tgt in stmt_index_by_off:
            return stmt_first[stmt_index_by_off[tgt]], "stmt_start"
        for start, nxt, kidx in ranges:
            if start <= tgt and (nxt is None or tgt < nxt):
                if kidx is None:
                    after = [i for i, (b, _s) in enumerate(kept)
                             if b is not None and b > tgt]
                    if after:
                        return stmt_first[after[0]], "dropped_stmt"
                    return n, "end"
                return stmt_first[kidx], "mid_stmt"
        if tgt > max_off:
            return n, "end"
        return None, "unresolved"

    for node in nodes:
        if node["target_off"] is not None:
            node["target"], node["target_kind"] = resolve(node["target_off"])
        else:
            node["target"], node["target_kind"] = None, None
    incoming = collections.defaultdict(list)
    for i, node in enumerate(nodes):
        if node["target"] is not None and node["kind"] in ("if_goto", "goto"):
            incoming[node["target"]].append(i)
    # (target, src) 排序表供區間交叉檢查（避免 O(n^2) 全掃）
    edges = sorted((t, s) for t, ss in incoming.items() for s in ss)
    edge_targets = [t for t, _s in edges]

    def crossing(src_lo, src_hi, tgt_lo, tgt_hi, allowed=()):
        lo = _bisect.bisect_left(edge_targets, tgt_lo)
        hi = _bisect.bisect_left(edge_targets, tgt_hi)
        for t, s in edges[lo:hi]:
            if src_lo <= s < src_hi and (s, t) not in allowed:
                return True
        return False

    def external_entry(lo, hi, interior_lo, interior_hi, allowed):
        lo_i = _bisect.bisect_left(edge_targets, interior_lo)
        hi_i = _bisect.bisect_left(edge_targets, interior_hi)
        for t, s in edges[lo_i:hi_i]:
            if (s, t) in allowed:
                continue
            if not (lo <= s < hi):
                return True
        return False

    unreachable_part = {i for i in range(1, n)
                        if nodes[i]["stmt"] == nodes[i - 1]["stmt"]
                        and nodes[i - 1]["kind"] == "goto"}
    consumed, retained = set(), {}
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))

    def else_join(i, hi):
        j = nodes[i]["target"]
        if j is None or not (i + 1 < j <= hi) or j - 1 <= i:
            return None
        prev = nodes[j - 1]
        if prev["kind"] != "goto" or prev["target"] is None:
            return None
        k = prev["target"]
        return (j, k) if j < k <= hi else None

    def check_region(i, j, k, hi):
        if external_entry(i, k, i + 1, k, allowed={(i, j)}):
            return "external_entry_into_body"
        if crossing(i + 1, j - 1 if k > j else j, j, k):
            return "crossing_then_to_else"
        if k > j and crossing(j, k, i + 1, j - 1):
            return "crossing_else_to_then"
        if crossing(i + 1, k, i, i + 1):
            return "branch_back_to_if_head"
        return None

    def goto_reason(i):
        node = nodes[i]
        if i in unreachable_part:
            return "unreachable_part"
        if node["target"] is None:
            return "target_unresolved"
        if node["target_kind"] == "mid_stmt":
            return "target_mid_stmt"
        if node["mnemonic"] in ("BRANCH_CLEANUP", "BRANCH_CLEAR_ERR",
                                "BRANCH_DESC43"):
            return "branch_semantics_unverified"
        if node["partial"]:
            return "partial_goto"
        return "user_goto_or_exit_unknown"

    def try_if(i, hi, depth):
        node = nodes[i]
        if i in unreachable_part:
            return None, i, "unreachable_part"
        if node["partial"]:
            return None, i, "partial_if"
        j = node["target"]
        if j is None:
            return None, i, "target_unresolved"
        if node["target_kind"] == "mid_stmt":
            return None, i, "target_mid_stmt"
        if j <= i:
            return None, i, "backward_if"
        if j > hi:
            return None, i, "target_outside_region"
        if j == i + 1:
            stats["structured_if_empty_then"] += 1
            stats[f"structured_depth_{min(depth, 4)}"] += 1
            return ("if", i, [], j), j, None
        ej = else_join(i, hi)
        if ej:
            j, k = ej
            bad = check_region(i, j, k, hi)
            if bad:
                return None, i, bad
            links = [(i, j)]
            else_start = j
            while else_start < k and \
                    nodes[else_start]["kind"] == "if_goto" and \
                    not nodes[else_start]["partial"] and \
                    else_start not in unreachable_part:
                ej2 = else_join(else_start, hi)
                if ej2 and ej2[1] == k:
                    links.append((else_start, ej2[0]))
                    consumed.add(ej2[0] - 1)
                    else_start = ej2[0]
                    continue
                if nodes[else_start]["target"] == k:
                    links.append((else_start, k))
                    else_start = k
                break
            consumed.add(j - 1)
            stats["structured_if_else"] += 1
            stats["structured_elseif_links"] += len(links) - 1
            stats[f"structured_depth_{min(depth, 4)}"] += 1
            if any(nodes[x]["partial"] for x in range(i + 1, min(k, n))):
                stats["structured_with_partial_body"] += 1
            then_trees = []
            for li_idx, (li, lj) in enumerate(links):
                then_end = lj - 1 if lj < k or li_idx < len(links) - 1 else lj
                if li_idx == len(links) - 1 and lj == k:
                    then_end = k
                then_trees.append((li, emit(li + 1, then_end, depth + 1),
                                   then_end, k))
            else_tree = emit(else_start, k, depth + 1) \
                if else_start < k else None
            return ("if_chain", then_trees, else_tree, k), k, None
        bad = check_region(i, j, j, hi)
        if bad:
            return None, i, bad
        stats["structured_if_then"] += 1
        stats[f"structured_depth_{min(depth, 4)}"] += 1
        if any(nodes[x]["partial"] for x in range(i + 1, min(j, n))):
            stats["structured_with_partial_body"] += 1
        return ("if", i, emit(i + 1, j, depth + 1), j), j, None

    def emit(lo, hi, depth):
        out, i = [], lo
        while i < hi:
            kind = nodes[i]["kind"]
            if kind == "if_goto":
                tree, nxt, reason = try_if(i, hi, depth)
                if tree is not None:
                    out.append(tree)
                    i = nxt
                    continue
                retained[i] = reason
                out.append(("retained", i))
                i += 1
                continue
            if kind == "for_line":
                m, d = None, 0
                for x in range(i + 1, hi):
                    if nodes[x]["kind"] == "for_line":
                        d += 1
                    elif nodes[x]["kind"] == "next_line":
                        if d == 0:
                            m = x
                            break
                        d -= 1
                if m is not None:
                    stats["for_paired"] += 1
                    if nodes[m].get("var") and \
                            nodes[m]["var"] != nodes[i].get("var"):
                        stats["for_var_mismatch"] += 1
                    out.append(("for", i, m, emit(i + 1, m, depth + 1)))
                    i = m + 1
                    continue
                stats["for_unpaired"] += 1
                out.append(("plain", i))
                i += 1
                continue
            if kind == "goto":
                if nodes[i]["target"] == i + 1 and \
                        i not in unreachable_part:
                    stats["goto_noop_consumed"] += 1
                    consumed.add(i)
                    i += 1
                    continue
                retained[i] = goto_reason(i)
                out.append(("retained", i))
                i += 1
                continue
            if kind == "select_case":
                stats["select_retained"] += 1
            out.append(("plain", i))
            i += 1
        return out

    tree = emit(0, n, 0)
    # 標籤需求：保留分支目標 + 空 Then 本體 GoTo join 目標
    label_targets = set()
    for i in retained:
        t = nodes[i]["target"]
        if t is not None and t not in consumed and \
                nodes[i]["target_kind"] != "mid_stmt":
            label_targets.add(t)

    def collect_empty_join(items):
        for item in items:
            if item[0] == "if_chain":
                for _li, body, _te, k in item[1]:
                    if not body:
                        label_targets.add(k)
                    collect_empty_join(body)
                if item[2]:
                    collect_empty_join(item[2])
            elif item[0] == "if":
                collect_empty_join(item[2])
            elif item[0] == "for":
                collect_empty_join(item[3])
    collect_empty_join(tree)

    # 統計
    for i, node in enumerate(nodes):
        stats[f"node_{node['kind']}"] += 1
        if node["kind"] == "if_goto":
            stats["if_goto_total"] += 1
            if not node["partial"]:
                stats["if_goto_restored_stmt"] += 1
        if node["kind"] == "goto":
            stats["goto_total"] += 1
    stats["structured_if"] = (stats["structured_if_then"] +
                              stats["structured_if_else"] +
                              stats["structured_elseif_links"] +
                              stats["structured_if_empty_then"])
    stats["retained_if"] = sum(1 for i in retained
                               if nodes[i]["kind"] == "if_goto")
    stats["retained_goto"] = sum(1 for i in retained
                                 if nodes[i]["kind"] == "goto")
    stats["retained_branch"] = len(retained)
    stats["branch_total"] = stats["if_goto_total"] + stats["goto_total"]
    for reason in retained.values():
        stats[f"retained_reason_{reason}"] += 1
    stats["label_defs"] = len(label_targets)
    stats["select_structured"] = 0
    # 樹遍歷驗證：每 node 恰出現一次或被消費，否則 fallback 平坦輸出
    seen = []

    def walk_seen(items):
        for item in items:
            if item[0] in ("plain", "retained"):
                seen.append(item[1])
            elif item[0] == "if":
                seen.append(item[1])
                walk_seen(item[2])
            elif item[0] == "if_chain":
                for li, body, _te, _k in item[1]:
                    seen.append(li)
                    walk_seen(body)
                if item[2]:
                    walk_seen(item[2])
            elif item[0] == "for":
                seen.extend([item[1], item[2]])
                walk_seen(item[3])
    walk_seen(tree)
    stats["tree_nodes_emitted"] = len(seen)
    stats["tree_nodes_duplicated"] = len(seen) - len(set(seen))
    stats["tree_nodes_missing"] = n - len(set(seen) | consumed)
    if stats["tree_nodes_duplicated"] or stats["tree_nodes_missing"]:
        stats["structure_fallback"] = 1
        lines = []
        for rec in records:
            rendered = " : ".join(rec["parts"])
            off = rec["off"]
            lines.append(f"    {rendered}  ' "
                         f"{'partial ' if rec['partial'] else ''}@{off:#x}")
        return lines, stats

    def label_name(t):
        return "Label_end" if t >= n else f"Label_{nodes[t]['off']:04x}"

    lines = []

    def suffix(node):
        if node["part"] != 0:
            return ""
        note = ("；" + "；".join(node["notes"])) if node["notes"] else ""
        return (f"  ' {'partial ' if node['partial'] else ''}"
                f"@{node['off']:#x}{note}")

    def emit_label(i, depth):
        if i in label_targets:
            lines.append(f"{'    ' * depth}{label_name(i)}:"
                         f"  ' 保留標籤（結構化證據不足）")

    def walk(items, depth):
        pad = "    " * depth
        for item in items:
            kind = item[0]
            if kind == "plain":
                i = item[1]
                emit_label(i, depth)
                lines.append(f"{pad}{nodes[i]['text']}{suffix(nodes[i])}")
            elif kind == "retained":
                i = item[1]
                emit_label(i, depth)
                node, reason = nodes[i], retained[i]
                t = node["target"]
                if t is not None and t not in consumed and \
                        node["target_kind"] != "mid_stmt":
                    tgt = label_name(t)
                else:
                    tgt = f"@{node['target_off']:#x}"
                if node["kind"] == "if_goto":
                    text = f"If ({node['cond']}) = False Then GoTo {tgt}"
                else:
                    text = f"GoTo {tgt}"
                extra = suffix(node)
                extra = ("；" + extra.split("@", 1)[0].strip(" '")
                         + "@" + extra.split("@", 1)[1]) if extra else ""
                lines.append(f"{pad}{text}  ' 保留標籤：{reason}{extra}")
            elif kind == "if":
                _k, i, body, _j = item
                emit_label(i, depth)
                lines.append(f"{pad}If ({nodes[i]['cond']}) Then"
                             f"{suffix(nodes[i])}")
                walk(body, depth + 1)
                lines.append(f"{pad}End If")
            elif kind == "if_chain":
                _k, links, else_tree, join = item
                for li_idx, (li, body, _te, k) in enumerate(links):
                    if li_idx == 0:
                        emit_label(li, depth)
                    word = "If" if li_idx == 0 else "ElseIf"
                    lines.append(f"{pad}{word} ({nodes[li]['cond']}) Then"
                                 f"{suffix(nodes[li])}")
                    if body:
                        walk(body, depth + 1)
                    else:
                        # 空 Then（僅 GoTo join）：呈 GoTo 本體，避免誤讀
                        lines.append(f"{'    ' * (depth + 1)}"
                                     f"GoTo {label_name(k)}"
                                     f"  ' 空 Then 本體（原 GoTo join）")
                if else_tree is not None:
                    lines.append(f"{pad}Else")
                    walk(else_tree, depth + 1)
                lines.append(f"{pad}End If")
            elif kind == "for":
                _k, i, m, body = item
                emit_label(i, depth)
                lines.append(f"{pad}{nodes[i]['text']}{suffix(nodes[i])}")
                walk(body, depth + 1)
                lines.append(f"{pad}{nodes[m]['text']}{suffix(nodes[m])}")
    walk(tree, 1)
    if n in label_targets:
        lines.append("    Label_end:  ' 保留標籤（程序尾/清理）")
    return lines, stats


# 第九輪 method 推定名（Tier B，只作註解不取代 method_<id> 身分名）
_VB23_METHOD_GUESS = {2: "AddItem", 15: "Show", 16: "Hide",
                      17: "PrintForm", 21: "Move"}
# Declare frame 整族（VB3，handler 證實 identity/登記/清理）
_VB23_DECLARE_FRAME = {"RUNTIME_CALL_FRAME", "ARRAY/FRAME_OP",
                       "STRING_OP", "STRING_OP_B", "CALL_FRAME_PUSH"}
_VB23_GRAPHICS_COORD = {"RUNTIME_OP_10", "RUNTIME_OP_32",
                        "GRAPHICS_COORD_B", "GRAPHICS_COORD_10_B",
                        "GRAPHICS_COORD_10_C", "GRAPHICS_COORD_10_D",
                        "GRAPHICS_COORD_32_B", "GRAPHICS_COORD_32_C"}


def _vb23_pseudo_proc(version, proc_name, insns, call_names,
                      seg_idx=None, controls=None, form_name=None,
                      name_source=None, indirect_map=None):
    """回傳 (lines, stats)。敘述以 BOS 切分（分母同第六輪）；
    程序層持久堆疊跨 BOS 延續，partial 敘述後回滾堆疊（resync），
    呼叫回傳未被下一敘述消費時丟棄。restored = 敘述內 token 全有
    handler 證實角色且無堆疊下溢/未對應呼叫；家族/未知/runtime
    身分未定案（Tier B）明標 partial，不計 restored。
    第九輪：method 引數模型（width 追蹤）、dispatch 字串族、Variant
    比較/Or、Declare frame identity、間接呼叫 id2 模板、圖形 frame
    中性渲染（Tier B）、結構化第一期（呈現層，不改 restored）。"""
    bos_range = VB2_BOS_RANGE if version == 2 else VB3_BOS_RANGE
    bos_static = set(VB3_BOS_STATIC) if version == 3 else set()
    direct_tokens = VB23_DIRECT_CALL_TOKENS[version]
    indirect_token = VB23_INDIRECT_CALL_TOKEN[version]
    indirect_map = indirect_map or {}

    def is_bos(insn):
        m = insn["mnemonic"] or ""
        return m.startswith("BOS") or insn["token"] in bos_static or \
            (version == 2 and bos_range[0] <= insn["token"] <= bos_range[1])

    statements, cur, cur_bos = [], [], None
    for insn in insns:
        if is_bos(insn):
            if cur:
                statements.append((cur_bos, cur))
            cur, cur_bos = [], insn["off"]
        else:
            cur.append(insn)
    if cur:
        statements.append((cur_bos, cur))

    def meaningful(stmt):
        return [i for i in stmt if not (
            (i["mnemonic"] or "").startswith(
                ("PROC_EPILOGUE", "PROC_CLEANUP", "END_PROC",
                 "LOCAL_CLEANUP", "MARK_", "NOP", "END_MARK",
                 "EXPR_MARK", "STMT_MARK")))]

    stmt_index_by_off = {}
    kept = []
    for bos_off, stmt in statements:
        if not meaningful(stmt):
            continue
        idx = len(kept)
        kept.append((bos_off, stmt))
        start = stmt[0]["off"]
        for off in range(bos_off if bos_off is not None else start,
                         start + 1):
            stmt_index_by_off[off] = idx
        stmt_index_by_off[start] = idx

    # Else 型態統計（口徑同第八輪；呈現改由結構化判定，見 README）
    else_before, endif_before = set(), set()
    for idx, (_bos, stmt) in enumerate(kept):
        for insn in stmt:
            m = insn["mnemonic"] or ""
            if m.startswith(("IF_FALSE", "IF_BRANCH")) and insn["operands"]:
                j = stmt_index_by_off.get(insn["operands"][-1])
                if j is None or j == 0 or j <= idx:
                    continue
                prev = kept[j - 1][1]
                for pinsn in prev:
                    pm = pinsn["mnemonic"] or ""
                    if pm.startswith("BRANCH") and pinsn["operands"]:
                        k = stmt_index_by_off.get(pinsn["operands"][0])
                        if k is not None and k > j:
                            else_before.add(j)
                            endif_before.add(k)

    src = name_source or "程序名推定，非原名"
    stats = collections.Counter()
    stats["else_markers"] = len(else_before)
    stack, widths, args = [], [], []
    reasons = collections.Counter()
    stmt_notes = []
    gfx = None          # 圖形 frame 狀態 {obj, coords:[(x,y)]}

    def push(expr, width=None):
        if width is None:
            width = 2 if (expr.startswith('"') or expr.endswith("#")
                          or expr.startswith("arg_ref")) else 1
        stack.append(expr)
        widths.append(width)

    def pop_expr():
        if widths:
            widths.pop()
        expr = stack.pop() if stack else "?"
        return expr[5:] if expr.startswith("call:") else expr

    def pop(why):
        if stack:
            return pop_expr()
        reasons[f"underflow:{why}"] += 1
        return "?"

    def desc_expr(mnemonic, operand):
        return _vb23_desc_expr(mnemonic, operand, seg_idx, controls,
                               form_name, version)

    def step(insn):
        """回傳渲染敘述字串或 None（堆疊效果已套用）。"""
        nonlocal gfx
        tok, m, ops = insn["token"], insn["mnemonic"] or "", insn["operands"]
        if insn.get("family") or not m:
            reasons["family" if insn.get("family") else "unknown"] += 1
            return None
        if m in _VB23_DECLARE_FRAME:
            stats["declare_frame_identity"] += 1
            return None
        if m.startswith(_VB23_IDENTITY_PREFIX):
            return None
        # --- push ---
        if m == "PUSH_IMM16":
            v = ops[0] if ops else 0
            push(str(v - 65536 if v >= 32768 else v))
        elif m in ("PUSH_0B", "PUSH_0C"):
            push("0")
        elif m == "PUSH_-1B":
            push("-1")
        elif m.startswith("PUSH_") and m[5:].lstrip("-").isdigit():
            push(m[5:])
        elif m == "PUSH_SINGLE_1":
            push("1#", 2)
        elif m in ("PUSH_SINGLE_2", "PUSH_SINGLE_10"):
            push(m.rsplit("_", 1)[1] + "#", 2)
        elif m == "CHR_FN":
            push(f"Chr$({pop('chr')})", 2)
        elif m == "MID_FN":
            ln, st, src_s = pop("mid"), pop("mid"), pop("mid")
            push(f"Mid$({src_s}, {st}, {ln})", 2)
            stats["dispatch_string_fn"] += 1
        elif m in ("LEFT_FN", "RIGHT_FN"):
            num, src_s = pop("dispatch_fn"), pop("dispatch_fn")
            fn = "Left$" if m == "LEFT_FN" else "Right$"
            push(f"{fn}({src_s}, {num})", 2)
            stats["dispatch_string_fn"] += 1
        elif m == "SPACE_FN":
            push(f"Space$({pop('dispatch_fn')})", 2)
            stats["dispatch_string_fn"] += 1
        elif m in ("STRING_FN_CODE", "STRING_FN_STR"):
            second, num = pop("dispatch_fn"), pop("dispatch_fn")
            push(f"String$({num}, {second})", 2)
            stats["dispatch_string_fn"] += 1
        elif m in ("LTRIM_FN", "RTRIM_FN"):
            fn = "LTrim$" if m == "LTRIM_FN" else "RTrim$"
            push(f"{fn}({pop('dispatch_fn')})", 2)
            stats["dispatch_string_fn"] += 1
        elif m == "LEN_FN":
            push(f"Len({pop('dispatch_fn')})")
            stats["dispatch_string_fn"] += 1
        elif m == "STR_FN_GUESS":
            # Tier B：身分推定，渲染明標、不計 restored
            push(f"Str$({pop('str_guess')})", 2)
            reasons["explicit:STR_FN_GUESS"] += 1
            stmt_notes.append("Str$ 身分推定（Tier B）")
            stats["str_fn_guess"] += 1
        elif m == "NOT_INT":
            push(f"(Not {pop('not')})")
        elif m == "VARIANT_NOT":
            push(f"(Not {pop('variant_not')})", 3)
        elif m == "STACK_CLEANUP2":
            pop("cleanup")
            pop("cleanup")
        elif m == "IF_BRANCH_DUP":
            cond = stack[-1] if stack else "?"
            if not stack:
                reasons["underflow:if_dup"] += 1
            tgt = ops[-1] if ops else None
            return (f"If ({cond}) = False Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")
        elif m == "FOR_SETUP_INT":
            limit, start, var = pop("for"), pop("for"), pop("for")
            return f"For {var} = {start} To {limit}"
        elif m == "NEXT_INT":
            return f"Next {pop('next')}"
        elif m in ("PUSH_STRING_LIT", "PUSH_STRING_INLINE"):
            s = (insn.get("string") or "").replace('"', '""')
            push(f'"{s}"', 2)
        elif m == "PUSH_FRAME_WORDS":
            push("frame_words")
        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---
        elif tok in _VB23_ARRAY_LOAD_TOKENS or m in (
                "LOAD_ARRAY_ELEM_B", "LOAD_ARRAY_ELEM_C",
                "LOAD_ARRAY_ELEM_D", "LOAD_ARRAY_ELEM_VARIANT",
                "LOAD_ARRAY_ELEM_ADDR", "LOAD_ARRAY_ELEM_RT",
                "LOAD_ARRAY_ELEM_RT_B", "LOAD_ARRAY_ELEM_E",
                "LOAD_ARRAY_ELEM_F", "LOAD_ARRAY_ELEM_G"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [pop("array_idx") for _ in range(dim)]
            push(f"{desc_expr('ARRAY', desc)}"
                 f"({', '.join(reversed(idx))})",
                 3 if "VARIANT" in m else 1)
        elif tok in _VB23_ARRAY_STORE_TOKENS or m.startswith("STORE_ARRAY"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [pop("array_idx") for _ in range(dim)]
            val = pop("array_val")
            return (f"{desc_expr('ARRAY', desc)}"
                    f"({', '.join(reversed(idx))}) = {val}")
        # --- 索引屬性參照（第九輪修堆疊效果）---
        # operand=[dim,desc]；desc 為控制項索引（0x8000+）時堆疊
        # [.., index, obj]，彈 obj+index；desc 為 heap 描述子時
        # 堆疊 [.., index]，只彈 index。值（set 時）在其下保留，
        # 由後續 SET_PROP 彈 target+value。舊版不彈、值誤呈物件。
        elif m in ("GET_PROP_IDX", "SET_PROP_IDX", "LOAD_PROP_REF"):
            dim = ops[0] if ops and 1 <= ops[0] <= 4 else 1
            operand = ops[1] if len(ops) > 1 else None
            if operand is not None and 0x8000 <= operand < 0x9000:
                pop("prop_idx_obj")
            idx = [pop("prop_idx") for _ in range(dim)]
            push(f"{desc_expr(m, operand)}({', '.join(reversed(idx))})", 2)
            stats["prop_idx_modelled"] += 1
        # --- 描述子參照/值載入 ---
        elif m.startswith(("LOAD_", "PUSH_LOCAL_ADDR", "PUSH_DESC")) \
                or m == "LOAD":
            if m in ("STORE_GLOBAL_STRING", "STORE_GLOBAL_STRING_B"):
                val = pop("string_store")
                return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
            if m == "LOAD_LOCAL_VARIANT_ADDR":
                args.append(f"arg_ref_{ops[0] if ops else 0}")
                push(args[-1], 2)
            else:
                width = 3 if "VARIANT" in m else (
                    2 if ("STRING" in m or "FAR" in m or "DESC" in m
                          or m in ("LOAD", "LOAD_LOCAL_ADDR",
                                   "LOAD_LOCAL_ADDR_B",
                                   "LOAD_LOCAL_ADDR_C")) else 1)
                push(desc_expr(m, ops[0] if ops else None), width)
        elif m.startswith("STORE_GLOBAL_STRING"):
            val = pop("string_store")
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m in _VB23_PROP_RESOLVE:
            obj = pop("prop_resolve")
            prop = (ops[0] & 0xFF) if ops else 0
            push(f"{obj}.prop_{prop:02x}", 2)
        elif m in _VB23_PROP_GET:
            obj = pop("prop_get")
            prop = (ops[0] & 0xFF) if ops else 0
            push(f"{obj}.prop_{prop:02x}")
        elif m in _VB23_PROP_SET:
            target = pop("prop_set_target")
            val = pop("prop_set_val")
            if ops and 0xC000 <= ops[0] < 0xD000 and ".prop_" not in target:
                target = f"{target}.prop_{ops[0] - 0xC000:02x}"
            return f"{target} = {val}"
        elif m.startswith("STORE_"):
            if m == "STORE_LOCAL_ADDR":
                val = pop("arg_store")
                args.append(val)
                push(f"arg_ref({val})", 2)
                return None
            if m == "STORE_LOCAL_VARIANT" and len(ops) >= 2:
                val = pop("store_variant")
                return f"local_variant_{ops[0]} = {val}"
            val = pop("store")
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m in _VB23_BINOPS:
            b, a = pop("binop"), pop("binop")
            width = 3 if m.startswith("VARIANT_") and \
                _VB23_BINOPS[m] in ("Or", "Xor", "Eqv", "Imp") else (
                2 if m == "STR_CONCAT" else 1)
            push(f"({a} {_VB23_BINOPS[m]} {b})", width)
            if m == "VARIANT_EQ_CMP":
                stats["variant_eq_cmp"] += 1
        elif m == "NEG_INT":
            push(f"(-{pop('neg')})")
        elif m == "ABS_INT":
            push(f"Abs({pop('abs')})")
        elif m.startswith("BOOL_CMP"):
            # 448C <=、44B0 >=（handler jcc 定案，第八輪修正方向）
            b, a = pop("bool_cmp"), pop("bool_cmp")
            op = ">=" if tok == 0x44B0 else "<="
            push(f"({a} {op} {b})")
        elif m == "FSUBR_SINGLE":
            b, a = pop("fbinop"), pop("fbinop")
            push(f"({a} - {b})", 2)
        # --- 圖形 frame（Tier B：堆疊證實、語意推定，中性渲染）---
        elif m == "VARIANT_FRAME_OP":
            obj = pop("graphics_obj")
            gfx = {"obj": obj, "coords": []}
            reasons["explicit:GRAPHICS_FRAME_GUESS"] += 1
            stmt_notes.append("圖形敘述語意推定（Line/PSet 等，Tier B）")
            stats["graphics_frame"] += 1
        elif m in _VB23_GRAPHICS_COORD:
            y, x = pop("graphics_coord"), pop("graphics_coord")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_GUESS"] += 1
            gfx["coords"].append((x, y))
            stats["graphics_coord"] += 1
        elif m == "RUNTIME_OP_DESC84":
            color = pop("graphics_color")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_GUESS"] += 1
            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = None
            stats["graphics_stmt"] += 1
            return (f"graphics_stmt({obj}"
                    + (f", {coords}" if coords else "")
                    + f", {color})")
        # --- 呼叫（真呼叫家族；operand=[nargs, 描述子/slot]）---
        elif tok in direct_tokens or tok == indirect_token:
            nargs = ops[0] if ops else 0
            desc = ops[1] if len(ops) > 1 else None
            # 引數依 nargs 自堆疊頂收集（第九輪：不只收 arg_ref 前綴，
            # LOAD_LOCAL_ADDR_B 等引數載入亦入列；arg_ref(x) 解包）
            if nargs > 32:
                reasons["call_nargs_unverified"] += 1
                call_args = []
                while stack and stack[-1].startswith("arg_ref"):
                    call_args.append(pop_expr())
                call_args.reverse()
            elif len(stack) >= nargs:
                call_args = [pop_expr() for _ in range(nargs)][::-1] \
                    if nargs else []
            else:
                reasons["underflow:call_arg"] += 1
                call_args = [pop_expr() for _ in range(len(stack))][::-1]
            call_args = [a[8:-1] if a.startswith("arg_ref(")
                         and a.endswith(")") else a for a in call_args]
            args.clear()
            if tok == indirect_token:
                resolved = indirect_map.get((seg_idx, desc))
                if resolved is not None:
                    # id2 模組資料模板命中：目標描述子證實，計 restored
                    name = call_names.get(resolved,
                                          f"ext_desc_{resolved:04x}")
                    stats["indirect_resolved"] += 1
                    stmt_notes.append(
                        f"間接呼叫 id2 模板命中 desc={resolved:#x}")
                else:
                    reasons["call_indirect_unresolved"] += 1
                    name = (f"indirect_{seg_idx}_{desc}"
                            if desc is not None else "indirect_call")
                    stats["indirect_unresolved"] += 1
            else:
                name = call_names.get(desc)
                if name is None:
                    reasons["call_unresolved"] += 1
                    name = (f"call_desc_{desc:04x}"
                            if desc is not None else "call")
            push(f"call:{name}({', '.join(call_args)})")
        # --- 分支 ---
        elif m in ("IF_BRANCH2", "IF_BRANCH2_B") and len(ops) >= 2:
            # Select dispatch 雙目標分支：真跳 Case 本體 ops[1]、
            # 假跳下一 Case 測試 ops[0]（舊版只呈假跳且目標反了）
            cond = pop("if_cond")
            stats["select_dispatch_branch"] += 1
            stmt_notes.append("Select dispatch 雙目標分支")
            return (f"If ({cond}) Then GoTo @{ops[1]:#x} "
                    f"Else GoTo @{ops[0]:#x}")
        elif m.startswith(("IF_FALSE", "IF_BRANCH", "CASE_BRANCH",
                           "BRANCH_TYPED")):
            cond = pop("if_cond")
            tgt = ops[-1] if ops else None
            return (f"If ({cond}) = False Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")
        elif m.startswith("BRANCH"):
            tgt = ops[0] if ops else None
            return f"GoTo @{tgt:#x}" if tgt is not None else "GoTo"
        # --- Variant/Select/For/Dim/method ---
        elif m == "CMP_VARIANT_TEST":
            # Select Case 測試：左值保留在堆疊下層供下一 Case 測試；
            # 左值為殘留字面（Select 運算式在 frame 槽、堆疊模型遺失）
            # 時呈 select_expr 身分名，不呈假字面 0
            right = pop("case_test")
            if stack and stack[-1] not in ("0", "1", "frame_space", "?"):
                left = stack[-1]
            else:
                left = "select_expr"
                if stack:
                    stack[-1] = left
                else:
                    push(left, 3)
                stmt_notes.append("Select 左值 select_expr 身分名"
                                  "（真運算式未還原）")
                stats["select_test_left_identity"] += 1
            push(f"({left} = {right})")
        elif m in ("VARIANT_CMP", "VARIANT_AND", "VARIANT_OP_TABLE",
                   "VARIANT_OP_TABLE_B", "VARIANT_TYPE_CHECK",
                   "VARIANT_TYPE_CHECK_B"):
            b, a = pop("variant_op"), pop("variant_op")
            if m == "VARIANT_AND":
                op = "And"
            elif m == "VARIANT_CMP" and version == 2:
                op = "="
            elif m in ("VARIANT_OP_TABLE", "VARIANT_TYPE_CHECK"):
                op = "+"
            elif m in ("VARIANT_OP_TABLE_B", "VARIANT_TYPE_CHECK_B"):
                op = "-"
            else:
                op = "variant_op"
                reasons["explicit:VARIANT_OP_UNRESOLVED"] += 1
            push(f"({a} {op} {b})", 3 if op == "And" else 1)
        elif m.startswith(("FOR", "NEXT")):
            if stack and re.fullmatch(r"[A-Za-z_][\w.]*", stack[-1]):
                pop_expr()
            tgt = ops[1] if m == "FOR_NEXT_STORE" and len(ops) > 1 else \
                (ops[-1] if ops else None)
            stats["for_next_comment"] += 1
            return (f"' {m}" + (f" @{tgt:#x}" if tgt is not None else "")
                    + f" operand={ops}（變數/界限未還原）")
        elif m.startswith("SELECT"):
            expr = stack[-1] if stack else "?"
            stmt_notes.append(f"Case dispatch operand={ops}"
                              "（Case 值/本體邊界未還原）")
            stats["select_header"] += 1
            return f"Select Case {expr}"
        elif m.startswith(("DIM_", "ARRAY_BOUNDS", "INIT_LOCAL", "ADJ_SP")):
            if m == "ADJ_SP" and ops:
                adj = ops[0] - 65536 if ops[0] >= 32768 else ops[0]
                for _ in range(max(0, -adj // 2)):
                    push("frame_space", 1)
                for _ in range(max(0, adj // 2)):
                    pop("adj_sp")
                stats["adj_sp"] += 1
            return None
        elif m == "CALL_METHOD" and len(ops) >= 5:
            # method 引數模型（第九輪證實）：ops[1]/2=引數區 word 數、
            # ops[3]=method id（VB3 部分 0xC000+id）、ops[4]=供給引數數；
            # 堆疊 [PUSH_0 return 槽, 物件 far ptr, 引數區...]
            arg_words = ops[1] // 2
            entries, got = [], 0
            while got < arg_words:
                if not stack:
                    reasons["underflow:method_arg"] += 1
                    break
                w = widths[-1] if widths else 1
                entries.append(pop_expr())
                got += max(1, w)
            entries.reverse()
            actual = [e for e in entries if e != "frame_space"]
            if len(actual) > ops[4]:
                actual = actual[:ops[4]]
            obj = pop("method_obj")
            if stack and stack[-1] == "0":
                pop_expr()      # PUSH_0 return/status 槽
            mid = ops[3] & 0x3FFF
            if ops[3] >= 0xC000:
                stmt_notes.append(f"method id 原始編碼 {ops[3]:#x}")
            guess = _VB23_METHOD_GUESS.get(mid)
            if guess:
                stmt_notes.append(f"method_{mid} 推定 {guess}（Tier B 名稱）")
                stats["method_guess_name"] += 1
            stats["method_modelled"] += 1
            push(f"call:{obj}.method_{mid}({', '.join(actual)})")
        elif m == "CALL_METHOD_VT30":
            obj = pop("method_obj")
            stats["method_vt30"] += 1
            stmt_notes.append("vtable offset 0x30 method，名稱未定")
            push(f"call:{obj}.method_vt30()")
        elif m.startswith("CALL_FRAME"):
            if stack and ".method_" in stack[-1]:
                # method 後物件 temp 清理：不得 pop method 回傳表達式
                stats["call_frame_after_method"] += 1
                return None
            pop("cleanup")
            return "' frame cleanup"
        elif m == "CALL_DESC":
            # 間接呼叫前 arg frame 描述子（operand 與 ARRAY_BOUNDS
            # 差 4，frame 大小推定）：identity，不彈引數
            stats["call_desc_frame"] += 1
            return None
        elif m.startswith("CALL_RECORD"):
            obj = pop("method_obj")
            reasons[f"explicit:{m}"] += 1
            push(f"{obj}.method_{ops[0] if ops else 0}(...)")
        else:
            reasons[f"explicit:{m}"] += 1
            push(f"{m.lower()}(...)")
        return None

    records = []
    prev_partial, prev_depth = False, 0
    for idx, (_bos_off, stmt) in enumerate(kept):
        stats["statements"] += 1
        if prev_partial:
            del stack[prev_depth:]
            del widths[prev_depth:]
            gfx = None
        if stack and stack[-1].startswith("call:"):
            nxt_insns = meaningful(stmt)
            nxt = nxt_insns[0]["mnemonic"] or "" if nxt_insns else ""
            consuming = nxt in _VB23_BINOPS or nxt.startswith(
                ("STORE_", "SET_PROP", "IF_", "CASE_", "BRANCH_TYPED",
                 "VARIANT", "CMP_", "GET_PROP", "RESOLVE_PROP",
                 "LOAD_ARRAY", "STORE_ARRAY", "BOOL_", "NEG_", "ABS_",
                 "LEFT_", "RIGHT_", "SPACE_", "STRING_", "LTRIM",
                 "RTRIM", "LEN_", "STR_", "CHR_", "MID_", "CALL_METHOD",
                 "VARIANT_FRAME", "RUNTIME_OP", "GRAPHICS",
                 "DIM_", "TYPE_", "TAG_", "PUSH_TYPE", "LOCAL_CLEANUP",
                 "CALL_FRAME", "ADJ_SP", "SELECT", "FOR", "NEXT"))
            if not consuming:
                pop_expr()
        prev_depth = len(stack)
        before = sum(reasons.values())
        stmt_notes = []
        rendered_parts = []
        for insn in stmt:
            r = step(insn)
            if r is not None:
                rendered_parts.append(r)
        if rendered_parts:
            parts = rendered_parts
        elif stack:
            rendered = stack[-1]
            if len(stack) > prev_depth + 1:
                # 裸運算式堆疊殘留：多為跨 BOS 運算式延續（後續敘述
                # 消費），少數為遺失（B §5 VB3-030）；無法在當下區分，
                # 只計數+註記不標 partial，避免誤降（BCRYP 實測 205 句
                # 多為 Select 字串值延續）
                stats["bare_expr_residual"] += 1
                stmt_notes.append(
                    f"堆疊殘留 {len(stack) - prev_depth - 1} 個運算式"
                    "（跨敘述延續或遺失未區分）")
            if rendered.startswith("call:"):
                rendered = rendered[5:] if ".method_" in rendered \
                    else "Call " + rendered[5:]
            parts = [rendered]
        else:
            parts = ["' （無運算式/宣告清理）"]
        partial = sum(reasons.values()) > before
        if partial:
            stats["partial"] += 1
        else:
            stats["restored"] += 1
        branch_mns = [i["mnemonic"] or "" for i in stmt
                      if re.match(r"(IF_|CASE_BRANCH|BRANCH|FOR|NEXT|SELECT)",
                                  i["mnemonic"] or "")]
        records.append({"parts": parts, "partial": partial,
                        "off": stmt[0]["off"], "notes": list(stmt_notes),
                        "branch_mns": branch_mns})
        prev_partial = partial
    for key, val in reasons.items():
        stats[f"reason_{key}"] = val
    struct_lines, struct_stats = _vb23_structure(
        records, statements, kept, stmt_index_by_off)
    stats.update(struct_stats)
    lines = [f"' === {proc_name}（{src}） ==="] + struct_lines
    return lines, stats


def _vb23_is_descriptor_op(insn, version=None):
    """描述子 operand 分母（口徑同第六輪/README 第五元件）：
    LOAD/STORE/PROP 類 token 且有 operand；VB3 陣列家族第六輪
    誤分類為呼叫、不在此分母，本輪維持同一分母以便對照
    （陣列 operand 另列，不混入）。"""
    if version == 3 and insn["token"] in VB23_ARRAY_TOKENS:
        return False
    m = insn["mnemonic"] or ""
    prefixes = ("LOAD_", "STORE_", "GET_PROP", "SET_PROP", "PROP_DISPATCH")
    if version == 2:
        # VB2 屬性參照解析第六輪名 GET_PROP_DESC 計入分母，維持口徑
        prefixes = prefixes + ("RESOLVE_PROP",)
    return m.startswith(prefixes) and bool(insn["operands"])




def _vb23_id2_indirect_map(ne, seg3info, seg_data, indirect_token):
    """第九輪：RCDATA id2 模組資料模板記錄解析間接呼叫目標。
    記錄 [30][module_desc_off][size][data] 與 [30][x][md][size][data]
    兩型，data[0]=0、data[2]=30 為特徵；slot 為 data 內 offset，
    初值即描述子位址（work_v9/methods/report.md §2，39/255 命中）。
    只對實際出現的 (seg,slot) 查值且值 &~7 對到已知程序/外部
    描述子才命中，避免模板資料巧合誤判。回傳 {(seg,slot): desc_off}。"""
    blob = None
    for res in ne.resources:
        if res["type"] == "RCDATA" and res["id"] == 2:
            blob = ne.resource_bytes(res)
            break
    if not blob:
        return {}
    mod_by_desc = {}
    for seg, info in (seg3info.get("modules") or {}).items():
        md = info.get("module_desc_off")
        if md is not None:
            mod_by_desc[md] = seg
    known = set(seg3info.get("proc_records") or ()) | \
        set(seg3info.get("ext_records") or ())
    records = []
    for o in range(0, len(blob) - 9, 2):
        w = struct.unpack_from("<5H", blob, o)
        cand = []
        if w[0] == 30 and w[1] in mod_by_desc:
            cand.append((mod_by_desc[w[1]], w[2], o + 6))
        if w[0] == 30 and w[2] in mod_by_desc:
            cand.append((mod_by_desc[w[2]], w[3], o + 8))
        for seg, size, data_off in cand:
            if not (0 < size <= 16384) or data_off + 4 > len(blob):
                continue
            d0, d2 = struct.unpack_from("<2H", blob, data_off)
            if d0 == 0 and d2 == 30:
                records.append((seg, size, data_off))
    seen, uniq = set(), []
    for rec in records:
        if rec[2] not in seen:
            seen.add(rec[2])
            uniq.append(rec)
    by_seg = collections.defaultdict(list)
    for seg, size, data_off in uniq:
        by_seg[seg].append((size, data_off))
    result = {}
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        for insn in d["insns"]:
            if insn["token"] != indirect_token or \
                    len(insn["operands"]) < 2:
                continue
            slot = insn["operands"][1]
            if (seg_idx, slot) in result:
                continue
            for size, data_off in by_seg.get(seg_idx, ()):
                if slot + 2 > size:
                    continue
                o = data_off + slot
                if o + 2 > len(blob):
                    continue
                val = struct.unpack_from("<H", blob, o)[0]
                if val and (val & ~7) in known:
                    result[(seg_idx, slot)] = val & ~7
                    break
    return result


def analyze_vb23(exe_path, data, ne, version, vb_runtime, handler,
                 runtime_info, runtime_warning, module_filter=None,
                 proc_filter=None):
    """VB2/VB3 主流程（第七輪）：segment 模組 + seg3 描述子（重定位
    定錨）+ RCDATA 表單/名稱/事件參照 + Declare 池/外部描述子。
    完成度七元件權重同 VB1；描述子元件計身分對應（穩定 id 命名）
    並另報真名率；呼叫分母為真呼叫家族（第六輪 VB3 分母誤分類
    陣列存取，本輪修正，見 README 第七輪）。"""
    forms, project, global_blob, skipped = _vb23_parse_forms(ne, version)
    declare_pool = _vb23_parse_declare_pool(global_blob)
    declare_strings = _vb23_declare_strings(global_blob)
    code_segs = [s for s in ne.segments if s["index"] >= 4]
    if module_filter is not None:
        code_segs = [s for s in code_segs if s["index"] == module_filter]

    seg_data = []
    for seg in code_segs:
        code = ne.segment_bytes(seg)
        insns, desync = _vb23_decode_segment(code, handler, version)
        procs = _vb23_split_procs(insns, len(code))
        seg_data.append({"seg": seg, "code": code, "insns": insns,
                         "desync": desync, "procs": procs})

    # seg3 描述子（全部 code segment 程序數，module_filter 時仍全掃描
    # 以維持 desc_owner/事件投票正確）
    all_proc_counts = {}
    for seg in [s for s in ne.segments if s["index"] >= 4]:
        code = ne.segment_bytes(seg)
        insns, _d = _vb23_decode_segment(code, handler, version)
        all_proc_counts[seg["index"]] = len(_vb23_split_procs(insns,
                                                              len(code)))
    seg3info = _vb23_parse_seg3(ne, version, all_proc_counts)
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    forms = _vb23_parse_form_details(ne, version, forms,
                                     seg3info["desc_owner"])

    # 模組↔表單：事件參照投票（證實級）；無票模組標全域/BAS 推定
    votes = collections.defaultdict(collections.Counter)
    for form in forms:
        for e in form["events"]:
            votes[e["seg"]][form["name"]] += 1
    form_by_name = {f["name"]: f for f in forms}
    seg_form = {}
    for seg_idx, counter in votes.items():
        fname = counter.most_common(1)[0][0]
        seg_form[seg_idx] = {"form": form_by_name.get(fname),
                             "votes": dict(counter),
                             "source": "事件參照投票（證實）"}

    # Declare：池函式 + 外部描述子；link=w23 對應（非零 link 全數吻合
    # 已證實），其餘描述子→函式名對應未驗證，明標不冒充。
    ext_recs = seg3info["ext_records"]
    ext_by_w23 = {}
    for off, w in ext_recs.items():
        if w[23]:
            ext_by_w23.setdefault(w[23], off)
    declares = []
    declare_name_by_desc = {}
    link_matched = 0
    if declare_pool:
        for fn in declare_pool["functions"]:
            desc_off = None
            if fn["link"] not in (0, 0x48) and fn["link"] in ext_by_w23:
                desc_off = ext_by_w23[fn["link"]]
                declare_name_by_desc[desc_off] = fn["name"]
                link_matched += 1
            declares.append({
                "name": fn["name"], "dll": fn["dll"], "link": fn["link"],
                "desc_off": desc_off,
                "signature": f"Declare Function/Sub {fn['name']} "
                             f"Lib \"{fn['dll']}\""
                             "（參數型別/Alias 未解）",
                "name_confidence": (
                    "池記錄定案；描述子對應 link=w23 證實"
                    if desc_off is not None else
                    "池記錄定案；描述子對應未驗證（link=0）"),
                "is_function": False,
            })
    ext_descriptors = []
    for off in sorted(ext_recs):
        w = ext_recs[off]
        ext_descriptors.append({
            "desc_off": off, "w6": w[6], "w10_module_base": w[10],
            "w12": w[12], "w20": w[20], "w23": w[23],
            "return_type_code": (w[6] >> 8) if (w[6] & 0xFF) == 2 else None,
            "name": declare_name_by_desc.get(off),
            "name_source": ("link=w23 對應池函式名"
                            if off in declare_name_by_desc else
                            "未對應（函式名對應未驗證）"),
        })

    # 程序命名：事件參照且有控制項真名者「控制項_事件（推定）」；
    # 其餘推定序號明標。名稱本體不在 exe 邊界維持（直接還原 0%）。
    event_by_proc = {}
    for form in forms:
        for e in form["events"]:
            event_by_proc.setdefault((e["seg"], e["proc_index"]), e)
    proc_label, proc_name_source, call_names = {}, {}, {}
    event_named_count = 0
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        finfo = seg_form.get(seg_idx)
        form = finfo["form"] if finfo else None
        base = form["name"] if form and form["name"] else f"seg{seg_idx}"
        descs = (seg3info["modules"].get(seg_idx) or {}).get("procs") or []
        desc_map = {x["code_off"]: x for x in descs}
        for i, proc in enumerate(d["procs"]):
            ev = event_by_proc.get((seg_idx, i))
            if ev and ev.get("control"):
                label = f"{ev['control']}_{ev['event']}"
                source = ("事件處理器：控制項真名（表單定義）+事件名推定"
                          f"（{ev['class_guess']}，ff{ev['ff']:02x}）")
                event_named_count += 1
            elif ev and ev.get("menu"):
                label = f"{base}_Proc{i}"
                source = (f"推定序號（選單事件處理器，caption="
                          f"{ev.get('caption')!r}，選單控制項名未對到）")
            elif ev:
                label = f"{base}_Proc{i}"
                source = ("推定序號（事件處理器，控制項名未對到，"
                          f"ff{ev['ff']:02x}）")
            else:
                label = f"{base}_Proc{i}"
                source = "推定（模組+序號；原名不在 exe 內）"
            # 同模組同名事件（控制項陣列同名）加序號避免 pseudo 鍵衝突
            if label in {v for (sg, _i), v in proc_label.items()
                         if sg == seg_idx}:
                label = f"{label}_{i}"
                source += "；同名加序號區分"
            proc_label[(seg_idx, i)] = label
            proc_name_source[(seg_idx, i)] = source
            desc = desc_map.get(proc["start"])
            if desc is not None:
                call_names[desc["desc_off"]] = label
    # 外部描述子呼叫目標名（link 對應者用函式名，其餘身分名）
    for off in ext_recs:
        call_names[off] = declare_name_by_desc.get(
            off, f"ext_desc_{off:04x}")

    direct_tokens = VB23_DIRECT_CALL_TOKENS[version]
    indirect_token = VB23_INDIRECT_CALL_TOKEN[version]
    indirect_map = _vb23_id2_indirect_map(
        ne, seg3info, seg_data, indirect_token)
    module_reports = []
    total = collections.Counter()
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        finfo = seg_form.get(seg_idx)
        form = finfo["form"] if finfo else None
        base = form["name"] if form and form["name"] else f"seg{seg_idx}"
        controls = form["controls"] if form else []
        descs = (seg3info["modules"].get(seg_idx) or {}).get("procs") or []
        desc_map = {x["code_off"]: x for x in descs}
        proc_reports, pseudo = [], {}
        pseudo_stats = collections.Counter()
        strings = []
        for i, proc in enumerate(d["procs"]):
            label = proc_label[(seg_idx, i)]
            desc = desc_map.get(proc["start"])
            lines, pstats = _vb23_pseudo_proc(
                version, label, proc["insns"], call_names,
                seg_idx=seg_idx, controls=controls,
                form_name=form["name"] if form else None,
                name_source=proc_name_source[(seg_idx, i)],
                indirect_map=indirect_map)
            pseudo[label] = lines
            pseudo_stats.update(pstats)
            for insn in proc["insns"]:
                if "string" in insn:
                    strings.append(insn["string"])
            ev = event_by_proc.get((seg_idx, i))
            proc_reports.append({
                "desc": desc["desc_off"] if desc else None,
                "name": label,
                "name_source": proc_name_source[(seg_idx, i)],
                "name_direct": None,
                "event": ev,
                "is_init": False, "f3": None, "ff": None,
                "code_start": proc["start"], "code_end": proc["end"],
                "code_len": proc["end"] - proc["start"],
                "endproc_ok": proc["endproc_ok"],
                "entry": {}, "token_count": len(proc["insns"]),
                "desync_off": None, "instructions": proc["insns"],
                "descriptor": ({"desc_off": desc["desc_off"],
                                "code_off": desc["code_off"],
                                "next_code_off": desc["next_code_off"],
                                "words": desc["words"]}
                               if desc else None),
            })
        if d["desync"] is not None and proc_reports:
            proc_reports[-1]["desync_off"] = d["desync"]
        all_insns = d["insns"]
        known = sum(1 for i in all_insns if i["mnemonic"])
        family = sum(1 for i in all_insns if i.get("family"))
        bos_range = VB2_BOS_RANGE if version == 2 else VB3_BOS_RANGE
        type_tokens = VB2_TYPE_TOKENS if version == 2 else VB3_TYPE_TOKENS
        type_toks = [i for i in all_insns
                     if bos_range[0] <= i["token"] <= bos_range[1]
                     or i["token"] in type_tokens]
        type_classified = sum(1 for i in type_toks
                              if i["mnemonic"] and not i.get("family"))
        # 真呼叫：直呼叫目標對到程序/外部描述子計對應；間接 slot
        # 執行期填入、靜態未對應。陣列家族另計，不入呼叫分母。
        calls_direct = calls_indirect = calls_resolved = 0
        calls_indirect_resolved = 0
        calls_proc = calls_ext = calls_other = 0
        array_access = 0
        for insn in all_insns:
            tok, ops = insn["token"], insn["operands"]
            if tok in VB23_ARRAY_TOKENS:
                array_access += 1
            if tok in direct_tokens and len(ops) >= 2:
                calls_direct += 1
                if ops[1] in seg3info["proc_records"]:
                    calls_proc += 1
                    calls_resolved += 1
                elif ops[1] in ext_recs:
                    calls_ext += 1
                    calls_resolved += 1
                else:
                    calls_other += 1
            elif tok == indirect_token and len(ops) >= 2:
                calls_indirect += 1
                if (seg_idx, ops[1]) in indirect_map:
                    calls_indirect_resolved += 1
                    calls_resolved += 1
        calls_total = calls_direct + calls_indirect
        # 描述子 operand：身分對應與真名對應分開計
        slot_ops = [i for i in all_insns
                    if _vb23_is_descriptor_op(i, version)]
        slot_identity = slot_true_named = 0
        operand_classes = collections.Counter()
        for insn in slot_ops:
            val = _vb23_descriptor_operand(insn)
            cls = _vb23_classify_operand(insn["mnemonic"] or "", val)
            operand_classes[cls] += 1
            if cls in ("heap_offset", "prop_id", "control_index",
                       "method_id_small"):
                slot_identity += 1
            if cls == "control_index" and form:
                idx = val - 0x8000
                if idx == 0 or (1 <= idx <= len(controls)
                                and controls[idx - 1]):
                    slot_true_named += 1
        desync_count = 1 if d["desync"] is not None else 0
        symbols = []
        if form:
            symbols = [{"name": c, "off": form["rcdata_id"],
                        "hash": None, "flag": None}
                       for c in form["controls"] if c]
            if proc_filter:
                symbols = [s for s in symbols
                           if proc_filter.lower() in s["name"].lower()]
        stats = {
            "proc_count": len(d["procs"]),
            "proc_endproc_ok": sum(1 for p in d["procs"] if p["endproc_ok"]),
            "token_count": len(all_insns),
            "distinct_tokens": len({i["token"] for i in all_insns}),
            "semantic_known": known,
            "semantic_family": family,
            "semantic_precise": known - family,
            "semantic_generic": 0,
            "semantic_coverage": round(known / len(all_insns), 4)
            if all_insns else 0,
            "type_token_count": len(type_toks),
            "type_classified": type_classified,
            "type_coverage": round(type_classified / len(type_toks), 4)
            if type_toks else 1.0,
            "call_count": calls_total,
            "call_named": calls_resolved,
            "calls_direct": calls_direct,
            "calls_indirect": calls_indirect,
            "calls_indirect_resolved": calls_indirect_resolved,
            "calls_resolved": calls_resolved,
            "calls_proc_target": calls_proc,
            "calls_ext_target": calls_ext,
            "calls_other_target": calls_other,
            "array_access_count": array_access,
            "slot_operand_count": len(slot_ops),
            "slot_named": slot_identity,
            "slot_identity": slot_identity,
            "slot_true_named": slot_true_named,
            "slot_coverage": round(slot_identity / len(slot_ops), 4)
            if slot_ops else 1.0,
            "slot_true_name_coverage": round(
                slot_true_named / len(slot_ops), 4) if slot_ops else 0.0,
            "operand_classes": dict(operand_classes),
            "desync_count": desync_count,
            "pseudo": dict(pseudo_stats),
        }
        total.update({
            "procs": stats["proc_count"],
            "procs_ok": stats["proc_endproc_ok"],
            "tokens": stats["token_count"],
            "known": known, "family": family, "generic": 0,
            "precise": known - family,
            "type_toks": len(type_toks),
            "type_classified": type_classified,
            "calls": calls_total, "calls_named": calls_resolved,
            "calls_direct": calls_direct,
            "calls_indirect": calls_indirect,
            "calls_indirect_resolved": calls_indirect_resolved,
            "calls_proc_target": calls_proc,
            "calls_ext_target": calls_ext,
            "calls_other_target": calls_other,
            "array_access": array_access,
            "slot_ops": len(slot_ops), "slot_named": slot_identity,
            "slot_identity": slot_identity,
            "slot_true_named": slot_true_named,
            "desyncs": desync_count,
            "pseudo_statements": pseudo_stats["statements"],
            "pseudo_restored": pseudo_stats["restored"],
            "pseudo_partial": pseudo_stats["partial"],
            "pseudo_else_markers": pseudo_stats["else_markers"],
            "pseudo_structured_if": pseudo_stats["structured_if"],
            "pseudo_if_goto_total": pseudo_stats["if_goto_total"],
            "pseudo_retained_branch": pseudo_stats["retained_branch"],
            "pseudo_label_defs": pseudo_stats["label_defs"],
            "pseudo_for_paired": pseudo_stats["for_paired"],
        })
        mod_info = seg3info["modules"].get(seg_idx) or {}
        module_reports.append({
            "rcdata_id": form["rcdata_id"] if form else None,
            "segment": seg_idx,
            "name": base,
            "name_source": (finfo["source"] if finfo else
                            "全域/BAS 模組（無事件投票，推定）"),
            "form_votes": finfo["votes"] if finfo else {},
            "form_caption": form["caption"] if form else None,
            "form_geometry": form["geometry"] if form else None,
            "control_records": form["control_records"] if form else [],
            "events": [e for e in (form["events"] if form else [])
                       if e["seg"] == seg_idx],
            "module_descriptor": {
                "table": mod_info.get("table"),
                "module_desc_off": mod_info.get("module_desc_off"),
                "module_ok": mod_info.get("module_ok"),
                "words": mod_info.get("module_words"),
            },
            "is_form": bool(form),
            "size": len(d["code"]), "file_off": d["seg"]["file_off"],
            "symbol_count": len(symbols), "symbols": symbols,
            "symbol_pools": [], "symbase": None, "symbase_hits": 0,
            "symbase_second_hits": 0, "code_start": 0,
            "global_chain": None, "slot_names": {}, "naming_v2": None,
            "form_strings": strings[:200],
            "controls": controls,
            "procs": proc_reports,
            "array_tables": {}, "array_assignment_details": [],
            "scalar_assignments": [
                {"name": f"Str_{j}", "value": s,
                 "kind": "string（inline 字串常數）", "slot": None}
                for j, s in enumerate(strings[:100])],
            "declares": declares if seg_idx == (
                seg_data[0]["seg"]["index"] if seg_data else None) else [],
            "pseudo_basic": pseudo,
            "stats": stats,
        })

    def ratio(a, b):
        return a / b if b else 1.0
    components = {
        "程序切分": (0.15, ratio(total["procs_ok"], total["procs"])),
        "token 對齊解碼": (0.20, 1.0 if total["desyncs"] == 0 else
                           ratio(total["procs"] - total["desyncs"],
                                 total["procs"])),
        "token 語意命名": (0.15, ratio(total["known"], total["tokens"])),
        "型別/BOS 分類": (0.10, ratio(total["type_classified"],
                                       total["type_toks"])),
        "描述子/符號對應": (0.15, ratio(total["slot_identity"],
                                         total["slot_ops"])),
        "呼叫/Declare": (0.10, ratio(total["calls_named"], total["calls"])),
        "偽 Basic 還原": (0.15, ratio(total["pseudo_restored"],
                                       total["pseudo_statements"])),
    }
    completion = sum(w * v for w, v in components.values())
    if not module_reports or total["procs"] == 0 or handler is None:
        if handler is None:
            completion = 0.0
            if not runtime_warning:
                runtime_warning = (
                    f"未找到/未指定 {VB_RUNTIME_FILES[version]}，"
                    "token 層未解碼，完成度歸零")
        elif not module_reports or total["procs"] == 0:
            completion = 0.0
    total["forms"] = len(forms)
    total["form_caption"] = sum(1 for f in forms if f["caption"])
    total["form_geometry"] = sum(1 for f in forms if f["geometry"])
    total["control_records"] = sum(len(f["control_records"]) for f in forms)
    total["control_count_total"] = sum(f["count_byte"] or 0 for f in forms)
    total["controls_total"] = sum(len(f["controls"]) for f in forms)
    total["controls_named"] = sum(
        sum(1 for c in f["controls"] if c) for f in forms)
    total["events_total"] = sum(len(f["events"]) for f in forms)
    total["events_named_control"] = event_named_count
    total["proc_name_direct"] = 0
    total["proc_name_total"] = total["procs"]
    total["declare_strings"] = len(declare_strings)
    total["declare_functions"] = len(declares)
    total["ext_descriptors"] = len(ext_descriptors)
    total["declare_link_matched"] = link_matched
    # 池記錄 link 非零（含 DLL 記錄）與外部描述子 w23 對照
    _pool_recs = declare_pool["records"] if declare_pool else []
    _link_nz = [r for r in _pool_recs if r["link"] not in (0, 0x48)]
    total["declare_link_records_nonzero"] = len(_link_nz)
    total["declare_link_records_matched"] = sum(
        1 for r in _link_nz if r["link"] in ext_by_w23)
    return {
        "vb_version": version,
        "vb_runtime_import": vb_runtime,
        "is_vb1": False,
        "supported": True,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(), "project": project, "runtime": runtime_info,
        "skipped_resources": skipped,
        "modules": module_reports,
        "forms": forms,
        "declares": declares,
        "declare_pool": declare_pool,
        "ext_descriptors": ext_descriptors,
        "declare_strings": declare_strings,
        "seg3_length": seg3info["seg3_len"],
        "naming": None,
        "proc_names": {str(k): {"name": v,
                                "source": "直呼叫描述子對應（程序/外部）"}
                       for k, v in sorted(call_names.items())},
        "totals": dict(total),
        "completion": {"percent": round(completion * 100, 1),
                       "components": {k: {"weight": w, "value": round(v, 4)}
                                      for k, (w, v) in components.items()}},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="VB1/VB2/VB3 p-code 解碼器（靜態分析）")
    ap.add_argument("exe", help="VB1/VB2/VB3 程式 exe 路徑")
    ap.add_argument("--runtime",
                    help="vbrun100/200/300.dll 路徑（未給自動找同目錄對應版）")
    ap.add_argument("--vb-version", choices=("auto", "1", "2", "3"),
                    default="auto",
                    help="版本（預設 auto 由 NE import 判定）")
    ap.add_argument("--module", type=int,
                    help="只解模組 N（VB1 為 RCDATA id，VB2/VB3 為 segment 編號）")
    ap.add_argument("--proc", help="符號表只顯示名稱含此字串者")
    ap.add_argument("--out", help="輸出目錄（report.txt/json + pseudo_basic.txt）")
    args = ap.parse_args(argv)
    vb_version = None if args.vb_version == "auto" else int(args.vb_version)
    report = analyze(args.exe, args.runtime, args.module, args.proc,
                     vb_version=vb_version)
    text = render_text(report)
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "report.txt"), "w",
                  encoding="utf-8") as f:
            f.write(text)
        with open(os.path.join(args.out, "pseudo_basic.txt"), "w",
                  encoding="utf-8") as f:
            f.write(render_pseudo(report))
        # JSON 不含完整指令清單時太大；保留但移除 declare_raw 已在內
        with open(os.path.join(args.out, "report.json"), "w",
                  encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print(f"已寫入 {args.out}/report.txt、report.json、pseudo_basic.txt")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
