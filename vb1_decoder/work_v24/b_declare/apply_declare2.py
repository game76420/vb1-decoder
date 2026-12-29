src=open('vb1_decoder.py',encoding='utf-8').read()
def rep(o,n):
 global src; assert o in src,o[:60]; src=src.replace(o,n,1)
rep('''    total["declare_link_matched"] = link_matched''',
'''    total["declare_link_matched"] = link_matched
    # 第二十四輪 B：符號偏移鍵對應（函式/描述子兩口徑）
    total["declare_symbol_matched"] = link_matched
    total["ext_symbol_matched"] = len(declare_name_by_desc)
    total["declare_nargs_proven"] = sum(
        1 for d in declares
        if (d.get("nargs_source") or "").startswith("呼叫點"))
    total["declare_nargs_inferred"] = sum(
        1 for d in declares
        if (d.get("nargs_source") or "").startswith("w12"))''')
rep('''            f"、link=w23 對應 池記錄 {t.get('declare_link_records_matched', 0)}"
            f"/{t.get('declare_link_records_nonzero', 0)}"
            f"（函式 {t.get('declare_link_matched', 0)}）")''',
'''            f"、符號偏移鍵對應函式 {t.get('declare_symbol_matched', 0)}"
            f"/{t.get('declare_functions', 0)}"
            f"（描述子 {t.get('ext_symbol_matched', 0)}"
            f"/{t.get('ext_descriptors', 0)}，核心簽名證實 "
            f"{t.get('declare_signature_complete', 0)}）")''')
open('vb1_decoder.py','w',encoding='utf-8').write(src); print('ok')
