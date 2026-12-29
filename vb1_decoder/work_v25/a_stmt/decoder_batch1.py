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
                                [--out 目錄] [--export-project 目錄]
                                [--scan] [--frm-to-text 目錄]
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
import hashlib
import json
import os
import re
import struct
import sys
import zlib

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
    0x349d: ('VARIANT_CMP_EQ_C', 'Variant = 分派（tag6 字串走 3190 String EQ，數值走 2fe2 FCMP_EQ；第十一輪 D 更正舊誤名 VARIANT_CMP_NE）'),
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
        # 第二十三輪 D：arg flag bit4 = ByVal（清除=ByRef，推定強證據：
        # 已知 API 對照 GetWindowRect lpRect flag0x80 ByRef、hWnd 0x90
        # ByVal；rodent ByVal=0x12、PDQ/Vmx ByRef 預設=0x02）。
        # type_code>8 為 UDT（型別名本體不在記錄內，明標未解）。
        args.append({"symoff": symoff, "name": glb_symmap.get(symoff),
                     "flag": flag, "type_code": typecode,
                     "type": ARG_TYPES.get(
                         typecode, f"UDT_{typecode}（型別名未解）"),
                     "byval": bool(flag & 0x10),
                     "extra": extra})
        p += 8
    dll = None
    alias = None
    tail = b""
    if p < len(raw):
        ln = raw[p]
        if 0 < ln <= 40 and p + 1 + ln <= len(raw):
            dll = raw[p + 1:p + 1 + ln].decode("latin1", "replace")
            tail = raw[p + 1 + ln:]
        else:
            # 第二十三輪 D：Alias 形式——入口名（無長度前綴的可印
            # 字串）在前、dll len-prefixed 在後（全語料 36/36 復原：
            # PutFocus Alias "SetFocus" Lib "user"、lclose Alias
            # "_lclose" Lib "kernel"、CodeBase v4*/a4*/d4* 等）。
            q = p
            while q < len(raw) and 32 <= raw[q] < 127:
                q += 1
            if q > p and q < len(raw) and 1 <= raw[q] <= 40 and \
                    q + 1 + raw[q] <= len(raw) and all(
                        32 <= c < 127 for c in raw[q + 1:q + 1 + raw[q]]):
                alias = raw[p:q].decode("latin1")
                dll = raw[q + 1:q + 1 + raw[q]].decode("latin1")
                tail = raw[q + 1 + raw[q]:]
    # 第二十三輪 D：flags 低 nibble = 回傳型別碼（同 ARG_TYPES 編碼；
    # 0=Sub、1=Integer、2=Long、6=String，rodent/VBDIAL/WINWIS 實測；
    # 舊判準 flags==0x02A1 漏 0x2e1/0x2a6/0x2e2 等，誤呈 Sub）。
    ret_code = flags & 0x0F
    return {"off": insn["off"], "desc": desc, "flags": flags,
            "is_function": ret_code != 0, "nargs": nargs,
            "return_type_code": ret_code,
            "return_type": ARG_TYPES.get(ret_code) if ret_code else None,
            "args": args, "dll": dll, "alias": alias,
            "tail_hex": tail.hex(), "total": total}


def declare_signature(decl, name):
    """完整 Declare 行（第二十三輪 D）：ByVal/ByRef + 回傳型別 + Alias。"""
    kind = "Function" if decl["is_function"] else "Sub"
    parts = []
    for a in decl["args"]:
        passing = "ByVal" if a.get("byval") else "ByRef"
        if a["type"] == "ctl":
            parts.append(f"{passing} {a['name'] or 'ctl'}")
        else:
            parts.append(f"{passing} {a['name'] or '?'} As {a['type']}")
    alias = f' Alias "{decl["alias"]}"' if decl.get("alias") else ""
    ret = f" As {decl['return_type']}" if decl.get("return_type") else ""
    return (f'Declare {kind} {name} Lib "{decl["dll"]}"{alias} '
            f'({", ".join(parts)}){ret}')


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
            return "' 程序尾清理（epilogue，非 Return/Exit）", True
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
            # 第二十三輪 E：路徑記錄後的單例變體（BBRRW
            # TheLetter_Change、SOTCALC OfferResponse 實測）：
            # [len][name][00 00 00] 後接 ff ff 或含空白的長度前綴
            # 字串（Immediate Window），舊 next 檢查全拒。
            if blob[off + 1 + ln:off + 1 + ln + 3] == b"\x00\x00\x00" \
                    and (blob[nxt:nxt + 2] == b"\xff\xff"
                         or (0 < ln2 <= 64
                             and nxt + 1 + ln2 <= len(blob)
                             and _fp_printable(
                                 blob[nxt + 1:nxt + 1 + ln2]))):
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
                # 第二十三輪 E：field40 錨定直解（符號記錄變體
                # [len][ident][00 00 00] 未入池/單例掃描者，
                # 指標本身即證據，不靠掃描啟發式）
                for d, f in f40.items():
                    if d in resolved:
                        continue
                    o = f + base
                    if 0 <= o < len(m.blob):
                        ln = m.blob[o]
                        nm = m.blob[o + 1:o + 1 + ln]
                        if 0 < ln <= 40 and _IDENT_RE.match(nm) and \
                                m.blob[o + 1 + ln:o + 1 + ln + 3] == \
                                b"\x00\x00\x00":
                            resolved[d] = nm.decode()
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
                    # 第二十三輪 D：完整簽名分級（證實/推定分開）
                    decl["signature_complete"] = bool(
                        decl["dll"] and not dname.startswith("Declare_desc")
                        and all(a["type_code"] <= 8 and a["name"]
                                for a in decl["args"]))
                    decl["signature_evidence"] = (
                        "名稱/參數名符號表、型別碼/回傳碼記錄內；"
                        "ByVal=arg flag bit4（推定強證據）；"
                        "回傳型別=flags 低 nibble（推定強證據）"
                        + ("；Alias 記錄尾字串" if decl.get("alias")
                           else "；無 Alias 欄（推定無別名）"))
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
            "pseudo_comment_only": pseudo_stats["comment_only"],
            "pseudo_restored_legacy_incl_comment":
                pseudo_stats["restored_legacy_incl_comment"],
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
    # 第十一輪 E：VB1 表單資源解析（23cc blob），與 GUI 共用 _fp_*
    vb1_forms = []
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        if blob[:2] == b"\x23\xcc":
            parsed = _fp_parse_vb1_form(blob)
            for _c in parsed["controls"]:
                _c["pictures"] = [{k: v for k, v in p.items()
                                   if k != "payload"}
                                  for p in _c.get("pictures") or []]
            parsed["pictures"] = [{k: v for k, v in p.items()
                                   if k != "payload"}
                                  for p in parsed.get("pictures") or []]
            parsed["rcdata_id"] = res["id"]
            vb1_forms.append(parsed)
    total_stats["forms"] = len(vb1_forms)
    total_stats["form_geometry"] = sum(
        1 for f in vb1_forms if f.get("geometry"))
    total_stats["control_records"] = sum(
        len(f["controls"]) for f in vb1_forms)
    total_stats["control_geometry"] = sum(
        1 for f in vb1_forms for c in f["controls"] if c.get("geometry"))
    return {
        "vb_version": 1,
        "vb_runtime_import": vb_runtime,
        "is_vb1": True,
        "supported": True,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(), "project": project, "runtime": runtime_info,
        "skipped_resources": skipped_resources,
        "modules": module_reports,
        "forms": vb1_forms,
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
            f"事件綁定 {t.get('events_total', 0)}（事件名證實 "
            f"{t.get('events_named', 0)}，尾段 index+事件表；"
            f"處理器命名 {t.get('events_named_control', 0)}），"
            f"其餘模組+序號推定；簽名 kind 證實 "
            f"{t.get('sig_kind_proven', 0)}/{t.get('sig_procs', 0)}、"
            f"參數數證實 {t.get('sig_nparam_proven', 0)}、"
            f"參數型別全證實 {t.get('sig_types_proven', 0)}、"
            f"Function {t.get('sig_functions', 0)}）")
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
            f"、符號偏移鍵對應函式 {t.get('declare_symbol_matched', 0)}"
            f"/{t.get('declare_functions', 0)}"
            f"（描述子 {t.get('ext_symbol_matched', 0)}"
            f"/{t.get('ext_descriptors', 0)}，核心簽名證實 "
            f"{t.get('declare_signature_complete', 0)}）")
        for form in report.get("forms") or []:
            ctls = [c for c in form.get("controls") or [] if c]
            lines.append(f"  表單 {form.get('name')}（RCDATA id"
                         f"{form.get('rcdata_id')}，控制項 {len(ctls)}"
                         f"，caption={form.get('caption')!r}"
                         f"，幾何={form.get('geometry')}）: "
                         + ", ".join(ctls[:20]))
            _menu_ctls = form.get("control_records") or \
                form.get("controls") or []
            _tree = _fp_menu_tree_lines(_menu_ctls)
            if _tree:
                lines.append("    選單列（階層/勾選/快捷鍵還原，"
                             "Enabled/Visible 推定明標）:")
                lines.extend("  " + _ln for _ln in _tree)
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
            f"寬鬆（註解不計） {_t.get('pseudo_restored', 0)}/{_n} "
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
        for decl in m.get("declares") or []:
            lines.append(decl["signature"] + "  ' "
                         + (decl.get("signature_evidence")
                            or decl.get("name_confidence") or ""))
        if m.get("declares"):
            lines.append("")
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
            return "' 程序尾清理（epilogue，非 Return/Exit）", True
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
             "comment_only": 0, "restored_legacy_incl_comment": 0,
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

    # 條件式迴圈尾範圍（第十一輪 D）：向後 IF 分支（Loop While/
    # Do While 尾）head=目標敘述、tail=分支敘述，供 Exit 落點判定
    cond_loop_ranges = []
    for _i, _s in enumerate(stmts):
        for _insn in _s["insns"]:
            if _insn["token"] in IF_TOKENS and _insn["operands"]:
                _h = stmt_at(tgt_off(_insn["operands"][0]))
                if _h < _i:
                    cond_loop_ranges.append((_h, _i))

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
            # 第十一輪 D：所在條件式迴圈尾落點同為 Return 時，
            # Exit Sub/Function 與 Exit Do 編譯目標相同、不可區分，
            # 明標推測，不一律宣稱 Exit Sub（VBDIAL ComLineInput）
            for _h, _tail in cond_loop_ranges:
                if _h <= idx <= _tail:
                    _after = [s for s in stmts[_tail + 1:t]
                              if not set(s["toks"]) <=
                              {0x2A5F, 0x366B, 0x3FD6, 0x135E,
                               0x18F9, 0x187A}
                              and not (len(s["toks"]) == 1 and
                                       s["toks"][0] in BRANCH_TOKENS)]
                    if not _after:
                        return ("Exit Function/Do ' 落點 Return，"
                                "種類推測" if entry.get("is_function")
                                else "Exit Sub/Do ' 落點 Return，"
                                "種類推測")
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
        _flags = classify_vb1_strict(text)
        if restored:
            stats["restored_legacy_incl_comment"] += 1
        if "comment_only" in _flags:
            stats["comment_only"] += 1
        elif restored:
            stats["restored"] += 1
        else:
            stats["partial"] += 1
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
VB2_OVERRIDE = {3375: 4, 3405: 4, 6941: 4, 7280: 4, 7662: 4, 7665: 4, 13102: 2, 13105: 2,
                0x1A75: 4, 0x1A8C: 4,  # FOR_LONG_SETUP[_B]：lods frame + mov si,es:[si] 取 Next cell 位址，共 4（模擬誤計 6）
                0x6231: 4}  # LOCAL_CLEANUP_B：lods frame、lods 型別表位移，共 4（callee inc si 為型別表指標非 p-code，模擬誤計 5）
VB3_SEMANTICS = {224: ('STORE', 'STORE_ARRAY_ELEM_B（陣列元素 store）'),
 106: ('LOAD', 'LOAD_ARRAY_ELEM_B（全域陣列元素 load）'),
 126: ('LOAD', 'LOAD_ARRAY_ELEM_C（陣列元素 load）'),
 204: ('STORE', 'STORE_ARRAY_ELEM（全域陣列元素 store）'),
 586: ('STORE', 'STORE_ARRAY_SINGLE_ELEM（fstps [bx]）'),
 1061: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR（元素位址 far ptr）'),
 1153: ('STORE', 'STORE_ARRAY_ELEM_RT_B（kind0f 字串元素 store，dispatch id31；第十三輪 A）'),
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
 11695: ('STORE', 'STORE_DESC_SINGLE_B（kind0c fstps [bx]；第十三輪 A）'),
 11918: ('STORE', 'STORE_DESC_VARIANT_B（kind0c Variant 描述子 store pop type；第十三輪 A）'),
 11980: ('STORE', 'STORE_DESC_WORD'),
 12088: ('STORE', 'STORE_LOCAL_INT'),
 12186: ('STORE', 'STORE_DESC_VAR（描述子字串/Variant 存入）'),
 12244: ('STORE', 'STORE_LOCAL_VARIANT_B（kind0c Variant 本機 store pop type；第十三輪 A）'),
 12797: ('LOAD', 'PUSH_LOCAL_ADDR（push ss:bp+slot）'),
 12815: ('LOAD', 'LOAD_DESC_INIT（推定）'),
 12852: ('LOAD', 'LOAD_DESC_REF（描述子參照載入）'),
 12939: ('LOAD', 'PUSH_DESC_FARREF'),
 12961: ('LOAD', 'PUSH_DESC_FARREF_B'),
 13022: ('STORE', 'STORE_DESC_STRING_C（kind0c 字串描述子 store dispatch id20；第十三輪 A）'),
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
VB3_OVERRIDE = {0x1A8F: 4,  # FOR_LONG_SETUP：lods frame + mov si,es:[si] 取 Next cell 位址，共 4（模擬誤計 2，FontMonster desync 根因）
 3320: 2,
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
 18829]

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
# 第十輪整合（2026-12-29）：長尾 Tier A（work_v10/longtail）、結構化
# 第二期誤名修正與 kind 群組（work_v10/structure）、Format$ 定案
# （work_v10/format_method：VB2 6A1C/VB3 7766 多指令 handler 尾呼叫
# dispatch id50，格式字串證據）、method 推定名擴充（id3/id12）。
# Tier B（Print/MsgBox/Int/圖形/Str$）維持明標不計 restored。
VB2_LABELS.update({
    # 誤名修正：1A64 For Setup Int（原 FOR_NEXT_STORE，oplen 6->4）；
    # 332E/3331 Variant ElseIf/If（原 CASE_BRANCH，非 Select）
    0x1A64: 'FOR_SETUP_INT', 0x332E: 'IF_FALSE_VARIANT_ELSEIF',
    0x3331: 'IF_FALSE_VARIANT',
    0x0D39: 'IF_BRANCH2_D', 0x0D43: 'IF_BRANCH2_E',
    0x0D57: 'IF_BRANCH2_F', 0x0CC8: 'DUP_SELECT', 0x0CFF: 'DUP_SELECT_B',
    0x0D73: 'END_SELECT_CLEANUP', 0x0DAD: 'END_SELECT_CLEANUP_B',
    # 0DA1 原 STACK_CLEANUP2 實為 End Select 清理（kind 0x25，identity）
    0x0DA1: 'END_SELECT_CLEANUP_C',
    0x1B24: 'FOR_VARIANT_CODE', 0x1DEE: 'NEXT_VARIANT',
    0x1DF1: 'NEXT_VARIANT_B', 0x1C6D: 'NEXT_INT_B', 0x1C70: 'NEXT_INT',
    0x1D85: 'EXIT_BRANCH', 0x1D88: 'EXIT_BRANCH_B',
    # 長尾 Tier A
    0x1958: 'DECLARE_FARCALL', 0x5DE2: 'DECLARE_ARG_FRAME',
    0x5E1B: 'DECLARE_RETURN', 0x19DB: 'RND_FN', 0x3A03: 'FDIV_SINGLE',
    0x3792: 'MOD_INT', 0x3779: 'DIV_INT', 0x380D: 'CMP_LE_INT_B',
    0x38B4: 'ADD_LONG', 0x38C7: 'SUB_LONG',
    0x692D: 'COERCE_VARIANT_STRING', 0x10B5: 'COERCE_VARIANT_STRING_B',
    0x1072: 'COERCE_VARIANT_INT', 0x107F: 'COERCE_VARIANT_LONG',
    0x4CF0: 'GET_PROP_IDX_B', 0x4CD2: 'SET_PROP_IDX_B',
    0x4D06: 'GET_PROP_IDX_C', 0x4ABF: 'SET_PROP_IDX_C',
    0x6E0E: 'ON_ERROR_GOTO', 0x0E35: 'BREAK_CHECK',
    0x2D53: 'STORE_DESC_VARIANT', 0x2F81: 'STORE_DESC_STRING',
    0x32D3: 'STORE_DESC_STRING_B', 0x3C3A: 'STR_EQ_SELECT',
    0x1103: 'PUSH_TYPE_8004', 0x1114: 'PUSH_TYPE_8005',
    0x11CD: 'PUSH_TYPE_8', 0x3602: 'PUSH_SINGLE_0',
    0x2E72: 'STORE_DESC_VARIANT_B', 0x3463: 'DO_MARK', 0x5B23: 'SINGLE_ARG_FRAME',
    0x3C79: 'STR_NE', 0x0DEA: 'ARG_FRAME_PUSH', 0x6A1C: 'FORMAT_FN',
    0x0425: 'LOAD_ARRAY_ELEM_H', 0x0481: 'STORE_ARRAY_ELEM_I',
    0x0129: 'LOAD_ARRAY_ELEM_J', 0x01E9: 'STORE_ARRAY_ELEM_K',
    0x4C13: 'LOAD_ARRAY_ELEM_L', 0x00B7: 'STORE_ARRAY_ELEM_M',
    0x0439: 'LOAD_ARRAY_ELEM_N', 0x013D: 'LOAD_ARRAY_ELEM_O',
    0x0572: 'STORE_ARRAY_ELEM_P', 0x003F: 'LOAD_ARRAY_ELEM_Q',
    0x00A1: 'STORE_ARRAY_ELEM_R', 0x04AC: 'LOAD_ARRAY_ELEM_S',
    0x050F: 'LOAD_ARRAY_ELEM_T',
})
VB3_SEMANTICS.update({
    # 誤名修正：1E08 Next Variant（原 SELECT_CASE，140 次誤呈）；
    # 0D4D Select 雙目標 dispatch（原 BRANCH2 誤渲染無條件 GoTo）
    0x1E08: ('LOOP', 'NEXT_VARIANT（Next Variant，kind 0x4d）'),
    0x1E0B: ('LOOP', 'NEXT_VARIANT_B（Next Variant code 入口）'),
    0x0D4D: ('BRANCH', 'IF_BRANCH2_C（Select 雙目標 dispatch）'),
    0x0D39: ('BRANCH', 'IF_BRANCH2_D（Select 雙目標，浮點清理）'),
    0x0D57: ('BRANCH', 'IF_BRANCH2_F（Select 雙目標，字串清理）'),
    0x0D09: ('BRANCH', 'IF_BRANCH_DUP（複製條件+分支）'),
    0x0CFF: ('BRANCH', 'DUP_SELECT_B（Select 值 dup）'),
    0x0D83: ('MARK', 'END_SELECT_CLEANUP（kind 0x25）'),
    0x0D98: ('MARK', 'END_SELECT_CLEANUP_D（kind 0x25）'),
    0x0DA1: ('MARK', 'END_SELECT_CLEANUP_C（kind 0x25）'),
    0x0DAD: ('MARK', 'END_SELECT_CLEANUP_B（kind 0x25）'),
    0x0DB0: ('MARK', 'END_SELECT_CLEANUP_E（kind 0x25）'),
    0x1B37: ('LOOP', 'FOR_VARIANT（For Variant marker，Step 隱含 1）'),
    0x1B3E: ('LOOP', 'FOR_VARIANT_CODE（For Variant，Step 顯式）'),
    0x1C87: ('LOOP', 'NEXT_INT_B（Next Integer kind 入口）'),
    0x1D9F: ('BRANCH', 'EXIT_BRANCH（Exit kind 0x3c）'),
    0x1DA2: ('BRANCH', 'BRANCH_ABS（無條件跳躍，oplen 修正 2）'),
    0x1F41: ('BRANCH', 'BRANCH_ABS_B（無條件跳躍，oplen 修正 2）'),
    # 長尾 Tier A
    0x34B4: ('BRANCH', 'IF_FALSE_VARIANT（Variant ElseIf 條件假跳）'),
    0x3503: ('BRANCH', 'IF_FALSE_INT（Integer 條件假跳）'),
    0x34FD: ('BRANCH', 'IF_FALSE_INT_B（Integer ElseIf 假跳）'),
    0x3515: ('BRANCH', 'LOOP_COND_46（kind 0x46）'),
    0x39B9: ('ARITH', 'CMP_GT_INT_B（Integer >）'),
    0x3980: ('ARITH', 'CMP_NE_INT_B（Integer <>）'),
    0x39A6: ('ARITH', 'CMP_GE_INT_B（Integer >=）'),
    0x3993: ('ARITH', 'CMP_LE_INT_B（Integer <=）'),
    0x38EF: ('ARITH', 'MUL_INT（Integer *）'),
    0x3918: ('ARITH', 'MOD_INT（Integer Mod）'),
    0x38FF: ('ARITH', 'DIV_INT（Integer \\）'),
    0x39DC: ('ARITH', 'NOT_INT（Integer Not）'),
    0x3A3A: ('ARITH', 'ADD_LONG（Long +）'),
    0x3A4D: ('ARITH', 'SUB_LONG（Long -）'),
    0x3AB5: ('ARITH', 'AND_LONG（Long And）'),
    0x3DF6: ('ARITH', 'STR_EQ（字串 =）'),
    0x3DFF: ('ARITH', 'STR_NE（字串 <>）'),
    0x4241: ('COERCE', 'VARIANT_DIV（Variant /）'),
    0x77B8: ('COERCE', 'VARIANT_CONCAT（Variant &）'),
    0x4C14: ('STORE', 'STORE_DESC_VARIANT（Variant 描述子存入）'),
    0x4BA3: ('LOAD', 'LOAD_DESC_VARIANT（Variant 描述子載入）'),
    0x2B15: ('LOAD', 'LOAD_DESC_VARIANT_B（Variant 描述子載入）'),
    0x2AE9: ('LOAD', 'LOAD_DESC_SINGLE_B（Single 描述子載入）'),
    0x065B: ('STORE', 'STORE_ARRAY_TYPED（typed 陣列存入）'),
    0x018A: ('LOAD', 'LOAD_ARRAY_ELEM_H（陣列元素 load）'),
    0x0572: ('STORE', 'STORE_ARRAY_ELEM_P（kind0f 字串元素 store；第十三輪 A）'),
    0x0055: ('LOAD', 'LOAD_ARRAY_ELEM_G（陣列元素 load）'),
    0x019E: ('LOAD', 'LOAD_ARRAY_ELEM_U（陣列元素 load）'),
    0x025E: ('STORE', 'STORE_ARRAY_ELEM_V（kind0f Single 元素 store fstps；第十三輪 A）'),
    0x00B7: ('STORE', 'STORE_ARRAY_ELEM_M（kind0f Integer 元素 store pop [bx]；第十三輪 A）'),
    0x0729: ('LOAD', 'LOAD_ARRAY_ELEM_E（陣列元素 load）'),
    0x32C8: ('STORE', 'STORE_DESC_STRING（字串描述子存入）'),
    0x387A: ('PUSH', 'PUSH_DOUBLE（inline Double 8B）'),
    0x3788: ('PUSH', 'PUSH_SINGLE_0（fldz）'),
    0x10F1: ('TYPE', 'PUSH_TYPE_8004'),
    0x1102: ('TYPE', 'PUSH_TYPE_8005'),
    0x19F5: ('PUSH', 'RND_FN（Rnd）'),
    0x1060: ('COERCE', 'COERCE_VARIANT_LONG（Variant->Long）'),
    0x7677: ('COERCE', 'COERCE_VARIANT_STRING（Variant->String）'),
    0x0F67: ('COERCE', 'SINGLE_TO_INT_B（fistp）'),
    0x0F64: ('COERCE', 'SINGLE_TO_INT_C（fistp）'),
    0x3BD6: ('ARITH', 'NEG_SINGLE（fchs）'),
    0x3BDF: ('ARITH', 'ABS_SINGLE（fabs）'),
    0x3DC0: ('ARITH', 'STR_EQ_SELECT（Select 字串等值測試）'),
    0x7EB6: ('BRANCH', 'ON_ERROR_GOTO（On Error 標籤）'),
    0x0E35: ('MARK', 'BREAK_CHECK（中斷旗標檢查 identity）'),
    0x0DEA: ('CALL', 'ARG_FRAME_PUSH（引數框 identity）'),
    0x6AD5: ('CALL', 'ARG_FRAME_STORE（引數框存入 identity）'),
    0x7766: ('STRING', 'FORMAT_FN（Format$，dispatch id50 證實）'),
})
# 第十一輪 A 長尾（work_v11/longtail/report.md）：Tier A 148 token
# handler 形狀整族定案計 restored；Tier B 192 token 推定明標
# explicit 不計。BOS 入口變體 4 token 改變分母，留待下輪未啟用。
VB2_LABELS.update({
    0x003A: 'LOAD_ARRAY_ELEM_ADDR_B',  # stmt 3 kind 入口陣列元素位址
    0x0052: 'LOAD_ARRAY_ELEM_G',  # stmt 4 入口 ['ax=000E'] 收斂本體 0055=LOAD_ARRAY_ELEM_G
    0x009E: 'STORE_ARRAY_ELEM_R',  # stmt 2 入口 ['ax=000F'] 收斂本體 00A1=LOAD_ARRAY_ELEM_R
    0x00B4: 'STORE_ARRAY_ELEM_M',  # stmt 2 入口 ['ax=000F'] 收斂本體 00B7=LOAD_ARRAY_ELEM_M
    0x00DD: 'STORE_ARRAY_ELEM',  # stmt 10 入口 ['ax=000F'] 收斂本體 00E0=STORE_ARRAY_ELEM
    0x00F0: 'LOAD_ARRAY_ELEM_ADDR_B',  # stmt 2 kind 入口陣列元素位址
    0x0132: 'LOAD_ARRAY_ELEM_ADDR_B',  # stmt 14 kind 入口陣列元素位址
    0x02B4: 'LOAD_ARRAY_ELEM_ADDR_B',  # stmt 1 kind 入口陣列元素位址
    0x0436: 'LOAD_ARRAY_ELEM_N',  # stmt 4 入口 ['ax=000E'] 收斂本體 0439=LOAD_ARRAY_ELEM_N
    0x0777: 'LOAD_ARRAY_ELEM_ADDR_B',  # stmt 6 lods desc; call 元素解析; push far addr
    0x077A: 'LOAD_ARRAY_ELEM_ADDR_B',  # stmt 3 lods desc; call 元素解析; push far addr
    0x0D83: 'FCOMPP_CLEANUP',  # stmt 1 FPU 二元/清理
    0x0D86: 'FCOMPP_CLEANUP',  # stmt 1 FPU 二元/清理
    0x0DA4: 'END_SELECT_CLEANUP_F',  # stmt 7 add sp,imm; NEXT
    0x0ED9: 'LONG_TO_SINGLE',  # stmt 6 fild dword [sp]; add sp,4
    0x2A57: 'CALL_METHOD_VT28',  # stmt 11 pop obj; push obj; ax=0x28 vtable dispatch
    0x2A67: 'LOAD_GLOBAL_INT_DEREF',  # stmt 3 入口 ['ax=000B'] 收斂本體 2A6A=LOAD_GLOBAL_INT_DEREF
    0x2A84: 'LOAD_GLOBAL_VARIANT_C',  # stmt 2 入口 ['ax=000B'] 收斂本體 2A87=LOAD_GLOBAL_VARIANT_C
    0x2B50: 'LOAD_DESC_DWORD',  # stmt 17 push [bx+2],[bx]
    0x2BD4: 'LOAD_LOCAL_STRING_DEREF',  # stmt 14 入口 ['ax=000B'] 收斂本體 2BD7=LOAD_LOCAL_STRING_DEREF
    0x2C2E: 'LOAD_LOCAL_SINGLE_B',  # stmt 1 fld dword [bp+di] far
    0x2C31: 'LOAD_LOCAL_SINGLE_B',  # stmt 15 fld dword [bp+di] far
    0x2C64: 'LOAD_LOCAL_VARIANT_C',  # stmt 2 local Variant tag dispatch load
    0x2C9C: 'LOAD_LOCAL_LONG',  # stmt 13 入口 ['ax=0C0B', 'ax=040B', 'ax=080B', 'ax=000B'] 收斂本體 2CA8=LOAD_LOCAL_LONG
    0x2CA2: 'LOAD_LOCAL_LONG',  # stmt 1 入口 ['ax=080B', 'ax=000B'] 收斂本體 2CA8=LOAD_LOCAL_LONG
    0x2D36: 'STORE_GLOBAL_INT',  # stmt 2 入口 ['ax=000C'] 收斂本體 2D39=STORE_GLOBAL_INT
    0x2D50: 'STORE_DESC_VARIANT',  # stmt 2 入口 ['ax=000C'] 收斂本體 2D53=STORE_DESC_VARIANT
    0x2EBB: 'STORE_DESC_WORD_B',  # stmt 13 pop word 存 desc
    0x2F58: 'STORE_LOCAL_SINGLE_B',  # stmt 1 fstp dword [bp+di]
    0x2F5B: 'STORE_LOCAL_SINGLE_B',  # stmt 4 fstp dword [bp+di]
    0x3086: 'STORE_LOCAL_WORD_C',  # stmt 5 pop word 存 far [bp+di]
    0x3089: 'STORE_LOCAL_WORD_C',  # stmt 6 pop word 存 far [bp+di]
    0x30E3: 'STORE_LOCAL_SINGLE_C',  # stmt 4 fstp dword far [bp+di]
    0x3151: 'LOAD_DESC_FARREF',  # stmt 16 push seg,[bx] far 參照
    0x3161: 'LOAD_GLOBAL_VALUE',  # stmt 2 入口 ['ax=000B'] 收斂本體 3164=LOAD_GLOBAL_VALUE
    0x31D2: 'LOAD_LOCAL_ADDR_B',  # stmt 9 入口 ['ax=140B', 'ax=100B', 'ax=080B', 'ax=0C0B', 'ax=040B', 'ax=000B'] 收斂本體 31E4=LOAD_LOCAL_ADDR_B
    0x3232: 'LOAD_DESC_FARREF_B',  # stmt 9 push seg,[bx],[bx-2]
    0x3256: 'LOAD_DESC_VARIANT_REF',  # stmt 7 push ss,bp+desc,type Variant 引數參照
    0x3259: 'LOAD_DESC_VARIANT_REF',  # stmt 17 push ss,bp+desc,type Variant 引數參照
    0x32D0: 'STORE_DESC_STRING_B',  # stmt 7 入口 ['ax=000C'] 收斂本體 32D3=STORE_DESC_STRING_B
    0x34AB: 'CLOSE_FILES',  # stmt 23 id80 helper=6C07 ret=none prefix=[26 ad 50]
    0x34CE: 'ASSIGN_REF_MODE4',  # stmt 5 id100 helper=6C07 ret=none prefix=[26 ad 83 f8 ff 74 01 50]
    0x34DC: 'ASSIGN_REF_MODE6',  # stmt 2 id101 helper=6C07 ret=none prefix=[26 ad 83 f8 ff 74 01 50]
    0x34EA: 'ASSIGN_REF_MODE5',  # stmt 5 id121 helper=6C07 ret=none prefix=[26 ad 83 f8 ff 74 01 50]
    0x34F8: 'ASSIGN_REF_MODE7',  # stmt 2 id122 helper=6C07 ret=none prefix=[26 ad 83 f8 ff 74 01 50]
    0x35B5: 'OPEN_FILE_DEFAULT',  # stmt 23 id107 helper=6C07 ret=none prefix=[6a ff b8 8f 00 26 ad 50]
    0x3614: 'PUSH_SINGLE_CONST_00030002',  # stmt 10 常數表 fld dword
    0x3621: 'PUSH_SINGLE_CONST_00040003',  # stmt 3 常數表 fld dword
    0x3628: 'PUSH_SINGLE_CONST_00050004',  # stmt 4 常數表 fld dword
    0x362F: 'PUSH_SINGLE_CONST_00060005',  # stmt 1 常數表 fld dword
    0x363D: 'PUSH_SINGLE_CONST_00080007',  # stmt 2 常數表 fld dword
    0x36AB: 'PUSH_IMM16',  # stmt 18 入口 ['ax=00E5'] 收斂本體 36AE=PUSH_IMM16
    0x36F4: 'PUSH_DOUBLE',  # stmt 15 fld qword es:[si]; si+=8
    0x380A: 'CMP_LE_INT_B',  # stmt 1 入口 ['ax=00E2'] 收斂本體 380D=CMP_LE_INT_B
    0x381D: 'CMP_GE2_INT',  # stmt 1 入口 ['ax=00DE'] 收斂本體 3820=CMP_GE2_INT
    0x3830: 'CMP_GT_INT',  # stmt 3 入口 ['ax=00DF'] 收斂本體 3833=CMP_GT_INT
    0x3843: 'CMP_LT_INT_B',  # stmt 6 入口 ['ax=00E3'] 收斂本體 3846=CMP_LT_INT_B
    0x39F1: 'FSUB_SINGLE_B',  # stmt 5 FPU 二元/清理
    0x2316: 'GRAPHICS_COORD_32_G',  # v24A mov di,0x32 座標對入口
    0x6018: 'STORE_FIELD_VARIANT_B',  # v24A pop base; 存 8B Variant 欄位
    0x3A44: 'INT_FN',  # stmt 37 id148 helper=6C07 ret=none prefix=[]
    0x3A4A: 'FIX_FN',  # stmt 8 id146 helper=6C07 ret=none prefix=[]
    0x3A91: 'SGN_FN',  # stmt 3 call FPU 比較; push -1/0/1 符號
    0x4270: 'CMP_VARIANT_TEST',  # stmt 4 入口 ['ax=0026'] 收斂本體 4273=CMP_VARIANT_TEST
    0x4864: 'PUSH_FRAME_WORDS',  # stmt 11 入口 ['ax=0077'] 收斂本體 4867=PUSH_FRAME_WORDS
    0x487C: 'CALL_METHOD_VT2C',  # stmt 10 pop obj; push obj; ax=0x2c vtable dispatch
    0x49F7: 'LOAD_OBJECT_DESC_GUESS',  # stmt 5 desc 物件參照 load 身分未定
    0x4A68: 'LOAD_OBJECT_DESC_GUESS',  # stmt 2 desc 物件參照 load 身分未定
    0x55B1: 'CALL_PROC_C',  # stmt 5 入口 ['ax=080E', 'ax=100E', 'ax=040E', 'ax=0C0E', 'ax=000E'] 收斂本體 55C0=CALL_PROC_C
    0x55BA: 'CALL_PROC_C',  # stmt 1 入口 ['ax=0C0E', 'ax=000E'] 收斂本體 55C0=CALL_PROC_C
    0x5DAB: 'SINGLE_ARG_FRAME_B',  # stmt 14 call frame resolve; fstp dword [bp+di]; push far arg
    0x5EF1: 'LOAD_FIELD_DWORD',  # stmt 33 pop far ptr; push [bx+2],[bx]
    0x5F35: 'LOAD_FIELD_SINGLE',  # stmt 7 pop far ptr; fld dword [bx]
    0x5FC3: 'STORE_FIELD_DWORD_B',  # stmt 7 pop far ptr 後 pop dword 存 field
    0x5FF9: 'STORE_FIELD_DWORD',  # stmt 19 pop far ptr; pop dword 存入
    0x603D: 'STORE_FIELD_SINGLE',  # stmt 14 pop far ptr; fstp 存入
    0x64D4: 'LOAD_DESC_DWORD_B',  # stmt 4 call desc resolve; push dword
    0x659F: 'STORE_DESC_WORD_C',  # stmt 8 call desc resolve; pop word 存入
})
VB2_LABELS.update({
    0x079D: 'LOAD_OBJ_FLAG',  # stmt 4 屬性 field 參照 load
    0x0DFA: 'FAR_STUB_GUESS',  # stmt 17 call fixup + lcall 佔位 selector，身分未證
    0x10A6: 'LODS_OP_GUESS',  # stmt 3 lods operand 未匹配 head=26 ad 5b 03 db 2e ff a7 8a 10 ab 1c b8 6a 00 bf
    0x19E1: 'DISPATCH_26_GUESS',  # stmt 1 id26 helper=6BDA ret=fld_single prefix=[83 ec 04 8b dc 9b 36 d9 1f 90 9b]
    0x1A5E: 'DISPATCH_61_GUESS',  # stmt 6 id61 helper=6BE9 ret=push_variant_double prefix=[]
    0x1A75: 'LODS_OP_GUESS',  # stmt 4 lods operand 未匹配 head=26 ad 97 59 89 0b 58 89 43 02 5a 5b 1f 89 17 26
    0x1CA4: 'LODS_OP_GUESS',  # stmt 2 lods operand 未匹配 head=26 ad 97 8b 0b 8b 43 02 5b 1f 01 0f 70 e4 0b c9
    0x1CA7: 'LODS_OP_GUESS',  # stmt 2 lods operand 未匹配 head=26 ad 97 8b 0b 8b 43 02 5b 1f 01 0f 70 e4 0b c9
    0x1CEE: 'LODS_OP_GUESS',  # stmt 1 lods operand 未匹配 head=26 ad 97 5b 1f 8b 0b 8b 53 02 03 0f 13 57 02 70
    0x2108: 'GRAPHICS_FRAME_GUESS',  # stmt 35 圖形/Print frame 設定
    0x211B: 'GRAPHICS_FRAME_GUESS',  # stmt 84 圖形/Print frame 設定
    0x22CD: 'GRAPHICS_COORD_GUESS',  # stmt 2 座標對槽
    0x22DA: 'GRAPHICS_COORD_GUESS',  # stmt 3 座標對槽
    0x23BE: 'FPU_CMP_GUESS',  # stmt 4 FPU 比較/入口
    0x23C7: 'FPU_CMP_GUESS',  # stmt 5 FPU 比較/入口
    0x2BF1: 'DESC_OP_GUESS',  # stmt 3 lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 8b 1b 8e 5b 02 ff 77 02 ff 37 36
    0x2CD1: 'DESC_OP_GUESS',  # stmt 1 lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 9b d9 03 26 ad ff e0 0b 10 b8 0b
    0x2CD4: 'DESC_OP_GUESS',  # stmt 2 lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 9b d9 03 26 ad ff e0 0b 10 b8 0b
    0x2DCA: 'DESC_OP_GUESS',  # stmt 1 lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 8b 5f fe 36 ff 36 1a 1d e9 bf 32
    0x2E4F: 'STR_REGISTER_GUESS',  # stmt 5 id31 helper=6C07 ret=none prefix=[26 ad 93 8b 0f e3 51 ff 77 02 51]
    0x2F10: 'LODS_OP_GUESS',  # stmt 1 lods operand 未匹配 head=26 ad 97 8b 5d fe 1e e9 7f 31 0c 04 b8 0c 00 26
    0x2F2F: 'DESC_OP_GUESS',  # stmt 2 lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 8f 03 8f 43 02 26 ad ff e0 0c 14
    0x311A: 'STR_REGISTER_GUESS',  # stmt 1 id31 helper=6C07 ret=none prefix=[b8 0c 00 26 ad 93 8b 3f ff 73 02 ff 33]
    0x3194: 'LODS_OP_GUESS',  # stmt 1 lods operand 未匹配 head=26 ad 1e 50 26 ad ff e0 0b 1c b8 0b 00 26 ad 93
    0x31A6: 'LODS_OP_GUESS',  # stmt 6 lods operand 未匹配 head=26 ad 1e 50 26 ad ff e0 0b 1c b8 0b 00 26 ad 93
    0x326F: 'LOAD_FIELD_STRING_GUESS',  # stmt 2 id18 helper=6BEE ret=push_dword prefix=[26 ad 93 36 ff 36 1a 1d ff 37 ff 77 fe]
    0x3296: 'LOAD_FIELD_STRING_GUESS',  # stmt 9 id18 helper=6BEE ret=push_dword prefix=[26 ad 93 8b 47 fe 8b 1f 03 dd 16 53 50]
    0x3481: 'DISPATCH_91_GUESS',  # stmt 2 id91 helper=6BF3 ret=push_word prefix=[]
    0x348D: 'DISPATCH_95_GUESS',  # stmt 6 id95 helper=6BF3 ret=push_word prefix=[]
    0x3493: 'DISPATCH_92_GUESS',  # stmt 1 id92 helper=6BEE ret=push_dword prefix=[]
    0x3506: 'FILE_INPUT_END',  # stmt 16 id114 helper=6C07 ret=none prefix=[]
    0x350C: 'FILE_INPUT_SETUP_GUESS',  # stmt 22 id81 helper=6C07 ret=none prefix=[]
    0x3512: 'FILE_INPUT_VAR_GUESS',  # stmt 6 id123 helper=6C07 ret=none prefix=[]
    0x3518: 'DISPATCH_124_GUESS',  # stmt 2 id124 helper=6C07 ret=none prefix=[]
    0x3530: 'FILE_INPUT_VAR_B_GUESS',  # stmt 8 id127 helper=6C07 ret=none prefix=[33 c0 50 b8 82 00]
    0x357C: 'PRINT_FRAME_GUESS',  # stmt 6 push 0,0,cx,dx,bx,ax frame
    0x35D5: 'FILE_PRINT_SETUP_GUESS',  # stmt 35 id79 helper=6C07 ret=none prefix=[]
    0x3704: 'LODS_OP_GUESS',  # stmt 14 lods operand 未匹配 head=26 ad 92 26 ad 50 52 26 ad ff e0 ed 00 26 ad 26
    0x3707: 'LODS_OP_GUESS',  # stmt 3 lods operand 未匹配 head=26 ad 92 26 ad 50 52 26 ad ff e0 ed 00 26 ad 26
    0x389E: 'LODS_OP_GUESS',  # stmt 1 lods operand 未匹配 head=26 ad ff e0 d1 00 58 99 f7 d8 13 d2 52 26 ad ff
    0x3998: 'VARIANT_OP_GUESS',  # stmt 4 Variant 運算表入口（and/or/xor 族）
    0x39BC: 'VARIANT_OP_GUESS',  # stmt 5 Variant 運算表入口（and/or/xor 族）
    0x39CB: 'VARIANT_OP_GUESS',  # stmt 3 Variant 運算表入口（and/or/xor 族）
    0x39DB: 'VARIANT_OP_GUESS',  # stmt 2 Variant 運算表入口（and/or/xor 族）
    0x3AF0: 'DISPATCH_155_GUESS',  # stmt 1 id155 helper=6C07 ret=none prefix=[e8 89 ff b8 ff ff 72 01 40 50 26 ad ff e0 a3 00]
    0x3C55: 'VARIANT_OP_GUESS',  # stmt 2 Variant 運算表入口（and/or/xor 族）
    0x3C5E: 'VARIANT_OP_GUESS',  # stmt 2 Variant 運算表入口（and/or/xor 族）
    0x3C8B: 'CASE_RANGE_INT',  # 第十二輪 D：pop hi/lo/val 範圍比較
    0x3CA0: 'CASE_RANGE_SINGLE',  # 第十二輪 D：FPU 範圍比較
    0x3FC6: 'VARIANT_OP_GUESS',  # stmt 11 Variant 運算表入口（and/or/xor 族）
    0x4163: 'VARIANT_OP_GUESS',  # stmt 8 Variant 運算表入口（and/or/xor 族）
    0x4178: 'VARIANT_OP_GUESS',  # stmt 3 Variant 運算表入口（and/or/xor 族）
    0x4576: 'VARIANT_NEG_B',  # stmt 3 pop bx; jmp cs:[bx+table]
    0x458E: 'VARIANT_INT_B',  # stmt 3 pop bx; jmp cs:[bx+table]
    0x4D4C: 'OBJECT_ASSIGN',  # stmt 7 vtable 0x10/0x14 物件指派/參照解析
    0x4FAD: 'DISPATCH_68_GUESS',  # stmt 1 id68 helper=6BEE ret=push_dword prefix=[]
    0x4FB3: 'DISPATCH_62_GUESS',  # stmt 1 id62 helper=6BEE ret=push_dword prefix=[]
    0x4FBF: 'DISPATCH_75_GUESS',  # stmt 1 id75 helper=6BE9 ret=push_variant_double prefix=[6a 01]
    0x4FDF: 'DISPATCH_8_GUESS',  # stmt 1 id8 helper=6BEE ret=push_dword prefix=[]
    0x4FE5: 'RND_FN_GUESS',  # stmt 10 id39 helper=6BDA ret=fld_single prefix=[]
    0x4FF0: 'FAR_STUB_GUESS',  # stmt 1 call fixup + lcall 佔位 selector，身分未證
    0x5002: 'FAR_STUB_GUESS',  # stmt 7 call fixup + lcall 佔位 selector，身分未證
    0x501E: 'FAR_STUB_GUESS',  # stmt 51 call fixup + lcall 佔位 selector，身分未證
    0x502A: 'FAR_STUB_GUESS',  # stmt 17 call fixup + lcall 佔位 selector，身分未證
    0x5036: 'FAR_STUB_GUESS',  # stmt 2 call fixup + lcall 佔位 selector，身分未證
    0x5051: 'FAR_STUB_GUESS',  # stmt 2 call fixup + lcall 佔位 selector，身分未證
    0x507B: 'DISPATCH_77_GUESS',  # stmt 1 id77 helper=6C07 ret=none prefix=[]
    0x5087: 'DISPATCH_83_GUESS',  # stmt 1 id83 helper=6BEE ret=push_dword prefix=[]
    0x50CC: 'DISPATCH_86_GUESS',  # stmt 7 id86 helper=6BEE ret=push_dword prefix=[6a 00 b8 4b 01]
    0x50E3: 'DISPATCH_89_GUESS',  # stmt 2 id89 helper=6BEE ret=push_dword prefix=[]
    0x532B: 'PRINT_DISPATCH_GUESS',  # stmt 4 Print 分派表
    0x53A8: 'RUNTIME_STMT_AL71_GUESS',  # stmt 2 al 分派 runtime 敘述（Print/Cls 族）
    0x53F7: 'PRINT_DISPATCH_GUESS',  # stmt 10 Print 分派表
    0x541D: 'RUNTIME_STMT_AL78_GUESS',  # stmt 4 al 分派 runtime 敘述（Print/Cls 族）
    0x5423: 'RUNTIME_STMT_AL72_GUESS',  # stmt 16 al 分派 runtime 敘述（Print/Cls 族）
    0x544B: 'RUNTIME_STMT_AL74_GUESS',  # stmt 86 al 分派 runtime 敘述（Print/Cls 族）
    0x5466: 'RUNTIME_STMT_AL6F_GUESS',  # stmt 6 al 分派 runtime 敘述（Print/Cls 族）
    0x54AC: 'PRINT_MODE_GUESS',  # stmt 6 id130 helper=6C1B ret=continuation prefix=[]
    0x5AA8: 'FAR_STUB_GUESS',  # stmt 10 call fixup + lcall 佔位 selector，身分未證
    0x5F6C: 'LODS_OP_GUESS',  # stmt 2 lods operand 未匹配 head=26 ad 97 36 8e 1e 1a 1d 5b 03 5d 06 1f 8b 07 8b
    0x6078: 'LODS_OP_GUESS',  # stmt 1 lods operand 未匹配 head=26 ad 97 36 8e 1e 1a 1d 5b 03 5d 06 1f e9 8b cd
    0x62A3: 'LODS_OP_GUESS',  # stmt 7 lods operand 未匹配 head=26 ad 8c da 97 36 8e 1e 1a 1d 5b 03 5d 06 1f 8b
    0x6399: 'LOAD_FIELD_STRING_GUESS',  # stmt 7 id18 helper=6BEE ret=push_dword prefix=[26 ad 93 58 36 8e 1e 1a 1d 03 47 06 50 ff 77 fe]
    0x63B2: 'DISPATCH_20_GUESS',  # stmt 9 id20 helper=6C07 ret=none prefix=[26 ad 93 58 36 8e 1e 1a 1d 03 47 06 50 ff 77 fe]
    0x6587: 'LOAD_RECORD_REF_GUESS',  # stmt 14 call resolve; push ds,bx 記錄參照
    0x66FE: 'DOEVENTS_GUESS',  # stmt 6 id27 helper=6C07 ret=none prefix=[]
    0x6704: 'DISPATCH_28_GUESS',  # stmt 5 id28 helper=6C07 ret=none prefix=[83 ec 08 8b dc 9b 36 dd 1f 90 9b]
    0x6787: 'ASC_FN_GUESS',  # stmt 3 id5 helper=6BF3 ret=push_word prefix=[]
    0x67C0: 'LOAD_OBJ_FLAG',  # stmt 7 屬性 field 參照 load
    0x67EB: 'LOAD_OBJ_FLAG',  # stmt 5 屬性 field 參照 load
    0x68C6: 'CSTR_GUESS',  # stmt 14 id46 helper=6BEE ret=push_dword prefix=[]
    0x68CC: 'DISPATCH_48_GUESS',  # stmt 2 id48 helper=6BEE ret=push_dword prefix=[83 ec 04 8b dc 9b 36 d9 1f 90 9b]
    0x6952: 'DISPATCH_41_GUESS',  # stmt 6 id41 helper=6BEE ret=push_dword prefix=[]
    0x6958: 'VAL_FN_GUESS',  # stmt 12 id11 helper=6BDF ret=fld_double prefix=[]
    0x6D9C: 'LODS_OP_GUESS',  # stmt 9 lods operand 未匹配 head=26 ad 83 f8 ff 74 18 83 7e f6 00 74 05 89 46 f6
})
VB3_SEMANTICS.update({
    0x0070: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind 入口陣列元素位址）'),  # stmt 1
    0x04AC: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc]; call 元素位址解析; push far addr）'),  # stmt 10
    0x04B6: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind 入口陣列元素位址）'),  # stmt 2
    0x0506: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind 入口陣列元素位址）'),  # stmt 2
    0x068C: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind 入口陣列元素位址）'),  # stmt 2
    0x06E8: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc]; call 元素位址解析; push far addr）'),  # stmt 32
    0x0709: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc]; call 元素位址解析; push far addr）'),  # stmt 44
    0x077A: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（lods desc; call 元素解析; push far addr）'),  # stmt 5
    0x0ED9: ('COERCE', 'LONG_TO_SINGLE（fild dword [sp]; add sp,4）'),  # stmt 11
    0x0F2E: ('COERCE', 'PRECISION_SINGLE（fld1;fldcw;fmulp 精度捨入 identity）'),  # stmt 25
    0x0F49: ('COERCE', 'PRECISION_DOUBLE（fld1;fldcw;fmulp 精度捨入 identity）'),  # stmt 36
    0x104D: ('COERCE', "COERCE_DISPATCH（入口 ['ax=006A'] 收斂本體 1050=COERCE_DISPATCH）"),  # stmt 3
    0x2A73: ('CALL', 'CALL_METHOD_VT28（pop obj; push obj; ax=0x28 vtable dispatch）'),  # stmt 29
    0x2A83: ('LOAD', "LOAD_GLOBAL_WORD（入口 ['ax=000B'] 收斂本體 2A86=LOAD_GLOBAL_WORD）"),  # stmt 16
    0x2A9D: ('LOAD', "LOAD（入口 ['ax=080B', 'ax=000B'] 收斂本體 2AA3=LOAD）"),  # stmt 18
    0x2B69: ('LOAD', "LOAD_DESC_DWORD（入口 ['ax=000B'] 收斂本體 2B6C=LOAD_DESC_DWORD）"),  # stmt 3
    0x2B94: ('LOAD', 'LOAD_DESC_SINGLE_B2（fld dword [bx]）'),  # stmt 5
    0x2BF0: ('LOAD', "LOAD_LOCAL_FAR（入口 ['ax=000B'] 收斂本體 2BF3=LOAD_LOCAL_FAR）"),  # stmt 19
    0x2C4A: ('LOAD', 'LOAD_LOCAL_SINGLE_B（fld dword [bp+di] far）'),  # stmt 5
    0x2C4D: ('LOAD', 'LOAD_LOCAL_SINGLE_B（fld dword [bp+di] far）'),  # stmt 17
    0x2C68: ('LOAD', 'LOAD_LOCAL_DOUBLE_B（fld qword far [bp+di]）'),  # stmt 11
    0x2C80: ('LOAD', 'LOAD_LOCAL_VARIANT_C（local Variant tag dispatch load）'),  # stmt 15
    0x2CB8: ('LOAD', "LOAD_DESC_C（入口 ['ax=0C0B', 'ax=040B', 'ax=080B', 'ax=000B'] 收斂本體 2CC4=LOAD_DESC_C）"),  # stmt 1
    0x2CBE: ('LOAD', "LOAD_DESC_C（入口 ['ax=080B', 'ax=000B'] 收斂本體 2CC4=LOAD_DESC_C）"),  # stmt 3
    0x2CC1: ('LOAD', "LOAD_DESC_C（入口 ['ax=000B'] 收斂本體 2CC4=LOAD_DESC_C）"),  # stmt 4
    0x2CFE: ('LOAD', 'LOAD_LOCAL_DOUBLE（fld qword [bp+di]）'),  # stmt 17
    0x2D52: ('STORE', "STORE_GLOBAL_WORD（入口 ['ax=000C'] 收斂本體 2D55=STORE_GLOBAL_WORD）"),  # stmt 17
    0x2D6F: ('STORE', 'STORE_GLOBAL_DWORD（pop dword 存全域）'),  # stmt 15
    0x2DF8: ('STORE', 'STORE_GLOBAL_VARIANT（全域 Variant tag 指派）'),  # stmt 8
    0x2E25: ('STORE', 'STORE_GLOBAL_VARIANT_B（全域 Variant 指派變體）'),  # stmt 14
    0x2ED7: ('STORE', 'STORE_DESC_WORD_B（pop word 存 desc）'),  # stmt 14
    0x30A2: ('STORE', 'STORE_LOCAL_WORD_C（pop word 存 far [bp+di]）'),  # stmt 4
    0x30A5: ('STORE', 'STORE_LOCAL_WORD_C（pop word 存 far [bp+di]）'),  # stmt 11
    0x30FF: ('STORE', 'STORE_LOCAL_SINGLE_C（fstp dword far [bp+di]）'),  # stmt 14
    0x315B: ('LOAD', 'LOAD_DESC_FARREF（push seg,[bx] far 參照）'),  # stmt 47
    0x316D: ('LOAD', 'LOAD_DESC_FARREF（push seg,[bx] far 參照）'),  # stmt 39
    0x3180: ('STORE', 'STORE_GLOBAL_VARIANT（全域 Variant tag 指派）'),  # stmt 1
    0x31FA: ('LOAD', "LOAD_LOCAL_ADDR_C（入口 ['ax=040B', 'ax=000B'] 收斂本體 3200=LOAD_LOCAL_ADDR_C）"),  # stmt 11
    0x3237: ('LOAD', 'LOAD_DESC_FARREF_C（push seg,bp 偏移 far 參照）'),  # stmt 18
    0x3275: ('LOAD', 'LOAD_DESC_VARIANT_REF（push ss,bp+desc,type Variant 引數參照）'),  # stmt 7
    0x3631: ('CALL', 'CLOSE_FILES（id80 helper=7958 ret=none prefix=[26 ad 50]）'),  # stmt 32
    0x3662: ('STORE', 'ASSIGN_REF_MODE6（id101 helper=7958 ret=none prefix=[26 ad 83 f8 ff 74 01 50]）'),  # stmt 45
    0x367E: ('STORE', 'ASSIGN_REF_MODE7（id122 helper=7958 ret=none prefix=[26 ad 83 f8 ff 74 01 50]）'),  # stmt 34
    0x373B: ('CALL', 'OPEN_FILE_DEFAULT（id107 helper=7958 ret=none prefix=[6a ff b8 8f 00 26 ad 50]）'),  # stmt 29
    0x3740: ('CALL', 'OPEN_FILE_LEN（id107 helper=7958 ret=none prefix=[26 ad 50]）'),  # stmt 22
    0x37A7: ('PUSH', 'PUSH_SINGLE_CONST_00040003（常數表 fld dword）'),  # stmt 1
    0x37AE: ('PUSH', 'PUSH_SINGLE_CONST_00050004（常數表 fld dword）'),  # stmt 13
    0x37B5: ('PUSH', 'PUSH_SINGLE_CONST_00060005（常數表 fld dword）'),  # stmt 1
    0x37BC: ('PUSH', 'PUSH_SINGLE_CONST_00070006（常數表 fld dword）'),  # stmt 9
    0x37C3: ('PUSH', 'PUSH_SINGLE_CONST_00080007（常數表 fld dword）'),  # stmt 6
    0x37CA: ('PUSH', 'PUSH_SINGLE_CONST_00090008（常數表 fld dword）'),  # stmt 1
    0x37DF: ('PUSH', "PUSH_0（入口 ['ax=012B', 'ax=00E4'] 收斂本體 37E5=PUSH_0）"),  # stmt 36
    0x3831: ('PUSH', "PUSH_IMM16（入口 ['ax=00E5'] 收斂本體 3834=PUSH_IMM16）"),  # stmt 3
    0x3844: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind 入口陣列元素位址）'),  # stmt 39
    0x3BCA: ('ARITH', 'INT_FN（id148 helper=7958 ret=none prefix=[]）'),  # stmt 37
    0x3C17: ('ARITH', 'SGN_FN（call FPU 比較; push -1/0/1 符號）'),  # stmt 10
    0x3C2A: ('ARITH', 'SGN_FN（call FPU 比較; push -1/0/1 符號）'),  # stmt 8
    0x4A15: ('LOAD', 'LOAD_FAR_OBJECT_THIS（push ss:[8],ss:[6] 目前物件 far 參照）'),  # stmt 14
    0x4A2A: ('CALL', 'CALL_METHOD_VT2C（pop obj; push obj; ax=0x2c vtable dispatch）'),  # stmt 16
    0x4BCC: ('LOAD', 'LOAD_FAR_OBJECT_LOCAL（local 物件 far 參照 load）'),  # stmt 18
    0x4D51: ('EXPR', 'GET_PROP_IDX_D（kind 入口索引屬性參照（比照 GET_PROP_IDX））'),  # stmt 14
    0x4EC7: ('EXPR', 'GET_PROP_IDX_D（kind 入口索引屬性參照（比照 GET_PROP_IDX））'),  # stmt 4
    0x4EDD: ('STORE', 'SET_PROP_IDX_D（索引屬性 store dx=0 尾 dispatch kind0x12；第十三輪 A）'),  # stmt 4
    0x6845: ('CALL', 'ARG_FRAME_B（引數框建立/清理 identity（pop far ptr push frame addr））'),  # stmt 16
    0x68FF: ('CALL', 'ARG_FRAME_B（引數框建立/清理 identity（pop far ptr push frame addr））'),  # stmt 16
    0x6AAB: ('CALL', 'SINGLE_ARG_FRAME_B（call frame resolve; fstp dword [bp+di]; push far arg）'),  # stmt 33
    0x6AB5: ('CALL', 'DOUBLE_ARG_FRAME_B（call frame resolve; fstp qword [bp+di]; push far arg）'),  # stmt 1
    0x6D00: ('STORE', 'STORE_FIELD_WORD（pop far ptr; pop word 存入）'),  # stmt 28
    0x7210: ('LOAD', 'LOAD_DESC_DWORD_B（call desc resolve; push dword）'),  # stmt 9
    0x72DB: ('STORE', 'STORE_DESC_WORD_C（call desc resolve; pop word 存入）'),  # stmt 9
    0x7582: ('ARITH', 'LEN_FN（id9 helper=796C ret=continuation prefix=[5b 83 fb 01 74 f1 bf 94 75 d1 e3 2e ff a7 69 12 c2 00 46 46]）'),  # stmt 2
    0x75AE: ('ARITH', 'LTRIM_FN（id21 helper=793F ret=push_dword prefix=[]）'),  # stmt 1
})
VB3_SEMANTICS.update({
    0x079D: ('EXPR', 'LOAD_OBJ_FLAG（屬性 field 參照 load）'),  # stmt 5
    0x106D: ('COERCE', 'COERCE_TAG_GUESS（Variant tag dispatch identity 寬度未定）'),  # stmt 10
    0x1094: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad 5b 03 db 2e ff a7 78 10 ab 1c b8 6a 00 bf）'),  # stmt 2
    0x1A12: ('EXPR', 'DISPATCH_53_GUESS（id53 helper=793A ret=push_variant_double prefix=[]）'),  # stmt 1
    0x1A1E: ('EXPR', 'DISPATCH_52_GUESS（id52 helper=793A ret=push_variant_double prefix=[6a 01]）'),  # stmt 1
    0x1A71: ('EXPR', 'FOR_KIND_GUESS（cx=0x3c For 迴圈 kind 入口）'),  # stmt 17
    0x1A78: ('EXPR', 'DISPATCH_61_GUESS（id61 helper=793A ret=push_variant_double prefix=[]）'),  # stmt 2
    0x1A8F: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad 97 59 89 0b 58 89 43 02 5a 5b 1f 89 17 26）'),  # stmt 1
    0x1CC1: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad 97 8b 0b 8b 43 02 5b 1f 01 0f 70 e4 0b c9）'),  # stmt 1
    0x2124: ('EXPR', 'GRAPHICS_FRAME_GUESS（圖形/Print frame 設定）'),  # stmt 9
    0x2130: ('EXPR', 'GRAPHICS_FRAME_GUESS（kind 入口圖形 frame）'),  # stmt 8
    0x23DA: ('EXPR', 'FPU_CMP_GUESS（FPU 比較/入口）'),  # stmt 2
    0x23E3: ('EXPR', 'FPU_CMP_GUESS（FPU 比較/入口）'),  # stmt 2
    0x26C7: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 1
    0x27BE: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 16
    0x27C4: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 4
    0x2B5B: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 ff 37 26 ad ff e0 0b 08 b8 0b 1c b8 0b）'),  # stmt 10
    0x2DCC: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 1f 36 8e 1e fa 1c 9b dd 1f 36 8e 1e）'),  # stmt 2
    0x2DFB: ('EXPR', 'STR_REGISTER_GUESS（id31 helper=7958 ret=none prefix=[26 ad 93 8b 1f 36 8e 1e fa 1c 8b 0f e3 58 ff 77 02 51]）'),  # stmt 15
    0x2E68: ('EXPR', 'STR_REGISTER_GUESS（id31 helper=7958 ret=none prefix=[b8 0c 00 26 ad 93 8b 0f e3 51 ff 77 02 51]）'),  # stmt 3
    0x2E6B: ('EXPR', 'STR_REGISTER_GUESS（id31 helper=7958 ret=none prefix=[26 ad 93 8b 0f e3 51 ff 77 02 51]）'),  # stmt 1
    0x2F0D: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 9b d9 1f 90 9b 26 ad ff e0 0c 10 b8 0c）'),  # stmt 6
    0x2F48: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 8f 03 8f 43 02 26 ad ff e0 0c 14）'),  # stmt 3
    0x2F4B: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 8f 03 8f 43 02 26 ad ff e0 0c 14）'),  # stmt 4
    0x2F87: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 9b dd 1b 90 9b 26 ad ff e0 0c 1c）'),  # stmt 1
    0x2F8A: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 9b dd 1b 90 9b 26 ad ff e0 0c 1c）'),  # stmt 6
    0x2F9D: ('EXPR', 'STR_REGISTER_GUESS（id31 helper=7958 ret=none prefix=[26 ad 93 8b 1f 03 5e ea 36 ff 36 22 0e 53]）'),  # stmt 9
    0x303D: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 3f 8b 1b 8e 5b 02 58 50 32 e4 8b f8）'),  # stmt 3
    0x31CC: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 8b 0f e3 08 ff 77 02 51 26 ad ff e0 e8）'),  # stmt 1
    0x3264: ('EXPR', 'DESC_OP_GUESS（lods bx,desc 未匹配模板 head=26 ad 93 1e 53 ff 77 fe 26 ad ff e0 0b 1c b8 0b）'),  # stmt 3
    0x32B2: ('LOAD', 'LOAD_FIELD_STRING_GUESS（id18 helper=793F ret=push_dword prefix=[26 ad 93 8b 47 fe 8b 1f 03 dd 16 53 50]）'),  # stmt 10
    0x32EF: ('EXPR', 'DISPATCH_20_GUESS（id20 helper=7958 ret=none prefix=[26 ad 93 8b 47 fe 8b 1f 03 dd 16 53 50]）'),  # stmt 4
    0x344E: ('EXPR', 'INT_BINOP_GUESS（pop2 形狀 head=5b 59 83 ec 02 51 53 16 8b dc 83 c3 06 53 50 52）'),  # stmt 1
    0x3607: ('EXPR', 'DISPATCH_91_GUESS（id91 helper=7944 ret=push_word prefix=[]）'),  # stmt 5
    0x3613: ('EXPR', 'DISPATCH_95_GUESS（id95 helper=7944 ret=push_word prefix=[]）'),  # stmt 2
    0x3625: ('EXPR', 'LOF_FN_B（id94 helper=793F ret=push_dword prefix=[]）'),  # stmt 10
    0x368C: ('EXPR', 'FILE_INPUT_END（id114 helper=7958 ret=none prefix=[]）'),  # stmt 4
    0x3692: ('EXPR', 'FILE_INPUT_SETUP_GUESS（id81 helper=7958 ret=none prefix=[]）'),  # stmt 17
    0x3698: ('EXPR', 'FILE_INPUT_VAR_GUESS（id123 helper=7958 ret=none prefix=[]）'),  # stmt 3
    0x36B6: ('EXPR', 'FILE_INPUT_VAR_B_GUESS（id127 helper=7958 ret=none prefix=[33 c0 50 b8 82 00]）'),  # stmt 1
    0x36C8: ('EXPR', 'DISPATCH_139_GUESS（id139 helper=7958 ret=none prefix=[09 73 0f 83 c3 0a 83 3f 00 75 03 e8 6b 39]）'),  # stmt 1
    0x3702: ('EXPR', 'PRINT_FRAME_GUESS（push 0,0,cx,dx,bx,ax frame）'),  # stmt 7
    0x3749: ('EXPR', 'DISPATCH_128_GUESS（id128 helper=7958 ret=none prefix=[]）'),  # stmt 2
    0x375B: ('EXPR', 'FILE_PRINT_SETUP_GUESS（id79 helper=7958 ret=none prefix=[]）'),  # stmt 8
    0x3764: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad ff e0 02 00 03 00 04 00 05 00 06 00 07 00）'),  # stmt 1
    0x388A: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad 92 26 ad 50 52 26 ad ff e0 ed 00 26 ad 26）'),  # stmt 8
    0x388D: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad 92 26 ad 50 52 26 ad ff e0 ed 00 26 ad 26）'),  # stmt 2
    0x3A24: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad ff e0 d1 00 58 99 f7 d8 13 d2 52 26 ad ff）'),  # stmt 1
    0x3B42: ('EXPR', 'VARIANT_OP_GUESS（Variant 運算表入口（and/or/xor 族））'),  # stmt 1
    0x3B92: ('EXPR', 'DISPATCH_150_GUESS（id150 helper=7958 ret=none prefix=[9b d9 c9]）'),  # stmt 17
    0x3B9B: ('EXPR', 'DISPATCH_152_GUESS（id152 helper=7958 ret=none prefix=[]）'),  # stmt 6
    0x3BA1: ('EXPR', 'DISPATCH_144_GUESS（id144 helper=7958 ret=none prefix=[]）'),  # stmt 6
    0x3BA7: ('EXPR', 'DISPATCH_153_GUESS（id153 helper=7958 ret=none prefix=[]）'),  # stmt 1
    0x3BAD: ('EXPR', 'DISPATCH_143_GUESS（id143 helper=7958 ret=none prefix=[]）'),  # stmt 6
    0x3BB9: ('EXPR', 'DISPATCH_149_GUESS（id149 helper=7958 ret=none prefix=[9b d9 fa 90 9b 26 ad ff e0 c5 00]）'),  # stmt 9
    0x3BE8: ('EXPR', 'FPU_CMP_GUESS（fxch/fldz FPU 比較族）'),  # stmt 4
    0x3E11: ('EXPR', 'CASE_RANGE_INT（第十二輪 D）'),
    0x3E26: ('EXPR', 'CASE_RANGE_SINGLE（第十二輪 D）'),
    0x4276: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 3
    0x42B1: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 2
    0x4720: ('EXPR', 'VARIANT_NEG_B（pop tag 型別表一元運算）'),  # stmt 7
    0x4738: ('EXPR', 'VARIANT_INT_B（pop tag 型別表一元運算）'),  # stmt 10
    0x4A57: ('EXPR', 'CONTROL_REF_GUESS（operand 控制項索引物件參照解析）'),  # stmt 27
    0x4F69: ('EXPR', 'OBJECT_ASSIGN（vtable 0x10/0x14 物件指派/參照解析）'),  # stmt 27
    0x527D: ('EXPR', 'DISPATCH_62_GUESS（id62 helper=793F ret=push_dword prefix=[]）'),  # stmt 1
    0x5283: ('EXPR', 'DISPATCH_64_GUESS（id64 helper=793F ret=push_dword prefix=[]）'),  # stmt 1
    0x52AF: ('EXPR', 'RND_FN_GUESS（id39 helper=792B ret=fld_single prefix=[]）'),  # stmt 15
    0x52BA: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 1
    0x52D8: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 8
    0x52F4: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 58
    0x5308: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 6
    0x5314: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 19
    0x5340: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 14
    0x535D: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 1
    0x53FB: ('EXPR', 'DISPATCH_102_GUESS（id102 helper=7958 ret=none prefix=[]）'),  # stmt 10
    0x5401: ('EXPR', 'DISPATCH_105_GUESS（id105 helper=7958 ret=none prefix=[]）'),  # stmt 1
    0x6032: ('EXPR', 'RUNTIME_STMT_AL6C_GUESS（al 分派 runtime 敘述（Print/Cls 族））'),  # stmt 3
    0x608F: ('EXPR', 'RUNTIME_STMT_AL71_GUESS（al 分派 runtime 敘述（Print/Cls 族））'),  # stmt 1
    0x60A4: ('EXPR', 'PRINT_DISPATCH_GUESS（Print 分派表）'),  # stmt 1
    0x60DE: ('EXPR', 'PRINT_DISPATCH_GUESS（Print 分派表）'),  # stmt 9
    0x6104: ('EXPR', 'RUNTIME_STMT_AL78_GUESS（al 分派 runtime 敘述（Print/Cls 族））'),  # stmt 3
    0x610A: ('EXPR', 'RUNTIME_STMT_AL72_GUESS（al 分派 runtime 敘述（Print/Cls 族））'),  # stmt 37
    0x6132: ('EXPR', 'RUNTIME_STMT_AL74_GUESS（al 分派 runtime 敘述（Print/Cls 族））'),  # stmt 71
    0x6193: ('EXPR', 'PRINT_MODE_GUESS（id130 helper=796C ret=continuation prefix=[]）'),  # stmt 1
    0x67A8: ('EXPR', 'FAR_STUB_GUESS（call fixup + lcall 佔位 selector，身分未證）'),  # stmt 3
    0x70D5: ('LOAD', 'LOAD_FIELD_STRING_GUESS（id18 helper=793F ret=push_dword prefix=[26 ad 93 58 36 8e 1e fa 1c 03 47 06 50 ff 77 fe]）'),  # stmt 11
    0x70EE: ('EXPR', 'DISPATCH_20_GUESS（id20 helper=7958 ret=none prefix=[26 ad 93 58 36 8e 1e fa 1c 03 47 06 50 ff 77 fe]）'),  # stmt 2
    0x742E: ('EXPR', 'FAR_IMPORT_GUESS（push imm; lcall import（USER ordinal 未查證））'),  # stmt 21
    0x743A: ('EXPR', 'DOEVENTS_GUESS（id27 helper=7958 ret=none prefix=[]）'),  # stmt 10
    0x7440: ('EXPR', 'DISPATCH_28_GUESS（id28 helper=7958 ret=none prefix=[83 ec 08 8b dc 9b 36 dd 1f 90 9b]）'),  # stmt 6
    0x74C3: ('EXPR', 'ASC_FN_GUESS（id5 helper=7944 ret=push_word prefix=[]）'),  # stmt 15
    0x750A: ('EXPR', 'LOAD_OBJ_FLAG（屬性 field 參照 load）'),  # stmt 3
    0x7616: ('EXPR', 'DISPATCH_48_GUESS（id48 helper=793F ret=push_dword prefix=[83 ec 04 8b dc 9b 36 d9 1f 90 9b]）'),  # stmt 8
    0x769C: ('EXPR', 'DISPATCH_41_GUESS（id41 helper=793F ret=push_dword prefix=[]）'),  # stmt 2
    0x76A2: ('EXPR', 'VAL_FN_GUESS（id11 helper=7930 ret=fld_double prefix=[]）'),  # stmt 50
    0x775F: ('EXPR', 'COERCE_VARIANT_STRING_C（push 0,0; ax=0106 Format 族變體）'),  # stmt 16
    0x7E44: ('EXPR', 'LODS_OP_GUESS（lods operand 未匹配 head=26 ad 83 f8 ff 74 18 83 7e f6 00 74 05 89 46 f6）'),  # stmt 8
})
# 第十一輪 B 圖形/Print frame Tier A 改名（覆寫 A Tier B 標籤）：
# frame 開啟 handler 同構、Line/PSet closer operand flag、Print
# al=0x74 項目/al=0x72 換行、顏色設定 call 存 frame；Circle
# closer 身分證實但半徑 FPU 值未建模，維持 partial 不認增益。
VB2_LABELS.update({0x211B: 'GFX_FRAME_OPEN', 0x544B: 'PRINT_ITEM',
    0x5423: 'PRINT_NEWLINE', 0x26A5: 'LINE_CLOSER',
    0x27A2: 'PSET_CLOSER', 0x23BE: 'GFX_COLOR_SET',
    0x23C7: 'CIRCLE_CLOSER', 0x68C0: 'STR_FN'})
VB3_SEMANTICS.update({
    0x2137: ('CALL', 'GFX_FRAME_OPEN（圖形/Print frame 開啟）'),
    0x26C1: ('CALL', 'LINE_CLOSER（Line closer，operand B flag）'),
    0x27BE: ('CALL', 'PSET_CLOSER（PSet closer）'),
    0x23DA: ('CALL', 'GFX_COLOR_SET（顏色存 frame）'),
    0x23E3: ('CALL', 'CIRCLE_CLOSER（Circle closer，半徑未建模）'),
    0x6132: ('CALL', 'PRINT_ITEM（Print 項目 al=0x74）'),
    0x610A: ('CALL', 'PRINT_NEWLINE（Print 換行 al=0x72）'),
    0x760A: ('STRING', 'STR_FN（Str$，dispatch id45）')})
# 第十二輪 D：Case Range 其餘型別（handler 與 int/single 同尾 push bool；
# long/string/variant 語料出現 VB2 long 5/string 1，其餘 0 次未驗證）
VB2_LABELS.update({0x3CB1: 'CASE_RANGE_LONG',
                   0x3CD2: 'CASE_RANGE_VARIANT',
                   0x3CFF: 'CASE_RANGE_STRING'})
VB3_SEMANTICS.update({
    0x3E37: ('EXPR', 'CASE_RANGE_LONG（第十二輪 D，語料 0 次）'),
    0x3E58: ('EXPR', 'CASE_RANGE_VARIANT（第十二輪 D，語料 0 次）'),
    0x3E85: ('EXPR', 'CASE_RANGE_STRING（第十二輪 D，語料 0 次）')})
# --- 第十二輪盲測 A：通用 handler 覆蓋（work_v12/blind/report.md）---
# VB2：frame/Line 無 color 入口與已知入口共用本體；日期 kind 入口
# 共用 dispatch 本體（中性 DATE_PART 名）；id31 字串指派核心的
# desc/array 形；desc dword load/store 與 local Long 入口收斂本體。
VB2_LABELS.update({
    0x2114: 'GFX_FRAME_OPEN',          # cx=0，fallthrough 同 211B 本體
    0x26AB: 'LINE_CLOSER_NOCOLOR',     # 26A5 call color 後 fallthrough 本體
    0x1A2D: 'DATE_PART_54', 0x1A34: 'DATE_PART_55',
    0x1A42: 'DATE_PART_56', 0x1A3B: 'DATE_PART_57',
    0x1A49: 'DATE_PART_58', 0x1A50: 'DATE_PART_59',
    0x1A57: 'DATE_PART_60',
    0x0495: 'STORE_ARRAY_STRING',      # operand=[dim,desc]，dispatch id31
    0x2B4A: 'LOAD_DESC_DWORD', 0x2B4D: 'LOAD_DESC_DWORD',
    0x2CA5: 'LOAD_LOCAL_LONG_B',
    0x2E4C: 'STORE_DESC_STRING_B',     # id31 desc 形
    0x2EC6: 'STORE_DESC_DWORD',
    0x22CD: 'GRAPHICS_COORD_10_E',     # di=0x10 座標對槽
    0x230C: 'GRAPHICS_COORD_32_E',     # di=0x32 座標對槽
    0x28BE: 'PACK_RGB_GUESS',          # Tier B：三 byte clamp 組值推定
})
VB2_OVERRIDE.update({0x26AB: 2})       # Line B flag operand

# VB3：同上通用族；Err 載入/存入、Print dispatch 表項、coerce tag
# dispatch、Mid$ 兩引數、End Select cleanup、array/desc 存取、
# FreeFile/EOF dispatch 中性角色、型別轉換表 identity。
VB3_SEMANTICS.update({
    0x2130: ('CALL', 'GFX_FRAME_OPEN（cx=0 入口，同 2137 本體）'),
    0x26C7: ('CALL', 'LINE_CLOSER_NOCOLOR（Line 無 color，operand B flag）'),
    0x36DF: ('CALL', 'FILE_INPUT_VAR_ID102_GUESS（Input 變數 dispatch id102，Tier B）'),
    0x19CE: ('EXPR', 'LOAD_ERR（push ss:[0DD6]）'),
    0x19D7: ('STORE', 'STORE_ERR（pop 後存 ss:[0DD6]）'),
    0x7ED1: ('EXPR', 'ERROR_STRING_GUESS（Err 值轉字串推定，Tier B）'),
    0x60A4: ('CALL', 'PRINT_ITEM_VARIANT（Print dispatch 表，換行形）'),
    0x60DE: ('CALL', 'PRINT_ITEM_VARIANT_B（Print dispatch 表 al=0x70）'),
    0x6085: ('CALL', 'PRINT_ITEM_VARIANT_SEMI（Print dispatch 表，分號形）'),
    0x6104: ('CALL', 'PRINT_ITEM_STRING_SEMI（Print 字串 al=0x78，分號形）'),
    0x106D: ('COERCE', 'COERCE_DISPATCH_C（Variant tag dispatch 表 1257）'),
    0x1043: ('COERCE', 'COERCE_DISPATCH_D（Variant tag dispatch 表 10C0）'),
    0x148A: ('COERCE', 'COERCE_DISPATCH_TYPE7（型別轉換表 cx=7）'),
    0x1480: ('COERCE', 'COERCE_DISPATCH_TYPE_M1（型別轉換表 cx=-1）'),
    0x1A26: ('EXPR', 'DATE_PART_54（日期 kind36/dispatch id54）'),
    0x1A4E: ('EXPR', 'DATE_PART_55（日期 kind37/dispatch id55）'),
    0x1A5C: ('EXPR', 'DATE_PART_56（日期 kind38/dispatch id56）'),
    0x1A55: ('EXPR', 'DATE_PART_57（日期 kind39/dispatch id57）'),
    0x1A63: ('EXPR', 'DATE_PART_58（日期 kind3A/dispatch id58）'),
    0x1A6A: ('EXPR', 'DATE_PART_59（日期 kind3B/dispatch id59）'),
    0x1A71: ('EXPR', 'DATE_PART_60（日期 kind3C/dispatch id60）'),
    0x1A18: ('EXPR', 'DATE_CONVERT_ID52（dispatch id52 日期轉換角色）'),
    0x1A78: ('EXPR', 'DATE_NOW_ID61（dispatch id61 日期時間角色）'),
    0x3613: ('EXPR', 'FREEFILE_FN（dispatch id95 找空檔案槽）'),
    0x3607: ('EXPR', 'FILE_EOF_ID91（dispatch id91 檔案狀態角色）'),
    0x75B4: ('STRING', 'MID_FN_2ARG（Mid$ 兩引數，dispatch id10）'),
    0x0D73: ('BRANCH', 'END_SELECT_CLEANUP_G（Select 值清理表）'),
    0x0D76: ('BRANCH', 'END_SELECT_CLEANUP_H（Select 值清理本體）'),
    0x0495: ('STORE', 'STORE_ARRAY_STRING（operand=[dim,desc]，dispatch id31）'),
    0x2F9D: ('STORE', 'STORE_DESC_STRING_B（dispatch id31 desc 形）'),
    0x2DFB: ('STORE', 'STORE_DESC_STRING_B（dispatch id31 desc 形）'),
    0x2E6B: ('STORE', 'STORE_DESC_STRING_B（dispatch id31 desc 形）'),
    0x05F8: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc]）'),
    0x064A: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc]）'),
    0x0439: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc]）'),
    0x2F77: ('STORE', 'STORE_LOCAL_SINGLE_B（fstp dword [bp+di]）'),
    0x2D01: ('LOAD', 'LOAD_LOCAL_DOUBLE_B（fld qword [bp+di]）'),
    0x2D8C: ('STORE', 'STORE_GLOBAL_DWORD（pop dword 存全域描述子）'),
    0x2F8A: ('STORE', 'STORE_LOCAL_DOUBLE_B（fstp qword [bp+di]）'),
    0x2F0D: ('STORE', 'STORE_LOCAL_SINGLE_B（fstp dword [bp+di]）'),
    0x6BD2: ('LOAD', 'LOAD_FIELD_WORD（field word 載入）'),
    0x2BA0: ('LOAD', 'LOAD_DESC_DOUBLE（desc Double 載入）'),
    0x2BA3: ('LOAD', 'LOAD_DESC_DOUBLE_B（lods desc; fld qword [desc]，v24A）'),
    0x2AE6: ('LOAD', 'LOAD_DESC_DOUBLE_B（fld qword [[desc]]，v24A）'),
    0x6C35: ('LOAD', 'LOAD_FIELD_SINGLE_B（pop base; fld [base+欄位]，v24A）'),
    0x6D60: ('STORE', 'STORE_FIELD_SINGLE_B（pop base; fstp [base+欄位]，v24A）'),
    0x003F: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x00A1: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x0175: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x0235: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x015E: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x0751: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x28DA: ('EXPR', 'PACK_RGB_GUESS（三 byte clamp 組值推定，Tier B）'),
    # 以下僅把 unknown 分類為 explicit Tier B，不計 restored：
    0x5277: ('EXPR', 'DISPATCH_68_GUESS（dispatch id68，Tier B）'),
    0x53E3: ('EXPR', 'DISPATCH_89_GUESS（dispatch id89，Tier B）'),
    0x53F3: ('EXPR', 'DISPATCH_90_GUESS（dispatch id90，Tier B）'),
    0x09C2: ('EXPR', 'DISPATCH_4_GUESS（dispatch id4，Tier B）'),
    0x3C86: ('EXPR', 'DISPATCH_155_GUESS（dispatch id155，Tier B）'),
    0x0F97: ('EXPR', 'DISPATCH_71_GUESS（dispatch id71，Tier B）'),
    0x0FCA: ('EXPR', 'DISPATCH_72_GUESS（dispatch id72，Tier B）'),
    0x1156: ('EXPR', 'DISPATCH_73_GUESS（dispatch id73，Tier B）'),
})
VB3_OVERRIDE.update({0x26C7: 2, 0x36DF: 2})
# --- 第十三輪盲測 B：通用 handler 覆蓋（work_v13/blind/report.md）---
# VB2：vtable offset 8=GET / 0xC=SET（49F7/4A68/4B26）；Variant And/Or
# dword 運算本體；desc 字串 far ptr 載入；Long 比較；body-known 入口；
# dispatch id41/68/77/83/85/86/95 thunk 身分（見 report 證據鏈）；
# field 字串 load/store（dispatch id18/20 thunk 複製/補空白證實）。
VB2_LABELS.update({
    0x4B26: 'SET_PROP_IDX_D',       # inc si x2 跳 dim、lods desc、vtable+0xC
    0x4A68: 'SET_PROP_DESC_B',      # lods desc、vtable+0xC（同 4B26 本體尾）
    0x49F7: 'GET_PROP_DESC_C',      # lods desc、結果緩衝、vtable+8
    0x4163: 'VARIANT_AND',          # and dword [sp] 本體
    0x4178: 'VARIANT_OR_B',         # or dword [sp] 本體（入口變體）
    0x31B0: 'LOAD_DESC_STRING_FAR', # ax=0xB、lods desc、push [desc+2],[desc]
    0x39B0: 'LONG_GE_CMP',          # call Long 比較、jae 推 -1 否則 0
    0x2F2C: 'STORE_LOCAL_DWORD_DESC',  # ax=0xC 入口收斂 2F2F 本體
    0x322F: 'LOAD_DESC_FARREF_B',   # ax=0xB 入口收斂 3232 本體
    0x326C: 'LOAD_FIELD_STRING_GUESS',  # ax=0xB 入口收斂 326F（Tier B 維持）
    0x2302: 'GRAPHICS_COORD_32_F',  # di=0x32 座標對槽（同 230C 族）
    0x6399: 'LOAD_FIELD_STRING',    # dispatch id18 field 字串複製
    0x63B2: 'STORE_FIELD_STRING',   # dispatch id20 field 字串存入補空白
    0x637C: 'LOAD_FIELD_DWORD_B',   # pop base far ptr、push field dword（Declare 引數語境）
    0x6952: 'UCASE_FN',             # dispatch id41 AnsiUpper/Lower 族（見 report）
    0x348D: 'FREEFILE_FN',          # dispatch id95 找空檔案槽（同 VB3 3613）
    0x507B: 'CHDIR_STMT',           # dispatch id77 DOS ah=3B ChDir
    0x50CC: 'DIR_FN',               # dispatch id86 Dir$（DTA/find-next 本體）
    0x50C6: 'DIR_FN_B',             # dispatch id85 Dir$ 變體（al=1 入口）
    0x5087: 'CURDIR_FN',            # dispatch id83 磁碟機字母解析、回字串（CurDir$）
    0x4FAD: 'COMMAND_FN',           # dispatch id68 命令列字串複製
    0x350C: 'FILE_INPUT_SETUP',     # dispatch id81 Input # 設定
    0x3530: 'FILE_INPUT_VAR_B',     # dispatch id127 Input 變數
    0x357C: 'PRINT_FRAME_B',        # Print # frame（push 0,0,cx,dx,bx,ax）
})
VB2_OVERRIDE.update({0x357C: 2})

# VB3：SET 索引屬性（4CFD vtable+0xC，與 GET 4D51 offset 8 對照）；
# TextWidth/TextHeight（296C/28FF，尾端 inc si x2 = operand 2 bytes，
# 消除假 token 4000/0000）；control ref（4A57/4C02，dx=1 call 49EE
# pop 物件 far ptr、vtable+0 結果）；Long Or；Beep（push 0 +
# USER.104 MessageBeep 重定位證實）；1094 coerce tag 表 identity；
# Input #/Print # 設定；dispatch id41/68/77/83/85/86/150 thunk 身分；
# prop ref 入口（4CD5）；id31 desc 字串指派另一入口（3139）。
VB3_SEMANTICS.update({
    0x4CFD: ('STORE', 'SET_PROP_IDX_D（lods dim/desc、vtable+0xC）'),
    0x296C: ('EXPR', 'TEXT_WIDTH_FN（字串逐行量寬、operand 2）'),
    0x28FF: ('EXPR', 'TEXT_HEIGHT_FN（字串行數乘高、operand 2）'),
    0x4A57: ('EXPR', 'CONTROL_REF（dx=1、operand 控制項索引）'),
    0x4C02: ('EXPR', 'CONTROL_REF_B（dx=1 入口變體、operand 控制項索引）'),
    0x3AC6: ('EXPR', 'LONG_OR（or dword [sp] 本體）'),
    0x742E: ('CALL', 'BEEP_STMT（push 0、USER.104 MessageBeep）'),
    0x1094: ('COERCE', 'COERCE_DISPATCH_E（lods 型別碼、tag 表 1078 identity）'),
    0x3692: ('CALL', 'FILE_INPUT_SETUP（dispatch id81 Input # 設定）'),
    0x36DF: ('CALL', 'FILE_INPUT_VAR（dispatch id102 Input 變數）'),
    0x375B: ('CALL', 'FILE_PRINT_SETUP（dispatch id79 Print # 設定）'),
    0x3702: ('CALL', 'PRINT_FRAME_B（Print frame、operand 2）'),
    0x769C: ('EXPR', 'UCASE_FN（dispatch id41 AnsiUpper/Lower 族）'),
    0x5277: ('EXPR', 'COMMAND_FN（dispatch id68 命令列字串）'),
    0x537B: ('CALL', 'CHDIR_STMT（dispatch id77 DOS ah=3B）'),
    0x5387: ('EXPR', 'CURDIR_FN（dispatch id83 磁碟機字母、回字串）'),
    0x3B92: ('EXPR', 'LOG_FN（dispatch id150 fyl2x 本體）'),
    0x4CD5: ('EXPR', 'LOAD_PROP_REF_B（lods dim/desc、屬性參照）'),
    0x3139: ('STORE', 'STORE_DESC_STRING_C（dispatch id31 desc 形）'),
    0x31EE: ('EXPR', 'LOAD_LOCAL_ADDR_C（ax 型別入口收斂 3200 本體）'),
    0x6BF1: ('EXPR', 'LOAD_FIELD_DWORD_B（pop far ptr、push [bx+2],[bx]）'),
})
VB3_OVERRIDE.update({0x296C: 2, 0x28FF: 2, 0x4C02: 2, 0x3702: 2})
# kind-marker 群組（work_v10/structure/kind_groups.py）：token 值編碼
# 敘述 kind。While/DoWhile 假跳 exit、Wend/Loop 向後跳、LoopCond
# 尾條件真跳回頭（kind46/48/4c 對應 While/Until 未定案，明標推定）、
# DoMark/EndMark identity。oplen 全 2（EndMark/DoMark 依群組 operand）。
_VB23_KIND_GROUPS = [
    (3, [(0x346C,0x4B),(0x346F,0x31),(0x3472,0x36),(0x3475,0x45),(0x3478,0x49)],
     0x347B), (3, [(0x3487,0x4B),(0x348A,0x31),(0x348D,0x36),(0x3490,0x45),
     (0x3493,0x49)], 0x3496),
    (3, [(0x34A8,0x4B),(0x34AB,0x31),(0x34AE,0x36),(0x34B1,0x45)], 0x34B7),
    (3, [(0x34D6,0x4B),(0x34D9,0x31),(0x34DC,0x36),(0x34DF,0x45),(0x34E2,0x49)],
     0x34E5),
    (3, [(0x34F4,0x4B),(0x34F7,0x31),(0x34FA,0x36),(0x3500,0x45)], None),
    (3, [(0x350F,0x4C),(0x3512,0x48),(0x3515,0x46)], 0x3518),
    (3, [(0x3577,0x4C),(0x357A,0x48),(0x357D,0x46)], 0x3580),
    (3, [(0x358B,0x4C),(0x358E,0x48),(0x3591,0x46)], 0x3594),
    (3, [(0x359F,0x4C),(0x35A2,0x48),(0x35A5,0x46)], 0x35A8),
    (3, [(0x35B8,0x4C),(0x35BB,0x48),(0x35BE,0x46)], 0x35C1),
    (3, [(0x35E9,0x38),(0x35EC,0x35)], 0x35EF),
    (3, [(0x35F5,0x4A),(0x35F8,0x33),(0x35FB,0x32)], 0x35FE),
    (2, [(0x3301,0x4B),(0x3304,0x31),(0x3307,0x36),(0x330A,0x45),(0x330D,0x49)],
     0x3310), (2, [(0x3322,0x4B),(0x3325,0x31),(0x3328,0x36),(0x332B,0x45)],
     None),
    (2, [(0x336E,0x4B),(0x3371,0x31),(0x3374,0x36),(0x3377,0x49),(0x337A,0x45)],
     0x337D),
    (2, [(0x3389,0x4C),(0x338C,0x48),(0x338F,0x46)], 0x3392),
    (2, [(0x33F1,0x4C),(0x33F4,0x48),(0x33F7,0x46)], 0x33FA),
    (2, [(0x3405,0x4C),(0x3408,0x48),(0x340B,0x46)], 0x340E),
    (2, [(0x3419,0x4C),(0x341C,0x48),(0x341F,0x46)], 0x3422),
    (2, [(0x3432,0x4C),(0x3435,0x48),(0x3438,0x46)], 0x343B),
    (2, [(0x3460,0x2F),(0x3466,0x35)], 0x3469),
    (2, [(0x346F,0x4A),(0x3472,0x33),(0x3475,0x32)], 0x3478),
]
_VB23_KIND_MN = {0x4B: 'WHILE_HEAD', 0x36: 'DO_WHILE_HEAD',
                 0x45: 'IF_FALSE_KIND', 0x49: 'IF_FALSE_KIND_ELSEIF',
                 0x31: 'IF_FALSE_COND31', 0x4C: 'LOOP_COND_4C',
                 0x48: 'LOOP_COND_48', 0x46: 'LOOP_COND_46',
                 0x4A: 'WEND_BRANCH', 0x33: 'LOOP_BRANCH',
                 0x32: 'BRANCH_KIND32', 0x38: 'DO_MARK',
                 0x35: 'END_MARK_KIND', 0x2F: 'MARK_2F'}
for _ver, _entries, _code in _VB23_KIND_GROUPS:
    for _tok, _kind in _entries:
        _mn = _VB23_KIND_MN[_kind]
        if _ver == 2:
            VB2_LABELS.setdefault(_tok, _mn)
            if _kind not in (0x2F, 0x38, 0x35):
                VB2_OVERRIDE.setdefault(_tok, 2)
        else:
            VB3_SEMANTICS.setdefault(
                _tok, ('BRANCH', f'{_mn}（kind {_kind:#x}）'))
            if _kind not in (0x2F, 0x38, 0x35):
                VB3_OVERRIDE.setdefault(_tok, 2)
# operand 長度修正（第十輪）：VB3 0D57 Select 字串 dispatch 應 4、
# 1DA2/1F41 BRANCH_ABS 應 2、dual 0D39 應 4、dup 0D09 應 2；
# VB2 1A64 For Setup Int 6->4、dual 0D39/0D43/0D57 應 4、
# Next Variant/Exit 應 4、For Variant code 應 4。
# 第十一輪 D 盲測定位：VB3 0CC8 DUP_SELECT（handler 與 VB2 同構，
# CALMAST 失步根因）、0D2F IF_BRANCH2 Variant Select dual
# （pop cx/jcxz dup）、440D Variant = 測試（cx=3c1a 分派）
VB3_SEMANTICS.update({
    0x0CC8: ('BRANCH', 'DUP_SELECT（Select 值 dup，依型別）'),
    0x0D2F: ('BRANCH', 'IF_BRANCH2（Select 雙目標 dispatch，Variant）'),
    0x440D: ('COERCE', 'VARIANT_EQ_CMP_B（Variant = 測試）')})
# 第十二輪 B：Tier B 身分證據升級（NE FARADDR chain 目標 +
# 目標函式反組譯 + 樣本語境，證據見 work_v12/tierb_graphics/report.md）
VB2_LABELS.update({
    0x501E: 'MSGBOX_STMT', 0x502A: 'MSGBOX_FN', 0x5002: 'INPUTBOX_FN',
    0x4FF0: 'SHELL_FN', 0x5036: 'TIMER_FN', 0x5051: 'DOEVENTS_STMT',
    0x505D: 'SENDKEYS_STMT', 0x5045: 'APPACTIVATE_GUESS',
    0x0DFA: 'LOAD_PICTURE_FN', 0x5AA8: 'FPU_SAVE', 0x29F1: 'QBCOLOR_FN',
    0x6958: 'VAL_FN', 0x2108: 'GFX_FRAME_FILE',
    0x22CD: 'GRAPHICS_COORD_10_E', 0x22DA: 'GRAPHICS_COORD_10_F'})
VB3_SEMANTICS.update({
    0x52F4: ('RUNTIME', 'MSGBOX_STMT（kind 126，seg49:0000）'),
    0x5308: ('RUNTIME', 'MSGBOX_FN（kind 127，seg49:0000）'),
    0x52D8: ('RUNTIME', 'INPUTBOX_FN（kind 124，seg49:0244）'),
    0x52BA: ('RUNTIME', 'SHELL_FN（kind 121，seg51:030A）'),
    0x5314: ('RUNTIME', 'TIMER_FN（kind 128，seg49:12D8）'),
    0x5340: ('RUNTIME', 'DOEVENTS_STMT（kind 129，seg49:1294）'),
    0x535D: ('RUNTIME', 'SENDKEYS_STMT（kind 122，seg49:06CC）'),
    0x5334: ('RUNTIME', 'APPACTIVATE_GUESS（kind 123，推定 Tier B）'),
    0x67A8: ('RUNTIME', 'FPU_SAVE（FPU 堆疊保存前綴，WIN87EM.1）'),
    0x2A0D: ('RUNTIME', 'QBCOLOR_FN（pop 0-15，cs 表格 Long）'),
    0x76A2: ('RUNTIME', 'VAL_FN（dispatch id11，寬鬆解析）'),
    0x2124: ('RUNTIME', 'GFX_FRAME_FILE（隱含檔案/Print frame）'),
    0x2130: ('RUNTIME', 'GFX_FRAME_OPEN（cx=0 變體）'),
    0x26C7: ('RUNTIME', 'LINE_CLOSER_NOCOLOR（省略顏色）'),
    0x27C4: ('RUNTIME', 'PSET_CLOSER_NOCOLOR（省略顏色）'),
    0x4276: ('RUNTIME', 'VARIANT_IDIV_LONG（Variant Long 商）'),
    0x42B1: ('RUNTIME', 'VARIANT_MOD_LONG（Variant Long 餘）'),
    0x3764: ('RUNTIME', 'TYPE_DESC_65（型別標記前綴 ax=65）')})
VB3_OVERRIDE.update({0x26C7: 2})  # Line 無色本體 lods B/BF 旗標
# 第十二輪 BV2：LODS/DESC 定案子集（handler 反組譯證實堆疊效果）
VB2_LABELS.update({
    0x3704: 'PUSH_LONG_CONST', 0x3707: 'PUSH_LONG_CONST',
    0x31A6: 'LOAD_DESC_ADDR', 0x3194: 'LOAD_DESC_ADDR',
    0x1A75: 'FOR_LONG_SETUP', 0x1CA4: 'NEXT_LONG', 0x1CA7: 'NEXT_LONG',
    0x1CEE: 'NEXT_LONG', 0x389E: 'MARK_B6', 0x6D9C: 'ERR_HANDLER_MARK',
    0x2BF1: 'LOAD_LOCAL_FAR_DWORD', 0x2CD1: 'LOAD_LOCAL_SINGLE_DESC',
    0x2CD4: 'LOAD_LOCAL_SINGLE_DESC', 0x2F2F: 'STORE_LOCAL_DWORD_DESC'})
VB3_SEMANTICS.update({
    0x388A: ('RUNTIME', 'PUSH_LONG_CONST（operand 字對）'),
    0x388D: ('RUNTIME', 'PUSH_LONG_CONST（operand 字對）'),
    0x1A8F: ('RUNTIME', 'FOR_LONG_SETUP（For Long 設定）'),
    0x1CC1: ('RUNTIME', 'NEXT_LONG（Next Long）'),
    0x3A24: ('RUNTIME', 'MARK_B6（kind b6 前綴）'),
    0x7E44: ('RUNTIME', 'ERR_HANDLER_MARK（錯誤處理標記）'),
    0x2B5B: ('RUNTIME', 'LOAD_DESC_WORD（push [desc]）'),
    0x2DCC: ('RUNTIME', 'STORE_DESC_DOUBLE（fstpl [desc ptr]）'),
    0x2F0D: ('RUNTIME', 'STORE_DESC_SINGLE（fstps [desc]）'),
    0x2F48: ('RUNTIME', 'STORE_LOCAL_DWORD_DESC（pop2 [bp+di]）'),
    0x2F4B: ('RUNTIME', 'STORE_LOCAL_DWORD_DESC（pop2 [bp+di]）'),
    0x2F87: ('RUNTIME', 'STORE_LOCAL_DOUBLE_DESC（fstpl [bp+di]）'),
    0x2F8A: ('RUNTIME', 'STORE_LOCAL_DOUBLE_DESC（fstpl [bp+di]）'),
    0x303D: ('RUNTIME', 'STORE_VARIANT_DESC（Variant 存描述子）'),
    0x31CC: ('RUNTIME', 'LOAD_DESC_STRING（push [desc+2],[desc]）'),
    0x3264: ('RUNTIME', 'LOAD_DESC_VARIANT_REF（push ds,desc,type）')})
VB3_OVERRIDE.update({0x0CC8: 2, 0x0CFF: 2, 0x1CC1: 4, 0x7582: 2,
                     0x0D2F: 4, 0x0D57: 4, 0x1DA2: 2, 0x1F41: 2, 0x0D39: 4,
                     0x0D09: 2, 0x1E0B: 4, 0x1B37: 4, 0x1B3E: 4,
                     0x1C87: 4, 0x1D9F: 2, 0x387A: 8, 0x065B: 4,
                     0x018A: 4, 0x0572: 4, 0x0055: 4, 0x019E: 4,
                     0x025E: 4, 0x00B7: 4, 0x0729: 4})
VB2_OVERRIDE.update({0x1A64: 4, 0x0D39: 4, 0x0D43: 4, 0x0D57: 4,
                     0x0CC8: 2, 0x0CFF: 2, 0x1B24: 4, 0x1DEE: 4,
                     0x1DF1: 4, 0x1C6D: 4, 0x1D85: 2, 0x1D88: 2,
                     0x0425: 4, 0x0481: 4, 0x0129: 4, 0x01E9: 4,
                     0x4C13: 4, 0x00B7: 4, 0x0439: 4, 0x013D: 4,
                     0x0572: 4, 0x003F: 4, 0x00A1: 4, 0x04AC: 4,
                     0x050F: 4, 0x4CF0: 4, 0x4CD2: 4, 0x4D06: 4})

# 第二十輪盲測（work_v20/d_blind）：desync 根因 token operand
# 長度 override。VB3 686D/6877/6895 為 ARG_FRAME_B 家族變體
# （handler mov dx,imm/mov cx,n/jmp 共通段，同 6845 型態，
# operand 4）；6926/692D 同族 mov cx,n 型態 operand 2
# （HebrewCalendar desync 8->0）；1CBE/1AA6 handler 尾
# mov si,es:[si] 消費分支目標字，模擬器未計（WordsearchMania/
# Notebook23 desync 1->0，1AA6 長度 2/4 皆重同步，採分支
# 目標判讀 4，明標未證）。語意身分未定案者標 GUESS Tier B，
# 不計 restored。VB2 28E3 operand 恆 4000、長度 2
# （WealthPartner/PrintVB desync 3->0），語意未解不命名。
VB3_OVERRIDE.update({0x686D: 4, 0x6877: 4, 0x6895: 4,
                     0x6926: 2, 0x692D: 2, 0x1CBE: 4, 0x1AA6: 4})
VB3_SEMANTICS.update({
    0x686D: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6877: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6895: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6926: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x692D: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x1CBE: ('LOOP', 'LOOP_NEXT_BRANCH_GUESS（迴圈比較+分支目標推定 Tier B）'),
    0x1AA6: ('STORE', 'STORE_LOCAL_VARIANT_BRANCH_GUESS（Variant 存本機+分支目標推定 Tier B）')})
VB2_OVERRIDE.update({0x28E3: 2})

# 第二十二輪盲測（work_v22/c_blind）：desync 根因 token
# operand 長度 override。VB3 0x1A8F FOR_LONG_SETUP handler
# lodsw 後尾 mov si,es:[si] 消費分支目標字，模擬器未計
# （同 v20 0x1CBE 型態，Spades27/GradeBook302 desync 3->0）；
# 0x6881 為 v20 未觀察之 ARG_FRAME_B 家族成員（mov dx,68ac/
# mov cx,5/jmp 684b 通通段，同 6845，operand 4）；0x6934
# mov cx,5/jmp 家族（同 6926，operand 2，長度 4 亦重同步，
# 採家族判讀 2，明標未證）。VB2 0x0CBD handler lodsw 後
# xchg si,ax+dispatch，operand 4 重同步（GroceryManager202
# desync 1->0），第二字語意未解。語意身分未定案者標
# GUESS Tier B，不計 restored。
VB3_OVERRIDE.update({0x1A8F: 4, 0x6881: 4, 0x6934: 2})
VB3_SEMANTICS.update({
    0x6881: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6934: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）')})
VB2_OVERRIDE.update({0x0CBD: 4})

# VB2 BOS 家族區（handler 區段分類，推定）與型別標記 token
# 第十三輪 D A：Tier B 身分定案（handler/thunk 反組譯+語境，見
# work_v13/tierb/report.md）。AppActivate occ0、GetAttr/SetAttr/
# Erase/Str 型別形/Currency 加 occ0（20 支），堆疊模型未經樣本驗證。
VB2_LABELS.update({
    0x5045: 'APPACTIVATE_STMT',   # FindWindow(NULL,title)+SetActiveWindow
    0x28BE: 'RGB_FN',             # 三 byte clamp，blue<<16|green<<8|red
    0x50E3: 'DIR_FN',             # dispatch id89，DOS AH=4E FindFirst
    0x4FAD: 'COMMAND_FN',         # dispatch id68，runtime 全域字串複製
    0x6952: 'UCASE_FN',           # dispatch id41，USER.437 AnsiUpper
    0x3AF0: 'FCMP_LT',            # 非 dispatch：fcompp+jb（同 VB3 3C76）
    0x0F2E: 'PRECISION_SINGLE',   # fldcw 精度捨入（同 VB3 0F2E）
})
VB3_SEMANTICS.update({
    0x5334: ('RUNTIME', 'APPACTIVATE_STMT（kind123 FindWindow+啟用）'),
    0x28DA: ('EXPR', 'RGB_FN（三 byte clamp 組 Long 色值）'),
    0x53E3: ('EXPR', 'DIR_FN（dispatch id89 FindFirst）'),
    0x5277: ('EXPR', 'COMMAND_FN（dispatch id68 全域字串複製）'),
    0x769C: ('EXPR', 'UCASE_FN（dispatch id41 AnsiUpper）'),
    0x53EB: ('EXPR', 'GETATTR_FN（dispatch id90 mode0 AH=43 取屬性）'),
    0x53F3: ('EXPR', 'SETATTR_STMT（dispatch id90 mode1 AH=43 設屬性）'),
    0x09C2: ('EXPR', 'ERASE_ARRAY_DESC（dispatch id4 陣列描述子釋放，中性名）'),
    0x3C86: ('EXPR', 'CURRENCY_ADD_ID155（dispatch id155 64-bit 加，中性名）'),
    0x0F97: ('EXPR', 'STR_SINGLE_FN（dispatch id71 Single 轉字串）'),
    0x0FCA: ('EXPR', 'STR_DOUBLE_FN（dispatch id72 Double 轉字串）'),
    0x1156: ('EXPR', 'PUSH_TYPE_8006（Currency 型別標記 push 8006）'),
    0x1162: ('EXPR', 'STR_CURRENCY_FN（dispatch id73 Currency 轉字串）'),
})
# 第十三輪 D B：coerce 分派 E（pop Variant tag、表跳轉轉換，
# 同既有 COERCE_DISPATCH 族 identity 模型；operand 疑暫存框位元組數，
# 推定明標、不呈現目標型別）。
VB2_LABELS.update({0x10A6: 'COERCE_DISPATCH_E'})
VB3_SEMANTICS.update({
    0x1094: ('COERCE', 'COERCE_DISPATCH_E（Variant tag dispatch 表 1078）')})
# 第十三輪 D C：record/欄位存取（handler 反組譯，見 report.md）。
# 欄位名 field_xxxx 為身分名（operand 偏移），非原欄位名。
VB2_LABELS.update({
    0x5F6C: 'LOAD_FIELD_VARIANT',    # base+desc 欄位 Variant 載入
    0x6078: 'STORE_FIELD_VARIANT',   # Variant 存入欄位（舊值清理）
    0x62A3: 'STORE_FIELD_STRING',    # dispatch id31 字串存入欄位
    0x2F10: 'STORE_RECORD_DESC',     # UDT/record 複製指派（desc 形）
    0x2DCA: 'STORE_RECORD_DESC',     # 同上（另一入口）
    0x6587: 'LOAD_RECORD_REF',       # record 陣列參照解析（operand=維度）
    0x0132: 'LOAD_RECORD_ELEM_REF',  # record 元素 far 參照解參照
})
# 第十三輪 D D：VB3 3844 handler=mov ax,0FFFFh;push ax（PUSH_-1），
# 原標 LOAD_ARRAY_ELEM_ADDR_B 誤標致 desc_????(0) 污染 MsgBox 引數。
VB3_SEMANTICS.update({
    0x3844: ('EXPR', 'PUSH_-1（mov ax,-1; push ax）')})
# 第十三輪 D E：VB2 0CF8 fld st(0) Select 值 dup（operand=首測試
# 標籤），同 VB3 DUP_SELECT 模型。
VB2_LABELS.update({0x0CF8: 'DUP_SELECT'})
# 第十三輪 D F2：BOS 入口變體非切分 identity 版（handler 無堆疊
# 效果、事件計數遞減；中運算式出現，切分造 bare 片段）。
VB3_SEMANTICS.update({
    0x48CE: ('BRANCH', 'STMT_ENTRY_VAR（BOS 入口變體 identity）'),
    0x48D1: ('BRANCH', 'STMT_ENTRY_VAR（BOS 入口變體 identity）'),
    0x48D4: ('BRANCH', 'STMT_ENTRY_VAR（BOS 入口變體 identity）'),
    0x48E4: ('BRANCH', 'STMT_ENTRY_VAR（BOS 入口變體 identity）'),
    0x48EA: ('BRANCH', 'STMT_ENTRY_VAR（BOS 入口變體 identity）')})
# 第十九輪 B：bare/unknown/Tier B 再攻（handler/thunk 反組譯證據，
# 見 work_v19/report_b.md）。EXPR_MARK（VB3 49CE/VB2 4824）handler
# 純 NEXT、無事件計數遞減，語境恆在運算式中段，非敘述邊界；
# 舊切分造 bare 片段（主31 bare 301 主因）。Resume Next di=sp、
# Resume di=0（清 [bp-10] 錯誤處理+Err 全域、跳回保存 si）；
# Error$ 目前形 di=Err 全域 cx=1、Error$(n) 形 pop di cx=0，
# 同收斂字串本體。Mid$ 指派 dispatch id139/138：堆疊序
# start,length,source,target_ref。ARG_FRAME_STORE 變體 call
# 6B53 算框槽、依 tag 表存入，identity。FCMP_GE/LE fxch+fcompp
# +jae/ja。4958 僅 dec 事件計數（冒號/敘述入口 identity）。
VB2_LABELS.update({
    0x6DB5: 'RESUME_NEXT_STMT', 0x6DBB: 'RESUME_STMT',
    0x6E1D: 'ERROR_STR_CURRENT_FN', 0x6E29: 'ERROR_STR_FN',
    0x69E7: 'MID_ASSIGN_STMT',
    0x6A6E: 'VARIANT_CONCAT',  # v24A: handler 同 VB3 77B8（pop tag/dispatch di=8）
})
VB3_SEMANTICS.update({
    0x49CE: ('MARK', 'EXPR_MARK（handler 純 NEXT，運算式中段標記）'),
    0x4958: ('MARK', 'STMT_ENTRY_VAR（僅 dec 事件計數，identity）'),
    0x49A3: ('MARK', 'EXPR_MARK_OP（mov 鏈跳 2 operand word，identity）'),
    0x49A6: ('MARK', 'EXPR_MARK_OP（mov 鏈跳 2 operand word，identity）'),
    0x7E5D: ('RUNTIME', 'RESUME_NEXT_STMT（di=sp 清錯誤狀態跳回）'),
    0x7E63: ('RUNTIME', 'RESUME_STMT（di=0 清錯誤狀態跳回）'),
    0x7EC5: ('EXPR', 'ERROR_STR_CURRENT_FN（di=Err 全域，Error$）'),
    0x7ED1: ('EXPR', 'ERROR_STR_FN（pop di，Error$(n)）'),
    0x7737: ('RUNTIME', 'MID_ASSIGN_STMT（dispatch id139 Mid$ 指派）'),
    0x6A02: ('CALL', 'ARG_FRAME_STORE_B（框槽依 tag 存入 identity）'),
    0x699D: ('CALL', 'ARG_FRAME_STORE_C（框槽依 tag 存入 identity）'),
    0x3C50: ('ARITH', 'FCMP_GE（Single 比較 >=，fcompp+jae）'),
    0x3C63: ('ARITH', 'FCMP_LE（Single 比較 <=，fcompp+ja）'),
    0x0F7B: ('COERCE', 'SINGLE_TO_LONG_FPU（fistpl 堆疊槽）'),
    0x0EC5: ('COERCE', 'LONG_TO_INT_CHECK（cwd 高字檢查 push 低字）'),
    0x42D1: ('COERCE', 'VARIANT_NOT（pop/push tag 後 not dword）'),
    0x0CF8: ('BRANCH', 'DUP_SELECT（fld st(0) Select Single dup）'),
    0x0816: ('MARK', 'MARK_ARRAY_DEREF（陣列元素型別解參照 identity）'),
    0x393E: ('EXPR', 'LONG_OP_393E_GUESS（far call 長整數運算，Tier B）'),
    0x7570: ('EXPR', 'VARIANT_LOAD_7570_GUESS（lods operand，Tier B）'),
})
VB2_LABELS.update({
    0x67C0: 'INSTR_FN', 0x67EB: 'INSTR_FN_3ARG',
    0x6787: 'ASC_FN', 0x4FE5: 'TIMER_FN',
    0x66FE: 'RANDOMIZE_STMT', 0x6704: 'RANDOMIZE_SEED_STMT',
})
VB3_SEMANTICS.update({
    0x750A: ('EXPR', 'INSTR_FN（InStr 二引數，thunk id13 字串搜尋）'),
    0x7536: ('EXPR', 'INSTR_FN_3ARG（InStr 三引數 start 形）'),
    0x74C3: ('EXPR', 'ASC_FN（dispatch id5 首 byte）'),
    0x52AF: ('EXPR', 'TIMER_FN（dispatch id39 時間 Single 秒數）'),
    0x743A: ('RUNTIME', 'RANDOMIZE_STMT（dispatch id27 Timer 種子）'),
    0x7440: ('RUNTIME', 'RANDOMIZE_SEED_STMT（dispatch id28 引數種子）'),
})
VB2_LABELS.update({
    0x3998: 'LONG_LT_CMP', 0x39BC: 'LONG_GT_CMP',
    0x39CB: 'LONG_EQ_CMP', 0x39DB: 'LONG_NE_CMP',
    0x3C55: 'STR_GT_CMP', 0x3C5E: 'STR_LT_CMP',
    0x3FC6: 'VARIANT_MUL',
})
# 第二十輪 A：全 92 支 unknown/family 長尾逐類攻（handler/thunk/
# kind 入口/陣列尾形/desc 尾形/dispatch 定案證據；Tier B 為
# *_GUESS 推定明標，step explicit 不計 restored；見
# work_v20/a_longtail/report.md 與 proposals.json）
VB2_LABELS.update({
    0x003C: 'LOAD_ARRAY_ELEM_Q',
    0x009C: 'LOAD_ARRAY_ELEM_VARIANT',
    0x00D4: 'STORE_ARRAY_ELEM_INT',
    0x0111: 'LOAD_ARRAY_ELEM_LONG',
    0x0114: 'LOAD_ARRAY_ELEM_LONG',
    0x015E: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0172: 'LOAD_ARRAY_ELEM_SINGLE',
    0x0175: 'LOAD_ARRAY_ELEM_SINGLE',
    0x018A: 'LOAD_ARRAY_ELEM_SINGLE',
    0x019B: 'LOAD_ARRAY_ELEM_SINGLE',
    0x019E: 'LOAD_ARRAY_ELEM_SINGLE',
    0x01D1: 'STORE_ARRAY_ELEM',
    0x01D4: 'STORE_ARRAY_ELEM',
    0x01FA: 'STORE_ARRAY_ELEM',
    0x01FD: 'STORE_ARRAY_ELEM',
    0x0232: 'STORE_ARRAY_ELEM_SINGLE',
    0x0235: 'STORE_ARRAY_ELEM_SINGLE',
    0x024A: 'STORE_ARRAY_ELEM_SINGLE',
    0x025E: 'STORE_ARRAY_ELEM_SINGLE',
    0x0307: 'LOAD_ARRAY_ELEM_DOUBLE',
    0x0339: 'LOAD_ARRAY_ELEM_VARIANT',
    0x03C4: 'STORE_ARRAY_ELEM_DOUBLE',
    0x03F6: 'LOAD_ARRAY_ELEM_VARIANT',
    0x040D: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x0422: 'LOAD_ARRAY_ELEM_H',
    0x0452: 'STORE_ARRAY_TYPED',
    0x0469: 'STORE_ARRAY_STRING',
    0x047E: 'STORE_ARRAY_ELEM_I',
    0x0492: 'STORE_ARRAY_STRING',
    0x04E3: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x0523: 'LOAD_ARRAY_STRING_GUESS',
    0x0543: 'LOAD_ARRAY_STRING_GUESS',
    0x055B: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0586: 'STORE_ARRAY_STRING',
    0x05A6: 'STORE_ARRAY_STRING',
    0x05A9: 'STORE_ARRAY_STRING',
    0x05F8: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0609: 'LOAD_ARRAY_ELEM_VARIANT',
    0x064A: 'LOAD_ARRAY_ELEM_VARIANT',
    0x065B: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0688: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0696: 'STORE_ARRAY_RECORD',
    0x06A2: 'STORE_ARRAY_RECORD',
    0x06A8: 'STORE_ARRAY_RECORD',
    0x06B9: 'STORE_ARRAY_RECORD',
    0x06DF: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x06E8: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x0745: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0751: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0768: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x0771: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x0774: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x07E0: 'MARK_ARRAY_DEREF',
    0x0808: 'MARK_ARRAY_DEREF',
    0x0813: 'MARK_ARRAY_DEREF',
    0x0816: 'MARK_ARRAY_DEREF',
    0x09C2: 'ERASE_ARRAY_DESC',
    0x0AEF: 'UBOUND_FN',
    0x0AF4: 'UBOUND_FN_DIM',
    0x0CBD: 'LODS_OP_GUESS',
    0x0D76: 'END_SELECT_CLEANUP_H',
    0x0D98: 'END_SELECT_CLEANUP_D',
    0x0DB0: 'END_SELECT_CLEANUP_E',
    0x0DDC: 'LODS_OP_GUESS',
    0x0E72: 'EXPR_MARK',
    0x0EC5: 'LONG_TO_INT_CHECK',
    0x0F52: 'PRECISION_ROUND',
    0x0F76: 'SINGLE_TO_INT',
    0x0F8D: 'SINGLE_TO_LONG_FRAME',
    0x104B: 'PRINT_DISPATCH_GUESS',
    0x1055: 'PRINT_DISPATCH_GUESS',
    0x105F: 'VARIANT_DISPATCH',
    0x10B2: 'COERCE_VARIANT_STRING_B',
    0x117A: 'DISPATCH_74_GUESS',
    0x1439: 'DISPATCH_73_GUESS',
    0x19B4: 'LOAD_ERR',
    0x19BD: 'STORE_ERR',
    0x19F2: 'DISPATCH_51_GUESS',
    0x1A8C: 'FOR_LONG_SETUP_B',
    0x1A94: 'LODS_OP_GUESS',
    0x1CEB: 'NEXT_LONG',
    0x1D46: 'LOAD_DESC_SINGLE_LOCAL',
    0x1FAA: 'ON_ERROR_GOTO_B',
    0x1FC6: 'ON_ERROR_GUESS',
    0x22F8: 'GRAPHICS_COORD_GUESS',
    0x28E3: 'TEXT_HEIGHT_FN',
    0x2950: 'TEXT_WIDTH_FN',
    0x2AAF: 'LOAD_DESC_SINGLE',
    0x2AB2: 'LOAD_DESC_SINGLE',
    0x2ACA: 'LOAD_DESC_DOUBLE',
    0x2ACD: 'LOAD_DESC_DOUBLE',
    0x2B78: 'LOAD_DESC_SINGLE',
    0x2B87: 'LOAD_DESC_DOUBLE',
    0x2BEE: 'LOAD_LOCAL_FAR_DWORD',
    0x2CE2: 'LOAD_DESC_DOUBLE_LOCAL',
    0x2CE5: 'LOAD_DESC_DOUBLE_LOCAL',
    0x2D90: 'STORE_DESC_SINGLE',
    0x2D93: 'STORE_DESC_SINGLE',
    0x2DAD: 'STORE_DESC_DOUBLE',
    0x2DB0: 'STORE_DESC_DOUBLE',
    0x2EC9: 'STORE_DESC_DWORD',
    0x2EF1: 'STORE_DESC_SINGLE',
    0x2F02: 'STORE_DESC_DOUBLE',
    0x2F6B: 'STORE_LOCAL_CURRENCY',
    0x2F6E: 'STORE_LOCAL_CURRENCY',
    0x2F95: 'STORE_RECORD_DESC',
    0x3021: 'DESC_OP_GUESS',
    0x30A0: 'STORE_DESC_DWORD',
    0x311D: 'STORE_DESC_STRING',
    0x314E: 'LOAD_DESC_FARREF',
    0x319D: 'LOAD_DESC_ADDR',
    0x31B3: 'LOAD_DESC_DWORD',
    0x31DB: 'LOAD_LOCAL_ADDR_B',
    0x3245: 'LOAD_DESC_VARIANT_REF',
    0x3282: 'LOAD_FIELD_STRING_GUESS',
    0x3293: 'LOAD_FIELD_STRING_GUESS',
    0x32A9: 'STORE_DESC_STRING',
    0x32AC: 'STORE_DESC_STRING',
    0x32BF: 'STORE_DESC_STRING',
    0x3359: 'INT_BINOP_GUESS',
    0x335C: 'INT_BINOP_GUESS',
    0x335F: 'INT_BINOP_GUESS',
    0x349F: 'LOF_FN_B',
    0x34A5: 'DISPATCH_96_GUESS',
    0x351E: 'DISPATCH_134_GUESS',
    0x3524: 'DISPATCH_126_GUESS',
    0x3536: 'FILE_INPUT_VAR_B_GUESS',
    0x353C: 'DISPATCH_139_GUESS',
    0x3559: 'FILE_INPUT_VAR_GUESS',
    0x35BA: 'OPEN_FILE_LEN',
    0x35C3: 'DISPATCH_128_GUESS',
    0x35C9: 'DISPATCH_129_GUESS',
    0x35DB: 'LODS_OP_GUESS',
    0x3636: 'PUSH_SINGLE_VALUE',
    0x3644: 'PUSH_SINGLE_VALUE',
    0x364B: 'PUSH_SINGLE_VALUE',
    0x3652: 'PUSH_SINGLE_VALUE',
    0x36D8: 'PUSH_SINGLE_INLINE_VALUE',
    0x379E: 'LONG_DIV',
    0x37B8: 'LONG_MUL',
    0x392F: 'INT_BINOP_GUESS',
    0x3940: 'INT_BINOP_GUESS',
    0x3995: 'LONG_LT_CMP',
    0x39A4: 'VARIANT_OP_GUESS',
    0x39B9: 'LONG_GT_CMP',
    0x39C8: 'LONG_EQ_CMP',
    0x3A0C: 'DISPATCH_150_GUESS',
    0x3A27: 'DISPATCH_143_GUESS',
    0x3A33: 'DISPATCH_149_GUESS',
    0x3A3E: 'DISPATCH_149_GUESS',
    0x3A50: 'NEG_SINGLE',
    0x3A59: 'ABS_SINGLE',
    0x3A8E: 'SGN_FN',
    0x3AA4: 'SGN_FN',
    0x3AB7: 'FCMP_GT',
    0x3ACA: 'FCMP_GE',
    0x3ADA: 'FCMP_LE',
    0x3ADD: 'FCMP_LE',
    0x3AED: 'FCMP_LT',
    0x3AF0: 'FCMP_LT',
    0x3C4C: 'STR_GE_CMP',
    0x3C67: 'STR_LE_CMP',
    0x40DC: 'VARIANT_UNARY_GUESS',
    0x4117: 'FAR_STUB_GUESS',
    0x4137: 'VARIANT_NOT',
    0x4582: 'VARIANT_ABS_B',
    0x459A: 'VARIANT_FIX_B',
    0x4702: 'BOS_ENTRY',
    0x4705: 'BOS_OP',
    0x4714: 'BOS_OP',
    0x4724: 'BOS80',
    0x4727: 'BOS80',
    0x472A: 'BOS80',
    0x473A: 'BOS64',
    0x473D: 'BOS64',
    0x4740: 'BOS64',
    0x4743: 'BOS64',
    0x4753: 'BOS48',
    0x4756: 'BOS48',
    0x4759: 'BOS48',
    0x4772: 'BOS32',
    0x479E: 'BOS0',
    0x47FC: 'BOS_OP',
    0x488C: 'LODS_OP_GUESS',
    0x4A56: 'GET_PROP_IDX_D',
    0x4B7A: 'GET_PROP_IDX_D',
    0x4CE9: 'GET_PROP_IDX_D',
    0x4CFF: 'GET_PROP_IDX_D',
    0x4FB9: 'DISPATCH_64_GUESS',
    0x4FD9: 'DISPATCH_7_GUESS',
    0x4FEB: 'FAR_STUB_GUESS',
    0x5081: 'CHDRIVE_STMT',
    0x508D: 'DISPATCH_84_GUESS',
    0x50D1: 'DISPATCH_86_GUESS',
    0x50D7: 'DISPATCH_87_GUESS',
    0x50DD: 'DISPATCH_88_GUESS',
    0x50E9: 'DISPATCH_90_GUESS',
    0x50FB: 'KILL_STMT',
    0x5101: 'DISPATCH_105_GUESS',
    0x5107: 'NAME_STMT',
    0x510D: 'DISPATCH_125_GUESS',
    0x534B: 'RUNTIME_STMT_AL6C_GUESS',
    0x5382: 'PRINT_ITEM_DOUBLE',
    0x539E: 'PRINT_ITEM_VARIANT',
    0x53B6: 'PRINT_ITEM_SINGLE',
    0x53BD: 'PRINT_ITEM_VARIANT',
    0x53C7: 'PRINT_ITEM_SINGLE',
    0x5416: 'PRINT_EMPTY_SEMI_GUESS',
    0x5458: 'PRINT_TAB_GUESS',
    0x55B4: 'CALL_PROC_C',
    0x5AA2: 'EXPR_MARK',
    0x5C42: 'GRAPHICS_FRAME_GUESS',
    0x5C9D: 'ARG_FRAME_STORE_C',
    0x5D02: 'ARG_FRAME_GUESS',
    0x5DC5: 'ARG_FRAME_STORE_B',
    0x5EEE: 'LOAD_FIELD_DWORD',
    0x5F52: 'LOAD_DESC_DOUBLE',
    0x605C: 'STORE_FIELD_DOUBLE',
    0x608A: 'OBJECT_ASSIGN',
    0x6231: 'LODS_OP_GUESS',
    0x626E: 'LOAD_FIELD_DWORD',
    0x64D4: 'LOAD_ARRAY_ELEM_DWORD',
    0x6587: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x659F: 'STORE_ARRAY_ELEM_INT',
    0x666B: 'STR_REGISTER_GUESS',
    0x66B3: 'LOAD_FIELD_STRING_GUESS',
    0x66C2: 'DISPATCH_20_GUESS',
    0x66EC: 'DISPATCH_33_GUESS',
    0x6807: 'DISPATCH_13_GUESS',
    0x681A: 'LCASE_FN',
    0x6826: 'LOAD_VARIANT_DESC_B',
    0x6838: 'COERCE_VARIANT_LONG_B',
    0x686A: 'MID_FN_2ARG',
    0x68E4: 'DISPATCH_47_GUESS',
    0x69F0: 'STACK_CLEANUP_GUESS',
    0x6A15: 'COERCE_VARIANT_STRING_C',
})
VB3_SEMANTICS.update({
    0x0034: ('EXPR', 'GET_PROP_IDX_D（第二十輪A 索引屬性形 Tier A：dx=1 入口 prop idx 解析，operand=[dim,desc]）'),
    0x004C: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 元素解析入口（型別檢查 je 尾））'),
    0x004E: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 元素解析入口（型別檢查 je 尾））'),
    0x0052: ('LOAD', "LOAD_ARRAY_ELEM_G（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 0055）"),
    0x0060: ('LOAD', 'LOAD_ARRAY_ELEM_INT（第二十輪A 陣列元素尾形 Tier A：push [bx] Integer 元素 load）'),
    0x0062: ('LOAD', 'LOAD_ARRAY_ELEM_INT（第二十輪A 陣列元素尾形 Tier A：push [bx] Integer 元素 load）'),
    0x0067: ('LOAD', "LOAD_ARRAY_ELEM_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 006A）"),
    0x0078: ('LOAD', 'LOAD_ARRAY_ELEM_INT（第二十輪A 陣列元素尾形 Tier A：push [bx] Integer 元素 load）'),
    0x007B: ('LOAD', "LOAD_ARRAY_ELEM_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 007E）"),
    0x00B4: ('STORE', "STORE_ARRAY_ELEM_M（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000F'] 收斂本體 00B7）"),
    0x00C4: ('STORE', 'STORE_ARRAY_ELEM_INT（第二十輪A 陣列元素尾形 Tier A：pop [bx] Integer 元素存入）'),
    0x00C9: ('STORE', "STORE_ARRAY_ELEM（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000F'] 收斂本體 00CC）"),
    0x00DD: ('STORE', "STORE_ARRAY_ELEM_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000F'] 收斂本體 00E0）"),
    0x0114: ('LOAD', 'LOAD_ARRAY_ELEM_LONG（第二十輪A 陣列元素尾形 Tier A：push [bx+2]/push [bx] dword 元素 load）'),
    0x0129: ('LOAD', 'LOAD_ARRAY_ELEM_LONG（第二十輪A 陣列元素尾形 Tier A：push [bx+2]/push [bx] dword 元素 load）'),
    0x0187: ('LOAD', "LOAD_ARRAY_ELEM_H（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 018A）"),
    0x01E9: ('STORE', 'STORE_ARRAY_ELEM（第二十輪A 陣列元素尾形 Tier A：pop [bx]/pop [bx+2] dword 元素存入）'),
    0x01F8: ('STORE', 'STORE_ARRAY_ELEM（第二十輪A 陣列元素尾形 Tier A：pop [bx]/pop [bx+2] dword 元素存入）'),
    0x0214: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 型別表分派 Variant 元素 load）'),
    0x0247: ('STORE', "STORE_ARRAY_SINGLE_ELEM（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000F'] 收斂本體 024A）"),
    0x0258: ('STORE', 'STORE_ARRAY_ELEM_SINGLE（第二十輪A 陣列元素尾形 Tier A：元素解析後 fstp dword [bx]）'),
    0x02AB: ('LOAD', 'LOAD_ARRAY_ELEM_CURRENCY（第二十輪A 陣列元素尾形 Tier A：push [bx+6]/[bx+4]/[bx+2]/[bx] Currency 元素 load）'),
    0x02BF: ('LOAD', 'LOAD_ARRAY_ELEM_CURRENCY（第二十輪A 陣列元素尾形 Tier A：push [bx+6]/[bx+4]/[bx+2]/[bx] Currency 元素 load）'),
    0x02C2: ('LOAD', 'LOAD_DESC_CURRENCY_B（第二十輪A desc/field尾形 Tier A：push [bx+2]...push [bx] Currency desc）'),
    0x02D0: ('LOAD', 'LOAD_ARRAY_ELEM_CURRENCY（第二十輪A 陣列元素尾形 Tier A：push [bx+6]/[bx+4]/[bx+2]/[bx] Currency 元素 load）'),
    0x02EF: ('LOAD', 'LOAD_ARRAY_ELEM_DOUBLE（第二十輪A 陣列元素尾形 Tier A：元素解析後 fld qword [bx]）'),
    0x0366: ('STORE', 'STORE_ARRAY_ELEM_CURRENCY（第二十輪A 陣列元素尾形 Tier A：add bx,4 後 pop dword Currency 元素存入）'),
    0x037A: ('STORE', 'STORE_ARRAY_ELEM_CURRENCY（第二十輪A 陣列元素尾形 Tier A：add bx,4 後 pop dword Currency 元素存入）'),
    0x0392: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 元素解析入口（型別檢查 je 尾））'),
    0x03AC: ('STORE', 'STORE_ARRAY_ELEM_DOUBLE（第二十輪A 陣列元素尾形 Tier A：元素解析後 fstp qword [bx]）'),
    0x03C0: ('STORE', 'STORE_ARRAY_ELEM_DOUBLE（第二十輪A 陣列元素尾形 Tier A：元素解析後 fstp qword [bx]）'),
    0x040D: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（第二十輪A 陣列元素尾形 Tier A：push dx,bx 元素 far 位址）'),
    0x0410: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（第二十輪A 陣列元素尾形 Tier A：push dx,bx 元素 far 位址）'),
    0x0422: ('LOAD', "LOAD_ARRAY_ELEM_ADDR（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 0425）"),
    0x0436: ('LOAD', "LOAD_ARRAY_ELEM_ADDR_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 0439）"),
    0x0462: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 元素解析入口（型別檢查 je 尾））'),
    0x0469: ('STORE', 'STORE_ARRAY_STRING（第二十輪A 陣列元素尾形 Tier A：元素位址+dispatch id31 字串指派）'),
    0x046C: ('STORE', 'STORE_ARRAY_STRING（第二十輪A 陣列元素尾形 Tier A：元素位址+dispatch id31 字串指派）'),
    0x047E: ('STORE', "STORE_ARRAY_ELEM_RT_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000F'] 收斂本體 0481）"),
    0x0492: ('STORE', "STORE_ARRAY_STRING（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000F'] 收斂本體 0495）"),
    0x04C0: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（第二十輪A 陣列元素尾形 Tier A：push dx,bx 元素 far 位址）'),
    0x050E: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x051E: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x0520: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x0523: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x0586: ('STORE', 'STORE_ARRAY_STRING（第二十輪A 陣列元素尾形 Tier A：元素位址+dispatch id20 定長字串存入）'),
    0x05A8: ('STORE', 'STORE_ARRAY_STRING（第二十輪A 陣列元素尾形 Tier A：元素位址+dispatch id20 定長字串存入）'),
    0x05E6: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 型別表分派 Variant 元素 load）'),
    0x0638: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（第二十輪A 陣列元素尾形 Tier A：kind0E 型別表分派 Variant 元素 load）'),
    0x069A: ('STORE', 'STORE_ARRAY_RECORD（第二十輪A 陣列元素尾形 Tier A：rep movsb 記錄元素複製存入）'),
    0x06A8: ('STORE', 'STORE_ARRAY_RECORD（第二十輪A 陣列元素尾形 Tier A：rep movsb 記錄元素複製存入）'),
    0x06B9: ('STORE', 'STORE_ARRAY_RECORD（第二十輪A 陣列元素尾形 Tier A：rep movsb 記錄元素複製存入）'),
    0x06DF: ('LOAD', "LOAD_ARRAY_ELEM_ADDR_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=080E', 'ax=0C0E', 'ax=000E'] 收斂本體 06E8）"),
    0x0700: ('LOAD', "LOAD_ARRAY_ELEM_ADDR_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0C0E', 'ax=040E', 'ax=000E'] 收斂本體 0709）"),
    0x0768: ('LOAD', "LOAD_ARRAY_ELEM_ADDR_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=140E', 'ax=100E', 'ax=080E', 'ax=0C0E', 'ax=040E', 'ax=000E'] 收斂本體 077A）"),
    0x076E: ('LOAD', "LOAD_ARRAY_ELEM_ADDR_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=080E', 'ax=0C0E', 'ax=040E', 'ax=000E'] 收斂本體 077A）"),
    0x0777: ('LOAD', "LOAD_ARRAY_ELEM_ADDR_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000E'] 收斂本體 077A）"),
    0x07E0: ('EXPR', 'MARK_ARRAY_DEREF（第二十輪A 手動定案 Tier A：陣列解參照標記入口）'),
    0x0808: ('EXPR', 'MARK_ARRAY_DEREF（第二十輪A 手動定案 Tier A：陣列解參照標記入口）'),
    0x0813: ('EXPR', 'MARK_ARRAY_DEREF（第二十輪A 手動定案 Tier A：ax=1A 收斂 0816 本體）'),
    0x0AE4: ('RUNTIME', 'DISPATCH_16_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id16 身分未證）'),
    0x0AEF: ('EXPR', 'UBOUND_FN（第二十輪A 手動定案 Tier A：push 1 維度 dispatch id40=UBound）'),
    0x0CBD: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 59 0b c9 75 04 96 b8 56 00 5b 8b c3 03 db）'),
    0x0D43: ('BRANCH', 'IF_FALSE_INT_C（第二十輪A 模板尾形定案 Tier A：pop cx; jcxz skip operand）'),
    0x0D86: ('EXPR', 'FCOMPP_CLEANUP（第二十輪A 跨版同token Tier A：另一版同 token 已定案且 handler head 相似）'),
    0x0DA4: ('EXPR', 'END_SELECT_CLEANUP_F（第二十輪A 模板尾形定案 Tier A：add sp,imm; NEXT）'),
    0x0DDC: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 2b e0 8b fc 68 f2 0d e9 cf 59 6b 00 26 ad）'),
    0x0DFA: ('LOAD', 'LOAD_PICTURE_FN（第二十輪A 手動定案 Tier A：lods x2 farcall 載圖（跨版同 token+handler 形））'),
    0x0E66: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad ff e0 ab 08 b8 6a 00 58 99 52 50 26 ad ff）'),
    0x0E78: ('EXPR', "INT_TO_LONG（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=006A'] 收斂本體 0E7B）"),
    0x0E9D: ('RUNTIME', 'CURRENCY_OP_GUESS（第二十輪A 手動定案 Tier B：pop ax farcall Currency 運算推定）'),
    0x0EB9: ('RUNTIME', 'DISPATCH_69_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id69 身分未證）'),
    0x0EC2: ('EXPR', "LONG_TO_INT_CHECK（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=006A'] 收斂本體 0EC5）"),
    0x0EFD: ('EXPR', 'CURRENCY_FROM_DOUBLE（第二十輪A 手動定案 Tier A：fmul 常數 fistp qword Double->Currency identity）'),
    0x0FC7: ('EXPR', "STR_DOUBLE_FN（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=006A'] 收斂本體 0FCA）"),
    0x1039: ('RUNTIME', 'PRINT_DISPATCH_GUESS（第二十輪A 模板推定 Tier B：Print 分派表）'),
    0x10A0: ('EXPR', "COERCE_DISPATCH_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=006A'] 收斂本體 10A3）"),
    0x10D4: ('RUNTIME', 'COERCE_TAG_GUESS（第二十輪A 模板推定 Tier B：Variant tag dispatch identity 寬度未定）'),
    0x10D7: ('EXPR', 'COERCE_VARIANT_INT_B（第二十輪A 手動定案 Tier A：bx=1009 pop tag 表分派 Variant->Integer）'),
    0x1139: ('EXPR', 'CURRENCY_TO_DOUBLE（第二十輪A 手動定案 Tier A：fild qword fdiv 常數 Currency->Double identity）'),
    0x1168: ('RUNTIME', 'DISPATCH_74_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id74 身分未證）'),
    0x1170: ('RUNTIME', 'DISPATCH_74_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id74 身分未證）'),
    0x1189: ('RUNTIME', 'DISPATCH_74_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id74 身分未證）'),
    0x1A0C: ('RUNTIME', 'DISPATCH_51_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id51 身分未證）'),
    0x1AAE: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 97 8f 03 8f 43 02 8f 43 04 8f 43 06 59 5a）'),
    0x1CBE: ('BRANCH', "NEXT_LONG（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=004E'] 收斂本體 1CC1）"),
    0x1D08: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 97 5b 1f 8b 0b 8b 53 02 03 0f 13 57 02 70）'),
    0x1ED2: ('RUNTIME', 'STR_REGISTER_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id31 身分未證）'),
    0x1FC6: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 56 8b f0 36 ff 36 3c 1e 36 89 26 3c 1e 36）'),
    0x1FE2: ('BRANCH', 'ON_ERROR_GUESS（第二十輪A 手動定案 Tier B：錯誤鏈操作推定）'),
    0x249E: ('RUNTIME', 'FAR_STUB_GUESS（第二十輪A 模板推定 Tier B：call fixup + lcall 佔位 selector，身分未證）'),
    0x255E: ('RUNTIME', 'FAR_STUB_GUESS（第二十輪A 模板推定 Tier B：call fixup + lcall 佔位 selector，身分未證）'),
    0x2A36: ('RUNTIME', 'FAR_STUB_GUESS（第二十輪A 模板推定 Tier B：call fixup + lcall 佔位 selector，身分未證）'),
    0x2AA0: ('EXPR', "LOAD（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 2AA3）"),
    0x2AB7: ('LOAD', 'LOAD_DESC_CURRENCY_B（第二十輪A desc/field尾形 Tier A：push [bx+2]...push [bx] Currency desc）'),
    0x2ACB: ('EXPR', "LOAD（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 2ACE）"),
    0x2B66: ('LOAD', "LOAD_DESC_DWORD（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=1C0B', 'ax=000B'] 收斂本體 2B6C）"),
    0x2B7D: ('LOAD', 'LOAD_DESC_CURRENCY_B（第二十輪A desc/field尾形 Tier A：push [bx+2]...push [bx] Currency desc）'),
    0x2B91: ('LOAD', "LOAD_DESC_SINGLE_B2（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 2B94）"),
    0x2C0A: ('LOAD', 'LOAD_DESC_CURRENCY_B（第二十輪A desc/field尾形 Tier A：push [bx+2]...push [bx] Currency desc）'),
    0x2C0D: ('LOAD', 'LOAD_DESC_CURRENCY_B（第二十輪A desc/field尾形 Tier A：push [bx+2]...push [bx] Currency desc）'),
    0x2CD7: ('LOAD', 'LOAD_DESC_CURRENCY（第二十輪A desc/field尾形 Tier A：push [di+2]x3/push [di] Currency desc load）'),
    0x2D6C: ('STORE', "STORE_GLOBAL_DWORD（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000C'] 收斂本體 2D6F）"),
    0x2DAC: ('STORE', "STORE_DESC_SINGLE_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000C'] 收斂本體 2DAF）"),
    0x2EE2: ('STORE', 'STORE_DESC_DWORD（第二十輪A desc/field尾形 Tier A：pop [bx]/pop [bx+2] desc dword）'),
    0x2EE5: ('STORE', 'STORE_DESC_DWORD（第二十輪A desc/field尾形 Tier A：pop [bx]/pop [bx+2] desc dword）'),
    0x2EF6: ('STORE', 'STORE_DESC_VARIANT_C（第二十輪A desc/field尾形 Tier A：pop desc Variant 四字）'),
    0x2F0A: ('STORE', "STORE_DESC_SINGLE（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000C'] 收斂本體 2F0D）"),
    0x2F5E: ('STORE', 'STORE_LOCAL_VARIANT_C（第二十輪A desc/field尾形 Tier A：pop [bp+di]+2/+4/+6 Variant 存入）'),
    0x301A: ('RUNTIME', 'STR_REGISTER_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id31 身分未證）'),
    0x30BC: ('STORE', 'STORE_DESC_DWORD（第二十輪A desc/field尾形 Tier A：pop [bx]/pop [bx+2] desc dword）'),
    0x3136: ('STORE', "STORE_DESC_STRING_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000C'] 收斂本體 3139）"),
    0x3164: ('LOAD', "LOAD_DESC_FARREF（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0C0B', 'ax=040B', 'ax=000B'] 收斂本體 316D）"),
    0x316A: ('LOAD', "LOAD_DESC_FARREF（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 316D）"),
    0x317D: ('STORE', "STORE_GLOBAL_VARIANT（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 3180）"),
    0x31B0: ('LOAD', "LOAD_GLOBAL_ADDR_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=140B', 'ax=100B', 'ax=080B', 'ax=0C0B', 'ax=040B', 'ax=000B'] 收斂本體 31C2）"),
    0x31BF: ('LOAD', "LOAD_GLOBAL_ADDR_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 31C2）"),
    0x31CF: ('LOAD', 'LOAD_DESC_DWORD（第二十輪A desc/field尾形 Tier A：push [bx+2]/push [bx] desc dword）'),
    0x31F7: ('LOAD', "LOAD_LOCAL_ADDR_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0C0B', 'ax=040B', 'ax=000B'] 收斂本體 3200）"),
    0x324E: ('LOAD', 'LOAD_DESC_CURRENCY_B（第二十輪A desc/field尾形 Tier A：push [bx+2]...push [bx] Currency desc）'),
    0x3272: ('LOAD', "LOAD_DESC_VARIANT_REF（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=000B'] 收斂本體 3275）"),
    0x32AF: ('LOAD', "LOAD_FIELD_STRING_GUESS（第二十輪A kind入口收斂本體 Tier B：入口鏈 ['ax=000B'] 收斂本體 32B2）"),
    0x32EC: ('RUNTIME', "DISPATCH_20_GUESS（第二十輪A kind入口收斂本體 Tier B：入口鏈 ['ax=000C'] 收斂本體 32EF）"),
    0x32F8: ('RUNTIME', 'DISPATCH_20_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id20 身分未證）'),
    0x339E: ('RUNTIME', 'FAR_STUB_GUESS（第二十輪A 模板推定 Tier B：call fixup + lcall 佔位 selector，身分未證）'),
    0x3496: ('RUNTIME', 'FPU_CMP_GUESS（第二十輪A 模板推定 Tier B：fxch/fldz FPU 比較族）'),
    0x34E5: ('RUNTIME', 'INT_BINOP_GUESS（第二十輪A 模板推定 Tier B：pop2 形狀 head=58 5a 0b c2 75 1b 26 8b 34 26 ad ff e0 5a 00 b8）'),
    0x360D: ('RUNTIME', 'DISPATCH_82_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id82 身分未證）'),
    0x3670: ('EXPR', 'ASSIGN_REF_MODE5（第二十輪A dispatch模板推定 Tier B：dispatch id121 模板提案未逐一驗證，降 Tier B）'),
    0x36A4: ('RUNTIME', 'DISPATCH_134_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id134 身分未證）'),
    0x36B0: ('RUNTIME', 'DISPATCH_138_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id138 身分未證）'),
    0x36C2: ('RUNTIME', 'DISPATCH_139_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id139 身分未證）'),
    0x3708: ('RUNTIME', 'DISPATCH_103_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id103 身分未證）'),
    0x374F: ('RUNTIME', 'DISPATCH_129_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id129 身分未證）'),
    0x3761: ('EXPR', 'EXPR_MARK（第二十輪A 手動定案 Tier A：mov ax kind 鏈收斂 NEXT identity）'),
    0x37D1: ('LOAD', 'PUSH_SINGLE_VALUE（第二十輪A 模板尾形定案 Tier A：常數表 fld dword）'),
    0x3924: ('EXPR', 'LONG_DIV（第二十輪A 手動定案 Tier A：pop4/push4 farcall Long 除）'),
    0x3990: ('EXPR', "CMP_LE_INT_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=00E2'] 收斂本體 3993）"),
    0x39B6: ('EXPR', "CMP_GT_INT_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=00DF'] 收斂本體 39B9）"),
    0x3A63: ('RUNTIME', 'LONG_ADD_GUESS（第二十輪A 手動定案 Tier B：farcall Long 加減方向未定）'),
    0x3A88: ('RUNTIME', 'INT_BINOP_GUESS（第二十輪A 模板推定 Tier B：pop2 形狀 head=58 5a 0b d2 79 0a f7 d8 f5 f7 d2 83 d2 00 70 c6）'),
    0x3B1E: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 模板推定 Tier B：Variant 運算表入口（and/or/xor 族））'),
    0x3B4E: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 模板推定 Tier B：Variant 運算表入口（and/or/xor 族））'),
    0x3B51: ('EXPR', 'LONG_TO_BOOL（第二十輪A 手動定案 Tier A：call Long 測零 je push 0）'),
    0x3B61: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 模板推定 Tier B：Variant 運算表入口（and/or/xor 族））'),
    0x3BB3: ('RUNTIME', 'DISPATCH_145_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id145 身分未證）'),
    0x3BC4: ('RUNTIME', 'DISPATCH_149_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id149 身分未證）'),
    0x3BD0: ('EXPR', 'FIX_FN（第二十輪A dispatch模板推定 Tier B：dispatch id146 模板提案未逐一驗證，降 Tier B）'),
    0x3C14: ('EXPR', "SGN_FN（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=00A6'] 收斂本體 3C17）"),
    0x3C8C: ('RUNTIME', 'DISPATCH_157_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id157 身分未證）'),
    0x3C92: ('RUNTIME', 'DISPATCH_156_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id156 身分未證）'),
    0x3C98: ('RUNTIME', 'DISPATCH_154_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id154 身分未證）'),
    0x3C9E: ('RUNTIME', 'DISPATCH_158_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id158 身分未證）'),
    0x3CB0: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),
    0x3CC4: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),
    0x3CFC: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),
    0x3D0D: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),
    0x3DDB: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 模板推定 Tier B：Variant 運算表入口（and/or/xor 族））'),
    0x3DE4: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 模板推定 Tier B：Variant 運算表入口（and/or/xor 族））'),
    0x4255: ('RUNTIME', 'DISPATCH_150_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id150 身分未證）'),
    0x43E8: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 手動定案 Tier B：Variant 運算表入口推定）'),
    0x43F9: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 手動定案 Tier B：Variant 運算表入口推定）'),
    0x440A: ('EXPR', "VARIANT_EQ_CMP_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0026'] 收斂本體 440D）"),
    0x472C: ('RUNTIME', 'VARIANT_ABS_B（pop tag 型別表 Abs，v24A 定案）'),
    0x4841: ('EXPR', 'VARIANT_BOOL（第二十輪A 手動定案 Tier A：pop tag 型別分派轉布林（tag8 字串轉數值測零））'),
    0x48AC: ('BRANCH', "BOS（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0001'] 收斂本體 48AF）"),
    0x48BE: ('BRANCH', 'BOS_OP（第二十輪A 手動定案 Tier A：add si,6 dec 事件計數 BOS 邊界）'),
    0x49CB: ('EXPR', "EXPR_MARK（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=00EE'] 收斂本體 49CE）"),
    0x4A08: ('LOAD', 'PUSH_NULL_OBJECT（第二十輪A 手動定案 Tier A：push 0,push 0 空物件參照）'),
    0x4A12: ('LOAD', "LOAD_FAR_OBJECT_THIS（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0077'] 收斂本體 4A15）"),
    0x4A3A: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 5b 07 83 ec 02 8b cc 06 53 80 e4 01 50 16）'),
    0x4B28: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 83 ec 04 8b dc 50 16 53 16 1f 9a 86 0b fd）'),
    0x4BC0: ('RUNTIME', 'TABLE_DISPATCH_GUESS（第二十輪A 手動定案 Tier B：pop tag 表分派推定）'),
    0x4C6B: ('EXPR', 'GET_PROP_IDX_D（第二十輪A 索引屬性形 Tier A：dx=1 入口 prop idx 解析，operand=[dim,desc]）'),
    0x4CC1: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 50 26 ad 93 8b 3f 83 7b 02 00 74 23 c4 1b）'),
    0x4D7D: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 50 26 ad 93 8b 1f 36 8e 1e fa 1c 83 7f 02）'),
    0x4EA9: ('EXPR', 'GET_PROP_IDX_D（第二十輪A 手動定案 Tier A：dx=1 入口，49E0 讀 es:[si+2]、4EEA lods+add si,2，operand=[dim,desc]）'),
    0x4EC0: ('EXPR', 'GET_PROP_IDX_D（第二十輪A 手動定案 Tier A：dx=1 入口同 4EA9 形，operand=[dim,desc]）'),
    0x4ED6: ('EXPR', 'GET_PROP_IDX_D（第二十輪A 索引屬性形 Tier A：dx=1 入口 prop idx 解析，operand=[dim,desc]）'),
    0x4FA6: ('RUNTIME', 'LODS_OP_GUESS（第二十輪A 模板推定 Tier B：lods operand 未匹配 head=26 ad 97 83 7b 02 00 74 7e b8 14 00 c4 1b c7 43）'),
    0x5170: ('RUNTIME', 'FPU_CMP_GUESS（第二十輪A 模板推定 Tier B：FPU 比較/入口）'),
    0x5289: ('RUNTIME', 'DISPATCH_75_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id75 身分未證）'),
    0x52A9: ('RUNTIME', 'DISPATCH_8_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id8 身分未證）'),
    0x52B5: ('RUNTIME', 'FAR_STUB_GUESS（第二十輪A 模板推定 Tier B：call fixup + lcall 佔位 selector，身分未證）'),
    0x5381: ('RUNTIME', 'CHDRIVE_STMT（第二十輪A 手動定案 Tier A：dispatch id78 ChDrive）'),
    0x53C6: ('RUNTIME', 'DISPATCH_85_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id85 身分未證）'),
    0x53CC: ('RUNTIME', 'DISPATCH_86_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id86 身分未證）'),
    0x53D7: ('RUNTIME', 'DISPATCH_87_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id87 身分未證）'),
    0x5407: ('RUNTIME', 'NAME_STMT（第二十輪A 手動定案 Tier A：dispatch id106 Name As）'),
    0x6012: ('RUNTIME', 'PRINT_ITEM_VARIANT（第二十輪A 手動定案 Tier A：pop tag jmp Print 分派表）'),
    0x603F: ('RUNTIME', 'RUNTIME_STMT_AL87_GUESS（第二十輪A 模板推定 Tier B：al 分派 runtime 敘述（Print/Cls 族））'),
    0x6045: ('RUNTIME', 'RUNTIME_STMT_AL75_GUESS（第二十輪A 模板推定 Tier B：al 分派 runtime 敘述（Print/Cls 族））'),
    0x609D: ('RUNTIME', 'PRINT_ITEM_SINGLE（第二十輪A 手動定案 Tier A：ax=184 fstp Single Print 項目）'),
    0x60FD: ('RUNTIME', 'PRINT_EMPTY_SEMI_GUESS（第二十輪A 手動定案 Tier B：push 0,0 al78 Print 空字串分號推定）'),
    0x6138: ('RUNTIME', 'RUNTIME_STMT_AL61_GUESS（第二十輪A 模板推定 Tier B：al 分派 runtime 敘述（Print/Cls 族））'),
    0x613F: ('RUNTIME', 'PRINT_TAB_GUESS（第二十輪A 手動定案 Tier B：Print al62 推定）'),
    0x614D: ('RUNTIME', 'RUNTIME_STMT_AL6F_GUESS（第二十輪A 模板推定 Tier B：al 分派 runtime 敘述（Print/Cls 族））'),
    0x6298: ('CALL', 'CALL_PROC_C（第二十輪A 手動定案 Tier A：kind 入口鏈收斂 62A7，inc si x2+lods operand=[nargs,slot]）'),
    0x629B: ('CALL', 'CALL_PROC_C（第二十輪A 手動定案 Tier A：kind 入口鏈收斂 62A7，operand=[nargs,slot]）'),
    0x62A1: ('CALL', 'CALL_PROC_C（第二十輪A 手動定案 Tier A：kind 入口鏈收斂 62A7，operand=[nargs,slot]）'),
    0x67A2: ('EXPR', 'EXPR_MARK（第二十輪A 手動定案 Tier A：handler 純 NEXT identity）'),
    0x6834: ('EXPR', 'DOUBLE_ARG_FRAME_B（第二十輪A 手動定案 Tier A：sub sp,8 fstpl [bx] Double 引數框 identity）'),
    0x6AC5: ('CALL', 'ARG_FRAME_STORE_B（第二十輪A 手動定案 Tier A：frame 槽 pop dword 存入 identity）'),
    0x6AE2: ('CALL', 'ARG_FRAME_GUESS（第二十輪A 手動定案 Tier B：引數框變體推定）'),
    0x6B1B: ('CALL', 'ARG_FRAME_GUESS（第二十輪A 手動定案 Tier B：引數框變體推定）'),
    0x6BEB: ('LOAD', "LOAD_FIELD_DWORD_B（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=0811', 'ax=0011'] 收斂本體 6BF1）"),
    0x6CE6: ('EXPR', 'FIELD_ADDR（第二十輪A desc/field尾形 Tier A：field 位址計算 identity（pop ax/push ax））'),
    0x6D1C: ('STORE', 'STORE_FIELD_DWORD（第二十輪A desc/field尾形 Tier A：pop field dword）'),
    0x6FB6: ('LOAD', 'LOAD_FIELD_DWORD（第二十輪A desc/field尾形 Tier A：pop base+offset push field dword）'),
    0x6FE8: ('STORE', 'STORE_DESC_STRING（第二十輪A desc/field尾形 Tier A：push desc dword+dispatch id31 字串指派）'),
    0x6FEB: ('STORE', 'STORE_DESC_STRING（第二十輪A desc/field尾形 Tier A：push desc dword+dispatch id31 字串指派）'),
    0x74B2: ('RUNTIME', 'ASC_FN_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id5 身分未證）'),
    0x74F6: ('RUNTIME', 'DISPATCH_66_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id66 身分未證）'),
    0x7535: ('RUNTIME', 'VARIANT_COERCE_GUESS（第二十輪A 手動定案 Tier B：Variant 轉換推定）'),
    0x7564: ('EXPR', 'LCASE_FN（第二十輪A 手動定案 Tier A：dispatch id17 LCase$）'),
    0x7610: ('RUNTIME', 'CSTR_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id46 身分未證）'),
    0x762E: ('RUNTIME', 'DISPATCH_47_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id47 身分未證）'),
    0x7731: ('RUNTIME', 'MID_ASSIGN_GUESS（第二十輪A 手動定案 Tier B：Mid$ 指派省略長度推定）'),
    0x7753: ('RUNTIME', 'DISPATCH_29_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id29 身分未證）'),
    0x7A0A: ('RUNTIME', 'OBJECT_RELEASE_GUESS（第二十輪A 手動定案 Tier B：物件清理 kind 入口推定）'),
    0x7A11: ('RUNTIME', 'OBJECT_RELEASE_GUESS（第二十輪A 手動定案 Tier B：物件清理 kind 入口推定）'),
    0x7A1F: ('RUNTIME', 'OBJECT_RELEASE_GUESS（第二十輪A 手動定案 Tier B：物件清理 kind 入口推定）'),
    0x7A26: ('RUNTIME', 'OBJECT_RELEASE_GUESS（第二十輪A 手動定案 Tier B：vtable+10 release 物件清理推定）'),
})
VB2_OVERRIDE.update({10576: 2, 26680: 2, 10467: 2, 21940: 4, 25812: 4, 26015: 4, 25991: 4})
VB3_OVERRIDE.update({25240: 4, 20137: 4, 3578: 4, 25249: 4, 20160: 4, 20182: 4, 19563: 4, 25243: 4, 52: 4})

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



# --- 第二十二輪 A：desync 根因 + Tier B 定案升級（證據見
# work_v22/a_desync_tierb/report.md；handler/thunk 靜態反組譯）---
VB2_LABELS.update({
    0x35D5: 'FILE_PRINT_SETUP',      # dispatch id79（同 VB3 375B 已定案）
    0x541D: 'PRINT_ITEM_STRING_SEMI',  # al=0x78 Print 字串分號形（同 VB3 6104）
    0x5458: 'PRINT_TAB',             # al=0x62，thunk id98 寬度取模+目前欄位算空格=Tab(n)
    0x5416: 'PRINT_EMPTY_SEMI',      # push 0,0 al=0x78，Print "";
    0x6231: 'LOCAL_CLEANUP_B',       # frame+型別表遞迴釋放，程序尾清理 identity
    0x326F: 'LOAD_FIELD_STRING', 0x326C: 'LOAD_FIELD_STRING',
    0x3296: 'LOAD_FIELD_STRING', 0x3282: 'LOAD_FIELD_STRING',
    0x3293: 'LOAD_FIELD_STRING', 0x66B3: 'LOAD_FIELD_STRING',  # id18
    0x66C2: 'STORE_FIELD_STRING',    # id20 定長字串存入
    0x3512: 'FILE_INPUT_VAR', 0x3559: 'FILE_INPUT_VAR',      # id123
    0x3536: 'FILE_INPUT_VAR_B',                              # id127
    0x4FB3: 'DATE_STR_FN',           # id62 DOS AH=2A 格式化 MM-DD-YYYY
    0x4FB9: 'TIME_STR_FN',           # id64 DOS AH=2C 格式化 hh:mm:ss
    0x19F2: 'DATESERIAL_FN',         # id51 三引數轉 Double 日期
    0x5101: 'MKDIR_STMT',            # id105 DOS AH=39
    0x510D: 'RMDIR_STMT',            # id125 DOS AH=3A
    0x34A5: 'LOC_FN',                # id96 檔案位置+1 回 Long
    0x353C: 'VARTYPE_FN',            # id139 Variant 型別碼映射
    0x3A27: 'ATN_FN',                # id143 fpatan
    0x3A33: 'LOG_FN', 0x3A3E: 'LOG_FN',  # id149 fldln2/fyl2x
    0x50DD: 'FILEDATETIME_FN',       # id88 DOS 日期時間解包
    0x3481: 'FILE_EOF_ID91',         # id91 EOF
    0x1A5E: 'DATE_NOW_ID61',         # id61 Now
    0x1F53: 'ON_GOTO_TABLE',         # On expr GoTo 跳表（可變 operand）
    0x3A8E: 'FCMP_EQ_B', 0x3A91: 'FCMP_EQ_B',  # 原誤名 SGN_FN：fxch+fcompp 雙 pop，je push -1（Single =）
    0x3AA4: 'FCMP_NE_B',             # jne push -1（Single <>）
})
VB3_SEMANTICS.update({
    0x613F: ('CALL', 'PRINT_TAB（al=0x62，thunk id98 Tab(n) 定案）'),
    0x60FD: ('CALL', 'PRINT_EMPTY_SEMI（push 0,0 al=0x78 Print ""; 定案）'),
    0x1FC6: ('BRANCH', 'ON_ERROR_GOTO_B（lods 標籤、push si、錯誤框；同 VB2 1FAA）'),
    0x1F6D: ('BRANCH', 'ON_GOTO_TABLE（On expr GoTo 跳表，可變 operand）'),
    0x70D5: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x32AF: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x32B2: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x70EE: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32EF: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32EC: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32F8: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x3698: ('CALL', 'FILE_INPUT_VAR（dispatch id123 Input # 變數）'),
    0x36B6: ('CALL', 'FILE_INPUT_VAR_B（dispatch id127 Input # 變數）'),
    0x527D: ('CALL', 'DATE_STR_FN（dispatch id62 Date$）'),
    0x5283: ('CALL', 'TIME_STR_FN（dispatch id64 Time$）'),
    0x1A0C: ('CALL', 'DATESERIAL_FN（dispatch id51 DateSerial）'),
    0x1A12: ('CALL', 'TIMESERIAL_FN（dispatch id53 TimeSerial）'),
    0x5401: ('CALL', 'MKDIR_STMT（dispatch id105 MkDir）'),
    0x36C2: ('CALL', 'VARTYPE_FN（dispatch id139 VarType）'),
    0x3BAD: ('CALL', 'ATN_FN（dispatch id143 Atn）'),
    0x3BA1: ('CALL', 'COS_FN（dispatch id144 Cos）'),
    0x3BB3: ('CALL', 'EXP_FN（dispatch id145 Exp）'),
    0x3BB9: ('CALL', 'LOG_FN（dispatch id149 Log）'),
    0x3BC4: ('CALL', 'LOG_FN（dispatch id149 Log）'),
    0x3B9B: ('CALL', 'SIN_FN（dispatch id152 Sin）'),
    0x3BA7: ('CALL', 'TAN_FN（dispatch id153 Tan）'),
    0x3C98: ('CALL', 'CURRENCY_ABS（dispatch id154 Currency Abs）'),
    0x3C92: ('CALL', 'CURRENCY_NEG（dispatch id156 Currency Neg）'),
    0x3C8C: ('CALL', 'CURRENCY_SUB（dispatch id157 Currency Sub）'),
    0x3C9E: ('CALL', 'CURRENCY_MUL（dispatch id158 Currency Mul）'),
    0x53FB: ('CALL', 'KILL_STMT（dispatch id102 Kill，DOS AH=41）'),
    0x3C14: ('ARITH', 'FCMP_EQ_B（原誤名 SGN_FN：fxch+fcompp 雙 pop，je push -1，Single =）'),
    0x3C17: ('ARITH', 'FCMP_EQ_B（原誤名 SGN_FN：Single =）'),
    0x3C2A: ('ARITH', 'FCMP_NE_B（原誤名 SGN_FN：jne push -1，Single <>）'),
})

# --- 第二十五輪 A：Tier B/family/unknown 逐 token 定案（handler 靜態
# 反組譯+呼叫上下文；證據與推定邊界見 work_v25/a_stmt/report.md）---
VB2_LABELS.update({
    0x40BB: 'COERCE_VARIANT_DOUBLE_B',  # Variant->Double（FDIV 前，push tag5）
    0x046C: 'STORE_ARRAY_STRING',       # 同 VB3 046C 位元組全同，id31
    0x5B45: 'ARG_FRAME_CALL_B', 0x5BFF: 'ARG_FRAME_CLEANUP_B',
    0x5451: 'PRINT_SPC',                # al=61（al62=Tab 前一碼，Spc(n)）
    0x545F: 'MARK_PRINT_FRAME_B',       # push0,0 al=6f Print frame 開啟
    0x2CBB: 'LOAD_LOCAL_VARIANT',       # push local desc 4 words
    0x1A0C: 'MARK_VARIANT_DATE_B', 0x19FE: 'MARK_VARIANT_DATE_C',
    0x031B: 'LOAD_ARRAY_ELEM_DOUBLE', 0x03D8: 'STORE_ARRAY_ELEM_DOUBLE',
    0x0067: 'LOAD_ARRAY_ELEM_B', 0x0EFD: 'CURRENCY_FROM_DOUBLE',
    0x0E78: 'INT_TO_LONG', 0x0410: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x02BF: 'LOAD_ARRAY_ELEM_CURRENCY', 0x00C9: 'STORE_ARRAY_ELEM',
    0x037A: 'STORE_ARRAY_ELEM_CURRENCY',
    0x2C4C: 'LOAD_LOCAL_DOUBLE_B', 0x2F42: 'STORE_DESC_VARIANT_B',
    0x32C2: 'STORE_DESC_STRING_B', 0x31DE: 'LOAD_LOCAL_ADDR_B',
    0x5F10: 'LOAD_FIELD_VARIANT_B', 0x4D89: 'LOCAL_CLEANUP_OBJ_B',
    0x424E: 'MARK_VARIANT_TEST_B', 0x4258: 'MARK_VARIANT_TEST_C',
    0x425F: 'MARK_VARIANT_TEST_D', 0x4269: 'MARK_VARIANT_TEST_E',
    0x38DD: 'MARK_LONG_B', 0x3A62: 'MARK_LONG_VARIANT_B',
    0x3AC7: 'MARK_SINGLE_TEST_B', 0x3A2D: 'MARK_LONG_SINGLE_B',
    0x1168: 'PUSH_TYPE_8006_B', 0x114B: 'MARK_CURRENCY_DOUBLE_B',
    0x10E9: 'MARK_VARIANT_COERCE_B',
    # GUESS 定案
    0x392F: 'AND_LONG', 0x3940: 'LONG_OR',       # dword and/or 直讀
    0x40DC: 'VARIANT_IDIV_LONG',                  # 同 VB3 4276 形（首 farcall）
    0x4117: 'VARIANT_MOD_LONG',                   # 同 VB3 42B1 形（次 farcall）
    0x2E4F: 'STORE_DESC_STRING_B', 0x311A: 'STORE_DESC_STRING',
    0x666B: 'STORE_ELEM_STRING_B',                # [val,idx,base] id31
    0x68C6: 'STR_LONG_FN', 0x68CC: 'STR_SINGLE_FN', 0x68E4: 'STR_DOUBLE_FN',
    0x50D1: 'DIR_FN',                             # id86 裸入口（50CC 前綴形）
    0x39A4: 'LONG_LE_CMP',                        # Long cmp helper ja 形
})
VB3_SEMANTICS.update({
    0x4DEA: ('LOAD', 'LOAD_ARRAY_ELEM_OBJECT（operand=[dim,desc] 物件陣列元素）'),
    0x4C35: ('STORE', 'STORE_DESC_OBJECT_B（operand=desc 物件/字串指派）'),
    0x6942: ('CALL', 'ARG_FRAME_CLEANUP_B（operand=-2 引數框清理）'),
    0x6895: ('CALL', 'ARG_FRAME_CALL_B（operand=[-2,0] 引數框）'),
    0x686D: ('CALL', 'ARG_FRAME_CALL_B（引數框）'),
    0x6877: ('CALL', 'ARG_FRAME_CALL_B（引數框）'),
    0x6926: ('CALL', 'ARG_FRAME_CALL_B（引數框）'),
    0x692D: ('CALL', 'ARG_FRAME_CALL_B（引數框）'),
    0x6881: ('CALL', 'ARG_FRAME_CALL_B（引數框）'),
    0x6934: ('CALL', 'ARG_FRAME_CALL_B（引數框）'),
    0x6AE2: ('CALL', 'ARG_FRAME_CALL_C（operand=-8 引數框）'),
    0x6B1B: ('CALL', 'ARG_FRAME_CALL_C（operand=-8 引數框）'),
    0x233C: ('GRAPHICS', 'GRAPHICS_COORD_SINGLE_B（Circle 參數槽 3a）'),
    0x235E: ('GRAPHICS', 'GRAPHICS_COORD_SINGLE_C（Circle 參數槽 3e）'),
    0x3C4D: ('ARITH', 'SGN_LONG_B（Long 符號：jae push-1/inc）'),
    0x0F78: ('COERCE', 'MARK_DOUBLE_LONG_B（fistpl Double->Long）'),
    0x0AF4: ('CALL', 'UBOUND_FN_DIM（同 VB2 0AF4，call rel 差）'),
    0x03F6: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（同 VB2 03F6 位元組全同）'),
    0x01D4: ('STORE', 'STORE_ARRAY_ELEM（同 VB2 01D4 位元組全同）'),
    0x0E72: ('MARK', 'EXPR_MARK（同 VB2 0E72 位元組全同）'),
    0x0745: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（同 VB2 0745 位元組全同）'),
    0x0111: ('LOAD', 'LOAD_ARRAY_ELEM_LONG（同 VB2 0111 位元組全同）'),
    0x0452: ('STORE', 'STORE_ARRAY_TYPED（同 VB2 0452 位元組全同）'),
    0x0771: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（同 VB2 0771，段全域位址差）'),
    0x2E68: ('STORE', 'STORE_DESC_STRING_B（ax=0c 前綴 id31 desc 形）'),
    0x7610: ('CALL', 'STR_LONG_FN（dispatch id46 Str$ Long）'),
    0x7616: ('CALL', 'STR_SINGLE_FN（dispatch id48 Str$ Single）'),
    0x762E: ('CALL', 'STR_DOUBLE_FN（dispatch id47 Str$ Double）'),
    0x53CC: ('CALL', 'DIR_FN（dispatch id86 Dir$）'),
    0x3B1E: ('ARITH', 'LONG_LT_CMP（Long cmp helper jb 形）'),
    0x3B42: ('ARITH', 'LONG_GT_CMP（Long cmp helper ja 形）'),
    0x3B51: ('ARITH', 'LONG_EQ_CMP（Long cmp helper je 形）'),
    0x3B61: ('ARITH', 'LONG_NE_CMP（Long cmp helper je 反形）'),
    0x3DDB: ('ARITH', 'STR_GT_CMP（字串 cmp helper ja 形）'),
    0x3DE4: ('ARITH', 'STR_LT_CMP（字串 cmp helper jb 形）'),
    0x3A88: ('ARITH', 'ABS_LONG（dword Abs，溢位檢查）'),
})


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
    VB2_DISPATCH = {0x6C07, 0x6C1B, 0x6BEE, 0x6BF3,
                    0x6BDA, 0x6BDF, 0x6BE4, 0x6BE9}  # 第十三輪補齊 fld Single/Double、push Variant/Variant Double 入口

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
        if (self.version, token) in ((2, 0x1F53), (3, 0x1F6D)):
            # ON_GOTO_TABLE：operand=[表位元組數][目標位址...]，
            # handler lods ax 後 add si,ax 跳表 / mov si,[bx+si] 取目標
            return "jumptable"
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
        elif (w[7] & 0xFF) == 0x0C and w[27] in (0x0100, 0x0102) \
                and w[6] in _VB23_EXT_W6 and w[11] == w[10]:
            # 第二十四輪 B：w27=0x0102 變體（WallpaperManager 6 筆，
            # w18=6/w26=4；全 147 支放寬判準僅此 6 筆，無假陽性）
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
        # 第十三輪：描述子以 w13 鏈串連全域清單，模組段 = 自其 table
        # 起至下一模組 table 之前；段內非 ext 記錄依鏈序即程序描述子
        # （code_off 遞增、首筆 0）。舊「table+i*56 連續」假設在描述子
        # 亂序時（PIM/KINGCORN/3DXWD）對錯程序，call_unresolved 誤報。
        # 守衛：段內候選數 == 程序數且 code_off 首筆 0、嚴格遞增、
        # next_code_off 與次筆 code_off 相接，才用鏈序；否則退回舊法。
        others = {t for s, t in rel.items() if s != seg_idx}
        chain, cur, seen = [], table, set()
        while (cur is not None and cur != 0xFFFF and cur not in seen
               and cur + 56 <= len(seg3)):
            if chain and cur in others:
                break
            seen.add(cur)
            chain.append(cur)
            cur = struct.unpack_from("<28H", seg3, cur)[13]
        cand = [c for c in chain if c not in ext_recs]
        cand_w = [struct.unpack_from("<28H", seg3, c) for c in cand]
        chain_ok = (
            cnt > 0 and len(cand) == cnt and cand_w[0][12] == 0 and
            all(cand_w[i][12] < cand_w[i + 1][12] and
                cand_w[i][18] == cand_w[i + 1][12]
                for i in range(len(cand_w) - 1)))
        offs = cand if chain_ok else [table + i * 56 for i in range(cnt)]
        procs = []
        for i, off in enumerate(offs):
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


# --- 第十四輪 B：id2 模組 heap 模板控制項描述子 ---
def _vb23_id2_control_descriptors(blob):
    """解析 id2 模組 heap 模板記錄 [module_desc_off][size][0][30]
    + size bytes heap 初值影像（間接呼叫模板同格式，第十輪）。
    影像內控制項描述子三元組 [0x40xx 類別字][0x8000+index][0]，
    p-code heap operand = 三元組結尾（descriptor_off+6）。
    證據（work_v14/caption/report.md）：Noisy Label1/cmdDeal/
    cmdRegister、Hangem Label4、3DXWD Label1-5 等多例 index 與
    設計 caption/事件程序吻合；類別字與控制項類別相關
    （0x401c/4016/4017=Label、0x4022=CommandButton、
    0x4026=OptionButton，類別字本身只作證據附註）。
    回 {module_desc_off: {str(operand): {index, class_word,
    descriptor_off}}}，同 md 多模板者棄用（不猜）。"""
    if not blob:
        return {}
    found = {}
    for o in range(len(blob) - 8):
        md, size, c, d = struct.unpack_from("<4H", blob, o)
        if not (size and size % 2 == 0 and 20 <= size <= 16384
                and c == 0 and d == 30 and o + 8 + size <= len(blob)):
            continue
        dat = blob[o + 8:o + 8 + size]
        desc = {}
        for i in range(0, len(dat) - 5, 2):
            a, b, cc = struct.unpack_from("<3H", dat, i)
            if 0x4000 <= a < 0x4100 and 0x8000 < b < 0x8200 and cc == 0:
                desc[str(i + 6)] = {"index": b - 0x8000,
                                    "class_word": a,
                                    "descriptor_off": i}
        if desc:
            found.setdefault(md, []).append(desc)
    return {md: v[0] for md, v in found.items() if len(v) == 1}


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
            if not all(c.isalnum() or c in "._\\:" for c in name):
                break
            link = struct.unpack_from("<H", blob, pos + 1 + ln)[0]
            # 第二十四輪 B：DLL 名亦有 .exe/.drv/.vbx 與完整路徑形
            # （gdi.exe、c:\\test\\mhelp.vbx，ViaPrint 池截斷根因）
            _low = name.lower()
            is_dll = (name.endswith(".") or ".dll" in _low
                      or ".exe" in _low or ".drv" in _low
                      or ".vbx" in _low or "\\" in name
                      or ":" in name)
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


# --- 第十一輪 E：表單資源串流解析（與 vb1_gui.py _fp_* 共用同一套
# 證據，work_v11/form_preview/report.md；類別/幾何皆推定明標）---
_FP_CLASS_NAMES = {
    0x00: "PictureBox", 0x01: "Label", 0x02: "TextBox", 0x03: "Frame",
    0x04: "CommandButton", 0x05: "CheckBox", 0x06: "OptionButton",
    0x07: "ComboBox", 0x08: "ListBox", 0x09: "HScrollBar",
    0x0A: "VScrollBar", 0x0B: "Timer", 0x0C: "DriveListBox",
    0x0D: "DirListBox", 0x0E: "FileListBox", 0x0F: "Shape",
    0x10: "DriveListBox", 0x11: "DirListBox", 0x12: "FileListBox",
    0x13: "Menu", 0x14: "MDIForm", 0x16: "Shape",
    0x17: "Line", 0x18: "Image",
}
# 幾何 marker 預期值（依 class，樣本實測）
_FP_GEOM_MARKER = {0x00: 5, 0x01: 5, 0x02: 4, 0x03: 5, 0x04: 4, 0x05: 5,
               0x06: 5, 0x07: 4, 0x08: 4, 0x09: 2, 0x0A: 2,
               0x10: 4, 0x11: 4, 0x12: 4, 0x16: 4, 0x18: 3}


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
        sizes = {0x0F: 2, 0x12: 4, 0x13: 1, 0x14: 1, 0x15: 1,
                 0x17: 4, 0x18: 2, 0x19: 1}
        while i < len(tail):
            pid = tail[i]
            if pid == 0x11:             # PictureUp：<i32 len><payload>
                if i + 5 > len(tail):
                    break
                ln = struct.unpack_from("<i", tail, i + 1)[0]
                if ln < 0 or i + 5 + ln > len(tail):
                    break
                props[pid] = ln
                i += 5 + ln
                continue
            if pid not in sizes or i + 1 + sizes[pid] > len(tail):
                break
            props[pid] = int.from_bytes(
                tail[i + 1:i + 1 + sizes[pid]], "little")
            i += 1 + sizes[pid]
        autosize = props.get(0x14)
        mode = {1: "stretch", 2: "natural", 0: "crop-top-left"}.get(
            autosize, "crop-top-left")
        return dict(kind="ssribbon", mode=mode, autosize=autosize,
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
# 第二十四輪 B：SSRibbon PictureDn(18)/PictureDisabled(23) 與
# Label3D PictureUp/Down(27/28) 為 pic 型別（i32 長度+payload；
# 舊 i32 誤型使 SSRibbon 串流在 BMP payload 處走不完、EV 未解，
# PictureDn=382 恰等 payload 長度；Label3D 值 0 為無圖哨兵）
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
_fp_pt(["HScrollBar"], [19], "str")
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
# 第二十四輪 E 新盲測 InvMaze（VB1）: VBPICBTN.VBX 隨包 MODEL
# pprops 26 槽（0 Name/1 Index/2 Parent(-21)/3 BackColor/
# 4-7 Left..Height/8 Enabled/9 Visible/10 MousePointer(-12)/
# 11 Caption/12 FontName/18 DragMode(-22)/19 DragIcon(-23)/
# 20 TabIndex/21 (-25 未解)/22 Tag(-26)/23 PicUp/24 PicDown/
# 25 Stretch Boolean）; 型別由 17 條 PicBtn 串流整段走完定案
# （1 u16/3 color/4 geom8/8,9,10 u8/11 str/12 font/18 u8/
# 19 pic/20 u16/21 u8/22 str/23,24 pic/25 bool），修前
# 17/17 parse_error、修後 17/17 parse_ok（probe_picbtn2.log）。
# 同樣本 DirListBox prop25=TabStop、H/VScrollBar prop8=
# MousePointer（VB1 runtime propmap 序號）一併補齊:
# Dir/Drive TabStop=25、File TabStop=32、DragMode Dir/Drive=23
# File=30、ScrollBar DragMode=16/DragIcon=17/Tag=19。
_fp_pt(["VBX:PicBtn"], [1, 20], "u16")
_fp_pt(["VBX:PicBtn"], [3], "color")
_fp_pt(["VBX:PicBtn"], [4], "geom8")
_fp_pt(["VBX:PicBtn"], [8, 9, 10, 18, 21], "u8")
_fp_pt(["VBX:PicBtn"], [11, 22], "str")
_fp_pt(["VBX:PicBtn"], [12], "font")
_fp_pt(["VBX:PicBtn"], [19, 23, 24], "pic")
_fp_pt(["VBX:PicBtn"], [25], "bool")
_fp_pt(["HScrollBar", "VScrollBar"], [8, 16], "u8")
_fp_pt(["HScrollBar", "VScrollBar"], [17], "pic")
_fp_pt(["VScrollBar"], [19], "str")
_fp_pt(["DirListBox", "DriveListBox"], [23], "u8")
_fp_pt(["DirListBox", "DriveListBox"], [25], "bool")
_fp_pt(["FileListBox"], [30], "u8")
_fp_pt(["FileListBox"], [32], "bool")
_fp_pt(["VBX:MhTool"], [7, 8], "u8")
_fp_pt(["VBX:MhCommand"], [8, 9], "u8")
_fp_pt(["VBX:MhState"], [6, 7], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [6, 22], "u8")
_fp_pt(["VBX:SSFile", "VBX:SSDir"], [10, 11], "u8")
_fp_pt(["VBX:SSDrive"], [9, 10], "u8")
_fp_pt(["VBX:ImageMan"], [7, 17], "u8")
_fp_pt(["VBX:CurTimeCtl"], [8], "u8")
_fp_pt(["VBX:StatusBar"], [7], "u8")
_fp_pt(["VBX:MhSpread"], [8, 9], "u8")
_fp_pt(["VBX:MhFileList"], [6, 7], "u8")
_fp_pt(["VBX:MHChart"], [7, 21], "u8")
_fp_pt(["VBX:csPicture"], [22, 25], "u8")
_fp_pt(["VBX:VBMailslots"], [3], "u8")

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
_fp_pt(["VBX:MMControl"], [16, 18, 20, 21, 22, 23, 24, 25, 27, 29,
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
    "VBX:Mh3dButn": [{k: "pic" for k in
                      (32, 33, 34, 35, 40, 41, 42, 50)}],
    "VBX:MhCommand": [{23: "pic", 24: "pic"}],
    "VBX:Grid": [{39: "pic", 41: "u8"}],
    "VBX:GRAPH": [{48: "pic"}],
    "VBX:MhTool": [{32: "pic", 33: "pic", 34: "pic"}],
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
                    "VBX:PicBtn": 3}, "證實"),
    "fore_color": ({"Label": 4, "Frame": 4, "CheckBox": 4,
                    "OptionButton": 4, "Form": 4, "TextBox": 3,
                    "ListBox": 3, "ComboBox": 3, "DriveListBox": 3,
                    "DirListBox": 3, "FileListBox": 3,
                    "PictureBox": 4, "VBX:SSCommand": 3,
                    "VBX:SSFrame": 3, "VBX:SSCheck": 3,
                    "VBX:SSOption": 3, "VBX:SSPanel": 22}, "證實"),
    "border_color": ({"Shape": 3, "Line": 2}, "證實"),
    "fill_color": ({"Shape": 15, "PictureBox": 31, "Form": 30},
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
    "Shape": ("back_color", "border_color", "fill_color"),
    "Line": ("border_color",),
}
# 設計預設（runtime 屬性描述子 default 欄，VB1/2/3 同值）：
# 串流文法走完且槽位缺席 = 預設未儲存（稀疏序列化），非未解。
_FP_COLOR_DEFAULTS = {
    "back_color": (0x80000005, "#ffffff", "COLOR_WINDOW"),
    "fore_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "border_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "fill_color": (0, "#000000", "RGB(0,0,0)"),
}
# 第二十四輪 C：字型槽逐類定案（runtime propmap VB1/2/3 一致
# ＋VBX MODEL 序號；未列者預設 12）。vsPrinter FontName=14
# 型別未定案不入表（維持未解）。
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
                 "VBX:PicBtn": 12}  # PicBtn v24-E MODEL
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
                      "Shape": 1, "Line": 1}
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
    "PictureBox": (9, 10), "DirListBox": (9, 10),
    "DriveListBox": (9, 10), "FileListBox": (9, 10),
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
_FP_ALIGN_MAP = {"Label": (20, "證實"), "TextBox": (36, "推定"),
                 "VBX:SSCheck": (23, "證實"),
                 "VBX:SSOption": (23, "證實"),
                 "VBX:SSFrame": (22, "證實"),
                 "VBX:SSPanel": (36, "證實"),
                 "VBX:ctCHECK": (29, "證實"),
                 "VBX:BL3DPush": (27, "證實")}


def _fp_appearance(stream, class_name):
    """外觀屬性 dict（JSON 可序列化）：顏色/字型/邊框/對齊/
    Enabled/Visible/Default/Cancel/Value/TabIndex/ScaleMode/Tag，
    每欄附 confidence（證實/推定/未解）；缺值欄位為 None，
    不把預設值冒充解析值。props 原始值保留供判讀。"""
    props, ok, err = _fp_parse_props(stream, class_name)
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
    if cls == "VBX:MhCardDeck" and 18 in props:
        out["back_color"] = _fp_color_hex(props[18])
        out["back_color_raw"] = props[18]
        conf["back_color"] = "推定"
        out["back_color_source"] = "stored"
        out["color_classification"] = "stored"
    fpid = _FP_FONT_PROP.get(cls, 12)
    font = props.get(fpid)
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
    if cls in _FP_BORDER_MAP:
        pid, tier = _FP_BORDER_MAP[cls]
        out["border_style"] = props.get(pid)
        out["border_style_default"] = None
        if pid in props:
            conf["border_style"] = tier if ok else "推定"
            out["border_style_source"] = "stored"
        elif ok:
            # 文法走完＋槽位缺席＝預設未儲存（描述子預設證實）
            out["border_style_default"] = _FP_BORDER_DEFAULT[cls]
            conf["border_style"] = "預設證實"
            out["border_style_source"] = "default"
        else:
            conf["border_style"] = "未解"
            out["border_style_source"] = "none"
    else:
        out["border_style"] = None
        out["border_style_default"] = None
        out["border_style_source"] = "none"
        conf["border_style"] = "未解"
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
            out[_fld] = False
            conf[_fld] = "推定"
        else:
            out[_fld] = None
            conf[_fld] = "未解"
    if cls in _FP_ALIGN_MAP:
        pid, tier = _FP_ALIGN_MAP[cls]
        out["alignment"] = props.get(pid)
        conf["alignment"] = tier if pid in props else "未解"
    else:
        out["alignment"] = None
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
                out[_field] = True
                conf[_field] = "推定"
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
    out["back_style"] = props.get(31) if cls == "Label" else \
        (props.get(16) if cls == "Shape" else None)
    conf["back_style"] = ("證實" if ok else "推定") \
        if out["back_style"] is not None else "未解"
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
    out["scale_mode"] = props.get(25) if cls == "Form" else \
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
    out["border_width"] = props.get(14) if cls == "Shape" else \
        (props.get(12) if cls == "Line" else None)
    out["fill_style"] = props.get(17) if cls == "Shape" else \
        (props.get(29) if cls in ("Form", "PictureBox") else None)
    # MhThreed 顏色候選槽（角色未證，不指派欄位）
    out["color_candidates"] = {
        str(pid): _fp_color_hex(props[pid])
        for pid in (18, 19, 21, 22, 23, 24, 35)
        if cls == "VBX:MhThreed" and pid in props}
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
_FP_GEOM_EXTENSION_CLASSES = {"VBX:ClfFld100", "VBX:TxtWnd",
                              "VBX:HMeter", "VBX:Grid"}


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
    pids = _fp_geom_pids(class_name)
    present = [(p, props[p]) for p in pids if p in props]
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
    elif src.startswith("non-visual"):
        kind = "non-visual"
    else:
        kind = "none"
    anchored = _fp_anchored_geometry(stream, class_name) \
        if kind != "non-visual" else None
    if not geometry:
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


def _fp_zorder_evidence(controls):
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
            "confidence": "推定",
            "basis": ("記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),
        }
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
    """Shortcut code → 名稱（推定表；語料實測 code 見 report）。"""
    if not code:
        return None
    if 1 <= code <= 26:
        return "Ctrl+" + chr(ord("A") + code - 1)
    if 27 <= code <= 38:
        return f"F{code - 26}"
    if 39 <= code <= 50:
        return f"Ctrl+F{code - 38}"
    if 51 <= code <= 62:
        return f"Shift+F{code - 50}"
    if 63 <= code <= 74:
        return f"Shift+Ctrl+F{code - 62}"
    return {75: "Ctrl+Ins", 76: "Shift+Ins", 77: "Del",
            78: "Shift+Del", 79: "Alt+Bksp"}.get(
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
            "enabled_source": ("無 prop05（預設 True，推定）"
                               if prop05 is None else
                               f"prop05={prop05}"
                               "（Enabled stored 值，證實）"),
            "prop05_raw": prop05,
            "visible": (True if prop02 is None else bool(prop02)),
            "visible_source": ("無 prop02（預設 True，推定）"
                               if prop02 is None else
                               f"prop02={prop02}"
                               "（Visible stored 值，證實）"),
            "separator": separator, "has_children": has_children,
            "shortcut_code": shortcut,
            "shortcut": _fp_shortcut_name(shortcut),
            "array_index": arr, "prop02_raw": prop02,
            "caption_absent": caption_absent,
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
    out = dict(caption=None, caption_source=None, class_code=None,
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
    if out["class_name"] is None and stream[0] <= 0x20:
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
    # 第二十四輪 E：掃描漏圖（格式驗證不過，如 Daleks Picture2
    # pic 3782）以循序屬性位置補 payload；匯出 lost 2->0 目標。
    # _exp_stream_pictures 定義於匯出段，執行期查表。
    _supp = globals().get("_exp_stream_pictures")
    if _supp is not None and out["class_name"]:
        out["pictures"] = _supp(stream, out["class_name"],
                                out["pictures"])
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
                "VBX:FXLabel": 20}.get(out["class_name"])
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
        elif out["class_name"].startswith("VBX:SS"):
            out["caption"] = ""
            out["caption_source"] = (
                f"vbx-prop{_cap_pid}-absent-empty（推定）")
        else:
            out["caption_source"] = "prop00-absent-seq（未儲存）"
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
    while not _seq_done and i < limit - 2:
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
    if _anch and _fp_geom_plausible(_anch["vals"], form_geom) and (
            out["geometry"] is None
            or (_anch["parse_ok"] and _anch["unique_pid_table"]
                and list(_anch["vals"]) != list(out["geometry"]))):
        out["geometry"] = list(_anch["vals"])
        out["geometry_source"] = (
            "anchored-prop%s@%d（循序文法錨定）"
            % (_anch["pid"], _anch["offset"]))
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
    _fp_zorder_evidence(controls)
    head_pics = [_fp_picture_meta(p, with_payload=True)
                 for p in _fp_parse_form_head_pictures(blob[15 + ln:])]
    _head_end = min([c["record_off"] for c in controls
                     if c["record_off"] > 15 + ln]
                    or [seq_end if _zero_controls else area_end])
    # 第二十四輪 E：head 掃描僅前 512B，大 Picture（36118B）後
    # 的 Icon 被漏（Dare2Dream lost=1）；循序位置補齊。
    _supp = globals().get("_exp_stream_pictures")
    if _supp is not None:
        head_pics = _supp(blob[15 + ln:_head_end], "Form", head_pics)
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
        # 第二十三輪 E（真散裝 .FRM 驗證，AllTheTime302 ATTABOUT/
        # ATTSET 與同程式 exe blob 逐記錄對照）：header 末 byte 為
        # 名稱長度，exe 內恆 0（名稱在名稱 RCDATA），散裝 IDE 存檔
        # 為控制項真名長度、名稱緊接 header 後、串流在其後。
        # hdr 7：+6=name_len；hdr 9（陣列）：+6=arr,+7=0,+8=name_len。
        name_len = blob[i + hdr - 1] if i + hdr <= actual else 0
        rec_name = None
        stream_off = i + hdr
        if name_len and stream_off + name_len <= i + total:
            raw_name = blob[stream_off:stream_off + name_len]
            if _fp_printable(raw_name):
                rec_name = raw_name.decode("latin1")
                stream_off += name_len
            else:
                name_len = 0
        recs.append(dict(off=i, mark=mark, sub=sub, total=total, index=idx,
                         flag=flag, array_index=arr, pops_before=_pops,
                         parent_pos=_parent, depth=_depth, name=rec_name,
                         stream=blob[stream_off:i + total]))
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

_VB23_STD_EVENTS = {
 2: {
  'Form': ['DragDrop', 'DragOver', 'LinkClose', 'LinkError', 'LinkExecute', 'LinkOpen', 'Load', 'Resize', 'Unload', 'QueryUnload', 'Activate', 'Deactivate', 'Click', 'DblClick', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Paint'],
  'CheckBox': ['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'ComboBox': ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'DropDown', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'CommandButton': ['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'DirListBox': ['Change', 'Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'DriveListBox': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'FileListBox': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'PathChange', 'PatternChange'],
  'Frame': ['DragDrop', 'DragOver'],
  'HScrollBar': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'Scroll'],
  'Label': ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'LinkClose', 'LinkError', 'LinkOpen', 'MouseDown', 'MouseMove', 'MouseUp', 'LinkNotify'],
  'ListBox': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'Menu': ['Click'],
  'OptionButton': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'PictureBox': ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LinkClose', 'LinkError', 'LinkOpen', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Paint', 'LinkNotify', 'Resize'],
  'TextBox': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LinkClose', 'LinkError', 'LinkOpen', 'LostFocus', 'LinkNotify'],
  'Timer': ['Timer'],
  'VScrollBar': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'Scroll'],
  'Image': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp'],
 },
 3: {
  'Form': ['DragDrop', 'DragOver', 'LinkClose', 'LinkError', 'LinkExecute', 'LinkOpen', 'Load', 'Resize', 'Unload', 'QueryUnload', 'Activate', 'Deactivate', 'Click', 'DblClick', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Paint'],
  'CheckBox': ['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'ComboBox': ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'DropDown', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'CommandButton': ['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'DirListBox': ['Change', 'Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'DriveListBox': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'],
  'FileListBox': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'PathChange', 'PatternChange'],
  'Frame': ['DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp', 'Click', 'DblClick'],
  'HScrollBar': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'Scroll'],
  'Label': ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'LinkClose', 'LinkError', 'LinkOpen', 'MouseDown', 'MouseMove', 'MouseUp', 'LinkNotify'],
  'ListBox': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'Menu': ['Click'],
  'OptionButton': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'],
  'PictureBox': ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LinkClose', 'LinkError', 'LinkOpen', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Paint', 'LinkNotify', 'Resize'],
  'TextBox': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LinkClose', 'LinkError', 'LinkOpen', 'LostFocus', 'LinkNotify', 'MouseDown', 'MouseMove', 'MouseUp', 'Click', 'DblClick'],
  'Timer': ['Timer'],
  'VScrollBar': ['Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'Scroll'],
  'Data': ['Error', 'Reposition', 'Validate', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp'],
  'Image': ['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp'],
 },
}
_VB23_VBX_EVENTS = {
 'BL3DPanel': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'KeyDown', 'KeyPress', 'KeyUp', 'MouseDown', 'MouseMove', 'MouseUp']],
 'BL3DPush': [['MouseMove', 'Click', 'ButtonDown', 'ButtonUp']],
 'BLCtl3D': [[]],
 'BLFormEx': [[('Msg', [1, 1, 2, 6, 1])]],
 'CGroupBox': [['Clicked', 'GotFocus', 'LostFocus']],
 'CSFORM': [['AppActivate', 'AppDeactivate', 'Move', 'TimeChange', ('WinIniChange', [6]), ('DevModeChange', [6]), 'FontChange', ('MaxInfo', [2, 2, 2, 2]), ('TrackInfo', [2, 2, 2, 2]), 'SysColorChange', ('PrintQueue', [1]), ('SysMenuClick', [1]), ('UserMsg', [1, 1, 2, 1, 2]), ('RegisteredMsg', [1, 1, 2, 1, 2]), ('MouseEnter', [1, 6, 6]), ('MenuBrowse', [6]), ('CtlNotify', [1, 1]), ('CtlColor', [1, 1, 1, 1, 1]), 'ClipBoardChange', 'PaintIcon', ('Compacting', [2]), 'Change', ('DropFiles', [1, 3, 3, 1]), ('PowerSuspend', [1]), 'PowerRestore', 'FMDragEnter', 'FMDragLeave', ('Moving', [2, 2, 1])]],
 'CSPict': [[('DropFiles', [1, 3, 3, 1]), ('UserMsg', [1, 1, 2, 1, 2]), ('RegisteredMsg', [1, 1, 2, 1, 2]), ('MouseEnter', [1, 6, 6]), ('CtlNotify', [1, 1]), ('CtlColor', [1, 1, 1, 1, 1]), 'ClipBoardChange', 'Change', 'FMDragEnter', 'FMDragLeave']],
 'CommDlg': [['Load']],
 'ContextHelp': [[('ControlClick', [2, 2])]],
 'Ctl3D': [[]],
 'DBPush': [['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseMove', 'MouseDown', 'MouseUp']],
 'DBTTip': [[('Popup', [6, 1, 1, 6, 3, 3])]],
 'DragDrop': [[('Drop', [2, 2])]],
 'Editor': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', ('KeyPress', [1]), 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', ('FindWordBreak', [2, 2, 2, 2]), ('SelChange', [2, 2, 2, 2, 1]), ('TopYChange', [2]), ('CaretChange', [2, 2]), 'Change', ('SearchReplaceConfirm', [1]), ('BeginMessage', [2, 1, 1, 1, 2, 1]), ('ProcessMessage', [2, 1, 1, 1, 2, 2]), ('EndMessage', [2, 1, 1, 1, 2]), ('CountChange', [2]), 'LinkError', 'LinkOpen', 'LinkClose', 'LinkNotify']],
 'GRAPH': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Gauge': [['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Graph': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Grid': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', ('KeyDown', [1, 1]), 'KeyPress', ('KeyUp', [1, 1]), 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'RowColChange', 'SelChange']],
 'HMeter': [['DragDrop', 'DragOver']],
 'ImageMan': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', ('MouseDown', [1, 1, 3, 3]), ('MouseMove', [1, 1, 3, 3]), ('MouseUp', [1, 1, 3, 3]), 'Paint', ('Scroll', [3, 3]), ('Select', [3, 3, 3, 3]), ('Status', [3]), 'LinkClose', 'LinkError', 'LinkNotify', 'LinkOpen']],
 'Init': [[]],
 'Label3D': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseUp']],
 'MDIChild': [['Activate', 'Close', 'Deactivate', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp', 'Resize']],
 'MMControl': [[('BackClick', [1]), ('BackCompleted', [2]), 'BackGotFocus', 'BackLostFocus', ('Done', [1]), 'DragDrop', 'DragOver', ('EjectClick', [1]), ('EjectCompleted', [2]), 'EjectGotFocus', 'EjectLostFocus', ('NextClick', [1]), ('NextCompleted', [2]), 'NextGotFocus', 'NextLostFocus', ('PauseClick', [1]), ('PauseCompleted', [2]), 'PauseGotFocus', 'PauseLostFocus', ('PlayClick', [1]), ('PlayCompleted', [2]), 'PlayGotFocus', 'PlayLostFocus', ('PrevClick', [1]), ('PrevCompleted', [2]), 'PrevGotFocus', 'PrevLostFocus', ('RecordClick', [1]), ('RecordCompleted', [2]), 'RecordGotFocus', 'RecordLostFocus', 'StatusUpdate', ('StepClick', [1]), ('StepCompleted', [2]), 'StepGotFocus', 'StepLostFocus', ('StopClick', [1]), ('StopCompleted', [2]), 'StopGotFocus', 'StopLostFocus']],
 'MeterBar': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Mh3dButn': [['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Mh3dCalendar': [['Click', 'DayChange', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MonthChange', 'MouseDown', 'MouseMove', 'MouseUp', 'YearChange']],
 'Mh3dCommand': [['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Mh3dLabel': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Mh3dMenu': [['Closed']],
 'MhCallBack': [[('GetMessageHook', [1, 1, 1, 2]), ('KeyboardHook', [1, 2]), ('MsgFilterHook', [1, 1, 1, 2]), ('SysMsgFilterHook', [1, 1, 1, 2])]],
 'MhCardDeck': [['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'MhCommand': [['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'MhFlip': [['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'MhGauge': [['Change', 'Click', 'Close', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Move', 'Resize']],
 'MhHScroll': [[('Change1', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'MhHistograph': [['Change', 'DragDrop', 'DragOver', 'GotFocus', 'LostFocus']],
 'MhInput': [[('AutoTerminate', [1]), 'Change', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LinkClose', ('LinkError', [1]), ('LinkOpen', [1]), 'LostFocus']],
 'MhIntInput': [['Change', 'DragDrop', 'DragOver', 'GotFocus', 'InvalidEntry', ('InvalidSetText', [1, 6]), 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'LinkClose', 'LinkError', 'LinkNotify', 'LinkOpen', 'Click', 'DblClick', 'MouseDown', 'MouseMove', 'MouseUp']],
 'MhInvisible': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'MhMDI': [['Activate', 'Click', 'Close', 'DblClick', 'Deactivate', 'DragDrop', 'DragOver', 'GotFocus', 'HScrollChange', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Resize', 'VScrollChange']],
 'MhMultiple': [['Change', 'Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'MhState': [['Change', 'Click', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'MhStretch': [['LinkResize', 'MouseDown', 'MouseUp', 'Resize']],
 'MhTagBox': [['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp'], ['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'TopIndexChange']],
 'MhThreed': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp']],
 'MhTimer': [['Timer']],
 'MhTool': [['Click', 'Close', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'MhVScroll': [[('Change1', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'MsgBlaster': [[('Message', [1, 1, 2, 2])]],
 'MsgHook': [[('Message', [1, 1, 2, 2])]],
 'OleClient': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', ('Updated', [1])]],
 'PicBtn': [[('Click', [6]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'PictureClip': [[]],
 'SSCheck': [[('Click', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'], [('Click', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'SSCombo': [['Change', 'Click', 'DblClick', 'DragDrop', 'DragOver', 'DropDown', 'GotFocus', ('KeyDown', [1, 1]), ('KeyPress', [1]), 'KeyUp', 'LostFocus']],
 'SSCommand': [['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'], ['Click', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'SSDir': [['Change', 'Click', 'DragDrop', 'DragOver', 'GotFocus', ('KeyDown', [1, 1]), 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', ('TopIndexChange', [1])]],
 'SSDrive': [['Change', 'DragDrop', 'DragOver', 'GotFocus', ('KeyDown', [1, 1]), 'KeyPress', 'KeyUp', 'LostFocus']],
 'SSFile': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', ('KeyDown', [1, 1]), 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'PathChange', 'PatternChange', ('TopIndexChange', [1])]],
 'SSFrame': [['DragDrop', 'DragOver'], ['DragDrop', 'DragOver', 'Click', 'DblClick', 'MouseDown', 'MouseMove', 'MouseUp']],
 'SSList': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', ('KeyDown', [1, 1]), ('KeyPress', [1]), 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', ('TopIndexChange', [1])]],
 'SSMenu': [[('FunctionKeyPressed', [1, 6]), ('ItemSelected', [6])]],
 'SSOption': [[('Click', [1]), ('DblClick', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus'], [('Click', [1]), ('DblClick', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp']],
 'SSPanel': [['DragDrop', 'DragOver'], ['DragDrop', 'DragOver', 'Click', 'DblClick', 'MouseDown', 'MouseMove', 'MouseUp']],
 'SSRadio': [[('Click', [1]), ('DblClick', [1]), 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus']],
 'SSRibbon': [[('Click', [1]), 'DragDrop', 'DragOver'], [('Click', [1]), 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp']],
 'Spin': [['Change', 'DragDrop', 'DragOver']],
 'SpinButton': [['DragDrop', 'DragOver', 'SpinDown', 'SpinUp']],
 'ToolButton': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp']],
 'VBAScroll': [['ScrollHorizontal', 'ScrollVertical']],
 'VBIO': [[]],
 'VBMailslots': [[]],
 'VBMsg': [[('WindowMessage', [1, 1, 1, 2, 2, 1]), ('WindowDestroyed', [1])]],
 'VideoSoftElastic': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'RealignFrame', 'ResizeChildren']],
 'VideoSoftIndexTab': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'KeyDown', 'KeyPress', 'KeyUp', 'LostFocus', 'MouseDown', 'MouseMove', 'MouseUp', 'Scroll', ('Switch', [1, 1, 1])]],
 'ccMouseWatch': [[('WndDblClick', [1, 1]), ('WndMouseDown', [1, 1, 1, 1]), ('WndMouseMove', [1, 1, 1, 1]), ('WndMouseUp', [1, 1, 1, 1])]],
 'ctCHECK': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'GotFocus', 'LostFocus', 'MouseMove', 'MouseDown', 'MouseUp', 'KeyDown', 'KeyPress', 'KeyUp', ('ChangeValue', [1])]],
 'vsDraw': [['Click', 'DblClick', 'DragDrop', 'DragOver', ('MouseDown', [1, 1, 3, 3]), ('MouseMove', [1, 1, 3, 3]), ('MouseUp', [1, 1, 3, 3])]],
 'vsInForm': [[('ClickLButton', [1]), ('ClickRButton', [1]), ('DblClickLButton', [1]), ('DblClickRButton', [1]), 'DblClickCaption', 'NewClipboardData', 'DropFile', 'Move', 'Resize']],
 'vsPrinter': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'KeyDown', 'KeyPress', 'KeyUp', 'MouseDown', 'MouseMove', 'MouseUp', 'StartDoc', 'NewLine', 'NewColumn', 'NewPage', ('NewTableCell', [1, 1, 6]), 'EndPage', 'EndDoc', 'Error', 'ResetDC']],
 'vsViewPort': [['Click', 'DblClick', 'DragDrop', 'DragOver', 'MouseDown', 'MouseMove', 'MouseUp', 'Scroll']],
}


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
    if len(stream) >= 2 and stream[-2:] == b"\xff\x00":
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


def _vb23_parse_form_details(ne, version, forms, desc_owner):
    """為 forms 補 caption/幾何/控制項記錄/事件參照（原地更新並回傳）。
    控制項記錄鏈 [01|03][len][00 00 00][index][00][串流]，總長 len+1；
    事件參照 = 串流尾段 ff<count> + count*u16 處理器陣列
    （index=eventmap 序號，值=proc_desc_off+1，0=無處理器；
    第二十三輪 B 定案，含表單本體 ff17 尾段）。"""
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
        # 第十一輪 E：表單 head 串流解析（caption 限幾何前、幾何
        # 05+4×i32），補回舊法漏掉的表單幾何；舊法作 fallback
        _cap, form_geom = _fp_parse_form_head(head)
        # 第十七輪 B：caption 只取 head 幾何前 ff00 槽；舊
        # _vb23_form_strings(head[:400]) fallback 會跨入控制項區
        # 抓第一個控制項 caption 冒充表單 caption（語料 40/67
        # 假值，如 RestartForm='3'），刪除。缺席=None 未儲存。
        form["caption"] = _cap
        form["caption_source"] = (
            "ff00-head（幾何前 caption 槽）" if _cap is not None
            else "prop00-absent（未儲存，設計值未證）")
        if form_geom is None:
            m = re.search(rb"\x05(.{16})", head[:300], re.S)
            if m:
                vals = struct.unpack("<4I", m.group(1))
                if all(v <= 60000 for v in vals) and vals[2] > 0:
                    form_geom = list(vals)
        form["geometry"] = form_geom

        # 第十二輪 C：循序記錄鏈（u24 len/陣列元素/選單/VBX），
        # 舊 header_at 鏈漏 >255 記錄與陣列實例，座標率失真
        best, _anoms, _s, _a, _e = _fp_parse_vb23_record_list(blob)
        controls, events = [], []
        for r in best:
            if r["index"] is None:
                continue
            idx = r["index"]
            name = (form["controls"][idx - 1]
                    if 1 <= idx <= len(form["controls"]) else None)
            info = _fp_parse_control_stream(r["stream"], form_geom)
            cls = ((info["class_name"] + "（推定）")
                   if info["class_name"]
                   else _vb23_classify_control(r["stream"]))
            controls.append({
                "index": idx, "array_index": r["array_index"],
                "mark": r["mark"], "sub": r["sub"], "name": name,
                "caption": info["caption"],
                "caption_source": info.get("caption_source"),
                "class_guess": cls, "class_code": info["class_code"],
                "geometry": info["geometry"],
                "geometry_source": info.get("geometry_source"),
                "geometry_evidence": info.get("geometry_evidence"),
                "outside_form": info.get("outside_form", False),
                "menu": info.get("menu"), "vbx": info.get("vbx"),
                "pops_before": r.get("pops_before") or 0,
                "line_points": info.get("line_points"),
                "pictures": [{k: v for k, v in p.items()
                              if k != "payload"}
                             for p in info.get("pictures") or []],
                "picture_mode": info.get("picture_mode"),
                "font": info["font"],
                "font_detail": info.get("font_detail"),
                "appearance": info.get("appearance"),
                "z_index": len(controls),
                "record_off": r["off"]})
            # 第二十三輪 B：事件尾段 ff<count>+處理器陣列（index=
            # eventmap 序號）；舊 ff 掃描只抓第一筆且圖片資料假命中。
            _tail = _vb23_tail_entries(r["stream"])
            if _tail and _tail[0]:
                _cnt, _vals = _tail
                _evlist = _vb23_event_list(version, cls, _cnt)
                _valid = all(v == 0 or v - 1 in desc_owner
                             for v in _vals)
                if _valid or _evlist is not None:
                    for _ei, v in enumerate(_vals):
                        if not v or v - 1 not in desc_owner:
                            continue
                        seg_idx, proc_idx = desc_owner[v - 1]
                        if _evlist is not None and _ei < len(_evlist):
                            _ename, _ptypes = _evlist[_ei]
                            _esrc = ("證實（尾段 index + runtime/VBX "
                                     "MODEL 事件表）")
                        else:
                            _ename, _ptypes = f"event_idx{_ei}", None
                            _esrc = "未解（類別事件表未對照，index 明標）"
                        events.append({
                            "form": form["name"], "control_index": idx,
                            "array_index": r["array_index"],
                            "control": name, "caption": info["caption"],
                            "class_guess": cls, "ff": _cnt,
                            "event_index": _ei, "event": _ename,
                            "param_types": _ptypes,
                            "event_name_source": _esrc,
                            "desc_off": v - 1, "seg": seg_idx,
                            "proc_index": proc_idx,
                            "menu": info["class_name"] == "Menu",
                            "is_form": False})
        # 第二十三輪 B：表單本體事件尾段（head 尾 ff17+23 筆，
        # 或 ff00 無事件）；舊版完全漏掉 Form_Load 等表單事件。
        if _s >= 48 and blob[_s - 48:_s - 46] == b"\xff\x17":
            _fvals = [struct.unpack_from("<H", blob, _s - 46 + 2 * k)[0]
                      for k in range(23)]
            _fev = _vb23_event_list(version, "Form", 23)
            for _ei, v in enumerate(_fvals):
                if not v or v - 1 not in desc_owner:
                    continue
                seg_idx, proc_idx = desc_owner[v - 1]
                _ename, _ptypes = _fev[_ei]
                events.append({
                    "form": form["name"], "control_index": 0,
                    "array_index": None, "control": form["name"],
                    "caption": form.get("caption"),
                    "class_guess": "Form", "ff": 23,
                    "event_index": _ei, "event": _ename,
                    "param_types": _ptypes,
                    "event_name_source": ("證實（表單尾段 index + "
                                          "runtime Form eventmap）"),
                    "desc_off": v - 1, "seg": seg_idx,
                    "proc_index": proc_idx, "menu": False,
                    "is_form": True})
        # 控制項陣列：同 index 多記錄共用處理器，去重綁定並標
        # is_array（簽名首參數 Index As Integer）。
        _idx_counts = {}
        for _c in controls:
            _idx_counts[_c["index"]] = _idx_counts.get(_c["index"], 0) + 1
        _seen_ev, _dedup = set(), []
        for _e in events:
            _e["is_array"] = bool(
                _e.get("array_index") is not None
                or _idx_counts.get(_e.get("control_index"), 0) > 1)
            _key = (_e.get("control_index"), _e.get("event_index"),
                    _e["desc_off"])
            if _key in _seen_ev:
                continue
            _seen_ev.add(_key)
            _dedup.append(_e)
        events = _dedup
        # 第十四輪 D：選單階層（pop 前綴 + has_children 演算法）
        _menus = [c for c in controls if c.get("menu")]
        _levels, _parents = _fp_menu_levels([
            {"has_children": c["menu"].get("has_children"),
             "pops_before": c.get("pops_before") or 0} for c in _menus])
        for _c, _lv, _par in zip(_menus, _levels, _parents):
            _c["menu_level"] = _lv
            _c["menu_parent"] = (_menus[_par]["name"]
                                 if _par is not None else None)
        form["control_records"] = controls
        for _zi, _ctl in enumerate(controls):
            _ctl.setdefault("z_index", _zi)
        _fp_zorder_evidence(controls)  # 第十五輪 E
        form["geometry_evidence"] = _fp_form_geometry_evidence(
            head, blob[15:_s], form_geom)
        form["appearance"] = _fp_appearance(blob[15:_s], "Form")
        form["events"] = events
        form["pictures"] = [_fp_picture_meta(p)
                            for p in _fp_parse_form_head_pictures(head)]
    for form in forms:
        form.setdefault("caption", None)
        form.setdefault("geometry", None)
        form.setdefault("control_records", [])
        form.setdefault("events", [])
        form.setdefault("pictures", [])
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
        if oplen == "jumptable":
            if pos + 4 > len(code):
                return insns, pos
            tbl = struct.unpack_from("<H", code, pos + 2)[0]
            oplen = 2 + tbl
            if tbl % 2 or pos + 2 + oplen > len(code):
                return insns, pos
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
    "FCMP_LT": "<", "FCMP_GE": ">=", "FCMP_LE": "<=",
    "FCMP_EQ_B": "=", "FCMP_NE_B": "<>", "FCMP_EQ": "=", "FCMP_NE": "<>", "VARIANT_ADD": "+", "VARIANT_SUB": "-",
    "VARIANT_MUL": "*",
    # 第九輪：Variant 比較/邏輯族（handler jcc/or/xor 定案）
    "VARIANT_EQ_CMP": "=", "VARIANT_NE_CMP": "<>",
    "VARIANT_LE_CMP": "<=", "VARIANT_LT_CMP": "<",
    "VARIANT_GE_CMP": ">=", "VARIANT_GT_CMP": ">",
    "VARIANT_OR": "Or", "VARIANT_XOR": "Xor",
    "VARIANT_EQV": "Eqv", "VARIANT_IMP": "Imp",
    # 第十輪長尾 Tier A
    "MOD_INT": "Mod", "DIV_INT": "\\", "ADD_LONG": "+",
    "SUB_LONG": "-", "AND_LONG": "And", "STR_EQ": "=", "STR_NE": "<>",
    "VARIANT_DIV": "/", "VARIANT_CONCAT": "&",
    "CMP_GT_INT_B": ">", "CMP_NE_INT_B": "<>",
    "VARIANT_EQ_CMP_B": "=",
    "CMP_GE_INT_B": ">=", "CMP_LE_INT_B": "<=",
    "CURRENCY_ADD_ID155": "+",
}
_VB23_BINOP_WIDTH = {"ADD_LONG": 2, "SUB_LONG": 2, "AND_LONG": 2,
                     "VARIANT_DIV": 3, "VARIANT_CONCAT": 3,
                     "FDIV_SINGLE": 2, "FADD_SINGLE": 2,
                     "FMUL_SINGLE": 2, "STR_CONCAT": 2}
# 第十三輪盲測 B binop 補充（handler dword and/or、Long 比較本體）
_VB23_BINOPS.update({"VARIANT_AND": "And", "VARIANT_OR_B": "Or",
                     "LONG_OR": "Or", "LONG_GE_CMP": ">=",
                     "LONG_LT_CMP": "<", "LONG_GT_CMP": ">",
                     "LONG_EQ_CMP": "=", "LONG_NE_CMP": "<>",
                     "STR_GT_CMP": ">", "STR_LT_CMP": "<"})
_VB23_BINOP_WIDTH.update({"LONG_OR": 2})
# 第二十輪 A：Long 乘除（farcall 目標+上下文）、字串比較 jcc 方向
_VB23_BINOPS.update({"LONG_LE_CMP": "<=", "LONG_MUL": "*", "LONG_DIV": "\\",
                     "STR_GE_CMP": ">=", "STR_LE_CMP": "<="})
_VB23_BINOP_WIDTH.update({"LONG_MUL": 2, "LONG_DIV": 2})
_VB23_IDENTITY_PREFIX = ("TAG_", "TYPE_DESC", "PUSH_TYPE", "EXPR_MARK",
                         "BREAK_CHECK", "ARG_FRAME_", "SINGLE_ARG_FRAME",
                         "END_SELECT_CLEANUP", "DO_MARK", "END_MARK_KIND",
                         "MARK_2F",
                         "END_MARK", "MARK_", "NOP", "COERCE_DISPATCH",
                         "INT_TO_", "SINGLE_TO_",
                         "VARIANT_DISPATCH", "STMT_MARK", "PROC_EPILOGUE",
                         "PROC_CLEANUP", "END_PROC", "LOCAL_CLEANUP",
                         "END_STMT", "BOS", "PRECISION_",
                         "STMT_ENTRY_VAR", "LONG_TO_",
                         "DOUBLE_ARG_FRAME", "FCOMPP_CLEANUP", "FXCH")
# 屬性 get/set/resolve（descriptor kind 定案）：
# 設定 kind 0x12、取值 kind 0x11 dispatch 8、參照解析 kind 0x11
_VB23_PROP_GET = {"GET_PROP_DISPATCH", "GET_PROP_DESC_B"}
_VB23_PROP_SET = {"SET_PROP_DISPATCH", "SET_PROP_DESC"}
_VB23_PROP_RESOLVE = {"RESOLVE_PROP_DESC", "RESOLVE_PROP_DESC_B"}
_VB23_ARRAY_LOAD_TOKENS = {0x006A, 0x007E, 0x0609, 0x0425, 0x050F}
_VB23_ARRAY_STORE_TOKENS = {0x00CC, 0x00E0, 0x024A, 0x0481, 0x00A1,
                           0x00B7, 0x01E9, 0x025E, 0x0572, 0x009E, 0x00B4}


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
_VB23_DUAL_RE = re.compile(
    r"^If \((.*)\) Then GoTo @(0x[0-9a-fA-F]+) Else GoTo "
    r"@(0x[0-9a-fA-F]+)$")
_VB23_WHILE_RE = re.compile(
    r"^(While|Do While) \((.*)\) ' exit @(0x[0-9a-fA-F]+)$")
_VB23_WEND_RE = re.compile(r"^(Wend|Loop) ' head @(0x[0-9a-fA-F]+)$")
_VB23_LOOPCOND_RE = re.compile(
    r"^Loop (While|Until) \((.*)\) ' kind([0-9a-f]+) "
    r"head @(0x[0-9a-fA-F]+)$")
_VB23_TRUEJUMP_RE = re.compile(
    r"^If \((.*)\) Then GoTo @(0x[0-9a-fA-F]+) "
    r"' kind([0-9a-f]+) 真跳$")
_VB23_EXIT_RE = re.compile(r"^Exit ' kind3c -> @(0x[0-9a-fA-F]+)$")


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
            elif _VB23_DUAL_RE.match(part):
                dm = _VB23_DUAL_RE.match(part)
                node.update(kind="select_dual", cond=dm.group(1),
                            true_off=int(dm.group(2), 16),
                            target_off=int(dm.group(3), 16))
            elif _VB23_WHILE_RE.match(part):
                wm = _VB23_WHILE_RE.match(part)
                node.update(kind="while_head", cond=wm.group(2),
                            target_off=int(wm.group(3), 16),
                            var=wm.group(1))
            elif _VB23_WEND_RE.match(part):
                wm = _VB23_WEND_RE.match(part)
                node.update(kind="wend", var=wm.group(1),
                            target_off=int(wm.group(2), 16))
            elif _VB23_LOOPCOND_RE.match(part):
                lm = _VB23_LOOPCOND_RE.match(part)
                node.update(kind="loop_tail_cond", var=lm.group(1),
                            cond=lm.group(2), loop_kind=lm.group(3),
                            target_off=int(lm.group(4), 16))
            elif _VB23_TRUEJUMP_RE.match(part):
                tm = _VB23_TRUEJUMP_RE.match(part)
                node.update(kind="true_jump", cond=tm.group(1),
                            target_off=int(tm.group(2), 16),
                            loop_kind=tm.group(3))
            elif _VB23_EXIT_RE.match(part):
                node.update(kind="exit_branch",
                            target_off=int(_VB23_EXIT_RE.match(part).group(1), 16))
            elif part.startswith("Select Case "):
                node["kind"] = "select_case"
            elif part.startswith("' FOR") or part.startswith("' NEXT"):
                node["kind"] = "for_comment"
            if node["kind"] in ("if_goto", "goto", "select_case",
                                "for_comment", "for_line", "next_line",
                                "select_dual", "while_head", "wend",
                                "loop_tail_cond", "true_jump",
                                "exit_branch"):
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
        if node.get("true_off") is not None:
            node["true_target"], node["true_kind"] = resolve(
                node["true_off"])
        else:
            node["true_target"], node["true_kind"] = None, None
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

    # 第十二輪 D：迴圈區間（For/While/DoWhile/Do尾條件/DoUntil/Do）
    loop_ranges = []
    _for_stack = []
    for _i, _nd in enumerate(nodes):
        if _nd["kind"] == "for_line":
            _for_stack.append(_i)
        elif _nd["kind"] == "next_line" and _for_stack:
            _h = _for_stack.pop()
            loop_ranges.append({"kind": "For", "head": _h, "tail": _i,
                                "exit": _i + 1})
    for _i, _nd in enumerate(nodes):
        if _nd["kind"] == "while_head" and _nd["target"] is not None:
            loop_ranges.append({"kind": _nd["var"], "head": _i,
                                "tail": _nd["target"] - 1,
                                "exit": _nd["target"]})
        elif _nd["kind"] == "loop_tail_cond" and \
                _nd["target"] is not None:
            loop_ranges.append({"kind": "DoTail" + _nd["var"],
                                "head": _nd["target"], "tail": _i,
                                "exit": _i + 1})
        elif _nd["kind"] == "true_jump" and \
                _nd.get("loop_kind") == "4c":
            _tails = [_j for _j, _x in enumerate(nodes)
                      if _x["kind"] == "wend" and _x["var"] == "Loop"
                      and _x["target"] == _i]
            if _tails and _nd["target"] == _tails[0] + 1:
                loop_ranges.append({"kind": "DoUntil", "head": _i,
                                    "tail": _tails[0],
                                    "exit": _nd["target"]})
    _claimed_tails = {r["tail"] for r in loop_ranges}
    for _i, _nd in enumerate(nodes):
        if _nd["kind"] == "wend" and _nd["var"] == "Loop" and \
                _i not in _claimed_tails and _nd["target"] is not None:
            loop_ranges.append({"kind": "Do", "head": _nd["target"],
                                "tail": _i, "exit": _i + 1})
    def _range_ok(r):
        if not (0 <= r["head"] < r["tail"] < n):
            return False
        for _j, _nd in enumerate(nodes):
            for _t in (_nd["target"], _nd.get("true_target")):
                if _t is not None and r["head"] < _t < r["tail"] and \
                        not (r["head"] <= _j <= r["tail"]):
                    return False
        return True
    do_by_head = {}
    for r in loop_ranges:
        if r["kind"] in ("Do", "DoTailWhile", "DoTailUntil") and \
                _range_ok(r):
            do_by_head.setdefault(r["head"], r)
    do_until_by_head = {r["head"]: r for r in loop_ranges
                        if r["kind"] == "DoUntil" and _range_ok(r)}
    active_do = set()
    def exit_text(i, node):
        tgt = node["target"]
        cands = [r for r in loop_ranges
                 if r["head"] < i < r["tail"] and
                 (tgt == r["exit"] or
                  (tgt == r["tail"] and r["kind"] == "Do"))]
        if not cands:
            stats["exit_unclassified"] += 1
            return node["text"]
        r = min(cands, key=lambda x: x["tail"] - x["head"])
        name = {"For": "Exit For", "Do": "Exit Do",
                "DoUntil": "Exit Do", "DoTailWhile": "Exit Do",
                "DoTailUntil": "Exit Do", "Do While": "Exit Do",
                "While": "Exit While"}.get(r["kind"], "Exit Do")
        if tgt >= n:
            stats["exit_ambiguous_end"] += 1
            return (f"{name}/Sub/Function ' kind3c 落點程序尾，"
                    f"種類不可區分")
        stats["exit_" + name.split()[1].lower()] += 1
        return f"{name} ' kind3c 落點迴圈出口"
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

    def try_select(i, hi, depth):
        """Select 雙目標 dispatch 鏈結構化（第十輪第二期）：false 邊
        連下一測試、true 邊進 Case 本體、本體尾 join goto 一致。
        版面：test, body, join-goto, test, body, join-goto, ...
        嚴格判準不過回 None 保留原行（不硬轉）。回傳 (tree, nxt)。"""
        tests, cur, seen = [], i, set()
        while cur is not None and cur < hi and cur not in seen and \
                nodes[cur]["kind"] == "select_dual" and \
                not nodes[cur]["partial"]:
            seen.add(cur)
            tests.append(cur)
            cur = nodes[cur]["target"]
            # false 目標常落在含 join-goto+下一測試的敘述首節點
            if cur is not None and cur + 1 < hi and \
                    nodes[cur]["kind"] == "goto" and \
                    nodes[cur + 1]["kind"] == "select_dual":
                cur += 1
            if cur is not None and cur < hi and \
                    nodes[cur]["kind"] != "select_dual":
                break
            if cur is not None and cur in seen:
                # 多值 Case 同敘述：false 邊回指敘述首，跳同 stmt
                # 下一個未見 dual（Case 4,5,6 型）
                nxt = cur + 1
                while nxt < hi and nodes[nxt]["stmt"] == \
                        nodes[cur]["stmt"] and \
                        (nxt in seen or
                         nodes[nxt]["kind"] != "select_dual"):
                    nxt += 1
                if nxt < hi and nodes[nxt]["stmt"] == \
                        nodes[cur]["stmt"] and \
                        nodes[nxt]["kind"] == "select_dual" and \
                        nxt not in seen:
                    cur = nxt
                else:
                    break
        if not tests:
            stats["select_fail_notests"] += 1
            return None, i
        cases, left0 = [], None
        for t in tests:
            _s = nodes[t]["cond"] or ""
            while len(_s) > 1 and _s[0] == "(" and _s[-1] == ")":
                _d, _bal = 0, True
                for _k, _ch in enumerate(_s):
                    _d += (_ch == "(") - (_ch == ")")
                    if _d == 0 and _k < len(_s) - 1:
                        _bal = False
                        break
                if not _bal:
                    break
                _s = _s[1:-1]
            _ops, _d, _k = [], 0, 0
            while _k < len(_s):
                if _s[_k] == "(":
                    _d += 1
                elif _s[_k] == ")":
                    _d -= 1
                elif _d == 0:
                    for _op in (" <= ", " >= ", " <> ", " And ",
                                " < ", " > ", " = "):
                        if _s.startswith(_op, _k):
                            _ops.append((_k, _op.strip()))
                            _k += len(_op) - 1
                            break
                _k += 1
            cm = None
            _cmps = [o for o in _ops if o[1] != "And"]
            _ands = [o for o in _ops if o[1] == "And"]
            if len(_ands) == 1 and len(_cmps) == 2 and                     all(o[1] == "<=" for o in _cmps):
                _a = _ands[0][0]
                _lo, _v1 = _s[:_cmps[0][0]],                     _s[_cmps[0][0] + 4:_a]
                _v2, _hi = _s[_a + 5:_cmps[1][0]],                     _s[_cmps[1][0] + 4:]
                if _v1 == _v2 or "select_expr" in (_v1, _v2):
                    _left = _v1 if _v1 != "select_expr" else _v2
                    _case = f"{_lo} To {_hi}"
                    cm = type("M", (), {"group": lambda s, k,
                                        _l=_left, _c=_case:
                                        _l if k == 1 else _c})()
            elif len(_cmps) == 1 and not _ands:
                _k, _op = _cmps[0]
                _left, _right = _s[:_k], _s[_k + len(_op) + 2:]
                _case = _right if _op == "=" else                     f"Is {_op} {_right}"
                cm = type("M", (), {"group": lambda s, k,
                                    _l=_left, _c=_case:
                                    _l if k == 1 else _c})()
            if not cm or (left0 not in (None, "select_expr") and
                          cm.group(1) not in (left0, "select_expr")):
                if not cases:
                    stats["select_fail_cond" if not cm
                          else "select_fail_left"] += 1
                    return None, i
                # 原型：左值改變/cond 異常處截斷，先結構化前綴鏈，
                # 剩餘測試由 Case Else 區間 emit 遞迴處理（巢狀 Select）
                tests = tests[:len(cases)]
                cur = nodes[tests[-1]]["target"]
                if cur is not None and cur + 1 < hi and \
                        nodes[cur]["kind"] == "goto" and \
                        nodes[cur + 1]["kind"] == "select_dual":
                    cur += 1
                stats["select_prefix_truncated"] += 1
                seen = set(tests)
                break
            if left0 is None or left0 == "select_expr":
                left0 = cm.group(1)
            cases.append((t, cm.group(2), nodes[t]["true_target"]))
        if any(c[2] is None or c[2] >= hi for c in cases):
            stats["select_fail_true"] += 1
            return None, i
        bodies = []
        for _t, _v, bt in cases:
            if bt not in bodies:
                bodies.append(bt)
        # join：各下一測試前一節點若為 goto，其目標多數決
        join_votes = collections.Counter()
        for t in tests[1:]:
            if t > i and nodes[t - 1]["kind"] == "goto" and \
                    nodes[t - 1]["target"] is not None:
                join_votes[nodes[t - 1]["target"]] += 1
        else_node = cur if (cur is not None and cur not in seen and
                            (cur < hi or
                             (cur == hi and cur < len(nodes) and
                              nodes[cur]["kind"] == "goto" and
                              nodes[cur]["target"] in
                              (cur, cur + 1)))) else None
        else_goto = None
        if else_node is not None and \
                nodes[else_node]["kind"] == "goto" and \
                nodes[else_node]["target"] in (else_node,
                                               else_node + 1):
            # 第十二輪 D：false 落 join goto（無 Case Else 本體），
            # join = 下一節點（單測試/多值鏈 nojoin 根因；target
            # 自指為 mid-stmt 解析）
            else_goto = else_node
            join_votes[else_node + 1] += 1
            else_node = None
        elif else_node is not None and else_node + 2 < hi and \
                nodes[else_node]["kind"] == "goto" and \
                nodes[else_node + 2]["kind"] == "goto" and \
                nodes[else_node + 2]["target"] is not None and \
                nodes[else_node + 2]["target"] > else_node + 2:
            # false 落 Case 本體尾 goto 同敘述，Case Else 本體在
            # else_node+1 起、尾 goto 目標為 join（多值 Case 型）
            else_goto = else_node
            join_votes[nodes[else_node + 2]["target"]] += 1
            else_node = else_node + 1
        elif else_node is not None and else_node > i and \
                nodes[else_node - 1]["kind"] == "goto" and \
                nodes[else_node - 1]["target"] is not None:
            join_votes[nodes[else_node - 1]["target"]] += 1
        if not join_votes:
            stats["select_fail_nojoin"] += 1
            return None, i
        join = join_votes.most_common(1)[0][0]
        if join <= i or join > hi + (1 if else_goto == hi
                                     else 0):
            stats["select_fail_joinrange"] += 1
            return None, i
        if else_node is not None and else_node >= join:
            else_node = None
        # 本體區間：bt 起，至 join 前的 join-goto 或 join 本身；
        # 上界取下一個測試/else/join 中大於 bt 的最小者
        bounds = sorted(set(tests[1:]) |
                        ({else_node} if else_node else set()) |
                        ({else_goto} if else_goto else set()) | {join})
        covered = set(seen)
        if else_goto is not None:
            covered.add(else_goto)
        case_ranges = []
        for bt in bodies:
            vals = [v for _t, v, b2 in cases if b2 == bt]
            upper = min([x for x in bounds if x > bt], default=join)
            body_end = upper
            if upper > bt and nodes[upper - 1]["kind"] == "goto" and \
                    nodes[upper - 1]["target"] == join:
                body_end = upper - 1
                covered.add(upper - 1)
            if bt > body_end:
                stats["select_fail_bodyrange"] += 1
                return None, i
            if any(x in covered for x in range(bt, body_end)):
                stats["select_fail_bodycovered"] += 1
                return None, i
            covered.update(range(bt, body_end))
            case_ranges.append((vals, bt, body_end))
        if else_node is not None and else_node not in bodies:
            if any(x in covered for x in range(else_node, join)):
                else_node = None
            else:
                covered.update(range(else_node, join))
        else:
            else_node = None
        if any(x not in covered for x in range(i, join)):
            stats["select_fail_uncovered"] += 1
            return None, i
        # 驗證通過才 emit（避免失敗嘗試污染 consumed/stats）
        for x in range(i, join):
            if x not in seen and nodes[x]["kind"] == "goto" and \
                    nodes[x]["target"] == join and \
                    x not in [r[2] for r in case_ranges]:
                consumed.add(x)
        case_trees = [(vals, emit(bt, be, depth + 1))
                      for vals, bt, be in case_ranges]
        stats["select_structured_chains"] += 1
        stats["select_structured_tests"] += len(tests)
        stats["select_case_is"] += sum(
            1 for _t, _v, _b in cases if _v.startswith("Is "))
        stats["select_case_range"] += sum(
            1 for _t, _v, _b in cases if " To " in _v)
        stats["select_case_bodies"] += len(bodies)
        if else_node is not None:
            stats["select_else"] += 1
        else_tree = emit(else_node, join, depth + 1) \
            if else_node is not None else None
        return ("select", i, left0, case_trees, else_tree, join), join

    def try_while(i, hi, depth):
        """While/DoWhile 頭 + Wend/Loop 尾互指配對（第十輪）。"""
        exit_t = nodes[i]["target"]
        if exit_t is None or not (i + 1 < exit_t <= hi):
            return None, i
        tail = exit_t - 1
        if nodes[tail]["kind"] != "wend":
            return None, i
        stats["while_structured"] += 1
        return ("while", i, tail, emit(i + 1, tail, depth + 1)), exit_t

    def emit(lo, hi, depth):
        out, i = [], lo
        while i < hi:
            if i in do_by_head and i not in active_do:
                r = do_by_head[i]
                if r["tail"] < hi:
                    active_do.add(i)
                    body = emit(i, r["tail"], depth + 1)
                    active_do.discard(i)
                    stats["do_structured"] += 1
                    stats["do_tail_structured" if r["kind"] != "Do"
                          else "do_plain_structured"] += 1
                    out.append(("do", r, body))
                    i = r["tail"] + 1
                    continue
            if i in do_until_by_head:
                r = do_until_by_head[i]
                if r["tail"] < hi:
                    stats["do_structured"] += 1
                    stats["do_until_structured"] += 1
                    out.append(("do_until", r,
                                emit(i + 1, r["tail"], depth + 1)))
                    i = r["tail"] + 1
                    continue
            kind = nodes[i]["kind"]
            if kind == "select_dual":
                tree, nxt = try_select(i, hi, depth)
                if tree is not None:
                    out.append(tree)
                    i = nxt
                    continue
                stats["select_dual_retained"] += 1
                out.append(("plain", i))
                i += 1
                continue
            if kind == "while_head":
                tree, nxt = try_while(i, hi, depth)
                if tree is not None:
                    out.append(tree)
                    i = nxt
                    continue
                stats["while_retained"] += 1
                out.append(("plain", i))
                i += 1
                continue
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
            elif item[0] == "while":
                collect_empty_join(item[3])
            elif item[0] in ("do", "do_until"):
                collect_empty_join(item[2])
            elif item[0] == "select":
                for _vals, body in item[3]:
                    collect_empty_join(body)
                if item[4]:
                    collect_empty_join(item[4])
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
    stats["select_structured"] = stats["select_structured_chains"]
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
            elif item[0] == "while":
                seen.extend([item[1], item[2]])
                walk_seen(item[3])
            elif item[0] == "do":
                seen.append(item[1]["tail"])
                walk_seen(item[2])
            elif item[0] == "do_until":
                seen.extend([item[1]["head"], item[1]["tail"]])
                walk_seen(item[2])
            elif item[0] == "select":
                # 測試節點全消費（Case 行代表），本體節點逐一
                for x in range(item[1], item[5]):
                    seen.append(x)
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
                _text = nodes[i]["text"]
                if nodes[i]["kind"] == "exit_branch":
                    _text = exit_text(i, nodes[i])
                elif nodes[i]["kind"] == "true_jump" and \
                        nodes[i].get("loop_kind") == "46":
                    _t = nodes[i]["target"]
                    _rel = ("程序尾" if _t is not None and _t >= n else
                            "Next 續行" if _t is not None and
                            _t < n and nodes[_t]["kind"] == "next_line"
                            else "標籤")
                    _text += f" ' kind46 單行 If 真跳（落點{_rel}）"
                    stats["true_jump46_annotated"] += 1
                lines.append(f"{pad}{_text}{suffix(nodes[i])}")
            elif kind in ("do", "do_until"):
                r, body = item[1], item[2]
                emit_label(r["head"], depth)
                if kind == "do_until":
                    lines.append(
                        f"{pad}Do Until ({nodes[r['head']]['cond']})"
                        f"{suffix(nodes[r['head']])}")
                else:
                    lines.append(f"{pad}Do")
                walk(body, depth + 1)
                if kind == "do_until" or r["kind"] == "Do":
                    lines.append(f"{pad}Loop{suffix(nodes[r['tail']])}")
                else:
                    _w = "While" if r["kind"] == "DoTailWhile" \
                        else "Until"
                    lines.append(
                        f"{pad}Loop {_w} ({nodes[r['tail']]['cond']})"
                        f"{suffix(nodes[r['tail']])}")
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
            elif kind == "while":
                _k, i, tail, body = item
                emit_label(i, depth)
                lines.append(f"{pad}{nodes[i]['var']} "
                             f"({nodes[i]['cond']}){suffix(nodes[i])}")
                walk(body, depth + 1)
                lines.append(f"{pad}{nodes[tail]['var']}"
                             f"{suffix(nodes[tail])}")
            elif kind == "select":
                _k, i, left, case_trees, else_tree, _join = item
                emit_label(i, depth)
                note = ("  ' 真運算式未還原（身分名）"
                        if left == "select_expr" else "")
                lines.append(f"{pad}Select Case {left}{note}"
                             f"{suffix(nodes[i])}")
                for vals, body in case_trees:
                    lines.append(f"{pad}Case {', '.join(vals)}")
                    walk(body, depth + 1)
                if else_tree is not None:
                    lines.append(f"{pad}Case Else")
                    walk(else_tree, depth + 1)
                lines.append(f"{pad}End Select")
    walk(tree, 1)
    if n in label_targets:
        lines.append("    Label_end:  ' 保留標籤（程序尾/清理）")
    return lines, stats


# 第九輪 method 推定名（Tier B，只作註解不取代 method_<id> 身分名）
_VB23_METHOD_GUESS = {2: "AddItem", 3: "RemoveItem", 12: "Clear",
                      15: "Show", 16: "Hide",
                      17: "PrintForm", 21: "Move"}
# Declare frame 整族（VB3，handler 證實 identity/登記/清理）
_VB23_DECLARE_FRAME = {"RUNTIME_CALL_FRAME", "ARRAY/FRAME_OP",
                       "STRING_OP", "STRING_OP_B", "CALL_FRAME_PUSH",
                       "DECLARE_FARCALL", "DECLARE_ARG_FRAME",
                       "DECLARE_RETURN"}
_VB23_GRAPHICS_COORD = {"RUNTIME_OP_10", "RUNTIME_OP_32",
                        "GRAPHICS_COORD_B", "GRAPHICS_COORD_10_B",
                        "GRAPHICS_COORD_10_C", "GRAPHICS_COORD_10_D",
                        "GRAPHICS_COORD_32_B", "GRAPHICS_COORD_32_C",
                        "GRAPHICS_COORD_10_E", "GRAPHICS_COORD_10_F"}
_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_10_E",
                             "GRAPHICS_COORD_32_E"})
_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_32_F", "GRAPHICS_COORD_32_G"})  # di=0x32 座標對槽


def _ctl_alone(t):
    """ctl_N(...) 整句（屬性指派渲染遺失 prop，R3）。"""
    if not re.match(r"ctl_\d+\(", t):
        return False
    d = 0
    for i, c in enumerate(t):
        if c == "(":
            d += 1
        elif c == ")":
            d -= 1
            if d == 0:
                return i == len(t) - 1
    return False


def _vb23_guard_reason_v13(parts):
    """A2. 即時守衛 R2-R9：回傳 reason 或 None。
    整合方式：併入 @8696 第十二輪 E 守衛區塊，取代/擴充現行
    placeholder_operand 與 spurious_literal 兩條（R7/R5 為其廣義版）；
    僅在 sum(reasons.values()) == before 時呼叫，避免重複計 partial。

        _reason = vb23_guard_reason(parts)
        if _reason:
            reasons[_reason] += 1
            stmt_notes.append(f"{_reason}，降 partial（第十三輪 E）")
            stats[f"{_reason}_downgraded"] += 1
    """
    if len(parts) != 1:
        joined = " ".join(parts)
        # 多 parts 僅查 ? 占位與 Exit 歧義（其餘皆單句形狀）
        q = re.sub(r'"(?:[^"]|"")*"', '""', joined).replace("desc_????", "desc_XXXX")
        if re.search(r"(?<![\w$?])\?(?![\w?])", q):
            return "placeholder_operand"          # R7
        return None
    t = parts[0].strip()
    q = re.sub(r'"(?:[^"]|"")*"', '""', t).replace("desc_????", "desc_XXXX")
    if re.search(r"(?<![\w$?])\?(?![\w?])", q) or \
            re.search(r"[A-Za-z_$][\w$]*\?\(", q):
        return "placeholder_operand"              # R7（全池 1：Circle ..., ?）
    if re.fullmatch(r"(global|var|local)_[0-9a-z_]+", t):
        return "bare_var_ident"                   # R2（61；Select 頭/條件殘留）
    if "=" not in t and ".method" not in t and ".prop" not in t and \
            re.fullmatch(r"(global|var|local|ctl)_[0-9a-z_]+\(.+\)", t):
        return "bare_array_fragment"              # R10（v22 D：裸陣列片段）
    if _ctl_alone(t):
        return "ctl_prop_lost"                    # R3（9，Four Seasons）
    if t.startswith("arg_ref("):
        return "arg_ref_duplicate"                # R4（9；Call 引數重複片段）
    if re.fullmatch(r'-?\d+(\.\d+)?#?|True|False', t) or \
            re.fullmatch(r'".*"', t):
        return "spurious_literal"                 # R5（18；含裸字串 6）
    if t.startswith("'"):
        return "comment_only"                     # R6（83；無運算式/宣告清理 51
                                                  #     + frame cleanup 32）
    if re.match(r"^\d+\.method", t):
        return "digit_method_receiver_lost"       # R8（27；0.method_N 接收者遺失）
    if re.match(r"^Exit (For/Sub/Function|Sub/Function)\b", t):
        return "exit_ambiguous"                   # R9（4；同 VB1 Return/Exit 口徑）
    return None



def _vb23_pseudo_proc(version, proc_name, insns, call_names,
                      seg_idx=None, controls=None, form_name=None,
                      name_source=None, indirect_map=None,
                      signature=None):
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
            (version == 2 and bos_range[0] <= insn["token"] <= bos_range[1]
             and insn["token"] != 0x4824)  # EXPR_MARK 非敘述邊界（第十九輪 B）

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
                 "EXPR_MARK", "STMT_MARK", "BREAK_CHECK", "DO_MARK",
                 "ERR_HANDLER_MARK")))]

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
    file_input_no = [None]  # v24A: Input # 檔案號（跨 token 狀態）

    def push(expr, width=None):
        if width is None:
            width = 2 if (expr.startswith('"') or expr.endswith("#")
                          or expr.startswith("arg_ref")) else 1
        stack.append(expr)
        widths.append(width)

    _min_depth = [None]     # 第十一輪 D：本敘述最低堆疊深度追蹤

    def pop_expr():
        if widths:
            widths.pop()
        expr = stack.pop() if stack else "?"
        if _min_depth[0] is not None:
            _min_depth[0] = min(_min_depth[0], len(stack))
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
        if m.startswith("COERCE_VARIANT") or \
                m.startswith("SINGLE_TO_INT"):
            # 型別轉換 identity，堆疊頂寬度改目標型別（第十輪）
            if widths:
                widths[-1] = 1 if ("INT" in m and "LONG" not in m
                                   and "STRING" not in m) else 2
            stats["coerce_modelled"] += 1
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
        elif m == "FORMAT_FN":
            fmt, val = pop("format"), pop("format")
            push(f"Format$({val}, {fmt})", 2)
            stats["format_fn"] += 1
        elif m == "RND_FN":
            push("Rnd()", 2)
            stats["rnd_fn"] += 1
        elif m == "PUSH_DOUBLE":
            raw = struct.pack("<4H", *(ops + [0, 0, 0, 0])[:4])
            push(repr(struct.unpack("<d", raw)[0]) + "#", 2)
        elif m == "PUSH_SINGLE_0":
            push("0#", 2)
        elif m == "NEG_SINGLE":
            push(f"(-{pop('neg_single')})", 2)
        elif m == "ABS_SINGLE":
            push(f"Abs({pop('abs_single')})", 2)
        elif m in ("DUP_SELECT", "DUP_SELECT_B"):
            if stack:
                push(stack[-1], widths[-1] if widths else 1)
            else:
                reasons["underflow:dup_select"] += 1
                push("select_expr", 3)
            stats["dup_select"] += 1
        elif m == "LEN_FN":
            push(f"Len({pop('dispatch_fn')})")
            stats["dispatch_string_fn"] += 1
        elif m in ("STR_FN", "STR_FN_GUESS", "STR_LONG_FN", "STR_SINGLE_FN",
                   "STR_DOUBLE_FN", "STR_CURRENCY_FN"):
            # 第十一輪 B Tier A：Str$（dispatch id45 thunk al=2
            # Integer 型別碼 + LTrim$(Str$(x)) 語料形狀證實）
            push(f"Str$({pop('str_fn')})", 2)
            stmt_notes.append("Str$（dispatch id45）")
            stats["str_fn"] += 1

        elif m in ("INT_FN", "FIX_FN"):
            fn = "Int" if m == "INT_FN" else "Fix"
            push(f"{fn}({pop('int_fix')})", 2)
            stats["int_fix_fn"] += 1
        elif m == "SGN_FN":
            push(f"Sgn({pop('sgn')})")
        elif m.startswith("PUSH_SINGLE_CONST_"):
            # 第二十輪 C：handler fild word cs:[bx]，後綴=(n+1)<<16|n，
            # 值為常數表 int16 n，非 IEEE float bits（見 work_v20/c_semantic）
            bits = int(m.rsplit("_", 1)[1], 16)
            _lo = bits & 0xFFFF
            if _lo >= 0x8000:
                _lo -= 0x10000
            if ((bits >> 16) & 0xFFFF) == _lo + 1:
                push(f"{_lo}#", 2)
            else:
                val = struct.unpack("<f", struct.pack("<I", bits))[0]
                push(repr(val) + "#", 2)
        elif m == "PUSH_OPERAND_PAIR":
            push(f"pair_{ops[0] if ops else 0}_"
                 f"{ops[1] if len(ops) > 1 else 0}", 2)
        elif m in ("LOAD_FIELD", "STORE_FIELD") or \
                (m.startswith(("LOAD_FIELD_", "STORE_FIELD_")) and
                 not m.endswith("_FIELD_STRING")):
            base = pop("field_base")
            fld = f"{base}.field_{ops[0]:04x}" if ops else f"{base}.field"
            if m.startswith("LOAD_"):
                width = 3 if "VARIANT" in m else (
                    1 if m == "LOAD_FIELD_WORD" else 2)
                push(fld, width)
            else:
                return f"{fld} = {pop('field_val')}"
            stats["field_ref"] += 1
        elif m == "LOAD_ARRAY_ELEM_ADDR_B":
            desc = ops[1] if len(ops) > 1 else None
            if ops and ops[0] >= 0x8000:
                # operand 首字 0x8000=整陣列參照（Erase/UBound 語境），
                # 無索引可彈（第二十五輪 A）
                push(desc_expr('ARRAY', desc), 2)
            else:
                dim = ops[0] if ops and ops[0] <= 8 else 1
                idx = [pop("array_idx") for _ in range(dim)]
                push(f"{desc_expr('ARRAY', desc)}"
                     f"({', '.join(reversed(idx))})", 2)
            stats["array_elem_addr"] += 1
        elif m.startswith("ASSIGN_REF_MODE"):
            target = pop("assign_ref_target")
            val = pop("assign_ref_val")
            if ops and ops[0] not in (0, 0xFFFF):
                target = f"{target}.field_{ops[0]:04x}"
            stats["assign_ref"] += 1
            return f"{target} = {val}"
        elif m in ("OPEN_FILE_DEFAULT", "OPEN_FILE_LEN"):
            if m == "OPEN_FILE_LEN":
                reclen = pop("open_reclen")
            else:
                reclen = None
            fileno = pop("open_fileno")
            fname = pop("open_fname")
            mode = ops[0] if ops else 0
            stats["open_file"] += 1
            return (f"Open {fname} For mode_{mode} As #{fileno}"
                    + (f" Len = {reclen}" if reclen else ""))
        elif m == "CLOSE_FILES":
            cnt = ops[0] if ops and 0 < ops[0] <= 16 else 0
            files = [pop("close_file") for _ in range(cnt)]
            stats["close_files"] += 1
            return "Close " + ", ".join(
                f"#{f}" for f in reversed(files)) if files else "Close"
        elif m in ("CALL_METHOD_VT28", "CALL_METHOD_VT2C"):
            obj = pop("method_obj")
            stats["method_vtable"] += 1
            if m == "CALL_METHOD_VT28":
                push(f"call:{obj}.method_vt28()")
                return None
            return f"{obj}.method_vt2c()"
        elif m == "GET_PROP_IDX_D":
            dim = ops[0] if len(ops) > 1 and 1 <= ops[0] <= 4 else 1
            operand = ops[1] if len(ops) > 1 else (ops[0] if ops else None)
            if operand is not None and 0x8000 <= operand < 0x9000:
                pop("prop_idx_obj")
            idx = [pop("prop_idx") for _ in range(dim)]
            push(f"{desc_expr(m, operand)}({', '.join(reversed(idx))})", 2)
            stats["prop_idx_modelled"] += 1
        elif m == "VAL_FN":
            push(f"Val({pop('val')})", 2)
        elif m == "QBCOLOR_FN":
            push(f"QBColor({pop('qbcolor')})", 2)
        elif m in ("MSGBOX_STMT", "MSGBOX_FN"):
            title, buttons, prompt = (pop("msgbox"), pop("msgbox"),
                                      pop("msgbox"))
            if m == "MSGBOX_FN":
                push(f"MsgBox({prompt}, {buttons}, {title})")
            else:
                return f"MsgBox {prompt}, {buttons}, {title}"
        elif m == "INPUTBOX_FN":
            # 堆疊槽（HANGEM 語境）：回傳槽 0、prompt、title、
            # default（或 -1 sentinel 省略）依序入堆疊
            default, title, prompt, _ret = (
                pop("inputbox"), pop("inputbox"), pop("inputbox"),
                pop("inputbox"))
            push(f"InputBox({prompt}, {title}, {default})", 2)
        elif m == "SHELL_FN":
            style, cmd = pop("shell"), pop("shell")
            push(f"Shell({cmd}, {style})")
        elif m == "SENDKEYS_STMT":
            wait, keys = pop("sendkeys"), pop("sendkeys")
            return f"SendKeys {keys}, {wait}"
        elif m == "TIMER_FN":
            push("Timer()", 2)
        elif m == "DOEVENTS_STMT":
            return "DoEvents"
        elif m == "LOAD_PICTURE_FN":
            push(f"LoadPicture({pop('load_picture')})", 2)
        elif m == "FPU_SAVE":
            stats["fpu_save"] += 1  # 前綴：保存 FPU 堆疊，無堆疊效果
        elif m in ("VARIANT_IDIV_LONG", "VARIANT_MOD_LONG"):
            b, a = pop("variant_long_op"), pop("variant_long_op")
            op = "\\" if m == "VARIANT_IDIV_LONG" else "Mod"
            push(f"({a} {op} {b})", 3)
        elif m == "GFX_FRAME_FILE":
            gfx = {"obj": "print_file", "coords": []}
            stats["graphics_frame"] += 1
        elif m in ("LINE_CLOSER_NOCOLOR", "PSET_CLOSER_NOCOLOR"):
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = None
            stats["graphics_stmt"] += 1
            if m == "LINE_CLOSER_NOCOLOR":
                box = " B" if ops and ops[0] else ""
                return f"{obj}.Line {coords}{box}"
            return f"{obj}.PSet ({coords})"
        elif m == "PUSH_LONG_CONST":
            if len(ops) >= 2:
                _v = ops[0] | (ops[1] << 16)
                if _v >= 0x80000000:
                    _v -= 0x100000000
                push(str(_v), 2)
            else:
                push("long_const?", 2)
                reasons["explicit:PUSH_LONG_CONST_OPS"] += 1
        elif m == "LOAD_DESC_ADDR":
            push(desc_expr(m, ops[0] if ops else None), 2)
        elif m == "FOR_LONG_SETUP":
            step_v, limit, start, var = (pop("for_long"), pop("for_long"),
                                         pop("for_long"), pop("for_long"))
            stats["for_setup"] += 1
            return f"For {var} = {start} To {limit} Step {step_v}"
        elif m == "NEXT_LONG":
            stats["next_rendered"] += 1
            return f"Next {pop('next_long')}"
        elif m == "ERR_HANDLER_MARK":
            stats["err_handler_mark"] += 1
        elif m == "LOAD_DESC_WORD":
            push(desc_expr(m, ops[0] if ops else None))
        elif m in ("LOAD_LOCAL_FAR_DWORD", "LOAD_DESC_STRING",
                   "LOAD_DESC_VARIANT_REF"):
            push(desc_expr(m, ops[0] if ops else None), 2)
        elif m in ("LOAD_LOCAL_SINGLE_DESC",):
            push(desc_expr(m, ops[0] if ops else None), 2)
        elif m in ("STORE_DESC_DOUBLE", "STORE_DESC_SINGLE",
                   "STORE_LOCAL_DWORD_DESC", "STORE_LOCAL_DOUBLE_DESC",
                   "STORE_VARIANT_DESC"):
            val = pop("desc_store")
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m == "RGB_FN":
            _b, _g, _r = pop("rgb"), pop("rgb"), pop("rgb")
            push(f"RGB({_r}, {_g}, {_b})", 2)
            stats["rgb_fn"] += 1
        elif m == "DIR_FN":
            push(f"Dir$({pop('dir')})", 2)
            stats["dir_fn"] += 1
        elif m == "COMMAND_FN":
            push("Command$", 2)
            stats["command_fn"] += 1
        elif m == "UCASE_FN":
            push(f"UCase$({pop('ucase')})", 2)
            stats["ucase_fn"] += 1
        elif m == "APPACTIVATE_STMT":
            return f"AppActivate {pop('appactivate')}"
        elif m == "GETATTR_FN":
            push(f"GetAttr({pop('getattr')})")
            stats["getattr_fn"] += 1
        elif m == "SETATTR_STMT":
            _attr, _path = pop("setattr"), pop("setattr")
            return f"SetAttr {_path}, {_attr}"
        elif m == "ERASE_ARRAY_DESC":
            return f"array_free_desc({pop('erase_array')})"
        elif m == "STORE_RECORD_DESC":
            _src = pop("record_src")
            return f"{desc_expr(m, ops[0] if ops else None)} = {_src}"
        elif m == "LOAD_RECORD_REF":
            stats["load_record_ref"] += 1   # identity：base 留堆疊
        elif m == "LOAD_RECORD_ELEM_REF":
            _base, _idx = pop("record_base"), pop("record_idx")
            push(f"{_base}({_idx})", 2)
            stats["load_record_elem_ref"] += 1
        elif m == "LOAD_FAR_OBJECT_THIS":
            push("Me", 2)   # 目前表單/物件 far 參照（ss:[8]:ss:[6]）
            stats["load_this"] += 1
        elif m == "PRINT_TAB":
            _n = pop("print_tab")
            _obj = (gfx or {}).get("obj", "?")
            stats["print_stmt"] += 1
            return f"{_obj}.Print Tab({_n});"
        elif m == "PRINT_EMPTY_SEMI":
            _obj = (gfx or {}).get("obj", "?")
            stats["print_stmt"] += 1
            return f'{_obj}.Print "";'
        elif m in ("DATE_STR_FN", "TIME_STR_FN"):
            push("Date$()" if m == "DATE_STR_FN" else "Time$()", 2)
            stats["dispatch_string_fn"] += 1
        elif m in ("DATESERIAL_FN", "TIMESERIAL_FN"):
            _d, _mo, _y = pop("dateserial"), pop("dateserial"), pop("dateserial")
            _fn = "DateSerial" if m == "DATESERIAL_FN" else "TimeSerial"
            push(f"{_fn}({_y}, {_mo}, {_d})", 3)
            stats["dateserial_fn"] += 1
        elif m in ("MKDIR_STMT", "RMDIR_STMT"):
            _fn = "MkDir" if m == "MKDIR_STMT" else "RmDir"
            return f"{_fn} {pop('mkdir')}"
        elif m == "LOC_FN":
            push(f"Loc({pop('loc')})", 2)
            stats["loc_fn"] += 1
        elif m == "VARTYPE_FN":
            push(f"VarType({pop('vartype')})")
            stats["vartype_fn"] += 1
        elif m in ("ATN_FN", "COS_FN", "EXP_FN", "SIN_FN", "TAN_FN"):
            _fn = m[:-3].capitalize()
            push(f"{_fn}({pop('math_fn')})", 2)
            stats["math_fn"] += 1
        elif m == "FILEDATETIME_FN":
            push(f"FileDateTime({pop('filedatetime')})", 3)
            stats["filedatetime_fn"] += 1
        elif m in ("CURRENCY_ABS", "CURRENCY_NEG"):
            _fn = "Abs" if m == "CURRENCY_ABS" else "-"
            _v = pop("currency_unary")
            push(f"Abs({_v})" if _fn == "Abs" else f"(-{_v})", 4)
            stats["currency_unary"] += 1
        elif m in ("CURRENCY_SUB", "CURRENCY_MUL"):
            _b, _a = pop("currency_binop"), pop("currency_binop")
            _op = "-" if m == "CURRENCY_SUB" else "*"
            push(f"({_a} {_op} {_b})", 4)
            stats["currency_binop"] += 1
        elif m == "ON_GOTO_TABLE":
            _expr = pop("on_goto")
            _tgts = ", ".join(f"@{t:#x}" for t in ops[1:])
            stats["on_goto_table"] += 1
            return f"On {_expr} GoTo {_tgts}" if _tgts else f"On {_expr} GoTo"
        elif m == "OBJECT_ASSIGN":
            _src = pop("object_assign")
            _dst = pop("object_assign")
            stats["object_assign"] += 1
            return f"Set {_dst} = {_src}"
        elif m.endswith("_GUESS") or m.startswith(
                ("RUNTIME_STMT_AL", "GRAPHICS_FRAME", "DISPATCH_")):
            # Tier B：身分推定明標、explicit reason 不計 restored；
            # 堆疊模型僅供後續敘述渲染（已知形狀者）。
            reasons[f"explicit:{m}"] += 1
            stmt_notes.append(f"{m} 身分推定（Tier B）")
            if m == "VAL_FN_GUESS":
                push(f"Val({pop('val_guess')})", 2)
            elif m == "ASC_FN_GUESS":
                push(f"Asc({pop('asc_guess')})")
            elif m == "RND_FN_GUESS":
                push("Rnd()", 2)
            elif m == "CSTR_GUESS":
                push(f"CStr({pop('cstr_guess')})", 2)
            elif m == "LOAD_FIELD_STRING_GUESS":
                pop("field_string_base")
                push(f"field_string_{ops[0]:04x}" if ops
                     else "field_string", 2)
            elif m == "RUNTIME_STMT_AL74_GUESS":
                return f"Print {pop('print_guess')}"
            elif m == "RUNTIME_STMT_AL72_GUESS":
                return "Cls"
            elif m in ("FILE_INPUT_SETUP_GUESS",
                       "FILE_PRINT_SETUP_GUESS"):
                pop("file_setup")
            elif m.startswith("FILE_INPUT_VAR"):
                target = pop("file_input_var")
                return f"file_input -> {target}"
            elif m == "FAR_STUB_GUESS":
                push("far_stub_call()")
            elif m == "PRINT_TAB_GUESS":
                _n = pop("print_tab_guess")
                _obj = (gfx or {}).get("obj", "?")
                return f"{_obj}.Print Tab({_n});"
            elif m == "PRINT_EMPTY_SEMI_GUESS":
                _obj = (gfx or {}).get("obj", "?")
                return f'{_obj}.Print "";'
            elif m in ("VARIANT_UNARY_GUESS", "COERCE_VARIANT_STRING_C",
                       "VARIANT_COERCE_GUESS", "TABLE_DISPATCH_GUESS",
                       "VARIANT_OP_GUESS", "ARG_FRAME_GUESS",
                       "OBJECT_RELEASE_GUESS", "ON_ERROR_GUESS",
                       "STACK_CLEANUP_GUESS"):
                stats["guess_identity"] += 1
            elif m == "LOAD_ARRAY_STRING_GUESS":
                _dim = ops[0] if ops and ops[0] <= 8 else 1
                _idx = [pop("array_idx_guess") for _ in range(_dim)]
                push(f"{desc_expr('ARRAY', ops[1] if len(ops) > 1 else None)}"
                     f"({', '.join(reversed(_idx))})", 2)
            elif m in ("CURRENCY_CMP_GUESS", "LONG_ADD_GUESS"):
                _b, _a = pop("guess_binop"), pop("guess_binop")
                push(f"({_a} ? {_b})", 2)
            elif m == "CURRENCY_OP_GUESS":
                stats["guess_identity"] += 1
            elif m == "OBJECT_ASSIGN":
                _src = pop("object_assign_guess")
                _dst = pop("object_assign_guess")
                return f"Set {_dst} = {_src}"
            elif m == "MID_ASSIGN_GUESS":
                _src = pop("mid_assign_guess")
                return f"Mid$ assign guess = {_src}"
            elif m.startswith("DISPATCH_"):
                # dispatch 身分未定案：依命名後綴無從得知回傳寬度，
                # 推 placeholder 寬度 2 供後續渲染（Tier B 不計 restored）
                push("dispatch_guess()", 2)
            stats["tier_b_guess"] += 1
        elif m == "PRINT_SPC":
            _n = pop("print_spc")
            _obj = (gfx or {}).get("obj", "Me")
            stats["print_stmt"] += 1
            return f"{_obj}.Print Spc({_n});"
        elif m == "STORE_ELEM_STRING_B":
            _base = pop("elem_string_base")
            _idx = pop("elem_string_idx")
            _val = pop("elem_string_val")
            stats["store_elem_string"] += 1
            return f"{_base}({_idx}) = {_val}"
        elif m == "ABS_LONG":
            push(f"Abs({pop('abs_long')})", 2)
            stats["abs_long"] += 1
        elif m == "SGN_LONG_B":
            push(f"Sgn({pop('sgn_long')})")
            stats["sgn_long"] += 1
        elif m == "CURRENCY_FROM_DOUBLE":
            if widths:
                widths[-1] = 4
            stats["currency_from_double"] += 1
        elif m in ("GRAPHICS_COORD_SINGLE_B", "GRAPHICS_COORD_SINGLE_C"):
            # Circle 額外參數（start/end）存 frame 槽：彈值入 gfx 槽，
            # CIRCLE_CLOSER 呈現（第二十五輪 A）
            _v = pop("graphics_coord_single")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            gfx.setdefault("extra", []).append(_v)
            stats["graphics_coord_single"] += 1
        elif m == "LOAD_OBJ_FLAG":
            # 目前物件 desc+0x16 flag（&1/&3）push，作陣列索引/布林值
            push("current_flag")
            stats["load_obj_flag"] += 1
        elif m == "LOF_FN_B":
            push(f"LOF({pop('lof')})", 2)
            stats["lof_fn"] += 1
        elif m in ("VARIANT_NEG_B", "VARIANT_ABS_B",
                   "VARIANT_INT_B", "VARIANT_FIX_B"):
            _fn = {"VARIANT_NEG_B": "-", "VARIANT_ABS_B": "Abs",
                   "VARIANT_INT_B": "Int", "VARIANT_FIX_B": "Fix"}[m]
            _x = pop("variant_unary")
            push(f"(-{_x})" if _fn == "-" else f"{_fn}({_x})", 3)
            stats["variant_unary_table"] += 1
        elif m == "FSUB_SINGLE_B":
            _b, _a = pop("fbinop"), pop("fbinop")
            push(f"({_b} - {_a})", 2)  # fsubrp: st1 = st - st1
            stats["fsub_single_b"] += 1
        elif m == "FILE_INPUT_END":
            stats["file_input_end"] += 1
        elif m == "UBOUND_FN":
            _arr = pop("ubound")
            push(f"UBound({_arr})")
            stats["ubound_fn"] += 1
        elif m == "UBOUND_FN_DIM":
            _dim = pop("ubound_dim")
            _arr = pop("ubound")
            push(f"UBound({_arr}, {_dim})")
            stats["ubound_fn"] += 1
        elif m == "LCASE_FN":
            push(f"LCase$({pop('lcase')})", 2)
            stats["dispatch_string_fn"] += 1
        elif m == "KILL_STMT":
            return f"Kill {pop('kill')}"
        elif m == "NAME_STMT":
            _new, _old = pop("name_new"), pop("name_old")
            return f"Name {_old} As {_new}"
        elif m == "CHDRIVE_STMT":
            return f"ChDrive {pop('chdrive')}"
        elif m == "LOAD_VARIANT_DESC_B":
            pop("variant_desc_addr")
            push(desc_expr(m, ops[0] if ops else None), 3)
            stats["load_variant_desc"] += 1
        elif m == "FOR_LONG_SETUP_B":
            _limit, _start = pop("for_long"), pop("for_long")
            _var = desc_expr(m, ops[1] if len(ops) > 1 else None)
            stats["for_setup"] += 1
            return f"For {_var} = {_start} To {_limit}"
        elif m == "ON_ERROR_GOTO_B":
            tgt = ops[0] if ops else None
            stats["on_error"] += 1
            return (f"On Error GoTo @{tgt:#x}"
                    if tgt is not None else "On Error GoTo")
        elif m in ("VARIANT_BOOL", "LONG_TO_BOOL"):
            push(f"({pop('bool_coerce')} <> 0)")
            stats["bool_coerce"] += 1
        elif m == "PUSH_SINGLE_VALUE":
            push("single_const#", 2)
        elif m == "PUSH_SINGLE_INLINE_VALUE":
            _raw = struct.pack("<2H", *(ops + [0, 0])[:2])
            push(repr(struct.unpack("<f", _raw)[0]) + "#", 2)
        elif m == "PUSH_NULL_OBJECT":
            push("Nothing", 2)
        elif m in ("FIELD_ADDR", "CURRENCY_FROM_DOUBLE",
                   "CURRENCY_TO_DOUBLE"):
            stats["identity_modelled"] += 1
            return None
        elif m == "INSTR_FN":
            sub = pop("instr")
            push(f"InStr({pop('instr')}, {sub})", 2)
            stats["instr_fn"] += 1
        elif m == "INSTR_FN_3ARG":
            sub = pop("instr")
            s_ = pop("instr")
            push(f"InStr({pop('instr')}, {s_}, {sub})", 2)
            stats["instr_fn"] += 1
        elif m == "ASC_FN":
            push(f"Asc({pop('asc_fn')})")
            stats["asc_fn"] += 1
        elif m == "RANDOMIZE_STMT":
            stats["randomize"] += 1
            return "Randomize"
        elif m == "RANDOMIZE_SEED_STMT":
            stats["randomize"] += 1
            return f"Randomize {pop('randomize')}"
        elif m == "RESUME_NEXT_STMT":
            stats["resume"] += 1
            return "Resume Next"
        elif m == "RESUME_STMT":
            stats["resume"] += 1
            return "Resume"
        elif m == "ERROR_STR_CURRENT_FN":
            push("Error$", 2)
            stats["error_str"] += 1
        elif m == "ERROR_STR_FN":
            push(f"Error$({pop('error_str')})", 2)
            stats["error_str"] += 1
        elif m == "MID_ASSIGN_STMT":
            target = pop("mid_assign")
            source = pop("mid_assign")
            length = pop("mid_assign")
            start = pop("mid_assign")
            stats["mid_assign"] += 1
            return f"Mid$({target}, {start}, {length}) = {source}"
        elif m == "LOAD_ERR":
            push("Err")
            stats["err_load"] += 1
        elif m == "STORE_ERR":
            return f"Err = {pop('store_err')}"
        elif m.startswith("DATE_PART_"):
            push(f"date_part_{m.rsplit('_', 1)[1]}({pop('date_part')})", 3)
            stats["date_part"] += 1
        elif m == "DATE_CONVERT_ID52":
            push(f"date_convert_id52({pop('date_convert')})", 3)
            stats["date_convert"] += 1
        elif m == "DATE_NOW_ID61":
            push("date_now_id61()", 3)
            stats["date_now"] += 1
        elif m == "FREEFILE_FN":
            push("FreeFile()")
            stats["freefile"] += 1
        elif m == "FILE_EOF_ID91":
            push(f"file_eof_id91({pop('file_eof')})")
            stats["file_eof"] += 1
        elif m == "MID_FN_2ARG":
            st, src_s = pop("mid2"), pop("mid2")
            push(f"Mid$({src_s}, {st})", 2)
            stats["dispatch_string_fn"] += 1
        elif m in ("LOAD_LOCAL_LONG_B", "LOAD_LOCAL_DOUBLE_B"):
            push(desc_expr(m, ops[0] if ops else None), 2)
            stats["load_local_wide"] += 1
        elif m in ("PRINT_ITEM_VARIANT", "PRINT_ITEM_VARIANT_B",
                   "PRINT_ITEM_VARIANT_SEMI", "PRINT_ITEM_STRING_SEMI"):
            item = pop("print_item")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            obj = gfx["obj"]
            if not m.endswith("_SEMI"):
                gfx = None
            stats["print_stmt"] += 1
            return f"{obj}.Print {item}"
        elif m == "SET_PROP_IDX_D":
            # operand=[dim,desc]；堆疊 [.., value, index]（PIM/Calendar
            # 語境：值先入、索引 tagged 後入，敘述尾 vtable+0xC 設定）
            idx = pop("set_prop_idx")
            val = pop("set_prop_idx_val")
            stats["set_prop_idx"] += 1
            return f"{desc_expr(m, ops[1] if len(ops) > 1 else None)}({idx}) = {val}"
        elif m == "SET_PROP_DESC_B":
            val = pop("set_prop_desc_b")
            stats["set_prop_desc"] += 1
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m == "GET_PROP_DESC_C":
            push(desc_expr(m, ops[0] if ops else None), 3)
            stats["get_prop_desc"] += 1
        elif m in ("TEXT_WIDTH_FN", "TEXT_HEIGHT_FN"):
            # gfx frame 物件在 gfx 槽、字串在堆疊頂（pop far ptr）；
            # 結果 Single 寬度 2。operand 為旗標字（4000/0000）。
            s = pop("text_measure")
            obj = (gfx or {}).get("obj", "?")
            gfx = None
            word = "TextWidth" if m == "TEXT_WIDTH_FN" else "TextHeight"
            push(f"{obj}.{word}({s})", 2)
            stats["text_measure"] += 1
        elif m in ("CONTROL_REF", "CONTROL_REF_B"):
            obj = pop("control_ref_obj")
            idx = (ops[0] - 0x8000) if ops and ops[0] >= 0x8000 else (
                ops[0] if ops else 0)
            push(f"{obj}.ctl_{idx}", 2)
            stats["control_ref"] += 1
        elif m == "BEEP_STMT":
            stats["beep"] += 1
            return "Beep"
        elif m in ("FILE_INPUT_SETUP", "FILE_PRINT_SETUP"):
            _fno = pop("file_setup")
            if m == "FILE_INPUT_SETUP":
                file_input_no[0] = _fno
            stats["file_setup"] += 1
        elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B"):
            target = pop("file_input_var")
            stats["file_input"] += 1
            return f"Input #file, {target}"
        elif m in ("PRINT_FRAME_B",):
            # Print # frame：檔案號在堆疊頂，frame 後接 Print 項目；
            # 以 gfx frame 呈現供 PRINT_ITEM 消費（同 GFX_FRAME_FILE）。
            # v24A: 前有 FILE_INPUT_SETUP 時堆疊頂為 Input 目標變數，
            # 渲染 Input #n, target（原誤呈註解/無運算式）。
            obj = pop("print_frame_file")
            if file_input_no[0] is not None:
                _fno = file_input_no[0]
                file_input_no[0] = None
                stats["input_stmt_frame"] += 1
                return f"Input #{_fno}, {obj}"
            gfx = {"obj": f"#{obj}", "coords": []}
            stats["print_frame"] += 1
        elif m == "UCASE_FN":
            push(f"UCase$({pop('ucase')})", 2)
            stats["dispatch_string_fn"] += 1
        elif m == "COMMAND_FN":
            push("Command$()", 2)
            stats["command_fn"] += 1
        elif m == "CHDIR_STMT":
            stats["chdir"] += 1
            return f"ChDir {pop('chdir')}"
        elif m == "CURDIR_FN":
            push("CurDir$()", 2)
            stats["curdir"] += 1
        elif m == "DIR_FN_B":
            push("Dir$()", 2)   # 無引數形（BOS 後、結果存入）
            stats["dir_fn"] += 1
        elif m == "DIR_FN":
            push(f"Dir$({pop('dir')})", 2)
            stats["dir_fn"] += 1
        elif m == "LOG_FN":
            push(f"Log({pop('log')})", 2)
            stats["log_fn"] += 1
        elif m == "LOAD_DESC_STRING_FAR":
            push(desc_expr(m, ops[0] if ops else None), 2)
            stats["load_desc_string_far"] += 1
        elif m == "LOAD_FIELD_STRING":
            push(f"field_string_{ops[0]:04x}" if ops
                 else "field_string", 2)
            stats["load_field_string"] += 1
        elif m == "STORE_FIELD_STRING":
            _val = pop("field_string_val")
            stats["store_field_string"] += 1
            return (f"field_string_{ops[0]:04x} = {_val}" if ops
                    else f"field_string = {_val}")
        elif m in ("STORE_FIELD_DWORD_B", "LOAD_FIELD_DWORD_B",
                   "STORE_DESC_STRING_C"):
            if m == "LOAD_FIELD_DWORD_B":
                base = pop("field_dword_base")
                push(f"{base}.field_{ops[0]:04x}" if ops
                     else f"{base}.field", 2)
            elif m == "STORE_FIELD_DWORD_B":
                base = pop("field_dword_base")
                val = pop("field_store")
                stats["field_store"] += 1
                return (f"{base}.field_{ops[0]:04x} = {val}" if ops
                        else f"{base}.field = {val}")
            else:
                val = pop("field_store")
                stats["field_store"] += 1
                return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
            stats["field_load"] += 1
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
            stats["for_setup"] += 1
            return f"For {var} = {start} To {limit}"
        elif m in ("FOR_VARIANT", "FOR_VARIANT_B"):
            limit, start, var = pop("for"), pop("for"), pop("for")
            stats["for_setup"] += 1
            return f"For {var} = {start} To {limit}"
        elif m == "FOR_VARIANT_CODE":
            step_v, limit, start, var = (pop("for"), pop("for"),
                                         pop("for"), pop("for"))
            stats["for_setup"] += 1
            return f"For {var} = {start} To {limit} Step {step_v}"
        elif m in ("NEXT_INT", "NEXT_INT_B", "NEXT_VARIANT",
                   "NEXT_VARIANT_B", "FOR_NEXT_INT", "FOR_NEXT_INT_B"):
            stats["next_rendered"] += 1
            return f"Next {pop('next')}"
        elif m in ("PUSH_STRING_LIT", "PUSH_STRING_INLINE"):
            s = (insn.get("string") or "").replace('"', '""')
            push(f'"{s}"', 2)
        elif m == "PUSH_FRAME_WORDS":
            push("frame_words")
        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---
        elif tok in _VB23_ARRAY_LOAD_TOKENS or \
                m.startswith("LOAD_ARRAY_ELEM"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [pop("array_idx") for _ in range(dim)]
            push(f"{desc_expr('ARRAY', desc)}"
                 f"({', '.join(reversed(idx))})",
                 3 if "VARIANT" in m else
                 2 if any(k in m for k in ("SINGLE", "DOUBLE",
                          "CURRENCY", "LONG", "STRING", "DWORD"))
                 else 1)
        elif m == "STORE_ARRAY_TYPED":
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [pop("array_idx") for _ in range(dim)]
            # PUSH_TYPE_* 為 identity tag、不在堆疊上，不得再 pop 型別（第十一輪 B）
            val = pop("array_val")
            return (f"{desc_expr('ARRAY', desc)}"
                    f"({', '.join(reversed(idx))}) = {val}")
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
        elif m in ("GET_PROP_IDX_C", "SET_PROP_IDX_C", "SET_PROP_IDX_D"):
            # 第十三輪 A：敘述結尾索引屬性/預設屬性 store（handler
            # dx=0 索引屬性、dx=1 預設屬性，尾 dispatch kind0x12）。
            # operand=[dim,prop_id/control] 時堆疊 [value,index,obj]；
            # operand=[control] 時堆疊 [value,obj_ref]。
            if len(ops) >= 2:
                dim = ops[0] if 1 <= ops[0] <= 4 else 1
                obj = pop("prop_idx_obj")
                idx = [pop("prop_idx") for _ in range(dim)]
                val = pop("prop_idx_val")
                if 0xC000 <= ops[1] < 0xD000:
                    target = f"{obj}.prop_{ops[1] - 0xC000:02x}"
                else:
                    target = desc_expr(m, ops[1])
                stats["prop_idx_store"] += 1
                return f"{target}({', '.join(reversed(idx))}) = {val}"
            pop("prop_obj_ref")
            val = pop("prop_val")
            stats["prop_idx_store"] += 1
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m in ("GET_PROP_IDX", "SET_PROP_IDX", "LOAD_PROP_REF",
                   "GET_PROP_IDX_B", "SET_PROP_IDX_B"):
            dim = ops[0] if len(ops) > 1 and 1 <= ops[0] <= 4 else 1
            operand = ops[1] if len(ops) > 1 else (ops[0] if ops
                                                    else None)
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
                if stack and stack[-1].startswith('"'):
                    # 第十一輪 D：堆疊字串字面值為此 byref 引數的值，
                    # 不得被 arg_ref 佔位覆蓋遺失（E_ARG_VALUE_LOST）
                    val = pop_expr()
                    args.append(f"arg_ref({val})")
                    stats["arg_value_from_stack"] += 1
                else:
                    args.append(f"arg_ref_{ops[0] if ops else 0}")
                push(args[-1], 2)
            else:
                width = 3 if "VARIANT" in m else (
                    1 if m == "LOAD_DESC_BYTE" else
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
            if m.startswith("VARIANT_") and len(stack) >= 3 and \
                    stack[-1] in ("2", "3", "4", "5", "6", "7", "8") and \
                    stack[-3] in ("2", "3", "4", "5", "6", "7", "8"):
                # [A, tag, B, tag] 形：雙標籤剝除（Chr$ & Chr$ 等）
                _tb = pop_expr(); _bv = pop_expr()
                _ta = pop_expr(); _av = pop_expr()
                push(f"({_av} {_VB23_BINOPS[m]} {_bv})",
                     _VB23_BINOP_WIDTH.get(m, 3))
                stats["variant_tag_strip"] += 1
                return None
            if m.startswith("VARIANT_") and len(stack) >= 3 and \
                    stack[-1] == "8" and \
                    ("$" in stack[-2] or stack[-2].startswith('"')):
                # [A, B(string), tag8] 形：右標籤剝除
                pop_expr(); _bv = pop_expr(); _av = pop("binop")
                push(f"({_av} {_VB23_BINOPS[m]} {_bv})",
                     _VB23_BINOP_WIDTH.get(m, 3))
                stats["variant_tag_strip"] += 1
                return None
            if len(stack) == 1 and m.startswith("CMP_"):
                # 第十一輪 B：Select Case 整數測試左值在 frame
                # 槽、堆疊只剩 Case 常數；同 CMP_VARIANT_TEST
                # 既有 select_expr 身分名呈現（真運算式未還原）
                b, a = pop_expr(), "select_expr"
                stmt_notes.append("Select 左值 select_expr 身分名"
                                  "（真運算式未還原）")
                stats["select_test_left_identity"] += 1
            else:
                b, a = pop("binop"), pop("binop")
            width = 3 if m.startswith("VARIANT_") and \
                _VB23_BINOPS[m] in ("Or", "Xor", "Eqv", "Imp") else \
                _VB23_BINOP_WIDTH.get(m, 1)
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
        # --- 圖形/Print frame（第十一輪 B Tier A：handler 證實）---
        elif m in ("GFX_FRAME_OPEN", "VARIANT_FRAME_OP", "ARG_FRAME"):
            obj = pop("graphics_obj")
            gfx = {"obj": obj, "coords": []}
            stats["graphics_frame"] += 1
        elif m in _VB23_GRAPHICS_COORD:
            y, x = pop("graphics_coord"), pop("graphics_coord")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            gfx["coords"].append((x, y))
            stats["graphics_coord"] += 1
        elif m in ("LINE_CLOSER", "RUNTIME_OP_DESC84"):
            color = pop("graphics_color")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = None
            stats["graphics_stmt"] += 1
            box = " B" if ops and ops[0] else ""
            return f"{obj}.Line {coords}, {color}{box}"
        elif m == "PSET_CLOSER":
            color = pop("graphics_color")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = None
            stats["pset_stmt"] += 1
            return f"{obj}.PSet ({coords}), {color}"
        elif m == "GFX_COLOR_SET":
            color = pop("graphics_color")
            if gfx is not None:
                gfx["color"] = color
            stats["graphics_color_set"] += 1
        elif m == "CIRCLE_CLOSER":
            # 半徑在偽堆疊上（座標後、顏色經 GFX_COLOR_SET 先 pop）：
            # 第十二輪 B 樣本 token 序證實，pop 半徑運算式
            radius = pop("circle_radius")
            coords = ", ".join(f"({x}, {y})" for x, y in (gfx or {}).get("coords", []))
            obj = (gfx or {}).get("obj", "?")
            color = (gfx or {}).get("color", "?")
            extra = (gfx or {}).get("extra", [])
            gfx = None
            stats["circle_stmt"] += 1
            _tail = (", " + ", ".join(extra)) if extra else ""
            return f"{obj}.Circle ({coords}), {radius}, {color}{_tail}"
        elif m in ("PRINT_ITEM", "PRINT_ITEM_SINGLE",
                   "PRINT_ITEM_DOUBLE"):
            item = pop("print_item")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            obj = gfx["obj"]
            gfx = None
            stats["print_stmt"] += 1
            return f"{obj}.Print {item}"
        elif m == "PRINT_NEWLINE":
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            obj = gfx["obj"]
            gfx = None
            stats["print_stmt"] += 1
            return f"{obj}.Print"
        # --- 呼叫（真呼叫家族；operand=[nargs, 描述子/slot]）---
        elif tok in direct_tokens or m == "CALL_PROC_C":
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
            if m == "CALL_PROC_C":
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
        elif m.startswith("IF_BRANCH2") and len(ops) >= 2:
            # Select dispatch 雙目標分支：真跳 Case 本體 ops[1]、
            # 假跳下一 Case 測試 ops[0]（舊版只呈假跳且目標反了）
            cond = pop("if_cond")
            stats["select_dispatch_branch"] += 1
            stmt_notes.append("Select dispatch 雙目標分支")
            # 原型（第十一輪 C）：dual 假路徑 handler dup Select 值，
            # 線性堆疊模型須把左值推回供下一 Case 測試；字串/Variant
            # cmp 已 peek 保留左值（stack 頂即左值）時不重複推。
            _cm = re.match(r"^\((.*) = (.*)\)$", cond)
            if _cm:
                _left = _cm.group(1)
                if _left == "?" or re.fullmatch(
                        r"-?\d+#?|\".*\"", _left):
                    _left = "select_expr"
                    cond = f"(select_expr = {_cm.group(2)})"
                    stmt_notes.append(
                        "Select 左值 select_expr 身分名（真運算式未還原）")
                if not stack or stack[-1] != _left:
                    _w = 2 if m.endswith(("_F", "_D")) else \
                        3 if m == "IF_BRANCH2" else 1
                    push(_left, _w)
            elif " And " not in cond and re.match(
                    r"^\((-?\d+#?)\s*(<=|>=|<>|<|>)\s*"
                    r"(.+)\)$", cond):
                _im = re.match(r"^\((-?\d+#?)\s*(<=|>=|<>|<|>)\s*"
                               r"(.+)\)$", cond)
                stmt_notes.append(
                    "Select 左值 select_expr 身分名"
                    "（真運算式未還原）")
                cond = (f"(select_expr {_im.group(2)} "
                        f"{_im.group(3)})")
                if not stack or stack[-1] != "select_expr":
                    push("select_expr", 1)
            elif re.fullmatch(r"\((-?\d+#?)\)", cond):
                _bv = re.fullmatch(r"\((-?\d+#?)\)", cond).group(1)
                stmt_notes.append(
                    "Select 左值 select_expr 身分名"
                    "（真運算式未還原）")
                cond = f"(select_expr = {_bv})"
                if not stack or stack[-1] != "select_expr":
                    push("select_expr", 1)
            elif re.fullmatch(r"-?\d+#?|\".*\"", cond):
                # cmp 結果遺失、堆疊頂為 Case 值字面：明標身分名改寫
                stmt_notes.append(
                    "Select 左值 select_expr 身分名（真運算式未還原）")
                cond = f"(select_expr = {cond})"
                if not stack or stack[-1] != "select_expr":
                    push("select_expr", 1)
            return (f"If ({cond}) Then GoTo @{ops[1]:#x} "
                    f"Else GoTo @{ops[0]:#x}")
        elif m in ("WHILE_HEAD", "DO_WHILE_HEAD"):
            cond = pop("while_cond")
            tgt = ops[-1] if ops else None
            word = "While" if m == "WHILE_HEAD" else "Do While"
            stats["while_head"] += 1
            return (f"{word} ({cond}) ' exit @{tgt:#x}"
                    if tgt is not None else f"{word} ({cond})")
        elif m.startswith("LOOP_COND"):
            # 第十一輪 C 定案：kind46/48/4c handler 真跳（pop/jcxz 跳過
            # operand、非零跳 operand）。向後=Loop While；向前=Do Until
            # 頭或 If-Then-Exit/GoTo（無 Loop 回邊時不可逕稱 Do，推定明標）
            cond = pop("loop_cond")
            tgt = ops[-1] if ops else None
            kind = m.rsplit("_", 1)[1].lower()
            stats["loop_cond"] += 1
            if tgt is not None and tgt < insn["off"]:
                stmt_notes.append(
                    f"Loop While 尾條件 kind{kind} 真跳回頭")
                return f"Loop While ({cond}) ' kind{kind} head @{tgt:#x}"
            stmt_notes.append(
                f"真跳向前 kind{kind}（Do Until 頭/If-Exit 推定）")
            return (f"If ({cond}) Then GoTo @{tgt:#x} ' kind{kind} 真跳"
                    if tgt is not None else f"If ({cond}) Then GoTo")
        elif m == "IF_FALSE_COND31":
            # kind31 handler 假跳；向後=Loop Until 尾條件（4/4 向後）
            cond = pop("loop_cond")
            tgt = ops[-1] if ops else None
            stats["loop_cond"] += 1
            if tgt is not None and tgt < insn["off"]:
                stmt_notes.append("Loop Until 尾條件 kind31 假跳回頭")
                return f"Loop Until ({cond}) ' kind31 head @{tgt:#x}"
            return (f"If ({cond}) = False Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")
        elif m in ("WEND_BRANCH", "LOOP_BRANCH"):
            tgt = ops[-1] if ops else None
            word = "Wend" if m == "WEND_BRANCH" else "Loop"
            stats["loop_tail"] += 1
            return (f"{word} ' head @{tgt:#x}"
                    if tgt is not None else word)
        elif m.startswith("EXIT_BRANCH"):
            tgt = ops[-1] if ops else None
            stats["exit_branch"] += 1
            _epi = [i["off"] for i in insns if (i["mnemonic"] or "") in
                    ("PROC_EPILOGUE", "END_PROC")]
            if tgt is not None and _epi and tgt >= min(_epi) - 2:
                # 第二十輪 C P3：落點程序尾，Exit 種類不可區分（R9 補洞）
                reasons["exit_ambiguous"] += 1
                stats["exit_ambiguous_downgraded"] += 1
            stmt_notes.append("Exit kind 0x3c（Exit For/Do 依目標推定）")
            return (f"Exit ' kind3c -> @{tgt:#x}"
                    if tgt is not None else "Exit")
        elif m == "ON_ERROR_GOTO":
            tgt = ops[-1] if ops else None
            stats["on_error"] += 1
            if tgt == 0xFFFF:
                return "On Error Resume Next"
            return (f"On Error GoTo @{tgt:#x}"
                    if tgt is not None else "On Error GoTo")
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
        elif m == "STR_EQ_SELECT":
            right = pop("case_test")
            if stack and stack[-1] not in ("0", "1", "frame_space", "?"):
                left = stack[-1]
            else:
                left = "select_expr"
                if stack:
                    stack[-1] = left
                else:
                    push(left, 2)
                stmt_notes.append("Select 左值 select_expr 身分名"
                                  "（真運算式未還原）")
                stats["select_test_left_identity"] += 1
            push(f"({left} = {right})")
        elif m.startswith("CASE_RANGE"):
            # 第十二輪 D：handler pop hi/lo、值在下層，範圍含界
            # 比較 push bool。界限字面才建模；運算式界限（ICICLE
            # FPU 形狀）證據不足保留 partial 明標。
            hi_v, lo_v = pop("case_range"), pop("case_range")
            _lit = r'-?\d+(?:\.\d+)?#?|".*"'
            lo_v = lo_v[1:-1] if re.fullmatch(r'\(-\d+#?\)', lo_v)                 else lo_v
            hi_v = hi_v[1:-1] if re.fullmatch(r'\(-\d+#?\)', hi_v)                 else hi_v
            _bound_ok = lambda _v: _v not in ("?", "frame_space") and \
                not re.search(r" (?:And|Or|<=|>=|<>) ", _v)
            if _bound_ok(lo_v) and _bound_ok(hi_v) and \
                    (re.fullmatch(_lit, lo_v) or
                     re.fullmatch(_lit, hi_v)):
                val = stack[-1] if stack and not re.fullmatch(
                    _lit, stack[-1]) and stack[-1] != "?" \
                    else "select_expr"
                if val == "select_expr":
                    stmt_notes.append(
                        "Select 左值 select_expr 身分名"
                        "（真運算式未還原）")
                    stats["select_test_left_identity"] += 1
                push(f"({lo_v} <= {val} And {val} <= {hi_v})")
                stats["case_range"] += 1
                stmt_notes.append(f"Case Range {lo_v} To {hi_v}")
            else:
                reasons["explicit:CASE_RANGE_UNMODELLED"] += 1
                stmt_notes.append(
                    "Case Range 界限運算式未建模（Tier B 明標）")
                push(lo_v, 2)
                push(hi_v, 2)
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
        elif m == "INIT_LOCAL_DESC":
            # 第十一輪 B：For/Next Variant 迴圈變數參照
            # （operand=local offset）；舊版 identity 不 push，
            # FOR/NEXT pop var 下溢呈 For ? / Next ?
            push(desc_expr(m, ops[0] if ops else None), 3)
            stats["init_local_var"] += 1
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
            if stack and stack[-1].startswith("call:"):
                # pop() 經 pop_expr 會剝 call: 前綴，須先看堆疊頂
                # （第二十五輪 A：comment_only 最大池根因）
                _v = pop_expr()
                stats["call_frame_call_stmt"] += 1
                return "Call " + _v
            _v = pop("cleanup")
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
    pending_bare = None     # (record_idx, end_depth) 待下一敘述消費判定
    for idx, (_bos_off, stmt) in enumerate(kept):
        stats["statements"] += 1
        if prev_partial:
            del stack[prev_depth:]
            del widths[prev_depth:]
            gfx = None
        if stack and stack[-1].startswith("call:"):
            nxt_insns = meaningful(stmt)
            nxt = nxt_insns[0]["mnemonic"] or "" if nxt_insns else ""
            _all_mn = [i["mnemonic"] or "" for i in nxt_insns]
            # 第十一輪 B：下一敘述任一 token 消費型即保留 call 回傳
            consuming = any(_m in _VB23_BINOPS or _m.startswith(
                ("STORE_", "SET_PROP", "IF_", "CASE_", "BRANCH_TYPED",
                 "VARIANT", "CMP_", "GET_PROP", "RESOLVE_PROP",
                 "LOAD_ARRAY", "STORE_ARRAY", "BOOL_", "NEG_", "ABS_",
                 "LEFT_", "RIGHT_", "SPACE_", "STRING_", "LTRIM",
                 "RTRIM", "LEN_", "STR_", "CHR_", "MID_", "CALL_METHOD",
                 "VARIANT_FRAME", "RUNTIME_OP", "GRAPHICS", "GFX_",
                 "PRINT_", "LINE_", "PSET_", "FORMAT_", "COERCE_",
                 "WHILE_", "DO_", "LOOP_", "DUP_", "FOR", "NEXT",
                 "SELECT")) for _m in _all_mn) \
                or nxt.startswith(
                ("STORE_", "SET_PROP", "IF_", "CASE_", "BRANCH_TYPED",
                 "VARIANT", "CMP_", "GET_PROP", "RESOLVE_PROP",
                 "LOAD_ARRAY", "STORE_ARRAY", "BOOL_", "NEG_", "ABS_",
                 "LEFT_", "RIGHT_", "SPACE_", "STRING_", "LTRIM",
                 "RTRIM", "LEN_", "STR_", "CHR_", "MID_", "CALL_METHOD",
                 "VARIANT_FRAME", "RUNTIME_OP", "GRAPHICS",
                 "DIM_", "TYPE_", "TAG_", "PUSH_TYPE", "LOCAL_CLEANUP",
                 "CALL_FRAME", "ADJ_SP", "SELECT", "FOR", "NEXT",
                 "FORMAT_", "RND_", "COERCE_", "WHILE_", "DO_",
                 "LOOP_", "EXIT_", "ON_ERROR", "DUP_",
                 "END_SELECT", "BREAK_", "ARG_FRAME"))
            if not consuming:
                pop_expr()
        prev_depth = len(stack)
        _min_depth[0] = len(stack)
        before = sum(reasons.values())
        _before_reasons = dict(reasons)
        stmt_notes = []
        rendered_parts = []
        for insn in stmt:
            r = step(insn)
            if r is not None:
                rendered_parts.append(r)
        bare_residual = False
        _mns = [(i["mnemonic"] or "") for i in stmt]
        if not rendered_parts and "END_STMT" in _mns:
            # v22 D P2：END_STMT（End）原在 identity 前綴不渲染，
            # 堆疊殘留被誤呈裸片段（Icicle @0x460）；建模渲染 End。
            rendered_parts = ["End"]
            stmt_notes.append("END_STMT 渲染 End（handler 推測，第二十二輪 D）")
            stats["end_stmt_rendered"] += 1
        if rendered_parts:
            parts = rendered_parts
        elif stack and any(m in ("DUP_SELECT", "DUP_SELECT_B")
                           for m in _mns):
            # v22 D P3：Select Case 頭裸呈陣列片段（Crossword
            # Buffer_Proc2 @0x2552）；建模渲染 Select Case <expr>。
            parts = [f"Select Case {stack[-1]}"]
            stmt_notes.append("DUP_SELECT Select Case 頭（第二十二輪 D）")
            stats["select_head_rendered"] += 1
        elif stack:
            rendered = stack[-1]
            if len(stack) > prev_depth + 1:
                # 裸運算式堆疊殘留：多為跨 BOS 運算式延續（後續敘述
                # 消費），少數為遺失（B §5 VB3-030）；無法在當下區分，
                # 只計數+註記不標 partial，避免誤降（BCRYP 實測 205 句
                # 多為 Select 字串值延續）
                stats["bare_expr_residual"] += 1
                bare_residual = True
                stmt_notes.append(
                    f"堆疊殘留 {len(stack) - prev_depth - 1} 個運算式"
                    "（跨敘述延續或遺失未區分）")
            if rendered.startswith("call:"):
                rendered = rendered[5:] if ".method_" in rendered \
                    else "Call " + rendered[5:]
            parts = [rendered]
        else:
            parts = ["' （無運算式/宣告清理）"]
        # 第十二輪 E：抽查守衛（誠實降級，不改分母）
        if sum(reasons.values()) == before:
            _joined = " ".join(parts)
            if re.search(r"\(\?|[\(=,] \? [\),]|\? \*|\* \?", _joined):
                reasons["placeholder_operand"] += 1
                stmt_notes.append("含 ? 占位運算元，降 partial（第十二輪 E）")
                stats["placeholder_operand_downgraded"] += 1
            elif not rendered_parts and len(parts) == 1 and \
                    re.fullmatch(r"-?\d+#?", parts[0].strip()) and stmt and \
                    all((i["mnemonic"] or "").startswith(
                        _VB23_IDENTITY_PREFIX + ("BRANCH", "MARK"))
                        for i in stmt):
                reasons["spurious_literal"] += 1
                stmt_notes.append("MARK-only 虛構字面值，降 partial（第十二輪 E）")
                stats["spurious_literal_downgraded"] += 1
            else:
                _gr = _vb23_guard_reason_v13(parts)
                if _gr:
                    reasons[_gr] += 1
                    stmt_notes.append(f"{_gr}，降 partial（第十三輪 E）")
                    stats[f"{_gr}_downgraded"] += 1
        if rendered_parts and sum(reasons.values()) == before:
            _resid = stack[prev_depth:]
            if len(_resid) >= 2 and "select_expr" not in _resid \
                    and not any((i["mnemonic"] or "") in
                                ("DUP_SELECT", "DUP_SELECT_B")
                                for i in stmt) \
                    and not all(
                    x in ("0", "select_expr") or x.startswith("call:")
                    for x in _resid):
                # 第二十一輪整合修正：DUP_SELECT 合法 dup select 值
                # 供下一 Case 測試（resid 為 dup 對），非運算元
                # 遺失，豁免（Select 結構化測試回歸）
                # 第二十輪 C P2：運算元遺失守衛（見 work_v20/c_semantic）
                reasons["expr_operand_lost"] += 1
                stmt_notes.append("expr_operand_lost，降 partial（第二十輪 C）")
                stats["expr_operand_lost_downgraded"] += 1
        if rendered_parts and sum(reasons.values()) == before:
            _resid1 = stack[prev_depth:]
            if len(_resid1) == 1 and _resid1[0] not in ("0", "select_expr") \
                    and not _resid1[0].startswith("call:") \
                    and re.search(r"Sgn\((-?\d+(\.\d+)?#?|\(-1\))\)",
                                  " ".join(parts)):
                # v22 D P4：Sgn(字面值) 且真運算元 resid=1 遺失
                # （v21 E_EXPR_OPERAND_LOST_RESID1 同形，全池 11 句；
                # SGN_FN 真語意未定案，先誠實降級不猜建模）
                reasons["expr_operand_lost_resid1"] += 1
                stmt_notes.append(
                    "expr_operand_lost_resid1，降 partial（第二十二輪 D）")
                stats["expr_operand_lost_resid1_downgraded"] += 1
        partial = sum(reasons.values()) > before
        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]
        if partial:
            stats["partial"] += 1
        else:
            stats["restored"] += 1
        branch_mns = [i["mnemonic"] or "" for i in stmt
                      if re.match(r"(IF_|CASE_BRANCH|BRANCH|FOR|NEXT|SELECT"
                                  r"|WHILE_|DO_|LOOP_|WEND_|EXIT_)",
                                  i["mnemonic"] or "")]
        records.append({"parts": parts, "partial": partial,
                        "off": stmt[0]["off"], "notes": list(stmt_notes),
                        "branch_mns": branch_mns})
        # 第十一輪 D：上一句 bare 殘留未被本敘述消費（最低深度未跌破
        # 其結束深度、且本敘述非 Select peek 測試）時回溯降 partial，
        # 誠實降級（E_BARE_FRAGMENT）；只改分類，不回滾堆疊渲染。
        if pending_bare is not None:
            pidx, pend_depth, bare_text = pending_bare
            peek = any((i["mnemonic"] or "") in
                       ("CMP_VARIANT_TEST", "STR_EQ_SELECT",
                        "DUP_SELECT", "DUP_SELECT_B")
                       or (i["mnemonic"] or "").startswith(
                           ("SELECT", "IF_BRANCH2"))
                       for i in stmt)
            consumed = peek or (_min_depth[0] is not None
                                and _min_depth[0] < pend_depth)
            # 第十二輪 E：機械消費但殘留文字未出現在下句渲染、且非
            # 合法裸敘述關鍵字開頭 -> 片段遺失，誠實降級
            _legit = bare_text.startswith(
                ("Next", "Close", "Open ", "Print", "Line", "PSet",
                 "Circle", "Call ", "End", "Exit", "Return", "GoTo",
                 "If ", "Select", "Case", "For ", "Do", "Loop",
                 "While", "Wend", "MsgBox", "SendKeys", "DoEvents"))
            if consumed and records[pidx].get("_bare_reason"):
                reasons[records[pidx]["_bare_reason"]] -= 1
                if reasons[records[pidx]["_bare_reason"]] <= 0:
                    del reasons[records[pidx]["_bare_reason"]]
                stats["bare_continuation_restored"] += 1
            if consumed and not peek and not _legit and \
                    bare_text not in " ".join(parts) and \
                    not records[pidx]["partial"]:
                records[pidx]["partial"] = True
                records[pidx]["notes"].append(
                    "bare 殘留未出現在下句渲染，降 partial（第十二輪 E）")
                stats["restored"] -= 1
                stats["partial"] += 1
                stats["bare_residual_downgraded"] += 1
                if not records[pidx].get("_bare_reason"):
                    reasons["bare_residual_not_rendered"] += 1
            if not consumed and not records[pidx]["partial"]:
                records[pidx]["partial"] = True
                records[pidx]["notes"].append(
                    "bare 殘留未被下一敘述消費，降 partial"
                    "（第十一輪 D 誠實降級）")
                stats["restored"] -= 1
                stats["partial"] += 1
                stats["bare_residual_downgraded"] += 1
                if not records[pidx].get("_bare_reason"):
                    reasons["bare_residual_unconsumed"] += 1
            pending_bare = None
        _bare_paren = (not rendered_parts and len(parts) == 1
                       and parts[0].lstrip().startswith("("))
        if (bare_residual or _bare_paren) and not partial:
            pending_bare = (len(records) - 1, len(stack), parts[0])
        elif not rendered_parts and len(parts) == 1 and partial and \
                set(_delta_reasons) <= {"bare_array_fragment",
                                        "bare_var_ident"}:
            # v24A: 先暫記 restored，下一敘述未消費才回溯降級
            records[-1]["partial"] = False
            stats["restored"] += 1
            stats["partial"] -= 1
            pending_bare = (len(records) - 1, len(stack), parts[0])
            records[-1]["_bare_reason"] = next(iter(_delta_reasons))
        prev_partial = partial
    if pending_bare is not None:
        pidx = pending_bare[0]
        if not records[pidx]["partial"]:
            records[pidx]["partial"] = True
            records[pidx]["notes"].append(
                "bare 殘留至程序尾未消費，降 partial（第十一輪 D）")
            stats["restored"] -= 1
            stats["partial"] += 1
            stats["bare_residual_downgraded"] += 1
            if not records[pidx].get("_bare_reason"):
                reasons["bare_residual_unconsumed"] += 1
    for key, val in reasons.items():
        stats[f"reason_{key}"] = val
    struct_lines, struct_stats = _vb23_structure(
        records, statements, kept, stmt_index_by_off)
    stats.update(struct_stats)
    if signature and signature.get("text"):
        lines = [signature["text"] + f"  ' {src}",
                 f"' 簽名：{signature.get('source', '')}"
                 + ("；參數名/ByVal-ByRef 為標準慣例推定"
                    if signature.get("types_proven")
                    and signature.get("params") else "")
                 ] + struct_lines + [f"End {signature['kind']}"]
    else:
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
    """第十輪：真模組描述子鏈 + 泛化 id2 模板記錄（work_v10/indirect）。
    seg3 offset72 起 64B/筆、w15 下一模組、w13 程序數，code seg 以
    累計程序數對應（大模組跨 seg）；模板記錄 [md][size][0][30]
    tag 不限，唯一性/size 偶數/slot 檢查/初值對到已知 proc/ext
    描述子、proc 目標 w7 高 byte=2*nargs 驗證。命中 44/255
    （第九輪 39/255）；無模板模組 211 次維持未解不猜。
    回傳 {(seg,slot): desc_off}。"""
    blob = None
    for res in ne.resources:
        if res["type"] == "RCDATA" and res["id"] == 2:
            blob = ne.resource_bytes(res)
            break
    if not blob or len(ne.segments) < 3:
        return {}
    seg3 = ne.segment_bytes(ne.segments[2])
    chain, seen_md, md = [], set(), 72
    while md != 0xFFFF and md not in seen_md and md + 64 <= len(seg3):
        seen_md.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))
        if w[0] != 22 or w[21] != 0xFFFD or w[29] != 256:
            break
        chain.append((md, w))
        md = w[15]
    if not chain:
        return {}
    counts = {d["seg"]["index"]: len(d["procs"]) for d in seg_data}
    mods = [(m, w[13]) for m, w in chain if w[13] > 0]
    seg_md, mi = {}, 0
    remain = mods[0][1] if mods else 0
    for seg in sorted(counts):
        if mi >= len(mods):
            break
        seg_md[seg] = mods[mi][0]
        remain -= counts[seg]
        if remain <= 0:
            mi += 1
            remain = mods[mi][1] if mi < len(mods) else 0
    templates = collections.defaultdict(list)
    for m, _w in chain:
        pat = struct.pack("<H", m)
        start = 0
        while True:
            o = blob.find(pat, start)
            if o < 0 or o + 8 > len(blob):
                break
            start = o + 1
            # 第十一輪 C：id2 模組區塊 byte-packed，模板記錄可奇數 offset
            _m, size, c, d = struct.unpack_from("<4H", blob, o)
            if size and size % 2 == 0 and size <= 16384 and c == 0 \
                    and d == 30 and o + 4 + size <= len(blob):
                templates[m].append((size, o + 4))
    proc_recs = seg3info.get("proc_records") or {}
    known = set(proc_recs) | set(seg3info.get("ext_records") or ())
    result = {}
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        recs = templates.get(seg_md.get(seg_idx), [])
        if not recs:
            continue
        # 第二十三輪 D：多模板投票——同一 (seg,slot) 在所有候選模板
        # 中指向同一已知描述子（且 proc nargs 驗證通過）才定案；
        # 單模板為其特例。模板間不一致者維持未解不猜。
        votes = collections.defaultdict(collections.Counter)
        for insn in d["insns"]:
            if insn["token"] != indirect_token or \
                    len(insn["operands"]) < 2:
                continue
            nargs, slot = insn["operands"][0], insn["operands"][1]
            if slot % 2:
                continue
            for size, data_off in recs:
                if slot + 2 > size:
                    continue
                val = struct.unpack_from("<H", blob, data_off + slot)[0]
                if not val or (val & ~7) not in known:
                    continue
                desc = val & ~7
                if desc in proc_recs:
                    w7 = proc_recs[desc][7] \
                        if len(proc_recs[desc]) > 7 else 0
                    if (w7 >> 8) not in (nargs, 2 * nargs):
                        continue
                votes[slot][desc] += 1
        for slot, counter in votes.items():
            if len(counter) == 1:
                result[(seg_idx, slot)] = next(iter(counter))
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
    code_segs = [s for s in ne.segments if s["index"] >= 4
                 and not (s["flags"] & 0x0100)]  # 第22輪A：0x0100 段為描述子/資料段非 p-code 模組（FontMonster seg4）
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
    for seg in [s for s in ne.segments if s["index"] >= 4
                and not (s["flags"] & 0x0100)]:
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

    # Declare：池函式 + 外部描述子。第二十四輪 B 破解對應鍵：
    # ext w23 = 90 + (池記錄 offset - pool_start)，即池記錄在全域
    # 符號表的偏移（符號表基底 90=0x5A，首筆 DLL 符號）；ext w20 =
    # 其 DLL 池記錄的符號偏移。舊 link=w23 是誤配：池 link 為雜湊鏈
    # 下一符號偏移（Spades27 BitBlt link298=GetWindowDC 符號，真
    # BitBlt ext w23=98=90+8）。全 147 支驗證：池函式 1476/1484、
    # ext 1516/1531 對上（修池解析/ext 變體後見報告）；同符號多 ext
    # = 同 Declare 在多模組宣告（重複描述子合併）。
    ext_recs = seg3info["ext_records"]
    ext_by_w23 = {}
    for off, w in ext_recs.items():
        if w[23]:
            ext_by_w23.setdefault(w[23], []).append(off)
    _pool_start = declare_pool["pool_start"] if declare_pool else 0
    _sym_name = {}
    _sym_dll = {}
    if declare_pool:
        for _rec in declare_pool["records"]:
            _sym = 90 + _rec["off"] - _pool_start
            _sym_name[_sym] = _rec["name"]
            if _rec["is_dll"]:
                _sym_dll[_sym] = _rec["name"]
    # 第二十三輪 D：ext 描述子呼叫點蒐集（nargs/frame bytes）與
    # w12 區塊差推定 nargs（NOISY 模組1 差=22+8*nargs 實測，推定）。
    _ext_calls = collections.defaultdict(list)
    _direct_toks = VB23_DIRECT_CALL_TOKENS[version]
    _indirect_tok = VB23_INDIRECT_CALL_TOKEN[version]
    indirect_map = _vb23_id2_indirect_map(
        ne, seg3info, seg_data, _indirect_tok)
    for _d in seg_data:
        _insns = _d["insns"]
        _seg_idx = _d["seg"]["index"]
        for _i, _insn in enumerate(_insns):
            _target = None
            if _insn["token"] in _direct_toks and \
                    len(_insn["operands"]) >= 2 and \
                    _insn["operands"][1] in ext_recs:
                _target = _insn["operands"][1]
            elif _insn["token"] == _indirect_tok and \
                    len(_insn["operands"]) >= 2:
                _t = indirect_map.get((_seg_idx, _insn["operands"][1]))
                if _t in ext_recs:
                    _target = _t
            if _target is not None:
                _frame = None
                for _j in range(_i - 1, max(_i - 6, -1), -1):
                    if _insns[_j]["mnemonic"] == "CALL_FRAME_PUSH" and \
                            _insns[_j]["operands"]:
                        _frame = _insns[_j]["operands"][0]
                        break
                _ext_calls[_target].append(
                    (_insn["operands"][0], _frame))
    _ext_sig = {}
    _by_module = collections.defaultdict(list)
    for _off, _w in ext_recs.items():
        _by_module[_w[10]].append(_off)
    # 第二十四輪 B：w12 區塊 = 表頭（依 DLL 名長）+ 8B/引數。
    # 全語料呼叫點 nargs 已知者驗證：差-8*nargs 恰等表頭
    # 568/634；可整除推定精確率 568/590=96.3%（推定明標，
    # 不計證實完整簽名）。舊 22+8n 公式因誤配身分而失效。
    _W12_BASE = {4: 16, 5: 18, 6: 18, 7: 20, 8: 22, 9: 22,
                 10: 24, 11: 24, 12: 26}
    _w12_nargs = {}
    for _offs in _by_module.values():
        _offs.sort(key=lambda o: ext_recs[o][12])
        for _a, _b in zip(_offs, _offs[1:]):
            _diff = ext_recs[_b][12] - ext_recs[_a][12]
            _dll = _sym_dll.get(ext_recs[_a][20], "")
            _base = _W12_BASE.get(len(_dll))
            if _base is not None and 0 < _diff <= 300 \
                    and (_diff - _base) % 8 == 0 \
                    and 0 <= (_diff - _base) // 8 <= 20:
                _w12_nargs[_a] = (_diff - _base) // 8
    for _off, _w in ext_recs.items():
        _calls = _ext_calls.get(_off, [])
        _nargs_set = {c[0] for c in _calls}
        _frames = {c[1] for c in _calls if c[1] is not None}
        _nargs = _nargs_set.pop() if len(_nargs_set) == 1 else None
        _nargs_source = "呼叫點 operand（證實）" if _nargs is not None \
            else None
        # w12 推定 nargs 僅在無呼叫點時入簽名並明標推定（見上）。
        _frame = _frames.pop() if len(_frames) == 1 else None
        _ret_code = (_w[6] >> 8) if (_w[6] & 0xFF) == 2 else 0
        _ext_sig[_off] = {
            "is_function": (_w[6] & 0xFF) == 2,
            "return_type_code": _ret_code,
            "return_type": ARG_TYPES.get(_ret_code) if _ret_code else None,
            "nargs": _nargs, "nargs_source": _nargs_source,
            "frame_bytes": _frame, "call_sites": len(_calls),
            "w6": _w[6],
        }
    declares = []
    declare_name_by_desc = {}
    link_matched = 0
    if declare_pool:
        for fn in declare_pool["functions"]:
            sym = 90 + fn["off"] - _pool_start
            desc_offs = ext_by_w23.get(sym, [])
            desc_off = desc_offs[0] if desc_offs else None
            for _o in desc_offs:
                declare_name_by_desc[_o] = fn["name"]
            if desc_offs:
                link_matched += 1
            # 同符號多描述子合併證據（同 Declare 多模組宣告）
            sigs = [_ext_sig[o] for o in desc_offs]
            sig_info = sigs[0] if sigs else None
            dll_name = fn["dll"]
            for _o in desc_offs:
                if ext_recs[_o][20] in _sym_dll:
                    dll_name = _sym_dll[ext_recs[_o][20]]
                    break
            nargs_set = {s["nargs"] for s in sigs
                         if s["nargs"] is not None}
            nargs = nargs_set.pop() if len(nargs_set) == 1 else None
            nargs_src = "呼叫點 operand（證實）" if nargs is not None \
                else None
            if nargs is None and desc_offs:
                _guesses = {_w12_nargs[o] for o in desc_offs
                            if o in _w12_nargs}
                if len(_guesses) == 1:
                    nargs = _guesses.pop()
                    nargs_src = ("w12 區塊差推定（表頭+8B/引數，"
                                 "全語料精確率 96.3%，推定）")
            frames = {s["frame_bytes"] for s in sigs
                      if s["frame_bytes"] is not None}
            frame = frames.pop() if len(frames) == 1 else None
            call_sites = sum(s["call_sites"] for s in sigs)
            if sig_info and nargs is not None:
                kind = "Function" if sig_info["is_function"] else "Sub"
                arg_str = ", ".join(f"arg{k + 1} As Any"
                                    for k in range(nargs))
                ret = (f" As {sig_info['return_type']}"
                       if sig_info["return_type"] else "")
                signature = (f"Declare {kind} {fn['name']} "
                             f"Lib \"{dll_name}\" ({arg_str}){ret}")
                # 核心簽名證實 = 名稱/Lib（符號偏移鍵）+ kind/回傳
                # （w6）+ nargs（呼叫點）；逐引數型別/ByVal/引數名
                # 未解（Any/argN 推定），故 signature_complete 僅在
                # nargs 證實時為 True 並於證據欄明標型別未解，
                # 與 VB1 完整（含型別）口徑分開揭露。
                complete = nargs_src.startswith("呼叫點")
                evidence = (
                    "名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；"
                    "Function/Sub+回傳型別 ext w6；"
                    f"nargs {nargs_src}；"
                    "引數名生成 argN、型別 Any（逐引數型別/ByVal "
                    "未解，推定）；Alias 未解（池名即匯出名推定）"
                    + (f"；frame={frame}B" if frame is not None else "")
                    + (f"；描述子 {len(desc_offs)} 筆合併"
                       if len(desc_offs) > 1 else ""))
            elif sig_info:
                kind = "Function" if sig_info["is_function"] else "Sub"
                ret = (f" As {sig_info['return_type']}"
                       if sig_info["return_type"] else "")
                signature = (f"Declare {kind} {fn['name']} "
                             f"Lib \"{dll_name}\" (...){ret}"
                             "（參數個數未解）")
                complete = False
                evidence = ("名稱/Lib 符號偏移鍵；Function/Sub+回傳型別 "
                            "ext w6；nargs 無呼叫點/w12 證據，未解")
            else:
                signature = (f"Declare Function/Sub {fn['name']} "
                             f"Lib \"{dll_name}\""
                             "（無外部描述子）")
                complete = False
                evidence = "名稱/Lib 池記錄；無對應外部描述子（未宣告使用推定）"
            declares.append({
                "name": fn["name"], "dll": dll_name, "link": fn["link"],
                "desc_off": desc_off, "desc_offs": desc_offs,
                "symbol_off": sym,
                "signature": signature,
                "signature_complete": complete,
                "signature_evidence": evidence,
                "name_confidence": (
                    "符號偏移鍵 w23=90+池偏移（證實）"
                    if desc_offs else
                    "池記錄定案；無外部描述子"),
                "is_function": bool(sig_info and sig_info["is_function"]),
                "return_type": sig_info["return_type"] if sig_info else None,
                "nargs": nargs, "nargs_source": nargs_src,
                "frame_bytes": frame,
                "call_sites": call_sites,
            })
    ext_descriptors = []
    for off in sorted(ext_recs):
        w = ext_recs[off]
        ext_descriptors.append({
            "desc_off": off, "w6": w[6], "w10_module_base": w[10],
            "w12": w[12], "w20": w[20], "w23": w[23],
            "return_type_code": (w[6] >> 8) if (w[6] & 0xFF) == 2 else None,
            "nargs": _ext_sig[off]["nargs"],
            "w12_nargs_guess": _w12_nargs.get(off),
            "nargs_source": _ext_sig[off]["nargs_source"],
            "frame_bytes": _ext_sig[off]["frame_bytes"],
            "call_sites": _ext_sig[off]["call_sites"],
            "name": declare_name_by_desc.get(off),
            "dll": _sym_dll.get(w[20]),
            "name_source": ("符號偏移鍵 w23=90+池偏移（證實）"
                            if off in declare_name_by_desc else
                            "未對應（池無此符號）"),
        })

    # 程序命名：事件參照且有控制項真名者「控制項_事件（推定）」；
    # 其餘推定序號明標。名稱本體不在 exe 邊界維持（直接還原 0%）。
    event_by_proc = {}
    events_by_proc = {}
    for form in forms:
        for e in form["events"]:
            event_by_proc.setdefault((e["seg"], e["proc_index"]), e)
            events_by_proc.setdefault((e["seg"], e["proc_index"]),
                                      []).append(e)
    # 呼叫點 nargs（operand0）供簽名參數數交叉驗證
    call_nargs_by_desc = {}
    for d in seg_data:
        for insn in d["insns"]:
            if insn["token"] in VB23_DIRECT_CALL_TOKENS[version] \
                    and len(insn["operands"]) >= 2:
                call_nargs_by_desc.setdefault(
                    insn["operands"][1], set()).add(insn["operands"][0])
    proc_label, proc_name_source, call_names = {}, {}, {}
    proc_signature = {}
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
            if ev and ev.get("is_form"):
                # VB 慣例表單處理器名為 Form_<事件>（與表單名無關）
                label = f"Form_{ev['event']}"
                source = ("事件處理器證實（表單尾段 index + runtime "
                          "Form eventmap）；原名拼法 Form_ 為 VB 慣例"
                          "推定")
                event_named_count += 1
            elif ev and ev.get("control"):
                label = f"{ev['control']}_{ev['event']}"
                source = ("事件處理器證實：控制項真名（表單定義）+"
                          "事件名（尾段 index + 事件表）；原名拼法"
                          f"推定（{ev['class_guess']}，"
                          f"index {ev.get('event_index')}）")
                event_named_count += 1
            elif ev:
                label = f"{base}_Proc{i}"
                source = ("推定序號（事件處理器，控制項名未對到，"
                          f"index {ev.get('event_index')}）")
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
            _nargs_set = (call_nargs_by_desc.get(desc["desc_off"])
                          if desc else None)
            _call_nargs = (next(iter(_nargs_set))
                           if _nargs_set and len(_nargs_set) == 1
                           else None)
            _sig = _vb23_signature(
                desc["words"] if desc else None, event=ev,
                call_nargs=_call_nargs)
            _sig["call_nargs"] = sorted(_nargs_set) if _nargs_set else []
            _sig["nargs_consistent"] = bool(
                _call_nargs is not None
                and _sig.get("nparam") == _call_nargs)
            _sig["event_bindings"] = len(
                events_by_proc.get((seg_idx, i), []))
            _sig["text"] = _vb23_signature_text(label, _sig)
            proc_signature[(seg_idx, i)] = _sig
    # 外部描述子呼叫目標名（link 對應者用函式名，其餘身分名）
    for off in ext_recs:
        call_names[off] = declare_name_by_desc.get(
            off, f"ext_desc_{off:04x}")

    direct_tokens = VB23_DIRECT_CALL_TOKENS[version]
    indirect_token = VB23_INDIRECT_CALL_TOKEN[version]
    # indirect_map 已於 Declare 段提前計算（第二十三輪 D）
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
                indirect_map=indirect_map,
                signature=proc_signature.get((seg_idx, i)))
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
                "signature": proc_signature.get((seg_idx, i)),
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
            "pseudo_select_chains":
                pseudo_stats["select_structured_chains"],
            "pseudo_select_tests":
                pseudo_stats["select_structured_tests"],
            "pseudo_while_structured": pseudo_stats["while_structured"],
            "pseudo_loop_cond": pseudo_stats["loop_cond"],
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
    total["control_geometry"] = sum(
        1 for f in forms for c in f["control_records"] if c.get("geometry"))
    total["control_count_total"] = sum(f["count_byte"] or 0 for f in forms)
    total["controls_total"] = sum(len(f["controls"]) for f in forms)
    total["controls_named"] = sum(
        sum(1 for c in f["controls"] if c) for f in forms)
    total["events_total"] = sum(len(f["events"]) for f in forms)
    total["events_named"] = sum(
        1 for f in forms for e in f["events"]
        if not e["event"].startswith("event_idx"))
    total["events_named_control"] = event_named_count
    _sigs = list(proc_signature.values())
    total["sig_procs"] = len(_sigs)
    total["sig_kind_proven"] = sum(1 for s in _sigs
                                   if s.get("kind_proven"))
    total["sig_nparam_proven"] = sum(1 for s in _sigs
                                     if s.get("nparam_proven"))
    total["sig_types_proven"] = sum(1 for s in _sigs
                                    if s.get("types_proven"))
    total["sig_full_proven"] = sum(
        1 for s in _sigs if s.get("kind_proven")
        and s.get("nparam_proven") and s.get("types_proven")
        and (s.get("kind") == "Sub" or s.get("return_type")))
    total["sig_functions"] = sum(1 for s in _sigs
                                 if s.get("kind") == "Function")
    total["sig_subs"] = sum(1 for s in _sigs
                            if s.get("kind") == "Sub")
    total["proc_name_direct"] = 0
    total["proc_name_total"] = total["procs"]
    total["declare_strings"] = len(declare_strings)
    total["declare_functions"] = len(declares)
    total["ext_descriptors"] = len(ext_descriptors)
    total["declare_link_matched"] = link_matched
    # 第二十四輪 B：符號偏移鍵對應（函式/描述子兩口徑）
    total["declare_symbol_matched"] = link_matched
    total["ext_symbol_matched"] = len(declare_name_by_desc)
    total["declare_nargs_proven"] = sum(
        1 for d in declares
        if (d.get("nargs_source") or "").startswith("呼叫點"))
    total["declare_nargs_inferred"] = sum(
        1 for d in declares
        if (d.get("nargs_source") or "").startswith("w12"))
    total["declare_signature_complete"] = sum(
        1 for d in declares if d.get("signature_complete"))
    total["ext_nargs_known"] = sum(
        1 for s in _ext_sig.values() if s["nargs"] is not None)
    # 池記錄 link 非零（含 DLL 記錄）與外部描述子 w23 對照
    _pool_recs = declare_pool["records"] if declare_pool else []
    _link_nz = [r for r in _pool_recs if r["link"] not in (0, 0x48)]
    total["declare_link_records_nonzero"] = len(_link_nz)
    total["declare_link_records_matched"] = sum(
        1 for r in _link_nz if r["link"] in ext_by_w23)
    # 第十四輪 B：id2 heap 模板控制項描述子掛到模組（caption 對映證據鏈）
    _tpl_desc = _vb23_id2_control_descriptors(global_blob)
    _form_names = {f.get("name") for f in forms}
    for _m in module_reports:
        _md = (_m.get("module_descriptor") or {}).get("module_desc_off")
        _m["control_descriptors"] = _tpl_desc.get(_md) or {}
        _m["descriptor_form"] = _m.get("name") \
            if _m.get("name") in _form_names else None
        _m["descriptor_source"] = "本模組 id2 heap 模板" \
            if _m["control_descriptors"] else None
    for _m in module_reports:
        if _m["control_descriptors"]:
            continue
        # 同表單多 segment 共用 heap（如 3DXWD XView seg7/8/9）；
        # 僅模組描述子異常（延續 segment）者，本模組描述子正常而
        # 模板無三元組者不共享（Buffer seg5 實測，避免誤掛）
        if (_m.get("module_descriptor") or {}).get("module_ok"):
            continue
        _same = [_o for _o in module_reports
                 if _o is not _m and _o.get("name") == _m.get("name")
                 and _o["control_descriptors"]]
        if _same and all(
                _o["control_descriptors"] is _same[0]["control_descriptors"]
                or _o["control_descriptors"] ==
                _same[0]["control_descriptors"] for _o in _same):
            _m["control_descriptors"] = _same[0]["control_descriptors"]
            _m["descriptor_form"] = _same[0]["descriptor_form"]
            _m["descriptor_source"] = "同表單模組共用 heap 模板"
            continue
        # 無表單歸屬的延續 segment：prop_00 heap 目標在唯一模板
        # 高解析率才共享（如 BCRYP seg5→Form1，400/400）
        _targets = set()
        for _lines in (_m.get("pseudo_basic") or {}).values():
            for _line in _lines:
                _mm = re.match(
                    r"\s*(?:var_seg\d+|local)_([0-9a-fA-F]+)"
                    r"(?:\([^)]*\))?\.prop_00\s*=", _line)
                if _mm:
                    _targets.add(str(int(_mm.group(1), 16)))
        if len(_targets) >= 3:
            _scored = []
            for _o in module_reports:
                if _o is _m or not _o["control_descriptors"] \
                        or not _o.get("descriptor_form"):
                    continue
                _hit = sum(1 for t in _targets
                           if t in _o["control_descriptors"])
                _scored.append((_hit / len(_targets), _o))
            _scored.sort(key=lambda x: -x[0])
            if _scored and _scored[0][0] >= 0.95 and (
                    len(_scored) == 1 or _scored[1][0] < _scored[0][0]):
                _o = _scored[0][1]
                _m["control_descriptors"] = _o["control_descriptors"]
                _m["descriptor_form"] = _o["descriptor_form"]
                _m["descriptor_source"] = (
                    f"唯一模板高解析共享（{_scored[0][0]:.0%}，"
                    f"來源模組 {_o.get('name')}）")
    # 第十三輪 C／第十四輪 B：runtime caption 指派候選（證據分級，
    # 不覆蓋設計值；同名模組以 segment 去重，不重複計）
    _rt_caps = _fp_runtime_caption_candidates(
        {"forms": forms, "modules": module_reports})
    for _f in forms:
        _f["runtime_captions"] = _rt_caps.get(_f.get("name"), [])
    for _m in module_reports:
        _m["runtime_captions"] = [
            c for cands in _rt_caps.values() for c in cands
            if c.get("segment") == _m.get("segment")
            and c.get("module") == _m.get("name")]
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


# 屬性名稱表：runtime 類別 propmap（index=串流 prop id），
# 證據 work_v15/color/runtime_classes.json（VBRUN200/300 靜態解析）；
# VB1 用 VB2 表（Form/CheckBox propmap 序號與 VB2 一致，
# work_v15/fontstate/probe_vb1_maps.txt），VB1 名稱分級推定。
_EXP_PROP_NAMES = {
    # 第二十三輪 E：VB1 真 propmap，VBRUN100.DLL 類別表靜態解析
    # （segment 106 header+10 陣列，probe_vb1_classes.py；17 類全數
    # 命中）。舊版 VB1 借 VB2 表推定：名稱多同但 CtlName/FormName
    # 與表長不同（VB1 無 HelpContextID/WordWrap/Data* 等後加屬性，
    # Menu pid6=Separator）。Shape/Line/Image/MDIForm/Data 為
    # VB2+ 類別，VBRUN100 無此類別字串，不列。
    1: {
        'Form': ('Caption', 'FormName', 'hWnd', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'WindowState', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', 'Picture', 'BorderStyle', 'Icon', 'LinkTopic', 'LinkMode', 'MaxButton', 'MinButton', 'ControlBox', 'Image', ' ', ' ', ' ', ' ', 'Visible', 'Tag'),
        'PictureBox': ('CtlName', 'BackColor', 'Index', 'Picture', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', ' ', 'AutoSize', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'Image', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag'),
        'Label': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'Alignment', 'LinkTopic', 'LinkItem', 'LinkMode', 'AutoSize', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'Tag'),
        'Frame': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Parent', 'DragMode', 'DragIcon', 'Tag'),
        'CommandButton': ('Caption', 'CtlName', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Default', 'Cancel', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'CheckBox': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'OptionButton': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'ComboBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Style'),
        'ListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'Text', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'TextBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'MultiLine', 'ScrollBars', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag'),
        'HScrollBar': ('CtlName', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'VScrollBar': ('CtlName', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'Timer': ('CtlName', 'Index', 'Enabled', 'Interval', 'Parent', 'Tag', ' '),
        'DriveListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Drive', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'DirListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'FileListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'Pattern', 'FileName', 'Normal', 'ReadOnly', 'Archive', 'Hidden', 'System', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'Menu': ('CtlName', 'Index', 'Visible', 'Caption', 'Checked', 'Enabled', 'Separator', ' ', ' ', 'Parent', 'Tag'),
    },
    2: {
        'Form': ('Caption', 'Name', 'hWnd', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'WindowState', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', 'Picture', 'BorderStyle', 'Icon', 'LinkTopic', 'LinkMode', 'MaxButton', 'MinButton', 'ControlBox', 'Image', ' ', ' ', ' ', ' ', 'Visible', 'Tag', 'MDIChild', 'KeyPreview', 'ClipControls', 'HelpContextID', 'ActiveControl'),
        'MDIForm': ('Caption', 'Name', 'hWnd', ' ', ' ', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'WindowState', 'MousePointer', 'ScrollBars', 'ActiveForm', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'ScaleWidth', 'ScaleHeight', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'Icon', 'LinkTopic', 'LinkMode', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'Visible', 'Tag', ' ', ' ', ' ', 'HelpContextID', 'ActiveControl'),
        'PictureBox': ('Name', 'BackColor', 'Index', 'Picture', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', ' ', 'AutoSize', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'Image', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag', 'hWnd', 'ClipControls', 'HelpContextID', 'Align', ' '),
        'Label': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'Alignment', 'LinkTopic', 'LinkItem', 'LinkMode', 'AutoSize', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'Tag', 'WordWrap', 'BackStyle'),
        'Frame': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'hWnd', 'ClipControls', 'HelpContextID'),
        'CommandButton': ('Caption', 'Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Default', 'Cancel', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'CheckBox': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Alignment', 'HelpContextID', 'hWnd'),
        'OptionButton': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Alignment', 'HelpContextID', 'hWnd'),
        'ComboBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Style', 'hWnd', 'ItemData', 'NewIndex', 'HelpContextID', ' '),
        'ListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'Text', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Columns', 'MultiSelect', 'Selected', 'SelCount', 'TopIndex', 'ItemData', 'NewIndex', 'HelpContextID', 'hWnd', ' '),
        'TextBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'MultiLine', 'ScrollBars', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag', 'PasswordChar', 'HideSelection', 'Alignment', 'MaxLength', 'HelpContextID', 'hWnd', ' '),
        'HScrollBar': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'VScrollBar': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'Timer': ('Name', 'Index', 'Enabled', 'Interval', 'Parent', 'Tag', ' ', 'Left', 'Top'),
        'DriveListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Drive', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'DirListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID', ' '),
        'FileListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'Pattern', 'FileName', 'Normal', 'ReadOnly', 'Archive', 'Hidden', 'System', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID', 'MultiSelect', 'Selected', 'TopIndex', ' '),
        'Shape': ('Name', 'Index', 'BackColor', 'BorderColor', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'Tag', 'Shape', 'DrawMode', 'BorderStyle', 'BorderWidth', 'FillColor', 'BackStyle', 'FillStyle'),
        'Line': ('Name', 'Index', 'BorderColor', 'X1', 'Y1', 'X2', 'Y2', 'Visible', 'Parent', 'Tag', 'DrawMode', 'BorderStyle', 'BorderWidth'),
        'Image': ('Name', 'Index', 'Picture', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Stretch', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'BorderStyle'),
        'Menu': ('Name', 'Index', 'Visible', 'Caption', 'Checked', 'Enabled', ' ', ' ', 'Shortcut', 'Parent', 'Tag', 'WindowList', 'HelpContextID'),
    },
    3: {
        'Form': ('Caption', 'Name', 'hWnd', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'WindowState', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', 'Picture', 'BorderStyle', 'Icon', 'LinkTopic', 'LinkMode', 'MaxButton', 'MinButton', 'ControlBox', 'Image', ' ', ' ', ' ', ' ', 'Visible', 'Tag', 'MDIChild', 'KeyPreview', 'ClipControls', 'HelpContextID', 'ActiveControl', 'ClientLeft', 'ClientTop', 'ClientWidth', 'ClientHeight'),
        'MDIForm': ('Caption', 'Name', 'hWnd', ' ', ' ', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'WindowState', 'MousePointer', 'ScrollBars', 'ActiveForm', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'ScaleWidth', 'ScaleHeight', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'Icon', 'LinkTopic', 'LinkMode', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'Visible', 'Tag', ' ', ' ', ' ', 'HelpContextID', 'ActiveControl', 'ClientLeft', 'ClientTop', 'ClientWidth', 'ClientHeight'),
        'PictureBox': ('Name', 'BackColor', 'Index', 'Picture', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', ' ', 'AutoSize', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'Image', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag', 'hWnd', 'ClipControls', 'HelpContextID', 'Align', ' ', 'DataSource', 'DataField', 'DataChanged'),
        'Label': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'Alignment', 'LinkTopic', 'LinkItem', 'LinkMode', 'AutoSize', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'Tag', 'WordWrap', 'BackStyle', 'DataSource', 'DataField', 'DataChanged'),
        'Frame': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'hWnd', 'ClipControls', 'HelpContextID'),
        'CommandButton': ('Caption', 'Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Default', 'Cancel', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'CheckBox': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Alignment', 'HelpContextID', 'hWnd', 'DataSource', 'DataField', 'DataChanged'),
        'OptionButton': ('Caption', 'Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Alignment', 'HelpContextID', 'hWnd'),
        'ComboBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Style', 'hWnd', 'ItemData', 'NewIndex', 'HelpContextID', ' '),
        'ListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'Text', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Columns', 'MultiSelect', 'Selected', 'SelCount', 'TopIndex', 'ItemData', 'NewIndex', 'HelpContextID', 'hWnd', ' '),
        'TextBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'MultiLine', 'ScrollBars', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag', 'PasswordChar', 'HideSelection', 'Alignment', 'MaxLength', 'HelpContextID', 'hWnd', ' ', 'DataSource', 'DataField', 'DataChanged'),
        'HScrollBar': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'VScrollBar': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'Timer': ('Name', 'Index', 'Enabled', 'Interval', 'Parent', 'Tag', ' ', 'Left', 'Top'),
        'DriveListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Drive', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID'),
        'DirListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID', ' '),
        'FileListBox': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'Pattern', 'FileName', 'Normal', 'ReadOnly', 'Archive', 'Hidden', 'System', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'hWnd', 'HelpContextID', 'MultiSelect', 'Selected', 'TopIndex', ' '),
        'Shape': ('Name', 'Index', 'BackColor', 'BorderColor', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'Tag', 'Shape', 'DrawMode', 'BorderStyle', 'BorderWidth', 'FillColor', 'BackStyle', 'FillStyle'),
        'Line': ('Name', 'Index', 'BorderColor', 'X1', 'Y1', 'X2', 'Y2', 'Visible', 'Parent', 'Tag', 'DrawMode', 'BorderStyle', 'BorderWidth'),
        'Image': ('Name', 'Index', 'Picture', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Stretch', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'BorderStyle', 'DataSource', 'DataField', 'DataChanged'),
        'Menu': ('Name', 'Index', 'Visible', 'Caption', 'Checked', 'Enabled', ' ', ' ', 'Shortcut', 'Parent', 'Tag', 'WindowList', 'HelpContextID'),
        'Data': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'Tag', ' ', 'Connect', 'DatabaseName', 'Database', 'Recordset', 'Exclusive', 'ReadOnly', 'RecordSource', 'Caption', 'EditMode', 'Options', 'BackColor', 'ForeColor', 'DragMode', 'DragIcon'),
    },
}


# ===========================================================================
# 第二十二輪 E：競品功能面（專案匯出/散裝二進位 FRM 轉文字/格式掃描/
# 復原報告/UPX 偵測）。只學公開宣稱功能面，不拆競品核心。
# 匯出原則：屬性值照解析值（appearance.props 原始 prop id->值）；
# 屬性名依 runtime propmap（VB2/VB3 證實、VB1 借 VB2 表推定）；
# 生成名/推定值/未解 prop 以 ASCII 註解明標（FRM 為 latin1 ANSI，
# 中文註解會破壞原字串位元組，故 FRM/MAK/VBP 註解用英文標籤，
# 中文說明在復原報告.md）。FRX 依目標序列化（v23-C）：
# VB2/VB3 文字 FRM = u32 payload 長度 + payload、參照不加引號
# （真專案 SCROLL-1.FRM/.FRX 對照）；VB6 內建圖片 =
# u32(len+8)+'lt\0\0'+u32(len)+payload、參照加引號；VB6 自訂
# 控制項圖片 = u32(16+len)+StdPicture CLSID+payload（PropertyBag
# 形式，推定）；多行 Text/Caption/List/ItemData 記錄（部分推定）。
# 未實測 VB3/VB6 IDE 載入，不宣稱可直接開啟。
# ===========================================================================

# Index 為設計時屬性（控制項陣列索引），不列 runtime-only（v23-C）。
_EXP_RUNTIME_ONLY = {"Name", "CtlName", "FormName", "hWnd", "hDC",
                     "Parent", "Image",
                     "ActiveControl", "ActiveForm", "ListCount",
                     "SelCount", "NewIndex", "Database", "Recordset",
                     "Fonts", "FontCount"}
_EXP_BOOL_NAMES = {"Enabled", "Visible", "Checked", "Default",
                   "FontBold", "FontItalic", "FontStrikethru",
                   "FontUnderline",
                   "Cancel", "AutoRedraw", "AutoSize", "WordWrap",
                   "MultiLine", "Sorted", "Stretch", "MaxButton",
                   "MinButton", "ControlBox", "KeyPreview",
                   "ClipControls", "MDIChild", "FontTransparent",
                   "TabStop", "HideSelection", "Exclusive",
                   "ReadOnly", "DataChanged", "WindowList"}


def _exp_sanitize(name, fallback):
    s = re.sub(r"[^A-Za-z0-9_]", "_", str(name or ""))
    if not s or s[0].isdigit():
        s = fallback + s
    return s[:40]


def _exp_prop_name(version, cls, pid):
    table = _EXP_PROP_NAMES.get(version, {})
    names = table.get(cls)
    if names and isinstance(pid, int) and 0 <= pid < len(names):
        nm = names[pid].strip()
        return nm or None
    return None


def _exp_fmt_str(v):
    return '"' + str(v).replace('"', '""') + '"'


def _exp_fmt_value(version, cls, pid, name, val):
    """回 (文字值, 類別)；類別 named/comment。"""
    typ = _FP_PROP_TYPES.get((cls, pid))
    if isinstance(val, str):
        return _exp_fmt_str(val), "named"
    if isinstance(val, float):
        return repr(val), "named"
    if isinstance(val, int):
        if typ == "color" or (name or "").endswith("Color"):
            return "&H%08X&" % (val & 0xFFFFFFFF), "named"
        if typ == "bool" or name in _EXP_BOOL_NAMES:
            return ("-1   'True" if val else "0   'False"), "named"
        return str(val), "named"
    return None, "comment"


class _ExpStats:
    def __init__(self):
        self.parsed_props = 0        # appearance.props 項數（不含 TAIL）
        self.exported_named = 0      # 以真屬性名匯出的 prop 數
        self.exported_comment = 0    # 以註解保留原始值的 prop 數
        self.lost_props = 0          # 無法匯出（圖片 payload 缺等）
        self.inferred_lines = 0      # 非 props 來源的推定行（幾何掃描等）
        self.inferred_prop_names = 0  # VBX 推定屬性名匯出數
        self.name_known = 0  # 名稱已解析（含 runtime-only/哨兵註解保留）
        # 第二十四輪 B：逐類定案（非設計屬性/哨兵/結構旗標），
        # 分母 parsed_props 不變，與真名匯出率分開揭露
        self.resolved_props = 0
        self.resolved_by_kind = {}
        self.tail_comments = 0
        self.controls = 0
        self.controls_generated_name = 0
        self.controls_vbx = 0
        self.controls_unknown_class = 0
        self.pictures = 0
        self.picture_bytes = 0
        self.picture_sentinel = 0
        self.procs = 0
        self.procs_exported = 0
        self.declares = 0
        self.declares_comment = 0
        self.forms = 0
        self.modules_bas = 0
        self.frx_entries = []
        self.string_frx = 0     # 字串屬性寫入 FRX 記錄數
        self.list_frx = 0       # List/ItemData 寫入 FRX 記錄數

    def as_dict(self):
        d = dict(self.__dict__)
        d["prop_export_ratio"] = (
            round((self.exported_named + self.exported_comment)
                  / self.parsed_props, 4) if self.parsed_props else None)
        d["prop_named_ratio"] = (
            round(self.exported_named / self.parsed_props, 4)
            if self.parsed_props else None)
        d["prop_name_known_ratio"] = (
            round(self.name_known / self.parsed_props, 4)
            if self.parsed_props else None)
        d["prop_resolved_ratio"] = (
            round((self.exported_named + self.resolved_props)
                  / self.parsed_props, 4) if self.parsed_props else None)
        return d


_EXP_VBX_CAPTION_PID = {"VBX:SSCommand": (11, 22), "VBX:SSFrame": (11,),
                        "VBX:SSCheck": (11,), "VBX:SSOption": (11,),
                        "VBX:SSPanel": (15,), "VBX:Label3D": (11,),
                        "VBX:Mh3dButn": (11,), "VBX:CGroupBox": (0,),
                        "VBX:MhThreed": (33,), "VBX:MDIChild": (7,),
                        "VBX:vsInForm": (13,), "VBX:ctCHECK": (24,),
                        "VBX:BL3DPush": (12,), "VBX:PicBtn": (11,)}
_EXP_VBX_TAB_PID = {"VBX:SSFrame": 20, "VBX:SSCheck": 20,
                    "VBX:SSOption": 20, "VBX:SSPanel": 13,
                    "VBX:SSCommand": 20, "VBX:MhCardDeck": 9,
                    "VBX:Grid": 16, "VBX:Label3D": 20,
                    "VBX:Mh3dButn": 20, "VBX:MMControl": 10, "VBX:PicBtn": 20}

# v23-C：VBX MODEL pprops 屬性名表（67 類別，index=串流 prop id）。
# 證據：work_v19/research_vbx_model.py 對 58 支唯一 VBX 靜態解析
# MODEL pprops（work_v19/vbx_model.log）+ v22 盲測 MODEL
# （work_v22/c_blind/vbx_models.json、b_form research log）；
# 共通代碼 -1..-29 依 VBX 標準屬性序（-4 BackColor/-5 ForeColor/
# -6..-9 Left/Top/Width/Height/-12 MousePointer/-21 Parent/
# -22 DragMode/-23 DragIcon/-26 Tag/-29 BorderStyle，Label3D/
# SSCommand/SSRibbon 串流值域交叉吻合）；變體衝突槽位留空不猜，
# (About) 與含空白名留空。名稱分級：MODEL 證實、匯出行註明推定
# （實際載入的 VBX 版本可能與盤點樣本不同）。
_EXP_VBX_PROP_NAMES = {
    'VBX:PicBtn': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'PicUp', 'PicDown', 'Stretch'),
    'VBX:CGroupBox': ('Caption', 'Name', 'Index', 'Parent', 'BackColor', 'ForeColor', 'Left', 'Top', 'Enabled', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'Height', 'Width', 'Raised', 'Shadow', 'ShadowColor', 'Align'),
    'VBX:CSFORM': ('Name', '', '', '', 'Parent', 'Tag', 'LockIcon', 'AcceptFiles', 'ScrollBars', 'HLargeChange', 'VLargeChange', 'HSmallChange', 'VSmallChange', 'HValue', 'VValue', 'VirtualWidth', 'VirtualHeight', 'BackGroundBrush', 'FormWidth', 'FormHeight', 'DropFile', 'BitmapHeight', 'BitmapWidth', 'hInstance', 'CustomCursor', 'ControlCursor', 'FormCursor', 'MainForm', 'hParent', 'SystemModal'),
    'VBX:CSPict': ('Name', '', '', 'Parent', 'Tag', '', 'AcceptFiles', 'ScrollBars', 'HLargeChange', 'VLargeChange', 'HSmallChange', 'VSmallChange', 'HValue', 'VValue', 'VirtualWidth', 'VirtualHeight', 'BackGroundBrush', '', '', 'DropFile', 'BitmapHeight', 'BitmapWidth', 'hInstance', 'CustomCursor', 'ControlCursor', 'FormCursor', '', '', '', 'BorderEffect'),
    'VBX:ContextHelp': ('Name', 'Index', '', '', 'Tag', 'Enabled', '', 'Parent'),
    'VBX:DragDrop': ('Name', 'Index', 'Enabled', 'Left', 'Tag', 'Top', '', 'FileCount', 'FileName'),
    'VBX:GRAPH': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'TabIndex', '', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'BorderStyle', 'NumSets', 'NumPoints', 'ThisSet', 'ThisPoint', 'GraphData', 'ColorData', 'DistanceData', 'LabelText', 'LegendText', 'PatternData', 'ExtraData', 'GraphType', 'LineStats', 'GraphStyle', 'SymbolData', 'GraphTitle', 'BottomTitle', 'LeftTitle', 'NWin', 'DrawMode', 'Background', 'RandomData', 'AutoInc', 'CtlVersion', 'Labels', 'LegendStyle', 'GridStyle', 'DataReset', 'ThickLines', 'PatternedLines', 'PrintStyle', 'GraphCaption', 'ImageFile', 'Picture', 'DrawStyle', 'SeeThru', 'Foreground', '(Help)', 'QuickData', '', 'NView', 'HWin', 'HCtlWin', 'SDKPaint', 'SDKMouse', 'NMView', 'XPosData', '(Next)', '(Prev)', '(This)', 'IndexStyle', 'Hot', 'YAxisStyle', 'YAxisTicks', 'YAxisMax', 'YAxisMin', 'CurveType', 'CurveOrder', 'CurveSteps', 'XAxisStyle', 'XAxisTicks', 'XAxisMax', 'XAxisMin', 'FontUse', 'FontFamily', 'FontStyle', 'FontSize', 'SDKInfo', 'Data', 'Color', 'Label', 'Legend', 'Pattern', 'XPos', 'Extra', 'Symbol', 'Ticks', 'LabelEvery', 'TickEvery', 'BackdropStyle', 'Backdrop', 'PrintInfo', 'XAxisPos', 'YAxisPos', 'Palette', 'hWnd', '', 'SymbolSize', 'MousePointer', 'FFamily', 'FStyle', 'FSize', 'AsciiData', 'AsciiColor', 'AsciiLabel', 'AsciiLegend', 'AsciiPattern', 'AsciiXPos', 'AsciiExtra', 'AsciiSymbol', 'AsciiFFamily', 'AsciiFStyle', 'AsciiFSize'),
    'VBX:Gauge': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'DragMode', 'DragIcon', 'Tag', 'Parent', 'BackColor', 'ForeColor', 'InnerTop', 'InnerLeft', 'InnerRight', 'InnerBottom', 'Min', 'Max', 'Value', 'Style', 'Autosize', 'MousePointer', 'Picture', 'TabIndex', '', 'NeedleWidth'),
    'VBX:Graph': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'TabIndex', '', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'BorderStyle', 'NumSets', 'NumPoints', 'ThisSet', 'ThisPoint', 'GraphData', 'ColorData', 'DistanceData', 'LabelText', 'LegendText', 'PatternData', 'ExtraData', 'GraphType', 'LineStats', 'GraphStyle', 'SymbolData', 'GraphTitle', 'BottomTitle', 'LeftTitle', 'NWin', 'DrawMode', 'Background', 'RandomData', 'AutoInc', 'CtlVersion', 'Labels', 'LegendStyle', 'GridStyle', 'DataReset', 'ThickLines', 'PatternedLines', 'PrintStyle', 'GraphCaption', 'ImageFile', 'Picture', 'DrawStyle', 'SeeThru', 'Foreground', '(Help)', 'QuickData', '', 'NView', 'HWin', 'HCtlWin', 'SDKPaint', 'SDKMouse', 'NMView', 'XPosData', '(Next)', '(Prev)', '(This)', 'IndexStyle', 'Hot', 'YAxisStyle', 'YAxisTicks', 'YAxisMax', 'YAxisMin', 'CurveType', 'CurveOrder', 'CurveSteps', 'XAxisStyle', 'XAxisTicks', 'XAxisMax', 'XAxisMin', 'FontUse', 'FontFamily', 'FontStyle', 'FontSize', 'SDKInfo', 'Data', 'Color', 'Label', 'Legend', 'Pattern', 'XPos', 'Extra', 'Symbol', 'Ticks', 'LabelEvery', 'TickEvery', 'BackdropStyle', 'Backdrop', 'PrintInfo', 'XAxisPos', 'YAxisPos', 'Palette', 'hWnd', 'HelpContextID', 'SymbolSize', 'MousePointer', 'FFamily', 'FStyle', 'FSize', 'AsciiData', 'AsciiColor', 'AsciiLabel', 'AsciiLegend', 'AsciiPattern', 'AsciiXPos', 'AsciiExtra', 'AsciiSymbol', 'AsciiFFamily', 'AsciiFStyle', 'AsciiFSize'),
    'VBX:Grid': ('Name', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', '', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'Text', 'Rows', 'Cols', 'FixedRows', 'FixedCols', 'Row', 'Col', 'ScrollBars', 'RowHeight', 'ColWidth', 'ColAlignment', 'CellSelected', 'Clip', 'SelStartRow', 'SelEndRow', 'SelStartCol', 'SelEndCol', 'Picture', 'GridLines', 'BorderStyle', 'FillStyle', 'TopRow', 'LeftCol', 'HighLight', 'FixedAlignment', '', '', 'RowIsVisible', 'ColIsVisible', 'RowPos', 'ColPos', 'hWnd'),
    'VBX:HMeter': ('Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'PartsInControl', 'PartsComplete'),
    'VBX:ImageMan': ('Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'DragMode', 'DragIcon', 'Tag', '', '', '', '', '', 'Enabled', 'BorderStyle', '', 'MousePointer', 'TabIndex', 'hWnd', 'Picture', 'ImageWidth', 'ImageHeight', 'ImageColors', 'Extensions', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'Scrollbars', 'Ext', 'Select', 'Magnification', 'GetFilename', 'DstLeft', 'DstTop', 'DstRight', 'DstBottom', 'SrcLeft', 'SrcTop', 'SrcRight', 'SrcBottom', 'DoPrint', 'PrnHdc', 'AutoDraw', 'ImageXRes', 'ImageYRes', 'hDC', '', 'hPalette', 'hDIB', 'SaveAs', 'ExtensionCount', 'ClipboardCommand', 'ErrCode', 'ErrString', 'SaveOptions', 'Brightness', 'PaletteEntries', 'Red', 'Green', 'Blue', 'Mirror', 'Rotate', 'Pages', 'PageNumber', 'ReduceTo', 'DitherMethod', 'hImage', 'AutoScale', 'ImageFlags', 'Gamma', 'UseDDB', 'Invert', 'Compression', 'Overwrite', 'AppendImage', 'Quality', 'IncreaseTo', 'BWThreshold', 'VBPicture', 'EmbedLength', 'EmbedOffset'),
    'VBX:Init': ('Name', 'Index', 'Left', 'Height', 'Width', 'Top', 'Parent', 'Tag', 'DeleteApp', 'DeleteParm', 'Application', 'Parameter', 'Value', 'Filename'),
    'VBX:Label3D': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'ForeColor', 'Alignment', 'BorderState', 'BorderThickness', 'PictureUp', 'PictureDown'),
    'VBX:MDIChild': ('Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Caption', 'Visible', 'Parent', 'Tag', 'Enabled', 'MousePointer', 'Icon', 'BorderStyle', 'MaxButton', 'MinButton', 'ControlBox', 'Active', 'IconBackground', 'hWnd', 'WindowState', 'CombineTitle', 'Arrange', 'ClientWidth', 'ClientHeight'),
    'VBX:MMControl': ('Name', 'BorderStyle', 'DragIcon', 'DragMode', 'Enabled', 'Height', 'Index', 'Left', 'MousePointer', 'Parent', 'TabIndex', '', 'Tag', 'Top', 'Visible', 'Width', 'AutoEnable', 'UpdateInterval', 'Orientation', 'PlayVisible', 'PlayEnabled', 'PauseVisible', 'PauseEnabled', 'StopVisible', 'StopEnabled', 'BackVisible', 'BackEnabled', 'StepVisible', 'StepEnabled', 'EjectVisible', 'EjectEnabled', 'PrevVisible', 'PrevEnabled', 'NextVisible', 'NextEnabled', 'RecordVisible', 'RecordEnabled', 'Command', 'DeviceID', 'DeviceType', 'FileName', 'CanEject', 'CanPlay', 'CanRecord', 'CanStep', 'UsesWindows', 'Start', 'Length', 'Tracks', 'TimeFormat', 'Mode', 'Position', 'Silent', 'RecordMode', 'Notify', 'Wait', 'Shareable', 'From', 'To', 'Frames', 'Track', 'TrackLength', 'TrackPosition', 'Error', 'ErrorMessage', 'NotifyValue', 'NotifyMessage', '', '', '', 'hWnd'),
    'VBX:Mh3dButn': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'PictureUp', 'PictureDown', 'Autosize', 'ForeColor', 'Alignment', 'FontTransParent', 'MultiLine', 'StateButton', 'Value', 'PictureTop', 'PictureLeft', 'PictureRight', 'PictureBottom', 'CaptionTop', 'CaptionLeft', 'CaptionRight', 'CaptionBottom', 'PictureUpFocus', 'PictureDownFocus', 'PicturePressed', 'BorderColor', 'LightColor', 'OuterFillColor', 'ShadowColor', 'Style', 'TextColor', 'TextFillColor', 'PictureDisabled'),
    'VBX:Mh3dCalendar': ('Name', 'Index', 'BackColor', 'Caption', 'DragIcon', 'DragMode', 'Enabled', 'FontBold', 'FontItalic', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Left', 'MousePointer', 'Parent', 'TabIndex', '', 'Tag', 'Top', 'Visible', 'Width', 'AutoSize', 'BevelSize', 'BevelStyle', 'BorderColor', 'BorderStyle', 'FillColor', 'FontStyle', 'LightColor', 'ShadowColor', 'TextColor', 'WallPaper', 'Picture', 'BevelStyleDate', 'BevelSizeDate', 'Day', 'DayArr', 'Date', 'DateArr', 'DividerStyle', 'HighColor', 'Month', 'MonthArr', 'MonthText', 'MonthTextArr', 'MultiSelect', 'SelectedCount', 'CalendarStyle', 'DateFormat', 'WeekDay', 'WeekDayArr', 'WeekDayText', 'WeekDayTextArr', 'Year', 'YearArr', 'BevelStyleCap', 'BevelSizeCap', 'DaySel', 'MonthSel', 'YearSel', 'DateSelOn', 'FocusColor', 'hWnd', '', 'HighBackColor', 'MultiStatic', 'DayLeft', 'DayTop', 'DayWidth', 'DayHeight', 'CalStatic', '', '', '', 'MouseExpand', 'DayDropped', 'Alignment', 'VAlignment', 'DayMath'),
    'VBX:Mh3dCommand': ('Name', 'Index', 'BackColor', 'Caption', 'DragIcon', 'DragMode', 'Enabled', 'FontBold', 'FontItalic', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Left', 'MousePointer', 'Parent', 'TabIndex', '', 'Tag', 'Top', 'Visible', 'Width', 'Alignment', 'AutoSize', 'BevelSize', 'BorderColor', 'BorderStyle', 'FillColor', 'FontStyle', 'FontTransparent', 'LightColor', 'Multiline', 'PictureDown', 'PicturePressed', 'PictureUp', 'ShadowColor', 'TextColor', 'WallPaper', 'StateButton', 'Value', 'Picture', 'BevelStyle', 'hWnd', '', '', 'DataMethod'),
    'VBX:Mh3dLabel': ('Name', 'Index', 'BackColor', 'Caption', 'DragIcon', 'DragMode', 'Enabled', 'FontBold', 'FontItalic', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Left', 'MousePointer', 'Parent', 'TabIndex', 'Tag', 'Top', 'Visible', 'Width', 'Alignment', 'AutoSize', 'BevelSize', 'BevelStyle', 'BorderColor', 'BorderStyle', 'FillColor', 'FontStyle', 'FontTransparent', 'LightColor', 'ShadowColor', 'TextColor', 'WallPaper', 'Picture', 'BevelStyleInside', 'BevelSizeInside', 'Multiline', 'FontEscapement', 'FontOrientation', 'VAlignment', 'hWnd', '', 'NoPrefix', '', '', '', 'FormatString', 'GlobalMem', 'MyDataSource'),
    'VBX:Mh3dMenu': ('Name', 'BackColor', 'FontBold', 'FontItalic', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Left', 'Parent', 'Top', 'Width', 'BevelSizeItem', 'BevelStyleItem', 'BevelSizeTop', 'BevelStyleTop', 'FillColor', 'FontStyle', 'FontTransparent', 'HighColor', 'Item', 'ItemAlignment', 'ItemMultiLine', 'ItemPicture', 'ItemTextColor', 'ItemWallPaper', 'LightColor', 'ShadowColor', 'TextColor', 'CheckHeight', 'CheckWidth', 'DividerStyle', 'ItemAutosize', 'PictureChecked', 'PictureUnChecked', 'ItemPictureChecked', 'ItemPictureUnChecked', 'BorderColor', 'BorderStyle', 'BevelStyleMenu', 'BevelSizeMenu', 'ItemWidth', 'MenuRefresh', 'SelCaption', 'PopupLeft', 'PopupTop', 'PopupAlignment', 'PopupVisible', 'PopupCreate', 'SystemCreate', 'Menu3d', 'Events', 'WhichEvent', 'LastKey', '', 'DisabledColor', 'SeparatorStyle'),
    'VBX:MhCallBack': ('Name', 'Index', 'Parent', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Tag', 'Style'),
    'VBX:MhCardDeck': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Autosize', 'CardBack', 'Value', 'Suit', 'DragIcon', 'DragMode', '', 'Tag', 'BackColor', 'Parent', 'hWnd'),
    'VBX:MhCommand': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'PictureUp', 'PictureDown', 'Autosize', 'ForeColor', 'Alignment', 'FontTransParent', 'MultiLine', 'StateButton', 'Value', 'hWnd'),
    'VBX:MhFlip': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'BorderColor', 'LightColor', 'ShadowColor', 'Style', 'Value', 'FillColor', 'Picture1Up', 'Picture1Down', 'Picture2Up', 'Picture2Down', 'AutoSize', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Alignment', 'Multiline', 'FontTransparent', 'Picture1Top', 'Picture1Left', 'Picture1Right', 'Picture1Bottom', 'Caption1Top', 'Caption1Left', 'Caption1Right', 'Caption1Bottom', 'Caption1', 'Caption2', 'Caption2Left', 'Caption2Right', 'Caption2Bottom', 'Caption2Top', 'Picture2Top', 'Picture2Left', 'Picture2Right', 'Picture2Bottom', 'TextColor', 'TextFillColor'),
    'VBX:MhGauge': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'DragMode', 'DragIcon', 'Tag', 'Parent', 'BackColor', 'ForeColor', 'InnerTop', 'InnerLeft', 'InnerRight', 'InnerBottom', 'Min', 'Max', 'Value', 'Style', 'Autosize', 'MousePointer', 'Picture', 'TabIndex', '', 'NeedleWidth', '', 'ReverseFill', 'PictureFill', 'Hwnd', 'Sizeable', 'MDI', 'MinButton', 'ControlBox', 'Icon', 'WindowState', 'Caption', 'MaxButton', 'ScaleMode'),
    'VBX:MhHScroll': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'LargeUp', 'LargeDown', 'Max', 'Min', 'SmallUp', 'SmallDown', 'Value', 'Parent'),
    'VBX:MhHistograph': ('Name', 'Index', 'Parent', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Picture', 'PicturePen', 'PictureMask', 'Min', 'Max', 'GraphPosition', 'PaperLength', 'XDivisions', 'YDivisions', 'Autosize', 'GraphClear', 'PaperStyle', 'FillColor', 'GridColor', 'Pen', 'Pens', 'ScaleMode', 'PenWidth', 'PenLineTo', 'PenMoveTo', 'PenColor', 'PenWidthArr', 'PenLineToArr', 'PenMoveToArr', 'PenColorArr'),
    'VBX:MhInput': ('BackColor', 'BorderStyle', 'Name', 'DragIcon', 'DragMode', 'Enabled', 'FieldType', 'FontBold', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Index', 'Left', 'LinkItem', 'LinkMode', 'LinkTimeOut', 'LinkTopic', 'Mask', 'MousePointer', 'Parent', 'PassChar', 'Position', 'TabIndex', '', 'Tag', '', 'TextLen', 'Top', 'Undo', 'Visible', 'Width', 'ScrollBars', 'MultiLine', 'Alignment', 'CaretInsert', 'CaretOverStrike', 'WordWrap', 'TextRaw', 'SelStart', 'SelLength', 'SelText', 'FontItalic', 'Indent', 'hWnd'),
    'VBX:MhIntInput': ('Name', 'Index', 'BackColor', 'DragIcon', 'DragMode', 'Enabled', 'FontBold', 'FontItalic', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Left', 'MousePointer', 'Parent', 'TabIndex', '', 'Tag', 'Top', 'Visible', 'Width', 'Alignment', 'BevelSize', 'BevelStyle', 'BorderColor', 'BorderStyle', 'FillColor', 'LightColor', 'ShadowColor', 'TextColor', 'SelLength', 'SelStart', 'SelText', 'Text', 'Max', 'Min', 'ReadOnly', 'Spin', 'SpinChange', 'Undo', 'Value', 'SpinDelay', 'SpinSpeed', 'Indent', 'AutoHScroll', 'FontStyle', 'CaretHeight', 'CaretWidth', 'CaretColor', 'CaretStyle', 'CaretVAlign', 'CaretInterval', 'CaretVisible', 'hWnd', '', '', '', '', '', '', '', '', 'VAlignment'),
    'VBX:MhInvisible': ('Name', 'Index', 'Enabled', 'Tag', 'Parent', 'Left', 'Top', 'Width', 'Height', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'hWnd'),
    'VBX:MhMDI': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Caption', 'BorderStyle', 'Icon', 'ArrangeIcons', 'Picture', 'WindowState', 'ControlBox', 'MinButton', 'MaxButton', 'RedrawMode', 'ForeColor', 'ScaleHeight', 'ScaleWidth', 'Active', 'ScrollBars', 'VScrollMin', 'VScrollMax', 'VScrollValue', 'VScrollSmallChange', 'VScrollLargeChange', 'HScrollMin', 'HScrollMax', 'HScrollValue', 'HScrollSmallChange', 'HScrollLargeChange', 'InstantScrollBars', 'ScrollChildren'),
    'VBX:MhMultiple': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Value', 'TabIndex', 'Style', 'Autosize', 'AutoSwitch', 'Edges', 'BackColor', 'DragIcon', 'DragMode', 'Parent', 'Tag', '', 'hWnd'),
    'VBX:MhState': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Value', 'TabIndex', 'Style', 'Autosize', 'TimerInterval', 'BackColor', 'Parent', 'Tag'),
    'VBX:MhStretch': ('Name', 'Index', 'Parent', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', '', 'Tag', 'AutoLinkHwnd', 'Thickness', 'AutoCutoff', 'CornerWidth'),
    'VBX:MhTagBox': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'BackColor', 'ForeColor', 'List', 'Tagged', 'ListCount', 'ListIndex', 'Sorted', 'FindString', 'FoundString', 'SelectedCount', 'TopIndex', 'ClearBox', 'ScreenUpdate', 'MultiColumn', 'SingleSelect', 'ExtendedSelect', 'HorizScroll', 'ColumnWidth', '', 'hWnd', '', 'LastAdded'),
    'VBX:MhThreed': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'DragMode', 'DragIcon', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'BackColor', 'ForeColor', 'BorderColor', 'ShadowColor', 'LightColor', 'OuterFillColor', 'FillColor', 'InnerTop', 'InnerLeft', 'InnerRight', 'InnerBottom', 'Min', 'Max', 'Value', 'Alignment', 'Caption', 'Style', 'TextFillColor', 'TextColor', 'MultiLine', 'MousePointer', 'TabIndex', 'VerticalFill', 'ReverseFill', 'ScaleMode', 'hWnd'),
    'VBX:MhTimer': ('Name', 'Index', 'Enabled', 'Interval', 'Tag', 'Parent', 'Left', 'Top', 'Width', 'Height'),
    'VBX:MhTool': ('Name', 'Index', 'Parent', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Rows', 'Cols', 'PictureUpArr', 'PictureDownArr', 'SizingMode', 'StateToolArr', 'ToolFocus', 'BorderColor', 'ToolboxStyle', 'ValueArr', 'PictureDisabledArr', 'ToolEnabledArr', 'GroupArr', 'ToolWidth', 'ToolHeight', '', 'DblClickEnabled', 'PictureUp', 'PictureDown', 'PictureDisabled', 'ToolIndex', 'StateTool', 'ToolEnabled', 'Value', 'Group', 'BackColor', 'FillColor', 'MDI', 'MinButton', 'MaxButton', 'ControlBox', 'WindowState', 'BorderStyle', 'Caption', 'Icon'),
    'VBX:MhVScroll': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'LargeUp', 'LargeDown', 'Max', 'Min', 'SmallUp', 'SmallDown', 'Value', 'Parent'),
    'VBX:MsgBlaster': ('Name', 'Index', 'Parent', 'Tag', 'hWnd', 'hWndTarget', 'MsgList', 'MsgPassage'),
    'VBX:PictureClip': ('Name', 'Index', 'Width', 'Height', 'Parent', 'Tag', 'Picture', 'Rows', 'Cols', 'GraphicCell', 'Clip', 'ClipX', 'ClipY', 'ClipWidth', 'ClipHeight', 'StretchX', 'StretchY', 'Location', 'CellWidth', 'CellHeight', 'CacheSize', 'FreeMem', '', 'hWnd'),
    'VBX:Rotext': ('Name', 'Index', '', '', 'ForeColor', 'Left', 'Top', 'Width', 'Height', '', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'Parent', 'Tag', '', 'Angle'),
    'VBX:SSCheck': ('Name', 'Index', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Alignment', 'Value', '', 'Font3D', 'hWnd'),
    'VBX:SSCombo': ('Name', 'Index', 'AllowForPicture', '', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Sorted', 'List', 'ListIndex', 'ListCount', 'ShadowColor', 'Font3D', 'ScrollVertical', 'DividerStyle', 'EmptyList', 'Picture', 'WndStyle', 'FixedHeight', 'LastAdded', '(TabSettings)', 'TabScale', 'TabCharacter', 'Indent', 'TabPos', 'TabType', 'BackColor', 'ListStyle', 'FindFirst', 'FindNext', 'LastFound', 'LastReplaced', '', 'AutoHScroll', 'SelLength', 'SelStart', 'SelText', 'Style', 'TextLimit', 'MaxDropDnItems', 'Hwnd', 'Case', 'HoldFontH', '', 'FndFirst', 'FndNext'),
    'VBX:SSCommand': ('Name', 'Index', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Picture', 'BevelWidth', 'RoundedCorners', 'Outline', 'AutoSize', '', 'Font3D', 'Value', 'hWnd'),
    'VBX:SSDir': ('Name', 'Index', '', 'Parent', 'BorderStyle', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'List', 'ListIndex', 'ListCount', 'Selected', 'ShadowColor', 'Font3D', 'IntegralSize', 'ScrollVertical', 'ScrollHorizontal', 'DividerStyle', 'EmptyList', 'WndStyle', 'FixedHeight', 'BackColor', 'ListStyle', 'TopIndex', 'Path', 'Hwnd', 'FlagSubDirs', 'Caption', 'Case'),
    'VBX:SSDrive': ('Name', 'Index', '', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'List', 'ListIndex', 'ListCount', 'ShadowColor', 'Font3D', 'ScrollVertical', 'DividerStyle', 'WndStyle', 'FixedHeight', 'BackColor', 'ListStyle', 'Drive', 'MaxDropDnItems', 'DriveRemovable', 'DriveFixed', 'DriveRemote', 'DriveRam', 'Hwnd', 'Case'),
    'VBX:SSFile': ('Name', 'Index', '', 'Parent', 'BorderStyle', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'List', 'ListIndex', 'ListIndexMulti', 'ListCount', 'SelectCount', 'Selected', 'ShadowColor', 'Font3D', 'MultiColumn', 'SelectionType', 'IntegralSize', 'ColumnWidth', 'ScrollVertical', 'ScrollHorizontal', 'DividerStyle', 'EmptyList', 'WndStyle', 'FixedHeight', 'BackColor', 'ListStyle', 'FindFirst', 'FindNext', 'LastFound', 'TopIndex', 'Archive', 'FileName', 'Hidden', 'Normal', 'Path', 'Pattern', 'ReadOnly', 'System', 'FileTypePictures', 'Hwnd', 'Caption', 'Case', '', 'FndFirst', 'FndNext'),
    'VBX:SSFrame': ('Name', 'Index', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', 'Tag', 'Alignment', '', 'ShadowColor', 'Font3D', 'ShadowStyle', 'hWnd'),
    'VBX:SSList': ('Name', 'Index', 'AllowForPicture', '', 'Parent', 'BorderStyle', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Sorted', 'List', 'ListIndex', 'ListIndexMulti', 'ListCount', 'SelectCount', 'Selected', 'ShadowColor', 'Font3D', 'MultiColumn', 'SelectionType', 'IntegralSize', 'ColumnWidth', 'ScrollVertical', 'ScrollHorizontal', 'DividerStyle', 'ReFreshOnUpdate', 'EmptyList', 'Picture', 'WndStyle', 'FixedHeight', 'LastAdded', '(TabSettings)', 'TabScale', 'TabCharacter', 'Indent', 'TabPos', 'TabType', 'BackColor', 'ListStyle', 'FindFirst', 'FindNext', 'LastFound', 'LastReplaced', 'TopIndex', 'Text', 'Hwnd', 'Caption', 'Case', '', 'FndFirst', 'FndNext'),
    'VBX:SSMenu': ('Name', 'Parent', 'Left', 'Top', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'BevelTopMenu', 'BevelDropdown', 'BevelSelection', '', 'ShadowColor', 'Font3D', 'DividerStyle', 'SelectionStyle', 'TopMenuStyle', 'TopPicAlignment', 'TopPicPicture', 'TopPicItemName', 'DropDownStyle'),
    'VBX:SSOption': ('Name', 'Index', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Alignment', 'Value', '', 'Font3D', 'hWnd'),
    'VBX:SSPanel': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', 'Tag', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'BevelWidth', 'BorderWidth', 'BevelOuter', 'BevelInner', 'RoundedCorners', 'Outline', '', 'FloodType', 'FloodColor', 'FloodPercent', 'ShadowColor', 'FloodShowPct', 'Font3D', 'Alignment', 'AutoSize', 'hWnd'),
    'VBX:SSRadio': ('Name', 'Index', 'Parent', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'Alignment', 'Value', '', 'Font3D'),
    'VBX:SSRibbon': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'Tag', 'Value', 'GroupNumber', 'GroupAllowAllUp', 'PictureUp', 'PictureDn', 'PictureDnChange', 'AutoSize', 'RoundedCorners', '', 'PictureDisabled', 'BevelWidth', 'Outline', 'hWnd'),
    'VBX:Spin': ('Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'Max', 'Min', 'Value', 'WrapAround', 'ChangeValue', 'BoundaryBeep'),
    'VBX:ToolButton': ('Name', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Parent', 'DragMode', 'DragIcon', 'Tag', '', 'ButtonSource', 'ButtonType', 'Picture', 'CustomCount', 'CustomButton', 'AutoSize', 'StandardButton', 'Value', '', 'HintMessage', 'Preserve'),
    'VBX:VBAScroll': ('Name', '', '', '', 'Tag', 'HorizLargeChange', 'VirtualWidth', 'HorizSmallChange', 'HorizTracking', 'HorizValue', 'ScrollBars', 'VertLargeChange', 'VirtualHeight', 'VertSmallChange', 'VertTracking', 'VertValue', 'VirtualIsMax', 'SavedWidth', 'SavedHeight'),
    'VBX:VBMailslots': ('Name', 'Left', 'Top', 'Enabled', 'Tag', 'Action', 'MailslotName', 'MessageSize', 'MailslotSize', 'Message', 'Priority', 'Timeout', 'NextSize', 'NextPriority'),
    'VBX:VBMsg': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Parent', 'Tag', 'hWnd', '', '(MessageSelector)', 'MessageTypes', 'MessageList', 'MessageCount', 'AddMessage', 'RemoveMessage', 'ClearMessages', 'SubClasshWnd', 'SendMessage', 'PostMessage', 'ReturnVal', 'wParam', 'lParam', 'LoWord', 'HiWord', 'String', 'lParam2String', 'MessageText', 'PostDefault'),
    'VBX:VideoSoftElastic': ('Name', 'BackColor', 'ForeColor', 'Index', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'TabIndex', '', 'Enabled', 'MousePointer', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', '', 'Align', 'AutoSizeChildren', 'BorderWidth', 'ChildSpacing', 'Splitter', 'BevelInner', 'BevelOuter', 'BevelInnerWidth', 'BevelOuterWidth', 'FloodDirection', 'FloodColor', 'FloodPercent', 'Caption', 'CaptionPos', 'hWnd', '', 'BevelChildren', 'AccessKey', 'WordWrap', 'MaxChildSize', 'MinChildSize', 'TagWidth', 'TagPosition', 'ShadowColor', 'Style', 'Version', 'IntBkg', 'QuickPaint', 'FreezeElastics', 'TagSplit', 'Picture', 'PicturePos', 'ButtonState', 'CornerColor', 'BevelOuterDir', 'Template', 'CaptionStyle', 'ForeColorDisabled', 'ConvInfo', 'ShowFocusRect', 'SetParent', 'ShowOutline'),
    'VBX:VideoSoftIndexTab': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', '', 'Visible', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'Caption', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', '', 'TabIndex', '', 'Enabled', 'MousePointer', '', 'BackColor', 'ForeColor', 'FrontTabColor', 'BackTabColor', 'NumTabs', 'CurrTab', 'FirstTab', 'Style', 'Position', 'AutoSwitch', 'AutoScroll', 'ClientTop', 'ClientHeight', 'ClientLeft', 'ClientWidth', 'hWnd', '', 'ShowFocusRect', 'TabCaption', 'TabsPerPage', 'BackSheets', 'TabOutlineColor', 'BorderWidth', 'BoldCurrent', 'DogEars', 'MouseOver', 'FrontTabForeColor', 'MultiRow', 'TabColor', 'TabPicture', 'TabEnabled', 'Version', 'MultiRowOffset', 'Template', 'CaptionStyle', 'TabHeight', 'GetTab', 'ConvInfo', 'New3D', 'SetParent'),
    'VBX:ccMouseWatch': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Tag', 'hWndParam'),
    'VBX:vsDraw': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'DragMode', 'DragIcon', 'Tag', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'BorderStyle', 'Enabled', 'MousePointer', '', 'Version', '', 'Action', 'Draw', 'ScaleLeft', 'ScaleTop', 'ScaleHeight', 'ScaleWidth', 'x1', 'y1', 'x2', 'y2', 'PenColor', 'PenWidth', 'PenStyle', 'BrushColor', 'BrushStyle', 'BackColor', 'TextColor', 'TextAngle', 'TextAlign', 'BackStyle', 'TextOut', 'PolyLine', 'Polygon', 'Picture', 'ConvInfo'),
    'VBX:vsInForm': ('Name', 'Index', '', '', 'hWnd', 'Parent', 'Tag', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'Caption', 'Version', '', 'OnTop', 'ClipMon', 'AcceptFiles', 'NumFiles', 'FileName', 'FreeMemory', 'FreeSystem', 'FreeGDI', 'FreeUser', 'CustomFrame', 'FrameStyle', 'FrameCorners', 'FrameWidth', 'FrameColor', 'FrameColorInactive', 'MinWidth', 'MaxWidth', 'MinHeight', 'MaxHeight', 'FrameSizing', 'BarStyle', 'BarHeight', 'BarColor', 'BarColorInactive', 'CapMultiLine', 'CapStyle', 'CapAlign', 'CapColor', 'CapColorInactive', 'ButtonsLeft', 'ButtonsRight', 'PictLeft0', 'PictLeft1', 'PictLeft2', 'PictRight0', 'PictRight1', 'PictRight2', 'ConvInfo', 'FrameButtons'),
    'VBX:vsPrinter': ('Name', '', 'BorderStyle', 'BackColor', 'Index', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Parent', 'Tag', 'Enabled', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontUnderline', 'HdrFontName', 'HdrFontSize', 'HdrFontBold', 'HdrFontItalic', 'HdrFontUnderline', 'Version', '', 'AbortWindow', 'AbortCaption', 'FileName', 'Action', 'Text', 'Paragraph', 'Table', 'TableSep', 'Error', 'CurrentPage', 'CurrentLine', 'CurrentColumn', 'Columns', 'PageBorder', 'TableBorder', 'Header', 'Footer', 'SpaceAfter', 'IndentFirst', 'IndentLeft', 'IndentRight', 'IndentTab', 'LineSpacing', 'TextAlign', 'TextAngle', 'MarginLeft', 'MarginRight', 'MarginTop', 'MarginBottom', 'PageWidth', 'PageHeight', 'CurrentX', 'CurrentY', 'X1', 'Y1', 'X2', 'Y2', 'Picture', 'hdc', 'Device', 'Driver', 'Port', 'Orientation', 'NDevices', 'Devices', 'DPI', 'Preview', 'PreviewPage', 'HdrColor', 'TextColor', 'TextWid', 'TextHei', 'Measure', 'Draw', 'PolyLine', 'Polygon', 'PenColor', 'PenWidth', 'PenStyle', 'BrushColor', 'BrushStyle', 'PhysicalPage', 'PreviewMode', 'ConvInfo', 'NPorts', 'Ports', 'hWnd', 'CalcText', 'CalcParagraph', 'CalcTable'),
    'VBX:vsViewPort': ('Name', 'BackColor', 'BorderStyle', 'hWnd', 'Parent', 'Dummy', 'Index', 'Tag', 'Left', 'Top', 'Width', 'Height', 'Visible', 'Version', '', 'VirtualWidth', 'VirtualLeft', 'LargeChangeHorz', 'SmallChangeHorz', 'VirtualHeight', 'VirtualTop', 'LargeChangeVert', 'SmallChangeVert', 'Track', 'AutoScroll', 'ConvInfo', 'Visible'),
}
_EXP_VBX_CLASS_FILES = {
    'VBX:PicBtn': ('VBPICBTN.VBX',),
    'VBX:CGroupBox': ('VBGP.VBX',),
    'VBX:CSFORM': ('CSFORM.VBX',),
    'VBX:CSPict': ('CSPICT.VBX',),
    'VBX:ContextHelp': ('TOOLBUTN.VBX',),
    'VBX:DragDrop': ('DRAGDROP.VBX',),
    'VBX:GRAPH': ('GRAPH.VBX',),
    'VBX:Gauge': ('GAUGE.VBX',),
    'VBX:Graph': ('GRAPH.VBX',),
    'VBX:Grid': ('GRID.VBX',),
    'VBX:HMeter': ('HMETER.VBX',),
    'VBX:ImageMan': ('IMVB3.VBX',),
    'VBX:Init': ('INICON2.VBX',),
    'VBX:Label3D': ('3DLABEL.VBX',),
    'VBX:MDIChild': ('MDICHILD.VBX',),
    'VBX:MMControl': ('MCI.VBX',),
    'VBX:Mh3dButn': ('LABSTAT2.VBX', 'MHEN200.VBX'),
    'VBX:Mh3dCalendar': ('MHGCAL.VBX',),
    'VBX:Mh3dCommand': ('MHGCMD.VBX',),
    'VBX:Mh3dLabel': ('MHGLBL.VBX',),
    'VBX:Mh3dMenu': ('MHGMEN.VBX',),
    'VBX:MhCallBack': ('LABSTAT1.VBX',),
    'VBX:MhCardDeck': ('MHCD200.VBX',),
    'VBX:MhCommand': ('LABSTAT2.VBX', 'MHCM200.VBX', 'MHEN200.VBX'),
    'VBX:MhFlip': ('LABSTAT2.VBX', 'MHEN200.VBX'),
    'VBX:MhGauge': ('MHGA200.VBX',),
    'VBX:MhHScroll': ('LABSTAT2.VBX', 'MHEN200.VBX'),
    'VBX:MhHistograph': ('LABSTAT3.VBX',),
    'VBX:MhInput': ('LABSTAT2.VBX', 'MHEN200.VBX', 'MHIN200.VBX'),
    'VBX:MhIntInput': ('MHININT.VBX',),
    'VBX:MhInvisible': ('MHIV200.VBX',),
    'VBX:MhMDI': ('LABSTAT2.VBX', 'MHEN200.VBX'),
    'VBX:MhMultiple': ('MHML200.VBX',),
    'VBX:MhState': ('KEYSTAT.VBX',),
    'VBX:MhStretch': ('LABSTAT1.VBX', 'MHAD200.VBX'),
    'VBX:MhTagBox': ('LABSTAT2.VBX', 'MHEN200.VBX', 'MHTG200.VBX'),
    'VBX:MhThreed': ('LABSTAT2.VBX', 'MH3D200.VBX', 'MHEN200.VBX'),
    'VBX:MhTimer': ('MHTM200.VBX',),
    'VBX:MhTool': ('LABSTAT1.VBX', 'MHAD200.VBX'),
    'VBX:MhVScroll': ('LABSTAT2.VBX', 'MHEN200.VBX'),
    'VBX:MsgBlaster': ('MSGBLAST.VBX',),
    'VBX:PictureClip': ('PICCLIP.VBX',),
    'VBX:Rotext': ('ROTEXT1.VBX',),
    'VBX:SSCheck': ('SS3D.VBX', 'THREED.VBX'),
    'VBX:SSCombo': ('SS3D2.VBX',),
    'VBX:SSCommand': ('SS3D.VBX', 'THREED.VBX'),
    'VBX:SSDir': ('SS3D2.VBX',),
    'VBX:SSDrive': ('SS3D2.VBX',),
    'VBX:SSFile': ('SS3D2.VBX',),
    'VBX:SSFrame': ('SS3D.VBX', 'THREED.VBX'),
    'VBX:SSList': ('SS3D2.VBX',),
    'VBX:SSMenu': ('SS3D3.VBX',),
    'VBX:SSOption': ('SS3D.VBX', 'THREED.VBX'),
    'VBX:SSPanel': ('SS3D.VBX', 'THREED.VBX'),
    'VBX:SSRadio': ('THREED.VBX',),
    'VBX:SSRibbon': ('SS3D.VBX', 'THREED.VBX'),
    'VBX:Spin': ('SPIN.VBX',),
    'VBX:ToolButton': ('TOOLBUTN.VBX',),
    'VBX:VBAScroll': ('VBASCROL.VBX',),
    'VBX:VBMailslots': ('MSLOT1.VBX',),
    'VBX:VBMsg': ('VBMSG.VBX',),
    'VBX:VideoSoftElastic': ('GS.VBX',),
    'VBX:VideoSoftIndexTab': ('GS.VBX',),
    'VBX:ccMouseWatch': ('CCMOUSE.VBX',),
    'VBX:vsDraw': ('GSV.VBX',),
    'VBX:vsInForm': ('GSV.VBX',),
    'VBX:vsPrinter': ('GSV.VBX',),
    'VBX:vsViewPort': ('GSV.VBX',),
}

# VB6 OCX 對映（僅證據充分者）：VBX 類別 -> (VB6 類別, GUID, 版本,
# OCX 檔)。CommonDialog/COMDLG32 GUID 見公開 .vbp 範例多處一致；
# 其餘 VBX 無已知 OCX GUID，不捏造 Object 行，僅在報告列未解。
_EXP_OCX_MAP = {
    "VBX:CommonDialog": ("MSComDlg.CommonDialog",
                         "{F9043C88-F6F2-101A-A3C9-08002B2F49FB}",
                         "1.2", "COMDLG32.OCX"),
}
_EXP_STDOLE_REFERENCE = (
    "Reference=*\\G{00020430-0000-0000-C000-000000000046}"
    "#2.0#0#StdOle2.tlb#OLE Automation")


def _exp_vbx_prop_name(cls, pid):
    """VBX 屬性名（推定，證據為既有 _FP_* 對映表/MODEL 盤點）。
    回 (name, kind) kind=geom/font/None；無對映回 (None, None)。"""
    if pid in _fp_geom_pids(cls):
        return "Left", "geom"
    if pid in _EXP_VBX_CAPTION_PID.get(cls, ()):
        return "Caption", None
    if pid == _FP_FONT_PROP.get(cls, 12) and \
            _FP_PROP_TYPES.get((cls, pid)) == "font":
        return "FontName", "font"
    for field, (mp, _tier) in _FP_COLOR_MAP.items():
        if mp.get(cls) == pid:
            return {"back_color": "BackColor",
                    "fore_color": "ForeColor",
                    "border_color": "BorderColor",
                    "fill_color": "FillColor"}[field], None
    ev = _FP_EV_MAP.get(cls)
    if ev:
        if ev[0] == pid:
            return "Enabled", None
        if ev[1] == pid:
            return "Visible", None
    if _EXP_VBX_TAB_PID.get(cls) == pid:
        return "TabIndex", None
    names = _EXP_VBX_PROP_NAMES.get(cls)
    if names and isinstance(pid, int) and 0 <= pid < len(names) \
            and names[pid] and _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return names[pid], None  # MODEL 圖片真名優先（PictureUp 等）
    if _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return "Picture", None
    if names and isinstance(pid, int) and 0 <= pid < len(names) \
            and names[pid]:
        return names[pid], None
    return None, None


def _exp_prop_lines(version, cls, ctl, frx, stats, target_vb6):
    """單一控制項/表單的屬性行（不含 Begin/End）。frx 為
    _ExpFrx 或 None。ctl 需 appearance/geometry/caption/pictures/
    array_index/menu。"""
    lines = []
    app = ctl.get("appearance") or {}
    props = {}
    for k, v in (app.get("props") or {}).items():
        if k == "TAIL":
            stats.tail_comments += 1
            lines.append(f"' [event-tail] ff{v[0]} {v[1]}"
                         " (raw, not a design property)")
            continue
        try:
            props[int(k)] = v
        except (TypeError, ValueError):
            stats.parsed_props += 1
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{k} = {v!r} (raw)")
    # 圖片 payload 佇列（依 prop id）
    pic_queue = {}
    for p in ctl.get("pictures") or []:
        pic_queue.setdefault(p.get("prop"), []).append(p)
    geom_done = False
    caption_done = False
    index_done = False
    for pid in sorted(props):
        val = props[pid]
        stats.parsed_props += 1
        name = _exp_prop_name(version, cls, pid)
        vbx_inferred = False
        if name is None and cls.startswith("VBX:"):
            name, _kind = _exp_vbx_prop_name(cls, pid)
            vbx_inferred = name is not None
        typ = _FP_PROP_TYPES.get((cls, pid))
        if name is not None:
            stats.name_known += 1
        # 第二十四輪 B 逐類定案（分母不變、resolved 分開計）：
        def _resolved(kind, line):
            stats.resolved_props += 1
            stats.resolved_by_kind[kind] = \
                stats.resolved_by_kind.get(kind, 0) + 1
            stats.exported_comment += 1
            lines.append(line)
        if cls in ("Form", "PictureBox") and pid in (64, 66, 98) \
                and val == 0:
            # pid 超出 runtime propmap（Form VB3 長57/PictureBox55、
            # VB1 48/47）、值恆 0、僅容器類別、恆在屬性列尾：
            # 串流結構標記推定，非設計屬性
            _resolved("container_marker",
                      f"' [structural] prop_{pid} = 0 (container "
                      "stream marker, not a design property; inferred)")
            continue
        if cls == "Menu" and pid in (6, 7) and val == 255:
            # prop6=Separator 旗標（Caption="-" 已編碼）、
            # prop7=has_children（選單巢狀已編碼），menu 串流解析定案
            _resolved("menu_structural",
                      f"' [structural] prop_{pid} = 255 ("
                      + ("separator flag, encoded as Caption \"-\""
                         if pid == 6 else
                         "has-children flag, encoded as menu nesting")
                      + ")")
            continue
        if cls == "VBX:ClfFld100" and pid == 2:
            _resolved("vbx_geom_prefix",
                      f"' [structural] prop_2 = {val!r} (geometry "
                      "prefix marker, not a design property; inferred)")
            continue
        if cls == "Timer" and pid == 6 and version == 1 \
                and isinstance(val, int):
            # VB1 Timer prop6 = 打包 Left/Top（2xi16；rodent
            # 0x07F80078=Left120/Top2040、CodeBreaker
            # 0x05280060=Left96/Top1320，皆合理設計座標，推定）
            _left = val & 0xFFFF
            _top = (val >> 16) & 0xFFFF
            if _left >= 0x8000:
                _left -= 0x10000
            if _top >= 0x8000:
                _top -= 0x10000
            lines.append(f"Left = {_left}   ' [inferred: VB1 Timer "
                         "prop6 packed Left/Top]")
            lines.append(f"Top = {_top}   ' [inferred: VB1 Timer "
                         "prop6 packed Left/Top]")
            stats.exported_named += 1
            continue
        # 幾何四元組 -> Left/Top/Width/Height（或 X1..Y2 單值另走）
        if typ in ("geom8", "geom16") and isinstance(val, (list, tuple)) \
                and len(val) == 4:
            names4 = [_exp_prop_name(version, cls, pid + i)
                      for i in range(4)]
            if not all(names4) and vbx_inferred:
                names4 = ["Left", "Top", "Width", "Height"]
            if all(names4):
                for nm, vv in zip(names4, val):
                    lines.append(f"{nm} = {int(vv)}")
                stats.exported_named += 1
                if vbx_inferred:
                    stats.inferred_prop_names += 1
                geom_done = True
                continue
        if typ == "scale4" and isinstance(val, (list, tuple)):
            for nm, vv in zip(("ScaleLeft", "ScaleTop", "ScaleWidth",
                               "ScaleHeight"), val):
                lines.append(f"{nm} = {vv!r}   ' [inferred mapping]")
            stats.exported_named += 1
            continue
        if typ == "font" and isinstance(val, (list, tuple)) \
                and len(val) == 3:
            fname, fsize, flag = val
            if target_vb6:
                lines.append("BeginProperty Font")
                lines.append(f"   Name = {_exp_fmt_str(fname)}")
                lines.append(f"   Size = {fsize!r}")
                lines.append("   Charset = 0   ' [generated]")
                lines.append("   Weight = %d   ' [inferred from flag]"
                             % (700 if flag & 1 else 400))
                lines.append("   Underline = %d"
                             % (-1 if flag & 4 else 0))
                lines.append("   Italic = %d" % (-1 if flag & 2 else 0))
                lines.append("   Strikethrough = %d"
                             % (-1 if flag & 8 else 0))
                lines.append("EndProperty")
            else:
                lines.append(f"FontName = {_exp_fmt_str(fname)}")
                lines.append(f"FontSize = {fsize!r}")
                lines.append("FontBold = %d" % (-1 if flag & 1 else 0))
                lines.append("FontItalic = %d"
                             % (-1 if flag & 2 else 0))
                lines.append("FontStrikethru = %d"
                             % (-1 if flag & 8 else 0))
                lines.append("FontUnderline = %d"
                             % (-1 if flag & 4 else 0))
            stats.exported_named += 1
            if vbx_inferred:
                stats.inferred_prop_names += 1
            continue
        if typ == "pic" or (isinstance(val, (list, tuple))
                            and val and val[0] == "pic"):
            ln = val[1] if len(val) > 1 else None
            pic = None
            queue = pic_queue.get(pid) or []
            if queue:
                pic = queue.pop(0)
            if ln in (-1, 0) or (pic and pic.get("sentinel")):
                stats.picture_sentinel += 1
                # 名稱已知、設計時未設定（哨兵）：定案非未解
                stats.resolved_props += 1
                stats.resolved_by_kind["picture_sentinel"] = \
                    stats.resolved_by_kind.get("picture_sentinel", 0) + 1
                stats.exported_comment += 1
                lines.append(f"' [no-picture] {name or 'prop_%d' % pid}"
                             f" sentinel len={ln} (not set at design time)")
                continue
            if pic and pic.get("payload") and frx is not None and name:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"),
                              custom=cls.startswith("VBX:"))
                lines.append(f"{name} = {ref}")
                stats.exported_named += 1
                stats.pictures += 1
                stats.picture_bytes += len(pic["payload"])
                continue
            stats.lost_props += 1
            lines.append(f"' [lost] {name or 'prop_%d' % pid} picture"
                         f" len={ln} payload not recovered")
            continue
        if name is None or name in _EXP_RUNTIME_ONLY:
            stats.exported_comment += 1
            why = "runtime-only" if name else "unresolved prop id"
            lines.append(f"' [{why}] prop_{pid}"
                         f"{' (' + name + ')' if name else ''}"
                         f" = {val!r} (raw value preserved)")
            continue
        # MODEL 圖片類名稱但值為整數（sentinel/長度）：不具名匯出，
        # 避免 IDE 把整數當圖片設定；原始值註解保留。
        if isinstance(val, int) and re.search(
                r"Picture|Icon|Bitmap", name) \
                and not name.endswith("Change"):
            if val == 0:
                stats.resolved_props += 1
                stats.resolved_by_kind["picture_sentinel"] = \
                    stats.resolved_by_kind.get("picture_sentinel", 0) + 1
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{pid} ({name})"
                         f" = {val!r} (picture-like name, integer"
                         " value preserved)")
            continue
        # List/ItemData 清單值 -> FRX 記錄
        if name in ("List", "ItemData") and isinstance(
                val, (list, tuple)) and frx is not None:
            if name == "List":
                ref = frx.add_list(
                    [str(i).encode("latin1", "replace") for i in val],
                    cls, name)
            else:
                ref = frx.add_itemdata([int(i) for i in val], cls, name)
            lines.append(f"{name} = {ref}   ' [frx-list]")
            stats.exported_named += 1
            stats.list_frx += 1
            if vbx_inferred:
                stats.inferred_prop_names += 1
            continue
        # 多行/控制字元字串（及 VB6 多行 Text）-> FRX 字串記錄，
        # 避免換行破壞 FRM 行結構；格式見 _ExpFrx 註解。
        if isinstance(val, str) and frx is not None:
            multiline_text = target_vb6 and cls == "TextBox" \
                and name == "Text" and bool(props.get(23))
            needs_frx = multiline_text or any(
                ord(c) < 32 and c not in "\t" for c in val)
            if needs_frx:
                kind = "text" if (target_vb6 and name == "Text") \
                    else "caption"
                ref = frx.add_string(
                    val.encode("latin1", "replace"), cls, name, kind)
                lines.append(f"{name} = {ref}   ' [frx-string:"
                             f" {kind} record]")
                stats.exported_named += 1
                stats.string_frx += 1
                if vbx_inferred:
                    stats.inferred_prop_names += 1
                if name == "Caption":
                    caption_done = True
                continue
        text, kind = _exp_fmt_value(version, cls, pid, name, val)
        if text is None:
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{pid} ({name})"
                         f" = {val!r} (raw value preserved)")
            continue
        lines.append(f"{name} = {text}"
                     + ("   ' [inferred VBX prop name]"
                        if vbx_inferred else ""))
        stats.exported_named += 1
        if vbx_inferred:
            stats.inferred_prop_names += 1
        if name == "Caption":
            caption_done = True
        if name == "Index":
            index_done = True
    # 圖片在 pictures 清單但 props 無對應 pic 項（掃描找回者）
    for pid, queue in sorted(pic_queue.items(),
                             key=lambda kv: (kv[0] is None, kv[0])):
        for pic in queue:
            if pic.get("sentinel") or not pic.get("payload"):
                continue
            name = (_exp_prop_name(version, cls, pid)
                    or _exp_vbx_prop_name(cls, pid)[0]) if pid else None
            if name and frx is not None:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"),
                              custom=cls.startswith("VBX:"))
                lines.append(f"{name} = {ref}   ' [inferred: picture"
                             " recovered by scan, not in prop stream]")
                stats.inferred_lines += 1
                stats.pictures += 1
                stats.picture_bytes += len(pic["payload"])
    # 選單專屬欄位（menu dict，非 appearance.props）
    menu = ctl.get("menu")
    if cls == "Menu" and menu:
        if menu.get("caption") is not None and not caption_done:
            lines.append(f"Caption = {_exp_fmt_str(menu['caption'])}")
            stats.parsed_props += 1
            stats.exported_named += 1
            caption_done = True
        for field, nm in (("checked", "Checked"), ("enabled", "Enabled"),
                          ("visible", "Visible")):
            raw_key = {"checked": None, "enabled": "prop05_raw",
                       "visible": "prop02_raw"}[field]
            stored = (menu.get(raw_key) is not None) if raw_key \
                else bool(menu.get(field))
            if stored:
                lines.append(f"{nm} = {-1 if menu.get(field) else 0}")
                stats.parsed_props += 1
                stats.exported_named += 1
        if menu.get("shortcut_code"):
            lines.append(f"Shortcut = {menu['shortcut_code']}"
                         f"   ' [inferred code: {menu.get('shortcut')}]")
            stats.parsed_props += 1
            stats.exported_comment += 1
    # caption 掃描值（props 無 Caption 槽時）
    if not caption_done and ctl.get("caption") is not None \
            and cls in ("Label", "CommandButton", "CheckBox",
                        "OptionButton", "Frame", "Form") \
            or (not caption_done and cls.startswith("VBX:")
                and ctl.get("caption")):
        lines.append(f"Caption = {_exp_fmt_str(ctl['caption'])}"
                     "   ' [inferred: caption from scan, prop slot"
                     " absent]")
        stats.inferred_lines += 1
        caption_done = True
    # 幾何掃描值（props 無幾何槽時）
    if not geom_done and ctl.get("geometry") and cls != "Menu":
        g = ctl["geometry"]
        if cls == "Line" and ctl.get("line_points"):
            x1, y1, x2, y2 = ctl["line_points"]
            lines += [f"X1 = {x1}   ' [inferred: line endpoints]",
                      f"Y1 = {y1}", f"X2 = {x2}", f"Y2 = {y2}"]
        elif len(g) == 4:
            lines += [f"Left = {int(g[0])}   ' [inferred: geometry"
                      " from scan, prop slot absent]",
                      f"Top = {int(g[1])}", f"Width = {int(g[2])}",
                      f"Height = {int(g[3])}"]
        stats.inferred_lines += 1
    if ctl.get("array_index") is not None and not index_done:
        lines.append(f"Index = {int(ctl['array_index'])}")
        stats.inferred_lines += 1
    return lines


# --- FRX 記錄序列化 / 解析（v23-C）-----------------------------------
# 格式證據（公開文件 + 語料真專案對照，見 report.md）：
# - VB2/VB3 文字 FRM：u32 payload 長度 + payload，參照不加引號
#   （SCROLL-1.FRM Icon = SCROLL-1.FRX:0000，FRX 首 u32=766=ICO
#   長度、檔長 770）。
# - VB6 內建 Picture/Icon/DragIcon：u32(len+8) + 'lt\0\0' +
#   u32(len) + payload，參照加引號（OLE picture stream 形式，
#   公開 FRX 結構討論多例一致：GIF/BMP 12-byte 表頭）。
# - VB6 自訂控制項圖片（PropertyBag StdPicture）：u32(16+len) +
#   StdPicture CLSID + payload（推定：長度語意未經 IDE 實測）。
# - VB6 多行 TextBox.Text：u8 長度（>=255 時 0xFF + u16）+ 位元組。
# - Caption 等長字串：u32 長度 + 位元組（VBLM VBCaption 形式）。
# - ListBox/ComboBox List：u16 計數 + u16 最長項 + 逐項
#   u16 長度 + 位元組（VBLM VBList 形式）。
# - ItemData：u16 計數 + i32 逐項（推定，無公開證據、語料無值）。
_EXP_STDPICTURE_CLSID = bytes.fromhex(
    "0452e30b918fce119de300aa004bb851")  # {0BE35204-8F91-11CE-...}


def _exp_frx_record_picture(payload, target_vb6, custom=False):
    """圖片 payload -> (記錄位元組, kind)。"""
    payload = bytes(payload)
    if not target_vb6:
        return struct.pack("<I", len(payload)) + payload, "vb23-picture"
    if custom:
        return (struct.pack("<I", 16 + len(payload))
                + _EXP_STDPICTURE_CLSID + payload), "vb6-stdpicture"
    return (struct.pack("<III", len(payload) + 8, 0x746C,
                        len(payload)) + payload), "vb6-picture-lt"


def _exp_frx_record_string(data, kind):
    """字串位元組 -> (記錄, kind)；kind=text/caption。"""
    data = bytes(data)
    if kind == "text":
        if len(data) < 255:
            return bytes([len(data)]) + data, "vb6-text"
        return b"\xff" + struct.pack("<H", len(data)) + data, "vb6-text"
    return struct.pack("<I", len(data)) + data, "caption-string"


def _exp_frx_record_list(items):
    """List 項目（bytes 清單）-> (記錄, kind)。"""
    items = [bytes(i) for i in items]
    out = [struct.pack("<HH", len(items),
                       max((len(i) for i in items), default=0))]
    for i in items:
        out.append(struct.pack("<H", len(i)) + i)
    return b"".join(out), "list"


def _exp_frx_record_itemdata(values):
    """ItemData（int 清單）-> (記錄, kind)；格式推定。"""
    return (struct.pack("<H", len(values))
            + b"".join(struct.pack("<i", int(v)) for v in values),
            "itemdata")


def parse_frx_record(data, offset, kind):
    """解析單筆 FRX 記錄。回 {kind, offset, record_bytes,
    payload_bytes, payload|value|items}；格式不符 raise ValueError。
    kind: vb23-picture/vb6-picture-lt/vb6-stdpicture/vb6-text/
    caption-string/list/itemdata。"""
    if offset < 0 or offset >= len(data):
        raise ValueError("FRX offset out of range: %d" % offset)
    d = data[offset:]

    def need(n):
        if len(d) < n:
            raise ValueError("FRX record truncated at %d" % offset)

    if kind == "vb23-picture":
        need(4)
        ln = struct.unpack_from("<I", d, 0)[0]
        need(4 + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": 4 + ln, "payload_bytes": ln,
                "payload": bytes(d[4:4 + ln])}
    if kind == "vb6-picture-lt":
        need(12)
        total, sig, ln = struct.unpack_from("<III", d, 0)
        if sig != 0x746C:
            raise ValueError("FRX lt signature mismatch at %d" % offset)
        if total != ln + 8:
            raise ValueError("FRX lt length mismatch at %d" % offset)
        need(12 + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": 12 + ln, "payload_bytes": ln,
                "payload": bytes(d[12:12 + ln])}
    if kind == "vb6-stdpicture":
        need(20)
        total = struct.unpack_from("<I", d, 0)[0]
        if d[4:20] != _EXP_STDPICTURE_CLSID:
            raise ValueError("FRX StdPicture CLSID mismatch at %d"
                             % offset)
        if total < 16:
            raise ValueError("FRX StdPicture length mismatch at %d"
                             % offset)
        ln = total - 16
        need(4 + total)
        return {"kind": kind, "offset": offset,
                "record_bytes": 4 + total, "payload_bytes": ln,
                "payload": bytes(d[20:20 + ln])}
    if kind == "vb6-text":
        need(1)
        if d[0] == 0xFF:
            need(3)
            ln = struct.unpack_from("<H", d, 1)[0]
            hdr = 3
        else:
            ln = d[0]
            hdr = 1
        need(hdr + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": hdr + ln, "payload_bytes": ln,
                "value": bytes(d[hdr:hdr + ln])}
    if kind == "caption-string":
        need(4)
        ln = struct.unpack_from("<I", d, 0)[0]
        need(4 + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": 4 + ln, "payload_bytes": ln,
                "value": bytes(d[4:4 + ln])}
    if kind == "list":
        need(4)
        count, longest = struct.unpack_from("<HH", d, 0)
        pos = 4
        items = []
        for _ in range(count):
            need(pos + 2)
            ln = struct.unpack_from("<H", d, pos)[0]
            pos += 2
            need(pos + ln)
            items.append(bytes(d[pos:pos + ln]))
            pos += ln
        if items and max(len(i) for i in items) != longest:
            raise ValueError("FRX list longest mismatch at %d" % offset)
        return {"kind": kind, "offset": offset, "record_bytes": pos,
                "payload_bytes": pos - 4, "items": items}
    if kind == "itemdata":
        need(2)
        count = struct.unpack_from("<H", d, 0)[0]
        need(2 + 4 * count)
        vals = [struct.unpack_from("<i", d, 2 + 4 * i)[0]
                for i in range(count)]
        return {"kind": kind, "offset": offset,
                "record_bytes": 2 + 4 * count,
                "payload_bytes": 4 * count, "items": vals}
    raise ValueError("unknown FRX record kind: %r" % (kind,))


class _ExpFrx:
    """FRX 容器：依目標版本序列化記錄，參照格式隨版本
    （VB6 加引號、VB2/VB3 不加引號，offset 為 hex）。"""

    def __init__(self, filename, target_vb6=False):
        self.filename = filename
        self.target_vb6 = target_vb6
        self.data = bytearray()
        self.entries = []

    def _ref(self, off):
        if self.target_vb6:
            return '"%s":%04X' % (self.filename, off)
        return "%s:%04X" % (self.filename, off)

    def _add_record(self, record, kind, cls, prop_name, fmt,
                    payload_bytes):
        off = len(self.data)
        self.data += record
        self.entries.append({"offset": off, "bytes": payload_bytes,
                             "record_bytes": len(record),
                             "record_kind": kind, "class": cls,
                             "property": prop_name, "format": fmt})
        return self._ref(off)

    def add(self, payload, cls, prop_name, fmt, custom=False):
        record, kind = _exp_frx_record_picture(
            payload, self.target_vb6, custom)
        return self._add_record(record, kind, cls, prop_name, fmt,
                                len(payload))

    def add_string(self, data, cls, prop_name, kind):
        record, rkind = _exp_frx_record_string(data, kind)
        return self._add_record(record, rkind, cls, prop_name,
                                "string", len(data))

    def add_list(self, items, cls, prop_name):
        record, kind = _exp_frx_record_list(items)
        return self._add_record(record, kind, cls, prop_name,
                                "list", sum(len(i) for i in items))

    def add_itemdata(self, values, cls, prop_name):
        record, kind = _exp_frx_record_itemdata(values)
        return self._add_record(record, kind, cls, prop_name,
                                "itemdata", 4 * len(values))


def _exp_stream_pictures(stream, cls, existing):
    """循序屬性解析位置補圖片 payload：_fp_picture_spans2 掃描漏
    SSCommand prop23(0x17)/SSRibbon prop17 等（格式驗證不過或
    marker 不在掃描表），但循序文法已錨定 pid+len，payload 即
    位置 end-len..end。回補齊後的 pictures 清單。"""
    out = list(existing or [])
    # 第二十四輪 E：去重改 (prop, payload hash)，同 pid 同長度
    # 不同 payload（陣列控制項/雙圖）不再誤跳；逐 occ 補齊。
    have = {(p.get("prop"),
             hashlib.sha256(p["payload"]).hexdigest())
            for p in out if p.get("payload")}
    try:
        props, _ok, _err, positions = _fp_parse_props(
            stream, cls, want_pos=True)
    except Exception:
        return out
    for pid, occs in positions.items():
        if not isinstance(pid, int):
            continue
        if _FP_PROP_TYPES.get((cls, pid)) != "pic":
            continue
        for _pid_off, _ff, end in occs:
            # 值 = i32 長度 + payload（循序文法錨定，逐 occ 讀長）
            try:
                ln = struct.unpack_from(
                    "<i", stream, _pid_off + 1)[0]
            except Exception:
                continue
            if ln <= 0 or end - ln < 0 or end > len(stream):
                continue
            payload = bytes(stream[end - ln:end])
            key = (pid, hashlib.sha256(payload).hexdigest())
            if key in have:
                continue
            have.add(key)
            meta = _fp_picture_meta(
                {"prop": pid, "marker": "", "sentinel": False,
                 "format": _fp_picture_format(payload),
                 "payload": payload}, with_payload=True)
            meta["source"] = "sequential-prop-position"
            out.append(meta)
    return out


def _exp_collect_forms(exe_path, report):
    """正規化表單清單：[{name,caption,geometry,appearance,pictures,
    controls:[{name,class_name,parent_pos,depth,menu_level,...}],
    rcdata_id,source}]。優先由 exe 資源重解析（取 payload/容器樹），
    exe 不可用退回 report（無 payload、平坦樹，明標）。"""
    version = report.get("vb_version")
    forms = []
    blobs = {}
    if exe_path and os.path.isfile(exe_path):
        try:
            with open(exe_path, "rb") as fh:
                ne = NEFile(fh.read(), os.path.basename(exe_path))
            for res in ne.resources:
                if res["type"] == "RCDATA":
                    blobs[res["id"]] = ne.resource_bytes(res)
        except Exception:
            blobs = {}
    if version == 1:
        for rid in sorted(blobs):
            blob = blobs[rid]
            if blob[:2] != b"\x23\xcc":
                continue
            parsed = _fp_parse_vb1_form(blob)
            forms.append({
                "name": parsed.get("name"), "caption": parsed.get("caption"),
                "geometry": parsed.get("geometry"),
                "appearance": parsed.get("appearance"),
                "pictures": parsed.get("pictures") or [],
                "controls": parsed.get("controls") or [],
                "rcdata_id": rid, "source": "exe 表單資源重解析"})
        if forms:
            return forms
    if version in (2, 3):
        magic = b"\xff\xcc\x2b\x00" if version == 2 else b"\xff\xcc\x2c\x00"
        for form in report.get("forms") or []:
            blob = blobs.get(form.get("rcdata_id"))
            controls = []
            pictures = []
            appearance = form.get("appearance")
            if blob and blob[:4] == magic:
                recs, _anoms, _s, _a, _e = _fp_parse_vb23_record_list(blob)
                names = form.get("controls") or []
                for rec in recs:
                    if rec["index"] is None:
                        continue
                    info = _fp_parse_control_stream(
                        rec["stream"], form.get("geometry"))
                    idx = rec["index"]
                    controls.append({
                        "index": idx,
                        "name": (names[idx - 1]
                                 if 1 <= idx <= len(names) else None),
                        "array_index": rec.get("array_index"),
                        "caption": info.get("caption"),
                        "class_name": info.get("class_name"),
                        "geometry": info.get("geometry"),
                        "line_points": info.get("line_points"),
                        "menu": info.get("menu"),
                        "pictures": _exp_stream_pictures(
                            rec["stream"], info.get("class_name"),
                            info.get("pictures")),
                        "appearance": info.get("appearance"),
                        "parent_pos": rec.get("parent_pos"),
                        "depth": rec.get("depth") or 0,
                        "pops_before": rec.get("pops_before") or 0})
                _menus = [c for c in controls
                          if c.get("class_name") == "Menu"]
                _levels, _parents = _fp_menu_levels([
                    {"has_children": bool((c.get("menu") or {})
                                          .get("has_children")),
                     "pops_before": c.get("pops_before") or 0}
                    for c in _menus])
                for c, lv in zip(_menus, _levels):
                    c["menu_level"] = lv
                head = blob[15:]
                pictures = _exp_stream_pictures(
                    blob[15:_s], "Form",
                    [_fp_picture_meta(p, with_payload=True)
                     for p in _fp_parse_form_head_pictures(head)])
                appearance = _fp_appearance(blob[15:_s], "Form")
                source = "exe 表單資源重解析"
            else:
                for rec in form.get("control_records") or []:
                    c = dict(rec)
                    c["class_name"] = _fp_clean_class(
                        rec.get("class_guess"))
                    c.setdefault("parent_pos", None)
                    c.setdefault("depth", 0)
                    controls.append(c)
                source = "report（exe 不可用，無 payload/容器樹）"
            forms.append({
                "name": form.get("name"), "caption": form.get("caption"),
                "geometry": form.get("geometry"),
                "appearance": appearance, "pictures": pictures,
                "controls": controls,
                "rcdata_id": form.get("rcdata_id"), "source": source})
        return forms
    # VB1 且 exe 不可用：report forms
    for form in report.get("forms") or []:
        forms.append({
            "name": form.get("name"), "caption": form.get("caption"),
            "geometry": form.get("geometry"),
            "appearance": form.get("appearance"),
            "pictures": form.get("pictures") or [],
            "controls": form.get("controls") or [],
            "rcdata_id": form.get("rcdata_id"),
            "source": "report（exe 不可用，無 payload）"})
    return forms


def _exp_code_lines(module, stats, declares_first=True):
    """模組偽 Basic -> 可匯出行。VB23 程序無 Sub 包裝者補生成包裝
    並明標；(init) 宣告段原樣保留加註解；Declare 簽名原樣/
    未解者註解保留。"""
    lines = []
    if declares_first:
        for decl in module.get("declares") or []:
            stats.declares += 1
            sig = decl.get("signature") or ""
            if decl.get("signature_complete") or (
                    "signature_complete" not in decl
                    and sig.startswith("Declare ")
                    and "Function/Sub" not in sig and "未解" not in sig):
                lines.append(sig)
                if decl.get("signature_evidence"):
                    lines.append("' [declare evidence] "
                                 + decl["signature_evidence"])
            else:
                stats.declares_comment += 1
                lines.append(f"' [declare unresolved] {sig}")
        if module.get("declares"):
            lines.append("")
    for key, proc_lines in (module.get("pseudo_basic") or {}).items():
        stats.procs += 1
        body = list(proc_lines)
        if key == "(init)":
            lines.append("' [module init / declarations: pseudo-Basic,"
                         " not original source]")
            lines.extend(body)
            lines.append("")
            stats.procs_exported += 1
            continue
        first_code = next((ln.strip() for ln in body
                           if ln.strip() and not ln.strip()
                           .startswith("'")), "")
        wrapped = first_code.startswith(("Sub ", "Function ",
                                         "Private Sub", "Public Sub",
                                         "Private Function",
                                         "Public Function"))
        if not wrapped:
            name = _exp_sanitize(key, "Proc_")
            lines.append(f"Private Sub {name}()   ' [generated wrapper:"
                         " signature/params not recovered]")
            lines.extend(body)
            lines.append("End Sub")
        else:
            lines.extend(body)
            if not any(ln.strip() == "End Sub" or
                       ln.strip() == "End Function" for ln in body):
                lines.append("End Function" if "Function" in first_code
                             else "End Sub")
        lines.append("")
        stats.procs_exported += 1
    return lines


def _exp_render_form(version, form, module, stats, target_vb6,
                     frm_filename):
    """回 (frm_text, frx_bytes_or_None)。"""
    frx_name = os.path.splitext(frm_filename)[0] + \
        (".frx" if target_vb6 else ".FRX")
    frx = _ExpFrx(frx_name, target_vb6)
    form_name = form.get("name")
    generated_form = not form_name
    if generated_form:
        form_name = f"Form{form.get('rcdata_id') or 1}"
    form_name = _exp_sanitize(form_name, "Form")
    lines = ["VERSION 5.00" if target_vb6 else "VERSION 2.00"]
    if target_vb6:
        # 本表單用到的已對映 OCX：VB6 FRM 標頭 Object 行
        seen_ocx = []
        for ctl in form.get("controls") or []:
            ocx = _EXP_OCX_MAP.get(ctl.get("class_name") or "")
            if ocx and ocx not in seen_ocx:
                seen_ocx.append(ocx)
                lines.append('Object = "%s#%s#0"; "%s"'
                             % (ocx[1], ocx[2], ocx[3]))
    lines.append("' [exported by vb1_decoder v24: pseudo-recovery,"
                 " not original source; see recovery report]")
    if generated_form:
        lines.append("' [generated-name] form name not recovered")
    begin_cls = "VB.Form" if target_vb6 else "Form"
    lines.append(f"Begin {begin_cls} {form_name}")
    form_ctl = {"appearance": form.get("appearance"),
                "geometry": form.get("geometry"),
                "caption": form.get("caption"),
                "pictures": form.get("pictures") or [],
                "array_index": None, "menu": None}
    # 表單幾何在 props 內時已展開；Client* 與幾何重複仍照解析值匯出
    for ln in _exp_prop_lines(version, "Form", form_ctl, frx, stats,
                              target_vb6):
        lines.append("   " + ln)
    if target_vb6 and not any(ln.strip().startswith("LinkTopic")
                              for ln in lines):
        lines.append(f'   LinkTopic = "{form_name}"'
                     "   ' [generated]")
        stats.inferred_lines += 1
    controls = form.get("controls") or []
    stats.controls += len(controls)
    # 父子關係：一般控制項 parent_pos；選單以 menu_level 串接
    parents = []
    menu_stack = []
    for pos, ctl in enumerate(controls):
        cls = ctl.get("class_name") or ""
        if cls == "Menu":
            level = ctl.get("menu_level") or 0
            while menu_stack and menu_stack[-1][0] >= level:
                menu_stack.pop()
            parents.append(menu_stack[-1][1] if menu_stack else None)
            menu_stack.append((level, pos))
        else:
            p = ctl.get("parent_pos")
            parents.append(p if isinstance(p, int) and 0 <= p < pos
                           else None)
    children = {}
    roots = []
    for pos, p in enumerate(parents):
        if p is None:
            roots.append(pos)
        else:
            children.setdefault(p, []).append(pos)

    def render(pos, depth):
        ctl = controls[pos]
        ind = "   " * depth
        cls_raw = ctl.get("class_name") or ""
        notes = []
        if cls_raw.startswith("VBX:"):
            cls = cls_raw[4:]
            stats.controls_vbx += 1
            notes.append(f"[VBX class {cls}: requires the original"
                         " .VBX; class name inferred from stream]")
            if target_vb6:
                notes.append("[VBX has no VB6 equivalent; kept as-is,"
                             " will not load in VB6 IDE]")
        elif cls_raw:
            cls = cls_raw
        else:
            cls = f"UnknownClass{ctl.get('index') or pos + 1}"
            stats.controls_unknown_class += 1
            notes.append("[generated-class] control class not recovered")
        name = ctl.get("name")
        if not name:
            name = f"ctl{ctl.get('index') or pos + 1}"
            stats.controls_generated_name += 1
            notes.append("[generated-name] original control name"
                         " empty/not recovered"
                         f" (index {ctl.get('index')})")
        name = _exp_sanitize(name, "ctl")
        for note in notes:
            lines.append(f"{ind}' {note}")
        if target_vb6 and cls_raw in _EXP_OCX_MAP:
            begin_cls = _EXP_OCX_MAP[cls_raw][0]
            notes.append("[mapped to VB6 OCX class %s]"
                         % begin_cls)
            for note in notes[-1:]:
                lines.append(f"{ind}' {note}")
        else:
            begin_cls = ("VB." + cls) if target_vb6 and \
                not cls_raw.startswith("VBX:") and cls_raw else cls
        lines.append(f"{ind}Begin {begin_cls} {name}")
        for ln in _exp_prop_lines(version, cls_raw or cls, ctl, frx,
                                  stats, target_vb6):
            lines.append(ind + "   " + ln)
        for child in children.get(pos, []):
            render(child, depth + 1)
        lines.append(f"{ind}End")

    for pos in roots:
        render(pos, 1)
    lines.append("End")
    if target_vb6:
        lines += [f'Attribute VB_Name = "{form_name}"',
                  "Attribute VB_GlobalNameSpace = False",
                  "Attribute VB_Creatable = False",
                  "Attribute VB_PredeclaredId = True",
                  "Attribute VB_Exposed = False"]
    if module is not None:
        lines.append("")
        lines.extend(_exp_code_lines(module, stats))
    stats.forms += 1
    stats.frx_entries.extend(
        dict(e, form=form_name, frx=frx_name) for e in frx.entries)
    return "\n".join(lines) + "\n", (bytes(frx.data) if frx.data else None)


def export_project(exe_path, report, out_dir):
    """專案匯出：VB2/VB3 -> .MAK+文字.FRM+.FRX+.BAS；
    VB1 -> VB6 .vbp/.frm/.frx/.bas。附復原報告.md 與
    export_stats.json。回 stats dict。"""
    version = report.get("vb_version")
    if version not in (1, 2, 3):
        raise ValueError(f"不支援的 VB 版本：{version}")
    target_vb6 = version == 1
    os.makedirs(out_dir, exist_ok=True)
    stats = _ExpStats()
    forms = _exp_collect_forms(exe_path, report)
    modules = report.get("modules") or []
    # 表單 <-> 模組配對：VB23 rcdata_id 相同；VB1 名稱相同
    used_modules = set()
    form_files = []
    used_names = set()
    for form in forms:
        module = None
        for i, m in enumerate(modules):
            if i in used_modules:
                continue
            if version in (2, 3) and m.get("rcdata_id") is not None \
                    and m.get("rcdata_id") == form.get("rcdata_id"):
                module = m
                used_modules.add(i)
                break
            if version == 1 and m.get("is_form") \
                    and m.get("name") and m.get("name") == form.get("name"):
                module = m
                used_modules.add(i)
                break
        base = _exp_sanitize(form.get("name")
                             or f"Form{form.get('rcdata_id') or 1}",
                             "Form")
        fname = base + (".frm" if target_vb6 else ".FRM")
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + (".frm" if target_vb6 else ".FRM")
            n += 1
        used_names.add(fname.lower())
        text, frx_data = _exp_render_form(version, form, module, stats,
                                          target_vb6, fname)
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(text.replace("\n", "\r\n")
                     .encode("latin1", "replace"))
        frx_file = None
        if frx_data:
            frx_file = os.path.splitext(fname)[0] + \
                (".frx" if target_vb6 else ".FRX")
            with open(os.path.join(out_dir, frx_file), "wb") as fh:
                fh.write(frx_data)
        form_files.append({"form": form.get("name"), "name": base,
                           "file": fname,
                           "frx": frx_file, "source": form.get("source"),
                           "controls": len(form.get("controls") or []),
                           "module_matched": module is not None})
    # 其餘模組 -> BAS
    _all_declare_keys = {(d.get("name"), d.get("dll"),
                          d.get("signature"))
                         for m in modules
                         for d in m.get("declares") or []}
    _extra_declares = [d for d in report.get("declares") or []
                       if (d.get("name"), d.get("dll"),
                           d.get("signature"))
                       not in _all_declare_keys] \
        if version in (2, 3) else []
    bas_files = []
    for i, m in enumerate(modules):
        if i in used_modules:
            continue
        raw_name = m.get("name")
        generated = not raw_name or re.fullmatch(r"seg\d+", str(raw_name))
        base = _exp_sanitize(raw_name if not generated
                             else f"Module{i + 1}", "Module")
        fname = base + (".bas" if target_vb6 else ".BAS")
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + (".bas" if target_vb6 else ".BAS")
            n += 1
        used_names.add(fname.lower())
        lines = ["' [exported by vb1_decoder v22-E: pseudo-Basic,"
                 " not original source]"]
        if generated:
            lines.append("' [generated-name] module name not recovered"
                         f" (segment/rcdata {m.get('segment')}"
                         f"/{m.get('rcdata_id')})")
        if target_vb6:
            lines.append(f'Attribute VB_Name = "{base}"')
        lines.append("")
        # VB23 Declare 在 report 頂層，未在任何模組出現者掛第一個 BAS
        mod_for_code = m
        if version in (2, 3) and not bas_files and _extra_declares:
            mod_for_code = dict(m)
            mod_for_code["declares"] = list(m.get("declares") or []) + \
                _extra_declares
        lines.extend(_exp_code_lines(mod_for_code, stats))
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(("\r\n".join(lines) + "\r\n")
                     .encode("utf-8"))
        stats.modules_bas += 1
        bas_files.append({"module": raw_name, "file": fname,
                          "generated_name": bool(generated)})
    if _extra_declares and not bas_files:
        # 無 BAS 模組可掛：另建 Declares.BAS，不遺失頂層 Declare
        fname = "Declares.BAS"
        lines = ["' [exported by vb1_decoder v22-E: Declare pool]",
                 ""]
        lines.extend(_exp_code_lines(
            {"declares": _extra_declares, "pseudo_basic": {}}, stats))
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(("\r\n".join(lines) + "\r\n")
                     .encode("utf-8"))
        stats.modules_bas += 1
        bas_files.append({"module": None, "file": fname,
                          "generated_name": True})
    proj = _exp_sanitize(os.path.splitext(
        re.split(r"[\\/]", exe_path or "project")[-1])[0],
        "Project")
    # VBX 引用：原專案檔案清單（exe RCDATA1）為證據；未涵蓋的
    # VBX 類別以 MODEL 盤點的類別->檔對映推定補行並明標。
    original_files = (report.get("project") or {}).get("files") or []
    vbx_files = []
    for f in original_files:
        base_f = os.path.basename(str(f)).upper()
        if base_f.endswith(".VBX") and base_f not in vbx_files:
            vbx_files.append(base_f)
    vbx_classes = sorted({ctl.get("class_name")
                          for form in forms
                          for ctl in form.get("controls") or []
                          if (ctl.get("class_name") or "")
                          .startswith("VBX:")})
    vbx_inferred = []
    for cls in vbx_classes:
        candidates = _EXP_VBX_CLASS_FILES.get(cls) or ()
        if candidates and not any(c in vbx_files for c in candidates):
            vbx_files.append(candidates[0])
            vbx_inferred.append({"class": cls, "file": candidates[0]})
    ocx_objects = []
    if target_vb6:
        for cls in vbx_classes:
            ocx = _EXP_OCX_MAP.get(cls)
            if ocx and ocx not in ocx_objects:
                ocx_objects.append(ocx)
    first_form = form_files[0]["name"] if form_files else None
    exe_name = (re.split(r"[\\/]", exe_path)[-1].upper()
                if exe_path else proj.upper() + ".EXE")
    if target_vb6:
        # VB6 .vbp：Type/Reference/Object/Form/Module/IconForm/
        # Startup/HelpFile/Title/ExeName32/Name/...（公開範例格式）
        vbp = ["Type=Exe", _EXP_STDOLE_REFERENCE]
        vbp += ["Object=%s#%s#0; %s" % (o[1], o[2], o[3])
                for o in ocx_objects]
        vbp += [f"Form={f['file']}" for f in form_files]
        vbp += [f"Module={os.path.splitext(b['file'])[0]}; {b['file']}"
                for b in bas_files]
        if first_form:
            vbp += [f'IconForm="{first_form}"',
                    f'Startup="{first_form}"']
        vbp += ['HelpFile=""', f'Title="{proj}"',
                f'ExeName32="{exe_name}"', f'Name="{proj}"',
                'HelpContextID="0"', 'CompatibleMode="0"',
                "MajorVer=1", "MinorVer=0", "RevisionVer=0",
                "AutoIncrementVer=0"]
        proj_file = proj + ".vbp"
        with open(os.path.join(out_dir, proj_file), "wb") as fh:
            fh.write(("\r\n".join(vbp) + "\r\n").encode("latin1"))
    else:
        # VB2/VB3 .MAK：檔案清單（表單/BAS/裸 .VBX 行，首行表單
        # 為啟動表單）+ ProjWinSize/ProjWinShow/IconForm/Title/
        # ExeName（真 MAK 對照：SCROLL-1.MAK、VISDATA.MAK 等；
        # ProjWinSize 為生成預設值）。
        mak = [f["file"] for f in form_files]
        mak += [b["file"] for b in bas_files]
        mak += vbx_files
        mak += ["ProjWinSize=100,373,248,215", "ProjWinShow=2"]
        if first_form:
            mak.append(f'IconForm="{first_form}"')
        mak += [f'Title="{proj}"', f'ExeName="{exe_name}"']
        proj_file = proj + ".MAK"
        with open(os.path.join(out_dir, proj_file), "wb") as fh:
            fh.write(("\r\n".join(mak) + "\r\n").encode("latin1"))
    result = stats.as_dict()
    result.update({"vb_version": version, "target": "VB6" if target_vb6
                   else f"VB{version} text (VERSION 2.00)",
                   "project_file": proj_file, "form_files": form_files,
                   "bas_files": bas_files,
                   "original_project_files": original_files,
                   "vbx_files": vbx_files,
                   "vbx_classes": vbx_classes,
                   "vbx_inferred": vbx_inferred,
                   "ocx_objects": [list(o) for o in ocx_objects],
                   "startup_form": first_form,
                   "icon_form": first_form,
                   "runtime_warning": report.get("runtime_warning"),
                   "totals": {k: (report.get("totals") or {}).get(k)
                              for k in ("procs", "pseudo_statements",
                                        "pseudo_restored", "forms")}})
    with open(os.path.join(out_dir, "export_stats.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(out_dir, "復原報告.md"), "w",
              encoding="utf-8") as fh:
        fh.write(_exp_recovery_report(exe_path, report, result))
    return result


def _exp_recovery_report(exe_path, report, st):
    ver = st["vb_version"]
    lines = [
        "# 復原報告（vb1_decoder v24 專案匯出）", "",
        f"- 來源：`{os.path.basename(exe_path or '')}`（VB{ver}，"
        "只靜態分析，未執行）",
        f"- 匯出目標：{st['target']}；專案檔 `{st['project_file']}`",
        "- 原始專案檔案清單（exe 內專案資訊）：" +
        (", ".join(st["original_project_files"]) or "（無）"),
        "",
    ]
    if st.get("runtime_warning"):
        lines += [f"> ⚠ 警告：{st['runtime_warning']}"
                  "（程序未解碼，匯出僅含表單/屬性；"
                  "請以 --runtime 指定對應 vbrun dll 後重跑）", ""]
    lines += [
        "## 量化（真值 / 生成 / 遺失）", "",
        f"- 表單 {st['forms']}、BAS 模組 {st['modules_bas']}、"
        f"控制項 {st['controls']}"
        f"（生成名 {st['controls_generated_name']}、"
        f"VBX 類別 {st['controls_vbx']}、"
        f"未知類別 {st['controls_unknown_class']}）",
        f"- 解析屬性值 {st['parsed_props']}：以真屬性名匯出 "
        f"{st['exported_named']}、以註解保留原始值 "
        f"{st['exported_comment']}、遺失 {st['lost_props']}"
        f"（匯出率 {st['prop_export_ratio']}、"
        f"真名率 {st['prop_named_ratio']}）",
        f"- 推定行 {st['inferred_lines']}（幾何/caption 掃描值、"
        "Index、LinkTopic 等，非屬性串流原值，FRM 內註解明標）",
        f"- 事件尾段註解 {st['tail_comments']}"
        "（ff<n> 事件參照原始位元組，非設計屬性）",
        f"- 圖片 {st['pictures']} 張 / {st['picture_bytes']} B 寫入 FRX"
        f"（依目標序列化記錄，見下）；無圖哨兵 {st['picture_sentinel']}",
        f"- FRX 字串記錄 {st.get('string_frx', 0)}、List/ItemData"
        f" 記錄 {st.get('list_frx', 0)}",
        f"- VBX 引用 {st.get('vbx_files') or []}"
        f"（推定補行 {st.get('vbx_inferred') or []}）；"
        f"OCX Object {st.get('ocx_objects') or []}",
        f"- 啟動/Icon 表單 {st.get('startup_form')}"
        "（第一表單，推定：原啟動表單未證實）",
        f"- 程序 {st['procs_exported']}/{st['procs']} 匯出"
        "（偽 Basic；VB2/VB3 程序名除事件處理器外為生成名，"
        "簽名 kind/回傳/參數數由程序描述子還原、事件參數型別"
        "由事件表還原，非事件參數型別推定明標）",
        f"- Declare {st['declares']}：其中註解保留 "
        f"{st['declares_comment']}（簽名未解）",
        f"- 偽 Basic 敘述 restored "
        f"{st['totals'].get('pseudo_restored')}/"
        f"{st['totals'].get('pseudo_statements')}（解碼器口徑）",
        "",
        "## 檔案", "",
    ]
    for f in st["form_files"]:
        lines.append(f"- `{f['file']}`"
                     + (f" + `{f['frx']}`" if f["frx"] else "")
                     + f"（表單 {f['form']}，控制項 {f['controls']}，"
                     f"來源 {f['source']}，模組配對 "
                     f"{'是' if f['module_matched'] else '否'}）")
    for b in st["bas_files"]:
        lines.append(f"- `{b['file']}`（模組 {b['module']}"
                     + ("，生成名" if b["generated_name"] else "") + "）")
    lines += [
        "",
        "## 明標與未解", "",
        "- FRM 內 `[generated-name]`/`[generated-class]`/`[inferred]`/"
        "`[unresolved]`/`[runtime-only]`/`[lost]` 註解即生成/推定/遺失"
        "標記；未標記者為解析值 + runtime propmap 屬性名"
        + ("（VB1 屬性名借 VB2 propmap，推定）。" if ver == 1
           else "（VB2/VB3 propmap 證實）。"),
        "- FRX 依目標序列化：VB2/VB3 為 u32 長度+payload、參照"
        "不加引號；VB6 內建圖片為 lt 形式 12-byte 表頭、參照加"
        "引號，自訂控制項圖片為 StdPicture CLSID 形式（推定）；"
        "多行 Text/Caption/List 亦為 FRX 記錄。未實測 VB3/VB6 IDE"
        "載入，不宣稱可直接開啟。VBX 控制項需原 .VBX" +
        ("，VB6 無 VBX 對應者僅保留類別名（已對映 OCX 者除外）。"
         if ver == 1 else "（MAK 已列裸 .VBX 行）。"),
        "- 程序本體為偽 Basic（restored 口徑見上），非原原始碼；"
        "變數/屬性描述子名（var_segN/prop_nn 等）為身分名非原名。",
        "- MAK 為 VB2/VB3 格式（檔案清單+裸 .VBX 行+ProjWinSize/"
        "ProjWinShow/IconForm/Title/ExeName，ProjWinSize 生成預設）；"
        "VBP 含 stdole Reference 與已對映 OCX 的 Object 行，未對映"
        " VBX 不捏造 GUID。",
        "- FRM/MAK/VBP 以 latin1 寫出以保留原字串位元組，FRM 內偽"
        " Basic 中文註解因此降為 '?'；BAS 為 UTF-8（含中文註解），"
        "進 IDE 前可能需轉 ANSI。",
    ]
    return "\n".join(lines) + "\n"


def parse_text_frm(text):
    """文字 FRM 回讀解析（匯出驗證用）：Begin/End 樹 + 屬性計數。
    回 {version, root, controls, props_named, props_comment,
    begin_property}。"""
    root = None
    stack = []
    controls = 0
    props_named = 0
    props_comment = 0
    begin_property = 0
    version = None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("VERSION"):
            version = line.split()[-1]
            continue
        m = re.match(r"Begin\s+(\S+)\s+(\S+)$", line)
        if m:
            node = {"class": m.group(1), "name": m.group(2),
                    "props": {}, "children": []}
            if stack:
                stack[-1]["children"].append(node)
            elif root is None:
                root = node
            stack.append(node)
            controls += 1
            continue
        if line.startswith("BeginProperty"):
            begin_property += 1
            stack.append({"class": "BeginProperty",
                          "name": line.split()[-1], "props": {},
                          "children": []})
            continue
        if line in ("End", "EndProperty"):
            if stack:
                stack.pop()
            continue
        if not stack:
            continue
        if line.startswith("'"):
            if any(tag in line for tag in
                   ("[unresolved]", "[runtime-only]", "[lost]",
                    "[no-picture]")):
                props_comment += 1
            continue
        m = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$", line)
        if m and stack[-1]["class"] != "BeginProperty":
            stack[-1]["props"][m.group(1)] = m.group(2)
            props_named += 1
    return {"version": version, "root": root, "controls": controls,
            "props_named": props_named, "props_comment": props_comment,
            "begin_property": begin_property,
            "unclosed": len(stack)}


# --- 匯出專案往返解析（v23-C）---------------------------------------
_EXP_FRX_REF_RE = re.compile(
    r'^\s*([A-Za-z_][\w]*)\s*=\s*(?:"([^"]+\.frx)":([0-9A-Fa-f]+)'
    r'|([^\s"]+\.FRX):([0-9A-Fa-f]+))', re.M | re.I)
_EXP_PIC_MAGIC = ((b"BM", "BMP"), (b"\x00\x00\x01\x00", "ICO"),
                  (b"\x00\x00\x02\x00", "CUR"), (b"GIF8", "GIF"),
                  (b"\xff\xd8", "JPEG"), (b"\xd7\xcd\xc6\x9a", "WMF"))


def _exp_pic_magic(payload):
    for magic, name in _EXP_PIC_MAGIC:
        if payload.startswith(magic):
            return name
    if len(payload) >= 4 and struct.unpack_from("<I", payload, 0)[0] \
            in (12, 40, 108, 124):
        return "DIB"
    return None


def parse_exported_project(out_dir):
    """讀回匯出專案（.MAK/.vbp + .FRM/.FRX/.BAS）做往返驗證。
    回 {project_file, target, forms, checks:{名稱:{ok,total}},
    consistency, errors}。檢查：專案清單檔案存在、FRM 區塊閉合、
    FRX 參照可解析（offset/長度/簽名/GUID）、圖片 payload 魔數、
    記錄不重疊、Startup/IconForm 與第一表單一致、VBX/Object/
    Reference 行格式。IDE 實開未測，本函式僅格式往返。"""
    checks = {}

    def chk(name, ok):
        c = checks.setdefault(name, {"ok": 0, "total": 0})
        c["total"] += 1
        if ok:
            c["ok"] += 1
        return ok

    errors = []
    files = sorted(os.listdir(out_dir))
    proj = [f for f in files if f.lower().endswith((".mak", ".vbp"))]
    if not proj:
        return {"project_file": None, "checks": checks,
                "consistency": 0.0, "errors": ["no .MAK/.vbp"]}
    proj_file = proj[0]
    is_vbp = proj_file.lower().endswith(".vbp")
    text = open(os.path.join(out_dir, proj_file), "rb").read() \
        .decode("latin1")
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    form_files = []
    bas_files = []
    vbx_files = []
    objects = []
    references = []
    meta = {}
    for ln in lines:
        if is_vbp:
            m = re.match(r"(Form|MDIForm)=(.+)$", ln)
            if m:
                form_files.append(m.group(2).strip())
                continue
            m = re.match(r"Module=([^;]+);\s*(.+)$", ln)
            if m:
                bas_files.append(m.group(2).strip())
                continue
            if ln.startswith("Object="):
                objects.append(ln[7:])
                continue
            if ln.startswith("Reference="):
                references.append(ln[10:])
                continue
            m = re.match(r"(\w+)=(.*)$", ln)
            if m:
                meta[m.group(1)] = m.group(2).strip().strip('"')
        else:
            m = re.match(r"(\w+)=\"?([^\"]*)\"?$", ln)
            if m and m.group(1) in ("ProjWinSize", "ProjWinShow",
                                    "IconForm", "Title", "ExeName",
                                    "HelpFile", "Name"):
                meta[m.group(1)] = m.group(2)
            elif re.search(r"\.FRM$", ln, re.I):
                form_files.append(ln)
            elif re.search(r"\.BAS$", ln, re.I):
                bas_files.append(ln)
            elif re.search(r"\.VBX$", ln, re.I):
                vbx_files.append(ln)
            else:
                chk("mak_line_known", False)
                errors.append("unknown MAK line: %s" % ln)
    for f in form_files + bas_files:
        chk("project_files_exist",
            os.path.isfile(os.path.join(out_dir, f)))
    # 第二十四輪 E 強化：孤兒 FRM/BAS（目錄有、專案清單無）、
    # 清單重複、BAS 程序平衡（證據：真專案 SCROLL-1/ATT 清單
    # 與檔案一一對應；IDE 實開未測，僅格式層級）
    _listed = {x.lower() for x in form_files + bas_files}
    chk("project_no_dup_files",
        len(form_files + bas_files) == len(_listed))
    for _f in files:
        if _f.lower().endswith((".frm", ".bas")):
            chk("no_orphan_frm_bas", _f.lower() in _listed)
    for _f in bas_files:
        _bp = os.path.join(out_dir, _f)
        if os.path.isfile(_bp):
            _bt = open(_bp, "rb").read().decode("latin1")
            _subs = len(re.findall(
                r"(?mi)^\s*(?:Public\s+|Private\s+)?"
                r"(?:Sub|Function)\s+\w+", _bt))
            _ends = len(re.findall(
                r"(?mi)^\s*End\s+(?:Sub|Function)\s*$", _bt))
            chk("bas_proc_balance", _subs == _ends)
    for o in objects:
        chk("object_line_format", bool(re.match(
            r"\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+;\s*\S+\.OCX$", o, re.I)))
    for r in references:
        chk("reference_line_format", bool(re.match(
            r"\*\\G\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+#.+#.+", r)))
    for v in vbx_files:
        chk("mak_vbx_line_format",
            bool(re.fullmatch(r"[\w .\\:-]+\.VBX", v, re.I)))
    forms = []
    for fname in form_files:
        path = os.path.join(out_dir, fname)
        if not os.path.isfile(path):
            continue
        ftext = open(path, "rb").read().decode("latin1")
        parsed = parse_text_frm(ftext)
        # 第二十四輪 E：VERSION 與目標一致（VB6=5.00；VB2/VB3
        # 真檔 2.00，如 SCROLL-1/ATT；VB2 1.00 亦接受）、
        # VB6 Attribute VB_Name 與根表單名一致
        _vm = re.match(r"VERSION (\d+\.\d+)", ftext)
        chk("frm_version_target", bool(_vm) and (
            _vm.group(1) == "5.00" if is_vbp
            else _vm.group(1) in ("1.00", "2.00")))
        if is_vbp and parsed["root"]:
            _am = re.search(
                r'Attribute VB_Name = "([^"]+)"', ftext)
            chk("frm_attribute_name", bool(_am) and
                _am.group(1) == parsed["root"]["name"])
        chk("frm_blocks_closed", parsed["unclosed"] == 0)
        chk("frm_root_present", parsed["root"] is not None)
        target_vb6 = (parsed["version"] == "5.00")
        root_name = parsed["root"]["name"] if parsed["root"] else None
        refs = []
        spans = {}
        for m in _EXP_FRX_REF_RE.finditer(ftext):
            prop = m.group(1)
            frx_name = m.group(2) or m.group(4)
            offset = int(m.group(3) or m.group(5), 16)
            quoted = m.group(2) is not None
            chk("frx_ref_quoting", quoted == target_vb6)
            frx_path = os.path.join(out_dir, frx_name)
            if not chk("frx_file_exist", os.path.isfile(frx_path)):
                errors.append("%s: missing %s" % (fname, frx_name))
                continue
            data = open(frx_path, "rb").read()
            # 記錄種類依屬性推定（與匯出端對應）
            if prop in ("Picture", "Icon", "DragIcon") or \
                    re.search(r"Picture|Icon|Bitmap", prop):
                kinds = (["vb6-picture-lt", "vb6-stdpicture"]
                         if target_vb6 else ["vb23-picture"])
            elif prop == "Text" and target_vb6:
                kinds = ["vb6-text"]
            elif prop == "List":
                kinds = ["list"]
            elif prop == "ItemData":
                kinds = ["itemdata"]
            else:
                kinds = ["caption-string"]
            rec = None
            for kind in kinds:
                try:
                    rec = parse_frx_record(data, offset, kind)
                    break
                except ValueError:
                    continue
            if not chk("frx_record_parse", rec is not None):
                errors.append("%s %s @%04X unparseable"
                              % (fname, prop, offset))
                continue
            if "payload" in rec:
                chk("frx_payload_magic",
                    _exp_pic_magic(rec["payload"]) is not None)
            spans.setdefault(frx_name, []).append(
                (offset, offset + rec["record_bytes"]))
            refs.append({"prop": prop, "frx": frx_name,
                         "offset": offset, "kind": rec["kind"],
                         "record_bytes": rec["record_bytes"],
                         "payload_bytes": rec["payload_bytes"]})
        for frx_name, ivs in spans.items():
            # 第二十四輪 E：FRX 精確覆蓋（真檔 ADVSETTI/ALLTHETI/
            # SETTIME 記錄自 0 起無空洞恰覆蓋全檔）；重複參照
            # 同一記錄先去重再判空洞/覆蓋
            ivs = sorted(set(ivs))
            for (a0, a1), (b0, _b1) in zip(ivs, ivs[1:]):
                chk("frx_records_no_overlap", a1 <= b0)
                chk("frx_no_gap", a1 == b0)
            size = os.path.getsize(os.path.join(out_dir, frx_name))
            chk("frx_records_within_file", ivs[-1][1] <= size)
            chk("frx_exact_coverage",
                ivs[0][0] == 0 and ivs[-1][1] == size)
        forms.append({"file": fname, "root": root_name,
                      "version": parsed["version"],
                      "controls": parsed["controls"] - 1,
                      "frx_refs": refs})
    if forms:
        first = forms[0]["root"]
        if "Startup" in meta:
            chk("startup_is_first_form", meta["Startup"] == first)
        if "IconForm" in meta:
            chk("iconform_is_first_form", meta["IconForm"] == first)
    total = sum(c["total"] for c in checks.values())
    ok = sum(c["ok"] for c in checks.values())
    return {"project_file": proj_file,
            "target": "VB6" if is_vbp else "VB2/VB3",
            "meta": meta, "vbx_files": vbx_files,
            "objects": objects, "references": references,
            "forms": forms, "checks": checks,
            "consistency": round(ok / total, 4) if total else None,
            "errors": errors[:20]}


def detect_binary_frm(data):
    """散裝二進位表單偵測：回 VB 版本 1/2/3 或 None。
    魔數與 exe 內表單資源相同（VB1 23cc、VB2 ffcc2b、VB3 ffcc2c；
    第 4 byte 0x00/0x80 兩型皆見於真檔，0x80 型為第二十四輪 D
    VB2 官方範例實測）。真散裝 .FRM 已實測：VB1/VB3（第二十三輪 E）
    ＋VB2（第二十四輪 D，KWAJ 解壓官方範例）。"""
    if data[:2] == b"\x23\xcc" and len(data) > 15:
        return 1
    if data[:3] == b"\xff\xcc\x2b" and len(data) > 15 \
            and data[3] in (0x00, 0x80):
        return 2
    if data[:3] == b"\xff\xcc\x2c" and len(data) > 15 \
            and data[3] in (0x00, 0x80):
        return 3
    return None


def convert_binary_frm(data, out_dir, base_name="FORM"):
    """散裝二進位 .FRM（VB1-3）轉文字 .FRM+.FRX+復原報告。
    無名稱清單（VB2/VB3 散裝檔不含 exe 的名稱 RCDATA 時）控制項名
    以生成名明標；無程式碼段（表單 blob 僅設計資料）。"""
    _ms = detect_mscompress(data)
    if _ms is not None:
        # 安裝壓縮散裝檔（.FR_ 等）：先靜態解壓再轉換
        data, _ms_info = decompress_mscompress(data)
    version = detect_binary_frm(data)
    if version is None:
        raise ValueError("不是 VB1-3 二進位表單（魔數不符）")
    os.makedirs(out_dir, exist_ok=True)
    stats = _ExpStats()
    if version == 1:
        parsed = _fp_parse_vb1_form(data)
        form = {"name": parsed.get("name"),
                "caption": parsed.get("caption"),
                "geometry": parsed.get("geometry"),
                "appearance": parsed.get("appearance"),
                "pictures": parsed.get("pictures") or [],
                "controls": parsed.get("controls") or [],
                "rcdata_id": None, "source": "散裝二進位 FRM"}
    else:
        recs, _a, _s, _act, _e = _fp_parse_vb23_record_list(data)
        # 第二十三輪 E：表單名長度欄在 +14（exe 內 0、散裝檔為表單
        # 真名，屬性串流在其後）；舊版固定 data[15:] 使真散裝檔
        # 屬性全失（實測 0/0、控制項全 UnknownClass）。
        _name_len = data[14] if len(data) > 14 else 0
        _form_name = None
        _head_off = 15
        if _name_len and 15 + _name_len <= len(data) and \
                _fp_printable(data[15:15 + _name_len]):
            _form_name = data[15:15 + _name_len].decode("latin1")
            _head_off = 15 + _name_len
        head_cap, head_geom = _fp_parse_form_head(data[_head_off:])
        appearance = _fp_appearance(data[_head_off:_s], "Form")
        link_topic = (appearance.get("props") or {}).get("36")
        controls = []
        for rec in recs:
            if rec["index"] is None:
                continue
            info = _fp_parse_control_stream(rec["stream"], head_geom)
            controls.append({
                "index": rec["index"], "name": rec.get("name"),
                "array_index": rec.get("array_index"),
                "caption": info.get("caption"),
                "class_name": info.get("class_name"),
                "geometry": info.get("geometry"),
                "line_points": info.get("line_points"),
                "menu": info.get("menu"),
                "pictures": _exp_stream_pictures(
                    rec["stream"], info.get("class_name"),
                    info.get("pictures")),
                "appearance": info.get("appearance"),
                "parent_pos": rec.get("parent_pos"),
                "depth": rec.get("depth") or 0,
                "pops_before": rec.get("pops_before") or 0})
        _menus = [c for c in controls if c.get("class_name") == "Menu"]
        _levels, _p = _fp_menu_levels([
            {"has_children": bool((c.get("menu") or {})
                                  .get("has_children")),
             "pops_before": c.get("pops_before") or 0} for c in _menus])
        for c, lv in zip(_menus, _levels):
            c["menu_level"] = lv
        form = {"name": _form_name or (link_topic
                if isinstance(link_topic, str) and link_topic else None),
                "caption": head_cap, "geometry": head_geom,
                "appearance": appearance,
                "pictures": _exp_stream_pictures(
                    data[_head_off:_s], "Form",
                    [_fp_picture_meta(p, with_payload=True)
                     for p in _fp_parse_form_head_pictures(data[_head_off:])]),
                "controls": controls, "rcdata_id": None,
                "code_tail_bytes": max(0, len(data) - _act),
                "source": "散裝二進位 FRM（IDE 存檔，含表單/控制項真名）"
                if _form_name else
                "散裝二進位 FRM（無名稱清單，控制項名生成）"}
    base = _exp_sanitize(form.get("name") or base_name, "Form")
    fname = base + (".frm" if version == 1 else ".FRM")
    text, frx_data = _exp_render_form(version, form, None, stats,
                                      version == 1, fname)
    with open(os.path.join(out_dir, fname), "wb") as fh:
        fh.write(text.replace("\n", "\r\n")
                 .encode("latin1", "replace"))
    frx_file = None
    if frx_data:
        frx_file = os.path.splitext(fname)[0] + \
            (".frx" if version == 1 else ".FRX")
        with open(os.path.join(out_dir, frx_file), "wb") as fh:
            fh.write(frx_data)
    result = stats.as_dict()
    result.update({"vb_version": version, "file": fname,
                   "frx": frx_file, "form": form.get("name"),
                   "source": form["source"]})
    with open(os.path.join(out_dir, "復原報告.md"), "w",
              encoding="utf-8") as fh:
        fh.write("# 復原報告（散裝二進位 FRM 轉文字）\n\n"
                 f"- VB{version} 二進位表單 -> `{fname}`"
                 + (f" + `{frx_file}`" if frx_file else "") + "\n"
                 f"- 來源：{form['source']}\n"
                 f"- 控制項 {result['controls']}"
                 f"（生成名 {result['controls_generated_name']}）\n"
                 f"- 解析屬性 {result['parsed_props']}：真名匯出 "
                 f"{result['exported_named']}、註解保留 "
                 f"{result['exported_comment']}、遺失 "
                 f"{result['lost_props']}\n"
                 + (("- 設計段後另有 %d bytes 模組段（程序/符號，"
                     "本轉換未解碼、未遺失原檔）。\n"
                     % form.get("code_tail_bytes", 0))
                    if form.get("code_tail_bytes") else
                    "- 無程式碼段：表單 blob 僅設計資料。\n")
                 + "- FRX 依目標序列化記錄，IDE 載入未實測。\n")
    return result


# ===========================================================================
# 第二十三輪 D：VBX（NE 自訂控制項）/ OCX・DLL（PE ActiveX）靜態解碼輸入
# 證據：work_v23/d_declare/report.md。樣本只靜態分析不執行。
# VBX：VBGetModelInfo 匯出機器碼型式 -> MODELINFO/MODEL（34B）->
#   pproplist（PROPINFO 16B / 標準屬性負 id）/ peventlist（EVENTINFO 14B）。
#   無 VBGetModelInfo 者（VB1 世代，僅 VBInitCC）以資料段 MODEL 掃描
#   fallback，明標推定。VBX 無獨立方法表：方法以屬性呈現（如
#   MMControl.Command、Graph.DrawMode），不另造方法清單。
# OCX/DLL：PE 匯出/匯入/資源 + MSFT type library（名稱表/型別數/
#   匯入 TLB/GUID 掃描）；VB5/6 OCX 本體 p-code/native 解碼不在範圍，
#   明標。NE DLL：匯出表 + MODEL 掃描（VBX 封裝於 .dll 者）。
# ===========================================================================

_VBX_STD_PROPS = {
    -1: ("Name", "證實"), -2: ("Index", "證實"), -3: ("Tag", "推定"),
    -4: ("BackColor", "推定"), -5: ("ForeColor", "證實"),
    -6: ("Left", "證實（幾何槽）"), -7: ("Top", "推定"),
    -8: ("Width", "推定"), -9: ("Height", "推定"),
    -10: ("Enabled", "證實"), -11: ("Visible", "證實"),
    -13: ("Caption", "證實"), -14: ("FontName", "推定"),
    -15: ("FontBold", "推定"), -16: ("FontItalic", "推定"),
    -17: ("FontStrikethru", "推定"), -18: ("FontUnderline", "推定"),
    -19: ("FontSize", "推定"), -20: ("TabIndex", "證實"),
    -29: ("BorderStyle", "證實"), -32: ("HelpContextID", "推定"),
}
_VBX_STD_EVENTS = {
    -1: "Click", -2: "DblClick", -3: "DragDrop", -4: "DragOver",
    -5: "GotFocus", -6: "KeyDown", -7: "KeyPress", -8: "KeyUp",
    -9: "LostFocus", -10: "MouseDown", -11: "MouseMove", -12: "MouseUp",
}
_VBX_PROP_TYPES = {
    1: "String", 2: "Integer", 3: "Long", 4: "Boolean", 5: "Color",
    6: "Enum", 7: "Single（推定）", 12: "Picture",
}
_VBX_EVENT_PARAM_TYPES = {1: "Integer", 2: "Long", 3: "Single",
                          4: "Double（推定）", 6: "String（推定）"}


def _ne_exports(ne):
    """NE 匯出表：resident/nonresident 名稱 + entry table bundles。
    回 [{ordinal,name,segment,offset,flags}] 與 ordinal0 說明字串。"""
    data = ne.data
    nonres = struct.unpack_from("<I", data, ne.ne_off + 0x2C)[0]
    names = {}
    for base in (ne.ne_off + ne.resname_off, nonres):
        p = base
        while 0 < p < len(data) and data[p]:
            ln = data[p]
            if p + 1 + ln + 2 > len(data):
                break
            names[struct.unpack_from("<H", data, p + 1 + ln)[0]] = \
                data[p + 1:p + 1 + ln].decode("latin1", "replace")
            p += 1 + ln + 2
    ents = {}
    p = ne.ne_off + ne.entry_off
    end = p + ne.entry_len
    ordinal = 1
    while p + 2 <= end and p + 2 <= len(data):
        cnt, typ = data[p], data[p + 1]
        p += 2
        if not cnt:
            break
        if typ == 0:
            ordinal += cnt
            continue
        for _ in range(cnt):
            if typ == 0xFF:  # movable
                if p + 6 > len(data):
                    break
                ents[ordinal] = (data[p + 3],
                                 struct.unpack_from("<H", data, p + 4)[0],
                                 data[p])
                p += 6
            else:  # fixed segment = typ
                if p + 3 > len(data):
                    break
                ents[ordinal] = (typ,
                                 struct.unpack_from("<H", data, p + 1)[0],
                                 data[p])
                p += 3
            ordinal += 1
    out = [{"ordinal": o, "name": names.get(o), "segment": s,
            "offset": off, "flags": fl}
           for o, (s, off, fl) in sorted(ents.items())]
    return out, names.get(0)


def _vbx_cstr(d, off):
    if not off or off >= len(d):
        return None
    e = d.find(b"\x00", off)
    if e < 0 or e - off > 80 or e == off:
        return None
    s = d[off:e]
    if not all(32 <= c < 127 for c in s):
        return None
    return s.decode("latin1")


def _vbx_follow_mov(code, pos):
    for _ in range(16):
        if pos >= len(code):
            return None
        op = code[pos]
        if op == 0xB8 and pos + 2 < len(code):
            return struct.unpack_from("<H", code, pos + 1)[0]
        if op == 0xEB:
            pos += 2 + struct.unpack_from("<b", code, pos + 1)[0]
        elif op == 0xE9:
            pos += 3 + struct.unpack_from("<h", code, pos + 1)[0]
        elif op == 0x90:
            pos += 1
        else:
            return None
    return None


def _vbx_modelinfo_offsets(code):
    """VBGetModelInfo 機器碼 -> [(version門檻, 資料段offset)]。
    型式：cmp [bp+6]/bx,imm16; jae/jb; mov ax,imm（可鏈 cmp 0x200/0x300）
    或單一 mov ax,imm; mov dx,ds。逐版本值模擬分支（靜態）。"""
    cmp_pats = (b"\x81\x7e\x06", b"\x81\xfb")
    starts = [code.find(p) for p in cmp_pats]
    starts = [s for s in starts if 0 <= s <= 40]
    if not starts:
        m = re.search(rb"\xb8(..)\x8c\xda", code[:64], re.S)
        if m:
            return [(0, struct.unpack_from("<H", m.group(1))[0])]
        return []
    out = []
    for ver in (0x100, 0x200, 0x300):
        p = min(starts)
        pos = None
        for _ in range(32):
            if code[p:p + 3] == b"\x81\x7e\x06":
                imm = struct.unpack_from("<H", code, p + 3)[0]
                j = p + 5
            elif code[p:p + 2] == b"\x81\xfb":
                imm = struct.unpack_from("<H", code, p + 2)[0]
                j = p + 4
            elif p < len(code) and code[p] == 0xB8:
                pos = struct.unpack_from("<H", code, p + 1)[0]
                break
            elif p < len(code) and code[p] == 0xEB:
                p += 2 + struct.unpack_from("<b", code, p + 1)[0]
                continue
            elif p < len(code) and code[p] == 0xE9:
                p += 3 + struct.unpack_from("<h", code, p + 1)[0]
                continue
            elif p < len(code) and code[p] == 0x90:
                p += 1
                continue
            else:
                break
            if j < len(code) and code[j] in (0x72, 0x73):
                rel = struct.unpack_from("<b", code, j + 1)[0]
                taken = (ver >= imm) if code[j] == 0x73 else (ver < imm)
                p = j + 2 + rel if taken else j + 2
                continue
            break
        if pos is not None:
            out.append((ver, pos))
    return out


def _vbx_parse_model(d, off):
    """MODEL 34B：usVersion/fl/pctlproc/fsClassStyle/flWndStyle/cbCtlExtra/
    idBmpPalette/cpszDefClsName/cpszDefCtlName/cpszDefParentName/
    pproplist/peventlist/tail。far ptr segment 欄為 NE reloc chain，不用。"""
    if off < 0 or off + 34 > len(d):
        return None
    w = struct.unpack_from("<17H", d, off)
    cls, ctl = _vbx_cstr(d, w[10]), _vbx_cstr(d, w[11])
    if not cls or not ctl:
        return None
    return {"off": off, "version": w[0], "fl": w[1] | (w[2] << 16),
            "ctlproc_off": w[3], "class_style": w[5],
            "wnd_style": w[6] | (w[7] << 16), "cb_extra": w[8],
            "bmp_palette": w[9], "class_name": cls, "control_name": ctl,
            "parent": _vbx_cstr(d, w[12]) if w[12] else None,
            "proplist": w[13], "eventlist": w[14],
            "tail": [w[15], w[16]]}


def _vbx_models_at(d, off):
    m = _vbx_parse_model(d, off)
    if m and m["version"] in (0x100, 0x200, 0x300):
        return [m], "MODEL"
    if 0 <= off and off + 6 <= len(d):
        ver, arr = struct.unpack_from("<HH", d, off)
        if ver in (0x100, 0x200, 0x300) and arr and arr + 4 <= len(d):
            models, p = [], arr
            while p + 4 <= len(d) and len(models) < 64:
                moff = struct.unpack_from("<H", d, p)[0]
                p += 4
                if moff == 0:
                    break
                mm = _vbx_parse_model(d, moff)
                if not mm:
                    break
                models.append(mm)
            if models:
                return models, "MODELINFO"
    return [], None


def _vbx_parse_props(d, off):
    """pproplist：near ptr 陣列 0 結尾；負值=標準屬性 id；正值=PROPINFO
    16B [pszName][type|flags<<8][field4][ibData][default dword]
    [enumListPtr][enumMax]。enum 清單為字串 ptr 陣列（推定格式）。"""
    out = []
    if not off:
        return out
    p, idx = off, 0
    while p + 2 <= len(d) and idx < 512:
        v = struct.unpack_from("<H", d, p)[0]
        p += 2
        if v == 0:
            break
        if v >= 0x8000:
            std = v - 0x10000
            name, tier = _VBX_STD_PROPS.get(std, (None, "未解"))
            out.append({"index": idx, "std_id": std, "name": name,
                        "name_tier": tier})
        else:
            if v + 16 > len(d):
                break
            rw = struct.unpack_from("<8H", d, v)
            e = {"index": idx, "record_off": v,
                 "name": _vbx_cstr(d, rw[0]), "name_tier": "證實",
                 "type_code": rw[1] & 0xFF,
                 "type": _VBX_PROP_TYPES.get(rw[1] & 0xFF,
                                             f"type{rw[1] & 0xFF}"),
                 "flags": rw[1] >> 8, "field4": rw[2], "ib_data": rw[3],
                 "default": rw[4] | (rw[5] << 16),
                 "enum_ptr": rw[6], "enum_max": rw[7]}
            if e["type_code"] == 6 and rw[6]:
                vals = []
                for k in range(min(rw[7] + 1, 64)):
                    if rw[6] + k * 2 + 2 > len(d):
                        break
                    sp = struct.unpack_from("<H", d, rw[6] + k * 2)[0]
                    s = _vbx_cstr(d, sp)
                    if s is None:
                        break
                    vals.append(s)
                if vals:
                    e["enum_values"] = vals
            out.append(e)
        idx += 1
    return out


def _vbx_parse_events(d, off):
    """peventlist：near ptr 陣列 0 結尾；負值=標準事件 id；正值=
    EVENTINFO 14B [pszName][cParams][cbParams][paramTypesPtr]
    [paramNamesPtr][w5][w6]。paramNames 為 "Name As Type, ..." 字串。"""
    out = []
    if not off:
        return out
    p, idx = off, 0
    while p + 2 <= len(d) and idx < 512:
        v = struct.unpack_from("<H", d, p)[0]
        p += 2
        if v == 0:
            break
        if v >= 0x8000:
            std = v - 0x10000
            out.append({"index": idx, "std_id": std,
                        "name": _VBX_STD_EVENTS.get(std),
                        "name_tier": "推定（標準事件表）" if std in
                        _VBX_STD_EVENTS else "未解"})
        else:
            if v + 14 > len(d):
                break
            rw = struct.unpack_from("<7H", d, v)
            e = {"index": idx, "record_off": v,
                 "name": _vbx_cstr(d, rw[0]), "name_tier": "證實",
                 "n_params": rw[1],
                 "param_names": _vbx_cstr(d, rw[4]) if rw[1] else None}
            if rw[1] and rw[3]:
                types = []
                for k in range(min(rw[1], 16)):
                    if rw[3] + k * 2 + 2 > len(d):
                        break
                    tc = struct.unpack_from("<H", d, rw[3] + k * 2)[0]
                    types.append(_VBX_EVENT_PARAM_TYPES.get(
                        tc, f"type{tc}"))
                e["param_types"] = types
            out.append(e)
        idx += 1
    return out


def _vbx_scan_models(d):
    """資料段 MODEL 掃描 fallback（無 VBGetModelInfo 匯出，推定）。"""
    out, seen = [], set()
    for off in range(0, len(d) - 34, 2):
        m = _vbx_parse_model(d, off)
        if not m or m["version"] not in (0x100, 0x200, 0x300):
            continue
        if m["cb_extra"] > 8192 or not m["proplist"]:
            continue
        props = _vbx_parse_props(d, m["proplist"])
        if len(props) < 3 or not any(p.get("name") for p in props):
            continue
        if any("name" in p and p.get("record_off") is not None
               and not p["name"] for p in props):
            continue
        key = (m["class_name"], m["control_name"], m["version"])
        if key in seen:
            continue
        seen.add(key)
        m["props"] = props
        m["events"] = _vbx_parse_events(d, m["eventlist"]) \
            if m["eventlist"] else []
        m["via"] = "scan"
        m["info_kind"] = "MODEL(scan)"
        out.append(m)
    return out


def analyze_vbx_bytes(data, filename=""):
    """VBX / NE DLL 自訂控制項靜態解碼。回 dict（models/exports/證據）。"""
    ne = NEFile(data, filename)
    exports, description = _ne_exports(ne)
    d = b""
    if 1 <= ne.autodata <= len(ne.segments):
        d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    result = {"file": filename, "size": len(data), "format": "NE",
              "is_dll": bool(ne.flags & 0x8000),
              "resident_name": ne.resident_name,
              "description": description,
              "imports": list(ne.imported_modules),
              "exports": exports, "models": [], "evidence": []}
    for e in exports:
        if e["name"] and e["name"].upper() == "VBGETMODELINFO" \
                and 1 <= e["segment"] <= len(ne.segments):
            seg = ne.segments[e["segment"] - 1]
            code = ne.segment_bytes(seg)[e["offset"]:e["offset"] + 96]
            offs = _vbx_modelinfo_offsets(code)
            result["getmodelinfo"] = {"segment": e["segment"],
                                      "offset": e["offset"],
                                      "offsets": offs}
            seen = set()
            for ver, moff in offs:
                if moff in seen:
                    continue
                seen.add(moff)
                models, kind = _vbx_models_at(d, moff)
                for m in models:
                    m["via"] = f"VBGetModelInfo(>={ver:#x})"
                    m["info_kind"] = kind
                    m["props"] = _vbx_parse_props(d, m["proplist"])
                    m["events"] = _vbx_parse_events(d, m["eventlist"])
                    result["models"].append(m)
            if result["models"]:
                result["evidence"].append(
                    "VBGetModelInfo 匯出機器碼型式 -> MODELINFO/MODEL"
                    "（證實）")
    if not result["models"] and d:
        result["models"] = _vbx_scan_models(d)
        if result["models"]:
            result["evidence"].append(
                "無 VBGetModelInfo 匯出（VB1 世代僅 VBInitCC）："
                "資料段 MODEL 掃描（推定）")
    result["unresolved"] = [
        "標準屬性 id -12/-21/-22/-23/-25/-26/-39/-41/-42/-43 名稱未解"
        "（只報 std id）",
        "PROPINFO field4/flags 位元語意未全解（原值保留）",
        "VBX 無獨立方法表：方法以屬性呈現，不另列方法清單",
    ]
    return result


def render_vbx(result):
    lines = [f"檔案：{result['file']}（{result['size']} B）NE"
             f"{' DLL' if result['is_dll'] else ''} "
             f"resident={result['resident_name']}"]
    if result.get("description"):
        lines.append(f"說明：{result['description']}")
    if result["imports"]:
        lines.append("imports：" + ", ".join(result["imports"]))
    named = [e for e in result["exports"] if e["name"]]
    if named:
        lines.append("匯出：" + ", ".join(
            f"{e['name']}@{e['ordinal']}" for e in named))
    for ev in result["evidence"]:
        lines.append("證據：" + ev)
    if not result["models"]:
        lines.append("未找到 MODEL（非 VBX 自訂控制項或格式未解）")
    for m in result["models"]:
        lines.append(
            f"控制項 {m['control_name']}（class {m['class_name']}"
            f"{' parent ' + m['parent'] if m['parent'] else ''}，"
            f"MODEL v{m['version']:#x}，{m['info_kind']} via {m['via']}，"
            f"cbCtlExtra={m['cb_extra']}，bmpPalette={m['bmp_palette']}）")
        lines.append(f"  屬性 {len(m['props'])}：")
        for p in m["props"]:
            if "std_id" in p:
                lines.append(f"    [{p['index']}] std{p['std_id']} "
                             f"{p['name'] or '（名稱未解）'}"
                             f"（{p['name_tier']}）")
            else:
                extra = ""
                if p.get("enum_values"):
                    extra = " enum=" + "/".join(p["enum_values"])
                lines.append(f"    [{p['index']}] {p['name']} As "
                             f"{p['type']}（default={p['default']}，"
                             f"ibData={p['ib_data']}，flags={p['flags']:#x}"
                             f"{extra}）")
        lines.append(f"  事件 {len(m['events'])}：")
        for e in m["events"]:
            if "std_id" in e:
                lines.append(f"    [{e['index']}] std{e['std_id']} "
                             f"{e['name'] or '（名稱未解）'}"
                             f"（{e['name_tier']}）")
            else:
                params = e.get("param_names") or ""
                lines.append(f"    [{e['index']}] {e['name']}({params})")
    for u in result.get("unresolved") or []:
        lines.append("未解：" + u)
    return "\n".join(lines)


# --- PE DLL/OCX（ActiveX）進階報告 ---

def _pe_parse(data):
    """PE 表頭/區段/import/export/資源目錄（靜態）。回 dict 或 None。"""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    off = struct.unpack_from("<I", data, 0x3C)[0]
    if off + 24 > len(data) or data[off:off + 4] != b"PE\x00\x00":
        return None
    machine, nsec = struct.unpack_from("<HH", data, off + 4)
    characteristics = struct.unpack_from("<H", data, off + 22)[0]
    opt_size = struct.unpack_from("<H", data, off + 20)[0]
    opt = off + 24
    magic = struct.unpack_from("<H", data, opt)[0] if opt + 2 <= len(data) \
        else 0
    is64 = magic == 0x20B
    dd_base = opt + (112 if is64 else 96)
    sections = []
    sec_off = opt + opt_size
    for i in range(nsec):
        p = sec_off + i * 40
        if p + 40 > len(data):
            break
        name = data[p:p + 8].split(b"\x00")[0].decode("latin1", "replace")
        vsize, vaddr, raw_size, raw_ptr = struct.unpack_from(
            "<IIII", data, p + 8)
        sections.append({"name": name, "vaddr": vaddr, "vsize": vsize,
                         "raw_size": raw_size, "raw_ptr": raw_ptr})

    def rva_to_off(rva):
        for s in sections:
            if s["vaddr"] <= rva < s["vaddr"] + max(s["vsize"],
                                                    s["raw_size"]):
                return s["raw_ptr"] + (rva - s["vaddr"])
        return None

    def cstr_at(rva):
        p = rva_to_off(rva)
        if p is None:
            return None
        end = data.find(b"\x00", p)
        if end <= p or end - p > 512:
            return None
        return data[p:end].decode("latin1", "replace")

    dirs = []
    for i in range(16):
        if dd_base + i * 8 + 8 <= len(data):
            dirs.append(struct.unpack_from("<II", data, dd_base + i * 8))
        else:
            dirs.append((0, 0))
    imports = []
    p = rva_to_off(dirs[1][0]) if dirs[1][0] else None
    guard = 0
    while p is not None and p + 20 <= len(data) and guard < 256:
        guard += 1
        fields = struct.unpack_from("<IIIII", data, p)
        if not any(fields):
            break
        nm = cstr_at(fields[3])
        if nm:
            imports.append(nm)
        p += 20
    exports = []
    exp_name = None
    p = rva_to_off(dirs[0][0]) if dirs[0][0] else None
    if p is not None and p + 40 <= len(data):
        (_c, _t, _maj, _min, name_rva, base, nfunc, nname,
         _addr_func, addr_names, addr_ord) = struct.unpack_from(
            "<IIHHIIIIIII", data, p)
        exp_name = cstr_at(name_rva)
        names_p = rva_to_off(addr_names)
        ord_p = rva_to_off(addr_ord)
        if names_p is not None and ord_p is not None:
            for i in range(min(nname, 4096)):
                if names_p + i * 4 + 4 > len(data) or \
                        ord_p + i * 2 + 2 > len(data):
                    break
                nrva = struct.unpack_from("<I", data, names_p + i * 4)[0]
                ordi = struct.unpack_from("<H", data, ord_p + i * 2)[0]
                exports.append({"name": cstr_at(nrva),
                                "ordinal": base + ordi})
    resources = []

    def walk_res(rva, depth, path):
        p = rva_to_off(rva)
        if p is None or p + 16 > len(data) or depth > 3:
            return
        _c, _t, _maj, _min, _named, count = struct.unpack_from(
            "<IIHHHH", data, p)
        for i in range(min(count, 512)):
            ep = p + 16 + i * 8
            if ep + 8 > len(data):
                break
            name_id, target = struct.unpack_from("<II", data, ep)
            label = name_id & 0x7FFFFFFF
            if name_id & 0x80000000:
                sp = rva_to_off(dirs[2][0] + label)
                if sp is not None and sp + 2 <= len(data):
                    ln = struct.unpack_from("<H", data, sp)[0]
                    label = data[sp + 2:sp + 2 + ln * 2].decode(
                        "utf-16-le", "replace")
            if target & 0x80000000:
                walk_res(dirs[2][0] + (target & 0x7FFFFFFF), depth + 1,
                         path + [label])
            else:
                dp = rva_to_off(dirs[2][0] + target)
                if dp is not None and dp + 16 <= len(data):
                    drva, dsize = struct.unpack_from("<II", data, dp)
                    resources.append({"path": path + [label],
                                      "rva": drva, "size": dsize,
                                      "file_off": rva_to_off(drva)})
    if dirs[2][0]:
        walk_res(dirs[2][0], 0, [])
    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": sections, "imports": imports,
            "exports": exports, "export_name": exp_name,
            "resources": resources, "dirs": dirs}


def _parse_typelib_msft(tl):
    """MSFT type library：header/typeinfo 數/名稱表/字串表/匯入 TLB。
    成員（func/var）記錄深層解析未實作，明標未解。"""
    if len(tl) < 0x54 or tl[:4] != b"MSFT":
        return None
    hdr = [struct.unpack_from("<I", tl, i * 4)[0] for i in range(21)]
    nr = hdr[8]
    if nr > 100000:
        return None
    dir_off = 0x54 + nr * 4
    segs = []
    for s in range(15):
        if dir_off + s * 16 + 16 > len(tl):
            segs.append((0xFFFFFFFF, 0))
            continue
        off, length = struct.unpack_from("<II", tl, dir_off + s * 16)
        segs.append((off, length))
    names = []
    # seg7 名稱表：8B ff 前綴 + [len][flags][hash][name pad4][dword][dword]
    if segs[7][0] != 0xFFFFFFFF:
        p = segs[7][0] + 8
        end = min(segs[7][0] + segs[7][1], len(tl))
        while p + 4 <= end and len(names) < 20000:
            ln = tl[p]
            if ln == 0 or p + 4 + ln > end:
                break
            name = tl[p + 4:p + 4 + ln].decode("latin1", "replace")
            if not all(32 <= ord(c) < 127 for c in name):
                break
            names.append({"name": name, "flags": tl[p + 1],
                          "is_typeinfo": tl[p + 1] == 0x38})
            p += 4 + ((ln + 3) & ~3) + 8
    strings = []
    if segs[8][0] != 0xFFFFFFFF:
        p = segs[8][0]
        end = min(segs[8][0] + segs[8][1], len(tl))
        while p + 2 <= end and len(strings) < 20000:
            ln = struct.unpack_from("<H", tl, p)[0]
            if ln == 0 or ln > 4096 or p + 2 + ln > end:
                break
            raw_s = tl[p + 2:p + 2 + ln]
            if not all(32 <= c < 127 for c in raw_s):
                break
            strings.append(raw_s.decode("latin1"))
            p += 2 + ((ln + 3) & ~3)
    import_files = []
    if segs[2][0] != 0xFFFFFFFF:
        chunk = tl[segs[2][0]:segs[2][0] + segs[2][1]]
        for m in re.finditer(rb"[ -~]{4,}\.(?:TLB|OLB|OCX|DLL)",
                             chunk, re.I):
            import_files.append(m.group().decode("latin1"))
    return {"lcid": hdr[3], "version_word": hdr[5],
            "typeinfo_count": nr, "name_count_header": hdr[12],
            "names": names, "strings": strings,
            "import_files": import_files,
            "segments": [{"off": o, "length": l} for o, l in segs]}


def analyze_pe_dll_bytes(data, filename=""):
    """PE DLL/OCX 靜態進階報告：匯出/匯入/資源/type library/ActiveX
    註冊匯出/VB runtime 判定。VB5/6 本體解碼不在範圍，明標。"""
    pe = _pe_parse(data)
    if pe is None:
        return None
    ext = os.path.splitext(filename)[1].lower()
    upper_imports = [s.upper() for s in pe["imports"]]
    vb_version = None
    for dll, ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5),
                     ("VB40032.DLL", 4)):
        if dll in upper_imports:
            vb_version = ver
            break
    export_names = [e["name"] for e in pe["exports"] if e["name"]]
    activex = [n for n in ("DllRegisterServer", "DllUnregisterServer",
                           "DllGetClassObject", "DllCanUnloadNow",
                           "DllInstall") if n in export_names]
    typelib = None
    typelib_source = None
    # 資源中找 MSFT（TYPELIB 資源型別名或內容魔數）
    for r in pe["resources"]:
        if r["file_off"] is not None and \
                data[r["file_off"]:r["file_off"] + 4] == b"MSFT":
            typelib = _parse_typelib_msft(
                data[r["file_off"]:r["file_off"] + r["size"]])
            typelib_source = f"資源 {r['path']}"
            break
    if typelib is None:
        idx = data.find(b"MSFT")
        if idx >= 0:
            typelib = _parse_typelib_msft(data[idx:])
            typelib_source = "檔案內 MSFT 魔數掃描（推定）"
    return {"file": filename, "size": len(data), "format": "PE",
            "is_dll": pe["is_dll"], "is64": pe["is64"],
            "is_ocx": ext == ".ocx", "vb_version": vb_version,
            "sections": [s["name"] for s in pe["sections"]],
            "imports": pe["imports"], "exports": pe["exports"],
            "export_name": pe["export_name"],
            "activex_exports": activex,
            "resources": [{"path": r["path"], "size": r["size"]}
                          for r in pe["resources"]],
            "typelib": typelib, "typelib_source": typelib_source,
            "unresolved": [
                "VB5/6 OCX/DLL 本體（p-code/native）解碼不在本解碼器"
                "範圍（VB1-3 NE 為主），僅靜態辨識與 type library 名稱層",
                "type library 成員（func/var）記錄與類別歸屬深層解析"
                "未實作：名稱表全列、歸屬未解",
            ]}


def render_pe_dll(result):
    lines = [f"檔案：{result['file']}（{result['size']} B）PE"
             f"{'64' if result['is64'] else '32'}"
             f"{' DLL' if result['is_dll'] else ''}"
             f"{' OCX' if result['is_ocx'] else ''}"]
    if result["vb_version"]:
        lines.append(f"VB 版本：VB{result['vb_version']}"
                     "（runtime import 證實；本體解碼不在範圍）")
    lines.append("區段：" + ", ".join(result["sections"]))
    if result["imports"]:
        lines.append("imports：" + ", ".join(result["imports"][:30]))
    if result["exports"]:
        lines.append(f"匯出 {len(result['exports'])}："
                     + ", ".join(f"{e['name']}@{e['ordinal']}"
                                 for e in result["exports"][:40]
                                 if e["name"]))
    if result["activex_exports"]:
        lines.append("ActiveX 註冊匯出：" + ", ".join(
            result["activex_exports"]))
    if result["resources"]:
        lines.append(f"資源 {len(result['resources'])} 項："
                     + ", ".join(f"{r['path']}({r['size']}B)"
                                 for r in result["resources"][:20]))
    tl = result.get("typelib")
    if tl:
        lines.append(f"Type library（{result['typelib_source']}）："
                     f"typeinfo {tl['typeinfo_count']}、名稱表 "
                     f"{len(tl['names'])}（表頭計數 "
                     f"{tl['name_count_header']}）、字串 {len(tl['strings'])}"
                     f"、lcid={tl['lcid']:#x}")
        if tl["import_files"]:
            lines.append("  匯入 TLB：" + ", ".join(tl["import_files"]))
        type_names = [n["name"] for n in tl["names"] if n["is_typeinfo"]]
        if type_names:
            lines.append("  型別名（flags=0x38，推定）：" + ", ".join(
                type_names[:60]))
        lines.append("  名稱表：" + ", ".join(
            n["name"] for n in tl["names"][:80]))
        if tl["strings"]:
            lines.append("  字串表（前 20）：" + " | ".join(
                tl["strings"][:20]))
    else:
        lines.append("Type library：未找到 MSFT（無或格式未解）")
    for u in result.get("unresolved") or []:
        lines.append("未解：" + u)
    return "\n".join(lines)


# ===========================================================================
# 第二十三輪 A：UPX 靜態解包（PE）＋常見 packer 偵測擴充。
# 只學公開功能面（競品宣稱 UPX 自動解包），不拆競品核心、不執行樣本。
# 格式證據：本機 UPX 4.2.2 封裝自寫 PE32/PE32+ 實測（PackHeader 佈局、
# NRV2B/2D/2E、LZMA props、filter、尾部原表頭塊與 import/reloc 緊湊塊，
# Adler-32 雙重驗證）＋公開格式文件對照（fileformats.org UPX 頁）。
# 注意：l_info/p_info/b_info 是 UPX 的 ELF/DOS 佈局；Windows PE 用
# 32-byte PackHeader（UPX! 魔數後），PE 解包不走 l_info/p_info。
# ELF 的 l_info/p_info 僅在 --scan 解析報告，不解包 ELF。
# ===========================================================================

_UPX_METHODS = {2: ("NRV2B", 32), 3: ("NRV2B", 8), 4: ("NRV2B", 16),
                5: ("NRV2D", 32), 6: ("NRV2D", 8), 7: ("NRV2D", 16),
                8: ("NRV2E", 32), 9: ("NRV2E", 8), 10: ("NRV2E", 16),
                14: ("LZMA", None)}
_UPX_PE_FORMATS = {9: "win32/pe", 21: "wince/arm", 36: "win64/pe",
                   43: "win64/arm64"}


class _NrvReader:
    """NRV 位元流：控制位元以 8/16/32-bit LE 字組、MSB 先讀，
    literal/offset 位元組與位元字組交錯在同一串流（依序消費）。"""
    __slots__ = ("data", "pos", "bits", "bb", "bc")

    def __init__(self, data, bits):
        self.data = data
        self.pos = 0
        self.bits = bits
        self.bb = 0
        self.bc = 0

    def byte(self):
        if self.pos >= len(self.data):
            raise ValueError("NRV 串流截斷（讀 byte）")
        v = self.data[self.pos]
        self.pos += 1
        return v

    def bit(self):
        if self.bc == 0:
            n = self.bits // 8
            chunk = self.data[self.pos:self.pos + n]
            if len(chunk) < n:
                chunk = chunk + b"\x00" * (n - len(chunk))
            self.bb = int.from_bytes(chunk, "little")
            self.pos += n
            self.bc = self.bits
        v = (self.bb >> (self.bits - 1)) & 1
        self.bb = (self.bb << 1) & ((1 << self.bits) - 1)
        self.bc -= 1
        return v


def _nrv_decompress(data, method, u_len):
    """NRV2B/2D/2E 解壓（純標準庫）。method 為 UPX method 編號 2-10。
    回 bytes（長度 u_len）；串流異常 raise ValueError。"""
    name, bits = _UPX_METHODS[method]
    r = _NrvReader(data, bits)
    bit = r.bit
    byte = r.byte
    out = bytearray()
    out_len = 0
    last_off = 1
    while out_len < u_len:
        while bit():
            out.append(byte())
            out_len += 1
            if out_len >= u_len:
                break
        if out_len >= u_len:
            break
        off = 2 + bit()
        while not bit():
            if name == "NRV2B":
                off = 2 * off + bit()
            else:
                off = 2 * (off - 1) + bit()
                off = 2 * off + bit()
            if off > 0x1000000:
                raise ValueError("NRV offset 異常過大")
        if off == 2:
            off = last_off
            length = bit() if name != "NRV2B" else None
        else:
            off = (off - 3) * 0x100 + byte()
            if off == 0xFFFFFFFF:
                break  # 結束標記
            if name == "NRV2B":
                off += 1
                last_off = off
            else:
                length = (off ^ 1) & 1
                off = (off >> 1) + 1
                last_off = off
        if name == "NRV2E":
            if length:
                length = 1 + bit()
            elif bit():
                length = 3 + bit()
            else:
                length = 2 + bit()
                while not bit():
                    length = 2 * length + bit()
                length += 3
        else:
            if name == "NRV2B":
                length = bit()
            length = 2 * length + bit()
            if length == 0:
                length = 2 + bit()
                while not bit():
                    length = 2 * length + bit()
                length += 2
        if off > (0xD00 if name == "NRV2B" else 0x500):
            length += 1
        length += 1
        if off < 1 or off > out_len:
            raise ValueError(f"NRV match offset {off} 超出已輸出 {out_len}")
        if out_len + length > u_len:
            length = u_len - out_len
        if off >= length:
            start = out_len - off
            out += out[start:start + length]
        elif off == 1:
            out += bytes((out[-1],)) * length
        else:
            pat = bytes(out[out_len - off:])
            out += (pat * (length // off + 1))[:length]
        out_len += length
    if len(out) != u_len:
        raise ValueError(f"NRV 解壓長度 {len(out)} != 預期 {u_len}")
    return bytes(out)


def _upx_lzma_decompress(data, u_len):
    """UPX LZMA（method 14）：前 2 bytes 為 props，其後 raw LZMA1。"""
    if len(data) < 3:
        raise ValueError("LZMA 串流太短")
    try:
        import lzma
    except Exception as exc:
        raise ValueError(f"本機 Python 無 lzma 模組，無法解 UPX LZMA：{exc}")
    pb = data[0] & 7
    lc = data[1] & 0x0F
    lp = data[1] >> 4
    if lc + lp > 4 or pb > 4:
        raise ValueError(f"LZMA props 異常 lc={lc} lp={lp} pb={pb}")
    filt = [{"id": lzma.FILTER_LZMA1, "dict_size": 1 << 26,
             "lc": lc, "lp": lp, "pb": pb}]
    dec = lzma.LZMADecompressor(format=lzma.FORMAT_RAW, filters=filt)
    out = dec.decompress(data[2:], u_len)
    if len(out) != u_len:
        raise ValueError(f"LZMA 解壓長度 {len(out)} != 預期 {u_len}")
    return out


def _upx_decompress(data, method, u_len):
    if method == 14:
        return _upx_lzma_decompress(data, u_len)
    if method in _UPX_METHODS:
        return _nrv_decompress(data, method, u_len)
    raise ValueError(f"UPX method {method} 未支援（僅 NRV2B/2D/2E、LZMA）")


def _parse_upx_pack_header(data, off):
    """解析 offset 處 32-byte PackHeader；不合格式回 None。
    版面（實測 UPX 4.2.2 + 公開文件）：magic UPX!、version、format、
    method、level、u_adler、c_adler、u_len、c_len、u_file_size、
    filter、filter_cto、n_mru、header checksum（bytes4..30 和 %251）。"""
    if off < 0 or off + 32 > len(data) or data[off:off + 4] != b"UPX!":
        return None
    version, fmt, method, level = data[off + 4:off + 8]
    if not (10 <= version <= 14) or method not in _UPX_METHODS:
        return None
    if (level & 0x0F) > 10:
        return None
    u_adler, c_adler, u_len, c_len, u_file_size = struct.unpack_from(
        "<IIIII", data, off + 8)
    filt, cto, n_mru, hchk = data[off + 28:off + 32]
    if sum(data[off + 4:off + 31]) % 251 != hchk:
        return None
    if u_len == 0 or u_len > 512 * 1024 * 1024 or c_len == 0:
        return None
    if off + 32 + c_len > len(data):
        return None
    # 版本字串（PackHeader 前的 "4.22\0" 之類，僅供報告）
    ver_str = ""
    p = off - 1
    if p >= 0 and data[p] == 0:
        q = p - 1
        while q >= 0 and 0x20 <= data[q] < 0x7F and p - q <= 12:
            q -= 1
        cand = data[q + 1:p].decode("latin1", "replace")
        if cand and cand[0].isdigit() and "." in cand:
            ver_str = cand
    return {"offset": off, "version": version, "format": fmt,
            "format_name": _UPX_PE_FORMATS.get(fmt, f"format{fmt}"),
            "method": method, "method_name": _UPX_METHODS[method][0],
            "level": level & 0x0F, "u_adler": u_adler, "c_adler": c_adler,
            "u_len": u_len, "c_len": c_len, "u_file_size": u_file_size,
            "filter": filt, "filter_cto": cto, "n_mru": n_mru,
            "upx_version_str": ver_str,
            "c_adler_ok": zlib.adler32(
                data[off + 32:off + 32 + c_len]) == c_adler}


def find_upx_pack_header(data):
    """找可信 PackHeader：全檔搜 UPX!，以 header checksum＋
    壓縮資料 Adler-32 驗證（改名區段/魔數被改者不在此列）。
    回 dict 或 None；c_adler 不合者僅在無全合者時回傳（標記）。"""
    best = None
    start = 0
    while True:
        j = data.find(b"UPX!", start)
        if j < 0:
            break
        ph = _parse_upx_pack_header(data, j)
        if ph is not None:
            if ph["c_adler_ok"]:
                return ph
            if best is None:
                best = ph
        start = j + 1
    return best


def _upx_pe_info(data):
    """PE 表頭/區段/資料目錄（靜態）。非 PE 回 None。"""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if pe + 24 > len(data) or data[pe:pe + 4] != b"PE\x00\x00":
        return None
    machine, nsec = struct.unpack_from("<HH", data, pe + 4)
    opt_size = struct.unpack_from("<H", data, pe + 20)[0]
    char = struct.unpack_from("<H", data, pe + 22)[0]
    opt = pe + 24
    if opt + opt_size > len(data) or nsec > 96:
        return None
    magic = struct.unpack_from("<H", data, opt)[0]
    is64 = magic == 0x20B
    if magic not in (0x10B, 0x20B):
        return None
    dd_base = opt + (112 if is64 else 96)
    ndirs = 0
    if dd_base - 4 >= opt:
        ndirs = struct.unpack_from("<I", data, dd_base - 4)[0]
    dirs = []
    for i in range(16):
        if i < ndirs and dd_base + i * 8 + 8 <= opt + opt_size:
            dirs.append(struct.unpack_from("<II", data, dd_base + i * 8))
        else:
            dirs.append((0, 0))
    sections = []
    for i in range(nsec):
        p = opt + opt_size + i * 40
        if p + 40 > len(data):
            break
        name = data[p:p + 8].split(b"\x00")[0].decode("latin1", "replace")
        vsize, vaddr, raw_size, raw_ptr = struct.unpack_from(
            "<IIII", data, p + 8)
        sections.append({"name": name, "vsize": vsize, "vaddr": vaddr,
                         "raw_size": raw_size, "raw_ptr": raw_ptr,
                         "char": struct.unpack_from("<I", data, p + 36)[0],
                         "hdr_off": p})
    return {"pe_off": pe, "machine": machine, "nsec": nsec,
            "opt_off": opt, "opt_size": opt_size, "char": char,
            "is64": is64, "is_dll": bool(char & 0x2000),
            "entry": struct.unpack_from("<I", data, opt + 16)[0],
            "size_of_code": struct.unpack_from("<I", data, opt + 4)[0],
            "base_of_code": struct.unpack_from("<I", data, opt + 20)[0],
            "image_base": struct.unpack_from(
                "<Q" if is64 else "<I", data,
                opt + (24 if is64 else 28))[0],
            "size_of_image": struct.unpack_from("<I", data, opt + 56)[0],
            "dirs": dirs, "sections": sections}


def _upx_rva_to_off(sections, rva):
    for s in sections:
        if s["raw_size"] and s["vaddr"] <= rva < s["vaddr"] + max(
                s["vsize"], s["raw_size"]):
            return s["raw_ptr"] + (rva - s["vaddr"])
    return None


def _upx_undo_filter(img, filt, cto, code_off, code_size):
    """還原 UPX call-trick filter（x86）。img 為 bytearray（解壓輸出，
    座標以第一區段 RVA 為 0）。回還原處數；不支援 filter raise。"""
    if filt == 0 or code_size < 6:
        return 0
    end = min(len(img), code_off + code_size)
    if code_off < 0 or code_off >= end:
        return 0
    count = 0
    if filt in (0x24, 0x25, 0x26, 0x36, 0x46, 0x49):
        if code_size > 16 * 1024 * 1024:
            return 0  # packer 對過大 code 不套 filter（公開文件）
        ops = {0x24: (0xE8,), 0x25: (0xE9,)}.get(filt, (0xE8, 0xE9))
        i = code_off
        while i < end - 4:
            op_len = 0
            if img[i] in ops:
                op_len = 1
            elif filt == 0x49 and img[i] == 0x0F and \
                    0x80 <= img[i + 1] <= 0x8F and i + 6 <= end:
                op_len = 2
            if op_len and i + op_len + 4 <= end:
                p = i + op_len
                val = struct.unpack_from(">I", img, p)[0]
                if (val >> 24) == cto:
                    disp = (val - (cto << 24) - p) & 0xFFFFFFFF
                    struct.pack_into("<I", img, p, disp)
                    count += 1
                    i = p + 4
                    continue
            i += 1
        return count
    if 0x11 <= filt <= 0x19:  # CT32
        ops = (0xE8,) if filt in (0x11, 0x14, 0x17) else \
            (0xE9,) if filt in (0x12, 0x15, 0x18) else (0xE8, 0xE9)
        i = code_off
        while i < end - 4:
            if img[i] in ops:
                p = i + 1
                if filt <= 0x13:
                    val = struct.unpack_from("<I", img, p)[0]
                else:
                    val = struct.unpack_from(">I", img, p)[0]
                struct.pack_into("<I", img, p, (val - p) & 0xFFFFFFFF)
                count += 1
                i = p + 4
            else:
                i += 1
        return count
    raise ValueError(f"UPX filter 0x{filt:02x} 未支援還原"
                     "（ARM/ARM64/CTOJR 等；x86 CTO/CT32 已支援）")


def _upx_cstr(data, off, limit=512):
    if off is None or off < 0 or off >= len(data):
        return None
    end = data.find(b"\x00", off, min(len(data), off + limit))
    if end < 0:
        return None
    return data[off:end].decode("latin1", "replace")


def unpack_upx_pe(data):
    """UPX PE 靜態解包：回 (解包後 PE bytes, info dict)。
    原檔不動、不執行。失敗 raise ValueError（訊息明示卡點）。
    重建：原表頭/節表、filter 還原、import 名稱/IAT/descriptor、
    reloc 表與 fixup 值、export 表、保留資源回拷與資源目錄、
    overlay 保留；checksum 與 IAT/bound-import 目錄清零（同 upx -d）。"""
    packed = _upx_pe_info(data)
    if packed is None:
        raise ValueError("不是 PE 檔（UPX PE 解包僅支援 PE32/PE32+）")
    ph = find_upx_pack_header(data)
    if ph is None:
        raise ValueError("找不到可信 UPX PackHeader（魔數/checksum 不合，"
                         "可能被改名/竄改或非 UPX 封裝）")
    if not ph["c_adler_ok"]:
        raise ValueError("PackHeader 壓縮資料 Adler-32 不合，拒絕解包")
    if ph["format"] not in _UPX_PE_FORMATS:
        raise ValueError(f"UPX format {ph['format']} 非 Windows PE，"
                         "本解包器不支援")
    comp = data[ph["offset"] + 32:ph["offset"] + 32 + ph["c_len"]]
    out = _upx_decompress(comp, ph["method"], ph["u_len"])
    if zlib.adler32(out) != ph["u_adler"]:
        raise ValueError("解壓輸出 Adler-32 與 PackHeader 不合")
    img = bytearray(out)
    warnings = []
    # 尾部：最後 4 bytes = 原 PE 表頭塊在輸出中的 offset
    if len(img) < 4:
        raise ValueError("解壓輸出太短")
    tail_off = struct.unpack_from("<I", img, len(img) - 4)[0]
    if tail_off + 24 > len(img) or img[tail_off:tail_off + 4] != b"PE\x00\x00":
        raise ValueError("尾部原 PE 表頭塊定位失敗")
    blk = bytes(img[tail_off:])
    o_nsec = struct.unpack_from("<H", blk, 6)[0]
    o_opt_size = struct.unpack_from("<H", blk, 20)[0]
    if o_nsec == 0 or o_nsec > 96:
        raise ValueError(f"原區段數異常 {o_nsec}")
    hdr_len = 24 + o_opt_size
    sec_end = hdr_len + o_nsec * 40
    if sec_end > len(blk):
        raise ValueError("原表頭塊截斷")
    orig_hdr = bytearray(blk[:hdr_len])
    orig_secs_raw = blk[hdr_len:sec_end]
    extra = blk[sec_end:-4]
    # header v14：extra 尾 8 bytes 為 flags/gap（公開文件；本機無樣本）
    v14_flags = None
    if ph["version"] >= 14 and len(extra) >= 8:
        v14_flags = extra[-8]
        extra = extra[:-8]
        warnings.append("PackHeader v14 flags/gap 依公開文件解析，未實測")
    # 原表頭欄位（以 blk 為準，座標轉 img 座標系）
    o_magic = struct.unpack_from("<H", blk, 24)[0]
    o_is64 = o_magic == 0x20B
    o_dd = 24 + (112 if o_is64 else 96)
    o_ndirs = struct.unpack_from("<I", blk, o_dd - 4)[0] \
        if o_dd - 4 + 4 <= hdr_len else 0
    o_dirs = []
    for i in range(16):
        if i < o_ndirs and o_dd + i * 8 + 8 <= hdr_len:
            o_dirs.append(struct.unpack_from("<II", blk, o_dd + i * 8))
        else:
            o_dirs.append((0, 0))
    o_image_base = struct.unpack_from(
        "<Q" if o_is64 else "<I", blk, 24 + (24 if o_is64 else 28))[0]
    o_base_code = struct.unpack_from("<I", blk, 24 + 20)[0]
    o_size_code = struct.unpack_from("<I", blk, 24 + 4)[0]
    o_sections = []
    for i in range(o_nsec):
        p = hdr_len + i * 40
        name = blk[p:p + 8].split(b"\x00")[0].decode("latin1", "replace")
        vsize, vaddr, raw_size, raw_ptr = struct.unpack_from(
            "<IIII", blk, p + 8)
        o_sections.append({"name": name, "vsize": vsize, "vaddr": vaddr,
                           "raw_size": raw_size, "raw_ptr": raw_ptr})
    first_rva = o_sections[0]["vaddr"]
    ptr_size = 8 if o_is64 else 4
    top_bit = 1 << (63 if o_is64 else 31)

    def img_off(rva):
        return rva - first_rva

    def img_ok(off, size=1):
        return 0 <= off and off + size <= len(img)

    # extra 條件式佈局（實測）：[import 8][reloc 5][icon 2] 的子集，
    # 總長 0/2/5/7/8/10/13/15 唯一對應組合（reloc 目錄恰 8 bytes
    # 的特殊情形無 reloc 塊，見下）。
    imp_off = imp_aux = reloc_off = None
    reloc_flag = 0
    icon_count = 0
    layout = {0: (), 2: ("icon",), 5: ("reloc",), 7: ("reloc", "icon"),
              8: ("imp",), 10: ("imp", "icon"), 13: ("imp", "reloc"),
              15: ("imp", "reloc", "icon")}.get(len(extra))
    if layout is None:
        raise ValueError(f"尾部 extra 塊長度 {len(extra)} 無法對應已知佈局")
    pos = 0
    for part in layout:
        if part == "imp":
            imp_off, imp_aux = struct.unpack_from("<II", extra, pos)
            pos += 8
        elif part == "reloc":
            reloc_off = struct.unpack_from("<I", extra, pos)[0]
            reloc_flag = extra[pos + 4]
            pos += 5
        else:
            icon_count = struct.unpack_from("<H", extra, pos)[0]
            pos += 2

    # 1) filter 還原（code 區：base_of_code 起 size_of_code bytes）
    code_rva = o_base_code or first_rva
    n_filter = _upx_undo_filter(img, ph["filter"], ph["filter_cto"],
                                img_off(code_rva), o_size_code)

    # 2) import 重建
    import_dlls = []
    if imp_off is not None and o_dirs[1][0]:
        if imp_aux:
            warnings.append(f"import extra 第二欄位 {imp_aux:#x} 非零"
                            "（疑 delay-import 塊，未重建）")
        p_imp_base = _upx_rva_to_off(packed["sections"], packed["dirs"][1][0])
        desc_base = img_off(o_dirs[1][0])
        p = imp_off
        dll_idx = 0
        while img_ok(p, 8):
            name_off, iat_off = struct.unpack_from("<II", img, p)
            p += 8
            if name_off == 0:
                break
            dll_name = None
            if p_imp_base is not None:
                dll_name = _upx_cstr(data, p_imp_base + name_off)
            import_dlls.append(dll_name or f"?{name_off:#x}")
            desc = desc_base + dll_idx * 20
            if img_ok(desc, 20):
                _oft, _ts, _fwd, name_rva, _ft = struct.unpack_from(
                    "<IIIII", img, desc)
                if dll_name and name_rva and img_ok(img_off(name_rva),
                                                   len(dll_name) + 1):
                    no = img_off(name_rva)
                    img[no:no + len(dll_name) + 1] = \
                        dll_name.encode("latin1", "replace") + b"\x00"
                struct.pack_into("<I", img, desc + 16, iat_off + first_rva)
            slot = iat_off
            while img_ok(p, 1):
                tag = img[p]
                p += 1
                if tag == 0:
                    break
                if tag == 1:  # 名稱 import
                    end = img.find(b"\x00", p)
                    if end < 0:
                        raise ValueError("import 名稱未終止")
                    fname = bytes(img[p:end])
                    p = end + 1
                    if img_ok(slot, ptr_size):
                        cur = int.from_bytes(
                            img[slot:slot + ptr_size], "little")
                        # slot 現值通常即 hint/name RVA（名稱被清零待回寫）
                        if cur and not (cur & top_bit) and \
                                img_ok(img_off(cur) + 2, len(fname) + 1):
                            no = img_off(cur) + 2
                            img[no:no + len(fname) + 1] = fname + b"\x00"
                        else:
                            warnings.append(
                                f"import {fname!r} 的 IAT slot 現值 "
                                f"{cur:#x} 非 hint/name RVA，名稱未回寫")
                elif tag == 0xFF:  # 序號 import
                    if not img_ok(p, 2):
                        raise ValueError("序號 import 截斷")
                    ordinal = struct.unpack_from("<H", img, p)[0]
                    p += 2
                    if img_ok(slot, ptr_size):
                        img[slot:slot + ptr_size] = (
                            top_bit | ordinal).to_bytes(ptr_size, "little")
                elif tag == 0xFE:  # 現成 IAT 值：u32 為 packed import
                    # 資料內的 offset，該處存序號等現成值（實測 vb5 序號）
                    if not img_ok(p, 4):
                        raise ValueError("FE import 截斷")
                    voff = struct.unpack_from("<I", img, p)[0]
                    p += 4
                    if img_ok(slot, ptr_size) and p_imp_base is not None \
                            and p_imp_base + voff + ptr_size <= len(data):
                        img[slot:slot + ptr_size] = data[
                            p_imp_base + voff:
                            p_imp_base + voff + ptr_size]
                else:
                    raise ValueError(f"import 塊未知 tag {tag:#x}")
                slot += ptr_size
            dll_idx += 1
            if dll_idx > 512:
                raise ValueError("import DLL 數異常")

    # 3) reloc 重建（表＋fixup 值還原）
    reloc_count = 0
    if o_dirs[5][0] and o_dirs[5][1] == 8 and reloc_off is None:
        ro = img_off(o_dirs[5][0])
        if img_ok(ro, 8):
            struct.pack_into("<II", img, ro, 0, 8)
    elif reloc_off is not None and o_dirs[5][0]:
        entries = []  # (rva, type)
        p = reloc_off
        cur = -4
        while img_ok(p, 1):
            b = img[p]
            p += 1
            if b == 0:
                break
            if b < 0xF0:
                gap = b
            else:
                if not img_ok(p, 2):
                    raise ValueError("reloc gap 截斷")
                gap = ((b & 0x0F) << 16) | struct.unpack_from(
                    "<H", img, p)[0]
                p += 2
                if gap == 0:
                    if not img_ok(p, 4):
                        raise ValueError("reloc gap32 截斷")
                    gap = struct.unpack_from("<I", img, p)[0]
                    p += 4
            if gap < 4 and cur != -4:
                warnings.append(f"reloc gap {gap} < 4（異常，照值處理）")
            cur += gap
            if not img_ok(cur, ptr_size):
                raise ValueError(f"reloc fixup 位置 {cur:#x} 超出輸出")
            stored = int.from_bytes(img[cur:cur + ptr_size], "big")
            value = (stored + o_image_base + first_rva) & \
                ((1 << (ptr_size * 8)) - 1)
            img[cur:cur + ptr_size] = value.to_bytes(ptr_size, "little")
            entries.append((cur + first_rva, 10 if o_is64 else 3))
        for flag_bit, rtype in ((4, 2), (2, 1)):  # LOW 先、HIGH 後
            if reloc_flag & flag_bit:
                while img_ok(p, 4):
                    v = struct.unpack_from("<I", img, p)[0]
                    p += 4
                    if v == 0:
                        break
                    entries.append((v + first_rva, rtype))
        reloc_count = len(entries)
        entries.sort(key=lambda e: (e[0], e[1]))
        table = bytearray()
        block_page = None
        block = []
        def flush_block():
            if block_page is None:
                return
            body = b"".join(struct.pack("<H", (t << 12) | (a & 0xFFF))
                            for a, t in block)
            size = 8 + len(body)
            if size % 4:
                body += b"\x00" * (4 - size % 4)
                size = 8 + len(body)
            table.extend(struct.pack("<II", block_page, size) + body)
        for addr, rtype in entries:
            page = addr & ~0xFFF
            if block_page is None or addr - block_page >= 0x1000:
                flush_block()
                block_page = page
                block = []
            block.append((addr, rtype))
        flush_block()
        ro = img_off(o_dirs[5][0])
        if img_ok(ro, max(len(table), o_dirs[5][1])):
            img[ro:ro + o_dirs[5][1]] = b"\x00" * o_dirs[5][1]
            img[ro:ro + len(table)] = table
            if len(table) != o_dirs[5][1]:
                warnings.append(f"重建 reloc 表 {len(table)} B 與原目錄"
                                f"大小 {o_dirs[5][1]} B 不同")

    # 4) export 重建（UPX 把 export 表留在未壓縮區時）
    export_rebuilt = False
    if o_dirs[0][0] and packed["dirs"][0][0] and \
            packed["dirs"][0][0] != o_dirs[0][0]:
        s_off = _upx_rva_to_off(packed["sections"], packed["dirs"][0][0])
        if s_off is not None and s_off + 40 <= len(data):
            (_ch, _ts, _maj, _min, s_name, s_base, nfunc, nname,
             s_funcs, s_names, s_ords) = struct.unpack_from(
                "<IIHHIIIIIII", data, s_off)
            s_rva = packed["dirs"][0][0]
            s_end = s_rva + packed["dirs"][0][1]

            def s_read(rva, size):
                fo = _upx_rva_to_off(packed["sections"], rva)
                if fo is None or fo + size > len(data):
                    return None
                return data[fo:fo + size]

            def s_cstr(rva):
                fo = _upx_rva_to_off(packed["sections"], rva)
                return _upx_cstr(data, fo) if fo is not None else None

            dll_name = s_cstr(s_name) or ""
            func_vals = []
            raw = s_read(s_funcs, nfunc * 4) or b""
            for i in range(nfunc):
                func_vals.append(struct.unpack_from("<I", raw, i * 4)[0]
                                 if i * 4 + 4 <= len(raw) else 0)
            name_ptrs = []
            raw = s_read(s_names, nname * 4) or b""
            for i in range(nname):
                name_ptrs.append(struct.unpack_from("<I", raw, i * 4)[0]
                                 if i * 4 + 4 <= len(raw) else 0)
            ords = s_read(s_ords, nname * 2) or b"\x00" * (nname * 2)
            fnames = [s_cstr(r) or "" for r in name_ptrs]
            forwarders = {}
            for i, v in enumerate(func_vals):
                if s_rva <= v < s_end:
                    forwarders[i] = s_cstr(v) or ""
            # 新佈局：dir、funcs、name ptrs、ords、dll 名、函式名、forwarder
            base_rva = o_dirs[0][0]
            cur = 40
            funcs_at = cur; cur += nfunc * 4
            names_at = cur; cur += nname * 4
            ords_at = cur; cur += nname * 2
            dllname_at = cur; cur += len(dll_name) + 1
            fname_at = []
            for fn in fnames:
                fname_at.append(cur); cur += len(fn) + 1
            fwd_at = {}
            for i in sorted(forwarders):
                fwd_at[i] = cur; cur += len(forwarders[i]) + 1
            total = (cur + 3) & ~3
            eo = img_off(base_rva)
            if img_ok(eo, total):
                img[eo:eo + total] = b"\x00" * total
                struct.pack_into(
                    "<IIHHIIIIIII", img, eo, _ch, _ts, _maj, _min,
                    base_rva + dllname_at, s_base, nfunc, nname,
                    base_rva + funcs_at, base_rva + names_at,
                    base_rva + ords_at)
                for i, v in enumerate(func_vals):
                    struct.pack_into(
                        "<I", img, eo + funcs_at + i * 4,
                        base_rva + fwd_at[i] if i in fwd_at else v)
                for i in range(nname):
                    struct.pack_into("<I", img, eo + names_at + i * 4,
                                     base_rva + fname_at[i])
                img[eo + ords_at:eo + ords_at + len(ords)] = ords
                img[eo + dllname_at:eo + dllname_at + len(dll_name) + 1] = \
                    dll_name.encode("latin1", "replace") + b"\x00"
                for i, fn in enumerate(fnames):
                    img[eo + fname_at[i]:eo + fname_at[i] + len(fn) + 1] = \
                        fn.encode("latin1", "replace") + b"\x00"
                for i, fw in forwarders.items():
                    img[eo + fwd_at[i]:eo + fwd_at[i] + len(fw) + 1] = \
                        fw.encode("latin1", "replace") + b"\x00"
                export_rebuilt = True

    # 5) 資源：保留資源回拷＋目錄重建＋icon group count
    rsrc_copied = 0
    if o_dirs[2][0] and packed["dirs"][2][0]:
        p_rsrc_rva, p_rsrc_size = packed["dirs"][2]
        p_base = _upx_rva_to_off(packed["sections"], p_rsrc_rva)
        if p_base is not None:
            data_entries = []  # (entry_off_in_dir, data_rva, size)
            struct_end = [0]

            def walk(off, depth):
                if depth > 4 or p_base + off + 16 > len(data):
                    return
                named, ids = struct.unpack_from(
                    "<HH", data, p_base + off + 12)
                struct_end[0] = max(struct_end[0],
                                    off + 16 + (named + ids) * 8)
                for i in range(named + ids):
                    eoff = off + 16 + i * 8
                    if p_base + eoff + 8 > len(data):
                        return
                    name, val = struct.unpack_from(
                        "<II", data, p_base + eoff)
                    if name & 0x80000000:
                        noff = name & 0x7FFFFFFF
                        if p_base + noff + 2 <= len(data):
                            ln = struct.unpack_from(
                                "<H", data, p_base + noff)[0]
                            struct_end[0] = max(struct_end[0],
                                                noff + 2 + ln * 2)
                    if val & 0x80000000:
                        walk(val & 0x7FFFFFFF, depth + 1)
                    else:
                        if p_base + val + 16 <= len(data):
                            drva, dsize = struct.unpack_from(
                                "<II", data, p_base + val)
                            data_entries.append((val, drva, dsize))
                            struct_end[0] = max(struct_end[0], val + 16)
            walk(0, 0)
            # 回拷保留資源（data 在 packed 目錄之後、前 4 bytes=原 RVA）
            patches = {}
            for eoff, drva, dsize in data_entries:
                if p_rsrc_rva <= drva < p_rsrc_rva + p_rsrc_size + 0x100000:
                    fo = _upx_rva_to_off(packed["sections"], drva)
                    if fo is None or fo < 4 or fo + dsize > len(data):
                        continue
                    if not (p_rsrc_rva <= drva <
                            p_rsrc_rva + max(p_rsrc_size, struct_end[0])
                            + dsize + 4):
                        continue
                    # 僅處理落在 packed 資源區內的 data（保留資源）
                    last = packed["sections"][-1]
                    if not (last["vaddr"] <= drva <
                            last["vaddr"] + max(last["vsize"],
                                                last["raw_size"])):
                        continue
                    orig_rva = struct.unpack_from("<I", data, fo - 4)[0]
                    if orig_rva and img_ok(img_off(orig_rva), dsize):
                        img[img_off(orig_rva):img_off(orig_rva) + dsize] = \
                            data[fo:fo + dsize]
                        patches[eoff] = orig_rva
                        rsrc_copied += 1
            # 目錄重建：原目錄已被清零（offset12 四 bytes 為 0）才寫回
            ro = img_off(o_dirs[2][0])
            if img_ok(ro, 16) and img[ro + 12:ro + 16] == b"\x00" * 4 \
                    and struct_end[0] and img_ok(ro, struct_end[0]):
                img[ro:ro + struct_end[0]] = \
                    data[p_base:p_base + struct_end[0]]
                for eoff, orig_rva in patches.items():
                    struct.pack_into("<I", img, ro + eoff, orig_rva)
            if icon_count:
                # 找第一個 GROUP_ICON（type 14）data 還原 count
                for eoff, drva, dsize in data_entries:
                    orig_rva = patches.get(eoff, drva)
                    go = img_off(orig_rva)
                    if dsize >= 6 and img_ok(go, 6) and \
                            img[go + 2:go + 4] == b"\x01\x00":
                        # 無法由 data entry 反查 type，僅在 count 非零
                        # 且形狀吻合時寫入並警告（未實測多 icon）
                        struct.pack_into("<H", img, go + 4, icon_count)
                        warnings.append("icon group count 還原未實測"
                                        "（多 icon 樣本缺）")
                        break

    # 6) 組裝檔案：DOS stub（packed）＋原表頭/節表＋各區段 raw＋overlay
    pe_off = packed["pe_off"]
    sec_file_end = 0
    for s in o_sections:
        if s["raw_size"]:
            sec_file_end = max(sec_file_end, s["raw_ptr"] + s["raw_size"])
    file_size = ph["u_file_size"]
    if file_size < sec_file_end or file_size > 512 * 1024 * 1024:
        warnings.append(f"u_file_size {file_size} 異常，改用區段尾 "
                        f"{sec_file_end}")
        file_size = sec_file_end
    result = bytearray(b"\x00" * file_size)
    result[:min(pe_off, file_size)] = data[:min(pe_off, file_size)]
    # checksum 清零、IAT/bound-import 目錄清零（同 upx -d 行為，實測）
    if hdr_len >= 24 + 68:
        struct.pack_into("<I", orig_hdr, 24 + 64, 0)
    for idx in (11, 12):
        if idx < o_ndirs and o_dd + idx * 8 + 8 <= hdr_len:
            struct.pack_into("<II", orig_hdr, o_dd + idx * 8, 0, 0)
    result[pe_off:pe_off + hdr_len] = orig_hdr
    result[pe_off + hdr_len:pe_off + hdr_len + len(orig_secs_raw)] = \
        orig_secs_raw
    for s in o_sections:
        if not s["raw_size"]:
            continue
        so = img_off(s["vaddr"])
        chunk = bytes(img[so:so + s["raw_size"]]) if so >= 0 else b""
        if len(chunk) < s["raw_size"]:
            chunk += b"\x00" * (s["raw_size"] - len(chunk))
            warnings.append(f"區段 {s['name']} 解壓資料不足，尾端補零")
        result[s["raw_ptr"]:s["raw_ptr"] + s["raw_size"]] = chunk
    # overlay：packed 區段尾之後的附加資料（憑證表除外，僅警告）
    p_sec_end = 0
    for s in packed["sections"]:
        if s["raw_size"]:
            p_sec_end = max(p_sec_end, s["raw_ptr"] + s["raw_size"])
    overlay = data[p_sec_end:] if p_sec_end < len(data) else b""
    if packed["dirs"][4][0]:
        warnings.append("packed 檔含憑證表目錄，overlay 處理未驗證")
    if overlay and file_size > sec_file_end:
        ov_off = file_size - len(overlay)
        if ov_off >= sec_file_end:
            result[ov_off:ov_off + len(overlay)] = overlay
        else:
            warnings.append("overlay 與區段重疊，未保留")
    elif file_size > sec_file_end:
        warnings.append("原檔有 overlay 空間但 packed 無 overlay"
                        "（可能 --overlay=strip），該區補零")
    info = {"pack_header": ph, "filter_restored": n_filter,
            "import_dlls": import_dlls, "reloc_count": reloc_count,
            "export_rebuilt": export_rebuilt,
            "rsrc_copied": rsrc_copied, "icon_count": icon_count,
            "warnings": warnings, "unpacked_size": len(result),
            "original_sections": [s["name"] for s in o_sections]}
    return bytes(result), info


# --- 常見 packer 偵測（簽名/節名；僅偵測，不解包）---------------------------
# 節名表為公開已知 packer 指紋（pefile 社群表等）；DOS 簽名：
# LZEXE "LZ90/LZ91" @0x1C、PKLITE 字串、EXEPACK "RB"＋
# "Packed file is corrupt"、DIET "DIET" @0x1C。偵測是線索非定論：
# 節名可改、字串可偽造，報告以證據形式呈現。
_PACKER_SECTIONS = {
    ".aspack": "ASPack", "aspack": "ASPack", ".adata": "ASPack/Armadillo",
    "pec2": "PECompact", "pec1": "PECompact", "pec2to": "PECompact",
    "pec2mo": "PECompact", ".pec": "PECompact",
    "mew": "MEW", ".neolite": "NeoLite", ".neolit": "NeoLite",
    ".petite": "Petite", ".mpress1": "MPRESS", ".mpress2": "MPRESS",
    ".nsp0": "NsPack", ".nsp1": "NsPack", ".nsp2": "NsPack",
    ".themida": "Themida", ".winlice": "WinLicense",
    ".vmp0": "VMProtect", ".vmp1": "VMProtect", ".vmp2": "VMProtect",
    ".enigma1": "Enigma", ".enigma2": "Enigma",
    ".pklite": "PKLite32", ".shrink": "Shrinker",
    ".y0da": "yoda", ".yp": "yoda", ".yc": "yoda",
    ".telock": "tElock", ".pespin": "PESpin", ".rlpack": "RLPack",
    ".packed": "RLPack/未知", ".upack": "UPack", ".sforce": "StarForce",
}
_PACKER_STRINGS = [
    (b"FSG!", "FSG"), (b"PECompact2", "PECompact"),
    (b"This file is packed with the UPX", "UPX"),
    (b"PKLITE Copr", "PKLITE"), (b"PKLITE", "PKLITE"),
    (b"Packed file is corrupt", "EXEPACK"),
    (b"NeoLite", "NeoLite"), (b"ASPack", "ASPack"),
]


# ===========================================================================
# 第二十四輪 D：DOS/NE packer 靜態解包＋MS 安裝壓縮（KWAJ/SZDD）
# 格式證據：Deark（Jason Summers，MIT-style）公開原始碼的格式邏輯
# （lzexe/exepack/pklite/diet/mscompress 模組，僅學格式、自行實作，
#  在此 credit）＋真樣本靜態驗證（見 work_v24/d_pack/report.md）。
# 邊界：LZEXE/EXEPACK/PKLITE/DIET 為 DOS MZ packer，不封裝 NE 本體；
# 真 NE packer（PKLite 2.01 Windows/WinLite/PackWin/Shrinker NE）
# 無公開完整格式，本輪僅偵測＋明標未解，不宣稱可解。
# 樣本只靜態分析，絕不執行；解包輸出為重建 MZ（表頭欄位部分推估，
# 明標於 info["warnings"]），不保證與原檔逐位元組相同。
# ===========================================================================


def _mz_fields(data):
    """MZ 表頭欄位；非 MZ 或太短回 None。cs/ss 為 signed。"""
    if len(data) < 28 or data[:2] != b"MZ":
        return None
    u = lambda o: struct.unpack_from("<H", data, o)[0]
    s = lambda o: struct.unpack_from("<h", data, o)[0]
    hdr_para = u(8)
    pages, last = u(4), u(2)
    end_code = (pages - 1) * 512 + last if pages else len(data)
    if last == 0 and pages:
        end_code = pages * 512
    return {"last_page": last, "pages": pages, "reloc_count": u(6),
            "hdr_para": hdr_para, "minmem": u(10), "maxmem": u(12),
            "ss": s(14), "sp": u(16), "checksum": u(18), "ip": u(20),
            "cs": s(22), "reloc_pos": u(24), "overlay_no": u(26),
            "start": hdr_para * 16,
            "entry": hdr_para * 16 + s(22) * 16 + u(20),
            "end_code": min(end_code, len(data)) if end_code else len(data)}


def _pat_match(mem, pat):
    """pat 為 bytes，0x3f('?') 為萬用；mem 太短回 False。"""
    if len(mem) < len(pat):
        return False
    return all(p == 0x3F or p == m for m, p in zip(mem, pat))


def _pat_search(mem, pat, start=0, end=None):
    end = len(mem) if end is None else min(end, len(mem))
    for i in range(start, end - len(pat) + 1):
        if _pat_match(mem[i:], pat):
            return i
    return -1


def _build_mz(code, relocs, ss, sp, cs, ip, minmem, maxmem, overlay=b""):
    """重建 MZ：28B 表頭＋reloc 表＋16 對齊 code＋overlay。
    relocs 為 [(offset, segment)]。表頭為重建值，非原檔保證。"""
    reloc_bytes = b"".join(struct.pack("<HH", o & 0xFFFF, s & 0xFFFF)
                            for o, s in relocs)
    start = (28 + len(reloc_bytes) + 15) // 16 * 16
    total = start + len(code)
    hdr = struct.pack("<HHHHHHHHHHHHHH", 0x5A4D, total % 512,
                      (total + 511) // 512, len(relocs), start // 16,
                      minmem & 0xFFFF, maxmem & 0xFFFF, ss & 0xFFFF, sp,
                      0, ip, cs & 0xFFFF, 28, 0)
    return hdr + reloc_bytes + b"\x00" * (start - 28 - len(reloc_bytes)) \
        + code + overlay


class _LsbBitReader:
    """LSB-first 位元流：16-bit LE 字組補充，literal byte 與位元
    字組交錯消費（LZEXE/PKLITE 共通型式）。pos 為下一 byte 位置，
    nbits 為位元緩衝剩餘位元數（PKLITE extra 模式需要）。"""

    def __init__(self, data, pos, end):
        self.data, self.pos, self.end = data, pos, end
        self.bb = 0
        self.nbits = 0

    def _fill(self):
        if self.pos + 2 > self.end:
            raise ValueError("位元流截斷（補充位元字組）")
        self.bb = struct.unpack_from("<H", self.data, self.pos)[0]
        self.pos += 2
        self.nbits = 16

    def bit(self):
        if self.nbits == 0:
            self._fill()
        v = self.bb & 1
        self.bb >>= 1
        self.nbits -= 1
        if self.nbits == 0:
            self._fill()
        return v

    def byte(self):
        if self.pos >= self.end:
            raise ValueError("位元流截斷（讀 byte）")
        v = self.data[self.pos]
        self.pos += 1
        return v


def _lz77_copy(out, dist, length):
    if dist < 1 or dist > len(out):
        raise ValueError(f"LZ77 距離 {dist} 超出已輸出 {len(out)}")
    for _ in range(length):
        out.append(out[-dist])


# --- DOS packer 偵測 -------------------------------------------------------

_PKLITE_INTRO = [
    (b"\xb8??\xba??\x8c\xdb\x03\xd8\x3b", 100, "v1.00-1.05 型"),
    (b"\xb8??\xba??\x05\x00\x00\x3b\x06", 112, "v1.12-1.15 型"),
    (b"\x50\xb8??\xba??\x05\x00\x00\x3b", 150, "v1.50-2.01 型"),
    (b"\xb8??\xba??\x05\x00\x00\x3b\x2d", 251, "Megalite 型"),
]


def _pklite_intro_class(ep):
    for pat, cls, _name in _PKLITE_INTRO:
        if _pat_match(ep, pat):
            return cls
    return 0


def detect_dos_packer(data):
    """DOS MZ packer 偵測（入口指紋為主，簽名字串為輔）。
    回 {name, variant, evidence, unpackable} 或 None。
    NE/PE 檔的 DOS stub 也可能被封裝；呼叫端自行判讀。"""
    mz = _mz_fields(data)
    if mz is None:
        return None
    ep = data[mz["entry"]:mz["entry"] + 512] \
        if 0 <= mz["entry"] < len(data) else b""
    # LZEXE：0.91 入口指紋＋*FAB*；0.90 以表頭簽名為主
    if ep[:4] == b"\x06\x0e\x1f\x8b" and ep[233:238] == b"*FAB*":
        return {"name": "LZEXE", "variant": "0.91",
                "evidence": "入口 060e1f8b＋*FAB*@+233", "unpackable": True}
    if data[0x1C:0x20] in (b"LZ90", b"LZ91"):
        ver = data[0x1C:0x20].decode()
        return {"name": "LZEXE", "variant": ver,
                "evidence": f"表頭 0x1C 簽名 {ver}",
                "unpackable": ver == "LZ91"}
    # EXEPACK：reloc=0、IP 16/18/20、RB@entry-2、epilog
    if mz["reloc_count"] == 0 and mz["ip"] in (16, 18, 20) \
            and data[mz["entry"] - 2:mz["entry"]] == b"RB" \
            and b"\xcd\x21\xb8\xff\x4c\xcd\x21" in ep[200:320]:
        return {"name": "EXEPACK", "variant": f"hdr{mz['ip']}",
                "evidence": "RB@entry-2＋epilog cd21b8ff4ccd21"
                            f"＋IP={mz['ip']}",
                "unpackable": True}
    # PKLITE：典型入口佈局＋intro 指紋
    if mz["ip"] == 256 and mz["cs"] == -16 and mz["reloc_count"] <= 2 \
            and mz["entry"] == mz["start"]:
        cls = _pklite_intro_class(ep)
        if cls:
            ver = struct.unpack_from("<H", data, 0x1C)[0] \
                if len(data) >= 0x1E else 0
            return {"name": "PKLITE", "variant": f"intro{cls}",
                    "evidence": "IP=0x100/CS=-16＋intro 指紋"
                                f"（表頭版本欄 0x{ver:04x}，僅供參考）",
                    "unpackable": cls in (100, 112, 150)}
    # DIET：入口指紋（CS=0、IP 0/3、reloc<=1）
    if mz["cs"] == 0 and mz["ip"] in (0, 3) and mz["reloc_count"] <= 1:
        for off in (20, 40, 45):
            seg = ep[off:off + 27]
            if _pat_match(seg, b"\x8e\xdb\x8e\xc0\x33\xf6\x33\xff"
                               b"\xb9\x08\x00\xf3\xa5\x4b\x48\x4a") \
                    and len(seg) > 26 and seg[26] == 0x8B:
                return {"name": "DIET", "variant": f"ep+{off}",
                        "evidence": f"入口指紋@+{off}（CS=0/IP={mz['ip']}）",
                        "unpackable": False}
    # Shrinker（DOS 證據：SHR3@48）
    if data[48:52] == b"SHR3":
        return {"name": "Shrinker", "variant": "SHR3",
                "evidence": "SHR3@48", "unpackable": False}
    # 其他 DOS packer 入口指紋（僅偵測；型式依 Deark 公開模組）
    if mz["reloc_count"] == 0 and mz["start"] == 32 \
            and mz["entry"] != mz["start"] \
            and _pat_match(ep, b"\xb8??\x8c\xca\x03\xd0\x8c\xc9\x81\xc1"):
        return {"name": "WWPACK", "variant": "", "evidence": "入口指紋",
                "unpackable": False}
    if mz["reloc_count"] == 0 and mz["start"] == 32 \
            and mz["entry"] == mz["start"] \
            and _pat_match(ep, b"\xbd??\x50\x06\x8c\xcb\x03\xdd\x8c\xd2"
                               b"\x4b\x8e\xdb\xbe"):
        return {"name": "COMPACK", "variant": "", "evidence": "入口指紋",
                "unpackable": False}
    _rnc = b"\x8c\xd3\x8e\xc3\x8c\xca\x8e\xda\x8b\x0e\x08\x00\x8b\xf1\x83\xee"
    if _pat_match(ep, _rnc) or _pat_match(ep[1:], _rnc):
        return {"name": "RNC PROPACK", "variant": "",
                "evidence": "入口指紋", "unpackable": False}
    if mz["reloc_count"] == 0 and mz["sp"] == 0x100 and mz["ip"] == 0x100 \
            and mz["cs"] == -16 \
            and _pat_match(ep, b"\x9c\x55\x56\x8c\xcd\x83\xc5\x10\x8d\xb6"):
        return {"name": "Spacemaker", "variant": "",
                "evidence": "入口指紋", "unpackable": False}
    return None


def detect_ne_packer(data):
    """NE（Win16）packer 偵測。回 {name, evidence, unpackable:False}
    或 None。無公開完整格式，一律僅偵測、明標未解。
    PKLite NE 簽名為公開資料（@66 版權字串、TNT4@NE+8），
    本輪無真樣本驗證；WinLite 以 segment 結構異常＋字串推定。"""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    lf = struct.unpack_from("<I", data, 0x3C)[0]
    if lf + 64 > len(data) or data[lf:lf + 2] != b"NE":
        return None
    if data[66:72] in (b"PKlite", b"Pklite", b"PKLITE"):
        return {"name": "PKLite NE",
                "evidence": f"@66 版權字串 {data[66:72]!r}"
                            "（公開資料，未真樣本驗證）",
                "unpackable": False}
    if data[lf + 8:lf + 12] == b"TNT4":
        return {"name": "PKLite NE",
                "evidence": "TNT4@NE+8（公開資料，未真樣本驗證）",
                "unpackable": False}
    if data[48:52] == b"SHR3":
        return {"name": "Shrinker NE（推定）",
                "evidence": "SHR3@48（DOS 證據，NE 版識別未證實）",
                "unpackable": False}
    # segment 結構異常：宣告長度超出檔案或與其他 segment 重疊
    try:
        nseg = struct.unpack_from("<H", data, lf + 0x1C)[0]
        segtab = lf + struct.unpack_from("<H", data, lf + 0x22)[0]
        align = struct.unpack_from("<H", data, lf + 0x32)[0]
        ranges = []
        anomaly = []
        for i in range(min(nseg, 256)):
            sector, length, _flags, _minalloc = struct.unpack_from(
                "<HHHH", data, segtab + i * 8)
            if sector == 0 or length == 0:
                continue
            off = sector << align
            ranges.append((off, off + length, i + 1))
            if off + length > len(data):
                anomaly.append(f"seg{i + 1} 宣告 {length}B 超出檔案")
        ranges.sort()
        for (a0, a1, ai), (b0, _b1, bi) in zip(ranges, ranges[1:]):
            if b0 < a1:
                anomaly.append(f"seg{ai}/seg{bi} 檔案範圍重疊")
    except Exception:
        anomaly = []
    if anomaly:
        name = "WinLite（推定）" if b"WinLite" in data \
            else "NE packer（推定）"
        return {"name": name,
                "evidence": "segment 結構異常：" + "；".join(anomaly[:4]),
                "unpackable": False}
    return None


# --- LZEXE 解包 ------------------------------------------------------------

def unpack_lzexe(data):
    """LZEXE 0.91 靜態解包。回 (bytes, info)。0.90 未實作（無真樣本，
    reloc 表為 EXEPACK 型式，見 report 未解）。"""
    mz = _mz_fields(data)
    det = detect_dos_packer(data)
    if mz is None or not det or det["name"] != "LZEXE":
        raise ValueError("不是 LZEXE 封裝檔（入口指紋/簽名不符）")
    if det["variant"] in ("LZ90", "0.90"):
        raise ValueError("LZEXE 0.90 未實作解包（無真樣本驗證，明標）")
    if mz["cs"] < 0:
        raise ValueError("LZEXE host CS 為負，未支援")
    ephdr = mz["start"] + mz["cs"] * 16
    if ephdr + 14 > len(data):
        raise ValueError("LZEXE special header 超出檔案")
    g_ip, g_cs, g_sp, g_ss, cmpr_para, field5, field6 = \
        struct.unpack_from("<HhHhHHH", data, ephdr)
    # reloc 表（0.91 delta 編碼）@ephdr+344，終點 ephdr+field6
    relocs = []
    pos = ephdr + 344
    end = ephdr + field6
    if end > len(data):
        raise ValueError("LZEXE reloc 表超出檔案")
    acc = 0
    while True:
        if pos >= end or len(relocs) > 65535:
            raise ValueError("LZEXE reloc 表未正常結束")
        x = data[pos]
        pos += 1
        if x == 0:
            if pos + 2 > end:
                raise ValueError("LZEXE reloc 表截斷")
            x2 = struct.unpack_from("<H", data, pos)[0]
            pos += 2
            if x2 == 0:
                acc += 0xFFF0
                continue
            if x2 == 1:
                break
            acc += x2
        else:
            acc += x
        relocs.append((acc & 0xF, acc >> 4))
    # 主資料解壓
    cmpr_start = ephdr - cmpr_para * 16
    if cmpr_start < mz["start"]:
        raise ValueError("LZEXE 壓縮資料起點異常")
    r = _LsbBitReader(data, cmpr_start, ephdr)
    out = bytearray()
    while True:
        if len(out) > 2 * 1024 * 1024:
            raise ValueError("LZEXE 解壓輸出異常過大")
        if r.bit():
            out.append(r.byte())
            continue
        if r.bit() == 0:  # 00：短 match
            length = (r.bit() << 1) + r.bit() + 2
            dist = 0x100 - r.byte()
        else:  # 01：長 match
            lb = r.byte()
            hb = r.byte()
            dist = 0x2000 - (((hb & 0xF8) << 5) | lb)
            if hb & 7:
                length = (hb & 7) + 2
            else:
                xb = r.byte()
                if xb == 0:
                    break
                if xb == 1:
                    continue  # segment 標記 no-op
                length = xb + 1
        _lz77_copy(out, dist, length)
    minmem, maxmem = mz["minmem"], mz["maxmem"]
    if maxmem:
        new_min = (minmem - field5 - ((field6 + 15) // 16) - 9) & 0xFFFF
        if maxmem != 0xFFFF:
            maxmem = (maxmem - (minmem - new_min)) & 0xFFFF
        minmem = new_min
    overlay = data[mz["end_code"]:] if mz["end_code"] < len(data) else b""
    result = _build_mz(bytes(out), relocs, g_ss, g_sp, g_cs, g_ip,
                       minmem, maxmem, overlay)
    return result, {"packer": "LZEXE", "variant": det["variant"],
                    "reloc_count": len(relocs),
                    "unpacked_code": len(out),
                    "warnings": ["MZ 表頭為重建值（minmem/maxmem 依 "
                                 "unlzexe 公式推算），非原檔逐位元組保證"]}


# --- EXEPACK 解包 ----------------------------------------------------------

def _exepack_relocs(data, pos, end):
    """EXEPACK/LZEXE0.90 reloc 表：16 組（segment=n*0x1000），
    每組 u16 count＋count 個 u16 offset。"""
    relocs = []
    for seg_i in range(16):
        if pos + 2 > end:
            raise ValueError("EXEPACK reloc 表截斷（組計數）")
        count = struct.unpack_from("<H", data, pos)[0]
        pos += 2
        if pos + count * 2 > end:
            raise ValueError("EXEPACK reloc 表截斷（entries）")
        for _ in range(count):
            off = struct.unpack_from("<H", data, pos)[0]
            pos += 2
            relocs.append((off, seg_i * 0x1000))
    return relocs, pos


def unpack_exepack(data):
    """EXEPACK 靜態解包（反向 RLE）。回 (bytes, info)。"""
    mz = _mz_fields(data)
    det = detect_dos_packer(data)
    if mz is None or not det or det["name"] != "EXEPACK":
        raise ValueError("不是 EXEPACK 封裝檔（RB/epilog 指紋不符）")
    hdr = mz["start"] + mz["cs"] * 16
    hdrsize = mz["ip"]
    if hdr + hdrsize > len(data):
        raise ValueError("EXEPACK header 超出檔案")
    g_ip = struct.unpack_from("<H", data, hdr)[0]
    g_cs = struct.unpack_from("<h", data, hdr + 2)[0]
    exepack_size = struct.unpack_from("<H", data, hdr + 6)[0]
    p = hdr + 8 + (2 if hdrsize == 20 else 0)
    g_sp = struct.unpack_from("<H", data, p)[0]
    g_ss = struct.unpack_from("<h", data, p + 2)[0]
    dest_len = struct.unpack_from("<H", data, p + 4)[0]
    skip_len = struct.unpack_from("<H", data, p + 6)[0] \
        if hdrsize >= 18 else 1
    # decoder 長度：找 reloc 指標後型式，否則用 epilog 前指標
    ep = mz["entry"]
    decoder_len = 0
    f = data.find(b"\x0e\x1f\x8b\x1e\x04\x00\xfc\x33", ep + 100, ep + 200)
    if f > ep:
        decoder_len = struct.unpack_from("<H", data, f - 2)[0] - hdrsize
    else:
        epi = data.find(b"\xcd\x21\xb8\xff\x4c\xcd\x21", ep + 200, ep + 320)
        if epi > ep:
            decoder_len = struct.unpack_from("<H", data, epi - 2)[0] \
                + 22 - hdrsize
    if not (180 <= decoder_len <= 400):
        raise ValueError(f"EXEPACK decoder 長度異常 {decoder_len}")
    relocs, reloc_end = _exepack_relocs(data, ep + decoder_len,
                                        hdr + exepack_size)
    # 主資料反向解壓
    cmpr_len = 16 * (mz["cs"] - skip_len + 1)
    uncmpr_len = 16 * (dest_len - skip_len + 1)
    if cmpr_len < 0 or uncmpr_len < 0 \
            or mz["start"] + cmpr_len > len(data):
        raise ValueError("EXEPACK 壓縮/解壓長度異常")
    buf = bytearray(data[mz["start"]:mz["start"] + cmpr_len])
    if len(buf) < uncmpr_len:
        buf += b"\x00" * (uncmpr_len - len(buf))
    src, dst = cmpr_len, uncmpr_len
    while True:
        if src < 1:
            raise ValueError("EXEPACK 串流截斷（opcode）")
        src -= 1
        opcode = buf[src]
        if 0xB0 <= opcode <= 0xB3:
            if src < 2:
                raise ValueError("EXEPACK 串流截斷（count）")
            src -= 1
            count = buf[src] << 8
            src -= 1
            count |= buf[src]
            if dst < count:
                raise ValueError("EXEPACK 輸出溢位")
            if opcode in (0xB0, 0xB1):
                if src < 1:
                    raise ValueError("EXEPACK 串流截斷（run byte）")
                src -= 1
                n = buf[src]
                for _ in range(count):
                    dst -= 1
                    buf[dst] = n
            else:
                if src < count:
                    raise ValueError("EXEPACK 串流截斷（literal）")
                for _ in range(count):
                    src -= 1
                    dst -= 1
                    buf[dst] = buf[src]
            if opcode in (0xB1, 0xB3):
                break
        elif opcode == 0xFF and dst == uncmpr_len:
            continue  # 尾端 padding
        else:
            raise ValueError(f"EXEPACK 未知 opcode 0x{opcode:02x}")
    code = bytes(buf[:uncmpr_len])
    # minmem 推估：總記憶體不減少
    cmpr_total = (mz["end_code"] - mz["start"]) + mz["minmem"] * 16
    cmpr_total = (cmpr_total + 15) // 16 * 16
    minmem = max(0, (cmpr_total - len(code) + 15) // 16) \
        if cmpr_total >= len(code) else 0
    overlay = data[hdr + exepack_size:] \
        if hdr + exepack_size < len(data) else b""
    # overlay 僅在表頭宣告範圍外才保留，避免把 reloc 後 padding 當 overlay
    if mz["end_code"] >= hdr + exepack_size:
        overlay = data[mz["end_code"]:]
    result = _build_mz(code, relocs, g_ss, g_sp, g_cs, g_ip,
                       minmem, mz["maxmem"], overlay)
    return result, {"packer": "EXEPACK", "variant": det["variant"],
                    "reloc_count": len(relocs),
                    "unpacked_code": len(code),
                    "decoder_len": decoder_len,
                    "warnings": ["MZ 表頭為重建值（minmem 推估、"
                                 "表頭後自訂資料未還原），"
                                 "非原檔逐位元組保證"]}


# --- PKLITE 解包 -----------------------------------------------------------
# Huffman codebook（長度<<12|code；格式常數，依 Deark 公開模組對照）

_PKL_LEN_LG = (0x2003, 0x3000, 0x4002, 0x4003, 0x4004, 0x500A, 0x500B,
               0x500C, 0x601A, 0x601B, 0x703A, 0x703B, 0x703C, 0x807A,
               0x807B, 0x807C, 0x90FA, 0x90FB, 0x90FC, 0x90FD, 0x90FE,
               0x90FF, 0x601C, 0x2002)
_PKL_LEN_SM = (0x2000, 0x3004, 0x3005, 0x400C, 0x400D, 0x400E, 0x400F,
               0x3003, 0x3002)
_PKL_LEN120_LG = (0x2003, 0x3000, 0x4005, 0x4006, 0x5006, 0x5007, 0x6008,
                  0x6009, 0x7020, 0x7021, 0x7022, 0x7023, 0x8048, 0x8049,
                  0x804A, 0x9096, 0x9097, 0x6013, 0x2002, 0x4007, 0x5005)
_PKL_LEN120_SM = (0x2003, 0x3000, 0x4004, 0x4005, 0x500E, 0x601E, 0x601F,
                  0x4006, 0x2002, 0x4003, 0x4002)
_PKL_OFF = (0x1001, 0x4000, 0x4001, 0x5004, 0x5005, 0x5006, 0x5007, 0x6010,
            0x6011, 0x6012, 0x6013, 0x6014, 0x6015, 0x6016, 0x702E, 0x702F,
            0x7030, 0x7031, 0x7032, 0x7033, 0x7034, 0x7035, 0x7036, 0x7037,
            0x7038, 0x7039, 0x703A, 0x703B, 0x703C, 0x703D, 0x703E, 0x703F)
_PKL_OFF120 = (0x1001, 0x3000, 0x5004, 0x5005, 0x5006, 0x5007, 0x6010,
               0x6011, 0x6012, 0x6013, 0x6014, 0x6015, 0x702C, 0x702D,
               0x702E, 0x702F, 0x7030, 0x7031, 0x7032, 0x7033, 0x7034,
               0x7035, 0x7036, 0x7037, 0x7038, 0x7039, 0x703A, 0x703B,
               0x703C, 0x703D, 0x703E, 0x703F)


def _pkl_huff_table(codes):
    return {(c >> 12, c & 0xFFF): i for i, c in enumerate(codes)}


def _pkl_read_code(r, table):
    code = 0
    for length in range(1, 13):
        code = (code << 1) | r.bit()
        if (length, code) in table:
            return table[(length, code)]
    raise ValueError("PKLITE Huffman code 異常")


# descrambler 型式：(pattern, count欄位, endpos欄位, jmp欄位, op欄位)
_PKL_DESCRAMBLERS = [
    (b"\x2d\x20\x00\x8e\xd0\x2d??\x50\x52\xb9??\xbe??\x8b\xfe"
     b"\xfd\x90\x49\x74?\xad\x92\x33\xc2\xab\xeb\xf6", 11, 14, 22, 25),
    (b"\x8b\xfc\x81\xef??\x57\x57\x52\xb9??\xbe??\x8b\xfe"
     b"\xfd\x49\x74?\xad\x92\x03\xc2\xab\xeb\xf6", 10, 13, 20, 23),
    (b"\x8b\xfc\x81\xef??\x57\x57\x52\xb9??\xbe??\x8b\xfe"
     b"\xfd\x90\x49\x74?\xad\x92\x03\xc2\xab\xeb\xf6", 10, 13, 21, 24),
    (b"\x59\x2d\x20\x00\x8e\xd0\x51??\x00\x50\x80\x3e\x41\x01\xc3\x75\xe6"
     b"\x52\xb8??\xbe??\x56\x56\x52\x50\x90???????\x74", 20, 23, 38, 45),
    (b"\x2d\x20\x00????????????\xb9??\xbe????????\x74???\x03",
     16, 19, 28, 31),
    (b"\x2d\x20\x00????????????\xb9??\xbe?????????\x74???\x03",
     16, 19, 29, 32),
    (b"\x2d\x20\x00?????????????????\xb9??\xbe??????????\x74???\x03",
     21, 24, 35, 38),
    (b"\x8b\xfc\x81?????????????\xbb??\xbe??????\x74???\x03",
     17, 20, 27, 30),
    (b"\x59\x2d\x20\x00\x8e\xd0\x51\x2d??\x50\x52\xb9??\xbe??\x8b\xfe"
     b"\xfd\x90\x49\x74?\xad\x92\x33", 13, 16, 24, 27),
]

_PKL_COPIERS = [
    (b"\xb9??\x33\xff\x57\xbe??\xfc\xf3\xa5", 7),
    (b"\xb9??\x33\xff\x57\xfc\xbe??\xf3\xa5\xcb", 8),
    (b"\x57\xb9??\xbe??\xfc\xf3\xa5\xc3", 5),
    (b"\xb9??\x33\xff\x56\xbe??\xfc\xf2\xa5\xca", 7),
    (b"\xb9??\x2b\xff\x57\xbe??\xfc\xf3\xa5\xcb", 7),
]


def unpack_pklite(data):
    """PKLITE DOS 靜態解包（intro 100/112/150 型）。
    走 stub 型式判定參數（descrambler/copier/decompressor/extra/
    large/v1.20/offset XOR），不信任表頭版本欄。回 (bytes, info)。"""
    mz = _mz_fields(data)
    det = detect_dos_packer(data)
    if mz is None or not det or det["name"] != "PKLITE" \
            or not det["unpackable"]:
        raise ValueError("不是可解的 PKLITE DOS 封裝檔（intro 指紋不符）")
    ep_pos = mz["entry"]
    ep = bytearray(data[ep_pos:ep_pos + 1000])
    if len(ep) < 200:
        raise ValueError("PKLITE stub 太短")
    cls = _pklite_intro_class(bytes(ep))
    # initial key（DX 立即值）
    if ep[0] == 0x50:
        ax_val = struct.unpack_from("<H", ep, 2)[0]
        initial_key = struct.unpack_from("<H", ep, 5)[0]
    else:
        ax_val = struct.unpack_from("<H", ep, 1)[0]
        initial_key = struct.unpack_from("<H", ep, 4)[0]
    if cls == 100:
        pos2 = 16
    elif cls == 112:
        if ep[13] == 0x73:
            pos2 = 15
        elif ep[13] == 0x72:
            pos2 = 14 + 1 + ep[14]
        else:
            raise ValueError("PKLITE intro 112 跳轉型式未知")
    else:  # 150
        if ep[14] != 0x72:
            raise ValueError("PKLITE intro 150 跳轉型式未知")
        pos2 = 15 + 1 + ep[15]

    def ip_to_eprel(ip):
        return max(0, mz["start"] + (ip - 0x100) - ep_pos)

    # descrambler（可能無）
    scramble_method = 0
    copier_pos = pos2
    for pat, f_count, f_end, f_jmp, f_op in _PKL_DESCRAMBLERS:
        if not _pat_match(bytes(ep[pos2:]), pat):
            continue
        op = ep[pos2 + f_op]
        if op == 0x33:
            scramble_method = 1  # XOR
        elif op == 0x03:
            scramble_method = 2  # ADD
        else:
            raise ValueError("PKLITE descrambler op 未知")
        count = struct.unpack_from("<H", ep, pos2 + f_count)[0]
        if count:
            count -= 1
        end_raw = struct.unpack_from("<H", ep, pos2 + f_end)[0]
        last = ip_to_eprel(end_raw)
        start = last + 2 - count * 2
        if start < 0 or last + 2 > len(ep):
            raise ValueError("PKLITE scrambled 範圍異常")
        this_scr = struct.unpack_from("<H", ep, start)[0]
        for pos in range(start, last + 1, 2):
            next_scr = initial_key if pos == last else \
                struct.unpack_from("<H", ep, pos + 2)[0]
            dscr = (this_scr + next_scr) & 0xFFFF \
                if scramble_method == 2 else this_scr ^ next_scr
            struct.pack_into("<H", ep, pos, dscr)
            this_scr = next_scr
        jmp_field = pos2 + f_jmp
        copier_pos = jmp_field + 1 + ep[jmp_field]
        break
    # copier：找 decompressor 位置欄位
    decompr_pos = None
    for pat, f_field in _PKL_COPIERS:
        found = _pat_search(bytes(ep), pat, copier_pos, copier_pos + 75)
        if found >= 0:
            decompr_pos = ip_to_eprel(
                struct.unpack_from("<H", ep, found + f_field)[0])
            break
    if decompr_pos is None or decompr_pos + 20 > len(ep):
        raise ValueError("PKLITE copier 型式未知")
    # decompressor：壓縮資料起點
    v120 = False
    large = None
    seg = bytes(ep[decompr_pos:])
    if _pat_match(seg, b"\xfd\x8c\xdb\x53\x83\xc3"):
        cmpr_pos = ep_pos + ip_to_eprel(ep[decompr_pos + 6] * 16)
    elif _pat_match(seg, b"\xfd\x8c\xdb\x53\x81\xc3"):
        n = struct.unpack_from("<H", ep, decompr_pos + 6)[0]
        cmpr_pos = ep_pos + ip_to_eprel(n * 16)
    elif _pat_match(seg, b"\xfd\x5f\xc7\x85????\x4f\x4f\xbe??\x03\xf2"
                         b"\x8b\xca\xd1\xe9\xf3"):
        n = struct.unpack_from("<H", ep, decompr_pos + 11)[0]
        cmpr_pos = ep_pos + 2 + ip_to_eprel(n)
        v120, large = True, False
    elif _pat_match(seg, b"\xfd\x5f\x4f\x4f\xbe??\x03\xf2"
                         b"\x8b\xca\xd1\xe9\xf3"):
        n = struct.unpack_from("<H", ep, decompr_pos + 5)[0]
        cmpr_pos = ep_pos + 2 + ip_to_eprel(n)
        v120, large = True, False
    else:
        raise ValueError("PKLITE decompressor 型式未知")
    approx_end = cmpr_pos - ep_pos
    if approx_end <= decompr_pos or approx_end > len(ep):
        # 壓縮資料可能在 stub 後更遠處；approx_end 僅供型式搜尋範圍
        approx_end = min(len(ep), max(decompr_pos + 200, approx_end))
    stub = bytes(ep[decompr_pos:approx_end])
    # extra compression
    if _pat_search(stub, b"\xad\x95\xb2\x10\x72\x08\xa4\xd1\xed\x4a\x74") >= 0:
        extra = 0
    else:
        f = _pat_search(stub, b"\xad\x95\xb2\x10\x72\x0b\xac??\xaa"
                              b"\xd1\xed\x4a\x74")
        if f < 0:
            raise ValueError("PKLITE extra 型式未知")
        if stub[f + 7:f + 9] == b"\x32\xc2":
            extra = 1
        elif stub[f + 7:f + 9] == b"\xf6\xd0":
            extra = 2
        else:
            raise ValueError("PKLITE extra 子型式未知")
    # large / v1.20
    if large is None:
        tail = bytes(ep[max(0, approx_end - 60):approx_end])
        f = _pat_search(tail, b"\x01\x02\x00\x00\x03\x04\x05\x06"
                              b"\x00\x00\x00\x00\x00\x00\x00\x00"
                              b"\x07\x08\x09\x0a\x0b")
        if f > 0 and tail[f - 1] in (0x09, 0x18):
            large = tail[f - 1] == 0x18
        elif extra and _pat_search(
                bytes(ep[max(0, approx_end - 50):approx_end]),
                b"\x33\xc0\x8b\xd8\x8b\xc8\x8b\xd0\x8b\xe8\x8b\xf0\x8b") >= 0:
            v120, large = True, True
        else:
            raise ValueError("PKLITE large/v1.20 型式未知")
    # offset XOR key（v1.20）
    xor_key = 0
    if v120:
        f = _pat_search(bytes(ep), b"\xac\x34?\x8a",
                        decompr_pos + 200, approx_end)
        if f >= 0:
            xor_key = ep[f + 2]
    psp_sig = _pat_search(stub, b"\xc7\x06\x5c\x00\x70\x6b") >= 0 or \
        _pat_search(stub, b"\xc7\x06\x5c\x00\x50\x4b") >= 0
    # 解壓主資料
    if large and v120:
        len_codes, long_code, bias = _PKL_LEN120_LG, 17, 20
    elif large:
        len_codes, long_code, bias = _PKL_LEN_LG, 22, 25
    elif v120:
        len_codes, long_code, bias = _PKL_LEN120_SM, 7, 10
    else:
        len_codes, long_code, bias = _PKL_LEN_SM, 7, 10
    ml2_0 = long_code + 1
    ml2_1 = long_code + 2 if v120 else None
    lit0 = long_code + 3 if v120 else None
    len_table = _pkl_huff_table(len_codes)
    off_table = _pkl_huff_table(_PKL_OFF120 if v120 else _PKL_OFF)
    r = _LsbBitReader(data, cmpr_pos, len(data))
    r._fill()
    out = bytearray()
    while True:
        if len(out) > 2 * 1024 * 1024:
            raise ValueError("PKLITE 解壓輸出異常過大")
        if r.bit() == 0:
            b = r.byte()
            if extra == 1:
                b ^= r.nbits
            elif extra == 2:
                b ^= 0xFF
            out.append(b)
            continue
        len_raw = _pkl_read_code(r, len_table)
        offs_hi = None
        if len_raw < long_code:
            matchlen = len_raw + 3
        elif len_raw == ml2_0:
            matchlen, offs_hi = 2, 0
        elif len_raw == long_code:
            b = r.byte()
            if b == 0xFF:
                break
            if b == 0xFE and large:
                continue  # segment 標記
            if b == 0xFD and large:
                # uncompressed area：9B 簽名+長度還原，payload 原樣
                ln = r.byte()
                out += b"PKLITE\x26\xa3" + bytes([ln])
                for _ in range(ln):
                    out.append(r.byte())
                continue
            if b >= 0xFD:
                raise ValueError(f"PKLITE 未知長碼 0x{b:02x}")
            matchlen = b + bias
        elif lit0 is not None and len_raw == lit0:
            out.append(0)
            continue
        elif ml2_1 is not None and len_raw == ml2_1:
            matchlen, offs_hi = 2, 1
        else:
            raise ValueError("PKLITE 長度碼異常")
        if offs_hi is None:
            offs_hi = _pkl_read_code(r, off_table)
        dist = (offs_hi << 8) | (r.byte() ^ xor_key)
        _lz77_copy(out, dist, matchlen)
    cmpr_end = r.pos
    # reloc 表＋footer（SS/SP/CS/IP）
    relocs = []
    pos = cmpr_end
    if extra:
        seg = 0
        while True:
            if pos + 2 > len(data):
                raise ValueError("PKLITE long reloc 表截斷")
            count = struct.unpack_from("<H", data, pos)[0]
            pos += 2
            if count == 0xFFFF:
                break
            if seg > 0xFFFF or pos + count * 2 > len(data):
                raise ValueError("PKLITE long reloc 表異常")
            for _ in range(count):
                off = struct.unpack_from(
                    ">H" if scramble_method == 2 else "<H", data, pos)[0]
                pos += 2
                relocs.append((off, seg))
            seg += 0x0FFF
    else:
        while True:
            if pos >= len(data):
                raise ValueError("PKLITE short reloc 表截斷")
            count = data[pos]
            pos += 1
            if count == 0:
                break
            if pos + 2 + count * 2 > len(data):
                raise ValueError("PKLITE short reloc 表異常")
            seg = struct.unpack_from("<H", data, pos)[0]
            pos += 2
            for _ in range(count):
                off = struct.unpack_from("<H", data, pos)[0]
                pos += 2
                relocs.append((off, seg))
    if pos + 8 > len(data):
        raise ValueError("PKLITE footer 截斷")
    g_ss, g_sp, g_cs, g_ip = struct.unpack_from("<hHhH", data, pos)
    footer_end = pos + 8
    warnings = ["MZ 表頭為重建值（minmem/maxmem 推估），"
                "非原檔逐位元組保證"]
    if psp_sig:
        warnings.append("含 PSP 簽名保護（PK/pk），解包後不保證可執行；"
                        "本工具只作靜態分析")
    # minmem 推估（AX 立即值）
    minmem = mz["minmem"]
    n = (ax_val << 4) + 0x100 - len(out)
    if n >= 0:
        minmem = (n + 0xF) >> 4
    maxmem = mz["maxmem"] or 0xFFFF
    if maxmem < minmem:
        maxmem = minmem
    overlay = data[mz["end_code"]:] if mz["end_code"] < len(data) else b""
    result = _build_mz(bytes(out), relocs, g_ss, g_sp, g_cs, g_ip,
                       minmem, maxmem, overlay)
    return result, {"packer": "PKLITE", "variant": det["variant"],
                    "extra": extra, "large": bool(large), "v120": v120,
                    "scramble_method": scramble_method,
                    "reloc_count": len(relocs),
                    "unpacked_code": len(out),
                    "cmpr_data_pos": cmpr_pos, "footer_end": footer_end,
                    "warnings": warnings}


def unpack_dos_packed(data):
    """DOS packer 靜態解包分派。回 (bytes, info)；
    偵測到但未實作者 raise 並明標原因。"""
    det = detect_dos_packer(data)
    if det is None:
        ne_det = detect_ne_packer(data)
        if ne_det:
            raise ValueError(f"{ne_det['name']} 僅偵測未解包"
                             f"（{ne_det['evidence']}；無公開完整格式）")
        raise ValueError("未偵測到 DOS packer（LZEXE/EXEPACK/PKLITE/"
                         "DIET 等入口指紋皆不符）")
    if det["name"] == "LZEXE":
        return unpack_lzexe(data)
    if det["name"] == "EXEPACK":
        return unpack_exepack(data)
    if det["name"] == "PKLITE":
        return unpack_pklite(data)
    raise ValueError(f"{det['name']} 僅偵測未解包（{det['evidence']}；"
                     "本輪未實作/無真樣本，明標）")


# --- MS 安裝壓縮 KWAJ/SZDD -------------------------------------------------

def detect_mscompress(data):
    """KWAJ/SZDD 偵測。回 dict 或 None。"""
    if data[:8] == b"KWAJ\x88\xf0\x27\xd1" and len(data) >= 14:
        method, off, flags = struct.unpack_from("<HHH", data, 8)
        return {"format": "KWAJ", "method": method, "data_pos": off,
                "flags": flags}
    if data[:8] == b"SZDD\x88\xf0\x27\x33" and len(data) >= 14:
        return {"format": "SZDD", "mode": chr(data[8]),
                "method": 2 if data[8] == 0x42 else "LZSS16",
                "data_pos": 14,
                "uncompressed_len": struct.unpack_from("<I", data, 10)[0]}
    return None


def _ms_lzss(data, expected_len=None):
    """MS LZSS（SZDD/KWAJ method2）：flag LSB-first，bit1=literal，
    match 12-bit 環形位置＋4-bit 長度+3，環形緩衝初始空白、
    起始位置 0xFEE（真 SZDD 樣本驗證）。"""
    ring = bytearray(b" " * 4096)
    cur = 0xFEE
    out = bytearray()
    i = 0
    while i < len(data) and (expected_len is None
                             or len(out) < expected_len):
        flags = data[i]
        i += 1
        for bit in range(8):
            if i >= len(data) or (expected_len is not None
                                  and len(out) >= expected_len):
                break
            if (flags >> bit) & 1:
                b = data[i]
                i += 1
                out.append(b)
                ring[cur] = b
                cur = (cur + 1) & 4095
            else:
                if i + 1 >= len(data):
                    raise ValueError("MS LZSS 串流截斷")
                b0, b1 = data[i], data[i + 1]
                i += 2
                pos = b0 | ((b1 & 0xF0) << 4)
                for k in range((b1 & 0xF) + 3):
                    b = ring[(pos + k) & 4095]
                    out.append(b)
                    ring[cur] = b
                    cur = (cur + 1) & 4095
    if expected_len is not None:
        del out[expected_len:]
    return bytes(out)


class _MsbBitReader:
    """MSB-first 位元流（KWAJ LZ+Huffman）。"""

    def __init__(self, data):
        self.data, self.pos, self.bitpos = data, 0, 0
        self.eof = False

    def getbits(self, n):
        v = 0
        for _ in range(n):
            if self.pos >= len(self.data):
                self.eof = True
                return v
            v = (v << 1) | ((self.data[self.pos] >> (7 - self.bitpos)) & 1)
            self.bitpos += 1
            if self.bitpos == 8:
                self.bitpos = 0
                self.pos += 1
        return v


def _ms_canonical(lengths):
    maxlen = max(lengths) if lengths else 0
    bl = [0] * (maxlen + 1)
    for ln in lengths:
        if ln:
            bl[ln] += 1
    code = 0
    nextcode = [0] * (maxlen + 1)
    for bits in range(1, maxlen + 1):
        code = (code + bl[bits - 1]) << 1
        nextcode[bits] = code
    table = {}
    for sym, ln in enumerate(lengths):
        if ln:
            table[(ln, nextcode[ln])] = sym
            nextcode[ln] += 1
    return table, maxlen


def _ms_read_tree(br, nsym, enctype):
    if enctype == 0:
        n = max(1, (nsym - 1).bit_length())
        lengths = [n] * nsym
    elif enctype == 1:
        lengths = [br.getbits(4)]
        for _ in range(1, nsym):
            if br.getbits(1) == 0:
                lengths.append(lengths[-1])
            elif br.getbits(1) == 0:
                lengths.append(lengths[-1] + 1)
            else:
                lengths.append(br.getbits(4))
    elif enctype == 2:
        lengths = [br.getbits(4)]
        for _ in range(1, nsym):
            n = br.getbits(2)
            lengths.append(br.getbits(4) if n == 3
                           else lengths[-1] + n - 1)
    elif enctype == 3:
        lengths = [br.getbits(4) for _ in range(nsym)]
    else:
        raise ValueError(f"KWAJ Huffman enctype {enctype} 未知")
    if any(ln < 0 or ln > 15 for ln in lengths):
        raise ValueError("KWAJ Huffman 碼長異常")
    return _ms_canonical(lengths)


def _ms_decode_sym(br, tree):
    table, maxlen = tree
    code = 0
    for length in range(1, maxlen + 1):
        code = (code << 1) | br.getbits(1)
        if br.eof:
            raise EOFError
        if (length, code) in table:
            return table[(length, code)]
    raise ValueError("KWAJ Huffman code 異常")


def _ms_lzhuff(data, expected_len=None):
    """KWAJ method3 LZ+Huffman：5 組 Huffman 樹、4096 環形緩衝
    初始空白。無長度欄時以串流耗盡為止（尾端不完整符號捨棄）。"""
    br = _MsbBitReader(data)
    enctypes = [br.getbits(4) for _ in range(5)]
    br.getbits(4)
    nsyms = (16, 16, 32, 64, 256)
    trees = [_ms_read_tree(br, nsyms[i], enctypes[i]) for i in range(5)]
    ring = bytearray(b" " * 4096)
    cur = 0
    out = bytearray()

    def emit(b):
        nonlocal cur
        ring[cur] = b
        cur = (cur + 1) & 4095
        out.append(b)

    curr = 0
    while not br.eof and (expected_len is None
                          or len(out) < expected_len):
        if len(out) > 64 * 1024 * 1024:
            raise ValueError("KWAJ 解壓輸出異常過大")
        try:
            v = _ms_decode_sym(br, trees[curr])
        except (EOFError, ValueError):
            break
        if v != 0:
            try:
                x = _ms_decode_sym(br, trees[3])
            except (EOFError, ValueError):
                break
            dist = (x << 6) | br.getbits(6)
            start = (cur - dist) & 4095
            for k in range(v + 2):
                emit(ring[(start + k) & 4095])
            curr = 0
        else:
            try:
                x = _ms_decode_sym(br, trees[2])
            except (EOFError, ValueError):
                break
            if x != 31:
                curr = 1
            for _ in range(x + 1):
                try:
                    emit(_ms_decode_sym(br, trees[4]))
                except (EOFError, ValueError):
                    break
    if expected_len is not None:
        del out[expected_len:]
    return bytes(out)


def decompress_mscompress(data):
    """KWAJ/SZDD 靜態解壓。回 (bytes, info)。
    KWAJ method：0=none、1=XOR FF、2=LZSS、3=LZ+Huffman；
    4=MSZIP 未實作（明標）。SZDD mode A/B=LZSS。"""
    det = detect_mscompress(data)
    if det is None:
        raise ValueError("不是 KWAJ/SZDD 安裝壓縮檔")
    expected = det.get("uncompressed_len")
    if det["format"] == "KWAJ" and det["flags"] & 1 \
            and len(data) >= 18:
        expected = struct.unpack_from("<I", data, 14)[0]
    payload = data[det["data_pos"]:]
    method = det["method"]
    if method == 0:
        out = payload[:expected] if expected else payload
    elif method == 1:
        out = bytes(b ^ 0xFF for b in
                    (payload[:expected] if expected else payload))
    elif method == 2 or method == "LZSS16":
        out = _ms_lzss(payload, expected)
    elif method == 3:
        out = _ms_lzhuff(payload, expected)
    elif method == 4:
        raise ValueError("KWAJ method4 MSZIP 未實作（明標）")
    else:
        raise ValueError(f"KWAJ method {method} 未知")
    if expected is not None and len(out) != expected:
        raise ValueError(f"MS 解壓長度 {len(out)} != 預期 {expected}")
    info = dict(det)
    info["uncompressed_size"] = len(out)
    info["expected_len"] = expected
    return out, info


def detect_packers(data, sections=None):
    """回 [{name, evidence}]；sections 為 PE 節名 list（可 None）。"""
    found = {}

    def add(name, evidence):
        if name not in found:
            found[name] = {"name": name, "evidence": evidence}

    # 第二十四輪 D：入口指紋偵測（取代單靠表頭簽名；DIET 簽名
    # 證據不足已移除，改指紋）＋NE packer 偵測
    _dos = detect_dos_packer(data)
    if _dos:
        add(_dos["name"], _dos["evidence"]
            + ("（可靜態解包）" if _dos["unpackable"] else "（僅偵測）"))
    _ne = detect_ne_packer(data)
    if _ne:
        add(_ne["name"], _ne["evidence"] + "（僅偵測未解包）")
    if sections:
        for s in sections:
            key = s.lower()
            if key.startswith("upx"):
                add("UPX", f"區段名 {s}")
            elif key in _PACKER_SECTIONS:
                add(_PACKER_SECTIONS[key], f"區段名 {s}")
    head = data[:65536]
    for needle, name in _PACKER_STRINGS:
        if needle in head:
            add(name, f"簽名字串 {needle.decode('latin1')!r}")
    if b"UPX!" in data[:4096]:
        add("UPX", "UPX! 魔數（前 4KB）")
    # ELF UPX：l_info/p_info（ELF 佈局，僅解析報告）
    if data[:4] == b"\x7fELF":
        j = data.find(b"UPX!")
        if j >= 4:
            add("UPX", f"ELF UPX! 魔數 @{j:#x}（l_info 佈局）")
    return list(found.values())


def parse_upx_elf_info(data):
    """ELF UPX l_info/p_info 解析（僅報告，不解包 ELF）。
    l_info: checksum(4) magic UPX!(4) l_lsize(2) l_version(1) l_format(1)
    p_info: p_progid(4) p_filesize(4) p_blocksize(4)，其後 b_info 塊鏈。"""
    if data[:4] != b"\x7fELF":
        return None
    j = data.find(b"UPX!")
    if j < 4 or j + 8 + 12 > len(data):
        return None
    l_lsize, l_version, l_format = struct.unpack_from("<HBB", data, j + 4)
    p_progid, p_filesize, p_blocksize = struct.unpack_from(
        "<III", data, j + 8)
    return {"l_info_off": j - 4, "l_lsize": l_lsize,
            "l_version": l_version, "l_format": l_format,
            "p_progid": p_progid, "p_filesize": p_filesize,
            "p_blocksize": p_blocksize}



# --- 格式掃描器 -------------------------------------------------------------
def _scan_pe(data):
    """PE 表頭/區段/import DLL 名（靜態）。回 dict 或 None。"""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    off = struct.unpack_from("<I", data, 0x3C)[0]
    if off + 24 > len(data) or data[off:off + 4] != b"PE\x00\x00":
        return None
    machine, nsec = struct.unpack_from("<HH", data, off + 4)
    characteristics = struct.unpack_from("<H", data, off + 22)[0]
    opt_size = struct.unpack_from("<H", data, off + 20)[0]
    opt = off + 24
    magic = struct.unpack_from("<H", data, opt)[0] if opt + 2 <= len(data) \
        else 0
    is64 = magic == 0x20B
    dd_base = opt + (112 if is64 else 96)
    sections = []
    sec_off = opt + opt_size
    for i in range(nsec):
        p = sec_off + i * 40
        if p + 40 > len(data):
            break
        name = data[p:p + 8].split(b"\x00")[0].decode("latin1", "replace")
        vsize, vaddr, raw_size, raw_ptr = struct.unpack_from(
            "<IIII", data, p + 8)
        sections.append({"name": name, "vaddr": vaddr, "vsize": vsize,
                         "raw_size": raw_size, "raw_ptr": raw_ptr})
    imports = []

    def rva_to_off(rva):
        for s in sections:
            if s["vaddr"] <= rva < s["vaddr"] + max(s["vsize"],
                                                    s["raw_size"]):
                return s["raw_ptr"] + (rva - s["vaddr"])
        return None

    if dd_base + 16 <= len(data):
        imp_rva, _imp_size = struct.unpack_from("<II", data, dd_base + 8)
        p = rva_to_off(imp_rva) if imp_rva else None
        guard = 0
        while p is not None and p + 20 <= len(data) and guard < 256:
            guard += 1
            fields = struct.unpack_from("<IIIII", data, p)
            if not any(fields):
                break
            name_off = rva_to_off(fields[3])
            if name_off is not None:
                end = data.find(b"\x00", name_off)
                if end > name_off:
                    imports.append(data[name_off:end].decode(
                        "latin1", "replace"))
            p += 20
    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": [s["name"] for s in sections],
            "imports": imports}


def scan_format_bytes(data, filename="", _depth=0):
    """格式掃描：VB 版本/p-code/native/非 VB/UPX/DLL-OCX-VBX（NE/PE）。
    只靜態讀表頭/import/特徵，不執行。native/p-code 僅 VB1-3
    （NE+VBRUN 架構即 p-code）與 VB5/6 import 層級判定；VB5/6
    native vs p-code 無樣本驗證，明標未判定。"""
    ext = os.path.splitext(filename)[1].lower()
    out = {"file": filename, "size": len(data), "format": "unknown",
           "vb_version": None, "code_kind": None, "is_dll": False,
           "is_vbx": False, "is_ocx": False, "upx": False,
           "packers": [], "upx_info": None, "upx_error": None,
           "unpacked_scan": None,
           "imports": [], "evidence": []}
    # packer 偵測（簽名/節名；UPX 不支援 NE/Win16 封裝）
    _pe_info = _upx_pe_info(data)
    out["packers"] = detect_packers(
        data, [s["name"] for s in _pe_info["sections"]]
        if _pe_info else None)
    if any(p["name"] == "UPX" for p in out["packers"]):
        out["upx"] = True
    for _p in out["packers"]:
        out["evidence"].append(f"packer 偵測 {_p['name']}（{_p['evidence']}）")
    _ms = detect_mscompress(data)
    if _ms is not None and _depth < 3:
        out["format"] = _ms["format"]
        out["evidence"].append(
            f"MS 安裝壓縮 {_ms['format']} method={_ms['method']}")
        try:
            _inner, _ms_info = decompress_mscompress(data)
            _sub = scan_format_bytes(_inner, filename, _depth + 1)
            out["unpacked_scan"] = _sub
            out["evidence"].append(
                f"已靜態解壓 {_ms_info['uncompressed_size']} B 後掃描："
                f"{_sub['format']}"
                + (f" VB{_sub['vb_version']}" if _sub["vb_version"] else ""))
            if _sub["vb_version"] is not None:
                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")
        return out
    frm_ver = detect_binary_frm(data)
    if frm_ver:
        out.update(format="binary-frm", vb_version=frm_ver,
                   code_kind="form-design-only")
        out["evidence"].append(f"二進位表單魔數 VB{frm_ver}")
        return out
    head = data[:64].decode("latin1", "replace")
    if head.lstrip().startswith("VERSION") and "Begin " in \
            data[:4096].decode("latin1", "replace"):
        out.update(format="text-frm", code_kind="form-design-only")
        out["evidence"].append("文字 FRM（VERSION/Begin）")
        return out
    if data[:4] == b"\x7fELF":
        out["format"] = "ELF"
        out["evidence"].append("ELF 魔數（非 VB）")
        _elf = parse_upx_elf_info(data)
        if _elf:
            out["upx_info"] = {"elf_l_info": _elf}
            out["evidence"].append(
                f"UPX ELF l_info@{_elf['l_info_off']:#x} "
                f"l_version={_elf['l_version']} l_format={_elf['l_format']} "
                f"p_filesize={_elf['p_filesize']}（ELF 解包未實作）")
        return out
    if data[:2] != b"MZ":
        out["evidence"].append("非 MZ/FRM/ELF（非 VB 或未知）")
        return out
    pe = _scan_pe(data)
    if pe:
        out.update(format="PE", is_dll=pe["is_dll"],
                   imports=pe["imports"])
        out["evidence"].append(
            f"PE{'64' if pe['is64'] else '32'} 區段 {pe['sections']}")
        if any(s.upper().startswith("UPX") for s in pe["sections"]):
            out["upx"] = True
            out["evidence"].append("UPX 區段名")
        upper = [s.upper() for s in pe["imports"]]
        for dll, ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5),
                         ("VB40032.DLL", 4), ("VB40016.DLL", 4)):
            if dll in upper:
                out["vb_version"] = ver
                out["code_kind"] = "vb5/6 未判定 native/p-code（無樣本）" \
                    if ver >= 5 else "p-code（VB4 runtime 架構）"
                out["evidence"].append(f"import {dll}")
                break
        if ext == ".ocx":
            out["is_ocx"] = True
            out["evidence"].append("副檔名 .ocx（PE DLL）")
        if out["upx"] and _depth < 3:
            # UPX PE 自動靜態解包後再掃描（VB5/6 import 在封裝層不可見）
            try:
                _unpacked, _info = unpack_upx_pe(data)
                _sub = scan_format_bytes(_unpacked, filename, _depth + 1)
                out["unpacked_scan"] = _sub
                _ph = _info["pack_header"]
                out["upx_info"] = {
                    "method": _ph["method_name"], "filter": _ph["filter"],
                    "format": _ph["format_name"],
                    "upx_version_str": _ph["upx_version_str"],
                    "import_dlls": _info["import_dlls"],
                    "reloc_count": _info["reloc_count"],
                    "warnings": _info["warnings"]}
                out["evidence"].append(
                    f"UPX 已靜態解包（{_ph['method_name']} "
                    f"filter=0x{_ph['filter']:02x}）後掃描")
                if _sub["vb_version"] is not None:
                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["imports"] = _sub["imports"]
                    out["evidence"].append(
                        f"解包後 import {_sub['imports']} "
                        f"-> VB{_sub['vb_version']}")
                elif _sub["imports"]:
                    out["imports"] = _sub["imports"]
            except Exception as _exc:
                out["upx_error"] = str(_exc)
                out["evidence"].append(f"UPX 解包失敗：{_exc}")
        if out["vb_version"] is None:
            out["evidence"].append("PE 無 VB runtime import（非 VB）")
        return out
    # NE / DOS
    try:
        ne = NEFile(data, filename)
    except Exception as exc:
        out["format"] = "MZ/DOS"
        out["evidence"].append(f"MZ 但非 NE/PE（{exc}）")
        _dos = detect_dos_packer(data)
        if _dos and _dos["unpackable"] and _depth < 3:
            try:
                _unpacked, _info = unpack_dos_packed(data)
                _sub = scan_format_bytes(_unpacked, filename, _depth + 1)
                out["unpacked_scan"] = _sub
                out["evidence"].append(
                    f"{_dos['name']} 已靜態解包"
                    f"（reloc {_info['reloc_count']}、"
                    f"code {_info['unpacked_code']} B）後掃描："
                    f"{_sub['format']}")
            except Exception as _exc:
                out["evidence"].append(f"{_dos['name']} 解包失敗：{_exc}")
        elif _dos:
            out["evidence"].append(
                f"{_dos['name']} 僅偵測未解包（本輪未實作/無真樣本）")
        return out
    out["format"] = "NE"
    out["is_dll"] = bool(ne.flags & 0x8000)
    out["imports"] = list(ne.imported_modules)
    out["evidence"].append(
        f"NE flags={ne.flags:04x} resident={ne.resident_name}")
    ver, runtime = detect_vb_version(ne.imported_modules)
    if ver:
        out["vb_version"] = ver
        out["code_kind"] = "p-code"
        out["evidence"].append(f"import {runtime}")
    elif runtime:
        out["evidence"].append(f"import {runtime}（其他 VB 版，未支援）")
    if ext == ".vbx":
        out["is_vbx"] = True
        out["evidence"].append("副檔名 .vbx（NE DLL 自訂控制項）")
    if ne.resident_name.upper() in ("VBRUN100", "VBRUN200", "VBRUN300"):
        out["vb_version"] = int(ne.resident_name[-3]) \
            if ne.resident_name[-3].isdigit() else None
        out["code_kind"] = "runtime-dll"
        out["evidence"].append("VB runtime 本體（非使用者程式）")
    if out["vb_version"] is None and not out["is_vbx"]:
        out["evidence"].append("NE 無 VBRUN import（非 VB）")
    if out["packers"]:
        _ne_det = detect_ne_packer(data)
        if _ne_det:
            out["evidence"].append(
                f"NE packer {_ne_det['name']} 僅偵測未解包"
                "（無公開完整格式，見第二十四輪 D 報告）")
        else:
            out["evidence"].append(
                "packer 特徵可能在 DOS stub/字串，NE 本體未判定封裝")
    return out


def scan_format(path):
    with open(path, "rb") as fh:
        return scan_format_bytes(fh.read(), os.path.basename(path))


def render_scan(scan):
    lines = [f"檔案：{scan['file']}（{scan['size']} B）",
             f"格式：{scan['format']}"
             + (" DLL" if scan["is_dll"] else "")
             + (" VBX" if scan["is_vbx"] else "")
             + (" OCX" if scan["is_ocx"] else ""),
             f"VB 版本：{scan['vb_version'] or '非 VB/未判定'}",
             f"程式碼型態：{scan['code_kind'] or '—'}",
             f"UPX：{'是（已靜態解包後掃描）' if scan['upx'] and scan.get('unpacked_scan') else '是（偵測到特徵；解包失敗：' + str(scan.get('upx_error')) + '）' if scan['upx'] and scan.get('upx_error') else '是（偵測到特徵）' if scan['upx'] else '否'}"]
    if scan.get("packers"):
        lines.append("packer：" + "、".join(
            f"{p['name']}（{p['evidence']}）" for p in scan["packers"]))
    if scan["imports"]:
        lines.append("imports：" + ", ".join(scan["imports"][:20]))
    lines.append("證據：" + "；".join(scan["evidence"]))
    return "\n".join(lines)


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
    ap.add_argument("--export-project", metavar="DIR",
                    help="專案匯出目錄（VB2/VB3: .MAK+文字.FRM+.FRX+.BAS；"
                         "VB1: VB6 .vbp/.frm/.frx/.bas；附復原報告.md）")
    ap.add_argument("--scan", action="store_true",
                    help="格式掃描（VB版本/p-code/native/非VB/UPX自動解包/"
                         "packer偵測/DLL-OCX-VBX）")
    ap.add_argument("--unpack-upx", metavar="OUT",
                    help="UPX PE 靜態解包輸出到 OUT（原檔不動、不執行）")
    ap.add_argument("--unpack-dos", metavar="OUT",
                    help="DOS packer（LZEXE/EXEPACK/PKLITE）靜態解包"
                         "輸出到 OUT（原檔不動、不執行）")
    ap.add_argument("--expand-ms", metavar="OUT",
                    help="KWAJ/SZDD 安裝壓縮檔靜態解壓輸出到 OUT")
    ap.add_argument("--frm-to-text", metavar="DIR",
                    help="散裝二進位 .FRM（VB1-3）轉文字 .FRM 輸出目錄")
    args = ap.parse_args(argv)
    if args.unpack_upx:
        with open(args.exe, "rb") as _fh:
            _data = _fh.read()
        try:
            _unpacked, _info = unpack_upx_pe(_data)
        except Exception as _exc:
            print(f"UPX 解包失敗：{_exc}", file=sys.stderr)
            return 2
        with open(args.unpack_upx, "wb") as _fh:
            _fh.write(_unpacked)
        _ph = _info["pack_header"]
        print(f"UPX 解包完成：{_ph['format_name']} {_ph['method_name']} "
              f"filter=0x{_ph['filter']:02x} -> {args.unpack_upx}"
              f"（{len(_unpacked)} B）")
        print(render_scan(scan_format_bytes(
            _unpacked, os.path.basename(args.unpack_upx))))
        for _w in _info["warnings"]:
            print(f"警告：{_w}", file=sys.stderr)
        return 0
    if args.unpack_dos or args.expand_ms:
        with open(args.exe, "rb") as _fh:
            _data = _fh.read()
        _out_path = args.unpack_dos or args.expand_ms
        try:
            if args.unpack_dos:
                _unpacked, _info = unpack_dos_packed(_data)
                _label = f"{_info['packer']} 解包"
            else:
                _unpacked, _info = decompress_mscompress(_data)
                _label = f"{_info['format']} 解壓"
        except Exception as _exc:
            print(f"解包/解壓失敗：{_exc}", file=sys.stderr)
            return 2
        with open(_out_path, "wb") as _fh:
            _fh.write(_unpacked)
        print(f"{_label}完成 -> {_out_path}（{len(_unpacked)} B）")
        print(render_scan(scan_format_bytes(
            _unpacked, os.path.basename(_out_path))))
        for _w in _info.get("warnings", []):
            print(f"警告：{_w}", file=sys.stderr)
        return 0
    if args.scan:
        print(render_scan(scan_format(args.exe)))
        return 0
    with open(args.exe, "rb") as _fh:
        _head = _fh.read()
    # 第二十三輪 D：.vbx/.ocx/.dll 直接餵入出控制項/ActiveX 報告
    _ext = os.path.splitext(args.exe)[1].lower()
    if _ext in (".vbx", ".ocx", ".dll"):
        _base = os.path.basename(args.exe)
        _pe = analyze_pe_dll_bytes(_head, _base)
        if _pe is not None:
            print(render_pe_dll(_pe))
            return 0
        try:
            _vbx = analyze_vbx_bytes(_head, _base)
        except Exception:
            _vbx = None
        if _vbx is not None:
            print(render_vbx(_vbx))
            return 0
        print("無法辨識的 DLL/OCX/VBX 格式", file=sys.stderr)
        return 2
    if detect_binary_frm(_head) is not None:
        _out = args.frm_to_text or args.export_project or "."
        _res = convert_binary_frm(
            _head, _out,
            os.path.splitext(os.path.basename(args.exe))[0])
        print(f"二進位表單 VB{_res['vb_version']} -> "
              f"{_out}/{_res['file']}"
              + (f" + {_res['frx']}" if _res["frx"] else "")
              + f"（控制項 {_res['controls']}，屬性真名 "
              f"{_res['exported_named']}/{_res['parsed_props']}，"
              "復原報告.md 已附）")
        return 0
    if args.frm_to_text:
        print("輸入不是 VB1-3 二進位表單，未轉換", file=sys.stderr)
        return 2
    if _upx_pe_info(_head) is not None:
        # PE（VB4-6/非 VB）非 NE 解碼管線；UPX 封裝先自動解包再掃描
        _scan = scan_format_bytes(_head, os.path.basename(args.exe))
        print(render_scan(_scan))
        print("（PE 檔不在 VB1-3 NE 解碼範圍；UPX 封裝可用 "
              "--unpack-upx OUT 取出解包後檔案）")
        return 0
    vb_version = None if args.vb_version == "auto" else int(args.vb_version)
    report = analyze(args.exe, args.runtime, args.module, args.proc,
                     vb_version=vb_version)
    if report.get("runtime_warning"):
        print(f"警告：{report['runtime_warning']}"
              "（程序未解碼；請以 --runtime 指定對應 vbrun dll）",
              file=sys.stderr)
    if args.export_project:
        _st = export_project(args.exe, report, args.export_project)
        print(f"專案匯出 VB{_st['vb_version']} -> {args.export_project}/"
              f"{_st['project_file']}（表單 {_st['forms']}、BAS "
              f"{_st['modules_bas']}、控制項 {_st['controls']}、屬性真名 "
              f"{_st['exported_named']}/{_st['parsed_props']}、程序 "
              f"{_st['procs_exported']}/{_st['procs']}，復原報告.md 已附）")
        if not args.out:
            return 0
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
