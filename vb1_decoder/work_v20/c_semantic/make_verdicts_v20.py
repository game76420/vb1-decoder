#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 C 逐句判定寫入（人工判定固化；判準同 work_v13/audit/report.md §1/§2.3）。
預設 VB2/VB3 identity（身分名真名不在 exe）、VB1 correct；
覆寫表為逐句對照 token/operand/前後敘述檢查後之 error/identity。"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
ID23=["identity",None,"結構/運算/引數對照 token 一致；身分名真名不在 exe，判 identity（同歷輪校準）"]
OK1=["correct",None,"真名/結構對照 token 正確"]
ID1=["identity",None,"含身分名/推定標記（field_/prop_/slot_/Next 跳回/推測），結構對，判 identity"]

PRIMARY={  # seed 20270109，v19 輸出
 "VB3-022":["error","E_EXPR_OPERAND_LOST",
   "If 條件只呈現最後一組 (var_seg10_003a(i) Or Sgn(var_seg10_007c(i)))；"
   "token 另推入 var_seg10_002e(i)、Sgn(var_seg10_0050(i))、"
   "(var_seg10_0034(i) Or Sgn(var_seg10_0066(i))) 三個運算式，"
   "敘述結束堆疊殘留 3、未出現在渲染，仍計 restored（Crossword Timer1_Timer）"],
 "VB1-005":ID1,"VB1-008":ID1,"VB1-019":ID1,"VB1-022":ID1,"VB1-023":ID1,
 "VB1-026":ID1,"VB1-027":ID1,"VB1-032":ID1,"VB1-033":ID1,"VB1-034":ID1,
 "VB1-024":["error","return_exit_confusion","Return/Exit 種類未區分（歷輪已知；Strict/可執行口徑已排除）"],
 "VB1-035":["error","comment_counted_restored",
   "' PROCENTRY 註解行（舊母體口徑計 restored；v13 起新口徑已不計，雙軌報告）"],
 "VB1-036":["error","comment_counted_restored",
   "' End If/Else 標記註解行（舊母體口徑計 restored；新口徑已不計，雙軌報告）"],
}
PAIRED={  # seed 20270102 對 v19 母體
 "VB2-019":["error","E_SINGLE_CONST_BITS",
   "local_00de = 4.5918308598381336e-40#：PUSH_SINGLE_CONST_00050004 後綴被當 IEEE float bits；"
   "handler 為 fild word ptr cs:[bx]，常數表 int16=4，正解 4#（Select Case 1#/2#/3#/4# 語境，Icicle）"],
 "VB1-001":ID1,"VB1-003":ID1,"VB1-016":ID1,"VB1-019":ID1,"VB1-020":ID1,
 "VB1-028":ID1,"VB1-031":ID1,"VB1-032":ID1,"VB1-034":ID1,
 "VB1-024":["error","return_exit_confusion","Return/Exit 種類未區分（歷輪已知）"],
 "VB1-025":["error","return_exit_confusion","Return/Exit 種類未區分（歷輪已知）"],
 "VB1-026":["error","return_exit_confusion","Return/Exit 種類未區分（歷輪已知）"],
 "VB1-035":["error","comment_counted_restored","' End If/Else 標記註解行（舊母體口徑；新口徑已不計）"],
 "VB1-036":["error","comment_counted_restored","' End If/Else 標記註解行（舊母體口徑；新口徑已不計）"],
}
for suffix,overrides in (("",PRIMARY),("_paired",PAIRED)):
    manual=json.load(open(os.path.join(HERE,f"manual_samples_v20{suffix}.json"),encoding="utf-8"))
    verdicts={s["id"]:overrides.get(s["id"],ID23 if s["version"] in (2,3) else OK1) for s in manual}
    assert set(overrides)<=set(verdicts),suffix
    json.dump(verdicts,open(os.path.join(HERE,f"verdicts_v20{suffix}.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(suffix or "primary",len(verdicts),"errors",sum(1 for v in verdicts.values() if v[0]=="error"))
