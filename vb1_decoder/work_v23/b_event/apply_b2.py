#!/usr/bin/env python3
import os,re
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,"vb1_decoder.py");src=open(p,encoding="utf-8").read()
start=src.index('            for i2 in range(len(r["stream"]) - 3):')
end=src.index('        # 第十四輪 D：選單階層')
new='''            # 第二十三輪 B：事件尾段 ff<count>+處理器陣列（index=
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
        if _s >= 48 and blob[_s - 48:_s - 46] == b"\\xff\\x17":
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
'''
src=src[:start]+new+src[end:]
# docstring update
src=src.replace('''    事件參照 = 串流中 ff<event_index> <proc_desc_off+1 u16>；
    選單事件 ff01 同格式（caption 鄰近抽出，控制項名未對到）。"""''',
'''    事件參照 = 串流尾段 ff<count> + count*u16 處理器陣列
    （index=eventmap 序號，值=proc_desc_off+1，0=無處理器；
    第二十三輪 B 定案，含表單本體 ff17 尾段）。"""''')
open(p,"w",encoding="utf-8").write(src);print("step2 ok")
