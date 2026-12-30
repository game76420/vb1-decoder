#!/usr/bin/env python3
"""v34 B 編輯 part3: 轉傳傳播推定 + F 層 MhPeekByte/MhPokeByte。"""
import os
P = os.path.join(os.path.dirname(__file__), "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:80])
    s = s.replace(old, new)

# F 層 Mh 兩支 (MUSCLE.VBX 本體靜態反組譯, work_v34 probe_muscle.log)
rep('''    # MhPeekByte/MhPokeByte 無 DLL 本體、公開原型未驗證，
    # 不入表（維持未解，不以外部知識灌分）。''',
'''    # MhPeekByte/MhPokeByte 於第三十四輪 B 入 F 層（見下）。''')
rep('''    'qpro200|sortt2|6': ('I2,I2,A4,I2,I2,I2', 1, 'F'),
}''',
'''    'qpro200|sortt2|6': ('I2,I2,A4,I2,I2,I2', 1, 'F'),
    # 第三十四輪 B：MhPeekByte/MhPokeByte 本體在語料內
    # MUSCLE.VBX（MicroHelp Muscle，兩版：WIZFMT30 1993 版
    # ord222/224、DISKERS 版 ord384/386）靜態反組譯
    # （work_v34/b_sig_declare/probe_muscle.log，只反組譯
    # 不執行）：共用本體 bl=1 PeekByte/3 PokeByte，
    # [bp+8]=segment（mov %es）、[bp+6]=offset（mov %bx），
    # Peek lret4 回 es:[bx] byte（ah 清零）、Poke 路徑
    # [bp+0xa]=值 word 寫 es:[bx]、lret6。引數序
    # Peek(ByVal seg%, ByVal off%) As Integer、
    # Poke(ByVal value%, ByVal seg%, ByVal off%)。
    # ViaPrint w12 區塊差 46/54（表頭 30=align2(12+17)
    # +8*nargs）獨立吻合 nargs 2/3。Lib 名 mhelp.vbx 與
    # MUSCLE.VBX 同廠同函數名（INP/OUT 本體亦同形），
    # 型別仍屬 F 層推定與證實分開計。
    'mhelp|mhpeekbyte|2': ('I2,I2', 1, 'F'),
    'mhelp|mhpokebyte|3': ('I2,I2,I2', 1, 'F'),
}''')

# 轉傳傳播推定後處理
rep('''            _sig["text"] = _vb23_signature_text(label, _sig)
            proc_signature[(seg_idx, i)] = _sig
    # 外部描述子呼叫目標名''',
'''            _sig["text"] = _vb23_signature_text(label, _sig)
            proc_signature[(seg_idx, i)] = _sig
    # 第三十四輪 B：轉傳傳播推定（與證實/既有推定層分開計，
    # 併入合併推定欄位並明標來源）。未完整程序參數以
    # LOAD_LOCAL_LONG 直接作 CALL_PROC 引數（引數框建構
    # load 數=nargs 可定位置）、被呼叫端該位置型別證實時，
    # 參數型別以被呼叫端型別推定（編譯器型別不符會插
    # 轉換/temp，無轉換直傳為證據）。GT 驗證（sig34 full
    # 程序同法）：被呼叫端證實 10 處全吻合、0 誤判
    # （work_v34/b_sig_declare/analyze_fwd.py）。
    _desc_owner = seg3info.get("desc_owner") or {}
    for _d in seg_data:
        _seg = _d["seg"]["index"]
        _descs = (seg3info["modules"].get(_seg) or {}).get(
            "procs") or []
        _dmap = {x["code_off"]: x for x in _descs}
        for _i, _proc in enumerate(_d["procs"]):
            _sig = proc_signature.get((_seg, _i))
            if not _sig or _sig.get("types_proven") or \\
                    not _sig.get("nparam"):
                continue
            _desc = _dmap.get(_proc["start"])
            if not _desc:
                continue
            _imgs = _vb28_tpls.get(_desc["words"][10], []) \\
                if len(_desc["words"]) > 10 else []
            if not _imgs:
                continue
            _img = _imgs[0]
            _n = _sig["nparam"]
            _types = [None] * _n
            for _pos, _prm in enumerate(_sig["params"]):
                if _prm.get("proven"):
                    _types[_pos] = _prm.get("type")
            if _sig.get("types_combined_inferred"):
                for _pos, _t in enumerate(
                        _sig["types_combined_inferred"]):
                    if _types[_pos] and _types[_pos] != _t:
                        _types = None
                        break
                    _types[_pos] = _t
                if _types is None:
                    continue
            _ins = _proc["insns"]
            _ok = True
            for _k, _insn in enumerate(_ins):
                if _insn.get("mnemonic") != "LOAD_LOCAL_LONG":
                    continue
                _ops = _insn.get("operands") or []
                if not _ops or _ops[0] < 4 or \\
                        _ops[0] - 4 + 2 > len(_img):
                    continue
                _fr = struct.unpack_from(
                    "<h", _img, _ops[0] - 4)[0]
                if not (6 <= _fr <= 400 and _fr % 2 == 0):
                    continue
                _offs = [_p.get("frame_offset")
                         for _p in _sig["params"]]
                if _fr in _offs:
                    _pos = _offs.index(_fr)
                elif _sig.get("frame_bytes") is None and \\
                        (_desc["words"][7] >> 8) % 2 == 0:
                    _pos = _n - 1 - (_fr - 6) // 4
                    if not (0 <= _pos < _n):
                        continue
                else:
                    continue
                _j = _k + 1
                _loads = 0
                while _j < len(_ins) and _j <= _k + 12 and \\
                        (_ins[_j].get("mnemonic") or "") in (
                            "LOAD_LOCAL_LONG", "LOAD_GLOBAL_ADDR",
                            "LOAD_GLOBAL_ADDR_B", "LOAD_DESC_ADDR",
                            "PUSH_0B", "PUSH_1", "PUSH_2",
                            "STORE_LOCAL_ADDR",
                            "LOAD_GLOBAL_INT_DEREF",
                            "LOAD_LOCAL_INT_B", "PUSH_IMM16",
                            "TAG_INT", "ARG_FRAME_STORE_C"):
                    if (_ins[_j].get("mnemonic") or "").startswith(
                            ("LOAD_LOCAL_LONG", "LOAD_GLOBAL_ADDR")):
                        _loads += 1
                    _j += 1
                if _j >= len(_ins) or \\
                        (_ins[_j].get("mnemonic") or "") not in (
                            "CALL_PROC", "CALL_DESC", "CALL_PROC_C"):
                    continue
                _cops = _ins[_j].get("operands") or []
                if len(_cops) < 2:
                    continue
                _nargs, _target = _cops[0], _cops[1]
                _owner = _desc_owner.get(_target)
                if not _owner:
                    continue
                _csig = proc_signature.get(_owner)
                if not _csig:
                    continue
                if _loads + 1 == _nargs:
                    _argpos = _nargs - 1 - _loads
                elif _nargs == 1:
                    _argpos = 0
                else:
                    continue
                if _argpos >= len(_csig.get("params", [])):
                    continue
                _cprm = _csig["params"][_argpos]
                if not _cprm.get("proven") or not _cprm.get("type"):
                    continue
                if _types[_pos] and _types[_pos] != _cprm["type"]:
                    _ok = False
                    break
                _types[_pos] = _cprm["type"]
            if _ok and all(_types) and \\
                    not _sig.get("complete_combined_inferred"):
                _sig["types_combined_inferred"] = list(_types)
                _sig["complete_combined_inferred"] = bool(
                    _sig.get("kind") == "Sub"
                    or _sig.get("return_type"))
                for _prm, _t in zip(_sig["params"], _types):
                    _prm["type_combined_inferred"] = _t
                _sig["source"] += (
                    "；轉傳傳播型別推定（參數直傳被呼叫端"
                    "證實型別位置，推定明標，不計證實）")
    # 外部描述子呼叫目標名''')

open(P, "w", encoding="utf-8").write(s)
print("part3 ok")
