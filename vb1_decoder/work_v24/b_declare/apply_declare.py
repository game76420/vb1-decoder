import re
src=open('vb1_decoder.py',encoding='utf-8').read()
def rep(old,new):
    global src
    assert old in src, old[:80]
    src=src.replace(old,new,1)

# 1) ext scan variant w27=0x102
rep('''        elif (w[7] & 0xFF) == 0x0C and w[27] == 0x0100 \\
                and w[6] in _VB23_EXT_W6 and w[11] == w[10]:''',
'''        elif (w[7] & 0xFF) == 0x0C and w[27] in (0x0100, 0x0102) \\
                and w[6] in _VB23_EXT_W6 and w[11] == w[10]:
            # 第二十四輪 B：w27=0x0102 變體（WallpaperManager 6 筆，
            # w18=6/w26=4；全 147 支放寬判準僅此 6 筆，無假陽性）''')

# 2) pool parser: path dll names + .exe/.drv/.vbx
rep('''            if not all(c.isalnum() or c in "._" for c in name):
                break
            link = struct.unpack_from("<H", blob, pos + 1 + ln)[0]
            is_dll = name.endswith(".") or ".dll" in name.lower()''',
'''            if not all(c.isalnum() or c in "._\\\\:" for c in name):
                break
            link = struct.unpack_from("<H", blob, pos + 1 + ln)[0]
            # 第二十四輪 B：DLL 名亦有 .exe/.drv/.vbx 與完整路徑形
            # （gdi.exe、c:\\\\test\\\\mhelp.vbx，ViaPrint 池截斷根因）
            _low = name.lower()
            is_dll = (name.endswith(".") or ".dll" in _low
                      or ".exe" in _low or ".drv" in _low
                      or ".vbx" in _low or "\\\\" in name
                      or ":" in name)''')

# 3) declare mapping rewrite: header comment + ext_by_w23 group
rep('''    # Declare：池函式 + 外部描述子；link=w23 對應（非零 link 全數吻合
    # 已證實），其餘描述子→函式名對應未驗證，明標不冒充。
    ext_recs = seg3info["ext_records"]
    ext_by_w23 = {}
    for off, w in ext_recs.items():
        if w[23]:
            ext_by_w23.setdefault(w[23], off)''',
'''    # Declare：池函式 + 外部描述子。第二十四輪 B 破解對應鍵：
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
                _sym_dll[_sym] = _rec["name"]''')

# 4) w12 nargs guess with dll-name-length base table
rep('''    _w12_nargs = {}
    for _offs in _by_module.values():
        _offs.sort(key=lambda o: ext_recs[o][12])
        for _a, _b in zip(_offs, _offs[1:]):
            _diff = ext_recs[_b][12] - ext_recs[_a][12]
            if _diff >= 22 and (_diff - 22) % 8 == 0:
                _w12_nargs[_a] = (_diff - 22) // 8''',
'''    # 第二十四輪 B：w12 區塊 = 表頭（依 DLL 名長）+ 8B/引數。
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
            if _base is not None and 0 < _diff <= 300 \\
                    and (_diff - _base) % 8 == 0 \\
                    and 0 <= (_diff - _base) // 8 <= 20:
                _w12_nargs[_a] = (_diff - _base) // 8''')
rep('''        # w12 區塊差公式全語料驗證 ok49/bad34（41% 錯誤），不採用；
        # _w12_nargs 僅保留於 ext_descriptors 供對照，不入簽名。''',
'''        # w12 推定 nargs 僅在無呼叫點時入簽名並明標推定（見上）。''')

# 5) declares loop rewrite
old_start = src.index('    declares = []\n    declare_name_by_desc = {}')
old_end = src.index('    ext_descriptors = []')
new_block = '''    declares = []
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
            nargs_src = "呼叫點 operand（證實）" if nargs is not None \\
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
                             f"Lib \\"{dll_name}\\" ({arg_str}){ret}")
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
                             f"Lib \\"{dll_name}\\" (...){ret}"
                             "（參數個數未解）")
                complete = False
                evidence = ("名稱/Lib 符號偏移鍵；Function/Sub+回傳型別 "
                            "ext w6；nargs 無呼叫點/w12 證據，未解")
            else:
                signature = (f"Declare Function/Sub {fn['name']} "
                             f"Lib \\"{dll_name}\\""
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
'''
src = src[:old_start] + new_block + src[old_end:]

# 6) ext_descriptors name_source
rep('''            "name": declare_name_by_desc.get(off),
            "name_source": ("link=w23 對應池函式名"
                            if off in declare_name_by_desc else
                            "未對應（函式名對應未驗證）"),''',
'''            "name": declare_name_by_desc.get(off),
            "dll": _sym_dll.get(w[20]),
            "name_source": ("符號偏移鍵 w23=90+池偏移（證實）"
                            if off in declare_name_by_desc else
                            "未對應（池無此符號）"),''')

open('vb1_decoder.py','w',encoding='utf-8').write(src)
print('ok')
