import re
src=open('vb1_decoder.py',encoding='utf-8').read()
old_doc='''    segment length/minalloc 為解壓後長度，檔案內為封裝態；
    封裝範圍以次一 segment/資源/EOF 邊界推定（reloc 表與
    串流終點在加密 loader 內、邊界內含 reloc/checksum 與否
    未證實，明標）。回 dict 或 None（非 WinLite 偵測）。"""'''
new_doc='''    segment length/minalloc 為解壓後長度，檔案內為封裝態；
    封裝範圍以次一 segment/資源/EOF 邊界推定。第三十一輪 C：
    segment 尾段明文 reloc 表靜態定位（u16 count + 8 byte
    記錄，記錄首 byte 為 reloc flags 型、次 byte 為 type
    0=internal/1=import ordinal；真樣本 seg1 15 筆、seg2
    78 筆，表尾距邊界 <32B），串流終點以 reloc 表起點推定；
    seg3 無 reloc 表（data segment）。BootApp 明文段靜態
    盤點 Virus Armor INT3 解密區間（mov si,imm/push/lea
    cx,[si-disp8]/mov si,imm/mov di,si/int3/loop 型式）。
    僅盤點、不解包、不執行/不模擬 loader。回 dict 或 None
    （非 WinLite 偵測）。"""'''
assert old_doc in src; src=src.replace(old_doc,new_doc)

old_seg='''    segs = []
    for seg in ne["segments"]:
        boundary = min([o for o in bounds if o > seg["offset"]]
                       or [len(data)]) if seg["offset"] else None
        segs.append({
            "index": seg["index"], "offset": seg["offset"],
            "declared_length": seg["length"],
            "minalloc": seg["minalloc"], "flags": seg["flags"],
            "file_space_inferred":
                (boundary - seg["offset"]) if boundary else None,
            "boundary_inferred": boundary})'''
new_seg='''    segs = []
    for seg in ne["segments"]:
        boundary = min([o for o in bounds if o > seg["offset"]]
                       or [len(data)]) if seg["offset"] else None
        space = (boundary - seg["offset"]) if boundary else None
        # 明文 reloc 表定位：u16 count + count*8 記錄，表尾
        # 距邊界 <32B（對齊填充），記錄須全數合理
        reloc = None
        if space:
            body = data[seg["offset"]:boundary]
            for s in range(len(body) - 2):
                cnt = struct.unpack_from("<H", body, s)[0]
                if not 1 <= cnt <= 4096:
                    continue
                end = s + 2 + cnt * 8
                if end > len(body) or len(body) - end >= 32:
                    continue
                ok = True
                for i in range(s + 2, end, 8):
                    _f, _t = body[i], body[i + 1]
                    _o, _m, _ord = struct.unpack_from(
                        "<HHH", body, i + 2)
                    if not (_f < 16 and _t <= 2
                            and _o < seg["length"] and _m < 64
                            and _ord < 4096):
                        ok = False
                        break
                if ok and (reloc is None or cnt > reloc[1]):
                    reloc = (s, cnt, end)
        segs.append({
            "index": seg["index"], "offset": seg["offset"],
            "declared_length": seg["length"],
            "minalloc": seg["minalloc"], "flags": seg["flags"],
            "file_space_inferred": space,
            "boundary_inferred": boundary,
            "reloc_table_off": reloc[0] if reloc else None,
            "reloc_count": reloc[1] if reloc else None,
            "stream_end_inferred": reloc[0] if reloc else None,
            "trailer_bytes": (space - reloc[2]) if reloc else None})
    # Virus Armor INT3 解密區間（BootApp 明文型式靜態解析）
    armor = None
    _s1 = ne["segments"][0] if ne["segments"] else None
    if _s1 and _s1["offset"]:
        _seg1 = data[_s1["offset"]:_s1["offset"] + _s1["length"]]
        _m = re.search(
            rb"\\xbe(..)\\x56\\x8d\\x4c(.)\\xbe(..)\\x8b\\xfe\\xcc\\xe2\\xfd",
            _seg1, re.S)
        if _m:
            _end_mark = struct.unpack("<H", _m.group(1))[0]
            _disp = struct.unpack("<b", _m.group(2))[0]
            _start = struct.unpack("<H", _m.group(3))[0]
            _count = _end_mark + _disp
            armor = {"decrypt_start": _start,
                     "decrypt_count": _count,
                     "decrypt_end": _start + _count,
                     "boot_app": det["self_loading"]["boot_app"],
                     "load_app_seg":
                         det["self_loading"]["load_app_seg"],
                     "evidence": "BootApp 明文 INT3 解密迴圈型式"
                                 "（靜態解析，未執行/未模擬）"}'''
assert old_seg in src; src=src.replace(old_seg,new_seg)

old_ret='''            "self_loading": det["self_loading"],
            "anomalies": det["anomalies"],
            "blockers": [
                "segment LZ77 token 格式未證實（公開文件僅稱 "
                "LZ77 sliding dictionary）",
                "封裝串流終點/reloc 表位置在加密 loader 內",
                "loader 本體 INT3 逐 byte 解密（Virus Armor "
                "推定），靜態轉寫未完成、不模擬執行",
                "僅 1 支真樣本且疑含 Virus Armor，無 plain "
                "WinLite 樣本對照"]}'''
new_ret='''            "self_loading": det["self_loading"],
            "anomalies": det["anomalies"],
            "armor": armor,
            "blockers": [
                "segment LZ77 token 格式未證實（公開文件僅稱 "
                "LZ77 sliding dictionary；經典 byte-LZSS 參數"
                "網格靜態試解皆不符，見 v31-C report）",
                "reloc 表已定位（seg1/seg2 明文），但串流"
                "本體疑經 Virus Armor 加密（專利 compress+"
                "encrypt+seed），token 無法由密文反推",
                "loader 本體 INT3 逐 byte 解密（Virus Armor "
                "推定，解密區間已盤點），handler 混淆、"
                "靜態轉寫未完成、不模擬執行",
                "僅 1 支真樣本且疑含 Virus Armor，無 plain "
                "WinLite 樣本對照"]}'''
assert old_ret in src; src=src.replace(old_ret,new_ret)
# re 已在模組頂層 import？確認
assert re.search(r'^import .*\\bre\\b',src,re.M) or 'import re' in src
open('vb1_decoder.py','w',encoding='utf-8').write(src)
print('patched')

# --- v31-C 追加：parse_text_frm VERSION 誤判修正 ---
# ACCIS ACCESS1.frm code 段 `VERSION.prop_0370 = ACCIS_VERSION`
# 以 VERSION 開頭，舊邏輯覆寫 version 使 target_vb6=False，
# frx_ref_quoting/frx_payload_magic 誤判 4 項。改為僅首個
# `VERSION <d.d>` 整行。
src=open('vb1_decoder.py',encoding='utf-8').read()
old='''        if line.startswith("VERSION"):
            version = line.split()[-1]
            continue'''
new='''        if version is None:
            _vm = re.fullmatch(r"VERSION (\\d+\\.\\d+)", line)
            if _vm:
                version = _vm.group(1)
                continue'''
assert old in src; src=src.replace(old,new)
open('vb1_decoder.py','w',encoding='utf-8').write(src)
print('version fix patched')
